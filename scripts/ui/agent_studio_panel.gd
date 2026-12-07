class_name AgentStudioPanel
extends Control

## Right-Middle Floating Midnight AI Companion Chat & 3-Mode Agent Studio + [F3] Mini Debug Bar!
##   - Closed State: Docked right-middle Pixel Portrait Card (Lumina — Astral AI Muse) + `[ tab ] trò chuyện` badge.
##   - Open State (Right-Middle):
##       * Upper-Left: Deep Midnight Content Card (Chat + Quick Suggestion Pills / Live Debug [F3/F4] / Update & Rollback)
##       * Upper-Right: Compact 3-Icon Vertical Mode Rail (Chat Sparkles / Debug Sliders / Rollback History)
##       * Lower-Left: Detached Sleek Input Bar (`LineEdit` + `[Gửi]` + micro-toolbar: Ảnh 3D, Khóa Sửa Code, Model, Thu gọn)
##       * Lower-Right: Framed Companion Pixel Portrait (switches to Golden Starlight eyes while working!)

signal prompt_submitted(prompt_text: String, force_code_edit: bool, force_screenshot: bool)
signal cancel_requested()
signal model_cycled()
signal screenshot_toggled(enabled: bool)
signal auto_reload_toggled(enabled: bool)
signal manual_reload_requested()
signal rollback_requested(ckpt_id: String)
signal debug_action_requested(action: String, value: Variant)
signal dock_clicked()

var _styles: Dictionary = {}
var _font: Font
var _font_bold: Font
var _font_compact: Font

var _avatar_idle_tex: Texture2D
var _avatar_busy_tex: Texture2D
var _ai_busy: bool = false

# Always-available [F3] Mini Live Debug Bar
var mini_debug_panel: PanelContainer
var _mini_debug_lbl: Label
var mini_debug_enabled: bool = false

# Closed-State Right-Middle Docked Companion Portrait Badge (`[ tab ] trò chuyện`)
var _dock_badge: PanelContainer
var _dock_avatar: TextureRect
var _dock_sub_lbl: Label

# Open-State Right-Middle Floating Studio Shell
var studio_root: VBoxContainer
var studio_frame: PanelContainer
var _open_avatar: TextureRect
var _expanded: bool = false
var _studio_open: bool = false
var _active_tab: int = 0

var _status_lbl: Label
var _tab_btns: Array[Button] = []
var _tab_pages: Array[Control] = []
var _expand_btn: Button

# Tab 0 — Chat & Live Carbon-High Stream
var _always_agent_mode: bool = false
var _route_btn: Button
var _model_btn: Button
var _shot_btn: Button
var _chat_log: RichTextLabel
var _stream_card: PanelContainer
var _stream_hdr_lbl: Label
var _stream_body_lbl: Label
var _suggest_row: HBoxContainer
var _chat_input: LineEdit
var _chat_history: Array[Dictionary] = []
var _sent_prompts: Array[String] = []
var _hist_cursor: int = -1

# Tab 1 — Live Debug & Inspector
var _telemetry_lbl: Label
var _btn_f3: Button
var _btn_f4: Button
var _btn_draw_mode: Button
var _btn_freeze: Button
var _btn_god: Button
var _log_rtl: RichTextLabel

# Tab 2 — Update & Rollback
var _btn_auto_reload: Button
var _btn_manual_reload: Button
var _ckpt_vbox: VBoxContainer
var _cached_checkpoints: Array = []


func setup(styles: Dictionary, font_reg: Font, font_bold: Font, font_compact: Font = null) -> void:
	_styles = styles
	_font = font_reg if font_reg != null else PixelFont.regular()
	_font_bold = font_bold if font_bold != null else PixelFont.bold()
	_font_compact = font_compact if font_compact != null else PixelFont.compact()
	_avatar_idle_tex = AssetLoader.load_png("res://assets/ui/ui_ai_avatar.png")
	_avatar_busy_tex = AssetLoader.load_png("res://assets/ui/ui_ai_avatar_busy.png")

	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE

	_build_mini_debug_bar()
	_build_dock_badge()
	_build_studio_window()


func _make_panel(style_key: String) -> PanelContainer:
	var p := PanelContainer.new()
	p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var sb: StyleBox = _styles.get(style_key, _styles.get("panel_chat"))
	p.add_theme_stylebox_override("panel", sb)
	return p


func _style_lbl(lbl: Label, sz: int, col: Color, bold: bool = false, out_px: int = 2) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(sz, bold)
	var snapped_font: Font = picked["font"] as Font
	var snapped_sz: int = int(picked["size"])
	lbl.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	lbl.add_theme_font_override("font", snapped_font)
	lbl.add_theme_font_size_override("font_size", snapped_sz)
	lbl.add_theme_color_override("font_color", col)
	lbl.add_theme_constant_override("outline_size", mini(out_px, 2 if snapped_sz <= 10 else 3))
	lbl.add_theme_color_override("font_outline_color", Color(0.03, 0.04, 0.08, 0.96))


func _style_btn(btn: Button, sz: int = 11, is_ai: bool = false) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(sz, true)
	var snapped_font: Font = picked["font"] as Font
	var snapped_sz: int = int(picked["size"])
	btn.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	btn.focus_mode = Control.FOCUS_NONE
	btn.add_theme_font_override("font", snapped_font)
	btn.add_theme_font_size_override("font_size", snapped_sz)
	btn.add_theme_color_override("font_color", Color("#e6fbff") if is_ai else Color("#dce6ff"))
	btn.add_theme_color_override("font_hover_color", Color("#ffffff"))
	btn.add_theme_color_override("font_disabled_color", Color("#6a7390"))
	btn.add_theme_constant_override("outline_size", 2)
	btn.add_theme_color_override("font_outline_color", Color(0.03, 0.04, 0.08, 0.96))
	btn.add_theme_stylebox_override("normal", _styles["btn_ai"] if is_ai else _styles["btn_normal"])
	btn.add_theme_stylebox_override("hover", _styles["btn_hover"])
	btn.add_theme_stylebox_override("pressed", _styles["btn_hover"])
	btn.add_theme_stylebox_override("disabled", _styles["btn_disabled"])


