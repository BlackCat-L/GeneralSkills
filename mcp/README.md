# MCP 目录

每个 MCP **单独一个文件夹**，以后新增直接加同级目录，互不混用。

| 文件夹 | 名称 | 作用 | 状态 |
|--------|------|------|------|
| `gladekit-unity/` | GladeKit Unity | Cursor/Claude 操控 Unity 编辑器（Editor + Python MCP） | 已整理，待你确认后推 GitHub |

## 约定

```
mcp/
├── README.md                 ← 本总览（只放索引，不放具体文件）
├── gladekit-unity/           ← 一个 MCP 一份完整包
│   ├── README.md             ← 该 MCP 的安装/连接/验收
│   ├── *.json.example        ← 该 MCP 的配置模板
│   └── …插件或服务端源码
└── <下一个-mcp>/             ← 以后新加按同样结构
```

### 新增 MCP 时

1. 在 `mcp/` 下新建英文短名文件夹（如 `blender/`、`xxx-mcp/`）
2. 文件夹内至少：`README.md`（怎么装、怎么连）+ 配置示例 + 本体
3. 在本文件表格里加一行

### 和 Skills 的关系

- Skills 在 `分类skills/`（提示词/工作流）
- MCP 在 `mcp/`（真实进程/桥，能连外部工具）
- 二者分开，避免「技能说明」和「可连接服务」混在一起