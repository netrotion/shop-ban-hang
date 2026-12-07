class_name Wings2D3DVisual
extends Node3D

## True 2D3D 8-Direction Animated Wing Rig (Godot 4.4 Forward+)
## Uses res://assets/vfx/prop_wings_2d3d_{albedo,normal,emissive}.png (8x8 of 64x64):
##   - Cols 0..3: Tier 1 Starlight Feathered Wings (upstroke -> spread -> mid-down -> tucked)
##   - Cols 4..7: Tier 2 Cosmic Architect Prism Wings (upstroke -> spread -> mid-down -> tucked)
##   - Rows 0..7: Canonical 8 Turnaround Directions matching Actor2D3DVisual
## Renders on Layer 2 with SHADOW_CASTING_SETTING_OFF + sun-facing SHADOWS_ONLY proxy.

const WINGS_SHEET_PREFIX: String = "res://assets/vfx/prop_wings_2d3d"
const WINGS_HFRAMES: int = 8
const WINGS_VFRAMES: int = 8
const DIR_YAWS_DEG: Array[float] = [0.0, -45.0, -90.0, -135.0, 180.0, 135.0, 90.0, 45.0]
const QUAD_SIZE: Vector2 = Vector2(2.0, 2.0)
const FLAP_FPS: float = 11.0

var sprite_quad: MeshInstance3D
var shadow_proxy: MeshInstance3D
var sprite_mat: ShaderMaterial
var shadow_mat: ShaderMaterial

var _anim_time: float = 0.0
var _flap_time: float = 0.0
var _last_row: int = 0
var _last_col: int = 3


func setup() -> void:
	if sprite_quad != null:
		return
	var char_shader: Shader = load("res://shaders/char_2d3d_pbr.gdshader") as Shader
	var qmesh := QuadMesh.new()
	qmesh.size = QUAD_SIZE

	sprite_mat = ShaderMaterial.new()
	sprite_mat.shader = char_shader
	shadow_mat = ShaderMaterial.new()
	shadow_mat.shader = char_shader

	var t_alb: Texture2D = AssetLoader.load_png(WINGS_SHEET_PREFIX + "_albedo.png")
	var t_nrm: Texture2D = AssetLoader.load_png(WINGS_SHEET_PREFIX + "_normal.png")
	var t_emi: Texture2D = AssetLoader.load_png(WINGS_SHEET_PREFIX + "_emissive.png")
	for mat in [sprite_mat, shadow_mat]:
		mat.set_shader_parameter("albedo_sheet", t_alb)
		mat.set_shader_parameter("normal_sheet", t_nrm)
		mat.set_shader_parameter("emissive_sheet", t_emi)
		mat.set_shader_parameter("hframes", float(WINGS_HFRAMES))
		mat.set_shader_parameter("vframes", float(WINGS_VFRAMES))
		mat.set_shader_parameter("col_idx", 3.0)
		mat.set_shader_parameter("row_idx", 0.0)
		mat.set_shader_parameter("normal_strength", 1.05)
		mat.set_shader_parameter("emissive_energy", 2.0)
		mat.set_shader_parameter("defeat_dissolve", 0.0)

	sprite_quad = MeshInstance3D.new()
	sprite_quad.layers = 2
	sprite_quad.mesh = qmesh
	sprite_quad.position = Vector3(0.0, 0.80, 0.0)
	sprite_quad.rotation_order = EULER_ORDER_YXZ
	sprite_quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	sprite_quad.material_override = sprite_mat
	add_child(sprite_quad)

	shadow_proxy = MeshInstance3D.new()
	shadow_proxy.mesh = qmesh
	shadow_proxy.position = Vector3(0.0, 0.80, 0.0)
	shadow_proxy.rotation_order = EULER_ORDER_YXZ
	shadow_proxy.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	shadow_proxy.material_override = shadow_mat
	add_child(shadow_proxy)

	visible = false


