class_name GameMenuModal
extends Control

## Unified 5-Tab 9-Slice Pixel-Art Game Menu (Title Screen & Pause Menu [ESC]):
##   Tab 0: MENU CHÍNH      (Continue / Resume, New Adventure, Quick Save/Load, Co-op [U], Quit + Live Hero Card)
##   Tab 1: LƯU TIẾN TRÌNH  (3 Dedicated Save Slots + Auto-Save Toggle + Quick Save [F5] / Quick Load [F9])
##   Tab 2: DI CHUYỂN       (Mouse Sensitivity, Invert Y, Orbit Speed, Sprint Mode, Auto-Jump, Hold-Jump, Shake/Bob)
##   Tab 3: ĐỒ HỌA          (4 Forward+ Presets, Fullscreen, VSync, FPS Cap, MSAA, Shadows, SSAO, Bloom, Flora, Audio)
##   Tab 4: PHÍM TẮT        (14 Core Keybindings with Interactive Click-to-Rebind & Auto-Swap + Reset Defaults)

signal resume_or_start_requested()
signal continue_latest_save_requested(slot_idx: int)
signal new_game_requested()
signal save_slot_requested(slot_idx: int)
signal load_slot_requested(slot_idx: int)
signal delete_slot_requested(slot_idx: int)
signal open_multiplayer_requested()
signal return_to_title_requested()
signal quit_game_requested()
signal settings_changed(category: String)
signal cycle_bgm_requested()
signal closed()

var _sb_panel_slate: StyleBoxTexture
var _sb_panel_midnight: StyleBoxTexture
var _sb_btn_normal: StyleBoxTexture
var _sb_btn_hover: StyleBoxTexture
var _sb_btn_disabled: StyleBoxTexture
var _sb_btn_ai: StyleBoxTexture
var _sb_input_box: StyleBoxTexture

var _backdrop: ColorRect
var _main_panel: PanelContainer
var _title_lbl: Label
var _subtitle_lbl: Label
var _hdr_qsave_btn: Button
var _hdr_resume_btn: Button

var _tab_btns: Array[Button] = []
var _tab_pages: Array[Control] = []

var in_title_screen: bool = false
var current_tab: int = 0
var _settings: GameSettings = null
var _save_mgr: SaveManager = null
var _qa_preview_slots: Array[Dictionary] = []
var _listening_action: String = ""

# Tab 0 refs
var _btn_primary_play: Button
var _btn_new_game: Button
var _btn_return_title: Button
var _hero_portrait: TextureRect
var _hero_name_lbl: Label
var _hero_stats_lbl: Label
var _hero_prog_lbl: Label

# Tab 1 refs
var _save_autosave_btn: Button
var _save_active_lbl: Label
var _save_slots_vbox: VBoxContainer

# Tab 2 (Movement) refs
var _mv_mouse_lbl: Label
var _mv_invert_btn: Button
var _mv_orbit_lbl: Label
var _mv_sprint_btn: Button
var _mv_autojump_btn: Button
var _mv_holdjump_btn: Button
var _mv_shake_btn: Button

# Tab 3 (Graphics) refs
var _gr_preset_btns: Array[Button] = []
var _gr_win_btn: Button
var _gr_vsync_btn: Button
var _gr_fps_btn: Button
var _gr_msaa_btn: Button
var _gr_shadow_btn: Button
var _gr_ssao_btn: Button
var _gr_glow_btn: Button
var _gr_flora_btn: Button
var _gr_mute_btn: Button
var _gr_bgm_lbl: Label
var _gr_perf_lbl: Label

# Tab 4 (Keybindings) refs
var _kb_status_lbl: Label
var _kb_action_btns: Dictionary = {}


func setup(
	sb_slate: StyleBoxTexture,
	sb_midnight: StyleBoxTexture,
	sb_btn: StyleBoxTexture,
	sb_btn_hover: StyleBoxTexture,
	sb_btn_disabled: StyleBoxTexture,
	sb_btn_ai: StyleBoxTexture,
	sb_input: StyleBoxTexture
) -> void:
	_sb_panel_slate = sb_slate
	_sb_panel_midnight = sb_midnight
	_sb_btn_normal = sb_btn
	_sb_btn_hover = sb_btn_hover
	_sb_btn_disabled = sb_btn_disabled
	_sb_btn_ai = sb_btn_ai
	_sb_input_box = sb_input

	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_STOP
	visible = false

	_backdrop = ColorRect.new()
	_backdrop.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_backdrop.color = Color(0.03, 0.03, 0.08, 0.58)
	_backdrop.mouse_filter = Control.MOUSE_FILTER_STOP
	add_child(_backdrop)

	_main_panel = PanelContainer.new()
	_main_panel.anchor_left = 0.5
	_main_panel.anchor_right = 0.5
	_main_panel.anchor_top = 0.5
	_main_panel.anchor_bottom = 0.5
	_main_panel.offset_left = -460
	_main_panel.offset_right = 460
	_main_panel.offset_top = -286
	_main_panel.offset_bottom = 286
	_main_panel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_main_panel.add_theme_stylebox_override("panel", _sb_panel_slate)
	add_child(_main_panel)

	var root_v := VBoxContainer.new()
	root_v.add_theme_constant_override("separation", 8)
	_main_panel.add_child(root_v)

	# --- Header ---
	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 8)
	hdr.alignment = BoxContainer.ALIGNMENT_CENTER
	root_v.add_child(hdr)

	var emblem := TextureRect.new()
	emblem.custom_minimum_size = Vector2(30, 30)
	emblem.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	emblem.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	emblem.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	emblem.texture = AssetLoader.load_png("res://assets/ui/ui_mana_gem.png")
	hdr.add_child(emblem)

	var title_col := VBoxContainer.new()
	title_col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	title_col.add_theme_constant_override("separation", 1)
	hdr.add_child(title_col)

	_title_lbl = Label.new()
	_title_lbl.text = "AETHERFALL: TERRARIA 3D2D — MENU TRÒ CHƠI"
	_style_lbl(_title_lbl, 15, Color("#ffe38a"), true, 3)
	title_col.add_child(_title_lbl)

	_subtitle_lbl = Label.new()
	_subtitle_lbl.text = "Godot 4.4 Forward+ HD-2D · Lưu Tiến Trình 3 Ô · Di Chuyển · Đồ Họa · Phím Tắt"
	_style_lbl(_subtitle_lbl, 10, Color("#a9c4e8"), false, 2)
	title_col.add_child(_subtitle_lbl)

	_hdr_qsave_btn = Button.new()
	_hdr_qsave_btn.text = "LƯU NHANH [F5]"
	_hdr_qsave_btn.custom_minimum_size = Vector2(124, 30)
	_style_btn(_hdr_qsave_btn, 10, false)
	_hdr_qsave_btn.add_theme_color_override("font_color", Color("#98ffca"))
	_hdr_qsave_btn.pressed.connect(func() -> void:
		var s_id: int = _save_mgr.active_slot if _save_mgr != null else 1
		save_slot_requested.emit(s_id)
	)
	hdr.add_child(_hdr_qsave_btn)

	_hdr_resume_btn = Button.new()
	_hdr_resume_btn.text = "TIẾP TỤC [ESC]"
	_hdr_resume_btn.custom_minimum_size = Vector2(124, 30)
	_style_btn(_hdr_resume_btn, 10, true)
	_hdr_resume_btn.pressed.connect(func() -> void: resume_or_start_requested.emit())
	hdr.add_child(_hdr_resume_btn)

	# --- 5 Navigation Tabs ---
	var tab_row := HBoxContainer.new()
	tab_row.add_theme_constant_override("separation", 6)
	root_v.add_child(tab_row)

	var tab_names: Array[String] = [
		"1. MENU CHÍNH",
		"2. LƯU TIẾN TRÌNH",
		"3. DI CHUYỂN",
		"4. ĐỒ HỌA",
		"5. PHÍM TẮT",
	]
	for ti in range(tab_names.size()):
		var tb := Button.new()
		tb.text = tab_names[ti]
		tb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		tb.custom_minimum_size = Vector2(0, 32)
		_style_btn(tb, 11, ti == 0)
		var cap_ti: int = ti
		tb.pressed.connect(func() -> void: switch_tab(cap_ti))
		tab_row.add_child(tb)
		_tab_btns.append(tb)

	# --- Tab Content Stack ---
	var body_wrap := PanelContainer.new()
	body_wrap.size_flags_vertical = Control.SIZE_EXPAND_FILL
	body_wrap.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	body_wrap.add_theme_stylebox_override("panel", _sb_panel_midnight)
	root_v.add_child(body_wrap)

	var page_holder := Control.new()
	page_holder.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	page_holder.size_flags_vertical = Control.SIZE_EXPAND_FILL
	body_wrap.add_child(page_holder)

	_tab_pages.append(_build_tab_main())
	_tab_pages.append(_build_tab_saves())
	_tab_pages.append(_build_tab_movement())
	_tab_pages.append(_build_tab_graphics())
	_tab_pages.append(_build_tab_keybindings())
	for p in _tab_pages:
		page_holder.add_child(p)
		p.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	switch_tab(0)


