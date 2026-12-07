class_name ResourceNode3D
extends Node3D

## Harvestable Sculpted 3D Resource Node on the 3D HD-2D Map:
##   - tree_oak / tree_blossom (3D trunk + multi-dome swaying scalloped foliage canopy)
##   - rock_stone / ore_copper / ore_iron / crystal_aether / ore_crimson (sculpted 3D rock + protruding ore/crystal shards)
##   - treasure_chest (3D bound gold-trimmed chest -> instant loot pop!)

var node_kind: String = "ore_copper"
var display_name: String = "Mạch Quặng Đồng"
var max_hp: float = 65.0
var hp: float = 65.0
var req_power: int = 0
var radius: float = 0.85
var drop_id: String = "item_ore_copper"
var drop_count: int = 3
var particle_color: Color = Color("#eb8d44")
var is_emissive_drop: bool = false

var depleted: bool = false
var respawn_timer: float = 0.0
var shake_timer: float = 0.0

var visual_root: Node3D
var hp_bg: MeshInstance3D
var hp_fill: MeshInstance3D
var node_light: OmniLight3D


func setup(
	p_kind: String,
	world_pos: Vector3,
	mats: Dictionary,
	foliage_green: ShaderMaterial,
	foliage_blossom: ShaderMaterial
) -> void:
	node_kind = p_kind
	position = world_pos
	visual_root = Node3D.new()
	add_child(visual_root)

	match node_kind:
		"tree_oak", "tree_blossom":
			display_name = "Cây Hoa Cổ Thụ" if node_kind == "tree_blossom" else "Cây Sồi Cổ Thụ"
			max_hp = 55.0
			req_power = 0
			radius = 0.65
			drop_id = "item_wood"
			drop_count = 4
			particle_color = Color("#8f5c38")
			_build_tree_3d(mats["wood"], foliage_blossom if node_kind == "tree_blossom" else foliage_green)
		"rock_stone":
			display_name = "Tảng Đá Mỏ"
			max_hp = 60.0
			req_power = 25
			radius = 0.90
			drop_id = "item_stone"
			drop_count = 4
			particle_color = Color("#6f728a")
			_build_rock_vein(mats["cliff"], null, 0)
		"ore_copper":
			display_name = "Mỏ Quặng Đồng 3D"
			max_hp = 72.0
			req_power = 30
			radius = 0.92
			drop_id = "item_ore_copper"
			drop_count = 3
			particle_color = Color("#f09042")
			_build_rock_vein(mats["cliff"], mats["metal_copper"], 5)
		"ore_iron":
			display_name = "Mỏ Quặng Sắt 3D"
			max_hp = 95.0
			req_power = 35
			radius = 0.95
			drop_id = "item_ore_iron"
			drop_count = 3
			particle_color = Color("#c0d4eb")
			_build_rock_vein(mats["cliff"], mats["metal_iron"], 6)
		"crystal_aether":
			display_name = "Cụm Tinh Thể Aether"
			max_hp = 120.0
			req_power = 55
			radius = 0.95
			drop_id = "item_crystal_aether"
			drop_count = 3
			particle_color = Color("#5ce8ff")
			is_emissive_drop = true
			_build_crystal_cluster(mats["cliff"], mats["crystal_cyan"], Color("#42dcff"))
		"ore_crimson":
			display_name = "Mỏ Huyết Tinh Cổ"
			max_hp = 140.0
			req_power = 60
			radius = 0.95
			drop_id = "item_ore_crimson"
			drop_count = 3
			particle_color = Color("#ff475e")
			is_emissive_drop = true
			_build_crystal_cluster(mats["obsidian"], mats["crystal_crimson"], Color("#ff3852"))
		"treasure_chest":
			display_name = "Rương Kho Báu 3D"
			max_hp = 20.0
			req_power = 0
			radius = 0.72
			drop_id = "item_potion_heal"
			drop_count = 2
			particle_color = Color("#f5cf5e")
			is_emissive_drop = true
			_build_chest_3d(mats["wood"], mats["metal_gold"], mats["crystal_cyan"])

	hp = max_hp
	_build_hp_bar()


