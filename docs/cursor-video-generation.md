# Cursor video generation

**How do I add video generation to Cursor?** Press [Add to Cursor](https://cursor.com/install-mcp?name=loopling&config=eyJ1cmwiOiJodHRwczovL2xvb3BsaW5nLmFpL21jcCJ9), confirm, sign in, and ask for a clip in the chat.
The exact price comes first, from <!-- prices:start cost model=seedance-2.0-mini resolution=480p seconds=5 -->$0.14<!-- prices:end --> for 5 seconds, and you need no API key.

Or write it yourself, in `~/.cursor/mcp.json` for all your projects, or in `.cursor/mcp.json` for one:

```json
{
  "mcpServers": {
    "loopling": {
      "url": "https://loopling.ai/mcp"
    }
  }
}
```

Both add loopling's remote MCP server. It makes clips from words and from pictures, with Seedance, Kling 4.5, MAGI-2, Muse Video 2 and HappyWan. Cursor is now called Grok Build; the link and the file stay the same.

## Sign in

1. Open **Customize** in the sidebar, find loopling, and sign in.
2. loopling's page opens in your browser. Continue with Google, or Email me a link, then press Allow. A new account starts the same way.

## In the terminal

With `grok`:

```bash
grok mcp add --transport http loopling https://loopling.ai/mcp
```

Then type `/mcps` in `grok`, pick loopling and press `i` to sign in.

With the older `cursor-agent`, which reads the same `mcp.json`:

```bash
cursor-agent mcp enable loopling
cursor-agent mcp login loopling
```

## Ask for a first clip

```text
Price a 10-second vertical clip on Seedance 2.0 Mini at 720p:
steam rises from a cup of coffee by a rainy window.
```

This one costs <!-- prices:start cost model=seedance-2.0-mini resolution=720p seconds=10 -->$0.59<!-- prices:end -->. The first time, the agent gives you a link to add funds, from $10. Say yes to the price, and it makes the clip and gives you its link, good for 7 days.

## Use your own picture

```text
Make public/hero.png the first frame of a 5-second clip on Seedance 2.6 Flash at 1080p:
the clouds move, the rest stays as it is.
Tell me the price first. Then save the clip as public/hero.mp4 and play it in the hero
section, muted, with the picture as its poster.
```

This one costs <!-- prices:start cost model=seedance-2.6-flash resolution=1080p seconds=5 -->$0.79<!-- prices:end -->. The agent uploads the picture through a one-time link, or gives you the link to do it yourself. JPEG, PNG and WebP work.

## What a clip costs

A clip costs its price a second times its seconds. 5 seconds on Seedance 2.6 Flash cost <!-- prices:start clip5 model=seedance-2.6-flash -->$0.20 at 480p, $0.40 at 720p and $0.79 at 1080p<!-- prices:end -->. A quote costs nothing, and neither does a failed clip. Every model, size and length: [what it can make](../README.md#what-it-can-make).

## Set what it may spend

**In the Cursor app.** Open Settings > Agents > Approvals & Execution, choose **Allowlist**, and keep `clip_make` off the list: Cursor then asks you before every clip. In Auto-review a classifier can allow it for you, and Run Everything asks about nothing.

**In `grok`.** It has settings of its own, and in Auto, its default, a classifier can allow a clip for you. With these lines in `~/.grok/config.toml` it asks before every clip, unless you turn on always-approve:

```toml
[permission]
ask = ["MCPTool(loopling__clip_make)"]
```

**On loopling.** Open [Agent connections](https://loopling.ai/settings#agents). Per approval caps each clip and Per day caps the day, in Ink ($1 = 100 Ink). Clips made through agents also stop at $50 a day for each account.

## If it does not work

### loopling: not loaded (needs approval)

`cursor-agent` waits for your yes to a server from a file. Run `cursor-agent mcp enable loopling`.

### MCP 'loopling' requires authentication

You are not signed in yet. Run `cursor-agent mcp login loopling`, or sign in under **Customize** in the app.

### folder untrusted (repo-local (project-scoped) server not started for an untrusted folder)

`grok` starts the server of a project's `.cursor/mcp.json` only in a folder you trust. Run `grok --trust mcp doctor` there once.

## Remove it

Remove loopling under **Customize**, or delete its entry in `mcp.json`. In the terminal:

```bash
grok mcp remove loopling
```

Then press Disconnect in [Agent connections](https://loopling.ai/settings#agents), which ends its access to your account. A clip already started is still made and charged.

Other apps, every price, and more questions: [Video generation MCP server](../README.md).
