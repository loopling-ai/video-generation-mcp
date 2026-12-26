#!/usr/bin/env python3
"""Prove that every example parses and runs as pasted: the files in the repository and the code blocks in its Markdown.

    python3 scripts/check_examples.py [--offline] [README.md docs/*.md ...]     (no file named: every Markdown file)

Nothing here calls the API or needs a key. It checks that
  - every tracked *.py compiles, every *.mjs and *.js passes `node --check` (as an ES module), every *.sh passes `bash -n`
    (and `shellcheck` at warning level, when it is installed);
  - every fenced block in the Markdown files does too: python, bash / sh, javascript / js, json and toml;
  - no example names a placeholder link (example.com and the like): an example is a file under `examples/` or
    `example_workflows/`, or a fenced block in the Markdown files;
  - every link an example names answers 200, and a link that ends in an image, video or audio extension
    is that kind of file by its first bytes. Links into the API itself (`/v1/...`) need a key and are not fetched.
    `--offline` skips the fetching and keeps the rest;
  - every relative link in the Markdown files opens: the file is in the repository, and the heading a `#` names is on
    that page;
  - every ready file and every one-press link adds the same server, under the same name, and that server asks a caller
    with no sign-in to sign in.

Standard library only. Exits non-zero and names each block, file or link that fails.
"""

from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request

FENCE = re.compile(r"^```([A-Za-z0-9_+-]*)[ \t]*\n(.*?)^```[ \t]*$", re.S | re.M)
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__"}
EXAMPLE_DIRS = {"examples", "example_workflows"}
EXAMPLE_SUFFIXES = (".py", ".mjs", ".js", ".sh", ".json")
URL = re.compile(r"""https?://[^\s"'`<>\\)\]|]+""")
PLACEHOLDER_HOST = re.compile(
    r"(^|\.)(example\.(com|org|net)|example|test|invalid)$|^0\.0\.0\.0$|your[-_]?(domain|site|host|bucket|cdn)"
)
USER_AGENT = "loopling-examples-check/1.0 (+https://github.com/loopling-ai)"
SERVER_NAME, SERVER = "loopling", "https://loopling.ai/mcp"
# The ready files, each where its app reads it, with the word that app keeps its servers under.
READY_FILES = {
    ".mcp.json": "mcpServers",
    ".cursor/mcp.json": "mcpServers",
    ".vscode/mcp.json": "servers",
    ".codex/config.toml": "mcp_servers",
    "gemini-extension.json": "mcpServers",
}
IMAGE, VIDEO, AUDIO = "an image", "a video", "an audio file"
KIND_OF = {
    ".jpg": IMAGE, ".jpeg": IMAGE, ".png": IMAGE, ".webp": IMAGE, ".gif": IMAGE, ".bmp": IMAGE,
    ".mp4": VIDEO, ".mov": VIDEO, ".m4v": VIDEO, ".webm": VIDEO,
    ".mp3": AUDIO, ".wav": AUDIO, ".m4a": AUDIO, ".aac": AUDIO, ".ogg": AUDIO, ".flac": AUDIO,
}


def tracked(suffix: str) -> list[str]:
    found = []
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        found += [os.path.join(root, f) for f in files if f.endswith(suffix)]
    return sorted(found)


def run(cmd: list[str]) -> str:
    """'' when the command passes, else what it printed."""
    done = subprocess.run(cmd, capture_output=True, text=True)
    return "" if done.returncode == 0 else (done.stderr or done.stdout).strip()


def check_python(source: str, name: str) -> str:
    try:
        compile(source, name, "exec")
    except SyntaxError as err:
        return f"line {err.lineno}: {err.msg}"
    return ""


def check_with(tool: list[str], source: str, suffix: str) -> str:
    with tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8") as f:
        f.write(source)
    try:
        return run([*tool, f.name]).replace(f.name, "block")
    finally:
        os.unlink(f.name)


def check_block(lang: str, source: str, name: str) -> str | None:
    """'' when it parses, the reason when it does not, None when the language is not checked."""
    if lang in ("python", "py"):
        return check_python(source, name)
    if lang in ("bash", "sh", "shell"):
        return check_with(["bash", "-n"], source, ".sh")
    if lang in ("javascript", "js", "mjs"):
        return check_with(["node", "--check"], source, ".mjs")
    if lang in ("json", "toml"):
        try:
            (json if lang == "json" else tomllib).loads(source)
        except ValueError as err:
            return str(err)
        return ""
    return None


