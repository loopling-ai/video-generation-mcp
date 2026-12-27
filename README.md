# Video generation MCP server for Claude, Claude Code, Codex and Cursor

English · [简体中文](README.zh-CN.md)

This remote MCP server gives Claude, Claude Code, Codex, Cursor and other agents video generation: text to video and image to video, from <!-- prices:start cost model=seedance-2.0-mini resolution=480p seconds=5 -->$0.14<!-- prices:end --> for a 5-second clip (Seedance 2.0 Mini at 480p), sound included.

You ask for a clip in the chat. Your agent gets its exact price first, and our tools tell it to ask you before it makes the clip. It has Seedance, Kling 4.5, MAGI-2, Muse Video 2 and HappyWan. It also makes [whole films](#can-it-make-a-whole-film), from your script.

The server runs on our side: you add one address, `https://loopling.ai/mcp`, and sign in to loopling in your browser. You need no API key.

**In your agent:** [add it](#add-it) · **From your own code:** [API quickstart](https://loopling.ai/developers/docs/quickstart) · **In your browser:** [Playground](https://loopling.ai/developers/playground)

## Add it

| App | Add it | Then sign in |
| --- | --- | --- |
| [Claude Code](docs/claude-code-video-generation.md) | `claude mcp add --transport http --scope user loopling https://loopling.ai/mcp` | Type `/mcp` and pick loopling |
| [Codex](docs/codex-video-generation.md) | `codex mcp add loopling --url https://loopling.ai/mcp` | The page opens by itself |
| [Cursor](docs/cursor-video-generation.md) | [Add to Cursor](https://cursor.com/install-mcp?name=loopling&config=eyJ1cmwiOiJodHRwczovL2xvb3BsaW5nLmFpL21jcCJ9) | Under Customize, in its sidebar |
| VS Code | [Add to VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522loopling%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Floopling.ai%252Fmcp%2522%257D) | At your first message in its chat |
| [Gemini CLI](docs/gemini-cli-video-generation.md) | `gemini extensions install https://github.com/loopling-ai/video-generation-mcp` | Type `/mcp auth loopling` |
| Claude, in the chat | [Add to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=loopling&connectorUrl=https%3A%2F%2Floopling.ai%2Fmcp) | Press Add, then sign in |
| Any other app | `https://loopling.ai/mcp`, a remote server (Streamable HTTP, OAuth) | In the app |

The sign-in is loopling's own page: Continue with Google, or Email me a link, then Allow. A new account starts the same way. You sign in again after 30 days.

Already have the [loopling plugin](https://github.com/loopling-ai/loopling-plugins)? It holds this same server, so you need not add it again.

### With the skill

The [`ai-video` skill](skills/ai-video/SKILL.md) tells your agent how to choose a model and write the prompt, and to ask you before it pays.

- **Codex:** one plugin holds the server and the skill. Run `codex plugin marketplace add loopling-ai/video-generation-mcp`, then `codex plugin add video-generation-mcp@video-generation-mcp`.
- **Gemini CLI:** the extension above holds both.
- **Claude Code, Cursor and others:** `npx skills add loopling-ai/video-generation-mcp`

### For a whole project

Copy the file your app reads into your project. Everyone who opens the project gets the server once they approve it, and signs in to their own account.

| File | App |
| --- | --- |
| [`.mcp.json`](.mcp.json) | Claude Code, VS Code, Copilot CLI |
| [`.cursor/mcp.json`](.cursor/mcp.json) | Cursor |
| [`.vscode/mcp.json`](.vscode/mcp.json) | Older versions of VS Code |
| [`.codex/config.toml`](.codex/config.toml) | Codex |

Codex keeps your own servers in `~/.codex/config.toml`. These are the lines, if you write them yourself:

```toml
[mcp_servers.loopling]
url = "https://loopling.ai/mcp"
```

## Say this

Price a clip, then decide (<!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=5 -->$0.40<!-- prices:end -->):

```text
Price a 5-second clip on Seedance 2.6 Flash at 720p:
a paper boat drifts across a puddle in the rain.
```

Move a picture of your own (<!-- prices:start cost model=kling-4.5 resolution=1080p seconds=5 -->$0.76<!-- prices:end -->):

```text
Make public/product.jpg the first frame of a 5-second clip on Kling 4.5 at 1080p.
The camera moves in slowly; the rest stays as it is.
Tell me the price first, then save the clip as public/product.mp4.
```

Make a whole film from your script (60 seconds cost $18 at 720p, $27 at 1080p):

```text
Make a film from the script in script.md: 60 seconds, upright, at 720p.
Show me the shots and the price before anything is filmed.
```

Compare before you choose (a price costs nothing):

```text
What does a 10-second vertical clip at 1080p cost on Seedance 2.6, on Kling 4.5 and on MAGI-2?
```

## What it can make

One clip at a time, from words, or from words and pictures. These are the models, their sizes, their lengths, and what a second costs:

<!-- prices:start table models=seedance-2.6,seedance-2.6-flash,kling-4.5,muse-video-2,magi-2,happywan,seedance-2.5,seedance-2.5-flash,seedance-2.0,seedance-2.0-fast,seedance-2.0-mini -->
| Model | `model` | 480p | 720p | 1080p | 4K | Length |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Seedance 2.6 | `seedance-2.6` | – | $0.1945 | $0.4790 | $0.7783 | 4–30 s |
| Seedance 2.6 Flash | `seedance-2.6-flash` | $0.0384 | $0.0781 | $0.1571 | – | 4–30 s |
| Kling 4.5 | `kling-4.5` | $0.0377 | – | $0.1516 | – | 3–45 s |
| Muse Video 2 | `muse-video-2` | – | $0.0616 | – | – | 4–30 s |
| MAGI-2 | `magi-2` | – | – | $0.0616 | – | 4–30 s |
| HappyWan | `happywan` | $0.0385 | $0.0770 | $0.1540 | – | 2–45 s |
| Seedance 2.5 | `seedance-2.5` | $0.0791 | $0.1779 | $0.4378 | $0.7035 | 4–30 s |
| Seedance 2.5 Flash | `seedance-2.5-flash` | $0.0517 | $0.1164 | – | – | 4–30 s |
| Seedance 2.0 | `seedance-2.0` | $0.0541 | $0.1164 | $0.2881 | $0.5987 | 4–15 s |
| Seedance 2.0 Fast | `seedance-2.0-fast` | $0.0433 | $0.0931 | – | – | 4–15 s |
| Seedance 2.0 Mini | `seedance-2.0-mini` | $0.0270 | $0.0582 | – | – | 4–15 s |

US dollars per second of video, pay as you go, audio included. From [`/v1/models`](https://loopling.ai/v1/models), read on December 26, 2026.

From January 1, 2027, 00:00 UTC, Kling 4.5 costs $0.0508 a second at 480p and $0.1894 at 1080p, and Muse Video 2 costs $0.0840 a second at 720p.
<!-- prices:end -->

Our API and Playground have the same prices, and the same volume rates. How they compare with the makers' own: [Pricing](https://loopling.ai/developers/pricing).

## What your agent may spend

- **The price comes first.** Your agent gets an exact quote before every clip. A quote costs nothing and makes one clip, and the clip never costs more than its quote. A film's script comes with its exact price, and costs nothing.
- **Let your app ask too.** Our tools tell your agent to ask you before it makes a clip or films anything, but our server can't see your yes. Set your app to ask as well: in [Claude Code](docs/claude-code-video-generation.md#set-what-it-may-spend), [Codex](docs/codex-video-generation.md#set-what-it-may-spend), [Cursor](docs/cursor-video-generation.md#set-what-it-may-spend), [Gemini CLI](docs/gemini-cli-video-generation.md#set-what-it-may-spend). In Claude's own chat, open the loopling connector and choose “Always ask” for `clip_make` and `start_filming` on its Permissions tab, if your plan has it.
- **You can set a limit.** After your first clip or film, [API keys](https://loopling.ai/developers/keys) lists a key named Playground. A spending limit on it stops later clips, and films paid from your balance.
- **You can end it.** Disconnect on your [Agents page](https://loopling.ai/account/agents) ends an app's access.
- **You pay for what is made.** A clip or a film that fails costs nothing. A clip you don't like is still charged. A film you stop costs the seconds already filmed; on a finished one, a new cut, music, voice or caption is free.
- **Your loopling balance pays.** Films use your loopling 1.1 credit first. You add to the balance on [Billing](https://loopling.ai/developers/billing), in your own browser. A first top-up starts at $10. Auto top-up, if you turn it on, can refill it from your card.

## Tools

| Tool | What it does |
| --- | --- |
| `clip_models` | Lists the models, what each one takes and its price a second |
| `clip_quote` | Prices one clip exactly. It charges nothing |
| `clip_make` | Makes the clip whose price you agreed to, and charges it |
| `clip_get` | Says how the clip is doing, then gives its link, good for 7 days. Ask again for a new one |
| `write_script` | Writes a film's script and its exact price. It films nothing |
| `show_film` | Shows the script, how the filming is going, then the film |
| `change_film` | Takes your notes on a script or on a finished film |
| `start_filming` | Makes the film whose price you agreed to, and charges it |
| `cancel_film` | Stops a film. You pay only for the seconds already filmed |
| `list_films` | Lists your films and where each one stands |
| `exports` | Takes files out of a finished film: a vertical clip, a still, a cover |
| `check_balance` | Shows what you can spend on a film |
| `attach` | Gives a link to upload your picture |

What each tool costs, how paying works, and what is sent: [the server's page](https://github.com/loopling-ai/loopling-plugins/blob/main/mcp/README.md).

## Questions

### Can Claude Code make videos?

Yes, once it has a video model. Add this server with one line, sign in, and ask in the chat. Claude Code gets the price first, and can save the finished clip in your project. Step by step: [Claude Code video generation](docs/claude-code-video-generation.md).

### Can Codex make videos?

Yes, the same way: one command adds the server and opens the sign-in. It works in the Codex CLI, its IDE extension and the ChatGPT desktop app, which share one configuration. Step by step: [Codex video generation](docs/codex-video-generation.md).

### How do I add video generation to Cursor?

Press [Add to Cursor](https://cursor.com/install-mcp?name=loopling&config=eyJ1cmwiOiJodHRwczovL2xvb3BsaW5nLmFpL21jcCJ9), confirm, and sign in. Or copy [`.cursor/mcp.json`](.cursor/mcp.json) into your project. Step by step: [Cursor video generation](docs/cursor-video-generation.md).

### How do I use it in Claude's own chat?

Open [Add to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=loopling&connectorUrl=https%3A%2F%2Floopling.ai%2Fmcp), press Add, sign in, and ask in a chat. Claude without a paid plan takes one such connector. On a Team or Enterprise plan, an owner adds it first.

### Is there a free video generation MCP?

Adding this one costs nothing, and neither does asking it for models and prices. A clip is paid from your loopling balance, from <!-- prices:start cost model=seedance-2.0-mini resolution=480p seconds=5 -->$0.14<!-- prices:end --> for 5 seconds.

### Can it turn a picture into a video?

Yes. Your picture can be the first frame of the clip, or show a person or a product that appears in it. Kling 4.5 takes only the first way, MAGI-2 only the second. Give your agent a direct link to the picture, or the file: JPEG, PNG or WebP. The price is the same as for a clip from words.

### Can it make a whole film?

Yes, from 15 seconds to 15 minutes. Give your agent your script, or your whole idea. loopling writes the shots and the exact price, and our tools tell your agent to film nothing before your yes. Then [loopling 1.1](https://loopling.ai/studio-1) makes the film: every shot, the voices, the music and the edit, for $0.30 a second at 720p or $0.45 at 1080p. Step by step in Claude: [Can Claude make a movie?](https://loopling.ai/guides/claude-ai-movie-maker-mcp) From your own code, and up to 40 minutes: [AI film generator API](https://github.com/loopling-ai/ai-film-generator-api).

### Which models does it have?

Seedance 2.6, 2.5 and 2.0 with their Flash, Fast and Mini versions, Kling 4.5, MAGI-2, Muse Video 2 and HappyWan. Sizes, lengths and prices are in [the table](#what-it-can-make). Your agent reads the same list live with `clip_models`.

### Can I call the API instead?

Yes, with an API key and the same balance. The API also takes videos and sounds, extends and edits clips, and has more models: start with the [Quickstart](https://loopling.ai/developers/docs/quickstart). Code for one model: [Seedance](https://github.com/loopling-ai/seedance-api), [Kling 4.5](https://github.com/loopling-ai/kling-4.5-api), [Muse Video 2](https://github.com/loopling-ai/muse-video-2-api). To try a model by hand first, open the [Playground](https://loopling.ai/developers/playground).

## License

[MIT](LICENSE). loopling is independent of the makers of these models, and of Anthropic, OpenAI and Google.
