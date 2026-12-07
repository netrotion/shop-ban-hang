class_name PeerPlayer2D3D
extends Node3D

## True 24-View (8 Yaw x 3 Pitch) Multiplayer Teammate / Co-op Raid Hunter (`P2..P8`).
## Supports BOTH:
##   1) Network Remote Player (`is_bot = false`, smoothly interpolated from ENetMultiplayerPeer RPCs)
##   2) Autonomous Co-op Raid Hunter AI (`is_bot = true`, dodges Boss red danger telegraphs,
##      kites/engages by role, fires Starlight/Bloodmoon attacks, drinks potions, and respawns in 4.5s!)

const RADIUS: float = 0.42
const RESPAWN_TIME: float = 4.5

var peer_id: int = 2
var slot_number: int = 2
var display_name: String = "Đồng Đội P2"
var role: String = "mage"         # "mage" | "tank" | "ranger"
var is_bot: bool = true
var hero_skin: String = "hero_hachiware"
var equipped_item_id: String = "staff_starlight"
var party_color: Color = Color("#66e4ff")

var pos3: Vector3 = Vector3.ZERO
var vel3: Vector3 = Vector3.ZERO
var on_floor: bool = true
var facing_yaw: float = 0.0
var anim_state: String = "idle"
var anim_time: float = 0.0

var hp: int = 160
var max_hp: int = 160
var defense: int = 6
var invuln_timer: float = 0.0
var hit_flash: float = 0.0
var respawn_timer: float = 0.0

var attack_timer: float = 0.0
var attack_duration: float = 0.34
var attack_cd: float = 0.0
var dash_timer: float = 0.0
var dash_cd: float = 0.0
var dash_dir: Vector3 = Vector3.FORWARD
var heal_cd: float = 0.0
var strafe_sign: float = 1.0
var strafe_flip_cd: float = 2.4

# Network interpolation state for ENet remote human players
var _net_target_pos: Vector3 = Vector3.ZERO
var _net_target_yaw: float = 0.0
var _net_target_vel: Vector3 = Vector3.ZERO
var _net_aim_pitch: float = 0.0
var remote_terraprisma_count: int = 0
var _remote_tp_quads: Array[MeshInstance3D] = []
var _remote_tp_mats: Array[ShaderMaterial] = []

var visual: Actor2D3DVisual
var held_rig: HeldItem2D3D
var nameplate: Label3D
var slash_vfx: MeshInstance3D
var slash_mat: ShaderMaterial
var _hat_prop_quad: MeshInstance3D = null
var _hat_prop_mat: ShaderMaterial = null
var _hat_prop_skin: String = ""
var _hat_prop_phase: float = 0.0
var _hat_prop_ang_vel: float = 0.0


