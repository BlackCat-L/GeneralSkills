# 命令行参数速查

| 参数 | 说明 |
|------|------|
| `--input / -i` | 输入文件路径（md / json / opml / xmind） |
| `--input-text` | 直接传 Markdown / JSON / OPML 字符串 |
| `--input-format` | `auto` (默认) / `markdown` / `json` / `opml` / `xmind` |
| `--output / -o` | 主输出路径；扩展名决定格式 |
| `--also` | 逗号分隔的额外格式（基于 `--output` 同名） |
| `--style` | 13 种风格之一，默认 modern，支持中文别名 |
| `--dpi` | PNG 分辨率（默认 200） |
| `--sheet-name` | XMind sheet 名称（默认用根节点标题） |
| `--title` | 手动覆盖根节点标题 |

## 完整示例

```bash
# 从 Markdown 生成 XMind（默认 modern）
python3 scripts/create-mind-map.py --input outline.md --output /tmp/map.xmind

# 同时导出 PNG + PDF + OPML
python3 scripts/create-mind-map.py --input outline.md --output /tmp/map.xmind --also png,pdf,opml --style xiaohongshu

# 渲染为 PNG，高 DPI
python3 scripts/create-mind-map.py --input outline.md --output /tmp/map.png --style dark --dpi 300

# XMind → Markdown
python3 scripts/create-mind-map.py --input existing.xmind --input-format xmind --output /tmp/existing.md

# stdin 输入
cat outline.md | python3 scripts/create-mind-map.py --output /tmp/map.png --style modern
```
