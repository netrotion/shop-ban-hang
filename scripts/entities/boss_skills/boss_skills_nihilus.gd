class_name BossSkillsNihilus
extends RefCounted

## Handcrafted 22-Skill Choreography Module for Experimental Colossal Multi-Part Final Boss:
##   Đấng Hư Vô Nihilus (`boss_x0_nihilus_abyssal_apocalypse`)
## Features 6 independent organ sockets, 4 sweeping/rotating 3D colossal deathrays,
## 4 CC mechanics, all 14 3D projectile kinematic modes, and anti-air 3D zoning.

const SKILL_LABELS: Array[String] = [
	"PHÁO TỬ QUANG NHẬT THỰC HƯ VÔ",
	"XIỀNG XÍCH TỘI ĐỒ ÁP CHẾ",
	"SONG TRẢO NGHIỀN NÁT ĐẠI ĐỊA",
	"MƯA LỆ THIÊN NHÃN HƯ KHÔNG",
	"LƯỠI HÁI RẠCH TOẠC KHÔNG GIAN",
	"LƯ HƯƠNG ÁC MỘNG ĐẢO ĐIÊN",
	"VÒNG XOÁY BÁNH RĂNG TẬN THẾ",
	"GÔNG CÙM TRỌNG TRƯỜNG ĐÈ BẸP",
	"LỒNG GIAM NGƯNG ĐỌNG THỜI KHÔNG",
	"BÀN TAY HỐ ĐEN NUỐT CHỬNG",
	"THẬP TỰ QUANG LƯỚI PHÁN QUYẾT",
	"ĐÀN VỆ TINH NHẬT THỰC TRUY SÁT",
	"SONG TỬ QUANG CẮT ĐÔI BẦU TRỜI",
	"VŨ ĐIỆU NĂM CHI BẤT TỬ",
	"BÃO MƯA SAO BĂNG HỦY DIỆT",
	"MÊ CUNG XIỀNG XÍCH HƯ VÔ",
	"TIẾNG THÉT VỠ VỤN LINH HỒN",
	"NHỊP ĐẬP TRÁI TIM ĐIỂM KỲ DỊ",
	"TỨ ĐẠI TỬ QUANG QUAY CUỒNG",
	"CƠN MƯA HỒN CỐT VẠN KIẾP",
	"TĨNH LẶNG TUYỆT ĐỐI TRƯỚC TẬN THẾ",
	"KHẢI HUYỀN HƯ VÔ — VỤ NỔ KỲ DỊ CUỐI CÙNG",
]

const PART_HEAD: String = "head_crown_eye"
const PART_CLAW_L: String = "claw_left_shackle"
const PART_CLAW_R: String = "claw_right_reaper"
const PART_CENSER_L: String = "wing_censer_left"
const PART_CENSER_R: String = "wing_censer_right"
const PART_CORE: String = "heart_singularity_core"

const SIGIL_TEX: String = "res://assets/vfx/boss_skills/sigil_x0.png"

const COL_CRIMSON: Color = Color("#ff2468")
const COL_CORE_WHITE: Color = Color("#fff2fa")
const COL_VIOLET: Color = Color("#b84cff")
const COL_SHACKLE: Color = Color("#d050ff")
const COL_CYAN_CHRONO: Color = Color("#5ce8ff")
const COL_GOLD_SIGIL: Color = Color("#ffd466")
const COL_DARK_GOLD: Color = Color("#ff7a42")
const COL_SOUL_TEAL: Color = Color("#4effd2")


static func get_skill_label(sk_id: int) -> String:
	var idx: int = clampi(sk_id, 1, SKILL_LABELS.size()) - 1
	return SKILL_LABELS[idx]


