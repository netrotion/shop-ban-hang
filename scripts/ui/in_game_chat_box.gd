class_name InGameChatBox
extends Control

## Authentic Minecraft-Style Bottom-Left In-Game Chat Overlay ([ENTER] to open, [/] for slash commands).
## - Closed (passive) mode: hides input bar, shows up to 8 recent chat strips with dark translucent
##   background that stay solid for 5.5s, smoothly fade over 5.5s..7.0s, and disappear completely.
## - Open (typing) mode: scrollable 80-message history box + crisp bottom '>' LineEdit input bar +
##   compact 1-line '/' command hint strip shown ONLY while typing a slash command.
## - Dynamically shifts upward when the bottom Boss Health Bar is visible so it never overlaps HUD.

signal chat_submitted(raw_text: String)
signal chat_opened()
signal chat_closed()

const MAX_HISTORY: int = 80
const MAX_PASSIVE_LINES: int = 8
const MAX_SENT_HISTORY: int = 40
const FADE_START_SEC: float = 5.5
const FADE_END_SEC: float = 7.0
const CHAT_WIDTH: float = 486.0
const BASE_BOTTOM_OFFSET: float = -14.0
const BOSS_BOTTOM_OFFSET: float = -102.0
const BOX_HEIGHT: float = 266.0

var _is_open: bool = false
var _open_frame: int = -1
var _boss_lifted: bool = false
var _pending_open_text: String = ""

# Each entry: {"bbcode": String, "plain": String, "color": Color, "age": float}
var _messages: Array[Dictionary] = []
var _sent_history: Array[String] = []
var _sent_cursor: int = -1
var _draft_before_history: String = ""

var _root_vbox: VBoxContainer
var _passive_vbox: VBoxContainer
var _passive_rows: Array[PanelContainer] = []
var _passive_labels: Array[RichTextLabel] = []

var _history_panel: PanelContainer
var _history_scroll: ScrollContainer
var _history_vbox: VBoxContainer

var _hint_panel: PanelContainer
var _hint_label: Label

var _input_panel: PanelContainer
var _input_edit: LineEdit
var _input_key_hint: Label

var _sb_passive_row: StyleBoxFlat
var _sb_history_box: StyleBoxFlat
var _sb_hint_box: StyleBoxFlat
var _sb_input_box: StyleBoxFlat
var _sb_transparent: StyleBoxEmpty


func setup() -> void:
	name = "InGameChatBox"
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	set_anchors_preset(Control.PRESET_BOTTOM_LEFT)
	anchor_left = 0.0
	anchor_right = 0.0
	anchor_top = 1.0
	anchor_bottom = 1.0
	offset_left = 14.0
	offset_right = 14.0 + CHAT_WIDTH
	offset_bottom = BASE_BOTTOM_OFFSET
	offset_top = BASE_BOTTOM_OFFSET - BOX_HEIGHT

	_init_styles()
	_build_ui()
	_apply_open_visual_state(false)


func _init_styles() -> void:
	_sb_passive_row = StyleBoxFlat.new()
	_sb_passive_row.bg_color = Color(0.031, 0.039, 0.071, 0.56)
	_sb_passive_row.content_margin_left = 7.0
	_sb_passive_row.content_margin_right = 7.0
	_sb_passive_row.content_margin_top = 2.0
	_sb_passive_row.content_margin_bottom = 2.0

	_sb_history_box = StyleBoxFlat.new()
	_sb_history_box.bg_color = Color(0.031, 0.043, 0.078, 0.74)
	_sb_history_box.border_width_left = 1
	_sb_history_box.border_width_right = 1
	_sb_history_box.border_width_top = 1
	_sb_history_box.border_width_bottom = 1
	_sb_history_box.border_color = Color(0.45, 0.66, 0.88, 0.45)
	_sb_history_box.content_margin_left = 7.0
	_sb_history_box.content_margin_right = 6.0
	_sb_history_box.content_margin_top = 5.0
	_sb_history_box.content_margin_bottom = 5.0

	_sb_hint_box = StyleBoxFlat.new()
	_sb_hint_box.bg_color = Color(0.045, 0.070, 0.125, 0.88)
	_sb_hint_box.border_width_left = 1
	_sb_hint_box.border_width_right = 1
	_sb_hint_box.border_width_top = 1
	_sb_hint_box.border_color = Color(0.55, 0.85, 1.0, 0.50)
	_sb_hint_box.content_margin_left = 8.0
	_sb_hint_box.content_margin_right = 8.0
	_sb_hint_box.content_margin_top = 3.0
	_sb_hint_box.content_margin_bottom = 3.0

	_sb_input_box = StyleBoxFlat.new()
	_sb_input_box.bg_color = Color(0.024, 0.032, 0.060, 0.88)
	_sb_input_box.border_width_left = 2
	_sb_input_box.border_width_right = 2
	_sb_input_box.border_width_top = 2
	_sb_input_box.border_width_bottom = 2
	_sb_input_box.border_color = Color(0.50, 0.88, 1.0, 0.78)
	_sb_input_box.content_margin_left = 8.0
	_sb_input_box.content_margin_right = 8.0
	_sb_input_box.content_margin_top = 3.0
	_sb_input_box.content_margin_bottom = 3.0

	_sb_transparent = StyleBoxEmpty.new()


