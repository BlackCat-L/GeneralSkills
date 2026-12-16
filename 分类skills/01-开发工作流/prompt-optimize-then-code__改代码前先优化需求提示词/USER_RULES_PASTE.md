# 粘贴到 Cursor User Rules（保证全项目 always-on）

路径：`Cursor Settings` → `Rules` / `Customize → Rules` → **User Rules**

把下面整段粘贴进去（可与现有规则并存）：

---

## 改代码门禁（prompt-optimize-then-code）

写/改代码：先优化需求提示词，再可行性自检；开头 3 行简报（优化后需求 / 方案 / 可行性）；通过后直接改，不等确认；不通过则停手。默认本会话单 Agent 完成；多文件长程用 `auto-agent`；`swarm`（多 Agent）极费 token，禁止自动启用，仅用户明确要求或必要时酌情使用。详细流程遵循 Skill `prompt-optimize-then-code`。

---