func _build_tab_main() -> Control:
	var hb := HBoxContainer.new()
	hb.add_theme_constant_override("separation", 14)

	# Left Column: Core Menu Actions
	var left_v := VBoxContainer.new()
	left_v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	left_v.size_flags_stretch_ratio = 1.05
	left_v.alignment = BoxContainer.ALIGNMENT_CENTER
	left_v.add_theme_constant_override("separation", 8)
	hb.add_child(left_v)

	_btn_primary_play = Button.new()
	_btn_primary_play.text = "▶ TIẾP TỤC TRÒ CHƠI"
	_btn_primary_play.custom_minimum_size = Vector2(0, 44)
	_style_btn(_btn_primary_play, 13, true)
	_btn_primary_play.pressed.connect(func() -> void:
		if in_title_screen and _save_mgr != null:
			var latest_s: int = _save_mgr.get_most_recent_slot()
			if latest_s > 0:
				continue_latest_save_requested.emit(latest_s)
				return
		resume_or_start_requested.emit()
	)
	left_v.add_child(_btn_primary_play)

	_btn_new_game = Button.new()
	_btn_new_game.text = "⚔ BẮT ĐẦU HÀNH TRÌNH MỚI (RESET THẾ GIỚI)"
	_btn_new_game.custom_minimum_size = Vector2(0, 38)
	_style_btn(_btn_new_game, 11, false)
	_btn_new_game.pressed.connect(func() -> void: new_game_requested.emit())
	left_v.add_child(_btn_new_game)

	var btn_saves := Button.new()
	btn_saves.text = "💾 LƯU & TẢI TIẾN TRÌNH CHƠI (3 Ô LƯU)"
	btn_saves.custom_minimum_size = Vector2(0, 38)
	_style_btn(btn_saves, 11, false)
	btn_saves.add_theme_color_override("font_color", Color("#98ffca"))
	btn_saves.pressed.connect(func() -> void: switch_tab(1))
	left_v.add_child(btn_saves)

	var btn_mp := Button.new()
	btn_mp.text = "🌐 MULTIPLAYER LAN & TỔ ĐỘI CO-OP SĂN BOSS [U]"
	btn_mp.custom_minimum_size = Vector2(0, 38)
	_style_btn(btn_mp, 11, false)
	btn_mp.add_theme_color_override("font_color", Color("#98f2ff"))
	btn_mp.pressed.connect(func() -> void: open_multiplayer_requested.emit())
	left_v.add_child(btn_mp)

	var set_row := HBoxContainer.new()
	set_row.add_theme_constant_override("separation", 6)
	left_v.add_child(set_row)

	var b_mv := Button.new()
	b_mv.text = "🏃 DI CHUYỂN"
	b_mv.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	b_mv.custom_minimum_size = Vector2(0, 36)
	_style_btn(b_mv, 10, false)
	b_mv.pressed.connect(func() -> void: switch_tab(2))
	set_row.add_child(b_mv)

	var b_gr := Button.new()
	b_gr.text = "🖥 ĐỒ HỌA"
	b_gr.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	b_gr.custom_minimum_size = Vector2(0, 36)
	_style_btn(b_gr, 10, false)
	b_gr.pressed.connect(func() -> void: switch_tab(3))
	set_row.add_child(b_gr)

	var b_kb := Button.new()
	b_kb.text = "⌨ PHÍM TẮT"
	b_kb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	b_kb.custom_minimum_size = Vector2(0, 36)
	_style_btn(b_kb, 10, false)
	b_kb.pressed.connect(func() -> void: switch_tab(4))
	set_row.add_child(b_kb)

	var bottom_row := HBoxContainer.new()
	bottom_row.add_theme_constant_override("separation", 8)
	left_v.add_child(bottom_row)

	_btn_return_title = Button.new()
	_btn_return_title.text = "🏠 VỀ MÀN HÌNH CHÍNH"
	_btn_return_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_btn_return_title.custom_minimum_size = Vector2(0, 36)
	_style_btn(_btn_return_title, 10, false)
	_btn_return_title.pressed.connect(func() -> void: return_to_title_requested.emit())
	bottom_row.add_child(_btn_return_title)

	var btn_quit := Button.new()
	btn_quit.text = "✕ THOÁT TRÒ CHƠI"
	btn_quit.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	btn_quit.custom_minimum_size = Vector2(0, 36)
	_style_btn(btn_quit, 10, false)
	btn_quit.add_theme_color_override("font_color", Color("#ff9aa6"))
	btn_quit.pressed.connect(func() -> void: quit_game_requested.emit())
	bottom_row.add_child(btn_quit)

	# Right Column: Live Hero & Progress Summary Card
	var right_card := PanelContainer.new()
	right_card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	right_card.size_flags_stretch_ratio = 0.95
	right_card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	right_card.add_theme_stylebox_override("panel", _sb_panel_slate)
	hb.add_child(right_card)

	var rv := VBoxContainer.new()
	rv.add_theme_constant_override("separation", 10)
	rv.alignment = BoxContainer.ALIGNMENT_CENTER
	right_card.add_child(rv)

	var rc_hdr := Label.new()
	rc_hdr.text = "HỒ SƠ HÀNH TRÌNH HIỆN TẠI"
	rc_hdr.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_style_lbl(rc_hdr, 12, Color("#ffe38a"), true, 2)
	rv.add_child(rc_hdr)

	var portrait_row := HBoxContainer.new()
	portrait_row.add_theme_constant_override("separation", 12)
	portrait_row.alignment = BoxContainer.ALIGNMENT_CENTER
	rv.add_child(portrait_row)

	var p_frame := PanelContainer.new()
	p_frame.custom_minimum_size = Vector2(82, 82)
	p_frame.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	p_frame.add_theme_stylebox_override("panel", _sb_input_box)
	portrait_row.add_child(p_frame)

	_hero_portrait = TextureRect.new()
	_hero_portrait.custom_minimum_size = Vector2(68, 68)
	_hero_portrait.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_hero_portrait.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_hero_portrait.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	p_frame.add_child(_hero_portrait)

	var h_info := VBoxContainer.new()
	h_info.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	h_info.alignment = BoxContainer.ALIGNMENT_CENTER
	h_info.add_theme_constant_override("separation", 4)
	portrait_row.add_child(h_info)

	_hero_name_lbl = Label.new()
	_hero_name_lbl.text = "Hamster Kỳ Lân Cầu Vồng"
	_style_lbl(_hero_name_lbl, 13, Color("#ffffff"), true, 2)
	h_info.add_child(_hero_name_lbl)

	_hero_stats_lbl = Label.new()
	_hero_stats_lbl.text = "HP: 100/100 · MP: 100/100 · DEF: 0"
	_hero_stats_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_hero_stats_lbl, 10, Color("#98f2ff"), false, 2)
	h_info.add_child(_hero_stats_lbl)

	_hero_prog_lbl = Label.new()
	_hero_prog_lbl.text = "Boss đã hạ: 0 · Công trình: 0 · Thời gian: 00:00"
	_hero_prog_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_hero_prog_lbl, 10, Color("#d4e4ff"), false, 2)
	rv.add_child(_hero_prog_lbl)

	var tips_box := PanelContainer.new()
	tips_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	tips_box.add_theme_stylebox_override("panel", _sb_panel_midnight)
	rv.add_child(tips_box)

	var tips_l := Label.new()
	tips_l.text = (
		"PHÍM HỆ THỐNG NHANH:\n"
		+ "• [ESC] Mở / Đóng Menu Tạm Dừng (đóng băng chiến đấu)\n"
		+ "• [F5] Lưu Nhanh vào ô đang chọn  ·  [F9] Tải Nhanh\n"
		+ "• [U] Tổ Đội Co-op & LAN  ·  [TAB] Agent Studio AI\n"
		+ "• Mọi cài đặt Di Chuyển, Đồ Họa & Phím Tắt tự lưu vào ổ đĩa!"
	)
	tips_l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(tips_l, 10, Color("#c8d6f0"), false, 2)
	tips_box.add_child(tips_l)

	return hb


