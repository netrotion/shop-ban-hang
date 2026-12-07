class_name BossSkillsE5E7
extends RefCounted

## Handcrafted 36-Skill Choreography Pack for Event Bosses E5, E6, and E7 (12 unique skills each):
##   - E5: boss_e5_seraphina_prism_empress   (Empress of Light Prismatic Ballet)
##   - E6: boss_e6_pumpkin_dreadlord_samhain (Headless Nightmare Cavalry)
##   - E7: boss_e7_omega_chronos_prime       (Floor 100 Chrono-Mecha Superboss)

const LABELS_E5: Array[String] = [
	"THÁNH KIẾM PHÙ KHÔNG",
	"CẦU VỒNG VĨNH CỬU",
	"VŨ ĐIỆU THÁI DƯƠNG",
	"ĐẠN KHÚC XẠ TRUY TÂM",
	"CÁNH BƯỚM LƯỚT ÁNH SÁNG",
	"LƯỠI KIẾM MẶT TRỜI XUYÊN PHÁ",
	"BỤI PHẤN CỰC QUANG",
	"GƯƠNG KÍNH MÀU PHẢN XẠ",
	"ĐÓA HOA ÁNH SÁNG NỞ",
	"DẢI LỤA THIÊN NỮ",
	"MƯA SAO CỰC QUANG",
	"BẢN GIAO HƯỞNG NỮ HOÀNG ÁNH SÁNG",
]

const LABELS_E6: Array[String] = [
	"THIẾT KỴ ÁC MỘNG XUNG KÍCH",
	"NÉM ĐẦU BÍ NGÔ NẢY LỬA",
	"LƯỠI HÁI THU HOẠCH LINH HỒN",
	"ĐÀN DƠI ĐÊM HỘI MA",
	"NGŨ GIÁC HẮC HỎA SAMHAIN",
	"LỒNG NGỰC CHIẾN MÃ PHUN LỬA",
	"BÍ NGÔ NỔ MẢNH CƯỜI RỢN",
	"LƯỠI HÁI BAY ĐOẠT HỒN",
	"ĐÈN LỒNG MA DẪN LỐI",
	"CÚ DẬM MÓNG GUỐC U MINH",
	"KỴ SĨ BÓNG ĐÊM TẬP KÍCH",
	"ĐÊM HỘI BÍ NGÔ ĐOẠT MỆNH",
]

const LABELS_E7: Array[String] = [
	"SÁU PHỄU BAY TỰ HÀNH",
	"SONG KIẾM PHA CAO TẦN",
	"ĐẠI PHÁO HẠT NHÂN THỜI KHÔNG",
	"NGƯNG ĐỌNG THỜI GIAN TUYỆT ĐỐI",
	"TÊN LỬA DẪN ĐƯỜNG VI MÔ",
	"XUNG KÍCH PHẢN LỰC SIÊU THANH",
	"LƯỚI LASER TỌA ĐỘ",
	"KIẾM KHÍ BOOMERANG QUANG TỬ",
	"PHÁO KÍCH QUỸ ĐẠO VỆ TINH",
	"BÁNH RĂNG GIA TỐC HẠT",
	"TRƯỜNG ĐIỆN TỪ PHẢN ĐẨY",
	"GIAO THỨC OMEGA-ZERO TẬN THẾ",
]

const RAINBOW_7: Array[Color] = [
	Color("#ff4d88"),
	Color("#ff9248"),
	Color("#ffe45e"),
	Color("#6eff8e"),
	Color("#4ef0ff"),
	Color("#6d7eff"),
	Color("#e666ff"),
]


static func get_all_labels(boss_id: String) -> Array[String]:
	var src: Array[String] = []
	match boss_id:
		"boss_e5_seraphina_prism_empress":
			src = LABELS_E5
		"boss_e6_pumpkin_dreadlord_samhain":
			src = LABELS_E6
		"boss_e7_omega_chronos_prime":
			src = LABELS_E7
		_:
			return []
	var out: Array[String] = []
	for lbl in src:
		out.append(lbl)
	return out


static func get_skill_label(boss_id: String, sk: int) -> String:
	var idx: int = clampi(sk, 1, 12) - 1
	var lbls: Array[String] = get_all_labels(boss_id)
	if idx >= 0 and idx < lbls.size():
		return lbls[idx]
	return "TUYỆT KỸ TINH GIỚI"


static func start_skill(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var bid: String = String(b.boss_id)
	match bid:
		"boss_e5_seraphina_prism_empress":
			_e5_start(b, sk, focus_pos, vfx, audio)
		"boss_e6_pumpkin_dreadlord_samhain":
			_e6_start(b, sk, focus_pos, vfx, audio)
		"boss_e7_omega_chronos_prime":
			_e7_start(b, sk, focus_pos, vfx, audio)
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
	match bid:
		"boss_e5_seraphina_prism_empress":
			_e5_step(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_e6_pumpkin_dreadlord_samhain":
			_e6_step(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_e7_omega_chronos_prime":
			_e7_step(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
		_:
			b.finish_skill()


# ==============================================================================
# SHARED MATH & CHOREOGRAPHY UTILITIES
# ==============================================================================

static func _sfx(audio: AudioManager, key: String, pvar: float = 0.08, vdb: float = -5.0) -> void:
	if audio != null:
		audio.play_sfx(key, pvar, vdb)


static func _pt(b: Variant, idx: int, fallback: Vector3) -> Vector3:
	if idx >= 0 and idx < b.skill_pts.size():
		return b.skill_pts[idx]
	return fallback


static func _flt(b: Variant, idx: int, fallback: float) -> float:
	if idx >= 0 and idx < b.skill_floats.size():
		return b.skill_floats[idx]
	return fallback


static func _flat_dir(from_p: Vector3, to_p: Vector3) -> Vector3:
	var d: Vector3 = Vector3(to_p.x - from_p.x, 0.0, to_p.z - from_p.z)
	if d.length_squared() > 0.0004:
		return d.normalized()
	return Vector3.FORWARD


static func _e5_col(b: Variant, idx: int) -> Color:
	var c: Color = RAINBOW_7[posmod(idx, RAINBOW_7.size())]
	if bool(b.daytime_enraged):
		return c.lerp(Color("#fff38a"), 0.58)
	return c


static func _e5_pace(b: Variant) -> float:
	var pc: float = float(b.pace())
	if bool(b.daytime_enraged):
		return pc * 0.88
	return pc


static func _target_center(focus_pos: Vector3) -> Vector3:
	return focus_pos + Vector3(0.0, 0.85, 0.0)


static func _desired_air_for(
	b: Variant,
	focus_pos: Vector3,
	base_air: float,
	world_map: World3DMap = null,
	min_air: float = 0.55,
	max_air: float = 7.4
) -> float:
	var alt: float = float(b.target_alt(focus_pos, world_map)) if world_map != null else maxf(0.0, focus_pos.y - float(b.pos3.y))
	var rel_y: float = maxf(alt, maxf(0.0, focus_pos.y - float(b.pos3.y)))
	return maxf(base_air, clampf(rel_y + 0.5, min_air, max_air))


static func _beam_through(
	b: Variant,
	vfx: VfxManager,
	from_p: Vector3,
	through_p: Vector3,
	length: float,
	width: float,
	duration: float,
	col: Color,
	dmg_val: int
) -> void:
	var diff: Vector3 = through_p - from_p
	var dir3: Vector3 = diff.normalized() if diff.length_squared() > 0.001 else Vector3.FORWARD
	b.spawn_beam(vfx, from_p, from_p + dir3 * length, width, duration, col, dmg_val)


static func _hover_orbit(
	b: Variant,
	focus_pos: Vector3,
	delta: float,
	target_dist: float,
	orbit_spd: float,
	target_air: float,
	world_map: World3DMap = null
) -> void:
	b.custom_air_override = true
	var alt: float = float(b.target_alt(focus_pos, world_map)) if world_map != null else maxf(0.0, focus_pos.y - float(b.pos3.y))
	var rel_y: float = maxf(alt, maxf(0.0, focus_pos.y - float(b.pos3.y)))
	var want_air: float = maxf(target_air, clampf(alt + 0.5, 1.4, 7.4)) if alt >= 1.25 else maxf(target_air, clampf(rel_y + 0.5, target_air, 7.4))
	b.air_height = lerpf(float(b.air_height), want_air, minf(1.0, delta * 7.5))
	var to_f: Vector3 = _flat_dir(b.pos3, focus_pos)
	var dist_now: float = Vector2(focus_pos.x - b.pos3.x, focus_pos.z - b.pos3.z).length()
	var perp: Vector3 = Vector3(-to_f.z, 0.0, to_f.x)
	var radial: float = clampf(dist_now - target_dist, -1.0, 1.0) * 5.2
	var want_v: Vector3 = to_f * radial + perp * orbit_spd
	b.vel3 = b.vel3.lerp(want_v, minf(1.0, delta * 6.0))
	b.pos3 = b.pos3 + b.vel3 * delta
	b.face_toward(to_f)


static func _glide_dash(
	b: Variant,
	dest: Vector3,
	speed: float,
	delta: float,
	vfx: VfxManager,
	trail_col: Color,
	trail_cd: float = 0.055,
	match_dest_air: bool = false
) -> bool:
	var cur_p: Vector3 = b.pos3
	if match_dest_air:
		var want_air: float = clampf(maxf(0.45, dest.y - cur_p.y), 0.45, 7.4)
		b.air_height = lerpf(float(b.air_height), want_air, minf(1.0, delta * 11.0))
	var diff: Vector3 = Vector3(dest.x - cur_p.x, 0.0, dest.z - cur_p.z)
	var rem: float = diff.length()
	var step_d: float = speed * delta
	var dir_n: Vector3 = diff / maxf(0.001, rem)
	b.face_toward(dir_n)
	if float(b.afterimage_cd) <= 0.0:
		b.afterimage_cd = trail_cd
		b.spawn_afterimage(vfx, trail_col, 0.30)
	if rem <= step_d + 0.35:
		b.pos3 = Vector3(dest.x, cur_p.y, dest.z)
		b.vel3 = Vector3.ZERO
		return true
	b.vel3 = dir_n * speed
	b.pos3 = cur_p + b.vel3 * delta
	return false


static func _spawn_halt_lance_wall(
	b: Variant,
	actions: Array[Dictionary],
	vfx: VfxManager,
	center_p: Vector3,
	count: int,
	ring_rad: float,
	snipe_spd: float,
	halt_at: float,
	fire_at: float,
	rainbow_mode: bool
) -> Array[Vector3]:
	var base_a: float = float(b.spiral_angle)
	var aim_end: Vector3 = _target_center(center_p)
	var elevs: Array[float] = [-1.45, 0.15, 1.85, -0.55, 1.15, 2.45]
	var floor_min_y: float = float(b.pos3.y) + 0.55
	var pts: Array[Vector3] = []
	for i in range(count):
		var a: float = base_a + float(i) * (TAU / float(count))
		var elev: float = elevs[i % elevs.size()]
		var pitch_rad: float = clampf(elev / maxf(2.0, ring_rad), -0.45, 0.55)
		var r_xz: float = ring_rad * cos(pitch_rad)
		var spawn_y: float = maxf(floor_min_y, aim_end.y + elev)
		var spawn_p: Vector3 = b.clamp_arena(
			Vector3(center_p.x + cos(a) * r_xz, spawn_y, center_p.z + sin(a) * r_xz),
			2.4
		)
		pts.append(spawn_p)
		var out_dir: Vector3 = Vector3(cos(a), elev * 0.22, sin(a)).normalized()
		var col: Color = _e5_col(b, i) if rainbow_mode else (Color("#38e4ff") if i % 2 == 0 else Color("#ff3b72"))
		b.spawn_beam(vfx, spawn_p, aim_end, 0.48, fire_at * 0.85, col, 0)
		b.fire_wave(
			actions,
			spawn_p,
			out_dir * 3.8,
			b.dmg(0.86),
			col,
			1.24,
			{
				"mode": "halt_and_snipe",
				"halt_at": halt_at,
				"fire_at": fire_at,
				"snipe_speed": snipe_spd,
			},
			2.8
		)
	return pts


# ==============================================================================
# BOSS E5: SERAPHINA — EMPRESS OF LIGHT BALLET (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _e5_start(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = _e5_pace(b)
	var col_p: Color = _e5_col(b, sk)
	b.custom_air_override = true
	b.skill_col = 8
	b.desired_scale = Vector3(0.92, 1.16, 1.0)
	var muz: Vector3 = b.muzzle_3d()
	var tgt_c: Vector3 = _target_center(focus_pos)
	match sk:
		1: # THÁNH KIẾM PHÙ KHÔNG
			b.state_timer = 0.36 * pc
			b.skill_pts.append(focus_pos)
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.4), col_p, 10, 5.4, true)
			_sfx(audio, "magic", 0.08, -5.0)
		2: # CẦU VỒNG VĨNH CỬU
			b.state_timer = 0.40 * pc
			b.spawn_sigil(vfx, null, b.pos3, 4.2, 0.44 * pc, Color("#ff6ed4"), 0, false)
			var f2: Vector3 = _flat_dir(b.pos3, focus_pos)
			var perp2: Vector3 = Vector3(-f2.z, 0.0, f2.x)
			var mir_l: Vector3 = b.clamp_arena(Vector3(focus_pos.x, focus_pos.y + 1.5, focus_pos.z) - perp2 * 6.5, 2.4)
			var mir_r: Vector3 = b.clamp_arena(Vector3(focus_pos.x, focus_pos.y + 1.5, focus_pos.z) + perp2 * 6.5, 2.4)
			b.skill_pts.append(mir_l)
			b.skill_pts.append(mir_r)
			_beam_through(b, vfx, muz, tgt_c, 17.5, 0.90, 0.40 * pc, Color("#ff6ed4"), 0)
			_beam_through(b, vfx, mir_l, tgt_c, 15.0, 0.72, 0.40 * pc, Color("#4ef0ff"), 0)
			_beam_through(b, vfx, mir_r, tgt_c, 15.0, 0.72, 0.40 * pc, Color("#ffe45e"), 0)
			_sfx(audio, "magic", 0.06, -4.0)
		3: # VŨ ĐIỆU THÁI DƯƠNG
			b.state_timer = 0.46 * pc
			var hdist3: float = maxf(2.0, Vector2(tgt_c.x - muz.x, tgt_c.z - muz.z).length())
			var cpitch3: float = clampf(atan2(tgt_c.y - muz.y, hdist3), -0.82, 0.82)
			for i in range(6):
				var ang: float = float(b.spiral_angle) + float(i) * (TAU / 6.0)
				var p_i: float = clampf(cpitch3 + (0.12 if i % 2 == 0 else -0.08), -0.90, 0.90)
				var cp_i: float = cos(p_i)
				var end3: Vector3 = muz + Vector3(cos(ang) * cp_i, sin(p_i), sin(ang) * cp_i) * 16.5
				b.spawn_beam(vfx, muz, end3, 1.15, 0.44 * pc, _e5_col(b, i * 2), 0)
			_sfx(audio, "magic", 0.05, -4.0)
		4: # ĐẠN KHÚC XẠ TRUY TÂM
			b.state_timer = 0.34 * pc
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.4), Color("#54ecff"), 10, 5.0, true)
			_sfx(audio, "magic", 0.10, -5.0)
		5: # CÁNH BƯỚM LƯỚT ÁNH SÁNG
			b.state_timer = 0.42 * pc
			var d_dir: Vector3 = _flat_dir(b.pos3, focus_pos)
			var end_d: Vector3 = b.clamp_arena(focus_pos + d_dir * 8.5, 3.0)
			b.skill_pts.append(b.pos3)
			b.skill_pts.append(end_d)
			if vfx != null:
				vfx.show_floor_dash_lane(b.pos3, end_d, 2.6, 0.44 * pc)
			b.spawn_beam(vfx, muz, _target_center(end_d), 1.45, 0.42 * pc, _e5_col(b, 0), 0)
			_sfx(audio, "boss_roar", 0.12, -6.0)
		6: # LƯỠI KIẾM MẶT TRỜI XUYÊN PHÁ
			b.state_timer = 0.34 * pc
			b.skill_floats.append(-0.55)
			b.skill_floats.append(1.25)
			b.skill_floats.append(0.25)
			var l_end: Vector3 = b.clamp_arena(muz + (tgt_c - muz).normalized() * 13.5, 2.8)
			b.skill_pts.append(focus_pos)
			b.spawn_beam(vfx, muz, l_end, 1.15, 0.34 * pc, Color("#ffe45e"), 0)
			_sfx(audio, "swing", 0.08, -4.0)
		7: # BỤI PHẤN CỰC QUANG
			b.state_timer = 0.36 * pc
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.4), Color("#6eff8e"), 12, 5.2, true)
			_sfx(audio, "magic", 0.12, -5.0)
		8: # GƯƠNG KÍNH MÀU PHẢN XẠ
			b.state_timer = 0.46 * pc
			var center8: Vector3 = focus_pos
			b.skill_pts.append(center8)
			for i in range(6):
				var ang8: float = float(b.spiral_angle) + float(i) * (TAU / 6.0)
				var elev8: float = 1.5 + (0.55 if i % 2 == 0 else -0.35)
				var vtx: Vector3 = b.clamp_arena(center8 + Vector3(cos(ang8) * 8.2, elev8, sin(ang8) * 8.2), 2.4)
				b.skill_pts.append(vtx)
				b.spawn_beam(vfx, vtx, tgt_c, 0.62, 0.46 * pc, _e5_col(b, i), 0)
			for i2 in range(6):
				var v_cur: Vector3 = b.skill_pts[i2 + 1]
				var v_nxt: Vector3 = b.skill_pts[((i2 + 1) % 6) + 1]
				b.spawn_beam(vfx, v_cur, v_nxt, 0.72, 0.46 * pc, _e5_col(b, i2), 0)
			_sfx(audio, "magic", 0.06, -4.0)
		9: # ĐÓA HOA ÁNH SÁNG NỞ
			b.state_timer = 0.38 * pc
			b.skill_pts.append(focus_pos)
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.5), Color("#e666ff"), 12, 6.0, true)
			_sfx(audio, "magic", 0.08, -5.0)
		10: # DẢI LỤA THIÊN NỮ
			b.state_timer = 0.36 * pc
			b.skill_pts.append(focus_pos)
			b.spawn_sigil(vfx, null, focus_pos, 3.2, 0.38 * pc, Color("#ffe45e"), 0, false)
			_beam_through(b, vfx, muz, tgt_c, 16.5, 0.85, 0.38 * pc, Color("#ffe45e"), 0)
			_sfx(audio, "swing", 0.10, -5.0)
		11: # MƯA SAO CỰC QUANG
			b.state_timer = 0.44 * pc
			b.skill_pts.append(focus_pos)
			for i in range(4):
				var a11: float = float(i) * (TAU / 4.0) + 0.4
				var sp11: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(a11) * 3.8, 0.0, sin(a11) * 3.8), 2.5)
				b.spawn_sigil(vfx, null, sp11, 2.1, 0.46 * pc, _e5_col(b, i * 2), 0, false)
			if b.is_target_airborne(focus_pos, null, 1.15):
				b.spawn_aerial_aoe(vfx, null, tgt_c, 2.8, 0.46 * pc, Color("#ffe45e"), 0)
			_sfx(audio, "magic", 0.05, -4.0)
		12: # BẢN GIAO HƯỞNG NỮ HOÀNG ÁNH SÁNG
			b.state_timer = 0.56 * pc
			b.guard_dmg_mult = 0.74
			b.skill_pts.append(focus_pos)
			if vfx != null:
				vfx.trigger_hitstop(42)
				vfx.add_trauma(0.65)
				vfx.spawn_transformation_vfx(b.pos3, Color("#ff6ed4"), Color("#54ecff"), 1.55)
				vfx.spawn_floating_text(b.muzzle_3d(2.0), "BẢN GIAO HƯỞNG CẦU VỒNG!", Color("#fff078"), 1.30)
			var hdist12: float = maxf(2.0, Vector2(tgt_c.x - muz.x, tgt_c.z - muz.z).length())
			var cpitch12: float = clampf(atan2(tgt_c.y - muz.y, hdist12), -0.82, 0.82)
			for i in range(6):
				var a12: float = float(b.spiral_angle) + float(i) * (TAU / 6.0)
				var p12: float = clampf(cpitch12 + (0.12 if i % 2 == 0 else -0.08), -0.90, 0.90)
				var cp12: float = cos(p12)
				b.spawn_beam(vfx, muz, muz + Vector3(cos(a12) * cp12, sin(p12), sin(a12) * cp12) * 16.5, 1.15, 0.52 * pc, _e5_col(b, i), 0)
			_sfx(audio, "boss_roar", 0.04, -2.0)


