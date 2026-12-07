class_name BossFinalExperimental
extends BossBase

## Experimental Colossal Multi-Part Legendary Final Boss:
## "Đấng Hư Vô Nihilus" (boss_x0_nihilus_abyssal_apocalypse)
##   - ~30m-wide x ~21m-tall Articulated 6-Part Colossal Boss (Towering 4x4 Backdrop Torso
##     + 6 Independent 8x4 Multi-Hitbox Anatomical Parts + 4 Quadratic-Bezier 9-Vertebrae
##     Pixel 2D3D PBR Spine-Tendril Chains + Crisp Floating 3D Part Status Labels)
##   - 4 Escalating Phases (100%->72% / 72%->44% / 44%->18% / <=18% or 1/3/5 limbs shattered)
##   - Core Seal Mechanic: Trái Tim Kỳ Dị blocks all direct damage while sealed until all 5 outer
##     parts shatter, Phase 4 triggers, or an Overheat window exposes the Core!
##   - Dispatches 22 Unique Handcrafted Multi-Part Skills via BossSkillsNihilus.

const BOSS_ID := "boss_x0_nihilus_abyssal_apocalypse"
const PART_ORDER: Array[String] = [
	"head_crown_eye",
	"claw_left_shackle",
	"claw_right_reaper",
	"wing_censer_left",
	"wing_censer_right",
	"heart_singularity_core",
]

const SPINE_LINK_SPECS: Array[Dictionary] = [
	{
		"part_id": "claw_left_shackle",
		"anchor": Vector3(-4.2, 7.6, 0.55),
		"arc": Vector3(-2.4, 1.8, 1.85),
		"sz_start": 2.35,
		"sz_end": 1.55,
	},
	{
		"part_id": "claw_right_reaper",
		"anchor": Vector3(4.2, 7.6, 0.55),
		"arc": Vector3(2.4, 1.8, 1.85),
		"sz_start": 2.35,
		"sz_end": 1.55,
	},
	{
		"part_id": "wing_censer_left",
		"anchor": Vector3(-3.6, 10.3, -0.25),
		"arc": Vector3(-1.8, 2.2, -0.45),
		"sz_start": 1.95,
		"sz_end": 1.35,
	},
	{
		"part_id": "wing_censer_right",
		"anchor": Vector3(3.6, 10.3, -0.25),
		"arc": Vector3(1.8, 2.2, -0.45),
		"sz_start": 1.95,
		"sz_end": 1.35,
	},
]

enum State {
	STALK,
	PHASE_ROAR,
	EXECUTE_SKILL,
}

var short_name: String = "NIHILUS"
var primary_color: Color = Color("#ff2a68")
var secondary_color: Color = Color("#9b4dff")
var base_hover_height: float = 0.0
var base_move_speed: float = 4.2
var quad_y_base: float = 9.2
var torso_quad_size: Vector2 = Vector2(26.5, 21.2)

var parts: Dictionary = {}
var _part_visuals: Dictionary = {}
var _part_labels: Dictionary = {}
var _spine_chains: Array[Dictionary] = []
var _parts_root: Node3D = null
var _spine_root: Node3D = null

var state: int = State.STALK
var skill_id: int = 1
var sub_stage: int = 0
var state_timer: float = 1.10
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


