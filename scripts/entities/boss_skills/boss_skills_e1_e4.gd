class_name BossSkillsE1E4
extends RefCounted

## Handcrafted 48-Skill Multi-Stage Combat Pack for Event Bosses #E1..#E4 (4 Bosses x 12 Unique Skills):
##   - E1: boss_e1_sakura_stag_kami     (Hanami — Sakura Kirin Kami)
##   - E2: boss_e2_bloodmoon_jester      (Pierrot — Bloodmoon Marionette Jester)
##   - E3: boss_e3_sky_galleon_tempest   (Skydrake — Sky-Pirate Tempest Galleon)
##   - E4: boss_e4_mirage_sand_sphinx    (Aurea — Mirage Sand Sphinx Queen)

const LABELS_E1: Array[String] = [
	"BƯỚC NHẢY KỲ LÂN ĐẠP MÂY",
	"CƠN LỐC CÁNH HOA ANH ĐÀO",
	"NGŨ GIÁC LINH ĐÀN SHINTO",
	"TIẾNG CHUÔNG ĐỀN THẦN SUZU",
	"LỘC GIÁC XUNG PHONG",
	"MƯA HOA XUÂN RƠI",
	"DÂY THỪNG THIÊNG SHIMENAWA",
	"LINH HỒN RỪNG XUÂN",
	"CÀNH ĐÀO ĐÂM CHỒI",
	"VŨ ĐIỆU GIÓ XUÂN XOÁY",
	"ÁNH NGỌC BÍCH THẦN THÚ",
	"BÁCH HOA KHAI XUÂN THẦN LỘC",
]

const LABELS_E2: Array[String] = [
	"QUẠT BÀI TAROT TỬ THẦN",
	"DÂY RỐI GIẬT NGƯỢC",
	"HỘP NHẠC BẤT NGỜ",
	"ĐIỆU NHÀO LỘN QUẢ TRÁM",
	"PHÂN THÂN SÂN KHẤU KỊCH",
	"CHUÔNG VÀNG LENG KENG",
	"BỐN CHẤT BÀI ĐỊNH MỆNH",
	"DÂY TƠ RỐI CẮT CHÉO",
	"NỤ CƯỜI MẶT NẠ SỨ",
	"ĐIỆU VAN XOÁY HUYẾT NGUYỆT",
	"MÀN KỊCH ĐẢO NGƯỢC",
	"ĐÊM DIỄN CUỐI CÙNG DƯỚI TRĂNG MÁU",
]

const LABELS_E3: Array[String] = [
	"PHÁO HÔNG TỀ XẠ",
	"THẢ MỎ NEO NGHÌN CÂN",
	"HƠI THỞ ĐẦU RỒNG VÀNG",
	"ĐẠN PHÁO NẢY SÀN TÀU",
	"CÁNH BUỒM BÃO TÁP",
	"MƯA PHÁO CỐI HẢI TẶC",
	"TUA-BIN KHÍ ĐỘNG QUÁ TẢI",
	"MŨI TÀU HÚC PHÁ BĂNG",
	"THÙNG THUỐC SÚNG TRÔI DẠT",
	"ĐẠN XÍCH CẮT CỘT BUỒM",
	"ĐÈN LỒNG ĐÀI LÁI DẪN BẮN",
	"HẢI CHIẾN BÃO TỪ TINH GIỚI",
]

const LABELS_E4: Array[String] = [
	"BỐN CỘT ĐÁ OBELISK VƯƠNG TRIỀU",
	"BÃO CÁT SA MẠC CUỐN",
	"ẢO ẢNH ỐC ĐẢO",
	"VŨ TIỄN CHIM ƯNG VÀNG",
	"ÁNH NHÌN RẮN THẦN URAEUS",
	"CÁT LÚN KIM TỰ THÁP",
	"CÚ VỒ SƯ TỬ HOÀNG GIA",
	"PHÙ ĐIÊU ANKH HỒI TRIỀU",
	"LÍNH CANH TƯỢNG CÁT",
	"LỜI NGUYỀN MỘ CỔ PHARAOH",
	"MẶT TRỜI SA MẠC THIÊU ĐỐT",
	"PHÁN QUYẾT NỮ VƯƠNG AI CẬP",
]


static func get_all_labels(boss_id: String) -> Array[String]:
	var src: Array[String] = []
	match boss_id:
		"boss_e1_sakura_stag_kami":
			src = LABELS_E1
		"boss_e2_bloodmoon_jester":
			src = LABELS_E2
		"boss_e3_sky_galleon_tempest":
			src = LABELS_E3
		"boss_e4_mirage_sand_sphinx":
			src = LABELS_E4
		_:
			return []
	var out: Array[String] = []
	for s: String in src:
		out.append(s)
	return out


static func get_skill_label(boss_id: String, sk: int) -> String:
	var labels: Array[String] = get_all_labels(boss_id)
	if sk >= 1 and sk <= labels.size():
		return labels[sk - 1]
	return "TUYỆT KỸ TINH GIỚI"


