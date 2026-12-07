class_name CampaignBoss
extends BossBase

## Universal 24-View (8 Yaw x 3 Pitch) 12-Unique-Skill Multi-Phase Boss Controller
## powering all 18 Campaign & Event Bosses (18 x 12 = 216 distinct skills, plus 12 on Malakor = 228 total!):
##   - Phase 1 (100% -> 62% HP) : Skills 1..4
##   - Phase 2 (62% -> 28% HP)  : Unlocks Skills 5..8 (opens with Skill 5 after ASCEND_ROAR)
##   - Phase 3 (<= 28% HP / Day): Unlocks Ultimates 9..12 (opens with Ultimate Skill 12 after ASCEND_ROAR)
##   - Dispatches each boss's 12 handcrafted multi-stage skills to 5 zero-overlap modular packs:
##       BossSkillsS1S4 | BossSkillsS5S9 | BossSkillsS10S12 | BossSkillsE1E4 | BossSkillsE5E7

enum State {
	STALK,
	ASCEND_ROAR,
	EXECUTE_SKILL,
}

var boss_code: String = "S1"
var short_name: String = "BOSS"
var archetype: String = "royal_leap"
var base_move_speed: float = 4.6
var base_touch_damage: int = 18
var base_hover_height: float = 0.0
var quad_size: Vector2 = Vector2(3.8, 3.8)
var quad_y_base: float = 1.48
var primary_color: Color = Color("#ff3850")
var secondary_color: Color = Color("#5ce8ff")
var proj_sheet: String = "res://assets/vfx/vfx_void_orb"
var sigil_tex: String = ""
var bgm_track: String = "boss"
var pipe_labels: Array[String] = []
var loot_table: Array[Dictionary] = []

var state: int = State.STALK
var skill_id: int = 1
var sub_stage: int = 0
var state_timer: float = 1.25
var sub_step: int = 0
var step_cd: float = 0.0
var spiral_angle: float = 0.0
var aim_dir: Vector3 = Vector3.FORWARD
var target_pos: Vector3 = Vector3.ZERO
var recent_skills: Array[int] = []
var skill_pts: Array = []
var skill_floats: Array = []
var skill_col: int = 8
var desired_scale: Vector3 = Vector3.ONE
var custom_air_override: bool = false
var guard_dmg_mult: float = 1.0

var pending_phase: int = 0
var invulnerable: bool = false
var anim_time: float = 0.0
var afterimage_cd: float = 0.0
var last_col: int = 0
var last_row: int = 0
var last_cam_yaw: float = 0.0
var last_cam_tilt_x: float = 0.0
var _albedo_sheet: Texture2D
var _cur_scale: Vector3 = Vector3.ONE
var daytime_enraged: bool = false


func setup_campaign_boss(p_boss_id: String, start_pos: Vector3, is_daytime: bool = false) -> void:
	var info: Dictionary = CampaignRoster.get_boss(p_boss_id)
	boss_id = p_boss_id
	boss_code = String(info.get("code", "B"))
	display_name = String(info.get("name", p_boss_id))
	short_name = String(info.get("short_name", display_name))
	archetype = String(info.get("archetype", "royal_leap"))
	max_hp = int(info.get("max_hp", 1200))
	base_unscaled_max_hp = max_hp
	hp = max_hp
	phase = 1
	base_touch_damage = int(info.get("touch_damage", 18))
	base_unscaled_touch_dmg = base_touch_damage
	touch_damage = scale_damage(base_touch_damage)
	base_move_speed = float(info.get("move_speed", 4.8))
	base_hover_height = float(info.get("hover_height", 0.0))
	hit_radius = float(info.get("hit_radius", 1.50))
	quad_size = info.get("quad_size", Vector2(3.8, 3.8))
	quad_y_base = float(info.get("quad_y", 1.48))
	primary_color = info.get("primary_color", Color("#ff4668"))
	secondary_color = info.get("secondary_color", Color("#54e6ff"))
	proj_sheet = String(info.get("proj_sheet", "res://assets/vfx/vfx_void_orb"))
	sigil_tex = String(info.get("sigil_tex", ""))
	bgm_track = String(info.get("bgm_track", "boss"))

	pipe_labels = get_all_skill_labels(boss_id)
	if pipe_labels.size() < 12:
		pipe_labels.clear()
		for lbl in info.get("pipe_labels", []):
			pipe_labels.append(String(lbl))
		while pipe_labels.size() < 12:
			pipe_labels.append("TUYỆT KỸ #" + str(pipe_labels.size() + 1))

	loot_table.clear()
	for l_raw in info.get("loot", []):
		if l_raw is Dictionary:
			loot_table.append(l_raw)

	daytime_enraged = (boss_id == "boss_e5_seraphina_prism_empress" and is_daytime)
	pos3 = start_pos
	vel3 = Vector3.ZERO
	air_height = base_hover_height
	state = State.STALK
	skill_id = 1
	sub_stage = 0
	state_timer = 1.25
	pending_phase = 0
	invulnerable = false
	forced_action_col = -1
	recent_skills.clear()
	skill_pts.clear()
	skill_floats.clear()
	desired_scale = Vector3.ONE
	custom_air_override = false
	guard_dmg_mult = 1.0
	_cur_scale = Vector3.ONE

	var sheet: String = String(info.get("sheet", "res://assets/creatures/" + p_boss_id))
	var hf: int = int(info.get("hframes", 12))
	var vf: int = int(info.get("vframes", 24))
	_albedo_sheet = AssetLoader.load_png(sheet + "_albedo.png")

	visual = Actor2D3DVisual.new()
	add_child(visual)
	var contact_s := Vector2(quad_size.x * 0.58, quad_size.y * 0.44)
	visual.setup(sheet, quad_size, quad_y_base, hf, vf, contact_s, primary_color, 2.5, 11.0)
	visual.facing_yaw = 0.0
	position = pos3
	_apply_phase_visuals()