func update_wings(
	delta: float,
	wing_tier: int,
	is_flying: bool,
	is_gliding: bool,
	hero_facing_yaw: float,
	cam: Camera3D,
	sun_dir: Vector3,
	hero_skin: String
) -> void:
	if sprite_quad == null or sprite_mat == null:
		return
	if wing_tier <= 0:
		visible = false
		_flap_time = 0.0
		return

	visible = true
	var dt: float = maxf(0.0, delta)
	_anim_time += dt

	var tier_base_col: int = 0 if wing_tier == 1 else 4
	var anim_col: int = 3
	var bob_y: float = 0.0
	var bank_roll_rad: float = 0.0
	if is_flying:
		_flap_time += dt
		anim_col = int(floor(_flap_time * FLAP_FPS)) % 4
		bob_y = sin(_flap_time * FLAP_FPS * PI * 0.5) * 0.026
		bank_roll_rad = sin(_flap_time * FLAP_FPS * PI * 0.5) * 0.036
	elif is_gliding:
		anim_col = 1
		bob_y = sin(_anim_time * 4.5) * 0.018
		bank_roll_rad = sin(_anim_time * 3.2) * 0.045
	else:
		anim_col = 3
		bob_y = sin(_anim_time * 2.8) * 0.012
		bank_roll_rad = 0.0

	var col_idx: int = tier_base_col + anim_col
	_last_col = col_idx

	var root_y: float = 0.80
	var w_scale: float = 1.0
	match hero_skin:
		"hero_unicorn":
			root_y = 1.12
			w_scale = 1.18
		"hero_chiikawa", "hero_hachiware", "hero_usagi", "hero_purin", "hero_courage_eggplant", "hero_tapi_potato", "hero_lollipop_kid", "hero_propeller_hamster":
			root_y = 0.54
			w_scale = 0.90
		_:
			root_y = 0.80
			w_scale = 1.0

	var row: int = 0
	var cam_yaw: float = 0.0
	var quad_tilt_x: float = 0.0
	var anchor_world: Vector3 = global_position + Vector3(0.0, root_y + bob_y, 0.0)
	if cam != null:
		var delta_cam: Vector3 = cam.global_position - anchor_world
		var horiz_dist: float = Vector2(delta_cam.x, delta_cam.z).length()
		if horiz_dist > 0.001:
			cam_yaw = atan2(delta_cam.x, delta_cam.z)
			var elev_rad: float = atan2(delta_cam.y, horiz_dist)
			quad_tilt_x = -clampf((elev_rad - deg_to_rad(8.5)) * 0.35, deg_to_rad(-14.0), deg_to_rad(18.0))
			var rel_deg: float = rad_to_deg(wrapf(hero_facing_yaw - cam_yaw, -PI, PI))
			row = _yaw_to_row(rel_deg)
	_last_row = row

	var cam_basis: Basis = Basis.from_euler(Vector3(quad_tilt_x, cam_yaw, 0.0), EULER_ORDER_YXZ)
	var to_cam_dir: Vector3 = cam_basis.z
	# Put wings behind hero quad on Front/3-4/Side views, and in front of hero quad on Back/Back 3-4 views!
	var depth_off: float = -0.042
	if row == 3 or row == 4 or row == 5:
		depth_off = 0.042
	elif row == 2 or row == 6:
		depth_off = -0.026

	sprite_quad.global_position = anchor_world + to_cam_dir * depth_off
	sprite_quad.global_rotation = Vector3(quad_tilt_x, cam_yaw, bank_roll_rad)
	sprite_quad.scale = Vector3(w_scale, w_scale, 1.0)

	shadow_proxy.global_position = anchor_world
	shadow_proxy.scale = Vector3(w_scale, w_scale, 1.0)
	var shadow_row: int = row
	var s_flat := Vector3(sun_dir.x, 0.0, sun_dir.z)
	if s_flat.length_squared() > 0.001:
		var sun_yaw: float = atan2(s_flat.x, s_flat.z)
		shadow_proxy.global_rotation = Vector3(0.0, sun_yaw, 0.0)
		var sun_rel_deg: float = rad_to_deg(wrapf(hero_facing_yaw - sun_yaw, -PI, PI))
		shadow_row = _yaw_to_row(sun_rel_deg)

	var emi_energy: float = 2.05 if wing_tier == 1 else 2.65
	sprite_mat.set_shader_parameter("col_idx", float(col_idx))
	sprite_mat.set_shader_parameter("row_idx", float(row))
	sprite_mat.set_shader_parameter("emissive_energy", emi_energy)
	sprite_mat.set_shader_parameter("normal_strength", 1.05)

	shadow_mat.set_shader_parameter("col_idx", float(col_idx))
	shadow_mat.set_shader_parameter("row_idx", float(shadow_row))


static func _yaw_to_row(rel_deg: float) -> int:
	var best_idx: int = 0
	var best_err: float = 999.0
	for i in range(DIR_YAWS_DEG.size()):
		var err: float = absf(wrapf(rel_deg - DIR_YAWS_DEG[i], -180.0, 180.0))
		if err < best_err:
			best_err = err
			best_idx = i
	return best_idx
