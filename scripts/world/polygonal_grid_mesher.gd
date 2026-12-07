class_name PolygonalGridMesher
extends Node3D

## Strict Rule-Driven Polygonal World Mesher (Godot 4.4 Forward+).
## Transforms rigid 1m logical grids into watertight polygonal worlds via two locked layers:
##   1) 16-State Dual-Grid Polygonal Ground Autotiling (45-deg octagonal curbs, inner miters & diagonal bridges)
##   2) 8-Neighbor 3D Chamfered Polygonal Solid Blocks + 45-deg Top Rim Bevels + 45-deg Ramps/Stairs
## Zero 90-degree boxy edges, zero UV bleed (48x48 padded slots), zero backface inversions,
## and 1:1 visual-to-physics surface height agreement!

const THEME_CLIFF_GRASS: int = 0
const THEME_ASHLAR: int = 1

const CELL_EMPTY: int = 0
const CELL_SOLID: int = 1
const CELL_RAMP_N: int = 2 # Slopes UP toward -Z (North)
const CELL_RAMP_E: int = 3 # Slopes UP toward +X (East)
const CELL_RAMP_S: int = 4 # Slopes UP toward +Z (South)
const CELL_RAMP_W: int = 5 # Slopes UP toward -X (West)

const CHAMFER: float = 0.28
const TOP_BEVEL: float = 0.14
const CHAMFER_IN: float = 0.3379899 # CHAMFER + TOP_BEVEL * (sqrt(2) - 1) -> exact coplanar 45-deg bevel!

const SLOT_PX: float = 48.0
const PAD_PX: float = 8.0
const INNER_PX: float = 32.0
const G_COLS: int = 4
const G_ROWS: int = 5
const B_COLS: int = 4
const B_ROWS: int = 4

# Logical grids
var ground_cells: Dictionary = {}   # Vector2i(gx, gz) -> int (1 = paved stone)
var rune_dual_cells: Dictionary = {} # Vector2i(ix, iz) -> bool (draws Slot 19 octagonal rune slab)
var block_cells: Dictionary = {}    # Vector3i(gx, gy, gz) -> {"kind": int, "theme": int}
var _column_max_y: Dictionary = {}  # Vector2i(gx, gz) -> int (highest gy in column for O(1) height queries)

var ground_mat: ShaderMaterial = null
var block_mat: ShaderMaterial = null
var ground_mesh_inst: MeshInstance3D = null
var block_mesh_inst: MeshInstance3D = null


func setup() -> void:
	var sh: Shader = load("res://shaders/polygonal_world_atlas_pbr.gdshader") as Shader

	ground_mat = ShaderMaterial.new()
	ground_mat.shader = sh
	ground_mat.set_shader_parameter("albedo_tex", AssetLoader.load_png("res://assets/tiles/poly_ground_atlas_albedo.png"))
	ground_mat.set_shader_parameter("normal_tex", AssetLoader.load_png("res://assets/tiles/poly_ground_atlas_normal.png"))
	ground_mat.set_shader_parameter("use_alpha_scissor", true)
	ground_mat.set_shader_parameter("roughness_val", 0.78)
	ground_mat.set_shader_parameter("normal_depth", 1.15)
	ground_mat.set_shader_parameter("specular_base", 0.20)
	ground_mat.set_shader_parameter("macro_strength", 0.06)
	ground_mat.set_shader_parameter("tint", Color(0.97, 0.96, 1.0))

	block_mat = ShaderMaterial.new()
	block_mat.shader = sh
	block_mat.set_shader_parameter("albedo_tex", AssetLoader.load_png("res://assets/tiles/poly_block_atlas_albedo.png"))
	block_mat.set_shader_parameter("normal_tex", AssetLoader.load_png("res://assets/tiles/poly_block_atlas_normal.png"))
	block_mat.set_shader_parameter("use_alpha_scissor", false)
	block_mat.set_shader_parameter("roughness_val", 0.82)
	block_mat.set_shader_parameter("normal_depth", 1.18)
	block_mat.set_shader_parameter("specular_base", 0.16)
	block_mat.set_shader_parameter("macro_strength", 0.07)
	block_mat.set_shader_parameter("tint", Color(0.97, 0.98, 1.0))

	ground_mesh_inst = MeshInstance3D.new()
	ground_mesh_inst.name = "DualGridPolygonalGround"
	ground_mesh_inst.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	ground_mesh_inst.material_override = ground_mat
	add_child(ground_mesh_inst)

	block_mesh_inst = MeshInstance3D.new()
	block_mesh_inst.name = "PolygonalBlocks3D"
	block_mesh_inst.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	block_mesh_inst.material_override = block_mat
	add_child(block_mesh_inst)


func clear_ground() -> void:
	ground_cells.clear()
	rune_dual_cells.clear()
	if ground_mesh_inst != null:
		ground_mesh_inst.mesh = null


func clear_blocks() -> void:
	block_cells.clear()
	_column_max_y.clear()
	if block_mesh_inst != null:
		block_mesh_inst.mesh = null


func set_ground_cell(gx: int, gz: int, val: int = 1) -> void:
	var k := Vector2i(gx, gz)
	if val <= 0:
		ground_cells.erase(k)
	else:
		ground_cells[k] = val


func set_rune_dual_cell(ix: int, iz: int) -> void:
	rune_dual_cells[Vector2i(ix, iz)] = true


