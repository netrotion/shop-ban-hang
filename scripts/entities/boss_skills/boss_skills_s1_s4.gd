class_name BossSkillsS1S4
extends RefCounted

## Modular Handcrafted Skill Pack 1: Story Bosses S1..S4 (4 Bosses x 12 Skills = 48 Distinct Skills)
##   - S1: boss_s1_prism_slime_emperor   (Hoang De Slime Lang Kinh Gelora)
##   - S2: boss_s2_astral_watcher_oculus (Nhan Tinh Canh Gac Orbis)
##   - S3: boss_s3_warden_graveknight    (Ho Mo Co Ky Si Ossian)
##   - S4: boss_s4_vespera_matriarch     (Nu Hoang Ong Pha Le Vespera)

const S1_LABELS: Array[String] = [
	"ĐẠI ĐỊA CHẤN HOÀNG THẠCH",
	"BONG BÓNG THẠCH NẢY",
	"PHÂN BÀO HOÀNG GIA",
	"VƯƠNG MIỆN TÁN SẮC",
	"SÓNG THẠCH ĐÀN HỒI",
	"MƯA GIỌT THẠCH LĂNG KÍNH",
	"BẪY KEO NGỌC LỤC",
	"KIẾM THÁNH KHÚC XẠ",
	"LĂN NGHIỀN HOÀNG ĐẾ",
	"THÁP PHÁO VƯƠNG MIỆN",
	"THỦY TRIỀU THẠCH CỘNG HƯỞNG",
	"ĐẠI HỒNG THỦY LĂNG KÍNH",
]

const S2_LABELS: Array[String] = [
	"TIA TỬ QUANG QUÉT VÒNG",
	"ĐỒNG TỬ TRUY KÍCH",
	"TÁM XÚC TU NHÃN CẦU",
	"KÍNH THIÊN VĂN HỘI TỤ",
	"NHÃN CẦU THÁM THÍNH",
	"LĂNG KÍNH KHÚC XẠ GẤP KHÚC",
	"VÒNG BÁNH RĂNG THIÊN CẦU",
	"ÁNH NHÌN HÓA ĐÁ",
	"CHỚP MẮT KHÔNG GIAN",
	"THẬP TỰ TINH ĐỒ",
	"MƯA SAO BĂNG NHÃN TINH",
	"THIÊN NHÃN TOÀN TRI",
]

const S3_LABELS: Array[String] = [
	"LƯỠI HÁI HỒI TOÀN",
	"ĐẠI KHIÊN XUNG PHONG",
	"VÒNG QUÉT XÍCH TỬ THẦN",
	"ĐÈN LỒNG TRIỆU HỒN",
	"MỘ BIA TRỒI ĐẤT",
	"TIẾNG CHUÔNG NHÀ THỜ CỔ",
	"BƯỚC NHẢY ĐOẠT MỆNH",
	"LỒNG XƯƠNG GIAM CẦM",
	"SONG TRẢM ÂM DƯƠNG",
	"SƯƠNG MÙ NGHĨA ĐỊA",
	"XÍCH HỒN KÉO NGƯỢC",
	"BẢN ÁN ĐẠI THÁNH ĐƯỜNG",
]

const S4_LABELS: Array[String] = [
	"LIÊN TIỄN NGÒI PHA LÊ",
	"VŨ ĐIỆU LƯỚT NGANG HOÀNG HẬU",
	"BẦY ONG CẢM TỬ",
	"MẬT ĐỘC NHỎ GIỌT",
	"TRẬN PHÁP LỤC GIÁC TỔ ONG",
	"THỦY LÔI PHẤN HOA KHÔNG TRUNG",
	"CÚ CHÍCH XUYÊN GIÁP",
	"CÁNH KÍNH BÃO PHẤN",
	"TRỨNG ONG PHA LÊ NỞ RỘ",
	"ĐƯỜNG BAY SỐ TÁM TỬ THẦN",
	"MƯA KIM THIÊN ĐỈNH",
	"CƠN THỊNH NỘ TỔ ONG HOÀNG GIA",
]


static func get_all_labels(boss_id: String) -> Array[String]:
	var out: Array[String] = []
	match boss_id:
		"boss_s1_prism_slime_emperor":
			out.assign(S1_LABELS)
		"boss_s2_astral_watcher_oculus":
			out.assign(S2_LABELS)
		"boss_s3_warden_graveknight":
			out.assign(S3_LABELS)
		"boss_s4_vespera_matriarch":
			out.assign(S4_LABELS)
		_:
			out.assign(S1_LABELS)
	return out


static func get_skill_label(boss_id: String, sk: int) -> String:
	var labels: Array[String] = get_all_labels(boss_id)
	var idx: int = clampi(sk - 1, 0, labels.size() - 1)
	if idx >= 0 and idx < labels.size():
		return labels[idx]
	return "TUYỆT KỸ #" + str(sk)


