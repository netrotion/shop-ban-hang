class_name World3DMap
extends Node3D

## True 3D Multi-Biome HD-2D Sandbox World (88m x 88m X-Z with real 3D elevations, stairs,
## arched timber bridge over animated pixel water, Shrine Boss Arena, Emerald Forest,
## Stepped Stone Quarry & Crystal Grotto, Obsidian Crimson Rift, and 3D Base Building!)

const WORLD_BOUND: float = 56.0

var mats: Dictionary = {}
var foliage_green: ShaderMaterial
var foliage_blossom: ShaderMaterial
var water_mat: ShaderMaterial
var flora_mat: ShaderMaterial
var flora_mmi: MultiMeshInstance3D = null
var _flora_entries: Array[Dictionary] = []
var poly_mesher: PolygonalGridMesher = null

var resource_nodes: Array[ResourceNode3D] = []
var static_colliders: Array[Dictionary] = [] # {"pos": Vector2, "r": float, "min_y": float, "max_y": float}
var placed_stations: Array[Dictionary] = []  # {"kind": String, "pos": Vector3, "node": Node3D}
var station_visuals: Array[Dictionary] = []  # Live 24-view x 8-frame True 2D3D stations + organic firelight
var banner_frames: Array[BannerFrame3D] = [] # Placed interactive Picture Banner Frames (Clipboard/File images!)
var _station_sparks: Array[Dictionary] = []  # Rising crisp 3D pixel ember sparks above torches & furnaces
var _spark_mesh: QuadMesh = null
var _spark_mat_gold: StandardMaterial3D = null
var _spark_mat_orange: StandardMaterial3D = null
var brazier_lights: Array[OmniLight3D] = []
var _spin_props: Array[Node3D] = []

var altar_world_pos: Vector3 = Vector3(0.0, 0.0, -12.0)
var spawn_world_pos: Vector3 = Vector3(0.0, 0.0, 1.5)
var quarry_qa_pos: Vector3 = Vector3(6.0, 0.0, 1.5)


func setup() -> void:
	var w_shader: Shader = load("res://shaders/pixel_world_pbr.gdshader") as Shader
	var f_shader: Shader = load("res://shaders/lowpoly_foliage_pbr.gdshader") as Shader
	var wat_shader: Shader = load("res://shaders/water_hd2d.gdshader") as Shader

	mats["flagstone"] = _make_world_mat(w_shader, "flagstone", Color(0.96, 0.95, 1.0), 0.78)
	(mats["flagstone"] as ShaderMaterial).set_shader_parameter("damp_strength", 0.14)
	mats["ashlar"] = _make_world_mat(w_shader, "ashlar", Color(0.96, 0.95, 1.02), 0.78)
	(mats["ashlar"] as ShaderMaterial).set_shader_parameter("damp_strength", 0.14)
	mats["grass"] = _make_world_mat(w_shader, "grass_meadow", Color(0.98, 1.0, 0.96), 0.94)
	(mats["grass"] as ShaderMaterial).set_shader_parameter("texel_world_scale", 0.125)
	(mats["grass"] as ShaderMaterial).set_shader_parameter("normal_depth", 0.34)
	(mats["grass"] as ShaderMaterial).set_shader_parameter("damp_strength", 0.0)
	(mats["grass"] as ShaderMaterial).set_shader_parameter("specular_base", 0.05)
	(mats["grass"] as ShaderMaterial).set_shader_parameter("organic_detile", true)
	mats["cliff"] = _make_world_mat(w_shader, "cliff_rock", Color(0.92, 0.94, 1.02), 0.82)
	mats["obsidian"] = _make_world_mat(w_shader, "obsidian_rift", Color(0.98, 0.86, 0.94), 0.74)
	mats["wood"] = _make_world_mat(w_shader, "wood_deck", Color(1.0, 0.97, 0.93), 0.80)
	(mats["wood"] as ShaderMaterial).set_shader_parameter("damp_strength", 0.06)
	(mats["wood"] as ShaderMaterial).set_shader_parameter("specular_base", 0.12)

	# 100% Pixel Low-Poly Object Materials (Metals, Faceted Crystals, Selective Forge Embers, Pixel Flames & 64x64 Blueprint!)
	mats["metal_gold"] = _make_pixel_obj_mat("metal_trim", Color("#e8be52"), 0.68, 0.34, Color("#f5c249"), 0.08)
	mats["metal_copper"] = _make_pixel_obj_mat("metal_trim", Color("#eb8234"), 0.68, 0.32)
	mats["metal_iron"] = _make_pixel_obj_mat("metal_trim", Color("#b8cce6"), 0.66, 0.34)
	mats["metal_dark"] = _make_pixel_obj_mat("metal_trim", Color("#4e536e"), 0.54, 0.46)
	mats["crystal_cyan"] = _make_pixel_obj_mat("crystal_facet", Color("#8ef6ff"), 0.22, 0.20, Color("#3ad6ff"), 1.32)
	mats["crystal_crimson"] = _make_pixel_obj_mat("crystal_facet", Color("#ff989e"), 0.22, 0.22, Color("#ff3852"), 1.35)
	mats["crystal_amber"] = _make_pixel_obj_mat("crystal_facet", Color("#ffe082"), 0.16, 0.24, Color("#ff9832"), 1.38)
	mats["ember"] = _make_pixel_obj_mat("forge_ember", Color("#f2e6dc"), 0.04, 0.82, Color("#ff781f"), 0.78, "forge_ember_emissive")
	var flame_m: StandardMaterial3D = _make_pixel_obj_mat("flame_pixel", Color("#ff8a2e"), 0.0, 0.50, Color("#ffaa2e"), 0.52, "flame_pixel_emissive")
	flame_m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mats["flame_pixel"] = flame_m

	var bp_mat := StandardMaterial3D.new()
	bp_mat.albedo_texture = AssetLoader.load_png("res://assets/tiles/blueprint_scroll_albedo.png")
	bp_mat.normal_enabled = true
	bp_mat.normal_texture = AssetLoader.load_png("res://assets/tiles/blueprint_scroll_normal.png")
	bp_mat.normal_scale = 0.95
	bp_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	bp_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	bp_mat.alpha_scissor_threshold = 0.45
	bp_mat.roughness = 0.78
	mats["blueprint"] = bp_mat

	foliage_green = ShaderMaterial.new()
	foliage_green.shader = f_shader
	foliage_green.set_shader_parameter("albedo_tex", AssetLoader.load_png("res://assets/tiles/foliage_leaf_tile_albedo.png"))
	foliage_green.set_shader_parameter("normal_tex", AssetLoader.load_png("res://assets/tiles/foliage_leaf_tile_normal.png"))
	foliage_green.set_shader_parameter("wind_amp", 0.08)

	foliage_blossom = ShaderMaterial.new()
	foliage_blossom.shader = f_shader
	foliage_blossom.set_shader_parameter("albedo_tex", AssetLoader.load_png("res://assets/tiles/foliage_blossom_tile_albedo.png"))
	foliage_blossom.set_shader_parameter("normal_tex", AssetLoader.load_png("res://assets/tiles/foliage_blossom_tile_normal.png"))
	foliage_blossom.set_shader_parameter("wind_amp", 0.10)

	water_mat = ShaderMaterial.new()
	water_mat.shader = wat_shader

	var flora_shader: Shader = load("res://shaders/meadow_flora_pbr.gdshader") as Shader
	flora_mat = ShaderMaterial.new()
	flora_mat.shader = flora_shader
	flora_mat.set_shader_parameter("albedo_atlas", AssetLoader.load_png("res://assets/tiles/meadow_flora_albedo.png"))
	flora_mat.set_shader_parameter("normal_atlas", AssetLoader.load_png("res://assets/tiles/meadow_flora_normal.png"))
	flora_mat.set_shader_parameter("wind_amp", 0.045)
	flora_mat.set_shader_parameter("wind_speed", 1.65)

	poly_mesher = PolygonalGridMesher.new()
	poly_mesher.name = "PolygonalGridMesher"
	add_child(poly_mesher)
	poly_mesher.setup()

	_build_terrain_and_biomes()
	_build_shrine_architecture_and_altar()
	_spawn_world_resource_nodes()


