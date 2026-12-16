---
name: huo15-mind-map
description: 规范 + 时尚的思维导图生成。输入 Markdown 大纲 / JSON / OPML / XMind，输出 XMind 2021+ (.xmind)、OPML、FreeMind (.mm)、Markdown、PNG、PDF、SVG；内置 13 种风格。触发词：思维导图、脑图、mind map、mindmap、生成思维导图、导出 xmind、画思维导图。
version: 1.2.0
---

# 火一五思维导图

规范 + 时尚的思维导图生成器。

## 核心能力

- **一端多出** — 同一输入导出 XMind / OPML / FreeMind / Markdown / PNG / PDF / SVG / JSON
- **13 种风格** — modern / classic / dark / xiaohongshu / ocean / forest / sunset / minimal / pastel / github / editorial / bauhaus / swiss（中文别名：现代/经典/暗色/小红书/海洋/森林/夕阳/极简/马卡龙/极客/编辑/包豪斯/瑞士）
- **多种输入** — Markdown 大纲 / JSON / OPML / XMind
- **中文友好** — 自动选取 PingFang SC / Microsoft YaHei / Noto Sans CJK

## 快速使用

```bash
# 从 Markdown 生成 XMind
python3 scripts/create-mind-map.py --input outline.md --output map.xmind

# 同时导出 PNG+PDF+OPML，指定风格
python3 scripts/create-mind-map.py --input outline.md --output map.xmind --also png,pdf,opml --style xiaohongshu

# 渲染为 PNG，高分辨率
python3 scripts/create-mind-map.py --input outline.md --output map.png --style dark --dpi 300

# 从 stdin 读取
cat outline.md | python3 scripts/create-mind-map.py --output map.png --style modern
```

## 触发词

思维导图 / 脑图 / mind map / mindmap / 画思维导图 / 生成思维导图 / 导出 xmind / outline 转思维导图

## 参考资源

- [references/input-formats.md](references/input-formats.md) — Markdown/JSON/OPML/XMind 输入格式详解
- [references/cli-reference.md](references/cli-reference.md) — 完整命令行参数速查
- [references/python-api.md](references/python-api.md) — Python API
- [references/style-guide.md](references/style-guide.md) — 13 种风格配色与适用场景
- [references/compatibility.md](references/compatibility.md) — 主流软件互通
