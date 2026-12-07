class_name BossBase
extends Node3D

## Strictly-Typed Polymorphic Base Class shared by BossMalakor (#S6) and CampaignBoss (all 18 Story & Event Bosses).
## Includes Dynamic Multiplayer Power Scaling (HP, DMG, Tempo, Minion Cap) & Adaptive Multi-Target Tactical AI!

var boss_id: String = "boss_malakor"
var display_name: String = "Boss"
var pos3: Vector3 = Vector3.ZERO
var vel3: Vector3 = Vector3.ZERO
var hp: int = 1000
var max_hp: int = 1000
var base_unscaled_max_hp: int = 1000
var base_unscaled_touch_dmg: int = 20
var phase: int = 1
var hit_radius: float = 1.65
var touch_damage: int = 20
var air_height: float = 0.0
var hit_flash: float = 0.0
var forced_action_col: int = -1

# After-Defeated 3-Act Finale State (shared by BossMalakor & all 18 Campaign/Event Bosses!)
var is_defeated: bool = false
var defeat_finished: bool = false
var defeat_timer: float = 0.0
var defeat_duration: float = 2.15
var defeat_stage: int = 0
var defeat_fx_cd: float = 0.0
var defeat_origin: Vector3 = Vector3.ZERO
var defeat_roll_z: float = 0.0

# Dynamic Multiplayer Scaling State (1P = 1.0x solo parity; 2P..8P scales smoothly!)
var mp_player_count: int = 1
var mp_hp_mult: float = 1.0
var mp_dmg_mult: float = 1.0
var mp_pace_mult: float = 1.0

# Adaptive Multi-Target Aggro & Threat Registry
var combat_targets: Array[Dictionary] = [] # [{"id": int, "name": String, "pos": Vector3, "vel": Vector3}]
var primary_target_idx: int = 0
var aggro_timer: float = 0.0
var threat_map: Dictionary = {}

var visual: Actor2D3DVisual


static func calc_hp_mult(n_players: int) -> float:
	var n: int = clampi(n_players, 1, 8)
	if n <= 1:
		return 1.0
	return 1.0 + 0.68 * float(n - 1) - 0.02 * float((n - 1) * maxi(0, n - 2))


static func calc_dmg_mult(n_players: int) -> float:
	var n: int = clampi(n_players, 1, 8)
	if n <= 1:
		return 1.0
	return minf(1.75, 1.0 + 0.14 * float(n - 1))


static func calc_pace_mult(n_players: int) -> float:
	var n: int = clampi(n_players, 1, 8)
	if n <= 1:
		return 1.0
	return maxf(0.72, 1.0 - 0.06 * float(n - 1))


func apply_multiplayer_scaling(n_players: int, reset_full_hp: bool = false) -> void:
	var n: int = clampi(n_players, 1, 8)
	var hp_ratio: float = 1.0 if reset_full_hp else clampf(float(hp) / float(maxi(1, max_hp)), 0.01, 1.0)
	mp_player_count = n
	mp_hp_mult = calc_hp_mult(n)
	mp_dmg_mult = calc_dmg_mult(n)
	mp_pace_mult = calc_pace_mult(n)

	var new_max: int = maxi(100, int(round(float(maxi(100, base_unscaled_max_hp)) * mp_hp_mult)))
	max_hp = new_max
	if reset_full_hp:
		hp = max_hp
	else:
		hp = clampi(int(round(float(max_hp) * hp_ratio)), 1, max_hp)
	_on_mp_scaling_changed()


func _on_mp_scaling_changed() -> void:
	touch_damage = scale_damage(base_unscaled_touch_dmg)


func scale_damage(raw_dmg: int) -> int:
	return maxi(1, int(round(float(raw_dmg) * mp_dmg_mult)))


func get_mp_hud_badge() -> String:
	if mp_player_count <= 1:
		return ""
	return " [CO-OP " + str(mp_player_count) + "P · HP ×" + String.num(mp_hp_mult, 2) + " · ĐA MỤC TIÊU]"


func record_attacker(attacker_id: int, dmg: int) -> void:
	var prev: float = float(threat_map.get(attacker_id, 0.0))
	threat_map[attacker_id] = prev + float(maxi(1, dmg))


