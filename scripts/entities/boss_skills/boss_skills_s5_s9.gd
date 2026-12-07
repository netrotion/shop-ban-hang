class_name BossSkillsS5S9
extends RefCounted

## Handcrafted 48-Skill Combat Choreography Pack for Campaign Bosses S5, S7, S8, S9:
##   - boss_s5_abyssal_wyrm_ouroboros    (12 Abyssal Drill-Wyrm Skills)
##   - boss_s7_magma_bastion_vulcan      (12 Molten Forge-Citadel Skills)
##   - boss_s8_chrono_twins_castor_pollux(12 Cryo-Solar Clockwork Twins Skills)
##   - boss_s9_verdant_behemoth_sylvanus (12 Verdant Worldtree Lotus Skills)

const LABELS_S5: Array[String] = [
	"MŨI KHOAN ĐỊA TÂM",
	"VÒNG SIẾT MINH XÀ",
	"HÀM NGHIỀN HÚT XOÁY",
	"SÓNG TRƯỜN THỦY QUÁI",
	"CHUỖI TRỒI NGẦM LIÊN HOÀN",
	"MẠCH ĐỨT GÃY KIẾN TẠO",
	"VÂY LƯNG PHÓNG LAO",
	"ĐUÔI QUẤT ĐỊA CHẤN",
	"XOÁY NƯỚC VỰC THẲM",
	"ĐÁ NGẦM PHẢN CHẤN",
	"SONG XÀ GIAO ĐẤU",
	"VÒNG LẶP VÔ TẬN OUROBOROS",
]

const LABELS_S7: Array[String] = [
	"SONG CHÙY ĐẬP ĐE",
	"NÚI LỬA ĐÔI PHUN TRÀO",
	"LÒ LUYỆN PHUN LỬA",
	"TẢNG ĐÁ NÓNG CHẢY NỨT VỠ",
	"XÍCH SẮT KÉO ĐẬP",
	"ĐẬP NỨT MẠCH DUNG NHAM",
	"CÚ NHẢY THIÊN THẠCH BAZAN",
	"TƯỜNG LÒ RÈN SẮT NUNG",
	"BÁNH XE BÚA NGHIỀN",
	"MƯA XỈ VÀNG NÓNG CHẢY",
	"ÁP SUẤT ĐỊA NHIỆT",
	"ĐẠI PHUN TRÀO HỎA DIỆM SƠN",
]

const LABELS_S8: Array[String] = [
	"GIAO ĐIỂM SONG THƯƠNG",
	"BÁNH RĂNG ĐỊNH GIỜ",
	"KIM GIỜ VÀ KIM PHÚT",
	"HOÁN VỊ CỰC TÍNH",
	"VÒNG XOÁY BĂNG HỎA SONG HÀNH",
	"MƯỜI HAI ĐIỂM GIỜ ĐỒNG HỒ",
	"KHIÊN MẶT TRỜI PHẢN QUANG",
	"LÔNG VŨ THỜI KHÔNG TRÚ VŨ",
	"CON LẮC ĐỊNH MỆNH",
	"TUA NGƯỢC TÀN ẢNH",
	"TRƯỜNG TRỌNG LỰC ĐỒNG HỒ CÁT",
	"BẢN GIAO HƯỞNG TẬN THẾ THỜI KHÔNG",
]

const LABELS_S9: Array[String] = [
	"RỄ NGẦM TRÓI BUỘC",
	"SONG ROI GAI QUẤT NGANG",
	"ĐÓA SEN PHA LÊ NỞ RỘ",
	"BÀO TỬ ĐỘC LƠ LỬNG",
	"TIẾNG GẦM THẦN MỘC",
	"HÀNG RÀO GAI CỔ THỤ",
	"HẠT GIỐNG NẢY MẦM",
	"DÂY LEO KÉO MỒI",
	"MƯA PHẤN HOA SEN HỒNG",
	"QUANG HỢP ĐẠI NGÀN",
	"BƯỚC DẬM RỪNG GIÀ",
	"VẠN HOA KHAI NỞ THẾ GIỚI THỤ",
]


static func get_all_labels(boss_id: String) -> Array[String]:
	var src: Array[String] = []
	match boss_id:
		"boss_s5_abyssal_wyrm_ouroboros":
			src = LABELS_S5
		"boss_s7_magma_bastion_vulcan":
			src = LABELS_S7
		"boss_s8_chrono_twins_castor_pollux":
			src = LABELS_S8
		"boss_s9_verdant_behemoth_sylvanus":
			src = LABELS_S9
		_:
			return []
	var out: Array[String] = []
	for lbl: String in src:
		out.append(lbl)
	return out


static func get_skill_label(boss_id: String, sk: int) -> String:
	var labels: Array[String] = get_all_labels(boss_id)
	var idx: int = clampi(sk, 1, 12) - 1
	if idx >= 0 and idx < labels.size():
		return labels[idx]
	return "TUYỆT KỸ TINH GIỚI"