func _make_world_mat(sh: Shader, prefix: String, tint_c: Color, rough: float) -> ShaderMaterial:
	var m := ShaderMaterial.new()
	m.shader = sh
	m.set_shader_parameter("albedo_tex", AssetLoader.load_png("res://assets/tiles/" + prefix + "_albedo.png"))
	m.set_shader_parameter("normal_tex", AssetLoader.load_png("res://assets/tiles/" + prefix + "_normal.png"))
	m.set_shader_parameter("texel_world_scale", 0.5)
	m.set_shader_parameter("tint", tint_c)
	m.set_shader_parameter("roughness_val", rough)
	return m


func _make_pixel_obj_mat(
	prefix: String,
	tint_c: Color,
	metal: float = 0.2,
	rough: float = 0.45,
	emi_col: Color = Color.BLACK,
	emi_energy: float = 0.0,
	emi_tex_prefix: String = ""
) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	var alb_t: Texture2D = AssetLoader.load_png("res://assets/tiles/" + prefix + "_albedo.png")
	var nrm_t: Texture2D = AssetLoader.load_png("res://assets/tiles/" + prefix + "_normal.png")
	m.albedo_texture = alb_t
	m.albedo_color = tint_c
	m.normal_enabled = true
	m.normal_texture = nrm_t
	m.normal_scale = 1.15
	m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	m.metallic = metal
	m.roughness = rough
	if emi_energy > 0.01:
		m.emission_enabled = true
		m.emission_texture = AssetLoader.load_png("res://assets/tiles/" + emi_tex_prefix + ".png") if emi_tex_prefix != "" else alb_t
		m.emission = emi_col
		m.emission_energy_multiplier = emi_energy
	return m


func _add_box(sz: Vector3, pos: Vector3, mat: Material, rot_deg: Vector3 = Vector3.ZERO, add_cyl_r: float = 0.0) -> MeshInstance3D:
	var b := BoxMesh.new()
	b.size = sz
	var mi := MeshInstance3D.new()
	mi.mesh = b
	mi.position = pos
	mi.rotation_degrees = rot_deg
	mi.material_override = mat
	add_child(mi)
	if add_cyl_r > 0.0:
		static_colliders.append({"pos": Vector2(pos.x, pos.z), "r": add_cyl_r, "min_y": pos.y - sz.y * 0.5, "max_y": pos.y + sz.y * 0.5})
	return mi


func _build_terrain_and_biomes() -> void:
	# Clean, completely flat 128m x 128m Pixel-PBR Feature & Item Development Sandbox Plane (Y = 0.0)
	_add_box(Vector3(128.0, 1.0, 128.0), Vector3(0.0, -0.5, 0.0), mats["grass"])
	# Strict 16-State Dual-Grid Octagonal Sanctuary Plaza at (0, 0) replacing rigid 90-degree square pad!
	_build_default_polygonal_sanctuary_plaza()
	# GPU-batched 3D Pixel-PBR Wildflowers & Wild Grass Tufts (1 draw call, zero collision!)
	rebuild_meadow_flora(1.0)