func _add_part(mesh: Mesh, pos: Vector3, rot_deg: Vector3, mat: Material) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.mesh = mesh
	mi.position = pos
	mi.rotation_degrees = rot_deg
	mi.material_override = mat
	visual_root.add_child(mi)
	return mi


func _build_tree_3d(bark_mat: Material, leaf_mat: ShaderMaterial) -> void:
	# Faceted 6-sided Pixel Low-Poly gnarled trunk + roots + branches!
	var seed_id: int = abs(int(round(position.x * 13.0 + position.z * 29.0))) % 97 + 1
	var tr: ArrayMesh = LowPolyMeshKit.make_tapered_prism(0.38, 0.22, 2.75, 6, 14.0)
	_add_part(tr, Vector3(0.0, 0.0, 0.0), Vector3(0.0, float(seed_id * 37 % 360), randf_range(-2.5, 2.5)), bark_mat)

	var root_m: ArrayMesh = LowPolyMeshKit.make_tapered_prism(0.24, 0.08, 0.72, 5, 0.0)
	for ri in range(3):
		var ra: float = float(ri) * TAU / 3.0 + float(seed_id) * 0.4
		_add_part(root_m, Vector3(cos(ra) * 0.22, 0.0, sin(ra) * 0.22), Vector3(sin(ra) * 28.0, rad_to_deg(ra), -cos(ra) * 28.0), bark_mat)

	var br: ArrayMesh = LowPolyMeshKit.make_tapered_prism(0.16, 0.08, 1.25, 5, 10.0)
	_add_part(br, Vector3(-0.18, 1.85, 0.08), Vector3(6.0, 12.0, 36.0), bark_mat)
	_add_part(br, Vector3(0.16, 1.92, -0.06), Vector3(-5.0, -18.0, -32.0), bark_mat)

	# True 3D Faceted Pixel Low-Poly Canopy Polyhedra (replaces flat 2D billboard quads!)
	var crowns: Array[Dictionary] = [
		{"r": Vector3(1.52, 1.18, 1.46), "p": Vector3(0.0, 3.35, 0.0), "s": seed_id},
		{"r": Vector3(1.08, 0.88, 1.05), "p": Vector3(-0.98, 2.78, 0.34), "s": seed_id + 11},
		{"r": Vector3(1.06, 0.86, 1.04), "p": Vector3(0.96, 2.84, 0.22), "s": seed_id + 23},
		{"r": Vector3(0.95, 0.80, 0.96), "p": Vector3(-0.12, 2.90, -0.78), "s": seed_id + 37},
		{"r": Vector3(0.86, 0.76, 0.84), "p": Vector3(0.10, 4.18, 0.05), "s": seed_id + 49},
	]
	for cr in crowns:
		var cm: ArrayMesh = LowPolyMeshKit.make_faceted_icosphere(cr["r"], 1, 0.16, int(cr["s"]))
		var mi := MeshInstance3D.new()
		mi.mesh = cm
		mi.position = cr["p"]
		mi.rotation_degrees = Vector3(0.0, float((int(cr["s"]) * 43) % 360), 0.0)
		mi.material_override = leaf_mat
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
		visual_root.add_child(mi)