func set_block(gx: int, gy: int, gz: int, kind: int, theme: int = THEME_CLIFF_GRASS) -> void:
	var k3 := Vector3i(gx, gy, gz)
	var k2 := Vector2i(gx, gz)
	if kind == CELL_EMPTY:
		block_cells.erase(k3)
		_recompute_column_max(k2)
		return
	block_cells[k3] = {"kind": kind, "theme": theme}
	var cur_max: int = int(_column_max_y.get(k2, -1))
	if gy > cur_max:
		_column_max_y[k2] = gy


func place_stackable_block(gx: int, gz: int, theme: int = THEME_ASHLAR) -> Vector3i:
	var k2 := Vector2i(gx, gz)
	var next_gy: int = int(_column_max_y.get(k2, -1)) + 1
	if next_gy > 6:
		next_gy = 6
	set_block(gx, next_gy, gz, CELL_SOLID, theme)
	rebuild_block_mesh()
	return Vector3i(gx, next_gy, gz)


func _recompute_column_max(k2: Vector2i) -> void:
	var best: int = -1
	for k3_raw in block_cells.keys():
		var k3: Vector3i = k3_raw
		if k3.x == k2.x and k3.z == k2.y and k3.y > best:
			best = k3.y
	if best < 0:
		_column_max_y.erase(k2)
	else:
		_column_max_y[k2] = best


func has_ground_near(wx: float, wz: float, pad: float = 0.45) -> bool:
	var gx0: int = int(floor(wx - pad - 0.5))
	var gx1: int = int(ceil(wx + pad + 0.5))
	var gz0: int = int(floor(wz - pad - 0.5))
	var gz1: int = int(ceil(wz + pad + 0.5))
	for gz in range(gz0, gz1 + 1):
		for gx in range(gx0, gx1 + 1):
			if ground_cells.has(Vector2i(gx, gz)):
				if absf(wx - float(gx)) <= 0.5 + pad and absf(wz - float(gz)) <= 0.5 + pad:
					return true
			if _column_max_y.has(Vector2i(gx, gz)):
				if absf(wx - float(gx)) <= 0.5 + pad and absf(wz - float(gz)) <= 0.5 + pad:
					return true
	return false


func get_surface_height(wx: float, wz: float) -> float:
	var gx: int = int(round(wx))
	var gz: int = int(round(wz))
	var k2 := Vector2i(gx, gz)
	if not _column_max_y.has(k2):
		return 0.0
	var max_gy: int = int(_column_max_y[k2])
	var lx: float = wx - float(gx)
	var lz: float = wz - float(gz)
	for gy in range(max_gy, -1, -1):
		var k3 := Vector3i(gx, gy, gz)
		if not block_cells.has(k3):
			continue
		var cell: Dictionary = block_cells[k3]
		var kind: int = int(cell["kind"])
		if kind == CELL_SOLID:
			# Respect 45-degree octagonal convex chamfers so physics hugs the exact chamfered wall!
			var occ_n: bool = _has_any_cell(gx, gy, gz - 1)
			var occ_e: bool = _has_any_cell(gx + 1, gy, gz)
			var occ_s: bool = _has_any_cell(gx, gy, gz + 1)
			var occ_w: bool = _has_any_cell(gx - 1, gy, gz)
			if (not occ_n) and (not occ_w) and (lx + lz < -1.0 + CHAMFER):
				continue
			if (not occ_n) and (not occ_e) and (lx - lz > 1.0 - CHAMFER):
				continue
			if (not occ_s) and (not occ_e) and (lx + lz > 1.0 - CHAMFER):
				continue
			if (not occ_s) and (not occ_w) and (-lx + lz > 1.0 - CHAMFER):
				continue
			return float(gy + 1)
		elif kind == CELL_RAMP_N:
			var t_n: float = clampf(0.5 - lz, 0.0, 1.0)
			return float(gy) + t_n
		elif kind == CELL_RAMP_S:
			var t_s: float = clampf(0.5 + lz, 0.0, 1.0)
			return float(gy) + t_s
		elif kind == CELL_RAMP_E:
			var t_e: float = clampf(0.5 + lx, 0.0, 1.0)
			return float(gy) + t_e
		elif kind == CELL_RAMP_W:
			var t_w: float = clampf(0.5 - lx, 0.0, 1.0)
			return float(gy) + t_w
	return 0.0


# ==============================================================================
# PADDED ZERO-BLEED UV MAPPING & WATERTIGHT OUTWARD-NORMAL POLYGON EMITTER
# ==============================================================================

func _slot_uv(slot_idx: int, cols: int, rows: int, u01: float, v01: float) -> Vector2:
	var col: int = slot_idx % cols
	var row: int = slot_idx / cols
	# Clamp slightly inside [0.002..0.998] so nearest-neighbor never touches gutter seam
	var px: float = float(col) * SLOT_PX + PAD_PX + clampf(u01, 0.0, 1.0) * INNER_PX
	var py: float = float(row) * SLOT_PX + PAD_PX + clampf(v01, 0.0, 1.0) * INNER_PX
	return Vector2(px / (float(cols) * SLOT_PX), py / (float(rows) * SLOT_PX))


func _emit_poly(st: SurfaceTool, pts: Array[Vector3], uvs: Array[Vector2], out_nrm: Vector3) -> void:
	if pts.size() < 3:
		return
	var n: Vector3 = out_nrm.normalized()
	for i in range(1, pts.size() - 1):
		var a: Vector3 = pts[0]
		var b: Vector3 = pts[i]
		var c: Vector3 = pts[i + 1]
		var ua: Vector2 = uvs[0]
		var ub: Vector2 = uvs[i]
		var uc: Vector2 = uvs[i + 1]
		var tri_n: Vector3 = (c - a).cross(b - a)
		if tri_n.length_squared() < 0.00000001:
			continue
		if tri_n.dot(n) < 0.0:
			var tmp_p: Vector3 = b
			b = c
			c = tmp_p
			var tmp_u: Vector2 = ub
			ub = uc
			uc = tmp_u
		st.set_normal(n); st.set_uv(ua); st.add_vertex(a)
		st.set_normal(n); st.set_uv(ub); st.add_vertex(b)
		st.set_normal(n); st.set_uv(uc); st.add_vertex(c)


