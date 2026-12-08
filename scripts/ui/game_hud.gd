class_name GameHud
extends CanvasLayer

## 100% Pixel Low-Poly 9-Slice HUD + Minecraft-Style Bottom-Left In-Game Chat ([ENTER])!
## Zero smooth CSS-rounded panels: every frame, hotbar socket, 4x5 inventory slot, segmented
## crystal HP bar, boss bar, and button uses FILTER_NEAREST 45°-chamfered pixel PNGs
## + crisp aliased Vietnamese-safe pixel typography.

signal craft_requested(recipe_idx: int)
signal slot_clicked(slot_idx: int)
signal chat_message_submitted(message_text: String)
signal bag_item_clicked(item_id: String)
signal camera_mode_clicked()
signal equip_requested(item_id: String)
signal unequip_requested(slot_key: String)
signal use_item_requested(item_id: String)
signal sort_bag_requested()
signal hotbar_assign_requested(item_id: String, slot_idx: int)
signal drop_item_requested(item_id: String, drop_all: bool, prefer_bag: bool)
signal drop_hotbar_slot_requested(slot_idx: int, drop_all: bool)
signal multiplayer_clicked()
signal menu_clicked()
signal campaign_hub_clicked()

var _pixel_font: Font
var _pixel_font_bold: Font
var _pixel_font_compact: Font

var _sb_panel_slate: StyleBoxTexture
var _sb_panel_chat: StyleBoxTexture
var _sb_panel_midnight: StyleBoxTexture
var _sb_fp_hotbar_tray: StyleBoxTexture
var _sb_chip_pill: StyleBoxTexture
var _sb_chip_pill_hover: StyleBoxTexture
var _sb_panel_boss: StyleBoxTexture
var _sb_slot_normal: StyleBoxTexture
var _sb_slot_selected: StyleBoxTexture
var _sb_btn_normal: StyleBoxTexture
var _sb_btn_hover: StyleBoxTexture
var _sb_btn_disabled: StyleBoxTexture
var _sb_btn_ai: StyleBoxTexture
var _sb_input_box: StyleBoxTexture
var _sb_bar_frame: StyleBoxTexture
var _sb_mana_frame: StyleBoxTexture
var _sb_mana_warn_frame: StyleBoxTexture
var _sb_mana_fill: StyleBoxTexture
var _sb_boss_fill: StyleBoxTexture
var _hp_fills: Dictionary = {}
var hp_bar_theme: String = "red"

var _slot_panels: Array[PanelContainer] = []
var _slot_icons: Array[TextureRect] = []
var _slot_counts: Array[Label] = []
var _top_left_vbox: VBoxContainer
var _hotbar_hbox: HBoxContainer
var _bar_panel: PanelContainer
var _top_left_item_row: HBoxContainer
var _fp_bottom_dock: VBoxContainer
var _fp_hotbar_frame: PanelContainer
var _fp_item_title_lbl: Label
var _is_fp_layout: bool = false
var _selected_title: Label
var _selected_desc: Label

var _hp_bar: ProgressBar
var _hp_value_overlay: Label
var _mana_bar: ProgressBar
var _mana_value_overlay: Label
var _last_mana_warn: bool = false
var _hp_stat_label: Label
var _station_label: Label

var _top_right_vbox: VBoxContainer
var _biome_label: Label
var _controls_panel: PanelContainer
var _controls_label: Label
var _user_hide_controls: bool = false
var _crosshair_root: Control
var _cam_mode_label: String = "Thứ 3 Chính Giữa"

var _boss_panel: PanelContainer
var _boss_title: Label
var _boss_bar: ProgressBar
var _boss_hp_text: Label
var _boss_parts_row: HBoxContainer
var _boss_parts_hash: String = ""
var _boss_has_multi_parts: bool = false

var _toast_panel: PanelContainer
var _toast_label: Label
var _toast_timer: float = 0.0

var _dread_edges: Array[ColorRect] = []
var _dread_alpha: float = 0.0
var _dread_pulse_t: float = 0.0
var _cinematic_flash_rect: ColorRect = null
var _cinematic_flash_timer: float = 0.0
var _cinematic_flash_dur: float = 0.45
var _cinematic_flash_peak: float = 0.0
var _cinematic_flash_col: Color = Color.WHITE

var _cc_panel: PanelContainer
var _cc_label: Label
var _cc_bar: ProgressBar

# Redesigned 3-Column Visual Equipment, 30-Slot Inventory & Crafting Workshop ([C]/[I])
var craft_drawer: PanelContainer
var _craft_open: bool = false
var _last_craft_hash: String = ""

var _ws_station_pills: HBoxContainer
var _hero_preview_rect: TextureRect
var _hero_preview_name: Label
var _hero_preview_dir_lbl: Label
var _preview_dir: int = 0
var _equip_slot_nodes: Dictionary = {}
var _ws_stats_label: Label
var _ws_perks_label: Label
var _ws_set_bonus_panel: PanelContainer
var _ws_set_bonus_title: Label
var _ws_set_bonus_desc: Label

var _ws_hotbar_row: HBoxContainer
var _bag_grid: GridContainer
var _bag_sel_id: String = ""
var _bag_sel_from_hotbar: bool = false
var _bag_sel_icon: TextureRect
var _bag_sel_name: Label
var _bag_sel_stats: Label
var _bag_sel_desc: Label
var _bag_sel_actions: HBoxContainer

var _craft_filter: String = "all"
var _craft_class_filter: String = "all"
var _craft_only_ready: bool = false
var _craft_filter_btns: Dictionary = {}
var _craft_ready_btn: Button
var _craft_class_btn: Button
var _c3_head: Label
var _recipe_grid: GridContainer
var _selected_recipe_idx: int = 0
var _craft_search_box: LineEdit = null
var _craft_search_query: String = ""
var _craft_page: int = 0
var _craft_page_lbl: Label = null
var _craft_page_prev_btn: Button = null
var _craft_page_next_btn: Button = null
const RECIPES_PER_PAGE: int = 48
var _rec_icon_frame: PanelContainer
var _rec_icon: TextureRect
var _rec_name: Label
var _rec_station: Label
var _rec_stats: Label
var _rec_desc: Label
var _rec_ing_hbox: HBoxContainer
var _rec_craft_btn: Button
var _eq_watermarks: Dictionary = {}

# Minecraft-Style Bottom-Left In-Game Chat ([ENTER] / [/]) + Lightweight [F3] Mini Debug Bar
var chat_box: InGameChatBox
var qa_freeze_chat_fade: bool = false
var mini_debug_enabled: bool = false
var _mini_debug_panel: PanelContainer
var _mini_debug_label: Label
var banner_modal: BannerEditorModal
var multiplayer_modal: MultiplayerModal
var game_menu_modal: GameMenuModal
var campaign_hub_modal: CampaignHubModal
var _party_panel: PanelContainer
var _party_vbox: VBoxContainer
var _last_party_hash: String = ""


func setup() -> void:
	_init_pixel_styles()
	_build_dread_vignette()
	_build_hotbar_and_stats()
	_build_top_right_info()
	_build_boss_bar_and_toast()
	_build_crafting_and_inventory_drawer()
	_build_in_game_chat()
	_build_mini_debug_bar()
	_build_banner_editor_modal()
	_build_multiplayer_modal()
	_build_game_menu_modal()
	_build_campaign_hub_modal()
	_build_pixel_crosshair()


func _init_pixel_styles() -> void:
	_pixel_font = PixelFont.regular()
	_pixel_font_bold = PixelFont.bold()
	_pixel_font_compact = PixelFont.compact()

	_sb_panel_slate = _make_9slice("res://assets/ui/ui_panel_slate.png", 10.0, 12.0, 9.0)
	_sb_panel_chat = _make_9slice("res://assets/ui/ui_panel_chat.png", 10.0, 12.0, 10.0)
	_sb_panel_midnight = _make_9slice("res://assets/ui/ui_panel_midnight.png", 6.0, 12.0, 10.0)
	_sb_fp_hotbar_tray = _make_9slice("res://assets/ui/ui_panel_midnight.png", 6.0, 8.0, 6.0)
	_sb_chip_pill = _make_9slice("res://assets/ui/ui_chip_pill.png", 5.0, 10.0, 5.0)
	_sb_chip_pill_hover = _make_9slice("res://assets/ui/ui_chip_pill_hover.png", 5.0, 10.0, 5.0)
	_sb_panel_boss = _make_9slice("res://assets/ui/ui_panel_boss.png", 10.0, 14.0, 10.0)
	_sb_slot_normal = _make_9slice("res://assets/ui/ui_slot_normal.png", 7.0, 4.0, 4.0)
	_sb_slot_selected = _make_9slice("res://assets/ui/ui_slot_selected.png", 7.0, 4.0, 4.0)
	_sb_btn_normal = _make_9slice("res://assets/ui/ui_btn_normal.png", 6.0, 10.0, 5.0)
	_sb_btn_hover = _make_9slice("res://assets/ui/ui_btn_hover.png", 6.0, 10.0, 5.0)
	_sb_btn_disabled = _make_9slice("res://assets/ui/ui_btn_disabled.png", 6.0, 10.0, 5.0)
	_sb_btn_ai = _make_9slice("res://assets/ui/ui_btn_ai.png", 6.0, 10.0, 5.0)
	_sb_input_box = _make_9slice("res://assets/ui/ui_input_box.png", 5.0, 10.0, 6.0)
	_sb_bar_frame = _make_9slice("res://assets/ui/ui_bar_frame.png", 5.0, 4.0, 4.0)
	_sb_mana_frame = _make_9slice("res://assets/ui/ui_bar_frame_mana.png", 5.0, 4.0, 4.0)
	_sb_mana_warn_frame = _make_9slice("res://assets/ui/ui_bar_frame_mana_warn.png", 5.0, 4.0, 4.0)
	_sb_mana_fill = _make_bar_fill("res://assets/ui/ui_mana_fill.png")

	_sb_boss_fill = _make_bar_fill("res://assets/ui/ui_boss_fill.png")
	_hp_fills = {
		"red": _make_bar_fill("res://assets/ui/ui_hp_fill.png"),
		"green": _make_bar_fill("res://assets/ui/ui_hp_fill_green.png"),
		"cyan": _make_bar_fill("res://assets/ui/ui_hp_fill_cyan.png"),
		"gold": _make_bar_fill("res://assets/ui/ui_hp_fill_gold.png"),
		"purple": _make_bar_fill("res://assets/ui/ui_hp_fill_purple.png"),
	}
	_eq_watermarks = {
		"head": AssetLoader.load_png("res://assets/ui/ui_eq_head.png"),
		"body": AssetLoader.load_png("res://assets/ui/ui_eq_body.png"),
		"legs": AssetLoader.load_png("res://assets/ui/ui_eq_legs.png"),
		"acc_0": AssetLoader.load_png("res://assets/ui/ui_eq_acc.png"),
		"acc_1": AssetLoader.load_png("res://assets/ui/ui_eq_acc.png"),
		"acc_2": AssetLoader.load_png("res://assets/ui/ui_eq_acc.png"),
		"acc_3": AssetLoader.load_png("res://assets/ui/ui_eq_acc.png"),
		"acc_4": AssetLoader.load_png("res://assets/ui/ui_eq_acc.png"),
		"acc_5": AssetLoader.load_png("res://assets/ui/ui_eq_acc.png"),
		"vanity": AssetLoader.load_png("res://assets/ui/ui_eq_skin.png"),
	}


func _make_9slice(res_path: String, margin: float, pad_x: float, pad_y: float) -> StyleBoxTexture:
	var sb := StyleBoxTexture.new()
	sb.texture = AssetLoader.load_png(res_path)
	sb.texture_margin_left = margin
	sb.texture_margin_right = margin
	sb.texture_margin_top = margin
	sb.texture_margin_bottom = margin
	sb.content_margin_left = pad_x
	sb.content_margin_right = pad_x
	sb.content_margin_top = pad_y
	sb.content_margin_bottom = pad_y
	sb.axis_stretch_horizontal = StyleBoxTexture.AXIS_STRETCH_MODE_STRETCH
	sb.axis_stretch_vertical = StyleBoxTexture.AXIS_STRETCH_MODE_STRETCH
	return sb


func _make_bar_fill(res_path: String) -> StyleBoxTexture:
	var sb := StyleBoxTexture.new()
	sb.texture = AssetLoader.load_png(res_path)
	sb.texture_margin_left = 4.0
	sb.texture_margin_right = 4.0
	sb.texture_margin_top = 3.0
	sb.texture_margin_bottom = 3.0
	sb.axis_stretch_horizontal = StyleBoxTexture.AXIS_STRETCH_MODE_TILE
	sb.axis_stretch_vertical = StyleBoxTexture.AXIS_STRETCH_MODE_STRETCH
	return sb


func _style_label(lbl: Label, font_sz: int, col: Color, bold: bool = false, outline_px: int = 3) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(font_sz, bold)
	var snapped_font: Font = picked["font"] as Font
	var snapped_sz: int = int(picked["size"])
	var max_out: int = 2 if snapped_sz <= 10 else (3 if snapped_sz <= 12 else 4)
	lbl.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	lbl.add_theme_font_override("font", snapped_font)
	lbl.add_theme_font_size_override("font_size", snapped_sz)
	lbl.add_theme_color_override("font_color", col)
	lbl.add_theme_constant_override("outline_size", mini(outline_px, max_out))
	lbl.add_theme_color_override("font_outline_color", Color(0.05, 0.04, 0.09, 0.98))


func _style_pixel_button(btn: Button, font_sz: int = 12, is_ai: bool = false) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(font_sz, true)
	var snapped_font: Font = picked["font"] as Font
	var snapped_sz: int = int(picked["size"])
	var out_px: int = 2 if snapped_sz <= 10 else 3
	btn.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	btn.focus_mode = Control.FOCUS_NONE
	btn.add_theme_font_override("font", snapped_font)
	btn.add_theme_font_size_override("font_size", snapped_sz)
	btn.add_theme_color_override("font_color", Color("#e6fbff") if is_ai else Color("#fff4d6"))
	btn.add_theme_color_override("font_hover_color", Color("#ffffff"))
	btn.add_theme_color_override("font_disabled_color", Color("#7c7a94"))
	btn.add_theme_constant_override("outline_size", out_px)
	btn.add_theme_color_override("font_outline_color", Color(0.05, 0.04, 0.09, 0.98))
	btn.add_theme_stylebox_override("normal", _sb_btn_ai if is_ai else _sb_btn_normal)
	btn.add_theme_stylebox_override("hover", _sb_btn_hover)
	btn.add_theme_stylebox_override("pressed", _sb_btn_hover)
	btn.add_theme_stylebox_override("disabled", _sb_btn_disabled)


func _make_pixel_panel(sb: StyleBoxTexture) -> PanelContainer:
	var p := PanelContainer.new()
	p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	p.add_theme_stylebox_override("panel", sb)
	return p


