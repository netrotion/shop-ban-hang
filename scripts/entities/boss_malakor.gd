class_name BossMalakor
extends BossBase

## Giant 20-Col x 24-View (8 Yaw x 3 Pitch) 2D3D 3D-Arena Boss: "CHÚA TỂ HƯ KHÔNG MALAKOR"
## - 1500 HP, 3 Escalating Combat Phases (100%->65% Hộ Pháp, 65%->30% Huyết Nguyệt, <=30% Thực Nhật Vĩnh Hằng)
## - 12 Unique Handcrafted Multi-Stage Attack Pipelines (Telegraph -> Windup -> Execute -> Aftermath -> Recovery):
##     1.  BLOODMOON_CLEAVE        (Liên Trảm Huyết Nguyệt — 3-hit Bloodmoon Greatsword crescent waves across varying 3D heights)
##     2.  PHANTOM_CHARGE          (Hư Không Xung Kích — chained high-speed chevron-lane wing-charges + shadow afterimages)
##     3.  ABYSSAL_METEORS         (Mưa Trụ Hắc Diện — predictive staggered obsidian-eclipse pillars + rain_plunge meteors)
##     4.  SKY_GUILLOTINE          (Thiên Giáng Đoạt Mệnh — 7.4m aerial soar -> reticle lock -> guillotine plunge slam)
##     5.  ECLIPSE_VORTEX          (Xoáy Tinh Vân Tử Thần — levitating double-helix counter-rotating abyssal fire vortex)
##     6.  RIFT_AMBUSH             (Dịch Chuyển Ảnh Vũ — purple decoy -> flanking rift blink -> X-slash cross-cleave)
##     7.  GREATSWORD_BOOMERANG    (Đại Kiếm Hồi Toàn Trảm — colossal blazing "boomerang" greatsword + sideways claw-dash)
##     8.  ECLIPSE_SHARD_CAGE      (Lồng Giam Hắc Nguyệt — 5/7 orbiting "halt_and_snipe" Eclipse Crown Shards halo cage)
##     9.  DEMON_WING_GALE         (Đôi Cánh Quỷ Vương Quét Lửa — twin bat-wing "pull_push" gale + V-wall of "accel_lance" feathers)
##     10. ABYSSAL_RIFT_CROSS      (Vết Rách Hư Không Chéo — giant rotating +/X abyssal rift laser beams via spawn_hazard_lane)
##     11. BLOOD_HEART_SINGULARITY (Ấn Tim Huyết Tế — 3 sternum Bloodmoon Heart "pull_push" gravity pulses + "split_cluster" orbs)
##     12. TOTAL_ECLIPSE_CATACLYSM (Thực Nhật Tuyệt Diệt — Ultimate: eclipse ascend -> 3 rift-blink waves -> giant X-rift beams -> Sky-Guillotine slam)
## - 20-Col Baked Action Sheet (idle 0..3, walk 4..7, cleave 8..11, leap_slam 12..15, cast_roar 16..19)
##   + Real-time 3D vertical arc + procedural squash & stretch!

const MAX_HP: int = 1500
const PHASE2_HP: int = 975
const PHASE3_HP: int = 450
const HIT_RADIUS: float = 1.65
const QUAD_Y_BASE: float = 1.62
const QUAD_SIZE: Vector2 = Vector2(4.2, 4.2)

const SKILL_LABELS: Array[String] = [
	"LIÊN TRẢM HUYẾT NGUYỆT",
	"HƯ KHÔNG XUNG KÍCH",
	"MƯA TRỤ HẮC DIỆN",
	"THIÊN GIÁNG ĐOẠT MỆNH",
	"XOÁY TINH VÂN TỬ THẦN",
	"DỊCH CHUYỂN ẢNH VŨ",
	"ĐẠI KIẾM HỒI TOÀN TRẢM",
	"LỒNG GIAM HẮC NGUYỆT",
	"ĐÔI CÁNH QUỶ VƯƠNG QUÉT LỬA",
	"VẾT RÁCH HƯ KHÔNG CHÉO",
	"ẤN TIM HUYẾT TẾ",
	"THỰC NHẬT TUYỆT DIỆT",
]

enum Pipeline {
	IDLE_STALK = 0,
	BLOODMOON_CLEAVE = 1,
	PHANTOM_CHARGE = 2,
	ABYSSAL_METEORS = 3,
	SKY_GUILLOTINE = 4,
	ECLIPSE_VORTEX = 5,
	RIFT_AMBUSH = 6,
	GREATSWORD_BOOMERANG = 7,
	ECLIPSE_SHARD_CAGE = 8,
	DEMON_WING_GALE = 9,
	ABYSSAL_RIFT_CROSS = 10,
	BLOOD_HEART_SINGULARITY = 11,
	TOTAL_ECLIPSE_CATACLYSM = 12,
	ASCEND_ROAR = 13,
}

enum Stage {
	TELEGRAPH,
	WINDUP,
	EXECUTE,
	AFTERMATH,
	RECOVERY,
}

var pipeline: int = Pipeline.IDLE_STALK
var stage: int = Stage.TELEGRAPH
var stage_timer: float = 1.6
var last_pipeline: int = -1
var recent_pipelines: Array[int] = []
var pending_phase: int = 0
var invulnerable: bool = false

var sub_step: int = 0
var step_cd: float = 0.0
var spiral_angle: float = 0.0
var aim_dir: Vector3 = Vector3.FORWARD
var target_pos: Vector3 = Vector3.ZERO
var active_reticle: Dictionary = {}
var skill_pts: Array[Vector3] = []
var skill_floats: Array[float] = []
var _live_focus: Vector3 = Vector3.ZERO

var afterimage_cd: float = 0.0
var anim_time: float = 0.0
var last_col: int = 0
var last_row: int = 0
var last_cam_yaw: float = 0.0
var last_cam_tilt_x: float = 0.0

var _albedo_sheet: Texture2D
var _cur_scale: Vector3 = Vector3.ONE


static func get_all_skill_labels() -> Array[String]:
	var out: Array[String] = []
	for lbl in SKILL_LABELS:
		out.append(lbl)
	return out


func setup(start_pos: Vector3) -> void:
	boss_id = "boss_malakor"
	display_name = "Chúa Tể Hư Không Malakor"
	base_unscaled_max_hp = MAX_HP
	base_unscaled_touch_dmg = 20
	max_hp = MAX_HP
	hit_radius = HIT_RADIUS
	pos3 = start_pos
	vel3 = Vector3.ZERO
	hp = MAX_HP
	phase = 1
	touch_damage = scale_damage(20)
	pipeline = Pipeline.IDLE_STALK
	stage = Stage.TELEGRAPH
	stage_timer = 1.55
	last_pipeline = -1
	recent_pipelines.clear()
	pending_phase = 0
	invulnerable = false
	sub_step = 0
	step_cd = 0.0
	air_height = 0.0
	active_reticle = {}
	skill_pts.clear()
	skill_floats.clear()
	_live_focus = start_pos
	forced_action_col = -1
	_cur_scale = Vector3.ONE

	_albedo_sheet = AssetLoader.load_png("res://assets/creatures/boss_malakor_albedo.png")

	visual = Actor2D3DVisual.new()
	add_child(visual)
	visual.setup(
		"res://assets/creatures/boss_malakor",
		QUAD_SIZE,
		QUAD_Y_BASE,
		20,
		24,
		Vector2(2.35, 1.75),
		Color("#ff3850"),
		2.8,
		12.0
	)
	visual.facing_yaw = 0.0
	position = pos3
	_apply_phase_visuals()


func get_loot_drops() -> Array[Dictionary]:
	return [
		{"id": "item_core_crimson", "count": 1},
		{"id": "item_bar_aether", "count": 6},
		{"id": "item_potion_heal", "count": 3},
		{"id": "item_potion_mana", "count": 3},
		{"id": "sword_bloodmoon", "count": 1},
		{"id": "acc_warrior_emblem", "count": 1},
	]


func get_phase_color() -> Color:
	if phase >= 3:
		return Color("#e038ff")
	if phase == 2:
		return Color("#ff5824")
	return Color("#ff3850")


func get_bgm_track() -> String:
	return "boss"


func get_proj_sheet() -> String:
	return "res://assets/vfx/boss_skills/vfx_boss_s6_malakor_blood_crescent"


func get_sigil_tex() -> String:
	return "res://assets/vfx/boss_skills/sigil_s6.png"


func get_combat_center_3d() -> Vector3:
	return Vector3(pos3.x, pos3.y + QUAD_Y_BASE + air_height, pos3.z)


func get_combat_half_height() -> float:
	return 1.85


func get_pipeline_label() -> String:
	match pipeline:
		Pipeline.ASCEND_ROAR:
			return "THĂNG HOA HẮC NGUYỆT!"
		Pipeline.BLOODMOON_CLEAVE:
			return SKILL_LABELS[0]
		Pipeline.PHANTOM_CHARGE:
			return SKILL_LABELS[1]
		Pipeline.ABYSSAL_METEORS:
			return SKILL_LABELS[2]
		Pipeline.SKY_GUILLOTINE:
			return SKILL_LABELS[3]
		Pipeline.ECLIPSE_VORTEX:
			return SKILL_LABELS[4]
		Pipeline.RIFT_AMBUSH:
			return SKILL_LABELS[5]
		Pipeline.GREATSWORD_BOOMERANG:
			return SKILL_LABELS[6]
		Pipeline.ECLIPSE_SHARD_CAGE:
			return SKILL_LABELS[7]
		Pipeline.DEMON_WING_GALE:
			return SKILL_LABELS[8]
		Pipeline.ABYSSAL_RIFT_CROSS:
			return SKILL_LABELS[9]
		Pipeline.BLOOD_HEART_SINGULARITY:
			return SKILL_LABELS[10]
		Pipeline.TOTAL_ECLIPSE_CATACLYSM:
			return SKILL_LABELS[11]
		_:
			return "ÁP SÁT CON MỒI"


func get_defeat_tag() -> String:
	return "MALAKOR"


func get_defeat_secondary_color() -> Color:
	return Color("#ffd86b")


func get_hud_title() -> String:
	if is_defeated:
		return "★ ĐÃ ĐÁNH BẠI: CHÚA TỂ HƯ KHÔNG MALAKOR — LINH HỒN TAN VỠ! ★"
	var p_tag: String = "P1 HỘ PHÁP"
	if phase >= 3:
		p_tag = "P3 THỰC NHẬT VĨNH HẰNG"
	elif phase == 2:
		p_tag = "P2 CUỒNG NỘ HUYẾT NGUYỆT"
	return "BOSS: MALAKOR [" + p_tag + "] · " + get_pipeline_label() + get_mp_hud_badge()


func _on_mp_scaling_changed() -> void:
	_apply_phase_visuals()


func _apply_phase_visuals() -> void:
	if phase >= 3:
		touch_damage = scale_damage(32)
		if visual != null and visual.aura_light != null:
			visual.aura_light.light_color = Color("#e038ff")
			visual.aura_light.light_energy = 4.6
		if visual != null and visual.sprite_mat != null:
			visual.sprite_mat.set_shader_parameter("tint", Color(1.06, 0.90, 1.08, 1.0))
	elif phase == 2:
		touch_damage = scale_damage(26)
		if visual != null and visual.aura_light != null:
			visual.aura_light.light_color = Color("#ff5824")
			visual.aura_light.light_energy = 3.8
		if visual != null and visual.sprite_mat != null:
			visual.sprite_mat.set_shader_parameter("tint", Color(1.04, 0.96, 0.94, 1.0))
	else:
		touch_damage = scale_damage(20)
		if visual != null and visual.aura_light != null:
			visual.aura_light.light_color = Color("#ff3850")
			visual.aura_light.light_energy = 2.8
		if visual != null and visual.sprite_mat != null:
			visual.sprite_mat.set_shader_parameter("tint", Color(1.0, 1.0, 1.0, 1.0))


func force_phase_2() -> void:
	phase = 2
	hp = mini(hp, int(round(float(max_hp) * 0.55)))
	invulnerable = false
	pending_phase = 0
	_apply_phase_visuals()


func force_phase_3() -> void:
	phase = 3
	hp = mini(hp, int(round(float(max_hp) * 0.26)))
	invulnerable = false
	pending_phase = 0
	_apply_phase_visuals()


func spawn_afterimage(vfx: VfxManager, tint_override: Color = Color(0.0, 0.0, 0.0, 0.0), max_life: float = 0.28) -> void:
	if vfx == null or _albedo_sheet == null:
		return
	var tcol: Color = tint_override if tint_override.a > 0.01 else get_phase_color()
	vfx.spawn_boss_afterimage(
		_albedo_sheet,
		20,
		24,
		last_col,
		last_row,
		pos3 + Vector3(0.0, air_height, 0.0),
		QUAD_Y_BASE,
		QUAD_SIZE,
		last_cam_yaw,
		tcol,
		max_life,
		_cur_scale,
		last_cam_tilt_x
	)


