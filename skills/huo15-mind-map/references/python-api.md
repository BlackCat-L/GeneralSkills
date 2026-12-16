# Python API

```python
import sys
sys.path.insert(0, 'scripts')

from mindmap_tree import parse_markdown, to_xmind, to_opml, to_json
from mindmap_render import render

with open('outline.md', encoding='utf-8') as fh:
    root = parse_markdown(fh.read())

to_xmind(root, '/tmp/map.xmind')
print(to_opml(root)[:200])
render(root, '/tmp/map.png', style_name='xiaohongshu', dpi=240)
```

## 主要 API

| 函数 | 说明 |
|------|------|
| `parse_markdown(text) → Node` | Markdown outline → 树 |
| `parse_json(text) → Node` | 内部 JSON → 树 |
| `parse_opml(text) → Node` | OPML 2.0 → 树 |
| `parse_xmind(path) → Node` | XMind 2021+ → 树 |
| `to_xmind(root, path)` | 写 XMind |
| `to_opml(root) → str` | OPML 字符串 |
| `to_markdown(root) → str` | Markdown 字符串 |
| `to_freemind(root) → str` | FreeMind `.mm` 字符串 |
| `to_json(root) → str` | 内部 JSON |
| `render(root, path, style_name, dpi)` | 渲染 PNG/PDF/SVG |

## Node 数据结构

```python
@dataclass
class Node:
    title: str
    note: str = ''
    children: List[Node] = []
```