func _build_default_polygonal_sanctuary_plaza() -> void:
	if poly_mesher == null:
		return
	poly_mesher.clear_ground()
	# 7x7 logical footprint omitting the 4 outer corners -> crisp 45-degree chamfered Octagonal Sanctuary Plaza!
	for gz in range(-3, 4):
		for gx in range(-3, 4):
			if abs(gx) == 3 and abs(gz) == 3:
				continue
			poly_mesher.set_ground_cell(gx, gz, 1)
	# Four cardinal 1x1 polygonal diamond stepping stones outside the octagonal plaza
	for sp in [Vector2i(0, -5), Vector2i(0, 5), Vector2i(-5, 0), Vector2i(5, 0)]:
		poly_mesher.set_ground_cell(sp.x, sp.y, 1)
	poly_mesher.set_rune_dual_cell(0, 0)
	poly_mesher.rebuild_ground_mesh()


func build_polygonal_connectivity_showcase() -> void:
	## Builds a complete multi-tier Polygonal World Connectivity diorama proving:
	##  - 16-State Dual-Grid Ground (Octagonal Plaza + 45-deg Diagonal Bridge + L-Courtyard + 1x1 Diamond Stone)
	##  - 8-Neighbor 3D Chamfered Polygonal Cliff Terraces (CLIFF_GRASS) + Hillside Ramps + 1x1 Octagonal Pillar
	##  - 8-Neighbor Fitted Polygonal Sanctuary Masonry Bastion (STONE_ASHLAR) + Carved 45-deg Stone Stairs
	if poly_mesher == null:
		return
	poly_mesher.clear_ground()
	poly_mesher.clear_blocks()

	# 1. Dual-Grid Polygonal Ground: Octagonal Center Plaza + 45-deg Diagonal Bridge + L-Courtyard + 1x1 Diamond!
	for gz in range(-3, 4):
		for gx in range(-3, 4):
			if abs(gx) == 3 and abs(gz) == 3:
				continue
			poly_mesher.set_ground_cell(gx, gz, 1)
	# 45-degree diagonal stepping bridge linking SE plaza edge to SE stone courtyard!
	poly_mesher.set_ground_cell(3, 2, 1)
	poly_mesher.set_ground_cell(4, 3, 1)
	poly_mesher.set_ground_cell(5, 4, 1)
	for gz in range(3, 6):
		for gx in range(5, 8):
			if gz == 3 and gx == 7:
				continue
			poly_mesher.set_ground_cell(gx, gz, 1)
	# Standalone 1x1 diamond stepping stone & North walkway spur
	poly_mesher.set_ground_cell(-4, 3, 1)
	poly_mesher.set_ground_cell(0, -5, 1)
	poly_mesher.set_rune_dual_cell(0, 0)

	# 2. Left Wing: CLIFF_GRASS 2-Tier L-Shaped Polygonal Cliff Terrace + 45-deg Hillside Ramps + 1x1 Octagonal Pillar
	for gz in range(-5, 0):
		for gx in range(-7, -3):
			if gx == -4 and gz == -1:
				continue # Open bay for concave inner L-miter + Ramp N!
			poly_mesher.set_block(gx, 0, gz, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_CLIFF_GRASS)
	# Tier 2 upper cliff crown (shows Top/Mid/Base strata + seamless step-up bevel caps!)
	for gz in range(-5, -2):
		for gx in range(-7, -4):
			poly_mesher.set_block(gx, 1, gz, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_CLIFF_GRASS)
	# 45-degree polygonal hillside ramps ascending onto Tier 1 & Tier 2!
	poly_mesher.set_block(-4, 0, -1, PolygonalGridMesher.CELL_RAMP_N, PolygonalGridMesher.THEME_CLIFF_GRASS)
	poly_mesher.set_block(-4, 1, -4, PolygonalGridMesher.CELL_RAMP_W, PolygonalGridMesher.THEME_CLIFF_GRASS)
	# Standalone 1x1 grass-capped octagonal cliff boulder proving 4-corner 45-deg chamfer!
	poly_mesher.set_block(-6, 0, 1, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_CLIFF_GRASS)

	# 3. Right Wing: STONE_ASHLAR Fitted Polygonal Sanctuary Masonry Bastion + Carved 45-deg Stone Stairs!
	for gz in range(-5, -1):
		for gx in range(4, 8):
			poly_mesher.set_block(gx, 0, gz, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_ASHLAR)
	poly_mesher.set_block(5, 0, -1, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_ASHLAR)
	poly_mesher.set_block(6, 0, -1, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_ASHLAR)
	# Tier 2 L-shaped parapet battlement (shows golden coping bevels + 45-deg stone corner quoins!)
	poly_mesher.set_block(6, 1, -5, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_ASHLAR)
	poly_mesher.set_block(7, 1, -5, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_ASHLAR)
	poly_mesher.set_block(7, 1, -4, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_ASHLAR)
	# 45-degree carved polygonal stone stairways onto Tier 1 and Tier 2!
	poly_mesher.set_block(4, 0, -1, PolygonalGridMesher.CELL_RAMP_N, PolygonalGridMesher.THEME_ASHLAR)
	poly_mesher.set_block(5, 1, -5, PolygonalGridMesher.CELL_RAMP_E, PolygonalGridMesher.THEME_ASHLAR)
	# Standalone 1x1 octagonal stone sentinel plinth
	poly_mesher.set_block(6, 0, 1, PolygonalGridMesher.CELL_SOLID, PolygonalGridMesher.THEME_ASHLAR)

	poly_mesher.rebuild_ground_mesh()
	poly_mesher.rebuild_block_mesh()
	rebuild_meadow_flora(1.0)


