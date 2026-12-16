# GeneralSkills

精简后的个人 Cursor Skills + GladeKit MCP。

设计原则：**只保留模型够不到的环境/协议/规范**；不堆说明书型 Skill。

## 目录结构

- **Skills**：在 `分类skills/`，文件夹名 `原名__作用简述`
- **MCP**：在 `mcp/`，**一服务一文件夹**（总览 `mcp/README.md`）

```
分类skills/          # Skills（按类型）
  01-开发工作流/ …
  …
  08-MCP服务端/      # 仅索引，实体不在这里

mcp/                 # MCP（按服务）
  README.md          # MCP 总索引
  gladekit-unity/    # GladeKit 完整包（Editor + MCP）
    README.md
    GladeKit/
    *.json.example

REMOVED.md
```

## 安装到 Cursor

把各分类下的 Skill 文件夹复制到 `~/.cursor/skills/`，**建议去掉 `__作用简述` 后缀**（或保留，只要目录内有 `SKILL.md`）。

PowerShell 示例（批量复制并去掉后缀）：

```powershell
$dest = "$env:USERPROFILE\.cursor\skills"
New-Item -ItemType Directory -Force $dest | Out-Null
Get-ChildItem .\分类skills\0*\* -Directory | Where-Object {
  $_.Parent.Name -ne '08-MCP服务端' -and (Test-Path (Join-Path $_.FullName 'SKILL.md'))
} | ForEach-Object {
  $name = ($_.Name -split '__')[0]
  $target = Join-Path $dest $name
  if (Test-Path $target) { Remove-Item $target -Recurse -Force }
  Copy-Item $_.FullName $target -Recurse
  Write-Host "installed $name"
}
```

### GladeKit MCP

完整说明见 **`mcp/gladekit-unity/README.md`**。

简要：把 `mcp/gladekit-unity/GladeKit` 拷到工程 `Assets/Plugins/GladeKit`，按 `cursor-mcp.json.example` 配 Cursor，`uv sync` 后重启。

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

### 08-MCP服务端（索引）

| MCP | 作用 | 路径 |
|-----|------|------|
| `gladekit-unity` | Cursor 操控 Unity 编辑器 | `mcp/gladekit-unity/` |