static func start_skill(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var id: String = String(b.boss_id)
	var skill_idx: int = clampi(sk, 1, 12)
	match id:
		"boss_e1_sakura_stag_kami":
			_start_e1(b, skill_idx, focus_pos, vfx, audio)
		"boss_e2_bloodmoon_jester":
			_start_e2(b, skill_idx, focus_pos, vfx, audio)
		"boss_e3_sky_galleon_tempest":
			_start_e3(b, skill_idx, focus_pos, vfx, audio)
		"boss_e4_mirage_sand_sphinx":
			_start_e4(b, skill_idx, focus_pos, vfx, audio)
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
	var id: String = String(b.boss_id)
	var skill_idx: int = clampi(sk, 1, 12)
	match id:
		"boss_e1_sakura_stag_kami":
			_step_e1(b, skill_idx, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_e2_bloodmoon_jester":
			_step_e2(b, skill_idx, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_e3_sky_galleon_tempest":
			_step_e3(b, skill_idx, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_e4_mirage_sand_sphinx":
			_step_e4(b, skill_idx, delta, world_map, focus_pos, vfx, audio, actions)
		_:
			b.finish_skill()


# ==============================================================================
# SHARED HELPERS
# ==============================================================================

static func _gy(world_map: World3DMap, p: Vector3) -> float:
	if world_map != null:
		return world_map.get_ground_y(p.x, p.z)
	return p.y


static func _ground_pt(b: Variant, world_map: World3DMap, p: Vector3, margin: float = 2.8) -> Vector3:
	var cl: Vector3 = b.clamp_arena(p, margin)
	cl.y = _gy(world_map, cl)
	return cl


static func _flat_dir(from_p: Vector3, to_p: Vector3, fallback: Vector3 = Vector3.FORWARD) -> Vector3:
	var d: Vector3 = Vector3(to_p.x - from_p.x, 0.0, to_p.z - from_p.z)
	if d.length_squared() > 0.0004:
		return d.normalized()
	return fallback


static func _sfx(audio: AudioManager, key: String, pitch_var: float = 0.08, vol_db: float = -4.0) -> void:
	if audio != null:
		audio.play_sfx(key, pitch_var, vol_db)


static func _burst(vfx: VfxManager, pos: Vector3, col: Color, count: int = 10, speed: float = 6.0, emi: bool = true) -> void:
	if vfx != null:
		vfx.spawn_burst(pos, col, count, speed, emi)


static func _ring(vfx: VfxManager, pos: Vector3, max_r: float, col: Color, speed: float = 11.5, harmless: bool = false) -> void:
	if vfx != null:
		vfx.spawn_shockwave_ring(pos, max_r, col, speed, harmless)


static func _trail(b: Variant, vfx: VfxManager, tint: Color, interval: float = 0.075, life: float = 0.26) -> void:
	if vfx == null:
		return
	var cd: float = float(b.afterimage_cd)
	if cd <= 0.0:
		b.afterimage_cd = interval
		b.spawn_afterimage(vfx, tint, life)


static func _orb_y(b: Variant, world_map: World3DMap, h_above_ground: float = 1.15) -> Vector3:
	var p: Vector3 = b.pos3
	return Vector3(p.x, _gy(world_map, p) + h_above_ground, p.z)


static func _flat_vel(dir: Vector3, spd: float, vy: float = 0.0) -> Vector3:
	var fd: Vector3 = Vector3(dir.x, 0.0, dir.z)
	if fd.length_squared() < 0.0004:
		fd = Vector3.FORWARD
	else:
		fd = fd.normalized()
	return Vector3(fd.x * spd, vy, fd.z * spd)


static func _fire_radial_burst(
	b: Variant,
	actions: Array[Dictionary],
	origin: Vector3,
	count: int,
	speed: float,
	base_angle: float,
	dmg_mult: float,
	col: Color,
	sc: float = 1.15,
	kin: Dictionary = {},
	life: float = 2.6,
	use_wave: bool = false
) -> void:
	var dval: int = b.dmg(dmg_mult)
	for i in range(count):
		var ang: float = base_angle + float(i) * TAU / float(maxi(1, count))
		var v: Vector3 = Vector3(cos(ang) * speed, 0.0, sin(ang) * speed)
		var orig_off: Vector3 = origin + Vector3(cos(ang) * 0.75, 0.0, sin(ang) * 0.75)
		if use_wave:
			b.fire_wave(actions, orig_off, v, dval, col, sc, kin, life)
		else:
			b.fire_orb(actions, orig_off, v, dval, col, sc, kin, life)


static func _aim_fan_vel(
	b: Variant,
	orig: Vector3,
	focus_pos: Vector3,
	yaw_offset: float,
	spd: float,
	y_off: float = 0.85,
	pitch_bias: float = 0.0
) -> Vector3:
	var base_v: Vector3 = b.aim_vel(orig, focus_pos, spd, y_off, pitch_bias)
	return base_v.rotated(Vector3.UP, yaw_offset)


static func _aim_beam_end(
	b: Variant,
	world_map: World3DMap,
	orig: Vector3,
	tgt: Vector3,
	length: float = 16.0,
	margin: float = 2.0
) -> Vector3:
	var diff: Vector3 = tgt - orig
	var dir3: Vector3 = diff.normalized() if diff.length_squared() > 0.0009 else Vector3(b.aim_dir.x, 0.0, b.aim_dir.z).normalized()
	if dir3.length_squared() < 0.0009:
		dir3 = Vector3.FORWARD
	var end_p: Vector3 = b.clamp_arena(orig + dir3 * maxf(length, diff.length() + 1.5), margin)
	end_p.y = maxf(_gy(world_map, end_p) + 0.25, end_p.y)
	return end_p


# ==============================================================================
# E1: SAKURA STAG KAMI — HANAMI (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _start_e1(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var pink: Color = Color("#ff88c6")
	var jade: Color = Color("#88ffda")
	var gold: Color = Color("#ffd870")
	var p0: Vector3 = b.pos3
	var d0: Vector3 = _flat_dir(p0, focus_pos, b.aim_dir)
	b.aim_dir = d0
	b.face_toward(d0)

	match sk:
		1: # BƯỚC NHẢY KỲ LÂN ĐẠP MÂY — 3 cloud-stepping leaps meeting airborne targets + mid-air 3D slams
			b.sub_step = 3
			b.state_timer = 0.36 * pc
			var land1: Vector3 = b.clamp_arena(focus_pos, 3.0)
			b.skill_pts = [p0, land1]
			b.skill_floats = [0.0, 0.66 * pc, 0.0, 5.5]
			if vfx != null:
				vfx.show_floor_dash_lane(p0, land1, 2.2, b.state_timer + 0.25)
			_burst(vfx, p0 + Vector3(0.0, 1.1, 0.0), pink, 12, 6.2)
			_sfx(audio, "jump", 0.06, -4.0)

		2: # CƠN LỐC CÁNH HOA ANH ĐÀO — swirling sine_slither sakura wind-streams
			b.sub_step = 5
			b.state_timer = 0.42 * pc
			b.custom_air_override = true
			_burst(vfx, p0 + Vector3(0.0, 2.0, 0.0), pink, 14, 6.8)
			_sfx(audio, "magic", 0.08, -4.0)

		3: # NGŨ GIÁC LINH ĐÀN SHINTO — exact 5-point Pentagram of sakura sigils + star-chord beams
			b.state_timer = 0.44 * pc
			b.sub_step = 0
			b.custom_air_override = true
			var ctr3: Vector3 = b.clamp_arena(focus_pos, 9.2)
			var a0_3: float = atan2(d0.z, d0.x)
			b.skill_pts = [ctr3]
			for i3 in range(5):
				var ang3: float = a0_3 + float(i3) * TAU / 5.0
				var vp3: Vector3 = b.clamp_arena(ctr3 + Vector3(cos(ang3) * 7.2, 0.0, sin(ang3) * 7.2), 2.5)
				b.skill_pts.append(vp3)
			_burst(vfx, p0 + Vector3(0.0, 1.8, 0.0), jade, 14, 7.0)
			_sfx(audio, "magic", 0.04, -3.5)

		4: # TIẾNG CHUÔNG ĐỀN THẦN SUZU — 3 harmonic jade-gold shockwave rings + spirit wisps
			b.sub_step = 3
			b.state_timer = 0.42 * pc
			b.custom_air_override = true
			_burst(vfx, p0 + Vector3(0.0, 1.5, 0.0), gold, 14, 6.5)
			_sfx(audio, "magic", 0.05, -3.0)

		5: # LỘC GIÁC XUNG PHONG — lowers cherry-wood antlers, charges down petal lane tossing side waves
			b.sub_step = 2 if b.phase >= 2 else 1
			b.state_timer = 0.48 * pc
			var lane_end5: Vector3 = b.clamp_arena(p0 + d0 * 18.0, 2.6)
			if vfx != null:
				vfx.show_floor_dash_lane(p0, lane_end5, 2.4, b.state_timer)
			_burst(vfx, p0 + d0 * 1.1 + Vector3(0.0, 1.3, 0.0), pink, 12, 6.0)
			_sfx(audio, "boss_roar", 0.08, -4.5)

		6: # MƯA HOA XUÂN RƠI — shakes antlers lofting 12 rain_plunge blossoms over spring sigils
			b.sub_step = 12
			b.state_timer = 0.40 * pc
			b.custom_air_override = true
			_burst(vfx, p0 + Vector3(0.0, 2.4, 0.0), pink, 16, 7.2)
			_sfx(audio, "magic", 0.06, -4.0)

		7: # DÂY THỪNG THIÊNG SHIMENAWA — braided perimeter ring of 8 lingering_mine talisman knots
			b.state_timer = 0.46 * pc
			b.custom_air_override = true
			var ctr7: Vector3 = b.clamp_arena(focus_pos, 9.5)
			b.skill_pts = [ctr7]
			b.skill_floats = [atan2(d0.z, d0.x)]
			_burst(vfx, p0 + Vector3(0.0, 1.6, 0.0), gold, 14, 6.4)
			_sfx(audio, "magic", 0.05, -4.0)

		8: # LINH HỒN RỪNG XUÂN — 6 gentle homing jade-pink kodama forest spirit orbs from antler tips
			b.sub_step = 6
			b.state_timer = 0.42 * pc
			_burst(vfx, p0 + Vector3(0.0, 2.1, 0.0), jade, 12, 5.8)
			_sfx(audio, "magic", 0.10, -4.0)

		9: # CÀNH ĐÀO ĐÂM CHỒI — hoof stamp sprouting 2 curving parallel rows of 4 cherry-bough pillars
			b.sub_step = 0
			b.state_timer = 0.42 * pc
			b.custom_air_override = true
			var side9: Vector3 = Vector3(-d0.z, 0.0, d0.x)
			b.skill_pts = [p0, d0, side9]
			_burst(vfx, p0 + Vector3(0.0, 1.4, 0.0), pink, 12, 6.0)
			_sfx(audio, "jump", 0.04, -4.5)

		10: # VŨ ĐIỆU GIÓ XUÂN XOÁY — wide circle prance trailing inward-drifting spiral_expand petal rings
			b.state_timer = 0.38 * pc
			b.custom_air_override = true
			var ctr10: Vector3 = b.clamp_arena(focus_pos, 10.5)
			var start_a10: float = atan2(p0.z - ctr10.z, p0.x - ctr10.x)
			b.skill_pts = [ctr10]
			b.skill_floats = [start_a10, 0.0, 1.68 * pc]
			_burst(vfx, p0 + Vector3(0.0, 1.3, 0.0), jade, 12, 6.4)
			_sfx(audio, "magic", 0.08, -4.0)

		11: # ÁNH NGỌC BÍCH THẦN THÚ — jade eyes flash firing twin zigzag_bolt emerald-pink kami rays
			b.sub_step = 3
			b.state_timer = 0.46 * pc
			b.skill_floats = [0.0]
			_burst(vfx, p0 + d0 * 0.9 + Vector3(0.0, 1.7, 0.0), jade, 12, 6.2)
			_sfx(audio, "magic", 0.05, -3.5)

		_: # 12: BÁCH HOA KHAI XUÂN THẦN LỘC — Ultimate: Shinto Pentagram + 3D Jade Beam + sakura storm + 3 Kirin sky-bounds
			b.state_timer = 0.54 * pc
			b.sub_step = 3
			b.custom_air_override = true
			var ctr12: Vector3 = b.clamp_arena(focus_pos, 9.2)
			var a0_12: float = atan2(d0.z, d0.x)
			b.skill_pts = [ctr12]
			for i12 in range(5):
				var ang12: float = a0_12 + float(i12) * TAU / 5.0
				b.skill_pts.append(b.clamp_arena(ctr12 + Vector3(cos(ang12) * 7.4, 0.0, sin(ang12) * 7.4), 2.5))
			b.skill_floats = [0.0, 0.56 * pc, 5.5, 0.0]
			if vfx != null:
				vfx.spawn_floating_text(p0 + Vector3(0.0, 3.2, 0.0), "BÁCH HOA KHAI XUÂN!", pink, 1.25)
			_burst(vfx, p0 + Vector3(0.0, 2.0, 0.0), pink, 22, 8.2)
			_sfx(audio, "boss_roar", 0.04, -2.5)


static func _step_e1(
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
	var pink: Color = Color("#ff88c6")
	var jade: Color = Color("#88ffda")
	var gold: Color = Color("#ffd870")
	var col_p: Color = b.pcol()
	var d_p: Vector3 = _flat_dir(b.pos3, focus_pos, b.aim_dir)

	match sk:
		1: # BƯỚC NHẢY KỲ LÂN ĐẠP MÂY
			if b.skill_pts.size() < 2 or b.skill_floats.size() < 4:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.22, 0.78, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.custom_air_override = true
					b.skill_pts[0] = b.pos3
					var land_p: Vector3 = _ground_pt(b, world_map, focus_pos, 3.0)
					b.skill_pts[1] = land_p
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.66 * pc
					b.skill_floats[2] = 0.0
					b.skill_floats[3] = clampf(maxf(3.8, b.target_alt(focus_pos, world_map) + 1.2), 3.8, 13.5)
					_sfx(audio, "jump", 0.08, -3.0)
			elif b.sub_stage == 1:
				b.custom_air_override = true
				var el: float = float(b.skill_floats[0]) + delta
				var dur: float = maxf(0.20, float(b.skill_floats[1]))
				b.skill_floats[0] = el
				var u: float = clampf(el / dur, 0.0, 1.0)
				var sp0: Vector3 = b.skill_pts[0]
				var sp1: Vector3 = b.skill_pts[1]
				var peak_h1: float = float(b.skill_floats[3])
				b.pos3.x = lerpf(sp0.x, sp1.x, u)
				b.pos3.z = lerpf(sp0.z, sp1.z, u)
				b.air_height = sin(u * PI) * peak_h1
				b.face_toward(_flat_dir(sp0, sp1, b.aim_dir))
				b.skill_col = 9 if u < 0.55 else 10
				b.desired_scale = Vector3(0.86, 1.20, 1.0) if u < 0.85 else Vector3(1.16, 0.88, 1.0)
				_trail(b, vfx, pink if (b.sub_step % 2 == 1) else jade, 0.065, 0.28)
				if u >= 0.48 and float(b.skill_floats[2]) < 0.5:
					b.skill_floats[2] = 1.0
					var apex1: Vector3 = b.muzzle_3d(0.0)
					b.emit_slam_3d(actions, apex1, 3.4, b.dmg(0.88))
					_ring(vfx, apex1, 8.8, jade, 11.5, true)
					b.fire_radial_3d(actions, apex1, focus_pos, 6, 11.6, b.dmg(0.72), jade, 1.08, {"mode": "straight"}, 2.1, false, atan2(d_p.z, d_p.x))
					_burst(vfx, apex1, Color("#ffd2ea"), 12, 6.2)
					_sfx(audio, "magic", 0.10, -4.0)
				if u >= 1.0:
					b.air_height = 0.0
					var gp: Vector3 = _ground_pt(b, world_map, b.pos3, 2.5)
					b.emit_slam(actions, gp, 3.1, b.dmg(0.95), 1.45)
					b.spawn_sigil(vfx, world_map, gp, 2.35, 0.72 * pc, pink, b.dmg(0.85), true)
					_ring(vfx, gp, 10.5, pink, 11.5, false)
					b.fire_radial_3d(actions, b.muzzle_3d(0.1), focus_pos, 6, 11.0, b.dmg(0.72), pink, 1.05, {"mode": "straight"}, 2.1, false, atan2(d_p.z, d_p.x))
					_burst(vfx, gp + Vector3(0.0, 0.9, 0.0), Color("#ffd2ea"), 16, 7.2)
					_sfx(audio, "mine_hit", 0.08, -3.5)
					b.sub_step -= 1
					if b.sub_step > 0:
						b.sub_stage = 2
						b.state_timer = 0.18 * pc
					else:
						b.sub_stage = 3
						b.state_timer = 0.38 * pc
			elif b.sub_stage == 2:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.24, 0.76, 1.0)
				var next_t: Vector3 = b.cycle_to_next_target(focus_pos)
				b.face_toward(_flat_dir(b.pos3, next_t, d_p))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.skill_pts[0] = b.pos3
					var land_n: Vector3 = _ground_pt(b, world_map, next_t, 3.0)
					b.skill_pts[1] = land_n
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.62 * pc
					b.skill_floats[2] = 0.0
					b.skill_floats[3] = clampf(maxf(3.8, b.target_alt(next_t, world_map) + 1.2), 3.8, 13.5)
					if vfx != null:
						vfx.show_floor_dash_lane(b.pos3, land_n, 2.1, 0.45 * pc)
					_sfx(audio, "jump", 0.10, -3.0)
			else:
				b.state_timer -= delta
				b.custom_air_override = false
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # CƠN LỐC CÁNH HOA ANH ĐÀO
			var tgt_alt2: float = b.target_alt(focus_pos, world_map)
			var hov2: float = clampf(0.95 + tgt_alt2 * 0.45, 0.95, 4.2)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov2, minf(1.0, delta * 7.0))
				b.skill_col = 8
				b.desired_scale = Vector3(0.88, 1.18, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.state_timer = 1.6 * pc
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = hov2 + sin(b.anim_time * 9.0) * 0.18
				b.skill_col = 9 + (int(floor(b.anim_time * 10.0)) % 3)
				b.face_toward(d_p)
				var perp2: Vector3 = Vector3(-d_p.z, 0.0, d_p.x)
				b.pos3 += perp2 * (4.4 if (b.sub_step % 2 == 0) else -4.4) * delta
				_trail(b, vfx, pink, 0.11, 0.24)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.24 * pc
					var orig2: Vector3 = b.muzzle_3d(0.15)
					var a_off2: float = float(3 - b.sub_step) * 0.14
					var v2_main: Vector3 = _aim_fan_vel(b, orig2, focus_pos, a_off2, 13.8, 0.85)
					var v2_vert: Vector3 = _aim_fan_vel(b, orig2 + Vector3(0.0, 0.45, 0.0), focus_pos, a_off2, 14.5, 0.85)
					b.fire_orb(actions, orig2, v2_main, b.dmg(0.80), pink, 1.18, {"mode": "sine_slither", "freq": 8.5, "amp": 1.45, "phase": 0.0, "vertical": false}, 2.7)
					b.fire_orb(actions, orig2, v2_main, b.dmg(0.80), Color("#ffd2ea"), 1.14, {"mode": "sine_slither", "freq": 8.5, "amp": 1.45, "phase": PI, "vertical": false}, 2.7)
					b.fire_orb(actions, orig2 + Vector3(0.0, 0.45, 0.0), v2_vert, b.dmg(0.82), jade, 1.10, {"mode": "sine_slither", "freq": 7.5, "amp": 0.55, "phase": 0.5, "vertical": true}, 2.6)
					var climb_v2: float = clampf(tgt_alt2 * 0.65, 1.0, 3.6)
					var base_y2: float = _gy(world_map, b.pos3) + 0.95
					var base_a2: float = atan2(d_p.z, d_p.x) + float(5 - b.sub_step) * 0.62
					for k2 in range(3):
						var ka2: float = base_a2 + float(k2) * TAU / 3.0
						var sp_p2: Vector3 = Vector3(b.pos3.x + cos(ka2) * 1.4, base_y2, b.pos3.z + sin(ka2) * 1.4)
						b.fire_orb(actions, sp_p2, Vector3.ZERO, b.dmg(0.74), pink if (k2 % 2 == 0) else jade, 1.12, {"mode": "spiral_expand", "center": b.pos3, "angle": ka2, "radius": 1.4, "ang_vel": 3.4, "rad_vel": 3.1, "base_y": base_y2, "y_osc": 0.30, "climb_vel": climb_v2}, 2.55)
					_burst(vfx, orig2, pink, 6, 5.2)
					_sfx(audio, "swing", 0.12, -5.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # NGŨ GIÁC LINH ĐÀN SHINTO
			if b.skill_pts.size() < 6:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 1.45, minf(1.0, delta * 6.0))
				b.skill_col = 8
				b.desired_scale = Vector3(0.92, 1.12, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = 1.45 + sin(b.anim_time * 7.0) * 0.15
				b.skill_col = 10
				if b.step_cd <= 0.0 and b.sub_step < 5:
					b.step_cd = 0.13 * pc
					var i3: int = b.sub_step
					var p_a: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + i3], 2.5)
					var p_b: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((i3 + 2) % 5)], 2.5)
					b.spawn_tall_sigil(vfx, world_map, p_a, 2.05, 1.15 * pc, pink if (i3 % 2 == 0) else jade, b.dmg(0.95), 8.6)
					b.spawn_beam(vfx, p_a, p_b, 0.90, 0.55 * pc, gold, 0)
					_burst(vfx, p_a + Vector3(0.0, 0.6, 0.0), pink, 6, 4.5)
					_sfx(audio, "magic", 0.08, -5.0)
					b.sub_step += 1
				if b.sub_step >= 5:
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			elif b.sub_stage == 2:
				b.state_timer -= delta
				b.skill_col = 9
				if b.state_timer <= 0.0:
					for j3 in range(5):
						var pa3: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + j3], 2.5)
						var pb3: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((j3 + 2) % 5)], 2.5)
						b.spawn_beam(vfx, pa3, pb3, 1.12, 0.72 * pc, pink if (j3 % 2 == 0) else jade, b.dmg(0.82))
					var c3: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 2.5)
					_ring(vfx, c3, 11.0, pink, 12.0, false)
					_sfx(audio, "boss_explode", 0.06, -4.0)
					b.sub_stage = 3
					b.state_timer = 0.42 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # TIẾNG CHUÔNG ĐỀN THẦN SUZU
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.12, 0.92, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				var hov4: float = clampf(0.65 + b.target_alt(focus_pos, world_map) * 0.5, 0.65, 4.2)
				b.air_height = lerpf(b.air_height, hov4, minf(1.0, delta * 7.0))
				b.skill_col = 10
				b.desired_scale = Vector3(1.08, 1.04, 1.0)
				b.face_toward(d_p)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.42 * pc
					var toll_idx: int = 3 - b.sub_step
					var gp4: Vector3 = _ground_pt(b, world_map, b.pos3, 2.5)
					var ring_col: Color = gold if (toll_idx % 2 == 0) else jade
					var orig4: Vector3 = b.muzzle_3d(0.20)
					_ring(vfx, gp4, 13.8, ring_col, 10.5 + float(toll_idx) * 1.4, false)
					b.emit_slam(actions, gp4, 2.9, b.dmg(0.85), 1.35)
					b.emit_slam_3d(actions, orig4, 3.6, b.dmg(0.86))
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 2.55, 0.68 * pc, ring_col, b.dmg(0.84))
					var base_a4: float = atan2(d_p.z, d_p.x) + float(toll_idx) * 0.40
					b.fire_radial_3d(actions, orig4, focus_pos, 4, 11.4, b.dmg(0.75), ring_col, 1.12, {"mode": "time_freeze_resume", "freeze_at": 0.26, "freeze_dur": 0.46, "resume_mult": 1.42}, 2.6, false, base_a4)
					_burst(vfx, orig4, gold, 14, 7.0)
					_sfx(audio, "magic", 0.04, -2.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # LỘC GIÁC XUNG PHONG
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.24, 0.76, 1.0)
				b.aim_dir = d_p
				b.face_toward(b.aim_dir)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.56 * pc
					b.step_cd = 0.08
					b.vel3 = b.aim_dir * 21.5
					_sfx(audio, "swing", 0.06, -3.0)
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.step_cd -= delta
				b.pos3 += b.vel3 * delta
				b.skill_col = 5 + (int(floor(b.anim_time * 14.0)) % 3)
				b.desired_scale = Vector3(1.18, 0.90, 1.0)
				_trail(b, vfx, pink, 0.06, 0.24)
				if b.step_cd <= 0.0:
					b.step_cd = 0.12 * pc
					var orig5: Vector3 = _orb_y(b, world_map, 1.05)
					var a5: float = atan2(b.aim_dir.z, b.aim_dir.x)
					var al5: float = a5 - deg_to_rad(64.0)
					var ar5: float = a5 + deg_to_rad(64.0)
					b.fire_wave(actions, orig5, Vector3(cos(al5), 0.0, sin(al5)) * 12.2, b.dmg(0.78), pink, 1.18, {"mode": "straight"}, 2.1)
					b.fire_wave(actions, orig5, Vector3(cos(ar5), 0.0, sin(ar5)) * 12.2, b.dmg(0.78), jade, 1.18, {"mode": "straight"}, 2.1)
					_burst(vfx, orig5, pink, 4, 4.5)
				if b.state_timer <= 0.0:
					b.sub_step -= 1
					if b.sub_step > 0:
						b.sub_stage = 0
						b.state_timer = 0.34 * pc
						var nt5: Vector3 = b.cycle_to_next_target(focus_pos)
						b.aim_dir = _flat_dir(b.pos3, nt5, d_p)
						b.face_toward(b.aim_dir)
						if vfx != null:
							vfx.show_floor_dash_lane(b.pos3, b.clamp_arena(b.pos3 + b.aim_dir * 18.0, 2.6), 2.4, b.state_timer)
					else:
						b.sub_stage = 2
						b.state_timer = 0.36 * pc
						b.vel3 = Vector3.ZERO
						_ring(vfx, _ground_pt(b, world_map, b.pos3, 2.5), 9.0, pink, 11.5, true)
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # MƯA HOA XUÂN RƠI
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 2.1, minf(1.0, delta * 7.0))
				b.skill_col = 8
				b.desired_scale = Vector3(1.08, 1.06, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = 2.1 + sin(b.anim_time * 12.0) * 0.20
				b.skill_col = 10
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.085 * pc
					var idx6: int = 12 - b.sub_step
					var ang6: float = float(idx6) * 1.15 + randf_range(-0.22, 0.22)
					var rad6: float = 0.8 if (idx6 % 4 == 0) else randf_range(2.2, 6.2)
					var tgt6: Vector3 = focus_pos if (idx6 % 4 == 0) else (focus_pos + Vector3(cos(ang6) * rad6, 0.0, sin(ang6) * rad6))
					var spot6: Vector3 = _ground_pt(b, world_map, tgt6, 2.6)
					var erupt6: bool = (idx6 % 3 == 0)
					if erupt6:
						b.spawn_tall_sigil(vfx, world_map, spot6, 1.75, 0.92 * pc, pink if (idx6 % 2 == 0) else jade, b.dmg(0.75), 8.2)
					else:
						b.spawn_sigil(vfx, world_map, spot6, 1.75, 0.92 * pc, pink if (idx6 % 2 == 0) else jade, 0, false)
					var sky_p6: Vector3 = Vector3(spot6.x + randf_range(-0.4, 0.4), maxf(spot6.y + 9.6, focus_pos.y + 7.5), spot6.z + randf_range(-0.4, 0.4))
					b.fire_orb(actions, sky_p6, Vector3(0.0, -1.5, 0.0), b.dmg(0.80), pink if (idx6 % 2 == 0) else Color("#ffd2ea"), 1.24, {"mode": "rain_plunge", "grav": 13.5, "splash_count": 4, "splash_speed": 10.2, "spherical_3d": true}, 2.4)
					if idx6 % 3 == 0:
						_sfx(audio, "magic", 0.14, -5.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.46 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # DÂY THỪNG THIÊNG SHIMENAWA
			if b.skill_pts.is_empty() or b.skill_floats.is_empty():
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 1.05, minf(1.0, delta * 7.0))
				b.skill_col = 8
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var ctr7: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 9.5)
					var a0_7: float = float(b.skill_floats[0])
					var knots: Array[Vector3] = []
					var knot_y7: float = clampf(b.target_alt(focus_pos, world_map) * 0.55 + 1.05, 1.05, 4.4)
					for k7 in range(8):
						var ka7: float = a0_7 + float(k7) * TAU / 8.0
						var kp7: Vector3 = _ground_pt(b, world_map, ctr7 + Vector3(cos(ka7) * 7.2, 0.0, sin(ka7) * 7.2), 2.5)
						var kp7_air: Vector3 = kp7 + Vector3(0.0, knot_y7, 0.0)
						knots.append(kp7_air)
						var drift7: Vector3 = (ctr7 - kp7).normalized() * 1.4
						b.fire_orb(actions, kp7_air, Vector3(drift7.x, 0.0, drift7.z), b.dmg(0.84), gold if (k7 % 2 == 0) else pink, 1.28, {"mode": "lingering_mine", "rise_speed": 0.16, "burst_count": 5, "burst_speed": 10.8, "spherical_3d": true}, 2.4)
					for k7b in range(8):
						b.spawn_beam(vfx, knots[k7b], knots[(k7b + 1) % 8], 0.65, 1.45 * pc, gold, b.dmg(0.62))
					_ring(vfx, ctr7, 9.0, gold, 11.5, true)
					_sfx(audio, "magic", 0.04, -3.5)
					b.state_timer = 0.48 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # LINH HỒN RỪNG XUÂN
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.06, 1.08, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 9
				b.face_toward(d_p)
				var back_p: Vector3 = -d_p * 2.2
				b.pos3 += back_p * delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.14 * pc
					var idx8: int = 6 - b.sub_step
					var side_sign8: float = 1.0 if (idx8 % 2 == 0) else -1.0
					var perp8: Vector3 = Vector3(-d_p.z, 0.0, d_p.x) * side_sign8
					var orig8: Vector3 = b.muzzle_3d(0.40) + perp8 * 0.95
					var aim8_dir: Vector3 = b.aim_vel(orig8, focus_pos, 1.0, 0.85)
					var launch8: Vector3 = (aim8_dir * 0.65 + perp8 * 0.70 + Vector3(0.0, 0.16, 0.0)).normalized() * 11.8
					var col8: Color = jade if (idx8 % 2 == 0) else pink
					b.fire_orb(actions, orig8, launch8, b.dmg(0.80), col8, 1.18, {"mode": "homing", "delay": 0.20, "homing_dur": 2.0, "turn_rate": 2.95, "target_y": 0.90}, 3.1)
					_burst(vfx, orig8, col8, 5, 4.5)
					_sfx(audio, "magic", 0.14, -5.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # CÀNH ĐÀO ĐÂM CHỒI
			if b.skill_pts.size() < 3:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 1.25, minf(1.0, delta * 7.0))
				b.skill_col = 8
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.air_height = 0.0
					b.emit_slam(actions, _ground_pt(b, world_map, b.pos3, 2.5), 2.8, b.dmg(0.85), 1.35)
					_ring(vfx, _ground_pt(b, world_map, b.pos3, 2.5), 7.5, pink, 10.5, true)
					_sfx(audio, "mine_hit", 0.06, -3.5)
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 10.0))
				b.skill_col = 10
				if b.step_cd <= 0.0 and b.sub_step < 4:
					b.step_cd = 0.16 * pc
					var orig9: Vector3 = b.skill_pts[0]
					var fwd9: Vector3 = b.skill_pts[1]
					var side9: Vector3 = b.skill_pts[2]
					var along9: float = 2.8 + float(b.sub_step) * 3.1
					var curve9: float = sin(float(b.sub_step) * 0.95) * 2.1
					var mid9: Vector3 = orig9 + fwd9 * along9 + side9 * curve9
					var left9: Vector3 = _ground_pt(b, world_map, mid9 - side9 * 2.35, 2.5)
					var right9: Vector3 = _ground_pt(b, world_map, mid9 + side9 * 2.35, 2.5)
					b.spawn_tall_sigil(vfx, world_map, left9, 1.95, 0.72 * pc, pink, b.dmg(0.95), 8.2)
					b.spawn_tall_sigil(vfx, world_map, right9, 1.95, 0.72 * pc, jade, b.dmg(0.95), 8.2)
					_burst(vfx, left9 + Vector3(0.0, 0.7, 0.0), pink, 5, 4.5)
					_burst(vfx, right9 + Vector3(0.0, 0.7, 0.0), jade, 5, 4.5)
					_sfx(audio, "block_break", 0.10, -5.0)
					b.sub_step += 1
				if b.sub_step >= 4:
					b.sub_stage = 2
					b.state_timer = 0.44 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # VŨ ĐIỆU GIÓ XUÂN XOÁY
			if b.skill_pts.is_empty() or b.skill_floats.size() < 3:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				var ctr10_0: Vector3 = b.skill_pts[0]
				var a10_0: float = float(b.skill_floats[0])
				var entry10: Vector3 = _ground_pt(b, world_map, ctr10_0 + Vector3(cos(a10_0) * 8.8, 0.0, sin(a10_0) * 8.8), 2.8)
				b.pos3.x = lerpf(b.pos3.x, entry10.x, minf(1.0, delta * 5.0))
				b.pos3.z = lerpf(b.pos3.z, entry10.z, minf(1.0, delta * 5.0))
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.skill_floats[1] = 0.0
					_sfx(audio, "jump", 0.08, -4.0)
			elif b.sub_stage == 1:
				var el10: float = float(b.skill_floats[1]) + delta
				var dur10: float = maxf(0.4, float(b.skill_floats[2]))
				b.skill_floats[1] = el10
				var u10: float = clampf(el10 / dur10, 0.0, 1.0)
				var ctr10: Vector3 = b.skill_pts[0]
				var theta10: float = float(b.skill_floats[0]) + u10 * (TAU * 0.85)
				var target_p10: Vector3 = _ground_pt(b, world_map, ctr10 + Vector3(cos(theta10) * 8.8, 0.0, sin(theta10) * 8.8), 2.8)
				var tgt_alt10: float = b.target_alt(focus_pos, world_map)
				var climb_v10: float = clampf(tgt_alt10 * 0.65, 1.0, 3.6)
				b.pos3.x = lerpf(b.pos3.x, target_p10.x, minf(1.0, delta * 9.5))
				b.pos3.z = lerpf(b.pos3.z, target_p10.z, minf(1.0, delta * 9.5))
				b.air_height = clampf(0.45 + tgt_alt10 * 0.45, 0.45, 3.8) + absf(sin(u10 * PI * 4.0)) * 0.95
				b.skill_col = 4 + (int(floor(b.anim_time * 10.0)) % 4)
				b.face_toward(_flat_dir(b.pos3, ctr10, d_p))
				_trail(b, vfx, jade, 0.085, 0.24)
				b.step_cd -= delta
				if b.step_cd <= 0.0:
					b.step_cd = 0.24 * pc
					var y10: float = _gy(world_map, ctr10) + 0.95
					for k10 in range(3):
						var a10: float = theta10 + float(k10) * TAU / 3.0
						var sp_orig10: Vector3 = Vector3(ctr10.x + cos(a10) * 8.6, y10, ctr10.z + sin(a10) * 8.6)
						var pcol10: Color = pink if (k10 % 2 == 0) else jade
						b.fire_orb(actions, sp_orig10, Vector3.ZERO, b.dmg(0.78), pcol10, 1.15, {"mode": "spiral_expand", "center": ctr10, "angle": a10, "radius": 8.6, "ang_vel": 2.5, "rad_vel": -3.1, "base_y": y10, "y_osc": 0.35, "climb_vel": climb_v10}, 2.55)
					_sfx(audio, "magic", 0.14, -5.5)
				if u10 >= 1.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # ÁNH NGỌC BÍCH THẦN THÚ
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.12, 0.92, 1.0)
				b.face_toward(d_p)
				if b.skill_floats.size() >= 1 and float(b.skill_floats[0]) < 0.5:
					b.skill_floats[0] = 1.0
					var orig11_0: Vector3 = b.muzzle_3d(0.25)
					var beam_w11: Vector3 = _aim_beam_end(b, world_map, orig11_0, focus_pos + Vector3(0.0, 0.85, 0.0), 16.5, 2.2)
					b.spawn_beam(vfx, orig11_0, beam_w11, 0.85, b.state_timer, jade, 0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 10
				b.face_toward(d_p)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.24 * pc
					var orig11: Vector3 = b.muzzle_3d(0.25)
					var zig_a: float = 0.78
					var beam_e11: Vector3 = _aim_beam_end(b, world_map, orig11, focus_pos + Vector3(0.0, 0.85, 0.0), 16.5, 2.2)
					b.spawn_beam(vfx, orig11, beam_e11, 1.06, 0.24 * pc, jade, b.dmg(0.88))
					var v_left11: Vector3 = _aim_fan_vel(b, orig11, focus_pos, -zig_a * 0.5, 16.2, 0.85)
					var v_right11: Vector3 = _aim_fan_vel(b, orig11, focus_pos, zig_a * 0.5, 16.2, 0.85)
					b.fire_orb(actions, orig11, v_left11, b.dmg(0.86), jade, 1.18, {"mode": "zigzag_bolt", "interval": 0.21, "angle": zig_a, "zig_sign": 1.0}, 2.5)
					b.fire_orb(actions, orig11, v_right11, b.dmg(0.86), pink, 1.18, {"mode": "zigzag_bolt", "interval": 0.21, "angle": zig_a, "zig_sign": -1.0}, 2.5)
					if b.sub_step == 1:
						b.fire_radial_3d(actions, orig11, focus_pos, 8, 12.6, b.dmg(0.76), pink, 1.14, {"mode": "straight"}, 2.2, false, atan2(d_p.z, d_p.x))
					_burst(vfx, orig11 + d_p * 0.6, jade, 8, 5.8)
					_sfx(audio, "magic", 0.08, -3.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		_: # 12: BÁCH HOA KHAI XUÂN THẦN LỘC (Ultimate)
			if b.skill_pts.size() < 6 or b.skill_floats.size() < 4:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				var hov12: float = clampf(maxf(2.8, b.target_alt(focus_pos, world_map) + 1.0), 2.8, 7.2)
				b.air_height = lerpf(b.air_height, hov12, minf(1.0, delta * 6.0))
				b.skill_col = 8
				b.desired_scale = Vector3(0.94, 1.14, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					for i12 in range(5):
						var va12: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + i12], 2.5)
						var vb12: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((i12 + 2) % 5)], 2.5)
						b.spawn_tall_sigil(vfx, world_map, va12, 2.2, 0.95 * pc, pink if (i12 % 2 == 0) else jade, b.dmg(0.95), 9.0)
						b.spawn_beam(vfx, va12, vb12, 1.18, 0.95 * pc, pink if (i12 % 2 == 0) else gold, b.dmg(0.85))
					var c12: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 2.5)
					var orig12_0: Vector3 = b.muzzle_3d(0.25)
					var jade_e12: Vector3 = _aim_beam_end(b, world_map, orig12_0, focus_pos + Vector3(0.0, 0.85, 0.0), 17.5, 2.2)
					b.spawn_beam(vfx, orig12_0, jade_e12, 1.22, 0.85 * pc, jade, b.dmg(0.88))
					b.fire_radial_3d(actions, orig12_0, focus_pos, 10, 13.0, b.dmg(0.82), pink, 1.18, {"mode": "straight"}, 2.4, true, atan2(d_p.z, d_p.x))
					for r12 in range(10):
						var ang12: float = float(r12) * TAU / 10.0 + 0.2
						var rad12: float = 2.0 + float(r12 % 3) * 2.2
						var sp12: Vector3 = _ground_pt(b, world_map, c12 + Vector3(cos(ang12) * rad12, 0.0, sin(ang12) * rad12), 2.5)
						var sky_y12: float = maxf(sp12.y + 10.5, focus_pos.y + 8.0)
						b.fire_orb(actions, Vector3(sp12.x, sky_y12, sp12.z), Vector3(0.0, -1.8, 0.0), b.dmg(0.82), Color("#ffd2ea"), 1.26, {"mode": "rain_plunge", "grav": 14.5, "splash_count": 4, "splash_speed": 10.8, "spherical_3d": true}, 2.4)
					_sfx(audio, "boss_explode", 0.05, -2.5)
					b.sub_step = 3
					b.skill_pts[0] = b.pos3
					b.skill_pts[1] = _ground_pt(b, world_map, focus_pos, 3.0)
					b.skill_floats = [0.0, 0.56 * pc, clampf(maxf(5.5, b.target_alt(focus_pos, world_map) + 1.4), 5.5, 14.0), 0.0]
			elif b.sub_stage == 1:
				b.custom_air_override = true
				var el12: float = float(b.skill_floats[0]) + delta
				var dur12: float = maxf(0.20, float(b.skill_floats[1]))
				b.skill_floats[0] = el12
				var u12: float = clampf(el12 / dur12, 0.0, 1.0)
				var sp0_12: Vector3 = b.skill_pts[0]
				var sp1_12: Vector3 = b.skill_pts[1]
				var peak12: float = float(b.skill_floats[2])
				b.pos3.x = lerpf(sp0_12.x, sp1_12.x, u12)
				b.pos3.z = lerpf(sp0_12.z, sp1_12.z, u12)
				b.air_height = sin(u12 * PI) * peak12
				b.face_toward(_flat_dir(sp0_12, sp1_12, d_p))
				b.skill_col = 9 if u12 < 0.6 else 10
				_trail(b, vfx, col_p, 0.055, 0.28)
				if u12 >= 0.48 and float(b.skill_floats[3]) < 0.5:
					b.skill_floats[3] = 1.0
					var apex12: Vector3 = b.muzzle_3d(0.0)
					b.emit_slam_3d(actions, apex12, 3.6, b.dmg(0.92))
					b.spawn_beam(vfx, apex12, _aim_beam_end(b, world_map, apex12, focus_pos + Vector3(0.0, 0.85, 0.0), 16.5, 2.2), 1.05, 0.45 * pc, jade, b.dmg(0.84))
					b.fire_radial_3d(actions, apex12, focus_pos, 6, 12.2, b.dmg(0.78), pink, 1.14, {"mode": "straight"}, 2.2, false, atan2(d_p.z, d_p.x))
				if u12 >= 1.0:
					b.air_height = 0.0
					var gp12: Vector3 = _ground_pt(b, world_map, b.pos3, 2.5)
					b.emit_slam(actions, gp12, 3.6, b.dmg(1.12), 1.65)
					_ring(vfx, gp12, 13.0, pink, 13.0, false)
					b.fire_radial_3d(actions, b.muzzle_3d(0.15), focus_pos, 8, 12.5, b.dmg(0.80), jade if (b.sub_step % 2 == 0) else pink, 1.15, {"mode": "straight"}, 2.3, false, atan2(d_p.z, d_p.x))
					_sfx(audio, "mine_hit", 0.08, -2.5)
					b.sub_step -= 1
					if b.sub_step > 0:
						var next_t12: Vector3 = b.cycle_to_next_target(focus_pos)
						b.skill_pts[0] = b.pos3
						b.skill_pts[1] = _ground_pt(b, world_map, next_t12, 3.0)
						b.skill_floats[0] = 0.0
						b.skill_floats[1] = 0.52 * pc
						b.skill_floats[2] = clampf(maxf(5.5, b.target_alt(next_t12, world_map) + 1.4), 5.5, 14.0)
						b.skill_floats[3] = 0.0
						_sfx(audio, "jump", 0.08, -3.0)
					else:
						b.sub_stage = 2
						b.state_timer = 0.48 * pc
			else:
				b.state_timer -= delta
				b.custom_air_override = false
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()