func _build_ui() -> void:
	_root_vbox = VBoxContainer.new()
	_root_vbox.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root_vbox.alignment = BoxContainer.ALIGNMENT_END
	_root_vbox.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_root_vbox.add_theme_constant_override("separation", 2)
	add_child(_root_vbox)

	# 1) Passive (Closed-mode) Fading Strips (up to 8 recent lines)
	_passive_vbox = VBoxContainer.new()
	_passive_vbox.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_passive_vbox.add_theme_constant_override("separation", 1)
	_root_vbox.add_child(_passive_vbox)

	for _i in range(MAX_PASSIVE_LINES):
		var row_p := PanelContainer.new()
		row_p.mouse_filter = Control.MOUSE_FILTER_IGNORE
		row_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		row_p.add_theme_stylebox_override("panel", _sb_passive_row)
		row_p.visible = false
		_passive_vbox.add_child(row_p)

		var rtl := _make_chat_rtl()
		row_p.add_child(rtl)
		_passive_rows.append(row_p)
		_passive_labels.append(rtl)

	# 2) Open-Mode Scrollable Chat History Box
	_history_panel = PanelContainer.new()
	_history_panel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_history_panel.custom_minimum_size = Vector2(CHAT_WIDTH, 192.0)
	_history_panel.add_theme_stylebox_override("panel", _sb_history_box)
	_root_vbox.add_child(_history_panel)

	_history_scroll = ScrollContainer.new()
	_history_scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	_history_scroll.vertical_scroll_mode = ScrollContainer.SCROLL_MODE_AUTO
	_history_scroll.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_history_scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_history_panel.add_child(_history_scroll)

	_history_vbox = VBoxContainer.new()
	_history_vbox.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_history_vbox.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_history_vbox.alignment = BoxContainer.ALIGNMENT_END
	_history_vbox.add_theme_constant_override("separation", 2)
	_history_scroll.add_child(_history_vbox)

	# 3) Compact 1-Line '/' Command Hint Strip (hidden unless typing '/')
	_hint_panel = PanelContainer.new()
	_hint_panel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_hint_panel.add_theme_stylebox_override("panel", _sb_hint_box)
	_hint_panel.visible = false
	_root_vbox.add_child(_hint_panel)

	_hint_label = Label.new()
	_hint_label.clip_text = true
	_style_label(_hint_label, 10, Color("#8ce8ff"), false)
	_hint_panel.add_child(_hint_label)

	# 4) Open-Mode Bottom Input Bar ('>' + LineEdit + Keycap Hint)
	_input_panel = PanelContainer.new()
	_input_panel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_input_panel.custom_minimum_size = Vector2(CHAT_WIDTH, 32.0)
	_input_panel.add_theme_stylebox_override("panel", _sb_input_box)
	_root_vbox.add_child(_input_panel)

	var in_row := HBoxContainer.new()
	in_row.add_theme_constant_override("separation", 6)
	_input_panel.add_child(in_row)

	var chevron := Label.new()
	chevron.text = ">"
	_style_label(chevron, 12, Color("#6ee8ff"), true)
	in_row.add_child(chevron)

	_input_edit = LineEdit.new()
	_input_edit.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_input_edit.placeholder_text = "Nhập tin nhắn hoặc /lệnh... ([Enter] Gửi · [Esc] Đóng)"
	_input_edit.max_length = 220
	_input_edit.caret_blink = true
	_input_edit.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(12, false)
	_input_edit.add_theme_font_override("font", picked["font"] as Font)
	_input_edit.add_theme_font_size_override("font_size", int(picked["size"]))
	_input_edit.add_theme_color_override("font_color", Color("#ffffff"))
	_input_edit.add_theme_color_override("font_placeholder_color", Color("#8594b0"))
	_input_edit.add_theme_color_override("caret_color", Color("#78f0ff"))
	_input_edit.add_theme_color_override("selection_color", Color(0.32, 0.65, 0.92, 0.55))
	_input_edit.add_theme_constant_override("outline_size", 2)
	_input_edit.add_theme_color_override("font_outline_color", Color(0.04, 0.04, 0.08, 0.98))
	_input_edit.add_theme_stylebox_override("normal", _sb_transparent)
	_input_edit.add_theme_stylebox_override("focus", _sb_transparent)
	_input_edit.add_theme_stylebox_override("read_only", _sb_transparent)
	_input_edit.text_submitted.connect(_on_input_submitted)
	_input_edit.text_changed.connect(_on_input_text_changed)
	_input_edit.gui_input.connect(_on_input_gui_input)
	in_row.add_child(_input_edit)

	_input_key_hint = Label.new()
	_input_key_hint.text = "[↵ GỬI]"
	_style_label(_input_key_hint, 10, Color("#a8c4e0"), true)
	in_row.add_child(_input_key_hint)


