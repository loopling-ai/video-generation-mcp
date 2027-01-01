# 视频和图片生成 MCP 服务器：Claude Code、Codex、Cursor 里直接用

[English](README.md) · 简体中文

这个远程 MCP 服务器让 Claude、Claude Code、Codex、Cursor 等 AI 助手能生成视频和图片：文字生成视频、图片生成视频，5 秒一段 <!-- prices:start cost model=seedance-2.0-mini resolution=480p seconds=5 -->$0.14<!-- prices:end --> 起（Seedance 2.0 Mini，480p），含声音；图片一张 <!-- prices:start image model=seedream-5.0-flash size=2K -->$0.0138<!-- prices:end --> 起（Seedream 5.0 Flash）。

在对话里说要什么就行。助手先给出准确价格，我们的工具会让它问过你再生成。视频可选 Seedance、可灵 Kling 4.5 和 4.0、Wan 3.0、PixVerse V7、Gemini Omni 1.2 Flash、HappyWan 和 MAGI，图片可选 Nano Banana 3 和 Seedream。也能按你的剧本拍[一整部片子](#能做一整部片子吗)。

服务器由 loopling 托管：添加地址 `https://loopling.ai/mcp`，在浏览器里登录 loopling，不需要 API Key。

## 添加

| 应用 | 怎么添加 | 怎么登录 |
| --- | --- | --- |
| [Claude Code](docs/claude-code-video-generation.md) | `claude mcp add --transport http --scope user loopling https://loopling.ai/mcp` | 输入 `/mcp`，选 loopling |
| [Codex](docs/codex-video-generation.md) | `codex mcp add loopling --url https://loopling.ai/mcp` | 登录页自动打开 |
| [Cursor](docs/cursor-video-generation.md) | [添加到 Cursor](https://cursor.com/install-mcp?name=loopling&config=eyJ1cmwiOiJodHRwczovL2xvb3BsaW5nLmFpL21jcCJ9) | 侧边栏的 Customize 里 |
| VS Code | [添加到 VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522loopling%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Floopling.ai%252Fmcp%2522%257D) | 第一次对话时 |
| [Gemini CLI](docs/gemini-cli-video-generation.md) | `gemini extensions install https://github.com/loopling-ai/video-generation-mcp` | 输入 `/mcp auth loopling` |
| Claude 对话 | [添加到 Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=loopling&connectorUrl=https%3A%2F%2Floopling.ai%2Fmcp) | 点 Add，再登录 |
| 其他应用 | `https://loopling.ai/mcp`，远程服务器（Streamable HTTP，OAuth） | 在应用里 |

登录页是 loopling 自己的：选 Continue with Google 或 Email me a link，再点 Allow。新账户也这样开通。30 天后需要重新登录。

在云端机器上，浏览器登录传不回来，就改用 [API Key](https://loopling.ai/developers/docs/apps?lang=zh#sec-assistants)。

想让助手更会选模型、写提示词，再装上 [`ai-video` Skill](skills/ai-video/SKILL.md)：`npx skills add loopling-ai/video-generation-mcp`

## 这样说

先问价，再决定（<!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=5 -->$0.40<!-- prices:end -->）：

```text
用 Seedance 2.6 Flash 做一段 5 秒、720p 的视频，先告诉我价格：
雨中，一只纸船漂过水洼。
```

做一张图片（<!-- prices:start image model=nano-banana-3 size=1K -->$0.0258<!-- prices:end -->）：

```text
用 Nano Banana 3 给落地页最上面做一张 1K、16:9 的图片：
黄昏，下过雨的街道，水面上漂着一只红色纸船。
先告诉我价格，再把图片存进 public/。
```

让自己的图片，或者刚做好的那张动起来（<!-- prices:start cost model=kling-4.5 resolution=1080p seconds=5 -->$0.70<!-- prices:end -->）：

```text
把 public/product.jpg 当首帧，用 Kling 4.5 做一段 5 秒、1080p 的视频。
镜头慢慢推近，其他保持不变。
先告诉我价格，再把视频存成 public/product.mp4。
```

按剧本拍一整部片子（60 秒，720p 是 $18，1080p 是 $27）：

```text
按 script.md 里的剧本拍一部片子：60 秒，竖屏，720p。
开拍前先给我看分镜和价格。
```

每个视频和图片模型的尺寸、时长和价格：[模型与价格](https://loopling.ai/developers/docs/models?lang=zh)。

## 怎么花钱，怎么控制

- **先报价。** 每段视频、每张图片生成前都有准确报价。问价不收费，扣费不会超过报价。片子的脚本和它的准确报价也不收费。
- **让应用也问你。** 生成、开拍或发布前，我们的工具都会让助手先问你，但服务器看不到你的回答。请在应用里也设成先询问：[Claude Code](docs/claude-code-video-generation.md#set-what-it-may-spend)、[Codex](docs/codex-video-generation.md#set-what-it-may-spend)、[Cursor](docs/cursor-video-generation.md#set-what-it-may-spend)、[Gemini CLI](docs/gemini-cli-video-generation.md#set-what-it-may-spend)（英文）。在 Claude 对话里，打开 loopling 连接器的 Permissions 页，给 `clip_make`、`start_filming` 和 `post_film` 选 “Always ask”（看你的套餐有没有这一项）。
- **可以设上限。** 做过第一段视频、第一张图片或第一部片子后，[API keys](https://loopling.ai/developers/keys?lang=zh) 里会有一个叫 Playground 的密钥。给它设一个花费上限，到了就不再生成视频和图片，也不再从余额拍片。
- **随时断开。** 在 [Agents 页面](https://loopling.ai/account/agents?lang=zh)点 Disconnect，这个应用就不能再用你的账户。
- **失败不收费。** 做出来的视频和图片都收费，不满意也一样。片子中途停下，只收已经拍好的秒数；拍完以后，重新剪辑、换音乐、换配音、改字幕都免费。
- **从 loopling 余额扣。** 拍片先用 loopling 1.1 的额度，再用余额。在[账单页](https://loopling.ai/developers/billing?lang=zh)充值，首次 10 美元起。可用银行卡，在中国也可用微信支付。

## 工具

| 工具 | 作用 |
| --- | --- |
| `clip_models` | 列出视频和图片模型、各自能接收什么、价格 |
| `clip_quote` | 给出一段视频或一张图片的准确价格，不收费 |
| `clip_make` | 按你同意的价格生成这段视频或这张图片，并扣费 |
| `clip_get` | 查进度，做好后给出链接，7 天有效，过期再要一个 |
| `write_script` | 写出片子的脚本和准确报价，不拍摄 |
| `show_film` | 先给你看脚本，再看拍摄进度，最后是成片 |
| `change_film` | 接收你对脚本或成片的修改意见 |
| `start_filming` | 按你同意的价格拍这部片子，并扣费 |
| `cancel_film` | 停下一部片子，只收已经拍好的秒数 |
| `list_films` | 列出你的片子和各自的进度 |
| `exports` | 从成片里取文件：竖版片段、剧照、封面 |
| `show_community` | 看你的哪些片子在 [loopling Community](https://loopling.ai/community?lang=zh) 上，别人能读到什么 |
| `post_film` | 按你的要求把成片发到那里，或撤下来，不收费 |
| `check_balance` | 看拍片还能花多少 |
| `attach` | 给出上传图片的链接 |

## 常见问题

### Claude Code 能生成视频吗？

能，给它加上视频模型就行：用上面那一行添加这个服务器，登录，然后在对话里说。它先报价，也能把做好的视频存进你的项目。一步步的说明：[Claude Code video generation](docs/claude-code-video-generation.md)（英文）。

### Claude Code 能生成图片吗？

能，还是这个服务器：用 Nano Banana 3 或 Seedream，从文字生成，或者从你自己的图片改。它先报价，也能把图片存进你的项目，或者直接当成视频的首帧。

### 能把图片变成视频吗？

能。图片可以当首帧，也可以让图里的人物或产品出现在视频里。Kling 4.5 只支持前一种，MAGI-2 只支持后一种。把图片的直链或文件给助手，JPEG、PNG、WebP 都行。价格和文字生成视频一样。

### 能做一整部片子吗？

能，15 秒到 15 分钟。把剧本或完整的想法交给助手，loopling 先写出分镜和准确报价，我们的工具会让助手等你同意了再开拍。然后由 [loopling 1.1](https://loopling.ai/loopling-1.1?lang=zh) 拍完整部片子：每个镜头、配音、音乐和剪辑都在内，720p 每秒 $0.30，1080p 每秒 $0.45。用代码调用，最长 40 分钟：[AI film generator API](https://github.com/loopling-ai/ai-film-generator-api)（英文）。

### 可以直接调 API 吗？

可以，用 API Key，余额通用。API 还支持视频和音频输入、续写和编辑：从[快速开始](https://loopling.ai/developers/docs/quickstart?lang=zh)看起。

## 许可

[MIT](LICENSE)。loopling 与这些模型的开发方，以及 Anthropic、OpenAI、Google，都没有隶属关系。
