---
name: blender-code-modeling-render
version: 1.0.0
display_name: Blender 代码建模与渲染通用流程
display_name_en: Blender Code Modeling and Rendering Workflow
description: 用 bpy 脚本、几何节点或外部程序在 Blender 中做代码驱动建模与渲染时，按此通用工作流执行：规格书、参考拆解、相机标定、几何库、六级密度建模、校形、材质、环境、灯光、分层渲染、合成、迭代与工程化重建。适用于机械/载具、建筑/室内、地形/自然、产品/工业设计、角色配件与抽象动态等题材的脚本建模、程序化生成场景、Blender headless 批量出图以及建模渲染流程排查。当用户要求用代码在 Blender 建模型、写 bpy 脚本、程序化生成场景、用 blender -b 渲染，或排查「像玩具/塑料感/渲染时间失控」等流程问题时使用。
description_zh: 用 bpy 脚本、几何节点或外部程序在 Blender 中做代码驱动建模与渲染的通用流程，覆盖规格、参考、相机、几何库、六级密度建模、校形、材质、环境、灯光、分层渲染、合成、迭代与工程化重建。
description_en: A general workflow for code-driven 3D modeling and rendering in Blender using bpy, geometry nodes, or external generators. Covers spec locking, reference breakdown, camera calibration, geometry libraries, six-level density modeling, QA gates, materials, environment, lighting, layered rendering, compositing, iteration, and reproducible rebuilds.
---

# Blender 代码建模与渲染 · 通用流程

把「建模 → 材质 → 环境 → 灯光 → 渲染 → 合成」拆成可独立验证的阶段。核心不是某个 API，而是**成本结构与返工控制**：只有当重复与变更的次数大于搭建工具的成本时，才用代码建模。

## 何时使用 / 何时不用

**使用**

- 用 `bpy` 脚本、几何节点或外部程序在 Blender 中生成模型与场景。
- 机械/载具、建筑/室内、地形/自然、产品/工业设计、角色配件、抽象动态。
- 需要 headless（`blender -b -P build.py`）批量出图、参数化变体、可复现重建。
- 排查「像玩具 / 塑料感 / 渲染时间失控 / 换机器跑不出来」等流程问题。

**不用**

- 单件手工艺术道具、追求不可复制的手工痕迹 → 直接手工建模。
- 角色有机曲面与解剖比例 → 雕刻/扫描为主，代码只做配件与绑定辅助。
- 布料/毛发/流体/破碎 → 解算器为主，代码只控参数与缓存。

分工：代码负责重复、精确、阵列镜像、参数联动、批量变体与可复现；人负责比例、剪影、取舍、镜头语言与最终审美；AI 负责把文字翻译成参数与装配顺序、写库、写材质节点、写校验脚本。

## 主流水线

出问题时回到出问题的那一级，不在当前级补救。

```text
规格 → 参考 → 相机 → 骨架 → 部件 → 校形 → 表面 → 环境 → 灯光 → 渲染 → 合成
```

七条与题材无关的原则：

1. **先定观看方式，再定形体**：相机（焦距、机位、运动）决定什么该细、什么可糊。
2. **凡是出现三次以上的东西，都写进循环**：铆钉、窗、柱、瓦、齿轮、树。
3. **造型分六级密度，逐级加**：L0 没定不做 L1，违反这条返工率接近 100%。
4. **每个阶段都要能单独出图**：出不了图的阶段等于不可控。
5. **一次迭代只改一个变量**：同时改灯、材质、构图等于没改。
6. **预算先行**：面数、物体数、显存、单帧分钟数，开工前定好上限。
7. **一切可复现**：脚本 + 固定随机种子 + 版本锁定，随时能从零重建。

## 阶段路由（按需读取）

