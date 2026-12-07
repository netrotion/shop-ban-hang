class_name VfxManager
extends Node3D

signal cinematic_flash_requested(col: Color, peak_alpha: float, duration: float)

## 100% Pixel Low-Poly 3D Combat & Harvesting Game-Feel Manager:
## - Wall-clock safe Hitstop (never locks Engine.time_scale!)
## - Camera Trauma Shake
## - Faceted Low-Poly Crystal/Rock Shards mapped with FILTER_NEAREST pixel textures
## - Crisp Aliased Pixel Floating 3D Damage / Crit / Pickup Labels
## - Scrolling Pixel-Chevron Boss Floor Dash Lane & 10-Sided Faceted Low-Poly Shockwave Rings!

var _hitstop_end_ms: int = 0
var trauma: float = 0.0

var _particles: Array[Dictionary] = []
var _labels: Array[Dictionary] = []
var _shockwaves: Array[Dictionary] = []
var _dash_rings: Array[Dictionary] = []
var _telegraphs: Array[Dictionary] = []
var _pillars: Array[Dictionary] = []
var _afterimages: Array[Dictionary] = []
var _transform_fx: Array[Dictionary] = []
var _defeat_novas: Array[Dictionary] = []
var _defeat_remnants: Array[Dictionary] = []
var _gibs: Array[Dictionary] = []
var _splatters: Array[Dictionary] = []
var _gravestones: Array[Dictionary] = []
var _hazard_lanes: Array[Dictionary] = []
var _aerial_spheres: Array[Dictionary] = []
var _aerial_novas: Array[Dictionary] = []
var _deathrays: Array[Dictionary] = []
var _shackle_chains: Array[Dictionary] = []
var _nihilus_doom_spheres: Array[Dictionary] = []
var _nihilus_supernovas: Array[Dictionary] = []
var _nihilus_portals: Array[Dictionary] = []
var _nihilus_godrays: Array[Dictionary] = []
var _nihilus_hypernovas: Array[Dictionary] = []
var _nihilus_sky_pillars: Array[Dictionary] = []
var _nihilus_debris: Array[Dictionary] = []
var last_erupted_hazards: Array[Dictionary] = []
var active_beam_hazards: Array[Dictionary] = []

var _shard_emi_mesh: ArrayMesh
var _shard_rock_mesh: ArrayMesh
var _sparkle_quad_mesh: QuadMesh
var _facet_tex: Texture2D
var _rock_tex: Texture2D
var _tf_alb: Texture2D
var _tf_nrm: Texture2D
var _tf_emi: Texture2D
var _defeat_nova_alb: Texture2D
var _defeat_nova_nrm: Texture2D
var _defeat_nova_emi: Texture2D
var _sigil_alb: Texture2D
var _sigil_emi: Texture2D
var _sparkle_alb: Texture2D
var _sparkle_emi: Texture2D
var _vfx_sprite_sh: Shader
var _lane_sh: Shader
var _dash_lane_tex: Texture2D
var _deathray_pixel_sh: Shader
var _nihilus_ray_alb: Texture2D
var _nihilus_ray_nrm: Texture2D
var _nihilus_ray_emi: Texture2D
var _nihilus_cap_alb: Texture2D
var _nihilus_cap_nrm: Texture2D
var _nihilus_cap_emi: Texture2D
var _nihilus_cc_alb: Texture2D
var _nihilus_cc_nrm: Texture2D
var _nihilus_cc_emi: Texture2D
var _nihilus_doom_alb: Texture2D
var _nihilus_doom_nrm: Texture2D
var _nihilus_doom_emi: Texture2D
var _nihilus_sigil_tex: Texture2D
var _nihilus_cata_alb: Texture2D
var _nihilus_cata_nrm: Texture2D
var _nihilus_cata_emi: Texture2D
var _nihilus_pillar_alb: Texture2D
var _nihilus_pillar_nrm: Texture2D
var _nihilus_pillar_emi: Texture2D
var _nihilus_debris_alb: Texture2D
var _nihilus_debris_nrm: Texture2D
var _nihilus_debris_emi: Texture2D
var _pixel_font: Font

var _dash_lane: MeshInstance3D
var _dash_lane_mat: ShaderMaterial
var _dash_lane_timer: float = 0.0
var _arena_amb_cd: float = 0.0


func _ready() -> void:
	_shard_emi_mesh = LowPolyMeshKit.make_faceted_octahedron(0.11, 0.16)
	_shard_rock_mesh = LowPolyMeshKit.make_faceted_icosphere(Vector3(0.11, 0.09, 0.11), 0, 0.24, 7)
	_sparkle_quad_mesh = QuadMesh.new()
	_sparkle_quad_mesh.size = Vector2(0.34, 0.34)
	_facet_tex = AssetLoader.load_png("res://assets/vfx/vfx_energy_facet.png")
	_rock_tex = AssetLoader.load_png("res://assets/tiles/cliff_rock_albedo.png")
	_tf_alb = AssetLoader.load_png("res://assets/vfx/vfx_transform_burst_albedo.png")
	_tf_nrm = AssetLoader.load_png("res://assets/vfx/vfx_transform_burst_normal.png")
	_tf_emi = AssetLoader.load_png("res://assets/vfx/vfx_transform_burst_emissive.png")
	_defeat_nova_alb = AssetLoader.load_png("res://assets/vfx/vfx_boss_defeat_nova_albedo.png")
	_defeat_nova_nrm = AssetLoader.load_png("res://assets/vfx/vfx_boss_defeat_nova_normal.png")
	_defeat_nova_emi = AssetLoader.load_png("res://assets/vfx/vfx_boss_defeat_nova_emissive.png")
	_sigil_alb = AssetLoader.load_png("res://assets/vfx/vfx_magic_sigil_albedo.png")
	_sigil_emi = AssetLoader.load_png("res://assets/vfx/vfx_magic_sigil_emissive.png")
	_sparkle_alb = AssetLoader.load_png("res://assets/vfx/vfx_star_sparkle_albedo.png")
	_sparkle_emi = AssetLoader.load_png("res://assets/vfx/vfx_star_sparkle_emissive.png")
	_vfx_sprite_sh = load("res://shaders/vfx_2d3d_sprite.gdshader") as Shader
	_lane_sh = load("res://shaders/pixel_vfx_lane.gdshader") as Shader
	_dash_lane_tex = AssetLoader.load_png("res://assets/vfx/vfx_dash_lane.png")

	_pixel_font = PixelFont.bold()

	# Scrolling Pixel Low-Poly Chevron Hazard Dash Lane (replaces plain translucent pink quad!)
	var lm := QuadMesh.new()
	lm.size = Vector2(1.0, 1.0)
	_dash_lane_mat = ShaderMaterial.new()
	_dash_lane_mat.shader = _lane_sh
	_dash_lane_mat.set_shader_parameter("lane_tex", _dash_lane_tex)
	_dash_lane_mat.set_shader_parameter("tint_color", Color(1.0, 0.42, 0.48, 1.0))
	_dash_lane_mat.set_shader_parameter("tile_v", 6.0)
	_dash_lane_mat.set_shader_parameter("scroll_speed", 3.4)
	_dash_lane_mat.set_shader_parameter("energy", 1.38)
	_dash_lane = MeshInstance3D.new()
	_dash_lane.mesh = lm
	_dash_lane.material_override = _dash_lane_mat
	_dash_lane.visible = false
	_dash_lane.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(_dash_lane)


func trigger_hitstop(duration_ms: int = 38) -> void:
	var now_ms: int = Time.get_ticks_msec()
	_hitstop_end_ms = maxi(_hitstop_end_ms, now_ms + duration_ms)
	Engine.time_scale = 0.08


func add_trauma(amount: float) -> void:
	trauma = clampf(trauma + amount, 0.0, 1.0)


func emit_cinematic_flash(col: Color, peak_alpha: float = 0.28, duration: float = 0.45) -> void:
	cinematic_flash_requested.emit(col, clampf(peak_alpha, 0.0, 0.38), maxf(0.08, duration))


func get_shake_offset(time_acc: float) -> Vector3:
	if trauma <= 0.005:
		return Vector3.ZERO
	var s: float = trauma * trauma * 0.45
	return Vector3(sin(time_acc * 58.0) * s, cos(time_acc * 71.0) * s, 0.0)


func show_floor_dash_lane(from_p: Vector3, to_p: Vector3, width: float = 2.4, duration: float = 0.52) -> void:
	var diff := Vector3(to_p.x - from_p.x, 0.0, to_p.z - from_p.z)
	var dist: float = maxf(1.0, diff.length())
	var mid := Vector3((from_p.x + to_p.x) * 0.5, maxf(from_p.y, to_p.y) + 0.09, (from_p.z + to_p.z) * 0.5)
	var yaw: float = atan2(diff.x, diff.z)
	_dash_lane.position = mid
	_dash_lane.rotation = Vector3(-PI * 0.5, yaw, 0.0)
	_dash_lane.scale = Vector3(width, dist, 1.0)
	_dash_lane_mat.set_shader_parameter("tile_v", maxf(2.0, dist * 0.58))
	_dash_lane.visible = true
	_dash_lane_timer = duration


func spawn_hazard_lane(
	from_p: Vector3,
	to_p: Vector3,
	width: float = 1.8,
	duration: float = 0.65,
	col: Color = Color("#ff4868"),
	damage: int = 0
) -> Dictionary:
	var diff: Vector3 = to_p - from_p
	var dist_xz: float = maxf(0.8, Vector2(diff.x, diff.z).length())
	var dist_3d: float = maxf(0.8, diff.length())
	var mid: Vector3 = (from_p + to_p) * 0.5
	var eff_w: float = maxf(0.45, width)
	var is_3d_beam: bool = absf(diff.y) > 0.30 or maxf(from_p.y, to_p.y) >= 0.70

	var lm := QuadMesh.new()
	lm.size = Vector2(1.0, 1.0)
	var lmat: ShaderMaterial = _dash_lane_mat.duplicate() as ShaderMaterial
	lmat.set_shader_parameter("tint_color", Color(col.r, col.g, col.b, 1.0))
	lmat.set_shader_parameter("tile_v", maxf(2.0, (dist_3d if is_3d_beam else dist_xz) * 0.62))
	lmat.set_shader_parameter("scroll_speed", 6.2 if damage > 0 else 3.4)
	lmat.set_shader_parameter("energy", 1.62 if damage > 0 else 1.24)

	var node_ref: Node3D
	if is_3d_beam:
		var y_ax: Vector3 = diff / dist_3d
		var up_ref: Vector3 = Vector3.FORWARD if absf(y_ax.dot(Vector3.UP)) > 0.94 else Vector3.UP
		var x_ax: Vector3 = up_ref.cross(y_ax).normalized()
		var z_ax: Vector3 = x_ax.cross(y_ax).normalized()
		var beam_root := Node3D.new()
		beam_root.position = mid
		beam_root.basis = Basis(x_ax, y_ax, z_ax)
		add_child(beam_root)

		var q1 := MeshInstance3D.new()
		q1.mesh = lm
		q1.material_override = lmat
		q1.scale = Vector3(eff_w, dist_3d, 1.0)
		q1.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		beam_root.add_child(q1)

		var q2 := MeshInstance3D.new()
		q2.mesh = lm
		q2.material_override = lmat
		q2.rotation = Vector3(0.0, PI * 0.5, 0.0)
		q2.scale = Vector3(eff_w, dist_3d, 1.0)
		q2.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		beam_root.add_child(q2)
		node_ref = beam_root
	else:
		var yaw: float = atan2(diff.x, diff.z)
		var mi := MeshInstance3D.new()
		mi.mesh = lm
		mi.material_override = lmat
		mi.position = Vector3(mid.x, mid.y + 0.12, mid.z)
		mi.rotation = Vector3(-PI * 0.5, yaw, 0.0)
		mi.scale = Vector3(eff_w, dist_xz, 1.0)
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(mi)
		node_ref = mi

	var rec: Dictionary = {
		"node": node_ref,
		"mat": lmat,
		"from": from_p,
		"to": to_p,
		"width": eff_w,
		"damage": damage,
		"life": maxf(0.08, duration),
		"max_life": maxf(0.08, duration),
		"col": col,
		"hit_cds": {},
		"is_3d_beam": is_3d_beam,
	}
	_hazard_lanes.append(rec)
	return rec


func spawn_shockwave_ring(center: Vector3, max_radius: float = 12.0, col: Color = Color("#ff3850"), speed: float = 11.5, harmless: bool = false) -> Dictionary:
	# 10-sided Faceted Low-Poly Crystal Ring (replaces smooth 24-ring TorusMesh!)
	var ring_m: ArrayMesh = LowPolyMeshKit.make_faceted_ring_mesh(0.84, 1.0, 0.24, 10)
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.albedo_texture = _facet_tex
	mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	mat.albedo_color = Color(col.r, col.g, col.b, 0.92)
	mat.emission_enabled = true
	mat.emission_texture = _facet_tex
	mat.emission = col
	mat.emission_energy_multiplier = 1.45
	var mi := MeshInstance3D.new()
	mi.mesh = ring_m
	mi.material_override = mat
	mi.position = center + Vector3(0.0, 0.16, 0.0)
	mi.scale = Vector3(1.0, 0.85, 1.0)
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(mi)
	var sw: Dictionary = {
		"node": mi,
		"mat": mat,
		"center": center,
		"radius": 1.0,
		"max_r": max_radius,
		"speed": speed,
		"hit_player": false,
		"hit_ids": {},
		"harmless": harmless,
	}
	_shockwaves.append(sw)
	return sw


func spawn_dash_ring(pos: Vector3, yaw: float, col: Color = Color("#7ceeff")) -> void:
	var ring_m: ArrayMesh = LowPolyMeshKit.make_faceted_ring_mesh(0.68, 0.96, 0.18, 8)
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.albedo_texture = _facet_tex
	mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	mat.albedo_color = Color(col.r, col.g, col.b, 0.85)
	mat.emission_enabled = true
	mat.emission = col
	mat.emission_energy_multiplier = 1.40
	var mi := MeshInstance3D.new()
	mi.mesh = ring_m
	mi.material_override = mat
	mi.position = pos
	mi.rotation = Vector3(PI * 0.5, yaw, 0.0)
	mi.scale = Vector3(0.45, 0.45, 0.45)
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(mi)
	_dash_rings.append({"node": mi, "mat": mat, "life": 0.24, "max_life": 0.24})


func spawn_ground_telegraph(
	center: Vector3,
	radius: float = 2.1,
	duration: float = 0.85,
	col: Color = Color("#ff3858"),
	damage: int = 24,
	erupt_pillar: bool = true,
	p_sigil_tex_path: String = "",
	p_pillar_height: float = 5.8
) -> Dictionary:
	var outer_m: ArrayMesh = LowPolyMeshKit.make_faceted_ring_mesh(0.84, 1.0, 0.16, 12)
	var inner_m: ArrayMesh = LowPolyMeshKit.make_faceted_ring_mesh(0.06, 1.0, 0.08, 12)

	var o_mat := StandardMaterial3D.new()
	o_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	o_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	o_mat.albedo_texture = _facet_tex
	o_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	o_mat.albedo_color = Color(col.r, col.g, col.b, 0.92)
	o_mat.emission_enabled = true
	o_mat.emission_texture = _facet_tex
	o_mat.emission = col
	o_mat.emission_energy_multiplier = 1.45

	var i_mat := StandardMaterial3D.new()
	i_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	i_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	i_mat.albedo_texture = _facet_tex
	i_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	i_mat.albedo_color = Color(col.r, col.g, col.b, 0.32 if p_sigil_tex_path == "" else 0.22)
	i_mat.emission_enabled = true
	i_mat.emission = col
	i_mat.emission_energy_multiplier = 1.15

	var o_mi := MeshInstance3D.new()
	o_mi.mesh = outer_m
	o_mi.material_override = o_mat
	o_mi.position = center + Vector3(0.0, 0.11, 0.0)
	o_mi.scale = Vector3(radius, 0.75, radius)
	o_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(o_mi)

	var i_mi := MeshInstance3D.new()
	i_mi.mesh = inner_m
	i_mi.material_override = i_mat
	i_mi.position = center + Vector3(0.0, 0.08, 0.0)
	i_mi.scale = Vector3(0.15, 0.5, 0.15)
	i_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(i_mi)

	var sig_mi: MeshInstance3D = null
	var sig_mat: StandardMaterial3D = null
	if p_sigil_tex_path != "":
		var sig_tex: Texture2D = AssetLoader.load_png(p_sigil_tex_path)
		if sig_tex != null:
			var sig_qm := QuadMesh.new()
			sig_qm.size = Vector2(radius * 1.94, radius * 1.94)
			sig_mat = StandardMaterial3D.new()
			sig_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
			sig_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
			sig_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
			sig_mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
			sig_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
			sig_mat.albedo_texture = sig_tex
			sig_mat.albedo_color = Color(1.0, 1.0, 1.0, 0.94)
			sig_mat.emission_enabled = true
			sig_mat.emission_texture = sig_tex
			sig_mat.emission = Color.WHITE.lerp(col, 0.22)
			sig_mat.emission_energy_multiplier = 1.18
			sig_mi = MeshInstance3D.new()
			sig_mi.mesh = sig_qm
			sig_mi.material_override = sig_mat
			sig_mi.position = center + Vector3(0.0, 0.068, 0.0)
			sig_mi.rotation = Vector3(-PI * 0.5, 0.0, 0.0)
			sig_mi.scale = Vector3(0.86, 0.86, 0.86)
			sig_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			add_child(sig_mi)

	var td: Dictionary = {
		"outer": o_mi,
		"inner": i_mi,
		"sigil": sig_mi,
		"sigil_mat": sig_mat,
		"o_mat": o_mat,
		"i_mat": i_mat,
		"center": center,
		"radius": radius,
		"life": maxf(0.05, duration),
		"max_life": maxf(0.05, duration),
		"col": col,
		"damage": damage,
		"erupt_pillar": erupt_pillar,
		"pillar_height": maxf(2.5, p_pillar_height),
	}
	_telegraphs.append(td)
	return td


func spawn_abyssal_pillar(center: Vector3, radius: float = 2.0, col: Color = Color("#ff2e58"), pillar_height: float = 5.8) -> void:
	var ph: float = maxf(2.5, pillar_height)
	var core_m: ArrayMesh = LowPolyMeshKit.make_hex_crystal(maxf(0.45, radius * 0.36), ph, 6)
	var sheath_m: ArrayMesh = LowPolyMeshKit.make_tapered_prism(maxf(0.75, radius * 0.56), maxf(0.28, radius * 0.22), ph * 0.70, 6, 30.0)

	var c_mat := StandardMaterial3D.new()
	c_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	c_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	c_mat.albedo_texture = _facet_tex
	c_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	c_mat.albedo_color = Color(col.r * 0.92, col.g * 0.65, col.b * 0.95, 0.94)
	c_mat.emission_enabled = true
	c_mat.emission_texture = _facet_tex
	c_mat.emission = col
	c_mat.emission_energy_multiplier = 1.65

	var s_mat := StandardMaterial3D.new()
	s_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	s_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	s_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	s_mat.albedo_texture = _facet_tex
	s_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s_mat.albedo_color = Color(col.r, col.g, col.b, 0.52)
	s_mat.emission_enabled = true
	s_mat.emission = col
	s_mat.emission_energy_multiplier = 1.45

	var root_n := Node3D.new()
	root_n.position = center + Vector3(0.0, 0.02, 0.0)
	add_child(root_n)

	var core_mi := MeshInstance3D.new()
	core_mi.mesh = core_m
	core_mi.material_override = c_mat
	core_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root_n.add_child(core_mi)

	var sheath_mi := MeshInstance3D.new()
	sheath_mi.mesh = sheath_m
	sheath_mi.material_override = s_mat
	sheath_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root_n.add_child(sheath_mi)

	root_n.scale = Vector3(1.15, 0.12, 1.15)
	spawn_burst(center + Vector3(0.0, 1.2, 0.0), col, 10, 7.2, true)
	spawn_dash_ring(center + Vector3(0.0, 0.35, 0.0), randf_range(0.0, TAU), col)
	add_trauma(0.18)

	_pillars.append({
		"root": root_n,
		"core": core_mi,
		"sheath": sheath_mi,
		"c_mat": c_mat,
		"s_mat": s_mat,
		"life": 0.48,
		"max_life": 0.48,
	})


func spawn_aerial_sphere_aoe(
	center_3d: Vector3,
	radius: float = 2.6,
	duration: float = 0.72,
	col: Color = Color("#5ce8ff"),
	damage: int = 26,
	ground_y: float = 0.0
) -> Dictionary:
	var rad: float = maxf(1.2, radius)
	var root := Node3D.new()
	root.position = center_3d
	add_child(root)

	var ring_m: ArrayMesh = LowPolyMeshKit.make_faceted_ring_mesh(0.90, 1.0, 0.09, 12)
	var core_m: ArrayMesh = LowPolyMeshKit.make_faceted_icosphere(Vector3.ONE, 1, 0.06, 5)

	var r_mat := StandardMaterial3D.new()
	r_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	r_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	r_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	r_mat.albedo_texture = _facet_tex
	r_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	r_mat.albedo_color = Color(col.r, col.g, col.b, 0.90)
	r_mat.emission_enabled = true
	r_mat.emission_texture = _facet_tex
	r_mat.emission = col
	r_mat.emission_energy_multiplier = 1.48

	var c_mat := StandardMaterial3D.new()
	c_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	c_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	c_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	c_mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
	c_mat.albedo_texture = _facet_tex
	c_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	c_mat.albedo_color = Color(col.r, col.g, col.b, 0.24)
	c_mat.emission_enabled = true
	c_mat.emission = col
	c_mat.emission_energy_multiplier = 1.18

	var ring_a := MeshInstance3D.new()
	ring_a.mesh = ring_m
	ring_a.material_override = r_mat
	ring_a.scale = Vector3(rad, 0.65, rad)
	ring_a.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(ring_a)

	var ring_b := MeshInstance3D.new()
	ring_b.mesh = ring_m
	ring_b.material_override = r_mat
	ring_b.rotation = Vector3(PI * 0.5, 0.0, 0.0)
	ring_b.scale = Vector3(rad, 0.65, rad)
	ring_b.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(ring_b)

	var ring_c := MeshInstance3D.new()
	ring_c.mesh = ring_m
	ring_c.material_override = r_mat
	ring_c.rotation = Vector3(0.0, 0.0, PI * 0.5)
	ring_c.scale = Vector3(rad, 0.65, rad)
	ring_c.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(ring_c)

	var core_mi := MeshInstance3D.new()
	core_mi.mesh = core_m
	core_mi.material_override = c_mat
	core_mi.scale = Vector3.ONE * (rad * 0.16)
	core_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(core_mi)

	var g_mat := StandardMaterial3D.new()
	g_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	g_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	g_mat.albedo_texture = _facet_tex
	g_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	g_mat.albedo_color = Color(col.r, col.g, col.b, 0.44)
	g_mat.emission_enabled = true
	g_mat.emission = col
	g_mat.emission_energy_multiplier = 1.08
	var g_ring := MeshInstance3D.new()
	g_ring.mesh = ring_m
	g_ring.material_override = g_mat
	g_ring.position = Vector3(center_3d.x, ground_y + 0.06, center_3d.z)
	g_ring.scale = Vector3(rad * 0.78, 0.45, rad * 0.78)
	g_ring.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(g_ring)

	var rec: Dictionary = {
		"root": root,
		"ring_a": ring_a,
		"ring_b": ring_b,
		"ring_c": ring_c,
		"core": core_mi,
		"ground_ring": g_ring,
		"r_mat": r_mat,
		"c_mat": c_mat,
		"g_mat": g_mat,
		"center": center_3d,
		"radius": rad,
		"life": maxf(0.08, duration),
		"max_life": maxf(0.08, duration),
		"col": col,
		"damage": damage,
	}
	_aerial_spheres.append(rec)
	return rec


