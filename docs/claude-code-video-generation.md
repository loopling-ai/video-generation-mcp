# Claude Code video generation

**Can Claude Code make videos?** Yes: add a video model with one line, sign in, and ask for a clip in the chat.
The exact price comes first, from <!-- prices:start cost model=seedance-2.0-mini resolution=480p seconds=5 -->$0.14<!-- prices:end --> for 5 seconds, and you need no API key.

```bash
claude mcp add --transport http --scope user loopling https://loopling.ai/mcp
```

This adds loopling's remote MCP server for all your projects. It makes clips from words and from pictures, with Seedance, Kling 4.5 and 4.0, Wan 3.0, PixVerse V7, Gemini Omni 1.2 Flash, HappyWan and MAGI, and images with Nano Banana 3 and Seedream.

## Sign in

1. In Claude Code, type `/mcp` and pick loopling. Or run `claude mcp login loopling` in your terminal.
2. loopling's page opens in your browser. Continue with Google, or Email me a link, then press Allow. A new account starts the same way.
3. Look at `claude mcp list`. It says `✔ Connected` after the sign-in, and `! Needs authentication` before it.

## Ask for a first clip

```text
Price a 5-second clip on Seedance 2.6 Flash at 720p:
a paper boat drifts across a puddle in the rain.
```

This one costs <!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=5 -->$0.40<!-- prices:end -->. The first time, Claude Code gives you a link to add funds, from $10. Say yes to the price, and it makes the clip and gives you its link, good for 7 days.

## Use your own picture

```text
Make public/product.jpg the first frame of a 5-second clip on Kling 4.5 at 1080p.
The camera moves in slowly; the rest stays as it is.
Tell me the price first, then save the clip as public/product.mp4.
```

This one costs <!-- prices:start cost model=kling-4.5 resolution=1080p seconds=5 -->$0.70<!-- prices:end -->. Claude Code uploads the picture through a one-time link, or gives you the link to do it yourself. JPEG, PNG and WebP work.

## Make a whole film from your script

```text
Make a film from the script in script.md: 60 seconds, upright, at 720p.
Show me the shots and the price before anything is filmed.
```

Claude Code hands it over, then shows you the shots and the exact price. After your yes, loopling 1.1 makes the film: every shot, the voices, the music and the edit. Lengths and prices: [a whole film](../README.md#can-it-make-a-whole-film).

## What a clip costs

A clip costs its price a second times its seconds. 5 seconds on Kling 4.5 cost <!-- prices:start clip5 model=kling-4.5 -->$0.15 at 480p and $0.70 at 1080p<!-- prices:end -->. A quote costs nothing, and neither does a failed clip. Every model, size and length: [what it can make](../README.md#what-it-can-make).

## Set what it may spend

**In Claude Code.** Our tools tell Claude to ask you before it makes, films or posts anything. Let Claude Code ask too: with these lines in `~/.claude/settings.json`, it makes no clip or image, starts no film and posts none without asking you, in any permission mode.

```json
{
  "permissions": {
    "ask": ["mcp__*loopling__clip_make", "mcp__*loopling__start_filming", "mcp__*loopling__post_film"]
  }
}
```

The `*` also covers the loopling plugin, and loopling added in Claude's chat.

**On loopling.** After your first clip, image or film, [API keys](https://loopling.ai/developers/keys) lists a key named Playground. A spending limit on it stops later clips and images, and films paid from your balance.

## If it does not work

### ENOENT: no such file or directory, posix_spawn 'https://loopling.ai/mcp'

The line ran without `--transport http`, so Claude Code takes the address for a program on your computer. Remove it and add it again:

```bash
claude mcp remove loopling
claude mcp add --transport http --scope user loopling https://loopling.ai/mcp
```

### Couldn't complete authentication for "loopling": this isn't an interactive terminal

Claude ran the sign-in for you, and it needs a terminal of your own. Run `claude mcp login loopling` there, or type `/mcp`.

### MCP server loopling already exists in user config

You have it already. Type `/mcp` and sign in. If it shows as failed there, run the two lines under ENOENT above.

## Add it to a project, or add the skill

- **One project, for everyone in it:** copy [`.mcp.json`](../.mcp.json) into its root. Claude Code asks each person once before it uses the file.
- **The skill** teaches Claude to choose a model and write the prompt: `npx skills add loopling-ai/video-generation-mcp`

## Remove it

```bash
claude mcp remove loopling --scope user
```

Then press Disconnect on your [Agents page](https://loopling.ai/account/agents), which ends its access to your account. A clip already started is still made and charged; a new film can still be cancelled in the [Playground](https://loopling.ai/loopling-1.1/playground) until its last shot is filmed.

Other apps, every price, and more questions: [Video and image generation MCP server](../README.md).