func setup_peer(
	p_id: int,
	p_slot: int,
	p_name: String,
	p_skin: String,
	p_item: String,
	p_role: String,
	p_color: Color,
	p_max_hp: int,
	p_def: int,
	start_pos: Vector3,
	p_is_bot: bool = true
) -> void:
	peer_id = p_id
	slot_number = p_slot
	display_name = p_name
	hero_skin = p_skin
	equipped_item_id = p_item
	role = p_role
	party_color = p_color
	max_hp = p_max_hp
	hp = p_max_hp
	defense = p_def
	is_bot = p_is_bot
	pos3 = start_pos
	_net_target_pos = start_pos
	vel3 = Vector3.ZERO
	strafe_sign = 1.0 if (p_slot % 2 == 0) else -1.0

	visual = Actor2D3DVisual.new()
	add_child(visual)
	var sz := Vector2(3.0, 3.0) if hero_skin == "hero_unicorn" else Vector2(2.0, 2.0)
	var qy: float = 1.1875 if hero_skin == "hero_unicorn" else 0.71875
	var cs := Vector2(1.45, 0.95) if hero_skin == "hero_unicorn" else Vector2(0.95, 0.72)
	visual.setup("res://assets/characters/" + hero_skin, sz, qy, 16, 24, cs, party_color, 0.95, 4.0)
	visual.facing_yaw = 0.0

	held_rig = HeldItem2D3D.new()
	add_child(held_rig)
	held_rig.setup_third_person()

	var p_sh: Shader = load("res://shaders/char_2d3d_pbr.gdshader") as Shader
	var pqm := QuadMesh.new()
	pqm.size = Vector2(2.0, 2.0)
	_hat_prop_mat = ShaderMaterial.new()
	_hat_prop_mat.shader = p_sh
	_hat_prop_mat.set_shader_parameter("albedo_sheet", AssetLoader.load_png("res://assets/characters/prop_hat_propeller_albedo.png"))
	_hat_prop_mat.set_shader_parameter("normal_sheet", AssetLoader.load_png("res://assets/characters/prop_hat_propeller_normal.png"))
	_hat_prop_mat.set_shader_parameter("emissive_sheet", AssetLoader.load_png("res://assets/characters/prop_hat_propeller_emissive.png"))
	_hat_prop_mat.set_shader_parameter("hframes", 8.0)
	_hat_prop_mat.set_shader_parameter("vframes", 3.0)
	_hat_prop_mat.set_shader_parameter("col_idx", 0.0)
	_hat_prop_mat.set_shader_parameter("row_idx", 0.0)
	_hat_prop_mat.set_shader_parameter("normal_strength", 1.05)
	_hat_prop_mat.set_shader_parameter("emissive_energy", 1.5)
	_hat_prop_mat.set_shader_parameter("defeat_dissolve", 0.0)
	_hat_prop_quad = MeshInstance3D.new()
	_hat_prop_quad.mesh = pqm
	_hat_prop_quad.layers = 2
	_hat_prop_quad.rotation_order = EULER_ORDER_YXZ
	_hat_prop_quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_hat_prop_quad.material_override = _hat_prop_mat
	_hat_prop_quad.visible = false
	add_child(_hat_prop_quad)

	var slash_shader: Shader = load("res://shaders/vfx_2d3d_sprite.gdshader") as Shader
	var sm := QuadMesh.new()
	sm.size = Vector2(2.25, 2.25)
	slash_mat = ShaderMaterial.new()
	slash_mat.shader = slash_shader
	slash_mat.set_shader_parameter("albedo_sheet", AssetLoader.load_png("res://assets/vfx/vfx_slash_arc_albedo.png"))
	slash_mat.set_shader_parameter("normal_sheet", AssetLoader.load_png("res://assets/vfx/vfx_slash_arc_normal.png"))
	slash_mat.set_shader_parameter("emissive_sheet", AssetLoader.load_png("res://assets/vfx/vfx_slash_arc_emissive.png"))
	slash_mat.set_shader_parameter("hframes", 6.0)
	slash_mat.set_shader_parameter("vframes", 1.0)
	slash_mat.set_shader_parameter("col_idx", 0.0)
	slash_mat.set_shader_parameter("row_idx", 0.0)
	slash_mat.set_shader_parameter("tint", Color(party_color.r, party_color.g, party_color.b, 1.0))
	slash_mat.set_shader_parameter("emissive_tint", Color(party_color.r, party_color.g, party_color.b, 1.0))
	slash_mat.set_shader_parameter("emissive_energy", 1.45)
	slash_vfx = MeshInstance3D.new()
	slash_vfx.mesh = sm
	slash_vfx.layers = 2
	slash_vfx.visible = false
	slash_vfx.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	slash_vfx.material_override = slash_mat
	add_child(slash_vfx)

	nameplate = Label3D.new()
	nameplate.font = PixelFont.bold()
	nameplate.font_size = 12
	nameplate.pixel_size = 0.0135
	nameplate.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	nameplate.modulate = party_color.lerp(Color.WHITE, 0.35)
	nameplate.outline_size = 3
	nameplate.outline_modulate = Color(0.05, 0.04, 0.09, 0.98)
	nameplate.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	nameplate.position = Vector3(0.0, 2.48 if hero_skin == "hero_unicorn" else 2.08, 0.0)
	add_child(nameplate)
	_refresh_nameplate()

	position = pos3