func set_combat_targets(targets: Array[Dictionary], delta: float) -> void:
	combat_targets = targets
	if combat_targets.is_empty():
		primary_target_idx = 0
		return
	for k in threat_map.keys():
		threat_map[k] = maxf(0.0, float(threat_map[k]) * maxf(0.0, 1.0 - delta * 0.25))

	aggro_timer -= delta
	if primary_target_idx >= combat_targets.size():
		primary_target_idx = 0
		aggro_timer = 0.0
	if combat_targets.size() > 1 and aggro_timer <= 0.0:
		aggro_timer = randf_range(2.6, 4.0)
		var best_i: int = primary_target_idx
		var best_score: float = -999999.0
		for i in range(combat_targets.size()):
			var td: Dictionary = combat_targets[i]
			var tid: int = int(td.get("id", i))
			var tp: Vector3 = td.get("pos", Vector3.ZERO)
			var d_3d: float = tp.distance_to(pos3)
			var th: float = float(threat_map.get(tid, 0.0))
			# Score blends recent DPS threat + closeness + subtle anti-tunneling bonus for other players
			var score: float = th * 1.15 - d_3d * 4.5 + (18.0 if i != primary_target_idx else 0.0) + randf_range(-10.0, 14.0)
			if score > best_score:
				best_score = score
				best_i = i
		primary_target_idx = best_i


func cycle_to_next_target(fallback_pos: Vector3) -> Vector3:
	if combat_targets.is_empty():
		return fallback_pos
	primary_target_idx = (primary_target_idx + 1) % combat_targets.size()
	aggro_timer = 2.6
	return combat_targets[primary_target_idx].get("pos", fallback_pos)


func get_primary_target_pos(fallback_pos: Vector3) -> Vector3:
	if combat_targets.is_empty():
		return fallback_pos
	var idx: int = clampi(primary_target_idx, 0, combat_targets.size() - 1)
	return combat_targets[idx].get("pos", fallback_pos)


func get_farthest_target_pos(fallback_pos: Vector3) -> Vector3:
	if combat_targets.is_empty():
		return fallback_pos
	var far_p: Vector3 = fallback_pos
	var best_d2: float = -1.0
	for td in combat_targets:
		var tp: Vector3 = td.get("pos", fallback_pos)
		var d2: float = tp.distance_squared_to(pos3)
		if d2 > best_d2:
			best_d2 = d2
			far_p = tp
	return far_p


func get_secondary_targets(primary_pos: Vector3) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	if combat_targets.size() <= 1:
		return out
	var skipped_primary: bool = false
	for i in range(combat_targets.size()):
		var td: Dictionary = combat_targets[i]
		var tp: Vector3 = td.get("pos", Vector3.ZERO)
		if not skipped_primary and (i == primary_target_idx or Vector2(tp.x - primary_pos.x, tp.z - primary_pos.z).length_squared() < 0.25):
			skipped_primary = true
			continue
		out.append(td)
	return out


func predict_target_xz(t: Dictionary, lead_sec: float = 0.34) -> Vector3:
	var tp: Vector3 = t.get("pos", Vector3.ZERO)
	var tv: Vector3 = t.get("vel", Vector3.ZERO)
	var px: float = clampf(tp.x + tv.x * lead_sec, -World3DMap.WORLD_BOUND + 2.5, World3DMap.WORLD_BOUND - 2.5)
	var pz: float = clampf(tp.z + tv.z * lead_sec, -World3DMap.WORLD_BOUND + 2.5, World3DMap.WORLD_BOUND - 2.5)
	return Vector3(px, tp.y, pz)


func predict_target_3d(t: Dictionary, lead_sec: float = 0.34) -> Vector3:
	var tp: Vector3 = t.get("pos", Vector3.ZERO)
	var tv: Vector3 = t.get("vel", Vector3.ZERO)
	var px: float = clampf(tp.x + tv.x * lead_sec, -World3DMap.WORLD_BOUND + 2.5, World3DMap.WORLD_BOUND - 2.5)
	var py: float = clampf(tp.y + tv.y * lead_sec, 0.0, 22.0)
	var pz: float = clampf(tp.z + tv.z * lead_sec, -World3DMap.WORLD_BOUND + 2.5, World3DMap.WORLD_BOUND - 2.5)
	return Vector3(px, py, pz)


