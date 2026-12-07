class_name EnemyActor
extends Node3D

## True 24-View (8 Yaw x 3 Pitch) 2D3D Mob in 3D World Space (16x24 Action Sheets):
##   - "slime"  : Emerald/Cyan Crystal Gel Slime (Idle 0..3, Hop 4..9, Crystal Spike Lunge 10..15)
##   - "raider" : Shadow Crypt Void Oni Raider (Idle 0..3, Stalk Sprint 4..9, Twin-Scythe X-Cleave 10..15)
##   - "golem"  : Aether Crystal Basalt Golem (Idle 0..3, Colossus Stomp 4..9, Double-Fist Seismic Slam 10..15)

var kind: String = "slime"
var display_name: String = "Slime Tinh Thể"
var pos3: Vector3 = Vector3.ZERO
var vel3: Vector3 = Vector3.ZERO
var radius: float = 0.55
var _quad_y: float = 0.72
var _hurt_half_y: float = 0.95

var hp: int = 55
var max_hp: int = 55
var touch_damage: int = 12
var move_speed: float = 3.2
var ai_timer: float = 0.0
var attack_timer: float = 0.0
var attack_dur: float = 0.56
var attack_cd: float = 0.0
var hop_land_timer: float = 0.0
var _was_airborne: bool = false
var _strike_fx_done: bool = false
var forced_col: int = -1
var anim_time: float = 0.0
var hit_flash: float = 0.0

var visual: Actor2D3DVisual
var hp_bg: MeshInstance3D
var hp_fill: MeshInstance3D


func setup(p_kind: String, start_pos: Vector3) -> void:
	kind = p_kind
	pos3 = start_pos

	var sheet: String = "res://assets/creatures/mob_slime"
	var q_sz := Vector2(1.65, 1.65)
	var q_y: float = 0.58
	var hf: int = 16
	var aura_c := Color("#4cf2a8")
	var aura_e: float = 0.65
	var contact_s := Vector2(0.95, 0.72)

	match kind:
		"slime":
			display_name = "Slime Tinh Thể"
			max_hp = 52
			touch_damage = 10
			move_speed = 3.2
			radius = 0.52
		"raider":
			display_name = "Kỵ Sĩ Hắc Ám"
			max_hp = 88
			touch_damage = 16
			move_speed = 4.3
			radius = 0.48
			sheet = "res://assets/creatures/mob_raider"
			q_sz = Vector2(2.0, 2.0)
			q_y = 0.72
			hf = 16
			aura_c = Color("#ff4778")
			aura_e = 0.85
		"golem":
			display_name = "Người Đá Aether"
			max_hp = 165
			touch_damage = 22
			move_speed = 2.6
			radius = 0.78
			sheet = "res://assets/creatures/mob_golem"
			q_sz = Vector2(2.65, 2.65)
			q_y = 1.06
			hf = 16
			aura_c = Color("#48dcff")
			aura_e = 1.25
			contact_s = Vector2(1.45, 1.05)

	hp = max_hp
	_quad_y = q_y
	_hurt_half_y = 0.85 if kind == "slime" else (1.35 if kind == "golem" else 1.05)
	visual = Actor2D3DVisual.new()
	add_child(visual)
	visual.setup(sheet, q_sz, q_y, hf, 24, contact_s, aura_c, aura_e, 4.5)
	visual.facing_yaw = randf_range(-PI, PI)

	# Crisp Pixel Low-Poly Overhead HP Bar
	var bg_m := QuadMesh.new()
	bg_m.size = Vector2(1.24, 0.16)
	var bg_mat := StandardMaterial3D.new()
	bg_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	bg_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	bg_mat.alpha_scissor_threshold = 0.4
	bg_mat.albedo_texture = AssetLoader.load_png("res://assets/ui/ui_bar_frame.png")
	bg_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	hp_bg = MeshInstance3D.new()
	hp_bg.mesh = bg_m
	hp_bg.material_override = bg_mat
	hp_bg.position = Vector3(0.0, q_sz.y * 0.92, 0.0)
	hp_bg.visible = false
	hp_bg.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(hp_bg)

	var fl_m := QuadMesh.new()
	fl_m.size = Vector2(1.10, 0.09)
	var fl_mat := StandardMaterial3D.new()
	fl_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	fl_mat.albedo_texture = AssetLoader.load_png("res://assets/ui/ui_hp_fill.png")
	fl_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	hp_fill = MeshInstance3D.new()
	hp_fill.mesh = fl_m
	hp_fill.material_override = fl_mat
	hp_fill.position = Vector3(0.0, 0.0, 0.015)
	hp_fill.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	hp_bg.add_child(hp_fill)

	position = pos3


