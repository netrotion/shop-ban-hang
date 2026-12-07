class_name TerraprismaManager
extends Node3D

## Studio-Grade Wuxia + Terraria 1.4 Summoner Weapon: "Thánh Kiếm Quang Lăng Terraprisma" (Up to 13 Celestial Swords!)
## Features:
##   - 32-Frame (8x4 of 80x80) Animated Pixel-PBR Wuxia Celestial Jian with undulating twin silk pommel tassels
##   - Batched Single-Draw-Call 3D Silk Sword-Qi Ribbons ("Dải Lụa Kiếm Khí Đuôi Én Phấp Phới") trailing every sword!
##   - Smooth 4x4 Bayer Pixel-Dithered Kiếm Ảnh Afterimages + 8-Frame 3D Cross-Moon Impact Slashes (vfx_terraprisma_slash)
##   - Idle / Escort: Wide 180-deg Peacock Sword-Halo ("Thiên Vũ Kiếm Dực") + 2 Figure-8 Orbiting Spirit Swords ("Song Long Hộ Chủ")
##   - 5 Autonomous 3D Vertical Wuxia Combat Techniques:
##       1) DRAGON_SLALOM  (Du Long Xuyên Hoa — Sinusoidal 3D S-Curve Slalom trailing long curving silk ribbons)
##       2) METEOR_THRUST  (Lưu Quang Phá Không — Coil pullback -> 35 m/s piercing 3D thrust + Kiếm Ảnh corridor)
##       3) CRESCENT_SWEEP (Trảm Nguyệt Kiếm Vũ — 225-deg inclined 3D orbital moon-cleave + vfx_terraprisma_slash)
##       4) LOTUS_WHEEL    (Liên Hoa Kiếm Luân — Inclined gyroscopic Yin-Yang comet-crescent vortex around target altitude)
##       5) WANJIAN_RAIN   (Vạn Kiếm Quy Tông — 13-Sword Celestial Lotus Sky-Dome locking inward -> staggered 13-blade cascade!)

const MAX_BLADES: int = 13
const AGGRO_RANGE_3D: float = 19.5
const BASE_DAMAGE: int = 54
const TRAIL_SEGMENTS: int = 16
const GHOST_POOL_SIZE: int = 56
const SLASH_POOL_SIZE: int = 20

# 13-Hue Terraria Empress Prismatic Rainbow Spectrum (calibrated for ACES bloom!)
const PRISM_COLORS: Array[Color] = [
	Color("#ff3e68"), # 0: Empress Ruby Crimson
	Color("#ff7834"), # 1: Solar Coral Orange
	Color("#ffcb36"), # 2: Dawn Aureate Gold
	Color("#b8f53b"), # 3: Prism Chartreuse
	Color("#3ef284"), # 4: Emerald Starlight
	Color("#30f5ca"), # 5: Aurora Mint Jade
	Color("#38e8ff"), # 6: Glacier Crystal Cyan
	Color("#4ca8ff"), # 7: Celestial Sky Azure
	Color("#6d72ff"), # 8: Astral Royal Indigo
	Color("#aa5cff"), # 9: Amethyst Nebula
	Color("#e854ff"), # 10: Orchid Prism Magenta
	Color("#ff5ac4"), # 11: Empress Rose Pink
	Color("#d8f4ff"), # 12: Crown Diamond Starlight
]

enum BladeMode {
	WING_FORMATION,
	DRAGON_SLALOM,
	METEOR_COIL,
	METEOR_THRUST,
	CRESCENT_SWEEP,
	LOTUS_WHEEL,
	WANJIAN_DOME,
	WANJIAN_DIVE,
}

var qa_pose_variant: int = 0 # 0 = Peacock Halo + Hybrid 3D Combat (qa_47); 1 = Grand Wanjian Sky-Lotus + Dragon Helix (qa_50)

var _blades: Array[Dictionary] = []
var _ghost_pool: Array[Dictionary] = []
var _slash_pool: Array[Dictionary] = []
var _ghost_cursor: int = 0
var _slash_cursor: int = 0
var _pools_ready: bool = false
var _time_acc: float = 0.0
var _wanjian_auto_cd: float = 5.4
var _focus_target_pos: Vector3 = Vector3.ZERO
var _focus_timer: float = 0.0
var _qa_fx_seeded_variant: int = -1

var _blade_shader: Shader
var _ribbon_shader: Shader
var _alb_tex: Texture2D
var _nrm_tex: Texture2D
var _emi_tex: Texture2D
var _slash_alb_tex: Texture2D
var _slash_nrm_tex: Texture2D
var _slash_emi_tex: Texture2D

var _blade_mesh: QuadMesh
var _ghost_mesh: QuadMesh
var _slash_mesh: QuadMesh

var _ribbon_mi: MeshInstance3D
var _ribbon_im: ImmediateMesh
var _ribbon_mat: ShaderMaterial


func _ready() -> void:
	_blade_shader = load("res://shaders/terraprisma_blade.gdshader") as Shader
	_ribbon_shader = load("res://shaders/terraprisma_ribbon.gdshader") as Shader

	_alb_tex = AssetLoader.load_png("res://assets/vfx/vfx_terraprisma_blade_albedo.png")
	_nrm_tex = AssetLoader.load_png("res://assets/vfx/vfx_terraprisma_blade_normal.png")
	_emi_tex = AssetLoader.load_png("res://assets/vfx/vfx_terraprisma_blade_emissive.png")

	_slash_alb_tex = AssetLoader.load_png("res://assets/vfx/vfx_terraprisma_slash_albedo.png")
	_slash_nrm_tex = AssetLoader.load_png("res://assets/vfx/vfx_terraprisma_slash_normal.png")
	_slash_emi_tex = AssetLoader.load_png("res://assets/vfx/vfx_terraprisma_slash_emissive.png")

	_blade_mesh = QuadMesh.new()
	_blade_mesh.size = Vector2(2.05, 2.05)
	_ghost_mesh = QuadMesh.new()
	_ghost_mesh.size = Vector2(1.94, 1.94)
	_slash_mesh = QuadMesh.new()
	_slash_mesh.size = Vector2(2.55, 2.55)

	# Single batched 3D Wuxia Silk Sword-Qi Ribbon Mesh for all 13 fluttering trails (1 draw call!)
	_ribbon_im = ImmediateMesh.new()
	_ribbon_mat = ShaderMaterial.new()
	_ribbon_mat.shader = _ribbon_shader
	_ribbon_mat.set_shader_parameter("ribbon_energy", 1.12)
	_ribbon_mi = MeshInstance3D.new()
	_ribbon_mi.mesh = _ribbon_im
	_ribbon_mi.layers = 2
	_ribbon_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_ribbon_mi.material_override = _ribbon_mat
	add_child(_ribbon_mi)


func get_blade_count() -> int:
	return _blades.size()


func _ensure_fx_pools() -> void:
	if _pools_ready:
		return
	_pools_ready = true
	for _gi in range(GHOST_POOL_SIZE):
		var gsm := ShaderMaterial.new()
		gsm.shader = _blade_shader
		gsm.set_shader_parameter("albedo_sheet", _alb_tex)
		gsm.set_shader_parameter("normal_sheet", _nrm_tex)
		gsm.set_shader_parameter("emissive_sheet", _emi_tex)
		gsm.set_shader_parameter("hframes", 8.0)
		gsm.set_shader_parameter("vframes", 4.0)
		gsm.set_shader_parameter("is_ghost", 1.0)
		var gmi := MeshInstance3D.new()
		gmi.mesh = _ghost_mesh
		gmi.layers = 2
		gmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		gmi.material_override = gsm
		gmi.visible = false
		add_child(gmi)
		_ghost_pool.append({
			"node": gmi,
			"mat": gsm,
			"color": Color.WHITE,
			"init_alpha": 0.72,
			"life": 0.0,
			"max_life": 0.25,
			"active": false,
		})
	for _si in range(SLASH_POOL_SIZE):
		var ssm := ShaderMaterial.new()
		ssm.shader = _blade_shader
		ssm.set_shader_parameter("albedo_sheet", _slash_alb_tex)
		ssm.set_shader_parameter("normal_sheet", _slash_nrm_tex)
		ssm.set_shader_parameter("emissive_sheet", _slash_emi_tex)
		ssm.set_shader_parameter("hframes", 8.0)
		ssm.set_shader_parameter("vframes", 1.0)
		ssm.set_shader_parameter("row_idx", 0.0)
		ssm.set_shader_parameter("emissive_energy", 1.46)
		ssm.set_shader_parameter("is_ghost", 0.0)
		var smi := MeshInstance3D.new()
		smi.mesh = _slash_mesh
		smi.layers = 2
		smi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		smi.material_override = ssm
		smi.visible = false
		add_child(smi)
		_slash_pool.append({
			"node": smi,
			"mat": ssm,
			"color": Color.WHITE,
			"dir": Vector3.UP,
			"scale_base": 1.0,
			"elapsed": 0.0,
			"max_life": 0.25,
			"freeze_col": -1,
			"active": false,
		})