static func _e5_step(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var pc: float = _e5_pace(b)
	b.state_timer = float(b.state_timer) - delta
	b.step_cd = float(b.step_cd) - delta
	b.custom_air_override = true
	var tgt_c: Vector3 = _target_center(focus_pos)

	match sk:
		1: # THÁNH KIẾM PHÙ KHÔNG — Wall of 8 halt_and_snipe Ethereal Sun-Lances & multi-elevation prismatic bolts bracketing player
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 9.5, 3.6, 2.45, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.72 * pc
					var lock_xz: Vector3 = _pt(b, 0, focus_pos)
					var lock_c: Vector3 = Vector3(lock_xz.x, focus_pos.y, lock_xz.z)
					var lock_3d: Vector3 = _target_center(lock_c)
					var dir_f: Vector3 = _flat_dir(b.pos3, lock_c)
					var perp_f: Vector3 = Vector3(-dir_f.z, 0.0, dir_f.x)
					var layer_offs: Array[float] = [-1.25, -0.15, 0.95, 2.15]
					var min_floor_y: float = float(b.pos3.y) + 0.55
					for side in range(2):
						var s_sign: float = -1.0 if side == 0 else 1.0
						for row_i in range(4):
							var idx_c: int = side * 4 + row_i
							var fl_off: Vector3 = perp_f * (s_sign * 7.2) + dir_f * ((float(row_i) - 1.5) * 2.15)
							var sp_y: float = maxf(min_floor_y, lock_3d.y + layer_offs[row_i])
							var sp_pos: Vector3 = b.clamp_arena(Vector3(lock_c.x + fl_off.x, sp_y, lock_c.z + fl_off.z), 2.4)
							var lcol: Color = _e5_col(b, idx_c)
							b.spawn_beam(vfx, sp_pos, lock_3d, 0.48, 0.56 * pc, lcol, 0)
							b.fire_wave(
								actions,
								sp_pos,
								Vector3(perp_f.x * s_sign * 2.8, layer_offs[row_i] * 0.42, perp_f.z * s_sign * 2.8),
								b.dmg(0.88),
								lcol,
								1.25,
								{"mode": "halt_and_snipe", "halt_at": 0.16, "fire_at": 0.56 * pc, "snipe_speed": 26.0 if not bool(b.daytime_enraged) else 30.0},
								2.6
							)
					var muz1: Vector3 = b.muzzle_3d(0.2)
					for b_i in range(-1, 2):
						var bv1: Vector3 = b.aim_vel(muz1, focus_pos, 15.0, 0.85, float(b_i) * 0.16)
						b.fire_orb(actions, muz1, bv1, b.dmg(0.80), _e5_col(b, b_i + 2), 1.12, {"mode": "accel_lance", "accel": 12.0, "max_speed": 22.0}, 2.4)
					_sfx(audio, "swing", 0.08, -4.0)
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 9.5, -4.2, 2.3, world_map)
				b.skill_col = 10
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
					_sfx(audio, "magic", 0.10, -5.0)
			else:
				_hover_orbit(b, focus_pos, delta, 8.5, 2.5, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		2: # CẦU VỒNG VĨNH CỬU — 3D Inclined Prismatic Beams from Seraphina & suspended mirrors + 3D helix stars
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 7.5, 4.0, 2.75, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.92 * pc
					var ctr2: Vector3 = b.muzzle_3d()
					var base_y2: float = tgt_c.y
					for i in range(8):
						var a2: float = float(b.spiral_angle) + float(i) * (TAU / 8.0)
						var st_p: Vector3 = Vector3(ctr2.x + cos(a2) * 1.5, base_y2, ctr2.z + sin(a2) * 1.5)
						b.fire_wave(
							actions,
							st_p,
							Vector3(cos(a2), 0.0, sin(a2)) * 8.0,
							b.dmg(0.90),
							_e5_col(b, i),
							1.30,
							{
								"mode": "spiral_expand",
								"center": ctr2,
								"angle": a2,
								"radius": 1.55,
								"ang_vel": 3.25,
								"rad_vel": 2.95,
								"base_y": base_y2,
								"y_osc": 0.55,
								"climb_vel": 0.65 if i % 2 == 0 else -0.45,
							},
							3.5
						)
					_beam_through(b, vfx, ctr2, tgt_c, 18.0, 1.22, 0.44 * pc, _e5_col(b, 0), b.dmg(0.94))
					var f2_live: Vector3 = _flat_dir(b.pos3, focus_pos)
					var p2_live: Vector3 = Vector3(-f2_live.z, 0.0, f2_live.x)
					var mir_l2: Vector3 = _pt(b, 0, b.clamp_arena(Vector3(focus_pos.x, focus_pos.y + 1.5, focus_pos.z) - p2_live * 6.5, 2.4))
					var mir_r2: Vector3 = _pt(b, 1, b.clamp_arena(Vector3(focus_pos.x, focus_pos.y + 1.5, focus_pos.z) + p2_live * 6.5, 2.4))
					mir_l2.y = focus_pos.y + 1.5
					mir_r2.y = focus_pos.y + 1.5
					_beam_through(b, vfx, mir_l2, tgt_c, 15.5, 0.96, 0.44 * pc, _e5_col(b, 4), b.dmg(0.88))
					_beam_through(b, vfx, mir_r2, tgt_c, 15.5, 0.96, 0.44 * pc, _e5_col(b, 2), b.dmg(0.88))
					if int(b.phase) >= 2 or bool(b.daytime_enraged):
						for j in range(4):
							var aj: float = float(b.spiral_angle) + float(j) * (TAU / 4.0) + 0.39
							b.fire_orb(
								actions,
								Vector3(ctr2.x + cos(aj) * 1.3, base_y2, ctr2.z + sin(aj) * 1.3),
								Vector3(cos(aj), 0.0, sin(aj)) * 7.0,
								b.dmg(0.75),
								_e5_col(b, j + 3),
								1.08,
								{
									"mode": "spiral_expand",
									"center": ctr2,
									"angle": aj,
									"radius": 1.35,
									"ang_vel": -3.1,
									"rad_vel": 2.6,
									"base_y": base_y2,
									"y_osc": 0.42,
									"climb_vel": -0.38 if j % 2 == 0 else 0.48,
								},
								3.1
							)
					if vfx != null:
						vfx.spawn_shockwave_ring(b.pos3, 10.5, Color("#ff6ed4"), 12.0, true)
					_sfx(audio, "magic", 0.06, -3.0)
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 8.2, -5.2, 2.5, world_map)
				b.skill_col = 9 + (int(b.anim_time * 10.0) % 3)
				if float(b.afterimage_cd) <= 0.0:
					b.afterimage_cd = 0.14
					b.spawn_afterimage(vfx, _e5_col(b, int(b.anim_time * 8.0)), 0.28)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 7.5, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		3: # VŨ ĐIỆU THÁI DƯƠNG — 6 rotating 3D conical sunbeam spokes pitched toward player altitude
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 7.0, 2.8, 2.85, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.65 * pc
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 6.8, 2.2, 2.75, world_map)
				b.skill_col = 10
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 3:
					var beat: int = int(b.sub_step)
					b.sub_step = beat + 1
					b.step_cd = 0.50 * pc
					var orig_b: Vector3 = b.muzzle_3d()
					var hd3: float = maxf(2.0, Vector2(tgt_c.x - orig_b.x, tgt_c.z - orig_b.z).length())
					var base_p3: float = clampf(atan2(tgt_c.y - orig_b.y, hd3), -0.85, 0.85)
					var offset_a: float = float(b.spiral_angle) + float(beat) * (TAU / 18.0)
					for k in range(6):
						var ak: float = offset_a + float(k) * (TAU / 6.0)
						var pk: float = clampf(base_p3 + (0.14 if (k + beat) % 2 == 0 else -0.08), -0.92, 0.92)
						var cpk: float = cos(pk)
						var rdir3: Vector3 = Vector3(cos(ak) * cpk, sin(pk), sin(ak) * cpk)
						var beam_c: Color = Color("#ffe45e") if (k + beat) % 2 == 0 else Color("#ff5ee0")
						if bool(b.daytime_enraged):
							beam_c = beam_c.lerp(Color("#fff7a8"), 0.50)
						b.spawn_beam(vfx, orig_b, orig_b + rdir3 * 16.5, 1.42, 0.36 * pc, beam_c, b.dmg(0.95))
					if beat < 2:
						var next_a: float = float(b.spiral_angle) + float(beat + 1) * (TAU / 18.0)
						for n_k in range(6):
							var ank: float = next_a + float(n_k) * (TAU / 6.0)
							var pnk: float = clampf(base_p3 + (0.14 if (n_k + beat + 1) % 2 == 0 else -0.08), -0.92, 0.92)
							var cpnk: float = cos(pnk)
							b.spawn_beam(vfx, orig_b, orig_b + Vector3(cos(ank) * cpnk, sin(pnk), sin(ank) * cpnk) * 16.5, 0.90, 0.44 * pc, Color("#ffd8ff"), 0)
					if vfx != null:
						vfx.spawn_shockwave_ring(b.pos3, 12.0, Color("#ffe45e"), 14.0, true)
					_sfx(audio, "magic", 0.08, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 3:
					b.sub_stage = 2
					b.state_timer = 0.30 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 7.5, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		4: # ĐẠN KHÚC XẠ TRUY TÂM — Blossom of 10 multi-elevation 3D homing rainbow bolts bracketing player
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 9.0, 4.5, 2.15, world_map)
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 0.92, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.65 * pc
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 9.0, -4.5, 2.2, world_map)
				b.skill_col = 10
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 2:
					var wave_i: int = int(b.sub_step)
					b.sub_step = wave_i + 1
					b.step_cd = 0.28 * pc
					var orig4: Vector3 = b.muzzle_3d(0.25)
					var pitch_layers: Array[float] = [-0.22, -0.06, 0.14, -0.06, 0.26]
					for i in range(5):
						var spread: float = (float(i) - 2.0) * 0.42 + (0.14 if wave_i == 1 else -0.14)
						var aim_v4: Vector3 = b.aim_vel(orig4, focus_pos, 13.0, 0.85, pitch_layers[i] + (0.12 if wave_i == 0 else -0.08))
						var launch_v: Vector3 = aim_v4.rotated(Vector3.UP, spread)
						b.fire_orb(
							actions,
							orig4,
							launch_v,
							b.dmg(0.84),
							_e5_col(b, wave_i * 5 + i),
							1.18,
							{"mode": "homing", "delay": 0.16, "homing_dur": 1.90, "turn_rate": 3.5, "target_y": 0.88},
							2.9
						)
					_sfx(audio, "magic", 0.10, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 2:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.5, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		5: # CÁNH BƯỚM LƯỚT ÁNH SÁNG — Aerial fairy dash dynamically matching b.air_height to focus_pos.y
			if b.sub_stage == 0:
				var want5_a: float = clampf(maxf(0.55, focus_pos.y - float(b.pos3.y)), 0.55, 7.4)
				b.air_height = lerpf(float(b.air_height), want5_a, minf(1.0, delta * 9.0))
				b.skill_col = 8
				b.desired_scale = Vector3(1.18, 0.86, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.48 * pc
					_sfx(audio, "swing", 0.10, -3.0)
			elif b.sub_stage == 1:
				var dest5: Vector3 = _pt(b, 1, focus_pos)
				dest5.y = focus_pos.y
				var live_air5: float = clampf(maxf(0.55, focus_pos.y - float(b.pos3.y)), 0.55, 7.4)
				b.air_height = lerpf(float(b.air_height), live_air5, minf(1.0, delta * 12.0))
				b.skill_col = 11
				b.desired_scale = Vector3(1.22, 0.88, 1.0)
				var dash_dir5: Vector3 = _flat_dir(b.pos3, dest5)
				if float(b.step_cd) <= 0.0:
					b.step_cd = 0.085 * pc
					var perp5: Vector3 = Vector3(-dash_dir5.z, 0.0, dash_dir5.x)
					var spark_o: Vector3 = b.muzzle_3d()
					var c_idx: int = int(b.anim_time * 12.0)
					var aim_sp: Vector3 = b.aim_vel(spark_o, focus_pos, 11.2, 0.85)
					var vy_sp: float = aim_sp.y * 0.65
					b.fire_orb(actions, spark_o, Vector3(perp5.x * 10.5, vy_sp, perp5.z * 10.5), b.dmg(0.76), _e5_col(b, c_idx), 1.05, {"mode": "straight"}, 1.9)
					b.fire_orb(actions, spark_o, Vector3(-perp5.x * 10.5, vy_sp, -perp5.z * 10.5), b.dmg(0.76), _e5_col(b, c_idx + 3), 1.05, {"mode": "straight"}, 1.9)
					if vfx != null:
						vfx.spawn_dash_ring(spark_o, atan2(dash_dir5.x, dash_dir5.z), _e5_col(b, c_idx))
				var reached5: bool = _glide_dash(b, dest5, 36.0 if not bool(b.daytime_enraged) else 42.0, delta, vfx, _e5_col(b, int(b.anim_time * 14.0)), 0.045, true)
				if reached5 or float(b.state_timer) <= 0.0:
					if int(b.sub_step) == 0:
						b.sub_step = 1
						b.sub_stage = 2
						b.state_timer = 0.26 * pc
						var next_t: Vector3 = b.cycle_to_next_target(focus_pos)
						var ndir: Vector3 = _flat_dir(b.pos3, next_t)
						var nend: Vector3 = b.clamp_arena(next_t + ndir * 7.5, 3.0)
						b.skill_pts.clear()
						b.skill_pts.append(b.pos3)
						b.skill_pts.append(nend)
						if vfx != null:
							vfx.show_floor_dash_lane(b.pos3, nend, 2.5, 0.28 * pc)
						b.spawn_beam(vfx, b.muzzle_3d(), _target_center(nend), 1.4, 0.26 * pc, _e5_col(b, 4), 0)
					else:
						b.sub_stage = 3
						b.state_timer = 0.26 * pc
			elif b.sub_stage == 2:
				var want5_b: float = clampf(maxf(0.55, focus_pos.y - float(b.pos3.y)), 0.55, 7.4)
				b.air_height = lerpf(float(b.air_height), want5_b, minf(1.0, delta * 12.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, _pt(b, 1, focus_pos)))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.state_timer = 0.46 * pc
					_sfx(audio, "swing", 0.12, -3.0)
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		6: # LƯỠI KIẾM MẶT TRỜI XUYÊN PHÁ — 3-thrust starlight fencing with 3D Inclined Solar Beams slicing through player
			if b.sub_stage == 0:
				b.skill_col = 8
				var air6_0: float = _desired_air_for(b, focus_pos, 0.65, world_map, 0.55, 7.4)
				b.air_height = lerpf(float(b.air_height), air6_0, minf(1.0, delta * 9.0))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.state_timer = 0.36 * pc
					_sfx(audio, "swing", 0.08, -4.0)
			elif b.sub_stage == 1:
				var st_i: int = clampi(int(b.sub_step), 0, 2)
				var base_fly6: float = _desired_air_for(b, focus_pos, 0.85, world_map, 0.55, 7.4)
				var h_want: float = clampf(base_fly6 + _flt(b, st_i, 0.0), 0.55, 7.4)
				b.air_height = lerpf(float(b.air_height), h_want, minf(1.0, delta * 12.0))
				b.skill_col = 10
				b.desired_scale = Vector3(1.16, 0.90, 1.0)
				var t_dest: Vector3 = _pt(b, 0, focus_pos)
				t_dest.y = focus_pos.y
				if float(b.step_cd) <= 0.0:
					b.step_cd = 0.50
					var sword_c: Color = _e5_col(b, st_i * 2)
					var orig6: Vector3 = b.muzzle_3d(0.15)
					_beam_through(b, vfx, orig6, tgt_c, 15.0, 1.28, 0.26 * pc, sword_c, b.dmg(0.94))
					var base_v6: Vector3 = b.aim_vel(orig6, focus_pos, 20.5, 0.85)
					for k in range(-1, 2):
						var v6: Vector3 = base_v6.rotated(Vector3.UP, float(k) * 0.14)
						b.fire_wave(actions, orig6, v6, b.dmg(0.84), sword_c, 1.25, {"mode": "accel_lance", "accel": 18.0, "max_speed": 28.0}, 2.0)
				var hit_end: bool = _glide_dash(b, t_dest, 26.0, delta, vfx, _e5_col(b, st_i * 2), 0.06, true)
				if hit_end or float(b.state_timer) <= 0.0:
					if st_i < 2:
						b.sub_step = st_i + 1
						b.sub_stage = 2
						b.state_timer = 0.18 * pc
						var nxt_p: Vector3 = b.cycle_to_next_target(focus_pos)
						var nd: Vector3 = _flat_dir(b.pos3, nxt_p)
						var nxt_end: Vector3 = b.clamp_arena(nxt_p + nd * 4.5, 2.8)
						b.skill_pts.clear()
						b.skill_pts.append(nxt_end)
						b.spawn_beam(vfx, b.muzzle_3d(), _target_center(nxt_end), 1.05, 0.22 * pc, _e5_col(b, (st_i + 1) * 2), 0)
					else:
						b.sub_stage = 3
						b.state_timer = 0.28 * pc
			elif b.sub_stage == 2:
				b.skill_col = 8
				b.step_cd = 0.0
				b.face_toward(_flat_dir(b.pos3, _pt(b, 0, focus_pos)))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.34 * pc
					_sfx(audio, "swing", 0.10, -4.0)
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.4, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		7: # BỤI PHẤN CỰC QUANG — Sine-slither aurora scales across low, mid & high 3D elevations
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 9.2, 4.0, 2.45, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.96 * pc
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 9.2, -5.2, 2.45, world_map)
				b.skill_col = 9 + (int(b.anim_time * 12.0) % 2)
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 3:
					var alt_i: int = int(b.sub_step)
					b.sub_step = alt_i + 1
					b.step_cd = 0.30 * pc
					var alt_y_offs: Array[float] = [0.35, 0.85, 1.55]
					var orig7: Vector3 = b.muzzle_3d(0.2)
					var aim_v7: Vector3 = b.aim_vel(orig7, focus_pos, 11.5 + float(alt_i) * 0.9, alt_y_offs[alt_i])
					for k in range(5):
						var spr: float = (float(k) - 2.0) * 0.24
						var v_dir: Vector3 = aim_v7.rotated(Vector3.UP, spr)
						b.fire_orb(
							actions,
							orig7,
							v_dir,
							b.dmg(0.82),
							_e5_col(b, alt_i * 2 + k),
							1.12,
							{
								"mode": "sine_slither",
								"freq": 7.8 + float(alt_i) * 1.1,
								"amp": 1.30,
								"phase": float(k) * 0.85,
								"vertical": (k % 2 == 1),
							},
							2.6
						)
					_sfx(audio, "magic", 0.14, -5.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 3:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		8: # GƯƠNG KÍNH MÀU PHẢN XẠ — Suspended prism mirrors at focus_pos.y + 1.5 firing 3D inclined laser beams
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 9.5, 3.2, 2.6, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.72 * pc
					var ctr8_xz: Vector3 = _pt(b, 0, focus_pos)
					var ctr8_3d: Vector3 = Vector3(ctr8_xz.x, focus_pos.y + 0.85, ctr8_xz.z)
					for i in range(6):
						var elev8: float = 1.5 + (0.55 if i % 2 == 0 else -0.35)
						var v_pos: Vector3 = _pt(b, i + 1, ctr8_xz + Vector3(cos(float(i) * TAU / 6.0) * 8.0, elev8, sin(float(i) * TAU / 6.0) * 8.0))
						v_pos.y = focus_pos.y + elev8
						var nxt_elev: float = 1.5 + (0.55 if ((i + 1) % 6) % 2 == 0 else -0.35)
						var nxt_pos: Vector3 = _pt(b, ((i + 1) % 6) + 1, ctr8_xz)
						nxt_pos.y = focus_pos.y + nxt_elev
						var pcol8: Color = _e5_col(b, i)
						b.spawn_beam(vfx, v_pos, nxt_pos, 0.88, 0.44 * pc, pcol8, b.dmg(0.78))
						_beam_through(b, vfx, v_pos, tgt_c, 16.5, 0.94, 0.46 * pc, pcol8, b.dmg(0.88))
						var in_vel8: Vector3 = b.aim_vel(v_pos, focus_pos, 14.2, 0.85)
						b.fire_wave(
							actions,
							v_pos,
							in_vel8,
							b.dmg(0.88),
							pcol8,
							1.22,
							{"mode": "zigzag_bolt", "interval": 0.22, "angle": 0.76, "zig_sign": 1.0 if i % 2 == 0 else -1.0},
							2.6
						)
					_beam_through(b, vfx, b.muzzle_3d(), ctr8_3d, 18.0, 1.22, 0.46 * pc, Color("#fff38a"), b.dmg(0.92))
					_sfx(audio, "magic", 0.06, -3.0)
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 8.8, -3.5, 2.4, world_map)
				b.skill_col = 10
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		9: # ĐÓA HOA ÁNH SÁNG NỞ — 3D Volumetric Prismatic Sphere AoE + spherical 3D lotus clusters + 3D radial rainbow burst
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 8.2, 3.0, 3.1, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.78 * pc
					b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.4, 0.72 * pc, Color("#e666ff"), b.dmg(0.96))
					var lotus_c: Vector3 = Vector3(_pt(b, 0, focus_pos).x, focus_pos.y, _pt(b, 0, focus_pos).z)
					var orig9: Vector3 = b.muzzle_3d(0.45)
					for q in range(4):
						var qa: float = float(b.spiral_angle) + float(q) * (TAU / 4.0) + 0.35
						var tgt_q: Vector3 = b.clamp_arena(lotus_c + Vector3(cos(qa) * 5.2, 0.85, sin(qa) * 5.2), 2.8)
						var hv9: Vector3 = Vector3(tgt_q.x - orig9.x, (tgt_q.y - orig9.y) + 2.8, tgt_q.z - orig9.z) * 1.35
						b.fire_orb(
							actions,
							orig9,
							hv9,
							b.dmg(0.86),
							_e5_col(b, q * 2),
							1.42,
							{
								"mode": "split_cluster",
								"split_at": 0.58 * pc,
								"grav": 5.4,
								"count": 7,
								"child_speed": 12.6,
								"spherical_3d": true,
								"child_kin": {"mode": "accel_lance", "accel": 12.0, "max_speed": 20.5, "lifetime": 1.7},
							},
							2.2
						)
					b.fire_radial_3d(actions, orig9, focus_pos, 10, 13.8, b.dmg(0.84), _e5_col(b, 3), 1.18, {"mode": "accel_lance", "accel": 12.0, "max_speed": 21.0}, 2.4, true, float(b.spiral_angle))
					_sfx(audio, "boss_explode", 0.14, -5.0)
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 8.2, -3.2, 2.7, world_map)
				b.skill_col = 10
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 7.8, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		10: # DẢI LỤA THIÊN NỮ — 3D diagonal pendulum_arc figure-8 ribbons + inclined 3D ribbon laser beams
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 7.6, 3.0, 2.0, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.08 * pc
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 7.2, 2.4, 1.9, world_map)
				b.skill_col = 9 + (int(b.anim_time * 10.0) % 2)
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 4:
					var r_step: int = int(b.sub_step)
					b.sub_step = r_step + 1
					b.step_cd = 0.25 * pc
					var piv_c: Vector3 = _pt(b, 0, focus_pos)
					var axis_d: Vector3 = _flat_dir(b.pos3, piv_c)
					var side_d: Vector3 = Vector3(-axis_d.z, 0.0, axis_d.x)
					var piv_l: Vector3 = piv_c - side_d * 3.8
					var piv_r: Vector3 = piv_c + side_d * 3.8
					var base_a10: float = atan2(axis_d.z, axis_d.x) + float(r_step) * 0.28
					var by10: float = tgt_c.y
					var y_lo: float = maxf(float(b.pos3.y) + 0.55, by10 - 0.85)
					var y_hi: float = by10 + 1.85
					b.fire_wave(
						actions,
						Vector3(piv_l.x + cos(base_a10) * 4.6, y_lo, piv_l.z + sin(base_a10) * 4.6),
						side_d * 10.0,
						b.dmg(0.84),
						Color("#ffe45e"),
						1.28,
						{"mode": "pendulum_arc", "pivot": piv_l, "a0": base_a10, "a1": base_a10 + PI * 1.45, "radius": 4.6, "dur": 0.72 * pc, "base_y": y_lo, "y1": y_hi},
						1.2
					)
					b.fire_wave(
						actions,
						Vector3(piv_r.x + cos(base_a10 + PI) * 4.6, y_hi, piv_r.z + sin(base_a10 + PI) * 4.6),
						-side_d * 10.0,
						b.dmg(0.84),
						Color("#ff6ed4"),
						1.28,
						{"mode": "pendulum_arc", "pivot": piv_r, "a0": base_a10 + PI, "a1": base_a10 - PI * 0.45, "radius": 4.6, "dur": 0.72 * pc, "base_y": y_hi, "y1": y_lo},
						1.2
					)
					if r_step % 2 == 0:
						_beam_through(b, vfx, b.muzzle_3d(), tgt_c, 17.5, 1.05, 0.34 * pc, Color("#ffe45e") if r_step == 0 else Color("#ff6ed4"), b.dmg(0.88))
					_sfx(audio, "swing", 0.12, -5.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 4:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 7.6, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		11: # MƯA SAO CỰC QUANG — 12 diagonal 7-color 3D rain_plunge prismatic lances + aerial star bursts
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 8.8, 3.0, 3.7, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.05 * pc
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 8.8, -3.4, 3.6, world_map)
				b.skill_col = 10
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 3:
					var v_idx: int = int(b.sub_step)
					b.sub_step = v_idx + 1
					b.step_cd = 0.32 * pc
					var center11: Vector3 = focus_pos.lerp(_pt(b, 0, focus_pos), 0.25)
					center11.y = focus_pos.y
					for j in range(4):
						var col11: Color = _e5_col(b, v_idx * 4 + j)
						var off_a: float = float(j) * (TAU / 4.0) + float(v_idx) * 0.52
						var hit_spot: Vector3 = b.clamp_arena(center11 + Vector3(cos(off_a) * (1.2 + float(j) * 1.4), 0.0, sin(off_a) * (1.2 + float(j) * 1.4)), 2.5)
						var sky_orig: Vector3 = hit_spot + Vector3(-3.6, 11.2, -2.2)
						b.spawn_beam(vfx, sky_orig, _target_center(hit_spot), 0.68, 0.36 * pc, col11, 0)
						b.fire_wave(
							actions,
							sky_orig,
							Vector3(3.8, -9.2, 2.3),
							b.dmg(0.86),
							col11,
							1.28,
							{"mode": "rain_plunge", "grav": 14.5, "splash_count": 3, "splash_speed": 10.5, "spherical_3d": true},
							2.2
						)
					if b.is_target_airborne(focus_pos, world_map, 1.2):
						b.spawn_aerial_aoe(vfx, world_map, tgt_c, 2.8, 0.44 * pc, _e5_col(b, v_idx * 2), b.dmg(0.86))
					_sfx(audio, "magic", 0.09, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 3:
					b.sub_stage = 2
					b.state_timer = 0.30 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		12: # BẢN GIAO HƯỞNG NỮ HOÀNG ÁNH SÁNG — Ultimate: 3D Volumetric Prismatic Spheres + Rainbow Bursts + 3D Sun Dance + 12 Ethereal Lances
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 7.2, 3.2, 3.6, world_map)
				b.skill_col = 8
				b.desired_scale = Vector3(1.10, 1.12, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.05 * pc
					var ctr12: Vector3 = b.muzzle_3d()
					var by12: float = tgt_c.y
					for i in range(8):
						var a12: float = float(b.spiral_angle) + float(i) * (TAU / 8.0)
						b.fire_wave(
							actions,
							Vector3(ctr12.x + cos(a12) * 1.6, by12, ctr12.z + sin(a12) * 1.6),
							Vector3(cos(a12), 0.0, sin(a12)) * 8.2,
							b.dmg(0.92),
							_e5_col(b, i),
							1.32,
							{"mode": "spiral_expand", "center": ctr12, "angle": a12, "radius": 1.6, "ang_vel": 3.5, "rad_vel": 3.0, "base_y": by12, "y_osc": 0.45, "climb_vel": 0.55 if i % 2 == 0 else -0.35},
							3.4
						)
					b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.6, 0.78 * pc, Color("#ff6ed4"), b.dmg(0.98))
					b.fire_radial_3d(actions, ctr12, focus_pos, 12, 14.5, b.dmg(0.88), _e5_col(b, 1), 1.22, {"mode": "accel_lance", "accel": 14.0, "max_speed": 22.0}, 2.4, true, float(b.spiral_angle))
					_sfx(audio, "boss_roar", 0.04, -2.0)
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 7.2, -3.6, 3.4, world_map)
				b.skill_col = 10
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 2:
					var sd_b: int = int(b.sub_step)
					b.sub_step = sd_b + 1
					b.step_cd = 0.46 * pc
					var orig_sd: Vector3 = b.muzzle_3d()
					var hd12: float = maxf(2.0, Vector2(tgt_c.x - orig_sd.x, tgt_c.z - orig_sd.z).length())
					var base_p12: float = clampf(atan2(tgt_c.y - orig_sd.y, hd12), -0.85, 0.85)
					var base_sd: float = float(b.spiral_angle) + float(sd_b) * (TAU / 12.0)
					for k in range(6):
						var ak12: float = base_sd + float(k) * (TAU / 6.0)
						var pk12: float = clampf(base_p12 + (0.14 if (k + sd_b) % 2 == 0 else -0.08), -0.92, 0.92)
						var cpk12: float = cos(pk12)
						b.spawn_beam(vfx, orig_sd, orig_sd + Vector3(cos(ak12) * cpk12, sin(pk12), sin(ak12) * cpk12) * 17.5, 1.48, 0.38 * pc, _e5_col(b, k + sd_b), b.dmg(0.96))
					if sd_b == 1:
						b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.2, 0.64 * pc, Color("#4ef0ff"), b.dmg(0.96))
					if vfx != null:
						vfx.spawn_shockwave_ring(b.pos3, 13.0, Color("#fff078"), 14.0, true)
					_sfx(audio, "magic", 0.06, -3.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.90 * pc
					_spawn_halt_lance_wall(b, actions, vfx, focus_pos, 12, 8.8, 27.0, 0.16, 0.62 * pc, true)
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 10, 15.0, b.dmg(0.86), Color("#fff078"), 1.20, {"mode": "straight"}, 2.4, true, float(b.spiral_angle) + 0.31)
					_sfx(audio, "swing", 0.08, -3.0)
			elif b.sub_stage == 2:
				_hover_orbit(b, focus_pos, delta, 8.5, 4.0, 2.6, world_map)
				b.skill_col = 11
				if float(b.afterimage_cd) <= 0.0:
					b.afterimage_cd = 0.12
					b.spawn_afterimage(vfx, _e5_col(b, int(b.anim_time * 12.0)), 0.30)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.34 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()


