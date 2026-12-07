class_name NihilusHandWraith
extends Node3D

## Invincible Pursuing Hand Wraith spawned whenever one of Đấng Hư Vô Nihilus's
## 4 Sub-Core Skeletal Hands is shattered.
##   - Full 24-View (8 Yaw x 3 Pitch, hframes=8, vframes=24, forced_row=-1) Pixel-PBR 2D3D sprite
##   - Never added to MainGame.enemies or get_targetable_parts() -> strictly invincible until boss defeat
##   - Pursues nearest living 3D target at 15.6..17.8 m/s and weaves rapid role-modded Nihilus attacks
##   - Spirals inward into Nihilus's Chest Core and shatters in a pixel supernova on boss defeat

const PROJ_SHEET: String = "res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_singularity_eye"
const SIGIL_X0_TEX: String = "res://assets/vfx/boss_skills/sigil_x0.png"
const COLLAPSE_DURATION: float = 0.95

var hand_id: String = ""
var role_idx: int = 0
var display_label: String = ""
var pos3: Vector3 = Vector3.ZERO
var vel3: Vector3 = Vector3.ZERO
var move_speed: float = 16.2
var orbit_radius: float = 5.6
var orbit_dir: float = 1.0
var attack_cd: float = 0.45
var attack_cycle: int = 0
var anim_time: float = 0.0
var is_collapsing: bool = false
var collapse_timer: float = 0.0
var collapse_target: Vector3 = Vector3.ZERO
var collapse_finished: bool = false
var primary_color: Color = Color("#c856ff")
var visual: Actor2D3DVisual = null
var badge_label: Label3D = null

var _dmg_scale: float = 1.0
var _cast_anim_timer: float = 0.0
var _orbit_angle: float = 0.0
var _collapse_start_pos: Vector3 = Vector3.ZERO
var _collapse_start_radius: float = 5.6
var _collapse_start_angle: float = 0.0
var _collapse_duration_cur: float = COLLAPSE_DURATION
var _collapse_spark_cd: float = 0.0
var _last_aim_pos: Vector3 = Vector3.ZERO


func is_invincible() -> bool:
	return true


func setup_wraith(
	p_hand_id: String,
	p_role_idx: int,
	start_world_pos: Vector3,
	dmg_scale: float = 1.0
) -> void:
	hand_id = p_hand_id
	role_idx = clampi(p_role_idx, 0, 3)
	pos3 = start_world_pos
	vel3 = Vector3.ZERO
	_dmg_scale = maxf(0.25, dmg_scale)
	is_collapsing = false
	collapse_timer = 0.0
	collapse_target = start_world_pos
	collapse_finished = false
	attack_cycle = 0
	anim_time = float(role_idx) * 0.65
	_cast_anim_timer = 0.0
	_orbit_angle = float(role_idx) * (PI * 0.5) + 0.42
	_last_aim_pos = start_world_pos + Vector3(0.0, 0.0, 4.0)
	visible = true

	match role_idx:
		0:
			display_label = "∞ OÁN LINH XIỀNG XÍCH [BẤT TỬ]"
			primary_color = Color("#c856ff")
			orbit_radius = 5.6
			move_speed = 16.2
			orbit_dir = 1.0
		1:
			display_label = "∞ OÁN LINH LƯỠI HÁI [BẤT TỬ]"
			primary_color = Color("#ff2a68")
			orbit_radius = 5.2
			move_speed = 17.8
			orbit_dir = -1.0
		2:
			display_label = "∞ OÁN LINH ÁC MỘNG [BẤT TỬ]"
			primary_color = Color("#46ffd2")
			orbit_radius = 6.4
			move_speed = 15.6
			orbit_dir = 1.0
		_:
			display_label = "∞ OÁN LINH THỜI KHÔNG [BẤT TỬ]"
			primary_color = Color("#62e8ff")
			orbit_radius = 7.2
			move_speed = 17.0
			orbit_dir = -1.0

	# Stagger attack cooldowns so multiple wraiths weave relentless pressure cleanly
	attack_cd = 0.45 + float(role_idx) * 0.22
	position = pos3

	if visual != null and is_instance_valid(visual):
		visual.queue_free()
	visual = Actor2D3DVisual.new()
	visual.name = "WraithVisual_" + str(role_idx)
	add_child(visual)
	visual.setup(
		"res://assets/creatures/nihilus_hand_wraith_" + str(role_idx),
		Vector2(3.8, 3.8),
		0.0,
		8,
		24,
		Vector2(0.1, 0.1),
		primary_color,
		1.8,
		10.0
	)
	if visual.contact_shadow != null:
		visual.contact_shadow.visible = false
	visual.forced_row = -1
	visual.facing_yaw = 0.0

	if badge_label != null and is_instance_valid(badge_label):
		badge_label.queue_free()
	badge_label = Label3D.new()
	badge_label.name = "WraithBadge_" + str(role_idx)
	badge_label.font = PixelFont.bold()
	badge_label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	badge_label.no_depth_test = true
	badge_label.render_priority = 13
	badge_label.pixel_size = 0.014
	badge_label.font_size = 13
	badge_label.outline_size = 5
	badge_label.outline_modulate = Color(0.03, 0.02, 0.07, 0.96)
	badge_label.modulate = primary_color.lightened(0.28)
	badge_label.position = Vector3(0.0, 2.35, 0.2)
	badge_label.text = display_label
	add_child(badge_label)


