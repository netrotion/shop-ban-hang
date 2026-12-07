class_name Actor2D3DVisual
extends Node3D

## Reusable True 8-Direction 2D3D Visual Rig for Hero, Mobs & Boss (Godot 4.4 Forward+)
## Mirrors the exact godot_2d3d_studio architecture:
##   1) Camera-yaw-aligned pixel quad on Layer 2 (32 texels/m) with Albedo + 3D Normal + HDR Emissive
##   2) Sun-facing SHADOWS_ONLY proxy casting authentic 3D pixel silhouette shadows on ground & walls!
##   3) Ground contact shadow + optional Layer 1 floor-bounce aura OmniLight3D (never bleaches sprite!)

const DIR_YAWS_DEG: Array[float] = [0.0, -45.0, -90.0, -135.0, 180.0, 135.0, 90.0, 45.0]
const DIR_LABELS: Array[String] = ["FRONT", "3/4", "SIDE", "BACK 3/4", "BACK", "BACK 3/4", "SIDE", "3/4"]

const PITCH_BAND_LEVEL: int = 0   # Rows 0..7   : Góc Ngang Chuẩn (+8.5°)
const PITCH_BAND_TOP: int = 1     # Rows 8..15  : Góc Nghiêng Trên (+28.0°)
const PITCH_BAND_LOW: int = 2     # Rows 16..23 : Góc Nghiêng Dưới (-16.0°)
const ELEV_TOP_DEG: float = 28.5
const ELEV_LOW_DEG: float = -4.0

var facing_yaw: float = 0.0       # World-space facing yaw (0 = +Z toward default camera)
var forced_row: int = -1          # >= 0 locks exact sheet row (0..vframes-1) for showcase!
var forced_col: int = -1          # >= 0 locks exact action column (0..hframes-1) for showcase!
var forced_pitch_band: int = -1   # >= 0 locks pitch band (0=Level, 1=Top, 2=Low) while tracking yaw!
var elev_top_deg: float = ELEV_TOP_DEG
var elev_low_deg: float = ELEV_LOW_DEG
var last_pitch_band: int = 0
var hframes: int = 16
var vframes: int = 8

var sprite_quad: MeshInstance3D
var shadow_proxy: MeshInstance3D
var contact_shadow: MeshInstance3D
var aura_light: OmniLight3D

var sprite_mat: ShaderMaterial
var shadow_mat: ShaderMaterial


func setup(
	sheet_prefix: String,
	quad_size: Vector2,
	quad_y_offset: float,
	p_hframes: int,
	p_vframes: int,
	contact_scale: Vector2,
	p_aura_color: Color = Color.BLACK,
	p_aura_energy: float = 0.0,
	p_aura_range: float = 4.0
) -> void:
	hframes = p_hframes
	vframes = p_vframes
	var char_shader: Shader = load("res://shaders/char_2d3d_pbr.gdshader") as Shader
	var qmesh := QuadMesh.new()
	qmesh.size = quad_size

	sprite_mat = ShaderMaterial.new()
	sprite_mat.shader = char_shader
	shadow_mat = ShaderMaterial.new()
	shadow_mat.shader = char_shader

	sprite_quad = MeshInstance3D.new()
	sprite_quad.layers = 2
	sprite_quad.mesh = qmesh
	sprite_quad.position = Vector3(0.0, quad_y_offset, 0.0)
	sprite_quad.rotation_order = EULER_ORDER_YXZ
	sprite_quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	sprite_quad.material_override = sprite_mat
	add_child(sprite_quad)

	shadow_proxy = MeshInstance3D.new()
	shadow_proxy.mesh = qmesh
	shadow_proxy.position = Vector3(0.0, quad_y_offset, 0.0)
	shadow_proxy.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	shadow_proxy.material_override = shadow_mat
	add_child(shadow_proxy)

	var cmesh := QuadMesh.new()
	cmesh.size = contact_scale
	var cmat := StandardMaterial3D.new()
	cmat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	cmat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	cmat.albedo_texture = AssetLoader.load_png("res://assets/tiles/contact_shadow.png")
	cmat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	contact_shadow = MeshInstance3D.new()
	contact_shadow.mesh = cmesh
	contact_shadow.rotation_degrees = Vector3(-90.0, 0.0, 0.0)
	contact_shadow.position = Vector3(0.0, 0.025, 0.0)
	contact_shadow.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	contact_shadow.material_override = cmat
	add_child(contact_shadow)

	if p_aura_energy > 0.01:
		aura_light = OmniLight3D.new()
		aura_light.light_cull_mask = 1
		aura_light.light_color = p_aura_color
		aura_light.light_energy = p_aura_energy
		aura_light.light_specular = 0.38
		aura_light.omni_range = p_aura_range
		aura_light.omni_attenuation = 1.45
		aura_light.shadow_enabled = false
		aura_light.position = Vector3(0.0, 0.58, 0.18)
		add_child(aura_light)

	set_sheets(sheet_prefix, p_hframes, p_vframes)