static func _pack_for(p_boss_id: String) -> int:
	match p_boss_id:
		"boss_s1_prism_slime_emperor", "boss_s2_astral_watcher_oculus", "boss_s3_warden_graveknight", "boss_s4_vespera_matriarch":
			return 1
		"boss_s5_abyssal_wyrm_ouroboros", "boss_s7_magma_bastion_vulcan", "boss_s8_chrono_twins_castor_pollux", "boss_s9_verdant_behemoth_sylvanus":
			return 2
		"boss_s10_leviathan_tidemaster", "boss_s11_eclipse_archbishop_solaris", "boss_s12_aetherion_eternal_architect":
			return 3
		"boss_e1_sakura_stag_kami", "boss_e2_bloodmoon_jester", "boss_e3_sky_galleon_tempest", "boss_e4_mirage_sand_sphinx":
			return 4
		"boss_s13_clockwork_colossus_automat", "boss_s14_steam_locomotive_leviathan", "boss_s15_tesla_archon_voltaris", "boss_e8_neon_cyber_mantis":
			return 6
		"boss_s16_frost_wyvern_borealis", "boss_e9_glacial_valkyrie_skadi", "boss_s17_magma_hydra_pyroth", "boss_e10_cinder_phoenix_solenne":
			return 7
		"boss_s18_plague_alchemist_morbus", "boss_e11_ancient_treant_yggdrakon", "boss_s19_abyssal_kraken_charybdis", "boss_s20_solar_obelisk_amunra":
			return 8
		"boss_e12_crimson_count_nosferatu", "boss_s21_storm_dragon_zephyrus", "boss_e13_celestial_maestro_orpheus", "boss_s22_necro_lich_malphas":
			return 9
		"boss_e14_grand_inquisitor_luxion", "boss_s23_quantum_paradox_ourochron", "boss_e15_star_devourer_apophis", "boss_s24_deus_machina_arkheon":
			return 10
		_:
			return 5


static func get_all_skill_labels(p_boss_id: String) -> Array[String]:
	match _pack_for(p_boss_id):
		1:
			return BossSkillsS1S4.get_all_labels(p_boss_id)
		2:
			return BossSkillsS5S9.get_all_labels(p_boss_id)
		3:
			return BossSkillsS10S12.get_all_labels(p_boss_id)
		4:
			return BossSkillsE1E4.get_all_labels(p_boss_id)
		6:
			return BossSkillsExp1.get_all_labels(p_boss_id)
		7:
			return BossSkillsExp2.get_all_labels(p_boss_id)
		8:
			return BossSkillsExp3.get_all_labels(p_boss_id)
		9:
			return BossSkillsExp4.get_all_labels(p_boss_id)
		10:
			return BossSkillsExp5.get_all_labels(p_boss_id)
		_:
			return BossSkillsE5E7.get_all_labels(p_boss_id)