func _build_hotbar_and_stats() -> void:
	_top_left_vbox = VBoxContainer.new()
	_top_left_vbox.position = Vector2(16, 12)
	_top_left_vbox.add_theme_constant_override("separation", 6)
	add_child(_top_left_vbox)

	# Row 1: 9 Chamfered Octagonal Pixel Low-Poly Hotbar Sockets (Top-Left in TPS · Bottom-Center Minecraft style in FP!)
	_hotbar_hbox = HBoxContainer.new()
	_hotbar_hbox.add_theme_constant_override("separation", 5)
	_top_left_vbox.add_child(_hotbar_hbox)

	for i in range(9):
		var slot_p: PanelContainer = _make_pixel_panel(_sb_slot_normal)
		slot_p.custom_minimum_size = Vector2(54, 54)
		_hotbar_hbox.add_child(slot_p)
		_slot_panels.append(slot_p)

		var ctrl := Control.new()
		ctrl.custom_minimum_size = Vector2(44, 44)
		slot_p.add_child(ctrl)

		var icon := TextureRect.new()
		icon.position = Vector2(4, 4)
		icon.size = Vector2(36, 36)
		icon.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		icon.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		icon.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		ctrl.add_child(icon)
		_slot_icons.append(icon)

		var key_lbl := Label.new()
		key_lbl.text = str(i + 1)
		key_lbl.position = Vector2(0, -2)
		_style_label(key_lbl, 11, Color("#b8b4d8"), true, 3)
		ctrl.add_child(key_lbl)

		var cnt_lbl := Label.new()
		cnt_lbl.position = Vector2(10, 27)
		cnt_lbl.size = Vector2(34, 18)
		cnt_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
		_style_label(cnt_lbl, 12, Color("#fff3c4"), true, 3)
		ctrl.add_child(cnt_lbl)
		_slot_counts.append(cnt_lbl)

		var btn := Button.new()
		btn.flat = true
		btn.focus_mode = Control.FOCUS_NONE
		btn.position = Vector2(-2, -2)
		btn.size = Vector2(48, 48)
		btn.button_mask = MOUSE_BUTTON_MASK_LEFT | MOUSE_BUTTON_MASK_MIDDLE
		var slot_i: int = i
		btn.gui_input.connect(func(ev: InputEvent) -> void:
			if ev is InputEventMouseButton and ev.pressed:
				var mb: InputEventMouseButton = ev as InputEventMouseButton
				if mb.button_index == MOUSE_BUTTON_MIDDLE or (mb.button_index == MOUSE_BUTTON_LEFT and mb.alt_pressed):
					drop_hotbar_slot_requested.emit(slot_i, mb.ctrl_pressed or mb.shift_pressed)
				elif mb.button_index == MOUSE_BUTTON_LEFT:
					slot_clicked.emit(slot_i)
		)
		ctrl.add_child(btn)

	# Row 2: Faceted Ruby Heart HP + Sapphire Star Mana Gauges (Left) + Quick Buttons & Stats (Right)
	_bar_panel = _make_pixel_panel(_sb_panel_slate)
	_top_left_vbox.add_child(_bar_panel)

	var ivbox := VBoxContainer.new()
	ivbox.add_theme_constant_override("separation", 5)
	_bar_panel.add_child(ivbox)

	var stats_hbox := HBoxContainer.new()
	stats_hbox.add_theme_constant_override("separation", 10)
	stats_hbox.alignment = BoxContainer.ALIGNMENT_BEGIN
	ivbox.add_child(stats_hbox)

	var gauges_vbox := VBoxContainer.new()
	gauges_vbox.add_theme_constant_override("separation", 4)
	stats_hbox.add_child(gauges_vbox)

	# Gauge 1: Ruby Heart + Segmented Pixel HP Bar
	var hp_line := HBoxContainer.new()
	hp_line.add_theme_constant_override("separation", 7)
	hp_line.alignment = BoxContainer.ALIGNMENT_CENTER
	gauges_vbox.add_child(hp_line)

	var heart_ico := TextureRect.new()
	heart_ico.custom_minimum_size = Vector2(24, 24)
	heart_ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	heart_ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	heart_ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	heart_ico.texture = AssetLoader.load_png("res://assets/ui/ui_heart_gem.png")
	hp_line.add_child(heart_ico)

	var bar_wrap := Control.new()
	bar_wrap.custom_minimum_size = Vector2(188, 22)
	hp_line.add_child(bar_wrap)

	_hp_bar = ProgressBar.new()
	_hp_bar.position = Vector2.ZERO
	_hp_bar.size = Vector2(188, 22)
	_hp_bar.show_percentage = false
	_hp_bar.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_hp_bar.add_theme_stylebox_override("background", _sb_bar_frame)
	_hp_bar.add_theme_stylebox_override("fill", _hp_fills["red"])
	bar_wrap.add_child(_hp_bar)

	_hp_value_overlay = Label.new()
	_hp_value_overlay.position = Vector2(0, 1)
	_hp_value_overlay.size = Vector2(188, 20)
	_hp_value_overlay.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_hp_value_overlay.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_style_label(_hp_value_overlay, 12, Color("#ffffff"), true, 3)
	bar_wrap.add_child(_hp_value_overlay)

	# Gauge 2: Sapphire Astral Star Gem + Segmented Pixel Aether Mana Bar (MP)
	var mp_line := HBoxContainer.new()
	mp_line.add_theme_constant_override("separation", 7)
	mp_line.alignment = BoxContainer.ALIGNMENT_CENTER
	gauges_vbox.add_child(mp_line)

	var mana_ico := TextureRect.new()
	mana_ico.custom_minimum_size = Vector2(24, 24)
	mana_ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	mana_ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	mana_ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	mana_ico.texture = AssetLoader.load_png("res://assets/ui/ui_mana_gem.png")
	mp_line.add_child(mana_ico)

	var mp_wrap := Control.new()
	mp_wrap.custom_minimum_size = Vector2(188, 20)
	mp_line.add_child(mp_wrap)

	_mana_bar = ProgressBar.new()
	_mana_bar.position = Vector2.ZERO
	_mana_bar.size = Vector2(188, 20)
	_mana_bar.show_percentage = false
	_mana_bar.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_mana_bar.add_theme_stylebox_override("background", _sb_mana_frame)
	_mana_bar.add_theme_stylebox_override("fill", _sb_mana_fill)
	mp_wrap.add_child(_mana_bar)

	_mana_value_overlay = Label.new()
	_mana_value_overlay.position = Vector2(0, 0)
	_mana_value_overlay.size = Vector2(188, 20)
	_mana_value_overlay.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_mana_value_overlay.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_style_label(_mana_value_overlay, 11, Color("#e8f8ff"), true, 3)
	mp_wrap.add_child(_mana_value_overlay)

	# Right Column beside stacked HP/MP: Quick Pixel Buttons (Top) + DEF / MP Regen Readout (Bottom)
	var right_vbox := VBoxContainer.new()
	right_vbox.add_theme_constant_override("separation", 5)
	right_vbox.alignment = BoxContainer.ALIGNMENT_CENTER
	stats_hbox.add_child(right_vbox)

	var btn_row := HBoxContainer.new()
	btn_row.add_theme_constant_override("separation", 4)
	right_vbox.add_child(btn_row)

	var btn_cam := Button.new()
	btn_cam.text = "GÓC [V]"
	btn_cam.custom_minimum_size = Vector2(56, 24)
	_style_pixel_button(btn_cam, 9, false)
	btn_cam.pressed.connect(func() -> void: camera_mode_clicked.emit())
	btn_row.add_child(btn_cam)

	var btn_inv := Button.new()
	btn_inv.text = "KHO [C]"
	btn_inv.custom_minimum_size = Vector2(56, 24)
	_style_pixel_button(btn_inv, 9, false)
	btn_inv.pressed.connect(func() -> void: toggle_crafting())
	btn_row.add_child(btn_inv)

	var btn_hub := Button.new()
	btn_hub.text = "11 HỆ [J]"
	btn_hub.custom_minimum_size = Vector2(68, 24)
	_style_pixel_button(btn_hub, 9, true)
	btn_hub.add_theme_color_override("font_color", Color("#ffe48a"))
	btn_hub.pressed.connect(func() -> void: campaign_hub_clicked.emit())
	btn_row.add_child(btn_hub)

	var btn_chat := Button.new()
	btn_chat.text = "CHAT [↵]"
	btn_chat.custom_minimum_size = Vector2(60, 24)
	_style_pixel_button(btn_chat, 9, false)
	btn_chat.add_theme_color_override("font_color", Color("#b8f0ff"))
	btn_chat.pressed.connect(func() -> void: toggle_chat())
	btn_row.add_child(btn_chat)

	var btn_mp := Button.new()
	btn_mp.text = "CO-OP [U]"
	btn_mp.custom_minimum_size = Vector2(64, 24)
	_style_pixel_button(btn_mp, 9, false)
	btn_mp.add_theme_color_override("font_color", Color("#98f5ff"))
	btn_mp.pressed.connect(func() -> void: multiplayer_clicked.emit())
	btn_row.add_child(btn_mp)

	var btn_menu := Button.new()
	btn_menu.text = "MENU"
	btn_menu.custom_minimum_size = Vector2(52, 24)
	_style_pixel_button(btn_menu, 9, false)
	btn_menu.add_theme_color_override("font_color", Color("#ffe29a"))
	btn_menu.pressed.connect(func() -> void: menu_clicked.emit())
	btn_row.add_child(btn_menu)

	_hp_stat_label = Label.new()
	_style_label(_hp_stat_label, 11, Color("#ffdca8"), true, 3)
	right_vbox.add_child(_hp_stat_label)

	_top_left_item_row = HBoxContainer.new()
	_top_left_item_row.add_theme_constant_override("separation", 8)
	ivbox.add_child(_top_left_item_row)

	_selected_title = Label.new()
	_style_label(_selected_title, 13, Color("#ffd97d"), true, 3)
	_top_left_item_row.add_child(_selected_title)

	_selected_desc = Label.new()
	_style_label(_selected_desc, 12, Color("#d4d4ec"), false, 3)
	_top_left_item_row.add_child(_selected_desc)

	_station_label = Label.new()
	_style_label(_station_label, 11, Color("#7ef7d4"), false, 3)
	ivbox.add_child(_station_label)

	# Row 3 (Co-op / Multiplayer ONLY): Compact Party Raid Frame hidden in 1P solo mode!
	_party_panel = _make_pixel_panel(_sb_panel_midnight)
	_party_panel.visible = false
	_party_panel.custom_minimum_size = Vector2(288, 0)
	_party_panel.size_flags_horizontal = Control.SIZE_SHRINK_BEGIN
	_top_left_vbox.add_child(_party_panel)

	_party_vbox = VBoxContainer.new()
	_party_vbox.add_theme_constant_override("separation", 4)
	_party_panel.add_child(_party_vbox)

	# Minecraft-Style Bottom-Center First-Person Hotbar Dock (Active Item Name + Chamfered Midnight Tray!)
	_fp_bottom_dock = VBoxContainer.new()
	_fp_bottom_dock.anchor_left = 0.5
	_fp_bottom_dock.anchor_right = 0.5
	_fp_bottom_dock.anchor_top = 1.0
	_fp_bottom_dock.anchor_bottom = 1.0
	_fp_bottom_dock.offset_left = -284
	_fp_bottom_dock.offset_right = 284
	_fp_bottom_dock.offset_top = -100
	_fp_bottom_dock.offset_bottom = -10
	_fp_bottom_dock.alignment = BoxContainer.ALIGNMENT_END
	_fp_bottom_dock.add_theme_constant_override("separation", 4)
	_fp_bottom_dock.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_fp_bottom_dock.visible = false
	add_child(_fp_bottom_dock)

	_fp_item_title_lbl = Label.new()
	_fp_item_title_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_fp_item_title_lbl.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_style_label(_fp_item_title_lbl, 13, Color("#ffe38a"), true, 3)
	_fp_bottom_dock.add_child(_fp_item_title_lbl)

	_fp_hotbar_frame = _make_pixel_panel(_sb_fp_hotbar_tray)
	_fp_hotbar_frame.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	_fp_bottom_dock.add_child(_fp_hotbar_frame)


func _build_top_right_info() -> void:
	_top_right_vbox = VBoxContainer.new()
	_top_right_vbox.anchor_left = 1.0
	_top_right_vbox.anchor_right = 1.0
	_top_right_vbox.offset_left = -376
	_top_right_vbox.offset_right = -14
	_top_right_vbox.offset_top = 12
	_top_right_vbox.add_theme_constant_override("separation", 6)
	add_child(_top_right_vbox)

	var biome_p: PanelContainer = _make_pixel_panel(_sb_panel_slate)
	_top_right_vbox.add_child(biome_p)

	_biome_label = Label.new()
	_style_label(_biome_label, 12, Color("#eef0ff"), false, 3)
	biome_p.add_child(_biome_label)

	_controls_panel = _make_pixel_panel(_sb_panel_slate)
	_top_right_vbox.add_child(_controls_panel)

	_controls_label = Label.new()
	_style_label(_controls_label, 11, Color("#cfd4eb"), false, 3)
	_controls_panel.add_child(_controls_label)
	refresh_controls_help(null)


func refresh_controls_help(settings: GameSettings) -> void:
	if _controls_label == null:
		return
	var k_move: String = "WASD"
	var k_orb: String = "Q/E"
	var k_cam: String = "V"
	var k_jump: String = "Space"
	var k_dash: String = "Shift"
	var k_int: String = "F"
	var k_drop: String = "G"
	if settings != null:
		k_move = (
			GameSettings.keycode_to_short_label(settings.get_key("move_forward"))
			+ GameSettings.keycode_to_short_label(settings.get_key("move_left"))
			+ GameSettings.keycode_to_short_label(settings.get_key("move_back"))
			+ GameSettings.keycode_to_short_label(settings.get_key("move_right"))
		)
		k_orb = GameSettings.keycode_to_short_label(settings.get_key("cam_orbit_left")) + "/" + GameSettings.keycode_to_short_label(settings.get_key("cam_orbit_right"))
		k_cam = GameSettings.keycode_to_short_label(settings.get_key("camera_mode"))
		k_jump = GameSettings.keycode_to_short_label(settings.get_key("jump"))
		k_dash = GameSettings.keycode_to_short_label(settings.get_key("dash"))
		k_int = GameSettings.keycode_to_short_label(settings.get_key("interact"))
		k_drop = GameSettings.keycode_to_short_label(settings.get_key("drop_item"))
	_controls_label.text = (
		"ĐIỀU KHIỂN PIXEL LOW-POLY ([F1] Ẩn · [ESC] Menu):\n"
		+ "• [J] 11 Hệ Phái, 12 Hầm Ngục & Bestiary | [ENTER] Chat\n"
		+ "• [" + k_cam + "] 3 Góc Nhìn | [P] Đổi Nhân Vật | [U] Co-op\n"
		+ "• [F5/F9] Lưu/Nạp | [T] Xoay | [K] Trời | [N] Nhạc\n"
		+ "• [" + k_move + "] Đi 3D | [" + k_orb + "] Xoay | [-/+] Zoom Cam\n"
		+ "• [" + k_jump + "/" + k_dash + "] Nhảy/Bay/Lướt | [" + k_int + "] NPC | [" + k_drop + "] Vứt | [B] Boss"
	)


func _build_boss_bar_and_toast() -> void:
	_boss_panel = _make_pixel_panel(_sb_panel_boss)
	_boss_panel.anchor_left = 0.5
	_boss_panel.anchor_right = 0.5
	_boss_panel.anchor_top = 1.0
	_boss_panel.anchor_bottom = 1.0
	_boss_panel.offset_left = -384
	_boss_panel.offset_right = 384
	_boss_panel.offset_top = -94
	_boss_panel.offset_bottom = -16
	_boss_panel.visible = false
	add_child(_boss_panel)

	var bh := HBoxContainer.new()
	bh.add_theme_constant_override("separation", 10)
	bh.alignment = BoxContainer.ALIGNMENT_CENTER
	_boss_panel.add_child(bh)

	var skull := TextureRect.new()
	skull.custom_minimum_size = Vector2(44, 44)
	skull.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	skull.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	skull.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	skull.texture = AssetLoader.load_png("res://assets/ui/ui_boss_emblem.png")
	bh.add_child(skull)

	var bv := VBoxContainer.new()
	bv.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	bv.add_theme_constant_override("separation", 4)
	bh.add_child(bv)

	var hrow := HBoxContainer.new()
	hrow.add_theme_constant_override("separation", 16)
	bv.add_child(hrow)

	_boss_title = Label.new()
	_boss_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_label(_boss_title, 14, Color("#ffd199"), true, 3)
	hrow.add_child(_boss_title)

	_boss_hp_text = Label.new()
	_style_label(_boss_hp_text, 13, Color("#ffe6ea"), true, 3)
	hrow.add_child(_boss_hp_text)

	_boss_bar = ProgressBar.new()
	_boss_bar.custom_minimum_size = Vector2(648, 22)
	_boss_bar.show_percentage = false
	_boss_bar.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_boss_bar.add_theme_stylebox_override("background", _sb_bar_frame)
	_boss_bar.add_theme_stylebox_override("fill", _sb_boss_fill)
	bv.add_child(_boss_bar)

	_boss_parts_row = HBoxContainer.new()
	_boss_parts_row.add_theme_constant_override("separation", 5)
	_boss_parts_row.alignment = BoxContainer.ALIGNMENT_CENTER
	_boss_parts_row.visible = false
	bv.add_child(_boss_parts_row)

	# Top-Center Pixel Low-Poly Toast Banner (clear of Hotbar & Top-Right!)
	_toast_panel = _make_pixel_panel(_sb_panel_chat)
	_toast_panel.anchor_left = 0.5
	_toast_panel.anchor_right = 0.5
	_toast_panel.offset_left = -210
	_toast_panel.offset_right = 310
	_toast_panel.offset_top = 12
	_toast_panel.visible = false
	add_child(_toast_panel)

	_toast_label = Label.new()
	_toast_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_toast_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_label(_toast_label, 12, Color("#fff2c7"), true, 3)
	_toast_panel.add_child(_toast_label)

	# Top-Center Crowd-Control Struggle Alert Panel (cleanly below _toast_panel & right of HP/MP bar)
	_cc_panel = _make_pixel_panel(_sb_panel_boss)
	_cc_panel.anchor_left = 0.5
	_cc_panel.anchor_right = 0.5
	_cc_panel.offset_left = -205
	_cc_panel.offset_right = 305
	_cc_panel.offset_top = 74
	_cc_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_cc_panel.visible = false
	add_child(_cc_panel)

	var ccv := VBoxContainer.new()
	ccv.add_theme_constant_override("separation", 4)
	ccv.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_cc_panel.add_child(ccv)

	_cc_label = Label.new()
	_cc_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_cc_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_cc_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_style_label(_cc_label, 11, Color("#ffc4dc"), true, 3)
	ccv.add_child(_cc_label)

	_cc_bar = ProgressBar.new()
	_cc_bar.custom_minimum_size = Vector2(468, 12)
	_cc_bar.show_percentage = false
	_cc_bar.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_cc_bar.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_cc_bar.add_theme_stylebox_override("background", _sb_bar_frame)
	_cc_bar.add_theme_stylebox_override("fill", _sb_boss_fill)
	ccv.add_child(_cc_bar)