# ==============================================================================
# BOSS E6: SAMHAIN — HEADLESS NIGHTMARE CAVALRY (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _e6_start(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = float(b.pace())
	b.custom_air_override = true
	b.skill_col = 8
	b.desired_scale = Vector3(0.94, 1.14, 1.0)
	var muz: Vector3 = b.muzzle_3d()
	var tgt_c: Vector3 = _target_center(focus_pos)
	match sk:
		1: # THIẾT KỴ ÁC MỘNG XUNG KÍCH
			b.state_timer = 0.38 * pc
			var d1: Vector3 = _flat_dir(b.pos3, focus_pos)
			var end1: Vector3 = b.clamp_arena(focus_pos + d1 * 7.5, 3.0)
			b.skill_pts.append(end1)
			if vfx != null:
				vfx.show_floor_dash_lane(b.pos3, end1, 2.7, 0.40 * pc)
			if b.is_target_airborne(focus_pos, null, 1.4):
				b.spawn_beam(vfx, muz, _target_center(end1), 1.35, 0.40 * pc, Color("#4cff88"), 0)
			_sfx(audio, "boss_roar", 0.08, -3.0)
		2: # NÉM ĐẦU BÍ NGÔ NẢY LỬA
			b.state_timer = 0.36 * pc
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.4), Color("#ff8828"), 10, 4.8, true)
			_sfx(audio, "magic", 0.08, -5.0)
		3: # LƯỠI HÁI THU HOẠCH LINH HỒN
			b.state_timer = 0.42 * pc
			var app3: Vector3 = b.clamp_arena(focus_pos - _flat_dir(b.pos3, focus_pos) * 3.8, 2.8)
			b.skill_pts.append(app3)
			b.spawn_sigil(vfx, null, focus_pos, 5.2, 0.44 * pc, Color("#4cff88"), 0, false)
			if b.is_target_airborne(focus_pos, null, 1.3):
				b.spawn_aerial_aoe(vfx, null, tgt_c, 3.2, 0.44 * pc, Color("#4cff88"), 0)
			_sfx(audio, "swing", 0.06, -4.0)
		4: # ĐÀN DƠI ĐÊM HỘI MA
			b.state_timer = 0.34 * pc
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.3), Color("#4cff88"), 10, 5.0, true)
			_sfx(audio, "boss_roar", 0.14, -6.0)
		5: # NGŨ GIÁC HẮC HỎA SAMHAIN
			b.state_timer = 0.44 * pc
			var p_ctr: Vector3 = focus_pos
			b.skill_pts.append(p_ctr)
			var verts5: Array[Vector3] = []
			for i in range(5):
				var a5: float = float(b.spiral_angle) + float(i) * (TAU / 5.0)
				var vp: Vector3 = b.clamp_arena(p_ctr + Vector3(cos(a5) * 6.4, 0.0, sin(a5) * 6.4), 2.6)
				verts5.append(vp)
				b.skill_pts.append(vp)
			for i in range(5):
				b.spawn_beam(vfx, verts5[i] + Vector3(0.0, 0.45, 0.0), verts5[(i + 2) % 5] + Vector3(0.0, 0.45, 0.0), 0.85, 0.92 * pc, Color("#ff8828"), 0)
			if b.is_target_airborne(focus_pos, null, 1.2):
				b.spawn_aerial_aoe(vfx, null, tgt_c, 3.2, 0.50 * pc, Color("#ff8828"), 0)
			_sfx(audio, "boss_roar", 0.04, -2.0)
		6: # LỒNG NGỰC CHIẾN MÃ PHUN LỬA
			b.state_timer = 0.40 * pc
			var orig6_s: Vector3 = b.muzzle_3d(0.15)
			var base_v6: Vector3 = b.aim_vel(orig6_s, focus_pos, 12.5, 0.85)
			for s in [-1.0, 1.0]:
				var sd6_v: Vector3 = base_v6.rotated(Vector3.UP, s * 0.95)
				b.spawn_beam(vfx, orig6_s, orig6_s + sd6_v, 1.25, 0.38 * pc, Color("#4cff88"), 0)
			_sfx(audio, "boss_roar", 0.10, -4.0)
		7: # BÍ NGÔ NỔ MẢNH CƯỜI RỢN
			b.state_timer = 0.36 * pc
			b.skill_pts.append(focus_pos)
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.45), Color("#ff8828"), 12, 5.5, true)
			_sfx(audio, "magic", 0.08, -4.0)
		8: # LƯỠI HÁI BAY ĐOẠT HỒN
			b.state_timer = 0.34 * pc
			var d8: Vector3 = _flat_dir(b.pos3, focus_pos)
			var dest8: Vector3 = b.clamp_arena(focus_pos + d8 * 6.8, 3.0)
			b.skill_pts.append(b.pos3)
			b.skill_pts.append(dest8)
			if vfx != null:
				vfx.show_floor_dash_lane(b.pos3, dest8, 2.2, 0.36 * pc)
			b.spawn_beam(vfx, muz, _target_center(dest8), 1.15, 0.36 * pc, Color("#4cff88"), 0)
			_sfx(audio, "swing", 0.08, -4.0)
		9: # ĐÈN LỒNG MA DẪN LỐI
			b.state_timer = 0.38 * pc
			b.skill_pts.append(focus_pos)
			var d9: Vector3 = _flat_dir(b.pos3, focus_pos)
			var p9: Vector3 = Vector3(-d9.z, 0.0, d9.x)
			for s in [-1.0, 1.0]:
				var c_start: Vector3 = tgt_c + p9 * (s * 3.4) - d9 * 4.5
				var c_end: Vector3 = tgt_c + p9 * (s * 3.4) + d9 * 4.5
				b.spawn_beam(vfx, c_start, c_end, 0.72, 0.42 * pc, Color("#ff8828"), 0)
			_sfx(audio, "magic", 0.08, -5.0)
		10: # CÚ DẬM MÓNG GUỐC U MINH
			b.state_timer = 0.46 * pc
			b.spawn_sigil(vfx, null, b.pos3, 6.4, 0.46 * pc, Color("#4cff88"), 0, false)
			_sfx(audio, "boss_roar", 0.06, -3.0)
		11: # KỴ SĨ BÓNG ĐÊM TẬP KÍCH
			b.state_timer = 0.42 * pc
			var air11: float = clampf(maxf(0.45, focus_pos.y - float(b.pos3.y)), 0.45, 7.2)
			b.air_height = air11
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.2), Color("#ff8828"), 14, 6.2, true)
			var rim1_a: float = float(b.spiral_angle) + 0.78
			var rim1_p: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(rim1_a) * 11.5, 0.0, sin(rim1_a) * 11.5), 3.0)
			var rim1_end: Vector3 = b.clamp_arena(focus_pos - Vector3(cos(rim1_a) * 11.5, 0.0, sin(rim1_a) * 11.5), 3.0)
			var rim2_a: float = rim1_a + PI * 0.5
			var rim2_p: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(rim2_a) * 11.5, 0.0, sin(rim2_a) * 11.5), 3.0)
			var rim2_end: Vector3 = b.clamp_arena(focus_pos - Vector3(cos(rim2_a) * 11.5, 0.0, sin(rim2_a) * 11.5), 3.0)
			var cur_pos11: Vector3 = b.pos3
			b.pos3 = Vector3(rim1_p.x, cur_pos11.y, rim1_p.z)
			b.skill_pts.append(rim1_end)
			b.skill_pts.append(rim2_p)
			b.skill_pts.append(rim2_end)
			b.spawn_beam(vfx, _target_center(rim1_p), _target_center(rim1_end), 1.65, 0.48 * pc, Color("#ff8828"), 0)
			b.spawn_beam(vfx, _target_center(rim2_p), _target_center(rim2_end), 1.65, 0.85 * pc, Color("#4cff88"), 0)
			_sfx(audio, "jump", 0.08, -4.0)
		12: # ĐÊM HỘI BÍ NGÔ ĐOẠT MỆNH
			b.state_timer = 0.52 * pc
			b.guard_dmg_mult = 0.76
			b.skill_pts.append(focus_pos)
			if vfx != null:
				vfx.trigger_hitstop(42)
				vfx.add_trauma(0.68)
				vfx.spawn_transformation_vfx(b.pos3, Color("#4cff88"), Color("#ff8828"), 1.60)
				vfx.spawn_floating_text(b.muzzle_3d(1.8), "ĐÊM HỘI BÍ NGÔ ĐOẠT MỆNH!", Color("#ff8828"), 1.32)
			_sfx(audio, "boss_roar", 0.03, -2.0)


