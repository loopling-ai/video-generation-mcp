# 视频生成 MCP 服务器：Claude Code、Codex、Cursor 里直接用

[English](README.md) · 简体中文

这个远程 MCP 服务器让 Claude、Claude Code、Codex、Cursor 等 AI 助手能生成视频：文字生成视频、图片生成视频，5 秒一段 <!-- prices:start cost model=seedance-2.0-mini resolution=480p seconds=5 -->$0.14<!-- prices:end --> 起（Seedance 2.0 Mini，480p），含声音。

在对话里说要什么就行。助手先给出这一段的准确价格，我们的工具会让它问过你再生成。可选 Seedance、可灵 Kling 4.5、MAGI-2、Muse Video 2 和 HappyWan。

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

想让助手更会选模型、写提示词，再装上 [`ai-video` Skill](skills/ai-video/SKILL.md)：`npx skills add loopling-ai/video-generation-mcp`

## 这样说

先问价，再决定（<!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=5 -->$0.40<!-- prices:end -->）：

```text
用 Seedance 2.6 Flash 做一段 5 秒、720p 的视频，先告诉我价格：
雨中，一只纸船漂过水洼。
```

让自己的图片动起来（<!-- prices:start cost model=kling-4.5 resolution=1080p seconds=5 -->$0.76<!-- prices:end -->）：

```text
把 public/product.jpg 当首帧，用 Kling 4.5 做一段 5 秒、1080p 的视频。
镜头慢慢推近，其他保持不变。
先告诉我价格，再把视频存成 public/product.mp4。
```

先比较，再选（问价不花钱）：

```text
一段 10 秒、1080p 的竖屏视频，用 Seedance 2.6、Kling 4.5 和 MAGI-2 各要多少钱？
```

每个模型的尺寸、时长和每秒价格：[模型与价格](https://loopling.ai/developers/docs/models?lang=zh)。

## 怎么花钱，怎么控制

- **先报价。** 每段生成前都有准确报价。问价不收费，扣费不会超过报价。
- **让应用也问你。** 我们的工具会让助手先问你，但服务器看不到你的回答。请在应用里也设成先询问：[Claude Code](docs/claude-code-video-generation.md#set-what-it-may-spend)、[Codex](docs/codex-video-generation.md#set-what-it-may-spend)、[Cursor](docs/cursor-video-generation.md#set-what-it-may-spend)、[Gemini CLI](docs/gemini-cli-video-generation.md#set-what-it-may-spend)（英文）。
- **可以设上限。** 做过第一段视频后，[API keys](https://loopling.ai/developers/keys?lang=zh) 里会有一个叫 Playground 的密钥。给它设一个花费上限，到了就不再生成。
- **随时断开。** 在 [Agent connections](https://loopling.ai/settings#agents) 里点 Disconnect，这个应用就不能再用你的账户。
- **失败不收费。** 做出来的片段都收费，不满意也一样。
- **从 loopling 余额扣。** 在[账单页](https://loopling.ai/developers/billing?lang=zh)充值，首次 10 美元起。可用银行卡，在中国也可用支付宝或微信支付。

## 工具

| 工具 | 作用 |
| --- | --- |
| `clip_models` | 列出模型、各自能接收什么、每秒价格 |
| `clip_quote` | 给出一段视频的准确价格，不收费 |
| `clip_make` | 按你同意的价格生成这一段，并扣费 |
| `clip_get` | 查进度，做好后给出链接，7 天有效，过期再要一个 |
| `attach` | 给出上传图片的链接 |

## 常见问题

### Claude Code 能生成视频吗？

能，给它加上视频模型就行：用上面那一行添加这个服务器，登录，然后在对话里说。它先报价，也能把做好的视频存进你的项目。一步步的说明：[Claude Code video generation](docs/claude-code-video-generation.md)（英文）。

### 能把图片变成视频吗？

能。图片可以当首帧，也可以让图里的人物或产品出现在视频里。Kling 4.5 只支持前一种，MAGI-2 只支持后一种。把图片的直链或文件给助手，JPEG、PNG、WebP 都行。价格和文字生成视频一样。

### 能做一整部片子吗？

能，15 秒到 15 分钟，在同一个对话里说就行。制作前先报价，通常也会先给你看脚本。

### 可以直接调 API 吗？

可以，用 API Key，余额通用。API 还支持视频和音频输入、续写和编辑，模型也更多：从[快速开始](https://loopling.ai/developers/docs/quickstart?lang=zh)看起。

## 许可

[MIT](LICENSE)。loopling 与这些模型的开发方，以及 Anthropic、OpenAI、Google，都没有隶属关系。