func setup_nihilus(start_pos: Vector3) -> void:
	boss_id = BOSS_ID
	display_name = "Đấng Hư Vô Nihilus [FINAL BOSS THỬ NGHIỆM]"
	short_name = "NIHILUS"
	base_unscaled_max_hp = 22000
	base_unscaled_touch_dmg = 38
	max_hp = 22000
	hp = 22000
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

	state = State.STALK
	skill_id = 1
	sub_stage = 0
	state_timer = 1.10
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

	_albedo_sheet = AssetLoader.load_png("res://assets/creatures/boss_x0_nihilus_abyssal_apocalypse_albedo.png")

	if visual != null and is_instance_valid(visual):
		visual.queue_free()
	visual = Actor2D3DVisual.new()
	add_child(visual)
	visual.setup(
		"res://assets/creatures/boss_x0_nihilus_abyssal_apocalypse",
		torso_quad_size,
		quad_y_base,
		4,
		4,
		Vector2(18.5, 7.2),
		primary_color,
		3.6,
		28.0
	)
	visual.facing_yaw = 0.0
	visual.forced_row = 0

	position = pos3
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
			"id": "head_crown_eye",
			"name": "Thiên Nhãn Nhật Thực",
			"short": "THIÊN NHÃN",
			"base_hp": 4200,
			"sheet": "res://assets/creatures/boss_x0_nihilus_head",
			"hframes": 8,
			"vframes": 4,
			"quad_size": Vector2(9.2, 9.2),
			"home_offset": Vector3(0.0, 12.0, 0.35),
			"radius": 3.2,
			"half_h": 3.2,
			"is_core": false,
			"base_row_intact": 0,
			"base_row_broken": 3,
		},
		{
			"id": "claw_left_shackle",
			"name": "Tả Thủ Xiềng Xích",
			"short": "TẢ THỦ",
			"base_hp": 3400,
			"sheet": "res://assets/creatures/boss_x0_nihilus_claw_l",
			"hframes": 8,
			"vframes": 4,
			"quad_size": Vector2(9.4, 9.4),
			"home_offset": Vector3(-10.2, 4.4, 3.6),
			"radius": 3.3,
			"half_h": 3.1,
			"is_core": false,
			"base_row_intact": 0,
			"base_row_broken": 3,
		},
		{
			"id": "claw_right_reaper",
			"name": "Hữu Thủ Lưỡi Hái",
			"short": "HỮU THỦ",
			"base_hp": 3400,
			"sheet": "res://assets/creatures/boss_x0_nihilus_claw_r",
			"hframes": 8,
			"vframes": 4,
			"quad_size": Vector2(9.4, 9.4),
			"home_offset": Vector3(10.2, 4.4, 3.6),
			"radius": 3.3,
			"half_h": 3.1,
			"is_core": false,
			"base_row_intact": 0,
			"base_row_broken": 3,
		},
		{
			"id": "wing_censer_left",
			"name": "Tả Dực Ác Mộng",
			"short": "TẢ DỰC",
			"base_hp": 2600,
			"sheet": "res://assets/creatures/boss_x0_nihilus_wing_organ",
			"hframes": 8,
			"vframes": 4,
			"quad_size": Vector2(7.2, 7.2),
			"home_offset": Vector3(-8.4, 10.1, 1.2),
			"radius": 2.5,
			"half_h": 2.5,
			"is_core": false,
			"base_row_intact": 0,
			"base_row_broken": 1,
		},
		{
			"id": "wing_censer_right",
			"name": "Hữu Dực Đồng Hồ",
			"short": "HỮU DỰC",
			"base_hp": 2600,
			"sheet": "res://assets/creatures/boss_x0_nihilus_wing_organ",
			"hframes": 8,
			"vframes": 4,
			"quad_size": Vector2(7.2, 7.2),
			"home_offset": Vector3(8.4, 10.1, 1.2),
			"radius": 2.5,
			"half_h": 2.5,
			"is_core": false,
			"base_row_intact": 2,
			"base_row_broken": 3,
		},
		{
			"id": "heart_singularity_core",
			"name": "Trái Tim Kỳ Dị",
			"short": "LÕI KỲ DỊ",
			"base_hp": 5800,
			"sheet": "res://assets/creatures/boss_x0_nihilus_core",
			"hframes": 8,
			"vframes": 4,
			"quad_size": Vector2(8.0, 8.0),
			"home_offset": Vector3(0.0, 6.7, 1.25),
			"radius": 2.8,
			"half_h": 2.8,
			"is_core": true,
			"base_row_intact": 0,
			"base_row_broken": 3,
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
			"lerp_rate": 7.5,
			"world_pos": wp,
			"radius": float(sp["radius"]),
			"half_h": float(sp["half_h"]),
			"is_core": bool(sp["is_core"]),
			"destroyed": false,
			"hit_flash": 0.0,
			"override_row": -1,
			"override_col": -1,
			"base_row_intact": int(sp["base_row_intact"]),
			"base_row_broken": int(sp["base_row_broken"]),
		}
	_recompute_total_hp_and_max()