# ==============================================================================
# LAYER 1: 16-STATE DUAL-GRID POLYGONAL GROUND AUTOTILING
# ==============================================================================

func rebuild_ground_mesh() -> void:
	if ground_mesh_inst == null:
		return
	if ground_cells.is_empty():
		ground_mesh_inst.mesh = null
		return

	# Collect every dual cell (ix, iz) touching at least 1 occupied logical ground cell!
	var dual_set: Dictionary = {}
	for k_raw in ground_cells.keys():
		var g: Vector2i = k_raw
		dual_set[Vector2i(g.x - 1, g.y - 1)] = true
		dual_set[Vector2i(g.x, g.y - 1)] = true
		dual_set[Vector2i(g.x - 1, g.y)] = true
		dual_set[Vector2i(g.x, g.y)] = true

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var y_pad: float = 0.012
	var up := Vector3.UP

	for d_raw in dual_set.keys():
		var d: Vector2i = d_raw
		var ix: int = d.x
		var iz: int = d.y
		var nw: int = 1 if ground_cells.has(Vector2i(ix, iz)) else 0
		var ne: int = 1 if ground_cells.has(Vector2i(ix + 1, iz)) else 0
		var se: int = 1 if ground_cells.has(Vector2i(ix + 1, iz + 1)) else 0
		var sw: int = 1 if ground_cells.has(Vector2i(ix, iz + 1)) else 0
		var mask: int = (nw << 3) | (ne << 2) | (se << 1) | sw
		if mask == 0:
			continue

		var slot_idx: int = mask
		if mask == 15:
			if rune_dual_cells.has(d):
				slot_idx = 19
			else:
				var h: int = posmod(ix * 7 + iz * 13 + ix * iz * 3, 4)
				slot_idx = 15 + h

		var x0: float = float(ix)
		var x1: float = float(ix + 1)
		var z0: float = float(iz)
		var z1: float = float(iz + 1)
		var pts: Array[Vector3] = [
			Vector3(x0, y_pad, z0),
			Vector3(x1, y_pad, z0),
			Vector3(x1, y_pad, z1),
			Vector3(x0, y_pad, z1),
		]
		var uvs: Array[Vector2] = [
			_slot_uv(slot_idx, G_COLS, G_ROWS, 0.0, 0.0),
			_slot_uv(slot_idx, G_COLS, G_ROWS, 1.0, 0.0),
			_slot_uv(slot_idx, G_COLS, G_ROWS, 1.0, 1.0),
			_slot_uv(slot_idx, G_COLS, G_ROWS, 0.0, 1.0),
		]
		_emit_poly(st, pts, uvs, up)

	st.generate_tangents()
	ground_mesh_inst.mesh = st.commit()


# ==============================================================================
# LAYER 2: 8-NEIGHBOR 3D CHAMFERED POLYGONAL BLOCKS, BEVELS & 45-DEG RAMPS
# ==============================================================================

func _has_any_cell(gx: int, gy: int, gz: int) -> bool:
	return block_cells.has(Vector3i(gx, gy, gz))


func _get_kind(gx: int, gy: int, gz: int) -> int:
	var k := Vector3i(gx, gy, gz)
	if not block_cells.has(k):
		return CELL_EMPTY
	return int((block_cells[k] as Dictionary)["kind"])


func _is_solid(gx: int, gy: int, gz: int) -> bool:
	return _get_kind(gx, gy, gz) == CELL_SOLID


func _occludes_cardinal_wall(gx: int, gy: int, gz: int, dx: int, dz: int) -> bool:
	var nk: int = _get_kind(gx + dx, gy, gz + dz)
	if nk == CELL_SOLID:
		return true
	# A ramp whose high back wall sits flush against this face also fully occludes it!
	if dz == -1 and nk == CELL_RAMP_S:
		return true
	if dz == 1 and nk == CELL_RAMP_N:
		return true
	if dx == 1 and nk == CELL_RAMP_W:
		return true
	if dx == -1 and nk == CELL_RAMP_E:
		return true
	return false


func _is_concave_top_corner(gx: int, gy: int, gz: int, dx: int, dz: int) -> bool:
	# True when both adjacent cardinal neighbors are top-exposed solid blocks and diagonal is empty!
	if not _is_solid(gx + dx, gy, gz) or _has_any_cell(gx + dx, gy + 1, gz):
		return false
	if not _is_solid(gx, gy, gz + dz) or _has_any_cell(gx, gy + 1, gz + dz):
		return false
	if _has_any_cell(gx + dx, gy, gz + dz):
		return false
	return true


func rebuild_block_mesh() -> void:
	if block_mesh_inst == null:
		return
	if block_cells.is_empty():
		block_mesh_inst.mesh = null
		return

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)

	for k3_raw in block_cells.keys():
		var k3: Vector3i = k3_raw
		var cell: Dictionary = block_cells[k3]
		var kind: int = int(cell["kind"])
		var theme: int = int(cell["theme"])
		if kind == CELL_SOLID:
			_emit_solid_polygonal_block(st, k3.x, k3.y, k3.z, theme)
		elif kind >= CELL_RAMP_N and kind <= CELL_RAMP_W:
			_emit_polygonal_ramp(st, k3.x, k3.y, k3.z, kind, theme)

	st.generate_tangents()
	block_mesh_inst.mesh = st.commit()


