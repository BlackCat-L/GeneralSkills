# Blender MCP 安装使用连通教程

> 让 AI（WorkBuddy / Trae / Cursor / Claude 等）在对话中直接操控本机 Blender：建模、改材质、打光、调相机、执行任意 Python。
>
> 本文基于 **Blender 5.2.2 LTS + Windows** 全程实测编写（2026-10-21），所用方案为开源项目 **MCP for Blender**（MIT 协议，GitHub 约 3 万星）。

---

## 一、效果与原理

装好后，你可以在 AI 客户端里直接用中文下指令：

- "在 Blender 里建个低多边形地形"
- "把相机架到能俯视全场景的位置"
- "给所有物体加统一的灰色材质"
- "建个地球模型，缓慢自转，导出 120 帧动画"

**架构是两端结构：**

| 组件 | 位置 | 作用 |
|---|---|---|
| Blender 插件（addon） | 装在 Blender 里 | 开一个 TCP socket 服务，默认端口 **9876**，负责真正执行命令 |
| MCP 服务端 | 由 uvx 运行 | 把 AI 客户端的工具调用翻译成命令，通过 stdio 与客户端通信 |

数据流：**AI 客户端 → MCP 服务端（stdio）→ localhost:9876 → Blender 插件执行**

---

## 二、环境要求

| 项目 | 要求 |
|---|---|
| Blender | 3.0 或更高版本（本文用 5.2.2 LTS） |
| 系统 | Windows / macOS / Linux（本文为 Windows） |
| uv 包管理器 | 必需，MCP 服务端靠它运行 |
| 网络 | 仅首次安装需要（下载 uvx 包） |
| 运行模式 | **Blender 必须 GUI 模式打开**（原因见 FAQ） |

---

## 三、安装（四步）

### 第 1 步：安装 uv

Windows 推荐用 winget：

```powershell
winget install --id=astral-sh.uv -e --accept-source-agreements --accept-package-agreements
```

winget 不可用时，用官方脚本（**先下载再以文件方式执行**，直接 `irm ... | iex` 管道会被部分环境的安全策略拦截）：

```powershell
Invoke-WebRequest -Uri "https://astral.sh/uv/install.ps1" -OutFile "$env:TEMP\uv_install.ps1" -UseBasicParsing
powershell -ExecutionPolicy Bypass -File "$env:TEMP\uv_install.ps1"
```