func _build_dread_vignette() -> void:
	_dread_edges.clear()
	var vig_shader := Shader.new()
	vig_shader.code = """shader_type canvas_item;
uniform vec2 fade_dir = vec2(0.0, 1.0);
void fragment() {
	float t = (fade_dir.y > 0.5) ? (1.0 - UV.y) : ((fade_dir.y < -0.5) ? UV.y : ((fade_dir.x > 0.5) ? (1.0 - UV.x) : UV.x));
	COLOR.a *= pow(clamp(t, 0.0, 1.0), 1.65);
}
"""
	var edge_defs: Array[Dictionary] = [
		{"al": 0.0, "ar": 1.0, "at": 0.0, "ab": 0.0, "ol": 0.0, "or": 0.0, "ot": 0.0, "ob": 112.0, "dir": Vector2(0.0, 1.0)},
		{"al": 0.0, "ar": 1.0, "at": 1.0, "ab": 1.0, "ol": 0.0, "or": 0.0, "ot": -112.0, "ob": 0.0, "dir": Vector2(0.0, -1.0)},
		{"al": 0.0, "ar": 0.0, "at": 0.0, "ab": 1.0, "ol": 0.0, "or": 112.0, "ot": 0.0, "ob": 0.0, "dir": Vector2(1.0, 0.0)},
		{"al": 1.0, "ar": 1.0, "at": 0.0, "ab": 1.0, "ol": -112.0, "or": 0.0, "ot": 0.0, "ob": 0.0, "dir": Vector2(-1.0, 0.0)},
	]
	for ed in edge_defs:
		var r := ColorRect.new()
		r.anchor_left = float(ed["al"])
		r.anchor_right = float(ed["ar"])
		r.anchor_top = float(ed["at"])
		r.anchor_bottom = float(ed["ab"])
		r.offset_left = float(ed["ol"])
		r.offset_right = float(ed["or"])
		r.offset_top = float(ed["ot"])
		r.offset_bottom = float(ed["ob"])
		r.mouse_filter = Control.MOUSE_FILTER_IGNORE
		r.color = Color(0.24, 0.02, 0.18, 0.0)
		var emat := ShaderMaterial.new()
		emat.shader = vig_shader
		emat.set_shader_parameter("fade_dir", ed["dir"])
		r.material = emat
		r.visible = false
		add_child(r)
		_dread_edges.append(r)

	_cinematic_flash_rect = ColorRect.new()
	_cinematic_flash_rect.set_anchors_preset(Control.PRESET_FULL_RECT)
	_cinematic_flash_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_cinematic_flash_rect.color = Color(1.0, 1.0, 1.0, 0.0)
	_cinematic_flash_rect.visible = false
	add_child(_cinematic_flash_rect)


func trigger_cinematic_flash(col: Color, peak_alpha: float = 0.28, duration: float = 0.45) -> void:
	_cinematic_flash_col = col
	_cinematic_flash_peak = clampf(peak_alpha, 0.0, 0.38)
	_cinematic_flash_dur = maxf(0.08, duration)
	_cinematic_flash_timer = _cinematic_flash_dur


func _build_crafting_and_inventory_drawer() -> void:
	craft_drawer = _make_pixel_panel(_sb_panel_slate)
	craft_drawer.position = Vector2(16, 194)
	craft_drawer.size = Vector2(1176, 682)
	craft_drawer.visible = false
	add_child(craft_drawer)

	var root_v := VBoxContainer.new()
	root_v.add_theme_constant_override("separation", 8)
	craft_drawer.add_child(root_v)

	# ------------------------------------------------------------------
	# HEADER BAR: Workshop Title + Live Nearby Station Pills + Close [X]
	# ------------------------------------------------------------------
	var header_h := HBoxContainer.new()
	header_h.custom_minimum_size = Vector2(1152, 28)
	header_h.add_theme_constant_override("separation", 10)
	header_h.alignment = BoxContainer.ALIGNMENT_CENTER
	root_v.add_child(header_h)

	var ws_title := Label.new()
	ws_title.text = "⚔ XƯỞNG TRANG BỊ, KHO ĐỒ & CHẾ TẠO TRỰC QUAN"
	ws_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_label(ws_title, 14, Color("#ffe38a"), true, 3)
	header_h.add_child(ws_title)

	_ws_station_pills = HBoxContainer.new()
	_ws_station_pills.add_theme_constant_override("separation", 6)
	header_h.add_child(_ws_station_pills)

	var btn_close := Button.new()
	btn_close.text = "✕"
	btn_close.custom_minimum_size = Vector2(30, 26)
	_style_pixel_button(btn_close, 12, false)
	btn_close.pressed.connect(func() -> void: toggle_crafting(0))
	header_h.add_child(btn_close)

	# ------------------------------------------------------------------
	# 3-COLUMN BODY (312 + 12 + 408 + 12 + 408 = 1152px x 628px)
	# ------------------------------------------------------------------
	var body_h := HBoxContainer.new()
	body_h.size_flags_vertical = Control.SIZE_EXPAND_FILL
	body_h.add_theme_constant_override("separation", 12)
	root_v.add_child(body_h)

	# ==================================================================
	# COLUMN 1 (312px): 2D3D HERO PREVIEW + 7 EQUIPMENT SLOTS + STATS
	# ==================================================================
	var col1 := VBoxContainer.new()
	col1.custom_minimum_size = Vector2(312, 626)
	col1.add_theme_constant_override("separation", 7)
	body_h.add_child(col1)

	var c1_head := Label.new()
	c1_head.text = "NHÂN VẬT & 10 Ô TRANG BỊ (3 GIÁP · 6 PK · SKIN)"
	_style_label(c1_head, 11, Color("#7ceeff"), true, 3)
	col1.add_child(c1_head)

	var eq_box: PanelContainer = _make_pixel_panel(_sb_input_box)
	eq_box.custom_minimum_size = Vector2(312, 276)
	col1.add_child(eq_box)

	var eq_vbox := VBoxContainer.new()
	eq_vbox.add_theme_constant_override("separation", 5)
	eq_box.add_child(eq_vbox)

	var eq_split := HBoxContainer.new()
	eq_split.add_theme_constant_override("separation", 8)
	eq_vbox.add_child(eq_split)

	# Left half of eq_box: Live 2D3D Hero Portrait + Spin + Vanity Slot
	var hero_v := VBoxContainer.new()
	hero_v.custom_minimum_size = Vector2(124, 240)
	hero_v.alignment = BoxContainer.ALIGNMENT_BEGIN
	hero_v.add_theme_constant_override("separation", 4)
	eq_split.add_child(hero_v)

	var port_frame: PanelContainer = _make_pixel_panel(_sb_slot_normal)
	port_frame.custom_minimum_size = Vector2(120, 118)
	hero_v.add_child(port_frame)

	_hero_preview_rect = TextureRect.new()
	_hero_preview_rect.custom_minimum_size = Vector2(106, 106)
	_hero_preview_rect.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_hero_preview_rect.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_hero_preview_rect.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	port_frame.add_child(_hero_preview_rect)

	_hero_preview_name = Label.new()
	_hero_preview_name.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_hero_preview_name.clip_text = true
	_hero_preview_name.custom_minimum_size = Vector2(120, 16)
	_style_label(_hero_preview_name, 10, Color("#ffe394"), true, 2)
	hero_v.add_child(_hero_preview_name)

	var spin_h := HBoxContainer.new()
	spin_h.alignment = BoxContainer.ALIGNMENT_CENTER
	spin_h.add_theme_constant_override("separation", 3)
	hero_v.add_child(spin_h)

	var btn_rot_l := Button.new()
	btn_rot_l.text = "◄"
	btn_rot_l.custom_minimum_size = Vector2(24, 22)
	_style_pixel_button(btn_rot_l, 10, false)
	btn_rot_l.pressed.connect(func() -> void:
		_preview_dir = posmod(_preview_dir - 1, 8)
		_last_craft_hash = ""
	)
	spin_h.add_child(btn_rot_l)

	_hero_preview_dir_lbl = Label.new()
	_hero_preview_dir_lbl.text = "Góc 1/8"
	_hero_preview_dir_lbl.custom_minimum_size = Vector2(56, 20)
	_hero_preview_dir_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_hero_preview_dir_lbl.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_style_label(_hero_preview_dir_lbl, 10, Color("#cce4ff"), true, 2)
	spin_h.add_child(_hero_preview_dir_lbl)

	var btn_rot_r := Button.new()
	btn_rot_r.text = "►"
	btn_rot_r.custom_minimum_size = Vector2(24, 22)
	_style_pixel_button(btn_rot_r, 10, false)
	btn_rot_r.pressed.connect(func() -> void:
		_preview_dir = posmod(_preview_dir + 1, 8)
		_last_craft_hash = ""
	)
	spin_h.add_child(btn_rot_r)

	var van_center := HBoxContainer.new()
	van_center.alignment = BoxContainer.ALIGNMENT_CENTER
	van_center.add_theme_constant_override("separation", 5)
	hero_v.add_child(van_center)
	van_center.add_child(_create_equip_socket("vanity", "SKIN", 52))
	var van_hint := Label.new()
	van_hint.text = "Ngoại\nHình"
	_style_label(van_hint, 9, Color("#b6c6e8"), false, 2)
	van_center.add_child(van_hint)

	# Right half of eq_box: 3 Armor Sockets + 6 Accessory Sockets (2x3 Grid!)
	var sockets_grid := HBoxContainer.new()
	sockets_grid.add_theme_constant_override("separation", 6)
	eq_split.add_child(sockets_grid)

	var arm_col := VBoxContainer.new()
	arm_col.add_theme_constant_override("separation", 5)
	sockets_grid.add_child(arm_col)
	var arm_hdr := Label.new()
	arm_hdr.text = "GIÁP"
	arm_hdr.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_style_label(arm_hdr, 10, Color("#ffd875"), true, 2)
	arm_col.add_child(arm_hdr)
	arm_col.add_child(_create_equip_socket("head", "MŨ", 54))
	arm_col.add_child(_create_equip_socket("body", "ÁO", 54))
	arm_col.add_child(_create_equip_socket("legs", "QUẦN", 54))

	var acc_col := VBoxContainer.new()
	acc_col.add_theme_constant_override("separation", 5)
	sockets_grid.add_child(acc_col)
	var acc_hdr := Label.new()
	acc_hdr.text = "PHỤ KIỆN (6)"
	acc_hdr.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_style_label(acc_hdr, 10, Color("#7ef7d4"), true, 2)
	acc_col.add_child(acc_hdr)
	var acc_grid := GridContainer.new()
	acc_grid.columns = 2
	acc_grid.add_theme_constant_override("h_separation", 4)
	acc_grid.add_theme_constant_override("v_separation", 5)
	acc_col.add_child(acc_grid)
	for ai in range(6):
		acc_grid.add_child(_create_equip_socket("acc_" + str(ai), "PK" + str(ai + 1), 54))

	var eq_tip := Label.new()
	eq_tip.text = "Bấm vào ô đang mặc để tháo trang bị về túi"
	eq_tip.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_style_label(eq_tip, 10, Color("#98a8cc"), false, 2)
	eq_vbox.add_child(eq_tip)

	# Live Character Stats Panel
	var stats_box: PanelContainer = _make_pixel_panel(_sb_input_box)
	stats_box.custom_minimum_size = Vector2(312, 184)
	col1.add_child(stats_box)

	var st_v := VBoxContainer.new()
	st_v.add_theme_constant_override("separation", 4)
	stats_box.add_child(st_v)

	var st_title := Label.new()
	st_title.text = "CHỈ SỐ CHIẾN ĐẤU TRỰC TIẾP"
	_style_label(st_title, 11, Color("#ffd97d"), true, 2)
	st_v.add_child(st_title)

	_ws_stats_label = Label.new()
	_ws_stats_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_label(_ws_stats_label, 11, Color("#e8f2ff"), true, 2)
	st_v.add_child(_ws_stats_label)

	_ws_perks_label = Label.new()
	_ws_perks_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_label(_ws_perks_label, 10, Color("#8cf5e8"), false, 2)
	st_v.add_child(_ws_perks_label)

	# Set Bonus Card
	_ws_set_bonus_panel = _make_pixel_panel(_sb_input_box)
	_ws_set_bonus_panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	col1.add_child(_ws_set_bonus_panel)

	var sb_v := VBoxContainer.new()
	sb_v.add_theme_constant_override("separation", 4)
	_ws_set_bonus_panel.add_child(sb_v)

	_ws_set_bonus_title = Label.new()
	_style_label(_ws_set_bonus_title, 11, Color("#ffe38a"), true, 2)
	sb_v.add_child(_ws_set_bonus_title)

	_ws_set_bonus_desc = Label.new()
	_ws_set_bonus_desc.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_label(_ws_set_bonus_desc, 10, Color("#d4e4ff"), false, 2)
	sb_v.add_child(_ws_set_bonus_desc)

	# ==================================================================
	# COLUMN 2 (408px): MINI HOTBAR + 30-SLOT BAG GRID + INSPECTOR
	# ==================================================================
	var col2 := VBoxContainer.new()
	col2.custom_minimum_size = Vector2(408, 626)
	col2.add_theme_constant_override("separation", 6)
	body_h.add_child(col2)

	var hb_hdr := HBoxContainer.new()
	hb_hdr.add_theme_constant_override("separation", 6)
	col2.add_child(hb_hdr)

	var hb_title := Label.new()
	hb_title.text = "THANH PHÍM TẮT (1–9)"
	hb_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_label(hb_title, 12, Color("#ffd875"), true, 3)
	hb_hdr.add_child(hb_title)

	var btn_sort := Button.new()
	btn_sort.text = "⇅ SẮP XẾP TÚI"
	btn_sort.custom_minimum_size = Vector2(114, 24)
	_style_pixel_button(btn_sort, 10, false)
	btn_sort.pressed.connect(func() -> void: sort_bag_requested.emit())
	hb_hdr.add_child(btn_sort)

	_ws_hotbar_row = HBoxContainer.new()
	_ws_hotbar_row.add_theme_constant_override("separation", 4)
	col2.add_child(_ws_hotbar_row)

	var bag_hdr := Label.new()
	bag_hdr.text = "TÚI ĐỒ CUỘN MỞ RỘNG (LMB: Xem · RMB: Mặc/Gắn nhanh)"
	_style_label(bag_hdr, 11, Color("#7ceeff"), true, 3)
	col2.add_child(bag_hdr)

	var bag_scroll := ScrollContainer.new()
	bag_scroll.custom_minimum_size = Vector2(408, 294)
	bag_scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	col2.add_child(bag_scroll)

	_bag_grid = GridContainer.new()
	_bag_grid.columns = 6
	_bag_grid.add_theme_constant_override("h_separation", 5)
	_bag_grid.add_theme_constant_override("v_separation", 5)
	bag_scroll.add_child(_bag_grid)

	# Selected Item Inspector Card
	var sel_card: PanelContainer = _make_pixel_panel(_sb_input_box)
	sel_card.size_flags_vertical = Control.SIZE_EXPAND_FILL
	col2.add_child(sel_card)

	var sc_v := VBoxContainer.new()
	sc_v.add_theme_constant_override("separation", 6)
	sel_card.add_child(sc_v)

	var sc_top := HBoxContainer.new()
	sc_top.add_theme_constant_override("separation", 10)
	sc_v.add_child(sc_top)

	var sc_ico_p: PanelContainer = _make_pixel_panel(_sb_slot_normal)
	sc_ico_p.custom_minimum_size = Vector2(54, 54)
	sc_top.add_child(sc_ico_p)

	_bag_sel_icon = TextureRect.new()
	_bag_sel_icon.custom_minimum_size = Vector2(42, 42)
	_bag_sel_icon.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_bag_sel_icon.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_bag_sel_icon.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sc_ico_p.add_child(_bag_sel_icon)

	var sc_txt := VBoxContainer.new()
	sc_txt.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	sc_txt.add_theme_constant_override("separation", 2)
	sc_top.add_child(sc_txt)

	_bag_sel_name = Label.new()
	_bag_sel_name.text = "Chọn vật phẩm trong Túi Đồ hoặc Hotbar"
	_style_label(_bag_sel_name, 12, Color("#ffe38a"), true, 2)
	sc_txt.add_child(_bag_sel_name)

	_bag_sel_stats = Label.new()
	_bag_sel_stats.text = "Chuột trái để xem thông số · Chuột phải để mặc hoặc gắn nhanh"
	_style_label(_bag_sel_stats, 10, Color("#8cf5e8"), true, 2)
	sc_txt.add_child(_bag_sel_stats)

	_bag_sel_desc = Label.new()
	_bag_sel_desc.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_bag_sel_desc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_style_label(_bag_sel_desc, 11, Color("#d4e2fa"), false, 2)
	sc_v.add_child(_bag_sel_desc)

	_bag_sel_actions = HBoxContainer.new()
	_bag_sel_actions.add_theme_constant_override("separation", 6)
	sc_v.add_child(_bag_sel_actions)

	# ==================================================================
	# COLUMN 3 (408px): FILTERED RECIPE ICON GRID + GRAPHICAL INSPECTOR
	# ==================================================================
	var col3 := VBoxContainer.new()
	col3.custom_minimum_size = Vector2(408, 626)
	col3.add_theme_constant_override("separation", 6)
	body_h.add_child(col3)

	var c3_hdr_row := HBoxContainer.new()
	c3_hdr_row.add_theme_constant_override("separation", 6)
	col3.add_child(c3_hdr_row)

	_c3_head = Label.new()
	_c3_head.text = "XƯỞNG RÈN CÔNG THỨC (" + str(GameData.RECIPES.size()) + " MÓN)"
	_c3_head.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_label(_c3_head, 12, Color("#ffd875"), true, 3)
	c3_hdr_row.add_child(_c3_head)

	_craft_class_btn = Button.new()
	_craft_class_btn.text = "Hệ: Tất Cả"
	_craft_class_btn.custom_minimum_size = Vector2(138, 24)
	_style_pixel_button(_craft_class_btn, 10, false)
	_craft_class_btn.pressed.connect(func() -> void: _cycle_craft_class_filter())
	c3_hdr_row.add_child(_craft_class_btn)

	# Category Filter Row + Ready-Only Toggle
	var tab_h := HBoxContainer.new()
	tab_h.add_theme_constant_override("separation", 4)
	col3.add_child(tab_h)

	var cat_defs: Array[Array] = [
		["all", "Tất Cả", 58],
		["weapon", "Vũ Khí", 60],
		["gear", "Giáp/PK", 68],
		["utility", "Trạm/Bình", 78],
		["bar", "Thỏi", 46],
	]
	for cd in cat_defs:
		var cid: String = String(cd[0])
		var clbl: String = String(cd[1])
		var cw: int = int(cd[2])
		var fb := Button.new()
		fb.text = clbl
		fb.custom_minimum_size = Vector2(cw, 26)
		_style_pixel_button(fb, 10, cid == _craft_filter)
		fb.pressed.connect(func() -> void: set_craft_filter(cid))
		tab_h.add_child(fb)
		_craft_filter_btns[cid] = fb

	_craft_ready_btn = Button.new()
	_craft_ready_btn.text = "✓ Đủ"
	_craft_ready_btn.custom_minimum_size = Vector2(56, 26)
	_style_pixel_button(_craft_ready_btn, 10, false)
	_craft_ready_btn.pressed.connect(func() -> void:
		_craft_only_ready = not _craft_only_ready
		_style_pixel_button(_craft_ready_btn, 10, _craft_only_ready)
		_last_craft_hash = ""
	)
	tab_h.add_child(_craft_ready_btn)

	# Instant Vietnamese Search Bar + 48-Slot Pagination Bar (scales cleanly to 3,000+ recipes!)
	var sp_row := HBoxContainer.new()
	sp_row.add_theme_constant_override("separation", 4)
	col3.add_child(sp_row)

	_craft_search_box = LineEdit.new()
	_craft_search_box.placeholder_text = "🔍 Tìm tên / hệ / kỹ sư..."
	_craft_search_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_craft_search_box.custom_minimum_size = Vector2(0, 26)
	_craft_search_box.add_theme_stylebox_override("normal", _sb_input_box)
	_craft_search_box.add_theme_stylebox_override("focus", _sb_slot_selected)
	_craft_search_box.add_theme_font_override("font", _pixel_font)
	_craft_search_box.add_theme_font_size_override("font_size", 10)
	_craft_search_box.add_theme_color_override("font_color", Color("#eef6ff"))
	_craft_search_box.text_changed.connect(func(new_txt: String) -> void:
		_craft_search_query = new_txt.strip_edges().to_lower()
		_craft_page = 0
		_last_craft_hash = ""
	)
	sp_row.add_child(_craft_search_box)

	_craft_page_prev_btn = Button.new()
	_craft_page_prev_btn.text = "◀"
	_craft_page_prev_btn.custom_minimum_size = Vector2(28, 26)
	_style_pixel_button(_craft_page_prev_btn, 10, false)
	_craft_page_prev_btn.pressed.connect(func() -> void:
		if _craft_page > 0:
			_craft_page -= 1
			_last_craft_hash = ""
	)
	sp_row.add_child(_craft_page_prev_btn)

	_craft_page_lbl = Label.new()
	_craft_page_lbl.text = "1/1"
	_craft_page_lbl.custom_minimum_size = Vector2(46, 26)
	_craft_page_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_craft_page_lbl.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_style_label(_craft_page_lbl, 10, Color("#ffe38a"), true, 2)
	sp_row.add_child(_craft_page_lbl)

	_craft_page_next_btn = Button.new()
	_craft_page_next_btn.text = "▶"
	_craft_page_next_btn.custom_minimum_size = Vector2(28, 26)
	_style_pixel_button(_craft_page_next_btn, 10, false)
	_craft_page_next_btn.pressed.connect(func() -> void:
		_craft_page += 1
		_last_craft_hash = ""
	)
	sp_row.add_child(_craft_page_next_btn)

	# Scrollable 6-Column Visual Recipe Icon Grid
	var rec_scroll := ScrollContainer.new()
	rec_scroll.custom_minimum_size = Vector2(408, 222)
	rec_scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	col3.add_child(rec_scroll)

	_recipe_grid = GridContainer.new()
	_recipe_grid.columns = 6
	_recipe_grid.add_theme_constant_override("h_separation", 6)
	_recipe_grid.add_theme_constant_override("v_separation", 6)
	rec_scroll.add_child(_recipe_grid)

	# Graphical Recipe Inspector Card
	var rec_card: PanelContainer = _make_pixel_panel(_sb_input_box)
	rec_card.size_flags_vertical = Control.SIZE_EXPAND_FILL
	col3.add_child(rec_card)

	var rv := VBoxContainer.new()
	rv.add_theme_constant_override("separation", 6)
	rec_card.add_child(rv)

	var r_top := HBoxContainer.new()
	r_top.add_theme_constant_override("separation", 10)
	rv.add_child(r_top)

	_rec_icon_frame = _make_pixel_panel(_sb_slot_normal)
	_rec_icon_frame.custom_minimum_size = Vector2(58, 58)
	r_top.add_child(_rec_icon_frame)

	_rec_icon = TextureRect.new()
	_rec_icon.custom_minimum_size = Vector2(44, 44)
	_rec_icon.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_rec_icon.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_rec_icon.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_rec_icon_frame.add_child(_rec_icon)

	var r_info_v := VBoxContainer.new()
	r_info_v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	r_info_v.add_theme_constant_override("separation", 2)
	r_top.add_child(r_info_v)

	_rec_name = Label.new()
	_style_label(_rec_name, 13, Color("#ffe38a"), true, 2)
	r_info_v.add_child(_rec_name)

	_rec_station = Label.new()
	_style_label(_rec_station, 10, Color("#7ef7c4"), true, 2)
	r_info_v.add_child(_rec_station)

	_rec_stats = Label.new()
	_style_label(_rec_stats, 10, Color("#96e8ff"), true, 2)
	r_info_v.add_child(_rec_stats)

	_rec_desc = Label.new()
	_rec_desc.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_label(_rec_desc, 10, Color("#ced8f2"), false, 2)
	rv.add_child(_rec_desc)

	var ing_lbl := Label.new()
	ing_lbl.text = "NGUYÊN LIỆU CẦN THIẾT:"
	_style_label(ing_lbl, 10, Color("#ffd875"), true, 2)
	rv.add_child(ing_lbl)

	var ing_scroll := ScrollContainer.new()
	ing_scroll.custom_minimum_size = Vector2(384, 68)
	ing_scroll.vertical_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	ing_scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	rv.add_child(ing_scroll)

	_rec_ing_hbox = HBoxContainer.new()
	_rec_ing_hbox.add_theme_constant_override("separation", 5)
	_rec_ing_hbox.size_flags_vertical = Control.SIZE_EXPAND_FILL
	ing_scroll.add_child(_rec_ing_hbox)

	_rec_craft_btn = Button.new()
	_rec_craft_btn.text = "⚒ RÈN VẬT PHẨM"
	_rec_craft_btn.custom_minimum_size = Vector2(380, 34)
	_style_pixel_button(_rec_craft_btn, 12, true)
	_rec_craft_btn.pressed.connect(func() -> void:
		if _selected_recipe_idx >= 0 and _selected_recipe_idx < GameData.RECIPES.size():
			craft_requested.emit(_selected_recipe_idx)
	)
	rv.add_child(_rec_craft_btn)


