class_name BossSkillsExp1
extends RefCounted

## Expansion Boss Skills Pack 1 (Batches 01-02): S13 Automat, S14 Ignis-Rail, S15 Voltaris, E8 Kestrel (48 unique skills).

const BOSS_CONFIGS: Dictionary = {
	"boss_s13_clockwork_colossus_automat": [
		# Phase 1 (Skills 1..4)
		{"label": "ĐĨA CƯA DÂY CÓT HỒI ĐẢO", "template": "radial_3d", "kin": "boomerang", "count": 8, "speed": 16.5, "windup": 0.36, "active_dur": 1.10},
		{"label": "CÚ ĐẤM THỦY LỰC ÉP KHÍ", "template": "aerial_blitz_dive", "kin": "accel_lance", "count": 6, "speed": 19.0, "windup": 0.38, "active_dur": 1.05},
		{"label": "TRỤ HƠI NƯỚC CAO ÁP", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 6, "speed": 14.5, "windup": 0.42, "active_dur": 1.15},
		{"label": "QUẢ LẮC BÁNH RĂNG ĐỒNG THAU", "template": "radial_3d", "kin": "pendulum_arc", "count": 8, "speed": 16.0, "windup": 0.36, "active_dur": 1.15},
		# Phase 2 (Skills 5..8)
		{"label": "ĐƠN NHÃN QUANG HỌC QUÉT TRỜI", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 6, "speed": 20.5, "windup": 0.40, "active_dur": 1.25},
		{"label": "XOÁY HÚT BUỒNG ĐỐT HƠI NÉN", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 10.5, "count": 10, "speed": 16.5, "windup": 0.40, "active_dur": 1.25},
		{"label": "CẦU ÁP SUẤT KHÔNG TRUNG", "template": "aerial_sphere_barrage", "kin": "homing", "spheres": 4, "count": 8, "speed": 17.5, "windup": 0.42, "active_dur": 1.20},
		{"label": "CHUỖI RĂNG CƯA GIẬT TIA CHỚP", "template": "radial_3d", "kin": "zigzag_bolt", "count": 10, "speed": 18.5, "windup": 0.35, "active_dur": 1.20},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "LÒ XO THẾ NĂNG PHÂN MẢNH", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 5, "count": 10, "speed": 18.0, "windup": 0.44, "active_dur": 1.35},
		{"label": "PHÁO HẠT NHÂN THẤU KÍNH LAM", "template": "laser_sweep_3d", "kin": "homing", "count": 8, "speed": 22.0, "windup": 0.42, "active_dur": 1.35},
		{"label": "MA TRẬN CỘT PÍT-TÔNG NGHIỀN TRỜI", "template": "tall_pillar_grid", "kin": "boomerang", "pillars": 7, "count": 10, "speed": 19.5, "windup": 0.45, "active_dur": 1.40},
		{"label": "QUÁ TẢI ĐẠI CƠ GIỚI AUTOMAT", "template": "ultimate_cataclysm", "kin": "spiral_expand", "count": 14, "speed": 20.5, "windup": 0.50, "active_dur": 1.60},
	],
	"boss_s14_steam_locomotive_leviathan": [
		# Phase 1 (Skills 1..4)
		{"label": "ĐẠN XỈ HỎA XA ĐỊNH HƯỚNG", "template": "radial_3d", "kin": "homing", "count": 8, "speed": 17.5, "windup": 0.36, "active_dur": 1.12},
		{"label": "MŨI CÀY THIẾT GIÁP LAO XUYÊN", "template": "aerial_blitz_dive", "kin": "accel_lance", "count": 8, "speed": 21.0, "windup": 0.36, "active_dur": 1.15},
		{"label": "PHÁO PHÒNG KHÔNG BẮN CHẶN TRỜI", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 8, "speed": 18.0, "windup": 0.40, "active_dur": 1.20},
		{"label": "MÌN THAN ĐỎ RẢI ĐƯỜNG RAY", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 8, "speed": 15.5, "windup": 0.40, "active_dur": 1.20},
		# Phase 2 (Skills 5..8)
		{"label": "QUANG PHÁO ĐÈN PHA RỒNG LỬA", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 8, "speed": 22.0, "windup": 0.38, "active_dur": 1.30},
		{"label": "LỐC HÚT ỐNG KHÓI LÒ LUYỆN", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 11.8, "count": 10, "speed": 18.0, "windup": 0.40, "active_dur": 1.28},
		{"label": "HỎA TIỄN RĂNG CƯA NGOẰN NGOÈO", "template": "radial_3d", "kin": "zigzag_bolt", "count": 10, "speed": 20.0, "windup": 0.36, "active_dur": 1.22},
		{"label": "BÁNH ĐÀ ĐẦU MÁY QUĂNG VÒNG", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 19.0, "windup": 0.38, "active_dur": 1.25},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "ĐOÀN TÀU TỬ THẦN VÒNG CUNG", "template": "aerial_blitz_dive", "kin": "pendulum_arc", "count": 10, "speed": 22.5, "windup": 0.40, "active_dur": 1.35},
		{"label": "LIÊN PHÁO CAO XẠ CHÙM NỔ", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 5, "count": 12, "speed": 20.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "TRẬN ĐỊA CỘT KHÓI DUNG XỈ", "template": "tall_pillar_grid", "kin": "homing", "pillars": 7, "count": 12, "speed": 20.0, "windup": 0.44, "active_dur": 1.42},
		{"label": "HỎA XA ĐỊA NGỤC IGNIS-RAIL TẬN THẾ", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 14, "speed": 22.5, "windup": 0.48, "active_dur": 1.65},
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
	return lbls[idx] if idx >= 0 and idx < lbls.size() else "TUYỆT KỸ CƠ GIỚI"


static func start_skill(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var bid: String = String(b.boss_id)
	if not BOSS_CONFIGS.has(bid):
		return
	var arr: Array = BOSS_CONFIGS[bid]
	var cfg: Dictionary = arr[clampi(sk, 1, arr.size()) - 1]
	BossSkillsExpEngine.start_choreo(b, sk, cfg, focus_pos, vfx, audio)


static func step_skill(b: Variant, sk: int, delta: float, world_map: World3DMap, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager, actions: Array[Dictionary]) -> void:
	var bid: String = String(b.boss_id)
	if not BOSS_CONFIGS.has(bid):
		return
	var arr: Array = BOSS_CONFIGS[bid]
	var cfg: Dictionary = arr[clampi(sk, 1, arr.size()) - 1]
	BossSkillsExpEngine.step_choreo(b, sk, cfg, delta, world_map, focus_pos, vfx, audio, actions)
