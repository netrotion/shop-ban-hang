class_name BossSkillsExp5
extends RefCounted

## Expansion Boss Skills Pack 5 (Batches 12-15): E14 Luxion, S23 Ourochron, E15 Apophis, S24 Arkheon (48 unique skills).

const BOSS_CONFIGS: Dictionary = {
	"boss_e14_grand_inquisitor_luxion": [
		# Phase 1 (Skills 1..4)
		{"label": "THẬP TỰ THƯƠNG PHÁN QUYẾT PHÓNG LOẠT TRÊN TẦNG MÂY", "template": "radial_3d", "kin": "accel_lance", "count": 11, "speed": 23.5, "windup": 0.36, "active_dur": 1.16},
		{"label": "LỤC DỰC KHIÊN CƠ KHÍ QUẠT VÒNG THÁNH QUANG HỒI CHUYỂN", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 23.0, "windup": 0.36, "active_dur": 1.18},
		{"label": "VÒNG HÀO QUANG MALTESE DỰNG TRỤ NẮNG THÁNH ĐƯỜNG XUYÊN TRỜI", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 10, "speed": 21.5, "windup": 0.40, "active_dur": 1.22},
		{"label": "ĐẠI THẨM PHÁN THIÊN SỨ LƯỚT CÁNH BỔ THƯƠNG PHÁN XỬ", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 10, "speed": 25.0, "windup": 0.38, "active_dur": 1.18},
		# Phase 2 (Skills 5..8)
		{"label": "QUANG LỰC HOA HỒNG THÁNH ĐƯỜNG QUÉT RỰC VÒM TRỜI XANH", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 11, "speed": 27.0, "windup": 0.38, "active_dur": 1.30},
		{"label": "ĐẠI KHIÊN QUANG ẢNH HIỆP SĨ HÚT XOÁY ÁNH SÁNG TẦNG KHÔNG", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 15.2, "count": 11, "speed": 23.5, "windup": 0.38, "active_dur": 1.28},
		{"label": "SONG CẦU THẨM PHÁN LAM KIM NỔ MẢNH LĂNG KÍNH ĐỈNH MÂY", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 11, "speed": 24.5, "windup": 0.40, "active_dur": 1.28},
		{"label": "KÍCH THƯƠNG THIÊN ĐƯỜNG CHÉM CHÉO SÓNG THẬP TỰ ZICZAC", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 11, "speed": 26.0, "windup": 0.38, "active_dur": 1.26},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "THÁNH LỆNH CỔ ĐẠI NGƯNG ĐỌNG TỘI LỖI GIỮA KHÔNG GIAN", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 25.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "SONG TRỤ NHẬT QUANG THÁNH ĐƯỜNG QUÉT SẠCH VÒM THIÊN ĐỈNH", "template": "laser_sweep_3d", "kin": "homing", "count": 12, "speed": 27.5, "windup": 0.40, "active_dur": 1.38},
		{"label": "VƯƠNG MIỆN HÀO QUANG NHẬT LUÂN KHÓA TÂM BẮN TỈA TẦNG CAO", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 25.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "ĐẠI THẨM PHÁN ÁNH SÁNG LUXION — ĐẠI PHÁN QUYẾT THÁNH ĐƯỜNG THIÊU RỤI THIÊN KHÔNG", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 16, "speed": 27.5, "windup": 0.48, "active_dur": 1.72},
	],
}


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
	return lbls[idx] if idx >= 0 and idx < lbls.size() else "TUYỆT KỸ TẠO HÓA"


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
