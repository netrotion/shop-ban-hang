class_name NpcActor
extends Node3D

## True 24-View (8 Yaw x 3 Pitch) Interactive Sanctuary NPC (12x24 of 64x64):
##   - Cols 0..3 : Idle breathe + prop glow
##   - Cols 4..7 : Gentle village stroll around Sanctuary post
##   - Cols 8..11: Signature interactive greet/work flourish!

var npc_id: String = ""
var display_name: String = ""
var short_name: String = ""
var role_label: String = ""
var service_key: String = ""
var aura_color: Color = Color("#7ce8ff")

var home_pos: Vector3 = Vector3.ZERO
var pos3: Vector3 = Vector3.ZERO
var vel3: Vector3 = Vector3.ZERO
var _wander_target: Vector3 = Vector3.ZERO
var _wander_pause: float = 2.5

var anim_time: float = 0.0
var interact_timer: float = 0.0
var forced_col: int = -1
var _greet_idx: int = 0

var visual: Actor2D3DVisual
var nameplate: Label3D


func setup(p_npc_id: String) -> void:
	var info: Dictionary = CampaignRoster.get_npc(p_npc_id)
	npc_id = p_npc_id
	display_name = String(info.get("name", p_npc_id))
	short_name = String(info.get("short_name", display_name))
	role_label = String(info.get("role", "Cư Dân Thánh Địa"))
	service_key = String(info.get("service_key", ""))
	aura_color = info.get("aura_color", Color("#7ce8ff"))
	home_pos = info.get("home_pos", Vector3.ZERO)
	pos3 = home_pos
	_wander_target = home_pos
	_wander_pause = randf_range(1.2, 3.4)

	var sheet: String = String(info.get("sheet", "res://assets/npcs/" + p_npc_id))
	var q_sz: Vector2 = info.get("quad_size", Vector2(2.05, 2.05))
	var q_y: float = float(info.get("quad_y", 0.74))

	visual = Actor2D3DVisual.new()
	add_child(visual)
	visual.setup(sheet, q_sz, q_y, 12, 24, Vector2(0.95, 0.72), aura_color, 0.55, 3.6)
	visual.facing_yaw = atan2(-home_pos.x, -home_pos.z)

	nameplate = Label3D.new()
	nameplate.font = PixelFont.bold()
	nameplate.font_size = 12
	nameplate.pixel_size = 0.0145
	nameplate.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	nameplate.modulate = Color("#fff5d8")
	nameplate.outline_size = 3
	nameplate.outline_modulate = Color(0.04, 0.04, 0.09, 0.96)
	nameplate.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	nameplate.no_depth_test = false
	nameplate.position = Vector3(0.0, q_sz.y + 0.16, 0.0)
	nameplate.text = short_name + "\n" + role_label
	add_child(nameplate)

	position = pos3


func trigger_interact() -> String:
	interact_timer = 1.45
	var info: Dictionary = CampaignRoster.get_npc(npc_id)
	var greets: Array = info.get("greetings", ["Chào mừng tới Thánh Địa!"])
	var line: String = String(greets[_greet_idx % maxi(1, greets.size())])
	_greet_idx += 1
	return line


func step_npc(
	delta: float,
	world_map: World3DMap,
	player_pos: Vector3,
	cam: Camera3D,
	sun_dir: Vector3,
	passive: bool = false
) -> void:
	anim_time += delta
	interact_timer = maxf(0.0, interact_timer - delta)

	var to_p := Vector3(player_pos.x - pos3.x, 0.0, player_pos.z - pos3.z)
	var dist_p: float = to_p.length()

	if not passive:
		if dist_p < 4.2 or interact_timer > 0.0:
			vel3 = vel3.lerp(Vector3.ZERO, minf(1.0, delta * 12.0))
			if dist_p > 0.05:
				var want_yaw: float = atan2(to_p.x, to_p.z)
				visual.facing_yaw = lerp_angle(visual.facing_yaw, want_yaw, minf(1.0, delta * 8.0))
		else:
			_wander_pause -= delta
			var to_w := Vector3(_wander_target.x - pos3.x, 0.0, _wander_target.z - pos3.z)
			if to_w.length() > 0.25 and _wander_pause <= 0.0:
				var d_w: Vector3 = to_w.normalized()
				vel3.x = move_toward(vel3.x, d_w.x * 1.45, 8.0 * delta)
				vel3.z = move_toward(vel3.z, d_w.z * 1.45, 8.0 * delta)
				visual.facing_yaw = lerp_angle(visual.facing_yaw, atan2(d_w.x, d_w.z), minf(1.0, delta * 6.0))
			else:
				vel3.x = move_toward(vel3.x, 0.0, 10.0 * delta)
				vel3.z = move_toward(vel3.z, 0.0, 10.0 * delta)
				if _wander_pause <= -0.5:
					_wander_pause = randf_range(2.2, 4.8)
					var a_r: float = randf_range(0.0, TAU)
					var r_r: float = randf_range(0.4, 1.55)
					_wander_target = home_pos + Vector3(cos(a_r) * r_r, 0.0, sin(a_r) * r_r)

		pos3.x += vel3.x * delta
		pos3.z += vel3.z * delta
		pos3.y = world_map.get_ground_y(pos3.x, pos3.z)
		position = pos3

	var col: int = 0
	if forced_col >= 0:
		col = clampi(forced_col, 0, 11)
	elif interact_timer > 0.0:
		col = 8 + (int(floor(anim_time * 6.5)) % 4)
	elif Vector2(vel3.x, vel3.z).length() > 0.22:
		col = 4 + (int(floor(anim_time * 5.8)) % 4)
	else:
		col = int(floor(anim_time * 3.0)) % 4

	visual.update_billboard(cam, sun_dir, col, 0.0, 2.3, 1.05)

	if nameplate != null:
		if passive:
			nameplate.visible = true
			nameplate.text = short_name
			nameplate.modulate = Color("#fff5d8")
		elif dist_p < 3.4:
			nameplate.visible = true
			nameplate.text = short_name + "\n[F] " + role_label
			nameplate.modulate = Color("#ffe680")
		elif dist_p < 11.0:
			nameplate.visible = true
			nameplate.text = short_name + "\n" + role_label
			nameplate.modulate = Color("#e4eeff")
		else:
			nameplate.visible = false