func _build_tab_saves() -> Control:
	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 8)

	var top_bar := HBoxContainer.new()
	top_bar.add_theme_constant_override("separation", 8)
	top_bar.alignment = BoxContainer.ALIGNMENT_CENTER
	vb.add_child(top_bar)

	_save_active_lbl = Label.new()
	_save_active_lbl.text = "QUẢN LÝ 3 Ô LƯU TIẾN TRÌNH (Ô Đang Chọn: #1)"
	_save_active_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(_save_active_lbl, 12, Color("#ffe38a"), true, 2)
	top_bar.add_child(_save_active_lbl)

	_save_autosave_btn = Button.new()
	_save_autosave_btn.text = "Tự Động Lưu (3p & Hạ Boss): BẬT"
	_save_autosave_btn.custom_minimum_size = Vector2(236, 30)
	_style_btn(_save_autosave_btn, 10, false)
	_save_autosave_btn.pressed.connect(func() -> void:
		if _settings != null:
			_settings.auto_save_enabled = not _settings.auto_save_enabled
			_refresh_save_controls()
			settings_changed.emit("movement")
	)
	top_bar.add_child(_save_autosave_btn)

	var qload_b := Button.new()
	qload_b.text = "NẠP NHANH [F9]"
	qload_b.custom_minimum_size = Vector2(120, 30)
	_style_btn(qload_b, 10, false)
	qload_b.pressed.connect(func() -> void:
		var sid: int = _save_mgr.active_slot if _save_mgr != null else 1
		load_slot_requested.emit(sid)
	)
	top_bar.add_child(qload_b)

	_save_slots_vbox = VBoxContainer.new()
	_save_slots_vbox.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_save_slots_vbox.add_theme_constant_override("separation", 8)
	vb.add_child(_save_slots_vbox)

	var foot := Label.new()
	foot.text = "Mỗi ô lưu ghi lại trọn vẹn: Nhân vật, Giáp 7 ô, Hotbar & Túi đồ, Boss đã hạ, Bầu trời, Công trình 2D3D, Khung Ảnh Banner & Tường Đa Giác 3D."
	foot.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(foot, 10, Color("#9fb6d8"), false, 2)
	vb.add_child(foot)

	return vb


func _build_tab_movement() -> Control:
	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 7)

	var hdr := Label.new()
	hdr.text = "CÀI ĐẶT DI CHUYỂN, CAMERA & HỖ TRỢ ĐỊA HÌNH 3D"
	_style_lbl(hdr, 12, Color("#7ef2ff"), true, 2)
	vb.add_child(hdr)

	# 1. Mouse sensitivity
	var r1: Dictionary = _make_stepper_row(
		vb,
		"Độ Nhạy Chuột (Góc Thứ Nhất & Vai Phải)",
		"Điều chỉnh tốc độ xoay góc nhìn khi di chuột (30% – 250%)",
		func() -> void: _step_mouse_sens(-0.10),
		func() -> void: _step_mouse_sens(0.10)
	)
	_mv_mouse_lbl = r1["val"]

	# 2. Invert Mouse Y
	_mv_invert_btn = _make_toggle_row(
		vb,
		"Đảo Trục Dọc Chuột (Invert Mouse Y)",
		"Đảo chiều ngẩng lên / cúi xuống của chuột ở góc nhìn 1st & TPS Vai Phải",
		func() -> void:
			if _settings != null:
				_settings.invert_mouse_y = not _settings.invert_mouse_y
				_refresh_movement_tab()
				settings_changed.emit("movement")
	)

	# 3. Q/E Orbit Speed
	var r3: Dictionary = _make_stepper_row(
		vb,
		"Tốc Độ Xoay Camera 360° [Q / E]",
		"Tốc độ quay vòng camera quanh nhân vật bằng phím bàn phím (50% – 200%)",
		func() -> void: _step_orbit_speed(-0.10),
		func() -> void: _step_orbit_speed(0.10)
	)
	_mv_orbit_lbl = r3["val"]

	# 4. Sprint Mode
	_mv_sprint_btn = _make_toggle_row(
		vb,
		"Chế Độ Chạy Hành Trình (Sprint Mode)",
		"Chuyển giữa tốc độ di chuyển chuẩn (100%) hoặc Tự Chạy Nhanh (+22%)",
		func() -> void:
			if _settings != null:
				_settings.sprint_mode = 1 - _settings.sprint_mode
				_refresh_movement_tab()
				settings_changed.emit("movement")
	)

	# 5. Auto-Jump Ledge Step
	_mv_autojump_btn = _make_toggle_row(
		vb,
		"Tự Bước / Nhảy Bậc Thềm 1 Khối (Auto-Jump)",
		"Tự động bật nhảy êm khi đi sát khối tường/bậc đá đa giác cao 1m",
		func() -> void:
			if _settings != null:
				_settings.auto_jump_ledge = not _settings.auto_jump_ledge
				_refresh_movement_tab()
				settings_changed.emit("movement")
	)

	# 6. Hold-to-Jump
	_mv_holdjump_btn = _make_toggle_row(
		vb,
		"Giữ Phím Nhảy Để Nhảy Liên Tục",
		"Giữ phím Nhảy [SPACE] để tự nhảy ngay khi vừa chạm đất (kiểu Terraria)",
		func() -> void:
			if _settings != null:
				_settings.hold_to_jump = not _settings.hold_to_jump
				_refresh_movement_tab()
				settings_changed.emit("movement")
	)

	# 7. Camera Shake & Walk Bob
	_mv_shake_btn = _make_toggle_row(
		vb,
		"Độ Rung Camera Chiến Đấu & Nhịp Bước Chân",
		"Giảm hoặc tắt rung chấn khi đánh Boss và nhịp nhún camera góc Thứ Nhất",
		func() -> void:
			if _settings != null:
				if _settings.camera_bob_and_shake >= 0.9:
					_settings.camera_bob_and_shake = 0.0
				elif _settings.camera_bob_and_shake >= 0.4:
					_settings.camera_bob_and_shake = 1.0
				else:
					_settings.camera_bob_and_shake = 0.5
				_refresh_movement_tab()
				settings_changed.emit("movement")
	)

	var foot_hb := HBoxContainer.new()
	foot_hb.alignment = BoxContainer.ALIGNMENT_END
	vb.add_child(foot_hb)

	var reset_mv := Button.new()
	reset_mv.text = "↺ KHÔI PHỤC MẶC ĐỊNH DI CHUYỂN"
	reset_mv.custom_minimum_size = Vector2(236, 32)
	_style_btn(reset_mv, 10, false)
	reset_mv.pressed.connect(func() -> void:
		if _settings != null:
			_settings.reset_movement_defaults()
			_refresh_movement_tab()
			_refresh_save_controls()
			settings_changed.emit("movement")
	)
	foot_hb.add_child(reset_mv)

	return vb