func _hide_all_fx_pools() -> void:
	for g in _ghost_pool:
		g["active"] = false
		var gn: MeshInstance3D = g.get("node", null) as MeshInstance3D
		if gn != null and is_instance_valid(gn):
			gn.visible = false
	for sl in _slash_pool:
		sl["active"] = false
		var sn: MeshInstance3D = sl.get("node", null) as MeshInstance3D
		if sn != null and is_instance_valid(sn):
			sn.visible = false
	_ghost_cursor = 0
	_slash_cursor = 0


func clear_blades() -> void:
	for b in _blades:
		var bn: Node = b.get("node", null)
		if bn != null and is_instance_valid(bn):
			bn.queue_free()
		var bl: Node = b.get("light", null)
		if bl != null and is_instance_valid(bl):
			bl.queue_free()
	_blades.clear()
	_hide_all_fx_pools()
	if _ribbon_im != null:
		_ribbon_im.clear_surfaces()
	_focus_timer = 0.0
	_qa_fx_seeded_variant = -1


func trigger_focus_target(world_aim_3d: Vector3) -> void:
	_focus_target_pos = world_aim_3d
	_focus_timer = 2.4
	_wanjian_auto_cd = 6.2
	# Trigger Grand "Vạn Kiếm Quy Tông" (13-Sword Sky-Lotus Dome -> Staggered Meteor Rain!)
	for bi in range(_blades.size()):
		var b: Dictionary = _blades[bi]
		b["mode"] = BladeMode.WANJIAN_DOME
		b["state_t"] = 0.28 + float(bi) * 0.036
		b["state_dur"] = 0.28 + float(bi) * 0.036
		b["combo_idx"] = bi % 4


func summon_one(origin: Vector3, vfx: VfxManager = null, audio: AudioManager = null) -> int:
	if _blades.size() >= MAX_BLADES:
		if vfx != null:
			vfx.spawn_burst(origin + Vector3(0.0, 1.55, 0.0), Color("#86f4ff"), 16, 6.8, true)
		if audio != null:
			audio.play_sfx("magic", 0.06, -5.0)
		return _blades.size()
	var idx: int = _blades.size()
	_spawn_blade_node(idx, origin)
	if vfx != null:
		var col: Color = PRISM_COLORS[idx % PRISM_COLORS.size()]
		vfx.spawn_burst(origin + Vector3(0.0, 1.45, 0.0), col, 9, 5.4, true)
	if audio != null:
		audio.play_sfx("magic", 0.04 + float(idx) * 0.012, -5.5)
	return _blades.size()


func summon_full_arsenal(origin: Vector3, vfx: VfxManager = null, audio: AudioManager = null, target_count: int = MAX_BLADES) -> int:
	var goal: int = clampi(target_count, 1, MAX_BLADES)
	while _blades.size() < goal:
		var idx: int = _blades.size()
		_spawn_blade_node(idx, origin)
	if vfx != null:
		vfx.spawn_shockwave_ring(Vector3(origin.x, origin.y, origin.z), 6.8, Color("#8cf4ff"), 13.5, true)
		for ci in range(0, goal, 2):
			var ang: float = float(ci) * TAU / float(maxi(1, goal))
			vfx.spawn_burst(origin + Vector3(cos(ang) * 1.5, 1.55, sin(ang) * 1.5), PRISM_COLORS[ci % PRISM_COLORS.size()], 5, 5.6, true)
	if audio != null:
		audio.play_sfx("craft", 0.06, -3.5)
	return _blades.size()


func _spawn_blade_node(idx: int, origin: Vector3) -> void:
	var hue_c: Color = PRISM_COLORS[idx % PRISM_COLORS.size()]
	var sm := ShaderMaterial.new()
	sm.shader = _blade_shader
	sm.set_shader_parameter("albedo_sheet", _alb_tex)
	sm.set_shader_parameter("normal_sheet", _nrm_tex)
	sm.set_shader_parameter("emissive_sheet", _emi_tex)
	sm.set_shader_parameter("hframes", 8.0)
	sm.set_shader_parameter("vframes", 4.0)
	sm.set_shader_parameter("col_idx", float(idx % 8))
	sm.set_shader_parameter("row_idx", 0.0)
	sm.set_shader_parameter("tint", Color(hue_c.r, hue_c.g, hue_c.b, 1.0))
	sm.set_shader_parameter("emissive_tint", Color(hue_c.r, hue_c.g, hue_c.b, 1.0))
	sm.set_shader_parameter("emissive_energy", 1.38)
	sm.set_shader_parameter("shimmer_phase", float(idx) * 0.45)
	sm.set_shader_parameter("is_ghost", 0.0)

	var mi := MeshInstance3D.new()
	mi.mesh = _blade_mesh
	mi.layers = 2
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mi.material_override = sm
	# Blooming lotus fountain launch origin right around summoner's raised sword!
	var launch_a: float = float(idx) * TAU / float(MAX_BLADES)
	var spawn_p: Vector3 = origin + Vector3(cos(launch_a) * 0.85, 1.15 + float(idx) * 0.08, sin(launch_a) * 0.85)
	mi.position = spawn_p
	add_child(mi)

	# Keep dynamic OmniLight3D count lean (every 4th blade carries a Layer-1 rainbow floor bounce light)
	var bl_light: OmniLight3D = null
	if idx % 4 == 0:
		bl_light = OmniLight3D.new()
		bl_light.light_color = hue_c
		bl_light.light_energy = 1.08
		bl_light.omni_range = 4.6
		bl_light.light_cull_mask = 1
		bl_light.shadow_enabled = false
		bl_light.position = spawn_p
		add_child(bl_light)

	var init_trail: Array[Vector3] = []
	for ti in range(TRAIL_SEGMENTS):
		init_trail.append(spawn_p - Vector3(0.0, float(ti) * 0.07, 0.0))

	_blades.append({
		"idx": idx,
		"node": mi,
		"mat": sm,
		"light": bl_light,
		"color": hue_c,
		"pos": spawn_p,
		"vel": Vector3(cos(launch_a) * 5.2, 6.4, sin(launch_a) * 5.2),
		"dir": Vector3.UP,
		"mode": BladeMode.WING_FORMATION,
		"state_t": 0.14 + float(idx) * 0.055,
		"state_dur": 0.40,
		"combo_idx": idx % 4,
		"hit_cd": 0.0,
		"ghost_cd": 0.0,
		"slash_done": false,
		"spin_ang": float(idx) * 0.85,
		"strike_origin": spawn_p,
		"strike_target": spawn_p + Vector3.FORWARD,
		"plane_axis": Vector3.UP,
		"trail_pts": init_trail,
		"ribbon_w": 0.22,
		"ribbon_a": 0.86,
		"frame_row": 0,
		"frame_col": idx % 8,
	})