func _style_pill_btn(btn: Button, sz: int = 11, active: bool = false) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(sz, active)
	var snapped_font: Font = picked["font"] as Font
	var snapped_sz: int = int(picked["size"])
	btn.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	btn.focus_mode = Control.FOCUS_NONE
	btn.add_theme_font_override("font", snapped_font)
	btn.add_theme_font_size_override("font_size", snapped_sz)
	btn.add_theme_color_override("font_color", Color("#a8f4ff") if active else Color("#d8e4ff"))
	btn.add_theme_color_override("font_hover_color", Color("#ffffff"))
	btn.add_theme_constant_override("outline_size", 2 if snapped_sz >= 12 else 1)
	btn.add_theme_color_override("font_outline_color", Color(0.03, 0.04, 0.08, 0.94))
	var sb_n: StyleBox = _styles.get("chip_pill_hover" if active else "chip_pill", _styles["btn_normal"])
	var sb_h: StyleBox = _styles.get("chip_pill_hover", _styles["btn_hover"])
	btn.add_theme_stylebox_override("normal", sb_n)
	btn.add_theme_stylebox_override("hover", sb_h)
	btn.add_theme_stylebox_override("pressed", sb_h)


func _style_micro_btn(btn: Button, active: bool = false) -> void:
	btn.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	btn.focus_mode = Control.FOCUS_NONE
	btn.flat = true
	btn.add_theme_font_override("font", _font_compact)
	btn.add_theme_font_size_override("font_size", 10)
	btn.add_theme_color_override("font_color", Color("#72f0ff") if active else Color("#8f9ec2"))
	btn.add_theme_color_override("font_hover_color", Color("#ffffff"))
	btn.add_theme_constant_override("outline_size", 1)
	btn.add_theme_color_override("font_outline_color", Color(0.03, 0.04, 0.08, 0.92))


func _style_rtl(rtl: RichTextLabel, sz: int = 12) -> void:
	var use_comp: bool = sz <= 10
	var f_norm: Font = _font_compact if use_comp else _font
	var f_bld: Font = _font_compact if use_comp else _font_bold
	var snapped_sz: int = 10 if use_comp else 12
	rtl.bbcode_enabled = true
	rtl.selection_enabled = true
	rtl.scroll_following = true
	rtl.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	rtl.add_theme_font_override("normal_font", f_norm)
	rtl.add_theme_font_override("bold_font", f_bld)
	rtl.add_theme_font_override("italics_font", f_norm)
	rtl.add_theme_font_override("bold_italics_font", f_bld)
	rtl.add_theme_font_override("mono_font", f_norm)
	rtl.add_theme_font_size_override("normal_font_size", snapped_sz)
	rtl.add_theme_font_size_override("bold_font_size", snapped_sz)
	rtl.add_theme_font_size_override("italics_font_size", snapped_sz)
	rtl.add_theme_font_size_override("bold_italics_font_size", snapped_sz)
	rtl.add_theme_font_size_override("mono_font_size", snapped_sz)
	rtl.add_theme_color_override("default_color", Color("#e4eeff"))
	rtl.add_theme_constant_override("outline_size", 2 if snapped_sz >= 12 else 1)
	rtl.add_theme_color_override("font_outline_color", Color(0.03, 0.04, 0.08, 0.94))


func _build_mini_debug_bar() -> void:
	mini_debug_panel = _make_panel("panel_slate")
	mini_debug_panel.position = Vector2(16, 186)
	mini_debug_panel.visible = false
	mini_debug_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(mini_debug_panel)

	_mini_debug_lbl = Label.new()
	_mini_debug_lbl.text = "F3 DEBUG: 60 FPS | 16.6ms | CARBON-HIGH"
	_style_lbl(_mini_debug_lbl, 11, Color("#8cf4ff"), true, 2)
	mini_debug_panel.add_child(_mini_debug_lbl)


func _build_dock_badge() -> void:
	# Closed-state docked right-middle AI companion portrait + `[ tab ] trò chuyện` badge!
	var sb_dock := StyleBoxFlat.new()
	sb_dock.bg_color = Color(0.035, 0.045, 0.095, 0.94)
	sb_dock.border_width_left = 1
	sb_dock.border_width_right = 1
	sb_dock.border_width_top = 1
	sb_dock.border_width_bottom = 1
	sb_dock.border_color = Color(0.24, 0.34, 0.56, 0.95)
	sb_dock.content_margin_left = 4
	sb_dock.content_margin_right = 4
	sb_dock.content_margin_top = 4
	sb_dock.content_margin_bottom = 5

	_dock_badge = PanelContainer.new()
	_dock_badge.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_dock_badge.add_theme_stylebox_override("panel", sb_dock)
	_dock_badge.anchor_left = 1.0
	_dock_badge.anchor_right = 1.0
	_dock_badge.anchor_top = 0.5
	_dock_badge.anchor_bottom = 0.5
	_dock_badge.offset_left = -78
	_dock_badge.offset_right = -12
	_dock_badge.offset_top = -54
	_dock_badge.offset_bottom = 60
	_dock_badge.visible = true
	add_child(_dock_badge)

	var wrap := Control.new()
	wrap.custom_minimum_size = Vector2(58, 105)
	_dock_badge.add_child(wrap)

	var vb := VBoxContainer.new()
	vb.position = Vector2.ZERO
	vb.size = Vector2(58, 105)
	vb.alignment = BoxContainer.ALIGNMENT_CENTER
	vb.add_theme_constant_override("separation", 4)
	wrap.add_child(vb)

	_dock_avatar = TextureRect.new()
	_dock_avatar.custom_minimum_size = Vector2(56, 64)
	_dock_avatar.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_dock_avatar.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_dock_avatar.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_dock_avatar.texture = _avatar_idle_tex
	vb.add_child(_dock_avatar)

	# Crisp bordered `[ tab ]` pixel keycap
	var sb_key := StyleBoxFlat.new()
	sb_key.bg_color = Color(0.06, 0.08, 0.14, 0.95)
	sb_key.border_width_left = 1
	sb_key.border_width_right = 1
	sb_key.border_width_top = 1
	sb_key.border_width_bottom = 1
	sb_key.border_color = Color(0.42, 0.49, 0.66, 0.90)
	sb_key.content_margin_left = 4
	sb_key.content_margin_right = 4
	sb_key.content_margin_top = 1
	sb_key.content_margin_bottom = 1

	var key_box := PanelContainer.new()
	key_box.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	key_box.add_theme_stylebox_override("panel", sb_key)
	vb.add_child(key_box)

	var key_lbl := Label.new()
	key_lbl.text = "tab"
	key_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_style_lbl(key_lbl, 11, Color("#e4ecff"), true, 1)
	key_box.add_child(key_lbl)

	_dock_sub_lbl = Label.new()
	_dock_sub_lbl.text = "chat AI"
	_dock_sub_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_style_lbl(_dock_sub_lbl, 10, Color("#9eb0d6"), false, 1)
	vb.add_child(_dock_sub_lbl)

	var hit_btn := Button.new()
	hit_btn.flat = true
	hit_btn.focus_mode = Control.FOCUS_NONE
	hit_btn.position = Vector2.ZERO
	hit_btn.size = Vector2(58, 105)
	hit_btn.tooltip_text = "Nhấn [Tab] hoặc bấm để trò chuyện cùng Lumina AI"
	hit_btn.pressed.connect(func() -> void: dock_clicked.emit())
	wrap.add_child(hit_btn)