| 阶段 | 参考文件 | 何时读取 |
|---|---|---|
| 0 判断该不该写代码 / 1 总览 / 2 规格书 / 3 参考 / 4 相机 | [references/01-planning.md](references/01-planning.md) | 开工前：判断适合度、填规格书、拆参考、相机反求或 previs |
| 5 几何库 / 6 六级密度 / 7 校形 | [references/02-modeling.md](references/02-modeling.md) | 写 `bpy` 几何库、按级推进建模、跑七道质量门 |
| 8 材质 / 9 环境 / 10 灯光 | [references/03-shading-lighting.md](references/03-shading-lighting.md) | 调 PBR 五层、分四层做环境、三点法布光 |
| 11 渲染 / 12 合成 / 13 迭代 / 14 工程化 | [references/04-render-delivery.md](references/04-render-delivery.md) | 选引擎、定采样、分层输出、合成链、版本管理与重建 |
| 15 题材速查 / 16 失败模式 / 17 Checklist / 附录 A | [references/05-recipes-checklists.md](references/05-recipes-checklists.md) | 查某题材配方、诊断症状、交付前逐项核对、看真实案例参数 |

## 开工前必须钉死的十件事

交付物、单位（1 BU = 1 m）、世界朝向（-Y 前 / +Z 上）、镜头表、面数预算、物体数预算、材质预算、渲染预算、命名规范（`类别_对象_编号_版本`）、版本规范。填不完不要开始建模。

## 执行骨架

几何库是一层薄薄的领域语言（DSL），把建模降维成填参数。六到十个原语即可覆盖多数硬表面造型：`box / cylinder / tube / torus / sphere / quad / extrude / loft / revolve / grid+noise`。

```python
# 几何库要提供四类能力
mb = MeshBuilder()
mb.box(x0, x1, y0, y1, z0, z1, MAT_STEEL)
mb.tube(p0, p1, r, MAT_PIPE, segs=12)
mb.mirror("x")                         # 左右对称只写一遍
mb.array(step=(0.12, 0, 0), n=24)      # 线性阵列
mb.radial(n=8, axis="z")               # 环形阵列

def bogie(p, i): ...                   # 子装配：参数进去，几何出来
asm.add(bogie(P, 0))
asm.stats()                            # 预算守卫：零件数 / 三角面数
```

写库三条硬规则：

- **一切尺寸是变量**：出现字面量 `2.35` 的地方都应有名字（`AXLE_Z`、`WALL_T`、`BAY_W`）。
- **一切重复是循环**：`for x in linspace(...)`、`for s in (-1, 1)`。
- **注释写设计意图，不写代码行为**：写「驾驶舱前倾 12°，为了让车头在低机位下显得更凶」，不写「旋转 12 度」。

## 验证（怎么知道做对了）

- 三段推进：**Workbench 校形 → EEVEE 定构图与节奏 → Cycles 出最终帧**。
- 每完成一级密度，渲一张同机位、同焦距的图并排对比。
- **一件一色（one colour per object）** 是性价比最高的检查：一次渲染同时暴露漏件、重复件、穿模、物体原点错误四类问题。
- 构图 480–720p/16–32 spp，校形 1080p/32–64 spp，终稿交付分辨率/128–512 spp + OIDN。永远先渲小图。
- 合成链每个效果单独一个节点组、可旁路；调色先定黑白位；降饱和比加对比更「电影」。
- 换一台机器，`blender -b -P build.py` 一条命令得到像素级一致结果。

## 边界与限制

- 本 Skill 提供流程、参数表与脚本骨架，**不自带 Blender**；执行需本机安装 Blender（建议 4.x）并具备相应 CPU/GPU 资源。
- 程序化噪声做不出「具体的脏」：它能做均匀斑驳，做不出「这条缝下面因积水而锈穿」的因果。要那种细节必须贴图 + 手工遮罩。
- 审美判断、比例取舍、剪影好不好看由人决定；代码不能保证物理正确。
- 眩光、光晕、镜头污渍不要烧进渲染，渲 raw、后期加；改一次眩光比重渲一遍 4K 便宜三个数量级。
- 交付前逐项核对见 [references/05-recipes-checklists.md](references/05-recipes-checklists.md) 的 Checklist；诊断症状见同文件的失败模式表。
