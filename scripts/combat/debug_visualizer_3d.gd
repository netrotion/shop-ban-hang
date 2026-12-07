class_name DebugVisualizer3D
extends Node3D

## Lightweight Real-Time 3D Pixel Low-Poly Debug Gizmo Visualizer (Toggled via [F4] or Agent Studio Debug Tab).
## Draws unshaded 3D collision rings, weapon/harvest reach, facing ray, enemy/boss hitboxes,
## and live 3D crosshair/cursor raycast target marker using a single zero-allocation ImmediateMesh!

var enabled: bool = false

var _mesh: ImmediateMesh
var _mi: MeshInstance3D


func setup() -> void:
	_mesh = ImmediateMesh.new()
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.vertex_color_use_as_albedo = true
	mat.no_depth_test = false
	mat.cull_mode = BaseMaterial3D.CULL_DISABLED

	_mi = MeshInstance3D.new()
	_mi.mesh = _mesh
	_mi.material_override = mat
	_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(_mi)
	visible = false


func set_enabled(v: bool) -> void:
	enabled = v
	visible = v
	if not v and _mesh != null:
		_mesh.clear_surfaces()


func _add_ring(center: Vector3, radius: float, segs: int, col: Color, y_off: float = 0.08) -> void:
	var cy: float = center.y + y_off
	for i in range(segs):
		var a0: float = float(i) * TAU / float(segs)
		var a1: float = float((i + 1) % segs) * TAU / float(segs)
		_mesh.surface_set_color(col)
		_mesh.surface_add_vertex(Vector3(center.x + cos(a0) * radius, cy, center.z + sin(a0) * radius))
		_mesh.surface_set_color(col)
		_mesh.surface_add_vertex(Vector3(center.x + cos(a1) * radius, cy, center.z + sin(a1) * radius))


func _add_line(a: Vector3, b: Vector3, col: Color) -> void:
	_mesh.surface_set_color(col)
	_mesh.surface_add_vertex(a)
	_mesh.surface_set_color(col)
	_mesh.surface_add_vertex(b)


func redraw_gizmos(
	player: Player2D3D,
	enemies: Array[EnemyActor],
	boss: BossBase,
	aim_pos: Vector3,
	reach_radius: float
) -> void:
	if not enabled or _mesh == null:
		return
	_mesh.clear_surfaces()
	_mesh.surface_begin(Mesh.PRIMITIVE_LINES)

	# 1. Player collision ring (Cyan) + Harvest/Weapon Reach ring (Gold) + Facing Vector
	_add_ring(player.pos3, Player2D3D.RADIUS, 16, Color("#5ce8ff"), 0.08)
	_add_ring(player.pos3, reach_radius, 28, Color("#ffd859"), 0.06)
	var fwd := Vector3(sin(player.visual.facing_yaw), 0.0, cos(player.visual.facing_yaw))
	_add_line(player.pos3 + Vector3(0.0, 0.85, 0.0), player.pos3 + Vector3(0.0, 0.85, 0.0) + fwd * 2.2, Color("#78ffbf"))

	# 2. Live 3D Raycast / Crosshair Target Marker (Emerald Diamond + Vertical Beacon)
	_add_ring(aim_pos, 0.45, 8, Color("#63ffaa"), 0.10)
	_add_line(aim_pos + Vector3(0.0, 0.05, 0.0), aim_pos + Vector3(0.0, 1.45, 0.0), Color("#63ffaa"))
	_add_line(player.pos3 + Vector3(0.0, 0.90, 0.0), aim_pos + Vector3(0.0, 0.25, 0.0), Color(0.38, 1.0, 0.72, 0.75))

	# 3. Enemies hitboxes (Magenta rings + height posts)
	for e in enemies:
		if is_instance_valid(e):
			_add_ring(e.pos3, e.radius, 16, Color("#ff61b6"), 0.09)
			_add_line(e.pos3 + Vector3(0.0, 0.08, 0.0), e.pos3 + Vector3(0.0, 1.55, 0.0), Color("#ff61b6"))

	# 4. Boss hitbox (Crimson double ring)
	if boss != null and is_instance_valid(boss) and boss.hp > 0:
		_add_ring(boss.pos3, boss.hit_radius, 24, Color("#ff3850"), 0.10)
		_add_ring(boss.pos3, boss.hit_radius + 0.45, 24, Color("#ffaa44"), 0.14)

	_mesh.surface_end()