func is_alive() -> bool:
	return hp > 0 and respawn_timer <= 0.0


func set_skin_live(new_skin: String) -> void:
	if new_skin == "" or new_skin == hero_skin:
		return
	var valid_skins: Array[String] = [
		"hero_unicorn",
		"hero_chiikawa",
		"hero_hachiware",
		"hero_usagi",
		"hero_purin",
		"hero_wanderer",
		"hero_vanguard",
		"hero_courage_eggplant",
		"hero_tapi_potato",
		"hero_lollipop_kid",
		"hero_propeller_hamster",
	]
	if not valid_skins.has(new_skin):
		return
	hero_skin = new_skin
	if visual != null:
		var sz := Vector2(3.0, 3.0) if hero_skin == "hero_unicorn" else Vector2(2.0, 2.0)
		var qy: float = 1.1875 if hero_skin == "hero_unicorn" else 0.71875
		var cs := Vector2(1.45, 0.95) if hero_skin == "hero_unicorn" else Vector2(0.95, 0.72)
		visual.set_sheets("res://assets/characters/" + hero_skin, 16, 24, sz, qy, cs)
	if nameplate != null:
		nameplate.position.y = 2.48 if hero_skin == "hero_unicorn" else 2.08


func apply_network_state(
	p_pos: Vector3,
	p_vel: Vector3,
	p_yaw: float,
	p_anim: String,
	p_skin: String,
	p_item: String,
	p_hp: int,
	p_max_hp: int,
	p_attacking: bool,
	p_aim_pitch: float = 0.0,
	p_terraprisma_count: int = 0
) -> void:
	_net_target_pos = p_pos
	_net_target_vel = p_vel
	_net_target_yaw = p_yaw
	_net_aim_pitch = p_aim_pitch
	remote_terraprisma_count = clampi(p_terraprisma_count, 0, 13)
	anim_state = p_anim
	set_skin_live(p_skin)
	# Always sync exact equipped item (including "" empty slot so stale objects never linger!)
	equipped_item_id = p_item
	max_hp = maxi(1, p_max_hp)
	hp = clampi(p_hp, 0, max_hp)
	if hp <= 0 and respawn_timer <= 0.0:
		respawn_timer = RESPAWN_TIME
	elif hp > 0:
		respawn_timer = 0.0
	if p_attacking and attack_timer <= 0.0:
		trigger_attack_visual(0.30, true, party_color)
	_refresh_nameplate()


func trigger_attack_visual(duration: float = 0.32, show_slash: bool = true, col: Color = Color("#5ce8ff")) -> void:
	attack_duration = maxf(0.14, duration)
	attack_timer = attack_duration
	if show_slash and slash_vfx != null and slash_mat != null:
		slash_vfx.visible = true
		slash_mat.set_shader_parameter("tint", Color(col.r, col.g, col.b, 1.0))
		slash_mat.set_shader_parameter("emissive_tint", Color(col.r, col.g, col.b, 1.0))
		slash_vfx.position = Vector3(sin(facing_yaw) * 1.15, 0.92, cos(facing_yaw) * 1.15)


