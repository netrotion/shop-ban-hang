class_name BossSkillsExp3
extends RefCounted

## Expansion Boss Skills Pack 3 (Batches 05-07): S18 Morbus, E11 Yggdrakon, S19 Charybdis, S20 Amun-Ra (48 unique skills).

const BOSS_CONFIGS: Dictionary = {
	"boss_s18_plague_alchemist_morbus": [
		# Phase 1 (Skills 1..4)
		{"label": "BÌNH ĐỘC DỊCH HẠCH NÉM LIÊN HOÀN", "template": "radial_3d", "kin": "accel_lance", "count": 9, "speed": 19.5, "windup": 0.36, "active_dur": 1.14},
		{"label": "LƯ HƯƠNG ĐỒNG THAU VUNG QUÉT CHƯỚNG KHÍ", "template": "radial_3d", "kin": "boomerang", "count": 9, "speed": 19.0, "windup": 0.36, "active_dur": 1.16},
		{"label": "CỘT ĐỘC TỐ GIẢ KIM TRỒI PHUN XUYÊN MÂY", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 8, "speed": 17.5, "windup": 0.40, "active_dur": 1.20},
		{"label": "BÓNG ÁO DỊCH HẠCH LƯỚT ĐỘT KÍCH KHÔNG TRUNG", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 9, "speed": 21.0, "windup": 0.38, "active_dur": 1.16},
		# Phase 2 (Skills 5..8)
		{"label": "LUỒNG CHƯỚNG KHÍ HUỲNH QUANG QUÉT ĐỈNH TRỜI", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 9, "speed": 23.0, "windup": 0.38, "active_dur": 1.28},
		{"label": "BÌNH NÉN NỌC ĐỘC HÚT XOÁY HƠI THỞ", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 12.6, "count": 10, "speed": 19.5, "windup": 0.38, "active_dur": 1.26},
		{"label": "QUẢ CẦU THỦY TINH NỌC XANH NỔ MẢNH KHÔNG TRUNG", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 10, "speed": 20.5, "windup": 0.40, "active_dur": 1.26},
		{"label": "MỎ CHIM BÁC SĨ DỊCH HẠCH LAO XUYÊN SƯƠNG ĐỘC", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 10, "speed": 22.5, "windup": 0.38, "active_dur": 1.24},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "ĐỊNH CHẾ HÓA ĐỘC NGƯNG ĐỌNG KHÔNG KHÍ", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 21.5, "windup": 0.42, "active_dur": 1.38},
		{"label": "SONG LƯU DỊCH TỬ SẮC QUÉT SẠCH BẦU TRỜI", "template": "laser_sweep_3d", "kin": "homing", "count": 10, "speed": 23.5, "windup": 0.40, "active_dur": 1.36},
		{"label": "CHÙM DƯỢC CHẤT ĂN MÒN KHÓA BẮN TRÊN CAO", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 22.0, "windup": 0.42, "active_dur": 1.38},
		{"label": "ĐẠI DỊCH GIẢ KIM MORBUS — THIÊN TAI NỌC XANH TẬN DIỆT", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 14, "speed": 23.5, "windup": 0.48, "active_dur": 1.65},
	],
	"boss_e11_ancient_treant_yggdrakon": [
		# Phase 1 (Skills 1..4)
		{"label": "HẠT GIÁO HỔ PHÁCH THẾ GIỚI THỤ PHÓNG LOẠT", "template": "radial_3d", "kin": "accel_lance", "count": 9, "speed": 20.0, "windup": 0.36, "active_dur": 1.14},
		{"label": "SONG TRẢO RỄ CỔ THỤ ĐẬP NỨT ĐẠI ĐỊA", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 8, "speed": 18.0, "windup": 0.40, "active_dur": 1.20},
		{"label": "CÁNH LÁ CỔ LONG QUẠT VÒNG DÂY LEO LỤC BẢO", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 19.5, "windup": 0.36, "active_dur": 1.16},
		{"label": "THẦN MỘC CỔ LONG LƯỚT CÀNH XUYÊN VÒM MÂY", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 9, "speed": 21.5, "windup": 0.38, "active_dur": 1.18},
		# Phase 2 (Skills 5..8)
		{"label": "QUANG LỰC LÕI HỔ PHÁCH QUÉT XUYÊN TÁN RỪNG", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 9, "speed": 23.5, "windup": 0.38, "active_dur": 1.28},
		{"label": "LỐC XOÁY TÁN LÁ CỔ ĐẠI HÚT VỀ TIM CÂY", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 12.8, "count": 10, "speed": 20.0, "windup": 0.38, "active_dur": 1.26},
		{"label": "QUẢ CẦU NHỰA HỔ PHÁCH NỞ GAI KHÔNG TRUNG", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 10, "speed": 21.0, "windup": 0.40, "active_dur": 1.26},
		{"label": "SỪNG HƯƠU HOÀNG KIM HÚC NÁT TẦNG KHÔNG", "template": "aerial_blitz_dive", "kin": "pendulum_arc", "count": 10, "speed": 22.5, "windup": 0.38, "active_dur": 1.24},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "MẠCH RỄ VĨNH CỬU NGƯNG KẾT VÒM TRỜI", "template": "radial_3d", "kin": "time_freeze_resume", "count": 12, "speed": 22.5, "windup": 0.40, "active_dur": 1.36},
		{"label": "MƯA MẦM GAI NGỌC LỤC KHÓA TÂM ĐỈNH MÂY", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 22.0, "windup": 0.42, "active_dur": 1.38},
		{"label": "RỪNG TRỤ CỔ MỘC HOÀNG KIM BAO VÂY THIÊN ĐỈNH", "template": "tall_pillar_grid", "kin": "homing", "pillars": 7, "count": 12, "speed": 22.0, "windup": 0.42, "active_dur": 1.40},
		{"label": "THẦN MỘC CỔ LONG YGGDRAKON — ĐẠI THỨC TỈNH THẾ GIỚI THỤ", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 14, "speed": 24.0, "windup": 0.48, "active_dur": 1.66},
	],
	"boss_s19_abyssal_kraken_charybdis": [
		# Phase 1 (Skills 1..4)
		{"label": "LAO MÓC SAN HÔ VỰC THẲM PHÓNG LOẠT", "template": "radial_3d", "kin": "accel_lance", "count": 10, "speed": 20.5, "windup": 0.36, "active_dur": 1.16},
		{"label": "SÁU XÚC TU BỌC ĐỒNG QUẤT VÒNG HỒI TRIỀU", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 20.0, "windup": 0.36, "active_dur": 1.18},
		{"label": "CỘT MỰC ÁP SUẤT ĐÁY BIỂN PHUN XUYÊN TRỜI", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 9, "speed": 18.5, "windup": 0.40, "active_dur": 1.22},
		{"label": "ĐẠI BẠCH TUỘC VỰC THẲM LƯỚT SÓNG BỔ NHÀO", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 10, "speed": 22.0, "windup": 0.38, "active_dur": 1.18},
		# Phase 2 (Skills 5..8)
		{"label": "QUANG TIA LÕI SÓNG ÂM QUÉT NGANG ĐỈNH MÂY", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 10, "speed": 24.0, "windup": 0.38, "active_dur": 1.30},
		{"label": "HẢI XOÁY NUỐT TÀU HÚT CHÌM TẦNG KHÔNG", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 13.4, "count": 11, "speed": 20.5, "windup": 0.38, "active_dur": 1.28},
		{"label": "QUẢ CẦU NGỌC TRAI PHÁT QUANG NỔ MẢNH KHÔNG TRUNG", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 11, "speed": 21.5, "windup": 0.40, "active_dur": 1.28},
		{"label": "MỎ HẮC DIỆN ĐẠI BẠCH TUỘC ĐỚP XUYÊN HẢI LƯU", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 11, "speed": 23.0, "windup": 0.38, "active_dur": 1.26},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "ÁP SUẤT RÃNH ĐẠI DƯƠNG NGƯNG ĐỌNG KHÔNG TRUNG", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 22.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "SONG VÒI PHUN HUỲNH QUANG QUÉT SẠCH VÒM TRỜI", "template": "laser_sweep_3d", "kin": "homing", "count": 11, "speed": 24.5, "windup": 0.40, "active_dur": 1.38},
		{"label": "CHÙM MỎ NEO HOÀNG KIM KHÓA TÂM BẮN TỈA TRÊN CAO", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 22.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "ĐẠI HẢI XOÁY CHARYBDIS — VỰC THẲM NUỐT CHỬNG BẦU TRỜI", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 15, "speed": 24.5, "windup": 0.48, "active_dur": 1.68},
	],
	"boss_s20_solar_obelisk_amunra": [
		# Phase 1 (Skills 1..4)
		{"label": "THƯƠNG ANKH THÁI DƯƠNG PHÓNG LOẠT", "template": "radial_3d", "kin": "accel_lance", "count": 10, "speed": 21.0, "windup": 0.36, "active_dur": 1.16},
		{"label": "TỨ TRỤ ĐÁ SA THẠCH QUÉT VÒNG HỒI QUANG", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 20.5, "windup": 0.36, "active_dur": 1.18},
		{"label": "CỘT THÁP CHỮ TƯỢNG HÌNH TRỒI XUYÊN ĐỈNH MÂY", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 9, "speed": 19.0, "windup": 0.40, "active_dur": 1.22},
		{"label": "CỰ THÁP PHARAOH LƯỚT ÁNH NẮNG BỔ NHÀO", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 10, "speed": 22.5, "windup": 0.38, "active_dur": 1.18},
		# Phase 2 (Skills 5..8)
		{"label": "QUANG LỰC ĐĨA MẶT TRỜI QUÉT CHÁY VÒM TRỜI", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 10, "speed": 24.5, "windup": 0.38, "active_dur": 1.30},
		{"label": "LÕI BỌ HUNG CÓ CÁNH HÚT XOÁY KHÍ QUYỂN", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 13.8, "count": 11, "speed": 21.0, "windup": 0.38, "active_dur": 1.28},
		{"label": "NHẬT CẦU NGỌC LAM NỔ MẢNH KHÔNG TRUNG", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 11, "speed": 22.0, "windup": 0.40, "active_dur": 1.28},
		{"label": "RẮN VƯƠNG MÃO VÀNG LAO XUYÊN TẦNG NẮNG", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 11, "speed": 23.5, "windup": 0.38, "active_dur": 1.26},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "ẤN TRẬN KIM TỰ THÁP NGƯNG ĐỌNG KHÔNG TRUNG", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 23.0, "windup": 0.42, "active_dur": 1.40},
		{"label": "SONG LĂNG KÍNH THÁI DƯƠNG QUÉT SẠCH THIÊN ĐỈNH", "template": "laser_sweep_3d", "kin": "homing", "count": 12, "speed": 25.0, "windup": 0.40, "active_dur": 1.38},
		{"label": "CHÙM ĐỈNH THÁP VÀNG KHÓA TÂM BẮN TỈA TRÊN CAO", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 23.0, "windup": 0.42, "active_dur": 1.40},
		{"label": "THIÊN CỰ THÁP AMUN-RA — THÁI DƯƠNG TẬN DIỆT BẦU TRỜI", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 16, "speed": 25.0, "windup": 0.48, "active_dur": 1.70},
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
	return lbls[idx] if idx >= 0 and idx < lbls.size() else "TUYỆT KỸ CỔ ĐẠI"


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