func _build_rock_vein(rock_mat: Material, nugget_mat: Material, nugget_count: int) -> void:
	var seed_id: int = abs(int(round(position.x * 17.0 - position.z * 31.0))) % 89 + 1
	var r1: ArrayMesh = LowPolyMeshKit.make_faceted_icosphere(Vector3(0.92, 0.68, 0.86), 1, 0.22, seed_id)
	_add_part(r1, Vector3(0.0, 0.46, 0.0), Vector3(4.0, float(seed_id * 29 % 360), -3.0), rock_mat)
	var r2: ArrayMesh = LowPolyMeshKit.make_faceted_icosphere(Vector3(0.58, 0.46, 0.56), 0, 0.18, seed_id + 7)
	_add_part(r2, Vector3(0.46, 0.30, 0.34), Vector3(-6.0, 28.0, 8.0), rock_mat)
	var r3: ArrayMesh = LowPolyMeshKit.make_faceted_icosphere(Vector3(0.52, 0.38, 0.50), 0, 0.18, seed_id + 19)
	_add_part(r3, Vector3(-0.48, 0.26, -0.28), Vector3(5.0, -22.0, -6.0), rock_mat)

	if nugget_count > 0 and nugget_mat != null:
		var nm: ArrayMesh = LowPolyMeshKit.make_hex_crystal(0.18, 0.42, 6)
		var spots: Array[Dictionary] = [
			{"p": Vector3(-0.42, 0.68, 0.44), "r": Vector3(24.0, 18.0, 28.0)},
			{"p": Vector3(0.42, 0.74, 0.24), "r": Vector3(16.0, 62.0, -24.0)},
			{"p": Vector3(0.04, 0.92, -0.14), "r": Vector3(-8.0, 35.0, 12.0)},
			{"p": Vector3(-0.22, 0.52, -0.52), "r": Vector3(-32.0, 12.0, 18.0)},
			{"p": Vector3(0.58, 0.42, -0.18), "r": Vector3(-18.0, -40.0, -34.0)},
			{"p": Vector3(-0.56, 0.38, 0.08), "r": Vector3(14.0, 82.0, 38.0)},
		]
		for i in range(mini(nugget_count, spots.size())):
			_add_part(nm, spots[i]["p"], spots[i]["r"], nugget_mat)


func _build_crystal_cluster(base_mat: Material, crystal_mat: Material, glow_col: Color) -> void:
	var seed_id: int = abs(int(round(position.x * 23.0 + position.z * 19.0))) % 73 + 1
	var base: ArrayMesh = LowPolyMeshKit.make_faceted_icosphere(Vector3(0.95, 0.42, 0.90), 0, 0.20, seed_id)
	_add_part(base, Vector3(0.0, 0.24, 0.0), Vector3(0.0, float(seed_id * 31 % 360), 0.0), base_mat)

	var spires: Array[Dictionary] = [
		{"rad": 0.25, "h": 1.85, "p": Vector3(0.0, 0.18, 0.0), "r": Vector3(6.0, 18.0, -7.0)},
		{"rad": 0.20, "h": 1.38, "p": Vector3(-0.42, 0.14, 0.26), "r": Vector3(16.0, 42.0, 26.0)},
		{"rad": 0.19, "h": 1.30, "p": Vector3(0.44, 0.14, -0.22), "r": Vector3(-18.0, -28.0, -28.0)},
		{"rad": 0.16, "h": 0.96, "p": Vector3(0.24, 0.12, 0.42), "r": Vector3(24.0, 15.0, -16.0)},
		{"rad": 0.14, "h": 0.84, "p": Vector3(-0.28, 0.12, -0.38), "r": Vector3(-22.0, 55.0, 20.0)},
	]
	for sp in spires:
		var cm: ArrayMesh = LowPolyMeshKit.make_hex_crystal(float(sp["rad"]), float(sp["h"]), 6)
		_add_part(cm, sp["p"], sp["r"], crystal_mat)

	node_light = OmniLight3D.new()
	node_light.light_cull_mask = 1
	node_light.light_color = glow_col
	node_light.light_energy = 1.65
	node_light.omni_range = 6.5
	node_light.omni_attenuation = 1.5
	node_light.shadow_enabled = false
	node_light.position = Vector3(0.0, 1.15, 0.0)
	visual_root.add_child(node_light)


