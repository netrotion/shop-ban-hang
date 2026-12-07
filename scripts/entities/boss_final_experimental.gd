class_name BossFinalExperimental
extends BossBase

## Experimental Colossal Multi-Part Legendary Final Boss:
## "Đấng Hư Vô Nihilus" (boss_x0_nihilus_abyssal_apocalypse)
##   - Full 24-View (8 Yaw x 3 Pitch, forced_row=-1) True 2D3D Pixel-PBR Architecture across:
##       1) Colossal 28.5m x 22.8m 10-Winged Seraphic-Abyssal Body (16x24)
##       2) Separate Articulated Hooded Grim-Reaper Skull Head emitter organ (16x24, non-targetable)
##       3) 4 Targetable Sub-Core Skeletal Hands (16x24, 4600 HP each = 18400 HP) + 4 Quadratic-Bezier
##          9-Vertebrae Pixel-2D3D Spine-Tendril Chains
##       4) 1 Targetable Main Chest Core ("Lõi Chính Tâm Ngực", 16x24, 9600 HP; Total = 28000 HP)
##       5) 4 Invincible Pursuing Hand Wraiths (NihilusHandWraith, 8x24) spawned when each Hand breaks
##   - Strict 4-Hand Core Lock: Main Chest Core CANNOT take damage until ALL 4 Sub-Core Hands fall!
##   - High-Speed Full 3D Flight (19.5..32.0 m/s) + Supersonic AERIAL_BLITZ (42.0 m/s)
##   - Cinematic 5-Stage SPAWN_INTRO (5.40s) & Cataclysmic 5-Act Apocalypse Collapse Defeat (8.60s)
##   - Dispatches 22 Unique Handcrafted Multi-Part Skills via BossSkillsNihilus.

const WraithType := preload("res://scripts/entities/nihilus_hand_wraith.gd")
const BOSS_ID := "boss_x0_nihilus_abyssal_apocalypse"

const PART_ORDER: Array[String] = [
	"claw_left_shackle",
	"claw_right_reaper",
	"wing_censer_left",
	"wing_censer_right",
	"heart_singularity_core",
]

const HAND_PART_IDS: Array[String] = [
	"claw_left_shackle",
	"claw_right_reaper",
	"wing_censer_left",
	"wing_censer_right",
]

const SPINE_LINK_SPECS: Array[Dictionary] = [
	{
		"part_id": "claw_left_shackle",
		"anchor": Vector3(-3.2, 8.8, 0.45),
		"elbow_off": Vector3(-4.0, -2.6, 0.40),
		"sz_start": 2.55,
		"sz_end": 2.00,
	},
	{
		"part_id": "claw_right_reaper",
		"anchor": Vector3(3.2, 8.8, 0.45),
		"elbow_off": Vector3(4.0, -2.6, 0.40),
		"sz_start": 2.55,
		"sz_end": 2.00,
	},
	{
		"part_id": "wing_censer_left",
		"anchor": Vector3(-3.5, 12.5, 0.35),
		"elbow_off": Vector3(-3.8, -1.6, -0.45),
		"sz_start": 2.55,
		"sz_end": 2.00,
	},
	{
		"part_id": "wing_censer_right",
		"anchor": Vector3(3.5, 12.5, 0.35),
		"elbow_off": Vector3(3.8, -1.6, -0.45),
		"sz_start": 2.55,
		"sz_end": 2.00,
	},
]

const HEAD_HOME_OFFSET: Vector3 = Vector3(0.0, 14.2, 1.20)
const HAND_DROP_TIMES: Array[float] = [1.85, 2.25, 2.65, 3.05]

enum State {
	SPAWN_INTRO,
	STALK,
	AERIAL_BLITZ,
	PHASE_ROAR,
	EXECUTE_SKILL,
}

var short_name: String = "NIHILUS"
var primary_color: Color = Color("#ff2a68")
var secondary_color: Color = Color("#9b4dff")
var base_hover_height: float = 2.4
var base_move_speed: float = 19.5
var quad_y_base: float = 9.8
var torso_quad_size: Vector2 = Vector2(28.5, 22.8)

var parts: Dictionary = {}
var _part_visuals: Dictionary = {}
var _part_labels: Dictionary = {}
var _spine_chains: Array[Dictionary] = []
var _parts_root: Node3D = null
var _spine_root: Node3D = null

# Separate Articulated Hooded Grim-Reaper Skull Head (Non-Targetable visual & emitter organ)
var _head_visual: Actor2D3DVisual = null
var _head_target_local: Vector3 = HEAD_HOME_OFFSET
var _head_target_world: Vector3 = Vector3.ZERO
var _head_use_world_target: bool = false
var _head_lerp_rate: float = 13.5
var _head_world_pos: Vector3 = Vector3.ZERO
var _head_override_col: int = -1
var _head_override_col_min: int = -1
var _head_override_col_max: int = -1
var _head_pose_time: float = 0.0

# Invincible Pursuing Hand Wraiths Registry
var spawned_wraiths: Array[WraithType] = []
var _wraiths_by_hand: Dictionary = {}
var _wraiths_root: Node3D = null

var state: int = State.STALK
var skill_id: int = 1
var sub_stage: int = 0
var state_timer: float = 0.45
var sub_step: int = 0
var step_cd: float = 0.0
var spiral_angle: float = 0.0
var aim_dir: Vector3 = Vector3.FORWARD
var target_pos: Vector3 = Vector3.ZERO
var skill_pts: Array = []
var skill_floats: Array = []
var recent_skills: Array[int] = []
var active_deathray_flag: bool = false
var core_overheat_timer: float = 0.0
var anim_time: float = 0.0
var active_skill_label: String = "ÁP SÁT HƯ VÔ"

var pending_phase: int = 0
var invulnerable: bool = false
var custom_air_override: bool = false
var desired_scale: Vector3 = Vector3.ONE
var _cur_scale: Vector3 = Vector3.ONE
var afterimage_cd: float = 0.0
var skill_col: int = -1
var last_col: int = 0
var last_row: int = 0
var last_cam_yaw: float = 0.0
var last_cam_tilt_x: float = 0.0
var _albedo_sheet: Texture2D = null
var cur_world_map: World3DMap = null
var _crack_fx_cd: float = 0.0
var _sealed_msg_cd: float = 0.0

# Cinematic 5-Stage Spawn Intro State (5.40s)
var _intro_timer: float = 0.0
var _intro_stage: int = 0
var _intro_pillars_spawned: int = 0
var _intro_hands_emerged: int = 0

# Supersonic Aerial Blitz State
var _stalk_cycles_since_blitz: int = 0
var _blitz_target: Vector3 = Vector3.ZERO
var _blitz_dir: Vector3 = Vector3.FORWARD
var _blitz_duration: float = 0.44
var _blitz_elapsed: float = 0.0

# Cataclysmic 5-Act Apocalypse Defeat Body-Collapse State (8.60s)
var _defeat_hand_fallen: Dictionary = {}
var _defeat_hand_vel_y: Dictionary = {}
var _defeat_hand_crashed: Dictionary = {}
var _defeat_spine_scatter: Array = []
var _defeat_body_crashed: bool = false
var _defeat_body_vy: float = 0.0
var _defeat_head_vy: float = 0.0
var _defeat_act: int = 0
var _defeat_final_nova_done: bool = false
var _defeat_pillars_spawned: int = 0
var _defeat_portal_spawned: bool = false


func _exit_tree() -> void:
	clear_all_wraiths()


func setup_nihilus(start_pos: Vector3) -> void:
	boss_id = BOSS_ID
	display_name = "Đấng Hư Vô Nihilus [FINAL BOSS THỬ NGHIỆM]"
	short_name = "NIHILUS"
	base_unscaled_max_hp = 28000
	base_unscaled_touch_dmg = 46
	max_hp = 28000
	hp = 28000
	phase = 1
	hit_radius = 4.2
	touch_damage = scale_damage(base_unscaled_touch_dmg)
	primary_color = Color("#ff2a68")
	secondary_color = Color("#9b4dff")

	pos3 = start_pos
	vel3 = Vector3.ZERO
	air_height = base_hover_height
	hit_flash = 0.0
	forced_action_col = -1
	is_defeated = false
	defeat_finished = false
	defeat_duration = 8.60

	state = State.STALK
	skill_id = 1
	sub_stage = 0
	state_timer = 0.45
	sub_step = 0
	step_cd = 0.0
	spiral_angle = 0.0
	aim_dir = Vector3.FORWARD
	target_pos = start_pos
	skill_pts.clear()
	skill_floats.clear()
	recent_skills.clear()
	active_deathray_flag = false
	core_overheat_timer = 0.0
	anim_time = 0.0
	active_skill_label = "ÁP SÁT HƯ VÔ"
	pending_phase = 0
	invulnerable = false
	custom_air_override = false
	desired_scale = Vector3.ONE
	_cur_scale = Vector3.ONE
	afterimage_cd = 0.0
	skill_col = -1
	_sealed_msg_cd = 0.0
	_intro_timer = 0.0
	_intro_stage = 0
	_intro_pillars_spawned = 0
	_intro_hands_emerged = 0
	_stalk_cycles_since_blitz = 0
	_blitz_elapsed = 0.0
	_defeat_hand_fallen.clear()
	_defeat_hand_vel_y.clear()
	_defeat_hand_crashed.clear()
	_defeat_spine_scatter.clear()
	_defeat_body_crashed = false
	_defeat_body_vy = 0.0
	_defeat_head_vy = 0.0
	_defeat_act = 0
	_defeat_final_nova_done = false
	_defeat_pillars_spawned = 0
	_defeat_portal_spawned = false

	clear_all_wraiths()

	_albedo_sheet = AssetLoader.load_png("res://assets/creatures/boss_x0_nihilus_abyssal_apocalypse_albedo.png")

	if visual != null and is_instance_valid(visual):
		visual.queue_free()
	visual = Actor2D3DVisual.new()
	add_child(visual)
	visual.setup(
		"res://assets/creatures/boss_x0_nihilus_abyssal_apocalypse",
		torso_quad_size,
		quad_y_base,
		16,
		24,
		Vector2(20.0, 7.6),
		primary_color,
		3.6,
		28.0
	)
	visual.facing_yaw = 0.0
	visual.forced_row = -1

	position = pos3
	_head_target_local = HEAD_HOME_OFFSET
	_head_use_world_target = false
	_head_lerp_rate = 13.5
	_head_override_col = -1
	_head_override_col_min = -1
	_head_override_col_max = -1
	_head_pose_time = 0.0
	_head_world_pos = pos3 + Vector3(0.0, air_height, 0.0) + HEAD_HOME_OFFSET

	_init_parts_registry()
	_build_part_nodes()
	_build_spine_chains()
	_snap_parts_to_targets()
	_apply_phase_visuals()
	_update_part_labels()
	var vp: Viewport = get_viewport()
	_update_spine_chains(vp.get_camera_3d() if vp != null else null)


func _init_parts_registry() -> void:
	parts.clear()
	var specs: Array[Dictionary] = [
		{
			"id": "claw_left_shackle",
			"name": "Tả Hạ Thủ Xiềng Xích",
			"short": "TẢ HẠ THỦ",
			"base_hp": 4600,
			"sheet": "res://assets/creatures/boss_x0_nihilus_hand_ll",
			"hframes": 16,
			"vframes": 24,
			"quad_size": Vector2(9.2, 9.2),
			"home_offset": Vector3(-10.8, 5.2, 3.2),
			"radius": 3.3,
			"half_h": 3.3,
			"is_core": false,
			"wraith_role": 0,
		},
		{
			"id": "claw_right_reaper",
			"name": "Hữu Hạ Thủ Lưỡi Hái",
			"short": "HỮU HẠ THỦ",
			"base_hp": 4600,
			"sheet": "res://assets/creatures/boss_x0_nihilus_hand_lr",
			"hframes": 16,
			"vframes": 24,
			"quad_size": Vector2(9.2, 9.2),
			"home_offset": Vector3(10.8, 5.2, 3.2),
			"radius": 3.3,
			"half_h": 3.3,
			"is_core": false,
			"wraith_role": 1,
		},
		{
			"id": "wing_censer_left",
			"name": "Tả Thượng Thủ Ác Mộng",
			"short": "TẢ THƯỢNG THỦ",
			"base_hp": 4600,
			"sheet": "res://assets/creatures/boss_x0_nihilus_hand_ul",
			"hframes": 16,
			"vframes": 24,
			"quad_size": Vector2(8.8, 8.8),
			"home_offset": Vector3(-11.4, 11.8, 1.8),
			"radius": 3.1,
			"half_h": 3.1,
			"is_core": false,
			"wraith_role": 2,
		},
		{
			"id": "wing_censer_right",
			"name": "Hữu Thượng Thủ Thời Không",
			"short": "HỮU THƯỢNG THỦ",
			"base_hp": 4600,
			"sheet": "res://assets/creatures/boss_x0_nihilus_hand_ur",
			"hframes": 16,
			"vframes": 24,
			"quad_size": Vector2(8.8, 8.8),
			"home_offset": Vector3(11.4, 11.8, 1.8),
			"radius": 3.1,
			"half_h": 3.1,
			"is_core": false,
			"wraith_role": 3,
		},
		{
			"id": "heart_singularity_core",
			"name": "Lõi Chính Tâm Ngực",
			"short": "LÕI CHÍNH",
			"base_hp": 9600,
			"sheet": "res://assets/creatures/boss_x0_nihilus_core",
			"hframes": 16,
			"vframes": 24,
			"quad_size": Vector2(6.0, 6.0),
			"home_offset": Vector3(0.0, 10.4, 1.40),
			"radius": 3.0,
			"half_h": 3.0,
			"is_core": true,
			"wraith_role": -1,
		},
	]
	for sp in specs:
		var pid: String = String(sp["id"])
		var bhp: int = int(sp["base_hp"])
		var ho: Vector3 = sp["home_offset"]
		var wp: Vector3 = pos3 + Vector3(0.0, air_height, 0.0) + ho
		parts[pid] = {
			"id": pid,
			"name": String(sp["name"]),
			"short": String(sp["short"]),
			"base_hp": bhp,
			"hp": bhp,
			"max_hp": bhp,
			"sheet": String(sp["sheet"]),
			"hframes": int(sp["hframes"]),
			"vframes": int(sp["vframes"]),
			"quad_size": sp["quad_size"],
			"home_offset": ho,
			"target_local": ho,
			"target_world": wp,
			"use_world_target": false,
			"lerp_rate": 12.5,
			"world_pos": wp,
			"radius": float(sp["radius"]),
			"half_h": float(sp["half_h"]),
			"is_core": bool(sp["is_core"]),
			"wraith_role": int(sp["wraith_role"]),
			"destroyed": false,
			"hit_flash": 0.0,
			"override_col": -1,
			"override_col_min": -1,
			"override_col_max": -1,
			"pose_time": 0.0,
			"cast_pulse": 0.0,
		}
	_recompute_total_hp_and_max()


func _build_part_nodes() -> void:
	if _parts_root != null and is_instance_valid(_parts_root):
		_parts_root.queue_free()
	_part_visuals.clear()
	_part_labels.clear()
	_head_visual = null

	_parts_root = Node3D.new()
	_parts_root.name = "NihilusParts"
	add_child(_parts_root)

	# Separate Articulated Hooded Grim-Reaper Skull Head (Non-Targetable visual & emitter organ)
	_head_visual = Actor2D3DVisual.new()
	_head_visual.name = "HeadVisual_Nihilus"
	_parts_root.add_child(_head_visual)
	_head_visual.setup(
		"res://assets/creatures/boss_x0_nihilus_head",
		Vector2(7.5, 7.5),
		0.0,
		16,
		24,
		Vector2(0.1, 0.1),
		primary_color,
		1.4,
		14.0
	)
	if _head_visual.contact_shadow != null:
		_head_visual.contact_shadow.visible = false
	_head_visual.forced_row = -1
	_head_visual.facing_yaw = visual.facing_yaw if visual != null else 0.0

	var label_font: Font = PixelFont.bold()
	for pid in PART_ORDER:
		var p: Dictionary = parts[pid]
		var qsz: Vector2 = p["quad_size"]
		var is_core_p: bool = bool(p["is_core"])
		var pvis := Actor2D3DVisual.new()
		pvis.name = "PartVis_" + pid
		_parts_root.add_child(pvis)
		pvis.setup(
			String(p["sheet"]),
			qsz,
			0.0,
			int(p["hframes"]),
			int(p["vframes"]),
			Vector2(0.1, 0.1),
			secondary_color if is_core_p else primary_color,
			2.4 if is_core_p else 0.0,
			16.0
		)
		if pvis.contact_shadow != null:
			pvis.contact_shadow.visible = false
		pvis.forced_row = -1
		pvis.facing_yaw = visual.facing_yaw if visual != null else 0.0
		_part_visuals[pid] = pvis

		var lbl := Label3D.new()
		lbl.name = "PartLabel_" + pid
		lbl.billboard = BaseMaterial3D.BILLBOARD_ENABLED
		lbl.no_depth_test = true
		lbl.render_priority = 12
		lbl.pixel_size = 0.017
		lbl.font = label_font
		lbl.font_size = 16
		lbl.outline_size = 6
		lbl.outline_modulate = Color(0.03, 0.02, 0.06, 0.96)
		lbl.modulate = Color("#ffe8b8")
		lbl.position = Vector3(0.0, float(p["half_h"]) + 0.90, 0.25)
		pvis.add_child(lbl)
		_part_labels[pid] = lbl