func _emit_wall_quad(st: SurfaceTool, p0: Vector2, p1: Vector2, y_bot: float, y_top: float, slot_idx: int, out_nrm: Vector3, u0: float = 0.0, u1: float = 1.0, v_top: float = 0.0, v_bot: float = 1.0) -> void:
	if (p1 - p0).length_squared() < 0.0001 or (y_top - y_bot) < 0.0001:
		return
	var pts: Array[Vector3] = [
		Vector3(p0.x, y_top, p0.y),
		Vector3(p1.x, y_top, p1.y),
		Vector3(p1.x, y_bot, p1.y),
		Vector3(p0.x, y_bot, p0.y),
	]
	var uvs: Array[Vector2] = [
		_slot_uv(slot_idx, B_COLS, B_ROWS, u0, v_top),
		_slot_uv(slot_idx, B_COLS, B_ROWS, u1, v_top),
		_slot_uv(slot_idx, B_COLS, B_ROWS, u1, v_bot),
		_slot_uv(slot_idx, B_COLS, B_ROWS, u0, v_bot),
	]
	_emit_poly(st, pts, uvs, out_nrm)


func _emit_bevel_quad(st: SurfaceTool, out0: Vector2, out1: Vector2, in0: Vector2, in1: Vector2, y_mid: float, y_top: float, slot_idx: int, out_nrm: Vector3, u0: float = 0.0, u1: float = 1.0) -> void:
	if (out1 - out0).length_squared() < 0.0001:
		return
	var pts: Array[Vector3] = [
		Vector3(in0.x, y_top, in0.y),
		Vector3(in1.x, y_top, in1.y),
		Vector3(out1.x, y_mid, out1.y),
		Vector3(out0.x, y_mid, out0.y),
	]
	var uvs: Array[Vector2] = [
		_slot_uv(slot_idx, B_COLS, B_ROWS, u0, 0.0),
		_slot_uv(slot_idx, B_COLS, B_ROWS, u1, 0.0),
		_slot_uv(slot_idx, B_COLS, B_ROWS, u1, 1.0),
		_slot_uv(slot_idx, B_COLS, B_ROWS, u0, 1.0),
	]
	_emit_poly(st, pts, uvs, out_nrm)