func _create_equip_socket(slot_key: String, tag_text: String, box_sz: int) -> PanelContainer:
	var cell_p: PanelContainer = _make_pixel_panel(_sb_slot_normal)
	cell_p.custom_minimum_size = Vector2(box_sz, box_sz)

	var cwrap := Control.new()
	cwrap.custom_minimum_size = Vector2(box_sz - 8, box_sz - 8)
	cell_p.add_child(cwrap)

	var inner_sz: float = float(box_sz - 8)
	var wm := TextureRect.new()
	wm.position = Vector2((inner_sz - 28.0) * 0.5, (inner_sz - 28.0) * 0.5 + 2.0)
	wm.size = Vector2(28, 28)
	wm.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	wm.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	wm.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	wm.texture = _eq_watermarks.get(slot_key, null)
	cwrap.add_child(wm)

	var ico := TextureRect.new()
	ico.position = Vector2((inner_sz - 36.0) * 0.5, (inner_sz - 36.0) * 0.5 + 2.0)
	ico.size = Vector2(36, 36)
	ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	cwrap.add_child(ico)

	var tag_lbl := Label.new()
	tag_lbl.text = tag_text
	tag_lbl.position = Vector2(1, -2)
	_style_label(tag_lbl, 9, Color("#b6c4e6"), true, 2)
	cwrap.add_child(tag_lbl)

	var btn := Button.new()
	btn.flat = true
	btn.focus_mode = Control.FOCUS_NONE
	btn.position = Vector2.ZERO
	btn.size = Vector2(inner_sz, inner_sz)
	var cap_sk: String = slot_key
	btn.pressed.connect(func() -> void: unequip_requested.emit(cap_sk))
	cwrap.add_child(btn)

	_equip_slot_nodes[slot_key] = {"panel": cell_p, "wm": wm, "icon": ico, "tag": tag_lbl, "btn": btn}
	return cell_p


func set_craft_filter(cat_id: String) -> void:
	_craft_filter = cat_id
	_craft_page = 0
	for cid in _craft_filter_btns.keys():
		var fb: Button = _craft_filter_btns[cid]
		_style_pixel_button(fb, 10, String(cid) == _craft_filter)
	_last_craft_hash = ""


func _cycle_craft_class_filter() -> void:
	var order: Array[String] = ["all"]
	for cid in ClassRegistry.CLASS_ORDER:
		order.append(cid)
	var cur_i: int = order.find(_craft_class_filter)
	_craft_class_filter = order[(cur_i + 1) % order.size()]
	_craft_page = 0
	if _craft_class_btn != null:
		if _craft_class_filter == "all":
			_craft_class_btn.text = "Hệ: Tất Cả"
			_style_pixel_button(_craft_class_btn, 10, false)
		else:
			var ci: Dictionary = ClassRegistry.get_class_info(_craft_class_filter)
			_craft_class_btn.text = "Hệ: " + String(ci.get("short_name", _craft_class_filter))
			_style_pixel_button(_craft_class_btn, 10, true)
	_last_craft_hash = ""


func select_workshop_recipe(result_id: String) -> void:
	for idx in range(GameData.RECIPES.size()):
		var rec: Dictionary = GameData.RECIPES[idx]
		if String(rec["result"]) == result_id:
			_selected_recipe_idx = idx
			_last_craft_hash = ""
			return


func select_bag_item(item_id: String) -> void:
	_bag_sel_id = item_id
	_last_craft_hash = ""


func set_preview_dir(dir_idx: int) -> void:
	_preview_dir = posmod(dir_idx, 8)
	_last_craft_hash = ""


func _recipe_matches_filter(rec: Dictionary) -> bool:
	var res_id: String = String(rec["result"])
	if not GameData.ITEMS.has(res_id):
		return false
	var info: Dictionary = GameData.ITEMS[res_id]
	var k: String = String(info.get("kind", ""))

	if _craft_class_filter != "all":
		var ci: Dictionary = ClassRegistry.get_class_info(_craft_class_filter)
		var wc: String = String(info.get("weapon_class", "")).to_lower()
		var aset: String = String(info.get("armor_set", ""))
		var c_sets: Array = ci.get("armor_sets", [])
		var c_weaps: Array = ci.get("weapons", [])
		var c_emb: String = String(ci.get("emblem", ""))
		var match_cls: bool = (
			wc == _craft_class_filter
			or (aset != "" and c_sets.has(aset))
			or c_weaps.has(res_id)
			or res_id == c_emb
		)
		if not match_cls:
			return false

	if _craft_search_query != "":
		var hay: String = (
			res_id.to_lower() + " "
			+ String(info.get("name", "")).to_lower() + " "
			+ String(info.get("weapon_class", "")).to_lower() + " "
			+ String(info.get("desc", "")).to_lower()
		)
		if hay.find(_craft_search_query) == -1:
			return false

	if _craft_filter == "all":
		return true
	match _craft_filter:
		"weapon":
			return (
				k == "melee" or k == "melee_wave" or k == "melee_zenith"
				or k == "ranged" or k == "ranger" or k == "mage"
				or k == "summoner" or k == "summoner_bee" or k == "summoner_whip"
				or k == "rogue" or k == "paladin" or k == "bard"
				or k == "alchemist" or k == "reaper" or k == "chronomancer"
				or k.begins_with("engineer") or k == "pickaxe"
			)
		"gear":
			return k == "armor" or k == "accessory" or k.begins_with("skin_")
		"utility":
			return k == "structure" or k == "consumable" or k == "summon_boss"
		"bar":
			return k == "material"
	return true