func spawn_aerial_nova_burst(center_3d: Vector3, radius: float = 2.6, col: Color = Color("#5ce8ff")) -> void:
	var rad: float = maxf(1.2, radius)
	var shell_m: ArrayMesh = LowPolyMeshKit.make_faceted_icosphere(Vector3.ONE, 1, 0.08, 11)
	var smat := StandardMaterial3D.new()
	smat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	smat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	smat.cull_mode = BaseMaterial3D.CULL_DISABLED
	smat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
	smat.albedo_texture = _facet_tex
	smat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	smat.albedo_color = Color(col.r, col.g, col.b, 0.78)
	smat.emission_enabled = true
	smat.emission_texture = _facet_tex
	smat.emission = col
	smat.emission_energy_multiplier = 1.72

	var smi := MeshInstance3D.new()
	smi.mesh = shell_m
	smi.material_override = smat
	smi.position = center_3d
	smi.scale = Vector3.ONE * (rad * 0.35)
	smi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(smi)

	spawn_burst(center_3d, col, 12, 7.4, true)
	spawn_dash_ring(center_3d, 0.0, col)
	spawn_dash_ring(center_3d, PI * 0.5, col.lightened(0.20))
	add_trauma(0.14)

	_aerial_novas.append({
		"node": smi,
		"mat": smat,
		"radius": rad,
		"life": 0.36,
		"max_life": 0.36,
	})


func spawn_boss_afterimage(
	tex_sheet: Texture2D,
	hframes: int,
	vframes: int,
	col_i: int,
	row_i: int,
	world_pos: Vector3,
	quad_y: float,
	quad_sz: Vector2,
	cam_yaw: float,
	tint_col: Color = Color("#ff4668"),
	max_life: float = 0.30,
	quad_scale: Vector3 = Vector3.ONE,
	cam_tilt_x: float = 0.0
) -> void:
	if tex_sheet == null:
		return
	var qm := QuadMesh.new()
	qm.size = quad_sz
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
	mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	mat.albedo_texture = tex_sheet
	mat.uv1_scale = Vector3(1.0 / float(maxi(1, hframes)), 1.0 / float(maxi(1, vframes)), 1.0)
	mat.uv1_offset = Vector3(float(col_i) / float(maxi(1, hframes)), float(row_i) / float(maxi(1, vframes)), 0.0)
	mat.albedo_color = Color(tint_col.r, tint_col.g, tint_col.b, 0.68)
	mat.emission_enabled = true
	mat.emission_texture = tex_sheet
	mat.emission = tint_col
	mat.emission_energy_multiplier = 1.25

	var mi := MeshInstance3D.new()
	mi.layers = 2
	mi.mesh = qm
	mi.material_override = mat
	mi.position = world_pos + Vector3(0.0, quad_y, 0.0)
	mi.rotation_order = EULER_ORDER_YXZ
	mi.rotation = Vector3(cam_tilt_x, cam_yaw, 0.0)
	mi.scale = quad_scale
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(mi)

	_afterimages.append({
		"node": mi,
		"mat": mat,
		"life": maxf(0.06, max_life),
		"max_life": maxf(0.06, max_life),
		"base_alpha": 0.68,
	})


func _make_sparkle_mote_mat(col: Color, col_idx: int) -> StandardMaterial3D:
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	mat.alpha_scissor_threshold = 0.42
	mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	mat.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	mat.billboard_keep_scale = true
	mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	mat.albedo_texture = _sparkle_alb
	mat.uv1_scale = Vector3(0.25, 1.0, 1.0)
	mat.uv1_offset = Vector3(float(posmod(col_idx, 4)) * 0.25, 0.0, 0.0)
	var lit_c: Color = col.lightened(0.24)
	mat.albedo_color = Color(lit_c.r, lit_c.g, lit_c.b, 1.0)
	if col_idx != 3:
		mat.emission_enabled = true
		mat.emission_texture = _sparkle_emi
		mat.emission = col
		mat.emission_energy_multiplier = 1.24
	return mat


func spawn_burst(pos: Vector3, col: Color, count: int = 8, speed: float = 4.8, emissive: bool = false) -> void:
	if emissive:
		# Crisp camera-billboarded 16x16 pixel-art star/gem sparkles (replaces cobblestone 3D octahedrons!)
		var mats: Array[StandardMaterial3D] = [
			_make_sparkle_mote_mat(col, 0),
			_make_sparkle_mote_mat(col, 1),
			_make_sparkle_mote_mat(col, 2),
		]
		for i in range(count):
			var mi := MeshInstance3D.new()
			mi.layers = 2
			mi.mesh = _sparkle_quad_mesh
			mi.material_override = mats[i % 3]
			mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			var sc_base: float = randf_range(0.75, 1.32)
			mi.scale = Vector3.ONE * sc_base
			mi.position = pos + Vector3(randf_range(-0.28, 0.28), randf_range(-0.15, 0.35), randf_range(-0.28, 0.28))
			add_child(mi)
			var yaw: float = randf_range(0.0, TAU)
			var spd: float = randf_range(speed * 0.42, speed * 1.05)
			var vel := Vector3(cos(yaw) * spd, randf_range(2.2, speed * 0.95), sin(yaw) * spd)
			_particles.append({
				"node": mi,
				"vel": vel,
				"life": randf_range(0.30, 0.56),
				"max_life": 0.56,
				"gravity": 4.2,
				"base_scale": sc_base,
				"is_billboard": true,
			})
		return

	var mat := StandardMaterial3D.new()
	mat.albedo_color = col
	mat.albedo_texture = _rock_tex
	mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	mat.roughness = 0.72
	for _i in range(count):
		var mi := MeshInstance3D.new()
		mi.mesh = _shard_rock_mesh
		mi.material_override = mat
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		var sc_r: float = randf_range(0.68, 1.38)
		mi.scale = Vector3.ONE * sc_r
		mi.position = pos + Vector3(randf_range(-0.25, 0.25), randf_range(-0.15, 0.35), randf_range(-0.25, 0.25))
		add_child(mi)
		var yaw: float = randf_range(0.0, TAU)
		var spd: float = randf_range(speed * 0.45, speed * 1.15)
		var vel := Vector3(cos(yaw) * spd, randf_range(2.4, speed * 1.1), sin(yaw) * spd)
		_particles.append({
			"node": mi,
			"vel": vel,
			"life": randf_range(0.30, 0.58),
			"max_life": 0.58,
			"gravity": 13.5,
			"base_scale": sc_r,
			"is_billboard": false,
		})


func spawn_transformation_vfx(
	foot_pos: Vector3,
	accent_col: Color,
	secondary_col: Color = Color.WHITE,
	scale_mult: float = 1.0,
	is_first_person: bool = false,
	cam: Camera3D = null,
	initial_progress: float = 0.0
) -> void:
	var prog0: float = clampf(initial_progress, 0.0, 0.92)
	var max_life_sigil: float = 0.56
	var max_life_puff: float = 0.46

	# Layer A: Ground Pixel-Art Octagonal Magic Sigil (crisp 1px dark outline + selective inner glow!)
	var sig_qm := QuadMesh.new()
	sig_qm.size = Vector2(2.55 * scale_mult, 2.55 * scale_mult)
	var sig_mat := StandardMaterial3D.new()
	sig_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	sig_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	sig_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	sig_mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
	sig_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	sig_mat.albedo_texture = _sigil_alb
	var sig_tint: Color = accent_col.lightened(0.18)
	sig_mat.albedo_color = Color(sig_tint.r, sig_tint.g, sig_tint.b, 0.94)
	sig_mat.emission_enabled = true
	sig_mat.emission_texture = _sigil_emi
	sig_mat.emission = accent_col
	sig_mat.emission_energy_multiplier = 1.12
	var sig_mi := MeshInstance3D.new()
	sig_mi.mesh = sig_qm
	sig_mi.material_override = sig_mat
	sig_mi.position = foot_pos + Vector3(0.0, 0.04, 0.0)
	sig_mi.rotation = Vector3(-PI * 0.5, prog0 * 2.6, 0.0)
	var sig_s0: float = lerpf(0.48, 1.18, clampf(prog0 * 1.45, 0.0, 1.0))
	sig_mi.scale = Vector3(sig_s0, sig_s0, sig_s0)
	sig_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(sig_mi)

	# Layer B: Animated 8-Frame True 2D3D Transformation Puff & Starburst (vfx_transform_burst + 3D Normal + HDR Stars!)
	var puff_qm := QuadMesh.new()
	var puff_sz: float = (0.86 if is_first_person else 2.38) * scale_mult
	puff_qm.size = Vector2(puff_sz, puff_sz)
	var puff_mat := ShaderMaterial.new()
	puff_mat.shader = _vfx_sprite_sh
	puff_mat.set_shader_parameter("albedo_sheet", _tf_alb)
	puff_mat.set_shader_parameter("normal_sheet", _tf_nrm)
	puff_mat.set_shader_parameter("emissive_sheet", _tf_emi)
	puff_mat.set_shader_parameter("hframes", 8.0)
	puff_mat.set_shader_parameter("vframes", 1.0)
	puff_mat.set_shader_parameter("col_idx", floor(clampf(prog0 * 8.0, 0.0, 7.0)))
	puff_mat.set_shader_parameter("row_idx", 0.0)
	var puff_tint: Color = accent_col.lightened(0.28)
	var emi_tint: Color = secondary_col.lerp(accent_col, 0.45)
	puff_mat.set_shader_parameter("tint", Color(puff_tint.r, puff_tint.g, puff_tint.b, 1.0))
	puff_mat.set_shader_parameter("emissive_tint", Color(emi_tint.r, emi_tint.g, emi_tint.b, 1.0))
	puff_mat.set_shader_parameter("emissive_energy", 1.38)
	puff_mat.set_shader_parameter("normal_strength", 1.0)

	var puff_mi := MeshInstance3D.new()
	puff_mi.layers = 2
	puff_mi.mesh = puff_qm
	puff_mi.material_override = puff_mat
	puff_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(puff_mi)

	# Layer D: Brief Soft Layer-1 Floor Bounce Aura Light (light_cull_mask = 1 -> never bleaches Layer 2 character quads!)
	var aura_l := OmniLight3D.new()
	aura_l.light_cull_mask = 1
	aura_l.light_color = accent_col
	aura_l.light_energy = 1.35 * (1.0 - prog0)
	aura_l.omni_range = 4.2 * scale_mult
	aura_l.omni_attenuation = 1.5
	aura_l.shadow_enabled = false
	aura_l.position = foot_pos + Vector3(0.0, 0.65 * scale_mult, 0.0)
	add_child(aura_l)

	var fx_rec: Dictionary = {
		"sigil": sig_mi,
		"sigil_mat": sig_mat,
		"puff": puff_mi,
		"puff_mat": puff_mat,
		"light": aura_l,
		"foot_pos": foot_pos,
		"scale_mult": scale_mult,
		"is_fp": is_first_person,
		"elapsed": prog0 * max_life_sigil,
		"max_life": max_life_sigil,
		"puff_life": max_life_puff,
		"base_col": sig_tint,
	}
	_transform_fx.append(fx_rec)
	if cam != null:
		_place_transform_puff(fx_rec, cam)
	else:
		puff_mi.position = foot_pos + Vector3(0.0, 0.96 * scale_mult, 0.18)

	# Layer C: 10 Spiraling Pixel Star-Sparkle & Mini-Puff Motes (vfx_star_sparkle cols 0..3!)
	var m_mats: Array[StandardMaterial3D] = [
		_make_sparkle_mote_mat(accent_col, 0),
		_make_sparkle_mote_mat(secondary_col, 1),
		_make_sparkle_mote_mat(accent_col, 2),
		_make_sparkle_mote_mat(accent_col.lightened(0.22), 3),
	]
	if is_first_person and cam != null:
		# First-Person: peripheral forward halo + lower-right charm sparkles (ZERO near-plane camera clipping!)
		var fp_depth: float = 1.42
		var hh: float = fp_depth * tan(deg_to_rad(clampf(cam.fov, 25.0, 120.0) * 0.5))
		var vp_s: Vector2 = cam.get_viewport().get_visible_rect().size
		var asp: float = vp_s.x / maxf(1.0, vp_s.y)
		var hw: float = hh * clampf(asp, 1.0, 3.6)
		var cb: Basis = cam.global_basis
		var cpos: Vector3 = cam.global_position
		for mi_i in range(10):
			var mi := MeshInstance3D.new()
			mi.layers = 2
			mi.mesh = _sparkle_quad_mesh
			mi.material_override = m_mats[mi_i % 4]
			mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			var sc_fp: float = (0.52 + (mi_i % 3) * 0.14) * (hh / 0.96)
			mi.scale = Vector3.ONE * sc_fp
			var local_p: Vector3
			var local_v: Vector3
			if mi_i < 6:
				# 6 sparkles bursting gracefully around the lower-right transforming paw & charm!
				var a_c: float = float(mi_i) * (TAU / 6.0) + 0.35
				var rad_c: float = (0.14 + 0.10 * float(mi_i % 2)) * hh
				local_p = Vector3(hw * 0.54 + cos(a_c) * rad_c, -hh * 0.16 + sin(a_c) * rad_c, -fp_depth)
				local_v = Vector3(cos(a_c) * 0.85, sin(a_c) * 0.85 + 0.55, -0.35) * (hh / 0.96)
			else:
				# 4 gentle peripheral starlight motes framing the outer screen edges!
				var side_s: float = -1.0 if (mi_i % 2 == 0) else 1.0
				var vy_f: float = -0.36 + 0.38 * float((mi_i - 6) / 2)
				local_p = Vector3(side_s * hw * randf_range(0.55, 0.84), hh * vy_f, -fp_depth * randf_range(1.02, 1.18))
				local_v = Vector3(side_s * 0.25, randf_range(0.55, 1.15), -0.15) * (hh / 0.96)
			mi.position = cpos + cb * (local_p + local_v * (prog0 * 0.24))
			add_child(mi)
			var life_fp: float = maxf(0.14, randf_range(0.42, 0.62) * (1.0 - prog0 * 0.55))
			_particles.append({
				"node": mi,
				"vel": cb * local_v,
				"life": life_fp,
				"max_life": 0.62,
				"gravity": -0.45,
				"base_scale": sc_fp,
				"is_billboard": true,
			})
	else:
		# Third-Person: spiraling vertical ring of crisp pixel stars & cute cloud-puff motes around the hero!
		var n_motes: int = 10 if scale_mult <= 1.4 else 14
		for mi_i in range(n_motes):
			var ang: float = float(mi_i) * (TAU / float(n_motes)) + prog0 * 1.8
			var rad: float = (0.62 + 0.38 * float(mi_i % 2) + prog0 * 0.45) * scale_mult
			var y_off: float = (0.38 + 0.88 * (float(mi_i % 4) / 3.0) + prog0 * 0.72) * scale_mult
			var mi := MeshInstance3D.new()
			mi.layers = 2
			mi.mesh = _sparkle_quad_mesh
			mi.material_override = m_mats[mi_i % 4]
			mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			var sc_m: float = (0.85 + 0.32 * float(mi_i % 3) * 0.5) * scale_mult
			mi.scale = Vector3.ONE * sc_m
			mi.position = foot_pos + Vector3(cos(ang) * rad, y_off, sin(ang) * rad)
			add_child(mi)
			var out_spd: float = (1.15 + 0.45 * float(mi_i % 2)) * scale_mult
			var vel := Vector3(cos(ang) * out_spd - sin(ang) * 0.85, (1.85 + 0.55 * float(mi_i % 3)) * scale_mult, sin(ang) * out_spd + cos(ang) * 0.85)
			var life_m: float = maxf(0.16, randf_range(0.46, 0.68) * (1.0 - prog0 * 0.5))
			_particles.append({
				"node": mi,
				"vel": vel,
				"life": life_m,
				"max_life": 0.68,
				"gravity": -0.35,
				"base_scale": sc_m,
				"is_billboard": true,
			})


func _place_transform_puff(fx: Dictionary, cam: Camera3D) -> void:
	if cam == null:
		return
	var puff_mi: MeshInstance3D = fx["puff"]
	if puff_mi == null or not is_instance_valid(puff_mi):
		return
	var is_fp: bool = bool(fx["is_fp"])
	var sc_m: float = float(fx["scale_mult"])
	if is_fp:
		var fp_z: float = 0.88
		var hh: float = fp_z * tan(deg_to_rad(clampf(cam.fov, 25.0, 120.0) * 0.5))
		var vp_s: Vector2 = cam.get_viewport().get_visible_rect().size
		var asp: float = vp_s.x / maxf(1.0, vp_s.y)
		var hw: float = hh * clampf(asp, 1.0, 3.6)
		var fov_sc: float = hh / 0.593568
		puff_mi.global_position = cam.global_position + cam.global_basis * Vector3(hw * 0.54, -hh * 0.16, -fp_z)
		puff_mi.global_basis = cam.global_basis
		puff_mi.scale = Vector3.ONE * (fov_sc * 0.92)
	else:
		var fp: Vector3 = fx["foot_pos"]
		var dc := Vector3(cam.global_position.x - fp.x, 0.0, cam.global_position.z - fp.z)
		var yaw: float = atan2(dc.x, dc.z) if dc.length_squared() > 0.0001 else 0.0
		var dir_xz: Vector3 = dc.normalized() if dc.length_squared() > 0.0001 else Vector3(0.0, 0.0, 1.0)
		puff_mi.position = fp + Vector3(0.0, 0.98 * sc_m, 0.0) + dir_xz * (0.22 * sc_m)
		puff_mi.rotation = Vector3(0.0, yaw, 0.0)


func sync_camera_vfx(cam: Camera3D) -> void:
	if cam == null:
		return
	for fx in _transform_fx:
		_place_transform_puff(fx, cam)
	for dn in _defeat_novas:
		_place_defeat_nova_quad(dn, cam)
	for dr in _deathrays:
		_orient_deathray_caps(dr, cam)
	for sc in _shackle_chains:
		_update_shackle_chain_links(sc, 0.0, cam)
	for ds in _nihilus_doom_spheres:
		var sp_mi: MeshInstance3D = ds.get("sphere_mi", null) as MeshInstance3D
		if sp_mi != null and is_instance_valid(sp_mi):
			var sc_s: float = float(ds.get("current_scale", 1.0))
			sp_mi.global_basis = cam.global_basis
			sp_mi.scale = Vector3.ONE * sc_s
	for sn in _nihilus_supernovas:
		var sn_mi: MeshInstance3D = sn.get("node", null) as MeshInstance3D
		if sn_mi != null and is_instance_valid(sn_mi):
			var sc_n: float = float(sn.get("current_scale", 1.0))
			sn_mi.global_basis = cam.global_basis
			sn_mi.scale = Vector3.ONE * sc_n
	_sync_nihilus_apocalypse_billboards(cam)


func _place_defeat_nova_quad(dn: Dictionary, cam: Camera3D) -> void:
	if cam == null:
		return
	var qn: MeshInstance3D = dn.get("quad", null) as MeshInstance3D
	if qn == null or not is_instance_valid(qn):
		return
	var ctr: Vector3 = dn["center"]
	var dc := Vector3(cam.global_position.x - ctr.x, 0.0, cam.global_position.z - ctr.z)
	var yaw: float = atan2(dc.x, dc.z) if dc.length_squared() > 0.0001 else 0.0
	var dir_xz: Vector3 = dc.normalized() if dc.length_squared() > 0.0001 else Vector3(0.0, 0.0, 1.0)
	qn.position = ctr + dir_xz * 0.42
	qn.rotation = Vector3(0.0, yaw, 0.0)