func take_damage(raw_dmg: int, knock_from: Vector3, vfx: VfxManager, audio: AudioManager) -> int:
	if not is_alive() or invuln_timer > 0.0 or dash_timer > 0.0:
		return 0
	var dealt: int = maxi(1, raw_dmg - defense)
	hp = maxi(0, hp - dealt)
	invuln_timer = 0.72
	hit_flash = 1.0
	var kb := Vector3(pos3.x - knock_from.x, 0.0, pos3.z - knock_from.z)
	if kb.length_squared() > 0.001:
		kb = kb.normalized()
		vel3.x += kb.x * 5.2
		vel3.z += kb.z * 5.2
	if vfx != null:
		vfx.spawn_floating_text(pos3 + Vector3(0.0, 1.85, 0.0), "-" + str(dealt), Color("#ff8a92"), 0.88)
		vfx.spawn_burst(pos3 + Vector3(0.0, 0.95, 0.0), Color("#ff5868"), 6, 4.0, false)
	if audio != null:
		audio.play_sfx("hurt", 0.14, -9.0)
	if hp <= 0:
		respawn_timer = RESPAWN_TIME
		vel3 = Vector3.ZERO
		if vfx != null:
			vfx.spawn_player_death_gibs(pos3, hero_skin, pos3.y)
			vfx.spawn_player_gravestone(pos3, display_name, party_color)
			vfx.spawn_floating_text(pos3 + Vector3(0.0, 2.2, 0.0), display_name + " GỤC!", Color("#ff5a6e"), 1.05)
	_refresh_nameplate()
	return dealt