func _build_spine_chains() -> void:
	if _spine_root != null and is_instance_valid(_spine_root):
		_spine_root.queue_free()
	_spine_chains.clear()

	_spine_root = Node3D.new()
	_spine_root.name = "NihilusSpineChains"
	add_child(_spine_root)

	var v_shader: Shader = load("res://shaders/vfx_2d3d_sprite.gdshader") as Shader
	var v_alb: Texture2D = AssetLoader.load_png("res://assets/creatures/boss_x0_nihilus_vertebra_albedo.png")
	var v_nrm: Texture2D = AssetLoader.load_png("res://assets/creatures/boss_x0_nihilus_vertebra_normal.png")
	var v_emi: Texture2D = AssetLoader.load_png("res://assets/creatures/boss_x0_nihilus_vertebra_emissive.png")

	for spec in SPINE_LINK_SPECS:
		var chain_root := Node3D.new()
		chain_root.name = "Chain_" + String(spec["part_id"])
		_spine_root.add_child(chain_root)
		var segs: Array[MeshInstance3D] = []
		var mats: Array[ShaderMaterial] = []
		var sz0: float = float(spec["sz_start"])
		var sz1: float = float(spec["sz_end"])
		for i in range(9):
			var t: float = float(i) / 8.0
			var seg_sz: float = lerpf(sz0, sz1, t)
			var qmesh := QuadMesh.new()
			qmesh.size = Vector2(seg_sz, seg_sz)

			var smat := ShaderMaterial.new()
			smat.shader = v_shader
			smat.set_shader_parameter("albedo_sheet", v_alb)
			smat.set_shader_parameter("normal_sheet", v_nrm)
			smat.set_shader_parameter("emissive_sheet", v_emi)
			smat.set_shader_parameter("hframes", 4.0)
			smat.set_shader_parameter("vframes", 2.0)
			smat.set_shader_parameter("col_idx", float(i % 4))
			smat.set_shader_parameter("row_idx", 0.0)
			smat.set_shader_parameter("tint", Color.WHITE)
			smat.set_shader_parameter("emissive_tint", Color.WHITE)
			smat.set_shader_parameter("emissive_energy", 1.55)
			smat.set_shader_parameter("normal_strength", 1.05)

			var mi := MeshInstance3D.new()
			mi.mesh = qmesh
			mi.layers = 2
			mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			mi.material_override = smat
			chain_root.add_child(mi)
			segs.append(mi)
			mats.append(smat)
		_spine_chains.append({
			"part_id": String(spec["part_id"]),
			"anchor": spec["anchor"],
			"elbow_off": spec["elbow_off"],
			"root": chain_root,
			"segs": segs,
			"mats": mats,
		})


func _get_spine_spec(pid: String) -> Dictionary:
	for spec in SPINE_LINK_SPECS:
		if String(spec["part_id"]) == pid:
			return spec
	return {}


# ==============================================================================
# INVINCIBLE HAND WRAITHS & HEAD VISUAL ACCESSORS
# ==============================================================================

func get_head_visual() -> Actor2D3DVisual:
	return _head_visual


func _ensure_wraiths_root() -> void:
	if _wraiths_root == null or not is_instance_valid(_wraiths_root):
		_wraiths_root = Node3D.new()
		_wraiths_root.name = "NihilusHandWraiths"
		_wraiths_root.top_level = true
		add_child(_wraiths_root)
		_wraiths_root.position = Vector3.ZERO


func _spawn_wraith_for_hand(pid: String, vfx: VfxManager, audio: AudioManager) -> WraithType:
	if not parts.has(pid):
		return null
	var p: Dictionary = parts[pid]
	if bool(p["is_core"]):
		return null
	if _wraiths_by_hand.has(pid):
		var ex: Variant = _wraiths_by_hand[pid]
		if ex != null and is_instance_valid(ex):
			return ex as WraithType

	_ensure_wraiths_root()
	var role_i: int = int(p.get("wraith_role", 0))
	var spawn_p: Vector3 = Vector3(p["world_pos"])
	var w: WraithType = WraithType.new()
	w.name = "Wraith_" + pid
	_wraiths_root.add_child(w)
	w.setup_wraith(pid, role_i, spawn_p, mp_dmg_mult)
	spawned_wraiths.append(w)
	_wraiths_by_hand[pid] = w

	if vfx != null:
		vfx.spawn_burst(spawn_p, w.primary_color, 16, 7.6, true)
		vfx.spawn_floating_text(spawn_p + Vector3(0.0, 2.8, 0.0), "∞ TRIỆU HỒI: " + w.display_label, w.primary_color.lightened(0.22), 1.18)
	if audio != null:
		audio.play_sfx("magic", 0.06, -2.5)
	return w


func get_active_wraith_count() -> int:
	var cnt: int = 0
	for w in spawned_wraiths:
		if w != null and is_instance_valid(w) and not w.collapse_finished:
			cnt += 1
	return cnt


func get_spawned_wraiths() -> Array[WraithType]:
	return spawned_wraiths


func clear_all_wraiths() -> void:
	for w in spawned_wraiths:
		if w != null and is_instance_valid(w) and not w.is_queued_for_deletion():
			w.queue_free()
	spawned_wraiths.clear()
	_wraiths_by_hand.clear()
	if _wraiths_root != null and is_instance_valid(_wraiths_root) and not _wraiths_root.is_queued_for_deletion():
		_wraiths_root.queue_free()
	_wraiths_root = null


func qa_position_wraiths_around(center_pos: Vector3) -> void:
	var semi_offsets: Array[Vector3] = [
		Vector3(-5.8, 2.7, -1.6),
		Vector3(5.8, 2.9, -1.4),
		Vector3(-7.6, 5.2, -4.4),
		Vector3(7.6, 5.4, -4.2),
	]
	var vp: Viewport = get_viewport()
	var cam: Camera3D = vp.get_camera_3d() if vp != null else null
	var sun_d := Vector3(0.3, -0.7, 0.5).normalized()
	for w in spawned_wraiths:
		if w == null or not is_instance_valid(w):
			continue
		var r_idx: int = clampi(w.role_idx, 0, 3)
		var off: Vector3 = semi_offsets[r_idx]
		var p_w: Vector3 = clamp_arena(center_pos + off, 2.5)
		p_w.y = maxf(center_pos.y + off.y, 2.2)
		w.pos3 = p_w
		w.position = p_w
		w.vel3 = Vector3.ZERO
		w.visible = true
		if w.badge_label != null and is_instance_valid(w.badge_label):
			w.badge_label.visible = true
		if w.visual != null and is_instance_valid(w.visual):
			var to_c := Vector2(center_pos.x - p_w.x, center_pos.z - p_w.z)
			if to_c.length_squared() > 0.001:
				w.visual.facing_yaw = atan2(to_c.x, to_c.y)
		if cam != null:
			w.update_billboard_only(cam, sun_d)


# ==============================================================================
# POLYMORPHIC MULTI-PART & DREAD API
# ==============================================================================

func has_multi_parts() -> bool:
	return true


func get_targetable_parts() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	var core_unsealed: bool = is_core_unsealed()
	for pid in PART_ORDER:
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var wp: Vector3 = Vector3(p["world_pos"])
		var sname: String = String(p["short"])
		out.append({
			"id": pid,
			"part_id": pid,
			"name": String(p["name"]),
			"short": sname,
			"short_name": sname,
			"pos": wp,
			"center": wp,
			"radius": float(p["radius"]),
			"half_h": float(p["half_h"]),
			"hp": int(p["hp"]),
			"max_hp": int(p["max_hp"]),
			"destroyed": bool(p["destroyed"]),
			"is_core": bool(p["is_core"]),
			"sealed": (bool(p["is_core"]) and not core_unsealed),
		})
	return out


func resolve_part_hit(hit_pos: Vector3, extra_radius: float = 0.0) -> String:
	var best_outer_id: String = ""
	var best_outer_score: float = 999999.0
	var core_inside: bool = false
	var core_score: float = 999999.0
	var best_broken_id: String = ""
	var best_broken_score: float = 999999.0

	for pid in PART_ORDER:
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var wp: Vector3 = p["world_pos"]
		var eff_r: float = float(p["radius"]) + extra_radius
		var eff_h: float = float(p["half_h"]) + extra_radius
		var dxz: float = Vector2(hit_pos.x - wp.x, hit_pos.z - wp.z).length()
		var dy: float = absf(hit_pos.y - wp.y)
		if dxz <= eff_r and dy <= eff_h:
			var nx: float = dxz / maxf(0.15, eff_r)
			var ny: float = dy / maxf(0.15, eff_h)
			var score: float = sqrt(nx * nx + ny * ny)
			if bool(p["destroyed"]):
				if score < best_broken_score:
					best_broken_score = score
					best_broken_id = pid
			elif bool(p["is_core"]):
				core_inside = true
				core_score = score
			else:
				if score < best_outer_score:
					best_outer_score = score
					best_outer_id = pid

	var unsealed: bool = is_core_unsealed()
	if unsealed and core_inside:
		if best_outer_id == "" or core_score <= best_outer_score + 0.12:
			return "heart_singularity_core"
	if best_outer_id != "":
		return best_outer_id
	if core_inside:
		return "heart_singularity_core"
	if best_broken_id != "":
		return best_broken_id

	if extra_radius > 0.0:
		var nearest_id: String = ""
		var nearest_d: float = 999999.0
		for pid2 in PART_ORDER:
			if not parts.has(pid2):
				continue
			var p2: Dictionary = parts[pid2]
			if bool(p2["destroyed"]):
				continue
			if bool(p2["is_core"]) and not unsealed:
				continue
			var wp2: Vector3 = p2["world_pos"]
			var d2: float = hit_pos.distance_to(wp2)
			var limit: float = maxf(float(p2["radius"]), float(p2["half_h"])) + extra_radius + 1.25
			if d2 <= limit and d2 < nearest_d:
				nearest_d = d2
				nearest_id = pid2
		if nearest_id != "":
			return nearest_id
	return ""