func _build_tab_graphics() -> Control:
	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 8)

	# Preset row
	var pr_row := HBoxContainer.new()
	pr_row.add_theme_constant_override("separation", 6)
	pr_row.alignment = BoxContainer.ALIGNMENT_CENTER
	vb.add_child(pr_row)

	var pr_lbl := Label.new()
	pr_lbl.text = "CẤU HÌNH NHANH:"
	_style_lbl(pr_lbl, 11, Color("#ffe38a"), true, 2)
	pr_row.add_child(pr_lbl)

	var preset_names: Array[String] = ["THẤP (FPS)", "TRUNG BÌNH", "CAO (HD-2D)", "TỐI ĐA (ULTRA)"]
	for pi in range(preset_names.size()):
		var pb := Button.new()
		pb.text = preset_names[pi]
		pb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		pb.custom_minimum_size = Vector2(0, 32)
		_style_btn(pb, 10, pi == 2)
		var cap_pi: int = pi
		pb.pressed.connect(func() -> void:
			if _settings != null:
				_settings.apply_quality_preset(cap_pi)
				_refresh_graphics_tab()
				settings_changed.emit("graphics")
		)
		pr_row.add_child(pb)
		_gr_preset_btns.append(pb)

	# 2-Column Graphics & Audio Settings Grid
	var cols := HBoxContainer.new()
	cols.size_flags_vertical = Control.SIZE_EXPAND_FILL
	cols.add_theme_constant_override("separation", 12)
	vb.add_child(cols)

	var left_c := VBoxContainer.new()
	left_c.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	left_c.add_theme_constant_override("separation", 7)
	cols.add_child(left_c)

	var right_c := VBoxContainer.new()
	right_c.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	right_c.add_theme_constant_override("separation", 7)
	cols.add_child(right_c)

	# Left Column (5 Display & Quality items)
	_gr_win_btn = _make_compact_toggle(left_c, "Chế Độ Màn Hình", func() -> void:
		if _settings != null:
			_settings.window_mode = 1 - _settings.window_mode
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)
	_gr_vsync_btn = _make_compact_toggle(left_c, "Đồng Bộ Dọc (VSync)", func() -> void:
		if _settings != null:
			_settings.vsync_enabled = not _settings.vsync_enabled
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)
	_gr_fps_btn = _make_compact_toggle(left_c, "Giới Hạn FPS", func() -> void:
		if _settings != null:
			var caps: Array[int] = [0, 60, 120, 144]
			var idx: int = caps.find(_settings.fps_limit)
			_settings.fps_limit = caps[(idx + 1) % caps.size()] if idx >= 0 else 60
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)
	_gr_msaa_btn = _make_compact_toggle(left_c, "Khử Răng Cưa 3D (MSAA)", func() -> void:
		if _settings != null:
			_settings.msaa_3d = (_settings.msaa_3d + 1) % 4
			_settings.mark_custom_quality()
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)
	_gr_shadow_btn = _make_compact_toggle(left_c, "Đổ Bóng Mặt Trời 3D", func() -> void:
		if _settings != null:
			_settings.shadows_quality = (_settings.shadows_quality + 1) % 3
			_settings.mark_custom_quality()
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)

	# Right Column (3 Forward+ Post-FX + 2 Audio items)
	_gr_ssao_btn = _make_compact_toggle(right_c, "Bóng Tiếp Xúc (SSAO)", func() -> void:
		if _settings != null:
			_settings.ssao_enabled = not _settings.ssao_enabled
			_settings.mark_custom_quality()
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)
	_gr_glow_btn = _make_compact_toggle(right_c, "Phát Quang HDR Bloom", func() -> void:
		if _settings != null:
			_settings.glow_enabled = not _settings.glow_enabled
			_settings.mark_custom_quality()
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)
	_gr_flora_btn = _make_compact_toggle(right_c, "Mật Độ Hoa Cỏ 3D", func() -> void:
		if _settings != null:
			if _settings.flora_density >= 0.9:
				_settings.flora_density = 0.0
			elif _settings.flora_density >= 0.4:
				_settings.flora_density = 1.0
			else:
				_settings.flora_density = 0.5
			_settings.mark_custom_quality()
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)
	_gr_mute_btn = _make_compact_toggle(right_c, "Âm Thanh & Nhạc Nền", func() -> void:
		if _settings != null:
			_settings.audio_muted = not _settings.audio_muted
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)

	# BGM Volume compact stepper
	var bgm_card := PanelContainer.new()
	bgm_card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	bgm_card.add_theme_stylebox_override("panel", _sb_panel_slate)
	right_c.add_child(bgm_card)

	var bgm_h := HBoxContainer.new()
	bgm_h.add_theme_constant_override("separation", 6)
	bgm_h.alignment = BoxContainer.ALIGNMENT_CENTER
	bgm_card.add_child(bgm_h)

	var bgm_t := Label.new()
	bgm_t.text = "Âm Lượng BGM"
	bgm_t.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(bgm_t, 11, Color("#e8f0ff"), true, 2)
	bgm_h.add_child(bgm_t)

	var bm_minus := Button.new()
	bm_minus.text = "-"
	bm_minus.custom_minimum_size = Vector2(30, 28)
	_style_btn(bm_minus, 11, false)
	bm_minus.pressed.connect(func() -> void: _step_bgm_vol(-10))
	bgm_h.add_child(bm_minus)

	_gr_bgm_lbl = Label.new()
	_gr_bgm_lbl.text = "80%"
	_gr_bgm_lbl.custom_minimum_size = Vector2(48, 22)
	_gr_bgm_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_style_lbl(_gr_bgm_lbl, 11, Color("#98ffca"), true, 2)
	bgm_h.add_child(_gr_bgm_lbl)

	var bm_plus := Button.new()
	bm_plus.text = "+"
	bm_plus.custom_minimum_size = Vector2(30, 28)
	_style_btn(bm_plus, 11, false)
	bm_plus.pressed.connect(func() -> void: _step_bgm_vol(10))
	bgm_h.add_child(bm_plus)

	# Bottom bar: Live GPU Info + Reset Graphics
	var foot := HBoxContainer.new()
	foot.add_theme_constant_override("separation", 10)
	foot.alignment = BoxContainer.ALIGNMENT_CENTER
	vb.add_child(foot)

	_gr_perf_lbl = Label.new()
	_gr_perf_lbl.text = "Forward+ Vulkan · FPS: 60 · VRAM: 0 MB · ACES HDR Threshold 1.02"
	_gr_perf_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(_gr_perf_lbl, 10, Color("#9cc8f0"), false, 2)
	foot.add_child(_gr_perf_lbl)

	var cyc_bgm := Button.new()
	cyc_bgm.text = "♪ ĐỔI BÀI NHẠC [N]"
	cyc_bgm.custom_minimum_size = Vector2(152, 32)
	_style_btn(cyc_bgm, 10, false)
	cyc_bgm.add_theme_color_override("font_color", Color("#98f2ff"))
	cyc_bgm.pressed.connect(func() -> void: cycle_bgm_requested.emit())
	foot.add_child(cyc_bgm)

	var reset_gr := Button.new()
	reset_gr.text = "↺ ĐỒ HỌA MẶC ĐỊNH"
	reset_gr.custom_minimum_size = Vector2(180, 32)
	_style_btn(reset_gr, 10, false)
	reset_gr.pressed.connect(func() -> void:
		if _settings != null:
			_settings.reset_graphics_defaults()
			_refresh_graphics_tab()
			settings_changed.emit("graphics")
	)
	foot.add_child(reset_gr)

	return vb


