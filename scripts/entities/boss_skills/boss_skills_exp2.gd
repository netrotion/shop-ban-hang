class_name BossSkillsExp2
extends RefCounted

## Expansion Boss Skills Pack 2 (Batches 03-04): S16 Borealis, E9 Skadi, S17 Pyroth, E10 Solenne (48 unique skills).

const BOSS_CONFIGS: Dictionary = {
	"boss_s16_frost_wyvern_borealis": [
		# Phase 1 (Skills 1..4)
		{"label": "NANH BĂNG CỰC QUANG LIÊN XẠ", "template": "radial_3d", "kin": "accel_lance", "count": 8, "speed": 19.0, "windup": 0.36, "active_dur": 1.12},
		{"label": "CỰ LONG BĂNG LƯỢN BỔ NHÀO", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 8, "speed": 20.5, "windup": 0.38, "active_dur": 1.15},
		{"label": "BĂNG TRỤ BẮC CỰC TRỒI TRỜI", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 8, "speed": 16.5, "windup": 0.40, "active_dur": 1.18},
		{"label": "ĐÔI CÁNH BĂNG SƯƠNG QUẠT BÃO", "template": "radial_3d", "kin": "boomerang", "count": 9, "speed": 18.0, "windup": 0.36, "active_dur": 1.16},
		# Phase 2 (Skills 5..8)
		{"label": "HƠI THỞ HÀN BĂNG QUÉT KHÔNG TRUNG", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 8, "speed": 22.5, "windup": 0.38, "active_dur": 1.28},
		{"label": "LỐC XOÁY BĂNG HÀ HÚT ĐỈNH TRỜI", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 12.2, "count": 10, "speed": 18.5, "windup": 0.38, "active_dur": 1.26},
		{"label": "TINH CẦU ĐÔNG CỨNG PHÂN MẢNH", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 10, "speed": 19.5, "windup": 0.40, "active_dur": 1.25},
		{"label": "CHÙY ĐUÔI BĂNG GIÁ QUẤT XUYÊN MÂY", "template": "aerial_blitz_dive", "kin": "pendulum_arc", "count": 10, "speed": 21.5, "windup": 0.38, "active_dur": 1.22},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "KỶ BĂNG HÀ NGƯNG ĐỌNG KHÔNG KHÍ", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 21.0, "windup": 0.42, "active_dur": 1.38},
		{"label": "SONG TIA CỰC QUANG BOREALIS QUÉT TRỜI", "template": "laser_sweep_3d", "kin": "homing", "count": 10, "speed": 23.0, "windup": 0.40, "active_dur": 1.36},
		{"label": "MƯA MẢNH BĂNG THIÊN HÀ ĐỊNH TÂM", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 21.0, "windup": 0.42, "active_dur": 1.38},
		{"label": "TUYỆT ĐỐI KHÔNG ĐỘ BOREALIS TẬN THẾ", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 14, "speed": 23.0, "windup": 0.48, "active_dur": 1.64},
	],
	"boss_e9_glacial_valkyrie_skadi": [
		# Phase 1 (Skills 1..4)
		{"label": "MŨI THƯƠNG NỮ THẦN BĂNG GIÁ", "template": "aerial_blitz_dive", "kin": "accel_lance", "count": 8, "speed": 22.0, "windup": 0.38, "active_dur": 1.14},
		{"label": "VŨ ĐIỆU KHIÊN LỤC GIÁC BĂNG CỔ NGỮ", "template": "radial_3d", "kin": "boomerang", "count": 9, "speed": 19.5, "windup": 0.36, "active_dur": 1.15},
		{"label": "LÔNG VŨ SƯƠNG GIÁ TÁN XẠ KHÔNG TRUNG", "template": "radial_3d", "kin": "sine_slither", "count": 10, "speed": 19.0, "windup": 0.36, "active_dur": 1.16},
		{"label": "ẤN CHÚ BẮC ÂU TRỤ BĂNG PHÒNG KHÔNG", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 8, "speed": 17.5, "windup": 0.38, "active_dur": 1.20},
		# Phase 2 (Skills 5..8)
		{"label": "THƯƠNG QUANG CỰC QUANG XUYÊN TẦNG MÂY", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 8, "speed": 23.5, "windup": 0.38, "active_dur": 1.26},
		{"label": "PHÁO ĐÀI LỤC GIÁC KHÓA BẮN TRÊN KHÔNG", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 4, "count": 10, "speed": 21.5, "windup": 0.38, "active_dur": 1.25},
		{"label": "XOÁY BÃO TUYẾT CHIẾN THẦN CUỐN TRỜI", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 12.0, "count": 10, "speed": 19.5, "windup": 0.38, "active_dur": 1.26},
		{"label": "CHIẾN THẦN BỔ THƯƠNG CỰC TỐC", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 10, "speed": 23.0, "windup": 0.38, "active_dur": 1.24},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "KHÚC CA VALHALLA ĐÓNG BĂNG THỜI KHÔNG", "template": "radial_3d", "kin": "time_freeze_resume", "count": 12, "speed": 22.5, "windup": 0.40, "active_dur": 1.36},
		{"label": "CHÙM THƯƠNG BĂNG TÍM PHÂN TÁCH LIÊN HOÀN", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 5, "count": 12, "speed": 22.0, "windup": 0.42, "active_dur": 1.38},
		{"label": "TRẬN ĐỒ THÁNH KHIÊN SKADI BAO VÂY TRỜI", "template": "tall_pillar_grid", "kin": "homing", "pillars": 7, "count": 12, "speed": 21.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "HOÀNG HÔN CHƯ THẦN SKADI — ĐẠI PHÁN QUYẾT BĂNG HÀ", "template": "ultimate_cataclysm", "kin": "pendulum_arc", "count": 14, "speed": 24.0, "windup": 0.48, "active_dur": 1.65},
	],
	"boss_s17_magma_hydra_pyroth": [
		# Phase 1 (Skills 1..4)
		{"label": "TAM ĐẦU CỰ XÀ PHUN NANH DUNG NHAM", "template": "radial_3d", "kin": "accel_lance", "count": 9, "speed": 19.5, "windup": 0.36, "active_dur": 1.14},
		{"label": "XÀ VƯƠNG HỎA NGỤC BỔ NHÀO XUYÊN KHÍ", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 8, "speed": 21.0, "windup": 0.38, "active_dur": 1.16},
		{"label": "CỘT NHAM THẠCH BAZAN TRỒI ĐỈNH TRỜI", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 8, "speed": 17.0, "windup": 0.40, "active_dur": 1.20},
		{"label": "CUỘN THÂN ĐỒNG ĐỎ QUẤT VÒNG LỬA", "template": "radial_3d", "kin": "boomerang", "count": 9, "speed": 18.5, "windup": 0.36, "active_dur": 1.18},
		# Phase 2 (Skills 5..8)
		{"label": "TAM LIÊN DUNG NHAM QUÉT CHÁY BẦU TRỜI", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 9, "speed": 23.0, "windup": 0.38, "active_dur": 1.28},
		{"label": "MIỆNG HỎA SƠN HÚT XOÁY KHÍ QUYỂN", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 12.6, "count": 10, "speed": 19.0, "windup": 0.38, "active_dur": 1.26},
		{"label": "QUẢ CẦU NÓNG CHẢY NỔ MẢNH KHÔNG TRUNG", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 10, "speed": 20.0, "windup": 0.40, "active_dur": 1.26},
		{"label": "HÀM RỒNG HẮC DIỆN LAO TẤP LIÊN HOÀN", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 10, "speed": 22.0, "windup": 0.38, "active_dur": 1.24},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "MẠCH DUNG NHAM NGƯNG KẾT KHÔNG TRUNG", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 21.5, "windup": 0.42, "active_dur": 1.38},
		{"label": "TAM HỎA LONG QUANG XUYÊN TẦNG MÂY ĐỎ", "template": "laser_sweep_3d", "kin": "homing", "count": 10, "speed": 23.5, "windup": 0.40, "active_dur": 1.36},
		{"label": "THIÊN THẠCH VẢY ĐỎ KHÓA BẮN TRÊN CAO", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 21.5, "windup": 0.42, "active_dur": 1.38},
		{"label": "TAM ĐẦU HỎA XÀ PYROTH — ĐẠI HỦY DIỆT HỎA NGỤC", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 14, "speed": 23.5, "windup": 0.48, "active_dur": 1.65},
	],
	"boss_e10_cinder_phoenix_solenne": [
		# Phase 1 (Skills 1..4)
		{"label": "VŨ TIỄN PHƯỢNG HOÀNG BÙNG CHÁY KHÔNG TRUNG", "template": "radial_3d", "kin": "accel_lance", "count": 9, "speed": 20.5, "windup": 0.36, "active_dur": 1.14},
		{"label": "CHIM LỬA BẤT TỬ LAO XUYÊN TẦNG MÂY", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 9, "speed": 22.5, "windup": 0.38, "active_dur": 1.16},
		{"label": "ĐUÔI LỤA TRO TÀN QUẤT VÒNG HỒI CHUYỂN", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 20.0, "windup": 0.36, "active_dur": 1.16},
		{"label": "TRỤ HỎA DIỆM TÁI SINH PHONG TỎA BẦU TRỜI", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 8, "speed": 18.0, "windup": 0.38, "active_dur": 1.20},
		# Phase 2 (Skills 5..8)
		{"label": "SÓNG CÁNH HOÀNG KIM QUÉT RỰC THIÊN KHÔNG", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 9, "speed": 24.0, "windup": 0.38, "active_dur": 1.26},
		{"label": "NHÃN LỬA ĐUÔI PHƯỢNG KHÓA ĐỈNH KHÔNG TRUNG", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 4, "count": 10, "speed": 22.0, "windup": 0.38, "active_dur": 1.25},
		{"label": "XOÁY BÃO TRO TÀN CUỐN VỀ LÕI NẮNG", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 12.4, "count": 10, "speed": 20.0, "windup": 0.38, "active_dur": 1.26},
		{"label": "LIÊN KÍCH MỎ VÀNG PHƯỢNG LỬA CỰC TỐC", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 10, "speed": 23.5, "windup": 0.38, "active_dur": 1.24},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "CHÉN THÁNH THÁI DƯƠNG NGƯNG ĐỌNG HỎA QUANG", "template": "radial_3d", "kin": "time_freeze_resume", "count": 12, "speed": 23.0, "windup": 0.40, "active_dur": 1.36},
		{"label": "CHÙM LÔNG HỒNG DIỆM NỞ HOA PHÂN MẢNH", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 5, "count": 12, "speed": 22.5, "windup": 0.42, "active_dur": 1.38},
		{"label": "VÒNG HÀO QUANG VƯƠNG MIỆN THIÊU RỤI VÒM TRỜI", "template": "tall_pillar_grid", "kin": "homing", "pillars": 7, "count": 12, "speed": 22.0, "windup": 0.42, "active_dur": 1.40},
		{"label": "NIẾT BÀN TRO TÀN SOLENNE — SIÊU TÂN TINH BẤT TỬ", "template": "ultimate_cataclysm", "kin": "pendulum_arc", "count": 14, "speed": 24.5, "windup": 0.48, "active_dur": 1.65},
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
	return lbls[idx] if idx >= 0 and idx < lbls.size() else "TUYỆT KỸ BĂNG HỎA"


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