func _make_chat_rtl() -> RichTextLabel:
	var rtl := RichTextLabel.new()
	rtl.bbcode_enabled = true
	rtl.fit_content = true
	rtl.scroll_active = false
	rtl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	rtl.mouse_filter = Control.MOUSE_FILTER_IGNORE
	rtl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	rtl.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var picked_r: Dictionary = PixelFont.pick_hud_font_and_size(12, false)
	var picked_b: Dictionary = PixelFont.pick_hud_font_and_size(12, true)
	rtl.add_theme_font_override("normal_font", picked_r["font"] as Font)
	rtl.add_theme_font_override("bold_font", picked_b["font"] as Font)
	rtl.add_theme_font_size_override("normal_font_size", int(picked_r["size"]))
	rtl.add_theme_font_size_override("bold_font_size", int(picked_b["size"]))
	rtl.add_theme_color_override("default_color", Color("#f6f8ff"))
	rtl.add_theme_constant_override("outline_size", 2)
	rtl.add_theme_color_override("font_outline_color", Color(0.04, 0.04, 0.08, 0.98))
	return rtl


func _style_label(lbl: Label, font_sz: int, col: Color, bold: bool) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(font_sz, bold)
	var snapped_sz: int = int(picked["size"])
	lbl.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	lbl.add_theme_font_override("font", picked["font"] as Font)
	lbl.add_theme_font_size_override("font_size", snapped_sz)
	lbl.add_theme_color_override("font_color", col)
	lbl.add_theme_constant_override("outline_size", 2 if snapped_sz <= 10 else 3)
	lbl.add_theme_color_override("font_outline_color", Color(0.04, 0.04, 0.08, 0.98))


func is_chat_open() -> bool:
	return _is_open


func open_chat(initial_text: String = "") -> void:
	if _is_open:
		if initial_text != "":
			_input_edit.text = initial_text
			_input_edit.caret_column = initial_text.length()
			_update_slash_hint(initial_text)
		_input_edit.grab_focus()
		return
	_is_open = true
	_open_frame = Engine.get_process_frames()
	_sent_cursor = -1
	_draft_before_history = ""
	_pending_open_text = initial_text
	_apply_open_visual_state(true)
	call_deferred("_deferred_focus_input")
	chat_opened.emit()


func _deferred_focus_input() -> void:
	if not _is_open or _input_edit == null:
		return
	_input_edit.text = _pending_open_text
	_input_edit.grab_focus()
	_input_edit.caret_column = _pending_open_text.length()
	_update_slash_hint(_pending_open_text)
	_scroll_history_to_bottom()