func _build_studio_window() -> void:
	# Right-Middle Floating AI Companion Container (Upper: Card + Vertical Rail | Lower: Input Bar + Portrait)
	studio_root = VBoxContainer.new()
	studio_root.anchor_left = 1.0
	studio_root.anchor_right = 1.0
	studio_root.anchor_top = 0.5
	studio_root.anchor_bottom = 0.5
	studio_root.add_theme_constant_override("separation", 8)
	_apply_window_geometry()
	studio_root.visible = false
	add_child(studio_root)

	# ==================================================================
	# UPPER ROW: Midnight Content Card (Left) + 3-Icon Vertical Rail (Right)
	# ==================================================================
	var upper_h := HBoxContainer.new()
	upper_h.size_flags_vertical = Control.SIZE_EXPAND_FILL
	upper_h.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	upper_h.add_theme_constant_override("separation", 8)
	studio_root.add_child(upper_h)

	studio_frame = _make_panel("panel_midnight")
	studio_frame.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	studio_frame.size_flags_vertical = Control.SIZE_EXPAND_FILL
	upper_h.add_child(studio_frame)

	var card_v := VBoxContainer.new()
	card_v.add_theme_constant_override("separation", 6)
	studio_frame.add_child(card_v)

	# Subtle top status bar (`⋯` + Live Status Dot + Expand + Close)
	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 6)
	hdr.alignment = BoxContainer.ALIGNMENT_CENTER
	card_v.add_child(hdr)

	var dots_lbl := Label.new()
	dots_lbl.text = "⋯"
	_style_lbl(dots_lbl, 12, Color("#6a799e"), true, 1)
	hdr.add_child(dots_lbl)

	_status_lbl = Label.new()
	_status_lbl.text = "● LUMINA • CARBON-HIGH"
	_status_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_status_lbl.clip_text = true
	_style_lbl(_status_lbl, 10, Color("#63ffaa"), true, 1)
	hdr.add_child(_status_lbl)

	_expand_btn = Button.new()
	_expand_btn.text = "⤢"
	_expand_btn.custom_minimum_size = Vector2(26, 22)
	_expand_btn.tooltip_text = "Mở rộng / Thu gọn khung chat AI"
	_style_pill_btn(_expand_btn, 10, false)
	_expand_btn.pressed.connect(_toggle_expand)
	hdr.add_child(_expand_btn)

	var close_b := Button.new()
	close_b.text = "✕"
	close_b.custom_minimum_size = Vector2(26, 22)
	close_b.tooltip_text = "Đóng khung chat AI ([Tab])"
	_style_pill_btn(close_b, 10, false)
	close_b.pressed.connect(func() -> void: toggle_open(0))
	hdr.add_child(close_b)

	var top_div := ColorRect.new()
	top_div.custom_minimum_size = Vector2(0, 1)
	top_div.color = Color(0.20, 0.27, 0.44, 0.72)
	card_v.add_child(top_div)

	# 3 Tab Pages inside the Midnight Card
	var page_wrap := VBoxContainer.new()
	page_wrap.size_flags_vertical = Control.SIZE_EXPAND_FILL
	page_wrap.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	card_v.add_child(page_wrap)

	var p_chat: Control = _build_tab_chat()
	var p_debug: Control = _build_tab_debug()
	var p_update: Control = _build_tab_update()
	_tab_pages = [p_chat, p_debug, p_update]
	for pg in _tab_pages:
		page_wrap.add_child(pg)

	# Right Vertical 3-Icon Rail (bottom-aligned beside the content card!)
	var rail_outer := VBoxContainer.new()
	rail_outer.custom_minimum_size = Vector2(60, 0)
	rail_outer.alignment = BoxContainer.ALIGNMENT_END
	upper_h.add_child(rail_outer)

	var rail_box: PanelContainer = _make_panel("panel_midnight")
	rail_box.custom_minimum_size = Vector2(58, 152)
	rail_outer.add_child(rail_box)

	var rail_v := VBoxContainer.new()
	rail_v.alignment = BoxContainer.ALIGNMENT_CENTER
	rail_v.add_theme_constant_override("separation", 6)
	rail_box.add_child(rail_v)

	var rail_specs: Array[Array] = [
		["res://assets/ui/ui_rail_chat.png", "Trò chuyện AI & Sửa Game (Carbon-High)"],
		["res://assets/ui/ui_rail_debug.png", "Live Debug Engine & Hitbox [F3/F4]"],
		["res://assets/ui/ui_rail_update.png", "Lịch sử Cập nhật & Hoàn tác (Rollback)"],
	]
	for ti in range(rail_specs.size()):
		var rb := Button.new()
		rb.custom_minimum_size = Vector2(36, 36)
		rb.icon = AssetLoader.load_png(String(rail_specs[ti][0]))
		rb.icon_alignment = HORIZONTAL_ALIGNMENT_CENTER
		rb.expand_icon = false
		rb.tooltip_text = String(rail_specs[ti][1])
		_style_pill_btn(rb, 10, ti == 0)
		var cap_t: int = ti
		rb.pressed.connect(func() -> void: select_tab(cap_t))
		rail_v.add_child(rb)
		_tab_btns.append(rb)

	# ==================================================================
	# LOWER ROW: Detached Midnight Input Card (Left) + Companion Portrait (Right)
	# ==================================================================
	var lower_h := HBoxContainer.new()
	lower_h.custom_minimum_size = Vector2(0, 78)
	lower_h.add_theme_constant_override("separation", 8)
	studio_root.add_child(lower_h)

	var inp_card: PanelContainer = _make_panel("panel_midnight")
	inp_card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	inp_card.custom_minimum_size = Vector2(0, 78)
	lower_h.add_child(inp_card)

	var inp_v := VBoxContainer.new()
	inp_v.add_theme_constant_override("separation", 4)
	inp_card.add_child(inp_v)

	# Prompt LineEdit + `[Gửi]` Button
	var inp_top := HBoxContainer.new()
	inp_top.add_theme_constant_override("separation", 6)
	inp_v.add_child(inp_top)

	var sb_plain := StyleBoxEmpty.new()
	_chat_input = LineEdit.new()
	_chat_input.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_chat_input.custom_minimum_size = Vector2(0, 30)
	_chat_input.placeholder_text = "VD: triệu hồi boss, lấy 10 tinh thể, /items..."
	_chat_input.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_chat_input.add_theme_font_override("font", _font)
	_chat_input.add_theme_font_size_override("font_size", 12)
	_chat_input.add_theme_color_override("font_color", Color("#f2fcff"))
	_chat_input.add_theme_color_override("font_placeholder_color", Color("#7686aa"))
	_chat_input.add_theme_color_override("caret_color", Color("#5ce8ff"))
	_chat_input.add_theme_stylebox_override("normal", sb_plain)
	_chat_input.add_theme_stylebox_override("focus", sb_plain)
	_chat_input.text_submitted.connect(_on_input_submitted)
	_chat_input.text_changed.connect(_on_chat_text_changed)
	_chat_input.gui_input.connect(_on_chat_input_gui_event)
	inp_top.add_child(_chat_input)

	var send_btn := Button.new()
	send_btn.text = "Gửi"
	send_btn.custom_minimum_size = Vector2(58, 28)
	_style_pill_btn(send_btn, 11, true)
	send_btn.pressed.connect(func() -> void: _on_input_submitted(_chat_input.text))
	inp_top.add_child(send_btn)

	var inp_div := ColorRect.new()
	inp_div.custom_minimum_size = Vector2(0, 1)
	inp_div.color = Color(0.18, 0.24, 0.38, 0.65)
	inp_v.add_child(inp_div)

	# Lower Micro-Toolbar (Ảnh 3D, Khóa Sửa Code, Model Cycle, Thu gọn)
	var tool_h := HBoxContainer.new()
	tool_h.add_theme_constant_override("separation", 6)
	tool_h.alignment = BoxContainer.ALIGNMENT_BEGIN
	inp_v.add_child(tool_h)

	_shot_btn = Button.new()
	_shot_btn.text = "📷 Ảnh: Tắt"
	_shot_btn.custom_minimum_size = Vector2(0, 22)
	_style_micro_btn(_shot_btn, false)
	_shot_btn.pressed.connect(func() -> void:
		var next_on: bool = _shot_btn.text.find("Tắt") != -1
		set_screenshot_enabled(next_on)
		screenshot_toggled.emit(next_on)
	)
	tool_h.add_child(_shot_btn)

	_route_btn = Button.new()
	_route_btn.text = "🔓 Tự động"
	_route_btn.custom_minimum_size = Vector2(0, 22)
	_route_btn.tooltip_text = "Khóa chế độ gửi thẳng yêu cầu sửa code cho Carbon-High"
	_style_micro_btn(_route_btn, false)
	_route_btn.pressed.connect(func() -> void:
		_always_agent_mode = not _always_agent_mode
		_route_btn.text = "🔒 Sửa Code" if _always_agent_mode else "🔓 Tự động"
		_style_micro_btn(_route_btn, _always_agent_mode)
	)
	tool_h.add_child(_route_btn)

	_model_btn = Button.new()
	_model_btn.text = "⚡ CARBON-HIGH"
	_model_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_model_btn.alignment = HORIZONTAL_ALIGNMENT_RIGHT
	_model_btn.custom_minimum_size = Vector2(0, 22)
	_style_micro_btn(_model_btn, true)
	_model_btn.pressed.connect(func() -> void: model_cycled.emit())
	tool_h.add_child(_model_btn)

	var min_btn := Button.new()
	min_btn.text = "▭"
	min_btn.custom_minimum_size = Vector2(22, 22)
	min_btn.tooltip_text = "Thu gọn về biểu tượng bên phải ([Tab])"
	_style_micro_btn(min_btn, false)
	min_btn.pressed.connect(func() -> void: toggle_open(0))
	tool_h.add_child(min_btn)

	# Framed Companion Pixel Portrait right beside the Input Bar!
	var sb_av := StyleBoxFlat.new()
	sb_av.bg_color = Color(0.04, 0.05, 0.11, 0.96)
	sb_av.border_width_left = 1
	sb_av.border_width_right = 1
	sb_av.border_width_top = 1
	sb_av.border_width_bottom = 1
	sb_av.border_color = Color(0.28, 0.40, 0.66, 0.96)
	sb_av.content_margin_left = 2
	sb_av.content_margin_right = 2
	sb_av.content_margin_top = 2
	sb_av.content_margin_bottom = 2

	var av_frame := PanelContainer.new()
	av_frame.custom_minimum_size = Vector2(60, 78)
	av_frame.add_theme_stylebox_override("panel", sb_av)
	lower_h.add_child(av_frame)

	var av_wrap := Control.new()
	av_wrap.custom_minimum_size = Vector2(56, 72)
	av_frame.add_child(av_wrap)

	_open_avatar = TextureRect.new()
	_open_avatar.position = Vector2(0, 4)
	_open_avatar.size = Vector2(56, 64)
	_open_avatar.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_open_avatar.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_open_avatar.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_open_avatar.texture = _avatar_idle_tex
	av_wrap.add_child(_open_avatar)

	var av_btn := Button.new()
	av_btn.flat = true
	av_btn.focus_mode = Control.FOCUS_NONE
	av_btn.position = Vector2.ZERO
	av_btn.size = Vector2(56, 72)
	av_btn.tooltip_text = "Lumina — Trợ lý AI Carbon-High (Bấm để thu gọn)"
	av_btn.pressed.connect(func() -> void: toggle_open(0))
	av_wrap.add_child(av_btn)

	select_tab(0)


