class_name BossSkillsExp4
extends RefCounted

## Expansion Boss Skills Pack 4 (Batches 08-11): E12 Nosferatu, S21 Zephyrus, E13 Orpheus, S22 Malphas (48 unique skills).

const BOSS_CONFIGS: Dictionary = {
	"boss_e12_crimson_count_nosferatu": [
		# Phase 1 (Skills 1..4)
		{"label": "SONG KIẾM NANH HUYẾT PHÓNG LOẠT TRÊN KHÔNG", "template": "radial_3d", "kin": "accel_lance", "count": 10, "speed": 21.5, "windup": 0.36, "active_dur": 1.16},
		{"label": "ĐÔI CÁNH DƠI QUÝ TỘC QUẤT VÒNG HỒI HUYẾT", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 21.0, "windup": 0.36, "active_dur": 1.18},
		{"label": "CỘT SƯƠNG MÁU CỔ THÀNH TRỒI XUYÊN ĐỈNH MÂY", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 9, "speed": 19.5, "windup": 0.40, "active_dur": 1.22},
		{"label": "BÁ TƯỚC ÁO CHOÀNG HẮC ÁM LƯỚT ĐÊM BỔ NHÀO", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 10, "speed": 23.0, "windup": 0.38, "active_dur": 1.18},
		# Phase 2 (Skills 5..8)
		{"label": "QUANG ÂM ĐẠI PHONG CẦM QUÉT XUYÊN TRĂNG MÁU", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 10, "speed": 25.0, "windup": 0.38, "active_dur": 1.30},
		{"label": "CHÉN THÁNH HUYẾT NGUYỆT HÚT XOÁY SINH KHÍ", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 14.2, "count": 11, "speed": 21.5, "windup": 0.38, "active_dur": 1.28},
		{"label": "QUẢ CẦU HUYẾT NGỌC NỔ MẢNH NANH BẠC KHÔNG TRUNG", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 11, "speed": 22.5, "windup": 0.40, "active_dur": 1.28},
		{"label": "BẦY DƠI ĐỒNG HỒ HỒNG KIM XÉ TOẠC TẦNG ĐÊM", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 11, "speed": 24.0, "windup": 0.38, "active_dur": 1.26},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "KHÚC DẠ KHÚC ĐỎ THẪM NGƯNG ĐỌNG KHÔNG GIAN", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 23.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "SONG LUỒNG HUYẾT QUANG ĐẠI PHONG CẦM QUÉT VÒM TRỜI", "template": "laser_sweep_3d", "kin": "homing", "count": 12, "speed": 25.5, "windup": 0.40, "active_dur": 1.38},
		{"label": "TRÁI TIM HUYẾT TÂM KHÓA MỤC TIÊU BẮN TỈA ĐỈNH MÂY", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 23.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "BÁ TƯỚC HUYẾT NGUYỆT NOSFERATU — ĐẠI NHẬT THỰC ĐÊM VĨNH HẰNG", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 16, "speed": 25.5, "windup": 0.48, "active_dur": 1.72},
	],
	"boss_s21_storm_dragon_zephyrus": [
		# Phase 1 (Skills 1..4)
		{"label": "LAO MÓC SẤM SÉT KHÔNG HẠM PHÓNG LOẠT TRÊN CAO", "template": "radial_3d", "kin": "accel_lance", "count": 10, "speed": 22.0, "windup": 0.36, "active_dur": 1.16},
		{"label": "CÁNH BUỒM ĐỒNG THAU QUẠT LỐC CUỒNG PHONG HỒI XOÁY", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 21.5, "windup": 0.36, "active_dur": 1.18},
		{"label": "VÒI RỒNG MÂY SẤM TRỒI XOÁY XUYÊN TẦNG MÂY", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 9, "speed": 20.0, "windup": 0.40, "active_dur": 1.22},
		{"label": "THIÊN LONG BÃO TỐ LƯỚT GIÓ BỔ NHÀO XÉ MÂY", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 10, "speed": 23.5, "windup": 0.38, "active_dur": 1.18},
		# Phase 2 (Skills 5..8)
		{"label": "QUANG LÔI TUA-BIN CÁNH QUÉT CHÁY VÒM MÂY XANH", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 10, "speed": 25.5, "windup": 0.38, "active_dur": 1.30},
		{"label": "TRÁI TIM LA BÀN BÃO TỐ HÚT XOÁY KHÍ LƯU KHÔNG TRUNG", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 14.5, "count": 11, "speed": 22.0, "windup": 0.38, "active_dur": 1.28},
		{"label": "QUẢ CẦU SẤM HỔ PHÁCH NỔ MẢNH CHỚP LAM ĐỈNH TRỜI", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 11, "speed": 23.0, "windup": 0.40, "active_dur": 1.28},
		{"label": "HÀM RỒNG ĐỒNG THAU PHÓNG LƯỠI LIỀM BÃO ĐIỆN ZICZAC", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 11, "speed": 24.5, "windup": 0.38, "active_dur": 1.26},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "MẮT BÃO BÁT PHƯƠNG NGƯNG ĐỌNG ÁP SUẤT KHÔNG TRUNG", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 24.0, "windup": 0.42, "active_dur": 1.40},
		{"label": "SONG THƯƠNG SẤM TUA-BIN ĐỒNG THAU QUÉT SẠCH VÒM TRỜI", "template": "laser_sweep_3d", "kin": "homing", "count": 12, "speed": 26.0, "windup": 0.40, "active_dur": 1.38},
		{"label": "HẢI ĐỒ LÔI ĐÌNH KHÓA TÂM BẮN TỈA TẦNG BÌNH LƯU", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 24.0, "windup": 0.42, "active_dur": 1.40},
		{"label": "THIÊN LONG BÃO TỐ ZEPHYRUS — ĐẠI CUỒNG PHONG SẤM SÉT HỦY DIỆT BẦU TRỜI", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 16, "speed": 26.0, "windup": 0.48, "active_dur": 1.72},
	],
	"boss_e13_celestial_maestro_orpheus": [
		# Phase 1 (Skills 1..4)
		{"label": "KHÓA SOL TINH QUANG PHÓNG LOẠT TRÊN TẦNG SAO", "template": "radial_3d", "kin": "accel_lance", "count": 10, "speed": 22.5, "windup": 0.36, "active_dur": 1.16},
		{"label": "CÁNH ĐÀN HẠC HOÀNG KIM GẢY VÒNG HÒA ÂM HỒI VANG", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 22.0, "windup": 0.36, "active_dur": 1.18},
		{"label": "NGŨ TUYẾN PHỔ NHẠC DỰNG CỘT NỐT SAO XUYÊN ĐỈNH MÂY", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 10, "speed": 20.5, "windup": 0.40, "active_dur": 1.22},
		{"label": "NHẠC TRƯỞNG THIÊN CẦU VUNG ĐŨA LƯỚT SÓNG NHỊP TRÊN KHÔNG", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 10, "speed": 24.0, "windup": 0.38, "active_dur": 1.18},
		# Phase 2 (Skills 5..8)
		{"label": "CHÙM QUANG ÂM ĐÀN THỤ CẦM QUÉT RẠCH DẢI NGÂN HÀ", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 11, "speed": 26.0, "windup": 0.38, "active_dur": 1.30},
		{"label": "TRÁI TIM NHỊP ĐẾM LĂNG KÍNH HÚT XOÁY CỘNG HƯỞNG TẦNG KHÔNG", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 14.8, "count": 11, "speed": 22.5, "windup": 0.38, "active_dur": 1.28},
		{"label": "QUẢ CẦU ÂM HƯỞNG ĐÀN LIA NỔ MẢNH HỢP ÂM ĐỈNH TRỜI", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 11, "speed": 23.5, "windup": 0.40, "active_dur": 1.28},
		{"label": "ĐŨA CHỈ HUY CHÒM SAO QUẤT SÓNG TẦN SỐ ZICZAC", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 11, "speed": 25.0, "windup": 0.38, "active_dur": 1.26},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "DẤU LẶNG VĨNH HẰNG NGƯNG ĐỌNG NHỊP PHÁCH KHÔNG GIAN", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 24.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "SONG TRỤ CAO TRÀO HOÀNG KIM TÍM HỒNG QUÉT SẠCH VÒM SAO", "template": "laser_sweep_3d", "kin": "homing", "count": 12, "speed": 26.5, "windup": 0.40, "active_dur": 1.38},
		{"label": "VƯƠNG MIỆN NGUYỆT QUẾ CHÒM SAO KHÓA TÂM BẮN TỈA HỢP XƯỚNG", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 24.5, "windup": 0.42, "active_dur": 1.40},
		{"label": "NHẠC TRƯỞNG THIÊN CẦU ORPHEUS — ĐẠI HỢP XƯỚNG TINH TÚ HỦY DIỆT THIÊN HÀ", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 16, "speed": 26.5, "windup": 0.48, "active_dur": 1.72},
	],
	"boss_s22_necro_lich_malphas": [
		# Phase 1 (Skills 1..4)
		{"label": "SONG NGUYỆT LƯỠI HÁI LINH HỒN PHÓNG LOẠT TRÊN KHÔNG", "template": "radial_3d", "kin": "accel_lance", "count": 10, "speed": 23.0, "windup": 0.36, "active_dur": 1.16},
		{"label": "CÁNH XƯƠNG ĐÈN HỒN QUẠT VÒNG LỬA NGỌC HỒI XOÁY", "template": "radial_3d", "kin": "boomerang", "count": 10, "speed": 22.5, "windup": 0.36, "active_dur": 1.18},
		{"label": "HỎA LÒ LINH HỒN DỰNG TRỤ NGỌC LỤC XUYÊN TẦNG MÂY", "template": "tall_pillar_grid", "kin": "lingering_mine", "pillars": 5, "count": 10, "speed": 21.0, "windup": 0.40, "active_dur": 1.22},
		{"label": "ĐẠI TỬ LINH PHÁP VƯƠNG LƯỚT BÓNG ĐÊM CHÉM BỔ NHÀO", "template": "aerial_blitz_dive", "kin": "sine_slither", "count": 10, "speed": 24.5, "windup": 0.38, "active_dur": 1.18},
		# Phase 2 (Skills 5..8)
		{"label": "QUANG LỰC LÒ HỘP HỒN QUÉT CHÁY VÒM TRỜI U MINH", "template": "laser_sweep_3d", "kin": "accel_lance", "count": 11, "speed": 26.5, "windup": 0.38, "active_dur": 1.30},
		{"label": "XIỀNG MỘ SẮT ĐEN HÚT XOÁY HỒN PHÁCH KHÔNG TRUNG", "template": "vortex_pull_3d", "kin": "spiral_expand", "pull_strength": 15.0, "count": 11, "speed": 23.0, "windup": 0.38, "active_dur": 1.28},
		{"label": "MA ĐIỂN LỤC GIÁC NỔ CẦU OAN HỒN TỬ SẮC ĐỈNH TRỜI", "template": "aerial_sphere_barrage", "kin": "split_cluster", "spheres": 4, "count": 11, "speed": 24.0, "windup": 0.40, "active_dur": 1.28},
		{"label": "LƯỠI HÁI BẠCH CỐT QUẤT SÓNG TỬ KHÍ ZICZAC", "template": "aerial_blitz_dive", "kin": "zigzag_bolt", "count": 11, "speed": 25.5, "windup": 0.38, "active_dur": 1.26},
		# Phase 3 Ultimates (Skills 9..12)
		{"label": "NGHĨA TRANG CỔ ẤN NGƯNG ĐỌNG HƠI THỞ KHÔNG GIAN", "template": "tall_pillar_grid", "kin": "time_freeze_resume", "pillars": 7, "count": 12, "speed": 25.0, "windup": 0.42, "active_dur": 1.40},
		{"label": "SONG TRỤ HỎA LÒ NGỌC LỤC QUÉT SẠCH THIÊN ĐỈNH", "template": "laser_sweep_3d", "kin": "homing", "count": 12, "speed": 27.0, "windup": 0.40, "active_dur": 1.38},
		{"label": "VƯƠNG MIỆN BẢY SỪNG CỐT THÉP KHÓA HỒN BẮN TỈA TẦNG MÂY", "template": "aerial_sphere_barrage", "kin": "halt_and_snipe", "spheres": 5, "count": 12, "speed": 25.0, "windup": 0.42, "active_dur": 1.40},
		{"label": "ĐẠI TỬ LINH PHÁP VƯƠNG MALPHAS — SIÊU TÂN TINH HỘP HỒN HỦY DIỆT ÂM DƯƠNG", "template": "ultimate_cataclysm", "kin": "split_cluster", "count": 16, "speed": 27.0, "windup": 0.48, "active_dur": 1.72},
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
