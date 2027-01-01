# Gemini CLI video generation

**Can Gemini CLI make videos?** Yes: install one extension, sign in, and ask for a clip in the chat.
The exact price comes first, from <!-- prices:start cost model=seedance-2.0-mini resolution=480p seconds=5 -->$0.14<!-- prices:end --> for 5 seconds, and you need no API key.

```bash
gemini extensions install https://github.com/loopling-ai/video-generation-mcp
```

Gemini CLI shows what the extension holds and asks before it installs it: answer `y`. The extension holds loopling's remote MCP server and a skill, which tells Gemini how to choose a model and write the prompt, and to ask you before it pays. It makes clips from words and from pictures, with Seedance, Kling 4.5 and 4.0, Wan 3.0, PixVerse V7, Gemini Omni 1.2 Flash, HappyWan and MAGI, and images with Nano Banana 3 and Seedream.

If you have the `loopling` extension, you have this server already.

## Sign in

1. Start `gemini` and type `/mcp auth loopling`. Answer Yes to its question.
2. loopling's page opens in your browser. Continue with Google, or Email me a link, then press Allow. A new account starts the same way.

## Ask for a first clip

```text
Price an 8-second clip on Gemini Omni 1.2 Flash at 720p:
a paper crane unfolds and flies off a desk.
```

This one costs <!-- prices:start cost model=omni-1.2-flash resolution=720p seconds=8 -->$0.43<!-- prices:end -->. The first time, Gemini gives you a link to add funds, from $10. Say yes to the price, and it makes the clip and gives you its link, good for 7 days.

## Use your own picture

```text
Show the shoe in shoe.jpg on wet city steps at night:
a 5-second clip on Seedance 2.6 Flash at 720p.
Tell me the price first, then save the clip as shoe.mp4.
```

This one costs <!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=5 -->$0.40<!-- prices:end -->. Gemini uploads the picture through a one-time link, or gives you the link to do it yourself. JPEG, PNG and WebP work.

## What a clip costs

A clip costs its price a second times its seconds. 5 seconds on Gemini Omni 1.2 Flash cost <!-- prices:start clip5 model=omni-1.2-flash -->$0.27 at 720p, $0.41 at 1080p and $0.81 at 4K<!-- prices:end -->. A quote costs nothing, and neither does a failed clip. Every model, size and length: [what it can make](../README.md#what-it-can-make).

## Set what it may spend

**In Gemini CLI.** It asks before it runs a server's tool. For `clip_make`, which makes a clip or an image, `start_filming`, which makes a whole film, and `post_film`, which makes a film public, choose **Allow once**: the other Allow choices let later ones through without a question. In YOLO mode it asks about nothing.

**On loopling.** After your first clip, image or film, [API keys](https://loopling.ai/developers/keys) lists a key named Playground. A spending limit on it stops later clips and images, and films paid from your balance.

## If it does not work

### Extension "video-generation-mcp" is already installed

You have it. To get the newest version, run:

```bash
gemini extensions update video-generation-mcp
```

### MCP server 'loopling' not found

The extension is not there yet. Install it with the line at the top, then start `gemini` again.

### `gemini mcp list` says Disconnected

You are not signed in yet. Start `gemini` and type `/mcp auth loopling`.

## Remove it

```bash
gemini extensions uninstall video-generation-mcp
```

Then press Disconnect on your [Agents page](https://loopling.ai/account/agents), which ends its access to your account. A clip already started is still made and charged; a new film can still be cancelled in the [Playground](https://loopling.ai/loopling-1.1/playground) until its last shot is filmed.

Other apps, every price, and more questions: [Video and image generation MCP server](../README.md).