func spawn_boss_defeat_nova(
	center: Vector3,
	primary_col: Color,
	secondary_col: Color,
	scale_mult: float = 1.0,
	cam: Camera3D = null,
	initial_progress: float = 0.0
) -> void:
	var prog0: float = clampf(initial_progress, 0.0, 0.90)
	var max_life: float = 0.96

	# 1. Layer-2 8-Frame True 2D3D Boss Soul-Crown Supernova Sprite (96x96)!
	var qm := QuadMesh.new()
	var sz: float = 4.9 * scale_mult
	qm.size = Vector2(sz, sz)
	var qmat := ShaderMaterial.new()
	qmat.shader = _vfx_sprite_sh
	qmat.set_shader_parameter("albedo_sheet", _defeat_nova_alb)
	qmat.set_shader_parameter("normal_sheet", _defeat_nova_nrm)
	qmat.set_shader_parameter("emissive_sheet", _defeat_nova_emi)
	qmat.set_shader_parameter("hframes", 8.0)
	qmat.set_shader_parameter("vframes", 1.0)
	qmat.set_shader_parameter("col_idx", floor(clampf(prog0 * 8.0, 0.0, 7.0)))
	qmat.set_shader_parameter("row_idx", 0.0)
	var lt_col: Color = primary_col.lightened(0.24)
	var em_col: Color = secondary_col.lerp(primary_col, 0.35)
	qmat.set_shader_parameter("tint", Color(lt_col.r, lt_col.g, lt_col.b, 1.0))
	qmat.set_shader_parameter("emissive_tint", Color(em_col.r, em_col.g, em_col.b, 1.0))
	qmat.set_shader_parameter("emissive_energy", 1.58)
	qmat.set_shader_parameter("normal_strength", 1.0)

	var qmi := MeshInstance3D.new()
	qmi.layers = 2
	qmi.mesh = qm
	qmi.material_override = qmat
	qmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(qmi)

	# 2. Ascending 3D Faceted Soul-Pillar Beam shooting skyward!
	var beam_root := Node3D.new()
	beam_root.position = Vector3(center.x, maxf(0.02, center.y - 1.15), center.z)
	add_child(beam_root)

	var core_m: ArrayMesh = LowPolyMeshKit.make_hex_crystal(0.56 * scale_mult, 7.6 * scale_mult, 6)
	var sheath_m: ArrayMesh = LowPolyMeshKit.make_tapered_prism(0.98 * scale_mult, 0.32 * scale_mult, 5.4 * scale_mult, 6, 30.0)

	var b_cmat := StandardMaterial3D.new()
	b_cmat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	b_cmat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	b_cmat.albedo_texture = _facet_tex
	b_cmat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	b_cmat.albedo_color = Color(em_col.r, em_col.g, em_col.b, 0.92)
	b_cmat.emission_enabled = true
	b_cmat.emission_texture = _facet_tex
	b_cmat.emission = em_col
	b_cmat.emission_energy_multiplier = 1.65

	var b_smat := StandardMaterial3D.new()
	b_smat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	b_smat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	b_smat.cull_mode = BaseMaterial3D.CULL_DISABLED
	b_smat.albedo_texture = _facet_tex
	b_smat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	b_smat.albedo_color = Color(primary_col.r, primary_col.g, primary_col.b, 0.48)
	b_smat.emission_enabled = true
	b_smat.emission = primary_col
	b_smat.emission_energy_multiplier = 1.42

	var core_mi := MeshInstance3D.new()
	core_mi.mesh = core_m
	core_mi.material_override = b_cmat
	core_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	beam_root.add_child(core_mi)

	var sheath_mi := MeshInstance3D.new()
	sheath_mi.mesh = sheath_m
	sheath_mi.material_override = b_smat
	sheath_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	beam_root.add_child(sheath_mi)

	# 3. Layer-1 Floor Bounce Light (never bleaches Layer-2 sprites!)
	var nova_l := OmniLight3D.new()
	nova_l.light_cull_mask = 1
	nova_l.light_color = primary_col
	nova_l.light_energy = 2.6 * (1.0 - prog0)
	nova_l.omni_range = 10.5 * scale_mult
	nova_l.omni_attenuation = 1.4
	nova_l.shadow_enabled = false
	nova_l.position = center + Vector3(0.0, 0.5, 0.0)
	add_child(nova_l)

	# 4. Dual Harmless Celebratory Shockwaves + Starlight Shower
	var g_pos := Vector3(center.x, maxf(0.0, center.y - 1.15), center.z)
	spawn_shockwave_ring(g_pos, 15.5 * scale_mult, primary_col, 13.5, true)
	spawn_shockwave_ring(g_pos, 11.5 * scale_mult, secondary_col, 10.2, true)
	spawn_burst(center, primary_col, 16, 9.4, true)
	spawn_burst(center + Vector3(0.0, 0.5, 0.0), secondary_col, 14, 8.0, true)

	var rec: Dictionary = {
		"quad": qmi,
		"qmat": qmat,
		"beam": beam_root,
		"core": core_mi,
		"sheath": sheath_mi,
		"b_cmat": b_cmat,
		"b_smat": b_smat,
		"light": nova_l,
		"center": center,
		"elapsed": prog0 * max_life,
		"max_life": max_life,
	}
	_defeat_novas.append(rec)
	if cam != null:
		_place_defeat_nova_quad(rec, cam)
	else:
		qmi.position = center + Vector3(0.0, 0.0, 0.42)


func spawn_boss_defeat_remnant(
	foot_pos: Vector3,
	primary_col: Color,
	secondary_col: Color,
	boss_tag: String,
	duration: float = 7.5,
	initial_elapsed: float = 0.0
) -> void:
	var root := Node3D.new()
	root.position = foot_pos
	add_child(root)

	# 1. Glowing Pixel Magic Sigil on arena ground
	var sig_qm := QuadMesh.new()
	sig_qm.size = Vector2(2.85, 2.85)
	var sig_mat := StandardMaterial3D.new()
	sig_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	sig_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	sig_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	sig_mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
	sig_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	sig_mat.albedo_texture = _sigil_alb
	var sig_c: Color = primary_col.lightened(0.18)
	sig_mat.albedo_color = Color(sig_c.r, sig_c.g, sig_c.b, 0.88)
	sig_mat.emission_enabled = true
	sig_mat.emission_texture = _sigil_emi
	sig_mat.emission = primary_col
	sig_mat.emission_energy_multiplier = 1.15
	var sig_mi := MeshInstance3D.new()
	sig_mi.mesh = sig_qm
	sig_mi.material_override = sig_mat
	sig_mi.position = Vector3(0.0, 0.045, 0.0)
	sig_mi.rotation = Vector3(-PI * 0.5, initial_elapsed * 0.8, 0.0)
	sig_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(sig_mi)

	# 2. Faceted 8-Sided Obsidian-Stone Cracked Pedestal Ring
	var ped_m: ArrayMesh = LowPolyMeshKit.make_faceted_ring_mesh(0.56, 1.08, 0.22, 8)
	var ped_mat := StandardMaterial3D.new()
	ped_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	ped_mat.albedo_texture = _rock_tex
	ped_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	ped_mat.albedo_color = Color(0.24, 0.20, 0.32, 0.96)
	ped_mat.roughness = 0.78
	var ped_mi := MeshInstance3D.new()
	ped_mi.mesh = ped_m
	ped_mi.material_override = ped_mat
	ped_mi.position = Vector3(0.0, 0.11, 0.0)
	ped_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(ped_mi)

	# 3. Floating Spinning 3D Soul-Crystal Core + Counter-Rotating Halo Ring
	var core_m: ArrayMesh = LowPolyMeshKit.make_faceted_octahedron(0.36, 0.58)
	var core_mat := StandardMaterial3D.new()
	core_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	core_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	core_mat.albedo_texture = _facet_tex
	core_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	var c_lit: Color = secondary_col.lightened(0.20)
	core_mat.albedo_color = Color(c_lit.r, c_lit.g, c_lit.b, 0.96)
	core_mat.emission_enabled = true
	core_mat.emission_texture = _facet_tex
	core_mat.emission = secondary_col
	core_mat.emission_energy_multiplier = 1.48
	var core_mi := MeshInstance3D.new()
	core_mi.mesh = core_m
	core_mi.material_override = core_mat
	core_mi.position = Vector3(0.0, 0.95, 0.0)
	core_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(core_mi)

	var halo_m: ArrayMesh = LowPolyMeshKit.make_faceted_ring_mesh(0.62, 0.74, 0.09, 8)
	var halo_mat := StandardMaterial3D.new()
	halo_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	halo_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	halo_mat.albedo_texture = _facet_tex
	halo_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	halo_mat.albedo_color = Color(primary_col.r, primary_col.g, primary_col.b, 0.90)
	halo_mat.emission_enabled = true
	halo_mat.emission = primary_col
	halo_mat.emission_energy_multiplier = 1.35
	var halo_mi := MeshInstance3D.new()
	halo_mi.mesh = halo_m
	halo_mi.material_override = halo_mat
	halo_mi.position = Vector3(0.0, 0.95, 0.0)
	halo_mi.rotation = Vector3(deg_to_rad(28.0), 0.0, deg_to_rad(14.0))
	halo_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(halo_mi)

	# 4. Crisp Floating Victory Relic Tag
	var lbl := Label3D.new()
	lbl.text = "★ CHIẾN TÍCH: " + boss_tag.to_upper() + " ★"
	lbl.font = _pixel_font
	lbl.font_size = 12
	lbl.pixel_size = 0.022
	lbl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	lbl.modulate = Color("#ffe878")
	lbl.outline_size = 3
	lbl.outline_modulate = Color(0.05, 0.03, 0.10, 0.98)
	lbl.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	lbl.no_depth_test = true
	lbl.position = Vector3(0.0, 1.85, 0.0)
	root.add_child(lbl)

	# 5. Soft Layer-1 Floor Bounce Aura Light
	var rem_l := OmniLight3D.new()
	rem_l.light_cull_mask = 1
	rem_l.light_color = primary_col
	rem_l.light_energy = 1.45
	rem_l.omni_range = 5.6
	rem_l.omni_attenuation = 1.45
	rem_l.shadow_enabled = false
	rem_l.position = Vector3(0.0, 0.72, 0.0)
	root.add_child(rem_l)

	_defeat_remnants.append({
		"root": root,
		"sigil": sig_mi,
		"sigil_mat": sig_mat,
		"ped_mat": ped_mat,
		"core": core_mi,
		"core_mat": core_mat,
		"halo": halo_mi,
		"halo_mat": halo_mat,
		"label": lbl,
		"light": rem_l,
		"primary_col": primary_col,
		"secondary_col": secondary_col,
		"elapsed": clampf(initial_elapsed, 0.0, maxf(0.1, duration - 0.1)),
		"max_life": maxf(1.5, duration),
		"mote_cd": 0.12,
	})


func clear_hostile_telegraphs() -> void:
	_dash_lane_timer = 0.0
	if _dash_lane != null:
		_dash_lane.visible = false
	for sw in _shockwaves:
		sw["harmless"] = true
	for td in _telegraphs:
		var n5a: Node = td.get("outer", null)
		if n5a != null and is_instance_valid(n5a):
			n5a.queue_free()
		var n5b: Node = td.get("inner", null)
		if n5b != null and is_instance_valid(n5b):
			n5b.queue_free()
		var n5c: Node = td.get("sigil", null)
		if n5c != null and is_instance_valid(n5c):
			n5c.queue_free()
	_telegraphs.clear()
	_clear_deathrays()
	_clear_shackle_chains()
	_clear_nihilus_doom_fx()
	var abi: int = active_beam_hazards.size() - 1
	while abi >= 0:
		if bool(active_beam_hazards[abi].get("is_deathray", false)):
			active_beam_hazards.remove_at(abi)
		abi -= 1
	last_erupted_hazards.clear()


static func _get_skin_gib_palette(skin_id: String) -> Array[Color]:
	# Returns [head_col, torso_col, limb_col, accent_col] for high-graphics 3D skin-matched death gibs!
	match skin_id:
		"hero_unicorn":
			return [Color("#f5f0ff"), Color("#e8dcf8"), Color("#ff98d4"), Color("#6cf2dc")]
		"hero_chiikawa":
			return [Color("#fff7fa"), Color("#f2ecf8"), Color("#ffb8d2"), Color("#ffd4e8")]
		"hero_hachiware":
			return [Color("#54b8f5"), Color("#f8f9ff"), Color("#eef2fc"), Color("#ff9ec4")]
		"hero_usagi":
			return [Color("#ffea98"), Color("#f5d472"), Color("#ffd882"), Color("#ff9eb8")]
		"hero_purin":
			return [Color("#ffdf78"), Color("#f0c654"), Color("#e5b444"), Color("#783622")]
		"hero_courage_eggplant":
			return [Color("#f5a6dc"), Color("#c994e8"), Color("#eb9ad8"), Color("#241c34")]
		"hero_tapi_potato":
			return [Color("#fff0b5"), Color("#ee6aa8"), Color("#f5df9b"), Color("#ffe272")]
		"hero_lollipop_kid":
			return [Color("#ffffff"), Color("#f54251"), Color("#ffe470"), Color("#9dd0f5")]
		"hero_propeller_hamster":
			return [Color("#ffeed4"), Color("#ff828b"), Color("#d4f2a5"), Color("#fae086")]
		"hero_vanguard":
			return [Color("#7c8cb4"), Color("#c82e46"), Color("#526082"), Color("#f8c852")]
		_:
			return [Color("#e8b08a"), Color("#2a688c"), Color("#7c4e36"), Color("#5ce8ff")]


func _spawn_splatter_decal(pos: Vector3, col: Color, radius_sc: float = 0.42) -> void:
	while _splatters.size() >= 64:
		var old_s: Dictionary = _splatters.pop_front()
		var old_n: Node = old_s.get("node", null)
		if old_n != null and is_instance_valid(old_n):
			old_n.queue_free()
	var qm := QuadMesh.new()
	qm.size = Vector2(radius_sc, radius_sc * randf_range(0.75, 1.15))
	var mat := StandardMaterial3D.new()
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.albedo_texture = AssetLoader.load_png("res://assets/tiles/contact_shadow.png")
	mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	mat.albedo_color = Color(col.r, col.g, col.b, 0.84)
	var mi := MeshInstance3D.new()
	mi.mesh = qm
	mi.material_override = mat
	mi.rotation = Vector3(-PI * 0.5, randf_range(0.0, TAU), 0.0)
	mi.position = Vector3(pos.x, pos.y + 0.032 + float(_splatters.size() % 5) * 0.002, pos.z)
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(mi)
	_splatters.append({"node": mi, "mat": mat, "life": 11.0, "max_life": 11.0})


func spawn_player_death_gibs(pos: Vector3, skin_id: String, ground_y: float = 0.0) -> void:
	# High-graphics True 2D3D / Low-Poly Pixel-PBR Anatomical Body-Fragment Gibs Scatter!
	var pal: Array[Color] = _get_skin_gib_palette(skin_id)
	var crimson_core := Color("#d91e36")
	var crimson_bright := Color("#ff3b56")

	# Dramatic death shockwave ring (harmless) + crimson burst + brief impact flash light
	spawn_shockwave_ring(Vector3(pos.x, ground_y, pos.z), 4.6, crimson_bright, 10.5, true)
	spawn_burst(pos + Vector3(0.0, 0.92, 0.0), crimson_bright, 14, 7.2, true)
	spawn_burst(pos + Vector3(0.0, 0.98, 0.0), pal[0], 8, 5.8, false)
	_spawn_splatter_decal(Vector3(pos.x, ground_y, pos.z), crimson_core, 1.05)

	var fl := OmniLight3D.new()
	fl.light_color = crimson_bright
	fl.light_energy = 2.6
	fl.omni_range = 6.5
	fl.light_cull_mask = 1
	fl.shadow_enabled = false
	fl.position = pos + Vector3(0.0, 1.1, 0.0)
	add_child(fl)
	_gibs.append({
		"is_light_only": true,
		"node": fl,
		"life": 0.48,
		"max_life": 0.48,
	})

	# 14 Sculpted 3D Anatomical Chunks: Head, Torso, 2 Arms, 2 Legs, 2 Ears/Armor Crests + 6 Visceral Crimson Shards!
	var specs: Array[Dictionary] = [
		{"kind": "head", "mesh": LowPolyMeshKit.make_faceted_icosphere(Vector3(0.24, 0.22, 0.23), 1, 0.08, 11), "col": pal[0], "y0": 1.32, "spd": 3.4, "vy": 8.8, "emi": 0.14},
		{"kind": "torso", "mesh": LowPolyMeshKit.make_chiseled_box(Vector3(0.36, 0.34, 0.26), 0.07), "col": pal[1], "y0": 0.86, "spd": 2.8, "vy": 7.4, "emi": 0.12},
		{"kind": "arm_l", "mesh": LowPolyMeshKit.make_tapered_prism(0.095, 0.075, 0.36, 6), "col": pal[2], "y0": 0.98, "spd": 5.2, "vy": 7.6, "emi": 0.10},
		{"kind": "arm_r", "mesh": LowPolyMeshKit.make_tapered_prism(0.095, 0.075, 0.36, 6), "col": pal[2], "y0": 0.98, "spd": 5.4, "vy": 8.0, "emi": 0.10},
		{"kind": "leg_l", "mesh": LowPolyMeshKit.make_tapered_prism(0.11, 0.085, 0.38, 6), "col": pal[2].darkened(0.08), "y0": 0.44, "spd": 4.4, "vy": 6.4, "emi": 0.08},
		{"kind": "leg_r", "mesh": LowPolyMeshKit.make_tapered_prism(0.11, 0.085, 0.38, 6), "col": pal[2].darkened(0.08), "y0": 0.44, "spd": 4.8, "vy": 6.8, "emi": 0.08},
		{"kind": "crest_l", "mesh": LowPolyMeshKit.make_chiseled_box(Vector3(0.22, 0.14, 0.16), 0.04), "col": pal[3], "y0": 1.48, "spd": 5.8, "vy": 9.2, "emi": 0.28},
		{"kind": "crest_r", "mesh": LowPolyMeshKit.make_chiseled_box(Vector3(0.22, 0.14, 0.16), 0.04), "col": pal[3], "y0": 1.48, "spd": 6.1, "vy": 8.6, "emi": 0.28},
	]
	for gi in range(6):
		specs.append({
			"kind": "gore",
			"mesh": LowPolyMeshKit.make_faceted_icosphere(Vector3(0.12, 0.10, 0.13), 0, 0.22, 31 + gi),
			"col": crimson_bright if (gi % 2 == 0) else crimson_core,
			"y0": randf_range(0.55, 1.25),
			"spd": randf_range(3.6, 6.8),
			"vy": randf_range(5.6, 9.4),
			"emi": 0.55,
		})

	var sh_tex: Texture2D = AssetLoader.load_png("res://assets/tiles/contact_shadow.png")
	for si_g in range(specs.size()):
		while _gibs.size() >= 120:
			var old_g: Dictionary = _gibs.pop_front()
			var ogn: Node = old_g.get("node", null)
			if ogn != null and is_instance_valid(ogn):
				ogn.queue_free()
			var ogs: Node = old_g.get("shadow", null)
			if ogs != null and is_instance_valid(ogs):
				ogs.queue_free()
		var sp: Dictionary = specs[si_g]
		var col_g: Color = sp["col"]
		var is_gore: bool = String(sp["kind"]) == "gore"
		var mat := StandardMaterial3D.new()
		mat.albedo_texture = _facet_tex if is_gore else _rock_tex
		mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		mat.albedo_color = col_g
		mat.roughness = 0.38 if is_gore else 0.58
		mat.emission_enabled = true
		mat.emission = crimson_bright if is_gore else col_g
		mat.emission_energy_multiplier = float(sp["emi"])
		mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		var mi := MeshInstance3D.new()
		mi.mesh = sp["mesh"]
		mi.material_override = mat
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
		var ang_g: float = (float(si_g) / float(specs.size())) * TAU + randf_range(-0.28, 0.28)
		var spd_g: float = float(sp["spd"]) * randf_range(0.82, 1.22)
		var g_pos := Vector3(pos.x + cos(ang_g) * 0.18, pos.y + float(sp["y0"]), pos.z + sin(ang_g) * 0.18)
		mi.position = g_pos
		mi.rotation = Vector3(randf_range(0.0, TAU), randf_range(0.0, TAU), randf_range(0.0, TAU))
		add_child(mi)

		# Ground contact shadow underneath each tumbling body chunk!
		var sm := QuadMesh.new()
		sm.size = Vector2(0.32, 0.24) if not is_gore else Vector2(0.18, 0.14)
		var smat := StandardMaterial3D.new()
		smat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		smat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		smat.albedo_texture = sh_tex
		smat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		var sh_n := MeshInstance3D.new()
		sh_n.mesh = sm
		sh_n.material_override = smat
		sh_n.rotation_degrees = Vector3(-90.0, 0.0, 0.0)
		sh_n.position = Vector3(g_pos.x, ground_y + 0.026, g_pos.z)
		sh_n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(sh_n)

		_gibs.append({
			"is_light_only": false,
			"node": mi,
			"shadow": sh_n,
			"mat": mat,
			"smat": smat,
			"vel": Vector3(cos(ang_g) * spd_g, float(sp["vy"]) * randf_range(0.88, 1.15), sin(ang_g) * spd_g),
			"rot_vel": Vector3(randf_range(-13.5, 13.5), randf_range(-12.0, 12.0), randf_range(-13.5, 13.5)),
			"ground_y": ground_y,
			"bounces": 0,
			"is_gore": is_gore,
			"splatter_col": crimson_core if is_gore else col_g.lerp(crimson_core, 0.68),
			"life": 4.4 if not is_gore else 3.4,
			"max_life": 4.4 if not is_gore else 3.4,
		})


func spawn_player_gravestone(
	pos: Vector3,
	player_name: String,
	accent_col: Color = Color("#8be8ff"),
	duration: float = 90.0,
	pre_landed: bool = false,
	facing_yaw_override: float = NAN
) -> Node3D:
	# True 2D3D / HD-2D Multi-Pitch (8 Yaw x 3 Pitch = 24 Views) x 4-Frame Pixel-PBR Memorial Gravestone
	# with planted adventurer sword, flickering soul candle, drifting wisps, and UTF-8 "R.I.P <tên người chơi>" plaque!
	while _gravestones.size() >= 12:
		var old_gr: Dictionary = _gravestones.pop_front()
		var old_root: Node = old_gr.get("root", null)
		if old_root != null and is_instance_valid(old_root):
			old_root.queue_free()

	var clean_name: String = player_name.strip_edges()
	if clean_name == "":
		clean_name = "Nhà Thám Hiểm"

	var root := Node3D.new()
	root.position = Vector3(pos.x, pos.y, pos.z)
	add_child(root)

	var stone_body := Node3D.new()
	stone_body.position.y = 0.0 if pre_landed else 1.35
	root.add_child(stone_body)

	var glow_col: Color = accent_col.lerp(Color("#ffe49c"), 0.35)
	var vis := Actor2D3DVisual.new()
	stone_body.add_child(vis)
	vis.setup(
		"res://assets/vfx/prop_player_gravestone",
		Vector2(2.0, 2.0),
		0.71875,
		4,
		24,
		Vector2(1.26, 0.86),
		glow_col,
		1.05,
		4.0
	)
	vis.facing_yaw = randf_range(-0.32, 0.32) if is_nan(facing_yaw_override) else facing_yaw_override
	if vis.sprite_mat != null:
		vis.sprite_mat.set_shader_parameter("emissive_tint", Vector3(glow_col.r, glow_col.g, glow_col.b))

	# Crisp UTF-8 Vietnamese-Safe Dark-Outlined Floating Plaque: "R.I.P <tên người chơi>"!
	var lbl := Label3D.new()
	lbl.text = "R.I.P " + clean_name
	lbl.font = _pixel_font
	lbl.font_size = 16
	lbl.pixel_size = 0.0125
	lbl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	lbl.modulate = Color("#fff3c4")
	lbl.outline_size = 4
	lbl.outline_modulate = Color(0.05, 0.04, 0.09, 0.98)
	lbl.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	lbl.no_depth_test = false
	lbl.position = Vector3(0.0, 1.56, 0.0)
	root.add_child(lbl)

	_gravestones.append({
		"root": root,
		"stone_body": stone_body,
		"visual": vis,
		"label": lbl,
		"drop_t": 0.28 if pre_landed else 0.0,
		"squash_t": 0.0,
		"landed": pre_landed,
		"elapsed": 0.0,
		"phase_off": randf() * 4.0,
		"max_life": maxf(10.0, duration),
		"accent": accent_col,
	})
	return root