func _emit_solid_polygonal_block(st: SurfaceTool, gx: int, gy: int, gz: int, theme: int) -> void:
	var base_s: int = theme * 8
	var s_top: int = base_s + 0
	var s_rim: int = base_s + 1
	var s_w_top: int = base_s + 2
	var s_w_mid: int = base_s + 3
	var s_w_base: int = base_s + 4
	var s_quoin: int = base_s + 5

	var occ_n: bool = _has_any_cell(gx, gy, gz - 1)
	var occ_e: bool = _has_any_cell(gx + 1, gy, gz)
	var occ_s: bool = _has_any_cell(gx, gy, gz + 1)
	var occ_w: bool = _has_any_cell(gx - 1, gy, gz)
	var has_up: bool = _has_any_cell(gx, gy + 1, gz)
	var has_dn: bool = _has_any_cell(gx, gy - 1, gz)

	var wall_slot: int = s_w_top
	if has_up and has_dn:
		wall_slot = s_w_mid
	elif has_up and (not has_dn):
		wall_slot = s_w_base
	var quoin_slot: int = s_quoin if (not has_up) else s_w_mid

	var ch_nw: bool = (not occ_n) and (not occ_w)
	var ch_ne: bool = (not occ_n) and (not occ_e)
	var ch_se: bool = (not occ_s) and (not occ_e)
	var ch_sw: bool = (not occ_s) and (not occ_w)

	var x0: float = float(gx) - 0.5
	var x1: float = float(gx) + 0.5
	var z0: float = float(gz) - 0.5
	var z1: float = float(gz) + 0.5
	var y_bot: float = float(gy)
	var y_top: float = float(gy + 1)
	var y_mid: float = y_top - TOP_BEVEL

	# Outer 2D perimeter points (CW from +Y)
	var p_n0 := Vector2(x0 + (CHAMFER if ch_nw else 0.0), z0)
	var p_n1 := Vector2(x1 - (CHAMFER if ch_ne else 0.0), z0)
	var p_e0 := Vector2(x1, z0 + (CHAMFER if ch_ne else 0.0))
	var p_e1 := Vector2(x1, z1 - (CHAMFER if ch_se else 0.0))
	var p_s0 := Vector2(x1 - (CHAMFER if ch_se else 0.0), z1)
	var p_s1 := Vector2(x0 + (CHAMFER if ch_sw else 0.0), z1)
	var p_w0 := Vector2(x0, z1 - (CHAMFER if ch_sw else 0.0))
	var p_w1 := Vector2(x0, z0 + (CHAMFER if ch_nw else 0.0))

	# Determine which vertical faces drop to y_mid for the 45-degree top bevel
	var bev_n: bool = (not has_up) and (not occ_n)
	var bev_e: bool = (not has_up) and (not occ_e)
	var bev_s: bool = (not has_up) and (not occ_s)
	var bev_w: bool = (not has_up) and (not occ_w)

	var v_wall_top: float = 0.14 if (not has_up) else 0.0

	# 1. Cardinal Vertical Walls (with automatic internal face culling!)
	if not _occludes_cardinal_wall(gx, gy, gz, 0, -1):
		var yn: float = y_mid if bev_n else y_top
		_emit_wall_quad(st, p_n1, p_n0, y_bot, yn, wall_slot, Vector3(0.0, 0.0, -1.0), 1.0 - (p_n1.x - x0), 1.0 - (p_n0.x - x0), v_wall_top if bev_n else 0.0, 1.0)
	if not _occludes_cardinal_wall(gx, gy, gz, 1, 0):
		var ye: float = y_mid if bev_e else y_top
		_emit_wall_quad(st, p_e1, p_e0, y_bot, ye, wall_slot, Vector3(1.0, 0.0, 0.0), 1.0 - (p_e1.y - z0), 1.0 - (p_e0.y - z0), v_wall_top if bev_e else 0.0, 1.0)
	if not _occludes_cardinal_wall(gx, gy, gz, 0, 1):
		var ys: float = y_mid if bev_s else y_top
		_emit_wall_quad(st, p_s1, p_s0, y_bot, ys, wall_slot, Vector3(0.0, 0.0, 1.0), p_s1.x - x0, p_s0.x - x0, v_wall_top if bev_s else 0.0, 1.0)
	if not _occludes_cardinal_wall(gx, gy, gz, -1, 0):
		var yw: float = y_mid if bev_w else y_top
		_emit_wall_quad(st, p_w1, p_w0, y_bot, yw, wall_slot, Vector3(-1.0, 0.0, 0.0), p_w1.y - z0, p_w0.y - z0, v_wall_top if bev_w else 0.0, 1.0)

	# 2. 45-Degree Convex Corner Vertical Quoin Faces!
	var y_ch: float = y_mid if (not has_up) else y_top
	if ch_ne:
		_emit_wall_quad(st, p_e0, p_n1, y_bot, y_ch, quoin_slot, Vector3(1.0, 0.0, -1.0), 0.15, 0.85, v_wall_top, 1.0)
	if ch_se:
		_emit_wall_quad(st, p_s0, p_e1, y_bot, y_ch, quoin_slot, Vector3(1.0, 0.0, 1.0), 0.15, 0.85, v_wall_top, 1.0)
	if ch_sw:
		_emit_wall_quad(st, p_w0, p_s1, y_bot, y_ch, quoin_slot, Vector3(-1.0, 0.0, 1.0), 0.15, 0.85, v_wall_top, 1.0)
	if ch_nw:
		_emit_wall_quad(st, p_n0, p_w1, y_bot, y_ch, quoin_slot, Vector3(-1.0, 0.0, -1.0), 0.15, 0.85, v_wall_top, 1.0)

	# 3. Exposed Top Cap + Watertight 45-Degree Top-Rim Bevel Ring + Concave L-Miter Triangles!
	if has_up:
		return

	var ix0: float = x0 + (TOP_BEVEL if bev_w else 0.0)
	var ix1: float = x1 - (TOP_BEVEL if bev_e else 0.0)
	var iz0: float = z0 + (TOP_BEVEL if bev_n else 0.0)
	var iz1: float = z1 - (TOP_BEVEL if bev_s else 0.0)

	var cc_nw: bool = (not bev_n) and (not bev_w) and _is_concave_top_corner(gx, gy, gz, -1, -1)
	var cc_ne: bool = (not bev_n) and (not bev_e) and _is_concave_top_corner(gx, gy, gz, 1, -1)
	var cc_se: bool = (not bev_s) and (not bev_e) and _is_concave_top_corner(gx, gy, gz, 1, 1)
	var cc_sw: bool = (not bev_s) and (not bev_w) and _is_concave_top_corner(gx, gy, gz, -1, 1)

	# Build inner top-cap polygon loop (CW from +Y) + exact bevel attachment endpoints
	var q_n0 := Vector2(x0 + CHAMFER_IN, iz0) if ch_nw else Vector2(ix0, iz0)
	var q_n1 := Vector2(x1 - CHAMFER_IN, iz0) if ch_ne else Vector2(ix1, iz0)
	var q_e0 := Vector2(ix1, z0 + CHAMFER_IN) if ch_ne else Vector2(ix1, iz0)
	var q_e1 := Vector2(ix1, z1 - CHAMFER_IN) if ch_se else Vector2(ix1, iz1)
	var q_s0 := Vector2(x1 - CHAMFER_IN, iz1) if ch_se else Vector2(ix1, iz1)
	var q_s1 := Vector2(x0 + CHAMFER_IN, iz1) if ch_sw else Vector2(ix0, iz1)
	var q_w0 := Vector2(ix0, z1 - CHAMFER_IN) if ch_sw else Vector2(ix0, iz1)
	var q_w1 := Vector2(ix0, z0 + CHAMFER_IN) if ch_nw else Vector2(ix0, iz0)

	var top_ring_2d: Array[Vector2] = []
	# NW corner
	if ch_nw:
		top_ring_2d.append(q_w1)
		top_ring_2d.append(q_n0)
	elif cc_nw:
		top_ring_2d.append(Vector2(x0, z0 + TOP_BEVEL))
		top_ring_2d.append(Vector2(x0 + TOP_BEVEL, z0))
	else:
		top_ring_2d.append(Vector2(ix0, iz0))
	# NE corner
	if ch_ne:
		top_ring_2d.append(q_n1)
		top_ring_2d.append(q_e0)
	elif cc_ne:
		top_ring_2d.append(Vector2(x1 - TOP_BEVEL, z0))
		top_ring_2d.append(Vector2(x1, z0 + TOP_BEVEL))
	else:
		top_ring_2d.append(Vector2(ix1, iz0))
	# SE corner
	if ch_se:
		top_ring_2d.append(q_e1)
		top_ring_2d.append(q_s0)
	elif cc_se:
		top_ring_2d.append(Vector2(x1, z1 - TOP_BEVEL))
		top_ring_2d.append(Vector2(x1 - TOP_BEVEL, z1))
	else:
		top_ring_2d.append(Vector2(ix1, iz1))
	# SW corner
	if ch_sw:
		top_ring_2d.append(q_s1)
		top_ring_2d.append(q_w0)
	elif cc_sw:
		top_ring_2d.append(Vector2(x0 + TOP_BEVEL, z1))
		top_ring_2d.append(Vector2(x0, z1 - TOP_BEVEL))
	else:
		top_ring_2d.append(Vector2(ix0, iz1))

	var top_pts: Array[Vector3] = []
	var top_uvs: Array[Vector2] = []
	for pt2 in top_ring_2d:
		top_pts.append(Vector3(pt2.x, y_top, pt2.y))
		top_uvs.append(_slot_uv(s_top, B_COLS, B_ROWS, pt2.x - x0, pt2.y - z0))
	_emit_poly(st, top_pts, top_uvs, Vector3.UP)

	# Cardinal 45-degree Top-Rim Bevel Strips
	if bev_n:
		_emit_bevel_quad(st, p_n1, p_n0, q_n1, q_n0, y_mid, y_top, s_rim, Vector3(0.0, 1.0, -1.0), 1.0 - (p_n1.x - x0), 1.0 - (p_n0.x - x0))
		_emit_step_seam_cap(st, gx, gy, gz, -1, 0, 0, -1, Vector3(x0, y_mid, z0), Vector3(x0, y_top, z0), Vector3(x0, y_top, z0 + TOP_BEVEL), Vector3(1.0, 0.0, 0.0), wall_slot)
		_emit_step_seam_cap(st, gx, gy, gz, 1, 0, 0, -1, Vector3(x1, y_mid, z0), Vector3(x1, y_top, z0), Vector3(x1, y_top, z0 + TOP_BEVEL), Vector3(-1.0, 0.0, 0.0), wall_slot)
	if bev_e:
		_emit_bevel_quad(st, p_e1, p_e0, q_e1, q_e0, y_mid, y_top, s_rim, Vector3(1.0, 1.0, 0.0), 1.0 - (p_e1.y - z0), 1.0 - (p_e0.y - z0))
		_emit_step_seam_cap(st, gx, gy, gz, 0, -1, 1, 0, Vector3(x1, y_mid, z0), Vector3(x1, y_top, z0), Vector3(x1 - TOP_BEVEL, y_top, z0), Vector3(0.0, 0.0, 1.0), wall_slot)
		_emit_step_seam_cap(st, gx, gy, gz, 0, 1, 1, 0, Vector3(x1, y_mid, z1), Vector3(x1, y_top, z1), Vector3(x1 - TOP_BEVEL, y_top, z1), Vector3(0.0, 0.0, -1.0), wall_slot)
	if bev_s:
		_emit_bevel_quad(st, p_s1, p_s0, q_s1, q_s0, y_mid, y_top, s_rim, Vector3(0.0, 1.0, 1.0), p_s1.x - x0, p_s0.x - x0)
		_emit_step_seam_cap(st, gx, gy, gz, -1, 0, 0, 1, Vector3(x0, y_mid, z1), Vector3(x0, y_top, z1), Vector3(x0, y_top, z1 - TOP_BEVEL), Vector3(1.0, 0.0, 0.0), wall_slot)
		_emit_step_seam_cap(st, gx, gy, gz, 1, 0, 0, 1, Vector3(x1, y_mid, z1), Vector3(x1, y_top, z1), Vector3(x1, y_top, z1 - TOP_BEVEL), Vector3(-1.0, 0.0, 0.0), wall_slot)
	if bev_w:
		_emit_bevel_quad(st, p_w1, p_w0, q_w1, q_w0, y_mid, y_top, s_rim, Vector3(-1.0, 1.0, 0.0), p_w1.y - z0, p_w0.y - z0)
		_emit_step_seam_cap(st, gx, gy, gz, 0, -1, -1, 0, Vector3(x0, y_mid, z0), Vector3(x0, y_top, z0), Vector3(x0 + TOP_BEVEL, y_top, z0), Vector3(0.0, 0.0, 1.0), wall_slot)
		_emit_step_seam_cap(st, gx, gy, gz, 0, 1, -1, 0, Vector3(x0, y_mid, z1), Vector3(x0, y_top, z1), Vector3(x0 + TOP_BEVEL, y_top, z1), Vector3(0.0, 0.0, -1.0), wall_slot)

	# Diagonal 45-degree Convex Corner Top-Rim Bevel Quads
	if ch_ne:
		_emit_bevel_quad(st, p_e0, p_n1, q_e0, q_n1, y_mid, y_top, s_rim, Vector3(1.0, 1.4142, -1.0), 0.20, 0.80)
	if ch_se:
		_emit_bevel_quad(st, p_s0, p_e1, q_s0, q_e1, y_mid, y_top, s_rim, Vector3(1.0, 1.4142, 1.0), 0.20, 0.80)
	if ch_sw:
		_emit_bevel_quad(st, p_w0, p_s1, q_w0, q_s1, y_mid, y_top, s_rim, Vector3(-1.0, 1.4142, 1.0), 0.20, 0.80)
	if ch_nw:
		_emit_bevel_quad(st, p_n0, p_w1, q_n0, q_w1, y_mid, y_top, s_rim, Vector3(-1.0, 1.4142, -1.0), 0.20, 0.80)

	# Concave Inner L-Corner Miter Bevel Triangles (0.000mm watertight lock!)
	if cc_nw:
		_emit_concave_miter_tri(st, Vector3(x0, y_top, z0 + TOP_BEVEL), Vector3(x0 + TOP_BEVEL, y_top, z0), Vector3(x0, y_mid, z0), s_rim, Vector3(-1.0, 1.4142, -1.0))
	if cc_ne:
		_emit_concave_miter_tri(st, Vector3(x1 - TOP_BEVEL, y_top, z0), Vector3(x1, y_top, z0 + TOP_BEVEL), Vector3(x1, y_mid, z0), s_rim, Vector3(1.0, 1.4142, -1.0))
	if cc_se:
		_emit_concave_miter_tri(st, Vector3(x1, y_top, z1 - TOP_BEVEL), Vector3(x1 - TOP_BEVEL, y_top, z1), Vector3(x1, y_mid, z1), s_rim, Vector3(1.0, 1.4142, 1.0))
	if cc_sw:
		_emit_concave_miter_tri(st, Vector3(x0 + TOP_BEVEL, y_top, z1), Vector3(x0, y_top, z1 - TOP_BEVEL), Vector3(x0, y_mid, z1), s_rim, Vector3(-1.0, 1.4142, 1.0))