func get_phase_color() -> Color:
	return Color("#ff3850")


func get_bgm_track() -> String:
	return "boss"


func get_proj_sheet() -> String:
	return "res://assets/vfx/vfx_void_orb"


func get_sigil_tex() -> String:
	return ""


func is_daytime_enraged() -> bool:
	return false


func get_hud_title() -> String:
	return "BOSS: " + display_name + get_mp_hud_badge()


func force_phase_2() -> void:
	phase = 2


func force_phase_3() -> void:
	phase = 3


func force_phase_4() -> void:
	phase = 4


func force_pipeline(_pipe_name: String, _player_pos: Vector3, _vfx: VfxManager, _audio: AudioManager) -> String:
	return ""


func has_multi_parts() -> bool:
	return false


func get_targetable_parts() -> Array[Dictionary]:
	return []


func resolve_part_hit(_hit_pos: Vector3, _extra_radius: float = 0.0) -> String:
	return ""


func take_part_damage(part_id: String, amount: int, _hit_pos: Vector3, vfx: VfxManager, audio: AudioManager) -> Dictionary:
	var killed: bool = take_damage(amount, vfx, audio)
	return {
		"dealt": amount,
		"sealed_blocked": false,
		"part_destroyed": false,
		"boss_killed": killed,
		"part_name": display_name,
		"part_id": part_id,
	}


func get_multi_part_hud_states() -> Array[Dictionary]:
	return []


func get_camera_zoom_override() -> float:
	return 1.0


func get_camera_focus_offset() -> Vector3:
	return Vector3(0.0, 1.2, 0.0)


func get_dread_intensity() -> float:
	return 0.0


func get_skill_count() -> int:
	return 12


func take_damage(amount: int, _vfx: VfxManager, _audio: AudioManager) -> bool:
	hp = maxi(0, hp - amount)
	hit_flash = 1.0
	return hp <= 0


func step_boss(
	_delta: float,
	_world_map: World3DMap,
	_player_pos: Vector3,
	_cam: Camera3D,
	_sun_dir: Vector3,
	_vfx: VfxManager,
	_audio: AudioManager
) -> Array[Dictionary]:
	return []


func get_loot_drops() -> Array[Dictionary]:
	return [{"id": "item_core_crimson", "count": 1}, {"id": "item_bar_aether", "count": 4}]


func get_defeat_tag() -> String:
	return display_name


func get_defeat_secondary_color() -> Color:
	return Color("#ffd86b")


func get_combat_center_3d() -> Vector3:
	var qy: float = visual.sprite_quad.position.y if (visual != null and visual.sprite_quad != null) else (1.55 + air_height)
	return Vector3(pos3.x, pos3.y + qy, pos3.z)


func get_combat_half_height() -> float:
	return 1.75


func begin_defeat_sequence(vfx: VfxManager, audio: AudioManager) -> void:
	if is_defeated:
		return
	hp = 0
	is_defeated = true
	defeat_finished = false
	defeat_timer = 0.0
	defeat_stage = 0
	defeat_fx_cd = 0.08
	defeat_roll_z = 0.0
	touch_damage = 0
	vel3 = Vector3.ZERO
	defeat_origin = pos3
	hit_flash = 1.0
	if vfx != null:
		vfx.trigger_hitstop(85)
		vfx.add_trauma(0.85)
		vfx.spawn_shockwave_ring(pos3, 12.5, get_phase_color(), 12.5, true)
		vfx.spawn_burst(pos3 + Vector3(0.0, 1.6 + air_height, 0.0), get_phase_color(), 22, 9.0, true)
		vfx.spawn_floating_text(pos3 + Vector3(0.0, 3.3 + air_height, 0.0), "★ ĐÃ ĐÁNH BẠI! ★", Color("#ffe878"), 1.48)
	if audio != null:
		audio.play_sfx("boss_roar", -0.14, -2.0)