func close_chat() -> void:
	if not _is_open:
		return
	_is_open = false
	_sent_cursor = -1
	_draft_before_history = ""
	if _input_edit != null:
		_input_edit.text = ""
		_input_edit.release_focus()
	_apply_open_visual_state(false)
	_refresh_passive_rows()
	chat_closed.emit()


func toggle_chat(initial_text: String = "") -> void:
	if _is_open:
		close_chat()
	else:
		open_chat(initial_text)


func set_qa_preview_text(text: String) -> void:
	_pending_open_text = text
	if _input_edit == null:
		return
	_input_edit.text = text
	_input_edit.caret_column = text.length()
	_update_slash_hint(text)


func add_player_chat(sender_name: String, body: String, name_color_hex: String = "#7ceeff", custom_age: float = 0.0) -> void:
	var safe_name: String = _escape_bbcode(sender_name)
	var safe_body: String = _escape_bbcode(body)
	var bb: String = "[color=%s]<%s>[/color] [color=#f6f8ff]%s[/color]" % [name_color_hex, safe_name, safe_body]
	_push_entry(bb, "<%s> %s" % [sender_name, body], Color("#f6f8ff"), custom_age)


func add_emote(sender_name: String, action_text: String, custom_age: float = 0.0) -> void:
	var safe_name: String = _escape_bbcode(sender_name)
	var safe_act: String = _escape_bbcode(action_text)
	var bb: String = "[color=#e0b8ff]* %s %s[/color]" % [safe_name, safe_act]
	_push_entry(bb, "* %s %s" % [sender_name, action_text], Color("#e0b8ff"), custom_age)


func add_system_message(text: String, color: Color = Color("#ffe082"), custom_age: float = 0.0) -> void:
	var safe_txt: String = _escape_bbcode(text)
	var hex_c: String = "#" + color.to_html(false)
	var bb: String = "[color=%s]%s[/color]" % [hex_c, safe_txt]
	_push_entry(bb, text, color, custom_age)


func clear_messages() -> void:
	_messages.clear()
	if _history_vbox != null:
		for ch in _history_vbox.get_children():
			ch.queue_free()
	for r in _passive_rows:
		r.visible = false
	if _passive_vbox != null:
		_passive_vbox.visible = false


func tick_chat(delta: float, boss_bar_visible: bool, qa_freeze_fade: bool = false) -> void:
	if boss_bar_visible != _boss_lifted:
		_boss_lifted = boss_bar_visible
		var b_off: float = BOSS_BOTTOM_OFFSET if _boss_lifted else BASE_BOTTOM_OFFSET
		offset_bottom = b_off
		offset_top = b_off - BOX_HEIGHT

	if not qa_freeze_fade and not _messages.is_empty():
		for m in _messages:
			if float(m["age"]) < FADE_END_SEC + 0.5:
				m["age"] = float(m["age"]) + delta

	if not _is_open:
		_refresh_passive_rows()


func _push_entry(bbcode_txt: String, plain_txt: String, color: Color, custom_age: float = 0.0) -> void:
	_messages.append({
		"bbcode": bbcode_txt,
		"plain": plain_txt,
		"color": color,
		"age": custom_age,
	})
	while _messages.size() > MAX_HISTORY:
		_messages.remove_at(0)
		if _history_vbox != null and _history_vbox.get_child_count() > 0:
			_history_vbox.get_child(0).queue_free()

	if _history_vbox != null:
		var rtl := _make_chat_rtl()
		rtl.text = bbcode_txt
		_history_vbox.add_child(rtl)
		if _is_open:
			call_deferred("_scroll_history_to_bottom")
	if not _is_open:
		_refresh_passive_rows()


func _apply_open_visual_state(open_now: bool) -> void:
	if _history_panel != null:
		_history_panel.visible = open_now
	if _input_panel != null:
		_input_panel.visible = open_now
	if _hint_panel != null:
		_hint_panel.visible = open_now and (_input_edit != null and _input_edit.text.begins_with("/"))
	if _passive_vbox != null:
		_passive_vbox.visible = not open_now


