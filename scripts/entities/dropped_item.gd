class_name DroppedItem
extends Node3D

## Clean Magnetic 2D3D Floating Pixel Loot Pickup (FILTER_NEAREST icon + sun pixel silhouette shadow + floor contact shadow).

var item_id: String = "item_wood"
var count: int = 1
var pos3: Vector3 = Vector3.ZERO
var vel3: Vector3 = Vector3.ZERO
var age: float = 0.0
var pickup_delay: float = 0.25
var player_dropped: bool = false
var _bounced: bool = false

var _quad: MeshInstance3D
var _shadow_proxy: MeshInstance3D
var _contact_shadow: MeshInstance3D
var _count_lbl: Label3D = null


func setup(p_item_id: String, p_count: int, start_pos: Vector3) -> void:
	item_id = p_item_id
	count = p_count
	pos3 = start_pos
	var ang: float = randf_range(0.0, TAU)
	var spd: float = randf_range(1.6, 3.2)
	vel3 = Vector3(cos(ang) * spd, randf_range(3.6, 5.4), sin(ang) * spd)

	var qm := QuadMesh.new()
	qm.size = Vector2(0.90, 0.90)

	var cell: Dictionary = HeldItem2D3D.get_item_cell(item_id)
	var mat: Material
	var atlas_kind: String = String(cell.get("atlas", "base"))
	var use_atlas: bool = bool(cell.get("valid", false))
	var sheet_prefix: String = "res://assets/items/held_items_2d3d"
	var h_cols: int = HeldItem2D3D.HELD_ATLAS_COLS
	var v_rows: int = HeldItem2D3D.HELD_ATLAS_ROWS
	if use_atlas and atlas_kind == "ext":
		if HeldItem2D3D.has_ext_atlas():
			sheet_prefix = "res://assets/items/held_items_ext_2d3d"
			h_cols = HeldItem2D3D.EXT_ATLAS_COLS
			v_rows = HeldItem2D3D.EXT_ATLAS_ROWS
		else:
			use_atlas = false
	elif use_atlas and atlas_kind.begins_with("batch_"):
		if HeldItemAtlasRegistry.has_batch_atlas(atlas_kind):
			sheet_prefix = "res://assets/items/batches/held_" + atlas_kind
			h_cols = HeldItemAtlasRegistry.BATCH_COLS
			v_rows = HeldItemAtlasRegistry.BATCH_ROWS
		else:
			use_atlas = false
	if use_atlas:
		var sh: Shader = load("res://shaders/held_item_2d3d_pbr.gdshader") as Shader
		var smat := ShaderMaterial.new()
		smat.shader = sh
		smat.set_shader_parameter("albedo_sheet", AssetLoader.load_png(sheet_prefix + "_albedo.png"))
		smat.set_shader_parameter("normal_sheet", AssetLoader.load_png(sheet_prefix + "_normal.png"))
		smat.set_shader_parameter("emissive_sheet", AssetLoader.load_png(sheet_prefix + "_emissive.png"))
		smat.set_shader_parameter("hframes", float(h_cols))
		smat.set_shader_parameter("vframes", float(v_rows))
		smat.set_shader_parameter("col_idx", float(int(cell["col"])))
		smat.set_shader_parameter("row_idx", float(int(cell["row"])))
		smat.set_shader_parameter("normal_strength", 1.05)
		smat.set_shader_parameter("emissive_energy", 1.38)
		smat.set_shader_parameter("ambient_boost", 0.18)
		mat = smat
	else:
		var info: Dictionary = GameData.ITEMS.get(item_id, {})
		var icon_path: String = String(info.get("icon", "res://assets/items/item_wood.png"))
		if not (FileAccess.file_exists(ProjectSettings.globalize_path(icon_path)) or ResourceLoader.exists(icon_path)):
			icon_path = "res://assets/items/item_wood.png"
		var tex: Texture2D = AssetLoader.load_png(icon_path)
		var fallback := StandardMaterial3D.new()
		fallback.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
		fallback.alpha_scissor_threshold = 0.5
		fallback.cull_mode = BaseMaterial3D.CULL_DISABLED
		fallback.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		fallback.albedo_texture = tex
		fallback.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		mat = fallback

	_quad = MeshInstance3D.new()
	_quad.mesh = qm
	_quad.position = Vector3(0.0, 0.42, 0.0)
	_quad.material_override = mat
	_quad.layers = 2
	_quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(_quad)

	# Sun-aligned SHADOWS_ONLY pixel silhouette proxy so dropped loot casts clean shadows
	_shadow_proxy = MeshInstance3D.new()
	_shadow_proxy.mesh = qm
	_shadow_proxy.position = Vector3(0.0, 0.42, 0.0)
	_shadow_proxy.material_override = mat
	_shadow_proxy.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	add_child(_shadow_proxy)

	# Crisp stepped octagonal pixel contact shadow grounded cleanly on the floor below the item
	var cm := QuadMesh.new()
	cm.size = Vector2(0.50, 0.36)
	var cmat := StandardMaterial3D.new()
	cmat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	cmat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	cmat.albedo_texture = AssetLoader.load_png("res://assets/tiles/contact_shadow.png")
	cmat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	_contact_shadow = MeshInstance3D.new()
	_contact_shadow.mesh = cm
	_contact_shadow.rotation_degrees = Vector3(-90.0, 0.0, 0.0)
	_contact_shadow.position = Vector3(0.0, 0.022, 0.0)
	_contact_shadow.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_contact_shadow.material_override = cmat
	add_child(_contact_shadow)

	# Crisp pixel stack-count badge (`xN`) shown above stacked dropped items
	_count_lbl = Label3D.new()
	_count_lbl.font = PixelFont.bold()
	_count_lbl.font_size = 12
	_count_lbl.pixel_size = 0.0085
	_count_lbl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	_count_lbl.modulate = Color("#fff0a6")
	_count_lbl.outline_size = 3
	_count_lbl.outline_modulate = Color(0.05, 0.04, 0.09, 0.98)
	_count_lbl.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	_count_lbl.no_depth_test = false
	_count_lbl.position = Vector3(0.0, 0.86, 0.0)
	add_child(_count_lbl)
	set_count(count)

	position = pos3


