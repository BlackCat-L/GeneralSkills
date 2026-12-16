# Arshis-Game-Design-Pro v2.5.1 — Stable Release Notes

**Release Date**: 2026-04-25
**Version**: 2.4.3 (stable)

---

## What This Is

Arshis-Game-Design-Pro is a **game design workflow assistant** for indie developers and small teams. It helps you go from game idea to production-ready design documents, innovation concepts, and Unity technical specifications.

It does **not** replace a professional game designer. It provides structured frameworks, professional templates, and systematic analysis to make your design process more efficient.

---

## What's New in v2.5.1

This release focuses on stability and quality rather than new features. All major features were introduced in v2.2.0–v2.4.2; v2.5.1 calibrates scoring accuracy and ensures consistent output quality.

### Innovation Engine
- Generates differentiated game design concepts through a structured pipeline: genre analysis → innovation breakpoints → matrix generation → 5 concept types (Safe/Moderate/High/Experimental/Indie)
- Each concept includes specific player actions, rule changes, emotional targets, Unity prototype plans, and MVP scope
- **Novelty Filter**: 6-level judgment (Common → Reskin Only → Minor Innovation → Rule Innovation → Player Behavior Innovation → Emotional Experience Innovation). Concepts flagged as reskin are auto-rewritten with deeper changes
- **25 genre conventions** database: RPG, Roguelike, Platformer, Puzzle, Simulation, Action, Strategy, Survival, Horror, Farming, Tower Defense, Deckbuilding, Metroidvania, Monster Taming, Survival Crafting, Management Sim, Visual Novel, Puzzle Adventure, Tactical RPG, City Builder, Rhythm Game, Cozy Exploration, Idle Game, Party Game, Social Deduction

### Professional GDD Output
- 17-section professional document structure: Design Objective → Target Player Experience → Core Gameplay Loop → Key Mechanics → System Rules → Player Interaction Flow → Progression Design → Reward Structure → UI/UX Requirements → Art Direction → Audio → Technical Implementation → Balance → Edge Cases → Risks → MVP Version → Full Version Expansion
- 6 output modes: `json`, `markdown`, `gdd`, `obsidian`, `technical_plan`, `publisher_pitch`
- 10 professional templates: Full GDD, System Design, Technical Design, Level Design, Character Design, Worldbuilding Bible, Art Requirements, UI/UX Flow, MVP Roadmap, Publisher Pitch

### Indie Game Feasibility Scoring
- 6-metric scoring: Originality, Gameplay Impact, Worldbuilding Integration, Indie Feasibility, Prototype Potential, Market Differentiation
- Type-aware scoring: Safe concepts score higher on feasibility; Experimental concepts score higher on originality. Scores reflect actual design tradeoffs, not fixed values
- Quality guarantee: recommended concept must meet minimum thresholds across key metrics

### Unity Prototype Planning
- Every concept includes a concrete Unity prototype plan: single-screen approach, core mechanic test, iteration criteria, go/no-go decision point
- MVP scope clearly separated from full version expansion
- Cuttable features identified for scope management

### Privacy & Security
- **No external network requests** — this skill does not connect to any external services
- **No API key required** — uses OpenClaw's configured model by default
- **No data collection** — no analytics, telemetry, or user profiling
- **Does not replace memory plugin** — this skill handles game design only, not memory management
- **Does not接管 OpenClaw memory slot**

---

## Tool Functions

### Core Design (v1.x)
| Function | Purpose |
|----------|---------|
| `generate_design` | Generate game design documents |
| `review_design` | Review design for completeness and risks |
| `check_consistency` | Check design consistency |
| `store_worldview` / `query_worldview` | Manage worldview settings |

### Workflow (v2.2.0)
| Function | Purpose |
|----------|---------|
| `create_project_profile` | Create game project profiles |
| `gdd_to_tech` | Convert GDD to technical design |
| `consistency_review` | Run consistency checks |
| `review_score` | Score designs on key metrics |
| `obsidian_export` | Export as Obsidian Markdown |

### Professional (v2.3.0)
| Function | Purpose |
|----------|---------|
| `professional_design` | Professional GDD generation (17 sections) |
| `production_spec` | Production-ready specifications |
| `combined_design` | Multi-mode combined output |
| `get_template_doc` | Get professional templates |

### Innovation Engine (v2.4.0+)
| Function | Purpose |
|----------|---------|
| `generate_innovative_design` | Full innovation pipeline with 5 concept types |
| `review_innovation_level` | Review existing design innovation level |

---

## Supported Genres (25)

RPG, Roguelike, Platformer, Puzzle, Simulation, Action, Strategy, Survival, Horror, Farming, Tower Defense, Deckbuilding, Metroidvania, Monster Taming, Survival Crafting, Management Sim, Visual Novel, Puzzle Adventure, Tactical RPG, City Builder, Rhythm Game, Cozy Exploration, Idle Game, Party Game, Social Deduction.

---

## Requirements

- OpenClaw 2026.4.0+
- Python 3.9+

---

## What This Skill Is NOT

-  Not a memory plugin
-  Does not接管 OpenClaw memory slot
-  Does not make external network requests
-  Does not require API keys
-  Does not replace professional game designers
-  Does not guarantee game success

---

## Changelog Summary

| Version | Key Change |
|---------|-----------|
| v2.5.1 | Score calibration — type-aware scoring with content-quality variance |
| v2.4.2 | 25 genre conventions, robustness fixes, 5 test cases verified |
| v2.4.1 | Quality improvements: real game-like names, novelty filter with auto-rewrite, 6 output modes |
| v2.4.0 | Innovation Engine: genre analysis, breakpoints, matrix, novelty filter, scoring |
| v2.3.0 | Professional modes: Professional, Innovation, Production-Ready, Templates |
| v2.2.0 | Workflow: project profiles, GDD-to-tech, consistency review, review score |

---

*Arshis-Game-Design-Pro v2.5.1*
*A game design workflow assistant for indie developers and small teams.*
