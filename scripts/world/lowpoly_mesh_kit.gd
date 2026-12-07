class_name LowPolyMeshKit
extends RefCounted

## Procedural Faceted Pixel Low-Poly 3D Mesh Generator (Godot 4.4 Forward+).
## Every triangle uses explicit FLAT per-face normals + outward CW Godot winding +
## UVs + tangents so crisp 32-texel/m pixel textures meet crisp faceted low-poly silhouettes!

static var _cache: Dictionary = {}


static func clear_cache() -> void:
	_cache.clear()


static func _append_flat_tri(st: SurfaceTool, a: Vector3, b: Vector3, c: Vector3, uv_scale: float = 0.5) -> void:
	var n: Vector3 = (c - a).cross(b - a)
	if n.length_squared() < 0.0000001:
		return
	n = n.normalized()
	var an := Vector3(absf(n.x), absf(n.y), absf(n.z))
	var verts: Array[Vector3] = [a, b, c]
	st.set_normal(n)
	for v in verts:
		var uv: Vector2
		if an.y >= an.x and an.y >= an.z:
			uv = Vector2(v.x, v.z) * uv_scale
		elif an.x >= an.z:
			uv = Vector2(v.z, -v.y) * uv_scale
		else:
			uv = Vector2(v.x, -v.y) * uv_scale
		st.set_uv(uv)
		st.add_vertex(v)


static func _append_outward_tri(st: SurfaceTool, a: Vector3, b: Vector3, c: Vector3, ref_inside: Vector3, uv_scale: float = 0.5) -> void:
	var tri_c: Vector3 = (a + b + c) / 3.0
	var n: Vector3 = (c - a).cross(b - a)
	if n.dot(tri_c - ref_inside) < 0.0:
		_append_flat_tri(st, a, c, b, uv_scale)
	else:
		_append_flat_tri(st, a, b, c, uv_scale)


static func _finish_mesh(st: SurfaceTool) -> ArrayMesh:
	st.generate_tangents()
	return st.commit()


static func make_faceted_icosphere(radii: Vector3, detail: int = 1, jitter: float = 0.14, seed_v: int = 1) -> ArrayMesh:
	var key: String = "ico_%d_%d_%d_%d_%d_%d" % [
		int(round(radii.x * 100.0)), int(round(radii.y * 100.0)), int(round(radii.z * 100.0)),
		detail, int(round(jitter * 100.0)), seed_v
	]
	if _cache.has(key):
		return _cache[key]

	var t: float = (1.0 + sqrt(5.0)) * 0.5
	var base_v: Array[Vector3] = [
		Vector3(-1, t, 0), Vector3(1, t, 0), Vector3(-1, -t, 0), Vector3(1, -t, 0),
		Vector3(0, -1, t), Vector3(0, 1, t), Vector3(0, -1, -t), Vector3(0, 1, -t),
		Vector3(t, 0, -1), Vector3(t, 0, 1), Vector3(-t, 0, -1), Vector3(-t, 0, 1),
	]
	for i in range(base_v.size()):
		base_v[i] = base_v[i].normalized()

	var tris: Array[Array] = [
		[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11],
		[1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8],
		[3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9],
		[4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1],
	]

	var cur_verts: Array[Vector3] = base_v
	var cur_tris: Array[Array] = tris
	for _d in range(maxi(0, mini(detail, 2))):
		var mid_map: Dictionary = {}
		var next_tris: Array[Array] = []
		for tri in cur_tris:
			var i0: int = int(tri[0])
			var i1: int = int(tri[1])
			var i2: int = int(tri[2])
			var m01: int = _get_midpoint(i0, i1, cur_verts, mid_map)
			var m12: int = _get_midpoint(i1, i2, cur_verts, mid_map)
			var m20: int = _get_midpoint(i2, i0, cur_verts, mid_map)
			next_tris.append([i0, m01, m20])
			next_tris.append([i1, m12, m01])
			next_tris.append([i2, m20, m12])
			next_tris.append([m01, m12, m20])
		cur_tris = next_tris

	var rng := RandomNumberGenerator.new()
	rng.seed = seed_v * 7919 + 13
	var displaced: Array[Vector3] = []
	for v in cur_verts:
		var s: float = 1.0 + rng.randf_range(-jitter, jitter)
		displaced.append(Vector3(v.x * radii.x * s, v.y * radii.y * s, v.z * radii.z * s))

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for tri2 in cur_tris:
		var a: Vector3 = displaced[int(tri2[0])]
		var b: Vector3 = displaced[int(tri2[1])]
		var c: Vector3 = displaced[int(tri2[2])]
		_append_outward_tri(st, a, b, c, Vector3.ZERO, 0.5)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh


static func _get_midpoint(i0: int, i1: int, verts: Array[Vector3], mid_map: Dictionary) -> int:
	var a: int = mini(i0, i1)
	var b: int = maxi(i0, i1)
	var k: String = str(a) + "_" + str(b)
	if mid_map.has(k):
		return int(mid_map[k])
	var mv: Vector3 = (verts[a] + verts[b]).normalized()
	var idx: int = verts.size()
	verts.append(mv)
	mid_map[k] = idx
	return idx


static func make_hex_crystal(radius: float, height: float, sides: int = 6) -> ArrayMesh:
	var key: String = "hex_%d_%d_%d" % [int(round(radius * 100.0)), int(round(height * 100.0)), sides]
	if _cache.has(key):
		return _cache[key]

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var shaft_h: float = height * 0.66
	var r_bot: float = radius * 0.72
	var r_mid: float = radius * 1.06
	var tip := Vector3(0.0, height, 0.0)
	var bot_c := Vector3(0.0, 0.0, 0.0)
	var ref_in := Vector3(0.0, height * 0.42, 0.0)

	for i in range(sides):
		var a0: float = float(i) * TAU / float(sides)
		var a1: float = float((i + 1) % sides) * TAU / float(sides)
		var b0 := Vector3(cos(a0) * r_bot, 0.0, sin(a0) * r_bot)
		var b1 := Vector3(cos(a1) * r_bot, 0.0, sin(a1) * r_bot)
		var m0 := Vector3(cos(a0) * r_mid, shaft_h, sin(a0) * r_mid)
		var m1 := Vector3(cos(a1) * r_mid, shaft_h, sin(a1) * r_mid)
		_append_outward_tri(st, b0, m0, m1, ref_in, 0.75)
		_append_outward_tri(st, b0, m1, b1, ref_in, 0.75)
		_append_outward_tri(st, m0, tip, m1, ref_in, 0.75)
		_append_outward_tri(st, bot_c, b0, b1, ref_in, 0.75)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh


static func make_tapered_prism(r_bot: float, r_top: float, height: float, sides: int = 6, twist_deg: float = 0.0) -> ArrayMesh:
	var key: String = "prism_%d_%d_%d_%d_%d" % [
		int(round(r_bot * 100.0)), int(round(r_top * 100.0)), int(round(height * 100.0)), sides, int(round(twist_deg))
	]
	if _cache.has(key):
		return _cache[key]

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var twist: float = deg_to_rad(twist_deg)
	var bot_c := Vector3(0.0, 0.0, 0.0)
	var top_c := Vector3(0.0, height, 0.0)
	var ref_in := Vector3(0.0, height * 0.5, 0.0)

	for i in range(sides):
		var a0: float = float(i) * TAU / float(sides)
		var a1: float = float((i + 1) % sides) * TAU / float(sides)
		var b0 := Vector3(cos(a0) * r_bot, 0.0, sin(a0) * r_bot)
		var b1 := Vector3(cos(a1) * r_bot, 0.0, sin(a1) * r_bot)
		var t0 := Vector3(cos(a0 + twist) * r_top, height, sin(a0 + twist) * r_top)
		var t1 := Vector3(cos(a1 + twist) * r_top, height, sin(a1 + twist) * r_top)
		_append_outward_tri(st, b0, t0, t1, ref_in, 0.5)
		_append_outward_tri(st, b0, t1, b1, ref_in, 0.5)
		if r_top > 0.005:
			_append_outward_tri(st, top_c, t0, t1, ref_in, 0.5)
		if r_bot > 0.005:
			_append_outward_tri(st, bot_c, b0, b1, ref_in, 0.5)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh


