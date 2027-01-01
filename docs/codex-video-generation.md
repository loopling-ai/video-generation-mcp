# Codex video generation

**Can Codex make videos?** Yes: add a video model with one line, sign in, and ask for a clip in the chat.
The exact price comes first, from <!-- prices:start cost model=seedance-2.0-mini resolution=480p seconds=5 -->$0.14<!-- prices:end --> for 5 seconds, and you need no API key.

```bash
codex mcp add loopling --url https://loopling.ai/mcp
```

This adds loopling's remote MCP server to the Codex CLI, the IDE extension and the ChatGPT desktop app: they share one configuration. It makes clips from words and from pictures, with Seedance, Kling 4.5 and 4.0, Wan 3.0, PixVerse V7, Gemini Omni 1.2 Flash, HappyWan and MAGI, and images with Nano Banana 3 and Seedream.

## Or install the plugin

One plugin holds the same server and a skill, which tells Codex how to choose a model and write the prompt, and to ask you before it pays. Use it in place of the line above:

```bash
codex plugin marketplace add loopling-ai/video-generation-mcp
codex plugin add video-generation-mcp@video-generation-mcp
codex mcp login loopling
```

## Sign in

1. `codex mcp add` opens loopling's page in your browser by itself, and prints its link. To open it later, run `codex mcp login loopling`.
2. Continue with Google, or Email me a link, then press Allow. A new account starts the same way.
3. No browser on that machine? Run `codex mcp login loopling --no-browser`, open the link on another one, and paste back the address you end on.

## Ask for a first clip

```text
Price a 6-second clip on MAGI-2 at 1080p for the top of our landing page:
slow waves at dawn, seen from above.
```

This one costs <!-- prices:start cost model=magi-2 resolution=1080p seconds=6 -->$0.37<!-- prices:end -->. The first time, Codex gives you a link to add funds, from $10. Say yes to the price, and it makes the clip and gives you its link, good for 7 days.

## Use your own picture

```text
Show the chair in images/chair.jpg in a new place: a sunlit studio, the camera circles it.
5 seconds on MAGI-2 at 1080p.
Tell me the price first, then save the clip as images/chair.mp4.
```

This one costs <!-- prices:start cost model=magi-2 resolution=1080p seconds=5 -->$0.31<!-- prices:end -->. Codex uploads the picture through a one-time link, or gives you the link to do it yourself. JPEG, PNG and WebP work.

## Make a whole film from your script

```text
Make a film from the script in script.md: 60 seconds, upright, at 720p.
Show me the shots and the price before anything is filmed.
```

Codex hands it over, then shows you the shots and the exact price. After your yes, loopling 1.1 makes the film: every shot, the voices, the music and the edit. Lengths and prices: [a whole film](../README.md#can-it-make-a-whole-film).

## What a clip costs

A clip costs its price a second times its seconds. 5 seconds on Seedance 2.6 cost <!-- prices:start clip5 model=seedance-2.6 -->$0.85 at 720p, $2.40 at 1080p and $3.90 at 4K<!-- prices:end -->. A quote costs nothing, and neither does a failed clip. Every model, size and length: [what it can make](../README.md#what-it-can-make).

## Set what it may spend

**In Codex.** The Codex CLI asks you before it runs `clip_make`, which makes a clip or an image, `start_filming`, which makes a whole film, or `post_film`, which makes a film public, and offers to remember your yes. With these lines in `~/.codex/config.toml` it asks every time:

```toml
[mcp_servers.loopling.tools.clip_make]
approval_mode = "prompt"

[mcp_servers.loopling.tools.start_filming]
approval_mode = "prompt"

[mcp_servers.loopling.tools.post_film]
approval_mode = "prompt"
```

If you installed the plugin, each name starts with `plugins."video-generation-mcp@video-generation-mcp".`, as in `[plugins."video-generation-mcp@video-generation-mcp".mcp_servers.loopling.tools.clip_make]`.

In the ChatGPT desktop app and the IDE extension, also set the control below the message box to **Ask for approval**. Under **Approve for me**, the desktop app's default, an AI reviewer answers for you. With approvals turned off (`approval_policy = "never"`), nobody is asked, so set a limit on loopling.

**On loopling.** After your first clip, image or film, [API keys](https://loopling.ai/developers/keys) lists a key named Playground. A spending limit on it stops later clips and images, and films paid from your balance.

## If it does not work

### `codex mcp list` says Unsupported under Auth

The line ran without `--url`, so Codex takes the address for a program on your computer, and prints no warning. Remove it and add it again:

```bash
codex mcp remove loopling
codex mcp add loopling --url https://loopling.ai/mcp
```

### `codex mcp list` says Not logged in

Run `codex mcp login loopling`, and finish on the page it opens.

### curl: (6) Could not resolve host

Codex keeps its commands off the network until you allow it. Say yes when it asks to upload your picture or to download the clip. Or open the clip's link in your browser.

## Add it to a project

Copy [`.codex/config.toml`](../.codex/config.toml) into the project. Codex reads it once you trust the project.

## Remove it

```bash
codex mcp remove loopling
```

If you installed the plugin:

```bash
codex plugin remove video-generation-mcp@video-generation-mcp
codex plugin marketplace remove video-generation-mcp
```

Then press Disconnect on your [Agents page](https://loopling.ai/account/agents), which ends its access to your account. A clip already started is still made and charged; a new film can still be cancelled in the [Playground](https://loopling.ai/loopling-1.1/playground) until its last shot is filmed.

Other apps, every price, and more questions: [Video and image generation MCP server](../README.md). On our site: [Can Codex make videos?](https://loopling.ai/developers/guides/codex-video-generation).