static func _e6_step(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var pc: float = float(b.pace())
	b.state_timer = float(b.state_timer) - delta
	b.step_cd = float(b.step_cd) - delta
	b.custom_air_override = true
	var tgt_c: Vector3 = _target_center(focus_pos)

	match sk:
		1: # THIẾT KỴ ÁC MỘNG XUNG KÍCH — 3 blazing emerald-fire cavalry passes leaving 3D lingering_mine hoof-flames
			if b.sub_stage == 0:
				var want1_a: float = _desired_air_for(b, focus_pos, 1.15, world_map, 1.15, 5.2)
				b.air_height = lerpf(float(b.air_height), want1_a, minf(1.0, delta * 9.0))
				b.skill_col = 8
				b.desired_scale = Vector3(0.90, 1.18, 1.0)
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.52 * pc
					_sfx(audio, "swing", 0.08, -3.0)
			elif b.sub_stage == 1:
				var air1_pass: float = clampf(maxf(0.22, focus_pos.y - float(b.pos3.y)), 0.22, 5.2) if b.is_target_airborne(focus_pos, world_map, 1.35) else 0.22
				b.air_height = lerpf(float(b.air_height), air1_pass, minf(1.0, delta * 14.0))
				b.skill_col = 11
				b.desired_scale = Vector3(1.18, 0.90, 1.0)
				var dest1: Vector3 = _pt(b, 0, focus_pos)
				dest1.y = focus_pos.y
				if float(b.step_cd) <= 0.0:
					b.step_cd = 0.14 * pc
					var hoof_p: Vector3 = b.muzzle_3d(-0.6)
					b.fire_orb(
						actions,
						hoof_p,
						Vector3(0.0, 0.2, 0.0),
						b.dmg(0.80),
						Color("#4cff88"),
						1.18,
						{"mode": "lingering_mine", "rise_speed": 0.22, "burst_count": 4, "burst_speed": 10.2, "spherical_3d": true},
						1.75
					)
				var arrived1: bool = _glide_dash(b, dest1, 26.5, delta, vfx, Color("#4cff88"), 0.06, b.is_target_airborne(focus_pos, world_map, 1.35))
				if arrived1 or float(b.state_timer) <= 0.0:
					if int(b.sub_step) < 2:
						b.sub_step = int(b.sub_step) + 1
						b.sub_stage = 2
						b.state_timer = 0.24 * pc
						var nt1: Vector3 = b.cycle_to_next_target(focus_pos)
						var nd1: Vector3 = _flat_dir(b.pos3, nt1)
						var ne1: Vector3 = b.clamp_arena(nt1 + nd1 * 7.2, 3.0)
						b.skill_pts.clear()
						b.skill_pts.append(ne1)
						if vfx != null:
							vfx.show_floor_dash_lane(b.pos3, ne1, 2.6, 0.28 * pc)
						if b.is_target_airborne(focus_pos, world_map, 1.35):
							b.spawn_beam(vfx, b.muzzle_3d(), _target_center(ne1), 1.35, 0.26 * pc, Color("#4cff88"), 0)
					else:
						b.sub_stage = 3
						b.state_timer = 0.28 * pc
			elif b.sub_stage == 2:
				var want1_b: float = _desired_air_for(b, focus_pos, 0.65, world_map, 0.65, 5.2)
				b.air_height = lerpf(float(b.air_height), want1_b, minf(1.0, delta * 10.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, _pt(b, 0, focus_pos)))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.state_timer = 0.50 * pc
					_sfx(audio, "swing", 0.10, -3.0)
			else:
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 10.0))
				b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		2: # NÉM ĐẦU BÍ NGÔ NẢY LỬA — 6 gravity_bounce Jack-o'-Lantern bombs with spherical 3D air-splashes
			if b.sub_stage == 0:
				var air2_0: float = _desired_air_for(b, focus_pos, 0.55, world_map, 0.55, 4.4)
				b.air_height = lerpf(float(b.air_height), air2_0, minf(1.0, delta * 10.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.78 * pc
			elif b.sub_stage == 1:
				var air2_1: float = _desired_air_for(b, focus_pos, 0.15, world_map, 0.15, 4.2)
				b.air_height = lerpf(float(b.air_height), air2_1, minf(1.0, delta * 10.0))
				b.skill_col = 10
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 2:
					var vol2: int = int(b.sub_step)
					b.sub_step = vol2 + 1
					b.step_cd = 0.34 * pc
					var d2: Vector3 = _flat_dir(b.pos3, focus_pos)
					var orig2: Vector3 = b.muzzle_3d(0.4)
					var vy_boost2: float = clampf((tgt_c.y - orig2.y) * 1.45 + 9.2, 8.8, 16.5)
					for j in range(3):
						var ang2: float = (float(j) - 1.0) * 0.34 + (0.12 if vol2 == 1 else -0.12)
						var vd2: Vector3 = d2.rotated(Vector3.UP, ang2) * (9.2 + float(vol2) * 1.4)
						b.fire_orb(
							actions,
							orig2,
							Vector3(vd2.x, vy_boost2 + float(j % 2) * 1.6, vd2.z),
							b.dmg(0.90),
							Color("#ff8828") if j % 2 == 0 else Color("#4cff88"),
							1.38,
							{"mode": "gravity_bounce", "grav": 22.0, "bounces": 3, "restitution": 0.78, "splash_count": 4, "splash_speed": 10.8, "spherical_3d": true},
							3.8
						)
					_sfx(audio, "magic", 0.10, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 2:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 10.0))
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		3: # LƯỠI HÁI THU HOẠCH LINH HỒN — Aerial curve gallop + huge diagonal 3D pendulum_arc Soul-Reaper scythe
			if b.sub_stage == 0:
				var air3_0: float = _desired_air_for(b, focus_pos, 0.20, world_map, 0.20, 5.2)
				b.air_height = lerpf(float(b.air_height), air3_0, minf(1.0, delta * 9.0))
				b.skill_col = 6
				var app_p: Vector3 = _pt(b, 0, focus_pos)
				app_p.y = focus_pos.y
				var _done3: bool = _glide_dash(b, app_p, 19.5, delta, vfx, Color("#4cff88"), 0.09, true)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.76 * pc
					var d3: Vector3 = _flat_dir(b.pos3, focus_pos)
					var a0_3: float = atan2(d3.z, d3.x) - PI * 0.65
					var a1_3: float = a0_3 + PI * 1.50
					var piv3: Vector3 = b.muzzle_3d()
					var by3: float = tgt_c.y
					var y0_3: float = maxf(float(b.pos3.y) + 0.45, by3 - 0.55)
					var y1_3: float = by3 + 1.35
					for r_i in range(3):
						var rad3: float = 3.2 + float(r_i) * 1.8
						b.fire_wave(
							actions,
							Vector3(piv3.x + cos(a0_3) * rad3, y0_3, piv3.z + sin(a0_3) * rad3),
							Vector3(-sin(a0_3), 0.0, cos(a0_3)) * 12.0,
							b.dmg(0.95),
							Color("#4cff88") if r_i != 1 else Color("#ff8828"),
							1.42,
							{"mode": "pendulum_arc", "pivot": piv3, "a0": a0_3, "a1": a1_3, "radius": rad3, "dur": 0.70 * pc, "base_y": y0_3, "y1": y1_3},
							1.1
						)
					b.emit_slam_3d(actions, piv3, 4.8, b.dmg(0.92))
					if vfx != null:
						vfx.spawn_shockwave_ring(b.pos3, 7.2, Color("#4cff88"), 13.0, true)
					_sfx(audio, "swing", 0.06, -2.0)
			elif b.sub_stage == 1:
				var air3_1: float = _desired_air_for(b, focus_pos, 0.15, world_map, 0.15, 5.2)
				b.air_height = lerpf(float(b.air_height), air3_1, minf(1.0, delta * 9.0))
				b.skill_col = 11
				b.desired_scale = Vector3(1.18, 0.88, 1.0)
				var to_f3: Vector3 = _flat_dir(b.pos3, focus_pos)
				var curve_v: Vector3 = Vector3(-to_f3.z, 0.0, to_f3.x) * 8.5 + to_f3 * 3.0
				b.vel3 = b.vel3.lerp(curve_v, minf(1.0, delta * 8.0))
				b.pos3 = b.pos3 + b.vel3 * delta
				b.face_toward(to_f3)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 10.0))
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		4: # ĐÀN DƠI ĐÊM HỘI MA — Screeching flock pitched in 3D from b.muzzle_3d() toward focus_pos.y + 0.85
			if b.sub_stage == 0:
				var air4_0: float = _desired_air_for(b, focus_pos, 0.90, world_map, 0.70, 5.4)
				b.air_height = lerpf(float(b.air_height), air4_0, minf(1.0, delta * 8.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.82 * pc
			elif b.sub_stage == 1:
				var air4_1: float = _desired_air_for(b, focus_pos, 0.55, world_map, 0.55, 5.4)
				b.air_height = lerpf(float(b.air_height), air4_1, minf(1.0, delta * 8.0))
				b.skill_col = 10
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 2:
					var w4: int = int(b.sub_step)
					b.sub_step = w4 + 1
					b.step_cd = 0.36 * pc
					var orig4: Vector3 = b.muzzle_3d(0.25)
					var aim4: Vector3 = b.aim_vel(orig4, focus_pos, 13.0, 0.85)
					for k in range(5):
						var spr4: float = (float(k) - 2.0) * 0.28
						var vel4: Vector3 = aim4.rotated(Vector3.UP, spr4)
						if (k + w4) % 2 == 0:
							b.fire_orb(
								actions,
								orig4,
								vel4,
								b.dmg(0.82),
								Color("#4cff88"),
								1.15,
								{"mode": "sine_slither", "freq": 9.2, "amp": 1.40, "phase": float(k) * 0.9, "vertical": (k % 2 == 1)},
								2.6
							)
						else:
							b.fire_orb(
								actions,
								orig4,
								vel4 * 0.92 + Vector3(0.0, 1.8, 0.0),
								b.dmg(0.84),
								Color("#ff8828"),
								1.18,
								{"mode": "homing", "delay": 0.16, "homing_dur": 1.75, "turn_rate": 3.2, "target_y": 0.85},
								2.8
							)
					_sfx(audio, "magic", 0.14, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 2:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 10.0))
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		5: # NGŨ GIÁC HẮC HỎA SAMHAIN — 9.4m towering hellfire pillars + mid-air hellfire pumpkin detonation
			if b.sub_stage == 0:
				var air5_0: float = _desired_air_for(b, focus_pos, 1.45, world_map, 1.45, 5.2)
				b.air_height = lerpf(float(b.air_height), air5_0, minf(1.0, delta * 8.0))
				b.skill_col = 8
				b.desired_scale = Vector3(0.90, 1.22, 1.0)
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if int(b.sub_step) == 0:
					b.sub_step = 1
					for i in range(5):
						var vp5: Vector3 = _pt(b, i + 1, focus_pos + Vector3(cos(float(i) * TAU / 5.0) * 6.4, 0.0, sin(float(i) * TAU / 5.0) * 6.4))
						b.spawn_tall_sigil(vfx, world_map, vp5, 2.45, 0.72 * pc, Color("#4cff88"), b.dmg(1.02), 9.4)
					b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.3, 0.72 * pc, Color("#ff8828"), b.dmg(0.98))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.68 * pc
					var m_spot: Vector3 = b.clamp_arena(focus_pos + _flat_dir(focus_pos, b.pos3) * 4.2, 3.0)
					b.emit_minion(actions, m_spot, "raider")
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 8, 12.8, b.dmg(0.82), Color("#ff8828"), 1.20, {}, 2.3, false, float(b.spiral_angle))
					if vfx != null:
						vfx.spawn_shockwave_ring(b.pos3, 9.0, Color("#4cff88"), 12.5, true)
					_sfx(audio, "boss_explode", 0.08, -4.0)
			elif b.sub_stage == 1:
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 14.0))
				b.skill_col = 10
				b.desired_scale = Vector3(1.16, 0.86, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		6: # LỒNG NGỰC CHIẾN MÃ PHUN LỬA — Twin sweeping side emerald soulfire beams pitched in 3D from b.muzzle_3d()
			if b.sub_stage == 0:
				var air6_0: float = _desired_air_for(b, focus_pos, 0.35, world_map, 0.35, 5.4)
				b.air_height = lerpf(float(b.air_height), air6_0, minf(1.0, delta * 10.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.06 * pc
			elif b.sub_stage == 1:
				var air6_1: float = _desired_air_for(b, focus_pos, 0.25, world_map, 0.25, 5.4)
				b.air_height = lerpf(float(b.air_height), air6_1, minf(1.0, delta * 10.0))
				var fwd6: Vector3 = _flat_dir(b.pos3, focus_pos)
				b.vel3 = fwd6 * 7.2
				b.pos3 = b.pos3 + b.vel3 * delta
				b.face_toward(fwd6)
				b.skill_col = 5 + (int(b.anim_time * 8.0) % 3)
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 5:
					var sw_i: int = int(b.sub_step)
					b.sub_step = sw_i + 1
					b.step_cd = 0.20 * pc
					var sweep_ang: float = lerpf(1.12, 0.28, float(sw_i) / 4.0)
					var orig6: Vector3 = b.muzzle_3d(0.15)
					var aim6: Vector3 = b.aim_vel(orig6, focus_pos, 13.5, 0.85)
					for side6 in [-1.0, 1.0]:
						var bdir6: Vector3 = aim6.rotated(Vector3.UP, side6 * sweep_ang)
						b.spawn_beam(vfx, orig6, orig6 + bdir6, 1.50, 0.26 * pc, Color("#4cff88"), b.dmg(0.88))
						b.fire_orb(actions, orig6, bdir6 * 1.12, b.dmg(0.80), Color("#ff8828"), 1.15, {"mode": "accel_lance", "accel": 12.0, "max_speed": 21.0}, 1.9)
					_sfx(audio, "magic", 0.12, -5.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 5:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 10.0))
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		7: # BÍ NGÔ NỔ MẢNH CƯỜI RỢN — Shrapnel King Pumpkins aimed at focus_pos.y + 0.85 with spherical_3d airbursts
			if b.sub_stage == 0:
				var air7_0: float = _desired_air_for(b, focus_pos, 0.65, world_map, 0.65, 4.8)
				b.air_height = lerpf(float(b.air_height), air7_0, minf(1.0, delta * 9.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.80 * pc
					var orig7: Vector3 = b.muzzle_3d(0.45)
					var split_t: float = 0.62 * pc
					var tgt7: Vector3 = Vector3(_pt(b, 0, focus_pos).x, focus_pos.y, _pt(b, 0, focus_pos).z)
					var aim7: Vector3 = b.aim_vel(orig7, tgt7, 13.5, 0.85)
					var aim7_xz: Vector3 = Vector3(aim7.x, 0.0, aim7.z)
					var comp_vy: float = aim7.y + 0.5 * 12.0 * split_t
					for i in range(3):
						var fan_xz: Vector3 = aim7_xz.rotated(Vector3.UP, (float(i) - 1.0) * 0.42)
						b.fire_orb(
							actions,
							orig7,
							Vector3(fan_xz.x, comp_vy, fan_xz.z),
							b.dmg(0.92),
							Color("#ff8828"),
							1.56,
							{
								"mode": "split_cluster",
								"split_at": split_t,
								"grav": 12.0,
								"count": 7,
								"child_speed": 13.0,
								"spherical_3d": true,
								"child_kin": {"mode": "accel_lance", "accel": 10.5, "max_speed": 21.0, "lifetime": 1.65},
							},
							2.4
						)
					b.spawn_aerial_aoe(vfx, world_map, tgt_c, 2.8, split_t, Color("#ff8828"), b.dmg(0.84))
					_sfx(audio, "boss_explode", 0.12, -4.0)
			elif b.sub_stage == 1:
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 10
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		8: # LƯỠI HÁI BAY ĐOẠT HỒN — 3D-pitched boomerang death-wheel while warhorse vaults over player altitude
			if b.sub_stage == 0:
				b.skill_col = 8
				var air8_0: float = _desired_air_for(b, focus_pos, 0.40, world_map, 0.40, 4.8)
				b.air_height = lerpf(float(b.air_height), air8_0, minf(1.0, delta * 9.0))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.92 * pc
					var orig8: Vector3 = b.muzzle_3d(0.25)
					var dest8: Vector3 = _pt(b, 1, focus_pos)
					dest8.y = focus_pos.y
					var vel8: Vector3 = b.aim_vel(orig8, focus_pos, 21.0, 0.85)
					b.fire_wave(
						actions,
						orig8 + _flat_dir(orig8, focus_pos) * 1.1,
						vel8,
						b.dmg(0.96),
						Color("#4cff88"),
						1.65,
						{"mode": "boomerang", "out_time": 0.56 * pc, "hover_time": 0.18 * pc, "return_pos": _target_center(dest8), "return_speed": 22.0},
						2.6
					)
					_sfx(audio, "jump", 0.08, -3.0)
					_sfx(audio, "swing", 0.10, -4.0)
			elif b.sub_stage == 1:
				var u8: float = clampf(1.0 - (float(b.state_timer) / maxf(0.1, 0.92 * pc)), 0.0, 1.0)
				var base_leap: float = clampf(maxf(0.0, focus_pos.y - float(b.pos3.y)), 0.0, 4.5)
				b.air_height = base_leap + sin(u8 * PI) * 3.45
				b.skill_col = 10
				var dest8_p: Vector3 = _pt(b, 1, focus_pos)
				var _done8: bool = _glide_dash(b, dest8_p, 21.0, delta, vfx, Color("#ff8828"), 0.07)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.emit_slam_3d(actions, b.muzzle_3d(), 4.5, b.dmg(0.86))
					b.air_height = clampf(base_leap, 0.0, 3.0)
					if vfx != null:
						vfx.spawn_shockwave_ring(b.pos3, 8.0, Color("#4cff88"), 12.0, true)
					_sfx(audio, "mine_hit", 0.06, -4.0)
					b.state_timer = 0.28 * pc
			else:
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 10.0))
				b.vel3 = Vector3.ZERO
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		9: # ĐÈN LỒNG MA DẪN LỐI — 6 floating spherical_3d lingering_mine lanterns + 3D-pitched accel_lance from b.muzzle_3d()
			if b.sub_stage == 0:
				var air9_0: float = _desired_air_for(b, focus_pos, 0.70, world_map, 0.70, 5.2)
				b.air_height = lerpf(float(b.air_height), air9_0, minf(1.0, delta * 9.0))
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.72 * pc
					var corr_c: Vector3 = _pt(b, 0, focus_pos)
					var d9: Vector3 = _flat_dir(b.pos3, corr_c)
					var p9: Vector3 = Vector3(-d9.z, 0.0, d9.x)
					for side9 in [-1.0, 1.0]:
						for row9 in range(3):
							var along: float = (float(row9) - 1.0) * 3.2
							var lp: Vector3 = b.clamp_arena(corr_c + p9 * (side9 * 3.4) + d9 * along, 2.4)
							b.fire_orb(
								actions,
								Vector3(lp.x, focus_pos.y + 1.05, lp.z),
								Vector3(0.0, 0.1, 0.0),
								b.dmg(0.86),
								Color("#ff8828") if row9 % 2 == 0 else Color("#4cff88"),
								1.32,
								{"mode": "lingering_mine", "rise_speed": 0.14, "burst_count": 5, "burst_speed": 10.8, "spherical_3d": true},
								2.05
							)
					var orig9: Vector3 = b.muzzle_3d(0.2)
					b.fire_wave(actions, orig9, b.aim_vel(orig9, focus_pos, 18.5, 0.85), b.dmg(0.88), Color("#a855ff"), 1.28, {"mode": "accel_lance", "accel": 14.0, "max_speed": 24.0}, 2.2)
					_sfx(audio, "magic", 0.08, -4.0)
			elif b.sub_stage == 1:
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 9.0))
				b.skill_col = 10
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		10: # CÚ DẬM MÓNG GUỐC U MINH — High rear + hoof slam + 3D-pitched bone spikes
			if b.sub_stage == 0:
				b.air_height = lerpf(float(b.air_height), 2.05, minf(1.0, delta * 7.5))
				b.skill_col = 8
				b.desired_scale = Vector3(0.86, 1.24, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.85 * pc
					b.air_height = 0.0
					b.desired_scale = Vector3(1.26, 0.80, 1.0)
					b.emit_slam(actions, b.pos3, 6.2, b.dmg(1.05), 1.45)
					if b.is_target_airborne(focus_pos, world_map, 1.35):
						b.emit_slam_3d(actions, b.muzzle_3d(), 5.6, b.dmg(0.95))
					if vfx != null:
						vfx.add_trauma(0.66)
					_sfx(audio, "boss_explode", 0.06, -2.0)
			elif b.sub_stage == 1:
				b.air_height = 0.0
				b.skill_col = 11
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 3:
					var r_st: int = int(b.sub_step)
					b.sub_step = r_st + 1
					b.step_cd = 0.24 * pc
					if vfx != null:
						vfx.spawn_shockwave_ring(b.pos3, 17.5, Color("#4cff88"), 13.8, false)
					var base_a10: float = float(b.spiral_angle) + float(r_st) * 0.35
					b.fire_radial_3d(actions, b.muzzle_3d(0.2), focus_pos, 6, 13.8, b.dmg(0.80), Color("#ffe6b8"), 1.08, {"mode": "straight"}, 2.0, false, base_a10)
					_sfx(audio, "block_break", 0.10, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 3:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		11: # KỴ SĨ BÓNG ĐÊM TẬP KÍCH — Mid-air nightmare cavalry vault matching focus_pos.y with 3D slam & aerial detonation
			if b.sub_stage == 0:
				var air11_0: float = clampf(maxf(0.45, focus_pos.y - float(b.pos3.y)), 0.45, 7.4)
				b.air_height = lerpf(float(b.air_height), air11_0, minf(1.0, delta * 10.0))
				b.skill_col = 8
				b.desired_scale = Vector3(0.82, 1.15, 1.0)
				b.face_toward(_flat_dir(b.pos3, _pt(b, 0, focus_pos)))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.48 * pc
					var d1_e: Vector3 = _pt(b, 0, focus_pos)
					d1_e.y = focus_pos.y
					b.spawn_beam(vfx, b.muzzle_3d(), _target_center(d1_e), 1.65, 0.56 * pc, Color("#ff8828"), b.dmg(0.95))
					b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.1, 0.56 * pc, Color("#ff8828"), b.dmg(0.94))
					_sfx(audio, "swing", 0.08, -3.0)
			elif b.sub_stage == 1:
				var air11_1: float = clampf(maxf(0.45, focus_pos.y - float(b.pos3.y)), 0.45, 7.4)
				b.air_height = lerpf(float(b.air_height), air11_1, minf(1.0, delta * 12.0))
				b.skill_col = 11
				b.desired_scale = Vector3(1.20, 0.88, 1.0)
				var d1_end: Vector3 = _pt(b, 0, focus_pos)
				d1_end.y = focus_pos.y
				if _glide_dash(b, d1_end, 30.0, delta, vfx, Color("#ff8828"), 0.05, true) or float(b.state_timer) <= 0.0:
					b.emit_slam_3d(actions, b.muzzle_3d(), 4.6, b.dmg(0.92))
					b.sub_stage = 2
					b.state_timer = 0.16 * pc
					var d2_start: Vector3 = _pt(b, 1, b.pos3)
					var cur_p11: Vector3 = b.pos3
					b.pos3 = Vector3(d2_start.x, cur_p11.y, d2_start.z)
					if vfx != null:
						vfx.spawn_burst(b.muzzle_3d(0.2), Color("#4cff88"), 10, 5.2, true)
			elif b.sub_stage == 2:
				var air11_2: float = clampf(maxf(0.45, focus_pos.y - float(b.pos3.y)), 0.45, 7.4)
				b.air_height = lerpf(float(b.air_height), air11_2, minf(1.0, delta * 12.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, _pt(b, 2, focus_pos)))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.48 * pc
					var d2_e: Vector3 = _pt(b, 2, focus_pos)
					d2_e.y = focus_pos.y
					b.spawn_beam(vfx, b.muzzle_3d(), _target_center(d2_e), 1.65, 0.56 * pc, Color("#4cff88"), b.dmg(0.95))
					_sfx(audio, "swing", 0.10, -3.0)
			elif b.sub_stage == 3:
				var air11_3: float = clampf(maxf(0.45, focus_pos.y - float(b.pos3.y)), 0.45, 7.4)
				b.air_height = lerpf(float(b.air_height), air11_3, minf(1.0, delta * 12.0))
				b.skill_col = 11
				var d2_end: Vector3 = _pt(b, 2, focus_pos)
				d2_end.y = focus_pos.y
				if _glide_dash(b, d2_end, 30.0, delta, vfx, Color("#4cff88"), 0.05, true) or float(b.state_timer) <= 0.0:
					b.emit_slam_3d(actions, b.muzzle_3d(), 4.8, b.dmg(0.94))
					b.sub_stage = 4
					b.state_timer = 0.28 * pc
			else:
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 10.0))
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		12: # ĐÊM HỘI BÍ NGÔ ĐOẠT MỆNH — Ultimate: Aerial Nightmare Harvest AoE + spherical_3d Barrage + 3 mid-air cavalry scythe passes
			if b.sub_stage == 0:
				var air12_0: float = _desired_air_for(b, focus_pos, 1.75, world_map, 1.75, 6.8)
				b.air_height = lerpf(float(b.air_height), air12_0, minf(1.0, delta * 8.0))
				b.skill_col = 8
				b.desired_scale = Vector3(1.12, 1.12, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.62 * pc
					var uc: Vector3 = Vector3(_pt(b, 0, focus_pos).x, focus_pos.y, _pt(b, 0, focus_pos).z)
					for i in range(6):
						var ua: float = float(b.spiral_angle) + float(i) * (TAU / 6.0)
						var lp12: Vector3 = b.clamp_arena(uc + Vector3(cos(ua) * 5.8, 0.0, sin(ua) * 5.8), 2.5)
						b.fire_orb(actions, Vector3(lp12.x, focus_pos.y + 1.05, lp12.z), Vector3(0.0, 0.12, 0.0), b.dmg(0.86), Color("#ff8828"), 1.32, {"mode": "lingering_mine", "rise_speed": 0.15, "burst_count": 4, "burst_speed": 10.8, "spherical_3d": true}, 2.3)
					var orig12: Vector3 = b.muzzle_3d(0.45)
					var aim12: Vector3 = b.aim_vel(orig12, uc, 11.2, 0.85)
					var aim12_xz: Vector3 = Vector3(aim12.x, 0.0, aim12.z)
					var vy12: float = clampf(aim12.y + 7.2, 6.5, 15.5)
					for j in range(5):
						var vj: Vector3 = aim12_xz.rotated(Vector3.UP, (float(j) - 2.0) * 0.30)
						b.fire_orb(actions, orig12, Vector3(vj.x, vy12, vj.z), b.dmg(0.90), Color("#4cff88"), 1.36, {"mode": "gravity_bounce", "grav": 22.0, "bounces": 3, "restitution": 0.78, "splash_count": 3, "splash_speed": 10.5, "spherical_3d": true}, 3.6)
					b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.5, 0.72 * pc, Color("#4cff88"), b.dmg(0.98))
					_sfx(audio, "boss_explode", 0.08, -3.0)
			elif b.sub_stage == 1:
				var air12_1: float = clampf(maxf(0.45, focus_pos.y - float(b.pos3.y)), 0.45, 7.4)
				b.air_height = lerpf(float(b.air_height), air12_1, minf(1.0, delta * 9.0))
				b.skill_col = 10
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.44 * pc
					var d_pass: Vector3 = _flat_dir(b.pos3, focus_pos)
					var end_pass: Vector3 = b.clamp_arena(focus_pos + d_pass * 8.2, 3.0)
					b.skill_pts.clear()
					b.skill_pts.append(end_pass)
					if vfx != null:
						vfx.show_floor_dash_lane(b.pos3, end_pass, 2.8, 0.32 * pc)
					b.spawn_beam(vfx, b.muzzle_3d(), _target_center(end_pass), 1.45, 0.32 * pc, Color("#4cff88"), 0)
					_sfx(audio, "swing", 0.08, -3.0)
			elif b.sub_stage == 2:
				var air12_2: float = clampf(maxf(0.45, focus_pos.y - float(b.pos3.y)), 0.45, 7.4)
				b.air_height = lerpf(float(b.air_height), air12_2, minf(1.0, delta * 12.0))
				b.skill_col = 11
				var ch_end: Vector3 = _pt(b, 0, focus_pos)
				ch_end.y = focus_pos.y
				if _glide_dash(b, ch_end, 32.0, delta, vfx, Color("#4cff88"), 0.048, true) or float(b.state_timer) <= 0.0:
					var df: Vector3 = _flat_dir(b.pos3, focus_pos)
					var sa0: float = atan2(df.z, df.x) - PI * 0.55
					var piv12: Vector3 = b.muzzle_3d()
					var by12_s: float = tgt_c.y
					var y0_12: float = maxf(float(b.pos3.y) + 0.45, by12_s - 0.55)
					b.fire_wave(actions, Vector3(piv12.x, y0_12, piv12.z), df * 12.0, b.dmg(0.95), Color("#4cff88"), 1.48, {"mode": "pendulum_arc", "pivot": piv12, "a0": sa0, "a1": sa0 + PI * 1.15, "radius": 4.8, "dur": 0.46 * pc, "base_y": y0_12, "y1": by12_s + 1.35}, 0.9)
					b.emit_slam_3d(actions, piv12, 4.6, b.dmg(0.92))
					if int(b.sub_step) < 2:
						b.sub_step = int(b.sub_step) + 1
						b.sub_stage = 3
						b.state_timer = 0.16 * pc
						var nt12: Vector3 = b.cycle_to_next_target(focus_pos)
						var nd12: Vector3 = _flat_dir(b.pos3, nt12)
						var ne12: Vector3 = b.clamp_arena(nt12 + nd12 * 8.0, 3.0)
						b.skill_pts.clear()
						b.skill_pts.append(ne12)
						if vfx != null:
							vfx.show_floor_dash_lane(b.pos3, ne12, 2.8, 0.22 * pc)
						b.spawn_beam(vfx, b.muzzle_3d(), _target_center(ne12), 1.45, 0.22 * pc, Color("#ff8828"), 0)
					else:
						b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.3, 0.54 * pc, Color("#ff8828"), b.dmg(0.94))
						b.fire_radial_3d(actions, piv12, focus_pos, 8, 14.0, b.dmg(0.84), Color("#4cff88"), 1.18, {}, 2.2, false, float(b.spiral_angle))
						b.sub_stage = 4
						b.state_timer = 0.32 * pc
			elif b.sub_stage == 3:
				var air12_3: float = clampf(maxf(0.45, focus_pos.y - float(b.pos3.y)), 0.45, 7.4)
				b.air_height = lerpf(float(b.air_height), air12_3, minf(1.0, delta * 12.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, _pt(b, 0, focus_pos)))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.44 * pc
					_sfx(audio, "swing", 0.10, -3.0)
			else:
				b.air_height = lerpf(float(b.air_height), 0.0, minf(1.0, delta * 10.0))
				b.vel3 = Vector3.ZERO
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()


