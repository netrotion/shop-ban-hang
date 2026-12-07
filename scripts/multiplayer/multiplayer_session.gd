class_name MultiplayerSession
extends Node

## Unified Multiplayer Manager supporting BOTH:
##   1) Real LAN / Localhost Networking via Godot 4 ENetMultiplayerPeer (Host UDP :7777 & Join IP:Port)
##      with 20Hz player transform/skin/item sync & reliable combat/boss/build/drop RPCs.
##   2) Instant Solo-Testable Co-op Raid Party Hunters (1..6 Players) sharing the EXACT SAME
##      `PeerPlayer2D3D` entity class & `combat_targets` Boss Scaling / Multi-Target pipeline!

signal party_count_changed(new_total: int)
signal network_status_changed(status_text: String)
signal remote_combat_event_received(ev: Dictionary)
signal remote_boss_state_received(state: Dictionary)
signal remote_chat_message_received(sender_name: String, text: String, color_hex: String, is_emote: bool)

const DEFAULT_PORT: int = 7777
const MAX_LAN_CLIENTS: int = 7
const BOT_ID_BASE: int = 9000

const COOP_HUNTER_ROSTER: Array[Dictionary] = [
	{
		"name": "Linh Pháp Hachiware",
		"skin": "hero_hachiware",
		"item": "staff_starlight",
		"role": "mage",
		"color": Color("#5ce8ff"),
		"max_hp": 160,
		"def": 5,
	},
	{
		"name": "Hộ Vệ Long Huyết",
		"skin": "hero_vanguard",
		"item": "sword_bloodmoon",
		"role": "tank",
		"color": Color("#ff7684"),
		"max_hp": 210,
		"def": 10,
	},
	{
		"name": "Cung Tinh Usagi",
		"skin": "hero_usagi",
		"item": "sword_rune",
		"role": "ranger",
		"color": Color("#ffe270"),
		"max_hp": 150,
		"def": 6,
	},
	{
		"name": "Thánh Kỵ Purin",
		"skin": "hero_purin",
		"item": "staff_starlight",
		"role": "mage",
		"color": Color("#ffbe5c"),
		"max_hp": 165,
		"def": 6,
	},
	{
		"name": "Chiến Mã Kỳ Lân",
		"skin": "hero_unicorn",
		"item": "sword_bloodmoon",
		"role": "tank",
		"color": Color("#ff98e0"),
		"max_hp": 195,
		"def": 8,
	},
]

var local_player_name: String = "Bạn (P1)"
var network_mode: String = "offline" # "offline" | "host" | "client"
var network_status: String = "Offline (Chơi đơn / Tổ đội Co-op nội bộ)"
var enet_peer: ENetMultiplayerPeer = null

var peers: Dictionary = {} # peer_id: int -> PeerPlayer2D3D
var _world_parent: Node3D = null
var _sync_accum: float = 0.0
var _boss_sync_accum: float = 0.0
var _last_reported_total: int = 1


func setup(world_parent: Node3D) -> void:
	_world_parent = world_parent
	multiplayer.peer_connected.connect(_on_enet_peer_connected)
	multiplayer.peer_disconnected.connect(_on_enet_peer_disconnected)
	multiplayer.connected_to_server.connect(_on_enet_connected_to_server)
	multiplayer.connection_failed.connect(_on_enet_connection_failed)
	multiplayer.server_disconnected.connect(_on_enet_server_disconnected)


func get_total_party_count() -> int:
	return 1 + peers.size()


func get_bot_count() -> int:
	var n: int = 0
	for p in peers.values():
		var pp: PeerPlayer2D3D = p as PeerPlayer2D3D
		if is_instance_valid(pp) and pp.is_bot:
			n += 1
	return n


func get_human_peer_count() -> int:
	var n: int = 0
	for p in peers.values():
		var pp: PeerPlayer2D3D = p as PeerPlayer2D3D
		if is_instance_valid(pp) and not pp.is_bot:
			n += 1
	return n


func get_all_peers() -> Array[PeerPlayer2D3D]:
	var out: Array[PeerPlayer2D3D] = []
	var ids: Array = peers.keys()
	ids.sort()
	for k in ids:
		var pp: PeerPlayer2D3D = peers[k] as PeerPlayer2D3D
		if is_instance_valid(pp):
			out.append(pp)
	return out


func is_network_active() -> bool:
	return network_mode != "offline" and enet_peer != null