func _spawn_afterimage(pos: Vector3, dir3: Vector3, frame_row: int, frame_col: int, col: Color, cam: Camera3D, roll_override: float = NAN, init_alpha: float = 0.74, life_sec: float = 0.28) -> void:
	_ensure_fx_pools()
	var g: Dictionary = _ghost_pool[_ghost_cursor]
	_ghost_cursor = (_ghost_cursor + 1) % GHOST_POOL_SIZE
	var mi: MeshInstance3D = g["node"] as MeshInstance3D
	var sm: ShaderMaterial = g["mat"] as ShaderMaterial
	if mi == null or not is_instance_valid(mi):
		return
	sm.set_shader_parameter("col_idx", float(posmod(frame_col, 8)))
	sm.set_shader_parameter("row_idx", float(clampi(frame_row, 0, 3)))
	sm.set_shader_parameter("tint", Color(col.r, col.g, col.b, init_alpha))
	sm.set_shader_parameter("emissive_tint", Color(col.r, col.g, col.b, 1.0))
	sm.set_shader_parameter("emissive_energy", 1.24)
	mi.position = pos
	mi.scale = Vector3.ONE
	mi.visible = true
	_orient_quad_to_3d_dir(mi, pos, dir3, cam, roll_override)
	g["color"] = col
	g["init_alpha"] = init_alpha
	g["life"] = life_sec
	g["max_life"] = life_sec
	g["active"] = true


func _spawn_slash_arc(pos: Vector3, slash_dir: Vector3, col: Color, cam: Camera3D, scale_mult: float = 1.0, initial_col: int = 0, freeze_frame: bool = false) -> void:
	if _slash_alb_tex == null:
		return
	_ensure_fx_pools()
	var sl: Dictionary = _slash_pool[_slash_cursor]
	_slash_cursor = (_slash_cursor + 1) % SLASH_POOL_SIZE
	var mi: MeshInstance3D = sl["node"] as MeshInstance3D
	var sm: ShaderMaterial = sl["mat"] as ShaderMaterial
	if mi == null or not is_instance_valid(mi):
		return
	sm.set_shader_parameter("col_idx", float(clampi(initial_col, 0, 7)))
	sm.set_shader_parameter("tint", Color(col.r, col.g, col.b, 1.0))
	sm.set_shader_parameter("emissive_tint", Color(col.r, col.g, col.b, 1.0))
	mi.position = pos
	mi.scale = Vector3.ONE * scale_mult
	mi.visible = true
	_orient_quad_to_3d_dir(mi, pos, slash_dir, cam)
	sl["color"] = col
	sl["dir"] = slash_dir
	sl["scale_base"] = scale_mult
	sl["elapsed"] = float(initial_col) / 8.0 * 0.25
	sl["max_life"] = 0.25
	sl["freeze_col"] = initial_col if freeze_frame else -1
	sl["active"] = true


func _orient_quad_to_3d_dir(mi: MeshInstance3D, pos: Vector3, dir3: Vector3, cam: Camera3D, roll_override: float = NAN) -> void:
	if cam == null:
		return
	var to_cam: Vector3 = cam.global_position - pos
	if to_cam.length_squared() < 0.0001:
		return
	mi.look_at(cam.global_position, Vector3.UP)
	mi.rotate_object_local(Vector3.UP, PI)
	if not is_nan(roll_override):
		mi.rotate_object_local(Vector3.FORWARD, roll_override)
		return
	var d_n: Vector3 = dir3.normalized() if dir3.length_squared() > 0.0001 else Vector3.UP
	var cam_r: Vector3 = cam.global_transform.basis.x
	var cam_u: Vector3 = cam.global_transform.basis.y
	var px: float = d_n.dot(cam_r)
	var py: float = d_n.dot(cam_u)
	if px * px + py * py > 0.0001:
		# Quad +Y is the celestial Jian tip; rotate around local +Z so tip aligns cleanly with 3D velocity!
		var roll_z: float = -atan2(px, py)
		mi.rotate_object_local(Vector3.FORWARD, roll_z)


func _advance_blade_trail(pts: Array[Vector3], anchor: Vector3, wind_vel: Vector3, delta: float, seg_max_dist: float) -> void:
	if pts.is_empty():
		for _i in range(TRAIL_SEGMENTS):
			pts.append(anchor)
		return
	# Shift history when anchor moves enough OR on every tick with Wuxia silk-wind drift so ribbons ALWAYS flutter!
	var step_dist: float = pts[0].distance_to(anchor)
	if step_dist > 0.11:
		for i in range(pts.size() - 1, 0, -1):
			pts[i] = pts[i - 1]
		pts[0] = anchor
	else:
		pts[0] = pts[0].lerp(anchor, minf(1.0, delta * 26.0))
	for i in range(1, pts.size()):
		var u: float = float(i) / float(pts.size() - 1)
		pts[i] += wind_vel * (delta * (0.35 + u * 0.95))
		var diff: Vector3 = pts[i] - pts[i - 1]
		var d: float = diff.length()
		if d > seg_max_dist:
			pts[i] = pts[i - 1] + diff * (seg_max_dist / d)


func _rebuild_silk_ribbons(cam: Camera3D) -> void:
	if _ribbon_im == null:
		return
	_ribbon_im.clear_surfaces()
	if _blades.is_empty() or cam == null:
		return
	var cam_pos: Vector3 = cam.global_position
	var has_any: bool = false
	for b in _blades:
		var pts: Array[Vector3] = b["trail_pts"]
		if pts.size() >= 2:
			has_any = true
			break
	if not has_any:
		return

	_ribbon_im.surface_begin(Mesh.PRIMITIVE_TRIANGLES)
	for bi in range(_blades.size()):
		var b: Dictionary = _blades[bi]
		var pts: Array[Vector3] = b["trail_pts"]
		var n: int = pts.size()
		if n < 2:
			continue
		var col: Color = b["color"]
		var base_w: float = float(b.get("ribbon_w", 0.22))
		var base_a: float = float(b.get("ribbon_a", 0.86))
		var left_v: Array[Vector3] = []
		var right_v: Array[Vector3] = []
		var u_vals: PackedFloat32Array = PackedFloat32Array()
		left_v.resize(n)
		right_v.resize(n)
		u_vals.resize(n)

		for i in range(n):
			var u: float = float(i) / float(n - 1)
			u_vals[i] = u
			var p_i: Vector3 = pts[i]
			var tan3: Vector3
			if i == 0:
				tan3 = pts[0] - pts[1]
			elif i == n - 1:
				tan3 = pts[n - 2] - pts[n - 1]
			else:
				tan3 = pts[i - 1] - pts[i + 1]
			if tan3.length_squared() < 0.00001:
				tan3 = Vector3.UP
			else:
				tan3 = tan3.normalized()
			var to_c: Vector3 = (cam_pos - p_i).normalized()
			var side: Vector3 = tan3.cross(to_c)
			if side.length_squared() < 0.0001:
				side = Vector3.RIGHT
			else:
				side = side.normalized()
			# Sinusoidal Wuxia silk-flutter wave perpendicular to ribbon path!
			var wave_off: Vector3 = side * (sin(u * 11.5 - _time_acc * 12.5 + float(bi) * 1.35) * (0.025 + u * 0.13))
			var hw: float = lerpf(base_w, base_w * 0.34, u) * (0.86 + 0.24 * sin(u * PI))
			left_v[i] = p_i + wave_off - side * hw
			right_v[i] = p_i + wave_off + side * hw

		for i in range(n - 1):
			var u0: float = u_vals[i]
			var u1: float = u_vals[i + 1]
			var c0 := Color(col.r, col.g, col.b, base_a * (1.0 - u0 * 0.22))
			var c1 := Color(col.r, col.g, col.b, base_a * (1.0 - u1 * 0.22))
			# Tri 1
			_ribbon_im.surface_set_color(c0)
			_ribbon_im.surface_set_uv(Vector2(u0, 0.0))
			_ribbon_im.surface_add_vertex(left_v[i])
			_ribbon_im.surface_set_color(c0)
			_ribbon_im.surface_set_uv(Vector2(u0, 1.0))
			_ribbon_im.surface_add_vertex(right_v[i])
			_ribbon_im.surface_set_color(c1)
			_ribbon_im.surface_set_uv(Vector2(u1, 1.0))
			_ribbon_im.surface_add_vertex(right_v[i + 1])
			# Tri 2
			_ribbon_im.surface_set_color(c0)
			_ribbon_im.surface_set_uv(Vector2(u0, 0.0))
			_ribbon_im.surface_add_vertex(left_v[i])
			_ribbon_im.surface_set_color(c1)
			_ribbon_im.surface_set_uv(Vector2(u1, 1.0))
			_ribbon_im.surface_add_vertex(right_v[i + 1])
			_ribbon_im.surface_set_color(c1)
			_ribbon_im.surface_set_uv(Vector2(u1, 0.0))
			_ribbon_im.surface_add_vertex(left_v[i + 1])
	_ribbon_im.surface_end()