func _build_tab_keybindings() -> Control:
	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 8)

	_kb_status_lbl = Label.new()
	_kb_status_lbl.text = "Nhấp vào ô phím bất kỳ rồi gõ phím mới để gán lại (tự động hoán đổi nếu trùng · nhấn [ESC] để hủy)."
	_kb_status_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_kb_status_lbl, 11, Color("#7ef2ff"), true, 2)
	vb.add_child(_kb_status_lbl)

	var grid := GridContainer.new()
	grid.columns = 2
	grid.size_flags_vertical = Control.SIZE_EXPAND_FILL
	grid.add_theme_constant_override("h_separation", 14)
	grid.add_theme_constant_override("v_separation", 6)
	vb.add_child(grid)

	for act_id in GameSettings.ACTION_ORDER:
		var row_card := PanelContainer.new()
		row_card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		row_card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		row_card.add_theme_stylebox_override("panel", _sb_panel_slate)
		grid.add_child(row_card)

		var rh := HBoxContainer.new()
		rh.add_theme_constant_override("separation", 8)
		rh.alignment = BoxContainer.ALIGNMENT_CENTER
		row_card.add_child(rh)

		var albl := Label.new()
		albl.text = String(GameSettings.ACTION_LABELS[act_id])
		albl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		_style_lbl(albl, 11, Color("#eef4ff"), true, 2)
		rh.add_child(albl)

		var kbtn := Button.new()
		kbtn.custom_minimum_size = Vector2(138, 28)
		_style_btn(kbtn, 10, false)
		var cap_act: String = act_id
		kbtn.pressed.connect(func() -> void: _begin_key_listen(cap_act))
		rh.add_child(kbtn)
		_kb_action_btns[act_id] = kbtn

	var foot := HBoxContainer.new()
	foot.add_theme_constant_override("separation", 10)
	foot.alignment = BoxContainer.ALIGNMENT_CENTER
	vb.add_child(foot)

	var note_l := Label.new()
	note_l.text = "Phím cố định: [1–9] Ô Đồ · [TAB] AI Studio · [U] Co-op · [F5/F9] Lưu/Nạp · [ESC] Menu"
	note_l.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(note_l, 10, Color("#a9bedb"), false, 2)
	foot.add_child(note_l)

	var reset_kb := Button.new()
	reset_kb.text = "↺ ĐẶT LẠI PHÍM MẶC ĐỊNH"
	reset_kb.custom_minimum_size = Vector2(204, 32)
	_style_btn(reset_kb, 10, false)
	reset_kb.pressed.connect(func() -> void:
		_listening_action = ""
		if _settings != null:
			_settings.reset_key_defaults()
			_refresh_keybindings_tab()
			_kb_status_lbl.text = "✓ Đã khôi phục toàn bộ 14 phím điều khiển về mặc định (WASD / Space / Shift / Q-E)!"
			_kb_status_lbl.add_theme_color_override("font_color", Color("#98ffca"))
			settings_changed.emit("keybinds")
	)
	foot.add_child(reset_kb)

	return vb


func _make_stepper_row(parent: VBoxContainer, title_s: String, desc_s: String, on_minus: Callable, on_plus: Callable) -> Dictionary:
	var card := PanelContainer.new()
	card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	card.add_theme_stylebox_override("panel", _sb_panel_slate)
	parent.add_child(card)

	var hb := HBoxContainer.new()
	hb.add_theme_constant_override("separation", 8)
	hb.alignment = BoxContainer.ALIGNMENT_CENTER
	card.add_child(hb)

	var tv := VBoxContainer.new()
	tv.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	tv.add_theme_constant_override("separation", 1)
	hb.add_child(tv)

	var tl := Label.new()
	tl.text = title_s
	_style_lbl(tl, 11, Color("#eef4ff"), true, 2)
	tv.add_child(tl)

	var dl := Label.new()
	dl.text = desc_s
	_style_lbl(dl, 9, Color("#9bb0cf"), false, 2)
	tv.add_child(dl)

	var b_m := Button.new()
	b_m.text = "- 10%"
	b_m.custom_minimum_size = Vector2(58, 28)
	_style_btn(b_m, 10, false)
	b_m.pressed.connect(on_minus)
	hb.add_child(b_m)

	var vl := Label.new()
	vl.text = "100%"
	vl.custom_minimum_size = Vector2(64, 24)
	vl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_style_lbl(vl, 12, Color("#ffe38a"), true, 2)
	hb.add_child(vl)

	var b_p := Button.new()
	b_p.text = "+ 10%"
	b_p.custom_minimum_size = Vector2(58, 28)
	_style_btn(b_p, 10, false)
	b_p.pressed.connect(on_plus)
	hb.add_child(b_p)

	return {"val": vl}


