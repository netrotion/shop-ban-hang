class_name BannerFrame3D
extends Node3D

## True 2D3D Ornate Sanctuary Picture Banner Frame (`item_banner_frame` / `banner_frame`).
## Combines:
##   1) 96x96 (3.0m x 3.0m @ 32 texels/m) FILTER_NEAREST Pixel-PBR Ornate Front Frame & Wooden X-Brace Back
##   2) Bloom-safe inner Canvas Quad displaying ANY clipboard-pasted, dropped, picked, or preset image
##   3) Sun-aligned SHADOWS_ONLY silhouette proxy, stepped octagonal ground shadow & warm accent light!

const DEFAULT_SAMPLE_PATH: String = "res://assets/banners/sample_xuan_truong.png"
const PRESET_CREST_PATH: String = "res://assets/banners/preset_sanctuary_crest.png"

var world_pos: Vector3 = Vector3.ZERO
var yaw_deg: float = 0.0
var billboard_mode: bool = false
var fit_mode: int = 0          # 0 = Giữ tỉ lệ (Contain), 1 = Lấp đầy (Cover)
var pixel_mode: bool = false   # false = Sắc nét rõ chữ, true = Pixel Art HD-2D
var image_source_path: String = DEFAULT_SAMPLE_PATH
var image_label: String = "Ảnh Mẫu: Xuân Trường"
var image_size_px: Vector2i = Vector2i(640, 566)
var current_texture: Texture2D = null

var _pivot: Node3D
var _front_quad: MeshInstance3D
var _back_quad: MeshInstance3D
var _canvas_quad: MeshInstance3D
var _canvas_mat: ShaderMaterial
var _shadow_proxy: MeshInstance3D
var _contact_shadow: MeshInstance3D
var _accent_light: OmniLight3D