# ==============================================================================
# E2: BLOODMOON JESTER — PIERROT (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _start_e2(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var crimson: Color = Color("#ff3b66")
	var gold: Color = Color("#ffd05c")
	var ivory: Color = Color("#ffe4ee")
	var p0: Vector3 = b.pos3
	var d0: Vector3 = _flat_dir(p0, focus_pos, b.aim_dir)
	b.aim_dir = d0
	b.face_toward(d0)

	match sk:
		1: # QUẠT BÀI TAROT TỬ THẦN — 7-card royal flush of boomerang razor Tarot cards
			b.state_timer = 0.40 * pc
			b.skill_floats = [0.0]
			_burst(vfx, p0 + Vector3(0.0, 1.5, 0.0), crimson, 12, 6.2)
			_sfx(audio, "magic", 0.06, -4.0)

		2: # DÂY RỐI GIẬT NGƯỢC — puppet cross yanks airborne & winged players + 3D crimson strings + sky drop
			b.state_timer = 0.34 * pc
			b.custom_air_override = true
			b.skill_pts = [p0, focus_pos]
			b.skill_floats = [0.0, 0.48 * pc, 6.5, 0.0]
			_burst(vfx, p0 + Vector3(0.0, 2.2, 0.0), crimson, 12, 6.5)
			_sfx(audio, "jump", 0.08, -3.5)

		3: # HỘP NHẠC BẤT NGỜ — tosses 3 split_cluster trick gift-boxes popping into 7 card-blades each
			b.sub_step = 3
			b.state_timer = 0.40 * pc
			_burst(vfx, p0 + Vector3(0.0, 1.4, 0.0), gold, 12, 6.0)
			_sfx(audio, "magic", 0.10, -4.0)

		4: # ĐIỆU NHÀO LỘN QUẢ TRÁM — Diamond track cartwheel dropping lingering_mine jingle-bell mines
			b.state_timer = 0.38 * pc
			b.sub_step = 0
			b.custom_air_override = true
			var ctr4: Vector3 = b.clamp_arena(focus_pos, 9.0)
			var a0_4: float = atan2(d0.z, d0.x)
			b.skill_pts = []
			for i4 in range(4):
				var va4: float = a0_4 + float(i4) * (PI * 0.5)
				b.skill_pts.append(b.clamp_arena(ctr4 + Vector3(cos(va4) * 6.8, 0.0, sin(va4) * 6.8), 2.5))
			b.skill_pts.append(p0)
			b.skill_floats = [0.0, 0.28 * pc, 0.55]
			_burst(vfx, p0 + Vector3(0.0, 1.3, 0.0), gold, 10, 5.5)
			_sfx(audio, "jump", 0.08, -4.0)

		5: # PHÂN THÂN SÂN KHẤU KỊCH — 3 spotlight afterimages; 2 pop confetti, real blinks behind
			b.state_timer = 0.58 * pc
			b.custom_air_override = true
			var spot_a5: Vector3 = b.clamp_arena(focus_pos + d0.rotated(Vector3.UP, 2.094) * 5.2, 2.6)
			var spot_b5: Vector3 = b.clamp_arena(focus_pos + d0.rotated(Vector3.UP, -2.094) * 5.2, 2.6)
			var spot_real5: Vector3 = b.clamp_arena(focus_pos + d0 * 4.8, 2.6)
			b.skill_pts = [spot_a5, spot_b5, spot_real5]
			b.skill_floats = [0.0]
			var old_p5: Vector3 = b.pos3
			b.pos3 = spot_a5
			b.spawn_afterimage(vfx, gold, 0.72)
			b.pos3 = spot_b5
			b.spawn_afterimage(vfx, ivory, 0.72)
			b.pos3 = old_p5
			b.spawn_afterimage(vfx, crimson, 0.40)
			b.pos3 = spot_real5
			b.face_toward(_flat_dir(spot_real5, focus_pos, -d0))
			_burst(vfx, spot_real5 + Vector3(0.0, 1.3, 0.0), crimson, 10, 5.8)
			_sfx(audio, "magic", 0.06, -3.5)

		6: # CHUÔNG VÀNG LENG KENG — shakes 3-tailed jester cap lobbing 8 erratic gravity_bounce bells
			b.sub_step = 8
			b.state_timer = 0.38 * pc
			_burst(vfx, p0 + Vector3(0.0, 2.0, 0.0), gold, 14, 6.2)
			_sfx(audio, "magic", 0.14, -3.5)

		7: # BỐN CHẤT BÀI ĐỊNH MỆNH — 4 corner suit-cards as halt_and_snipe turrets
			b.state_timer = 0.44 * pc
			b.custom_air_override = true
			var ctr7: Vector3 = b.clamp_arena(focus_pos, 8.5)
			b.skill_pts = [ctr7]
			_burst(vfx, p0 + Vector3(0.0, 1.8, 0.0), crimson, 14, 6.5)
			_sfx(audio, "magic", 0.04, -3.5)

		8: # DÂY TƠ RỐI CẮT CHÉO — pulls taut crimson puppeteer strings slicing diagonally in 2 nets
			b.state_timer = 0.50 * pc
			b.custom_air_override = true
			var ctr8: Vector3 = b.clamp_arena(focus_pos, 9.0)
			var a0_8: float = atan2(d0.z, d0.x) + 0.785
			b.skill_pts = [ctr8]
			b.skill_floats = [a0_8]
			_burst(vfx, p0 + Vector3(0.0, 1.8, 0.0), crimson, 12, 6.0)
			_sfx(audio, "swing", 0.08, -4.0)

		9: # NỤ CƯỜI MẶT NẠ SỨ — spins mask 180 firing chaotic zigzag_bolt crimson rays
			b.sub_step = 4
			b.state_timer = 0.42 * pc
			_burst(vfx, p0 + Vector3(0.0, 1.6, 0.0), ivory, 14, 6.4)
			_sfx(audio, "boss_roar", 0.12, -4.5)

		10: # ĐIỆU VAN XOÁY HUYẾT NGUYỆT — pirouettes across stage flinging continuous 360 spiral deck of 20 cards
			b.sub_step = 20
			b.state_timer = 0.36 * pc
			b.custom_air_override = true
			b.spiral_angle = atan2(d0.z, d0.x)
			var perp10: Vector3 = Vector3(-d0.z, 0.0, d0.x)
			b.skill_pts = [(d0 * 0.35 + perp10 * 0.94).normalized()]
			_burst(vfx, p0 + Vector3(0.0, 1.5, 0.0), crimson, 14, 6.8)
			_sfx(audio, "magic", 0.06, -3.5)

		11: # MÀN KỊCH ĐẢO NGƯỢC — fakes collapsed bow then springs behind player with point-blank burst
			b.state_timer = 0.62 * pc
			b.custom_air_override = true
			_burst(vfx, p0 + Vector3(0.0, 0.9, 0.0), gold, 8, 4.2)
			_sfx(audio, "hurt", 0.10, -5.0)

		_: # 12: ĐÊM DIỄN CUỐI CÙNG DƯỚI TRĂNG MÁU — Ultimate: diamond laser cage + 4 trick boxes + 10-card boomerang
			b.state_timer = 0.54 * pc
			b.custom_air_override = true
			var ctr12: Vector3 = b.clamp_arena(focus_pos, 9.5)
			var a0_12: float = atan2(d0.z, d0.x)
			b.skill_pts = [ctr12]
			for i12 in range(4):
				var va12: float = a0_12 + float(i12) * (PI * 0.5)
				b.skill_pts.append(b.clamp_arena(ctr12 + Vector3(cos(va12) * 7.6, 0.0, sin(va12) * 7.6), 2.5))
			if vfx != null:
				vfx.spawn_floating_text(p0 + Vector3(0.0, 3.2, 0.0), "ĐÊM DIỄN CUỐI CÙNG!", crimson, 1.26)
			_burst(vfx, p0 + Vector3(0.0, 2.0, 0.0), crimson, 22, 8.2)
			_sfx(audio, "boss_roar", 0.04, -2.5)