func _build_tab_chat() -> Control:
	var v := VBoxContainer.new()
	v.size_flags_vertical = Control.SIZE_EXPAND_FILL
	v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	v.add_theme_constant_override("separation", 6)

	# Clean conversational RichTextLabel feed
	_chat_log = RichTextLabel.new()
	_chat_log.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_chat_log.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_rtl(_chat_log, 12)
	v.add_child(_chat_log)

	# Real-Time Streaming Carbon-High Activity Card (visible while busy!)
	_stream_card = _make_panel("slot_selected")
	_stream_card.visible = false
	v.add_child(_stream_card)

	var sv := VBoxContainer.new()
	sv.add_theme_constant_override("separation", 3)
	_stream_card.add_child(sv)

	var sh := HBoxContainer.new()
	sh.add_theme_constant_override("separation", 6)
	sv.add_child(sh)

	_stream_hdr_lbl = Label.new()
	_stream_hdr_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_stream_hdr_lbl.clip_text = true
	_style_lbl(_stream_hdr_lbl, 10, Color("#ffe078"), true, 2)
	sh.add_child(_stream_hdr_lbl)

	var cancel_b := Button.new()
	cancel_b.text = "⏹ Hủy"
	cancel_b.custom_minimum_size = Vector2(56, 22)
	_style_pill_btn(cancel_b, 10, false)
	cancel_b.pressed.connect(func() -> void: cancel_requested.emit())
	sh.add_child(cancel_b)

	_stream_body_lbl = Label.new()
	_stream_body_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_stream_body_lbl, 10, Color("#d4f7ff"), false, 1)
	sv.add_child(_stream_body_lbl)

	# Dynamic Live Command Autocomplete Strip (appears while typing commands/items!)
	_suggest_row = HBoxContainer.new()
	_suggest_row.add_theme_constant_override("separation", 5)
	_suggest_row.visible = false
	v.add_child(_suggest_row)

	# Contextual Quick Command Pills (3 compact SIZE_EXPAND_FILL pills per row -> zero horizontal stretch!)
	var pill_rows: Array[Array] = [
		[
			["👹 Gọi Boss", "triệu hồi boss", false, false],
			["🎒 Lấy Items", "lấy items", false, false],
			["⚔ Đồ Cuối", "full đồ cuối", false, false],
		],
		[
			["🪨 2 Golem", "triệu hồi 2 golem", false, false],
			["📋 45 Items", "/items", false, false],
			["🔍 Chẩn Đoán", "Quan sát ảnh màn hình 3D và telemetry hiện tại, chẩn đoán đồ họa/ánh sáng/FPS và đề xuất cải tiến cụ thể.", true, true],
		],
	]
	for prow in pill_rows:
		var ph := HBoxContainer.new()
		ph.add_theme_constant_override("separation", 5)
		v.add_child(ph)
		for qs in prow:
			var qb := Button.new()
			qb.text = String(qs[0])
			qb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			qb.clip_text = true
			qb.custom_minimum_size = Vector2(0, 26)
			_style_pill_btn(qb, 10, false)
			var cmd_s: String = String(qs[1])
			var f_code: bool = bool(qs[2])
			var f_shot: bool = bool(qs[3])
			qb.pressed.connect(func() -> void: prompt_submitted.emit(cmd_s, f_code, f_shot))
			ph.add_child(qb)

	return v