func begin_collapse_toward(core_world_pos: Vector3) -> void:
	if is_collapsing:
		return
	is_collapsing = true
	collapse_timer = 0.0
	collapse_finished = false
	collapse_target = core_world_pos
	_collapse_start_pos = pos3
	_collapse_duration_cur = 0.92 + float(role_idx) * 0.20
	_collapse_spark_cd = 0.0
	var d_xz := Vector2(pos3.x - core_world_pos.x, pos3.z - core_world_pos.z)
	_collapse_start_radius = maxf(0.85, d_xz.length())
	_collapse_start_angle = atan2(d_xz.y, d_xz.x)
	if badge_label != null and is_instance_valid(badge_label):
		badge_label.visible = false


func update_billboard_only(cam: Camera3D, sun_dir: Vector3) -> void:
	if collapse_finished:
		return
	position = pos3
	if visual == null or not is_instance_valid(visual):
		return
	visual.forced_row = -1
	var aim_xz := Vector2(_last_aim_pos.x - pos3.x, _last_aim_pos.z - pos3.z)
	if aim_xz.length_squared() > 0.001:
		visual.facing_yaw = atan2(aim_xz.x, aim_xz.y)
	var col_w: int = int(floor(anim_time * 12.5 + float(role_idx) * 1.5)) % 5
	if _cast_anim_timer > 0.0:
		var u_c: float = 1.0 - clampf(_cast_anim_timer / 0.26, 0.0, 1.0)
		col_w = 5 + mini(2, int(floor(u_c * 3.0)))
	visual.update_billboard(cam, sun_dir, col_w, 0.0, 1.85, 1.1)


