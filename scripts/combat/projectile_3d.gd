class_name Projectile3D
extends Node3D

## True 8-Direction Animated 2D3D Pixel-PBR Combat Projectiles (Godot 4.4 Forward+)
## Supports 14 Distinct 3D Kinematic Flight Modes for Zero-Overlap Boss Movesets:
##   straight | gravity_bounce | boomerang | homing | sine_slither | spiral_expand |
##   halt_and_snipe | accel_lance | zigzag_bolt | pendulum_arc | rain_plunge |
##   split_cluster | time_freeze_resume | lingering_mine

var pos3: Vector3 = Vector3.ZERO
var vel3: Vector3 = Vector3.ZERO
var damage: int = 25
var is_player_owned: bool = true
var owner_peer_id: int = 1
var piercing: bool = false
var radius: float = 0.45
var lifetime: float = 2.2
var max_lifetime: float = 2.2
var age: float = 0.0
var glow_color: Color = Color(0.4, 0.92, 1.0)
var custom_sheet_path: String = ""
var base_scale: float = 1.0
var hit_ids: Dictionary = {}

# 14-Mode Kinematic Flight State
var kin_mode: String = "straight"
var kin: Dictionary = {}
var origin_pos: Vector3 = Vector3.ZERO
var init_vel: Vector3 = Vector3.ZERO
var live_target_pos: Vector3 = Vector3.ZERO
var pending_spawns: Array[Dictionary] = []
var _base_pos: Vector3 = Vector3.ZERO
var _bounces_left: int = 0
var _phase_flag: int = 0
var _zig_timer: float = 0.0
var _zig_sign: float = 1.0
var _orbit_angle: float = 0.0
var _orbit_radius: float = 2.0
var _cached_vel: Vector3 = Vector3.ZERO

var _sprite_quad: MeshInstance3D
var _shadow_proxy: MeshInstance3D
var _contact_shadow: MeshInstance3D
var _sprite_mat: ShaderMaterial
var _shadow_mat: ShaderMaterial
var _light_node: OmniLight3D