func setup(pos: Vector3, initial_yaw_deg: float = 0.0, initial_img_path: String = DEFAULT_SAMPLE_PATH) -> void:
	world_pos = pos
	yaw_deg = initial_yaw_deg
	position = pos

	_pivot = Node3D.new()
	_pivot.rotation_degrees = Vector3(0.0, yaw_deg, 0.0)
	add_child(_pivot)

	var frame_shader: Shader = load("res://shaders/char_2d3d_pbr.gdshader") as Shader

	# 1. Front Ornate Pixel-PBR Frame Quad (3.0m x 3.0m, foot_row=4px -> center y = 44/32 = 1.375m)
	var fm := QuadMesh.new()
	fm.size = Vector2(3.0, 3.0)
	var fmat := ShaderMaterial.new()
	fmat.shader = frame_shader
	fmat.set_shader_parameter("albedo_sheet", AssetLoader.load_png("res://assets/stations/banner_frame_front_albedo.png"))
	fmat.set_shader_parameter("normal_sheet", AssetLoader.load_png("res://assets/stations/banner_frame_front_normal.png"))
	fmat.set_shader_parameter("emissive_sheet", AssetLoader.load_png("res://assets/stations/banner_frame_front_emissive.png"))
	fmat.set_shader_parameter("hframes", 1.0)
	fmat.set_shader_parameter("vframes", 1.0)
	fmat.set_shader_parameter("col_idx", 0.0)
	fmat.set_shader_parameter("row_idx", 0.0)
	fmat.set_shader_parameter("normal_strength", 1.15)
	fmat.set_shader_parameter("emissive_energy", 1.65)
	fmat.set_shader_parameter("rim_strength", 0.55)
	_front_quad = MeshInstance3D.new()
	_front_quad.mesh = fm
	_front_quad.position = Vector3(0.0, 1.375, 0.024)
	_front_quad.layers = 2
	_front_quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_front_quad.material_override = fmat
	_pivot.add_child(_front_quad)

	# 2. Inner Bloom-Safe Picture Canvas Quad tucked behind the 55x48px (1.719m x 1.500m) aperture!
	# Centered at y = 51.5 / 32.0 = 1.6094m, slightly oversized (1.79m x 1.57m) so zero edge seam shows.
	var cm := QuadMesh.new()
	cm.size = Vector2(1.79, 1.57)
	var csh: Shader = load("res://shaders/banner_canvas.gdshader") as Shader
	_canvas_mat = ShaderMaterial.new()
	_canvas_mat.shader = csh
	_canvas_mat.set_shader_parameter("frame_size", Vector2(55.0, 48.0))
	_canvas_mat.set_shader_parameter("fit_mode", fit_mode)
	_canvas_mat.set_shader_parameter("pixel_mode", pixel_mode)
	_canvas_mat.set_shader_parameter("inner_margin", 0.022)
	_canvas_mat.set_shader_parameter("paper_brightness", 0.84)
	_canvas_quad = MeshInstance3D.new()
	_canvas_quad.mesh = cm
	_canvas_quad.position = Vector3(0.0, 1.6094, 0.005)
	_canvas_quad.layers = 2
	_canvas_quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_canvas_quad.material_override = _canvas_mat
	_pivot.add_child(_canvas_quad)

	# 3. Rear Solid Honey-Oak X-Brace Frame Quad (faces -Z so walking behind shows authentic wooden easel back!)
	var bmat := ShaderMaterial.new()
	bmat.shader = frame_shader
	bmat.set_shader_parameter("albedo_sheet", AssetLoader.load_png("res://assets/stations/banner_frame_back_albedo.png"))
	bmat.set_shader_parameter("normal_sheet", AssetLoader.load_png("res://assets/stations/banner_frame_back_normal.png"))
	bmat.set_shader_parameter("emissive_sheet", AssetLoader.load_png("res://assets/stations/banner_frame_back_emissive.png"))
	bmat.set_shader_parameter("hframes", 1.0)
	bmat.set_shader_parameter("vframes", 1.0)
	bmat.set_shader_parameter("col_idx", 0.0)
	bmat.set_shader_parameter("row_idx", 0.0)
	bmat.set_shader_parameter("normal_strength", 1.15)
	bmat.set_shader_parameter("emissive_energy", 1.45)
	bmat.set_shader_parameter("rim_strength", 0.50)
	_back_quad = MeshInstance3D.new()
	_back_quad.mesh = fm
	_back_quad.position = Vector3(0.0, 1.375, -0.024)
	_back_quad.rotation_degrees = Vector3(0.0, 180.0, 0.0)
	_back_quad.layers = 2
	_back_quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_back_quad.material_override = bmat
	_pivot.add_child(_back_quad)

	# 4. Solid Sun-Aligned SHADOWS_ONLY Silhouette Proxy (uses solid back albedo so ground shadow has no hollow hole!)
	var sh_mat := StandardMaterial3D.new()
	sh_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	sh_mat.alpha_scissor_threshold = 0.5
	sh_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	sh_mat.albedo_texture = AssetLoader.load_png("res://assets/stations/banner_frame_back_albedo.png")
	sh_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	_shadow_proxy = MeshInstance3D.new()
	_shadow_proxy.mesh = fm
	_shadow_proxy.position = Vector3(0.0, 1.375, 0.0)
	_shadow_proxy.material_override = sh_mat
	_shadow_proxy.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	_pivot.add_child(_shadow_proxy)

	# 5. Stepped Octagonal Pixel Contact Shadow grounded on floor beneath the twin stone bases
	var csm := QuadMesh.new()
	csm.size = Vector2(2.35, 0.85)
	var csmat := StandardMaterial3D.new()
	csmat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	csmat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	csmat.albedo_texture = AssetLoader.load_png("res://assets/tiles/contact_shadow.png")
	csmat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	_contact_shadow = MeshInstance3D.new()
	_contact_shadow.mesh = csm
	_contact_shadow.rotation_degrees = Vector3(-90.0, 0.0, 0.0)
	_contact_shadow.position = Vector3(0.0, 0.024, 0.0)
	_contact_shadow.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_contact_shadow.material_override = csmat
	_pivot.add_child(_contact_shadow)

	# 6. Warm Gallery Accent OmniLight3D (Layer 1 only so it softly lights ground/stone at night without blowing out sprites!)
	_accent_light = OmniLight3D.new()
	_accent_light.position = Vector3(0.0, 2.35, 0.55)
	_accent_light.light_color = Color("#ffe0a6")
	_accent_light.light_energy = 0.52
	_accent_light.light_specular = 0.22
	_accent_light.omni_range = 4.2
	_accent_light.omni_attenuation = 1.4
	_accent_light.light_cull_mask = 1
	_accent_light.shadow_enabled = false
	_pivot.add_child(_accent_light)

	var target_img: String = initial_img_path if initial_img_path != "" else DEFAULT_SAMPLE_PATH
	if not apply_image_path(target_img):
		apply_image_path(DEFAULT_SAMPLE_PATH)