# ==============================================================================
# BOSS E7: OMEGA-ZERO — FLOOR 100 CHRONO-MECHA SUPERBOSS (12 HANDCRAFTED SKILLS)
# ==============================================================================

static func _e7_start(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = float(b.pace())
	b.custom_air_override = true
	b.skill_col = 8
	b.desired_scale = Vector3(0.94, 1.14, 1.0)
	var muz: Vector3 = b.muzzle_3d()
	var tgt_c: Vector3 = _target_center(focus_pos)
	match sk:
		1: # SÁU PHỄU BAY TỰ HÀNH
			b.state_timer = 0.38 * pc
			b.skill_pts.append(focus_pos)
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.4), Color("#38e4ff"), 12, 5.5, true)
			_sfx(audio, "magic", 0.08, -4.0)
		2: # SONG KIẾM PHA CAO TẦN
			b.state_timer = 0.30 * pc
			var eng_p: Vector3 = b.clamp_arena(focus_pos - _flat_dir(b.pos3, focus_pos) * 3.2, 2.8)
			b.skill_pts.append(eng_p)
			if vfx != null:
				vfx.spawn_dash_ring(b.muzzle_3d(0.1), atan2(eng_p.x - b.pos3.x, eng_p.z - b.pos3.z), Color("#38e4ff"))
			_sfx(audio, "swing", 0.10, -4.0)
		3: # ĐẠI PHÁO HẠT NHÂN THỜI KHÔNG
			b.state_timer = 0.56 * pc
			var d3: Vector3 = _flat_dir(b.pos3, focus_pos)
			var base3: float = atan2(d3.z, d3.x)
			b.skill_floats.append(base3)
			var orig3: Vector3 = b.muzzle_3d(0.2)
			var aim3: Vector3 = b.aim_vel(orig3, focus_pos, 18.0, 0.85)
			for edge_s in [-1.0, 1.0]:
				var ev3: Vector3 = aim3.rotated(Vector3.UP, edge_s * deg_to_rad(80.0))
				b.spawn_beam(vfx, orig3, orig3 + ev3, 1.1, 0.54 * pc, Color("#ff3b72"), 0)
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.4), Color("#38e4ff"), 14, 5.8, true)
			_sfx(audio, "boss_roar", 0.05, -2.0)
		4: # NGƯNG ĐỌNG THỜI GIAN TUYỆT ĐỐI
			b.state_timer = 0.44 * pc
			b.skill_pts.append(focus_pos)
			b.spawn_sigil(vfx, null, focus_pos, 8.0, 0.55 * pc, Color("#ffd858"), 0, false)
			if b.is_target_airborne(focus_pos, null, 1.1):
				b.spawn_aerial_aoe(vfx, null, tgt_c, 4.0, 0.55 * pc, Color("#ffd858"), 0)
			if vfx != null:
				vfx.trigger_hitstop(48)
				vfx.spawn_floating_text(b.muzzle_3d(1.9), "NGƯNG ĐỌNG THỜI GIAN!", Color("#ffd858"), 1.24)
			_sfx(audio, "boss_roar", 0.03, -3.0)
		5: # TÊN LỬA DẪN ĐƯỜNG VI MÔ
			b.state_timer = 0.34 * pc
			b.desired_scale = Vector3(1.22, 0.92, 1.0)
			if vfx != null:
				vfx.spawn_burst(b.muzzle_3d(0.4), Color("#ff3b72"), 10, 5.2, true)
			_sfx(audio, "magic", 0.12, -5.0)
		6: # XUNG KÍCH PHẢN LỰC SIÊU THANH
			b.state_timer = 0.38 * pc
			var tri_c: Vector3 = focus_pos
			var base6: float = float(b.spiral_angle)
			for v_i in range(3):
				var va: float = base6 + float(v_i) * (TAU / 3.0)
				b.skill_pts.append(b.clamp_arena(tri_c + Vector3(cos(va) * 9.5, 0.0, sin(va) * 9.5), 3.0))
			var pt0: Vector3 = b.skill_pts[0]
			if vfx != null:
				vfx.show_floor_dash_lane(b.pos3, pt0, 2.4, 0.40 * pc)
			b.spawn_beam(vfx, muz, _target_center(pt0), 1.2, 0.38 * pc, Color("#38e4ff"), 0)
			_sfx(audio, "jump", 0.10, -4.0)
		7: # LƯỚI LASER TỌA ĐỘ
			b.state_timer = 0.50 * pc
			var gc7: Vector3 = focus_pos
			b.skill_pts.append(gc7)
			var span7: float = 12.5
			for off7 in [-3.4, 3.4]:
				# Player-altitude 3D X & Z coordinate beams
				b.spawn_beam(vfx, Vector3(gc7.x - span7, tgt_c.y, gc7.z + off7), Vector3(gc7.x + span7, tgt_c.y, gc7.z + off7), 1.10, 0.48 * pc, Color("#38e4ff"), 0)
				b.spawn_beam(vfx, Vector3(gc7.x + off7, tgt_c.y, gc7.z - span7), Vector3(gc7.x + off7, tgt_c.y, gc7.z + span7), 1.10, 0.48 * pc, Color("#38e4ff"), 0)
				# 3D inclined diagonal cross-cage beams bracketing flying altitudes
				b.spawn_beam(vfx, Vector3(gc7.x - span7, maxf(0.4, tgt_c.y - 1.5), gc7.z + off7 * 0.8), Vector3(gc7.x + span7, tgt_c.y + 2.2, gc7.z - off7 * 0.8), 1.0, 0.48 * pc, Color("#ff3b72"), 0)
			_sfx(audio, "magic", 0.06, -4.0)
		8: # KIẾM KHÍ BOOMERANG QUANG TỬ
			b.state_timer = 0.36 * pc
			var d8: Vector3 = _flat_dir(b.pos3, focus_pos)
			var perp8: Vector3 = Vector3(-d8.z, 0.0, d8.x)
			var repo8: Vector3 = b.clamp_arena(b.pos3 + perp8 * 9.5, 3.0)
			b.skill_pts.append(focus_pos)
			b.skill_pts.append(repo8)
			b.spawn_beam(vfx, muz, _target_center(focus_pos + d8 * 4.0), 1.35, 0.36 * pc, Color("#38e4ff"), 0)
			_sfx(audio, "swing", 0.08, -4.0)
		9: # PHÁO KÍCH QUỸ ĐẠO VỆ TINH
			b.state_timer = 0.44 * pc
			b.skill_pts.append(focus_pos)
			b.spawn_sigil(vfx, null, focus_pos, 2.2, 0.46 * pc, Color("#38e4ff"), 0, false)
			b.spawn_beam(vfx, focus_pos + Vector3(-0.6, 12.0, -0.4), focus_pos, 0.90, 0.46 * pc, Color("#38e4ff"), 0)
			_sfx(audio, "magic", 0.06, -4.0)
		10: # BÁNH RĂNG GIA TỐC HẠT
			b.state_timer = 0.40 * pc
			var d10: Vector3 = _flat_dir(b.pos3, focus_pos)
			_beam_through(b, vfx, muz, tgt_c, 16.5, 0.90, 0.38 * pc, Color("#ffd858"), 0)
			if vfx != null:
				vfx.spawn_dash_ring(muz + d10 * 2.2, atan2(d10.x, d10.z), Color("#ffd858"))
			_sfx(audio, "magic", 0.08, -4.0)
		11: # TRƯỜNG ĐIỆN TỪ PHẢN ĐẨY
			b.state_timer = 0.42 * pc
			b.spawn_sigil(vfx, null, b.pos3, 7.6, 0.44 * pc, Color("#38e4ff"), 0, false)
			if b.is_target_airborne(focus_pos, null, 1.15):
				b.spawn_aerial_aoe(vfx, null, muz, 4.8, 0.44 * pc, Color("#38e4ff"), 0)
			_sfx(audio, "boss_roar", 0.10, -4.0)
		12: # GIAO THỨC OMEGA-ZERO TẬN THẾ
			b.state_timer = 0.56 * pc
			b.guard_dmg_mult = 0.72
			b.skill_pts.append(focus_pos)
			if vfx != null:
				vfx.trigger_hitstop(52)
				vfx.add_trauma(0.75)
				vfx.spawn_transformation_vfx(b.pos3, Color("#38e4ff"), Color("#ff3b72"), 1.75)
				vfx.spawn_floating_text(b.muzzle_3d(2.0), "GIAO THỨC OMEGA-ZERO: TẬN THẾ!", Color("#38e4ff"), 1.34)
			_sfx(audio, "boss_roar", 0.02, -1.5)