# ==============================================================================
# 1. INSTANT CO-OP RAID PARTY HUNTERS (1..6 Players Testable on Single PC!)
# ==============================================================================
func set_coop_party_size(target_total: int, spawn_origin: Vector3, vfx: VfxManager = null) -> int:
	var clamped_total: int = clampi(target_total, 1, 6)
	var human_total: int = 1 + get_human_peer_count()
	var want_bots: int = maxi(0, clamped_total - human_total)

	# Remove excess bots
	var bot_ids: Array[int] = []
	for k in peers.keys():
		var pid: int = int(k)
		var pp: PeerPlayer2D3D = peers[pid] as PeerPlayer2D3D
		if is_instance_valid(pp) and pp.is_bot:
			bot_ids.append(pid)
	bot_ids.sort()
	while bot_ids.size() > want_bots:
		var rem_id: int = bot_ids.pop_back()
		_remove_peer_node(rem_id)

	# Spawn needed bots
	while get_bot_count() < want_bots:
		add_one_coop_hunter(spawn_origin, vfx, false)

	_recompute_slot_numbers()
	_emit_party_count_if_changed()
	return get_total_party_count()


func add_one_coop_hunter(spawn_origin: Vector3, vfx: VfxManager = null, emit_change: bool = true) -> PeerPlayer2D3D:
	if get_total_party_count() >= 6 or _world_parent == null:
		return null
	var bot_idx: int = get_bot_count()
	var roster_d: Dictionary = COOP_HUNTER_ROSTER[bot_idx % COOP_HUNTER_ROSTER.size()]
	var pid: int = BOT_ID_BASE + 1
	while peers.has(pid):
		pid += 1
	var slot_n: int = get_total_party_count() + 1
	var ang: float = float(slot_n - 1) * 1.45 + 0.5
	var sp: Vector3 = spawn_origin + Vector3(cos(ang) * 2.8, 0.0, sin(ang) * 2.8)
	sp.x = clampf(sp.x, -World3DMap.WORLD_BOUND + 3.0, World3DMap.WORLD_BOUND - 3.0)
	sp.z = clampf(sp.z, -World3DMap.WORLD_BOUND + 3.0, World3DMap.WORLD_BOUND - 3.0)

	var pp := PeerPlayer2D3D.new()
	_world_parent.add_child(pp)
	pp.setup_peer(
		pid,
		slot_n,
		String(roster_d["name"]),
		String(roster_d["skin"]),
		String(roster_d["item"]),
		String(roster_d["role"]),
		roster_d["color"],
		int(roster_d["max_hp"]),
		int(roster_d["def"]),
		sp,
		true
	)
	peers[pid] = pp
	if vfx != null:
		vfx.spawn_transformation_vfx(sp, roster_d["color"], Color("#ffffff"), 1.05)
	if emit_change:
		_recompute_slot_numbers()
		_emit_party_count_if_changed()
	return pp


func remove_one_coop_hunter() -> bool:
	var bot_ids: Array[int] = []
	for k in peers.keys():
		var pid: int = int(k)
		var pp: PeerPlayer2D3D = peers[pid] as PeerPlayer2D3D
		if is_instance_valid(pp) and pp.is_bot:
			bot_ids.append(pid)
	if bot_ids.is_empty():
		return false
	bot_ids.sort()
	_remove_peer_node(bot_ids[bot_ids.size() - 1])
	_recompute_slot_numbers()
	_emit_party_count_if_changed()
	return true


# ==============================================================================
# 2. REAL GODOT 4 ENetMultiplayerPeer LAN / LOCALHOST NETWORKING
# ==============================================================================
func host_lan(port: int = DEFAULT_PORT, player_name: String = "") -> Dictionary:
	disconnect_lan()
	if player_name.strip_edges() != "":
		local_player_name = player_name.strip_edges()
	var peer := ENetMultiplayerPeer.new()
	var err: int = peer.create_server(port, MAX_LAN_CLIENTS)
	if err != OK:
		network_status = "Lỗi tạo phòng LAN cổng " + str(port) + " (mã " + str(err) + ")"
		network_status_changed.emit(network_status)
		return {"ok": false, "msg": network_status}
	enet_peer = peer
	multiplayer.multiplayer_peer = peer
	network_mode = "host"
	network_status = "Đang HOST LAN cổng :" + str(port) + " (Mở thêm cửa sổ game & bấm Vào Phòng 127.0.0.1:" + str(port) + "!)"
	network_status_changed.emit(network_status)
	return {"ok": true, "msg": network_status}