func _build_tab_debug() -> Control:
	# Compact 416px-safe vertical Live Debug & Telemetry Inspector
	var v := VBoxContainer.new()
	v.size_flags_vertical = Control.SIZE_EXPAND_FILL
	v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	v.add_theme_constant_override("separation", 6)

	var tel_p: PanelContainer = _make_panel("input_box")
	v.add_child(tel_p)

	_telemetry_lbl = Label.new()
	_telemetry_lbl.text = "Đang đọc telemetry Godot 4.4..."
	_telemetry_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_telemetry_lbl, 10, Color("#baf5ff"), false, 1)
	tel_p.add_child(_telemetry_lbl)

	var g_toggles := GridContainer.new()
	g_toggles.columns = 2
	g_toggles.add_theme_constant_override("h_separation", 6)
	g_toggles.add_theme_constant_override("v_separation", 5)
	v.add_child(g_toggles)

	_btn_f3 = Button.new()
	_btn_f3.text = "[F3] HUD Nhỏ: TẮT"
	_btn_f3.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_btn_f3.custom_minimum_size = Vector2(0, 26)
	_style_pill_btn(_btn_f3, 10, false)
	_btn_f3.pressed.connect(func() -> void: debug_action_requested.emit("toggle_f3", true))
	g_toggles.add_child(_btn_f3)

	_btn_f4 = Button.new()
	_btn_f4.text = "[F4] Hitbox 3D: TẮT"
	_btn_f4.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_btn_f4.custom_minimum_size = Vector2(0, 26)
	_style_pill_btn(_btn_f4, 10, false)
	_btn_f4.pressed.connect(func() -> void: debug_action_requested.emit("toggle_gizmos", true))
	g_toggles.add_child(_btn_f4)

	_btn_draw_mode = Button.new()
	_btn_draw_mode.text = "GPU: CHUẨN PBR"
	_btn_draw_mode.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_btn_draw_mode.custom_minimum_size = Vector2(0, 26)
	_style_pill_btn(_btn_draw_mode, 10, false)
	_btn_draw_mode.pressed.connect(func() -> void: debug_action_requested.emit("cycle_draw_mode", true))
	g_toggles.add_child(_btn_draw_mode)

	_btn_freeze = Button.new()
	_btn_freeze.text = "Đóng Băng AI: TẮT"
	_btn_freeze.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_btn_freeze.custom_minimum_size = Vector2(0, 26)
	_style_pill_btn(_btn_freeze, 10, false)
	_btn_freeze.pressed.connect(func() -> void: debug_action_requested.emit("toggle_freeze_ai", true))
	g_toggles.add_child(_btn_freeze)

	# Time Scale + God Mode + Quick Heal Row
	var ts_row := HBoxContainer.new()
	ts_row.add_theme_constant_override("separation", 4)
	v.add_child(ts_row)
	for ts_val in [0.25, 0.5, 1.0, 2.0]:
		var tb := Button.new()
		tb.text = str(ts_val) + "×"
		tb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		tb.custom_minimum_size = Vector2(0, 24)
		_style_pill_btn(tb, 10, ts_val == 1.0)
		var v_cap: float = ts_val
		tb.pressed.connect(func() -> void: debug_action_requested.emit("set_time_scale", v_cap))
		ts_row.add_child(tb)

	_btn_god = Button.new()
	_btn_god.text = "Bất Tử: TẮT"
	_btn_god.custom_minimum_size = Vector2(88, 24)
	_style_pill_btn(_btn_god, 10, false)
	_btn_god.pressed.connect(func() -> void: debug_action_requested.emit("toggle_god", true))
	ts_row.add_child(_btn_god)

	var st_row := HBoxContainer.new()
	st_row.add_theme_constant_override("separation", 4)
	v.add_child(st_row)
	for spec in [["SPD-", "step_speed", -0.2], ["SPD+", "step_speed", 0.2], ["DMG+", "step_dmg", 0.5], ["Hồi Đầy", "heal_full", 1]]:
		var sb := Button.new()
		sb.text = String(spec[0])
		sb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		sb.custom_minimum_size = Vector2(0, 24)
		_style_pill_btn(sb, 10, false)
		var act_s: String = String(spec[1])
		var act_v: Variant = spec[2]
		sb.pressed.connect(func() -> void: debug_action_requested.emit(act_s, act_v))
		st_row.add_child(sb)

	# Godot Log Tail + 1-Click Send to Carbon-High
	var log_hdr := HBoxContainer.new()
	log_hdr.add_theme_constant_override("separation", 6)
	v.add_child(log_hdr)

	var lh_lbl := Label.new()
	lh_lbl.text = "LOG GODOT"
	lh_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(lh_lbl, 10, Color("#ffd97d"), true, 1)
	log_hdr.add_child(lh_lbl)

	var ref_log_b := Button.new()
	ref_log_b.text = "Đọc lại"
	ref_log_b.custom_minimum_size = Vector2(64, 24)
	_style_pill_btn(ref_log_b, 10, false)
	ref_log_b.pressed.connect(refresh_godot_logs)
	log_hdr.add_child(ref_log_b)

	var fix_log_b := Button.new()
	fix_log_b.text = "Gửi AI Sửa Lỗi"
	fix_log_b.custom_minimum_size = Vector2(118, 24)
	_style_pill_btn(fix_log_b, 10, true)
	fix_log_b.pressed.connect(func() -> void:
		select_tab(0)
		debug_action_requested.emit("send_logs_to_ai", true)
	)
	log_hdr.add_child(fix_log_b)

	var log_box: PanelContainer = _make_panel("input_box")
	log_box.size_flags_vertical = Control.SIZE_EXPAND_FILL
	v.add_child(log_box)

	_log_rtl = RichTextLabel.new()
	_log_rtl.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_log_rtl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_rtl(_log_rtl, 10)
	log_box.add_child(_log_rtl)
	return v


