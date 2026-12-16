# GladeKit Unity MCP（本机最新优化版）

来源：**AIDesktopPet** 工程正在使用的 `Assets/Plugins/GladeKit`（实机已验证 Bridge `8768` 可读写场景）。

相对七个月前 `BlackCat-L/gladeKit-mcp` 仓库版，本包已包含：

| 能力 | 说明 |
|------|------|
| TcpHttpServer | 用原生 TCP 替代 HttpListener，缓解 Domain Reload 后端口不释放 / 断连 |
| 主端口 8768 + 回退 | 依次尝试 8768 → 8769 → 8767 → 8766 → 8765 |
| 端口文件 | 启动后写入 `%TEMP%/gladekit_bridge_port.txt`，MCP 按文件找真实端口 |
| MCP 连接自愈 | 每次请求重读端口；传输失败清连接池并重试；忽略系统 HTTP 代理 |
| 工具精简等 | 沿用优化版：核心工具集、会话隔离、日志限流等 |

详细 TCP 设计见：`GladeKit/TCP_ARCHITECTURE.md`。

---

## 包内容

```
mcp/gladekit-unity/
├── README.md
├── CHANGELOG.md
├── VERSION.txt
├── 检查清单.md
├── cursor-mcp.json.example
├── project-mcp.json.example
└── GladeKit/
    ├── Editor/
    ├── MCP/
    ├── TCP_ARCHITECTURE.md
    └── README.md
```

---

## 前置要求

- Unity **2020.3+**（本机验证：`2022.3.62f3`）
- [uv](https://github.com/astral-sh/uv)（推荐）或 Python 3.8+
- Cursor / Claude Code 等支持 MCP 的客户端

---

## 安装（下载即用）

### 1. 放入 Unity 工程

把本包里的 **`GladeKit` 整个文件夹** 复制到：

```
你的工程/Assets/Plugins/GladeKit/
```

若已有旧版 GladeKit，先备份再覆盖。

打开 / 切回 Unity，等脚本编译完成。Console 应出现类似：

```text
[UnityBridge] ✅ Server started on http://127.0.0.1:8768/
```

（若 8768 被占用，会自动落到回退端口，并以端口文件为准。）

菜单：`Window > GladeKit` / `Window > GladeKit MCP` 可查看状态。

### 2. 安装 MCP Python 依赖

```powershell
cd 你的工程\Assets\Plugins\GladeKit\MCP
uv sync
```

### 3. 配置 Cursor（推荐用户级）

复制 `cursor-mcp.json.example` 的内容到：

`%USERPROFILE%\.cursor\mcp.json`

**把路径改成你机器上的真实 MCP 目录**，例如：

```json
{
  "mcpServers": {
    "gladekit-unity": {
      "command": "uv",
      "args": [
        "run",
        "--directory",
        "D:/company/你的工程/Assets/Plugins/GladeKit/MCP",
        "python",
        "-B",
        "run_server.py"
      ],
      "env": {
        "PYTHONUNBUFFERED": "1"
      }
    }
  }
}
```

也可把 MCP 拷到固定位置 `~/.gladekit/MCP`，`--directory` 指向那里（需与工程内 Editor 配套；**Editor 必须在工程里**）。

### 4. 重启 Cursor

新开 Agent 对话，应能看到 `user-gladekit-unity` 相关工具。

---

## 连接验收（建议按顺序试）

1. Unity 已打开目标工程，Console 有 Bridge started。
2. 在 Cursor 让 AI：查看当前场景层级（`get_scene_hierarchy`）。
3. 可选：创建一个临时 Cube 再删除，确认可写。

注意：工程里若另有服务占用 **8765**（例如热更新 CDN），属正常；GladeKit 默认走 **8768**，不要和 8765 搞混。

---

## 常用操作示例（对 AI 说）

- 「列出当前场景根节点」
- 「找名字里带 Pet 的对象」
- 「在场景里创建一个叫 TestCube 的立方体，放到 0,1,0」
- 「查看 Unity 控制台最近日志」
- 「编译脚本并告诉我有没有错」

---

## 故障排查速查

| 现象 | 处理 |
|------|------|
| Cursor 调工具失败 / 超时 | 确认 Unity 开着；看 Console 是否 Bridge started；重启 Cursor |
| 端口冲突 | 看 `%TEMP%\gladekit_bridge_port.txt` 实际端口；MCP 会自动读该文件 |
| Domain Reload 后偶发断一下 | 新版会重读端口并重试；仍不行则重启 Unity 或 `ForceRestart` Bridge |
| `uv` 找不到 | 安装 uv 后重开终端；或把 uv 加入 PATH |
| 代理导致连不上本机 | 本版 MCP 已 `trust_env=False`，一般可忽略系统代理 |

可选环境变量：

- `UNITY_BRIDGE_URL`：强制指定 Bridge（如 `http://127.0.0.1:8768`）
- `OPENAI_API_KEY`：开启脚本语义搜索排序
- `GLADEKIT_API_KEY`：云端能力（无则本地免费模式）

---

## 版本说明

- **本包**：与 `D:\company\AIDesktopPet\Assets\Plugins\GladeKit` 同步整理，供你检查后再决定是否推 GitHub。
- **勿与** 仅含 Python MCP、无 Editor 的精简拷贝混淆；**完整使用必须带 `GladeKit/Editor`。**