func spawn_floating_text(pos: Vector3, text: String, col: Color, scale_mult: float = 1.0) -> void:
	var spawn_pos: Vector3 = pos + Vector3(randf_range(-0.18, 0.18), 0.35, randf_range(-0.18, 0.18))
	# Anti-overlap vertical stacking for multi-item pickup / rapid damage pops
	var bumps: int = 0
	for existing in _labels:
		var en: Label3D = existing.get("node", null) as Label3D
		if en == null or not is_instance_valid(en):
			continue
		var dxz: float = Vector2(en.position.x - spawn_pos.x, en.position.z - spawn_pos.z).length()
		if dxz < 1.35 and absf(en.position.y - spawn_pos.y) < 0.40:
			bumps += 1
			spawn_pos.y += 0.42
			if bumps >= 6:
				break

	var lbl := Label3D.new()
	lbl.text = text
	lbl.font = _pixel_font
	lbl.font_size = 12
	lbl.pixel_size = 0.025 * clampf(scale_mult, 0.75, 1.85)
	lbl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	lbl.modulate = col
	lbl.outline_size = 3
	lbl.outline_modulate = Color(0.04, 0.03, 0.08, 0.98)
	lbl.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	lbl.no_depth_test = true
	lbl.position = spawn_pos
	add_child(lbl)
	_labels.append({
		"node": lbl,
		"vel_y": 2.0 * scale_mult,
		"life": 0.92,
		"max_life": 0.92,
	})


func get_active_telegraphs() -> Array[Dictionary]:
	return _telegraphs


func clear_transient_vfx() -> void:
	_dash_lane_timer = 0.0
	if _dash_lane != null:
		_dash_lane.visible = false
	for sw in _shockwaves:
		var n1: Node = sw.get("node", null)
		if n1 != null and is_instance_valid(n1):
			n1.queue_free()
	_shockwaves.clear()
	for dr in _dash_rings:
		var n2: Node = dr.get("node", null)
		if n2 != null and is_instance_valid(n2):
			n2.queue_free()
	_dash_rings.clear()
	for p in _particles:
		var n3: Node = p.get("node", null)
		if n3 != null and is_instance_valid(n3):
			n3.queue_free()
	_particles.clear()
	for l in _labels:
		var n4: Node = l.get("node", null)
		if n4 != null and is_instance_valid(n4):
			n4.queue_free()
	_labels.clear()
	for td in _telegraphs:
		var n5a: Node = td.get("outer", null)
		if n5a != null and is_instance_valid(n5a):
			n5a.queue_free()
		var n5b: Node = td.get("inner", null)
		if n5b != null and is_instance_valid(n5b):
			n5b.queue_free()
		var n5c: Node = td.get("sigil", null)
		if n5c != null and is_instance_valid(n5c):
			n5c.queue_free()
	_telegraphs.clear()
	for pl in _pillars:
		var n6: Node = pl.get("root", null)
		if n6 != null and is_instance_valid(n6):
			n6.queue_free()
	_pillars.clear()
	for af in _afterimages:
		var n7: Node = af.get("node", null)
		if n7 != null and is_instance_valid(n7):
			n7.queue_free()
	_afterimages.clear()
	for fx in _transform_fx:
		for k_fx in ["sigil", "puff", "light"]:
			var nf: Node = fx.get(k_fx, null)
			if nf != null and is_instance_valid(nf):
				nf.queue_free()
	_transform_fx.clear()
	for dn in _defeat_novas:
		for k_dn in ["quad", "beam", "light"]:
			var ndn: Node = dn.get(k_dn, null)
			if ndn != null and is_instance_valid(ndn):
				ndn.queue_free()
	_defeat_novas.clear()
	for rm in _defeat_remnants:
		var nrm: Node = rm.get("root", null)
		if nrm != null and is_instance_valid(nrm):
			nrm.queue_free()
	_defeat_remnants.clear()
	for gb in _gibs:
		var ngb: Node = gb.get("node", null)
		if ngb != null and is_instance_valid(ngb):
			ngb.queue_free()
		var ngs: Node = gb.get("shadow", null)
		if ngs != null and is_instance_valid(ngs):
			ngs.queue_free()
	_gibs.clear()
	for sp_d in _splatters:
		var nsp: Node = sp_d.get("node", null)
		if nsp != null and is_instance_valid(nsp):
			nsp.queue_free()
	_splatters.clear()
	for gr_d in _gravestones:
		var ngr: Node = gr_d.get("root", null)
		if ngr != null and is_instance_valid(ngr):
			ngr.queue_free()
	_gravestones.clear()
	for hl in _hazard_lanes:
		var nhl: Node = hl.get("node", null)
		if nhl != null and is_instance_valid(nhl):
			nhl.queue_free()
	_hazard_lanes.clear()
	for asp in _aerial_spheres:
		var nasp: Node = asp.get("root", null)
		if nasp != null and is_instance_valid(nasp):
			nasp.queue_free()
		var ngr_s: Node = asp.get("ground_ring", null)
		if ngr_s != null and is_instance_valid(ngr_s):
			ngr_s.queue_free()
	_aerial_spheres.clear()
	for anv in _aerial_novas:
		var nanv: Node = anv.get("node", null)
		if nanv != null and is_instance_valid(nanv):
			nanv.queue_free()
	_aerial_novas.clear()
	_clear_deathrays()
	_clear_shackle_chains()
	_clear_nihilus_doom_fx()
	_clear_nihilus_apocalypse_fx()
	last_erupted_hazards.clear()
	active_beam_hazards.clear()


func update_vfx(delta: float, cam: Camera3D = null, sun_dir: Vector3 = Vector3(0.3, -0.7, 0.5)) -> Array[Dictionary]:
	last_erupted_hazards.clear()
	active_beam_hazards.clear()
	if _hitstop_end_ms > 0 and Time.get_ticks_msec() >= _hitstop_end_ms:
		_hitstop_end_ms = 0
		Engine.time_scale = 1.0

	trauma = maxf(0.0, trauma - delta * 2.4)

	if _dash_lane_timer > 0.0:
		_dash_lane_timer -= delta
		if _dash_lane_timer <= 0.0:
			_dash_lane.visible = false

	var active_rings: Array[Dictionary] = []
	var si: int = _shockwaves.size() - 1
	while si >= 0:
		var sw: Dictionary = _shockwaves[si]
		var r: float = float(sw["radius"]) + float(sw["speed"]) * delta
		sw["radius"] = r
		var max_r: float = float(sw["max_r"])
		var node: MeshInstance3D = sw["node"]
		if r >= max_r:
			node.queue_free()
			_shockwaves.remove_at(si)
		else:
			node.scale = Vector3(r, 0.85, r)
			node.rotation.y += delta * 1.6
			var mat: StandardMaterial3D = sw["mat"]
			var q_alpha: float = floor(clampf((1.0 - r / max_r) * 1.15, 0.0, 0.92) * 6.0) / 6.0
			mat.albedo_color.a = maxf(0.15, q_alpha)
			active_rings.append(sw)
		si -= 1

	var di: int = _dash_rings.size() - 1
	while di >= 0:
		var dr: Dictionary = _dash_rings[di]
		var dl: float = float(dr["life"]) - delta
		dr["life"] = dl
		var dnode: MeshInstance3D = dr["node"]
		if dl <= 0.0:
			dnode.queue_free()
			_dash_rings.remove_at(di)
		else:
			var prog: float = 1.0 - (dl / float(dr["max_life"]))
			var sc: float = 0.45 + prog * 1.05
			dnode.scale = Vector3(sc, sc, sc)
			var dmat: StandardMaterial3D = dr["mat"]
			dmat.albedo_color.a = clampf((1.0 - prog) * 0.9, 0.0, 0.9)
		di -= 1

	var pi: int = _particles.size() - 1
	while pi >= 0:
		var p: Dictionary = _particles[pi]
		var life: float = float(p["life"]) - delta
		p["life"] = life
		var node2: MeshInstance3D = p["node"]
		if life <= 0.0:
			node2.queue_free()
			_particles.remove_at(pi)
		else:
			var vel: Vector3 = p["vel"]
			vel.y -= float(p["gravity"]) * delta
			p["vel"] = vel
			node2.position += vel * delta
			var ratio: float = clampf(life / float(p["max_life"]), 0.0, 1.0)
			var base_sc: float = float(p.get("base_scale", 1.0))
			if bool(p.get("is_billboard", false)):
				var sc_b: float = base_sc * (0.28 + 0.82 * sin(minf(1.0, (1.0 - ratio) * 2.4) * PI * 0.5) * ratio)
				node2.scale = Vector3.ONE * maxf(0.14, sc_b)
			else:
				node2.rotation += Vector3(6.0, 8.0, 5.0) * delta
				node2.scale = Vector3.ONE * base_sc * (0.25 + 0.9 * ratio)
		pi -= 1

	var li: int = _labels.size() - 1
	while li >= 0:
		var l: Dictionary = _labels[li]
		var llife: float = float(l["life"]) - delta
		l["life"] = llife
		var lnode: Label3D = l["node"]
		if llife <= 0.0:
			lnode.queue_free()
			_labels.remove_at(li)
		else:
			var vy: float = float(l["vel_y"])
			lnode.position.y += vy * delta
			l["vel_y"] = vy * (1.0 - minf(0.9, delta * 3.5))
			var alpha: float = clampf(llife / 0.35, 0.0, 1.0)
			lnode.modulate.a = alpha
			lnode.outline_modulate.a = alpha * 0.95
		li -= 1

	var ti: int = _telegraphs.size() - 1
	while ti >= 0:
		var td: Dictionary = _telegraphs[ti]
		var tlife: float = float(td["life"]) - delta
		td["life"] = tlife
		var o_mi: MeshInstance3D = td["outer"]
		var i_mi: MeshInstance3D = td["inner"]
		var sig_mi: MeshInstance3D = td.get("sigil", null) as MeshInstance3D
		var rad: float = float(td["radius"])
		var c_pos: Vector3 = td["center"]
		if tlife <= 0.0:
			if is_instance_valid(o_mi):
				o_mi.queue_free()
			if is_instance_valid(i_mi):
				i_mi.queue_free()
			if sig_mi != null and is_instance_valid(sig_mi):
				sig_mi.queue_free()
			_telegraphs.remove_at(ti)
			if bool(td["erupt_pillar"]):
				var pcol: Color = td["col"]
				var ph_v: float = float(td.get("pillar_height", 5.8))
				spawn_abyssal_pillar(c_pos, rad, pcol, ph_v)
				last_erupted_hazards.append({
					"center": c_pos,
					"radius": rad,
					"damage": int(td["damage"]),
					"height_max": ph_v,
				})
		else:
			var prog: float = clampf(1.0 - (tlife / float(td["max_life"])), 0.0, 1.0)
			if is_instance_valid(o_mi):
				o_mi.position = c_pos + Vector3(0.0, 0.11, 0.0)
				o_mi.rotation.y += delta * (1.8 + prog * 3.0)
			if is_instance_valid(i_mi):
				i_mi.position = c_pos + Vector3(0.0, 0.08, 0.0)
				var r_now: float = maxf(0.14, rad * (0.14 + 0.86 * prog))
				i_mi.scale = Vector3(r_now, 0.55, r_now)
				i_mi.rotation.y -= delta * 2.4
			if sig_mi != null and is_instance_valid(sig_mi):
				sig_mi.position = c_pos + Vector3(0.0, 0.068, 0.0)
				sig_mi.rotation.y += delta * (0.95 + prog * 1.45)
				var sc_s: float = lerpf(0.84, 1.04, prog)
				sig_mi.scale = Vector3(sc_s, sc_s, sc_s)
				var sig_m: StandardMaterial3D = td.get("sigil_mat", null) as StandardMaterial3D
				if sig_m != null:
					sig_m.emission_energy_multiplier = 1.12 + prog * 0.48
			var o_mat: StandardMaterial3D = td["o_mat"]
			var i_mat: StandardMaterial3D = td["i_mat"]
			var flash_boost: float = 1.0 + (0.75 * absf(sin(prog * 18.0)) if prog > 0.65 else 0.0)
			o_mat.emission_energy_multiplier = 1.45 * flash_boost
			i_mat.albedo_color.a = clampf(0.24 + prog * 0.54, 0.24, 0.82)
			i_mat.emission_energy_multiplier = 1.10 + prog * 1.15
		ti -= 1

	var pli: int = _pillars.size() - 1
	while pli >= 0:
		var pl: Dictionary = _pillars[pli]
		var plife: float = float(pl["life"]) - delta
		pl["life"] = plife
		var rnode: Node3D = pl["root"]
		if plife <= 0.0:
			if is_instance_valid(rnode):
				rnode.queue_free()
			_pillars.remove_at(pli)
		else:
			var prog_p: float = clampf(1.0 - (plife / float(pl["max_life"])), 0.0, 1.0)
			var sy: float = clampf(prog_p / 0.16, 0.12, 1.18) if prog_p < 0.22 else lerpf(1.18, 0.85, (prog_p - 0.22) / 0.78)
			var sxz: float = 1.12 if prog_p < 0.30 else clampf(1.12 * (1.0 - (prog_p - 0.30) / 0.70 * 0.82), 0.18, 1.12)
			var fade_a: float = clampf(1.0 - maxf(0.0, (prog_p - 0.42) / 0.58), 0.0, 1.0)
			if is_instance_valid(rnode):
				rnode.scale = Vector3(sxz, sy, sxz)
				var c_mi: MeshInstance3D = pl["core"]
				var s_mi: MeshInstance3D = pl["sheath"]
				if is_instance_valid(c_mi):
					c_mi.rotation.y += delta * 5.2
				if is_instance_valid(s_mi):
					s_mi.rotation.y -= delta * 7.8
			var c_mat2: StandardMaterial3D = pl["c_mat"]
			var s_mat2: StandardMaterial3D = pl["s_mat"]
			c_mat2.albedo_color.a = 0.96 * fade_a
			s_mat2.albedo_color.a = 0.52 * fade_a
		pli -= 1

	var ai: int = _afterimages.size() - 1
	while ai >= 0:
		var af: Dictionary = _afterimages[ai]
		var alife: float = float(af["life"]) - delta
		af["life"] = alife
		var anode: MeshInstance3D = af["node"]
		if alife <= 0.0:
			if is_instance_valid(anode):
				anode.queue_free()
			_afterimages.remove_at(ai)
		else:
			var ratio_a: float = clampf(alife / float(af["max_life"]), 0.0, 1.0)
			var amat: StandardMaterial3D = af["mat"]
			amat.albedo_color.a = float(af["base_alpha"]) * ratio_a
			amat.emission_energy_multiplier = 1.25 * ratio_a
		ai -= 1

	var tfi: int = _transform_fx.size() - 1
	while tfi >= 0:
		var fx: Dictionary = _transform_fx[tfi]
		var el: float = float(fx["elapsed"]) + delta
		fx["elapsed"] = el
		var max_l: float = float(fx["max_life"])
		var puff_l: float = float(fx["puff_life"])
		var sig_n: MeshInstance3D = fx["sigil"]
		var puff_n: MeshInstance3D = fx["puff"]
		var l_n: OmniLight3D = fx["light"]
		if el >= max_l:
			if sig_n != null and is_instance_valid(sig_n):
				sig_n.queue_free()
			if puff_n != null and is_instance_valid(puff_n):
				puff_n.queue_free()
			if l_n != null and is_instance_valid(l_n):
				l_n.queue_free()
			_transform_fx.remove_at(tfi)
		else:
			var prog: float = clampf(el / max_l, 0.0, 1.0)
			var p_prog: float = clampf(el / puff_l, 0.0, 1.0)
			if sig_n != null and is_instance_valid(sig_n):
				sig_n.rotation.y += delta * 2.6
				var s_sc: float = lerpf(0.48, 1.18, clampf(prog * 1.45, 0.0, 1.0))
				sig_n.scale = Vector3(s_sc, s_sc, s_sc)
				var s_mat: StandardMaterial3D = fx["sigil_mat"]
				var fade_s: float = clampf(1.0 - maxf(0.0, (prog - 0.45) / 0.55), 0.0, 1.0)
				s_mat.albedo_color.a = 0.94 * fade_s
				s_mat.emission_energy_multiplier = 1.12 * fade_s
			if puff_n != null and is_instance_valid(puff_n):
				if el >= puff_l:
					puff_n.visible = false
				else:
					puff_n.visible = true
					var p_mat: ShaderMaterial = fx["puff_mat"]
					var frame_i: float = floor(clampf(p_prog * 8.0, 0.0, 7.0))
					p_mat.set_shader_parameter("col_idx", frame_i)
					if cam != null:
						_place_transform_puff(fx, cam)
			if l_n != null and is_instance_valid(l_n):
				l_n.light_energy = 1.35 * clampf(1.0 - prog * 1.45, 0.0, 1.0)
		tfi -= 1

	var dni: int = _defeat_novas.size() - 1
	while dni >= 0:
		var dn: Dictionary = _defeat_novas[dni]
		var el_d: float = float(dn["elapsed"]) + delta
		dn["elapsed"] = el_d
		var ml_d: float = float(dn["max_life"])
		var qn_d: MeshInstance3D = dn["quad"]
		var bn_d: Node3D = dn["beam"]
		var ln_d: OmniLight3D = dn["light"]
		if el_d >= ml_d:
			if qn_d != null and is_instance_valid(qn_d):
				qn_d.queue_free()
			if bn_d != null and is_instance_valid(bn_d):
				bn_d.queue_free()
			if ln_d != null and is_instance_valid(ln_d):
				ln_d.queue_free()
			_defeat_novas.remove_at(dni)
		else:
			var pr_d: float = clampf(el_d / ml_d, 0.0, 1.0)
			if qn_d != null and is_instance_valid(qn_d):
				var qm_d: ShaderMaterial = dn["qmat"]
				qm_d.set_shader_parameter("col_idx", floor(clampf(pr_d * 8.0, 0.0, 7.0)))
				var sc_q: float = 0.85 + pr_d * 0.48
				qn_d.scale = Vector3(sc_q, sc_q, sc_q)
				if cam != null:
					_place_defeat_nova_quad(dn, cam)
			if bn_d != null and is_instance_valid(bn_d):
				var sy_b: float = clampf(pr_d / 0.14, 0.15, 1.32) if pr_d < 0.22 else lerpf(1.32, 1.65, (pr_d - 0.22) / 0.78)
				var sxz_b: float = 1.25 if pr_d < 0.25 else clampf(1.25 * (1.0 - (pr_d - 0.25) / 0.75 * 0.88), 0.12, 1.25)
				bn_d.scale = Vector3(sxz_b, sy_b, sxz_b)
				var cm_b: MeshInstance3D = dn["core"]
				var sm_b: MeshInstance3D = dn["sheath"]
				if is_instance_valid(cm_b):
					cm_b.rotation.y += delta * 4.8
				if is_instance_valid(sm_b):
					sm_b.rotation.y -= delta * 6.8
				var fade_b: float = clampf(1.0 - maxf(0.0, (pr_d - 0.35) / 0.65), 0.0, 1.0)
				(dn["b_cmat"] as StandardMaterial3D).albedo_color.a = 0.92 * fade_b
				(dn["b_smat"] as StandardMaterial3D).albedo_color.a = 0.48 * fade_b
			if ln_d != null and is_instance_valid(ln_d):
				ln_d.light_energy = 2.6 * clampf(1.0 - pr_d * 1.25, 0.0, 1.0)
		dni -= 1

	var rmi: int = _defeat_remnants.size() - 1
	while rmi >= 0:
		var rm: Dictionary = _defeat_remnants[rmi]
		var el_r: float = float(rm["elapsed"]) + delta
		rm["elapsed"] = el_r
		var ml_r: float = float(rm["max_life"])
		var r_root: Node3D = rm["root"]
		if el_r >= ml_r:
			if r_root != null and is_instance_valid(r_root):
				r_root.queue_free()
			_defeat_remnants.remove_at(rmi)
		else:
			var rem_left: float = ml_r - el_r
			var fade_r: float = clampf(rem_left / 1.25, 0.0, 1.0)
			var sig_r: MeshInstance3D = rm["sigil"]
			var core_r: MeshInstance3D = rm["core"]
			var halo_r: MeshInstance3D = rm["halo"]
			var lbl_r: Label3D = rm["label"]
			var lgt_r: OmniLight3D = rm["light"]
			var bob_r: float = sin(el_r * 3.0) * 0.14
			if is_instance_valid(sig_r):
				sig_r.rotation.y += delta * 0.75
			if is_instance_valid(core_r):
				core_r.position.y = 0.95 + bob_r
				core_r.rotation.y += delta * 2.2
			if is_instance_valid(halo_r):
				halo_r.position.y = 0.95 + bob_r
				halo_r.rotation.y -= delta * 3.1
			if is_instance_valid(lbl_r):
				lbl_r.position.y = 1.85 + bob_r * 0.5
				lbl_r.modulate.a = fade_r
				lbl_r.outline_modulate.a = fade_r * 0.96
			(rm["sigil_mat"] as StandardMaterial3D).albedo_color.a = 0.88 * fade_r
			(rm["ped_mat"] as StandardMaterial3D).albedo_color.a = 0.96 * fade_r
			(rm["core_mat"] as StandardMaterial3D).albedo_color.a = 0.96 * fade_r
			(rm["halo_mat"] as StandardMaterial3D).albedo_color.a = 0.90 * fade_r
			if is_instance_valid(lgt_r):
				lgt_r.light_energy = 1.45 * fade_r
			var m_cd: float = float(rm["mote_cd"]) - delta
			if m_cd <= 0.0 and fade_r > 0.35 and is_instance_valid(r_root):
				m_cd = 0.28
				var col_m: Color = rm["secondary_col"] if (int(floor(el_r * 3.5)) % 2 == 0) else rm["primary_col"]
				spawn_burst(r_root.position + Vector3(randf_range(-0.4, 0.4), 0.75, randf_range(-0.4, 0.4)), col_m, 1, 2.4, true)
			rm["mote_cd"] = m_cd
		rmi -= 1

	# Tick 3D High-Graphics Player Death Gibs (ballistic arcs, 3-axis tumbling, terrain bounces & splatter decals!)
	var gbi: int = _gibs.size() - 1
	while gbi >= 0:
		var gb: Dictionary = _gibs[gbi]
		var glife: float = float(gb["life"]) - delta
		gb["life"] = glife
		var gnode: Node = gb.get("node", null)
		if bool(gb.get("is_light_only", false)):
			if glife <= 0.0 or not is_instance_valid(gnode):
				if gnode != null and is_instance_valid(gnode):
					gnode.queue_free()
				_gibs.remove_at(gbi)
			else:
				(gnode as OmniLight3D).light_energy = 2.6 * clampf(glife / float(gb["max_life"]), 0.0, 1.0)
			gbi -= 1
			continue
		var gsh: MeshInstance3D = gb.get("shadow", null) as MeshInstance3D
		if glife <= 0.0 or not is_instance_valid(gnode):
			if gnode != null and is_instance_valid(gnode):
				gnode.queue_free()
			if gsh != null and is_instance_valid(gsh):
				gsh.queue_free()
			_gibs.remove_at(gbi)
		else:
			var gmi: MeshInstance3D = gnode as MeshInstance3D
			var gvel: Vector3 = gb["vel"]
			var grot: Vector3 = gb["rot_vel"]
			var g_gy: float = float(gb["ground_y"])
			var rest_y: float = g_gy + (0.09 if bool(gb["is_gore"]) else 0.14)
			if gmi.position.y > rest_y + 0.01 or absf(gvel.y) > 0.25 or Vector2(gvel.x, gvel.z).length() > 0.12:
				gvel.y -= 24.5 * delta
				gmi.position += gvel * delta
				gmi.rotation += grot * delta
				if gmi.position.y <= rest_y:
					gmi.position.y = rest_y
					var b_cnt: int = int(gb["bounces"])
					if gvel.y < -1.8 and b_cnt < 3:
						gvel.y = -gvel.y * 0.44
						gvel.x *= 0.62
						gvel.z *= 0.62
						grot *= 0.58
						gb["bounces"] = b_cnt + 1
						_spawn_splatter_decal(Vector3(gmi.position.x, g_gy, gmi.position.z), gb["splatter_col"], 0.34 if bool(gb["is_gore"]) else 0.48)
					else:
						gvel.y = 0.0
						gvel.x *= maxf(0.0, 1.0 - delta * 9.0)
						gvel.z *= maxf(0.0, 1.0 - delta * 9.0)
						grot *= maxf(0.0, 1.0 - delta * 9.0)
			gb["vel"] = gvel
			gb["rot_vel"] = grot
			var fade_g: float = clampf(glife / 0.85, 0.0, 1.0)
			(gb["mat"] as StandardMaterial3D).albedo_color.a = fade_g
			if gsh != null and is_instance_valid(gsh):
				gsh.position = Vector3(gmi.position.x, g_gy + 0.026, gmi.position.z)
				var h_sc: float = clampf(1.0 - (gmi.position.y - g_gy) * 0.14, 0.35, 1.0)
				gsh.scale = Vector3(h_sc, h_sc, 1.0)
				(gb["smat"] as StandardMaterial3D).albedo_color.a = 0.85 * fade_g
		gbi -= 1

	var spi: int = _splatters.size() - 1
	while spi >= 0:
		var spd: Dictionary = _splatters[spi]
		var spl: float = float(spd["life"]) - delta
		spd["life"] = spl
		var spn: MeshInstance3D = spd.get("node", null) as MeshInstance3D
		if spl <= 0.0 or not is_instance_valid(spn):
			if spn != null and is_instance_valid(spn):
				spn.queue_free()
			_splatters.remove_at(spi)
		else:
			(spd["mat"] as StandardMaterial3D).albedo_color.a = 0.84 * clampf(spl / 1.6, 0.0, 1.0)
		spi -= 1

	# Tick True 2D3D Pixel-PBR R.I.P. Gravestones (slam drop-in + squash bounce, 4-frame candle/wisp anim, 24-view billboard & pixel dissolve)
	var gri: int = _gravestones.size() - 1
	while gri >= 0:
		var gr: Dictionary = _gravestones[gri]
		var el_gr: float = float(gr["elapsed"]) + delta
		gr["elapsed"] = el_gr
		var ml_gr: float = float(gr["max_life"])
		var gr_root: Node3D = gr["root"] as Node3D
		if el_gr >= ml_gr or not is_instance_valid(gr_root):
			if gr_root != null and is_instance_valid(gr_root):
				gr_root.queue_free()
			_gravestones.remove_at(gri)
		else:
			var sb: Node3D = gr["stone_body"] as Node3D
			var vis_gr: Actor2D3DVisual = gr.get("visual", null) as Actor2D3DVisual
			var gl_lbl: Label3D = gr["label"] as Label3D
			if not bool(gr["landed"]):
				var dt_gr: float = float(gr["drop_t"]) + delta
				gr["drop_t"] = dt_gr
				var du: float = clampf(dt_gr / 0.24, 0.0, 1.0)
				if is_instance_valid(sb):
					sb.position.y = lerpf(1.35, 0.0, du * du)
				if du >= 1.0:
					gr["landed"] = true
					gr["squash_t"] = 0.22
					if is_instance_valid(sb):
						sb.position.y = 0.0
					spawn_burst(gr_root.position + Vector3(0.0, 0.18, 0.0), Color("#b4bac8"), 8, 3.8, false)
			var sq_t: float = maxf(0.0, float(gr.get("squash_t", 0.0)) - delta)
			gr["squash_t"] = sq_t
			var flick: float = 0.92 + sin(el_gr * 12.0 + float(gr.get("phase_off", 0.0))) * 0.10 + cos(el_gr * 19.0) * 0.07
			var fade_gr: float = clampf((ml_gr - el_gr) / 2.0, 0.0, 1.0)
			if vis_gr != null and is_instance_valid(vis_gr):
				var anim_col: int = int(floor(el_gr * 6.5 + float(gr.get("phase_off", 0.0)))) % 4
				vis_gr.update_billboard(cam, sun_dir, anim_col, 0.0, 2.35 * flick * fade_gr, 1.08)
				if vis_gr.sprite_quad != null:
					var sq_u: float = sq_t / 0.22
					var sq_sx: float = 1.0 + 0.16 * sin(sq_u * PI)
					var sq_sy: float = 1.0 - 0.16 * sin(sq_u * PI)
					vis_gr.sprite_quad.scale = Vector3(sq_sx, sq_sy, 1.0)
					if vis_gr.shadow_proxy != null:
						vis_gr.shadow_proxy.scale = Vector3(sq_sx, sq_sy, 1.0)
				if vis_gr.aura_light != null:
					vis_gr.aura_light.light_energy = 1.05 * flick * fade_gr
				if fade_gr < 0.999:
					vis_gr.set_defeat_dissolve(1.0 - fade_gr, gr.get("accent", Color("#8be8ff")))
			if is_instance_valid(gl_lbl):
				gl_lbl.position.y = 1.56 + sin(el_gr * 2.2) * 0.035
				gl_lbl.modulate.a = fade_gr
				gl_lbl.outline_modulate.a = 0.98 * fade_gr
		gri -= 1

	var hli: int = _hazard_lanes.size() - 1
	while hli >= 0:
		var hl: Dictionary = _hazard_lanes[hli]
		var hlife: float = float(hl["life"]) - delta
		hl["life"] = hlife
		var hnode: Node3D = hl.get("node", null) as Node3D
		if hlife <= 0.0 or not is_instance_valid(hnode):
			if hnode != null and is_instance_valid(hnode):
				hnode.queue_free()
			_hazard_lanes.remove_at(hli)
		else:
			var hcds: Dictionary = hl["hit_cds"]
			for hk in hcds.keys():
				hcds[hk] = maxf(0.0, float(hcds[hk]) - delta)
			var hmat: ShaderMaterial = hl["mat"] as ShaderMaterial
			var hfade: float = clampf(hlife / 0.16, 0.0, 1.0)
			var hcol: Color = hl["col"]
			hmat.set_shader_parameter("tint_color", Color(hcol.r, hcol.g, hcol.b, hfade))
			if int(hl["damage"]) > 0:
				active_beam_hazards.append(hl)
		hli -= 1

	var aspi: int = _aerial_spheres.size() - 1
	while aspi >= 0:
		var asp: Dictionary = _aerial_spheres[aspi]
		var alife_s: float = float(asp["life"]) - delta
		asp["life"] = alife_s
		var aroot: Node3D = asp.get("root", null) as Node3D
		var gring: MeshInstance3D = asp.get("ground_ring", null) as MeshInstance3D
		var arad: float = float(asp["radius"])
		var ac_pos: Vector3 = asp["center"]
		if alife_s <= 0.0:
			if aroot != null and is_instance_valid(aroot):
				aroot.queue_free()
			if gring != null and is_instance_valid(gring):
				gring.queue_free()
			_aerial_spheres.remove_at(aspi)
			var acol: Color = asp["col"]
			spawn_aerial_nova_burst(ac_pos, arad, acol)
			last_erupted_hazards.append({
				"center": ac_pos,
				"radius": arad,
				"damage": int(asp["damage"]),
				"is_sphere_3d": true,
				"height_max": arad,
			})
		else:
			var prog_s: float = clampf(1.0 - (alife_s / float(asp["max_life"])), 0.0, 1.0)
			var ra: MeshInstance3D = asp.get("ring_a", null) as MeshInstance3D
			var rb: MeshInstance3D = asp.get("ring_b", null) as MeshInstance3D
			var rc: MeshInstance3D = asp.get("ring_c", null) as MeshInstance3D
			var cr: MeshInstance3D = asp.get("core", null) as MeshInstance3D
			if ra != null and is_instance_valid(ra):
				ra.rotation.y += delta * (2.4 + prog_s * 4.2)
			if rb != null and is_instance_valid(rb):
				rb.rotation.z -= delta * (2.8 + prog_s * 4.4)
			if rc != null and is_instance_valid(rc):
				rc.rotation.x += delta * (2.6 + prog_s * 4.0)
			if cr != null and is_instance_valid(cr):
				var cr_sc: float = arad * (0.16 + 0.82 * prog_s)
				cr.scale = Vector3.ONE * cr_sc
				cr.rotation.y += delta * 2.2
			if gring != null and is_instance_valid(gring):
				gring.rotation.y -= delta * 1.8
			var r_mat: StandardMaterial3D = asp["r_mat"] as StandardMaterial3D
			var c_mat: StandardMaterial3D = asp["c_mat"] as StandardMaterial3D
			var flash_s: float = 1.0 + (0.72 * absf(sin(prog_s * 20.0)) if prog_s > 0.62 else 0.0)
			r_mat.emission_energy_multiplier = 1.48 * flash_s
			c_mat.albedo_color.a = clampf(0.22 + prog_s * 0.48, 0.22, 0.72)
			c_mat.emission_energy_multiplier = 1.15 + prog_s * 1.15
		aspi -= 1

	var anvi: int = _aerial_novas.size() - 1
	while anvi >= 0:
		var anv: Dictionary = _aerial_novas[anvi]
		var nlife: float = float(anv["life"]) - delta
		anv["life"] = nlife
		var nnode: MeshInstance3D = anv.get("node", null) as MeshInstance3D
		if nlife <= 0.0 or nnode == null or not is_instance_valid(nnode):
			if nnode != null and is_instance_valid(nnode):
				nnode.queue_free()
			_aerial_novas.remove_at(anvi)
		else:
			var np: float = clampf(1.0 - (nlife / float(anv["max_life"])), 0.0, 1.0)
			var nrad: float = float(anv["radius"])
			nnode.scale = Vector3.ONE * lerpf(nrad * 0.35, nrad * 1.14, 1.0 - pow(1.0 - np, 2.0))
			nnode.rotation += Vector3(1.8, 3.2, 2.1) * delta
			var nmat: StandardMaterial3D = anv["mat"] as StandardMaterial3D
			nmat.albedo_color.a = 0.78 * (1.0 - np)
			nmat.emission_energy_multiplier = 1.72 * (1.0 - np * 0.65)
		anvi -= 1

	_tick_deathrays(delta, cam)
	_tick_shackle_chains(delta, cam)
	_tick_nihilus_doom_fx(delta, cam)

	return active_rings