def headings_of(text: str) -> set[str]:
    """The anchors GitHub gives a page's headings."""
    anchors: set[str] = set()
    for line in FENCE.sub("", text).splitlines():
        match = re.match(r"#{1,6}\s+(.*?)\s*#*$", line)
        if not match:
            continue
        words = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", match.group(1)).replace("`", "").lower()
        slug = re.sub(r"[^\w\- ]", "", words).replace(" ", "-")
        n, anchor = 0, slug
        while anchor in anchors:
            n += 1
            anchor = f"{slug}-{n}"
        anchors.add(anchor)
    return anchors


def broken_relative_links(path: str, text: str) -> list[str]:
    """Every relative link on a page that names no file here, or a heading its page does not have."""
    broken = []
    for match in re.finditer(r"\]\(([^)\s]+)\)", FENCE.sub("", text)):
        target = match.group(1)
        if re.match(r"[a-z][a-z0-9+.-]*:", target):
            continue
        name, _, anchor = target.partition("#")
        where = os.path.normpath(os.path.join(os.path.dirname(path), name)) if name else path
        if not os.path.exists(where):
            broken.append(f"{path}: {target} is not in the repository")
        elif anchor and where.endswith(".md"):
            with open(where, encoding="utf-8") as f:
                if anchor not in headings_of(f.read()):
                    broken.append(f"{path}: {target} names no heading of {where}")
    return broken


def names_our_server(name: str | None, config: dict) -> bool:
    return name == SERVER_NAME and config.get("type", "http") == "http" and {**config, "type": ""} == {"type": "", "url": SERVER}


def check_ready_file(path: str, key: str) -> str:
    """'' when a ready file adds our server and nothing else, else the reason."""
    try:
        with open(path, "rb") as f:
            servers = (tomllib if path.endswith(".toml") else json).load(f).get(key)
    except (OSError, ValueError) as err:
        return str(err)
    if not isinstance(servers, dict) or len(servers) != 1 or not names_our_server(*next(iter(servers.items()))):
        return f"`{key}` is not {SERVER_NAME} at {SERVER}, alone"
    return ""


def one_press(link: str) -> tuple[str | None, dict] | None:
    """The server a one-press link adds, as its app reads it; None for any other link."""
    parts = urllib.parse.urlsplit(link)
    asked = dict(urllib.parse.parse_qsl(parts.query))
    if parts.hostname == "cursor.com" and "config" in asked:
        if parts.path != "/install-mcp":  # /link/mcp/install answers 200 too, and says «Unsupported Cursor link» in a browser
            raise ValueError("Cursor's page takes /install-mcp only")
        return asked.get("name"), json.loads(base64.b64decode(asked["config"]))
    if parts.hostname == "vscode.dev" and parts.path == "/redirect":
        config = json.loads(urllib.parse.unquote(asked.get("url", "").partition("?")[2]))
        return config.pop("name", None), config
    if parts.hostname == "claude.ai" and "connectorUrl" in asked:
        return asked.get("connectorName"), {"url": asked["connectorUrl"]}
    return None


def check_one_press(link: str) -> str:
    """'' when a link is no one-press link, or adds our server; else the reason."""
    try:
        added = one_press(link)
    except ValueError as err:
        return f"holds a server its app cannot read ({err})"
    return "" if added is None or names_our_server(*added) else f"does not add {SERVER_NAME} at {SERVER}"


def links_in(source: str) -> list[str]:
    """Every http(s) link in a piece of example code, without the punctuation that ends a sentence around it."""
    found = []
    for raw in URL.findall(source):
        link = raw.rstrip(".,;:")
        if any(mark in link for mark in ("$", "{", "}", "\u2026")):  # a template, filled in at run time
            continue
        if link not in found:
            found.append(link)
    return found


def is_placeholder(link: str) -> bool:
    return bool(PLACEHOLDER_HOST.search(urllib.parse.urlsplit(link).hostname or ""))


def is_api_call(link: str) -> bool:
    """A call into the API, or to the server the example itself starts on this machine: neither is fetched."""
    parts = urllib.parse.urlsplit(link)
    if parts.hostname in ("127.0.0.1", "localhost"):
        return True
    return parts.path in ("/v1", "/api/v3") or parts.path.startswith(("/v1/", "/api/v3/"))


def kind_of_bytes(head: bytes) -> str:
    """What a file is by how it starts; '' when it is none of the kinds an example links."""
    if head[:3] == b"\xff\xd8\xff" or head[:8] == b"\x89PNG\r\n\x1a\n" or head[:6] in (b"GIF87a", b"GIF89a") or head[:2] == b"BM":
        return IMAGE
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return IMAGE
    if head[:4] == b"RIFF" and head[8:12] == b"WAVE":
        return AUDIO
    if head[4:8] == b"ftyp":
        return AUDIO if head[8:11] == b"M4A" else VIDEO
    if head[:4] == b"\x1a\x45\xdf\xa3":
        return VIDEO
    if head[:3] == b"ID3" or head[:4] in (b"OggS", b"fLaC") or (len(head) > 1 and head[0] == 0xFF and head[1] & 0xE0 == 0xE0):
        return AUDIO
    return ""


def fetch(link: str) -> str:
    """'' when the link answers 200 with the kind of file its name says, else the reason."""
    wanted = KIND_OF.get(os.path.splitext(urllib.parse.urlsplit(link).path)[1].lower(), "")
    why = ""
    for attempt in range(3):
        if attempt:
            time.sleep(2 * attempt)
        request = urllib.request.Request(link, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(request, timeout=30) as answer:
                if answer.status != 200:
                    why = f"answers {answer.status}"
                    continue
                head = answer.read(64)
        except urllib.error.HTTPError as err:
            why = f"answers {err.code}"
            if link == SERVER and err.code == 401 and "resource_metadata=" in (err.headers.get("WWW-Authenticate") or ""):
                return ""  # it says where to sign in, as an MCP app expects
            if err.code in (400, 401, 403, 404, 410):
                return why
            continue
        except (OSError, ValueError) as err:
            why = f"cannot be read ({err})"
            continue
        if wanted and kind_of_bytes(head) != wanted:
            return f"is not {wanted} by its first bytes"
        return ""
    return why


def example_files() -> list[str]:
    found = []
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        if EXAMPLE_DIRS & set(root.split(os.sep)):
            found += [os.path.join(root, f) for f in files if f.endswith(EXAMPLE_SUFFIXES)]
    return sorted(found)


def main(argv: list[str]) -> int:
    offline = "--offline" in argv
    argv = [a for a in argv if a != "--offline"]
    failures: list[str] = []
    checked = 0
    links: dict[str, list[str]] = {}  # link -> where an example names it

    for path in tracked(".py"):
        with open(path, encoding="utf-8") as f:
            why = check_python(f.read(), path)
        checked += 1
        if why:
            failures.append(f"{path}: {why}")
    for path in tracked(".mjs"):
        why = run(["node", "--check", path])
        checked += 1
        if why:
            failures.append(f"{path}: {why}")
    for path in tracked(".js"):
        with open(path, encoding="utf-8") as f:
            why = check_with(["node", "--check"], f.read(), ".mjs")
        checked += 1
        if why:
            failures.append(f"{path}: {why}")
    for path in tracked(".sh"):
        why = run(["bash", "-n", path])
        if not why and shutil.which("shellcheck"):
            why = run(["shellcheck", "--severity=warning", path])
        checked += 1
        if why:
            failures.append(f"{path}: {why}")
    for path in tracked(".json"):
        with open(path, encoding="utf-8") as f:
            try:
                json.load(f)
            except ValueError as err:
                failures.append(f"{path}: {err}")
        checked += 1

    for path, key in READY_FILES.items():
        why = check_ready_file(path, key)
        checked += 1
        if why:
            failures.append(f"{path}: {why}")

    for path in example_files():
        with open(path, encoding="utf-8") as f:
            for link in links_in(f.read()):
                links.setdefault(link, []).append(path)

    link_failures: list[str] = []
    for path in argv or [os.path.normpath(p) for p in tracked(".md")]:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        link_failures += broken_relative_links(path, text)
        link_failures += [f"{path}: {link} {why}" for link in links_in(text) if (why := check_one_press(link))]
        for n, match in enumerate(FENCE.finditer(text), 1):
            lang, source = match.group(1).lower(), match.group(2)
            line = text.count("\n", 0, match.start()) + 1
            for link in links_in(source):
                links.setdefault(link, []).append(f"{path}:{line}")
            why = check_block(lang, source, f"{path}:{line}")
            if why is None:
                continue
            checked += 1
            if why:
                failures.append(f"{path}:{line} ({lang} block {n}): {why}")

    fetched = 0
    for link, places in links.items():
        if is_placeholder(link):
            link_failures.append(f"{link} is a placeholder, so the example cannot run as pasted ({', '.join(places)})")
        elif not offline and not is_api_call(link):
            fetched += 1
            why = fetch(link)
            if why:
                link_failures.append(f"{link} {why} ({', '.join(places)})")

    for failure in failures:
        print(f"DOES NOT PARSE  {failure}", file=sys.stderr)
    for failure in link_failures:
        print(f"BAD LINK  {failure}", file=sys.stderr)
    print(f"{checked} files and blocks checked, {len(failures)} failed")
    print(f"{len(links)} links in examples, {fetched} fetched, {len(link_failures)} failed" + (" (offline: none fetched)" if offline else ""))
    return 1 if failures or link_failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
