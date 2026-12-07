class_name GameData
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