func _make_crossed_flora_mesh() -> ArrayMesh:
	# True 32-texels/m (1.0m x 1.0m = 32x32 inner texels) Ground-Pinned Quad for HD-2D Y-Billboard Shader!
	# Zero X-intersection seams, 1:1 pixel match with characters & polygonal tiles, 1/3 the triangles!
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var half_w: float = 0.50
	var y_bot: float = -0.015
	var y_top: float = 0.985
	var p_tl := Vector3(-half_w, y_top, 0.0)
	var p_tr := Vector3(half_w, y_top, 0.0)
	var p_bl := Vector3(-half_w, y_bot, 0.0)
	var p_br := Vector3(half_w, y_bot, 0.0)
	var n_up := Vector3(0.0, 1.0, 0.0)

	st.set_normal(n_up); st.set_uv(Vector2(0.0, 0.0)); st.add_vertex(p_tl)
	st.set_normal(n_up); st.set_uv(Vector2(1.0, 0.0)); st.add_vertex(p_tr)
	st.set_normal(n_up); st.set_uv(Vector2(1.0, 1.0)); st.add_vertex(p_br)

	st.set_normal(n_up); st.set_uv(Vector2(0.0, 0.0)); st.add_vertex(p_tl)
	st.set_normal(n_up); st.set_uv(Vector2(1.0, 1.0)); st.add_vertex(p_br)
	st.set_normal(n_up); st.set_uv(Vector2(0.0, 1.0)); st.add_vertex(p_bl)
	return st.commit()


func rebuild_meadow_flora(density_mult: float = 1.0) -> int:
	if flora_mmi == null or not is_instance_valid(flora_mmi):
		flora_mmi = MultiMeshInstance3D.new()
		flora_mmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		flora_mmi.material_override = flora_mat
		var mm := MultiMesh.new()
		mm.transform_format = MultiMesh.TRANSFORM_3D
		mm.use_custom_data = true
		mm.mesh = _make_crossed_flora_mesh()
		flora_mmi.multimesh = mm
		add_child(flora_mmi)

	_flora_entries.clear()
	var mult_c: float = clampf(density_mult, 0.0, 2.5)
	if mult_c <= 0.001:
		flora_mmi.multimesh.instance_count = 0
		return 0

	var rng := RandomNumberGenerator.new()
	rng.seed = 20260712

	# 1. Cozy Stone-Edge & Octagonal Plaza Border Fringe (anchors masonry organically into the meadow!)
	var fringe_target: int = int(round(92.0 * mult_c))
	var attempts: int = 0
	while _flora_entries.size() < fringe_target and attempts < fringe_target * 14:
		attempts += 1
		var fx: float = rng.randf_range(-9.8, 9.8)
		var fz: float = rng.randf_range(-9.8, 9.8)
		if poly_mesher == null:
			break
		if poly_mesher.has_ground_near(fx, fz, 0.48):
			continue
		if not poly_mesher.has_ground_near(fx, fz, 1.75):
			continue
		var r_fr: float = rng.randf()
		var v_fr: int = 2 if r_fr < 0.38 else (0 if r_fr < 0.70 else (1 if r_fr < 0.82 else (3 + rng.randi() % 5)))
		_append_flora_variant(rng, fx, fz, v_fr, rng.randf_range(0.84, 1.04))

	# 2. Natural Botanical Garden Colonies (harmonized flower beds framed by low grass/clover + calm sunlit clearings!)
	var colony_palettes: Array[Array] = [
		[3, 6], # White Daisies + Golden Buttercups
		[4, 3], # Coral Clover Blossoms + White Daisies
		[5, 7], # Sky Forget-Me-Nots + Soft Lavender
		[6, 4], # Golden Buttercups + Coral Clover
		[3, 5], # White Daisies + Sky Forget-Me-Nots
	]
	var colony_centers: Array[Vector2] = []
	var target_colonies: int = int(round(74.0 * mult_c))
	attempts = 0
	while colony_centers.size() < target_colonies and attempts < target_colonies * 12:
		attempts += 1
		var cx: float = rng.randf_range(-46.0, 46.0)
		var cz: float = rng.randf_range(-46.0, 46.0)
		if poly_mesher != null and poly_mesher.has_ground_near(cx, cz, 1.35):
			continue
		var cp := Vector2(cx, cz)
		var ok_c: bool = true
		for oc in colony_centers:
			if cp.distance_squared_to(oc) < 23.0: # >= 4.8m spacing -> breathable sunlit lawn clearings!
				ok_c = false
				break
		if ok_c:
			colony_centers.append(cp)

	for ci in range(colony_centers.size()):
		var cpos: Vector2 = colony_centers[ci]
		var pal: Array = colony_palettes[ci % colony_palettes.size()]
		var f_main: int = int(pal[0])
		var f_sub: int = int(pal[1])
		# 2..3 focal flower clumps near colony heart
		var n_fl: int = rng.randi_range(2, 3)
		for _fi in range(n_fl):
			var fa: float = rng.randf_range(0.0, TAU)
			var fr: float = sqrt(rng.randf_range(0.0, 1.0)) * 1.15
			var px: float = cpos.x + cos(fa) * fr
			var pz: float = cpos.y + sin(fa) * fr
			if poly_mesher != null and poly_mesher.has_ground_near(px, pz, 0.48):
				continue
			var fv: int = f_main if rng.randf() < 0.72 else f_sub
			_append_flora_variant(rng, px, pz, fv, rng.randf_range(0.88, 1.08))
		# 4..5 lush low grass/clover cushions feathering outward from the flower bed
		var n_gr: int = rng.randi_range(4, 5)
		for _gi in range(n_gr):
			var ga: float = rng.randf_range(0.0, TAU)
			var gr: float = rng.randf_range(0.65, 2.30)
			var gx: float = cpos.x + cos(ga) * gr
			var gz: float = cpos.y + sin(ga) * gr
			if poly_mesher != null and poly_mesher.has_ground_near(gx, gz, 0.48):
				continue
			var gv: int = 0 if rng.randf() < 0.46 else (2 if rng.randf() < 0.74 else 1)
			_append_flora_variant(rng, gx, gz, gv, rng.randf_range(0.84, 1.04))

	# 3. Gentle Low Open-Lawn Clover & Grass Accents (keeps clearings calm & cozy, zero tall spiky clutter!)
	var lawn_target: int = _flora_entries.size() + int(round(105.0 * mult_c))
	attempts = 0
	while _flora_entries.size() < lawn_target and attempts < 800:
		attempts += 1
		var lx: float = rng.randf_range(-46.0, 46.0)
		var lz: float = rng.randf_range(-46.0, 46.0)
		if poly_mesher != null and poly_mesher.has_ground_near(lx, lz, 0.55):
			continue
		var lv: int = 2 if rng.randf() < 0.52 else 0
		_append_flora_variant(rng, lx, lz, lv, rng.randf_range(0.82, 1.00))

	var mm2: MultiMesh = flora_mmi.multimesh
	mm2.instance_count = _flora_entries.size()
	for i in range(_flora_entries.size()):
		var ent: Dictionary = _flora_entries[i]
		mm2.set_instance_transform(i, ent["xform"])
		mm2.set_instance_custom_data(i, ent["custom"])
	return _flora_entries.size()