func join_lan(ip: String = "127.0.0.1", port: int = DEFAULT_PORT, player_name: String = "") -> Dictionary:
	disconnect_lan()
	if player_name.strip_edges() != "":
		local_player_name = player_name.strip_edges()
	var clean_ip: String = ip.strip_edges()
	if clean_ip == "":
		clean_ip = "127.0.0.1"
	var peer := ENetMultiplayerPeer.new()
	var err: int = peer.create_client(clean_ip, port)
	if err != OK:
		network_status = "Không kết nối được tới " + clean_ip + ":" + str(port) + " (mã " + str(err) + ")"
		network_status_changed.emit(network_status)
		return {"ok": false, "msg": network_status}
	enet_peer = peer
	multiplayer.multiplayer_peer = peer
	network_mode = "client"
	network_status = "Đang kết nối tới " + clean_ip + ":" + str(port) + "..."
	network_status_changed.emit(network_status)
	return {"ok": true, "msg": network_status}


func disconnect_lan() -> void:
	if enet_peer != null:
		enet_peer.close()
		enet_peer = null
	if multiplayer.multiplayer_peer != null:
		multiplayer.multiplayer_peer = null
	var net_ids: Array[int] = []
	for k in peers.keys():
		var pid: int = int(k)
		var pp: PeerPlayer2D3D = peers[pid] as PeerPlayer2D3D
		if is_instance_valid(pp) and not pp.is_bot:
			net_ids.append(pid)
	for nid in net_ids:
		_remove_peer_node(nid)
	network_mode = "offline"
	network_status = "Offline (Chơi đơn / Tổ đội Co-op nội bộ)"
	_recompute_slot_numbers()
	_emit_party_count_if_changed()
	network_status_changed.emit(network_status)


func _on_enet_peer_connected(id: int) -> void:
	if _world_parent == null or peers.has(id):
		return
	var slot_n: int = get_total_party_count() + 1
	var palette: Array[Color] = [Color("#5ce8ff"), Color("#ff7684"), Color("#ffe270"), Color("#68f7b0"), Color("#e08cff")]
	var pcol: Color = palette[(slot_n - 2) % palette.size()]
	var pp := PeerPlayer2D3D.new()
	_world_parent.add_child(pp)
	pp.setup_peer(
		id,
		slot_n,
		"Người Chơi #" + str(slot_n),
		"hero_hachiware",
		"sword_explorer",
		"ranger",
		pcol,
		160,
		4,
		Vector3(0.0, 0.0, 2.0),
		false
	)
	peers[id] = pp
	_recompute_slot_numbers()
	_emit_party_count_if_changed()
	network_status = ("HOST LAN · " if network_mode == "host" else "CLIENT LAN · ") + str(get_total_party_count()) + " Người Chơi trong phòng!"
	network_status_changed.emit(network_status)


func _on_enet_peer_disconnected(id: int) -> void:
	_remove_peer_node(id)
	_recompute_slot_numbers()
	_emit_party_count_if_changed()
	if is_network_active():
		network_status = ("HOST LAN · " if network_mode == "host" else "CLIENT LAN · ") + str(get_total_party_count()) + " Người Chơi trong phòng!"
		network_status_changed.emit(network_status)


func _on_enet_connected_to_server() -> void:
	network_status = "Đã vào phòng LAN thành công! (" + str(get_total_party_count()) + " Người Chơi)"
	network_status_changed.emit(network_status)


func _on_enet_connection_failed() -> void:
	disconnect_lan()
	network_status = "Kết nối LAN thất bại — Hãy chắc chắn Host đã bấm Tạo Phòng!"
	network_status_changed.emit(network_status)


func _on_enet_server_disconnected() -> void:
	disconnect_lan()
	network_status = "Chủ phòng LAN đã đóng kết nối!"
	network_status_changed.emit(network_status)


func tick_network_sync(delta: float, local_player: Player2D3D, terraprisma_count: int = 0) -> void:
	if not is_network_active() or local_player == null:
		return
	_sync_accum += delta
	if _sync_accum < 0.05:
		return
	_sync_accum = 0.0
	var yaw_val: float = local_player.visual.facing_yaw if local_player.visual != null else 0.0
	_rpc_player_state.rpc(
		local_player.pos3,
		local_player.vel3,
		yaw_val,
		local_player.anim_state,
		local_player.hero_skin,
		local_player.get_selected_item_id(),
		local_player.hp,
		local_player.max_hp,
		local_player.attack_timer > 0.0,
		local_player_name,
		local_player.aim_pitch_deg,
		terraprisma_count
	)


