# GeneralSkills

精简后的个人 Cursor Skills + GladeKit MCP。

设计原则：**只保留模型够不到的环境/协议/规范**；不堆说明书型 Skill。

## 目录结构

所有 Skill / MCP **按分类放在** `分类skills/` 下，文件夹名格式：`原名__作用简述`。

```
分类skills/
  01-开发工作流/
    auto-agent__多文件长任务自动开发流程/
    prompt-optimize-then-code__改代码前先优化需求提示词/
    pm-perspective__产品经理视角需求与优先级/
    playwright-cli__浏览器自动化与-E2E/
  02-Unity与Blender/
    code-review-unity__Unity-C#-性能与生命周期审查/
    blender-maker__Blender-bpy-建模与渲染工作流/
    blender-mcp-setup__Blender-MCP-安装配置排查/
  03-Git与源码/
    git__日常-Git-提交分支合并/
    git-workflows__高级-Git（rebase---冲突---worktree）/
    github-code-interpreter__GitHub-仓库源码解读报告/
  04-飞书协作/
    lark-shared__飞书-CLI-登录与权限基础/
    lark-im__飞书即时消息/
    lark-doc__飞书云文档读写/
    lark-drive__飞书云空间文件/
    lark-sheets__飞书电子表格/
    lark-base__飞书多维表格-Base/
    lark-calendar__飞书日历与会议室/
    lark-contact__飞书通讯录查人/
    lark-mail__飞书邮箱/
    lark-minutes__飞书妙记音视频纪要/
    lark-task__飞书任务清单/
    lark-vc__飞书历史会议与纪要/
    lark-wiki__飞书知识库/
  05-文档图像与搜索/
    tavily__联网搜索与事实核查/
    doubao-vision__豆包看图---图片-OCR/
    moark-ocr__图片-OCR-识别/
    moark-doc-extraction__PDF---DOCX-文字提取/
    opendataloader-pdf__PDF-转-Markdown---JSON/
    paper-interpreter__arXiv-论文下载与解读/
    mermaid__流程图---架构图-Mermaid/
    huo15-mind-map__思维导图生成导出/
  06-写作表达/
    remove-ai-flavor__去-AI-腔改写文案/
    prompt-optimizer__通用提示词优化/
  07-游戏策划/
    game-designer-toolkit__GDD---关卡---系统设计工具箱/
    game-plan__商业级游戏策划全流程/
  08-MCP服务端/
    gladekit-unity__Cursor-操控-Unity-编辑器（MCP）/
mcp/mcp.json.example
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

1. 复制 `分类skills/08-MCP服务端/gladekit-unity__*` → `~/.gladekit/MCP`
2. 参考 `mcp/mcp.json.example` 写入 `~/.cursor/mcp.json`
3. 在 MCP 目录执行 `uv sync`；Unity 启用 GladeKit 插件后重启 Cursor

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

> MCP 实体目录：`mcp/gladekit-unity/`（见 `mcp/README.md`）。