func _build_chest_3d(wood_mat: Material, gold_mat: Material, gem_mat: Material) -> void:
	# Chiseled Low-Poly Wood Chest Body + Beveled Lid + Pixel-Textured Gold Straps & Faceted Gem Lock!
	var body: ArrayMesh = LowPolyMeshKit.make_chiseled_box(Vector3(1.16, 0.56, 0.84), 0.08)
	_add_part(body, Vector3(0.0, 0.28, 0.0), Vector3.ZERO, wood_mat)
	var lid: ArrayMesh = LowPolyMeshKit.make_tapered_prism(0.64, 0.44, 0.28, 4, 0.0)
	_add_part(lid, Vector3(0.0, 0.54, 0.0), Vector3(0.0, 45.0, 0.0), wood_mat)

	var band: ArrayMesh = LowPolyMeshKit.make_chiseled_box(Vector3(1.22, 0.12, 0.90), 0.04)
	_add_part(band, Vector3(0.0, 0.52, 0.0), Vector3.ZERO, gold_mat)
	for sx in [-0.36, 0.36]:
		var strap: ArrayMesh = LowPolyMeshKit.make_chiseled_box(Vector3(0.12, 0.58, 0.88), 0.02)
		_add_part(strap, Vector3(sx, 0.29, 0.0), Vector3.ZERO, gold_mat)
	var lock: ArrayMesh = LowPolyMeshKit.make_faceted_octahedron(0.14, 0.17)
	_add_part(lock, Vector3(0.0, 0.50, 0.46), Vector3.ZERO, gem_mat)

	node_light = OmniLight3D.new()
	node_light.light_cull_mask = 1
	node_light.light_color = Color("#ffd566")
	node_light.light_energy = 1.15
	node_light.omni_range = 4.2
	node_light.shadow_enabled = false
	node_light.position = Vector3(0.0, 0.85, 0.2)
	visual_root.add_child(node_light)


func _build_hp_bar() -> void:
	var bg_m := QuadMesh.new()
	bg_m.size = Vector2(1.28, 0.16)
	var bg_mat := StandardMaterial3D.new()
	bg_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	bg_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	bg_mat.alpha_scissor_threshold = 0.4
	bg_mat.albedo_texture = AssetLoader.load_png("res://assets/ui/ui_bar_frame.png")
	bg_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	hp_bg = MeshInstance3D.new()
	hp_bg.mesh = bg_m
	hp_bg.material_override = bg_mat
	hp_bg.position = Vector3(0.0, 1.85 if not node_kind.begins_with("tree") else 2.65, 0.0)
	hp_bg.visible = false
	hp_bg.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(hp_bg)

	var fl_m := QuadMesh.new()
	fl_m.size = Vector2(1.14, 0.09)
	var fl_mat := StandardMaterial3D.new()
	fl_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	fl_mat.albedo_texture = AssetLoader.load_png("res://assets/ui/ui_hp_fill_gold.png")
	fl_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	hp_fill = MeshInstance3D.new()
	hp_fill.mesh = fl_m
	hp_fill.material_override = fl_mat
	hp_fill.position = Vector3(0.0, 0.0, 0.015)
	hp_fill.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	hp_bg.add_child(hp_fill)


func damage_node(amount: float) -> bool:
	if depleted:
		return false
	hp = maxf(0.0, hp - amount)
	shake_timer = 0.16
	hp_bg.visible = (hp > 0.0 and hp < max_hp)
	var ratio: float = clampf(hp / max_hp, 0.01, 1.0)
	hp_fill.scale.x = ratio
	hp_fill.position.x = -(1.0 - ratio) * 0.59
	if hp <= 0.0:
		depleted = true
		respawn_timer = 45.0 if node_kind != "treasure_chest" else 9999.0
		visual_root.visible = false
		hp_bg.visible = false
		return true
	return false


func tick(delta: float, cam: Camera3D) -> void:
	if depleted:
		respawn_timer -= delta
		if respawn_timer <= 0.0:
			depleted = false
			hp = max_hp
			visual_root.visible = true
		return

	if shake_timer > 0.0:
		shake_timer -= delta
		visual_root.position = Vector3(sin(shake_timer * 75.0) * 0.08, 0.0, cos(shake_timer * 65.0) * 0.06)
	else:
		visual_root.position = Vector3.ZERO

	if hp_bg.visible and cam != null:
		var to_c: Vector3 = cam.global_position - hp_bg.global_position
		to_c.y = 0.0
		if to_c.length_squared() > 0.001:
			hp_bg.global_rotation = Vector3(0.0, atan2(to_c.x, to_c.z), 0.0)