func set_count(new_count: int) -> void:
	count = maxi(1, new_count)
	if _count_lbl != null:
		_count_lbl.visible = (count > 1)
		_count_lbl.text = "×" + str(count)


func setup_thrown(p_item_id: String, p_count: int, start_pos: Vector3, throw_vel: Vector3) -> void:
	setup(p_item_id, p_count, start_pos)
	vel3 = throw_vel
	player_dropped = true
	pickup_delay = 1.65
	_bounced = false


func step(
	delta: float,
	world_map: World3DMap,
	player_pos: Vector3,
	cam: Camera3D,
	sun_dir: Vector3 = Vector3(0.3, -0.7, 0.5)
) -> bool:
	age += delta
	if age > 120.0:
		return false

	var to_p: Vector3 = (player_pos + Vector3(0.0, 0.65, 0.0)) - pos3
	var dist: float = to_p.length()
	var magnet_r: float = 1.45 if player_dropped else 3.6
	if age >= pickup_delay and dist < magnet_r:
		var pull: float = lerpf(16.0, 6.5, dist / magnet_r)
		vel3 = vel3.lerp(to_p.normalized() * pull, minf(1.0, delta * 12.0))
		pos3 += vel3 * delta
	else:
		var cur_gy: float = world_map.get_ground_y(pos3.x, pos3.z)
		var on_ground: bool = pos3.y <= cur_gy + 0.03 and absf(vel3.y) < 0.2
		vel3.y -= 18.0 * delta
		var drag: float = 6.5 if on_ground else 2.2
		vel3.x *= maxf(0.0, 1.0 - delta * drag)
		vel3.z *= maxf(0.0, 1.0 - delta * drag)

		var next_x: float = clampf(pos3.x + vel3.x * delta, -World3DMap.WORLD_BOUND, World3DMap.WORLD_BOUND)
		var next_z: float = clampf(pos3.z + vel3.z * delta, -World3DMap.WORLD_BOUND, World3DMap.WORLD_BOUND)
		var next_p2 := Vector2(next_x, next_z)

		# Bounce gently off solid 3D pillars, stations, and steep terrace walls
		for c in world_map.static_colliders:
			var cp: Vector2 = c["pos"]
			var min_d: float = float(c["r"]) + 0.28
			var diff: Vector2 = next_p2 - cp
			var d2: float = diff.length_squared()
			if d2 < min_d * min_d and d2 > 0.00001:
				var nrm2: Vector2 = diff / sqrt(d2)
				next_p2 = cp + nrm2 * min_d
				var vn: float = vel3.x * nrm2.x + vel3.z * nrm2.y
				if vn < 0.0:
					vel3.x = (vel3.x - 1.45 * vn * nrm2.x) * 0.65
					vel3.z = (vel3.z - 1.45 * vn * nrm2.y) * 0.65

		if world_map.get_ground_y(next_p2.x, next_p2.y) > maxf(pos3.y, cur_gy) + 0.65:
			next_p2.x = pos3.x
			next_p2.y = pos3.z
			vel3.x *= -0.4
			vel3.z *= -0.4

		pos3.x = next_p2.x
		pos3.z = next_p2.y
		pos3.y += vel3.y * delta
		var gy: float = world_map.get_ground_y(pos3.x, pos3.z)
		if pos3.y < gy:
			pos3.y = gy
			if vel3.y < -1.8 and not _bounced:
				vel3.y = -vel3.y * 0.34
				vel3.x *= 0.68
				vel3.z *= 0.68
				_bounced = true
			else:
				vel3.y = 0.0

	var ground_y: float = world_map.get_ground_y(pos3.x, pos3.z)
	var bob: float = sin(age * 4.8) * 0.09
	position = pos3
	_quad.position.y = 0.42 + bob
	_shadow_proxy.position.y = 0.42 + bob
	if _count_lbl != null:
		_count_lbl.position.y = 0.86 + bob
	_contact_shadow.global_position = Vector3(pos3.x, ground_y + 0.022, pos3.z)
	_contact_shadow.visible = (pos3.y - ground_y) < 1.8

	if cam != null:
		var to_c: Vector3 = cam.global_position - _quad.global_position
		to_c.y = 0.0
		if to_c.length_squared() > 0.001:
			_quad.global_rotation = Vector3(0.0, atan2(to_c.x, to_c.z), 0.0)
	var s_flat := Vector3(sun_dir.x, 0.0, sun_dir.z)
	if s_flat.length_squared() > 0.001:
		_shadow_proxy.global_rotation = Vector3(0.0, atan2(s_flat.x, s_flat.z), 0.0)
	return true