func _make_toggle_row(parent: VBoxContainer, title_s: String, desc_s: String, on_click: Callable) -> Button:
	var card := PanelContainer.new()
	card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	card.add_theme_stylebox_override("panel", _sb_panel_slate)
	parent.add_child(card)

	var hb := HBoxContainer.new()
	hb.add_theme_constant_override("separation", 8)
	hb.alignment = BoxContainer.ALIGNMENT_CENTER
	card.add_child(hb)

	var tv := VBoxContainer.new()
	tv.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	tv.add_theme_constant_override("separation", 1)
	hb.add_child(tv)

	var tl := Label.new()
	tl.text = title_s
	_style_lbl(tl, 11, Color("#eef4ff"), true, 2)
	tv.add_child(tl)

	var dl := Label.new()
	dl.text = desc_s
	_style_lbl(dl, 9, Color("#9bb0cf"), false, 2)
	tv.add_child(dl)

	var btn := Button.new()
	btn.custom_minimum_size = Vector2(190, 28)
	_style_btn(btn, 10, false)
	btn.pressed.connect(on_click)
	hb.add_child(btn)
	return btn


func _make_compact_toggle(parent: VBoxContainer, title_s: String, on_click: Callable) -> Button:
	var card := PanelContainer.new()
	card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	card.add_theme_stylebox_override("panel", _sb_panel_slate)
	parent.add_child(card)

	var hb := HBoxContainer.new()
	hb.add_theme_constant_override("separation", 8)
	hb.alignment = BoxContainer.ALIGNMENT_CENTER
	card.add_child(hb)

	var tl := Label.new()
	tl.text = title_s
	tl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(tl, 11, Color("#eef4ff"), true, 2)
	hb.add_child(tl)

	var btn := Button.new()
	btn.custom_minimum_size = Vector2(154, 28)
	_style_btn(btn, 10, false)
	btn.pressed.connect(on_click)
	hb.add_child(btn)
	return btn


func _step_mouse_sens(delta_v: float) -> void:
	if _settings == null:
		return
	_settings.mouse_sensitivity = clampf(snappedf(_settings.mouse_sensitivity + delta_v, 0.10), 0.30, 2.50)
	_refresh_movement_tab()
	settings_changed.emit("movement")


func _step_orbit_speed(delta_v: float) -> void:
	if _settings == null:
		return
	_settings.orbit_speed = clampf(snappedf(_settings.orbit_speed + delta_v, 0.10), 0.50, 2.00)
	_refresh_movement_tab()
	settings_changed.emit("movement")


func _step_bgm_vol(delta_pct: int) -> void:
	if _settings == null:
		return
	_settings.bgm_volume_pct = clampi(_settings.bgm_volume_pct + delta_pct, 0, 100)
	_refresh_graphics_tab()
	settings_changed.emit("graphics")


func _begin_key_listen(act_id: String) -> void:
	_listening_action = act_id
	_refresh_keybindings_tab()
	var lbl_n: String = String(GameSettings.ACTION_LABELS.get(act_id, act_id))
	_kb_status_lbl.text = "⌨ ĐANG CHỜ PHÍM MỚI CHO '" + lbl_n.to_upper() + "'... (Gõ 1 phím bất kỳ hoặc nhấn [ESC] để hủy)"
	_kb_status_lbl.add_theme_color_override("font_color", Color("#ffe38a"))


func is_listening_for_key() -> bool:
	return visible and _listening_action != ""


func cancel_key_listen() -> void:
	_listening_action = ""
	_refresh_keybindings_tab()
	_kb_status_lbl.text = "Đã hủy đổi phím — nhấp vào ô phím bất kỳ để gán lại."
	_kb_status_lbl.add_theme_color_override("font_color", Color("#a9c4e8"))


func _input(event: InputEvent) -> void:
	if not visible or _listening_action == "":
		return
	if event is InputEventKey and event.pressed and not event.echo:
		var kev: InputEventKey = event as InputEventKey
		get_viewport().set_input_as_handled()
		if kev.keycode == KEY_ESCAPE:
			cancel_key_listen()
			return
		if _settings != null:
			var res: Dictionary = _settings.set_key(_listening_action, kev.keycode)
			_listening_action = ""
			_refresh_keybindings_tab()
			var ok: bool = bool(res.get("ok", false))
			_kb_status_lbl.text = ("✓ " if ok else "⚠ ") + String(res.get("msg", ""))
			_kb_status_lbl.add_theme_color_override("font_color", Color("#98ffca") if ok else Color("#ffae78"))
			if ok:
				settings_changed.emit("keybinds")


func switch_tab(idx: int) -> void:
	_listening_action = ""
	current_tab = clampi(idx, 0, _tab_pages.size() - 1)
	for i in range(_tab_pages.size()):
		_tab_pages[i].visible = (i == current_tab)
		_style_btn(_tab_btns[i], 11, i == current_tab)
		if i == current_tab:
			_tab_btns[i].add_theme_color_override("font_color", Color("#ffe38a"))
	if current_tab == 1:
		_refresh_save_controls()
	elif current_tab == 2:
		_refresh_movement_tab()
	elif current_tab == 3:
		_refresh_graphics_tab()
	elif current_tab == 4:
		_refresh_keybindings_tab()


func set_qa_preview_slots(slots: Array[Dictionary]) -> void:
	_qa_preview_slots = slots


func open_menu(
	p_title_mode: bool,
	tab_idx: int,
	settings: GameSettings,
	save_mgr: SaveManager,
	player: Player2D3D,
	bosses_slain: int,
	placed_count: int,
	playtime_sec: float
) -> void:
	in_title_screen = p_title_mode
	_settings = settings
	_save_mgr = save_mgr
	_listening_action = ""
	visible = true

	_backdrop.color = Color(0.03, 0.03, 0.08, 0.34) if in_title_screen else Color(0.03, 0.03, 0.08, 0.60)
	_title_lbl.text = "AETHERFALL: TERRARIA 3D2D — MÀN HÌNH CHÍNH" if in_title_screen else "MENU TẠM DỪNG & CÀI ĐẶT [ESC]"
	_hdr_qsave_btn.visible = not in_title_screen
	_hdr_resume_btn.text = "▶ VÀO GAME" if in_title_screen else "▶ TIẾP TỤC [ESC]"
	_btn_return_title.visible = not in_title_screen

	refresh_all(player, bosses_slain, placed_count, playtime_sec)
	switch_tab(tab_idx)


func close_menu() -> void:
	_listening_action = ""
	in_title_screen = false
	visible = false
	closed.emit()


func refresh_all(player: Player2D3D, bosses_slain: int, placed_count: int, playtime_sec: float) -> void:
	# Primary Play / Continue button label
	if in_title_screen:
		var latest_s: int = _save_mgr.get_most_recent_slot() if _save_mgr != null else 0
		if latest_s > 0:
			_btn_primary_play.text = "▶ TIẾP TỤC HÀNH TRÌNH (Ô LƯU #" + str(latest_s) + ")"
		else:
			_btn_primary_play.text = "▶ BẮT ĐẦU KHÁM PHÁ THẾ GIỚI 3D2D"
	else:
		_btn_primary_play.text = "▶ TIẾP TỤC TRÒ CHƠI [ESC]"

	# Hero Summary Card
	if player != null:
		var sheet_tex: Texture2D = AssetLoader.load_png("res://assets/characters/" + player.hero_skin + "_albedo.png")
		if sheet_tex != null:
			var fw: float = float(sheet_tex.get_width()) / 16.0
			var fh: float = float(sheet_tex.get_height()) / 24.0
			var at := AtlasTexture.new()
			at.atlas = sheet_tex
			at.region = Rect2(0.0, 0.0, fw, fh)
			_hero_portrait.texture = at
		_hero_name_lbl.text = player.get_hero_skin_label().replace(" (8-Dir)", "")
		_hero_stats_lbl.text = (
			"HP: " + str(player.hp) + "/" + str(player.max_hp)
			+ " · MP: " + str(player.get_mana_int()) + "/" + str(player.max_mana)
			+ " · DEF: " + str(player.defense) + "\n"
			+ player.get_armor_summary_badge()
		)
	var active_s: int = _save_mgr.active_slot if _save_mgr != null else 1
	_hero_prog_lbl.text = (
		"Boss đã hạ: " + str(bosses_slain)
		+ " · Công trình đã xây: " + str(placed_count)
		+ " · Thời gian: " + SaveManager.format_playtime(playtime_sec)
		+ " · Ô lưu hiện tại: #" + str(active_s)
	)

	_refresh_save_controls()
	_refresh_movement_tab()
	_refresh_graphics_tab()
	_refresh_keybindings_tab()