func _append_flora_variant(rng: RandomNumberGenerator, fx: float, fz: float, variant: int, sc: float) -> void:
	var col_i: int = variant % 4
	var row_i: int = variant / 4
	var sy: float = sc * rng.randf_range(0.92, 1.08)
	# Pure scale + translation (Y-billboard & random flip handled in meadow_flora_pbr.gdshader!)
	var basis := Basis.from_scale(Vector3(sc, sy, sc))
	var xf := Transform3D(basis, Vector3(fx, get_ground_y(fx, fz), fz))
	var cust := Color(float(col_i) / 4.0, float(row_i) / 2.0, rng.randf(), rng.randf())
	_flora_entries.append({"pos": Vector2(fx, fz), "xform": xf, "custom": cust})


func _prune_flora_near(center_xz: Vector2, clear_r: float) -> void:
	if flora_mmi == null or not is_instance_valid(flora_mmi) or flora_mmi.multimesh == null:
		return
	var mm: MultiMesh = flora_mmi.multimesh
	var r2: float = clear_r * clear_r
	var cnt: int = mini(mm.instance_count, _flora_entries.size())
	var zero_xf := Transform3D(Basis.IDENTITY.scaled(Vector3(0.0001, 0.0001, 0.0001)), Vector3(0.0, -20.0, 0.0))
	for i in range(cnt):
		var fp: Vector2 = _flora_entries[i]["pos"]
		if (fp - center_xz).length_squared() <= r2:
			mm.set_instance_transform(i, zero_xf)


func _build_shrine_architecture_and_altar() -> void:
	# Surrounding ruins, braziers, cliffs and boss shrine cleared for Feature & Item Dev Sandbox
	pass


func _ensure_spark_resources() -> void:
	if _spark_mesh != null:
		return
	_spark_mesh = QuadMesh.new()
	_spark_mesh.size = Vector2(0.058, 0.058)
	_spark_mat_gold = StandardMaterial3D.new()
	_spark_mat_gold.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	_spark_mat_gold.albedo_color = Color("#ffe878")
	_spark_mat_gold.emission_enabled = true
	_spark_mat_gold.emission = Color("#ffd448")
	_spark_mat_gold.emission_energy_multiplier = 1.65
	_spark_mat_gold.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	_spark_mat_orange = StandardMaterial3D.new()
	_spark_mat_orange.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	_spark_mat_orange.albedo_color = Color("#ff8a28")
	_spark_mat_orange.emission_enabled = true
	_spark_mat_orange.emission = Color("#ff6e1c")
	_spark_mat_orange.emission_energy_multiplier = 1.45
	_spark_mat_orange.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED


func _spawn_2d3d_station(
	kind: String,
	pos: Vector3,
	sheet_prefix: String,
	quad_size: Vector2,
	quad_y: float,
	contact_scale: Vector2,
	plinth_r: float,
	light_col: Color,
	light_energy: float,
	light_range: float,
	light_offset: Vector3,
	spark_offset: Vector3,
	collider_r: float,
	collider_h: float
) -> Node3D:
	var root := Node3D.new()
	root.position = pos
	add_child(root)

	# Grounded low-profile chamfered octagonal Sanctuary stone footing ring flush with ground/pillar top
	if plinth_r > 0.05:
		var pad := MeshInstance3D.new()
		pad.mesh = LowPolyMeshKit.make_tapered_prism(plinth_r, plinth_r * 0.88, 0.045, 8, 0.0)
		pad.rotation_degrees = Vector3(0.0, 22.5, 0.0)
		pad.material_override = mats["flagstone"]
		pad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		root.add_child(pad)

	var vis := Actor2D3DVisual.new()
	root.add_child(vis)
	vis.setup(sheet_prefix, quad_size, quad_y, 8, 24, contact_scale, Color.BLACK, 0.0, 4.0)
	vis.facing_yaw = 0.0
	vis.elev_top_deg = 17.0
	vis.elev_low_deg = -4.0

	var lgt: OmniLight3D = null
	if light_energy > 0.01:
		lgt = OmniLight3D.new()
		lgt.position = light_offset
		lgt.light_color = light_col
		lgt.light_energy = light_energy
		lgt.light_specular = 0.36
		lgt.omni_range = light_range
		lgt.omni_attenuation = 1.48
		lgt.light_cull_mask = 1
		lgt.shadow_enabled = false
		root.add_child(lgt)

	var ph_seed: float = fmod(absf(pos.x * 1.73 + pos.z * 2.91 + pos.y * 3.17), 8.0)
	station_visuals.append({
		"kind": kind,
		"visual": vis,
		"light": lgt,
		"base_energy": light_energy,
		"light_base_pos": light_offset,
		"spark_offset": spark_offset,
		"phase": ph_seed,
		"spark_cd": randf_range(0.15, 0.45),
		"pos": pos,
	})
	if collider_r > 0.05:
		static_colliders.append({"pos": Vector2(pos.x, pos.z), "r": collider_r, "min_y": pos.y, "max_y": pos.y + collider_h})
	return root


