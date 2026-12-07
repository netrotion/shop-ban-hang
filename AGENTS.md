---
description: Engineering, True 2D3D / HD-2D art-direction rules, and mandatory visual QA workflow for Terraria 3D2D (Godot 4.4+ Forward+).
---

# Terraria 3D2D (`terraria3d`) — Workspace Rules

Every AI agent working in this repository must follow:
- For **sprites, bosses, tile atlases, foliage cards, icons, and `.wav` audio**, read [`.agents/skills/godot-3d2d-assets/SKILL.md`](./.agents/skills/godot-3d2d-assets/SKILL.md).
- For **Godot 4.4+ scene architecture, shaders, chunk meshing, lighting, gameplay feel, and QA captures**, read [`.agents/skills/godot-3d2d-structure/SKILL.md`](./.agents/skills/godot-3d2d-structure/SKILL.md).
- For **all gameplay design, items, crafting recipes, heroes, mobs, bosses, skills/VFX, and balance updates**, read [`.agents/skills/gameplay-knowledge-graph/SKILL.md`](./.agents/skills/gameplay-knowledge-graph/SKILL.md).

## Mandatory Standards
1. **Engine & Python Paths**:
   - Python 3.12: `D:\Programs\PY312\python.exe`
   - Godot 4.4.1 Forward+: `D:\LEVIETHUNG\SOURCE CODE\sandboxes\tools\godot4\Godot_v4.4.1-stable_win64.exe` (and `_console.exe`).
2. **True 2D3D / HD-2D Craft**:
   - Strict `32 texels/m`, `FILTER_NEAREST`, padded zero-bleed block atlases, 6-tone hue-shifted palettes, 3D normal maps, and un-outlined selective HDR emissive masks.
   - **Multi-Pitch 24-View Character Rule (`8 Yaw × 3 Pitch`)**: Every playable character (`hero_*`) and companion (`companion_*`) MUST be designed & baked with `vframes = 24` across 3 vertical pitch bands (**Rows `0..7` Góc Ngang Chuẩn `+8.5°`**, **Rows `8..15` Góc Nghiêng Trên `+28.0°`**, **Rows `16..23` Góc Nghiêng Dưới `-16.0°`**) and dynamically driven by camera elevation in `Actor2D3DVisual` — see [`.agents/rules/character-multi-pitch-angles.md`](./.agents/rules/character-multi-pitch-angles.md).
   - **Strict Polygonal World Connectivity Rule**: World plazas, paths, cliffs, masonry walls, and dungeon blocks MUST obey deterministic **16-State Dual-Grid** ground autotiling + **8-Neighbor 3D Chamfered Polygonal Block Meshing** (`PolygonalGridMesher`, `45°` corner chamfers & top bevels, fitted polygonal masonry/Voronoi stone atlases, zero rigid `90°` box terrain) — see [`.agents/rules/polygonal-world-connectivity.md`](./.agents/rules/polygonal-world-connectivity.md).
   - Keep visual 2D3D character/boss quads on `layers = 2` with `SHADOW_CASTING_SETTING_OFF` + sun-facing `SHADOWS_ONLY` proxy (`row % 8`); keep shader `DIFFUSE_LIGHT` clamped (`<= 0.96`) and `glow_hdr_threshold = 1.02`.
3. **Vietnamese UI Safety**: Use Godot's built-in UTF-8 font with dark outline/shadow for all HUD labels.
4. **Mandatory Visual QA Gate**: After graphics, shader, UI, or gameplay changes, run `--fixed-fps 60 -- --capture-qa`, check for zero console errors, and visually inspect all `exports/qa_*.png` renders.
5. **Obsidian Gameplay Knowledge Graph (Single Source of Truth)**:
   - The Obsidian vault at `vault/` (connected via MCP server `terraria3d-kg` in `.agents/plugins/terraria3d-obsidian-kg/` and CLI `tools/gameplay_kg_engine.py`) is the authoritative gameplay specification.
   - Before implementing or modifying any item, recipe, hero, mob, boss, skill/VFX, or gameplay system: query the Knowledge Graph (`kg_get_node` / `kg_impact_analysis` / `kg_search`), update/add the Markdown node(s) and `[[wikilinks]]` in `vault/`, run `kg_sync_gamedata(write_gdscript=True)` (or `D:\Programs\PY312\python.exe tools/gameplay_kg_engine.py sync --write-gd`) to keep `scripts/core/game_data.gd` and `vault/.kg_cache/graph_snapshot.json` 100% synced (`0` broken links, `0` drift), and then implement matching GDScript/VFX logic.