func step_blades(
	delta: float,
	owner_pos: Vector3,
	owner_yaw: float,
	dmg_mult_total: float,
	enemies: Array[EnemyActor],
	boss: BossBase,
	cam: Camera3D,
	vfx: VfxManager,
	audio: AudioManager,
	passive_showcase: bool = false,
	owner_vel: Vector3 = Vector3.ZERO
) -> Array[Dictionary]:
	_time_acc += delta
	_focus_timer = maxf(0.0, _focus_timer - delta)
	var hits: Array[Dictionary] = []

	# 1. Tick & smoothly Bayer-dither fade pooled Kiếm Ảnh afterimages (zero runtime allocations!)
	for g in _ghost_pool:
		if not bool(g["active"]):
			continue
		var gl: float = float(g["life"]) - delta
		g["life"] = gl
		var gn: MeshInstance3D = g.get("node", null) as MeshInstance3D
		if (not passive_showcase and gl <= 0.0) or gn == null or not is_instance_valid(gn):
			g["active"] = false
			if gn != null and is_instance_valid(gn):
				gn.visible = false
		else:
			var r_g: float = clampf(gl / maxf(0.05, float(g["max_life"])), 0.12 if passive_showcase else 0.0, 1.0)
			var c_g: Color = g["color"]
			var gm: ShaderMaterial = g["mat"] as ShaderMaterial
			gm.set_shader_parameter("tint", Color(c_g.r, c_g.g, c_g.b, float(g.get("init_alpha", 0.72)) * r_g))
			gm.set_shader_parameter("emissive_energy", 1.24 * r_g)
			var sc_g: float = 0.84 + 0.16 * r_g
			gn.scale = Vector3(sc_g, sc_g, sc_g)

	# 2. Tick pooled 8-frame Wuxia Cross-Moon Impact Slashes (vfx_terraprisma_slash)
	for sl in _slash_pool:
		if not bool(sl["active"]):
			continue
		var sn: MeshInstance3D = sl.get("node", null) as MeshInstance3D
		var fz_col: int = int(sl.get("freeze_col", -1))
		if sn == null or not is_instance_valid(sn):
			sl["active"] = false
		elif fz_col >= 0 and passive_showcase:
			_orient_quad_to_3d_dir(sn, sn.position, sl["dir"], cam)
			(sl["mat"] as ShaderMaterial).set_shader_parameter("col_idx", float(fz_col))
		else:
			var el_s: float = float(sl["elapsed"]) + delta
			sl["elapsed"] = el_s
			var ml_s: float = float(sl["max_life"])
			if el_s >= ml_s:
				sl["active"] = false
				sn.visible = false
			else:
				var u_s: float = clampf(el_s / ml_s, 0.0, 0.999)
				var s_col: int = clampi(int(floor(u_s * 8.0)), 0, 7)
				(sl["mat"] as ShaderMaterial).set_shader_parameter("col_idx", float(s_col))
				var sc_s: float = float(sl["scale_base"]) * (0.86 + 0.28 * sin(u_s * PI))
				sn.scale = Vector3(sc_s, sc_s, sc_s)
				_orient_quad_to_3d_dir(sn, sn.position, sl["dir"], cam)

	if _blades.is_empty():
		if _ribbon_im != null:
			_ribbon_im.clear_surfaces()
		return hits

	# 3. Build unified 3D elevated combat target list (Boss / Multi-Part Boss + living Enemies within AGGRO_RANGE_3D)
	var targets: Array[Dictionary] = []
	var has_boss_tgt: bool = false
	if boss != null and is_instance_valid(boss) and not boss.is_defeated and boss.hp > 0:
		if boss.has_method("has_multi_parts") and bool(boss.call("has_multi_parts")):
			var bparts_raw: Variant = boss.call("get_targetable_parts")
			if bparts_raw is Array:
				var bparts: Array = bparts_raw as Array
				for bp_v in bparts:
					if not (bp_v is Dictionary):
						continue
					var bp: Dictionary = bp_v as Dictionary
					if bool(bp.get("destroyed", false)) or bool(bp.get("sealed", false)):
						continue
					var part_c: Vector3 = bp.get("center", boss.get_combat_center_3d())
					if part_c.distance_to(owner_pos) <= AGGRO_RANGE_3D + 14.0:
						has_boss_tgt = true
						targets.append({
							"type": "boss",
							"idx": -1,
							"part_id": String(bp.get("part_id", "")),
							"center": part_c,
							"radius": float(bp.get("radius", boss.hit_radius)),
							"half_h": float(bp.get("half_h", boss.get_combat_half_height())),
						})
		else:
			var bc: Vector3 = boss.get_combat_center_3d()
			if bc.distance_to(owner_pos) <= AGGRO_RANGE_3D + 5.5:
				has_boss_tgt = true
				targets.append({
					"type": "boss",
					"idx": -1,
					"part_id": "",
					"center": bc,
					"radius": boss.hit_radius,
					"half_h": boss.get_combat_half_height(),
				})
	for ei in range(enemies.size()):
		var e: EnemyActor = enemies[ei]
		if not is_instance_valid(e) or e.hp <= 0:
			continue
		var ec: Vector3 = e.get_combat_center_3d()
		if ec.distance_to(owner_pos) <= AGGRO_RANGE_3D:
			targets.append({
				"type": "enemy",
				"idx": ei,
				"center": ec,
				"radius": e.radius,
				"half_h": e.get_combat_half_height(),
			})

	# Periodic automatic "Vạn Kiếm Quy Tông" climax during Boss fights when >= 9 blades are active!
	if not passive_showcase and has_boss_tgt and _blades.size() >= 9:
		_wanjian_auto_cd -= delta
		if _wanjian_auto_cd <= 0.0:
			_wanjian_auto_cd = 6.2
			trigger_focus_target(targets[0]["center"])
			if audio != null:
				audio.play_sfx("craft", 0.10, -5.0)

	var back_dir := Vector3(-sin(owner_yaw), 0.0, -cos(owner_yaw))
	var right_dir := Vector3(cos(owner_yaw), 0.0, -sin(owner_yaw))
	var fwd_dir := -back_dir
	var owner_spd: float = Vector2(owner_vel.x, owner_vel.z).length()
	var dmg_per_hit: int = maxi(12, int(round(float(BASE_DAMAGE) * dmg_mult_total)))
	var n_total: int = _blades.size()
	var twin_dragon_start: int = (n_total - 2) if n_total >= 5 else n_total
	var halo_count: int = maxi(1, twin_dragon_start)

	if passive_showcase and not targets.is_empty():
		_step_passive_wuxia_showcase(owner_pos, back_dir, right_dir, targets[0], cam)
		_rebuild_silk_ribbons(cam)
		return hits

	_qa_fx_seeded_variant = -1

	for bi in range(n_total):
		var b: Dictionary = _blades[bi]
		var mi: MeshInstance3D = b["node"] as MeshInstance3D
		var sm: ShaderMaterial = b["mat"] as ShaderMaterial
		var bl_l: OmniLight3D = b["light"] as OmniLight3D
		if mi == null or not is_instance_valid(mi):
			continue

		var pos: Vector3 = b["pos"]
		var vel: Vector3 = b["vel"]
		var dir3: Vector3 = b["dir"]
		var col: Color = b["color"]
		var mode: int = int(b["mode"])
		var st_t: float = float(b["state_t"]) - delta
		var st_dur: float = maxf(0.10, float(b["state_dur"]))
		var hit_cd: float = maxf(0.0, float(b["hit_cd"]) - delta)
		var ghost_cd: float = maxf(0.0, float(b["ghost_cd"]) - delta)
		var spin_ang: float = float(b["spin_ang"])
		var frame_row: int = 0
		var frame_col: int = int(floor(_time_acc * 14.0 + float(bi) * 1.15)) % 8
		var roll_override: float = NAN
		var rib_w: float = 0.21
		var rib_a: float = 0.84
		var trail_seg_lim: float = 0.36
		var wind_v: Vector3 = back_dir * 2.4 + Vector3(0.0, 0.55, 0.0) + right_dir * sin(_time_acc * 7.5 + float(bi) * 1.1) * 1.05

		var has_tgt: bool = not targets.is_empty()
		var tgt: Dictionary = {}
		if has_tgt:
			if targets.size() == 1:
				tgt = targets[0]
			elif String(targets[0].get("part_id", "")) != "":
				var boss_part_cnt: int = 0
				for t_chk in targets:
					if String(t_chk.get("type", "")) == "boss":
						boss_part_cnt += 1
					else:
						break
				if boss_part_cnt > 0 and (boss_part_cnt == targets.size() or (bi % 4 != 3)):
					tgt = targets[bi % boss_part_cnt]
				else:
					tgt = targets[bi % targets.size()]
			elif String(targets[0]["type"]) == "boss" and (bi % 3 != 2):
				tgt = targets[0]
			else:
				tgt = targets[bi % targets.size()]

		if not has_tgt:
			mode = BladeMode.WING_FORMATION
			frame_row = 0
			frame_col = int(floor(_time_acc * 14.0 + float(bi) * 1.25)) % 8
			var goal_p: Vector3
			var goal_d: Vector3
			if bi >= twin_dragon_start:
				# "Song Long Hộ Chủ": Twin spirit swords gliding in counter-tilted 3D Figure-8 Lissajous orbits!
				var dr_sign: float = 1.0 if (bi == twin_dragon_start) else -1.0
				var lt: float = _time_acc * 2.25 + (0.0 if dr_sign > 0.0 else PI)
				var lx: float = sin(lt) * 1.95 * dr_sign
				var lz: float = sin(lt * 2.0) * 1.15
				var ly: float = 1.52 + cos(lt) * 0.58 * dr_sign
				goal_p = owner_pos + right_dir * lx + fwd_dir * lz + Vector3(0.0, ly, 0.0)
				var dlx: float = cos(lt) * 1.95 * dr_sign
				var dlz: float = cos(lt * 2.0) * 2.30
				var dly: float = -sin(lt) * 0.58 * dr_sign
				goal_d = (right_dir * dlx + fwd_dir * dlz + Vector3(0.0, dly, 0.0)).normalized()
				rib_w = 0.22
				rib_a = 0.88
				trail_seg_lim = 0.30
			else:
				# Wide Regal 180-deg Peacock / Lotus Sword-Halo ("Thiên Vũ Kiếm Dực") + Dynamic Wind-Escort Banking!
				var slot_u: float = 0.5 if halo_count <= 1 else float(bi) / float(halo_count - 1)
				var fan_ang: float = lerpf(-1.42, 1.42, slot_u)
				var arch_k: float = cos(fan_ang * 0.72)
				var breath: float = sin(_time_acc * 3.4 - absf(slot_u - 0.5) * 3.8) * 0.14
				var run_sweep: float = clampf(owner_spd / 7.5, 0.0, 1.0)
				var halo_r: float = 1.48 + (1.0 - arch_k) * 0.62 + run_sweep * 0.42
				var halo_y: float = 1.18 + arch_k * 1.44 + breath - run_sweep * 0.18
				var halo_back: float = 0.96 + absf(sin(fan_ang)) * 0.48 + run_sweep * 0.75
				goal_p = owner_pos + back_dir * halo_back + right_dir * (sin(fan_ang) * halo_r) + Vector3(0.0, halo_y, 0.0)
				var bank_dir: Vector3 = (owner_vel.normalized() * 0.42) if run_sweep > 0.18 else Vector3.ZERO
				goal_d = (Vector3.UP * (0.85 + arch_k * 0.45) + right_dir * (sin(fan_ang) * 0.82) + back_dir * (0.18 + run_sweep * 0.45) + bank_dir).normalized()
				rib_w = 0.17 + run_sweep * 0.05
				rib_a = 0.76 + run_sweep * 0.12
				trail_seg_lim = 0.24 + run_sweep * 0.14

			# Smooth 3D spring-damper inertia so swords glide like buoyant silk-winged spirit blades!
			var to_goal: Vector3 = goal_p - pos
			vel = vel.lerp(to_goal * 10.5, minf(1.0, delta * 9.5))
			pos += vel * delta
			dir3 = dir3.lerp(goal_d, minf(1.0, delta * 10.0)).normalized()
			if to_goal.length() > 2.2 and ghost_cd <= 0.0:
				ghost_cd = 0.055
				_spawn_afterimage(pos, dir3, 0, frame_col, col, cam, NAN, 0.56, 0.24)
		else:
			var t_center: Vector3 = tgt["center"]
			var t_rad: float = float(tgt["radius"])
			var t_hh: float = float(tgt["half_h"])
			var combo_i: int = int(b["combo_idx"])
			rib_w = 0.21
			rib_a = 0.86
			trail_seg_lim = 0.42

			if mode == BladeMode.WING_FORMATION:
				_begin_next_wuxia_technique(b, bi, pos, t_center, t_rad, t_hh)
				mode = int(b["mode"])
				st_t = float(b["state_t"])
				st_dur = float(b["state_dur"])
			elif mode == BladeMode.WANJIAN_DOME:
				# "Vạn Kiếm Quy Tông" Stage 1: Ascend into a 13-Point Celestial Lotus Crown high above Boss & aim tips inward!
				var dome_a: float = float(bi) * TAU / float(maxi(1, n_total)) + _time_acc * 0.65
				var dome_r: float = maxf(3.3, t_rad + 2.05)
				var dome_y: float = t_center.y + 2.65 + sin(float(bi) * 1.3 + _time_acc * 4.0) * 0.40
				var dome_p := Vector3(t_center.x + cos(dome_a) * dome_r, dome_y, t_center.z + sin(dome_a) * dome_r)
				pos = pos.lerp(dome_p, minf(1.0, delta * 13.0))
				dir3 = (t_center - pos).normalized()
				frame_row = 0
				frame_col = int(floor(_time_acc * 18.0 + float(bi))) % 8
				wind_v = Vector3(0.0, 2.8, 0.0) + (pos - t_center).normalized() * 1.4
				if st_t <= 0.0:
					mode = BladeMode.WANJIAN_DIVE
					st_t = 0.28
					st_dur = 0.28
					b["strike_origin"] = pos
					var dive_d: Vector3 = (t_center - pos).normalized()
					b["strike_target"] = t_center + dive_d * (t_rad + 3.0)
					vel = dive_d * 38.0
					b["slash_done"] = false
			elif mode == BladeMode.WANJIAN_DIVE:
				# "Vạn Kiếm Quy Tông" Stage 2: Staggered 38 m/s Rainbow Meteor Cascade piercing through target heart!
				var d_vec: Vector3 = b["strike_target"] - pos
				if d_vec.length_squared() > 0.04:
					vel = d_vec.normalized() * 38.0
				pos += vel * delta
				dir3 = vel.normalized()
				frame_row = 1
				frame_col = int(floor(_time_acc * 22.0 + float(bi))) % 8
				rib_w = 0.23
				rib_a = 0.90
				if ghost_cd <= 0.0:
					ghost_cd = 0.022
					_spawn_afterimage(pos, dir3, 1, frame_col, col, cam, NAN, 0.74, 0.28)
				if not bool(b["slash_done"]) and pos.distance_to(t_center) <= t_rad + 1.4:
					b["slash_done"] = true
					_spawn_slash_arc(t_center + (pos - t_center) * 0.35, dir3, col, cam, 1.12)
				if st_t <= 0.0 or pos.distance_to(b["strike_target"]) < 0.85:
					_begin_next_wuxia_technique(b, bi, pos, t_center, t_rad, t_hh)
					mode = int(b["mode"])
					st_t = float(b["state_t"])
					st_dur = float(b["state_dur"])
			elif mode == BladeMode.DRAGON_SLALOM:
				# Technique 1: "Du Long Xuyên Hoa" — Graceful 3D Sinusoidal S-Curve Slalom weaving through target altitude!
				var u_sl: float = clampf(1.0 - (st_t / st_dur), 0.0, 1.0)
				var s_orig: Vector3 = b["strike_origin"]
				var s_end: Vector3 = b["strike_target"]
				var lat_ax: Vector3 = b["plane_axis"]
				var curve_p: Vector3 = s_orig.lerp(s_end, u_sl) + lat_ax * (sin(u_sl * TAU * 1.15) * 2.15) + Vector3.UP * (sin(u_sl * PI * 2.0) * 1.10)
				curve_p.y = maxf(0.70, curve_p.y)
				var step_v: Vector3 = (curve_p - pos) / maxf(0.008, delta)
				pos = pos.lerp(curve_p, minf(1.0, delta * 19.0))
				if step_v.length_squared() > 0.04:
					dir3 = dir3.lerp(step_v.normalized(), minf(1.0, delta * 18.0)).normalized()
				frame_row = 1
				frame_col = int(floor(_time_acc * 18.0 + float(bi))) % 8
				if ghost_cd <= 0.0:
					ghost_cd = 0.036
					_spawn_afterimage(pos, dir3, 1, frame_col, col, cam, NAN, 0.64, 0.25)
				if st_t <= 0.0:
					b["combo_idx"] = (combo_i + 1) % 4
					_begin_next_wuxia_technique(b, bi, pos, t_center, t_rad, t_hh)
					mode = int(b["mode"])
					st_t = float(b["state_t"])
					st_dur = float(b["state_dur"])
			elif mode == BladeMode.METEOR_COIL:
				# Technique 2a: Radial sword-hum pullback pointing straight at target's 3D heart
				var orb_a: float = float(bi) * 1.25 + _time_acc * 1.6
				var elev_off: float = sin(float(bi) * 1.7 + _time_acc * 2.0) * 1.65 + 0.65
				var coil_r: float = maxf(3.3, t_rad + 2.35)
				var coil_p: Vector3 = t_center + Vector3(cos(orb_a) * coil_r, elev_off, sin(orb_a) * coil_r)
				coil_p.y = maxf(0.85, coil_p.y)
				pos = pos.lerp(coil_p, minf(1.0, delta * 13.0))
				dir3 = (t_center - pos).normalized()
				frame_row = 0
				frame_col = int(floor(_time_acc * 18.0 + float(bi))) % 8
				if st_t <= 0.0:
					mode = BladeMode.METEOR_THRUST
					st_t = 0.24
					st_dur = 0.24
					b["strike_origin"] = pos
					var thrust_d: Vector3 = (t_center - pos).normalized()
					b["strike_target"] = t_center + thrust_d * (t_rad + 2.8)
					vel = thrust_d * 35.0
					b["slash_done"] = false
			elif mode == BladeMode.METEOR_THRUST:
				# Technique 2b: "Lưu Quang Phá Không" — 35 m/s piercing thrust + 6-ghost Bayer Kiếm Ảnh corridor!
				var dash_d: Vector3 = b["strike_target"] - pos
				if dash_d.length_squared() > 0.04:
					vel = dash_d.normalized() * 35.0
				pos += vel * delta
				dir3 = vel.normalized()
				frame_row = 1
				frame_col = int(floor(_time_acc * 20.0 + float(bi))) % 8
				rib_w = 0.27
				if ghost_cd <= 0.0:
					ghost_cd = 0.024
					_spawn_afterimage(pos, dir3, 1, frame_col, col, cam, NAN, 0.72, 0.26)
				if not bool(b["slash_done"]) and pos.distance_to(t_center) <= t_rad + 1.3:
					b["slash_done"] = true
					_spawn_slash_arc(t_center, dir3, col, cam, 1.05)
				if st_t <= 0.0 or pos.distance_to(b["strike_target"]) < 0.75:
					b["combo_idx"] = (combo_i + 1) % 4
					_begin_next_wuxia_technique(b, bi, pos, t_center, t_rad, t_hh)
					mode = int(b["mode"])
					st_t = float(b["state_t"])
					st_dur = float(b["state_dur"])
			elif mode == BladeMode.CRESCENT_SWEEP:
				# Technique 3: "Trảm Nguyệt Kiếm Vũ" — 225-deg inclined 3D orbital moon-cleave playing Row 3 cols 0..7!
				var u_sw: float = clampf(1.0 - (st_t / st_dur), 0.0, 1.0)
				var tilt_n: Vector3 = b["plane_axis"]
				var ref_u: Vector3 = tilt_n.cross(Vector3.UP)
				if ref_u.length_squared() < 0.01:
					ref_u = Vector3.RIGHT
				else:
					ref_u = ref_u.normalized()
				var ref_v: Vector3 = tilt_n.cross(ref_u).normalized()
				var sw_a: float = float(bi) * 1.45 + u_sw * deg_to_rad(225.0)
				var sw_r: float = t_rad + 1.65
				var arc_p: Vector3 = t_center + (ref_u * cos(sw_a) + ref_v * sin(sw_a)) * sw_r
				arc_p.y = maxf(0.75, arc_p.y)
				var mv_d: Vector3 = arc_p - pos
				pos = pos.lerp(arc_p, minf(1.0, delta * 20.0))
				if mv_d.length_squared() > 0.001:
					dir3 = mv_d.normalized()
				frame_row = 3
				frame_col = clampi(int(floor(u_sw * 8.0)), 0, 7)
				if ghost_cd <= 0.0:
					ghost_cd = 0.035
					_spawn_afterimage(pos, dir3, 3, frame_col, col, cam, NAN, 0.66, 0.25)
				if not bool(b["slash_done"]) and u_sw >= 0.42:
					b["slash_done"] = true
					_spawn_slash_arc(t_center + (pos - t_center) * 0.45, dir3, col, cam, 1.18)
				if st_t <= 0.0:
					b["combo_idx"] = (combo_i + 1) % 4
					_begin_next_wuxia_technique(b, bi, pos, t_center, t_rad, t_hh)
					mode = int(b["mode"])
					st_t = float(b["state_t"])
					st_dur = float(b["state_dur"])
			elif mode == BladeMode.LOTUS_WHEEL:
				# Technique 4: "Liên Hoa Kiếm Luân" — Inclined gyroscopic Yin-Yang crescent vortex around target altitude!
				spin_ang += delta * 18.0
				var orb_r: float = maxf(1.35, t_rad + 0.72)
				var tilt_y: float = sin(spin_ang * 0.38 + float(bi) * 1.1) * (t_hh * 0.72)
				var desired_sp: Vector3 = t_center + Vector3(cos(spin_ang * 0.42 + float(bi) * 1.2) * orb_r, tilt_y, sin(spin_ang * 0.42 + float(bi) * 1.2) * orb_r)
				desired_sp.y = maxf(0.80, desired_sp.y)
				pos = pos.lerp(desired_sp, minf(1.0, delta * 16.0))
				dir3 = Vector3.UP
				frame_row = 2
				frame_col = int(floor(_time_acc * 20.0 + float(bi))) % 8
				roll_override = spin_ang * 0.35
				if ghost_cd <= 0.0:
					ghost_cd = 0.048
					_spawn_afterimage(pos, dir3, 2, frame_col, col, cam, roll_override - 0.3, 0.58, 0.22)
				if st_t <= 0.0:
					b["combo_idx"] = (combo_i + 1) % 4
					_begin_next_wuxia_technique(b, bi, pos, t_center, t_rad, t_hh)
					mode = int(b["mode"])
					st_t = float(b["state_t"])
					st_dur = float(b["state_dur"])

			# True 3D Ellipsoid-Cylinder Hit Check (supports arbitrary airborne Boss/Enemy height!)
			if hit_cd <= 0.0 and mode != BladeMode.METEOR_COIL and mode != BladeMode.WANJIAN_DOME:
				var d_xz: float = Vector2(pos.x - t_center.x, pos.z - t_center.z).length()
				var d_y: float = absf(pos.y - t_center.y)
				if d_xz <= t_rad + 1.25 and d_y <= t_hh + 1.15:
					hit_cd = 0.24
					var hit_p: Vector3 = pos.lerp(t_center, 0.42)
					hits.append({
						"target_type": String(tgt["type"]),
						"enemy_idx": int(tgt["idx"]),
						"part_id": String(tgt.get("part_id", "")),
						"damage": dmg_per_hit,
						"hit_pos": hit_p,
						"knock": dir3 * 5.2,
						"color": col,
					})
					_spawn_slash_arc(hit_p, dir3, col, cam, 0.98)
					if audio != null and bi % 4 == 0:
						audio.play_sfx("swing", 0.22, -12.0)

		# Advance blade's 3D Silk Ribbon Trail!
		var anchor_p: Vector3 = pos - dir3.normalized() * 0.28
		_advance_blade_trail(b["trail_pts"], anchor_p, wind_v, delta, trail_seg_lim)

		mi.position = pos
		sm.set_shader_parameter("row_idx", float(frame_row))
		sm.set_shader_parameter("col_idx", float(frame_col))
		sm.set_shader_parameter("shimmer_phase", _time_acc + float(bi) * 0.48)
		_orient_quad_to_3d_dir(mi, pos, dir3, cam, roll_override)
		if bl_l != null and is_instance_valid(bl_l):
			bl_l.position = pos

		b["pos"] = pos
		b["vel"] = vel
		b["dir"] = dir3
		b["mode"] = mode
		b["state_t"] = st_t
		b["state_dur"] = st_dur
		b["hit_cd"] = hit_cd
		b["ghost_cd"] = ghost_cd
		b["spin_ang"] = spin_ang
		b["ribbon_w"] = rib_w
		b["ribbon_a"] = rib_a
		b["frame_row"] = frame_row
		b["frame_col"] = frame_col

	_rebuild_silk_ribbons(cam)
	return hits