func _spawn_brazier(pos: Vector3, col: Color, energy: float, rng_m: float) -> Node3D:
	return _spawn_2d3d_station(
		"torch",
		pos,
		"res://assets/stations/station_torch",
		Vector2(2.0, 2.0),
		0.76,
		Vector2(0.76, 0.58),
		0.0,
		col,
		energy,
		rng_m,
		Vector3(0.0, 1.32, 0.0),
		Vector3(0.0, 1.18, 0.0),
		0.34,
		1.35
	)


func spawn_node_at(kind: String, x: float, z: float) -> ResourceNode3D:
	var y: float = get_ground_y(x, z)
	var rn := ResourceNode3D.new()
	add_child(rn)
	rn.setup(kind, Vector3(x, y, z), mats, foliage_green, foliage_blossom)
	resource_nodes.append(rn)
	_prune_flora_near(Vector2(x, z), 1.15)
	return rn


func _spawn_node(kind: String, x: float, z: float) -> void:
	spawn_node_at(kind, x, z)


func _spawn_world_resource_nodes() -> void:
	# Cleared pre-spawned trees, rocks, ores, crystals and chests for Feature & Item Dev Sandbox
	pass


func clear_world_objects() -> int:
	var cleared: int = 0
	for rn in resource_nodes:
		if is_instance_valid(rn):
			rn.queue_free()
			cleared += 1
	resource_nodes.clear()
	for st in placed_stations:
		if st.has("node") and is_instance_valid(st["node"]):
			(st["node"] as Node).queue_free()
			cleared += 1
	placed_stations.clear()
	station_visuals.clear()
	for bf in banner_frames:
		if is_instance_valid(bf):
			bf.queue_free()
	banner_frames.clear()
	for spk in _station_sparks:
		var smi: Node = spk.get("node") as Node
		if is_instance_valid(smi):
			smi.queue_free()
	_station_sparks.clear()
	static_colliders.clear()
	brazier_lights.clear()
	_spin_props.clear()
	if poly_mesher != null:
		cleared += poly_mesher.block_cells.size()
		poly_mesher.clear_blocks()
		_build_default_polygonal_sanctuary_plaza()
	if flora_mmi != null and is_instance_valid(flora_mmi) and flora_mmi.multimesh != null and flora_mmi.multimesh.instance_count > 0:
		rebuild_meadow_flora(1.0)
	return cleared


func place_structure(struct_id: String, world_pos: Vector3) -> bool:
	var gx: float = round(world_pos.x)
	var gz: float = round(world_pos.z)
	var gy: float = get_ground_y(gx, gz)
	var p := Vector3(gx, gy, gz)

	if struct_id == "torch_brazier":
		var n: Node3D = _spawn_brazier(p, Color("#ffaa44"), 2.05, 10.5)
		placed_stations.append({"kind": "torch", "pos": p, "node": n})
		_prune_flora_near(Vector2(gx, gz), 0.95)
		return true
	elif struct_id == "workbench":
		var wb_node: Node3D = _spawn_2d3d_station(
			"workbench",
			p,
			"res://assets/stations/station_workbench",
			Vector2(2.5, 2.5),
			0.92,
			Vector2(1.65, 1.15),
			0.0,
			Color("#ffc46b"),
			0.72,
			4.2,
			Vector3(-0.48, 1.16, -0.15),
			Vector3.ZERO,
			0.74,
			1.1
		)
		placed_stations.append({"kind": "workbench", "pos": p, "node": wb_node})
		_prune_flora_near(Vector2(gx, gz), 1.25)
		return true
	elif struct_id == "furnace":
		var fn_node: Node3D = _spawn_2d3d_station(
			"furnace",
			p,
			"res://assets/stations/station_furnace",
			Vector2(3.0, 3.0),
			1.14,
			Vector2(1.85, 1.45),
			0.0,
			Color("#ff8a34"),
			1.78,
			9.2,
			Vector3(0.0, 0.78, 0.95),
			Vector3(0.0, 1.88, -0.06),
			0.82,
			1.9
		)
		placed_stations.append({"kind": "furnace", "pos": p, "node": fn_node})
		_prune_flora_near(Vector2(gx, gz), 1.35)
		return true
	elif struct_id == "banner_frame":
		place_banner_frame(p, 0.0, BannerFrame3D.DEFAULT_SAMPLE_PATH)
		return true
	elif struct_id == "wall_pillar":
		if poly_mesher != null:
			# Live rule-driven 3D Polygonal Ashlar Block placement: auto-fuses seams & chamfers outer corners at 45-deg!
			poly_mesher.place_stackable_block(int(gx), int(gz), PolygonalGridMesher.THEME_ASHLAR)
			_prune_flora_near(Vector2(gx, gz), 1.05)
			return true
		var pm: ArrayMesh = LowPolyMeshKit.make_tapered_prism(0.76, 0.62, 2.30, 8, 0.0)
		var mi := MeshInstance3D.new()
		mi.mesh = pm
		mi.position = p
		mi.material_override = mats["ashlar"]
		add_child(mi)
		static_colliders.append({"pos": Vector2(gx, gz), "r": 0.72, "min_y": gy, "max_y": gy + 2.3})
		placed_stations.append({"kind": "wall", "pos": p, "node": mi})
		_prune_flora_near(Vector2(gx, gz), 1.15)
		return true
	return false