func take_damage(amount: int, knock_xz: Vector3) -> bool:
	hp = maxi(0, hp - amount)
	hit_flash = 1.0
	var k := Vector3(knock_xz.x, 0.0, knock_xz.z)
	if k.length_squared() > 0.001:
		k = k.normalized()
	vel3.x += k.x * 7.0
	vel3.z += k.z * 7.0
	vel3.y = 3.2
	hp_bg.visible = (hp > 0 and hp < max_hp)
	var ratio: float = clampf(float(hp) / float(max_hp), 0.01, 1.0)
	hp_fill.scale.x = ratio
	hp_fill.position.x = -(1.0 - ratio) * 0.56
	return hp <= 0


func get_combat_center_3d() -> Vector3:
	return Vector3(pos3.x, pos3.y + _quad_y + 0.12, pos3.z)


func get_combat_half_height() -> float:
	return _hurt_half_y


func get_loot_drops() -> Array[Dictionary]:
	match kind:
		"slime":
			return [{"id": "item_gel", "count": randi_range(1, 2)}, {"id": "item_ore_copper", "count": 1}]
		"raider":
			return [{"id": "item_lens", "count": randi_range(1, 2)}, {"id": "item_ore_iron", "count": 1}]
		"golem":
			return [{"id": "item_crystal_aether", "count": randi_range(2, 3)}, {"id": "item_ore_iron", "count": 2}]
		_:
			return [{"id": "item_gel", "count": 1}]


func is_attack_striking() -> bool:
	if attack_timer <= 0.0 or attack_dur <= 0.01:
		return false
	var u: float = clampf(1.0 - attack_timer / attack_dur, 0.0, 1.0)
	return u >= 0.34 and u <= 0.74


func get_strike_reach() -> float:
	match kind:
		"golem":
			return 1.15
		"raider":
			return 0.85
		_:
			return 0.62