func _format_item_stats_summary(info: Dictionary) -> String:
	var bits: Array[String] = []
	if info.has("weapon_class") and String(info["weapon_class"]) != "":
		var ci: Dictionary = ClassRegistry.get_class_info(String(info["weapon_class"]).to_lower())
		bits.append("[" + String(ci.get("short_name", String(info["weapon_class"]))) + "]")
	if info.has("damage"):
		bits.append("⚔ " + str(int(info["damage"])) + " DMG")
	if info.has("mine_dps"):
		bits.append("⛏ Đào " + str(int(info["mine_dps"])))
	if info.has("defense"):
		bits.append("🛡 +" + str(int(info["defense"])) + " DEF")
	if info.has("bonus_hp"):
		bits.append("♥ +" + str(int(info["bonus_hp"])) + " HP")
	if info.has("bonus_mana"):
		bits.append("✦ +" + str(int(info["bonus_mana"])) + " MP")
	if info.has("move_bonus"):
		bits.append("🏃 +" + str(int(round(float(info["move_bonus"]) * 100.0))) + "% SPD")
	if info.has("dmg_bonus"):
		bits.append("⚔ +" + str(int(round(float(info["dmg_bonus"]) * 100.0))) + "% DMG")
	if info.has("crit_bonus"):
		bits.append("💥 +" + str(int(round(float(info["crit_bonus"]) * 100.0))) + "% CRIT")
	if info.has("haste_bonus"):
		bits.append("⚡ +" + str(int(round(float(info["haste_bonus"]) * 100.0))) + "% Tốc đánh")
	if info.has("mana_discount"):
		bits.append("💧 -" + str(int(round(float(info["mana_discount"]) * 100.0))) + "% MP")
	if info.has("hp_regen"):
		bits.append("♥ +" + str(int(round(float(info["hp_regen"])))) + " HP/s")
	if info.has("mp_regen"):
		bits.append("✦ +" + str(int(round(float(info["mp_regen"])))) + " MP/s")
	if info.has("lifesteal"):
		bits.append("🩸 Hút +" + str(int(info["lifesteal"])) + " HP")
	if info.has("thorns_pct"):
		bits.append("🛡 Phản " + str(int(round(float(info["thorns_pct"]) * 100.0))) + "%")
	if info.has("potion_boost"):
		bits.append("🧪 Thuốc +" + str(int(round(float(info["potion_boost"]) * 100.0))) + "%")
	if info.has("summon_slots"):
		bits.append("✦ +" + str(int(info["summon_slots"])) + " Triệu hồi")
	if info.has("turret_slots"):
		bits.append("⚙ +" + str(int(info["turret_slots"])) + " Tháp pháo")
	if int(info.get("wing_tier", 0)) > 0:
		bits.append("🪽 Cánh 3D Tầng " + str(int(info["wing_tier"])))
	if int(info.get("double_jump", 0)) > 0 and int(info.get("wing_tier", 0)) <= 0:
		bits.append("☁ Nhảy Đôi")
	if info.has("dash_bash"):
		bits.append("🛡 Húc +" + str(int(info["dash_bash"])))
	if int(info.get("auto_mana", 0)) > 0:
		bits.append("✦ Tự uống MP")
	if info.has("mana_cost") and int(info["mana_cost"]) > 0:
		bits.append("✦ " + str(int(info["mana_cost"])) + " MP")
	if info.has("perm_hp"):
		bits.append("♥ Vĩnh viễn +" + str(int(info["perm_hp"])) + " Max HP")
	if info.has("perm_fruit_hp"):
		bits.append("🍏 Hardmode +" + str(int(info["perm_fruit_hp"])) + " Max HP")
	if info.has("buff_id"):
		bits.append("🧪 Buff 180s")
	if info.has("heal"):
		bits.append("♥ Hồi +" + str(int(info["heal"])) + " HP")
	if info.has("mana"):
		bits.append("✦ Hồi +" + str(int(info["mana"])) + " MP")
	if bits.is_empty():
		var k: String = String(info.get("kind", "material"))
		match k:
			"structure":
				return "Công trình / Trạm 3D"
			"summon_boss":
				return "Vật phẩm Triệu Hồi Boss"
			_:
				if k.begins_with("skin_"):
					return "Bùa Hóa Thân 8 Hướng"
				return "Nguyên liệu chế tạo"
	return " · ".join(bits)


func _build_in_game_chat() -> void:
	chat_box = InGameChatBox.new()
	add_child(chat_box)
	chat_box.setup()
	chat_box.chat_submitted.connect(func(msg_txt: String) -> void:
		chat_message_submitted.emit(msg_txt)
	)


func _build_mini_debug_bar() -> void:
	_mini_debug_panel = _make_pixel_panel(_sb_panel_midnight)
	_mini_debug_panel.anchor_left = 0.5
	_mini_debug_panel.anchor_right = 0.5
	_mini_debug_panel.anchor_top = 0.0
	_mini_debug_panel.anchor_bottom = 0.0
	_mini_debug_panel.offset_left = -290
	_mini_debug_panel.offset_right = 290
	_mini_debug_panel.offset_top = 66
	_mini_debug_panel.offset_bottom = 112
	_mini_debug_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_mini_debug_panel.visible = false
	add_child(_mini_debug_panel)

	_mini_debug_label = Label.new()
	_mini_debug_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_mini_debug_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_style_label(_mini_debug_label, 10, Color("#a8f0ff"), false, 2)
	_mini_debug_panel.add_child(_mini_debug_label)


func set_mini_debug_enabled(en: bool) -> void:
	mini_debug_enabled = en
	if _mini_debug_panel != null:
		var in_title: bool = is_game_menu_open() and game_menu_modal.in_title_screen
		_mini_debug_panel.visible = mini_debug_enabled and (not in_title)


func refresh_debug_telemetry(data: Dictionary) -> void:
	if not mini_debug_enabled or _mini_debug_label == null:
		return
	var fps_v: int = int(data.get("fps", 0))
	var ms_v: float = float(data.get("frame_ms", 0.0))
	var dc_v: int = int(data.get("draw_calls", 0))
	var vram_v: int = int(data.get("vram_mb", 0))
	var pos_v: Vector3 = data.get("pos", Vector3.ZERO)
	var cam_s: String = String(data.get("cam_mode", ""))
	var en_n: int = int(data.get("enemies", 0))
	var giz_s: String = "BẬT" if bool(data.get("gizmos", false)) else "TẮT"
	_mini_debug_label.text = (
		"[F3 DEBUG] %d FPS (%.1f ms) · DC:%d · VRAM:%d MB · Quái:%d · [F4] Hitbox:%s\n"
		+ "Pos:(%.1f, %.1f, %.1f) · Cam:%s · FOV:%.0f°"
	) % [fps_v, ms_v, dc_v, vram_v, en_n, giz_s, pos_v.x, pos_v.y, pos_v.z, cam_s, float(data.get("fov", 23.0))]


func set_hp_bar_theme(theme_name: String) -> void:
	if _hp_fills.has(theme_name):
		hp_bar_theme = theme_name
		_hp_bar.add_theme_stylebox_override("fill", _hp_fills[theme_name])


func add_player_chat(sender_name: String, body: String, name_color_hex: String = "#7ceeff", custom_age: float = 0.0) -> void:
	if chat_box != null:
		chat_box.add_player_chat(sender_name, body, name_color_hex, custom_age)


func add_emote_chat(sender_name: String, action_text: String, custom_age: float = 0.0) -> void:
	if chat_box != null:
		chat_box.add_emote(sender_name, action_text, custom_age)


func add_system_chat(text: String, color: Color = Color("#ffe082"), custom_age: float = 0.0) -> void:
	if chat_box != null:
		chat_box.add_system_message(text, color, custom_age)


func clear_chat() -> void:
	if chat_box != null:
		chat_box.clear_messages()


func open_chat(initial_text: String = "") -> void:
	if chat_box == null:
		return
	if _craft_open:
		toggle_crafting(0)
	if is_campaign_hub_open():
		close_campaign_hub()
	chat_box.open_chat(initial_text)


func close_chat() -> void:
	if chat_box != null:
		chat_box.close_chat()


func toggle_chat(open_force: int = -1, initial_text: String = "") -> void:
	if chat_box == null:
		return
	if open_force == 0:
		close_chat()
	elif open_force == 1:
		open_chat(initial_text)
	else:
		if chat_box.is_chat_open():
			close_chat()
		else:
			open_chat(initial_text)


func is_chat_open() -> bool:
	return chat_box != null and chat_box.is_chat_open()


func set_chat_input_preview(text: String) -> void:
	if chat_box != null:
		chat_box.set_qa_preview_text(text)


func toggle_crafting(open_force: int = -1) -> void:
	if open_force == 0:
		_craft_open = false
	elif open_force == 1:
		_craft_open = true
	else:
		_craft_open = not _craft_open

	if _craft_open and is_chat_open():
		toggle_chat(0)
	if _craft_open and is_banner_editor_open():
		close_banner_editor()
	if _craft_open and is_multiplayer_open():
		close_multiplayer_modal()
	if _craft_open and is_campaign_hub_open():
		close_campaign_hub()

	craft_drawer.visible = _craft_open
	var in_title: bool = is_game_menu_open() and game_menu_modal.in_title_screen
	if _top_left_vbox != null:
		_top_left_vbox.visible = not in_title
	if _top_right_vbox != null:
		_top_right_vbox.visible = not in_title
	if chat_box != null:
		chat_box.visible = not in_title
	if _mini_debug_panel != null:
		_mini_debug_panel.visible = mini_debug_enabled and (not in_title)

	if _fp_bottom_dock != null:
		_fp_bottom_dock.visible = _is_fp_layout and (not _craft_open) and (not is_banner_editor_open()) and (not is_multiplayer_open()) and (not is_game_menu_open()) and (not is_campaign_hub_open())
	_last_craft_hash = ""


func is_crafting_open() -> bool:
	return _craft_open


func get_selected_workshop_item() -> Dictionary:
	return {
		"item_id": _bag_sel_id,
		"prefer_bag": not _bag_sel_from_hotbar,
	}


func _build_banner_editor_modal() -> void:
	banner_modal = BannerEditorModal.new()
	add_child(banner_modal)
	banner_modal.setup(_sb_panel_slate, _sb_panel_midnight, _sb_btn_normal, _sb_btn_hover, _sb_btn_ai)
	banner_modal.closed.connect(func() -> void:
		if _fp_bottom_dock != null:
			_fp_bottom_dock.visible = _is_fp_layout and (not _craft_open)
	)


func is_banner_editor_open() -> bool:
	return banner_modal != null and banner_modal.visible


func open_banner_editor(banner: BannerFrame3D, status_msg: String = "") -> void:
	if banner == null or not is_instance_valid(banner):
		return
	if _craft_open:
		toggle_crafting(0)
	if is_chat_open():
		toggle_chat(0)
	if is_campaign_hub_open():
		close_campaign_hub()
	if banner_modal != null:
		banner_modal.open_for_banner(banner, status_msg)
	if _fp_bottom_dock != null:
		_fp_bottom_dock.visible = false


func close_banner_editor() -> void:
	if banner_modal != null and banner_modal.visible:
		banner_modal.close_modal()


func _build_multiplayer_modal() -> void:
	multiplayer_modal = MultiplayerModal.new()
	add_child(multiplayer_modal)
	multiplayer_modal.setup(_sb_panel_slate, _sb_panel_midnight, _sb_btn_normal, _sb_btn_hover, _sb_btn_ai, _sb_input_box)
	multiplayer_modal.closed.connect(func() -> void:
		if _fp_bottom_dock != null:
			_fp_bottom_dock.visible = _is_fp_layout and (not _craft_open) and (not is_banner_editor_open())
	)


func is_multiplayer_open() -> bool:
	return multiplayer_modal != null and multiplayer_modal.visible


func open_multiplayer_modal(session: MultiplayerSession) -> void:
	if _craft_open:
		toggle_crafting(0)
	if is_chat_open():
		toggle_chat(0)
	if is_banner_editor_open():
		close_banner_editor()
	if is_campaign_hub_open():
		close_campaign_hub()
	if multiplayer_modal != null:
		multiplayer_modal.open_modal(session)
	if _fp_bottom_dock != null:
		_fp_bottom_dock.visible = false


func close_multiplayer_modal() -> void:
	if multiplayer_modal != null and multiplayer_modal.visible:
		multiplayer_modal.close_modal()


func _build_game_menu_modal() -> void:
	game_menu_modal = GameMenuModal.new()
	add_child(game_menu_modal)
	game_menu_modal.setup(_sb_panel_slate, _sb_panel_midnight, _sb_btn_normal, _sb_btn_hover, _sb_btn_disabled, _sb_btn_ai, _sb_input_box)
	game_menu_modal.closed.connect(func() -> void:
		if _top_left_vbox != null:
			_top_left_vbox.visible = true
		if _top_right_vbox != null:
			_top_right_vbox.visible = true
		if chat_box != null:
			chat_box.visible = true
		if _mini_debug_panel != null:
			_mini_debug_panel.visible = mini_debug_enabled
		if _fp_bottom_dock != null:
			_fp_bottom_dock.visible = _is_fp_layout and (not _craft_open) and (not is_banner_editor_open()) and (not is_multiplayer_open())
	)


func is_game_menu_open() -> bool:
	return game_menu_modal != null and game_menu_modal.visible


func open_game_menu(
	p_title_mode: bool,
	tab_idx: int,
	settings: GameSettings,
	save_mgr: SaveManager,
	player: Player2D3D,
	bosses_slain: int,
	placed_count: int,
	playtime_sec: float
) -> void:
	if _craft_open:
		toggle_crafting(0)
	if is_chat_open():
		toggle_chat(0)
	if is_banner_editor_open():
		close_banner_editor()
	if is_multiplayer_open():
		close_multiplayer_modal()
	if is_campaign_hub_open():
		close_campaign_hub()
	if game_menu_modal != null:
		game_menu_modal.open_menu(p_title_mode, tab_idx, settings, save_mgr, player, bosses_slain, placed_count, playtime_sec)
	if p_title_mode:
		if _top_left_vbox != null:
			_top_left_vbox.visible = false
		if _top_right_vbox != null:
			_top_right_vbox.visible = false
		if chat_box != null:
			chat_box.visible = false
		if _mini_debug_panel != null:
			_mini_debug_panel.visible = false
		if _boss_panel != null:
			_boss_panel.visible = false
		if _cc_panel != null:
			_cc_panel.visible = false
		if _party_panel != null:
			_party_panel.visible = false
	if _fp_bottom_dock != null:
		_fp_bottom_dock.visible = false


func close_game_menu() -> void:
	if game_menu_modal != null and game_menu_modal.visible:
		game_menu_modal.close_menu()


func _build_campaign_hub_modal() -> void:
	campaign_hub_modal = CampaignHubModal.new()
	add_child(campaign_hub_modal)
	campaign_hub_modal.setup(
		_sb_panel_slate,
		_sb_panel_midnight,
		_sb_btn_normal,
		_sb_btn_hover,
		_sb_btn_disabled,
		_sb_btn_ai,
		_sb_input_box,
		_sb_slot_normal,
		_sb_slot_selected
	)
	campaign_hub_modal.closed.connect(func() -> void:
		if _fp_bottom_dock != null:
			_fp_bottom_dock.visible = _is_fp_layout and (not _craft_open) and (not is_banner_editor_open()) and (not is_multiplayer_open()) and (not is_game_menu_open())
	)


func is_campaign_hub_open() -> bool:
	return campaign_hub_modal != null and campaign_hub_modal.is_open()


func open_campaign_hub(tab_idx: int, player: Player2D3D, bosses_slain: int, npc_focus_id: String = "") -> void:
	if _craft_open:
		toggle_crafting(0)
	if is_chat_open():
		toggle_chat(0)
	if is_banner_editor_open():
		close_banner_editor()
	if is_multiplayer_open():
		close_multiplayer_modal()
	if is_game_menu_open():
		close_game_menu()
	if campaign_hub_modal != null:
		campaign_hub_modal.open_hub(tab_idx, player, bosses_slain, npc_focus_id)
	if _fp_bottom_dock != null:
		_fp_bottom_dock.visible = false


func close_campaign_hub() -> void:
	if campaign_hub_modal != null and campaign_hub_modal.is_open():
		campaign_hub_modal.close_hub()


func refresh_party_hud(player: Player2D3D, session: MultiplayerSession, local_respawn: float, turnaround_mode: bool) -> void:
	if _party_panel == null or _party_vbox == null:
		return
	var in_title: bool = is_game_menu_open() and game_menu_modal.in_title_screen
	if session == null or session.get_total_party_count() <= 1 or turnaround_mode or _craft_open or in_title:
		_party_panel.visible = false
		return
	_party_panel.visible = true
	var n: int = session.get_total_party_count()
	var peers_arr: Array[PeerPlayer2D3D] = session.get_all_peers()
	var h_parts: Array[String] = [str(n), str(player.hp), str(player.max_hp), str(int(ceil(local_respawn)))]
	for pp in peers_arr:
		h_parts.append(str(pp.slot_number) + ":" + str(pp.hp) + "/" + str(pp.max_hp) + ":" + str(int(ceil(pp.respawn_timer))))
	var sig: String = "|".join(h_parts)
	if sig == _last_party_hash:
		return
	_last_party_hash = sig

	for ch in _party_vbox.get_children():
		ch.queue_free()

	var hdr_l := Label.new()
	hdr_l.text = "TỔ ĐỘI CO-OP (" + str(n) + "P · BOSS ×" + String.num(BossBase.calc_hp_mult(n), 2) + " HP)"
	_style_label(hdr_l, 10, Color("#7ef2ff"), true, 2)
	_party_vbox.add_child(hdr_l)

	# Row for P1 (Local Player)
	_add_party_member_row("[P1] " + session.local_player_name, player.hp, player.max_hp, local_respawn, Color("#8cf7a8"))
	# Rows for P2..PN
	for pp in peers_arr:
		_add_party_member_row("[P" + str(pp.slot_number) + "] " + pp.display_name, pp.hp, pp.max_hp, pp.respawn_timer, pp.party_color)