func setup(
	start_pos: Vector3,
	velocity: Vector3,
	p_damage: int,
	p_player_owned: bool,
	p_color: Color,
	p_piercing: bool = false,
	p_scale: float = 1.0,
	p_custom_sheet: String = ""
) -> void:
	pos3 = start_pos
	origin_pos = start_pos
	_base_pos = start_pos
	vel3 = velocity
	init_vel = velocity
	_cached_vel = velocity
	damage = p_damage
	is_player_owned = p_player_owned
	glow_color = p_color
	piercing = p_piercing
	base_scale = p_scale
	custom_sheet_path = p_custom_sheet
	radius = 0.48 * p_scale
	position = pos3

	var sheet_prefix: String = "res://assets/vfx/vfx_void_orb"
	var q_size: Vector2 = Vector2(1.50, 1.50) * p_scale
	var tint_col: Color = Color.WHITE
	var emi_tint: Color = p_color
	var emi_e: float = 1.50

	if p_custom_sheet != "":
		sheet_prefix = p_custom_sheet
		tint_col = Color.WHITE
		emi_tint = Color.WHITE.lerp(p_color, 0.20)
		emi_e = 1.38
	elif piercing:
		sheet_prefix = "res://assets/vfx/vfx_sword_wave"
		q_size = Vector2(2.05, 2.05) * p_scale
		tint_col = p_color.lightened(0.18)
		emi_tint = p_color
		emi_e = 1.55
	elif is_player_owned:
		sheet_prefix = "res://assets/vfx/vfx_star_bolt"
		q_size = Vector2(1.50, 1.50) * p_scale
		tint_col = p_color.lightened(0.22)
		emi_tint = p_color
		emi_e = 1.55

	var vfx_sh: Shader = load("res://shaders/vfx_2d3d_sprite.gdshader") as Shader
	var t_alb: Texture2D = AssetLoader.load_png(sheet_prefix + "_albedo.png")
	var t_nrm: Texture2D = AssetLoader.load_png(sheet_prefix + "_normal.png")
	var t_emi: Texture2D = AssetLoader.load_png(sheet_prefix + "_emissive.png")

	if p_custom_sheet != "":
		var is_large_cell: bool = (t_alb != null and t_alb.get_width() >= 340)
		q_size = (Vector2(2.05, 2.05) if is_large_cell else Vector2(1.65, 1.65)) * p_scale
		radius = (0.54 if is_large_cell else 0.46) * p_scale

	var qm := QuadMesh.new()
	qm.size = q_size

	_sprite_mat = ShaderMaterial.new()
	_sprite_mat.shader = vfx_sh
	_shadow_mat = ShaderMaterial.new()
	_shadow_mat.shader = vfx_sh
	for m in [_sprite_mat, _shadow_mat]:
		m.set_shader_parameter("albedo_sheet", t_alb)
		m.set_shader_parameter("normal_sheet", t_nrm)
		m.set_shader_parameter("emissive_sheet", t_emi)
		m.set_shader_parameter("hframes", 6.0)
		m.set_shader_parameter("vframes", 8.0)
		m.set_shader_parameter("col_idx", 0.0)
		m.set_shader_parameter("row_idx", 0.0)
		m.set_shader_parameter("tint", Color(tint_col.r, tint_col.g, tint_col.b, 1.0))
		m.set_shader_parameter("emissive_tint", Color(emi_tint.r, emi_tint.g, emi_tint.b, 1.0))
		m.set_shader_parameter("emissive_energy", emi_e)

	_sprite_quad = MeshInstance3D.new()
	_sprite_quad.mesh = qm
	_sprite_quad.layers = 2
	_sprite_quad.material_override = _sprite_mat
	_sprite_quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(_sprite_quad)

	_shadow_proxy = MeshInstance3D.new()
	_shadow_proxy.mesh = qm
	_shadow_proxy.material_override = _shadow_mat
	_shadow_proxy.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	add_child(_shadow_proxy)

	var cm := QuadMesh.new()
	cm.size = Vector2(0.85, 0.58) * p_scale
	var cmat := StandardMaterial3D.new()
	cmat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	cmat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	cmat.albedo_texture = AssetLoader.load_png("res://assets/tiles/contact_shadow.png")
	cmat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	_contact_shadow = MeshInstance3D.new()
	_contact_shadow.mesh = cm
	_contact_shadow.rotation_degrees = Vector3(-90.0, 0.0, 0.0)
	_contact_shadow.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_contact_shadow.material_override = cmat
	add_child(_contact_shadow)

	_light_node = OmniLight3D.new()
	_light_node.light_color = p_color
	_light_node.light_energy = 1.45
	_light_node.omni_range = 4.6 * p_scale
	_light_node.omni_attenuation = 1.5
	_light_node.light_cull_mask = 1
	_light_node.shadow_enabled = false
	add_child(_light_node)


func configure_kinematics(p_kin: Dictionary, p_lifetime: float = -1.0) -> void:
	if p_lifetime > 0.0:
		lifetime = p_lifetime
		max_lifetime = p_lifetime
	if p_kin.is_empty():
		return
	kin = p_kin.duplicate(true)
	kin_mode = String(kin.get("mode", "straight"))
	origin_pos = pos3
	_base_pos = pos3
	init_vel = vel3
	_cached_vel = vel3
	_phase_flag = 0
	_zig_timer = 0.0
	_zig_sign = float(kin.get("zig_sign", 1.0))
	_bounces_left = int(kin.get("bounces", 3))
	_orbit_angle = float(kin.get("angle", 0.0))
	_orbit_radius = float(kin.get("radius", 1.8))
	if kin_mode == "boomerang" or kin_mode == "pendulum_arc":
		piercing = true
	if kin.has("lifetime"):
		var kl: float = float(kin["lifetime"])
		if kl > 0.0:
			lifetime = kl
			max_lifetime = kl