func tick_boss_network_sync(delta: float, boss: BossBase) -> void:
	# 15Hz Authoritative Host -> Client Boss state sync so Player 2 never sees a desynced or ghost Boss!
	if not is_network_active() or network_mode != "host":
		return
	_boss_sync_accum += delta
	if _boss_sync_accum < 0.066:
		return
	_boss_sync_accum = 0.0
	if boss != null and is_instance_valid(boss):
		var byaw: float = boss.visual.facing_yaw if boss.visual != null else 0.0
		_rpc_boss_state.rpc(
			boss.boss_id,
			boss.pos3,
			boss.air_height,
			byaw,
			boss.hp,
			boss.max_hp,
			boss.phase,
			boss.is_defeated
		)
	else:
		_rpc_boss_state.rpc("", Vector3.ZERO, 0.0, 0.0, 0, 1, 1, true)


func broadcast_combat_event(ev: Dictionary) -> void:
	if not is_network_active():
		return
	_rpc_combat_event.rpc(ev)


func broadcast_chat_message(sender_name: String, text: String, color_hex: String = "#7ceeff", is_emote: bool = false) -> void:
	if not is_network_active():
		return
	_rpc_chat_message.rpc(sender_name, text, color_hex, is_emote)


@rpc("any_peer", "unreliable_ordered")
func _rpc_player_state(
	p_pos: Vector3,
	p_vel: Vector3,
	p_yaw: float,
	p_anim: String,
	p_skin: String,
	p_item: String,
	p_hp: int,
	p_max_hp: int,
	p_attacking: bool,
	p_name: String,
	p_aim_pitch: float = 0.0,
	p_terraprisma_count: int = 0
) -> void:
	var sender_id: int = multiplayer.get_remote_sender_id()
	if sender_id <= 0 or not peers.has(sender_id):
		return
	var pp: PeerPlayer2D3D = peers[sender_id] as PeerPlayer2D3D
	if is_instance_valid(pp):
		if p_name != "":
			pp.display_name = p_name
		pp.apply_network_state(p_pos, p_vel, p_yaw, p_anim, p_skin, p_item, p_hp, p_max_hp, p_attacking, p_aim_pitch, p_terraprisma_count)


@rpc("authority", "unreliable_ordered")
func _rpc_boss_state(
	b_id: String,
	b_pos: Vector3,
	b_air: float,
	b_yaw: float,
	b_hp: int,
	b_max_hp: int,
	b_phase: int,
	b_defeated: bool
) -> void:
	if network_mode == "host":
		return
	remote_boss_state_received.emit({
		"boss_id": b_id,
		"pos": b_pos,
		"air_height": b_air,
		"yaw": b_yaw,
		"hp": b_hp,
		"max_hp": b_max_hp,
		"phase": b_phase,
		"is_defeated": b_defeated,
	})


@rpc("any_peer", "reliable")
func _rpc_combat_event(ev: Dictionary) -> void:
	var sender_id: int = multiplayer.get_remote_sender_id()
	if sender_id <= 0:
		return
	var out_ev: Dictionary = ev.duplicate(true)
	out_ev["sender_id"] = sender_id
	remote_combat_event_received.emit(out_ev)


@rpc("any_peer", "reliable")
func _rpc_chat_message(sender_name: String, text: String, color_hex: String, is_emote: bool) -> void:
	var sender_id: int = multiplayer.get_remote_sender_id()
	if sender_id <= 0:
		return
	var clean_name: String = sender_name.strip_edges()
	if clean_name == "":
		if peers.has(sender_id) and is_instance_valid(peers[sender_id]):
			clean_name = (peers[sender_id] as PeerPlayer2D3D).display_name
		else:
			clean_name = "Người chơi #%d" % sender_id
	var clean_txt: String = text.strip_edges().substr(0, 220)
	if clean_txt == "":
		return
	remote_chat_message_received.emit(clean_name, clean_txt, color_hex if color_hex != "" else "#7ceeff", is_emote)


func _remove_peer_node(pid: int) -> void:
	if not peers.has(pid):
		return
	var pp: PeerPlayer2D3D = peers[pid] as PeerPlayer2D3D
	peers.erase(pid)
	if is_instance_valid(pp):
		pp.queue_free()


func _recompute_slot_numbers() -> void:
	var ordered: Array[PeerPlayer2D3D] = get_all_peers()
	for i in range(ordered.size()):
		ordered[i].slot_number = i + 2
		ordered[i]._refresh_nameplate()


func _emit_party_count_if_changed() -> void:
	var tot: int = get_total_party_count()
	if tot != _last_reported_total:
		_last_reported_total = tot
		party_count_changed.emit(tot)