static func _step_e2(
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
	var crimson: Color = Color("#ff3b66")
	var gold: Color = Color("#ffd05c")
	var ivory: Color = Color("#ffe4ee")
	var d_p: Vector3 = _flat_dir(b.pos3, focus_pos, b.aim_dir)

	match sk:
		1: # QUẠT BÀI TAROT TỬ THẦN
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 0.90, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.72 * pc
					var orig1: Vector3 = b.muzzle_3d(0.15)
					for c1 in range(7):
						var off1: float = lerpf(-deg_to_rad(48.0), deg_to_rad(48.0), float(c1) / 6.0)
						var cv1: Vector3 = _aim_fan_vel(b, orig1, focus_pos, off1, 17.5, 0.85)
						var ccol1: Color = gold if (c1 == 3) else crimson
						b.fire_wave(actions, orig1 + cv1.normalized() * 0.9, cv1, b.dmg(0.84), ccol1, 1.24, {"mode": "boomerang", "out_time": 0.64, "hover_time": 0.24, "return_pos": orig1, "return_speed": 20.5}, 2.8)
					b.fire_radial_3d(actions, orig1, focus_pos, 6, 13.5, b.dmg(0.72), ivory, 1.06, {"mode": "straight"}, 2.1, false, atan2(d_p.z, d_p.x))
					var hop_dir1: Vector3 = Vector3(-d_p.z, 0.0, d_p.x)
					b.vel3 = hop_dir1 * 7.2
					_sfx(audio, "swing", 0.08, -3.0)
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.pos3 += b.vel3 * delta
				b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 3.8))
				b.skill_col = 9
				_trail(b, vfx, gold, 0.08, 0.22)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # DÂY RỐI GIẬT NGƯỢC
			if b.skill_pts.size() < 2 or b.skill_floats.size() < 4:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(0.80, 1.28, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.50 * pc
					b.skill_floats[2] = clampf(maxf(6.5, b.target_alt(focus_pos, world_map) + 2.2), 6.5, 13.0)
					b.skill_floats[3] = 0.0
					var drop_tgt2: Vector3 = _ground_pt(b, world_map, focus_pos, 2.8)
					b.skill_pts[1] = drop_tgt2
					b.spawn_sigil(vfx, world_map, drop_tgt2, 3.25, 0.72 * pc, crimson, 0, false)
			elif b.sub_stage == 1:
				b.custom_air_override = true
				var el2: float = float(b.skill_floats[0]) + delta
				var dur2: float = maxf(0.15, float(b.skill_floats[1]))
				b.skill_floats[0] = el2
				var u2: float = clampf(el2 / dur2, 0.0, 1.0)
				var peak_h2: float = float(b.skill_floats[2])
				b.air_height = lerpf(b.base_hover_height, peak_h2, sin(u2 * PI * 0.5))
				var tp2: Vector3 = b.skill_pts[1]
				b.pos3.x = lerpf(b.pos3.x, tp2.x, minf(1.0, delta * 5.8))
				b.pos3.z = lerpf(b.pos3.z, tp2.z, minf(1.0, delta * 5.8))
				b.skill_col = 9
				b.desired_scale = Vector3(0.82, 1.24, 1.0)
				b.emit_pull_push_3d(actions, b.muzzle_3d(0.45), 18.0, 9.5, 0.95)
				if u2 >= 0.45 and float(b.skill_floats[3]) < 0.5:
					b.skill_floats[3] = 1.0
					var side2: Vector3 = Vector3(-d_p.z, 0.0, d_p.x)
					var tgt2_3d: Vector3 = focus_pos + Vector3(0.0, 0.85, 0.0)
					var str_l2: Vector3 = b.muzzle_3d(0.55) - side2 * 1.35
					var str_r2: Vector3 = b.muzzle_3d(0.55) + side2 * 1.35
					b.spawn_beam(vfx, str_l2, _aim_beam_end(b, world_map, str_l2, tgt2_3d, 15.5, 2.0), 0.72, 0.52 * pc, crimson, b.dmg(0.76))
					b.spawn_beam(vfx, str_r2, _aim_beam_end(b, world_map, str_r2, tgt2_3d, 15.5, 2.0), 0.72, 0.52 * pc, gold, b.dmg(0.76))
				_trail(b, vfx, crimson, 0.075, 0.25)
				if u2 >= 1.0:
					b.sub_stage = 2
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.22
					_sfx(audio, "swing", 0.06, -3.0)
			elif b.sub_stage == 2:
				b.custom_air_override = true
				var el2b: float = float(b.skill_floats[0]) + delta
				var dur2b: float = maxf(0.10, float(b.skill_floats[1]))
				b.skill_floats[0] = el2b
				var u2b: float = clampf(el2b / dur2b, 0.0, 1.0)
				var peak_h2b: float = float(b.skill_floats[2])
				b.air_height = lerpf(peak_h2b, b.base_hover_height, u2b * u2b)
				b.skill_col = 10
				b.desired_scale = Vector3(0.84, 1.28, 1.0)
				_trail(b, vfx, gold, 0.045, 0.24)
				if u2b >= 1.0:
					b.air_height = b.base_hover_height
					var gp2: Vector3 = _ground_pt(b, world_map, b.pos3, 2.5)
					var slam_p2: Vector3 = b.muzzle_3d(0.15)
					b.emit_slam(actions, gp2, 3.6, b.dmg(1.10), 1.55)
					b.emit_slam_3d(actions, slam_p2, 3.6, b.dmg(0.95))
					_ring(vfx, gp2, 13.0, crimson, 12.5, false)
					b.fire_radial_3d(actions, slam_p2, focus_pos, 10, 12.6, b.dmg(0.78), crimson, 1.15, {"mode": "straight"}, 2.2, false, atan2(d_p.z, d_p.x))
					_burst(vfx, gp2 + Vector3(0.0, 0.9, 0.0), gold, 18, 8.0)
					_sfx(audio, "boss_explode", 0.06, -3.0)
					b.sub_stage = 3
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.custom_air_override = false
				b.skill_col = 11
				b.desired_scale = Vector3(1.24, 0.78, 1.0) if b.state_timer > 0.20 * pc else Vector3.ONE
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # HỘP NHẠC BẤT NGỜ
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.12, 0.92, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 9
				b.face_toward(d_p)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.22 * pc
					var idx3: int = 3 - b.sub_step
					var spread3: float = (float(idx3) - 1.0) * 0.42
					var tdir3: Vector3 = d_p.rotated(Vector3.UP, spread3)
					var orig3: Vector3 = b.muzzle_3d(0.35)
					var spd3: float = clampf(Vector2(focus_pos.x - b.pos3.x, focus_pos.z - b.pos3.z).length() * 1.05, 7.5, 13.5)
					var vy3: float = clampf(9.6 + (focus_pos.y - orig3.y) * 1.15, 7.5, 16.5)
					var vel3: Vector3 = Vector3(tdir3.x * spd3, vy3, tdir3.z * spd3)
					var child_kin3: Dictionary = {"piercing": true, "lifetime": 1.65, "spherical_3d": true}
					b.fire_orb(actions, orig3, vel3, b.dmg(0.88), gold if (idx3 == 1) else crimson, 1.45, {"mode": "split_cluster", "split_at": 0.94, "grav": 20.0, "count": 7, "child_speed": 13.0, "child_kin": child_kin3, "spherical_3d": true}, 1.5)
					_burst(vfx, orig3, gold, 8, 5.2)
					_sfx(audio, "jump", 0.14, -4.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # ĐIỆU NHÀO LỘN QUẢ TRÁM
			if b.skill_pts.size() < 5 or b.skill_floats.size() < 3:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 0.86, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.skill_pts[4] = b.pos3
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.28 * pc
					b.skill_floats[2] = clampf(maxf(b.base_hover_height, b.target_alt(focus_pos, world_map)), b.base_hover_height, 8.5)
					_sfx(audio, "jump", 0.08, -3.5)
			elif b.sub_stage == 1:
				b.custom_air_override = true
				var el4: float = float(b.skill_floats[0]) + delta
				var dur4: float = maxf(0.12, float(b.skill_floats[1]))
				b.skill_floats[0] = el4
				var u4: float = clampf(el4 / dur4, 0.0, 1.0)
				var sp4: Vector3 = b.skill_pts[4]
				var tp4: Vector3 = b.skill_pts[b.sub_step]
				var want_base4: float = clampf(maxf(b.base_hover_height, b.target_alt(focus_pos, world_map)), b.base_hover_height, 8.5)
				var cur_base4: float = lerpf(float(b.skill_floats[2]), want_base4, minf(1.0, delta * 7.5))
				b.skill_floats[2] = cur_base4
				b.pos3.x = lerpf(sp4.x, tp4.x, u4)
				b.pos3.z = lerpf(sp4.z, tp4.z, u4)
				b.air_height = cur_base4 + sin(u4 * PI) * 1.85
				b.face_toward(_flat_dir(sp4, tp4, d_p))
				b.skill_col = 4 + (int(floor(b.anim_time * 16.0)) % 4)
				b.desired_scale = Vector3(0.90, 1.14, 1.0)
				_trail(b, vfx, crimson, 0.055, 0.24)
				if u4 >= 1.0:
					var mine_p4: Vector3 = b.muzzle_3d(0.1)
					b.fire_orb(actions, mine_p4, Vector3.ZERO, b.dmg(0.86), gold, 1.30, {"mode": "lingering_mine", "rise_speed": 0.0, "burst_count": 6, "burst_speed": 11.5, "spherical_3d": true}, 1.85)
					b.fire_orb(actions, mine_p4, b.aim_vel(mine_p4, focus_pos, 14.5, 0.85), b.dmg(0.75), crimson, 1.08, {"mode": "straight"}, 2.1)
					_burst(vfx, mine_p4, gold, 10, 5.5)
					_sfx(audio, "mine_hit", 0.12, -4.5)
					b.sub_step += 1
					if b.sub_step < 4:
						b.skill_pts[4] = b.pos3
						b.skill_floats[0] = 0.0
					else:
						b.sub_stage = 2
						b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.custom_air_override = false
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # PHÂN THÂN SÂN KHẤU KỊCH
			if b.skill_pts.size() < 3:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 0
				b.air_height = lerpf(b.air_height, clampf(maxf(b.base_hover_height + 0.35, b.target_alt(focus_pos, world_map) + 0.35), 0.9, 7.2), minf(1.0, delta * 8.0))
				b.face_toward(_flat_dir(b.pos3, focus_pos, d_p))
				if b.skill_floats.size() >= 1 and float(b.skill_floats[0]) < 0.5:
					b.skill_floats[0] = 1.0
					b.spawn_sigil(vfx, world_map, b.skill_pts[0], 1.55, b.state_timer, gold, 0, false)
					b.spawn_sigil(vfx, world_map, b.skill_pts[1], 1.55, b.state_timer, ivory, 0, false)
					b.spawn_sigil(vfx, world_map, b.skill_pts[2], 1.55, b.state_timer, crimson, 0, false)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.36 * pc
					var d_a5: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 2.5)
					var d_b5: Vector3 = _ground_pt(b, world_map, b.skill_pts[1], 2.5)
					_ring(vfx, d_a5, 6.5, gold, 10.5, true)
					_ring(vfx, d_b5, 6.5, ivory, 10.5, true)
					_burst(vfx, d_a5 + Vector3(0.0, 1.2, 0.0), gold, 12, 6.5)
					_burst(vfx, d_b5 + Vector3(0.0, 1.2, 0.0), ivory, 12, 6.5)
					var orig5: Vector3 = b.muzzle_3d(0.15)
					for f5 in range(5):
						b.fire_wave(actions, orig5, _aim_fan_vel(b, orig5, focus_pos, lerpf(-0.52, 0.52, float(f5) / 4.0), 18.2, 0.85), b.dmg(0.88), crimson, 1.22, {"mode": "straight"}, 2.3)
					_burst(vfx, orig5, crimson, 14, 7.2)
					_sfx(audio, "swing", 0.06, -3.0)
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.skill_col = 10
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.24 * pc
			else:
				b.state_timer -= delta
				b.custom_air_override = false
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # CHUÔNG VÀNG LENG KENG
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.18, 0.90, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 9 + (int(floor(b.anim_time * 12.0)) % 2)
				b.face_toward(d_p)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.11 * pc
					var idx6: int = 8 - b.sub_step
					var spread6: float = sin(float(idx6) * 1.45) * 0.72
					var orig6: Vector3 = b.muzzle_3d(0.40)
					var vel6: Vector3 = _aim_fan_vel(b, orig6, focus_pos, spread6, randf_range(12.2, 16.0), 0.85, 0.22)
					b.fire_orb(actions, orig6, vel6, b.dmg(0.80), gold if (idx6 % 2 == 0) else crimson, 1.24, {"mode": "gravity_bounce", "grav": 22.0, "bounces": 3, "restitution": 0.80, "splash_count": 2, "splash_speed": 9.5, "spherical_3d": true}, 3.2)
					if b.sub_step == 1:
						b.fire_radial_3d(actions, orig6, focus_pos, 6, 12.2, b.dmg(0.76), gold, 1.12, {"mode": "straight"}, 2.1, false, atan2(d_p.z, d_p.x))
					_burst(vfx, orig6, gold, 5, 4.2)
					_sfx(audio, "magic", 0.16, -5.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # BỐN CHẤT BÀI ĐỊNH MỆNH
			if b.skill_pts.is_empty():
				b.finish_skill()
				return
			var hov7: float = clampf(maxf(1.8, b.target_alt(focus_pos, world_map) + 0.8), 1.8, 7.2)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov7, minf(1.0, delta * 6.5))
				b.skill_col = 8
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var ctr7: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 8.5)
					var suit_cols: Array[Color] = [Color("#9c58ff"), crimson, gold, Color("#52f0b0")]
					var orig7: Vector3 = b.muzzle_3d(0.25)
					for s7 in range(4):
						var ang7: float = float(s7) * (PI * 0.5) + 0.785
						var corner7: Vector3 = _ground_pt(b, world_map, ctr7 + Vector3(cos(ang7) * 6.4, 0.0, sin(ang7) * 6.4), 2.5)
						corner7.y = maxf(corner7.y + 1.2, focus_pos.y + 0.85)
						var spd7: float = clampf(orig7.distance_to(corner7) * 2.1, 10.0, 20.0)
						var fire_t7: float = 0.92 + float(s7) * 0.16
						b.fire_wave(actions, orig7, b.aim_vel(orig7, corner7, spd7, 0.0, 0.0), b.dmg(0.90), suit_cols[s7], 1.32, {"mode": "halt_and_snipe", "halt_at": 0.40, "fire_at": fire_t7, "snipe_speed": 24.0}, 2.8)
					b.fire_radial_3d(actions, orig7, focus_pos, 4, 13.0, b.dmg(0.74), ivory, 1.08, {"mode": "straight"}, 2.1, false, atan2(d_p.z, d_p.x))
					_burst(vfx, orig7, gold, 14, 6.8)
					_sfx(audio, "magic", 0.06, -3.5)
					b.state_timer = 0.58 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 8.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # DÂY TƠ RỐI CẮT CHÉO
			if b.skill_pts.is_empty() or b.skill_floats.is_empty():
				b.finish_skill()
				return
			var cut8: Vector3 = b.clamp_arena(b.skill_pts[0], 2.5)
			var a8: float = float(b.skill_floats[0])
			var hov8: float = clampf(maxf(1.65, b.target_alt(focus_pos, world_map) + 0.8), 1.65, 7.2)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov8, minf(1.0, delta * 7.0))
				b.skill_col = 8
				if b.sub_step == 0:
					b.sub_step = 1
					cut8 = b.clamp_arena(focus_pos, 2.5)
					cut8.y = maxf(_gy(world_map, cut8) + 0.85, focus_pos.y + 0.85)
					b.skill_pts[0] = cut8
					for k8 in range(2):
						var ang8: float = a8 + float(k8) * (PI * 0.5)
						var dv8: Vector3 = Vector3(cos(ang8), 0.0, sin(ang8))
						var pa8: Vector3 = _ground_pt(b, world_map, cut8 - dv8 * 9.5, 2.0)
						var pb8: Vector3 = _ground_pt(b, world_map, cut8 + dv8 * 9.5, 2.0)
						var y_lo8: float = maxf(maxf(pa8.y, pb8.y) + 0.25, cut8.y - 3.6)
						var y_hi8: float = cut8.y + (cut8.y - y_lo8)
						b.spawn_beam(vfx, Vector3(pa8.x, y_lo8 if k8 == 0 else y_hi8, pa8.z), Vector3(pb8.x, y_hi8 if k8 == 0 else y_lo8, pb8.z), 0.95, 0.48 * pc, crimson, 0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					for k8b in range(2):
						var ang8b: float = a8 + float(k8b) * (PI * 0.5)
						var dv8b: Vector3 = Vector3(cos(ang8b), 0.0, sin(ang8b))
						var pa8b: Vector3 = _ground_pt(b, world_map, cut8 - dv8b * 9.8, 2.0)
						var pb8b: Vector3 = _ground_pt(b, world_map, cut8 + dv8b * 9.8, 2.0)
						var y_lob: float = maxf(maxf(pa8b.y, pb8b.y) + 0.25, cut8.y - 3.6)
						var y_hib: float = cut8.y + (cut8.y - y_lob)
						b.spawn_beam(vfx, Vector3(pa8b.x, y_lob if k8b == 0 else y_hib, pa8b.z), Vector3(pb8b.x, y_hib if k8b == 0 else y_lob, pb8b.z), 1.15, 0.54 * pc, crimson, b.dmg(0.95))
					var cut8_next: Vector3 = b.clamp_arena(focus_pos, 2.5)
					cut8_next.y = maxf(_gy(world_map, cut8_next) + 0.85, focus_pos.y + 0.85)
					b.skill_pts[0] = cut8_next
					for k8c in range(2):
						var ang8c: float = a8 + 0.785 + float(k8c) * (PI * 0.5)
						var dv8c: Vector3 = Vector3(cos(ang8c), 0.0, sin(ang8c))
						var pa8c: Vector3 = _ground_pt(b, world_map, cut8_next - dv8c * 9.5, 2.0)
						var pb8c: Vector3 = _ground_pt(b, world_map, cut8_next + dv8c * 9.5, 2.0)
						var y_loc: float = maxf(maxf(pa8c.y, pb8c.y) + 0.25, cut8_next.y - 3.6)
						var y_hic: float = cut8_next.y + (cut8_next.y - y_loc)
						b.spawn_beam(vfx, Vector3(pa8c.x, y_loc if k8c == 0 else y_hic, pa8c.z), Vector3(pb8c.x, y_hic if k8c == 0 else y_loc, pb8c.z), 0.95, 0.48 * pc, gold, 0)
					_sfx(audio, "swing", 0.06, -3.0)
					b.state_timer = 0.48 * pc
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov8, minf(1.0, delta * 7.0))
				b.skill_col = 9
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					for k8d in range(2):
						var ang8d: float = a8 + 0.785 + float(k8d) * (PI * 0.5)
						var dv8d: Vector3 = Vector3(cos(ang8d), 0.0, sin(ang8d))
						var pa8d: Vector3 = _ground_pt(b, world_map, cut8 - dv8d * 9.8, 2.0)
						var pb8d: Vector3 = _ground_pt(b, world_map, cut8 + dv8d * 9.8, 2.0)
						var y_lod: float = maxf(maxf(pa8d.y, pb8d.y) + 0.25, cut8.y - 3.6)
						var y_hid: float = cut8.y + (cut8.y - y_lod)
						b.spawn_beam(vfx, Vector3(pa8d.x, y_lod if k8d == 0 else y_hid, pa8d.z), Vector3(pb8d.x, y_hid if k8d == 0 else y_lod, pb8d.z), 1.15, 0.56 * pc, gold, b.dmg(0.98))
					b.fire_radial_3d(actions, b.muzzle_3d(0.15), focus_pos, 4, 15.0, b.dmg(0.80), crimson, 1.15, {"mode": "straight"}, 2.1, true, a8 + 0.785)
					_sfx(audio, "swing", 0.12, -3.0)
					b.state_timer = 0.40 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # NỤ CƯỜI MẶT NẠ SỨ
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(0.84, 1.12, 1.0)
				b.face_toward(-d_p if int(floor(b.state_timer * 14.0)) % 2 == 0 else d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 10
				b.face_toward(d_p)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.24 * pc
					var orig9: Vector3 = b.muzzle_3d(0.20)
					var zig_a9: float = 0.84
					for j9 in range(-1, 2):
						var zs9: float = 1.0 if ((j9 + b.sub_step) % 2 == 0) else -1.0
						var pvel9: Vector3 = _aim_fan_vel(b, orig9, focus_pos, float(j9) * 0.28 - zig_a9 * 0.5 * zs9, 15.8, 0.85)
						b.fire_orb(actions, orig9, pvel9, b.dmg(0.82), crimson if (j9 != 0) else ivory, 1.16, {"mode": "zigzag_bolt", "interval": 0.19, "angle": zig_a9, "zig_sign": zs9}, 2.4)
					if b.sub_step == 1:
						b.fire_radial_3d(actions, orig9, focus_pos, 6, 13.5, b.dmg(0.74), ivory, 1.08, {"mode": "straight"}, 2.1, false, atan2(d_p.z, d_p.x))
					_burst(vfx, orig9, crimson, 8, 5.8)
					_sfx(audio, "magic", 0.12, -4.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # ĐIỆU VAN XOÁY HUYẾT NGUYỆT
			if b.skill_pts.is_empty():
				b.finish_skill()
				return
			var hov10: float = clampf(maxf(1.05, b.target_alt(focus_pos, world_map) * 0.8 + 0.55), 1.05, 6.2)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov10, minf(1.0, delta * 7.0))
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = hov10 + sin(b.anim_time * 12.0) * 0.18
				b.skill_col = 4 + (int(floor(b.anim_time * 16.0)) % 4)
				var gdir10: Vector3 = b.skill_pts[0]
				b.pos3 += gdir10 * 5.8 * delta
				if absf(b.pos3.x) > World3DMap.WORLD_BOUND - 6.0:
					gdir10.x = -gdir10.x
					b.skill_pts[0] = gdir10
				if absf(b.pos3.z) > World3DMap.WORLD_BOUND - 6.0:
					gdir10.z = -gdir10.z
					b.skill_pts[0] = gdir10
				b.face_toward(Vector3(cos(b.spiral_angle), 0.0, sin(b.spiral_angle)))
				_trail(b, vfx, crimson, 0.065, 0.24)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.075 * pc
					b.spiral_angle += 0.56
					var cdir10: Vector3 = Vector3(cos(b.spiral_angle), 0.0, sin(b.spiral_angle))
					var orig10: Vector3 = b.muzzle_3d(0.15)
					var use_lance: bool = (b.sub_step % 2 == 0)
					var spd10: float = 11.2 if use_lance else 13.8
					var h_d10: float = maxf(2.0, Vector2(focus_pos.x - orig10.x, focus_pos.z - orig10.z).length())
					var dy10: float = clampf(((focus_pos.y + 0.85) - orig10.y) / h_d10, -0.65, 0.65)
					var vel10: Vector3 = Vector3(cdir10.x, dy10, cdir10.z).normalized() * spd10
					var kin10: Dictionary = {"mode": "accel_lance", "accel": 20.0, "max_speed": 24.0} if use_lance else {"mode": "straight"}
					b.fire_orb(actions, orig10 + cdir10 * 0.7, vel10, b.dmg(0.76), gold if use_lance else crimson, 1.14, kin10, 2.4)
					if b.sub_step % 4 == 0:
						_sfx(audio, "swing", 0.15, -5.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 9.0))
				b.skill_col = 0
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # MÀN KỊCH ĐẢO NGƯỢC
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 12.0))
				b.skill_col = 0
				b.desired_scale = Vector3(1.25, 0.65, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.spawn_afterimage(vfx, ivory, 0.55)
					var behind11: Vector3 = _ground_pt(b, world_map, focus_pos - d_p * 3.1, 2.5)
					b.pos3 = behind11
					b.air_height = clampf(b.target_alt(focus_pos, world_map) + 0.85, 1.4, 7.2)
					b.face_toward(_flat_dir(b.pos3, focus_pos, d_p))
					_burst(vfx, b.muzzle_3d(0.1), crimson, 14, 7.0)
					_sfx(audio, "jump", 0.06, -3.0)
					b.state_timer = 0.15 * pc
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.skill_col = 9
				b.desired_scale = Vector3(0.84, 1.26, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					var slam_p11: Vector3 = b.muzzle_3d(0.1)
					var gp11: Vector3 = _ground_pt(b, world_map, b.pos3, 2.5)
					b.emit_slam(actions, gp11, 3.2, b.dmg(1.02), 1.45)
					b.emit_slam_3d(actions, slam_p11, 3.4, b.dmg(1.02))
					_ring(vfx, slam_p11, 10.5, crimson, 12.5, false)
					b.fire_radial_3d(actions, slam_p11, focus_pos, 8, 14.5, b.dmg(0.82), gold, 1.15, {"mode": "straight"}, 2.1, false, atan2(d_p.z, d_p.x))
					b.air_height = b.base_hover_height
					_sfx(audio, "boss_explode", 0.08, -3.5)
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.custom_air_override = false
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		_: # 12: ĐÊM DIỄN CUỐI CÙNG DƯỚI TRĂNG MÁU (Ultimate)
			if b.skill_pts.size() < 5:
				b.finish_skill()
				return
			var hov12: float = clampf(maxf(2.5, b.target_alt(focus_pos, world_map) + 1.1), 2.5, 7.6)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov12, minf(1.0, delta * 6.5))
				b.skill_col = 8
				b.desired_scale = Vector3(0.92, 1.14, 1.0)
				b.face_toward(d_p)
				if b.sub_step == 0:
					b.sub_step = 1
					var cage_y0: float = maxf(0.85, focus_pos.y + 0.85)
					for k12 in range(4):
						var pa12: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + k12], 2.5)
						var pb12: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((k12 + 1) % 4)], 2.5)
						pa12.y = maxf(pa12.y + 0.45, cage_y0)
						pb12.y = maxf(pb12.y + 0.45, cage_y0)
						b.spawn_beam(vfx, pa12, pb12, 0.95, 0.54 * pc, crimson, 0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var ctr12: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 9.0)
					var cage_y1: float = maxf(ctr12.y + 0.85, focus_pos.y + 0.85)
					var box_orig12: Vector3 = b.muzzle_3d(0.35)
					for k12b in range(4):
						var p_a: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + k12b], 2.5)
						var p_b: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((k12b + 1) % 4)], 2.5)
						p_a.y = maxf(p_a.y + 0.45, cage_y1 + (0.65 if k12b % 2 == 0 else -0.35))
						p_b.y = maxf(p_b.y + 0.45, cage_y1 + (-0.35 if k12b % 2 == 0 else 0.65))
						b.spawn_beam(vfx, p_a, p_b, 1.15, 1.25 * pc, crimson, b.dmg(0.85))
						var box_vel: Vector3 = ((p_a - box_orig12) * 0.9 + Vector3(0.0, 8.8, 0.0))
						box_vel.x = clampf(box_vel.x, -12.0, 12.0)
						box_vel.z = clampf(box_vel.z, -12.0, 12.0)
						b.fire_orb(actions, box_orig12, box_vel, b.dmg(0.88), gold, 1.40, {"mode": "split_cluster", "split_at": 0.90, "grav": 20.0, "count": 6, "child_speed": 12.5, "child_kin": {"piercing": true, "lifetime": 1.6, "spherical_3d": true}, "spherical_3d": true}, 1.45)
					var x_a12: Vector3 = _ground_pt(b, world_map, b.skill_pts[1], 2.5)
					var x_b12: Vector3 = _ground_pt(b, world_map, b.skill_pts[3], 2.5)
					x_a12.y = maxf(x_a12.y + 0.35, cage_y1 - 1.2)
					x_b12.y = maxf(x_b12.y + 0.35, cage_y1 + 1.2)
					b.spawn_beam(vfx, x_a12, x_b12, 1.05, 1.15 * pc, gold, b.dmg(0.82))
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.1, 0.78 * pc, gold, b.dmg(0.95))
					_ring(vfx, ctr12, 11.5, crimson, 12.0, true)
					_sfx(audio, "boss_explode", 0.04, -2.5)
					b.state_timer = 0.68 * pc
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov12, minf(1.0, delta * 6.5))
				b.skill_col = 9
				b.face_toward(Vector3(cos(b.anim_time * 12.0), 0.0, sin(b.anim_time * 12.0)))
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					var orig12: Vector3 = b.muzzle_3d(0.20)
					for m12 in range(10):
						var mv12: Vector3 = _aim_fan_vel(b, orig12, focus_pos, float(m12) * TAU / 10.0, 18.0, 0.85)
						b.fire_wave(actions, orig12 + mv12.normalized() * 0.9, mv12, b.dmg(0.86), crimson if (m12 % 2 == 0) else gold, 1.26, {"mode": "boomerang", "out_time": 0.72, "hover_time": 0.22, "return_pos": orig12, "return_speed": 21.5}, 2.95)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 2.8, 0.65 * pc, crimson, b.dmg(0.90))
					b.fire_radial_3d(actions, orig12, focus_pos, 10, 14.2, b.dmg(0.80), ivory, 1.16, {"mode": "straight"}, 2.4, false, atan2(d_p.z, d_p.x))
					_burst(vfx, orig12, gold, 18, 8.0)
					_sfx(audio, "swing", 0.06, -2.5)
					b.state_timer = 0.52 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 8.0))
				b.skill_col = 0
				if b.state_timer <= 0.0:
					b.finish_skill()