func _queue_radial_split(count: int, spd: float, child_scale: float, child_dmg: int, child_kin: Dictionary = {}) -> void:
	if count <= 0:
		return
	var base_a: float = randf_range(0.0, TAU)
	var is_sph: bool = bool(kin.get("spherical_3d", false)) or bool(child_kin.get("spherical_3d", false))
	var pitch_tiers: Array[float] = [-26.0, 0.0, 28.0]
	for k in range(count):
		var a: float = base_a + float(k) * TAU / float(count)
		var cv: Vector3
		if is_sph:
			if k == 0 and live_target_pos.distance_squared_to(pos3) > 0.25:
				var aim_c: Vector3 = (live_target_pos + Vector3(0.0, 0.85, 0.0)) - pos3
				cv = aim_c.normalized() * maxf(spd, 11.5)
			else:
				var pr: float = deg_to_rad(pitch_tiers[k % pitch_tiers.size()])
				var cp: float = cos(pr)
				cv = Vector3(cos(a) * cp * spd, sin(pr) * spd + float(child_kin.get("launch_vy", 0.0)), sin(a) * cp * spd)
		else:
			cv = Vector3(cos(a) * spd, float(child_kin.get("launch_vy", 0.0)), sin(a) * spd)
		pending_spawns.append({
			"pos": pos3 + Vector3(0.0, 0.15, 0.0),
			"vel": cv,
			"damage": child_dmg,
			"color": glow_color,
			"piercing": bool(child_kin.get("piercing", false)),
			"scale": child_scale,
			"vfx_sheet": custom_sheet_path,
			"kin": child_kin,
			"lifetime": float(child_kin.get("lifetime", 1.8)),
		})