static func start_skill(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var bid: String = String(b.boss_id)
	match bid:
		"boss_s1_prism_slime_emperor":
			_start_s1(b, sk, focus_pos, vfx, audio)
		"boss_s2_astral_watcher_oculus":
			_start_s2(b, sk, focus_pos, vfx, audio)
		"boss_s3_warden_graveknight":
			_start_s3(b, sk, focus_pos, vfx, audio)
		"boss_s4_vespera_matriarch":
			_start_s4(b, sk, focus_pos, vfx, audio)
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
		"boss_s1_prism_slime_emperor":
			_step_s1(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_s2_astral_watcher_oculus":
			_step_s2(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_s3_warden_graveknight":
			_step_s3(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
		"boss_s4_vespera_matriarch":
			_step_s4(b, sk, delta, world_map, focus_pos, vfx, audio, actions)
		_:
			b.finish_skill()


# ==============================================================================
# SHARED TACTICAL HELPERS
# ==============================================================================

static func _flat_dir(from_p: Vector3, to_p: Vector3) -> Vector3:
	var d: Vector3 = Vector3(to_p.x - from_p.x, 0.0, to_p.z - from_p.z)
	if d.length_squared() < 0.0004:
		return Vector3.FORWARD
	return d.normalized()


static func _ground_y(world_map: World3DMap, p: Vector3) -> float:
	if world_map != null:
		return world_map.get_ground_y(p.x, p.z)
	return p.y


static func _prism_col(idx: int) -> Color:
	var m: int = posmod(idx, 6)
	match m:
		0:
			return Color("#48e690")
		1:
			return Color("#54e6ff")
		2:
			return Color("#ffe266")
		3:
			return Color("#ff68b8")
		4:
			return Color("#8f78ff")
		_:
			return Color("#6bffd8")


static func _sfx(audio: AudioManager, key: String, pitch_var: float = 0.08, vol_db: float = -5.0) -> void:
	if audio != null:
		audio.play_sfx(key, pitch_var, vol_db)


static func _burst(vfx: VfxManager, pos: Vector3, col: Color, count: int = 8, spd: float = 5.5, emi: bool = true) -> void:
	if vfx != null:
		vfx.spawn_burst(pos, col, count, spd, emi)


static func _shockwave(vfx: VfxManager, center: Vector3, max_r: float, col: Color, spd: float, harmless: bool = false) -> void:
	if vfx != null:
		vfx.spawn_shockwave_ring(center, max_r, col, spd, harmless)


static func _banner_text(b: Variant, vfx: VfxManager, txt: String, col: Color) -> void:
	if vfx != null:
		var p: Vector3 = b.pos3
		var ah: float = float(b.air_height)
		vfx.spawn_floating_text(p + Vector3(0.0, 3.2 + ah, 0.0), txt, col, 1.25)


static func _track_air_alt(b: Variant, focus_pos: Vector3, world_map: World3DMap, delta: float, min_h: float, max_h: float, offset_y: float = 0.75) -> void:
	var alt_tgt: float = float(b.target_alt(focus_pos, world_map))
	var want_h: float = clampf(maxf(min_h, alt_tgt + offset_y), min_h, max_h)
	b.air_height = lerpf(float(b.air_height), want_h, minf(1.0, delta * 6.5))


# ==============================================================================
# S1: PRISM SLIME EMPEROR GELORA (12 UNIQUE SKILLS)
# ==============================================================================

static func _start_s1(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var c: Color = b.pcol()
	var p: Vector3 = b.pos3
	b.sub_stage = 0
	b.sub_step = 0
	b.step_cd = 0.0
	b.vel3 = Vector3.ZERO
	match sk:
		1: # DAI DIA CHAN HOANG THACH
			b.state_timer = 0.34 * pc
			b.skill_floats = [3.2, 5.2, 7.4]
			_sfx(audio, "jump", 0.08, -5.0)
			_burst(vfx, p + Vector3(0.0, 0.5, 0.0), c, 8, 5.2, true)
		2: # BONG BONG THACH NAY
			b.state_timer = 0.36 * pc
			_sfx(audio, "magic", 0.08, -5.0)
			_burst(vfx, p + Vector3(0.0, 1.2, 0.0), Color("#54e6ff"), 10, 5.6, true)
		3: # PHAN BAO HOANG GIA
			b.state_timer = 0.44 * pc
			_sfx(audio, "boss_roar", 0.08, -6.0)
			_burst(vfx, p + Vector3(0.0, 1.2, 0.0), c, 14, 6.8, true)
		4: # VUONG MIEN TAN SAC
			b.state_timer = 0.40 * pc
			b.custom_air_override = true
			b.spiral_angle = atan2(b.aim_dir.z, b.aim_dir.x)
			_sfx(audio, "magic", 0.06, -4.5)
		5: # SONG THACH DAN HOI
			b.state_timer = 0.48 * pc
			_sfx(audio, "mine_hit", 0.08, -5.0)
		6: # MUA GIOT THACH LANG KINH
			b.state_timer = 0.34 * pc
			b.custom_air_override = true
			b.skill_pts = [p, focus_pos]
			_sfx(audio, "jump", 0.05, -4.0)
		7: # BAY KEO NGOC LUC
			b.state_timer = 0.38 * pc
			b.target_pos = focus_pos
			_sfx(audio, "magic", 0.08, -5.0)
		8: # KIEM THANH KHUC XA
			b.state_timer = 0.44 * pc
			var d8: Vector3 = _flat_dir(p, focus_pos)
			b.aim_dir = d8
			if vfx != null:
				vfx.show_floor_dash_lane(p, p + d8 * 14.0, 2.2, 0.44 * pc)
			_sfx(audio, "swing", 0.08, -4.5)
		9: # LAN NGHIEN HOANG DE
			b.state_timer = 0.40 * pc
			var d9: Vector3 = _flat_dir(p, focus_pos)
			var perp9: Vector3 = Vector3(-d9.z, 0.0, d9.x)
			var w1: Vector3 = b.clamp_arena(focus_pos + d9 * 3.8 + perp9 * 4.2, 4.5)
			var w2: Vector3 = b.clamp_arena(focus_pos - perp9 * 6.5, 4.5)
			var w3: Vector3 = b.clamp_arena(focus_pos - d9 * 5.2 + perp9 * 2.5, 4.5)
			b.skill_pts = [p, w1, w2, w3]
			if vfx != null:
				vfx.show_floor_dash_lane(p, w1, 2.4, 0.42 * pc)
			_sfx(audio, "boss_roar", 0.1, -6.0)
		10: # THAP PHAO VUONG MIEN
			b.state_timer = 0.38 * pc
			var anchor: Vector3 = b.clamp_arena(p.lerp(focus_pos, 0.48), 4.0)
			b.skill_pts = [anchor, p]
			_burst(vfx, anchor + Vector3(0.0, 1.5, 0.0), Color("#ffe266"), 14, 6.5, true)
			_sfx(audio, "magic", 0.05, -4.5)
		11: # THUY TRIEU THACH CONG HUONG
			b.state_timer = 0.40 * pc
			b.skill_pts = [p]
			_sfx(audio, "magic", 0.06, -4.0)
			_burst(vfx, p + Vector3(0.0, 1.1, 0.0), c, 12, 6.2, true)
		12: # DAI HONG THUY LANG KINH
			b.state_timer = 0.46 * pc
			b.custom_air_override = true
			_banner_text(b, vfx, "ĐẠI HỒNG THỦY LĂNG KÍNH!", Color("#64ffbe"))
			_sfx(audio, "boss_roar", 0.04, -2.5)
			_burst(vfx, p + Vector3(0.0, 1.4, 0.0), Color("#54e6ff"), 18, 7.8, true)
		_:
			b.finish_skill()


static func _step_s1(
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
	var c: Color = b.pcol()
	var c2: Color = b.secondary_color
	var p: Vector3 = b.pos3
	b.state_timer -= delta
	b.step_cd -= delta

	match sk:
		1: # 3 rhythmic royal hops growing in height (3.2m -> 5.2m -> 7.4m, boosted vs airborne targets)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.28, 0.72, 1.0)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.state_timer <= 0.0:
					var hop_i: int = clampi(b.sub_step, 0, 2)
					var tgt: Vector3 = b.cycle_to_next_target(focus_pos)
					var d_hop: Vector3 = _flat_dir(p, tgt)
					var dist_h: float = minf(9.5, Vector2(tgt.x - p.x, tgt.z - p.z).length() + 1.1)
					var land_p: Vector3 = b.clamp_arena(p + d_hop * dist_h, 3.2)
					land_p.y = _ground_y(world_map, land_p)
					b.skill_pts = [p, land_p]
					var dur_h: float = (0.56 + float(hop_i) * 0.12) * pc
					var air_boost1: float = clampf(float(b.target_alt(focus_pos, world_map)), 0.0, 4.5) if b.is_target_airborne(focus_pos, world_map) else 0.0
					b.skill_floats = [3.2 + air_boost1, 5.2 + air_boost1, 7.4 + air_boost1, dur_h]
					b.custom_air_override = true
					b.spawn_sigil(vfx, world_map, land_p, 3.2 + float(hop_i) * 0.65, dur_h, c, 0, false)
					_sfx(audio, "jump", 0.08, -4.5)
					b.sub_stage = 1
					b.state_timer = dur_h
			elif b.sub_stage == 1:
				b.skill_col = 9 + (b.sub_step % 3)
				var hop_i2: int = clampi(b.sub_step, 0, 2)
				var peak: float = float(b.skill_floats[hop_i2]) if b.skill_floats.size() >= 4 else 4.5
				var dur2: float = float(b.skill_floats[3]) if b.skill_floats.size() >= 4 else 0.62
				var u: float = clampf(1.0 - (b.state_timer / maxf(0.05, dur2)), 0.0, 1.0)
				var p0: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 2 else p
				var p1: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 2 else focus_pos
				b.pos3 = p0.lerp(p1, u)
				b.air_height = 4.0 * peak * u * (1.0 - u)
				b.desired_scale = Vector3(0.82, 1.26, 1.0) if u < 0.5 else Vector3(0.86, 1.20, 1.0)
				if hop_i2 >= 1 and b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.08
					b.spawn_afterimage(vfx, _prism_col(hop_i2), 0.25)
				if b.state_timer <= 0.0:
					b.pos3 = p1
					b.air_height = 0.0
					var slam_r: float = 3.8 + float(hop_i2) * 0.90
					b.emit_slam(actions, p1, slam_r, b.dmg(0.82 + float(hop_i2) * 0.14), 3.2)
					_shockwave(vfx, p1, 10.5 + float(hop_i2) * 1.8, _prism_col(hop_i2), 10.2 + float(hop_i2) * 1.2, false)
					_burst(vfx, p1 + Vector3(0.0, 0.5, 0.0), _prism_col(hop_i2), 12 + hop_i2 * 4, 7.2, true)
					if vfx != null:
						vfx.add_trauma(0.28 + float(hop_i2) * 0.14)
					_sfx(audio, "boss_explode", 0.12, -5.0)
					var orb_n: int = 5 + hop_i2 * 2
					var gy1: float = _ground_y(world_map, p1)
					for k in range(orb_n):
						var a: float = float(k) * TAU / float(orb_n) + float(hop_i2) * 0.35
						var ov: Vector3 = Vector3(cos(a) * 11.5, 4.8 + float(hop_i2) * 1.2, sin(a) * 11.5)
						b.fire_orb(actions, Vector3(p1.x, gy1 + 0.7, p1.z), ov, b.dmg(0.68), _prism_col(k + hop_i2), 1.05, {"mode": "gravity_bounce", "grav": 20.0, "bounces": 2, "restitution": 0.72, "splash_count": 0}, 2.4)
					if b.sub_step < 2:
						b.sub_step += 1
						b.sub_stage = 0
						b.state_timer = 0.22 * pc
					else:
						b.sub_stage = 2
						b.custom_air_override = false
						b.state_timer = 0.36 * pc
			else:
				b.skill_col = 8
				b.desired_scale = Vector3(1.32, 0.70, 1.0).lerp(Vector3.ONE, clampf(1.0 - b.state_timer / maxf(0.05, 0.36 * pc), 0.0, 1.0))
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # BONG BONG THACH NAY: lob gravity_bounce globes in 3 staggered fans w/ 3D spherical splashes
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.25, 1.16, 1.0)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.15 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				var pulse_s: float = 1.0 + 0.16 * sin(b.state_timer * 18.0)
				b.desired_scale = Vector3(pulse_s, 1.0 / pulse_s, 1.0)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.step_cd <= 0.0 and b.sub_step < 3:
					b.step_cd = 0.35 * pc
					var orig2: Vector3 = b.muzzle_3d(0.30)
					var d_aim: Vector3 = _flat_dir(p, focus_pos)
					var base_a: float = atan2(d_aim.z, d_aim.x)
					var air_vy2: float = clampf(float(b.target_alt(focus_pos, world_map)) * 0.65, 0.0, 3.6) if b.is_target_airborne(focus_pos, world_map) else 0.0
					var cnt: int = 5
					for k in range(cnt):
						var off: float = (float(k) - 2.0) * 0.23 + (0.09 if b.sub_step % 2 == 1 else 0.0)
						var a: float = base_a + off
						var spd: float = 11.2 + float(k % 2) * 2.2
						var vy: float = 8.4 + float((k + b.sub_step) % 3) * 1.6 + air_vy2
						var vel_b: Vector3 = Vector3(cos(a) * spd, vy, sin(a) * spd)
						var kin_b: Dictionary = {"mode": "gravity_bounce", "grav": 22.0, "bounces": 3, "restitution": 0.78, "splash_count": 4, "splash_speed": 11.2, "spherical_3d": true}
						b.fire_orb(actions, orig2, vel_b, b.dmg(0.75), _prism_col(k + b.sub_step), 1.24, kin_b, 3.2)
					_sfx(audio, "magic", 0.1, -5.0)
					_burst(vfx, orig2, c2, 8, 5.2, true)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.32 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # PHAN BAO HOANG GIA: split_cluster blobs + royal slime guard minion
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.34, 0.82, 1.0)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.96 * pc
			elif b.sub_stage == 1:
				b.skill_col = 11
				b.desired_scale = Vector3(1.22, 0.88, 1.0)
				if b.step_cd <= 0.0 and b.sub_step < 3:
					b.step_cd = 0.28 * pc
					var orig3: Vector3 = b.muzzle_3d(0.40)
					var d_aim3: Vector3 = _flat_dir(p, focus_pos)
					var spread: float = (float(b.sub_step) - 1.0) * 0.42
					var vel3_o: Vector3 = b.aim_vel(orig3, focus_pos, 12.2, 0.85, 0.14).rotated(Vector3.UP, spread)
					var kin_sc: Dictionary = {"mode": "split_cluster", "split_at": 0.58, "grav": 5.2, "count": 5, "child_speed": 11.8, "spherical_3d": true, "child_kin": {}}
					b.fire_orb(actions, orig3, vel3_o, b.dmg(0.88), _prism_col(b.sub_step), 1.65, kin_sc, 2.4)
					_sfx(audio, "magic", 0.08, -4.5)
					if b.sub_step == 1:
						var perp3: Vector3 = Vector3(-d_aim3.z, 0.0, d_aim3.x)
						var m_pos: Vector3 = b.clamp_arena(p + perp3 * 3.4 + d_aim3 * 2.0, 3.2)
						m_pos.y = _ground_y(world_map, m_pos)
						b.emit_minion(actions, m_pos, "slime")
						_burst(vfx, m_pos + Vector3(0.0, 0.7, 0.0), c, 12, 5.5, true)
						if b.mp_player_count >= 2:
							var m_pos2: Vector3 = b.clamp_arena(p - perp3 * 3.4 + d_aim3 * 2.0, 3.2)
							m_pos2.y = _ground_y(world_map, m_pos2)
							b.emit_minion(actions, m_pos2, "slime")
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # VUONG MIEN TAN SAC: levitates crown aura firing 8 rainbow shards pitched toward player 3D Y
			if b.sub_stage == 0:
				b.skill_col = 8
				var u4: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.40 * pc), 0.0, 1.0)
				b.air_height = lerpf(0.0, 2.6, u4)
				b.desired_scale = Vector3(0.92, 1.16, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.48 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				b.air_height = 2.6 + sin(b.state_timer * 6.0) * 0.24
				b.desired_scale = Vector3(1.12, 1.08, 1.0)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.step_cd <= 0.0 and b.sub_step < 4:
					b.step_cd = 0.35 * pc
					b.spiral_angle += 0.34
					var orig4: Vector3 = b.muzzle_3d(0.25)
					var kin4: Dictionary = {"mode": "accel_lance", "accel": 12.0, "max_speed": 20.0}
					b.fire_radial_3d(actions, orig4, focus_pos, 8, 11.2, b.dmg(0.72), _prism_col(b.sub_step), 1.10, kin4, 2.5, false, b.spiral_angle)
					b.fire_orb(actions, orig4, b.aim_vel(orig4, focus_pos, 12.6, 0.85, 0.0), b.dmg(0.76), _prism_col(b.sub_step + 3), 1.16, kin4, 2.5)
					_burst(vfx, orig4, _prism_col(b.sub_step), 10, 6.0, true)
					_sfx(audio, "magic", 0.08, -4.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.36 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # SONG THACH DAN HOI: compresses flat (1.38, 0.58, 1.0) then pops emitting double shockwaves + low fast ring orbs
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.sub_step == 0:
					b.sub_step = 1
					b.spawn_sigil(vfx, world_map, p, 4.8, 0.48 * pc, c, 0, false)
				b.desired_scale = Vector3(1.38, 0.58, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.custom_air_override = true
					b.state_timer = 0.56 * pc
					var gy5: float = _ground_y(world_map, p)
					b.emit_slam(actions, p, 4.6, b.dmg(0.92), 1.35)
					_shockwave(vfx, p, 11.5, c, 9.0, false)
					_shockwave(vfx, p, 14.5, c2, 13.0, false)
					_burst(vfx, p + Vector3(0.0, 0.8, 0.0), c2, 16, 8.2, true)
					if vfx != null:
						vfx.add_trauma(0.50)
					_sfx(audio, "boss_explode", 0.06, -4.0)
					for k in range(10):
						var a5: float = float(k) * (TAU / 10.0)
						b.fire_orb(actions, Vector3(p.x, gy5 + 0.58, p.z), Vector3(cos(a5) * 14.8, 0.0, sin(a5) * 14.8), b.dmg(0.75), _prism_col(k), 1.12, {"mode": "straight"}, 2.3)
			elif b.sub_stage == 1:
				b.skill_col = 9
				var u5: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.56 * pc), 0.0, 1.0)
				b.air_height = 4.0 * 3.4 * u5 * (1.0 - u5)
				b.desired_scale = Vector3(0.76, 1.38, 1.0) if u5 < 0.5 else Vector3(1.18, 0.82, 1.0)
				if b.state_timer <= 0.0:
					b.air_height = 0.0
					b.custom_air_override = false
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				b.desired_scale = Vector3(1.26, 0.76, 1.0).lerp(Vector3.ONE, clampf(1.0 - b.state_timer / maxf(0.05, 0.34 * pc), 0.0, 1.0))
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # MUA GIOT THACH LANG KINH: leaps 10.5m off-screen raining rain_plunge drops before crashing down
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.34, 0.64, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.44 * pc
					_sfx(audio, "jump", 0.05, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 9
				var u6: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.44 * pc), 0.0, 1.0)
				b.air_height = lerpf(0.0, 10.5, u6 * (2.0 - u6))
				b.desired_scale = Vector3(0.74, 1.36, 1.0)
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.08
					b.spawn_afterimage(vfx, c, 0.25)
				if b.state_timer <= 0.0:
					b.air_height = 10.5
					b.sub_stage = 2
					b.step_cd = 0.0
					b.state_timer = 1.35 * pc
					b.spawn_sigil(vfx, world_map, focus_pos, 4.4, 1.62 * pc, c2, 0, false)
			elif b.sub_stage == 2:
				b.skill_col = 10
				b.air_height = 10.5
				var track_d: Vector3 = _flat_dir(p, focus_pos)
				b.pos3 += track_d * (6.2 * delta)
				if b.step_cd <= 0.0:
					b.step_cd = 0.16 * pc
					for _j in range(2):
						var ox: float = randf_range(-4.5, 4.5)
						var oz: float = randf_range(-4.5, 4.5)
						var drop_p: Vector3 = b.clamp_arena(focus_pos + Vector3(ox, 0.0, oz), 2.8)
						var gy6: float = _ground_y(world_map, drop_p)
						var drop_y6: float = maxf(gy6 + 10.4, focus_pos.y + 6.2)
						var kin6: Dictionary = {"mode": "rain_plunge", "grav": 16.5, "splash_count": 4, "splash_speed": 10.8, "spherical_3d": true}
						b.fire_orb(actions, Vector3(drop_p.x, drop_y6, drop_p.z), Vector3(randf_range(-1.6, 1.6), -3.5, randf_range(-1.6, 1.6)), b.dmg(0.76), _prism_col(b.sub_step), 1.18, kin6, 2.6)
						b.sub_step += 1
					_sfx(audio, "magic", 0.14, -6.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					var crash_dst: Vector3 = b.clamp_arena(focus_pos, 3.0)
					crash_dst.y = _ground_y(world_map, crash_dst)
					b.skill_pts = [p, crash_dst]
					b.spawn_sigil(vfx, world_map, crash_dst, 4.8, 0.34 * pc, c, 0, false)
					b.state_timer = 0.34 * pc
			elif b.sub_stage == 3:
				b.skill_col = 11
				var u6d: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.34 * pc), 0.0, 1.0)
				var s_p: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 2 else p
				var e_p: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 2 else focus_pos
				b.pos3 = s_p.lerp(e_p, u6d)
				b.air_height = lerpf(10.5, 0.0, u6d * u6d)
				b.desired_scale = Vector3(0.76, 1.38, 1.0)
				if b.state_timer <= 0.0:
					b.pos3 = e_p
					b.air_height = 0.0
					b.custom_air_override = false
					b.emit_slam(actions, e_p, 4.8, b.dmg(1.12), 1.55)
					_shockwave(vfx, e_p, 13.5, c, 12.0, false)
					_burst(vfx, e_p + Vector3(0.0, 0.8, 0.0), c2, 18, 8.8, true)
					if vfx != null:
						vfx.add_trauma(0.65)
					_sfx(audio, "boss_explode", 0.05, -3.5)
					b.sub_stage = 4
					b.state_timer = 0.36 * pc
			else:
				b.skill_col = 8
				b.desired_scale = Vector3(1.36, 0.66, 1.0).lerp(Vector3.ONE, clampf(1.0 - b.state_timer / maxf(0.05, 0.36 * pc), 0.0, 1.0))
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # BAY KEO NGOC LUC: flings 8 sticky lingering_mine gel puddles in perimeter ring around player
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.24, 0.84, 1.0)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.65 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				if b.step_cd <= 0.0 and b.sub_step < 8:
					b.step_cd = 0.06 * pc
					var a7: float = float(b.sub_step) * (TAU / 8.0)
					var trap_spot: Vector3 = b.clamp_arena(b.target_pos + Vector3(cos(a7) * 4.8, 0.0, sin(a7) * 4.8), 2.5)
					var gy7: float = _ground_y(world_map, trap_spot)
					var orig7: Vector3 = p.lerp(trap_spot, 0.32)
					orig7.y = maxf(p.y, gy7) + 0.72
					var v7: Vector3 = (Vector3(trap_spot.x, gy7 + 0.55, trap_spot.z) - orig7) * 5.1
					var kin7: Dictionary = {"mode": "lingering_mine", "rise_speed": 0.0, "burst_count": 6, "burst_speed": 10.5}
					b.fire_orb(actions, orig7, v7, b.dmg(0.75), c if b.sub_step % 2 == 0 else c2, 1.28, kin7, 2.45)
					_sfx(audio, "mine_hit", 0.14, -6.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
					var d7: Vector3 = _flat_dir(p, focus_pos)
					b.vel3 = -d7 * 6.5
			else:
				b.skill_col = 8
				b.pos3 += b.vel3 * delta
				b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 5.0))
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # KIEM THANH KHUC XA: projects swallowed Royal Relic Sword as 3 giant boomerang waves
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(0.88, 1.24, 1.0)
				b.face_toward(b.aim_dir)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.90 * pc
			elif b.sub_stage == 1:
				b.skill_col = 11
				b.desired_scale = Vector3(1.18, 0.96, 1.0)
				if b.step_cd <= 0.0 and b.sub_step < 3:
					b.step_cd = 0.24 * pc
					var orig8: Vector3 = b.muzzle_3d(0.20)
					var ang_off: float = (float(b.sub_step) - 1.0) * 0.40
					var v8_wave: Vector3 = b.aim_vel(orig8, focus_pos, 18.5, 0.85, 0.0).rotated(Vector3.UP, ang_off)
					var w_col: Color = Color("#ffe266") if b.sub_step == 1 else c2
					var kin8: Dictionary = {"mode": "boomerang", "out_time": 0.72, "hover_time": 0.22, "return_pos": orig8, "return_speed": 21.5}
					b.fire_wave(actions, orig8, v8_wave, b.dmg(0.95), w_col, 1.65, kin8, 2.5)
					_burst(vfx, orig8, w_col, 10, 6.2, true)
					_sfx(audio, "swing", 0.08, -4.0)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.45 * pc
			else:
				b.skill_col = 9
				if b.state_timer <= 0.0:
					_burst(vfx, p + Vector3(0.0, 1.4, 0.0), Color("#ffe266"), 10, 5.5, true)
					b.finish_skill()

		9: # LAN NGHIEN HOANG DE: 3-corner billiard rebound triangle across arena
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.36, 1.22, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.50 * pc
					_sfx(audio, "swing", 0.06, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 10
				b.desired_scale = Vector3(1.28, 0.84, 1.0)
				var idx_from: int = clampi(b.sub_step, 0, 2)
				var idx_to: int = idx_from + 1
				var pf: Vector3 = b.skill_pts[idx_from] if b.skill_pts.size() > idx_to else p
				var pt: Vector3 = b.skill_pts[idx_to] if b.skill_pts.size() > idx_to else focus_pos
				var u9: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.50 * pc), 0.0, 1.0)
				b.pos3 = pf.lerp(pt, u9)
				b.face_toward(_flat_dir(pf, pt))
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.07
					b.spawn_afterimage(vfx, _prism_col(b.sub_step), 0.28)
				if b.step_cd <= 0.0:
					b.step_cd = 0.14 * pc
					var gy9: float = _ground_y(world_map, b.pos3)
					b.fire_orb(actions, Vector3(b.pos3.x, gy9 + 0.65, b.pos3.z), Vector3(randf_range(-2.2, 2.2), 0.0, randf_range(-2.2, 2.2)), b.dmg(0.70), _prism_col(b.sub_step), 1.08, {"mode": "lingering_mine", "rise_speed": 0.0, "burst_count": 4, "burst_speed": 9.0}, 1.85)
				if b.state_timer <= 0.0:
					b.pos3 = pt
					_burst(vfx, pt + Vector3(0.0, 0.9, 0.0), _prism_col(b.sub_step), 12, 7.0, true)
					if vfx != null:
						vfx.spawn_dash_ring(pt + Vector3(0.0, 0.9, 0.0), atan2(pt.x - pf.x, pt.z - pf.z), c2)
					_sfx(audio, "mine_hit", 0.08, -4.5)
					if b.sub_step < 2:
						b.sub_step += 1
						b.state_timer = 0.50 * pc
						if vfx != null and b.skill_pts.size() > b.sub_step + 1:
							vfx.show_floor_dash_lane(b.skill_pts[b.sub_step], b.skill_pts[b.sub_step + 1], 2.2, 0.45 * pc)
					else:
						b.sub_stage = 2
						b.state_timer = 0.36 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # THAP PHAO VUONG MIEN: crown turret anchor emits spiral_expand prism gems while Gelora flanks
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.18, 0.90, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.custom_air_override = true
					b.state_timer = 1.45 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				var anchor: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 1 else focus_pos
				var gy10: float = _ground_y(world_map, anchor)
				var base_y10: float = gy10 + 1.35
				var air_climb10: float = clampf(float(b.target_alt(focus_pos, world_map)) * 0.75, 0.0, 2.6) if b.is_target_airborne(focus_pos, world_map) else 0.0
				if b.step_cd <= 0.0:
					b.step_cd = 0.24 * pc
					var a0: float = float(b.sub_step) * 0.72
					for arm in range(2):
						var arm_a: float = a0 + float(arm) * PI
						var orig10: Vector3 = Vector3(anchor.x + cos(arm_a) * 1.1, base_y10, anchor.z + sin(arm_a) * 1.1)
						var kin10: Dictionary = {"mode": "spiral_expand", "center": anchor, "angle": arm_a, "radius": 1.1, "ang_vel": 3.2, "rad_vel": 2.9, "base_y": base_y10, "y_osc": 0.35, "climb_vel": air_climb10 if arm == 1 else 0.0}
						b.fire_orb(actions, orig10, Vector3(cos(arm_a), 0.0, sin(arm_a)) * 6.0, b.dmg(0.75), _prism_col(b.sub_step + arm), 1.12, kin10, 2.7)
					_burst(vfx, Vector3(anchor.x, base_y10, anchor.z), Color("#ffe266"), 6, 4.2, true)
					if b.sub_step % 2 == 0:
						var flk_d: Vector3 = _flat_dir(p, focus_pos).rotated(Vector3.UP, 1.15 if b.sub_step % 4 == 0 else -1.15)
						b.vel3 = flk_d * 9.0
						var orig10_m: Vector3 = b.muzzle_3d(0.20)
						b.fire_orb(actions, orig10_m, b.aim_vel(orig10_m, focus_pos, 15.2, 0.85, 0.0), b.dmg(0.78), c, 1.15, {"mode": "straight"}, 2.4)
						if b.sub_step % 4 == 2:
							b.fire_radial_3d(actions, orig10_m, focus_pos, 6, 12.2, b.dmg(0.72), Color("#ffe266"), 1.06, {"mode": "straight"}, 2.2)
						_sfx(audio, "jump", 0.1, -6.0)
					_sfx(audio, "magic", 0.1, -5.5)
					b.sub_step += 1
				b.pos3 += b.vel3 * delta
				b.air_height = absf(sin(b.state_timer * 6.5)) * 1.45
				b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 3.5))
				b.face_toward(_flat_dir(p, focus_pos))
				if b.state_timer <= 0.0:
					b.custom_air_override = false
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # THUY TRIEU THACH CONG HUONG: 4 cardinal sigils erupt inward streams -> Gelora rebounds 12 gravity_bounce orbs
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.30, 0.78, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					var dur11: float = 0.88 * pc
					b.state_timer = dur11
					var card_dirs: Array[Vector3] = [Vector3(1, 0, 0), Vector3(-1, 0, 0), Vector3(0, 0, 1), Vector3(0, 0, -1)]
					b.skill_pts.clear()
					for cd in card_dirs:
						var sp11: Vector3 = b.clamp_arena(p + cd * 7.5, 2.8)
						b.skill_pts.append(sp11)
						b.spawn_sigil(vfx, world_map, sp11, 2.2, dur11, c2, b.dmg(0.85), true)
					_sfx(audio, "magic", 0.06, -4.5)
			elif b.sub_stage == 1:
				b.skill_col = 9
				b.desired_scale = Vector3(1.36, 1.24, 1.0)
				if b.step_cd <= 0.0 and b.sub_step < 3:
					b.step_cd = 0.24 * pc
					for i in range(b.skill_pts.size()):
						var sp_c: Vector3 = b.skill_pts[i]
						var gy11: float = _ground_y(world_map, sp_c)
						var orig11: Vector3 = Vector3(sp_c.x, gy11 + 0.78, sp_c.z)
						var in_dir: Vector3 = _flat_dir(orig11, p)
						b.fire_orb(actions, orig11, in_dir * 10.8, b.dmg(0.68), _prism_col(i + b.sub_step), 1.06, {"mode": "straight"}, 0.95)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.56 * pc
					_shockwave(vfx, p, 14.0, c, 12.2, false)
					_burst(vfx, p + Vector3(0.0, 1.4, 0.0), c2, 20, 8.6, true)
					if vfx != null:
						vfx.add_trauma(0.55)
					_sfx(audio, "boss_roar", 0.05, -3.5)
					for k in range(12):
						var a11: float = float(k) * (TAU / 12.0)
						var ov11: Vector3 = Vector3(cos(a11) * 12.5, 6.2 + float(k % 2) * 2.0, sin(a11) * 12.5)
						b.fire_orb(actions, p + Vector3(0.0, 1.45, 0.0), ov11, b.dmg(0.82), _prism_col(k), 1.20, {"mode": "gravity_bounce", "grav": 20.0, "bounces": 3, "restitution": 0.80, "splash_count": 0}, 3.1)
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		12: # DAI HONG THUY LANG KINH: Ultimate 5 escalating slams spawning split_cluster bombs + dual shockwave finale
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.36, 0.68, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					var tgt12: Vector3 = b.cycle_to_next_target(focus_pos)
					var d12: Vector3 = _flat_dir(p, tgt12)
					var land12: Vector3 = b.clamp_arena(p + d12 * minf(8.5, Vector2(tgt12.x - p.x, tgt12.z - p.z).length()), 3.0)
					land12.y = _ground_y(world_map, land12)
					b.skill_pts = [p, land12]
					b.state_timer = 0.36 * pc
					_sfx(audio, "jump", 0.08, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 9 + (b.sub_step % 3)
				var dur12: float = 0.36 * pc
				var u12: float = clampf(1.0 - b.state_timer / maxf(0.04, dur12), 0.0, 1.0)
				var s12: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 2 else p
				var e12: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 2 else focus_pos
				var peak12: float = 3.0 + float(b.sub_step) * 1.1
				b.pos3 = s12.lerp(e12, u12)
				b.air_height = 4.0 * peak12 * u12 * (1.0 - u12)
				b.desired_scale = Vector3(0.80, 1.28, 1.0)
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.07
					b.spawn_afterimage(vfx, _prism_col(b.sub_step), 0.25)
				if b.state_timer <= 0.0:
					b.pos3 = e12
					b.air_height = 0.0
					b.emit_slam(actions, e12, 3.8 + float(b.sub_step) * 0.4, b.dmg(0.88), 2.4)
					_shockwave(vfx, e12, 11.0 + float(b.sub_step), _prism_col(b.sub_step), 11.2, false)
					_burst(vfx, e12 + Vector3(0.0, 0.7, 0.0), _prism_col(b.sub_step), 14, 7.8, true)
					if vfx != null:
						vfx.add_trauma(0.38)
					_sfx(audio, "boss_explode", 0.1, -4.5)
					var orig12: Vector3 = b.muzzle_3d(0.20)
					var kin12: Dictionary = {"mode": "split_cluster", "split_at": 0.50, "grav": 4.0, "count": 6, "child_speed": 12.2, "spherical_3d": true, "child_kin": {}}
					b.fire_orb(actions, orig12, b.aim_vel(orig12, focus_pos, 12.5, 0.85, 0.14), b.dmg(0.82), _prism_col(b.sub_step + 2), 1.52, kin12, 2.2)
					if b.sub_step == 1 or b.sub_step == 3:
						b.spawn_tall_sigil(vfx, world_map, focus_pos, 2.5, 0.65 * pc, _prism_col(b.sub_step + 1), b.dmg(0.86), 8.2)
					if b.sub_step < 4:
						b.sub_step += 1
						var nt: Vector3 = b.cycle_to_next_target(focus_pos)
						var nd: Vector3 = _flat_dir(e12, nt)
						var nland: Vector3 = b.clamp_arena(e12 + nd * minf(8.5, Vector2(nt.x - e12.x, nt.z - e12.z).length()), 3.0)
						nland.y = _ground_y(world_map, nland)
						b.skill_pts = [e12, nland]
						b.state_timer = 0.36 * pc
						_sfx(audio, "jump", 0.08, -4.5)
					else:
						b.sub_stage = 2
						b.custom_air_override = false
						b.state_timer = 0.52 * pc
						_shockwave(vfx, e12, 15.5, c, 9.2, false)
						_shockwave(vfx, e12, 16.5, c2, 13.8, false)
						var fin_orig12: Vector3 = b.muzzle_3d(0.15)
						b.fire_radial_3d(actions, fin_orig12, focus_pos, 10, 14.5, b.dmg(0.84), c2, 1.22, {"mode": "straight"}, 2.4)
						b.spawn_tall_sigil(vfx, world_map, focus_pos, 2.7, 0.68 * pc, c, b.dmg(0.92), 8.2)
						for sg_i in range(2):
							var sg_a: float = float(sg_i) * PI + 0.65
							b.spawn_tall_sigil(vfx, world_map, e12 + Vector3(cos(sg_a) * 5.2, 0.0, sin(sg_a) * 5.2), 2.4, 0.72 * pc, _prism_col(sg_i), b.dmg(0.86), 8.2)
			else:
				b.skill_col = 8
				b.desired_scale = Vector3(1.36, 0.66, 1.0).lerp(Vector3.ONE, clampf(1.0 - b.state_timer / maxf(0.05, 0.52 * pc), 0.0, 1.0))
				if b.state_timer <= 0.0:
					b.finish_skill()
		_:
			b.finish_skill()


# ==============================================================================
# S2: ASTRAL WATCHER OCULUS ORBIS (12 UNIQUE SKILLS)
# ==============================================================================

static func _start_s2(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var c: Color = b.pcol()
	var p: Vector3 = b.pos3
	b.sub_stage = 0
	b.sub_step = 0
	b.step_cd = 0.0
	b.vel3 = Vector3.ZERO
	match sk:
		1: # TIA TU QUANG QUET VONG
			b.state_timer = 0.52 * pc
			var d1: Vector3 = _flat_dir(p, focus_pos)
			var start_a: float = atan2(d1.z, d1.x) - deg_to_rad(120.0)
			b.spiral_angle = start_a
			b.skill_floats = [start_a, start_a + deg_to_rad(240.0)]
			var m1s: Vector3 = b.muzzle_3d()
			b.spawn_beam(vfx, m1s, Vector3(m1s.x + cos(start_a) * 18.0, focus_pos.y + 0.85, m1s.z + sin(start_a) * 18.0), 1.1, 0.50 * pc, Color("#ffd46a"), 0)
			_sfx(audio, "magic", 0.05, -4.0)
		2: # DONG TU TRUY KICH
			b.state_timer = 0.34 * pc
			var d2: Vector3 = _flat_dir(p, focus_pos)
			var end2: Vector3 = b.clamp_arena(focus_pos + d2 * 3.5, 3.0)
			b.skill_pts = [p, end2]
			if vfx != null:
				vfx.show_floor_dash_lane(p, end2, 2.2, 0.34 * pc)
			_sfx(audio, "swing", 0.08, -5.0)
		3: # TAM XUC TU NHAN CAU
			b.state_timer = 0.40 * pc
			b.custom_air_override = true
			_sfx(audio, "magic", 0.08, -4.5)
			_burst(vfx, p + Vector3(0.0, 2.0, 0.0), c, 12, 6.0, true)
		4: # KINH THIEN VAN HOI TU
			b.state_timer = 0.46 * pc
			b.skill_pts.clear()
			var base_a4: float = randf_range(0.0, TAU)
			for i in range(3):
				var va: float = base_a4 + float(i) * (TAU / 3.0)
				var vp: Vector3 = b.clamp_arena(focus_pos + Vector3(cos(va) * 6.2, 0.0, sin(va) * 6.2), 2.8)
				b.skill_pts.append(vp)
			_sfx(audio, "magic", 0.05, -4.5)
		5: # NHAN CAU THAM THINH
			b.state_timer = 0.38 * pc
			b.custom_air_override = true
			_sfx(audio, "magic", 0.06, -4.5)
		6: # LANG KINH KHUC XA GAP KHUC
			b.state_timer = 0.36 * pc
			_sfx(audio, "mine_hit", 0.08, -5.0)
			_burst(vfx, p + Vector3(0.0, 2.0, 0.0), Color("#ffd46a"), 10, 5.8, true)
		7: # VONG BANH RANG THIEN CAU
			b.state_timer = 0.40 * pc
			b.target_pos = focus_pos
			_sfx(audio, "magic", 0.06, -4.5)
		8: # ANH NHIN HOA DA
			b.state_timer = 0.32 * pc
			b.custom_air_override = true
			_sfx(audio, "magic", 0.08, -4.0)
		9: # CHOP MAT KHONG GIAN
			b.state_timer = 0.32 * pc
			b.target_pos = focus_pos
			_sfx(audio, "magic", 0.1, -5.0)
		10: # THAP TU TINH DO
			b.state_timer = 0.46 * pc
			b.custom_air_override = true
			b.spiral_angle = 0.0
			var m10s: Vector3 = b.muzzle_3d()
			for arm in range(4):
				var aa: float = float(arm) * (PI * 0.5)
				b.spawn_beam(vfx, m10s, Vector3(m10s.x + cos(aa) * 16.5, focus_pos.y + 0.85, m10s.z + sin(aa) * 16.5), 1.15, 0.44 * pc, Color("#ffd46a"), 0)
			_sfx(audio, "boss_roar", 0.06, -4.0)
		11: # MUA SAO BANG NHAN TINH
			b.state_timer = 0.40 * pc
			b.custom_air_override = true
			_sfx(audio, "magic", 0.06, -4.5)
		12: # THIEN NHAN TOAN TRI
			b.state_timer = 0.48 * pc
			b.custom_air_override = true
			b.spiral_angle = 0.0
			_banner_text(b, vfx, "THIÊN NHÃN TOÀN TRI!", Color("#d89eff"))
			_sfx(audio, "boss_roar", 0.04, -2.5)
			_burst(vfx, p + Vector3(0.0, 2.2, 0.0), Color("#ffd46a"), 18, 7.5, true)
		_:
			b.finish_skill()


static func _step_s2(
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
	var c: Color = b.pcol()
	var c2: Color = b.secondary_color
	var p: Vector3 = b.pos3
	b.state_timer -= delta
	b.step_cd -= delta

	match sk:
		1: # TIA TU QUANG QUET VONG: 240 deg continuous 3D inclined beam sweep across player's Y
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.18, 1.18, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.state_timer = 1.56 * pc
					_sfx(audio, "boss_roar", 0.08, -4.5)
			elif b.sub_stage == 1:
				b.skill_col = 10
				b.desired_scale = Vector3(1.10, 1.10, 1.0)
				var a0: float = float(b.skill_floats[0]) if b.skill_floats.size() >= 2 else 0.0
				var a1: float = float(b.skill_floats[1]) if b.skill_floats.size() >= 2 else deg_to_rad(240.0)
				var u1: float = clampf(1.0 - b.state_timer / maxf(0.05, 1.56 * pc), 0.0, 1.0)
				var cur_a: float = lerpf(a0, a1, u1)
				var from1: Vector3 = b.muzzle_3d()
				var tgt_aim1: Vector3 = focus_pos + Vector3(0.0, 0.85, 0.0)
				var h_dist1: float = maxf(4.0, Vector2(tgt_aim1.x - from1.x, tgt_aim1.z - from1.z).length())
				var pitch1: float = clampf(atan2(tgt_aim1.y - from1.y, h_dist1), -0.85, 0.85)
				var cp1: float = cos(pitch1)
				var beam_dir3d: Vector3 = Vector3(cos(cur_a) * cp1, sin(pitch1), sin(cur_a) * cp1)
				b.face_toward(Vector3(cos(cur_a), 0.0, sin(cur_a)))
				if b.step_cd <= 0.0:
					b.step_cd = 0.06
					var to1: Vector3 = from1 + beam_dir3d * 18.5
					b.spawn_beam(vfx, from1, to1, 1.35, 0.14, c, b.dmg(0.76))
					_burst(vfx, from1 + beam_dir3d * 4.5, Color("#ffd46a"), 3, 4.0, true)
					if b.sub_step % 5 == 0:
						b.fire_orb(actions, from1, beam_dir3d * 13.5, b.dmg(0.70), c2, 1.05, {"mode": "straight"}, 2.2)
					if b.sub_step % 10 == 0:
						b.fire_orb(actions, from1, b.aim_vel(from1, focus_pos, 14.5, 0.85, 0.0), b.dmg(0.74), Color("#ffd46a"), 1.08, {"mode": "straight"}, 2.2)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # DONG TU TRUY KICH: 3 sharp Z-cut zigzag ocular rams with 3D aimed lances & bursts
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.22, 0.86, 1.0)
				var p0: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 2 else p
				var p1: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 2 else focus_pos
				b.face_toward(_flat_dir(p0, p1))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.36 * pc
					_sfx(audio, "swing", 0.08, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 11
				b.desired_scale = Vector3(1.28, 0.82, 1.0)
				var u2: float = clampf(1.0 - b.state_timer / maxf(0.04, 0.36 * pc), 0.0, 1.0)
				var s2: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 2 else p
				var e2: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 2 else focus_pos
				e2.y = _ground_y(world_map, e2)
				b.pos3 = s2.lerp(e2, u2)
				var d2s: Vector3 = _flat_dir(s2, e2)
				b.face_toward(d2s)
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.06
					b.spawn_afterimage(vfx, c2 if b.sub_step % 2 == 0 else c, 0.28)
				if b.step_cd <= 0.0:
					b.step_cd = 0.17 * pc
					var orig2: Vector3 = b.muzzle_3d()
					var aim2: Vector3 = b.aim_vel(orig2, focus_pos, 11.8, 0.85, 0.0)
					var kin2_l: Dictionary = {"mode": "accel_lance", "accel": 16.0, "max_speed": 22.0}
					b.fire_orb(actions, orig2, aim2.rotated(Vector3.UP, 1.10), b.dmg(0.72), c2, 1.0, kin2_l, 2.0)
					b.fire_orb(actions, orig2, aim2.rotated(Vector3.UP, -1.10), b.dmg(0.72), c2, 1.0, kin2_l, 2.0)
					b.fire_orb(actions, orig2, aim2, b.dmg(0.76), Color("#ffd46a"), 1.08, kin2_l, 2.0)
				if b.state_timer <= 0.0:
					b.pos3 = e2
					var end_m2: Vector3 = b.muzzle_3d()
					_burst(vfx, end_m2, c, 10, 6.2, true)
					b.fire_radial_3d(actions, end_m2, focus_pos, 6, 12.2, b.dmg(0.72), c, 1.0, {"mode": "straight"}, 2.0)
					if b.sub_step < 2:
						b.sub_step += 1
						var nt2: Vector3 = b.cycle_to_next_target(focus_pos)
						var nd2: Vector3 = _flat_dir(e2, nt2)
						var perp2: Vector3 = Vector3(-nd2.z, 0.0, nd2.x) * (3.2 if b.sub_step % 2 == 1 else -3.2)
						var n_end: Vector3 = b.clamp_arena(nt2 + nd2 * 3.8 + perp2, 3.0)
						n_end.y = _ground_y(world_map, n_end)
						b.skill_pts = [e2, n_end]
						if vfx != null:
							vfx.show_floor_dash_lane(e2, n_end, 2.2, 0.24 * pc)
						b.sub_stage = 0
						b.state_timer = 0.24 * pc
					else:
						b.sub_stage = 2
						b.state_timer = 0.32 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # TAM XUC TU NHAN CAU: climbs up to 5.8m firing 8 sine_slither rays + 3D radial pulse
			if b.sub_stage == 0:
				b.skill_col = 8
				_track_air_alt(b, focus_pos, world_map, delta, 2.15, 5.8)
				b.desired_scale = Vector3(1.24, 0.92, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.88 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				_track_air_alt(b, focus_pos, world_map, delta, 2.15, 5.8)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.step_cd <= 0.0 and b.sub_step < 2:
					b.step_cd = 0.40 * pc
					var muz3: Vector3 = b.muzzle_3d()
					for idx in range(4):
						var k: int = b.sub_step * 4 + idx
						var ang_c: float = float(k) * (TAU / 8.0)
						var orig3: Vector3 = muz3 + Vector3(cos(ang_c) * 1.65, 0.0, sin(ang_c) * 1.65)
						var vel3_r: Vector3 = b.aim_vel(orig3, focus_pos, 13.8, 0.85, 0.0)
						var kin3: Dictionary = {"mode": "sine_slither", "freq": 7.5 + float(k) * 0.55, "amp": 1.35, "phase": float(k) * 0.78, "vertical": (k % 2 == 1)}
						b.fire_orb(actions, orig3, vel3_r, b.dmg(0.74), c2 if k % 2 == 0 else c, 1.08, kin3, 2.6)
					if b.sub_step == 1:
						b.fire_radial_3d(actions, muz3, focus_pos, 6, 12.5, b.dmg(0.72), c2, 1.05, {"mode": "straight"}, 2.2)
					_sfx(audio, "magic", 0.1, -5.0)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.30 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # KINH THIEN VAN HOI TU: 3D astrolabe mirror triangle + 3D volumetric aerial sphere AoE
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.sub_step == 0 and b.skill_pts.size() >= 3:
					b.sub_step = 1
					for k4 in range(3):
						b.spawn_sigil(vfx, world_map, b.skill_pts[k4], 1.5, 0.98 * pc, Color("#ffd46a"), 0, false)
				b.desired_scale = Vector3(1.16, 1.16, 1.0)
				if b.state_timer <= 0.0 and b.skill_pts.size() >= 3:
					b.sub_stage = 1
					b.state_timer = 0.48 * pc
					var y_off4: float = maxf(0.85, float(b.target_alt(focus_pos, world_map)) + 0.85)
					for i in range(3):
						var pa_raw: Vector3 = b.skill_pts[i]
						var pb_raw: Vector3 = b.skill_pts[(i + 1) % 3]
						var pa: Vector3 = Vector3(pa_raw.x, _ground_y(world_map, pa_raw) + y_off4, pa_raw.z)
						var pb: Vector3 = Vector3(pb_raw.x, _ground_y(world_map, pb_raw) + y_off4, pb_raw.z)
						b.spawn_beam(vfx, pa, pb, 0.75, 0.46 * pc, Color("#ffd46a"), 0)
					_sfx(audio, "mine_hit", 0.08, -5.0)
			elif b.sub_stage == 1:
				b.skill_col = 9
				if b.state_timer <= 0.0 and b.skill_pts.size() >= 3:
					b.sub_stage = 2
					b.state_timer = 0.66 * pc
					var muz4: Vector3 = b.muzzle_3d()
					var y_off4b: float = maxf(0.85, float(b.target_alt(focus_pos, world_map)) + 0.85)
					for i in range(3):
						var pa2_raw: Vector3 = b.skill_pts[i]
						var pb2_raw: Vector3 = b.skill_pts[(i + 1) % 3]
						var pa2: Vector3 = Vector3(pa2_raw.x, _ground_y(world_map, pa2_raw) + y_off4b, pa2_raw.z)
						var pb2: Vector3 = Vector3(pb2_raw.x, _ground_y(world_map, pb2_raw) + y_off4b, pb2_raw.z)
						b.spawn_beam(vfx, pa2, pb2, 1.45, 0.64 * pc, c2, b.dmg(0.92))
						b.spawn_beam(vfx, muz4, pa2, 1.10, 0.50 * pc, c, b.dmg(0.75))
						b.fire_orb(actions, pa2, b.aim_vel(pa2, focus_pos, 13.5, 0.85, 0.0), b.dmg(0.75), Color("#ffd46a"), 1.10, {"mode": "straight"}, 2.0)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.1, 0.66 * pc, Color("#ffd46a"), b.dmg(0.94))
					if vfx != null:
						vfx.add_trauma(0.45)
					_sfx(audio, "boss_explode", 0.08, -4.5)
			elif b.sub_stage == 2:
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.sub_stage = 3
					b.state_timer = 0.28 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # NHAN CAU THAM THINH: tracks player altitude up to 5.8m firing 6 homing watcher eyeballs
			if b.sub_stage == 0:
				b.skill_col = 8
				_track_air_alt(b, focus_pos, world_map, delta, 2.35, 5.8)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.85 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				_track_air_alt(b, focus_pos, world_map, delta, 2.35, 5.8)
				if b.step_cd <= 0.0 and b.sub_step < 6:
					b.step_cd = 0.12 * pc
					var orig5: Vector3 = b.muzzle_3d()
					var side_a: float = (1.15 + float(b.sub_step / 2) * 0.32) * (1.0 if b.sub_step % 2 == 0 else -1.0)
					var v5: Vector3 = b.aim_vel(orig5, focus_pos, 11.4, 0.85, 0.14).rotated(Vector3.UP, side_a) + Vector3(0.0, float(b.sub_step % 3) * 0.9, 0.0)
					var kin5: Dictionary = {"mode": "homing", "delay": 0.16, "homing_dur": 2.05, "turn_rate": 3.2, "target_y": 0.90}
					b.fire_orb(actions, orig5, v5, b.dmg(0.76), c if b.sub_step % 2 == 0 else c2, 1.12, kin5, 2.8)
					_sfx(audio, "magic", 0.12, -5.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # LANG KINH KHUC XA GAP KHUC: 3D aimed zigzag_bolt starlight rays + radial burst
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 1.16, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.12 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				var d6: Vector3 = _flat_dir(p, focus_pos)
				var strafe6: Vector3 = Vector3(-d6.z, 0.0, d6.x)
				b.pos3 += strafe6 * (5.2 * delta)
				b.face_toward(d6)
				if b.step_cd <= 0.0 and b.sub_step < 3:
					b.step_cd = 0.36 * pc
					var orig6: Vector3 = b.muzzle_3d()
					for k in range(4):
						var off6: float = (float(k) - 1.5) * 0.28
						var v6: Vector3 = b.aim_vel(orig6, focus_pos, 15.2, 0.85, 0.0).rotated(Vector3.UP, off6)
						var z_sign: float = 1.0 if ((k + b.sub_step) % 2 == 0) else -1.0
						var kin6: Dictionary = {"mode": "zigzag_bolt", "interval": 0.22, "angle": 0.78, "zig_sign": z_sign}
						b.fire_orb(actions, orig6, v6, b.dmg(0.76), Color("#ffd46a") if k % 2 == 0 else c2, 1.08, kin6, 2.5)
					if b.sub_step == 2:
						b.fire_radial_3d(actions, orig6, focus_pos, 6, 13.5, b.dmg(0.74), c2, 1.05, {"mode": "straight"}, 2.3)
					_burst(vfx, orig6, Color("#ffd46a"), 10, 6.2, true)
					_sfx(audio, "mine_hit", 0.08, -4.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # VONG BANH RANG THIEN CAU: twin counter-rotating spiral_expand gear rings at player altitude
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.sub_step == 0:
					b.sub_step = 1
					b.spawn_sigil(vfx, world_map, b.target_pos, 3.6, 0.85 * pc, Color("#5ce4ff"), 0, false)
				b.face_toward(_flat_dir(p, b.target_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.92 * pc
			elif b.sub_stage == 1:
				b.skill_col = 11
				if b.step_cd <= 0.0 and b.sub_step < 2:
					b.step_cd = 0.44 * pc
					var ctr7: Vector3 = b.target_pos
					var gy7: float = _ground_y(world_map, ctr7)
					var by7: float = maxf(gy7 + 0.90, focus_pos.y + 0.85) + float(b.sub_step) * 0.28
					var dir_w: float = 3.2 if b.sub_step == 0 else -3.2
					var rad0: float = 1.8 if b.sub_step == 0 else 2.8
					var climb7: float = 0.55 if b.sub_step == 1 else -0.25
					for k in range(6):
						var a7: float = float(k) * (TAU / 6.0)
						var orig7: Vector3 = Vector3(ctr7.x + cos(a7) * rad0, by7, ctr7.z + sin(a7) * rad0)
						var kin7: Dictionary = {"mode": "spiral_expand", "center": ctr7, "angle": a7, "radius": rad0, "ang_vel": dir_w, "rad_vel": 2.4, "base_y": by7, "y_osc": 0.30, "climb_vel": climb7}
						b.fire_orb(actions, orig7, Vector3(cos(a7), 0.0, sin(a7)) * 6.0, b.dmg(0.78), Color("#ffd46a") if b.sub_step == 0 else c, 1.14, kin7, 2.75)
					_burst(vfx, Vector3(ctr7.x, by7, ctr7.z), c2, 12, 6.2, true)
					_sfx(audio, "magic", 0.08, -4.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # ANH NHIN HOA DA: tracks player altitude up to 5.8m, casts 3D gaze beams & 3D radial burst
			if b.sub_stage == 0:
				b.skill_col = 8
				_track_air_alt(b, focus_pos, world_map, delta, 2.8, 5.8)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.05 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				_track_air_alt(b, focus_pos, world_map, delta, 2.8, 5.8)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.step_cd <= 0.0 and b.sub_step < 3:
					b.step_cd = 0.33 * pc
					var spot8: Vector3 = b.cycle_to_next_target(focus_pos)
					b.spawn_tall_sigil(vfx, world_map, spot8, 2.55, 0.70 * pc, Color("#ffd46a"), b.dmg(0.92), 8.5)
					if b.is_target_airborne(spot8, world_map):
						b.spawn_aerial_aoe(vfx, world_map, spot8 + Vector3(0.0, 0.85, 0.0), 2.6, 0.70 * pc, Color("#ffd46a"), b.dmg(0.90))
					b.spawn_beam(vfx, b.muzzle_3d(), spot8 + Vector3(0.0, 0.85, 0.0), 0.90, 0.25, Color("#ffd46a"), 0)
					_sfx(audio, "magic", 0.1, -4.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.48 * pc
					var muz8: Vector3 = b.muzzle_3d()
					_shockwave(vfx, p, 12.5, c, 11.2, false)
					b.fire_radial_3d(actions, muz8, focus_pos, 6, 13.0, b.dmg(0.75), c2, 1.1, {"mode": "straight"}, 2.3)
					b.fire_orb(actions, muz8, b.aim_vel(muz8, focus_pos, 16.0, 0.85, 0.0), b.dmg(0.84), Color("#ffd46a"), 1.2, {"mode": "straight"}, 2.3)
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # CHOP MAT KHONG GIAN: blinks to 4 compass quadrants firing 3D halt_and_snipe rays
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(0.55, 1.32, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.75 * pc
			elif b.sub_stage == 1:
				b.skill_col = 11
				if b.step_cd <= 0.0 and b.sub_step < 4:
					b.step_cd = 0.42 * pc
					b.spawn_afterimage(vfx, c, 0.30)
					var q_a: float = float(b.sub_step) * (PI * 0.5) + 0.35
					var tgt9: Vector3 = b.cycle_to_next_target(focus_pos)
					var blink_p: Vector3 = b.clamp_arena(tgt9 + Vector3(cos(q_a) * 7.2, 0.0, sin(q_a) * 7.2), 3.0)
					blink_p.y = _ground_y(world_map, blink_p)
					b.pos3 = blink_p
					if vfx != null:
						vfx.spawn_dash_ring(blink_p + Vector3(0.0, 1.6, 0.0), q_a, c2)
					var orig9: Vector3 = b.muzzle_3d()
					_burst(vfx, orig9, c2, 10, 6.2, true)
					var aim9: Vector3 = b.aim_vel(orig9, tgt9, 11.5, 0.85, 0.0)
					b.face_toward(aim9)
					b.spawn_beam(vfx, orig9, tgt9 + Vector3(0.0, 0.85, 0.0), 0.75, 0.32 * pc, c2, 0)
					var kin9: Dictionary = {"mode": "halt_and_snipe", "halt_at": 0.25, "fire_at": 0.62, "snipe_speed": 25.0}
					b.fire_orb(actions, orig9, aim9, b.dmg(0.86), Color("#ffd46a"), 1.22, kin9, 2.5)
					b.fire_orb(actions, orig9, aim9.rotated(Vector3.UP, 0.16), b.dmg(0.72), c, 1.02, kin9, 2.5)
					_sfx(audio, "magic", 0.12, -4.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.32 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # THAP TU TINH DO: rotating 4-arm 3D inclined astrolabe laser cross sweeping player's Y
			if b.sub_stage == 0:
				b.skill_col = 8
				_track_air_alt(b, focus_pos, world_map, delta, 2.25, 5.8)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.state_timer = 1.80 * pc
					_sfx(audio, "boss_explode", 0.06, -4.5)
			elif b.sub_stage == 1:
				b.skill_col = 10
				_track_air_alt(b, focus_pos, world_map, delta, 2.25, 5.8)
				var u10: float = clampf(1.0 - b.state_timer / maxf(0.05, 1.80 * pc), 0.0, 1.0)
				b.spiral_angle = lerpf(0.0, PI * 0.5, u10)
				if b.step_cd <= 0.0:
					b.step_cd = 0.08
					var from10: Vector3 = b.muzzle_3d()
					var base_dy10: float = (focus_pos.y + 0.85) - from10.y
					for arm in range(4):
						var aa10: float = b.spiral_angle + float(arm) * (PI * 0.5)
						var dy10: float = clampf(base_dy10 + sin(u10 * TAU + float(arm) * PI * 0.5) * 1.4, -7.5, 7.5)
						var end10: Vector3 = from10 + Vector3(cos(aa10) * 16.5, dy10, sin(aa10) * 16.5)
						b.spawn_beam(vfx, from10, end10, 1.25, 0.14, c2 if arm % 2 == 0 else c, b.dmg(0.84))
					if b.sub_step % 6 == 0:
						_burst(vfx, from10, Color("#ffd46a"), 6, 5.5, true)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # MUA SAO BANG NHAN TINH: rises above target up to 5.8m firing 3D spherical rain_plunge meteors
			if b.sub_stage == 0:
				b.skill_col = 8
				_track_air_alt(b, focus_pos, world_map, delta, 4.8, 5.8, 1.6)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.state_timer = 1.26 * pc
					var muz11: Vector3 = b.muzzle_3d()
					_burst(vfx, muz11, Color("#ffd46a"), 16, 8.0, true)
					for fc in range(4):
						var fa: float = float(fc) * (PI * 0.5)
						b.fire_orb(actions, muz11, Vector3(cos(fa) * 3.8, 17.0, sin(fa) * 3.8), b.dmg(0.65), Color("#ffd46a"), 1.05, {"mode": "straight"}, 0.70)
			elif b.sub_stage == 1:
				b.skill_col = 10
				_track_air_alt(b, focus_pos, world_map, delta, 4.8, 5.8, 1.6)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.step_cd <= 0.0:
					b.step_cd = 0.20 * pc
					for _i in range(2):
						var ox11: float = randf_range(-5.5, 5.5)
						var oz11: float = randf_range(-5.5, 5.5)
						var dst11: Vector3 = b.clamp_arena(focus_pos + Vector3(ox11, 0.0, oz11), 2.8)
						var gy11: float = _ground_y(world_map, dst11)
						var sky_y11: float = maxf(gy11 + 10.6, focus_pos.y + 7.5)
						var sky_o: Vector3 = Vector3(dst11.x - 4.2, sky_y11, dst11.z - 2.4)
						var kin11: Dictionary = {"mode": "rain_plunge", "grav": 14.5, "splash_count": 3, "splash_speed": 10.8, "spherical_3d": true}
						b.fire_orb(actions, sky_o, Vector3(5.6, -4.2, 3.2), b.dmg(0.78), Color("#ffd46a") if b.sub_step % 2 == 0 else c2, 1.18, kin11, 2.7)
						b.sub_step += 1
					_sfx(audio, "magic", 0.12, -5.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.38 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		12: # THIEN NHAN TOAN TRI: Ultimate 3D center-stage inclined laser beams + aerial sphere AoEs + 3D time_freeze nova
			if b.sub_stage == 0:
				b.skill_col = 8
				b.pos3 = p.lerp(Vector3(0.0, p.y, -4.0), minf(1.0, delta * 6.0))
				_track_air_alt(b, focus_pos, world_map, delta, 3.0, 5.8)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 2.05 * pc
					_sfx(audio, "boss_explode", 0.06, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 10
				_track_air_alt(b, focus_pos, world_map, delta, 3.0, 5.8)
				b.spiral_angle += delta * 1.45
				if b.step_cd <= 0.0:
					b.step_cd = 0.09
					var from12: Vector3 = b.muzzle_3d()
					var tgt_p12: Vector3 = focus_pos + Vector3(0.0, 0.85, 0.0)
					var dy12: float = clampf(tgt_p12.y - from12.y, -8.0, 8.0)
					for arm in range(2):
						var a12: float = b.spiral_angle + float(arm) * PI
						b.spawn_beam(vfx, from12, from12 + Vector3(cos(a12) * 18.0, dy12, sin(a12) * 18.0), 1.35, 0.14, Color("#ffd46a"), b.dmg(0.85))
					if b.sub_step % 6 == 0:
						var pulse_idx: int = b.sub_step / 6
						_shockwave(vfx, p, 14.0, c, 11.2, false)
						var d3d_12: Vector3 = (tgt_p12 - from12).normalized() if tgt_p12.distance_squared_to(from12) > 0.04 else Vector3.FORWARD
						b.spawn_beam(vfx, from12, from12 + d3d_12 * 18.5, 1.45, 0.28, c2, b.dmg(0.88))
						b.fire_radial_3d(actions, from12, focus_pos, 8, 12.2, b.dmg(0.75), c2, 1.08, {"mode": "sine_slither", "freq": 8.0, "amp": 1.25, "phase": float(pulse_idx) * 0.8, "vertical": (pulse_idx % 2 == 1)}, 2.6, false, float(pulse_idx) * 0.25)
						if pulse_idx == 0 or pulse_idx == 2:
							b.spawn_aerial_aoe(vfx, world_map, tgt_p12, 2.9, 0.72 * pc, Color("#ffd46a"), b.dmg(0.92))
						_sfx(audio, "magic", 0.08, -4.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.48 * pc
					var fin12_m: Vector3 = b.muzzle_3d()
					_shockwave(vfx, p, 16.0, Color("#ffd46a"), 13.0, false)
					b.fire_radial_3d(actions, fin12_m, focus_pos, 12, 11.8, b.dmg(0.84), Color("#ffd46a"), 1.18, {"mode": "time_freeze_resume", "freeze_at": 0.24, "freeze_dur": 0.56, "resume_mult": 1.65}, 2.8)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.4, 0.82 * pc, c2, b.dmg(0.96))
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()
		_:
			b.finish_skill()


# ==============================================================================
# S3: WARDEN GRAVEKNIGHT OSSIAN (12 UNIQUE SKILLS)
# ==============================================================================

static func _start_s3(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var c: Color = b.pcol()
	var p: Vector3 = b.pos3
	b.sub_stage = 0
	b.sub_step = 0
	b.step_cd = 0.0
	b.vel3 = Vector3.ZERO
	match sk:
		1: # LUOI HAI HOI TOAN
			b.state_timer = 0.40 * pc
			b.aim_dir = _flat_dir(p, focus_pos)
			if vfx != null:
				vfx.show_floor_dash_lane(p, p + b.aim_dir * 13.5, 2.2, 0.40 * pc)
			_sfx(audio, "swing", 0.08, -4.5)
		2: # DAI KHIEN XUNG PHONG
			b.state_timer = 0.46 * pc
			b.guard_dmg_mult = 0.45
			var d2: Vector3 = _flat_dir(p, focus_pos)
			var end2: Vector3 = b.clamp_arena(focus_pos + d2 * 4.5, 3.0)
			b.skill_pts = [p, end2]
			if vfx != null:
				vfx.show_floor_dash_lane(p, end2, 2.8, 0.46 * pc)
			_sfx(audio, "block_break", 0.06, -4.5)
		3: # VONG QUET XICH TU THAN
			b.state_timer = 0.42 * pc
			b.aim_dir = _flat_dir(p, focus_pos)
			_sfx(audio, "swing", 0.06, -4.5)
			_burst(vfx, p + Vector3(0.0, 1.4, 0.0), c, 10, 5.6, true)
		4: # DEN LONG TRIEU HON
			b.state_timer = 0.44 * pc
			_sfx(audio, "magic", 0.06, -4.5)
			_burst(vfx, p + Vector3(0.0, 1.8, 0.0), Color("#52e8ff"), 14, 6.2, true)
		5: # MO BIA TROI DAT
			b.state_timer = 0.40 * pc
			b.aim_dir = _flat_dir(p, focus_pos)
			_sfx(audio, "block_break", 0.08, -4.0)
		6: # TIENG CHUONG NHA THO CO
			b.state_timer = 0.36 * pc
			_sfx(audio, "mine_hit", 0.05, -3.5)
			_burst(vfx, p + Vector3(0.0, 1.8, 0.0), Color("#e8b85a"), 12, 5.8, true)
		7: # BUOC NHAY DOAT MENH
			b.state_timer = 0.36 * pc
			var tgt7: Vector3 = b.clamp_arena(focus_pos, 3.0)
			b.skill_pts = [p, tgt7]
			_sfx(audio, "jump", 0.08, -4.5)
		8: # LONG XUONG GIAM CAM
			b.state_timer = 0.42 * pc
			b.target_pos = focus_pos
			b.skill_floats = [float(randi() % 8)]
			_sfx(audio, "magic", 0.06, -4.5)
		9: # SONG TRAM AM DUONG
			b.state_timer = 0.36 * pc
			b.aim_dir = _flat_dir(p, focus_pos)
			_sfx(audio, "swing", 0.08, -4.5)
		10: # SUONG MU NGHIA DIA
			b.state_timer = 0.34 * pc
			var behind_d: Vector3 = -_flat_dir(focus_pos, p)
			var dst10: Vector3 = b.clamp_arena(focus_pos + behind_d * 3.8, 3.0)
			b.skill_pts = [p, dst10]
			_burst(vfx, p + Vector3(0.0, 1.5, 0.0), Color("#52e8ff"), 16, 6.8, true)
			_sfx(audio, "magic", 0.08, -4.5)
		11: # XICH HON KEO NGUOC
			b.state_timer = 0.40 * pc
			b.spawn_beam(vfx, b.muzzle_3d(), focus_pos + Vector3(0.0, 0.85, 0.0), 0.90, 0.40 * pc, Color("#52e8ff"), 0)
			_sfx(audio, "magic", 0.06, -4.0)
		12: # BAN AN DAI THANH DUONG
			b.state_timer = 0.48 * pc
			b.guard_dmg_mult = 0.45
			b.target_pos = focus_pos
			_banner_text(b, vfx, "BẢN ÁN ĐẠI THÁNH ĐƯỜNG!", Color("#e8b85a"))
			_sfx(audio, "boss_roar", 0.04, -2.5)
		_:
			b.finish_skill()


static func _step_s3(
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
	var c: Color = b.pcol()
	var c2: Color = b.secondary_color
	var p: Vector3 = b.pos3
	b.state_timer -= delta
	b.step_cd -= delta

	match sk:
		1: # LUOI HAI HOI TOAN: colossal 3D-pitched Bone Scythe boomerang curving back
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 0.96, 1.0)
				b.face_toward(b.aim_dir)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.82 * pc
					var orig1: Vector3 = b.muzzle_3d()
					var d1: Vector3 = _flat_dir(p, focus_pos)
					var v_scythe1: Vector3 = b.aim_vel(orig1, focus_pos, 19.5, 0.85, 0.0)
					var kin1: Dictionary = {"mode": "boomerang", "out_time": 0.72, "hover_time": 0.20, "return_pos": orig1, "return_speed": 22.0}
					b.fire_wave(actions, orig1, v_scythe1, b.dmg(1.02), Color("#52e8ff"), 1.85, kin1, 2.6)
					var v_side1: Vector3 = b.aim_vel(orig1, focus_pos, 14.0, 0.85, 0.0)
					b.fire_orb(actions, orig1, v_side1.rotated(Vector3.UP, 0.28), b.dmg(0.72), Color("#e8b85a"), 1.05, {"mode": "straight"}, 2.0)
					b.fire_orb(actions, orig1, v_side1.rotated(Vector3.UP, -0.28), b.dmg(0.72), Color("#e8b85a"), 1.05, {"mode": "straight"}, 2.0)
					b.vel3 = Vector3(-d1.z, 0.0, d1.x) * 5.2
					_sfx(audio, "swing", 0.08, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 11
				b.pos3 += b.vel3 * delta
				b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 3.0))
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.44 * pc
					_sfx(audio, "mine_hit", 0.08, -4.5)
					_burst(vfx, b.pos3 + Vector3(0.0, 1.4, 0.0), Color("#e8b85a"), 10, 5.5, true)
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # DAI KHIEN XUNG PHONG: raises Pavise Shield (guard 0.45) & bulldozes tossing side tomb-shards
			if b.sub_stage == 0:
				b.skill_col = 8
				b.guard_dmg_mult = 0.45
				b.desired_scale = Vector3(1.18, 0.94, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.66 * pc
					_sfx(audio, "swing", 0.06, -3.5)
			elif b.sub_stage == 1:
				b.skill_col = 10
				b.guard_dmg_mult = 0.45
				b.desired_scale = Vector3(1.20, 0.92, 1.0)
				var u2: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.66 * pc), 0.0, 1.0)
				var s2: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 2 else p
				var e2: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 2 else focus_pos
				b.pos3 = s2.lerp(e2, u2)
				var d2s: Vector3 = _flat_dir(s2, e2)
				b.face_toward(d2s)
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.07
					b.spawn_afterimage(vfx, Color("#e8b85a"), 0.28)
				if b.step_cd <= 0.0:
					b.step_cd = 0.14 * pc
					var perp2: Vector3 = Vector3(-d2s.z, 0.0, d2s.x) * (1.0 if b.sub_step % 2 == 0 else -1.0)
					var kin2: Dictionary = {"mode": "gravity_bounce", "grav": 24.0, "bounces": 2, "restitution": 0.72, "splash_count": 0}
					b.fire_orb(actions, b.pos3 + Vector3(0.0, 1.2, 0.0), Vector3(perp2.x * 10.5, 5.8, perp2.z * 10.5), b.dmg(0.75), Color("#e8b85a"), 1.15, kin2, 2.2)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.pos3 = e2
					b.emit_slam(actions, e2, 3.2, b.dmg(0.88), 1.45)
					_burst(vfx, e2 + Vector3(0.0, 1.0, 0.0), Color("#e8b85a"), 12, 6.8, true)
					_sfx(audio, "block_break", 0.06, -4.0)
					b.sub_stage = 2
					b.guard_dmg_mult = 1.0
					b.state_timer = 0.36 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # VONG QUET XICH TU THAN: twin 300 deg pendulum_arc sweeps at low & jump heights
			if b.sub_stage == 0:
				b.skill_col = 8
				var d3: Vector3 = _flat_dir(p, focus_pos)
				b.face_toward(d3)
				if Vector2(focus_pos.x - p.x, focus_pos.z - p.z).length() > 5.5:
					b.pos3 += d3 * (6.8 * delta)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.88 * pc
					var base_a3: float = atan2(d3.z, d3.x)
					var gy3: float = _ground_y(world_map, b.pos3)
					var a_start: float = base_a3 - deg_to_rad(150.0)
					var a_end: float = base_a3 + deg_to_rad(150.0)
					var rad_low: float = 5.6
					var orig_low: Vector3 = Vector3(b.pos3.x + cos(a_start) * rad_low, gy3 + 0.68, b.pos3.z + sin(a_start) * rad_low)
					var kin_low: Dictionary = {"mode": "pendulum_arc", "pivot": b.pos3, "a0": a_start, "a1": a_end, "radius": rad_low, "dur": 0.76, "base_y": gy3 + 0.68}
					b.fire_wave(actions, orig_low, Vector3.ZERO, b.dmg(0.92), c, 1.55, kin_low, 1.1)
					_sfx(audio, "swing", 0.06, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 11
				if b.sub_step == 0 and b.state_timer <= 0.60 * pc:
					b.sub_step = 1
					var d3h: Vector3 = _flat_dir(b.pos3, focus_pos)
					var base_a3h: float = atan2(d3h.z, d3h.x)
					var gy3h: float = _ground_y(world_map, b.pos3)
					var a_s2: float = base_a3h + deg_to_rad(150.0)
					var a_e2: float = base_a3h - deg_to_rad(150.0)
					var rad_hi: float = 6.2
					var orig_hi: Vector3 = Vector3(b.pos3.x + cos(a_s2) * rad_hi, gy3h + 1.85, b.pos3.z + sin(a_s2) * rad_hi)
					var y1_hi: float = maxf(gy3h + 1.85, focus_pos.y + 0.85) if b.is_target_airborne(focus_pos, world_map) else gy3h + 1.85
					var kin_hi: Dictionary = {"mode": "pendulum_arc", "pivot": b.pos3, "a0": a_s2, "a1": a_e2, "radius": rad_hi, "dur": 0.78, "base_y": gy3h + 1.85, "y1": y1_hi}
					b.fire_wave(actions, orig_hi, Vector3.ZERO, b.dmg(0.92), Color("#e8b85a"), 1.55, kin_hi, 1.1)
					_sfx(audio, "swing", 0.1, -4.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # DEN LONG TRIEU HON: opens ribcage lantern releasing 7 3D-pitched cyan wisps (halt_and_snipe)
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.22, 1.08, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.85 * pc
					var orig4: Vector3 = b.muzzle_3d(0.45)
					var base_v4: Vector3 = b.aim_vel(orig4, focus_pos, 9.4, 0.85, 0.20)
					for k in range(7):
						var off4: float = (float(k) - 3.0) * 0.34
						var v4: Vector3 = base_v4.rotated(Vector3.UP, off4) + Vector3(0.0, float(3 - absi(k - 3)) * 0.65, 0.0)
						var kin4: Dictionary = {"mode": "halt_and_snipe", "halt_at": 0.34, "fire_at": 0.78 + float(k) * 0.12, "snipe_speed": 23.0}
						b.fire_orb(actions, orig4, v4, b.dmg(0.78), Color("#52e8ff"), 1.08, kin4, 2.9)
					_sfx(audio, "magic", 0.06, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 10
				b.face_toward(_flat_dir(p, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # MO BIA TROI DAT: slams shield raising 5 marching tombstone pillars + summons golem sentinel
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(0.92, 1.18, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.92 * pc
					if vfx != null:
						vfx.add_trauma(0.38)
					_sfx(audio, "boss_explode", 0.08, -4.5)
			elif b.sub_stage == 1:
				b.skill_col = 11
				if b.step_cd <= 0.0 and b.sub_step < 5:
					b.step_cd = 0.16 * pc
					var spot5: Vector3 = b.clamp_arena(p + b.aim_dir * (2.6 + float(b.sub_step) * 2.7), 2.5)
					b.spawn_sigil(vfx, world_map, spot5, 1.95, 0.72 * pc, Color("#52e8ff"), b.dmg(0.88), true)
					_sfx(audio, "block_break", 0.12, -5.5)
					if b.sub_step == 4:
						var perp5: Vector3 = Vector3(-b.aim_dir.z, 0.0, b.aim_dir.x)
						var g_pos: Vector3 = b.clamp_arena(p + perp5 * 3.8 + b.aim_dir * 2.5, 3.2)
						b.emit_minion(actions, g_pos, "golem")
						_burst(vfx, g_pos + Vector3(0.0, 1.0, 0.0), Color("#e8b85a"), 14, 6.2, true)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.36 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # TIENG CHUONG NHA THO CO: 3D Volumetric Sonic Dome + mid-air soul waves + aerial sphere AoEs
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 1.08, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.60 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				if b.step_cd <= 0.0 and b.sub_step < 3:
					b.step_cd = 0.52 * pc
					var c_cyan: Color = Color("#52e8ff")
					var muz6: Vector3 = b.muzzle_3d()
					b.emit_slam_3d(actions, muz6, 6.8, b.dmg(0.95))
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.0, 0.65 * pc, c_cyan, b.dmg(0.90))
					_shockwave(vfx, p, 13.5, c_cyan, 10.6, false)
					_burst(vfx, muz6 + Vector3(0.0, 0.4, 0.0), Color("#e8b85a"), 12, 6.4, true)
					if vfx != null:
						vfx.add_trauma(0.32)
					_sfx(audio, "mine_hit", 0.05, -3.5)
					var orig6w: Vector3 = b.muzzle_3d(0.15)
					var v6w: Vector3 = b.aim_vel(orig6w, focus_pos, 14.5, 0.85, 0.0)
					for k in range(3):
						var off6: float = (float(k) - 1.0) * 0.36
						b.fire_wave(actions, orig6w, v6w.rotated(Vector3.UP, off6), b.dmg(0.78), c, 1.25, {"mode": "straight"}, 2.4)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # BUOC NHAY DOAT MENH: Adaptive high grave-leap w/ mid-air 3D slam vs flying targets
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.sub_step == 0 and b.skill_pts.size() >= 2:
					b.sub_step = 1
					b.spawn_sigil(vfx, world_map, b.skill_pts[1], 4.4, 0.98 * pc, c, 0, false)
				b.desired_scale = Vector3(1.26, 0.78, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					var peak7: float = maxf(5.5, float(b.target_alt(focus_pos, world_map)) + 1.8)
					b.skill_floats = [peak7]
					b.custom_air_override = true
					b.state_timer = 0.62 * pc
					_sfx(audio, "jump", 0.06, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 9
				var u7: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.62 * pc), 0.0, 1.0)
				var s7: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 2 else p
				var e7: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 2 else focus_pos
				e7.y = _ground_y(world_map, e7)
				var peak7_val: float = float(b.skill_floats[0]) if b.skill_floats.size() >= 1 else 5.5
				b.pos3 = s7.lerp(e7, u7)
				b.air_height = 4.0 * peak7_val * u7 * (1.0 - u7)
				b.desired_scale = Vector3(0.86, 1.24, 1.0)
				if u7 >= 0.45 and b.sub_step == 0 and b.is_target_airborne(focus_pos, world_map):
					b.sub_step = 1
					var air_m7: Vector3 = b.muzzle_3d()
					b.emit_slam_3d(actions, air_m7, 4.6, b.dmg(0.92))
					_burst(vfx, air_m7, Color("#52e8ff"), 16, 7.8, true)
					_shockwave(vfx, air_m7, 9.5, c, 10.5, true)
					_sfx(audio, "swing", 0.08, -3.5)
				if b.state_timer <= 0.0:
					b.pos3 = e7
					b.air_height = 0.0
					b.custom_air_override = false
					b.emit_slam(actions, e7, 4.5, b.dmg(1.05), 1.50)
					_shockwave(vfx, e7, 13.0, c, 11.4, false)
					_burst(vfx, e7 + Vector3(0.0, 0.9, 0.0), Color("#e8b85a"), 18, 8.2, true)
					if vfx != null:
						vfx.add_trauma(0.62)
					_sfx(audio, "boss_explode", 0.05, -3.5)
					var gy7: float = _ground_y(world_map, e7)
					var cross_dirs: Array[Vector3] = [Vector3(1, 0, 0), Vector3(-1, 0, 0), Vector3(0, 0, 1), Vector3(0, 0, -1)]
					for cd in cross_dirs:
						b.fire_wave(actions, Vector3(e7.x, gy7 + 0.68, e7.z), cd * 14.5, b.dmg(0.84), c, 1.45, {"mode": "straight"}, 2.4)
					if b.is_target_airborne(focus_pos, world_map):
						var orig7_air: Vector3 = b.muzzle_3d()
						var v7_air: Vector3 = b.aim_vel(orig7_air, focus_pos, 15.0, 0.85, 0.0)
						for ak7 in range(3):
							b.fire_wave(actions, orig7_air, v7_air.rotated(Vector3.UP, (float(ak7) - 1.0) * 0.25), b.dmg(0.80), c2, 1.30, {"mode": "straight"}, 2.3)
					if b.phase >= 2:
						for k in range(4):
							var da: float = float(k) * (PI * 0.5) + PI * 0.25
							b.fire_wave(actions, Vector3(e7.x, gy7 + 0.68, e7.z), Vector3(cos(da), 0.0, sin(da)) * 13.0, b.dmg(0.76), c2, 1.25, {"mode": "straight"}, 2.2)
					b.sub_stage = 2
					b.state_timer = 0.40 * pc
			else:
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # LONG XUONG GIAM CAM: octagonal ring of 8 lingering_mine stakes around player leaving 1 gap
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 1.12, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.56 * pc
					var gap_idx: int = int(b.skill_floats[0]) if b.skill_floats.size() >= 1 else 0
					for k in range(8):
						if k == gap_idx:
							continue
						var a8: float = float(k) * (TAU / 8.0)
						var stake_p: Vector3 = b.clamp_arena(b.target_pos + Vector3(cos(a8) * 4.6, 0.0, sin(a8) * 4.6), 2.5)
						var gy8: float = _ground_y(world_map, stake_p)
						var orig8: Vector3 = p.lerp(stake_p, 0.35)
						orig8.y = maxf(p.y, gy8) + 0.72
						var v8: Vector3 = (Vector3(stake_p.x, gy8 + 0.60, stake_p.z) - orig8) * 5.2
						var kin8: Dictionary = {"mode": "lingering_mine", "rise_speed": 0.0, "burst_count": 4, "burst_speed": 9.8}
						b.fire_orb(actions, orig8, v8, b.dmg(0.78), Color("#e8b85a"), 1.28, kin8, 2.75)
					var muz8: Vector3 = b.muzzle_3d()
					b.fire_orb(actions, muz8, b.aim_vel(muz8, focus_pos, 12.2, 0.85, 0.0), b.dmg(0.80), c, 1.22, {"mode": "straight"}, 2.4)
					_sfx(audio, "block_break", 0.08, -4.5)
			elif b.sub_stage == 1:
				b.skill_col = 10
				b.pos3 += _flat_dir(p, focus_pos) * (3.8 * delta)
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # SONG TRAM AM DUONG: pitched low-to-high Yin/Yang slash waves from muzzle_3d
			if b.sub_stage == 0:
				b.skill_col = 8
				b.face_toward(b.aim_dir)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.42 * pc
					var orig9a: Vector3 = b.muzzle_3d(-0.45)
					var v9a: Vector3 = b.aim_vel(orig9a, focus_pos, 13.8, 0.55, 0.0)
					for k in range(3):
						var off9: float = (float(k) - 1.0) * 0.28
						b.fire_wave(actions, orig9a, v9a.rotated(Vector3.UP, off9), b.dmg(0.88), c, 1.65 if k == 1 else 1.25, {"mode": "accel_lance", "accel": 14.0, "max_speed": 24.0}, 2.4)
					_sfx(audio, "swing", 0.08, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = true
					b.state_timer = 0.44 * pc
					var peak9: float = clampf(maxf(1.8, float(b.target_alt(focus_pos, world_map)) * 0.5 + 1.2), 1.8, 3.8)
					b.skill_floats = [peak9]
					var orig9b: Vector3 = b.muzzle_3d(0.45)
					var v9b: Vector3 = b.aim_vel(orig9b, focus_pos, 15.5, 0.85, 0.0)
					for k2 in range(5):
						var off9h: float = (float(k2) - 2.0) * 0.24
						b.fire_wave(actions, orig9b, v9b.rotated(Vector3.UP, off9h), b.dmg(0.82), Color("#e8b85a"), 1.38, {"mode": "straight"}, 2.4)
					_sfx(audio, "swing", 0.12, -3.5)
			elif b.sub_stage == 2:
				b.skill_col = 10
				var u9: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.44 * pc), 0.0, 1.0)
				var peak9_val: float = float(b.skill_floats[0]) if b.skill_floats.size() >= 1 else 1.8
				b.air_height = 4.0 * peak9_val * u9 * (1.0 - u9)
				if b.state_timer <= 0.0:
					b.air_height = 0.0
					b.custom_air_override = false
					b.finish_skill()

		10: # SUONG MU NGHIA DIA: dissolves into cyan mist gliding behind player for backstab uppercut
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(0.70, 1.18, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.52 * pc
			elif b.sub_stage == 1:
				b.skill_col = 9
				b.desired_scale = Vector3(0.74, 1.12, 1.0)
				var u10: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.52 * pc), 0.0, 1.0)
				var s10: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 2 else p
				var e10: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 2 else focus_pos
				e10.y = _ground_y(world_map, e10)
				b.pos3 = s10.lerp(e10, u10)
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.05
					b.spawn_afterimage(vfx, Color("#52e8ff"), 0.30)
				if b.state_timer <= 0.0:
					b.pos3 = e10
					b.sub_stage = 2
					b.state_timer = 0.42 * pc
					var d10: Vector3 = _flat_dir(e10, focus_pos)
					b.face_toward(d10)
					b.emit_slam(actions, e10 + d10 * 1.6, 3.5, b.dmg(0.98), 2.2)
					var muz10: Vector3 = b.muzzle_3d()
					_burst(vfx, muz10, Color("#52e8ff"), 14, 7.2, true)
					var v10: Vector3 = b.aim_vel(muz10, focus_pos, 16.0, 0.85, 0.0)
					for k in range(3):
						var off10: float = (float(k) - 1.0) * 0.30
						b.fire_wave(actions, muz10, v10.rotated(Vector3.UP, off10), b.dmg(0.80), c2, 1.35, {"mode": "straight"}, 1.8)
					_sfx(audio, "swing", 0.08, -3.5)
			else:
				b.skill_col = 11
				b.desired_scale = Vector3(1.22, 1.08, 1.0)
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # XICH HON KEO NGUOC: 3D inclined Soul-Chain beam + 3D pull yanking flying players into slam
			if b.sub_stage == 0:
				b.skill_col = 8
				b.face_toward(_flat_dir(p, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.78 * pc
					var orig11: Vector3 = b.muzzle_3d()
					var v11: Vector3 = b.aim_vel(orig11, focus_pos, 17.5, 0.85, 0.0)
					var kin11: Dictionary = {"mode": "boomerang", "out_time": 0.44, "hover_time": 0.10, "return_pos": orig11, "return_speed": 22.0}
					b.fire_wave(actions, orig11, v11.rotated(Vector3.UP, 0.22), b.dmg(0.76), Color("#52e8ff"), 1.32, kin11, 1.8)
					b.fire_wave(actions, orig11, v11.rotated(Vector3.UP, -0.22), b.dmg(0.76), Color("#52e8ff"), 1.32, kin11, 1.8)
					b.spawn_beam(vfx, orig11, focus_pos + Vector3(0.0, 0.85, 0.0), 1.15, 0.72 * pc, Color("#52e8ff"), b.dmg(0.75))
					b.spawn_sigil(vfx, world_map, p, 4.2, 0.78 * pc, Color("#e8b85a"), 0, false)
					_sfx(audio, "magic", 0.08, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 9
				b.desired_scale = Vector3(1.16, 1.26, 1.0)
				var anchor11: Vector3 = b.muzzle_3d()
				b.emit_pull_push_3d(actions, anchor11, 18.0, 12.5, 1.15)
				if b.step_cd <= 0.0:
					b.step_cd = 0.16
					b.spawn_beam(vfx, anchor11, focus_pos + Vector3(0.0, 0.85, 0.0), 0.72, 0.16, Color("#52e8ff"), 0)
					_burst(vfx, anchor11, Color("#52e8ff"), 6, 4.5, true)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.46 * pc
					b.emit_slam(actions, p, 4.4, b.dmg(1.10), 2.4)
					_shockwave(vfx, p, 13.5, Color("#e8b85a"), 11.8, false)
					_burst(vfx, p + Vector3(0.0, 1.0, 0.0), Color("#e8b85a"), 20, 8.8, true)
					if vfx != null:
						vfx.add_trauma(0.65)
					_sfx(audio, "boss_explode", 0.06, -3.0)
					b.fire_radial_3d(actions, b.muzzle_3d(), focus_pos, 6, 13.5, b.dmg(0.76), Color("#e8b85a"), 1.12, {"mode": "straight"}, 2.1)
			else:
				b.skill_col = 11
				if b.state_timer <= 0.0:
					b.finish_skill()

		12: # BAN AN DAI THANH DUONG: Ultimate planted shield, sky-piercing judgment pillars + 3D aerial spheres
			if b.sub_stage == 0:
				b.skill_col = 8
				b.guard_dmg_mult = 0.45
				if b.sub_step == 0:
					b.sub_step = 1
					for ig in range(6):
						var a12g: float = float(ig) * (TAU / 6.0)
						var sp12g: Vector3 = b.clamp_arena(b.target_pos + Vector3(cos(a12g) * 5.2, 0.0, sin(a12g) * 5.2), 2.8)
						b.spawn_tall_sigil(vfx, world_map, sp12g, 2.0, 1.18 * pc, Color("#e8b85a"), b.dmg(0.88), 9.6)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 2.9, 1.05 * pc, Color("#52e8ff"), b.dmg(0.92))
				b.desired_scale = Vector3(1.22, 0.94, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.72 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				b.guard_dmg_mult = 0.45
				b.face_toward(_flat_dir(p, focus_pos))
				if b.step_cd <= 0.0 and b.sub_step < 4:
					b.step_cd = 0.42 * pc
					_shockwave(vfx, p, 14.5, Color("#e8b85a") if b.sub_step % 2 == 0 else c, 11.4, false)
					if vfx != null:
						vfx.add_trauma(0.35)
					_sfx(audio, "mine_hit", 0.05, -3.5)
					if b.sub_step == 0 or b.sub_step == 2:
						var orig12: Vector3 = b.muzzle_3d()
						var v12: Vector3 = b.aim_vel(orig12, focus_pos, 18.0, 0.85, 0.0)
						var kin12: Dictionary = {"mode": "boomerang", "out_time": 0.68, "hover_time": 0.18, "return_pos": orig12, "return_speed": 22.0}
						b.fire_wave(actions, orig12, v12.rotated(Vector3.UP, 0.40), b.dmg(0.92), c, 1.65, kin12, 2.4)
						b.fire_wave(actions, orig12, v12.rotated(Vector3.UP, -0.40), b.dmg(0.92), Color("#e8b85a"), 1.65, kin12, 2.4)
						if b.sub_step == 2:
							b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.1, 0.72 * pc, Color("#e8b85a"), b.dmg(0.92))
						_sfx(audio, "swing", 0.08, -4.0)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.guard_dmg_mult = 1.0
					b.state_timer = 0.45 * pc
					var fin12_m: Vector3 = b.muzzle_3d()
					_burst(vfx, fin12_m, c, 20, 8.6, true)
					b.fire_radial_3d(actions, fin12_m, focus_pos, 8, 15.0, b.dmg(0.84), c, 1.35, {"mode": "straight"}, 2.4, true)
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()
		_:
			b.finish_skill()


# ==============================================================================
# S4: CRYSTAL HORNET MATRIARCH VESPERA (12 UNIQUE SKILLS)
# ==============================================================================

static func _start_s4(b: Variant, sk: int, focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	var pc: float = b.pace()
	var c: Color = b.pcol()
	var p: Vector3 = b.pos3
	b.sub_stage = 0
	b.sub_step = 0
	b.step_cd = 0.0
	b.vel3 = Vector3.ZERO
	match sk:
		1: # LIEN TIEN NGOI PHA LE
			b.state_timer = 0.34 * pc
			var d1: Vector3 = _flat_dir(p, focus_pos)
			b.aim_dir = Vector3(-d1.z, 0.0, d1.x)
			_sfx(audio, "swing", 0.08, -4.5)
		2: # VU DIEU LUOT NGANG HOANG HAU
			b.state_timer = 0.34 * pc
			b.custom_air_override = true
			var d2: Vector3 = _flat_dir(p, focus_pos)
			var perp2: Vector3 = Vector3(-d2.z, 0.0, d2.x)
			var s_p2: Vector3 = b.clamp_arena(focus_pos - perp2 * 9.5, 3.2)
			var e_p2: Vector3 = b.clamp_arena(focus_pos + perp2 * 9.5, 3.2)
			b.skill_pts = [p, s_p2, e_p2]
			if vfx != null:
				vfx.show_floor_dash_lane(s_p2, e_p2, 2.2, 0.50 * pc)
			_sfx(audio, "boss_roar", 0.08, -5.0)
		3: # BAY ONG CAM TU
			b.state_timer = 0.40 * pc
			_sfx(audio, "magic", 0.08, -4.5)
			_burst(vfx, p + Vector3(0.0, 2.0, 0.0), Color("#ffd44a"), 14, 6.2, true)
		4: # MAT DOC NHO GIOT
			b.state_timer = 0.38 * pc
			b.custom_air_override = true
			b.target_pos = focus_pos
			_sfx(audio, "jump", 0.06, -4.5)
		5: # TRAN PHAP LUC GIAC TO ONG
			b.state_timer = 0.40 * pc
			b.custom_air_override = true
			b.target_pos = focus_pos
			_sfx(audio, "magic", 0.05, -4.0)
		6: # THUY LOI PHAN HOA KHONG TRUNG
			b.state_timer = 0.36 * pc
			b.custom_air_override = true
			_sfx(audio, "magic", 0.08, -4.5)
		7: # CU CHICH XUYEN GIAP
			b.state_timer = 0.48 * pc
			b.custom_air_override = true
			var orig7_s: Vector3 = b.muzzle_3d()
			var dir7_s: Vector3 = b.aim_vel(orig7_s, focus_pos, 1.0, 0.85, 0.0)
			var end7: Vector3 = b.clamp_arena(orig7_s + dir7_s * 15.5, 2.8)
			b.skill_pts = [p, end7]
			b.spawn_beam(vfx, orig7_s, end7, 0.95, 0.48 * pc, Color("#94ff78"), 0)
			_sfx(audio, "swing", 0.06, -4.0)
		8: # CANH KINH BAO PHAN
			b.state_timer = 0.36 * pc
			_sfx(audio, "boss_roar", 0.08, -4.5)
			_burst(vfx, p + Vector3(0.0, 2.1, 0.0), Color("#ffd44a"), 12, 6.8, true)
		9: # TRUNG ONG PHA LE NO RO
			b.state_timer = 0.38 * pc
			b.custom_air_override = true
			_sfx(audio, "magic", 0.08, -4.5)
		10: # DUONG BAY SO TAM TU THAN
			b.state_timer = 0.36 * pc
			b.custom_air_override = true
			b.target_pos = focus_pos
			_sfx(audio, "swing", 0.06, -4.5)
		11: # MUA KIM THIEN DINH
			b.state_timer = 0.42 * pc
			b.custom_air_override = true
			_sfx(audio, "magic", 0.06, -4.0)
		12: # CON THINH NO TO ONG HOANG GIA
			b.state_timer = 0.46 * pc
			b.custom_air_override = true
			var d12: Vector3 = _flat_dir(p, focus_pos)
			var perp12: Vector3 = Vector3(-d12.z, 0.0, d12.x)
			var s12: Vector3 = b.clamp_arena(focus_pos - perp12 * 10.5, 3.0)
			var e12: Vector3 = b.clamp_arena(focus_pos + perp12 * 10.5, 3.0)
			b.skill_pts = [p, s12, e12]
			_banner_text(b, vfx, "CƠN THỊNH NỘ TỔ ONG HOÀNG GIA!", Color("#ffd44a"))
			_sfx(audio, "boss_roar", 0.04, -2.5)
			_burst(vfx, p + Vector3(0.0, 2.2, 0.0), c, 18, 7.6, true)
		_:
			b.finish_skill()


static func _step_s4(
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
	var c: Color = b.pcol()
	var c2: Color = b.secondary_color
	var p: Vector3 = b.pos3
	b.state_timer -= delta
	b.step_cd -= delta

	match sk:
		1: # LIEN TIEN NGOI PHA LE: strafes laterally firing 3D-aimed accel_lance stingers + radial burst
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.16, 0.94, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.15 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				var sign_s: float = 1.0 if b.sub_step < 5 else -1.0
				b.pos3 += b.aim_dir * (11.2 * sign_s * delta)
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if b.step_cd <= 0.0 and b.sub_step < 9:
					b.step_cd = 0.12 * pc
					var orig1: Vector3 = b.muzzle_3d()
					var jit: float = (float((b.sub_step % 3) - 1)) * 0.09
					var vel1: Vector3 = b.aim_vel(orig1, focus_pos, 14.8, 0.85, 0.0).rotated(Vector3.UP, jit)
					var kin1: Dictionary = {"mode": "accel_lance", "accel": 26.0, "max_speed": 29.0}
					b.fire_orb(actions, orig1, vel1, b.dmg(0.72), c if b.sub_step % 2 == 0 else Color("#ffd44a"), 1.04, kin1, 2.2)
					if b.sub_step == 8:
						b.fire_radial_3d(actions, orig1, focus_pos, 5, 13.5, b.dmg(0.74), Color("#ffd44a"), 1.04, {"mode": "accel_lance", "accel": 22.0, "max_speed": 26.0}, 2.2)
					_sfx(audio, "swing", 0.14, -6.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		2: # VU DIEU LUOT NGANG HOANG HAU: 3D altitude-matched sky swoops dropping spherical_3d honey globs
			if b.sub_stage == 0:
				b.skill_col = 8
				var u2p: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.34 * pc), 0.0, 1.0)
				var s2_0: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 3 else p
				var s2_1: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 3 else p
				s2_1.y = _ground_y(world_map, s2_1)
				b.pos3 = s2_0.lerp(s2_1, u2p)
				var dog_h2_0: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4, 1.35, 6.8)
				b.air_height = lerpf(float(b.air_height), dog_h2_0, minf(1.0, delta * 9.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.52 * pc
					_sfx(audio, "swing", 0.06, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 11
				var sw_i: int = clampi(b.sub_step, 0, 1)
				var dog_h2_1: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4 + (0.0 if sw_i == 0 else 0.9), 1.35, 6.8)
				b.air_height = lerpf(float(b.air_height), dog_h2_1, minf(1.0, delta * 10.0))
				var u2: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.52 * pc), 0.0, 1.0)
				var p_a: Vector3 = b.skill_pts[1] if (sw_i == 0 and b.skill_pts.size() >= 3) else (b.skill_pts[2] if b.skill_pts.size() >= 3 else p)
				var p_b: Vector3 = b.skill_pts[2] if (sw_i == 0 and b.skill_pts.size() >= 3) else (b.skill_pts[1] if b.skill_pts.size() >= 3 else focus_pos)
				p_a.y = _ground_y(world_map, p_a)
				p_b.y = _ground_y(world_map, p_b)
				b.pos3 = p_a.lerp(p_b, u2)
				b.face_toward(_flat_dir(p_a, p_b))
				b.desired_scale = Vector3(1.26, 0.86, 1.0)
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.06
					b.spawn_afterimage(vfx, Color("#ffd44a"), 0.25)
				if b.step_cd <= 0.0:
					b.step_cd = 0.13 * pc
					var kin2: Dictionary = {"mode": "gravity_bounce", "grav": 20.0, "bounces": 2, "restitution": 0.72, "splash_count": 3, "splash_speed": 9.8, "spherical_3d": true}
					b.fire_orb(actions, b.muzzle_3d(-0.35), Vector3(randf_range(-2.4, 2.4), -1.5, randf_range(-2.4, 2.4)), b.dmg(0.74), Color("#94ff78"), 1.06, kin2, 2.2)
				if b.state_timer <= 0.0:
					if b.sub_step == 0:
						b.sub_step = 1
						b.sub_stage = 2
						b.state_timer = 0.24 * pc
						if vfx != null and b.skill_pts.size() >= 3:
							vfx.show_floor_dash_lane(b.skill_pts[2], b.skill_pts[1], 2.2, 0.30 * pc)
					else:
						b.sub_stage = 3
						b.custom_air_override = false
						b.state_timer = 0.32 * pc
			elif b.sub_stage == 2:
				b.skill_col = 8
				var dog_h2_2: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4, 1.35, 6.8)
				b.air_height = lerpf(float(b.air_height), dog_h2_2, minf(1.0, delta * 9.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.52 * pc
					_sfx(audio, "swing", 0.1, -4.0)
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		3: # BAY ONG CAM TU: 7 homing golden killer-bee constructs pitched in 3D + 3D radial burst
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.24, 1.06, 1.0)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.92 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				if b.step_cd <= 0.0 and b.sub_step < 7:
					b.step_cd = 0.10 * pc
					var orig3: Vector3 = b.muzzle_3d()
					var fan_a: float = (float(b.sub_step) - 3.0) * 0.46
					var v3: Vector3 = b.aim_vel(orig3, focus_pos, 11.4, 0.85, 0.14).rotated(Vector3.UP, fan_a) + Vector3(0.0, float(b.sub_step % 3) * 0.65, 0.0)
					var kin3: Dictionary = {"mode": "homing", "delay": 0.14, "homing_dur": 1.95, "turn_rate": 3.6, "target_y": 0.85}
					b.fire_orb(actions, orig3, v3, b.dmg(0.75), Color("#ffd44a"), 1.08, kin3, 2.75)
					if b.sub_step == 6:
						b.fire_radial_3d(actions, orig3, focus_pos, 6, 11.0, b.dmg(0.75), Color("#ffd44a"), 1.06, kin3, 2.75)
					_sfx(audio, "magic", 0.14, -6.0)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		4: # MAT DOC NHO GIOT: ascends above target flying smooth figure-8 dropping spherical_3d honey globs
			if b.sub_stage == 0:
				b.skill_col = 8
				var high_h4: float = clampf(float(b.target_alt(focus_pos, world_map)) + 3.0, 4.6, 7.2)
				b.air_height = lerpf(float(b.air_height), high_h4, minf(1.0, delta * 8.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.state_timer = 1.65 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				var high_h4_b: float = clampf(float(b.target_alt(focus_pos, world_map)) + 3.0, 4.6, 7.2)
				b.air_height = lerpf(float(b.air_height), high_h4_b, minf(1.0, delta * 6.5))
				var u4: float = clampf(1.0 - b.state_timer / maxf(0.05, 1.65 * pc), 0.0, 1.0)
				var ang4: float = u4 * TAU
				var ctr4: Vector3 = b.target_pos
				var want4: Vector3 = b.clamp_arena(ctr4 + Vector3(sin(ang4) * 6.5, 0.0, sin(ang4 * 2.0) * 3.8), 3.0)
				b.pos3 = b.pos3.lerp(want4, minf(1.0, delta * 9.0))
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if b.step_cd <= 0.0:
					b.step_cd = 0.18 * pc
					var kin4: Dictionary = {"mode": "gravity_bounce", "grav": 20.0, "bounces": 3, "restitution": 0.78, "splash_count": 3, "splash_speed": 9.8, "spherical_3d": true}
					b.fire_orb(actions, b.muzzle_3d(-0.2), Vector3(randf_range(-3.0, 3.0), -2.2, randf_range(-3.0, 3.0)), b.dmg(0.78), c2 if b.sub_step % 2 == 0 else c, 1.24, kin4, 3.0)
					_sfx(audio, "mine_hit", 0.14, -6.0)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.36 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		5: # TRAN PHAP LUC GIAC TO ONG: 7-cell Hexagonal Honeycomb + adaptive sky-tracking stingers
			if b.sub_stage == 0:
				b.skill_col = 8
				if b.sub_step == 0:
					b.sub_step = 1
					for hk5 in range(6):
						var a5: float = float(hk5) * (TAU / 6.0)
						var vp5: Vector3 = b.clamp_arena(b.target_pos + Vector3(cos(a5) * 4.6, 0.0, sin(a5) * 4.6), 2.5)
						b.spawn_sigil(vfx, world_map, vp5, 2.05, 0.82 * pc, Color("#ffd44a"), b.dmg(0.86), true)
					b.spawn_sigil(vfx, world_map, b.target_pos, 2.35, 1.18 * pc, Color("#94ff78"), b.dmg(0.95), true)
				_track_air_alt(b, focus_pos, world_map, delta, 2.8, 6.8, 0.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.25 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				_track_air_alt(b, focus_pos, world_map, delta, 2.8, 6.8, 0.5)
				var d5: Vector3 = _flat_dir(p, b.target_pos)
				var tang5: Vector3 = Vector3(-d5.z, 0.0, d5.x)
				b.pos3 += tang5 * (6.2 * delta)
				b.face_toward(d5)
				if b.step_cd <= 0.0 and b.sub_step < 4:
					b.step_cd = 0.28 * pc
					var orig5: Vector3 = b.muzzle_3d()
					b.fire_orb(actions, orig5, b.aim_vel(orig5, focus_pos, 14.0), b.dmg(0.74), Color("#ffd44a"), 1.08, {"mode": "straight"}, 2.2)
					_sfx(audio, "magic", 0.1, -5.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.30 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		6: # THUY LOI PHAN HOA KHONG TRUNG: 8 floating buoyant lingering_mine pollen-bombs at focus_pos.y + 0.85
			if b.sub_stage == 0:
				b.skill_col = 8
				_track_air_alt(b, focus_pos, world_map, delta, 2.4, 6.5, 0.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.04 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				var u6: float = clampf(1.0 - b.state_timer / maxf(0.05, 1.04 * pc), 0.0, 1.0)
				var arc_a: float = lerpf(-1.2, 1.2, u6)
				var d6: Vector3 = _flat_dir(p, focus_pos)
				var tang6: Vector3 = Vector3(-d6.z, 0.0, d6.x)
				b.pos3 += tang6 * (cos(arc_a) * 9.5 * delta)
				var mine_air6: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.6 + sin(u6 * PI) * 0.6, 2.0, 6.5)
				b.air_height = lerpf(float(b.air_height), mine_air6, minf(1.0, delta * 8.0))
				b.face_toward(_flat_dir(b.pos3, focus_pos))
				if b.step_cd <= 0.0 and b.sub_step < 8:
					b.step_cd = 0.12 * pc
					var spawn_p6: Vector3 = b.clamp_arena(b.pos3.lerp(focus_pos, 0.38), 2.5)
					var gy6: float = _ground_y(world_map, spawn_p6)
					spawn_p6.y = maxf(gy6 + 0.90, focus_pos.y + 0.85 + float((b.sub_step % 3) - 1) * 0.65)
					var pop_a: float = float(b.sub_step) * (TAU / 8.0)
					var kin6: Dictionary = {"mode": "lingering_mine", "rise_speed": 0.14, "burst_count": 6, "burst_speed": 11.2, "spherical_3d": true}
					b.fire_orb(actions, spawn_p6, Vector3(cos(pop_a) * 3.2, 0.0, sin(pop_a) * 3.2), b.dmg(0.76), Color("#ffd44a"), 1.25, kin6, 2.55)
					_burst(vfx, spawn_p6, Color("#ffd44a"), 6, 4.0, true)
					_sfx(audio, "mine_hit", 0.14, -6.0)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.32 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		7: # CU CHICH XUYEN GIAP: coils at player sky altitude, 3D beam sightline & supersonic sky-dogfight lunge
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(0.76, 1.24, 1.0)
				var dog_h7_0: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4, 1.35, 6.8)
				b.air_height = lerpf(float(b.air_height), dog_h7_0, minf(1.0, delta * 9.0))
				b.face_toward(_flat_dir(p, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.state_timer = 0.38 * pc
					var orig7: Vector3 = b.muzzle_3d()
					var dir7_3d: Vector3 = b.aim_vel(orig7, focus_pos, 1.0, 0.85, 0.0)
					var beam_end7: Vector3 = b.clamp_arena(orig7 + dir7_3d * 15.5, 2.8)
					beam_end7.y = maxf(beam_end7.y, _ground_y(world_map, beam_end7) + 0.85)
					var lunge_end7: Vector3 = Vector3(beam_end7.x, _ground_y(world_map, beam_end7), beam_end7.z)
					b.skill_pts = [p, lunge_end7]
					b.spawn_beam(vfx, orig7, beam_end7, 1.25, 0.30, Color("#94ff78"), b.dmg(0.92))
					for k in range(3):
						var off7: float = (float(k) - 1.0) * 0.12
						b.fire_orb(actions, orig7, dir7_3d.rotated(Vector3.UP, off7) * 18.0, b.dmg(0.84), Color("#94ff78"), 1.15, {"mode": "accel_lance", "accel": 30.0, "max_speed": 32.0}, 1.9)
					_sfx(audio, "boss_explode", 0.1, -4.0)
			elif b.sub_stage == 1:
				b.skill_col = 11
				b.desired_scale = Vector3(1.32, 0.78, 1.0)
				var u7: float = clampf(1.0 - b.state_timer / maxf(0.04, 0.38 * pc), 0.0, 1.0)
				var p0_7: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 2 else p
				var p1_7: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 2 else focus_pos
				p1_7.y = _ground_y(world_map, p1_7)
				b.pos3 = p0_7.lerp(p1_7, u7)
				var dog_h7_1: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4, 1.35, 6.8)
				b.air_height = lerpf(float(b.air_height), dog_h7_1, minf(1.0, delta * 9.0))
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.05
					b.spawn_afterimage(vfx, Color("#94ff78"), 0.25)
				if b.state_timer <= 0.0:
					b.pos3 = p1_7
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.34 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		8: # CANH KINH BAO PHAN: 3D sky-gale push + 3D wing-blades + mid-air pollen detonation AoE
			if b.sub_stage == 0:
				b.skill_col = 8
				b.desired_scale = Vector3(1.36, 0.92, 1.0)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 1.12 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				b.desired_scale = Vector3(1.26, 0.96, 1.0)
				var orig8: Vector3 = b.muzzle_3d()
				b.emit_pull_push_3d(actions, orig8, 16.5, -10.5, 0.75)
				if b.step_cd <= 0.0 and b.sub_step < 2:
					b.step_cd = 0.54 * pc
					var v8_base: Vector3 = b.aim_vel(orig8, focus_pos, 15.6, 0.85, 0.0)
					_shockwave(vfx, p, 13.5, Color("#ffd44a"), 13.5, true)
					_burst(vfx, orig8, Color("#ffd44a"), 16, 8.2, true)
					b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 2.9, 0.65 * pc, Color("#ffd44a"), b.dmg(0.86))
					for k in range(7):
						var off8: float = (float(k) - 3.0) * 0.22 + (0.11 if b.sub_step == 1 else 0.0)
						b.fire_wave(actions, orig8, v8_base.rotated(Vector3.UP, off8), b.dmg(0.80), Color("#ffd44a"), 1.32, {"mode": "straight"}, 2.3)
					_sfx(audio, "swing", 0.08, -3.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.state_timer = 0.30 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		9: # TRUNG ONG PHA LE NO RO: lobs 3 spherical_3d split_cluster cocoons pitched toward focus_pos.y + 0.85
			if b.sub_stage == 0:
				b.skill_col = 8
				_track_air_alt(b, focus_pos, world_map, delta, 2.5, 6.2, 0.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.85 * pc
			elif b.sub_stage == 1:
				b.skill_col = 11
				_track_air_alt(b, focus_pos, world_map, delta, 2.5, 6.2, 0.5)
				if b.step_cd <= 0.0 and b.sub_step < 3:
					b.step_cd = 0.26 * pc
					var orig9: Vector3 = b.muzzle_3d()
					var off9: float = (float(b.sub_step) - 1.0) * 0.45
					var v9: Vector3 = b.aim_vel(orig9, focus_pos, 11.8, 0.85, 0.12).rotated(Vector3.UP, off9)
					var child_k: Dictionary = {"mode": "accel_lance", "accel": 14.0, "max_speed": 22.0}
					var kin9: Dictionary = {"mode": "split_cluster", "split_at": 0.62, "grav": 8.0, "count": 6, "child_speed": 13.0, "spherical_3d": true, "child_kin": child_k}
					b.fire_orb(actions, orig9, v9, b.dmg(0.86), Color("#ffd44a") if b.sub_step == 1 else c, 1.62, kin9, 2.5)
					_sfx(audio, "magic", 0.08, -4.5)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.36 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		10: # DUONG BAY SO TAM TU THAN: 3D altitude-matched infinity-loop dogfighting eye-to-eye
			if b.sub_stage == 0:
				b.skill_col = 8
				var dog_h10_0: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4, 1.35, 6.8)
				b.air_height = lerpf(float(b.air_height), dog_h10_0, minf(1.0, delta * 8.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.step_cd = 0.0
					b.state_timer = 1.55 * pc
					_sfx(audio, "boss_roar", 0.08, -4.5)
			elif b.sub_stage == 1:
				b.skill_col = 11
				var dog_h10: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4, 1.35, 6.8)
				b.air_height = lerpf(float(b.air_height), dog_h10, minf(1.0, delta * 8.0))
				var u10: float = clampf(1.0 - b.state_timer / maxf(0.05, 1.55 * pc), 0.0, 1.0)
				var t10: float = u10 * TAU
				var ctr10: Vector3 = b.target_pos
				var next_p10: Vector3 = b.clamp_arena(ctr10 + Vector3(sin(t10) * 7.8, 0.0, sin(t10 * 2.0) * 4.4), 2.8)
				next_p10.y = _ground_y(world_map, next_p10)
				var move_d: Vector3 = _flat_dir(b.pos3, next_p10)
				b.pos3 = b.pos3.lerp(next_p10, minf(1.0, delta * 12.0))
				b.face_toward(move_d)
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.06
					b.spawn_afterimage(vfx, c, 0.24)
				if b.step_cd <= 0.0:
					b.step_cd = 0.14 * pc
					var perp10: Vector3 = Vector3(-move_d.z, 0.0, move_d.x)
					var orig10: Vector3 = b.muzzle_3d()
					var dy10: float = clampf((focus_pos.y + 0.85) - orig10.y, -4.5, 4.5)
					b.fire_orb(actions, orig10, Vector3(perp10.x * 13.5, dy10, perp10.z * 13.5), b.dmg(0.75), Color("#94ff78"), 1.06, {"mode": "straight"}, 2.1)
					b.fire_orb(actions, orig10, Vector3(-perp10.x * 13.5, dy10, -perp10.z * 13.5), b.dmg(0.75), Color("#ffd44a"), 1.06, {"mode": "straight"}, 2.1)
					b.fire_orb(actions, orig10, b.aim_vel(orig10, focus_pos, 14.5, 0.85, 0.0), b.dmg(0.76), c, 1.04, {"mode": "straight"}, 2.1)
					_sfx(audio, "swing", 0.12, -6.5)
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.30 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		11: # MUA KIM THIEN DINH: ascends high & arranges 12 halt_and_snipe crystal needles in royal crown arc
			if b.sub_stage == 0:
				b.skill_col = 8
				_track_air_alt(b, focus_pos, world_map, delta, 4.2, 6.8, 1.4)
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.84 * pc
			elif b.sub_stage == 1:
				b.skill_col = 10
				_track_air_alt(b, focus_pos, world_map, delta, 4.2, 6.8, 1.4)
				b.face_toward(_flat_dir(p, focus_pos))
				if b.step_cd <= 0.0 and b.sub_step < 12:
					b.step_cd = 0.06 * pc
					var d11: Vector3 = _flat_dir(p, focus_pos)
					var arc_a: float = (float(b.sub_step) / 11.0 - 0.5) * PI
					var crown_dir: Vector3 = Vector3(-d11.z, 0.0, d11.x) * sin(arc_a) + Vector3.UP * cos(arc_a * 0.65)
					var orig11: Vector3 = b.muzzle_3d()
					var kin11: Dictionary = {"mode": "halt_and_snipe", "halt_at": 0.24, "fire_at": 0.88 + float(b.sub_step) * 0.09, "snipe_speed": 25.5}
					b.fire_orb(actions, orig11, crown_dir.normalized() * 11.5, b.dmg(0.78), Color("#ffd44a") if b.sub_step % 2 == 0 else c, 1.10, kin11, 3.1)
					_sfx(audio, "magic", 0.14, -6.0)
					b.sub_step += 1
				if b.state_timer <= 0.0:
					b.sub_stage = 2
					b.custom_air_override = false
					b.state_timer = 0.52 * pc
			else:
				b.skill_col = 8
				if b.state_timer <= 0.0:
					b.finish_skill()

		12: # CON THINH NO TO ONG HOANG GIA: Ultimate 3D sky-dogfight swoops + honeycomb + 3D radial bee finale
			if b.sub_stage == 0:
				b.skill_col = 8
				var u12p: float = clampf(1.0 - b.state_timer / maxf(0.05, 0.46 * pc), 0.0, 1.0)
				var s12_0: Vector3 = b.skill_pts[0] if b.skill_pts.size() >= 3 else p
				var s12_1: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 3 else p
				s12_1.y = _ground_y(world_map, s12_1)
				b.pos3 = s12_0.lerp(s12_1, u12p)
				var dog_h12_0: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4, 1.35, 6.8)
				b.air_height = lerpf(float(b.air_height), dog_h12_0, minf(1.0, delta * 9.0))
				if b.state_timer <= 0.0:
					b.sub_stage = 1
					b.sub_step = 0
					b.step_cd = 0.0
					b.state_timer = 0.46 * pc
					if vfx != null and b.skill_pts.size() >= 3:
						vfx.show_floor_dash_lane(b.skill_pts[1], b.skill_pts[2], 2.4, 0.44 * pc)
					_sfx(audio, "swing", 0.08, -3.5)
			elif b.sub_stage == 1:
				b.skill_col = 11
				var sw12: int = clampi(b.sub_step, 0, 2)
				var u12: float = clampf(1.0 - b.state_timer / maxf(0.04, 0.46 * pc), 0.0, 1.0)
				var p_a12: Vector3 = b.skill_pts[1] if b.skill_pts.size() >= 3 else p
				var p_b12: Vector3 = b.skill_pts[2] if b.skill_pts.size() >= 3 else focus_pos
				p_a12.y = _ground_y(world_map, p_a12)
				p_b12.y = _ground_y(world_map, p_b12)
				b.pos3 = p_a12.lerp(p_b12, u12)
				var dog_h12: float = clampf(float(b.target_alt(focus_pos, world_map)) + 0.4 + float(sw12) * 0.35, 1.35, 6.8)
				b.air_height = lerpf(float(b.air_height), dog_h12, minf(1.0, delta * 9.0))
				b.face_toward(_flat_dir(p_a12, p_b12))
				b.desired_scale = Vector3(1.30, 0.84, 1.0)
				if b.afterimage_cd <= 0.0:
					b.afterimage_cd = 0.05
					b.spawn_afterimage(vfx, Color("#ffd44a") if sw12 % 2 == 0 else c, 0.25)
				if b.step_cd <= 0.0:
					b.step_cd = 0.12 * pc
					b.fire_orb(actions, b.muzzle_3d(-0.35), Vector3(randf_range(-2.5, 2.5), -1.2, randf_range(-2.5, 2.5)), b.dmg(0.75), c, 1.10, {"mode": "gravity_bounce", "grav": 21.0, "bounces": 2, "restitution": 0.74, "splash_count": 3, "splash_speed": 10.5, "spherical_3d": true}, 2.3)
				if b.state_timer <= 0.0:
					if sw12 == 1:
						for hk in range(6):
							var ha: float = float(hk) * (TAU / 6.0)
							b.spawn_sigil(vfx, world_map, focus_pos + Vector3(cos(ha) * 4.6, 0.0, sin(ha) * 4.6), 2.1, 0.85 * pc, Color("#ffd44a"), b.dmg(0.88), true)
						b.spawn_sigil(vfx, world_map, focus_pos, 2.4, 1.15 * pc, Color("#94ff78"), b.dmg(0.95), true)
						if b.is_target_airborne(focus_pos, world_map):
							b.spawn_aerial_aoe(vfx, world_map, focus_pos + Vector3(0.0, 0.85, 0.0), 3.0, 0.85 * pc, Color("#94ff78"), b.dmg(0.95))
					if b.sub_step < 2:
						b.sub_step += 1
						var nt12: Vector3 = b.cycle_to_next_target(focus_pos)
						var nd12: Vector3 = _flat_dir(b.pos3, nt12)
						var np12: Vector3 = Vector3(-nd12.z, 0.0, nd12.x)
						var next_s: Vector3 = b.pos3
						var next_e: Vector3 = b.clamp_arena(nt12 + nd12 * 8.5 + np12 * (3.5 if b.sub_step == 1 else -3.5), 3.0)
						b.skill_pts = [p, next_s, next_e]
						if vfx != null:
							vfx.show_floor_dash_lane(next_s, next_e, 2.4, 0.44 * pc)
						b.state_timer = 0.46 * pc
						_sfx(audio, "swing", 0.1, -3.5)
					else:
						b.sub_stage = 2
						b.state_timer = 0.58 * pc
						_shockwave(vfx, b.pos3, 15.5, Color("#ffd44a"), 12.6, false)
						if vfx != null:
							vfx.add_trauma(0.55)
						_sfx(audio, "boss_roar", 0.05, -3.0)
						var orig12_f: Vector3 = b.muzzle_3d(0.4)
						var kin_b12: Dictionary = {"mode": "homing", "delay": 0.15, "homing_dur": 2.1, "turn_rate": 3.8, "target_y": 0.85}
						b.fire_radial_3d(actions, orig12_f, focus_pos, 8, 11.8, b.dmg(0.82), Color("#ffd44a"), 1.14, kin_b12, 2.8)
						var v_aim12: Vector3 = b.aim_vel(orig12_f, focus_pos, 15.2, 0.85, 0.0)
						for ak12 in range(3):
							b.fire_orb(actions, orig12_f, v_aim12.rotated(Vector3.UP, (float(ak12) - 1.0) * 0.16), b.dmg(0.84), c, 1.16, {"mode": "accel_lance", "accel": 20.0, "max_speed": 27.0}, 2.4)
			else:
				b.skill_col = 8
				b.air_height = lerpf(float(b.air_height), float(b.base_hover_height), minf(1.0, delta * 7.0))
				if b.state_timer <= 0.0:
					b.custom_air_override = false
					b.finish_skill()
		_:
			b.finish_skill()