func step_peer(
	delta: float,
	world_map: World3DMap,
	leader_pos: Vector3,
	boss: BossBase,
	enemies: Array[EnemyActor],
	cam: Camera3D,
	sun_dir: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	passive_qa: bool = false
) -> Array[Dictionary]:
	var actions: Array[Dictionary] = []
	anim_time += delta
	invuln_timer = maxf(0.0, invuln_timer - delta)
	hit_flash = maxf(0.0, hit_flash - delta * 6.0)
	attack_cd = maxf(0.0, attack_cd - delta)
	dash_cd = maxf(0.0, dash_cd - delta)
	heal_cd = maxf(0.0, heal_cd - delta)
	if attack_timer > 0.0:
		attack_timer = maxf(0.0, attack_timer - delta)
		if slash_vfx != null and slash_vfx.visible:
			var prog: float = clampf(1.0 - (attack_timer / maxf(0.05, attack_duration)), 0.0, 1.0)
			slash_mat.set_shader_parameter("col_idx", float(clampi(int(floor(prog * 6.0)), 0, 5)))
			if cam != null:
				var tc: Vector3 = cam.global_position - slash_vfx.global_position
				tc.y = 0.0
				if tc.length_squared() > 0.001:
					slash_vfx.global_rotation = Vector3(0.0, atan2(tc.x, tc.z), 0.0)
			if attack_timer <= 0.0:
				slash_vfx.visible = false

	# Handle Co-op Downed / 4.5s Respawn Countdown
	if respawn_timer > 0.0:
		respawn_timer = maxf(0.0, respawn_timer - delta)
		if visual != null:
			visual.visible = false
		if held_rig != null:
			held_rig.visible = false
		if respawn_timer <= 0.0 and is_bot:
			hp = max_hp
			pos3 = world_map.spawn_world_pos + Vector3(randf_range(-2.2, 2.2), 0.0, randf_range(-1.6, 2.2))
			pos3.y = world_map.get_ground_y(pos3.x, pos3.z)
			vel3 = Vector3.ZERO
			if vfx != null:
				vfx.spawn_burst(pos3 + Vector3(0.0, 1.0, 0.0), party_color, 12, 4.8, true)
				vfx.spawn_floating_text(pos3 + Vector3(0.0, 2.0, 0.0), display_name + " HỒI SINH!", Color("#78ffb8"), 0.95)
		_refresh_nameplate()
		position = pos3
		return actions

	if visual != null:
		visual.visible = true
	if held_rig != null:
		held_rig.visible = true

	if not is_bot:
		# Smoothly interpolate remote ENet human peer
		pos3 = pos3.lerp(_net_target_pos, minf(1.0, delta * 14.0))
		vel3 = _net_target_vel
		facing_yaw = lerp_angle(facing_yaw, _net_target_yaw, minf(1.0, delta * 14.0))
	elif not passive_qa:
		_step_coop_hunter_ai(delta, world_map, leader_pos, boss, enemies, vfx, audio, actions)

	position = pos3
	if visual != null:
		visual.facing_yaw = facing_yaw
		var col: int = _compute_anim_col()
		var full_row: int = visual.update_billboard(cam, sun_dir, col, hit_flash, 1.45, 1.05)
		if held_rig != null and visual.sprite_quad != null:
			var q_rot: Vector3 = visual.sprite_quad.global_rotation
			var atk_prog: float = clampf(1.0 - (attack_timer / maxf(0.05, attack_duration)), 0.0, 1.0) if attack_timer > 0.0 else 0.0
			held_rig.update_third_person(
				equipped_item_id,
				hero_skin,
				full_row,
				q_rot.y,
				q_rot.x,
				anim_state,
				anim_time,
				atk_prog,
				attack_timer,
				visual.sprite_quad.position.y,
				_net_aim_pitch
			)
		if _hat_prop_quad != null and _hat_prop_mat != null:
			var prop_on: bool = (hero_skin == "hero_lollipop_kid" or hero_skin == "hero_propeller_hamster") and is_alive() and visual.visible
			_hat_prop_quad.visible = prop_on
			if prop_on and visual.sprite_quad != null:
				if _hat_prop_skin != hero_skin:
					var p_pref: String = "res://assets/characters/prop_hat_propeller_hamster" if hero_skin == "hero_propeller_hamster" else "res://assets/characters/prop_hat_propeller"
					_hat_prop_mat.set_shader_parameter("albedo_sheet", AssetLoader.load_png(p_pref + "_albedo.png"))
					_hat_prop_mat.set_shader_parameter("normal_sheet", AssetLoader.load_png(p_pref + "_normal.png"))
					_hat_prop_mat.set_shader_parameter("emissive_sheet", AssetLoader.load_png(p_pref + "_emissive.png"))
					_hat_prop_skin = hero_skin
				var mspd: float = Vector3(vel3.x, vel3.y * 0.65, vel3.z).length()
				var target_w: float = clampf(10.0 + mspd * 2.4, 11.0, 32.0) if (mspd > 0.20 or anim_state == "walk") else 0.0
				_hat_prop_ang_vel = move_toward(_hat_prop_ang_vel, target_w, (48.0 if target_w > 0.0 else 28.0) * delta)
				_hat_prop_phase = fposmod(_hat_prop_phase + _hat_prop_ang_vel * delta, 8.0)
				var bob_m_p: float = Player2D3D.HAT_PROP_COL_BOB_PX[clampi(col, 0, Player2D3D.HAT_PROP_COL_BOB_PX.size() - 1)] / 32.0
				var qb_p: Basis = visual.sprite_quad.global_basis.orthonormalized()
				_hat_prop_quad.global_position = visual.sprite_quad.global_position + qb_p.y * bob_m_p + qb_p.z * 0.008
				_hat_prop_quad.global_rotation = visual.sprite_quad.global_rotation
				_hat_prop_quad.scale = visual.sprite_quad.scale
				var p_col_i: int = posmod(int(floor(_hat_prop_phase)), 8)
				_hat_prop_mat.set_shader_parameter("col_idx", float(p_col_i))
				_hat_prop_mat.set_shader_parameter("row_idx", float(clampi(visual.last_pitch_band, 0, 2)))
				_hat_prop_mat.set_shader_parameter("hit_flash", hit_flash)
	_sync_remote_terraprisma_wings(cam)
	_refresh_nameplate()
	return actions


