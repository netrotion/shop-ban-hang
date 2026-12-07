class_name HeldItemAtlasRegistry
extends RefCounted

## Auto-generated Batch 4-Angle Held-Item Pixel-PBR Atlas Registry (20 cols x 40 rows of 48x48 per 200-item batch).
## Populated & updated deterministically by `tools/build_batch_pipeline.py`.

const BATCH_COLS: int = 20
const BATCH_BASE_ROWS: int = 10
const BATCH_ROWS: int = 40  # 4 3D Angle Bands x 10 Base Rows = 200 slots per batch sheet (960x1920)

static var _loaded: bool = false
static var BATCH_ITEMS: Dictionary = _load_registry()


static func _load_registry() -> Dictionary:
	if _loaded:
		return BATCH_ITEMS
	_loaded = true
	var out: Dictionary = {}
	var p: String = ProjectSettings.globalize_path("res://data/held_atlas_registry.json")
	if not FileAccess.file_exists(p):
		return out
	var f: FileAccess = FileAccess.open(p, FileAccess.READ)
	if f == null:
		return out
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	f.close()
	if parsed is Dictionary:
		out = parsed as Dictionary
	return out


static func get_batch_entry(item_id: String) -> Dictionary:
	if BATCH_ITEMS.has(item_id):
		var d: Variant = BATCH_ITEMS[item_id]
		if d is Dictionary:
			return d as Dictionary
	return {}


static func has_batch_atlas(atlas_id: String) -> bool:
	var prefix: String = "res://assets/items/batches/held_" + atlas_id
	return (
		FileAccess.file_exists(ProjectSettings.globalize_path(prefix + "_albedo.png"))
		and FileAccess.file_exists(ProjectSettings.globalize_path(prefix + "_normal.png"))
		and FileAccess.file_exists(ProjectSettings.globalize_path(prefix + "_emissive.png"))
	)