func step_wraith(
	delta: float,
	targets: Array[Dictionary],
	fallback_pos: Vector3,
	world_map: World3DMap,
	cam: Camera3D,
	sun_dir: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	boss_ref: Variant,
	out_actions: Array[Dictionary]
) -> void:
	if collapse_finished:
		return

	var dt: float = maxf(0.0, delta)
	anim_time += dt
	_cast_anim_timer = maxf(0.0, _cast_anim_timer - dt)

	if is_collapsing:
		_step_collapse(dt, cam, sun_dir, vfx, audio)
		return

	# 1. Pick nearest living 3D target from targets array (fallback to fallback_pos)
	var tgt_pos: Vector3 = fallback_pos
	var tgt_vel: Vector3 = Vector3.ZERO
	var best_d2: float = 99999999.0
	for td in targets:
		var tp: Vector3 = td.get("pos", fallback_pos)
		var d2: float = pos3.distance_squared_to(tp)
		if d2 < best_d2:
			best_d2 = d2
			tgt_pos = tp
			tgt_vel = td.get("vel", Vector3.ZERO)
	_last_aim_pos = tgt_pos

	# 2. Full 3D high-speed orbital pursuit (climbs effortlessly to airborne targets)
	var lim: float = World3DMap.WORLD_BOUND - 2.6
	_orbit_angle += orbit_dir * (1.95 + float(role_idx) * 0.20) * dt
	var want_x: float = clampf(tgt_pos.x + cos(_orbit_angle) * orbit_radius, -lim, lim)
	var want_z: float = clampf(tgt_pos.z + sin(_orbit_angle) * orbit_radius, -lim, lim)
	var ground_y: float = world_map.get_ground_y(want_x, want_z) if world_map != null else 0.0
	var want_y: float = maxf(ground_y + 1.4, tgt_pos.y + 2.2 + sin(anim_time * 3.2 + float(role_idx)) * 1.1)
	want_y = clampf(want_y, ground_y + 1.4, ground_y + 20.0)
	var desired_pos := Vector3(want_x, want_y, want_z)

	var to_des: Vector3 = desired_pos - pos3
	var dist_des: float = to_des.length()
	var want_vel: Vector3 = (to_des / dist_des) * minf(move_speed, dist_des * 5.4) if dist_des > 0.05 else Vector3.ZERO
	vel3 = vel3.lerp(want_vel, minf(1.0, dt * 10.5))
	pos3 += vel3 * dt
	pos3.x = clampf(pos3.x, -lim, lim)
	pos3.z = clampf(pos3.z, -lim, lim)
	var cur_gy: float = world_map.get_ground_y(pos3.x, pos3.z) if world_map != null else 0.0
	pos3.y = clampf(pos3.y, cur_gy + 1.4, cur_gy + 21.0)
	position = pos3

	# 3. Face pursued target across full 24-view (8 Yaw x 3 Pitch) billboard
	if visual != null and is_instance_valid(visual):
		visual.forced_row = -1
		var aim_xz := Vector3(tgt_pos.x - pos3.x, 0.0, tgt_pos.z - pos3.z)
		if aim_xz.length_squared() > 0.001:
			visual.facing_yaw = atan2(aim_xz.x, aim_xz.z)

		var col_w: int = int(floor(anim_time * 12.5)) % 5
		if _cast_anim_timer > 0.0:
			var u_cast: float = 1.0 - clampf(_cast_anim_timer / 0.26, 0.0, 1.0)
			col_w = 5 + mini(2, int(floor(u_cast * 3.0)))

		var cast_sc: float = 1.16 if _cast_anim_timer > 0.12 else 1.0
		if visual.sprite_quad != null:
			visual.sprite_quad.scale = visual.sprite_quad.scale.lerp(Vector3(cast_sc, cast_sc, 1.0), minf(1.0, dt * 18.0))
			if visual.shadow_proxy != null:
				visual.shadow_proxy.scale = visual.sprite_quad.scale

		var flash_w: float = 0.30 if _cast_anim_timer > 0.17 else 0.0
		visual.update_billboard(cam, sun_dir, col_w, flash_w, 1.85, 1.1)

	# 4. Role-modded Nihilus attack weaving
	attack_cd -= dt
	if attack_cd <= 0.0:
		var pace_m: float = 1.0
		if boss_ref != null and is_instance_valid(boss_ref) and (boss_ref as Object).has_method("pace"):
			pace_m = float((boss_ref as Object).call("pace"))
		attack_cd = randf_range(1.10, 1.45) * clampf(pace_m, 0.36, 1.0)
		_cast_anim_timer = 0.26
		_fire_role_attack(tgt_pos, tgt_vel, world_map, vfx, audio, boss_ref, out_actions)
		attack_cycle += 1