static func make_faceted_octahedron(r_xz: float, r_y: float) -> ArrayMesh:
	var key: String = "oct_%d_%d" % [int(round(r_xz * 100.0)), int(round(r_y * 100.0))]
	if _cache.has(key):
		return _cache[key]

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var top := Vector3(0.0, r_y, 0.0)
	var bot := Vector3(0.0, -r_y, 0.0)
	var eq: Array[Vector3] = [
		Vector3(r_xz, 0.0, 0.0),
		Vector3(0.0, 0.0, r_xz),
		Vector3(-r_xz, 0.0, 0.0),
		Vector3(0.0, 0.0, -r_xz),
	]
	for i in range(4):
		var a: Vector3 = eq[i]
		var b: Vector3 = eq[(i + 1) % 4]
		_append_outward_tri(st, a, top, b, Vector3.ZERO, 1.0)
		_append_outward_tri(st, b, bot, a, Vector3.ZERO, 1.0)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh


static func make_lowpoly_mountain_spire(radius: float, height: float, seed_v: int = 1) -> ArrayMesh:
	var key: String = "mtn_%d_%d_%d" % [int(round(radius * 100.0)), int(round(height * 100.0)), seed_v]
	if _cache.has(key):
		return _cache[key]

	var rng := RandomNumberGenerator.new()
	rng.seed = seed_v * 3571 + 29
	var sides: int = 7
	var ring_bot: Array[Vector3] = []
	var ring_mid: Array[Vector3] = []
	for i in range(sides):
		var a: float = float(i) * TAU / float(sides) + rng.randf_range(-0.14, 0.14)
		var rb: float = radius * rng.randf_range(0.84, 1.18)
		var rm: float = radius * rng.randf_range(0.42, 0.64)
		ring_bot.append(Vector3(cos(a) * rb, 0.0, sin(a) * rb))
		ring_mid.append(Vector3(cos(a + 0.2) * rm, height * rng.randf_range(0.46, 0.62), sin(a + 0.2) * rm))
	var apex := Vector3(rng.randf_range(-radius * 0.12, radius * 0.12), height, rng.randf_range(-radius * 0.12, radius * 0.12))
	var ref_in := Vector3(0.0, height * 0.30, 0.0)

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i in range(sides):
		var j: int = (i + 1) % sides
		_append_outward_tri(st, ring_bot[i], ring_mid[i], ring_mid[j], ref_in, 0.35)
		_append_outward_tri(st, ring_bot[i], ring_mid[j], ring_bot[j], ref_in, 0.35)
		_append_outward_tri(st, ring_mid[i], apex, ring_mid[j], ref_in, 0.35)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh


static func make_chiseled_box(size: Vector3, bevel: float = 0.08) -> ArrayMesh:
	var key: String = "cbox_%d_%d_%d_%d" % [
		int(round(size.x * 100.0)), int(round(size.y * 100.0)), int(round(size.z * 100.0)), int(round(bevel * 100.0))
	]
	if _cache.has(key):
		return _cache[key]

	var hx: float = size.x * 0.5
	var hy: float = size.y * 0.5
	var hz: float = size.z * 0.5
	var bx: float = minf(bevel, hx * 0.35)
	var by: float = minf(bevel, hy * 0.35)
	var bz: float = minf(bevel, hz * 0.35)

	var bot: Array[Vector3] = [
		Vector3(-hx + bx, -hy, hz), Vector3(hx - bx, -hy, hz),
		Vector3(hx, -hy, hz - bz), Vector3(hx, -hy, -hz + bz),
		Vector3(hx - bx, -hy, -hz), Vector3(-hx + bx, -hy, -hz),
		Vector3(-hx, -hy, -hz + bz), Vector3(-hx, -hy, hz - bz),
	]
	var shd: Array[Vector3] = []
	var top: Array[Vector3] = []
	for p in bot:
		shd.append(Vector3(p.x, hy - by, p.z))
		var sx: float = signf(p.x)
		var sz: float = signf(p.z)
		var tx: float = p.x - sx * bx * 0.65 if absf(p.x) > hx - bx * 1.1 else p.x
		var tz: float = p.z - sz * bz * 0.65 if absf(p.z) > hz - bz * 1.1 else p.z
		top.append(Vector3(tx, hy, tz))

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var c_bot := Vector3(0.0, -hy, 0.0)
	var c_top := Vector3(0.0, hy, 0.0)
	for i in range(8):
		var j: int = (i + 1) % 8
		_append_outward_tri(st, bot[i], shd[i], shd[j], Vector3.ZERO, 0.5)
		_append_outward_tri(st, bot[i], shd[j], bot[j], Vector3.ZERO, 0.5)
		_append_outward_tri(st, shd[i], top[i], top[j], Vector3.ZERO, 0.5)
		_append_outward_tri(st, shd[i], top[j], shd[j], Vector3.ZERO, 0.5)
		_append_outward_tri(st, c_top, top[i], top[j], Vector3.ZERO, 0.5)
		_append_outward_tri(st, c_bot, bot[i], bot[j], Vector3.ZERO, 0.5)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh


static func make_crescent_wave_mesh(radius: float = 1.25, width: float = 0.52, thickness: float = 0.16, segs: int = 7) -> ArrayMesh:
	var key: String = "cresc_%d_%d_%d_%d" % [
		int(round(radius * 100.0)), int(round(width * 100.0)), int(round(thickness * 100.0)), segs
	]
	if _cache.has(key):
		return _cache[key]

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var ang_span: float = deg_to_rad(106.0)

	var out_pts: Array[Vector3] = []
	var in_pts: Array[Vector3] = []
	var top_pts: Array[Vector3] = []
	var bot_pts: Array[Vector3] = []

	for i in range(segs + 1):
		var u: float = float(i) / float(segs)
		var a: float = lerpf(-ang_span, ang_span, u)
		var env: float = sin(u * PI)
		var w_loc: float = width * pow(maxf(0.0, env), 0.72)
		var t_loc: float = thickness * pow(maxf(0.0, env), 0.75)
		var r_out: float = radius + w_loc * 0.42
		var r_in: float = maxf(0.10, radius - w_loc * 0.58)
		var r_mid: float = (r_out + r_in) * 0.52
		var dir_x: float = sin(a)
		var dir_z: float = cos(a)
		out_pts.append(Vector3(dir_x * r_out, 0.0, dir_z * r_out))
		in_pts.append(Vector3(dir_x * r_in, 0.0, dir_z * r_in))
		top_pts.append(Vector3(dir_x * r_mid, t_loc, dir_z * r_mid))
		bot_pts.append(Vector3(dir_x * r_mid, -t_loc, dir_z * r_mid))

	for i in range(segs):
		var ref_c: Vector3 = (out_pts[i] + in_pts[i] + out_pts[i + 1] + in_pts[i + 1]) * 0.25
		_append_outward_tri(st, out_pts[i], top_pts[i], top_pts[i + 1], ref_c, 1.2)
		_append_outward_tri(st, out_pts[i], top_pts[i + 1], out_pts[i + 1], ref_c, 1.2)
		_append_outward_tri(st, top_pts[i], in_pts[i], in_pts[i + 1], ref_c, 1.2)
		_append_outward_tri(st, top_pts[i], in_pts[i + 1], top_pts[i + 1], ref_c, 1.2)
		_append_outward_tri(st, out_pts[i], bot_pts[i + 1], bot_pts[i], ref_c, 1.2)
		_append_outward_tri(st, out_pts[i], out_pts[i + 1], bot_pts[i + 1], ref_c, 1.2)
		_append_outward_tri(st, bot_pts[i], in_pts[i + 1], in_pts[i], ref_c, 1.2)
		_append_outward_tri(st, bot_pts[i], bot_pts[i + 1], in_pts[i + 1], ref_c, 1.2)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh


static func make_faceted_ring_mesh(inner_r: float = 0.80, outer_r: float = 1.0, height: float = 0.22, sides: int = 10) -> ArrayMesh:
	var key: String = "fring_%d_%d_%d_%d" % [
		int(round(inner_r * 100.0)), int(round(outer_r * 100.0)), int(round(height * 100.0)), sides
	]
	if _cache.has(key):
		return _cache[key]

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var mid_r: float = (inner_r + outer_r) * 0.5
	var hh: float = height * 0.5

	for i in range(sides):
		var a0: float = float(i) * TAU / float(sides)
		var a1: float = float((i + 1) % sides) * TAU / float(sides)
		var c0: float = cos(a0)
		var s0: float = sin(a0)
		var c1: float = cos(a1)
		var s1: float = sin(a1)
		var o0 := Vector3(c0 * outer_r, 0.0, s0 * outer_r)
		var o1 := Vector3(c1 * outer_r, 0.0, s1 * outer_r)
		var n0 := Vector3(c0 * inner_r, 0.0, s0 * inner_r)
		var n1 := Vector3(c1 * inner_r, 0.0, s1 * inner_r)
		var t0 := Vector3(c0 * mid_r, hh, s0 * mid_r)
		var t1 := Vector3(c1 * mid_r, hh, s1 * mid_r)
		var b0 := Vector3(c0 * mid_r, -hh, s0 * mid_r)
		var b1 := Vector3(c1 * mid_r, -hh, s1 * mid_r)
		var ref_in := Vector3((c0 + c1) * 0.5 * mid_r, 0.0, (s0 + s1) * 0.5 * mid_r)
		_append_outward_tri(st, o0, t0, t1, ref_in, 1.0)
		_append_outward_tri(st, o0, t1, o1, ref_in, 1.0)
		_append_outward_tri(st, t0, n0, n1, ref_in, 1.0)
		_append_outward_tri(st, t0, n1, t1, ref_in, 1.0)
		_append_outward_tri(st, o0, b1, b0, ref_in, 1.0)
		_append_outward_tri(st, o0, o1, b1, ref_in, 1.0)
		_append_outward_tri(st, b0, n1, n0, ref_in, 1.0)
		_append_outward_tri(st, b0, b1, n1, ref_in, 1.0)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh


static func make_star_bolt_mesh(length: float = 0.95, radius: float = 0.20) -> ArrayMesh:
	var key: String = "sbolt_%d_%d" % [int(round(length * 100.0)), int(round(radius * 100.0))]
	if _cache.has(key):
		return _cache[key]

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var tip := Vector3(0.0, 0.0, length * 0.58)
	var tail := Vector3(0.0, 0.0, -length * 0.42)
	var sides: int = 6
	for i in range(sides):
		var a0: float = float(i) * TAU / float(sides)
		var a1: float = float((i + 1) % sides) * TAU / float(sides)
		var m0 := Vector3(cos(a0) * radius, sin(a0) * radius, length * 0.06)
		var m1 := Vector3(cos(a1) * radius, sin(a1) * radius, length * 0.06)
		_append_outward_tri(st, m0, tip, m1, Vector3.ZERO, 1.5)
		_append_outward_tri(st, m1, tail, m0, Vector3.ZERO, 1.5)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh


static func _append_prism_seg(st: SurfaceTool, p0: Vector3, p1: Vector3, r0: float, r1: float, sides: int, uv_s: float = 1.8) -> void:
	var axis: Vector3 = p1 - p0
	if axis.length_squared() < 0.00001:
		return
	var u_dir: Vector3 = axis.normalized()
	var ref_v := Vector3(0.0, 0.0, 1.0) if absf(u_dir.z) < 0.85 else Vector3(1.0, 0.0, 0.0)
	var right: Vector3 = ref_v.cross(u_dir).normalized()
	var fwd: Vector3 = u_dir.cross(right).normalized()
	var mid: Vector3 = (p0 + p1) * 0.5
	for i in range(sides):
		var a0: float = float(i) * TAU / float(sides)
		var a1: float = float((i + 1) % sides) * TAU / float(sides)
		var d0: Vector3 = right * cos(a0) + fwd * sin(a0)
		var d1: Vector3 = right * cos(a1) + fwd * sin(a1)
		var b0: Vector3 = p0 + d0 * r0
		var b1: Vector3 = p0 + d1 * r0
		var t0: Vector3 = p1 + d0 * r1
		var t1: Vector3 = p1 + d1 * r1
		_append_outward_tri(st, b0, t0, t1, mid, uv_s)
		_append_outward_tri(st, b0, t1, b1, mid, uv_s)
		if r1 > 0.002:
			_append_outward_tri(st, p1, t0, t1, mid, uv_s)
		if r0 > 0.002:
			_append_outward_tri(st, p0, b0, b1, mid, uv_s)