func _build_part_nodes() -> void:
	if _parts_root != null and is_instance_valid(_parts_root):
		_parts_root.queue_free()
	_part_visuals.clear()
	_part_labels.clear()

	_parts_root = Node3D.new()
	_parts_root.name = "NihilusParts"
	add_child(_parts_root)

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
		pvis.forced_row = int(p["base_row_intact"])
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
			"arc": spec["arc"],
			"root": chain_root,
			"segs": segs,
			"mats": mats,
		})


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
		out.append({
			"id": pid,
			"name": String(p["name"]),
			"short": String(p["short"]),
			"pos": Vector3(p["world_pos"]),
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
	if is_defeated:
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
		if vfx != null:
			vfx.spawn_burst(Vector3(p["world_pos"]), secondary_color, 5, 4.5, true)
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
	if is_defeated:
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
		out.append({
			"id": pid,
			"name": String(p["name"]),
			"short": String(p["short"]),
			"hp": ph,
			"max_hp": pm,
			"ratio": clampf(float(ph) / float(pm), 0.0, 1.0),
			"destroyed": bool(p["destroyed"]),
			"is_core": bool(p["is_core"]),
			"sealed": (bool(p["is_core"]) and not core_unsealed),
			"overheated": (bool(p["is_core"]) and core_overheat_timer > 0.0),
		})
	return out


func get_camera_zoom_override() -> float:
	return 1.62


func get_camera_focus_offset() -> Vector3:
	return Vector3(0.0, 6.1, 0.0)


func get_dread_intensity() -> float:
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
	return Vector3(pos3.x, pos3.y + 6.7 + air_height, pos3.z)


func get_combat_half_height() -> float:
	return 6.5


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
# SCALING, CORE SEAL & PHASE TRANSITION HELPERS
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
	if phase >= 4 or core_overheat_timer > 0.0:
		return true
	return _count_destroyed_outer_parts() >= 5


func expose_core_overheat(dur: float = 3.6) -> void:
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
	if (hp_ratio <= 0.18 or broken_outer >= 5) and phase < 4:
		want_ph = 4
	elif (hp_ratio <= 0.44 or broken_outer >= 3) and phase < 3:
		want_ph = 3
	elif (hp_ratio <= 0.72 or broken_outer >= 1) and phase < 2:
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
	state_timer = 0.44
	vel3 = Vector3.ZERO
	active_skill_label = "THĂNG HOA PHA " + str(target_ph) + "!"
	if vfx != null:
		vfx.trigger_hitstop(58)
		vfx.add_trauma(0.65)
		vfx.spawn_burst(get_combat_center_3d(), get_phase_color(), 22, 8.5, true)
	if audio != null:
		audio.play_sfx("boss_roar", 0.04, -1.5)


func _apply_phase_visuals() -> void:
	var mult: float = 1.55 if phase >= 4 else (1.35 if phase == 3 else (1.18 if phase == 2 else 1.0))
	touch_damage = scale_damage(int(round(float(base_unscaled_touch_dmg) * mult)))
	if visual != null:
		visual.forced_row = clampi(phase - 1, 0, 3)
		if visual.aura_light != null:
			visual.aura_light.light_color = get_phase_color()
			visual.aura_light.light_energy = 4.8 if phase >= 4 else (4.2 if phase == 3 else (3.9 if phase == 2 else 3.6))
		if visual.sprite_mat != null:
			if phase >= 4:
				visual.sprite_mat.set_shader_parameter("tint", Color(1.08, 0.88, 1.04, 1.0))
			elif phase == 3:
				visual.sprite_mat.set_shader_parameter("tint", Color(1.04, 0.92, 1.08, 1.0))
			elif phase == 2:
				visual.sprite_mat.set_shader_parameter("tint", Color(1.05, 0.96, 0.96, 1.0))
			else:
				visual.sprite_mat.set_shader_parameter("tint", Color(1.0, 1.0, 1.0, 1.0))


func _cap_total_hp_to(cap_hp: int) -> void:
	var cur: int = _recompute_total_hp()
	if cur <= cap_hp:
		hp = cur
		return
	var excess: int = cur - cap_hp
	for pid in ["wing_censer_left", "wing_censer_right", "claw_left_shackle", "claw_right_reaper", "head_crown_eye", "heart_singularity_core"]:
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
	_cap_total_hp_to(int(round(float(max_hp) * 0.68)))
	_apply_phase_visuals()
	_update_part_labels()


func force_phase_3() -> void:
	phase = 3
	pending_phase = 0
	invulnerable = false
	_cap_total_hp_to(int(round(float(max_hp) * 0.40)))
	_apply_phase_visuals()
	_update_part_labels()


func force_phase_4() -> void:
	phase = 4
	pending_phase = 0
	invulnerable = false
	_cap_total_hp_to(int(round(float(max_hp) * 0.16)))
	if parts.has("heart_singularity_core"):
		parts["heart_singularity_core"]["override_row"] = 3
	_apply_phase_visuals()
	_update_part_labels()


func qa_shatter_parts_for_phase4(vfx: VfxManager) -> void:
	var shatter_ids: Array[String] = ["claw_left_shackle", "wing_censer_left", "wing_censer_right"]
	for sid in shatter_ids:
		if parts.has(sid):
			var sp: Dictionary = parts[sid]
			sp["hp"] = 0
			sp["destroyed"] = true
			sp["override_row"] = int(sp["base_row_broken"])
			if vfx != null:
				vfx.spawn_burst(Vector3(sp["world_pos"]), primary_color, 10, 6.0, true)

	var keep_specs: Array[Dictionary] = [
		{"id": "head_crown_eye", "ratio": 0.56},
		{"id": "claw_right_reaper", "ratio": 0.48},
		{"id": "heart_singularity_core", "ratio": 0.72},
	]
	for ks in keep_specs:
		var kid: String = String(ks["id"])
		if parts.has(kid):
			var kp: Dictionary = parts[kid]
			kp["destroyed"] = false
			kp["hp"] = clampi(int(round(float(kp["max_hp"]) * float(ks["ratio"]))), 120, int(kp["max_hp"]))
			kp["override_row"] = 3 if kid == "heart_singularity_core" else 2

	phase = 4
	pending_phase = 0
	invulnerable = false
	core_overheat_timer = 0.0
	_recompute_total_hp_and_max()
	_apply_phase_visuals()
	_snap_parts_to_targets()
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
# SKILL DISPATCH, COMBAT HELPERS & LIMB KINEMATICS (USED BY BossSkillsNihilus)
# ==============================================================================

func get_skill_label(sk_id: int) -> String:
	return BossSkillsNihilus.get_skill_label(sk_id)


func get_part_world_pos(part_id: String) -> Vector3:
	if parts.has(part_id):
		return Vector3(parts[part_id]["world_pos"])
	return get_combat_center_3d()


func is_part_alive(part_id: String) -> bool:
	if not parts.has(part_id):
		return false
	return not bool(parts[part_id]["destroyed"]) and int(parts[part_id]["hp"]) > 0


func set_part_pose(part_id: String, local_offset: Vector3, anim_row: int = -1, anim_col: int = -1, lerp_rate: float = 7.5) -> void:
	if not parts.has(part_id):
		return
	var p: Dictionary = parts[part_id]
	p["use_world_target"] = false
	p["target_local"] = Vector3(p["home_offset"]) + local_offset
	p["lerp_rate"] = maxf(1.0, lerp_rate)
	if not bool(p["destroyed"]):
		if bool(p["is_core"]) and anim_row <= 0:
			p["override_row"] = -1
		else:
			p["override_row"] = anim_row
		p["override_col"] = anim_col


func set_part_world_target(part_id: String, world_p: Vector3, anim_row: int = -1, anim_col: int = -1, lerp_rate: float = 7.5) -> void:
	if not parts.has(part_id):
		return
	var p: Dictionary = parts[part_id]
	p["use_world_target"] = true
	p["target_world"] = world_p
	p["lerp_rate"] = maxf(1.0, lerp_rate)
	if not bool(p["destroyed"]):
		p["override_row"] = anim_row
		p["override_col"] = anim_col


func reset_all_part_poses() -> void:
	for pid in PART_ORDER:
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		p["use_world_target"] = false
		p["target_local"] = Vector3(p["home_offset"])
		p["lerp_rate"] = 7.5
		if not bool(p["destroyed"]):
			p["override_row"] = -1
			p["override_col"] = -1


func pace() -> float:
	var base_p: float = 0.66 if phase >= 4 else (0.74 if phase == 3 else (0.86 if phase == 2 else 1.0))
	return base_p * mp_pace_mult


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
	return dir_n * speed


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
	for i in range(count):
		var a: float = base_ang + float(i) * (TAU / float(count))
		var p_off: float = [-0.20, 0.0, 0.22][i % 3] if is_air else 0.0
		var pitch_i: float = clampf(center_pitch + p_off, -1.05, 1.05)
		var cp: float = cos(pitch_i)
		var vel := Vector3(cos(a) * cp * speed, sin(pitch_i) * speed, sin(a) * cp * speed)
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
		"type": "boss_cc",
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
		4,
		4,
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
	state_timer = maxf(0.25, next_stalk_sec) * pace()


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
# DEFEAT & PER-FRAME STEPPING
# ==============================================================================

func begin_defeat_sequence(vfx: VfxManager, audio: AudioManager) -> void:
	if is_defeated:
		return
	active_deathray_flag = false
	core_overheat_timer = 0.0
	invulnerable = false
	for pid in PART_ORDER:
		if parts.has(pid):
			parts[pid]["hp"] = 0
			parts[pid]["destroyed"] = true
			if _part_labels.has(pid) and _part_labels[pid] != null:
				(_part_labels[pid] as Label3D).visible = false
	defeat_duration = 2.65
	super.begin_defeat_sequence(vfx, audio)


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
		var out_def: Array[Dictionary] = step_defeat_common(
			delta, world_map, cam, sun_dir, vfx, audio,
			quad_y_base, "cosmic_architect", Vector3i(1, 2, 3),
			primary_color, secondary_color,
			func() -> void: spawn_afterimage(vfx, primary_color, 0.32)
		)
		_step_parts_defeat(delta, cam, sun_dir)
		return out_def

	anim_time += delta
	hit_flash = maxf(0.0, hit_flash - delta * 6.0)
	afterimage_cd = maxf(0.0, afterimage_cd - delta)
	core_overheat_timer = maxf(0.0, core_overheat_timer - delta)
	_crack_fx_cd = maxf(0.0, _crack_fx_cd - delta)
	for pid in PART_ORDER:
		if parts.has(pid):
			parts[pid]["hit_flash"] = maxf(0.0, float(parts[pid]["hit_flash"]) - delta * 6.5)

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
	var desired_air: float = base_hover_height + float(phase - 1) * 0.16 + sin(anim_time * 2.1) * 0.28

	match state:
		State.STALK:
			state_timer -= delta
			face_toward(dir_p)
			var spd: float = base_move_speed * (1.30 if phase >= 4 else (1.18 if phase == 3 else (1.08 if phase == 2 else 1.0)))
			var perp := Vector3(-dir_p.z, 0.0, dir_p.x)
			var radial_push: float = clampf((dist - 14.0) * 0.55, -0.55, 1.0)
			var want_v: Vector3 = dir_p * (radial_push * spd) + perp * (spd * 0.45 * sin(anim_time * 0.85))
			vel3.x = lerpf(vel3.x, want_v.x, minf(1.0, delta * 3.8))
			vel3.z = lerpf(vel3.z, want_v.z, minf(1.0, delta * 3.8))
			pos3 += vel3 * delta
			air_height = lerpf(air_height, desired_air, minf(1.0, delta * 5.0))
			if state_timer <= 0.0:
				var next_sk: int = _choose_next_skill()
				start_skill_by_id(next_sk, focus_pos, vfx, audio)

		State.PHASE_ROAR:
			state_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
			face_toward(dir_p)
			if sub_stage == 0:
				air_height = lerpf(air_height, base_hover_height + 0.95, minf(1.0, delta * 5.5))
				desired_scale = Vector3(0.92, 1.10, 1.0)
				for pid_c in PART_ORDER:
					if parts.has(pid_c) and not bool(parts[pid_c]["destroyed"]):
						var ho_c: Vector3 = parts[pid_c]["home_offset"]
						set_part_pose(pid_c, Vector3(-ho_c.x * 0.28, 0.55, -ho_c.z * 0.28), 1, -1, 6.0)
				if state_timer <= 0.0:
					sub_stage = 1
					state_timer = 0.62
					if pending_phase > phase:
						phase = pending_phase
					pending_phase = 0
					_apply_phase_visuals()
					if vfx != null:
						vfx.trigger_hitstop(68)
						vfx.add_trauma(0.90)
						vfx.spawn_transformation_vfx(pos3, primary_color, secondary_color, 2.85)
						vfx.spawn_shockwave_ring(pos3, 24.0, get_phase_color(), 15.5)
						var tag_t: String = "PHA 4 — TẬN THẾ NHẬT THỰC! LÕI PHƠI BÀY!"
						if phase == 2:
							tag_t = "PHA 2 — HƯ VÔ THỨC TỈNH!"
						elif phase == 3:
							tag_t = "PHA 3 — ĐỊA NGỤC KỲ DỊ!"
						vfx.spawn_floating_text(pos3 + Vector3(0.0, 15.8 + air_height, 0.0), tag_t, get_phase_color(), 1.48)
					if audio != null:
						audio.play_sfx("boss_roar", 0.02, -1.0)
			else:
				desired_scale = Vector3(1.08, 1.04, 1.0)
				for pid_e in PART_ORDER:
					if parts.has(pid_e) and not bool(parts[pid_e]["destroyed"]):
						var ho_e: Vector3 = parts[pid_e]["home_offset"]
						set_part_pose(pid_e, Vector3(ho_e.x * 0.16, 0.70, 0.50), 2, -1, 9.0)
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
				air_height = lerpf(air_height, desired_air, minf(1.0, delta * 6.0))

	pos3.x = clampf(pos3.x, -World3DMap.WORLD_BOUND + 6.5, World3DMap.WORLD_BOUND - 6.5)
	pos3.z = clampf(pos3.z, -World3DMap.WORLD_BOUND + 6.5, World3DMap.WORLD_BOUND - 6.5)
	if world_map != null:
		pos3.y = lerpf(pos3.y, world_map.get_ground_y(pos3.x, pos3.z), minf(1.0, delta * 9.0))
	position = pos3

	_cur_scale = _cur_scale.lerp(desired_scale, minf(1.0, delta * 11.0))
	if visual != null:
		visual.forced_row = clampi(phase - 1, 0, 3)
		if visual.sprite_quad != null:
			visual.sprite_quad.position.y = quad_y_base + air_height
			visual.sprite_quad.scale = _cur_scale
		if visual.shadow_proxy != null:
			visual.shadow_proxy.position.y = quad_y_base + air_height
			visual.shadow_proxy.scale = _cur_scale
		if visual.contact_shadow != null:
			var cs_f: float = lerpf(1.0, 0.56, clampf(air_height / 7.5, 0.0, 1.0))
			visual.contact_shadow.scale = Vector3(cs_f, cs_f, 1.0)

		var torso_col: int = forced_action_col if forced_action_col >= 0 else (clampi(skill_col, 0, 3) if (state == State.EXECUTE_SKILL and skill_col >= 0) else (int(floor(anim_time * (6.2 if phase >= 4 else 4.2))) % 4))
		last_col = torso_col
		var torso_emi: float = 1.68 if phase >= 4 else (1.48 if phase == 3 else (1.32 if phase == 2 else 1.18))
		last_row = visual.update_billboard(cam, sun_dir, torso_col, hit_flash, torso_emi, 1.12)
		if visual.sprite_quad != null:
			last_cam_tilt_x = visual.sprite_quad.global_rotation.x

	_step_parts_and_rig(delta, cam, sun_dir, vfx)
	return actions


func _snap_parts_to_targets() -> void:
	var yaw: float = visual.facing_yaw if visual != null else 0.0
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
		if _part_visuals.has(pid) and _part_visuals[pid] != null:
			(_part_visuals[pid] as Actor2D3DVisual).position = wp - pos3


func _step_parts_and_rig(delta: float, cam: Camera3D, sun_dir: Vector3, vfx: VfxManager) -> void:
	var yaw: float = visual.facing_yaw if visual != null else 0.0
	var core_unsealed: bool = is_core_unsealed()
	var broken_outer: int = _count_destroyed_outer_parts()
	var spawn_crack_fx: bool = false
	if _crack_fx_cd <= 0.0:
		_crack_fx_cd = 0.34
		spawn_crack_fx = true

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
					sway = Vector3(side_s * cos(anim_time * 1.85) * 0.36, sin(anim_time * 2.55 + ph_off) * 0.56, sin(anim_time * 1.5) * 0.24)
				elif pid.begins_with("claw_"):
					sway = Vector3(0.0, sin(anim_time * 2.15 + ph_off) * 0.52, cos(anim_time * 1.7 + ph_off) * 0.34)
				else:
					sway = Vector3(0.0, sin(anim_time * 1.9) * 0.34, 0.0)
			else:
				off = Vector3(off.x * 0.92, off.y - 1.15, off.z - 0.35)
				sway = Vector3(sin(anim_time * 9.0 + float(i)) * 0.06, 0.0, 0.0)
			goal = pos3 + Vector3(0.0, air_height, 0.0) + (off + sway).rotated(Vector3.UP, yaw)

		var wp: Vector3 = Vector3(p["world_pos"]).lerp(goal, minf(1.0, delta * float(p["lerp_rate"])))
		p["world_pos"] = wp

		if is_broken and spawn_crack_fx and vfx != null:
			vfx.spawn_burst(wp, Color("#562848"), 2, 3.2, false)

		if _part_visuals.has(pid) and _part_visuals[pid] != null:
			var pvis: Actor2D3DVisual = _part_visuals[pid]
			pvis.position = wp - pos3
			var row_use: int = int(p["base_row_intact"])
			if is_broken:
				row_use = int(p["base_row_broken"])
			elif pid == "wing_censer_left" or pid == "wing_censer_right":
				row_use = int(p["base_row_intact"])
			elif int(p["override_row"]) >= 0:
				row_use = clampi(int(p["override_row"]), 0, 3)
			elif is_core_p:
				if core_unsealed:
					row_use = 3 if (phase >= 4 or broken_outer >= 5) else 2
				else:
					row_use = 1 if (phase >= 2 or broken_outer >= 1) else 0
			else:
				row_use = 2 if phase >= 3 else (1 if phase == 2 else 0)

			var col_use: int
			if int(p["override_col"]) >= 0 and not is_broken:
				col_use = clampi(int(p["override_col"]), 0, int(p["hframes"]) - 1)
			else:
				var fps_p: float = 3.8 if is_broken else (8.0 if (is_core_p and core_unsealed) else 6.4)
				col_use = int(floor(anim_time * fps_p + float(i))) % int(p["hframes"])

			pvis.forced_row = row_use
			var p_flash: float = float(p["hit_flash"])
			var p_emi: float = 0.42 if is_broken else (2.15 + 0.38 * absf(sin(anim_time * 6.5)) if (is_core_p and core_unsealed) else (1.58 if phase >= 3 else 1.32))
			pvis.update_billboard(cam, sun_dir, col_use, p_flash, p_emi, 1.12)

			var p_scale_v: float = 0.85 if is_broken else (1.06 + 0.05 * sin(anim_time * 6.2) if (is_core_p and core_unsealed) else 1.0)
			if pvis.sprite_quad != null:
				pvis.sprite_quad.scale = Vector3(p_scale_v, p_scale_v, 1.0)
			if pvis.shadow_proxy != null:
				pvis.shadow_proxy.scale = Vector3(p_scale_v, p_scale_v, 1.0)
			if pvis.sprite_mat != null:
				if is_broken:
					pvis.sprite_mat.set_shader_parameter("tint", Color(0.54, 0.46, 0.56, 0.92))
				elif is_core_p and not core_unsealed:
					pvis.sprite_mat.set_shader_parameter("tint", Color(0.86, 0.78, 1.06, 1.0))
				elif is_core_p and core_unsealed:
					pvis.sprite_mat.set_shader_parameter("tint", Color(1.12, 0.96, 1.04, 1.0))
				else:
					pvis.sprite_mat.set_shader_parameter("tint", Color.WHITE)
			if is_core_p and pvis.aura_light != null:
				pvis.aura_light.light_color = Color("#ff2a68") if core_unsealed else secondary_color
				pvis.aura_light.light_energy = (3.4 + 0.6 * sin(anim_time * 7.0)) if core_unsealed else 1.6

	_update_part_labels()
	_update_spine_chains(cam)


func _step_parts_defeat(delta: float, cam: Camera3D, sun_dir: Vector3) -> void:
	var u: float = clampf(defeat_timer / maxf(0.5, defeat_duration), 0.0, 1.0)
	var diss: float = 0.0 if u < 0.34 else (lerpf(0.05, 0.45, (u - 0.34) / 0.40) if u < 0.74 else lerpf(0.45, 1.0, (u - 0.74) / 0.26))
	var glow_c: Color = primary_color.lightened(0.24)
	for i in range(PART_ORDER.size()):
		var pid: String = PART_ORDER[i]
		if not parts.has(pid) or not _part_visuals.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var pvis: Actor2D3DVisual = _part_visuals[pid]
		if pvis == null:
			continue
		pvis.position.y = lerpf(pvis.position.y, maxf(0.55, pvis.position.y - delta * 2.2), minf(1.0, delta * 3.0))
		pvis.set_defeat_dissolve(diss, glow_c)
		pvis.forced_row = int(p["base_row_broken"])
		pvis.update_billboard(cam, sun_dir, int(floor(defeat_timer * 6.0 + float(i))) % int(p["hframes"]), hit_flash, 2.4 * (1.0 - diss * 0.6), 1.1)
		if pvis.sprite_quad != null:
			var sc_d: float = lerpf(0.95, 0.35, diss)
			pvis.sprite_quad.scale = Vector3(sc_d, sc_d, 1.0)
		if pvis.aura_light != null:
			pvis.aura_light.light_energy = lerpf(2.8, 0.0, u)
	if _spine_root != null:
		var ch_s: float = maxf(0.02, 1.0 - diss)
		if diss < 0.96:
			_update_spine_chains(cam)
		_spine_root.scale = Vector3(ch_s, ch_s, ch_s)
		if diss >= 0.96:
			_spine_root.visible = false


func _update_part_labels() -> void:
	var core_unsealed: bool = is_core_unsealed()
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
			lbl.text = "✗ VẾT NỨT"
			lbl.modulate = Color("#8f82a0")
		elif bool(p["is_core"]):
			if core_unsealed:
				lbl.text = "★ LÕI PHƠI BÀY! " + str(pct) + "%"
				lbl.modulate = Color("#ffd86b") if int(floor(anim_time * 6.0)) % 2 == 0 else Color("#ff4684")
			else:
				lbl.text = "🔒 LÕI PHONG ẤN"
				lbl.modulate = Color("#c8a2ff")
		else:
			lbl.text = String(p["short"]) + " " + str(pct) + "%"
			lbl.modulate = Color("#ff7696") if pct <= 35 else Color("#ffe8b8")


func _update_spine_chains(cam: Camera3D = null) -> void:
	var yaw: float = visual.facing_yaw if visual != null else 0.0
	var cam_basis: Basis = cam.global_basis if cam != null else Basis.IDENTITY
	var cam_right: Vector3 = cam_basis.x.normalized()
	var cam_up: Vector3 = cam_basis.y.normalized()
	var cam_fwd: Vector3 = cam_basis.z.normalized()
	for c_idx in range(_spine_chains.size()):
		var ch: Dictionary = _spine_chains[c_idx]
		var pid: String = String(ch["part_id"])
		if not parts.has(pid):
			continue
		var p: Dictionary = parts[pid]
		var broken: bool = bool(p["destroyed"])
		var p0: Vector3 = Vector3(0.0, air_height, 0.0) + Vector3(ch["anchor"]).rotated(Vector3.UP, yaw)
		var p2: Vector3 = Vector3(p["world_pos"]) - pos3
		var sag_y: float = -1.35 if broken else sin(anim_time * 2.4 + float(c_idx) * 1.3) * 0.42
		var p1: Vector3 = (p0 + p2) * 0.5 + Vector3(ch["arc"]).rotated(Vector3.UP, yaw) + Vector3(0.0, sag_y, 0.0)

		var segs: Array = ch["segs"]
		var mats: Array = ch["mats"]
		var cnt: int = segs.size()
		var row_v: float = 1.0 if broken else 0.0
		var emi_v: float = 0.55 if broken else 1.55
		var tint_v: Color = Color(0.58, 0.50, 0.62, 0.92) if broken else Color.WHITE
		for i in range(cnt):
			var mi: MeshInstance3D = segs[i] as MeshInstance3D
			if mi == null:
				continue
			var t: float = (float(i) + 0.5) / float(cnt)
			var omt: float = 1.0 - t
			var pt: Vector3 = (omt * omt) * p0 + (2.0 * omt * t) * p1 + (t * t) * p2
			var tang: Vector3 = 2.0 * omt * (p1 - p0) + 2.0 * t * (p2 - p1)
			if tang.length_squared() < 0.0001:
				tang = (p2 - p0)
			if tang.length_squared() < 0.0001:
				tang = Vector3.UP

			var px: float = tang.dot(cam_right)
			var py: float = tang.dot(cam_up)
			var roll_ang: float = atan2(-px, py) if (px * px + py * py) > 0.0001 else 0.0
			mi.position = pt
			mi.basis = Basis(cam_fwd, roll_ang) * cam_basis
			var pulse: float = 0.80 if broken else (1.0 + 0.12 * sin(anim_time * 4.5 + float(i) * 0.8 + float(c_idx)))
			mi.scale = Vector3(pulse, pulse, 1.0)

			var smat: ShaderMaterial = mats[i] as ShaderMaterial
			if smat != null:
				var col_v: float = floor(fmod(anim_time * 5.0 + float(i), 4.0))
				smat.set_shader_parameter("col_idx", col_v)
				smat.set_shader_parameter("row_idx", row_v)
				smat.set_shader_parameter("emissive_energy", emi_v)
				smat.set_shader_parameter("tint", tint_v)