func _add_party_member_row(label_name: String, cur_hp: int, m_hp: int, resp_t: float, col: Color) -> void:
	var hb := HBoxContainer.new()
	hb.add_theme_constant_override("separation", 6)
	_party_vbox.add_child(hb)

	var dot := ColorRect.new()
	dot.custom_minimum_size = Vector2(8, 8)
	dot.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	dot.color = Color("#ff5a6e") if resp_t > 0.0 else col
	hb.add_child(dot)

	var nl := Label.new()
	nl.text = label_name
	nl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_label(nl, 10, Color("#ff98a4") if resp_t > 0.0 else Color("#edf5ff"), true, 2)
	hb.add_child(nl)

	var hl := Label.new()
	if resp_t > 0.0:
		hl.text = "Hồi sinh " + String.num(resp_t, 1) + "s"
		_style_label(hl, 10, Color("#ff8a96"), true, 2)
	else:
		hl.text = str(cur_hp) + "/" + str(m_hp) + " HP"
		_style_label(hl, 10, Color("#a8ffd0") if float(cur_hp) / float(maxi(1, m_hp)) > 0.45 else Color("#ffd26a"), true, 2)
	hb.add_child(hl)


func _build_pixel_crosshair() -> void:
	_crosshair_root = Control.new()
	_crosshair_root.anchor_left = 0.5
	_crosshair_root.anchor_right = 0.5
	_crosshair_root.anchor_top = 0.5
	_crosshair_root.anchor_bottom = 0.5
	_crosshair_root.offset_left = -16
	_crosshair_root.offset_right = 16
	_crosshair_root.offset_top = -16
	_crosshair_root.offset_bottom = 16
	_crosshair_root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_crosshair_root.visible = false
	add_child(_crosshair_root)

	var ink := Color(0.05, 0.04, 0.10, 0.92)
	var pip := Color("#78f2ff")
	var core := Color("#ffe680")
	# Crisp 4-arm pixel diamond reticle with 1px dark backing
	var bars: Array[Array] = [
		[Vector2(14, 14), Vector2(4, 4), ink],
		[Vector2(15, 15), Vector2(2, 2), core],
		[Vector2(4, 14), Vector2(8, 4), ink],
		[Vector2(5, 15), Vector2(6, 2), pip],
		[Vector2(20, 14), Vector2(8, 4), ink],
		[Vector2(21, 15), Vector2(6, 2), pip],
		[Vector2(14, 4), Vector2(4, 8), ink],
		[Vector2(15, 5), Vector2(2, 6), pip],
		[Vector2(14, 20), Vector2(4, 8), ink],
		[Vector2(15, 21), Vector2(2, 6), pip],
	]
	for b in bars:
		var r := ColorRect.new()
		r.position = b[0]
		r.size = b[1]
		r.color = b[2]
		r.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_crosshair_root.add_child(r)


func set_camera_hud_state(cam_label: String, show_crosshair: bool, is_first_person: bool = false) -> void:
	_cam_mode_label = cam_label
	if _crosshair_root != null:
		_crosshair_root.visible = show_crosshair
	if is_first_person != _is_fp_layout:
		_is_fp_layout = is_first_person
		if _hotbar_hbox != null and _top_left_vbox != null and _fp_hotbar_frame != null:
			var cur_p: Node = _hotbar_hbox.get_parent()
			if _is_fp_layout:
				if cur_p != _fp_hotbar_frame:
					if cur_p != null:
						cur_p.remove_child(_hotbar_hbox)
					_fp_hotbar_frame.add_child(_hotbar_hbox)
				_hotbar_hbox.alignment = BoxContainer.ALIGNMENT_CENTER
			else:
				if cur_p != _top_left_vbox:
					if cur_p != null:
						cur_p.remove_child(_hotbar_hbox)
					_top_left_vbox.add_child(_hotbar_hbox)
					_top_left_vbox.move_child(_hotbar_hbox, 0)
				_hotbar_hbox.alignment = BoxContainer.ALIGNMENT_BEGIN
		if _top_left_item_row != null:
			_top_left_item_row.visible = not _is_fp_layout
		if _bar_panel != null:
			_bar_panel.reset_size()
		if _top_left_vbox != null:
			_top_left_vbox.reset_size()
		if _boss_panel != null:
			_update_boss_panel_bounds()
	var in_title: bool = is_game_menu_open() and game_menu_modal.in_title_screen
	if _top_left_vbox != null:
		_top_left_vbox.visible = not in_title
	if _top_right_vbox != null:
		_top_right_vbox.visible = not in_title
	if chat_box != null:
		chat_box.visible = not in_title
	if _mini_debug_panel != null:
		_mini_debug_panel.visible = mini_debug_enabled and (not in_title)

	if _fp_bottom_dock != null:
		_fp_bottom_dock.visible = _is_fp_layout and (not _craft_open) and (not is_banner_editor_open()) and (not is_multiplayer_open()) and (not is_game_menu_open())


func toggle_controls_help() -> void:
	_user_hide_controls = not _user_hide_controls
	_controls_panel.visible = not _user_hide_controls


func show_toast(msg: String, duration: float = 3.2) -> void:
	_toast_label.text = msg
	_toast_panel.visible = true
	_toast_timer = duration


func refresh(player: Player2D3D, world_map: World3DMap, sky: SkyAndBackdrop, boss: BossBase, bosses_slain: int, turnaround_mode: bool, delta: float, bgm_label: String = "") -> void:
	if _toast_timer > 0.0:
		_toast_timer -= delta
		if _toast_timer <= 0.0:
			_toast_panel.visible = false

	for i in range(9):
		var slot: Dictionary = player.hotbar[i]
		var id_s: String = String(slot["id"])
		var cnt: int = int(slot["count"])
		var selected: bool = (i == player.selected_slot)
		_slot_panels[i].add_theme_stylebox_override("panel", _sb_slot_selected if selected else _sb_slot_normal)

		if id_s != "" and GameData.ITEMS.has(id_s):
			var info: Dictionary = GameData.ITEMS[id_s]
			_slot_icons[i].texture = AssetLoader.load_png(String(info["icon"]))
			_slot_counts[i].text = str(cnt) if cnt > 1 else ""
		else:
			_slot_icons[i].texture = null
			_slot_counts[i].text = ""

	var sel_id: String = player.get_selected_item_id()
	if sel_id != "" and GameData.ITEMS.has(sel_id):
		var sinfo: Dictionary = GameData.ITEMS[sel_id]
		_selected_title.text = String(sinfo["name"])
		_selected_desc.text = "— " + String(sinfo.get("desc", ""))
		if _fp_item_title_lbl != null:
			_fp_item_title_lbl.text = String(sinfo["name"])
	else:
		_selected_title.text = "Tay Không"
		_selected_desc.text = "— Chọn ô [1-9] hoặc nhấn [ENTER] để mở chat!"
		if _fp_item_title_lbl != null:
			_fp_item_title_lbl.text = "Tay Không"
	var in_title: bool = is_game_menu_open() and game_menu_modal.in_title_screen
	if _top_left_vbox != null:
		_top_left_vbox.visible = not in_title
	if _top_right_vbox != null:
		_top_right_vbox.visible = not in_title
	if chat_box != null:
		chat_box.visible = not in_title
	if _mini_debug_panel != null:
		_mini_debug_panel.visible = mini_debug_enabled and (not in_title)

	if _fp_bottom_dock != null:
		_fp_bottom_dock.visible = _is_fp_layout and (not _craft_open) and (not is_banner_editor_open()) and (not is_multiplayer_open()) and (not is_game_menu_open())

	_hp_bar.max_value = float(player.max_hp)
	_hp_bar.value = float(player.hp)
	_hp_value_overlay.text = ("★ BẤT TỬ (" + str(player.hp) + " HP)") if player.god_mode else (str(player.hp) + " / " + str(player.max_hp) + " HP")

	_mana_bar.max_value = float(player.max_mana)
	_mana_bar.value = player.mana
	_mana_value_overlay.text = ("★ VÔ HẠN (" + str(player.max_mana) + " MP)") if player.god_mode else (str(player.get_mana_int()) + " / " + str(player.max_mana) + " MP")
	var mp_warn: bool = player.mana_warn_flash > 0.15
	if mp_warn != _last_mana_warn:
		_last_mana_warn = mp_warn
		_mana_bar.add_theme_stylebox_override("background", _sb_mana_warn_frame if mp_warn else _sb_mana_frame)
		_mana_value_overlay.add_theme_color_override("font_color", Color("#ff9eb0") if mp_warn else Color("#e8f8ff"))

	var active_cls: String = ClassRegistry.detect_active_class(sel_id, player.active_armor_set)
	var cls_info: Dictionary = ClassRegistry.get_class_info(active_cls)
	var cls_short: String = String(cls_info.get("short_name", "Cận Chiến"))
	var regen_r: float = player.get_current_mana_regen_rate()
	var regen_s: String = ("+" + str(int(round(regen_r))) + " MP/s") if (regen_r > 0.1) else "HỒI MP..."
	var arm_s: String = "Lv." + str(player.soul_level) + " " + cls_short + " · 🪙" + str(player.gold_coins)
	arm_s += " · " + (("★" + str(player.defense)) if player.active_armor_set != "" else str(player.defense)) + " DEF · " + regen_s
	if active_cls == "rogue" and player.rogue_stealth >= 0.98:
		arm_s += " · ★ÁM SÁT!"
	elif active_cls == "reaper" and player.reaper_souls > 0:
		arm_s += " · 💀" + str(player.reaper_souls) + "/5"
	elif player.bard_melody_timer > 0.1:
		arm_s += " · ♪" + str(int(ceil(player.bard_melody_timer))) + "s"
	elif player.equip_wing_tier > 0:
		arm_s += " · 🪽" + str(snappedf(player.wing_flight_left, 0.1)) + "s"
	_hp_stat_label.text = arm_s

	var near_wb: bool = world_map.has_station_nearby(player.pos3, GameData.Station.WORKBENCH)
	var near_fn: bool = world_map.has_station_nearby(player.pos3, GameData.Station.FURNACE)
	var near_al: bool = world_map.has_station_nearby(player.pos3, GameData.Station.ALTAR)
	var st_parts: Array[String] = []
	if near_wb:
		st_parts.append("[✓ Bàn Chế Tạo 3D]")
	if near_fn:
		st_parts.append("[✓ Lò Nung Đá 3D]")
	if near_al:
		st_parts.append("[✓ Tế Đàn Cổ — RMB/B Boss]")
	if not st_parts.is_empty():
		_station_label.text = "Trạm gần bạn: " + "  ".join(st_parts)
	elif _is_fp_layout:
		_station_label.text = "Góc Thứ Nhất · [1-9] Đồ · [V] Góc · [C] Kho · [P] Skin"
	else:
		_station_label.text = "Sandbox Phát Triển Tính Năng & Items | [ENTER] Chat | [C] Kho Đồ | [P] Nhân Vật"

	var mode_tag: String = "BÀN XOAY 8 HƯỚNG (2D3D)" if turnaround_mode else world_map.get_biome_name(player.pos3)
	var bgm_line: String = ("\n♪ Nhạc [N]: " + bgm_label) if bgm_label != "" else ""
	_biome_label.text = (
		"Khu vực 3D: " + mode_tag + "\n"
		+ "Tọa độ: (" + str(int(round(player.pos3.x))) + ", " + str(int(round(player.pos3.z))) + ") | " + sky.get_time_label() + "\n"
		+ "Góc nhìn [V]: " + _cam_mode_label + "  |  Boss hạ: " + str(bosses_slain)
		+ bgm_line
	)

	if _controls_panel != null:
		_controls_panel.visible = not _user_hide_controls

	if boss != null and is_instance_valid(boss) and (boss.hp > 0 or boss.is_defeated) and not turnaround_mode and not in_title:
		_boss_panel.visible = true
		var is_mp_boss: bool = boss.has_method("has_multi_parts") and bool(boss.call("has_multi_parts"))
		if is_mp_boss != _boss_has_multi_parts:
			_boss_has_multi_parts = is_mp_boss
			_update_boss_panel_bounds()
		var half_w: float = 476.0 if (_boss_has_multi_parts or boss.mp_player_count > 1 or boss.is_defeated) else 384.0
		_boss_panel.offset_left = -half_w
		_boss_panel.offset_right = half_w
		_boss_title.text = boss.get_hud_title()
		var t_col: Color = Color("#ffe878") if boss.is_defeated else (Color("#f0a6ff") if boss.phase >= 3 else (Color("#ffb978") if boss.phase == 2 else Color("#ffd199")))
		_boss_title.add_theme_color_override("font_color", t_col)
		var b_max: int = maxi(1, boss.max_hp)
		_boss_bar.max_value = float(b_max)
		_boss_bar.value = float(boss.hp)
		_boss_hp_text.text = ("0 / " + str(b_max) + " HP — CHIẾN THẮNG!") if boss.is_defeated else (str(boss.hp) + " / " + str(b_max) + " HP")
		_refresh_boss_parts_row(boss, is_mp_boss)
	else:
		_boss_panel.visible = false
		if _boss_parts_row != null:
			_boss_parts_row.visible = false
		_boss_parts_hash = ""
		if _boss_has_multi_parts:
			_boss_has_multi_parts = false
			_update_boss_panel_bounds()

	_refresh_dread_and_cc_hud(player, boss, turnaround_mode, in_title, delta)

	if chat_box != null:
		chat_box.visible = (not in_title) and (not turnaround_mode)
		chat_box.tick_chat(delta, _boss_panel.visible, qa_freeze_chat_fade)

	if _craft_open:
		var sig: String = (
			str(near_wb) + "|" + str(near_fn) + "|" + str(near_al) + "|"
			+ player.hero_skin + "|" + str(_preview_dir) + "|"
			+ str(player.equipment) + "|" + str(player.bag) + "|" + str(player.hotbar) + "|"
			+ str(player.selected_slot) + "|" + _bag_sel_id + "|"
			+ _craft_filter + "|" + _craft_class_filter + "|" + str(_craft_only_ready) + "|" + str(_selected_recipe_idx)
			+ "|" + _craft_search_query + "|" + str(_craft_page)
			+ "|" + str(player.soul_level) + "|" + str(player.gold_coins)
		)
		if sig != _last_craft_hash:
			_last_craft_hash = sig
			_rebuild_craft_and_bag_grid(player, world_map)