func tick_boss_arena_ambience(delta: float, focus_pos: Vector3, active_boss: BossBase) -> void:
	if active_boss == null or not is_instance_valid(active_boss) or active_boss.is_defeated or active_boss.hp <= 0:
		_arena_amb_cd = 0.0
		return
	if _particles.size() >= 92:
		return
	_arena_amb_cd -= delta
	if _arena_amb_cd > 0.0:
		return
	var ph: int = clampi(active_boss.phase, 1, 3)
	_arena_amb_cd = 0.09 if ph >= 3 else (0.14 if ph == 2 else 0.21)
	var binfo: Dictionary = CampaignRoster.get_boss(active_boss.boss_id)
	var atmo: Dictionary = binfo.get("atmosphere", {})
	var mote_col: Color = atmo.get("mote_col", active_boss.get_phase_color())
	if active_boss.is_daytime_enraged():
		mote_col = Color("#fff282")
	var spawn_cnt: int = 2 if ph >= 2 else 1
	for _i in range(spawn_cnt):
		var ang: float = randf_range(0.0, TAU)
		var dist: float = randf_range(3.2, 13.8)
		var alt: float = randf_range(0.45, 5.2)
		var mi := MeshInstance3D.new()
		mi.layers = 2
		mi.mesh = _sparkle_quad_mesh
		mi.material_override = _make_sparkle_mote_mat(mote_col, randi() % 3)
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		var sc_base: float = randf_range(0.62, 1.12)
		mi.scale = Vector3.ONE * sc_base
		mi.position = focus_pos + Vector3(cos(ang) * dist, alt, sin(ang) * dist)
		add_child(mi)
		var drift_a: float = ang + randf_range(-0.9, 0.9)
		var vel := Vector3(cos(drift_a) * randf_range(0.5, 1.5), randf_range(0.55, 1.65), sin(drift_a) * randf_range(0.5, 1.5))
		var life_m: float = randf_range(1.25, 2.25)
		_particles.append({
			"node": mi,
			"vel": vel,
			"life": life_m,
			"max_life": life_m,
			"gravity": -0.22,
			"base_scale": sc_base,
			"is_billboard": true,
		})


func _ensure_nihilus_pixel_vfx_assets() -> void:
	if _deathray_pixel_sh == null:
		_deathray_pixel_sh = Shader.new()
		_deathray_pixel_sh.code = """shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never;
uniform sampler2D alb_tex : source_color, filter_nearest, repeat_enable;
uniform sampler2D nrm_tex : hint_normal, filter_nearest, repeat_enable;
uniform sampler2D emi_tex : source_color, filter_nearest, repeat_enable;
uniform vec4 tint_color : source_color = vec4(1.0, 1.0, 1.0, 1.0);
uniform float tile_v = 6.0;
uniform float scroll_speed = 6.5;
uniform float energy = 1.65;
void fragment() {
	float step_t = floor(TIME * scroll_speed * 24.0) / 24.0;
	vec2 uv = vec2(UV.x, UV.y * tile_v - step_t);
	vec4 alb = texture(alb_tex, uv);
	if (alb.a < 0.08) { discard; }
	vec3 n = texture(nrm_tex, uv).xyz * 2.0 - 1.0;
	vec4 emi = texture(emi_tex, uv);
	float rim = clamp(0.78 + 0.32 * abs(n.z), 0.72, 1.15);
	ALBEDO = alb.rgb * tint_color.rgb * rim;
	EMISSION = (emi.rgb * energy + alb.rgb * 0.25) * tint_color.a;
	ALPHA = alb.a * tint_color.a;
}
"""
	if _nihilus_ray_alb == null:
		_nihilus_ray_alb = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_albedo.png")
	if _nihilus_ray_nrm == null:
		_nihilus_ray_nrm = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_normal.png")
	if _nihilus_ray_emi == null:
		_nihilus_ray_emi = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_emissive.png")
	if _nihilus_cap_alb == null:
		_nihilus_cap_alb = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_cap_albedo.png")
	if _nihilus_cap_nrm == null:
		_nihilus_cap_nrm = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_cap_normal.png")
	if _nihilus_cap_emi == null:
		_nihilus_cap_emi = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_cap_emissive.png")
	if _nihilus_cc_alb == null:
		_nihilus_cc_alb = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_cc_albedo.png")
	if _nihilus_cc_nrm == null:
		_nihilus_cc_nrm = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_cc_normal.png")
	if _nihilus_cc_emi == null:
		_nihilus_cc_emi = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_cc_emissive.png")
	if _nihilus_doom_alb == null:
		_nihilus_doom_alb = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_doom_sphere_albedo.png")
	if _nihilus_doom_nrm == null:
		_nihilus_doom_nrm = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_doom_sphere_normal.png")
	if _nihilus_doom_emi == null:
		_nihilus_doom_emi = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_doom_sphere_emissive.png")
	if _nihilus_sigil_tex == null:
		_nihilus_sigil_tex = AssetLoader.load_png("res://assets/vfx/boss_skills/sigil_x0.png")
	if _nihilus_cata_alb == null:
		_nihilus_cata_alb = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_nihilus_cataclysm_nova_albedo.png")
	if _nihilus_cata_nrm == null:
		_nihilus_cata_nrm = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_nihilus_cataclysm_nova_normal.png")
	if _nihilus_cata_emi == null:
		_nihilus_cata_emi = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_nihilus_cataclysm_nova_emissive.png")
	if _nihilus_pillar_alb == null:
		_nihilus_pillar_alb = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_nihilus_apocalypse_pillar_albedo.png")
	if _nihilus_pillar_nrm == null:
		_nihilus_pillar_nrm = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_nihilus_apocalypse_pillar_normal.png")
	if _nihilus_pillar_emi == null:
		_nihilus_pillar_emi = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_nihilus_apocalypse_pillar_emissive.png")
	if _nihilus_debris_alb == null:
		_nihilus_debris_alb = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_nihilus_debris_feathers_albedo.png")
	if _nihilus_debris_nrm == null:
		_nihilus_debris_nrm = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_nihilus_debris_feathers_normal.png")
	if _nihilus_debris_emi == null:
		_nihilus_debris_emi = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_nihilus_debris_feathers_emissive.png")


func _make_vfx_sprite_mat(
	alb: Texture2D,
	nrm: Texture2D,
	emi: Texture2D,
	hframes: float,
	vframes: float,
	col_i: float,
	row_i: float,
	tint_col: Color,
	emi_tint: Color,
	emi_energy: float
) -> ShaderMaterial:
	var mat := ShaderMaterial.new()
	if _vfx_sprite_sh != null:
		mat.shader = _vfx_sprite_sh
	if alb != null:
		mat.set_shader_parameter("albedo_sheet", alb)
	if nrm != null:
		mat.set_shader_parameter("normal_sheet", nrm)
	if emi != null:
		mat.set_shader_parameter("emissive_sheet", emi)
	mat.set_shader_parameter("hframes", hframes)
	mat.set_shader_parameter("vframes", vframes)
	mat.set_shader_parameter("col_idx", col_i)
	mat.set_shader_parameter("row_idx", row_i)
	mat.set_shader_parameter("tint", tint_col)
	mat.set_shader_parameter("emissive_tint", emi_tint)
	mat.set_shader_parameter("emissive_energy", emi_energy)
	mat.set_shader_parameter("normal_strength", 1.0)
	return mat


func _free_deathray_rec(dr: Dictionary) -> void:
	for k in ["root", "muzzle_mi", "impact_mi"]:
		var node: Node = dr.get(k, null) as Node
		if node != null and is_instance_valid(node):
			node.queue_free()


func _clear_deathrays() -> void:
	for dr in _deathrays:
		_free_deathray_rec(dr)
	_deathrays.clear()


func _clear_shackle_chains() -> void:
	for sc in _shackle_chains:
		var rnode: Node = sc.get("root", null)
		if rnode != null and is_instance_valid(rnode):
			rnode.queue_free()
	_shackle_chains.clear()


func _clear_nihilus_doom_fx() -> void:
	for ds in _nihilus_doom_spheres:
		var sp_mi: Node = ds.get("sphere_mi", null) as Node
		if sp_mi != null and is_instance_valid(sp_mi):
			sp_mi.queue_free()
		var sig_mi: Node = ds.get("sigil_mi", null) as Node
		if sig_mi != null and is_instance_valid(sig_mi):
			sig_mi.queue_free()
	_nihilus_doom_spheres.clear()
	for sn in _nihilus_supernovas:
		var sn_mi: Node = sn.get("node", null) as Node
		if sn_mi != null and is_instance_valid(sn_mi):
			sn_mi.queue_free()
	_nihilus_supernovas.clear()


func _remove_deathray_by_id(ray_id: String) -> void:
	var i: int = _deathrays.size() - 1
	while i >= 0:
		var dr: Dictionary = _deathrays[i]
		if String(dr.get("ray_id", "")) == ray_id:
			_free_deathray_rec(dr)
			_deathrays.remove_at(i)
		i -= 1


func _orient_deathray_caps(dr: Dictionary, cam: Camera3D) -> void:
	var muzzle_mi: MeshInstance3D = dr.get("muzzle_mi", null) as MeshInstance3D
	var impact_mi: MeshInstance3D = dr.get("impact_mi", null) as MeshInstance3D
	var muzzle_sc: float = float(dr.get("muzzle_scale", 1.0))
	var impact_sc: float = float(dr.get("impact_scale", 1.0))
	if muzzle_mi != null and is_instance_valid(muzzle_mi):
		muzzle_mi.position = dr["origin"]
		if cam != null and is_instance_valid(cam):
			muzzle_mi.global_basis = cam.global_basis
		muzzle_mi.scale = Vector3.ONE * muzzle_sc
	if impact_mi != null and is_instance_valid(impact_mi):
		impact_mi.position = dr["target"]
		if cam != null and is_instance_valid(cam):
			impact_mi.global_basis = cam.global_basis
		impact_mi.scale = Vector3.ONE * impact_sc


