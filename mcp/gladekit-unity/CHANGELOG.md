# 相对旧仓库 `BlackCat-L/gladeKit-mcp`（约 2026-05）的变更

旧仓库已是「相对官方」的优化版（工具精简、日志限流、会话隔离等）。  
**本包 = 旧优化版之上，你们后续真正在用的稳定连接版。**

## Editor（C#）

| 项 | 旧仓库版 | 本包（当前工程版） |
|----|----------|-------------------|
| HTTP 实现 | `HttpListener`（HTTP.SYS） | `TcpHttpServer`（原生 TCP） |
| 默认端口 | 固定 `8765` | 主端口 `8768` |
| 端口占用 | 延迟重试同一端口 | 多端口回退：8768→8769→8767→8766→8765 |
| 端口发现 | 无 | 写入 `%TEMP%/gladekit_bridge_port.txt` |
| Domain Reload | 易出现端口不释放 / 假死 | TCP 同步释放 + Reload 后重启 |

详见 `GladeKit/TCP_ARCHITECTURE.md`。

## MCP（Python）

| 项 | 旧仓库版 | 本包 |
|----|----------|------|
| 默认 Bridge | `localhost:8765` | `127.0.0.1:8768`（或读端口文件） |
| URL 解析 | 启动时固定 | **每次请求** `current_bridge_url()` |
| 断连恢复 | 较弱 | 传输错误清连接池并重试一次 |
| 代理 | 可能被系统代理影响 | `trust_env=False` |
| 依赖锁定 | 旧包常缺完整 lock | 含 `pyproject.toml` + `uv.lock` |

工具模块（`tools/*` 等）与旧优化版大体一致；**连接层 `bridge.py` 是主要演进点。**