func _step_collapse(
	dt: float,
	cam: Camera3D,
	sun_dir: Vector3,
	vfx: VfxManager,
	audio: AudioManager
) -> void:
	if badge_label != null and is_instance_valid(badge_label):
		badge_label.visible = false

	collapse_timer += dt
	var u: float = clampf(collapse_timer / maxf(0.15, _collapse_duration_cur), 0.0, 1.0)
	var rad_c: float = lerpf(_collapse_start_radius, 0.22, u * u)
	var ang_c: float = _collapse_start_angle + orbit_dir * (TAU * 2.35 * u * (0.40 + 0.60 * u))
	var y_c: float = lerpf(_collapse_start_pos.y, collapse_target.y, u)
	pos3 = Vector3(
		collapse_target.x + cos(ang_c) * rad_c,
		y_c,
		collapse_target.z + sin(ang_c) * rad_c
	)
	position = pos3
	_collapse_spark_cd -= dt
	if _collapse_spark_cd <= 0.0 and vfx != null:
		_collapse_spark_cd = 0.11
		vfx.spawn_burst(pos3, primary_color, 5, 5.2, true)

	if visual != null and is_instance_valid(visual):
		visual.forced_row = -1
		var to_core_xz := Vector3(collapse_target.x - pos3.x, 0.0, collapse_target.z - pos3.z)
		if to_core_xz.length_squared() > 0.001:
			visual.facing_yaw = atan2(to_core_xz.x, to_core_xz.z)
		var sc_c: float = lerpf(1.0, 0.15, u)
		visual.set_defeat_dissolve(u, primary_color)
		if visual.sprite_quad != null:
			visual.sprite_quad.scale = Vector3(sc_c, sc_c, 1.0)
		if visual.shadow_proxy != null:
			visual.shadow_proxy.scale = Vector3(sc_c, sc_c, 1.0)
		if visual.aura_light != null:
			visual.aura_light.light_energy = lerpf(2.2, 0.0, u)
		visual.update_billboard(cam, sun_dir, int(floor(anim_time * 14.0)) % 8, u * 0.85, 2.4 * (1.0 - u * 0.5), 1.1)

	if collapse_timer >= _collapse_duration_cur:
		if vfx != null:
			if vfx.has_method("spawn_nihilus_hypernova"):
				vfx.call("spawn_nihilus_hypernova", pos3, 4.2, 0.92, primary_color, Color("#ffd466"), false)
			elif vfx.has_method("spawn_nihilus_pixel_supernova"):
				vfx.call("spawn_nihilus_pixel_supernova", pos3, 2.8, primary_color)
			else:
				vfx.spawn_burst(pos3, primary_color, 18, 8.2, true)
			vfx.add_trauma(0.28)
		if audio != null:
			audio.play_sfx("boss_explode", 0.12, -4.0)
		collapse_finished = true
		visible = false


