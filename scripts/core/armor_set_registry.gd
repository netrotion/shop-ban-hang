class_name ArmorSetRegistry
extends RefCounted

## Data-Driven 3-Piece Armor Set Bonus Registry for all Expansion Armor Sets across all 11 Classes (incl. Engineer).
## Loaded from `res://data/armor_sets_registry.json` (auto-updated by `tools/build_batch_pipeline.py`).

static var _loaded: bool = false
static var SETS: Dictionary = _load_sets()


static func _load_sets() -> Dictionary:
	if _loaded:
		return SETS
	_loaded = true
	var out: Dictionary = {
		"engineer_brass": {
			"title": "TRỌN BỘ KỸ SƯ ĐỒNG THAU KHỞI NGUYÊN",
			"desc": "+18% DMG · +2 Ô Tháp Pháo · +12% Tốc Đánh & +4 DEF!",
			"class_id": "engineer",
			"dmg_bonus": 0.18,
			"turret_slots": 2,
			"haste_bonus": 0.12,
			"defense": 4,
		},
	}
	var p: String = ProjectSettings.globalize_path("res://data/armor_sets_registry.json")
	if not FileAccess.file_exists(p):
		return out
	var f: FileAccess = FileAccess.open(p, FileAccess.READ)
	if f == null:
		return out
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	f.close()
	if parsed is Dictionary:
		for k in (parsed as Dictionary).keys():
			out[String(k)] = (parsed as Dictionary)[k]
	return out


static func get_set_bonus(set_id: String) -> Dictionary:
	if SETS.has(set_id):
		var d: Variant = SETS[set_id]
		if d is Dictionary:
			return d as Dictionary
	return {}


static func get_set_class(set_id: String) -> String:
	if SETS.has(set_id):
		var d: Variant = SETS[set_id]
		if d is Dictionary:
			return String((d as Dictionary).get("class_id", ""))
	return ""