func place_banner_frame(
	world_pos: Vector3,
	yaw_deg: float = 0.0,
	initial_img_path: String = BannerFrame3D.DEFAULT_SAMPLE_PATH
) -> BannerFrame3D:
	var gx: float = snappedf(world_pos.x, 0.5)
	var gz: float = snappedf(world_pos.z, 0.5)
	var gy: float = get_ground_y(gx, gz)
	var p := Vector3(gx, gy, gz)
	var bf := BannerFrame3D.new()
	add_child(bf)
	bf.setup(p, yaw_deg, initial_img_path)
	banner_frames.append(bf)
	placed_stations.append({"kind": "banner_frame", "pos": p, "node": bf})
	static_colliders.append({"pos": Vector2(gx, gz), "r": 0.65, "min_y": gy, "max_y": gy + 2.6, "owner": bf})
	_prune_flora_near(Vector2(gx, gz), 1.25)
	return bf


func find_nearest_banner_frame(pos: Vector3, max_dist: float = 3.2) -> BannerFrame3D:
	var best: BannerFrame3D = null
	var best_d2: float = max_dist * max_dist
	for bf in banner_frames:
		if not is_instance_valid(bf):
			continue
		var d2: float = Vector2(bf.world_pos.x - pos.x, bf.world_pos.z - pos.z).length_squared()
		if d2 <= best_d2:
			best_d2 = d2
			best = bf
	return best


func remove_banner_frame(bf: BannerFrame3D) -> bool:
	if bf == null or not is_instance_valid(bf):
		return false
	banner_frames.erase(bf)
	for i in range(placed_stations.size() - 1, -1, -1):
		if placed_stations[i].get("node") == bf:
			placed_stations.remove_at(i)
	for ci in range(static_colliders.size() - 1, -1, -1):
		if static_colliders[ci].get("owner") == bf:
			static_colliders.remove_at(ci)
	bf.queue_free()
	return true


func has_station_nearby(pos3: Vector3, station_id: int, radius: float = 6.2) -> bool:
	var target_k: String = ""
	if station_id == GameData.Station.WORKBENCH:
		target_k = "workbench"
	elif station_id == GameData.Station.FURNACE:
		target_k = "furnace"
	elif station_id == GameData.Station.ALTAR:
		target_k = "altar"
	else:
		return true
	var r2: float = radius * radius
	for st in placed_stations:
		if String(st["kind"]) == target_k:
			var sp: Vector3 = st["pos"]
			if Vector2(sp.x - pos3.x, sp.z - pos3.z).length_squared() <= r2:
				return true
	return false


func get_ground_y(x: float, z: float) -> float:
	if poly_mesher != null:
		return poly_mesher.get_surface_height(x, z)
	return 0.0


func is_in_water(_x: float, _z: float) -> bool:
	return false


func get_biome_name(_pos: Vector3) -> String:
	return "Mặt Phẳng Thử Nghiệm (Dev Sandbox)"


func resolve_3d_body(pos: Vector3, vel: Vector3, radius: float, delta: float) -> Dictionary:
	var next_p: Vector3 = pos + vel * delta
	next_p.x = clampf(next_p.x, -WORLD_BOUND, WORLD_BOUND)
	next_p.z = clampf(next_p.z, -WORLD_BOUND, WORLD_BOUND)

	# Keep out of deep river water unless crossing bridge
	if is_in_water(next_p.x, next_p.z):
		if absf(next_p.x - (-17.5)) < absf(next_p.x - (-24.5)):
			next_p.x = -17.3
		else:
			next_p.x = -24.7
		vel.x = 0.0

	# Check steep terrace walls (block walking straight into high cliffs without stairs/jumping)
	var cur_gy: float = get_ground_y(pos.x, pos.z)
	var next_gy: float = get_ground_y(next_p.x, next_p.z)
	if next_gy > maxf(pos.y, cur_gy) + 0.58:
		# Try sliding along X or Z independently
		var gy_x: float = get_ground_y(next_p.x, pos.z)
		var gy_z: float = get_ground_y(pos.x, next_p.z)
		if gy_x <= maxf(pos.y, cur_gy) + 0.58:
			next_p.z = pos.z
			vel.z = 0.0
			next_gy = gy_x
		elif gy_z <= maxf(pos.y, cur_gy) + 0.58:
			next_p.x = pos.x
			vel.x = 0.0
			next_gy = gy_z
		else:
			next_p.x = pos.x
			next_p.z = pos.z
			vel.x = 0.0
			vel.z = 0.0
			next_gy = cur_gy

	# Push out of solid 3D static pillars/stations
	var p2 := Vector2(next_p.x, next_p.z)
	for c in static_colliders:
		var cp: Vector2 = c["pos"]
		var min_d: float = float(c["r"]) + radius
		var diff: Vector2 = p2 - cp
		var d2: float = diff.length_squared()
		if d2 < min_d * min_d and d2 > 0.00001:
			var d: float = sqrt(d2)
			p2 = cp + (diff / d) * min_d

	# Push out of intact 3D resource nodes
	for rn in resource_nodes:
		if rn.depleted:
			continue
		var rp := Vector2(rn.position.x, rn.position.z)
		var min_d2: float = rn.radius + radius
		var diff2: Vector2 = p2 - rp
		var d2b: float = diff2.length_squared()
		if d2b < min_d2 * min_d2 and d2b > 0.00001:
			var db: float = sqrt(d2b)
			p2 = rp + (diff2 / db) * min_d2

	next_p.x = p2.x
	next_p.z = p2.y
	var final_gy: float = get_ground_y(next_p.x, next_p.z)
	var on_floor: bool = false
	if next_p.y <= final_gy + 0.02 and vel.y <= 0.0:
		next_p.y = final_gy
		vel.y = 0.0
		on_floor = true

	return {"pos": next_p, "vel": vel, "on_floor": on_floor}