func _fire_role_attack(
	tgt_pos: Vector3,
	tgt_vel: Vector3,
	world_map: World3DMap,
	vfx: VfxManager,
	audio: AudioManager,
	boss_ref: Variant,
	out_actions: Array[Dictionary]
) -> void:
	if vfx != null:
		vfx.spawn_burst(pos3, primary_color, 6, 5.4, true)

	match role_idx:
		0:
			# Violet Shackle Wraith
			if attack_cycle % 2 == 0:
				var dmg_h: int = _calc_dmg(boss_ref, 24)
				var h_kin: Dictionary = {
					"mode": "homing",
					"turn_rate": 4.4,
					"delay": 0.06,
					"homing_dur": 1.80,
					"target_y": 0.85,
				}
				for sp in [-0.24, 0.0, 0.24]:
					var vel_h: Vector3 = _aim_vel(pos3, tgt_pos, 19.8, 0.85, sp)
					_emit_proj(out_actions, pos3, vel_h, dmg_h, Color("#d050ff"), false, 1.38, h_kin, 2.6)
				if audio != null:
					audio.play_sfx("magic", 0.08, -5.5)
			else:
				var pred_p: Vector3 = _predict_pos(tgt_pos, tgt_vel, 0.28, world_map)
				var gy_p: float = world_map.get_ground_y(pred_p.x, pred_p.z) if world_map != null else 0.0
				var sphere_c := Vector3(pred_p.x, maxf(gy_p + 1.45, pred_p.y + 0.85), pred_p.z)
				var dmg_d: int = _calc_dmg(boss_ref, 28)
				if vfx != null:
					if vfx.has_method("spawn_nihilus_pixel_doom_sphere"):
						vfx.call("spawn_nihilus_pixel_doom_sphere", sphere_c, 2.25, 0.50, Color("#c856ff"), dmg_d, gy_p, SIGIL_X0_TEX)
					else:
						vfx.spawn_aerial_sphere_aoe(sphere_c, 2.25, 0.50, Color("#c856ff"), dmg_d, gy_p)
				out_actions.append({
					"type": "pull_push",
					"center": sphere_c,
					"radius": 9.5,
					"strength": 8.2,
					"vertical_mult": 0.45,
				})
				if audio != null:
					audio.play_sfx("magic", 0.05, -5.0)

		1:
			# Crimson Reaper Wraith
			if attack_cycle % 2 == 0:
				var dmg_b: int = _calc_dmg(boss_ref, 26)
				var b_kin: Dictionary = {
					"mode": "boomerang",
					"origin": pos3,
					"return_pos": pos3,
					"out_time": 0.40,
					"hover_time": 0.08,
					"return_speed": 29.5,
				}
				for sp in [-0.26, 0.0, 0.26]:
					var vel_b: Vector3 = _aim_vel(pos3, tgt_pos, 24.5, 0.85, sp)
					_emit_proj(out_actions, pos3, vel_b, dmg_b, Color("#ff2468"), true, 1.48, b_kin, 2.4)
				if audio != null:
					audio.play_sfx("swing", 0.07, -5.0)
			else:
				var dmg_r: int = _calc_dmg(boss_ref, 30)
				var aim_3d: Vector3 = tgt_pos + Vector3(0.0, 0.85, 0.0)
				var dir_3d: Vector3 = aim_3d - pos3
				dir_3d = dir_3d.normalized() if dir_3d.length_squared() > 0.001 else Vector3.FORWARD
				var slash_end: Vector3 = _clamp_arena_3d(aim_3d + dir_3d * 7.5)
				if vfx != null:
					vfx.spawn_hazard_lane(pos3, slash_end, 1.35, 0.46, Color("#ff2a68"), dmg_r)
				if audio != null:
					audio.play_sfx("swing", 0.04, -4.5)

		2:
			# Emerald-Cyan Nightmare Wraith
			if attack_cycle % 2 == 0:
				var dmg_s: int = _calc_dmg(boss_ref, 24)
				var climb_v: float = clampf(((tgt_pos.y + 0.85) - pos3.y) * 0.72, -2.0, 2.8)
				for i in range(8):
					var ang: float = float(i) * (TAU / 8.0) + anim_time * 0.6
					var s_kin: Dictionary = {
						"mode": "spiral_expand",
						"center": pos3,
						"angle": ang,
						"radius": 1.2,
						"ang_vel": 4.5 * orbit_dir,
						"rad_vel": 5.4,
						"base_y": pos3.y,
						"climb_vel": climb_v,
						"y_osc": 0.35,
					}
					var vel_s := Vector3(cos(ang) * 13.8, climb_v, sin(ang) * 13.8)
					_emit_proj(out_actions, pos3 + Vector3(cos(ang) * 1.1, 0.0, sin(ang) * 1.1), vel_s, dmg_s, Color("#46ffd2"), false, 1.34, s_kin, 2.8)
				if audio != null:
					audio.play_sfx("magic", 0.09, -5.5)
			else:
				var pred_n: Vector3 = _predict_pos(tgt_pos, tgt_vel, 0.28, world_map)
				var gy_n: float = world_map.get_ground_y(pred_n.x, pred_n.z) if world_map != null else 0.0
				var dmg_p: int = _calc_dmg(boss_ref, 30)
				if vfx != null:
					vfx.spawn_ground_telegraph(
						Vector3(pred_n.x, gy_n, pred_n.z),
						2.4,
						0.50,
						Color("#46ffd2"),
						dmg_p,
						true,
						SIGIL_X0_TEX,
						10.5
					)
				if audio != null:
					audio.play_sfx("magic", 0.06, -5.0)

		_:
			# Gold-Cyan Chrono-Ray Wraith
			if attack_cycle % 2 == 0:
				var dmg_c: int = _calc_dmg(boss_ref, 26)
				var aim_c: Vector3 = tgt_pos + Vector3(0.0, 0.85, 0.0)
				var c_kin: Dictionary = {
					"mode": "halt_and_snipe",
					"target": aim_c,
					"split_time": 0.28,
					"halt_at": 0.16,
					"fire_at": 0.40,
					"snipe_speed": 34.5,
				}
				for sp in [-0.42, -0.14, 0.14, 0.42]:
					var vel_c: Vector3 = _aim_vel(pos3, tgt_pos, 16.5, 0.85, sp)
					_emit_proj(out_actions, pos3, vel_c, dmg_c, Color("#62e8ff"), false, 1.38, c_kin, 2.6)
				if audio != null:
					audio.play_sfx("magic", 0.07, -5.0)
			else:
				var dmg_v: int = _calc_dmg(boss_ref, 32)
				var ray_tgt: Vector3 = tgt_pos + Vector3(0.0, 0.8, 0.0)
				if pos3.distance_squared_to(ray_tgt) < 2.25:
					ray_tgt = pos3 + Vector3(0.0, 0.0, 3.0)
				if vfx != null:
					vfx.spawn_colossal_deathray(
						"wraith_ray_" + str(get_instance_id()),
						pos3,
						ray_tgt,
						1.35,
						0.56,
						0.28,
						Color("#62e8ff"),
						Color("#fff4fa"),
						dmg_v
					)
				if audio != null:
					audio.play_sfx("magic", 0.04, -4.5)


