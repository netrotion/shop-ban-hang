class_name BossSkillsS10S12
extends RefCounted

## Handcrafted 36-Skill Combat Module (3 Bosses x 12 Unique Multi-Stage Skills)
##   - S10: boss_s10_leviathan_tidemaster     (Hải Vương Vực Thẳm Thalassor)
##   - S11: boss_s11_eclipse_archbishop_solaris (Đại Tư Tế Nhật Thực Solaris)
##   - S12: boss_s12_aetherion_eternal_architect (Vô Cực Tinh Thần Aetherion)

const S10_LABELS: Array[String] = [
	"THỦY LONG XUNG KÍCH",
	"ĐINH BA SÉT BIỂN",
	"XOÁY NƯỚC ĐẠI DƯƠNG",
	"SÓNG THẦN DÂNG TRÀO",
	"THỦY LÔI ÁP SUẤT SÂU",
	"MẠCH NƯỚC PHUN NGẦM",
	"VÂY LƯNG LỐC NƯỚC",
	"TIẾNG GẦM SÓNG ÂM BIỂN THẲM",
	"PHÓNG ĐINH BA HỒI THỦY",
	"MƯA BÃO SÉT HẢI VƯƠNG",
	"HẢI LONG ẨN SƯƠNG",
	"ĐẠI NỘ HẢI THẦN POSEIDON",
]

const S11_LABELS: Array[String] = [
	"CỘT SÁNG THÁNH PHÁN",
	"THẬP TỰ NHẬT NGUYỆT",
	"LƯ HƯƠNG ĐUNG ĐƯA",
	"HÀO QUANG THỰC NHẬT 16 TIA",
	"TRĂNG LƯỠI LIỀM HỒI QUY",
	"ẢO ẢNH GIÁO HOÀNG",
	"CHUỖI KINH CẦU HÚT NĂNG LƯỢNG",
	"MẶT NẠ LỆ VÀNG",
	"ÁNH HÀO QUANG THIÊU ĐỐT",
	"NGÔI SAO BĂNG NGUYỆT THỰC",
	"PHÚC LÀNH HẮC NHẬT",
	"THÁNH LỄ NHẬT THỰC TOÀN PHẦN",
]

const S12_LABELS: Array[String] = [
	"SÁU CÁNH THIÊN SỨ PHÓNG VŨ",
	"QUỸ ĐẠO SAO THỔ",
	"CHÒM SAO KIẾN TẠO",
	"LỖ ĐEN KỲ DỊ",
	"ĐẠI KIẾM TINH HÀ TRẢM",
	"MƯA SAO CHỔI THIÊN ĐỈNH",
	"CON MẮT THỨ BA TOÀN THẤU",
	"LA BÀN HOÀNG ĐẠO 12 CUNG",
	"BƯỚC NHẢY SIÊU KHÔNG GIAN",
	"TINH VÂN PHÂN TÁCH",
	"CÁNH CỔNG THIÊN GIỚI",
	"BẢN THIẾT KẾ VŨ TRỤ VĨNH HẰNG",
]


static func get_all_labels(boss_id: String) -> Array[String]:
	var src: Array[String] = S12_LABELS
	if boss_id == "boss_s10_leviathan_tidemaster":
		src = S10_LABELS
	elif boss_id == "boss_s11_eclipse_archbishop_solaris":
		src = S11_LABELS
	var out: Array[String] = []
	for lbl in src:
		out.append(lbl)
	return out


static func get_skill_label(boss_id: String, sk: int) -> String:
	var idx: int = clampi(sk, 1, 12) - 1
	if boss_id == "boss_s10_leviathan_tidemaster":
		return S10_LABELS[idx]
	if boss_id == "boss_s11_eclipse_archbishop_solaris":
		return S11_LABELS[idx]
	if boss_id == "boss_s12_aetherion_eternal_architect":
		return S12_LABELS[idx]
	return "TUYỆT KỸ #" + str(sk)