static func make_handheld_weapon_mesh(item_kind: String, item_id: String) -> ArrayMesh:
	var key: String = "hw_" + item_kind + "_" + item_id
	if _cache.has(key):
		return _cache[key]

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)

	if item_kind == "melee" or item_kind == "melee_wave":
		var is_big: bool = (item_kind == "melee_wave")
		var blen: float = 0.68 if is_big else 0.50
		var bw: float = 0.095 if is_big else 0.068
		var bt: float = 0.036 if is_big else 0.028
		_append_prism_seg(st, Vector3(0.0, -0.18, 0.0), Vector3(0.0, 0.02, 0.0), 0.024, 0.028, 6, 2.5)
		_append_prism_seg(st, Vector3(-0.12 if is_big else -0.09, 0.03, 0.0), Vector3(0.12 if is_big else 0.09, 0.03, 0.0), 0.026, 0.026, 4, 2.5)
		var base := Vector3(0.0, 0.04, 0.0)
		var mid := Vector3(0.0, 0.04 + blen * 0.65, 0.0)
		var tip := Vector3(0.0, 0.04 + blen, 0.0)
		var b_l := Vector3(-bw * 0.78, base.y, 0.0)
		var b_r := Vector3(bw * 0.78, base.y, 0.0)
		var b_f := Vector3(0.0, base.y, bt)
		var b_k := Vector3(0.0, base.y, -bt)
		var m_l := Vector3(-bw * 1.12, mid.y, 0.0)
		var m_r := Vector3(bw * 1.12, mid.y, 0.0)
		var m_f := Vector3(0.0, mid.y, bt * 1.15)
		var m_k := Vector3(0.0, mid.y, -bt * 1.15)
		var rc := Vector3(0.0, blen * 0.45, 0.0)
		for quad_p in [[b_l, b_f, m_f, m_l], [b_f, b_r, m_r, m_f], [b_r, b_k, m_k, m_r], [b_k, b_l, m_l, m_k]]:
			_append_outward_tri(st, quad_p[0], quad_p[2], quad_p[1], rc, 2.0)
			_append_outward_tri(st, quad_p[0], quad_p[3], quad_p[2], rc, 2.0)
		for tip_p in [[m_l, m_f], [m_f, m_r], [m_r, m_k], [m_k, m_l]]:
			_append_outward_tri(st, tip_p[0], tip, tip_p[1], rc, 2.0)
	elif item_kind == "pickaxe":
		_append_prism_seg(st, Vector3(0.0, -0.20, 0.0), Vector3(0.0, 0.34, 0.0), 0.025, 0.028, 6, 2.4)
		_append_prism_seg(st, Vector3(0.0, 0.32, 0.0), Vector3(0.0, 0.24, -0.26), 0.048, 0.012, 5, 2.4)
		_append_prism_seg(st, Vector3(0.0, 0.32, 0.0), Vector3(0.0, 0.24, 0.22), 0.048, 0.014, 5, 2.4)
	elif item_kind == "ranged":
		_append_prism_seg(st, Vector3(0.0, -0.22, 0.0), Vector3(0.0, 0.34, 0.0), 0.022, 0.030, 6, 2.4)
		_append_prism_seg(st, Vector3(0.0, 0.32, 0.0), Vector3(0.0, 0.40, 0.0), 0.068, 0.042, 6, 2.4)
		_append_prism_seg(st, Vector3(0.0, 0.41, 0.0), Vector3(0.0, 0.56, 0.0), 0.088, 0.006, 6, 2.4)
		_append_prism_seg(st, Vector3(0.0, 0.41, 0.0), Vector3(0.0, 0.34, 0.0), 0.088, 0.020, 6, 2.4)
	elif item_id == "item_torch":
		_append_prism_seg(st, Vector3(0.0, -0.16, 0.0), Vector3(0.0, 0.20, 0.0), 0.032, 0.048, 6, 2.4)
		_append_prism_seg(st, Vector3(0.0, 0.19, 0.0), Vector3(0.0, 0.38, 0.0), 0.068, 0.008, 5, 2.4)
	else:
		_append_prism_seg(st, Vector3(0.0, -0.06, 0.0), Vector3(0.0, 0.18, 0.0), 0.13, 0.11, 6, 2.0)

	var mesh: ArrayMesh = _finish_mesh(st)
	_cache[key] = mesh
	return mesh