func _build_tab_update() -> Control:
	var v := VBoxContainer.new()
	v.size_flags_vertical = Control.SIZE_EXPAND_FILL
	v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	v.add_theme_constant_override("separation", 6)

	var act_row := HBoxContainer.new()
	act_row.add_theme_constant_override("separation", 5)
	v.add_child(act_row)

	_btn_auto_reload = Button.new()
	_btn_auto_reload.text = "Tự Nạp: BẬT"
	_btn_auto_reload.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_btn_auto_reload.custom_minimum_size = Vector2(0, 28)
	_style_pill_btn(_btn_auto_reload, 10, true)
	_btn_auto_reload.pressed.connect(func() -> void:
		var next_on: bool = _btn_auto_reload.text.find("TẮT") != -1
		set_auto_reload_enabled(next_on)
		auto_reload_toggled.emit(next_on)
	)
	act_row.add_child(_btn_auto_reload)

	_btn_manual_reload = Button.new()
	_btn_manual_reload.text = "Hot-Reload"
	_btn_manual_reload.custom_minimum_size = Vector2(96, 28)
	_style_pill_btn(_btn_manual_reload, 10, false)
	_btn_manual_reload.pressed.connect(func() -> void: manual_reload_requested.emit())
	act_row.add_child(_btn_manual_reload)

	var rb_latest := Button.new()
	rb_latest.text = "⏪ Hoàn Tác"
	rb_latest.custom_minimum_size = Vector2(98, 28)
	_style_pill_btn(rb_latest, 10, false)
	rb_latest.pressed.connect(func() -> void: rollback_requested.emit(""))
	act_row.add_child(rb_latest)

	var sub_lbl := Label.new()
	sub_lbl.text = "Lịch sử cập nhật & Checkpoint an toàn (1 click khôi phục):"
	sub_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(sub_lbl, 10, Color("#a8f0ff"), false, 1)
	v.add_child(sub_lbl)

	var scroll_p: PanelContainer = _make_panel("input_box")
	scroll_p.size_flags_vertical = Control.SIZE_EXPAND_FILL
	v.add_child(scroll_p)

	var sc := ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	scroll_p.add_child(sc)

	_ckpt_vbox = VBoxContainer.new()
	_ckpt_vbox.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_ckpt_vbox.add_theme_constant_override("separation", 5)
	sc.add_child(_ckpt_vbox)
	_rebuild_checkpoints_ui()
	return v


func _apply_window_geometry() -> void:
	# Right-Middle placement: sits cleanly below Top-Right Biome box (y<=108) and above Boss HP Bar (y>=806)!
	if _expanded:
		studio_root.offset_left = -660
		studio_root.offset_right = -14
		studio_root.offset_top = -316
		studio_root.offset_bottom = 310
	else:
		studio_root.offset_left = -496
		studio_root.offset_right = -14
		studio_root.offset_top = -306
		studio_root.offset_bottom = 274


func _toggle_expand() -> void:
	_expanded = not _expanded
	_expand_btn.text = "⤡" if _expanded else "⤢"
	_apply_window_geometry()


func _sync_avatar_visuals() -> void:
	var tex: Texture2D = _avatar_busy_tex if _ai_busy else _avatar_idle_tex
	if _dock_avatar != null:
		_dock_avatar.texture = tex
	if _open_avatar != null:
		_open_avatar.texture = tex
	if _dock_sub_lbl != null:
		_dock_sub_lbl.text = "đang sửa..." if _ai_busy else "chat AI"
		_dock_sub_lbl.add_theme_color_override("font_color", Color("#63ffaa") if _ai_busy else Color("#9eb0d6"))


func select_tab(idx: int) -> void:
	_active_tab = clampi(idx, 0, _tab_pages.size() - 1)
	for i in range(_tab_pages.size()):
		_tab_pages[i].visible = (i == _active_tab)
		_style_pill_btn(_tab_btns[i], 10, i == _active_tab)
	if _active_tab == 1:
		refresh_godot_logs()


func toggle_open(open_force: int = -1) -> void:
	if open_force == 0:
		_studio_open = false
	elif open_force == 1:
		_studio_open = true
	else:
		_studio_open = not _studio_open
	studio_root.visible = _studio_open
	if _dock_badge != null:
		_dock_badge.visible = not _studio_open
	if _studio_open and _active_tab == 0:
		_chat_input.grab_focus()
		_chat_input.caret_column = _chat_input.text.length()
	elif not _studio_open:
		_chat_input.release_focus()


func is_open() -> bool:
	return _studio_open


func set_mini_debug_enabled(v: bool) -> void:
	mini_debug_enabled = v
	mini_debug_panel.visible = v
	if _btn_f3 != null:
		_btn_f3.text = "[F3] HUD Nhỏ: " + ("BẬT" if v else "TẮT")
		_style_pill_btn(_btn_f3, 10, v)


func set_model_label(short_label: String) -> void:
	if _model_btn != null:
		_model_btn.text = "⚡ " + short_label
		_style_micro_btn(_model_btn, short_label == "CARBON-HIGH")


func set_screenshot_enabled(enabled: bool) -> void:
	if _shot_btn != null:
		_shot_btn.text = "📷 Ảnh: " + ("Bật" if enabled else "Tắt")
		_style_micro_btn(_shot_btn, enabled)


func set_auto_reload_enabled(enabled: bool) -> void:
	if _btn_auto_reload != null:
		_btn_auto_reload.text = "Tự Nạp: " + ("BẬT" if enabled else "TẮT")
		_style_pill_btn(_btn_auto_reload, 10, enabled)