func set_sheets(
	sheet_prefix: String,
	p_hframes: int = -1,
	p_vframes: int = -1,
	p_quad_size: Vector2 = Vector2.ZERO,
	p_quad_y: float = -1.0,
	p_contact_scale: Vector2 = Vector2.ZERO
) -> void:
	if p_hframes > 0:
		hframes = p_hframes
	if p_vframes > 0:
		vframes = p_vframes
	if p_quad_size.x > 0.01 and p_quad_size.y > 0.01:
		if sprite_quad != null and sprite_quad.mesh is QuadMesh:
			(sprite_quad.mesh as QuadMesh).size = p_quad_size
		if shadow_proxy != null and shadow_proxy.mesh is QuadMesh:
			(shadow_proxy.mesh as QuadMesh).size = p_quad_size
	if p_quad_y >= 0.0 and sprite_quad != null and shadow_proxy != null:
		sprite_quad.position.y = p_quad_y
		shadow_proxy.position.y = p_quad_y
	if p_contact_scale.x > 0.01 and p_contact_scale.y > 0.01 and contact_shadow != null and contact_shadow.mesh is QuadMesh:
		(contact_shadow.mesh as QuadMesh).size = p_contact_scale
	var t_alb: Texture2D = AssetLoader.load_png(sheet_prefix + "_albedo.png")
	var t_nrm: Texture2D = AssetLoader.load_png(sheet_prefix + "_normal.png")
	var t_emi: Texture2D = AssetLoader.load_png(sheet_prefix + "_emissive.png")
	for m in [sprite_mat, shadow_mat]:
		m.set_shader_parameter("albedo_sheet", t_alb)
		m.set_shader_parameter("normal_sheet", t_nrm)
		m.set_shader_parameter("emissive_sheet", t_emi)
		m.set_shader_parameter("hframes", float(hframes))
		m.set_shader_parameter("vframes", float(vframes))
		m.set_shader_parameter("defeat_dissolve", 0.0)


func set_defeat_dissolve(amount: float, glow_col: Color = Color("#ff6896")) -> void:
	var a_cl: float = clampf(amount, 0.0, 1.0)
	var gv := Vector3(glow_col.r, glow_col.g, glow_col.b)
	for m in [sprite_mat, shadow_mat]:
		if m != null:
			m.set_shader_parameter("defeat_dissolve", a_cl)
			m.set_shader_parameter("defeat_glow_col", gv)


func update_billboard(
	cam: Camera3D,
	sun_dir: Vector3,
	col_idx: int,
	hit_flash: float = 0.0,
	emi_energy: float = 2.9,
	normal_str: float = 1.05
) -> int:
	var row: int = forced_row
	var pitch_band: int = PITCH_BAND_LEVEL
	if cam != null:
		var delta_cam: Vector3 = cam.global_position - sprite_quad.global_position
		var horiz_dist: float = Vector2(delta_cam.x, delta_cam.z).length()
		if horiz_dist > 0.001:
			var cam_yaw: float = atan2(delta_cam.x, delta_cam.z)
			var elev_rad: float = atan2(delta_cam.y, horiz_dist)
			var elev_deg: float = rad_to_deg(elev_rad)
			if vframes >= 24:
				if forced_pitch_band >= 0:
					pitch_band = clampi(forced_pitch_band, 0, 2)
				elif elev_deg >= elev_top_deg:
					pitch_band = PITCH_BAND_TOP
				elif elev_deg <= elev_low_deg:
					pitch_band = PITCH_BAND_LOW
				else:
					pitch_band = PITCH_BAND_LEVEL
			var quad_tilt_x: float = 0.0
			if vframes >= 24 and forced_row < 0:
				quad_tilt_x = -clampf((elev_rad - deg_to_rad(8.5)) * 0.35, deg_to_rad(-14.0), deg_to_rad(18.0))
			sprite_quad.global_rotation = Vector3(quad_tilt_x, cam_yaw, 0.0)
			if row < 0:
				var rel_deg: float = rad_to_deg(wrapf(facing_yaw - cam_yaw, -PI, PI))
				row = pitch_band * 8 + _yaw_to_row(rel_deg)
	if row < 0:
		row = 0
	if forced_row >= 0 and vframes >= 24:
		pitch_band = clampi(row / 8, 0, 2)
	last_pitch_band = pitch_band

	var s_flat := Vector3(sun_dir.x, 0.0, sun_dir.z)
	if s_flat.length_squared() > 0.001:
		shadow_proxy.global_rotation = Vector3(0.0, atan2(s_flat.x, s_flat.z), 0.0)

	sprite_mat.set_shader_parameter("row_idx", float(row))
	sprite_mat.set_shader_parameter("col_idx", float(col_idx))
	sprite_mat.set_shader_parameter("hit_flash", hit_flash)
	sprite_mat.set_shader_parameter("emissive_energy", emi_energy)
	sprite_mat.set_shader_parameter("normal_strength", normal_str)

	shadow_mat.set_shader_parameter("row_idx", float(row % 8))
	shadow_mat.set_shader_parameter("col_idx", float(col_idx))
	return row


func get_pitch_band_label() -> String:
	match last_pitch_band:
		PITCH_BAND_TOP:
			return "Góc Nghiêng Trên (+28°)"
		PITCH_BAND_LOW:
			return "Góc Nghiêng Dưới (-16°)"
		_:
			return "Góc Ngang Chuẩn (+8.5°)"


static func yaw_to_row(rel_deg: float) -> int:
	return _yaw_to_row(rel_deg)


static func _yaw_to_row(rel_deg: float) -> int:
	var best_idx: int = 0
	var best_err: float = 999.0
	for i in range(DIR_YAWS_DEG.size()):
		var err: float = absf(wrapf(rel_deg - DIR_YAWS_DEG[i], -180.0, 180.0))
		if err < best_err:
			best_err = err
			best_idx = i
	return best_idx
