class_name SaveManager
extends RefCounted

## 3-Slot JSON Game Progress Save & Load Manager (user://saves/slot_1..3.json).
## Persists Player stats, 7-slot armor/accessories, 9-slot hotbar, 30-slot bag, Hero skin,
## Bosses slain, NPC buffs, Sky & Camera state, Co-op party size, 2D3D Stations,
## Picture Banner Frames, 3D Polygonal Blocks, and Ground Drops!

const SAVE_DIR: String = "user://saves"
const MAX_SLOTS: int = 3

var active_slot: int = 1


func get_slot_path(slot_idx: int) -> String:
	var s: int = clampi(slot_idx, 1, MAX_SLOTS)
	return SAVE_DIR + "/slot_" + str(s) + ".json"


func save_slot(slot_idx: int, payload: Dictionary) -> Dictionary:
	var s: int = clampi(slot_idx, 1, MAX_SLOTS)
	var abs_dir: String = ProjectSettings.globalize_path(SAVE_DIR)
	DirAccess.make_dir_recursive_absolute(abs_dir)

	var path: String = get_slot_path(s)
	var f: FileAccess = FileAccess.open(path, FileAccess.WRITE)
	if f == null:
		return {"ok": false, "msg": "Không thể ghi tệp lưu tại Ô Lưu #" + str(s) + "!"}
	f.store_string(JSON.stringify(payload, "  "))
	f.close()
	active_slot = s
	return {"ok": true, "slot": s, "msg": "Đã lưu tiến trình vào Ô Lưu #" + str(s) + "!"}


func load_slot(slot_idx: int) -> Dictionary:
	var s: int = clampi(slot_idx, 1, MAX_SLOTS)
	var path: String = get_slot_path(s)
	if not FileAccess.file_exists(path):
		return {}
	var f: FileAccess = FileAccess.open(path, FileAccess.READ)
	if f == null:
		return {}
	var txt: String = f.get_as_text()
	f.close()
	var parsed: Variant = JSON.parse_string(txt)
	if parsed is Dictionary:
		active_slot = s
		return parsed as Dictionary
	return {}


func delete_slot(slot_idx: int) -> bool:
	var s: int = clampi(slot_idx, 1, MAX_SLOTS)
	var path: String = get_slot_path(s)
	if not FileAccess.file_exists(path):
		return false
	var abs_path: String = ProjectSettings.globalize_path(path)
	return DirAccess.remove_absolute(abs_path) == OK


func list_slot_summaries() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	for s in range(1, MAX_SLOTS + 1):
		var d: Dictionary = _peek_slot(s)
		if d.is_empty():
			out.append({
				"slot": s,
				"exists": false,
				"save_name": "Ô Lưu #" + str(s) + " (Trống)",
				"saved_at": "",
				"unix_time": 0,
				"playtime_sec": 0.0,
				"hero_skin": "hero_unicorn",
				"hero_skin_label": "Chưa có dữ liệu",
				"hp": 100,
				"max_hp": 100,
				"mana": 100,
				"max_mana": 100,
				"defense": 0,
				"bosses_slain": 0,
				"sky_label": "",
				"placed_count": 0,
				"party_size": 1,
			})
		else:
			var meta: Dictionary = d.get("meta", {}) if (d.get("meta") is Dictionary) else {}
			var p_d: Dictionary = d.get("player", {}) if (d.get("player") is Dictionary) else {}
			var st_arr: Array = d.get("stations", []) if (d.get("stations") is Array) else []
			var pb_arr: Array = d.get("poly_blocks", []) if (d.get("poly_blocks") is Array) else []
			out.append({
				"slot": s,
				"exists": true,
				"save_name": String(meta.get("save_name", "Hành Trình Aether #" + str(s))),
				"saved_at": String(meta.get("saved_at", "")),
				"unix_time": int(meta.get("unix_time", 0)),
				"playtime_sec": float(meta.get("playtime_sec", d.get("playtime_sec", 0.0))),
				"hero_skin": String(meta.get("hero_skin", p_d.get("hero_skin", "hero_unicorn"))),
				"hero_skin_label": String(meta.get("hero_skin_label", "Thợ Săn Aether")),
				"hp": int(p_d.get("hp", 100)),
				"max_hp": int(p_d.get("max_hp", 100)),
				"mana": int(round(float(p_d.get("mana", 100.0)))),
				"max_mana": int(p_d.get("max_mana", 100)),
				"defense": int(p_d.get("defense", 0)),
				"bosses_slain": int(d.get("bosses_slain", 0)),
				"sky_label": String(meta.get("sky_label", "Hoàng Hôn Lửa Đuốc")),
				"placed_count": st_arr.size() + pb_arr.size(),
				"party_size": int(d.get("coop_party_size", 1)),
			})
	return out