func _refresh_passive_rows() -> void:
	if _passive_vbox == null or _is_open:
		return
	var active: Array[Dictionary] = []
	var start_i: int = maxi(0, _messages.size() - MAX_PASSIVE_LINES)
	for i in range(start_i, _messages.size()):
		var m: Dictionary = _messages[i]
		if float(m["age"]) < FADE_END_SEC:
			active.append(m)

	_passive_vbox.visible = not active.is_empty()
	for idx in range(MAX_PASSIVE_LINES):
		var row_p: PanelContainer = _passive_rows[idx]
		if idx < active.size():
			var m: Dictionary = active[idx]
			var age: float = float(m["age"])
			var alpha: float = 1.0
			if age > FADE_START_SEC:
				alpha = clampf(1.0 - (age - FADE_START_SEC) / (FADE_END_SEC - FADE_START_SEC), 0.0, 1.0)
			row_p.visible = alpha > 0.01
			row_p.modulate.a = alpha
			var rtl: RichTextLabel = _passive_labels[idx]
			if rtl.text != String(m["bbcode"]):
				rtl.text = String(m["bbcode"])
		else:
			row_p.visible = false


func _scroll_history_to_bottom() -> void:
	if _history_scroll == null:
		return
	var sb: VScrollBar = _history_scroll.get_v_scroll_bar()
	if sb != null:
		_history_scroll.scroll_vertical = int(sb.max_value) + 64


func _update_slash_hint(text: String) -> void:
	if _hint_panel == null or _hint_label == null:
		return
	if _is_open and text.begins_with("/"):
		_hint_label.text = GameChatCommands.get_command_hint(text)
		_hint_panel.visible = true
		if _input_key_hint != null:
			_input_key_hint.text = "[Tab] GỢI Ý"
	else:
		_hint_panel.visible = false
		if _input_key_hint != null:
			_input_key_hint.text = "[↵ GỬI]"


func _on_input_text_changed(new_text: String) -> void:
	_update_slash_hint(new_text)


func _on_input_submitted(new_text: String) -> void:
	# Guard against the opening [Enter] keypress immediately submitting on the same frame!
	if Engine.get_process_frames() <= _open_frame:
		return
	var trimmed: String = new_text.strip_edges()
	close_chat()
	if trimmed == "":
		return
	if _sent_history.is_empty() or _sent_history[_sent_history.size() - 1] != trimmed:
		_sent_history.append(trimmed)
		if _sent_history.size() > MAX_SENT_HISTORY:
			_sent_history.remove_at(0)
	chat_submitted.emit(trimmed)


func _on_input_gui_input(event: InputEvent) -> void:
	if not _is_open or not (event is InputEventKey):
		return
	var ke: InputEventKey = event as InputEventKey
	if not ke.pressed:
		return
	match ke.keycode:
		KEY_ESCAPE:
			_input_edit.accept_event()
			close_chat()
		KEY_UP:
			_input_edit.accept_event()
			if _sent_history.is_empty():
				return
			if _sent_cursor == -1:
				_draft_before_history = _input_edit.text
				_sent_cursor = _sent_history.size() - 1
			elif _sent_cursor > 0:
				_sent_cursor -= 1
			_input_edit.text = _sent_history[_sent_cursor]
			_input_edit.caret_column = _input_edit.text.length()
			_update_slash_hint(_input_edit.text)
		KEY_DOWN:
			_input_edit.accept_event()
			if _sent_cursor == -1:
				return
			if _sent_cursor < _sent_history.size() - 1:
				_sent_cursor += 1
				_input_edit.text = _sent_history[_sent_cursor]
			else:
				_sent_cursor = -1
				_input_edit.text = _draft_before_history
			_input_edit.caret_column = _input_edit.text.length()
			_update_slash_hint(_input_edit.text)
		KEY_TAB:
			_input_edit.accept_event()
			if _input_edit.text.begins_with("/"):
				var completed: String = GameChatCommands.complete_slash_input(_input_edit.text)
				_input_edit.text = completed
				_input_edit.caret_column = completed.length()
				_update_slash_hint(completed)


static func _escape_bbcode(s: String) -> String:
	return s.replace("[", "[lb]")