func apply_image_path(path_in: String, custom_label: String = "") -> bool:
	var img: Image = ClipboardImageHelper.load_image_from_file_any(path_in)
	if img == null or img.is_empty():
		return false
	var is_builtin: bool = path_in.begins_with("res://") or path_in.begins_with("user://")
	var pack: Dictionary = ClipboardImageHelper.normalize_and_persist_image(img, "file", not is_builtin)
	if not bool(pack.get("ok", false)):
		return false
	var final_path: String = String(pack["saved_path"]) if String(pack["saved_path"]) != "" else path_in
	var lbl: String = custom_label
	if lbl == "":
		if path_in == DEFAULT_SAMPLE_PATH:
			lbl = "Ảnh Mẫu: Xuân Trường"
		elif path_in == PRESET_CREST_PATH:
			lbl = "Huy Hiệu Thánh Địa Aether"
		else:
			lbl = path_in.get_file()
	_apply_packed_texture(pack, final_path, lbl)
	return true


func apply_raw_image(img: Image, label_text: String = "Ảnh Đã Copy (Clipboard)") -> bool:
	var pack: Dictionary = ClipboardImageHelper.normalize_and_persist_image(img, "clip", true)
	if not bool(pack.get("ok", false)):
		return false
	_apply_packed_texture(pack, String(pack["saved_path"]), label_text)
	return true


func _apply_packed_texture(pack: Dictionary, stored_path: String, label_text: String) -> void:
	var tex: Texture2D = pack["texture"] as Texture2D
	var w: int = int(pack["width"])
	var h: int = int(pack["height"])
	var mat_c: Color = pack.get("mat_color", Color(0.96, 0.95, 0.92))
	current_texture = tex
	image_source_path = stored_path
	image_label = label_text
	image_size_px = Vector2i(w, h)
	if _canvas_mat != null:
		_canvas_mat.set_shader_parameter("banner_tex", tex)
		_canvas_mat.set_shader_parameter("img_size", Vector2(float(w), float(h)))
		_canvas_mat.set_shader_parameter("mat_color", Vector3(mat_c.r, mat_c.g, mat_c.b))


func set_fit_mode(mode: int) -> void:
	fit_mode = clampi(mode, 0, 1)
	if _canvas_mat != null:
		_canvas_mat.set_shader_parameter("fit_mode", fit_mode)


func set_pixel_mode(enabled: bool) -> void:
	pixel_mode = enabled
	if _canvas_mat != null:
		_canvas_mat.set_shader_parameter("pixel_mode", pixel_mode)


func set_yaw_degrees(deg: float) -> void:
	yaw_deg = fposmod(deg + 180.0, 360.0) - 180.0
	if _pivot != null and not billboard_mode:
		_pivot.rotation_degrees = Vector3(0.0, yaw_deg, 0.0)


func rotate_step(delta_deg: float) -> void:
	billboard_mode = false
	set_yaw_degrees(yaw_deg + delta_deg)


func set_billboard_mode(enabled: bool) -> void:
	billboard_mode = enabled
	if not billboard_mode and _pivot != null:
		_pivot.rotation_degrees = Vector3(0.0, yaw_deg, 0.0)


func tick(cam: Camera3D, _sun_dir: Vector3, day_brightness: float = 0.84) -> void:
	if _pivot != null and billboard_mode and cam != null:
		var to_c: Vector3 = cam.global_position - global_position
		if Vector2(to_c.x, to_c.z).length_squared() > 0.001:
			_pivot.rotation.y = atan2(to_c.x, to_c.z)
	if _canvas_mat != null:
		_canvas_mat.set_shader_parameter("paper_brightness", clampf(day_brightness, 0.54, 0.86))


func export_state() -> Dictionary:
	return {
		"kind": "banner_frame",
		"pos": [world_pos.x, world_pos.y, world_pos.z],
		"yaw_deg": yaw_deg,
		"billboard": billboard_mode,
		"fit_mode": fit_mode,
		"pixel_mode": pixel_mode,
		"image_path": image_source_path,
		"image_label": image_label,
	}


func import_state(d: Dictionary) -> void:
	set_yaw_degrees(float(d.get("yaw_deg", 0.0)))
	set_billboard_mode(bool(d.get("billboard", false)))
	set_fit_mode(int(d.get("fit_mode", 0)))
	set_pixel_mode(bool(d.get("pixel_mode", false)))
	var ip: String = String(d.get("image_path", DEFAULT_SAMPLE_PATH))
	var il: String = String(d.get("image_label", ""))
	if ip != "":
		apply_image_path(ip, il)
