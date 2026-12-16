---
name: blender-mcp-setup
description: 在本机安装、配置、排查 Blender MCP，让 WorkBuddy / Cursor / Trae 等 AI 客户端直接操控 Blender。当用户提出"让 AI 连 Blender""装 Blender MCP""AI 操控 Blender 建模""Blender 插件怎么启用""端口 9876 连不上""MCP 连通测试"等需求，或需要对 Blender ↔ AI 客户端链路做健康检查与故障排查时使用本技能。
agent_created: true
---

# Blender MCP 安装与连通

## Overview

把本机 Blender 变成 AI 可操控的 3D 工作站：Blender 侧装一个插件（内置 socket 服务，默认端口 9876），AI 客户端侧通过 `uvx mcp-for-blender` 起一个 MCP 服务端做桥接。装好之后可在对话中直接建模、改材质、调相机、执行任意 bpy 代码。

## 何时使用

- 用户要在本机从零搭建 Blender MCP（WorkBuddy / Cursor / Trae / Claude 任一客户端）
- 用户报告"AI 连不上 Blender""连接被拒绝""spawn uvx ENOENT""端口被占用"等故障
- 需要验证链路是否正常（探端口、模拟 MCP 客户端调用）
- 需要说明费用边界（免费核心 vs Premium 高级功能）

## 第 0 步：先跑自检，别盲目重装

```bash
python <skill-dir>/scripts/check_blender_mcp.py          # 基础检查：Blender / uvx / 插件文件 / 端口
python <skill-dir>/scripts/check_blender_mcp.py --full   # 追加端到端调用（initialize → tools/list → get_scene_info）
```

若 Python 不在 PATH，用托管解释器 `C:/Users/<用户名>/.workbuddy/binaries/python/versions/<版本>/python.exe`。

按输出提示跳到对应步骤，已通过的环节不要重复操作。

## 第 1 步：安装 uv（缺 uvx 时）

```powershell
winget install --id=astral-sh.uv -e --accept-source-agreements --accept-package-agreements
```

winget 不可用或被安全策略拦截时，**先下载再以文件方式执行**官方脚本（直接 `irm ... | iex` 管道常被拦）：

```powershell
Invoke-WebRequest -Uri "https://astral.sh/uv/install.ps1" -OutFile "$env:TEMP\uv_install.ps1" -UseBasicParsing
powershell -ExecutionPolicy Bypass -File "$env:TEMP\uv_install.ps1"
```

安装位置：`C:\Users\<用户名>\.local\bin\uvx.exe`。装完用 `uv --version` 确认。

## 第 2 步：安装 Blender 插件

```powershell
uvx mcp-for-blender install-addon
```

自动探测失败或装了多个 Blender 版本时，显式指定插件目录（按实际版本号改）：

```powershell
$dir = "$env:APPDATA\Blender Foundation\Blender\5.2\scripts\addons"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
uvx mcp-for-blender install-addon --addons-dir $dir
```

## 第 3 步：在 Blender 中启用插件（必须用户手动点）

AI 无法代替点击 GUI，要明确告知用户路径：

1. 编辑 → 偏好设置
2. 左侧 **「插件」**（Blender 5.x 中文名；4.x 及更早叫"附加组件"）
3. 搜索框输入 `MCP`
4. 勾选 **「界面: MCP for Blender」**，勾选即自动启动服务

> 官方一键安装器在 Blender 开着时不会自动启用插件，必须手动勾选。

## 第 4 步：配置 AI 客户端

### WorkBuddy

写入 `C:\Users\<用户名>\.workbuddy\mcp.json`（注意是 `mcp.json`，不是 `.mcp.json`）：

```json
{
  "mcpServers": {
    "blender": {
      "command": "C:\\Users\\<用户名>\\.local\\bin\\uvx.exe",
      "args": ["mcp-for-blender"],
      "env": {
        "BLENDER_HOST": "localhost",
        "BLENDER_PORT": "9876"
      }
    }
  }
}
```

之后必须：**彻底退出客户端（系统托盘）再重开** → 连接器管理 → 自定义连接器 → 给 blender 点**信任**。

### Cursor / Trae

设置 → MCP → 添加（Cursor 也可用项目内 `.cursor/mcp.json`）：

```json
{
  "mcpServers": {
    "blender": {
      "command": "cmd",
      "args": ["/c", "uvx", "mcp-for-blender"]
    }
  }
}
```

Windows 上用 `cmd /c` 包装，或直接写 uvx.exe 完整路径（GUI 客户端不继承终端 PATH）。

## 第 5 步：验证

- Blender 侧：3D 视图按 `N` → MCP for Blender 标签页 → 显示 **"✓ Connected on port 9876"**
- 客户端侧：让 AI 说"获取当前 Blender 场景信息"，能返回物体清单即通
- 无客户端时：`python scripts/check_blender_mcp.py --full`

## 环境事实与版本坑

| 事实 | 说明 |
|---|---|
| 默认端口 | 9876（插件面板可改，需同步改配置里的 `BLENDER_PORT`） |
| 运行模式 | **必须 GUI**。插件拒绝在 `blender -b` 下启动服务（定时器不触发，命令会永远排队） |
| 插件中文名 | Blender 5.x 叫「插件」，4.x 叫「附加组件」 |
| 仓库变迁 | `ahujasid/blender-mcp` 已改名 `ahujasid/mcp-for-blender`，PyPI 包 `mcp-for-blender`（旧名仍兼容） |
| 工具集 | 9 个：get_scene_info、execute_blender_code、look、generate_3d、search_assets、import_asset、get_addon_status、disable_telemetry、record_trajectory_feedback |
| 费用 | 项目 MIT 免费、核心工具免费；generate_3d 与部分资产库集成需 Premium 或第三方 API key |
| 并发 | 同一时间只在一个客户端里启用 MCP，多客户端会抢端口 |

## 常见故障速查

| 现象 | 处理 |
|---|---|
| Connection refused | Blender 没开 / 插件没启用 / 服务没起。开 Blender，N 面板看 Connected |
| `spawn uvx ENOENT` | 配置里 command 改成 uvx.exe 完整路径，或 `cmd /c` 包装，然后彻底重启客户端 |
| 端口 9876 被占用 | 只留一个客户端；或改端口并同步两端配置 |
| 首个命令超时 | 已知小毛病，原样重发一次 |
| Blender 关了之后 | 连接断开，重开 Blender（自动监听）即恢复，配置不用动 |
| "couldn't check for updates" | 插件更新检查连不上官方服务器，无害 |
| 无界面批处理需求 | 不用 MCP，改用 `blender -b -P script.py`（bpy 脚本链路，与 MCP 并存不冲突） |

安全提醒：`execute_blender_code` 等于让 AI 在 Blender 里跑任意 Python，重要工程先保存。

## Resources

- `scripts/check_blender_mcp.py` — 环境自检脚本：检查 Blender 安装、uvx、插件文件、端口监听，`--full` 追加完整 MCP 协议调用测试
- `references/setup-guide.md` — 完整安装使用教程（含原理图解、三端配置、FAQ、文件路径速查）
