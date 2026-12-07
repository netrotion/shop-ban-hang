---
name: gameplay-knowledge-graph
description: >-
  Graph-First workflow for Aetherfall: Terraria 3D2D using the Obsidian Gameplay Knowledge Graph (`vault/`)
  and `terraria3d-kg` MCP server. Activate whenever planning, adding, rebalancing, or refactoring items,
  weapons, tools, armor, skins, crafting recipes, stations, skills/VFX, heroes, mobs, bosses, or gameplay systems.
---

# Gameplay Knowledge Graph Workflow (`vault/` + `terraria3d-kg` MCP)

The Obsidian vault at `vault/` is the **Single Source of Truth (SSOT)** for all gameplay entities, balance stats,
crafting progression, loot tables, 2D3D VFX bindings, and GDScript code references.

## Mandatory 4-Step Graph-First Procedure

### 1. Query the Graph Before Editing Any Code
Use the `terraria3d-kg` MCP tools (or CLI fallback via `D:\Programs\PY312\python.exe tools/gameplay_kg_engine.py`):
- `kg_status()` — Check total nodes/edges, broken `[[wikilinks]]`, and whether `vault/` is in sync with `scripts/core/game_data.gd`.
- `kg_search(query, entity_type, tag)` — Find existing items, recipes, heroes, mobs, bosses, VFX, or systems.
- `kg_get_node(node_id, depth=2)` — Read full YAML stats, `code_refs`, and 1-hop/2-hop neighbors.
- `kg_impact_analysis(node_id)` — List every downstream/upstream item, recipe, mob/boss, VFX, and `.gd` script impacted before making changes.
- `kg_trace_progression(target_id)` — Inspect the full acquisition & crafting DAG from raw materials/bosses to `target_id`.

CLI fallback equivalents:
```powershell
& "D:\Programs\PY312\python.exe" "d:\LEVIETHUNG\SOURCE CODE\terraria3d\tools\gameplay_kg_engine.py" status
& "D:\Programs\PY312\python.exe" "d:\LEVIETHUNG\SOURCE CODE\terraria3d\tools\gameplay_kg_engine.py" inspect sword_bloodmoon
& "D:\Programs\PY312\python.exe" "d:\LEVIETHUNG\SOURCE CODE\terraria3d\tools\gameplay_kg_engine.py" impact item_crystal_aether
```

### 2. Update or Add Obsidian Nodes First
Maintain clean folder placement and YAML frontmatter:
- `01-Heroes/` (`entity_type: hero`)
- `02-Items/{Tools,Weapons,Armor-Skins,Structures,Consumables-Summons,Materials}/` (`entity_type: item`)
  - Required YAML keys for `GameData.ITEMS` compilation: `id`, `entity_type: item`, `order`, `name`, `kind`, `icon`, `desc`, `tags`, `code_refs`
  - Optional gameplay keys: `power`, `mine_dps`, `damage`, `range`, `proj_speed`, `knockback`, `cooldown`, `bonus_hp`, `defense`, `struct_id`, `heal`, `glow` (`[r, g, b]`), plus any new custom gameplay keys!
- `03-Recipes/` (`entity_type: recipe`, keys: `id`, `entity_type: recipe`, `order`, `result`, `count`, `station`, `ing`)
- `04-Stations-and-Nodes/` (`entity_type: station` or `resource_node`)
- `05-Enemies-and-Bosses/` (`entity_type: mob` or `boss`)
- `06-Skills-and-VFX/` (`entity_type: vfx`)
- `07-Systems/` (`entity_type: system`)

Always include `[[wikilinks]]` to related nodes (`[[station_*]]`, `[[recipe_*]]`, `[[vfx_*]]`, `[[mob_*]]`, `[[00-MOC-Gameplay-Graph]]`) so Obsidian Graph View (`Ctrl+G`) stays richly connected with zero orphan nodes. Use `kg_upsert_entity(...)` to write notes and automatically append to `08-Changelog-Decisions/decisions-log.md`.

### 3. Compile & Sync Obsidian Graph -> Godot (`GameData` + Runtime Snapshot)
Run `kg_sync_gamedata(write_gdscript=True)` or:
```powershell
& "D:\Programs\PY312\python.exe" "d:\LEVIETHUNG\SOURCE CODE\terraria3d\tools\gameplay_kg_engine.py" sync --write-gd
```
This deterministically updates `scripts/core/game_data.gd` (`ITEMS` & `RECIPES`), refreshes `vault/.kg_cache/graph_snapshot.json` (read live by the in-game `[Tab]` Studio & Daemon), and verifies `broken_links_count == 0` and `in_sync == true`.

### 4. Implement Custom GDScript / 2D3D Assets & Verify QA
- Implement new behaviors in the `recommended_code_files` returned by `kg_impact_analysis` and bake any new `32×32` icons or `2D3D` sprite sheets in `tools/bake_game_assets.py`.
- Run Godot `--headless --import --quit` and `--fixed-fps 60 -- --capture-qa`, confirming 0 console errors and visually inspecting QA renders.