func _refresh_save_controls() -> void:
	if _save_slots_vbox == null:
		return
	var active_s: int = _save_mgr.active_slot if _save_mgr != null else 1
	_save_active_lbl.text = "QUẢN LÝ 3 Ô LƯU TIẾN TRÌNH (Ô Lưu Nhanh [F5]: #" + str(active_s) + ")"
	if _settings != null:
		var on_as: bool = _settings.auto_save_enabled
		_save_autosave_btn.text = "Tự Động Lưu (3p & Hạ Boss): " + ("BẬT" if on_as else "TẮT")
		_save_autosave_btn.add_theme_color_override("font_color", Color("#98ffca") if on_as else Color("#ffae78"))

	for ch in _save_slots_vbox.get_children():
		ch.queue_free()

	var summaries: Array[Dictionary] = _qa_preview_slots if not _qa_preview_slots.is_empty() else (_save_mgr.list_slot_summaries() if _save_mgr != null else [])
	for sm in summaries:
		var slot_i: int = int(sm.get("slot", 1))
		var exists: bool = bool(sm.get("exists", false))
		var card := PanelContainer.new()
		card.size_flags_vertical = Control.SIZE_EXPAND_FILL
		card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		card.add_theme_stylebox_override("panel", _sb_panel_slate)
		_save_slots_vbox.add_child(card)

		var hb := HBoxContainer.new()
		hb.add_theme_constant_override("separation", 10)
		hb.alignment = BoxContainer.ALIGNMENT_CENTER
		card.add_child(hb)

		# Hero Thumbnail
		var ico_box := PanelContainer.new()
		ico_box.custom_minimum_size = Vector2(58, 58)
		ico_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		ico_box.add_theme_stylebox_override("panel", _sb_input_box)
		hb.add_child(ico_box)

		var ico := TextureRect.new()
		ico.custom_minimum_size = Vector2(46, 46)
		ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		if exists:
			var sk_id: String = String(sm.get("hero_skin", "hero_unicorn"))
			var stex: Texture2D = AssetLoader.load_png("res://assets/characters/" + sk_id + "_albedo.png")
			if stex != null:
				var at := AtlasTexture.new()
				at.atlas = stex
				at.region = Rect2(0.0, 0.0, float(stex.get_width()) / 16.0, float(stex.get_height()) / 24.0)
				ico.texture = at
		else:
			ico.texture = AssetLoader.load_png("res://assets/ui/ui_mana_gem.png")
			ico.modulate = Color(0.6, 0.65, 0.8, 0.45)
		ico_box.add_child(ico)

		# Info column
		var info_v := VBoxContainer.new()
		info_v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		info_v.alignment = BoxContainer.ALIGNMENT_CENTER
		info_v.add_theme_constant_override("separation", 3)
		hb.add_child(info_v)

		var t_row := HBoxContainer.new()
		t_row.add_theme_constant_override("separation", 8)
		info_v.add_child(t_row)

		var title_l := Label.new()
		title_l.text = String(sm.get("save_name", "Ô Lưu #" + str(slot_i))) + ("  [★ ĐANG CHỌN]" if slot_i == active_s else "")
		_style_lbl(title_l, 12, Color("#ffe38a") if exists else Color("#8f9cb8"), true, 2)
		t_row.add_child(title_l)

		if exists:
			var ts_l := Label.new()
			ts_l.text = "·  " + String(sm.get("saved_at", ""))
			_style_lbl(ts_l, 10, Color("#9ec4e8"), false, 2)
			t_row.add_child(ts_l)

			var stat_l := Label.new()
			var p_tag: String = (" · Co-op " + str(int(sm.get("party_size", 1))) + "P") if int(sm.get("party_size", 1)) > 1 else ""
			stat_l.text = (
				String(sm.get("hero_skin_label", "")) + "  |  HP " + str(int(sm.get("hp", 100))) + "/" + str(int(sm.get("max_hp", 100)))
				+ " · MP " + str(int(sm.get("mana", 100))) + "/" + str(int(sm.get("max_mana", 100)))
				+ " · DEF " + str(int(sm.get("defense", 0))) + p_tag
			)
			_style_lbl(stat_l, 10, Color("#d4f4ff"), false, 2)
			info_v.add_child(stat_l)

			var sub_l := Label.new()
			sub_l.text = (
				"Boss hạ: " + str(int(sm.get("bosses_slain", 0)))
				+ "  ·  Công trình & Khối: " + str(int(sm.get("placed_count", 0)))
				+ "  ·  Thời gian: " + SaveManager.format_playtime(float(sm.get("playtime_sec", 0.0)))
				+ "  ·  " + String(sm.get("sky_label", ""))
			)
			_style_lbl(sub_l, 10, Color("#a9bedb"), false, 2)
			info_v.add_child(sub_l)
		else:
			var empty_l := Label.new()
			empty_l.text = "— Ô lưu trống. Bấm [LƯU] trong lúc chơi để ghi lại toàn bộ tiến trình vào ô này —"
			_style_lbl(empty_l, 10, Color("#8896b2"), false, 2)
			info_v.add_child(empty_l)

		# Right action buttons
		var act_hb := HBoxContainer.new()
		act_hb.add_theme_constant_override("separation", 6)
		hb.add_child(act_hb)

		var cap_slot: int = slot_i
		var b_save := Button.new()
		b_save.text = "💾 LƯU"
		b_save.custom_minimum_size = Vector2(76, 32)
		b_save.disabled = in_title_screen
		_style_btn(b_save, 10, not in_title_screen and slot_i == active_s)
		b_save.pressed.connect(func() -> void: save_slot_requested.emit(cap_slot))
		act_hb.add_child(b_save)

		var b_load := Button.new()
		b_load.text = "📂 TẢI"
		b_load.custom_minimum_size = Vector2(76, 32)
		b_load.disabled = not exists
		_style_btn(b_load, 10, exists and in_title_screen)
		b_load.pressed.connect(func() -> void: load_slot_requested.emit(cap_slot))
		act_hb.add_child(b_load)

		var b_del := Button.new()
		b_del.text = "XÓA"
		b_del.custom_minimum_size = Vector2(54, 32)
		b_del.disabled = not exists
		_style_btn(b_del, 10, false)
		b_del.add_theme_color_override("font_color", Color("#ff98a4") if exists else Color("#70788f"))
		b_del.pressed.connect(func() -> void: delete_slot_requested.emit(cap_slot))
		act_hb.add_child(b_del)