func set_pending_reload_files(files: Array) -> void:
	if _btn_manual_reload == null:
		return
	if files.is_empty():
		_btn_manual_reload.text = "Hot-Reload"
		_style_pill_btn(_btn_manual_reload, 10, false)
	else:
		_btn_manual_reload.text = "Áp Dụng (" + str(files.size()) + ")"
		_style_pill_btn(_btn_manual_reload, 10, true)


func set_daemon_status(connected: bool, _mode_label: String, model_label: String) -> void:
	if _status_lbl == null:
		return
	var short_m: String = model_label.replace("Gemini 4 ", "").to_upper()
	_status_lbl.text = "● LUMINA · " + short_m + (" · TRỰC TUYẾN" if connected else " · NHANH")
	_status_lbl.add_theme_color_override("font_color", Color("#63ffaa") if connected else Color("#ffd97d"))


func update_agent_stream(stream: Dictionary) -> void:
	if _stream_card == null:
		return
	var active: bool = bool(stream.get("active", false))
	_ai_busy = active
	_sync_avatar_visuals()
	_stream_card.visible = active
	if not active:
		return
	var m_id: String = str(stream.get("actual_model", "gemini-4-carbon-high"))
	var sec: float = float(stream.get("elapsed_sec", 0.0))
	var steps: int = int(stream.get("step_count", 0))
	var in_tk: int = int(stream.get("input_tokens", 0))
	var out_tk: int = int(stream.get("output_tokens", 0))
	var tk_str: String = (" · " + str(in_tk / 1000) + "k/" + str(out_tk)) if (in_tk > 0 or out_tk > 0) else ""
	_stream_hdr_lbl.text = "⚡ " + m_id.to_upper() + " · " + str(snappedf(sec, 0.1)) + "s · B" + str(steps) + tk_str

	var body_parts: Array[String] = []
	var th: String = str(stream.get("latest_thinking", "")).strip_edges()
	if th != "":
		body_parts.append(th)
	var tools: Variant = stream.get("recent_tools", [])
	if tools is Array and not (tools as Array).is_empty():
		var t_strs: Array[String] = []
		for t_item in (tools as Array):
			t_strs.append(str(t_item))
		body_parts.append("Công cụ: " + " → ".join(t_strs))
	var mods: Variant = stream.get("modified_so_far", [])
	if mods is Array and not (mods as Array).is_empty():
		var m_strs: Array[String] = []
		for m_item in (mods as Array):
			m_strs.append(str(m_item).get_file())
		body_parts.append("File: " + ", ".join(m_strs))
	_stream_body_lbl.text = "\n".join(body_parts) if not body_parts.is_empty() else "Đang phân tích mã nguồn Godot 4.4..."


func update_checkpoints(ckpts: Array) -> void:
	_cached_checkpoints = ckpts.duplicate(true)
	_rebuild_checkpoints_ui()


func _rebuild_checkpoints_ui() -> void:
	if _ckpt_vbox == null:
		return
	for ch in _ckpt_vbox.get_children():
		ch.queue_free()
	if _cached_checkpoints.is_empty():
		var empty_l := Label.new()
		empty_l.text = "Chưa có bản cập nhật nào trong phiên. Mọi bản sửa từ Carbon-High sẽ tự sao lưu Checkpoint tại đây!"
		empty_l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		_style_lbl(empty_l, 10, Color("#98a6c4"), false, 1)
		_ckpt_vbox.add_child(empty_l)
		return

	for item_v in _cached_checkpoints:
		if not (item_v is Dictionary):
			continue
		var d: Dictionary = item_v
		var cid: String = str(d.get("id", ""))
		var row_p: PanelContainer = _make_panel("slot_normal")
		_ckpt_vbox.add_child(row_p)

		var h := HBoxContainer.new()
		h.add_theme_constant_override("separation", 6)
		row_p.add_child(h)

		var tv := VBoxContainer.new()
		tv.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		tv.add_theme_constant_override("separation", 2)
		h.add_child(tv)

		var head := Label.new()
		head.text = "[" + str(d.get("time_label", "")) + "] " + cid + " (" + str(d.get("duration_s", 0)) + "s)"
		_style_lbl(head, 10, Color("#ffe07d"), true, 1)
		tv.add_child(head)

		var pr := Label.new()
		pr.text = str(d.get("prompt", ""))
		pr.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		_style_lbl(pr, 10, Color("#e4f4ff"), false, 1)
		tv.add_child(pr)

		var diffs: Variant = d.get("diffs", [])
		if diffs is Array and not (diffs as Array).is_empty():
			var d_parts: Array[String] = []
			for df in (diffs as Array):
				if df is Dictionary:
					var dd: Dictionary = df
					var fn: String = str(dd.get("file", "")).get_file()
					if bool(dd.get("binary", false)):
						d_parts.append(fn)
					else:
						d_parts.append(fn + " (+" + str(int(dd.get("added", 0))) + "/-" + str(int(dd.get("removed", 0))) + ")")
			var dl := Label.new()
			dl.text = ", ".join(d_parts)
			dl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
			_style_lbl(dl, 9, Color("#7ef7d4"), false, 1)
			tv.add_child(dl)

		var rb := Button.new()
		rb.text = "⏪"
		rb.custom_minimum_size = Vector2(34, 28)
		rb.tooltip_text = "Khôi phục về checkpoint này"
		_style_pill_btn(rb, 11, false)
		var cap_cid: String = cid
		rb.pressed.connect(func() -> void: rollback_requested.emit(cap_cid))
		h.add_child(rb)


func refresh_debug_telemetry(t: Dictionary, hide_mini_for_craft: bool) -> void:
	mini_debug_panel.visible = mini_debug_enabled and (not hide_mini_for_craft)
	if mini_debug_panel.visible:
		_mini_debug_lbl.text = (
			"F3 | " + str(int(t.get("fps", 60))) + " FPS (" + str(snappedf(float(t.get("frame_ms", 16.6)), 0.1)) + "ms)"
			+ " | Draw: " + str(int(t.get("draw_calls", 0)))
			+ " | VRAM: " + str(int(t.get("vram_mb", 0))) + "MB"
			+ " | Pos: " + str(t.get("pos_str", "0,0,0"))
		)

	if not _studio_open or _active_tab != 1:
		return
	_telemetry_lbl.text = (
		"FPS: " + str(int(t.get("fps", 60))) + " (" + str(snappedf(float(t.get("frame_ms", 16.6)), 0.1)) + "ms)  ·  "
		+ "Draw: " + str(int(t.get("draw_calls", 0))) + "  ·  VRAM: " + str(int(t.get("vram_mb", 0))) + "MB\n"
		+ "Nodes: " + str(int(t.get("node_count", 0))) + "  ·  Quái: " + str(int(t.get("enemy_count", 0))) + "  ·  Đạn: " + str(int(t.get("proj_count", 0))) + "\n"
		+ "Hero: (" + str(t.get("pos_str", "")) + ")  ·  Cam: " + str(t.get("cam_label", "")) + " (" + str(int(t.get("cam_fov", 23))) + "°)\n"
		+ "Ngắm 3D: (" + str(t.get("aim_str", "")) + ")  ·  Time: " + str(snappedf(Engine.time_scale, 0.05)) + "×"
	)

	var giz_on: bool = bool(t.get("gizmos_on", false))
	_btn_f4.text = "[F4] Hitbox 3D: " + ("BẬT" if giz_on else "TẮT")
	_style_pill_btn(_btn_f4, 10, giz_on)

	_btn_draw_mode.text = "GPU: " + str(t.get("draw_mode_label", "CHUẨN PBR"))
	var frz: bool = bool(t.get("freeze_enemies", false))
	_btn_freeze.text = "Đóng Băng AI: " + ("BẬT" if frz else "TẮT")
	_style_pill_btn(_btn_freeze, 10, frz)

	var gm: bool = bool(t.get("god_mode", false))
	_btn_god.text = "Bất Tử: " + ("BẬT" if gm else "TẮT")
	_style_pill_btn(_btn_god, 10, gm)