# ==============================================================================
# E3: SKY GALLEON TEMPEST — SKYDRAKE (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _start_e3(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var cyan: Color = Color("#54dbff")
	var amber: Color = Color("#ff9436")
	var gold: Color = Color("#ffd878")
	var p0: Vector3 = b.pos3
	var d0: Vector3 = _flat_dir(p0, focus_pos, b.aim_dir)
	b.aim_dir = d0
	b.face_toward(d0)

	match sk:
		1: # PHÁO HÔNG TỀ XẠ — rotates hull 90 broadside & fires 6 accel_lance cannonballs
			b.state_timer = 0.46 * pc
			var hull1: Vector3 = Vector3(-d0.z, 0.0, d0.x)
			b.skill_pts = [d0, hull1]
			b.face_toward(hull1)
			_burst(vfx, p0 + Vector3(0.0, 1.8, 0.0), amber, 12, 6.0)
			_sfx(audio, "block_break", 0.06, -4.0)

		2: # THẢ MỎ NEO NGHÌN CÂN — hoists & drops colossal anchor onto 3.5m target sigil + 3D slam
			b.state_timer = 0.46 * pc
			b.custom_air_override = true
			var tgt2: Vector3 = b.clamp_arena(focus_pos, 3.2)
			b.skill_pts = [tgt2]
			b.skill_floats = [0.0, 0.46 * pc, 0.0, 3.85]
			_burst(vfx, p0 + Vector3(0.0, 2.2, 0.0), cyan, 12, 6.2)
			_sfx(audio, "boss_roar", 0.06, -4.0)

		3: # HƠI THỞ ĐẦU RỒNG VÀNG — golden figurehead roars sweeping spawn_beam breath cone while sailing
			b.sub_step = 4
			b.state_timer = 0.44 * pc
			b.skill_floats = [0.0]
			_burst(vfx, p0 + d0 * 1.6 + Vector3(0.0, 1.8, 0.0), gold, 14, 6.6)
			_sfx(audio, "boss_roar", 0.04, -3.0)

		4: # ĐẠN PHÁO NẢY SÀN TÀU — lobs 7 heavy gravity_bounce cast-iron roundshot from upper deck
			b.sub_step = 7
			b.state_timer = 0.40 * pc
			_burst(vfx, p0 + Vector3(0.0, 2.6, 0.0), amber, 12, 5.8)
			_sfx(audio, "block_break", 0.08, -4.0)

		5: # CÁNH BUỒM BÃO TÁP — storm sails pull_push (-9.5 gale push) + sine_slither wind-blades
			b.sub_step = 2
			b.state_timer = 0.44 * pc
			_burst(vfx, p0 + Vector3(0.0, 2.2, 0.0), cyan, 16, 7.0)
			_sfx(audio, "swing", 0.06, -3.5)

		6: # MƯA PHÁO CỐI HẢI TẶC — 9 high-arc rain_plunge naval mortar shells onto staggered sigils
			b.sub_step = 9
			b.state_timer = 0.40 * pc
			b.custom_air_override = true
			_burst(vfx, p0 + Vector3(0.0, 2.8, 0.0), amber, 16, 7.2)
			_sfx(audio, "boss_explode", 0.10, -4.0)

		7: # TUA-BIN KHÍ ĐỘNG QUÁ TẢI — twin sky-turbines discharge counter-rotating spiral_expand rings
			b.sub_step = 5
			b.state_timer = 0.44 * pc
			b.custom_air_override = true
			var right7: Vector3 = Vector3(-d0.z, 0.0, d0.x)
			b.skill_pts = [right7]
			_burst(vfx, p0 - right7 * 2.4 + Vector3(0.0, 1.8, 0.0), cyan, 10, 6.0)
			_burst(vfx, p0 + right7 * 2.4 + Vector3(0.0, 1.8, 0.0), amber, 10, 6.0)
			_sfx(audio, "magic", 0.06, -3.5)

		8: # MŨI TÀU HÚC PHÁ BĂNG — wide ocean-blue dash lane & full-steam ram trailing wake waves
			b.state_timer = 0.50 * pc
			b.custom_air_override = true
			var lane8: Vector3 = b.clamp_arena(p0 + d0 * 20.0, 2.6)
			if vfx != null:
				vfx.show_floor_dash_lane(p0, lane8, 3.2, b.state_timer)
			_burst(vfx, p0 + d0 * 1.5 + Vector3(0.0, 1.5, 0.0), cyan, 14, 6.5)
			_sfx(audio, "boss_roar", 0.04, -3.5)

		9: # THÙNG THUỐC SÚNG TRÔI DẠT — rolls 7 lingering_mine powder-kegs overboard + summons raider
			b.sub_step = 7
			b.state_timer = 0.38 * pc
			b.skill_pts = [Vector3(-d0.z, 0.0, d0.x)]
			_burst(vfx, p0 + Vector3(0.0, 1.6, 0.0), amber, 12, 6.0)
			_sfx(audio, "boss_roar", 0.10, -4.0)

		10: # ĐẠN XÍCH CẮT CỘT BUỒM — paired whirling pendulum_arc chain-shot arcs sweeping deck altitude
			b.sub_step = 3
			b.state_timer = 0.42 * pc
			var piv10: Vector3 = b.clamp_arena((p0 + focus_pos) * 0.5, 4.0)
			b.skill_pts = [piv10]
			_burst(vfx, p0 + d0 * 1.4 + Vector3(0.0, 1.8, 0.0), cyan, 12, 6.2)
			_sfx(audio, "swing", 0.08, -4.0)

		11: # ĐÈN LỒNG ĐÀI LÁI DẪN BẮN — stern lanterns paint 3 flare locks -> halt_and_snipe swivel volleys
			b.state_timer = 0.46 * pc
			b.custom_air_override = true
			var right11: Vector3 = Vector3(-d0.z, 0.0, d0.x)
			b.skill_pts = [
				b.clamp_arena(focus_pos - right11 * 4.5, 2.6),
				b.clamp_arena(focus_pos, 2.6),
				b.clamp_arena(focus_pos + right11 * 4.5, 2.6),
			]
			b.skill_floats = [0.0]
			_burst(vfx, p0 + Vector3(0.0, 2.6, 0.0), gold, 12, 6.2)
			_sfx(audio, "magic", 0.06, -4.0)

		_: # 12: HẢI CHIẾN BÃO TỪ TINH GIỚI — Ultimate: 3D wind + flak blanket + lightning columns + broadsides + anchor
			b.state_timer = 0.52 * pc
			b.custom_air_override = true
			b.skill_pts = [d0, Vector3(-d0.z, 0.0, d0.x), b.clamp_arena(focus_pos, 3.2)]
			b.skill_floats = [0.0, 0.55 * pc, 3.6]
			if vfx != null:
				vfx.spawn_floating_text(p0 + Vector3(0.0, 3.6, 0.0), "HẢI CHIẾN BÃO TỪ!", cyan, 1.28)
			_burst(vfx, p0 + Vector3(0.0, 2.5, 0.0), cyan, 22, 8.4)
			_sfx(audio, "boss_roar", 0.04, -2.5)