func _begin_next_wuxia_technique(b: Dictionary, bi: int, cur_pos: Vector3, t_center: Vector3, t_rad: float, _t_hh: float) -> void:
	var c_i: int = int(b["combo_idx"]) % 4
	b["slash_done"] = false
	if c_i == 0:
		# 1) DRAGON_SLALOM ("Du Long Xuyên Hoa")
		b["mode"] = BladeMode.DRAGON_SLALOM
		b["state_t"] = 0.46
		b["state_dur"] = 0.46
		b["strike_origin"] = cur_pos
		var fwd_s: Vector3 = (t_center - cur_pos).normalized()
		b["strike_target"] = t_center + fwd_s * (t_rad + 3.2) + Vector3(0.0, randf_range(-0.6, 1.2), 0.0)
		var lat: Vector3 = fwd_s.cross(Vector3.UP)
		b["plane_axis"] = lat.normalized() if lat.length_squared() > 0.01 else Vector3.RIGHT
	elif c_i == 1:
		# 2) METEOR_COIL -> METEOR_THRUST ("Lưu Quang Phá Không")
		b["mode"] = BladeMode.METEOR_COIL
		b["state_t"] = 0.14 + float(bi % 4) * 0.028
		b["state_dur"] = 0.18
	elif c_i == 2:
		# 3) CRESCENT_SWEEP ("Trảm Nguyệt Kiếm Vũ")
		b["mode"] = BladeMode.CRESCENT_SWEEP
		b["state_t"] = 0.38
		b["state_dur"] = 0.38
		var tilt_deg: float = 38.0 if (bi % 3 == 0) else (-38.0 if (bi % 3 == 1) else 72.0)
		var yaw_a: float = float(bi) * 1.15
		b["plane_axis"] = Vector3(sin(deg_to_rad(tilt_deg)) * cos(yaw_a), cos(deg_to_rad(tilt_deg)), sin(deg_to_rad(tilt_deg)) * sin(yaw_a)).normalized()
	else:
		# 4) LOTUS_WHEEL ("Liên Hoa Kiếm Luân")
		b["mode"] = BladeMode.LOTUS_WHEEL
		b["state_t"] = 0.46
		b["state_dur"] = 0.46