func step_3d(
	delta: float,
	world_map: World3DMap,
	player_pos: Vector3,
	cam: Camera3D,
	sun_dir: Vector3,
	passive: bool = false,
	vfx: VfxManager = null,
	audio: AudioManager = null
) -> void:
	anim_time += delta
	ai_timer -= delta
	attack_cd = maxf(0.0, attack_cd - delta)
	attack_timer = maxf(0.0, attack_timer - delta)
	hop_land_timer = maxf(0.0, hop_land_timer - delta)
	hit_flash = maxf(0.0, hit_flash - delta * 6.0)

	var ground_y: float = world_map.get_ground_y(pos3.x, pos3.z)
	var on_ground: bool = pos3.y <= ground_y + 0.05
	if _was_airborne and on_ground:
		hop_land_timer = 0.14
	_was_airborne = not on_ground

	var to_p := Vector3(player_pos.x - pos3.x, 0.0, player_pos.z - pos3.z)
	var dist: float = to_p.length()

	if not passive and dist < 14.5 and dist > 0.20:
		var dir: Vector3 = to_p / dist
		if attack_timer <= 0.0 or (1.0 - attack_timer / maxf(0.1, attack_dur)) < 0.34:
			visual.facing_yaw = atan2(dir.x, dir.z)

		if kind == "slime":
			if attack_timer > 0.0:
				var u_s: float = clampf(1.0 - attack_timer / maxf(0.1, attack_dur), 0.0, 1.0)
				if not _strike_fx_done and u_s >= 0.32:
					_strike_fx_done = true
					vel3.x = dir.x * move_speed * 2.05
					vel3.z = dir.z * move_speed * 2.05
					vel3.y = 3.1
					if vfx != null:
						vfx.spawn_burst(pos3 + Vector3(0.0, 0.65, 0.0), Color("#66ffba"), 6, 4.4, true)
				elif on_ground:
					vel3.x = move_toward(vel3.x, 0.0, 16.0 * delta)
					vel3.z = move_toward(vel3.z, 0.0, 16.0 * delta)
			elif on_ground:
				vel3.x = move_toward(vel3.x, 0.0, 14.0 * delta)
				vel3.z = move_toward(vel3.z, 0.0, 14.0 * delta)
				if dist <= 2.55 and attack_cd <= 0.0:
					attack_dur = 0.52
					attack_timer = attack_dur
					attack_cd = 1.45
					_strike_fx_done = false
				elif ai_timer <= 0.0:
					ai_timer = randf_range(0.95, 1.50)
					vel3.x = dir.x * move_speed * 1.45
					vel3.z = dir.z * move_speed * 1.45
					vel3.y = 5.4
		elif kind == "raider":
			if attack_timer > 0.0:
				var u_r: float = clampf(1.0 - attack_timer / maxf(0.1, attack_dur), 0.0, 1.0)
				if not _strike_fx_done and u_r >= 0.34:
					_strike_fx_done = true
					vel3.x = dir.x * move_speed * 1.85
					vel3.z = dir.z * move_speed * 1.85
					if vfx != null:
						vfx.spawn_burst(pos3 + dir * 0.75 + Vector3(0.0, 0.95, 0.0), Color("#ff4788"), 8, 5.2, true)
					if audio != null:
						audio.play_sfx("sword_swing", 0.14, -7.0)
				else:
					vel3.x = move_toward(vel3.x, 0.0, 18.0 * delta)
					vel3.z = move_toward(vel3.z, 0.0, 18.0 * delta)
			elif dist > radius + 1.25:
				vel3.x = move_toward(vel3.x, dir.x * move_speed, 16.0 * delta)
				vel3.z = move_toward(vel3.z, dir.z * move_speed, 16.0 * delta)
			else:
				vel3.x = move_toward(vel3.x, 0.0, 20.0 * delta)
				vel3.z = move_toward(vel3.z, 0.0, 20.0 * delta)
				if attack_cd <= 0.0:
					attack_dur = 0.56
					attack_timer = attack_dur
					attack_cd = 0.95
					_strike_fx_done = false
		else:
			# Golem: lumbering colossus chase + seismic double-fist ground slam!
			if attack_timer > 0.0:
				vel3.x = move_toward(vel3.x, 0.0, 22.0 * delta)
				vel3.z = move_toward(vel3.z, 0.0, 22.0 * delta)
				var u_g: float = clampf(1.0 - attack_timer / maxf(0.1, attack_dur), 0.0, 1.0)
				if not _strike_fx_done and u_g >= 0.50:
					_strike_fx_done = true
					if vfx != null:
						vfx.spawn_shockwave_ring(pos3 + dir * 0.65, 3.2, Color("#48dcff"), 8.5)
						vfx.spawn_burst(pos3 + dir * 0.85 + Vector3(0.0, 0.45, 0.0), Color("#63e6ff"), 10, 6.0, true)
						vfx.add_trauma(0.16)
					if audio != null:
						audio.play_sfx("enemy_hit", 0.08, -5.0)
			elif dist > radius + 1.35:
				vel3.x = move_toward(vel3.x, dir.x * move_speed, 14.0 * delta)
				vel3.z = move_toward(vel3.z, dir.z * move_speed, 14.0 * delta)
			else:
				vel3.x = move_toward(vel3.x, 0.0, 20.0 * delta)
				vel3.z = move_toward(vel3.z, 0.0, 20.0 * delta)
				if attack_cd <= 0.0:
					attack_dur = 0.78
					attack_timer = attack_dur
					attack_cd = 1.45
					_strike_fx_done = false
	else:
		vel3.x = move_toward(vel3.x, 0.0, 14.0 * delta)
		vel3.z = move_toward(vel3.z, 0.0, 14.0 * delta)

	vel3.y -= 22.0 * delta
	var res: Dictionary = world_map.resolve_3d_body(pos3, vel3, radius, delta)
	pos3 = res["pos"]
	vel3 = res["vel"]
	position = pos3

	var col: int = 0
	if forced_col >= 0:
		col = clampi(forced_col, 0, 15)
	elif attack_timer > 0.0:
		var u_atk: float = clampf(1.0 - attack_timer / maxf(0.1, attack_dur), 0.0, 0.999)
		col = 10 + int(floor(u_atk * 6.0))
	elif kind == "slime":
		if not on_ground:
			if vel3.y > 2.6:
				col = 5
			elif vel3.y > 0.6:
				col = 6
			elif vel3.y > -1.2:
				col = 7
			else:
				col = 8
		elif hop_land_timer > 0.0:
			col = 9
		elif not passive and ai_timer > 0.0 and ai_timer < 0.16 and dist < 14.5:
			col = 4
		else:
			col = int(floor(anim_time * 3.5)) % 4
	else:
		if Vector2(vel3.x, vel3.z).length() > 0.32:
			var walk_fps: float = 9.6 if kind == "raider" else 7.2
			col = 4 + (int(floor(anim_time * walk_fps)) % 6)
		else:
			col = int(floor(anim_time * 3.2)) % 4

	visual.update_billboard(cam, sun_dir, col, hit_flash, 2.5, 1.05)

	if hp_bg.visible and cam != null:
		var to_c: Vector3 = cam.global_position - hp_bg.global_position
		to_c.y = 0.0
		if to_c.length_squared() > 0.001:
			hp_bg.global_rotation = Vector3(0.0, atan2(to_c.x, to_c.z), 0.0)