static func get_skill_label_for(p_boss_id: String, sk: int) -> String:
	match _pack_for(p_boss_id):
		1:
			return BossSkillsS1S4.get_skill_label(p_boss_id, sk)
		2:
			return BossSkillsS5S9.get_skill_label(p_boss_id, sk)
		3:
			return BossSkillsS10S12.get_skill_label(p_boss_id, sk)
		4:
			return BossSkillsE1E4.get_skill_label(p_boss_id, sk)
		6:
			return BossSkillsExp1.get_skill_label(p_boss_id, sk)
		7:
			return BossSkillsExp2.get_skill_label(p_boss_id, sk)
		8:
			return BossSkillsExp3.get_skill_label(p_boss_id, sk)
		9:
			return BossSkillsExp4.get_skill_label(p_boss_id, sk)
		10:
			return BossSkillsExp5.get_skill_label(p_boss_id, sk)
		_:
			return BossSkillsE5E7.get_skill_label(p_boss_id, sk)


func get_phase_color() -> Color:
	if daytime_enraged:
		return Color("#fff078")
	if phase >= 3:
		return secondary_color.lerp(Color("#f066ff"), 0.35)
	if phase == 2:
		return secondary_color
	return primary_color


func get_bgm_track() -> String:
	return bgm_track


func get_proj_sheet() -> String:
	return proj_sheet


func get_sigil_tex() -> String:
	return sigil_tex


func is_daytime_enraged() -> bool:
	return daytime_enraged


func get_pipeline_label() -> String:
	match state:
		State.ASCEND_ROAR:
			return "THĂNG HOA GIAI ĐOẠN!"
		State.EXECUTE_SKILL:
			var lbl: String = get_skill_label_for(boss_id, skill_id)
			if lbl != "":
				return lbl
			if skill_id >= 1 and skill_id <= pipe_labels.size():
				return pipe_labels[skill_id - 1]
			return "TUYỆT KỸ #" + str(skill_id)
		_:
			return "ÁP SÁT MỤC TIÊU"


func get_defeat_tag() -> String:
	return short_name


func get_combat_center_3d() -> Vector3:
	return Vector3(pos3.x, pos3.y + quad_y_base + air_height, pos3.z)


func get_combat_half_height() -> float:
	return maxf(1.45, quad_size.y * 0.45)


func get_defeat_secondary_color() -> Color:
	return secondary_color


func get_hud_title() -> String:
	if is_defeated:
		return "★ ĐÃ ĐÁNH BẠI [" + boss_code + "]: " + display_name.to_upper() + " — LINH HỒN TAN VỠ! ★"
	var p_tag: String = "P1"
	if daytime_enraged:
		p_tag = "BAN NGÀY KHÚC XẠ TỬ THẦN"
	elif phase >= 3:
		p_tag = "P3 CỰC HẠN"
	elif phase == 2:
		p_tag = "P2 CUỒNG NỘ"
	return "BOSS [" + boss_code + "]: " + short_name + " [" + p_tag + "] · " + get_pipeline_label() + get_mp_hud_badge()


func _on_mp_scaling_changed() -> void:
	_apply_phase_visuals()


func get_loot_drops() -> Array[Dictionary]:
	return loot_table


func _apply_phase_visuals() -> void:
	var mult: float = 1.65 if daytime_enraged else (1.45 if phase >= 3 else (1.22 if phase == 2 else 1.0))
	touch_damage = scale_damage(int(round(float(base_touch_damage) * mult)))
	if visual != null and visual.aura_light != null:
		visual.aura_light.light_color = get_phase_color()
		visual.aura_light.light_energy = 4.4 if phase >= 3 else (3.5 if phase == 2 else 2.5)
	if visual != null and visual.sprite_mat != null:
		if daytime_enraged:
			visual.sprite_mat.set_shader_parameter("tint", Color(1.12, 1.08, 0.96, 1.0))
		elif phase >= 3:
			visual.sprite_mat.set_shader_parameter("tint", Color(1.06, 0.94, 1.08, 1.0))
		elif phase == 2:
			visual.sprite_mat.set_shader_parameter("tint", Color(1.04, 1.0, 0.96, 1.0))
		else:
			visual.sprite_mat.set_shader_parameter("tint", Color(1.0, 1.0, 1.0, 1.0))