func step(
	delta: float,
	world_map: World3DMap,
	cam: Camera3D = null,
	sun_dir: Vector3 = Vector3(0.3, -0.7, 0.5)
) -> bool:
	age += delta
	lifetime -= delta
	if lifetime <= 0.0:
		if kin_mode == "lingering_mine" and int(kin.get("burst_count", 0)) > 0:
			_queue_radial_split(
				int(kin.get("burst_count", 6)),
				float(kin.get("burst_speed", 11.0)),
				base_scale * 0.78,
				maxi(6, int(round(float(damage) * 0.75)))
			)
		return false

	var gy: float = world_map.get_ground_y(pos3.x, pos3.z)
	var skip_default_ground_kill: bool = false
	var q_scale_pulse: float = 1.0

	match kin_mode:
		"gravity_bounce":
			skip_default_ground_kill = true
			var grav_b: float = float(kin.get("grav", 22.0))
			vel3.y -= grav_b * delta
			pos3 += vel3 * delta
			gy = world_map.get_ground_y(pos3.x, pos3.z)
			if pos3.y <= gy + 0.18 and vel3.y < 0.0:
				if _bounces_left > 0:
					_bounces_left -= 1
					pos3.y = gy + 0.20
					vel3.y = absf(vel3.y) * float(kin.get("restitution", 0.76))
					vel3.x *= 0.94
					vel3.z *= 0.94
					hit_ids.clear()
				else:
					if int(kin.get("splash_count", 0)) > 0:
						_queue_radial_split(int(kin["splash_count"]), float(kin.get("splash_speed", 11.5)), base_scale * 0.74, maxi(6, int(round(float(damage) * 0.72))))
					return false

		"boomerang":
			var out_t: float = float(kin.get("out_time", 0.62))
			var hov_t: float = float(kin.get("hover_time", 0.18))
			if age < out_t:
				var f_out: float = clampf(1.0 - (age / maxf(0.05, out_t)) * 0.72, 0.22, 1.0)
				vel3 = init_vel * f_out
			elif age < out_t + hov_t:
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 9.0))
				q_scale_pulse = 1.15 + 0.12 * sin(age * 24.0)
			else:
				if _phase_flag == 0:
					_phase_flag = 1
					hit_ids.clear()
				var ret_p: Vector3 = kin.get("return_pos", origin_pos)
				var to_ret: Vector3 = ret_p - pos3
				var ret_spd: float = float(kin.get("return_speed", 19.5))
				if to_ret.length() < 1.15 and age > out_t + hov_t + 0.25:
					return false
				var want_v: Vector3 = to_ret.normalized() * ret_spd if to_ret.length_squared() > 0.01 else -init_vel
				vel3 = vel3.lerp(want_v, minf(1.0, delta * 8.5))
			pos3 += vel3 * delta

		"homing":
			var h_del: float = float(kin.get("delay", 0.12))
			var h_dur: float = float(kin.get("homing_dur", 1.85))
			if age >= h_del and age <= h_del + h_dur:
				var aim_t: Vector3 = live_target_pos + Vector3(0.0, float(kin.get("target_y", 0.85)), 0.0)
				var to_t: Vector3 = aim_t - pos3
				if to_t.length_squared() > 0.05:
					var spd_h: float = maxf(4.0, vel3.length())
					var turn: float = float(kin.get("turn_rate", 3.4))
					var new_dir: Vector3 = vel3.normalized().lerp(to_t.normalized(), minf(1.0, delta * turn)).normalized()
					vel3 = new_dir * spd_h
			pos3 += vel3 * delta

		"sine_slither":
			_base_pos += init_vel * delta
			var freq: float = float(kin.get("freq", 8.5))
			var amp: float = float(kin.get("amp", 1.35))
			var ph_o: float = float(kin.get("phase", 0.0))
			var dir_xz := Vector3(init_vel.x, 0.0, init_vel.z)
			dir_xz = dir_xz.normalized() if dir_xz.length_squared() > 0.001 else Vector3.FORWARD
			var perp: Vector3 = Vector3.UP if bool(kin.get("vertical", false)) else Vector3(-dir_xz.z, 0.0, dir_xz.x)
			var prev_p: Vector3 = pos3
			pos3 = _base_pos + perp * (sin(age * freq + ph_o) * amp)
			if delta > 0.0001:
				vel3 = (pos3 - prev_p) / delta

		"spiral_expand":
			skip_default_ground_kill = true
			var ctr: Vector3 = kin.get("center", origin_pos)
			var ang_v: float = float(kin.get("ang_vel", 3.2))
			var rad_v: float = float(kin.get("rad_vel", 2.8))
			_orbit_angle += ang_v * delta
			_orbit_radius = maxf(0.25, _orbit_radius + rad_v * delta)
			var y_base: float = float(kin.get("base_y", origin_pos.y))
			var y_osc: float = float(kin.get("y_osc", 0.0))
			var climb_v: float = float(kin.get("climb_vel", 0.0))
			var prev_sp: Vector3 = pos3
			pos3 = Vector3(
				ctr.x + cos(_orbit_angle) * _orbit_radius,
				y_base + climb_v * age + sin(age * 4.2 + _orbit_angle) * y_osc,
				ctr.z + sin(_orbit_angle) * _orbit_radius
			)
			if delta > 0.0001:
				vel3 = (pos3 - prev_sp) / delta

		"halt_and_snipe":
			var halt_at: float = float(kin.get("halt_at", 0.34))
			var fire_at: float = float(kin.get("fire_at", 0.80))
			if age < halt_at:
				var decel: float = clampf(1.0 - (age / maxf(0.05, halt_at)), 0.08, 1.0)
				vel3 = init_vel * decel
				pos3 += vel3 * delta
			elif age < fire_at:
				vel3 = Vector3.ZERO
				q_scale_pulse = 1.14 + 0.18 * sin(age * 26.0)
				var aim_s: Vector3 = (live_target_pos + Vector3(0.0, 0.85, 0.0)) - pos3
				if aim_s.length_squared() > 0.01:
					_cached_vel = aim_s.normalized() * float(kin.get("snipe_speed", 23.5))
			else:
				if _phase_flag == 0:
					_phase_flag = 1
					if _cached_vel.length_squared() < 1.0:
						var f_aim: Vector3 = (live_target_pos + Vector3(0.0, 0.85, 0.0)) - pos3
						_cached_vel = (f_aim.normalized() if f_aim.length_squared() > 0.01 else Vector3.FORWARD) * float(kin.get("snipe_speed", 23.5))
					vel3 = _cached_vel
				pos3 += vel3 * delta

		"accel_lance":
			var acc: float = float(kin.get("accel", 22.0))
			var max_s: float = float(kin.get("max_speed", 27.0))
			var cur_s: float = vel3.length()
			if cur_s > 0.01:
				vel3 = (vel3 / cur_s) * minf(max_s, cur_s + acc * delta)
			pos3 += vel3 * delta

		"zigzag_bolt":
			_zig_timer += delta
			var z_int: float = maxf(0.08, float(kin.get("interval", 0.22)))
			if _zig_timer >= z_int:
				_zig_timer -= z_int
				var z_ang: float = float(kin.get("angle", 0.78)) * _zig_sign
				_zig_sign = -_zig_sign
				var v_xz := Vector3(vel3.x, 0.0, vel3.z).rotated(Vector3.UP, z_ang)
				vel3 = Vector3(v_xz.x, vel3.y, v_xz.z)
			pos3 += vel3 * delta

		"pendulum_arc":
			skip_default_ground_kill = true
			var piv: Vector3 = kin.get("pivot", origin_pos)
			var a0: float = float(kin.get("a0", 0.0))
			var a1: float = float(kin.get("a1", PI * 1.5))
			var rad_p: float = float(kin.get("radius", 5.2))
			var dur_p: float = maxf(0.15, float(kin.get("dur", 0.75)))
			var u_p: float = clampf(age / dur_p, 0.0, 1.0)
			var cur_a: float = lerpf(a0, a1, u_p)
			var y0_p: float = float(kin.get("base_y", origin_pos.y))
			var y1_p: float = float(kin.get("y1", y0_p))
			var prev_pa: Vector3 = pos3
			pos3 = Vector3(piv.x + cos(cur_a) * rad_p, lerpf(y0_p, y1_p, u_p), piv.z + sin(cur_a) * rad_p)
			if delta > 0.0001:
				vel3 = (pos3 - prev_pa) / delta
			if u_p >= 1.0:
				return false

		"rain_plunge":
			skip_default_ground_kill = true
			var grav_r: float = float(kin.get("grav", 14.0))
			vel3.y -= grav_r * delta
			pos3 += vel3 * delta
			gy = world_map.get_ground_y(pos3.x, pos3.z)
			if pos3.y <= gy + 0.22:
				pos3.y = gy + 0.22
				var sp_c: int = int(kin.get("splash_count", 0))
				if sp_c > 0:
					_queue_radial_split(sp_c, float(kin.get("splash_speed", 11.5)), base_scale * 0.76, maxi(6, int(round(float(damage) * 0.72))))
				return false

		"split_cluster":
			var grav_s: float = float(kin.get("grav", 0.0))
			if grav_s > 0.01:
				vel3.y -= grav_s * delta
			pos3 += vel3 * delta
			gy = world_map.get_ground_y(pos3.x, pos3.z)
			var split_at: float = float(kin.get("split_at", 0.65))
			if age >= split_at or (grav_s > 0.01 and pos3.y <= gy + 0.22):
				var ck: Dictionary = kin.get("child_kin", {})
				_queue_radial_split(
					int(kin.get("count", 6)),
					float(kin.get("child_speed", 12.5)),
					base_scale * 0.78,
					maxi(6, int(round(float(damage) * 0.78))),
					ck
				)
				return false

		"time_freeze_resume":
			var f_at: float = float(kin.get("freeze_at", 0.30))
			var f_dur: float = float(kin.get("freeze_dur", 0.62))
			if age >= f_at and age < f_at + f_dur:
				q_scale_pulse = 1.10 + 0.14 * sin(age * 28.0)
			else:
				if age >= f_at + f_dur and _phase_flag == 0:
					_phase_flag = 1
					vel3 = init_vel * float(kin.get("resume_mult", 1.55))
				pos3 += vel3 * delta

		"lingering_mine":
			skip_default_ground_kill = true
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 5.2))
			pos3 += vel3 * delta
			var rise_v: float = float(kin.get("rise_speed", 0.0))
			if absf(rise_v) > 0.01:
				pos3.y += rise_v * delta
			q_scale_pulse = 1.0 + 0.16 * sin(age * 11.0)

		_:
			pos3 += vel3 * delta

	gy = world_map.get_ground_y(pos3.x, pos3.z)
	if not skip_default_ground_kill:
		if pos3.y < gy + 0.14:
			if vel3.y < -0.6:
				return false
			pos3.y = gy + 0.14
	else:
		pos3.y = maxf(pos3.y, gy + 0.16)
	if pos3.y > gy + 28.0:
		return false

	position = pos3
	_sprite_quad.scale = Vector3.ONE * q_scale_pulse
	_contact_shadow.global_position = Vector3(pos3.x, gy + 0.025, pos3.z)
	var alt: float = maxf(0.0, pos3.y - gy)
	var sh_sc: float = clampf(1.0 - alt * 0.075, 0.25, 1.0)
	_contact_shadow.scale = Vector3(sh_sc, sh_sc, 1.0)
	_contact_shadow.visible = alt < 12.0

	var orient_v: Vector3 = vel3 if vel3.length_squared() > 0.01 else (_cached_vel if _cached_vel.length_squared() > 0.01 else init_vel)
	var horiz_spd: float = Vector2(orient_v.x, orient_v.z).length()
	var facing_yaw: float = atan2(orient_v.x, orient_v.z) if horiz_spd > 0.001 else 0.0
	var flight_pitch: float = atan2(orient_v.y, maxf(0.1, horiz_spd))
	var row: int = 0
	if cam != null:
		var to_c: Vector3 = cam.global_position - global_position
		var h_c: float = Vector2(to_c.x, to_c.z).length()
		if h_c > 0.0001:
			var cam_yaw: float = atan2(to_c.x, to_c.z)
			var cam_r := Vector3(cos(cam_yaw), 0.0, -sin(cam_yaw))
			var dir3: Vector3 = orient_v.normalized() if orient_v.length_squared() > 0.0001 else Vector3.FORWARD
			var roll_sign: float = 1.0 if dir3.dot(cam_r) >= 0.0 else -1.0
			_sprite_quad.rotation_order = EULER_ORDER_YXZ
			_sprite_quad.global_rotation = Vector3(0.0, cam_yaw, clampf(flight_pitch * 0.72 * roll_sign, -0.85, 0.85))
			var rel_deg: float = rad_to_deg(wrapf(facing_yaw - cam_yaw, -PI, PI))
			row = Actor2D3DVisual.yaw_to_row(rel_deg)
	var s_flat := Vector3(sun_dir.x, 0.0, sun_dir.z)
	if s_flat.length_squared() > 0.001:
		_shadow_proxy.global_rotation = Vector3(0.0, atan2(s_flat.x, s_flat.z), 0.0)

	var col: int = int(floor(age * 18.0)) % 6
	_sprite_mat.set_shader_parameter("row_idx", float(row))
	_sprite_mat.set_shader_parameter("col_idx", float(col))
	_shadow_mat.set_shader_parameter("row_idx", float(row))
	_shadow_mat.set_shader_parameter("col_idx", float(col))

	if absf(pos3.x) > World3DMap.WORLD_BOUND or absf(pos3.z) > World3DMap.WORLD_BOUND:
		return false
	return true