func _rebuild_craft_and_bag_grid(player: Player2D3D, world_map: World3DMap) -> void:
	# 1. Header Nearby Station Pills
	for ch in _ws_station_pills.get_children():
		ch.queue_free()
	var near_wb: bool = world_map.has_station_nearby(player.pos3, GameData.Station.WORKBENCH)
	var near_fn: bool = world_map.has_station_nearby(player.pos3, GameData.Station.FURNACE)
	var pill_defs: Array[Array] = [
		["✓ Tay", true],
		["✓ Bàn Chế Tạo" if near_wb else "✗ Bàn Chế Tạo", near_wb],
		["✓ Lò Nung" if near_fn else "✗ Lò Nung", near_fn],
	]
	for pd in pill_defs:
		var p_box: PanelContainer = _make_pixel_panel(_sb_btn_ai if bool(pd[1]) else _sb_input_box)
		var pl := Label.new()
		pl.text = String(pd[0])
		_style_label(pl, 10, Color("#dcffef") if bool(pd[1]) else Color("#8f94b0"), true, 2)
		p_box.add_child(pl)
		_ws_station_pills.add_child(p_box)

	# 2. Column 1: Live 2D3D Hero Portrait + 7 Equipment Sockets + Stats + Set Bonus
	var sheet_tex: Texture2D = AssetLoader.load_png("res://assets/characters/" + player.hero_skin + "_albedo.png")
	if sheet_tex != null:
		var fw: float = float(sheet_tex.get_width()) / 16.0
		var fh: float = float(sheet_tex.get_height()) / 24.0
		var at := AtlasTexture.new()
		at.atlas = sheet_tex
		at.region = Rect2(0.0, float(_preview_dir % 8) * fh, fw, fh)
		_hero_preview_rect.texture = at
	_hero_preview_name.text = player.get_hero_skin_label().replace(" (8-Dir)", "")
	_hero_preview_dir_lbl.text = "Góc " + str((_preview_dir % 8) + 1) + "/8"

	for sk in _equip_slot_nodes.keys():
		var sk_s: String = String(sk)
		var nd: Dictionary = _equip_slot_nodes[sk_s]
		var eq_id: String = String(player.equipment.get(sk_s, ""))
		var cell_p: PanelContainer = nd["panel"]
		var wm_r: TextureRect = nd["wm"]
		var ico_r: TextureRect = nd["icon"]
		var tag_l: Label = nd["tag"]
		var btn_e: Button = nd["btn"]
		if eq_id != "" and GameData.ITEMS.has(eq_id):
			var einfo: Dictionary = GameData.ITEMS[eq_id]
			cell_p.add_theme_stylebox_override("panel", _sb_slot_selected)
			wm_r.visible = false
			ico_r.visible = true
			ico_r.texture = AssetLoader.load_png(String(einfo["icon"]))
			tag_l.add_theme_color_override("font_color", Color("#ffe896"))
			btn_e.tooltip_text = String(einfo["name"]) + " — Bấm để tháo về túi"
		else:
			cell_p.add_theme_stylebox_override("panel", _sb_slot_normal)
			wm_r.visible = true
			ico_r.visible = false
			ico_r.texture = null
			tag_l.add_theme_color_override("font_color", Color("#94a6cc"))
			btn_e.tooltip_text = "Ô trống — Chọn trang bị ở Túi Đồ để mặc"

	var dmg_pct: int = int(round((player.dmg_mult * (1.0 + player.equip_dmg_bonus) - 1.0) * 100.0))
	var spd_pct: int = int(round((player.speed_mult * (1.0 + player.equip_speed_bonus) - 1.0) * 100.0))
	var crit_pct: int = int(round(player.equip_crit_bonus * 100.0))
	var mp_disc_pct: int = int(round(player.equip_mana_discount * 100.0))
	var mp_reg: int = int(round(18.0 + player.equip_mp_regen_bonus))
	var cls_id_ws: String = ClassRegistry.detect_active_class(player.get_selected_item_id(), player.active_armor_set)
	var cls_lbl_ws: String = String(ClassRegistry.get_class_info(cls_id_ws).get("short_name", "Cận Chiến"))
	_ws_stats_label.text = (
		"✦ Hệ: " + cls_lbl_ws + " · Lv." + str(player.soul_level) + " · 🪙" + str(player.gold_coins) + "\n"
		+ "♥ Máu: " + str(player.max_hp) + " HP     ✦ Mana: " + str(player.max_mana) + " MP\n"
		+ "🛡 Thủ: +" + str(player.defense) + " DEF    ⚡ Hồi MP: +" + str(mp_reg) + "/s\n"
		+ "⚔ Sát thương: +" + str(dmg_pct) + "%  💥 Crit: +" + str(crit_pct) + "%\n"
		+ "🏃 Tốc: +" + str(spd_pct) + "%  💧 -MP: -" + str(mp_disc_pct) + "%  ⚡ Haste: +" + str(int(round(player.equip_haste_bonus * 100.0))) + "%"
	)

	var perks: Array[String] = []
	if player.equip_wing_tier >= 2:
		perks.append("🪽 Cánh Kiến Tạo 3D")
	elif player.equip_wing_tier == 1:
		perks.append("🪽 Cánh Ánh Sao 3D")
	elif player.has_double_jump:
		perks.append("☁ Nhảy Đôi")
	if player.equip_dash_bash > 0:
		perks.append("🛡 Húc +" + str(player.equip_dash_bash))
	if player.has_auto_mana:
		perks.append("✦ Tự uống MP")
	if player.equip_lifesteal > 0:
		perks.append("♥ Hút +" + str(player.equip_lifesteal))
	if player.equip_hp_regen > 0.1:
		perks.append("♥ +" + str(int(round(player.equip_hp_regen))) + " HP/s")
	if player.equip_thorns_pct > 0.01:
		perks.append("🛡 Phản " + str(int(round(player.equip_thorns_pct * 100.0))) + "%")
	if player.equip_summon_slots > 0:
		perks.append("✦ +" + str(player.equip_summon_slots) + " Triệu hồi")
	if player.equip_turret_slots > 0:
		perks.append("⚙ +" + str(player.equip_turret_slots) + " Tháp pháo")
	if player.equip_mine_bonus > 0.01:
		perks.append("⛏ Đào +" + str(int(round(player.equip_mine_bonus * 100.0))) + "%")
	_ws_perks_label.text = ("Đặc quyền: " + " · ".join(perks)) if not perks.is_empty() else "Đặc quyền: Đeo Phụ Kiện / Cánh 3D hoặc đủ 1 trong 12 Bộ Giáp!"

	if player.active_armor_set != "":
		_ws_set_bonus_panel.add_theme_stylebox_override("panel", _sb_slot_selected)
		_ws_set_bonus_title.text = "★ " + player.set_bonus_title
		_ws_set_bonus_title.add_theme_color_override("font_color", Color("#ffe885"))
		_ws_set_bonus_desc.text = player.set_bonus_desc
		_ws_set_bonus_desc.add_theme_color_override("font_color", Color("#b8ffd8"))
	else:
		_ws_set_bonus_panel.add_theme_stylebox_override("panel", _sb_input_box)
		var worn_cnt: int = 0
		for ak in ["head", "body", "legs"]:
			if String(player.equipment.get(ak, "")) != "":
				worn_cnt += 1
		_ws_set_bonus_title.text = "SET BONUS CHƯA KÍCH HOẠT (" + str(worn_cnt) + "/3 MÓN)"
		_ws_set_bonus_title.add_theme_color_override("font_color", Color("#a6b0cc"))
		_ws_set_bonus_desc.text = "Mặc trọn bộ 3 món cùng dòng Giáp (11 Hệ Phái · 156 Bộ Giáp) để kích hoạt Set Bonus! Nhấn [J] mở 11 Hệ Phái."
		_ws_set_bonus_desc.add_theme_color_override("font_color", Color("#8f9cb8"))

	# 3. Column 2: Mini 9-Slot Hotbar + 30-Slot Bag Grid (bag only!) + Selected Inspector
	for ch in _ws_hotbar_row.get_children():
		ch.queue_free()
	for i in range(9):
		var hs: Dictionary = player.hotbar[i]
		var hid: String = String(hs["id"])
		var hcnt: int = int(hs["count"])
		var is_sel_hb: bool = (i == player.selected_slot)
		var hp_box: PanelContainer = _make_pixel_panel(_sb_slot_selected if is_sel_hb else _sb_slot_normal)
		hp_box.custom_minimum_size = Vector2(40, 40)
		_ws_hotbar_row.add_child(hp_box)

		var hw := Control.new()
		hw.custom_minimum_size = Vector2(32, 32)
		hp_box.add_child(hw)

		var hk := Label.new()
		hk.text = str(i + 1)
		hk.position = Vector2(-1, -3)
		_style_label(hk, 9, Color("#98a8cc"), true, 2)
		hw.add_child(hk)

		if hid != "" and GameData.ITEMS.has(hid):
			var hinfo: Dictionary = GameData.ITEMS[hid]
			var hi := TextureRect.new()
			hi.position = Vector2(2, 2)
			hi.size = Vector2(28, 28)
			hi.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			hi.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
			hi.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
			hi.texture = AssetLoader.load_png(String(hinfo["icon"]))
			hw.add_child(hi)
			if hcnt > 1:
				var hc := Label.new()
				hc.text = str(hcnt)
				hc.position = Vector2(6, 17)
				hc.size = Vector2(26, 14)
				hc.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
				_style_label(hc, 9, Color("#fff2bd"), true, 2)
				hw.add_child(hc)

		var hbtn := Button.new()
		hbtn.flat = true
		hbtn.focus_mode = Control.FOCUS_NONE
		hbtn.position = Vector2.ZERO
		hbtn.size = Vector2(32, 32)
		hbtn.button_mask = MOUSE_BUTTON_MASK_LEFT | MOUSE_BUTTON_MASK_MIDDLE
		var cap_hi: int = i
		var cap_hid: String = hid
		hbtn.gui_input.connect(func(ev: InputEvent) -> void:
			if ev is InputEventMouseButton and ev.pressed:
				var mb: InputEventMouseButton = ev as InputEventMouseButton
				if mb.button_index == MOUSE_BUTTON_MIDDLE or (mb.button_index == MOUSE_BUTTON_LEFT and mb.alt_pressed):
					drop_hotbar_slot_requested.emit(cap_hi, mb.ctrl_pressed or mb.shift_pressed)
					_last_craft_hash = ""
				elif mb.button_index == MOUSE_BUTTON_LEFT:
					slot_clicked.emit(cap_hi)
					if cap_hid != "":
						_bag_sel_id = cap_hid
						_bag_sel_from_hotbar = true
						_last_craft_hash = ""
		)
		hw.add_child(hbtn)

	for ch2 in _bag_grid.get_children():
		ch2.queue_free()

	var bag_keys: Array[String] = []
	for bk in player.bag.keys():
		var bks: String = String(bk)
		if int(player.bag[bk]) > 0 and GameData.ITEMS.has(bks):
			bag_keys.append(bks)

	if _bag_sel_id == "" or player.count_item(_bag_sel_id) <= 0:
		if not bag_keys.is_empty():
			_bag_sel_id = bag_keys[0]
		else:
			_bag_sel_id = player.get_selected_item_id()

	var total_bag_slots: int = maxi(60, ((bag_keys.size() + 5) / 6) * 6)
	for cell_i in range(total_bag_slots):
		var has_item: bool = cell_i < bag_keys.size()
		var id_s: String = bag_keys[cell_i] if has_item else ""
		var is_sel_cell: bool = has_item and id_s == _bag_sel_id
		var cell_p: PanelContainer = _make_pixel_panel(_sb_slot_selected if is_sel_cell else _sb_slot_normal)
		cell_p.custom_minimum_size = Vector2(62, 56)
		_bag_grid.add_child(cell_p)

		var cwrap := Control.new()
		cwrap.custom_minimum_size = Vector2(52, 48)
		cell_p.add_child(cwrap)

		if has_item:
			var info2: Dictionary = GameData.ITEMS[id_s]
			var cnt2: int = int(player.bag[id_s])
			var kind2: String = String(info2.get("kind", ""))

			var bi := TextureRect.new()
			bi.position = Vector2(8, 5)
			bi.size = Vector2(36, 36)
			bi.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			bi.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
			bi.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
			bi.texture = AssetLoader.load_png(String(info2["icon"]))
			cwrap.add_child(bi)

			var is_skin2: bool = kind2.begins_with("skin_")
			if kind2 == "armor" or kind2 == "accessory" or is_skin2:
				var badge := Label.new()
				badge.position = Vector2(0, -2)
				badge.text = "GIÁP" if kind2 == "armor" else ("PK" if kind2 == "accessory" else "SKIN")
				var bcol: Color = Color("#ffd875") if kind2 == "armor" else (Color("#7ef7d4") if kind2 == "accessory" else Color("#ff9ee6"))
				_style_label(badge, 8, bcol, true, 2)
				cwrap.add_child(badge)

			var cl := Label.new()
			cl.position = Vector2(10, 30)
			cl.size = Vector2(40, 16)
			cl.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
			cl.text = "×" + str(cnt2)
			_style_label(cl, 10, Color("#fff2bd"), true, 2)
			cwrap.add_child(cl)

			var cbtn := Button.new()
			cbtn.flat = true
			cbtn.focus_mode = Control.FOCUS_NONE
			cbtn.position = Vector2.ZERO
			cbtn.size = Vector2(52, 48)
			cbtn.button_mask = MOUSE_BUTTON_MASK_LEFT | MOUSE_BUTTON_MASK_RIGHT | MOUSE_BUTTON_MASK_MIDDLE
			var cap_id: String = id_s
			var cap_kind: String = kind2
			cbtn.gui_input.connect(func(ev: InputEvent) -> void:
				if ev is InputEventMouseButton and ev.pressed:
					var mb: InputEventMouseButton = ev as InputEventMouseButton
					if mb.button_index == MOUSE_BUTTON_MIDDLE or (mb.button_index == MOUSE_BUTTON_LEFT and mb.alt_pressed):
						_bag_sel_id = cap_id
						_bag_sel_from_hotbar = false
						drop_item_requested.emit(cap_id, mb.ctrl_pressed or mb.shift_pressed, true)
						_last_craft_hash = ""
					elif mb.button_index == MOUSE_BUTTON_LEFT:
						_bag_sel_id = cap_id
						_bag_sel_from_hotbar = false
						_last_craft_hash = ""
					elif mb.button_index == MOUSE_BUTTON_RIGHT:
						_bag_sel_id = cap_id
						_bag_sel_from_hotbar = false
						if cap_kind == "armor" or cap_kind == "accessory" or cap_kind.begins_with("skin_"):
							equip_requested.emit(cap_id)
						elif cap_kind == "consumable":
							use_item_requested.emit(cap_id)
						else:
							hotbar_assign_requested.emit(cap_id, -1)
			)
			cwrap.add_child(cbtn)

	# Selected Item Inspector Card
	for ch_a in _bag_sel_actions.get_children():
		ch_a.queue_free()
	if _bag_sel_id != "" and GameData.ITEMS.has(_bag_sel_id):
		var sinfo: Dictionary = GameData.ITEMS[_bag_sel_id]
		var skind: String = String(sinfo.get("kind", ""))
		var scnt: int = player.count_item(_bag_sel_id)
		_bag_sel_icon.texture = AssetLoader.load_png(String(sinfo["icon"]))
		_bag_sel_name.text = String(sinfo["name"]) + " (×" + str(scnt) + ")"
		_bag_sel_stats.text = _format_item_stats_summary(sinfo)
		_bag_sel_desc.text = String(sinfo.get("desc", ""))

		var cap_sel: String = _bag_sel_id
		var cap_pref_bag: bool = not _bag_sel_from_hotbar
		if skind == "armor" or skind == "accessory" or skind.begins_with("skin_"):
			var b_eq := Button.new()
			b_eq.text = "MẶC NGAY"
			b_eq.custom_minimum_size = Vector2(86, 28)
			_style_pixel_button(b_eq, 10, true)
			b_eq.pressed.connect(func() -> void: equip_requested.emit(cap_sel))
			_bag_sel_actions.add_child(b_eq)
			if cap_pref_bag:
				var b_hb := Button.new()
				b_hb.text = "HOTBAR"
				b_hb.custom_minimum_size = Vector2(76, 28)
				_style_pixel_button(b_hb, 10, false)
				b_hb.pressed.connect(func() -> void: hotbar_assign_requested.emit(cap_sel, -1))
				_bag_sel_actions.add_child(b_hb)
		elif skind == "consumable":
			var b_use := Button.new()
			b_use.text = "DÙNG NGAY"
			b_use.custom_minimum_size = Vector2(88, 28)
			_style_pixel_button(b_use, 10, true)
			b_use.pressed.connect(func() -> void: use_item_requested.emit(cap_sel))
			_bag_sel_actions.add_child(b_use)
			if cap_pref_bag:
				var b_hb2 := Button.new()
				b_hb2.text = "HOTBAR"
				b_hb2.custom_minimum_size = Vector2(76, 28)
				_style_pixel_button(b_hb2, 10, false)
				b_hb2.pressed.connect(func() -> void: hotbar_assign_requested.emit(cap_sel, -1))
				_bag_sel_actions.add_child(b_hb2)
		elif skind != "material" and cap_pref_bag:
			var b_hb3 := Button.new()
			b_hb3.text = "GẮN HOTBAR"
			b_hb3.custom_minimum_size = Vector2(118, 28)
			_style_pixel_button(b_hb3, 10, true)
			b_hb3.pressed.connect(func() -> void: hotbar_assign_requested.emit(cap_sel, -1))
			_bag_sel_actions.add_child(b_hb3)

		var b_drop1 := Button.new()
		b_drop1.text = "VỨT 1 [G]"
		b_drop1.custom_minimum_size = Vector2(84, 28)
		_style_pixel_button(b_drop1, 10, false)
		b_drop1.add_theme_color_override("font_color", Color("#ffe0a8"))
		b_drop1.pressed.connect(func() -> void:
			drop_item_requested.emit(cap_sel, false, cap_pref_bag)
			_last_craft_hash = ""
		)
		_bag_sel_actions.add_child(b_drop1)

		if scnt > 1:
			var b_drop_all := Button.new()
			b_drop_all.text = "VỨT HẾT"
			b_drop_all.custom_minimum_size = Vector2(78, 28)
			_style_pixel_button(b_drop_all, 10, false)
			b_drop_all.add_theme_color_override("font_color", Color("#ffb4a8"))
			b_drop_all.pressed.connect(func() -> void:
				drop_item_requested.emit(cap_sel, true, cap_pref_bag)
				_last_craft_hash = ""
			)
			_bag_sel_actions.add_child(b_drop_all)
	else:
		_bag_sel_icon.texture = null
		_bag_sel_name.text = "Túi Đồ Trống"
		_bag_sel_stats.text = "Thu thập gỗ, quặng & rương báu để rèn trang bị!"
		_bag_sel_desc.text = ""

	# 4. Column 3: Filtered Visual Recipe Icon Grid + Graphical Recipe Inspector
	for ch3 in _recipe_grid.get_children():
		ch3.queue_free()

	var visible_indices: Array[int] = []
	for idx in range(GameData.RECIPES.size()):
		var rec: Dictionary = GameData.RECIPES[idx]
		if not _recipe_matches_filter(rec):
			continue
		var can_c: bool = player.can_craft(rec, world_map)
		if _craft_only_ready and not can_c:
			continue
		visible_indices.append(idx)

	if not visible_indices.is_empty() and not visible_indices.has(_selected_recipe_idx):
		_selected_recipe_idx = visible_indices[0]

	var total_pages: int = maxi(1, (visible_indices.size() + RECIPES_PER_PAGE - 1) / RECIPES_PER_PAGE)
	var sel_pos_in_vis: int = visible_indices.find(_selected_recipe_idx)
	if sel_pos_in_vis >= 0 and _craft_page >= total_pages:
		_craft_page = sel_pos_in_vis / RECIPES_PER_PAGE
	_craft_page = clampi(_craft_page, 0, total_pages - 1)
	if _c3_head != null:
		_c3_head.text = "XƯỞNG RÈN (" + str(visible_indices.size()) + "/" + str(GameData.RECIPES.size()) + ")"
	if _craft_page_lbl != null:
		_craft_page_lbl.text = str(_craft_page + 1) + "/" + str(total_pages)
	if _craft_page_prev_btn != null:
		_craft_page_prev_btn.disabled = (_craft_page <= 0)
	if _craft_page_next_btn != null:
		_craft_page_next_btn.disabled = (_craft_page >= total_pages - 1)

	var page_start: int = _craft_page * RECIPES_PER_PAGE
	var page_end: int = mini(visible_indices.size(), page_start + RECIPES_PER_PAGE)
	for vi in range(page_start, page_end):
		var idx: int = visible_indices[vi]
		var rec: Dictionary = GameData.RECIPES[idx]
		var res_id: String = String(rec["result"])
		var res_cnt: int = int(rec["count"])
		var rinfo: Dictionary = GameData.ITEMS[res_id]
		var craftable: bool = player.can_craft(rec, world_map)
		var is_sel_r: bool = (idx == _selected_recipe_idx)

		var tile_sb: StyleBoxTexture = _sb_slot_selected if is_sel_r else (_sb_btn_ai if craftable else _sb_slot_normal)
		var tile_p: PanelContainer = _make_pixel_panel(tile_sb)
		tile_p.custom_minimum_size = Vector2(58, 58)
		_recipe_grid.add_child(tile_p)

		var tw := Control.new()
		tw.custom_minimum_size = Vector2(48, 48)
		tile_p.add_child(tw)

		var ti := TextureRect.new()
		ti.position = Vector2(6, 6)
		ti.size = Vector2(36, 36)
		ti.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		ti.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		ti.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		ti.texture = AssetLoader.load_png(String(rinfo["icon"]))
		ti.modulate = Color(1.0, 1.0, 1.0, 1.0) if (craftable or is_sel_r) else Color(0.76, 0.78, 0.88, 0.92)
		tw.add_child(ti)

		if craftable:
			var chk := Label.new()
			chk.text = "✓"
			chk.position = Vector2(34, -3)
			_style_label(chk, 11, Color("#7cff9e"), true, 2)
			tw.add_child(chk)

		if res_cnt > 1:
			var rc_l := Label.new()
			rc_l.text = "×" + str(res_cnt)
			rc_l.position = Vector2(12, 30)
			rc_l.size = Vector2(36, 16)
			rc_l.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
			_style_label(rc_l, 10, Color("#fff2bd"), true, 2)
			tw.add_child(rc_l)

		var tbtn := Button.new()
		tbtn.flat = true
		tbtn.focus_mode = Control.FOCUS_NONE
		tbtn.position = Vector2.ZERO
		tbtn.size = Vector2(48, 48)
		tbtn.tooltip_text = String(rinfo["name"])
		var cap_ridx: int = idx
		tbtn.pressed.connect(func() -> void:
			_selected_recipe_idx = cap_ridx
			_last_craft_hash = ""
		)
		tw.add_child(tbtn)

	# Graphical Recipe Inspector Details
	for ch_i in _rec_ing_hbox.get_children():
		ch_i.queue_free()

	if _selected_recipe_idx >= 0 and _selected_recipe_idx < GameData.RECIPES.size():
		var sel_rec: Dictionary = GameData.RECIPES[_selected_recipe_idx]
		var res_id: String = String(sel_rec["result"])
		var res_cnt: int = int(sel_rec["count"])
		var st_id: int = int(sel_rec["station"])
		var rinfo: Dictionary = GameData.ITEMS[res_id]
		var has_st: bool = (st_id == 0) or world_map.has_station_nearby(player.pos3, st_id)
		var craftable: bool = player.can_craft(sel_rec, world_map)

		_rec_icon_frame.add_theme_stylebox_override("panel", _sb_slot_selected if craftable else _sb_slot_normal)
		_rec_icon.texture = AssetLoader.load_png(String(rinfo["icon"]))
		var cnt_tag: String = (" ×" + str(res_cnt)) if res_cnt > 1 else ""
		_rec_name.text = String(rinfo["name"]) + cnt_tag
		_rec_station.text = ("✓ Đủ trạm: " if has_st else "✗ Cần đứng gần: ") + GameData.station_label(st_id)
		_rec_station.add_theme_color_override("font_color", Color("#7ef7c4") if has_st else Color("#ff8a9e"))
		_rec_stats.text = _format_item_stats_summary(rinfo)
		_rec_desc.text = String(rinfo.get("desc", ""))

		var ing: Dictionary = sel_rec["ing"]
		var ing_cnt: int = ing.size()
		var card_sz := Vector2(118, 60)
		var chb_sep: int = 6
		var ico_sz := Vector2(30, 30)
		var lbl_sz := Vector2(66, 16)
		var name_fs: int = 9
		var cnt_fs: int = 12
		if ing_cnt >= 5:
			card_sz = Vector2(72, 58)
			chb_sep = 3
			ico_sz = Vector2(22, 22)
			lbl_sz = Vector2(34, 14)
			name_fs = 8
			cnt_fs = 10
		elif ing_cnt == 4:
			card_sz = Vector2(90, 58)
			chb_sep = 4
			ico_sz = Vector2(26, 26)
			lbl_sz = Vector2(50, 15)
			name_fs = 8
			cnt_fs = 11
		for ik in ing.keys():
			var ik_s: String = String(ik)
			var need: int = int(ing[ik])
			var have: int = player.count_item(ik_s)
			var ok_ing: bool = have >= need
			var iinfo: Dictionary = GameData.ITEMS[ik_s]

			var card: PanelContainer = _make_pixel_panel(_sb_slot_normal)
			card.custom_minimum_size = card_sz
			_rec_ing_hbox.add_child(card)

			var chb := HBoxContainer.new()
			chb.add_theme_constant_override("separation", chb_sep)
			chb.alignment = BoxContainer.ALIGNMENT_CENTER
			card.add_child(chb)

			var iico := TextureRect.new()
			iico.custom_minimum_size = ico_sz
			iico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			iico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
			iico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
			iico.texture = AssetLoader.load_png(String(iinfo["icon"]))
			chb.add_child(iico)

			var iv := VBoxContainer.new()
			iv.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			iv.alignment = BoxContainer.ALIGNMENT_CENTER
			iv.add_theme_constant_override("separation", 1)
			chb.add_child(iv)

			var in_lbl := Label.new()
			in_lbl.text = String(iinfo["name"])
			in_lbl.clip_text = true
			in_lbl.custom_minimum_size = lbl_sz
			_style_label(in_lbl, name_fs, Color("#dce6ff"), false, 2)
			iv.add_child(in_lbl)

			var ic_lbl := Label.new()
			ic_lbl.text = str(have) + " / " + str(need)
			_style_label(ic_lbl, cnt_fs, Color("#7cff9e") if ok_ing else Color("#ff7e92"), true, 2)
			iv.add_child(ic_lbl)

		_rec_craft_btn.disabled = not craftable
		_style_pixel_button(_rec_craft_btn, 12, craftable)
		if craftable:
			_rec_craft_btn.text = "⚒ RÈN NGAY: " + String(rinfo["name"])
		elif not has_st:
			_rec_craft_btn.text = "✗ CẦN ĐỨNG GẦN " + GameData.station_label(st_id).to_upper()
		else:
			_rec_craft_btn.text = "✗ THIẾU NGUYÊN LIỆU ĐỂ RÈN"