func tick(delta: float, time_acc: float, cam: Camera3D, sun_dir: Vector3 = Vector3(0.0, 0.7, 0.7), banner_day_brightness: float = 0.84) -> void:
	for i in range(brazier_lights.size()):
		var lgt: OmniLight3D = brazier_lights[i]
		if is_instance_valid(lgt):
			lgt.light_energy = 1.75 + 0.22 * sin(time_acc * 6.4 + float(i) * 1.7)
	for sp_i in range(_spin_props.size()):
		var sp: Node3D = _spin_props[sp_i]
		if is_instance_valid(sp):
			sp.rotation.y = time_acc * (1.1 + float(sp_i % 3) * 0.25)

	# Animate all 24-View x 8-Frame True 2D3D Placed Stations (Torch, Workbench, Furnace) + Organic Firelight & Pixel Sparks!
	var st_i: int = station_visuals.size() - 1
	while st_i >= 0:
		var st_d: Dictionary = station_visuals[st_i]
		var vis: Actor2D3DVisual = st_d["visual"] as Actor2D3DVisual
		if not is_instance_valid(vis):
			station_visuals.remove_at(st_i)
			st_i -= 1
			continue
		var ph: float = float(st_d["phase"])
		var col_idx: int = int(floor(time_acc * 10.5 + ph)) % 8
		vis.update_billboard(cam, sun_dir, col_idx, 0.0, 1.45, 1.08)

		var slgt: OmniLight3D = st_d["light"] as OmniLight3D
		if is_instance_valid(slgt):
			var base_e: float = float(st_d["base_energy"])
			var flk: float = sin(time_acc * 8.2 + ph * 2.1) * 0.09 + sin(time_acc * 15.7 + ph * 4.3) * 0.05
			slgt.light_energy = maxf(0.15, base_e * (1.0 + flk))
			var lbase: Vector3 = st_d["light_base_pos"]
			slgt.position = lbase + Vector3(cos(time_acc * 7.4 + ph) * 0.03, sin(time_acc * 11.2 + ph) * 0.025, 0.0)

		var skind: String = String(st_d["kind"])
		var sp_off: Vector3 = st_d["spark_offset"]
		if (skind == "torch" or skind == "furnace") and sp_off.length_squared() > 0.01 and _station_sparks.size() < 42:
			var sp_cd: float = float(st_d["spark_cd"]) - delta
			if sp_cd <= 0.0:
				sp_cd = randf_range(0.28, 0.56) if skind == "torch" else randf_range(0.36, 0.72)
				var spos: Vector3 = st_d["pos"]
				if cam == null or spos.distance_to(cam.global_position) < 30.0:
					_ensure_spark_resources()
					var smi := MeshInstance3D.new()
					smi.mesh = _spark_mesh
					smi.material_override = _spark_mat_gold if randf() < 0.6 else _spark_mat_orange
					smi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
					smi.position = spos + sp_off + Vector3(randf_range(-0.12, 0.12), 0.0, randf_range(-0.12, 0.12))
					add_child(smi)
					_station_sparks.append({
						"node": smi,
						"vel": Vector3(randf_range(-0.16, 0.16), randf_range(0.65, 1.05), randf_range(-0.16, 0.16)),
						"age": 0.0,
						"life": randf_range(0.55, 0.95),
						"sway": randf_range(0.0, TAU),
					})
			st_d["spark_cd"] = sp_cd
		st_i -= 1

	var si: int = _station_sparks.size() - 1
	while si >= 0:
		var spk2: Dictionary = _station_sparks[si]
		var smi2: MeshInstance3D = spk2["node"] as MeshInstance3D
		var age2: float = float(spk2["age"]) + delta
		var life2: float = float(spk2["life"])
		if not is_instance_valid(smi2) or age2 >= life2:
			if is_instance_valid(smi2):
				smi2.queue_free()
			_station_sparks.remove_at(si)
		else:
			spk2["age"] = age2
			var vel2: Vector3 = spk2["vel"]
			var sw2: float = float(spk2["sway"])
			smi2.position += vel2 * delta + Vector3(sin(time_acc * 5.0 + sw2) * 0.12 * delta, 0.0, 0.0)
			var u2: float = 1.0 - (age2 / life2)
			var sc2: float = maxf(0.25, u2 * 1.15)
			smi2.scale = Vector3(sc2, sc2, sc2)
		si -= 1

	var bi: int = banner_frames.size() - 1
	while bi >= 0:
		var bf2: BannerFrame3D = banner_frames[bi]
		if not is_instance_valid(bf2):
			banner_frames.remove_at(bi)
		else:
			bf2.tick(cam, sun_dir, banner_day_brightness)
		bi -= 1

	for rn in resource_nodes:
		if is_instance_valid(rn):
			rn.tick(delta, cam)