static func tick_skill(
	b: Variant,
	delta: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var dt: float = maxf(0.0, delta)
	var sk: int = int(b.skill_id)
	if int(b.sub_stage) == 0:
		b.desired_scale = Vector3(0.92, 1.08, 1.0)
	else:
		b.desired_scale = Vector3(1.12, 0.93, 1.0)
	match sk:
		1:
			_skill_01_deathray_sweep(b, dt, player_pos, vfx, audio, out)
		2:
			_skill_02_shackle_cc(b, dt, player_pos, vfx, audio, out)
		3:
			_skill_03_twin_claw_crush(b, dt, player_pos, vfx, audio, out)
		4:
			_skill_04_eye_tear_rain(b, dt, player_pos, vfx, audio, out)
		5:
			_skill_05_reaper_rift(b, dt, player_pos, vfx, audio, out)
		6:
			_skill_06_nightmare_censer(b, dt, player_pos, vfx, audio, out)
		7:
			_skill_07_astrolabe_spiral(b, dt, player_pos, vfx, audio, out)
		8:
			_skill_08_gravity_crush(b, dt, player_pos, vfx, audio, out)
		9:
			_skill_09_chrono_cage(b, dt, player_pos, vfx, audio, out)
		10:
			_skill_10_blackhole_claw(b, dt, player_pos, vfx, audio, out)
		11:
			_skill_11_judgment_lattice(b, dt, player_pos, vfx, audio, out)
		12:
			_skill_12_eclipse_satellites(b, dt, player_pos, vfx, audio, out)
		13:
			_skill_13_twin_scissor_rays(b, dt, player_pos, vfx, audio, out)
		14:
			_skill_14_five_organ_relay(b, dt, player_pos, vfx, audio, out)
		15:
			_skill_15_comet_storm(b, dt, player_pos, vfx, audio, out)
		16:
			_skill_16_shackle_labyrinth(b, dt, player_pos, vfx, audio, out)
		17:
			_skill_17_soul_shatter_scream(b, dt, player_pos, vfx, audio, out)
		18:
			_skill_18_singularity_heartbeat(b, dt, player_pos, vfx, audio, out)
		19:
			_skill_19_four_arm_pinwheel(b, dt, player_pos, vfx, audio, out)
		20:
			_skill_20_myriad_soul_rain(b, dt, player_pos, vfx, audio, out)
		21:
			_skill_21_absolute_silence(b, dt, player_pos, vfx, audio, out)
		22:
			_skill_22_apocalypse_finale(b, dt, player_pos, vfx, audio, out)
		_:
			_end_skill(b, 0.85)


# ==============================================================================
# SHARED STRICTLY-TYPED HELPERS
# ==============================================================================

static func _need_stage0_init(b: Variant) -> bool:
	return int(b.sub_stage) == 0 and (b.skill_floats.is_empty() or float(b.state_timer) <= 0.0)


static func _end_skill(b: Variant, next_stalk_sec: float = 0.65) -> void:
	b.active_deathray_flag = false
	_reset_all_poses(b, 12.5)
	b.skill_pts.clear()
	b.skill_floats.clear()
	b.finish_skill(next_stalk_sec)


static func _pt(b: Variant, idx: int, fallback: Vector3) -> Vector3:
	if idx >= 0 and idx < b.skill_pts.size():
		return b.skill_pts[idx]
	return fallback


static func _flt(b: Variant, idx: int, fallback: float) -> float:
	if idx >= 0 and idx < b.skill_floats.size():
		return float(b.skill_floats[idx])
	return fallback


static func _flat_dir(from_p: Vector3, to_p: Vector3) -> Vector3:
	var d: Vector3 = Vector3(to_p.x - from_p.x, 0.0, to_p.z - from_p.z)
	if d.length_squared() < 0.0004:
		return Vector3.FORWARD
	return d.normalized()


static func _perp_xz(dir: Vector3) -> Vector3:
	var p: Vector3 = Vector3(-dir.z, 0.0, dir.x)
	if p.length_squared() < 0.0004:
		return Vector3.RIGHT
	return p.normalized()


static func _clamp_arena(p: Vector3, margin: float = 3.2) -> Vector3:
	var lim: float = World3DMap.WORLD_BOUND - margin
	return Vector3(clampf(p.x, -lim, lim), p.y, clampf(p.z, -lim, lim))


static func _ground_y(b: Variant, _player_pos: Vector3) -> float:
	var by: float = float(b.pos3.y)
	if absf(by) <= 1.25:
		return by
	return 0.0


static func _live_part_pos(b: Variant, preferred_part: String, fallback_part: String = PART_CORE) -> Vector3:
	if b.is_part_alive(preferred_part):
		return b.get_part_world_pos(preferred_part)
	if b.is_part_alive(fallback_part):
		return b.get_part_world_pos(fallback_part)
	return b.get_part_world_pos(preferred_part)


static func _pose_if_alive(
	b: Variant,
	part_id: String,
	local_offset: Vector3,
	anim_row: int = -1,
	anim_col: int = -1,
	lerp_rate: float = 13.0
) -> void:
	if b.is_part_alive(part_id):
		b.set_part_pose(part_id, local_offset, anim_row, anim_col, lerp_rate)


static func _target_if_alive(
	b: Variant,
	part_id: String,
	world_p: Vector3,
	anim_row: int = -1,
	anim_col: int = -1,
	lerp_rate: float = 13.0
) -> void:
	if b.is_part_alive(part_id):
		b.set_part_world_target(part_id, world_p, anim_row, anim_col, lerp_rate)


static func _reset_all_poses(b: Variant, lerp_rate: float = 12.5) -> void:
	var parts: Array[String] = [PART_HEAD, PART_CLAW_L, PART_CLAW_R, PART_CENSER_L, PART_CENSER_R, PART_CORE]
	for pid in parts:
		_pose_if_alive(b, pid, Vector3.ZERO, 0, -1, lerp_rate)


static func _sfx(audio: AudioManager, key: String, pitch_var: float = 0.06, vol_db: float = -4.0) -> void:
	if audio != null:
		audio.play_sfx(key, pitch_var, vol_db)


static func _burst(vfx: VfxManager, pos: Vector3, col: Color, cnt: int = 12, spd: float = 6.8) -> void:
	if vfx != null:
		vfx.spawn_burst(pos, col, cnt, spd, true)


static func _ring(vfx: VfxManager, pos: Vector3, max_r: float, col: Color, spd: float = 13.0, harmless: bool = true) -> void:
	if vfx != null:
		vfx.spawn_shockwave_ring(pos, max_r, col, spd * 1.42, harmless)


static func _trauma(vfx: VfxManager, amt: float) -> void:
	if vfx != null:
		vfx.add_trauma(amt)


static func _text(vfx: VfxManager, pos: Vector3, msg: String, col: Color, sc: float = 1.2) -> void:
	if vfx != null:
		vfx.spawn_floating_text(pos, msg, col, sc)


static func _sigil(
	vfx: VfxManager,
	pos: Vector3,
	gy: float,
	radius: float,
	duration: float,
	col: Color,
	damage: int,
	erupt_pillar: bool = true,
	pillar_h: float = 6.0
) -> void:
	if vfx == null:
		return
	var cl: Vector3 = _clamp_arena(pos, 2.5)
	cl.y = gy
	vfx.spawn_ground_telegraph(cl, radius, maxf(0.38, duration * 0.72), col, damage, erupt_pillar, SIGIL_TEX, pillar_h)


static func _aerial_aoe(
	b: Variant,
	vfx: VfxManager,
	pos: Vector3,
	_gy: float,
	radius: float,
	duration: float,
	col: Color,
	raw_damage: int
) -> void:
	if vfx == null:
		return
	b.spawn_aerial_aoe(vfx, pos, radius, maxf(0.38, duration * 0.72), col, raw_damage)


static func _spawn_deathray(
	vfx: VfxManager,
	ray_id: String,
	origin_3d: Vector3,
	target_3d: Vector3,
	width: float,
	duration: float,
	warmup: float,
	primary_col: Color,
	core_col: Color,
	damage: int
) -> void:
	if vfx != null:
		vfx.spawn_colossal_deathray(ray_id, origin_3d, target_3d, width, duration, warmup, primary_col, core_col, damage)


static func _update_deathray_pose(vfx: VfxManager, ray_id: String, origin_3d: Vector3, target_3d: Vector3) -> void:
	if vfx != null:
		vfx.update_colossal_deathray_pose(ray_id, origin_3d, target_3d)


static func _smoothstep(u: float) -> float:
	var c: float = clampf(u, 0.0, 1.0)
	return c * c * (3.0 - 2.0 * c)


static func _choreo_windup(b: Variant, col: int = 6) -> void:
	b.skill_col = clampi(col, 6, 8)
	b.desired_scale = Vector3(0.92, 1.08, 1.0)


static func _choreo_strike(b: Variant, col: int = 10) -> void:
	b.skill_col = clampi(col, 9, 12)
	b.desired_scale = Vector3(1.12, 0.93, 1.0)


static func _aerial_reposition(
	b: Variant,
	player_pos: Vector3,
	dt: float,
	flank_sgn: float,
	dist_pref: float,
	speed: float,
	_vfx: VfxManager
) -> void:
	var to_p: Vector3 = _flat_dir(b.pos3, player_pos)
	var perp: Vector3 = _perp_xz(to_p) * flank_sgn
	var dest: Vector3 = _clamp_arena(player_pos - to_p * dist_pref + perp * (dist_pref * 0.65), 6.5)
	var diff := Vector3(dest.x - float(b.pos3.x), 0.0, dest.z - float(b.pos3.z))
	var d_len: float = diff.length()
	var eff_spd: float = speed * 1.45
	if d_len > 0.35:
		var step_v: Vector3 = (diff / d_len) * minf(eff_spd, d_len / maxf(dt, 0.016))
		b.vel3 = Vector3(step_v.x, 0.0, step_v.z)
		b.pos3 = b.pos3 + b.vel3 * dt
	else:
		b.vel3 = perp * (eff_spd * 0.45)
		b.pos3 = b.pos3 + b.vel3 * dt
	b.skill_col = 13 + (int(floor(float(b.anim_time) * 12.0)) % 2)
	b.desired_scale = Vector3(1.10, 0.92, 1.0)
	b.face_toward(_flat_dir(b.pos3, player_pos))


# ==============================================================================
# SKILL 1: PHÁO TỬ QUANG NHẬT THỰC HƯ VÔ (Sweeping 3D Colossal Deathray)
# ==============================================================================

static func _skill_01_deathray_sweep(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	var eye_p: Vector3 = _live_part_pos(b, PART_HEAD)

	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var base_yaw: float = atan2(player_pos.z - eye_p.z, player_pos.x - eye_p.x)
		var sweep_sgn: float = 1.0 if randf() < 0.5 else -1.0
		var half_arc: float = deg_to_rad(84.0)
		var start_yaw: float = base_yaw - sweep_sgn * half_arc
		var aim_y: float = maxf(gy + 0.65, player_pos.y + 0.75)
		var sweep_start: Vector3 = Vector3(
			eye_p.x + cos(start_yaw) * 34.0,
			aim_y,
			eye_p.z + sin(start_yaw) * 34.0
		)
		b.skill_pts.append(sweep_start)
		b.skill_floats.append(base_yaw)
		b.skill_floats.append(sweep_sgn)
		b.skill_floats.append(half_arc)
		b.skill_floats.append(aim_y)
		b.state_timer = 0.52
		b.step_cd = 0.16
		b.active_deathray_flag = true
		_pose_if_alive(b, PART_HEAD, Vector3(0.0, -1.65, 2.15), 1, 0, 14.0)
		_pose_if_alive(b, PART_CENSER_L, Vector3(-2.0, 1.4, -1.2), 1, 0, 11.0)
		_pose_if_alive(b, PART_CENSER_R, Vector3(2.0, 1.4, -1.2), 1, 0, 11.0)
		_spawn_deathray(
			vfx, "nihilus_eye_ray", eye_p, sweep_start,
			3.8, 1.55, 0.52, COL_CRIMSON, COL_CORE_WHITE, b.scale_damage(52)
		)
		_burst(vfx, eye_p, COL_CRIMSON, 18, 8.2)
		_trauma(vfx, 0.48)
		_text(vfx, eye_p + Vector3(0.0, 3.6, 0.0), "PHÁO TỬ QUANG NHẬT THỰC!", COL_CRIMSON, 1.32)
		_sfx(audio, "boss_roar", 0.03, -1.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) > 0.24:
			_aerial_reposition(b, player_pos, dt, _flt(b, 1, 1.0), 12.5, 18.0, vfx)
		else:
			_choreo_windup(b, 7)
		_pose_if_alive(b, PART_HEAD, Vector3(0.0, -1.65, 2.15), 1, 0, 14.0)
		_update_deathray_pose(vfx, "nihilus_eye_ray", eye_p, _pt(b, 0, player_pos))
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.55
			b.step_cd = 0.18
			_choreo_strike(b, 10)
			_trauma(vfx, 0.55)
			_sfx(audio, "boss_explode", 0.04, -2.0)

	if int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		var u: float = clampf(1.0 - (float(b.state_timer) / 1.55), 0.0, 1.0)
		var su: float = lerpf(u, _smoothstep(u), 0.45)
		var base_y_ang: float = _flt(b, 0, 0.0)
		var sgn: float = _flt(b, 1, 1.0)
		var half_a: float = _flt(b, 2, deg_to_rad(84.0))
		var cur_yaw: float = (base_y_ang - sgn * half_a) + sgn * (2.0 * half_a) * su
		var tracked_y: float = lerpf(_flt(b, 3, player_pos.y + 0.75), maxf(gy + 0.55, player_pos.y + 0.75), minf(1.0, dt * 7.5))
		if b.skill_floats.size() >= 4:
			b.skill_floats[3] = tracked_y
		if u > 0.25 and u < 0.75:
			_aerial_reposition(b, player_pos, dt, -sgn, 13.0, 14.5, vfx)
		else:
			_choreo_strike(b, 10 if u < 0.5 else 11)
		var target_3d := Vector3(
			eye_p.x + cos(cur_yaw) * 34.0,
			tracked_y,
			eye_p.z + sin(cur_yaw) * 34.0
		)
		_pose_if_alive(b, PART_HEAD, Vector3(cos(cur_yaw) * 0.75, -1.55, 2.25), 2, 0, 16.0)
		_update_deathray_pose(vfx, "nihilus_eye_ray", eye_p, target_3d)

		b.step_cd = float(b.step_cd) - dt
		if float(b.step_cd) <= 0.0:
			b.step_cd = 0.32
			var flank_dmg: int = b.scale_damage(24)
			if b.is_part_alive(PART_CLAW_L):
				var cl_p: Vector3 = b.get_part_world_pos(PART_CLAW_L)
				var v_l: Vector3 = b.aim_vel(cl_p, player_pos, 15.0, 0.85, -0.18)
				b.emit_proj(out, cl_p, v_l, flank_dmg, COL_VIOLET, false, 1.54, {"mode": "straight"}, 3.0)
			if b.is_part_alive(PART_CLAW_R):
				var cr_p: Vector3 = b.get_part_world_pos(PART_CLAW_R)
				var v_r: Vector3 = b.aim_vel(cr_p, player_pos, 15.0, 0.85, 0.18)
				b.emit_proj(out, cr_p, v_r, flank_dmg, COL_VIOLET, false, 1.54, {"mode": "straight"}, 3.0)

		if float(b.state_timer) <= 0.0:
			b.sub_stage = 2

	if int(b.sub_stage) >= 2:
		b.active_deathray_flag = false
		b.expose_core_overheat(3.6)
		var core_p: Vector3 = _live_part_pos(b, PART_CORE)
		_burst(vfx, core_p, COL_CYAN_CHRONO, 18, 7.5)
		_text(vfx, core_p + Vector3(0.0, 2.0, 0.0), "LÕI TÂM NGỰC QUÁ NHIỆT!", COL_CYAN_CHRONO, 1.22)
		_sfx(audio, "magic", 0.05, -2.5)
		_end_skill(b, 1.1)


# ==============================================================================
# SKILL 2: XIỀNG XÍCH TỘI ĐỒ ÁP CHẾ (Multi-Limb Crowd-Control Shackle)
# ==============================================================================

static func _skill_02_shackle_cc(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var anchor: Vector3 = _clamp_arena(player_pos, 3.0)
		b.skill_pts.append(anchor)
		b.skill_floats.append(1.0)
		b.state_timer = 0.36
		b.sub_step = 0
		var cl_p: Vector3 = _live_part_pos(b, PART_CLAW_L)
		_target_if_alive(b, PART_CLAW_L, anchor + Vector3(0.0, 1.1, 0.0), 1, 0, 15.0)
		_pose_if_alive(b, PART_CLAW_R, Vector3(3.2, 2.4, 1.2), 1, 0, 12.0)
		_sigil(vfx, anchor, gy, 3.6, 0.56, COL_SHACKLE, b.scale_damage(32), true, 8.0)
		var lance_kin: Dictionary = {"mode": "accel_lance", "accel": 38.0, "max_speed": 42.0}
		for s_off in [-0.28, -0.14, 0.0, 0.14, 0.28]:
			var vel_l: Vector3 = b.aim_vel(cl_p, player_pos, 15.5, 0.85, s_off)
			b.emit_proj(out, cl_p, vel_l, b.scale_damage(28), COL_SHACKLE, true, 1.62, lance_kin, 2.6)
		_burst(vfx, cl_p, COL_SHACKLE, 14, 7.0)
		_sfx(audio, "swing", 0.04, -2.0)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		_choreo_windup(b, 6)
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 0.76
			b.sub_step = 0

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		_choreo_strike(b, 9 if int(b.sub_step) <= 1 else 11)
		var anc: Vector3 = _pt(b, 0, player_pos)
		if int(b.sub_step) == 0:
			b.sub_step = 1
			b.emit_cc(out, "abyssal_shackle", 2.5, anc, 15.0)
			_ring(vfx, Vector3(anc.x, gy, anc.z), 12.5, COL_SHACKLE, 15.0, true)
			_trauma(vfx, 0.45)
			_sfx(audio, "boss_roar", 0.06, -2.5)
			_pose_if_alive(b, PART_CLAW_R, Vector3(4.8, 3.0, 2.2), 1, 0, 15.0)
		elif int(b.sub_step) == 1 and float(b.state_timer) <= 0.40:
			b.sub_step = 2
			var cr_p: Vector3 = _live_part_pos(b, PART_CLAW_R)
			var cleave_end: Vector3 = _clamp_arena(player_pos + _flat_dir(cr_p, player_pos) * 10.5, 2.5)
			cleave_end.y = maxf(gy + 0.85, player_pos.y + 0.85)
			_target_if_alive(b, PART_CLAW_R, player_pos + Vector3(0.0, 0.95, 0.0), 2, 0, 18.0)
			if vfx != null:
				vfx.spawn_hazard_lane(cr_p, cleave_end, 2.85, 0.58, COL_CRIMSON, b.scale_damage(38))
			_aerial_aoe(b, vfx, player_pos + Vector3(0.0, 1.85, 0.0), gy, 3.8, 0.62, COL_SHACKLE, 34)
			_sfx(audio, "boss_explode", 0.05, -2.5)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.90)


# ==============================================================================
# SKILL 3: SONG TRẢO NGHIỀN NÁT ĐẠI ĐỊA (Phase 1)
# ==============================================================================

static func _skill_03_twin_claw_crush(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var crush_p: Vector3 = _clamp_arena(player_pos, 3.5)
		var fdir: Vector3 = _flat_dir(b.pos3, crush_p)
		var perp: Vector3 = _perp_xz(fdir)
		b.skill_pts.append(crush_p)
		b.skill_pts.append(perp)
		b.skill_floats.append(1.0)
		b.state_timer = 0.38
		var tgt_y: float = maxf(gy + 1.5, player_pos.y + 1.1)
		_target_if_alive(b, PART_CLAW_L, crush_p - perp * 10.5 + Vector3(0.0, tgt_y - crush_p.y, 0.0), 1, 0, 15.0)
		_target_if_alive(b, PART_CLAW_R, crush_p + perp * 10.5 + Vector3(0.0, tgt_y - crush_p.y, 0.0), 1, 0, 15.0)
		_sigil(vfx, crush_p, gy, 5.4, 0.52, COL_CRIMSON, 0, false, 6.0)
		_sfx(audio, "boss_roar", 0.06, -3.0)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) > 0.16:
			_aerial_reposition(b, player_pos, dt, 1.0, 10.5, 22.0, vfx)
		else:
			_choreo_windup(b, 7)
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 0.48
			_choreo_strike(b, 11)
			var cp: Vector3 = _pt(b, 0, player_pos)
			var slam_c := Vector3(cp.x, maxf(gy + 1.15, player_pos.y + 0.85), cp.z)
			_target_if_alive(b, PART_CLAW_L, slam_c, 2, 0, 22.0)
			_target_if_alive(b, PART_CLAW_R, slam_c, 2, 0, 22.0)
			b.emit_slam_3d(out, slam_c, 6.2, b.scale_damage(42), true, 5.4)
			_ring(vfx, Vector3(cp.x, gy, cp.z), 13.5, COL_CRIMSON, 14.5, false)
			for i in range(4):
				var ang: float = float(i) * (TAU / 4.0) + 0.4
				var pil_p: Vector3 = cp + Vector3(cos(ang) * 4.2, 0.0, sin(ang) * 4.2)
				_sigil(vfx, pil_p, gy, 2.5, 0.66, COL_VIOLET, b.scale_damage(32), true, 10.0)
			_burst(vfx, slam_c, COL_CRIMSON, 20, 8.5)
			_trauma(vfx, 0.65)
			_sfx(audio, "boss_explode", 0.04, -2.0)

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		_choreo_strike(b, 11)
		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.85)


# ==============================================================================
# SKILL 4: MƯA LỆ THIÊN NHÃN HƯ KHÔNG (Phase 1)
# ==============================================================================

static func _skill_04_eye_tear_rain(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.32
		b.sub_step = 4
		b.step_cd = 0.02
		var eye_p: Vector3 = _live_part_pos(b, PART_HEAD)
		_pose_if_alive(b, PART_HEAD, Vector3(0.0, 1.85, 0.35), 1, 0, 13.0)
		_burst(vfx, eye_p, COL_VIOLET, 16, 7.2)
		_sfx(audio, "magic", 0.05, -2.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.28
			b.step_cd = 0.01

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		b.step_cd = float(b.step_cd) - dt
		if int(b.sub_step) > 0 and float(b.step_cd) <= 0.0:
			b.sub_step = int(b.sub_step) - 1
			b.step_cd = 0.30
			var sky_y: float = maxf(gy + 8.5, player_pos.y + 8.5)
			var rain_kin: Dictionary = {
				"mode": "rain_plunge",
				"grav": 32.0,
				"splash_count": 6,
				"splash_speed": 16.5,
			}
			for k in range(6):
				var ang: float = float(k) * (TAU / 6.0) + float(b.sub_step) * 0.52
				var rad: float = 0.4 if k == 0 else randf_range(2.2, 6.8)
				var drop_xz: Vector3 = _clamp_arena(player_pos + Vector3(cos(ang) * rad, 0.0, sin(ang) * rad), 3.0)
				var spawn_p := Vector3(drop_xz.x, sky_y, drop_xz.z)
				var vel_d := Vector3(randf_range(-1.8, 1.8), -9.0, randf_range(-1.8, 1.8))
				b.emit_proj(out, spawn_p, vel_d, b.scale_damage(28), COL_CRIMSON if k % 2 == 0 else COL_VIOLET, false, 1.60, rain_kin, 2.8)
				if k < 2:
					_sigil(vfx, drop_xz, gy, 2.35, 0.64, COL_VIOLET, b.scale_damage(26), true, 6.2)
			_sfx(audio, "magic", 0.08, -3.5)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.82)


# ==============================================================================
# SKILL 5: LƯỠI HÁI RẠCH TOẠC KHÔNG GIAN (Phase 1)
# ==============================================================================

static func _skill_05_reaper_rift(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var cr_p: Vector3 = _live_part_pos(b, PART_CLAW_R)
		var fdir: Vector3 = _flat_dir(cr_p, player_pos)
		var perp: Vector3 = _perp_xz(fdir)
		b.skill_pts.append(player_pos)
		b.skill_pts.append(fdir)
		b.skill_pts.append(perp)
		b.skill_floats.append(1.0)
		b.state_timer = 0.34
		_pose_if_alive(b, PART_CLAW_R, Vector3(6.2, 2.2, -1.6), 1, 0, 14.0)
		if vfx != null:
			for i in [-1, 0, 1]:
				var to_w: Vector3 = _clamp_arena(player_pos + fdir * 11.5 + perp * (float(i) * 4.4), 2.5)
				to_w.y = maxf(gy + 0.85, player_pos.y + 0.85 + float(i) * 1.1)
				vfx.spawn_hazard_lane(cr_p, to_w, 1.65, 0.34, COL_VIOLET, 0)
		_sfx(audio, "swing", 0.05, -2.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) > 0.12:
			_aerial_reposition(b, player_pos, dt, -1.0, 11.5, 24.0, vfx)
		else:
			_choreo_windup(b, 7)
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 0.78
			_choreo_strike(b, 9)
			var cr_p: Vector3 = _live_part_pos(b, PART_CLAW_R)
			var tgt_p: Vector3 = _pt(b, 0, player_pos)
			var fdir: Vector3 = _pt(b, 1, _flat_dir(cr_p, player_pos))
			var perp: Vector3 = _pt(b, 2, _perp_xz(fdir))
			_target_if_alive(b, PART_CLAW_R, tgt_p + Vector3(0.0, 1.0, 0.0), 2, 0, 19.0)
			if vfx != null:
				for i in [-1, 0, 1]:
					var to_l: Vector3 = _clamp_arena(tgt_p + fdir * 12.5 + perp * (float(i) * 4.4), 2.5)
					to_l.y = maxf(gy + 0.85, tgt_p.y + 0.85 + float(i) * 1.1)
					vfx.spawn_hazard_lane(cr_p, to_l, 2.5, 0.62, COL_CRIMSON, b.scale_damage(32))
			var boom_kin: Dictionary = {
				"mode": "boomerang",
				"out_time": 0.45,
				"hover_time": 0.08,
				"return_pos": cr_p,
				"return_speed": 31.0,
			}
			for j in range(7):
				var sp_ang: float = (float(j) - 3.0) * 0.22
				var vel_b: Vector3 = b.aim_vel(cr_p, player_pos, 19.5, 0.85, sp_ang)
				b.emit_proj(out, cr_p, vel_b, b.scale_damage(30), COL_CRIMSON, true, 1.76, boom_kin, 2.6)
			_burst(vfx, cr_p, COL_CRIMSON, 16, 7.5)
			_trauma(vfx, 0.42)
			_sfx(audio, "boss_roar", 0.06, -3.0)

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		_choreo_strike(b, 9)
		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.80)


# ==============================================================================
# SKILL 6: LƯ HƯƠNG ÁC MỘNG ĐẢO ĐIÊN (Phase 1)
# ==============================================================================

static func _skill_06_nightmare_censer(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.34
		b.sub_step = 4
		b.step_cd = 0.02
		var cl_p: Vector3 = _live_part_pos(b, PART_CENSER_L)
		_pose_if_alive(b, PART_CENSER_L, Vector3(-2.4, -0.5, 4.8), 1, 0, 13.0)
		_burst(vfx, cl_p, COL_SOUL_TEAL, 14, 6.2)
		_sfx(audio, "magic", 0.05, -3.0)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.18
			b.step_cd = 0.01

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		b.step_cd = float(b.step_cd) - dt
		var censer_p: Vector3 = _live_part_pos(b, PART_CENSER_L)
		if int(b.sub_step) > 0 and float(b.step_cd) <= 0.0:
			b.sub_step = int(b.sub_step) - 1
			b.step_cd = 0.28
			for k in range(5):
				var sp: float = (float(k) - 2.0) * 0.24
				var w_kin: Dictionary = {
					"mode": "sine_slither",
					"freq": 10.8,
					"amp": 1.75,
					"phase": float(k) * 0.9 + float(b.sub_step) * 0.6,
					"vertical": (k % 2 == 1),
				}
				var vel_w: Vector3 = b.aim_vel(censer_p, player_pos, 15.5, 0.85, sp)
				b.emit_proj(out, censer_p, vel_w, b.scale_damage(26), COL_SOUL_TEAL, false, 1.58, w_kin, 3.0)
			if int(b.sub_step) == 3 or int(b.sub_step) == 2:
				_aerial_aoe(b, vfx, player_pos + Vector3(0.0, 1.9, 0.0), gy, 3.8, 0.70, COL_SOUL_TEAL, 32)
			elif int(b.sub_step) == 1:
				b.emit_cc(out, "nightmare_fear", 2.4, censer_p, 13.5)
				_ring(vfx, Vector3(censer_p.x, gy, censer_p.z), 13.5, COL_SOUL_TEAL, 15.0, true)
				_sfx(audio, "boss_roar", 0.08, -3.0)
			else:
				_sfx(audio, "magic", 0.06, -3.0)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.82)


# ==============================================================================
# SKILL 7: VÒNG XOÁY BÁNH RĂNG TẬN THẾ (Phase 1)
# ==============================================================================

static func _skill_07_astrolabe_spiral(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.32
		b.sub_step = 3
		b.step_cd = 0.02
		var cr_p: Vector3 = _live_part_pos(b, PART_CENSER_R)
		_pose_if_alive(b, PART_CENSER_R, Vector3(2.8, 2.6, 3.2), 1, 0, 13.0)
		_ring(vfx, Vector3(cr_p.x, gy, cr_p.z), 8.0, COL_GOLD_SIGIL, 12.0, true)
		_sfx(audio, "magic", 0.04, -2.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.08
			b.step_cd = 0.01

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		b.step_cd = float(b.step_cd) - dt
		var censer_r: Vector3 = _live_part_pos(b, PART_CENSER_R)
		if int(b.sub_step) > 0 and float(b.step_cd) <= 0.0:
			b.sub_step = int(b.sub_step) - 1
			b.step_cd = 0.34
			var dir_sgn: float = 1.0 if int(b.sub_step) % 2 == 0 else -1.0
			for i in range(10):
				var ang: float = float(i) * (TAU / 10.0) + (0.31 if dir_sgn < 0.0 else 0.0)
				var sp_kin: Dictionary = {
					"mode": "spiral_expand",
					"center": censer_r,
					"angle": ang,
					"radius": 1.6,
					"ang_vel": 4.6 * dir_sgn,
					"rad_vel": 5.6,
					"base_y": censer_r.y,
					"climb_vel": 2.6,
					"y_osc": 0.42,
				}
				var vel_s := Vector3(cos(ang) * 14.5, 2.6, sin(ang) * 14.5)
				b.emit_proj(out, censer_r + Vector3(cos(ang) * 1.5, 0.0, sin(ang) * 1.5), vel_s, b.scale_damage(28), COL_GOLD_SIGIL, true, 1.68, sp_kin, 3.2)
			var fly_y: float = maxf(gy + 3.6, player_pos.y + 0.4)
			var side_o: float = 3.2 if int(b.sub_step) % 2 == 0 else -3.2
			_aerial_aoe(b, vfx, Vector3(player_pos.x + side_o, fly_y, player_pos.z), gy, 3.5, 0.72, COL_GOLD_SIGIL, 30)
			_sfx(audio, "swing", 0.05, -2.5)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.85)


# ==============================================================================
# SKILL 8: GÔNG CÙM TRỌNG TRƯỜNG ĐÈ BẸP (Phase 2)
# ==============================================================================

static func _skill_08_gravity_crush(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var g_center: Vector3 = _clamp_arena(Vector3(player_pos.x, gy, player_pos.z), 3.5)
		b.skill_pts.append(g_center)
		b.skill_floats.append(1.0)
		b.state_timer = 0.36
		b.sub_step = 0
		b.step_cd = 0.04
		_pose_if_alive(b, PART_CENSER_R, Vector3(2.2, 3.0, 1.8), 1, 0, 13.5)
		_pose_if_alive(b, PART_HEAD, Vector3(0.0, 1.4, 1.3), 1, 0, 13.0)
		_sigil(vfx, g_center, gy, 5.4, 0.52, COL_VIOLET, 0, false, 6.0)
		_sfx(audio, "boss_roar", 0.04, -2.0)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.12
			b.sub_step = 0
			b.step_cd = 0.02
			var gc: Vector3 = _pt(b, 0, player_pos)
			b.emit_cc(out, "gravity_crush", 2.6, b.pos3, 24.0)
			for idx_r in range(3):
				_ring(vfx, gc, 10.0 + float(idx_r) * 5.2, COL_VIOLET if idx_r % 2 == 0 else COL_CRIMSON, 12.0 + float(idx_r) * 2.5, idx_r == 1)
				var ang: float = float(idx_r) * (TAU / 3.0)
				_sigil(vfx, gc + Vector3(cos(ang) * 4.6, 0.0, sin(ang) * 4.6), gy, 2.7, 0.68, COL_VIOLET, b.scale_damage(32), true, 9.8)
			_trauma(vfx, 0.60)
			_sfx(audio, "boss_explode", 0.03, -2.0)

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		b.emit_pull_push_3d(out, Vector3(player_pos.x, 0.0, player_pos.z), 22.0, 18.5, 1.35)
		b.step_cd = float(b.step_cd) - dt
		if float(b.step_cd) <= 0.0:
			b.step_cd = 0.30
			var cr_p: Vector3 = _live_part_pos(b, PART_CENSER_R)
			var bounce_kin: Dictionary = {"mode": "gravity_bounce", "grav": 34.0, "bounces": 2, "restitution": 0.80}
			for j in [-0.30, -0.15, 0.0, 0.15, 0.30]:
				var vel_g: Vector3 = b.aim_vel(cr_p, player_pos, 16.5, 1.8, j)
				b.emit_proj(out, cr_p, vel_g, b.scale_damage(28), COL_VIOLET, false, 1.66, bounce_kin, 3.0)
		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.85)


# ==============================================================================
# SKILL 9: LỒNG GIAM NGƯNG ĐỌNG THỜI KHÔNG (Phase 2)
# ==============================================================================

static func _skill_09_chrono_cage(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var trap_c: Vector3 = _clamp_arena(player_pos, 4.0)
		b.skill_pts.append(trap_c)
		b.skill_floats.append(1.0)
		b.state_timer = 0.34
		_pose_if_alive(b, PART_CENSER_R, Vector3(3.2, 2.4, 2.6), 1, 0, 14.0)
		_burst(vfx, trap_c + Vector3(0.0, 1.0, 0.0), COL_CYAN_CHRONO, 18, 7.5)
		_sfx(audio, "magic", 0.03, -2.0)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 0.96
			var tc: Vector3 = _pt(b, 0, player_pos)
			b.emit_cc(out, "chrono_stasis", 1.45, tc, 18.0)
			_sigil(vfx, tc, gy, 3.2, 0.85, COL_CYAN_CHRONO, b.scale_damage(30), true, 8.5)
			var snipe_kin: Dictionary = {
				"mode": "halt_and_snipe",
				"halt_at": 0.18,
				"fire_at": 0.48,
				"snipe_speed": 36.0,
			}
			var aim_tgt: Vector3 = player_pos + Vector3(0.0, 0.85, 0.0)
			for k in range(8):
				var ang: float = float(k) * (TAU / 8.0)
				var sp_y: float = maxf(gy + 1.0, player_pos.y + (0.65 if k % 2 == 0 else 2.45))
				var spear_p: Vector3 = _clamp_arena(Vector3(tc.x + cos(ang) * 7.8, sp_y, tc.z + sin(ang) * 7.8), 2.5)
				var in_dir: Vector3 = (aim_tgt - spear_p).normalized() * 9.5
				b.emit_proj(out, spear_p, in_dir, b.scale_damage(32), COL_CYAN_CHRONO, true, 1.66, snipe_kin, 2.8)
			_ring(vfx, Vector3(tc.x, gy, tc.z), 9.5, COL_CYAN_CHRONO, 12.0, true)
			_sfx(audio, "magic", 0.05, -2.5)

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.88)


# ==============================================================================
# SKILL 10: BÀN TAY HỐ ĐEN NUỐT CHỬNG (Phase 2)
# ==============================================================================

static func _skill_10_blackhole_claw(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var vortex_c := Vector3(b.pos3.x, maxf(gy + 2.2, player_pos.y + 0.65), b.pos3.z)
		b.skill_pts.append(vortex_c)
		b.skill_floats.append(1.0)
		b.state_timer = 0.32
		b.step_cd = 0.02
		b.sub_step = 0
		_target_if_alive(b, PART_CLAW_L, vortex_c, 2, 0, 14.5)
		_pose_if_alive(b, PART_CLAW_R, Vector3(4.8, 3.4, 1.6), 1, 0, 12.5)
		_ring(vfx, Vector3(vortex_c.x, gy, vortex_c.z), 12.0, COL_VIOLET, 13.0, true)
		_sfx(audio, "boss_roar", 0.05, -2.5)

	var vc: Vector3 = _pt(b, 0, b.pos3 + Vector3(0.0, 2.2, 0.0))
	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) > 0.14:
			_aerial_reposition(b, player_pos, dt, 1.0, 11.0, 22.0, vfx)
		else:
			_choreo_windup(b, 7)
		_target_if_alive(b, PART_CLAW_L, vc, 2, 0, 14.5)
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.35
			b.step_cd = 0.02

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		_choreo_strike(b, 10 if int(b.sub_step) % 2 == 0 else 11)
		_target_if_alive(b, PART_CLAW_L, vc, 2, 0, 14.5)
		b.emit_pull_push_3d(out, vc, 22.0, 13.5, 0.85)
		b.step_cd = float(b.step_cd) - dt
		if float(b.step_cd) <= 0.0:
			b.step_cd = 0.28
			b.sub_step = int(b.sub_step) + 1
			var cr_p: Vector3 = _live_part_pos(b, PART_CLAW_R)
			var sgn: float = 1.0 if int(b.sub_step) % 2 == 1 else -1.0
			_target_if_alive(b, PART_CLAW_R, player_pos + Vector3(sgn * 2.4, 1.2, 0.0), 2, 0, 17.5)
			for k in range(2):
				var a0: float = float(b.sub_step) * 0.8 + float(k) * PI
				var pen_kin: Dictionary = {
					"mode": "pendulum_arc",
					"pivot": vc,
					"a0": a0,
					"a1": a0 + sgn * PI * 1.45,
					"radius": 6.4,
					"dur": 0.50,
					"base_y": maxf(gy + 0.65, vc.y - 0.9),
					"y1": maxf(gy + 1.2, player_pos.y + 1.9),
				}
				var start_p := Vector3(vc.x + cos(a0) * 6.4, vc.y, vc.z + sin(a0) * 6.4)
				b.emit_proj(out, start_p, (player_pos - cr_p).normalized() * 19.0, b.scale_damage(30), COL_CRIMSON if k == 0 else COL_VIOLET, true, 1.78, pen_kin, 0.95)
			_sfx(audio, "swing", 0.06, -3.0)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.85)


# ==============================================================================
# SKILL 11: THẬP TỰ QUANG LƯỚI PHÁN QUYẾT (Phase 2)
# ==============================================================================

static func _skill_11_judgment_lattice(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var lat_c: Vector3 = _clamp_arena(player_pos, 6.0)
		b.skill_pts.append(lat_c)
		b.skill_floats.append(11.5)
		b.state_timer = 0.40
		b.sub_step = 0
		_pose_lattice_limbs(b, lat_c, 11.5, gy, player_pos, 1)
		_emit_lattice_lanes(b, lat_c, 11.5, gy, player_pos, vfx, 0.40, 0)
		_sfx(audio, "magic", 0.04, -2.5)

	var lc: Vector3 = _pt(b, 0, player_pos)
	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		_pose_lattice_limbs(b, lc, 11.5, gy, player_pos, 1)
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 0.98
			b.sub_step = 0

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		var u: float = clampf(1.0 - (float(b.state_timer) / 0.98), 0.0, 1.0)
		var rad_cur: float = lerpf(11.5, 5.0, u)
		_pose_lattice_limbs(b, lc, rad_cur, gy, player_pos, 2)
		if int(b.sub_step) == 0:
			b.sub_step = 1
			_emit_lattice_lanes(b, lc, rad_cur, gy, player_pos, vfx, 0.56, b.scale_damage(34))
			_aerial_aoe(b, vfx, player_pos + Vector3(-3.6, 2.1, 0.0), gy, 3.4, 0.72, COL_CRIMSON, 34)
			_aerial_aoe(b, vfx, player_pos + Vector3(3.6, 2.1, 0.0), gy, 3.4, 0.72, COL_VIOLET, 34)
			_sfx(audio, "boss_explode", 0.05, -2.5)
		elif int(b.sub_step) == 1 and float(b.state_timer) <= 0.48:
			b.sub_step = 2
			_emit_lattice_lanes(b, lc, rad_cur, gy, player_pos, vfx, 0.56, b.scale_damage(36))
			b.emit_radial_3d(out, lc + Vector3(0.0, 2.0, 0.0), player_pos, 12, 16.0, b.scale_damage(28), COL_CRIMSON, 0.25, false, 1.54, "straight")
			_sfx(audio, "magic", 0.05, -2.5)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.90)


static func _pose_lattice_limbs(b: Variant, lc: Vector3, rad: float, gy: float, player_pos: Vector3, row: int) -> void:
	var hi_y: float = maxf(gy + 3.8, player_pos.y + 0.8)
	_target_if_alive(b, PART_CLAW_L, _clamp_arena(lc + Vector3(-rad, gy + 1.0 - lc.y, -rad), 2.5), row, 0, 11.0)
	_target_if_alive(b, PART_CLAW_R, _clamp_arena(lc + Vector3(rad, gy + 1.0 - lc.y, rad), 2.5), row, 0, 11.0)
	_target_if_alive(b, PART_CENSER_L, _clamp_arena(lc + Vector3(-rad, hi_y - lc.y, rad), 2.5), row, 0, 11.0)
	_target_if_alive(b, PART_CENSER_R, _clamp_arena(lc + Vector3(rad, hi_y - lc.y, -rad), 2.5), row, 0, 11.0)


static func _emit_lattice_lanes(
	_b: Variant,
	lc: Vector3,
	rad: float,
	gy: float,
	player_pos: Vector3,
	vfx: VfxManager,
	dur: float,
	dmg: int
) -> void:
	if vfx == null:
		return
	var hi_y: float = maxf(3.8, player_pos.y + 0.8)
	var g_y: float = gy + 0.55
	var p1: Vector3 = _clamp_arena(Vector3(lc.x - rad, g_y, lc.z - rad), 2.2)
	var p2: Vector3 = _clamp_arena(Vector3(lc.x + rad, g_y, lc.z + rad), 2.2)
	var p3: Vector3 = _clamp_arena(Vector3(lc.x - rad, g_y, lc.z + rad), 2.2)
	var p4: Vector3 = _clamp_arena(Vector3(lc.x + rad, g_y, lc.z - rad), 2.2)
	var a1: Vector3 = Vector3(p1.x, hi_y, p1.z)
	var a2: Vector3 = Vector3(p2.x, hi_y, p2.z)
	var a3: Vector3 = Vector3(p3.x, hi_y, p3.z)
	var a4: Vector3 = Vector3(p4.x, hi_y, p4.z)
	vfx.spawn_hazard_lane(p1, p2, 1.65, dur, COL_CRIMSON, dmg)
	vfx.spawn_hazard_lane(p3, p4, 1.65, dur, COL_CRIMSON, dmg)
	vfx.spawn_hazard_lane(a1, a2, 1.65, dur, COL_VIOLET, dmg)
	vfx.spawn_hazard_lane(a3, a4, 1.65, dur, COL_VIOLET, dmg)
	vfx.spawn_hazard_lane(p1, a2, 1.50, dur, COL_GOLD_SIGIL, dmg)
	vfx.spawn_hazard_lane(p3, a4, 1.50, dur, COL_GOLD_SIGIL, dmg)


# ==============================================================================
# SKILL 12: ĐÀN VỆ TINH NHẬT THỰC TRUY SÁT (Phase 2)
# ==============================================================================

static func _skill_12_eclipse_satellites(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.32
		b.sub_step = 3
		b.step_cd = 0.02
		_pose_if_alive(b, PART_HEAD, Vector3(0.0, 1.8, 1.2), 1, 0, 13.5)
		_pose_if_alive(b, PART_CENSER_L, Vector3(-2.4, 2.0, 1.8), 1, 0, 13.5)
		_pose_if_alive(b, PART_CENSER_R, Vector3(2.4, 2.0, 1.8), 1, 0, 13.5)
		_burst(vfx, _live_part_pos(b, PART_HEAD), COL_CRIMSON, 14, 6.5)
		_sfx(audio, "magic", 0.05, -2.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.08
			b.step_cd = 0.01

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		b.step_cd = float(b.step_cd) - dt
		if int(b.sub_step) > 0 and float(b.step_cd) <= 0.0:
			b.sub_step = int(b.sub_step) - 1
			b.step_cd = 0.34
			var split_kin: Dictionary = {
				"mode": "split_cluster",
				"grav": 5.5,
				"split_at": 0.36,
				"count": 7,
				"child_speed": 20.5,
				"spherical_3d": true,
				"child_kin": {
					"mode": "homing",
					"delay": 0.06,
					"homing_dur": 1.65,
					"turn_rate": 5.0,
					"target_y": 0.85,
					"spherical_3d": true,
				},
			}
			var origins: Array[Vector3] = [
				_live_part_pos(b, PART_HEAD),
				_live_part_pos(b, PART_CENSER_L),
				_live_part_pos(b, PART_CENSER_R),
			]
			for idx_o in range(origins.size()):
				var orig: Vector3 = origins[idx_o]
				var vel_s: Vector3 = b.aim_vel(orig, player_pos + Vector3(0.0, 2.2, 0.0), 14.0, 1.2, (float(idx_o) - 1.0) * 0.22)
				b.emit_proj(out, orig, vel_s, b.scale_damage(32), COL_CRIMSON if idx_o == 0 else COL_VIOLET, false, 1.95, split_kin, 2.3)
			_sfx(audio, "swing", 0.06, -3.0)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.85)


# ==============================================================================
# SKILL 13: SONG TỬ QUANG CẮT ĐÔI BẦU TRỜI (Phase 3 Twin Scissor Deathrays)
# ==============================================================================

static func _skill_13_twin_scissor_rays(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	_out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	var orig_a: Vector3 = _live_part_pos(b, PART_HEAD)
	var orig_b: Vector3 = _live_part_pos(b, PART_CENSER_R, PART_CLAW_R)

	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var center_yaw: float = atan2(player_pos.z - b.pos3.z, player_pos.x - b.pos3.x)
		var start_off: float = deg_to_rad(72.0)
		var end_off: float = deg_to_rad(8.0)
		var aim_y: float = maxf(gy + 0.65, player_pos.y + 0.75)
		var ta: Vector3 = orig_a + Vector3(cos(center_yaw - start_off) * 34.0, clampf(aim_y - orig_a.y, -14.0, 14.0), sin(center_yaw - start_off) * 34.0)
		var tb: Vector3 = orig_b + Vector3(cos(center_yaw + start_off) * 34.0, clampf(aim_y - orig_b.y, -14.0, 14.0), sin(center_yaw + start_off) * 34.0)
		b.skill_pts.append(ta)
		b.skill_pts.append(tb)
		b.skill_floats.append(center_yaw)
		b.skill_floats.append(start_off)
		b.skill_floats.append(end_off)
		b.skill_floats.append(aim_y)
		b.state_timer = 0.52
		b.active_deathray_flag = true
		_pose_if_alive(b, PART_HEAD, Vector3(-0.9, -1.0, 2.0), 1, 0, 14.0)
		_pose_if_alive(b, PART_CENSER_R, Vector3(2.4, -0.6, 2.4), 1, 0, 14.0)
		_spawn_deathray(vfx, "nihilus_scissor_l", orig_a, ta, 3.2, 1.38, 0.52, COL_CRIMSON, COL_CORE_WHITE, b.scale_damage(48))
		_spawn_deathray(vfx, "nihilus_scissor_r", orig_b, tb, 3.2, 1.38, 0.52, COL_VIOLET, COL_CORE_WHITE, b.scale_damage(48))
		_trauma(vfx, 0.52)
		_text(vfx, orig_a + Vector3(0.0, 3.6, 0.0), "SONG TỬ QUANG CẮT ĐÔI BẦU TRỜI!", COL_CRIMSON, 1.3)
		_sfx(audio, "boss_roar", 0.03, -1.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) > 0.24:
			_aerial_reposition(b, player_pos, dt, -1.0, 13.0, 20.5, vfx)
		else:
			_choreo_windup(b, 7)
		_update_deathray_pose(vfx, "nihilus_scissor_l", orig_a, _pt(b, 0, player_pos))
		_update_deathray_pose(vfx, "nihilus_scissor_r", orig_b, _pt(b, 1, player_pos))
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.38
			_choreo_strike(b, 11)
			_sfx(audio, "boss_explode", 0.04, -2.0)

	if int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		var u: float = clampf(1.0 - (float(b.state_timer) / 1.38), 0.0, 1.0)
		_choreo_strike(b, 10 if u < 0.5 else 12)
		var su: float = _smoothstep(u)
		var c_yaw: float = _flt(b, 0, 0.0)
		var s_off: float = _flt(b, 1, deg_to_rad(72.0))
		var e_off: float = _flt(b, 2, deg_to_rad(8.0))
		var cur_off: float = lerpf(s_off, e_off, su)
		var tracked_y: float = lerpf(_flt(b, 3, player_pos.y + 0.75), maxf(gy + 0.55, player_pos.y + 0.75), minf(1.0, dt * 7.8))
		if b.skill_floats.size() >= 4:
			b.skill_floats[3] = tracked_y
		var ta_cur: Vector3 = orig_a + Vector3(cos(c_yaw - cur_off) * 34.0, clampf(tracked_y - orig_a.y, -14.0, 14.0), sin(c_yaw - cur_off) * 34.0)
		var tb_cur: Vector3 = orig_b + Vector3(cos(c_yaw + cur_off) * 34.0, clampf(tracked_y - orig_b.y, -14.0, 14.0), sin(c_yaw + cur_off) * 34.0)
		_pose_if_alive(b, PART_HEAD, Vector3(-0.5, -1.0, 2.2), 2, 0, 11.0)
		_pose_if_alive(b, PART_CENSER_R, Vector3(1.4, -0.6, 2.6), 2, 0, 11.0)
		_update_deathray_pose(vfx, "nihilus_scissor_l", orig_a, ta_cur)
		_update_deathray_pose(vfx, "nihilus_scissor_r", orig_b, tb_cur)
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 2

	if int(b.sub_stage) >= 2:
		b.active_deathray_flag = false
		b.expose_core_overheat(2.8)
		var core_p: Vector3 = _live_part_pos(b, PART_CORE)
		_burst(vfx, core_p, COL_CYAN_CHRONO, 16, 7.0)
		_text(vfx, core_p + Vector3(0.0, 2.0, 0.0), "XUNG NHIỆT LÕI TÂM NGỰC!", COL_CYAN_CHRONO, 1.2)
		_end_skill(b, 1.0)


# ==============================================================================
# SKILL 14: VŨ ĐIỆU NĂM CHI BẤT TỬ (Phase 3 — 5-Beat Multi-Limb Relay)
# ==============================================================================

static func _skill_14_five_organ_relay(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.26
		b.sub_step = 0
		b.step_cd = 0.0
		for pid in [PART_CLAW_L, PART_CLAW_R, PART_CENSER_L, PART_CENSER_R, PART_HEAD]:
			_pose_if_alive(b, pid, Vector3(0.0, 0.8, 0.8), 1, 0, 14.0)
		_sfx(audio, "boss_roar", 0.05, -2.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.32
			b.step_cd = 0.0
			b.sub_step = 0

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		b.step_cd = float(b.step_cd) - dt
		if int(b.sub_step) < 5 and float(b.step_cd) <= 0.0:
			var beat: int = int(b.sub_step)
			b.sub_step = beat + 1
			b.step_cd = 0.24
			match beat:
				0:
					var slam_p: Vector3 = _clamp_arena(player_pos + Vector3(0.0, 0.9, 0.0), 3.0)
					_target_if_alive(b, PART_CLAW_L, slam_p, 2, 0, 20.0)
					b.emit_slam_3d(out, slam_p, 5.4, b.scale_damage(34), true, 4.4)
					_ring(vfx, Vector3(slam_p.x, gy, slam_p.z), 12.5, COL_SHACKLE, 14.0, false)
					_sfx(audio, "boss_explode", 0.05, -2.5)
				1:
					var cr_p: Vector3 = _live_part_pos(b, PART_CLAW_R)
					_target_if_alive(b, PART_CLAW_R, player_pos + Vector3(0.0, 1.1, 0.0), 2, 0, 19.0)
					var boom_kin: Dictionary = {"mode": "boomerang", "out_time": 0.42, "hover_time": 0.08, "return_pos": cr_p, "return_speed": 31.0}
					for k in range(5):
						var vel_b: Vector3 = b.aim_vel(cr_p, player_pos, 20.5, 0.85, (float(k) - 2.0) * 0.24)
						b.emit_proj(out, cr_p, vel_b, b.scale_damage(30), COL_CRIMSON, true, 1.66, boom_kin, 2.5)
					_sfx(audio, "swing", 0.05, -2.5)
				2:
					var cl_p: Vector3 = _live_part_pos(b, PART_CENSER_L)
					_pose_if_alive(b, PART_CENSER_L, Vector3(-3.2, 1.2, 3.2), 2, 0, 16.0)
					b.emit_cc(out, "nightmare_fear", 2.0, cl_p, 14.5)
					b.emit_radial_3d(out, cl_p, player_pos, 10, 16.5, b.scale_damage(28), COL_SOUL_TEAL, 0.15, false, 1.54, "straight")
					_sfx(audio, "magic", 0.05, -2.5)
				3:
					var c_r: Vector3 = _live_part_pos(b, PART_CENSER_R)
					_pose_if_alive(b, PART_CENSER_R, Vector3(3.2, 2.8, 2.6), 2, 0, 16.0)
					for k in range(3):
						var a_p: float = float(k) * (TAU / 3.0) + 0.3
						_sigil(vfx, player_pos + Vector3(cos(a_p) * 3.8, 0.0, sin(a_p) * 3.8), gy, 2.5, 0.64, COL_GOLD_SIGIL, b.scale_damage(34), true, 11.0)
					_burst(vfx, c_r, COL_GOLD_SIGIL, 16, 7.5)
					_sfx(audio, "boss_roar", 0.06, -2.5)
				_:
					var eye_p: Vector3 = _live_part_pos(b, PART_HEAD)
					_pose_if_alive(b, PART_HEAD, Vector3(0.0, -1.2, 2.4), 2, 0, 18.0)
					var snp_kin: Dictionary = {"mode": "accel_lance", "accel": 42.0, "max_speed": 45.0}
					for k in range(7):
						var vel_s: Vector3 = b.aim_vel(eye_p, player_pos, 16.0, 0.85, (float(k) - 3.0) * 0.12)
						b.emit_proj(out, eye_p, vel_s, b.scale_damage(32), COL_CRIMSON, true, 1.78, snp_kin, 2.4)
					_trauma(vfx, 0.45)
					_sfx(audio, "magic", 0.04, -2.0)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.90)


# ==============================================================================
# SKILL 15: BÃO MƯA SAO BĂNG HỦY DIỆT (Phase 3)
# ==============================================================================

static func _skill_15_comet_storm(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.32
		b.sub_step = 5
		b.step_cd = 0.02
		_pose_if_alive(b, PART_HEAD, Vector3(0.0, 2.6, 0.4), 1, 0, 13.5)
		_pose_if_alive(b, PART_CENSER_L, Vector3(-2.6, 3.0, 0.8), 1, 0, 13.5)
		_pose_if_alive(b, PART_CENSER_R, Vector3(2.6, 3.0, 0.8), 1, 0, 13.5)
		_burst(vfx, _live_part_pos(b, PART_HEAD), COL_DARK_GOLD, 16, 7.5)
		_sfx(audio, "magic", 0.04, -2.0)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.38
			b.step_cd = 0.01

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		b.step_cd = float(b.step_cd) - dt
		if int(b.sub_step) > 0 and float(b.step_cd) <= 0.0:
			b.sub_step = int(b.sub_step) - 1
			b.step_cd = 0.26
			var sky_h: float = maxf(gy + 12.5, player_pos.y + 7.5)
			var comet_kin: Dictionary = {"mode": "accel_lance", "accel": 40.0, "max_speed": 44.0}
			for k in range(6):
				var off_xz := Vector3(randf_range(-8.5, 8.5), 0.0, randf_range(-8.5, 8.5))
				var spawn_p: Vector3 = _clamp_arena(Vector3(player_pos.x + off_xz.x, sky_h, player_pos.z + off_xz.z), 3.0)
				spawn_p.y = sky_h
				var aim_spot: Vector3 = _clamp_arena(player_pos + Vector3(randf_range(-2.6, 2.6), 0.0, randf_range(-2.6, 2.6)), 2.5)
				var vel_c: Vector3 = b.aim_vel(spawn_p, aim_spot, 15.5, 0.65)
				b.emit_proj(out, spawn_p, vel_c, b.scale_damage(32), COL_DARK_GOLD if k % 2 == 0 else COL_CRIMSON, true, 1.76, comet_kin, 2.4)
			if int(b.sub_step) == 4:
				_aerial_aoe(b, vfx, player_pos + Vector3(0.0, 2.4, 0.0), gy, 3.6, 0.72, COL_CRIMSON, 34)
			elif int(b.sub_step) == 1:
				_aerial_aoe(b, vfx, player_pos + Vector3(-4.0, 3.0, 2.0), gy, 3.4, 0.72, COL_DARK_GOLD, 34)
				_aerial_aoe(b, vfx, player_pos + Vector3(4.0, 3.0, -2.0), gy, 3.4, 0.72, COL_DARK_GOLD, 34)
			_sfx(audio, "swing", 0.07, -3.0)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.85)


# ==============================================================================
# SKILL 16: MÊ CUNG XIỀNG XÍCH HƯ VÔ (Phase 3)
# ==============================================================================

static func _skill_16_shackle_labyrinth(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var maze_c: Vector3 = _clamp_arena(player_pos, 8.2)
		b.skill_pts.append(maze_c)
		b.skill_floats.append(1.0)
		b.state_timer = 0.36
		b.sub_step = 0
		_pose_if_alive(b, PART_CLAW_L, Vector3(-3.4, -0.8, 3.4), 1, 0, 14.0)
		_pose_if_alive(b, PART_CENSER_L, Vector3(-2.4, 2.2, 2.2), 1, 0, 13.5)
		for k in range(5):
			var ang: float = float(k) * (TAU / 5.0)
			var ob_p: Vector3 = _clamp_arena(maze_c + Vector3(cos(ang) * 7.2, 0.0, sin(ang) * 7.2), 2.5)
			_sigil(vfx, ob_p, gy, 2.0, 0.50, COL_SHACKLE, 0, false, 6.0)
		_sfx(audio, "magic", 0.05, -2.5)

	var mc: Vector3 = _pt(b, 0, player_pos)
	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.22
			b.sub_step = 0
			var ob_pts: Array[Vector3] = []
			var ob_y: float = maxf(gy + 1.0, player_pos.y + 0.65)
			var mine_kin: Dictionary = {
				"mode": "lingering_mine",
				"rise_speed": 0.32,
				"burst_count": 8,
				"burst_speed": 19.5,
			}
			for k in range(5):
				var ang: float = float(k) * (TAU / 5.0)
				var p_ob: Vector3 = _clamp_arena(Vector3(mc.x + cos(ang) * 7.2, ob_y, mc.z + sin(ang) * 7.2), 2.5)
				p_ob.y = ob_y
				ob_pts.append(p_ob)
				b.emit_proj(out, p_ob, Vector3(0.0, 0.1, 0.0), b.scale_damage(30), COL_SHACKLE, false, 2.05, mine_kin, 1.45)
			if vfx != null:
				for k in range(5):
					var p_a: Vector3 = ob_pts[k]
					var p_b: Vector3 = ob_pts[(k + 1) % 5]
					var p_c: Vector3 = ob_pts[(k + 2) % 5]
					vfx.spawn_hazard_lane(p_a, p_b, 1.45, 1.05, COL_SHACKLE, b.scale_damage(32))
					if k < 2:
						vfx.spawn_hazard_lane(p_a, p_c, 1.45, 1.05, COL_VIOLET, b.scale_damage(32))
			_sfx(audio, "boss_explode", 0.05, -2.5)

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		if int(b.sub_step) == 0 and float(b.state_timer) <= 0.62:
			b.sub_step = 1
			b.emit_cc(out, "abyssal_shackle", 2.0, mc, 8.8)
			_ring(vfx, Vector3(mc.x, gy, mc.z), 9.0, COL_SHACKLE, 14.0, true)
			_sfx(audio, "boss_roar", 0.06, -3.0)
		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.88)


# ==============================================================================
# SKILL 17: TIẾNG THÉT VỠ VỤN LINH HỒN (Phase 3)
# ==============================================================================

static func _skill_17_soul_shatter_scream(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.32
		for pid in [PART_HEAD, PART_CLAW_L, PART_CLAW_R, PART_CENSER_L, PART_CENSER_R, PART_CORE]:
			_pose_if_alive(b, pid, Vector3(0.0, -0.8, -0.6), 1, 0, 14.5)
		_trauma(vfx, 0.45)
		_sfx(audio, "boss_roar", 0.03, -1.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.02
			for pid in [PART_HEAD, PART_CLAW_L, PART_CLAW_R, PART_CENSER_L, PART_CENSER_R, PART_CORE]:
				_pose_if_alive(b, pid, Vector3(0.0, 1.0, 2.2), 2, 0, 18.0)
			var scream_c: Vector3 = _live_part_pos(b, PART_CORE)
			b.emit_pull_push_3d(out, b.pos3 + Vector3(0.0, 1.5, 0.0), 22.0, -14.0, 0.5)
			_ring(vfx, Vector3(b.pos3.x, gy, b.pos3.z), 18.0, COL_SOUL_TEAL, 17.5, false)
			_burst(vfx, scream_c, COL_SOUL_TEAL, 24, 9.0)
			var alt_tiers: Array[float] = [gy + 1.15, gy + 3.25, maxf(gy + 5.35, player_pos.y + 1.1)]
			var freeze_kin: Dictionary = {
				"mode": "time_freeze_resume",
				"freeze_at": 0.15,
				"freeze_dur": 0.36,
				"resume_mult": 2.90,
			}
			for i in range(20):
				var ang: float = float(i) * (TAU / 20.0)
				var sp_y: float = alt_tiers[i % 3]
				var sp_pos: Vector3 = _clamp_arena(Vector3(b.pos3.x + cos(ang) * 5.8, sp_y, b.pos3.z + sin(ang) * 5.8), 2.5)
				sp_pos.y = sp_y
				var vel_f: Vector3 = b.aim_vel(sp_pos, player_pos, 12.0, 0.85)
				b.emit_proj(out, sp_pos, vel_f, b.scale_damage(32), COL_SOUL_TEAL if i % 2 == 0 else COL_VIOLET, true, 1.70, freeze_kin, 2.8)
			_trauma(vfx, 0.65)
			_sfx(audio, "boss_explode", 0.04, -2.0)

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.90)


# ==============================================================================
# SKILL 18: NHỊP ĐẬP TRÁI TIM ĐIỂM KỲ DỊ (Phase 4)
# ==============================================================================

static func _skill_18_singularity_heartbeat(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.30
		b.sub_step = 4
		b.step_cd = 0.14
		_pose_if_alive(b, PART_CORE, Vector3(0.0, 0.35, 0.9), 2, 0, 14.5)
		_sfx(audio, "boss_roar", 0.03, -2.0)

	var core_p: Vector3 = _live_part_pos(b, PART_CORE)
	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.65
			b.step_cd = 0.14

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		b.step_cd = float(b.step_cd) - dt
		b.emit_pull_push_3d(out, core_p, 24.0, 15.5, 0.90)
		if int(b.sub_step) > 0 and float(b.step_cd) <= 0.0:
			b.sub_step = int(b.sub_step) - 1
			b.step_cd = 0.44
			_pose_if_alive(b, PART_CORE, Vector3(0.0, 0.5, 1.3), 3, 0, 19.0)
			b.emit_slam_3d(out, core_p, 5.4, b.scale_damage(46), true, 5.2)
			_aerial_aoe(b, vfx, core_p, gy, 4.8, 0.48, COL_CRIMSON, 38)
			_ring(vfx, Vector3(core_p.x, gy, core_p.z), 18.0, COL_CRIMSON, 15.5, false)
			b.emit_radial_3d(out, core_p, player_pos, 16, 17.5, b.scale_damage(30), COL_VIOLET, float(b.sub_step) * 0.26, false, 1.70, "straight")
			_burst(vfx, core_p, COL_CRIMSON, 18, 8.5)
			_trauma(vfx, 0.55)
			_sfx(audio, "boss_explode", 0.04, -1.5)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.95)


# ==============================================================================
# SKILL 19: TỨ ĐẠI TỬ QUANG QUAY CUỒNG (Phase 4 — 4-Arm Rotating Pinwheel)
# ==============================================================================

static func _skill_19_four_arm_pinwheel(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	var core_p: Vector3 = _live_part_pos(b, PART_CORE)

	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var base_yaw: float = atan2(player_pos.z - core_p.z, player_pos.x - core_p.x) + deg_to_rad(24.0)
		var sweep_sgn: float = 1.0 if randf() < 0.5 else -1.0
		var sweep_tot: float = deg_to_rad(170.0)
		var aim_y: float = maxf(gy + 0.70, player_pos.y + 0.75)
		b.skill_floats.append(base_yaw)
		b.skill_floats.append(sweep_sgn)
		b.skill_floats.append(sweep_tot)
		b.skill_floats.append(aim_y)
		b.state_timer = 0.54
		b.step_cd = 0.16
		b.active_deathray_flag = true
		_pose_if_alive(b, PART_CORE, Vector3(0.0, 0.6, 1.2), 3, 0, 14.5)
		for arm in range(4):
			var ang: float = base_yaw + float(arm) * (PI * 0.5)
			var tgt: Vector3 = core_p + Vector3(cos(ang) * 32.0, clampf(aim_y - core_p.y, -11.0, 11.0), sin(ang) * 32.0)
			b.skill_pts.append(tgt)
			_spawn_deathray(
				vfx, "nihilus_pin_" + str(arm), core_p, tgt,
				2.9, 1.60, 0.54, COL_CRIMSON if arm % 2 == 0 else COL_VIOLET, COL_CORE_WHITE, b.scale_damage(48)
			)
		_trauma(vfx, 0.50)
		_text(vfx, core_p + Vector3(0.0, 3.2, 0.0), "TỨ ĐẠI TỬ QUANG QUAY CUỒNG!", COL_VIOLET, 1.32)
		_sfx(audio, "boss_roar", 0.03, -1.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) > 0.24:
			_aerial_reposition(b, player_pos, dt, _flt(b, 1, 1.0), 12.0, 24.0, vfx)
		else:
			_choreo_windup(b, 8)
		for arm in range(4):
			_update_deathray_pose(vfx, "nihilus_pin_" + str(arm), core_p, _pt(b, arm, player_pos))
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.60
			b.step_cd = 0.16
			_choreo_strike(b, 11)
			_sfx(audio, "boss_explode", 0.04, -2.0)

	if int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		var u: float = clampf(1.0 - (float(b.state_timer) / 1.60), 0.0, 1.0)
		if u > 0.30 and u < 0.72:
			_aerial_reposition(b, player_pos, dt, _flt(b, 1, 1.0), 12.5, 16.0, vfx)
		else:
			_choreo_strike(b, 11)
		var base_y_ang: float = _flt(b, 0, 0.0)
		var sgn: float = _flt(b, 1, 1.0)
		var tot_ang: float = _flt(b, 2, deg_to_rad(170.0))
		var cur_base: float = base_y_ang + sgn * tot_ang * _smoothstep(u)
		var tracked_y: float = lerpf(_flt(b, 3, player_pos.y + 0.75), maxf(gy + 0.65, player_pos.y + 0.75), minf(1.0, dt * 6.8))
		if b.skill_floats.size() >= 4:
			b.skill_floats[3] = tracked_y
		for arm in range(4):
			var ang: float = cur_base + float(arm) * (PI * 0.5)
			var tgt: Vector3 = core_p + Vector3(cos(ang) * 32.0, clampf(tracked_y - core_p.y, -11.0, 11.0), sin(ang) * 32.0)
			_update_deathray_pose(vfx, "nihilus_pin_" + str(arm), core_p, tgt)

		b.step_cd = float(b.step_cd) - dt
		if float(b.step_cd) <= 0.0:
			b.step_cd = 0.28
			var eye_p: Vector3 = _live_part_pos(b, PART_HEAD)
			var zig_kin: Dictionary = {"mode": "zigzag_bolt", "interval": 0.15, "angle": 0.64}
			for j in [-0.32, -0.16, 0.0, 0.16, 0.32]:
				var vel_z: Vector3 = b.aim_vel(eye_p, player_pos, 15.0, 0.85, j)
				b.emit_proj(out, eye_p, vel_z, b.scale_damage(30), COL_GOLD_SIGIL, false, 1.62, zig_kin, 2.8)

		if float(b.state_timer) <= 0.0:
			b.sub_stage = 2

	if int(b.sub_stage) >= 2:
		b.active_deathray_flag = false
		b.expose_core_overheat(3.0)
		_burst(vfx, core_p, COL_CYAN_CHRONO, 16, 7.5)
		_text(vfx, core_p + Vector3(0.0, 2.0, 0.0), "XUNG NĂNG LÕI TÂM NGỰC!", COL_CYAN_CHRONO, 1.2)
		_end_skill(b, 1.0)


# ==============================================================================
# SKILL 20: CƠN MƯA HỒN CỐT VẠN KIẾP (Phase 4)
# ==============================================================================

static func _skill_20_myriad_soul_rain(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.32
		b.sub_step = 4
		b.step_cd = 0.02
		for pid in [PART_HEAD, PART_CLAW_L, PART_CLAW_R, PART_CENSER_L, PART_CENSER_R, PART_CORE]:
			_burst(vfx, b.get_part_world_pos(pid), COL_SOUL_TEAL, 8, 6.2)
		_sfx(audio, "boss_roar", 0.05, -2.0)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.36
			b.step_cd = 0.01

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		b.step_cd = float(b.step_cd) - dt
		if int(b.sub_step) > 0 and float(b.step_cd) <= 0.0:
			b.sub_step = int(b.sub_step) - 1
			b.step_cd = 0.34
			var sockets: Array[String] = [PART_HEAD, PART_CLAW_L, PART_CLAW_R, PART_CENSER_L, PART_CENSER_R, PART_CORE]
			for idx_s in range(sockets.size()):
				var sock_p: Vector3 = b.get_part_world_pos(sockets[idx_s])
				var ang: float = float(idx_s) * 1.05 + float(b.sub_step) * 0.7
				var sp_kin: Dictionary = {
					"mode": "spiral_expand",
					"center": sock_p,
					"angle": ang,
					"radius": 1.4,
					"ang_vel": 4.5 if idx_s % 2 == 0 else -4.5,
					"rad_vel": 5.6,
					"base_y": sock_p.y,
					"climb_vel": 2.8,
					"y_osc": 0.35,
				}
				var vel_sk := Vector3(cos(ang) * 14.0, 2.8, sin(ang) * 14.0)
				b.emit_proj(out, sock_p, vel_sk, b.scale_damage(30), COL_SOUL_TEAL, false, 1.64, sp_kin, 3.0)
			var core_p: Vector3 = _live_part_pos(b, PART_CORE)
			var met_kin: Dictionary = {
				"mode": "gravity_bounce",
				"grav": 32.0,
				"bounces": 3,
				"restitution": 0.80,
				"splash_count": 5,
				"splash_speed": 17.0,
			}
			for m in range(4):
				var vel_m: Vector3 = b.aim_vel(core_p, player_pos, 17.0, 2.4, (float(m) - 1.5) * 0.25)
				b.emit_proj(out, core_p, vel_m, b.scale_damage(32), COL_CRIMSON, false, 1.84, met_kin, 3.2)
			_sfx(audio, "magic", 0.07, -3.0)

		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.90)


# ==============================================================================
# SKILL 21: TĨNH LẶNG TUYỆT ĐỐI TRƯỚC TẬN THẾ (Phase 4)
# ==============================================================================

static func _skill_21_absolute_silence(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	var core_p: Vector3 = _live_part_pos(b, PART_CORE)
	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		b.skill_floats.append(1.0)
		b.state_timer = 0.40
		for pid in [PART_HEAD, PART_CLAW_L, PART_CLAW_R, PART_CENSER_L, PART_CENSER_R, PART_CORE]:
			_pose_if_alive(b, pid, Vector3(0.0, -0.4, -0.4), 1, 0, 14.0)
		b.emit_cc(out, "chrono_stasis", 1.1, player_pos, 22.0)
		b.emit_cc(out, "gravity_crush", 1.6, b.pos3, 24.0)
		_burst(vfx, core_p, COL_CYAN_CHRONO, 18, 4.5)
		_text(vfx, core_p + Vector3(0.0, 2.2, 0.0), "TĨNH LẶNG TUYỆT ĐỐI...", COL_CYAN_CHRONO, 1.32)
		_sfx(audio, "magic", 0.02, -1.5)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 0.96
			for i in range(10):
				var ang: float = float(i) * (TAU / 10.0)
				var rad: float = 5.5 if i % 2 == 0 else 10.5
				var spot: Vector3 = b.pos3 + Vector3(cos(ang) * rad, 0.0, sin(ang) * rad)
				_sigil(vfx, spot, gy, 2.8, 0.66, COL_VIOLET, b.scale_damage(42), true, 11.5)
			_aerial_aoe(b, vfx, player_pos + Vector3(-4.6, 2.6, 0.0), gy, 4.2, 0.72, COL_CRIMSON, 44)
			_aerial_aoe(b, vfx, player_pos + Vector3(4.6, 2.6, 0.0), gy, 4.2, 0.72, COL_CRIMSON, 44)
			_ring(vfx, Vector3(b.pos3.x, gy, b.pos3.z), 19.0, COL_VIOLET, 16.5, false)
			_trauma(vfx, 0.75)
			_sfx(audio, "boss_explode", 0.03, -1.5)

	elif int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) <= 0.0:
			_end_skill(b, 0.95)


# ==============================================================================
# SKILL 22: KHẢI HUYỀN HƯ VÔ — VỤ NỔ KỲ DỊ CUỐI CÙNG (Phase 4 Grand Ultimate)
# ==============================================================================

static func _skill_22_apocalypse_finale(
	b: Variant,
	dt: float,
	player_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	out: Array[Dictionary]
) -> void:
	var gy: float = _ground_y(b, player_pos)
	var core_p: Vector3 = _live_part_pos(b, PART_CORE)

	if _need_stage0_init(b):
		b.skill_pts.clear()
		b.skill_floats.clear()
		var base_yaw: float = atan2(player_pos.z - core_p.z, player_pos.x - core_p.x)
		var aim_y: float = maxf(gy + 0.70, player_pos.y + 0.75)
		var sky_start: Vector3 = core_p + Vector3(cos(base_yaw) * 18.0, 16.5, sin(base_yaw) * 18.0)
		b.skill_pts.append(sky_start)
		b.skill_floats.append(base_yaw)
		b.skill_floats.append(aim_y)
		b.state_timer = 0.56
		b.sub_step = 0
		b.step_cd = 0.12
		b.active_deathray_flag = true
		_pose_if_alive(b, PART_CORE, Vector3(0.0, 1.0, 1.6), 3, 0, 15.0)
		for pid in [PART_HEAD, PART_CLAW_L, PART_CLAW_R, PART_CENSER_L, PART_CENSER_R]:
			_pose_if_alive(b, pid, Vector3(0.0, 2.2, 1.0), 3, 0, 13.5)
		_spawn_deathray(
			vfx, "nihilus_apoc_ray", core_p, sky_start,
			4.2, 1.78, 0.56, COL_CRIMSON, COL_CORE_WHITE, b.scale_damage(60)
		)
		_burst(vfx, core_p, COL_CRIMSON, 24, 9.5)
		_trauma(vfx, 0.65)
		_text(vfx, core_p + Vector3(0.0, 3.6, 0.0), "★ KHẢI HUYỀN HƯ VÔ — VỤ NỔ KỲ DỊ CUỐI CÙNG! ★", COL_CRIMSON, 1.42)
		_sfx(audio, "boss_roar", 0.02, -1.0)

	if int(b.sub_stage) == 0:
		b.state_timer = float(b.state_timer) - dt
		if float(b.state_timer) > 0.26:
			_aerial_reposition(b, player_pos, dt, -1.0, 13.5, 26.0, vfx)
		else:
			_choreo_windup(b, 8)
			b.desired_scale = Vector3(0.90, 1.10, 1.0)
		_update_deathray_pose(vfx, "nihilus_apoc_ray", core_p, _pt(b, 0, player_pos))
		if float(b.state_timer) <= 0.0:
			b.sub_stage = 1
			b.state_timer = 1.78
			b.step_cd = 0.06
			b.sub_step = 0
			_choreo_strike(b, 12)
			_sfx(audio, "boss_explode", 0.03, -1.5)

	if int(b.sub_stage) == 1:
		b.state_timer = float(b.state_timer) - dt
		var u: float = clampf(1.0 - (float(b.state_timer) / 1.78), 0.0, 1.0)
		if u >= 0.40 and u < 0.72:
			_aerial_reposition(b, player_pos, dt, 1.0, 13.5, 19.0, vfx)
		else:
			_choreo_strike(b, 12)
			b.desired_scale = Vector3(1.14, 0.92, 1.0)
		var base_y_ang: float = _flt(b, 0, 0.0)
		var tracked_y: float = lerpf(_flt(b, 1, player_pos.y + 0.75), maxf(gy + 0.65, player_pos.y + 0.75), minf(1.0, dt * 6.8))
		if b.skill_floats.size() >= 2:
			b.skill_floats[1] = tracked_y

		var ray_tgt: Vector3
		if u < 0.40:
			var drop_u: float = _smoothstep(u / 0.40)
			var cur_y: float = lerpf(core_p.y + 16.5, tracked_y, drop_u)
			var cur_r: float = lerpf(18.0, 34.0, drop_u)
			var yaw_drop: float = base_y_ang - deg_to_rad(65.0) * drop_u
			ray_tgt = Vector3(core_p.x + cos(yaw_drop) * cur_r, cur_y, core_p.z + sin(yaw_drop) * cur_r)
		else:
			var sw_u: float = _smoothstep((u - 0.40) / 0.60)
			var yaw_sw: float = (base_y_ang - deg_to_rad(65.0)) + deg_to_rad(130.0) * sw_u
			ray_tgt = Vector3(core_p.x + cos(yaw_sw) * 34.0, tracked_y, core_p.z + sin(yaw_sw) * 34.0)

		_pose_if_alive(b, PART_CORE, Vector3(0.0, 1.0, 1.8), 3, 0, 16.0)
		_update_deathray_pose(vfx, "nihilus_apoc_ray", core_p, ray_tgt)

		if int(b.sub_step) == 0 and u >= 0.22:
			b.sub_step = 1
			for k in range(4):
				var o_ang: float = float(k) * (PI * 0.5) + 0.4
				var nova_p := Vector3(player_pos.x + cos(o_ang) * 4.8, maxf(gy + 2.2, player_pos.y + 1.4), player_pos.z + sin(o_ang) * 4.8)
				_aerial_aoe(b, vfx, nova_p, gy, 3.8, 0.78, COL_DARK_GOLD if k % 2 == 0 else COL_CRIMSON, 42)
			_trauma(vfx, 0.65)

		b.step_cd = float(b.step_cd) - dt
		if float(b.step_cd) <= 0.0:
			b.step_cd = 0.38
			var fdir: Vector3 = _flat_dir(core_p, player_pos)
			var pitches: Array[float] = [-0.36, 0.0, 0.36]
			for idx_p in range(pitches.size()):
				var p_rad: float = pitches[idx_p]
				var tgt_tier := Vector3(
					core_p.x + fdir.x * 10.0,
					core_p.y + tan(p_rad) * 10.0,
					core_p.z + fdir.z * 10.0
				)
				var col_t: Color = COL_CRIMSON if idx_p == 1 else (COL_GOLD_SIGIL if idx_p == 2 else COL_VIOLET)
				b.emit_radial_3d(out, core_p, tgt_tier, 12, 17.5, b.scale_damage(32), col_t, float(idx_p) * 0.21 + u * 1.4, false, 1.72, "straight")
			_sfx(audio, "magic", 0.06, -2.5)

		if float(b.state_timer) <= 0.0:
			b.sub_stage = 2

	if int(b.sub_stage) >= 2:
		b.active_deathray_flag = false
		b.expose_core_overheat(3.8)
		_ring(vfx, Vector3(core_p.x, gy, core_p.z), 20.0, COL_CRIMSON, 18.0, true)
		_burst(vfx, core_p, COL_CYAN_CHRONO, 24, 9.0)
		_text(vfx, core_p + Vector3(0.0, 2.2, 0.0), "DƯ CHẤN HƯ VÔ RUNG CHUYỂN!", COL_CYAN_CHRONO, 1.3)
		_sfx(audio, "magic", 0.04, -2.0)
		_end_skill(b, 1.25)