func _update_boss_panel_bounds() -> void:
	if _boss_panel == null:
		return
	var extra_top: float = -26.0 if _boss_has_multi_parts else 0.0
	if _is_fp_layout:
		_boss_panel.offset_top = -184.0 + extra_top
		_boss_panel.offset_bottom = -106.0
	else:
		_boss_panel.offset_top = -94.0 + extra_top
		_boss_panel.offset_bottom = -16.0


func _part_fallback_label(part_id: String) -> String:
	var pid: String = part_id.to_lower()
	if pid.find("eye") != -1 or pid.find("head") != -1 or pid.find("nhan") != -1:
		return "THIÊN NHÃN"
	if pid.find("left_arm") != -1 or pid.find("left_hand") != -1 or pid.find("ta_thu") != -1:
		return "TẢ THỦ"
	if pid.find("right_arm") != -1 or pid.find("right_hand") != -1 or pid.find("huu_thu") != -1:
		return "HỮU THỦ"
	if pid.find("left_wing") != -1 or pid.find("ta_duc") != -1:
		return "TẢ DỰC"
	if pid.find("right_wing") != -1 or pid.find("huu_duc") != -1:
		return "HỮU DỰC"
	if pid.find("core") != -1 or pid.find("loi") != -1:
		return "LÕI KỲ DỊ"
	return part_id.to_upper()


func _refresh_boss_parts_row(boss: BossBase, is_mp_boss: bool) -> void:
	if _boss_parts_row == null:
		return
	if not is_mp_boss or not boss.has_method("get_targetable_parts"):
		_boss_parts_row.visible = false
		_boss_parts_hash = ""
		return
	var raw_parts: Variant = boss.call("get_targetable_parts")
	if not (raw_parts is Array) or (raw_parts as Array).is_empty():
		_boss_parts_row.visible = false
		_boss_parts_hash = ""
		return
	_boss_parts_row.visible = true

	var entries: Array[Dictionary] = []
	var hash_bits: Array[String] = []
	for bp_v in raw_parts as Array:
		if not (bp_v is Dictionary):
			continue
		var bp: Dictionary = bp_v as Dictionary
		var pid: String = String(bp.get("part_id", ""))
		var lbl: String = String(bp.get("short_name", bp.get("label", bp.get("name", ""))))
		if lbl == "":
			lbl = _part_fallback_label(pid)
		var is_dest: bool = bool(bp.get("destroyed", false))
		var is_seal: bool = bool(bp.get("sealed", false))
		var p_hp: int = maxi(0, int(bp.get("hp", 0)))
		var p_max: int = maxi(1, int(bp.get("max_hp", 1)))
		var pct: int = clampi(int(round(float(p_hp) / float(p_max) * 100.0)), 0, 100)
		if p_hp > 0 and pct == 0:
			pct = 1
		var is_core: bool = bool(bp.get("is_core", pid.to_lower().find("core") != -1 or lbl.to_upper().find("LÕI") != -1))

		var pill_txt: String = ""
		var state_k: String = "active"
		if is_dest or (p_hp <= 0 and not is_seal):
			pill_txt = lbl + " ✗PHÁ"
			state_k = "destroyed"
		elif is_seal:
			pill_txt = "🔒" + lbl
			state_k = "sealed"
		elif is_core:
			var core_lbl: String = "LÕI" if lbl.length() > 6 else lbl
			pill_txt = "★" + core_lbl + " " + str(pct) + "%"
			state_k = "core"
		else:
			pill_txt = lbl + " " + str(pct) + "%"
			state_k = "crit" if pct <= 40 else "active"

		entries.append({"text": pill_txt, "state": state_k})
		hash_bits.append(pill_txt + ":" + state_k)

	var sig: String = "|".join(hash_bits)
	if sig == _boss_parts_hash:
		return
	_boss_parts_hash = sig

	for ch in _boss_parts_row.get_children():
		ch.queue_free()

	for ent in entries:
		var st: String = String(ent["state"])
		var sb: StyleBoxTexture = _sb_chip_pill
		var fg: Color = Color("#ffd97d")
		match st:
			"destroyed":
				sb = _sb_input_box
				fg = Color("#888ea4")
			"sealed":
				sb = _sb_panel_midnight
				fg = Color("#b892ff")
			"core":
				sb = _sb_btn_ai
				fg = Color("#74ffea")
			"crit":
				sb = _sb_slot_selected
				fg = Color("#ff7698")
			_:
				sb = _sb_chip_pill
				fg = Color("#ffd97d")

		var pill: PanelContainer = _make_pixel_panel(sb)
		pill.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		_boss_parts_row.add_child(pill)

		var pl := Label.new()
		pl.text = String(ent["text"])
		pl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		pl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		_style_label(pl, 9, fg, true, 2)
		pill.add_child(pl)


func _refresh_dread_and_cc_hud(player: Player2D3D, boss: BossBase, turnaround_mode: bool, in_title: bool, delta: float) -> void:
	_dread_pulse_t += delta
	var dread_raw: float = 0.0
	var cc_active: bool = false
	var cc_info: Dictionary = {}

	if not turnaround_mode and not in_title:
		if boss != null and is_instance_valid(boss) and (boss.hp > 0 or boss.is_defeated) and boss.has_method("get_dread_intensity"):
			dread_raw = maxf(dread_raw, clampf(float(boss.call("get_dread_intensity")), 0.0, 1.0))
		if player != null and is_instance_valid(player) and player.has_method("get_active_cc_hud_info"):
			var raw_cc: Variant = player.call("get_active_cc_hud_info")
			if raw_cc is Dictionary:
				cc_info = raw_cc as Dictionary
				cc_active = bool(cc_info.get("active", false))
				if cc_active:
					dread_raw = maxf(dread_raw, 0.72)

	if _cc_panel != null:
		if cc_active:
			_cc_panel.visible = true
			if _toast_panel != null and _toast_panel.visible:
				_cc_panel.offset_top = maxf(62.0, _toast_panel.offset_top + _toast_panel.size.y + 8.0)
			else:
				_cc_panel.offset_top = 62.0
			var cc_title: String = String(cc_info.get("label", cc_info.get("title", cc_info.get("name", "BỊ KHỐNG CHẾ HƯ VÔ!"))))
			var cc_rem: float = float(cc_info.get("remaining", cc_info.get("rem", cc_info.get("time_left", 0.0))))
			var cc_prog: float = float(cc_info.get("progress", cc_info.get("ratio", -1.0)))
			if cc_prog < 0.0:
				var st_cur: float = float(cc_info.get("struggle", 0.0))
				var st_max: float = maxf(0.001, float(cc_info.get("max_struggle", 1.0)))
				cc_prog = clampf(st_cur / st_max, 0.0, 1.0)
			else:
				cc_prog = clampf(cc_prog, 0.0, 1.0)
			var rem_txt: String = (" (" + String.num(cc_rem, 1) + "s)") if cc_rem > 0.0 else ""
			_cc_label.text = "⚠ " + cc_title + rem_txt + " — [SPACE / A / D] Vùng Thoát!"
			_cc_bar.max_value = 100.0
			_cc_bar.value = cc_prog * 100.0
		else:
			_cc_panel.visible = false

	var pulse: float = 0.84 + 0.16 * sin(_dread_pulse_t * 4.8)
	var target_a: float = clampf(dread_raw * 0.46 * pulse, 0.0, 0.46)
	_dread_alpha = lerpf(_dread_alpha, target_a, minf(1.0, delta * 8.0))
	var edge_col: Color = Color(0.32, 0.02, 0.16, _dread_alpha) if cc_active else Color(0.22, 0.02, 0.18, _dread_alpha)
	var show_vig: bool = _dread_alpha > 0.005
	for r in _dread_edges:
		if r != null and is_instance_valid(r):
			r.visible = show_vig
			r.color = edge_col

	if _cinematic_flash_rect != null and is_instance_valid(_cinematic_flash_rect):
		if _cinematic_flash_timer > 0.0 and not turnaround_mode and not in_title:
			_cinematic_flash_timer = maxf(0.0, _cinematic_flash_timer - delta)
			var f_u: float = clampf(_cinematic_flash_timer / maxf(0.05, _cinematic_flash_dur), 0.0, 1.0)
			var f_a: float = pow(f_u, 1.65) * _cinematic_flash_peak
			_cinematic_flash_rect.visible = f_a > 0.004
			_cinematic_flash_rect.color = Color(_cinematic_flash_col.r, _cinematic_flash_col.g, _cinematic_flash_col.b, f_a)
		else:
			_cinematic_flash_timer = 0.0
			_cinematic_flash_rect.visible = false