装完确认（uvx.exe 一般在 `C:\Users\<用户名>\.local\bin\`）：

```powershell
uv --version
```

### 第 2 步：安装 Blender 插件

一条命令自动安装（会把插件复制进 Blender 用户插件目录）：

```powershell
uvx mcp-for-blender install-addon
```

装了多个 Blender 版本、或自动探测失败时，手动指定插件目录（按需改版本号）：

```powershell
$dir = "$env:APPDATA\Blender Foundation\Blender\5.2\scripts\addons"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
uvx mcp-for-blender install-addon --addons-dir $dir
```

> 注意：安装时如果 Blender 正开着，官方安装器不会自动启用插件，需要手动勾选（下一步）。

### 第 3 步：在 Blender 中启用插件

1. 顶部菜单：**编辑 → 偏好设置**
2. 左侧点 **「插件」**（Blender 5.x 中文界面叫"插件"，4.x 及更早叫"附加组件"）
3. 左上角搜索框输入 `MCP`
4. 勾选 **「界面: MCP for Blender」**

勾选后服务**自动启动**（插件默认开启 Auto-Start）。列表里其他插件的勾选状态与 MCP 无关，不用动。

### 第 4 步：确认服务已启动

- 鼠标移入 3D 视图，按 **`N`** 打开右侧边栏
- 找到 **MCP for Blender** 标签页
- 显示 **"✓ Connected on port 9876"** 即成功
- 若未自动连接，点面板里的 **Connect to Claude** 按钮（名字带 Claude，但对所有客户端通用）

---

## 四、客户端配置

### WorkBuddy

编辑 `C:\Users\<用户名>\.workbuddy\mcp.json`（注意是 `mcp.json`，不是 `.mcp.json`）：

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

`command` 建议写 **uvx.exe 完整路径**——GUI 客户端不继承终端的 PATH，只写 `uvx` 会报 `spawn uvx ENOENT`。

保存后：

1. 从系统托盘**彻底退出** WorkBuddy 再重新打开（仅关窗口不算，读不到新配置）
2. 连接器管理 → 自定义连接器 → 给 **blender** 点**信任**

### Cursor

Settings → MCP → Add new global MCP server（或在项目根目录建 `.cursor/mcp.json`）：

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

Windows 上用 `cmd /c` 包装；也可以和 WorkBuddy 一样直接写 uvx.exe 完整路径。

### Trae

设置 → MCP → 添加，粘贴同样的 JSON 即可。

> **通用规则：同一时间只在一个客户端里启用 Blender MCP**，多个客户端同时连会抢端口导致冲突。

---

## 五、验证连通

### 方法 A：在 AI 客户端里直接问

配置生效后直接对 AI 说："获取当前 Blender 场景信息"——能返回场景里的物体清单即连通。

### 方法 B：命令行探测（不需要 AI 客户端）

先探端口：

```powershell
python -c "import socket; s=socket.socket(); s.settimeout(3); s.connect(('127.0.0.1',9876)); print('PORT_OPEN'); s.close()"
```

输出 `PORT_OPEN` 说明 Blender 侧服务正常。再做完整协议测试（initialize → tools/list → tools/call），脚本见附录。

---

## 六、使用：工具清单与示例

连接后 MCP 提供 9 个工具：

| 工具 | 作用 |
|---|---|
| `get_scene_info` | 读取场景：物体、坐标、尺寸、拓扑健康度 |
| `execute_blender_code` | 在 Blender 里执行任意 Python（bpy / bmesh / mathutils） |
| `look` | 调整与查询视角 |
| `generate_3d` | AI 文生 3D 模型（需 Premium） |
| `search_assets` / `import_asset` | 资产搜索与导入（部分需 Premium / API key） |
| `get_addon_status` / `disable_telemetry` / `record_trajectory_feedback` | 状态查询与设置 |

**日常使用示例：**

- "看看现在场景里有什么"
- "建个球体放在立方体上方，改成红色金属材质"
- "把相机拉远，截一张当前视口图"
- "运行这段 Python：`import bpy; print(len(bpy.data.objects))`"

---

## 七、收费说明

| 部分 | 费用 |
|---|---|
| MCP for Blender 项目本身（插件 + 服务端） | **免费**（MIT 开源），无需订阅、无需 API key |
| 9 个核心工具（场景读取、代码执行、视角控制等） | **免费** |
| `generate_3d` 等 AI 生成、部分资产库集成 | 插件 Premium 订阅或第三方平台 API key（可选） |

Poly Haven 的资产本身是 CC0 免费素材，不走插件集成也可以手动下载导入，零成本。

---

## 八、常见问题（FAQ）

**Q1：插件拒绝在 `blender -b` 后台模式启动服务？**
这是刻意设计——后台模式下 Blender 定时器不触发，socket 收到的命令会永远排队不执行，所以必须 GUI 模式。需要无界面批处理时用另一条链路：`blender -b -P script.py`，两条链路互不冲突。

**Q2：连接被拒绝（Connection refused）？**
Blender 没打开，或插件未启用/服务未启动。打开 Blender，按 `N` 确认面板显示 Connected。

**Q3：报 `spawn uvx ENOENT`？**
客户端读不到 PATH 里的 uvx。把配置里的 `command` 改成 uvx.exe 完整路径，或用 `cmd /c` 包装；改完彻底重启客户端。

**Q4：端口 9876 被占用？**
检查是否多个客户端同时连了 MCP，只保留一个；或在插件面板改端口，并同步修改配置里的 `BLENDER_PORT`。

**Q5：第一个命令超时失败？**
已知小毛病，原样重发一次通常即好。

**Q6：Blender 关闭之后会怎样？**
MCP 连接随之断开。重新打开 Blender（插件默认自动监听）即恢复，客户端配置不用动。

**Q7：插件面板显示 "couldn't check for updates"？**
只是插件检查更新时连不上官方服务器（网络原因），无害，忽略即可。

**Q8：安全注意事项？**
`execute_blender_code` 等于让 AI 在你的 Blender 里运行任意代码。重要工程先保存；执行来源不明的脚本前过一眼内容。

---

## 九、文件位置速查

| 内容 | 路径 |
|---|---|
| Blender 主程序 | `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe` |
| uv / uvx | `C:\Users\<用户名>\.local\bin\` |
| MCP 插件 | `%APPDATA%\Blender Foundation\Blender\5.2\scripts\addons\blender_mcp.py` |
| WorkBuddy 配置 | `C:\Users\<用户名>\.workbuddy\mcp.json` |
| Cursor 项目配置 | `<项目目录>/.cursor/mcp.json` |
| 默认端口 | 9876 |

---

## 参考链接

- 项目仓库：https://github.com/ahujasid/mcp-for-blender （原 `ahujasid/blender-mcp`，旧包名仍兼容）
- 官网与教程：https://mcp-for-blender.com
- uv 文档：https://docs.astral.sh/uv/

---

## 附录：命令行连通测试脚本

以下脚本模拟 MCP 客户端，完整走一遍 握手 → 工具列表 → 调用 Blender，无需任何 AI 客户端即可验证全链路。保存为 `mcp_client_test.py`，用 `python mcp_client_test.py` 运行：

```python
import json
import os
import queue
import subprocess
import threading

UVX = r"C:\Users\<用户名>\.local\bin\uvx.exe"
env = dict(os.environ)
env["BLENDER_HOST"] = "localhost"
env["BLENDER_PORT"] = "9876"

proc = subprocess.Popen(
    [UVX, "mcp-for-blender"],
    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    text=True, bufsize=1, env=env,
)

stdout_q = queue.Queue()
threading.Thread(target=lambda: [stdout_q.put(l) for l in proc.stdout], daemon=True).start()

def send(obj):
    proc.stdin.write(json.dumps(obj) + "\n")
    proc.stdin.flush()

def recv(timeout=90):
    line = stdout_q.get(timeout=timeout)
    return json.loads(line.strip()) if line and line.strip() else recv(timeout)

# 1. MCP 握手
send({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2024-11-05", "capabilities": {},
    "clientInfo": {"name": "link-test", "version": "1.0"}}})
print("INIT:", recv()["result"]["serverInfo"])

# 2. 完成握手
send({"jsonrpc": "2.0", "method": "notifications/initialized"})

# 3. 工具列表
send({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
tools = recv()["result"]["tools"]
print("TOOLS:", ", ".join(t["name"] for t in tools))

# 4. 真实调用：读取场景
send({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
      "params": {"name": "get_scene_info", "arguments": {}}})
print("SCENE:", recv()["result"]["content"][0]["text"][:300])

proc.terminate()
```

**实现要点**：Windows 上 `select` 不能用于管道，读 MCP stdio 输出必须用**读取线程 + 队列**，否则会报 `WinError 10038`。

预期输出：serverInfo 显示 `MCP for Blender 1.30.0`，工具列表 9 个，最后打印出 Blender 真实场景内容——三样齐了即全链路打通。