func _peek_slot(slot_idx: int) -> Dictionary:
	var path: String = get_slot_path(slot_idx)
	if not FileAccess.file_exists(path):
		return {}
	var f: FileAccess = FileAccess.open(path, FileAccess.READ)
	if f == null:
		return {}
	var txt: String = f.get_as_text()
	f.close()
	var parsed: Variant = JSON.parse_string(txt)
	if parsed is Dictionary:
		return parsed as Dictionary
	return {}


func get_most_recent_slot() -> int:
	var summaries: Array[Dictionary] = list_slot_summaries()
	var best_slot: int = 0
	var best_ts: int = -1
	for sm in summaries:
		if bool(sm["exists"]):
			var ts: int = int(sm["unix_time"])
			if ts > best_ts:
				best_ts = ts
				best_slot = int(sm["slot"])
	return best_slot


static func format_playtime(sec: float) -> String:
	var total: int = maxi(0, int(floor(sec)))
	var h: int = total / 3600
	var m: int = (total % 3600) / 60
	var s: int = total % 60
	if h > 0:
		return "%02d:%02d:%02d" % [h, m, s]
	return "%02d:%02d" % [m, s]


static func build_qa_preview_summaries() -> Array[Dictionary]:
	return [
		{
			"slot": 1,
			"exists": true,
			"save_name": "Hành Trình Aether #1 · Săn Boss Malakor",
			"saved_at": "2026-12-07 17:15:24",
			"unix_time": 1796638524,
			"playtime_sec": 2845.0,
			"hero_skin": "hero_vanguard",
			"hero_skin_label": "Hộ Vệ Long Huyết",
			"hp": 180,
			"max_hp": 180,
			"mana": 270,
			"max_mana": 270,
			"defense": 18,
			"bosses_slain": 6,
			"sky_label": "Đêm Tinh Vân Aether",
			"placed_count": 28,
			"party_size": 4,
		},
		{
			"slot": 2,
			"exists": true,
			"save_name": "Hành Trình Aether #2 · Xây Thành Thánh Địa",
			"saved_at": "2026-12-07 15:40:10",
			"unix_time": 1796632810,
			"playtime_sec": 920.0,
			"hero_skin": "hero_hachiware",
			"hero_skin_label": "Hachiware Mèo Mái Xanh",
			"hp": 140,
			"max_hp": 140,
			"mana": 160,
			"max_mana": 160,
			"defense": 8,
			"bosses_slain": 2,
			"sky_label": "Nắng Sớm Trong Trẻo",
			"placed_count": 19,
			"party_size": 1,
		},
		{
			"slot": 3,
			"exists": false,
			"save_name": "Ô Lưu #3 (Trống)",
			"saved_at": "",
			"unix_time": 0,
			"playtime_sec": 0.0,
			"hero_skin": "hero_unicorn",
			"hero_skin_label": "Chưa có dữ liệu",
			"hp": 100,
			"max_hp": 100,
			"mana": 100,
			"max_mana": 100,
			"defense": 0,
			"bosses_slain": 0,
			"sky_label": "",
			"placed_count": 0,
			"party_size": 1,
		},
	]
