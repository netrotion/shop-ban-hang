"""Aetherfall: Terraria 3D2D — Obsidian Gameplay Knowledge Graph Engine & GDScript Sync Compiler.

Single Source of Truth (SSOT) connecting:
  - Obsidian Vault (`vault/`): YAML-frontmatter + [[wikilink]] gameplay graph + Canvas progression tree
  - NetworkX directed MultiDiGraph: impact analysis, progression DAG tracing, semantic search, link validation
  - Deterministic GDScript Compiler: bi-directional validation & compilation of `vault/02-Items/` + `vault/03-Recipes/`
    directly into `scripts/core/game_data.gd`
  - Live Runtime Snapshot (`vault/.kg_cache/graph_snapshot.json`): instant <2ms read for Godot [Tab] Agent Studio & Daemon

CLI usage:
  D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py seed
  D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py status
  D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py search "huyết nguyệt"
  D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py inspect sword_bloodmoon
  D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py impact item_crystal_aether
  D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py trace sword_bloodmoon
  D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py sync --write-gd
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import networkx as nx
import yaml

ROOT = Path(__file__).resolve().parent.parent
VAULT_DIR = ROOT / "vault"
CACHE_DIR = VAULT_DIR / ".kg_cache"
SNAPSHOT_FILE = CACHE_DIR / "graph_snapshot.json"
GAME_DATA_GD = ROOT / "scripts" / "core" / "game_data.gd"
COMPILED_JSON = ROOT / "data" / "gamedata_compiled.json"
YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
KG_ENTITIES_RE = re.compile(r"```json\s+kg_entities\s*\n(.*?)\n```", re.S)

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
STATION_ENUM_TO_ID = {
    "Station.ANYWHERE": "station_anywhere",
    "Station.WORKBENCH": "station_workbench",
    "Station.FURNACE": "station_furnace",
    "Station.ALTAR": "station_altar",
}
STATION_ID_TO_ENUM = {v: k for k, v in STATION_ENUM_TO_ID.items()}

ITEM_SUBFOLDER_BY_KIND = {
    "pickaxe": "02-Items/Tools",
    "melee": "02-Items/Weapons",
    "melee_wave": "02-Items/Weapons",
    "melee_zenith": "02-Items/Weapons",
    "ranged": "02-Items/Weapons",
    "ranger": "02-Items/Weapons",
    "mage": "02-Items/Weapons",
    "summoner": "02-Items/Weapons",
    "summoner_bee": "02-Items/Weapons",
    "summoner_whip": "02-Items/Weapons",
    "rogue": "02-Items/Weapons",
    "paladin": "02-Items/Weapons",
    "bard": "02-Items/Weapons",
    "alchemist": "02-Items/Weapons",
    "reaper": "02-Items/Weapons",
    "chronomancer": "02-Items/Weapons",
    "engineer": "02-Items/Weapons",
    "engineer_wrench": "02-Items/Weapons",
    "engineer_turret": "02-Items/Weapons",
    "engineer_drone": "02-Items/Weapons",
    "engineer_railgun": "02-Items/Weapons",
    "engineer_tesla": "02-Items/Weapons",
    "engineer_mine": "02-Items/Weapons",
    "armor": "02-Items/Armor-Skins",
    "accessory": "02-Items/Armor-Skins",
    "skin_purin": "02-Items/Armor-Skins",
    "skin_unicorn": "02-Items/Armor-Skins",
    "skin_chiikawa": "02-Items/Armor-Skins",
    "skin_hachiware": "02-Items/Armor-Skins",
    "skin_usagi": "02-Items/Armor-Skins",
    "skin_courage_eggplant": "02-Items/Armor-Skins",
    "skin_tapi_potato": "02-Items/Armor-Skins",
    "structure": "02-Items/Structures",
    "consumable": "02-Items/Consumables-Summons",
    "summon_boss": "02-Items/Consumables-Summons",
    "material": "02-Items/Materials",
}

ITEM_TAG_BY_KIND = {
    "pickaxe": "item/tool",
    "melee": "item/weapon",
    "melee_wave": "item/weapon",
    "melee_zenith": "item/weapon",
    "ranged": "item/weapon",
    "ranger": "item/weapon",
    "mage": "item/weapon",
    "summoner": "item/weapon",
    "summoner_bee": "item/weapon",
    "summoner_whip": "item/weapon",
    "rogue": "item/weapon",
    "paladin": "item/weapon",
    "bard": "item/weapon",
    "alchemist": "item/weapon",
    "reaper": "item/weapon",
    "chronomancer": "item/weapon",
    "engineer": "item/weapon",
    "engineer_wrench": "item/weapon",
    "engineer_turret": "item/weapon",
    "engineer_drone": "item/weapon",
    "engineer_railgun": "item/weapon",
    "engineer_tesla": "item/weapon",
    "engineer_mine": "item/weapon",
    "armor": "item/armor",
    "accessory": "item/accessory",
    "skin_purin": "item/skin",
    "skin_unicorn": "item/skin",
    "skin_chiikawa": "item/skin",
    "skin_hachiware": "item/skin",
    "skin_usagi": "item/skin",
    "skin_courage_eggplant": "item/skin",
    "skin_tapi_potato": "item/skin",
    "structure": "structure",
    "consumable": "item/consumable",
    "summon_boss": "item/consumable",
    "material": "item/material",
}


def _rgb_int(hex_str: str) -> int:
    s = hex_str.lstrip("#")
    return (int(s[0:2], 16) << 16) | (int(s[2:4], 16) << 8) | int(s[4:6], 16)


def _strip_accents_lower(s: str) -> str:
    import unicodedata

    s = s.replace("đ", "d").replace("Đ", "D")
    nfkd = unicodedata.normalize("NFKD", s)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch)).lower()


def _parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            try:
                fm = yaml.load(parts[1], Loader=YAML_LOADER) or {}
                if not isinstance(fm, dict):
                    fm = {}
                return fm, parts[2].lstrip("\r\n")
            except Exception:
                return {}, text
    return {}, text


def _dump_note(frontmatter: dict[str, Any], body: str) -> str:
    fm_str = yaml.safe_dump(
        frontmatter,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
        width=120,
    ).strip()
    return f"---\n{fm_str}\n---\n\n{body.strip()}\n"


# ==============================================================================
# 1. GDSCRIPT `GameData` PARSER & DETERMINISTIC COMPILER
# ==============================================================================
def parse_gdscript_gamedata(gd_path: Path = GAME_DATA_GD) -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    """Parse `ITEMS` and `RECIPES` from `data/gamedata_compiled.json` (preferred) or legacy `scripts/core/game_data.gd`."""
    json_path = gd_path.parent.parent.parent / "data" / "gamedata_compiled.json"
    if json_path.exists():
        try:
            payload = json.loads(json_path.read_text(encoding="utf-8"))
            raw_items = payload.get("items", {})
            raw_recipes = payload.get("recipes", [])
            items: dict[str, dict[str, Any]] = {}
            for idx, (iid, idata) in enumerate(raw_items.items()):
                d = dict(idata)
                d.setdefault("order", idx)
                items[str(iid)] = d
            recipes: list[dict[str, Any]] = []
            st_num_to_id = {0: "station_anywhere", 1: "station_workbench", 2: "station_furnace", 3: "station_altar"}
            for r_idx, r in enumerate(raw_recipes):
                st_val = r.get("station_id") or st_num_to_id.get(int(r.get("station", 0)), "station_anywhere")
                recipes.append({
                    "order": int(r.get("order", r_idx)),
                    "result": str(r.get("result", "")),
                    "count": int(r.get("count", 1)),
                    "station": str(st_val),
                    "ing": {str(k): int(v) for k, v in (r.get("ing") or {}).items()},
                })
            return items, recipes
        except Exception:
            pass

    raw = gd_path.read_text(encoding="utf-8")
    items: dict[str, dict[str, Any]] = {}
    recipes: list[dict[str, Any]] = []

    # Parse ITEMS block
    m_items = re.search(r"const ITEMS:\s*Dictionary\s*=\s*\{(.*?)\n\}\s*\n", raw, re.S)
    if m_items:
        body = m_items.group(1)
        for idx, m_ent in enumerate(re.finditer(r'\t"([^"]+)":\s*\{(.*?)\n\t\},', body, re.S)):
            item_id = m_ent.group(1)
            entry_raw = m_ent.group(2)
            d: dict[str, Any] = {"order": idx}
            for line in entry_raw.splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                m_kv = re.match(r'"([^"]+)":\s*(.+?),?$', line)
                if not m_kv:
                    continue
                k, v_raw = m_kv.group(1), m_kv.group(2).strip().rstrip(",")
                if v_raw.startswith('"') and v_raw.endswith('"'):
                    d[k] = json.loads(v_raw)
                elif v_raw == "true":
                    d[k] = True
                elif v_raw == "false":
                    d[k] = False
                elif v_raw.startswith("Color(") and v_raw.endswith(")"):
                    nums = [round(float(x.strip()), 3) for x in v_raw[6:-1].split(",")]
                    d[k] = nums
                else:
                    try:
                        d[k] = float(v_raw) if "." in v_raw else int(v_raw)
                    except ValueError:
                        d[k] = v_raw
            items[item_id] = d

    # Parse RECIPES block
    m_rec = re.search(r"const RECIPES:\s*Array\s*=\s*\[(.*?)\n\]\s*\n", raw, re.S)
    if m_rec:
        for r_idx, line in enumerate(m_rec.group(1).splitlines()):
            line = line.strip()
            if not line.startswith("{"):
                continue
            m_res = re.search(r'"result":\s*"([^"]+)"', line)
            m_cnt = re.search(r'"count":\s*(\d+)', line)
            m_st = re.search(r'"station":\s*(Station\.\w+)', line)
            m_ing = re.search(r'"ing":\s*\{([^}]*)\}', line)
            if not (m_res and m_cnt and m_st and m_ing):
                continue
            ing: dict[str, int] = {}
            for ik, iv in re.findall(r'"([^"]+)":\s*(\d+)', m_ing.group(1)):
                ing[ik] = int(iv)
            recipes.append(
                {
                    "order": r_idx,
                    "result": m_res.group(1),
                    "count": int(m_cnt.group(1)),
                    "station": STATION_ENUM_TO_ID.get(m_st.group(1), "station_anywhere"),
                    "ing": ing,
                }
            )
    return items, recipes


def _format_gd_val(val: Any) -> str:
    if isinstance(val, str):
        return json.dumps(val, ensure_ascii=False)
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        s = f"{val:.3f}".rstrip("0")
        return s + "0" if s.endswith(".") else s
    if isinstance(val, list) and len(val) in (3, 4) and all(isinstance(x, (int, float)) for x in val):
        parts = ", ".join(f"{float(x):.2f}" for x in val)
        return f"Color({parts})"
    return json.dumps(val, ensure_ascii=False)


def compile_gamedata_payload(items_list: list[tuple[str, dict[str, Any]]], recipes_list: list[dict[str, Any]]) -> dict[str, Any]:
    """Build deterministic JSON payload for `data/gamedata_compiled.json` (zero GDScript constant-pool limit)."""
    reserved_meta = {
        "id", "entity_type", "order", "tags", "tier", "code_refs",
        "uses_vfx", "crafted_at", "dropped_by", "harvested_from", "aliases",
    }
    st_id_to_int = {
        "station_anywhere": 0,
        "station_workbench": 1,
        "station_furnace": 2,
        "station_altar": 3,
    }
    items_out: dict[str, dict[str, Any]] = {}
    for item_id, data in items_list:
        entry: dict[str, Any] = {}
        for k, v in data.items():
            if k in reserved_meta or v is None:
                continue
            entry[k] = v
        items_out[item_id] = entry

    recipes_out: list[dict[str, Any]] = []
    for r_idx, rec in enumerate(recipes_list):
        st_id = str(rec.get("station", "station_anywhere"))
        recipes_out.append({
            "order": int(rec.get("order", r_idx)),
            "result": str(rec["result"]),
            "count": int(rec["count"]),
            "station": st_id_to_int.get(st_id, 0),
            "station_id": st_id,
            "ing": {str(ik): int(iv) for ik, iv in (rec.get("ing") or {}).items()},
        })
    return {
        "schema_version": 2,
        "item_count": len(items_out),
        "recipe_count": len(recipes_out),
        "items": items_out,
        "recipes": recipes_out,
    }


def render_gamedata_gd(items_list: list[tuple[str, dict[str, Any]]], recipes_list: list[dict[str, Any]]) -> str:
    """Emit compact JSON-backed `scripts/core/game_data.gd` supporting 3,120+ items with O(1) startup and zero constant-pool overflow."""
    return '''class_name GameData
extends RefCounted

## Central 3D Sandbox Item, Tool/Weapon, 3D Structure & Crafting Recipe Registry.
## Auto-synced from Obsidian Gameplay Knowledge Graph (`vault/02-Items` + `vault/03-Recipes`) via `tools/gameplay_kg_engine.py`.
## Backed by `res://data/gamedata_compiled.json` so 3,120+ items & 2,600+ recipes load in <8ms with zero GDScript constant-pool limit.

enum Station {
	ANYWHERE = 0,
	WORKBENCH = 1,
	FURNACE = 2,
	ALTAR = 3,
}

const _INT_KEYS: Array[String] = [
	"power", "damage", "mana_cost", "max_summons", "bonus_hp", "bonus_mana",
	"defense", "double_jump", "dash_bash", "auto_mana", "summon_slots",
	"turret_slots", "lifesteal", "wing_tier", "perm_hp", "perm_fruit_hp",
	"heal", "mana", "proj_count",
]

static var _loaded: bool = false
static var ITEMS: Dictionary = _init_items()
static var RECIPES: Array = _init_recipes()


static func _init_items() -> Dictionary:
	_ensure_loaded()
	return ITEMS


static func _init_recipes() -> Array:
	_ensure_loaded()
	return RECIPES


static func _ensure_loaded() -> void:
	if _loaded:
		return
	_loaded = true
	ITEMS = {}
	RECIPES = []
	var abs_p: String = ProjectSettings.globalize_path("res://data/gamedata_compiled.json")
	if not FileAccess.file_exists(abs_p):
		push_error("[GameData] Missing res://data/gamedata_compiled.json")
		return
	var f: FileAccess = FileAccess.open(abs_p, FileAccess.READ)
	if f == null:
		push_error("[GameData] Failed to open res://data/gamedata_compiled.json")
		return
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	f.close()
	if not (parsed is Dictionary):
		push_error("[GameData] Invalid JSON in res://data/gamedata_compiled.json")
		return
	var root: Dictionary = parsed as Dictionary
	var raw_items: Variant = root.get("items", {})
	if raw_items is Dictionary:
		for k in (raw_items as Dictionary).keys():
			var iid: String = String(k)
			var src_v: Variant = (raw_items as Dictionary)[k]
			if not (src_v is Dictionary):
				continue
			var d: Dictionary = (src_v as Dictionary).duplicate(true)
			if d.has("glow") and d["glow"] is Array:
				var ga: Array = d["glow"] as Array
				if ga.size() >= 3:
					d["glow"] = Color(float(ga[0]), float(ga[1]), float(ga[2]), float(ga[3]) if ga.size() >= 4 else 1.0)
			for ik in _INT_KEYS:
				if d.has(ik) and (d[ik] is float or d[ik] is int):
					d[ik] = int(round(float(d[ik])))
			ITEMS[iid] = d

	var raw_rec: Variant = root.get("recipes", [])
	if raw_rec is Array:
		for rv in raw_rec as Array:
			if not (rv is Dictionary):
				continue
			var r: Dictionary = rv as Dictionary
			var ing_out: Dictionary = {}
			var ing_raw: Variant = r.get("ing", {})
			if ing_raw is Dictionary:
				for ik2 in (ing_raw as Dictionary).keys():
					ing_out[String(ik2)] = int(round(float((ing_raw as Dictionary)[ik2])))
			RECIPES.append({
				"result": String(r.get("result", "")),
				"count": int(round(float(r.get("count", 1)))),
				"station": int(round(float(r.get("station", 0)))),
				"ing": ing_out,
			})


static func station_label(station_id: int) -> String:
	if station_id == Station.WORKBENCH:
		return "Cần: Bàn Chế Tạo 3D"
	if station_id == Station.FURNACE:
		return "Cần: Lò Nung Đá 3D"
	if station_id == Station.ALTAR:
		return "Cần: Tế Đàn Cổ"
	return "Chế tay mọi nơi"
'''


# ==============================================================================
# 2. OBSIDIAN VAULT SEEDER (COMPLETE GAMEPLAY KNOWLEDGE GRAPH + COLOR GRAPH VIEW)
# ==============================================================================
def _write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _seed_obsidian_config() -> None:
    obs_dir = VAULT_DIR / ".obsidian"
    obs_dir.mkdir(parents=True, exist_ok=True)

    _write_file(
        obs_dir / "app.json",
        json.dumps(
            {
                "showFrontmatter": True,
                "useMarkdownLinks": False,
                "newLinkFormat": "shortest",
                "defaultViewMode": "preview",
                "readableLineLength": True,
                "strictLineBreaks": False,
            },
            indent=2,
        ),
    )
    _write_file(
        obs_dir / "appearance.json",
        json.dumps({"accentColor": "#5ce8ff", "theme": "obsidian"}, indent=2),
    )
    _write_file(
        obs_dir / "core-plugins.json",
        json.dumps(
            {
                "file-explorer": True,
                "global-search": True,
                "switcher": True,
                "graph": True,
                "backlink": True,
                "canvas": True,
                "outgoing-link": True,
                "tag-pane": True,
                "properties": True,
                "page-preview": True,
                "command-palette": True,
                "bookmarks": True,
                "outline": True,
                "file-recovery": True,
            },
            indent=2,
        ),
    )
    _write_file(
        obs_dir / "graph.json",
        json.dumps(
            {
                "collapse-filter": False,
                "search": "",
                "showTags": False,
                "showAttachments": False,
                "hideUnresolved": False,
                "showOrphans": True,
                "collapse-color-groups": False,
                "colorGroups": [
                    {"query": "tag:#hub", "color": {"a": 1, "rgb": _rgb_int("#f5c542")}},
                    {"query": "tag:#campaign", "color": {"a": 1, "rgb": _rgb_int("#ffd166")}},
                    {"query": "tag:#dungeon", "color": {"a": 1, "rgb": _rgb_int("#38d9a9")}},
                    {"query": "tag:#npc", "color": {"a": 1, "rgb": _rgb_int("#74c0fc")}},
                    {"query": "tag:#hero", "color": {"a": 1, "rgb": _rgb_int("#ff6eb4")}},
                    {"query": "tag:#item/weapon", "color": {"a": 1, "rgb": _rgb_int("#ff475e")}},
                    {"query": "tag:#item/tool", "color": {"a": 1, "rgb": _rgb_int("#ff9642")}},
                    {"query": "tag:#item/armor OR tag:#item/skin", "color": {"a": 1, "rgb": _rgb_int("#b388ff")}},
                    {"query": "tag:#item/material OR tag:#item/consumable", "color": {"a": 1, "rgb": _rgb_int("#4ef2a8")}},
                    {"query": "tag:#station OR tag:#structure OR tag:#node", "color": {"a": 1, "rgb": _rgb_int("#ffbd42")}},
                    {"query": "tag:#recipe", "color": {"a": 1, "rgb": _rgb_int("#48e4ff")}},
                    {"query": "tag:#boss/event", "color": {"a": 1, "rgb": _rgb_int("#f783ac")}},
                    {"query": "tag:#mob OR tag:#boss", "color": {"a": 1, "rgb": _rgb_int("#e62c6d")}},
                    {"query": "tag:#vfx OR tag:#system", "color": {"a": 1, "rgb": _rgb_int("#6eb5ff")}},
                ],
                "collapse-display": False,
                "showArrow": True,
                "textFadeMultiplier": -0.5,
                "nodeSizeMultiplier": 1.15,
                "lineSizeMultiplier": 1.0,
                "collapse-forces": False,
                "centerStrength": 0.48,
                "repelStrength": 12.0,
                "linkStrength": 0.85,
                "linkDistance": 220,
                "scale": 0.9,
                "close": False,
            },
            indent=2,
        ),
    )


def seed_vault() -> dict[str, Any]:
    """Seed the complete Obsidian Gameplay Knowledge Graph from the current Godot 4.4 codebase."""
    VAULT_DIR.mkdir(parents=True, exist_ok=True)
    _seed_obsidian_config()

    items_map, recipes_list = parse_gdscript_gamedata()

    # Cross-reference maps for rich [[wikilinks]]
    recipe_id_by_result: dict[str, list[str]] = {}
    recipes_using_item: dict[str, list[str]] = {}
    for rec in recipes_list:
        rid = f"recipe_{rec['result']}"
        recipe_id_by_result.setdefault(rec["result"], []).append(rid)
        for ing_id in rec["ing"].keys():
            recipes_using_item.setdefault(ing_id, []).append(rid)

    drops_from_nodes: dict[str, list[str]] = {
        "item_wood": ["node_tree_oak", "node_tree_blossom"],
        "item_stone": ["node_rock_stone", "node_ore_copper", "node_ore_iron"],
        "item_ore_copper": ["node_ore_copper", "mob_slime"],
        "item_ore_iron": ["node_ore_iron", "mob_raider", "mob_golem"],
        "item_crystal_aether": ["node_crystal_aether", "mob_golem", "node_treasure_chest"],
        "item_ore_crimson": ["node_ore_crimson"],
        "item_gel": ["mob_slime"],
        "item_lens": ["mob_raider", "node_treasure_chest"],
        "item_bar_iron": ["node_treasure_chest"],
        "item_potion_heal": ["node_treasure_chest", "boss_malakor"],
        "item_core_crimson": ["boss_malakor"],
        "item_bar_aether": ["boss_malakor"],
        "sword_bloodmoon": ["boss_malakor"],
    }
    vfx_by_item: dict[str, list[str]] = {
        "pickaxe_copper": ["vfx_slash_arc"],
        "pickaxe_iron": ["vfx_slash_arc"],
        "pickaxe_aether": ["vfx_slash_arc"],
        "sword_explorer": ["vfx_slash_arc"],
        "sword_rune": ["vfx_slash_arc"],
        "staff_starlight": ["vfx_star_bolt"],
        "sword_bloodmoon": ["vfx_slash_arc", "vfx_sword_wave"],
    }
    tier_by_item: dict[str, int] = {
        "pickaxe_copper": 0, "sword_explorer": 0, "item_torch": 0, "item_wood": 0, "item_stone": 0,
        "item_potion_heal": 1, "item_workbench": 1, "item_brick": 1, "item_gel": 1, "item_ore_copper": 1,
        "item_furnace": 2, "item_bar_copper": 2, "item_ore_iron": 2, "item_bar_iron": 2, "sword_rune": 2,
        "pickaxe_iron": 2, "armor_vanguard": 2, "item_lens": 2,
        "item_crystal_aether": 3, "item_ore_crimson": 3, "item_bar_aether": 3, "staff_starlight": 3,
        "pickaxe_aether": 3, "item_boss_idol": 3,
        "item_core_crimson": 4, "sword_bloodmoon": 4,
        "skin_purin": 0, "skin_unicorn": 0,
        "skin_chiikawa": 0, "skin_hachiware": 0, "skin_usagi": 0,
    }

    # 1. Seed 02-Items/* (all 28 items with lossless YAML matching GameData.ITEMS)
    for item_id, idata in items_map.items():
        kind = str(idata.get("kind", "material"))
        sub = ITEM_SUBFOLDER_BY_KIND.get(kind, "02-Items/Materials")
        tag = ITEM_TAG_BY_KIND.get(kind, "item/material")
        fm: dict[str, Any] = {
            "id": item_id,
            "entity_type": "item",
            "order": int(idata.get("order", 0)),
            "tier": tier_by_item.get(item_id, 1),
            "tags": ["item", tag],
        }
        for k, v in idata.items():
            if k == "order":
                continue
            fm[k] = v
        if item_id in vfx_by_item:
            fm["uses_vfx"] = vfx_by_item[item_id]
        if item_id in drops_from_nodes:
            fm["dropped_by"] = drops_from_nodes[item_id]
        fm["code_refs"] = ["scripts/core/game_data.gd", "scripts/entities/player_2d3d.gd", "scripts/main_game.gd"]

        crafted_links = ", ".join(f"[[{r}]]" for r in recipe_id_by_result.get(item_id, [])) or "_Không chế tạo (khởi đầu / rớt đồ)_"
        used_in_links = ", ".join(f"[[{r}]]" for r in recipes_using_item.get(item_id, [])) or "_Chưa là nguyên liệu công thức nào_"
        source_links = ", ".join(f"[[{s}]]" for s in drops_from_nodes.get(item_id, [])) or "_Khởi đầu / Chế tạo_"
        vfx_links = ", ".join(f"[[{v}]]" for v in vfx_by_item.get(item_id, [])) or "_Không kích hoạt VFX chiến đấu_"
        extra_links: list[str] = []
        if item_id == "skin_purin":
            extra_links.append("- Mở khóa ngoại hình: [[hero_purin]]")
        elif item_id == "skin_unicorn":
            extra_links.append("- Mở khóa ngoại hình: [[hero_unicorn]]")
        elif item_id == "skin_chiikawa":
            extra_links.append("- Mở khóa ngoại hình: [[hero_chiikawa]]")
        elif item_id == "skin_hachiware":
            extra_links.append("- Mở khóa ngoại hình: [[hero_hachiware]]")
        elif item_id == "skin_usagi":
            extra_links.append("- Mở khóa ngoại hình: [[hero_usagi]]")
        elif item_id == "armor_vanguard":
            extra_links.append("- Nâng cấp giáp & ngoại hình: [[hero_vanguard]]")
        elif item_id == "item_workbench":
            extra_links.append("- Đặt xuống tạo trạm: [[station_workbench]]")
        elif item_id == "item_furnace":
            extra_links.append("- Đặt xuống tạo trạm: [[station_furnace]]")
        elif item_id == "item_boss_idol":
            extra_links.append("- Triệu hồi Boss: [[boss_malakor]]")

        extra_sec = ("\n" + "\n".join(extra_links)) if extra_links else ""
        body = (
            f"# {idata['name']} (`{item_id}`)\n\n"
            f"> {idata.get('desc', '')}\n\n"
            f"## Liên kết đồ thị (Knowledge Graph)\n"
            f"- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_crafting_and_inventory]]\n"
            f"- Công thức tạo ra: {crafted_links}\n"
            f"- Dùng làm nguyên liệu cho: {used_in_links}\n"
            f"- Nguồn thu thập / Rớt từ: {source_links}\n"
            f"- Hiệu ứng 2D3D VFX: {vfx_links}"
            f"{extra_sec}\n"
        )
        _write_file(VAULT_DIR / sub / f"{item_id}.md", _dump_note(fm, body))

    # 2. Seed 03-Recipes/* (all 15 recipes)
    for rec in recipes_list:
        rid = f"recipe_{rec['result']}"
        res_name = items_map.get(rec["result"], {}).get("name", rec["result"])
        fm = {
            "id": rid,
            "entity_type": "recipe",
            "order": int(rec["order"]),
            "result": rec["result"],
            "count": int(rec["count"]),
            "station": rec["station"],
            "ing": rec["ing"],
            "tags": ["recipe"],
            "code_refs": ["scripts/core/game_data.gd", "scripts/ui/game_hud.gd"],
        }
        ing_bullets = "\n".join(
            f"- [[{ik}]] × {iv} ({items_map.get(ik, {}).get('name', ik)})"
            for ik, iv in rec["ing"].items()
        )
        body = (
            f"# Công thức: {res_name} (`{rid}`)\n\n"
            f"- **Thành phẩm**: [[{rec['result']}]] × {rec['count']}\n"
            f"- **Trạm yêu cầu**: [[{rec['station']}]]\n"
            f"- **Hệ thống**: [[sys_crafting_and_inventory]] · [[00-MOC-Gameplay-Graph]]\n\n"
            f"## Nguyên liệu\n{ing_bullets}\n"
        )
        _write_file(VAULT_DIR / "03-Recipes" / f"{rid}.md", _dump_note(fm, body))

    # 3. Seed 01-Heroes/* (4 playable 8-dir heroes + 2D3D Gemini companion)
    heroes_specs = [
        (
            "hero_unicorn",
            "Hamster Cưỡi Kỳ Lân Cầu Vồng (8-Dir)",
            ["hero", "hero/default"],
            {
                "sheet_prefix": "res://assets/characters/hero_unicorn",
                "frame_px": [96, 96],
                "hframes": 16,
                "vframes": 8,
                "quad_size": [3.0, 3.0],
                "quad_y": 1.1875,
                "contact_scale": [1.45, 0.95],
                "dash_color": "#ff94d6",
                "skin_item": "skin_unicorn",
                "code_refs": ["scripts/entities/player_2d3d.gd", "tools/bake_game_assets.py"],
            },
            (
                "# Hamster Cưỡi Kỳ Lân Cầu Vồng (`hero_unicorn`)\n\n"
                "- Nhân vật mặc định chuẩn **True 2D3D 96×96 (`32 texels/m`)**.\n"
                "- Toàn bộ animation di chuyển (`walk` 6 frame phi nước đại 4 chân) & tấn công (`attack` 6 frame chồm cao húc sừng vàng) thuộc về **Kỳ Lân Cầu Vồng**, Hamster dáng tam giác onigiri nhún trên lưng.\n"
                "- Vật phẩm kích hoạt: [[skin_unicorn]] (hoặc nhấn `[P]`).\n"
                "- Đồng hành cùng: [[companion_gemini]] · Kỹ năng lướt: [[skill_dash]] · Cận chiến: [[vfx_slash_arc]].\n"
                "- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].\n"
            ),
        ),
        (
            "hero_purin",
            "Purin Pudding (8-Dir)",
            ["hero"],
            {
                "sheet_prefix": "res://assets/characters/hero_purin",
                "frame_px": [64, 64],
                "hframes": 16,
                "vframes": 8,
                "quad_size": [2.0, 2.0],
                "quad_y": 0.71875,
                "contact_scale": [0.95, 0.72],
                "dash_color": "#7ceeff",
                "skin_item": "skin_purin",
                "code_refs": ["scripts/entities/player_2d3d.gd", "tools/bake_game_assets.py"],
            },
            (
                "# Purin Pudding (`hero_purin`)\n\n"
                "- Ngoại hình 8 hướng `64×64` béo tròn, tai nhỏ cụp sát đầu, mũ beret nâu có cuống, mặt `:3`, đuôi vẫy và dấu `*` phía sau.\n"
                "- Vật phẩm kích hoạt: [[skin_purin]] (hoặc nhấn `[P]`).\n"
                "- Đồng hành cùng: [[companion_gemini]] · Kỹ năng: [[skill_dash]] · [[vfx_slash_arc]].\n"
                "- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].\n"
            ),
        ),
        (
            "hero_chiikawa",
            "Chiikawa Gấu Trắng (8-Dir)",
            ["hero"],
            {
                "sheet_prefix": "res://assets/characters/hero_chiikawa",
                "frame_px": [64, 64],
                "hframes": 16,
                "vframes": 8,
                "quad_size": [2.0, 2.0],
                "quad_y": 0.71875,
                "contact_scale": [0.95, 0.72],
                "dash_color": "#ffb3d1",
                "skin_item": "skin_chiikawa",
                "code_refs": ["scripts/entities/player_2d3d.gd", "tools/bake_game_assets.py"],
            },
            (
                "# Chiikawa Gấu Trắng (`hero_chiikawa`)\n\n"
                "- Ngoại hình 8 hướng `64×64` thân trắng marshmallow tròn mập, hai tai gấu tròn nhỏ, má hồng sọc chéo, nụ cười `:3`, đuôi cục bông trắng tròn phía sau và gậy Sasumata hồng pastel.\n"
                "- Vật phẩm kích hoạt: [[skin_chiikawa]] (hoặc nhấn `[P]`).\n"
                "- Đồng hành cùng: [[companion_gemini]] · Kỹ năng: [[skill_dash]] · [[vfx_slash_arc]].\n"
                "- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].\n"
            ),
        ),
        (
            "hero_hachiware",
            "Hachiware Mèo Mái Xanh (8-Dir)",
            ["hero"],
            {
                "sheet_prefix": "res://assets/characters/hero_hachiware",
                "frame_px": [64, 64],
                "hframes": 16,
                "vframes": 8,
                "quad_size": [2.0, 2.0],
                "quad_y": 0.71875,
                "contact_scale": [0.95, 0.72],
                "dash_color": "#6ec6ff",
                "skin_item": "skin_hachiware",
                "code_refs": ["scripts/entities/player_2d3d.gd", "tools/bake_game_assets.py"],
            },
            (
                "# Hachiware Mèo Mái Xanh (`hero_hachiware`)\n\n"
                "- Ngoại hình 8 hướng `64×64` thân trắng tròn với mái tóc & tai mèo nhọn xanh trời chia đỉnh chữ V ngược đặc trưng, đuôi mèo xanh dựng sau lưng, miệng `:3` thè lưỡi hồng và gậy Sasumata xanh trời.\n"
                "- Vật phẩm kích hoạt: [[skin_hachiware]] (hoặc nhấn `[P]`).\n"
                "- Đồng hành cùng: [[companion_gemini]] · Kỹ năng: [[skill_dash]] · [[vfx_slash_arc]].\n"
                "- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].\n"
            ),
        ),
        (
            "hero_usagi",
            "Usagi Thỏ Vàng (8-Dir)",
            ["hero"],
            {
                "sheet_prefix": "res://assets/characters/hero_usagi",
                "frame_px": [64, 64],
                "hframes": 16,
                "vframes": 8,
                "quad_size": [2.0, 2.0],
                "quad_y": 0.71875,
                "contact_scale": [0.95, 0.72],
                "dash_color": "#ffe478",
                "skin_item": "skin_usagi",
                "code_refs": ["scripts/entities/player_2d3d.gd", "tools/bake_game_assets.py"],
            },
            (
                "# Usagi Thỏ Vàng (`hero_usagi`)\n\n"
                "- Ngoại hình 8 hướng `64×64` thân vàng kem bơ mềm, đôi tai thỏ dài dựng thẳng sát nhau lót lòng tai hồng pastel, mắt sáng long lanh, đuôi bông thỏ màu trắng nổi bật sau lưng và trượng ánh vàng.\n"
                "- Vật phẩm kích hoạt: [[skin_usagi]] (hoặc nhấn `[P]`).\n"
                "- Đồng hành cùng: [[companion_gemini]] · Kỹ năng: [[skill_dash]] · [[vfx_slash_arc]].\n"
                "- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].\n"
            ),
        ),
        (
            "hero_wanderer",
            "Kaelen Thợ Săn Aether (8-Dir)",
            ["hero"],
            {
                "sheet_prefix": "res://assets/characters/hero_wanderer",
                "frame_px": [64, 64],
                "hframes": 16,
                "vframes": 8,
                "quad_size": [2.0, 2.0],
                "quad_y": 0.71875,
                "contact_scale": [0.95, 0.72],
                "dash_color": "#7ceeff",
                "starter_weapon": "sword_explorer",
                "code_refs": ["scripts/entities/player_2d3d.gd", "tools/bake_game_assets.py"],
            },
            (
                "# Kaelen Thợ Săn Aether (`hero_wanderer`)\n\n"
                "- Nhân vật thám hiểm 8 hướng `64×64` với vũ khí khởi đầu [[sword_explorer]] và nâng cấp lên [[hero_vanguard]] khi mặc [[armor_vanguard]].\n"
                "- Đồng hành cùng: [[companion_gemini]] · [[skill_dash]] · [[00-MOC-Gameplay-Graph]].\n"
            ),
        ),
        (
            "hero_vanguard",
            "Hộ Vệ Long Huyết (8-Dir)",
            ["hero"],
            {
                "sheet_prefix": "res://assets/characters/hero_vanguard",
                "frame_px": [64, 64],
                "hframes": 16,
                "vframes": 8,
                "quad_size": [2.0, 2.0],
                "quad_y": 0.71875,
                "contact_scale": [0.95, 0.72],
                "dash_color": "#ff6268",
                "unlocked_by": "armor_vanguard",
                "code_refs": ["scripts/entities/player_2d3d.gd", "tools/bake_game_assets.py"],
            },
            (
                "# Hộ Vệ Long Huyết (`hero_vanguard`)\n\n"
                "- Ngoại hình giáp đỏ cao cấp 8 hướng `64×64`, mở khóa khi trang bị [[armor_vanguard]] (+60 HP, +6 DEF) hoặc xoay `[P]`.\n"
                "- Vũ khí cuối phù hợp: [[sword_bloodmoon]] (phóng [[vfx_sword_wave]]).\n"
                "- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].\n"
            ),
        ),
        (
            "companion_gemini",
            "Trợ Lý Gemini Star-Spirit (8-Dir 2D3D)",
            ["hero", "system"],
            {
                "sheet_prefix": "res://assets/characters/companion_gemini",
                "frame_px": [48, 48],
                "hframes": 8,
                "vframes": 8,
                "quad_size": [1.5, 1.5],
                "hover_y": 1.28,
                "idle_cols": [0, 1, 2, 3],
                "busy_cols": [4, 5, 6, 7],
                "code_refs": ["scripts/core/live_ai_bridge.gd", "tools/bake_game_assets.py"],
            },
            (
                "# Trợ Lý Gemini Star-Spirit (`companion_gemini`)\n\n"
                "- Trợ lý AI đồng hành dạng **8-Direction Animated 2D3D Pixel-PBR (`48×48`)** bay bên vai nhân vật.\n"
                "- **Chờ (cột 0–3)**: Sao 4 cánh xanh cyan-tím, mắt pixel cyan phát sáng.\n"
                "- **Đang suy luận/sửa code Carbon-High (cột 4–7)**: Sao 4 cánh hóa vàng rực, mắt cười `^ ^` cùng 3 tia sao vàng quay 360°.\n"
                "- Điều khiển bởi: [[sys_live_agent_studio]] · [[00-MOC-Gameplay-Graph]].\n"
            ),
        ),
    ]
    for hid, hname, htags, hprops, hbody in heroes_specs:
        hprops_mp = {**hprops, "vframes": 24, "pitch_bands_deg": [8.5, 28.0, -16.0]}
        fm = {"id": hid, "entity_type": "hero", "name": hname, "tags": htags, **hprops_mp}
        _write_file(VAULT_DIR / "01-Heroes" / f"{hid}.md", _dump_note(fm, hbody))

    # 4. Seed 04-Stations-and-Nodes/* (4 stations + 8 resource nodes)
    stations_specs = [
        ("station_anywhere", "Chế Tay Mọi Nơi (Station.ANYWHERE)", 0, None, "Chế tạo cơ bản mọi lúc không cần trạm 3D."),
        ("station_workbench", "Bàn Chế Tạo 3D (Station.WORKBENCH)", 1, "item_workbench", "Mở khóa rèn vũ khí, công cụ, giáp, bình máu và Lò Nung Đá 3D (bán kính 6.2m)."),
        ("station_furnace", "Lò Nung Đá 3D (Station.FURNACE)", 2, "item_furnace", "Nung Quặng Đồng/Sắt và Tinh Thể Aether thành Thỏi kim loại (bán kính 6.2m)."),
        ("station_altar", "Tế Đàn Cổ (Station.ALTAR)", 3, None, "Trạm nghi lễ triệu hồi [[boss_malakor]] khi được đặt trên bản đồ."),
    ]
    for sid, sname, senum, sitem, sdesc in stations_specs:
        used_recs = [f"[[recipe_{r['result']}]]" for r in recipes_list if r["station"] == sid]
        fm = {
            "id": sid,
            "entity_type": "station",
            "name": sname,
            "station_enum": senum,
            "placed_by_item": sitem,
            "radius": 6.2,
            "tags": ["station"],
            "code_refs": ["scripts/core/game_data.gd", "scripts/world/world_3d_map.gd"],
        }
        item_line = f"- Vật phẩm đặt trạm: [[{sitem}]]\n" if sitem else ""
        rec_line = ", ".join(used_recs) if used_recs else "_Không có công thức cố định_"
        body = (
            f"# {sname}\n\n"
            f"> {sdesc}\n\n"
            f"{item_line}"
            f"- Các công thức mở khóa tại đây: {rec_line}\n"
            f"- Hệ thống: [[sys_crafting_and_inventory]] · [[00-MOC-Gameplay-Graph]]\n"
        )
        _write_file(VAULT_DIR / "04-Stations-and-Nodes" / f"{sid}.md", _dump_note(fm, body))

    nodes_specs = [
        ("node_tree_oak", "Cây Sồi Cổ Thụ", "tree_oak", 55.0, 0, "item_wood", 4),
        ("node_tree_blossom", "Cây Hoa Cổ Thụ", "tree_blossom", 55.0, 0, "item_wood", 4),
        ("node_rock_stone", "Tảng Đá Mỏ", "rock_stone", 60.0, 25, "item_stone", 4),
        ("node_ore_copper", "Mỏ Quặng Đồng 3D", "ore_copper", 72.0, 30, "item_ore_copper", 3),
        ("node_ore_iron", "Mỏ Quặng Sắt 3D", "ore_iron", 95.0, 35, "item_ore_iron", 3),
        ("node_crystal_aether", "Cụm Tinh Thể Aether", "crystal_aether", 120.0, 55, "item_crystal_aether", 3),
        ("node_ore_crimson", "Mỏ Huyết Tinh Cổ", "ore_crimson", 140.0, 60, "item_ore_crimson", 3),
        ("node_treasure_chest", "Rương Kho Báu 3D", "treasure_chest", 20.0, 0, "item_potion_heal", 2),
    ]
    for nid, nname, nkind, nhp, nreq, ndrop, ncnt in nodes_specs:
        fm = {
            "id": nid,
            "entity_type": "resource_node",
            "node_kind": nkind,
            "name": nname,
            "max_hp": nhp,
            "req_power": nreq,
            "drop_id": ndrop,
            "drop_count": ncnt,
            "tags": ["node"],
            "code_refs": ["scripts/world/resource_node_3d.gd", "scripts/main_game.gd"],
        }
        extra = ""
        if nkind in ("ore_copper", "ore_iron"):
            extra = "- Rớt kèm: [[item_stone]] × 1\n"
        elif nkind == "treasure_chest":
            extra = "- Loot kho báu: [[item_potion_heal]] ×2, [[item_bar_iron]] ×3, [[item_crystal_aether]] ×3, [[item_lens]] ×2\n"
        body = (
            f"# {nname} (`{nid}`)\n\n"
            f"- Máu: `{nhp}` | Yêu cầu sức đào (`req_power`): `{nreq}`\n"
            f"- Vật phẩm rớt chính: [[{ndrop}]] × {ncnt}\n"
            f"{extra}"
            f"- Tương tác với: [[sys_sandbox_dev]] · [[00-MOC-Gameplay-Graph]]\n"
        )
        _write_file(VAULT_DIR / "04-Stations-and-Nodes" / f"{nid}.md", _dump_note(fm, body))

    # 5. Seed 05-Enemies-and-Bosses/*
    enemies_specs = [
        (
            "mob_slime", "Slime Tinh Thể", "mob",
            {"max_hp": 52, "touch_damage": 10, "move_speed": 3.2, "radius": 0.52, "quad_size": [1.65, 1.65], "drops": ["item_gel", "item_ore_copper"], "code_refs": ["scripts/entities/enemy_actor.gd", "tools/bake_game_assets.py"]},
            "# Slime Tinh Thể (`mob_slime`)\n\n- Quái 8 hướng 2D3D (`64×64`, 8 frame nhảy).\n- Rớt đồ: [[item_gel]] (1–2), [[item_ore_copper]] (1).\n- Liên kết: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]].\n",
        ),
        (
            "mob_raider", "Kỵ Sĩ Hắc Ám", "mob",
            {"max_hp": 88, "touch_damage": 16, "move_speed": 4.3, "radius": 0.48, "quad_size": [2.0, 2.0], "drops": ["item_lens", "item_ore_iron"], "code_refs": ["scripts/entities/enemy_actor.gd", "tools/bake_game_assets.py"]},
            "# Kỵ Sĩ Hắc Ám (`mob_raider`)\n\n- Sát thủ Oni mặt nạ xương 8 hướng 2D3D (`64×64`, 12 frame).\n- Rớt đồ: [[item_lens]] (1–2), [[item_ore_iron]] (1).\n- Liên kết: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]].\n",
        ),
        (
            "mob_golem", "Người Đá Aether", "mob",
            {"max_hp": 165, "touch_damage": 22, "move_speed": 2.6, "radius": 0.78, "quad_size": [2.65, 2.65], "drops": ["item_crystal_aether", "item_ore_iron"], "code_refs": ["scripts/entities/enemy_actor.gd", "tools/bake_game_assets.py"]},
            "# Người Đá Aether (`mob_golem`)\n\n- Golem bazan cổ đại 8 hướng 2D3D (`64×64`, 12 frame).\n- Rớt đồ: [[item_crystal_aether]] (2–3), [[item_ore_iron]] (2).\n- Liên kết: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]].\n",
        ),
        (
            "boss_malakor", "Chúa Tể Hư Không Malakor", "boss",
            {
                "max_hp": 1000, "phase_2_hp": 500, "touch_damage_p1": 22, "touch_damage_p2": 28,
                "hit_radius": 1.65, "quad_size": [4.2, 4.2], "summon_item": "item_boss_idol",
                "uses_vfx": ["vfx_void_orb"],
                "drops": ["item_core_crimson", "item_bar_aether", "item_potion_heal", "sword_bloodmoon"],
                "code_refs": ["scripts/entities/boss_malakor.gd", "scripts/main_game.gd", "tools/bake_game_assets.py"],
            },
            (
                "# Chúa Tể Hư Không Malakor (`boss_malakor`)\n\n"
                "- Boss 8 hướng 2D3D khổng lồ (`128×128`, 2 Giai đoạn — 1000 HP).\n"
                "- Triệu hồi bằng: [[item_boss_idol]] hoặc phím `[B]` (hoặc [[station_altar]]).\n"
                "- **Phase 1 (100% -> 50%)**: Đuổi 8 hướng, bắn 6 tia [[vfx_void_orb]], kẻ làn lao húc 3D, có thể triệu hồi [[mob_raider]].\n"
                "- **Phase 2 (<= 50%)**: Biến hình Huyết Nguyệt, sóng xung kích vòng tròn (né bằng Nhảy / [[skill_dash]]), 10 tia [[vfx_void_orb]], lao húc 3 lần liên tiếp.\n"
                "- **Chiến lợi phẩm**: [[item_core_crimson]] ×1, [[item_bar_aether]] ×6, [[item_potion_heal]] ×3, [[sword_bloodmoon]] ×1.\n"
                "- Liên kết: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]].\n"
            ),
        ),
    ]
    for eid, ename, etype, eprops, ebody in enemies_specs:
        fm = {"id": eid, "entity_type": etype, "name": ename, "tags": [etype], **eprops}
        _write_file(VAULT_DIR / "05-Enemies-and-Bosses" / f"{eid}.md", _dump_note(fm, ebody))

    # 6. Seed 06-Skills-and-VFX/*
    vfx_specs = [
        ("vfx_slash_arc", "Vệt Chém Cận Chiến 2D3D (6 Frame)", "assets/vfx/vfx_slash_arc", [64, 64], 6, 1, ["scripts/entities/player_2d3d.gd", "shaders/vfx_2d3d_sprite.gdshader"], "Hiệu ứng vệt chém vòng cung pixel 6 khung hình nhuộm theo màu vũ khí ([[sword_explorer]], [[sword_rune]], [[sword_bloodmoon]], các cúp đào)."),
        ("vfx_sword_wave", "Chưởng Sóng Kiếm 8 Hướng 2D3D (6 Frame)", "assets/vfx/vfx_sword_wave", [64, 64], 6, 8, ["scripts/combat/projectile_3d.gd", "shaders/vfx_2d3d_sprite.gdshader"], "Chưởng chém năng lượng hình trăng khuyết 8 hướng × 6 frame animate pixel-PBR, phóng ra bởi [[sword_bloodmoon]] (`melee_wave`)."),
        ("vfx_star_bolt", "Sao Băng Tinh Quang 8 Hướng 2D3D (6 Frame)", "assets/vfx/vfx_star_bolt", [48, 48], 6, 8, ["scripts/combat/projectile_3d.gd", "shaders/vfx_2d3d_sprite.gdshader"], "Đạn sao băng phép 8 hướng × 6 frame animate pixel-PBR, phóng ra bởi [[staff_starlight]]."),
        ("vfx_void_orb", "Cầu Lửa Hư Không Boss 8 Hướng 2D3D (6 Frame)", "assets/vfx/vfx_void_orb", [48, 48], 6, 8, ["scripts/combat/projectile_3d.gd", "scripts/entities/boss_malakor.gd"], "Đạn cầu lửa hư không 8 hướng × 6 frame animate pixel-PBR do [[boss_malakor]] bắn ra."),
        ("vfx_transform_burst", "Quầng Sao & Khói Mây Biến Hình 2D3D (8 Frame)", "assets/vfx/vfx_transform_burst", [64, 64], 8, 1, ["scripts/combat/vfx_manager.gd", "scripts/main_game.gd", "scripts/entities/player_2d3d.gd", "shaders/vfx_2d3d_sprite.gdshader"], "Hiệu ứng biến hình đa lớp True 2D3D Pixel-PBR (8 frame quầng khói mây + sao 4 cánh HDR + vòng trận pháp `vfx_magic_sigil` + hạt sao `vfx_star_sparkle`) khi hóa thân [[skin_chiikawa]], [[skin_hachiware]], [[skin_usagi]], [[skin_purin]], [[skin_unicorn]], [[armor_vanguard]] hoặc chuyển Phase của [[boss_malakor]]."),
        ("skill_dash", "Kỹ Năng Lướt Né (Shift Dodge Dash)", "", [0, 0], 0, 0, ["scripts/entities/player_2d3d.gd", "scripts/combat/vfx_manager.gd"], "Lướt nhanh `16.5 m/s` trong `0.20s`, bất tử `0.28s`, hồi chiêu `0.72s`, dùng để né đòn lao & sóng xung kích của [[boss_malakor]]. Đổi màu cầu vồng khi cưỡi [[hero_unicorn]]."),
    ]
    for vid, vname, vsheet, vpx, vhf, vvf, vrefs, vdesc in vfx_specs:
        fm = {
            "id": vid,
            "entity_type": "vfx",
            "name": vname,
            "sheet_prefix": vsheet,
            "frame_px": vpx,
            "hframes": vhf,
            "vframes": vvf,
            "tags": ["vfx"],
            "code_refs": vrefs,
        }
        body = f"# {vname} (`{vid}`)\n\n> {vdesc}\n\n- Liên kết: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]\n"
        _write_file(VAULT_DIR / "06-Skills-and-VFX" / f"{vid}.md", _dump_note(fm, body))

    # 7. Seed 07-Systems/*
    systems_specs = [
        (
            "sys_combat_and_physics", "Hệ Thống Chiến Đấu & Vật Lý 2.5D/3D",
            ["scripts/entities/player_2d3d.gd", "scripts/combat/projectile_3d.gd", "scripts/combat/vfx_manager.gd", "scripts/entities/dropped_item.gd"],
            "Di chuyển WASD theo góc nhìn camera, nhảy (`JUMP_VEL=9.4`), lướt [[skill_dash]], cận chiến [[vfx_slash_arc]], chưởng [[vfx_sword_wave]] / [[vfx_star_bolt]], sát thương chí mạng (20% ×1.6 + hitstop 32ms + camera trauma), đồ rớt 2D3D pixel hút nam châm.",
        ),
        (
            "sys_camera_3modes", "Hệ Thống 3 Góc Nhìn Camera ([V]) & Đa Góc Nghiêng Nhân Vật 24-View",
            ["scripts/main_game.gd", "scripts/entities/actor_2d3d_visual.gd", "scripts/ui/game_hud.gd", ".agents/rules/character-multi-pitch-angles.md"],
            "Phím `[V]` luân phiên 3 chế độ: (0) Thứ 3 Chính Giữa 3/4 Tilt-Shift, (1) Thứ 3 Góc Phải Over-the-Shoulder, (2) Thứ Nhất First-Person + vũ khí 3D cầm tay. Kết hợp `Actor2D3DVisual` tự động chuyển 3 dải góc nghiêng dọc (`vframes = 24`: Hàng `0..7` Góc Ngang Chuẩn `+8.5°`, Hàng `8..15` Góc Nghiêng Trên `+28.0°` khi `elev >= 28.5°`, Hàng `16..23` Góc Nghiêng Dưới `-16.0°` khi `elev <= -4.0°`).",
        ),
        (
            "sys_crafting_and_inventory", "Kho Đồ, Hotbar 9 Ô & Chế Tạo ([C]/[I])",
            ["scripts/core/game_data.gd", "scripts/entities/player_2d3d.gd", "scripts/ui/game_hud.gd"],
            "Hotbar 9 ô + túi đồ 20 ô pixel low-poly; chế tạo dựa trên khoảng cách tới [[station_workbench]], [[station_furnace]] và [[station_altar]]. Dữ liệu đồng bộ trực tiếp từ Obsidian Graph (`vault/02-Items` + `vault/03-Recipes`).",
        ),
        (
            "sys_sandbox_dev", "Mặt Phẳng Dev Sandbox (`Y = 0.0`) & Đồng Cỏ Hoa 3D",
            ["scripts/world/world_3d_map.gd", "scripts/main_game.gd", "shaders/pixel_world_pbr.gdshader", "shaders/meadow_flora_pbr.gdshader", "tools/bake_game_assets.py"],
            "Mặt phẳng thử nghiệm `128m × 128m` tại `Y = 0.0` sử dụng texture cỏ `128×128` (`4.0m × 4.0m`, `32 texels/m`) êm dịu ít tương phản gắt, tích hợp shader chống lặp lưới `organic_detile` + chống nhiễu chân trời ở góc nhìn thứ nhất, kết hợp `MultiMeshInstance3D` hoa dại & bụi cỏ 3D pixel-PBR 8 biến thể (`meadow_flora_albedo.png`) đung đưa theo gió không cản di chuyển (`rebuild_meadow_flora`). Tắt tự sinh quái mặc định và hỗ trợ `clear_world_objects()`.",
        ),
        (
            "sys_live_agent_studio", "Antigravity Agent Studio ([TAB]) & Obsidian KG MCP",
            ["scripts/ui/agent_studio_panel.gd", "scripts/core/live_ai_bridge.gd", "scripts/core/live_ai_director.gd", "tools/antigravity_live_daemon.py", "tools/obsidian_kg_mcp.py"],
            "Bảng studio 3 tab (Chat Carbon-High, Live Debug `[F3/F4]`, Update/Rollback) kết nối trực tiếp [[companion_gemini]], Obsidian Gameplay Knowledge Graph (`vault/`) và MCP server `terraria3d-kg`.",
        ),
    ]
    for sys_id, sys_name, srefs, sdesc in systems_specs:
        fm = {
            "id": sys_id,
            "entity_type": "system",
            "name": sys_name,
            "tags": ["system"],
            "code_refs": srefs,
        }
        body = f"# {sys_name} (`{sys_id}`)\n\n> {sdesc}\n\n- Liên kết: [[00-MOC-Gameplay-Graph]] · [[01-Architecture-and-Sync-Spec]]\n"
        _write_file(VAULT_DIR / "07-Systems" / f"{sys_id}.md", _dump_note(fm, body))

    # 8. Seed 00-Brain/* (MOC + Architecture Spec + Obsidian JSON Canvas!)
    moc_fm = {
        "id": "00-MOC-Gameplay-Graph",
        "entity_type": "hub",
        "name": "Bản Đồ Tri Thức Gameplay — Aetherfall: Terraria 3D2D",
        "tags": ["hub"],
        "code_refs": ["scripts/core/game_data.gd", "tools/gameplay_kg_engine.py", "tools/obsidian_kg_mcp.py"],
    }
    moc_body = (
        "# Bản Đồ Tri Thức Gameplay — Aetherfall: Terraria 3D2D\n\n"
        "> **Nguồn Chân Lý Duy Nhất (Single Source of Truth)** cho toàn bộ thiết kế gameplay, items, công thức, nhân vật, quái/Boss và kỹ năng 2D3D.\n"
        "> Mọi cập nhật gameplay sau này đều truy vấn & cập nhật qua **Obsidian Graph** + **MCP `terraria3d-kg`** trước khi implement vào Godot 4.4.\n\n"
        "## 1. Kiến Trúc & Đồng Bộ\n"
        "- [[01-Architecture-and-Sync-Spec]] — Quy trình Graph-First, schema YAML & lệnh sync\n"
        "- [[02-Progression-Tree.canvas]] — Sơ đồ Canvas tiến trình chế tạo & Boss\n"
        "- [[decisions-log]] — Nhật ký mọi thay đổi gameplay\n\n"
        "## 2. Nhân Vật 8 Hướng & Đồng Hành\n"
        "- [[hero_unicorn]] · [[hero_purin]] · [[hero_chiikawa]] · [[hero_hachiware]] · [[hero_usagi]] · [[hero_wanderer]] · [[hero_vanguard]] · [[companion_gemini]]\n\n"
        "## 3. Tiến Trình Items & Vũ Khí (31 Items)\n"
        "- **Khởi đầu (Tier 0)**: [[sword_explorer]] · [[pickaxe_copper]] · [[item_torch]] · [[item_wood]] · [[item_stone]] · [[skin_purin]] · [[skin_unicorn]] · [[skin_chiikawa]] · [[skin_hachiware]] · [[skin_usagi]]\n"
        "- **Cơ bản (Tier 1)**: [[item_workbench]] · [[item_brick]] · [[item_potion_heal]] · [[item_gel]] · [[item_ore_copper]]\n"
        "- **Sắt & Đồng (Tier 2)**: [[item_furnace]] · [[item_bar_copper]] · [[item_ore_iron]] · [[item_bar_iron]] · [[pickaxe_iron]] · [[sword_rune]] · [[armor_vanguard]] · [[item_lens]]\n"
        "- **Aether & Triệu Hồi (Tier 3)**: [[item_crystal_aether]] · [[item_ore_crimson]] · [[item_bar_aether]] · [[pickaxe_aether]] · [[staff_starlight]] · [[item_boss_idol]]\n"
        "- **Endgame Boss (Tier 4)**: [[item_core_crimson]] · [[sword_bloodmoon]]\n\n"
        "## 4. Trạm Chế Tạo & Tài Nguyên\n"
        "- Trạm: [[station_anywhere]] · [[station_workbench]] · [[station_furnace]] · [[station_altar]]\n"
        "- Mỏ & Cây: [[node_tree_oak]] · [[node_tree_blossom]] · [[node_rock_stone]] · [[node_ore_copper]] · [[node_ore_iron]] · [[node_crystal_aether]] · [[node_ore_crimson]] · [[node_treasure_chest]]\n\n"
        "## 5. Quái Vật & Boss 2D3D\n"
        "- [[mob_slime]] · [[mob_raider]] · [[mob_golem]] · [[boss_malakor]]\n\n"
        "## 6. Kỹ Năng & Hiệu Ứng 2D3D Pixel VFX\n"
        "- [[vfx_slash_arc]] · [[vfx_sword_wave]] · [[vfx_star_bolt]] · [[vfx_void_orb]] · [[skill_dash]]\n\n"
        "## 7. Hệ Thống Cốt Lõi\n"
        "- [[sys_combat_and_physics]] · [[sys_camera_3modes]] · [[sys_crafting_and_inventory]] · [[sys_sandbox_dev]] · [[sys_live_agent_studio]]\n"
    )
    _write_file(VAULT_DIR / "00-Brain" / "00-MOC-Gameplay-Graph.md", _dump_note(moc_fm, moc_body))

    arch_fm = {
        "id": "01-Architecture-and-Sync-Spec",
        "entity_type": "hub",
        "name": "Quy Trình Graph-First & Schema Đồng Bộ MCP",
        "tags": ["hub", "system"],
        "code_refs": ["tools/gameplay_kg_engine.py", "tools/obsidian_kg_mcp.py", "AGENTS.md"],
    }
    arch_body = (
        "# Quy Trình Graph-First & Schema Đồng Bộ MCP\n\n"
        "## Quy tắc vàng cho mọi bản cập nhật Gameplay\n"
        "1. **Tra cứu Graph trước khi sửa code**: Dùng MCP `terraria3d-kg` (`kg_search`, `kg_get_node`, `kg_impact_analysis`, `kg_trace_progression`) để biết chính xác mọi node, công thức, quái và file `.gd` liên quan.\n"
        "2. **Cập nhật Node Obsidian trước**: Tạo hoặc sửa file `.md` trong `vault/` bằng `kg_upsert_entity` (hoặc chỉnh trực tiếp trong Obsidian) đầy đủ YAML frontmatter và `[[wikilinks]]`.\n"
        "3. **Biên dịch đồng bộ sang Godot 4.4**: Chạy `kg_sync_gamedata(write_gdscript=True)` (hoặc `D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py sync --write-gd`) để tự động xuất `ITEMS` & `RECIPES` sang `scripts/core/game_data.gd` và cập nhật `vault/.kg_cache/graph_snapshot.json`.\n"
        "4. **Implement logic mở rộng & kiểm chứng QA**: Implement các hiệu ứng/AI/icon mới trong `.gd` & `tools/bake_game_assets.py`, sau đó chạy `--fixed-fps 60 -- --capture-qa`.\n\n"
        "## Danh sách 7 công cụ MCP (`terraria3d-kg`)\n"
        "- `kg_status()` — Tổng quan node/edge, kiểm tra link hỏng & đối chiếu lệch dữ liệu với `game_data.gd`.\n"
        "- `kg_search(query, entity_type, tag)` — Tìm kiếm node gameplay.\n"
        "- `kg_get_node(node_id, depth)` — Đọc YAML + nội dung + đồ thị lân cận N bước.\n"
        "- `kg_impact_analysis(node_id)` — Phân tích tác động ngược/xuôi tới công thức, vật phẩm, quái và file `.gd`.\n"
        "- `kg_trace_progression(target_id)` — Truy ngược cây tiến trình nguyên liệu để chế tạo mục tiêu.\n"
        "- `kg_upsert_entity(...)` — Tạo/cập nhật node Obsidian kèm ghi log tự động vào [[decisions-log]].\n"
        "- `kg_sync_gamedata(write_gdscript=True)` — Đồng bộ trực tiếp Obsidian Graph -> `scripts/core/game_data.gd`.\n"
    )
    _write_file(VAULT_DIR / "00-Brain" / "01-Architecture-and-Sync-Spec.md", _dump_note(arch_fm, arch_body))

    # Native Obsidian JSON Canvas Progression Tree!
    canvas_nodes = [
        {"id": "c_t0", "type": "file", "file": "02-Items/Tools/pickaxe_copper.md", "x": -620, "y": -260, "width": 240, "height": 110, "color": "2"},
        {"id": "c_wood", "type": "file", "file": "02-Items/Materials/item_wood.md", "x": -620, "y": -110, "width": 240, "height": 110, "color": "4"},
        {"id": "c_wb", "type": "file", "file": "04-Stations-and-Nodes/station_workbench.md", "x": -300, "y": -180, "width": 250, "height": 120, "color": "3"},
        {"id": "c_fn", "type": "file", "file": "04-Stations-and-Nodes/station_furnace.md", "x": -300, "y": 10, "width": 250, "height": 120, "color": "3"},
        {"id": "c_iron", "type": "file", "file": "02-Items/Tools/pickaxe_iron.md", "x": 30, "y": -220, "width": 240, "height": 110, "color": "2"},
        {"id": "c_arm", "type": "file", "file": "02-Items/Armor-Skins/armor_vanguard.md", "x": 30, "y": -60, "width": 240, "height": 110, "color": "6"},
        {"id": "c_aeth", "type": "file", "file": "02-Items/Materials/item_crystal_aether.md", "x": 30, "y": 100, "width": 240, "height": 110, "color": "5"},
        {"id": "c_staff", "type": "file", "file": "02-Items/Weapons/staff_starlight.md", "x": 350, "y": -140, "width": 240, "height": 110, "color": "1"},
        {"id": "c_idol", "type": "file", "file": "02-Items/Consumables-Summons/item_boss_idol.md", "x": 350, "y": 40, "width": 240, "height": 110, "color": "1"},
        {"id": "c_boss", "type": "file", "file": "05-Enemies-and-Bosses/boss_malakor.md", "x": 670, "y": -40, "width": 260, "height": 130, "color": "1"},
        {"id": "c_bm", "type": "file", "file": "02-Items/Weapons/sword_bloodmoon.md", "x": 1010, "y": -40, "width": 260, "height": 130, "color": "1"},
    ]
    canvas_edges = [
        {"id": "e1", "fromNode": "c_wood", "fromSide": "right", "toNode": "c_wb", "toSide": "left", "label": "6 Gỗ -> Bàn Chế Tạo"},
        {"id": "e2", "fromNode": "c_t0", "fromSide": "right", "toNode": "c_wb", "toSide": "left", "label": "Đào Đá & Đồng"},
        {"id": "e3", "fromNode": "c_wb", "fromSide": "bottom", "toNode": "c_fn", "toSide": "top", "label": "Chế Lò Nung"},
        {"id": "e4", "fromNode": "c_fn", "fromSide": "right", "toNode": "c_iron", "toSide": "left", "label": "Thỏi Sắt -> Cúp Sắt"},
        {"id": "e5", "fromNode": "c_fn", "fromSide": "right", "toNode": "c_arm", "toSide": "left", "label": "Giáp Hộ Vệ Đỏ"},
        {"id": "e6", "fromNode": "c_iron", "fromSide": "bottom", "toNode": "c_aeth", "toSide": "top", "label": "Power 70 -> Đào Aether"},
        {"id": "e7", "fromNode": "c_aeth", "fromSide": "right", "toNode": "c_staff", "toSide": "left", "label": "Trượng Tinh Quang"},
        {"id": "e8", "fromNode": "c_arm", "fromSide": "right", "toNode": "c_idol", "toSide": "left", "label": "4 Gel + 2 Hồn Cốt"},
        {"id": "e9", "fromNode": "c_idol", "fromSide": "right", "toNode": "c_boss", "toSide": "left", "label": "Triệu Hồi"},
        {"id": "e10", "fromNode": "c_staff", "fromSide": "right", "toNode": "c_boss", "toSide": "left", "label": "Chiến Đấu"},
        {"id": "e11", "fromNode": "c_boss", "fromSide": "right", "toNode": "c_bm", "toSide": "left", "label": "Lõi Hư Không -> Đại Kiếm"},
    ]
    _write_file(
        VAULT_DIR / "00-Brain" / "02-Progression-Tree.canvas",
        json.dumps({"nodes": canvas_nodes, "edges": canvas_edges}, ensure_ascii=False, indent=2),
    )

    # 9. Seed 08-Changelog-Decisions/decisions-log.md (preserve if already exists with user edits!)
    log_path = VAULT_DIR / "08-Changelog-Decisions" / "decisions-log.md"
    if not log_path.exists():
        log_fm = {
            "id": "decisions-log",
            "entity_type": "hub",
            "name": "Nhật Ký Cập Nhật Gameplay (Knowledge Graph Log)",
            "tags": ["hub"],
        }
        now_s = datetime.now().strftime("%Y-%m-%d %H:%M")
        log_body = (
            "# Nhật Ký Cập Nhật Gameplay (Knowledge Graph Log)\n\n"
            f"- **{now_s}** — Khởi tạo Obsidian Gameplay Knowledge Graph (`vault/`) + MCP Server `terraria3d-kg`, đồng bộ đầy đủ 28 items, 15 công thức, 5 nhân vật/đồng hành, 4 quái/Boss, 5 kỹ năng 2D3D VFX và 5 hệ thống cốt lõi. Liên kết [[00-MOC-Gameplay-Graph]].\n"
        )
        _write_file(log_path, _dump_note(log_fm, log_body))

    kg = GameplayKnowledgeGraph()
    return kg.sync_gamedata(write_gdscript=False)


# ==============================================================================
# 3. NETWORKX GAMEPLAY KNOWLEDGE GRAPH ENGINE
# ==============================================================================
class GameplayKnowledgeGraph:
    def __init__(self, vault_dir: Path = VAULT_DIR, root_dir: Path = ROOT) -> None:
        self.vault_dir = vault_dir
        self.root_dir = root_dir
        self.graph: nx.MultiDiGraph = nx.MultiDiGraph()
        self.notes: dict[str, dict[str, Any]] = {}
        self.broken_links: list[dict[str, str]] = []
        self.reload()

    def reload(self) -> None:
        self.graph = nx.MultiDiGraph()
        self.notes = {}
        self.broken_links = []
        if not self.vault_dir.exists():
            return

        raw_edges: list[tuple[str, str, str]] = []
        stem_to_id: dict[str, str] = {}

        for md_path in sorted(self.vault_dir.rglob("*.md")):
            if any(part.startswith(".") for part in md_path.relative_to(self.vault_dir).parts):
                continue
            txt = md_path.read_text(encoding="utf-8", errors="replace")
            fm, body = _parse_frontmatter(txt)
            node_id = str(fm.get("id") or md_path.stem)
            rel_path = md_path.relative_to(self.vault_dir).as_posix()
            entity_type = str(fm.get("entity_type") or "note")
            name = str(fm.get("name") or node_id)
            tags = fm.get("tags", [])
            if isinstance(tags, str):
                tags = [tags]
            if not isinstance(tags, list):
                tags = []

            self.notes[node_id] = {
                "id": node_id,
                "name": name,
                "entity_type": entity_type,
                "path": rel_path,
                "tags": [str(t) for t in tags],
                "frontmatter": fm,
                "body": body,
                "code_refs": list(fm.get("code_refs", [])) if isinstance(fm.get("code_refs"), list) else [],
            }
            stem_to_id[md_path.stem] = node_id
            stem_to_id[node_id] = node_id
            self.graph.add_node(node_id, name=name, entity_type=entity_type, path=rel_path, tags=tags)

            # Extract markdown [[wikilinks]] (ignoring fenced & inline code blocks)
            body_no_code = re.sub(r"```.*?```", "", body, flags=re.S)
            body_no_code = re.sub(r"`[^`]+`", "", body_no_code)
            for tgt in WIKILINK_RE.findall(body_no_code):
                tgt_clean = tgt.strip()
                if tgt_clean.endswith(".canvas"):
                    continue
                if tgt_clean:
                    raw_edges.append((node_id, tgt_clean, "wikilink"))

            # Extract typed frontmatter relations
            if entity_type == "recipe":
                if fm.get("result"):
                    raw_edges.append((node_id, str(fm["result"]), "crafts"))
                if fm.get("station"):
                    raw_edges.append((node_id, str(fm["station"]), "requires_station"))
                for ing_k in (fm.get("ing") or {}).keys():
                    raw_edges.append((str(ing_k), node_id, "ingredient_for"))
            for rel_key, rel_label in (
                ("uses_vfx", "triggers_vfx"),
                ("dropped_by", "dropped_by"),
                ("drops", "drops_item"),
                ("skin_item", "unlocked_by_item"),
                ("unlocked_by", "unlocked_by_item"),
                ("placed_by_item", "placed_by_item"),
                ("summon_item", "summoned_by"),
                ("campaign_mode", "belongs_to_mode"),
                ("dungeon_portal", "fought_in_dungeon"),
                ("story_boss", "guarded_by_boss"),
                ("unlocks_mode", "unlocks_mode"),
                ("unlocks_dungeon", "unlocks_dungeon"),
                ("rescued_in", "rescued_in_dungeon"),
            ):
                rv = fm.get(rel_key)
                if isinstance(rv, str) and rv:
                    raw_edges.append((node_id, rv, rel_label))
                elif isinstance(rv, list):
                    for item_v in rv:
                        if item_v:
                            raw_edges.append((node_id, str(item_v), rel_label))
            if fm.get("drop_id"):
                raw_edges.append((node_id, str(fm["drop_id"]), "drops_item"))

            # Expand multi-entity Obsidian Catalog notes (`item_catalog` / `recipe_catalog`) into first-class KG nodes!
            if entity_type in ("item_catalog", "recipe_catalog"):
                for m_blk in KG_ENTITIES_RE.finditer(body):
                    try:
                        entries = json.loads(m_blk.group(1))
                    except Exception:
                        continue
                    if not isinstance(entries, list):
                        continue
                    for ent in entries:
                        if not isinstance(ent, dict):
                            continue
                        e_id = str(ent.get("id") or "")
                        if not e_id:
                            continue
                        e_type = str(ent.get("entity_type") or ("item" if entity_type == "item_catalog" else "recipe"))
                        e_name = str(ent.get("name") or e_id)
                        e_tags = ent.get("tags", ["item"] if e_type == "item" else ["recipe"])
                        if not isinstance(e_tags, list):
                            e_tags = [str(e_tags)]
                        e_refs = ent.get("code_refs", ["scripts/core/game_data.gd", "scripts/combat/class_combat_system.gd"])
                        self.notes[e_id] = {
                            "id": e_id,
                            "name": e_name,
                            "entity_type": e_type,
                            "path": rel_path,
                            "tags": [str(t) for t in e_tags],
                            "frontmatter": ent,
                            "body": str(ent.get("desc", "")),
                            "code_refs": list(e_refs) if isinstance(e_refs, list) else [],
                        }
                        stem_to_id[e_id] = e_id
                        self.graph.add_node(e_id, name=e_name, entity_type=e_type, path=rel_path, tags=e_tags)
                        raw_edges.append((e_id, node_id, "belongs_to_catalog"))
                        if e_type == "recipe":
                            if ent.get("result"):
                                raw_edges.append((e_id, str(ent["result"]), "crafts"))
                            if ent.get("station"):
                                raw_edges.append((e_id, str(ent["station"]), "requires_station"))
                            for ing_k in (ent.get("ing") or {}).keys():
                                raw_edges.append((str(ing_k), e_id, "ingredient_for"))
                        else:
                            for rel_k, rel_l in (("dropped_by", "dropped_by"), ("uses_vfx", "triggers_vfx")):
                                rv2 = ent.get(rel_k)
                                if isinstance(rv2, str) and rv2:
                                    raw_edges.append((e_id, rv2, rel_l))
                                elif isinstance(rv2, list):
                                    for iv2 in rv2:
                                        if iv2:
                                            raw_edges.append((e_id, str(iv2), rel_l))

        # Resolve and register edges (deduplicating identical (u, v, rel))
        seen: set[tuple[str, str, str]] = set()
        for src, dst_raw, rel in raw_edges:
            dst = stem_to_id.get(dst_raw, dst_raw)
            if src not in self.notes:
                continue
            if dst not in self.notes:
                self.broken_links.append({"from": src, "to": dst_raw, "relation": rel})
                continue
            if src == dst:
                continue
            key = (src, dst, rel)
            if key not in seen:
                seen.add(key)
                self.graph.add_edge(src, dst, relation=rel)

    def _collect_vault_items_and_recipes(self) -> tuple[list[tuple[str, dict[str, Any]]], list[dict[str, Any]]]:
        items: list[tuple[str, dict[str, Any]]] = []
        recipes: list[dict[str, Any]] = []
        for nid, n in self.notes.items():
            fm = n["frontmatter"]
            et = n["entity_type"]
            if et == "item":
                items.append((nid, fm))
            elif et == "recipe":
                recipes.append(
                    {
                        "order": int(fm.get("order", 999)),
                        "result": str(fm.get("result", "")),
                        "count": int(fm.get("count", 1)),
                        "station": str(fm.get("station", "station_anywhere")),
                        "ing": {str(k): int(v) for k, v in (fm.get("ing") or {}).items()},
                    }
                )
        items.sort(key=lambda pair: (int(pair[1].get("order", 999)), pair[0]))
        recipes.sort(key=lambda r: (int(r["order"]), r["result"]))
        return items, recipes

    def check_drift_vs_gdscript(self) -> dict[str, Any]:
        gd_items, gd_recipes = parse_gdscript_gamedata(self.root_dir / "scripts" / "core" / "game_data.gd")
        v_items_list, v_recipes = self._collect_vault_items_and_recipes()
        v_items = {k: v for k, v in v_items_list}

        only_in_vault = sorted(set(v_items.keys()) - set(gd_items.keys()))
        only_in_gd = sorted(set(gd_items.keys()) - set(v_items.keys()))
        field_diffs: list[dict[str, Any]] = []
        compare_keys = [
            "name", "kind", "weapon_class", "power", "mine_dps", "damage", "range", "proj_speed",
            "knockback", "cooldown", "mana_cost", "max_summons", "bonus_hp", "bonus_mana",
            "defense", "slot", "armor_set", "move_bonus", "dmg_bonus", "crit_bonus",
            "mana_discount", "double_jump", "dash_cdr", "dash_bash", "auto_mana",
            "summon_slots", "mp_regen", "hp_regen", "haste_bonus", "thorns_pct",
            "potion_boost", "lifesteal", "wing_tier", "perm_hp", "perm_fruit_hp",
            "buff_id", "struct_id", "heal", "mana", "icon", "glow", "desc",
        ]
        for iid in sorted(set(v_items.keys()) & set(gd_items.keys())):
            for k in compare_keys:
                vv = v_items[iid].get(k)
                gv = gd_items[iid].get(k)
                if vv != gv:
                    # Tolerate float rounding e.g. 1.0 vs 1
                    if isinstance(vv, (int, float)) and isinstance(gv, (int, float)) and abs(float(vv) - float(gv)) < 1e-4:
                        continue
                    if isinstance(vv, list) and isinstance(gv, list) and len(vv) == len(gv) and all(abs(float(a) - float(b)) < 0.015 for a, b in zip(vv, gv)):
                        continue
                    field_diffs.append({"item": iid, "field": k, "vault": vv, "gdscript": gv})

        norm_v_rec = [(r["result"], r["count"], r["station"], sorted(r["ing"].items())) for r in v_recipes]
        norm_g_rec = [(r["result"], r["count"], r["station"], sorted(r["ing"].items())) for r in gd_recipes]
        recipe_drift = norm_v_rec != norm_g_rec

        missing_icons: list[str] = []
        for iid, fm in v_items_list:
            ico = str(fm.get("icon", ""))
            if ico.startswith("res://"):
                base_ico = ico.split("#idx=")[0]
                if not (self.root_dir / base_ico.replace("res://", "")).exists():
                    missing_icons.append(f"{iid} -> {ico}")
                elif "#idx=" in ico:
                    try:
                        idx_v = int(ico.split("#idx=")[1])
                        if idx_v < 0 or idx_v >= 200:
                            missing_icons.append(f"{iid} -> out_of_range:{ico}")
                    except ValueError:
                        missing_icons.append(f"{iid} -> bad_idx:{ico}")

        in_sync = (not only_in_vault) and (not only_in_gd) and (not field_diffs) and (not recipe_drift) and (not missing_icons)
        return {
            "in_sync": in_sync,
            "vault_items": len(v_items),
            "gd_items": len(gd_items),
            "vault_recipes": len(v_recipes),
            "gd_recipes": len(gd_recipes),
            "only_in_vault": only_in_vault,
            "only_in_gd": only_in_gd,
            "field_diffs": field_diffs,
            "recipe_drift": recipe_drift,
            "missing_icons": missing_icons,
        }

    def get_status(self) -> dict[str, Any]:
        counts: dict[str, int] = {}
        for n in self.notes.values():
            et = n["entity_type"]
            counts[et] = counts.get(et, 0) + 1
        drift = self.check_drift_vs_gdscript()
        return {
            "vault_path": str(self.vault_dir),
            "total_nodes": self.graph.number_of_nodes(),
            "total_edges": self.graph.number_of_edges(),
            "counts_by_type": counts,
            "broken_links_count": len(self.broken_links),
            "broken_links": self.broken_links[:20],
            "gamedata_sync": drift,
        }

    def search_nodes(self, query: str, entity_type: str = "", tag: str = "") -> list[dict[str, Any]]:
        q_norm = _strip_accents_lower(query.strip())
        et_f = entity_type.strip().lower()
        tag_f = tag.strip().lower().lstrip("#")
        hits: list[tuple[int, dict[str, Any]]] = []

        for nid, n in self.notes.items():
            if et_f and n["entity_type"].lower() != et_f:
                continue
            if tag_f and not any(tag_f in t.lower() for t in n["tags"]):
                continue
            score = 0
            if not q_norm:
                score = 1
            else:
                id_n = _strip_accents_lower(nid)
                name_n = _strip_accents_lower(n["name"])
                body_n = _strip_accents_lower(n["body"])
                if q_norm == id_n or q_norm == name_n:
                    score = 100
                elif q_norm in id_n:
                    score = 75
                elif q_norm in name_n:
                    score = 60
                elif q_norm in body_n:
                    score = 25
            if score > 0:
                hits.append(
                    (
                        score,
                        {
                            "id": nid,
                            "name": n["name"],
                            "entity_type": n["entity_type"],
                            "path": n["path"],
                            "tags": n["tags"],
                            "in_degree": self.graph.in_degree(nid),
                            "out_degree": self.graph.out_degree(nid),
                        },
                    )
                )
        hits.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
        return [h[1] for h in hits[:25]]

    def _resolve_node_id(self, query_or_id: str) -> str | None:
        if query_or_id in self.notes:
            return query_or_id
        matches = self.search_nodes(query_or_id)
        return matches[0]["id"] if matches else None

    def get_node_context(self, node_id: str, depth: int = 2) -> dict[str, Any]:
        resolved = self._resolve_node_id(node_id)
        if not resolved:
            return {"error": f"Node '{node_id}' not found in Gameplay Knowledge Graph."}
        n = self.notes[resolved]
        depth = max(1, min(3, int(depth)))

        outgoing: list[dict[str, str]] = []
        for _, dst, edata in self.graph.out_edges(resolved, data=True):
            outgoing.append({"to": dst, "name": self.notes[dst]["name"], "type": self.notes[dst]["entity_type"], "relation": str(edata.get("relation", "link"))})
        incoming: list[dict[str, str]] = []
        for src, _, edata in self.graph.in_edges(resolved, data=True):
            incoming.append({"from": src, "name": self.notes[src]["name"], "type": self.notes[src]["entity_type"], "relation": str(edata.get("relation", "link"))})

        hop2_nodes: list[str] = []
        if depth >= 2:
            undir = self.graph.to_undirected()
            lengths = nx.single_source_shortest_path_length(undir, resolved, cutoff=depth)
            hop2_nodes = sorted(k for k, d in lengths.items() if d == 2 and self.notes[k]["entity_type"] != "hub")

        return {
            "id": resolved,
            "name": n["name"],
            "entity_type": n["entity_type"],
            "path": n["path"],
            "frontmatter": n["frontmatter"],
            "code_refs": n["code_refs"],
            "outgoing_edges": outgoing,
            "incoming_edges": incoming,
            "hop2_related": hop2_nodes[:25],
            "body": n["body"],
        }

    def impact_analysis(self, node_id: str) -> dict[str, Any]:
        resolved = self._resolve_node_id(node_id)
        if not resolved:
            return {"error": f"Node '{node_id}' not found."}

        # Traverse typed gameplay dependency edges (excluding hub/system/station transit bridges)
        dep_graph = nx.DiGraph()
        skip_types = {"hub", "system", "station"}
        for nid, nd in self.notes.items():
            if nd["entity_type"] not in skip_types or nid == resolved:
                dep_graph.add_node(nid)
        for u, v, edata in self.graph.edges(data=True):
            if edata.get("relation") != "wikilink" and u in dep_graph and v in dep_graph:
                dep_graph.add_edge(u, v)
        downstream = sorted(nx.descendants(dep_graph, resolved)) if resolved in dep_graph else []
        upstream = sorted(nx.ancestors(dep_graph, resolved)) if resolved in dep_graph else []

        touched_files: set[str] = set(self.notes[resolved]["code_refs"])
        affected_recipes: list[str] = []
        affected_items: list[str] = []
        affected_combat: list[str] = []

        for nid in set(downstream + upstream):
            nd = self.notes[nid]
            for cr in nd["code_refs"]:
                touched_files.add(cr)
            et = nd["entity_type"]
            if et == "recipe":
                affected_recipes.append(nid)
            elif et == "item":
                affected_items.append(nid)
            elif et in ("mob", "boss", "hero", "vfx"):
                affected_combat.append(nid)

        return {
            "target": resolved,
            "target_name": self.notes[resolved]["name"],
            "entity_type": self.notes[resolved]["entity_type"],
            "upstream_dependencies": upstream,
            "downstream_impacts": downstream,
            "affected_items": sorted(affected_items),
            "affected_recipes": sorted(affected_recipes),
            "affected_combat_and_vfx": sorted(affected_combat),
            "recommended_code_files": sorted(touched_files),
        }

    def trace_progression(self, target_id: str) -> dict[str, Any]:
        resolved = self._resolve_node_id(target_id)
        if not resolved:
            return {"error": f"Node '{target_id}' not found."}

        visited: set[str] = set()

        def _expand(nid: str, depth: int = 0) -> dict[str, Any]:
            if depth > 6 or nid in visited:
                return {"id": nid, "cycle_or_limit": True}
            visited.add(nid)
            n = self.notes[nid]
            res: dict[str, Any] = {"id": nid, "name": n["name"], "type": n["entity_type"], "how_to_obtain": []}

            # Check recipes crafting this item
            for r_id, r_node in self.notes.items():
                if r_node["entity_type"] == "recipe" and r_node["frontmatter"].get("result") == nid:
                    ing_tree = []
                    for ik, iv in (r_node["frontmatter"].get("ing") or {}).items():
                        ing_tree.append({"qty": iv, "item": _expand(str(ik), depth + 1)})
                    res["how_to_obtain"].append(
                        {
                            "method": "craft",
                            "recipe": r_id,
                            "station": r_node["frontmatter"].get("station", "station_anywhere"),
                            "ingredients": ing_tree,
                        }
                    )

            # Check mobs / boss / resource nodes dropping this item
            for s_id, s_node in self.notes.items():
                fm = s_node["frontmatter"]
                drops = fm.get("drops") or ([] if not fm.get("drop_id") else [fm.get("drop_id")])
                if nid in drops:
                    res["how_to_obtain"].append(
                        {
                            "method": "drop_or_harvest",
                            "source": s_id,
                            "source_name": s_node["name"],
                            "source_type": s_node["entity_type"],
                            "req_power": fm.get("req_power", 0),
                        }
                    )
            visited.discard(nid)
            return res

        return _expand(resolved, 0)

    def upsert_entity(
        self,
        folder: str,
        node_id: str,
        frontmatter: dict[str, Any],
        markdown_body: str,
        log_reason: str = "",
    ) -> dict[str, Any]:
        clean_folder = folder.strip().strip("/\\").replace("\\", "/")
        if ".." in clean_folder:
            return {"error": "Invalid folder path."}
        fm = dict(frontmatter)
        fm["id"] = node_id
        target_path = self.vault_dir / clean_folder / f"{node_id}.md"
        existed = target_path.exists()
        _write_file(target_path, _dump_note(fm, markdown_body))

        # Append structured entry to decisions-log.md
        log_path = self.vault_dir / "08-Changelog-Decisions" / "decisions-log.md"
        if log_path.exists():
            now_s = datetime.now().strftime("%Y-%m-%d %H:%M")
            action_s = "Cập nhật" if existed else "Thêm mới"
            reason_s = f" — {log_reason}" if log_reason else ""
            with log_path.open("a", encoding="utf-8") as lf:
                lf.write(f"- **{now_s}** — {action_s} [[{node_id}]] (`{fm.get('entity_type', 'note')}`){reason_s}\n")

        self.reload()
        self.write_runtime_snapshot()
        return {
            "ok": True,
            "action": "updated" if existed else "created",
            "path": target_path.relative_to(self.vault_dir).as_posix(),
            "status": self.get_status(),
        }

    def write_runtime_snapshot(self) -> Path:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        nodes_out: dict[str, Any] = {}
        for nid, n in self.notes.items():
            fm = n["frontmatter"]
            out_links = sorted({dst for _, dst in self.graph.out_edges(nid)})
            in_links = sorted({src for src, _ in self.graph.in_edges(nid)})
            stat_keys = [
                "kind", "weapon_class", "tier", "damage", "range", "cooldown", "mana_cost",
                "max_summons", "power", "mine_dps", "proj_speed", "knockback",
                "bonus_hp", "bonus_mana", "defense", "slot", "armor_set",
                "move_bonus", "dmg_bonus", "crit_bonus", "mana_discount",
                "double_jump", "dash_cdr", "dash_bash", "auto_mana",
                "summon_slots", "mp_regen", "hp_regen", "haste_bonus",
                "thorns_pct", "potion_boost", "lifesteal", "wing_tier",
                "perm_hp", "perm_fruit_hp", "buff_id", "heal", "mana",
                "max_hp", "touch_damage", "move_speed", "station", "result", "count", "ing",
            ]
            stats = {k: fm[k] for k in stat_keys if k in fm and fm[k] is not None}
            nodes_out[nid] = {
                "id": nid,
                "name": n["name"],
                "type": n["entity_type"],
                "path": n["path"],
                "tags": n["tags"],
                "desc": str(fm.get("desc", "")),
                "stats": stats,
                "code_refs": n["code_refs"],
                "out": out_links,
                "in": in_links,
            }
        status = self.get_status()
        snap = {
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "vault_path": str(self.vault_dir),
            "summary": {
                "total_nodes": status["total_nodes"],
                "total_edges": status["total_edges"],
                "counts_by_type": status["counts_by_type"],
                "broken_links_count": status["broken_links_count"],
                "in_sync": status["gamedata_sync"]["in_sync"],
            },
            "nodes": nodes_out,
        }
        tmp = SNAPSHOT_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(snap, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(SNAPSHOT_FILE)
        return SNAPSHOT_FILE

    def sync_gamedata(self, write_gdscript: bool = False) -> dict[str, Any]:
        self.reload()
        items_list, recipes_list = self._collect_vault_items_and_recipes()
        wrote = False
        if write_gdscript and items_list:
            payload = compile_gamedata_payload(items_list, recipes_list)
            compiled_p = self.root_dir / "data" / "gamedata_compiled.json"
            compiled_p.parent.mkdir(parents=True, exist_ok=True)
            compiled_p.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
            gd_code = render_gamedata_gd(items_list, recipes_list)
            (self.root_dir / "scripts" / "core" / "game_data.gd").write_text(gd_code, encoding="utf-8")
            wrote = True
        snap_p = self.write_runtime_snapshot()
        st = self.get_status()
        return {
            "wrote_gdscript": wrote,
            "snapshot_file": str(snap_p),
            "status": st,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Terraria 3D2D Obsidian Gameplay Knowledge Graph Engine")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("seed", help="Seed complete Obsidian Vault from current Godot codebase")
    sub.add_parser("status", help="Show Knowledge Graph stats, broken links and GameData drift")
    p_s = sub.add_parser("search", help="Search Knowledge Graph nodes")
    p_s.add_argument("query")
    p_s.add_argument("--type", dest="entity_type", default="")
    p_s.add_argument("--tag", default="")
    p_i = sub.add_parser("inspect", help="Inspect node frontmatter, body and neighbors")
    p_i.add_argument("node_id")
    p_i.add_argument("--depth", type=int, default=2)
    p_imp = sub.add_parser("impact", help="Analyze upstream/downstream impact of changing a node")
    p_imp.add_argument("node_id")
    p_tr = sub.add_parser("trace", help="Trace crafting/drop progression tree to target item")
    p_tr.add_argument("target_id")
    p_sy = sub.add_parser("sync", help="Validate & optionally compile Obsidian Vault -> game_data.gd")
    p_sy.add_argument("--write-gd", action="store_true")

    args = parser.parse_args()
    if args.cmd == "seed":
        out = seed_vault()
    else:
        kg = GameplayKnowledgeGraph()
        if args.cmd == "status":
            out = kg.get_status()
        elif args.cmd == "search":
            out = kg.search_nodes(args.query, args.entity_type, args.tag)
        elif args.cmd == "inspect":
            out = kg.get_node_context(args.node_id, args.depth)
        elif args.cmd == "impact":
            out = kg.impact_analysis(args.node_id)
        elif args.cmd == "trace":
            out = kg.trace_progression(args.target_id)
        elif args.cmd == "sync":
            out = kg.sync_gamedata(write_gdscript=bool(args.write_gd))
        else:
            out = {"error": "Unknown command"}

    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