static func _e7_step(
	b: Variant,
	sk: int,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var pc: float = float(b.pace())
	b.state_timer = float(b.state_timer) - delta
	b.step_cd = float(b.step_cd) - delta
	b.custom_air_override = true
	var tgt_c: Vector3 = _target_center(focus_pos)

	match sk:
		1: # SÁU PHỄU BAY TỰ HÀNH — 6 autonomous beam-funnels in 3D sphere firing true 3D Inclined Funnel Laser Beams
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 9.6, 3.8, 2.4, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.42 * pc
					b.state_timer = 0.96 * pc
					var lock_xz: Vector3 = _pt(b, 0, focus_pos)
					var lock_p: Vector3 = Vector3(lock_xz.x, focus_pos.y, lock_xz.z)
					var funnel_pts: Array[Vector3] = _spawn_halt_lance_wall(b, actions, vfx, lock_p, 6, 8.2, 26.5, 0.18, 0.56 * pc, false)
					b.skill_pts.clear()
					for fp in funnel_pts:
						b.skill_pts.append(fp)
					_sfx(audio, "magic", 0.06, -3.0)
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 9.6, -4.4, 2.2, world_map)
				b.skill_col = 10
				if float(b.step_cd) <= 0.0 and int(b.sub_step) == 0:
					b.sub_step = 1
					for f_i in range(b.skill_pts.size()):
						var f_pos: Vector3 = b.skill_pts[f_i]
						var f_col: Color = Color("#38e4ff") if f_i % 2 == 0 else Color("#ff3b72")
						_beam_through(b, vfx, f_pos, tgt_c, 18.0, 0.96, 0.42 * pc, f_col, b.dmg(0.90))
					_sfx(audio, "magic", 0.08, -3.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.4, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		2: # SONG KIẾM PHA CAO TẦN — 4-hit supersonic aerial X-slash combo matching focus_pos.y up to 7.4m + 3D slam
			if b.sub_stage == 0:
				var want2_0: float = clampf(maxf(0.75, focus_pos.y - float(b.pos3.y)), 0.75, 7.4)
				b.air_height = lerpf(float(b.air_height), want2_0, minf(1.0, delta * 12.0))
				b.skill_col = 8
				var eng_p2: Vector3 = _pt(b, 0, focus_pos)
				eng_p2.y = focus_pos.y
				var reached2: bool = _glide_dash(b, eng_p2, 31.0, delta, vfx, Color("#38e4ff"), 0.05, true)
				if reached2 or float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.06 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10 + (int(b.sub_step) % 2)
				var fly2: float = clampf(maxf(0.70, focus_pos.y - float(b.pos3.y)), 0.70, 7.4)
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 4:
					var hit_i: int = int(b.sub_step)
					b.sub_step = hit_i + 1
					b.step_cd = 0.25 * pc
					var nxt_t2: Vector3 = b.cycle_to_next_target(focus_pos) if hit_i % 2 == 1 else focus_pos
					var d2: Vector3 = _flat_dir(b.pos3, nxt_t2)
					b.face_toward(d2)
					var perp2: Vector3 = Vector3(-d2.z, 0.0, d2.x)
					var blade_c: Color = Color("#38e4ff") if hit_i % 2 == 0 else Color("#ff3b72")
					var slash_o: Vector3 = b.muzzle_3d(0.1)
					var aim2: Vector3 = b.aim_vel(slash_o, nxt_t2, 19.5, 0.85)
					var aim_n2: Vector3 = aim2.normalized()
					if hit_i < 2:
						b.air_height = fly2
						b.vel3 = d2 * 14.0 + perp2 * (7.5 if hit_i == 0 else -7.5)
						var s_from: Vector3 = slash_o - perp2 * 2.5
						var s_to: Vector3 = slash_o + aim_n2 * 10.5 + perp2 * (3.2 if hit_i == 0 else -3.2)
						b.spawn_beam(vfx, s_from, s_to, 1.35, 0.24 * pc, blade_c, b.dmg(0.92))
						b.fire_wave(actions, slash_o, aim2.rotated(Vector3.UP, 0.14 if hit_i == 0 else -0.14), b.dmg(0.90), blade_c, 1.36, {"mode": "straight"}, 1.8)
					elif hit_i == 2:
						b.air_height = clampf(fly2 + 1.25, 1.95, 7.4)
						b.vel3 = d2 * 12.0
						b.emit_slam_3d(actions, _target_center(nxt_t2), 4.6, b.dmg(0.96))
						if vfx != null:
							vfx.spawn_shockwave_ring(nxt_t2 + Vector3(0.0, 0.5, 0.0), 7.5, Color("#ffd858"), 14.0, true)
					else:
						b.air_height = fly2
						b.vel3 = -d2 * 8.0
						b.spawn_beam(vfx, slash_o - perp2 * 2.2, slash_o + aim_n2 * 11.5 + perp2 * 2.4 + Vector3(0.0, 1.2, 0.0), 1.4, 0.26 * pc, Color("#38e4ff"), b.dmg(0.96))
						b.spawn_beam(vfx, slash_o + perp2 * 2.2, slash_o + aim_n2 * 11.5 - perp2 * 2.4 - Vector3(0.0, 1.2, 0.0), 1.4, 0.26 * pc, Color("#ff3b72"), b.dmg(0.96))
						b.fire_wave(actions, slash_o, aim2.rotated(Vector3.UP, 0.26) * 1.05, b.dmg(0.92), Color("#38e4ff"), 1.42, {"mode": "accel_lance", "accel": 16.0, "max_speed": 28.0}, 2.0)
						b.fire_wave(actions, slash_o, aim2.rotated(Vector3.UP, -0.26) * 1.05, b.dmg(0.92), Color("#ff3b72"), 1.42, {"mode": "accel_lance", "accel": 16.0, "max_speed": 28.0}, 2.0)
					b.spawn_afterimage(vfx, blade_c, 0.26)
					_sfx(audio, "swing", 0.10, -3.0)
				b.pos3 = b.pos3 + b.vel3 * delta
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 4:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.5, 2.5, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		3: # ĐẠI PHÁO HẠT NHÂN THỜI KHÔNG — Sweeping 3D Inclined Chrono-Nuclear Hyper-Beam + aerial nuclear sphere blast
			if b.sub_stage == 0:
				var air3_0: float = _desired_air_for(b, focus_pos, 1.65, world_map, 1.4, 7.4)
				b.air_height = lerpf(float(b.air_height), air3_0, minf(1.0, delta * 9.0))
				b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 1.08, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.18 * pc
					if vfx != null:
						vfx.add_trauma(0.72)
					_sfx(audio, "boss_explode", 0.05, -2.0)
			elif b.sub_stage == 1:
				var air3_1: float = _desired_air_for(b, focus_pos, 1.60, world_map, 1.4, 7.4)
				b.air_height = lerpf(float(b.air_height), air3_1, minf(1.0, delta * 6.0))
				b.vel3 = Vector3.ZERO
				b.skill_col = 10
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 9:
					var b_step: int = int(b.sub_step)
					b.sub_step = b_step + 1
					b.step_cd = 0.12 * pc
					var base_ang3: float = _flt(b, 0, float(b.spiral_angle))
					var sweep_ang3: float = base_ang3 + lerpf(-deg_to_rad(80.0), deg_to_rad(80.0), float(b_step) / 8.0)
					var muz3: Vector3 = b.muzzle_3d(0.2)
					var to_c3: Vector3 = tgt_c - muz3
					var hdist3: float = maxf(1.5, Vector2(to_c3.x, to_c3.z).length())
					var live_p3: float = clampf(atan2(to_c3.y, hdist3), -0.85, 0.85)
					var cp3: float = cos(live_p3)
					var sw_dir3: Vector3 = Vector3(cos(sweep_ang3) * cp3, sin(live_p3), sin(sweep_ang3) * cp3)
					b.face_toward(Vector3(cos(sweep_ang3), 0.0, sin(sweep_ang3)))
					b.spawn_beam(vfx, muz3, muz3 + sw_dir3 * 19.5, 2.15, 0.24 * pc, Color("#38e4ff"), b.dmg(1.12))
					b.spawn_beam(vfx, muz3, muz3 + sw_dir3 * 19.5, 1.15, 0.22 * pc, Color("#ff3b72"), 0)
					b.fire_wave(actions, muz3 + sw_dir3 * 1.4, sw_dir3 * 19.5, b.dmg(0.95), Color("#38e4ff"), 1.32, {"mode": "accel_lance", "accel": 20.0, "max_speed": 29.0}, 1.8)
					if b_step == 4:
						b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.6, 0.58 * pc, Color("#ff3b72"), b.dmg(1.04))
					_sfx(audio, "magic", 0.06, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 9:
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.5, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		4: # NGƯNG ĐỌNG THỜI GIAN TUYỆT ĐỐI — 16 3D-pitched time_freeze_resume tachyon blades surrounding flying player in a 3D sphere
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 8.2, 2.8, 2.6, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.02 * pc
					var tc4_xz: Vector3 = _pt(b, 0, focus_pos)
					var tc4_3d: Vector3 = Vector3(tc4_xz.x, tgt_c.y, tc4_xz.z)
					var elevs4: Array[float] = [-2.0, -0.5, 0.85, 2.25]
					var floor_min4: float = float(b.pos3.y) + 0.55
					for i in range(16):
						var a4: float = float(b.spiral_angle) + float(i) * (TAU / 16.0)
						var el4: float = elevs4[i % elevs4.size()]
						var r4: float = 7.8 * cos(clampf(el4 / 7.8, -0.45, 0.45))
						var bp4: Vector3 = b.clamp_arena(Vector3(tc4_3d.x + cos(a4) * r4, maxf(floor_min4, tc4_3d.y + el4), tc4_3d.z + sin(a4) * r4), 2.2)
						var to4: Vector3 = (tc4_3d - bp4).normalized()
						var in_d4: Vector3 = to4.rotated(Vector3.UP, 0.12 if i % 2 == 0 else -0.12)
						b.fire_wave(
							actions,
							bp4,
							in_d4 * 12.6,
							b.dmg(0.88),
							Color("#ffd858") if i % 2 == 0 else Color("#38e4ff"),
							1.20,
							{"mode": "time_freeze_resume", "freeze_at": 0.08, "freeze_dur": 0.68 * pc, "resume_mult": 1.82},
							2.8
						)
					_sfx(audio, "magic", 0.04, -3.0)
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 8.5, -3.0, 2.4, world_map)
				b.skill_col = 10
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * pc
					_sfx(audio, "swing", 0.08, -4.0)
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		5: # TÊN LỬA DẪN ĐƯỜNG VI MÔ — Itano Circus: 10 curving 3D homing micro-missiles arcing overhead
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 10.0, 3.6, 2.15, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.86 * pc
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 10.0, -4.0, 2.2, world_map)
				b.skill_col = 9 + (int(b.anim_time * 12.0) % 2)
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 5:
					var pod_i: int = int(b.sub_step)
					b.sub_step = pod_i + 1
					b.step_cd = 0.16 * pc
					var d5: Vector3 = _flat_dir(b.pos3, focus_pos)
					var p5: Vector3 = Vector3(-d5.z, 0.0, d5.x)
					var pod_o: Vector3 = b.muzzle_3d(0.45)
					for side5 in [-1.0, 1.0]:
						var arc_v: Vector3 = (p5 * side5 * (10.5 + float(pod_i) * 0.9)) - d5 * 3.5 + Vector3(0.0, 11.2 + float(pod_i) * 0.6, 0.0)
						b.fire_orb(
							actions,
							pod_o + p5 * (side5 * 0.9),
							arc_v,
							b.dmg(0.82),
							Color("#38e4ff") if side5 < 0.0 else Color("#ff3b72"),
							1.12,
							{"mode": "homing", "delay": 0.22, "homing_dur": 2.15, "turn_rate": 3.85, "target_y": 0.85},
							3.2
						)
					_sfx(audio, "magic", 0.14, -5.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 5:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.5, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		6: # XUNG KÍCH PHẢN LỰC SIÊU THANH — 3-point triangle supersonic aerial jet-dash matching focus_pos.y + 3D sonic slams
			if b.sub_stage == 0:
				var want6_0: float = clampf(maxf(0.75, focus_pos.y - float(b.pos3.y)), 0.75, 7.4)
				b.air_height = lerpf(float(b.air_height), want6_0, minf(1.0, delta * 10.0))
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.42 * pc
					_sfx(audio, "swing", 0.12, -3.0)
			elif b.sub_stage == 1:
				var leg_i: int = clampi(int(b.sub_step), 0, 2)
				var want6_1: float = clampf(maxf(0.70, focus_pos.y - float(b.pos3.y)), 0.70, 7.4)
				b.air_height = lerpf(float(b.air_height), want6_1, minf(1.0, delta * 12.0))
				b.skill_col = 11
				b.desired_scale = Vector3(1.24, 0.86, 1.0)
				var v_dest: Vector3 = _pt(b, leg_i, focus_pos)
				v_dest.y = focus_pos.y
				var j_dir: Vector3 = _flat_dir(b.pos3, v_dest)
				if float(b.step_cd) <= 0.0:
					b.step_cd = 0.095 * pc
					var p6: Vector3 = Vector3(-j_dir.z, 0.0, j_dir.x)
					var cone_p: Vector3 = b.muzzle_3d()
					var col6: Color = Color("#38e4ff") if leg_i % 2 == 0 else Color("#ff3b72")
					if vfx != null:
						vfx.spawn_dash_ring(cone_p, atan2(j_dir.x, j_dir.z), col6)
					var vy_c6: float = b.aim_vel(cone_p, focus_pos, 11.8, 0.85).y * 0.7
					b.fire_orb(actions, cone_p, Vector3(p6.x * 11.5, vy_c6, p6.z * 11.5), b.dmg(0.76), col6, 1.05, {"mode": "straight"}, 1.8)
					b.fire_orb(actions, cone_p, Vector3(-p6.x * 11.5, vy_c6, -p6.z * 11.5), b.dmg(0.76), col6, 1.05, {"mode": "straight"}, 1.8)
				if _glide_dash(b, v_dest, 35.0, delta, vfx, Color("#38e4ff") if leg_i % 2 == 0 else Color("#ff3b72"), 0.045, true) or float(b.state_timer) <= 0.0:
					b.emit_slam_3d(actions, b.muzzle_3d(), 4.2, b.dmg(0.86))
					if leg_i < 2:
						b.sub_step = leg_i + 1
						b.sub_stage = 2
						b.state_timer = 0.14 * pc
						var nxt_v: Vector3 = _pt(b, leg_i + 1, focus_pos)
						nxt_v.y = focus_pos.y
						if vfx != null:
							vfx.show_floor_dash_lane(b.pos3, nxt_v, 2.4, 0.22 * pc)
						b.spawn_beam(vfx, b.muzzle_3d(), _target_center(nxt_v), 1.15, 0.22 * pc, Color("#ff3b72"), 0)
					else:
						b.sub_stage = 3
						b.state_timer = 0.28 * pc
			elif b.sub_stage == 2:
				var want6_2: float = clampf(maxf(0.70, focus_pos.y - float(b.pos3.y)), 0.70, 7.4)
				b.air_height = lerpf(float(b.air_height), want6_2, minf(1.0, delta * 12.0))
				b.skill_col = 8
				b.face_toward(_flat_dir(b.pos3, _pt(b, int(b.sub_step), focus_pos)))
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.state_timer = 0.42 * pc
					_sfx(audio, "swing", 0.14, -3.0)
			else:
				_hover_orbit(b, focus_pos, delta, 8.5, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		7: # LƯỚI LASER TỌA ĐỘ — 3D Coordinate Laser Matrix locking onto (focus_pos.x, focus_pos.y + 0.85, focus_pos.z) + nuclear sphere blast
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 8.5, 2.5, 2.95, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.86 * pc
					var gc7: Vector3 = _pt(b, 0, focus_pos)
					var gy7: float = world_map.get_ground_y(gc7.x, gc7.z) if world_map != null else 0.0
					var air_y7: float = maxf(gy7 + 0.85, tgt_c.y)
					var span7: float = 12.8
					for off7 in [-3.4, 3.4]:
						b.spawn_beam(vfx, Vector3(gc7.x - span7, gy7 + 0.45, gc7.z + off7), Vector3(gc7.x + span7, gy7 + 0.45, gc7.z + off7), 1.15, 0.74 * pc, Color("#38e4ff"), b.dmg(0.92))
						b.spawn_beam(vfx, Vector3(gc7.x - span7, air_y7, gc7.z + off7), Vector3(gc7.x + span7, air_y7, gc7.z + off7), 1.25, 0.74 * pc, Color("#38e4ff"), b.dmg(0.95))
						b.spawn_beam(vfx, Vector3(gc7.x + off7, air_y7, gc7.z - span7), Vector3(gc7.x + off7, air_y7, gc7.z + span7), 1.25, 0.74 * pc, Color("#38e4ff"), b.dmg(0.95))
						b.spawn_beam(vfx, Vector3(gc7.x - span7, maxf(gy7 + 0.4, air_y7 - 1.5), gc7.z + off7 * 0.8), Vector3(gc7.x + span7, air_y7 + 2.2, gc7.z - off7 * 0.8), 1.15, 0.74 * pc, Color("#ff3b72"), b.dmg(0.95))
					_beam_through(b, vfx, b.muzzle_3d(), tgt_c, 18.5, 1.25, 0.72 * pc, Color("#ffd858"), b.dmg(0.95))
					b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.3, 0.74 * pc, Color("#38e4ff"), b.dmg(0.96))
					var orig7: Vector3 = b.muzzle_3d(0.2)
					b.fire_wave(actions, orig7, b.aim_vel(orig7, focus_pos, 15.5, 0.85), b.dmg(0.88), Color("#ffd858"), 1.22, {"mode": "accel_lance", "accel": 15.0, "max_speed": 26.0}, 2.2)
					_sfx(audio, "boss_explode", 0.08, -4.0)
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 8.5, -2.5, 2.8, world_map)
				b.skill_col = 10
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		8: # KIẾM KHÍ BOOMERANG QUANG TỬ — Twin-rotor 3D-pitched photon boomerang discs
			if b.sub_stage == 0:
				var air8_0: float = _desired_air_for(b, focus_pos, 1.2, world_map, 1.2, 6.2)
				b.air_height = lerpf(float(b.air_height), air8_0, minf(1.0, delta * 9.0))
				b.skill_col = 8
				b.desired_scale = Vector3(1.18, 0.90, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.state_timer = 1.04 * pc
					var tgt8: Vector3 = _pt(b, 0, focus_pos)
					tgt8.y = focus_pos.y
					var repo8: Vector3 = _pt(b, 1, b.pos3)
					var orig8: Vector3 = b.muzzle_3d(0.15)
					var vel8_a: Vector3 = b.aim_vel(orig8, tgt8, 21.0, 0.85)
					var vel8_b: Vector3 = b.aim_vel(orig8, tgt8, 19.5, 0.85).rotated(Vector3.UP, 0.16)
					var ret_p8: Vector3 = Vector3(repo8.x, tgt_c.y, repo8.z)
					b.fire_wave(
						actions,
						orig8 + _flat_dir(orig8, tgt8) * 1.2,
						vel8_a,
						b.dmg(0.98),
						Color("#38e4ff"),
						1.78,
						{"mode": "boomerang", "out_time": 0.64 * pc, "hover_time": 0.22 * pc, "return_pos": ret_p8, "return_speed": 22.5},
						2.8
					)
					b.fire_wave(
						actions,
						orig8 + _flat_dir(orig8, tgt8).rotated(Vector3.UP, 0.16) * 1.2,
						vel8_b,
						b.dmg(0.92),
						Color("#ff3b72"),
						1.62,
						{"mode": "boomerang", "out_time": 0.68 * pc, "hover_time": 0.22 * pc, "return_pos": ret_p8, "return_speed": 22.5},
						2.8
					)
					_sfx(audio, "swing", 0.06, -3.0)
			elif b.sub_stage == 1:
				var air8_1: float = _desired_air_for(b, focus_pos, 1.15, world_map, 1.15, 6.2)
				b.air_height = lerpf(float(b.air_height), air8_1, minf(1.0, delta * 9.0))
				b.skill_col = 9
				var repo_dest: Vector3 = _pt(b, 1, b.pos3)
				var _done8: bool = _glide_dash(b, repo_dest, 16.0, delta, vfx, Color("#ff3b72"), 0.08)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		9: # PHÁO KÍCH QUỸ ĐẠO VỆ TINH — 11.6m sky-to-ground orbital laser pillars + aerial orbital airbursts
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 9.2, 3.2, 3.2, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					var prev_fp: Vector3 = _pt(b, 0, focus_pos)
					var est_vel: Vector3 = (focus_pos - prev_fp) / maxf(0.15, 0.44 * pc)
					est_vel.y = 0.0
					if est_vel.length() > 11.0:
						est_vel = est_vel.normalized() * 11.0
					b.skill_pts.clear()
					b.skill_pts.append(est_vel)
					b.state_timer = 1.02 * pc
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 9.2, -3.2, 3.0, world_map)
				b.skill_col = 10
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 4:
					var s_i: int = int(b.sub_step)
					b.sub_step = s_i + 1
					b.step_cd = 0.24 * pc
					var lead_v: Vector3 = _pt(b, 0, Vector3.ZERO)
					var lead_spot: Vector3 = b.clamp_arena(focus_pos + lead_v * (0.28 + float(s_i) * 0.14), 2.8)
					for side9 in [-1.0, 1.0]:
						var lat: Vector3 = Vector3(-float(s_i % 2) + 0.5, 0.0, float(s_i % 2) - 0.5).normalized()
						if lat.length_squared() < 0.01:
							lat = Vector3.RIGHT
						var imp_p: Vector3 = b.clamp_arena(lead_spot + lat * (side9 * 2.1), 2.4)
						var col9: Color = Color("#38e4ff") if side9 < 0.0 else Color("#ff3b72")
						b.spawn_tall_sigil(vfx, world_map, imp_p, 2.25, 0.42 * pc, col9, b.dmg(0.94), 11.6)
						var air_spot9: Vector3 = Vector3(imp_p.x, tgt_c.y + (0.85 if side9 > 0.0 else -0.35), imp_p.z)
						b.spawn_aerial_aoe(vfx, world_map, air_spot9, 2.45, 0.44 * pc, col9, b.dmg(0.88))
						b.spawn_beam(vfx, imp_p + Vector3(-0.6, 12.2, -0.4), imp_p, 0.85, 0.34 * pc, col9, 0)
						b.fire_wave(
							actions,
							imp_p + Vector3(-0.6, 13.8, -0.4),
							Vector3(lead_v.x * 0.22 + 0.4, -14.0, lead_v.z * 0.22 + 0.3),
							b.dmg(0.92),
							col9,
							1.35,
							{"mode": "rain_plunge", "grav": 18.0, "splash_count": 4, "splash_speed": 11.5, "spherical_3d": true},
							2.0
						)
					_sfx(audio, "magic", 0.08, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 4:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.5, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		10: # BÁNH RĂNG GIA TỐC HẠT — Rapid 3D-aimed accel_lance railgun slugs through golden spacetime gyro rings
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 10.2, 2.4, 1.8, world_map)
				b.skill_col = 8
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.02 * pc
			elif b.sub_stage == 1:
				_hover_orbit(b, focus_pos, delta, 10.2, 1.8, 1.65, world_map)
				b.skill_col = 10
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 6:
					var sh_i: int = int(b.sub_step)
					b.sub_step = sh_i + 1
					b.step_cd = 0.16 * pc
					var tgt10: Vector3 = b.cycle_to_next_target(focus_pos) if sh_i % 2 == 1 else focus_pos
					var d10: Vector3 = _flat_dir(b.pos3, tgt10)
					b.face_toward(d10)
					var muz10: Vector3 = b.muzzle_3d(0.1) + d10 * 1.4
					if vfx != null:
						vfx.spawn_dash_ring(muz10 + d10 * 0.8, atan2(d10.x, d10.z), Color("#ffd858"))
					var col10: Color = Color("#ffd858") if sh_i % 2 == 0 else Color("#38e4ff")
					b.fire_wave(actions, muz10, b.aim_vel(muz10, tgt10, 10.5, 0.85), b.dmg(0.90), col10, 1.28, {"mode": "accel_lance", "accel": 29.0, "max_speed": 31.5}, 2.2)
					_sfx(audio, "magic", 0.12, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 6:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.5, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		11: # TRƯỜNG ĐIỆN TỪ PHẢN ĐẨY — 3D EM field (emit_pull_push_3d) + 3D sphere AoEs + 3D zigzag_bolt discharges
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 6.2, 2.0, 0.85, world_map)
				b.skill_col = 8
				b.desired_scale = Vector3(1.18, 0.88, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.80 * pc
					var muz11: Vector3 = b.muzzle_3d()
					b.emit_slam_3d(actions, muz11, 5.6, b.dmg(0.94))
					b.spawn_aerial_aoe(vfx, world_map, muz11, 5.2, 0.56 * pc, Color("#38e4ff"), b.dmg(0.92))
					b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.0, 0.56 * pc, Color("#ffd858"), b.dmg(0.88))
					if vfx != null:
						vfx.add_trauma(0.64)
						vfx.spawn_shockwave_ring(b.pos3, 14.5, Color("#38e4ff"), 16.5, false)
					_sfx(audio, "boss_explode", 0.08, -2.5)
			elif b.sub_stage == 1:
				var air11_1: float = _desired_air_for(b, focus_pos, 0.90, world_map, 0.90, 6.4)
				b.air_height = lerpf(float(b.air_height), air11_1, minf(1.0, delta * 9.0))
				b.skill_col = 11
				if float(b.state_timer) > 0.35 * pc:
					b.emit_pull_push_3d(actions, b.muzzle_3d(), 15.0, -16.0, 0.90)
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 2:
					var z_b: int = int(b.sub_step)
					b.sub_step = z_b + 1
					b.step_cd = 0.34 * pc
					var ba11: float = float(b.spiral_angle) + float(z_b) * (TAU / 16.0)
					var orig11: Vector3 = b.muzzle_3d()
					var to_t11: Vector3 = tgt_c - orig11
					var cp11: float = clampf(atan2(to_t11.y, maxf(1.5, Vector2(to_t11.x, to_t11.z).length())), -0.90, 0.90)
					for k in range(8):
						var ak11: float = ba11 + float(k) * (TAU / 8.0)
						var pk11: float = clampf(cp11 + (0.16 if k % 2 == 0 else -0.14), -1.0, 1.0)
						var cpk11: float = cos(pk11)
						b.fire_orb(
							actions,
							orig11,
							Vector3(cos(ak11) * cpk11, sin(pk11), sin(ak11) * cpk11) * 13.8,
							b.dmg(0.84),
							Color("#38e4ff") if k % 2 == 0 else Color("#ffd858"),
							1.18,
							{"mode": "zigzag_bolt", "interval": 0.18, "angle": 0.82, "zig_sign": 1.0 if (k + z_b) % 2 == 0 else -1.0},
							2.5
						)
					_sfx(audio, "magic", 0.12, -4.0)
				if float(b.state_timer) <= 0.0 and int(b.sub_step) >= 2:
					b.sub_stage = 2
					b.state_timer = 0.28 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.0, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()

		12: # GIAO THỨC OMEGA-ZERO TẬN THẾ — Ultimate 3D Volumetric Lock: 3D Laser Matrix + Chrono-Nuclear Spheres + 11.6m Orbital Pillars + 3D Funnels + Aerial X-Blade
			if b.sub_stage == 0:
				_hover_orbit(b, focus_pos, delta, 8.8, 3.0, 3.3, world_map)
				b.skill_col = 8
				b.desired_scale = Vector3(1.12, 1.12, 1.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.18 * pc
					var fc12_xz: Vector3 = _pt(b, 0, focus_pos)
					var fc12: Vector3 = Vector3(fc12_xz.x, focus_pos.y, fc12_xz.z)
					var fc12_3d: Vector3 = _target_center(fc12)
					_spawn_halt_lance_wall(b, actions, vfx, fc12, 6, 8.6, 27.5, 0.16, 0.62 * pc, false)
					var elev12: Array[float] = [-1.8, 0.0, 1.9]
					var min_y12: float = float(b.pos3.y) + 0.55
					for i in range(12):
						var a12: float = float(b.spiral_angle) + float(i) * (TAU / 12.0)
						var el12: float = elev12[i % elev12.size()]
						var r12: float = 7.0 * cos(clampf(el12 / 7.0, -0.45, 0.45))
						var mp12: Vector3 = b.clamp_arena(Vector3(fc12_3d.x + cos(a12) * r12, maxf(min_y12, fc12_3d.y + el12), fc12_3d.z + sin(a12) * r12), 2.4)
						b.fire_wave(actions, mp12, (fc12_3d - mp12).normalized() * 12.4, b.dmg(0.86), Color("#ffd858") if i % 2 == 0 else Color("#ff3b72"), 1.18, {"mode": "time_freeze_resume", "freeze_at": 0.10, "freeze_dur": 0.65 * pc, "resume_mult": 1.78}, 2.7)
					var span12: float = 11.5
					b.spawn_beam(vfx, Vector3(fc12_3d.x - span12, maxf(min_y12, fc12_3d.y - 1.4), fc12_3d.z - 2.6), Vector3(fc12_3d.x + span12, fc12_3d.y + 1.8, fc12_3d.z + 2.6), 1.15, 0.68 * pc, Color("#38e4ff"), b.dmg(0.92))
					b.spawn_beam(vfx, Vector3(fc12_3d.x - span12, fc12_3d.y + 1.8, fc12_3d.z + 2.6), Vector3(fc12_3d.x + span12, maxf(min_y12, fc12_3d.y - 1.4), fc12_3d.z - 2.6), 1.15, 0.68 * pc, Color("#ff3b72"), b.dmg(0.92))
					b.spawn_aerial_aoe(vfx, world_map, fc12_3d, 3.8, 0.72 * pc, Color("#ff3b72"), b.dmg(1.02))
					var d_init12: Vector3 = _flat_dir(b.pos3, focus_pos)
					b.skill_floats.clear()
					b.skill_floats.append(atan2(d_init12.z, d_init12.x))
					_sfx(audio, "magic", 0.05, -2.5)
			elif b.sub_stage == 1:
				var air12_1: float = _desired_air_for(b, focus_pos, 2.6, world_map, 2.6, 7.4)
				b.air_height = lerpf(float(b.air_height), air12_1, minf(1.0, delta * 7.0))
				b.vel3 = Vector3.ZERO
				b.skill_col = 10
				if float(b.step_cd) <= 0.0 and int(b.sub_step) < 7:
					var hb_i: int = int(b.sub_step)
					b.sub_step = hb_i + 1
					b.step_cd = 0.14 * pc
					var base12: float = _flt(b, 0, float(b.spiral_angle))
					var sw12: float = base12 + lerpf(-deg_to_rad(60.0), deg_to_rad(60.0), float(hb_i) / 6.0)
					var orig12: Vector3 = b.muzzle_3d(0.2)
					var to_c12: Vector3 = tgt_c - orig12
					var live_p12: float = clampf(atan2(to_c12.y, maxf(1.5, Vector2(to_c12.x, to_c12.z).length())), -0.85, 0.85)
					var cp12: float = cos(live_p12)
					var sd12: Vector3 = Vector3(cos(sw12) * cp12, sin(live_p12), sin(sw12) * cp12)
					b.face_toward(Vector3(cos(sw12), 0.0, sin(sw12)))
					b.spawn_beam(vfx, orig12, orig12 + sd12 * 19.0, 2.05, 0.24 * pc, Color("#38e4ff"), b.dmg(1.10))
					b.spawn_beam(vfx, orig12, orig12 + sd12 * 19.0, 1.05, 0.22 * pc, Color("#ff3b72"), 0)
					if hb_i == 2 or hb_i == 5:
						var p_off12: Vector3 = Vector3(2.4 if hb_i == 2 else -2.4, 0.0, 0.0)
						b.spawn_tall_sigil(vfx, world_map, focus_pos + p_off12, 2.35, 0.54 * pc, Color("#38e4ff") if hb_i == 2 else Color("#ff3b72"), b.dmg(0.96), 11.6)
					_sfx(audio, "magic", 0.08, -4.0)
				if float(b.state_timer) <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.62 * pc
					var fin_d: Vector3 = _flat_dir(b.pos3, focus_pos)
					var fin_end: Vector3 = b.clamp_arena(focus_pos + fin_d * 6.5, 3.0)
					b.skill_pts.clear()
					b.skill_pts.append(fin_end)
					if vfx != null:
						vfx.show_floor_dash_lane(b.pos3, fin_end, 2.8, 0.45 * pc)
					b.spawn_beam(vfx, b.muzzle_3d(), _target_center(fin_end), 1.85, 0.45 * pc, Color("#ff3b72"), 0)
					_sfx(audio, "swing", 0.06, -2.0)
			elif b.sub_stage == 2:
				var air12_2: float = clampf(maxf(0.75, focus_pos.y - float(b.pos3.y)), 0.75, 7.4)
				b.air_height = lerpf(float(b.air_height), air12_2, minf(1.0, delta * 12.0))
				b.skill_col = 11
				b.desired_scale = Vector3(1.24, 0.88, 1.0)
				var fin_dest: Vector3 = _pt(b, 0, focus_pos)
				fin_dest.y = focus_pos.y
				if _glide_dash(b, fin_dest, 36.0, delta, vfx, Color("#ff3b72"), 0.045, true) or float(b.state_timer) <= 0.0:
					var muz12_f: Vector3 = b.muzzle_3d()
					b.emit_slam_3d(actions, muz12_f, 6.0, b.dmg(1.08))
					b.spawn_aerial_aoe(vfx, world_map, tgt_c, 3.6, 0.56 * pc, Color("#38e4ff"), b.dmg(1.02))
					if vfx != null:
						vfx.add_trauma(0.75)
						vfx.spawn_shockwave_ring(b.pos3, 14.5, Color("#ff3b72"), 16.0, true)
					var df12: Vector3 = _flat_dir(b.pos3, focus_pos)
					b.fire_radial_3d(actions, muz12_f, focus_pos, 8, 20.5, b.dmg(0.96), Color("#ff3b72"), 1.48, {"mode": "accel_lance", "accel": 18.0, "max_speed": 29.0}, 2.2, true, atan2(df12.z, df12.x) + 0.785)
					_sfx(audio, "boss_explode", 0.05, -2.0)
					b.sub_stage = 3
					b.state_timer = 0.36 * pc
			else:
				_hover_orbit(b, focus_pos, delta, 8.5, 2.0, float(b.base_hover_height), world_map)
				b.skill_col = 4
				if float(b.state_timer) <= 0.0:
					b.finish_skill()