func refresh_godot_logs() -> void:
	if _log_rtl == null:
		return
	var lines: Array[String] = LiveAiBridge.read_recent_godot_logs(18)
	_log_rtl.clear()
	if lines.is_empty():
		_log_rtl.append_text("[color=#98a6c4](Godot 4.4 đang chạy sạch 0 lỗi!)[/color]")
		return
	for ln in lines:
		var safe: String = ln.replace("[", "[lb]")
		if ln.find("ERROR") != -1 or ln.find("Parse Error") != -1 or ln.find("SCRIPT ERROR") != -1:
			_log_rtl.append_text("[color=#ff6b7d]" + safe + "[/color]\n")
		elif ln.find("WARNING") != -1:
			_log_rtl.append_text("[color=#ffd97d]" + safe + "[/color]\n")
		else:
			_log_rtl.append_text("[color=#cfe6ff]" + safe + "[/color]\n")


func append_chat_message(sender: String, text: String, kind: String = "system") -> void:
	_chat_history.append({"sender": sender, "text": text, "kind": kind})
	if _chat_history.size() > 36:
		_chat_history.remove_at(0)
	_render_chat_entry(sender, text, kind, _chat_history.size() > 1)


func _render_chat_entry(sender: String, text: String, kind: String, with_divider: bool) -> void:
	if _chat_log == null:
		return
	if with_divider:
		_chat_log.append_text("[color=#2a3758]──────────────────────────────────────[/color]\n")
	var safe_s: String = sender.replace("[", "[lb]")
	var safe_t: String = text.replace("[", "[lb]")
	if kind == "user":
		_chat_log.append_text("[color=#ffe38e][b]▸ Bạn:[/b] " + safe_t + "[/color]\n")
	elif kind == "command":
		_chat_log.append_text("[color=#5cf2ff][b]⚡ " + safe_s + "[/b][/color]\n[color=#dcfff0]" + safe_t + "[/color]\n")
	elif kind == "done":
		_chat_log.append_text("[color=#7ef7c4][b]" + safe_s + "[/b][/color]\n[color=#e6f4ff]" + safe_t + "[/color]\n")
	elif kind == "working":
		_chat_log.append_text("[color=#ffd466][b]" + safe_s + "[/b][/color] [color=#fff0c7]" + safe_t + "[/color]\n")
	elif kind == "error":
		_chat_log.append_text("[color=#ff7285][b]" + safe_s + "[/b][/color]\n[color=#ffd9de]" + safe_t + "[/color]\n")
	else:
		_chat_log.append_text("[color=#e2eeff]" + safe_t + "[/color]\n")


func export_chat_history() -> Array:
	return _chat_history.duplicate(true)


func import_chat_history(hist: Array) -> void:
	_chat_history.clear()
	if _chat_log != null:
		_chat_log.clear()
	for entry in hist:
		if entry is Dictionary:
			var d: Dictionary = entry
			append_chat_message(str(d.get("sender", "AI")), str(d.get("text", "")), str(d.get("kind", "system")))


func set_chat_input_preview(text: String) -> void:
	if _chat_input != null:
		_chat_input.text = text


func preview_input_with_suggestions(text: String) -> void:
	if _chat_input != null:
		_chat_input.text = text
	_on_chat_text_changed(text)


func _on_chat_text_changed(new_text: String) -> void:
	if _suggest_row == null:
		return
	for ch in _suggest_row.get_children():
		ch.queue_free()
	var sugs: Array[String] = LiveAiDirector.suggest_completions(new_text)
	_suggest_row.visible = not sugs.is_empty()
	for sg in sugs:
		var sb := Button.new()
		sb.text = "⚡ " + sg
		sb.tooltip_text = "Nhấn để chạy ngay: " + sg
		sb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		sb.clip_text = true
		sb.custom_minimum_size = Vector2(0, 24)
		_style_pill_btn(sb, 10, true)
		var cap_cmd: String = sg
		sb.pressed.connect(func() -> void:
			_chat_input.text = ""
			_on_chat_text_changed("")
			_record_prompt_history(cap_cmd)
			prompt_submitted.emit(cap_cmd, false, false)
			if _studio_open:
				_chat_input.grab_focus()
		)
		_suggest_row.add_child(sb)


func _record_prompt_history(txt: String) -> void:
	if _sent_prompts.is_empty() or _sent_prompts[_sent_prompts.size() - 1] != txt:
		_sent_prompts.append(txt)
		if _sent_prompts.size() > 25:
			_sent_prompts.remove_at(0)
	_hist_cursor = _sent_prompts.size()


func _on_chat_input_gui_event(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		if event.keycode == KEY_UP and not _sent_prompts.is_empty():
			_hist_cursor = maxi(0, _hist_cursor - 1)
			_chat_input.text = _sent_prompts[_hist_cursor]
			_chat_input.caret_column = _chat_input.text.length()
			accept_event()
		elif event.keycode == KEY_DOWN and not _sent_prompts.is_empty():
			_hist_cursor = mini(_sent_prompts.size(), _hist_cursor + 1)
			_chat_input.text = _sent_prompts[_hist_cursor] if _hist_cursor < _sent_prompts.size() else ""
			_chat_input.caret_column = _chat_input.text.length()
			accept_event()


func _on_input_submitted(text: String) -> void:
	var t: String = text.strip_edges()
	if t == "":
		return
	_record_prompt_history(t)
	_chat_input.text = ""
	_on_chat_text_changed("")
	prompt_submitted.emit(t, _always_agent_mode, false)
	if _studio_open:
		_chat_input.grab_focus()