func take_damage(amount: int, vfx: VfxManager, audio: AudioManager) -> bool:
	if is_defeated:
		return false
	if invulnerable:
		if vfx != null:
			vfx.spawn_burst(pos3 + Vector3(0.0, 1.8 + air_height, 0.0), Color("#d880ff"), 4, 4.0, true)
		return false
	hp = maxi(0, hp - amount)
	hit_flash = 1.0

	var p2_th: int = int(round(float(max_hp) * 0.65))
	var p3_th: int = int(round(float(max_hp) * 0.30))
	if hp > 0 and phase < 3 and hp <= p3_th:
		_begin_phase_ascension(3, vfx, audio)
	elif hp > 0 and phase < 2 and hp <= p2_th:
		_begin_phase_ascension(2, vfx, audio)
	return hp <= 0


func _begin_phase_ascension(target_ph: int, vfx: VfxManager, audio: AudioManager) -> void:
	pending_phase = target_ph
	invulnerable = true
	pipeline = Pipeline.ASCEND_ROAR
	stage = Stage.TELEGRAPH
	stage_timer = 0.36
	sub_step = 0
	step_cd = 0.0
	vel3 = Vector3.ZERO
	active_reticle = {}
	if vfx != null:
		vfx.trigger_hitstop(58)
		vfx.add_trauma(0.65)
		vfx.spawn_burst(pos3 + Vector3(0.0, 1.8 + air_height, 0.0), Color("#e038ff") if target_ph >= 3 else Color("#ff5824"), 20, 8.5, true)
	if audio != null:
		audio.play_sfx("boss_roar", 0.04, -2.0)


func choose_next_pipeline(dist: float) -> int:
	var max_sk: int = 12 if phase >= 3 else (8 if phase == 2 else 4)
	var mem_len: int = 4 if max_sk >= 12 else (3 if max_sk >= 8 else 2)
	while recent_pipelines.size() > mem_len:
		recent_pipelines.remove_at(0)

	var pool: Array[int] = []
	for sk in range(1, max_sk + 1):
		if recent_pipelines.has(sk):
			continue
		pool.append(sk)
		if phase == 1:
			if dist < 7.2 and sk == Pipeline.BLOODMOON_CLEAVE:
				pool.append(sk)
			elif dist >= 7.2 and (sk == Pipeline.PHANTOM_CHARGE or sk == Pipeline.ABYSSAL_METEORS or sk == Pipeline.SKY_GUILLOTINE):
				pool.append(sk)
		elif phase == 2:
			if sk >= 5:
				pool.append(sk)
				pool.append(sk)
			if dist > 8.5 and (sk == Pipeline.SKY_GUILLOTINE or sk == Pipeline.PHANTOM_CHARGE or sk == Pipeline.ECLIPSE_SHARD_CAGE):
				pool.append(sk)
			elif dist <= 8.5 and (sk == Pipeline.BLOODMOON_CLEAVE or sk == Pipeline.ECLIPSE_VORTEX or sk == Pipeline.GREATSWORD_BOOMERANG):
				pool.append(sk)
		else:
			if sk >= 9:
				pool.append(sk)
				pool.append(sk)
				pool.append(sk)
			elif sk >= 5:
				pool.append(sk)

	if pool.is_empty():
		for sk_fb in range(1, max_sk + 1):
			if sk_fb != last_pipeline:
				pool.append(sk_fb)
	if pool.is_empty():
		return Pipeline.BLOODMOON_CLEAVE
	return pool[randi() % pool.size()]