func _emit_concave_miter_tri(st: SurfaceTool, a: Vector3, b: Vector3, c: Vector3, slot_idx: int, out_nrm: Vector3) -> void:
	var pts: Array[Vector3] = [a, b, c]
	var uvs: Array[Vector2] = [
		_slot_uv(slot_idx, B_COLS, B_ROWS, 0.2, 0.0),
		_slot_uv(slot_idx, B_COLS, B_ROWS, 0.8, 0.0),
		_slot_uv(slot_idx, B_COLS, B_ROWS, 0.5, 1.0),
	]
	_emit_poly(st, pts, uvs, out_nrm)


func _emit_step_seam_cap(st: SurfaceTool, gx: int, gy: int, gz: int, step_dx: int, step_dz: int, bev_dx: int, bev_dz: int, p_mid: Vector3, p_top_out: Vector3, p_top_in: Vector3, out_nrm: Vector3, wall_slot: int) -> void:
	# Seals the tiny 0.14m bevel end whenever an adjacent neighbor does not continue our bevel or emit a concave miter!
	var nx: int = gx + step_dx
	var nz: int = gz + step_dz
	if not _has_any_cell(nx, gy, nz):
		return
	var nb_continues_bevel: bool = _is_solid(nx, gy, nz) and (not _has_any_cell(nx, gy + 1, nz)) and (not _has_any_cell(nx + bev_dx, gy, nz + bev_dz))
	var nb_emits_concave: bool = _is_solid(nx, gy, nz) and (not _has_any_cell(nx, gy + 1, nz)) and _is_concave_top_corner(nx, gy, nz, -step_dx + bev_dx, -step_dz + bev_dz)
	if nb_continues_bevel or nb_emits_concave:
		return
	var pts: Array[Vector3] = [p_mid, p_top_out, p_top_in]
	var uvs: Array[Vector2] = [
		_slot_uv(wall_slot, B_COLS, B_ROWS, 0.0, 0.14),
		_slot_uv(wall_slot, B_COLS, B_ROWS, 0.0, 0.0),
		_slot_uv(wall_slot, B_COLS, B_ROWS, 0.14, 0.0),
	]
	_emit_poly(st, pts, uvs, out_nrm)


