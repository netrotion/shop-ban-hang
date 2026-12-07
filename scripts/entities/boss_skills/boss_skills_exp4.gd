class_name BossSkillsExp4
extends RefCounted

## Expansion Boss Skills Pack 4 (Batches 08-11): E12 Nosferatu, S21 Zephyrus, E13 Orpheus, S22 Malphas (48 unique skills).

const BOSS_CONFIGS: Dictionary = {}


static func get_all_labels(boss_id: String) -> Array[String]:
	if not BOSS_CONFIGS.has(boss_id):
		return []
	var out: Array[String] = []
	for s in BOSS_CONFIGS[boss_id]:
		out.append(String((s as Dictionary).get("label", "")))
	return out


static func get_skill_label(boss_id: String, sk: int) -> String:
	var lbls: Array[String] = get_all_labels(boss_id)
	var idx: int = clampi(sk, 1, 12) - 1
	return lbls[idx] if idx >= 0 and idx < lbls.size() else "TUYỆT KỸ TINH VỰC"


static func start_skill(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var bid: String = String(b.boss_id)
	if not BOSS_CONFIGS.has(bid):
		return
	var arr: Array = BOSS_CONFIGS[bid]
	BossSkillsExpEngine.start_choreo(b, sk, arr[clampi(sk, 1, arr.size()) - 1], focus_pos, vfx, audio)


static func step_skill(b: Variant, sk: int, delta: float, world_map: World3DMap, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager, actions: Array[Dictionary]) -> void:
	var bid: String = String(b.boss_id)
	if not BOSS_CONFIGS.has(bid):
		return
	var arr: Array = BOSS_CONFIGS[bid]
	BossSkillsExpEngine.step_choreo(b, sk, arr[clampi(sk, 1, arr.size()) - 1], delta, world_map, focus_pos, vfx, audio, actions)