static func start_skill(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var bid: String = String(b.boss_id)
	if bid == "boss_s10_leviathan_tidemaster":
		_start_s10(b, sk, focus_pos, vfx, audio)
	elif bid == "boss_s11_eclipse_archbishop_solaris":
		_start_s11(b, sk, focus_pos, vfx, audio)
	elif bid == "boss_s12_aetherion_eternal_architect":
		_start_s12(b, sk, focus_pos, vfx, audio)
	else:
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
	if bid == "boss_s10_leviathan_tidemaster":
		_step_s10(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
	elif bid == "boss_s11_eclipse_archbishop_solaris":
		_step_s11(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
	elif bid == "boss_s12_aetherion_eternal_architect":
		_step_s12(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
	else:
		b.finish_skill()


# ==============================================================================
# SHARED STRICTLY-TYPED TACTICAL HELPERS
# ==============================================================================

static func _flat_dir(from_p: Vector3, to_p: Vector3) -> Vector3:
	var d: Vector3 = Vector3(to_p.x - from_p.x, 0.0, to_p.z - from_p.z)
	if d.length_squared() < 0.001:
		return Vector3.FORWARD
	return d.normalized()


static func _perp_xz(dir: Vector3) -> Vector3:
	var p: Vector3 = Vector3(-dir.z, 0.0, dir.x)
	if p.length_squared() < 0.001:
		return Vector3.RIGHT
	return p.normalized()


static func _gy(world_map: World3DMap, p: Vector3) -> float:
	if world_map != null:
		return world_map.get_ground_y(p.x, p.z)
	return p.y


static func _sfx(audio: AudioManager, key: String, pitch_var: float = 0.06, vol_db: float = -4.0) -> void:
	if audio != null:
		audio.play_sfx(key, pitch_var, vol_db)


static func _burst(vfx: VfxManager, pos: Vector3, col: Color, cnt: int = 10, spd: float = 6.5, emi: bool = true) -> void:
	if vfx != null:
		vfx.spawn_burst(pos, col, cnt, spd, emi)


static func _ring(vfx: VfxManager, pos: Vector3, max_r: float, col: Color, spd: float = 12.0, harmless: bool = true) -> void:
	if vfx != null:
		vfx.spawn_shockwave_ring(pos, max_r, col, spd, harmless)


static func _dash_lane(vfx: VfxManager, from_p: Vector3, to_p: Vector3, w: float, dur: float) -> void:
	if vfx != null:
		vfx.show_floor_dash_lane(from_p, to_p, w, dur)


static func _trail_afterimage(b: Variant, vfx: VfxManager, col: Color, interval: float = 0.075, life: float = 0.24) -> void:
	if b.afterimage_cd <= 0.0:
		b.afterimage_cd = interval
		b.spawn_afterimage(vfx, col, life)


static func _decel_stop(b: Variant, delta: float, rate: float = 10.0) -> void:
	var v: Vector3 = b.vel3
	b.vel3 = v.lerp(Vector3.ZERO, minf(1.0, delta * rate))


static func _aim_spot(from_p: Vector3, to_p: Vector3, spd: float, y_val: float) -> Vector3:
	var d: Vector3 = Vector3(to_p.x - from_p.x, y_val - from_p.y, to_p.z - from_p.z)
	if d.length_squared() < 0.01:
		return Vector3.FORWARD * spd
	return d.normalized() * spd


static func _focus_c(focus_pos: Vector3) -> Vector3:
	return focus_pos + Vector3(0.0, 0.85, 0.0)


static func _climb_air(
	b: Variant,
	delta: float,
	focus_pos: Vector3,
	world_map: World3DMap,
	offset: float,
	min_h: float,
	max_h: float,
	rate: float = 8.0
) -> void:
	var tgt_h: float = clampf(float(b.target_alt(focus_pos, world_map)) + offset, min_h, max_h)
	b.air_height = lerpf(float(b.air_height), tgt_h, minf(1.0, delta * rate))


# ==============================================================================
# S10: THALASSOR — HẢI VƯƠNG VỰC THẲM (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _start_s10(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var p: float = b.pace()
	var c_aqua: Color = b.pcol()
	var c_storm: Color = b.secondary_color
	var cur_p: Vector3 = b.pos3
	var dir_f: Vector3 = _flat_dir(cur_p, focus_pos)
	var perp_f: Vector3 = _perp_xz(dir_f)
	b.aim_dir = dir_f
	b.face_toward(dir_f)
	b.custom_air_override = true

	match sk:
		1:
			# THỦY LONG XUNG KÍCH: 3 diagonal 3D Duke-Fishron aqua-lunges matching target altitude
			b.sub_step = 3
			b.state_timer = 0.44 * p
			b.skill_floats.append(clampf(focus_pos.y - cur_p.y + 0.5, 0.6, 6.2))
			b.target_pos = focus_pos
			_dash_lane(vfx, cur_p, cur_p + dir_f * 16.0, 2.7, b.state_timer)
			if focus_pos.y - cur_p.y > 1.2:
				b.spawn_beam(vfx, b.muzzle_3d(), _focus_c(focus_pos), 1.55, b.state_timer, c_aqua, 0)
			_burst(vfx, b.muzzle_3d(), c_aqua, 12, 7.2, true)
			_sfx(audio, "boss_roar", 0.05, -3.0)
		2:
			# ĐINH BA SÉT BIỂN: zigzag_bolt Poseidon Trident storm arcs from 3D muzzle
			b.sub_step = 3
			b.state_timer = 0.40 * p
			b.step_cd = 0.04
			b.skill_floats.append(1.0)
			_burst(vfx, b.muzzle_3d(0.4), c_storm, 12, 7.5, true)
			_sfx(audio, "magic", 0.05, -3.5)
		3:
			# XOÁY NƯỚC ĐẠI DƯƠNG: 3D whirlpool pull + sky-rising spiral_expand waterspouts
			b.target_pos = b.clamp_arena(cur_p.lerp(focus_pos, 0.55), 8.0)
			b.state_timer = 0.52 * p
			b.step_cd = 0.04
			b.sub_step = 0
			_ring(vfx, b.target_pos, 8.5, c_aqua, 13.5, true)
			_sfx(audio, "boss_roar", 0.04, -2.5)
		4:
			# SÓNG THẦN DÂNG TRÀO: wide marching wall of sine_slither crests at ground & airborne heights
			var launch_c: Vector3 = b.clamp_arena(focus_pos - dir_f * 10.5, 4.5)
			b.target_pos = launch_c
			b.skill_pts.append(launch_c)
			b.skill_pts.append(perp_f)
			b.sub_step = 2
			b.state_timer = 0.52 * p
			b.spawn_beam(vfx, launch_c - perp_f * 11.5, launch_c + perp_f * 11.5, 2.2, 0.54 * p, c_aqua, 0)
			_sfx(audio, "magic", 0.05, -3.0)
		5:
			# THỦY LÔI ÁP SUẤT SÂU: 8 buoyant lingering_mine bubble-mines rising toward target height
			b.sub_step = 2
			b.state_timer = 0.42 * p
			b.step_cd = 0.04
			b.target_pos = focus_pos
			_burst(vfx, b.muzzle_3d(), c_aqua, 14, 6.8, true)
			_sfx(audio, "magic", 0.06, -3.0)
		6:
			# MẠCH NƯỚC PHUN NGẦM: trident butt slam -> 6 towering hydro-geyser pillars tracking footsteps
			b.sub_step = 6
			b.state_timer = 0.44 * p
			b.step_cd = 0.02
			b.target_pos = focus_pos
			_burst(vfx, b.muzzle_3d(0.6), c_aqua, 10, 6.0, true)
			_sfx(audio, "jump", 0.05, -3.5)
		7:
			# VÂY LƯNG LỐC NƯỚC: twin 3D counter-orbiting waterspout columns rising high into the sky
			var flank_l: Vector3 = b.clamp_arena(focus_pos - perp_f * 6.5, 4.0)
			var flank_r: Vector3 = b.clamp_arena(focus_pos + perp_f * 6.5, 4.0)
			b.skill_pts.append(flank_l)
			b.skill_pts.append(flank_r)
			b.sub_step = 0
			b.state_timer = 0.48 * p
			b.step_cd = 0.02
			_ring(vfx, flank_l, 3.8, c_aqua, 10.5, true)
			_ring(vfx, flank_r, 3.8, c_storm, 10.5, true)
			_sfx(audio, "magic", 0.05, -3.0)
		8:
			# TIẾNG GẦM SÓNG ÂM BIỂN THẲM: 3D spherical sonic blasts + Y-aimed accel_lance hydro-needles
			b.sub_step = 3
			b.state_timer = 0.46 * p
			b.step_cd = 0.02
			_burst(vfx, b.muzzle_3d(), c_aqua, 14, 7.5, true)
			_sfx(audio, "magic", 0.04, -3.0)
		9:
			# PHÓNG ĐINH BA HỒI THỦY: giant 3-lane 3D boomerang trident piercing wave
			b.state_timer = 0.50 * p
			var muz_9: Vector3 = b.muzzle_3d()
			b.target_pos = muz_9
			b.skill_pts.append(dir_f)
			b.skill_pts.append(perp_f)
			var aim_end: Vector3 = _focus_c(focus_pos) + dir_f * 7.5
			for lane_i in range(-1, 2):
				var off_l: Vector3 = perp_f * (float(lane_i) * 2.5)
				b.spawn_beam(vfx, muz_9 + off_l, aim_end + off_l, 1.35, 0.50 * p, c_aqua if lane_i == 0 else c_storm, 0)
			_sfx(audio, "swing", 0.04, -2.5)
		10:
			# MƯA BÃO SÉT HẢI VƯƠNG: 10 diagonal rain_plunge storm-spears + tall pillars + aerial spheres
			b.sub_step = 10
			b.state_timer = 0.46 * p
			b.step_cd = 0.02
			b.target_pos = focus_pos
			_burst(vfx, b.muzzle_3d(1.2), c_storm, 16, 8.8, true)
			_sfx(audio, "boss_roar", 0.06, -3.0)
		11:
			# HẢI LONG ẨN SƯƠNG: vanishes into sea-mist, flashes 3 3D flanks -> sky-lunging corkscrew bite
			b.sub_step = 3
			b.state_timer = 0.36 * p
			b.guard_dmg_mult = 0.55
			b.spawn_afterimage(vfx, c_aqua, 0.45)
			_burst(vfx, b.muzzle_3d(), c_aqua, 16, 7.2, true)
			_sfx(audio, "magic", 0.06, -3.0)
		12:
			# ĐẠI NỘ HẢI THẦN POSEIDON: 3D maelstrom pull + 4 sky-blinks + storm pillars + aerial thunder spheres
			b.sub_step = 4
			b.state_timer = 0.52 * p
			b.step_cd = 0.02
			b.target_pos = b.clamp_arena(focus_pos, 8.0)
			if vfx != null:
				vfx.trigger_hitstop(42)
				vfx.add_trauma(0.55)
				vfx.spawn_transformation_vfx(cur_p, c_aqua, c_storm, 1.45)
			_sfx(audio, "boss_roar", 0.03, -1.5)
		_:
			b.finish_skill()


static func _step_s10(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var p: float = b.pace()
	var c_aqua: Color = b.pcol()
	var c_storm: Color = b.secondary_color
	var cur_p: Vector3 = b.pos3
	var dir_p: Vector3 = _flat_dir(cur_p, focus_pos)
	var perp_p: Vector3 = _perp_xz(dir_p)
	b.state_timer -= delta

	match sk:
		1:
			# THỦY LONG XUNG KÍCH
			if b.sub_stage == 0:
				_decel_stop(b, delta, 12.0)
				b.face_toward(_flat_dir(cur_p, b.target_pos))
				b.skill_col = 8
				_climb_air(b, delta, b.target_pos, world_map, 0.5, 0.6, 6.2, 10.0)
				b.desired_scale = Vector3(1.22, 0.78, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.46 * p
					b.step_cd = 0.04
					var ldir: Vector3 = _flat_dir(cur_p, b.target_pos)
					b.aim_dir = ldir
					var spd1: float = 28.5 if b.phase >= 3 else (25.5 if b.phase == 2 else 22.8)
					b.vel3 = ldir * spd1
					_burst(vfx, b.muzzle_3d(), c_aqua, 12, 8.2, true)
					_sfx(audio, "swing", 0.05, -3.0)
			elif b.sub_stage == 1:
				b.pos3 += b.vel3 * delta
				b.skill_col = 10
				b.desired_scale = Vector3(1.26, 0.88, 1.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 0.6, 6.2, 10.5)
				_trail_afterimage(b, vfx, c_aqua, 0.065, 0.28)
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.11 * p
					var side: Vector3 = _perp_xz(b.aim_dir)
					var orig_l: Vector3 = b.muzzle_3d(-0.2)
					var aim_3d: Vector3 = b.aim_vel(orig_l, focus_pos, 13.0, 0.85)
					var py_s: float = aim_3d.y / 13.0
					var wl: Vector3 = Vector3(side.x - b.aim_dir.x * 0.32, py_s, side.z - b.aim_dir.z * 0.32).normalized() * 13.0
					var wr: Vector3 = Vector3(-side.x - b.aim_dir.x * 0.32, py_s, -side.z - b.aim_dir.z * 0.32).normalized() * 13.0
					b.fire_wave(actions, orig_l, wl, b.dmg(0.75), c_aqua, 1.15, {"mode": "straight"}, 2.1)
					b.fire_wave(actions, orig_l, wr, b.dmg(0.75), c_storm, 1.15, {"mode": "straight"}, 2.1)
				if b.state_timer <= 0.0:
					b.sub_step -= 1
					if b.sub_step > 0:
						b.sub_stage = 0
						b.state_timer = 0.25 * p
						b.target_pos = b.cycle_to_next_target(focus_pos)
						var ndir: Vector3 = _flat_dir(b.pos3, b.target_pos)
						if b.skill_floats.size() > 0:
							b.skill_floats[0] = clampf(float(b.target_alt(b.target_pos, world_map)) + 0.5, 0.6, 6.2)
						_dash_lane(vfx, b.pos3, b.pos3 + ndir * 16.5, 2.7, b.state_timer)
						if float(b.target_alt(b.target_pos, world_map)) > 1.25:
							b.spawn_beam(vfx, b.muzzle_3d(), _focus_c(b.target_pos), 1.55, b.state_timer, c_aqua, 0)
						_sfx(audio, "boss_roar", 0.08, -4.0)
					else:
						b.sub_stage = 2
						b.state_timer = 0.34 * p
						_ring(vfx, b.pos3, 9.5, c_aqua, 13.0, true)
						b.emit_slam_3d(actions, b.muzzle_3d(), 4.4, b.dmg(0.95))
						_sfx(audio, "boss_explode", 0.05, -3.5)
			else:
				_decel_stop(b, delta, 11.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		2:
			# ĐINH BA SÉT BIỂN: zigzag_bolt storm-lightning arcs from 3D muzzle
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.4, 2.05, 5.8, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(0.92, 1.16, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.35 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				var strafe_sgn: float = 1.0 if (b.sub_step % 2 == 0) else -1.0
				b.vel3 = b.vel3.lerp(perp_p * (8.5 * strafe_sgn), minf(1.0, delta * 6.0))
				b.pos3 += b.vel3 * delta
				var base_a2: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4, 1.9, 5.8)
				b.air_height = lerpf(float(b.air_height), base_a2 + sin(b.state_timer * 7.0) * 0.35, minf(1.0, delta * 8.0))
				b.skill_col = 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.36 * p
					var tgt_t: Vector3 = b.cycle_to_next_target(focus_pos)
					var orig_t: Vector3 = b.muzzle_3d(0.25)
					var base_v: Vector3 = b.aim_vel(orig_t, tgt_t, 17.0, 0.85)
					for prong in range(-1, 2):
						var ang_off: float = float(prong) * 0.32
						var pv: Vector3 = base_v.rotated(Vector3.UP, ang_off)
						var zsgn: float = 1.0 if ((prong + b.sub_step) % 2 == 0) else -1.0
						var col_t: Color = c_storm if prong == 0 else c_aqua
						b.fire_wave(actions, orig_t, pv, b.dmg(0.86), col_t, 1.25, {"mode": "zigzag_bolt", "interval": 0.18, "angle": 0.72, "zig_sign": zsgn}, 2.7)
					b.fire_orb(actions, orig_t, base_v.rotated(Vector3.UP, 0.56) * 0.92, b.dmg(0.75), c_storm, 1.15, {"mode": "zigzag_bolt", "interval": 0.22, "angle": 0.86, "zig_sign": 1.0}, 2.6)
					b.fire_orb(actions, orig_t, base_v.rotated(Vector3.UP, -0.56) * 0.92, b.dmg(0.75), c_storm, 1.15, {"mode": "zigzag_bolt", "interval": 0.22, "angle": 0.86, "zig_sign": -1.0}, 2.6)
					_burst(vfx, orig_t, c_storm, 8, 6.2, true)
					_sfx(audio, "swing", 0.08, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * p
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		3:
			# XOÁY NƯỚC ĐẠI DƯƠNG: 3D vortex suction + climbing spiral_expand waterspout arms
			if b.sub_stage == 0:
				b.pos3 = b.pos3.lerp(b.target_pos, minf(1.0, delta * 6.0))
				_climb_air(b, delta, focus_pos, world_map, 0.4, 1.5, 5.4, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 0.86, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 2.15 * p
					b.step_cd = 0.02
					b.spawn_sigil(vfx, world_map, b.target_pos, 5.8, 2.0 * p, c_aqua, 0, false)
					_sfx(audio, "magic", 0.04, -2.5)
			elif b.sub_stage == 1:
				b.spiral_angle += delta * 5.2
				var orbit_p: Vector3 = b.target_pos + Vector3(cos(b.spiral_angle) * 2.0, 0.0, sin(b.spiral_angle) * 2.0)
				b.pos3 = b.pos3.lerp(orbit_p, minf(1.0, delta * 9.0))
				var base_a3: float = clampf(float(b.target_alt(focus_pos, world_map)) * 0.65 + 1.25, 1.25, 5.4)
				b.air_height = base_a3 + sin(b.spiral_angle * 2.0) * 0.35
				b.face_toward(Vector3(-sin(b.spiral_angle), 0.0, cos(b.spiral_angle)))
				b.skill_col = 9 + (int(floor(b.spiral_angle * 2.0)) % 2)
				_trail_afterimage(b, vfx, c_aqua, 0.09, 0.22)
				var gy_w: float = _gy(world_map, b.target_pos)
				var vortex_c3: Vector3 = Vector3(b.target_pos.x, gy_w + clampf(float(b.target_alt(focus_pos, world_map)) * 0.55 + 1.2, 1.2, 5.2), b.target_pos.z)
				b.emit_pull_push_3d(actions, vortex_c3, 18.5, 7.8, 0.88)
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.28 * p
					b.sub_step += 1
					var spin_dir: float = 3.4 if (b.sub_step % 2 == 0) else -3.4
					var climb_v: float = clampf(float(b.target_alt(focus_pos, world_map)) * 0.72, 1.4, 4.2)
					for arm in range(3):
						var a0: float = b.spiral_angle + float(arm) * (TAU / 3.0)
						var sp_orig: Vector3 = Vector3(b.target_pos.x + cos(a0) * 1.9, gy_w + 0.82, b.target_pos.z + sin(a0) * 1.9)
						var kin_w: Dictionary = {
							"mode": "spiral_expand",
							"center": b.target_pos,
							"angle": a0,
							"radius": 2.0,
							"ang_vel": spin_dir,
							"rad_vel": 3.8,
							"base_y": gy_w + 0.82,
							"y_osc": 0.35,
							"climb_vel": climb_v,
						}
						b.fire_wave(actions, sp_orig, Vector3(cos(a0), 0.0, sin(a0)) * 9.0, b.dmg(0.80), c_aqua if arm != 2 else c_storm, 1.25, kin_w, 2.7)
					_ring(vfx, b.target_pos, 7.2, c_aqua, 9.5, true)
					_sfx(audio, "swing", 0.08, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * p
					var end_v3: Vector3 = Vector3(b.target_pos.x, _gy(world_map, b.target_pos) + clampf(float(b.target_alt(focus_pos, world_map)) * 0.5 + 1.2, 1.2, 5.2), b.target_pos.z)
					b.emit_slam_3d(actions, end_v3, 5.2, b.dmg(0.95))
					_ring(vfx, b.target_pos, 13.0, c_storm, 14.0, false)
					_sfx(audio, "boss_explode", 0.04, -3.0)
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		4:
			# SÓNG THẦN DÂNG TRÀO: wide marching wall of sine_slither crests at ground AND airborne focus_pos.y + 0.6
			var launch_c: Vector3 = b.skill_pts[0] if b.skill_pts.size() > 0 else b.pos3
			var wall_r: Vector3 = b.skill_pts[1] if b.skill_pts.size() > 1 else perp_p
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				b.pos3 = b.pos3.lerp(launch_c, minf(1.0, delta * 7.5))
				_climb_air(b, delta, focus_pos, world_map, 0.5, 1.65, 5.6, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(1.18, 0.88, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.05 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				b.skill_col = 10
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.48 * p
					var fwd_w: Vector3 = _flat_dir(launch_c, focus_pos)
					var ph_shift: float = 0.0 if (b.sub_step == 1) else PI
					var air_t: bool = b.is_target_airborne(focus_pos, world_map, 1.25)
					for col_i in range(-4, 5):
						var lane_off: Vector3 = wall_r * (float(col_i) * 2.55)
						var spawn_xz: Vector3 = b.clamp_arena(launch_c + lane_off, 2.5)
						var gy_c: float = _gy(world_map, spawn_xz)
						var is_high: bool = ((col_i + b.sub_step) % 2 == 0)
						var h_y: float = gy_c + (2.35 if is_high else 0.78)
						var w_orig: Vector3 = Vector3(spawn_xz.x, h_y, spawn_xz.z)
						var kin_s: Dictionary = {
							"mode": "sine_slither",
							"freq": 6.8 if not is_high else 7.4,
							"amp": 1.30,
							"phase": ph_shift + float(col_i) * 0.55,
							"vertical": is_high,
						}
						var w_col: Color = c_storm if (absi(col_i) == 4) else c_aqua
						b.fire_wave(actions, w_orig, fwd_w * 13.8, b.dmg(0.85), w_col, 1.32, kin_s, 2.75)
						if air_t and (col_i % 2 == 0):
							var sky_y: float = clampf(focus_pos.y + 0.6, gy_c + 2.4, gy_c + 10.5)
							var sky_orig: Vector3 = Vector3(spawn_xz.x, sky_y, spawn_xz.z)
							var sky_kin: Dictionary = {
								"mode": "sine_slither",
								"freq": 7.2,
								"amp": 1.18,
								"phase": ph_shift + float(col_i) * 0.45,
								"vertical": true,
							}
							b.fire_wave(actions, sky_orig, fwd_w * 14.4, b.dmg(0.84), c_storm, 1.30, sky_kin, 2.75)
					_burst(vfx, b.muzzle_3d(), c_aqua, 12, 8.0, true)
					_sfx(audio, "boss_roar", 0.06, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.32 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		5:
			# THỦY LÔI ÁP SUẤT SÂU: 8 buoyant lingering_mine bubble-mines rising toward focus_pos.y with spherical_3d
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.4, 5.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.95 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				b.vel3 = b.vel3.lerp(perp_p * 7.5, minf(1.0, delta * 5.0))
				b.pos3 += b.vel3 * delta
				b.skill_col = 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.40 * p
					var ctr_m: Vector3 = focus_pos
					var rot_o: float = 0.0 if (b.sub_step == 1) else (PI * 0.25)
					for mi in range(4):
						var ma: float = rot_o + float(mi) * (TAU / 4.0)
						var drop_spot: Vector3 = b.clamp_arena(ctr_m + Vector3(cos(ma) * 4.4, 0.0, sin(ma) * 4.4), 3.0)
						var gy_m: float = _gy(world_map, drop_spot)
						b.spawn_sigil(vfx, world_map, drop_spot, 1.55, 0.65, c_aqua, 0, false)
						var start_ym: float = clampf(maxf(gy_m + 0.65, focus_pos.y - 1.55), gy_m + 0.65, gy_m + 8.5)
						var rise_spd: float = clampf((focus_pos.y + 0.65 - start_ym) / 1.35, 0.85, 2.6)
						var m_orig: Vector3 = Vector3(drop_spot.x, start_ym, drop_spot.z)
						var m_vel: Vector3 = Vector3(cos(ma) * 2.4, 0.4, sin(ma) * 2.4)
						var kin_m: Dictionary = {
							"mode": "lingering_mine",
							"rise_speed": rise_spd,
							"burst_count": 6,
							"burst_speed": 12.6,
							"spherical_3d": true,
						}
						b.fire_orb(actions, m_orig, m_vel, b.dmg(0.88), c_aqua if (mi % 2 == 0) else c_storm, 1.35, kin_m, 1.95)
					if b.sub_step == 0 and b.is_target_airborne(focus_pos, world_map, 1.25):
						b.spawn_aerial_aoe(vfx, world_map, _focus_c(focus_pos), 2.55, 0.78 * p, c_aqua, b.dmg(0.88))
					_sfx(audio, "mine_hit", 0.06, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.45 * p
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		6:
			# MẠCH NƯỚC PHUN NGẦM: strikes trident butt -> 6 towering hydro-geyser pillars tracking footsteps
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.7, 2.8, 5.8, 9.0)
				b.skill_col = 8
				b.desired_scale = Vector3(0.90, 1.20, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.air_height = 0.35
					b.state_timer = 1.65 * p
					b.step_cd = 0.01
					if vfx != null:
						vfx.add_trauma(0.32)
					_ring(vfx, b.pos3, 6.5, c_aqua, 12.0, true)
					_sfx(audio, "boss_explode", 0.04, -3.0)
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 12.0)
				b.air_height = lerpf(float(b.air_height), 0.35 + absf(sin(b.state_timer * 14.0)) * 0.65, minf(1.0, delta * 12.0))
				b.skill_col = 10 if (b.sub_step % 2 == 0) else 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.25 * p
					var trk_p: Vector3 = b.cycle_to_next_target(focus_pos)
					var lead_v: Vector3 = _flat_dir(b.target_pos, trk_p)
					var spot_g: Vector3 = b.clamp_arena(trk_p + lead_v * (1.2 + float(5 - b.sub_step) * 0.25), 3.0)
					b.target_pos = trk_p
					b.spawn_tall_sigil(vfx, world_map, spot_g, 2.35, 0.78 * p, c_aqua if (b.sub_step % 2 == 0) else c_storm, b.dmg(0.92), 10.2)
					var g_orig: Vector3 = b.muzzle_3d()
					var drop_v: Vector3 = _aim_spot(g_orig, spot_g, 12.2, maxf(g_orig.y + 4.8, trk_p.y + 3.2))
					b.fire_orb(actions, g_orig, drop_v, b.dmg(0.72), c_aqua, 1.05, {"mode": "gravity_bounce", "grav": 23.0, "bounces": 1, "restitution": 0.72, "splash_count": 3, "splash_speed": 10.5, "spherical_3d": true}, 2.4)
					_sfx(audio, "block_break", 0.06, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.32 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		7:
			# VÂY LƯNG LỐC NƯỚC: Twin 3D Water-Tornadoes pulling in 3D + rising sky-high
			var fl_l: Vector3 = b.skill_pts[0] if b.skill_pts.size() > 0 else (focus_pos - perp_p * 6.0)
			var fl_r: Vector3 = b.skill_pts[1] if b.skill_pts.size() > 1 else (focus_pos + perp_p * 6.0)
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 2.35, 5.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.95 * p
					b.step_cd = 0.01
					_sfx(audio, "boss_roar", 0.05, -3.0)
			elif b.sub_stage == 1:
				b.spiral_angle += delta * 4.4
				b.vel3 = b.vel3.lerp(Vector3(cos(b.spiral_angle), 0.0, sin(b.spiral_angle)) * 6.5, minf(1.0, delta * 6.0))
				b.pos3 += b.vel3 * delta
				var base_a7: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.45, 2.45, 5.8)
				b.air_height = base_a7 + sin(b.spiral_angle * 1.5) * 0.35
				b.skill_col = 9 + (int(floor(b.spiral_angle)) % 2)
				var gy_l: float = _gy(world_map, fl_l)
				var gy_r: float = _gy(world_map, fl_r)
				var v_alt: float = clampf(float(b.target_alt(focus_pos, world_map)) * 0.65 + 1.4, 1.4, 5.8)
				b.emit_pull_push_3d(actions, Vector3(fl_l.x, gy_l + v_alt, fl_l.z), 11.5, 5.5, 0.85)
				b.emit_pull_push_3d(actions, Vector3(fl_r.x, gy_r + v_alt, fl_r.z), 11.5, 5.5, 0.85)
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.18 * p
					b.sub_step += 1
					var layer_i: int = b.sub_step % 3
					var h_off: float = 0.72 + float(layer_i) * 0.95
					var climb_t: float = clampf(float(b.target_alt(focus_pos, world_map)) * 0.72, 1.4, 4.2)
					var ang_l: float = b.spiral_angle + float(layer_i) * 1.1
					var ang_r: float = -b.spiral_angle + float(layer_i) * 1.1
					var kin_l: Dictionary = {"mode": "spiral_expand", "center": fl_l, "angle": ang_l, "radius": 1.4, "ang_vel": 4.4, "rad_vel": 2.4, "base_y": gy_l + h_off, "y_osc": 0.28, "climb_vel": climb_t}
					var kin_r: Dictionary = {"mode": "spiral_expand", "center": fl_r, "angle": ang_r, "radius": 1.4, "ang_vel": -4.4, "rad_vel": 2.4, "base_y": gy_r + h_off, "y_osc": 0.28, "climb_vel": climb_t}
					b.fire_wave(actions, Vector3(fl_l.x + cos(ang_l) * 1.4, gy_l + h_off, fl_l.z + sin(ang_l) * 1.4), Vector3(cos(ang_l), 0.0, sin(ang_l)) * 8.0, b.dmg(0.78), c_aqua, 1.22, kin_l, 2.3)
					b.fire_wave(actions, Vector3(fl_r.x + cos(ang_r) * 1.4, gy_r + h_off, fl_r.z + sin(ang_r) * 1.4), Vector3(cos(ang_r), 0.0, sin(ang_r)) * 8.0, b.dmg(0.78), c_storm, 1.22, kin_r, 2.3)
					_burst(vfx, Vector3(fl_l.x, gy_l + h_off + climb_t * 0.4, fl_l.z), c_aqua, 5, 5.2, true)
					_burst(vfx, Vector3(fl_r.x, gy_r + h_off + climb_t * 0.4, fl_r.z), c_storm, 5, 5.2, true)
					_sfx(audio, "swing", 0.10, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * p
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		8:
			# TIẾNG GẦM SÓNG ÂM BIỂN THẲM: 3D spherical sonic slam + Y-aimed accel_lance hydro-needles
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.3, 0.65, 5.6, 9.0)
				b.skill_col = 8
				b.desired_scale = Vector3(1.24, 0.78, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.55 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.3, 0.65, 5.6, 8.0)
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.46 * p
					b.skill_col = 11
					b.desired_scale = Vector3(1.22, 1.18, 1.0)
					var ring_col: Color = c_aqua if (b.sub_step % 2 == 0) else c_storm
					var spd_ring: float = 16.0 + float(2 - b.sub_step) * 1.6
					_ring(vfx, b.pos3, 18.5, ring_col, spd_ring, false)
					b.emit_slam_3d(actions, b.muzzle_3d(), 7.5, b.dmg(0.95))
					if vfx != null:
						vfx.add_trauma(0.28)
					_sfx(audio, "boss_roar", 0.06, -2.5)
					var n_orig: Vector3 = b.muzzle_3d(0.15)
					var aim_n: Vector3 = b.aim_vel(n_orig, focus_pos, 10.0, 0.85)
					for ni in range(-3, 4):
						var n_vel: Vector3 = aim_n.rotated(Vector3.UP, float(ni) * 0.16)
						b.fire_orb(actions, n_orig, n_vel, b.dmg(0.76), ring_col, 1.02, {"mode": "accel_lance", "accel": 28.0, "max_speed": 31.0}, 2.4)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		9:
			# PHÓNG ĐINH BA HỒI THỦY: giant 3-lane 3D boomerang trident piercing wave from muzzle_3d
			var throw_d: Vector3 = b.skill_pts[0] if b.skill_pts.size() > 0 else dir_p
			var throw_p: Vector3 = b.skill_pts[1] if b.skill_pts.size() > 1 else perp_p
			if b.sub_stage == 0:
				_decel_stop(b, delta, 11.0)
				b.face_toward(throw_d)
				_climb_air(b, delta, focus_pos, world_map, 0.4, 1.55, 5.8, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(0.90, 1.14, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.65 * p
					b.step_cd = 0.45 * p
					b.sub_step = 1
					var ret_anchor: Vector3 = b.muzzle_3d()
					b.target_pos = ret_anchor
					for lane_i in range(-1, 2):
						var l_off: Vector3 = throw_p * (float(lane_i) * 2.5)
						var orig_b: Vector3 = ret_anchor + l_off
						var vel_b: Vector3 = b.aim_vel(orig_b, focus_pos + l_off * 0.4, 21.5, 0.85)
						var kin_b: Dictionary = {
							"mode": "boomerang",
							"out_time": 0.68,
							"hover_time": 0.24,
							"return_pos": ret_anchor + l_off * 0.45,
							"return_speed": 23.0,
						}
						b.fire_wave(actions, orig_b, vel_b, b.dmg(0.95), c_aqua if lane_i == 0 else c_storm, 1.58, kin_b, 2.5)
					_burst(vfx, ret_anchor, c_aqua, 14, 7.5, true)
					_sfx(audio, "swing", 0.04, -2.0)
			elif b.sub_stage == 1:
				b.vel3 = b.vel3.lerp(throw_p * 5.2, minf(1.0, delta * 5.0))
				b.pos3 += b.vel3 * delta
				b.face_toward(dir_p)
				b.skill_col = 10
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step = 0
					var bw_orig: Vector3 = b.muzzle_3d(0.1)
					for s_i in range(-1, 2):
						var sv: Vector3 = b.aim_vel(bw_orig, focus_pos, 13.0, 0.85).rotated(Vector3.UP, float(s_i) * 0.34)
						b.fire_orb(actions, bw_orig, sv, b.dmg(0.72), c_aqua, 1.10, {"mode": "sine_slither", "freq": 8.0, "amp": 1.1, "vertical": false}, 2.3)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * p
					_ring(vfx, b.pos3, 7.5, c_storm, 11.0, true)
					_sfx(audio, "mine_hit", 0.05, -3.5)
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		10:
			# MƯA BÃO SÉT HẢI VƯƠNG: 10 storm-spears + 10.6m tall storm-lightning pillars + aerial thunder spheres
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 1.4, 4.1, 6.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.65 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				b.vel3 = b.vel3.lerp(perp_p * 6.5, minf(1.0, delta * 5.0))
				b.pos3 += b.vel3 * delta
				var base_a10: float = clampf(float(b.target_alt(focus_pos, world_map)) + 1.4, 4.0, 6.8)
				b.air_height = base_a10 + sin(b.state_timer * 6.0) * 0.3
				b.skill_col = 9 + (b.sub_step % 2)
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.14 * p
					var tgt_s: Vector3 = b.cycle_to_next_target(focus_pos)
					var scatter_a: float = float(b.sub_step) * 0.92
					var scatter_r: float = randf_range(0.4, 3.8)
					var imp_p: Vector3 = b.clamp_arena(tgt_s + Vector3(cos(scatter_a) * scatter_r, 0.0, sin(scatter_a) * scatter_r), 3.0)
					if b.sub_step % 2 == 0:
						b.spawn_tall_sigil(vfx, world_map, imp_p, 1.95, 0.62 * p, c_storm, b.dmg(0.86), 10.6)
					else:
						b.spawn_sigil(vfx, world_map, imp_p, 1.85, 0.56, c_aqua, 0, false)
					if b.sub_step == 9 or b.sub_step == 5 or b.sub_step == 1:
						b.spawn_aerial_aoe(vfx, world_map, _focus_c(tgt_s), 2.75, 0.66 * p, c_storm, b.dmg(0.88))
					var gy_imp: float = _gy(world_map, imp_p)
					var cloud_h: float = maxf(12.5, tgt_s.y - gy_imp + 10.5)
					var cloud_off: Vector3 = -dir_p * 6.5 + perp_p * randf_range(-2.2, 2.2) + Vector3(0.0, cloud_h, 0.0)
					var sky_orig: Vector3 = Vector3(imp_p.x, gy_imp, imp_p.z) + cloud_off
					var plunge_dir: Vector3 = (Vector3(imp_p.x, gy_imp + 0.3, imp_p.z) - sky_orig).normalized()
					var kin_r: Dictionary = {"mode": "rain_plunge", "grav": 16.5, "splash_count": 4, "splash_speed": 11.4, "spherical_3d": true}
					b.fire_orb(actions, sky_orig, plunge_dir * 16.5, b.dmg(0.84), c_storm if (b.sub_step % 2 == 0) else c_aqua, 1.24, kin_r, 2.5)
					_sfx(audio, "swing", 0.10, -4.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * p
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		11:
			# HẢI LONG ẨN SƯƠNG: sea-mist vanish -> 3 3D flank flashes -> sky-lunging corkscrew bite + 3D splash
			if b.sub_stage == 0:
				_decel_stop(b, delta, 12.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 0.6, 6.2, 9.0)
				b.desired_scale = Vector3(0.28, 0.32, 1.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					if b.sub_step > 0:
						b.sub_step -= 1
						var tgt_m: Vector3 = b.cycle_to_next_target(focus_pos)
						var flank_a: float = atan2(-dir_p.z, -dir_p.x) + float(b.sub_step - 1) * 1.95
						b.spawn_afterimage(vfx, c_aqua, 0.35)
						b.pos3 = b.clamp_arena(tgt_m + Vector3(cos(flank_a) * 7.5, 0.0, sin(flank_a) * 7.5), 3.5)
						b.air_height = clampf(float(b.target_alt(tgt_m, world_map)) + 0.5, 0.6, 6.2)
						b.face_toward(_flat_dir(b.pos3, tgt_m))
						_burst(vfx, b.muzzle_3d(), c_aqua, 10, 6.2, true)
						var mist_orig: Vector3 = b.muzzle_3d(0.1)
						for mi in range(-1, 2):
							var mv: Vector3 = b.aim_vel(mist_orig, tgt_m, 15.0, 0.85).rotated(Vector3.UP, float(mi) * 0.24)
							b.fire_orb(actions, mist_orig, mv, b.dmg(0.76), c_aqua, 1.08, {"mode": "straight"}, 2.1)
						_sfx(audio, "magic", 0.08, -3.5)
						if b.sub_step == 0:
							b.sub_stage = 1
							b.state_timer = 0.32 * p
							b.target_pos = tgt_m
							_dash_lane(vfx, b.pos3, tgt_m + _flat_dir(b.pos3, tgt_m) * 4.0, 2.6, b.state_timer)
							if float(b.target_alt(tgt_m, world_map)) > 1.25:
								b.spawn_beam(vfx, b.muzzle_3d(), _focus_c(tgt_m), 1.65, b.state_timer, c_aqua, 0)
						else:
							b.state_timer = 0.34 * p
			elif b.sub_stage == 1:
				b.desired_scale = Vector3(0.95, 0.95, 1.0)
				b.face_toward(_flat_dir(b.pos3, b.target_pos))
				_climb_air(b, delta, b.target_pos, world_map, 0.5, 0.6, 6.2, 10.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.38 * p
					b.guard_dmg_mult = 1.0
					var bite_dir: Vector3 = _flat_dir(b.pos3, b.target_pos)
					b.vel3 = bite_dir * 29.5
					_burst(vfx, b.muzzle_3d(), c_storm, 14, 7.8, true)
					_sfx(audio, "boss_roar", 0.05, -2.5)
			elif b.sub_stage == 2:
				b.pos3 += b.vel3 * delta
				_climb_air(b, delta, focus_pos, world_map, 0.5, 0.6, 6.2, 11.0)
				b.desired_scale = Vector3(1.28, 0.90, 1.0)
				b.skill_col = 10
				_trail_afterimage(b, vfx, c_storm, 0.055, 0.28)
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.36 * p
					b.emit_slam_3d(actions, b.muzzle_3d(), 4.8, b.dmg(1.05))
					_ring(vfx, b.pos3, 12.0, c_aqua, 13.5, false)
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 8, 12.8, b.dmg(0.75), c_aqua, 1.15, {"mode": "straight"}, 2.1, false)
					_sfx(audio, "boss_explode", 0.04, -2.5)
			else:
				_decel_stop(b, delta, 11.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		12:
			# ĐẠI NỘ HẢI THẦN POSEIDON (Ultimate): 3D maelstrom + sky-blinks + 10.6m storm pillars + aerial thunder spheres
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.75, 6.2, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 1.14, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.34 * p
					b.spawn_tall_sigil(vfx, world_map, b.target_pos, 5.2, 1.75 * p, c_aqua, b.dmg(0.92), 10.6)
					var b_ang: float = randf_range(0.0, TAU)
					b.pos3 = b.clamp_arena(focus_pos + Vector3(cos(b_ang) * 9.0, 0.0, sin(b_ang) * 9.0), 3.5)
					b.air_height = clampf(float(b.target_alt(focus_pos, world_map)) + 0.5, 0.8, 6.2)
					b.aim_dir = _flat_dir(b.pos3, focus_pos)
					b.vel3 = b.aim_dir * 30.5
					_dash_lane(vfx, b.pos3, b.pos3 + b.aim_dir * 16.0, 2.8, 0.34 * p)
					_sfx(audio, "swing", 0.04, -2.0)
			elif b.sub_stage == 1:
				var gy_u: float = _gy(world_map, b.target_pos)
				var vortex_u: Vector3 = Vector3(b.target_pos.x, gy_u + clampf(float(b.target_alt(focus_pos, world_map)) * 0.55 + 1.2, 1.2, 5.4), b.target_pos.z)
				b.emit_pull_push_3d(actions, vortex_u, 19.0, 7.2, 0.88)
				b.pos3 += b.vel3 * delta
				_climb_air(b, delta, focus_pos, world_map, 0.45, 0.8, 6.2, 10.0)
				b.face_toward(b.aim_dir)
				b.skill_col = 10
				_trail_afterimage(b, vfx, c_storm, 0.055, 0.30)
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.14 * p
					var p_u: Vector3 = _perp_xz(b.aim_dir)
					var o_u: Vector3 = b.muzzle_3d()
					var py_u: float = b.aim_vel(o_u, focus_pos, 13.0, 0.85).y / 13.0
					b.fire_orb(actions, o_u, Vector3(p_u.x, py_u, p_u.z).normalized() * 13.2, b.dmg(0.75), c_storm, 1.15, {"mode": "zigzag_bolt", "interval": 0.18, "angle": 0.72, "zig_sign": 1.0}, 2.3)
					b.fire_orb(actions, o_u, Vector3(-p_u.x, py_u, -p_u.z).normalized() * 13.2, b.dmg(0.75), c_aqua, 1.15, {"mode": "zigzag_bolt", "interval": 0.18, "angle": 0.72, "zig_sign": -1.0}, 2.3)
				if b.state_timer <= 0.0:
					b.sub_step -= 1
					if b.sub_step > 0:
						var next_t: Vector3 = b.cycle_to_next_target(focus_pos)
						var na: float = float(b.sub_step) * 1.65 + randf_range(-0.35, 0.35)
						b.spawn_afterimage(vfx, c_aqua, 0.34)
						b.pos3 = b.clamp_arena(next_t + Vector3(cos(na) * 8.8, 0.0, sin(na) * 8.8), 3.5)
						b.air_height = clampf(float(b.target_alt(next_t, world_map)) + 0.5, 0.8, 6.2)
						b.aim_dir = _flat_dir(b.pos3, next_t)
						b.vel3 = b.aim_dir * 31.0
						b.state_timer = 0.32 * p
						_burst(vfx, b.muzzle_3d(), c_storm, 10, 7.2, true)
						_sfx(audio, "swing", 0.06, -2.5)
					else:
						b.sub_stage = 2
						b.state_timer = 0.55 * p
						b.vel3 = Vector3.ZERO
						b.air_height = clampf(float(b.target_alt(focus_pos, world_map)) + 0.6, 1.9, 6.2)
						var n_orig: Vector3 = b.muzzle_3d()
						var f_dir: Vector3 = _flat_dir(b.pos3, focus_pos)
						var f_perp: Vector3 = _perp_xz(f_dir)
						b.spawn_aerial_aoe(vfx, world_map, _focus_c(focus_pos), 3.4, 0.66 * p, c_storm, b.dmg(1.02))
						b.spawn_tall_sigil(vfx, world_map, focus_pos - f_perp * 3.8, 2.15, 0.66 * p, c_aqua, b.dmg(0.95), 10.6)
						b.spawn_tall_sigil(vfx, world_map, focus_pos + f_perp * 3.8, 2.15, 0.66 * p, c_storm, b.dmg(0.95), 10.6)
						var air_t12: bool = b.is_target_airborne(focus_pos, world_map, 1.25)
						for wi in range(-4, 5):
							var w_pos: Vector3 = b.clamp_arena(b.pos3 + f_perp * (float(wi) * 2.2), 2.5)
							var gy_w12: float = _gy(world_map, w_pos)
							var is_v: bool = (wi % 2 == 0)
							w_pos.y = gy_w12 + (2.15 if is_v else 0.80)
							b.fire_wave(actions, w_pos, f_dir * 14.2, b.dmg(0.86), c_aqua, 1.32, {"mode": "sine_slither", "freq": 7.0, "amp": 1.25, "phase": float(wi) * 0.5, "vertical": is_v}, 2.6)
							if air_t12 and (wi % 2 == 0):
								var sky_w12: Vector3 = Vector3(w_pos.x, clampf(focus_pos.y + 0.6, gy_w12 + 2.4, gy_w12 + 10.5), w_pos.z)
								b.fire_wave(actions, sky_w12, f_dir * 14.6, b.dmg(0.86), c_storm, 1.32, {"mode": "sine_slither", "freq": 7.2, "amp": 1.15, "phase": float(wi) * 0.5, "vertical": true}, 2.6)
						b.fire_radial_3d(actions, n_orig, focus_pos, 12, 10.2, b.dmg(0.92), c_storm, 1.28, {"mode": "accel_lance", "accel": 26.0, "max_speed": 29.0}, 2.4, true)
						b.emit_slam_3d(actions, n_orig, 5.4, b.dmg(0.95))
						_ring(vfx, b.pos3, 18.0, c_storm, 14.8, false)
						if vfx != null:
							vfx.add_trauma(0.45)
						_sfx(audio, "boss_explode", 0.04, -1.5)
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()


# ==============================================================================
# S11: SOLARIS — ĐẠI TƯ TẾ NHẬT THỰC (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _start_s11(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var p: float = b.pace()
	var c_gold: Color = b.pcol()
	var c_cyan: Color = b.secondary_color
	var cur_p: Vector3 = b.pos3
	var dir_f: Vector3 = _flat_dir(cur_p, focus_pos)
	var perp_f: Vector3 = _perp_xz(dir_f)
	b.aim_dir = dir_f
	b.face_toward(dir_f)
	b.custom_air_override = true

	match sk:
		1:
			# CỘT SÁNG THÁNH PHÁN: 5 sequential 11.2m divine sun-pillar sigils boxing in player
			b.sub_step = 5
			b.state_timer = 0.44 * p
			b.step_cd = 0.02
			b.skill_pts.append(b.clamp_arena(focus_pos + Vector3(3.2, 0.0, 0.0), 3.0))
			b.skill_pts.append(b.clamp_arena(focus_pos + Vector3(-3.2, 0.0, 0.0), 3.0))
			b.skill_pts.append(b.clamp_arena(focus_pos + Vector3(0.0, 0.0, 3.2), 3.0))
			b.skill_pts.append(b.clamp_arena(focus_pos + Vector3(0.0, 0.0, -3.2), 3.0))
			b.skill_pts.append(b.clamp_arena(focus_pos, 3.0))
			_burst(vfx, b.muzzle_3d(0.6), c_gold, 12, 6.8, true)
			_sfx(audio, "magic", 0.05, -3.0)
		2:
			# THẬP TỰ NHẬT NGUYỆT: True 3D inclined Solar + & Lunar x lasers + aerial sun-spheres
			var ctr_x: Vector3 = b.clamp_arena(cur_p.lerp(focus_pos, 0.55), 11.0)
			var prev_y: float = maxf(cur_p.y + 1.2, focus_pos.y + 0.85)
			var ctr_prev: Vector3 = Vector3(ctr_x.x, prev_y, ctr_x.z)
			b.target_pos = ctr_prev
			b.skill_floats.append(0.0)
			b.skill_floats.append(PI * 0.25)
			b.state_timer = 0.56 * p
			b.step_cd = 0.02
			for s_i in range(2):
				var sa: float = float(s_i) * (PI * 0.5)
				var s_dir: Vector3 = Vector3(cos(sa), 0.22 if s_i == 0 else -0.22, sin(sa)).normalized()
				b.spawn_beam(vfx, ctr_prev - s_dir * 14.5, ctr_prev + s_dir * 14.5, 1.35, 0.56 * p, c_gold, 0)
				var la: float = PI * 0.25 + float(s_i) * (PI * 0.5)
				var l_dir: Vector3 = Vector3(cos(la), -0.24 if s_i == 0 else 0.24, sin(la)).normalized()
				b.spawn_beam(vfx, ctr_prev - l_dir * 14.5, ctr_prev + l_dir * 14.5, 1.35, 0.56 * p, c_cyan, 0)
			_sfx(audio, "magic", 0.04, -2.5)
		3:
			# LƯ HƯƠNG ĐUNG ĐƯA: twin burning eclipse thuribles in diagonal 3D pendulum_arc sweeps
			b.sub_step = 2
			b.state_timer = 0.46 * p
			b.step_cd = 0.02
			b.target_pos = b.clamp_arena(cur_p.lerp(focus_pos, 0.50), 6.0)
			_burst(vfx, b.muzzle_3d(0.2), c_gold, 12, 6.5, true)
			_sfx(audio, "swing", 0.05, -3.0)
		4:
			# HÀO QUANG THỰC NHẬT 16 TIA: 16 3D-radial halt_and_snipe golden corona spears
			b.sub_step = 2
			b.state_timer = 0.44 * p
			b.step_cd = 0.02
			_ring(vfx, cur_p, 6.5, c_gold, 11.5, true)
			_sfx(audio, "boss_roar", 0.06, -3.0)
		5:
			# TRĂNG LƯỠI LIỀM HỒI QUY: curved 3D boomerang cyan crescent moons from muzzle_3d
			b.sub_step = 2
			b.state_timer = 0.42 * p
			b.step_cd = 0.02
			var muz_5: Vector3 = b.muzzle_3d()
			_burst(vfx, muz_5 + perp_f * 3.0, c_cyan, 10, 6.2, true)
			_burst(vfx, muz_5 - perp_f * 3.0, c_cyan, 10, 6.2, true)
			_sfx(audio, "magic", 0.05, -3.0)
		6:
			# ẢO ẢNH GIÁO HOÀNG: 3 golden-shadow mirage afterimages converging 3D sun-beams at target height
			var base_a: float = atan2(dir_f.z, dir_f.x)
			for vi in range(3):
				var va: float = base_a + float(vi) * (TAU / 3.0)
				var vp: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(va) * 8.6, 0.0, sin(va) * 8.6), 3.5)
				b.skill_pts.append(vp)
				b.spawn_sigil(vfx, null, vp, 1.5, 0.70 * p, c_gold, 0, false)
			b.sub_step = 0
			b.state_timer = 0.36 * p
			b.target_pos = focus_pos
			_sfx(audio, "magic", 0.06, -3.0)
		7:
			# CHUỖI KINH CẦU HÚT NĂNG LƯỢNG: 3D energy siphon pulling winged players + aerial nexus sphere
			b.target_pos = b.clamp_arena(focus_pos, 9.0)
			b.state_timer = 0.48 * p
			b.sub_step = 2
			b.step_cd = 0.02
			_ring(vfx, b.target_pos, 10.5, c_gold, 15.0, true)
			_sfx(audio, "magic", 0.04, -3.0)
		8:
			# MẶT NẠ LỆ VÀNG: 8 3D-aimed gravity_bounce molten gold teardrops + radial burst
			b.sub_step = 8
			b.state_timer = 0.42 * p
			b.step_cd = 0.02
			_burst(vfx, b.muzzle_3d(0.4), c_gold, 12, 6.8, true)
			_sfx(audio, "mine_hit", 0.05, -3.5)
		9:
			# ÁNH HÀO QUANG THIÊU ĐỐT: 4 rhythmic flare bands + inclined 3D cross lasers + aerial sun-spheres
			b.sub_step = 4
			b.state_timer = 0.44 * p
			b.step_cd = 0.02
			_burst(vfx, b.muzzle_3d(), c_gold, 14, 7.2, true)
			_sfx(audio, "magic", 0.04, -3.0)
		10:
			# NGÔI SAO BĂNG NGUYỆT THỰC: alternating Sun & Moon rain_plunge onto twin tall eclipse pillars
			var s_spot: Vector3 = b.clamp_arena(focus_pos - perp_f * 2.1, 3.5)
			var m_spot: Vector3 = b.clamp_arena(focus_pos + perp_f * 2.1, 3.5)
			b.skill_pts.append(s_spot)
			b.skill_pts.append(m_spot)
			b.sub_step = 8
			b.state_timer = 0.48 * p
			b.step_cd = 0.02
			_burst(vfx, b.muzzle_3d(0.8), c_cyan, 14, 7.5, true)
			_sfx(audio, "boss_roar", 0.05, -3.0)
		11:
			# PHÚC LÀNH HẮC NHẬT: guard_dmg_mult = 0.6 + emit_heal inside 3D rotating solar barrier
			b.guard_dmg_mult = 0.6
			b.sub_step = 0
			b.state_timer = 0.42 * p
			b.step_cd = 0.02
			_ring(vfx, cur_p, 5.5, c_gold, 9.5, true)
			_sfx(audio, "heal", 0.04, -2.5)
		12:
			# THÁNH LỄ NHẬT THỰC TOÀN PHẦN (Ultimate): 11.0m sky-pillars + inclined 3D beams + aerial spheres
			b.target_pos = b.clamp_arena(cur_p.lerp(focus_pos, 0.45), 11.0)
			b.skill_floats.append(0.0)
			b.sub_step = 2
			b.state_timer = 0.54 * p
			b.step_cd = 0.02
			var prev_u: Vector3 = Vector3(b.target_pos.x, maxf(cur_p.y + 1.2, focus_pos.y + 0.85), b.target_pos.z)
			for sp_i in range(4):
				var sa2: float = float(sp_i) * (PI * 0.25)
				var s_d: Vector3 = Vector3(cos(sa2), 0.24 if (sp_i % 2 == 0) else -0.24, sin(sa2)).normalized()
				b.spawn_beam(vfx, prev_u - s_d * 15.0, prev_u + s_d * 15.0, 1.30, 0.54 * p, c_gold if (sp_i % 2 == 0) else c_cyan, 0)
			if vfx != null:
				vfx.trigger_hitstop(40)
				vfx.add_trauma(0.52)
				vfx.spawn_transformation_vfx(cur_p, c_gold, c_cyan, 1.4)
			_sfx(audio, "boss_roar", 0.03, -1.5)
		_:
			b.finish_skill()


static func _step_s11(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var p: float = b.pace()
	var c_gold: Color = b.pcol()
	var c_cyan: Color = b.secondary_color
	var cur_p: Vector3 = b.pos3
	var dir_p: Vector3 = _flat_dir(cur_p, focus_pos)
	var perp_p: Vector3 = _perp_xz(dir_p)
	b.state_timer -= delta

	match sk:
		1:
			# CỘT SÁNG THÁNH PHÁN: 5 sequential 11.2m heaven-piercing divine light columns
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.6, 5.8, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(0.92, 1.18, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.15 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				var base_s1: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.6, 2.6, 5.8)
				b.air_height = lerpf(float(b.air_height), base_s1 + sin(b.state_timer * 6.0) * 0.25, minf(1.0, delta * 8.0))
				b.skill_col = 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var pt_idx: int = 5 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.18 * p
					var spot_p: Vector3 = b.skill_pts[pt_idx] if pt_idx < b.skill_pts.size() else focus_pos
					if pt_idx == 4:
						spot_p = b.clamp_arena(focus_pos, 3.0)
					var col_p: Color = c_gold if (pt_idx < 4) else c_cyan
					b.spawn_tall_sigil(vfx, world_map, spot_p, 2.40, 0.88 * p, col_p, b.dmg(0.95), 11.2)
					if pt_idx == 4 or (pt_idx == 2 and b.is_target_airborne(focus_pos, world_map, 1.25)):
						b.spawn_aerial_aoe(vfx, world_map, _focus_c(focus_pos), 2.70, 0.72 * p, col_p, b.dmg(0.94))
					var gy_s1: float = _gy(world_map, spot_p)
					var s_sky: Vector3 = Vector3(spot_p.x, gy_s1 + maxf(12.0, focus_pos.y - gy_s1 + 10.0), spot_p.z)
					b.fire_orb(actions, s_sky, Vector3(0.0, -13.5, 0.0), b.dmg(0.75), col_p, 1.15, {"mode": "rain_plunge", "grav": 14.0, "splash_count": 0, "spherical_3d": true}, 2.2)
					_sfx(audio, "magic", 0.06, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		2:
			# THẬP TỰ NHẬT NGUYỆT: True 3D inclined cross lasers cutting through focus_pos + aerial sun-spheres
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.45, 5.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 2.25 * p
					b.step_cd = 0.01
					b.sub_step = 2
					b.target_pos = b.clamp_arena(cur_p.lerp(focus_pos, 0.72), 9.0)
					b.spawn_aerial_aoe(vfx, world_map, _focus_c(focus_pos), 2.85, 0.78 * p, c_gold, b.dmg(0.92))
					_sfx(audio, "boss_roar", 0.04, -2.5)
			elif b.sub_stage == 1:
				b.target_pos = b.target_pos.lerp(b.clamp_arena(focus_pos, 9.0), minf(1.0, delta * 1.4))
				var ctr_x: Vector3 = b.target_pos
				var gy_x: float = _gy(world_map, ctr_x)
				var cross_c: Vector3 = Vector3(ctr_x.x, maxf(gy_x + 0.90, focus_pos.y + 0.85), ctr_x.z)
				if b.skill_floats.size() >= 2:
					b.skill_floats[0] += delta * 1.25
					b.skill_floats[1] -= delta * 1.45
				var ang_sol: float = b.skill_floats[0] if b.skill_floats.size() > 0 else 0.0
				var ang_lun: float = b.skill_floats[1] if b.skill_floats.size() > 1 else 0.78
				b.pos3 = b.pos3.lerp(ctr_x + Vector3(cos(ang_sol) * 2.4, 0.0, sin(ang_sol) * 2.4), minf(1.0, delta * 5.0))
				var base_s2: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.5, 2.45, 5.8)
				b.air_height = base_s2 + sin(ang_sol * 2.0) * 0.25
				b.skill_col = 10
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.16
					var fp_c2: Vector3 = Vector3(focus_pos.x, maxf(gy_x + 0.90, focus_pos.y + 0.85), focus_pos.z)
					for arm_i in range(2):
						var s_a: float = ang_sol + float(arm_i) * (PI * 0.5)
						var s_d: Vector3 = Vector3(cos(s_a), 0.24 if arm_i == 0 else -0.24, sin(s_a)).normalized()
						b.spawn_beam(vfx, cross_c - s_d * 14.5, cross_c + s_d * 14.5, 1.45, 0.20, c_gold, b.dmg(0.84))
						var l_a: float = ang_lun + float(arm_i) * (PI * 0.5)
						var l_d: Vector3 = Vector3(cos(l_a), -0.26 if arm_i == 0 else 0.26, sin(l_a)).normalized()
						b.spawn_beam(vfx, fp_c2 - l_d * 14.0, fp_c2 + l_d * 14.0, 1.45, 0.20, c_cyan, b.dmg(0.84))
					var muz_2: Vector3 = b.muzzle_3d()
					var m_a: float = ang_sol * 2.0
					var orb_v: Vector3 = b.aim_vel(muz_2, focus_pos, 11.2, 0.85).rotated(Vector3.UP, sin(m_a) * 0.55)
					b.fire_orb(actions, muz_2, orb_v, b.dmg(0.72), c_gold, 1.0, {"mode": "straight"}, 2.0)
				if b.sub_step > 1 and b.state_timer <= 1.12 * p:
					b.sub_step = 1
					b.spawn_aerial_aoe(vfx, world_map, _focus_c(focus_pos), 2.85, 0.72 * p, c_cyan, b.dmg(0.92))
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * p
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		3:
			# LƯ HƯƠNG ĐUNG ĐƯA: twin burning eclipse thuribles in diagonal 3D pendulum_arc sweeps
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 2.2, 5.8, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(1.18, 0.94, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.90 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_climb_air(b, delta, focus_pos, world_map, 0.5, 2.2, 5.8, 6.0)
				b.skill_col = 9 + (b.sub_step % 2)
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.86 * p
					var piv: Vector3 = b.target_pos
					var gy_p: float = _gy(world_map, piv)
					var a_base: float = atan2(focus_pos.z - piv.z, focus_pos.x - piv.x) - PI * 0.75
					var rad_sw: float = 5.6 if (b.sub_step == 1) else 8.4
					var y_lo: float = gy_p + 1.05
					var y_hi: float = maxf(y_lo + 1.2, focus_pos.y + 1.5)
					var kin_p1: Dictionary = {"mode": "pendulum_arc", "pivot": piv, "a0": a_base, "a1": a_base + PI * 1.45, "radius": rad_sw, "dur": 0.92 * p, "base_y": y_lo, "y1": y_hi}
					var kin_p2: Dictionary = {"mode": "pendulum_arc", "pivot": piv, "a0": a_base + PI * 1.45, "a1": a_base, "radius": rad_sw + 1.6, "dur": 0.92 * p, "base_y": y_hi, "y1": y_lo}
					b.fire_wave(actions, Vector3(piv.x + cos(a_base) * rad_sw, y_lo, piv.z + sin(a_base) * rad_sw), dir_p * 12.0, b.dmg(0.92), c_gold, 1.45, kin_p1, 1.4)
					b.fire_wave(actions, Vector3(piv.x + cos(a_base + PI * 1.45) * (rad_sw + 1.6), y_hi, piv.z + sin(a_base + PI * 1.45) * (rad_sw + 1.6)), -dir_p * 12.0, b.dmg(0.92), c_cyan, 1.45, kin_p2, 1.4)
					var muz_3: Vector3 = b.muzzle_3d(0.2)
					var base_e: Vector3 = b.aim_vel(muz_3, focus_pos, 10.0, 0.85)
					for ei in range(4):
						var ev: Vector3 = base_e.rotated(Vector3.UP, (float(ei) - 1.5) * 0.42) + Vector3(0.0, 3.4, 0.0)
						b.fire_orb(actions, muz_3, ev, b.dmg(0.72), Color("#ff8a24"), 0.95, {"mode": "gravity_bounce", "grav": 22.0, "bounces": 2, "restitution": 0.75, "splash_count": 3, "splash_speed": 10.5, "spherical_3d": true}, 2.4)
					_sfx(audio, "swing", 0.06, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		4:
			# HÀO QUANG THỰC NHẬT 16 TIA: 16 3D-radial halt_and_snipe corona spears from muzzle_3d
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.95, 5.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.25 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				var base_s4: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.6, 2.95, 5.8)
				b.air_height = base_s4 + sin(b.state_timer * 6.0) * 0.2
				b.skill_col = 10
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var is_first: bool = (b.sub_step == 2)
					b.sub_step -= 1
					b.step_cd = 0.44 * p
					var offset_a: float = 0.0 if is_first else (PI / 8.0)
					var h_orig: Vector3 = b.muzzle_3d(0.45 if not is_first else 0.15)
					var ray_col: Color = c_gold if is_first else c_cyan
					var kin_h: Dictionary = {"mode": "halt_and_snipe", "halt_at": 0.30, "fire_at": 0.80 if is_first else 0.86, "snipe_speed": 25.0 if is_first else 26.5}
					b.fire_radial_3d(actions, h_orig, focus_pos, 8, 11.2, b.dmg(0.84), ray_col, 1.22, kin_h, 2.8, true, offset_a)
					_burst(vfx, h_orig, ray_col, 12, 7.5, true)
					_sfx(audio, "magic", 0.06, -2.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.45 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		5:
			# TRĂNG LƯỠI LIỀM HỒI QUY: curved 3D boomerang cyan crescent moons from muzzle_3d
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 2.05, 5.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.45 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				b.vel3 = b.vel3.lerp(perp_p * (7.5 if b.sub_step == 2 else -7.5), minf(1.0, delta * 6.0))
				b.pos3 += b.vel3 * delta
				_climb_air(b, delta, focus_pos, world_map, 0.5, 2.05, 5.8, 7.5)
				b.skill_col = 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.56 * p
					var ret_c: Vector3 = b.muzzle_3d()
					var ang_spread: float = 0.62 if (b.sub_step == 1) else 0.92
					for sgn_i in range(2):
						var sgn_f: float = -1.0 if sgn_i == 0 else 1.0
						var flank_o: Vector3 = ret_c + perp_p * (sgn_f * 2.8)
						var out_v: Vector3 = b.aim_vel(flank_o, focus_pos, 19.5, 0.85).rotated(Vector3.UP, sgn_f * ang_spread)
						var kin_bm: Dictionary = {"mode": "boomerang", "out_time": 0.68, "hover_time": 0.22, "return_pos": ret_c, "return_speed": 22.0}
						b.fire_wave(actions, flank_o, out_v, b.dmg(0.90), c_cyan, 1.42, kin_bm, 2.6)
					_sfx(audio, "swing", 0.05, -2.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * p
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		6:
			# ẢO ẢNH GIÁO HOÀNG: 3 golden-shadow mirage afterimages converging 3D sun-beams
			if b.sub_stage == 0:
				_decel_stop(b, delta, 12.0)
				if b.state_timer <= 0.0:
					var idx_v: int = b.sub_step
					if idx_v < b.skill_pts.size():
						var dst_v: Vector3 = b.skill_pts[idx_v]
						b.pos3 = dst_v
						b.air_height = clampf(float(b.target_alt(focus_pos, world_map)) + 0.5, 1.65, 5.8)
						var ray_d: Vector3 = _flat_dir(dst_v, focus_pos)
						b.face_toward(ray_d)
						b.spawn_afterimage(vfx, c_gold, 1.35)
						var muz_v: Vector3 = b.muzzle_3d()
						var beam_t: Vector3 = _focus_c(focus_pos) + ray_d * 4.5
						b.spawn_beam(vfx, muz_v, beam_t, 1.25, 0.55 * p, c_gold, 0)
						_burst(vfx, muz_v, c_gold, 10, 6.2, true)
						_sfx(audio, "magic", 0.08, -3.5)
					b.sub_step += 1
					if b.sub_step >= 3:
						b.sub_stage = 1
						b.state_timer = 0.44 * p
						b.target_pos = focus_pos
					else:
						b.state_timer = 0.16 * p
			elif b.sub_stage == 1:
				b.skill_col = 8
				_climb_air(b, delta, focus_pos, world_map, 0.5, 1.65, 5.8, 9.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.65 * p
					var tgt_6: Vector3 = _focus_c(focus_pos)
					var m_y_off: float = float(b.quad_y_base) + clampf(float(b.target_alt(focus_pos, world_map)) + 0.5, 1.65, 5.8)
					for vi in range(mini(3, b.skill_pts.size())):
						var v_p: Vector3 = b.skill_pts[vi]
						var v_3d: Vector3 = Vector3(v_p.x, _gy(world_map, v_p) + m_y_off, v_p.z)
						var ray_dir3: Vector3 = (tgt_6 - v_3d).normalized()
						var beam_end: Vector3 = b.clamp_arena(tgt_6 + ray_dir3 * 5.0, 2.5)
						b.spawn_beam(vfx, v_3d, beam_end, 1.45, 0.58 * p, c_gold if vi != 1 else c_cyan, b.dmg(0.95))
						var lv: Vector3 = b.aim_vel(v_3d, focus_pos, 10.5, 0.85)
						b.fire_wave(actions, v_3d, lv, b.dmg(0.84), c_gold, 1.25, {"mode": "accel_lance", "accel": 26.0, "max_speed": 28.0}, 2.4)
					b.spawn_aerial_aoe(vfx, world_map, tgt_6, 2.6, 0.60 * p, c_gold, b.dmg(0.90))
					_ring(vfx, b.target_pos, 9.5, c_gold, 13.0, true)
					_sfx(audio, "boss_explode", 0.04, -2.5)
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		7:
			# CHUỖI KINH CẦU HÚT NĂNG LƯỢNG: 3D energy siphon pulling winged players + aerial nexus sphere
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 2.35, 5.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.65 * p
					b.step_cd = 0.25 * p
					var ctr_p: Vector3 = b.target_pos
					var gy_c: float = _gy(world_map, ctr_p)
					var nexus_y: float = clampf(focus_pos.y + 0.85, gy_c + 1.2, gy_c + 10.5)
					var nexus_3d: Vector3 = Vector3(ctr_p.x, nexus_y, ctr_p.z)
					b.spawn_aerial_aoe(vfx, world_map, nexus_3d, 3.1, 1.15 * p, c_gold, b.dmg(0.96))
					for bi in range(10):
						var ba: float = float(bi) * (TAU / 10.0)
						var b_orig: Vector3 = Vector3(ctr_p.x + cos(ba) * 10.5, nexus_y, ctr_p.z + sin(ba) * 10.5)
						var kin_in: Dictionary = {"mode": "spiral_expand", "center": ctr_p, "angle": ba, "radius": 10.5, "ang_vel": 2.35, "rad_vel": -2.4, "base_y": nexus_y, "y_osc": 0.65}
						b.fire_orb(actions, b_orig, Vector3(-cos(ba), 0.0, -sin(ba)) * 4.0, b.dmg(0.84), c_gold if (bi % 2 == 0) else c_cyan, 1.18, kin_in, 4.1)
					_sfx(audio, "magic", 0.04, -2.5)
			elif b.sub_stage == 1:
				b.skill_col = 9
				var base_s7: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.5, 2.35, 5.8)
				b.air_height = base_s7 + sin(b.state_timer * 5.0) * 0.25
				var gy_7: float = _gy(world_map, b.target_pos)
				var pull_3d: Vector3 = Vector3(b.target_pos.x, clampf(focus_pos.y + 0.85, gy_7 + 1.2, gy_7 + 10.5), b.target_pos.z)
				b.emit_pull_push_3d(actions, pull_3d, 17.0, 7.2, 0.88)
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.52 * p
					var o_s: Vector3 = b.muzzle_3d(0.15)
					for k_i in range(-1, 2):
						var kv: Vector3 = b.aim_vel(o_s, focus_pos, 12.2, 0.85).rotated(Vector3.UP, float(k_i) * 0.36)
						b.fire_orb(actions, o_s, kv, b.dmg(0.72), c_cyan, 1.0, {"mode": "sine_slither", "freq": 7.5, "amp": 1.0, "vertical": false}, 2.3)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.32 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		8:
			# MẶT NẠ LỆ VÀNG: 8 3D-aimed gravity_bounce molten gold teardrops + radial burst
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.75, 5.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.35 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				b.vel3 = b.vel3.lerp(perp_p * 6.0, minf(1.0, delta * 5.0))
				b.pos3 += b.vel3 * delta
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.75, 5.8, 7.5)
				b.skill_col = 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.14 * p
					var mask_orig: Vector3 = b.muzzle_3d(0.25)
					var fan_a: float = (float(b.sub_step) - 3.5) * 0.24
					var spd_t: float = 11.2 + float(b.sub_step % 3) * 1.8
					var tear_v: Vector3 = b.aim_vel(mask_orig, focus_pos, spd_t, 0.85).rotated(Vector3.UP, fan_a) + Vector3(0.0, 2.6 + float(b.sub_step % 2) * 1.2, 0.0)
					var kin_gb: Dictionary = {"mode": "gravity_bounce", "grav": 23.0, "bounces": 2, "restitution": 0.78, "splash_count": 4, "splash_speed": 11.0, "spherical_3d": true}
					b.fire_orb(actions, mask_orig, tear_v, b.dmg(0.84), c_gold if (b.sub_step % 2 == 0) else Color("#ff9838"), 1.24, kin_gb, 3.3)
					_sfx(audio, "mine_hit", 0.08, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * p
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 6, 12.6, b.dmg(0.76), c_gold, 1.12, {"mode": "straight"}, 2.1, false)
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		9:
			# ÁNH HÀO QUANG THIÊU ĐỐT: 4 rhythmic solar flare bands + inclined 3D cross lasers + aerial sun-spheres
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 0.85, 5.8, 10.0)
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 0.86, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 2.45 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 0.85, 5.8, 9.0)
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx_r: int = 4 - b.sub_step
					b.sub_step -= 1
					var is_fast: bool = (idx_r % 2 == 0)
					b.step_cd = (0.46 if is_fast else 0.78) * p
					var r_spd: float = (17.2 + float(idx_r) * 0.6) if is_fast else (9.0 + float(idx_r) * 0.4)
					var r_col: Color = c_gold if is_fast else c_cyan
					b.skill_col = 11 if is_fast else 9
					b.desired_scale = Vector3(1.24, 1.12, 1.0)
					_ring(vfx, b.pos3, 19.5, r_col, r_spd, false)
					var muz_9: Vector3 = b.muzzle_3d()
					var fp_9: Vector3 = _focus_c(focus_pos)
					var b_dir9: Vector3 = (fp_9 - muz_9).normalized() if fp_9.distance_squared_to(muz_9) > 0.05 else dir_p
					b.spawn_beam(vfx, muz_9, b.clamp_arena(fp_9 + b_dir9 * 6.5, 2.0), 1.38, 0.42 * p, r_col, b.dmg(0.88))
					var cross_9: Vector3 = Vector3(perp_p.x, 0.34 if is_fast else -0.34, perp_p.z).normalized()
					b.spawn_beam(vfx, b.clamp_arena(fp_9 - cross_9 * 10.5, 2.0), b.clamp_arena(fp_9 + cross_9 * 10.5, 2.0), 1.32, 0.42 * p, c_cyan if is_fast else c_gold, b.dmg(0.86))
					if is_fast:
						b.spawn_aerial_aoe(vfx, world_map, fp_9, 2.75, 0.62 * p, r_col, b.dmg(0.90))
					b.fire_radial_3d(actions, muz_9, focus_pos, 6, 11.2, b.dmg(0.74), r_col, 1.05, {"mode": "sine_slither", "freq": 7.0, "amp": 0.9, "vertical": false}, 2.2, false, float(idx_r) * 0.45)
					_sfx(audio, "boss_explode" if is_fast else "magic", 0.05, -2.8)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		10:
			# NGÔI SAO BĂNG NGUYỆT THỰC: Sun & Moon rain_plunge onto twin 10.8m pillars + aerial spheres
			var s_spot: Vector3 = b.skill_pts[0] if b.skill_pts.size() > 0 else focus_pos
			var m_spot: Vector3 = b.skill_pts[1] if b.skill_pts.size() > 1 else focus_pos
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.8, 3.2, 5.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.45 * p
					b.step_cd = 0.01
					b.spawn_tall_sigil(vfx, world_map, s_spot, 3.4, 1.35 * p, c_gold, b.dmg(0.85), 10.8)
					b.spawn_tall_sigil(vfx, world_map, m_spot, 3.4, 1.35 * p, c_cyan, b.dmg(0.85), 10.8)
					b.spawn_aerial_aoe(vfx, world_map, _focus_c(focus_pos), 2.8, 0.85 * p, c_gold, b.dmg(0.88))
			elif b.sub_stage == 1:
				_climb_air(b, delta, focus_pos, world_map, 0.8, 3.2, 5.8, 7.0)
				b.skill_col = 9 + (b.sub_step % 2)
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var is_sun: bool = (b.sub_step % 2 == 0)
					b.sub_step -= 1
					b.step_cd = 0.16 * p
					var ctr_t: Vector3 = s_spot if is_sun else m_spot
					var jit_a: float = float(b.sub_step) * 1.15
					var imp_t: Vector3 = b.clamp_arena(ctr_t + Vector3(cos(jit_a) * 1.8, 0.0, sin(jit_a) * 1.8), 2.8)
					var gy_imp10: float = _gy(world_map, imp_t)
					var sky_h: float = maxf(13.5, focus_pos.y - gy_imp10 + 10.5)
					var sky_s: Vector3 = Vector3(imp_t.x, gy_imp10, imp_t.z) + Vector3(randf_range(-2.5, 2.5), sky_h, randf_range(-2.5, 2.5))
					var p_dir: Vector3 = (Vector3(imp_t.x, gy_imp10 + 0.25, imp_t.z) - sky_s).normalized()
					var kin_rp: Dictionary = {"mode": "rain_plunge", "grav": 17.5, "splash_count": 4, "splash_speed": 10.8, "spherical_3d": true}
					b.fire_orb(actions, sky_s, p_dir * 16.5, b.dmg(0.84), c_gold if is_sun else c_cyan, 1.28, kin_rp, 2.5)
					_sfx(audio, "swing", 0.08, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		11:
			# PHÚC LÀNH HẮC NHẬT: guard_dmg_mult = 0.6 + emit_heal inside 3D rotating solar barrier
			b.face_toward(dir_p)
			b.guard_dmg_mult = 0.6
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 2.45, 5.8, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(0.95, 1.14, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.55 * p
					b.step_cd = 0.01
					b.spawn_sigil(vfx, world_map, b.pos3, 3.6, 1.50 * p, c_gold, 0, false)
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 12.0)
				b.spiral_angle += delta * 3.8
				var base_s11: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.5, 2.45, 5.8)
				b.air_height = base_s11 + sin(b.spiral_angle * 1.5) * 0.22
				b.skill_col = 8
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.34 * p
					b.sub_step += 1
					if b.sub_step == 2:
						var heal_amt: int = maxi(15, int(round(float(b.max_hp) * 0.028)))
						b.emit_heal(actions, heal_amt)
						_sfx(audio, "heal", 0.04, -2.0)
					var muz_b: Vector3 = b.muzzle_3d()
					for bi in range(4):
						var ba: float = b.spiral_angle + float(bi) * (PI * 0.5)
						var kin_bar: Dictionary = {"mode": "spiral_expand", "center": b.pos3, "angle": ba, "radius": 3.0, "ang_vel": 3.4, "rad_vel": 0.45, "base_y": muz_b.y, "y_osc": 0.40, "climb_vel": 0.55}
						b.fire_orb(actions, muz_b + Vector3(cos(ba) * 3.0, 0.0, sin(ba) * 3.0), Vector3(cos(ba), 0.0, sin(ba)) * 3.5, b.dmg(0.70), c_gold if (bi % 2 == 0) else c_cyan, 1.05, kin_bar, 1.6)
					_burst(vfx, muz_b, c_gold, 8, 5.2, true)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * p
					b.emit_pull_push_3d(actions, b.muzzle_3d(), 9.0, -6.2, 0.85)
					_ring(vfx, b.pos3, 9.0, c_gold, 12.0, true)
			else:
				b.guard_dmg_mult = 1.0
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		12:
			# THÁNH LỄ NHẬT THỰC TOÀN PHẦN (Ultimate): 11.0m sky-pillars + inclined 3D eclipse beams + aerial spheres
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.7, 3.35, 5.8, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.75 * p
					b.step_cd = 0.01
					b.spawn_aerial_aoe(vfx, world_map, _focus_c(focus_pos), 3.0, 0.80 * p, c_cyan, b.dmg(0.92))
					_sfx(audio, "boss_roar", 0.04, -2.0)
			elif b.sub_stage == 1:
				b.target_pos = b.target_pos.lerp(b.clamp_arena(focus_pos, 10.0), minf(1.0, delta * 1.2))
				var ctr_u: Vector3 = b.target_pos
				var gy_u: float = _gy(world_map, ctr_u)
				var beam_y: float = maxf(gy_u + 0.90, focus_pos.y + 0.85)
				var ctr_u3: Vector3 = Vector3(ctr_u.x, beam_y, ctr_u.z)
				if b.skill_floats.size() > 0:
					b.skill_floats[0] += delta * 0.95
				var wheel_a: float = b.skill_floats[0] if b.skill_floats.size() > 0 else 0.0
				b.pos3 = b.pos3.lerp(ctr_u, minf(1.0, delta * 4.5))
				_climb_air(b, delta, focus_pos, world_map, 0.7, 3.35, 5.8, 7.5)
				b.skill_col = 10
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.17
					for sp_i in range(4):
						var wa: float = wheel_a + float(sp_i) * (PI * 0.25)
						var y_tilt: float = 0.24 * (1.0 if (sp_i % 2 == 0) else -1.0)
						var wd: Vector3 = Vector3(cos(wa), y_tilt, sin(wa)).normalized()
						b.spawn_beam(vfx, ctr_u3 - wd * 15.0, ctr_u3 + wd * 15.0, 1.38, 0.21, c_gold if (sp_i % 2 == 0) else c_cyan, b.dmg(0.88))
				if b.sub_step > 0 and b.state_timer < (0.85 * p * float(b.sub_step)):
					b.sub_step -= 1
					var ret_u: Vector3 = b.muzzle_3d()
					for side_i in range(2):
						var s_f: float = -1.0 if side_i == 0 else 1.0
						var bo: Vector3 = ret_u + perp_p * (s_f * 3.0)
						var bv: Vector3 = b.aim_vel(bo, focus_pos, 20.0, 0.85).rotated(Vector3.UP, s_f * 0.72)
						b.fire_wave(actions, bo, bv, b.dmg(0.92), c_cyan, 1.46, {"mode": "boomerang", "out_time": 0.68, "hover_time": 0.22, "return_pos": ret_u, "return_speed": 22.0}, 2.6)
					_sfx(audio, "swing", 0.05, -2.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.85 * p
					for pi in range(8):
						var pa: float = float(pi) * (TAU / 8.0)
						var p_spot: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(pa) * 5.2, 0.0, sin(pa) * 5.2), 3.0)
						b.spawn_tall_sigil(vfx, world_map, p_spot, 2.20, 0.88 * p, c_gold if (pi % 2 == 0) else c_cyan, b.dmg(0.98), 11.0)
					b.spawn_aerial_aoe(vfx, world_map, _focus_c(focus_pos), 3.30, 0.82 * p, c_gold, b.dmg(1.02))
					b.spawn_aerial_aoe(vfx, world_map, b.clamp_arena(_focus_c(focus_pos) + perp_p * 3.8, 3.0), 2.55, 0.82 * p, c_cyan, b.dmg(0.94))
					_ring(vfx, b.pos3, 18.0, c_gold, 14.5, false)
					_sfx(audio, "boss_explode", 0.04, -1.5)
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()


# ==============================================================================
# S12: AETHERION — VÔ CỰC TINH THẦN [FINAL BOSS] (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _start_s12(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var p: float = b.pace()
	var c_cyan: Color = b.pcol()
	var c_mag: Color = b.secondary_color
	var c_gold: Color = Color("#fff09c")
	var cur_p: Vector3 = b.pos3
	var dir_f: Vector3 = _flat_dir(cur_p, focus_pos)
	var perp_f: Vector3 = _perp_xz(dir_f)
	b.aim_dir = dir_f
	b.face_toward(dir_f)
	b.custom_air_override = true

	match sk:
		1:
			# SÁU CÁNH THIÊN SỨ PHÓNG VŨ: unfurls 6 wings -> 3 staggered 3D waves of accel_lance feathers
			b.sub_step = 3
			b.state_timer = 0.44 * p
			b.step_cd = 0.02
			_burst(vfx, b.muzzle_3d(0.4), c_gold, 14, 7.5, true)
			_sfx(audio, "magic", 0.05, -2.5)
		2:
			# QUỸ ĐẠO SAO THỔ: tilted/elevated ringed planetoids + ascending spiral_expand mini-moon rings
			b.sub_step = 3
			b.state_timer = 0.42 * p
			b.step_cd = 0.02
			_burst(vfx, b.muzzle_3d(0.2), c_mag, 12, 6.8, true)
			_sfx(audio, "magic", 0.05, -3.0)
		3:
			# CHÒM SAO KIẾN TẠO: 6 elevated 3D star-nodes + blazing inclined spawn_beam constellation lasers
			var ctr_h: Vector3 = b.clamp_arena(focus_pos, 9.5)
			b.target_pos = ctr_h
			var rot_h: float = atan2(dir_f.z, dir_f.x)
			var base_yh: float = maxf(cur_p.y + 1.2, focus_pos.y + 0.85)
			for hi in range(6):
				var ha: float = rot_h + float(hi) * (TAU / 6.0)
				var y_tier: float = base_yh + (1.65 if (hi % 2 == 0) else -0.75)
				var hp_pt: Vector3 = b.clamp_arena(Vector3(ctr_h.x + cos(ha) * 8.2, maxf(1.0, y_tier), ctr_h.z + sin(ha) * 8.2), 2.8)
				b.skill_pts.append(hp_pt)
			b.state_timer = 0.58 * p
			for hi2 in range(6):
				var p_a: Vector3 = b.skill_pts[hi2]
				var p_b: Vector3 = b.skill_pts[(hi2 + 1) % 6]
				b.spawn_beam(vfx, p_a, p_b, 1.15, 0.58 * p, c_cyan, 0)
			for di in range(3):
				b.spawn_beam(vfx, b.skill_pts[di], b.skill_pts[di + 3], 1.10, 0.58 * p, c_mag, 0)
			_sfx(audio, "magic", 0.04, -2.5)
		4:
			# LỖ ĐEN KỲ DỊ: 3D X/Y/Z black hole suction + singularity implosion sphere + Hawking bolts
			b.state_timer = 0.46 * p
			b.step_cd = 0.02
			b.sub_step = 0
			_ring(vfx, cur_p, 9.0, c_mag, 14.0, true)
			_sfx(audio, "boss_roar", 0.04, -2.5)
		5:
			# ĐẠI KIẾM TINH HÀ TRẢM: 3 colossal 3D inclined Galaxy Greatsword beams + Y-aimed crescent waves
			b.sub_step = 3
			b.state_timer = 0.42 * p
			b.target_pos = focus_pos
			_dash_lane(vfx, cur_p, cur_p + dir_f * 14.0, 3.0, b.state_timer)
			if focus_pos.y - cur_p.y > 1.0:
				b.spawn_beam(vfx, b.muzzle_3d(), _focus_c(focus_pos), 1.45, b.state_timer, c_cyan, 0)
			_sfx(audio, "swing", 0.04, -2.5)
		6:
			# MƯA SAO CHỔI THIÊN ĐỈNH: 12 rain_plunge comets onto 11.2m mandala sigils + aerial core
			var ctr_m: Vector3 = b.clamp_arena(focus_pos, 8.5)
			b.skill_pts.append(ctr_m)
			for ii in range(4):
				var ia: float = float(ii) * (PI * 0.5)
				b.skill_pts.append(b.clamp_arena(ctr_m + Vector3(cos(ia) * 3.8, 0.0, sin(ia) * 3.8), 2.8))
			for oi in range(7):
				var oa: float = float(oi) * (TAU / 7.0) + 0.35
				b.skill_pts.append(b.clamp_arena(ctr_m + Vector3(cos(oa) * 7.2, 0.0, sin(oa) * 7.2), 2.8))
			b.sub_step = 12
			b.state_timer = 0.50 * p
			b.step_cd = 0.02
			_burst(vfx, b.muzzle_3d(1.0), c_cyan, 16, 8.0, true)
			_sfx(audio, "boss_roar", 0.05, -2.5)
		7:
			# CON MẮT THỨ BA TOÀN THẤU: True 3D inclined golden Third-Eye deathray sweep + homing stars
			var yaw0: float = atan2(dir_f.z, dir_f.x) - 0.72
			b.skill_floats.append(yaw0)
			b.skill_floats.append(1.0)
			b.sub_step = 3
			b.state_timer = 0.46 * p
			b.step_cd = 0.02
			var eye_p: Vector3 = b.muzzle_3d(0.45)
			var aim_p0: Vector3 = b.aim_vel(eye_p, focus_pos, 1.0, 0.85)
			var h_l0: float = maxf(0.25, Vector2(aim_p0.x, aim_p0.z).length())
			var sw_3d0: Vector3 = Vector3(cos(yaw0) * h_l0, aim_p0.y, sin(yaw0) * h_l0).normalized()
			var end_preview: Vector3 = b.clamp_arena(eye_p + sw_3d0 * 19.5, 2.0)
			b.spawn_beam(vfx, eye_p, end_preview, 1.35, 0.46 * p, c_gold, 0)
			_sfx(audio, "magic", 0.04, -3.0)
		8:
			# LA BÀN HOÀNG ĐẠO 12 CUNG: 3D elevated 12-point zodiac halt_and_snipe + radial 3D star burst
			b.target_pos = b.clamp_arena(focus_pos, 10.5)
			b.sub_step = 0
			b.state_timer = 0.46 * p
			b.step_cd = 0.02
			_ring(vfx, b.target_pos, 10.2, c_cyan, 15.0, true)
			_sfx(audio, "magic", 0.05, -2.5)
		9:
			# BƯỚC NHẢY SIÊU KHÔNG GIAN: 3 3D starlight portals around player + spherical slam + star-waves
			var base_w: float = b.spiral_angle
			for wi in range(3):
				var wa: float = base_w + float(wi) * (TAU / 3.0)
				b.skill_pts.append(b.clamp_arena(focus_pos + Vector3(cos(wa) * 7.2, 0.0, sin(wa) * 7.2), 3.5))
			b.sub_step = 0
			b.state_timer = 0.38 * p
			_burst(vfx, b.muzzle_3d(), c_mag, 14, 7.8, true)
			_sfx(audio, "magic", 0.06, -3.0)
		10:
			# TINH VÂN PHÂN TÁCH: 4 spherical_3d split_cluster nebulae at focus_pos.y + 0.85 -> 3D star-bolts
			b.sub_step = 4
			b.state_timer = 0.44 * p
			b.step_cd = 0.02
			_burst(vfx, b.muzzle_3d(0.2), c_mag, 14, 6.8, true)
			_sfx(audio, "magic", 0.05, -3.0)
		11:
			# CÁNH CỔNG THIÊN GIỚI: 11.5m celestial pillars + inclined 3D sky-beams + aerial spheres + star cage
			var gate_l: Vector3 = b.clamp_arena(focus_pos - perp_f * 9.5, 4.5)
			var gate_r: Vector3 = b.clamp_arena(focus_pos + perp_f * 9.5, 4.5)
			var g_y: float = maxf(cur_p.y + 1.2, focus_pos.y + 0.85)
			b.skill_pts.append(Vector3(gate_l.x, g_y, gate_l.z) - dir_f * 10.5)
			b.skill_pts.append(Vector3(gate_l.x, g_y, gate_l.z) + dir_f * 10.5)
			b.skill_pts.append(Vector3(gate_r.x, g_y, gate_r.z) - dir_f * 10.5)
			b.skill_pts.append(Vector3(gate_r.x, g_y, gate_r.z) + dir_f * 10.5)
			b.skill_pts.append(perp_f)
			b.spawn_beam(vfx, b.skill_pts[0], b.skill_pts[1], 1.25, 0.55 * p, c_cyan, 0)
			b.spawn_beam(vfx, b.skill_pts[2], b.skill_pts[3], 1.25, 0.55 * p, c_mag, 0)
			b.sub_step = 4
			b.state_timer = 0.52 * p
			b.step_cd = 0.02
			_sfx(audio, "magic", 0.04, -2.5)
		12:
			# BẢN THIẾT KẾ VŨ TRỤ VĨNH HẰNG (FINAL BOSS ULTIMATE)
			var u_ctr: Vector3 = b.clamp_arena(focus_pos, 10.0)
			b.target_pos = u_ctr
			var u_base_y: float = maxf(cur_p.y + 1.2, focus_pos.y + 0.85)
			for hi in range(6):
				var ha: float = float(hi) * (TAU / 6.0)
				var u_yt: float = u_base_y + (1.75 if (hi % 2 == 0) else -0.75)
				b.skill_pts.append(b.clamp_arena(Vector3(u_ctr.x + cos(ha) * 9.0, maxf(1.0, u_yt), u_ctr.z + sin(ha) * 9.0), 2.5))
			for hi2 in range(6):
				b.spawn_beam(vfx, b.skill_pts[hi2], b.skill_pts[(hi2 + 1) % 6], 1.25, 0.56 * p, c_cyan, 0)
			b.sub_step = 4
			b.state_timer = 0.56 * p
			b.step_cd = 0.02
			if vfx != null:
				vfx.trigger_hitstop(50)
				vfx.add_trauma(0.65)
				vfx.spawn_transformation_vfx(cur_p, c_cyan, c_mag, 1.55)
			_sfx(audio, "boss_roar", 0.03, -1.0)
		_:
			b.finish_skill()


static func _step_s12(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var p: float = b.pace()
	var c_cyan: Color = b.pcol()
	var c_mag: Color = b.secondary_color
	var c_gold: Color = Color("#fff09c")
	var cur_p: Vector3 = b.pos3
	var dir_p: Vector3 = _flat_dir(cur_p, focus_pos)
	var perp_p: Vector3 = _perp_xz(dir_p)
	b.state_timer -= delta

	match sk:
		1:
			# SÁU CÁNH THIÊN SỨ PHÓNG VŨ: 6 wings x 3 waves accel_lance feathers pitched from muzzle_3d
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.7, 2.6, 7.2, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(1.26, 1.06, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.35 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				var base_a1: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.7, 2.6, 7.2)
				b.air_height = base_a1 + sin(b.state_timer * 6.0) * 0.22
				b.desired_scale = Vector3(1.24, 1.04, 1.0)
				b.skill_col = 9 + (b.sub_step % 2)
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var w_wave: int = 3 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.36 * p
					var tgt_w: Vector3 = b.cycle_to_next_target(focus_pos)
					var muz_1: Vector3 = b.muzzle_3d()
					for side_s in range(2):
						var sgn: float = -1.0 if side_s == 0 else 1.0
						for tier in range(3):
							var lat: float = 2.1 + float(tier) * 0.95
							var y_w: float = (float(tier) - 1.0) * 1.15
							var wing_o: Vector3 = muz_1 + perp_p * (sgn * lat) + Vector3(0.0, y_w, 0.0)
							var f_vel: Vector3 = b.aim_vel(wing_o, tgt_w, 8.6, 0.85)
							if w_wave == 1:
								f_vel = f_vel.rotated(Vector3.UP, sgn * float(tier) * 0.10)
							var f_col: Color = c_gold if ((tier + w_wave) % 2 == 0) else c_cyan
							b.fire_wave(actions, wing_o, f_vel, b.dmg(0.78), f_col, 1.18, {"mode": "accel_lance", "accel": 27.0, "max_speed": 30.5}, 2.4)
					_burst(vfx, muz_1, c_gold, 10, 7.2, true)
					_sfx(audio, "swing", 0.08, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		2:
			# QUỸ ĐẠO SAO THỔ: ringed planetoids + tilted/elevated ascending Saturn mini-moon rings
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.2, 7.2, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.65 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				b.vel3 = b.vel3.lerp(perp_p * 6.5, minf(1.0, delta * 5.0))
				b.pos3 += b.vel3 * delta
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.2, 7.2, 7.5)
				b.skill_col = 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.sub_step -= 1
					b.step_cd = 0.48 * p
					var p_orig: Vector3 = b.muzzle_3d(0.15)
					var fan_o: float = (float(b.sub_step) - 1.0) * 0.34
					var pv: Vector3 = b.aim_vel(p_orig, focus_pos, 11.2, 0.85).rotated(Vector3.UP, fan_o)
					b.fire_wave(actions, p_orig, pv, b.dmg(0.95), c_mag, 1.62, {"mode": "straight"}, 2.8)
					var ring_ctr: Vector3 = b.clamp_arena(p_orig.lerp(focus_pos, 0.48), 3.0)
					var gy_s: float = _gy(world_map, ring_ctr)
					var ring_y: float = clampf(focus_pos.y + 0.35, gy_s + 1.15, gy_s + 11.0)
					var climb_s: float = clampf(float(b.target_alt(focus_pos, world_map)) * 0.45 + 0.85, 0.85, 3.4)
					for mi in range(5):
						var ma: float = float(mi) * (TAU / 5.0) + float(b.sub_step) * 0.6
						var tilt_y: float = sin(ma) * 0.85
						var kin_moon: Dictionary = {"mode": "spiral_expand", "center": ring_ctr, "angle": ma, "radius": 2.0, "ang_vel": 4.2, "rad_vel": 2.5, "base_y": ring_y + tilt_y, "y_osc": 0.55, "climb_vel": climb_s}
						b.fire_orb(actions, Vector3(ring_ctr.x + cos(ma) * 2.0, ring_y + tilt_y, ring_ctr.z + sin(ma) * 2.0), Vector3(cos(ma), 0.0, sin(ma)) * 8.0, b.dmg(0.75), c_cyan, 1.04, kin_moon, 2.5)
					_sfx(audio, "magic", 0.06, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.32 * p
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		3:
			# CHÒM SAO KIẾN TẠO: True 3D inclined constellation lasers sweeping through focus_pos
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.7, 2.85, 7.2, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.25 * p
					var n_pts: int = b.skill_pts.size()
					var fp_h3: Vector3 = _focus_c(focus_pos)
					if n_pts >= 6:
						for hi in range(6):
							var pa_raw: Vector3 = b.skill_pts[hi]
							var pb_raw: Vector3 = b.skill_pts[(hi + 1) % 6]
							var gy_a: float = _gy(world_map, pa_raw)
							var gy_b: float = _gy(world_map, pb_raw)
							var pa_y: float = clampf(focus_pos.y + 0.85 + (1.65 if (hi % 2 == 0) else -0.75), gy_a + 1.0, gy_a + 11.5)
							var pb_y: float = clampf(focus_pos.y + 0.85 + (1.65 if (((hi + 1) % 2) == 0) else -0.75), gy_b + 1.0, gy_b + 11.5)
							var pa3d: Vector3 = Vector3(pa_raw.x, pa_y, pa_raw.z)
							var pb3d: Vector3 = Vector3(pb_raw.x, pb_y, pb_raw.z)
							b.spawn_beam(vfx, pa3d, pb3d, 1.38, 1.15 * p, c_cyan, b.dmg(0.92))
							var in_v: Vector3 = b.aim_vel(pa3d, focus_pos, 13.5, 0.85)
							b.fire_orb(actions, pa3d, in_v, b.dmg(0.76), c_gold, 1.08, {"mode": "straight"}, 1.8)
						for di in range(3):
							var da_raw: Vector3 = b.skill_pts[di]
							var db_raw: Vector3 = b.skill_pts[di + 3]
							var gy_da: float = _gy(world_map, da_raw)
							var gy_db: float = _gy(world_map, db_raw)
							var da3d: Vector3 = Vector3(da_raw.x, clampf(focus_pos.y + 0.85 + 1.45, gy_da + 1.0, gy_da + 11.5), da_raw.z)
							var db3d: Vector3 = Vector3(db_raw.x, clampf(focus_pos.y + 0.85 - 0.85, gy_db + 1.0, gy_db + 11.5), db_raw.z)
							var ray_d3: Vector3 = (da3d - db3d).normalized()
							b.spawn_beam(vfx, b.clamp_arena(fp_h3 - ray_d3 * 9.5, 2.0), b.clamp_arena(fp_h3 + ray_d3 * 9.5, 2.0), 1.32, 1.15 * p, c_mag, b.dmg(0.92))
					b.spawn_aerial_aoe(vfx, world_map, fp_h3, 2.85, 0.82 * p, c_gold, b.dmg(0.90))
					_ring(vfx, b.target_pos, 11.0, c_cyan, 13.5, true)
					_sfx(audio, "boss_explode", 0.04, -2.0)
			elif b.sub_stage == 1:
				b.spiral_angle += delta * 2.5
				var base_a3: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.7, 2.85, 7.2)
				b.air_height = base_a3 + sin(b.spiral_angle) * 0.25
				b.skill_col = 10
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		4:
			# LỖ ĐEN KỲ DỊ: 3D X/Y/Z suction pulling flyers into singularity + implosion sphere
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 11.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 1.65, 7.2, 8.0)
				b.skill_col = 8
				b.desired_scale = Vector3(0.84, 0.84, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 2.05 * p
					b.step_cd = 0.02
					b.spawn_sigil(vfx, world_map, b.pos3, 4.8, 2.0 * p, c_mag, 0, false)
					b.spawn_aerial_aoe(vfx, world_map, b.muzzle_3d(), 3.8, 1.90 * p, c_mag, b.dmg(0.98))
					_sfx(audio, "magic", 0.04, -2.5)
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 12.0)
				b.spiral_angle += delta * 4.5
				var base_a4: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.5, 1.65, 7.2)
				b.air_height = lerpf(float(b.air_height), base_a4 + sin(b.spiral_angle * 2.0) * 0.18, minf(1.0, delta * 7.0))
				b.desired_scale = Vector3(0.92 + sin(b.spiral_angle * 3.0) * 0.08, 0.92, 1.0)
				b.skill_col = 9
				var muz_4: Vector3 = b.muzzle_3d()
				b.emit_pull_push_3d(actions, muz_4, 19.0, 11.5, 0.98)
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.22 * p
					b.sub_step += 1
					var kin_hk: Dictionary = {"mode": "accel_lance", "accel": 20.0, "max_speed": 26.0} if (b.sub_step % 2 == 0) else {"mode": "sine_slither", "freq": 7.5, "amp": 1.1, "vertical": false}
					b.fire_radial_3d(actions, muz_4, focus_pos, 5, 11.2, b.dmg(0.78), c_cyan if (b.sub_step % 2 == 0) else c_gold, 1.12, kin_hk, 2.4, false, b.spiral_angle)
					_burst(vfx, muz_4, c_mag, 7, 5.8, true)
					_sfx(audio, "swing", 0.08, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * p
					b.emit_pull_push_3d(actions, muz_4, 12.5, -10.5, 0.95)
					b.emit_slam_3d(actions, muz_4, 5.0, b.dmg(0.95))
					_ring(vfx, b.pos3, 14.0, c_mag, 14.5, false)
					_sfx(audio, "boss_explode", 0.04, -2.0)
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		5:
			# ĐẠI KIẾM TINH HÀ TRẢM: 3D inclined Galaxy Greatsword beam + Y-aimed crescent waves
			if b.sub_stage == 0:
				_decel_stop(b, delta, 11.0)
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				b.skill_col = 8
				var tier_off: float = 0.2 if b.sub_step == 3 else (0.7 if b.sub_step == 2 else 1.2)
				_climb_air(b, delta, focus_pos, world_map, tier_off, 0.85, 7.2, 9.0)
				b.desired_scale = Vector3(1.16, 0.88, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.34 * p
					var sl_dir: Vector3 = _flat_dir(b.pos3, focus_pos)
					b.aim_dir = sl_dir
					b.vel3 = sl_dir * 16.5
					var sl_orig: Vector3 = b.muzzle_3d()
					var sl_col: Color = c_cyan if b.sub_step == 3 else (c_mag if b.sub_step == 2 else c_gold)
					var aim_sl: Vector3 = b.aim_vel(sl_orig, focus_pos, 18.5, 0.85)
					var blade_dir: Vector3 = aim_sl.normalized()
					b.spawn_beam(vfx, sl_orig, b.clamp_arena(sl_orig + blade_dir * 17.5, 1.5), 1.65, 0.38 * p, sl_col, b.dmg(0.94))
					for bi in range(-2, 3):
						var arc_off: float = float(bi) * 0.22
						var y_diag: float = float(bi) * (0.24 if b.sub_step != 2 else -0.24)
						var w_orig: Vector3 = sl_orig + Vector3(0.0, y_diag, 0.0)
						var w_vel: Vector3 = b.aim_vel(w_orig, focus_pos, 18.2, 0.85).rotated(Vector3.UP, arc_off)
						b.fire_wave(actions, w_orig, w_vel, b.dmg(0.92), sl_col, 1.54, {"mode": "straight"}, 2.4)
					_burst(vfx, sl_orig, sl_col, 12, 7.6, true)
					if b.sub_step == 1:
						_ring(vfx, b.pos3, 10.5, c_gold, 13.0, false)
					_sfx(audio, "swing", 0.05, -2.0)
			elif b.sub_stage == 1:
				b.pos3 += b.vel3 * delta
				_climb_air(b, delta, focus_pos, world_map, 0.5, 0.85, 7.2, 9.0)
				b.skill_col = 10
				b.desired_scale = Vector3(1.26, 0.96, 1.0)
				_trail_afterimage(b, vfx, c_cyan, 0.07, 0.24)
				if b.state_timer <= 0.0:
					b.sub_step -= 1
					if b.sub_step > 0:
						b.sub_stage = 0
						b.state_timer = 0.28 * p
						var nd: Vector3 = _flat_dir(b.pos3, focus_pos)
						_dash_lane(vfx, b.pos3, b.pos3 + nd * 12.0, 2.8, b.state_timer)
						if float(b.target_alt(focus_pos, world_map)) > 1.25:
							b.spawn_beam(vfx, b.muzzle_3d(), _focus_c(focus_pos), 1.45, b.state_timer, c_mag, 0)
					else:
						b.sub_stage = 2
						b.state_timer = 0.30 * p
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		6:
			# MƯA SAO CHỔI THIÊN ĐỈNH: 12 rain_plunge comets onto 11.2m mandala pillars + aerial core
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.9, 3.25, 7.2, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.65 * p
					b.step_cd = 0.01
					for mi in range(mini(5, b.skill_pts.size())):
						b.spawn_tall_sigil(vfx, world_map, b.skill_pts[mi], 2.05, 1.25 * p, c_cyan if (mi % 2 == 0) else c_gold, b.dmg(0.76), 11.2)
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				var base_a6: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.9, 3.25, 7.2)
				b.air_height = base_a6 + sin(b.state_timer * 5.0) * 0.2
				b.skill_col = 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var m_idx: int = 12 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.12 * p
					var imp_m: Vector3 = b.skill_pts[m_idx] if m_idx < b.skill_pts.size() else focus_pos
					if m_idx >= 5:
						b.spawn_sigil(vfx, world_map, imp_m, 1.80, 0.56, c_gold if (m_idx % 2 == 0) else c_cyan, 0, false)
					if m_idx == 6:
						b.spawn_aerial_aoe(vfx, world_map, _focus_c(focus_pos), 2.85, 0.80 * p, c_gold, b.dmg(0.88))
					var gy_m6: float = _gy(world_map, imp_m)
					var sky_h6: float = maxf(14.0, focus_pos.y - gy_m6 + 11.0)
					var sky_c: Vector3 = Vector3(imp_m.x, gy_m6, imp_m.z) + Vector3(randf_range(-2.6, 2.6), sky_h6, randf_range(-2.6, 2.6))
					var c_dir: Vector3 = (Vector3(imp_m.x, gy_m6 + 0.25, imp_m.z) - sky_c).normalized()
					var kin_cm: Dictionary = {"mode": "rain_plunge", "grav": 18.0, "splash_count": 4, "splash_speed": 11.4, "spherical_3d": true}
					b.fire_orb(actions, sky_c, c_dir * 17.0, b.dmg(0.84), c_cyan if (m_idx % 2 == 0) else c_gold, 1.30, kin_cm, 2.5)
					_sfx(audio, "swing", 0.08, -4.2)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		7:
			# CON MẮT THỨ BA TOÀN THẤU: True 3D inclined Third-Eye deathray sweep + 6 homing zodiac stars
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.35, 7.2, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.95 * p
					b.step_cd = 0.01
					_sfx(audio, "boss_roar", 0.05, -2.5)
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.35, 7.2, 7.5)
				b.skill_col = 10
				if b.skill_floats.size() >= 1:
					b.skill_floats[0] += delta * 0.85
				var cur_yaw: float = b.skill_floats[0] if b.skill_floats.size() > 0 else 0.0
				var sweep_dir: Vector3 = Vector3(cos(cur_yaw), 0.0, sin(cur_yaw))
				b.face_toward(sweep_dir)
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.11
					var eye_orig: Vector3 = b.muzzle_3d(0.45)
					var aim_3d: Vector3 = b.aim_vel(eye_orig, focus_pos, 1.0, 0.85)
					var h_len: float = maxf(0.25, Vector2(aim_3d.x, aim_3d.z).length())
					var sweep_3d: Vector3 = Vector3(sweep_dir.x * h_len, aim_3d.y, sweep_dir.z * h_len).normalized()
					var beam_to: Vector3 = b.clamp_arena(eye_orig + sweep_3d * 20.5, 2.0)
					b.spawn_beam(vfx, eye_orig, beam_to, 1.48, 0.16, c_gold, b.dmg(0.95))
				if b.sub_step > 0 and b.state_timer < (0.58 * p * float(b.sub_step)):
					b.sub_step -= 1
					var z_orig: Vector3 = b.muzzle_3d(0.35)
					for side_i in range(2):
						var s_f: float = -1.0 if side_i == 0 else 1.0
						var zv: Vector3 = b.aim_vel(z_orig, focus_pos, 11.8, 0.85).rotated(Vector3.UP, s_f * 0.78)
						var kin_hm: Dictionary = {"mode": "homing", "delay": 0.14, "homing_dur": 1.85, "turn_rate": 3.5, "target_y": 0.85}
						b.fire_orb(actions, z_orig, zv, b.dmg(0.80), c_cyan if side_i == 0 else c_mag, 1.15, kin_hm, 2.8)
					_sfx(audio, "magic", 0.08, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		8:
			# LA BÀN HOÀNG ĐẠO 12 CUNG: elevated 12-point zodiac halt_and_snipe + radial 3D star burst
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.65, 7.2, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.65 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				var base_a8: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.6, 2.65, 7.2)
				b.air_height = base_a8 + sin(b.state_timer * 5.0) * 0.2
				b.skill_col = 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step < 6:
					var pair_i: int = b.sub_step
					b.sub_step += 1
					b.step_cd = 0.22 * p
					var ctr_z: Vector3 = b.target_pos
					for side_p in range(2):
						var idx_z: int = pair_i + side_p * 6
						var za: float = float(idx_z) * (TAU / 12.0)
						var z_spot: Vector3 = b.clamp_arena(ctr_z + Vector3(cos(za) * 9.8, 0.0, sin(za) * 9.8), 2.5)
						var gy_z: float = _gy(world_map, z_spot)
						var z_y: float = clampf(focus_pos.y + 0.85, gy_z + 1.25, gy_z + 11.0)
						var z_orig: Vector3 = Vector3(z_spot.x, z_y, z_spot.z)
						var in_d: Vector3 = b.aim_vel(z_orig, focus_pos, 5.5, 0.85)
						var kin_z: Dictionary = {"mode": "halt_and_snipe", "halt_at": 0.26, "fire_at": 0.72, "snipe_speed": 25.5}
						b.fire_wave(actions, z_orig, in_d, b.dmg(0.84), c_cyan if (pair_i % 2 == 0) else c_mag, 1.24, kin_z, 2.7)
						_burst(vfx, z_orig, c_gold, 6, 5.2, true)
					if pair_i == 5:
						b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 12, 11.5, b.dmg(0.84), c_gold, 1.24, {"mode": "halt_and_snipe", "halt_at": 0.24, "fire_at": 0.68, "snipe_speed": 26.0}, 2.7, true)
					_sfx(audio, "mine_hit", 0.06, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.48 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		9:
			# BƯỚC NHẢY SIÊU KHÔNG GIAN: warps through 3 3D starlight portals, spherical slam + Y-aimed waves
			if b.sub_stage == 0:
				_decel_stop(b, delta, 12.0)
				_climb_air(b, delta, focus_pos, world_map, 0.5, 0.8, 7.2, 9.0)
				b.desired_scale = Vector3(0.32, 1.24, 1.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					var warp_idx: int = b.sub_step
					var exit_p: Vector3 = b.skill_pts[warp_idx] if warp_idx < b.skill_pts.size() else focus_pos
					b.spawn_afterimage(vfx, c_mag, 0.42)
					_burst(vfx, b.muzzle_3d(), c_mag, 12, 7.0, true)
					b.pos3 = exit_p
					var next_t: Vector3 = b.cycle_to_next_target(focus_pos)
					b.air_height = clampf(float(b.target_alt(next_t, world_map)) + 0.5, 0.8, 7.2)
					b.desired_scale = Vector3(1.22, 0.92, 1.0)
					var slash_d: Vector3 = _flat_dir(b.pos3, next_t)
					b.face_toward(slash_d)
					if vfx != null:
						vfx.spawn_transformation_vfx(b.pos3, c_cyan, c_mag, 1.15)
					_ring(vfx, b.pos3, 11.5, c_cyan, 14.5, false)
					var w_orig: Vector3 = b.muzzle_3d()
					b.emit_slam_3d(actions, w_orig, 4.5, b.dmg(0.95))
					for si in range(-1, 2):
						var wv: Vector3 = b.aim_vel(w_orig, next_t, 12.5, 0.85).rotated(Vector3.UP, float(si) * 0.28)
						b.fire_wave(actions, w_orig, wv, b.dmg(0.84), c_cyan if si == 0 else c_mag, 1.28, {"mode": "accel_lance", "accel": 24.0, "max_speed": 27.5}, 2.3)
					_sfx(audio, "boss_explode", 0.06, -2.5)
					b.sub_step += 1
					if b.sub_step >= 3:
						b.sub_stage = 1
						b.state_timer = 0.36 * p
					else:
						b.state_timer = 0.48 * p
			else:
				_decel_stop(b, delta, 10.0)
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		10:
			# TINH VÂN PHÂN TÁCH: 4 spherical_3d split_cluster nebulae at focus_pos.y + 0.85 -> 3D star-bolts
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.25, 7.2, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.15 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.6, 2.25, 7.2, 7.5)
				b.skill_col = 9
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var idx_n: int = 4 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.22 * p
					var n_orig: Vector3 = b.muzzle_3d(0.15)
					var ang_n: float = (float(idx_n) - 1.5) * 0.42
					var nv: Vector3 = b.aim_vel(n_orig, focus_pos, 9.5, 0.85).rotated(Vector3.UP, ang_n)
					var child_k: Dictionary = {"mode": "sine_slither", "freq": 7.5, "amp": 1.15, "phase": float(idx_n) * 0.8, "vertical": true, "spherical_3d": true, "lifetime": 2.2}
					var kin_sc: Dictionary = {"mode": "split_cluster", "split_at": 0.76, "grav": 0.0, "count": 8, "child_speed": 12.8, "spherical_3d": true, "child_kin": child_k}
					b.fire_orb(actions, n_orig, nv, b.dmg(0.92), c_mag if (idx_n % 2 == 0) else c_cyan, 1.55, kin_sc, 1.5)
					_sfx(audio, "magic", 0.07, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.40 * p
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 8, 12.2, b.dmg(0.78), c_gold, 1.15, {"mode": "sine_slither", "freq": 7.5, "amp": 1.0, "vertical": true}, 2.2, false)
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		11:
			# CÁNH CỔNG THIÊN GIỚI: 11.5m celestial pillars + inclined 3D sky-beams + aerial spheres + 3D star cages
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.8, 3.2, 7.2, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.65 * p
					b.step_cd = 0.01
			elif b.sub_stage == 1:
				_decel_stop(b, delta, 10.0)
				var base_a11: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.8, 3.2, 7.2)
				b.air_height = base_a11 + sin(b.state_timer * 5.0) * 0.2
				b.skill_col = 10
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0 and b.skill_pts.size() >= 5:
					var wave_g: int = b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.36 * p
					var l0: Vector3 = b.skill_pts[0]
					var l1: Vector3 = b.skill_pts[1]
					var r0: Vector3 = b.skill_pts[2]
					var r1: Vector3 = b.skill_pts[3]
					var cross_r: Vector3 = b.skill_pts[4]
					var fp_11: Vector3 = _focus_c(focus_pos)
					if wave_g == 4:
						b.spawn_tall_sigil(vfx, world_map, b.clamp_arena(focus_pos - cross_r * 4.5, 3.0), 2.3, 1.15 * p, c_cyan, b.dmg(0.92), 11.5)
						b.spawn_tall_sigil(vfx, world_map, b.clamp_arena(focus_pos + cross_r * 4.5, 3.0), 2.3, 1.15 * p, c_mag, b.dmg(0.92), 11.5)
						b.spawn_aerial_aoe(vfx, world_map, fp_11, 3.1, 0.85 * p, c_gold, b.dmg(0.96))
						var diag_g1: Vector3 = (Vector3(l0.x, fp_11.y + 1.8, l0.z) - Vector3(r1.x, fp_11.y - 1.2, r1.z)).normalized()
						var diag_g2: Vector3 = (Vector3(r0.x, fp_11.y + 1.8, r0.z) - Vector3(l1.x, fp_11.y - 1.2, l1.z)).normalized()
						b.spawn_beam(vfx, b.clamp_arena(fp_11 - diag_g1 * 12.5, 2.0), b.clamp_arena(fp_11 + diag_g1 * 12.5, 2.0), 1.38, 1.10 * p, c_cyan, b.dmg(0.90))
						b.spawn_beam(vfx, b.clamp_arena(fp_11 - diag_g2 * 12.5, 2.0), b.clamp_arena(fp_11 + diag_g2 * 12.5, 2.0), 1.38, 1.10 * p, c_mag, b.dmg(0.90))
					elif wave_g == 1:
						b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 8, 10.5, b.dmg(0.84), c_gold, 1.20, {"mode": "halt_and_snipe", "halt_at": 0.28, "fire_at": 0.74, "snipe_speed": 26.5}, 2.8, true)
					var use_tf: bool = (wave_g % 2 == 0)
					var kin_g: Dictionary = {"mode": "time_freeze_resume", "freeze_at": 0.30, "freeze_dur": 0.42, "resume_mult": 1.50} if use_tf else {"mode": "straight"}
					for slot in range(5):
						var u_l: float = (float(slot) + (0.15 if use_tf else 0.0)) / 4.5
						var u_r: float = (float(slot) + (0.55 if not use_tf else 0.35)) / 4.5
						var p_l: Vector3 = l0.lerp(l1, clampf(u_l, 0.0, 1.0))
						var p_r: Vector3 = r0.lerp(r1, clampf(u_r, 0.0, 1.0))
						var gy_pl: float = _gy(world_map, p_l)
						var gy_pr: float = _gy(world_map, p_r)
						var hi_slot: bool = (slot % 2 == 1)
						p_l.y = clampf(fp_11.y, gy_pl + 2.4, gy_pl + 11.0) if hi_slot else (gy_pl + 1.05)
						p_r.y = clampf(fp_11.y, gy_pr + 2.4, gy_pr + 11.0) if hi_slot else (gy_pr + 1.05)
						b.fire_orb(actions, p_l, cross_r * 13.5, b.dmg(0.80), c_cyan, 1.15, kin_g, 2.4)
						b.fire_orb(actions, p_r, -cross_r * 13.5, b.dmg(0.80), c_mag, 1.15, kin_g, 2.4)
					_sfx(audio, "swing", 0.07, -3.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		12:
			# BẢN THIẾT KẾ VŨ TRỤ VĨNH HẰNG (FINAL BOSS ULTIMATE)
			b.face_toward(dir_p)
			if b.sub_stage == 0:
				_decel_stop(b, delta, 10.0)
				_climb_air(b, delta, focus_pos, world_map, 0.8, 3.6, 7.2, 8.0)
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.25 * p
					var fp_u12: Vector3 = _focus_c(focus_pos)
					if b.skill_pts.size() >= 6:
						for hi in range(6):
							var pa_raw: Vector3 = b.skill_pts[hi]
							var pb_raw: Vector3 = b.skill_pts[(hi + 1) % 6]
							var gy_pa: float = _gy(world_map, pa_raw)
							var gy_pb: float = _gy(world_map, pb_raw)
							var pa3: Vector3 = Vector3(pa_raw.x, clampf(fp_u12.y + (1.75 if (hi % 2 == 0) else -0.75), gy_pa + 1.0, gy_pa + 11.5), pa_raw.z)
							var pb3: Vector3 = Vector3(pb_raw.x, clampf(fp_u12.y + (1.75 if (((hi + 1) % 2) == 0) else -0.75), gy_pb + 1.0, gy_pb + 11.5), pb_raw.z)
							b.spawn_beam(vfx, pa3, pb3, 1.42, 1.20 * p, c_cyan, b.dmg(0.90))
						for di in range(3):
							var da_raw: Vector3 = b.skill_pts[di]
							var db_raw: Vector3 = b.skill_pts[di + 3]
							var gy_da: float = _gy(world_map, da_raw)
							var gy_db: float = _gy(world_map, db_raw)
							var da3: Vector3 = Vector3(da_raw.x, clampf(fp_u12.y + 1.5, gy_da + 1.0, gy_da + 11.5), da_raw.z)
							var db3: Vector3 = Vector3(db_raw.x, clampf(fp_u12.y - 0.8, gy_db + 1.0, gy_db + 11.5), db_raw.z)
							var diag_u: Vector3 = (da3 - db3).normalized()
							b.spawn_beam(vfx, b.clamp_arena(fp_u12 - diag_u * 10.5, 2.0), b.clamp_arena(fp_u12 + diag_u * 10.5, 2.0), 1.32, 1.20 * p, c_mag, b.dmg(0.90))
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 10, 11.0, b.dmg(0.86), c_gold, 1.24, {"mode": "halt_and_snipe", "halt_at": 0.30, "fire_at": 0.82, "snipe_speed": 27.5}, 2.9, true)
					_sfx(audio, "boss_explode", 0.04, -2.0)
			elif b.sub_stage == 1:
				b.spiral_angle += delta * 3.5
				_climb_air(b, delta, focus_pos, world_map, 0.7, 3.6, 7.2, 7.5)
				b.skill_col = 9
				b.emit_pull_push_3d(actions, b.muzzle_3d(), 20.0, 9.2, 0.95)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.85 * p
					b.step_cd = 0.01
					b.emit_pull_push_3d(actions, b.muzzle_3d(), 12.5, -8.2, 0.92)
					_ring(vfx, b.pos3, 19.0, c_gold, 15.0, false)
					var fp_f12: Vector3 = _focus_c(focus_pos)
					b.spawn_tall_sigil(vfx, world_map, focus_pos, 2.8, 0.85 * p, c_gold, b.dmg(1.0), 11.5)
					for tri in range(3):
						var ta: float = float(tri) * (TAU / 3.0) + b.spiral_angle
						var t_spot: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(ta) * 4.6, 0.0, sin(ta) * 4.6), 3.0)
						b.spawn_tall_sigil(vfx, world_map, t_spot, 2.15, 0.85 * p, c_cyan if (tri % 2 == 0) else c_mag, b.dmg(0.92), 11.5)
					b.spawn_aerial_aoe(vfx, world_map, fp_f12, 3.4, 0.85 * p, c_cyan, b.dmg(1.05))
					b.spawn_aerial_aoe(vfx, world_map, b.clamp_arena(fp_f12 + perp_p * 3.5 + Vector3(0.0, 0.4, 0.0), 3.0), 2.55, 0.85 * p, c_mag, b.dmg(0.95))
					b.spawn_aerial_aoe(vfx, world_map, b.clamp_arena(fp_f12 - perp_p * 3.5 - Vector3(0.0, 0.3, 0.0), 3.0), 2.55, 0.85 * p, c_gold, b.dmg(0.95))
					_sfx(audio, "boss_roar", 0.04, -1.5)
			elif b.sub_stage == 2:
				_climb_air(b, delta, focus_pos, world_map, 0.6, 3.6, 7.2, 8.0)
				b.desired_scale = Vector3(1.30, 1.12, 1.0)
				b.skill_col = 10
				b.step_cd -= delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					var b_wave: int = 4 - b.sub_step
					b.sub_step -= 1
					b.step_cd = 0.16 * p
					var tgt_u: Vector3 = b.cycle_to_next_target(focus_pos)
					var muz_12: Vector3 = b.muzzle_3d()
					for side_u in range(2):
						var sgn_u: float = -1.0 if side_u == 0 else 1.0
						for tier_u in range(3):
							var w_orig: Vector3 = muz_12 + perp_p * (sgn_u * (2.2 + float(tier_u) * 0.95)) + Vector3(0.0, (float(tier_u) - 1.0) * 1.1, 0.0)
							var f_v: Vector3 = b.aim_vel(w_orig, tgt_u, 9.5, 0.85).rotated(Vector3.UP, sgn_u * float(b_wave) * 0.07)
							b.fire_wave(actions, w_orig, f_v, b.dmg(0.84), c_gold if ((tier_u + b_wave) % 2 == 0) else c_cyan, 1.24, {"mode": "accel_lance", "accel": 28.0, "max_speed": 32.0}, 2.4)
					_sfx(audio, "swing", 0.08, -3.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.34 * p
			else:
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()