static func start_skill(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var bid: String = String(b.boss_id)
	var sid: int = clampi(sk, 1, 12)
	match bid:
		"boss_s5_abyssal_wyrm_ouroboros":
			_start_s5(b, sid, focus_pos, vfx, audio)
		"boss_s7_magma_bastion_vulcan":
			_start_s7(b, sid, focus_pos, vfx, audio)
		"boss_s8_chrono_twins_castor_pollux":
			_start_s8(b, sid, focus_pos, vfx, audio)
		"boss_s9_verdant_behemoth_sylvanus":
			_start_s9(b, sid, focus_pos, vfx, audio)
		_:
			b.finish_skill()


static func step_skill(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var bid: String = String(b.boss_id)
	var sid: int = clampi(sk, 1, 12)
	match bid:
		"boss_s5_abyssal_wyrm_ouroboros":
			_step_s5(b, sid, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_s7_magma_bastion_vulcan":
			_step_s7(b, sid, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_s8_chrono_twins_castor_pollux":
			_step_s8(b, sid, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_s9_verdant_behemoth_sylvanus":
			_step_s9(b, sid, delta, world_map, focus_pos, vfx, audio, actions)
		_:
			b.finish_skill()


# ==============================================================================
# SHARED STRICT-TYPED HELPERS
# ==============================================================================

static func _gy(world_map: World3DMap, p: Vector3) -> float:
	if world_map == null:
		return p.y
	return world_map.get_ground_y(p.x, p.z)


static func _flat_dir(from_p: Vector3, to_p: Vector3) -> Vector3:
	var d: Vector3 = Vector3(to_p.x - from_p.x, 0.0, to_p.z - from_p.z)
	if d.length_squared() < 0.0004:
		return Vector3.FORWARD
	return d.normalized()


static func _perp_xz(dir: Vector3) -> Vector3:
	var n: Vector3 = Vector3(dir.x, 0.0, dir.z)
	if n.length_squared() < 0.0004:
		return Vector3.RIGHT
	n = n.normalized()
	return Vector3(-n.z, 0.0, n.x)


static func _sfx(audio: AudioManager, key: String, pitch_var: float = 0.08, vol_db: float = -4.0) -> void:
	if audio != null:
		audio.play_sfx(key, pitch_var, vol_db)


static func _burst(vfx: VfxManager, pos: Vector3, col: Color, count: int = 10, spd: float = 6.0, emi: bool = true) -> void:
	if vfx != null:
		vfx.spawn_burst(pos, col, count, spd, emi)


static func _trail(b: Variant, delta: float, vfx: VfxManager, tint: Color, interval: float = 0.08, life: float = 0.28) -> void:
	if vfx == null:
		return
	var cd: float = float(b.afterimage_cd) - delta
	if cd <= 0.0:
		b.afterimage_cd = interval
		b.spawn_afterimage(vfx, tint, life)
	else:
		b.afterimage_cd = cd


static func _ballistic_vel(orig: Vector3, target: Vector3, vy: float, grav: float) -> Vector3:
	var g: float = maxf(1.0, grav)
	var h0: float = maxf(0.25, orig.y - target.y)
	var t_air: float = (vy + sqrt(maxf(0.01, vy * vy + 2.0 * g * h0))) / g
	var dx: float = target.x - orig.x
	var dz: float = target.z - orig.z
	return Vector3(dx / maxf(0.25, t_air), vy, dz / maxf(0.25, t_air))


static func _ensure_pts(b: Variant, count: int, fallback: Vector3) -> void:
	while b.skill_pts.size() < count:
		b.skill_pts.append(fallback)


static func _ensure_floats(b: Variant, count: int, fallback: float) -> void:
	while b.skill_floats.size() < count:
		b.skill_floats.append(fallback)


static func _set_pts(b: Variant, pts: Array) -> void:
	b.skill_pts.clear()
	for p_raw in pts:
		var pt: Vector3 = p_raw
		b.skill_pts.append(pt)


static func _set_floats(b: Variant, vals: Array) -> void:
	b.skill_floats.clear()
	for v_raw in vals:
		var fv: float = float(v_raw)
		b.skill_floats.append(fv)


static func _attack_col(b: Variant, speed: float = 11.0) -> int:
	return 9 + (int(floor(float(b.anim_time) * speed)) % 3)


static func _beam_target_3d(orig: Vector3, target_3d: Vector3, min_len: float = 2.4) -> Vector3:
	var diff: Vector3 = target_3d - orig
	var len3: float = diff.length()
	if len3 < 0.05:
		return orig + Vector3(0.0, min_len, 0.0)
	if len3 < min_len:
		return orig + (diff / len3) * min_len
	return target_3d


static func _s8_track_air(
	b: Variant,
	delta: float,
	focus_pos: Vector3,
	world_map: World3DMap,
	base_h: float,
	rate: float = 8.5
) -> void:
	var alt: float = b.target_alt(focus_pos, world_map)
	var want_h: float = clampf(maxf(base_h, alt + 0.90), 1.4, 6.8)
	b.air_height = lerpf(float(b.air_height), want_h, minf(1.0, delta * rate))


# ==============================================================================
# BOSS S5: OUROBOROS (boss_s5_abyssal_wyrm_ouroboros) — 12 HANDCRAFTED SKILLS
# ==============================================================================

static func _start_s5(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var pos: Vector3 = b.pos3
	var col: Color = b.pcol()
	var sec: Color = b.secondary_color
	var dir: Vector3 = _flat_dir(pos, focus_pos)
	var perp: Vector3 = _perp_xz(dir)
	b.skill_col = 8
	b.desired_scale = Vector3(1.16, 0.80, 1.0)

	match sk:
		1: # MŨI KHOAN ĐỊA TÂM
			b.state_timer = 0.34 * pc
			_burst(vfx, pos + Vector3(0.0, 1.2, 0.0), col, 12, 6.2, true)
			_sfx(audio, "boss_roar", 0.08, -3.5)
		2: # VÒNG SIẾT MINH XÀ
			var start_a: float = atan2(pos.z - focus_pos.z, pos.x - focus_pos.x)
			_set_pts(b, [focus_pos])
			_set_floats(b, [start_a, 7.6])
			b.sub_step = 8
			b.state_timer = 0.34 * pc
			_burst(vfx, pos + Vector3(0.0, 1.3, 0.0), sec, 10, 5.8, true)
			_sfx(audio, "boss_roar", 0.10, -4.0)
		3: # HÀM NGHIỀN HÚT XOÁY
			b.desired_scale = Vector3(1.24, 0.90, 1.0)
			b.state_timer = 0.44 * pc
			var jaw_orig: Vector3 = b.muzzle_3d()
			var jaw_y: float = maxf(pos.y + 1.1, focus_pos.y + 0.85)
			for side in [-1.0, 1.0]:
				var jaw_a: Vector3 = b.clamp_arena(pos + (dir * 9.0 + perp * (side * 3.8)), 2.5)
				jaw_a.y = jaw_y
				b.spawn_beam(vfx, jaw_orig, jaw_a, 1.15, 0.44 * pc, sec, 0)
			_sfx(audio, "boss_roar", 0.06, -3.0)
		4: # SÓNG TRƯỜN THỦY QUÁI
			b.custom_air_override = true
			_set_floats(b, [0.0, atan2(dir.z, dir.x)])
			b.sub_step = 3
			b.state_timer = 0.34 * pc
			_burst(vfx, pos + Vector3(0.0, 1.4, 0.0), col, 10, 6.0, true)
			_sfx(audio, "boss_roar", 0.12, -4.0)
		5: # CHUỖI TRỒI NGẦM LIÊN HOÀN
			b.custom_air_override = true
			b.sub_step = 4
			_set_pts(b, [pos, focus_pos])
			_set_floats(b, [0.0])
			b.state_timer = 0.32 * pc
			_burst(vfx, pos + Vector3(0.0, 0.5, 0.0), Color("#6e84a8"), 12, 5.5, false)
			_sfx(audio, "boss_roar", 0.09, -4.0)
		6: # MẠCH ĐỨT GÃY KIẾN TẠO
			b.custom_air_override = true
			b.desired_scale = Vector3(0.90, 1.24, 1.0)
			_set_pts(b, [pos])
			b.state_timer = 0.42 * pc
			var end_line: Vector3 = b.clamp_arena(pos + dir * 20.0, 2.5)
			b.spawn_beam(vfx, pos + Vector3(0.0, 0.9, 0.0), end_line + Vector3(0.0, 0.9, 0.0), 1.7, 0.42 * pc, sec, 0)
			_sfx(audio, "boss_roar", 0.05, -3.0)
		7: # VÂY LƯNG PHÓNG LAO
			b.desired_scale = Vector3(1.18, 0.84, 1.0)
			b.sub_step = 9
			b.state_timer = 0.38 * pc
			_burst(vfx, pos + Vector3(0.0, 1.8, 0.0), sec, 14, 6.8, true)
			_sfx(audio, "boss_roar", 0.10, -4.0)
		8: # ĐUÔI QUẤT ĐỊA CHẤN
			var a0: float = atan2(dir.z, dir.x) - deg_to_rad(135.0)
			_set_floats(b, [a0])
			b.desired_scale = Vector3(1.22, 0.78, 1.0)
			b.state_timer = 0.44 * pc
			_burst(vfx, pos + Vector3(0.0, 1.0, 0.0), col, 14, 7.0, true)
			_sfx(audio, "boss_roar", 0.07, -3.5)
		9: # XOÁY NƯỚC VỰC THẲM
			var center_p: Vector3 = b.clamp_arena(pos.lerp(focus_pos, 0.45), 6.0)
			_set_pts(b, [center_p])
			b.custom_air_override = true
			b.state_timer = 0.50 * pc
			_burst(vfx, center_p + Vector3(0.0, 0.6, 0.0), sec, 14, 6.5, true)
			_sfx(audio, "boss_roar", 0.08, -3.5)
		10: # ĐÁ NGẦM PHẢN CHẤN
			b.desired_scale = Vector3(1.26, 0.86, 1.0)
			b.sub_step = 7
			b.state_timer = 0.36 * pc
			_burst(vfx, pos + Vector3(0.0, 1.1, 0.0), Color("#7d8ea8"), 14, 5.2, false)
			_sfx(audio, "mine_hit", 0.12, -3.0)
		11: # SONG XÀ GIAO ĐẤU
			var left_p: Vector3 = b.clamp_arena(focus_pos - perp * 8.0, 3.0)
			var right_p: Vector3 = b.clamp_arena(focus_pos + perp * 8.0, 3.0)
			_set_pts(b, [left_p, right_p])
			b.custom_air_override = true
			b.state_timer = 0.34 * pc
			_burst(vfx, pos + Vector3(0.0, 1.2, 0.0), Color("#b270ff"), 14, 6.5, true)
			_sfx(audio, "boss_roar", 0.08, -3.5)
		_: # 12: VÒNG LẶP VÔ TẬN OUROBOROS
			_set_pts(b, [focus_pos, pos])
			_set_floats(b, [atan2(pos.z - focus_pos.z, pos.x - focus_pos.x), 8.6])
			b.custom_air_override = true
			b.state_timer = 0.44 * pc
			if vfx != null:
				vfx.add_trauma(0.45)
				vfx.spawn_transformation_vfx(pos, b.primary_color, sec, 1.45)
			_sfx(audio, "boss_roar", 0.04, -2.0)


static func _step_s5(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var pc: float = b.pace()
	var col: Color = b.pcol()
	var sec: Color = b.secondary_color
	var ph: int = int(b.phase)
	b.state_timer -= delta
	b.step_cd -= delta

	match sk:
		1: # MŨI KHOAN ĐỊA TÂM
			if b.sub_stage == 0:
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.custom_air_override = true
					b.state_timer = 1.15 * pc
					b.step_cd = 0.0
					_burst(vfx, b.pos3 + Vector3(0.0, 0.4, 0.0), Color("#6f82a0"), 14, 6.5, false)
					_sfx(audio, "block_break", 0.08, -3.0)
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 14.0)
				b.air_height = lerpf(b.air_height, -1.2, minf(1.0, delta * 14.0))
				b.desired_scale = Vector3(0.84, 0.54, 1.0)
				var d_tr: Vector3 = _flat_dir(b.pos3, focus_pos)
				b.face_toward(d_tr)
				b.pos3 = b.clamp_arena(b.pos3 + d_tr * 12.8 * delta, 2.8)
				if b.step_cd <= 0.0:
					b.step_cd = 0.18 * pc
					_burst(vfx, Vector3(b.pos3.x, _gy(world_map, b.pos3) + 0.15, b.pos3.z), Color("#7e92b2"), 6, 4.4, false)
					b.spawn_sigil(vfx, world_map, b.pos3, 1.7, 0.42 * pc, col, 0, false)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.target_pos = Vector3(b.pos3.x, _gy(world_map, b.pos3), b.pos3.z)
					b.state_timer = 0.36 * pc
					if b.is_target_airborne(focus_pos, world_map):
						b.spawn_tall_sigil(vfx, world_map, b.target_pos, 3.3, 0.36 * pc, sec, b.dmg(0.95), 8.2)
					else:
						b.spawn_sigil(vfx, world_map, b.target_pos, 3.3, 0.36 * pc, sec, b.dmg(0.95), true)
					_sfx(audio, "mine_hit", 0.10, -3.5)
			elif b.sub_stage == 2:
				b.air_height = -1.1
				b.desired_scale = Vector3(1.12, 0.62, 1.0)
				if b.state_timer <= 0.0:
					var air_b1: bool = b.is_target_airborne(focus_pos, world_map)
					var peak_h1: float = clampf(b.target_alt(focus_pos, world_map) + 0.8, 2.5, 6.8) if air_b1 else 5.4
					_set_floats(b, [peak_h1, 1.0 if air_b1 else 0.0])
					b.sub_stage = 3
					b.sub_step = 0
					b.air_height = 0.4
					b.state_timer = 0.56 * pc
					b.desired_scale = Vector3(0.84, 1.32, 1.0)
					var g_spot: Vector3 = Vector3(b.pos3.x, _gy(world_map, b.pos3), b.pos3.z)
					b.emit_slam(actions, g_spot, 4.2, b.dmg(1.10), 2.1)
					if vfx != null:
						vfx.add_trauma(0.58)
						vfx.trigger_hitstop(32)
						vfx.spawn_shockwave_ring(g_spot, 9.5, col, 11.5, false)
					_burst(vfx, g_spot + Vector3(0.0, 1.2, 0.0), sec, 18, 8.5, true)
					_sfx(audio, "boss_explode", 0.06, -2.5)
					b.fire_radial_3d(actions, g_spot + Vector3(0.0, 1.3, 0.0), focus_pos, 8 + ph, 10.5, b.dmg(0.85), col, 1.15, {}, 2.6, false, 0.0)
					for k in range(8):
						var ang: float = float(k) * TAU / 8.0 + 0.25
						var drop_p: Vector3 = b.clamp_arena(g_spot + Vector3(cos(ang) * 5.8, 0.0, sin(ang) * 5.8), 2.5)
						drop_p.y = _gy(world_map, drop_p)
						var orig_f: Vector3 = g_spot + Vector3(0.0, 2.2, 0.0)
						var bv: Vector3 = _ballistic_vel(orig_f, drop_p, 13.5, 16.0)
						b.fire_orb(actions, orig_f, bv, b.dmg(0.85), sec, 1.15, {"mode": "rain_plunge", "grav": 16.0, "splash_count": 3 if air_b1 else 0, "splash_speed": 10.5, "spherical_3d": air_b1}, 3.0)
			elif b.sub_stage == 3:
				b.skill_col = _attack_col(b, 12.0)
				_ensure_floats(b, 2, 5.4)
				var tgt_h1: float = float(b.skill_floats[0])
				var want_mid1: bool = float(b.skill_floats[1]) > 0.5
				b.air_height = lerpf(float(b.air_height), tgt_h1, minf(1.0, delta * 12.0))
				if want_mid1:
					var d_sky1: Vector3 = _flat_dir(b.pos3, focus_pos)
					b.face_toward(d_sky1)
					b.pos3 = b.clamp_arena(b.pos3 + d_sky1 * 5.2 * delta, 2.8)
				_trail(b, delta, vfx, sec, 0.07, 0.26)
				if want_mid1 and b.sub_step == 0 and (float(b.air_height) >= tgt_h1 * 0.70 or b.state_timer <= 0.22 * pc):
					b.sub_step = 1
					var apex_p1: Vector3 = b.muzzle_3d()
					b.emit_slam_3d(actions, apex_p1, 4.4, b.dmg(1.06))
					if vfx != null:
						vfx.add_trauma(0.45)
						vfx.spawn_shockwave_ring(apex_p1, 9.2, sec, 11.5, true)
					_burst(vfx, apex_p1, sec, 14, 7.6, true)
					_sfx(audio, "mine_hit", 0.12, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 4
					b.state_timer = 0.48 * pc
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 8, 9.8, b.dmg(0.82), col, 1.1, {"mode": "accel_lance", "accel": 22.0, "max_speed": 26.0}, 2.5, true, 0.3)
					_sfx(audio, "magic", 0.10, -4.0)
			else:
				b.skill_col = 4
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 10.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # VÒNG SIẾT MINH XÀ
			_ensure_pts(b, 1, focus_pos)
			_ensure_floats(b, 2, 7.6)
			var ctr: Vector3 = b.skill_pts[0]
			var rad: float = float(b.skill_floats[1])
			if b.sub_stage == 0:
				b.skill_col = 8
				var ang0: float = float(b.skill_floats[0])
				var want0: Vector3 = b.clamp_arena(ctr + Vector3(cos(ang0) * rad, 0.0, sin(ang0) * rad), 2.8)
				b.pos3 = b.pos3.lerp(want0, minf(1.0, delta * 8.0))
				b.face_toward(_flat_dir(b.pos3, ctr))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.05 * pc
					b.step_cd = 0.0
					_sfx(audio, "boss_roar", 0.10, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 4 + (int(floor(float(b.anim_time) * 10.0)) % 4)
				var u: float = clampf(1.0 - b.state_timer / maxf(0.1, 1.05 * pc), 0.0, 1.0)
				var ang_now: float = float(b.skill_floats[0]) + u * TAU
				var next_p: Vector3 = b.clamp_arena(ctr + Vector3(cos(ang_now) * rad, 0.0, sin(ang_now) * rad), 2.8)
				var tang: Vector3 = Vector3(-sin(ang_now), 0.0, cos(ang_now))
				b.pos3 = next_p
				b.face_toward(tang)
				_trail(b, delta, vfx, col, 0.07, 0.30)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = (1.05 * pc) / 8.2
					var orig2: Vector3 = b.muzzle_3d()
					var in_v: Vector3 = b.aim_vel(orig2, ctr, 5.2, 0.85, 0.0)
					b.fire_wave(actions, orig2, in_v, b.dmg(0.88), sec, 1.2, {"mode": "halt_and_snipe", "halt_at": 0.24, "fire_at": 0.84, "snipe_speed": 23.5}, 2.8)
					_sfx(audio, "magic", 0.14, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
					b.desired_scale = Vector3.ONE
			else:
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # HÀM NGHIỀN HÚT XOÁY
			var dir_p: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.60 * pc
					b.sub_step = 6
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 10.0)
				b.desired_scale = Vector3(1.18 + 0.08 * sin(float(b.anim_time) * 16.0), 0.92, 1.0)
				var maw_c3: Vector3 = b.muzzle_3d()
				b.emit_pull_push_3d(actions, maw_c3, 19.5, 9.5, 1.05)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.25 * pc
					var bv: Vector3 = b.aim_vel(maw_c3, focus_pos, 9.5, 0.85, 0.0)
					b.fire_orb(actions, maw_c3, bv, b.dmg(0.90), sec, 1.25, {"mode": "accel_lance", "accel": 26.0, "max_speed": 28.5}, 2.5)
					if ph >= 2:
						for s_ang in [-0.26, 0.26]:
							b.fire_orb(actions, maw_c3, bv.rotated(Vector3.UP, s_ang), b.dmg(0.80), col, 1.05, {"mode": "accel_lance", "accel": 24.0, "max_speed": 27.0}, 2.5)
					if b.sub_step % 2 == 0:
						var climb3: float = clampf(b.target_alt(focus_pos, world_map) * 0.65, 1.0, 3.6)
						for arm3 in range(3):
							var a3: float = float(b.anim_time) * 3.0 + float(arm3) * TAU / 3.0
							var kin3: Dictionary = {
								"mode": "spiral_expand",
								"center": b.pos3,
								"angle": a3,
								"radius": 1.6,
								"ang_vel": 3.2,
								"rad_vel": 4.2,
								"base_y": maw_c3.y,
								"y_osc": 0.30,
								"climb_vel": climb3,
							}
							b.fire_orb(actions, maw_c3 + Vector3(cos(a3) * 1.6, 0.0, sin(a3) * 1.6), Vector3.ZERO, b.dmg(0.82), col, 1.08, kin3, 2.7)
					_burst(vfx, maw_c3 + dir_p * 0.9, sec, 6, 5.0, true)
					_sfx(audio, "magic", 0.12, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
					b.emit_slam(actions, b.pos3, 4.0, b.dmg(1.02), 1.5)
					b.emit_slam_3d(actions, maw_c3, 4.2, b.dmg(0.95))
					if vfx != null:
						vfx.spawn_shockwave_ring(maw_c3, 7.2, sec, 11.0, false)
					_sfx(audio, "mine_hit", 0.08, -3.0)
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # SÓNG TRƯỜN THỦY QUÁI
			_ensure_floats(b, 2, 0.0)
			var dir_f: Vector3 = _flat_dir(b.pos3, focus_pos)
			var perp_f: Vector3 = _perp_xz(dir_f)
			b.face_toward(dir_f)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.air_height = lerpf(b.air_height, 1.3, minf(1.0, delta * 9.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.48 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				var sway: float = sin(float(b.anim_time) * 7.5)
				b.pos3 = b.clamp_arena(b.pos3 + (perp_f * (sway * 8.5) + dir_f * 3.0) * delta, 2.8)
				b.air_height = 0.4 + 0.75 * absf(sway)
				_trail(b, delta, vfx, col, 0.10, 0.24)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.44 * pc
					var w_idx: float = float(b.skill_floats[0])
					b.skill_floats[0] = w_idx + 1.0
					var n_bar: int = 5 if ph == 1 else 6
					var orig_base4: Vector3 = b.muzzle_3d(-0.2)
					for k in range(n_bar):
						var lat: float = (float(k) - float(n_bar - 1) * 0.5) * 1.45
						var orig_s: Vector3 = orig_base4 + perp_f * lat
						var sv: Vector3 = b.aim_vel(orig_s, focus_pos, 13.2, 0.85, 0.0)
						var kin_s: Dictionary = {"mode": "sine_slither", "freq": 8.8, "amp": 1.4, "phase": float(k) * 0.6 + w_idx * 1.1, "vertical": false}
						if k % 2 == 0:
							b.fire_wave(actions, orig_s, sv, b.dmg(0.88), col, 1.15, kin_s, 2.7)
						else:
							b.fire_orb(actions, orig_s, sv, b.dmg(0.84), sec, 1.10, kin_s, 2.7)
					_sfx(audio, "swing", 0.10, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 10.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # CHUỖI TRỒI NGẦM LIÊN HOÀN
			_ensure_pts(b, 2, focus_pos)
			_ensure_floats(b, 1, 0.0)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.air_height = lerpf(b.air_height, -1.15, minf(1.0, delta * 13.0))
				if b.state_timer <= 0.0:
					var tp5: Vector3 = b.cycle_to_next_target(focus_pos)
					var d5: Vector3 = _flat_dir(b.pos3, tp5)
					var dest5: Vector3 = b.clamp_arena(tp5 + d5 * 1.8, 3.0)
					b.skill_pts[0] = b.pos3
					b.skill_pts[1] = dest5
					b.sub_stage = 1
					b.state_timer = 0.42 * pc
					if b.is_target_airborne(focus_pos, world_map):
						b.spawn_tall_sigil(vfx, world_map, dest5, 2.7, 0.42 * pc, col, b.dmg(0.90), 8.2)
					else:
						b.spawn_sigil(vfx, world_map, dest5, 2.7, 0.42 * pc, col, b.dmg(0.90), false)
			elif b.sub_stage == 1:
				b.air_height = -1.1
				b.desired_scale = Vector3(0.84, 0.56, 1.0)
				var dest_u: Vector3 = b.skill_pts[1]
				var du: Vector3 = _flat_dir(b.pos3, dest_u)
				b.face_toward(du)
				b.pos3 = b.pos3.lerp(dest_u, minf(1.0, delta * 10.5))
				if b.step_cd <= 0.0:
					b.step_cd = 0.12
					_burst(vfx, b.pos3 + Vector3(0.0, 0.15, 0.0), Color("#7a8da8"), 4, 3.8, false)
				if b.state_timer <= 0.0:
					b.pos3 = dest_u
					b.sub_stage = 2
					b.skill_floats[0] = 0.0
					b.state_timer = 0.46 * pc
					b.air_height = 0.3
					b.desired_scale = Vector3(0.86, 1.26, 1.0)
					b.emit_slam(actions, b.pos3, 3.5, b.dmg(0.92), 1.7)
					if vfx != null:
						vfx.spawn_shockwave_ring(b.pos3, 6.8, sec, 10.5, false)
					_burst(vfx, b.pos3 + Vector3(0.0, 1.1, 0.0), col, 12, 7.2, true)
					_sfx(audio, "boss_explode", 0.10, -3.5)
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 6 + ph * 2, 11.2, b.dmg(0.82), col, 1.08, {}, 2.3, false, float(b.sub_step) * 0.4)
			elif b.sub_stage == 2:
				b.skill_col = _attack_col(b, 12.0)
				var u2: float = clampf(1.0 - b.state_timer / maxf(0.08, 0.46 * pc), 0.0, 1.0)
				var air_t5: bool = b.is_target_airborne(focus_pos, world_map)
				var apex5: float = clampf(b.target_alt(focus_pos, world_map) + 0.8, 2.5, 6.8) if air_t5 else 3.2
				b.air_height = sin(u2 * PI) * apex5
				var fwd5: Vector3 = _flat_dir(b.pos3, focus_pos)
				b.pos3 = b.clamp_arena(b.pos3 + fwd5 * 7.6 * delta, 2.8)
				_trail(b, delta, vfx, sec, 0.08, 0.24)
				if air_t5 and float(b.skill_floats[0]) < 0.5 and u2 >= 0.40:
					b.skill_floats[0] = 1.0
					var drill5: Vector3 = b.muzzle_3d()
					b.emit_slam_3d(actions, drill5, 4.1, b.dmg(0.95))
					if vfx != null:
						vfx.spawn_shockwave_ring(drill5, 7.8, sec, 11.2, true)
					_burst(vfx, drill5, sec, 12, 7.2, true)
					b.fire_radial_3d(actions, drill5, focus_pos, 6 + ph, 12.2, b.dmg(0.80), sec, 1.12, {}, 2.3, true, float(b.sub_step) * 0.5)
					_sfx(audio, "mine_hit", 0.14, -3.5)
				if b.state_timer <= 0.0:
					b.sub_step -= 1
					if b.sub_step > 0:
						var nxt_p: Vector3 = b.cycle_to_next_target(focus_pos)
						var d_n: Vector3 = _flat_dir(b.pos3, nxt_p)
						var dest_n: Vector3 = b.clamp_arena(nxt_p + d_n * 2.0, 3.0)
						b.skill_pts[1] = dest_n
						b.sub_stage = 1
						b.state_timer = 0.40 * pc
						if b.is_target_airborne(focus_pos, world_map):
							b.spawn_tall_sigil(vfx, world_map, dest_n, 2.7, 0.40 * pc, col, b.dmg(0.90), 8.2)
						else:
							b.spawn_sigil(vfx, world_map, dest_n, 2.7, 0.40 * pc, col, b.dmg(0.90), false)
					else:
						b.sub_stage = 3
						b.state_timer = 0.36 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 10.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # MẠCH ĐỨT GÃY KIẾN TẠO
			if b.sub_stage == 0:
				b.skill_col = 8
				b.air_height = lerpf(b.air_height, 1.1, minf(1.0, delta * 9.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.air_height = 0.0
					b.desired_scale = Vector3(1.26, 0.72, 1.0)
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.05 * pc
					_set_pts(b, [b.pos3])
					b.emit_slam(actions, b.pos3, 3.8, b.dmg(0.95), 1.5)
					if b.is_target_airborne(focus_pos, world_map):
						b.emit_slam_3d(actions, b.muzzle_3d(), 3.8, b.dmg(0.90))
					if vfx != null:
						vfx.add_trauma(0.55)
					_sfx(audio, "boss_explode", 0.08, -3.0)
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 10.0)
				_ensure_pts(b, 1, b.pos3)
				var orig6: Vector3 = b.skill_pts[0]
				var dir6: Vector3 = Vector3(b.aim_dir.x, 0.0, b.aim_dir.z).normalized()
				var perp6: Vector3 = _perp_xz(dir6)
				if b.step_cd <= 0.0 and b.sub_step < 6:
					var jag: float = (1.0 if (b.sub_step % 2 == 0) else -1.0) * 0.95
					var spot6: Vector3 = b.clamp_arena(orig6 + dir6 * (3.2 + float(b.sub_step) * 3.1) + perp6 * jag, 2.5)
					b.spawn_tall_sigil(vfx, world_map, spot6, 2.40, 0.56 * pc, sec, b.dmg(1.0), 8.2)
					_burst(vfx, spot6 + Vector3(0.0, 0.3, 0.0), col, 6, 4.5, true)
					_sfx(audio, "mine_hit", 0.10, -4.0)
					b.sub_step += 1
					b.step_cd = 0.13 * pc
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # VÂY LƯNG PHÓNG LAO
			b.face_toward(_flat_dir(b.pos3, focus_pos))
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.05 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				b.desired_scale = Vector3(1.12, 0.90 + 0.12 * sin(float(b.anim_time) * 18.0), 1.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx7: int = 9 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.10 * pc
					var a_sp: float = float(idx7) * TAU / 9.0 + float(b.spiral_angle)
					var ring_r: float = 2.6 + float(idx7 % 3) * 2.2
					var tgt7: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(a_sp) * ring_r, 0.0, sin(a_sp) * ring_r), 2.5)
					tgt7.y = _gy(world_map, tgt7)
					var orig7: Vector3 = b.muzzle_3d(0.55)
					var harp_col: Color = sec if idx7 % 2 == 0 else col
					var v_direct7: Vector3 = b.aim_vel(orig7, focus_pos, 16.5, 0.85, 0.0)
					b.fire_wave(actions, orig7, v_direct7, b.dmg(0.88), harp_col, 1.24, {"mode": "accel_lance", "accel": 20.0, "max_speed": 26.0}, 2.6)
					if idx7 % 2 == 0:
						var bv7: Vector3 = _ballistic_vel(orig7, tgt7, 14.5, 17.5)
						b.fire_wave(actions, orig7, bv7, b.dmg(0.84), harp_col, 1.20, {"mode": "rain_plunge", "grav": 17.5, "splash_count": 3 if ph >= 2 else 0, "splash_speed": 10.5, "spherical_3d": true}, 3.2)
					if idx7 % 3 == 0:
						b.fire_radial_3d(actions, orig7, focus_pos, 6 + ph, 13.2, b.dmg(0.82), col, 1.15, {}, 2.5, true, a_sp)
						b.spawn_sigil(vfx, world_map, tgt7, 1.8, 0.72 * pc, col, 0, false)
					_sfx(audio, "swing", 0.12, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # ĐUÔI QUẤT ĐỊA CHẤN
			_ensure_floats(b, 1, b.spiral_angle - deg_to_rad(135.0))
			var a0_8: float = float(b.skill_floats[0])
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.76 * pc
					b.sub_step = 0
					var dur8: float = 0.70 * pc
					var a1_8: float = a0_8 + deg_to_rad(270.0)
					var y0_8: float = b.muzzle_3d(-0.3).y
					var y1_8: float = clampf(focus_pos.y + 0.85, b.pos3.y + 1.0, b.pos3.y + 6.8) if b.is_target_airborne(focus_pos, world_map) else y0_8
					for rad8 in [4.3, 6.5, 8.7]:
						var st8: Vector3 = Vector3(b.pos3.x + cos(a0_8) * rad8, y0_8, b.pos3.z + sin(a0_8) * rad8)
						b.fire_wave(actions, st8, Vector3.ZERO, b.dmg(0.95), col if rad8 < 7.0 else sec, 1.38, {"mode": "pendulum_arc", "pivot": b.pos3, "a0": a0_8, "a1": a1_8, "radius": rad8, "dur": dur8, "base_y": y0_8, "y1": y1_8}, dur8 + 0.12)
					_sfx(audio, "swing", 0.06, -3.0)
			elif b.sub_stage == 1:
				b.skill_col = 10
				var u8: float = clampf(1.0 - b.state_timer / maxf(0.08, 0.76 * pc), 0.0, 1.0)
				var cur_a8: float = lerpf(a0_8, a0_8 + deg_to_rad(270.0), u8)
				b.face_toward(Vector3(cos(cur_a8), 0.0, sin(cur_a8)))
				_trail(b, delta, vfx, col, 0.08, 0.25)
				if b.sub_step == 0 and u8 >= 0.45:
					b.sub_step = 1
					b.desired_scale = Vector3(1.26, 0.74, 1.0)
					b.emit_slam(actions, b.pos3, 5.2, b.dmg(1.08), 1.5)
					if b.is_target_airborne(focus_pos, world_map):
						b.emit_slam_3d(actions, b.muzzle_3d(), 4.8, b.dmg(1.02))
					if vfx != null:
						vfx.add_trauma(0.52)
						vfx.spawn_shockwave_ring(b.pos3, 14.0, col, 12.8, false)
					_sfx(audio, "boss_explode", 0.08, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # XOÁY NƯỚC VỰC THẲM
			_ensure_pts(b, 1, b.pos3)
			var ctr9: Vector3 = b.skill_pts[0]
			if b.sub_stage == 0:
				b.skill_col = 8
				b.air_height = lerpf(b.air_height, -0.35, minf(1.0, delta * 9.0))
				b.pos3 = b.pos3.lerp(ctr9, minf(1.0, delta * 8.5))
				if b.state_timer <= 0.0:
					b.pos3 = ctr9
					b.sub_stage = 1
					b.state_timer = 2.00 * pc
					b.sub_step = 7
					b.step_cd = 0.0
					b.air_height = -0.55
					b.spawn_sigil(vfx, world_map, b.pos3, 4.2, 1.8 * pc, sec, 0, false)
					_sfx(audio, "boss_explode", 0.10, -3.5)
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 14.0)
				b.air_height = -0.55 + 0.12 * sin(float(b.anim_time) * 20.0)
				b.spiral_angle = float(b.spiral_angle) + delta * 4.8
				b.face_toward(Vector3(cos(float(b.spiral_angle)), 0.0, sin(float(b.spiral_angle))))
				b.emit_pull_push_3d(actions, b.pos3 + Vector3(0.0, 0.65, 0.0), 17.5, 7.2, 1.1)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.27 * pc
					var orig9: Vector3 = b.pos3 + Vector3(0.0, 0.9, 0.0)
					var climb9: float = clampf(b.target_alt(focus_pos, world_map) * 0.65, 1.0, 3.6)
					for arm in range(3):
						var a_arm: float = float(b.spiral_angle) + float(arm) * TAU / 3.0
						var kin9: Dictionary = {
							"mode": "spiral_expand",
							"center": b.pos3,
							"angle": a_arm,
							"radius": 1.35,
							"ang_vel": 3.1,
							"rad_vel": 4.5,
							"base_y": orig9.y,
							"y_osc": 0.35,
							"climb_vel": climb9,
						}
						b.fire_orb(actions, orig9 + Vector3(cos(a_arm) * 1.35, 0.0, sin(a_arm) * 1.35), Vector3.ZERO, b.dmg(0.86), sec if arm != 1 else col, 1.15, kin9, 2.9)
					_sfx(audio, "magic", 0.12, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
					b.emit_slam_3d(actions, b.muzzle_3d(), 4.0, b.dmg(0.92))
					_burst(vfx, b.pos3 + Vector3(0.0, 0.9, 0.0), sec, 14, 7.0, true)
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 10.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # ĐÁ NGẦM PHẢN CHẤN
			var dir10: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(dir10)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.08 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 11.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var k10: int = 7 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.13 * pc
					var spread10: float = (float(k10) - 3.0) * 0.21
					var orig10: Vector3 = b.muzzle_3d()
					var spd10: float = 11.8 + float(k10 % 3) * 1.6
					var v10: Vector3
					if b.is_target_airborne(focus_pos, world_map):
						v10 = b.aim_vel(orig10, focus_pos, spd10 + 2.5, 0.85, 0.16).rotated(Vector3.UP, spread10)
					else:
						var launch_dir: Vector3 = dir10.rotated(Vector3.UP, spread10)
						v10 = Vector3(launch_dir.x * spd10, 9.2 + float(k10 % 2) * 2.2, launch_dir.z * spd10)
					var kin10: Dictionary = {"mode": "gravity_bounce", "grav": 23.0, "bounces": 3, "restitution": 0.78, "splash_count": 4 if ph >= 2 else 3, "splash_speed": 10.8, "spherical_3d": true}
					b.fire_orb(actions, orig10, v10, b.dmg(0.92), Color("#9074ff") if k10 % 2 == 0 else col, 1.42, kin10, 3.2)
					_sfx(audio, "block_break", 0.12, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # SONG XÀ GIAO ĐẤU
			_ensure_pts(b, 2, focus_pos)
			var left_p: Vector3 = b.skill_pts[0]
			var right_p: Vector3 = b.skill_pts[1]
			if b.sub_stage == 0:
				b.skill_col = 8
				b.air_height = lerpf(b.air_height, -1.2, minf(1.0, delta * 14.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.65 * pc
					b.sub_step = 0
					b.pos3 = right_p
					if b.is_target_airborne(focus_pos, world_map):
						b.spawn_tall_sigil(vfx, world_map, left_p, 2.7, 0.60 * pc, Color("#b270ff"), b.dmg(0.85), 8.2)
						b.spawn_tall_sigil(vfx, world_map, right_p, 3.1, 0.65 * pc, col, b.dmg(0.95), 8.2)
					else:
						b.spawn_sigil(vfx, world_map, left_p, 2.7, 0.60 * pc, Color("#b270ff"), b.dmg(0.85), true)
						b.spawn_sigil(vfx, world_map, right_p, 3.1, 0.65 * pc, col, b.dmg(0.95), true)
					if vfx != null:
						vfx.spawn_burst(left_p + Vector3(0.0, 0.9, 0.0), Color("#b270ff"), 14, 6.5, true)
			elif b.sub_stage == 1:
				b.air_height = -1.2
				if b.sub_step == 0 and b.state_timer <= 0.28 * pc:
					b.sub_step = 1
					if vfx != null and b._albedo_sheet != null:
						vfx.spawn_boss_afterimage(b._albedo_sheet, 12, 24, 9, 0, left_p + Vector3(0.0, 0.6, 0.0), float(b.quad_y_base), b.quad_size, float(b.last_cam_yaw), Color("#b270ff"), 0.55, Vector3(0.95, 1.25, 1.0), float(b.last_cam_tilt_x))
					var left_orig: Vector3 = left_p + Vector3(0.0, float(b.quad_y_base), 0.0)
					var v_left: Vector3 = b.aim_vel(left_orig, focus_pos, 14.5, 0.85, 0.0)
					for k_l in range(-2, 3):
						b.fire_orb(actions, left_orig, v_left.rotated(Vector3.UP, float(k_l) * 0.20), b.dmg(0.82), Color("#b270ff"), 1.15, {}, 2.4)
					_sfx(audio, "magic", 0.08, -3.5)
				if b.state_timer <= 0.0:
					var air11: bool = b.is_target_airborne(focus_pos, world_map)
					var peak11: float = clampf(b.target_alt(focus_pos, world_map) + 0.8, 2.5, 6.8) if air11 else 2.2
					_set_floats(b, [peak11, 1.0 if air11 else 0.0])
					b.sub_stage = 2
					b.sub_step = 0
					b.air_height = 2.1
					b.state_timer = 0.54 * pc
					b.desired_scale = Vector3(0.88, 1.28, 1.0)
					var d_r: Vector3 = _flat_dir(right_p, focus_pos)
					b.face_toward(d_r)
					b.emit_slam(actions, right_p, 4.0, b.dmg(1.06), 1.9)
					if vfx != null:
						vfx.add_trauma(0.54)
						vfx.spawn_shockwave_ring(right_p, 9.5, col, 11.8, false)
					_burst(vfx, right_p + Vector3(0.0, 1.3, 0.0), col, 16, 8.0, true)
					_sfx(audio, "boss_explode", 0.08, -2.5)
					var right_orig: Vector3 = right_p + Vector3(0.0, float(b.quad_y_base) + 0.5, 0.0)
					var v_right: Vector3 = b.aim_vel(right_orig, focus_pos, 16.5, 0.85, 0.0)
					for k_r in range(-3, 4):
						b.fire_wave(actions, right_orig, v_right.rotated(Vector3.UP, float(k_r) * 0.16), b.dmg(0.92), col, 1.22, {"mode": "accel_lance", "accel": 20.0, "max_speed": 26.0}, 2.4)
			elif b.sub_stage == 2:
				b.skill_col = _attack_col(b, 12.0)
				_ensure_floats(b, 2, 2.2)
				var peak_s11: float = float(b.skill_floats[0])
				var air_s11: bool = float(b.skill_floats[1]) > 0.5
				b.air_height = lerpf(float(b.air_height), peak_s11, minf(1.0, delta * 12.0))
				if air_s11:
					var d_sky11: Vector3 = _flat_dir(b.pos3, focus_pos)
					b.face_toward(d_sky11)
					b.pos3 = b.clamp_arena(b.pos3 + d_sky11 * 5.8 * delta, 2.8)
				_trail(b, delta, vfx, col, 0.07, 0.25)
				if air_s11 and b.sub_step == 0 and (float(b.air_height) >= peak_s11 * 0.72 or b.state_timer <= 0.24 * pc):
					b.sub_step = 1
					var mid11: Vector3 = b.muzzle_3d()
					b.emit_slam_3d(actions, mid11, 4.5, b.dmg(1.08))
					if vfx != null:
						vfx.add_trauma(0.45)
						vfx.spawn_shockwave_ring(mid11, 9.0, col, 11.8, true)
					_burst(vfx, mid11, col, 14, 7.6, true)
					b.fire_radial_3d(actions, mid11, focus_pos, 6 + ph, 14.5, b.dmg(0.88), col, 1.18, {}, 2.3, true, 0.25)
					_sfx(audio, "mine_hit", 0.10, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.36 * pc
			else:
				b.skill_col = _attack_col(b, 10.0)
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		_: # 12: VÒNG LẶP VÔ TẬN OUROBOROS
			_ensure_pts(b, 2, focus_pos)
			_ensure_floats(b, 3, 6.2)
			var ctr12: Vector3 = b.skill_pts[0]
			var rad12: float = float(b.skill_floats[1])
			if b.sub_stage == 0:
				b.skill_col = 8
				b.spawn_sigil(vfx, world_map, ctr12, 3.8, 0.44 * pc, sec, 0, false)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.40 * pc
					b.sub_step = 10
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 15.0)
				var u12: float = clampf(1.0 - b.state_timer / maxf(0.1, 1.40 * pc), 0.0, 1.0)
				var a12: float = float(b.skill_floats[0]) + u12 * TAU * 1.35
				var p12: Vector3 = b.clamp_arena(ctr12 + Vector3(cos(a12) * rad12, 0.0, sin(a12) * rad12), 2.8)
				b.pos3 = p12
				b.air_height = 0.4 + 0.5 * sin(u12 * TAU * 2.0)
				b.face_toward(Vector3(-sin(a12), 0.0, cos(a12)))
				b.emit_pull_push_3d(actions, ctr12 + Vector3(0.0, 0.85, 0.0), 17.5, 8.2, 1.0)
				_trail(b, delta, vfx, sec, 0.06, 0.28)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.13 * pc
					var orig12: Vector3 = b.muzzle_3d()
					var in12: Vector3 = b.aim_vel(orig12, ctr12, 7.2, 0.85, 0.0)
					if b.sub_step % 2 == 0:
						b.fire_orb(actions, orig12, in12, b.dmg(0.92), sec, 1.2, {"mode": "halt_and_snipe", "halt_at": 0.22, "fire_at": 0.72, "snipe_speed": 25.0}, 2.7)
					else:
						b.fire_wave(actions, orig12, b.aim_vel(orig12, focus_pos, 9.6, 0.85, 0.0), b.dmg(0.92), col, 1.2, {"mode": "accel_lance", "accel": 24.0, "max_speed": 28.0}, 2.4)
					_sfx(audio, "magic", 0.12, -4.5)
				if b.state_timer <= 0.0:
					var air12: bool = b.is_target_airborne(focus_pos, world_map)
					var peak12: float = clampf(b.target_alt(focus_pos, world_map) + 0.8, 2.5, 6.8) if air12 else 6.2
					b.skill_floats[2] = peak12
					b.sub_stage = 2
					b.sub_step = 0
					b.target_pos = focus_pos
					b.state_timer = 0.68 * pc
					b.spawn_tall_sigil(vfx, world_map, b.target_pos, 4.6, 0.68 * pc, sec, b.dmg(1.15), 9.0)
					if air12:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 4.0, 0.68 * pc, sec, b.dmg(1.10))
					_sfx(audio, "boss_roar", 0.04, -2.5)
			elif b.sub_stage == 2:
				b.skill_col = 9
				var peak_s12: float = float(b.skill_floats[2])
				b.air_height = lerpf(float(b.air_height), peak_s12, minf(1.0, delta * 9.5))
				b.pos3 = b.pos3.lerp(b.target_pos, minf(1.0, delta * 7.5))
				b.desired_scale = Vector3(0.84, 1.30, 1.0)
				_trail(b, delta, vfx, col, 0.08, 0.26)
				if b.sub_step == 0 and b.state_timer <= 0.30 * pc:
					b.sub_step = 1
					var apex12: Vector3 = b.muzzle_3d()
					b.emit_slam_3d(actions, apex12, 4.8, b.dmg(1.12))
					if vfx != null:
						vfx.spawn_shockwave_ring(apex12, 10.5, sec, 12.2, true)
					_burst(vfx, apex12, sec, 16, 8.2, true)
					b.fire_radial_3d(actions, apex12, focus_pos, 8 + ph, 14.0, b.dmg(0.88), sec, 1.18, {}, 2.4, true, 0.2)
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					b.air_height = 0.0
					b.desired_scale = Vector3(1.32, 0.70, 1.0)
					b.state_timer = 0.56 * pc
					var slam_p: Vector3 = Vector3(b.pos3.x, _gy(world_map, b.pos3), b.pos3.z)
					b.emit_slam(actions, slam_p, 5.4, b.dmg(1.30), 2.3)
					b.emit_slam_3d(actions, slam_p + Vector3(0.0, 1.5, 0.0), 5.0, b.dmg(1.15))
					if vfx != null:
						vfx.trigger_hitstop(55)
						vfx.add_trauma(0.85)
						vfx.spawn_shockwave_ring(slam_p, 16.5, sec, 13.8, false)
					_burst(vfx, slam_p + Vector3(0.0, 1.5, 0.0), sec, 22, 9.5, true)
					_sfx(audio, "boss_explode", 0.04, -1.5)
					var climb12: float = clampf(b.target_alt(focus_pos, world_map) * 0.65, 0.5, 3.4)
					for arm12 in range(12):
						var aa: float = float(arm12) * TAU / 12.0
						var kin_u: Dictionary = {"mode": "spiral_expand", "center": slam_p, "angle": aa, "radius": 1.6, "ang_vel": 2.6, "rad_vel": 5.2, "base_y": slam_p.y + 1.0, "y_osc": 0.3, "climb_vel": climb12}
						b.fire_orb(actions, slam_p + Vector3(cos(aa) * 1.6, 1.0, sin(aa) * 1.6), Vector3.ZERO, b.dmg(0.95), sec if arm12 % 2 == 0 else col, 1.22, kin_u, 2.7)
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()


# ==============================================================================
# BOSS S7: VULCANUS (boss_s7_magma_bastion_vulcan) — 12 HANDCRAFTED SKILLS
# ==============================================================================

static func _start_s7(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var pos: Vector3 = b.pos3
	var col: Color = b.pcol()
	var sec: Color = b.secondary_color
	var dir: Vector3 = _flat_dir(pos, focus_pos)
	b.skill_col = 8
	b.desired_scale = Vector3(1.20, 0.78, 1.0)

	match sk:
		1: # SONG CHÙY ĐẬP ĐE
			b.sub_step = 0
			b.state_timer = 0.36 * pc
			_burst(vfx, pos + Vector3(0.0, 1.4, 0.0), col, 12, 5.8, true)
			_sfx(audio, "boss_roar", 0.06, -3.5)
		2: # NÚI LỬA ĐÔI PHUN TRÀO
			b.guard_dmg_mult = 0.78
			b.desired_scale = Vector3(1.28, 0.72, 1.0)
			b.sub_step = 10
			b.state_timer = 0.42 * pc
			_burst(vfx, pos + Vector3(0.0, 2.2, 0.0), col, 16, 6.4, true)
			_sfx(audio, "boss_roar", 0.04, -3.0)
		3: # LÒ LUYỆN PHUN LỬA
			var a_mid: float = atan2(dir.z, dir.x)
			_set_floats(b, [a_mid - deg_to_rad(60.0), a_mid + deg_to_rad(60.0)])
			b.state_timer = 0.48 * pc
			var orig3_s: Vector3 = b.muzzle_3d()
			var y_tgt3: float = maxf(pos.y + 1.2, focus_pos.y + 0.85)
			for a_edge in [a_mid - deg_to_rad(60.0), a_mid, a_mid + deg_to_rad(60.0)]:
				var edge_p: Vector3 = b.clamp_arena(pos + Vector3(cos(a_edge) * 14.0, 0.0, sin(a_edge) * 14.0), 2.5)
				edge_p.y = y_tgt3
				b.spawn_beam(vfx, orig3_s, edge_p, 1.4, 0.48 * pc, sec, 0)
			_sfx(audio, "boss_roar", 0.05, -3.0)
		4: # TẢNG ĐÁ NÓNG CHẢY NỨT VỠ
			b.sub_step = 3
			b.state_timer = 0.38 * pc
			_burst(vfx, pos + Vector3(0.0, 1.6, 0.0), col, 12, 5.4, false)
			_sfx(audio, "mine_hit", 0.10, -3.5)
		5: # XÍCH SẮT KÉO ĐẬP
			b.state_timer = 0.42 * pc
			var orig5_s: Vector3 = b.muzzle_3d()
			var end5: Vector3 = _beam_target_3d(orig5_s, b.clamp_arena(focus_pos + Vector3(0.0, 0.85, 0.0), 2.2), 3.0)
			b.spawn_beam(vfx, orig5_s, end5, 1.25, 0.42 * pc, sec, 0)
			_sfx(audio, "swing", 0.08, -3.5)
		6: # ĐẬP NỨT MẠCH DUNG NHAM
			b.custom_air_override = true
			b.desired_scale = Vector3(1.10, 1.18, 1.0)
			_set_pts(b, [pos])
			_set_floats(b, [atan2(dir.z, dir.x)])
			b.state_timer = 0.42 * pc
			_burst(vfx, pos + Vector3(0.0, 1.6, 0.0), col, 14, 6.2, true)
			_sfx(audio, "boss_roar", 0.05, -3.0)
		7: # CÚ NHẢY THIÊN THẠCH BAZAN
			b.custom_air_override = true
			_set_pts(b, [pos, b.clamp_arena(focus_pos, 3.0)])
			b.state_timer = 0.36 * pc
			b.spawn_sigil(vfx, null, b.skill_pts[1], 4.5, 1.24 * pc, col, 0, false)
			_sfx(audio, "boss_roar", 0.05, -3.0)
		8: # TƯỜNG LÒ RÈN SẮT NUNG
			_set_pts(b, [focus_pos])
			_set_floats(b, [float(randi() % 7)])
			b.state_timer = 0.40 * pc
			_burst(vfx, pos + Vector3(0.0, 1.5, 0.0), sec, 12, 5.8, true)
			_sfx(audio, "mine_hit", 0.06, -3.0)
		9: # BÁNH XE BÚA NGHIỀN
			_set_floats(b, [atan2(dir.z, dir.x)])
			b.state_timer = 0.38 * pc
			_burst(vfx, pos + Vector3(0.0, 1.4, 0.0), col, 14, 6.8, true)
			_sfx(audio, "boss_roar", 0.08, -3.5)
		10: # MƯA XỈ VÀNG NÓNG CHẢY
			b.custom_air_override = true
			b.sub_step = 4
			b.state_timer = 0.38 * pc
			_burst(vfx, pos + Vector3(0.0, 2.4, 0.0), sec, 14, 6.6, true)
			_sfx(audio, "mine_hit", 0.14, -3.0)
		11: # ÁP SUẤT ĐỊA NHIỆT
			_set_pts(b, [focus_pos])
			b.state_timer = 0.42 * pc
			_burst(vfx, pos + Vector3(0.0, 1.3, 0.0), col, 14, 6.5, true)
			_sfx(audio, "boss_roar", 0.05, -3.0)
		_: # 12: ĐẠI PHUN TRÀO HỎA DIỆM SƠN
			_set_pts(b, [pos, focus_pos])
			_set_floats(b, [atan2(dir.z, dir.x)])
			b.custom_air_override = true
			b.state_timer = 0.46 * pc
			if vfx != null:
				vfx.add_trauma(0.55)
				vfx.spawn_transformation_vfx(pos, b.primary_color, sec, 1.50)
			_sfx(audio, "boss_roar", 0.04, -2.0)


static func _step_s7(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var pc: float = b.pace()
	var col: Color = b.pcol()
	var sec: Color = b.secondary_color
	var pri: Color = b.primary_color
	var ph: int = int(b.phase)
	b.state_timer -= delta
	b.step_cd -= delta

	match sk:
		1: # SONG CHÙY ĐẬP ĐE
			var d1: Vector3 = _flat_dir(b.pos3, focus_pos)
			var perp1: Vector3 = _perp_xz(d1)
			b.face_toward(d1)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.pos3 = b.clamp_arena(b.pos3 + d1 * 4.5 * delta, 2.8)
				if b.state_timer <= 0.0:
					if b.sub_step == 0:
						b.sub_step = 1
						b.state_timer = 0.34 * pc
						b.desired_scale = Vector3(1.24, 0.78, 1.0)
						var sm_l: Vector3 = b.clamp_arena(b.pos3 - perp1 * 1.1 + d1 * 1.4, 2.5)
						b.emit_slam(actions, sm_l, 3.6, b.dmg(0.86), 1.4)
						if vfx != null:
							vfx.spawn_shockwave_ring(sm_l, 8.5, pri, 10.5, false)
						var v_l1: Vector3 = b.aim_vel(sm_l + Vector3(0.0, 1.1, 0.0), focus_pos, 12.5, 0.85, 0.0)
						for i1 in range(-2, 3):
							b.fire_orb(actions, sm_l + Vector3(0.0, 1.1, 0.0), v_l1.rotated(Vector3.UP, float(i1) * 0.24), b.dmg(0.80), pri, 1.15, {}, 2.2)
						_sfx(audio, "mine_hit", 0.08, -2.5)
					elif b.sub_step == 1:
						b.sub_step = 2
						b.state_timer = 0.40 * pc
						b.desired_scale = Vector3(1.26, 0.76, 1.0)
						var sm_r: Vector3 = b.clamp_arena(b.pos3 + perp1 * 1.1 + d1 * 1.4, 2.5)
						b.emit_slam(actions, sm_r, 4.0, b.dmg(0.95), 1.45)
						if vfx != null:
							vfx.spawn_shockwave_ring(sm_r, 10.5, sec, 11.5, false)
						var v_r1: Vector3 = b.aim_vel(sm_r + Vector3(0.0, 1.15, 0.0), focus_pos, 13.5, 0.85, 0.0)
						for i2 in range(-3, 4):
							b.fire_orb(actions, sm_r + Vector3(0.0, 1.15, 0.0), v_r1.rotated(Vector3.UP, float(i2) * 0.20), b.dmg(0.85), sec, 1.18, {}, 2.3)
						_sfx(audio, "mine_hit", 0.06, -2.0)
					else:
						b.sub_stage = 1
						b.custom_air_override = true
						b.air_height = 0.0
						b.state_timer = 0.44 * pc
						b.desired_scale = Vector3(1.34, 0.68, 1.0)
						b.emit_slam(actions, b.pos3, 5.0, b.dmg(1.20), 1.7)
						b.emit_slam_3d(actions, b.muzzle_3d(), 4.8, b.dmg(1.05))
						if vfx != null:
							vfx.add_trauma(0.66)
							vfx.trigger_hitstop(42)
							vfx.spawn_shockwave_ring(b.pos3, 14.5, sec, 13.0, false)
						_burst(vfx, b.pos3 + Vector3(0.0, 1.2, 0.0), sec, 18, 8.2, true)
						b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 10 + ph * 2, 12.2, b.dmg(0.88), pri, 1.20, {}, 2.4, false)
						_sfx(audio, "boss_explode", 0.06, -2.0)
			else:
				b.skill_col = _attack_col(b, 10.0)
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # NÚI LỬA ĐÔI PHUN TRÀO
			var dir2: Vector3 = _flat_dir(b.pos3, focus_pos)
			var perp2: Vector3 = _perp_xz(dir2)
			b.face_toward(dir2)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.35 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 11.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx2: int = 10 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.12 * pc
					var side2: float = -1.25 if (idx2 % 2 == 0) else 1.25
					var orig2: Vector3 = b.muzzle_3d(1.05) + perp2 * side2
					var a_ring: float = float(idx2) * TAU / 10.0 + float(b.spiral_angle)
					var rad2: float = 2.0 + float(idx2 % 3) * 2.4
					var tgt2: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(a_ring) * rad2, 0.0, sin(a_ring) * rad2), 2.5)
					tgt2.y = _gy(world_map, tgt2)
					var bv2: Vector3 = _ballistic_vel(orig2, tgt2, 14.5 + float(idx2 % 2) * 2.0, 16.0)
					b.fire_orb(actions, orig2, bv2, b.dmg(0.92), pri if idx2 % 2 == 0 else sec, 1.32, {"mode": "rain_plunge", "grav": 16.0, "splash_count": 4, "splash_speed": 10.8, "spherical_3d": true}, 3.2)
					if idx2 % 2 == 1:
						var flak_v2: Vector3 = b.aim_vel(orig2, focus_pos, 15.0, 0.85, 0.05)
						b.fire_orb(actions, orig2, flak_v2, b.dmg(0.90), sec, 1.38, {"mode": "split_cluster", "split_at": 0.42, "grav": 5.5, "count": 5, "child_speed": 11.5, "spherical_3d": true, "child_kin": {}}, 2.0)
					if idx2 == 1 or idx2 == 6:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.1, 0.72 * pc, sec, b.dmg(0.98))
					if idx2 % 2 == 0:
						if b.is_target_airborne(focus_pos, world_map):
							b.spawn_tall_sigil(vfx, world_map, tgt2, 2.0, 0.85 * pc, pri, 0, 8.5)
						else:
							b.spawn_sigil(vfx, world_map, tgt2, 2.0, 0.85 * pc, pri, 0, false)
					_burst(vfx, orig2, sec, 5, 4.5, true)
					_sfx(audio, "boss_explode", 0.14, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.guard_dmg_mult = 1.0
					b.state_timer = 0.40 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # LÒ LUYỆN PHUN LỬA
			_ensure_floats(b, 2, 0.0)
			var a_start: float = float(b.skill_floats[0])
			var a_end: float = float(b.skill_floats[1])
			if b.sub_stage == 0:
				b.skill_col = 8
				b.face_toward(Vector3(cos(a_start), 0.0, sin(a_start)))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.15 * pc
					b.step_cd = 0.0
					_sfx(audio, "boss_explode", 0.06, -2.5)
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 14.0)
				var u3: float = clampf(1.0 - b.state_timer / maxf(0.1, 1.15 * pc), 0.0, 1.0)
				var ang3: float = lerpf(a_start, a_end, u3)
				var d3: Vector3 = Vector3(cos(ang3), 0.0, sin(ang3))
				b.face_toward(d3)
				if b.step_cd <= 0.0:
					b.step_cd = 0.075
					var orig3: Vector3 = b.muzzle_3d()
					var beam_end: Vector3 = b.clamp_arena(b.pos3 + d3 * 16.5, 2.0)
					beam_end.y = maxf(b.pos3.y + 1.1, focus_pos.y + 0.85)
					b.spawn_beam(vfx, orig3 + d3 * 0.6, beam_end, 2.1, 0.14, sec if int(u3 * 10.0) % 2 == 0 else pri, b.dmg(0.90))
					var h_dist3: float = maxf(3.0, Vector2(focus_pos.x - orig3.x, focus_pos.z - orig3.z).length())
					var pitch3: float = clampf(atan2((focus_pos.y + 0.85) - orig3.y, h_dist3), -0.45, 0.88)
					var cp3: float = cos(pitch3)
					var vel3_e: Vector3 = Vector3(d3.x * cp3, sin(pitch3), d3.z * cp3) * 13.5
					b.fire_orb(actions, orig3 + d3 * 1.1, vel3_e, b.dmg(0.76), sec, 1.05, {"mode": "accel_lance", "accel": 20.0, "max_speed": 26.0}, 2.0)
					_sfx(audio, "magic", 0.14, -5.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # TẢNG ĐÁ NÓNG CHẢY NỨT VỠ
			var dir4: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(dir4)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.96 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 10.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx4: int = 3 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.30 * pc
					var fan4: float = (float(idx4) - 1.0) * 0.28
					var orig4: Vector3 = b.muzzle_3d(0.25)
					var air_t4: bool = b.is_target_airborne(focus_pos, world_map)
					var vel4: Vector3 = b.aim_vel(orig4, focus_pos, 14.5, 0.85, 0.10 if air_t4 else 0.18).rotated(Vector3.UP, fan4)
					var kin4: Dictionary = {
						"mode": "split_cluster",
						"split_at": 0.48 if air_t4 else 0.56,
						"grav": 5.5 if air_t4 else 10.5,
						"count": 6,
						"child_speed": 11.4,
						"spherical_3d": true,
						"child_kin": {"mode": "gravity_bounce", "grav": 20.0, "bounces": 2, "restitution": 0.78, "launch_vy": 6.4, "spherical_3d": true, "lifetime": 2.4},
					}
					b.fire_orb(actions, orig4, vel4, b.dmg(1.0), pri, 1.65, kin4, 2.2)
					if idx4 == 1 or idx4 == 2:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.0, 0.64 * pc, pri, b.dmg(0.95))
					_sfx(audio, "block_break", 0.08, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # XÍCH SẮT KÉO ĐẬP
			var d5: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(d5)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.76 * pc
					b.step_cd = 0.0
					var chain_o5: Vector3 = b.muzzle_3d()
					var chain_t5: Vector3 = _beam_target_3d(chain_o5, b.clamp_arena(focus_pos + Vector3(0.0, 0.85, 0.0), 2.2), 3.0)
					b.spawn_beam(vfx, chain_o5, chain_t5, 1.45, 0.36 * pc, sec, b.dmg(0.55))
					_sfx(audio, "swing", 0.08, -3.0)
			elif b.sub_stage == 1:
				b.skill_col = 9
				b.emit_pull_push_3d(actions, b.muzzle_3d(), 18.5, 13.5, 1.2)
				if b.step_cd <= 0.0:
					b.step_cd = 0.16
					var pull_dir5: Vector3 = ((focus_pos + Vector3(0.0, 0.85, 0.0)) - b.muzzle_3d()).normalized()
					_burst(vfx, b.muzzle_3d() + pull_dir5 * 2.2, sec, 5, 4.5, true)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.24 * pc
					b.desired_scale = Vector3(1.24, 0.76, 1.0)
			elif b.sub_stage == 2:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.42 * pc
					b.desired_scale = Vector3(0.92, 1.24, 1.0)
					b.emit_slam(actions, b.pos3, 4.8, b.dmg(1.25), 2.2)
					b.emit_slam_3d(actions, b.muzzle_3d(), 4.5, b.dmg(1.10))
					if vfx != null:
						vfx.add_trauma(0.65)
						vfx.trigger_hitstop(42)
						vfx.spawn_shockwave_ring(b.pos3, 12.0, pri, 12.5, false)
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 8, 9.6, b.dmg(0.85), sec, 1.20, {"mode": "gravity_bounce", "grav": 22.0, "bounces": 2, "restitution": 0.74, "spherical_3d": true}, 2.4, false, 0.0)
					_sfx(audio, "boss_explode", 0.06, -2.0)
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # ĐẬP NỨT MẠCH DUNG NHAM
			_ensure_pts(b, 1, b.pos3)
			_ensure_floats(b, 1, b.spiral_angle)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.air_height = lerpf(b.air_height, 1.4, minf(1.0, delta * 9.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.air_height = 0.0
					b.desired_scale = Vector3(1.30, 0.72, 1.0)
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.96 * pc
					b.skill_pts[0] = b.pos3
					b.emit_slam(actions, b.pos3, 4.2, b.dmg(1.0), 1.5)
					if vfx != null:
						vfx.add_trauma(0.60)
					_sfx(audio, "boss_explode", 0.08, -2.5)
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 10.0)
				var orig6: Vector3 = b.skill_pts[0]
				var base_a6: float = float(b.skill_floats[0])
				if b.step_cd <= 0.0 and b.sub_step < 5:
					var dist6: float = 3.6 + float(b.sub_step) * 3.1
					var air6: bool = b.is_target_airborne(focus_pos, world_map)
					for br in [-0.52, 0.0, 0.52]:
						var ab: float = base_a6 + br
						var spot6: Vector3 = b.clamp_arena(orig6 + Vector3(cos(ab) * dist6, 0.0, sin(ab) * dist6), 2.5)
						if br == 0.0 or air6:
							b.spawn_tall_sigil(vfx, world_map, spot6, 2.05, 0.58 * pc, pri if br == 0.0 else sec, b.dmg(0.95), 8.5)
						else:
							b.spawn_sigil(vfx, world_map, spot6, 2.05, 0.58 * pc, sec, b.dmg(0.95), true)
					_sfx(audio, "mine_hit", 0.10, -4.0)
					b.sub_step += 1
					b.step_cd = 0.16 * pc
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # CÚ NHẢY THIÊN THẠCH BAZAN
			_ensure_pts(b, 2, focus_pos)
			var p_from: Vector3 = b.skill_pts[0]
			var p_to: Vector3 = b.skill_pts[1]
			b.face_toward(_flat_dir(p_from, p_to))
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.28, 0.70, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.88 * pc
					_burst(vfx, b.pos3 + Vector3(0.0, 0.8, 0.0), pri, 14, 7.5, true)
					_sfx(audio, "jump", 0.06, -3.0)
			elif b.sub_stage == 1:
				b.skill_col = 10
				var u7: float = clampf(1.0 - b.state_timer / maxf(0.1, 0.88 * pc), 0.0, 1.0)
				b.pos3 = p_from.lerp(p_to, u7)
				var apex7: float = maxf(5.6, clampf(b.target_alt(focus_pos, world_map) + 0.6, 5.6, 6.8)) if b.is_target_airborne(focus_pos, world_map) else 5.6
				b.air_height = sin(u7 * PI) * apex7
				b.desired_scale = Vector3(0.88, 1.24, 1.0)
				_trail(b, delta, vfx, pri, 0.07, 0.28)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.pos3 = p_to
					b.air_height = 0.0
					b.desired_scale = Vector3(1.36, 0.66, 1.0)
					b.state_timer = 0.48 * pc
					var land_p: Vector3 = Vector3(p_to.x, _gy(world_map, p_to), p_to.z)
					b.emit_slam(actions, land_p, 5.2, b.dmg(1.25), 2.1)
					b.emit_slam_3d(actions, b.muzzle_3d(), 4.8, b.dmg(1.05))
					if vfx != null:
						vfx.trigger_hitstop(52)
						vfx.add_trauma(0.82)
						vfx.spawn_shockwave_ring(land_p, 14.8, pri, 13.2, false)
					_burst(vfx, land_p + Vector3(0.0, 1.2, 0.0), sec, 20, 9.0, true)
					var rise7: float = 1.6 if b.is_target_airborne(focus_pos, world_map) else 0.0
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 8, 8.2, b.dmg(0.88), sec, 1.24, {"mode": "lingering_mine", "rise_speed": rise7, "burst_count": 4, "burst_speed": 10.8, "spherical_3d": true}, 2.3, false)
					_sfx(audio, "boss_explode", 0.04, -1.5)
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # TƯỜNG LÒ RÈN SẮT NUNG
			_ensure_pts(b, 1, focus_pos)
			_ensure_floats(b, 1, 3.0)
			var dir8: Vector3 = _flat_dir(b.pos3, focus_pos)
			var perp8: Vector3 = _perp_xz(dir8)
			b.face_toward(dir8)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.45 * pc
					var gap_idx: int = clampi(int(b.skill_floats[0]), 0, 6)
					var wall_c: Vector3 = b.pos3 + dir8 * 2.8
					var air8: bool = b.is_target_airborne(focus_pos, world_map)
					var rise8: float = clampf(b.target_alt(focus_pos, world_map) * 0.45, 0.5, 1.8) if air8 else 0.0
					for slot in range(7):
						if slot == gap_idx:
							continue
						var lat8: float = (float(slot) - 3.0) * 2.5
						var orig8: Vector3 = b.clamp_arena(wall_c + perp8 * lat8, 2.5)
						orig8.y = _gy(world_map, orig8) + (1.65 if air8 else 1.15)
						var v_w8: Vector3 = b.aim_vel(orig8, focus_pos, 5.8, 0.85, 0.0) if air8 else dir8 * 5.2
						b.fire_orb(actions, orig8, v_w8, b.dmg(0.95), sec if slot % 2 == 0 else pri, 1.48, {"mode": "lingering_mine", "rise_speed": rise8, "burst_count": 5, "burst_speed": 10.8, "spherical_3d": true}, 2.6)
					b.emit_minion(actions, b.pos3 + dir8 * 3.2, "golem")
					_sfx(audio, "boss_roar", 0.06, -2.5)
			else:
				b.skill_col = _attack_col(b, 10.0)
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # BÁNH XE BÚA NGHIỀN
			_ensure_floats(b, 1, 0.0)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.56 * pc
					b.step_cd = 0.0
					b.sub_step = 4
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 16.0)
				var d9: Vector3 = _flat_dir(b.pos3, focus_pos)
				b.pos3 = b.clamp_arena(b.pos3 + d9 * 7.6 * delta, 2.8)
				var spin_a: float = float(b.skill_floats[0]) + delta * 14.0
				b.skill_floats[0] = spin_a
				b.face_toward(Vector3(cos(spin_a), 0.0, sin(spin_a)))
				_trail(b, delta, vfx, pri, 0.08, 0.25)
				if b.step_cd <= 0.0:
					b.step_cd = 0.13 * pc
					var orig_c9: Vector3 = b.muzzle_3d()
					var aim_v9: Vector3 = b.aim_vel(orig_c9, focus_pos, 12.8, 0.85, 0.0)
					for arm9 in [0.0, PI]:
						var ta: float = spin_a + arm9
						var t_dir: Vector3 = Vector3(-sin(ta), 0.0, cos(ta))
						var orig9: Vector3 = orig_c9 + Vector3(cos(ta) * 1.4, 0.0, sin(ta) * 1.4)
						var launch9: Vector3 = Vector3(t_dir.x * 12.5, aim_v9.y, t_dir.z * 12.5)
						b.fire_orb(actions, orig9, launch9, b.dmg(0.84), sec if arm9 > 1.0 else pri, 1.12, {"mode": "accel_lance", "accel": 18.0, "max_speed": 24.0}, 2.2)
					_sfx(audio, "swing", 0.14, -4.5)
				var slam_gate: int = int(floor(b.state_timer / (0.38 * pc)))
				if slam_gate < b.sub_step:
					b.sub_step = slam_gate
					b.emit_slam(actions, b.pos3, 3.6, b.dmg(0.80), 1.4)
					if b.is_target_airborne(focus_pos, world_map):
						b.emit_slam_3d(actions, b.muzzle_3d(), 3.8, b.dmg(0.80))
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # MƯA XỈ VÀNG NÓNG CHẢY
			var d10: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(d10)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.air_height = lerpf(b.air_height, 0.25, minf(1.0, delta * 9.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.24 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.28 * pc
					var orig10: Vector3 = b.muzzle_3d(1.65)
					var white_hot: Color = sec.lightened(0.35)
					var v_base10: Vector3 = b.aim_vel(orig10, focus_pos, 12.8, 0.85, 0.0)
					for i10 in range(-2, 3):
						var v_fan: Vector3 = v_base10.rotated(Vector3.UP, float(i10) * 0.22)
						b.fire_orb(actions, orig10, v_fan, b.dmg(0.86), white_hot, 1.08, {"mode": "accel_lance", "accel": 26.0, "max_speed": 29.5}, 2.4)
					var flak_v10: Vector3 = b.aim_vel(orig10, focus_pos, 14.5, 0.85, 0.04)
					b.fire_orb(actions, orig10, flak_v10, b.dmg(0.92), pri, 1.38, {"mode": "split_cluster", "split_at": 0.44, "grav": 4.5, "count": 6, "child_speed": 11.5, "spherical_3d": true, "child_kin": {}}, 2.1)
					if b.sub_step == 3 or b.sub_step == 1:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.2, 0.68 * pc, white_hot, b.dmg(0.98))
					_burst(vfx, orig10, white_hot, 10, 6.5, true)
					_sfx(audio, "mine_hit", 0.16, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # ÁP SUẤT ĐỊA NHIỆT
			_ensure_pts(b, 1, focus_pos)
			var c11: Vector3 = b.skill_pts[0]
			b.face_toward(_flat_dir(b.pos3, c11))
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.84 * pc
					for k11a in range(6):
						var ang11a: float = float(k11a) * TAU / 6.0
						var r11a: float = 5.4 if k11a % 2 == 0 else 2.6
						var sp11a: Vector3 = b.clamp_arena(c11 + Vector3(cos(ang11a) * r11a, 0.0, sin(ang11a) * r11a), 2.5)
						b.spawn_tall_sigil(vfx, world_map, sp11a, 2.40, 0.78 * pc, pri, b.dmg(1.0), 9.8)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.5, 0.78 * pc, pri, b.dmg(1.0))
					_sfx(audio, "mine_hit", 0.08, -3.0)
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 10.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.84 * pc
					for k11b in range(6):
						var ang11b: float = float(k11b) * TAU / 6.0 + PI / 6.0
						var r11b: float = 5.4 if k11b % 2 == 0 else 2.6
						var sp11b: Vector3 = b.clamp_arena(c11 + Vector3(cos(ang11b) * r11b, 0.0, sin(ang11b) * r11b), 2.5)
						b.spawn_tall_sigil(vfx, world_map, sp11b, 2.40, 0.78 * pc, sec, b.dmg(1.05), 9.8)
					b.emit_slam_3d(actions, b.muzzle_3d(), 5.8, b.dmg(1.0))
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.7, 0.78 * pc, sec, b.dmg(1.05))
					if vfx != null:
						vfx.add_trauma(0.50)
						vfx.spawn_shockwave_ring(b.muzzle_3d(), 12.5, sec, 12.0, true)
					_sfx(audio, "mine_hit", 0.10, -3.0)
			elif b.sub_stage == 2:
				b.skill_col = _attack_col(b, 12.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.36 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		_: # 12: ĐẠI PHUN TRÀO HỎA DIỆM SƠN
			_ensure_floats(b, 1, 0.0)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.35 * pc
					b.sub_step = 10
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 14.0)
				var u12: float = clampf(1.0 - b.state_timer / maxf(0.1, 1.35 * pc), 0.0, 1.0)
				var sweep_a: float = float(b.skill_floats[0]) + u12 * TAU
				var beam_d: Vector3 = Vector3(cos(sweep_a), 0.0, sin(sweep_a))
				b.face_toward(beam_d)
				if b.step_cd <= 0.0:
					b.step_cd = 0.075
					var orig_b12: Vector3 = b.muzzle_3d(0.6)
					var end_b12: Vector3 = b.clamp_arena(b.pos3 + beam_d * 17.0, 2.0)
					end_b12.y = maxf(b.pos3.y + 1.1, focus_pos.y + 0.85)
					b.spawn_beam(vfx, orig_b12 + beam_d * 0.6, end_b12, 2.2, 0.14, sec, b.dmg(0.95))
				var mortar_gate: int = int(floor(b.state_timer / (0.13 * pc)))
				if mortar_gate < b.sub_step:
					b.sub_step = mortar_gate
					var ma: float = float(mortar_gate) * TAU / 10.0 + u12 * 1.8
					var mr: float = 3.0 + float(mortar_gate % 3) * 2.5
					var tgt12: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(ma) * mr, 0.0, sin(ma) * mr), 2.5)
					tgt12.y = _gy(world_map, tgt12)
					var orig12: Vector3 = b.muzzle_3d(1.35)
					var bv12: Vector3 = _ballistic_vel(orig12, tgt12, 15.0, 16.0)
					b.fire_orb(actions, orig12, bv12, b.dmg(0.92), pri, 1.35, {"mode": "rain_plunge", "grav": 16.0, "splash_count": 4, "splash_speed": 11.2, "spherical_3d": true}, 3.2)
					if mortar_gate % 3 == 0:
						b.spawn_tall_sigil(vfx, world_map, tgt12, 2.25, 0.72 * pc, pri, b.dmg(0.95), 9.8)
					if mortar_gate == 7 or mortar_gate == 3:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.5, 0.72 * pc, sec, b.dmg(1.05))
					_sfx(audio, "boss_explode", 0.12, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.sub_step = 3
					b.step_cd = 0.0
					b.state_timer = 1.18 * pc
			elif b.sub_stage == 2:
				b.skill_col = _attack_col(b, 12.0)
				var d_q: Vector3 = _flat_dir(b.pos3, focus_pos)
				b.face_toward(d_q)
				b.pos3 = b.clamp_arena(b.pos3 + d_q * 4.5 * delta, 2.8)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var q_idx: int = 3 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.38 * pc
					var rad_q: float = 4.6 + float(q_idx) * 0.8
					b.emit_slam(actions, b.pos3, rad_q, b.dmg(1.10 + float(q_idx) * 0.10), 1.8)
					b.emit_slam_3d(actions, b.muzzle_3d(), rad_q + 0.8, b.dmg(1.08 + float(q_idx) * 0.08))
					if vfx != null:
						vfx.add_trauma(0.55)
						vfx.spawn_shockwave_ring(b.pos3, 12.0 + float(q_idx) * 2.2, sec if q_idx == 2 else pri, 13.0, false)
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 4 + q_idx * 2, 11.5, b.dmg(0.88), pri, 1.35, {"mode": "split_cluster", "split_at": 0.55, "grav": 8.0, "count": 4, "child_speed": 11.5, "spherical_3d": true, "child_kin": {}}, 2.2, false, float(q_idx) * 0.4)
					if q_idx == 2:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.8, 0.72 * pc, sec, b.dmg(1.12))
						for c_i in range(4):
							var ca: float = float(c_i) * TAU / 4.0 + 0.35
							var c_spot: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(ca) * 4.4, 0.0, sin(ca) * 4.4), 2.5)
							b.spawn_tall_sigil(vfx, world_map, c_spot, 2.2, 0.72 * pc, pri, b.dmg(1.0), 9.8)
					_sfx(audio, "boss_explode", 0.06, -2.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.46 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()


# ==============================================================================
# BOSS S8: CASTOR & POLLUX (boss_s8_chrono_twins_castor_pollux) — 12 SKILLS
# ==============================================================================

static func _start_s8(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var pos: Vector3 = b.pos3
	var pri: Color = b.primary_color
	var sec: Color = b.secondary_color
	var dir: Vector3 = _flat_dir(pos, focus_pos)
	var perp: Vector3 = _perp_xz(dir)
	b.skill_col = 8
	b.custom_air_override = true

	match sk:
		1: # GIAO ĐIỂM SONG THƯƠNG
			var mid3d_1: Vector3 = Vector3(focus_pos.x, maxf(pos.y + 1.4, focus_pos.y + 0.85), focus_pos.z)
			var fa: Vector3 = b.clamp_arena(mid3d_1 + (dir + perp).normalized() * 10.5, 3.0)
			var fb: Vector3 = b.clamp_arena(mid3d_1 + (dir - perp).normalized() * 10.5, 3.0)
			var opp_a: Vector3 = b.clamp_arena(mid3d_1 - (dir + perp).normalized() * 10.5, 3.0)
			var opp_b: Vector3 = b.clamp_arena(mid3d_1 - (dir - perp).normalized() * 10.5, 3.0)
			_set_pts(b, [fa, fb, opp_a, opp_b, mid3d_1])
			b.spawn_afterimage(vfx, pri, 0.36)
			b.pos3 = fa
			b.spawn_beam(vfx, fa, opp_a, 1.9, 0.54 * pc, pri, 0)
			b.spawn_beam(vfx, fb, opp_b, 1.9, 0.54 * pc, sec, 0)
			b.state_timer = 0.54 * pc
			_burst(vfx, fa + Vector3(0.0, 0.6, 0.0), pri, 12, 6.2, true)
			_sfx(audio, "magic", 0.08, -3.5)
		2: # BÁNH RĂNG ĐỊNH GIỜ
			b.sub_step = 12
			b.state_timer = 0.34 * pc
			_burst(vfx, pos + Vector3(0.0, 1.8, 0.0), pri, 12, 6.4, true)
			_sfx(audio, "boss_roar", 0.08, -3.5)
		3: # KIM GIỜ VÀ KIM PHÚT
			var ctr3: Vector3 = b.clamp_arena(pos.lerp(focus_pos, 0.35), 4.0)
			_set_pts(b, [ctr3])
			_set_floats(b, [atan2(dir.z, dir.x), atan2(dir.z, dir.x) + PI])
			b.state_timer = 0.44 * pc
			var b_orig3: Vector3 = b.muzzle_3d()
			var b_end_y3: float = maxf(pos.y + 1.0, focus_pos.y + 0.85)
			var e3_a: Vector3 = b.clamp_arena(ctr3 + dir * 15.5, 2.0)
			e3_a.y = b_end_y3
			var e3_b: Vector3 = b.clamp_arena(ctr3 - dir * 15.5, 2.0)
			e3_b.y = b_end_y3
			b.spawn_beam(vfx, b_orig3, e3_a, 1.4, 0.44 * pc, pri, 0)
			b.spawn_beam(vfx, b_orig3, e3_b, 2.3, 0.44 * pc, sec, 0)
			_sfx(audio, "magic", 0.06, -3.0)
		4: # HOÁN VỊ CỰC TÍNH
			var swap_end: Vector3 = b.clamp_arena(focus_pos + dir * 7.5, 3.0)
			_set_pts(b, [pos, swap_end])
			b.sub_step = 2
			b.state_timer = 0.30 * pc
			_burst(vfx, pos + Vector3(0.0, 1.6, 0.0), sec, 12, 6.2, true)
			_sfx(audio, "magic", 0.12, -3.5)
		5: # VÒNG XOÁY BĂNG HỎA SONG HÀNH
			_set_pts(b, [focus_pos])
			_set_floats(b, [atan2(pos.z - focus_pos.z, pos.x - focus_pos.x), 8.2])
			b.sub_step = 10
			b.state_timer = 0.32 * pc
			_burst(vfx, pos + Vector3(0.0, 1.6, 0.0), pri, 10, 5.8, true)
			_sfx(audio, "boss_roar", 0.10, -4.0)
		6: # MƯỜI HAI ĐIỂM GIỜ ĐỒNG HỒ
			_set_pts(b, [focus_pos])
			b.sub_step = 0
			b.state_timer = 0.36 * pc
			_burst(vfx, pos + Vector3(0.0, 2.0, 0.0), sec, 14, 6.8, true)
			_sfx(audio, "magic", 0.05, -3.0)
		7: # KHIÊN MẶT TRỜI PHẢN QUANG
			b.guard_dmg_mult = 0.50
			b.desired_scale = Vector3(1.22, 1.15, 1.0)
			b.sub_step = 5
			b.state_timer = 0.42 * pc
			b.spawn_beam(vfx, b.muzzle_3d(), _beam_target_3d(b.muzzle_3d(), b.clamp_arena(focus_pos + Vector3(0.0, 0.85, 0.0), 2.2), 3.0), 1.35, 0.42 * pc, sec, 0)
			if vfx != null:
				vfx.spawn_shockwave_ring(b.muzzle_3d(), 7.5, sec, 10.5, true)
			_sfx(audio, "magic", 0.04, -3.0)
		8: # LÔNG VŨ THỜI KHÔNG TRÚ VŨ
			b.sub_step = 10
			b.state_timer = 0.38 * pc
			_burst(vfx, pos + Vector3(0.0, 2.4, 0.0), pri, 14, 7.0, true)
			_sfx(audio, "boss_roar", 0.08, -3.5)
		9: # CON LẮC ĐỊNH MỆNH
			_set_floats(b, [atan2(dir.z, dir.x)])
			b.state_timer = 0.38 * pc
			_burst(vfx, pos + Vector3(0.0, 1.6, 0.0), sec, 12, 6.4, true)
			_sfx(audio, "swing", 0.08, -3.5)
		10: # TUA NGƯỢC TÀN ẢNH
			b.skill_pts.clear()
			b.sub_step = 4
			b.state_timer = 0.28 * pc
			_burst(vfx, pos + Vector3(0.0, 1.6, 0.0), pri, 12, 6.5, true)
			_sfx(audio, "magic", 0.12, -3.5)
		11: # TRƯỜNG TRỌNG LỰC ĐỒNG HỒ CÁT
			_set_pts(b, [focus_pos])
			b.sub_step = 2
			b.state_timer = 0.40 * pc
			_burst(vfx, focus_pos + Vector3(0.0, 1.2, 0.0), sec, 14, 6.8, true)
			_sfx(audio, "boss_roar", 0.06, -3.5)
		_: # 12: BẢN GIAO HƯỞNG TẬN THẾ THỜI KHÔNG
			_set_pts(b, [focus_pos])
			b.sub_step = 0
			b.state_timer = 0.44 * pc
			if vfx != null:
				vfx.add_trauma(0.60)
				vfx.spawn_transformation_vfx(pos, pri, sec, 1.50)
			_sfx(audio, "boss_roar", 0.04, -2.0)


static func _step_s8(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var pc: float = b.pace()
	var pri: Color = b.primary_color
	var sec: Color = b.secondary_color
	var ph: int = int(b.phase)
	b.state_timer -= delta
	b.step_cd -= delta

	match sk:
		1: # GIAO ĐIỂM SONG THƯƠNG
			_ensure_pts(b, 5, focus_pos)
			var fa: Vector3 = b.skill_pts[0]
			var fb: Vector3 = b.skill_pts[1]
			var opp_a: Vector3 = b.skill_pts[2]
			var opp_b: Vector3 = b.skill_pts[3]
			var x_ctr: Vector3 = b.skill_pts[4]
			_s8_track_air(b, delta, focus_pos, world_map, 1.6, 11.0)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, opp_a))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.42 * pc
					var mid_live1: Vector3 = Vector3(focus_pos.x, maxf(_gy(world_map, focus_pos) + 1.4, focus_pos.y + 0.85), focus_pos.z)
					var dir_l1: Vector3 = _flat_dir(b.pos3, mid_live1)
					var perp_l1: Vector3 = _perp_xz(dir_l1)
					fa = b.clamp_arena(mid_live1 + (dir_l1 + perp_l1).normalized() * 10.5, 3.0)
					fb = b.clamp_arena(mid_live1 + (dir_l1 - perp_l1).normalized() * 10.5, 3.0)
					opp_a = b.clamp_arena(mid_live1 - (dir_l1 + perp_l1).normalized() * 10.5, 3.0)
					opp_b = b.clamp_arena(mid_live1 - (dir_l1 - perp_l1).normalized() * 10.5, 3.0)
					x_ctr = mid_live1
					_set_pts(b, [fa, fb, opp_a, opp_b, x_ctr])
					b.pos3 = fa
					b.spawn_beam(vfx, fa, opp_a, 2.0, 0.42 * pc, pri, b.dmg(1.05))
					b.spawn_beam(vfx, fb, opp_b, 2.0, 0.42 * pc, sec, b.dmg(1.05))
					b.fire_wave(actions, fa, b.aim_vel(fa, x_ctr, 14.5, 0.0, 0.0), b.dmg(0.95), pri, 1.32, {"mode": "accel_lance", "accel": 25.0, "max_speed": 28.0}, 2.2)
					b.fire_wave(actions, fb, b.aim_vel(fb, x_ctr, 14.5, 0.0, 0.0), b.dmg(0.95), sec, 1.32, {"mode": "accel_lance", "accel": 25.0, "max_speed": 28.0}, 2.2)
					if vfx != null:
						vfx.add_trauma(0.45)
					_sfx(audio, "swing", 0.06, -2.5)
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 14.0)
				var u1: float = clampf(1.0 - b.state_timer / maxf(0.08, 0.42 * pc), 0.0, 1.0)
				b.pos3 = fa.lerp(opp_a, u1)
				_trail(b, delta, vfx, pri if u1 < 0.5 else sec, 0.06, 0.28)
				if b.state_timer <= 0.0:
					b.emit_slam_3d(actions, x_ctr, 4.0, b.dmg(0.95))
					if vfx != null:
						vfx.spawn_shockwave_ring(x_ctr, 8.6, sec, 11.5, true)
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # BÁNH RĂNG ĐỊNH GIỜ
			b.face_toward(_flat_dir(b.pos3, focus_pos))
			if b.sub_stage == 0:
				b.skill_col = 8
				_s8_track_air(b, delta, focus_pos, world_map, 2.2, 9.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.15 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				_s8_track_air(b, delta, focus_pos, world_map, 2.2 + 0.25 * sin(float(b.anim_time) * 8.0), 9.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx2: int = 12 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.08 * pc
					var a2: float = float(idx2) * TAU / 12.0 + float(b.spiral_angle)
					var g_col: Color = pri if idx2 % 2 == 0 else sec
					var orig2: Vector3 = b.muzzle_3d()
					var vel2: Vector3 = b.aim_vel(orig2, focus_pos, 13.5, 0.85, 0.0).rotated(Vector3.UP, wrapf(a2 - float(b.spiral_angle), -PI, PI) * 0.42)
					b.fire_wave(actions, orig2, vel2, b.dmg(0.90), g_col, 1.22, {"mode": "time_freeze_resume", "freeze_at": 0.28, "freeze_dur": 0.62, "resume_mult": 1.65}, 3.1)
					_sfx(audio, "magic", 0.14, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.56 * pc
					_sfx(audio, "mine_hit", 0.08, -3.5)
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # KIM GIỜ VÀ KIM PHÚT
			_ensure_pts(b, 1, b.pos3)
			_ensure_floats(b, 2, 0.0)
			var ctr3: Vector3 = b.skill_pts[0]
			if b.sub_stage == 0:
				b.skill_col = 8
				b.pos3 = b.pos3.lerp(ctr3, minf(1.0, delta * 9.0))
				_s8_track_air(b, delta, focus_pos, world_map, 2.0, 9.0)
				if b.state_timer <= 0.0:
					b.pos3 = ctr3
					b.sub_stage = 1
					b.state_timer = 1.85 * pc
					b.step_cd = 0.0
					b.sub_step = 0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 14.0)
				_s8_track_air(b, delta, focus_pos, world_map, 2.0, 9.0)
				var a_min: float = float(b.skill_floats[0]) + delta * (TAU * 0.92 / maxf(0.5, pc))
				var a_hr: float = float(b.skill_floats[1]) - delta * (TAU * 0.34 / maxf(0.5, pc))
				b.skill_floats[0] = a_min
				b.skill_floats[1] = a_hr
				b.face_toward(Vector3(cos(a_min), 0.0, sin(a_min)))
				if b.step_cd <= 0.0:
					b.step_cd = 0.075
					var d_min: Vector3 = Vector3(cos(a_min), 0.0, sin(a_min))
					var d_hr: Vector3 = Vector3(cos(a_hr), 0.0, sin(a_hr))
					var b_orig3: Vector3 = b.muzzle_3d()
					var slice_y3: float = maxf(_gy(world_map, ctr3) + 0.95, focus_pos.y + 0.85)
					var end_min3: Vector3 = b.clamp_arena(ctr3 + d_min * 15.5, 2.0)
					end_min3.y = slice_y3
					var end_hr3: Vector3 = b.clamp_arena(ctr3 + d_hr * 15.5, 2.0)
					end_hr3.y = slice_y3
					b.spawn_beam(vfx, b_orig3 + d_min * 0.6, end_min3, 1.45, 0.14, pri, b.dmg(0.85))
					b.spawn_beam(vfx, b_orig3 + d_hr * 0.6, end_hr3, 2.35, 0.14, sec, b.dmg(1.10))
					b.sub_step += 1
					if b.sub_step % 5 == 0:
						_sfx(audio, "mine_hit", 0.06, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # HOÁN VỊ CỰC TÍNH
			_ensure_pts(b, 2, focus_pos)
			var p_from: Vector3 = b.skill_pts[0]
			var p_to: Vector3 = b.skill_pts[1]
			_s8_track_air(b, delta, focus_pos, world_map, 1.6, 9.5)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.42 * pc
					var orig4: Vector3 = b.muzzle_3d()
					var v_b4: Vector3 = b.aim_vel(orig4, focus_pos, 16.5, 0.85, 0.0)
					var ret4: Vector3 = Vector3(p_to.x, maxf(_gy(world_map, p_to) + 1.4, focus_pos.y + 0.85), p_to.z)
					var kin4_a: Dictionary = {"mode": "boomerang", "out_time": 0.65, "hover_time": 0.18, "return_pos": ret4, "return_speed": 21.0}
					b.fire_wave(actions, orig4, v_b4.rotated(Vector3.UP, 0.24), b.dmg(0.95), pri, 1.32, kin4_a, 2.5)
					b.fire_wave(actions, orig4, v_b4.rotated(Vector3.UP, -0.24), b.dmg(0.95), sec, 1.32, kin4_a, 2.5)
					_sfx(audio, "swing", 0.08, -3.0)
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 15.0)
				var u4: float = clampf(1.0 - b.state_timer / maxf(0.08, 0.42 * pc), 0.0, 1.0)
				b.pos3 = p_from.lerp(p_to, u4)
				_trail(b, delta, vfx, pri if b.sub_step % 2 == 0 else sec, 0.07, 0.30)
				if b.state_timer <= 0.0:
					b.sub_step -= 1
					if b.sub_step > 0:
						var tp4: Vector3 = b.cycle_to_next_target(focus_pos)
						var d4b: Vector3 = _flat_dir(b.pos3, tp4)
						b.skill_pts[0] = b.pos3
						b.skill_pts[1] = b.clamp_arena(tp4 + d4b * 7.5, 3.0)
						b.sub_stage = 0
						b.state_timer = 0.22 * pc
					else:
						b.sub_stage = 2
						b.state_timer = 0.36 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # VÒNG XOÁY BĂNG HỎA SONG HÀNH
			_ensure_pts(b, 1, focus_pos)
			_ensure_floats(b, 2, 8.2)
			var ctr5: Vector3 = b.skill_pts[0]
			var rad5: float = float(b.skill_floats[1])
			if b.sub_stage == 0:
				b.skill_col = 8
				_s8_track_air(b, delta, focus_pos, world_map, 1.8, 9.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.55 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				_s8_track_air(b, delta, focus_pos, world_map, 1.8, 9.0)
				var u5: float = clampf(1.0 - b.state_timer / maxf(0.1, 1.55 * pc), 0.0, 1.0)
				var a5: float = float(b.skill_floats[0]) + u5 * TAU
				b.pos3 = b.clamp_arena(ctr5 + Vector3(cos(a5) * rad5, 0.0, sin(a5) * rad5), 2.8)
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				_trail(b, delta, vfx, pri if int(u5 * 12.0) % 2 == 0 else sec, 0.08, 0.26)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.14 * pc
					var orig5: Vector3 = b.muzzle_3d()
					var bv5: Vector3 = b.aim_vel(orig5, focus_pos, 14.0, 0.85, 0.0)
					b.fire_orb(actions, orig5, bv5, b.dmg(0.86), pri, 1.12, {"mode": "sine_slither", "freq": 9.2, "amp": 1.35, "phase": 0.0, "vertical": false}, 2.6)
					b.fire_orb(actions, orig5, bv5, b.dmg(0.86), sec, 1.12, {"mode": "sine_slither", "freq": 9.2, "amp": 1.35, "phase": PI, "vertical": false}, 2.6)
					if b.sub_step % 2 == 0:
						var climb5: float = clampf(b.target_alt(focus_pos, world_map) * 0.65, 1.2, 3.6)
						var sp_y5: float = maxf(_gy(world_map, ctr5) + 1.1, orig5.y - 1.2)
						for arm5 in range(2):
							var ang5: float = a5 + float(arm5) * PI
							var kin5_r: Dictionary = {"mode": "spiral_expand", "center": ctr5, "angle": ang5, "radius": 2.2, "ang_vel": 3.2 if arm5 == 0 else -3.2, "rad_vel": 3.8, "base_y": sp_y5, "y_osc": 0.35, "climb_vel": climb5}
							b.fire_orb(actions, ctr5 + Vector3(cos(ang5) * 2.2, sp_y5 - ctr5.y, sin(ang5) * 2.2), Vector3.ZERO, b.dmg(0.84), pri if arm5 == 0 else sec, 1.12, kin5_r, 2.7)
					_sfx(audio, "magic", 0.12, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # MƯỜI HAI ĐIỂM GIỜ ĐỒNG HỒ
			_ensure_pts(b, 1, focus_pos)
			var c6: Vector3 = b.skill_pts[0]
			b.face_toward(_flat_dir(b.pos3, c6))
			if b.sub_stage == 0:
				b.skill_col = 8
				_s8_track_air(b, delta, focus_pos, world_map, 2.8, 9.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.25 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 11.0)
				_s8_track_air(b, delta, focus_pos, world_map, 2.8, 9.0)
				if b.step_cd <= 0.0 and b.sub_step < 12:
					var hr_i: int = b.sub_step
					b.sub_step += 1
					b.step_cd = 0.09 * pc
					var a6: float = -PI * 0.5 + float(hr_i) * TAU / 12.0
					var pt6: Vector3 = b.clamp_arena(c6 + Vector3(cos(a6) * 8.6, 0.0, sin(a6) * 8.6), 2.5)
					var halo_y6: float = maxf(_gy(world_map, pt6) + 1.35, focus_pos.y + 0.85)
					var pt6_3d: Vector3 = Vector3(pt6.x, halo_y6, pt6.z)
					var col6: Color = pri if hr_i % 2 == 0 else sec
					b.spawn_aerial_aoe(vfx, world_map, pt6_3d, 2.35, 0.72 * pc, col6, b.dmg(0.95))
					if not b.is_target_airborne(focus_pos, world_map) and hr_i % 3 == 0:
						b.spawn_sigil(vfx, world_map, pt6, 2.25, 0.72 * pc, col6, b.dmg(0.90), true)
					if ph >= 2 and hr_i % 2 == 0:
						var ctr6_3d: Vector3 = Vector3(focus_pos.x, halo_y6, focus_pos.z)
						b.fire_orb(actions, pt6_3d, b.aim_vel(pt6_3d, ctr6_3d, 12.0, 0.0, 0.0), b.dmg(0.80), col6, 1.05, {}, 2.2)
					_sfx(audio, "mine_hit", 0.08, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.65 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # KHIÊN MẶT TRỜI PHẢN QUANG
			b.face_toward(_flat_dir(b.pos3, focus_pos))
			_s8_track_air(b, delta, focus_pos, world_map, 1.8, 8.5)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.48 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = 9
				b.guard_dmg_mult = 0.50
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.28 * pc
					var orig7: Vector3 = b.muzzle_3d()
					var bv7: Vector3 = b.aim_vel(orig7, focus_pos, 15.0, 0.85, 0.0)
					var beam_tgt7: Vector3 = Vector3(focus_pos.x, focus_pos.y + 0.85, focus_pos.z)
					var b_dir7: Vector3 = beam_tgt7 - orig7
					var b_len7: float = maxf(12.5, b_dir7.length() + 4.0)
					var b_end7: Vector3 = b.clamp_arena(orig7 + (b_dir7.normalized() if b_dir7.length_squared() > 0.01 else Vector3.FORWARD) * b_len7, 2.0)
					b.spawn_beam(vfx, orig7, b_end7, 1.55, 0.24 * pc, sec, b.dmg(0.92))
					for z_s in [-1.0, 1.0]:
						var fan_v: Vector3 = bv7.rotated(Vector3.UP, z_s * 0.26)
						b.fire_wave(actions, orig7, fan_v, b.dmg(0.88), sec, 1.18, {"mode": "zigzag_bolt", "interval": 0.20, "angle": 0.72, "zig_sign": z_s}, 2.6)
					if ph >= 2:
						b.fire_orb(actions, orig7, bv7 * 0.92, b.dmg(0.85), pri, 1.10, {}, 2.4)
					_burst(vfx, orig7, sec, 6, 5.2, true)
					_sfx(audio, "magic", 0.12, -4.0)
				if b.state_timer <= 0.0:
					b.guard_dmg_mult = 1.0
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.guard_dmg_mult = 1.0
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # LÔNG VŨ THỜI KHÔNG TRÚ VŨ
			var d8: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(d8)
			if b.sub_stage == 0:
				b.skill_col = 8
				_s8_track_air(b, delta, focus_pos, world_map, 3.6, 9.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.95 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				_s8_track_air(b, delta, focus_pos, world_map, 3.6, 9.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx8: int = 10 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.07 * pc
					var fan_a: float = (float(idx8) - 4.5) * 0.24
					var orig8: Vector3 = b.muzzle_3d(0.45)
					var f_vel8: Vector3 = b.aim_vel(orig8, focus_pos, 8.2, 0.85, 0.0).rotated(Vector3.UP, fan_a)
					var is_cryo: bool = (idx8 % 2 == 0)
					var fire_t: float = 0.62 if is_cryo else 1.02
					b.fire_wave(actions, orig8, f_vel8, b.dmg(0.90), pri if is_cryo else sec, 1.18, {"mode": "halt_and_snipe", "halt_at": 0.24, "fire_at": fire_t, "snipe_speed": 24.5}, 3.1)
					_sfx(audio, "magic", 0.14, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.65 * pc
					_sfx(audio, "swing", 0.08, -3.5)
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # CON LẮC ĐỊNH MỆNH
			_ensure_floats(b, 1, b.spiral_angle)
			var a_mid9: float = float(b.skill_floats[0])
			if b.sub_stage == 0:
				b.skill_col = 8
				_s8_track_air(b, delta, focus_pos, world_map, 1.6, 9.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var dur9: float = 0.82 * pc
					b.state_timer = dur9
					var a_cw0: float = a_mid9 - PI * 0.70
					var a_cw1: float = a_mid9 + PI * 0.70
					var a_ccw0: float = a_mid9 + PI * 0.70
					var a_ccw1: float = a_mid9 - PI * 0.70
					var y0_cw: float = b.muzzle_3d(-0.3).y
					var y1_9: float = focus_pos.y + 1.4
					var y0_ccw: float = maxf(b.muzzle_3d(1.2).y, focus_pos.y + 2.8)
					for rad9 in [5.4, 8.2]:
						b.fire_wave(actions, Vector3(b.pos3.x + cos(a_cw0) * rad9, y0_cw, b.pos3.z + sin(a_cw0) * rad9), Vector3.ZERO, b.dmg(0.96), pri, 1.38, {"mode": "pendulum_arc", "pivot": b.pos3, "a0": a_cw0, "a1": a_cw1, "radius": rad9, "dur": dur9, "base_y": y0_cw, "y1": y1_9}, dur9 + 0.12)
						b.fire_wave(actions, Vector3(b.pos3.x + cos(a_ccw0) * rad9, y0_ccw, b.pos3.z + sin(a_ccw0) * rad9), Vector3.ZERO, b.dmg(0.96), sec, 1.38, {"mode": "pendulum_arc", "pivot": b.pos3, "a0": a_ccw0, "a1": a_ccw1, "radius": rad9, "dur": dur9, "base_y": y0_ccw, "y1": y1_9}, dur9 + 0.12)
					_sfx(audio, "swing", 0.06, -2.5)
			elif b.sub_stage == 1:
				b.skill_col = 10
				_s8_track_air(b, delta, focus_pos, world_map, 1.6, 9.0)
				var fwd9: Vector3 = _flat_dir(b.pos3, focus_pos)
				b.pos3 = b.clamp_arena(b.pos3 + fwd9 * 4.5 * delta, 2.8)
				b.face_toward(fwd9)
				_trail(b, delta, vfx, sec, 0.09, 0.25)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # TUA NGƯỢC TÀN ẢNH
			_s8_track_air(b, delta, focus_pos, world_map, 1.6, 10.0)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.24 * pc
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 15.0)
				var tp10: Vector3 = focus_pos
				var d10: Vector3 = _flat_dir(b.pos3, tp10)
				b.face_toward(d10)
				b.pos3 = b.clamp_arena(b.pos3 + d10 * 17.5 * delta, 2.8)
				_trail(b, delta, vfx, pri, 0.07, 0.35)
				if b.state_timer <= 0.0:
					var anc10: Vector3 = b.muzzle_3d()
					b.skill_pts.append(anc10)
					if b.is_target_airborne(focus_pos, world_map):
						b.spawn_aerial_aoe(vfx, world_map, anc10, 2.6, 1.15 * pc, pri, 0)
					else:
						b.spawn_sigil(vfx, world_map, b.pos3, 2.6, 1.15 * pc, pri, 0, false)
					_sfx(audio, "swing", 0.12, -3.5)
					b.sub_step -= 1
					if b.sub_step > 0:
						b.cycle_to_next_target(focus_pos)
						b.state_timer = 0.22 * pc
					else:
						b.sub_stage = 2
						b.sub_step = b.skill_pts.size() - 1
						b.state_timer = 0.20 * pc
						_sfx(audio, "boss_roar", 0.12, -3.5)
			elif b.sub_stage == 2:
				b.skill_col = 11
				if b.sub_step >= 0 and b.sub_step < b.skill_pts.size():
					var anc: Vector3 = b.skill_pts[b.sub_step]
					var anc_xz: Vector3 = Vector3(anc.x, b.pos3.y, anc.z)
					b.pos3 = b.pos3.lerp(anc_xz, minf(1.0, delta * 22.0))
					_trail(b, delta, vfx, sec, 0.05, 0.28)
					if b.state_timer <= 0.0:
						b.pos3 = anc_xz
						b.emit_slam(actions, anc_xz, 3.6, b.dmg(0.95), 2.0)
						b.emit_slam_3d(actions, anc, 3.8, b.dmg(0.95))
						if vfx != null:
							vfx.spawn_shockwave_ring(anc, 7.6, sec, 11.2, false)
						b.fire_radial_3d(actions, anc, focus_pos, 6, 12.2, b.dmg(0.80), sec, 1.05, {}, 2.1, false, float(b.sub_step) * 0.5)
						_sfx(audio, "boss_explode", 0.10, -3.5)
						b.sub_step -= 1
						b.state_timer = 0.20 * pc
				else:
					b.sub_stage = 3
					b.state_timer = 0.36 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # TRƯỜNG TRỌNG LỰC ĐỒNG HỒ CÁT
			_ensure_pts(b, 1, focus_pos)
			var waist: Vector3 = b.skill_pts[0]
			var waist3d: Vector3 = Vector3(waist.x, maxf(_gy(world_map, waist) + 1.4, focus_pos.y + 0.85), waist.z)
			b.face_toward(_flat_dir(b.pos3, waist))
			if b.sub_stage == 0:
				b.skill_col = 8
				_s8_track_air(b, delta, focus_pos, world_map, 2.5, 9.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.45 * pc
					b.step_cd = 0.0
					b.spawn_aerial_aoe(vfx, world_map, waist3d, 3.8, 1.45 * pc, sec, b.dmg(1.10))
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 11.0)
				_s8_track_air(b, delta, focus_pos, world_map, 2.5, 9.0)
				b.emit_pull_push_3d(actions, waist3d, 16.5, 6.8, 1.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.62 * pc
					var wy: float = _gy(world_map, waist)
					var y_top11: float = maxf(wy + 2.4, waist3d.y + 1.5)
					var y_bot11: float = maxf(wy + 0.75, waist3d.y - 1.5)
					for k11 in range(6):
						var ag: float = float(k11) * TAU / 6.0 + float(b.sub_step) * 0.5
						var r_in: float = 10.6
						var kin_top: Dictionary = {"mode": "spiral_expand", "center": waist, "angle": ag, "radius": r_in, "ang_vel": 2.9, "rad_vel": -4.2, "base_y": y_top11, "y_osc": 0.40, "climb_vel": -1.0}
						var kin_bot: Dictionary = {"mode": "spiral_expand", "center": waist, "angle": ag + 0.52, "radius": r_in, "ang_vel": -2.9, "rad_vel": -4.2, "base_y": y_bot11, "y_osc": 0.40, "climb_vel": 1.1}
						b.fire_orb(actions, Vector3(waist.x + cos(ag) * r_in, y_top11, waist.z + sin(ag) * r_in), Vector3.ZERO, b.dmg(0.88), pri, 1.15, kin_top, 2.45)
						b.fire_orb(actions, Vector3(waist.x + cos(ag + 0.52) * r_in, y_bot11, waist.z + sin(ag + 0.52) * r_in), Vector3.ZERO, b.dmg(0.88), sec, 1.15, kin_bot, 2.45)
					_sfx(audio, "magic", 0.08, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.56 * pc
					b.emit_slam_3d(actions, waist3d, 4.4, b.dmg(1.05))
					b.fire_radial_3d(actions, waist3d, focus_pos, 8 + ph * 2, 13.5, b.dmg(0.88), pri, 1.18, {}, 2.4, true)
					if vfx != null:
						vfx.spawn_shockwave_ring(waist3d, 9.0, sec, 11.5, false)
					_sfx(audio, "boss_explode", 0.08, -3.0)
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		_: # 12: BẢN GIAO HƯỞNG TẬN THẾ THỜI KHÔNG
			_ensure_pts(b, 1, focus_pos)
			var c12: Vector3 = b.skill_pts[0]
			var c12_3d: Vector3 = Vector3(c12.x, maxf(_gy(world_map, c12) + 1.4, focus_pos.y + 0.85), c12.z)
			if b.sub_stage == 0:
				b.skill_col = 8
				_s8_track_air(b, delta, focus_pos, world_map, 3.0, 9.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.05 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				_s8_track_air(b, delta, focus_pos, world_map, 3.0, 9.0)
				b.emit_pull_push_3d(actions, c12_3d, 17.5, 5.5, 0.9)
				if b.step_cd <= 0.0 and b.sub_step < 12:
					var idx12: int = b.sub_step
					b.sub_step += 1
					b.step_cd = 0.075 * pc
					var a12: float = -PI * 0.5 + float(idx12) * TAU / 12.0
					var sp12: Vector3 = b.clamp_arena(c12 + Vector3(cos(a12) * 8.8, 0.0, sin(a12) * 8.8), 2.5)
					var sp12_3d: Vector3 = Vector3(sp12.x, maxf(_gy(world_map, sp12) + 1.4, focus_pos.y + 0.85), sp12.z)
					var g_col12: Color = pri if idx12 % 2 == 0 else sec
					if idx12 % 2 == 0:
						b.spawn_aerial_aoe(vfx, world_map, sp12_3d, 2.45, 0.72 * pc, g_col12, b.dmg(1.0))
					else:
						b.spawn_tall_sigil(vfx, world_map, sp12, 2.25, 0.72 * pc, g_col12, b.dmg(1.0), 8.8)
					var orig12: Vector3 = b.muzzle_3d()
					var out_v: Vector3 = b.aim_vel(orig12, sp12_3d, 12.8, 0.0, 0.0)
					b.fire_wave(actions, orig12, out_v, b.dmg(0.95), g_col12, 1.24, {"mode": "time_freeze_resume", "freeze_at": 0.28, "freeze_dur": 0.62, "resume_mult": 1.65}, 3.1)
					_sfx(audio, "magic", 0.10, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.48 * pc
					var d_p: Vector3 = _flat_dir(b.pos3, focus_pos)
					var p_p: Vector3 = _perp_xz(d_p)
					var mid_x12: Vector3 = Vector3(focus_pos.x, maxf(_gy(world_map, focus_pos) + 1.4, focus_pos.y + 0.85), focus_pos.z)
					var xa1: Vector3 = b.clamp_arena(mid_x12 + (d_p + p_p).normalized() * 11.5, 2.8)
					var xa2: Vector3 = b.clamp_arena(mid_x12 - (d_p + p_p).normalized() * 11.5, 2.8)
					var xb1: Vector3 = b.clamp_arena(mid_x12 + (d_p - p_p).normalized() * 11.5, 2.8)
					var xb2: Vector3 = b.clamp_arena(mid_x12 - (d_p - p_p).normalized() * 11.5, 2.8)
					_set_pts(b, [xa1, xa2, xb1, xb2, mid_x12])
					b.spawn_beam(vfx, xa1, xa2, 2.1, 0.48 * pc, pri, 0)
					b.spawn_beam(vfx, xb1, xb2, 2.1, 0.48 * pc, sec, 0)
					b.spawn_aerial_aoe(vfx, world_map, mid_x12, 4.2, 0.48 * pc, sec, b.dmg(1.15))
					_sfx(audio, "boss_roar", 0.05, -2.5)
			elif b.sub_stage == 2:
				b.skill_col = 9
				_s8_track_air(b, delta, focus_pos, world_map, 3.0, 9.0)
				if b.state_timer <= 0.0:
					_ensure_pts(b, 5, focus_pos)
					b.sub_stage = 3
					b.state_timer = 0.44 * pc
					b.spawn_beam(vfx, b.skill_pts[0], b.skill_pts[1], 2.2, 0.42 * pc, pri, b.dmg(1.20))
					b.spawn_beam(vfx, b.skill_pts[2], b.skill_pts[3], 2.2, 0.42 * pc, sec, b.dmg(1.20))
					if vfx != null:
						vfx.trigger_hitstop(52)
						vfx.add_trauma(0.80)
					_sfx(audio, "boss_explode", 0.06, -2.0)
			elif b.sub_stage == 3:
				b.skill_col = _attack_col(b, 15.0)
				_ensure_pts(b, 5, focus_pos)
				_s8_track_air(b, delta, focus_pos, world_map, 3.0, 9.0)
				var u_dash: float = clampf(1.0 - b.state_timer / maxf(0.08, 0.44 * pc), 0.0, 1.0)
				b.pos3 = b.skill_pts[0].lerp(b.skill_pts[1], u_dash)
				_trail(b, delta, vfx, sec, 0.06, 0.28)
				if b.state_timer <= 0.0:
					var slam_c12: Vector3 = b.skill_pts[4]
					b.emit_slam_3d(actions, slam_c12, 5.0, b.dmg(1.22))
					b.fire_radial_3d(actions, slam_c12, focus_pos, 10 + ph * 2, 14.5, b.dmg(0.95), sec, 1.24, {"mode": "accel_lance", "accel": 22.0, "max_speed": 28.0}, 2.5, true)
					if vfx != null:
						vfx.spawn_shockwave_ring(slam_c12, 14.5, sec, 13.5, false)
					b.sub_stage = 4
					b.state_timer = 0.46 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()


# ==============================================================================
# BOSS S9: SYLVANUS (boss_s9_verdant_behemoth_sylvanus) — 12 HANDCRAFTED SKILLS
# ==============================================================================

static func _start_s9(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var pos: Vector3 = b.pos3
	var pri: Color = b.primary_color
	var sec: Color = b.secondary_color
	var dir: Vector3 = _flat_dir(pos, focus_pos)
	b.skill_col = 8
	b.desired_scale = Vector3(1.18, 0.82, 1.0)

	match sk:
		1: # RỄ NGẦM TRÓI BUỘC
			_set_pts(b, [pos.lerp(focus_pos, 0.28)])
			b.sub_step = 5
			b.state_timer = 0.36 * pc
			_burst(vfx, pos + Vector3(0.0, 0.8, 0.0), pri, 12, 5.5, true)
			_sfx(audio, "mine_hit", 0.08, -3.5)
		2: # SONG ROI GAI QUẤT NGANG
			_set_floats(b, [atan2(dir.z, dir.x)])
			b.sub_step = 0
			b.state_timer = 0.34 * pc
			_burst(vfx, pos + Vector3(0.0, 1.4, 0.0), pri, 12, 6.2, true)
			_sfx(audio, "swing", 0.08, -3.5)
		3: # ĐÓA SEN PHA LÊ NỞ RỘ
			b.desired_scale = Vector3(1.24, 1.06, 1.0)
			b.sub_step = 3
			b.state_timer = 0.40 * pc
			_burst(vfx, pos + Vector3(0.0, 2.0, 0.0), sec, 16, 6.8, true)
			_sfx(audio, "boss_roar", 0.08, -3.5)
		4: # BÀO TỬ ĐỘC LƠ LỬNG
			b.sub_step = 8
			b.state_timer = 0.36 * pc
			_burst(vfx, pos + Vector3(0.0, 1.6, 0.0), pri, 14, 5.8, true)
			_sfx(audio, "boss_roar", 0.10, -4.0)
		5: # TIẾNG GẦM THẦN MỘC
			b.sub_step = 2
			b.state_timer = 0.42 * pc
			_burst(vfx, pos + Vector3(0.0, 1.7, 0.0), pri, 14, 6.5, true)
			_sfx(audio, "boss_roar", 0.05, -2.5)
		6: # HÀNG RÀO GAI CỔ THỤ
			_set_pts(b, [pos, focus_pos])
			b.state_timer = 0.40 * pc
			_burst(vfx, pos + Vector3(0.0, 1.4, 0.0), pri, 12, 6.0, true)
			_sfx(audio, "boss_roar", 0.08, -3.5)
		7: # HẠT GIỐNG NẢY MẦM
			_set_pts(b, [focus_pos])
			b.sub_step = 4
			b.state_timer = 0.36 * pc
			_burst(vfx, pos + Vector3(0.0, 2.1, 0.0), pri, 12, 5.8, true)
			_sfx(audio, "magic", 0.10, -3.5)
		8: # DÂY LEO KÉO MỒI
			b.state_timer = 0.36 * pc
			var orig8_s9: Vector3 = b.muzzle_3d()
			var end8_s9: Vector3 = _beam_target_3d(orig8_s9, b.clamp_arena(focus_pos + Vector3(0.0, 0.85, 0.0), 2.2), 3.0)
			b.spawn_beam(vfx, orig8_s9, end8_s9, 1.25, 0.36 * pc, pri, 0)
			_sfx(audio, "swing", 0.08, -3.5)
		9: # MƯA PHẤN HOA SEN HỒNG
			b.custom_air_override = true
			b.sub_step = 8
			b.state_timer = 0.38 * pc
			_burst(vfx, pos + Vector3(0.0, 2.4, 0.0), sec, 16, 6.4, true)
			_sfx(audio, "magic", 0.08, -3.5)
		10: # QUANG HỢP ĐẠI NGÀN
			b.guard_dmg_mult = 0.68
			b.sub_step = 3
			b.state_timer = 0.40 * pc
			_burst(vfx, pos + Vector3(0.0, 1.8, 0.0), Color("#86ff9e"), 16, 6.2, true)
			_sfx(audio, "heal", 0.06, -2.5)
		11: # BƯỚC DẬM RỪNG GIÀ
			b.custom_air_override = true
			b.sub_step = 4
			b.state_timer = 0.34 * pc
			_burst(vfx, pos + Vector3(0.0, 1.0, 0.0), pri, 10, 5.4, false)
			_sfx(audio, "boss_roar", 0.08, -3.5)
		_: # 12: VẠN HOA KHAI NỞ THẾ GIỚI THỤ
			_set_pts(b, [focus_pos])
			_set_floats(b, [atan2(dir.z, dir.x)])
			b.sub_step = 3
			b.state_timer = 0.44 * pc
			if vfx != null:
				vfx.add_trauma(0.62)
				vfx.spawn_transformation_vfx(pos, pri, sec, 1.55)
			_sfx(audio, "boss_roar", 0.04, -2.0)


static func _step_s9(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var pc: float = b.pace()
	var pri: Color = b.primary_color
	var sec: Color = b.secondary_color
	var ph: int = int(b.phase)
	b.state_timer -= delta
	b.step_cd -= delta

	match sk:
		1: # RỄ NGẦM TRÓI BUỘC
			_ensure_pts(b, 1, b.pos3)
			b.face_toward(_flat_dir(b.pos3, focus_pos))
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.15 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 10.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.20 * pc
					var cur_root: Vector3 = b.skill_pts[0]
					var step_d: Vector3 = _flat_dir(cur_root, focus_pos)
					var nxt_root: Vector3 = b.clamp_arena(cur_root + step_d * minf(3.2, maxf(1.8, Vector2(focus_pos.x - cur_root.x, focus_pos.z - cur_root.z).length() * 0.65)), 2.5)
					b.skill_pts[0] = nxt_root
					if b.is_target_airborne(focus_pos, world_map):
						b.spawn_tall_sigil(vfx, world_map, nxt_root, 2.25, 0.56 * pc, pri, b.dmg(0.95), 8.2)
					else:
						b.spawn_sigil(vfx, world_map, nxt_root, 2.25, 0.56 * pc, pri, b.dmg(0.95), true)
					_burst(vfx, nxt_root + Vector3(0.0, 0.3, 0.0), Color("#6a7e48"), 6, 4.5, false)
					_sfx(audio, "block_break", 0.10, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # SONG ROI GAI QUẤT NGANG
			_ensure_floats(b, 1, b.spiral_angle)
			var a_mid2: float = float(b.skill_floats[0])
			var d2: Vector3 = _flat_dir(b.pos3, focus_pos)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					var dur2: float = 0.60 * pc
					var y1_w2: float = focus_pos.y + 1.2
					if b.sub_step == 0:
						b.sub_step = 1
						b.state_timer = 0.48 * pc
						var cw0: float = a_mid2 - deg_to_rad(105.0)
						var cw1: float = a_mid2 + deg_to_rad(105.0)
						var y0_cw2: float = b.muzzle_3d(-0.3).y
						for r2 in [3.8, 5.5, 7.2, 8.8]:
							b.fire_wave(actions, Vector3(b.pos3.x + cos(cw0) * r2, y0_cw2, b.pos3.z + sin(cw0) * r2), Vector3.ZERO, b.dmg(0.92), pri, 1.30, {"mode": "pendulum_arc", "pivot": b.pos3, "a0": cw0, "a1": cw1, "radius": r2, "dur": dur2, "base_y": y0_cw2, "y1": y1_w2}, dur2 + 0.12)
						_sfx(audio, "swing", 0.08, -3.0)
					else:
						b.sub_stage = 1
						b.state_timer = dur2
						b.pos3 = b.clamp_arena(b.pos3 + d2 * 2.4, 2.8)
						var ccw0: float = a_mid2 + deg_to_rad(105.0)
						var ccw1: float = a_mid2 - deg_to_rad(105.0)
						var y0_ccw2: float = maxf(b.muzzle_3d(1.2).y, focus_pos.y + 2.4)
						for r2b in [3.8, 5.5, 7.2, 8.8]:
							b.fire_wave(actions, Vector3(b.pos3.x + cos(ccw0) * r2b, y0_ccw2, b.pos3.z + sin(ccw0) * r2b), Vector3.ZERO, b.dmg(0.98), sec, 1.32, {"mode": "pendulum_arc", "pivot": b.pos3, "a0": ccw0, "a1": ccw1, "radius": r2b, "dur": dur2, "base_y": y0_ccw2, "y1": y1_w2}, dur2 + 0.12)
						_sfx(audio, "swing", 0.04, -2.5)
			elif b.sub_stage == 1:
				b.skill_col = 10
				b.face_toward(d2)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # ĐÓA SEN PHA LÊ NỞ RỘ
			b.face_toward(_flat_dir(b.pos3, focus_pos))
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.15 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var tier3: int = 3 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.34 * pc
					var dir_spin: float = 2.8 if tier3 % 2 == 0 else -2.8
					var rad_v3: float = 4.2 + float(tier3) * 1.15
					var orig3: Vector3 = b.muzzle_3d(float(tier3) * 0.35)
					var climb3: float = clampf(b.target_alt(focus_pos, world_map) * 0.55, 0.4, 3.0)
					for p_i in range(6):
						var pa: float = float(p_i) * TAU / 6.0 + float(tier3) * 0.35
						var kin3: Dictionary = {"mode": "spiral_expand", "center": b.pos3, "angle": pa, "radius": 1.6, "ang_vel": dir_spin, "rad_vel": rad_v3, "base_y": orig3.y, "y_osc": 0.42, "climb_vel": climb3}
						b.fire_orb(actions, orig3 + Vector3(cos(pa) * 1.6, 0.0, sin(pa) * 1.6), Vector3.ZERO, b.dmg(0.88), sec if p_i % 2 == 0 else pri, 1.18, kin3, 2.8)
					b.fire_radial_3d(actions, orig3, focus_pos, 6 + ph, 13.0, b.dmg(0.86), sec if tier3 % 2 == 0 else pri, 1.16, {}, 2.5, true, float(tier3) * 0.35)
					b.fire_wave(actions, orig3, b.aim_vel(orig3, focus_pos, 16.0, 0.85, 0.0), b.dmg(0.92), sec, 1.26, {"mode": "accel_lance", "accel": 18.0, "max_speed": 25.0}, 2.4)
					_sfx(audio, "magic", 0.10, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # BÀO TỬ ĐỘC LƠ LỬNG
			var d4: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(d4)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.96 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 10.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx4: int = 8 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.11 * pc
					var fan4: float = (float(idx4) - 3.5) * 0.25
					var orig4: Vector3 = b.muzzle_3d(0.2 + float(idx4 % 3) * 0.35)
					var spd4: float = 9.8 + float(idx4 % 3) * 1.8
					var vel4: Vector3 = b.aim_vel(orig4, focus_pos, spd4, 0.85, 0.0).rotated(Vector3.UP, fan4)
					var rise4: float = clampf((focus_pos.y + 0.85 - orig4.y) * 0.55, 0.45, 2.2) if b.is_target_airborne(focus_pos, world_map) else (0.38 if idx4 % 2 == 0 else 0.16)
					var kin4: Dictionary = {"mode": "lingering_mine", "rise_speed": rise4, "burst_count": 6, "burst_speed": 10.8, "spherical_3d": true}
					b.fire_orb(actions, orig4, vel4, b.dmg(0.86), pri, 1.24, kin4, 2.05)
					_sfx(audio, "magic", 0.14, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # TIẾNG GẦM THẦN MỘC
			var d5: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(d5)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.72 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.32 * pc
					var orig5: Vector3 = b.muzzle_3d()
					var aim5: Vector3 = b.aim_vel(orig5, focus_pos, 13.8, 0.85, 0.0)
					for i5 in range(-3, 4):
						b.fire_wave(actions, orig5, aim5.rotated(Vector3.UP, float(i5) * 0.24), b.dmg(0.88), pri if i5 % 2 == 0 else sec, 1.15, {"mode": "sine_slither", "freq": 9.0, "amp": 1.25, "phase": float(i5) * 0.65, "vertical": false}, 2.5)
					var aim_b5: Vector3 = b.aim_vel(orig5, focus_pos, 11.8, 0.85, 0.16)
					for b_i in range(-1, 3):
						var bv_s5: Vector3 = aim_b5.rotated(Vector3.UP, float(b_i) * 0.22 - 0.11)
						bv_s5.y = maxf(7.6, bv_s5.y)
						b.fire_orb(actions, orig5, bv_s5, b.dmg(0.84), Color("#9d7b52"), 1.25, {"mode": "gravity_bounce", "grav": 21.0, "bounces": 2, "restitution": 0.72, "splash_count": 4, "splash_speed": 10.5, "spherical_3d": true}, 2.5)
					b.emit_slam_3d(actions, orig5, 5.4, b.dmg(0.95))
					if b.sub_step == 1:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.8, 0.72 * pc, sec, b.dmg(1.0))
					else:
						for p_k5 in range(3):
							var pa5: float = float(p_k5) * TAU / 3.0 + 0.35
							var p_sp5: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(pa5) * 3.8, 0.0, sin(pa5) * 3.8), 2.5)
							b.spawn_tall_sigil(vfx, world_map, p_sp5, 2.2, 0.70 * pc, pri, b.dmg(0.95), 9.0)
					_sfx(audio, "boss_explode", 0.08, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # HÀNG RÀO GAI CỔ THỤ
			_ensure_pts(b, 2, focus_pos)
			var orig6: Vector3 = b.skill_pts[0]
			var tgt6: Vector3 = b.skill_pts[1]
			var d6: Vector3 = _flat_dir(orig6, tgt6)
			var perp6: Vector3 = _perp_xz(d6)
			b.face_toward(d6)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.78 * pc
					b.sub_step = 4
					b.step_cd = 0.0
					var air6_s9: bool = b.is_target_airborne(focus_pos, world_map)
					for slot6 in range(5):
						var along: Vector3 = tgt6 + d6 * ((float(slot6) - 2.0) * 2.9)
						for wall_s in [-1.0, 1.0]:
							var sp6: Vector3 = b.clamp_arena(along + perp6 * (wall_s * 4.2), 2.5)
							if air6_s9 or slot6 % 2 == 0:
								b.spawn_tall_sigil(vfx, world_map, sp6, 2.05, 0.82 * pc, pri, b.dmg(0.95), 8.6)
							else:
								b.spawn_sigil(vfx, world_map, sp6, 2.05, 0.82 * pc, pri, b.dmg(0.95), true)
					_sfx(audio, "mine_hit", 0.08, -3.0)
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 11.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx6: int = 4 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.16 * pc
					var lat6: float = (float(idx6) - 1.5) * 1.15
					var s_orig: Vector3 = b.muzzle_3d() + perp6 * lat6
					var v_b6: Vector3 = b.aim_vel(s_orig, focus_pos, 13.5, 0.85, 0.14) if b.is_target_airborne(focus_pos, world_map) else Vector3(d6.x * 12.8, 7.2, d6.z * 12.8)
					b.fire_orb(actions, s_orig, v_b6, b.dmg(0.92), Color("#8ec45a"), 1.42, {"mode": "gravity_bounce", "grav": 22.0, "bounces": 3, "restitution": 0.78, "splash_count": 3, "splash_speed": 10.5, "spherical_3d": true}, 3.0)
					_sfx(audio, "block_break", 0.12, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # HẠT GIỐNG NẢY MẦM
			_ensure_pts(b, 1, focus_pos)
			var c7: Vector3 = b.skill_pts[0]
			b.face_toward(_flat_dir(b.pos3, c7))
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.80 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 10.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var q7: int = 4 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.16 * pc
					var a7: float = float(q7) * TAU / 4.0 + 0.45
					var land7: Vector3 = b.clamp_arena(c7 + Vector3(cos(a7) * 4.4, 0.0, sin(a7) * 4.4), 2.5)
					land7.y = _gy(world_map, land7)
					var orig7: Vector3 = b.muzzle_3d(0.45)
					var air7: bool = b.is_target_airborne(focus_pos, world_map)
					var bv7: Vector3 = b.aim_vel(orig7, focus_pos, 13.5, 0.85, 0.12) if air7 else _ballistic_vel(orig7, land7, 11.8, 18.0)
					var kin7: Dictionary = {
						"mode": "split_cluster",
						"split_at": 0.54 if air7 else 2.6,
						"grav": 6.5 if air7 else 18.0,
						"count": 6,
						"child_speed": 11.5,
						"spherical_3d": true,
						"child_kin": {"mode": "straight", "piercing": true, "lifetime": 1.9},
					}
					b.fire_orb(actions, orig7, bv7, b.dmg(0.95), Color("#c4a84e"), 1.50, kin7, 3.1)
					b.spawn_sigil(vfx, world_map, land7, 1.9, 1.10 * pc, pri, 0, false)
					_sfx(audio, "swing", 0.12, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # DÂY LEO KÉO MỒI
			var d8: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(d8)
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.72 * pc
					b.step_cd = 0.0
					var vine_o8: Vector3 = b.muzzle_3d()
					var vine_t8: Vector3 = _beam_target_3d(vine_o8, b.clamp_arena(focus_pos + Vector3(0.0, 0.85, 0.0), 2.2), 3.0)
					b.spawn_beam(vfx, vine_o8, vine_t8, 1.45, 0.36 * pc, pri, b.dmg(0.70))
					_sfx(audio, "swing", 0.06, -3.0)
			elif b.sub_stage == 1:
				b.skill_col = 9
				b.emit_pull_push_3d(actions, b.muzzle_3d(), 22.0, 12.0, 1.15)
				if b.step_cd <= 0.0:
					b.step_cd = 0.15
					var pull_dir8: Vector3 = ((focus_pos + Vector3(0.0, 0.85, 0.0)) - b.muzzle_3d()).normalized()
					_burst(vfx, b.muzzle_3d() + pull_dir8 * 2.4, pri, 5, 4.5, true)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
					b.desired_scale = Vector3(1.28, 0.72, 1.0)
					b.emit_slam(actions, b.pos3, 4.7, b.dmg(1.20), 2.1)
					b.emit_slam_3d(actions, b.muzzle_3d(), 4.6, b.dmg(1.08))
					if vfx != null:
						vfx.add_trauma(0.58)
						vfx.trigger_hitstop(38)
						vfx.spawn_shockwave_ring(b.pos3, 10.8, sec, 12.0, false)
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 6 + ph, 11.6, b.dmg(0.82), pri, 1.12, {}, 2.1, false)
					_sfx(audio, "boss_explode", 0.08, -2.5)
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # MƯA PHẤN HOA SEN HỒNG
			b.face_toward(_flat_dir(b.pos3, focus_pos))
			if b.sub_stage == 0:
				b.skill_col = 8
				b.air_height = lerpf(b.air_height, 2.4, minf(1.0, delta * 9.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.96 * pc
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 11.0)
				b.air_height = 2.4 + 0.25 * sin(float(b.anim_time) * 8.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx9: int = 8 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.11 * pc
					var a9: float = float(idx9) * TAU / 8.0 + float(b.spiral_angle)
					var orig9: Vector3 = b.muzzle_3d(0.6) + Vector3(cos(a9) * 1.4, 0.0, sin(a9) * 1.4)
					var vel9: Vector3 = b.aim_vel(orig9, focus_pos, 10.5, 0.85, 0.14)
					var kin9: Dictionary = {"mode": "homing", "delay": 0.22, "homing_dur": 2.05, "turn_rate": 3.4, "target_y": 0.85}
					b.fire_orb(actions, orig9, vel9, b.dmg(0.86), sec, 1.18, kin9, 3.2)
					if idx9 % 4 == 0:
						b.fire_radial_3d(actions, b.muzzle_3d(0.6), focus_pos, 6 + ph, 12.2, b.dmg(0.84), sec, 1.15, {}, 2.4, false, a9)
					_sfx(audio, "magic", 0.16, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 9.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # QUANG HỢP ĐẠI NGÀN
			b.face_toward(_flat_dir(b.pos3, focus_pos))
			b.guard_dmg_mult = 0.68
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.40 * pc
					b.step_cd = 0.0
					b.emit_heal(actions, int(round(float(b.max_hp) * 0.03)))
					if vfx != null:
						vfx.spawn_shockwave_ring(b.pos3, 8.5, Color("#66ff9e"), 9.5, true)
					_sfx(audio, "heal", 0.05, -2.0)
			elif b.sub_stage == 1:
				b.skill_col = 9
				b.desired_scale = Vector3(1.12 + 0.06 * sin(float(b.anim_time) * 12.0), 1.06, 1.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var w10: int = 3 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.44 * pc
					var orig10_s9: Vector3 = b.muzzle_3d()
					var climb10_s9: float = clampf(b.target_alt(focus_pos, world_map) * 0.55, 0.4, 2.8)
					for p10 in range(6):
						var a10: float = float(p10) * TAU / 6.0 + float(w10) * 0.4
						var kin10: Dictionary = {"mode": "spiral_expand", "center": b.pos3, "angle": a10, "radius": 2.0, "ang_vel": 3.5, "rad_vel": 2.2, "base_y": orig10_s9.y, "y_osc": 0.35, "climb_vel": climb10_s9}
						b.fire_wave(actions, orig10_s9 + Vector3(cos(a10) * 2.0, 0.0, sin(a10) * 2.0), Vector3.ZERO, b.dmg(0.84), pri, 1.12, kin10, 2.5)
					_sfx(audio, "magic", 0.10, -4.0)
				if b.state_timer <= 0.0:
					b.guard_dmg_mult = 1.0
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.guard_dmg_mult = 1.0
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # BƯỚC DẬM RỪNG GIÀ
			var d11: Vector3 = _flat_dir(b.pos3, focus_pos)
			b.face_toward(d11)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.air_height = lerpf(b.air_height, 0.95, minf(1.0, delta * 12.0))
				b.pos3 = b.clamp_arena(b.pos3 + d11 * 11.2 * delta, 2.8)
				if b.state_timer <= 0.0:
					b.air_height = 0.0
					b.desired_scale = Vector3(1.26, 0.76, 1.0)
					b.emit_slam(actions, b.pos3, 3.6, b.dmg(0.88), 1.35)
					if b.is_target_airborne(focus_pos, world_map):
						b.emit_slam_3d(actions, b.muzzle_3d(), 3.6, b.dmg(0.88))
					if vfx != null:
						vfx.add_trauma(0.34)
						vfx.spawn_shockwave_ring(b.pos3, 7.2, pri, 11.0, false)
					var orig11: Vector3 = b.muzzle_3d(-0.3)
					var aim11: Vector3 = b.aim_vel(orig11, focus_pos, 13.5, 0.85, 0.0)
					for k11 in range(-2, 3):
						b.fire_wave(actions, orig11, aim11.rotated(Vector3.UP, float(k11) * 0.28), b.dmg(0.84), pri if k11 % 2 == 0 else sec, 1.18, {}, 2.3)
					_sfx(audio, "mine_hit", 0.10, -3.0)
					b.sub_step -= 1
					if b.sub_step > 0:
						b.cycle_to_next_target(focus_pos)
						b.state_timer = 0.42 * pc
					else:
						b.sub_stage = 1
						b.state_timer = 0.38 * pc
			else:
				b.air_height = lerpf(b.air_height, float(b.base_hover_height), minf(1.0, delta * 10.0))
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		_: # 12: VẠN HOA KHAI NỞ THẾ GIỚI THỤ
			_ensure_pts(b, 1, focus_pos)
			_ensure_floats(b, 1, b.spiral_angle)
			var c12: Vector3 = b.skill_pts[0]
			var a_mid12: float = float(b.skill_floats[0])
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.08 * pc
					b.step_cd = 0.0
					for r_in in range(4):
						var ai: float = float(r_in) * TAU / 4.0 + 0.35
						b.spawn_tall_sigil(vfx, world_map, b.clamp_arena(c12 + Vector3(cos(ai) * 4.8, 0.0, sin(ai) * 4.8), 2.5), 2.35, 0.86 * pc, pri, b.dmg(1.05), 9.0)
					for r_out in range(6):
						var ao: float = float(r_out) * TAU / 6.0
						b.spawn_tall_sigil(vfx, world_map, b.clamp_arena(c12 + Vector3(cos(ao) * 9.2, 0.0, sin(ao) * 9.2), 2.5), 2.35, 1.25 * pc, sec, b.dmg(1.10), 9.0)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 4.2, 0.96 * pc, sec, b.dmg(1.12))
			elif b.sub_stage == 1:
				b.skill_col = _attack_col(b, 12.0)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var tier12: int = 3 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.33 * pc
					var spin12: float = 3.1 if tier12 % 2 == 0 else -3.1
					var orig12: Vector3 = b.muzzle_3d(float(tier12) * 0.35)
					var climb12_s9: float = clampf(b.target_alt(focus_pos, world_map) * 0.60, 0.5, 3.2)
					for p12 in range(6):
						var ap12: float = float(p12) * TAU / 6.0 + float(tier12) * 0.32
						var kin12: Dictionary = {"mode": "spiral_expand", "center": b.pos3, "angle": ap12, "radius": 1.6, "ang_vel": spin12, "rad_vel": 4.4 + float(tier12) * 1.1, "base_y": orig12.y, "y_osc": 0.45, "climb_vel": climb12_s9}
						b.fire_orb(actions, orig12 + Vector3(cos(ap12) * 1.6, 0.0, sin(ap12) * 1.6), Vector3.ZERO, b.dmg(0.92), sec if p12 % 2 == 0 else pri, 1.24, kin12, 2.8)
					if tier12 == 1:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.8, 0.72 * pc, pri, b.dmg(1.05))
						b.fire_radial_3d(actions, orig12, focus_pos, 8 + ph, 13.2, b.dmg(0.88), pri, 1.18, {}, 2.5, true, float(tier12) * 0.4)
					_sfx(audio, "magic", 0.08, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					var dur12: float = 0.72 * pc
					b.state_timer = dur12
					var cw_s: float = a_mid12 - deg_to_rad(105.0)
					var cw_e: float = a_mid12 + deg_to_rad(105.0)
					var ccw_s: float = a_mid12 + deg_to_rad(105.0)
					var ccw_e: float = a_mid12 - deg_to_rad(105.0)
					var y0_cw12: float = b.muzzle_3d(-0.3).y
					var y1_w12: float = focus_pos.y + 1.2
					var y0_ccw12: float = maxf(b.muzzle_3d(1.2).y, focus_pos.y + 2.4)
					for rw in [5.0, 7.6]:
						b.fire_wave(actions, Vector3(b.pos3.x + cos(cw_s) * rw, y0_cw12, b.pos3.z + sin(cw_s) * rw), Vector3.ZERO, b.dmg(1.05), pri, 1.40, {"mode": "pendulum_arc", "pivot": b.pos3, "a0": cw_s, "a1": cw_e, "radius": rw, "dur": dur12, "base_y": y0_cw12, "y1": y1_w12}, dur12 + 0.12)
						b.fire_wave(actions, Vector3(b.pos3.x + cos(ccw_s) * rw, y0_ccw12, b.pos3.z + sin(ccw_s) * rw), Vector3.ZERO, b.dmg(1.05), sec, 1.40, {"mode": "pendulum_arc", "pivot": b.pos3, "a0": ccw_s, "a1": ccw_e, "radius": rw, "dur": dur12, "base_y": y0_ccw12, "y1": y1_w12}, dur12 + 0.12)
					b.emit_slam(actions, b.pos3, 5.2, b.dmg(1.22), 1.9)
					b.emit_slam_3d(actions, b.muzzle_3d(), 5.5, b.dmg(1.15))
					if vfx != null:
						vfx.trigger_hitstop(52)
						vfx.add_trauma(0.82)
						vfx.spawn_shockwave_ring(b.pos3, 15.5, sec, 13.5, false)
					_sfx(audio, "boss_explode", 0.04, -1.5)
			elif b.sub_stage == 2:
				b.skill_col = 10
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.44 * pc
			else:
				b.desired_scale = Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()