func _sync_remote_terraprisma_wings(cam: Camera3D) -> void:
	if remote_terraprisma_count <= 0 or not is_alive():
		for q in _remote_tp_quads:
			if is_instance_valid(q):
				q.visible = false
		return
	var tp_sh: Shader = load("res://shaders/terraprisma_blade.gdshader") as Shader
	var t_alb: Texture2D = AssetLoader.load_png("res://assets/vfx/vfx_terraprisma_blade_albedo.png")
	var t_nrm: Texture2D = AssetLoader.load_png("res://assets/vfx/vfx_terraprisma_blade_normal.png")
	var t_emi: Texture2D = AssetLoader.load_png("res://assets/vfx/vfx_terraprisma_blade_emissive.png")
	while _remote_tp_quads.size() < remote_terraprisma_count:
		var bi: int = _remote_tp_quads.size()
		var hue_c: Color = TerraprismaManager.PRISM_COLORS[bi % TerraprismaManager.PRISM_COLORS.size()]
		var qm := QuadMesh.new()
		qm.size = Vector2(1.75, 1.75)
		var sm := ShaderMaterial.new()
		sm.shader = tp_sh
		sm.set_shader_parameter("albedo_sheet", t_alb)
		sm.set_shader_parameter("normal_sheet", t_nrm)
		sm.set_shader_parameter("emissive_sheet", t_emi)
		sm.set_shader_parameter("hframes", 8.0)
		sm.set_shader_parameter("vframes", 4.0)
		sm.set_shader_parameter("col_idx", float(bi % 8))
		sm.set_shader_parameter("row_idx", 0.0)
		sm.set_shader_parameter("tint", Color(hue_c.r, hue_c.g, hue_c.b, 1.0))
		sm.set_shader_parameter("emissive_tint", Color(hue_c.r, hue_c.g, hue_c.b, 1.0))
		sm.set_shader_parameter("emissive_energy", 1.38)
		sm.set_shader_parameter("shimmer_phase", float(bi) * 0.45)
		sm.set_shader_parameter("is_ghost", 0.0)
		var mi := MeshInstance3D.new()
		mi.mesh = qm
		mi.layers = 2
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		mi.material_override = sm
		add_child(mi)
		_remote_tp_quads.append(mi)
		_remote_tp_mats.append(sm)
	var back_dir := Vector3(-sin(facing_yaw), 0.0, -cos(facing_yaw))
	var right_dir := Vector3(cos(facing_yaw), 0.0, -sin(facing_yaw))
	var active_n: int = maxi(1, remote_terraprisma_count)
	for bi in range(_remote_tp_quads.size()):
		var mi: MeshInstance3D = _remote_tp_quads[bi]
		if not is_instance_valid(mi):
			continue
		if bi >= remote_terraprisma_count:
			mi.visible = false
			continue
		mi.visible = true
		var slot_u: float = 0.5 if active_n <= 1 else float(bi) / float(active_n - 1)
		var fan_ang: float = lerpf(-1.28, 1.28, slot_u)
		var arch_k: float = cos(fan_ang * 0.72)
		var fan_x: float = sin(fan_ang) * (1.28 + (1.0 - arch_k) * 0.42)
		var fan_y: float = 1.15 + arch_k * 1.32 + sin(anim_time * 3.6 - absf(slot_u - 0.5) * 3.2) * 0.10
		mi.position = back_dir * (0.95 + absf(sin(fan_ang)) * 0.35) + right_dir * fan_x + Vector3(0.0, fan_y, 0.0)
		if bi < _remote_tp_mats.size() and _remote_tp_mats[bi] != null:
			var sm_i: ShaderMaterial = _remote_tp_mats[bi]
			sm_i.set_shader_parameter("col_idx", float(int(floor(anim_time * 14.0 + float(bi) * 1.15)) % 8))
			sm_i.set_shader_parameter("shimmer_phase", anim_time + float(bi) * 0.45)
		if cam != null:
			mi.look_at(cam.global_position, Vector3.UP)
			mi.rotate_object_local(Vector3.UP, PI)
			mi.rotate_object_local(Vector3.FORWARD, -fan_ang * 0.52)