func _orient_deathray_root(dr: Dictionary) -> void:
	var root: Node3D = dr.get("root", null) as Node3D
	if root == null or not is_instance_valid(root):
		return
	var origin_3d: Vector3 = dr["origin"]
	var target_3d: Vector3 = dr["target"]
	var diff: Vector3 = target_3d - origin_3d
	var len_raw: float = diff.length()
	var dist_3d: float = maxf(0.8, len_raw)
	var dir: Vector3 = (diff / len_raw) if len_raw > 0.0005 else Vector3.FORWARD

	var fwd_neg_z: Vector3 = -dir
	var up_ref: Vector3 = Vector3.RIGHT if absf(dir.dot(Vector3.UP)) > 0.94 else Vector3.UP
	var right_x: Vector3 = up_ref.cross(fwd_neg_z)
	if right_x.length_squared() < 0.0001:
		right_x = Vector3.RIGHT
	else:
		right_x = right_x.normalized()
	var true_y: Vector3 = fwd_neg_z.cross(right_x).normalized()

	root.position = origin_3d
	root.basis = Basis(right_x, true_y, fwd_neg_z)
	dr["dist"] = dist_3d

	var sight_mi: MeshInstance3D = dr.get("sight_mi", null) as MeshInstance3D
	var sight_mat: ShaderMaterial = dr.get("sight_mat", null) as ShaderMaterial
	var rib_0: MeshInstance3D = dr.get("rib_0", null) as MeshInstance3D
	var rib_60: MeshInstance3D = dr.get("rib_60", null) as MeshInstance3D
	var rib_120: MeshInstance3D = dr.get("rib_120", null) as MeshInstance3D
	var rib_mat: ShaderMaterial = dr.get("rib_mat", null) as ShaderMaterial

	var mid_z := Vector3(0.0, 0.0, -dist_3d * 0.5)
	if sight_mi != null and is_instance_valid(sight_mi):
		sight_mi.position = mid_z
		sight_mi.scale.y = dist_3d
	if sight_mat != null:
		sight_mat.set_shader_parameter("tile_v", maxf(2.0, dist_3d * 0.85))
	for rib in [rib_0, rib_60, rib_120]:
		if rib != null and is_instance_valid(rib):
			rib.position = mid_z
			rib.scale.y = dist_3d
	if rib_mat != null:
		rib_mat.set_shader_parameter("tile_v", maxf(2.0, dist_3d * 0.72))
	var muzzle_mi: MeshInstance3D = dr.get("muzzle_mi", null) as MeshInstance3D
	var impact_mi: MeshInstance3D = dr.get("impact_mi", null) as MeshInstance3D
	if muzzle_mi != null and is_instance_valid(muzzle_mi):
		muzzle_mi.position = origin_3d
	if impact_mi != null and is_instance_valid(impact_mi):
		impact_mi.position = target_3d


func spawn_colossal_deathray(
	ray_id: String,
	origin_3d: Vector3,
	target_3d: Vector3,
	width: float = 2.5,
	duration: float = 2.2,
	warmup: float = 0.78,
	primary_col: Color = Color("#ff2a68"),
	core_col: Color = Color("#fff4fa"),
	damage: int = 44
) -> Dictionary:
	_ensure_nihilus_pixel_vfx_assets()
	_remove_deathray_by_id(ray_id)

	var eff_w: float = maxf(0.45, width)
	var dist_3d: float = maxf(0.8, origin_3d.distance_to(target_3d))

	var root := Node3D.new()
	add_child(root)

	var rib_basis_0 := Basis(Vector3.RIGHT, Vector3.BACK, Vector3.DOWN)

	# 1. Warmup Sightline Ribbon (thin 0.30m pixel-plasma warning beam along -Z)
	var sight_qm := QuadMesh.new()
	sight_qm.size = Vector2(0.30, 1.0)
	var sight_mat := ShaderMaterial.new()
	sight_mat.shader = _deathray_pixel_sh
	if _nihilus_ray_alb != null:
		sight_mat.set_shader_parameter("alb_tex", _nihilus_ray_alb)
	if _nihilus_ray_nrm != null:
		sight_mat.set_shader_parameter("nrm_tex", _nihilus_ray_nrm)
	if _nihilus_ray_emi != null:
		sight_mat.set_shader_parameter("emi_tex", _nihilus_ray_emi)
	var warn_col: Color = primary_col.lightened(0.18)
	sight_mat.set_shader_parameter("tint_color", Color(warn_col.r, warn_col.g, warn_col.b, 0.85))
	sight_mat.set_shader_parameter("tile_v", maxf(2.0, dist_3d * 0.85))
	sight_mat.set_shader_parameter("scroll_speed", 9.5)
	sight_mat.set_shader_parameter("energy", 1.65)
	var sight_mi := MeshInstance3D.new()
	sight_mi.layers = 2
	sight_mi.mesh = sight_qm
	sight_mi.material_override = sight_mat
	sight_mi.basis = rib_basis_0
	sight_mi.scale = Vector3(1.0, dist_3d, 1.0)
	sight_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(sight_mi)

	# 2. Three Intersected Pixel 2D3D Plasma Quads rolled at 0 deg, 60 deg, 120 deg around -Z
	var rib_qm := QuadMesh.new()
	rib_qm.size = Vector2(eff_w * 1.38, 1.0)
	var rib_mat := ShaderMaterial.new()
	rib_mat.shader = _deathray_pixel_sh
	if _nihilus_ray_alb != null:
		rib_mat.set_shader_parameter("alb_tex", _nihilus_ray_alb)
	if _nihilus_ray_nrm != null:
		rib_mat.set_shader_parameter("nrm_tex", _nihilus_ray_nrm)
	if _nihilus_ray_emi != null:
		rib_mat.set_shader_parameter("emi_tex", _nihilus_ray_emi)
	var beam_tint: Color = Color.WHITE.lerp(primary_col, 0.28)
	rib_mat.set_shader_parameter("tint_color", Color(beam_tint.r, beam_tint.g, beam_tint.b, 1.0))
	rib_mat.set_shader_parameter("tile_v", maxf(2.0, dist_3d * 0.72))
	rib_mat.set_shader_parameter("scroll_speed", 7.8)
	rib_mat.set_shader_parameter("energy", 1.75)

	var rib_0 := MeshInstance3D.new()
	rib_0.layers = 2
	rib_0.mesh = rib_qm
	rib_0.material_override = rib_mat
	rib_0.basis = rib_basis_0
	rib_0.scale = Vector3(1.0, dist_3d, 1.0)
	rib_0.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(rib_0)

	var rib_60 := MeshInstance3D.new()
	rib_60.layers = 2
	rib_60.mesh = rib_qm
	rib_60.material_override = rib_mat
	rib_60.basis = Basis(Vector3.FORWARD, deg_to_rad(60.0)) * rib_basis_0
	rib_60.scale = Vector3(1.0, dist_3d, 1.0)
	rib_60.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(rib_60)

	var rib_120 := MeshInstance3D.new()
	rib_120.layers = 2
	rib_120.mesh = rib_qm
	rib_120.material_override = rib_mat
	rib_120.basis = Basis(Vector3.FORWARD, deg_to_rad(120.0)) * rib_basis_0
	rib_120.scale = Vector3(1.0, dist_3d, 1.0)
	rib_120.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(rib_120)

	# 3. Pixel 2D3D Eclipse Muzzle Maw Billboard (child of self at origin_3d, row 0)
	var cap_tint: Color = Color.WHITE.lerp(primary_col, 0.22)
	var cap_emi: Color = Color.WHITE.lerp(primary_col, 0.42)
	var muzzle_qm := QuadMesh.new()
	muzzle_qm.size = Vector2(eff_w * 1.65, eff_w * 1.65)
	var muzzle_mat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_cap_alb,
		_nihilus_cap_nrm,
		_nihilus_cap_emi,
		4.0,
		2.0,
		0.0,
		0.0,
		cap_tint,
		cap_emi,
		1.65
	)
	var muzzle_mi := MeshInstance3D.new()
	muzzle_mi.layers = 2
	muzzle_mi.mesh = muzzle_qm
	muzzle_mi.material_override = muzzle_mat
	muzzle_mi.position = origin_3d
	muzzle_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(muzzle_mi)

	# 4. Pixel 2D3D Obliteration Impact Vortex Billboard (child of self at target_3d, row 1)
	var impact_qm := QuadMesh.new()
	impact_qm.size = Vector2(eff_w * 1.55, eff_w * 1.55)
	var impact_mat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_cap_alb,
		_nihilus_cap_nrm,
		_nihilus_cap_emi,
		4.0,
		2.0,
		0.0,
		1.0,
		cap_tint,
		cap_emi,
		1.65
	)
	var impact_mi := MeshInstance3D.new()
	impact_mi.layers = 2
	impact_mi.mesh = impact_qm
	impact_mi.material_override = impact_mat
	impact_mi.position = target_3d
	impact_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(impact_mi)

	var warming: bool = warmup > 0.0
	sight_mi.visible = warming
	rib_0.visible = not warming
	rib_60.visible = not warming
	rib_120.visible = not warming
	impact_mi.visible = not warming

	var rec: Dictionary = {
		"ray_id": ray_id,
		"root": root,
		"sight_mi": sight_mi,
		"sight_mat": sight_mat,
		"rib_0": rib_0,
		"rib_60": rib_60,
		"rib_120": rib_120,
		"rib_mat": rib_mat,
		"muzzle_mi": muzzle_mi,
		"muzzle_mat": muzzle_mat,
		"impact_mi": impact_mi,
		"impact_mat": impact_mat,
		"muzzle_scale": 0.45 if warming else 1.0,
		"impact_scale": 1.0,
		"origin": origin_3d,
		"target": target_3d,
		"dist": dist_3d,
		"width": eff_w,
		"life": maxf(0.10, duration),
		"max_life": maxf(0.10, duration),
		"warmup": maxf(0.0, warmup),
		"max_warmup": maxf(0.01, warmup),
		"was_warming": warming,
		"primary_col": primary_col,
		"core_col": core_col,
		"damage": damage,
		"hit_cds": {},
		"spark_cd": 0.0,
		"elapsed_total": 0.0,
		"elapsed_fire": 0.0,
	}
	_orient_deathray_root(rec)
	var cam0: Camera3D = get_viewport().get_camera_3d() if get_viewport() != null else null
	_orient_deathray_caps(rec, cam0)
	_deathrays.append(rec)
	return rec


func update_colossal_deathray_pose(ray_id: String, origin_3d: Vector3, target_3d: Vector3) -> void:
	for dr in _deathrays:
		if String(dr.get("ray_id", "")) == ray_id:
			dr["origin"] = origin_3d
			dr["target"] = target_3d
			_orient_deathray_root(dr)
			return


func has_active_deathray() -> bool:
	for dr in _deathrays:
		var rnode: Node = dr.get("root", null)
		if rnode != null and is_instance_valid(rnode):
			if float(dr.get("warmup", 0.0)) > 0.0 or float(dr.get("life", 0.0)) > 0.0:
				return true
	return false


func _tick_deathrays(delta: float, cam: Camera3D = null) -> void:
	var eff_cam: Camera3D = cam
	if eff_cam == null and get_viewport() != null:
		eff_cam = get_viewport().get_camera_3d()

	var dri: int = _deathrays.size() - 1
	while dri >= 0:
		var dr: Dictionary = _deathrays[dri]
		var root: Node3D = dr.get("root", null) as Node3D
		if root == null or not is_instance_valid(root):
			_free_deathray_rec(dr)
			_deathrays.remove_at(dri)
			dri -= 1
			continue

		var hcds: Dictionary = dr["hit_cds"]
		for hk in hcds.keys():
			hcds[hk] = maxf(0.0, float(hcds[hk]) - delta)

		var sight_mi: MeshInstance3D = dr["sight_mi"] as MeshInstance3D
		var sight_mat: ShaderMaterial = dr["sight_mat"] as ShaderMaterial
		var rib_0: MeshInstance3D = dr["rib_0"] as MeshInstance3D
		var rib_60: MeshInstance3D = dr["rib_60"] as MeshInstance3D
		var rib_120: MeshInstance3D = dr["rib_120"] as MeshInstance3D
		var rib_mat: ShaderMaterial = dr["rib_mat"] as ShaderMaterial
		var muzzle_mi: MeshInstance3D = dr["muzzle_mi"] as MeshInstance3D
		var muzzle_mat: ShaderMaterial = dr["muzzle_mat"] as ShaderMaterial
		var impact_mi: MeshInstance3D = dr["impact_mi"] as MeshInstance3D
		var impact_mat: ShaderMaterial = dr["impact_mat"] as ShaderMaterial

		var eff_w: float = float(dr["width"])
		var dist_3d: float = float(dr["dist"])
		var p_col: Color = dr["primary_col"]
		var c_col: Color = dr["core_col"]
		var target_3d: Vector3 = dr["target"]

		var el_tot: float = float(dr.get("elapsed_total", 0.0)) + delta
		dr["elapsed_total"] = el_tot
		var cap_col_idx: float = floor(fmod(el_tot * 14.0, 4.0))
		muzzle_mat.set_shader_parameter("col_idx", cap_col_idx)
		impact_mat.set_shader_parameter("col_idx", cap_col_idx)

		var wu: float = float(dr["warmup"])
		if wu > 0.0:
			wu = maxf(0.0, wu - delta)
			dr["warmup"] = wu
			var wp: float = clampf(1.0 - (wu / float(dr["max_warmup"])), 0.0, 1.0)
			sight_mi.visible = true
			rib_0.visible = false
			rib_60.visible = false
			rib_120.visible = false
			muzzle_mi.visible = true
			impact_mi.visible = false
			var s_pulse: float = 0.78 + 0.62 * absf(sin(wp * 26.0))
			sight_mi.scale = Vector3(s_pulse, dist_3d, 1.0)
			var w_col: Color = p_col.lightened(0.18)
			sight_mat.set_shader_parameter("tint_color", Color(w_col.r, w_col.g, w_col.b, lerpf(0.45, 0.96, wp)))
			sight_mat.set_shader_parameter("energy", 1.40 + 0.55 * absf(sin(wp * 24.0)))
			dr["muzzle_scale"] = lerpf(0.42, 0.94, wp)
			muzzle_mat.set_shader_parameter("emissive_energy", lerpf(1.10, 1.75, wp))
			_orient_deathray_caps(dr, eff_cam)
			if wu <= 0.0:
				dr["was_warming"] = false
				spawn_burst(target_3d, p_col, 10, 7.6, true)
				spawn_shockwave_ring(Vector3(target_3d.x, maxf(0.08, target_3d.y), target_3d.z), maxf(2.4, eff_w * 2.2), p_col, 13.5, true)
				add_trauma(0.24)
		else:
			var life: float = float(dr["life"]) - delta
			dr["life"] = life
			if life <= 0.0:
				_free_deathray_rec(dr)
				_deathrays.remove_at(dri)
				dri -= 1
				continue

			sight_mi.visible = false
			rib_0.visible = true
			rib_60.visible = true
			rib_120.visible = true
			muzzle_mi.visible = true
			impact_mi.visible = true

			var el_f: float = float(dr.get("elapsed_fire", 0.0)) + delta
			dr["elapsed_fire"] = el_f
			var open_env: float = clampf(el_f / 0.14, 0.0, 1.0)
			var fade_env: float = clampf(life / 0.22, 0.0, 1.0)
			var env: float = minf(open_env, fade_env)
			var pulse: float = 1.0 + 0.08 * sin(el_f * 28.0)

			rib_0.scale = Vector3(env * pulse, dist_3d, 1.0)
			rib_60.scale = Vector3(env * pulse, dist_3d, 1.0)
			rib_120.scale = Vector3(env * pulse, dist_3d, 1.0)

			var b_tint: Color = Color.WHITE.lerp(p_col, 0.28)
			rib_mat.set_shader_parameter("tint_color", Color(b_tint.r, b_tint.g, b_tint.b, fade_env))
			rib_mat.set_shader_parameter("energy", 1.75 * (0.92 + 0.12 * sin(el_f * 24.0)))

			var cap_sc: float = env * (1.0 + 0.07 * sin(el_f * 22.0))
			dr["muzzle_scale"] = cap_sc
			dr["impact_scale"] = cap_sc
			muzzle_mat.set_shader_parameter("emissive_energy", 1.65 * fade_env)
			impact_mat.set_shader_parameter("emissive_energy", 1.72 * fade_env)
			_orient_deathray_caps(dr, eff_cam)

			var spk_cd: float = float(dr.get("spark_cd", 0.0)) - delta
			if spk_cd <= 0.0:
				spk_cd = 0.10
				spawn_burst(target_3d, p_col, 5, 6.4, true)
				if randf() < 0.45:
					spawn_dash_ring(target_3d, randf_range(0.0, TAU), c_col)
			dr["spark_cd"] = spk_cd

			add_trauma(delta * 0.34)
			if int(dr["damage"]) > 0 and fade_env > 0.12:
				active_beam_hazards.append({
					"from": dr["origin"],
					"to": dr["target"],
					"width": eff_w,
					"damage": int(dr["damage"]),
					"hit_cds": dr["hit_cds"],
					"is_3d_beam": true,
					"is_deathray": true,
				})
		dri -= 1


func spawn_abyssal_shackle_chain(
	chain_id: String,
	anchor_3d: Vector3,
	target_node: Node3D,
	duration: float,
	col: Color = Color("#d254ff")
) -> void:
	_ensure_nihilus_pixel_vfx_assets()
	remove_abyssal_shackle_chain(chain_id)
	if target_node == null or not is_instance_valid(target_node):
		return

	var root := Node3D.new()
	root.position = anchor_3d
	add_child(root)

	# 1. Pixel 2D3D Abyssal Rune Obelisk Stake (row 0, Y-billboarded toward cam)
	var stake_qm := QuadMesh.new()
	stake_qm.size = Vector2(2.2, 2.2)
	var cc_tint: Color = Color.WHITE.lerp(col, 0.22)
	var cc_emi: Color = Color.WHITE.lerp(col, 0.45)
	var stake_mat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_cc_alb,
		_nihilus_cc_nrm,
		_nihilus_cc_emi,
		4.0,
		6.0,
		0.0,
		0.0,
		cc_tint,
		cc_emi,
		1.55
	)
	var stake_mi := MeshInstance3D.new()
	stake_mi.layers = 2
	stake_mi.mesh = stake_qm
	stake_mi.material_override = stake_mat
	stake_mi.position = Vector3(0.0, 0.96, 0.0)
	stake_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(stake_mi)

	# 2. Flat Pixel Ground Rune Decal (sigil_x0.png, FILTER_NEAREST)
	var rune_qm := QuadMesh.new()
	rune_qm.size = Vector2(2.4, 2.4)
	var rune_mat := StandardMaterial3D.new()
	rune_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	rune_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	rune_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	rune_mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
	rune_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	if _nihilus_sigil_tex != null:
		rune_mat.albedo_texture = _nihilus_sigil_tex
		rune_mat.emission_texture = _nihilus_sigil_tex
	rune_mat.albedo_color = Color(1.0, 1.0, 1.0, 0.92)
	rune_mat.emission_enabled = true
	rune_mat.emission = Color.WHITE.lerp(col, 0.30)
	rune_mat.emission_energy_multiplier = 1.32
	var rune_decal := MeshInstance3D.new()
	rune_decal.mesh = rune_qm
	rune_decal.material_override = rune_mat
	rune_decal.position = Vector3(0.0, 0.06, 0.0)
	rune_decal.rotation = Vector3(-PI * 0.5, 0.0, 0.0)
	rune_decal.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(rune_decal)

	# 3. 12 Articulated Pixel 2D3D Rune Chain Link Billboards (row 1, screen-rolled along tangent)
	var link_mats: Array[ShaderMaterial] = []
	for k in range(4):
		link_mats.append(_make_vfx_sprite_mat(
			_nihilus_cc_alb,
			_nihilus_cc_nrm,
			_nihilus_cc_emi,
			4.0,
			6.0,
			float(k),
			1.0,
			cc_tint,
			cc_emi,
			1.62
		))
	var link_qm := QuadMesh.new()
	link_qm.size = Vector2(0.92, 0.92)
	var links: Array[MeshInstance3D] = []
	for li in range(12):
		var lmi := MeshInstance3D.new()
		lmi.layers = 2
		lmi.mesh = link_qm
		lmi.material_override = link_mats[li % 4]
		lmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		root.add_child(lmi)
		links.append(lmi)

	var rec: Dictionary = {
		"chain_id": chain_id,
		"root": root,
		"stake_mi": stake_mi,
		"stake_mat": stake_mat,
		"rune_decal": rune_decal,
		"rune_mat": rune_mat,
		"link_mats": link_mats,
		"links": links,
		"anchor": anchor_3d,
		"target_node": target_node,
		"life": maxf(0.15, duration),
		"max_life": maxf(0.15, duration),
		"elapsed": 0.0,
		"col": col,
	}
	var cam0: Camera3D = get_viewport().get_camera_3d() if get_viewport() != null else null
	_update_shackle_chain_links(rec, 0.0, cam0)
	_shackle_chains.append(rec)


func remove_abyssal_shackle_chain(chain_id: String) -> void:
	var i: int = _shackle_chains.size() - 1
	while i >= 0:
		var sc: Dictionary = _shackle_chains[i]
		if String(sc.get("chain_id", "")) == chain_id:
			var rnode: Node = sc.get("root", null)
			if rnode != null and is_instance_valid(rnode):
				rnode.queue_free()
			_shackle_chains.remove_at(i)
		i -= 1