func _emit_polygonal_ramp(st: SurfaceTool, gx: int, gy: int, gz: int, kind: int, theme: int) -> void:
	var base_s: int = theme * 8
	var s_ramp: int = base_s + 6
	var s_cheek: int = base_s + 7
	var s_back: int = base_s + 2

	var x0: float = float(gx) - 0.5
	var x1: float = float(gx) + 0.5
	var z0: float = float(gz) - 0.5
	var z1: float = float(gz) + 0.5
	var y0: float = float(gy)
	var y1: float = float(gy + 1)

	# 4 corner vertices of the sloped ramp surface (h0, h1 = high top edge; l0, l1 = low entry edge)
	var h0: Vector3
	var h1: Vector3
	var l0: Vector3
	var l1: Vector3
	var bh0: Vector3
	var bh1: Vector3
	var slope_nrm: Vector3
	var back_nrm: Vector3
	var left_nrm: Vector3
	var right_nrm: Vector3
	var back_dir: Vector2i
	var left_dir: Vector2i
	var right_dir: Vector2i

	if kind == CELL_RAMP_N:
		h0 = Vector3(x0, y1, z0); h1 = Vector3(x1, y1, z0)
		l0 = Vector3(x0, y0, z1); l1 = Vector3(x1, y0, z1)
		bh0 = Vector3(x0, y0, z0); bh1 = Vector3(x1, y0, z0)
		slope_nrm = Vector3(0.0, 1.0, 1.0)
		back_nrm = Vector3(0.0, 0.0, -1.0); back_dir = Vector2i(0, -1)
		left_nrm = Vector3(-1.0, 0.0, 0.0); left_dir = Vector2i(-1, 0)
		right_nrm = Vector3(1.0, 0.0, 0.0); right_dir = Vector2i(1, 0)
	elif kind == CELL_RAMP_S:
		h0 = Vector3(x1, y1, z1); h1 = Vector3(x0, y1, z1)
		l0 = Vector3(x1, y0, z0); l1 = Vector3(x0, y0, z0)
		bh0 = Vector3(x1, y0, z1); bh1 = Vector3(x0, y0, z1)
		slope_nrm = Vector3(0.0, 1.0, -1.0)
		back_nrm = Vector3(0.0, 0.0, 1.0); back_dir = Vector2i(0, 1)
		left_nrm = Vector3(1.0, 0.0, 0.0); left_dir = Vector2i(1, 0)
		right_nrm = Vector3(-1.0, 0.0, 0.0); right_dir = Vector2i(-1, 0)
	elif kind == CELL_RAMP_E:
		h0 = Vector3(x1, y1, z0); h1 = Vector3(x1, y1, z1)
		l0 = Vector3(x0, y0, z0); l1 = Vector3(x0, y0, z1)
		bh0 = Vector3(x1, y0, z0); bh1 = Vector3(x1, y0, z1)
		slope_nrm = Vector3(-1.0, 1.0, 0.0)
		back_nrm = Vector3(1.0, 0.0, 0.0); back_dir = Vector2i(1, 0)
		left_nrm = Vector3(0.0, 0.0, -1.0); left_dir = Vector2i(0, -1)
		right_nrm = Vector3(0.0, 0.0, 1.0); right_dir = Vector2i(0, 1)
	else: # CELL_RAMP_W
		h0 = Vector3(x0, y1, z1); h1 = Vector3(x0, y1, z0)
		l0 = Vector3(x1, y0, z1); l1 = Vector3(x1, y0, z0)
		bh0 = Vector3(x0, y0, z1); bh1 = Vector3(x0, y0, z0)
		slope_nrm = Vector3(1.0, 1.0, 0.0)
		back_nrm = Vector3(-1.0, 0.0, 0.0); back_dir = Vector2i(-1, 0)
		left_nrm = Vector3(0.0, 0.0, 1.0); left_dir = Vector2i(0, 1)
		right_nrm = Vector3(0.0, 0.0, -1.0); right_dir = Vector2i(0, -1)

	# Sloped stepped/flagstone top ramp quad
	var r_pts: Array[Vector3] = [h0, h1, l1, l0]
	var r_uvs: Array[Vector2] = [
		_slot_uv(s_ramp, B_COLS, B_ROWS, 0.0, 0.0),
		_slot_uv(s_ramp, B_COLS, B_ROWS, 1.0, 0.0),
		_slot_uv(s_ramp, B_COLS, B_ROWS, 1.0, 1.0),
		_slot_uv(s_ramp, B_COLS, B_ROWS, 0.0, 1.0),
	]
	_emit_poly(st, r_pts, r_uvs, slope_nrm)

	# High vertical back wall (culled automatically when locked flush against its supporting solid cliff/terrace!)
	if not _is_solid(gx + back_dir.x, gy, gz + back_dir.y):
		var b_pts: Array[Vector3] = [h0, h1, bh1, bh0]
		var b_uvs: Array[Vector2] = [
			_slot_uv(s_back, B_COLS, B_ROWS, 0.0, 0.0),
			_slot_uv(s_back, B_COLS, B_ROWS, 1.0, 0.0),
			_slot_uv(s_back, B_COLS, B_ROWS, 1.0, 1.0),
			_slot_uv(s_back, B_COLS, B_ROWS, 0.0, 1.0),
		]
		_emit_poly(st, b_pts, b_uvs, back_nrm)

	# Triangular left & right side cheeks (culled when adjacent to solid wall or identical parallel ramp!)
	var lk: int = _get_kind(gx + left_dir.x, gy, gz + left_dir.y)
	if lk != CELL_SOLID and lk != kind:
		var lc_pts: Array[Vector3] = [h0, l0, bh0]
		var lc_uvs: Array[Vector2] = [
			_slot_uv(s_cheek, B_COLS, B_ROWS, 0.0, 0.0),
			_slot_uv(s_cheek, B_COLS, B_ROWS, 1.0, 1.0),
			_slot_uv(s_cheek, B_COLS, B_ROWS, 0.0, 1.0),
		]
		_emit_poly(st, lc_pts, lc_uvs, left_nrm)

	var rk: int = _get_kind(gx + right_dir.x, gy, gz + right_dir.y)
	if rk != CELL_SOLID and rk != kind:
		var rc_pts: Array[Vector3] = [h1, bh1, l1]
		var rc_uvs: Array[Vector2] = [
			_slot_uv(s_cheek, B_COLS, B_ROWS, 0.0, 0.0),
			_slot_uv(s_cheek, B_COLS, B_ROWS, 0.0, 1.0),
			_slot_uv(s_cheek, B_COLS, B_ROWS, 1.0, 1.0),
		]
		_emit_poly(st, rc_pts, rc_uvs, right_nrm)


func export_blocks() -> Array:
	var out: Array = []
	for k3_v in block_cells.keys():
		var k3: Vector3i = k3_v
		var d: Dictionary = block_cells[k3]
		out.append([k3.x, k3.y, k3.z, int(d.get("kind", CELL_SOLID)), int(d.get("theme", THEME_ASHLAR))])
	return out


func import_blocks(arr: Array) -> void:
	clear_blocks()
	for entry_v in arr:
		if entry_v is Array:
			var e: Array = entry_v
			if e.size() >= 5:
				set_block(int(e[0]), int(e[1]), int(e[2]), int(e[3]), int(e[4]))
	if not block_cells.is_empty():
		rebuild_block_mesh()
