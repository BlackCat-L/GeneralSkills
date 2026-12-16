# cursor-skills-kit

精简后的个人 Cursor Skills + GladeKit MCP，适合换机同步。

设计原则：**只保留模型够不到的环境/协议/规范**；不堆说明书型 Skill。

## 目录

| 路径 | 说明 |
|------|------|
| `skills/` | **35** 个 Skill（复制到 `~/.cursor/skills`） |
| ``mcp/gladekit-unity/`` | Unity MCP 服务端（复制到 ``~/.gladekit/MCP``） |
| ``分类skills/`` | 分类索引（不重复存文件） |
| ``REMOVED.md`` | 已删除清单与原因 |

## 快速安装

1. 将 ``skills/*`` 复制到 ``~/.cursor/skills``
2. 将 ``mcp/gladekit-unity`` 复制到 ``~/.gladekit/MCP``，按 ``mcp/mcp.json.example`` 配置 Cursor，并执行 ``uv sync``
3. Unity 工程启用 GladeKit 插件后重启 Cursor

## 分类一览

### 01-开发工作流

| Skill | 作用 |
|-------|------|
| `auto-agent` | 多文件长任务自动开发流程 |
| `prompt-optimize-then-code` | 改代码前先优化需求提示词 |
| `pm-perspective` | 产品经理视角需求与优先级 |
| `playwright-cli` | 浏览器自动化与 E2E |

### 02-Unity与Blender

| Skill | 作用 |
|-------|------|
| `code-review-unity` | Unity C# 性能与生命周期审查 |
| `blender-maker` | Blender bpy 建模与渲染工作流 |
| `blender-mcp-setup` | Blender MCP 安装配置排查 |

### 03-Git与源码

| Skill | 作用 |
|-------|------|
| `git` | 日常 Git 提交分支合并 |
| `git-workflows` | 高级 Git（rebase / 冲突 / worktree） |
| `github-code-interpreter` | GitHub 仓库源码解读报告 |

### 04-飞书协作

| Skill | 作用 |
|-------|------|
| `lark-shared` | 飞书 CLI 登录与权限基础 |
| `lark-im` | 飞书即时消息 |
| `lark-doc` | 飞书云文档读写 |
| `lark-drive` | 飞书云空间文件 |
| `lark-sheets` | 飞书电子表格 |
| `lark-base` | 飞书多维表格 Base |
| `lark-calendar` | 飞书日历与会议室 |
| `lark-contact` | 飞书通讯录查人 |
| `lark-mail` | 飞书邮箱 |
| `lark-minutes` | 飞书妙记音视频纪要 |
| `lark-task` | 飞书任务清单 |
| `lark-vc` | 飞书历史会议与纪要 |
| `lark-wiki` | 飞书知识库 |

### 05-文档图像与搜索

| Skill | 作用 |
|-------|------|
| `tavily` | 联网搜索与事实核查 |
| `doubao-vision` | 豆包看图 / 图片 OCR |
| `moark-ocr` | 图片 OCR 识别 |
| `moark-doc-extraction` | PDF / DOCX 文字提取 |
| `opendataloader-pdf` | PDF 转 Markdown / JSON |
| `paper-interpreter` | arXiv 论文下载与解读 |
| `mermaid` | 流程图 / 架构图 Mermaid |
| `huo15-mind-map` | 思维导图生成导出 |

### 06-写作表达

| Skill | 作用 |
|-------|------|
| `remove-ai-flavor` | 去 AI 腔改写文案 |
| `prompt-optimizer` | 通用提示词优化 |

### 07-游戏策划

| Skill | 作用 |
|-------|------|
| `game-designer-toolkit` | GDD / 关卡 / 系统设计工具箱 |
| `game-plan` | 商业级游戏策划全流程 |

### 08-MCP服务端

| Skill | 作用 |
|-------|------|
| `gladekit-unity` | Cursor 操控 Unity 编辑器（MCP） |