func _step_coop_hunter_ai(
	delta: float,
	world_map: World3DMap,
	leader_pos: Vector3,
	boss: BossBase,
	enemies: Array[EnemyActor],
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	# 1. Auto-drink Health Potion when below 48% HP
	if hp < int(float(max_hp) * 0.48) and heal_cd <= 0.0:
		heal_cd = 6.5
		var gain: int = mini(max_hp - hp, 55)
		hp += gain
		if vfx != null:
			vfx.spawn_floating_text(pos3 + Vector3(0.0, 1.9, 0.0), "+" + str(gain) + " HP", Color("#66ff9e"), 0.85)
			vfx.spawn_burst(pos3 + Vector3(0.0, 0.9, 0.0), Color("#ff5a78"), 8, 3.6, true)

	# 2. Danger Telegraph Dodge Logic (steps/dashes away from Boss red meteor circles!)
	var dodge_vec := Vector3.ZERO
	if vfx != null:
		for tg in vfx.get_active_telegraphs():
			var tc: Vector3 = tg.get("center", Vector3.ZERO)
			var tr: float = float(tg.get("radius", 2.2)) + 0.85
			var away := Vector3(pos3.x - tc.x, 0.0, pos3.z - tc.z)
			var d_tg: float = away.length()
			if d_tg < tr:
				var push_dir: Vector3 = away.normalized() if d_tg > 0.05 else Vector3(cos(float(slot_number) * 1.4), 0.0, sin(float(slot_number) * 1.4))
				dodge_vec += push_dir * (1.8 + (tr - d_tg))
				if dash_cd <= 0.0 and d_tg < tr * 0.72:
					dash_dir = push_dir
					dash_timer = 0.20
					dash_cd = 1.65
					if vfx != null:
						vfx.spawn_dash_ring(pos3, atan2(dash_dir.x, dash_dir.z), party_color)

	# 3. Pick Target (Boss priority, else nearest Enemy, else follow P1 in loose formation)
	var has_target: bool = false
	var target_pos: Vector3 = leader_pos
	var target_is_boss: bool = false
	if boss != null and is_instance_valid(boss) and boss.hp > 0:
		has_target = true
		target_is_boss = true
		target_pos = boss.pos3
	else:
		var best_d2: float = 18.0 * 18.0
		for e in enemies:
			if is_instance_valid(e):
				var d2: float = Vector2(e.pos3.x - pos3.x, e.pos3.z - pos3.z).length_squared()
				if d2 < best_d2:
					best_d2 = d2
					target_pos = e.pos3
					has_target = true

	strafe_flip_cd -= delta
	if strafe_flip_cd <= 0.0:
		strafe_flip_cd = randf_range(2.2, 4.2)
		strafe_sign = -strafe_sign

	var move_v := Vector3.ZERO
	var move_spd: float = 6.2 if role == "ranger" else (5.8 if role == "mage" else 5.4)
	if dash_timer > 0.0:
		dash_timer -= delta
		move_v = dash_dir * 13.5
		facing_yaw = atan2(dash_dir.x, dash_dir.z)
	elif dodge_vec.length_squared() > 0.05:
		var dd: Vector3 = dodge_vec.normalized()
		move_v = dd * (move_spd * 1.15)
		facing_yaw = atan2(dd.x, dd.z)
	elif has_target:
		var to_t := Vector3(target_pos.x - pos3.x, 0.0, target_pos.z - pos3.z)
		var dist_t: float = maxf(0.01, to_t.length())
		var dir_t: Vector3 = to_t / dist_t
		facing_yaw = atan2(dir_t.x, dir_t.z)
		var perp := Vector3(-dir_t.z, 0.0, dir_t.x) * strafe_sign
		var pref_r: float = 8.0 if role == "mage" else (5.8 if role == "ranger" else 3.4)
		var radial: float = clampf((dist_t - pref_r) * 0.55, -0.85, 1.0)
		var want: Vector3 = dir_t * radial + perp * 0.68
		if want.length_squared() > 0.01:
			move_v = want.normalized() * move_spd

		# Trigger role-appropriate attack!
		if attack_cd <= 0.0:
			var max_atk_r: float = 15.5 if role == "mage" else (11.5 if role == "ranger" else 5.2)
			if dist_t <= max_atk_r:
				if role == "mage":
					attack_cd = 0.62
					trigger_attack_visual(0.28, false, party_color)
					actions.append({
						"type": "peer_proj",
						"peer_id": peer_id,
						"pos": pos3 + dir_t * 0.8 + Vector3(0.0, 1.05, 0.0),
						"vel": dir_t * 19.5,
						"damage": 24,
						"color": Color("#54dcff"),
						"piercing": false,
						"scale": 1.0,
					})
				elif role == "tank":
					attack_cd = 0.56
					trigger_attack_visual(0.32, true, Color("#ff4658"))
					actions.append({
						"type": "peer_melee",
						"peer_id": peer_id,
						"center": pos3 + dir_t * 1.75,
						"range": 3.4,
						"damage": 30,
						"knock": dir_t * 8.5,
					})
					if target_is_boss or dist_t > 3.6:
						actions.append({
							"type": "peer_proj",
							"peer_id": peer_id,
							"pos": pos3 + dir_t * 1.1 + Vector3(0.0, 1.0, 0.0),
							"vel": dir_t * 18.0,
							"damage": 22,
							"color": Color("#ff4252"),
							"piercing": true,
							"scale": 1.12,
						})
				else:
					attack_cd = 0.48
					trigger_attack_visual(0.28, true, Color("#4af2a8"))
					actions.append({
						"type": "peer_proj",
						"peer_id": peer_id,
						"pos": pos3 + dir_t * 0.9 + Vector3(0.0, 1.0, 0.0),
						"vel": dir_t * 20.5,
						"damage": 22,
						"color": Color("#46f2a8"),
						"piercing": false,
						"scale": 0.96,
					})
	else:
		# Follow P1 in loose semicircular formation
		var f_ang: float = float(slot_number - 1) * 1.35 + 0.55
		var form_p: Vector3 = leader_pos + Vector3(cos(f_ang) * 2.8, 0.0, sin(f_ang) * 2.8)
		var to_f := Vector3(form_p.x - pos3.x, 0.0, form_p.z - pos3.z)
		if to_f.length() > 0.85:
			var df: Vector3 = to_f.normalized()
			move_v = df * minf(move_spd, to_f.length() * 2.2)
			facing_yaw = atan2(df.x, df.z)

	vel3.x = lerpf(vel3.x, move_v.x, minf(1.0, delta * 10.0))
	vel3.z = lerpf(vel3.z, move_v.z, minf(1.0, delta * 10.0))
	vel3.y -= 25.0 * delta
	var res: Dictionary = world_map.resolve_3d_body(pos3, vel3, RADIUS, delta)
	pos3 = res["pos"]
	vel3 = res["vel"]
	on_floor = bool(res["on_floor"])

	if attack_timer > 0.0:
		anim_state = "attack"
	elif not on_floor:
		anim_state = "jump"
	elif Vector2(vel3.x, vel3.z).length() > 0.45:
		anim_state = "walk"
	else:
		anim_state = "idle"


func _compute_anim_col() -> int:
	if anim_state == "attack":
		var p: float = clampf(1.0 - (attack_timer / maxf(0.05, attack_duration)), 0.0, 0.99)
		return 12 + int(floor(p * 4.0))
	if anim_state == "jump":
		return 10 if vel3.y > 0.0 else 11
	if anim_state == "walk":
		return 4 + (int(floor(anim_time * 9.5)) % 6)
	return int(floor(anim_time * 4.2)) % 4


func _refresh_nameplate() -> void:
	if nameplate == null:
		return
	if respawn_timer > 0.0:
		nameplate.text = "[P" + str(slot_number) + "] " + display_name + "\nHồi sinh " + String.num(respawn_timer, 1) + "s"
		nameplate.modulate = Color("#ff8a92")
	else:
		nameplate.text = "[P" + str(slot_number) + "] " + display_name + "\n" + str(hp) + "/" + str(max_hp) + " HP"
		nameplate.modulate = party_color.lerp(Color.WHITE, 0.25)