func start_pipeline(pipe_id: int, player_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	pipeline = pipe_id
	if pipe_id >= 1 and pipe_id <= 12:
		last_pipeline = pipe_id
		var mem_len: int = 4 if phase >= 3 else (3 if phase == 2 else 2)
		recent_pipelines.append(pipe_id)
		while recent_pipelines.size() > mem_len:
			recent_pipelines.remove_at(0)
	stage = Stage.TELEGRAPH
	sub_step = 0
	step_cd = 0.0
	active_reticle = {}
	skill_pts.clear()
	skill_floats.clear()
	invulnerable = false
	var pace: float = _get_pace()
	var focus_p: Vector3 = get_primary_target_pos(player_pos)
	_live_focus = focus_p
	var to_p: Vector3 = Vector3(focus_p.x - pos3.x, 0.0, focus_p.z - pos3.z)
	aim_dir = to_p.normalized() if to_p.length_squared() > 0.001 else Vector3.FORWARD
	_face_toward(aim_dir)
	var pcol: Color = get_phase_color()

	match pipe_id:
		Pipeline.BLOODMOON_CLEAVE:
			stage_timer = 0.38 * pace
			if vfx != null:
				vfx.spawn_burst(pos3 + Vector3(0.0, 1.5, 0.0), pcol, 10, 5.4, true)
			if audio != null:
				audio.play_sfx("boss_roar", 0.14, -6.0)
		Pipeline.PHANTOM_CHARGE:
			sub_step = (2 if phase == 1 else (3 if phase == 2 else 4)) + mini(2, maxi(0, mp_player_count - 1))
			stage_timer = 0.48 * pace
			if vfx != null:
				vfx.show_floor_dash_lane(pos3, pos3 + aim_dir * 16.5, 2.35, stage_timer)
			if audio != null:
				audio.play_sfx("boss_roar", 0.12, -5.0)
		Pipeline.ABYSSAL_METEORS:
			sub_step = 4 if phase == 1 else (6 if phase == 2 else 8)
			stage_timer = 0.40 * pace
			if vfx != null:
				vfx.spawn_burst(pos3 + Vector3(0.0, 2.2, 0.0), pcol, 12, 6.0, true)
			if audio != null:
				audio.play_sfx("boss_roar", 0.16, -6.0)
		Pipeline.SKY_GUILLOTINE:
			stage_timer = 0.36 * pace
			target_pos = Vector3(focus_p.x, 0.0, focus_p.z)
			if vfx != null:
				vfx.spawn_burst(pos3 + Vector3(0.0, 0.5, 0.0), pcol, 14, 6.2, true)
			if audio != null:
				audio.play_sfx("boss_roar", 0.08, -4.0)
		Pipeline.ECLIPSE_VORTEX:
			sub_step = 6 + mini(2, maxi(0, mp_player_count - 1))
			spiral_angle = atan2(aim_dir.z, aim_dir.x)
			stage_timer = 0.44 * pace
			if vfx != null:
				vfx.spawn_burst(pos3 + Vector3(0.0, 1.8, 0.0), pcol, 14, 6.5, true)
			if audio != null:
				audio.play_sfx("boss_roar", 0.06, -4.0)
		Pipeline.RIFT_AMBUSH:
			stage_timer = 0.30 * pace
			if vfx != null:
				spawn_afterimage(vfx, Color("#c850ff"), 0.65)
				vfx.spawn_burst(pos3 + Vector3(0.0, 1.5, 0.0), Color("#d458ff"), 16, 7.2, true)
			if audio != null:
				audio.play_sfx("magic", 0.06, -3.0)
		Pipeline.GREATSWORD_BOOMERANG:
			stage_timer = 0.40 * pace
			var strafe_s: float = 1.0 if randf() < 0.5 else -1.0
			skill_floats = [strafe_s]
			if vfx != null:
				vfx.show_floor_dash_lane(pos3, pos3 + aim_dir * 15.5, 2.45, stage_timer)
				vfx.spawn_burst(pos3 + Vector3(0.0, 1.4, 0.0), pcol, 12, 6.4, true)
			if audio != null:
				audio.play_sfx("boss_roar", 0.08, -3.5)
		Pipeline.ECLIPSE_SHARD_CAGE:
			stage_timer = 0.44 * pace
			target_pos = Vector3(focus_p.x, focus_p.y, focus_p.z)
			if vfx != null:
				vfx.spawn_burst(pos3 + Vector3(0.0, 1.8, 0.0), Color("#e038ff"), 14, 6.5, true)
			if audio != null:
				audio.play_sfx("magic", 0.06, -3.0)
		Pipeline.DEMON_WING_GALE:
			stage_timer = 0.42 * pace
			if vfx != null:
				vfx.spawn_burst(pos3 + Vector3(0.0, 1.8, 0.0), Color("#d846ff"), 14, 6.8, true)
			if audio != null:
				audio.play_sfx("boss_roar", 0.06, -2.5)
		Pipeline.ABYSSAL_RIFT_CROSS:
			stage_timer = 0.48 * pace
			target_pos = Vector3(pos3.x, pos3.y, pos3.z)
			if vfx != null:
				_spawn_cross_lanes(vfx, target_pos, 0.0, 18.0, 1.25, stage_timer, Color("#ff6488"), 0)
				_spawn_inclined_3d_cross(vfx, _muzzle_3d(), focus_p + Vector3(0.0, 0.85, 0.0), 12.5, 1.05, stage_timer, Color("#ff6488"), 0, pos3.y)
				vfx.spawn_burst(_muzzle_3d(), Color("#ff3858"), 14, 6.5, true)
			if audio != null:
				audio.play_sfx("magic", 0.05, -3.0)
		Pipeline.BLOOD_HEART_SINGULARITY:
			stage_timer = 0.42 * pace
			sub_step = 3
			if vfx != null:
				vfx.spawn_burst(pos3 + Vector3(0.0, 1.75, 0.0), Color("#ff2448"), 16, 7.0, true)
			if audio != null:
				audio.play_sfx("boss_roar", 0.05, -2.5)
		Pipeline.TOTAL_ECLIPSE_CATACLYSM:
			stage_timer = 0.46 * pace
			spiral_angle = atan2(aim_dir.z, aim_dir.x)
			if vfx != null:
				vfx.add_trauma(0.55)
				vfx.spawn_shockwave_ring(pos3, 14.0, Color("#e038ff"), 12.0, true)
				vfx.spawn_burst(pos3 + Vector3(0.0, 2.0, 0.0), Color("#e038ff"), 20, 8.8, true)
				vfx.spawn_floating_text(pos3 + Vector3(0.0, 4.1 + air_height, 0.0), "THỰC NHẬT TUYỆT DIỆT!", Color("#f08cff"), 1.38)
			if audio != null:
				audio.play_sfx("boss_roar", 0.03, -1.5)
		_:
			pipeline = Pipeline.IDLE_STALK
			stage_timer = 1.6 * pace


func force_pipeline(pipe_name: String, player_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> String:
	var low: String = pipe_name.strip_edges().to_lower()
	var pid: int = Pipeline.BLOODMOON_CLEAVE
	if low.is_valid_int():
		pid = clampi(int(low), 1, 12)
	elif low.begins_with("s") and low.substr(1).is_valid_int():
		pid = clampi(int(low.substr(1)), 1, 12)
	elif low == "b":
		pid = Pipeline.ECLIPSE_VORTEX
	elif low == "c":
		pid = Pipeline.DEMON_WING_GALE
	elif low != "":
		var matched_label: bool = false
		for idx in range(SKILL_LABELS.size()):
			if SKILL_LABELS[idx].to_lower().find(low) != -1:
				pid = idx + 1
				matched_label = true
				break
		if not matched_label:
			if low.find("cataclysm") != -1 or low.find("ultimate") != -1 or low.find("thực nhật") != -1 or low.find("thuc nhat") != -1 or low.find("tuyệt diệt") != -1 or low.find("tuyet diet") != -1 or low.find("total_eclipse") != -1:
				pid = Pipeline.TOTAL_ECLIPSE_CATACLYSM
			elif low.find("heart") != -1 or low.find("singularity") != -1 or low.find("tim") != -1 or low.find("huyết tế") != -1 or low.find("huyet te") != -1 or low.find("ấn tim") != -1 or low.find("an tim") != -1:
				pid = Pipeline.BLOOD_HEART_SINGULARITY
			elif low.find("cross") != -1 or low.find("rift_cross") != -1 or low.find("laser") != -1 or low.find("rách") != -1 or low.find("rach") != -1 or low.find("chéo") != -1 or low.find("cheo") != -1:
				pid = Pipeline.ABYSSAL_RIFT_CROSS
			elif low.find("wing") != -1 or low.find("gale") != -1 or low.find("cánh") != -1 or low.find("canh") != -1 or low.find("quét lửa") != -1 or low.find("quet lua") != -1 or low.find("quỷ vương") != -1 or low.find("quy vuong") != -1:
				pid = Pipeline.DEMON_WING_GALE
			elif low.find("cage") != -1 or low.find("shard") != -1 or low.find("lồng") != -1 or low.find("long") != -1 or low.find("giam") != -1 or low.find("hắc nguyệt") != -1 or low.find("hac nguyet") != -1:
				pid = Pipeline.ECLIPSE_SHARD_CAGE
			elif low.find("boomerang") != -1 or low.find("greatsword") != -1 or low.find("đại kiếm") != -1 or low.find("dai kiem") != -1 or low.find("hồi toàn") != -1 or low.find("hoi toan") != -1:
				pid = Pipeline.GREATSWORD_BOOMERANG
			elif low.find("rift") != -1 or low.find("ambush") != -1 or low.find("dịch") != -1 or low.find("dich") != -1 or low.find("ảnh") != -1 or low.find("anh") != -1:
				pid = Pipeline.RIFT_AMBUSH
			elif low.find("vortex") != -1 or low.find("xoáy") != -1 or low.find("xoay") != -1 or low.find("tinh") != -1:
				pid = Pipeline.ECLIPSE_VORTEX
			elif low.find("sky") != -1 or low.find("guillotine") != -1 or low.find("thiên") != -1 or low.find("thien") != -1 or low.find("nhảy") != -1 or low.find("nhay") != -1 or low.find("đoạt") != -1 or low.find("doat") != -1:
				pid = Pipeline.SKY_GUILLOTINE
			elif low.find("meteor") != -1 or low.find("trụ") != -1 or low.find("tru") != -1 or low.find("mưa") != -1 or low.find("mua") != -1 or low.find("hắc diện") != -1 or low.find("hac dien") != -1:
				pid = Pipeline.ABYSSAL_METEORS
			elif low.find("charge") != -1 or low.find("xung") != -1 or low.find("huc") != -1 or low.find("húc") != -1 or low.find("phantom") != -1:
				pid = Pipeline.PHANTOM_CHARGE
			elif low.find("cleave") != -1 or low.find("bloodmoon") != -1 or low.find("liên") != -1 or low.find("lien") != -1 or low.find("trảm") != -1 or low.find("tram") != -1:
				pid = Pipeline.BLOODMOON_CLEAVE
	start_pipeline(pid, player_pos, vfx, audio)
	return get_pipeline_label()


func _get_pace() -> float:
	var base_p: float = 0.72 if phase >= 3 else (0.86 if phase == 2 else 1.0)
	return base_p * mp_pace_mult


func _face_toward(dir: Vector3) -> void:
	if visual != null and Vector2(dir.x, dir.z).length_squared() > 0.0004:
		visual.facing_yaw = atan2(dir.x, dir.z)


func _clamp_arena(p: Vector3, margin: float = 2.8) -> Vector3:
	var lim: float = World3DMap.WORLD_BOUND - margin
	return Vector3(clampf(p.x, -lim, lim), p.y, clampf(p.z, -lim, lim))


func _muzzle_3d(y_extra: float = 0.0) -> Vector3:
	return Vector3(pos3.x, pos3.y + QUAD_Y_BASE + air_height + y_extra, pos3.z)


func _aim_vel_3d(from_p: Vector3, to_p: Vector3, spd: float, y_off: float = 0.85, pitch_bias: float = 0.0) -> Vector3:
	var d: Vector3 = Vector3(to_p.x - from_p.x, (to_p.y + y_off) - from_p.y, to_p.z - from_p.z)
	if d.length_squared() < 0.01:
		return Vector3(0.0, pitch_bias, 1.0).normalized() * spd
	var dn: Vector3 = d.normalized()
	dn.y = clampf(dn.y + pitch_bias, -0.93, 0.93)
	return dn.normalized() * spd


func step_boss(
	delta: float,
	world_map: World3DMap,
	player_pos: Vector3,
	cam: Camera3D,
	sun_dir: Vector3,
	vfx: VfxManager,
	audio: AudioManager
) -> Array[Dictionary]:
	if is_defeated:
		return step_defeat_common(
			delta, world_map, cam, sun_dir, vfx, audio,
			QUAD_Y_BASE, "malakor_native", Vector3i(16, 12, 15),
			get_phase_color(), Color("#ffd86b"),
			func() -> void: spawn_afterimage(vfx, get_phase_color(), 0.32)
		)
	anim_time += delta
	hit_flash = maxf(0.0, hit_flash - delta * 6.0)
	afterimage_cd = maxf(0.0, afterimage_cd - delta)
	var actions: Array[Dictionary] = []

	var focus_pos: Vector3 = get_primary_target_pos(player_pos)
	_live_focus = focus_pos
	var gy: float = world_map.get_ground_y(focus_pos.x, focus_pos.z)
	var to_p: Vector3 = Vector3(focus_pos.x - pos3.x, 0.0, focus_pos.z - pos3.z)
	var dist: float = maxf(0.01, to_p.length())
	var dir_p: Vector3 = to_p / dist
	var pace: float = _get_pace()
	var pcol: Color = get_phase_color()

	var col: int = int(floor(anim_time * 4.5)) % 4
	var target_scale: Vector3 = Vector3.ONE

	if cam != null and visual != null and visual.sprite_quad != null:
		var dc: Vector3 = cam.global_position - visual.sprite_quad.global_position
		if Vector2(dc.x, dc.z).length() > 0.001:
			last_cam_yaw = atan2(dc.x, dc.z)

	match pipeline:
		Pipeline.IDLE_STALK:
			stage_timer -= delta
			_face_toward(dir_p)
			var stalk_spd: float = 3.8 if phase == 1 else (4.9 if phase == 2 else 5.8)
			vel3.x = lerpf(vel3.x, dir_p.x * stalk_spd, minf(1.0, delta * 5.2))
			vel3.z = lerpf(vel3.z, dir_p.z * stalk_spd, minf(1.0, delta * 5.2))
			pos3 += vel3 * delta
			air_height = lerpf(air_height, 0.0, minf(1.0, delta * 10.0))
			col = 4 + (int(floor(anim_time * (7.0 if phase == 1 else 9.0))) % 4)
			if stage_timer <= 0.0:
				var next_p: int = choose_next_pipeline(dist)
				start_pipeline(next_p, player_pos, vfx, audio)

		Pipeline.ASCEND_ROAR:
			stage_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 12.0))
			_face_toward(dir_p)
			if stage == Stage.TELEGRAPH:
				col = 16
				air_height = lerpf(air_height, 0.55, minf(1.0, delta * 6.0))
				target_scale = Vector3(0.92, 1.12, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					stage_timer = 0.58
					if pending_phase > phase:
						phase = pending_phase
					pending_phase = 0
					_apply_phase_visuals()
					if vfx != null:
						vfx.trigger_hitstop(70)
						vfx.add_trauma(0.92)
						vfx.spawn_transformation_vfx(pos3, get_phase_color(), Color("#ffd278") if phase == 2 else Color("#ff3858"), 1.85)
						vfx.spawn_burst(pos3 + Vector3(0.0, 1.9, 0.0), get_phase_color(), 22, 10.2, true)
						vfx.spawn_shockwave_ring(pos3, 15.5, get_phase_color(), 11.5)
						if phase >= 3:
							vfx.spawn_shockwave_ring(pos3, 12.0, Color("#ff3850"), 14.5)
							vfx.spawn_floating_text(pos3 + Vector3(0.0, 3.9, 0.0), "PHASE 3 — THỰC NHẬT VĨNH HẰNG!", Color("#f08cff"), 1.45)
						else:
							vfx.spawn_floating_text(pos3 + Vector3(0.0, 3.8, 0.0), "PHASE 2 — CUỒNG NỘ HUYẾT NGUYỆT!", Color("#ff7648"), 1.38)
					if audio != null:
						audio.play_sfx("boss_roar", 0.02, -1.0)
			else:
				col = 17 + (int(floor(anim_time * 12.0)) % 3)
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 5.0))
				target_scale = Vector3(1.10, 1.08, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.12
					spawn_afterimage(vfx, get_phase_color(), 0.34)
				if stage_timer <= 0.0:
					invulnerable = false
					air_height = 0.0
					var opener: int = Pipeline.TOTAL_ECLIPSE_CATACLYSM if phase >= 3 else (Pipeline.ECLIPSE_VORTEX if randf() < 0.5 else Pipeline.GREATSWORD_BOOMERANG)
					start_pipeline(opener, player_pos, vfx, audio)

		Pipeline.BLOODMOON_CLEAVE:
			stage_timer -= delta
			if stage == Stage.TELEGRAPH:
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 12.0))
				aim_dir = dir_p
				_face_toward(aim_dir)
				col = 8
				target_scale = Vector3(1.14, 0.88, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					sub_step = 0
					stage_timer = 0.24 * pace
					vel3 = aim_dir * (14.5 if phase == 1 else 17.5)
					var spd1: float = 16.5 if phase == 1 else 19.5
					_emit_cleave_waves_at_height(actions, 1 if (phase == 1 and focus_pos.y <= gy + 1.3) else 3, 20.0, spd1, QUAD_Y_BASE, 0.0, pcol)
					_emit_multitarget_tracking_waves(actions, focus_pos, spd1 * 0.94)
					if vfx != null:
						vfx.spawn_burst(_muzzle_3d() + aim_dir * 1.2, pcol, 10, 6.5, true)
					if audio != null:
						audio.play_sfx("swing", 0.06, -3.0)
			elif stage == Stage.EXECUTE:
				pos3 += vel3 * delta
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 6.5))
				if sub_step == 0:
					col = 9 if stage_timer > 0.12 * pace else 10
					target_scale = Vector3(1.18, 0.92, 1.0)
				else:
					col = 10 if stage_timer > 0.13 * pace else 12
					var leap_h2: float = clampf((focus_pos.y - gy) * 0.55, 1.35, 3.8) if focus_pos.y > gy + 1.3 else 1.35
					air_height = lerpf(air_height, leap_h2, minf(1.0, delta * 8.0))
					target_scale = Vector3(0.95, 1.14, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.075
					spawn_afterimage(vfx, pcol, 0.24)
				if stage_timer <= 0.0:
					if sub_step == 0:
						sub_step = 1
						stage_timer = 0.26 * pace
						aim_dir = dir_p
						_face_toward(aim_dir)
						var perp_c: Vector3 = Vector3(-aim_dir.z, 0.0, aim_dir.x)
						vel3 = (aim_dir * 0.86 + perp_c * 0.42).normalized() * (15.5 if phase == 1 else 18.5)
						air_height = clampf((focus_pos.y - gy) * 0.45, 0.85, 2.8) if focus_pos.y > gy + 1.3 else 0.85
						var spd2: float = 18.2 if phase == 1 else 21.0
						var sl_kin: Dictionary = {"mode": "sine_slither", "freq": 7.5, "amp": 0.95, "phase": 0.0, "vertical": false}
						_emit_cleave_waves_at_height(actions, 3 if (phase >= 2 or focus_pos.y > gy + 1.3) else 2, 18.0, spd2, QUAD_Y_BASE, 0.04, Color("#e038ff") if phase >= 3 else Color("#ff5638"), sl_kin)
						_emit_multitarget_tracking_waves(actions, focus_pos, spd2 * 0.92)
						if vfx != null:
							vfx.spawn_burst(_muzzle_3d() + aim_dir * 1.2, pcol, 10, 7.0, true)
						if audio != null:
							audio.play_sfx("swing", 0.12, -2.5)
					else:
						stage = Stage.AFTERMATH
						stage_timer = 0.30 * pace
						aim_dir = dir_p
						_face_toward(aim_dir)
						vel3 = aim_dir * (16.5 if phase == 1 else 19.5)
						var spd3: float = 19.5 if phase == 1 else 22.5
						var tier_biases: Array[float] = [-0.06, 0.0, 0.06]
						for ti in range(tier_biases.size()):
							var h_col: Color = Color("#e038ff") if (phase >= 3 or ti == 1) else Color("#ff3850")
							var p_bias: float = tier_biases[ti]
							_emit_cleave_waves_at_height(actions, 1 if phase == 1 else (2 if ti != 1 else 3), 16.0, spd3 + float(ti) * 0.8, QUAD_Y_BASE, p_bias, h_col)
						actions.append({"type": "slam_aoe", "center": pos3, "radius": 3.1, "damage": scale_damage(20 if phase == 1 else 26), "height_max": 2.4})
						if vfx != null:
							vfx.spawn_shockwave_ring(pos3, 10.5, pcol, 11.2)
							vfx.spawn_burst(_muzzle_3d() + aim_dir * 1.2, pcol, 14, 7.6, true)
						if audio != null:
							audio.play_sfx("swing", 0.04, -2.0)
							audio.play_sfx("boss_explode", 0.08, -5.0)
			elif stage == Stage.AFTERMATH:
				pos3 += vel3 * delta
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 7.5))
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 12.0))
				col = 15 if stage_timer > 0.14 * pace else 10
				target_scale = Vector3(1.22, 0.84, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.07
					spawn_afterimage(vfx, pcol, 0.24)
				if stage_timer <= 0.0:
					air_height = 0.0
					stage = Stage.RECOVERY
					stage_timer = 0.34 * pace
			else:
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
				air_height = 0.0
				col = 11
				if stage_timer <= 0.0:
					_finish_pipeline(pace)

		Pipeline.PHANTOM_CHARGE:
			stage_timer -= delta
			if stage == Stage.TELEGRAPH:
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 12.0))
				aim_dir = dir_p
				_face_toward(aim_dir)
				var swoop_t_h: float = clampf(focus_pos.y - gy, 0.0, 6.2) if focus_pos.y > gy + 1.3 else 0.0
				air_height = lerpf(air_height, swoop_t_h, minf(1.0, delta * 7.5))
				col = 12
				target_scale = Vector3(1.18, 0.84, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					stage_timer = 0.48 if phase == 1 else 0.44
					step_cd = 0.14
					var cspd: float = 18.5 if phase == 1 else (22.0 if phase == 2 else 24.8)
					vel3 = aim_dir * cspd
					if vfx != null:
						vfx.spawn_burst(_muzzle_3d(), pcol, 12, 6.8, true)
					if audio != null:
						audio.play_sfx("swing", 0.05, -2.5)
			elif stage == Stage.EXECUTE:
				pos3 += vel3 * delta
				var swoop_e_h: float = clampf(focus_pos.y - gy, 0.0, 6.2) if focus_pos.y > gy + 1.3 else 0.0
				air_height = lerpf(air_height, swoop_e_h, minf(1.0, delta * 8.5))
				col = 9 + (int(floor(anim_time * 14.0)) % 2)
				target_scale = Vector3(1.18, 0.92, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.065
					spawn_afterimage(vfx, pcol, 0.26)
				if phase >= 2:
					step_cd -= delta
					if step_cd <= 0.0:
						step_cd = 0.16 if phase == 2 else 0.12
						var perp: Vector3 = Vector3(-aim_dir.z, 0.0, aim_dir.x)
						var orb_d: int = scale_damage(16)
						var orb_orig_pc: Vector3 = _muzzle_3d(-0.45)
						actions.append({"type": "spawn_orb", "pos": orb_orig_pc, "vel": perp * 9.5, "color": pcol, "damage": orb_d, "vfx_sheet": "res://assets/vfx/vfx_void_orb"})
						actions.append({"type": "spawn_orb", "pos": orb_orig_pc, "vel": -perp * 9.5, "color": pcol, "damage": orb_d, "vfx_sheet": "res://assets/vfx/vfx_void_orb"})
				if stage_timer <= 0.0:
					sub_step -= 1
					if sub_step > 0:
						stage = Stage.TELEGRAPH
						stage_timer = (0.38 if phase == 1 else 0.28) * pace
						var next_t: Vector3 = cycle_to_next_target(focus_pos)
						var next_gy: float = world_map.get_ground_y(next_t.x, next_t.z)
						var to_nt: Vector3 = Vector3(next_t.x - pos3.x, 0.0, next_t.z - pos3.z)
						aim_dir = to_nt.normalized() if to_nt.length_squared() > 0.001 else dir_p
						_face_toward(aim_dir)
						if vfx != null:
							vfx.show_floor_dash_lane(pos3, pos3 + aim_dir * 16.5, 2.35, stage_timer)
							if next_t.y > next_gy + 1.3 or air_height > 0.8:
								var swoop_orig: Vector3 = _muzzle_3d()
								var swoop_dir: Vector3 = _aim_vel_3d(swoop_orig, next_t, 1.0)
								vfx.spawn_hazard_lane(swoop_orig, swoop_orig + swoop_dir * 16.5, 1.35, stage_timer, pcol, 0)
					else:
						stage = Stage.AFTERMATH
						stage_timer = 0.30
						vel3 = Vector3.ZERO
						var slam_dmg_pc: int = scale_damage(20 if phase == 1 else 26)
						if air_height > 1.2:
							var air_slam_c: Vector3 = _muzzle_3d()
							actions.append({"type": "slam_aoe", "center": air_slam_c, "radius": 3.4, "damage": slam_dmg_pc, "height_max": 3.4, "is_sphere_3d": true})
							if vfx != null:
								vfx.spawn_aerial_nova_burst(air_slam_c, 3.4, pcol)
						if vfx != null:
							vfx.spawn_shockwave_ring(pos3, 11.5, pcol, 11.0)
						actions.append({"type": "slam_aoe", "center": pos3, "radius": 3.2, "damage": slam_dmg_pc, "height_max": maxf(2.2, air_height + 1.5)})
						if audio != null:
							audio.play_sfx("block_break", 0.04, -3.0)
			elif stage == Stage.AFTERMATH:
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 9.0))
				col = 15
				target_scale = Vector3(1.22, 0.82, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.RECOVERY
					stage_timer = 0.36 * pace
			else:
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 10.0))
				col = 11
				if stage_timer <= 0.0:
					air_height = 0.0
					_finish_pipeline(pace)

		Pipeline.ABYSSAL_METEORS:
			stage_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
			_face_toward(dir_p)
			if stage == Stage.TELEGRAPH:
				col = 16
				target_scale = Vector3(0.94, 1.12, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					step_cd = 0.01
					stage_timer = 2.6
			elif stage == Stage.EXECUTE:
				col = 17 + (int(floor(anim_time * 10.0)) % 3)
				air_height = lerpf(air_height, 0.45, minf(1.0, delta * 5.0))
				target_scale = Vector3(1.04, 1.06, 1.0)
				step_cd -= delta
				if step_cd <= 0.0 and sub_step > 0:
					step_cd = (0.24 if combat_targets.size() > 1 else 0.17) * pace
					var mdmg: int = scale_damage(22 if phase == 1 else (26 if phase == 2 else 30))
					var mcol: Color = Color("#e038ff") if (phase >= 3 and (sub_step % 2 == 0)) else Color("#ff3858")
					if combat_targets.size() > 1:
						for ti in range(combat_targets.size()):
							var pred_p: Vector3 = predict_target_3d(combat_targets[ti], 0.36)
							var m_spot: Vector3 = _pick_meteor_spot(pred_p, sub_step + ti)
							m_spot.y = world_map.get_ground_y(m_spot.x, m_spot.z)
							var tcol_m: Color = Color("#e038ff") if ((sub_step + ti) % 2 == 0 and phase >= 2) else Color("#ff3858")
							if vfx != null:
								vfx.spawn_ground_telegraph(m_spot, 2.15, 0.90, tcol_m, mdmg, true, get_sigil_tex(), 8.4)
								if pred_p.y > m_spot.y + 1.3 and sub_step % 2 == 0:
									vfx.spawn_aerial_sphere_aoe(pred_p + Vector3(0.0, 0.85, 0.0), 3.1, 0.72 * pace, tcol_m, scale_damage(24), m_spot.y)
					else:
						var spot: Vector3 = _pick_meteor_spot(focus_pos, sub_step)
						spot.y = world_map.get_ground_y(spot.x, spot.z)
						if vfx != null:
							vfx.spawn_ground_telegraph(spot, 2.15, 0.86, mcol, mdmg, true, get_sigil_tex(), 8.4)
							if focus_pos.y > gy + 1.3 and sub_step % 2 == 0:
								vfx.spawn_aerial_sphere_aoe(focus_pos + Vector3(0.0, 0.85, 0.0), 3.1, 0.72 * pace, pcol, scale_damage(24), gy)
					if phase >= 2 and sub_step % 2 == 1:
						var rain_orig: Vector3 = _muzzle_3d(3.6)
						var rain_vel: Vector3 = _aim_vel_3d(rain_orig, focus_pos, 12.5, 0.85, -0.14) if focus_pos.y > gy + 1.3 else Vector3(focus_pos.x - rain_orig.x, -4.5, focus_pos.z - rain_orig.z).normalized() * 11.5
						var rain_kin: Dictionary = {"mode": "rain_plunge", "grav": 14.5, "splash_count": 4, "splash_speed": 10.5, "spherical_3d": true}
						actions.append({"type": "spawn_orb", "pos": rain_orig, "vel": rain_vel, "damage": scale_damage(18), "color": mcol, "scale": 1.25, "vfx_sheet": "res://assets/vfx/vfx_void_orb", "kin": rain_kin, "lifetime": 2.2})
					if vfx != null:
						vfx.spawn_burst(_muzzle_3d(0.7), mcol, 4, 4.5, true)
					if audio != null and sub_step % 2 == 0:
						audio.play_sfx("magic", 0.14, -5.0)
					sub_step -= 1
				if sub_step <= 0:
					stage = Stage.RECOVERY
					stage_timer = 0.50 * pace
			else:
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 9.0))
				col = 19
				if stage_timer <= 0.0:
					air_height = 0.0
					_finish_pipeline(pace)

		Pipeline.SKY_GUILLOTINE:
			stage_timer -= delta
			if stage == Stage.TELEGRAPH:
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 12.0))
				_face_toward(dir_p)
				col = 12
				target_scale = Vector3(1.24, 0.78, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.WINDUP
					stage_timer = 0.78 * pace
					target_pos = Vector3(focus_pos.x, 0.0, focus_pos.z)
					skill_floats = [maxf(7.4, (focus_pos.y - gy) + 2.8)]
					if vfx != null:
						active_reticle = vfx.spawn_ground_telegraph(target_pos, 3.6, stage_timer + 0.30, pcol, 0, false, get_sigil_tex())
						for sec_t in get_secondary_targets(focus_pos):
							var sat_p: Vector3 = predict_target_xz(sec_t, 0.42)
							sat_p.y = world_map.get_ground_y(sat_p.x, sat_p.z)
							vfx.spawn_ground_telegraph(sat_p, 2.45, stage_timer + 0.24, Color("#e038ff"), scale_damage(24 if phase < 3 else 30), true, get_sigil_tex(), 8.4)
						vfx.spawn_burst(pos3 + Vector3(0.0, 0.6, 0.0), pcol, 16, 7.5, true)
					if audio != null:
						audio.play_sfx("jump", 0.06, -2.0)
			elif stage == Stage.WINDUP:
				var base_apex: float = skill_floats[0] if not skill_floats.is_empty() else 7.4
				var apex_h: float = maxf(base_apex, (focus_pos.y - gy) + 2.8)
				var prog_air: float = clampf(1.0 - (stage_timer / maxf(0.1, 0.78 * pace)), 0.0, 1.0)
				air_height = sin(minf(1.0, prog_air * 1.15) * PI * 0.5) * apex_h
				target_pos.x = lerpf(target_pos.x, focus_pos.x, minf(1.0, delta * 6.5))
				target_pos.z = lerpf(target_pos.z, focus_pos.z, minf(1.0, delta * 6.5))
				pos3.x = lerpf(pos3.x, target_pos.x, minf(1.0, delta * 5.8))
				pos3.z = lerpf(pos3.z, target_pos.z, minf(1.0, delta * 5.8))
				_face_toward(dir_p)
				if not active_reticle.is_empty():
					active_reticle["center"] = Vector3(target_pos.x, world_map.get_ground_y(target_pos.x, target_pos.z), target_pos.z)
				col = 13
				target_scale = Vector3(0.86, 1.20, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.08
					spawn_afterimage(vfx, pcol, 0.25)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					stage_timer = 0.26
					pos3.x = target_pos.x
					pos3.z = target_pos.z
					skill_floats = [air_height]
					if focus_pos.y > gy + 1.3:
						var cleave_c: Vector3 = focus_pos + Vector3(0.0, 0.85, 0.0)
						actions.append({
							"type": "slam_aoe",
							"center": cleave_c,
							"radius": 4.2,
							"damage": scale_damage(24),
							"height_max": 4.2,
							"is_sphere_3d": true,
						})
						if vfx != null:
							vfx.spawn_aerial_nova_burst(cleave_c, 4.2, pcol)
					if audio != null:
						audio.play_sfx("swing", 0.04, -2.0)
			elif stage == Stage.EXECUTE:
				var start_h_sg: float = skill_floats[0] if not skill_floats.is_empty() else 7.4
				var prog_dive: float = clampf(1.0 - (stage_timer / 0.26), 0.0, 1.0)
				air_height = lerpf(start_h_sg, 0.0, prog_dive * prog_dive)
				col = 14
				target_scale = Vector3(0.84, 1.26, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.045
					spawn_afterimage(vfx, pcol, 0.24)
				if stage_timer <= 0.0:
					air_height = 0.0
					active_reticle = {}
					stage = Stage.AFTERMATH
					stage_timer = 0.36
					if vfx != null:
						vfx.trigger_hitstop(45)
						vfx.add_trauma(0.78)
						vfx.spawn_burst(pos3 + Vector3(0.0, 0.7, 0.0), pcol, 24, 9.5, true)
						vfx.spawn_shockwave_ring(pos3, 14.0, pcol, 11.8)
					actions.append({"type": "slam_aoe", "center": pos3, "radius": 3.8, "damage": scale_damage(28 if phase < 3 else 34), "height_max": 6.2})
					var n_radial: int = (8 if phase < 3 else 12) + mini(4, maxi(0, mp_player_count - 1))
					var base_ang: float = atan2(dir_p.z, dir_p.x)
					var orb_sl_d: int = scale_damage(18 if phase < 3 else 22)
					var is_air_sg: bool = focus_pos.y > gy + 1.3
					var center_pitch_sg: float = 0.0
					var orig_sg_o: Vector3 = pos3 + Vector3(0.0, 1.0, 0.0)
					if is_air_sg:
						var to_air_sg: Vector3 = (focus_pos + Vector3(0.0, 0.85, 0.0)) - orig_sg_o
						center_pitch_sg = clampf(atan2(to_air_sg.y, maxf(1.5, Vector2(to_air_sg.x, to_air_sg.z).length())), 0.0, 0.90)
					var pitch_bands_sg: Array[float] = [-0.18, 0.0, 0.22]
					for ri in range(n_radial):
						var ra: float = base_ang + float(ri) * TAU / float(n_radial)
						var r_pitch: float = clampf(center_pitch_sg + (pitch_bands_sg[ri % 3] if is_air_sg else 0.0), -0.35, 1.0)
						var r_spd: float = 11.5 if phase < 3 else 13.5
						var rvel: Vector3 = Vector3(cos(ra) * cos(r_pitch), sin(r_pitch), sin(ra) * cos(r_pitch)) * r_spd
						var rcol: Color = Color("#e038ff") if (phase >= 3 and (ri % 2 == 0)) else Color("#ff4658")
						actions.append({"type": "spawn_orb", "pos": orig_sg_o, "vel": rvel, "color": rcol, "damage": orb_sl_d, "vfx_sheet": "res://assets/vfx/vfx_void_orb"})
					for sec_s in get_secondary_targets(focus_pos):
						var sp_s: Vector3 = predict_target_3d(sec_s, 0.25)
						if (sp_s - orig_sg_o).length_squared() > 0.04:
							actions.append({"type": "spawn_orb", "pos": orig_sg_o, "vel": _aim_vel_3d(orig_sg_o, sp_s, 14.8, 0.85, 0.0), "color": Color("#ff7048"), "damage": orb_sl_d, "vfx_sheet": "res://assets/vfx/vfx_void_orb"})
					if audio != null:
						audio.play_sfx("boss_explode", 0.06, -4.0)
			elif stage == Stage.AFTERMATH:
				col = 15
				target_scale = Vector3(1.30, 0.74, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.RECOVERY
					stage_timer = 0.42 * pace
			else:
				col = 15 if stage_timer > 0.20 else 0
				if stage_timer <= 0.0:
					_finish_pipeline(pace)

		Pipeline.ECLIPSE_VORTEX:
			stage_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
			_face_toward(dir_p)
			var v_hov: float = clampf((focus_pos.y - gy) * 0.45, 0.85, 3.2) if focus_pos.y > gy + 1.3 else 0.85
			if stage == Stage.TELEGRAPH:
				col = 16
				air_height = lerpf(air_height, v_hov, minf(1.0, delta * 5.0))
				target_scale = Vector3(0.94, 1.10, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					step_cd = 0.01
					stage_timer = 3.0
			elif stage == Stage.EXECUTE:
				col = 17 + (int(floor(anim_time * 11.0)) % 3)
				air_height = v_hov + sin(anim_time * 8.0) * 0.14
				target_scale = Vector3(1.05, 1.05, 1.0)
				step_cd -= delta
				if step_cd <= 0.0 and sub_step > 0:
					step_cd = 0.27 * pace
					spiral_angle += 0.44
					var arms: int = (3 if phase < 3 else 4) + mini(3, maxi(0, mp_player_count - 1))
					var vx_dmg: int = scale_damage(18 if phase < 3 else 21)
					var orig_vx: Vector3 = _muzzle_3d()
					var to_air_vx: Vector3 = (focus_pos + Vector3(0.0, 0.85, 0.0)) - orig_vx
					var is_air_vx: bool = focus_pos.y > gy + 1.3 or absf(to_air_vx.y) > 0.9
					var base_pitch_vx: float = clampf(atan2(to_air_vx.y, maxf(1.5, Vector2(to_air_vx.x, to_air_vx.z).length())), -0.85, 0.85) if is_air_vx else 0.0
					var pitch_bands_vx: Array[float] = [-0.14, 0.0, 0.16]
					var spd_vx1: float = 11.2 if phase < 3 else 12.6
					for ai in range(arms):
						var a1: float = spiral_angle + float(ai) * TAU / float(arms)
						var p_vx: float = clampf(base_pitch_vx + (pitch_bands_vx[ai % 3] if is_air_vx else 0.0), -0.95, 0.95)
						var v1: Vector3 = Vector3(cos(a1) * cos(p_vx), sin(p_vx), sin(a1) * cos(p_vx)) * spd_vx1
						actions.append({"type": "spawn_orb", "pos": orig_vx, "vel": v1, "color": Color("#ff3850"), "damage": vx_dmg, "vfx_sheet": "res://assets/vfx/vfx_void_orb"})
					var counter_arms: int = 3 if phase < 3 else 4
					var climb_v: float = clampf((focus_pos.y - gy) * 0.65, 0.8, 3.8)
					for bi in range(counter_arms):
						var a2: float = -spiral_angle * 1.15 + float(bi) * TAU / float(counter_arms) + 0.39
						var p_vx2: float = clampf(base_pitch_vx + 0.12, -0.95, 0.95) if is_air_vx else 0.0
						var v2: Vector3 = Vector3(cos(a2) * cos(p_vx2), sin(p_vx2), sin(a2) * cos(p_vx2)) * 10.4
						var sp_kin: Dictionary = {}
						if sub_step % 2 == 1:
							sp_kin = {"mode": "spiral_expand", "center": pos3, "angle": a2, "radius": 1.6, "ang_vel": -2.8, "rad_vel": 4.2, "base_y": orig_vx.y, "y_osc": 0.32, "climb_vel": climb_v}
						actions.append({"type": "spawn_orb", "pos": Vector3(pos3.x + cos(a2) * 1.4, orig_vx.y, pos3.z + sin(a2) * 1.4), "vel": v2, "color": Color("#d846ff"), "damage": vx_dmg, "vfx_sheet": "res://assets/vfx/vfx_void_orb", "kin": sp_kin, "lifetime": 2.4})
					if combat_targets.size() > 1 and sub_step % 2 == 0:
						for ct_v in combat_targets:
							var tp_v: Vector3 = predict_target_3d(ct_v, 0.28)
							if (tp_v - orig_vx).length_squared() > 0.04:
								actions.append({"type": "spawn_orb", "pos": orig_vx, "vel": _aim_vel_3d(orig_vx, tp_v, 14.6, 0.85, 0.0), "color": Color("#ff9838"), "damage": vx_dmg, "vfx_sheet": "res://assets/vfx/vfx_void_orb"})
					if sub_step == 4:
						var min_cnt: int = 1 + maxi(0, (mp_player_count - 1) / 2)
						for _mi in range(min_cnt):
							actions.append({"type": "spawn_minion", "pos": pos3 + Vector3(randf_range(-3.6, 3.6), 0.0, randf_range(-3.6, 3.6))})
					if audio != null and sub_step % 2 == 0:
						audio.play_sfx("magic", 0.12, -4.5)
					sub_step -= 1
				if sub_step <= 0:
					stage = Stage.AFTERMATH
					stage_timer = 0.34
					if vfx != null:
						vfx.spawn_shockwave_ring(pos3, 12.5, pcol, 11.2)
			elif stage == Stage.AFTERMATH:
				col = 19
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 9.0))
				if stage_timer <= 0.0:
					air_height = 0.0
					stage = Stage.RECOVERY
					stage_timer = 0.40 * pace
			else:
				col = 0
				if stage_timer <= 0.0:
					_finish_pipeline(pace)

		Pipeline.RIFT_AMBUSH:
			stage_timer -= delta
			if stage == Stage.TELEGRAPH:
				vel3 = Vector3.ZERO
				col = 16
				target_scale = Vector3(0.84, 1.18, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.WINDUP
					stage_timer = 0.42 * pace
					spawn_afterimage(vfx, Color("#c850ff"), 0.65)
					var ambush_p: Vector3 = get_farthest_target_pos(focus_pos)
					var to_amb: Vector3 = Vector3(ambush_p.x - pos3.x, 0.0, ambush_p.z - pos3.z)
					var amb_dir: Vector3 = to_amb.normalized() if to_amb.length_squared() > 0.001 else dir_p
					var flank_ang: float = atan2(-amb_dir.z, -amb_dir.x) + (0.65 if randf() < 0.5 else -0.65)
					var dest: Vector3 = _clamp_arena(Vector3(ambush_p.x + cos(flank_ang) * 4.5, 0.0, ambush_p.z + sin(flank_ang) * 4.5), 3.0)
					pos3.x = dest.x
					pos3.z = dest.z
					pos3.y = world_map.get_ground_y(pos3.x, pos3.z)
					air_height = clampf(ambush_p.y - pos3.y, 0.0, 6.8)
					var to_p2: Vector3 = Vector3(ambush_p.x - pos3.x, 0.0, ambush_p.z - pos3.z)
					aim_dir = to_p2.normalized() if to_p2.length_squared() > 0.001 else Vector3.FORWARD
					_face_toward(aim_dir)
					if vfx != null:
						var amb_muzzle: Vector3 = _muzzle_3d()
						vfx.spawn_burst(amb_muzzle, Color("#e038ff"), 18, 7.8, true)
						vfx.show_floor_dash_lane(pos3, pos3 + aim_dir * 12.0, 2.2, stage_timer)
						if air_height > 0.6:
							vfx.spawn_hazard_lane(amb_muzzle, ambush_p + Vector3(0.0, 0.85, 0.0), 1.35, stage_timer, Color("#e038ff"), 0)
					if audio != null:
						audio.play_sfx("magic", 0.04, -2.0)
			elif stage == Stage.WINDUP:
				col = 8
				target_scale = Vector3(1.14, 0.90, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					stage_timer = 0.28
					vel3 = aim_dir * 17.5
					var amb_tgt: Vector3 = get_farthest_target_pos(focus_pos)
					_emit_cleave_waves_at_height(actions, 3, 20.0, 22.0, QUAD_Y_BASE, 0.0, Color("#e038ff"))
					# 3D X-slash cross-cleave converging through flying player at focus_pos.y + 0.85
					var muzzle_r: Vector3 = _muzzle_3d()
					var perp_x: Vector3 = Vector3(-aim_dir.z, 0.0, aim_dir.x)
					var x_dmg: int = scale_damage(20 if phase < 3 else 26)
					var x_left_orig: Vector3 = muzzle_r + perp_x * 1.45
					var x_right_orig: Vector3 = muzzle_r - perp_x * 1.45
					var x_left_vel: Vector3 = _aim_vel_3d(x_left_orig, amb_tgt, 21.5, 0.85, 0.0)
					var x_right_vel: Vector3 = _aim_vel_3d(x_right_orig, amb_tgt, 21.5, 0.85, 0.0)
					actions.append({"type": "spawn_wave", "pos": x_left_orig, "vel": x_left_vel, "damage": x_dmg, "color": Color("#ff3858"), "scale": 1.34, "vfx_sheet": get_proj_sheet()})
					actions.append({"type": "spawn_wave", "pos": x_right_orig, "vel": x_right_vel, "damage": x_dmg, "color": Color("#ff3858"), "scale": 1.34, "vfx_sheet": get_proj_sheet()})
					_emit_multitarget_tracking_waves(actions, amb_tgt, 19.5)
					if vfx != null:
						vfx.spawn_shockwave_ring(pos3, 9.0, Color("#e038ff"), 12.5)
						vfx.spawn_burst(muzzle_r + aim_dir * 1.1, Color("#e038ff"), 14, 7.5, true)
					if audio != null:
						audio.play_sfx("swing", 0.05, -2.0)
			elif stage == Stage.EXECUTE:
				pos3 += vel3 * delta
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 6.5))
				col = 9 if stage_timer > 0.14 else 10
				target_scale = Vector3(1.18, 0.92, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.055
					spawn_afterimage(vfx, Color("#e038ff"), 0.30)
				if stage_timer <= 0.0:
					stage = Stage.RECOVERY
					stage_timer = 0.38 * pace
			else:
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 10.0))
				col = 11
				if stage_timer <= 0.0:
					air_height = 0.0
					_finish_pipeline(pace)

		Pipeline.GREATSWORD_BOOMERANG:
			stage_timer -= delta
			var strafe_s: float = skill_floats[0] if not skill_floats.is_empty() else 1.0
			if stage == Stage.TELEGRAPH:
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 12.0))
				aim_dir = dir_p
				_face_toward(aim_dir)
				col = 8
				target_scale = Vector3(1.18, 0.88, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.WINDUP
					stage_timer = 0.40 * pace
					step_cd = 0.12
					var perp_b: Vector3 = Vector3(-aim_dir.z, 0.0, aim_dir.x)
					var throw_orig: Vector3 = _muzzle_3d()
					var ret_pos: Vector3 = _muzzle_3d()
					var boom_vel: Vector3 = _aim_vel_3d(throw_orig, focus_pos, 21.5, 0.85, 0.0)
					var boom_dmg: int = scale_damage(26 if phase < 3 else 32)
					var boom_kin: Dictionary = {
						"mode": "boomerang",
						"out_time": 0.66,
						"hover_time": 0.22,
						"return_pos": ret_pos,
						"return_speed": 22.5,
					}
					actions.append({
						"type": "spawn_wave",
						"pos": throw_orig,
						"vel": boom_vel,
						"damage": boom_dmg,
						"color": Color("#ff3850") if phase < 3 else Color("#ff42c8"),
						"scale": 2.40,
						"vfx_sheet": get_proj_sheet(),
						"kin": boom_kin,
						"lifetime": 2.8,
					})
					if phase >= 2:
						var main_v_b: Vector3 = _aim_vel_3d(throw_orig, focus_pos, 18.5, 0.85, 0.0)
						for s_ang in [-0.34, 0.34]:
							var side_vel: Vector3 = main_v_b.rotated(Vector3.UP, s_ang)
							var side_kin: Dictionary = {
								"mode": "boomerang",
								"out_time": 0.56,
								"hover_time": 0.16,
								"return_pos": ret_pos,
								"return_speed": 20.5,
							}
							actions.append({
								"type": "spawn_wave",
								"pos": throw_orig,
								"vel": side_vel,
								"damage": scale_damage(18 if phase == 2 else 22),
								"color": Color("#ff6838"),
								"scale": 1.48,
								"vfx_sheet": get_proj_sheet(),
								"kin": side_kin,
								"lifetime": 2.5,
							})
					var dash_spd1: float = 17.5 if phase < 3 else 20.5
					vel3 = (perp_b * strafe_s * 0.90 + aim_dir * 0.36).normalized() * dash_spd1
					_face_toward(dir_p)
					if vfx != null:
						vfx.spawn_shockwave_ring(pos3, 9.0, pcol, 12.0, true)
					if audio != null:
						audio.play_sfx("swing", 0.04, -2.0)
			elif stage == Stage.WINDUP:
				pos3 += vel3 * delta
				_face_toward(dir_p)
				col = 9
				target_scale = Vector3(1.20, 0.90, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.06
					spawn_afterimage(vfx, pcol, 0.24)
				step_cd -= delta
				if step_cd <= 0.0:
					step_cd = 0.22 * pace
					var orb_orig_b: Vector3 = _muzzle_3d()
					var claw_v: Vector3 = _aim_vel_3d(orb_orig_b, focus_pos, 14.5, 0.85, 0.0)
					actions.append({"type": "spawn_orb", "pos": orb_orig_b, "vel": claw_v, "damage": scale_damage(16), "color": pcol, "scale": 1.10, "vfx_sheet": "res://assets/vfx/vfx_void_orb"})
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					stage_timer = 0.42 * pace
					var perp_b2: Vector3 = Vector3(-dir_p.z, 0.0, dir_p.x)
					var dash_spd2: float = 18.0 if phase < 3 else 21.2
					vel3 = (-perp_b2 * strafe_s * 0.85 + dir_p * 0.48).normalized() * dash_spd2
					_emit_cleave_waves_at_height(actions, 2 if phase < 3 else 3, 15.0, 18.5, QUAD_Y_BASE, 0.0, Color("#ff5824"))
					_emit_multitarget_tracking_waves(actions, focus_pos, 18.5)
					if audio != null:
						audio.play_sfx("swing", 0.12, -2.5)
			elif stage == Stage.EXECUTE:
				pos3 += vel3 * delta
				_face_toward(dir_p)
				col = 10
				target_scale = Vector3(1.18, 0.92, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.06
					spawn_afterimage(vfx, Color("#ff6838"), 0.25)
				if stage_timer <= 0.0:
					stage = Stage.AFTERMATH
					stage_timer = 0.26 * pace
					vel3 = Vector3.ZERO
					if vfx != null:
						vfx.spawn_burst(_muzzle_3d(), pcol, 14, 7.2, true)
						vfx.spawn_shockwave_ring(pos3, 9.5, pcol, 11.5, true)
					if audio != null:
						audio.play_sfx("block_break", 0.08, -3.5)
			elif stage == Stage.AFTERMATH:
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
				col = 11
				target_scale = Vector3(1.12, 0.94, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.RECOVERY
					stage_timer = 0.30 * pace
			else:
				col = 0
				if stage_timer <= 0.0:
					_finish_pipeline(pace)

		Pipeline.ECLIPSE_SHARD_CAGE:
			stage_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
			_face_toward(dir_p)
			var cage_hov: float = clampf((focus_pos.y - gy) * 0.45, 1.25, 3.8) if focus_pos.y > gy + 1.3 else 1.25
			if stage == Stage.TELEGRAPH:
				col = 16
				air_height = lerpf(air_height, cage_hov, minf(1.0, delta * 6.0))
				target_scale = Vector3(0.92, 1.14, 1.0)
				target_pos = target_pos.lerp(focus_pos, minf(1.0, delta * 5.0))
				if stage_timer <= 0.0:
					stage = Stage.WINDUP
					stage_timer = 0.98 * pace
					sub_step = 0
					var cage_c: Vector3 = Vector3(focus_pos.x, gy, focus_pos.z)
					var halo_center: Vector3 = Vector3(focus_pos.x, focus_pos.y + 0.85, focus_pos.z)
					if vfx != null:
						vfx.spawn_ground_telegraph(cage_c, 5.6, 0.96 * pace, Color("#e038ff"), 0, false, get_sigil_tex())
					var n_shards: int = 7 if phase >= 3 else 5
					var a0_c: float = randf_range(0.0, TAU)
					var r_cage: float = 5.4
					var sh_dmg: int = scale_damage(20 if phase < 3 else 25)
					var halt_t: float = 0.34 * pace
					var fire_t: float = 0.92 * pace
					var snipe_spd: float = 24.5 if phase >= 3 else 21.5
					for si in range(n_shards):
						var ang_s: float = a0_c + float(si) * TAU / float(n_shards)
						var y_ring_off: float = sin(ang_s * 2.0) * 0.55
						var sh_pos: Vector3 = _clamp_arena(Vector3(halo_center.x + cos(ang_s) * r_cage, maxf(gy + 0.55, halo_center.y + y_ring_off), halo_center.z + sin(ang_s) * r_cage), 2.5)
						var tang_v: Vector3 = Vector3(-sin(ang_s), 0.08, cos(ang_s)).normalized() * 5.0
						var sh_kin: Dictionary = {"mode": "halt_and_snipe", "halt_at": halt_t, "fire_at": fire_t, "snipe_speed": snipe_spd}
						var sh_col: Color = Color("#e038ff") if (si % 2 == 0) else Color("#ff3858")
						actions.append({"type": "spawn_orb", "pos": sh_pos, "vel": tang_v, "damage": sh_dmg, "color": sh_col, "scale": 1.24, "vfx_sheet": "res://assets/vfx/vfx_void_orb", "kin": sh_kin, "lifetime": 2.4})
						if vfx != null:
							vfx.spawn_burst(sh_pos, sh_col, 4, 3.6, true)
							vfx.spawn_hazard_lane(sh_pos, halo_center, 0.48, fire_t, sh_col, 0)
					for sec_c in get_secondary_targets(focus_pos):
						var sp_sec: Vector3 = sec_c.get("pos", focus_pos)
						var halo_sec: Vector3 = Vector3(sp_sec.x, sp_sec.y + 0.85, sp_sec.z)
						var sec_gy: float = world_map.get_ground_y(sp_sec.x, sp_sec.z)
						var a0_sec: float = randf_range(0.0, TAU)
						for sci in range(3):
							var ang_sc: float = a0_sec + float(sci) * TAU / 3.0
							var pos_sc: Vector3 = _clamp_arena(Vector3(halo_sec.x + cos(ang_sc) * 4.5, maxf(sec_gy + 0.55, halo_sec.y + sin(ang_sc * 2.0) * 0.45), halo_sec.z + sin(ang_sc) * 4.5), 2.5)
							var tang_sc: Vector3 = Vector3(-sin(ang_sc), 0.06, cos(ang_sc)).normalized() * 4.6
							var kin_sc: Dictionary = {"mode": "halt_and_snipe", "halt_at": halt_t, "fire_at": fire_t, "snipe_speed": snipe_spd * 0.92}
							actions.append({"type": "spawn_orb", "pos": pos_sc, "vel": tang_sc, "damage": sh_dmg, "color": Color("#e038ff"), "scale": 1.15, "vfx_sheet": "res://assets/vfx/vfx_void_orb", "kin": kin_sc, "lifetime": 2.4})
							if vfx != null:
								vfx.spawn_hazard_lane(pos_sc, halo_sec, 0.45, fire_t, Color("#e038ff"), 0)
					if audio != null:
						audio.play_sfx("magic", 0.12, -2.5)
			elif stage == Stage.WINDUP:
				col = 17 + (int(floor(anim_time * 10.0)) % 3)
				air_height = cage_hov + sin(anim_time * 7.0) * 0.12
				target_scale = Vector3(1.06, 1.06, 1.0)
				if sub_step == 0 and stage_timer <= 0.10 * pace:
					sub_step = 1
					if vfx != null:
						vfx.spawn_shockwave_ring(pos3, 11.0, Color("#e038ff"), 12.0, true)
					if audio != null:
						audio.play_sfx("swing", 0.04, -2.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					stage_timer = 0.42 * pace
			elif stage == Stage.EXECUTE:
				col = 19
				air_height = lerpf(air_height, 0.25, minf(1.0, delta * 7.0))
				if stage_timer <= 0.0:
					stage = Stage.RECOVERY
					stage_timer = 0.34 * pace
			else:
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 10.0))
				col = 0
				if stage_timer <= 0.0:
					air_height = 0.0
					_finish_pipeline(pace)

		Pipeline.DEMON_WING_GALE:
			stage_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
			_face_toward(dir_p)
			var gale_hov: float = clampf((focus_pos.y - gy) * 0.45, 1.65, 3.6) if focus_pos.y > gy + 1.3 else 1.65
			if stage == Stage.TELEGRAPH:
				col = 16
				air_height = lerpf(air_height, gale_hov, minf(1.0, delta * 6.0))
				target_scale = Vector3(1.24, 0.88, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					sub_step = 3
					step_cd = 0.01
					stage_timer = 1.65 * pace
			elif stage == Stage.EXECUTE:
				air_height = gale_hov + sin(anim_time * 10.0) * 0.18
				col = 17 + (int(floor(anim_time * 12.0)) % 3)
				target_scale = Vector3(1.26 + 0.10 * sin(anim_time * 16.0), 0.90, 1.0)
				var gale_str: float = 8.0 if sub_step >= 3 else -12.5
				actions.append({"type": "pull_push", "center": _muzzle_3d(), "radius": 16.5, "strength": gale_str, "vertical_mult": 0.90})
				step_cd -= delta
				if step_cd <= 0.0 and sub_step > 0:
					step_cd = 0.42 * pace
					aim_dir = dir_p
					_face_toward(aim_dir)
					var right_w: Vector3 = Vector3(-aim_dir.z, 0.0, aim_dir.x)
					var n_feathers: int = 9 if phase >= 3 else 7
					var half_n: int = n_feathers / 2
					var f_dmg: int = scale_damage(19 if phase < 3 else 23)
					var muzzle_g: Vector3 = _muzzle_3d()
					var center_f_vel: Vector3 = _aim_vel_3d(muzzle_g, focus_pos, 8.2, 0.85, 0.0)
					for fi in range(n_feathers):
						var off_i: int = fi - half_n
						var abs_i: float = float(abs(off_i))
						var sp_f: Vector3 = _clamp_arena(muzzle_g + aim_dir * (1.85 - abs_i * 0.32) + right_w * (float(off_i) * 0.72), 2.2)
						sp_f.y = muzzle_g.y + abs_i * 0.08
						var f_vel: Vector3 = center_f_vel.rotated(Vector3.UP, deg_to_rad(float(off_i) * 7.5))
						var f_col: Color = Color("#ff3858") if (fi % 2 == 0) else Color("#d846ff")
						var f_kin: Dictionary = {"mode": "accel_lance", "accel": 24.0 if phase < 3 else 28.0, "max_speed": 27.0 if phase < 3 else 30.0}
						actions.append({
							"type": "spawn_wave",
							"pos": sp_f,
							"vel": f_vel,
							"damage": f_dmg,
							"color": f_col,
							"scale": 1.18,
							"vfx_sheet": get_proj_sheet(),
							"kin": f_kin,
							"lifetime": 2.4,
						})
					_emit_multitarget_tracking_waves(actions, focus_pos, 18.5)
					if vfx != null:
						vfx.spawn_burst(muzzle_g + right_w * 1.9, Color("#ff3858"), 8, 6.2, true)
						vfx.spawn_burst(muzzle_g - right_w * 1.9, Color("#d846ff"), 8, 6.2, true)
						vfx.spawn_shockwave_ring(pos3, 11.0, Color("#d846ff"), 13.0, true)
					if audio != null:
						audio.play_sfx("swing", 0.08, -2.5)
					sub_step -= 1
				if (sub_step <= 0 and step_cd <= 0.14 * pace) or stage_timer <= 0.0:
					stage = Stage.AFTERMATH
					stage_timer = 0.28 * pace
			elif stage == Stage.AFTERMATH:
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 9.0))
				col = 11
				if stage_timer <= 0.0:
					air_height = 0.0
					stage = Stage.RECOVERY
					stage_timer = 0.32 * pace
			else:
				air_height = 0.0
				col = 0
				if stage_timer <= 0.0:
					_finish_pipeline(pace)

		Pipeline.ABYSSAL_RIFT_CROSS:
			stage_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
			_face_toward(dir_p)
			var rift_hov: float = clampf((focus_pos.y - gy) * 0.40, 1.05, 3.4) if focus_pos.y > gy + 1.3 else 1.05
			if stage == Stage.TELEGRAPH:
				col = 16
				air_height = lerpf(air_height, rift_hov, minf(1.0, delta * 6.0))
				target_scale = Vector3(0.92, 1.14, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					sub_step = 0
					stage_timer = 0.62 * pace
					if vfx != null:
						var beam_d1: int = scale_damage(26 if phase < 3 else 30)
						var air_hit1: Vector3 = focus_pos + Vector3(0.0, 0.85, 0.0)
						_spawn_cross_lanes(vfx, target_pos, 0.0, 18.5, 2.05, stage_timer, Color("#ff3858"), beam_d1)
						_spawn_inclined_3d_cross(vfx, _muzzle_3d(), air_hit1, 13.5, 1.85, stage_timer, Color("#ff3858"), beam_d1, gy)
						_spawn_cross_lanes(vfx, target_pos, PI * 0.25, 18.5, 1.25, stage_timer, Color("#e038ff"), 0)
						vfx.add_trauma(0.55)
						vfx.spawn_shockwave_ring(target_pos, 13.5, Color("#ff3858"), 12.5, true)
					if audio != null:
						audio.play_sfx("boss_explode", 0.08, -3.5)
			elif stage == Stage.EXECUTE:
				col = 9 if (sub_step % 2 == 0) else 10
				target_scale = Vector3(1.16, 0.94, 1.0)
				if stage_timer <= 0.0:
					if sub_step == 0:
						sub_step = 1
						stage_timer = 0.68 * pace
						if vfx != null:
							var beam_d2: int = scale_damage(28 if phase < 3 else 32)
							var air_hit2: Vector3 = focus_pos + Vector3(0.0, 0.85, 0.0)
							_spawn_cross_lanes(vfx, target_pos, PI * 0.25, 18.5, 2.15, stage_timer, Color("#e038ff"), beam_d2)
							_spawn_inclined_3d_cross(vfx, _muzzle_3d(), air_hit2, 14.0, 1.95, stage_timer, Color("#e038ff"), beam_d2, gy)
							vfx.add_trauma(0.65)
							vfx.spawn_shockwave_ring(target_pos, 14.5, Color("#e038ff"), 13.0, true)
						var z_dmg: int = scale_damage(18 if phase < 3 else 22)
						var orig_z: Vector3 = _muzzle_3d()
						var z_pitch: float = 0.0
						if focus_pos.y > gy + 1.3:
							var dz3: Vector3 = (focus_pos + Vector3(0.0, 0.85, 0.0)) - orig_z
							z_pitch = clampf(atan2(dz3.y, maxf(1.5, Vector2(dz3.x, dz3.z).length())), 0.0, 0.85)
						for zi in range(4):
							var za: float = float(zi) * PI * 0.5
							var zv: Vector3 = Vector3(cos(za) * cos(z_pitch), sin(z_pitch), sin(za) * cos(z_pitch)) * 13.2
							var zkin: Dictionary = {"mode": "zigzag_bolt", "interval": 0.22, "angle": 0.72, "zig_sign": 1.0 if (zi % 2 == 0) else -1.0}
							actions.append({"type": "spawn_orb", "pos": orig_z, "vel": zv, "damage": z_dmg, "color": Color("#e038ff"), "scale": 1.15, "vfx_sheet": "res://assets/vfx/vfx_void_orb", "kin": zkin, "lifetime": 2.4})
						if audio != null:
							audio.play_sfx("swing", 0.05, -2.0)
							audio.play_sfx("boss_explode", 0.10, -4.0)
					else:
						stage = Stage.RECOVERY
						stage_timer = 0.36 * pace
			else:
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 9.0))
				col = 11
				if stage_timer <= 0.0:
					air_height = 0.0
					_finish_pipeline(pace)

		Pipeline.BLOOD_HEART_SINGULARITY:
			stage_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
			_face_toward(dir_p)
			if stage == Stage.TELEGRAPH:
				col = 16
				air_height = lerpf(air_height, 0.95, minf(1.0, delta * 6.0))
				target_scale = Vector3(0.90, 1.15, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.EXECUTE
					step_cd = 0.01
					stage_timer = 2.25 * pace
			elif stage == Stage.EXECUTE:
				air_height = 0.95 + sin(anim_time * 7.5) * 0.12
				col = 17 + (int(floor(anim_time * 10.0)) % 3)
				var chest_c: Vector3 = _muzzle_3d()
				actions.append({"type": "pull_push", "center": chest_c, "radius": 16.5, "strength": 10.5 if phase >= 3 else 8.5, "vertical_mult": 0.92})
				step_cd -= delta
				if step_cd <= 0.0 and sub_step > 0:
					step_cd = 0.65 * pace
					var pulse_idx: int = 4 - sub_step
					_cur_scale = Vector3(1.26, 1.22, 1.0)
					if vfx != null:
						vfx.spawn_shockwave_ring(pos3, 10.5, Color("#ff2448"), 10.8, true)
						vfx.spawn_burst(chest_c, Color("#ff2448"), 12, 6.8, true)
						if sub_step == 2:
							vfx.spawn_aerial_sphere_aoe(focus_pos + Vector3(0.0, 0.85, 0.0), 3.1, 0.72 * pace, Color("#ff2448"), scale_damage(24 if phase < 3 else 28), gy)
					if audio != null:
						audio.play_sfx("heal", 0.10, -2.0)
						audio.play_sfx("magic", 0.06, -3.5)
					var sing_dmg: int = scale_damage(20 if phase < 3 else 24)
					var main_bh_vel: Vector3 = _aim_vel_3d(chest_c, focus_pos, 12.2, 0.85, 0.0)
					for oi in range(pulse_idx):
						var ang_off: float = 0.0 if pulse_idx == 1 else lerpf(-0.34, 0.34, float(oi) / float(pulse_idx - 1))
						var o_vel: Vector3 = main_bh_vel.rotated(Vector3.UP, ang_off)
						var kin_s: Dictionary = {"mode": "split_cluster", "split_at": 0.60, "grav": 0.0, "count": 6, "child_speed": 12.5, "spherical_3d": true, "child_kin": {}}
						actions.append({
							"type": "spawn_orb",
							"pos": chest_c,
							"vel": o_vel,
							"damage": sing_dmg,
							"color": Color("#ff2e58"),
							"scale": 1.42,
							"vfx_sheet": "res://assets/vfx/vfx_void_orb",
							"kin": kin_s,
							"lifetime": 1.8,
						})
					for sec_h in get_secondary_targets(focus_pos):
						var sp_h: Vector3 = predict_target_3d(sec_h, 0.28)
						if (sp_h - chest_c).length_squared() > 0.04:
							var hd_vel: Vector3 = _aim_vel_3d(chest_c, sp_h, 12.0, 0.85, 0.0)
							var kin_sec: Dictionary = {"mode": "split_cluster", "split_at": 0.60, "grav": 0.0, "count": 6, "child_speed": 12.0, "spherical_3d": true, "child_kin": {}}
							actions.append({"type": "spawn_orb", "pos": chest_c, "vel": hd_vel, "damage": sing_dmg, "color": Color("#ff3858"), "scale": 1.35, "vfx_sheet": "res://assets/vfx/vfx_void_orb", "kin": kin_sec, "lifetime": 1.8})
					sub_step -= 1
				if (sub_step <= 0 and step_cd <= 0.16 * pace) or stage_timer <= 0.0:
					stage = Stage.AFTERMATH
					stage_timer = 0.30 * pace
					actions.append({"type": "pull_push", "center": chest_c, "radius": 14.0, "strength": -11.0, "vertical_mult": 0.92})
					if vfx != null:
						vfx.spawn_shockwave_ring(pos3, 13.0, Color("#e038ff"), 12.5, true)
			elif stage == Stage.AFTERMATH:
				air_height = lerpf(air_height, 0.0, minf(1.0, delta * 9.0))
				col = 19
				if stage_timer <= 0.0:
					air_height = 0.0
					stage = Stage.RECOVERY
					stage_timer = 0.34 * pace
			else:
				air_height = 0.0
				col = 0
				if stage_timer <= 0.0:
					_finish_pipeline(pace)

		Pipeline.TOTAL_ECLIPSE_CATACLYSM:
			stage_timer -= delta
			if stage == Stage.TELEGRAPH:
				vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 10.0))
				_face_toward(dir_p)
				col = 16
				air_height = lerpf(air_height, maxf(2.2, clampf(focus_pos.y - gy, 0.0, 6.8)), minf(1.0, delta * 6.0))
				target_scale = Vector3(0.90, 1.18, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.WINDUP
					sub_step = 0
					stage_timer = 0.02
			elif stage == Stage.WINDUP:
				vel3 = Vector3.ZERO
				col = 9 if (sub_step % 2 == 0) else 10
				target_scale = Vector3(1.16, 0.94, 1.0)
				if stage_timer <= 0.0:
					if sub_step < 3:
						spawn_afterimage(vfx, Color("#c850ff"), 0.55)
						var blink_ang: float = spiral_angle + float(sub_step) * (TAU / 3.0)
						var blink_dest: Vector3 = _clamp_arena(Vector3(focus_pos.x + cos(blink_ang) * 7.2, 0.0, focus_pos.z + sin(blink_ang) * 7.2), 3.0)
						pos3.x = blink_dest.x
						pos3.z = blink_dest.z
						var blink_gy: float = world_map.get_ground_y(pos3.x, pos3.z)
						pos3.y = blink_gy
						air_height = clampf(maxf(1.15, focus_pos.y - blink_gy), 0.0, 7.2)
						var to_fc: Vector3 = Vector3(focus_pos.x - pos3.x, 0.0, focus_pos.z - pos3.z)
						aim_dir = to_fc.normalized() if to_fc.length_squared() > 0.001 else Vector3.FORWARD
						_face_toward(aim_dir)
						var frz_kin: Dictionary = {"mode": "time_freeze_resume", "freeze_at": 0.24, "freeze_dur": 0.34, "resume_mult": 1.48}
						_emit_cleave_waves_at_height(actions, 1, 0.0, 22.5, QUAD_Y_BASE, 0.0, Color("#e038ff"))
						_emit_cleave_waves_at_height(actions, 2, 24.0, 17.5, QUAD_Y_BASE, 0.0, Color("#ff3850"), frz_kin)
						_emit_multitarget_tracking_waves(actions, focus_pos, 20.0)
						if vfx != null:
							vfx.spawn_burst(_muzzle_3d(), Color("#e038ff"), 14, 7.2, true)
							if sub_step == 0 or sub_step == 2:
								vfx.spawn_aerial_sphere_aoe(
									focus_pos + Vector3(0.0, 0.85, 0.0),
									3.2,
									0.68 * pace,
									Color("#e038ff") if sub_step == 0 else Color("#ff3850"),
									scale_damage(26),
									gy
								)
						if audio != null:
							audio.play_sfx("swing", 0.08, -2.0)
							audio.play_sfx("magic", 0.08, -3.5)
						sub_step += 1
						stage_timer = 0.34 * pace
					else:
						stage = Stage.EXECUTE
						sub_step = 0
						stage_timer = 0.58 * pace
						target_pos = _clamp_arena(focus_pos.lerp(Vector3(0.0, focus_pos.y, 0.0), 0.35), 4.0)
						target_pos.y = world_map.get_ground_y(target_pos.x, target_pos.z)
						pos3.x = target_pos.x
						pos3.z = target_pos.z
						var apex_cat: float = maxf(7.4, (focus_pos.y - gy) + 2.8)
						skill_floats = [air_height, apex_cat]
						if vfx != null:
							active_reticle = vfx.spawn_ground_telegraph(target_pos, 4.3, stage_timer + 0.30, Color("#e038ff"), 0, false, get_sigil_tex())
							_spawn_cross_lanes(vfx, target_pos, PI * 0.25, 20.0, 1.45, stage_timer, Color("#e038ff"), 0)
							_spawn_inclined_3d_cross(vfx, _muzzle_3d(), focus_pos + Vector3(0.0, 0.85, 0.0), 14.5, 1.30, stage_timer, Color("#e038ff"), 0, gy)
							vfx.spawn_burst(_muzzle_3d(), Color("#e038ff"), 18, 8.2, true)
						if audio != null:
							audio.play_sfx("jump", 0.04, -2.0)
							audio.play_sfx("magic", 0.05, -2.5)
			elif stage == Stage.EXECUTE:
				if sub_step == 0:
					var start_air_c: float = skill_floats[0] if skill_floats.size() >= 1 else 1.15
					var apex_air_c: float = skill_floats[1] if skill_floats.size() >= 2 else maxf(7.4, (focus_pos.y - gy) + 2.8)
					var prog_up: float = clampf(1.0 - (stage_timer / maxf(0.1, 0.58 * pace)), 0.0, 1.0)
					air_height = lerpf(start_air_c, apex_air_c, sin(prog_up * PI * 0.5))
					col = 13
					target_scale = Vector3(0.86, 1.24, 1.0)
					_face_toward(dir_p)
					if afterimage_cd <= 0.0:
						afterimage_cd = 0.07
						spawn_afterimage(vfx, Color("#e038ff"), 0.26)
					if stage_timer <= 0.0:
						sub_step = 1
						stage_timer = 0.28
						skill_floats = [air_height]
						if vfx != null:
							_spawn_cross_lanes(vfx, target_pos, PI * 0.25, 20.0, 2.35, 0.90 * pace, Color("#e038ff"), scale_damage(30))
							_spawn_inclined_3d_cross(vfx, _muzzle_3d(), focus_pos + Vector3(0.0, 0.85, 0.0), 14.5, 2.15, 0.90 * pace, Color("#ff3850"), scale_damage(28), gy)
						if audio != null:
							audio.play_sfx("swing", 0.04, -1.5)
				else:
					var dive_start_c: float = skill_floats[0] if not skill_floats.is_empty() else 7.4
					var prog_d: float = clampf(1.0 - (stage_timer / 0.28), 0.0, 1.0)
					air_height = lerpf(dive_start_c, 0.0, prog_d * prog_d)
					col = 14
					target_scale = Vector3(0.82, 1.30, 1.0)
					if afterimage_cd <= 0.0:
						afterimage_cd = 0.045
						spawn_afterimage(vfx, Color("#ff3850"), 0.24)
					if stage_timer <= 0.0:
						air_height = 0.0
						active_reticle = {}
						stage = Stage.AFTERMATH
						stage_timer = 0.42 * pace
						if vfx != null:
							vfx.trigger_hitstop(68)
							vfx.add_trauma(0.95)
							vfx.spawn_transformation_vfx(pos3, Color("#e038ff"), Color("#ff3850"), 1.75)
							vfx.spawn_burst(pos3 + Vector3(0.0, 0.9, 0.0), Color("#e038ff"), 28, 10.5, true)
							vfx.spawn_shockwave_ring(pos3, 16.5, Color("#e038ff"), 13.5)
							vfx.spawn_shockwave_ring(pos3, 12.0, Color("#ff3850"), 10.5, true)
						actions.append({"type": "slam_aoe", "center": pos3, "radius": 4.4, "damage": scale_damage(36), "height_max": 6.5})
						var ult_orb_d: int = scale_damage(24)
						var is_air_cat: bool = focus_pos.y > gy + 1.3
						var orig_cat_o: Vector3 = pos3 + Vector3(0.0, 1.05, 0.0)
						var cat_pitch: float = 0.0
						if is_air_cat:
							var to_air_u: Vector3 = (focus_pos + Vector3(0.0, 0.85, 0.0)) - orig_cat_o
							cat_pitch = clampf(atan2(to_air_u.y, maxf(1.5, Vector2(to_air_u.x, to_air_u.z).length())), 0.0, 0.88)
						var pitch_bands_u: Array[float] = [-0.18, 0.0, 0.22]
						for ui in range(8):
							var ua: float = float(ui) * TAU / 8.0
							var u_p: float = clampf(cat_pitch + (pitch_bands_u[ui % 3] if is_air_cat else 0.0), -0.35, 1.0)
							var uvel: Vector3 = Vector3(cos(ua) * cos(u_p), sin(u_p), sin(ua) * cos(u_p)) * 10.5
							var ucol: Color = Color("#e038ff") if (ui % 2 == 0) else Color("#ff3850")
							var ukin: Dictionary = {"mode": "accel_lance", "accel": 18.0, "max_speed": 26.0}
							actions.append({"type": "spawn_orb", "pos": orig_cat_o, "vel": uvel, "damage": ult_orb_d, "color": ucol, "scale": 1.25, "vfx_sheet": "res://assets/vfx/vfx_void_orb", "kin": ukin, "lifetime": 2.6})
						var m_vy: float = clampf((focus_pos.y - gy) * 0.45, 0.0, 3.5) if is_air_cat else 0.0
						for mi in range(4):
							var ma: float = float(mi) * PI * 0.5 + PI * 0.25
							var mvel: Vector3 = Vector3(cos(ma) * 12.0, m_vy, sin(ma) * 12.0)
							var mkin: Dictionary = {"mode": "lingering_mine", "rise_speed": 0.0, "burst_count": 4, "burst_speed": 11.5, "spherical_3d": true}
							actions.append({"type": "spawn_orb", "pos": pos3 + Vector3(0.0, 1.0, 0.0), "vel": mvel, "damage": ult_orb_d, "color": Color("#ff4878"), "scale": 1.32, "vfx_sheet": "res://assets/vfx/vfx_void_orb", "kin": mkin, "lifetime": 1.45})
						for sec_u in get_secondary_targets(focus_pos):
							var sp_u: Vector3 = predict_target_xz(sec_u, 0.35)
							sp_u.y = world_map.get_ground_y(sp_u.x, sp_u.z)
							if vfx != null:
								vfx.spawn_ground_telegraph(sp_u, 2.5, 0.85, Color("#e038ff"), scale_damage(28), true, get_sigil_tex(), 8.4)
						if audio != null:
							audio.play_sfx("boss_explode", 0.04, -2.0)
			elif stage == Stage.AFTERMATH:
				col = 15
				target_scale = Vector3(1.34, 0.72, 1.0)
				if stage_timer <= 0.0:
					stage = Stage.RECOVERY
					stage_timer = 0.38 * pace
			else:
				col = 15 if stage_timer > 0.18 * pace else 0
				if stage_timer <= 0.0:
					_finish_pipeline(pace)

	pos3.x = clampf(pos3.x, -World3DMap.WORLD_BOUND + 2.0, World3DMap.WORLD_BOUND - 2.0)
	pos3.z = clampf(pos3.z, -World3DMap.WORLD_BOUND + 2.0, World3DMap.WORLD_BOUND - 2.0)
	pos3.y = lerpf(pos3.y, world_map.get_ground_y(pos3.x, pos3.z), minf(1.0, delta * 10.0))
	position = pos3

	# Apply real-time vertical arc & procedural squash/stretch!
	_cur_scale = _cur_scale.lerp(target_scale, minf(1.0, delta * 14.0))
	if visual != null and visual.sprite_quad != null:
		visual.sprite_quad.position.y = QUAD_Y_BASE + air_height
		visual.sprite_quad.scale = _cur_scale
	if visual != null and visual.shadow_proxy != null:
		visual.shadow_proxy.position.y = QUAD_Y_BASE + air_height
	if visual != null and visual.contact_shadow != null:
		var cs_f: float = lerpf(1.0, 0.42, clampf(air_height / 7.4, 0.0, 1.0))
		visual.contact_shadow.scale = Vector3(cs_f, cs_f, 1.0)

	var final_col: int = forced_action_col if forced_action_col >= 0 else col
	last_col = final_col
	var emi_e: float = 1.45 if phase == 1 else (1.68 if phase == 2 else 1.90)
	if visual != null:
		last_row = visual.update_billboard(cam, sun_dir, final_col, hit_flash, emi_e, 1.12)
		if visual.sprite_quad != null:
			last_cam_tilt_x = visual.sprite_quad.global_rotation.x
	return actions


func _spawn_cross_lanes(
	vfx: VfxManager,
	center: Vector3,
	angle_offset: float,
	half_len: float,
	width: float,
	duration: float,
	col: Color,
	damage_val: int
) -> void:
	if vfx == null:
		return
	for arm in range(2):
		var ang: float = angle_offset + float(arm) * PI * 0.5
		var dir_a: Vector3 = Vector3(cos(ang), 0.0, sin(ang))
		var from_a: Vector3 = Vector3(center.x - dir_a.x * half_len, center.y, center.z - dir_a.z * half_len)
		var to_a: Vector3 = Vector3(center.x + dir_a.x * half_len, center.y, center.z + dir_a.z * half_len)
		vfx.spawn_hazard_lane(from_a, to_a, width, duration, col, damage_val)


func _spawn_inclined_3d_cross(
	vfx: VfxManager,
	origin_3d: Vector3,
	hit_center_3d: Vector3,
	half_span: float,
	width: float,
	duration: float,
	col: Color,
	damage_val: int,
	ground_y: float
) -> void:
	if vfx == null:
		return
	var diff_m: Vector3 = hit_center_3d - origin_3d
	if diff_m.length_squared() < 0.09:
		diff_m = Vector3(aim_dir.x, 0.35, aim_dir.z)
	var dir_m: Vector3 = diff_m.normalized()
	var back_dist: float = minf(half_span * 0.85, maxf(2.5, origin_3d.distance_to(hit_center_3d)))
	if dir_m.y > 0.05:
		back_dist = minf(back_dist, maxf(1.5, (hit_center_3d.y - (ground_y + 0.20)) / dir_m.y))
	var fwd_dist: float = half_span
	if dir_m.y < -0.05:
		fwd_dist = minf(fwd_dist, maxf(1.5, (hit_center_3d.y - (ground_y + 0.20)) / (-dir_m.y)))
	var from_a: Vector3 = hit_center_3d - dir_m * back_dist
	var to_a: Vector3 = hit_center_3d + dir_m * fwd_dist
	vfx.spawn_hazard_lane(from_a, to_a, width, duration, col, damage_val)

	var horiz_d: Vector3 = Vector3(dir_m.x, 0.0, dir_m.z)
	if horiz_d.length_squared() < 0.01:
		horiz_d = aim_dir
	horiz_d = horiz_d.normalized()
	var side_ax: Vector3 = Vector3(-horiz_d.z, 0.0, horiz_d.x)
	var diag_dir: Vector3 = (side_ax + Vector3(0.0, 0.46, 0.0)).normalized()
	var b_back: float = minf(half_span, maxf(1.5, (hit_center_3d.y - (ground_y + 0.20)) / maxf(0.08, diag_dir.y)))
	var from_b: Vector3 = hit_center_3d - diag_dir * b_back
	var to_b: Vector3 = hit_center_3d + diag_dir * half_span
	vfx.spawn_hazard_lane(from_b, to_b, width, duration, col, damage_val)


func _emit_cleave_waves_at_height(
	actions: Array[Dictionary],
	count: int,
	spread_deg: float,
	speed: float,
	y_offset: float,
	pitch_bias: float,
	wcol: Color,
	kin: Dictionary = {}
) -> void:
	var dmg: int = scale_damage(20 if phase == 1 else (24 if phase == 2 else 28))
	var tgt_p: Vector3 = get_primary_target_pos(_live_focus)
	var orig: Vector3 = _muzzle_3d(y_offset - QUAD_Y_BASE)
	var center_vel: Vector3 = _aim_vel_3d(orig, tgt_p, speed, 0.85, pitch_bias)
	for i in range(count):
		var offset_deg: float = 0.0
		if count > 1:
			offset_deg = lerpf(-spread_deg, spread_deg, float(i) / float(count - 1))
		var wvel: Vector3 = center_vel.rotated(Vector3.UP, deg_to_rad(offset_deg))
		var rec: Dictionary = {
			"type": "spawn_wave",
			"pos": orig,
			"vel": wvel,
			"damage": dmg,
			"color": wcol,
			"scale": 1.32 if phase >= 2 else 1.18,
			"vfx_sheet": get_proj_sheet(),
		}
		if not kin.is_empty():
			rec["kin"] = kin.duplicate(true)
		actions.append(rec)


func _emit_cleave_waves(actions: Array[Dictionary], count: int, spread_deg: float, speed: float) -> void:
	var wcol: Color = Color("#e038ff") if phase >= 3 else Color("#ff3850")
	_emit_cleave_waves_at_height(actions, count, spread_deg, speed, QUAD_Y_BASE, 0.0, wcol)


func _emit_multitarget_tracking_waves(actions: Array[Dictionary], primary_pos: Vector3, speed: float) -> void:
	var sec_list: Array[Dictionary] = get_secondary_targets(primary_pos)
	if sec_list.is_empty():
		return
	var dmg: int = scale_damage(18 if phase == 1 else (22 if phase == 2 else 26))
	var wcol: Color = Color("#e038ff") if phase >= 2 else Color("#ff5638")
	var sp_orig: Vector3 = _muzzle_3d()
	for st in sec_list:
		var pred: Vector3 = predict_target_3d(st, 0.28)
		if (pred - sp_orig).length_squared() < 0.04:
			continue
		var dvel: Vector3 = _aim_vel_3d(sp_orig, pred, speed, 0.85, 0.0)
		actions.append({
			"type": "spawn_wave",
			"pos": sp_orig,
			"vel": dvel,
			"damage": dmg,
			"color": wcol,
			"scale": 1.24,
			"vfx_sheet": get_proj_sheet(),
		})


func _pick_meteor_spot(player_pos: Vector3, step_rem: int) -> Vector3:
	var off: Vector3 = Vector3.ZERO
	if step_rem % 2 == 0:
		off = Vector3(randf_range(-1.6, 1.6), 0.0, randf_range(-1.6, 1.6))
	else:
		var ang: float = float(step_rem) * 1.45 + randf_range(-0.25, 0.25)
		var r: float = randf_range(2.6, 5.2)
		off = Vector3(cos(ang) * r, 0.0, sin(ang) * r)
	var sx: float = clampf(player_pos.x + off.x, -World3DMap.WORLD_BOUND + 2.5, World3DMap.WORLD_BOUND - 2.5)
	var sz: float = clampf(player_pos.z + off.z, -World3DMap.WORLD_BOUND + 2.5, World3DMap.WORLD_BOUND - 2.5)
	return Vector3(sx, 0.0, sz)


func _finish_pipeline(pace: float) -> void:
	pipeline = Pipeline.IDLE_STALK
	stage = Stage.TELEGRAPH
	stage_timer = (1.55 if phase == 1 else (1.25 if phase == 2 else 0.95)) * pace
	active_reticle = {}
	air_height = 0.0
	sub_step = 0
	step_cd = 0.0