func _step_passive_wuxia_showcase(owner_pos: Vector3, back_dir: Vector3, right_dir: Vector3, tgt: Dictionary, cam: Camera3D) -> void:
	# Museum-grade deterministic showcase seeding exact analytical 3D Wuxia silk curves, Kiếm Ảnh & Cross-Moon Slashes!
	var tc: Vector3 = tgt["center"]
	var seed_fx: bool = (_qa_fx_seeded_variant != qa_pose_variant)
	if seed_fx:
		_qa_fx_seeded_variant = qa_pose_variant
		_hide_all_fx_pools()

	var n_total: int = _blades.size()
	# Interleaved slot maps so both the Peacock Halo and Active Combat showcase all 13 rainbow hues (crimson -> gold -> emerald -> cyan -> magenta)!
	var halo_slots_v0: Array[int] = [0, 3, 6, 9, 11]
	var escort_slots_v1: Array[int] = [0, 2, 5, 10]
	for bi in range(n_total):
		var b: Dictionary = _blades[bi]
		var mi: MeshInstance3D = b["node"] as MeshInstance3D
		var sm: ShaderMaterial = b["mat"] as ShaderMaterial
		var bl_l: OmniLight3D = b["light"] as OmniLight3D
		if mi == null or not is_instance_valid(mi):
			continue
		var col: Color = b["color"]
		var pos: Vector3 = owner_pos + Vector3(0.0, 1.5, 0.0)
		var dir3: Vector3 = Vector3.UP
		var f_row: int = 0
		var f_col: int = int(floor(_time_acc * 14.0 + float(bi) * 1.2)) % 8
		var roll_ov: float = NAN
		var pts: Array[Vector3] = []
		pts.resize(TRAIL_SEGMENTS)

		if qa_pose_variant == 0:
			# Variant 0 (qa_47): 5 Full-Rainbow Peacock Halo swords + 8 Full-Rainbow Wuxia Slalom / Moon-Cleave / Lotus-Wheel swords vs Seraphina!
			var h_idx: int = halo_slots_v0.find(bi)
			if h_idx != -1:
				var u_h: float = float(h_idx) / 4.0
				var fan_a: float = lerpf(-1.26, 1.26, u_h)
				var arch_k: float = cos(fan_a * 0.72)
				pos = owner_pos + back_dir * (1.05 + absf(sin(fan_a)) * 0.42) + right_dir * (sin(fan_a) * (1.42 + (1.0 - arch_k) * 0.50)) + Vector3(0.0, 1.18 + arch_k * 1.42, 0.0)
				dir3 = (Vector3.UP * (0.88 + arch_k * 0.42) + right_dir * (sin(fan_a) * 0.80) + back_dir * 0.22).normalized()
				f_row = 0
				b["ribbon_w"] = 0.19
				b["ribbon_a"] = 0.84
				for k in range(TRAIL_SEGMENTS):
					var tk: float = float(k) / float(TRAIL_SEGMENTS - 1)
					pts[k] = pos - dir3 * (0.28 + tk * 0.42) + back_dir * (tk * 1.55) + right_dir * (sin(tk * 5.2 + float(bi)) * 0.28 * tk) + Vector3(0.0, tk * 0.30, 0.0)
			else:
				var ka: int = bi
				var mode_k: int = ka % 3
				var az: float = float(ka) * TAU / 8.0 + 0.35
				b["ribbon_w"] = 0.21
				b["ribbon_a"] = 0.88
				if mode_k == 0:
					# Dragon-Slalom S-Curve streaking gracefully across the plaza from summoner to airborne Seraphina!
					var p_start: Vector3 = owner_pos + Vector3(cos(az) * 1.5, 1.35, sin(az) * 1.5)
					var p_end: Vector3 = tc + Vector3(cos(az + 0.4) * 1.35, 0.25 + float(ka % 2) * 0.45, sin(az + 0.4) * 1.35)
					var lat_v: Vector3 = (p_end - p_start).normalized().cross(Vector3.UP).normalized()
					for k in range(TRAIL_SEGMENTS):
						var tk: float = 1.0 - float(k) / float(TRAIL_SEGMENTS - 1) * 0.78
						pts[k] = p_start.lerp(p_end, tk) + lat_v * (sin(tk * TAU) * 1.05) + Vector3.UP * (sin(tk * PI) * 0.82)
					pos = pts[0]
					dir3 = (pts[0] - pts[1]).normalized()
					f_row = 1
					if seed_fx:
						_spawn_afterimage(pts[3], dir3, 1, (bi + 2) % 8, col, cam, NAN, 0.62, 0.35)
						_spawn_afterimage(pts[6], dir3, 1, (bi + 4) % 8, col, cam, NAN, 0.40, 0.35)
				elif mode_k == 1:
					# Wide Inclined 3D Crescent-Moon Sweep slicing around Seraphina (cleanly framed below top HUD!)
					var r_sw: float = 2.65 + float(ka % 2) * 0.45
					var base_az: float = az + 1.05
					for k in range(TRAIL_SEGMENTS):
						var tk: float = float(k) / float(TRAIL_SEGMENTS - 1)
						var a_k: float = base_az - tk * 2.05
						pts[k] = tc + Vector3(cos(a_k) * r_sw, 0.15 + sin(a_k * 1.2) * 0.85 - tk * 0.25, sin(a_k) * r_sw)
					pos = pts[0]
					dir3 = (pts[0] - pts[1]).normalized()
					f_row = 3
					f_col = 3 + (ka % 3)
					if seed_fx:
						_spawn_slash_arc(tc + Vector3(cos(base_az) * 0.85, 0.10 + (0.35 if ka > 5 else -0.25), sin(base_az) * 0.85), dir3, col, cam, 1.12, 2 + (ka % 3), true)
				else:
					# Lotus Sword-Wheel Yin-Yang Vortex orbiting Seraphina's flank!
					var r_lw: float = 2.35
					for k in range(TRAIL_SEGMENTS):
						var tk: float = float(k) / float(TRAIL_SEGMENTS - 1)
						var a_k: float = az - tk * 1.85
						pts[k] = tc + Vector3(cos(a_k) * r_lw, -0.35 + sin(a_k * 2.0) * 0.72, sin(a_k) * r_lw)
					pos = pts[0]
					dir3 = Vector3.UP
					f_row = 2
					f_col = (bi * 2) % 8
					roll_ov = float(bi) * 0.65
		else:
			# Variant 1 (qa_50): Grand "Vạn Kiếm Quy Tông" & "Song Long Hộ Chủ" — All 13 Rainbow Swords cleanly framed across viewport center!
			b["ribbon_w"] = 0.21
			b["ribbon_a"] = 0.90
			var esc_i: int = escort_slots_v1.find(bi)
			if esc_i != -1:
				# 4 Escort Blades around Player: 2 Peacock Wing Guards + 2 Figure-8 "Song Long Hộ Chủ" Orbiting Dragon Swords!
				if esc_i < 2:
					var sx_e: float = -1.0 if esc_i == 0 else 1.0
					pos = owner_pos + back_dir * 0.95 + right_dir * (sx_e * 1.45) + Vector3(0.0, 1.85, 0.0)
					dir3 = (Vector3.UP * 0.82 + right_dir * (sx_e * 0.62) + (tc - owner_pos).normalized() * 0.35).normalized()
					f_row = 0
					for k in range(TRAIL_SEGMENTS):
						var tk: float = float(k) / float(TRAIL_SEGMENTS - 1)
						pts[k] = pos - dir3 * (0.28 + tk * 0.55) + back_dir * (tk * 1.85) + right_dir * (sin(tk * 5.0 + float(bi)) * 0.32 * tk)
				else:
					var dr_s: float = 1.0 if esc_i == 2 else -1.0
					for k in range(TRAIL_SEGMENTS):
						var tk: float = float(k) / float(TRAIL_SEGMENTS - 1)
						var lt: float = (0.85 if dr_s > 0.0 else 3.95) - tk * 2.45
						pts[k] = owner_pos + right_dir * (sin(lt) * 1.85 * dr_s) + (-back_dir) * (sin(lt * 2.0) * 1.25) + Vector3(0.0, 1.38 + cos(lt) * 0.55 * dr_s, 0.0)
					pos = pts[0]
					dir3 = (pts[0] - pts[1]).normalized()
					f_row = 1
					if seed_fx:
						_spawn_afterimage(pts[3], dir3, 1, 2, col, cam, NAN, 0.58, 0.35)
			else:
				# Remaining 9 Full-Spectrum Swords: 5 in Mid-Sky Celestial Lotus Arc spanning center arena + 4 Dragon-Slalom & Cross-Moon Strikes on Malakor!
				var rem_list: Array[int] = [1, 3, 4, 6, 7, 8, 9, 11, 12]
				var ri: int = maxi(0, rem_list.find(bi))
				if ri < 5:
					# Radiant 5-Sword Celestial Lotus Sky-Arc ("Đài Sen Kiếm Trận") framed squarely across the center-top sky pointing at Malakor!
					var arc_u: float = float(ri) / 4.0
					var dome_a: float = lerpf(-2.45, -0.35, arc_u)
					var dome_r: float = 3.65 + (0.45 if ri % 2 == 1 else 0.0)
					var dome_y: float = tc.y + 1.45 + sin(arc_u * PI) * 1.15
					pos = Vector3(tc.x + cos(dome_a) * dome_r, dome_y, tc.z + sin(dome_a) * dome_r)
					dir3 = (tc - pos).normalized()
					f_row = 0 if (ri % 2 == 0) else 1
					var tail_d: Vector3 = (-dir3 + Vector3(0.0, 0.28, 0.0)).normalized()
					var side_d: Vector3 = tail_d.cross(Vector3.UP).normalized()
					for k in range(TRAIL_SEGMENTS):
						var tk: float = float(k) / float(TRAIL_SEGMENTS - 1)
						pts[k] = pos + tail_d * (0.24 + tk * 2.35) + side_d * (sin(tk * 5.2 + float(bi)) * 0.42 * tk)
					if seed_fx and ri % 2 == 1:
						_spawn_afterimage(pts[2], dir3, 1, (bi + 1) % 8, col, cam, NAN, 0.58, 0.35)
				else:
					# 4 Blades weaving wide Dragon-Slalom S-curves & Cross-Moon Cleaves right through Malakor!
					var kd: int = ri - 5
					if kd < 2:
						# Full-arena Dragon-Slalom S-Ribbon launching from player toward Malakor!
						var p_hi: Vector3 = owner_pos.lerp(tc, 0.22) + Vector3(0.0, 1.55 + float(kd) * 0.75, (0.95 if kd == 0 else -0.95))
						var p_lo: Vector3 = tc + Vector3(0.85 - float(kd) * 1.5, 0.25 + float(kd) * 0.55, 0.75 - float(kd) * 1.2)
						var lat_d: Vector3 = (p_lo - p_hi).normalized().cross(Vector3.UP).normalized()
						for k in range(TRAIL_SEGMENTS):
							var tk: float = 1.0 - float(k) / float(TRAIL_SEGMENTS - 1) * 0.90
							pts[k] = p_hi.lerp(p_lo, tk) + lat_d * (sin(tk * TAU) * 1.10) + Vector3.UP * (sin(tk * PI * 1.5) * 0.65)
						pos = pts[0]
						dir3 = (pts[0] - pts[1]).normalized()
						f_row = 1
						if seed_fx:
							_spawn_afterimage(pts[3], dir3, 1, 3, col, cam, NAN, 0.64, 0.35)
							_spawn_slash_arc(tc + Vector3(-0.35 + float(kd) * 0.75, 0.25 + float(kd) * 0.35, 0.45), dir3, col, cam, 1.18, 2 + kd, true)
					else:
						# Wide Sweeping Crescent-Moon Cleave & Lotus Sword-Wheel orbiting Malakor's right/front flank!
						var r_hx: float = 2.55
						var a0: float = 0.85 if kd == 2 else 3.45
						for k in range(TRAIL_SEGMENTS):
							var tk: float = float(k) / float(TRAIL_SEGMENTS - 1)
							var a_k: float = a0 - tk * 2.15
							pts[k] = tc + Vector3(cos(a_k) * r_hx, 0.15 + sin(a_k * 1.5) * 0.85, sin(a_k) * r_hx)
						pos = pts[0]
						dir3 = (pts[0] - pts[1]).normalized()
						f_row = 3 if kd == 2 else 2
						f_col = 3 if f_row == 3 else 4
						if seed_fx and kd == 2:
							_spawn_slash_arc(pos - dir3 * 0.45, dir3, col, cam, 1.15, 3, true)

		b["pos"] = pos
		b["dir"] = dir3
		b["trail_pts"] = pts
		mi.position = pos
		sm.set_shader_parameter("row_idx", float(f_row))
		sm.set_shader_parameter("col_idx", float(f_col))
		sm.set_shader_parameter("shimmer_phase", _time_acc + float(bi) * 0.45)
		_orient_quad_to_3d_dir(mi, pos, dir3, cam, roll_ov)
		if bl_l != null and is_instance_valid(bl_l):
			bl_l.position = pos