func _update_shackle_chain_links(sc: Dictionary, delta: float, cam: Camera3D = null) -> void:
	var anchor_3d: Vector3 = sc["anchor"]
	var target_node: Node3D = sc["target_node"] as Node3D
	if target_node == null or not is_instance_valid(target_node):
		return
	var eff_cam: Camera3D = cam
	if eff_cam == null and get_viewport() != null:
		eff_cam = get_viewport().get_camera_3d()

	var fade_c: float = clampf(float(sc["life"]) / 0.25, 0.0, 1.0)
	var stake_mi: MeshInstance3D = sc.get("stake_mi", null) as MeshInstance3D
	if stake_mi != null and is_instance_valid(stake_mi):
		if eff_cam != null and is_instance_valid(eff_cam):
			var dc_s := Vector3(eff_cam.global_position.x - anchor_3d.x, 0.0, eff_cam.global_position.z - anchor_3d.z)
			var yaw_s: float = atan2(dc_s.x, dc_s.z) if dc_s.length_squared() > 0.0001 else 0.0
			stake_mi.global_rotation = Vector3(0.0, yaw_s, 0.0)
		stake_mi.scale = Vector3.ONE * lerpf(0.25, 1.0, fade_c)

	var rune_decal: MeshInstance3D = sc.get("rune_decal", null) as MeshInstance3D
	if rune_decal != null and is_instance_valid(rune_decal):
		rune_decal.rotation.y += delta * 1.4

	var p0: Vector3 = anchor_3d + Vector3(0.0, 0.92, 0.0)
	var p1: Vector3 = target_node.global_position + Vector3(0.0, 0.85, 0.0)
	var total_dist: float = maxf(0.2, p0.distance_to(p1))
	var sag_amp: float = clampf(0.36 - total_dist * 0.03, 0.08, 0.34)

	var links_arr: Array = sc["links"]
	var link_cnt: int = links_arr.size()
	var link_len_sc: float = clampf((total_dist / maxf(1.0, float(link_cnt))) / 0.58, 0.72, 1.55)
	for i in range(link_cnt):
		var lmi: MeshInstance3D = links_arr[i] as MeshInstance3D
		if lmi == null or not is_instance_valid(lmi):
			continue
		var u: float = (float(i) + 0.5) / float(link_cnt)
		var pt: Vector3 = p0.lerp(p1, u) + Vector3(0.0, -sag_amp * sin(u * PI), 0.0)
		var u_a: float = maxf(0.0, u - 0.04)
		var u_b: float = minf(1.0, u + 0.04)
		var pa: Vector3 = p0.lerp(p1, u_a) + Vector3(0.0, -sag_amp * sin(u_a * PI), 0.0)
		var pb: Vector3 = p0.lerp(p1, u_b) + Vector3(0.0, -sag_amp * sin(u_b * PI), 0.0)
		var t_dir: Vector3 = pb - pa
		if t_dir.length_squared() < 0.0001:
			t_dir = Vector3.FORWARD
		else:
			t_dir = t_dir.normalized()

		lmi.position = pt - anchor_3d
		if eff_cam != null and is_instance_valid(eff_cam):
			var cb: Basis = eff_cam.global_basis
			var tx: float = t_dir.dot(cb.x)
			var ty: float = t_dir.dot(cb.y)
			if tx * tx + ty * ty > 0.0001:
				var roll_a: float = atan2(ty, tx)
				lmi.global_basis = cb * Basis(Vector3.BACK, roll_a)
			else:
				lmi.global_basis = cb
		else:
			var up_ref: Vector3 = Vector3.RIGHT if absf(t_dir.dot(Vector3.UP)) > 0.94 else Vector3.UP
			var side_x: Vector3 = t_dir
			var fwd_z: Vector3 = side_x.cross(up_ref).normalized()
			var up_y: Vector3 = fwd_z.cross(side_x).normalized()
			lmi.basis = Basis(side_x, up_y, fwd_z)
		lmi.scale = Vector3(link_len_sc * fade_c, fade_c, 1.0)


func _tick_shackle_chains(delta: float, cam: Camera3D = null) -> void:
	var sci: int = _shackle_chains.size() - 1
	while sci >= 0:
		var sc: Dictionary = _shackle_chains[sci]
		var life: float = float(sc["life"]) - delta
		sc["life"] = life
		var el: float = float(sc.get("elapsed", 0.0)) + delta
		sc["elapsed"] = el
		var root: Node3D = sc.get("root", null) as Node3D
		var target_node: Node3D = sc.get("target_node", null) as Node3D
		if life <= 0.0 or root == null or not is_instance_valid(root) or target_node == null or not is_instance_valid(target_node):
			if root != null and is_instance_valid(root):
				root.queue_free()
			_shackle_chains.remove_at(sci)
		else:
			_update_shackle_chain_links(sc, delta, cam)
			var fade_c: float = clampf(life / 0.25, 0.0, 1.0)
			var pulse: float = 0.90 + 0.16 * sin(el * 18.0)
			var stake_mat: ShaderMaterial = sc.get("stake_mat", null) as ShaderMaterial
			if stake_mat != null:
				stake_mat.set_shader_parameter("col_idx", floor(fmod(el * 8.0, 4.0)))
				stake_mat.set_shader_parameter("emissive_energy", 1.55 * fade_c * pulse)
			var rune_mat: StandardMaterial3D = sc.get("rune_mat", null) as StandardMaterial3D
			if rune_mat != null:
				rune_mat.albedo_color.a = 0.92 * fade_c
				rune_mat.emission_energy_multiplier = 1.32 * fade_c * pulse
			var frame_step: int = int(floor(el * 10.0)) % 4
			var link_mats: Array = sc.get("link_mats", [])
			for k in range(link_mats.size()):
				var lm: ShaderMaterial = link_mats[k] as ShaderMaterial
				if lm != null:
					lm.set_shader_parameter("col_idx", float((frame_step + k) % 4))
					lm.set_shader_parameter("emissive_energy", 1.62 * fade_c * pulse)
		sci -= 1


func spawn_nihilus_pixel_doom_sphere(
	center_3d: Vector3,
	radius: float = 2.6,
	duration: float = 0.95,
	col: Color = Color("#ff2a68"),
	damage: int = 30,
	ground_y: float = 0.0,
	sigil_path: String = "res://assets/vfx/boss_skills/sigil_x0.png"
) -> Dictionary:
	_ensure_nihilus_pixel_vfx_assets()
	var rad: float = maxf(1.2, radius)

	var sp_qm := QuadMesh.new()
	sp_qm.size = Vector2(rad * 2.15, rad * 2.15)
	var sp_tint: Color = Color.WHITE.lerp(col, 0.24)
	var sp_emi: Color = Color.WHITE.lerp(col, 0.46)
	var sp_mat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_doom_alb,
		_nihilus_doom_nrm,
		_nihilus_doom_emi,
		6.0,
		2.0,
		0.0,
		0.0,
		sp_tint,
		sp_emi,
		1.60
	)
	var sp_mi := MeshInstance3D.new()
	sp_mi.layers = 2
	sp_mi.mesh = sp_qm
	sp_mi.material_override = sp_mat
	sp_mi.position = center_3d
	sp_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(sp_mi)

	var sig_mi: MeshInstance3D = null
	var sig_mat: StandardMaterial3D = null
	var sig_tex: Texture2D = AssetLoader.load_png(sigil_path) if sigil_path != "" else _nihilus_sigil_tex
	if sig_tex != null:
		var sig_qm := QuadMesh.new()
		sig_qm.size = Vector2(rad * 1.85, rad * 1.85)
		sig_mat = StandardMaterial3D.new()
		sig_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		sig_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		sig_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
		sig_mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
		sig_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		sig_mat.albedo_texture = sig_tex
		sig_mat.albedo_color = Color(1.0, 1.0, 1.0, 0.92)
		sig_mat.emission_enabled = true
		sig_mat.emission_texture = sig_tex
		sig_mat.emission = Color.WHITE.lerp(col, 0.28)
		sig_mat.emission_energy_multiplier = 1.24
		sig_mi = MeshInstance3D.new()
		sig_mi.mesh = sig_qm
		sig_mi.material_override = sig_mat
		sig_mi.position = Vector3(center_3d.x, ground_y + 0.06, center_3d.z)
		sig_mi.rotation = Vector3(-PI * 0.5, 0.0, 0.0)
		sig_mi.scale = Vector3(0.75, 0.75, 0.75)
		sig_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(sig_mi)

	var cam0: Camera3D = get_viewport().get_camera_3d() if get_viewport() != null else null
	if cam0 != null and is_instance_valid(cam0):
		sp_mi.global_basis = cam0.global_basis
	sp_mi.scale = Vector3.ONE * 0.65

	var rec: Dictionary = {
		"sphere_mi": sp_mi,
		"sphere_mat": sp_mat,
		"sigil_mi": sig_mi,
		"sigil_mat": sig_mat,
		"center": center_3d,
		"radius": rad,
		"life": maxf(0.08, duration),
		"max_life": maxf(0.08, duration),
		"elapsed": 0.0,
		"current_scale": 0.65,
		"col": col,
		"damage": damage,
	}
	_nihilus_doom_spheres.append(rec)
	return rec


func spawn_nihilus_pixel_supernova(
	center_3d: Vector3,
	radius: float = 2.8,
	col: Color = Color("#ff2a68")
) -> void:
	_ensure_nihilus_pixel_vfx_assets()
	var rad: float = maxf(1.2, radius)

	var sn_qm := QuadMesh.new()
	sn_qm.size = Vector2(rad * 2.55, rad * 2.55)
	var sn_tint: Color = Color.WHITE.lerp(col, 0.20)
	var sn_emi: Color = Color.WHITE.lerp(col, 0.44)
	var sn_mat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_doom_alb,
		_nihilus_doom_nrm,
		_nihilus_doom_emi,
		6.0,
		2.0,
		0.0,
		1.0,
		sn_tint,
		sn_emi,
		1.88
	)
	var sn_mi := MeshInstance3D.new()
	sn_mi.layers = 2
	sn_mi.mesh = sn_qm
	sn_mi.material_override = sn_mat
	sn_mi.position = center_3d
	sn_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(sn_mi)

	var cam0: Camera3D = get_viewport().get_camera_3d() if get_viewport() != null else null
	if cam0 != null and is_instance_valid(cam0):
		sn_mi.global_basis = cam0.global_basis
	sn_mi.scale = Vector3.ONE * 0.85

	spawn_burst(center_3d, col, 12, 7.4, true)
	add_trauma(0.14)

	_nihilus_supernovas.append({
		"node": sn_mi,
		"mat": sn_mat,
		"life": 0.72,
		"max_life": 0.72,
		"current_scale": 0.85,
	})


func _tick_nihilus_doom_fx(delta: float, cam: Camera3D = null) -> void:
	var eff_cam: Camera3D = cam
	if eff_cam == null and get_viewport() != null:
		eff_cam = get_viewport().get_camera_3d()

	var dsi: int = _nihilus_doom_spheres.size() - 1
	while dsi >= 0:
		var ds: Dictionary = _nihilus_doom_spheres[dsi]
		var life: float = float(ds["life"]) - delta
		ds["life"] = life
		var el: float = float(ds.get("elapsed", 0.0)) + delta
		ds["elapsed"] = el
		var sp_mi: MeshInstance3D = ds.get("sphere_mi", null) as MeshInstance3D
		var sig_mi: MeshInstance3D = ds.get("sigil_mi", null) as MeshInstance3D
		var rad: float = float(ds["radius"])
		var center_3d: Vector3 = ds["center"]
		if life <= 0.0:
			if sp_mi != null and is_instance_valid(sp_mi):
				sp_mi.queue_free()
			if sig_mi != null and is_instance_valid(sig_mi):
				sig_mi.queue_free()
			_nihilus_doom_spheres.remove_at(dsi)
			var col_d: Color = ds["col"]
			spawn_nihilus_pixel_supernova(center_3d, rad, col_d)
			last_erupted_hazards.append({
				"center": center_3d,
				"radius": rad,
				"damage": int(ds["damage"]),
				"is_sphere_3d": true,
				"height_max": rad,
			})
		else:
			var prog: float = clampf(1.0 - (life / float(ds["max_life"])), 0.0, 1.0)
			var swell: float = lerpf(0.65, 1.08, prog) * (1.0 + 0.06 * sin(el * 22.0))
			ds["current_scale"] = swell
			var sp_mat: ShaderMaterial = ds.get("sphere_mat", null) as ShaderMaterial
			if sp_mat != null:
				sp_mat.set_shader_parameter("col_idx", floor(fmod(el * 12.0, 6.0)))
				var warn_boost: float = 1.0 + (0.45 * absf(sin(prog * 22.0)) if prog > 0.62 else 0.0)
				sp_mat.set_shader_parameter("emissive_energy", (1.45 + prog * 0.55) * warn_boost)
			if sp_mi != null and is_instance_valid(sp_mi):
				if eff_cam != null and is_instance_valid(eff_cam):
					sp_mi.global_basis = eff_cam.global_basis
				sp_mi.scale = Vector3.ONE * swell
			if sig_mi != null and is_instance_valid(sig_mi):
				sig_mi.rotation.y += delta * (1.2 + prog * 2.4)
				var sig_sc: float = lerpf(0.75, 1.04, prog)
				sig_mi.scale = Vector3(sig_sc, sig_sc, sig_sc)
				var sig_mat: StandardMaterial3D = ds.get("sigil_mat", null) as StandardMaterial3D
				if sig_mat != null:
					sig_mat.emission_energy_multiplier = 1.18 + prog * 0.65
		dsi -= 1

	var sni: int = _nihilus_supernovas.size() - 1
	while sni >= 0:
		var sn: Dictionary = _nihilus_supernovas[sni]
		var nlife: float = float(sn["life"]) - delta
		sn["life"] = nlife
		var sn_mi: MeshInstance3D = sn.get("node", null) as MeshInstance3D
		if nlife <= 0.0 or sn_mi == null or not is_instance_valid(sn_mi):
			if sn_mi != null and is_instance_valid(sn_mi):
				sn_mi.queue_free()
			_nihilus_supernovas.remove_at(sni)
		else:
			var np: float = clampf(1.0 - (nlife / float(sn["max_life"])), 0.0, 0.999)
			var sn_sc: float = lerpf(0.84, 1.18, sin(np * PI * 0.65))
			sn["current_scale"] = sn_sc
			var sn_mat: ShaderMaterial = sn.get("mat", null) as ShaderMaterial
			if sn_mat != null:
				sn_mat.set_shader_parameter("col_idx", floor(clampf(np * 6.0, 0.0, 5.0)))
				sn_mat.set_shader_parameter("emissive_energy", 1.92 * (1.0 - np * 0.45))
			if eff_cam != null and is_instance_valid(eff_cam):
				sn_mi.global_basis = eff_cam.global_basis
			sn_mi.scale = Vector3.ONE * sn_sc
		sni -= 1

	_tick_nihilus_apocalypse_fx(delta, eff_cam)


func _clear_nihilus_apocalypse_fx() -> void:
	for pt in _nihilus_portals:
		for k in ["portal_mi", "sig_out", "sig_in", "light"]:
			var n: Node = pt.get(k, null) as Node
			if n != null and is_instance_valid(n):
				n.queue_free()
	_nihilus_portals.clear()
	for gr in _nihilus_godrays:
		for k in ["front_mi", "back_mi"]:
			var n: Node = gr.get(k, null) as Node
			if n != null and is_instance_valid(n):
				n.queue_free()
	_nihilus_godrays.clear()
	for hn in _nihilus_hypernovas:
		for k in ["outer_mi", "inner_mi"]:
			var n: Node = hn.get(k, null) as Node
			if n != null and is_instance_valid(n):
				n.queue_free()
	_nihilus_hypernovas.clear()
	for sp in _nihilus_sky_pillars:
		for k in ["root", "cap_mi", "sig_mi"]:
			var n: Node = sp.get(k, null) as Node
			if n != null and is_instance_valid(n):
				n.queue_free()
	_nihilus_sky_pillars.clear()
	for db in _nihilus_debris:
		var n: Node = db.get("node", null) as Node
		if n != null and is_instance_valid(n):
			n.queue_free()
	_nihilus_debris.clear()


func _sync_nihilus_apocalypse_billboards(cam: Camera3D) -> void:
	if cam == null or not is_instance_valid(cam):
		return
	var cb: Basis = cam.global_basis.orthonormalized()
	var cf: Vector3 = cb.z.normalized()
	for pt in _nihilus_portals:
		var pmi: MeshInstance3D = pt.get("portal_mi", null) as MeshInstance3D
		if pmi != null and is_instance_valid(pmi):
			pmi.global_basis = Basis(cf, float(pt.get("roll", 0.0))) * cb
			pmi.scale = Vector3.ONE * float(pt.get("current_scale", 1.0))
	for gr in _nihilus_godrays:
		var fmi: MeshInstance3D = gr.get("front_mi", null) as MeshInstance3D
		var bmi: MeshInstance3D = gr.get("back_mi", null) as MeshInstance3D
		var sc_g: float = float(gr.get("current_scale", 1.0))
		var rl_g: float = float(gr.get("roll", 0.0))
		if fmi != null and is_instance_valid(fmi):
			fmi.global_basis = Basis(cf, rl_g) * cb
			fmi.scale = Vector3.ONE * sc_g
		if bmi != null and is_instance_valid(bmi):
			bmi.global_basis = Basis(cf, -rl_g * 0.82 + 0.26) * cb
			bmi.scale = Vector3.ONE * (sc_g * 0.84)
	for hn in _nihilus_hypernovas:
		var omi: MeshInstance3D = hn.get("outer_mi", null) as MeshInstance3D
		var imi: MeshInstance3D = hn.get("inner_mi", null) as MeshInstance3D
		var sc_h: float = float(hn.get("current_scale", 1.0))
		var rl_h: float = float(hn.get("roll", 0.0))
		var base_p: Vector3 = hn.get("center", Vector3.ZERO)
		if omi != null and is_instance_valid(omi):
			omi.position = base_p
			omi.global_basis = Basis(cf, rl_h) * cb
			omi.scale = Vector3.ONE * sc_h
		if imi != null and is_instance_valid(imi):
			imi.position = base_p + cf * 0.24
			imi.global_basis = Basis(cf, -rl_h * 1.15 + 0.35) * cb
			imi.scale = Vector3.ONE * (sc_h * 0.62)
	for sp in _nihilus_sky_pillars:
		var cmi: MeshInstance3D = sp.get("cap_mi", null) as MeshInstance3D
		if cmi != null and is_instance_valid(cmi):
			cmi.global_basis = cb
			cmi.scale = Vector3.ONE * float(sp.get("cap_scale", 1.0))
	for db in _nihilus_debris:
		var dmi: MeshInstance3D = db.get("node", null) as MeshInstance3D
		if dmi != null and is_instance_valid(dmi):
			dmi.global_basis = Basis(cf, float(db.get("roll", 0.0))) * cb
			dmi.scale = Vector3.ONE * float(db.get("current_scale", 1.0))


func spawn_tilted_3d_shock_halo(
	center: Vector3,
	max_radius: float = 28.0,
	col: Color = Color("#ffd466"),
	speed: float = 24.0,
	tilt_rot: Vector3 = Vector3(0.48, 0.0, 0.32)
) -> Dictionary:
	var sw: Dictionary = spawn_shockwave_ring(center, max_radius, col, speed, true)
	var mi: MeshInstance3D = sw.get("node", null) as MeshInstance3D
	if mi != null and is_instance_valid(mi):
		mi.position = center
		mi.rotation = tilt_rot
	return sw


func spawn_nihilus_rift_portal(
	center_3d: Vector3,
	radius: float = 8.0,
	duration: float = 2.6,
	is_implosion: bool = false,
	ground_y: float = 0.0
) -> Dictionary:
	_ensure_nihilus_pixel_vfx_assets()
	var rad: float = maxf(2.0, radius)
	var dur: float = maxf(0.25, duration)

	var pqm := QuadMesh.new()
	pqm.size = Vector2(rad * 2.35, rad * 2.35)
	var pmat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_cata_alb,
		_nihilus_cata_nrm,
		_nihilus_cata_emi,
		8.0,
		3.0,
		0.0,
		0.0,
		Color(1.02, 0.90, 1.05, 1.0),
		Color(0.95, 0.72, 1.0, 1.0),
		1.48
	)
	var pmi := MeshInstance3D.new()
	pmi.layers = 2
	pmi.mesh = pqm
	pmi.material_override = pmat
	pmi.position = center_3d
	pmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(pmi)

	var sig_out: MeshInstance3D = null
	var sig_in: MeshInstance3D = null
	var sig_out_mat: StandardMaterial3D = null
	var sig_in_mat: StandardMaterial3D = null
	if _nihilus_sigil_tex != null:
		for si_k in range(2):
			var sqm := QuadMesh.new()
			var s_sz: float = rad * (2.25 if si_k == 0 else 1.38)
			sqm.size = Vector2(s_sz, s_sz)
			var smat := StandardMaterial3D.new()
			smat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
			smat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
			smat.cull_mode = BaseMaterial3D.CULL_DISABLED
			smat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
			smat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
			smat.albedo_texture = _nihilus_sigil_tex
			smat.albedo_color = Color(1.0, 1.0, 1.0, 0.94 if si_k == 0 else 0.88)
			smat.emission_enabled = true
			smat.emission_texture = _nihilus_sigil_tex
			smat.emission = Color("#ff2a68") if si_k == 0 else Color("#ffd466")
			smat.emission_energy_multiplier = 1.42 if si_k == 0 else 1.60
			var smi := MeshInstance3D.new()
			smi.mesh = sqm
			smi.material_override = smat
			smi.position = Vector3(center_3d.x, ground_y + (0.07 if si_k == 0 else 0.11), center_3d.z)
			smi.rotation = Vector3(-PI * 0.5, 0.0, 0.0)
			smi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			add_child(smi)
			if si_k == 0:
				sig_out = smi
				sig_out_mat = smat
			else:
				sig_in = smi
				sig_in_mat = smat

	var pl := OmniLight3D.new()
	pl.light_cull_mask = 1
	pl.light_color = Color("#b84cff") if is_implosion else Color("#ff2a68")
	pl.light_energy = 3.2
	pl.omni_range = rad * 2.8
	pl.omni_attenuation = 1.35
	pl.shadow_enabled = false
	pl.position = Vector3(center_3d.x, ground_y + 2.4, center_3d.z)
	add_child(pl)

	var rec: Dictionary = {
		"portal_mi": pmi,
		"portal_mat": pmat,
		"sig_out": sig_out,
		"sig_in": sig_in,
		"sig_out_mat": sig_out_mat,
		"sig_in_mat": sig_in_mat,
		"light": pl,
		"is_implosion": is_implosion,
		"life": dur,
		"max_life": dur,
		"elapsed": 0.0,
		"roll": 0.0,
		"current_scale": 1.15 if is_implosion else 0.22,
	}
	_nihilus_portals.append(rec)
	var cam0: Camera3D = get_viewport().get_camera_3d() if get_viewport() != null else null
	if cam0 != null:
		_sync_nihilus_apocalypse_billboards(cam0)
	return rec


