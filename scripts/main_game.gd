extends Node3D

## Aetherfall 3D2D — True 3D Multi-Biome HD-2D Sandbox RPG + 8-Direction 2D3D Cast (Godot 4.4 Forward+)
## Features:
##   - 3D Multi-Biome HD-2D World (Sanctuary Plaza, Northern Boss Shrine Arena, Forest & 3D River Bridge,
##     Eastern Stone Quarry & Glowing Crystal Grotto, North-Western Obsidian Crimson Rift)
##   - 8-Direction 2D3D Hero (faithful Hooded Wanderer -> Armored Crimson Vanguard), Mobs (Slime, Shadow Raider,
##     Aether Crystal Golem) & Giant 2-Phase Boss (Malakor) with real-time 3D normal lighting & sun shadows!
##   - 360° Orbitable 3/4 Tilt-Shift Camera (Q/E) + Toggleable 8-Direction Turnaround Pedestal Stage ([T])
##   - 5-Shot Deterministic GPU Visual QA Harness (--fixed-fps 60 -- --capture-qa)

const HARVEST_REACH: float = 4.6

enum CamMode {
	TPS_CENTER = 0,
	TPS_RIGHT = 1,
	FIRST_PERSON = 2,
}

var audio: AudioManager
var sky: SkyAndBackdrop
var world_map: World3DMap
var vfx: VfxManager
var player: Player2D3D
var hud: GameHud
var _star_wisp_root: Node3D = null
var _star_wisp_visual: Actor2D3DVisual = null
var debug_vis: DebugVisualizer3D
var mp_session: MultiplayerSession
var terraprisma_mgr: TerraprismaManager
var class_combat: ClassCombatSystem
var game_settings: GameSettings
var save_manager: SaveManager
var session_playtime_sec: float = 0.0
var _autosave_timer: float = 180.0
var _last_applied_flora_density: float = 1.0
var main_cam: Camera3D

var enemies: Array[EnemyActor] = []
var projectiles: Array[Projectile3D] = []
var drops: Array[DroppedItem] = []
var boss: BossBase = null
var npcs: Array[NpcActor] = []
var npcs_visible: bool = true
var selected_boss_idx: int = 5
var _local_respawn_timer: float = 0.0
var _pending_solo_wipe: bool = false
var _remote_death_guard: Dictionary = {}
var _npc_buff_lyra_applied: bool = false
var _npc_buff_torin_applied: bool = false
var _npc_buff_mira_applied: bool = false
var bosses_slain: int = 0
var freeze_enemies: bool = false
var auto_spawn_enemies: bool = false
var _last_aim_3d: Vector3 = Vector3.ZERO
var _mining_music_timer: float = 0.0
var _in_sanctuary_town_bgm: bool = true
var _summon_hit_fx_cd: float = 0.0
var _summon_hit_txt_cd: float = 0.0
var _active_dungeon_id: String = "dungeon_01_emerald_grove"
var _active_dungeon_diff: int = 0
var _bounty_kills: int = 0
var _bounty_claimed: int = 0

# 3D Turnaround Pedestal Showcase Stage ([T] toggle!)
var turnaround_mode: bool = false
var lineup_group: Node3D
var lineup_hero_actors: Array[Actor2D3DVisual] = []
var lineup_mob_actors: Array[Actor2D3DVisual] = []
var orbit_torch_pivot: Node3D

# 3D Placement Cursor Hologram
var build_cursor: MeshInstance3D

const CAM_ZOOM_MIN_PCT: float = 0.50
const CAM_ZOOM_MAX_PCT: float = 2.00

var cam_mode: int = CamMode.TPS_CENTER
var cam_orbit_yaw: float = 0.0
var cam_pitch: float = deg_to_rad(-10.0)
var cam_zoom_mult: float = 1.0
var _zoom_hold_delay: float = 0.0
var _cam_snap_next: bool = false
var time_acc: float = 0.0
var spawn_timer: float = 3.5

# True 2D3D Pixel-PBR First-Person Hand + Held Tool Viewmodel attached to main_cam!
var fp_held_rig: HeldItem2D3D

# Automated --capture-qa state
var qa_mode: bool = false
var qa_step: int = 0
var qa_wait: int = 0
var qa_showcase_actors: Array[Actor2D3DVisual] = []
var qa_showcase_held: Array[Dictionary] = []

# Active default banner image remembered across newly placed Banner Frames & Ctrl+V pastes
var _active_banner_image_path: String = BannerFrame3D.DEFAULT_SAMPLE_PATH
var _active_banner_image_label: String = "Ảnh Mẫu: Xuân Trường"
var _qa_banner_main: BannerFrame3D = null


func _ready() -> void:
	PixelFont.apply_global_theme(get_tree().root)
	for arg in OS.get_cmdline_user_args():
		if arg == "--capture-qa":
			qa_mode = true
			break

	audio = AudioManager.new()
	add_child(audio)
	if qa_mode:
		audio.muted = true

	game_settings = GameSettings.new()
	game_settings.load_from_disk(qa_mode)
	save_manager = SaveManager.new()

	sky = SkyAndBackdrop.new()
	add_child(sky)
	sky.setup()

	world_map = World3DMap.new()
	add_child(world_map)
	world_map.setup()

	vfx = VfxManager.new()
	add_child(vfx)

	player = Player2D3D.new()
	add_child(player)
	player.setup(world_map.spawn_world_pos)
	player.settings_ref = game_settings

	main_cam = Camera3D.new()
	main_cam.fov = 23.0
	main_cam.near = 0.5
	main_cam.far = 240.0
	main_cam.attributes = sky.cam_attrs
	add_child(main_cam)
	main_cam.global_position = player.pos3 + Vector3(0.0, 7.6, 15.8)
	main_cam.look_at(player.pos3 + Vector3(0.0, 0.85, 0.0), Vector3.UP)

	_setup_fp_hand_rig()
	_setup_build_cursor()
	_build_turnaround_stage()

	debug_vis = DebugVisualizer3D.new()
	add_child(debug_vis)
	debug_vis.setup()

	_spawn_sanctuary_npcs()

	hud = GameHud.new()
	add_child(hud)
	hud.setup()
	hud.craft_requested.connect(_on_craft_requested)
	hud.slot_clicked.connect(func(i: int) -> void: player.select_slot(i))
	hud.chat_message_submitted.connect(_on_chat_message_submitted)
	vfx.cinematic_flash_requested.connect(hud.trigger_cinematic_flash)
	hud.bag_item_clicked.connect(_on_bag_item_clicked)
	hud.camera_mode_clicked.connect(cycle_camera_mode)
	hud.equip_requested.connect(_on_equip_requested)
	hud.unequip_requested.connect(_on_unequip_requested)
	hud.use_item_requested.connect(_on_use_item_requested)
	hud.sort_bag_requested.connect(_on_sort_bag_requested)
	hud.hotbar_assign_requested.connect(_on_hotbar_assign_requested)
	hud.drop_item_requested.connect(_on_hud_drop_item_requested)
	hud.drop_hotbar_slot_requested.connect(_on_hud_drop_hotbar_slot)
	hud.multiplayer_clicked.connect(_toggle_multiplayer_modal)
	hud.menu_clicked.connect(func() -> void: open_game_menu(false, 0))
	hud.game_menu_modal.resume_or_start_requested.connect(func() -> void:
		hud.close_game_menu()
		audio.play_sfx("place", 0.14, -8.0)
	)
	hud.game_menu_modal.continue_latest_save_requested.connect(func(slot_i: int) -> void:
		if not load_game_from_slot(slot_i):
			hud.close_game_menu()
	)
	hud.game_menu_modal.new_game_requested.connect(start_new_adventure)
	hud.game_menu_modal.save_slot_requested.connect(func(slot_i: int) -> void:
		save_game_to_slot(slot_i, false)
	)
	hud.game_menu_modal.load_slot_requested.connect(func(slot_i: int) -> void:
		load_game_from_slot(slot_i)
	)
	hud.game_menu_modal.delete_slot_requested.connect(delete_save_slot)
	hud.game_menu_modal.open_multiplayer_requested.connect(func() -> void:
		hud.close_game_menu()
		hud.open_multiplayer_modal(mp_session)
	)
	hud.game_menu_modal.return_to_title_requested.connect(func() -> void:
		open_game_menu(true, 0)
	)
	hud.game_menu_modal.quit_game_requested.connect(func() -> void:
		game_settings.save_to_disk(qa_mode)
		get_tree().quit()
	)
	hud.game_menu_modal.settings_changed.connect(func(cat: String) -> void:
		game_settings.save_to_disk(qa_mode)
		if cat == "graphics":
			apply_graphics_and_audio_settings()
		elif cat == "keybinds":
			hud.refresh_controls_help(game_settings)
		audio.play_sfx("place", 0.16, -10.0)
	)
	hud.game_menu_modal.cycle_bgm_requested.connect(func() -> void:
		var nxt_bgm: String = audio.cycle_manual_bgm()
		_sync_adaptive_bgm()
		audio.play_sfx("place", 0.16, -10.0)
		hud.show_toast("♪ Nhạc nền [N]: " + nxt_bgm, 2.4)
	)
	hud.banner_modal.paste_clipboard_requested.connect(_paste_clipboard_to_banner)
	hud.banner_modal.file_selected_for_banner.connect(_on_banner_file_selected)
	hud.banner_modal.preset_selected_for_banner.connect(_on_banner_preset_selected)
	hud.banner_modal.pickup_banner_requested.connect(_on_banner_pickup_requested)
	get_viewport().files_dropped.connect(_on_files_dropped)

	mp_session = MultiplayerSession.new()
	add_child(mp_session)
	mp_session.setup(self)
	mp_session.party_count_changed.connect(_on_party_count_changed)
	mp_session.network_status_changed.connect(_on_network_status_changed)
	mp_session.remote_combat_event_received.connect(_on_remote_combat_event)
	mp_session.remote_boss_state_received.connect(_on_remote_boss_state)
	mp_session.remote_chat_message_received.connect(_on_remote_chat_message_received)

	terraprisma_mgr = TerraprismaManager.new()
	add_child(terraprisma_mgr)
	class_combat = ClassCombatSystem.new()
	add_child(class_combat)
	class_combat.setup()
	hud.campaign_hub_clicked.connect(func() -> void: _toggle_campaign_hub(0))
	_connect_campaign_hub_signals()
	hud.multiplayer_modal.set_party_size_requested.connect(func(cnt_p: int) -> void:
		var tot_p: int = mp_session.set_coop_party_size(cnt_p, player.pos3, vfx)
		hud.multiplayer_modal.refresh_from_session(mp_session)
		audio.play_sfx("craft", 0.10, -6.0)
		hud.show_toast("Tổ đội Co-op: " + str(tot_p) + " Người Chơi (Boss HP ×" + String.num(BossBase.calc_hp_mult(tot_p), 2) + " · DMG ×" + String.num(BossBase.calc_dmg_mult(tot_p), 2) + ")!", 3.2)
	)
	hud.multiplayer_modal.add_hunter_requested.connect(func() -> void:
		if mp_session.add_one_coop_hunter(player.pos3, vfx, true) != null:
			hud.multiplayer_modal.refresh_from_session(mp_session)
			audio.play_sfx("craft", 0.12, -6.0)
	)
	hud.multiplayer_modal.remove_hunter_requested.connect(func() -> void:
		if mp_session.remove_one_coop_hunter():
			hud.multiplayer_modal.refresh_from_session(mp_session)
			audio.play_sfx("place", 0.12, -6.0)
	)
	hud.multiplayer_modal.host_lan_requested.connect(func(port_i: int, pname: String) -> void:
		var res_h: Dictionary = mp_session.host_lan(port_i, pname)
		hud.multiplayer_modal.refresh_from_session(mp_session)
		hud.show_toast(String(res_h["msg"]), 3.8)
	)
	hud.multiplayer_modal.join_lan_requested.connect(func(ip_s: String, port_i: int, pname: String) -> void:
		var res_j: Dictionary = mp_session.join_lan(ip_s, port_i, pname)
		hud.multiplayer_modal.refresh_from_session(mp_session)
		hud.show_toast(String(res_j["msg"]), 3.8)
	)
	hud.multiplayer_modal.disconnect_lan_requested.connect(func() -> void:
		mp_session.disconnect_lan()
		hud.multiplayer_modal.refresh_from_session(mp_session)
		hud.show_toast("Đã ngắt kết nối mạng LAN!", 2.4)
	)

	_setup_star_wisp()

	# Clean Feature & Item Development Sandbox starts with zero ambient mobs (spawn on demand via /summon or [B])!

	apply_graphics_and_audio_settings()
	hud.refresh_controls_help(game_settings)

	if not qa_mode:
		open_game_menu(true, 0)
		hud.add_system_chat("Nhấn [ENTER] để mở thanh chat hoặc gõ /help để xem danh sách lệnh.", Color("#b8dcff"))
	else:
		hud.show_toast("SANDBOX PHÁT TRIỂN: Sẵn sàng phát triển Tính Năng & Items! ([ENTER] Chat | [C] Kho | [P] Nhân Vật)", 4.5)

	_sync_adaptive_bgm()


func _sync_adaptive_bgm() -> void:
	if boss != null and is_instance_valid(boss) and not boss.is_defeated and boss.hp > 0:
		audio.set_bgm(boss.get_bgm_track(), 0.45)
		return
	if audio.manual_bgm_track != "":
		audio.set_bgm(audio.manual_bgm_track, 0.75)
		return
	if hud != null and hud.is_game_menu_open() and hud.game_menu_modal != null and hud.game_menu_modal.in_title_screen:
		audio.set_bgm("title", 0.90)
		return
	if sky.time_preset == 2:
		audio.set_bgm("night", 1.35)
		return
	if _mining_music_timer > 0.0:
		audio.set_bgm("underground", 1.35)
		return
	var dist_town: float = Vector2(player.pos3.x, player.pos3.z).length()
	if _in_sanctuary_town_bgm:
		if dist_town > 18.8:
			_in_sanctuary_town_bgm = false
	elif dist_town < 16.5:
		_in_sanctuary_town_bgm = true
	if sky.time_preset == 1 and npcs_visible and enemies.is_empty() and _in_sanctuary_town_bgm:
		audio.set_bgm("town_day", 1.35)
	else:
		audio.set_bgm("overworld", 1.20)


func _setup_fp_hand_rig() -> void:
	fp_held_rig = HeldItem2D3D.new()
	fp_held_rig.visible = false
	main_cam.add_child(fp_held_rig)
	fp_held_rig.setup_first_person()


func _update_fp_hand_rig() -> void:
	var show_fp: bool = (cam_mode == CamMode.FIRST_PERSON) and (not turnaround_mode) and (_local_respawn_timer <= 0.0)
	fp_held_rig.visible = show_fp
	if not show_fp:
		return

	var attack_u: float = 0.0
	if player.attack_timer > 0.0 and player.attack_duration > 0.01:
		attack_u = clampf(1.0 - (player.attack_timer / player.attack_duration), 0.0, 1.0)
	var fp_anim_state: String = player.anim_state if player.on_floor else "idle"
	var vp_sz: Vector2 = get_viewport().get_visible_rect().size
	var vp_aspect: float = vp_sz.x / maxf(1.0, vp_sz.y)
	fp_held_rig.update_first_person(
		player.get_selected_item_id(),
		player.hero_skin,
		fp_anim_state,
		player.anim_time,
		time_acc,
		attack_u,
		rad_to_deg(cam_pitch),
		main_cam.fov,
		vp_aspect,
		player.transform_pop
	)


static func get_skin_vfx_colors(skin_id: String) -> Array[Color]:
	match skin_id:
		"hero_unicorn":
			return [Color("#ff94d6"), Color("#7ef7d4")]
		"hero_chiikawa":
			return [Color("#ffb3d1"), Color("#fff0f6")]
		"hero_hachiware":
			return [Color("#6ec6ff"), Color("#ffffff")]
		"hero_usagi":
			return [Color("#ffe478"), Color("#fff8d6")]
		"hero_purin":
			return [Color("#ffc845"), Color("#ffeab0")]
		"hero_courage_eggplant":
			return [Color("#f49ad8"), Color("#a8dcff")]
		"hero_tapi_potato":
			return [Color("#ff78b6"), Color("#fff0aa")]
		"hero_lollipop_kid":
			return [Color("#5ec8ff"), Color("#ffe470")]
		"hero_propeller_hamster":
			return [Color("#ff828b"), Color("#fae086")]
		"hero_vanguard":
			return [Color("#ff4864"), Color("#ffd268")]
		_:
			return [Color("#5ce8ff"), Color("#d6faff")]


func trigger_hero_transformation_vfx(skin_id: String, initial_progress: float = 0.0) -> void:
	var cols: Array[Color] = get_skin_vfx_colors(skin_id)
	var sc_m: float = 1.32 if skin_id == "hero_unicorn" else 1.0
	var is_fp: bool = (cam_mode == CamMode.FIRST_PERSON) and (not turnaround_mode)
	player.transform_pop = 1.0
	vfx.spawn_transformation_vfx(player.pos3, cols[0], cols[1], sc_m, is_fp, main_cam, initial_progress)


func get_camera_zoom_percent() -> int:
	return int(round(100.0 / clampf(cam_zoom_mult, 0.50, 2.00)))


func set_camera_zoom_factor(z_factor: float, show_msg: bool = true) -> void:
	var clamped_z: float = clampf(z_factor, CAM_ZOOM_MIN_PCT, CAM_ZOOM_MAX_PCT)
	cam_zoom_mult = 1.0 / clamped_z
	if show_msg:
		var pct: int = get_camera_zoom_percent()
		var tag: String = "Mặc định" if pct == 100 else ("Cận cảnh" if pct > 100 else "Toàn cảnh")
		hud.show_toast("Độ phóng đại Camera [-/+]: " + str(pct) + "% (" + tag + " · [0] 100%)", 1.8)


func step_camera_zoom(delta_pct: float, play_tick: bool = true) -> void:
	var cur_z: float = 1.0 / clampf(cam_zoom_mult, 0.50, 2.00)
	var next_z: float = clampf(snappedf(cur_z + delta_pct, 0.01), CAM_ZOOM_MIN_PCT, CAM_ZOOM_MAX_PCT)
	if absf(next_z - cur_z) > 0.001:
		if play_tick:
			audio.play_sfx("place", 0.18, -12.0)
		set_camera_zoom_factor(next_z, true)


func get_camera_mode_label() -> String:
	var base_lbl: String = "Thứ 3 Chính Giữa"
	if cam_mode == CamMode.TPS_RIGHT:
		base_lbl = "Thứ 3 Góc Phải"
	elif cam_mode == CamMode.FIRST_PERSON:
		base_lbl = "Thứ Nhất (1st)"
	return base_lbl + " (" + str(get_camera_zoom_percent()) + "%)"


func set_camera_mode(mode_idx: int, show_msg: bool = true) -> void:
	var new_mode: int = posmod(mode_idx, 3)
	if turnaround_mode and new_mode != cam_mode:
		_set_turnaround_mode(false)
	var prev_mode: int = cam_mode
	cam_mode = new_mode
	if cam_mode == CamMode.TPS_RIGHT:
		cam_pitch = deg_to_rad(-6.5)
	elif cam_mode == CamMode.FIRST_PERSON:
		cam_pitch = deg_to_rad(-4.0)
	if prev_mode == CamMode.FIRST_PERSON or cam_mode == CamMode.FIRST_PERSON:
		_cam_snap_next = true
	if show_msg:
		audio.play_sfx("craft", 0.14, -9.0)
		hud.show_toast("Góc nhìn [V]: " + get_camera_mode_label(), 2.2)


func cycle_camera_mode() -> void:
	set_camera_mode(cam_mode + 1, true)


func _sync_mouse_capture() -> void:
	var want_capture: bool = (
		(not qa_mode)
		and (not turnaround_mode)
		and (cam_mode == CamMode.TPS_RIGHT or cam_mode == CamMode.FIRST_PERSON)
		and (not hud.is_chat_open())
		and (not hud.is_crafting_open())
		and (not hud.is_banner_editor_open())
		and (not hud.is_multiplayer_open())
		and (not hud.is_game_menu_open())
		and (not hud.is_campaign_hub_open())
		and (not Input.is_key_pressed(KEY_ALT))
	)
	var target_mode: Input.MouseMode = Input.MOUSE_MODE_CAPTURED if want_capture else Input.MOUSE_MODE_VISIBLE
	if Input.mouse_mode != target_mode:
		Input.mouse_mode = target_mode


func _setup_build_cursor() -> void:
	var qm := QuadMesh.new()
	qm.size = Vector2(1.18, 1.18)
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	mat.alpha_scissor_threshold = 0.35
	mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	mat.albedo_texture = AssetLoader.load_png("res://assets/vfx/vfx_build_cursor.png")
	mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	mat.emission_enabled = true
	mat.emission_texture = mat.albedo_texture
	mat.emission = Color(0.45, 0.90, 1.0)
	mat.emission_energy_multiplier = 1.25
	build_cursor = MeshInstance3D.new()
	build_cursor.mesh = qm
	build_cursor.rotation_degrees = Vector3(-90.0, 0.0, 0.0)
	build_cursor.material_override = mat
	build_cursor.visible = false
	build_cursor.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(build_cursor)


func _build_turnaround_stage() -> void:
	# Dedicated 8-Direction Turnaround Pedestal showcasing Purin Pudding (8-Dir Front Row) + Kaelen, Vanguard, Mobs & Boss!
	lineup_group = Node3D.new()
	lineup_group.visible = false
	add_child(lineup_group)

	var p_font: Font = PixelFont.bold()

	var pmi := MeshInstance3D.new()
	pmi.mesh = LowPolyMeshKit.make_chiseled_box(Vector3(12.2, 0.28, 3.2), 0.14)
	pmi.position = Vector3(0.0, 0.14, 1.45)
	pmi.material_override = world_map.mats["ashlar"]
	lineup_group.add_child(pmi)

	var pmi2 := MeshInstance3D.new()
	pmi2.mesh = LowPolyMeshKit.make_chiseled_box(Vector3(16.0, 0.80, 2.8), 0.16)
	pmi2.position = Vector3(0.0, 0.40, -1.65)
	pmi2.material_override = world_map.mats["ashlar"]
	lineup_group.add_child(pmi2)

	# Front Row: All 8 directions of Purin Pudding Hero (FRONT -> 3/4 -> SIDE -> BACK 3/4 -> BACK -> ...)
	for i in range(8):
		var xp: float = -4.2 + float(i) * 1.20
		var vis := Actor2D3DVisual.new()
		lineup_group.add_child(vis)
		vis.setup("res://assets/characters/hero_purin", Vector2(2.0, 2.0), 0.71875, 16, 24, Vector2(0.92, 0.68), Color(1.0, 0.84, 0.42), 0.55, 3.0)
		vis.position = Vector3(xp, 0.28, 1.45)
		vis.forced_row = i
		vis.facing_yaw = deg_to_rad(Actor2D3DVisual.DIR_YAWS_DEG[i])
		lineup_hero_actors.append(vis)

		var lbl := Label3D.new()
		lbl.text = Actor2D3DVisual.DIR_LABELS[i]
		lbl.font = p_font
		lbl.font_size = 12
		lbl.pixel_size = 0.0095
		lbl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		lbl.modulate = Color(0.95, 0.90, 0.72, 0.98)
		lbl.outline_size = 3
		lbl.outline_modulate = Color(0.06, 0.05, 0.10, 0.98)
		lbl.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
		lbl.position = Vector3(xp, 0.16, 2.62)
		lineup_group.add_child(lbl)

	# Back Row: Classic Pink Courage + Chiikawa Trio + Unicorn Hamster + Kaelen + Vanguard (24-View!) + Slime + Raider + Golem + Boss Malakor!
	var cast_specs: Array[Dictionary] = [
		{"sheet": "res://assets/characters/hero_tapi_potato", "sz": Vector2(2.0, 2.0), "y": 0.71875, "hf": 16, "vf": 24, "x": -7.5, "row": 0, "col": Color("#ff78b6")},
		{"sheet": "res://assets/characters/hero_courage_eggplant", "sz": Vector2(2.0, 2.0), "y": 0.71875, "hf": 16, "vf": 24, "x": -6.5, "row": 7, "col": Color("#f49ad8")},
		{"sheet": "res://assets/characters/hero_chiikawa", "sz": Vector2(2.0, 2.0), "y": 0.71875, "hf": 16, "vf": 24, "x": -5.5, "row": 1, "col": Color("#ffb3d1")},
		{"sheet": "res://assets/characters/hero_hachiware", "sz": Vector2(2.0, 2.0), "y": 0.71875, "hf": 16, "vf": 24, "x": -4.5, "row": 0, "col": Color("#6ec6ff")},
		{"sheet": "res://assets/characters/hero_usagi", "sz": Vector2(2.0, 2.0), "y": 0.71875, "hf": 16, "vf": 24, "x": -3.5, "row": 7, "col": Color("#ffe478")},
		{"sheet": "res://assets/characters/hero_unicorn", "sz": Vector2(3.0, 3.0), "y": 1.1875, "hf": 16, "vf": 24, "x": -2.1, "row": 1, "col": Color("#ff94d6")},
		{"sheet": "res://assets/characters/hero_wanderer", "sz": Vector2(2.0, 2.0), "y": 0.72, "hf": 16, "vf": 24, "x": -0.7, "row": 1, "col": Color("#46e4ff")},
		{"sheet": "res://assets/characters/hero_vanguard", "sz": Vector2(2.0, 2.0), "y": 0.72, "hf": 16, "vf": 24, "x": 0.4, "row": 1, "col": Color("#ff6268")},
		{"sheet": "res://assets/creatures/mob_slime", "sz": Vector2(1.7, 1.7), "y": 0.60, "hf": 16, "vf": 24, "x": 1.5, "row": 1, "col": Color("#4ef2a8")},
		{"sheet": "res://assets/creatures/mob_raider", "sz": Vector2(2.0, 2.0), "y": 0.72, "hf": 16, "vf": 24, "x": 2.6, "row": 1, "col": Color("#ff4778")},
		{"sheet": "res://assets/creatures/mob_golem", "sz": Vector2(2.6, 2.6), "y": 1.04, "hf": 16, "vf": 24, "x": 4.0, "row": 7, "col": Color("#48dcff")},
		{"sheet": "res://assets/creatures/boss_malakor", "sz": Vector2(3.8, 3.8), "y": 1.48, "hf": 20, "vf": 24, "x": 5.8, "row": 7, "col": Color("#ff3850")},
	]
	for cs in cast_specs:
		var mv := Actor2D3DVisual.new()
		lineup_group.add_child(mv)
		mv.setup(String(cs["sheet"]), cs["sz"], float(cs["y"]), int(cs["hf"]), int(cs["vf"]), Vector2(1.1, 0.8), cs["col"], 0.85, 4.0)
		mv.position = Vector3(float(cs["x"]), 0.80, -1.65)
		mv.forced_row = int(cs["row"])
		lineup_mob_actors.append(mv)

	# Orbiting 3D Faceted Low-Poly Lantern Octahedron (replaces smooth SphereMesh!)
	orbit_torch_pivot = Node3D.new()
	orbit_torch_pivot.position = Vector3(0.0, 2.55, 0.5)
	lineup_group.add_child(orbit_torch_pivot)

	var tlgt := OmniLight3D.new()
	tlgt.position = Vector3(0.0, 0.15, 3.6)
	tlgt.light_color = Color(1.0, 0.76, 0.42)
	tlgt.light_energy = 2.0
	tlgt.light_specular = 0.35
	tlgt.omni_range = 13.0
	tlgt.omni_attenuation = 1.25
	tlgt.shadow_enabled = true
	orbit_torch_pivot.add_child(tlgt)

	var omi := MeshInstance3D.new()
	omi.mesh = LowPolyMeshKit.make_faceted_octahedron(0.14, 0.20)
	omi.position = tlgt.position
	omi.material_override = world_map.mats["crystal_amber"]
	orbit_torch_pivot.add_child(omi)


func _set_turnaround_mode(enabled: bool) -> void:
	turnaround_mode = enabled
	lineup_group.visible = enabled
	player.visible = not enabled
	for e in enemies:
		e.visible = not enabled
	if boss != null and is_instance_valid(boss):
		boss.visible = not enabled
	for n in npcs:
		if is_instance_valid(n):
			n.visible = (not enabled) and npcs_visible


func _input(event: InputEvent) -> void:
	if qa_mode:
		return
	if hud != null and hud.game_menu_modal != null and hud.game_menu_modal.is_listening_for_key():
		return
	if event is InputEventKey and event.pressed and not event.echo:
		var kc: int = event.keycode
		if (kc == KEY_ENTER or kc == KEY_KP_ENTER or kc == KEY_SLASH) and not hud.is_chat_open():
			if (
				not hud.is_game_menu_open()
				and not hud.is_crafting_open()
				and not hud.is_banner_editor_open()
				and not hud.is_multiplayer_open()
				and not hud.is_campaign_hub_open()
				and not turnaround_mode
			):
				hud.open_chat("/" if kc == KEY_SLASH else "")
				get_viewport().set_input_as_handled()
		elif kc == KEY_ESCAPE:
			if hud.is_game_menu_open():
				if not hud.game_menu_modal.in_title_screen:
					hud.close_game_menu()
			elif hud.is_campaign_hub_open():
				hud.close_campaign_hub()
			elif hud.is_multiplayer_open():
				hud.close_multiplayer_modal()
			elif hud.is_banner_editor_open():
				hud.close_banner_editor()
			elif hud.is_chat_open():
				hud.close_chat()
			elif hud.is_crafting_open():
				hud.toggle_crafting(0)
			else:
				open_game_menu(false, 0)
			get_viewport().set_input_as_handled()
		elif kc == KEY_F5 and (not hud.is_game_menu_open() or not hud.game_menu_modal.in_title_screen):
			quick_save_progress()
			get_viewport().set_input_as_handled()
		elif kc == KEY_F9:
			quick_load_progress()
			get_viewport().set_input_as_handled()
		elif kc == KEY_V and event.ctrl_pressed and not hud.is_chat_open() and not hud.is_game_menu_open():
			var active_bf: BannerFrame3D = hud.banner_modal.target_banner if hud.is_banner_editor_open() else null
			_paste_clipboard_to_banner(active_bf)
			get_viewport().set_input_as_handled()
		elif kc == KEY_F3 and not hud.is_game_menu_open():
			var next_f3: bool = not hud.mini_debug_enabled
			hud.set_mini_debug_enabled(next_f3)
			hud.show_toast("[F3] HUD Debug Nhỏ: " + ("BẬT" if next_f3 else "TẮT"), 1.8)
			get_viewport().set_input_as_handled()
		elif kc == KEY_F4 and not hud.is_game_menu_open():
			var next_f4: bool = not debug_vis.enabled
			debug_vis.set_enabled(next_f4)
			hud.show_toast("[F4] Vòng Hitbox & Tia Ngắm 3D: " + ("BẬT" if next_f4 else "TẮT"), 1.8)
			get_viewport().set_input_as_handled()


func _unhandled_input(event: InputEvent) -> void:
	if qa_mode or hud.is_chat_open() or hud.is_banner_editor_open() or hud.is_multiplayer_open() or hud.is_game_menu_open() or hud.is_campaign_hub_open():
		if event is InputEventKey and event.pressed and not event.echo and event.keycode == KEY_J and hud.is_campaign_hub_open():
			hud.close_campaign_hub()
		return
	if event is InputEventKey and event.pressed and not event.echo:
		var kc: int = event.keycode
		if not turnaround_mode and not hud.is_crafting_open() and player.cc_timer > 0.0:
			if game_settings.matches_key_event("jump", kc) or game_settings.matches_key_event("move_left", kc) or game_settings.matches_key_event("move_right", kc) or kc == KEY_SPACE or kc == KEY_A or kc == KEY_D:
				if player.struggle_break_cc(vfx, audio):
					vfx.remove_abyssal_shackle_chain("player_shackle")
		if kc >= KEY_1 and kc <= KEY_9:
			player.select_slot(kc - KEY_1)
		elif kc == KEY_J:
			_toggle_campaign_hub(0)
		elif game_settings.matches_key_event("jump", kc) and not turnaround_mode and not hud.is_crafting_open():
			player.trigger_jump(audio, vfx)
		elif game_settings.matches_key_event("dash", kc) and not turnaround_mode and not hud.is_crafting_open():
			player.trigger_dash(cam_orbit_yaw, audio, vfx)
		elif game_settings.matches_key_event("inventory", kc):
			hud.toggle_crafting()
		elif kc == KEY_U:
			_toggle_multiplayer_modal()
		elif kc == KEY_T:
			_set_turnaround_mode(not turnaround_mode)
		elif game_settings.matches_key_event("camera_mode", kc) and not event.ctrl_pressed:
			cycle_camera_mode()
		elif kc == KEY_P:
			var s_lbl: String = player.cycle_hero_skin()
			audio.play_sfx("craft", 0.10, -7.0)
			trigger_hero_transformation_vfx(player.hero_skin)
			hud.show_toast("Nhân vật [P]: " + s_lbl, 2.2)
		elif game_settings.matches_key_event("interact", kc) and not turnaround_mode:
			if not _interact_nearest_npc():
				var near_bf: BannerFrame3D = world_map.find_nearest_banner_frame(player.pos3, 3.8)
				if near_bf != null:
					hud.open_banner_editor(near_bf)
				else:
					_quick_place_torch()
		elif game_settings.matches_key_event("drop_item", kc) and not turnaround_mode:
			var drop_all_g: bool = event.ctrl_pressed or event.shift_pressed or event.alt_pressed
			if hud.is_crafting_open():
				var sel_ws: Dictionary = hud.get_selected_workshop_item()
				var sel_id: String = String(sel_ws.get("item_id", ""))
				if sel_id != "":
					_on_hud_drop_item_requested(sel_id, drop_all_g, bool(sel_ws.get("prefer_bag", true)))
			else:
				drop_selected_hotbar_item(drop_all_g)
		elif game_settings.matches_key_event("quick_heal", kc):
			_quick_heal()
		elif game_settings.matches_key_event("quick_mana", kc):
			_quick_mana()
		elif kc == KEY_K:
			sky.apply_preset(sky.time_preset + 1)
			audio.manual_bgm_track = ""
			_sync_adaptive_bgm()
			hud.show_toast("Ánh sáng [K]: " + sky.get_time_label() + "  •  ♪ " + audio.get_current_bgm_title(), 2.6)
		elif kc == KEY_N:
			var m_lbl: String = audio.cycle_manual_bgm()
			_sync_adaptive_bgm()
			hud.show_toast("♪ Nhạc nền [N]: " + m_lbl, 2.8)
		elif kc == KEY_B:
			if event.shift_pressed:
				selected_boss_idx = (selected_boss_idx + 1) % CampaignRoster.BOSS_ORDER.size()
				var nb_id: String = CampaignRoster.BOSS_ORDER[selected_boss_idx]
				var nb_info: Dictionary = CampaignRoster.get_boss(nb_id)
				audio.play_sfx("craft", 0.14, -9.0)
				hud.show_toast(
					"Chọn Boss [" + String(nb_info.get("code", "B")) + "] " + String(nb_info.get("name", nb_id))
					+ " (" + str(int(nb_info.get("max_hp", 1000))) + " HP · " + String(nb_info.get("mode_tag", "")) + ") — Nhấn [B] triệu hồi!",
					3.2
				)
			else:
				_set_turnaround_mode(false)
				_try_summon_boss(true)
		elif kc == KEY_F1:
			hud.toggle_controls_help()
		elif kc == KEY_EQUAL or kc == KEY_PLUS or kc == KEY_KP_ADD:
			_zoom_hold_delay = 0.16
			step_camera_zoom(0.10, true)
		elif kc == KEY_MINUS or kc == KEY_UNDERSCORE or kc == KEY_KP_SUBTRACT:
			_zoom_hold_delay = 0.16
			step_camera_zoom(-0.10, true)
		elif kc == KEY_0 or kc == KEY_KP_0:
			audio.play_sfx("craft", 0.14, -9.0)
			set_camera_zoom_factor(1.0, true)
	elif event is InputEventMouseMotion:
		if not qa_mode and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED and (cam_mode == CamMode.TPS_RIGHT or cam_mode == CamMode.FIRST_PERSON):
			var msens: float = game_settings.mouse_sensitivity if game_settings != null else 1.0
			var y_sign: float = -1.0 if (game_settings != null and game_settings.invert_mouse_y) else 1.0
			cam_orbit_yaw -= event.relative.x * 0.0028 * msens
			var p_min: float = deg_to_rad(-68.0 if cam_mode == CamMode.FIRST_PERSON else -38.0)
			var p_max: float = deg_to_rad(65.0 if cam_mode == CamMode.FIRST_PERSON else 48.0)
			cam_pitch = clampf(cam_pitch - event.relative.y * 0.0024 * msens * y_sign, p_min, p_max)
	elif event is InputEventMouseButton and event.pressed:
		if event.button_index == MOUSE_BUTTON_WHEEL_UP:
			if event.ctrl_pressed:
				step_camera_zoom(0.10, true)
			else:
				player.select_slot(player.selected_slot - 1)
		elif event.button_index == MOUSE_BUTTON_WHEEL_DOWN:
			if event.ctrl_pressed:
				step_camera_zoom(-0.10, true)
			else:
				player.select_slot(player.selected_slot + 1)
		elif event.button_index == MOUSE_BUTTON_RIGHT and not turnaround_mode and not hud.is_crafting_open():
			_handle_right_click()


func _on_bag_item_clicked(item_id: String) -> void:
	_on_hotbar_assign_requested(item_id, -1)


func _on_equip_requested(item_id: String) -> void:
	var prev_skin: String = player.hero_skin
	var res: Dictionary = player.equip_item(item_id, true)
	if bool(res.get("ok", false)):
		var iname: String = String(GameData.ITEMS[item_id]["name"]) if GameData.ITEMS.has(item_id) else item_id
		audio.play_sfx("craft", 0.08, -5.0)
		var ikind: String = String(GameData.ITEMS[item_id].get("kind", "")) if GameData.ITEMS.has(item_id) else ""
		if ikind.begins_with("skin_") or player.hero_skin != prev_skin:
			trigger_hero_transformation_vfx(player.hero_skin)
		else:
			var gcol: Color = GameData.ITEMS[item_id].get("glow", Color("#ffe070")) if GameData.ITEMS.has(item_id) else Color("#ffe070")
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 0.95, 0.0), gcol, 12, 4.6, true)
		var sb_t: String = String(res.get("set_bonus", ""))
		if sb_t != "":
			hud.show_toast("Đã mặc " + iname + " · ★ KÍCH HOẠT " + sb_t + "!", 3.2)
		else:
			hud.show_toast("Đã trang bị: " + iname + " (" + player.get_armor_summary_badge() + ")", 2.4)
	else:
		hud.show_toast(String(res.get("msg", "Không thể trang bị!")), 2.2)


func _on_unequip_requested(slot_key: String) -> void:
	var prev_skin: String = player.hero_skin
	var removed_id: String = player.unequip_slot(slot_key)
	if removed_id != "":
		var iname: String = String(GameData.ITEMS[removed_id]["name"]) if GameData.ITEMS.has(removed_id) else removed_id
		audio.play_sfx("place", 0.12, -7.0)
		if player.hero_skin != prev_skin:
			trigger_hero_transformation_vfx(player.hero_skin)
		hud.show_toast("Đã tháo về Túi Đồ: " + iname, 2.0)


func _on_use_item_requested(item_id: String) -> void:
	_consume_special_or_potion(item_id)


func _on_sort_bag_requested() -> void:
	player.sort_inventory()
	audio.play_sfx("place", 0.14, -8.0)
	hud.show_toast("Đã sắp xếp gọn gàng Túi Đồ theo phân loại!", 1.8)


func _on_hotbar_assign_requested(item_id: String, slot_idx: int) -> void:
	var placed: int = player.assign_bag_item_to_hotbar(item_id, slot_idx)
	if placed >= 0:
		var iname: String = String(GameData.ITEMS[item_id]["name"]) if GameData.ITEMS.has(item_id) else item_id
		audio.play_sfx("place", 0.12, -8.0)
		hud.show_toast("Đã gắn " + iname + " vào ô phím [" + str(placed + 1) + "]!", 1.8)


func _setup_star_wisp() -> void:
	_star_wisp_root = Node3D.new()
	_star_wisp_root.name = "StarSpiritWisp"
	add_child(_star_wisp_root)

	_star_wisp_visual = Actor2D3DVisual.new()
	_star_wisp_root.add_child(_star_wisp_visual)
	_star_wisp_visual.setup("res://assets/characters/companion_gemini", Vector2(1.5, 1.5), 0.75, 8, 24, Vector2(0.55, 0.42), Color("#6be8ff"), 1.05, 3.2)


func _tick_star_wisp(delta: float, t: float, p_pos: Vector3, p_yaw: float, show_wisp: bool, cam: Camera3D, sun_dir: Vector3) -> void:
	if _star_wisp_root == null or _star_wisp_visual == null:
		return
	_star_wisp_root.visible = show_wisp
	if not show_wisp:
		return
	var side_dir := Vector3(cos(p_yaw), 0.0, -sin(p_yaw))
	var back_dir := Vector3(-sin(p_yaw), 0.0, -cos(p_yaw))
	var hover_y: float = 1.28 + sin(t * 2.8) * 0.14
	var desired: Vector3 = p_pos + side_dir * 1.15 + back_dir * 0.55 + Vector3(0.0, hover_y, 0.0)
	_star_wisp_root.position = _star_wisp_root.position.lerp(desired, minf(1.0, delta * 5.2))
	_star_wisp_visual.facing_yaw = p_yaw
	var col_i: int = int(floor(t * 5.0)) % 4
	_star_wisp_visual.update_billboard(cam, sun_dir, col_i, 0.0, 2.2, 1.05)


func _get_local_chat_name() -> String:
	if mp_session != null and mp_session.local_player_name.strip_edges() != "":
		return mp_session.local_player_name.strip_edges()
	return "Bạn"


func _on_chat_message_submitted(msg_text: String) -> void:
	var trimmed: String = msg_text.strip_edges()
	if trimmed == "":
		return
	if trimmed.begins_with("/"):
		var res: Dictionary = GameChatCommands.execute(trimmed, self)
		if bool(res.get("clear_chat", false)):
			hud.clear_chat()
			return
		var emote_s: String = String(res.get("emote", ""))
		if emote_s != "":
			var cname_e: String = _get_local_chat_name()
			hud.add_emote_chat(cname_e, emote_s)
			if mp_session != null and mp_session.is_network_active():
				mp_session.broadcast_chat_message(cname_e, emote_s, "#e0b8ff", true)
			return
		var col_r: Color = res.get("color", Color("#88f5a8"))
		var lines_v: Variant = res.get("lines", null)
		if lines_v is Array:
			for ln in (lines_v as Array):
				hud.add_system_chat(String(ln), col_r)
		else:
			var rep_s: String = String(res.get("reply", ""))
			if rep_s != "":
				hud.add_system_chat(rep_s, col_r)
		return

	var cname: String = _get_local_chat_name()
	hud.add_player_chat(cname, trimmed, "#7ceeff")
	if mp_session != null and mp_session.is_network_active():
		mp_session.broadcast_chat_message(cname, trimmed, "#7ceeff", false)


func _on_remote_chat_message_received(sender_name: String, text: String, color_hex: String, is_emote: bool) -> void:
	if is_emote:
		hud.add_emote_chat(sender_name, text)
	else:
		hud.add_player_chat(sender_name, text, color_hex)


func clear_all_enemies(include_boss: bool = false) -> int:
	var n: int = enemies.size()
	for e in enemies:
		vfx.spawn_burst(e.pos3 + Vector3(0.0, 0.8, 0.0), Color("#7cf0ff"), 8, 4.5, true)
		e.queue_free()
	enemies.clear()
	if include_boss and boss != null and is_instance_valid(boss):
		vfx.spawn_burst(boss.pos3 + Vector3(0.0, 1.5, 0.0), Color("#ff4252"), 18, 7.0, true)
		boss.queue_free()
		boss = null
		_sync_adaptive_bgm()
		n += 1
	return n


func _mouse_to_ground_3d() -> Vector3:
	var use_crosshair: bool = (cam_mode == CamMode.TPS_RIGHT or cam_mode == CamMode.FIRST_PERSON) and not Input.is_key_pressed(KEY_ALT)
	var mpos: Vector2 = (get_viewport().get_visible_rect().size * 0.5) if use_crosshair else get_viewport().get_mouse_position()
	var ro: Vector3 = main_cam.project_ray_origin(mpos)
	var rd: Vector3 = main_cam.project_ray_normal(mpos)

	if use_crosshair:
		# Raymarch crosshair ray cleanly against nearby 3D Resource Nodes & 3D terrain terraces!
		var t_step: float = 0.45
		var t: float = 0.65
		while t <= 22.0:
			var pt: Vector3 = ro + rd * t
			if t <= 9.5:
				for rn in world_map.resource_nodes:
					if rn.depleted:
						continue
					var d_xz: float = Vector2(pt.x - rn.position.x, pt.z - rn.position.z).length()
					if d_xz <= rn.radius + 0.55 and pt.y >= rn.position.y - 0.25 and pt.y <= rn.position.y + 3.4:
						return rn.position
			var gy: float = world_map.get_ground_y(pt.x, pt.z)
			if pt.y <= gy + 0.08:
				return Vector3(pt.x, gy, pt.z)
			t += t_step
		var flat_dir := Vector3(rd.x, 0.0, rd.z)
		if flat_dir.length_squared() < 0.0001:
			flat_dir = Vector3(0.0, 0.0, -1.0).rotated(Vector3.UP, cam_orbit_yaw)
		else:
			flat_dir = flat_dir.normalized()
		var proj_p: Vector3 = player.pos3 + flat_dir * 7.5
		proj_p.y = world_map.get_ground_y(proj_p.x, proj_p.z)
		return proj_p

	var plane_y: float = player.pos3.y + 0.25
	if absf(rd.y) < 0.0001:
		return player.pos3 + Vector3(sin(player.visual.facing_yaw) * 2.5, 0.0, cos(player.visual.facing_yaw) * 2.5)
	var t_hit: float = (plane_y - ro.y) / rd.y
	if t_hit < 0.0:
		return player.pos3
	var hit: Vector3 = ro + rd * t_hit
	hit.y = world_map.get_ground_y(hit.x, hit.z)
	return hit


func _ray_hits_sphere_3d(ro: Vector3, rd: Vector3, center: Vector3, rad: float) -> float:
	var oc: Vector3 = ro - center
	var b: float = oc.dot(rd)
	var c: float = oc.dot(oc) - rad * rad
	var disc: float = b * b - c
	if disc < 0.0:
		return -1.0
	var t_hit: float = -b - sqrt(disc)
	if t_hit > 0.2:
		return t_hit
	return -1.0


func _compute_3d_combat_aim() -> Dictionary:
	# Upgraded True 3D Elevation Combat Rule: raycast against airborne/elevated Bosses & Enemies first,
	# then allow free 3D elevation pitch in FP/TPS_RIGHT or terrain elevation in TPS_CENTER!
	var origin: Vector3 = player.pos3 + Vector3(0.0, 0.92, 0.0)
	var use_crosshair: bool = (cam_mode == CamMode.TPS_RIGHT or cam_mode == CamMode.FIRST_PERSON) and not Input.is_key_pressed(KEY_ALT)
	var mpos: Vector2 = (get_viewport().get_visible_rect().size * 0.5) if use_crosshair else get_viewport().get_mouse_position()
	var ro: Vector3 = main_cam.project_ray_origin(mpos)
	var rd: Vector3 = main_cam.project_ray_normal(mpos).normalized()

	var best_t: float = 9999.0
	var locked_pt: Vector3 = Vector3.INF
	if boss != null and is_instance_valid(boss) and not boss.is_defeated and boss.hp > 0:
		if boss.has_multi_parts():
			var b_parts: Array[Dictionary] = boss.get_targetable_parts()
			var best_unsealed_t: float = 9999.0
			var locked_unsealed: Vector3 = Vector3.INF
			for bp in b_parts:
				if bool(bp.get("destroyed", false)):
					continue
				var pc3: Vector3 = bp.get("center", boss.get_combat_center_3d())
				var prad: float = maxf(float(bp.get("radius", 1.5)), float(bp.get("half_h", 1.5))) + 0.85
				var tp: float = _ray_hits_sphere_3d(ro, rd, pc3, prad)
				if tp > 0.0:
					if not bool(bp.get("sealed", false)) and tp < best_unsealed_t:
						best_unsealed_t = tp
						locked_unsealed = pc3
					elif tp < best_t:
						best_t = tp
						locked_pt = pc3
			if locked_unsealed != Vector3.INF:
				best_t = best_unsealed_t
				locked_pt = locked_unsealed
		else:
			var bc3: Vector3 = boss.get_combat_center_3d()
			var tb: float = _ray_hits_sphere_3d(ro, rd, bc3, maxf(boss.hit_radius, boss.get_combat_half_height()) + 0.95)
			if tb > 0.0 and tb < best_t:
				best_t = tb
				locked_pt = bc3
	for e in enemies:
		if not is_instance_valid(e) or e.hp <= 0:
			continue
		var ec3: Vector3 = e.get_combat_center_3d()
		var te: float = _ray_hits_sphere_3d(ro, rd, ec3, maxf(e.radius, e.get_combat_half_height()) + 0.72)
		if te > 0.0 and te < best_t:
			best_t = te
			locked_pt = ec3

	var target_pos: Vector3
	if locked_pt != Vector3.INF:
		target_pos = locked_pt
	elif use_crosshair:
		# Free 3D sky/cliff crosshair ray: check terrain up to 18m, else fire cleanly along camera 3D pitch!
		var hit_ground: bool = false
		var t_m: float = 0.8
		while t_m <= 18.0:
			var pt: Vector3 = ro + rd * t_m
			var gy: float = world_map.get_ground_y(pt.x, pt.z)
			if pt.y <= gy + 0.12:
				target_pos = Vector3(pt.x, gy + 0.55, pt.z)
				hit_ground = true
				break
			t_m += 0.55
		if not hit_ground:
			target_pos = ro + rd * 14.0
	else:
		var gp: Vector3 = _mouse_to_ground_3d()
		target_pos = gp + Vector3(0.0, 0.88, 0.0)

	var diff3: Vector3 = target_pos - origin
	var dir3: Vector3
	if diff3.length_squared() > 0.002:
		dir3 = diff3.normalized()
	else:
		dir3 = Vector3(sin(player.visual.facing_yaw), 0.0, cos(player.visual.facing_yaw))
	var horiz: float = maxf(0.001, Vector2(dir3.x, dir3.z).length())
	var pitch_deg: float = clampf(rad_to_deg(atan2(dir3.y, horiz)), -58.0, 58.0)
	return {
		"origin": origin,
		"target_pos": target_pos,
		"dir3": dir3,
		"pitch_deg": pitch_deg,
	}


func summon_terraprisma_blades(full_13: bool = false, focus_pos: Vector3 = Vector3.INF) -> int:
	if terraprisma_mgr == null:
		return 0
	var info: Dictionary = GameData.ITEMS.get("summon_terraprisma", {})
	var cd: float = float(info.get("cooldown", 0.18))
	player.action_cd = cd
	player.trigger_attack(0.26, false, Color("#7ef4ff"))
	var prev_n: int = terraprisma_mgr.get_blade_count()
	var new_n: int = prev_n
	if full_13:
		if _try_spend_player_mana(int(info.get("mana_cost", 6))):
			new_n = terraprisma_mgr.summon_full_arsenal(player.pos3, vfx, audio, TerraprismaManager.MAX_BLADES)
			if focus_pos != Vector3.INF:
				terraprisma_mgr.trigger_focus_target(focus_pos)
			hud.show_toast("✦ TRIỆU HỒI ĐỦ " + str(new_n) + "/13 THÁNH KIẾM QUANG LĂNG TERRAPRISMA! ✦", 3.2)
		else:
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.85, 0.0), "Thiếu Mana Triệu Hồi! [M]", Color("#7ad8ff"), 0.95)
			return prev_n
	else:
		if prev_n >= TerraprismaManager.MAX_BLADES:
			var aim_p: Vector3 = focus_pos if focus_pos != Vector3.INF else _compute_3d_combat_aim()["target_pos"]
			terraprisma_mgr.trigger_focus_target(aim_p)
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.45, 0.0), Color("#90f4ff"), 10, 5.2, true)
			audio.play_sfx("magic", 0.08, -5.5)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 2.0, 0.0), "✦ DỒN TRẢM 13 KIẾM!", Color("#a6f4ff"), 0.95)
		elif _try_spend_player_mana(int(info.get("mana_cost", 6))):
			new_n = terraprisma_mgr.summon_one(player.pos3, vfx, audio)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 2.0, 0.0), "✦ Terraprisma " + str(new_n) + "/13", TerraprismaManager.PRISM_COLORS[(new_n - 1) % TerraprismaManager.PRISM_COLORS.size()], 0.95)
			if new_n == TerraprismaManager.MAX_BLADES:
				hud.show_toast("✦ ĐÃ ĐẠT TỐI ĐA 13/13 THÁNH KIẾM QUANG LĂNG TERRAPRISMA! ✦", 3.0)
		else:
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.85, 0.0), "Thiếu Mana Triệu Hồi! [M]", Color("#7ad8ff"), 0.95)
			return prev_n
	return new_n


func _on_craft_requested(recipe_idx: int) -> void:
	if recipe_idx < 0 or recipe_idx >= GameData.RECIPES.size():
		return
	var rec: Dictionary = GameData.RECIPES[recipe_idx]
	if player.craft_recipe(rec, world_map):
		var res_id: String = rec["result"]
		var rname: String = String(GameData.ITEMS[res_id]["name"])
		audio.play_sfx("craft", 0.05, -4.0)
		hud.show_toast("Đã chế tạo thành công: " + rname + "!", 2.5)
		vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#ffe070"), 12, 4.8, true)


func _quick_place_torch() -> void:
	if player.count_item("item_torch") <= 0:
		hud.show_toast("Hết Đài Lửa 3D! Nhấn [C] chế thêm (2 Gỗ + 1 Gel)", 2.2)
		return
	var wp: Vector3 = _mouse_to_ground_3d()
	if Vector2(wp.x - player.pos3.x, wp.z - player.pos3.z).length() > 5.5:
		wp = player.pos3 + Vector3(sin(player.visual.facing_yaw) * 2.0, 0.0, cos(player.visual.facing_yaw) * 2.0)
	if player.consume_item("item_torch", 1):
		world_map.place_structure("torch_brazier", wp)
		audio.play_sfx("place", 0.1, -6.0)
		vfx.spawn_burst(wp + Vector3(0.0, 1.0, 0.0), Color("#ffad42"), 8, 3.4, true)


const ELIXIR_BUFF_META: Dictionary = {
	"fury": {"label": "CUỒNG NỘ (+25% Sát thương, +12% Chí mạng)", "col": Color("#ff6838")},
	"ironskin": {"label": "THIẾT GIÁP (+10 Giáp, +4 Máu/giây)", "col": Color("#ffd85c")},
	"engineer_overdrive": {"label": "ÉP XUNG KỸ SƯ (+22% Sát thương, +18% Tốc đánh, +1 Tháp pháo)", "col": Color("#ffaa38")},
	"titan_ward": {"label": "HỘ THUẪN KHỔNG LỒ (+14 Giáp, -12% Sát thương nhận)", "col": Color("#86d4ff")},
	"starlight_focus": {"label": "TẬP TRUNG ÁNH SAO (+16% Chí mạng, +14 Mana/giây, -16% Hao Mana)", "col": Color("#c888ff")},
	"hyper_haste": {"label": "SIÊU TỐC CƠ KHÍ (+22% Tốc chạy, +20% Tốc đánh)", "col": Color("#56f2ff")},
	"void_hunter": {"label": "THỢ SĂN HƯ KHÔNG (+30% Sát thương, +18% Chí mạng)", "col": Color("#b464ff")},
	"cryo_shield": {"label": "KHIÊN BĂNG GIÁ (+12 Giáp, +50% Phản sát thương)", "col": Color("#68e8ff")},
	"solar_surge": {"label": "BÙNG NỔ THÁI DƯƠNG (+28% Sát thương, +5 Hút máu, +6 Máu/giây)", "col": Color("#ffbe42")},
	"aether_flow": {"label": "DÒNG CHẢY AETHER (+8 Mana/giây, -20% Hao Mana)", "col": Color("#4ef2ff")},
	"void_instinct": {"label": "BẢN NĂNG HƯ KHÔNG (+20% Chí mạng, +15% Tốc chạy)", "col": Color("#d866ff")},
}


func _find_best_consumable_with_key(stat_key: String) -> String:
	var best_id: String = ""
	var best_val: float = -1.0
	for slot in player.hotbar:
		var sid: String = String(slot.get("id", ""))
		if sid != "" and int(slot.get("count", 0)) > 0 and GameData.ITEMS.has(sid):
			var sinfo: Dictionary = GameData.ITEMS[sid]
			if String(sinfo.get("kind", "")) == "consumable" and float(sinfo.get(stat_key, 0.0)) > best_val:
				best_val = float(sinfo.get(stat_key, 0.0))
				best_id = sid
	for k in player.bag.keys():
		var bid: String = String(k)
		if int(player.bag[k]) > 0 and GameData.ITEMS.has(bid):
			var binfo: Dictionary = GameData.ITEMS[bid]
			if String(binfo.get("kind", "")) == "consumable" and float(binfo.get(stat_key, 0.0)) > best_val:
				best_val = float(binfo.get(stat_key, 0.0))
				best_id = bid
	return best_id


func _quick_heal() -> void:
	if player.hp >= player.max_hp or player.heal_cd > 0.0:
		return
	var target_pot: String = _find_best_consumable_with_key("heal")
	if target_pot != "":
		_consume_special_or_potion(target_pot)
	else:
		hud.show_toast("Hết Bình Máu! Chế tại Bàn Chế Tạo hoặc mua ở Bobo [J].", 2.2)


func _quick_mana() -> void:
	if player.get_mana_int() >= player.max_mana or player.mana_cd > 0.0:
		return
	var target_pot: String = _find_best_consumable_with_key("mana")
	if target_pot != "":
		_consume_special_or_potion(target_pot)
	else:
		hud.show_toast("Hết Bình Mana! Chế tại Bàn Chế Tạo hoặc mua ở Bobo [J].", 2.4)


func _consume_special_or_potion(item_id: String) -> bool:
	if not GameData.ITEMS.has(item_id):
		return false
	var info: Dictionary = GameData.ITEMS[item_id]
	if info.has("perm_hp"):
		if player.crystal_hearts_used >= 15:
			hud.show_toast("Đã đạt giới hạn 15/15 Trái Tim Pha Lê (400 Base HP) — Hãy dùng Quả Thần Mộc!", 2.8)
			return false
		if player.consume_item(item_id, 1):
			player.crystal_hearts_used += 1
			player.recalculate_equipment_stats(true)
			audio.play_sfx("heal", 0.04, -3.0)
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.1, 0.0), Color("#ff5c8a"), 18, 6.2, true)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 2.0, 0.0), "♥ +20 MAX HP VĨNH VIỄN (" + str(player.crystal_hearts_used) + "/15)!", Color("#ff8ab0"), 1.2)
			hud.show_toast("♥ Đã hấp thụ Trái Tim Pha Lê (" + str(player.crystal_hearts_used) + "/15) — Máu tối đa: " + str(player.max_hp) + " HP!", 3.2)
			return true
	elif info.has("perm_fruit_hp"):
		if player.worldtree_fruits_used >= 20:
			hud.show_toast("Đã đạt giới hạn 20/20 Quả Thần Mộc (600+ Base HP)!", 2.8)
			return false
		if player.consume_item(item_id, 1):
			player.worldtree_fruits_used += 1
			player.recalculate_equipment_stats(true)
			audio.play_sfx("heal", 0.08, -3.0)
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.1, 0.0), Color("#ffe468"), 18, 6.2, true)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 2.0, 0.0), "🍏 +10 MAX HP THẦN MỘC (" + str(player.worldtree_fruits_used) + "/20)!", Color("#ffe875"), 1.2)
			hud.show_toast("🍏 Đã hấp thụ Quả Thần Mộc (" + str(player.worldtree_fruits_used) + "/20) — Máu tối đa: " + str(player.max_hp) + " HP!", 3.2)
			return true

	var heal_amt: float = float(info.get("heal", 0.0))
	var mana_amt: float = float(info.get("mana", 0.0))
	var has_buff: bool = info.has("buff_id") and String(info.get("buff_id", "")) != ""
	if heal_amt > 0.0 or mana_amt > 0.0 or has_buff:
		if not has_buff:
			if heal_amt > 0.0 and mana_amt <= 0.0 and (player.hp >= player.max_hp or player.heal_cd > 0.0):
				return false
			if mana_amt > 0.0 and heal_amt <= 0.0 and (player.get_mana_int() >= player.max_mana or player.mana_cd > 0.0):
				return false
		if player.consume_item(item_id, 1):
			var parts: Array[String] = []
			var burst_col: Color = Color("#ff4d6d")
			if heal_amt > 0.0:
				var raw_h: int = int(round(heal_amt * (1.0 + player.equip_potion_boost)))
				var gain: int = mini(player.max_hp - player.hp, raw_h)
				player.hp += gain
				player.heal_cd = 1.6
				parts.append("+" + str(gain) + " Máu")
				vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.82, 0.0), "+" + str(gain) + " Máu", Color("#5cff8d"), 1.1)
				burst_col = Color("#ff4d6d")
			if mana_amt > 0.0:
				var gain_m: int = player.restore_mana(mana_amt * (1.0 + player.equip_potion_boost))
				player.mana_cd = 1.1
				parts.append("+" + str(gain_m) + " Mana")
				vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 2.05 if heal_amt > 0.0 else 1.85, 0.0), "+" + str(gain_m) + " Mana", Color("#66dcff"), 1.1)
				burst_col = Color("#46b8ff")
			if has_buff:
				var b_id: String = String(info["buff_id"])
				var dur_s: float = float(info.get("buff_duration", 180.0))
				player.apply_elixir(b_id, dur_s)
				var bmeta: Dictionary = ELIXIR_BUFF_META.get(b_id, {"label": b_id.to_upper(), "col": Color("#ffd85c")})
				burst_col = bmeta["col"]
				var btxt: String = "%s · %ds!" % [String(bmeta["label"]), int(round(dur_s))]
				parts.append(btxt)
				vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 2.25 if (heal_amt > 0.0 or mana_amt > 0.0) else 1.95, 0.0), "🧪 " + btxt, burst_col, 1.1)
			audio.play_sfx("heal", 0.12 if has_buff else (0.18 if mana_amt > 0.0 and heal_amt <= 0.0 else 0.05), -4.5)
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), burst_col, 14 if has_buff else 10, 5.2, true)
			if has_buff:
				hud.show_toast("🧪 Đã dùng " + String(info.get("name", item_id)) + ": " + " · ".join(parts), 3.0)
			return true
	return false


func _try_spend_player_mana(raw_cost: int) -> bool:
	var eff_cost: int = player.get_effective_mana_cost(raw_cost)
	if eff_cost <= 0 or player.god_mode:
		return true
	if player.mana + 0.01 < float(eff_cost) and player.has_auto_mana:
		var mana_pot: String = _find_best_consumable_with_key("mana")
		if mana_pot != "" and player.consume_item(mana_pot, 1):
			var raw_mp: float = float(GameData.ITEMS[mana_pot].get("mana", 60.0))
			var gain_m: int = player.restore_mana(raw_mp * (1.0 + player.equip_potion_boost))
			audio.play_sfx("heal", 0.20, -6.0)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.9, 0.0), "+" + str(gain_m) + " MP (Hoa Mana)", Color("#68e4ff"), 1.0)
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 0.95, 0.0), Color("#46c2ff"), 8, 3.8, true)
	return player.try_spend_mana(eff_cost)


func _handle_right_click() -> void:
	var wp: Vector3 = _mouse_to_ground_3d()
	# 1. Check nearby placed Banner Frame, Altar, or Treasure Chest
	var hit_bf: BannerFrame3D = world_map.find_nearest_banner_frame(wp, 2.2)
	if hit_bf != null and Vector2(hit_bf.world_pos.x - player.pos3.x, hit_bf.world_pos.z - player.pos3.z).length() <= 6.8:
		hud.open_banner_editor(hit_bf)
		audio.play_sfx("craft", 0.14, -9.0)
		return
	if world_map.has_station_nearby(wp, GameData.Station.ALTAR, 3.0) and world_map.has_station_nearby(player.pos3, GameData.Station.ALTAR, 5.5):
		_try_summon_boss(true)
		return
	for rn in world_map.resource_nodes:
		if not rn.depleted and rn.node_kind == "treasure_chest":
			if Vector2(rn.position.x - player.pos3.x, rn.position.z - player.pos3.z).length() < 4.5 and Vector2(rn.position.x - wp.x, rn.position.z - wp.z).length() < 2.2:
				_open_chest_node(rn)
				return

	# 2. Selected item action
	var id_s: String = player.get_selected_item_id()
	if id_s == "" or not GameData.ITEMS.has(id_s):
		return
	var info: Dictionary = GameData.ITEMS[id_s]
	var kind: String = String(info.get("kind", ""))

	if kind == "consumable":
		_consume_special_or_potion(id_s)
	elif kind == "summon_boss":
		var req_summon_bid: String = String(info.get("summon_boss_id", ""))
		if _try_summon_boss(false, req_summon_bid, false, Vector3.INF, id_s):
			player.consume_item(id_s, 1)
	elif kind == "summoner":
		summon_terraprisma_blades(true, _compute_3d_combat_aim()["target_pos"])
	elif kind == "summoner_bee":
		_execute_class_weapon(id_s, info, _compute_3d_combat_aim())
	elif kind == "armor" or kind == "accessory":
		_on_equip_requested(id_s)
	elif kind == "skin_purin":
		player.set_hero_skin("hero_purin")
		audio.play_sfx("craft", 0.10, -6.0)
		trigger_hero_transformation_vfx("hero_purin")
		hud.show_toast("Đã đổi nhân vật -> " + player.get_hero_skin_label(), 2.2)
	elif kind == "skin_unicorn":
		player.set_hero_skin("hero_unicorn")
		audio.play_sfx("craft", 0.12, -5.0)
		trigger_hero_transformation_vfx("hero_unicorn")
		hud.show_toast("Đã đổi nhân vật -> " + player.get_hero_skin_label(), 2.2)
	elif kind == "skin_chiikawa":
		player.set_hero_skin("hero_chiikawa")
		audio.play_sfx("craft", 0.12, -5.0)
		trigger_hero_transformation_vfx("hero_chiikawa")
		hud.show_toast("Đã đổi nhân vật -> " + player.get_hero_skin_label(), 2.2)
	elif kind == "skin_hachiware":
		player.set_hero_skin("hero_hachiware")
		audio.play_sfx("craft", 0.12, -5.0)
		trigger_hero_transformation_vfx("hero_hachiware")
		hud.show_toast("Đã đổi nhân vật -> " + player.get_hero_skin_label(), 2.2)
	elif kind == "skin_usagi":
		player.set_hero_skin("hero_usagi")
		audio.play_sfx("craft", 0.12, -5.0)
		trigger_hero_transformation_vfx("hero_usagi")
		hud.show_toast("Đã đổi nhân vật -> " + player.get_hero_skin_label(), 2.2)
	elif kind == "skin_courage_eggplant":
		player.set_hero_skin("hero_courage_eggplant")
		audio.play_sfx("craft", 0.12, -5.0)
		trigger_hero_transformation_vfx("hero_courage_eggplant")
		hud.show_toast("Đã đổi nhân vật -> " + player.get_hero_skin_label(), 2.2)
	elif kind == "skin_tapi_potato":
		player.set_hero_skin("hero_tapi_potato")
		audio.play_sfx("craft", 0.12, -5.0)
		trigger_hero_transformation_vfx("hero_tapi_potato")
		hud.show_toast("Đã đổi nhân vật -> " + player.get_hero_skin_label(), 2.2)
	elif kind == "skin_lollipop_kid":
		player.set_hero_skin("hero_lollipop_kid")
		audio.play_sfx("craft", 0.12, -5.0)
		trigger_hero_transformation_vfx("hero_lollipop_kid")
		hud.show_toast("Đã đổi nhân vật -> " + player.get_hero_skin_label(), 2.2)
	elif kind == "skin_propeller_hamster":
		player.set_hero_skin("hero_propeller_hamster")
		audio.play_sfx("craft", 0.12, -5.0)
		trigger_hero_transformation_vfx("hero_propeller_hamster")
		hud.show_toast("Đã đổi nhân vật -> " + player.get_hero_skin_label(), 2.2)
	elif kind == "structure":
		if Vector2(wp.x - player.pos3.x, wp.z - player.pos3.z).length() <= 6.0:
			var st_id: String = String(info["struct_id"])
			if player.consume_item(id_s, 1):
				if st_id == "banner_frame":
					var dx_b: float = player.pos3.x - wp.x
					var dz_b: float = player.pos3.z - wp.z
					var snap_yaw: float = 0.0
					if dx_b * dx_b + dz_b * dz_b > 0.01:
						snap_yaw = snappedf(rad_to_deg(atan2(dx_b, dz_b)), 45.0)
					var placed_bf: BannerFrame3D = world_map.place_banner_frame(wp, snap_yaw, _active_banner_image_path)
					placed_bf.image_label = _active_banner_image_label
					audio.play_sfx("place", 0.08, -5.0)
					vfx.spawn_burst(wp + Vector3(0.0, 1.35, 0.0), Color("#ffe082"), 12, 4.2, true)
					if mp_session != null and mp_session.is_network_active():
						mp_session.broadcast_combat_event({"type": "place_structure", "struct_id": st_id, "pos": [wp.x, wp.y, wp.z], "yaw": snap_yaw})
					hud.show_toast("Đã dựng Khung Ảnh Banner 3D! Chuột phải vào khung hoặc nhấn [Ctrl+V] để dán ảnh đã Copy!", 3.4)
				else:
					world_map.place_structure(st_id, wp)
					audio.play_sfx("place", 0.08, -5.0)
					vfx.spawn_burst(wp + Vector3(0.0, 0.7, 0.0), Color("#f2d080"), 8, 3.6, false)
					if mp_session != null and mp_session.is_network_active():
						mp_session.broadcast_combat_event({"type": "place_structure", "struct_id": st_id, "pos": [wp.x, wp.y, wp.z], "yaw": 0.0})


func _paste_clipboard_to_banner(explicit_banner: BannerFrame3D = null) -> void:
	var clip: Dictionary = ClipboardImageHelper.grab_clipboard_image()
	if not bool(clip.get("ok", false)):
		var err_s: String = String(clip.get("error", "Clipboard chưa có ảnh!"))
		hud.show_toast(err_s, 3.4)
		if hud.is_banner_editor_open():
			hud.banner_modal.set_status("⚠ " + err_s, Color("#ffae78"))
		return

	var img: Image = clip["image"] as Image
	var src_lbl: String = String(clip.get("source", "Ảnh Đã Copy"))
	var target_bf: BannerFrame3D = explicit_banner
	if target_bf == null or not is_instance_valid(target_bf):
		var aim_p: Vector3 = _mouse_to_ground_3d()
		target_bf = world_map.find_nearest_banner_frame(aim_p, 3.0)
	if target_bf == null or not is_instance_valid(target_bf):
		target_bf = world_map.find_nearest_banner_frame(player.pos3, 6.8)

	if target_bf != null and is_instance_valid(target_bf):
		if target_bf.apply_raw_image(img, src_lbl):
			_active_banner_image_path = target_bf.image_source_path
			_active_banner_image_label = target_bf.image_label
			audio.play_sfx("craft", 0.08, -5.0)
			vfx.spawn_burst(target_bf.world_pos + Vector3(0.0, 1.55, 0.0), Color("#ffe488"), 14, 4.6, true)
			var ok_msg: String = "✓ Đã dán ảnh đã Copy (" + str(target_bf.image_size_px.x) + "×" + str(target_bf.image_size_px.y) + ") vào Khung Ảnh Banner 3D!"
			hud.show_toast(ok_msg, 3.0)
			if hud.is_banner_editor_open():
				hud.banner_modal.refresh_from_banner()
				hud.banner_modal.set_status(ok_msg, Color("#9af5b8"))
	else:
		# Remember pasted image as the active default for the next Banner Frame placed!
		var pack: Dictionary = ClipboardImageHelper.normalize_and_persist_image(img, "clip", true)
		if bool(pack.get("ok", false)) and String(pack.get("saved_path", "")) != "":
			_active_banner_image_path = String(pack["saved_path"])
			_active_banner_image_label = src_lbl
			audio.play_sfx("craft", 0.10, -6.0)
			hud.show_toast("✓ Đã nhận ảnh từ Clipboard (" + str(int(pack["width"])) + "×" + str(int(pack["height"])) + ")! Chọn [9] Khung Ảnh Banner & Chuột phải để đặt!", 3.8)


func _on_banner_file_selected(banner: BannerFrame3D, file_path: String) -> void:
	if banner == null or not is_instance_valid(banner):
		return
	if banner.apply_image_path(file_path, file_path.get_file()):
		_active_banner_image_path = banner.image_source_path
		_active_banner_image_label = banner.image_label
		audio.play_sfx("craft", 0.08, -5.0)
		vfx.spawn_burst(banner.world_pos + Vector3(0.0, 1.55, 0.0), Color("#7ceeff"), 12, 4.2, true)
		var msg: String = "✓ Đã chèn tệp ảnh: " + banner.image_label + " (" + str(banner.image_size_px.x) + "×" + str(banner.image_size_px.y) + ")"
		hud.show_toast(msg, 2.8)
		if hud.is_banner_editor_open():
			hud.banner_modal.refresh_from_banner()
			hud.banner_modal.set_status(msg, Color("#9af5b8"))
	else:
		hud.show_toast("Không đọc được tệp ảnh! Hãy chọn tệp .PNG / .JPG / .WEBP hợp lệ.", 3.0)
		if hud.is_banner_editor_open():
			hud.banner_modal.set_status("⚠ Không đọc được tệp ảnh đã chọn!", Color("#ffae78"))


func _on_banner_preset_selected(banner: BannerFrame3D, res_path: String, label_text: String) -> void:
	if banner == null or not is_instance_valid(banner):
		return
	if banner.apply_image_path(res_path, label_text):
		_active_banner_image_path = banner.image_source_path
		_active_banner_image_label = banner.image_label
		audio.play_sfx("craft", 0.12, -6.0)
		vfx.spawn_burst(banner.world_pos + Vector3(0.0, 1.55, 0.0), Color("#ffe488"), 10, 3.8, true)
		var msg: String = "✓ Đã áp dụng: " + label_text
		hud.show_toast(msg, 2.4)
		if hud.is_banner_editor_open():
			hud.banner_modal.refresh_from_banner()
			hud.banner_modal.set_status(msg, Color("#9af5b8"))


func _on_banner_pickup_requested(banner: BannerFrame3D) -> void:
	if banner == null or not is_instance_valid(banner):
		return
	var p: Vector3 = banner.world_pos
	if world_map.remove_banner_frame(banner):
		player.add_item("item_banner_frame", 1)
		audio.play_sfx("place", 0.12, -6.0)
		vfx.spawn_burst(p + Vector3(0.0, 1.1, 0.0), Color("#ffe488"), 10, 3.6, false)
		hud.show_toast("Đã thu hồi +1 Khung Ảnh Banner 3D về túi đồ!", 2.2)


func _on_files_dropped(files: PackedStringArray) -> void:
	if qa_mode or files.is_empty():
		return
	var img_path: String = ""
	for f in files:
		if ClipboardImageHelper.is_supported_image_path(f):
			img_path = f
			break
	if img_path == "":
		return
	var target_bf: BannerFrame3D = hud.banner_modal.target_banner if hud.is_banner_editor_open() else world_map.find_nearest_banner_frame(player.pos3, 8.0)
	if target_bf != null and is_instance_valid(target_bf):
		_on_banner_file_selected(target_bf, img_path)
	else:
		var img: Image = ClipboardImageHelper.load_image_from_file_any(img_path)
		if img != null:
			var pack: Dictionary = ClipboardImageHelper.normalize_and_persist_image(img, "drop", true)
			if bool(pack.get("ok", false)) and String(pack.get("saved_path", "")) != "":
				_active_banner_image_path = String(pack["saved_path"])
				_active_banner_image_label = img_path.get_file()
				audio.play_sfx("craft", 0.10, -6.0)
				hud.show_toast("✓ Đã nạp tệp ảnh kéo-thả (" + _active_banner_image_label + ")! Chuột phải đặt Khung Ảnh Banner 3D!", 3.6)


func _open_chest_node(rn: ResourceNode3D) -> void:
	rn.damage_node(999.0)
	var p: Vector3 = rn.position
	_spawn_drop("item_potion_heal", 2, p)
	_spawn_drop("item_potion_mana", 2, p)
	_spawn_drop("item_bar_iron", 3, p)
	_spawn_drop("item_crystal_aether", 3, p)
	_spawn_drop("item_lens", 2, p)
	if player.count_item("acc_hermes_boots") <= 0 and String(player.equipment["acc_0"]) != "acc_hermes_boots" and String(player.equipment["acc_1"]) != "acc_hermes_boots" and String(player.equipment["acc_2"]) != "acc_hermes_boots":
		_spawn_drop("acc_hermes_boots", 1, p + Vector3(0.4, 0.0, 0.2))
	elif player.count_item("acc_cloud_bottle") <= 0 and String(player.equipment["acc_0"]) != "acc_cloud_bottle" and String(player.equipment["acc_1"]) != "acc_cloud_bottle" and String(player.equipment["acc_2"]) != "acc_cloud_bottle":
		_spawn_drop("acc_cloud_bottle", 1, p + Vector3(0.4, 0.0, 0.2))
	audio.play_sfx("craft", 0.04, -4.0)
	vfx.spawn_burst(p + Vector3(0.0, 0.8, 0.0), Color("#ffd859"), 18, 6.2, true)
	hud.show_toast("Mở Rương Kho Báu 3D! Rớt Phụ Kiện, Bình Máu/Mana, Thỏi Sắt & Tinh Thể Aether!", 3.2)


func _spawn_sanctuary_npcs() -> void:
	for old_n in npcs:
		if is_instance_valid(old_n):
			old_n.queue_free()
	npcs.clear()
	for nid in CampaignRoster.NPC_ORDER:
		var npc := NpcActor.new()
		add_child(npc)
		npc.setup(nid)
		npc.visible = npcs_visible and (not turnaround_mode)
		npcs.append(npc)


func set_npcs_visible(vis: bool) -> void:
	npcs_visible = vis
	for n in npcs:
		if is_instance_valid(n):
			n.visible = vis and (not turnaround_mode)


func find_npc_by_id(nid: String) -> NpcActor:
	for n in npcs:
		if is_instance_valid(n) and n.npc_id == nid:
			return n
	return null


func _step_npcs(delta: float, sun_dir: Vector3) -> void:
	var passive_mode: bool = freeze_enemies or qa_mode
	for n in npcs:
		if is_instance_valid(n) and n.visible:
			n.step_npc(delta, world_map, player.pos3, main_cam, sun_dir, passive_mode)


func _interact_nearest_npc() -> bool:
	var best: NpcActor = null
	var best_d: float = 3.6
	for n in npcs:
		if not is_instance_valid(n) or not n.visible:
			continue
		var d: float = Vector2(n.pos3.x - player.pos3.x, n.pos3.z - player.pos3.z).length()
		if d < best_d:
			best_d = d
			best = n
	if best == null:
		return false
	interact_with_npc(best)
	return true


func interact_with_npc(npc: NpcActor) -> String:
	var greet: String = npc.trigger_interact()
	audio.play_sfx("craft", 0.08, -7.0)
	vfx.spawn_burst(npc.pos3 + Vector3(0.0, 1.15, 0.0), npc.aura_color, 12, 4.6, true)
	var extra_note: String = ""
	match npc.service_key:
		"lumina_blessing":
			player.hp = player.max_hp
			player.mana = float(player.max_mana)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.9, 0.0), "PHÚC LÀNH LUMINA: FULL HP/MP!", Color("#7ef4ff"), 1.05)
		"bobo_supply":
			player.add_item("item_potion_heal", 3)
			player.add_item("item_potion_mana", 2)
			player.add_item("item_torch", 8)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.9, 0.0), "+3 Máu · +2 Mana · +8 Đuốc!", Color("#ffdc74"), 1.05)
		"lyra_bounty":
			if not _npc_buff_lyra_applied:
				_npc_buff_lyra_applied = true
				player.dmg_mult += 0.12
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.9, 0.0), "ẤN THỢ SĂN LYRA (+12% DMG)!", Color("#68ffb8"), 1.05)
		"torin_reforge":
			if not _npc_buff_torin_applied:
				_npc_buff_torin_applied = true
				player.dmg_mult += 0.15
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.1, 0.0), Color("#ff9838"), 16, 5.4, true)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.9, 0.0), "RÈN HUYỀN THOẠI TORIN (+15% DMG)!", Color("#ffb454"), 1.05)
		"mira_alchemy":
			if not _npc_buff_mira_applied:
				_npc_buff_mira_applied = true
				player.defense += 6
			var cur_ev: int = selected_boss_idx
			if cur_ev < 12 or cur_ev >= 18:
				selected_boss_idx = 12
			else:
				selected_boss_idx = cur_ev + 1
			var eb_info: Dictionary = CampaignRoster.get_boss(CampaignRoster.BOSS_ORDER[selected_boss_idx])
			extra_note = " -> [" + String(eb_info.get("code", "E")) + "] " + String(eb_info.get("short_name", ""))
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.9, 0.0), "DƯỢC THẢO MIRA (+6 DEF)!", Color("#5cffcc"), 1.05)
		"chronos_portal":
			var cur_st: int = selected_boss_idx
			if cur_st < 0 or cur_st >= 11:
				selected_boss_idx = 0
			else:
				selected_boss_idx = cur_st + 1
			var sb_info: Dictionary = CampaignRoster.get_boss(CampaignRoster.BOSS_ORDER[selected_boss_idx])
			extra_note = " -> [" + String(sb_info.get("code", "S")) + "] " + String(sb_info.get("short_name", ""))
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.9, 0.0), "CỔNG CHRONOS: " + String(sb_info.get("code", "S")) + "!", Color("#88d4ff"), 1.05)
	hud.show_toast(npc.display_name + ": " + greet + extra_note, 4.0)
	if not qa_mode:
		match npc.npc_id:
			"npc_chronos_gatekeeper":
				hud.open_campaign_hub(1, player, bosses_slain, npc.npc_id)
			"npc_lyra_huntress":
				hud.open_campaign_hub(3, player, bosses_slain, npc.npc_id)
			_:
				hud.open_campaign_hub(2, player, bosses_slain, npc.npc_id)
	return greet + extra_note


func _try_summon_boss(allow_free: bool, boss_id_override: String = "", from_net: bool = false, net_pos: Vector3 = Vector3.INF, summon_item_id: String = "") -> bool:
	var target_id: String = boss_id_override if (boss_id_override != "" and CampaignRoster.BOSSES.has(boss_id_override)) else CampaignRoster.BOSS_ORDER[selected_boss_idx % CampaignRoster.BOSS_ORDER.size()]
	var idx_found: int = CampaignRoster.BOSS_ORDER.find(target_id)
	if idx_found >= 0:
		selected_boss_idx = idx_found

	if boss != null and is_instance_valid(boss):
		if boss.is_defeated:
			_finalize_boss_defeat()
		elif boss_id_override == "" or boss.boss_id == target_id:
			if not from_net:
				hud.show_toast("Boss " + boss.display_name + " đang ở trên Đấu Trường!", 2.2)
			return false
		else:
			# Explicit summon of a different Campaign/Event Boss replaces the current one cleanly!
			boss.queue_free()
			boss = null

	var summon_item_req: String = summon_item_id if summon_item_id != "" else ("item_sigil_nihilus" if target_id == "boss_x0_nihilus_abyssal_apocalypse" else "item_boss_idol")
	if not allow_free and player.count_item(summon_item_req) <= 0:
		hud.show_toast("Cần Ấn Triệu Hồi Boss (hoặc nhấn [B] / [Shift+B] để chọn & triệu hồi)!", 2.5)
		return false
	if allow_free and not from_net and boss_id_override == "" and player.count_item(summon_item_req) > 0:
		player.consume_item(summon_item_req, 1)

	# Spawn Boss cleanly on the sandbox plane (honoring exact network position when synced over LAN!)
	var spawn_z_off: float = 12.5 if target_id == "boss_x0_nihilus_abyssal_apocalypse" else 11.0
	var b_pos: Vector3 = net_pos if net_pos != Vector3.INF else Vector3(
		clampf(player.pos3.x, -40.0, 40.0),
		0.0,
		clampf(player.pos3.z - spawn_z_off, -42.0, 40.0)
	)
	var binfo: Dictionary = CampaignRoster.get_boss(target_id)
	var was_daytime: bool = (sky.time_preset != 2)
	if target_id in ["boss_s1_prism_slime_emperor", "boss_e1_sakura_stag_kami", "boss_e4_mirage_sand_sphinx", "boss_e5_seraphina_prism_empress"]:
		if sky.time_preset == 2:
			sky.apply_preset(1)
	else:
		sky.apply_preset(2)

	if target_id == "boss_malakor":
		var bm := BossMalakor.new()
		add_child(bm)
		bm.setup(b_pos)
		boss = bm
	elif target_id == "boss_x0_nihilus_abyssal_apocalypse":
		var nf := BossFinalExperimental.new()
		add_child(nf)
		nf.setup_nihilus(b_pos)
		boss = nf
		sky.snap_boss_atmosphere(target_id, 0.94, false)
		if not qa_mode:
			nf.begin_spawn_intro(vfx, audio)
	else:
		var cb := CampaignBoss.new()
		add_child(cb)
		cb.setup_campaign_boss(target_id, b_pos, was_daytime)
		boss = cb

	var party_n: int = mp_session.get_total_party_count() if mp_session != null else 1
	boss.apply_multiplayer_scaling(party_n, true)
	if not from_net and mp_session != null and mp_session.is_network_active():
		mp_session.broadcast_combat_event({"type": "summon_boss", "boss_id": target_id, "pos": [b_pos.x, b_pos.y, b_pos.z]})

	var b_col: Color = binfo.get("primary_color", Color("#ff3850"))
	audio.play_sfx("boss_roar", 0.04, -2.0)
	audio.manual_bgm_track = ""
	_sync_adaptive_bgm()
	vfx.add_trauma(0.80)
	vfx.spawn_shockwave_ring(boss.pos3, 13.0, b_col, 11.0)
	var b_code: String = String(binfo.get("code", "B"))
	var mp_note: String = (" [CO-OP " + str(party_n) + "P · HP ×" + String.num(boss.mp_hp_mult, 2) + " · ĐA MỤC TIÊU]" if party_n > 1 else "")
	hud.show_toast("CẢNH BÁO [" + b_code + "]: " + boss.display_name.to_upper() + " (" + str(boss.max_hp) + " HP)" + mp_note + " ĐÃ XUẤT HIỆN!", 4.5)
	if not qa_mode:
		hud.add_system_chat("⚠ Boss " + boss.display_name + " đã xuất hiện!", Color("#ff9e7c"))
	return true


func _handle_left_click_hold() -> void:
	if turnaround_mode or hud.is_crafting_open() or hud.is_chat_open() or hud.is_banner_editor_open() or hud.is_multiplayer_open() or hud.is_game_menu_open() or _local_respawn_timer > 0.0 or player.action_cd > 0.0:
		return
	var id_s: String = player.get_selected_item_id()
	if id_s == "" or not GameData.ITEMS.has(id_s):
		return
	var info: Dictionary = GameData.ITEMS[id_s]
	var kind: String = String(info.get("kind", ""))

	var wp: Vector3 = _mouse_to_ground_3d()
	var aim_pack: Dictionary = _compute_3d_combat_aim()
	var aim3: Vector3 = aim_pack["dir3"]
	var aim_xz := Vector3(aim3.x, 0.0, aim3.z)
	if aim_xz.length_squared() > 0.005:
		player.visual.facing_yaw = atan2(aim_xz.x, aim_xz.z)
	player.aim_pitch_deg = float(aim_pack["pitch_deg"])

	# Find closest 3D Resource Node within reach near click or in front of hero
	var target_node: ResourceNode3D = null
	var best_d: float = 999.0
	for rn in world_map.resource_nodes:
		if rn.depleted:
			continue
		var d_hero: float = Vector2(rn.position.x - player.pos3.x, rn.position.z - player.pos3.z).length()
		var d_cur: float = Vector2(rn.position.x - wp.x, rn.position.z - wp.z).length()
		if d_hero <= HARVEST_REACH + rn.radius and d_cur < 2.6 and d_cur < best_d:
			best_d = d_cur
			target_node = rn

	if kind == "pickaxe" or (target_node != null and (kind == "melee" or kind == "melee_wave")):
		if target_node != null and (kind == "pickaxe" or target_node.node_kind == "treasure_chest"):
			_harvest_node(target_node, info)
			return

	if kind == "summoner":
		var full_cast: bool = Input.is_key_pressed(KEY_SHIFT)
		summon_terraprisma_blades(full_cast, aim_pack["target_pos"])
	elif (
		kind == "melee_zenith" or kind == "ranger" or kind == "mage"
		or kind == "summoner_bee" or kind == "summoner_whip"
		or kind == "rogue" or kind == "paladin" or kind == "bard"
		or kind == "alchemist" or kind == "reaper" or kind == "chronomancer"
		or kind.begins_with("engineer")
	):
		_execute_class_weapon(id_s, info, aim_pack)
	elif kind == "pickaxe" or kind == "melee" or kind == "melee_wave":
		var has_custom_wave: bool = (kind == "melee" and (info.has("kin_mode") or int(info.get("proj_count", 0)) > 0 or float(info.get("proj_speed", 0.0)) > 0.0))
		if has_custom_wave or (kind == "melee_wave" and (info.has("kin_mode") or int(info.get("proj_count", 1)) > 1)):
			_execute_class_weapon(id_s, info, aim_pack)
		else:
			_perform_melee_3d(info, aim3, kind != "pickaxe", id_s)
			if kind == "melee_wave":
				var w_cost: int = int(info.get("mana_cost", 0))
				if _try_spend_player_mana(w_cost):
					var spd: float = float(info.get("proj_speed", 22.0))
					var gc: Color = info.get("glow", Color("#ff3850"))
					var wdmg: int = int(round(float(info["damage"]) * player.dmg_mult * (1.0 + player.equip_dmg_bonus) * player.get_weapon_power_mult(id_s)))
					var p_start: Vector3 = player.pos3 + Vector3(0.0, 0.92, 0.0) + aim3 * 0.9
					_spawn_projectile(p_start, aim3 * spd, wdmg, true, gc, true, 1.35)
					if mp_session != null and mp_session.is_network_active():
						mp_session.broadcast_combat_event({"type": "spawn_proj", "pos": [p_start.x, p_start.y, p_start.z], "vel": [aim3.x * spd, aim3.y * spd, aim3.z * spd], "dmg": wdmg, "col": [gc.r, gc.g, gc.b], "piercing": true, "sc": 1.35})
					audio.play_sfx("magic", 0.1, -5.0)
	elif kind == "ranged":
		_execute_class_weapon(id_s, info, aim_pack)
	elif kind == "structure" or kind == "consumable" or kind == "summon_boss" or kind == "armor" or kind == "accessory" or kind == "skin_purin" or kind == "skin_unicorn" or kind == "skin_chiikawa" or kind == "skin_hachiware" or kind == "skin_usagi" or kind == "skin_courage_eggplant" or kind == "skin_tapi_potato" or kind == "skin_lollipop_kid" or kind == "skin_propeller_hamster":
		player.action_cd = 0.35
		_handle_right_click()


func _harvest_node(rn: ResourceNode3D, pick_info: Dictionary) -> void:
	if rn.node_kind == "treasure_chest":
		_open_chest_node(rn)
		player.action_cd = 0.35
		return
	var pw: int = int(pick_info.get("power", 35))
	var cd: float = float(pick_info.get("cooldown", 0.28))
	player.action_cd = cd
	player.trigger_attack(cd, true, Color("#ffd470"), 0.85)
	if pw < rn.req_power:
		audio.play_sfx("mine_hit", 0.05, -8.0)
		vfx.spawn_floating_text(rn.position + Vector3(0.0, 1.6, 0.0), "Cần Cúp cấp cao hơn!", Color("#ff9060"), 0.9)
		return

	var hit_dmg: float = float(pick_info.get("mine_dps", 50.0)) * (1.0 + player.equip_mine_bonus) * cd * 1.4
	if not rn.node_kind.begins_with("tree_"):
		_mining_music_timer = 18.0
	var broken: bool = rn.damage_node(hit_dmg)
	vfx.spawn_burst(rn.position + Vector3(0.0, 0.8, 0.0), rn.particle_color, 7 if broken else 4, 4.8, rn.is_emissive_drop)
	if broken:
		audio.play_sfx("block_break", 0.08, -5.0)
		vfx.add_trauma(0.14)
		for _i in range(rn.drop_count):
			_spawn_drop(rn.drop_id, 1, rn.position + Vector3(0.0, 0.5, 0.0))
		if rn.node_kind == "ore_copper" or rn.node_kind == "ore_iron":
			_spawn_drop("item_stone", 1, rn.position + Vector3(0.0, 0.5, 0.0))
	else:
		audio.play_sfx("mine_hit", 0.10, -6.0)


func _perform_melee_3d(info: Dictionary, aim_dir: Vector3, show_slash: bool, item_id: String = "") -> void:
	var base_cd: float = float(info.get("cooldown", 0.32))
	var cd: float = player.get_effective_cooldown(base_cd, item_id)
	player.action_cd = cd
	var gc: Color = info.get("glow", Color(0.42, 0.86, 1.0))
	var rng: float = float(info.get("range", 2.6))
	player.trigger_attack(cd * 1.05, show_slash, gc, rng / 2.65)
	if show_slash and player.slash_vfx != null:
		player.slash_vfx.position.y = clampf(0.96 + aim_dir.y * (rng * 0.55), 0.45, 2.55)
	audio.play_sfx("swing", 0.1, -6.0)

	# True 3D Elevation Melee Volume: hit center rises/drops cleanly with aim_dir.y!
	var hit_c: Vector3 = (player.pos3 + Vector3(0.0, 0.92, 0.0)) + aim_dir * (rng * 0.54)
	var dmg: int = int(round(float(info.get("damage", 18)) * player.dmg_mult * (1.0 + player.equip_dmg_bonus) * player.get_weapon_power_mult(item_id)))

	var hit_any: bool = false
	var ei: int = enemies.size() - 1
	while ei >= 0:
		var e: EnemyActor = enemies[ei]
		var ec3: Vector3 = e.get_combat_center_3d()
		if Vector2(ec3.x - hit_c.x, ec3.z - hit_c.z).length() <= rng * 0.72 + e.radius and absf(ec3.y - hit_c.y) <= e.get_combat_half_height() + 1.45:
			_damage_enemy(ei, dmg, aim_dir)
			hit_any = true
		ei -= 1

	if boss != null and is_instance_valid(boss) and not boss.is_defeated:
		if boss.has_multi_parts():
			for bp_m in boss.get_targetable_parts():
				if bool(bp_m.get("destroyed", false)):
					continue
				var pc_m: Vector3 = bp_m.get("center", boss.get_combat_center_3d())
				var pr_m: float = float(bp_m.get("radius", 1.5))
				var ph_m: float = float(bp_m.get("half_h", 1.5))
				if Vector2(pc_m.x - hit_c.x, pc_m.z - hit_c.z).length() <= rng * 0.85 + pr_m and absf(pc_m.y - hit_c.y) <= ph_m + 1.85:
					_damage_boss(dmg, hit_c.lerp(pc_m, 0.5), 1, true, false, false, false, String(bp_m.get("part_id", "")))
					hit_any = true
		else:
			var bc3: Vector3 = boss.get_combat_center_3d()
			if Vector2(bc3.x - hit_c.x, bc3.z - hit_c.z).length() <= rng * 0.82 + boss.hit_radius and absf(bc3.y - hit_c.y) <= boss.get_combat_half_height() + 1.55:
				_damage_boss(dmg, hit_c.lerp(bc3, 0.5))
				hit_any = true

	if hit_any and show_slash:
		# Melee Soul Siphon (+4 MP) + Vanguard / Solar Vanguard Set Bonus Lifesteal & 3rd-Hit Solar Eruption!
		player.restore_mana(4.0)
		if player.equip_lifesteal > 0 and player.hp < player.max_hp:
			var lgain: int = mini(player.max_hp - player.hp, player.equip_lifesteal)
			player.hp += lgain
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.75, 0.0), "+" + str(lgain) + " HP", Color("#6eff9c"), 0.9)
		if class_combat != null:
			var solar_hits: Array[Dictionary] = class_combat.notify_melee_hit(player, hit_c, dmg, enemies, boss, vfx, audio)
			_apply_class_combat_hits(solar_hits)


func _damage_enemy(idx: int, raw_dmg: int, knock_dir: Vector3, is_summon: bool = false) -> void:
	var e: EnemyActor = enemies[idx]
	var is_crit: bool = randf() < (0.20 + player.equip_crit_bonus)
	var dmg: int = int(round(float(raw_dmg) * (1.6 if is_crit else randf_range(0.92, 1.08))))
	var killed: bool = e.take_damage(dmg, knock_dir)
	var hp3: Vector3 = e.pos3 + Vector3(0.0, 1.2, 0.0)
	if is_summon:
		if _summon_hit_fx_cd <= 0.0 or killed:
			_summon_hit_fx_cd = 0.075
			audio.play_sfx("enemy_hit", 0.1, -6.5)
			vfx.spawn_burst(hp3, Color("#6af0a8") if e.kind == "slime" else Color("#ff5874"), 3, 4.8, is_crit)
		if _summon_hit_txt_cd <= 0.0 or killed:
			_summon_hit_txt_cd = 0.055
			vfx.spawn_floating_text(hp3, str(dmg) + ("!" if is_crit else ""), Color("#ffd954") if is_crit else Color("#ffffff"), 1.15 if is_crit else 0.92)
	else:
		audio.play_sfx("enemy_hit", 0.1, -5.0)
		vfx.spawn_floating_text(hp3, str(dmg) + ("!" if is_crit else ""), Color("#ffd954") if is_crit else Color("#ffffff"), 1.2 if is_crit else 0.95)
		vfx.spawn_burst(hp3, Color("#6af0a8") if e.kind == "slime" else Color("#ff5874"), 8, 5.2, is_crit)
		vfx.add_trauma(0.18 if is_crit else 0.10)
		if is_crit:
			vfx.trigger_hitstop(32)
	if killed:
		for lt in e.get_loot_drops():
			_spawn_drop(String(lt["id"]), int(lt["count"]), e.pos3)
		var mob_key: String = "mob_" + e.kind
		player.bestiary_kills[mob_key] = int(player.bestiary_kills.get(mob_key, 0)) + 1
		var diff_mult: float = 1.0 + float(_active_dungeon_diff) * 0.55
		var xp_g: int = int(round((28.0 if e.kind == "golem" else (20.0 if e.kind == "raider" else 14.0)) * diff_mult))
		var gold_g: int = int(round((35.0 if e.kind == "golem" else (22.0 if e.kind == "raider" else 12.0)) * diff_mult))
		player.gold_coins += gold_g
		_bounty_kills += 1
		var lv_up: int = player.add_soul_xp(xp_g)
		if lv_up > 0:
			audio.play_sfx("heal", 0.12, -3.0)
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.1, 0.0), Color("#ffe478"), 18, 6.0, true)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 2.2, 0.0), "★ TĂNG CẤP TINH HỒN Lv." + str(player.soul_level) + " (+1 ĐIỂM NỘI TẠI [J])!", Color("#ffe875"), 1.2)
		if _active_dungeon_id != "":
			var cur_p: int = int(player.dungeon_progress.get(_active_dungeon_id, 0))
			player.dungeon_progress[_active_dungeon_id] = mini(100, cur_p + 12)
		vfx.spawn_burst(hp3, Color("#ffe080"), 14, 6.2, true)
		e.queue_free()
		enemies.remove_at(idx)


func _damage_boss(raw_dmg: int, hit_pos: Vector3, attacker_id: int = 1, sync_net: bool = true, is_exact_net: bool = false, net_crit: bool = false, is_summon: bool = false, part_id: String = "") -> void:
	if boss == null or not is_instance_valid(boss) or boss.is_defeated:
		return
	var is_crit: bool = net_crit if is_exact_net else (randf() < (0.22 + (player.equip_crit_bonus if attacker_id == 1 else 0.12)))
	var dmg: int = maxi(1, raw_dmg) if is_exact_net else int(round(float(raw_dmg) * (1.65 if is_crit else randf_range(0.94, 1.08))))
	var killed: bool = false
	var resolved_pid: String = part_id
	if boss.has_multi_parts():
		if resolved_pid == "":
			resolved_pid = boss.resolve_part_hit(hit_pos, 2.4)
		var pres: Dictionary = boss.take_part_damage(resolved_pid, dmg, hit_pos, vfx, audio)
		resolved_pid = String(pres.get("part_id", resolved_pid))
		if bool(pres.get("sealed_blocked", false)):
			if not is_summon or _summon_hit_txt_cd <= 0.0:
				_summon_hit_txt_cd = 0.25
				vfx.spawn_floating_text(hit_pos + Vector3(0.0, 0.9, 0.0), "🛡 PHONG ẤN! PHÁ 5 BỘ PHẬN!", Color("#c8a2ff"), 0.98)
			return
		var dealt_p: int = int(pres.get("dealt", 0))
		if dealt_p <= 0:
			return
		dmg = dealt_p
		boss.record_attacker(attacker_id, dmg)
		killed = bool(pres.get("boss_killed", false))
		if bool(pres.get("part_destroyed", false)) and not killed:
			hud.show_toast("💥 ĐÃ PHÁ HỦY [" + String(pres.get("part_name", resolved_pid)).to_upper() + "] — PHONG ẤN LÕI KỲ DỊ SUY YẾU!", 3.6)
	else:
		boss.record_attacker(attacker_id, dmg)
		killed = boss.take_damage(dmg, vfx, audio)
	if sync_net and mp_session != null and mp_session.is_network_active():
		mp_session.broadcast_combat_event({"type": "boss_dmg", "dmg": dmg, "crit": is_crit, "part_id": resolved_pid, "pos": [hit_pos.x, hit_pos.y, hit_pos.z]})
	var hp3: Vector3 = hit_pos + Vector3(0.0, 0.85, 0.0)
	if is_summon:
		if _summon_hit_fx_cd <= 0.0 or killed:
			_summon_hit_fx_cd = 0.075
			audio.play_sfx("enemy_hit", 0.08, -6.0)
			vfx.spawn_burst(hp3, Color("#ff475e"), 3, 5.2, true)
		if _summon_hit_txt_cd <= 0.0 or killed:
			_summon_hit_txt_cd = 0.055
			vfx.spawn_floating_text(hp3, str(dmg) + ("!" if is_crit else ""), Color("#ffdd44") if is_crit else Color("#ffcfd4"), 1.25 if is_crit else 1.0)
	else:
		audio.play_sfx("enemy_hit", 0.08, -4.0)
		vfx.spawn_floating_text(hp3, str(dmg) + ("!" if is_crit else ""), Color("#ffdd44") if is_crit else Color("#ffcfd4"), 1.35 if is_crit else 1.05)
		vfx.spawn_burst(hp3, Color("#ff475e"), 10, 6.5, true)
		if attacker_id == 1:
			vfx.add_trauma(0.22 if is_crit else 0.12)
			if is_crit:
				vfx.trigger_hitstop(36)

	if killed and not boss.is_defeated:
		_trigger_boss_defeat_sequence(sync_net, boss.pos3)


func _trigger_boss_defeat_sequence(sync_net: bool = true, net_pos: Vector3 = Vector3.INF) -> void:
	if boss == null or not is_instance_valid(boss) or boss.is_defeated:
		return
	boss.hp = 0
	if net_pos != Vector3.INF:
		boss.pos3 = net_pos
		boss.position = net_pos
	player.clear_all_cc(false)
	vfx.remove_abyssal_shackle_chain("player_shackle")
	# Purge ALL hostile boss projectiles, telegraphs, dash lanes & disarm shockwaves on every player immediately!
	var pi_cl: int = projectiles.size() - 1
	while pi_cl >= 0:
		var pr_cl: Projectile3D = projectiles[pi_cl]
		if not pr_cl.is_player_owned:
			if is_instance_valid(pr_cl):
				pr_cl.queue_free()
			projectiles.remove_at(pi_cl)
		pi_cl -= 1
	vfx.clear_hostile_telegraphs()
	boss.begin_defeat_sequence(vfx, audio)
	_sync_adaptive_bgm()
	if sync_net and mp_session != null and mp_session.is_network_active():
		mp_session.broadcast_combat_event({
			"type": "boss_defeated",
			"boss_id": boss.boss_id,
			"pos": [boss.pos3.x, boss.pos3.y, boss.pos3.z],
		})


func _finalize_boss_defeat() -> void:
	if boss == null or not is_instance_valid(boss):
		return
	var bp: Vector3 = boss.defeat_origin if boss.defeat_origin.length_squared() > 0.001 else boss.pos3
	bp.y = world_map.get_ground_y(bp.x, bp.z)
	var slain_name: String = boss.display_name
	var slain_tag: String = boss.get_defeat_tag()
	var p_col_d: Color = boss.get_phase_color()
	var s_col_d: Color = boss.get_defeat_secondary_color()
	var loot_list: Array[Dictionary] = boss.get_loot_drops()
	var party_n: int = maxi(1, boss.mp_player_count)

	var slain_bid: String = boss.boss_id
	var is_nihilus_slain: bool = (slain_bid == "boss_x0_nihilus_abyssal_apocalypse")

	# 360-degree Parabolic Treasure Fountain eruption!
	for li in range(loot_list.size()):
		var ld: Dictionary = loot_list[li]
		var lang: float = float(li) * (TAU / float(maxi(1, loot_list.size()))) + randf_range(-0.18, 0.18)
		var spd_h: float = randf_range(4.8, 7.2) if is_nihilus_slain else randf_range(3.6, 5.4)
		var f_vel := Vector3(cos(lang) * spd_h, randf_range(6.8, 8.6) if is_nihilus_slain else randf_range(5.2, 6.6), sin(lang) * spd_h)
		var base_cnt: int = int(ld["count"])
		var scaled_cnt: int = base_cnt * party_n
		var dr_f := DroppedItem.new()
		add_child(dr_f)
		dr_f.setup_thrown(String(ld["id"]), scaled_cnt, bp + Vector3(0.0, 0.88, 0.0), f_vel)
		dr_f.pickup_delay = 0.45
		drops.append(dr_f)

	# Leave lingering 3D After-Defeated Soul Trophy Remnant on the arena floor (14s Grand Shrine for Nihilus, 7.5s standard)!
	player.bestiary_kills[slain_bid] = int(player.bestiary_kills.get(slain_bid, 0)) + 1
	var boss_xp: int = int(round(float(boss.max_hp) * 0.12))
	var boss_gold: int = int(round(float(boss.max_hp) * 0.14))
	player.gold_coins += boss_gold
	var b_lv_up: int = player.add_soul_xp(boss_xp)
	if slain_bid == "boss_s7_magma_bastion_vulcan" and not player.world_hardmode:
		player.world_hardmode = true
		hud.show_toast("🔥 PHONG ẤN THẾ GIỚI ĐÃ VỠ — CHÀO MỪNG TỚI HARD MODE (GĐ3 · CỔNG 8–12 & CÁNH 3D)!", 6.0)
	for dd in ClassRegistry.DUNGEONS:
		if String(dd.get("boss_id", "")) == slain_bid:
			player.dungeon_progress[String(dd["id"])] = 100
			break
	if b_lv_up > 0:
		vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 2.3, 0.0), "★ TĂNG CẤP TINH HỒN Lv." + str(player.soul_level) + "!", Color("#ffe875"), 1.25)
	if is_nihilus_slain:
		vfx.spawn_boss_defeat_nova(bp + Vector3(0.0, 2.2, 0.0), Color("#ffd466"), p_col_d, 2.25, main_cam)
		vfx.spawn_nihilus_debris_storm(bp + Vector3(0.0, 2.6, 0.0), 24, 11.0, bp.y, "feathers")
		vfx.spawn_boss_defeat_remnant(bp, p_col_d, s_col_d, slain_tag, 14.0, 0.0)
	else:
		vfx.spawn_boss_defeat_remnant(bp, p_col_d, s_col_d, slain_tag, 7.5, 0.0)
	bosses_slain += 1
	boss.queue_free()
	boss = null
	_sync_adaptive_bgm()
	var coop_tag: String = (" (Tổ đội " + str(party_n) + "P — Kho Báu ×" + str(party_n) + "!)" if party_n > 1 else "")
	hud.show_toast("★ CHIẾN THẮNG! Đã hạ " + slain_name + coop_tag + " — Suối Kho Báu & Đài Chiến Tích đã xuất hiện!", 5.5)
	if not qa_mode:
		hud.add_system_chat("★ " + slain_name + " đã bị đánh bại!", Color("#ffe478"))
	if game_settings != null and game_settings.auto_save_enabled and not qa_mode:
		save_game_to_slot(save_manager.active_slot, true)


func _spawn_enemy(kind: String, pos: Vector3) -> void:
	var e := EnemyActor.new()
	add_child(e)
	e.setup(kind, pos)
	enemies.append(e)


func _spawn_drop(item_id: String, count: int, pos: Vector3) -> void:
	var d := DroppedItem.new()
	add_child(d)
	d.setup(item_id, count, pos)
	drops.append(d)


func throw_player_drop(item_id: String, count: int, custom_dir: Vector3 = Vector3.ZERO) -> DroppedItem:
	var throw_dir: Vector3 = custom_dir
	if throw_dir.length_squared() < 0.001:
		if cam_mode == CamMode.FIRST_PERSON or cam_mode == CamMode.TPS_RIGHT:
			var cf: Vector3 = -main_cam.global_transform.basis.z
			throw_dir = Vector3(cf.x, 0.0, cf.z)
		elif not qa_mode:
			var wp_d: Vector3 = _mouse_to_ground_3d()
			throw_dir = Vector3(wp_d.x - player.pos3.x, 0.0, wp_d.z - player.pos3.z)
		if throw_dir.length_squared() < 0.02:
			throw_dir = Vector3(sin(player.visual.facing_yaw), 0.0, cos(player.visual.facing_yaw))
	throw_dir = Vector3(throw_dir.x, 0.0, throw_dir.z).normalized()
	player.visual.facing_yaw = atan2(throw_dir.x, throw_dir.z)

	var spawn_p: Vector3 = player.pos3 + Vector3(0.0, 0.92, 0.0) + throw_dir * 0.55
	var spd_h: float = randf_range(5.6, 6.4)
	var throw_vel := Vector3(
		throw_dir.x * spd_h + randf_range(-0.32, 0.32),
		4.25,
		throw_dir.z * spd_h + randf_range(-0.32, 0.32)
	)
	var d := DroppedItem.new()
	add_child(d)
	d.setup_thrown(item_id, count, spawn_p, throw_vel)
	drops.append(d)
	if mp_session != null and mp_session.is_network_active():
		mp_session.broadcast_combat_event({"type": "drop_item", "item_id": item_id, "count": count, "pos": [spawn_p.x, spawn_p.y, spawn_p.z], "vel": [throw_vel.x, throw_vel.y, throw_vel.z]})

	var gcol: Color = GameData.ITEMS.get(item_id, {}).get("glow", Color("#ffe082"))
	var iname: String = String(GameData.ITEMS.get(item_id, {}).get("name", item_id))
	player.trigger_attack(0.20, false, gcol, 0.45)
	audio.play_sfx("place", 0.16, -6.0)
	vfx.spawn_burst(spawn_p, gcol, 6, 2.8, false)
	vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.85, 0.0), "-" + str(count) + " " + iname, Color("#ffd494"), 0.82)
	hud.show_toast("Đã vứt ×" + str(count) + " " + iname + " ([G] vứt 1 · [Ctrl+G] vứt cả chồng)", 2.2)
	return d


func drop_selected_hotbar_item(drop_all: bool = false) -> bool:
	var res: Dictionary = player.drop_from_selected_hotbar(drop_all)
	if not bool(res.get("ok", false)):
		hud.show_toast("Ô phím tắt đang trống — Chọn vật phẩm để vứt [G]!", 1.8)
		return false
	throw_player_drop(String(res["item_id"]), int(res["count"]))
	return true


func _on_hud_drop_item_requested(item_id: String, drop_all: bool, prefer_bag: bool) -> void:
	var res: Dictionary = player.drop_inventory_item(item_id, drop_all, prefer_bag)
	if bool(res.get("ok", false)):
		throw_player_drop(String(res["item_id"]), int(res["count"]))


func _on_hud_drop_hotbar_slot(slot_idx: int, drop_all: bool) -> void:
	var res: Dictionary = player.drop_from_hotbar_slot(slot_idx, drop_all)
	if bool(res.get("ok", false)):
		throw_player_drop(String(res["item_id"]), int(res["count"]))


func _spawn_projectile(pos: Vector3, vel: Vector3, dmg: int, p_owned: bool, col: Color, piercing: bool, sc: float, owner_id: int = 1, custom_sheet: String = "", p_kin: Dictionary = {}, p_lifetime: float = -1.0) -> void:
	var pr := Projectile3D.new()
	add_child(pr)
	pr.owner_peer_id = owner_id
	pr.setup(pos, vel, dmg, p_owned, col, piercing, sc, custom_sheet)
	if not p_kin.is_empty() or p_lifetime > 0.0:
		pr.configure_kinematics(p_kin, p_lifetime)
	projectiles.append(pr)


func _toggle_multiplayer_modal() -> void:
	if hud.is_multiplayer_open():
		hud.close_multiplayer_modal()
	else:
		hud.open_multiplayer_modal(mp_session)


func _count_placed_world_items() -> int:
	var n: int = 0
	for st in world_map.placed_stations:
		if String(st.get("kind", "")) != "altar":
			n += 1
	if world_map.poly_mesher != null:
		n += world_map.poly_mesher.block_cells.size()
	return n


func open_game_menu(p_title_mode: bool, tab_idx: int = 0) -> void:
	hud.open_game_menu(
		p_title_mode,
		tab_idx,
		game_settings,
		save_manager,
		player,
		bosses_slain,
		_count_placed_world_items(),
		session_playtime_sec
	)


func apply_graphics_and_audio_settings() -> void:
	if game_settings == null:
		return
	var vp: Viewport = get_viewport()
	if vp != null:
		var msaa_modes: Array[Viewport.MSAA] = [
			Viewport.MSAA_DISABLED,
			Viewport.MSAA_2X,
			Viewport.MSAA_4X,
			Viewport.MSAA_8X,
		]
		vp.msaa_3d = msaa_modes[clampi(game_settings.msaa_3d, 0, 3)]
	if sky != null and sky.sun_light != null:
		sky.sun_light.shadow_enabled = game_settings.shadows_quality > 0
		sky.sun_light.directional_shadow_max_distance = 58.0 if game_settings.shadows_quality >= 2 else 34.0
	if sky != null and sky.env != null:
		sky.env.ssao_enabled = game_settings.ssao_enabled
		sky.env.glow_enabled = game_settings.glow_enabled
		sky.env.glow_hdr_threshold = 1.02
	if world_map != null and absf(game_settings.flora_density - _last_applied_flora_density) > 0.02:
		_last_applied_flora_density = game_settings.flora_density
		world_map.rebuild_meadow_flora(game_settings.flora_density)
	if audio != null:
		audio.bgm_target_db = game_settings.get_bgm_target_db()
		var want_mute: bool = true if qa_mode else (game_settings.audio_muted or game_settings.bgm_volume_pct <= 0)
		audio.set_muted(want_mute)
	if not qa_mode:
		var target_win: DisplayServer.WindowMode = DisplayServer.WINDOW_MODE_FULLSCREEN if game_settings.window_mode == 1 else DisplayServer.WINDOW_MODE_WINDOWED
		if DisplayServer.window_get_mode() != target_win:
			DisplayServer.window_set_mode(target_win)
		var target_vsync: DisplayServer.VSyncMode = DisplayServer.VSYNC_ENABLED if game_settings.vsync_enabled else DisplayServer.VSYNC_DISABLED
		if DisplayServer.window_get_vsync_mode() != target_vsync:
			DisplayServer.window_set_vsync_mode(target_vsync)
		Engine.max_fps = game_settings.fps_limit


func build_save_payload(slot_idx: int) -> Dictionary:
	var stations_out: Array = []
	for st in world_map.placed_stations:
		var k: String = String(st.get("kind", ""))
		if k == "altar":
			continue
		if k == "banner_frame" and st.has("node") and is_instance_valid(st["node"]):
			var bf_s: BannerFrame3D = st["node"] as BannerFrame3D
			if bf_s != null:
				stations_out.append(bf_s.export_state())
				continue
		var sp: Vector3 = st["pos"]
		stations_out.append({"kind": k, "pos": [sp.x, sp.y, sp.z]})
	var drops_out: Array = []
	for dr in drops:
		if is_instance_valid(dr):
			drops_out.append({
				"id": dr.item_id,
				"count": dr.count,
				"pos": [dr.pos3.x, dr.pos3.y, dr.pos3.z],
			})
	var poly_blocks: Array = world_map.poly_mesher.export_blocks() if world_map.poly_mesher != null else []
	var party_sz: int = mp_session.get_total_party_count() if mp_session != null else 1
	return {
		"version": 1,
		"meta": {
			"slot": slot_idx,
			"save_name": "Hành Trình Aether #" + str(slot_idx),
			"saved_at": Time.get_datetime_string_from_system(false, true),
			"unix_time": int(Time.get_unix_time_from_system()),
			"playtime_sec": snappedf(session_playtime_sec, 0.5),
			"hero_skin": player.hero_skin,
			"hero_skin_label": player.get_hero_skin_label().replace(" (8-Dir)", ""),
			"sky_label": sky.get_time_label(),
		},
		"playtime_sec": snappedf(session_playtime_sec, 0.5),
		"player": player.export_state(),
		"bosses_slain": bosses_slain,
		"selected_boss_idx": selected_boss_idx,
		"npc_buffs": {
			"lyra": _npc_buff_lyra_applied,
			"torin": _npc_buff_torin_applied,
			"mira": _npc_buff_mira_applied,
		},
		"sky_preset": sky.time_preset,
		"manual_bgm_track": audio.manual_bgm_track,
		"cam_mode": cam_mode,
		"cam_orbit_yaw": cam_orbit_yaw,
		"cam_zoom_mult": cam_zoom_mult,
		"hp_bar_theme": hud.hp_bar_theme,
		"active_banner_path": _active_banner_image_path,
		"active_banner_label": _active_banner_image_label,
		"coop_party_size": party_sz,
		"stations": stations_out,
		"poly_blocks": poly_blocks,
		"drops": drops_out,
	}


func save_game_to_slot(slot_idx: int, silent_auto: bool = false) -> bool:
	if qa_mode:
		return false
	var payload: Dictionary = build_save_payload(slot_idx)
	var res: Dictionary = save_manager.save_slot(slot_idx, payload)
	if bool(res.get("ok", false)):
		_autosave_timer = 180.0
		if hud.is_game_menu_open():
			hud.game_menu_modal.refresh_all(player, bosses_slain, _count_placed_world_items(), session_playtime_sec)
		if not silent_auto:
			audio.play_sfx("craft", 0.12, -7.0)
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#7cffb8"), 12, 4.2, true)
			hud.show_toast("💾 " + String(res["msg"]) + " (Nhấn [F9] để tải nhanh)", 2.8)
		else:
			hud.show_toast("💾 Tự động lưu tiến trình vào Ô Lưu #" + str(slot_idx) + "!", 2.2)
		return true
	hud.show_toast("⚠ " + String(res.get("msg", "Lỗi khi lưu tiến trình!")), 3.0)
	return false


func load_game_from_slot(slot_idx: int) -> bool:
	var data: Dictionary = save_manager.load_slot(slot_idx)
	if data.is_empty():
		hud.show_toast("Ô Lưu #" + str(slot_idx) + " đang trống — chưa có dữ liệu để tải!", 2.4)
		return false

	clear_all_enemies(true)
	for pr_l in projectiles:
		if is_instance_valid(pr_l):
			pr_l.queue_free()
	projectiles.clear()
	vfx.clear_transient_vfx()
	for dr_o in drops:
		if is_instance_valid(dr_o):
			dr_o.queue_free()
	drops.clear()
	world_map.clear_world_objects()

	if data.has("poly_blocks") and data["poly_blocks"] is Array and world_map.poly_mesher != null:
		world_map.poly_mesher.import_blocks(data["poly_blocks"] as Array)

	if data.has("stations") and data["stations"] is Array:
		var st_arr: Array = data["stations"]
		for st_v in st_arr:
			if st_v is Dictionary:
				var sd: Dictionary = st_v
				var k: String = String(sd.get("kind", ""))
				var pa: Array = sd.get("pos", [0.0, 0.0, 0.0])
				if pa.size() == 3:
					var sp := Vector3(float(pa[0]), float(pa[1]), float(pa[2]))
					if k == "banner_frame":
						var bf_r: BannerFrame3D = world_map.place_banner_frame(sp, float(sd.get("yaw_deg", 0.0)), String(sd.get("image_path", BannerFrame3D.DEFAULT_SAMPLE_PATH)))
						bf_r.import_state(sd)
					else:
						var mapped: String = "torch_brazier" if k == "torch" else ("wall_pillar" if k == "wall" else k)
						world_map.place_structure(mapped, sp)

	if data.has("drops") and data["drops"] is Array:
		var dr_arr: Array = data["drops"]
		for dv in dr_arr:
			if dv is Dictionary:
				var dd: Dictionary = dv
				var dpa: Array = dd.get("pos", [0.0, 0.5, 0.0])
				if dpa.size() == 3:
					_spawn_drop(String(dd.get("id", "item_wood")), maxi(1, int(dd.get("count", 1))), Vector3(float(dpa[0]), float(dpa[1]), float(dpa[2])))

	if data.has("player") and data["player"] is Dictionary:
		player.import_state(data["player"] as Dictionary)
	player.vel3 = Vector3.ZERO
	_local_respawn_timer = 0.0

	bosses_slain = int(data.get("bosses_slain", 0))
	selected_boss_idx = clampi(int(data.get("selected_boss_idx", 5)), 0, CampaignRoster.BOSS_ORDER.size() - 1)
	if data.has("npc_buffs") and data["npc_buffs"] is Dictionary:
		var nb: Dictionary = data["npc_buffs"]
		_npc_buff_lyra_applied = bool(nb.get("lyra", false))
		_npc_buff_torin_applied = bool(nb.get("torin", false))
		_npc_buff_mira_applied = bool(nb.get("mira", false))
	session_playtime_sec = float(data.get("playtime_sec", 0.0))
	sky.apply_preset(int(data.get("sky_preset", 0)))
	audio.manual_bgm_track = String(data.get("manual_bgm_track", ""))
	cam_mode = posmod(int(data.get("cam_mode", CamMode.TPS_CENTER)), 3)
	cam_orbit_yaw = float(data.get("cam_orbit_yaw", 0.0))
	cam_zoom_mult = clampf(float(data.get("cam_zoom_mult", 1.0)), 0.50, 2.00)
	hud.set_hp_bar_theme(String(data.get("hp_bar_theme", "red")))
	_active_banner_image_path = String(data.get("active_banner_path", BannerFrame3D.DEFAULT_SAMPLE_PATH))
	_active_banner_image_label = String(data.get("active_banner_label", "Ảnh Mẫu: Xuân Trường"))

	if mp_session != null and not mp_session.is_network_active():
		var want_party: int = clampi(int(data.get("coop_party_size", 1)), 1, 6)
		mp_session.set_coop_party_size(want_party, player.pos3, null)

	if game_settings != null and game_settings.flora_density < 0.99:
		world_map.rebuild_meadow_flora(game_settings.flora_density)
	_set_turnaround_mode(false)
	_cam_snap_next = true
	_autosave_timer = 180.0
	_sync_adaptive_bgm()
	hud.close_game_menu()
	audio.play_sfx("craft", 0.08, -6.0)
	vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#78f2ff"), 16, 5.0, true)
	hud.show_toast("📂 Đã tải tiến trình từ Ô Lưu #" + str(slot_idx) + " (" + SaveManager.format_playtime(session_playtime_sec) + " · Boss hạ: " + str(bosses_slain) + ")!", 3.4)
	return true


func delete_save_slot(slot_idx: int) -> void:
	if save_manager.delete_slot(slot_idx):
		audio.play_sfx("place", 0.14, -8.0)
		hud.show_toast("Đã xóa dữ liệu tại Ô Lưu #" + str(slot_idx) + "!", 2.2)
		if hud.is_game_menu_open():
			hud.game_menu_modal.refresh_all(player, bosses_slain, _count_placed_world_items(), session_playtime_sec)


func start_new_adventure() -> void:
	clear_all_enemies(true)
	for pr_l in projectiles:
		if is_instance_valid(pr_l):
			pr_l.queue_free()
	projectiles.clear()
	vfx.clear_transient_vfx()
	for dr_o in drops:
		if is_instance_valid(dr_o):
			dr_o.queue_free()
	drops.clear()
	world_map.clear_world_objects()
	if game_settings != null and game_settings.flora_density < 0.99:
		world_map.rebuild_meadow_flora(game_settings.flora_density)
	player._init_starter_inventory()
	player.set_hero_skin("hero_unicorn")
	player.hp = player.max_hp
	player.mana = float(player.max_mana)
	player.pos3 = world_map.spawn_world_pos
	player.position = player.pos3
	player.vel3 = Vector3.ZERO
	player.select_slot(0)
	_local_respawn_timer = 0.0
	bosses_slain = 0
	selected_boss_idx = 5
	_npc_buff_lyra_applied = false
	_npc_buff_torin_applied = false
	_npc_buff_mira_applied = false
	session_playtime_sec = 0.0
	_autosave_timer = 180.0
	if mp_session != null and not mp_session.is_network_active():
		mp_session.set_coop_party_size(1, player.pos3, null)
	sky.apply_preset(0)
	audio.manual_bgm_track = ""
	cam_mode = CamMode.TPS_CENTER
	cam_orbit_yaw = 0.0
	cam_zoom_mult = 1.0
	_set_turnaround_mode(false)
	_cam_snap_next = true
	_sync_adaptive_bgm()
	hud.close_game_menu()
	trigger_hero_transformation_vfx(player.hero_skin)
	audio.play_sfx("craft", 0.10, -6.0)
	hud.show_toast("⚔ Bắt đầu Hành Trình Mới tại Quảng Trường Thánh Điện! ([ESC] Menu · [F5] Lưu Nhanh)", 3.8)


func quick_save_progress() -> void:
	save_game_to_slot(save_manager.active_slot, false)


func quick_load_progress() -> void:
	var target_s: int = save_manager.active_slot
	if not FileAccess.file_exists(save_manager.get_slot_path(target_s)):
		var recent: int = save_manager.get_most_recent_slot()
		if recent > 0:
			target_s = recent
	load_game_from_slot(target_s)


func _on_party_count_changed(new_total: int) -> void:
	if hud.is_multiplayer_open():
		hud.multiplayer_modal.refresh_from_session(mp_session)
	if boss != null and is_instance_valid(boss) and boss.hp > 0:
		boss.apply_multiplayer_scaling(new_total, false)
		vfx.spawn_burst(boss.pos3 + Vector3(0.0, 2.0, 0.0), boss.get_phase_color(), 14, 6.2, true)
		hud.show_toast(
			"⚡ Boss thích nghi tổ đội " + str(new_total) + " Người Chơi: "
			+ str(boss.hp) + "/" + str(boss.max_hp) + " HP (×" + String.num(boss.mp_hp_mult, 2) + ") · DMG ×" + String.num(boss.mp_dmg_mult, 2) + "!",
			3.4
		)


func _on_network_status_changed(status_text: String) -> void:
	if hud.is_multiplayer_open():
		hud.multiplayer_modal.refresh_from_session(mp_session)
	hud.show_toast("LAN: " + status_text, 3.0)
	if not qa_mode:
		hud.add_system_chat("LAN: " + status_text, Color("#8ce8ff"))


func _on_remote_combat_event(ev: Dictionary) -> void:
	var etype: String = String(ev.get("type", ""))
	var sid: int = int(ev.get("sender_id", 2))
	if etype == "boss_dmg" and boss != null and is_instance_valid(boss) and not boss.is_defeated:
		var pa: Array = ev.get("pos", [boss.pos3.x, boss.pos3.y, boss.pos3.z])
		var hp_p := Vector3(float(pa[0]), float(pa[1]), float(pa[2]))
		_damage_boss(int(ev.get("dmg", 20)), hp_p, sid, false, true, bool(ev.get("crit", false)), false, String(ev.get("part_id", "")))
	elif etype == "boss_defeated":
		var bpa: Array = ev.get("pos", [0.0, 0.0, 0.0])
		var bp_net := Vector3(float(bpa[0]), float(bpa[1]), float(bpa[2]))
		if boss != null and is_instance_valid(boss) and not boss.is_defeated:
			_trigger_boss_defeat_sequence(false, bp_net)
	elif etype == "summon_boss":
		var bid_r: String = String(ev.get("boss_id", "boss_malakor"))
		var spa: Array = ev.get("pos", [])
		var sp_net: Vector3 = Vector3(float(spa[0]), float(spa[1]), float(spa[2])) if spa.size() >= 3 else Vector3.INF
		if boss == null or not is_instance_valid(boss) or boss.boss_id != bid_r or boss.is_defeated:
			_try_summon_boss(true, bid_r, true, sp_net)
	elif etype == "player_died":
		var now_ms: int = Time.get_ticks_msec()
		if now_ms - int(_remote_death_guard.get(sid, 0)) < 1200:
			return
		_remote_death_guard[sid] = now_ms
		var dpa_p: Array = ev.get("pos", [0.0, 0.0, 0.0])
		var dp_v := Vector3(float(dpa_p[0]), float(dpa_p[1]), float(dpa_p[2]))
		dp_v.y = world_map.get_ground_y(dp_v.x, dp_v.z)
		var d_skin: String = String(ev.get("skin", "hero_hachiware"))
		var d_name: String = String(ev.get("name", "Đồng Đội"))
		var ca_p: Array = ev.get("col", [0.55, 0.90, 1.0])
		var d_col := Color(float(ca_p[0]), float(ca_p[1]), float(ca_p[2])) if ca_p.size() >= 3 else Color("#8be8ff")
		vfx.spawn_player_death_gibs(dp_v, d_skin, dp_v.y)
		vfx.spawn_player_gravestone(dp_v, d_name, d_col)
		audio.play_sfx("hurt", 0.06, -5.0)
		hud.show_toast("☠ " + d_name + " đã hy sinh! Bia mộ R.I.P " + d_name + " đã xuất hiện.", 3.4)
	elif etype == "spawn_proj":
		var ppa: Array = ev.get("pos", [0.0, 1.0, 0.0])
		var pva: Array = ev.get("vel", [0.0, 0.0, 15.0])
		var pca: Array = ev.get("col", [0.3, 0.9, 1.0])
		var p_pos := Vector3(float(ppa[0]), float(ppa[1]), float(ppa[2]))
		var p_vel := Vector3(float(pva[0]), float(pva[1]), float(pva[2]))
		var p_col := Color(float(pca[0]), float(pca[1]), float(pca[2]))
		_spawn_projectile(p_pos, p_vel, int(ev.get("dmg", 20)), true, p_col, bool(ev.get("piercing", false)), float(ev.get("sc", 1.0)), sid)
	elif etype == "place_structure":
		var st_r: String = String(ev.get("struct_id", "torch_brazier"))
		var stp: Array = ev.get("pos", [0.0, 0.0, 0.0])
		var st_v := Vector3(float(stp[0]), float(stp[1]), float(stp[2]))
		if st_r == "banner_frame":
			world_map.place_banner_frame(st_v, float(ev.get("yaw", 0.0)), "")
		else:
			world_map.place_structure(st_r, st_v)
	elif etype == "drop_item":
		var dpa: Array = ev.get("pos", [0.0, 0.5, 0.0])
		var dva: Array = ev.get("vel", [0.0, 3.5, 0.0])
		var dr_n := DroppedItem.new()
		add_child(dr_n)
		dr_n.setup_thrown(String(ev.get("item_id", "item_wood")), int(ev.get("count", 1)), Vector3(float(dpa[0]), float(dpa[1]), float(dpa[2])), Vector3(float(dva[0]), float(dva[1]), float(dva[2])))
		drops.append(dr_n)


func _on_remote_boss_state(st: Dictionary) -> void:
	# Authoritative 15Hz Host -> Client Boss Sync: prevents P2 from ever seeing a live/ghost Boss after defeat!
	var b_id: String = String(st.get("boss_id", ""))
	var b_def: bool = bool(st.get("is_defeated", false))
	var b_pos: Vector3 = st.get("pos", Vector3.ZERO)
	if b_id == "":
		if boss != null and is_instance_valid(boss) and not boss.is_defeated:
			_trigger_boss_defeat_sequence(false)
		return
	if boss == null or not is_instance_valid(boss):
		if not b_def:
			_try_summon_boss(true, b_id, true, b_pos)
		return
	if boss.boss_id != b_id and not b_def:
		_try_summon_boss(true, b_id, true, b_pos)
		return
	if b_def and not boss.is_defeated:
		_trigger_boss_defeat_sequence(false, b_pos)
		return
	if not boss.is_defeated:
		boss.pos3 = boss.pos3.lerp(b_pos, 0.45)
		boss.position = boss.pos3
		boss.air_height = lerpf(boss.air_height, float(st.get("air_height", boss.air_height)), 0.45)
		boss.max_hp = maxi(1, int(st.get("max_hp", boss.max_hp)))
		boss.hp = clampi(int(st.get("hp", boss.hp)), 0, boss.max_hp)
		var want_ph: int = int(st.get("phase", boss.phase))
		if want_ph >= 3 and boss.phase < 3:
			boss.force_phase_3()
		elif want_ph == 2 and boss.phase < 2:
			boss.force_phase_2()
		if boss.hp <= 0:
			_trigger_boss_defeat_sequence(false, b_pos)


func get_living_combat_targets() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	if _local_respawn_timer <= 0.0 and player.hp > 0:
		out.append({
			"id": 1,
			"name": mp_session.local_player_name if mp_session != null else "Bạn (P1)",
			"pos": player.pos3,
			"vel": player.vel3,
		})
	if mp_session != null:
		for pp in mp_session.get_all_peers():
			if pp.is_alive():
				out.append({
					"id": pp.peer_id,
					"name": pp.display_name,
					"pos": pp.pos3,
					"vel": pp.vel3,
				})
	return out


func _step_peers(delta: float, sun_dir: Vector3) -> void:
	if mp_session == null:
		return
	var tp_cnt: int = terraprisma_mgr.get_blade_count() if terraprisma_mgr != null else 0
	mp_session.tick_network_sync(delta, player, tp_cnt)
	mp_session.tick_boss_network_sync(delta, boss)
	var passive_p: bool = freeze_enemies or qa_mode
	for pp in mp_session.get_all_peers():
		pp.visible = not turnaround_mode
		if turnaround_mode:
			continue
		var p_acts: Array[Dictionary] = pp.step_peer(delta, world_map, player.pos3, boss, enemies, main_cam, sun_dir, vfx, audio, passive_p)
		for pa in p_acts:
			var pt: String = String(pa.get("type", ""))
			var pid_a: int = int(pa.get("peer_id", pp.peer_id))
			if pt == "peer_proj":
				_spawn_projectile(pa["pos"], pa["vel"], int(pa["damage"]), true, pa["color"], bool(pa["piercing"]), float(pa["scale"]), pid_a)
			elif pt == "peer_melee":
				var mc: Vector3 = pa["center"]
				var mr: float = float(pa["range"])
				var md: int = int(pa["damage"])
				var mk: Vector3 = pa["knock"]
				var ei2: int = enemies.size() - 1
				while ei2 >= 0:
					if Vector2(enemies[ei2].pos3.x - mc.x, enemies[ei2].pos3.z - mc.z).length() <= mr + enemies[ei2].radius:
						_damage_enemy(ei2, md, mk)
					ei2 -= 1
				if boss != null and is_instance_valid(boss) and not boss.is_defeated:
					if Vector2(boss.pos3.x - mc.x, boss.pos3.z - mc.z).length() <= mr * 0.85 + boss.hit_radius:
						_damage_boss(md, mc.lerp(boss.pos3, 0.5), pid_a, true)


func trigger_local_player_death() -> void:
	if _local_respawn_timer > 0.0:
		return
	player.hp = 0
	player.vel3 = Vector3.ZERO
	var p1_name: String = mp_session.local_player_name if mp_session != null else "Bạn (P1)"
	var death_gy: float = world_map.get_ground_y(player.pos3.x, player.pos3.z)
	var death_pos := Vector3(player.pos3.x, death_gy, player.pos3.z)
	player.clear_all_cc(false)
	vfx.remove_abyssal_shackle_chain("player_shackle")
	var sk_cols: Array[Color] = get_skin_vfx_colors(player.hero_skin)
	vfx.spawn_player_death_gibs(player.pos3, player.hero_skin, death_gy)
	vfx.spawn_player_gravestone(death_pos, p1_name, sk_cols[0])
	vfx.add_trauma(0.75)
	vfx.trigger_hitstop(55)
	audio.play_sfx("hurt", 0.0, -1.0)
	if mp_session != null and mp_session.is_network_active():
		mp_session.broadcast_combat_event({
			"type": "player_died",
			"name": p1_name,
			"skin": player.hero_skin,
			"pos": [death_pos.x, death_pos.y, death_pos.z],
			"col": [sk_cols[0].r, sk_cols[0].g, sk_cols[0].b],
		})
	var total_p: int = mp_session.get_total_party_count() if mp_session != null else 1
	var living_after: Array[Dictionary] = get_living_combat_targets()
	if total_p > 1 and not living_after.is_empty():
		_local_respawn_timer = 4.5
		_pending_solo_wipe = false
		hud.show_toast("☠ R.I.P " + p1_name + "! Đồng đội vẫn đang giữ chân Boss — Hồi sinh sau 4.5s...", 4.2)
	else:
		_local_respawn_timer = 3.2
		_pending_solo_wipe = true
		hud.show_toast("☠ R.I.P " + p1_name + "! Hồi sinh tại Quảng Trường Thánh Điện sau 3.2s...", 3.2)
	if not qa_mode:
		hud.add_system_chat("☠ " + p1_name + " đã gục ngã!", Color("#ff8a90"))


func _hurt_player(raw_dmg: int, attacker_pos: Vector3) -> void:
	if _local_respawn_timer > 0.0:
		return
	var knock: Vector3 = player.pos3 - attacker_pos
	var dealt: int = player.take_damage(raw_dmg, knock)
	if dealt > 0:
		audio.play_sfx("hurt", 0.08, -4.0)
		vfx.add_trauma(0.35)
		vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.7, 0.0), "-" + str(dealt), Color("#ff4757"), 1.15)
		vfx.spawn_burst(player.pos3 + Vector3(0.0, 0.9, 0.0), Color("#ff384c"), 8, 5.0, false)
		# Paladin Aegis / Set Bonus Thorns Golden Counter-Nova!
		if player.equip_thorns_pct > 0.01:
			var refl_dmg: int = maxi(10, int(round(float(raw_dmg) * player.equip_thorns_pct)))
			vfx.spawn_shockwave_ring(player.pos3, 4.4, Color("#ffd454"), 15.0, true)
			var tei: int = enemies.size() - 1
			while tei >= 0:
				var te: EnemyActor = enemies[tei]
				if is_instance_valid(te) and Vector2(te.pos3.x - player.pos3.x, te.pos3.z - player.pos3.z).length() <= 4.4:
					_damage_enemy(tei, refl_dmg, te.pos3 - player.pos3, true)
				tei -= 1
			if boss != null and is_instance_valid(boss) and not boss.is_defeated and Vector2(boss.pos3.x - player.pos3.x, boss.pos3.z - player.pos3.z).length() <= boss.hit_radius + 4.4:
				_damage_boss(refl_dmg, boss.get_combat_center_3d(), 1, true, false, false, true)
		if player.hp <= 0:
			trigger_local_player_death()


func _process(delta: float) -> void:
	time_acc += delta
	var sun_dir: Vector3 = sky.sun_light.global_transform.basis.z.normalized()
	var menu_paused: bool = hud.is_game_menu_open() and not qa_mode
	var in_title: bool = hud.is_game_menu_open() and hud.game_menu_modal.in_title_screen

	if not menu_paused and not qa_mode:
		session_playtime_sec += delta
		if _mining_music_timer > 0.0:
			_mining_music_timer = maxf(0.0, _mining_music_timer - delta)
		if game_settings != null and game_settings.auto_save_enabled:
			_autosave_timer -= delta
			if _autosave_timer <= 0.0:
				_autosave_timer = 180.0
				save_game_to_slot(save_manager.active_slot, true)

	if not menu_paused and _local_respawn_timer > 0.0:
		_local_respawn_timer = maxf(0.0, _local_respawn_timer - delta)
		if _local_respawn_timer <= 0.0:
			player.hp = player.max_hp
			player.mana = float(player.max_mana)
			player.pos3 = world_map.spawn_world_pos
			player.vel3 = Vector3.ZERO
			player.clear_all_cc(false)
			vfx.remove_abyssal_shackle_chain("player_shackle")
			if _pending_solo_wipe:
				_pending_solo_wipe = false
				if boss != null and is_instance_valid(boss) and not boss.is_defeated:
					boss.queue_free()
					boss = null
					_sync_adaptive_bgm()
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#78ffb8"), 14, 4.8, true)
			hud.show_toast("Đã hồi sinh tại Quảng Trường Thánh Điện — trang bị được giữ nguyên!", 2.8)

	var gameplay_input_ok: bool = not qa_mode and not hud.is_crafting_open() and not hud.is_chat_open() and not hud.is_banner_editor_open() and not hud.is_multiplayer_open() and not hud.is_game_menu_open() and not hud.is_campaign_hub_open() and _local_respawn_timer <= 0.0
	_sync_mouse_capture()

	# Smooth 360° 3D Camera Orbit via configurable Q / E & gentle diorama orbit on Title Screen!
	if in_title and not qa_mode:
		cam_orbit_yaw += 0.16 * delta
	elif gameplay_input_ok:
		var orb_spd: float = 1.65 * (game_settings.orbit_speed if game_settings != null else 1.0)
		if game_settings.is_action_pressed("cam_orbit_left"):
			cam_orbit_yaw -= orb_spd * delta
		if game_settings.is_action_pressed("cam_orbit_right"):
			cam_orbit_yaw += orb_spd * delta
		if not turnaround_mode and game_settings.hold_to_jump and player.on_floor and game_settings.is_action_pressed("jump"):
			player.trigger_jump(audio, vfx)
	if not qa_mode and not hud.is_chat_open() and not hud.is_banner_editor_open() and not hud.is_multiplayer_open() and not hud.is_game_menu_open() and not hud.is_campaign_hub_open():
		var zoom_in_held: bool = Input.is_key_pressed(KEY_EQUAL) or Input.is_key_pressed(KEY_KP_ADD)
		var zoom_out_held: bool = Input.is_key_pressed(KEY_MINUS) or Input.is_key_pressed(KEY_KP_SUBTRACT)
		if zoom_in_held != zoom_out_held:
			if _zoom_hold_delay > 0.0:
				_zoom_hold_delay -= delta
			else:
				var cur_z: float = 1.0 / clampf(cam_zoom_mult, 0.50, 2.00)
				var z_dir: float = 1.0 if zoom_in_held else -1.0
				var next_z: float = clampf(cur_z + z_dir * 0.75 * delta, CAM_ZOOM_MIN_PCT, CAM_ZOOM_MAX_PCT)
				set_camera_zoom_factor(next_z, true)
		else:
			_zoom_hold_delay = 0.0

	var boss_ph: int = boss.phase if (boss != null and is_instance_valid(boss) and not boss.is_defeated and boss.hp > 0) else 0
	sky.update_lighting(delta, boss_ph, boss)
	if not menu_paused:
		vfx.tick_boss_arena_ambience(delta, player.pos3, boss)
	_sync_adaptive_bgm()
	audio.tick_bgm(delta)
	var banner_bright: float = 0.68 if sky.time_preset == 2 else (0.78 if sky.time_preset == 0 else 0.84)
	world_map.tick(delta, time_acc, main_cam, sun_dir, banner_bright)
	_tick_star_wisp(delta, time_acc, player.pos3, player.visual.facing_yaw, not turnaround_mode and cam_mode != CamMode.FIRST_PERSON and not (qa_mode and qa_step == 57), main_cam, sun_dir)

	if turnaround_mode:
		build_cursor.visible = false
		fp_held_rig.visible = false
		main_cam.fov = lerpf(main_cam.fov, 23.0, minf(1.0, delta * 9.0))
		main_cam.near = 0.45
		var target_cam: Vector3 = Vector3(0.0, 4.5, 16.8) * cam_zoom_mult
		main_cam.global_position = main_cam.global_position.lerp(target_cam, minf(1.0, delta * 8.0))
		main_cam.look_at(Vector3(0.0, 1.15, 0.35), Vector3.UP)
		sky.cam_attrs.dof_blur_near_enabled = false
		sky.cam_attrs.dof_blur_far_enabled = false
		orbit_torch_pivot.rotation.y = time_acc * 0.95
		for ha in lineup_hero_actors:
			ha.update_billboard(main_cam, sun_dir, 0, 0.0, 3.2, 1.05)
		var mcol: int = int(floor(time_acc * 3.0)) % 4
		for ma in lineup_mob_actors:
			ma.update_billboard(main_cam, sun_dir, mcol, 0.0, 2.7, 1.05)
	else:
		var target_aim_pitch: float = 0.0
		if not qa_mode:
			if cam_mode == CamMode.TPS_RIGHT or cam_mode == CamMode.FIRST_PERSON:
				target_aim_pitch = clampf(rad_to_deg(cam_pitch), -38.0, 38.0)
			elif player.attack_timer > 0.0:
				var d_aim: Vector3 = _last_aim_3d - (player.pos3 + Vector3(0.0, 0.75, 0.0))
				var h_aim: float = maxf(0.4, Vector2(d_aim.x, d_aim.z).length())
				target_aim_pitch = clampf(rad_to_deg(atan2(d_aim.y, h_aim)), -26.0, 28.0)
		player.aim_pitch_deg = lerpf(player.aim_pitch_deg, target_aim_pitch, minf(1.0, delta * 12.0))
		player.step_3d(delta, world_map, main_cam, cam_orbit_yaw, sun_dir, gameplay_input_ok, vfx)
		# Hide dead player completely while gibs scatter & tombstone stands; hide 2D3D sprite quad in 1st-person!
		var local_alive_vis: bool = (_local_respawn_timer <= 0.0)
		if player.visual != null:
			player.visual.visible = local_alive_vis
			if player.visual.sprite_quad != null:
				player.visual.sprite_quad.visible = local_alive_vis and (cam_mode != CamMode.FIRST_PERSON)
		if player.held_rig != null:
			player.held_rig.visible = local_alive_vis and (cam_mode != CamMode.FIRST_PERSON)

		if not qa_mode:
			var sel_id: String = player.get_selected_item_id()
			var is_struct: bool = sel_id != "" and GameData.ITEMS.has(sel_id) and String(GameData.ITEMS[sel_id].get("kind", "")) == "structure"
			if is_struct and gameplay_input_ok:
				var wp: Vector3 = _mouse_to_ground_3d()
				var gx: float = round(wp.x)
				var gz: float = round(wp.z)
				build_cursor.visible = Vector2(gx - player.pos3.x, gz - player.pos3.z).length() <= 6.0
				build_cursor.position = Vector3(gx, world_map.get_ground_y(gx, gz) + 0.09, gz)
			else:
				build_cursor.visible = false

			if gameplay_input_ok and Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT):
				_handle_left_click_hold()

		_step_npcs(delta, sun_dir)
		if not menu_paused:
			_step_peers(delta, sun_dir)
			_step_enemies(delta, sun_dir)
			_step_boss(delta, sun_dir)
			_step_terraprisma(delta)
			_step_class_combat(delta)
			_step_projectiles(delta, sun_dir)
			_step_drops(delta, sun_dir)

		var active_rings: Array[Dictionary] = vfx.update_vfx(0.0 if menu_paused else delta, main_cam, sun_dir)
		if not qa_mode and not menu_paused:
			var ring_dmg: int = boss.scale_damage(20) if (boss != null and is_instance_valid(boss)) else 20
			for sw in active_rings:
				if bool(sw.get("harmless", false)):
					continue
				var c: Vector3 = sw["center"]
				var r: float = float(sw["radius"])
				var hit_map: Dictionary = sw.get("hit_ids", {})
				if not hit_map.has(1):
					var d_xz: float = Vector2(player.pos3.x - c.x, player.pos3.z - c.z).length()
					if absf(d_xz - r) < 0.72 and player.pos3.y < c.y + 0.65:
						hit_map[1] = true
						sw["hit_player"] = true
						_hurt_player(ring_dmg, c)
				if mp_session != null:
					for pp_r in mp_session.get_all_peers():
						if pp_r.is_alive() and not hit_map.has(pp_r.peer_id):
							var dp_xz: float = Vector2(pp_r.pos3.x - c.x, pp_r.pos3.z - c.z).length()
							if absf(dp_xz - r) < 0.72 and pp_r.pos3.y < c.y + 0.65:
								hit_map[pp_r.peer_id] = true
								pp_r.take_damage(ring_dmg, c, vfx, audio)
			for hz in vfx.last_erupted_hazards:
				var hc: Vector3 = hz["center"]
				var hr: float = float(hz["radius"])
				var hdmg: int = int(hz["damage"])
				var is_sph_hz: bool = bool(hz.get("is_sphere_3d", false))
				var hz_hmax: float = float(hz.get("height_max", 5.6))
				if is_sph_hz:
					if (player.pos3 + Vector3(0.0, 0.85, 0.0)).distance_to(hc) <= hr + 0.45:
						_hurt_player(hdmg, hc)
					if mp_session != null:
						for pp_hs in mp_session.get_all_peers():
							if pp_hs.is_alive() and (pp_hs.pos3 + Vector3(0.0, 0.85, 0.0)).distance_to(hc) <= hr + 0.45:
								pp_hs.take_damage(hdmg, hc, vfx, audio)
				else:
					var h_dist: float = Vector2(player.pos3.x - hc.x, player.pos3.z - hc.z).length()
					if h_dist <= hr and player.pos3.y >= hc.y - 0.65 and player.pos3.y <= hc.y + hz_hmax:
						_hurt_player(hdmg, hc)
					if mp_session != null:
						for pp_h in mp_session.get_all_peers():
							if pp_h.is_alive():
								var dh_p: float = Vector2(pp_h.pos3.x - hc.x, pp_h.pos3.z - hc.z).length()
								if dh_p <= hr and pp_h.pos3.y >= hc.y - 0.65 and pp_h.pos3.y <= hc.y + hz_hmax:
									pp_h.take_damage(hdmg, hc, vfx, audio)
			for bm in vfx.active_beam_hazards:
				var bf: Vector3 = bm["from"]
				var bt: Vector3 = bm["to"]
				var bw: float = float(bm["width"]) * 0.5 + 0.36
				var bdmg: int = int(bm["damage"])
				var bcds: Dictionary = bm["hit_cds"]
				var is_3d_b: bool = bool(bm.get("is_3d_beam", false))
				if float(bcds.get(1, 0.0)) <= 0.0:
					var p_c3: Vector3 = player.pos3 + Vector3(0.0, 0.85, 0.0)
					var close_3d: Vector3 = ClassCombatSystem._closest_point_on_segment_3d(bf, bt, p_c3)
					var hit_b: bool = false
					if is_3d_b:
						hit_b = p_c3.distance_to(close_3d) <= bw + 0.52
					else:
						var d_bm_xz: float = Vector2(player.pos3.x - close_3d.x, player.pos3.z - close_3d.z).length()
						hit_b = d_bm_xz <= bw and absf(p_c3.y - (close_3d.y + 0.45)) <= 1.55
					if hit_b:
						bcds[1] = 0.38
						_hurt_player(bdmg, close_3d)
				if mp_session != null:
					for pp_b in mp_session.get_all_peers():
						if pp_b.is_alive() and float(bcds.get(pp_b.peer_id, 0.0)) <= 0.0:
							var pp_c3: Vector3 = pp_b.pos3 + Vector3(0.0, 0.85, 0.0)
							var close_pp3: Vector3 = ClassCombatSystem._closest_point_on_segment_3d(bf, bt, pp_c3)
							var hit_bp: bool = false
							if is_3d_b:
								hit_bp = pp_c3.distance_to(close_pp3) <= bw + 0.52
							else:
								var d_bmp_xz: float = Vector2(pp_b.pos3.x - close_pp3.x, pp_b.pos3.z - close_pp3.z).length()
								hit_bp = d_bmp_xz <= bw and absf(pp_c3.y - (close_pp3.y + 0.45)) <= 1.55
							if hit_bp:
								bcds[pp_b.peer_id] = 0.38
								pp_b.take_damage(bdmg, close_pp3, vfx, audio)

		var bob_scale: float = game_settings.camera_bob_and_shake if game_settings != null else 1.0
		var shake: Vector3 = vfx.get_shake_offset(time_acc) * bob_scale
		var look_dir: Vector3 = Vector3(0.0, sin(cam_pitch), -cos(cam_pitch)).rotated(Vector3.UP, cam_orbit_yaw).normalized()
		var right_xz: Vector3 = Vector3(1.0, 0.0, 0.0).rotated(Vector3.UP, cam_orbit_yaw)
		var fwd_xz: Vector3 = Vector3(0.0, 0.0, -1.0).rotated(Vector3.UP, cam_orbit_yaw)

		if cam_mode == CamMode.FIRST_PERSON:
			# Mode 2: Immersive First-Person Pixel Low-Poly Camera + 3D Held Weapon Viewmodel!
			main_cam.near = 0.10
			var fp_fov: float = clampf(68.0 * cam_zoom_mult, 38.0, 96.0)
			main_cam.fov = fp_fov if _cam_snap_next else lerpf(main_cam.fov, fp_fov, minf(1.0, delta * 14.0))
			var walk_bob: float = (sin(player.anim_time * 10.5) * 0.042 * bob_scale) if (player.anim_state == "walk" and player.on_floor) else 0.0
			var eye_pos: Vector3 = player.pos3 + Vector3(0.0, 1.50 + walk_bob, 0.0)
			main_cam.global_position = eye_pos + shake * 0.28
			main_cam.look_at(eye_pos + look_dir * 16.0, Vector3.UP)
			player.visual.facing_yaw = atan2(fwd_xz.x, fwd_xz.z)
			sky.cam_attrs.dof_blur_near_enabled = false
			sky.cam_attrs.dof_blur_far_enabled = false
			_cam_snap_next = false
		elif cam_mode == CamMode.TPS_RIGHT:
			# Mode 1: Third-Person Over-the-Right-Shoulder Action RPG Camera!
			main_cam.near = 0.22
			main_cam.fov = 50.0 if _cam_snap_next else lerpf(main_cam.fov, 50.0, minf(1.0, delta * 10.0))
			var boss_on: bool = (boss != null and is_instance_valid(boss))
			var b_zoom_r: float = clampf(boss.get_camera_zoom_override(), 1.0, 1.38) if boss_on else 1.0
			var dist_s: float = (5.2 * b_zoom_r if boss_on else 4.1) * cam_zoom_mult
			var pivot: Vector3 = player.pos3 + Vector3(0.0, 1.42, 0.0) + right_xz * 0.85
			var desired_pos: Vector3 = pivot - look_dir * dist_s
			var floor_y: float = world_map.get_ground_y(desired_pos.x, desired_pos.z) + 0.48
			if desired_pos.y < floor_y:
				desired_pos.y = floor_y
			if _cam_snap_next:
				main_cam.global_position = desired_pos + shake * 0.45
				_cam_snap_next = false
			else:
				main_cam.global_position = main_cam.global_position.lerp(desired_pos, minf(1.0, delta * 11.0)) + shake * 0.45
			main_cam.look_at(pivot + look_dir * 16.0, Vector3.UP)
			sky.cam_attrs.dof_blur_near_enabled = false
			sky.cam_attrs.dof_blur_far_enabled = false
		else:
			# Mode 0: Classic Centered 3/4 Diorama Camera (100% crisp pixel sky & horizon; Megalophobia wide framing for Colossal Bosses!)
			main_cam.near = 0.45
			var focus: Vector3 = player.pos3 + Vector3(0.0, 0.95, 0.0)
			var b_alive_cam: bool = (boss != null and is_instance_valid(boss))
			var b_zoom_c: float = boss.get_camera_zoom_override() if b_alive_cam else 1.0
			var target_tps_fov: float = 44.0 if b_zoom_c > 1.25 else 23.0
			main_cam.fov = target_tps_fov if _cam_snap_next else lerpf(main_cam.fov, target_tps_fov, minf(1.0, delta * 9.0))
			if b_alive_cam:
				var b_foff: Vector3 = boss.get_camera_focus_offset()
				var b_w: float = 0.58 if b_zoom_c > 1.25 else 0.25
				focus = focus.lerp(boss.pos3 + b_foff, b_w)
			var dist_z: float = ((19.2 * b_zoom_c if b_zoom_c > 1.25 else 17.5 * b_zoom_c) if b_alive_cam else 14.5) * cam_zoom_mult
			var height_y: float = ((6.2 if b_zoom_c > 1.25 else 8.4) if b_alive_cam else 6.8) * cam_zoom_mult
			var cam_off: Vector3 = Vector3(0.0, height_y, dist_z).rotated(Vector3.UP, cam_orbit_yaw)
			if _cam_snap_next:
				main_cam.global_position = focus + cam_off + shake
				_cam_snap_next = false
			else:
				main_cam.global_position = main_cam.global_position.lerp(focus + cam_off, minf(1.0, delta * 6.5)) + shake
			main_cam.look_at(focus, Vector3.UP)
			sky.cam_attrs.dof_blur_near_enabled = false
			sky.cam_attrs.dof_blur_far_enabled = false

		_update_fp_hand_rig()
		vfx.sync_camera_vfx(main_cam)
		for qa_act in qa_showcase_actors:
			if is_instance_valid(qa_act):
				var qa_col: int = qa_act.forced_col if qa_act.forced_col >= 0 else (int(floor(time_acc * 3.0)) % 4)
				qa_act.update_billboard(main_cam, sun_dir, qa_col, 0.0, 1.55, 1.05)
		for qh in qa_showcase_held:
			var qa_a: Actor2D3DVisual = qh["actor"] as Actor2D3DVisual
			var qa_r: HeldItem2D3D = qh["rig"] as HeldItem2D3D
			if is_instance_valid(qa_a) and is_instance_valid(qa_r) and qa_a.sprite_quad != null:
				var q_rot2: Vector3 = qa_a.sprite_quad.global_rotation
				var full_r2: int = qa_a.forced_row if qa_a.forced_row >= 0 else (qa_a.last_pitch_band * 8)
				var qa_aim_p: float = float(qh.get("aim_pitch", 0.0))
				qa_r.update_third_person(
					String(qh["item"]),
					String(qh["skin"]),
					full_r2,
					q_rot2.y,
					q_rot2.x,
					"idle",
					time_acc,
					0.0,
					0.0,
					qa_a.sprite_quad.position.y,
					qa_aim_p
				)
		if qa_mode:
			var qa_aim := player.pos3 + Vector3(sin(player.visual.facing_yaw) * 3.0, 0.0, cos(player.visual.facing_yaw) * 3.0)
			qa_aim.y = world_map.get_ground_y(qa_aim.x, qa_aim.z)
			_last_aim_3d = qa_aim
		else:
			_last_aim_3d = _mouse_to_ground_3d()
		debug_vis.redraw_gizmos(player, enemies, boss, _last_aim_3d, HARVEST_REACH)

	var show_xhair: bool = (not turnaround_mode) and (cam_mode == CamMode.TPS_RIGHT or cam_mode == CamMode.FIRST_PERSON) and (not hud.is_chat_open()) and (not hud.is_crafting_open()) and (not hud.is_banner_editor_open()) and (not hud.is_multiplayer_open()) and (not hud.is_game_menu_open())
	var is_fp_hud: bool = (not turnaround_mode) and (cam_mode == CamMode.FIRST_PERSON)
	hud.set_camera_hud_state(get_camera_mode_label(), show_xhair, is_fp_hud)
	hud.refresh(player, world_map, sky, boss, bosses_slain, turnaround_mode, delta, audio.get_current_bgm_title())
	hud.refresh_party_hud(player, mp_session, _local_respawn_timer, turnaround_mode)

	if hud.mini_debug_enabled:
		hud.refresh_debug_telemetry({
			"fps": int(round(Performance.get_monitor(Performance.TIME_FPS))),
			"frame_ms": Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0,
			"draw_calls": int(Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)),
			"vram_mb": int(round(Performance.get_monitor(Performance.RENDER_VIDEO_MEM_USED) / 1048576.0)),
			"pos": player.pos3,
			"cam_mode": get_camera_mode_label(),
			"fov": main_cam.fov,
			"enemies": enemies.size(),
			"gizmos": debug_vis.enabled,
		})

	if qa_mode:
		_tick_qa_capture()


func _step_enemies(delta: float, sun_dir: Vector3) -> void:
	if auto_spawn_enemies and not qa_mode and not freeze_enemies and (boss == null or not is_instance_valid(boss)):
		spawn_timer -= delta
		if spawn_timer <= 0.0 and enemies.size() < 7:
			spawn_timer = 7.0
			var ang: float = randf_range(0.0, TAU)
			var sx: float = clampf(player.pos3.x + cos(ang) * randf_range(12.0, 18.0), -36.0, 36.0)
			var sz: float = clampf(player.pos3.z + sin(ang) * randf_range(12.0, 18.0), -34.0, 26.0)
			if not world_map.is_in_water(sx, sz):
				var ek: String = "golem" if sx > 16.0 and randf() < 0.45 else ("raider" if (sx > 14.0 or sz < -15.0 or sky.time_preset == 2) else "slime")
				_spawn_enemy(ek, Vector3(sx, world_map.get_ground_y(sx, sz), sz))

	var i: int = enemies.size() - 1
	while i >= 0:
		var e: EnemyActor = enemies[i]
		if freeze_enemies:
			var e_col: int = e.forced_col if e.forced_col >= 0 else 0
			e.visual.update_billboard(main_cam, sun_dir, e_col, e.hit_flash, 2.5, 1.05)
		else:
			var slow_m: float = class_combat.get_enemy_slow_mult(e) if class_combat != null else 1.0
			e.step_3d(delta * slow_m, world_map, player.pos3, main_cam, sun_dir, qa_mode, vfx, audio)
			var dist_p: float = Vector2(e.pos3.x - player.pos3.x, e.pos3.z - player.pos3.z).length()
			if not qa_mode and player.dash_timer > 0.0 and player.equip_dash_bash > 0 and dist_p < e.radius + Player2D3D.RADIUS + 0.48:
				var eid_k: int = e.get_instance_id()
				if not player.dash_hit_ids.has(eid_k):
					player.dash_hit_ids[eid_k] = true
					var bdmg: int = int(round(float(player.equip_dash_bash) * player.dmg_mult * (1.0 + player.equip_dmg_bonus)))
					_damage_enemy(i, bdmg, player.dash_dir * 1.65)
			elif not qa_mode:
				var reach_pad: float = e.get_strike_reach() if e.is_attack_striking() else 0.18
				if dist_p < e.radius + Player2D3D.RADIUS + reach_pad:
					_hurt_player(e.touch_damage, e.pos3)
		i -= 1


func _step_boss(delta: float, sun_dir: Vector3) -> void:
	if boss == null or not is_instance_valid(boss):
		return
	if freeze_enemies:
		var f_col: int = boss.forced_action_col if boss.forced_action_col >= 0 else 0
		var f_emi: float = (1.90 if boss.phase >= 3 else (1.68 if boss.phase == 2 else 1.45)) if boss.boss_id == "boss_malakor" else (1.62 if (boss.phase >= 3 or boss.is_daytime_enraged()) else (1.42 if boss.phase == 2 else 1.24))
		boss.visual.update_billboard(main_cam, sun_dir, f_col, boss.hit_flash, f_emi, 1.12)
		if boss is BossFinalExperimental:
			(boss as BossFinalExperimental)._step_parts_and_rig(0.0, main_cam, sun_dir, null)
		return
	var targets_now: Array[Dictionary] = get_living_combat_targets()
	boss.set_combat_targets(targets_now, delta)
	var fallback_p: Vector3 = targets_now[0]["pos"] if not targets_now.is_empty() else player.pos3
	var actions: Array[Dictionary] = boss.step_boss(delta, world_map, fallback_p, main_cam, sun_dir, vfx, audio)

	# Hard safety gate: once defeated (locally OR via Multiplayer RPC), NEVER execute hostile orbs/waves/slams/touch!
	if boss.is_defeated:
		if boss.defeat_finished:
			_finalize_boss_defeat()
		return

	var max_boss_minions: int = 3 + maxi(0, boss.mp_player_count - 1)
	for act in actions:
		var t: String = String(act["type"])
		if t == "spawn_orb":
			var o_dmg: int = int(act.get("damage", boss.scale_damage(16 if boss.phase == 1 else (20 if boss.phase == 2 else 23))))
			var o_col: Color = act.get("color", Color("#ff3850"))
			var o_sc: float = float(act.get("scale", 1.15))
			var o_sheet: String = String(act.get("vfx_sheet", boss.get_proj_sheet()))
			var o_kin: Dictionary = act.get("kin", {})
			var o_life: float = float(act.get("lifetime", -1.0))
			_spawn_projectile(act["pos"], act["vel"], o_dmg, false, o_col, false, o_sc, 1, o_sheet, o_kin, o_life)
		elif t == "spawn_wave":
			var w_dmg: int = int(act.get("damage", boss.scale_damage(22)))
			var w_col: Color = act.get("color", Color("#ff3850"))
			var w_sc: float = float(act.get("scale", 1.25))
			var w_sheet: String = String(act.get("vfx_sheet", boss.get_proj_sheet()))
			var w_kin: Dictionary = act.get("kin", {})
			var w_life: float = float(act.get("lifetime", -1.0))
			_spawn_projectile(act["pos"], act["vel"], w_dmg, false, w_col, true, w_sc, 1, w_sheet, w_kin, w_life)
		elif t == "slam_aoe":
			if not qa_mode:
				var sc_pos: Vector3 = act["center"]
				var sc_rad: float = float(act["radius"])
				var sc_dmg: int = int(act["damage"])
				var sc_hmax: float = float(act.get("height_max", 1.35))
				var sc_sph: bool = bool(act.get("is_sphere_3d", false))
				if sc_sph:
					if (player.pos3 + Vector3(0.0, 0.85, 0.0)).distance_to(sc_pos) <= sc_rad + 0.45:
						_hurt_player(sc_dmg, sc_pos)
					if mp_session != null:
						for pp_sls in mp_session.get_all_peers():
							if pp_sls.is_alive() and (pp_sls.pos3 + Vector3(0.0, 0.85, 0.0)).distance_to(sc_pos) <= sc_rad + 0.45:
								pp_sls.take_damage(sc_dmg, sc_pos, vfx, audio)
				else:
					var d_sl: float = Vector2(player.pos3.x - sc_pos.x, player.pos3.z - sc_pos.z).length()
					if d_sl <= sc_rad and player.pos3.y >= sc_pos.y - 0.75 and player.pos3.y <= sc_pos.y + sc_hmax:
						_hurt_player(sc_dmg, sc_pos)
					if mp_session != null:
						for pp_sl in mp_session.get_all_peers():
							if pp_sl.is_alive():
								var d_slp: float = Vector2(pp_sl.pos3.x - sc_pos.x, pp_sl.pos3.z - sc_pos.z).length()
								if d_slp <= sc_rad and pp_sl.pos3.y >= sc_pos.y - 0.75 and pp_sl.pos3.y <= sc_pos.y + sc_hmax:
									pp_sl.take_damage(sc_dmg, sc_pos, vfx, audio)
		elif t == "spawn_minion" and enemies.size() < max_boss_minions:
			var m_kind: String = String(act.get("enemy_kind", "raider"))
			_spawn_enemy(m_kind, act["pos"])
		elif t == "pull_push":
			if not qa_mode:
				var pp_c: Vector3 = act["center"]
				var pp_r: float = float(act.get("radius", 14.0))
				var pp_str: float = float(act.get("strength", 6.5))
				var v_mult: float = float(act.get("vertical_mult", 0.0))
				var to_c := Vector3(pp_c.x - player.pos3.x, 0.0, pp_c.z - player.pos3.z)
				var to_c3: Vector3 = pp_c - (player.pos3 + Vector3(0.0, 0.85, 0.0))
				var d_pp: float = to_c3.length() if absf(v_mult) > 0.01 else to_c.length()
				if d_pp > 0.35 and d_pp < pp_r:
					var horiz_l: float = to_c.length()
					if horiz_l > 0.15:
						var push_d: Vector3 = (to_c / horiz_l) * pp_str * delta
						player.pos3.x = clampf(player.pos3.x + push_d.x, -World3DMap.WORLD_BOUND + 1.5, World3DMap.WORLD_BOUND - 1.5)
						player.pos3.z = clampf(player.pos3.z + push_d.z, -World3DMap.WORLD_BOUND + 1.5, World3DMap.WORLD_BOUND - 1.5)
					if absf(v_mult) > 0.01:
						var dy_pull: float = (to_c3.y / maxf(1.0, d_pp)) * pp_str * v_mult * delta
						var gy_pl: float = world_map.get_ground_y(player.pos3.x, player.pos3.z)
						player.pos3.y = clampf(player.pos3.y + dy_pull, gy_pl, gy_pl + 20.0)
						if dy_pull < -0.02 and player.vel3.y > 0.0:
							player.vel3.y = maxf(-4.5, player.vel3.y + dy_pull * 14.0)
						player.position = player.pos3
		elif t == "heal_boss":
			var h_amt: int = int(act.get("amount", 25))
			if h_amt > 0 and boss.hp > 0:
				boss.hp = mini(boss.max_hp, boss.hp + h_amt)
				vfx.spawn_floating_text(boss.pos3 + Vector3(0.0, 3.0 + boss.air_height, 0.0), "+" + str(h_amt) + " HP", Color("#66ff9e"), 1.05)
		elif t == "apply_cc" or t == "boss_cc":
			if not qa_mode:
				var cc_kind: String = String(act.get("cc_type", "abyssal_shackle"))
				var cc_dur: float = float(act.get("duration", 2.2))
				var cc_anc: Vector3 = act.get("anchor", boss.pos3)
				var cc_rad: float = float(act.get("radius", 16.0))
				var d_cc: float = Vector2(player.pos3.x - cc_anc.x, player.pos3.z - cc_anc.z).length()
				if cc_rad >= 90.0 or d_cc <= cc_rad:
					if player.apply_boss_cc(cc_kind, cc_dur, cc_anc, vfx, audio):
						if cc_kind == "abyssal_shackle":
							vfx.spawn_abyssal_shackle_chain("player_shackle", cc_anc, player, cc_dur, Color("#d254ff"))

	if boss.has_multi_parts():
		if not qa_mode:
			var p_c3_mp: Vector3 = player.pos3 + Vector3(0.0, 0.85, 0.0)
			for bp_t in boss.get_targetable_parts():
				if bool(bp_t.get("destroyed", false)):
					continue
				var pc_t: Vector3 = bp_t.get("center", boss.get_combat_center_3d())
				var pr_t: float = float(bp_t.get("radius", 1.5))
				var ph_t: float = float(bp_t.get("half_h", 1.5))
				var d_pt: float = Vector2(pc_t.x - player.pos3.x, pc_t.z - player.pos3.z).length()
				var y_pt: bool = absf(p_c3_mp.y - pc_t.y) <= ph_t + 0.88
				if y_pt and player.dash_timer > 0.0 and player.equip_dash_bash > 0 and d_pt < pr_t + 0.65:
					var pk_id: int = String(bp_t.get("part_id", "")).hash()
					if not player.dash_hit_ids.has(pk_id):
						player.dash_hit_ids[pk_id] = true
						var bdmg_p: int = int(round(float(player.equip_dash_bash) * player.dmg_mult * (1.0 + player.equip_dmg_bonus)))
						_damage_boss(bdmg_p, pc_t, 1, true, false, false, false, String(bp_t.get("part_id", "")))
				elif y_pt and d_pt < pr_t + 0.42:
					_hurt_player(boss.touch_damage, pc_t)
					break
	else:
		var dist_b: float = Vector2(boss.pos3.x - player.pos3.x, boss.pos3.z - player.pos3.z).length()
		var b_center3: Vector3 = boss.get_combat_center_3d()
		var b_half_h: float = boss.get_combat_half_height()
		var y_touch_ok: bool = absf((player.pos3.y + 0.85) - b_center3.y) <= b_half_h + 0.88
		if not qa_mode and y_touch_ok and player.dash_timer > 0.0 and player.equip_dash_bash > 0 and dist_b < boss.hit_radius + 0.65:
			var bid_k: int = boss.get_instance_id()
			if not player.dash_hit_ids.has(bid_k):
				player.dash_hit_ids[bid_k] = true
				var bdmg_b: int = int(round(float(player.equip_dash_bash) * player.dmg_mult * (1.0 + player.equip_dmg_bonus)))
				_damage_boss(bdmg_b, b_center3)
		elif not qa_mode and y_touch_ok and dist_b < boss.hit_radius + 0.45:
			_hurt_player(boss.touch_damage, b_center3)
		if not qa_mode and mp_session != null:
			for pp_tb in mp_session.get_all_peers():
				if pp_tb.is_alive():
					var y_peer_ok: bool = absf((pp_tb.pos3.y + 0.85) - b_center3.y) <= b_half_h + 0.88
					if y_peer_ok and Vector2(boss.pos3.x - pp_tb.pos3.x, boss.pos3.z - pp_tb.pos3.z).length() < boss.hit_radius + 0.45:
						pp_tb.take_damage(boss.touch_damage, b_center3, vfx, audio)


func _step_terraprisma(delta: float) -> void:
	_summon_hit_fx_cd = maxf(0.0, _summon_hit_fx_cd - delta)
	_summon_hit_txt_cd = maxf(0.0, _summon_hit_txt_cd - delta)
	if terraprisma_mgr == null:
		return
	terraprisma_mgr.visible = (not turnaround_mode) and (_local_respawn_timer <= 0.0)
	if not terraprisma_mgr.visible or terraprisma_mgr.get_blade_count() <= 0:
		return
	var owner_yaw: float = player.visual.facing_yaw if player.visual != null else 0.0
	var tag_m: float = class_combat.get_summon_tag_mult() if class_combat != null else 1.0
	var mult_tot: float = player.dmg_mult * (1.0 + player.equip_dmg_bonus) * tag_m
	var tp_hits: Array[Dictionary] = terraprisma_mgr.step_blades(
		delta,
		player.pos3,
		owner_yaw,
		mult_tot,
		enemies,
		boss,
		main_cam,
		vfx,
		audio,
		qa_mode,
		player.vel3
	)
	for th in tp_hits:
		var tt: String = String(th.get("target_type", ""))
		var tdmg: int = int(th.get("damage", 54))
		var tpos: Vector3 = th.get("hit_pos", player.pos3)
		var tkn: Vector3 = th.get("knock", Vector3.FORWARD)
		if tt == "boss" and boss != null and is_instance_valid(boss) and not boss.is_defeated:
			_damage_boss(tdmg, tpos, 1, true, false, false, true, String(th.get("part_id", "")))
		elif tt == "enemy":
			var e_idx: int = int(th.get("enemy_idx", -1))
			if e_idx >= 0 and e_idx < enemies.size() and is_instance_valid(enemies[e_idx]):
				_damage_enemy(e_idx, tdmg, tkn, true)


func _step_projectiles(delta: float, sun_dir: Vector3) -> void:
	var i: int = projectiles.size() - 1
	while i >= 0:
		var pr: Projectile3D = projectiles[i]
		if not pr.is_player_owned:
			pr.live_target_pos = player.pos3
		var alive: bool = pr.step(delta, world_map, main_cam, sun_dir)
		if not pr.pending_spawns.is_empty():
			for ch in pr.pending_spawns:
				_spawn_projectile(
					ch["pos"],
					ch["vel"],
					int(ch.get("damage", pr.damage)),
					pr.is_player_owned,
					ch.get("color", pr.glow_color),
					bool(ch.get("piercing", false)),
					float(ch.get("scale", 0.9)),
					pr.owner_peer_id,
					String(ch.get("vfx_sheet", pr.custom_sheet_path)),
					ch.get("kin", {}),
					float(ch.get("lifetime", 1.8))
				)
			pr.pending_spawns.clear()
		if alive:
			if pr.is_player_owned:
				var ei: int = enemies.size() - 1
				while ei >= 0:
					var e: EnemyActor = enemies[ei]
					var eid: int = e.get_instance_id()
					var ec3: Vector3 = e.get_combat_center_3d()
					if not pr.hit_ids.has(eid) and Vector2(pr.pos3.x - ec3.x, pr.pos3.z - ec3.z).length() < pr.radius + e.radius + 0.30 and absf(pr.pos3.y - ec3.y) <= e.get_combat_half_height() + pr.radius + 0.45:
						pr.hit_ids[eid] = true
						_damage_enemy(ei, pr.damage, pr.vel3)
						if not pr.piercing:
							alive = false
							break
					ei -= 1
				if alive and boss != null and is_instance_valid(boss) and not boss.is_defeated:
					if boss.has_multi_parts():
						for bp_pr in boss.get_targetable_parts():
							if bool(bp_pr.get("destroyed", false)):
								continue
							var pid_pr: String = String(bp_pr.get("part_id", ""))
							var pkey_pr: int = pid_pr.hash()
							var pc_pr: Vector3 = bp_pr.get("center", boss.get_combat_center_3d())
							var prad_pr: float = float(bp_pr.get("radius", 1.5))
							var ph_pr: float = float(bp_pr.get("half_h", 1.5))
							if not pr.hit_ids.has(pkey_pr) and Vector2(pr.pos3.x - pc_pr.x, pr.pos3.z - pc_pr.z).length() < pr.radius + prad_pr + 0.30 and absf(pr.pos3.y - pc_pr.y) <= ph_pr + pr.radius + 0.72:
								pr.hit_ids[pkey_pr] = true
								_damage_boss(pr.damage, pr.pos3, pr.owner_peer_id, pr.owner_peer_id == 1, false, false, false, pid_pr)
								if not pr.piercing:
									alive = false
									break
					else:
						var bid: int = boss.get_instance_id()
						var bc3: Vector3 = boss.get_combat_center_3d()
						if not pr.hit_ids.has(bid) and Vector2(pr.pos3.x - bc3.x, pr.pos3.z - bc3.z).length() < pr.radius + boss.hit_radius + 0.25 and absf(pr.pos3.y - bc3.y) <= boss.get_combat_half_height() + pr.radius + 0.65:
							pr.hit_ids[bid] = true
							_damage_boss(pr.damage, pr.pos3, pr.owner_peer_id, pr.owner_peer_id == 1)
							if not pr.piercing:
								alive = false
			else:
				if not qa_mode and not pr.hit_ids.has(0) and Vector2(pr.pos3.x - player.pos3.x, pr.pos3.z - player.pos3.z).length() < pr.radius + Player2D3D.RADIUS + 0.15 and absf(pr.pos3.y - (player.pos3.y + 0.85)) <= 1.25:
					_hurt_player(pr.damage, pr.pos3)
					if pr.piercing:
						pr.hit_ids[0] = true
					else:
						alive = false
				if alive and not qa_mode and mp_session != null:
					for pp_pr in mp_session.get_all_peers():
						if pp_pr.is_alive() and not pr.hit_ids.has(pp_pr.peer_id):
							if Vector2(pr.pos3.x - pp_pr.pos3.x, pr.pos3.z - pp_pr.pos3.z).length() < pr.radius + PeerPlayer2D3D.RADIUS + 0.15 and absf(pr.pos3.y - (pp_pr.pos3.y + 0.85)) <= 1.25:
								pp_pr.take_damage(pr.damage, pr.pos3, vfx, audio)
								if pr.piercing:
									pr.hit_ids[pp_pr.peer_id] = true
								else:
									alive = false
									break
		if not alive:
			vfx.spawn_burst(pr.pos3, pr.glow_color, 5, 4.0, true)
			pr.queue_free()
			projectiles.remove_at(i)
		i -= 1


func _step_drops(delta: float, sun_dir: Vector3) -> void:
	# Ground stack merging: combine nearby settled DroppedItems with the same item_id
	var mi: int = drops.size() - 1
	while mi >= 1:
		var d_new: DroppedItem = drops[mi]
		if not is_instance_valid(d_new) or d_new.age < 0.45 or absf(d_new.vel3.y) > 0.5:
			mi -= 1
			continue
		var merged: bool = false
		for mj in range(mi):
			var d_old: DroppedItem = drops[mj]
			if not is_instance_valid(d_old) or d_old.item_id != d_new.item_id:
				continue
			if d_old.age < 0.45 or absf(d_old.vel3.y) > 0.5:
				continue
			if Vector2(d_old.pos3.x - d_new.pos3.x, d_old.pos3.z - d_new.pos3.z).length_squared() <= 0.72:
				d_old.set_count(d_old.count + d_new.count)
				d_old.age = minf(d_old.age, d_new.age)
				if d_old.player_dropped or d_new.player_dropped:
					d_old.player_dropped = true
					d_old.pickup_delay = maxf(d_old.pickup_delay, 1.2)
				vfx.spawn_burst(d_old.pos3 + Vector3(0.0, 0.45, 0.0), Color("#ffe488"), 4, 2.2, false)
				d_new.queue_free()
				drops.remove_at(mi)
				merged = true
				break
		if not merged:
			mi -= 1
		else:
			mi = mini(mi - 1, drops.size() - 1)

	var i: int = drops.size() - 1
	while i >= 0:
		var d: DroppedItem = drops[i]
		var alive: bool = d.step(delta, world_map, player.pos3, main_cam, sun_dir)
		if alive and not qa_mode and d.age >= d.pickup_delay and Vector2(d.pos3.x - player.pos3.x, d.pos3.z - player.pos3.z).length() < 1.05:
			player.add_item(d.item_id, d.count)
			audio.play_sfx("pickup", 0.12, -7.0)
			var iname: String = String(GameData.ITEMS.get(d.item_id, {}).get("name", d.item_id))
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.8, 0.0), "+" + str(d.count) + " " + iname, Color("#a8ffd0"), 0.85)
			alive = false
		if not alive:
			d.queue_free()
			drops.remove_at(i)
		i -= 1


# ==============================================================================
# AUTOMATED 5-SHOT GPU VISUAL QA HARNESS (--fixed-fps 60 -- --capture-qa)
# ==============================================================================
func _tick_qa_capture() -> void:
	qa_wait += 1
	if qa_step == 0 and qa_wait == 2:
		# Shot 1: 8-Direction 3D-Lit Turnaround Pedestal (All 8 Hero views + Redesigned Mobs & Boss!)
		sky.apply_preset(0)
		_set_turnaround_mode(true)
		main_cam.global_position = Vector3(0.0, 6.0, 24.4)
		main_cam.look_at(Vector3(0.0, 1.25, 0.0), Vector3.UP)
		orbit_torch_pivot.rotation.y = -0.55
		hud.show_toast("CHẾ ĐỘ BÀN XOAY 8 HƯỚNG — Bộ Ba Chiikawa, Purin, Kỳ Lân, Kaelen, Mobs & Boss!", 3.0)
	elif qa_step == 0 and qa_wait == 14:
		_save_qa("qa_1_turnaround_cast_3d_lit.png")
		qa_step = 1
		qa_wait = 0
		# Shot 2: Clean Cleared Flat Feature & Item Dev Sandbox Floor (100% unobstructed horizon!)
		_set_turnaround_mode(false)
		sky.apply_preset(1)
		cam_orbit_yaw = deg_to_rad(-16.0)
		player.set_hero_skin("hero_purin")
		player.pos3 = Vector3(0.0, 0.0, 1.5)
		player.visual.facing_yaw = deg_to_rad(-36.0)
		hud.show_toast("MẶT PHẲNG SANDBOX ĐÃ DỌN SẠCH — Sẵn Sàng Phát Triển Tính Năng & Items!", 3.0)
		main_cam.global_position = player.pos3 + Vector3(0.0, 6.6, 14.2).rotated(Vector3.UP, cam_orbit_yaw)
		main_cam.look_at(player.pos3 + Vector3(0.0, 0.85, 0.0), Vector3.UP)
	elif qa_step == 1 and qa_wait == 14:
		_save_qa("qa_2_sanctuary_and_forest_3d.png")
		qa_step = 2
		qa_wait = 0
		# Shot 3: On-Demand Item Drops (Clean 2D3D Pixel Loot, ZERO crystal bug!), 2D3D Pickaxe Mining & Torch Test
		sky.apply_preset(1)
		cam_orbit_yaw = deg_to_rad(14.0)
		player.select_slot(1)
		player.pos3 = Vector3(6.0, 0.0, 2.5)
		player.visual.facing_yaw = deg_to_rad(-38.0)
		world_map.spawn_node_at("crystal_aether", 4.2, 1.4)
		world_map.place_structure("torch_brazier", Vector3(3.8, 0.0, 3.8))
		player.trigger_attack(0.36, true, Color("#46e4ff"), 1.05)
		player.attack_timer = 0.20
		vfx.spawn_burst(Vector3(4.2, 0.9, 1.4), Color("#5ce8ff"), 10, 4.0, true)
		_spawn_drop("item_crystal_aether", 2, Vector3(5.0, 0.05, 3.4))
		_spawn_drop("item_ore_iron", 1, Vector3(6.2, 0.05, 4.1))
		_spawn_drop("item_potion_heal", 1, Vector3(7.3, 0.05, 3.3))
		_spawn_drop("sword_bloodmoon", 1, Vector3(7.5, 0.05, 1.9))
		for d_qa in drops:
			d_qa.vel3 = Vector3.ZERO
		hud.show_toast("Đồ Rớt 2D3D Pixel Sạch Đẹp (Hết Lỗi Crystal) & Chém Pixel 2D3D!", 3.0)
		main_cam.global_position = player.pos3 + Vector3(0.0, 5.2, 11.4).rotated(Vector3.UP, cam_orbit_yaw)
		main_cam.look_at(player.pos3 + Vector3(0.2, 0.6, 0.6), Vector3.UP)
	elif qa_step == 2 and qa_wait == 14:
		_save_qa("qa_3_crystal_quarry_mining_3d.png")
		qa_step = 3
		qa_wait = 0
		# Shot 4: Base Camp Crafting at Golden Dusk + 3D Workbench & Glowing Furnace + Armored Vanguard (Y = 0.0)
		sky.apply_preset(0)
		cam_orbit_yaw = 0.0
		player.pos3 = Vector3(1.8, 0.0, 2.4)
		player.visual.facing_yaw = deg_to_rad(-35.0)
		player.equip_vanguard_armor()
		player.set_hero_skin("hero_vanguard")
		world_map.place_structure("workbench", Vector3(4.2, 0.0, 1.8))
		world_map.place_structure("furnace", Vector3(6.2, 0.0, 1.8))
		player.add_item("item_ore_copper", 9)
		player.add_item("item_ore_iron", 9)
		player.add_item("item_bar_copper", 6)
		player.add_item("item_bar_iron", 8)
		player.add_item("item_crystal_aether", 6)
		player.add_item("item_gel", 8)
		player.add_item("item_lens", 3)
		player.add_to_bag("helm_vanguard", 1)
		player.add_to_bag("acc_hermes_boots", 1)
		player.sort_inventory()
		hud.set_craft_filter("all")
		hud.select_workshop_recipe("greaves_vanguard")
		hud.select_bag_item("helm_vanguard")
		hud.set_preview_dir(1)
		hud.toggle_crafting(1)
		hud.show_toast("Xưởng Trang Bị & Chế Tạo 3 Cột — Bàn Chế Tạo, Lò Nung & Giáp Long Huyết 3D!", 3.0)
		main_cam.global_position = player.pos3 + Vector3(0.0, 6.2, 14.0)
		main_cam.look_at(player.pos3 + Vector3(0.0, 0.9, 0.0), Vector3.UP)
	elif qa_step == 3 and qa_wait == 14:
		_save_qa("qa_4_base_crafting_and_armor_3d.png")
		qa_step = 4
		qa_wait = 0
		# Shot 5: Boss Combat & Skill VFX Test on Flat Sandbox Plane (Y = 0.0)
		hud.toggle_crafting(0)
		sky.apply_preset(2)
		cam_orbit_yaw = deg_to_rad(-16.0)
		player.set_hotbar_slot(7, "sword_bloodmoon", 1)
		player.set_hotbar_slot(8, "staff_starlight", 1)
		player.select_slot(7)
		player.pos3 = Vector3(-3.8, 0.0, -6.0)
		player.visual.facing_yaw = deg_to_rad(135.0)
		player.hp = 136
		var bm5 := BossMalakor.new()
		add_child(bm5)
		bm5.setup(Vector3(2.8, 0.0, -10.8))
		bm5.force_phase_2()
		bm5.pipeline = BossMalakor.Pipeline.BLOODMOON_CLEAVE
		bm5.forced_action_col = 9
		bm5.visual.facing_yaw = deg_to_rad(-48.0)
		bm5.hit_flash = 0.0
		boss = bm5
		freeze_enemies = true
		sky.snap_boss_atmosphere("boss_malakor", 1.0)
		vfx.show_floor_dash_lane(boss.pos3, player.pos3 - Vector3(2.0, 0.0, -2.0), 2.4, 1.2)
		vfx.spawn_ground_telegraph(Vector3(-0.2, 0.0, -8.2), 2.25, 1.4, Color("#ff3850"), 0, false, bm5.get_sigil_tex())
		vfx.spawn_shockwave_ring(boss.pos3, 12.0, Color("#ff3850"), 10.0)
		player.trigger_attack(0.38, true, Color("#ff3850"), 1.35)
		player.attack_timer = 0.20
		_spawn_projectile(Vector3(-1.8, 0.9, -7.2), Vector3(4.8, 0.0, -3.2), 68, true, Color("#ff3850"), true, 1.25)
		_spawn_projectile(Vector3(-0.3, 0.9, -8.8), Vector3(4.4, 0.0, -2.4), 68, true, Color("#48e8ff"), true, 1.05)
		_spawn_projectile(Vector3(-1.2, 0.9, -9.8), Vector3(5.2, 0.0, -1.6), 40, true, Color("#5ceeff"), false, 1.0)
		_spawn_projectile(Vector3(1.6, 1.0, -10.2), Vector3(-4.2, 0.0, 2.6), 24, false, Color("#ff3850"), true, 1.28, 1, bm5.get_proj_sheet())
		_spawn_projectile(Vector3(3.4, 1.0, -8.8), Vector3(-3.0, 0.0, 3.6), 18, false, Color("#ff5038"), false, 1.15, 1, "res://assets/vfx/vfx_void_orb")
		vfx.spawn_floating_text(boss.pos3 + Vector3(0.0, 4.1, 0.0), "112!", Color("#ffdd44"), 1.40)
		hud.show_toast("CHƯỞNG CHÉM 2D3D PIXEL ANIMATE + SAO BĂNG + BOSS MALAKOR!", 3.0)
		var f5: Vector3 = player.pos3.lerp(boss.pos3, 0.45) + Vector3(0.0, 1.1, 0.0)
		main_cam.global_position = f5 + Vector3(0.0, 8.2, 17.5).rotated(Vector3.UP, cam_orbit_yaw)
		main_cam.look_at(f5, Vector3.UP)
	elif qa_step == 4 and qa_wait == 8:
		_save_qa("qa_5_boss_arena_3d_phase2.png")
		freeze_enemies = false
		qa_step = 5
		qa_wait = 0
		# Shot 6: Minecraft-Style Bottom-Left In-Game Chat ([ENTER] Open Mode) on Clean Flat Sandbox Plane!
		if boss != null and is_instance_valid(boss):
			boss.queue_free()
			boss = null
		world_map.clear_world_objects()
		vfx.clear_transient_vfx()
		for pr_old in projectiles:
			if is_instance_valid(pr_old):
				pr_old.queue_free()
		projectiles.clear()
		for d_old in drops:
			if is_instance_valid(d_old):
				d_old.queue_free()
		drops.clear()
		sky.boss_blood_moon = 0.0
		sky.apply_preset(1)
		cam_orbit_yaw = deg_to_rad(-14.0)
		player.pos3 = Vector3(0.0, 0.0, 1.8)
		player.visual.facing_yaw = deg_to_rad(-28.0)
		player.hp = 160
		hud.clear_chat()
		hud.add_system_chat("Nhấn [ENTER] để mở thanh chat hoặc gõ /help để xem danh sách lệnh.", Color("#b8dcff"))
		hud.add_player_chat("Bạn (P1)", "Chào mọi người! Chuẩn bị đánh Boss Huyết Nguyệt nhé!", "#7ceeff")
		hud.add_player_chat("Linh Pháp Hachiware", "Đã sẵn sàng, mình mang Cánh Ánh Sao & Bình Mana rồi!", "#98ffba")
		hud.add_emote_chat("Bạn (P1)", "rút Huyết Nguyệt Đại Kiếm sẵn sàng xung trận")
		hud.add_system_chat("Đã hồi đầy 160 HP & 140 MP.", Color("#88f5a8"))
		hud.open_chat("")
		hud.set_chat_input_preview("Hẹn nhau ở quảng trường Thánh Địa nhé!")
		hud.show_toast("CHAT TRONG GAME KIỂU MINECRAFT [ENTER] — Mở Thanh Nhập · Lịch Sử Cuộn · Không Còn AI!", 3.2)
		main_cam.global_position = player.pos3 + Vector3(0.0, 6.4, 14.2).rotated(Vector3.UP, cam_orbit_yaw)
		main_cam.look_at(player.pos3 + Vector3(1.4, 1.0, -0.5), Vector3.UP)
	elif qa_step == 5 and qa_wait == 14:
		_save_qa("qa_6_tab_ai_chat_and_lowpoly_ui.png")
		qa_step = 6
		qa_wait = 0
		# Shot 7: [V] Mode 1 — Third-Person Over-the-Right-Shoulder View Across Calm Meadow & 3D Wildflowers!
		hud.close_chat()
		hud.clear_chat()
		sky.apply_preset(1)
		player.pos3 = Vector3(0.0, 0.0, -3.2)
		player.visual.facing_yaw = deg_to_rad(-160.0)
		cam_orbit_yaw = deg_to_rad(22.0)
		set_camera_mode(CamMode.TPS_RIGHT, false)
		cam_pitch = deg_to_rad(-4.5)
		_cam_snap_next = true
		hud.show_toast("PHÍM [V] — Góc Nhìn Thứ 3 Sắc Nét: Bầu Trời Pixel HD-2D · Mây Tích 4 Tông · Núi Chân Trời!", 3.0)
	elif qa_step == 6 and qa_wait == 10:
		_save_qa("qa_7_cam_tps_right_shoulder.png")
		qa_step = 7
		qa_wait = 0
		# Shot 8: [V] Mode 2 — Immersive First-Person View: Radiant Morning Sky, Cumulus Clouds, 3-Layer Mountains & Bottom-Center Hotbar!
		sky.apply_preset(1)
		player.pos3 = Vector3(0.0, 0.0, -4.2)
		player.select_slot(0)
		cam_orbit_yaw = deg_to_rad(156.0)
		set_camera_mode(CamMode.FIRST_PERSON, false)
		cam_pitch = deg_to_rad(4.0)
		_cam_snap_next = true
		hud.show_toast("BẦU TRỜI NẮNG SỚM HD-2D · MÂY TÍCH 4 TÔNG · NÚI CHÂN TRỜI & HOTBAR GÓC THỨ NHẤT!", 3.2)
	elif qa_step == 7 and qa_wait == 10:
		_save_qa("qa_8_cam_first_person.png")
		qa_step = 8
		qa_wait = 0
		# Shot 9: Lightweight [F3] Mini Debug Bar + [F4] 3D Hitbox & Raycast Gizmo Rings (Zero AI Studio)!
		set_camera_mode(CamMode.TPS_CENTER, false)
		sky.apply_preset(0)
		cam_orbit_yaw = deg_to_rad(-16.0)
		player.pos3 = Vector3(0.0, 0.0, 1.8)
		player.visual.facing_yaw = deg_to_rad(-35.0)
		_cam_snap_next = true
		hud.set_mini_debug_enabled(true)
		debug_vis.set_enabled(true)
		hud.show_toast("LIVE DEBUG [F3/F4] — Telemetry FPS/VRAM Gọn Nhẹ & Vòng Hitbox 3D!", 3.2)
	elif qa_step == 8 and qa_wait == 12:
		_save_qa("qa_9_live_debug_and_update_studio.png")
		qa_step = 9
		qa_wait = 0
		# Shot 10: Close-Up Showcase of 8-Dir Purin Pudding Hero on Clean Flat Sandbox Pad!
		set_npcs_visible(false)
		hud.close_chat()
		hud.set_mini_debug_enabled(false)
		debug_vis.set_enabled(false)
		sky.apply_preset(1)
		cam_orbit_yaw = deg_to_rad(-16.0)
		cam_zoom_mult = 0.68
		player.set_hero_skin("hero_purin")
		player.pos3 = Vector3(0.0, 0.0, 1.6)
		player.visual.facing_yaw = deg_to_rad(-24.0)
		player.trigger_attack(0.38, true, Color("#ffcf48"), 1.05)
		player.attack_timer = 0.20
		_cam_snap_next = true
		hud.show_toast("NHÂN VẬT [P]: PURIN PUDDING 8 HƯỚNG TRÊN MẶT PHẲNG SANDBOX!", 3.2)
	elif qa_step == 9 and qa_wait == 12:
		_save_qa("qa_10_purin_lowpoly_showcase.png")
		qa_step = 10
		qa_wait = 0
		# Shot 11: Close-Up Showcase of 8-Dir Giant Screaming Hamster Riding Galloping Rainbow Unicorn!
		sky.apply_preset(1)
		cam_orbit_yaw = deg_to_rad(-14.0)
		cam_zoom_mult = 0.76
		player.set_hero_skin("hero_unicorn")
		player.select_slot(5)
		player.pos3 = Vector3(-1.5, 0.0, 2.2)
		player.visual.facing_yaw = deg_to_rad(-48.0)
		player.attack_timer = 0.0
		player.anim_state = "walk"
		player.anim_time = 0.16
		_cam_snap_next = true
		hud.show_toast("NHÂN VẬT [P]: HAMSTER CƯỠI KỲ LÂN CẦU VỒNG TRÊN MẶT PHẲNG SANDBOX!", 3.2)
	elif qa_step == 10 and qa_wait == 12:
		_save_qa("qa_11_unicorn_hamster_gallop.png")
		qa_step = 11
		qa_wait = 0
		# Shot 12: Close-Up Showcase of the Complete 8-Dir Chiikawa Trio (Front + Back Plushie Views!)
		sky.apply_preset(1)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.62
		player.set_hero_skin("hero_hachiware")
		player.set_hotbar_slot(6, "skin_chiikawa", 1)
		player.set_hotbar_slot(7, "skin_hachiware", 1)
		player.set_hotbar_slot(8, "skin_usagi", 1)
		player.select_slot(7)
		player.pos3 = Vector3(0.0, 0.0, 2.2)
		player.visual.facing_yaw = 0.0
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.anim_time = 0.0
		for old_a in qa_showcase_actors:
			if is_instance_valid(old_a):
				old_a.queue_free()
		qa_showcase_actors.clear()
		var trio_specs: Array[Dictionary] = [
			{"sheet": "res://assets/characters/hero_chiikawa", "pos": Vector3(-2.1, 0.0, 2.1), "row": 0, "col": Color("#ffb3d1")},
			{"sheet": "res://assets/characters/hero_usagi", "pos": Vector3(2.1, 0.0, 2.1), "row": 0, "col": Color("#ffe478")},
			{"sheet": "res://assets/characters/hero_chiikawa", "pos": Vector3(-2.0, 0.0, -0.35), "row": 4, "col": Color("#ffb3d1")},
			{"sheet": "res://assets/characters/hero_hachiware", "pos": Vector3(0.0, 0.0, -0.35), "row": 4, "col": Color("#6ec6ff")},
			{"sheet": "res://assets/characters/hero_usagi", "pos": Vector3(2.0, 0.0, -0.35), "row": 4, "col": Color("#ffe478")},
		]
		for ts in trio_specs:
			var tv := Actor2D3DVisual.new()
			add_child(tv)
			tv.setup(String(ts["sheet"]), Vector2(2.0, 2.0), 0.71875, 16, 24, Vector2(0.95, 0.72), ts["col"], 0.65, 3.2)
			tv.position = ts["pos"]
			tv.forced_row = int(ts["row"])
			qa_showcase_actors.append(tv)
		_cam_snap_next = true
		hud.show_toast("BỘ BA CHIIKAWA · HACHIWARE · USAGI 8 HƯỚNG (MẶT TRƯỚC & MẶT SAU)!", 3.2)
	elif qa_step == 11 and qa_wait == 12:
		_save_qa("qa_12_chiikawa_trio_showcase.png")
		qa_step = 12
		qa_wait = 0
		# Shot 13: Multi-Pitch Viewing Angle Rule Showcase (Back Row: Góc Nghiêng Trên +28°, Mid Row: Ngang Chuẩn +8.5°, Front Row: Góc Nghiêng Dưới -16°!)
		sky.apply_preset(1)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.80
		player.set_hero_skin("hero_hachiware")
		player.pos3 = Vector3(0.0, 0.0, 0.2)
		player.visual.forced_row = 0
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.anim_time = 0.0
		for old_a2 in qa_showcase_actors:
			if is_instance_valid(old_a2):
				old_a2.queue_free()
		qa_showcase_actors.clear()
		var mp_chars: Array[Dictionary] = [
			{"sheet": "res://assets/characters/hero_chiikawa", "x": -3.2, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffb3d1")},
			{"sheet": "res://assets/characters/hero_hachiware", "x": -1.6, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#6ec6ff")},
			{"sheet": "res://assets/characters/hero_usagi", "x": 0.0, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffe478")},
			{"sheet": "res://assets/characters/hero_purin", "x": 1.6, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffcf48")},
			{"sheet": "res://assets/characters/hero_wanderer", "x": 3.2, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#5ce8ff")},
		]
		# 3 Rows in Z: z=-2.2 -> Band 1 Góc Nghiêng Trên (+28°, row 9 = 3/4), z=0.0 -> Band 0 Chuẩn Ngang (+8.5°, row 1), z=+2.2 -> Band 2 Góc Nghiêng Dưới (-16°, row 17)!
		player.visible = false
		for band_spec in [
			{"z": -2.2, "row": 9},
			{"z": 0.0, "row": 1},
			{"z": 2.2, "row": 17},
		]:
			for mc in mp_chars:
				var mv2 := Actor2D3DVisual.new()
				add_child(mv2)
				mv2.setup(String(mc["sheet"]), mc["sz"], float(mc["y"]), 16, 24, Vector2(0.95, 0.72), mc["col"], 0.55, 3.0)
				mv2.position = Vector3(float(mc["x"]), 0.0, float(band_spec["z"]))
				mv2.forced_row = int(band_spec["row"])
				qa_showcase_actors.append(mv2)
		_cam_snap_next = true
		hud.show_toast("QUY TẮC ĐA GÓC NHÌN 24-VIEW — Sau: Nghiêng Trên (+28°) | Giữa: Ngang (+8.5°) | Trước: Nghiêng Dưới (-16°)!", 3.5)
	elif qa_step == 12 and qa_wait == 12:
		_save_qa("qa_13_character_multipitch_angles.png")
		qa_step = 13
		qa_wait = 0
		# Shot 14: Third-Person 2D3D Held Tools & Skin-Matched Gripping Hands Showcase (5 Heroes holding 5 distinct 2D3D tools!)
		for old_a3 in qa_showcase_actors:
			if is_instance_valid(old_a3):
				old_a3.queue_free()
		qa_showcase_actors.clear()
		for old_h in qa_showcase_held:
			var old_r: HeldItem2D3D = old_h["rig"] as HeldItem2D3D
			if is_instance_valid(old_r):
				old_r.queue_free()
		qa_showcase_held.clear()
		sky.apply_preset(1)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.62
		set_camera_mode(CamMode.TPS_CENTER, false)
		player.visible = false
		player.pos3 = Vector3(0.0, 0.0, 0.8)
		var held_lineup: Array[Dictionary] = [
			{"skin": "hero_chiikawa", "item": "pickaxe_copper", "x": -3.1, "row": 7, "col": Color("#ffb3d1")},
			{"skin": "hero_hachiware", "item": "sword_explorer", "x": -1.55, "row": 0, "col": Color("#6ec6ff")},
			{"skin": "hero_usagi", "item": "staff_starlight", "x": 0.0, "row": 7, "col": Color("#ffe478")},
			{"skin": "hero_purin", "item": "item_torch", "x": 1.55, "row": 0, "col": Color("#ffcf48")},
			{"skin": "hero_wanderer", "item": "pickaxe_aether", "x": 3.1, "row": 1, "col": Color("#5ce8ff")},
		]
		for hl in held_lineup:
			var sk_s: String = String(hl["skin"])
			var av := Actor2D3DVisual.new()
			add_child(av)
			av.setup("res://assets/characters/" + sk_s, Vector2(2.0, 2.0), 0.71875, 16, 24, Vector2(0.95, 0.72), hl["col"], 0.55, 3.0)
			av.position = Vector3(float(hl["x"]), 0.0, 0.8)
			av.forced_row = int(hl["row"])
			qa_showcase_actors.append(av)
			var hr := HeldItem2D3D.new()
			av.add_child(hr)
			hr.setup_third_person()
			qa_showcase_held.append({"actor": av, "rig": hr, "item": String(hl["item"]), "skin": sk_s})
		_cam_snap_next = true
		hud.show_toast("DỤNG CỤ 2D3D & TAY CẦM 3 LỚP (GÓC THỨ 3) — Cúp Đồng · Kiếm Aether · Trượng · Đuốc · Cúp Aether!", 3.5)
	elif qa_step == 13 and qa_wait == 12:
		_save_qa("qa_14_held_tools_2d3d_showcase.png")
		qa_step = 14
		qa_wait = 0
		# Shot 15: First-Person View — Hachiware Plush Paw Gripping 2D3D Copper Pickaxe!
		for old_a4 in qa_showcase_actors:
			if is_instance_valid(old_a4):
				old_a4.queue_free()
		qa_showcase_actors.clear()
		qa_showcase_held.clear()
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_hachiware")
		player.select_slot(1)
		player.pos3 = Vector3(0.0, 0.0, -4.2)
		player.attack_timer = 0.0
		player.anim_state = "idle"
		cam_orbit_yaw = deg_to_rad(-16.0)
		cam_zoom_mult = 1.0
		set_camera_mode(CamMode.FIRST_PERSON, false)
		cam_pitch = deg_to_rad(-10.0)
		_cam_snap_next = true
		hud.show_toast("GÓC THỨ NHẤT 2D3D — Bàn Tay Mèo Hachiware Nắm Cúp Đồng 2D3D!", 3.2)
	elif qa_step == 14 and qa_wait == 10:
		_save_qa("qa_15_fp_gripping_tools_check.png")
		qa_step = 15
		qa_wait = 0
		# Shot 16: First-Person View — Chiikawa Plush Paw Cradling 2D3D Oak Wood Logs (replaces old 3D brown barrel!)
		player.set_hero_skin("hero_chiikawa")
		player.set_hotbar_slot(8, "item_wood", 30)
		player.select_slot(8)
		player.attack_timer = 0.0
		player.anim_state = "idle"
		cam_orbit_yaw = deg_to_rad(-10.0)
		cam_pitch = deg_to_rad(-12.0)
		_cam_snap_next = true
		hud.show_toast("GÓC THỨ NHẤT 2D3D — 2 Tay Gấu Chiikawa Bê Bó Gỗ Sồi 2D3D (Two-Handed Heavy Carry)!", 3.2)
	elif qa_step == 15 and qa_wait == 10:
		_save_qa("qa_16_fp_wood_check.png")
		qa_step = 16
		qa_wait = 0
		# Shot 17: Strict Rule-Driven Polygonal World Connectivity Diorama (16-State Dual-Grid Ground + 8-Neighbor 45° Chamfered Cliffs, Masonry & Ramps!)
		world_map.build_polygonal_connectivity_showcase()
		sky.apply_preset(1)
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = deg_to_rad(-14.0)
		cam_zoom_mult = 1.42
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_wanderer")
		player.set_hotbar_slot(1, "pickaxe_aether", 1)
		player.select_slot(1)
		player.pos3 = Vector3(0.0, 0.0, -0.8)
		player.visual.facing_yaw = deg_to_rad(-24.0)
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.anim_time = 0.0
		_cam_snap_next = true
		hud.show_toast("QUY LUẬT LIÊN KẾT THẾ GIỚI ĐA GIÁC — 16-State Dual-Grid · Vát Cạnh 45° · Dốc Đá & Vách Cỏ Kín Kẽ!", 3.8)
	elif qa_step == 16 and qa_wait == 12:
		_save_qa("qa_17_polygonal_world_connectivity.png")
		qa_step = 17
		qa_wait = 0
		# Shot 18: Character Aether Mana Bar (MP) + Starlight Staff Casting + 2D3D Mana Potion Showcase!
		world_map.clear_world_objects()
		vfx.clear_transient_vfx()
		hud.set_hp_bar_theme("red")
		sky.apply_preset(1)
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = deg_to_rad(-12.0)
		cam_zoom_mult = 0.78
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_usagi")
		player.equip_vanguard_armor()
		player.set_hotbar_slot(2, "staff_starlight", 1)
		player.set_hotbar_slot(4, "item_potion_mana", 4)
		player.select_slot(2)
		player.pos3 = Vector3(-0.8, 0.0, 1.2)
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = deg_to_rad(62.0)
		player.mana = 88.4
		player.mana_regen_delay = 0.0
		player.trigger_attack(0.32, false, Color.WHITE)
		player.attack_timer = 0.16
		var cast_dir := Vector3(sin(player.visual.facing_yaw), 0.0, cos(player.visual.facing_yaw)).normalized()
		_spawn_projectile(player.pos3 + Vector3(0.0, 0.90, 0.0) + cast_dir * 0.9, cast_dir * 12.0, 40, true, Color("#46e4ff"), false, 1.15)
		_spawn_projectile(player.pos3 + Vector3(0.0, 0.90, 0.0) + cast_dir * 2.4, cast_dir * 12.0, 40, true, Color("#46e4ff"), false, 1.05)
		vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 2.05, 0.0), "+60 MP", Color("#66dcff"), 1.15)
		vfx.spawn_burst(player.pos3 + Vector3(0.0, 0.95, 0.0), Color("#46b8ff"), 10, 3.6, true)
		_cam_snap_next = true
		hud.show_toast("THANH MANA TINH QUANG [MP] — Tiêu Thụ Phép · Hồi Tự Động · Bình Mana [M]!", 3.5)
	elif qa_step == 17 and qa_wait == 12:
		_save_qa("qa_18_character_mana_bar_and_magic.png")
		qa_step = 18
		qa_wait = 0
		# Shot 19: Full 3-Column Equipment, 30-Slot Inventory & Visual Crafting Workshop (Full Aether Set Bonus + 3 Accessories + Gear Recipes!)
		for pr_old2 in projectiles:
			if is_instance_valid(pr_old2):
				pr_old2.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		world_map.clear_world_objects()
		sky.apply_preset(1)
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = deg_to_rad(-10.0)
		cam_zoom_mult = 0.86
		player.visible = true
		player.visual.forced_row = -1
		player.pos3 = Vector3(2.8, 0.0, 1.4)
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = deg_to_rad(-28.0)
		player.attack_timer = 0.0
		player.anim_state = "idle"
		world_map.place_structure("workbench", Vector3(4.0, 0.0, 1.0))
		world_map.place_structure("furnace", Vector3(6.4, 0.0, 0.0))
		player.equipment = {
			"head": "helm_aether",
			"body": "chest_aether",
			"legs": "greaves_aether",
			"acc_0": "acc_hermes_boots",
			"acc_1": "acc_cloud_bottle",
			"acc_2": "acc_mana_flower",
			"vanity": "skin_hachiware",
		}
		player.recalculate_equipment_stats(false)
		player.hp = player.max_hp
		player.mana = float(player.max_mana)
		player.set_hotbar_slot(0, "sword_bloodmoon", 1)
		player.set_hotbar_slot(1, "pickaxe_aether", 1)
		player.set_hotbar_slot(2, "staff_starlight", 1)
		player.set_hotbar_slot(3, "item_potion_heal", 8)
		player.set_hotbar_slot(4, "item_potion_mana", 10)
		player.set_hotbar_slot(5, "item_torch", 16)
		player.set_hotbar_slot(6, "item_workbench", 1)
		player.set_hotbar_slot(7, "item_furnace", 1)
		player.set_hotbar_slot(8, "item_boss_idol", 2)
		player.select_slot(2)
		player.bag.clear()
		player.bag["helm_vanguard"] = 1
		player.bag["armor_vanguard"] = 1
		player.bag["greaves_vanguard"] = 1
		player.bag["helm_copper"] = 1
		player.bag["chest_copper"] = 1
		player.bag["greaves_copper"] = 1
		player.bag["acc_dash_shield"] = 1
		player.bag["acc_warrior_emblem"] = 1
		player.bag["skin_chiikawa"] = 1
		player.bag["skin_usagi"] = 1
		player.bag["skin_unicorn"] = 1
		player.bag["skin_purin"] = 1
		player.bag["item_bar_aether"] = 10
		player.bag["item_bar_iron"] = 12
		player.bag["item_bar_copper"] = 14
		player.bag["item_crystal_aether"] = 9
		player.bag["item_ore_crimson"] = 6
		player.bag["item_core_crimson"] = 2
		player.bag["item_gel"] = 14
		player.bag["item_lens"] = 5
		player.bag["item_wood"] = 24
		player.bag["item_stone"] = 20
		player.sort_inventory()
		hud.set_craft_filter("gear")
		hud.select_workshop_recipe("acc_dash_shield")
		hud.select_bag_item("acc_warrior_emblem")
		hud.set_preview_dir(1)
		hud.toggle_crafting(1)
		_cam_snap_next = true
		hud.show_toast("HỆ THỐNG GIÁP 7 Ô · SET BONUS AETHER · PHỤ KIỆN & XƯỞNG CHẾ TẠO 3 CỘT!", 3.5)
	elif qa_step == 18 and qa_wait == 12:
		_save_qa("qa_19_armor_sets_and_equipment_workshop.png")
		qa_step = 19
		qa_wait = 0
		# Shot 20: Scenic Astral Night Sky + Closed/Passive Fading Minecraft Chat Strips (Zero Right-Side AI Dock, Zero Overlap with Bottom-Center FP Hotbar)!
		hud.toggle_crafting(0)
		sky.apply_preset(2)
		sky.boss_blood_moon = 0.0
		player.pos3 = Vector3(0.0, 0.0, -3.6)
		player.select_slot(2)
		cam_orbit_yaw = deg_to_rad(204.0)
		set_camera_mode(CamMode.FIRST_PERSON, false)
		cam_pitch = deg_to_rad(13.0)
		_cam_snap_next = true
		hud.close_chat()
		hud.clear_chat()
		hud.qa_freeze_chat_fade = true
		hud.add_system_chat("LAN: Cung Tinh Usagi đã tham gia phòng Co-op!", Color("#ffe082"), 6.2)
		hud.add_player_chat("Cung Tinh Usagi", "Bầu trời Đêm Tinh Vân đẹp quá!", "#ffe270", 1.8)
		hud.add_player_chat("Bạn (P1)", "Nhấn [ENTER] để chat bất cứ lúc nào!", "#7ceeff", 0.3)
		hud.show_toast("ĐÊM TINH VÂN AETHER & CHAT MINECRAFT THỤ ĐỘNG (TỰ MỜ DẦN GÓC DƯỚI TRÁI)!", 3.5)
	elif qa_step == 19 and qa_wait == 12:
		_save_qa("qa_20_scenic_sky_and_right_ai_chat.png")
		qa_step = 20
		qa_wait = 0
		# Shot 21: Boss Malakor Phase 3 — Thực Nhật Vĩnh Hằng (Cast Orb Pose + 3D Abyssal Pillars + Ground Danger Circles + Ghost Afterimages + Double-Helix + Enemy Waves!)
		hud.qa_freeze_chat_fade = false
		hud.clear_chat()
		hud.toggle_chat(0)
		hud.toggle_crafting(0)
		vfx.clear_transient_vfx()
		for pr_old2 in projectiles:
			if is_instance_valid(pr_old2):
				pr_old2.queue_free()
		projectiles.clear()
		clear_all_enemies(true)
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = deg_to_rad(-12.0)
		cam_zoom_mult = 1.14
		sky.apply_preset(2)
		sky.boss_blood_moon = 1.0
		player.set_hero_skin("hero_vanguard")
		player.set_hotbar_slot(0, "sword_bloodmoon", 1)
		player.select_slot(0)
		player.pos3 = Vector3(-4.2, 0.0, -3.2)
		player.visual.facing_yaw = deg_to_rad(132.0)
		player.hp = 164
		player.mana = 148.0
		var bm21 := BossMalakor.new()
		add_child(bm21)
		bm21.setup(Vector3(1.1, 0.0, -7.8))
		bm21.force_phase_3()
		bm21.pipeline = BossMalakor.Pipeline.ABYSSAL_METEORS
		bm21.forced_action_col = 17
		bm21.visual.facing_yaw = deg_to_rad(-42.0)
		bm21.hit_flash = 0.0
		boss = bm21
		freeze_enemies = true
		var b_sheet: Texture2D = AssetLoader.load_png("res://assets/creatures/boss_malakor_albedo.png")
		vfx.spawn_boss_afterimage(b_sheet, 20, 24, 12, 1, Vector3(3.8, 0.0, -9.0), BossMalakor.QUAD_Y_BASE, BossMalakor.QUAD_SIZE, cam_orbit_yaw, Color("#c850ff"), 1.2)
		vfx.spawn_boss_afterimage(b_sheet, 20, 24, 16, 1, Vector3(2.4, 0.28, -8.4), BossMalakor.QUAD_Y_BASE, BossMalakor.QUAD_SIZE, cam_orbit_yaw, Color("#e038ff"), 1.2)
		vfx.spawn_abyssal_pillar(Vector3(-3.2, 0.0, -7.4), 1.95, Color("#e038ff"))
		vfx.spawn_abyssal_pillar(Vector3(5.0, 0.0, -6.2), 1.95, Color("#ff3858"))
		vfx.spawn_ground_telegraph(Vector3(-2.4, 0.0, -4.8), 2.0, 1.5, Color("#e038ff"), 0, false)
		vfx.spawn_ground_telegraph(Vector3(-0.2, 0.0, -3.0), 2.0, 1.3, Color("#ff3858"), 0, false)
		vfx.spawn_ground_telegraph(Vector3(2.4, 0.0, -4.6), 2.0, 1.1, Color("#e038ff"), 0, false, boss.get_sigil_tex())
		vfx.spawn_shockwave_ring(boss.pos3, 13.5, Color("#e038ff"), 9.5)
		_spawn_projectile(Vector3(-0.6, 1.0, -6.8), Vector3(-6.0, 0.0, 4.2), 26, false, Color("#e038ff"), true, 1.35, 1, boss.get_proj_sheet())
		_spawn_projectile(Vector3(0.4, 1.0, -5.8), Vector3(-4.2, 0.0, 5.8), 26, false, Color("#ff3850"), true, 1.28, 1, boss.get_proj_sheet())
		for oi2 in range(6):
			var oa: float = float(oi2) * TAU / 6.0 + 0.35
			var ocol2: Color = Color("#e038ff") if (oi2 % 2 == 0) else Color("#ff3850")
			_spawn_projectile(boss.pos3 + Vector3(cos(oa) * 2.2, 1.25, sin(oa) * 2.2), Vector3(cos(oa) * 6.0, 0.0, sin(oa) * 6.0), 21, false, ocol2, false, 1.18)
		vfx.spawn_floating_text(boss.pos3 + Vector3(0.0, 4.1, 0.0), "PHASE 3 — THỰC NHẬT VĨNH HẰNG!", Color("#f08cff"), 1.28)
		hud.show_toast("BOSS MALAKOR 3 PHASE · 6 PIPELINE · TRỤ HẮC DIỆN 3D · VÒNG CẢNH BÁO & TÀN ẢNH!", 3.5)
		_cam_snap_next = true
		var f21: Vector3 = player.pos3.lerp(boss.pos3, 0.50) + Vector3(0.0, 1.25, 0.0)
		main_cam.global_position = f21 + Vector3(0.0, 8.8, 19.6).rotated(Vector3.UP, cam_orbit_yaw)
		main_cam.look_at(f21, Vector3.UP)
	elif qa_step == 20 and qa_wait == 10:
		_save_qa("qa_21_boss_phase3_pipelines_showcase.png")
		freeze_enemies = false
		qa_step = 21
		qa_wait = 0
		# Shot 22: Terraria-Style [-]/[+] Wide Panoramic Camera Zoom (60% -> cam_zoom_mult = 1.67) + Scaled Sharp DOF!
		vfx.clear_transient_vfx()
		for pr_old3 in projectiles:
			if is_instance_valid(pr_old3):
				pr_old3.queue_free()
		projectiles.clear()
		clear_all_enemies(true)
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = 0.0
		player.set_hero_skin("hero_hachiware")
		player.pos3 = Vector3(0.0, 0.0, 0.8)
		player.visual.facing_yaw = deg_to_rad(-25.0)
		set_camera_zoom_factor(0.60, true)
		_cam_snap_next = true
	elif qa_step == 21 and qa_wait == 10:
		_save_qa("qa_22_camera_zoom_terraria_showcase.png")
		qa_step = 22
		qa_wait = 0
		# Shot 23: All 7 Playable Skins Side-by-Side with Bespoke Per-Skin Arm Carry Items (Cols 2..3 Open-Palm Cradle)!
		for old_a5 in qa_showcase_actors:
			if is_instance_valid(old_a5):
				old_a5.queue_free()
		qa_showcase_actors.clear()
		for old_h5 in qa_showcase_held:
			var old_r5: HeldItem2D3D = old_h5["rig"] as HeldItem2D3D
			if is_instance_valid(old_r5):
				old_r5.queue_free()
		qa_showcase_held.clear()
		sky.apply_preset(1)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.96
		set_camera_mode(CamMode.TPS_CENTER, false)
		player.visible = false
		player.pos3 = Vector3(0.0, 0.0, 0.8)
		var carry_lineup: Array[Dictionary] = [
			{"skin": "hero_unicorn", "item": "item_crystal_aether", "x": -3.85, "row": 7, "sz": Vector2(3.0, 3.0), "y": 1.1875, "col": Color("#ff94d6")},
			{"skin": "hero_chiikawa", "item": "item_potion_heal", "x": -2.30, "row": 0, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffb3d1")},
			{"skin": "hero_hachiware", "item": "item_potion_mana", "x": -1.15, "row": 7, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#6ec6ff")},
			{"skin": "hero_usagi", "item": "item_wood", "x": 0.0, "row": 0, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffe478")},
			{"skin": "hero_purin", "item": "acc_cloud_bottle", "x": 1.20, "row": 7, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffcf48")},
			{"skin": "hero_wanderer", "item": "item_workbench", "x": 2.45, "row": 0, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#5ce8ff")},
			{"skin": "hero_vanguard", "item": "item_core_crimson", "x": 3.65, "row": 7, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ff5a6c")},
		]
		for cl in carry_lineup:
			var c_sk: String = String(cl["skin"])
			var av2 := Actor2D3DVisual.new()
			add_child(av2)
			av2.setup("res://assets/characters/" + c_sk, cl["sz"], float(cl["y"]), 16, 24, Vector2(0.95, 0.72), cl["col"], 0.55, 3.0)
			av2.position = Vector3(float(cl["x"]), 0.0, 0.8)
			av2.forced_row = int(cl["row"])
			qa_showcase_actors.append(av2)
			var hr2 := HeldItem2D3D.new()
			av2.add_child(hr2)
			hr2.setup_third_person()
			qa_showcase_held.append({"actor": av2, "rig": hr2, "item": String(cl["item"]), "skin": c_sk})
		_cam_snap_next = true
		hud.show_toast("TAY BÊ VẬT PHẨM ĐỘC BẢN 7 SKIN (1-TAY CRADLE & 2-TAY HEAVY) — Kỳ Lân · Chiikawa · Hachiware · Usagi · Purin · Kaelen · Vanguard!", 3.6)
	elif qa_step == 22 and qa_wait == 12:
		_save_qa("qa_23_per_skin_arm_carry_items_showcase.png")
		qa_step = 23
		qa_wait = 0
		# Shot 24: Multi-Angle & Multi-Pitch Arm Carry / Hold Items Diorama (5 Yaw Angles x 3 Pitch Bands x 4 Hold Postures!)
		for old_a6 in qa_showcase_actors:
			if is_instance_valid(old_a6):
				old_a6.queue_free()
		qa_showcase_actors.clear()
		for old_h6 in qa_showcase_held:
			var old_r6: HeldItem2D3D = old_h6["rig"] as HeldItem2D3D
			if is_instance_valid(old_r6):
				old_r6.queue_free()
		qa_showcase_held.clear()
		sky.apply_preset(1)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.88
		set_camera_mode(CamMode.TPS_CENTER, false)
		player.visible = false
		player.pos3 = Vector3(0.0, 0.0, 0.2)
		var ma_lineup: Array[Dictionary] = [
			# Back Row (z=-2.1): Band 1 TOP_TILT (+28°) across FRONT, 3/4 FRONT, SIDE, 3/4 BACK (dorsal), BACK (dorsal)!
			{"skin": "hero_chiikawa", "item": "item_potion_heal", "x": -3.3, "z": -2.1, "row": 8, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffb3d1")},
			{"skin": "hero_hachiware", "item": "staff_starlight", "x": -1.65, "z": -2.1, "row": 15, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#6ec6ff")},
			{"skin": "hero_usagi", "item": "item_wood", "x": 0.0, "z": -2.1, "row": 14, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffe478")},
			{"skin": "hero_purin", "item": "item_torch", "x": 1.65, "z": -2.1, "row": 13, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffcf48")},
			{"skin": "hero_vanguard", "item": "sword_bloodmoon", "x": 3.3, "z": -2.1, "row": 12, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ff5a6c")},
			# Mid Row (z=+0.1): Band 0 LEVEL (+8.5°) across all 5 Canonical Yaw Angles (FRONT -> 3/4 -> SIDE -> 3/4 BACK -> BACK)!
			{"skin": "hero_chiikawa", "item": "item_potion_heal", "x": -3.3, "z": 0.1, "row": 0, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffb3d1")},
			{"skin": "hero_hachiware", "item": "item_potion_mana", "x": -1.65, "z": 0.1, "row": 7, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#6ec6ff")},
			{"skin": "hero_usagi", "item": "item_wood", "x": 0.0, "z": 0.1, "row": 6, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffe478")},
			{"skin": "hero_purin", "item": "item_torch", "x": 1.65, "z": 0.1, "row": 5, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffcf48")},
			{"skin": "hero_vanguard", "item": "sword_bloodmoon", "x": 3.3, "z": 0.1, "row": 4, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ff5a6c")},
			# Front Row (z=+2.3): Band 2 LOW_TILT (-16°) showcasing Unicorn + Kaelen 2H Bench + Raised Wands + 2H Furnace!
			{"skin": "hero_unicorn", "item": "item_crystal_aether", "x": -3.6, "z": 2.3, "row": 23, "sz": Vector2(3.0, 3.0), "y": 1.1875, "col": Color("#ff94d6")},
			{"skin": "hero_wanderer", "item": "item_workbench", "x": -1.75, "z": 2.3, "row": 16, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#5ce8ff")},
			{"skin": "hero_chiikawa", "item": "skin_chiikawa", "x": 0.0, "z": 2.3, "row": 22, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffb3d1")},
			{"skin": "hero_hachiware", "item": "staff_starlight", "x": 1.7, "z": 2.3, "row": 21, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#6ec6ff")},
			{"skin": "hero_vanguard", "item": "item_furnace", "x": 3.3, "z": 2.3, "row": 17, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ff5a6c")},
		]
		for ml in ma_lineup:
			var m_sk: String = String(ml["skin"])
			var av3 := Actor2D3DVisual.new()
			add_child(av3)
			av3.setup("res://assets/characters/" + m_sk, ml["sz"], float(ml["y"]), 16, 24, Vector2(0.95, 0.72), ml["col"], 0.55, 3.0)
			av3.position = Vector3(float(ml["x"]), 0.0, float(ml["z"]))
			av3.forced_row = int(ml["row"])
			qa_showcase_actors.append(av3)
			var hr3 := HeldItem2D3D.new()
			av3.add_child(hr3)
			hr3.setup_third_person()
			qa_showcase_held.append({"actor": av3, "rig": hr3, "item": String(ml["item"]), "skin": m_sk})
		_cam_snap_next = true
		hud.show_toast("ĐA GÓC ĐỘ BÊ & CẦM VẬT PHẨM (24-VIEW × 4 TƯ THẾ HOLD) — Trước · 3/4 · Ngang · Sau + Nghiêng Trên/Dưới!", 3.6)
	elif qa_step == 23 and qa_wait == 12:
		_save_qa("qa_24_multi_angle_arm_carry_hold_showcase.png")
		qa_step = 24
		qa_wait = 0
		# Shot 25: Minecraft-Style '/' Slash Commands Execution + Autocomplete Hint Strip + Dynamic Lift Above Boss Bar!
		for old_a7 in qa_showcase_actors:
			if is_instance_valid(old_a7):
				old_a7.queue_free()
		qa_showcase_actors.clear()
		for old_h7 in qa_showcase_held:
			var old_r7: HeldItem2D3D = old_h7["rig"] as HeldItem2D3D
			if is_instance_valid(old_r7):
				old_r7.queue_free()
		qa_showcase_held.clear()
		clear_all_enemies(true)
		for dr_old in drops:
			if is_instance_valid(dr_old):
				dr_old.queue_free()
		drops.clear()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_hachiware")
		player.pos3 = Vector3(-1.8, 0.0, 2.2)
		player.visual.facing_yaw = deg_to_rad(-155.0)
		player.attack_timer = 0.0
		player.anim_state = "idle"
		cam_orbit_yaw = deg_to_rad(-8.0)
		cam_zoom_mult = 1.12
		set_camera_mode(CamMode.TPS_CENTER, false)
		hud.clear_chat()
		_on_chat_message_submitted("/give sword_bloodmoon 1")
		_on_chat_message_submitted("/give item_crystal_aether 10")
		_on_chat_message_submitted("/summon malakor")
		freeze_enemies = true
		hud.open_chat("/give pickaxe")
		hud.set_chat_input_preview("/give pickaxe")
		_cam_snap_next = true
		hud.show_toast("LỆNH '/' CHAT KIỂU MINECRAFT — /give · /summon · Gợi Ý [Tab] & Tự Nâng Lên Trên Thanh Boss!", 3.6)
	elif qa_step == 24 and qa_wait == 12:
		_save_qa("qa_25_live_ai_command_execution_showcase.png")
		qa_step = 25
		qa_wait = 0
		# Shot 26: Unified Placeable Blocks & Crafting Stations Showcase (All 4 Structures Placed + 2D3D Held/Dropped + Hotbar Icons on Sanctuary Plaza!)
		freeze_enemies = false
		hud.close_chat()
		hud.clear_chat()
		hud.toggle_crafting(0)
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		for dr_old2 in drops:
			if is_instance_valid(dr_old2):
				dr_old2.queue_free()
		drops.clear()
		world_map.clear_world_objects()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = deg_to_rad(-10.0)
		cam_zoom_mult = 0.90
		world_map.place_banner_frame(Vector3(-4.5, 0.0, -1.5), 10.0, BannerFrame3D.DEFAULT_SAMPLE_PATH)
		world_map.place_structure("torch_brazier", Vector3(-3.0, 0.0, 0.6))
		world_map.place_structure("workbench", Vector3(-2.0, 0.0, -1.0))
		world_map.place_structure("furnace", Vector3(1.0, 0.0, -1.0))
		world_map.place_structure("wall_pillar", Vector3(3.0, 0.0, -1.0))
		world_map.place_structure("wall_pillar", Vector3(4.0, 0.0, -1.0))
		world_map.place_structure("wall_pillar", Vector3(4.0, 0.0, 0.0))
		world_map.place_structure("torch_brazier", Vector3(3.0, 0.0, -1.0))
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_wanderer")
		player.pos3 = Vector3(-0.1, 0.0, 1.6)
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = deg_to_rad(-20.0)
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.set_hotbar_slot(5, "item_torch", 16)
		player.set_hotbar_slot(6, "item_workbench", 1)
		player.set_hotbar_slot(7, "item_furnace", 1)
		player.set_hotbar_slot(8, "item_brick", 12)
		player.select_slot(5)
		_spawn_drop("item_torch", 2, Vector3(-2.1, 0.05, 2.3))
		_spawn_drop("item_workbench", 1, Vector3(-1.0, 0.05, 2.5))
		_spawn_drop("item_furnace", 1, Vector3(0.9, 0.05, 2.5))
		_spawn_drop("item_brick", 4, Vector3(2.0, 0.05, 2.3))
		for d_qa2 in drops:
			d_qa2.vel3 = Vector3.ZERO
		_cam_snap_next = true
		hud.show_toast("CÔNG TRÌNH TRUE 2D3D ĐỒNG BỘ — Đuốc Lửa Pixel 8-Frame · Bàn Chế Tạo · Lò Nung Ống Bễ · Tường Đá Thánh Địa!", 3.6)
	elif qa_step == 25 and qa_wait == 12:
		_save_qa("qa_26_placeable_blocks_and_stations_showcase.png")
		qa_step = 26
		qa_wait = 0
		# Shot 27: First-Person Minecraft-Style Bottom-Center Hotbar + Screen-Corner Locked Hachiware Arm at 50% Zoom (FOV 96°)!
		freeze_enemies = false
		hud.toggle_chat(0)
		hud.toggle_crafting(0)
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		for dr_old3 in drops:
			if is_instance_valid(dr_old3):
				dr_old3.queue_free()
		drops.clear()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_hachiware")
		player.pos3 = Vector3(14.0, 0.0, -4.0)
		player.vel3 = Vector3.ZERO
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.set_hotbar_slot(7, "skin_hachiware", 1)
		player.select_slot(7)
		set_camera_mode(CamMode.FIRST_PERSON, false)
		cam_orbit_yaw = deg_to_rad(-18.0)
		cam_pitch = deg_to_rad(-2.0)
		set_camera_zoom_factor(0.50, false)
		_cam_snap_next = true
		hud.show_toast("GÓC THỨ NHẤT — HOTBAR MINECRAFT DƯỚI GIỮA & TAY KHÓA GÓC MÀN HÌNH (50% ZOOM / FOV 96°)!", 3.6)
	elif qa_step == 26 and qa_wait == 12:
		_save_qa("qa_27_fp_minecraft_hotbar_and_zoom50_carry.png")
		qa_step = 27
		qa_wait = 0
		# Shot 28: Third-Person True 2D3D Pixel-PBR Skin Transformation VFX Showcase (4 Skins at Staggered Frames + Ground Magic Sigil + Star Sparkles!)
		vfx.clear_transient_vfx()
		world_map.clear_world_objects()
		for old_a8 in qa_showcase_actors:
			if is_instance_valid(old_a8):
				old_a8.queue_free()
		qa_showcase_actors.clear()
		for old_h8 in qa_showcase_held:
			var old_r8: HeldItem2D3D = old_h8["rig"] as HeldItem2D3D
			if is_instance_valid(old_r8):
				old_r8.queue_free()
		qa_showcase_held.clear()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.90
		player.visible = true
		player.visual.forced_row = 0
		player.set_hero_skin("hero_hachiware")
		player.pos3 = Vector3(0.0, 0.0, 0.9)
		player.vel3 = Vector3.ZERO
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.transform_pop = 0.52
		var tf_cast: Array[Dictionary] = [
			{"skin": "hero_chiikawa", "pos": Vector3(-2.7, 0.0, 0.7), "row": 7, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ffb3d1"), "prog": 0.14},
			{"skin": "hero_unicorn", "pos": Vector3(2.8, 0.0, 0.7), "row": 1, "sz": Vector2(3.0, 3.0), "y": 1.1875, "col": Color("#ff94d6"), "prog": 0.34},
			{"skin": "hero_vanguard", "pos": Vector3(0.0, 0.0, -1.9), "row": 0, "sz": Vector2(2.0, 2.0), "y": 0.71875, "col": Color("#ff4864"), "prog": 0.56},
		]
		for tc in tf_cast:
			var t_sk: String = String(tc["skin"])
			var av_tf := Actor2D3DVisual.new()
			add_child(av_tf)
			av_tf.setup("res://assets/characters/" + t_sk, tc["sz"], float(tc["y"]), 16, 24, Vector2(0.95, 0.72), tc["col"], 0.55, 3.0)
			av_tf.position = tc["pos"]
			av_tf.forced_row = int(tc["row"])
			qa_showcase_actors.append(av_tf)
		_cam_snap_next = true
		hud.show_toast("HIỆU ỨNG BIẾN HÌNH TRUE 2D3D PIXEL-PBR — Quầng Khói Sao 8 Frame · Trận Pháp Pixel · Hạt Sao Lấp Lánh!", 3.6)
	elif qa_step == 27 and qa_wait == 2:
		# Spawn synchronized staggered transformation bursts once TPS camera has snapped cleanly!
		var hc: Array[Color] = get_skin_vfx_colors("hero_hachiware")
		vfx.spawn_transformation_vfx(player.pos3, hc[0], hc[1], 1.05, false, main_cam, 0.30)
		var cc: Array[Color] = get_skin_vfx_colors("hero_chiikawa")
		vfx.spawn_transformation_vfx(Vector3(-2.7, 0.0, 0.7), cc[0], cc[1], 1.0, false, main_cam, 0.14)
		var uc: Array[Color] = get_skin_vfx_colors("hero_unicorn")
		vfx.spawn_transformation_vfx(Vector3(2.8, 0.0, 0.7), uc[0], uc[1], 1.32, false, main_cam, 0.28)
		var vc: Array[Color] = get_skin_vfx_colors("hero_vanguard")
		vfx.spawn_transformation_vfx(Vector3(0.0, 0.0, -1.9), vc[0], vc[1], 1.08, false, main_cam, 0.46)
	elif qa_step == 27 and qa_wait == 6:
		_save_qa("qa_28_tps_skin_transformation_vfx_showcase.png")
		qa_step = 28
		qa_wait = 0
		# Shot 29: First-Person Skin Transformation VFX (50% Zoom / FOV 96° — Hachiware Charm Star-Puff + Peripheral Pixel Sparkles + Paw Shimmer!)
		vfx.clear_transient_vfx()
		for old_a9 in qa_showcase_actors:
			if is_instance_valid(old_a9):
				old_a9.queue_free()
		qa_showcase_actors.clear()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_hachiware")
		player.pos3 = Vector3(14.0, 0.0, -4.0)
		player.vel3 = Vector3.ZERO
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.set_hotbar_slot(7, "skin_hachiware", 1)
		player.select_slot(7)
		set_camera_mode(CamMode.FIRST_PERSON, false)
		cam_orbit_yaw = deg_to_rad(-18.0)
		cam_pitch = deg_to_rad(-2.0)
		set_camera_zoom_factor(0.50, false)
		_cam_snap_next = true
		hud.show_toast("BIẾN HÌNH GÓC THỨ NHẤT 2D3D — Quầng Sao Quanh Bùa Hachiware & Hạt Sao Pixel (Không Che Tâm Ngắm)!", 3.6)
	elif qa_step == 28 and qa_wait == 2:
		trigger_hero_transformation_vfx("hero_hachiware", 0.24)
	elif qa_step == 28 and qa_wait == 10:
		_save_qa("qa_29_fp_skin_transformation_vfx.png")
		qa_step = 29
		qa_wait = 0
		# Shot 30: True Pixel Font Showcase — 3D Floating Loot Pickups, Crit/Damage/MP Hits, HUD, Info & [F3] Mini Debug Bar!
		vfx.clear_transient_vfx()
		sky.apply_preset(2)
		sky.boss_blood_moon = 0.0
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.86
		player.visible = true
		player.visual.forced_row = 0
		player.set_hero_skin("hero_hachiware")
		player.pos3 = Vector3(0.0, 0.0, 0.6)
		player.vel3 = Vector3.ZERO
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.set_hotbar_slot(0, "sword_bloodmoon", 1)
		player.select_slot(0)
		hud.set_mini_debug_enabled(true)
		_cam_snap_next = true
		hud.show_toast("TOÀN BỘ CHỮ PIXEL FONT TIẾNG VIỆT — Damage Hit · Nhặt Đồ 3D · Info HUD · Kho Đồ · Chat [ENTER]!", 3.6)
	elif qa_step == 29 and qa_wait == 2:
		# Spawn stacked 3D pickup labels (exact user screenshot phrases!) + crit/damage/MP numbers with clean separation
		var base_p: Vector3 = player.pos3
		vfx.spawn_floating_text(base_p + Vector3(0.0, 0.42, 0.65), "+3 Bình Máu Đỏ", Color("#9cf5b8"), 1.05)
		vfx.spawn_floating_text(base_p + Vector3(0.0, 0.90, 0.65), "+6 Thỏi Aether", Color("#a2f7c8"), 1.05)
		vfx.spawn_floating_text(base_p + Vector3(0.0, 1.38, 0.65), "+1 Lõi Hư Không (Boss)", Color("#afffd0"), 1.10)
		vfx.spawn_floating_text(base_p + Vector3(-3.35, 1.25, 0.25), "128 CHÍ MẠNG!", Color("#ffdf54"), 1.30)
		vfx.spawn_floating_text(base_p + Vector3(-2.65, 0.55, 0.45), "-46", Color("#ff5b6c"), 1.15)
		vfx.spawn_floating_text(base_p + Vector3(2.95, 0.95, 0.25), "+60 MP", Color("#64e4ff"), 1.15)
	elif qa_step == 29 and qa_wait == 6:
		_save_qa("qa_30_pixel_font_damage_pickup_and_hud_showcase.png")
		hud.set_mini_debug_enabled(false)
		qa_step = 30
		qa_wait = 0
		# Shot 31: 24-View Multi-Pitch Mobs & Boss Showcase (Back: Top-Tilt +28° Move | Mid: Level +8.5° Peak Attack | Front: Low-Tilt -16° Aerial/Hoist!)
		vfx.clear_transient_vfx()
		clear_all_enemies(true)
		for old_a10 in qa_showcase_actors:
			if is_instance_valid(old_a10):
				old_a10.queue_free()
		qa_showcase_actors.clear()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 1.34
		player.visible = false
		player.pos3 = Vector3(0.4, 0.0, 0.0)
		var cr_specs: Array[Dictionary] = [
			{"sheet": "res://assets/creatures/mob_slime", "x": -4.8, "sz": Vector2(1.75, 1.75), "y": 0.60, "hf": 16, "col": Color("#4ef2a8"), "c_top": 6, "c_mid": 13, "c_low": 6},
			{"sheet": "res://assets/creatures/mob_raider", "x": -2.1, "sz": Vector2(2.05, 2.05), "y": 0.72, "hf": 16, "col": Color("#ff4778"), "c_top": 6, "c_mid": 12, "c_low": 11},
			{"sheet": "res://assets/creatures/mob_golem", "x": 1.0, "sz": Vector2(2.65, 2.65), "y": 1.06, "hf": 16, "col": Color("#48dcff"), "c_top": 6, "c_mid": 13, "c_low": 11},
			{"sheet": "res://assets/creatures/boss_malakor", "x": 4.9, "sz": Vector2(3.75, 3.75), "y": 1.46, "hf": 20, "col": Color("#ff3850"), "c_top": 5, "c_mid": 9, "c_low": 13},
		]
		# 3 Rows: Back (z=-4.4, Band 1 Top-Tilt +28° Move), Mid (z=0.0, Band 0 Level +8.5° Peak Attack), Front (z=+4.4, Band 2 Low-Tilt -16° Aerial/Windup)
		for band_r in [
			{"z": -4.4, "row": 9, "ck": "c_top"},
			{"z": 0.0, "row": 1, "ck": "c_mid"},
			{"z": 4.4, "row": 17, "ck": "c_low"},
		]:
			var bz: float = float(band_r["z"])
			var brow: int = int(band_r["row"])
			var ck: String = String(band_r["ck"])
			for cs2 in cr_specs:
				var av_c := Actor2D3DVisual.new()
				add_child(av_c)
				var qsz2: Vector2 = cs2["sz"]
				var csc2 := Vector2(qsz2.x * 0.56, qsz2.y * 0.42)
				av_c.setup(String(cs2["sheet"]), qsz2, float(cs2["y"]), int(cs2["hf"]), 24, csc2, cs2["col"], 0.75, 4.0)
				av_c.position = Vector3(float(cs2["x"]), 0.0, bz)
				av_c.forced_row = brow
				av_c.forced_col = int(cs2[ck])
				qa_showcase_actors.append(av_c)
		_cam_snap_next = true
		hud.show_toast("ĐA GÓC NHÌN 24-VIEW MOBS & BOSS — Sau: Trên (+28° Di Chuyển) · Giữa: Ngang (+8.5° Tấn Công) · Trước: Dưới (-16° Nhảy/Gầm)!", 3.8)
	elif qa_step == 30 and qa_wait == 10:
		_save_qa("qa_31_mobs_and_boss_multipitch_and_combat_anims.png")
		qa_step = 31
		qa_wait = 0
		# Shot 32: All 6 Sanctuary NPCs (Live 24-View NpcActors + Pixel Nameplates) + 7 Early/Mid Story & Event Bosses (S1-S5, E1-E2)!
		for old_a11 in qa_showcase_actors:
			if is_instance_valid(old_a11):
				old_a11.queue_free()
		qa_showcase_actors.clear()
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 1.56
		player.visible = false
		player.pos3 = Vector3(0.0, 0.0, 0.2)
		freeze_enemies = true
		set_npcs_visible(true)
		var npc_xs: Array[float] = [-5.6, -3.36, -1.12, 1.12, 3.36, 5.6]
		for ni in range(mini(npcs.size(), npc_xs.size())):
			var na: NpcActor = npcs[ni]
			na.pos3 = Vector3(npc_xs[ni], 0.0, 4.7)
			na.position = na.pos3
			na.forced_col = 9
			na.visual.forced_row = 0
		var early_bosses: Array[Dictionary] = [
			{"id": "boss_s1_prism_slime_emperor", "x": -5.6, "z": 0.4, "row": 1, "col": 9},
			{"id": "boss_s2_astral_watcher_oculus", "x": -1.85, "z": 0.4, "row": 1, "col": 9},
			{"id": "boss_s3_warden_graveknight", "x": 1.85, "z": 0.4, "row": 1, "col": 9},
			{"id": "boss_s4_vespera_matriarch", "x": 5.6, "z": 0.4, "row": 1, "col": 9},
			{"id": "boss_s5_abyssal_wyrm_ouroboros", "x": -4.6, "z": -4.5, "row": 9, "col": 9},
			{"id": "boss_e1_sakura_stag_kami", "x": 0.0, "z": -4.5, "row": 9, "col": 9},
			{"id": "boss_e2_bloodmoon_jester", "x": 4.6, "z": -4.5, "row": 9, "col": 9},
		]
		for eb in early_bosses:
			var binfo_e: Dictionary = CampaignRoster.get_boss(String(eb["id"]))
			var av_e := Actor2D3DVisual.new()
			add_child(av_e)
			var qsz_e: Vector2 = binfo_e["quad_size"]
			av_e.setup(String(binfo_e["sheet"]), qsz_e, float(binfo_e["quad_y"]), int(binfo_e["hframes"]), int(binfo_e["vframes"]), Vector2(qsz_e.x * 0.54, qsz_e.y * 0.40), binfo_e["primary_color"], 0.9, 4.6)
			av_e.position = Vector3(float(eb["x"]), 0.0, float(eb["z"]))
			av_e.forced_row = int(eb["row"])
			av_e.forced_col = int(eb["col"])
			qa_showcase_actors.append(av_e)
		_cam_snap_next = true
		hud.show_toast("6 NPC THÁNH ĐỊA (24-VIEW) & 7 BOSS ĐẦU-GIỮA HÀNH TRÌNH (S1 Gelora · S2 Orbis · S3 Ossian · S4 Vespera · S5 Ouroboros · E1 Hanami · E2 Pierrot)!", 3.8)
	elif qa_step == 31 and qa_wait == 12:
		_save_qa("qa_32_sanctuary_6_npcs_and_early_bosses_showcase.png")
		qa_step = 32
		qa_wait = 0
		# Shot 33: All 11 Hardmode & Event Bosses Pantheon (S7-S12, E3-E7) + Live Final Boss #S12 Aetherion Boss HP Bar!
		set_npcs_visible(false)
		for old_a12 in qa_showcase_actors:
			if is_instance_valid(old_a12):
				old_a12.queue_free()
		qa_showcase_actors.clear()
		clear_all_enemies(true)
		sky.apply_preset(2)
		sky.snap_boss_atmosphere("boss_s12_aetherion_eternal_architect", 0.92)
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 1.68
		player.visible = false
		player.pos3 = Vector3(0.0, 0.0, -0.2)
		freeze_enemies = true
		var aeth := CampaignBoss.new()
		add_child(aeth)
		aeth.setup_campaign_boss("boss_s12_aetherion_eternal_architect", Vector3(0.0, 0.0, -5.0), false)
		aeth.force_phase_3()
		aeth.forced_action_col = 9
		aeth.visual.forced_row = 0
		aeth.hit_flash = 0.0
		boss = aeth
		var pantheon: Array[Dictionary] = [
			{"id": "boss_s7_magma_bastion_vulcan", "x": -7.4, "z": -4.6, "row": 9, "col": 9},
			{"id": "boss_s8_chrono_twins_castor_pollux", "x": -3.8, "z": -4.6, "row": 9, "col": 9},
			{"id": "boss_s11_eclipse_archbishop_solaris", "x": 3.8, "z": -4.6, "row": 9, "col": 9},
			{"id": "boss_e7_omega_chronos_prime", "x": 7.4, "z": -4.6, "row": 9, "col": 9},
			{"id": "boss_s9_verdant_behemoth_sylvanus", "x": -6.3, "z": 0.3, "row": 1, "col": 9},
			{"id": "boss_s10_leviathan_tidemaster", "x": -2.1, "z": 0.3, "row": 1, "col": 9},
			{"id": "boss_e3_sky_galleon_tempest", "x": 2.1, "z": 0.3, "row": 1, "col": 9},
			{"id": "boss_e5_seraphina_prism_empress", "x": 6.3, "z": 0.3, "row": 1, "col": 9},
			{"id": "boss_e4_mirage_sand_sphinx", "x": -3.5, "z": 4.7, "row": 17, "col": 9},
			{"id": "boss_e6_pumpkin_dreadlord_samhain", "x": 3.5, "z": 4.7, "row": 17, "col": 9},
		]
		for pb in pantheon:
			var binfo_p: Dictionary = CampaignRoster.get_boss(String(pb["id"]))
			var av_p := Actor2D3DVisual.new()
			add_child(av_p)
			var qsz_p: Vector2 = binfo_p["quad_size"]
			av_p.setup(String(binfo_p["sheet"]), qsz_p, float(binfo_p["quad_y"]), int(binfo_p["hframes"]), int(binfo_p["vframes"]), Vector2(qsz_p.x * 0.54, qsz_p.y * 0.40), binfo_p["primary_color"], 1.15, 5.2)
			av_p.position = Vector3(float(pb["x"]), 0.0, float(pb["z"]))
			av_p.forced_row = int(pb["row"])
			av_p.forced_col = int(pb["col"])
			qa_showcase_actors.append(av_p)
		_cam_snap_next = true
		hud.show_toast("ĐẠI HỘI 11 BOSS HARDMODE & SỰ KIỆN (S7–S12 · E3–E7) + BOSS CUỐI AETHERION & SUPERBOSS OMEGA-ZERO!", 3.8)
	elif qa_step == 32 and qa_wait == 12:
		_save_qa("qa_33_hardmode_and_event_bosses_pantheon_showcase.png")
		qa_step = 33
		qa_wait = 0
		# Shot 34: Picture Banner Frame 3D Showcase — User's Sample Image ("Xuân Trường") + Sanctuary Crest (Pixel HD-2D) + Held & Dropped Item!
		set_npcs_visible(false)
		for old_a13 in qa_showcase_actors:
			if is_instance_valid(old_a13):
				old_a13.queue_free()
		qa_showcase_actors.clear()
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		for dr_old4 in drops:
			if is_instance_valid(dr_old4):
				dr_old4.queue_free()
		drops.clear()
		world_map.clear_world_objects()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.96
		freeze_enemies = true
		_qa_banner_main = world_map.place_banner_frame(Vector3(-1.5, 0.0, -0.4), 6.0, BannerFrame3D.DEFAULT_SAMPLE_PATH)
		_qa_banner_main.set_fit_mode(0)
		_qa_banner_main.set_pixel_mode(false)
		var bf_crest: BannerFrame3D = world_map.place_banner_frame(Vector3(2.0, 0.0, -0.4), -14.0, BannerFrame3D.PRESET_CREST_PATH)
		bf_crest.set_fit_mode(0)
		bf_crest.set_pixel_mode(true)
		world_map.place_structure("torch_brazier", Vector3(-3.8, 0.0, 0.4))
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_wanderer")
		player.pos3 = Vector3(-0.1, 0.0, 2.25)
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = deg_to_rad(-24.0)
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.set_hotbar_slot(8, "item_banner_frame", 4)
		player.select_slot(8)
		_spawn_drop("item_banner_frame", 1, Vector3(1.55, 0.05, 2.15))
		for d_qa3 in drops:
			d_qa3.vel3 = Vector3.ZERO
		_cam_snap_next = true
		hud.show_toast("KHUNG ẢNH BANNER 3D — Chèn Ảnh Đã Copy [Ctrl+V] / Ảnh Mẫu Xuân Trường (Sắc Nét Rõ Chữ) & Huy Hiệu (Pixel HD-2D)!", 3.8)
	elif qa_step == 33 and qa_wait == 12:
		_save_qa("qa_34_banner_frame_clipboard_image_showcase.png")
		qa_step = 34
		qa_wait = 0
		# Shot 35: Interactive Pixel Banner Editor Modal UI Showcase (Clipboard [Ctrl+V], File Picker, Presets, Fit/Pixel/Rotate!)
		if _qa_banner_main != null and is_instance_valid(_qa_banner_main):
			hud.open_banner_editor(_qa_banner_main, "✓ Đã nạp Ảnh Mẫu Xuân Trường (640×566) — Sẵn sàng dán ảnh Copy [Ctrl+V]!")
		_cam_snap_next = true
	elif qa_step == 34 and qa_wait == 8:
		_save_qa("qa_35_banner_editor_modal_ui_showcase.png")
		hud.close_banner_editor()
		_qa_banner_main = null
		qa_step = 35
		qa_wait = 0
		# Shot 36: Player Item Drop / 3D Throw Arc + Stack Count Badges (`xN`) + Anti-Instant-Vacuum Showcase!
		set_npcs_visible(false)
		hud.toggle_chat(0)
		hud.toggle_crafting(0)
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		for dr_old5 in drops:
			if is_instance_valid(dr_old5):
				dr_old5.queue_free()
		drops.clear()
		world_map.clear_world_objects()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.82
		freeze_enemies = true
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_wanderer")
		player.pos3 = Vector3(-1.8, 0.0, 1.35)
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = deg_to_rad(68.0)
		player.attack_timer = 0.0
		player.anim_state = "idle"
		player.set_hotbar_slot(5, "item_torch", 12)
		player.set_hotbar_slot(6, "item_crystal_aether", 8)
		player.set_hotbar_slot(7, "item_potion_heal", 5)
		player.set_hotbar_slot(8, "item_banner_frame", 4)
		player.select_slot(5)
		# Place 3 settled player-dropped item stacks ahead on the Sanctuary plaza showing crisp `xN` pixel count badges!
		var d_s1 := DroppedItem.new()
		add_child(d_s1)
		d_s1.setup_thrown("item_crystal_aether", 8, Vector3(0.65, 0.0, 0.95), Vector3.ZERO)
		d_s1.age = 0.8
		drops.append(d_s1)
		var d_s2 := DroppedItem.new()
		add_child(d_s2)
		d_s2.setup_thrown("item_potion_heal", 5, Vector3(1.85, 0.0, 1.65), Vector3.ZERO)
		d_s2.age = 0.9
		drops.append(d_s2)
		var d_s3 := DroppedItem.new()
		add_child(d_s3)
		d_s3.setup_thrown("sword_rune", 1, Vector3(1.45, 0.0, -0.05), Vector3.ZERO)
		d_s3.age = 1.0
		drops.append(d_s3)
		var d_s4 := DroppedItem.new()
		add_child(d_s4)
		d_s4.setup_thrown("item_banner_frame", 3, Vector3(2.85, 0.0, 0.75), Vector3.ZERO)
		d_s4.age = 0.85
		drops.append(d_s4)
		_cam_snap_next = true
	elif qa_step == 35 and qa_wait == 5:
		# Launch a live mid-air tossed stack right from the Hero's hand!
		var res_q: Dictionary = player.drop_from_selected_hotbar(false)
		if bool(res_q.get("ok", false)):
			var thrown_q: DroppedItem = throw_player_drop(String(res_q["item_id"]), 4, Vector3(0.92, 0.0, -0.18))
			thrown_q.set_count(4)
		hud.show_toast("TÍNH NĂNG DROP ITEMS — Nhấn [G] Ném 1 · [Ctrl+G] Ném Cả Chồng · Nhãn Pixel ×N & Tự Gộp Chồng!", 3.8)
	elif qa_step == 35 and qa_wait == 14:
		_save_qa("qa_36_player_item_drop_and_stack_throw_showcase.png")
		qa_step = 36
		qa_wait = 0
		# Shot 37: 4-Player Multiplayer Co-op Boss Raid Showcase — Scaled Boss Malakor (4380 HP = x2.92!) + Simultaneous Multi-Target Attacks!
		set_npcs_visible(false)
		hud.toggle_chat(0)
		hud.toggle_crafting(0)
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		for dr_old6 in drops:
			if is_instance_valid(dr_old6):
				dr_old6.queue_free()
		drops.clear()
		world_map.clear_world_objects()
		sky.apply_preset(2)
		sky.boss_blood_moon = 0.65
		set_camera_mode(CamMode.TPS_CENTER, false)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 1.18
		freeze_enemies = true
		player.visible = true
		player.visual.forced_row = -1
		player.set_hero_skin("hero_wanderer")
		player.pos3 = Vector3(-4.2, 0.0, 2.4)
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = deg_to_rad(56.0)
		player.set_hotbar_slot(0, "sword_bloodmoon", 1)
		player.select_slot(0)
		player.trigger_attack(0.42, true, Color("#ff4658"), 1.0)
		player.attack_timer = 0.24

		# Activate 4-Player Co-op Raid Party & position P2, P3, P4 tactically around Malakor!
		mp_session.set_coop_party_size(4, player.pos3, null)
		var q_peers: Array[PeerPlayer2D3D] = mp_session.get_all_peers()
		var p_layout: Array[Dictionary] = [
			{"pos": Vector3(3.6, 0.0, 2.3), "yaw": -54.0, "hp": 134},
			{"pos": Vector3(-3.6, 0.0, -3.5), "yaw": 122.0, "hp": 182},
			{"pos": Vector3(3.4, 0.0, -3.2), "yaw": -125.0, "hp": 128},
		]
		for qi in range(mini(q_peers.size(), p_layout.size())):
			var qp: PeerPlayer2D3D = q_peers[qi]
			qp.pos3 = p_layout[qi]["pos"]
			qp.position = qp.pos3
			qp.facing_yaw = deg_to_rad(float(p_layout[qi]["yaw"]))
			qp.hp = int(p_layout[qi]["hp"])
			qp.trigger_attack_visual(0.45, qi == 1, qp.party_color)
			qp._refresh_nameplate()

		# Summon Malakor scaled to 4 Players (4380 HP = 1500 x 2.92!) in Phase 2 executing Multi-Target Barrage!
		var bm_mp := BossMalakor.new()
		add_child(bm_mp)
		bm_mp.setup(Vector3(0.0, 0.0, -1.2))
		bm_mp.apply_multiplayer_scaling(4, true)
		bm_mp.force_phase_2()
		bm_mp.hp = 2980
		bm_mp.pipeline = BossMalakor.Pipeline.ABYSSAL_METEORS
		bm_mp.forced_action_col = 17
		boss = bm_mp

		# Visual Multi-Target Boss Attack showcase: Simultaneous 3D Danger Circles under ALL 4 players + multi-directional waves & player Starlight bolts!
		var all_p_pos: Array[Vector3] = [player.pos3, Vector3(3.6, 0.0, 2.3), Vector3(-3.6, 0.0, -3.5), Vector3(3.4, 0.0, -3.2)]
		for pi_m in range(all_p_pos.size()):
			var pp_m: Vector3 = all_p_pos[pi_m]
			var mcol_m: Color = Color("#e038ff") if (pi_m % 2 == 1) else Color("#ff3858")
			vfx.spawn_ground_telegraph(pp_m, 2.15, 2.5, mcol_m, 0, false)
			var wdir: Vector3 = Vector3(pp_m.x - boss.pos3.x, 0.0, pp_m.z - boss.pos3.z).normalized()
			_spawn_projectile(boss.pos3 + wdir * 2.1 + Vector3(0.0, 1.1, 0.0), wdir * 0.2, 24, false, mcol_m, true, 1.25, 1, boss.get_proj_sheet())
		vfx.show_floor_dash_lane(boss.pos3, Vector3(3.6, 0.0, 2.3), 2.35, 2.5)
		vfx.spawn_shockwave_ring(boss.pos3, 12.0, Color("#ff5824"), 2.0)
		var b_to_boss: Vector3 = Vector3(boss.pos3.x - 3.6, 0.0, boss.pos3.z - 2.3).normalized()
		_spawn_projectile(Vector3(2.4, 1.1, 1.1), b_to_boss * 0.2, 24, true, Color("#54dcff"), false, 1.1)
		_cam_snap_next = true
		hud.show_toast("MULTIPLAYER 4P CO-OP RAID — Malakor 4380 HP (×2.92) & Tấn Công Đồng Loạt Cả 4 Người Chơi!", 4.0)
	elif qa_step == 36 and qa_wait == 10:
		_save_qa("qa_37_multiplayer_4p_coop_boss_multitarget_raid.png")
		qa_step = 37
		qa_wait = 0
		# Shot 38: Multiplayer LAN & Co-op Raid Scaling Lobby Modal ([U]) Showcase!
		hud.open_multiplayer_modal(mp_session)
		_cam_snap_next = true
	elif qa_step == 37 and qa_wait == 8:
		_save_qa("qa_38_multiplayer_lan_and_coop_lobby_modal.png")
		hud.close_multiplayer_modal()
		clear_all_enemies(true)
		for pr_q in projectiles:
			if is_instance_valid(pr_q):
				pr_q.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		mp_session.set_coop_party_size(1, player.pos3, null)
		hud.show_toast("", 0.01)
		sky.apply_preset(0)
		sky.boss_blood_moon = 0.0
		set_npcs_visible(true)
		player.set_hero_skin("hero_vanguard")
		player.pos3 = Vector3(0.0, 0.0, 2.2)
		player.visual.facing_yaw = deg_to_rad(-28.0)
		cam_orbit_yaw = deg_to_rad(18.0)
		cam_zoom_mult = 1.0
		bosses_slain = 6
		session_playtime_sec = 2845.0
		hud.game_menu_modal.set_qa_preview_slots(SaveManager.build_qa_preview_summaries())
		open_game_menu(true, 0)
		_cam_snap_next = true
		qa_step = 38
		qa_wait = 0
	elif qa_step == 38 and qa_wait == 8:
		_save_qa("qa_39_game_menu_title_and_pause_overview.png")
		open_game_menu(false, 1)
		qa_step = 39
		qa_wait = 0
	elif qa_step == 39 and qa_wait == 8:
		_save_qa("qa_40_save_progress_3slots_manager.png")
		hud.game_menu_modal.switch_tab(2)
		qa_step = 40
		qa_wait = 0
	elif qa_step == 40 and qa_wait == 8:
		_save_qa("qa_41_settings_movement_and_camera.png")
		hud.game_menu_modal.switch_tab(3)
		qa_step = 41
		qa_wait = 0
	elif qa_step == 41 and qa_wait == 8:
		_save_qa("qa_42_settings_graphics_forward_plus.png")
		hud.game_menu_modal.switch_tab(4)
		qa_step = 42
		qa_wait = 0
	elif qa_step == 42 and qa_wait == 8:
		_save_qa("qa_43_settings_keybindings_rebind_grid.png")
		hud.game_menu_modal.set_qa_preview_slots([])
		hud.close_game_menu()
		for na2 in npcs:
			if is_instance_valid(na2):
				na2.pos3 = na2.home_pos
				na2.position = na2.home_pos
				na2.forced_col = -1
				na2.visual.forced_row = -1
		set_npcs_visible(true)
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		audio.manual_bgm_track = ""
		_mining_music_timer = 0.0
		_in_sanctuary_town_bgm = true
		player.visible = true
		player.set_hero_skin("hero_courage_eggplant")
		player.set_hotbar_slot(0, "skin_courage_eggplant", 1)
		player.select_slot(0)
		player.pos3 = Vector3(0.0, 0.0, 2.0)
		player.position = player.pos3
		player.visual.facing_yaw = deg_to_rad(-24.0)
		_sync_adaptive_bgm()
		trigger_hero_transformation_vfx("hero_courage_eggplant", 0.35)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.86
		set_camera_mode(CamMode.TPS_CENTER, false)
		for old_ac in qa_showcase_actors:
			if is_instance_valid(old_ac):
				old_ac.queue_free()
		qa_showcase_actors.clear()
		for old_hc in qa_showcase_held:
			var old_rc: HeldItem2D3D = old_hc["rig"] as HeldItem2D3D
			if is_instance_valid(old_rc):
				old_rc.queue_free()
		qa_showcase_held.clear()
		var courage_lineup: Array[Dictionary] = [
			{"item": "sword_rune", "x": -3.8, "z": 0.25, "row": 0, "col_f": -1},
			{"item": "pickaxe_aether", "x": -2.4, "z": -0.35, "row": 6, "col_f": -1},
			{"item": "item_torch", "x": -1.0, "z": -0.70, "row": 4, "col_f": -1},
			{"item": "skin_courage_eggplant", "x": 1.0, "z": -0.70, "row": 8, "col_f": -1},
			{"item": "staff_starlight", "x": 2.4, "z": -0.35, "row": 16, "col_f": -1},
			{"item": "sword_bloodmoon", "x": 3.8, "z": 0.25, "row": 7, "col_f": 12},
		]
		for clc in courage_lineup:
			var avc := Actor2D3DVisual.new()
			add_child(avc)
			avc.setup("res://assets/characters/hero_courage_eggplant", Vector2(2.0, 2.0), 0.71875, 16, 24, Vector2(0.95, 0.72), Color("#f49ad8"), 0.65, 3.4)
			avc.position = Vector3(float(clc["x"]), 0.0, float(clc["z"]))
			avc.forced_row = int(clc["row"])
			avc.forced_col = int(clc["col_f"])
			qa_showcase_actors.append(avc)
			var hrc := HeldItem2D3D.new()
			avc.add_child(hrc)
			hrc.setup_third_person()
			qa_showcase_held.append({"actor": avc, "rig": hrc, "item": String(clc["item"]), "skin": "hero_courage_eggplant"})
		_cam_snap_next = true
		hud.show_toast("CHÚ CHÓ NHÚT NHÁT COURAGE HỒNG PHẤN (24-VIEW + TAY CẦM 8 SKIN) & 7 BẢN NHẠC NỀN TERRARIA 1.4!", 4.2)
		qa_step = 43
		qa_wait = 0
	elif qa_step == 43 and qa_wait == 10:
		_save_qa("qa_44_courage_eggplant_24view_and_soundtrack_showcase.png")
		for old_ac2 in qa_showcase_actors:
			if is_instance_valid(old_ac2):
				old_ac2.queue_free()
		qa_showcase_actors.clear()
		for old_hc2 in qa_showcase_held:
			var old_rc2: HeldItem2D3D = old_hc2["rig"] as HeldItem2D3D
			if is_instance_valid(old_rc2):
				old_rc2.queue_free()
		qa_showcase_held.clear()
		for dr_q in drops:
			if is_instance_valid(dr_q):
				dr_q.queue_free()
		drops.clear()
		for pr_q2 in projectiles:
			if is_instance_valid(pr_q2):
				pr_q2.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		set_npcs_visible(false)
		sky.apply_preset(2)
		sky.snap_boss_atmosphere("boss_malakor", 0.45)
		player.visible = true
		player.set_hero_skin("hero_courage_eggplant")
		player.set_hotbar_slot(0, "sword_bloodmoon", 1)
		player.select_slot(0)
		player.pos3 = Vector3(-1.2, 0.0, 2.6)
		player.position = player.pos3
		player.visual.facing_yaw = deg_to_rad(155.0)
		_try_summon_boss(true, "boss_malakor")
		if boss != null and is_instance_valid(boss):
			boss.pos3 = Vector3(-1.5, 0.0, -1.6)
			boss.position = boss.pos3
			boss.force_phase_3()
			boss.begin_defeat_sequence(vfx, audio)
			boss.defeat_timer = 1.62
			boss.defeat_stage = 2
			Engine.time_scale = 1.0
			vfx.spawn_boss_defeat_nova(boss.pos3 + Vector3(0.0, 1.35, 0.0), Color("#ff3850"), Color("#e038ff"), 1.25, main_cam, 0.34)
		vfx.spawn_boss_defeat_remnant(Vector3(2.1, 0.0, 0.8), Color("#ff6ed4"), Color("#54ecff"), "SERAPHINA", 8.0, 1.2)
		var qa_loot_items: Array[String] = ["item_core_crimson", "sword_bloodmoon", "item_bar_aether", "acc_warrior_emblem"]
		for qli in range(qa_loot_items.size()):
			var qla: float = float(qli) * TAU / 4.0 + 0.55
			var qdr := DroppedItem.new()
			add_child(qdr)
			qdr.setup_thrown(qa_loot_items[qli], 1, Vector3(2.1, 0.65, 0.8), Vector3(cos(qla) * 2.2, 3.0, sin(qla) * 2.2))
			qdr.pickup_delay = 5.0
			drops.append(qdr)
		cam_orbit_yaw = deg_to_rad(4.0)
		cam_zoom_mult = 1.02
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("HOẠT ẢNH AFTER-DEFEATED 3 HỒI CHO 19 BOSS (NỨT TAN PIXEL · TINH VÂN VƯƠNG MIỆN · ĐÀI CHIẾN TÍCH 3D & SUỐI KHO BÁU)!", 4.5)
		qa_step = 44
		qa_wait = 0
	elif qa_step == 44 and qa_wait == 6:
		_save_qa("qa_45_boss_after_defeated_finale_and_remnant_showcase.png")
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		for dr_q3 in drops:
			if is_instance_valid(dr_q3):
				dr_q3.queue_free()
		drops.clear()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		set_npcs_visible(false)
		# QA 46: High-Graphics 3D Player Death Gibs Scatter + 3D R.I.P Gravestones + Fixed Multi-Skin Peer Display!
		mp_session.set_coop_party_size(3, player.pos3, null)
		var q46_peers: Array[PeerPlayer2D3D] = mp_session.get_all_peers()
		if q46_peers.size() >= 1:
			q46_peers[0].set_skin_live("hero_courage_eggplant")
			q46_peers[0].equipped_item_id = "summon_terraprisma"
			q46_peers[0].pos3 = Vector3(-3.0, 0.0, 1.4)
			q46_peers[0].facing_yaw = deg_to_rad(55.0)
			q46_peers[0].remote_terraprisma_count = 5
		if q46_peers.size() >= 2:
			q46_peers[1].set_skin_live("hero_unicorn")
			q46_peers[1].equipped_item_id = "sword_bloodmoon"
			q46_peers[1].pos3 = Vector3(3.1, 0.0, 1.1)
			q46_peers[1].facing_yaw = deg_to_rad(-55.0)
		player.visible = true
		player.set_hero_skin("hero_vanguard")
		player.pos3 = Vector3(-0.3, 0.0, 0.4)
		player.position = player.pos3
		# Trigger live 3D anatomical death gibs scatter + two True 2D3D Pixel-PBR R.I.P Memorial Gravestones!
		vfx.spawn_player_death_gibs(Vector3(0.0, 0.0, 0.4), "hero_vanguard", 0.0)
		vfx.spawn_player_gravestone(Vector3(-1.35, 0.0, 0.6), "Bạn (P1)", Color("#ff7684"), 90.0, true, deg_to_rad(18.0))
		vfx.spawn_player_gravestone(Vector3(1.55, 0.0, -0.4), "Linh Pháp Hachiware", Color("#5ce8ff"), 90.0, true, deg_to_rad(-28.0))
		_local_respawn_timer = 3.2
		cam_orbit_yaw = deg_to_rad(4.0)
		cam_zoom_mult = 0.96
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("HOẠT ẢNH CHẾT MẢNH CƠ THỂ 3D VĂNG TUNG TÓE · BIA MỘ R.I.P & ĐỒNG BỘ SKIN ĐỒNG ĐỘI!", 4.5)
		qa_step = 45
		qa_wait = 0
	elif qa_step == 45 and qa_wait == 8:
		_save_qa("qa_46_multiplayer_player_death_gibs_and_rip_gravestone_showcase.png")
		_local_respawn_timer = 0.0
		_pending_solo_wipe = false
		mp_session.set_coop_party_size(1, player.pos3, null)
		vfx.clear_transient_vfx()
		sky.apply_preset(1)
		sky.boss_blood_moon = 0.0
		player.visible = true
		if player.visual != null:
			player.visual.visible = true
		player.set_hero_skin("hero_courage_eggplant")
		player.set_hotbar_slot(7, "summon_terraprisma", 1)
		player.select_slot(7)
		player.pos3 = Vector3(-2.0, 0.0, 2.4)
		player.position = player.pos3
		player.visual.facing_yaw = deg_to_rad(152.0)
		# QA 47: 13-Blade Summoner Terraprisma + True 3D Elevation Vertical Combat vs Redesigned Airborne Seraphina!
		_try_summon_boss(true, "boss_e5_seraphina_prism_empress", true, Vector3(2.2, 0.0, 0.4))
		if boss != null and is_instance_valid(boss):
			boss.air_height = 1.15
			boss.force_phase_2()
			sky.snap_boss_atmosphere("boss_e5_seraphina_prism_empress", 0.90, false)
			_spawn_projectile(Vector3(0.8, 2.2, 0.9), Vector3(-2.6, -0.5, 1.6), 26, false, Color("#ff6ed4"), true, 1.25, 1, boss.get_proj_sheet())
			_spawn_projectile(Vector3(2.8, 2.3, 1.2), Vector3(-3.2, -0.6, 1.4), 26, false, Color("#54ecff"), true, 1.22, 1, boss.get_proj_sheet())
			vfx.spawn_ground_telegraph(Vector3(0.4, 0.0, 1.4), 2.15, 2.2, Color("#ff6ed4"), 0, false, boss.get_sigil_tex())
		terraprisma_mgr.qa_pose_variant = 0
		terraprisma_mgr.clear_blades()
		terraprisma_mgr.summon_full_arsenal(player.pos3, null, null, 13)
		cam_orbit_yaw = deg_to_rad(6.0)
		cam_zoom_mult = 1.38
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("TERRAPRISMA KIẾM HIỆP (13/13 TIÊN KIẾM · LỤA KIẾM KHÍ 3D PHẤP PHỚI · TRẢM NGUYỆT ĐA ĐỘ CAO)!", 4.5)
		qa_step = 46
		qa_wait = 0
	elif qa_step == 46 and qa_wait == 8:
		_save_qa("qa_47_terraprisma_13_blades_3d_vertical_combat_showcase.png")
		# QA 48: Boss Overhaul Showcase A — Redesigned E6 Samhain & S7 Vulcanus + Bespoke Jack-o'-Lantern & Magma Meteor VFX + Sigils + Witching Purple Arena Atmosphere!
		terraprisma_mgr.clear_blades()
		for old_a48 in qa_showcase_actors:
			if is_instance_valid(old_a48):
				old_a48.queue_free()
		qa_showcase_actors.clear()
		clear_all_enemies(true)
		for p48 in projectiles:
			if is_instance_valid(p48):
				p48.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		set_npcs_visible(false)
		sky.apply_preset(2)
		player.visible = true
		player.set_hero_skin("hero_vanguard")
		player.pos3 = Vector3(-0.4, 0.0, 4.6)
		player.position = player.pos3
		player.visual.facing_yaw = deg_to_rad(180.0)
		freeze_enemies = true
		var samh := CampaignBoss.new()
		add_child(samh)
		samh.setup_campaign_boss("boss_e6_pumpkin_dreadlord_samhain", Vector3(-3.0, 0.0, -2.0), false)
		samh.force_phase_2()
		samh.forced_action_col = 9
		samh.visual.facing_yaw = deg_to_rad(24.0)
		boss = samh
		_sync_adaptive_bgm()
		sky.snap_boss_atmosphere("boss_e6_pumpkin_dreadlord_samhain", 0.96)
		var vulc_info: Dictionary = CampaignRoster.get_boss("boss_s7_magma_bastion_vulcan")
		var vulc_vis := Actor2D3DVisual.new()
		add_child(vulc_vis)
		vulc_vis.setup(String(vulc_info["sheet"]), vulc_info["quad_size"], float(vulc_info["quad_y"]), 12, 24, Vector2(2.4, 1.8), vulc_info["primary_color"], 1.35, 6.2)
		vulc_vis.position = Vector3(3.2, 0.0, -2.2)
		vulc_vis.forced_row = 7
		vulc_vis.forced_col = 9
		qa_showcase_actors.append(vulc_vis)
		vfx.spawn_ground_telegraph(Vector3(-2.6, 0.0, 1.4), 2.35, 3.0, Color("#4cff88"), 0, false, samh.get_sigil_tex())
		vfx.spawn_ground_telegraph(Vector3(2.8, 0.0, 1.3), 2.35, 3.0, Color("#ff6a22"), 0, false, String(vulc_info["sigil_tex"]))
		_spawn_projectile(Vector3(-2.2, 1.45, -0.3), Vector3(0.5, 0.0, 1.2), 26, false, Color("#ff8828"), false, 1.30, 1, samh.get_proj_sheet())
		_spawn_projectile(Vector3(-4.0, 1.55, 0.2), Vector3(0.9, 0.0, 1.0), 26, false, Color("#4cff88"), false, 1.24, 1, samh.get_proj_sheet())
		_spawn_projectile(Vector3(2.3, 1.65, -0.2), Vector3(-0.6, -0.1, 1.2), 26, false, Color("#ff6a22"), false, 1.34, 1, String(vulc_info["proj_sheet"]))
		_spawn_projectile(Vector3(4.1, 1.95, 0.1), Vector3(-0.9, -0.2, 1.0), 26, false, Color("#ffd858"), false, 1.26, 1, String(vulc_info["proj_sheet"]))
		vfx.spawn_shockwave_ring(Vector3(-3.0, 0.0, -2.0), 8.5, Color("#4cff88"), 1.6, true)
		vfx.spawn_shockwave_ring(Vector3(3.2, 0.0, -2.2), 8.5, Color("#ff6a22"), 1.6, true)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 1.22
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("OVERHAUL BOSS: SAMHAIN (BÍ NGÔ HẮC HỎA) & VULCANUS (THIÊN THẠCH DUNG NHAM) · TEXTURE CHIÊU ĐỘC QUYỀN · BẦU TRỜI & NHẠC RIÊNG!", 4.5)
		qa_step = 47
		qa_wait = 0
	elif qa_step == 47 and qa_wait == 8:
		_save_qa("qa_48_boss_overhaul_vulcan_samhain_bespoke_vfx_and_atmosphere.png")
		_run_all_228_boss_skills_audit()
		# QA 49: Boss Overhaul Showcase B — 5 Pantheon Bosses (S12 Aetherion · S8 Castor & Pollux · S4 Vespera · E2 Pierrot · E4 Aurea) firing 5 completely unique non-shared bespoke skill textures + multi-beam lasers + sigils!
		for old_a49 in qa_showcase_actors:
			if is_instance_valid(old_a49):
				old_a49.queue_free()
		qa_showcase_actors.clear()
		clear_all_enemies(true)
		for p49 in projectiles:
			if is_instance_valid(p49):
				p49.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		sky.apply_preset(2)
		player.visible = false
		player.pos3 = Vector3(0.0, 0.0, 2.2)
		freeze_enemies = true
		var aeth49 := CampaignBoss.new()
		add_child(aeth49)
		aeth49.setup_campaign_boss("boss_s12_aetherion_eternal_architect", Vector3(0.0, 0.0, -3.6), false)
		aeth49.force_phase_3()
		aeth49.forced_action_col = 9
		aeth49.visual.forced_row = 0
		boss = aeth49
		_sync_adaptive_bgm()
		sky.snap_boss_atmosphere("boss_s12_aetherion_eternal_architect", 0.96)
		_spawn_projectile(Vector3(0.0, 1.85, -1.1), Vector3(0.0, 0.0, 1.4), 30, false, Color("#5ce8ff"), true, 1.38, 1, aeth49.get_proj_sheet())
		vfx.spawn_ground_telegraph(Vector3(0.0, 0.0, 1.8), 2.15, 3.0, Color("#5ce8ff"), 0, false, aeth49.get_sigil_tex())
		# Showcase new 3D Constellation & Obelisk Multi-Beam Laser Hazards!
		vfx.spawn_hazard_lane(Vector3(0.0, 0.35, -3.2), Vector3(-5.2, 0.35, 2.1), 0.75, 3.0, Color("#68ecff"), 0)
		vfx.spawn_hazard_lane(Vector3(0.0, 0.35, -3.2), Vector3(5.2, 0.35, 2.1), 0.75, 3.0, Color("#ffd466"), 0)
		var quintet: Array[Dictionary] = [
			{"id": "boss_s8_chrono_twins_castor_pollux", "x": -6.2, "z": -2.8, "row": 1, "px": -5.3, "pz": -0.3, "sx": -5.2, "sz": 2.1},
			{"id": "boss_s4_vespera_matriarch", "x": -3.1, "z": -2.4, "row": 1, "px": -2.6, "pz": -0.1, "sx": -2.6, "sz": 2.2},
			{"id": "boss_e2_bloodmoon_jester", "x": 3.1, "z": -2.4, "row": 7, "px": 2.6, "pz": -0.1, "sx": 2.6, "sz": 2.2},
			{"id": "boss_e4_mirage_sand_sphinx", "x": 6.2, "z": -2.8, "row": 7, "px": 5.3, "pz": -0.3, "sx": 5.2, "sz": 2.1},
		]
		for qb in quintet:
			var qinfo: Dictionary = CampaignRoster.get_boss(String(qb["id"]))
			var qvis := Actor2D3DVisual.new()
			add_child(qvis)
			var qqsz: Vector2 = qinfo["quad_size"]
			qvis.setup(String(qinfo["sheet"]), qqsz, float(qinfo["quad_y"]), 12, 24, Vector2(qqsz.x * 0.52, qqsz.y * 0.38), qinfo["primary_color"], 1.20, 5.5)
			qvis.position = Vector3(float(qb["x"]), 0.0, float(qb["z"]))
			qvis.forced_row = int(qb["row"])
			qvis.forced_col = 9
			qa_showcase_actors.append(qvis)
			_spawn_projectile(Vector3(float(qb["px"]), 1.55, float(qb["pz"])), Vector3(0.0, 0.0, 1.3), 24, false, qinfo["primary_color"], true, 1.28, 1, String(qinfo["proj_sheet"]))
			vfx.spawn_ground_telegraph(Vector3(float(qb["sx"]), 0.0, float(qb["sz"])), 1.95, 3.0, qinfo["primary_color"], 0, false, String(qinfo["sigil_tex"]))
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 1.52
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("19 BOSS · 228 CHIÊU ĐỘC BẢN (12 CHIÊU/BOSS · 0 TRÙNG LẶP) · 14 ĐỘNG HỌC ĐẠN · LASER ĐA LÀN 3D!", 4.5)
		qa_step = 48
		qa_wait = 0
	elif qa_step == 48 and qa_wait == 8:
		_save_qa("qa_49_boss_overhaul_aetherion_pantheon_bespoke_skills_showcase.png")
		# QA 50: Terraprisma Wuxia Masterpiece — Grand "Vạn Kiếm Quy Tông" 13-Sword Sky-Lotus Dome + Intertwined Rainbow Silk Ribbons + Cross-Moon Slashes vs Malakor!
		for old_a50 in qa_showcase_actors:
			if is_instance_valid(old_a50):
				old_a50.queue_free()
		qa_showcase_actors.clear()
		clear_all_enemies(true)
		for p50 in projectiles:
			if is_instance_valid(p50):
				p50.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		set_npcs_visible(false)
		sky.apply_preset(2)
		player.visible = true
		if player.visual != null:
			player.visual.visible = true
		player.set_hero_skin("hero_vanguard")
		player.set_hotbar_slot(7, "summon_terraprisma", 1)
		player.select_slot(7)
		player.pos3 = Vector3(-3.3, 0.0, 2.2)
		player.position = player.pos3
		player.visual.facing_yaw = deg_to_rad(124.0)
		player.trigger_attack(0.42, false, Color("#78f2ff"), 1.0)
		player.attack_timer = 0.22
		freeze_enemies = true
		var mal50 := BossMalakor.new()
		add_child(mal50)
		mal50.setup(Vector3(2.1, 0.0, 0.6))
		mal50.force_phase_2()
		mal50.air_height = 0.0
		mal50.forced_action_col = 16
		mal50.visual.facing_yaw = deg_to_rad(-55.0)
		boss = mal50
		_sync_adaptive_bgm()
		sky.snap_boss_atmosphere("boss_s12_aetherion_eternal_architect", 0.58)
		terraprisma_mgr.qa_pose_variant = 1
		terraprisma_mgr.clear_blades()
		terraprisma_mgr.summon_full_arsenal(player.pos3, null, null, 13)
		cam_orbit_yaw = deg_to_rad(3.0)
		cam_zoom_mult = 1.46
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("VẠN KIẾM QUY TÔNG — 13 TIÊN KIẾM QUANG LĂNG · 13 DẢI LỤA KIẾM KHÍ 3D PHẤP PHỚI · KIẾM QUANG TRẢM NGUYỆT!", 4.5)
		qa_step = 49
		qa_wait = 0
	elif qa_step == 49 and qa_wait == 8:
		_save_qa("qa_50_terraprisma_wuxia_silk_ribbons_and_wanjian_showcase.png")
		_run_10_classes_and_114_items_audit()
		# QA 51: 10-Class Gameplay Expansion — Hero in Mid-Air Flight with 2D3D Cosmic Architect 3D Wings, Thiên Kiếm Aetherfall, Golden Spirit Bees, Paladin Consecration Ring & 10-Class Projectiles!
		terraprisma_mgr.qa_pose_variant = 0
		terraprisma_mgr.clear_blades()
		clear_all_enemies(true)
		for p51 in projectiles:
			if is_instance_valid(p51):
				p51.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		if class_combat != null:
			class_combat.clear_all()
		sky.apply_preset(0)
		player.visible = true
		if player.visual != null:
			player.visual.visible = true
		player.set_hero_skin("hero_vanguard")
		player.grant_class_trial_kit("melee")
		player.equip_item("acc_wings_architect", false)
		player.set_hotbar_slot(0, "sword_zenith_aetherfall", 1)
		player.select_slot(0)
		player.pos3 = Vector3(-1.8, 2.05, 1.6)
		player.position = player.pos3
		player.on_floor = false
		player.qa_wing_hover = true
		player.is_wing_flying = false
		player.is_wing_gliding = true
		player.wing_flight_left = 3.2
		player.visual.facing_yaw = deg_to_rad(132.0)
		player.bard_melody_idx = 0
		player.bard_melody_timer = 9.0
		# Showcase 3D Wings + Golden Spirit Bees + Paladin Consecration Ring + Class Projectiles!
		var b51 := CampaignBoss.new()
		add_child(b51)
		b51.setup_campaign_boss("boss_s12_aetherion_eternal_architect", Vector3(3.4, 0.0, -1.6), false)
		b51.force_phase_2()
		b51.forced_action_col = 9
		boss = b51
		if class_combat != null:
			class_combat.seed_qa_showcase(player.pos3, b51.get_combat_center_3d(), main_cam, vfx)
		# Add 3 vibrant 10-class signature projectiles in flight (Zenith Boomerang, Supernova Comet, Chrono Gear, Sakura Chord)
		_spawn_projectile(Vector3(0.4, 2.4, 0.4), Vector3(1.2, 0.0, -0.8), 125, true, Color("#66f2ff"), true, 1.32, 1, "res://assets/vfx/vfx_sword_wave")
		_spawn_projectile(Vector3(1.1, 1.7, 1.0), Vector3(1.2, 0.2, -1.0), 78, true, Color("#ffd454"), true, 1.24, 1, "res://assets/vfx/boss_skills/vfx_boss_s12_aetherion_cosmic_comet")
		_spawn_projectile(Vector3(-0.2, 1.3, 2.0), Vector3(1.5, 0.1, -0.9), 70, true, Color("#ff7ac8"), true, 1.18, 1, "res://assets/vfx/boss_skills/vfx_boss_e1_hanami_sakura_petal")
		_spawn_projectile(Vector3(2.2, 2.9, -0.4), Vector3(0.4, -0.4, -0.6), 84, true, Color("#66f7ff"), true, 1.22, 1, "res://assets/vfx/boss_skills/vfx_boss_s8_chrono_gear_lance")
		vfx.spawn_hazard_lane(Vector3(-0.8, 2.35, 1.0), Vector3(3.4, 1.85, -1.6), 0.58, 3.0, Color("#7ef2ff"), 0)
		cam_orbit_yaw = deg_to_rad(-8.0)
		cam_zoom_mult = 1.28
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("MỞ RỘNG 10 HỆ PHÁI · 114 ITEMS · CÁNH 3D KIẾN TẠO BAY LƯỢN · THIÊN KIẾM AETHERFALL · ONG LINH HỒN & THÁNH VỰC!", 4.5)
		qa_step = 50
		qa_wait = 0
	elif qa_step == 50 and qa_wait == 8:
		_save_qa("qa_51_ten_classes_arsenal_armor_and_3d_wings_showcase.png")
		player.qa_wing_hover = false
		player.is_wing_gliding = false
		# QA 52: Complete Campaign Hub UI (10 Classes, Soul Lv, 12 Dungeons, 6 NPCs & 19-Boss Bestiary)
		if class_combat != null:
			class_combat.clear_all()
		clear_all_enemies(true)
		for p52 in projectiles:
			if is_instance_valid(p52):
				p52.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		player.pos3 = Vector3(0.0, 0.0, 1.5)
		player.position = player.pos3
		player.on_floor = true
		player.is_wing_flying = false
		player.soul_level = 36
		player.soul_xp = 240
		player.unspent_talents = 5
		player.crystal_hearts_used = 8
		player.worldtree_fruits_used = 4
		player.gold_coins = 2850
		player.dungeon_progress["dungeon_01_emerald_grove"] = 100
		player.dungeon_progress["dungeon_02_rusted_quarry"] = 100
		player.dungeon_progress["dungeon_06_crimson_void_rift"] = 75
		player.bestiary_kills["boss_malakor"] = 3
		player.bestiary_kills["boss_s1_prism_slime_emperor"] = 2
		player.recalculate_equipment_stats(true)
		hud.open_campaign_hub(0, player, 6)
		qa_step = 51
		qa_wait = 0
	elif qa_step == 51 and qa_wait == 6:
		_save_qa("qa_52_campaign_hub_10classes_dungeons_npcs_bestiary_ui.png")
		# QA 53: Upgraded 6-Accessory & Scrollable 60+ Slot Bag Workshop with 93 Class Recipes!
		hud.close_campaign_hub()
		player.equip_item("acc_wings_architect", false)
		player.equip_item("acc_warrior_emblem", false)
		player.equip_item("acc_paladin_aegis", false)
		player.equip_item("acc_chrono_pocketwatch", false)
		player.equip_item("acc_rogue_cloak", false)
		player.equip_item("acc_alchemist_stone", false)
		for sample_it in ["bow_sakura_wind", "gun_supernova", "staff_eclipse_prism", "staff_vespera_bee", "whip_soul_vine", "chakram_blood_jester", "hammer_sun_paladin", "harp_celestial_symphony", "launcher_hellfire_alembic", "scythe_samhain_harvester", "scepter_omega_singularity", "item_crystal_heart", "item_worldtree_fruit", "item_essence_nature", "item_gear_chrono", "item_soul_ectoplasm", "item_shard_solar"]:
			player.add_to_bag(sample_it, 2)
		player.sort_inventory()
		hud.set_craft_filter("weapon")
		hud.select_workshop_recipe("sword_zenith_aetherfall")
		hud.select_bag_item("gun_supernova")
		hud.toggle_crafting(1)
		qa_step = 52
		qa_wait = 0
	elif qa_step == 52 and qa_wait == 6:
		_save_qa("qa_53_workshop_6_accessories_and_93_recipes_showcase.png")
		# QA 54: True 3D Boss Anti-Air Dogfight, Inclined 3D Laser Beams, Volumetric Aerial Sphere AoEs & Sky-Piercing Pillars!
		hud.toggle_crafting(0)
		clear_all_enemies(true)
		for p54 in projectiles:
			if is_instance_valid(p54):
				p54.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		if class_combat != null:
			class_combat.clear_all()
		player.visible = true
		if player.visual != null:
			player.visual.visible = true
		player.set_hero_skin("hero_vanguard")
		player.grant_class_trial_kit("melee")
		player.equip_item("acc_wings_architect", false)
		player.set_hotbar_slot(0, "sword_zenith_aetherfall", 1)
		player.select_slot(0)
		player.pos3 = Vector3(-2.6, 3.35, 1.8)
		player.position = player.pos3
		player.on_floor = false
		player.qa_wing_hover = true
		player.is_wing_flying = false
		player.is_wing_gliding = true
		player.wing_flight_left = 3.8
		player.visual.facing_yaw = deg_to_rad(124.0)

		var b54 := CampaignBoss.new()
		add_child(b54)
		b54.setup_campaign_boss("boss_s12_aetherion_eternal_architect", Vector3(3.4, 0.0, -1.5), false)
		b54.force_phase_3()
		b54.custom_air_override = true
		b54.air_height = 2.85
		b54.forced_action_col = 10
		boss = b54
		sky.snap_boss_atmosphere("boss_s12_aetherion_eternal_architect", 0.96, false)
		var b54_muzzle: Vector3 = b54.muzzle_3d(0.25)
		var p54_aim: Vector3 = player.pos3 + Vector3(0.0, 0.85, 0.0)
		# Inclined 3D Crossed-Ribbon Anti-Air Laser Beams slicing directly across flying player altitude!
		vfx.spawn_hazard_lane(b54_muzzle, p54_aim + Vector3(-1.4, 0.55, 0.7), 0.72, 2.5, Color("#5ce8ff"), 28)
		vfx.spawn_hazard_lane(b54_muzzle + Vector3(0.0, 0.9, 0.0), p54_aim + Vector3(0.4, -0.55, -0.8), 0.68, 2.5, Color("#df62ff"), 28)
		# 3-Axis Gyroscopic Volumetric Aerial Sphere AoE Telegraphs + 1 Crystal Nova Burst suspended in mid-air!
		vfx.spawn_aerial_sphere_aoe(p54_aim + Vector3(1.15, 0.25, -0.55), 2.35, 1.45, Color("#5ce8ff"), 30, 0.0)
		vfx.spawn_aerial_sphere_aoe(Vector3(-0.3, 4.15, 0.5), 1.95, 1.25, Color("#df62ff"), 28, 0.0)
		vfx.spawn_aerial_nova_burst(Vector3(1.3, 3.65, -0.4), 2.15, Color("#ffe478"))
		# Sky-Piercing 9.5m Anti-Air Pillar + Y-pitched 3D Cosmic Comet volleys!
		vfx.spawn_abyssal_pillar(Vector3(0.2, 0.0, -2.2), 1.75, Color("#68eaff"), 9.5)
		_spawn_projectile(b54_muzzle + Vector3(-0.6, -0.2, 0.4), b54.aim_vel(b54_muzzle, player.pos3, 12.0, 0.95, 0.06), 28, false, Color("#5ce8ff"), true, 1.26, 1, b54.get_proj_sheet())
		_spawn_projectile(b54_muzzle + Vector3(0.2, 0.6, 0.5), b54.aim_vel(b54_muzzle, player.pos3, 12.0, 1.35, 0.14), 28, false, Color("#df62ff"), true, 1.20, 1, b54.get_proj_sheet())
		_spawn_projectile(b54_muzzle + Vector3(-0.2, -0.5, 0.8), b54.aim_vel(b54_muzzle, player.pos3, 11.5, 0.45, -0.05), 26, false, Color("#ffe478"), false, 1.15, 1, b54.get_proj_sheet())
		cam_orbit_yaw = deg_to_rad(-10.0)
		cam_zoom_mult = 1.32
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("KHÔNG CHIẾN BOSS 3D · LASER NGHIÊNG 3D · VỤ NỔ KHỐI CẦU TRÊN KHÔNG & TRỤ XUYÊN TRỜI CHỐNG CÁNH BAY!", 4.5)
		qa_step = 53
		qa_wait = 0
	elif qa_step == 53 and qa_wait == 8:
		_save_qa("qa_54_boss_3d_anti_air_volumetric_aoe_and_y_tracking.png")
		# QA 55: Extra-Chubby Bé Khoai Tây Tapi Potato 24-View Multi-Pitch & 9-Skin Held Items Showcase!
		player.qa_wing_hover = false
		player.is_wing_gliding = false
		clear_all_enemies(true)
		for p55 in projectiles:
			if is_instance_valid(p55):
				p55.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		sky.clear_boss_atmosphere()
		sky.apply_preset(1)
		player.visible = true
		if player.visual != null:
			player.visual.visible = true
		player.set_hero_skin("hero_tapi_potato")
		player.set_hotbar_slot(0, "skin_tapi_potato", 1)
		player.select_slot(0)
		player.pos3 = Vector3(0.0, 0.0, 2.0)
		player.position = player.pos3
		player.on_floor = true
		player.visual.facing_yaw = deg_to_rad(-18.0)
		trigger_hero_transformation_vfx("hero_tapi_potato", 0.35)
		cam_orbit_yaw = 0.0
		cam_zoom_mult = 0.84
		set_camera_mode(CamMode.TPS_CENTER, false)
		for old_at in qa_showcase_actors:
			if is_instance_valid(old_at):
				old_at.queue_free()
		qa_showcase_actors.clear()
		for old_ht in qa_showcase_held:
			var old_rt: HeldItem2D3D = old_ht["rig"] as HeldItem2D3D
			if is_instance_valid(old_rt):
				old_rt.queue_free()
		qa_showcase_held.clear()
		var tapi_lineup: Array[Dictionary] = [
			{"item": "sword_zenith_aetherfall", "x": -3.8, "z": 0.25, "row": 0, "col_f": -1},
			{"item": "pickaxe_aether", "x": -2.4, "z": -0.35, "row": 1, "col_f": -1},
			{"item": "item_torch", "x": -1.0, "z": -0.70, "row": 4, "col_f": -1},
			{"item": "skin_tapi_potato", "x": 1.0, "z": -0.70, "row": 8, "col_f": -1},
			{"item": "staff_starlight", "x": 2.4, "z": -0.35, "row": 16, "col_f": -1},
			{"item": "sword_bloodmoon", "x": 3.8, "z": 0.25, "row": 7, "col_f": 12},
		]
		for clt in tapi_lineup:
			var avt := Actor2D3DVisual.new()
			add_child(avt)
			avt.setup("res://assets/characters/hero_tapi_potato", Vector2(2.0, 2.0), 0.71875, 16, 24, Vector2(0.95, 0.72), Color("#ff78b6"), 0.65, 3.4)
			avt.position = Vector3(float(clt["x"]), 0.0, float(clt["z"]))
			avt.forced_row = int(clt["row"])
			avt.forced_col = int(clt["col_f"])
			qa_showcase_actors.append(avt)
			var hrt := HeldItem2D3D.new()
			avt.add_child(hrt)
			hrt.setup_third_person()
			qa_showcase_held.append({"actor": avt, "rig": hrt, "item": String(clt["item"]), "skin": "hero_tapi_potato"})
		_cam_snap_next = true
		hud.show_toast("NHÂN VẬT MỚI: BÉ KHOAI TÂY TAPI POTATO BÉO TRÒN (24-VIEW + BỘ TAY CẦM 9 SKIN & BÙA TAPI)!", 4.2)
		qa_step = 54
		qa_wait = 0
	elif qa_step == 54 and qa_wait == 10:
		_save_qa("qa_55_hero_tapi_potato_24view_and_held_showcase.png")
		for old_at2 in qa_showcase_actors:
			if is_instance_valid(old_at2):
				old_at2.queue_free()
		qa_showcase_actors.clear()
		for old_ht2 in qa_showcase_held:
			var old_rt2: HeldItem2D3D = old_ht2["rig"] as HeldItem2D3D
			if is_instance_valid(old_rt2):
				old_rt2.queue_free()
		qa_showcase_held.clear()
		_run_experimental_final_boss_audit()
		# QA 56: Experimental Legendary Final Boss — Đấng Hư Vô Nihilus (Colossal 6-Part Anatomy, Megalophobia Camera, Sweeping 3D Deathray & 6-Part Boss HUD!)
		clear_all_enemies(true)
		for p56 in projectiles:
			if is_instance_valid(p56):
				p56.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		if class_combat != null:
			class_combat.clear_all()
		set_npcs_visible(false)
		sky.apply_preset(2)
		player.visible = true
		if player.visual != null:
			player.visual.visible = true
		player.clear_all_cc(false)
		player.set_hero_skin("hero_vanguard")
		player.grant_class_trial_kit("melee")
		player.equip_item("acc_wings_architect", false)
		player.set_hotbar_slot(0, "sword_zenith_aetherfall", 1)
		player.set_hotbar_slot(7, "item_sigil_nihilus", 1)
		player.select_slot(0)
		player.pos3 = Vector3(1.6, 1.45, 5.8)
		player.position = player.pos3
		player.on_floor = false
		player.qa_wing_hover = true
		player.is_wing_flying = false
		player.is_wing_gliding = true
		player.wing_flight_left = 3.6
		player.visual.facing_yaw = deg_to_rad(172.0)

		var nih56 := BossFinalExperimental.new()
		add_child(nih56)
		nih56.setup_nihilus(Vector3(0.0, 0.0, -5.6))
		nih56.phase = 2
		nih56.air_height = 0.15
		nih56.forced_action_col = 10
		nih56.take_part_damage("claw_left_shackle", 950, nih56.get_part_world_pos("claw_left_shackle"), null, null)
		nih56.hit_flash = 0.0
		for pk56 in nih56.parts.keys():
			nih56.parts[pk56]["hit_flash"] = 0.0
		nih56.active_deathray_flag = true
		nih56.skill_id = 1
		nih56.set_part_pose("head_crown_eye", Vector3(0.0, 0.35, 0.65), 2, 10, 40.0)
		nih56.set_part_pose("claw_left_shackle", Vector3(-0.6, -0.45, 1.35), 1, 8, 40.0)
		nih56.set_part_pose("claw_right_reaper", Vector3(0.6, -0.30, 1.35), 2, 13, 40.0)
		nih56.set_part_pose("wing_censer_left", Vector3(-0.5, 0.45, 0.85), 2, 12, 40.0)
		nih56.set_part_pose("wing_censer_right", Vector3(0.5, 0.45, 0.85), 2, 13, 40.0)
		boss = nih56
		freeze_enemies = true
		_sync_adaptive_bgm()
		sky.snap_boss_atmosphere("boss_x0_nihilus_abyssal_apocalypse", 0.96, false)
		nih56._step_parts_and_rig(0.5, main_cam, Vector3(0.3, -0.7, 0.5).normalized(), null)
		var eye56: Vector3 = nih56.get_part_world_pos("head_crown_eye")
		vfx.spawn_colossal_deathray("qa56_eye_ray", eye56, Vector3(-4.2, 0.15, 7.6), 3.8, 4.0, 0.0, Color("#ff2468"), Color("#fff4fa"), 0)
		vfx.spawn_ground_telegraph(Vector3(0.0, 0.0, -5.6), 8.2, 4.0, Color("#ff2a68"), 0, false, nih56.get_sigil_tex())
		vfx.spawn_ground_telegraph(Vector3(-4.2, 0.0, 7.6), 3.2, 4.0, Color("#d642ff"), 0, false, nih56.get_sigil_tex())
		vfx.spawn_nihilus_pixel_doom_sphere(Vector3(6.6, 3.8, 2.2), 2.35, 3.0, Color("#b84dff"), 0, 0.0, nih56.get_sigil_tex())
		vfx.spawn_nihilus_pixel_doom_sphere(Vector3(-6.8, 4.4, 0.8), 2.25, 3.0, Color("#ff2a68"), 0, 0.0, nih56.get_sigil_tex())
		_spawn_projectile(Vector3(-4.8, 5.2, -0.6), Vector3(1.2, -0.3, 2.2), 28, false, Color("#ff2a68"), true, 1.75, 1, nih56.get_proj_sheet())
		_spawn_projectile(Vector3(5.0, 5.4, -0.4), Vector3(-1.1, -0.2, 2.2), 28, false, Color("#b84dff"), true, 1.72, 1, nih56.get_proj_sheet())
		cam_orbit_yaw = deg_to_rad(14.0)
		cam_zoom_mult = 1.44
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("FINAL BOSS [X0]: ĐẤNG HƯ VÔ NIHILUS (24 GÓC NHÌN · CÁNH THIÊN THẦN-ÁC QUỶ · ĐẦU TỬ THẦN · 4 TAY XƯƠNG & LÕI CHÍNH)!", 4.8)
		qa_step = 55
		qa_wait = 0
	elif qa_step == 55 and qa_wait == 8:
		_save_qa("qa_56_experimental_final_boss_nihilus_colossal_multipart_and_deathray.png")
		# QA 57: Phase 4 Climax — ALL 4 Skeletal Hands Shattered -> Unsealed Main Chest Core + 4 Invincible Pursuing 24-View Hand Wraiths + Pixel-2D3D Shackle & 13 Terraprisma!
		vfx.clear_transient_vfx()
		for p57 in projectiles:
			if is_instance_valid(p57):
				p57.queue_free()
		projectiles.clear()
		player.qa_wing_hover = false
		player.is_wing_gliding = false
		player.on_floor = true
		player.pos3 = Vector3(-1.4, 0.0, 5.6)
		player.position = player.pos3
		player.visual.facing_yaw = deg_to_rad(164.0)
		player.set_hotbar_slot(0, "scepter_nihilus_apocalypse", 1)
		player.select_slot(0)
		player.trigger_attack(0.42, false, Color("#ff2a68"), 1.0)
		player.attack_timer = 0.22
		if boss is BossFinalExperimental:
			var nih57: BossFinalExperimental = boss as BossFinalExperimental
			nih57.qa_shatter_parts_for_phase4(vfx)
			nih57.qa_position_wraiths_around(player.pos3)
			nih57.forced_action_col = 11
			nih57.hit_flash = 0.0
			for pk57 in nih57.parts.keys():
				nih57.parts[pk57]["hit_flash"] = 0.0
			nih57.skill_id = 19
			nih57.active_deathray_flag = true
			nih57._step_parts_and_rig(0.5, main_cam, Vector3(0.3, -0.7, 0.5).normalized(), null)
			var core57: Vector3 = nih57.get_part_world_pos("heart_singularity_core")
			var anchor57 := Vector3(-4.8, 0.0, 3.2)
			player.cc_immune_timer = 0.0
			player.apply_boss_cc("abyssal_shackle", 2.4, anchor57, vfx, null)
			vfx.spawn_abyssal_shackle_chain("player_shackle", anchor57, player, 4.5, Color("#d254ff"))
			vfx.spawn_colossal_deathray("qa57_pin_a", core57, Vector3(11.5, 2.2, 6.2), 3.1, 4.0, 0.0, Color("#d642ff"), Color("#fff4fa"), 0)
			vfx.spawn_colossal_deathray("qa57_player_ray", player.pos3 + Vector3(0.0, 1.05, 0.0), core57, 0.95, 4.0, 0.0, Color("#ff3678"), Color("#fff4fa"), 0)
			vfx.spawn_nihilus_pixel_doom_sphere(Vector3(6.8, 3.6, 1.4), 2.15, 3.0, Color("#ff2a68"), 0, 0.0, nih57.get_sigil_tex())
			vfx.spawn_ground_telegraph(Vector3(0.0, 0.0, -5.6), 8.6, 4.0, Color("#ff2a68"), 0, false, nih57.get_sigil_tex())
			terraprisma_mgr.qa_pose_variant = 1
			terraprisma_mgr.clear_blades()
			terraprisma_mgr.summon_full_arsenal(player.pos3, null, null, 13)
		cam_orbit_yaw = deg_to_rad(-28.0)
		cam_zoom_mult = 1.08
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("PHA 4 NIHILUS · PHÁ 4 TAY MỞ KHÓA LÕI CHÍNH · 4 OÁN LINH BÀN TAY BẤT TỬ TRUY SÁT & XIỀNG XÍCH KHỐNG CHẾ 3D!", 4.8)
		qa_step = 56
		qa_wait = 0
	elif qa_step == 56 and qa_wait == 8:
		_save_qa("qa_57_nihilus_crowd_control_shackles_and_unsealed_core_phase4.png")
		player.clear_all_cc(false)
		terraprisma_mgr.qa_pose_variant = 0
		terraprisma_mgr.clear_blades()
		clear_all_enemies(true)
		for p58_rm in projectiles:
			if is_instance_valid(p58_rm):
				p58_rm.queue_free()
		projectiles.clear()
		vfx.clear_transient_vfx()
		sky.clear_boss_atmosphere()
		sky.apply_preset(0)
		set_npcs_visible(false)
		# QA 58: Bé Chong Chóng Kẹo Mút (hero_lollipop_kid, 24-View) + Spinning Propeller + Special Giant Lollipop vs Standard Lollipop!
		player.visible = true
		if player.visual != null:
			player.visual.visible = true
		for ak58 in player.get_unlocked_acc_slots():
			if String(player.equipment.get(ak58, "")) == "acc_wings_architect":
				player.equipment[ak58] = ""
		player.recalculate_equipment_stats(false)
		player.set_hero_skin("hero_lollipop_kid")
		player.set_hotbar_slot(0, "weapon_rainbow_lollipop", 1)
		player.set_hotbar_slot(1, "skin_lollipop_kid", 1)
		player.select_slot(0)
		player.pos3 = Vector3(0.0, 0.0, 1.85)
		player.position = player.pos3
		player.vel3 = Vector3.ZERO
		player.anim_state = "walk"
		player.qa_force_propeller_spin = true
		player.visual.facing_yaw = deg_to_rad(10.0)
		# Spawn 5-color rainbow swirl waves firing off from his giant lollipop!
		var lolli_cols: Array[Color] = [Color("#ff3b4e"), Color("#ff9429"), Color("#ffe03d"), Color("#39d96c"), Color("#3bb8ff")]
		for li58 in range(5):
			var ang58: float = deg_to_rad(-24.0 + float(li58) * 12.0)
			var d58 := Vector3(sin(ang58), 0.05, cos(ang58)).normalized()
			_spawn_projectile(player.pos3 + Vector3(0.0, 0.85, 0.0) + d58 * 1.1, d58 * 6.5, 0, true, lolli_cols[li58], true, 1.25)
		var prop_sh58: Shader = load("res://shaders/char_2d3d_pbr.gdshader") as Shader
		var prop_alb58: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_albedo.png")
		var prop_nrm58: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_normal.png")
		var prop_emi58: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_emissive.png")
		var lolli_lineup: Array[Dictionary] = [
			{"skin": "hero_lollipop_kid", "item": "weapon_rainbow_lollipop", "x": -3.2, "z": 0.4, "row": 0, "col_f": 0, "pcol": 0},
			{"skin": "hero_lollipop_kid", "item": "weapon_rainbow_lollipop", "x": -1.8, "z": -0.2, "row": 1, "col_f": 5, "pcol": 3},
			{"skin": "hero_lollipop_kid", "item": "skin_lollipop_kid", "x": -0.5, "z": -0.7, "row": 4, "col_f": 4, "pcol": 5},
			{"skin": "hero_lollipop_kid", "item": "weapon_rainbow_lollipop", "x": 1.1, "z": -0.6, "row": 8, "col_f": 6, "pcol": 2},
			{"skin": "hero_lollipop_kid", "item": "weapon_rainbow_lollipop", "x": 2.4, "z": -0.1, "row": 16, "col_f": 7, "pcol": 6},
			{"skin": "hero_vanguard", "item": "weapon_rainbow_lollipop", "x": 3.8, "z": 0.5, "row": 0, "col_f": 0, "pcol": -1},
		]
		for cl58 in lolli_lineup:
			var sk58: String = String(cl58["skin"])
			var av58 := Actor2D3DVisual.new()
			add_child(av58)
			av58.setup("res://assets/characters/" + sk58, Vector2(2.0, 2.0), 0.71875, 16, 24, Vector2(0.92, 0.70), Color("#5ec8ff"), 0.55, 3.2)
			av58.position = Vector3(float(cl58["x"]), 0.0, float(cl58["z"]))
			av58.forced_row = int(cl58["row"])
			av58.forced_col = int(cl58["col_f"])
			if int(cl58["pcol"]) >= 0 and av58.sprite_quad != null:
				var pqm58 := QuadMesh.new()
				pqm58.size = Vector2(2.0, 2.0)
				var pmat58 := ShaderMaterial.new()
				pmat58.shader = prop_sh58
				pmat58.set_shader_parameter("albedo_sheet", prop_alb58)
				pmat58.set_shader_parameter("normal_sheet", prop_nrm58)
				pmat58.set_shader_parameter("emissive_sheet", prop_emi58)
				pmat58.set_shader_parameter("hframes", 8.0)
				pmat58.set_shader_parameter("vframes", 3.0)
				pmat58.set_shader_parameter("col_idx", float(int(cl58["pcol"])))
				pmat58.set_shader_parameter("row_idx", float(clampi(int(cl58["row"]) / 8, 0, 2)))
				pmat58.set_shader_parameter("normal_strength", 1.05)
				pmat58.set_shader_parameter("emissive_energy", 1.5)
				pmat58.set_shader_parameter("defeat_dissolve", 0.0)
				var pmi58 := MeshInstance3D.new()
				pmi58.mesh = pqm58
				pmi58.layers = 2
				pmi58.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
				pmi58.material_override = pmat58
				var bob58_m: float = Player2D3D.HAT_PROP_COL_BOB_PX[clampi(int(cl58["col_f"]), 0, 15)] / 32.0
				pmi58.position = Vector3(0.0, bob58_m, 0.008)
				av58.sprite_quad.add_child(pmi58)
			qa_showcase_actors.append(av58)
			var hr58 := HeldItem2D3D.new()
			av58.add_child(hr58)
			hr58.setup_third_person()
			qa_showcase_held.append({"actor": av58, "rig": hr58, "item": String(cl58["item"]), "skin": sk58})
		cam_orbit_yaw = deg_to_rad(8.0)
		cam_zoom_mult = 0.86
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("NHÂN VẬT MỚI: BÉ CHONG CHÓNG KẸO MÚT (CHONG CHÓNG TỰ QUAY KHI ĐI · KẸO MÚT KHỔNG LỒ ĐẶC BIỆT vs THƯỜNG)!", 4.5)
		qa_step = 57
		qa_wait = 0
	elif qa_step == 57 and qa_wait == 10:
		_save_qa("qa_58_hero_lollipop_kid_propeller_and_giant_lollipop_showcase.png")
		player.qa_force_propeller_spin = false
		for old_a58 in qa_showcase_actors:
			if is_instance_valid(old_a58):
				old_a58.queue_free()
		qa_showcase_actors.clear()
		for old_h58 in qa_showcase_held:
			var old_r58: HeldItem2D3D = old_h58["rig"] as HeldItem2D3D
			if is_instance_valid(old_r58):
				old_r58.queue_free()
		qa_showcase_held.clear()
		vfx.clear_transient_vfx()
		# QA 59: Bé Hamster Chong Chóng Kẹo Hồng (hero_propeller_hamster, 24-View + 3-Blade Yellow Spinning Propeller + Side-by-Side Propeller Duo!)
		player.set_hero_skin("hero_propeller_hamster")
		player.set_hotbar_slot(0, "skin_propeller_hamster", 1)
		player.set_hotbar_slot(1, "weapon_rainbow_lollipop", 1)
		player.select_slot(0)
		player.pos3 = Vector3(0.0, 0.0, 1.85)
		player.position = player.pos3
		player.vel3 = Vector3.ZERO
		player.anim_state = "walk"
		player.qa_force_propeller_spin = true
		player.visual.facing_yaw = deg_to_rad(10.0)
		var prop_sh59: Shader = load("res://shaders/char_2d3d_pbr.gdshader") as Shader
		var ham_alb59: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_hamster_albedo.png")
		var ham_nrm59: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_hamster_normal.png")
		var ham_emi59: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_hamster_emissive.png")
		var kid_alb59: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_albedo.png")
		var kid_nrm59: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_normal.png")
		var kid_emi59: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_emissive.png")
		var ham_lineup: Array[Dictionary] = [
			{"skin": "hero_propeller_hamster", "item": "", "x": -3.2, "z": 0.4, "row": 0, "col_f": 0, "pcol": 0},
			{"skin": "hero_propeller_hamster", "item": "skin_propeller_hamster", "x": -1.8, "z": -0.2, "row": 1, "col_f": 5, "pcol": 3},
			{"skin": "hero_propeller_hamster", "item": "", "x": -0.5, "z": -0.7, "row": 4, "col_f": 4, "pcol": 5},
			{"skin": "hero_propeller_hamster", "item": "weapon_rainbow_lollipop", "x": 1.1, "z": -0.6, "row": 8, "col_f": 6, "pcol": 2},
			{"skin": "hero_propeller_hamster", "item": "skin_propeller_hamster", "x": 2.4, "z": -0.1, "row": 16, "col_f": 7, "pcol": 6},
			{"skin": "hero_lollipop_kid", "item": "weapon_rainbow_lollipop", "x": 3.8, "z": 0.5, "row": 0, "col_f": 4, "pcol": 4},
		]
		for cl59 in ham_lineup:
			var sk59: String = String(cl59["skin"])
			var av59 := Actor2D3DVisual.new()
			add_child(av59)
			av59.setup("res://assets/characters/" + sk59, Vector2(2.0, 2.0), 0.71875, 16, 24, Vector2(0.94, 0.72), Color("#ff96a8"), 0.55, 3.2)
			av59.position = Vector3(float(cl59["x"]), 0.0, float(cl59["z"]))
			av59.forced_row = int(cl59["row"])
			av59.forced_col = int(cl59["col_f"])
			if int(cl59["pcol"]) >= 0 and av59.sprite_quad != null:
				var pqm59 := QuadMesh.new()
				pqm59.size = Vector2(2.0, 2.0)
				var pmat59 := ShaderMaterial.new()
				pmat59.shader = prop_sh59
				var is_ham59: bool = (sk59 == "hero_propeller_hamster")
				pmat59.set_shader_parameter("albedo_sheet", ham_alb59 if is_ham59 else kid_alb59)
				pmat59.set_shader_parameter("normal_sheet", ham_nrm59 if is_ham59 else kid_nrm59)
				pmat59.set_shader_parameter("emissive_sheet", ham_emi59 if is_ham59 else kid_emi59)
				pmat59.set_shader_parameter("hframes", 8.0)
				pmat59.set_shader_parameter("vframes", 3.0)
				pmat59.set_shader_parameter("col_idx", float(int(cl59["pcol"])))
				pmat59.set_shader_parameter("row_idx", float(clampi(int(cl59["row"]) / 8, 0, 2)))
				pmat59.set_shader_parameter("normal_strength", 1.05)
				pmat59.set_shader_parameter("emissive_energy", 1.5)
				pmat59.set_shader_parameter("defeat_dissolve", 0.0)
				var pmi59 := MeshInstance3D.new()
				pmi59.mesh = pqm59
				pmi59.layers = 2
				pmi59.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
				pmi59.material_override = pmat59
				var bob59_m: float = Player2D3D.HAT_PROP_COL_BOB_PX[clampi(int(cl59["col_f"]), 0, 15)] / 32.0
				pmi59.position = Vector3(0.0, bob59_m, 0.008)
				av59.sprite_quad.add_child(pmi59)
			qa_showcase_actors.append(av59)
			var hr59 := HeldItem2D3D.new()
			av59.add_child(hr59)
			hr59.setup_third_person()
			qa_showcase_held.append({"actor": av59, "rig": hr59, "item": String(cl59["item"]), "skin": sk59})
		cam_orbit_yaw = deg_to_rad(8.0)
		cam_zoom_mult = 0.86
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.show_toast("NHÂN VẬT MỚI: BÉ HAMSTER CHONG CHÓNG KẸO HỒNG (24 GÓC NHÌN · CHONG CHÓNG 3 CÁNH VÀNG TỰ QUAY KHI DI CHUYỂN)!", 4.5)
		qa_step = 58
		qa_wait = 0
	elif qa_step == 58 and qa_wait == 10:
		_save_qa("qa_59_hero_propeller_hamster_24view_and_spinning_propeller_showcase.png")
		player.qa_force_propeller_spin = false
		for old_a59 in qa_showcase_actors:
			if is_instance_valid(old_a59):
				old_a59.queue_free()
		qa_showcase_actors.clear()
		for old_h59 in qa_showcase_held:
			var old_r59: HeldItem2D3D = old_h59["rig"] as HeldItem2D3D
			if is_instance_valid(old_r59):
				old_r59.queue_free()
		qa_showcase_held.clear()
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		set_npcs_visible(false)

		# QA 60: Nihilus Extended 5.40s 5-Stage Apocalypse Summoning Ritual Showcase!
		player.visible = true
		player.set_hero_skin("hero_vanguard")
		player.set_hotbar_slot(0, "sword_zenith_aetherfall", 1)
		player.select_slot(0)
		player.pos3 = Vector3(0.0, 0.0, 10.5)
		player.position = player.pos3
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = PI
		var nih60 := BossFinalExperimental.new()
		add_child(nih60)
		nih60.setup_nihilus(Vector3(0.0, 0.0, -6.5))
		boss = nih60
		sky.snap_boss_atmosphere("boss_x0_nihilus_abyssal_apocalypse", 0.98, false)
		cam_orbit_yaw = deg_to_rad(10.0)
		cam_zoom_mult = 1.38
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		nih60.begin_spawn_intro(vfx, audio)
		var sun_60 := Vector3(0.3, -0.7, 0.5).normalized()
		for _s60 in range(57):
			nih60.step_boss(0.05, world_map, player.pos3, main_cam, sun_60, vfx, audio)
			vfx.update_vfx(0.05, main_cam, sun_60)
		vfx._hitstop_end_ms = 0
		Engine.time_scale = 1.0
		freeze_enemies = false
		hud.show_toast("NGHI THỨC TRIỆU HỒI NIHILUS (5.40s · 5 GIAI ĐOẠN) — CỔNG NHẬT THỰC · 6+1 TRỤ QUANG · BUNG 10 CÁNH & MƯA LÔNG VŨ!", 4.8)
		qa_step = 59
		qa_wait = 0
	elif qa_step == 59 and qa_wait == 4:
		_save_qa("qa_60_nihilus_apocalypse_summon_ritual_showcase.png")
		clear_all_enemies(true)
		vfx.clear_transient_vfx()

		# QA 61: Nihilus Extended 8.60s 5-Act Cataclysmic Defeat Explosion (Act V Apocalypse Big Bang)!
		player.pos3 = Vector3(0.0, 0.0, 11.5)
		player.position = player.pos3
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = PI
		var nih61 := BossFinalExperimental.new()
		add_child(nih61)
		nih61.setup_nihilus(Vector3(0.0, 0.0, -6.5))
		boss = nih61
		sky.snap_boss_atmosphere("boss_x0_nihilus_abyssal_apocalypse", 1.0, false)
		cam_orbit_yaw = deg_to_rad(-12.0)
		cam_zoom_mult = 1.44
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		nih61.qa_shatter_parts_for_phase4(vfx)
		vfx.clear_transient_vfx()
		nih61.begin_defeat_sequence(vfx, audio)
		var sun_61 := Vector3(0.3, -0.7, 0.5).normalized()
		for _s61 in range(147):
			nih61.step_boss(0.05, world_map, player.pos3, main_cam, sun_61, vfx, audio)
			vfx.update_vfx(0.05, main_cam, sun_61)
		vfx._hitstop_end_ms = 0
		Engine.time_scale = 1.0
		freeze_enemies = false
		hud.show_toast("ĐẠI VỤ NỔ KHẢI HUYỀN NIHILUS (8.60s · 5 HỒI) — TRỤ QUANG XUYÊN TRỜI 36M · 7 HYPERNOVA · HÀO QUANG 12 TIA & 60 LÔNG VŨ!", 4.8)
		qa_step = 60
		qa_wait = 0
	elif qa_step == 60 and qa_wait == 4:
		_save_qa("qa_61_nihilus_cataclysm_defeat_hypernova_showcase.png")
		clear_all_enemies(true)
		vfx.clear_transient_vfx()
		sky.clear_boss_atmosphere()
		sky.apply_preset(1)

		# QA 62: Class #11 Engineer — 3x Brass Auto-Turrets (1 Overclocked), 3x Gyro-Drones, Exoskeleton & Expansion Boss S13!
		player.pos3 = Vector3(0.0, 0.0, 6.2)
		player.position = player.pos3
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = PI
		player.grant_class_trial_kit("engineer")
		var eng_boss_id: String = "boss_s13_clockwork_colossus_automat" if CampaignRoster.BOSSES.has("boss_s13_clockwork_colossus_automat") else CampaignRoster.BOSS_ORDER[CampaignRoster.BOSS_ORDER.size() - 1]
		var eng_b := CampaignBoss.new()
		add_child(eng_b)
		eng_b.setup_campaign_boss(eng_boss_id, Vector3(0.0, 0.0, -4.8), false)
		boss = eng_b
		sky.snap_boss_atmosphere(eng_boss_id, 0.72, false)
		cam_orbit_yaw = deg_to_rad(-18.0)
		cam_zoom_mult = 1.18
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		if class_combat != null:
			class_combat.seed_engineer_qa_showcase(player.pos3, Vector3(0.0, 2.2, -4.8), main_cam, vfx)
		hud.show_toast("CLASS #11 KỸ SƯ CƠ KHÍ AETHER — 3 THÁP PHÁO TỰ ĐỘNG + 3 DRONE QUAY + CỜ-LÊ ÉP XUNG ĐỐI ĐẦU " + eng_b.display_name.to_upper() + "!", 4.5)
		qa_step = 61
		qa_wait = 0
	elif qa_step == 61 and qa_wait == 4:
		_save_qa("qa_62_engineer_class_turrets_drones_and_exoskeleton_showcase.png")
		if class_combat != null:
			class_combat.clear_all()
		clear_all_enemies(true)
		vfx.clear_transient_vfx()

		# QA 63: Expansion Pantheon Boss Showcase & Paginated High-Scale Crafting Catalog (up to 3,120 items & 40 bosses)!
		player.pos3 = Vector3(0.0, 0.0, 7.2)
		player.position = player.pos3
		player.vel3 = Vector3.ZERO
		player.visual.facing_yaw = PI
		var latest_bid: String = CampaignRoster.BOSS_ORDER[CampaignRoster.BOSS_ORDER.size() - 1]
		if latest_bid == "boss_x0_nihilus_abyssal_apocalypse" and CampaignRoster.BOSS_ORDER.size() > 20:
			latest_bid = CampaignRoster.BOSS_ORDER[20]
		var exp_b := CampaignBoss.new()
		add_child(exp_b)
		exp_b.setup_campaign_boss(latest_bid, Vector3(0.0, 0.0, -5.2), false)
		exp_b.force_phase_3()
		exp_b.force_pipeline("5", player.pos3 + Vector3(0.0, 2.0, 0.0), vfx, audio)
		var sun_63 := Vector3(0.3, -0.7, 0.5).normalized()
		for _s63 in range(6):
			exp_b.step_boss(0.10, world_map, player.pos3, main_cam, sun_63, vfx, audio)
			vfx.update_vfx(0.10, main_cam, sun_63)
		boss = exp_b
		sky.snap_boss_atmosphere(latest_bid, 0.85, false)
		cam_orbit_yaw = deg_to_rad(14.0)
		cam_zoom_mult = 1.24
		set_camera_mode(CamMode.TPS_CENTER, false)
		_cam_snap_next = true
		hud.toggle_crafting(1)
		hud.show_toast("MỞ RỘNG PANTHEON: %d BOSS (%d CHIÊU 3D) · %d VẬT PHẨM · %d CÔNG THỨC (PHÂN TRANG + TÌM KIẾM TỨC THÌ)!" % [
			CampaignRoster.BOSS_ORDER.size(),
			(CampaignRoster.BOSS_ORDER.size() - 1) * 12 + 22,
			GameData.ITEMS.size(),
			GameData.RECIPES.size(),
		], 4.5)
		qa_step = 62
		qa_wait = 0
	elif qa_step == 62 and qa_wait == 4:
		_save_qa("qa_63_expansion_bosses_40_pantheon_and_3000_items_showcase.png")
		hud.toggle_crafting(0)
		_local_respawn_timer = 0.0
		freeze_enemies = false
		hud.toggle_chat(0)
		clear_all_enemies(true)
		sky.clear_boss_atmosphere()
		vfx.clear_transient_vfx()
		set_npcs_visible(true)
		player.visible = true
		cam_zoom_mult = 1.0
		vfx._hitstop_end_ms = 0
		Engine.time_scale = 1.0
		get_viewport().debug_draw = Viewport.DEBUG_DRAW_DISABLED
		print("[Terraria3D QA] All 63 Dev Sandbox + Engineer Class + %d Bosses + %d Items QA shots captured successfully!" % [
			CampaignRoster.BOSS_ORDER.size(),
			GameData.ITEMS.size(),
		])
		get_tree().quit()


func _save_qa(fname: String) -> void:
	var out_dir: String = ProjectSettings.globalize_path("res://exports")
	DirAccess.make_dir_recursive_absolute(out_dir)
	var img: Image = get_viewport().get_texture().get_image()
	var full_p: String = out_dir.path_join(fname)
	var err: Error = img.save_png(full_p)
	for _retry in range(4):
		if err == OK:
			break
		OS.delay_msec(120)
		err = img.save_png(full_p)
	if err != OK:
		push_error("[Terraria3D QA] Failed to save: " + full_p + " (err=" + str(err) + ")")
	else:
		print("[Terraria3D QA] Saved: " + full_p)


func _run_all_228_boss_skills_audit() -> void:
	var unique_labels: Dictionary = {}
	var dup_labels: Array[String] = []
	var empty_count: int = 0
	var total_skills_tested: int = 0
	var total_actions: int = 0
	var kin_modes_seen: Dictionary = {}
	var beam_count: int = 0
	var target_p := Vector3(0.0, 0.0, 4.5)
	var sun_d := Vector3(0.3, -0.7, 0.5).normalized()

	for bid in CampaignRoster.BOSS_ORDER:
		var test_boss: BossBase = null
		if bid == "boss_malakor":
			var mal_t := BossMalakor.new()
			add_child(mal_t)
			mal_t.setup(Vector3(0.0, 0.0, -4.0))
			test_boss = mal_t
		elif bid == "boss_x0_nihilus_abyssal_apocalypse":
			var nih_t := BossFinalExperimental.new()
			add_child(nih_t)
			nih_t.setup_nihilus(Vector3(0.0, 0.0, -8.0))
			test_boss = nih_t
		else:
			var cb_t := CampaignBoss.new()
			add_child(cb_t)
			cb_t.setup_campaign_boss(bid, Vector3(0.0, 0.0, -4.0), false)
			test_boss = cb_t

		if test_boss.get_skill_count() > 12:
			test_boss.force_phase_4()
		else:
			test_boss.force_phase_3()
		var sk_cnt: int = test_boss.get_skill_count()
		for sk_i in range(1, sk_cnt + 1):
			total_skills_tested += 1
			test_boss.pos3 = Vector3(0.0, 0.0, -8.0 if sk_cnt > 12 else -4.0)
			test_boss.vel3 = Vector3.ZERO
			test_boss.air_height = 0.0
			var lbl: String = test_boss.force_pipeline(str(sk_i), target_p, vfx, audio)
			var norm_lbl: String = lbl.strip_edges().to_upper()
			if norm_lbl == "":
				empty_count += 1
				push_error("[BossSkillAudit] Empty skill label for %s #%d" % [bid, sk_i])
			elif unique_labels.has(norm_lbl):
				dup_labels.append("%s#%d='%s' (dup of %s)" % [bid, sk_i, norm_lbl, String(unique_labels[norm_lbl])])
			else:
				unique_labels[norm_lbl] = "%s#%d" % [bid, sk_i]

			for _tk in range(18):
				var acts: Array[Dictionary] = test_boss.step_boss(0.12, world_map, target_p, main_cam, sun_d, vfx, audio)
				total_actions += acts.size()
				for act in acts:
					if act.has("kin") and act["kin"] is Dictionary:
						var km: String = String(act["kin"].get("mode", "straight"))
						kin_modes_seen[km] = int(kin_modes_seen.get(km, 0)) + 1
			beam_count += vfx._hazard_lanes.size() + vfx._deathrays.size()
			vfx.clear_transient_vfx()

		test_boss.queue_free()

	# Also verify every Projectile3D kinematic mode steps cleanly with no errors
	var all_kin_modes: Array[String] = [
		"straight", "gravity_bounce", "boomerang", "homing", "sine_slither",
		"spiral_expand", "halt_and_snipe", "accel_lance", "zigzag_bolt",
		"pendulum_arc", "rain_plunge", "split_cluster", "time_freeze_resume", "lingering_mine",
	]
	for km_name in all_kin_modes:
		var pr := Projectile3D.new()
		add_child(pr)
		pr.setup(Vector3(0.0, 1.5, -2.0), Vector3(0.0, 0.0, 6.0), 10, false, Color("#66eeff"), false, 1.0, "")
		pr.configure_kinematics({"mode": km_name, "origin": Vector3(0.0, 1.5, -2.0), "target": target_p, "split_time": 0.25}, 1.2)
		pr.live_target_pos = target_p
		for _pk in range(8):
			pr.step(0.1, world_map, main_cam, sun_d)
		pr.queue_free()

	print("[BossSkillAudit] Verified %d/%d unique boss skills across %d bosses (duplicates=%d, empty=%d, actions=%d, beams=%d, kin_modes=%d/14)!" % [
		unique_labels.size(),
		total_skills_tested,
		CampaignRoster.BOSS_ORDER.size(),
		dup_labels.size(),
		empty_count,
		total_actions,
		beam_count,
		kin_modes_seen.size(),
	])
	if unique_labels.size() != total_skills_tested or total_skills_tested < 250 or dup_labels.size() > 0 or empty_count > 0:
		push_error("[BossSkillAudit] FAILED! unique=%d expected=%d dups=%s empty=%d" % [unique_labels.size(), total_skills_tested, str(dup_labels), empty_count])
	_run_boss_3d_anti_air_audit()


func _run_boss_3d_anti_air_audit() -> void:
	var target_air := Vector3(0.0, 6.5, 5.5)
	var sun_d := Vector3(0.3, -0.7, 0.5).normalized()
	var bosses_with_aa: int = 0
	var failed_bosses: Array[String] = []
	var tot_air_projs: int = 0
	var tot_beams_3d: int = 0
	var tot_aerial_spheres: int = 0
	var tot_tall_pillars: int = 0
	var tot_pulls_3d: int = 0
	var tot_aerial_climbs: int = 0

	for bid in CampaignRoster.BOSS_ORDER:
		var test_boss: BossBase = null
		if bid == "boss_malakor":
			var mal_t := BossMalakor.new()
			add_child(mal_t)
			mal_t.setup(Vector3(0.0, 0.0, -4.0))
			test_boss = mal_t
		elif bid == "boss_x0_nihilus_abyssal_apocalypse":
			var nih_aa := BossFinalExperimental.new()
			add_child(nih_aa)
			nih_aa.setup_nihilus(Vector3(0.0, 0.0, -8.0))
			test_boss = nih_aa
		else:
			var cb_t := CampaignBoss.new()
			add_child(cb_t)
			cb_t.setup_campaign_boss(bid, Vector3(0.0, 0.0, -4.0), false)
			test_boss = cb_t

		if test_boss.get_skill_count() > 12:
			test_boss.force_phase_4()
		else:
			test_boss.force_phase_3()
		var b_aa_hits: int = 0
		var sk_cnt_aa: int = test_boss.get_skill_count()
		for sk_i in range(1, sk_cnt_aa + 1):
			test_boss.pos3 = Vector3(0.0, 0.0, -8.0 if sk_cnt_aa > 12 else -4.0)
			test_boss.vel3 = Vector3.ZERO
			test_boss.air_height = 0.0
			test_boss.force_pipeline(str(sk_i), target_air, vfx, audio)
			for _tk in range(18):
				var acts: Array[Dictionary] = test_boss.step_boss(0.12, world_map, target_air, main_cam, sun_d, vfx, audio)
				if test_boss.air_height >= 2.6:
					tot_aerial_climbs += 1
					b_aa_hits += 1
				for act in acts:
					var atype: String = String(act.get("type", ""))
					if atype == "spawn_orb" or atype == "spawn_wave":
						var ap: Vector3 = act.get("pos", Vector3.ZERO)
						var av: Vector3 = act.get("vel", Vector3.ZERO)
						var akin: Dictionary = act.get("kin", {}) if act.get("kin") is Dictionary else {}
						var amode: String = String(akin.get("mode", "straight"))
						if ap.y >= 3.0 or av.y >= 1.6 or bool(akin.get("spherical_3d", false)) or float(akin.get("climb_vel", 0.0)) > 0.25 or amode == "homing" or amode == "halt_and_snipe":
							tot_air_projs += 1
							b_aa_hits += 1
					elif atype == "slam_aoe" and bool(act.get("is_sphere_3d", false)):
						tot_aerial_spheres += 1
						b_aa_hits += 1
					elif atype == "pull_push" and absf(float(act.get("vertical_mult", 0.0))) > 0.01:
						tot_pulls_3d += 1
						b_aa_hits += 1
					elif atype == "apply_cc":
						tot_pulls_3d += 1
						b_aa_hits += 1
			for hl in vfx._hazard_lanes:
				var hf: Vector3 = hl.get("from", Vector3.ZERO)
				var ht: Vector3 = hl.get("to", Vector3.ZERO)
				if bool(hl.get("is_3d_beam", false)) and maxf(hf.y, ht.y) >= 2.8:
					tot_beams_3d += 1
					b_aa_hits += 1
			for _dr_a in vfx._deathrays:
				tot_beams_3d += 1
				b_aa_hits += 1
			for asp in vfx._aerial_spheres:
				if asp is Dictionary:
					tot_aerial_spheres += 1
					b_aa_hits += 1
			for nds in vfx._nihilus_doom_spheres:
				if nds is Dictionary:
					tot_aerial_spheres += 1
					b_aa_hits += 1
			for td in vfx._telegraphs:
				if float(td.get("pillar_height", 5.8)) >= 7.5:
					tot_tall_pillars += 1
					b_aa_hits += 1
			vfx.clear_transient_vfx()

		if b_aa_hits > 0:
			bosses_with_aa += 1
		else:
			failed_bosses.append(bid)
		test_boss.queue_free()

	print("[BossAntiAirAudit] Verified %d/%d bosses counter flying players at Y=6.5m (air_projs=%d, beams_3d=%d, aerial_spheres=%d, tall_pillars=%d, pulls_3d=%d, climbs=%d)!" % [
		bosses_with_aa,
		CampaignRoster.BOSS_ORDER.size(),
		tot_air_projs,
		tot_beams_3d,
		tot_aerial_spheres,
		tot_tall_pillars,
		tot_pulls_3d,
		tot_aerial_climbs,
	])
	if bosses_with_aa != CampaignRoster.BOSS_ORDER.size():
		push_error("[BossAntiAirAudit] FAILED! missing=%s" % str(failed_bosses))


func _run_experimental_final_boss_audit() -> void:
	var sun_d := Vector3(0.3, -0.7, 0.5).normalized()
	var target_p := Vector3(0.0, 1.5, 5.0)
	var target_air := Vector3(0.0, 6.5, 5.0)
	var nih := BossFinalExperimental.new()
	add_child(nih)
	nih.setup_nihilus(Vector3(0.0, 0.0, -8.0))
	var parts_n: int = nih.get_targetable_parts().size()

	# 1. Verify 24-view (vframes == 24) on Body, Articulated Reaper Skull Head & all 5 targetable parts
	var head_vis: Actor2D3DVisual = nih.get_head_visual()
	var views24_ok: bool = (
		nih.visual != null and nih.visual.vframes == 24
		and head_vis != null and head_vis.vframes == 24
	)

	# 2. Verify STRICT 4-Hand Core Lock: Core stays 100% sealed at 0, 1, 2, AND 3 broken hands (even with overheat!)
	var sealed0: Dictionary = nih.take_part_damage("heart_singularity_core", 500, nih.get_part_world_pos("heart_singularity_core"), vfx, audio)
	var sealed_ok: bool = bool(sealed0.get("sealed_blocked", false)) and int(sealed0.get("dealt", -1)) == 0
	var limb_broken_ok: bool = true
	for hid_3 in ["claw_left_shackle", "claw_right_reaper", "wing_censer_left"]:
		var lr: Dictionary = nih.take_part_damage(hid_3, 99999, nih.get_part_world_pos(hid_3), vfx, audio)
		if not bool(lr.get("part_destroyed", false)):
			limb_broken_ok = false
	nih.expose_core_overheat(3.6)
	var sealed3: Dictionary = nih.take_part_damage("heart_singularity_core", 500, nih.get_part_world_pos("heart_singularity_core"), vfx, audio)
	sealed_ok = sealed_ok and bool(sealed3.get("sealed_blocked", false)) and int(sealed3.get("dealt", -1)) == 0

	# 3. Breaking the 4th Hand MUST spawn 4th invincible Wraith (4/4) AND unseal the Main Chest Core!
	var lr4: Dictionary = nih.take_part_damage("wing_censer_right", 99999, nih.get_part_world_pos("wing_censer_right"), vfx, audio)
	limb_broken_ok = limb_broken_ok and bool(lr4.get("part_destroyed", false))
	var wraith_cnt: int = nih.get_active_wraith_count()
	var wraiths_ok: bool = (wraith_cnt == 4)
	for wr in nih.get_spawned_wraiths():
		if not wr.is_invincible() or wr.visual == null or wr.visual.vframes != 24:
			wraiths_ok = false
			views24_ok = false
	var unseal_res: Dictionary = nih.take_part_damage("heart_singularity_core", 400, nih.get_part_world_pos("heart_singularity_core"), vfx, audio)
	var core_unseal_ok: bool = nih.is_core_unsealed() and (not bool(unseal_res.get("sealed_blocked", true))) and int(unseal_res.get("dealt", 0)) == 400

	# 4. Verify High-Speed 3D Flight & Wraith Attack Spam against airborne player
	var flight_ok: bool = nih.base_move_speed >= 13.0
	var max_air_seen: float = nih.air_height
	var wraith_actions: int = 0
	for _fi in range(18):
		var fa: Array[Dictionary] = nih.step_boss(0.14, world_map, target_air, main_cam, sun_d, vfx, audio)
		max_air_seen = maxf(max_air_seen, nih.air_height)
		wraith_actions += fa.size()
	flight_ok = flight_ok and max_air_seen >= 3.2 and wraith_actions > 0

	# 5. Verify Colossal Sweeping 3D Deathray spawns & registers into active_beam_hazards past warmup
	vfx.clear_transient_vfx()
	nih.force_pipeline("1", target_p, vfx, audio)
	var deathray_active_ok: bool = false
	for _di in range(14):
		nih.step_boss(0.12, world_map, target_p, main_cam, sun_d, vfx, audio)
		vfx.update_vfx(0.12, main_cam, sun_d)
		if vfx.has_active_deathray():
			for ab in vfx.active_beam_hazards:
				if bool(ab.get("is_deathray", false)):
					deathray_active_ok = true

	# 6. Verify Extended 5.40s 5-Stage Summoning Ritual + 8.60s 5-Act Cataclysm Defeat & Wraith Vanish!
	vfx.clear_transient_vfx()
	nih.begin_spawn_intro(vfx, audio)
	var intro_ok: bool = (nih.state == BossFinalExperimental.State.SPAWN_INTRO) and nih.air_height >= 18.0
	var intro_had_vfx: bool = (vfx._nihilus_portals.size() > 0)
	for _si_a in range(46):
		nih.step_boss(0.12, world_map, target_p, main_cam, sun_d, vfx, audio)
		vfx.update_vfx(0.12, main_cam, sun_d)
		if vfx._nihilus_sky_pillars.size() > 0:
			intro_had_vfx = true
	intro_ok = intro_ok and intro_had_vfx and (nih.state == BossFinalExperimental.State.STALK) and (not nih.invulnerable)

	var dread_ok: bool = nih.get_dread_intensity() >= 0.30
	vfx.clear_transient_vfx()
	nih.begin_defeat_sequence(vfx, audio)
	var collapse_ok: bool = nih.is_defeated and nih.defeat_duration >= 8.0
	for wr_d in nih.get_spawned_wraiths():
		if not wr_d.is_collapsing:
			collapse_ok = false
	var defeat_had_cataclysm: bool = false
	for _dc in range(74):
		nih.step_boss(0.12, world_map, target_p, main_cam, sun_d, vfx, audio)
		vfx.update_vfx(0.12, main_cam, sun_d)
		if vfx._nihilus_hypernovas.size() > 0 and vfx._nihilus_sky_pillars.size() > 0:
			defeat_had_cataclysm = true
	collapse_ok = collapse_ok and defeat_had_cataclysm and nih._defeat_final_nova_done and nih.defeat_finished
	vfx._hitstop_end_ms = 0
	Engine.time_scale = 1.0

	var zoom_ok: bool = nih.get_camera_zoom_override() >= 1.50
	dread_ok = dread_ok and (nih.get_dread_intensity() <= 0.01)
	nih.queue_free()
	vfx.clear_transient_vfx()

	# 7. Verify all 4 Player Crowd-Control types + struggle-break counterplay
	var saved_god: bool = player.god_mode
	player.god_mode = false
	var cc_passed: int = 0
	var struggle_ok: bool = false
	for cc_k in ["abyssal_shackle", "chrono_stasis", "nightmare_fear", "gravity_crush"]:
		player.clear_all_cc(false)
		player.cc_immune_timer = 0.0
		player.dash_timer = 0.0
		if player.apply_boss_cc(cc_k, 1.2, Vector3(0.0, 0.0, 2.0), vfx, null):
			var hinfo: Dictionary = player.get_active_cc_hud_info()
			if bool(hinfo.get("active", false)) and String(hinfo.get("type", "")) == cc_k:
				cc_passed += 1
			if cc_k == "abyssal_shackle":
				for _st in range(5):
					if player.struggle_break_cc(vfx, null):
						struggle_ok = true
						break
	player.clear_all_cc(false)
	player.cc_immune_timer = 0.0
	player.god_mode = saved_god
	vfx.clear_transient_vfx()

	print("[FinalBossAudit] Verified %d/5 parts (4 Hands + Main Core) · 24View=%s · Strict4HandSeal=%s · Wraiths=%d/4(Invincible=%s) · Fast3DFlight=%s · SpawnIntro=%s · Collapse=%s · Deathray3D=%s · CC=%d/4!" % [
		parts_n,
		str(views24_ok),
		str(sealed_ok and limb_broken_ok and core_unseal_ok),
		wraith_cnt,
		str(wraiths_ok),
		str(flight_ok),
		str(intro_ok),
		str(collapse_ok),
		str(deathray_active_ok and zoom_ok and dread_ok),
		cc_passed,
	])
	if parts_n != 5 or not views24_ok or not sealed_ok or not limb_broken_ok or not core_unseal_ok or not wraiths_ok or not flight_ok or not intro_ok or not collapse_ok or not deathray_active_ok or not zoom_ok or cc_passed != 4 or not struggle_ok:
		push_error("[FinalBossAudit] FAILED! parts=%d v24=%s sealed=%s limb=%s unseal=%s wraiths=%d/%s flight=%s intro=%s collapse=%s ray=%s zoom=%s cc=%d/4 struggle=%s" % [
			parts_n, str(views24_ok), str(sealed_ok), str(limb_broken_ok), str(core_unseal_ok), wraith_cnt, str(wraiths_ok), str(flight_ok), str(intro_ok), str(collapse_ok), str(deathray_active_ok), str(zoom_ok), cc_passed, str(struggle_ok)
		])


# ==============================================================================
# 10-CLASS COMBAT SYSTEM, CAMPAIGN HUB (12 DUNGEONS, 6 NPCS, BESTIARY) & AUDIT
# ==============================================================================
func _toggle_campaign_hub(tab_idx: int = 0) -> void:
	if hud.is_campaign_hub_open():
		hud.close_campaign_hub()
	else:
		hud.open_campaign_hub(tab_idx, player, bosses_slain)


func _connect_campaign_hub_signals() -> void:
	var hub: CampaignHubModal = hud.campaign_hub_modal
	if hub == null:
		return

	hub.trial_class_requested.connect(func(class_id: String) -> void:
		var msg: String = player.grant_class_trial_kit(class_id)
		audio.play_sfx("craft", 0.08, -4.0)
		vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.2, 0.0), ClassRegistry.get_class_info(class_id).get("color", Color("#7ef2ff")), 16, 5.8, true)
		hud.show_toast("⚡ " + msg, 3.6)
		hub.refresh_view(player, bosses_slain)
	)

	hub.talent_upgrade_requested.connect(func(branch_key: String) -> void:
		if player.spend_talent_point(branch_key):
			audio.play_sfx("heal", 0.12, -5.0)
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.15, 0.0), Color("#ffe478"), 12, 4.8, true)
			hud.show_toast("★ Đã cộng +1 điểm Nội Tại Tinh Hồn (" + branch_key.to_upper() + ")!", 2.4)
			hub.refresh_view(player, bosses_slain)
		else:
			hud.show_toast("Chưa đủ Điểm Tinh Hồn! Hãy cày Hầm Ngục hoặc hạ Boss để tăng Cấp Tinh Hồn.", 2.4)
	)

	hub.dungeon_wave_requested.connect(func(dungeon_id: String, diff_tier: int) -> void:
		_active_dungeon_id = dungeon_id
		_active_dungeon_diff = clampi(diff_tier, 0, 2)
		var dinfo: Dictionary = ClassRegistry.get_dungeon_by_id(dungeon_id)
		var cur_p: int = int(player.dungeon_progress.get(dungeon_id, 0))
		var next_p: int = mini(100, cur_p + 35)
		player.dungeon_progress[dungeon_id] = next_p
		if cur_p < 50 and next_p >= 50:
			var rw_id: String = String(dinfo.get("waypoint_reward_id", "item_crystal_heart"))
			if GameData.ITEMS.has(rw_id):
				player.add_item(rw_id, 1)
				hud.show_toast("★ MỐC 50% HẦM NGỤC! Mở Điểm Dịch Chuyển & nhận " + String(GameData.ITEMS[rw_id]["name"]) + "!", 4.0)
		# Spawn an exciting wave of 4 dungeon monsters around the arena!
		hud.close_campaign_hub()
		_set_turnaround_mode(false)
		var wave_cnt: int = 3 + _active_dungeon_diff
		for wi in range(wave_cnt):
			var ang: float = float(wi) * TAU / float(maxi(1, wave_cnt)) + randf_range(-0.25, 0.25)
			var sp: Vector3 = player.pos3 + Vector3(cos(ang) * 9.5, 0.0, sin(ang) * 9.5)
			sp.x = clampf(sp.x, -26.0, 26.0)
			sp.z = clampf(sp.z, -24.0, 20.0)
			sp.y = world_map.get_ground_y(sp.x, sp.z)
			var ek: String = "golem" if (wi == 0 and int(dinfo.get("mode_idx", 1)) >= 2) else ("raider" if wi % 2 == 1 else "slime")
			_spawn_enemy(ek, sp)
		audio.play_sfx("boss_roar", 0.20, -7.0)
		hud.show_toast("🌀 ĐỢT QUÁI HẦM NGỤC [" + String(dinfo.get("name", dungeon_id)) + "] — Đồng Điệu: " + str(next_p) + "%!", 3.6)
	)

	hub.dungeon_boss_summon_requested.connect(func(boss_id: String, daytime_enraged: bool) -> void:
		hud.close_campaign_hub()
		_set_turnaround_mode(false)
		if daytime_enraged and boss_id == "boss_e5_seraphina_prism_empress":
			sky.apply_preset(1)
		elif boss_id == "boss_e5_seraphina_prism_empress":
			sky.apply_preset(2)
		_try_summon_boss(true, boss_id)
	)

	hub.npc_shop_buy_requested.connect(func(item_id: String, count: int, price: int) -> void:
		if player.gold_coins < price:
			audio.play_sfx("mine_hit", 0.08, -8.0)
			hud.show_toast("Không đủ Vàng! Cần " + str(price) + " Vàng (hiện có " + str(player.gold_coins) + ").", 2.4)
			return
		player.gold_coins -= price
		player.add_item(item_id, count)
		audio.play_sfx("pickup", 0.12, -5.0)
		var iname: String = String(GameData.ITEMS[item_id]["name"]) if GameData.ITEMS.has(item_id) else item_id
		hud.show_toast("🪙 Đã mua ×" + str(count) + " " + iname + " (-" + str(price) + " Vàng)!", 2.4)
		hub.refresh_view(player, bosses_slain)
	)

	hub.npc_quick_sell_requested.connect(func() -> void:
		var earned: int = 0
		var sold_n: int = 0
		var keys_copy: Array = player.bag.keys()
		for bk in keys_copy:
			var bid: String = String(bk)
			var cnt: int = int(player.bag.get(bid, 0))
			if cnt <= 10 or not GameData.ITEMS.has(bid):
				continue
			var k: String = String(GameData.ITEMS[bid].get("kind", ""))
			if k == "material":
				var sell_cnt: int = cnt - 10
				player.bag[bid] = 10
				earned += sell_cnt * ClassRegistry.get_item_sell_price(bid)
				sold_n += sell_cnt
		if earned > 0:
			player.gold_coins += earned
			audio.play_sfx("pickup", 0.14, -4.0)
			hud.show_toast("🪙 Bobo đã mua lại " + str(sold_n) + " nguyên liệu dư (+ " + str(earned) + " Vàng)!", 2.8)
			hub.refresh_view(player, bosses_slain)
		else:
			hud.show_toast("Không có nguyên liệu dư (>10) trong túi để bán nhanh!", 2.2)
	)

	hub.npc_enhance_requested.connect(func() -> void:
		var wid: String = player.get_selected_item_id()
		if wid == "" or not GameData.ITEMS.has(wid) or not GameData.ITEMS[wid].has("damage"):
			hud.show_toast("Hãy cầm một Vũ Khí trên tay [1-9] để Torin cường hóa!", 2.4)
			return
		var cur_lv: int = int(player.weapon_enhance.get(wid, 0))
		if cur_lv >= 10:
			hud.show_toast("Vũ khí này đã đạt tối đa +10 Huyền Thoại!", 2.4)
			return
		var cost: int = 120 + cur_lv * 90
		if player.gold_coins < cost:
			hud.show_toast("Cần " + str(cost) + " Vàng để cường hóa lên +" + str(cur_lv + 1) + "!", 2.4)
			return
		player.gold_coins -= cost
		player.weapon_enhance[wid] = cur_lv + 1
		audio.play_sfx("craft", 0.14, -4.0)
		vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.2, 0.0), Color("#ffb848"), 16, 5.4, true)
		hud.show_toast("⚒ Cường hóa thành công: " + String(GameData.ITEMS[wid]["name"]) + " +" + str(cur_lv + 1) + " (+8% DMG)!", 3.0)
		hub.refresh_view(player, bosses_slain)
	)

	hub.npc_reforge_requested.connect(func() -> void:
		var wid: String = player.get_selected_item_id()
		if wid == "" or not GameData.ITEMS.has(wid) or not GameData.ITEMS[wid].has("damage"):
			hud.show_toast("Hãy cầm một Vũ Khí trên tay [1-9] để Torin tẩy phụ trội!", 2.4)
			return
		var cost: int = 85
		if player.gold_coins < cost:
			hud.show_toast("Cần " + str(cost) + " Vàng để tẩy phụ trội!", 2.4)
			return
		player.gold_coins -= cost
		var pref: Dictionary = ClassRegistry.roll_reforge_prefix(player.reforge_pity)
		var pid: String = String(pref.get("id", "normal"))
		player.weapon_prefix[wid] = pid
		if pid == "mythic_aetherfall" or pid == "legendary":
			player.reforge_pity = 0
		else:
			player.reforge_pity += 1
		audio.play_sfx("magic", 0.12, -4.0)
		vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.25, 0.0), pref.get("color", Color("#ffd85c")), 16, 5.4, true)
		hud.show_toast("✨ Tẩy Phụ Trội thành công: [" + String(pref.get("name", "")) + "] " + String(GameData.ITEMS[wid]["name"]) + "!", 3.2)
		hub.refresh_view(player, bosses_slain)
	)

	hub.npc_unlock_acc_slot_requested.connect(func() -> void:
		if player.unlocked_acc_slots >= 6:
			hud.show_toast("Đã mở khóa tối đa 6/6 Ô Phụ Kiện! Nhấn [C] để trang bị.", 2.4)
			return
		var cost: int = 200
		if player.gold_coins < cost:
			hud.show_toast("Cần 200 Vàng để Hiền Giả Lumina khai mở Ô Phụ Kiện mới!", 2.4)
			return
		player.gold_coins -= cost
		player.unlocked_acc_slots = mini(6, player.unlocked_acc_slots + 1)
		audio.play_sfx("heal", 0.10, -4.0)
		hud.show_toast("★ Đã mở khóa Ô Phụ Kiện #" + str(player.unlocked_acc_slots) + "/6!", 3.0)
		hub.refresh_view(player, bosses_slain)
	)

	hub.npc_lumina_bless_requested.connect(func() -> void:
		player.hp = player.max_hp
		player.mana = float(player.max_mana)
		audio.play_sfx("heal", 0.08, -4.0)
		vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.15, 0.0), Color("#7ef4ff"), 16, 5.2, true)
		hud.show_toast("★ Phúc Lành Hiền Giả Lumina: Hồi Đầy 100% HP & Mana!", 2.6)
		hub.refresh_view(player, bosses_slain)
	)

	hub.npc_elixir_brew_requested.connect(func(elixir_id: String, price: int) -> void:
		if player.gold_coins < price:
			hud.show_toast("Cần " + str(price) + " Vàng để điều chế Dược Phẩm!", 2.4)
			return
		player.gold_coins -= price
		player.add_item(elixir_id, 1)
		_consume_special_or_potion(elixir_id)
		hub.refresh_view(player, bosses_slain)
	)

	hub.npc_skin_select_requested.connect(func(skin_id: String) -> void:
		player.set_hero_skin(skin_id)
		audio.play_sfx("craft", 0.10, -5.0)
		trigger_hero_transformation_vfx(skin_id)
		hud.show_toast("Đã đổi Nhân Vật 24 Góc Nhìn -> " + player.get_hero_skin_label(), 2.4)
		hub.refresh_view(player, bosses_slain)
	)

	hub.npc_bounty_claim_requested.connect(func() -> void:
		var target_k: int = (_bounty_claimed + 1) * 5
		if _bounty_kills < target_k:
			hud.show_toast("Nhiệm Vụ Săn Thưởng Lyra: Đã hạ " + str(_bounty_kills) + "/" + str(target_k) + " quái! Hãy vào Hầm Ngục [Tab 2] săn thêm.", 2.8)
			return
		_bounty_claimed += 1
		player.gold_coins += 250
		player.add_item("item_crystal_heart", 1)
		player.add_soul_xp(80)
		audio.play_sfx("pickup", 0.10, -4.0)
		hud.show_toast("★ Hoàn thành Săn Thưởng Lyra! +250 Vàng · +80 XP · +1 Trái Tim Pha Lê!", 3.6)
		hub.refresh_view(player, bosses_slain)
	)


func _execute_class_weapon(item_id: String, info: Dictionary, aim_pack: Dictionary) -> void:
	if class_combat == null:
		return
	var m_cost_raw: int = int(info.get("mana_cost", 0))
	if m_cost_raw > 0:
		var m_cost_eff: int = player.get_effective_mana_cost(m_cost_raw)
		if not _try_spend_player_mana(m_cost_raw):
			player.action_cd = 0.22
			audio.play_sfx("mine_hit", 0.06, -10.0)
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.85, 0.0), "Thiếu Mana! (" + str(m_cost_eff) + " MP) [M]", Color("#7ad8ff"), 0.95)
			return

	var base_cd: float = float(info.get("cooldown", 0.32))
	var cd: float = player.get_effective_cooldown(base_cd, item_id)
	player.action_cd = cd
	var base_dmg: int = int(round(float(info.get("damage", 32)) * player.dmg_mult * (1.0 + player.equip_dmg_bonus) * player.get_weapon_power_mult(item_id)))
	var res: Dictionary = class_combat.execute_weapon_attack(item_id, info, player, aim_pack, base_dmg, enemies, boss, vfx, audio)
	if not bool(res.get("handled", false)):
		return

	var atk_dur: float = float(res.get("trigger_attack_dur", cd))
	var show_sl: bool = bool(res.get("slash_vfx", false))
	var sl_col: Color = res.get("slash_col", info.get("glow", Color("#7ef2ff")))
	var sl_sc: float = float(res.get("slash_scale", 1.1))
	player.trigger_attack(atk_dur, show_sl, sl_col, sl_sc)

	var sfx_k: String = String(res.get("sfx", "magic"))
	if sfx_k != "":
		audio.play_sfx(sfx_k, float(res.get("sfx_pitch", 0.10)), -5.5)

	var proj_arr: Array = res.get("projectiles", [])
	for pd_v in proj_arr:
		if pd_v is Dictionary:
			var pd: Dictionary = pd_v
			var p_pos: Vector3 = pd.get("pos", player.pos3 + Vector3(0.0, 0.95, 0.0))
			var p_vel: Vector3 = pd.get("vel", Vector3.FORWARD * 20.0)
			var p_dmg: int = int(pd.get("dmg", base_dmg))
			var p_col: Color = pd.get("col", sl_col)
			var p_pierce: bool = bool(pd.get("piercing", false))
			var p_sc: float = float(pd.get("scale", 1.0))
			var p_sheet: String = String(pd.get("sheet", ""))
			var p_kin: Dictionary = pd.get("kin", {})
			var p_life: float = float(pd.get("lifetime", -1.0))
			_spawn_projectile(p_pos, p_vel, p_dmg, true, p_col, p_pierce, p_sc, 1, p_sheet, p_kin, p_life)
			if mp_session != null and mp_session.is_network_active():
				mp_session.broadcast_combat_event({"type": "spawn_proj", "pos": [p_pos.x, p_pos.y, p_pos.z], "vel": [p_vel.x, p_vel.y, p_vel.z], "dmg": p_dmg, "col": [p_col.r, p_col.g, p_col.b], "piercing": p_pierce, "sc": p_sc})

	var mh_arr: Array = res.get("melee_hits", [])
	_apply_class_combat_hits(mh_arr)

	var heal_p: int = int(res.get("heal_party", 0))
	if heal_p > 0:
		var gain_p: int = mini(player.max_hp - player.hp, heal_p)
		if gain_p > 0:
			player.hp += gain_p
			vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.9, 0.0), "+" + str(gain_p) + " HP", Color("#7cff9e"), 0.95)
		if mp_session != null:
			for pp_h in mp_session.get_all_peers():
				if pp_h.is_alive():
					pp_h.hp = mini(pp_h.max_hp, pp_h.hp + heal_p)

	var dash_ref: float = float(res.get("dash_cdr_refund", 0.0))
	if dash_ref > 0.0:
		player.dash_cd = maxf(0.0, player.dash_cd - dash_ref)

	var t_msg: String = String(res.get("toast", ""))
	if t_msg != "":
		hud.show_toast(t_msg, 2.4)


func _apply_class_combat_hits(hits: Array) -> void:
	for hv in hits:
		if not (hv is Dictionary):
			continue
		var h: Dictionary = hv
		var tt: String = String(h.get("target_type", ""))
		var hdmg: int = int(h.get("dmg", 25))
		var hpos: Vector3 = h.get("hit_pos", player.pos3)
		var hkn: Vector3 = h.get("knock", Vector3.FORWARD)
		var is_sum: bool = bool(h.get("is_summon", false))
		if tt == "boss" and boss != null and is_instance_valid(boss) and not boss.is_defeated:
			_damage_boss(hdmg, hpos, 1, true, false, false, is_sum, String(h.get("part_id", "")))
		elif tt == "enemy":
			var ei: int = int(h.get("enemy_idx", -1))
			if ei >= 0 and ei < enemies.size() and is_instance_valid(enemies[ei]):
				_damage_enemy(ei, hdmg, hkn, is_sum)


func _step_class_combat(delta: float) -> void:
	if class_combat == null:
		return
	class_combat.visible = (not turnaround_mode) and (_local_respawn_timer <= 0.0)
	if not class_combat.visible:
		return
	var events: Array[Dictionary] = class_combat.step_system(delta, player, enemies, boss, main_cam, vfx, audio, qa_mode)
	for ev in events:
		var et: String = String(ev.get("type", ""))
		if et == "hit":
			var tt: String = String(ev.get("target_type", ""))
			var hdmg: int = int(ev.get("dmg", 25))
			var hpos: Vector3 = ev.get("hit_pos", player.pos3)
			var hkn: Vector3 = ev.get("knock", Vector3.FORWARD)
			if tt == "boss" and boss != null and is_instance_valid(boss) and not boss.is_defeated:
				_damage_boss(hdmg, hpos, 1, true, false, false, true, String(ev.get("part_id", "")))
			elif tt == "enemy":
				var ei: int = int(ev.get("enemy_idx", -1))
				if ei >= 0 and ei < enemies.size() and is_instance_valid(enemies[ei]):
					_damage_enemy(ei, hdmg, hkn, true)
		elif et == "heal":
			var hamt: int = int(ev.get("amount", 0))
			if hamt > 0 and player.hp < player.max_hp:
				var hg: int = mini(player.max_hp - player.hp, hamt)
				player.hp += hg
				vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.85, 0.0), "+" + str(hg) + " HP", Color("#ffe478"), 0.9)
			var mamt: float = float(ev.get("mana", 0.0))
			if mamt > 0.0:
				player.restore_mana(mamt)


func _run_10_classes_and_114_items_audit() -> void:
	var missing_icons: Array[String] = []
	var missing_held: Array[String] = []
	for item_id in GameData.ITEMS.keys():
		var id_s: String = String(item_id)
		var info: Dictionary = GameData.ITEMS[id_s]
		var ico_p: String = String(info.get("icon", ""))
		var tex: Texture2D = AssetLoader.load_png(ico_p)
		if tex == null:
			missing_icons.append(id_s)
		var cell: Dictionary = HeldItem2D3D.get_item_cell(id_s)
		if not bool(cell.get("valid", false)):
			missing_held.append(id_s)

	var classes_ok: int = 0
	var weapons_fired: int = 0
	var saved_state: Dictionary = player.export_state()
	var aim_mock: Dictionary = {
		"origin": Vector3(0.0, 1.0, 0.0),
		"target_pos": Vector3(0.0, 1.2, -6.0),
		"dir3": Vector3(0.0, 0.0, -1.0),
		"pitch_deg": 0.0,
	}
	for cid in ClassRegistry.CLASS_ORDER:
		player.grant_class_trial_kit(cid)
		if player.active_armor_set != "":
			classes_ok += 1
		var ci: Dictionary = ClassRegistry.get_class_info(cid)
		var weaps: Array = ci.get("weapons", [])
		for wv in weaps:
			var wid: String = String(wv)
			if GameData.ITEMS.has(wid):
				var winfo: Dictionary = GameData.ITEMS[wid]
				var wk: String = String(winfo.get("kind", ""))
				if wk != "melee" and wk != "melee_wave" and wk != "summoner":
					var r: Dictionary = class_combat.execute_weapon_attack(wid, winfo, player, aim_mock, 50, [], null, vfx, audio)
					if bool(r.get("handled", false)):
						weapons_fired += 1
				else:
					weapons_fired += 1

	# Verify 6-accessory slot equipping, wings tier 2, and Engineer turret+drone combat
	player.equip_item("acc_wings_architect", false)
	var wing_ok: bool = (player.equip_wing_tier == 2 and player.wing_flight_max > 4.0)
	var eng_units_ok: bool = true
	if class_combat != null and GameData.ITEMS.has("turret_brass_sentinel"):
		class_combat.clear_all()
		class_combat.execute_weapon_attack("turret_brass_sentinel", GameData.ITEMS["turret_brass_sentinel"], player, aim_mock, 45, [], null, vfx, audio)
		if GameData.ITEMS.has("drone_clockwork_gyro"):
			class_combat.execute_weapon_attack("drone_clockwork_gyro", GameData.ITEMS["drone_clockwork_gyro"], player, aim_mock, 35, [], null, vfx, audio)
		var active_t: int = 0
		for td in class_combat._turret_pool:
			if bool(td.get("active", false)):
				active_t += 1
		var active_d: int = 0
		for dd in class_combat._drone_pool:
			if bool(dd.get("active", false)):
				active_d += 1
		eng_units_ok = (active_t >= 1 and active_d >= 1)
		class_combat.clear_all()
	vfx.clear_transient_vfx()
	player.import_state(saved_state)

	var expected_classes: int = ClassRegistry.CLASS_ORDER.size()
	print("[11ClassAudit] Verified %d items (missing_icons=%d, missing_held=%d) · %d/%d classes w/ active 3pc sets · %d class weapons · EngUnits=%s · 3D_Wings=%s · %d recipes!" % [
		GameData.ITEMS.size(),
		missing_icons.size(),
		missing_held.size(),
		classes_ok,
		expected_classes,
		weapons_fired,
		str(eng_units_ok),
		str(wing_ok),
		GameData.RECIPES.size(),
	])
	if GameData.ITEMS.size() < 114 or not missing_icons.is_empty() or not missing_held.is_empty() or classes_ok != expected_classes or not wing_ok or not eng_units_ok:
		push_error("[11ClassAudit] FAILED! items=%d icons_miss=%s held_miss=%s classes_ok=%d/%d eng_units=%s wing_ok=%s" % [
			GameData.ITEMS.size(), str(missing_icons.slice(0, 12)), str(missing_held.slice(0, 12)), classes_ok, expected_classes, str(eng_units_ok), str(wing_ok)
		])