func take_part_damage(part_id: String, amount: int, hit_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> Dictionary:
	if is_defeated or (state == State.SPAWN_INTRO and invulnerable):
		return {
			"dealt": 0,
			"sealed_blocked": false,
			"part_destroyed": false,
			"boss_killed": false,
			"part_name": display_name,
			"part_id": part_id,
		}

	var pid: String = part_id
	if pid == "" or not parts.has(pid):
		pid = resolve_part_hit(hit_pos, 3.0)
	if pid == "" or not parts.has(pid):
		pid = _pick_first_living_targetable_part()
	if pid == "" or not parts.has(pid):
		return {
			"dealt": 0,
			"sealed_blocked": false,
			"part_destroyed": false,
			"boss_killed": false,
			"part_name": display_name,
			"part_id": "",
		}

	var p: Dictionary = parts[pid]
	if bool(p["is_core"]) and not is_core_unsealed():
		p["hit_flash"] = 0.8
		var c_wp: Vector3 = Vector3(p["world_pos"])
		if vfx != null:
			vfx.spawn_burst(c_wp, secondary_color, 5, 4.5, true)
			if _sealed_msg_cd <= 0.0:
				_sealed_msg_cd = 0.65
				vfx.spawn_floating_text(c_wp + Vector3(0.0, 2.1, 0.0), "🔒 PHÁ 4 TAY TRƯỚC!", Color("#d8a6ff"), 1.22)
		if audio != null:
			audio.play_sfx("mine_hit", 0.14, -7.5)
		return {
			"dealt": 0,
			"sealed_blocked": true,
			"part_destroyed": false,
			"boss_killed": false,
			"part_name": String(p["name"]),
			"part_id": pid,
		}

	var eff_amt: int = maxi(1, amount)
	if bool(p["destroyed"]):
		var redir_pid: String = _pick_first_living_targetable_part()
		if redir_pid == "":
			return {
				"dealt": 0,
				"sealed_blocked": false,
				"part_destroyed": false,
				"boss_killed": false,
				"part_name": String(p["name"]),
				"part_id": pid,
			}
		pid = redir_pid
		p = parts[pid]
		eff_amt = maxi(1, int(round(float(amount) * 0.35)))

	var prev_hp: int = int(p["hp"])
	var next_hp: int = maxi(0, prev_hp - eff_amt)
	var dealt: int = prev_hp - next_hp
	p["hp"] = next_hp
	p["hit_flash"] = 1.0
	hit_flash = maxf(hit_flash, 0.55)
	hp = _recompute_total_hp()

	var part_destroyed: bool = false
	var boss_killed: bool = false
	if next_hp <= 0 and not bool(p["destroyed"]):
		p["destroyed"] = true
		part_destroyed = true
		var wp: Vector3 = p["world_pos"]
		if vfx != null:
			if vfx.has_method("spawn_nihilus_pixel_supernova"):
				vfx.call("spawn_nihilus_pixel_supernova", wp, 3.6, primary_color)
			else:
				vfx.spawn_aerial_nova_burst(wp, 3.6, primary_color)
			vfx.add_trauma(0.45)
			vfx.spawn_floating_text(wp + Vector3(0.0, 2.2, 0.0), "★ PHÁ VỠ: " + String(p["name"]).to_upper() + "!", Color("#ffdc72"), 1.32)
		if audio != null:
			audio.play_sfx("boss_explode", 0.08, -3.5)

		if bool(p["is_core"]):
			for opid in PART_ORDER:
				var op: Dictionary = parts[opid]
				op["hp"] = 0
				op["destroyed"] = true
			hp = 0
			boss_killed = true
		else:
			# Instantly manifest the corresponding Invincible Pursuing Hand Wraith!
			_spawn_wraith_for_hand(pid, vfx, audio)
			if _count_destroyed_outer_parts() >= 4 and vfx != null:
				vfx.spawn_floating_text(
					get_combat_center_3d() + Vector3(0.0, 2.7, 0.0),
					"★ 4 TAY ĐÃ VỠ — PHONG ẤN LÕI CHÍNH ĐÃ MỞ! ★",
					Color("#ffe066"),
					1.44
				)

	if not boss_killed:
		_check_phase_transitions(vfx, audio)

	return {
		"dealt": dealt,
		"sealed_blocked": false,
		"part_destroyed": part_destroyed,
		"boss_killed": boss_killed,
		"part_name": String(p["name"]),
		"part_id": pid,
	}


func take_damage(amount: int, vfx: VfxManager, audio: AudioManager) -> bool:
	if is_defeated or (state == State.SPAWN_INTRO and invulnerable):
		return false
	var target_pid: String = _pick_closest_living_targetable_part(get_combat_center_3d())
	if target_pid == "":
		target_pid = "heart_singularity_core"
	var res: Dictionary = take_part_damage(target_pid, amount, get_combat_center_3d(), vfx, audio)
	return bool(res.get("boss_killed", false))


func get_multi_part_hud_states() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	var core_unsealed: bool = is_core_unsealed()
	for pid in PART_ORDER:
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var pm: int = maxi(1, int(p["max_hp"]))
		var ph: int = int(p["hp"])
		var sname: String = String(p["short"])
		out.append({
			"id": pid,
			"part_id": pid,
			"name": String(p["name"]),
			"short": sname,
			"short_name": sname,
			"hp": ph,
			"max_hp": pm,
			"ratio": clampf(float(ph) / float(pm), 0.0, 1.0),
			"destroyed": bool(p["destroyed"]),
			"is_core": bool(p["is_core"]),
			"sealed": (bool(p["is_core"]) and not core_unsealed),
			"overheated": (bool(p["is_core"]) and core_overheat_timer > 0.0),
		})
	return out


func keep_eclipse_sky_during_defeat() -> bool:
	return is_defeated and defeat_timer < 7.85


func get_camera_zoom_override() -> float:
	if state == State.SPAWN_INTRO:
		if _intro_timer >= 4.50:
			var u_z: float = clampf((_intro_timer - 4.50) / 0.90, 0.0, 1.0)
			return lerpf(1.78, 1.62, u_z)
		return 1.78
	if is_defeated:
		if defeat_timer < 5.85:
			return 1.74
		if defeat_timer < 7.00:
			var u_imp: float = clampf((defeat_timer - 5.85) / 1.15, 0.0, 1.0)
			return lerpf(1.74, 1.56, u_imp)
		return 1.86
	return 1.62


func get_camera_focus_offset() -> Vector3:
	if is_defeated and defeat_timer >= 5.85:
		return Vector3(0.0, 6.2, 0.0)
	return Vector3(0.0, 8.2 + air_height * 0.65, 0.0)


func get_dread_intensity() -> float:
	if is_defeated:
		if defeat_timer < 7.00:
			return lerpf(0.55, 0.96, clampf(defeat_timer / 7.00, 0.0, 1.0))
		if defeat_timer < 7.85:
			return lerpf(0.72, 0.0, clampf((defeat_timer - 7.00) / 0.85, 0.0, 1.0))
		return 0.0
	if state == State.SPAWN_INTRO:
		return 0.78
	return clampf(
		0.32 + float(phase - 1) * 0.16 + (0.28 if active_deathray_flag else 0.0) + (0.12 if core_overheat_timer > 0.0 else 0.0),
		0.0,
		1.0
	)


func get_skill_count() -> int:
	return 22


func get_bgm_track() -> String:
	return "boss_nihilus_apocalypse"


func get_proj_sheet() -> String:
	return "res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_singularity_eye"


func get_sigil_tex() -> String:
	return "res://assets/vfx/boss_skills/sigil_x0.png"


func get_phase_color() -> Color:
	if phase >= 4:
		return Color("#ff2070")
	if phase == 3:
		return Color("#c238ff")
	if phase == 2:
		return Color("#ff465c")
	return primary_color


func get_defeat_tag() -> String:
	return short_name


func get_defeat_secondary_color() -> Color:
	return secondary_color


func get_combat_center_3d() -> Vector3:
	if parts.has("heart_singularity_core"):
		return parts["heart_singularity_core"]["world_pos"]
	return Vector3(pos3.x, pos3.y + 10.4 + air_height, pos3.z)


func get_combat_half_height() -> float:
	return 6.8


func get_hud_title() -> String:
	if is_defeated:
		return "★ ĐÃ ĐÁNH BẠI [X0]: ĐẤNG HƯ VÔ NIHILUS — KỶ NGUYÊN HƯ VÔ SỤP ĐỔ! ★"
	return "FINAL BOSS [X0]: ĐẤNG HƯ VÔ NIHILUS [PHA " + str(phase) + "] · " + active_skill_label + get_mp_hud_badge()


func get_loot_drops() -> Array[Dictionary]:
	var info: Dictionary = CampaignRoster.get_boss(BOSS_ID)
	var out: Array[Dictionary] = []
	for l_raw in info.get("loot", []):
		if l_raw is Dictionary:
			out.append(l_raw)
	if not out.is_empty():
		return out
	return [
		{"id": "scepter_nihilus_apocalypse", "count": 1},
		{"id": "item_core_crimson", "count": 8},
		{"id": "item_bar_aether", "count": 20},
		{"id": "item_soul_ectoplasm", "count": 12},
		{"id": "item_shard_solar", "count": 10},
		{"id": "item_worldtree_fruit", "count": 5},
	]


# ==============================================================================
# SCALING, STRICT 4-HAND CORE SEAL & PHASE TRANSITION HELPERS
# ==============================================================================

func apply_multiplayer_scaling(n_players: int, reset_full_hp: bool = false) -> void:
	var n: int = clampi(n_players, 1, 8)
	mp_player_count = n
	mp_hp_mult = calc_hp_mult(n)
	mp_dmg_mult = calc_dmg_mult(n)
	mp_pace_mult = calc_pace_mult(n)

	for pid in PART_ORDER:
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var prev_max: int = maxi(1, int(p["max_hp"]))
		var ratio: float = 1.0 if reset_full_hp else clampf(float(p["hp"]) / float(prev_max), 0.0, 1.0)
		var new_p_max: int = maxi(50, int(round(float(p["base_hp"]) * mp_hp_mult)))
		p["max_hp"] = new_p_max
		if reset_full_hp:
			p["hp"] = new_p_max
			p["destroyed"] = false
		elif bool(p["destroyed"]) or int(p["hp"]) <= 0:
			p["hp"] = 0
			p["destroyed"] = true
		else:
			p["hp"] = clampi(int(round(float(new_p_max) * ratio)), 1, new_p_max)

	_recompute_total_hp_and_max()
	_on_mp_scaling_changed()


func _on_mp_scaling_changed() -> void:
	_apply_phase_visuals()


func _recompute_total_hp() -> int:
	var tot: int = 0
	for pid in PART_ORDER:
		if parts.has(pid):
			tot += int(parts[pid]["hp"])
	return tot


func _recompute_total_hp_and_max() -> void:
	var tot_hp: int = 0
	var tot_max: int = 0
	for pid in PART_ORDER:
		if parts.has(pid):
			tot_hp += int(parts[pid]["hp"])
			tot_max += int(parts[pid]["max_hp"])
	max_hp = maxi(100, tot_max)
	hp = clampi(tot_hp, 0, max_hp)


func _count_destroyed_outer_parts() -> int:
	var broken: int = 0
	for pid in PART_ORDER:
		if parts.has(pid):
			var p: Dictionary = parts[pid]
			if not bool(p["is_core"]) and bool(p["destroyed"]):
				broken += 1
	return broken


func is_core_unsealed() -> bool:
	# STRICT 4-HAND CORE SEAL: Main Chest Core NEVER unseals until ALL 4 Sub-Core Hands fall!
	return _count_destroyed_outer_parts() >= 4


func expose_core_overheat(dur: float = 3.6) -> void:
	# Purely cosmetic glow/pulse trigger (never bypasses the 4-hand seal!)
	core_overheat_timer = maxf(core_overheat_timer, dur)


func _pick_first_living_targetable_part() -> String:
	for pid in PART_ORDER:
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		if bool(p["destroyed"]):
			continue
		if bool(p["is_core"]) and not is_core_unsealed():
			continue
		return pid
	return ""


func _pick_closest_living_targetable_part(ref_pos: Vector3) -> String:
	var best_id: String = ""
	var best_d2: float = 9999999.0
	var unsealed: bool = is_core_unsealed()
	for pid in PART_ORDER:
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		if bool(p["destroyed"]):
			continue
		if bool(p["is_core"]) and not unsealed:
			continue
		var d2: float = ref_pos.distance_squared_to(Vector3(p["world_pos"]))
		if d2 < best_d2:
			best_d2 = d2
			best_id = pid
	return best_id


func _check_phase_transitions(vfx: VfxManager, audio: AudioManager) -> void:
	var hp_ratio: float = float(hp) / float(maxi(1, max_hp))
	var broken_outer: int = _count_destroyed_outer_parts()
	var want_ph: int = phase
	if broken_outer >= 4 and phase < 4:
		want_ph = 4
	elif (broken_outer >= 2 or hp_ratio <= 0.56) and phase < 3:
		want_ph = 3
	elif (broken_outer >= 1 or hp_ratio <= 0.78) and phase < 2:
		want_ph = 2

	if want_ph > phase and want_ph > pending_phase:
		_begin_phase_roar(want_ph, vfx, audio)


func _begin_phase_roar(target_ph: int, vfx: VfxManager, audio: AudioManager) -> void:
	pending_phase = target_ph
	invulnerable = true
	active_deathray_flag = false
	custom_air_override = false
	reset_all_part_poses()
	state = State.PHASE_ROAR
	sub_stage = 0
	state_timer = 0.32
	vel3 = Vector3.ZERO
	active_skill_label = "THĂNG HOA PHA " + str(target_ph) + "!"
	if vfx != null:
		vfx.trigger_hitstop(58)
		vfx.add_trauma(0.65)
		vfx.spawn_burst(get_combat_center_3d(), get_phase_color(), 22, 8.5, true)
	if audio != null:
		audio.play_sfx("boss_roar", 0.04, -1.5)


func _apply_phase_visuals() -> void:
	var mult: float = 1.68 if phase >= 4 else (1.42 if phase == 3 else (1.22 if phase == 2 else 1.0))
	touch_damage = scale_damage(int(round(float(base_unscaled_touch_dmg) * mult)))
	if visual != null:
		visual.forced_row = -1
		if visual.aura_light != null:
			visual.aura_light.light_color = get_phase_color()
			visual.aura_light.light_energy = 4.8 if phase >= 4 else (4.2 if phase == 3 else (3.9 if phase == 2 else 3.6))
		if visual.sprite_mat != null:
			if phase >= 4:
				visual.sprite_mat.set_shader_parameter("tint", Color(1.26, 1.12, 1.28, 1.0))
			elif phase == 3:
				visual.sprite_mat.set_shader_parameter("tint", Color(1.22, 1.16, 1.32, 1.0))
			elif phase == 2:
				visual.sprite_mat.set_shader_parameter("tint", Color(1.24, 1.18, 1.26, 1.0))
			else:
				visual.sprite_mat.set_shader_parameter("tint", Color(1.22, 1.20, 1.28, 1.0))
	if _head_visual != null:
		_head_visual.forced_row = -1
		if _head_visual.sprite_mat != null:
			_head_visual.sprite_mat.set_shader_parameter("tint", Color(1.30, 1.26, 1.34, 1.0))
		if _head_visual.aura_light != null:
			_head_visual.aura_light.light_color = get_phase_color()
			_head_visual.aura_light.light_energy = 2.4 if phase >= 4 else (1.9 if phase >= 2 else 1.4)


func _cap_total_hp_to(cap_hp: int) -> void:
	var cur: int = _recompute_total_hp()
	if cur <= cap_hp:
		hp = cur
		return
	var excess: int = cur - cap_hp
	for pid in ["wing_censer_left", "wing_censer_right", "claw_left_shackle", "claw_right_reaper", "heart_singularity_core"]:
		if excess <= 0:
			break
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var php: int = int(p["hp"])
		if php <= 0:
			continue
		var min_keep: int = 1 if bool(p["is_core"]) else 0
		var take_v: int = mini(excess, maxi(0, php - min_keep))
		p["hp"] = php - take_v
		excess -= take_v
		if int(p["hp"]) <= 0 and not bool(p["is_core"]):
			p["destroyed"] = true
	hp = _recompute_total_hp()


func force_phase_2() -> void:
	phase = 2
	pending_phase = 0
	invulnerable = false
	_cap_total_hp_to(int(round(float(max_hp) * 0.72)))
	_apply_phase_visuals()
	_update_part_labels()


func force_phase_3() -> void:
	phase = 3
	pending_phase = 0
	invulnerable = false
	_cap_total_hp_to(int(round(float(max_hp) * 0.50)))
	_apply_phase_visuals()
	_update_part_labels()


func force_phase_4() -> void:
	phase = 4
	pending_phase = 0
	invulnerable = false
	_cap_total_hp_to(int(round(float(max_hp) * 0.16)))
	_apply_phase_visuals()
	_update_part_labels()


func qa_shatter_parts_for_phase4(vfx: VfxManager) -> void:
	for sid in HAND_PART_IDS:
		if parts.has(sid):
			var sp: Dictionary = parts[sid]
			sp["hp"] = 0
			sp["destroyed"] = true
			if vfx != null:
				vfx.spawn_burst(Vector3(sp["world_pos"]), primary_color, 10, 6.0, true)
			_spawn_wraith_for_hand(sid, null, null)

	if parts.has("heart_singularity_core"):
		var kp: Dictionary = parts["heart_singularity_core"]
		kp["destroyed"] = false
		kp["hp"] = clampi(int(round(float(kp["max_hp"]) * 0.72)), 120, int(kp["max_hp"]))

	phase = 4
	pending_phase = 0
	invulnerable = false
	core_overheat_timer = 0.0
	_recompute_total_hp_and_max()
	_apply_phase_visuals()
	_snap_parts_to_targets()
	qa_position_wraiths_around(pos3 + Vector3(0.0, 0.0, 9.0))
	_update_part_labels()
	var vp: Viewport = get_viewport()
	_update_spine_chains(vp.get_camera_3d() if vp != null else null)


func force_pipeline(pipe_name: String, player_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> String:
	var low: String = pipe_name.strip_edges().to_lower()
	var pick: int = 1
	if low.is_valid_int():
		pick = clampi(int(low), 1, 22)
	elif low.begins_with("s") and low.substr(1).is_valid_int():
		pick = clampi(int(low.substr(1)), 1, 22)
	else:
		var found: bool = false
		for idx in range(1, 23):
			var lbl: String = get_skill_label(idx).to_lower()
			if lbl != "" and lbl.find(low) != -1:
				pick = idx
				found = true
				break
		if not found:
			pick = 1
	start_skill_by_id(pick, player_pos, vfx, audio)
	return active_skill_label


# ==============================================================================
# CINEMATIC SPAWN ENTRANCE & SUPERSONIC AERIAL BLITZ
# ==============================================================================

func begin_spawn_intro(vfx: VfxManager, audio: AudioManager) -> void:
	state = State.SPAWN_INTRO
	invulnerable = true
	active_deathray_flag = false
	custom_air_override = false
	air_height = 21.5
	vel3 = Vector3.ZERO
	_intro_timer = 0.0
	_intro_stage = 0
	_intro_pillars_spawned = 0
	_intro_hands_emerged = 0
	state_timer = 5.40
	skill_col = 6
	active_skill_label = "NGHI THỨC KHAI MỞ VỰC THẲM NHẬT THỰC"
	desired_scale = Vector3(0.28, 0.42, 1.0)
	_cur_scale = Vector3(0.28, 0.42, 1.0)
	afterimage_cd = 0.0

	# Cross all 4 Skeletal Hands tightly inside the dimensional rift cocoon
	var cocoon_locals: Dictionary = {
		"claw_left_shackle": Vector3(-2.0, 7.6, 2.2),
		"claw_right_reaper": Vector3(2.0, 7.6, 2.2),
		"wing_censer_left": Vector3(-2.2, 9.2, 2.0),
		"wing_censer_right": Vector3(2.2, 9.2, 2.0),
	}
	for pid in HAND_PART_IDS:
		if parts.has(pid):
			var p: Dictionary = parts[pid]
			p["use_world_target"] = false
			p["target_local"] = cocoon_locals[pid]
			p["lerp_rate"] = 12.0
			p["override_col_min"] = 5
			p["override_col_max"] = 7
			p["override_col"] = 6
			p["pose_time"] = 0.0

	_head_use_world_target = false
	_head_target_local = HEAD_HOME_OFFSET + Vector3(0.0, -1.0, 0.35)
	_head_lerp_rate = 10.0
	_head_override_col_min = 6
	_head_override_col_max = 7
	_head_override_col = 6
	_head_pose_time = 0.0

	_snap_parts_to_targets()

	if vfx != null:
		var gy_i: float = cur_world_map.get_ground_y(pos3.x, pos3.z) if cur_world_map != null else pos3.y
		vfx.spawn_nihilus_rift_portal(
			Vector3(pos3.x, gy_i + 15.8, pos3.z - 1.4),
			8.4,
			4.10,
			false,
			gy_i
		)
		vfx.spawn_ground_telegraph(
			Vector3(pos3.x, gy_i, pos3.z),
			18.5,
			4.10,
			primary_color,
			0,
			false,
			get_sigil_tex(),
			12.0
		)
		vfx.spawn_shockwave_ring(Vector3(pos3.x, gy_i, pos3.z), 28.0, secondary_color, 18.0, true)
		vfx.emit_cinematic_flash(Color("#b84cff"), 0.22, 0.42)
		vfx.add_trauma(0.55)
	if audio != null:
		audio.play_sfx("magic", -0.14, -1.5)


func _step_spawn_intro(delta: float, dir_p: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	_intro_timer += delta
	vel3 = Vector3.ZERO
	face_toward(dir_p)
	var gy_s: float = cur_world_map.get_ground_y(pos3.x, pos3.z) if cur_world_map != null else pos3.y

	if _intro_timer < 1.25:
		# STAGE 0 (0.00..1.25s): Grand Eclipse Ritual — 6 Hexagonal Cathedral Sky-Pillars Strike Down!
		var u0: float = clampf(_intro_timer / 1.25, 0.0, 1.0)
		var su0: float = u0 * u0 * (3.0 - 2.0 * u0)
		air_height = lerpf(21.5, 18.5, su0)
		desired_scale = Vector3(lerpf(0.28, 0.68, su0), lerpf(0.42, 0.88, su0), 1.0)
		skill_col = 6
		_head_override_col = 6
		while _intro_pillars_spawned < 6 and _intro_timer >= 0.14 + float(_intro_pillars_spawned) * 0.17:
			var ang_p: float = float(_intro_pillars_spawned) * (TAU / 6.0) + deg_to_rad(15.0)
			var p_spot := Vector3(pos3.x + cos(ang_p) * 12.6, gy_s, pos3.z + sin(ang_p) * 11.2)
			var p_col: Color = primary_color if _intro_pillars_spawned % 2 == 0 else secondary_color
			if vfx != null:
				vfx.spawn_nihilus_sky_pillar(p_spot, 2.5, 28.0, 3.65, p_col, false)
				vfx.spawn_shockwave_ring(p_spot, 12.0, p_col, 15.0, true)
				vfx.spawn_nihilus_debris_storm(p_spot + Vector3(0.0, 3.0, 0.0), 5, 8.2, gy_s, "feathers")
				vfx.add_trauma(0.22)
			if audio != null:
				audio.play_sfx("enemy_hit", -0.10 + float(_intro_pillars_spawned) * 0.04, -4.5)
			_intro_pillars_spawned += 1

	elif _intro_timer < 2.45:
		# STAGE 1 (1.25..2.45s): Central Heaven-to-Earth Eclipse Pillar + 4 X-Ray Hands Rip Open the Rift!
		if _intro_stage < 1:
			_intro_stage = 1
			active_skill_label = "TỨ ĐẠI CỐT THỦ XÉ TOẠC KHÔNG GIAN"
			if vfx != null:
				vfx.spawn_nihilus_sky_pillar(Vector3(pos3.x, gy_s, pos3.z - 1.5), 5.6, 30.0, 2.45, primary_color, false)
				vfx.spawn_shockwave_ring(Vector3(pos3.x, gy_s, pos3.z), 26.0, primary_color, 20.0, true)
				vfx.emit_cinematic_flash(Color("#ff2a68"), 0.24, 0.38)
				vfx.add_trauma(0.68)
			if audio != null:
				audio.play_sfx("boss_roar", -0.12, -1.5)

		var u1: float = clampf((_intro_timer - 1.25) / 1.20, 0.0, 1.0)
		var su1: float = u1 * u1 * (3.0 - 2.0 * u1)
		air_height = lerpf(18.5, 8.8, su1)
		desired_scale = Vector3(lerpf(0.68, 0.92, su1), lerpf(0.88, 1.18, su1), 1.0)
		skill_col = 7
		_head_override_col = 7

		var rip_offsets: Array[Vector3] = [
			Vector3(-4.2, 1.6, 2.8),
			Vector3(4.2, 1.6, 2.8),
			Vector3(-4.8, 2.4, 2.2),
			Vector3(4.8, 2.4, 2.2),
		]
		while _intro_hands_emerged < 4 and _intro_timer >= 1.30 + float(_intro_hands_emerged) * 0.24:
			var hid_e: String = HAND_PART_IDS[_intro_hands_emerged]
			set_part_pose(hid_e, rip_offsets[_intro_hands_emerged], 2, 12, 14.0)
			if vfx != null:
				var hwp_e: Vector3 = get_part_world_pos(hid_e)
				var hcol_e: Color = primary_color if _intro_hands_emerged % 2 == 0 else secondary_color
				vfx.spawn_nihilus_hypernova(hwp_e, 3.8, 0.85, hcol_e, Color("#ffd466"), false)
				vfx.spawn_nihilus_debris_storm(hwp_e, 7, 9.5, gy_s, "feathers")
				vfx.add_trauma(0.32)
			if audio != null:
				audio.play_sfx("boss_explode", 0.14, -4.0)
			_intro_hands_emerged += 1

		if afterimage_cd <= 0.0:
			afterimage_cd = 0.09
			spawn_afterimage(vfx, primary_color, 0.30)

	elif _intro_timer < 3.60:
		# STAGE 2 (2.45..3.60s): Meteor Plunge -> COLOSSAL 10-WING APOCALYPSE UNFURL!
		if _intro_timer < 2.72:
			var up: float = clampf((_intro_timer - 2.45) / 0.27, 0.0, 1.0)
			air_height = lerpf(8.8, 2.6, up * up)
			desired_scale = Vector3(0.84, 1.24, 1.0)
			skill_col = 7
			if afterimage_cd <= 0.0:
				afterimage_cd = 0.05
				spawn_afterimage(vfx, primary_color, 0.26)
		else:
			if _intro_stage < 2:
				_intro_stage = 2
				air_height = 2.6
				active_skill_label = "GIÁNG LÂM THẬP DỰC THIÊN THẦN SA NGÃ!"
				var cc2: Vector3 = get_combat_center_3d()
				if vfx != null:
					vfx.emit_cinematic_flash(Color("#ff3870"), 0.30, 0.52)
					vfx.trigger_hitstop(68)
					vfx.add_trauma(0.96)
					vfx.spawn_nihilus_godray_crown(cc2 + Vector3(0.0, 0.4, -1.5), 11.2, 1.65, primary_color, Color("#ffd466"))
					vfx.spawn_nihilus_hypernova(cc2 + Vector3(0.0, -1.0, -1.1), 5.4, 1.30, primary_color, Color("#ffd466"), true)
					vfx.spawn_shockwave_ring(Vector3(pos3.x, gy_s, pos3.z), 34.0, primary_color, 22.0, true)
					vfx.spawn_shockwave_ring(Vector3(pos3.x, gy_s, pos3.z), 25.0, Color("#ffd466"), 17.5, true)
					vfx.spawn_shockwave_ring(Vector3(pos3.x, gy_s, pos3.z), 17.0, secondary_color, 13.5, true)
					vfx.spawn_nihilus_debris_storm(cc2 + Vector3(0.0, 1.2, 0.0), 42, 14.0, gy_s, "feathers")
				if audio != null:
					audio.play_sfx("boss_roar", 0.02, -0.5)
					audio.play_sfx("boss_explode", 0.06, -2.0)

				var flare_offs: Dictionary = {
					"claw_left_shackle": Vector3(-2.6, 1.2, 1.6),
					"claw_right_reaper": Vector3(2.6, 1.2, 1.6),
					"wing_censer_left": Vector3(-3.0, 1.8, 1.2),
					"wing_censer_right": Vector3(3.0, 1.8, 1.2),
				}
				for pid in HAND_PART_IDS:
					if parts.has(pid):
						set_part_pose(pid, flare_offs[pid], 2, 0, 14.0)
				set_part_pose("head_crown_eye", Vector3(0.0, 1.25, 0.65), 2, 0, 12.0)

			var u2: float = clampf((_intro_timer - 2.72) / 0.88, 0.0, 1.0)
			skill_col = 9 + mini(3, int(floor(u2 * 4.0)))
			desired_scale = Vector3(lerpf(1.18, 1.04, u2), lerpf(0.92, 1.04, u2), 1.0)
			if afterimage_cd <= 0.0:
				afterimage_cd = 0.14
				spawn_afterimage(vfx, secondary_color, 0.28)

	elif _intro_timer < 4.65:
		# STAGE 3 (3.60..4.65s): Forging the 4-Hand Chest Seal with Harmless Pixel-2D3D Seal Rays!
		if _intro_stage < 3:
			_intro_stage = 3
			active_skill_label = "TỨ ẤN XIỀNG XÍCH KHÓA TÂM NGỰC"
			var core_p_i: Vector3 = get_part_world_pos("heart_singularity_core")
			if vfx != null:
				for h_idx in range(HAND_PART_IDS.size()):
					var hp_i: Vector3 = get_part_world_pos(HAND_PART_IDS[h_idx])
					var beam_c: Color = Color("#b84cff") if h_idx % 2 == 0 else Color("#ffd466")
					vfx.spawn_colossal_deathray(
						"intro_seal_" + str(h_idx),
						hp_i,
						core_p_i,
						1.35,
						0.96,
						0.0,
						beam_c,
						Color("#fff6dc"),
						0
					)
				vfx.spawn_nihilus_godray_crown(core_p_i, 4.8, 1.05, Color("#ffd466"), secondary_color)
				vfx.spawn_burst(core_p_i, Color("#ffd466"), 22, 8.2, true)
				vfx.spawn_floating_text(
					pos3 + Vector3(0.0, 16.4 + air_height, 0.0),
					"★ PHÁ HỦY 4 TAY ĐỂ MỞ PHONG ẤN LÕI CHÍNH! ★",
					Color("#ffe066"),
					1.46
				)
			if audio != null:
				audio.play_sfx("magic", 0.04, -1.5)
			for pid in HAND_PART_IDS:
				set_part_pose(pid, Vector3.ZERO, 2, 0, 8.5)
			set_part_pose("head_crown_eye", Vector3(0.0, 0.45, 0.25), 2, 0, 8.5)
		else:
			var core_p_live: Vector3 = get_part_world_pos("heart_singularity_core")
			if vfx != null:
				for h_idx2 in range(HAND_PART_IDS.size()):
					vfx.update_colossal_deathray_pose("intro_seal_" + str(h_idx2), get_part_world_pos(HAND_PART_IDS[h_idx2]), core_p_live)

		skill_col = 11
		desired_scale = Vector3.ONE

	else:
		# STAGE 4 (4.65..5.40s): Final Apocalypse Battle Roar -> Combat Start!
		if _intro_stage < 4:
			_intro_stage = 4
			active_skill_label = "TUYÊN ÁN HƯ VÔ — KHAI CHIẾN!"
			if vfx != null:
				vfx.spawn_shockwave_ring(Vector3(pos3.x, gy_s, pos3.z), 30.0, Color("#ffd466"), 24.0, true)
				vfx.spawn_nihilus_debris_storm(get_combat_center_3d(), 14, 10.5, gy_s, "feathers")
				vfx.add_trauma(0.55)
			if audio != null:
				audio.play_sfx("boss_roar", 0.06, -1.5)
		skill_col = 12
		desired_scale = Vector3.ONE
		if _intro_timer >= 5.40:
			invulnerable = false
			skill_col = -1
			desired_scale = Vector3.ONE
			reset_all_part_poses()
			state = State.STALK
			state_timer = 0.32
			active_skill_label = "ÁP SÁT HƯ VÔ"


func _begin_aerial_blitz(focus_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	state = State.AERIAL_BLITZ
	_blitz_duration = randf_range(0.38, 0.50)
	state_timer = _blitz_duration
	_blitz_elapsed = 0.0

	var to_f := Vector3(focus_pos.x - pos3.x, 0.0, focus_pos.z - pos3.z)
	var f_dir: Vector3 = to_f.normalized() if to_f.length_squared() > 0.01 else Vector3.FORWARD
	var flank_sgn: float = 1.0 if randf() < 0.5 else -1.0
	var perp_f := Vector3(-f_dir.z, 0.0, f_dir.x) * flank_sgn
	var dest_raw: Vector3 = focus_pos + perp_f * randf_range(9.0, 13.0) - f_dir * randf_range(3.5, 7.5)
	_blitz_target = clamp_arena(dest_raw, 6.5)
	var b_vec := Vector3(_blitz_target.x - pos3.x, 0.0, _blitz_target.z - pos3.z)
	_blitz_dir = b_vec.normalized() if b_vec.length_squared() > 0.01 else f_dir

	skill_col = 13
	active_skill_label = "LƯỚT SIÊU THANH KHÔNG TRUNG!"
	afterimage_cd = 0.0

	for pid in HAND_PART_IDS:
		if is_part_alive(pid):
			var side_x: float = -1.8 if (pid == "claw_left_shackle" or pid == "wing_censer_left") else 1.8
			set_part_pose(pid, Vector3(side_x, -0.8, -2.6), 1, 6, 18.0)
	set_part_pose("head_crown_eye", Vector3(0.0, -0.35, 1.35), 2, 13, 18.0)

	if vfx != null:
		vfx.spawn_shockwave_ring(pos3 + Vector3(0.0, air_height * 0.4, 0.0), 15.0, get_phase_color(), 22.0, true)
		vfx.spawn_dash_ring(pos3 + Vector3(0.0, 6.4 + air_height, 0.0), atan2(_blitz_dir.x, _blitz_dir.z), get_phase_color())
	if audio != null:
		audio.play_sfx("swing", 0.06, -2.0)


# ==============================================================================
# SKILL DISPATCH, COMBAT HELPERS & LIMB KINEMATICS (USED BY BossSkillsNihilus)
# ==============================================================================

func get_skill_label(sk_id: int) -> String:
	return BossSkillsNihilus.get_skill_label(sk_id)


func get_part_world_pos(part_id: String) -> Vector3:
	if part_id == "head_crown_eye":
		return _head_world_pos
	if parts.has(part_id):
		return Vector3(parts[part_id]["world_pos"])
	return get_combat_center_3d()


func is_part_alive(part_id: String) -> bool:
	if part_id == "head_crown_eye":
		return not is_defeated
	if not parts.has(part_id):
		return false
	return not bool(parts[part_id]["destroyed"]) and int(parts[part_id]["hp"]) > 0


func _apply_head_anim_override(anim_row: int, anim_col: int) -> void:
	_head_pose_time = 0.0
	if anim_row < 0:
		_head_override_col_min = -1
		_head_override_col_max = -1
	elif anim_row == 0:
		_head_override_col_min = 0
		_head_override_col_max = 5
	elif anim_row == 1:
		_head_override_col_min = 6
		_head_override_col_max = 8
	else:
		_head_override_col_min = 9
		_head_override_col_max = 12

	if anim_col > 0:
		if anim_col >= 8:
			_head_override_col = clampi(anim_col, 0, 14)
		elif _head_override_col_min >= 0:
			var frac: float = clampf(float(anim_col) / 7.0, 0.0, 1.0)
			_head_override_col = int(round(lerpf(float(_head_override_col_min), float(_head_override_col_max), frac)))
		else:
			_head_override_col = clampi(int(round(float(anim_col) * 14.0 / 7.0)), 0, 14)
	else:
		_head_override_col = -1


func _apply_hand_anim_override(p: Dictionary, anim_row: int, anim_col: int) -> void:
	if bool(p["is_core"]):
		# Core columns are strictly governed by 4-hand seal progress (0..5 / 6..9 / 10..14 / 15)
		p["cast_pulse"] = maxf(float(p["cast_pulse"]), 0.85 if anim_row >= 1 else 0.0)
		return
	p["pose_time"] = 0.0
	if anim_row >= 1:
		p["cast_pulse"] = 1.0
	var cmin: int = -1
	var cmax: int = -1
	if anim_row == 0:
		cmin = 0
		cmax = 4
	elif anim_row == 1:
		cmin = 5
		cmax = 11
	elif anim_row >= 2:
		cmin = 12
		cmax = 14
	p["override_col_min"] = cmin
	p["override_col_max"] = cmax

	if anim_col > 0:
		if anim_col >= 8:
			p["override_col"] = clampi(anim_col, 0, 14)
		elif cmin >= 0:
			var frac: float = clampf(float(anim_col) / 7.0, 0.0, 1.0)
			p["override_col"] = int(round(lerpf(float(cmin), float(cmax), frac)))
		else:
			p["override_col"] = clampi(int(round(float(anim_col) * 14.0 / 7.0)), 0, 14)
	else:
		p["override_col"] = -1


func set_part_pose(part_id: String, local_offset: Vector3, anim_row: int = -1, anim_col: int = -1, lerp_rate: float = 7.5) -> void:
	if part_id == "head_crown_eye":
		_head_use_world_target = false
		_head_target_local = HEAD_HOME_OFFSET + local_offset
		_head_lerp_rate = maxf(1.0, lerp_rate)
		_apply_head_anim_override(anim_row, anim_col)
		return
	if not parts.has(part_id):
		return
	var p: Dictionary = parts[part_id]
	p["use_world_target"] = false
	p["target_local"] = Vector3(p["home_offset"]) + local_offset
	p["lerp_rate"] = maxf(1.0, lerp_rate)
	if not bool(p["destroyed"]):
		_apply_hand_anim_override(p, anim_row, anim_col)


func set_part_world_target(part_id: String, world_p: Vector3, anim_row: int = -1, anim_col: int = -1, lerp_rate: float = 7.5) -> void:
	if part_id == "head_crown_eye":
		_head_use_world_target = true
		_head_target_world = world_p
		_head_lerp_rate = maxf(1.0, lerp_rate)
		_apply_head_anim_override(anim_row, anim_col)
		return
	if not parts.has(part_id):
		return
	var p: Dictionary = parts[part_id]
	p["use_world_target"] = true
	p["target_world"] = world_p
	p["lerp_rate"] = maxf(1.0, lerp_rate)
	if not bool(p["destroyed"]):
		_apply_hand_anim_override(p, anim_row, anim_col)


func reset_all_part_poses() -> void:
	_head_use_world_target = false
	_head_target_local = HEAD_HOME_OFFSET
	_head_lerp_rate = 13.5
	_head_override_col = -1
	_head_override_col_min = -1
	_head_override_col_max = -1

	for pid in PART_ORDER:
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		p["use_world_target"] = false
		p["target_local"] = Vector3(p["home_offset"])
		p["lerp_rate"] = 12.5
		if not bool(p["destroyed"]):
			p["override_col"] = -1
			p["override_col_min"] = -1
			p["override_col_max"] = -1


func pace() -> float:
	var base_p: float = 0.36 if phase >= 4 else (0.46 if phase == 3 else (0.56 if phase == 2 else 0.68))
	return base_p * mp_pace_mult


func skill_speed_mult() -> float:
	return 1.56 if phase >= 4 else (1.48 if phase == 3 else (1.40 if phase == 2 else 1.34))


func dmg(mult: float = 0.85) -> int:
	return maxi(8, int(round(float(touch_damage) * mult)))


func pcol() -> Color:
	return get_phase_color()


func clamp_arena(p: Vector3, margin: float = 2.8) -> Vector3:
	var lim: float = World3DMap.WORLD_BOUND - margin
	return Vector3(clampf(p.x, -lim, lim), p.y, clampf(p.z, -lim, lim))


func face_toward(dir: Vector3) -> void:
	if visual != null and Vector2(dir.x, dir.z).length_squared() > 0.0004:
		visual.facing_yaw = atan2(dir.x, dir.z)


func muzzle_3d(y_extra: float = 0.0) -> Vector3:
	return get_part_world_pos("heart_singularity_core") + Vector3(0.0, y_extra, 0.0)


func aim_vel(from_p: Vector3, target_p: Vector3, speed: float, y_bias: float = 0.85, spread_rad: float = 0.0) -> Vector3:
	var d := Vector3(target_p.x - from_p.x, (target_p.y + y_bias) - from_p.y, target_p.z - from_p.z)
	if d.length_squared() < 0.001:
		d = Vector3(0.0, 0.0, 1.0)
	var dir_n: Vector3 = d.normalized()
	if absf(spread_rad) > 0.0001:
		dir_n = dir_n.rotated(Vector3.UP, spread_rad).normalized()
	return dir_n * (speed * skill_speed_mult())


func emit_proj(
	out: Array[Dictionary],
	pos: Vector3,
	vel: Vector3,
	dmg_val: int,
	col: Color,
	piercing: bool = false,
	sc: float = 1.62,
	kin: Dictionary = {},
	life: float = 3.2
) -> void:
	var sheet: String = String(kin.get("vfx_sheet", get_proj_sheet()))
	out.append({
		"type": "spawn_wave" if piercing else "spawn_orb",
		"pos": pos,
		"vel": vel,
		"damage": maxi(1, dmg_val),
		"color": col,
		"scale": sc,
		"vfx_sheet": sheet,
		"kin": kin,
		"lifetime": life,
	})


func emit_radial_3d(
	out: Array[Dictionary],
	origin: Vector3,
	target_p: Vector3,
	count: int,
	speed: float,
	dmg_val: int,
	col: Color,
	base_ang: float = 0.0,
	piercing: bool = false,
	sc: float = 1.56,
	kin_mode: String = "straight"
) -> void:
	if count <= 0:
		return
	var to_t: Vector3 = (target_p + Vector3(0.0, 0.85, 0.0)) - origin
	var horiz_d: float = maxf(1.5, Vector2(to_t.x, to_t.z).length())
	var center_pitch: float = clampf(atan2(to_t.y, horiz_d), -0.95, 0.95)
	var is_air: bool = absf(to_t.y) > 1.15
	var kin_d: Dictionary = {} if kin_mode == "straight" else {"mode": kin_mode}
	var eff_spd: float = speed * skill_speed_mult()
	for i in range(count):
		var a: float = base_ang + float(i) * (TAU / float(count))
		var p_off: float = [-0.20, 0.0, 0.22][i % 3] if is_air else 0.0
		var pitch_i: float = clampf(center_pitch + p_off, -1.05, 1.05)
		var cp: float = cos(pitch_i)
		var vel := Vector3(cos(a) * cp * eff_spd, sin(pitch_i) * eff_spd, sin(a) * cp * eff_spd)
		emit_proj(out, origin, vel, dmg_val, col, piercing, sc, kin_d, 3.2)


func emit_slam_3d(
	out: Array[Dictionary],
	center: Vector3,
	radius: float,
	dmg_val: int,
	is_sphere_3d: bool = false,
	height_max: float = 2.4
) -> void:
	out.append({
		"type": "slam_aoe",
		"center": center,
		"radius": radius,
		"damage": maxi(1, dmg_val),
		"height_max": radius if is_sphere_3d else height_max,
		"is_sphere_3d": is_sphere_3d,
	})


func emit_pull_push_3d(
	out: Array[Dictionary],
	center: Vector3,
	radius: float,
	strength: float,
	vertical_mult: float = 0.65
) -> void:
	out.append({
		"type": "pull_push",
		"center": center,
		"radius": radius,
		"strength": strength,
		"vertical_mult": vertical_mult,
	})


func emit_cc(
	out: Array[Dictionary],
	cc_type: String,
	duration: float,
	anchor: Vector3,
	radius: float = 16.0
) -> void:
	out.append({
		"type": "apply_cc",
		"cc_type": cc_type,
		"duration": duration,
		"anchor": anchor,
		"radius": radius,
	})


func spawn_beam(
	vfx: VfxManager,
	from_p: Vector3,
	to_p: Vector3,
	width: float,
	duration: float,
	col: Color,
	dmg_val: int = 0
) -> void:
	if vfx != null:
		vfx.spawn_hazard_lane(from_p, to_p, width, duration, col, dmg_val)


func spawn_sigil(
	vfx: VfxManager,
	world_map: World3DMap,
	spot: Vector3,
	radius: float,
	duration: float,
	col: Color,
	dmg_val: int,
	erupt_pillar: bool = true,
	pillar_h: float = 7.4
) -> void:
	if vfx == null:
		return
	var cl: Vector3 = clamp_arena(spot, 2.5)
	if world_map != null:
		cl.y = world_map.get_ground_y(cl.x, cl.z)
	vfx.spawn_ground_telegraph(cl, radius, duration, col, dmg_val, erupt_pillar, get_sigil_tex(), pillar_h)


func spawn_aerial_aoe(
	vfx: VfxManager,
	center: Vector3,
	radius: float,
	dur: float,
	col: Color,
	raw_dmg: int
) -> void:
	if vfx == null:
		return
	var cl: Vector3 = clamp_arena(center, 2.5)
	var gy: float = cur_world_map.get_ground_y(cl.x, cl.z) if cur_world_map != null else (pos3.y if absf(pos3.y) <= 1.25 else 0.0)
	cl.y = clampf(maxf(cl.y, gy + maxf(1.35, radius * 0.45)), gy + 1.35, gy + 18.0)
	var dmg_scaled: int = scale_damage(raw_dmg) if raw_dmg > 0 else 0
	if vfx.has_method("spawn_nihilus_pixel_doom_sphere"):
		vfx.call("spawn_nihilus_pixel_doom_sphere", cl, radius, dur, col, dmg_scaled, gy, get_sigil_tex())
	else:
		vfx.spawn_aerial_sphere_aoe(cl, radius, dur, col, dmg_scaled, gy)


func spawn_afterimage(vfx: VfxManager, tint_override: Color = Color(0.0, 0.0, 0.0, 0.0), max_life: float = 0.28) -> void:
	if vfx == null or _albedo_sheet == null:
		return
	var tcol: Color = tint_override if tint_override.a > 0.01 else get_phase_color()
	vfx.spawn_boss_afterimage(
		_albedo_sheet,
		16,
		24,
		last_col,
		last_row,
		pos3 + Vector3(0.0, air_height, 0.0),
		quad_y_base,
		torso_quad_size,
		last_cam_yaw,
		tcol,
		max_life,
		_cur_scale,
		last_cam_tilt_x
	)


func finish_skill(next_stalk_sec: float = 0.85) -> void:
	state = State.STALK
	sub_stage = 0
	sub_step = 0
	step_cd = 0.0
	active_deathray_flag = false
	custom_air_override = false
	skill_col = -1
	desired_scale = Vector3.ONE
	reset_all_part_poses()
	active_skill_label = "ÁP SÁT HƯ VÔ"
	state_timer = maxf(0.16, next_stalk_sec * 0.65) * pace()


func _choose_next_skill() -> int:
	var min_sk: int = 1
	var max_sk: int = 6
	if phase >= 4:
		min_sk = 7
		max_sk = 22
	elif phase == 3:
		min_sk = 1
		max_sk = 18
	elif phase == 2:
		min_sk = 1
		max_sk = 12

	var mem_len: int = 6 if max_sk >= 18 else (4 if max_sk >= 12 else 2)
	var pool: Array[int] = []
	for sk in range(min_sk, max_sk + 1):
		if recent_skills.has(sk):
			continue
		pool.append(sk)
		if phase >= 4 and sk >= 18:
			pool.append(sk)
		elif phase == 3 and sk >= 13:
			pool.append(sk)
		elif phase == 2 and sk >= 7:
			pool.append(sk)
	if pool.is_empty():
		for sk2 in range(min_sk, max_sk + 1):
			pool.append(sk2)
	var pick: int = pool[randi() % pool.size()]
	recent_skills.append(pick)
	while recent_skills.size() > mem_len:
		recent_skills.remove_at(0)
	return pick


func start_skill_by_id(p_sk: int, player_pos: Vector3, _vfx: VfxManager, _audio: AudioManager) -> void:
	state = State.EXECUTE_SKILL
	skill_id = clampi(p_sk, 1, 22)
	sub_stage = 0
	sub_step = 0
	step_cd = 0.0
	state_timer = 0.0
	active_deathray_flag = false
	custom_air_override = false
	skill_col = -1
	desired_scale = Vector3.ONE
	skill_pts.clear()
	skill_floats.clear()
	reset_all_part_poses()

	var focus_p: Vector3 = get_primary_target_pos(player_pos)
	var to_p := Vector3(focus_p.x - pos3.x, 0.0, focus_p.z - pos3.z)
	aim_dir = to_p.normalized() if to_p.length_squared() > 0.001 else Vector3.FORWARD
	target_pos = Vector3(focus_p.x, focus_p.y, focus_p.z)
	spiral_angle = atan2(aim_dir.z, aim_dir.x)
	face_toward(aim_dir)
	active_skill_label = get_skill_label(skill_id)


# ==============================================================================
# CATACLYSMIC 4-ACT DEFEAT BODY-COLLAPSE & PER-FRAME STEPPING
# ==============================================================================

func begin_defeat_sequence(vfx: VfxManager, audio: AudioManager) -> void:
	if is_defeated:
		return
	active_deathray_flag = false
	core_overheat_timer = 0.0
	invulnerable = false
	_defeat_hand_fallen.clear()
	_defeat_hand_vel_y.clear()
	_defeat_hand_crashed.clear()
	_defeat_spine_scatter.clear()
	_defeat_body_crashed = false
	_defeat_body_vy = 0.0
	_defeat_head_vy = 0.0
	_defeat_act = 0
	_defeat_final_nova_done = false
	_defeat_pillars_spawned = 0
	_defeat_portal_spawned = false

	for pid in PART_ORDER:
		if parts.has(pid):
			parts[pid]["hp"] = 0
			parts[pid]["destroyed"] = true
			if _part_labels.has(pid) and _part_labels[pid] != null:
				(_part_labels[pid] as Label3D).visible = false

	# Snapshot spine chain segment positions for Act II vertebra snap-and-scatter physics
	for c_idx in range(_spine_chains.size()):
		var ch: Dictionary = _spine_chains[c_idx]
		var segs: Array = ch["segs"]
		var seg_states: Array[Dictionary] = []
		for si in range(segs.size()):
			var mi: MeshInstance3D = segs[si] as MeshInstance3D
			var lp: Vector3 = mi.position if mi != null else Vector3.ZERO
			seg_states.append({
				"pos": lp,
				"vel": Vector3.ZERO,
				"detached": false,
			})
		_defeat_spine_scatter.append(seg_states)

	# Collapse ALL Invincible Hand Wraiths inward toward the Chest Core in 4 rhythmic beats!
	var core_c3: Vector3 = get_combat_center_3d()
	for w in spawned_wraiths:
		if w != null and is_instance_valid(w):
			w.begin_collapse_toward(core_c3)

	defeat_duration = 8.60
	super.begin_defeat_sequence(vfx, audio)

	if vfx != null:
		var gy_0: float = cur_world_map.get_ground_y(pos3.x, pos3.z) if cur_world_map != null else pos3.y
		vfx.trigger_hitstop(85)
		vfx.add_trauma(0.92)
		vfx.emit_cinematic_flash(Color("#ff4478"), 0.30, 0.48)
		vfx.spawn_nihilus_godray_crown(core_c3, 8.6, 1.85, primary_color, Color("#ffd466"))
		vfx.spawn_nihilus_hypernova(core_c3, 6.2, 1.15, primary_color, Color("#ffd466"), true)
		vfx.spawn_nihilus_debris_storm(core_c3, 20, 11.5, gy_0, "feathers")
		vfx.spawn_floating_text(
			pos3 + Vector3(0.0, 16.8 + air_height, 0.0),
			"★ LÕI CHÍNH ĐÃ VỠ — KHẢI HUYỀN HƯ VÔ SỤP ĐỔ! ★",
			Color("#ffe878"),
			1.52
		)


func _step_nihilus_collapse_defeat(
	delta: float,
	world_map: World3DMap,
	cam: Camera3D,
	sun_dir: Vector3,
	vfx: VfxManager,
	audio: AudioManager
) -> Array[Dictionary]:
	var dt: float = maxf(0.0, delta)
	defeat_timer += dt
	anim_time += dt

	var gy: float = world_map.get_ground_y(defeat_origin.x, defeat_origin.z) if world_map != null else defeat_origin.y
	var glow_c: Color = primary_color.lightened(0.24)
	var yaw: float = visual.facing_yaw if visual != null else 0.0

	# Step collapsing Invincible Hand Wraiths (they emit no hostile actions in collapse mode)
	var dummy_actions: Array[Dictionary] = []
	var core_c3: Vector3 = get_combat_center_3d()
	for w in spawned_wraiths:
		if w != null and is_instance_valid(w) and not w.collapse_finished:
			w.collapse_target = core_c3
			w.step_wraith(dt, [], core_c3, world_map, cam, sun_dir, vfx, audio, self, dummy_actions)

	var diss: float = 0.0
	var body_sc := Vector3.ONE
	var body_emi: float = 2.8
	var core_sc_mult: float = 1.0
	var core_flash: float = hit_flash

	if defeat_timer < 1.75:
		# ACT I (0.00..1.75s): Chest Core violently pulsates with 17m God-Ray Crown, chain hypernovas
		# rip across ribcage & wings, and 4 Invincible Hand Wraiths spiral inward in 4-beat impacts!
		var u1: float = clampf(defeat_timer / 1.75, 0.0, 1.0)
		var jx: float = round(sin(defeat_timer * 50.0) * 6.5) / 32.0
		var jz: float = round(cos(defeat_timer * 42.0) * 4.0) / 32.0
		pos3 = Vector3(defeat_origin.x + jx, lerpf(pos3.y, gy, minf(1.0, dt * 8.0)), defeat_origin.z + jz)
		defeat_roll_z = sin(defeat_timer * 24.0) * 0.08
		body_sc = Vector3(1.0 + sin(defeat_timer * 34.0) * 0.07, 1.0 - sin(defeat_timer * 34.0) * 0.07, 1.0)
		hit_flash = 0.45 + 0.50 * absf(sin(defeat_timer * 26.0))
		core_sc_mult = lerpf(1.12, 1.48, absf(sin(defeat_timer * 18.0)))
		core_flash = 0.78 + 0.22 * u1
		body_emi = 3.0 + u1 * 1.1

		defeat_fx_cd -= dt
		if defeat_fx_cd <= 0.0:
			defeat_fx_cd = 0.14
			if vfx != null:
				var off_e := Vector3(randf_range(-5.2, 5.2), randf_range(4.2, 13.8), randf_range(-1.8, 2.2))
				var c_e: Color = Color("#ffd466") if int(floor(defeat_timer * 9.0)) % 3 == 0 else (secondary_color if int(floor(defeat_timer * 9.0)) % 2 == 0 else primary_color)
				vfx.spawn_nihilus_hypernova(pos3 + off_e, randf_range(2.8, 4.2), 0.78, c_e, Color("#ffd466"), false)
				vfx.add_trauma(0.18)
			if audio != null:
				audio.play_sfx("enemy_hit", 0.18, -5.5)

		_update_spine_chains(cam)

	elif defeat_timer < 3.85:
		# ACT II (1.75..3.85s): Sequential 4-Hand Severing + Bone/Gold Rib Debris + 36-Vertebrae Scatter
		# + Colossal 30m Winged Body & Hooded Skull CRASH thunderously into the arena floor!
		if _defeat_act < 1:
			_defeat_act = 1
			_defeat_body_vy = -1.2
			if vfx != null:
				vfx.add_trauma(0.70)
			if audio != null:
				audio.play_sfx("boss_roar", -0.22, -2.0)

		var u2: float = clampf((defeat_timer - 1.75) / 2.10, 0.0, 1.0)
		var j2: float = round(sin(defeat_timer * 36.0) * 3.8 * (1.0 - u2 * 0.35)) / 32.0
		pos3 = Vector3(defeat_origin.x + j2, gy, defeat_origin.z)

		# Body holds trembling lift briefly until 2.35s, then buckles and slams into the ground!
		if defeat_timer >= 2.35:
			_defeat_body_vy -= 17.5 * dt
			air_height = maxf(-1.6, air_height + _defeat_body_vy * dt)
		var u_fall: float = clampf((defeat_timer - 2.35) / 1.10, 0.0, 1.0)
		body_sc = Vector3(lerpf(1.02, 1.20, u_fall), lerpf(0.96, 0.66, u_fall), 1.0)
		defeat_roll_z = lerpf(defeat_roll_z, deg_to_rad(15.0), minf(1.0, dt * 3.8))
		diss = lerpf(0.0, 0.08, u2)
		hit_flash = 0.28 + 0.38 * u2
		body_emi = 2.6

		if air_height <= -1.55 and not _defeat_body_crashed:
			_defeat_body_crashed = true
			if vfx != null:
				vfx.emit_cinematic_flash(Color("#ff2a68"), 0.26, 0.42)
				vfx.add_trauma(1.0)
				vfx.spawn_nihilus_hypernova(pos3 + Vector3(0.0, 3.2, 0.0), 7.2, 1.15, primary_color, Color("#ffd466"), true)
				vfx.spawn_shockwave_ring(pos3, 36.0, primary_color, 22.0, true)
				vfx.spawn_shockwave_ring(pos3, 28.0, Color("#ffd466"), 17.0, true)
				vfx.spawn_shockwave_ring(pos3, 20.0, secondary_color, 13.5, true)
				vfx.spawn_nihilus_debris_storm(pos3 + Vector3(0.0, 3.5, 0.0), 28, 13.5, gy, "mixed")
			if audio != null:
				audio.play_sfx("boss_explode", 0.0, -0.8)

		# Sequential 4-Hand & 36-Vertebrae Spine-Chain Collapse at 1.85s, 2.25s, 2.65s, 3.05s
		for hi in range(HAND_PART_IDS.size()):
			var h_pid: String = HAND_PART_IDS[hi]
			if not parts.has(h_pid):
				continue
			if defeat_timer >= HAND_DROP_TIMES[hi] and not bool(_defeat_hand_fallen.get(h_pid, false)):
				_defeat_hand_fallen[h_pid] = true
				_defeat_hand_vel_y[h_pid] = -2.4
				var h_wp: Vector3 = Vector3(parts[h_pid]["world_pos"])
				if vfx != null:
					vfx.spawn_nihilus_hypernova(h_wp, 4.8, 0.95, primary_color if hi % 2 == 0 else secondary_color, Color("#ffd466"), false)
					vfx.spawn_nihilus_debris_storm(h_wp, 12, 11.0, gy, "bones")
					vfx.add_trauma(0.36)
				if audio != null:
					audio.play_sfx("boss_explode", 0.14, -3.5)
				if hi < _defeat_spine_scatter.size():
					var seg_list: Array = _defeat_spine_scatter[hi]
					for si in range(seg_list.size()):
						var sd: Dictionary = seg_list[si]
						sd["detached"] = true
						sd["vel"] = Vector3(
							randf_range(-6.2, 6.2),
							randf_range(3.0, 7.6),
							randf_range(-5.0, 5.0)
						)

			if bool(_defeat_hand_fallen.get(h_pid, false)):
				var p_h: Dictionary = parts[h_pid]
				var wp_h: Vector3 = Vector3(p_h["world_pos"])
				var vy_h: float = float(_defeat_hand_vel_y.get(h_pid, 0.0)) - 26.0 * dt
				_defeat_hand_vel_y[h_pid] = vy_h
				wp_h.y += vy_h * dt
				var floor_h: float = gy + 1.0
				if wp_h.y <= floor_h:
					wp_h.y = floor_h
					_defeat_hand_vel_y[h_pid] = 0.0
					if not bool(_defeat_hand_crashed.get(h_pid, false)):
						_defeat_hand_crashed[h_pid] = true
						if vfx != null:
							vfx.spawn_burst(wp_h, primary_color, 18, 9.0, true)
							vfx.spawn_shockwave_ring(Vector3(wp_h.x, gy, wp_h.z), 16.0, primary_color, 18.0, true)
							vfx.spawn_nihilus_sky_pillar(Vector3(wp_h.x, gy, wp_h.z), 2.2, 16.5, 1.15, primary_color if hi % 2 == 0 else secondary_color, true)
							vfx.add_trauma(0.36)
						if audio != null:
							audio.play_sfx("boss_explode", 0.08, -3.0)
				p_h["world_pos"] = wp_h

		_step_defeat_spine_scatter(dt, gy, cam, 1.0)

	elif defeat_timer < 5.85:
		# ACT III (3.85..5.85s): Agonizing Ground Meltdown + 8 Octagonal 28m Apocalypse Sky-Pillars!
		if _defeat_act < 2:
			_defeat_act = 2
			air_height = -1.6
			defeat_fx_cd = 0.06
			for h_pid2 in HAND_PART_IDS:
				if parts.has(h_pid2):
					var wp2: Vector3 = Vector3(parts[h_pid2]["world_pos"])
					wp2.y = gy + 1.0
					parts[h_pid2]["world_pos"] = wp2
		var u3: float = clampf((defeat_timer - 3.85) / 2.00, 0.0, 1.0)
		var sh3: float = round(sin(defeat_timer * 44.0) * 3.4) / 32.0
		pos3 = Vector3(defeat_origin.x + sh3, gy, defeat_origin.z)
		air_height = -1.6
		body_sc = Vector3(1.20, 0.66, 1.0)
		defeat_roll_z = deg_to_rad(15.0) + sin(defeat_timer * 20.0) * 0.05
		diss = lerpf(0.08, 0.62, u3)
		hit_flash = lerpf(0.36, 0.88, u3)
		body_emi = 2.9 + u3 * 1.6

		# Erupt 8 Octagonal 28m Sky-Piercing Apocalypse Pillars sequentially around fallen body!
		while _defeat_pillars_spawned < 8 and defeat_timer >= 3.92 + float(_defeat_pillars_spawned) * 0.22:
			var p_ang: float = float(_defeat_pillars_spawned) * (TAU / 8.0) + deg_to_rad(22.5)
			var p_pos := Vector3(defeat_origin.x + cos(p_ang) * 10.8, gy, defeat_origin.z + sin(p_ang) * 10.8)
			var p_col3: Color = Color("#ffd466") if _defeat_pillars_spawned % 3 == 0 else (primary_color if _defeat_pillars_spawned % 2 == 0 else secondary_color)
			if vfx != null:
				vfx.spawn_nihilus_sky_pillar(p_pos, 2.6, 28.0, 1.55, p_col3, true)
				vfx.spawn_shockwave_ring(p_pos, 14.0, p_col3, 18.0, true)
				vfx.add_trauma(0.24)
			if audio != null:
				audio.play_sfx("magic", -0.06 + float(_defeat_pillars_spawned) * 0.03, -3.5)
			_defeat_pillars_spawned += 1

		defeat_fx_cd -= dt
		if defeat_fx_cd <= 0.0:
			defeat_fx_cd = 0.18
			var fis_col: Color = Color("#ffd466") if int(floor(defeat_timer * 8.0)) % 2 == 0 else primary_color
			var fis_p: Vector3 = pos3 + Vector3(randf_range(-7.5, 7.5), randf_range(1.2, 7.6), randf_range(-2.4, 2.8))
			if vfx != null:
				vfx.spawn_nihilus_hypernova(fis_p, 3.6, 0.85, fis_col, secondary_color, false)
				vfx.spawn_nihilus_debris_storm(fis_p, 5, 9.5, gy, "mixed")
				vfx.add_trauma(0.22)
			if audio != null:
				audio.play_sfx("enemy_hit", 0.16, -4.5)

		_step_defeat_spine_scatter(dt, gy, cam, maxf(0.18, 1.0 - diss))

	elif defeat_timer < 7.00:
		# ACT IV (5.85..7.00s): BLACK-HOLE SINGULARITY IMPLOSION — The Breathless Silence Before Big Bang!
		pos3 = Vector3(defeat_origin.x, gy, defeat_origin.z)
		air_height = -1.6
		var impl_c: Vector3 = pos3 + Vector3(0.0, 5.4, 0.0)
		if not _defeat_portal_spawned:
			_defeat_portal_spawned = true
			if vfx != null:
				vfx.spawn_nihilus_rift_portal(impl_c, 9.6, 1.18, true, gy)
				vfx.spawn_nihilus_godray_crown(impl_c, 7.2, 1.16, secondary_color, Color("#ffd466"))
				vfx.add_trauma(0.45)
			if audio != null:
				audio.play_sfx("magic", -0.22, -1.5)

		var ui: float = clampf((defeat_timer - 5.85) / 1.15, 0.0, 1.0)
		var sui: float = ui * ui
		body_sc = Vector3(lerpf(1.20, 0.14, sui), lerpf(0.66, 0.14, sui), 1.0)
		defeat_roll_z = lerpf(deg_to_rad(15.0), 0.0, ui)
		diss = lerpf(0.62, 0.88, ui)
		hit_flash = lerpf(0.85, 1.0, ui)
		body_emi = lerpf(4.2, 5.2, ui)
		for pid_in in PART_ORDER:
			if parts.has(pid_in):
				parts[pid_in]["world_pos"] = Vector3(parts[pid_in]["world_pos"]).lerp(impl_c, minf(1.0, dt * 6.5))
		_step_defeat_spine_scatter(dt, gy, cam, lerpf(0.38, 0.05, ui))

	else:
		# ACT V (7.00..8.60s): THE COLOSSAL APOCALYPSE BIG BANG & SKY-CLEARING HYPERNOVA!
		pos3 = Vector3(defeat_origin.x, gy, defeat_origin.z)
		air_height = -1.6
		var bang_c: Vector3 = pos3 + Vector3(0.0, 5.4, 0.0)
		if not _defeat_final_nova_done:
			_defeat_final_nova_done = true
			if vfx != null:
				vfx.emit_cinematic_flash(Color("#fff4d8"), 0.36, 0.68)
				vfx.trigger_hitstop(95)
				vfx.add_trauma(1.0)
				# 1. Colossal 36m Central Sky-Piercing Apocalypse Column + 4 Flanking 26m Cathedral Pillars!
				vfx.spawn_nihilus_sky_pillar(pos3, 7.2, 36.0, 1.65, Color("#ffd466"), true)
				vfx.spawn_nihilus_sky_pillar(pos3 + Vector3(-10.5, 0.0, -3.2), 3.1, 26.0, 1.48, primary_color, true)
				vfx.spawn_nihilus_sky_pillar(pos3 + Vector3(10.5, 0.0, -3.2), 3.1, 26.0, 1.48, secondary_color, true)
				vfx.spawn_nihilus_sky_pillar(pos3 + Vector3(-16.2, 0.0, 2.2), 2.5, 24.0, 1.38, secondary_color, true)
				vfx.spawn_nihilus_sky_pillar(pos3 + Vector3(16.2, 0.0, 2.2), 2.5, 24.0, 1.38, primary_color, true)
				# 2. Central Colossal Hypernova + Huge 25.6m 12-Spear Piercing God-Ray Crown!
				vfx.spawn_nihilus_godray_crown(bang_c + Vector3(0.0, 0.8, -1.2), 12.8, 1.55, Color("#ffd466"), primary_color)
				vfx.spawn_nihilus_hypernova(bang_c, 7.6, 1.55, primary_color, Color("#ffd466"), true)
				# 3. Six Spaced 3D Halo Hypernovas forming a Wide Cosmic Apocalypse Crown!
				var crown_cols: Array[Color] = [primary_color, Color("#ffd466"), secondary_color]
				for ci in range(6):
					var c_ang: float = float(ci) * (TAU / 6.0) + 0.30
					var c_off := Vector3(cos(c_ang) * 13.5, 2.2 + sin(c_ang * 2.0) * 3.4, sin(c_ang) * 7.2 - 1.5)
					vfx.spawn_nihilus_hypernova(bang_c + c_off, 4.2, 1.35, crown_cols[ci % 3], Color("#ffd466"), false)
				# 4. Five Concentric Ground + Tilted 3D Celestial Orbital Shockwave Rings!
				vfx.spawn_shockwave_ring(pos3, 44.0, Color("#ffd466"), 28.0, true)
				vfx.spawn_shockwave_ring(pos3, 34.0, primary_color, 22.0, true)
				vfx.spawn_shockwave_ring(pos3, 24.0, secondary_color, 17.5, true)
				vfx.spawn_tilted_3d_shock_halo(bang_c, 32.0, Color("#ffd466"), 24.0, Vector3(deg_to_rad(32.0), 0.0, deg_to_rad(-24.0)))
				vfx.spawn_tilted_3d_shock_halo(bang_c, 30.0, secondary_color, 21.0, Vector3(deg_to_rad(-30.0), deg_to_rad(42.0), deg_to_rad(26.0)))
				# 5. Grand 60-Piece Seraph Feather & Golden Cathedral Shard Celebration Storm!
				vfx.spawn_nihilus_debris_storm(bang_c, 60, 15.5, gy, "mixed")
			if audio != null:
				audio.play_sfx("boss_explode", -0.06, 0.0)
				audio.play_sfx("boss_roar", 0.08, -1.0)

		var uf: float = clampf((defeat_timer - 7.00) / maxf(0.1, defeat_duration - 7.00), 0.0, 1.0)
		body_sc = Vector3(lerpf(0.14, 0.02, uf), lerpf(0.14, 0.02, uf), 1.0)
		defeat_roll_z = 0.0
		diss = lerpf(0.88, 1.0, uf)
		hit_flash = 1.0
		body_emi = 4.6 * (1.0 - uf)
		if visual != null and visual.aura_light != null:
			visual.aura_light.light_energy = lerpf(5.2, 0.0, uf)
		if visual != null and visual.contact_shadow != null:
			var cs_d: float = lerpf(0.85, 0.05, uf)
			visual.contact_shadow.scale = Vector3(cs_d, cs_d, 1.0)
		if _spine_root != null:
			_spine_root.visible = false
		if defeat_timer >= defeat_duration:
			defeat_finished = true

	position = pos3

	# Update collapsing Main Body visual (col = 15 buckled collapse, full 24-view!)
	if visual != null:
		visual.forced_row = -1
		visual.set_defeat_dissolve(diss, glow_c)
		if visual.sprite_quad != null:
			visual.sprite_quad.position.y = maxf(3.8, quad_y_base + air_height)
			visual.sprite_quad.scale = body_sc
		if visual.shadow_proxy != null:
			visual.shadow_proxy.position.y = maxf(3.8, quad_y_base + air_height)
			visual.shadow_proxy.scale = body_sc
		visual.update_billboard(cam, sun_dir, 15, hit_flash, body_emi, 1.12)
		if visual.sprite_quad != null:
			visual.sprite_quad.rotation.z = defeat_roll_z

	# Update collapsing Hooded Grim-Reaper Head visual (col = 15 slumped cowl, falls with body!)
	if _head_visual != null:
		var head_goal_y: float = maxf(gy + 1.6, pos3.y + maxf(3.8, quad_y_base + air_height) + 4.2 * body_sc.y)
		_head_world_pos = Vector3(
			pos3.x + sin(defeat_roll_z) * 3.8,
			lerpf(_head_world_pos.y, head_goal_y, minf(1.0, dt * 8.0)),
			pos3.z + 0.95
		)
		_head_visual.position = _head_world_pos - pos3
		_head_visual.facing_yaw = yaw
		_head_visual.forced_row = -1
		_head_visual.set_defeat_dissolve(diss, glow_c)
		var h_sc: float = lerpf(1.0, 0.22, diss)
		if _head_visual.sprite_quad != null:
			_head_visual.sprite_quad.scale = Vector3(h_sc, h_sc, 1.0)
		if _head_visual.shadow_proxy != null:
			_head_visual.shadow_proxy.scale = Vector3(h_sc, h_sc, 1.0)
		if _head_visual.aura_light != null:
			_head_visual.aura_light.light_energy = lerpf(2.2, 0.0, diss)
		_head_visual.update_billboard(cam, sun_dir, 15, hit_flash, body_emi * 0.85, 1.1)
		if _head_visual.sprite_quad != null:
			_head_visual.sprite_quad.rotation.z = defeat_roll_z * 1.15

	# Update collapsing Chest Core & 4 Fallen Skeletal Hands (all col = 15, full 24-view!)
	for pid_d in PART_ORDER:
		if not parts.has(pid_d) or not _part_visuals.has(pid_d):
			continue
		var p_d: Dictionary = parts[pid_d]
		var pvis_d: Actor2D3DVisual = _part_visuals[pid_d]
		if pvis_d == null:
			continue
		if bool(p_d["is_core"]):
			var core_y_d: float = maxf(gy + 2.2, pos3.y + 10.4 * body_sc.y + air_height)
			p_d["world_pos"] = Vector3(pos3.x, lerpf(Vector3(p_d["world_pos"]).y, core_y_d, minf(1.0, dt * 9.0)), pos3.z + 1.40)
		pvis_d.position = Vector3(p_d["world_pos"]) - pos3
		pvis_d.facing_yaw = yaw
		pvis_d.forced_row = -1
		pvis_d.set_defeat_dissolve(diss, glow_c)
		var sc_p: float = (core_sc_mult if bool(p_d["is_core"]) else 0.92) * lerpf(1.0, 0.20, diss)
		if pvis_d.sprite_quad != null:
			pvis_d.sprite_quad.scale = Vector3(sc_p, sc_p, 1.0)
		if pvis_d.shadow_proxy != null:
			pvis_d.shadow_proxy.scale = Vector3(sc_p, sc_p, 1.0)
		if pvis_d.aura_light != null:
			pvis_d.aura_light.light_energy = lerpf(3.0, 0.0, diss)
		pvis_d.update_billboard(
			cam,
			sun_dir,
			15,
			core_flash if bool(p_d["is_core"]) else hit_flash,
			(3.8 if bool(p_d["is_core"]) else 2.2) * (1.0 - diss * 0.65),
			1.1
		)

	return []


func _step_defeat_spine_scatter(dt: float, gy: float, cam: Camera3D, scale_mult: float) -> void:
	if _spine_root == null:
		return
	var cam_basis: Basis = cam.global_basis if cam != null else Basis.IDENTITY
	var floor_local_y: float = (gy - pos3.y) + 0.35
	for c_idx in range(_spine_chains.size()):
		if c_idx >= _defeat_spine_scatter.size():
			continue
		var ch: Dictionary = _spine_chains[c_idx]
		var segs: Array = ch["segs"]
		var seg_list: Array = _defeat_spine_scatter[c_idx]
		var any_detached: bool = false
		for si in range(mini(segs.size(), seg_list.size())):
			var sd: Dictionary = seg_list[si]
			if bool(sd["detached"]):
				any_detached = true
				var sv: Vector3 = sd["vel"]
				var sp: Vector3 = sd["pos"]
				sv.y -= 24.0 * dt
				sp += sv * dt
				if sp.y <= floor_local_y:
					sp.y = floor_local_y
					sv.y = absf(sv.y) * 0.25 if absf(sv.y) > 1.8 else 0.0
					sv.x *= 0.72
					sv.z *= 0.72
				sd["vel"] = sv
				sd["pos"] = sp
				var mi: MeshInstance3D = segs[si] as MeshInstance3D
				if mi != null:
					mi.position = sp
					mi.basis = cam_basis
					mi.scale = Vector3(scale_mult, scale_mult, 1.0)
		if not any_detached:
			_update_single_spine_chain(c_idx, cam)


func step_boss(
	delta: float,
	world_map: World3DMap,
	player_pos: Vector3,
	cam: Camera3D,
	sun_dir: Vector3,
	vfx: VfxManager,
	audio: AudioManager
) -> Array[Dictionary]:
	cur_world_map = world_map
	if is_defeated:
		return _step_nihilus_collapse_defeat(delta, world_map, cam, sun_dir, vfx, audio)

	anim_time += delta
	hit_flash = maxf(0.0, hit_flash - delta * 6.0)
	afterimage_cd = maxf(0.0, afterimage_cd - delta)
	core_overheat_timer = maxf(0.0, core_overheat_timer - delta)
	_crack_fx_cd = maxf(0.0, _crack_fx_cd - delta)
	_sealed_msg_cd = maxf(0.0, _sealed_msg_cd - delta)
	_head_pose_time += delta
	for pid in PART_ORDER:
		if parts.has(pid):
			parts[pid]["hit_flash"] = maxf(0.0, float(parts[pid]["hit_flash"]) - delta * 6.5)
			parts[pid]["pose_time"] = float(parts[pid]["pose_time"]) + delta
			parts[pid]["cast_pulse"] = maxf(0.0, float(parts[pid]["cast_pulse"]) - delta * 4.2)

	var actions: Array[Dictionary] = []
	var focus_pos: Vector3 = get_primary_target_pos(player_pos)
	var to_p := Vector3(focus_pos.x - pos3.x, 0.0, focus_pos.z - pos3.z)
	var dist: float = maxf(0.01, to_p.length())
	var dir_p: Vector3 = to_p / dist

	if cam != null and visual != null and visual.sprite_quad != null:
		var dc: Vector3 = cam.global_position - visual.sprite_quad.global_position
		if Vector2(dc.x, dc.z).length() > 0.001:
			last_cam_yaw = atan2(dc.x, dc.z)

	desired_scale = Vector3.ONE
	var desired_air: float = clampf(
		base_hover_height + focus_pos.y * 0.78 + float(phase - 1) * 0.45 + sin(anim_time * 2.8) * 1.15,
		1.6,
		14.5
	)

	match state:
		State.SPAWN_INTRO:
			_step_spawn_intro(delta, dir_p, vfx, audio)

		State.STALK:
			state_timer -= delta
			face_toward(dir_p)
			var spd: float = 32.0 if phase >= 4 else (27.0 if phase == 3 else (23.0 if phase == 2 else base_move_speed))
			var perp := Vector3(-dir_p.z, 0.0, dir_p.x)
			var radial_push: float = clampf((dist - 11.8) * 0.72, -0.65, 1.0)
			var want_v: Vector3 = dir_p * (radial_push * spd) + perp * (spd * 0.64 * sin(anim_time * 1.75))
			vel3.x = lerpf(vel3.x, want_v.x, minf(1.0, delta * 8.4))
			vel3.z = lerpf(vel3.z, want_v.z, minf(1.0, delta * 8.4))
			pos3 += vel3 * delta
			air_height = lerpf(air_height, desired_air, minf(1.0, delta * 11.5))
			if state_timer <= 0.0:
				_stalk_cycles_since_blitz += 1
				if _stalk_cycles_since_blitz >= 1 or dist > 14.5:
					_stalk_cycles_since_blitz = 0
					_begin_aerial_blitz(focus_pos, vfx, audio)
				else:
					var next_sk: int = _choose_next_skill()
					start_skill_by_id(next_sk, focus_pos, vfx, audio)

		State.AERIAL_BLITZ:
			state_timer -= delta
			_blitz_elapsed += delta
			var u_b: float = clampf(_blitz_elapsed / maxf(0.1, _blitz_duration), 0.0, 1.0)
			var to_bt := Vector3(_blitz_target.x - pos3.x, 0.0, _blitz_target.z - pos3.z)
			var rem_d: float = to_bt.length()
			if rem_d > 0.45:
				var dir_b: Vector3 = to_bt / rem_d
				var step_spd: float = minf(42.0, rem_d / maxf(delta, 0.016))
				vel3 = Vector3(dir_b.x * step_spd, 0.0, dir_b.z * step_spd)
			else:
				vel3 = _blitz_dir * (42.0 * (1.0 - u_b * 0.35))
			pos3 += vel3 * delta
			var arc_air: float = clampf(desired_air + sin(u_b * PI) * 3.4, 2.2, 16.5)
			air_height = lerpf(air_height, arc_air, minf(1.0, delta * 16.0))
			skill_col = 13 + (int(floor(anim_time * 16.0)) % 2)
			desired_scale = Vector3(1.14, 0.90, 1.0)
			face_toward(dir_p)
			if state_timer <= 0.0:
				if vfx != null:
					vfx.spawn_shockwave_ring(pos3, 16.5, get_phase_color(), 28.0, true)
				var blitz_sk: int = _choose_next_skill()
				start_skill_by_id(blitz_sk, focus_pos, vfx, audio)

		State.PHASE_ROAR:
			state_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 12.0))
			face_toward(dir_p)
			if sub_stage == 0:
				air_height = lerpf(air_height, maxf(desired_air, base_hover_height + 1.4), minf(1.0, delta * 9.5))
				desired_scale = Vector3(0.92, 1.10, 1.0)
				set_part_pose("head_crown_eye", Vector3(0.0, -0.6, 0.4), 1, 0, 12.0)
				for pid_c in PART_ORDER:
					if parts.has(pid_c) and not bool(parts[pid_c]["destroyed"]):
						var ho_c: Vector3 = parts[pid_c]["home_offset"]
						set_part_pose(pid_c, Vector3(-ho_c.x * 0.28, 0.55, -ho_c.z * 0.28), 1, 0, 10.0)
				if state_timer <= 0.0:
					sub_stage = 1
					state_timer = 0.44
					if pending_phase > phase:
						phase = pending_phase
					pending_phase = 0
					_apply_phase_visuals()
					if vfx != null:
						vfx.trigger_hitstop(68)
						vfx.add_trauma(0.90)
						vfx.spawn_transformation_vfx(pos3, primary_color, secondary_color, 2.85)
						vfx.spawn_shockwave_ring(pos3, 24.0, get_phase_color(), 15.5)
						var tag_t: String = "PHA 4 — TẬN THẾ NHẬT THỰC! LÕI CHÍNH PHƠI BÀY!"
						if phase == 2:
							tag_t = "PHA 2 — HƯ VÔ THỨC TỈNH!"
						elif phase == 3:
							tag_t = "PHA 3 — ĐỊA NGỤC KỲ DỊ!"
						vfx.spawn_floating_text(pos3 + Vector3(0.0, 15.8 + air_height, 0.0), tag_t, get_phase_color(), 1.48)
					if audio != null:
						audio.play_sfx("boss_roar", 0.02, -1.0)
			else:
				desired_scale = Vector3(1.08, 1.04, 1.0)
				set_part_pose("head_crown_eye", Vector3(0.0, 0.85, 0.75), 2, 0, 10.0)
				for pid_e in PART_ORDER:
					if parts.has(pid_e) and not bool(parts[pid_e]["destroyed"]):
						var ho_e: Vector3 = parts[pid_e]["home_offset"]
						set_part_pose(pid_e, Vector3(ho_e.x * 0.16, 0.70, 0.50), 2, 0, 9.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.14
					spawn_afterimage(vfx, get_phase_color(), 0.30)
				if state_timer <= 0.0:
					invulnerable = false
					var opener_sk: int = 19 if phase >= 4 else (13 if phase == 3 else 7)
					start_skill_by_id(opener_sk, focus_pos, vfx, audio)

		State.EXECUTE_SKILL:
			BossSkillsNihilus.tick_skill(self, delta, focus_pos, vfx, audio, actions)
			if not custom_air_override:
				air_height = lerpf(air_height, desired_air, minf(1.0, delta * 11.5))

	# Automatic Pixel-2D3D afterimages during high-speed 3D flight (> 11.5 m/s)
	if vel3.length() > 11.5 and afterimage_cd <= 0.0 and state != State.SPAWN_INTRO:
		afterimage_cd = 0.05 if state == State.AERIAL_BLITZ else 0.10
		spawn_afterimage(vfx, get_phase_color(), 0.24)

	pos3.x = clampf(pos3.x, -World3DMap.WORLD_BOUND + 6.5, World3DMap.WORLD_BOUND - 6.5)
	pos3.z = clampf(pos3.z, -World3DMap.WORLD_BOUND + 6.5, World3DMap.WORLD_BOUND - 6.5)
	if world_map != null:
		pos3.y = lerpf(pos3.y, world_map.get_ground_y(pos3.x, pos3.z), minf(1.0, delta * 9.0))
	position = pos3

	_cur_scale = _cur_scale.lerp(desired_scale, minf(1.0, delta * 11.0))
	if visual != null:
		visual.forced_row = -1
		if visual.sprite_quad != null:
			visual.sprite_quad.position.y = quad_y_base + air_height
			visual.sprite_quad.scale = _cur_scale
		if visual.shadow_proxy != null:
			visual.shadow_proxy.position.y = quad_y_base + air_height
			visual.shadow_proxy.scale = _cur_scale
		if visual.contact_shadow != null:
			var cs_f: float = lerpf(1.0, 0.56, clampf(air_height / 12.0, 0.0, 1.0))
			visual.contact_shadow.scale = Vector3(cs_f, cs_f, 1.0)

		var torso_col: int = _resolve_torso_col()
		last_col = torso_col
		var torso_emi: float = 1.68 if phase >= 4 else (1.48 if phase == 3 else (1.32 if phase == 2 else 1.18))
		last_row = visual.update_billboard(cam, sun_dir, torso_col, hit_flash, torso_emi, 1.12)
		if visual.sprite_quad != null:
			last_cam_tilt_x = visual.sprite_quad.global_rotation.x

	_step_parts_and_rig(delta, cam, sun_dir, vfx)

	# Step all spawned Invincible Hand Wraiths & forward their emitted actions!
	for w in spawned_wraiths:
		if w == null or not is_instance_valid(w) or w.collapse_finished:
			continue
		if state == State.SPAWN_INTRO:
			w.update_billboard_only(cam, sun_dir)
		else:
			w.step_wraith(delta, combat_targets, focus_pos, world_map, cam, sun_dir, vfx, audio, self, actions)

	return actions


func _resolve_torso_col() -> int:
	if forced_action_col >= 0:
		return clampi(forced_action_col, 0, 15)
	match state:
		State.SPAWN_INTRO:
			return clampi(skill_col if skill_col >= 0 else 6, 0, 15)
		State.AERIAL_BLITZ:
			return 13 + (int(floor(anim_time * 16.0)) % 2)
		State.PHASE_ROAR:
			if sub_stage == 0:
				return 6 + (int(floor(anim_time * 11.5)) % 3)
			return 9 + (int(floor(anim_time * 14.5)) % 4)
		State.EXECUTE_SKILL:
			if skill_col >= 0:
				return clampi(skill_col, 0, 15)
			if sub_stage == 0:
				return 6 + (int(floor(anim_time * 11.5)) % 3)
			return 9 + (int(floor(anim_time * 14.5)) % 4)
		_:
			var beat_fps: float = 14.0 if phase >= 4 else (12.6 if phase == 3 else (11.4 if phase == 2 else 10.2))
			return int(floor(anim_time * beat_fps)) % 6


func _resolve_head_col() -> int:
	if is_defeated:
		return 15
	if state == State.AERIAL_BLITZ:
		return 13 + (int(floor(anim_time * 16.0)) % 2)
	if _head_override_col >= 0:
		return clampi(_head_override_col, 0, 14)
	if _head_override_col_min >= 0 and _head_override_col_max >= _head_override_col_min:
		var span: int = _head_override_col_max - _head_override_col_min + 1
		return _head_override_col_min + (int(floor(_head_pose_time * 14.5)) % span)
	if state == State.PHASE_ROAR:
		return (6 + (int(floor(anim_time * 11.5)) % 3)) if sub_stage == 0 else (9 + (int(floor(anim_time * 14.5)) % 4))
	if state == State.EXECUTE_SKILL and active_deathray_flag:
		return (6 + (int(floor(anim_time * 11.5)) % 3)) if sub_stage == 0 else (9 + (int(floor(anim_time * 15.0)) % 4))
	return int(floor(anim_time * 10.0)) % 6


func _snap_parts_to_targets() -> void:
	var yaw: float = visual.facing_yaw if visual != null else 0.0

	if _head_use_world_target:
		_head_world_pos = _head_target_world
	else:
		_head_world_pos = pos3 + Vector3(0.0, air_height, 0.0) + _head_target_local.rotated(Vector3.UP, yaw)
	if _head_visual != null:
		_head_visual.position = _head_world_pos - pos3
		_head_visual.facing_yaw = yaw

	for pid in PART_ORDER:
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var wp: Vector3
		if bool(p["use_world_target"]) and not bool(p["destroyed"]):
			wp = Vector3(p["target_world"])
		else:
			var off: Vector3 = Vector3(p["target_local"])
			wp = pos3 + Vector3(0.0, air_height, 0.0) + off.rotated(Vector3.UP, yaw)
		p["world_pos"] = wp
		if not bool(p["is_core"]):
			var sp_init: Dictionary = _get_spine_spec(pid)
			if not sp_init.is_empty():
				var sh_w: Vector3 = pos3 + Vector3(0.0, air_height, 0.0) + Vector3(sp_init["anchor"]).rotated(Vector3.UP, yaw)
				var elb_w: Vector3 = (sh_w + wp) * 0.5 + Vector3(sp_init["elbow_off"]).rotated(Vector3.UP, yaw)
				var fdir_i: Vector3 = (wp - elb_w).normalized() if (wp - elb_w).length_squared() > 0.0001 else Vector3.UP
				p["elbow_world"] = elb_w
				p["wrist_world"] = wp - fdir_i * (Vector2(p["quad_size"]).y * 0.34)
		if _part_visuals.has(pid) and _part_visuals[pid] != null:
			var pv: Actor2D3DVisual = _part_visuals[pid]
			pv.position = wp - pos3
			pv.facing_yaw = yaw


func _step_parts_and_rig(delta: float, cam: Camera3D, sun_dir: Vector3, vfx: VfxManager) -> void:
	var yaw: float = visual.facing_yaw if visual != null else 0.0
	var core_unsealed: bool = is_core_unsealed()
	var broken_outer: int = _count_destroyed_outer_parts()
	var spawn_crack_fx: bool = false
	if _crack_fx_cd <= 0.0:
		_crack_fx_cd = 0.34
		spawn_crack_fx = true

	if visual != null:
		if visual.sprite_quad != null:
			visual.sprite_quad.position.y = quad_y_base + air_height
		if visual.shadow_proxy != null:
			visual.shadow_proxy.position.y = quad_y_base + air_height

	# 1. Step Separate Articulated Hooded Grim-Reaper Skull Head (full 24-view, non-targetable)
	var head_goal: Vector3
	if _head_use_world_target:
		head_goal = _head_target_world
	else:
		var h_sway := Vector3(sin(anim_time * 1.4) * 0.16, sin(anim_time * 2.1) * 0.28, 0.0)
		head_goal = pos3 + Vector3(0.0, air_height, 0.0) + (_head_target_local + h_sway).rotated(Vector3.UP, yaw)
	if delta > 0.0001:
		_head_world_pos = _head_world_pos.lerp(head_goal, minf(1.0, delta * _head_lerp_rate))
	else:
		_head_world_pos = head_goal
	if _head_visual != null:
		_head_visual.position = _head_world_pos - pos3
		_head_visual.facing_yaw = yaw
		_head_visual.forced_row = -1
		var head_col: int = _resolve_head_col()
		var head_emi: float = 2.05 if active_deathray_flag else (1.72 if phase >= 3 else 1.42)
		_head_visual.update_billboard(cam, sun_dir, head_col, hit_flash * 0.7, head_emi, 1.12)

	# 2. Step 5 Targetable Parts (4 Skeletal Sub-Core Hands + 1 Main Chest Core, all 16x24, forced_row=-1)
	for i in range(PART_ORDER.size()):
		var pid: String = PART_ORDER[i]
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var is_broken: bool = bool(p["destroyed"])
		var is_core_p: bool = bool(p["is_core"])

		var goal: Vector3
		if bool(p["use_world_target"]) and not is_broken:
			goal = Vector3(p["target_world"])
		else:
			var off: Vector3 = Vector3(p["target_local"])
			var sway := Vector3.ZERO
			if not is_broken:
				var ph_off: float = float(i) * 1.15
				if is_core_p:
					sway = Vector3(0.0, sin(anim_time * 3.2) * 0.22, 0.0)
				elif pid.begins_with("wing_"):
					var side_s: float = -1.0 if pid == "wing_censer_left" else 1.0
					sway = Vector3(side_s * cos(anim_time * 1.85) * 0.38, sin(anim_time * 2.55 + ph_off) * 0.56, sin(anim_time * 1.5) * 0.26)
				else:
					sway = Vector3(0.0, sin(anim_time * 2.15 + ph_off) * 0.52, cos(anim_time * 1.7 + ph_off) * 0.36)
			else:
				off = Vector3(off.x * 0.92, off.y - 1.15, off.z - 0.35)
				sway = Vector3(sin(anim_time * 9.0 + float(i)) * 0.06, 0.0, 0.0)
			goal = pos3 + Vector3(0.0, air_height, 0.0) + (off + sway).rotated(Vector3.UP, yaw)

		var wp: Vector3 = Vector3(p["world_pos"]).lerp(goal, minf(1.0, delta * float(p["lerp_rate"]))) if delta > 0.0001 else goal
		p["world_pos"] = wp

		if is_broken and spawn_crack_fx and vfx != null:
			vfx.spawn_burst(wp, Color("#562848"), 2, 3.2, false)

		if _part_visuals.has(pid) and _part_visuals[pid] != null:
			var pvis: Actor2D3DVisual = _part_visuals[pid]
			pvis.position = wp - pos3
			pvis.facing_yaw = yaw
			pvis.forced_row = -1

			var col_use: int = _resolve_part_col(p, i, is_core_p, is_broken, broken_outer, delta <= 0.0001)
			var p_flash: float = float(p["hit_flash"])
			var p_emi: float = 0.48 if is_broken else (2.25 + 0.38 * absf(sin(anim_time * 6.5)) if (is_core_p and core_unsealed) else (1.85 if (is_core_p and core_overheat_timer > 0.0) else (1.62 if phase >= 3 else 1.35)))
			pvis.update_billboard(cam, sun_dir, col_use, p_flash, p_emi, 1.12)

			var pulse_c: float = float(p.get("cast_pulse", 0.0))
			var base_sc: float = 0.85 if is_broken else (1.06 + 0.05 * sin(anim_time * 6.2) if (is_core_p and core_unsealed) else 1.0)
			var sc_vec := Vector3(base_sc * (1.0 + 0.13 * pulse_c), base_sc * (1.0 - 0.09 * pulse_c), 1.0)
			if not is_core_p:
				var sp_h: Dictionary = _get_spine_spec(pid)
				var shoulder_world: Vector3 = pos3 + Vector3(0.0, air_height, 0.0) + Vector3(sp_h.get("anchor", Vector3.ZERO)).rotated(Vector3.UP, yaw)
				var sag_h: float = -1.35 if is_broken else sin(anim_time * 2.2 + float(i) * 1.2) * 0.32
				var elbow_world: Vector3 = (shoulder_world + wp) * 0.5 + Vector3(sp_h.get("elbow_off", Vector3.ZERO)).rotated(Vector3.UP, yaw) + Vector3(0.0, sag_h, 0.0)
				var forearm_vec: Vector3 = wp - elbow_world
				var forearm_dir: Vector3 = forearm_vec.normalized() if forearm_vec.length_squared() > 0.0001 else Vector3.UP
				var wrist_axis: Vector3 = forearm_dir
				if pvis.sprite_quad != null:
					var q_base: Basis = pvis.sprite_quad.global_basis.orthonormalized()
					var px_h: float = forearm_dir.dot(q_base.x)
					var py_h: float = forearm_dir.dot(q_base.y)
					var hand_roll_z: float = atan2(-px_h, py_h) if (px_h * px_h + py_h * py_h) > 0.0001 else 0.0
					var q_rolled: Basis = Basis(q_base.z, hand_roll_z) * q_base
					pvis.sprite_quad.global_basis = q_rolled
					pvis.sprite_quad.scale = sc_vec
					wrist_axis = q_rolled.y.normalized()
				if pvis.shadow_proxy != null:
					var sh_base: Basis = pvis.shadow_proxy.global_basis.orthonormalized()
					var spx_h: float = forearm_dir.dot(sh_base.x)
					var spy_h: float = forearm_dir.dot(sh_base.y)
					var sh_roll_z: float = atan2(-spx_h, spy_h) if (spx_h * spx_h + spy_h * spy_h) > 0.0001 else 0.0
					pvis.shadow_proxy.global_basis = Basis(sh_base.z, sh_roll_z) * sh_base
					pvis.shadow_proxy.scale = sc_vec
				var wrist_frac: float = 0.30 if is_broken else 0.34
				p["elbow_world"] = elbow_world
				p["wrist_world"] = wp - wrist_axis * (Vector2(p["quad_size"]).y * base_sc * wrist_frac)
			else:
				if pvis.sprite_quad != null:
					pvis.sprite_quad.scale = sc_vec
				if pvis.shadow_proxy != null:
					pvis.shadow_proxy.scale = sc_vec
			if pvis.sprite_mat != null:
				if is_broken:
					pvis.sprite_mat.set_shader_parameter("tint", Color(0.56, 0.48, 0.58, 0.92))
				elif is_core_p and not core_unsealed:
					var oh_tint: Color = Color(1.06, 0.88, 1.12, 1.0) if core_overheat_timer > 0.0 else Color(0.86, 0.78, 1.06, 1.0)
					pvis.sprite_mat.set_shader_parameter("tint", oh_tint)
				elif is_core_p and core_unsealed:
					pvis.sprite_mat.set_shader_parameter("tint", Color(1.12, 0.96, 1.04, 1.0))
				else:
					pvis.sprite_mat.set_shader_parameter("tint", Color(1.26, 1.24, 1.36, 1.0))
			if is_core_p and pvis.aura_light != null:
				pvis.aura_light.light_color = Color("#ff2a68") if core_unsealed else secondary_color
				pvis.aura_light.light_energy = (3.4 + 0.6 * sin(anim_time * 7.0)) if core_unsealed else (2.4 if core_overheat_timer > 0.0 else 1.6)

	# Keep all spawned Invincible Hand Wraiths billboarded crisply even when freeze_enemies is true (QA shots!)
	if delta <= 0.0001:
		for w in spawned_wraiths:
			if w != null and is_instance_valid(w) and not w.collapse_finished:
				w.update_billboard_only(cam, sun_dir)

	_update_part_labels()
	_update_spine_chains(cam)


func _resolve_part_col(
	p: Dictionary,
	part_idx: int,
	is_core_p: bool,
	is_broken: bool,
	broken_outer: int,
	is_frozen_frame: bool
) -> int:
	if is_core_p:
		if is_defeated or is_broken:
			return 15
		if broken_outer >= 4:
			# Unsealed Exposed Bleeding Singularity Heart (cols 10..14)
			return 10 + (int(floor(anim_time * 9.2)) % 5)
		if broken_outer >= 1:
			# Cracking Straining Seal Core (cols 6..9)
			return 6 + (int(floor(anim_time * 7.6)) % 4)
		# Quad-Locked 4-Chain Sealed Core (cols 0..5)
		return int(floor(anim_time * 6.4)) % 6

	if is_broken:
		# Shattered severed forearm & carpal bone-stump (col 15)
		return 15

	var oc: int = int(p.get("override_col", -1))
	var cmin: int = int(p.get("override_col_min", -1))
	var cmax: int = int(p.get("override_col_max", -1))
	if oc >= 0:
		if is_frozen_frame:
			return clampi(oc, 0, 14)
		if cmin >= 0 and cmax >= cmin:
			var span_f: int = cmax - cmin + 1
			var step_off: int = int(floor(float(p.get("pose_time", 0.0)) * 16.0))
			return cmin + ((maxi(0, oc - cmin) + step_off) % span_f)
		return clampi(oc, 0, 14)

	if cmin >= 0 and cmax >= cmin:
		var span: int = cmax - cmin + 1
		var ptime: float = float(p.get("pose_time", 0.0))
		return cmin + (int(floor(ptime * 16.0)) % span)

	# Default living hand idle 5-finger phalangeal wave (cols 0..4)
	return int(floor(anim_time * 10.2 + float(part_idx) * 1.4)) % 5


func _update_part_labels() -> void:
	var core_unsealed: bool = is_core_unsealed()
	var broken_outer: int = _count_destroyed_outer_parts()
	for pid in PART_ORDER:
		if not parts.has(pid) or not _part_labels.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var lbl: Label3D = _part_labels[pid]
		if lbl == null:
			continue
		if is_defeated:
			lbl.visible = false
			continue
		lbl.visible = true
		var pm: int = maxi(1, int(p["max_hp"]))
		var pct: int = clampi(int(round(100.0 * float(p["hp"]) / float(pm))), 0, 100)
		if bool(p["destroyed"]):
			lbl.text = "✗ ĐÃ PHÁ (OÁN LINH)"
			lbl.modulate = Color("#8f82a0")
		elif bool(p["is_core"]):
			if core_unsealed:
				lbl.text = "★ LÕI CHÍNH PHƠI BÀY! " + str(pct) + "%"
				lbl.modulate = Color("#ffd86b") if int(floor(anim_time * 6.0)) % 2 == 0 else Color("#ff4684")
			else:
				lbl.text = "🔒 LÕI CHÍNH (" + str(broken_outer) + "/4 TAY)"
				lbl.modulate = Color("#c8a2ff")
		else:
			lbl.text = String(p["short"]) + " " + str(pct) + "%"
			lbl.modulate = Color("#ff7696") if pct <= 35 else Color("#ffe8b8")


func _update_spine_chains(cam: Camera3D = null) -> void:
	for c_idx in range(_spine_chains.size()):
		_update_single_spine_chain(c_idx, cam)


func _update_single_spine_chain(c_idx: int, cam: Camera3D = null) -> void:
	var yaw: float = visual.facing_yaw if visual != null else 0.0
	var cam_basis: Basis = cam.global_basis if cam != null else Basis.IDENTITY
	var cam_right: Vector3 = cam_basis.x.normalized()
	var cam_up: Vector3 = cam_basis.y.normalized()
	var cam_fwd: Vector3 = cam_basis.z.normalized()

	var ch: Dictionary = _spine_chains[c_idx]
	var pid: String = String(ch["part_id"])
	if not parts.has(pid):
		return
	var p: Dictionary = parts[pid]
	var broken: bool = bool(p["destroyed"])
	var p0: Vector3 = Vector3(0.0, air_height, 0.0) + Vector3(ch["anchor"]).rotated(Vector3.UP, yaw)
	var p_hand: Vector3 = Vector3(p["world_pos"]) - pos3
	var p_elb: Vector3
	if p.has("elbow_world"):
		p_elb = Vector3(p["elbow_world"]) - pos3
	else:
		var sag_y: float = -1.35 if broken else sin(anim_time * 2.2 + float(c_idx) * 1.2) * 0.32
		p_elb = (p0 + p_hand) * 0.5 + Vector3(ch["elbow_off"]).rotated(Vector3.UP, yaw) + Vector3(0.0, sag_y, 0.0)
	var p2: Vector3 = (Vector3(p["wrist_world"]) - pos3) if p.has("wrist_world") else p_hand

	var upper_vec: Vector3 = p_elb - p0
	if upper_vec.length_squared() < 0.0001:
		upper_vec = Vector3.UP
	var fore_vec: Vector3 = p2 - p_elb
	if fore_vec.length_squared() < 0.0001:
		fore_vec = upper_vec
	var elbow_bisect: Vector3 = upper_vec.normalized() + fore_vec.normalized()
	if elbow_bisect.length_squared() < 0.0001:
		elbow_bisect = fore_vec.normalized()

	var segs: Array = ch["segs"]
	var mats: Array = ch["mats"]
	var cnt: int = segs.size()
	var row_v: float = 1.0 if broken else 0.0
	var emi_v: float = 0.55 if broken else 1.38
	var tint_v: Color = Color(0.58, 0.50, 0.62, 0.92) if broken else Color.WHITE
	for i in range(cnt):
		var mi: MeshInstance3D = segs[i] as MeshInstance3D
		if mi == null:
			continue
		var pt: Vector3
		var tang: Vector3
		var col_v: float
		if i == 0:
			col_v = 0.0
			pt = p0.lerp(p_elb, 0.06)
			tang = upper_vec
		elif i <= 3:
			col_v = 1.0
			pt = p0.lerp(p_elb, float(i) / 4.0)
			tang = upper_vec
		elif i == 4:
			col_v = 2.0
			pt = p_elb
			tang = elbow_bisect
		else:
			col_v = 3.0
			pt = p_elb.lerp(p2, float(i - 4) / 4.2)
			tang = fore_vec

		var px: float = tang.dot(cam_right)
		var py: float = tang.dot(cam_up)
		var roll_ang: float = atan2(-px, py) if (px * px + py * py) > 0.0001 else 0.0
		mi.position = pt - cam_fwd * 0.06
		mi.basis = Basis(cam_fwd, roll_ang) * cam_basis
		var pulse: float = 0.84 if broken else (1.0 + 0.04 * sin(anim_time * 3.5 + float(i) * 0.6 + float(c_idx)))
		mi.scale = Vector3(pulse, pulse, 1.0)

		var smat: ShaderMaterial = mats[i] as ShaderMaterial
		if smat != null:
			smat.set_shader_parameter("col_idx", col_v)
			smat.set_shader_parameter("row_idx", row_v)
			smat.set_shader_parameter("emissive_energy", emi_v)
			smat.set_shader_parameter("tint", tint_v)