static func _step_e3(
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
	var cyan: Color = Color("#54dbff")
	var amber: Color = Color("#ff9436")
	var gold: Color = Color("#ffd878")
	var d_p: Vector3 = _flat_dir(b.pos3, focus_pos, b.aim_dir)

	match sk:
		1: # PHÁO HÔNG TỀ XẠ
			if b.skill_pts.size() < 2:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 0.90, 1.0)
				b.face_toward(b.skill_pts[1])
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var aim1: Vector3 = b.skill_pts[0]
					var hull1: Vector3 = b.skill_pts[1]
					var orig_base1: Vector3 = b.muzzle_3d(0.1)
					for c1 in range(6):
						var off1: float = lerpf(-3.4, 3.4, float(c1) / 5.0)
						var gun_p1: Vector3 = orig_base1 + hull1 * off1 + aim1 * 0.9
						var vel1: Vector3 = _aim_fan_vel(b, gun_p1, focus_pos, lerpf(-0.18, 0.18, float(c1) / 5.0), 11.2, 0.85)
						b.fire_orb(actions, gun_p1, vel1, b.dmg(0.88), amber if (c1 % 2 == 0) else cyan, 1.26, {"mode": "accel_lance", "accel": 25.0, "max_speed": 28.0}, 2.4)
						_burst(vfx, gun_p1, amber, 4, 4.5)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 2.65, 0.68 * pc, amber, b.dmg(0.88))
					if b.phase >= 2:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + aim1 * 2.5 + Vector3(0.0, 1.15, 0.0), 2.35, 0.84 * pc, cyan, b.dmg(0.82))
					_sfx(audio, "boss_explode", 0.06, -3.0)
					b.state_timer = 0.42 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # THẢ MỎ NEO NGHÌN CÂN
			if b.skill_pts.is_empty() or b.skill_floats.size() < 4:
				b.finish_skill()
				return
			var tgt2: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 3.0)
			var want_h2: float = clampf(maxf(3.85, b.target_alt(focus_pos, world_map) + 1.0), 1.55, 6.8)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, want_h2, minf(1.0, delta * 6.0))
				b.pos3.x = lerpf(b.pos3.x, tgt2.x, minf(1.0, delta * 5.2))
				b.pos3.z = lerpf(b.pos3.z, tgt2.z, minf(1.0, delta * 5.2))
				b.skill_col = 8
				b.desired_scale = Vector3(0.92, 1.12, 1.0)
				if float(b.skill_floats[2]) < 0.5:
					b.skill_floats[2] = 1.0
					b.spawn_sigil(vfx, world_map, tgt2, 3.5, 0.72 * pc, amber, 0, false)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.26
					b.skill_floats[3] = maxf(want_h2, float(b.air_height))
					b.pos3.x = tgt2.x
					b.pos3.z = tgt2.z
					_sfx(audio, "swing", 0.04, -3.0)
			elif b.sub_stage == 1:
				var el2: float = float(b.skill_floats[0]) + delta
				var dur2: float = maxf(0.10, float(b.skill_floats[1]))
				b.skill_floats[0] = el2
				var u2: float = clampf(el2 / dur2, 0.0, 1.0)
				b.air_height = lerpf(float(b.skill_floats[3]), 0.35, u2 * u2)
				b.skill_col = 10
				_trail(b, vfx, amber, 0.05, 0.24)
				if u2 >= 1.0:
					b.sub_stage = 2
					var slam_p2: Vector3 = b.muzzle_3d(0.0)
					b.emit_slam(actions, tgt2, 3.8, b.dmg(1.18), 1.65)
					b.emit_slam_3d(actions, slam_p2, 3.8, b.dmg(1.05))
					_ring(vfx, tgt2, 14.5, amber, 12.2, false)
					b.fire_radial_3d(actions, b.muzzle_3d(0.15), focus_pos, 8, 12.5, b.dmg(0.78), cyan, 1.15, {"mode": "straight"}, 2.1, false, 0.0)
					_burst(vfx, tgt2 + Vector3(0.0, 1.0, 0.0), amber, 20, 8.5)
					if vfx != null:
						vfx.add_trauma(0.74)
					_sfx(audio, "boss_explode", 0.05, -2.5)
					b.state_timer = 0.44 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 7.5))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # HƠI THỞ ĐẦU RỒNG VÀNG
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.face_toward(d_p)
				if b.skill_floats.size() >= 1 and float(b.skill_floats[0]) < 0.5:
					b.skill_floats[0] = 1.0
					var prow3_0: Vector3 = b.muzzle_3d(0.15) + d_p * 1.4
					var beam_w3: Vector3 = _aim_beam_end(b, world_map, prow3_0, focus_pos + Vector3(0.0, 0.85, 0.0), 14.5, 2.0)
					b.spawn_beam(vfx, prow3_0, beam_w3, 1.8, b.state_timer, gold, 0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.aim_dir = d_p
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.pos3 += b.aim_dir * 7.2 * delta
				b.skill_col = 9 + (int(floor(b.anim_time * 12.0)) % 2)
				_trail(b, vfx, gold, 0.09, 0.22)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.18 * pc
					var sweep_i: int = 4 - b.sub_step
					var sweep_ang: float = lerpf(-deg_to_rad(32.0), deg_to_rad(32.0), float(sweep_i) / 3.0)
					var bdir3: Vector3 = b.aim_dir.rotated(Vector3.UP, sweep_ang)
					b.face_toward(bdir3)
					var prow3: Vector3 = b.muzzle_3d(0.15) + bdir3 * 1.4
					var fvel3: Vector3 = _aim_fan_vel(b, prow3, focus_pos, sweep_ang, 16.5, 0.85)
					var beam_to3: Vector3 = _aim_beam_end(b, world_map, prow3, prow3 + fvel3.normalized() * 14.5, 14.5, 2.2)
					b.spawn_beam(vfx, prow3, beam_to3, 2.25, 0.36 * pc, gold, b.dmg(0.86))
					b.fire_orb(actions, prow3, fvel3, b.dmg(0.76), amber, 1.18, {"mode": "straight"}, 2.0)
					_burst(vfx, prow3, gold, 10, 6.2)
					_sfx(audio, "swing", 0.08, -3.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # ĐẠN PHÁO NẢY SÀN TÀU
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(0.92, 1.14, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 10
				b.face_toward(d_p)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.13 * pc
					var idx4: int = 7 - b.sub_step
					var off4: float = lerpf(-0.56, 0.56, float(idx4) / 6.0)
					var orig4: Vector3 = b.muzzle_3d(0.55)
					var vel4: Vector3 = _aim_fan_vel(b, orig4, focus_pos, off4, 13.8 + float(idx4 % 3) * 1.1, 0.85, 0.28)
					b.fire_orb(actions, orig4, vel4, b.dmg(0.86), amber if (idx4 % 2 == 0) else cyan, 1.36, {"mode": "gravity_bounce", "grav": 23.0, "bounces": 3, "restitution": 0.78, "splash_count": 3, "splash_speed": 10.5, "spherical_3d": true}, 3.4)
					_burst(vfx, orig4, amber, 6, 5.0)
					_sfx(audio, "block_break", 0.10, -4.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # CÁNH BUỒM BÃO TÁP
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.26, 1.14, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 9
				b.desired_scale = Vector3(1.24, 1.12, 1.0)
				b.face_toward(d_p)
				var gale_c5: Vector3 = b.muzzle_3d(0.1)
				b.emit_pull_push_3d(actions, gale_c5, 18.0, -10.5, 0.85)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.38 * pc
					_ring(vfx, gale_c5, 15.0, cyan, 14.5, true)
					var orig5: Vector3 = b.muzzle_3d(0.1)
					for w5 in range(3):
						var wvel5: Vector3 = _aim_fan_vel(b, orig5, focus_pos, lerpf(-0.46, 0.46, float(w5) / 2.0), 14.8, 0.85)
						b.fire_wave(actions, orig5, wvel5, b.dmg(0.84), cyan, 1.24, {"mode": "sine_slither", "freq": 9.2, "amp": 1.4, "phase": float(w5) * 1.6, "vertical": false}, 2.6)
					_sfx(audio, "swing", 0.06, -3.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # MƯA PHÁO CỐI HẢI TẶC
			var hov6: float = clampf(maxf(2.6, b.target_alt(focus_pos, world_map) + 1.0), 1.55, 6.8)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov6, minf(1.0, delta * 6.5))
				b.skill_col = 8
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = lerpf(b.air_height, hov6, minf(1.0, delta * 6.5)) + sin(b.anim_time * 8.0) * 0.12
				b.skill_col = 10
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.13 * pc
					var idx6: int = 9 - b.sub_step
					var ang6: float = float(idx6) * 1.40
					var rad6: float = 0.6 if (idx6 % 3 == 0) else randf_range(2.4, 5.8)
					var spot6: Vector3 = _ground_pt(b, world_map, focus_pos + Vector3(cos(ang6) * rad6, 0.0, sin(ang6) * rad6), 2.6)
					b.spawn_tall_sigil(vfx, world_map, spot6, 2.05, 0.90 * pc, amber, b.dmg(0.86), 8.8)
					var sky_y6: float = maxf(spot6.y + 11.2, focus_pos.y + 8.5)
					b.fire_orb(actions, Vector3(spot6.x, sky_y6, spot6.z), Vector3(0.0, -2.0, 0.0), b.dmg(0.84), amber if (idx6 % 2 == 0) else gold, 1.32, {"mode": "rain_plunge", "grav": 16.0, "splash_count": 4, "splash_speed": 11.0, "spherical_3d": true}, 2.4)
					_sfx(audio, "block_break", 0.12, -5.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.44 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 8.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # TUA-BIN KHÍ ĐỘNG QUÁ TẢI
			if b.skill_pts.is_empty():
				b.finish_skill()
				return
			var hov7: float = clampf(maxf(2.0, b.target_alt(focus_pos, world_map) + 1.0), 1.55, 6.8)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov7, minf(1.0, delta * 6.5))
				b.skill_col = 8
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = lerpf(b.air_height, hov7, minf(1.0, delta * 6.5))
				b.skill_col = 9 + (int(floor(b.anim_time * 12.0)) % 2)
				var turb_c7: Vector3 = b.muzzle_3d(0.1)
				var turb_str7: float = 9.5 if (b.sub_step >= 3) else -11.5
				b.emit_pull_push_3d(actions, turb_c7, 18.0, turb_str7, 0.90)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.22 * pc
					var right7: Vector3 = b.skill_pts[0]
					var port_c: Vector3 = b.pos3 - right7 * 2.5
					var stbd_c: Vector3 = b.pos3 + right7 * 2.5
					var y7: float = turb_c7.y
					var climb7: float = clampf(((focus_pos.y + 0.85) - y7) * 0.45, -1.6, 2.2)
					var base_a7: float = float(5 - b.sub_step) * 0.45
					for k7 in range(3):
						var a7: float = base_a7 + float(k7) * TAU / 3.0
						var op7: Vector3 = Vector3(port_c.x + cos(a7) * 1.2, y7, port_c.z + sin(a7) * 1.2)
						var os7: Vector3 = Vector3(stbd_c.x + cos(-a7) * 1.2, y7, stbd_c.z + sin(-a7) * 1.2)
						b.fire_orb(actions, op7, Vector3.ZERO, b.dmg(0.78), cyan, 1.15, {"mode": "spiral_expand", "center": port_c, "angle": a7, "radius": 1.2, "ang_vel": 3.5, "rad_vel": 3.6, "base_y": y7, "y_osc": 0.22, "climb_vel": climb7}, 2.4)
						b.fire_orb(actions, os7, Vector3.ZERO, b.dmg(0.78), amber, 1.15, {"mode": "spiral_expand", "center": stbd_c, "angle": -a7, "radius": 1.2, "ang_vel": -3.5, "rad_vel": 3.6, "base_y": y7, "y_osc": 0.22, "climb_vel": climb7}, 2.4)
					_sfx(audio, "magic", 0.10, -4.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 8.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # MŨI TÀU HÚC PHÁ BĂNG
			var ram_h8: float = clampf(b.target_alt(focus_pos, world_map) + 1.0, 1.55, 6.8)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, ram_h8, minf(1.0, delta * 8.0))
				b.skill_col = 8
				b.desired_scale = Vector3(1.18, 0.90, 1.0)
				b.aim_dir = d_p
				b.face_toward(b.aim_dir)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.66 * pc
					b.step_cd = 0.08
					b.vel3 = b.aim_dir * 23.0
					_sfx(audio, "swing", 0.04, -2.5)
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.step_cd -= delta
				b.pos3 += b.vel3 * delta
				b.air_height = lerpf(b.air_height, ram_h8, minf(1.0, delta * 6.5))
				b.skill_col = 5 + (int(floor(b.anim_time * 14.0)) % 3)
				b.desired_scale = Vector3(1.22, 0.90, 1.0)
				_trail(b, vfx, cyan, 0.055, 0.25)
				if b.step_cd <= 0.0:
					b.step_cd = 0.11 * pc
					var orig8: Vector3 = b.muzzle_3d(0.0)
					var a8: float = atan2(b.aim_dir.z, b.aim_dir.x)
					var wl8: float = a8 - deg_to_rad(115.0)
					var wr8: float = a8 + deg_to_rad(115.0)
					b.fire_wave(actions, orig8, Vector3(cos(wl8), 0.0, sin(wl8)) * 12.8, b.dmg(0.80), cyan, 1.24, {"mode": "straight"}, 2.1)
					b.fire_wave(actions, orig8, Vector3(cos(wr8), 0.0, sin(wr8)) * 12.8, b.dmg(0.80), cyan, 1.24, {"mode": "straight"}, 2.1)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.vel3 = Vector3.ZERO
					var gp8: Vector3 = _ground_pt(b, world_map, b.pos3, 2.5)
					var ram_p8: Vector3 = b.muzzle_3d(0.0)
					b.emit_slam(actions, gp8, 3.4, b.dmg(1.0), 1.5)
					b.emit_slam_3d(actions, ram_p8, 3.8, b.dmg(1.02))
					_ring(vfx, ram_p8, 11.0, cyan, 12.5, false)
					_sfx(audio, "boss_explode", 0.08, -3.5)
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 8.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # THÙNG THUỐC SÚNG TRÔI DẠT
			if b.skill_pts.is_empty():
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					var right9: Vector3 = b.skill_pts[0]
					b.emit_minion(actions, _ground_pt(b, world_map, b.pos3 + right9 * 3.0, 3.0), "raider")
					if b.phase >= 3 or b.mp_player_count > 1:
						b.emit_minion(actions, _ground_pt(b, world_map, b.pos3 - right9 * 3.0, 3.0), "raider")
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 9
				var right9b: Vector3 = b.skill_pts[0]
				b.pos3 += right9b * 4.5 * delta
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.14 * pc
					var idx9: int = 7 - b.sub_step
					var orig9: Vector3 = b.muzzle_3d(-0.15)
					var keg_vel9: Vector3 = _aim_fan_vel(b, orig9, focus_pos, lerpf(-0.65, 0.65, float(idx9) / 6.0), 9.6, 0.60, 0.0)
					b.fire_orb(actions, orig9, keg_vel9, b.dmg(0.86), amber, 1.35, {"mode": "lingering_mine", "rise_speed": 0.0, "burst_count": 6, "burst_speed": 11.8, "spherical_3d": true}, 2.4)
					_burst(vfx, orig9, amber, 5, 4.5)
					_sfx(audio, "block_break", 0.12, -5.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # ĐẠN XÍCH CẮT CỘT BUỒM
			if b.skill_pts.is_empty():
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 10
				b.face_toward(d_p)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.34 * pc
					var piv10: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 3.5)
					var ba10: float = atan2(d_p.z, d_p.x)
					var rad10: float = 5.0 + float(3 - b.sub_step) * 1.25
					var y10_lo: float = maxf(piv10.y + 1.05, focus_pos.y + 0.25)
					var y10_hi: float = maxf(y10_lo + 0.85, focus_pos.y + 1.45)
					var s_a: Vector3 = Vector3(piv10.x + cos(ba10 - 1.35) * rad10, y10_lo, piv10.z + sin(ba10 - 1.35) * rad10)
					var s_b: Vector3 = Vector3(piv10.x + cos(ba10 + 1.35) * rad10, y10_hi, piv10.z + sin(ba10 + 1.35) * rad10)
					b.fire_wave(actions, s_a, Vector3.ZERO, b.dmg(0.88), cyan, 1.28, {"mode": "pendulum_arc", "pivot": piv10, "a0": ba10 - 1.35, "a1": ba10 + 1.35, "radius": rad10, "dur": 0.72, "base_y": y10_lo, "y1": y10_hi}, 0.85)
					b.fire_wave(actions, s_b, Vector3.ZERO, b.dmg(0.88), amber, 1.28, {"mode": "pendulum_arc", "pivot": piv10, "a0": ba10 + 1.35, "a1": ba10 - 1.35, "radius": rad10, "dur": 0.72, "base_y": y10_hi, "y1": y10_lo}, 0.85)
					_sfx(audio, "swing", 0.08, -3.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # ĐÈN LỒNG ĐÀI LÁI DẪN BẮN
			if b.skill_pts.size() < 3:
				b.finish_skill()
				return
			var hov11: float = clampf(maxf(2.4, b.target_alt(focus_pos, world_map) + 1.0), 1.55, 6.8)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov11, minf(1.0, delta * 6.5))
				b.skill_col = 8
				b.face_toward(d_p)
				if b.skill_floats.size() >= 1 and float(b.skill_floats[0]) < 0.5:
					b.skill_floats[0] = 1.0
					var right11: Vector3 = Vector3(-d_p.z, 0.0, d_p.x)
					b.skill_pts[0] = b.clamp_arena(focus_pos - right11 * 4.5, 2.6)
					b.skill_pts[1] = b.clamp_arena(focus_pos, 2.6)
					b.skill_pts[2] = b.clamp_arena(focus_pos + right11 * 4.5, 2.6)
					for s11a in range(3):
						b.spawn_aerial_aoe(vfx, world_map, b.skill_pts[s11a] + Vector3(0.0, 0.85, 0.0), 2.65 if s11a == 1 else 2.25, 0.78 * pc, gold if s11a == 1 else cyan, b.dmg(0.86))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var orig11: Vector3 = b.muzzle_3d(0.45)
					for s11 in range(3):
						var t_p11: Vector3 = b.skill_pts[s11] + Vector3(0.0, 0.85, 0.0)
						var vel11: Vector3 = b.aim_vel(orig11, t_p11, 13.5, 0.0, 0.0)
						b.fire_orb(actions, orig11, vel11, b.dmg(0.92), gold, 1.26, {"mode": "halt_and_snipe", "halt_at": 0.30, "fire_at": 0.76 + float(s11) * 0.14, "snipe_speed": 26.0}, 2.4)
						if b.phase >= 2:
							b.fire_orb(actions, orig11 + Vector3(0.0, 0.45, 0.0), vel11.rotated(Vector3.UP, 0.18) * 0.88, b.dmg(0.86), cyan, 1.18, {"mode": "halt_and_snipe", "halt_at": 0.36, "fire_at": 0.96 + float(s11) * 0.14, "snipe_speed": 25.0}, 2.5)
					_burst(vfx, orig11, gold, 14, 6.5)
					_sfx(audio, "magic", 0.08, -3.0)
					b.state_timer = 0.56 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 8.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		_: # 12: HẢI CHIẾN BÃO TỪ TINH GIỚI (Ultimate)
			if b.skill_pts.size() < 3 or b.skill_floats.size() < 3:
				b.finish_skill()
				return
			var hov12: float = clampf(maxf(3.6, b.target_alt(focus_pos, world_map) + 1.0), 1.55, 6.8)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov12, minf(1.0, delta * 6.5))
				b.skill_col = 8
				b.desired_scale = Vector3(1.24, 1.12, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var storm_c12: Vector3 = b.muzzle_3d(0.0)
					b.emit_pull_push_3d(actions, storm_c12, 19.0, -9.5, 0.85)
					_ring(vfx, storm_c12, 16.5, cyan, 15.0, true)
					var aim12: Vector3 = b.skill_pts[0]
					var hull12: Vector3 = b.skill_pts[1]
					var orig12: Vector3 = b.muzzle_3d(0.10)
					var side_signs12: Array[float] = [-1.0, 1.0]
					for side_s in side_signs12:
						for c12 in range(6):
							var gun_p12: Vector3 = orig12 + hull12 * side_s * 1.4
							var bdir12: Vector3 = ((hull12 * side_s) * 0.84 + aim12 * 0.54).normalized().rotated(Vector3.UP, lerpf(-0.46, 0.46, float(c12) / 5.0))
							var h_d12: float = maxf(2.5, Vector2(focus_pos.x - gun_p12.x, focus_pos.z - gun_p12.z).length())
							var dy12: float = clampf(((focus_pos.y + 0.85) - gun_p12.y) / h_d12, -0.78, 0.78)
							var bvel12: Vector3 = Vector3(bdir12.x, dy12, bdir12.z).normalized() * 10.8
							b.fire_orb(actions, gun_p12, bvel12, b.dmg(0.86), amber if (c12 % 2 == 0) else cyan, 1.24, {"mode": "accel_lance", "accel": 24.0, "max_speed": 27.0}, 2.4)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 2.9, 0.82 * pc, gold, b.dmg(0.92))
					for fk12 in range(3):
						var fka12: float = atan2(d_p.z, d_p.x) + float(fk12) * TAU / 3.0
						var fk_pos12: Vector3 = focus_pos + Vector3(cos(fka12) * 4.2, 1.1 + float(fk12 % 2) * 1.3, sin(fka12) * 4.2)
						b.spawn_aerial_aoe(vfx, world_map, fk_pos12, 2.35, 0.92 * pc, cyan if fk12 % 2 == 0 else amber, b.dmg(0.84))
					var anc12: Vector3 = _ground_pt(b, world_map, focus_pos, 3.2)
					b.skill_pts[2] = anc12
					for m12 in range(6):
						var ma12: float = float(m12) * TAU / 6.0
						var mspot12: Vector3 = _ground_pt(b, world_map, anc12 + Vector3(cos(ma12) * 3.8, 0.0, sin(ma12) * 3.8), 2.5)
						b.spawn_tall_sigil(vfx, world_map, mspot12, 1.85, 0.85 * pc, cyan if (m12 % 2 == 0) else amber, b.dmg(0.84), 9.8)
						var sky_y12: float = maxf(mspot12.y + 11.2, focus_pos.y + 8.5)
						b.fire_orb(actions, Vector3(mspot12.x, sky_y12, mspot12.z), Vector3(0.0, -2.2, 0.0), b.dmg(0.84), amber, 1.28, {"mode": "rain_plunge", "grav": 16.0, "splash_count": 3, "splash_speed": 10.5, "spherical_3d": true}, 2.3)
					b.spawn_tall_sigil(vfx, world_map, anc12, 3.6, 0.72 * pc, gold, 0, 9.8)
					_sfx(audio, "boss_explode", 0.06, -2.5)
					b.state_timer = 0.48 * pc
					b.face_toward(aim12)
			elif b.sub_stage == 1:
				b.state_timer -= delta
				var anc12b: Vector3 = _ground_pt(b, world_map, b.skill_pts[2], 3.2)
				b.pos3.x = lerpf(b.pos3.x, anc12b.x, minf(1.0, delta * 5.8))
				b.pos3.z = lerpf(b.pos3.z, anc12b.z, minf(1.0, delta * 5.8))
				b.air_height = lerpf(b.air_height, hov12, minf(1.0, delta * 6.5))
				b.skill_col = 9
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.pos3.x = anc12b.x
					b.pos3.z = anc12b.z
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.24
					b.skill_floats[2] = maxf(hov12, float(b.air_height))
			elif b.sub_stage == 2:
				var el12: float = float(b.skill_floats[0]) + delta
				var dur12: float = maxf(0.10, float(b.skill_floats[1]))
				b.skill_floats[0] = el12
				var u12: float = clampf(el12 / dur12, 0.0, 1.0)
				b.air_height = lerpf(float(b.skill_floats[2]), 0.4, u12 * u12)
				b.skill_col = 10
				_trail(b, vfx, gold, 0.05, 0.24)
				if u12 >= 1.0:
					var anc12c: Vector3 = _ground_pt(b, world_map, b.skill_pts[2], 3.0)
					var slam_p12: Vector3 = b.muzzle_3d(0.0)
					b.emit_slam(actions, anc12c, 4.0, b.dmg(1.24), 1.75)
					b.emit_slam_3d(actions, slam_p12, 4.2, b.dmg(1.24))
					_ring(vfx, anc12c, 16.0, gold, 13.5, false)
					b.fire_radial_3d(actions, b.muzzle_3d(0.15), focus_pos, 10, 13.4, b.dmg(0.82), cyan, 1.20, {"mode": "straight"}, 2.2, false, 0.0)
					if vfx != null:
						vfx.add_trauma(0.85)
					_sfx(audio, "boss_explode", 0.04, -2.0)
					b.sub_stage = 3
					b.state_timer = 0.48 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, b.base_hover_height, minf(1.0, delta * 7.5))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()


# ==============================================================================
# E4: MIRAGE SAND SPHINX — AUREA (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _start_e4(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var gold: Color = Color("#ffc642")
	var lapis: Color = Color("#4ef2e4")
	var amber: Color = Color("#ff922b")
	var sand: Color = Color("#ffe89c")
	var p0: Vector3 = b.pos3
	var d0: Vector3 = _flat_dir(p0, focus_pos, b.aim_dir)
	b.aim_dir = d0
	b.face_toward(d0)

	match sk:
		1: # BỐN CỘT ĐÁ OBELISK VƯƠNG TRIỀU — 4 cardinal Obelisk pillars + golden pyramid energy beams
			b.state_timer = 0.44 * pc
			var ctr1: Vector3 = b.clamp_arena(focus_pos, 9.0)
			b.skill_pts = [ctr1]
			for i1 in range(4):
				var oa1: float = float(i1) * (PI * 0.5)
				b.skill_pts.append(b.clamp_arena(ctr1 + Vector3(cos(oa1) * 6.5, 0.0, sin(oa1) * 6.5), 2.5))
			_burst(vfx, p0 + Vector3(0.0, 1.6, 0.0), gold, 14, 6.5)
			_sfx(audio, "magic", 0.06, -3.5)

		2: # BÃO CÁT SA MẠC CUỐN — falcon wing pull_push sandstorm + sine_slither golden dune waves
			b.sub_step = 4
			b.state_timer = 0.42 * pc
			b.custom_air_override = true
			_burst(vfx, p0 + Vector3(0.0, 1.8, 0.0), gold, 16, 7.0)
			_sfx(audio, "swing", 0.06, -3.5)

		3: # ẢO ẢNH ỐC ĐẢO — twin golden-sand mirages flanking player before blind-side claw pounce
			b.state_timer = 0.52 * pc
			b.custom_air_override = true
			var side3: Vector3 = Vector3(-d0.z, 0.0, d0.x)
			var flank_l3: Vector3 = b.clamp_arena(focus_pos - side3 * 5.8, 2.6)
			var flank_r3: Vector3 = b.clamp_arena(focus_pos + side3 * 5.8, 2.6)
			b.spawn_afterimage(vfx, sand, 0.45)
			b.pos3 = flank_l3
			b.spawn_afterimage(vfx, lapis, 0.72)
			b.pos3 = flank_r3
			b.face_toward(_flat_dir(flank_r3, focus_pos, d0))
			b.skill_pts = [flank_l3, flank_r3, focus_pos]
			b.skill_floats = [0.0, 0.36 * pc, 0.0, 2.3]
			_burst(vfx, flank_r3 + Vector3(0.0, 1.4, 0.0), gold, 12, 6.2)
			_sfx(audio, "magic", 0.08, -3.5)

		4: # VŨ TIỄN CHIM ƯNG VÀNG — hovers high & spreads falcon wings firing 3 fanned accel_lance waves
			b.sub_step = 3
			b.state_timer = 0.44 * pc
			b.custom_air_override = true
			_burst(vfx, p0 + Vector3(0.0, 2.2, 0.0), gold, 14, 6.8)
			_sfx(audio, "jump", 0.06, -3.5)

		5: # ÁNH NHÌN RẮN THẦN URAEUS — brow cobra flares turquoise eyes firing zigzag_bolt serpent rays
			b.sub_step = 3
			b.state_timer = 0.44 * pc
			b.skill_floats = [0.0]
			_burst(vfx, p0 + d0 * 0.9 + Vector3(0.0, 1.8, 0.0), lapis, 12, 6.4)
			_sfx(audio, "magic", 0.05, -3.5)

		6: # CÁT LÚN KIM TỰ THÁP — triangular pyramid sigil of pull_push (+8.5) quicksand erupting into obelisk
			b.state_timer = 0.38 * pc
			b.sub_step = 3
			var ctr6: Vector3 = b.clamp_arena(focus_pos, 6.5)
			b.skill_pts = [ctr6]
			var a0_6: float = atan2(d0.z, d0.x)
			for t6 in range(3):
				var ta6: float = a0_6 + float(t6) * TAU / 3.0
				b.skill_pts.append(b.clamp_arena(ctr6 + Vector3(cos(ta6) * 4.8, 0.0, sin(ta6) * 4.8), 2.5))
			_burst(vfx, ctr6 + Vector3(0.0, 0.8, 0.0), gold, 12, 5.8)
			_sfx(audio, "magic", 0.04, -3.5)

		7: # CÚ VỒ SƯ TỬ HOÀNG GIA — crouches feline haunches & executes 2 predatory pounce-bounds + 3-claw arcs
			b.sub_step = 2
			b.state_timer = 0.40 * pc
			b.custom_air_override = true
			var land7: Vector3 = b.clamp_arena(focus_pos, 2.8)
			b.skill_pts = [p0, land7]
			b.skill_floats = [0.0, 0.44 * pc, 2.8]
			if vfx != null:
				vfx.show_floor_dash_lane(p0, land7, 2.4, b.state_timer + 0.25)
			_burst(vfx, p0 + Vector3(0.0, 1.0, 0.0), gold, 12, 6.0)
			_sfx(audio, "boss_roar", 0.08, -4.0)

		8: # PHÙ ĐIÊU ANKH HỒI TRIỀU — conjures 4 floating golden Ankh sigils (boomerang) returning to Usekh collar
			b.state_timer = 0.42 * pc
			b.custom_air_override = true
			_burst(vfx, p0 + Vector3(0.0, 1.7, 0.0), gold, 14, 6.5)
			_sfx(audio, "magic", 0.04, -3.5)

		9: # LÍNH CANH TƯỢNG CÁT — awakens golem sandstone guardian + rains 8 rain_plunge desert sun-stones
			b.sub_step = 8
			b.state_timer = 0.48 * pc
			var gspot9: Vector3 = b.clamp_arena(p0 + d0 * 3.4, 3.0)
			b.skill_pts = [gspot9]
			b.skill_floats = [0.0]
			_burst(vfx, p0 + Vector3(0.0, 1.8, 0.0), lapis, 14, 6.5)
			_sfx(audio, "boss_roar", 0.06, -3.5)

		10: # LỜI NGUYỀN MỘ CỔ PHARAOH — stamps 5 pulsing lingering_mine lapis scarab seals around player
			b.sub_step = 5
			b.state_timer = 0.44 * pc
			var ctr10: Vector3 = b.clamp_arena(focus_pos, 7.5)
			b.skill_pts = [ctr10]
			b.skill_floats = [atan2(d0.z, d0.x)]
			_burst(vfx, p0 + Vector3(0.0, 1.5, 0.0), lapis, 12, 6.2)
			_sfx(audio, "magic", 0.08, -4.0)

		11: # MẶT TRỜI SA MẠC THIÊU ĐỐT — hovering Desert Sun overhead radiating spiral_expand heat-mirage orbs
			b.sub_step = 6
			b.state_timer = 0.46 * pc
			b.custom_air_override = true
			b.skill_pts = [p0 + Vector3(0.0, 3.8, 0.0)]
			_burst(vfx, p0 + Vector3(0.0, 3.8, 0.0), amber, 18, 7.5)
			_sfx(audio, "magic", 0.04, -3.0)

		_: # 12: PHÁN QUYẾT NỮ VƯƠNG AI CẬP — Ultimate: 4 Obelisk cage + quicksand + wing storm + sphinx pounce
			b.state_timer = 0.54 * pc
			b.custom_air_override = true
			var ctr12: Vector3 = b.clamp_arena(focus_pos, 9.2)
			b.skill_pts = [ctr12]
			for i12 in range(4):
				var oa12: float = float(i12) * (PI * 0.5)
				b.skill_pts.append(b.clamp_arena(ctr12 + Vector3(cos(oa12) * 7.2, 0.0, sin(oa12) * 7.2), 2.5))
			b.skill_pts.append(p0)
			b.skill_floats = [0.0, 0.48 * pc, 3.5]
			if vfx != null:
				vfx.spawn_floating_text(p0 + Vector3(0.0, 3.4, 0.0), "PHÁN QUYẾT NỮ VƯƠNG!", gold, 1.28)
			_burst(vfx, p0 + Vector3(0.0, 2.2, 0.0), gold, 22, 8.4)
			_sfx(audio, "boss_roar", 0.04, -2.5)


static func _step_e4(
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
	var gold: Color = Color("#ffc642")
	var lapis: Color = Color("#4ef2e4")
	var amber: Color = Color("#ff922b")
	var sand: Color = Color("#ffe89c")
	var d_p: Vector3 = _flat_dir(b.pos3, focus_pos, b.aim_dir)

	match sk:
		1: # BỐN CỘT ĐÁ OBELISK VƯƠNG TRIỀU
			if b.skill_pts.size() < 5:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(0.92, 1.15, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var beam_y1: float = maxf(_gy(world_map, b.skill_pts[0]) + 0.85, focus_pos.y + 0.85)
					for i1 in range(4):
						var ob_a: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + i1], 2.5)
						var ob_b: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((i1 + 1) % 4)], 2.5)
						b.spawn_tall_sigil(vfx, world_map, ob_a, 2.05, 1.05 * pc, gold, b.dmg(0.92), 9.2)
						var ya1: float = maxf(ob_a.y + 0.45, beam_y1 + (0.65 if i1 % 2 == 0 else -0.45))
						var yb1: float = maxf(ob_b.y + 0.45, beam_y1 + (-0.45 if i1 % 2 == 0 else 0.65))
						b.spawn_beam(vfx, Vector3(ob_a.x, ya1, ob_a.z), Vector3(ob_b.x, yb1, ob_b.z), 0.88, 0.44 * pc, gold, 0)
					_sfx(audio, "mine_hit", 0.06, -3.5)
					b.state_timer = 0.42 * pc
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.skill_col = 10
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					var beam_y1b: float = maxf(_gy(world_map, b.skill_pts[0]) + 0.85, focus_pos.y + 0.85)
					for i1b in range(4):
						var ob_a2: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + i1b], 2.5)
						var ob_b2: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((i1b + 1) % 4)], 2.5)
						var ya2: float = maxf(ob_a2.y + 0.45, beam_y1b + (0.65 if i1b % 2 == 0 else -0.45))
						var yb2: float = maxf(ob_b2.y + 0.45, beam_y1b + (-0.45 if i1b % 2 == 0 else 0.65))
						b.spawn_beam(vfx, Vector3(ob_a2.x, ya2, ob_a2.z), Vector3(ob_b2.x, yb2, ob_b2.z), 1.12, 0.85 * pc, gold, b.dmg(0.86))
					if b.phase >= 2:
						var d1a: Vector3 = _ground_pt(b, world_map, b.skill_pts[1], 2.5)
						var d1b: Vector3 = _ground_pt(b, world_map, b.skill_pts[3], 2.5)
						var d2a: Vector3 = _ground_pt(b, world_map, b.skill_pts[2], 2.5)
						var d2b: Vector3 = _ground_pt(b, world_map, b.skill_pts[4], 2.5)
						b.spawn_beam(vfx, Vector3(d1a.x, maxf(d1a.y + 0.45, beam_y1b - 0.55), d1a.z), Vector3(d1b.x, maxf(d1b.y + 0.45, beam_y1b + 0.55), d1b.z), 1.0, 0.80 * pc, lapis, b.dmg(0.82))
						b.spawn_beam(vfx, Vector3(d2a.x, maxf(d2a.y + 0.45, beam_y1b + 0.55), d2a.z), Vector3(d2b.x, maxf(d2b.y + 0.45, beam_y1b - 0.55), d2b.z), 1.0, 0.80 * pc, lapis, b.dmg(0.82))
					_ring(vfx, _ground_pt(b, world_map, b.skill_pts[0], 2.5), 11.5, gold, 11.8, true)
					_sfx(audio, "boss_explode", 0.06, -3.5)
					b.state_timer = 0.44 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # BÃO CÁT SA MẠC CUỐN
			var tgt_alt2: float = b.target_alt(focus_pos, world_map)
			var hov2: float = clampf(maxf(1.45, tgt_alt2 * 0.75 + 0.8), 1.45, 5.5)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov2, minf(1.0, delta * 7.0))
				b.skill_col = 8
				b.desired_scale = Vector3(1.24, 1.04, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = hov2 + sin(b.anim_time * 9.0) * 0.18
				b.skill_col = 9 + (int(floor(b.anim_time * 10.0)) % 2)
				b.desired_scale = Vector3(1.20, 1.04, 1.0)
				b.face_toward(d_p)
				var str2: float = 8.0 if (b.sub_step >= 3) else -9.5
				var storm_c2: Vector3 = b.muzzle_3d(0.1)
				b.emit_pull_push_3d(actions, storm_c2, 16.5, str2, 0.90)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.28 * pc
					var gp2: Vector3 = _ground_pt(b, world_map, b.pos3, 2.5)
					_ring(vfx, storm_c2, 12.5, gold if str2 > 0.0 else lapis, 13.0, true)
					for w2 in range(2):
						var wvel2: Vector3 = _aim_fan_vel(b, storm_c2, focus_pos, -0.28 if w2 == 0 else 0.28, 14.5, 0.85)
						b.fire_wave(actions, storm_c2, wvel2, b.dmg(0.84), gold if w2 == 0 else sand, 1.24, {"mode": "sine_slither", "freq": 8.2, "amp": 1.55, "phase": float(w2) * PI, "vertical": false}, 2.6)
					var climb_v2: float = clampf(tgt_alt2 * 0.65, 1.0, 3.6)
					var base_y2: float = gp2.y + 0.90
					var base_a2: float = atan2(d_p.z, d_p.x) + float(4 - b.sub_step) * 0.55
					for k2 in range(3):
						var ka2: float = base_a2 + float(k2) * TAU / 3.0
						var sp_p2: Vector3 = Vector3(b.pos3.x + cos(ka2) * 1.4, base_y2, b.pos3.z + sin(ka2) * 1.4)
						b.fire_orb(actions, sp_p2, Vector3.ZERO, b.dmg(0.76), gold if (k2 % 2 == 0) else sand, 1.14, {"mode": "spiral_expand", "center": b.pos3, "angle": ka2, "radius": 1.4, "ang_vel": 3.2, "rad_vel": 3.0, "base_y": base_y2, "y_osc": 0.30, "climb_vel": climb_v2}, 2.5)
					_sfx(audio, "swing", 0.08, -3.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.38 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # ẢO ẢNH ỐC ĐẢO
			if b.skill_pts.size() < 3 or b.skill_floats.size() < 4:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.85, minf(1.0, delta * 7.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, focus_pos, d_p))
				if float(b.skill_floats[2]) < 0.5:
					b.skill_floats[2] = 1.0
					b.spawn_sigil(vfx, world_map, b.skill_pts[0], 1.45, b.state_timer, lapis, 0, false)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var decoy3: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 2.5)
					_burst(vfx, decoy3 + Vector3(0.0, 1.2, 0.0), lapis, 12, 6.2)
					_ring(vfx, decoy3, 6.0, lapis, 10.0, true)
					b.skill_pts[0] = b.pos3
					b.skill_pts[2] = _ground_pt(b, world_map, focus_pos, 2.8)
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.36 * pc
					b.skill_floats[3] = clampf(maxf(2.3, b.target_alt(focus_pos, world_map) + 1.0), 2.3, 10.0)
					_sfx(audio, "swing", 0.06, -3.0)
			elif b.sub_stage == 1:
				var el3: float = float(b.skill_floats[0]) + delta
				var dur3: float = maxf(0.14, float(b.skill_floats[1]))
				b.skill_floats[0] = el3
				var u3: float = clampf(el3 / dur3, 0.0, 1.0)
				var sp3: Vector3 = b.skill_pts[0]
				var tp3: Vector3 = b.skill_pts[2]
				b.pos3.x = lerpf(sp3.x, tp3.x, u3)
				b.pos3.z = lerpf(sp3.z, tp3.z, u3)
				b.air_height = sin(u3 * PI) * float(b.skill_floats[3])
				b.face_toward(_flat_dir(sp3, tp3, d_p))
				b.skill_col = 9 if u3 < 0.6 else 10
				_trail(b, vfx, gold, 0.055, 0.25)
				if u3 >= 1.0:
					b.air_height = 0.0
					var gp3: Vector3 = _ground_pt(b, world_map, b.pos3, 2.5)
					var orig3: Vector3 = b.muzzle_3d(0.1)
					b.emit_slam(actions, gp3, 2.9, b.dmg(0.98), 1.4)
					b.emit_slam_3d(actions, orig3, 3.1, b.dmg(0.98))
					for c3 in range(-1, 2):
						b.fire_wave(actions, orig3, _aim_fan_vel(b, orig3, focus_pos, float(c3) * 0.36, 17.5, 0.85), b.dmg(0.86), gold if c3 == 0 else lapis, 1.28, {"mode": "straight"}, 2.1)
					_ring(vfx, gp3, 9.5, gold, 12.0, false)
					_sfx(audio, "mine_hit", 0.06, -3.0)
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.custom_air_override = false
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # VŨ TIỄN CHIM ƯNG VÀNG
			var hov4: float = clampf(maxf(3.2, b.target_alt(focus_pos, world_map) + 1.0), 3.2, 7.2)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov4, minf(1.0, delta * 6.5))
				b.skill_col = 8
				b.desired_scale = Vector3(1.26, 0.96, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = lerpf(b.air_height, hov4, minf(1.0, delta * 6.5)) + sin(b.anim_time * 8.0) * 0.14
				b.skill_col = 9
				b.desired_scale = Vector3(1.22, 0.98, 1.0)
				b.face_toward(d_p)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.28 * pc
					var orig4: Vector3 = b.muzzle_3d(0.35)
					for f4 in range(5):
						var vel4: Vector3 = _aim_fan_vel(b, orig4, focus_pos, lerpf(-deg_to_rad(36.0), deg_to_rad(36.0), float(f4) / 4.0), 11.8, 0.85)
						b.fire_orb(actions, orig4, vel4, b.dmg(0.84), gold if (f4 % 2 == 0) else lapis, 1.18, {"mode": "accel_lance", "accel": 26.0, "max_speed": 28.0}, 2.4)
					_burst(vfx, orig4, gold, 10, 6.2)
					_sfx(audio, "swing", 0.10, -3.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 8.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # ÁNH NHÌN RẮN THẦN URAEUS
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.10, 0.94, 1.0)
				b.face_toward(d_p)
				if b.skill_floats.size() >= 1 and float(b.skill_floats[0]) < 0.5:
					b.skill_floats[0] = 1.0
					var eye5_0: Vector3 = b.muzzle_3d(0.35) + d_p * 0.8
					var beam_w5: Vector3 = _aim_beam_end(b, world_map, eye5_0, focus_pos + Vector3(0.0, 0.85, 0.0), 16.0, 2.0)
					b.spawn_beam(vfx, eye5_0, beam_w5, 0.72, b.state_timer, lapis, 0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 10
				b.face_toward(d_p)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.26 * pc
					var orig5: Vector3 = b.muzzle_3d(0.35)
					var eye5: Vector3 = orig5 + d_p * 0.8
					var beam_e5: Vector3 = _aim_beam_end(b, world_map, eye5, focus_pos + Vector3(0.0, 0.85, 0.0), 16.5, 2.0)
					b.spawn_beam(vfx, eye5, beam_e5, 1.02, 0.26 * pc, lapis, b.dmg(0.88))
					var zig_a5: float = 0.76
					var v_l5: Vector3 = _aim_fan_vel(b, orig5, focus_pos, -zig_a5 * 0.5, 16.4, 0.85)
					var v_r5: Vector3 = _aim_fan_vel(b, orig5, focus_pos, zig_a5 * 0.5, 16.4, 0.85)
					b.fire_orb(actions, orig5, v_l5, b.dmg(0.86), lapis, 1.20, {"mode": "zigzag_bolt", "interval": 0.20, "angle": zig_a5, "zig_sign": 1.0}, 2.5)
					b.fire_orb(actions, orig5, v_r5, b.dmg(0.86), gold, 1.20, {"mode": "zigzag_bolt", "interval": 0.20, "angle": zig_a5, "zig_sign": -1.0}, 2.5)
					if b.phase >= 2:
						b.fire_orb(actions, orig5, b.aim_vel(orig5, focus_pos, 17.5, 0.85), b.dmg(0.82), lapis, 1.12, {"mode": "zigzag_bolt", "interval": 0.18, "angle": 0.65, "zig_sign": 1.0}, 2.5)
					_burst(vfx, eye5, lapis, 10, 6.2)
					_sfx(audio, "magic", 0.08, -3.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # CÁT LÚN KIM TỰ THÁP
			if b.skill_pts.size() < 4:
				b.finish_skill()
				return
			var ctr6: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 6.5)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.spawn_tall_sigil(vfx, world_map, ctr6, 3.85, 0.92 * pc, gold, b.dmg(1.12), 8.6)
					for t6 in range(3):
						var pa6: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + t6], 2.5)
						var pb6: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((t6 + 1) % 3)], 2.5)
						b.spawn_beam(vfx, pa6, pb6, 0.90, 0.92 * pc, amber, 0)
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 10
				b.emit_pull_push_3d(actions, ctr6, 15.5, 9.5, 1.15)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.28 * pc
					_ring(vfx, ctr6, 9.5, sand, 10.5, true)
					_sfx(audio, "magic", 0.10, -4.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.24 * pc
			elif b.sub_stage == 2:
				b.state_timer -= delta
				b.skill_col = 9
				if b.state_timer <= 0.0:
					_ring(vfx, ctr6, 12.0, gold, 11.5, false)
					b.fire_radial_3d(actions, ctr6 + Vector3(0.0, 1.1, 0.0), focus_pos, 8, 12.2, b.dmg(0.78), gold, 1.15, {"mode": "straight"}, 2.1, false, 0.0)
					_sfx(audio, "boss_explode", 0.06, -3.5)
					b.sub_stage = 3
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # CÚ VỒ SƯ TỬ HOÀNG GIA
			if b.skill_pts.size() < 2 or b.skill_floats.size() < 3:
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.26, 0.72, 1.0)
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.skill_pts[0] = b.pos3
					b.skill_pts[1] = _ground_pt(b, world_map, focus_pos, 2.8)
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.44 * pc
					b.skill_floats[2] = clampf(maxf(2.8, b.target_alt(focus_pos, world_map) + 1.1), 2.8, 11.0)
					_sfx(audio, "jump", 0.08, -3.5)
			elif b.sub_stage == 1:
				var el7: float = float(b.skill_floats[0]) + delta
				var dur7: float = maxf(0.16, float(b.skill_floats[1]))
				b.skill_floats[0] = el7
				var u7: float = clampf(el7 / dur7, 0.0, 1.0)
				var sp7: Vector3 = b.skill_pts[0]
				var tp7: Vector3 = b.skill_pts[1]
				b.pos3.x = lerpf(sp7.x, tp7.x, u7)
				b.pos3.z = lerpf(sp7.z, tp7.z, u7)
				b.air_height = sin(u7 * PI) * float(b.skill_floats[2])
				var pdir7: Vector3 = _flat_dir(sp7, tp7, d_p)
				b.face_toward(pdir7)
				b.skill_col = 9 if u7 < 0.6 else 10
				_trail(b, vfx, gold, 0.06, 0.25)
				if u7 >= 1.0:
					b.air_height = 0.0
					var gp7: Vector3 = _ground_pt(b, world_map, b.pos3, 2.5)
					var orig7: Vector3 = b.muzzle_3d(0.1)
					b.emit_slam(actions, gp7, 2.9, b.dmg(0.92), 1.4)
					b.emit_slam_3d(actions, orig7, 3.2, b.dmg(0.92))
					for c7 in range(-1, 2):
						b.fire_wave(actions, orig7, _aim_fan_vel(b, orig7, focus_pos, float(c7) * 0.40, 16.8, 0.85), b.dmg(0.84), gold if c7 == 0 else amber, 1.26, {"mode": "straight"}, 2.1)
					_ring(vfx, gp7, 9.0, gold, 11.5, false)
					_sfx(audio, "mine_hit", 0.08, -3.0)
					b.sub_step -= 1
					if b.sub_step > 0:
						b.sub_stage = 2
						b.state_timer = 0.20 * pc
					else:
						b.sub_stage = 3
						b.state_timer = 0.38 * pc
			elif b.sub_stage == 2:
				b.state_timer -= delta
				b.skill_col = 8
				b.desired_scale = Vector3(1.24, 0.74, 1.0)
				var nt7: Vector3 = b.cycle_to_next_target(focus_pos)
				b.face_toward(_flat_dir(b.pos3, nt7, d_p))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.skill_pts[0] = b.pos3
					var land7b: Vector3 = _ground_pt(b, world_map, nt7, 2.8)
					b.skill_pts[1] = land7b
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.42 * pc
					b.skill_floats[2] = clampf(maxf(2.8, b.target_alt(nt7, world_map) + 1.1), 2.8, 11.0)
					if vfx != null:
						vfx.show_floor_dash_lane(b.pos3, land7b, 2.4, 0.38 * pc)
					_sfx(audio, "jump", 0.10, -3.5)
			else:
				b.state_timer -= delta
				b.custom_air_override = false
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # PHÙ ĐIÊU ANKH HỒI TRIỀU
			var hov8: float = clampf(maxf(1.2, b.target_alt(focus_pos, world_map) * 0.75 + 0.8), 1.2, 6.2)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov8, minf(1.0, delta * 7.0))
				b.skill_col = 8
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.guard_dmg_mult = 0.78
					var orig8: Vector3 = b.muzzle_3d(0.15)
					for k8 in range(4):
						var kv8: Vector3 = _aim_fan_vel(b, orig8, focus_pos, 0.785 + float(k8) * (PI * 0.5), 16.5, 0.85)
						b.fire_wave(actions, orig8 + kv8.normalized() * 0.9, kv8, b.dmg(0.86), gold if (k8 % 2 == 0) else lapis, 1.42, {"mode": "boomerang", "out_time": 0.65 * pc, "hover_time": 0.26 * pc, "return_pos": orig8, "return_speed": 18.5}, 2.8)
					_burst(vfx, orig8, gold, 14, 6.8)
					_sfx(audio, "magic", 0.06, -3.0)
					b.state_timer = 1.20 * pc
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.skill_col = 10
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.guard_dmg_mult = 1.0
					var heal_amt8: int = maxi(18, int(round(float(b.max_hp) * 0.015)))
					b.emit_heal(actions, heal_amt8)
					_burst(vfx, b.muzzle_3d(0.35), lapis, 14, 6.5)
					_sfx(audio, "heal", 0.06, -4.0)
					b.state_timer = 0.36 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # LÍNH CANH TƯỢNG CÁT
			if b.skill_pts.is_empty():
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.face_toward(d_p)
				if b.skill_floats.size() >= 1 and float(b.skill_floats[0]) < 0.5:
					b.skill_floats[0] = 1.0
					b.spawn_sigil(vfx, world_map, b.skill_pts[0], 2.1, 0.65 * pc, lapis, 0, false)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.emit_minion(actions, _ground_pt(b, world_map, b.skill_pts[0], 3.0), "golem")
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 9
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.14 * pc
					var idx9: int = 8 - b.sub_step
					var ang9: float = float(idx9) * 1.25
					var rad9: float = 0.7 if (idx9 % 4 == 0) else randf_range(2.2, 5.8)
					var spot9: Vector3 = _ground_pt(b, world_map, focus_pos + Vector3(cos(ang9) * rad9, 0.0, sin(ang9) * rad9), 2.6)
					b.spawn_sigil(vfx, world_map, spot9, 1.85, 0.88 * pc, gold, 0, false)
					var sky_y9: float = maxf(spot9.y + 10.6, focus_pos.y + 8.5)
					b.fire_orb(actions, Vector3(spot9.x, sky_y9, spot9.z), Vector3(0.0, -1.8, 0.0), b.dmg(0.84), amber if (idx9 % 2 == 0) else gold, 1.32, {"mode": "rain_plunge", "grav": 15.0, "splash_count": 4, "splash_speed": 10.5, "spherical_3d": true}, 2.4)
					_sfx(audio, "block_break", 0.10, -5.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # LỜI NGUYỀN MỘ CỔ PHARAOH
			if b.skill_pts.is_empty() or b.skill_floats.is_empty():
				b.finish_skill()
				return
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.skill_col = 8
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.skill_col = 10
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.12 * pc
					var idx10: int = 5 - b.sub_step
					var ctr10: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 7.5)
					var sa10: float = float(b.skill_floats[0]) + float(idx10) * TAU / 5.0
					var seal_p10: Vector3 = _ground_pt(b, world_map, ctr10 + Vector3(cos(sa10) * 5.2, 0.0, sin(sa10) * 5.2), 2.5)
					var seal_y10: float = clampf(b.target_alt(focus_pos, world_map) * 0.65 + 1.05, 1.05, 4.8)
					var seal_orig10: Vector3 = seal_p10 + Vector3(0.0, seal_y10, 0.0)
					b.fire_orb(actions, seal_orig10, Vector3.ZERO, b.dmg(0.86), lapis, 1.35, {"mode": "lingering_mine", "rise_speed": 0.0, "burst_count": 6, "burst_speed": 12.0, "spherical_3d": true}, 2.2)
					_burst(vfx, seal_orig10, lapis, 8, 5.2)
					_sfx(audio, "mine_hit", 0.12, -4.5)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
			else:
				b.state_timer -= delta
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # MẶT TRỜI SA MẠC THIÊU ĐỐT
			if b.skill_pts.is_empty():
				b.finish_skill()
				return
			var hov11: float = clampf(maxf(2.4, b.target_alt(focus_pos, world_map) + 1.0), 2.4, 7.2)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov11, minf(1.0, delta * 6.5))
				b.skill_col = 8
				b.face_toward(d_p)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.skill_pts[0] = b.muzzle_3d(1.6)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 2.85, 0.92 * pc, amber, b.dmg(0.92))
			elif b.sub_stage == 1:
				b.step_cd -= delta
				b.air_height = lerpf(b.air_height, hov11, minf(1.0, delta * 6.5)) + sin(b.anim_time * 8.0) * 0.14
				b.skill_col = 9 + (int(floor(b.anim_time * 10.0)) % 2)
				if b.step_cd <= 0.0 and b.sub_step > 0:
					b.step_cd = 0.24 * pc
					var sun_c11: Vector3 = b.muzzle_3d(1.6)
					b.skill_pts[0] = sun_c11
					var gy11: float = _gy(world_map, sun_c11) + 1.15
					var climb_v11: float = clampf(b.target_alt(focus_pos, world_map) * 0.65, 1.0, 3.6)
					var base_a11: float = float(6 - b.sub_step) * 0.42
					for k11 in range(4):
						var a11: float = base_a11 + float(k11) * TAU * 0.25
						var sp11: Vector3 = Vector3(sun_c11.x + cos(a11) * 1.3, gy11, sun_c11.z + sin(a11) * 1.3)
						b.fire_orb(actions, sp11, Vector3.ZERO, b.dmg(0.82), amber if (k11 % 2 == 0) else gold, 1.22, {"mode": "spiral_expand", "center": sun_c11, "angle": a11, "radius": 1.3, "ang_vel": 3.0, "rad_vel": 4.2, "base_y": gy11, "y_osc": 0.42, "climb_vel": climb_v11}, 2.75)
					b.fire_radial_3d(actions, sun_c11, focus_pos, 5, 12.6, b.dmg(0.78), gold, 1.16, {"mode": "straight"}, 2.3, false, base_a11)
					if b.sub_step == 4 or b.sub_step == 2:
						b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 2.45, 0.76 * pc, gold, b.dmg(0.88))
					_burst(vfx, sun_c11, gold, 10, 6.5)
					_sfx(audio, "magic", 0.10, -4.0)
					b.sub_step -= 1
				if b.sub_step <= 0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
			else:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, 0.0, minf(1.0, delta * 8.5))
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		_: # 12: PHÁN QUYẾT NỮ VƯƠNG AI CẬP (Ultimate)
			if b.skill_pts.size() < 6 or b.skill_floats.size() < 3:
				b.finish_skill()
				return
			var ctr12: Vector3 = _ground_pt(b, world_map, b.skill_pts[0], 9.0)
			var hov12: float = clampf(maxf(2.8, b.target_alt(focus_pos, world_map) + 1.1), 2.8, 7.4)
			if b.sub_stage == 0:
				b.state_timer -= delta
				b.air_height = lerpf(b.air_height, hov12, minf(1.0, delta * 6.5))
				b.skill_col = 8
				b.face_toward(d_p)
				if b.sub_step == 0:
					b.sub_step = 1
					var cage_y0: float = maxf(ctr12.y + 0.85, focus_pos.y + 0.85)
					b.spawn_tall_sigil(vfx, world_map, ctr12, 3.6, 0.95 * pc, gold, b.dmg(1.05), 9.2)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.1, 0.95 * pc, gold, b.dmg(0.96))
					for i12 in range(4):
						var pa12: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + i12], 2.5)
						var pb12: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((i12 + 1) % 4)], 2.5)
						b.spawn_tall_sigil(vfx, world_map, pa12, 2.0, 1.0 * pc, lapis, b.dmg(0.92), 9.2)
						pa12.y = maxf(pa12.y + 0.45, cage_y0)
						pb12.y = maxf(pb12.y + 0.45, cage_y0)
						b.spawn_beam(vfx, pa12, pb12, 0.95, 0.54 * pc, gold, 0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					var cage_y1: float = maxf(ctr12.y + 0.85, focus_pos.y + 0.85)
					for i12b in range(4):
						var p_a: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + i12b], 2.5)
						var p_b: Vector3 = _ground_pt(b, world_map, b.skill_pts[1 + ((i12b + 1) % 4)], 2.5)
						p_a.y = maxf(p_a.y + 0.45, cage_y1 + (0.65 if i12b % 2 == 0 else -0.45))
						p_b.y = maxf(p_b.y + 0.45, cage_y1 + (-0.45 if i12b % 2 == 0 else 0.65))
						b.spawn_beam(vfx, p_a, p_b, 1.12, 1.35 * pc, gold, b.dmg(0.86))
					var da12: Vector3 = _ground_pt(b, world_map, b.skill_pts[1], 2.5)
					var db12: Vector3 = _ground_pt(b, world_map, b.skill_pts[3], 2.5)
					var dc12: Vector3 = _ground_pt(b, world_map, b.skill_pts[2], 2.5)
					var dd12: Vector3 = _ground_pt(b, world_map, b.skill_pts[4], 2.5)
					b.spawn_beam(vfx, Vector3(da12.x, maxf(da12.y + 0.45, cage_y1 - 0.65), da12.z), Vector3(db12.x, maxf(db12.y + 0.45, cage_y1 + 0.65), db12.z), 1.0, 1.25 * pc, lapis, b.dmg(0.82))
					b.spawn_beam(vfx, Vector3(dc12.x, maxf(dc12.y + 0.45, cage_y1 + 0.65), dc12.z), Vector3(dd12.x, maxf(dd12.y + 0.45, cage_y1 - 0.65), dd12.z), 1.0, 1.25 * pc, lapis, b.dmg(0.82))
					b.emit_pull_push_3d(actions, ctr12, 18.0, 10.5, 1.15)
					var orig12: Vector3 = b.muzzle_3d(0.35)
					for f12 in range(6):
						var fvel12: Vector3 = _aim_fan_vel(b, orig12, focus_pos, lerpf(-0.58, 0.58, float(f12) / 5.0), 11.4, 0.85)
						b.fire_orb(actions, orig12, fvel12, b.dmg(0.84), gold if (f12 % 2 == 0) else lapis, 1.20, {"mode": "accel_lance", "accel": 25.0, "max_speed": 27.0}, 2.4)
					b.fire_wave(actions, orig12, _aim_fan_vel(b, orig12, focus_pos, -0.22, 14.5, 0.85), b.dmg(0.84), sand, 1.25, {"mode": "sine_slither", "freq": 8.5, "amp": 1.5, "phase": 0.0, "vertical": false}, 2.5)
					b.fire_wave(actions, orig12, _aim_fan_vel(b, orig12, focus_pos, 0.22, 14.5, 0.85), b.dmg(0.84), gold, 1.25, {"mode": "sine_slither", "freq": 8.5, "amp": 1.5, "phase": PI, "vertical": false}, 2.5)
					_sfx(audio, "boss_explode", 0.04, -2.5)
					b.state_timer = 0.26 * pc
			elif b.sub_stage == 1:
				b.state_timer -= delta
				b.emit_pull_push_3d(actions, ctr12, 18.0, 10.5, 1.15)
				b.skill_col = 8
				b.desired_scale = Vector3(1.24, 0.74, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.skill_pts[5] = b.pos3
					b.skill_floats[0] = 0.0
					b.skill_floats[1] = 0.46 * pc
					b.skill_floats[2] = clampf(maxf(3.5, b.target_alt(focus_pos, world_map) + 1.2), 3.5, 11.0)
					_sfx(audio, "jump", 0.06, -3.0)
			elif b.sub_stage == 2:
				var el12: float = float(b.skill_floats[0]) + delta
				var dur12: float = maxf(0.16, float(b.skill_floats[1]))
				b.skill_floats[0] = el12
				var u12: float = clampf(el12 / dur12, 0.0, 1.0)
				var sp12: Vector3 = b.skill_pts[5]
				b.pos3.x = lerpf(sp12.x, ctr12.x, u12)
				b.pos3.z = lerpf(sp12.z, ctr12.z, u12)
				b.air_height = sin(u12 * PI) * float(b.skill_floats[2])
				b.face_toward(_flat_dir(sp12, ctr12, d_p))
				b.skill_col = 9 if u12 < 0.6 else 10
				_trail(b, vfx, gold, 0.055, 0.28)
				if u12 >= 1.0:
					b.air_height = 0.0
					var slam_p12: Vector3 = b.muzzle_3d(0.20)
					b.emit_slam(actions, ctr12, 3.8, b.dmg(1.24), 1.65)
					b.emit_slam_3d(actions, slam_p12, 3.8, b.dmg(1.12))
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 2.9, 0.72 * pc, amber, b.dmg(0.95))
					_ring(vfx, ctr12, 15.0, gold, 13.5, false)
					b.fire_radial_3d(actions, slam_p12, focus_pos, 10, 13.8, b.dmg(0.84), lapis, 1.24, {"mode": "straight"}, 2.3, true, atan2(d_p.z, d_p.x))
					if vfx != null:
						vfx.add_trauma(0.82)
					_sfx(audio, "boss_explode", 0.04, -2.0)
					b.sub_stage = 3
					b.state_timer = 0.48 * pc
			else:
				b.state_timer -= delta
				b.custom_air_override = false
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()