func force_phase_2() -> void:
	phase = 2
	hp = mini(hp, int(round(float(max_hp) * 0.58)))
	invulnerable = false
	pending_phase = 0
	_apply_phase_visuals()


func force_phase_3() -> void:
	phase = 3
	hp = mini(hp, int(round(float(max_hp) * 0.25)))
	invulnerable = false
	pending_phase = 0
	_apply_phase_visuals()


func force_pipeline(pipe_name: String, player_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> String:
	var low: String = pipe_name.strip_edges().to_lower()
	var pick: int = 1
	if low.is_valid_int():
		pick = clampi(int(low), 1, 12)
	elif low.begins_with("s") and low.substr(1).is_valid_int():
		pick = clampi(int(low.substr(1)), 1, 12)
	elif low == "b":
		pick = 5
	elif low == "c":
		pick = 9
	else:
		var found: bool = false
		for idx in range(1, 13):
			var lbl: String = get_skill_label_for(boss_id, idx).to_lower()
			if lbl != "" and lbl.find(low) != -1:
				pick = idx
				found = true
				break
		if not found:
			pick = 1
	start_skill_by_id(pick, player_pos, vfx, audio)
	return get_pipeline_label()


func spawn_afterimage(vfx: VfxManager, tint_override: Color = Color(0.0, 0.0, 0.0, 0.0), max_life: float = 0.28) -> void:
	if vfx == null or _albedo_sheet == null:
		return
	var tcol: Color = tint_override if tint_override.a > 0.01 else get_phase_color()
	vfx.spawn_boss_afterimage(
		_albedo_sheet,
		visual.hframes if visual != null else 12,
		visual.vframes if visual != null else 24,
		last_col,
		last_row,
		pos3 + Vector3(0.0, air_height, 0.0),
		quad_y_base,
		quad_size,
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
			vfx.spawn_burst(pos3 + Vector3(0.0, 1.6 + air_height, 0.0), secondary_color, 5, 4.5, true)
		return false
	var eff_amt: int = maxi(1, int(round(float(amount) * guard_dmg_mult)))
	if boss_id == "boss_s3_warden_graveknight" and phase == 1 and state == State.STALK:
		eff_amt = maxi(1, int(round(float(eff_amt) * 0.72)))
	hp = maxi(0, hp - eff_amt)
	hit_flash = 1.0

	var p2_th: int = int(round(float(max_hp) * 0.62))
	var p3_th: int = int(round(float(max_hp) * 0.28))
	if hp > 0 and phase < 3 and hp <= p3_th:
		_begin_ascension(3, vfx, audio)
	elif hp > 0 and phase < 2 and hp <= p2_th:
		_begin_ascension(2, vfx, audio)
	return hp <= 0


func _begin_ascension(target_ph: int, vfx: VfxManager, audio: AudioManager) -> void:
	pending_phase = target_ph
	invulnerable = true
	guard_dmg_mult = 1.0
	custom_air_override = false
	state = State.ASCEND_ROAR
	sub_stage = 0
	state_timer = 0.38
	vel3 = Vector3.ZERO
	if vfx != null:
		vfx.trigger_hitstop(52)
		vfx.add_trauma(0.58)
		vfx.spawn_burst(pos3 + Vector3(0.0, 1.8 + air_height, 0.0), get_phase_color(), 18, 8.2, true)
	if audio != null:
		audio.play_sfx("boss_roar", 0.05, -2.0)


func choose_next_skill(_dist: float) -> int:
	var max_sk: int = 12 if (phase >= 3 or daytime_enraged) else (8 if phase == 2 else 4)
	var mem_len: int = 4 if max_sk >= 12 else (3 if max_sk >= 8 else 2)
	var pool: Array[int] = []
	for sk in range(1, max_sk + 1):
		if recent_skills.has(sk):
			continue
		pool.append(sk)
		# Prioritize newly unlocked phase skills so fights visibly escalate!
		if max_sk >= 12 and sk >= 9:
			pool.append(sk)
		elif max_sk == 8 and sk >= 5:
			pool.append(sk)
	if pool.is_empty():
		for sk2 in range(1, max_sk + 1):
			pool.append(sk2)
	var pick: int = pool[randi() % pool.size()]
	recent_skills.append(pick)
	while recent_skills.size() > mem_len:
		recent_skills.remove_at(0)
	return pick


func start_skill_by_id(p_sk: int, player_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> void:
	state = State.EXECUTE_SKILL
	skill_id = clampi(p_sk, 1, 12)
	sub_stage = 0
	sub_step = 0
	step_cd = 0.0
	state_timer = 0.42 * pace()
	skill_pts.clear()
	skill_floats.clear()
	skill_col = 8
	desired_scale = Vector3.ONE
	custom_air_override = false
	guard_dmg_mult = 1.0
	var focus_p: Vector3 = get_primary_target_pos(player_pos)
	var to_p := Vector3(focus_p.x - pos3.x, 0.0, focus_p.z - pos3.z)
	aim_dir = to_p.normalized() if to_p.length_squared() > 0.001 else Vector3.FORWARD
	target_pos = Vector3(focus_p.x, focus_p.y, focus_p.z)
	spiral_angle = atan2(aim_dir.z, aim_dir.x)
	face_toward(aim_dir)

	match _pack_for(boss_id):
		1:
			BossSkillsS1S4.start_skill(self, skill_id, focus_p, vfx, audio)
		2:
			BossSkillsS5S9.start_skill(self, skill_id, focus_p, vfx, audio)
		3:
			BossSkillsS10S12.start_skill(self, skill_id, focus_p, vfx, audio)
		4:
			BossSkillsE1E4.start_skill(self, skill_id, focus_p, vfx, audio)
		6:
			BossSkillsExp1.start_skill(self, skill_id, focus_p, vfx, audio)
		7:
			BossSkillsExp2.start_skill(self, skill_id, focus_p, vfx, audio)
		8:
			BossSkillsExp3.start_skill(self, skill_id, focus_p, vfx, audio)
		9:
			BossSkillsExp4.start_skill(self, skill_id, focus_p, vfx, audio)
		10:
			BossSkillsExp5.start_skill(self, skill_id, focus_p, vfx, audio)
		_:
			BossSkillsE5E7.start_skill(self, skill_id, focus_p, vfx, audio)


# ==============================================================================
# CLEAN HELPER API CALLED BY ALL 5 MODULAR BOSS SKILL PACKS
# ==============================================================================

func pace() -> float:
	var base_p: float = 0.72 if (phase >= 3 or daytime_enraged) else (0.85 if phase == 2 else 1.0)
	return base_p * mp_pace_mult


func dmg(mult: float = 0.85) -> int:
	return maxi(6, int(round(float(touch_damage) * mult)))


func pcol() -> Color:
	return get_phase_color()


func clamp_arena(p: Vector3, margin: float = 2.8) -> Vector3:
	var lim: float = World3DMap.WORLD_BOUND - margin
	return Vector3(clampf(p.x, -lim, lim), p.y, clampf(p.z, -lim, lim))


func face_toward(dir: Vector3) -> void:
	if visual != null and Vector2(dir.x, dir.z).length_squared() > 0.0004:
		visual.facing_yaw = atan2(dir.x, dir.z)


func aim_vel(from_p: Vector3, to_p: Vector3, spd: float, y_off: float = 0.85, pitch_bias: float = 0.0) -> Vector3:
	var d := Vector3(to_p.x - from_p.x, (to_p.y + y_off) - from_p.y, to_p.z - from_p.z)
	if d.length_squared() < 0.01:
		return Vector3(0.0, pitch_bias, 1.0).normalized() * spd
	var dn: Vector3 = d.normalized()
	dn.y = clampf(dn.y + pitch_bias, -0.93, 0.93)
	return dn.normalized() * spd


func muzzle_3d(y_extra: float = 0.0) -> Vector3:
	return Vector3(pos3.x, pos3.y + quad_y_base + air_height + y_extra, pos3.z)


func target_alt(focus_pos: Vector3, world_map: World3DMap = null) -> float:
	var gy: float = world_map.get_ground_y(focus_pos.x, focus_pos.z) if world_map != null else 0.0
	return maxf(0.0, focus_pos.y - gy)


func is_target_airborne(focus_pos: Vector3, world_map: World3DMap = null, min_alt: float = 1.25) -> bool:
	return target_alt(focus_pos, world_map) >= min_alt


func get_adaptive_hover_height(focus_pos: Vector3, world_map: World3DMap) -> float:
	var alt: float = target_alt(focus_pos, world_map)
	if archetype == "aerial_tempest" or archetype == "cosmic_architect":
		var climb: float = clampf((alt - 0.55) * 0.82, 0.0, 5.8) if alt > 0.55 else 0.0
		return base_hover_height + climb
	if archetype == "astral_beam" or boss_id == "boss_s10_leviathan_tidemaster":
		var climb2: float = clampf((alt - 0.55) * 0.72, 0.0, 4.5) if alt > 0.55 else 0.0
		return base_hover_height + climb2
	return base_hover_height


func fire_radial_3d(
	actions: Array[Dictionary],
	orig: Vector3,
	focus_pos: Vector3,
	count: int,
	spd: float,
	dmg_val: int,
	col: Color,
	sc: float = 1.15,
	kin: Dictionary = {},
	life: float = 2.6,
	piercing: bool = false,
	base_ang: float = 0.0
) -> void:
	if count <= 0:
		return
	var to_t: Vector3 = (focus_pos + Vector3(0.0, 0.85, 0.0)) - orig
	var horiz_d: float = maxf(1.5, Vector2(to_t.x, to_t.z).length())
	var center_pitch: float = clampf(atan2(to_t.y, horiz_d), -0.95, 0.95)
	var is_air: bool = absf(to_t.y) > 1.15
	for i in range(count):
		var a: float = base_ang + float(i) * (TAU / float(count))
		var p_off: float = 0.0
		if is_air:
			p_off = [-0.20, 0.0, 0.22][i % 3]
		var pitch_i: float = clampf(center_pitch + p_off, -1.05, 1.05)
		var cp: float = cos(pitch_i)
		var vel: Vector3 = Vector3(cos(a) * cp * spd, sin(pitch_i) * spd, sin(a) * cp * spd)
		if piercing:
			fire_wave(actions, orig, vel, dmg_val, col, sc, kin, life)
		else:
			fire_orb(actions, orig, vel, dmg_val, col, sc, kin, life)


func fire_orb(
	actions: Array[Dictionary],
	orig: Vector3,
	vel: Vector3,
	dmg_val: int,
	col: Color,
	sc: float = 1.15,
	kin: Dictionary = {},
	life: float = 2.6
) -> void:
	actions.append({
		"type": "spawn_orb",
		"pos": orig,
		"vel": vel,
		"damage": dmg_val,
		"color": col,
		"scale": sc,
		"vfx_sheet": proj_sheet,
		"kin": kin,
		"lifetime": life,
	})


func fire_wave(
	actions: Array[Dictionary],
	orig: Vector3,
	vel: Vector3,
	dmg_val: int,
	col: Color,
	sc: float = 1.25,
	kin: Dictionary = {},
	life: float = 2.6
) -> void:
	actions.append({
		"type": "spawn_wave",
		"pos": orig,
		"vel": vel,
		"damage": dmg_val,
		"color": col,
		"scale": sc,
		"vfx_sheet": proj_sheet,
		"kin": kin,
		"lifetime": life,
	})


func emit_slam(actions: Array[Dictionary], center: Vector3, radius: float, dmg_val: int, height_max: float = 1.35) -> void:
	actions.append({
		"type": "slam_aoe",
		"center": center,
		"radius": radius,
		"damage": dmg_val,
		"height_max": height_max,
	})


func emit_slam_3d(actions: Array[Dictionary], center_3d: Vector3, radius: float, dmg_val: int) -> void:
	actions.append({
		"type": "slam_aoe",
		"center": center_3d,
		"radius": radius,
		"damage": dmg_val,
		"height_max": radius,
		"is_sphere_3d": true,
	})


func emit_pull_push(actions: Array[Dictionary], center: Vector3, radius: float, strength: float) -> void:
	actions.append({
		"type": "pull_push",
		"center": center,
		"radius": radius,
		"strength": strength,
	})


func emit_pull_push_3d(actions: Array[Dictionary], center_3d: Vector3, radius: float, strength: float, vertical_mult: float = 0.85) -> void:
	actions.append({
		"type": "pull_push",
		"center": center_3d,
		"radius": radius,
		"strength": strength,
		"vertical_mult": vertical_mult,
	})


func emit_minion(actions: Array[Dictionary], pos: Vector3, enemy_kind: String = "raider") -> void:
	actions.append({
		"type": "spawn_minion",
		"pos": clamp_arena(pos, 3.0),
		"enemy_kind": enemy_kind,
	})


func emit_heal(actions: Array[Dictionary], amount: int) -> void:
	actions.append({
		"type": "heal_boss",
		"amount": amount,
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
	pillar_h: float = 5.8
) -> void:
	if vfx == null:
		return
	var cl: Vector3 = clamp_arena(spot, 2.5)
	if world_map != null:
		cl.y = world_map.get_ground_y(cl.x, cl.z)
	vfx.spawn_ground_telegraph(cl, radius, duration, col, dmg_val, erupt_pillar, sigil_tex, pillar_h)


func spawn_tall_sigil(
	vfx: VfxManager,
	world_map: World3DMap,
	spot: Vector3,
	radius: float,
	duration: float,
	col: Color,
	dmg_val: int,
	pillar_h: float = 9.4
) -> void:
	spawn_sigil(vfx, world_map, spot, radius, duration, col, dmg_val, true, maxf(6.5, pillar_h))


func spawn_aerial_aoe(
	vfx: VfxManager,
	world_map: World3DMap,
	spot_3d: Vector3,
	radius: float,
	duration: float,
	col: Color,
	dmg_val: int
) -> void:
	if vfx == null:
		return
	var cl: Vector3 = clamp_arena(spot_3d, 2.5)
	var gy: float = world_map.get_ground_y(cl.x, cl.z) if world_map != null else 0.0
	cl.y = clampf(maxf(cl.y, gy + maxf(1.15, radius * 0.45)), gy + 1.15, gy + 16.0)
	vfx.spawn_aerial_sphere_aoe(cl, radius, duration, col, dmg_val, gy)


func finish_skill() -> void:
	state = State.STALK
	sub_stage = 0
	sub_step = 0
	step_cd = 0.0
	guard_dmg_mult = 1.0
	custom_air_override = false
	desired_scale = Vector3.ONE
	state_timer = randf_range(0.85, 1.45) * pace()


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
			quad_y_base, archetype, Vector3i(8, 10, 11),
			primary_color, secondary_color,
			func() -> void: spawn_afterimage(vfx, primary_color, 0.30)
		)
	anim_time += delta
	hit_flash = maxf(0.0, hit_flash - delta * 6.0)
	afterimage_cd = maxf(0.0, afterimage_cd - delta)
	var actions: Array[Dictionary] = []

	var focus_pos: Vector3 = get_primary_target_pos(player_pos)
	var to_p := Vector3(focus_pos.x - pos3.x, 0.0, focus_pos.z - pos3.z)
	var dist: float = maxf(0.01, to_p.length())
	var dir_p: Vector3 = to_p / dist

	if cam != null and visual != null and visual.sprite_quad != null:
		var dc: Vector3 = cam.global_position - visual.sprite_quad.global_position
		if Vector2(dc.x, dc.z).length() > 0.001:
			last_cam_yaw = atan2(dc.x, dc.z)

	var col: int = int(floor(anim_time * 4.2)) % 4
	desired_scale = Vector3.ONE
	var adaptive_hover: float = get_adaptive_hover_height(focus_pos, world_map)
	var desired_air: float = adaptive_hover + (sin(anim_time * 3.0) * 0.22 if adaptive_hover > 0.1 else 0.0)

	match state:
		State.STALK:
			state_timer -= delta
			face_toward(dir_p)
			var spd: float = base_move_speed * (1.28 if phase >= 3 else (1.14 if phase == 2 else 1.0))
			if archetype == "aerial_tempest" or archetype == "astral_beam":
				var perp := Vector3(-dir_p.z, 0.0, dir_p.x)
				var want_v: Vector3 = dir_p * clampf((dist - 7.5) * 0.65, -0.6, 1.0) * spd + perp * (spd * 0.62)
				vel3.x = lerpf(vel3.x, want_v.x, minf(1.0, delta * 4.5))
				vel3.z = lerpf(vel3.z, want_v.z, minf(1.0, delta * 4.5))
			else:
				vel3.x = lerpf(vel3.x, dir_p.x * spd, minf(1.0, delta * 5.0))
				vel3.z = lerpf(vel3.z, dir_p.z * spd, minf(1.0, delta * 5.0))
			pos3 += vel3 * delta
			air_height = lerpf(air_height, desired_air, minf(1.0, delta * 7.0))
			col = 4 + (int(floor(anim_time * 7.2)) % 4)
			if state_timer <= 0.0:
				var next_sk: int = choose_next_skill(dist)
				start_skill_by_id(next_sk, player_pos, vfx, audio)

		State.ASCEND_ROAR:
			state_timer -= delta
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 12.0))
			face_toward(dir_p)
			if sub_stage == 0:
				col = 8
				air_height = lerpf(air_height, base_hover_height + 0.65, minf(1.0, delta * 6.0))
				desired_scale = Vector3(0.92, 1.14, 1.0)
				if state_timer <= 0.0:
					sub_stage = 1
					state_timer = 0.56
					if pending_phase > phase:
						phase = pending_phase
					pending_phase = 0
					_apply_phase_visuals()
					if vfx != null:
						vfx.trigger_hitstop(64)
						vfx.add_trauma(0.85)
						vfx.spawn_transformation_vfx(pos3, primary_color, secondary_color, 1.75)
						vfx.spawn_shockwave_ring(pos3, 14.5, get_phase_color(), 11.5)
						var tag_t: String = "PHASE 3 — " + short_name + " CỰC HẠN!" if phase >= 3 else "PHASE 2 — " + short_name + " CUỒNG NỘ!"
						vfx.spawn_floating_text(pos3 + Vector3(0.0, 3.6 + air_height, 0.0), tag_t, get_phase_color(), 1.38)
					if audio != null:
						audio.play_sfx("boss_roar", 0.02, -1.0)
			else:
				col = 9 + (int(floor(anim_time * 10.0)) % 3)
				desired_scale = Vector3(1.10, 1.06, 1.0)
				if afterimage_cd <= 0.0:
					afterimage_cd = 0.12
					spawn_afterimage(vfx, get_phase_color(), 0.30)
				if state_timer <= 0.0:
					invulnerable = false
					var opener_sk: int = 12 if phase >= 3 else 5
					start_skill_by_id(opener_sk, player_pos, vfx, audio)

		State.EXECUTE_SKILL:
			skill_col = 9
			match _pack_for(boss_id):
				1:
					BossSkillsS1S4.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
				2:
					BossSkillsS5S9.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
				3:
					BossSkillsS10S12.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
				4:
					BossSkillsE1E4.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
				6:
					BossSkillsExp1.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
				7:
					BossSkillsExp2.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
				8:
					BossSkillsExp3.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
				9:
					BossSkillsExp4.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
				10:
					BossSkillsExp5.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
				_:
					BossSkillsE5E7.step_skill(self, skill_id, delta, world_map, focus_pos, vfx, audio, actions)
			col = skill_col
			if not custom_air_override:
				air_height = lerpf(air_height, desired_air, minf(1.0, delta * 7.0))

	pos3.x = clampf(pos3.x, -World3DMap.WORLD_BOUND + 2.5, World3DMap.WORLD_BOUND - 2.5)
	pos3.z = clampf(pos3.z, -World3DMap.WORLD_BOUND + 2.5, World3DMap.WORLD_BOUND - 2.5)
	pos3.y = lerpf(pos3.y, world_map.get_ground_y(pos3.x, pos3.z), minf(1.0, delta * 10.0))
	position = pos3

	_cur_scale = _cur_scale.lerp(desired_scale, minf(1.0, delta * 13.0))
	if visual != null and visual.sprite_quad != null:
		visual.sprite_quad.position.y = quad_y_base + air_height
		visual.sprite_quad.scale = _cur_scale
	if visual != null and visual.shadow_proxy != null:
		visual.shadow_proxy.position.y = quad_y_base + air_height
	if visual != null and visual.contact_shadow != null:
		var cs_f: float = lerpf(1.0, 0.48, clampf(air_height / 6.5, 0.0, 1.0))
		visual.contact_shadow.scale = Vector3(cs_f, cs_f, 1.0)

	var final_col: int = forced_action_col if forced_action_col >= 0 else col
	last_col = final_col
	var emi_e: float = 1.62 if (phase >= 3 or daytime_enraged) else (1.42 if phase == 2 else 1.24)
	last_row = visual.update_billboard(cam, sun_dir, final_col, hit_flash, emi_e, 1.10)
	if visual != null and visual.sprite_quad != null:
		last_cam_tilt_x = visual.sprite_quad.global_rotation.x
	return actions