func step_defeat_common(
	delta: float,
	world_map: World3DMap,
	cam: Camera3D,
	sun_dir: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	quad_y_b: float,
	arch: String,
	stagger_cols: Vector3i,
	p_col: Color,
	s_col: Color,
	spawn_ghost_cb: Callable
) -> Array[Dictionary]:
	defeat_timer += delta
	var u: float = clampf(defeat_timer / maxf(0.5, defeat_duration), 0.0, 1.0)
	var col: int = stagger_cols.x
	var sc := Vector3.ONE
	var y_drop: float = 0.0
	var dissolve_v: float = 0.0
	var glow_c: Color = p_col.lightened(0.24)
	var emi_e: float = 2.6

	var g_y: float = world_map.get_ground_y(defeat_origin.x, defeat_origin.z)
	var is_aerial: bool = (arch == "aerial_tempest" or arch == "astral_beam")

	if u < 0.34:
		# ACT I: Fatal Stagger, Pixel-Snapped Horizontal Shudder & Staggered Sub-Detonations!
		var jitter_x: float = round(sin(defeat_timer * 46.0) * 6.0) / 32.0
		var jitter_z: float = round(cos(defeat_timer * 38.0) * 3.0) / 32.0
		pos3 = Vector3(defeat_origin.x + jitter_x, lerpf(pos3.y, g_y, minf(1.0, delta * 8.0)), defeat_origin.z + jitter_z)
		air_height = lerpf(air_height, 0.32 if is_aerial else 0.0, minf(1.0, delta * 4.5))
		hit_flash = 0.45 + 0.50 * absf(sin(defeat_timer * 24.0))
		col = stagger_cols.x if (int(floor(defeat_timer * 10.0)) % 2 == 0) else stagger_cols.y
		defeat_roll_z = sin(defeat_timer * 22.0) * 0.11
		sc = Vector3(1.0 + sin(defeat_timer * 30.0) * 0.08, 1.0 - sin(defeat_timer * 30.0) * 0.08, 1.0)
		defeat_fx_cd -= delta
		if defeat_fx_cd <= 0.0:
			defeat_fx_cd = 0.13
			if vfx != null:
				var off_e := Vector3(randf_range(-1.25, 1.25), randf_range(0.65, quad_y_b * 1.45), randf_range(-0.95, 0.95))
				var use_s: bool = (int(floor(defeat_timer * 11.0)) % 2 == 0)
				vfx.spawn_burst(pos3 + off_e, s_col if use_s else p_col, 9, 6.4, true)
				vfx.spawn_dash_ring(pos3 + off_e * 0.6, randf_range(0.0, TAU), p_col)
			if audio != null:
				audio.play_sfx("enemy_hit", 0.20, -6.0)
			if spawn_ghost_cb.is_valid():
				spawn_ghost_cb.call()
	elif u < 0.74:
		# ACT II: Archetype-Specific Collapse Kinematics & Blazing 2x2 Pixel Fracture Fissures!
		if defeat_stage < 1:
			defeat_stage = 1
			if vfx != null:
				vfx.spawn_transformation_vfx(defeat_origin, p_col, s_col, 1.80, false, cam)
				vfx.add_trauma(0.45)
			if audio != null:
				audio.play_sfx("boss_roar", -0.22, -3.0)
		var u2: float = clampf((u - 0.34) / 0.40, 0.0, 1.0)
		var j2: float = round(sin(defeat_timer * 36.0) * 3.0 * (1.0 - u2 * 0.4)) / 32.0
		pos3 = Vector3(defeat_origin.x + j2, g_y, defeat_origin.z)
		if arch == "royal_leap":
			air_height = lerpf(air_height, 0.0, minf(1.0, delta * 9.0))
			sc = Vector3(lerpf(1.05, 1.36, u2), lerpf(0.92, 0.58, u2), 1.0)
			y_drop = quad_y_b * 0.28 * u2
			defeat_roll_z = sin(defeat_timer * 16.0) * 0.07
		elif is_aerial:
			air_height = lerpf(air_height, 0.0, minf(1.0, delta * 6.5))
			defeat_roll_z = lerpf(0.08, 0.36, u2)
			sc = Vector3(1.08, 0.84, 1.0)
			y_drop = quad_y_b * 0.18 * u2
		elif arch == "serpent_tidal":
			air_height = lerpf(air_height, 0.0, minf(1.0, delta * 8.0))
			pos3.x = defeat_origin.x + sin(defeat_timer * 16.0) * 0.34 * (1.0 - u2 * 0.5)
			sc = Vector3(1.22, 0.68, 1.0)
			y_drop = quad_y_b * 0.30 * u2
			defeat_roll_z = sin(defeat_timer * 14.0) * 0.18
		else:
			air_height = lerpf(air_height, 0.0, minf(1.0, delta * 9.0))
			sc = Vector3(lerpf(1.02, 1.15, u2), lerpf(0.96, 0.76, u2), 1.0)
			y_drop = quad_y_b * 0.22 * u2
			defeat_roll_z = -0.10 * u2
		col = stagger_cols.z
		hit_flash = 0.20 + 0.55 * u2
		dissolve_v = lerpf(0.05, 0.40, u2)
		emi_e = 2.8 + u2 * 1.4
		defeat_fx_cd -= delta
		if defeat_fx_cd <= 0.0:
			defeat_fx_cd = 0.11
			if vfx != null:
				var sp_off := Vector3(randf_range(-1.1, 1.1), randf_range(0.4, quad_y_b * 1.15), randf_range(-0.9, 0.9))
				vfx.spawn_burst(pos3 + sp_off, glow_c, 6, 5.2, true)
				vfx.spawn_burst(pos3 + Vector3(0.0, 0.45, 0.0), Color("#4c4460"), 4, 4.5, false)
	else:
		# ACT III: Supernova Soul-Crown Shatter, Ascending 3D Soul Beam & Full Pixel Dissolve!
		if defeat_stage < 2:
			defeat_stage = 2
			if vfx != null:
				vfx.spawn_boss_defeat_nova(
					defeat_origin + Vector3(0.0, quad_y_b * 0.72, 0.0),
					p_col,
					s_col,
					clampf(quad_y_b / 1.45, 0.90, 1.45),
					cam
				)
				vfx.trigger_hitstop(75)
				vfx.add_trauma(0.95)
			if audio != null:
				audio.play_sfx("boss_explode", 0.03, -1.5)
		var u3: float = clampf((u - 0.74) / 0.26, 0.0, 1.0)
		pos3 = Vector3(defeat_origin.x, g_y, defeat_origin.z)
		air_height = lerpf(air_height, 0.0, minf(1.0, delta * 10.0))
		sc = Vector3(lerpf(1.10, 0.82, u3), lerpf(0.80, 1.28, u3), 1.0)
		y_drop = quad_y_b * 0.16 * (1.0 - u3)
		defeat_roll_z = lerpf(defeat_roll_z, 0.0, minf(1.0, delta * 10.0))
		col = stagger_cols.z
		hit_flash = lerpf(0.75, 1.0, u3)
		dissolve_v = lerpf(0.40, 1.0, u3)
		emi_e = 4.2 * (1.0 - u3 * 0.6)
		if visual != null and visual.aura_light != null:
			visual.aura_light.light_energy = lerpf(5.0, 0.0, u3)
		if visual != null and visual.contact_shadow != null:
			var cs_d: float = lerpf(0.95, 0.14, u3)
			visual.contact_shadow.scale = Vector3(cs_d, cs_d, 1.0)
		if u >= 1.0:
			defeat_finished = true

	position = pos3
	if visual != null:
		visual.set_defeat_dissolve(dissolve_v, glow_c)
		if visual.sprite_quad != null:
			visual.sprite_quad.position.y = maxf(0.42, quad_y_b - y_drop) + air_height
			visual.sprite_quad.scale = sc
		if visual.shadow_proxy != null:
			visual.shadow_proxy.position.y = maxf(0.42, quad_y_b - y_drop) + air_height
			visual.shadow_proxy.scale = sc
		visual.update_billboard(cam, sun_dir, col, hit_flash, emi_e, 1.12)
		if visual.sprite_quad != null:
			visual.sprite_quad.rotation.z = defeat_roll_z
	return []