func _refresh_movement_tab() -> void:
	if _settings == null:
		return
	_mv_mouse_lbl.text = str(int(round(_settings.mouse_sensitivity * 100.0))) + "%"
	_mv_invert_btn.text = "BẬT (Đảo Y)" if _settings.invert_mouse_y else "TẮT (Chuẩn)"
	_mv_invert_btn.add_theme_color_override("font_color", Color("#ffe38a") if _settings.invert_mouse_y else Color("#dce8ff"))

	_mv_orbit_lbl.text = str(int(round(_settings.orbit_speed * 100.0))) + "%"
	_mv_sprint_btn.text = "Tự Chạy Nhanh (+22%)" if _settings.sprint_mode == 1 else "Chuẩn (100%)"
	_mv_sprint_btn.add_theme_color_override("font_color", Color("#98ffca") if _settings.sprint_mode == 1 else Color("#dce8ff"))

	_mv_autojump_btn.text = "BẬT (Tự Bước Bậc)" if _settings.auto_jump_ledge else "TẮT (Nhảy Thủ Công)"
	_mv_autojump_btn.add_theme_color_override("font_color", Color("#98ffca") if _settings.auto_jump_ledge else Color("#ffae78"))

	_mv_holdjump_btn.text = "BẬT (Giữ Nhảy)" if _settings.hold_to_jump else "TẮT (Nhấn Từng Nhịp)"
	_mv_holdjump_btn.add_theme_color_override("font_color", Color("#98ffca") if _settings.hold_to_jump else Color("#ffae78"))

	var sh_txt: String = "Chuẩn (100%)" if _settings.camera_bob_and_shake >= 0.9 else ("Nhẹ (50%)" if _settings.camera_bob_and_shake >= 0.4 else "TẮT (0%)")
	_mv_shake_btn.text = sh_txt
	_mv_shake_btn.add_theme_color_override("font_color", Color("#ffe38a") if _settings.camera_bob_and_shake >= 0.9 else Color("#98f2ff"))


func _refresh_graphics_tab() -> void:
	if _settings == null:
		return
	for i in range(_gr_preset_btns.size()):
		var active_p: bool = (_settings.quality_preset == i)
		_style_btn(_gr_preset_btns[i], 10, active_p)
		if active_p:
			_gr_preset_btns[i].add_theme_color_override("font_color", Color("#ffe38a"))

	_gr_win_btn.text = "Toàn Màn Hình" if _settings.window_mode == 1 else "Cửa Sổ (1600×900)"
	_gr_vsync_btn.text = "BẬT" if _settings.vsync_enabled else "TẮT"
	_gr_vsync_btn.add_theme_color_override("font_color", Color("#98ffca") if _settings.vsync_enabled else Color("#ffae78"))
	_gr_fps_btn.text = "Không Giới Hạn" if _settings.fps_limit <= 0 else (str(_settings.fps_limit) + " FPS")
	var msaa_names: Array[String] = ["Tắt (Nhanh)", "2× MSAA", "4× MSAA (Chuẩn)", "8× MSAA"]
	_gr_msaa_btn.text = msaa_names[clampi(_settings.msaa_3d, 0, 3)]
	var sh_names: Array[String] = ["Tắt Bóng", "Bóng Nhẹ (34m)", "Sắc Nét (58m)"]
	_gr_shadow_btn.text = sh_names[clampi(_settings.shadows_quality, 0, 2)]

	_gr_ssao_btn.text = "BẬT" if _settings.ssao_enabled else "TẮT"
	_gr_ssao_btn.add_theme_color_override("font_color", Color("#98ffca") if _settings.ssao_enabled else Color("#ffae78"))
	_gr_glow_btn.text = "BẬT (HDR 1.02)" if _settings.glow_enabled else "TẮT"
	_gr_glow_btn.add_theme_color_override("font_color", Color("#98ffca") if _settings.glow_enabled else Color("#ffae78"))
	var fl_txt: String = "Đầy Đủ (100%)" if _settings.flora_density >= 0.9 else ("Vừa (50%)" if _settings.flora_density >= 0.4 else "Tắt (0%)")
	_gr_flora_btn.text = fl_txt
	_gr_mute_btn.text = "ĐÃ TẮT TIẾNG" if _settings.audio_muted else "ĐANG BẬT"
	_gr_mute_btn.add_theme_color_override("font_color", Color("#ff98a4") if _settings.audio_muted else Color("#98ffca"))
	_gr_bgm_lbl.text = str(_settings.bgm_volume_pct) + "%"

	var fps_now: int = int(round(Performance.get_monitor(Performance.TIME_FPS)))
	var vram_mb: int = int(round(Performance.get_monitor(Performance.RENDER_VIDEO_MEM_USED) / 1048576.0))
	_gr_perf_lbl.text = (
		"Forward+ Vulkan · Cấu hình: " + _settings.get_quality_preset_label()
		+ " · FPS: " + str(fps_now) + " · VRAM: " + str(vram_mb) + " MB"
	)


func _refresh_keybindings_tab() -> void:
	if _settings == null:
		return
	for act_id in GameSettings.ACTION_ORDER:
		if not _kb_action_btns.has(act_id):
			continue
		var btn: Button = _kb_action_btns[act_id]
		if _listening_action == act_id:
			btn.text = "▶ NHẤN PHÍM..."
			_style_btn(btn, 10, true)
			btn.add_theme_color_override("font_color", Color("#ffe38a"))
		else:
			var kc: int = _settings.get_key(act_id)
			btn.text = "[ " + GameSettings.keycode_to_short_label(kc) + " ]"
			_style_btn(btn, 10, false)
			btn.add_theme_color_override("font_color", Color("#98f2ff"))


func _style_lbl(lbl: Label, sz: int, col: Color, bold: bool = false, outline_sz: int = 2) -> void:
	lbl.add_theme_font_override("font", PixelFont.bold() if bold else PixelFont.regular())
	lbl.add_theme_font_size_override("font_size", sz)
	lbl.add_theme_color_override("font_color", col)
	lbl.add_theme_color_override("font_outline_color", Color(0.05, 0.04, 0.09, 0.96))
	lbl.add_theme_constant_override("outline_size", outline_sz)


func _style_btn(btn: Button, sz: int, accent: bool) -> void:
	btn.focus_mode = Control.FOCUS_NONE
	btn.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	btn.add_theme_font_override("font", PixelFont.bold())
	btn.add_theme_font_size_override("font_size", sz)
	btn.add_theme_color_override("font_color", Color("#ffffff") if accent else Color("#eef3ff"))
	btn.add_theme_color_override("font_hover_color", Color("#ffe38a"))
	btn.add_theme_color_override("font_disabled_color", Color("#757e96"))
	btn.add_theme_color_override("font_outline_color", Color(0.05, 0.04, 0.09, 0.96))
	btn.add_theme_constant_override("outline_size", 2)
	btn.add_theme_stylebox_override("normal", _sb_btn_ai if accent else _sb_btn_normal)
	btn.add_theme_stylebox_override("hover", _sb_btn_hover)
	btn.add_theme_stylebox_override("pressed", _sb_btn_hover)
	btn.add_theme_stylebox_override("disabled", _sb_btn_disabled)
