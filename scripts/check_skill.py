#!/usr/bin/env python3
"""Hold `skills/ai-video/` to the skill loopling's site serves, byte for byte.

    python3 scripts/check_skill.py             name every file that differs, and exit 1
    python3 scripts/check_skill.py --write     take the site's copy in its place

The site lists the skill at https://loopling.ai/.well-known/agent-skills/index.json: an archive, and the SHA-256 it must
have. An archive that cannot be read, or does not have it, changes nothing and exits 2. So an old copy never stays in
silence: the daily workflow takes the new one, or fails.

Standard library only.
"""

from __future__ import annotations

import hashlib
import io
import json
import pathlib
import sys
import tarfile
import time
import urllib.parse
import urllib.request

INDEX_URL = "https://loopling.ai/.well-known/agent-skills/index.json"
NAME = "ai-video"
HERE = pathlib.Path("skills") / NAME
USER_AGENT = "loopling-skill-check/1.0 (+https://github.com/loopling-ai)"
MOST_BYTES = 2_000_000


class SiteError(RuntimeError):
    pass


def read(url: str) -> bytes:
    for attempt in range(3):
        time.sleep(2 * attempt)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=30) as answer:
                body = answer.read(MOST_BYTES + 1)
        except OSError as err:
            why = err
            continue
        if len(body) > MOST_BYTES:
            raise SiteError(f"{url} is larger than a skill")
        return body
    raise SiteError(f"{url} cannot be read ({why})")


def site_copy() -> dict[str, bytes]:
    """The skill's files as the site serves them, by their path in the skill's folder."""
    skills = json.loads(read(INDEX_URL)).get("skills") or []
    entry = next((s for s in skills if s.get("name") == NAME), None)
    if not entry or entry.get("type") != "archive":
        raise SiteError(f"{INDEX_URL} lists no archive named {NAME}")
    url = urllib.parse.urljoin(INDEX_URL, entry["url"])
    archive = read(url)
    digest = "sha256:" + hashlib.sha256(archive).hexdigest()
    if digest != entry.get("digest"):
        raise SiteError(f"{url} is {digest}, and the index says {entry.get('digest')}")
    files = {}
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
        for member in tar:
            path = pathlib.PurePosixPath(member.name)
            if member.isdir():
                continue
            if not member.isfile() or path.is_absolute() or ".." in path.parts or member.size > MOST_BYTES:
                raise SiteError(f"{url} holds {member.name!r}, which is not a plain file of the skill")
            files[str(path)] = tar.extractfile(member).read()
    if "SKILL.md" not in files:
        raise SiteError(f"{url} holds no SKILL.md")
    return files


def main(argv: list[str]) -> int:
    if set(argv) - {"--write"}:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        site = site_copy()
    except (SiteError, OSError, ValueError, KeyError, tarfile.TarError) as err:
        print(f"The site's copy of {NAME} could not be read, so nothing was compared: {err}", file=sys.stderr)
        return 2
    ours = {p.relative_to(HERE).as_posix(): p.read_bytes() for p in HERE.rglob("*") if p.is_file()}
    differ = sorted(name for name in site.keys() | ours.keys() if site.get(name) != ours.get(name))
    if not differ:
        print(f"{HERE.as_posix()} is the site's copy, byte for byte ({len(site)} files)")
        return 0
    for name in differ:
        print(f"{HERE.as_posix()}/{name}: " + ("only here" if name not in site else "only on the site" if name not in ours else "not the site's"))
    if "--write" not in argv:
        print("Take the site's copy: python3 scripts/check_skill.py --write", file=sys.stderr)
        return 1
    for name in differ:
        path = HERE / name
        if name in site:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(site[name])
        else:
            path.unlink()
    print("The site's copy was taken.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