func _calc_dmg(boss_ref: Variant, base_dmg: int) -> int:
	var raw: int = maxi(4, int(round(float(base_dmg) * _dmg_scale)))
	if boss_ref != null and is_instance_valid(boss_ref) and (boss_ref as Object).has_method("scale_damage"):
		return int((boss_ref as Object).call("scale_damage", raw))
	return raw


func _aim_vel(from_p: Vector3, target_p: Vector3, speed: float, y_bias: float = 0.85, spread_rad: float = 0.0) -> Vector3:
	var d := Vector3(target_p.x - from_p.x, (target_p.y + y_bias) - from_p.y, target_p.z - from_p.z)
	if d.length_squared() < 0.001:
		d = Vector3(0.0, 0.0, 1.0)
	var dir_n: Vector3 = d.normalized()
	if absf(spread_rad) > 0.0001:
		dir_n = dir_n.rotated(Vector3.UP, spread_rad).normalized()
	return dir_n * speed


func _predict_pos(tgt_pos: Vector3, tgt_vel: Vector3, lead_sec: float, world_map: World3DMap) -> Vector3:
	var lim: float = World3DMap.WORLD_BOUND - 2.6
	var px: float = clampf(tgt_pos.x + tgt_vel.x * lead_sec, -lim, lim)
	var pz: float = clampf(tgt_pos.z + tgt_vel.z * lead_sec, -lim, lim)
	var gy: float = world_map.get_ground_y(px, pz) if world_map != null else 0.0
	var py: float = clampf(tgt_pos.y + tgt_vel.y * lead_sec, gy, gy + 20.0)
	return Vector3(px, py, pz)


func _clamp_arena_3d(p: Vector3) -> Vector3:
	var lim: float = World3DMap.WORLD_BOUND - 2.4
	return Vector3(clampf(p.x, -lim, lim), clampf(p.y, 0.4, 22.0), clampf(p.z, -lim, lim))


func _emit_proj(
	out_actions: Array[Dictionary],
	origin: Vector3,
	vel: Vector3,
	dmg_val: int,
	col: Color,
	piercing: bool,
	sc: float,
	kin: Dictionary,
	life: float = 3.0
) -> void:
	out_actions.append({
		"type": "spawn_wave" if piercing else "spawn_orb",
		"pos": origin,
		"vel": vel,
		"damage": maxi(1, dmg_val),
		"color": col,
		"scale": sc,
		"vfx_sheet": PROJ_SHEET,
		"kin": kin,
		"lifetime": life,
	})