func spawn_nihilus_godray_crown(
	center_3d: Vector3,
	radius: float = 8.0,
	duration: float = 1.5,
	primary_col: Color = Color("#ff2a68"),
	secondary_col: Color = Color("#ffd466")
) -> Dictionary:
	_ensure_nihilus_pixel_vfx_assets()
	var rad: float = maxf(2.0, radius)
	var dur: float = maxf(0.25, duration)

	var qm := QuadMesh.new()
	qm.size = Vector2(rad * 2.50, rad * 2.50)
	var fmat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_cata_alb,
		_nihilus_cata_nrm,
		_nihilus_cata_emi,
		8.0,
		3.0,
		0.0,
		1.0,
		Color.WHITE.lerp(primary_col, 0.36),
		Color.WHITE.lerp(secondary_col, 0.48),
		1.42
	)
	var fmi := MeshInstance3D.new()
	fmi.layers = 2
	fmi.mesh = qm
	fmi.material_override = fmat
	fmi.position = center_3d
	fmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(fmi)

	var bmat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_cata_alb,
		_nihilus_cata_nrm,
		_nihilus_cata_emi,
		8.0,
		3.0,
		3.0,
		1.0,
		Color.WHITE.lerp(secondary_col, 0.42),
		Color.WHITE.lerp(primary_col, 0.44),
		1.24
	)
	var bmi := MeshInstance3D.new()
	bmi.layers = 2
	bmi.mesh = qm
	bmi.material_override = bmat
	bmi.position = center_3d
	bmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(bmi)

	var rec: Dictionary = {
		"front_mi": fmi,
		"back_mi": bmi,
		"front_mat": fmat,
		"back_mat": bmat,
		"life": dur,
		"max_life": dur,
		"elapsed": 0.0,
		"roll": randf_range(0.0, TAU),
		"current_scale": 0.35,
	}
	_nihilus_godrays.append(rec)
	var cam0: Camera3D = get_viewport().get_camera_3d() if get_viewport() != null else null
	if cam0 != null:
		_sync_nihilus_apocalypse_billboards(cam0)
	return rec


func spawn_nihilus_hypernova(
	center_3d: Vector3,
	radius: float = 6.5,
	duration: float = 1.25,
	primary_col: Color = Color("#ff2a68"),
	secondary_col: Color = Color("#ffd466"),
	with_tilted_rings: bool = false
) -> void:
	_ensure_nihilus_pixel_vfx_assets()
	var rad: float = maxf(1.8, radius)
	var dur: float = maxf(0.35, duration)

	var oqm := QuadMesh.new()
	oqm.size = Vector2(rad * 2.75, rad * 2.75)
	var omat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_cata_alb,
		_nihilus_cata_nrm,
		_nihilus_cata_emi,
		8.0,
		3.0,
		0.0,
		2.0,
		Color.WHITE.lerp(primary_col, 0.38),
		Color.WHITE.lerp(primary_col, 0.56),
		1.42
	)
	var omi := MeshInstance3D.new()
	omi.layers = 2
	omi.mesh = oqm
	omi.material_override = omat
	omi.position = center_3d
	omi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(omi)

	var imat: ShaderMaterial = _make_vfx_sprite_mat(
		_nihilus_cata_alb,
		_nihilus_cata_nrm,
		_nihilus_cata_emi,
		8.0,
		3.0,
		0.0,
		2.0,
		Color.WHITE.lerp(secondary_col, 0.44),
		Color.WHITE.lerp(secondary_col, 0.58),
		1.52
	)
	var imi := MeshInstance3D.new()
	imi.layers = 2
	imi.mesh = oqm
	imi.material_override = imat
	imi.position = center_3d
	imi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(imi)

	spawn_burst(center_3d, primary_col, 14, 9.5, true)
	spawn_burst(center_3d, secondary_col, 10, 7.8, true)
	if with_tilted_rings:
		spawn_tilted_3d_shock_halo(center_3d, rad * 2.8, primary_col, rad * 3.4, Vector3(deg_to_rad(28.0), 0.0, deg_to_rad(18.0)))
		spawn_tilted_3d_shock_halo(center_3d, rad * 2.4, secondary_col, rad * 2.9, Vector3(deg_to_rad(-26.0), deg_to_rad(35.0), deg_to_rad(-22.0)))

	_nihilus_hypernovas.append({
		"center": center_3d,
		"outer_mi": omi,
		"inner_mi": imi,
		"outer_mat": omat,
		"inner_mat": imat,
		"life": dur,
		"max_life": dur,
		"roll": randf_range(0.0, TAU),
		"current_scale": 0.55,
	})
	var cam0: Camera3D = get_viewport().get_camera_3d() if get_viewport() != null else null
	if cam0 != null:
		_sync_nihilus_apocalypse_billboards(cam0)


func spawn_nihilus_sky_pillar(
	base_pos: Vector3,
	width: float = 3.6,
	height: float = 28.0,
	duration: float = 1.65,
	col: Color = Color("#ff2a68"),
	scroll_up: bool = true
) -> Dictionary:
	_ensure_nihilus_pixel_vfx_assets()
	var eff_w: float = maxf(1.0, width)
	var eff_h: float = maxf(6.0, height)
	var dur: float = maxf(0.25, duration)

	var root := Node3D.new()
	root.position = base_pos
	add_child(root)

	var pqm := QuadMesh.new()
	pqm.size = Vector2(eff_w, eff_h)
	var pmat := ShaderMaterial.new()
	pmat.shader = _deathray_pixel_sh
	if _nihilus_pillar_alb != null:
		pmat.set_shader_parameter("alb_tex", _nihilus_pillar_alb)
	if _nihilus_pillar_nrm != null:
		pmat.set_shader_parameter("nrm_tex", _nihilus_pillar_nrm)
	if _nihilus_pillar_emi != null:
		pmat.set_shader_parameter("emi_tex", _nihilus_pillar_emi)
	var ptint: Color = Color.WHITE.lerp(col, 0.42)
	pmat.set_shader_parameter("tint_color", Color(ptint.r, ptint.g, ptint.b, 1.0))
	pmat.set_shader_parameter("tile_v", maxf(2.0, eff_h / 6.2))
	pmat.set_shader_parameter("scroll_speed", 7.2 if scroll_up else -8.4)
	pmat.set_shader_parameter("energy", 1.52)

	for deg_y in [0.0, 60.0, 120.0]:
		var mi := MeshInstance3D.new()
		mi.layers = 2
		mi.mesh = pqm
		mi.material_override = pmat
		mi.position = Vector3(0.0, eff_h * 0.5, 0.0)
		mi.rotation.y = deg_to_rad(deg_y)
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		root.add_child(mi)

	var cap_mi: MeshInstance3D = null
	var cap_mat: ShaderMaterial = null
	if _nihilus_cap_alb != null:
		var cqm := QuadMesh.new()
		cqm.size = Vector2(eff_w * 1.95, eff_w * 1.95)
		cap_mat = _make_vfx_sprite_mat(
			_nihilus_cap_alb,
			_nihilus_cap_nrm,
			_nihilus_cap_emi,
			4.0,
			2.0,
			0.0,
			1.0,
			Color.WHITE.lerp(col, 0.24),
			Color.WHITE.lerp(col, 0.44),
			1.85
		)
		cap_mi = MeshInstance3D.new()
		cap_mi.layers = 2
		cap_mi.mesh = cqm
		cap_mi.material_override = cap_mat
		cap_mi.position = base_pos + Vector3(0.0, 0.95, 0.0)
		cap_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(cap_mi)

	var sig_mi: MeshInstance3D = null
	var sig_mat: StandardMaterial3D = null
	if _nihilus_sigil_tex != null:
		var sqm := QuadMesh.new()
		sqm.size = Vector2(eff_w * 2.15, eff_w * 2.15)
		sig_mat = StandardMaterial3D.new()
		sig_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		sig_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		sig_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
		sig_mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
		sig_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		sig_mat.albedo_texture = _nihilus_sigil_tex
		sig_mat.albedo_color = Color(1.0, 1.0, 1.0, 0.92)
		sig_mat.emission_enabled = true
		sig_mat.emission_texture = _nihilus_sigil_tex
		sig_mat.emission = col
		sig_mat.emission_energy_multiplier = 1.48
		sig_mi = MeshInstance3D.new()
		sig_mi.mesh = sqm
		sig_mi.material_override = sig_mat
		sig_mi.position = base_pos + Vector3(0.0, 0.08, 0.0)
		sig_mi.rotation = Vector3(-PI * 0.5, 0.0, 0.0)
		sig_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(sig_mi)

	var rec: Dictionary = {
		"root": root,
		"pmat": pmat,
		"ptint": ptint,
		"cap_mi": cap_mi,
		"cap_mat": cap_mat,
		"sig_mi": sig_mi,
		"sig_mat": sig_mat,
		"life": dur,
		"max_life": dur,
		"elapsed": 0.0,
		"cap_scale": 0.45,
	}
	_nihilus_sky_pillars.append(rec)
	var cam0: Camera3D = get_viewport().get_camera_3d() if get_viewport() != null else null
	if cam0 != null:
		_sync_nihilus_apocalypse_billboards(cam0)
	return rec


func spawn_nihilus_debris_storm(
	origin_3d: Vector3,
	count: int = 24,
	speed: float = 11.5,
	ground_y: float = 0.0,
	mode: String = "mixed"
) -> void:
	_ensure_nihilus_pixel_vfx_assets()
	if _nihilus_debris_alb == null:
		return
	var cam0: Camera3D = get_viewport().get_camera_3d() if get_viewport() != null else null
	for i in range(maxi(1, count)):
		var is_feather: bool = true
		if mode == "bones":
			is_feather = false
		elif mode == "mixed":
			is_feather = (i % 2 == 0)
		var row_i: float = 0.0 if is_feather else 1.0
		var col0: int = randi() % 8
		var sz_d: float = randf_range(1.45, 2.35) if is_feather else randf_range(1.25, 2.05)
		var qm := QuadMesh.new()
		qm.size = Vector2(sz_d, sz_d)
		var dmat: ShaderMaterial = _make_vfx_sprite_mat(
			_nihilus_debris_alb,
			_nihilus_debris_nrm,
			_nihilus_debris_emi,
			8.0,
			2.0,
			float(col0),
			row_i,
			Color.WHITE,
			Color.WHITE,
			1.42 if is_feather else 1.58
		)
		var mi := MeshInstance3D.new()
		mi.layers = 2
		mi.mesh = qm
		mi.material_override = dmat
		var ang: float = (float(i) / float(maxi(1, count))) * TAU + randf_range(-0.22, 0.22)
		var r0_d: float = randf_range(2.2, 6.2)
		mi.position = origin_3d + Vector3(cos(ang) * r0_d, randf_range(-1.2, 3.8), sin(ang) * r0_d)
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(mi)

		var h_spd: float = speed * randf_range(0.55, 1.25)
		var v_spd: float = speed * (randf_range(0.35, 0.95) if is_feather else randf_range(0.42, 1.05))
		var life_d: float = randf_range(1.75, 2.55) if is_feather else randf_range(1.45, 2.20)
		var rec: Dictionary = {
			"node": mi,
			"mat": dmat,
			"vel": Vector3(cos(ang) * h_spd, v_spd, sin(ang) * h_spd),
			"is_feather": is_feather,
			"ground_y": ground_y,
			"life": life_d,
			"max_life": life_d,
			"elapsed": 0.0,
			"phase": randf_range(0.0, TAU),
			"col0": col0,
			"roll": randf_range(0.0, TAU),
			"roll_spd": randf_range(-4.5, 4.5),
			"current_scale": 1.0,
		}
		_nihilus_debris.append(rec)
	if cam0 != null:
		_sync_nihilus_apocalypse_billboards(cam0)


func _tick_nihilus_apocalypse_fx(delta: float, cam: Camera3D = null) -> void:
	# 1. Abyssal Rift Portals & Singularity Horizons
	var pti: int = _nihilus_portals.size() - 1
	while pti >= 0:
		var pt: Dictionary = _nihilus_portals[pti]
		var life: float = float(pt["life"]) - delta
		pt["life"] = life
		var el: float = float(pt["elapsed"]) + delta
		pt["elapsed"] = el
		if life <= 0.0:
			for k in ["portal_mi", "sig_out", "sig_in", "light"]:
				var n: Node = pt.get(k, null) as Node
				if n != null and is_instance_valid(n):
					n.queue_free()
			_nihilus_portals.remove_at(pti)
		else:
			var prog: float = clampf(1.0 - (life / float(pt["max_life"])), 0.0, 1.0)
			var is_imp: bool = bool(pt["is_implosion"])
			var sc_p: float
			if is_imp:
				sc_p = lerpf(0.45, 1.18, minf(1.0, prog * 3.5)) * (1.0 if prog < 0.72 else lerpf(1.0, 0.14, (prog - 0.72) / 0.28))
			else:
				var open_u: float = minf(1.0, prog / 0.18)
				var close_u: float = 1.0 if prog < 0.80 else clampf((1.0 - prog) / 0.20, 0.0, 1.0)
				sc_p = lerpf(0.18, 1.08, open_u * open_u * (3.0 - 2.0 * open_u)) * close_u
			pt["current_scale"] = maxf(0.06, sc_p)
			pt["roll"] = float(pt["roll"]) + delta * (2.6 if is_imp else 0.75)
			var pmat: ShaderMaterial = pt.get("portal_mat", null) as ShaderMaterial
			if pmat != null:
				pmat.set_shader_parameter("col_idx", floor(fmod(el * (16.0 if is_imp else 11.0), 8.0)))
				pmat.set_shader_parameter("emissive_energy", (1.58 + prog * 0.45) if is_imp else (1.48 * clampf(life / 0.35, 0.0, 1.0)))
			var so: MeshInstance3D = pt.get("sig_out", null) as MeshInstance3D
			var si: MeshInstance3D = pt.get("sig_in", null) as MeshInstance3D
			if so != null and is_instance_valid(so):
				so.rotation.y += delta * (1.8 if is_imp else 0.85)
				var s_sc: float = lerpf(1.05, 0.28, prog) if is_imp else clampf(sc_p, 0.15, 1.08)
				so.scale = Vector3(s_sc, s_sc, s_sc)
			if si != null and is_instance_valid(si):
				si.rotation.y -= delta * (2.8 if is_imp else 1.45)
				var s_sc2: float = lerpf(1.0, 0.18, prog) if is_imp else clampf(sc_p * 1.04, 0.15, 1.12)
				si.scale = Vector3(s_sc2, s_sc2, s_sc2)
			var pl: OmniLight3D = pt.get("light", null) as OmniLight3D
			if pl != null and is_instance_valid(pl):
				pl.light_energy = 3.2 * clampf(sc_p, 0.0, 1.2)
		pti -= 1

	# 2. Piercing 12-Spear God-Ray Crowns
	var gri: int = _nihilus_godrays.size() - 1
	while gri >= 0:
		var gr: Dictionary = _nihilus_godrays[gri]
		var life: float = float(gr["life"]) - delta
		gr["life"] = life
		var el: float = float(gr["elapsed"]) + delta
		gr["elapsed"] = el
		if life <= 0.0:
			for k in ["front_mi", "back_mi"]:
				var n: Node = gr.get(k, null) as Node
				if n != null and is_instance_valid(n):
					n.queue_free()
			_nihilus_godrays.remove_at(gri)
		else:
			var prog: float = clampf(1.0 - (life / float(gr["max_life"])), 0.0, 1.0)
			var env: float = minf(1.0, prog / 0.16) * (1.0 if prog < 0.72 else clampf((1.0 - prog) / 0.28, 0.0, 1.0))
			gr["current_scale"] = lerpf(0.35, 1.22, minf(1.0, prog * 1.45)) * (0.45 + 0.55 * env)
			gr["roll"] = float(gr["roll"]) + delta * 1.25
			var cf_idx: float = floor(fmod(el * 12.0, 8.0))
			var fmat: ShaderMaterial = gr.get("front_mat", null) as ShaderMaterial
			var bmat: ShaderMaterial = gr.get("back_mat", null) as ShaderMaterial
			if fmat != null:
				fmat.set_shader_parameter("col_idx", cf_idx)
				fmat.set_shader_parameter("emissive_energy", 1.44 * env)
			if bmat != null:
				bmat.set_shader_parameter("col_idx", fmod(cf_idx + 4.0, 8.0))
				bmat.set_shader_parameter("emissive_energy", 1.24 * env)
		gri -= 1

	# 3. Colossal Multi-Wave Apocalypse Hypernovas
	var hni: int = _nihilus_hypernovas.size() - 1
	while hni >= 0:
		var hn: Dictionary = _nihilus_hypernovas[hni]
		var life: float = float(hn["life"]) - delta
		hn["life"] = life
		if life <= 0.0:
			for k in ["outer_mi", "inner_mi"]:
				var n: Node = hn.get(k, null) as Node
				if n != null and is_instance_valid(n):
					n.queue_free()
			_nihilus_hypernovas.remove_at(hni)
		else:
			var prog: float = clampf(1.0 - (life / float(hn["max_life"])), 0.0, 0.999)
			hn["current_scale"] = lerpf(0.58, 1.32, sin(prog * PI * 0.62))
			hn["roll"] = float(hn["roll"]) + delta * 0.55
			var col_f: float = floor(clampf(prog * 8.0, 0.0, 7.0))
			var emi_e: float = 1.44 * (1.0 - prog * 0.38)
			var omat: ShaderMaterial = hn.get("outer_mat", null) as ShaderMaterial
			var imat: ShaderMaterial = hn.get("inner_mat", null) as ShaderMaterial
			if omat != null:
				omat.set_shader_parameter("col_idx", col_f)
				omat.set_shader_parameter("emissive_energy", emi_e)
			if imat != null:
				imat.set_shader_parameter("col_idx", clampf(col_f - 1.0, 0.0, 7.0))
				imat.set_shader_parameter("emissive_energy", emi_e * 1.08)
		hni -= 1

	# 4. 3-Plane Sky-Piercing Apocalypse Pillars
	var spi: int = _nihilus_sky_pillars.size() - 1
	while spi >= 0:
		var sp: Dictionary = _nihilus_sky_pillars[spi]
		var life: float = float(sp["life"]) - delta
		sp["life"] = life
		var el: float = float(sp["elapsed"]) + delta
		sp["elapsed"] = el
		if life <= 0.0:
			for k in ["root", "cap_mi", "sig_mi"]:
				var n: Node = sp.get(k, null) as Node
				if n != null and is_instance_valid(n):
					n.queue_free()
			_nihilus_sky_pillars.remove_at(spi)
		else:
			var prog: float = clampf(1.0 - (life / float(sp["max_life"])), 0.0, 1.0)
			var w_in: float = minf(1.0, prog / 0.12)
			var fade_out: float = 1.0 if prog < 0.70 else clampf((1.0 - prog) / 0.30, 0.0, 1.0)
			var w_sc: float = lerpf(0.18, 1.08, w_in) * (0.25 + 0.75 * fade_out)
			var root: Node3D = sp.get("root", null) as Node3D
			if root != null and is_instance_valid(root):
				root.scale = Vector3(w_sc, minf(1.0, prog / 0.09), w_sc)
				root.rotation.y += delta * 1.45
			var pmat: ShaderMaterial = sp.get("pmat", null) as ShaderMaterial
			if pmat != null:
				var ptint: Color = sp["ptint"]
				pmat.set_shader_parameter("tint_color", Color(ptint.r, ptint.g, ptint.b, fade_out))
				pmat.set_shader_parameter("energy", 1.54 * fade_out)
			sp["cap_scale"] = (0.55 + 0.65 * w_in) * fade_out
			var cmat: ShaderMaterial = sp.get("cap_mat", null) as ShaderMaterial
			if cmat != null:
				cmat.set_shader_parameter("col_idx", floor(fmod(el * 12.0, 4.0)))
				cmat.set_shader_parameter("emissive_energy", 1.85 * fade_out)
			var smi: MeshInstance3D = sp.get("sig_mi", null) as MeshInstance3D
			var smat: StandardMaterial3D = sp.get("sig_mat", null) as StandardMaterial3D
			if smi != null and is_instance_valid(smi):
				smi.rotation.y += delta * 1.9
			if smat != null:
				smat.albedo_color.a = 0.92 * fade_out
				smat.emission_energy_multiplier = 1.48 * fade_out
		spi -= 1

	# 5. Ballistic Dark-Seraph Feathers & X-Ray Bone / Gold Rib Shards
	var dbi: int = _nihilus_debris.size() - 1
	while dbi >= 0:
		var db: Dictionary = _nihilus_debris[dbi]
		var life: float = float(db["life"]) - delta
		db["life"] = life
		var el: float = float(db["elapsed"]) + delta
		db["elapsed"] = el
		var dmi: MeshInstance3D = db.get("node", null) as MeshInstance3D
		if life <= 0.0 or dmi == null or not is_instance_valid(dmi):
			if dmi != null and is_instance_valid(dmi):
				dmi.queue_free()
			_nihilus_debris.remove_at(dbi)
		else:
			var is_f: bool = bool(db["is_feather"])
			var vel: Vector3 = db["vel"]
			var gy_d: float = float(db["ground_y"])
			var ph_d: float = float(db["phase"])
			if is_f:
				vel.y = maxf(-3.6, vel.y - 6.5 * delta)
				vel.x *= maxf(0.0, 1.0 - delta * 1.25)
				vel.z *= maxf(0.0, 1.0 - delta * 1.25)
				var flutter := Vector3(cos(el * 6.5 + ph_d) * 2.2, 0.0, sin(el * 5.8 + ph_d) * 2.2)
				dmi.position += (vel + flutter) * delta
				if dmi.position.y < gy_d + 0.18:
					dmi.position.y = gy_d + 0.18
					vel.y = 0.0
					vel.x *= 0.65
					vel.z *= 0.65
			else:
				vel.y -= 21.0 * delta
				dmi.position += vel * delta
				if dmi.position.y < gy_d + 0.28:
					dmi.position.y = gy_d + 0.28
					vel.y = absf(vel.y) * 0.36 if absf(vel.y) > 1.8 else 0.0
					vel.x *= 0.72
					vel.z *= 0.72
			db["vel"] = vel
			db["roll"] = float(db["roll"]) + float(db["roll_spd"]) * delta
			var fade_d: float = clampf(life / 0.45, 0.0, 1.0)
			db["current_scale"] = 0.35 + 0.65 * fade_d
			var dmat: ShaderMaterial = db.get("mat", null) as ShaderMaterial
			if dmat != null:
				dmat.set_shader_parameter("col_idx", float((int(db["col0"]) + int(floor(el * (6.5 if is_f else 10.5)))) % 8))
				dmat.set_shader_parameter("emissive_energy", (1.55 if is_f else 1.75) * fade_d)
		dbi -= 1

	_sync_nihilus_apocalypse_billboards(cam)
