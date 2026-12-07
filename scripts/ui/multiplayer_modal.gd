class_name MultiplayerModal
extends PanelContainer

## Pixel Low-Poly 9-Slice Multiplayer Lobby & Co-op Boss Raid Scaling Panel ([U]).
## Combines:
##   1) Instant 1P..6P Co-op Raid Party Controls (zero setup, instant multi-target Boss testing!)
##   2) Real Godot 4 ENet LAN/Localhost Host & Join Controls (UDP :7777)
##   3) Live Calculated Boss Scaling & Multi-Target Adaptation Telemetry!

signal set_party_size_requested(total_players: int)
signal add_hunter_requested()
signal remove_hunter_requested()
signal host_lan_requested(port: int, player_name: String)
signal join_lan_requested(ip: String, port: int, player_name: String)
signal disconnect_lan_requested()
signal closed()

var _sb_panel_slate: StyleBoxTexture
var _sb_panel_midnight: StyleBoxTexture
var _sb_btn_normal: StyleBoxTexture
var _sb_btn_hover: StyleBoxTexture
var _sb_btn_ai: StyleBoxTexture
var _sb_input_box: StyleBoxTexture

var _ip_edit: LineEdit
var _port_edit: LineEdit
var _name_edit: LineEdit
var _status_lbl: Label
var _scaling_summary_lbl: Label
var _adapt_details_lbl: Label
var _roster_lbl: Label


func setup(
	sb_slate: StyleBoxTexture,
	sb_midnight: StyleBoxTexture,
	sb_btn: StyleBoxTexture,
	sb_btn_hover: StyleBoxTexture,
	sb_btn_ai: StyleBoxTexture,
	sb_input: StyleBoxTexture
) -> void:
	_sb_panel_slate = sb_slate
	_sb_panel_midnight = sb_midnight
	_sb_btn_normal = sb_btn
	_sb_btn_hover = sb_btn_hover
	_sb_btn_ai = sb_btn_ai
	_sb_input_box = sb_input

	anchor_left = 0.5
	anchor_right = 0.5
	anchor_top = 0.5
	anchor_bottom = 0.5
	offset_left = -388
	offset_right = 388
	offset_top = -268
	offset_bottom = 268
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	add_theme_stylebox_override("panel", _sb_panel_slate)
	visible = false

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 10)
	add_child(vb)

	# 1. Header
	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 8)
	vb.add_child(hdr)

	var title := Label.new()
	title.text = "MULTIPLAYER LAN & TỔ ĐỘI CO-OP SĂN BOSS [U]"
	title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(title, 15, Color("#ffe38a"), true, 3)
	hdr.add_child(title)

	var close_btn := Button.new()
	close_btn.text = "ĐÓNG [ESC]"
	close_btn.custom_minimum_size = Vector2(96, 28)
	_style_btn(close_btn, 11, false)
	close_btn.pressed.connect(close_modal)
	hdr.add_child(close_btn)

	# 2. Section 1: Instant 1..6P Co-op Raid Party
	var sec1_box := PanelContainer.new()
	sec1_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sec1_box.add_theme_stylebox_override("panel", _sb_panel_midnight)
	vb.add_child(sec1_box)

	var s1_v := VBoxContainer.new()
	s1_v.add_theme_constant_override("separation", 7)
	sec1_box.add_child(s1_v)

	var s1_t := Label.new()
	s1_t.text = "1) TỔ ĐỘI CO-OP RAID NHANH (1–6 NGƯỜI CHƠI — TEST NGAY BOSS ĐA MỤC TIÊU):"
	_style_lbl(s1_t, 11, Color("#7ef2ff"), true, 2)
	s1_v.add_child(s1_t)

	var preset_row := HBoxContainer.new()
	preset_row.add_theme_constant_override("separation", 8)
	s1_v.add_child(preset_row)

	for pair in [[1, "1P (Solo)"], [2, "2P Co-op"], [3, "3P Co-op"], [4, "4P Raid Chuẩn"]]:
		var cnt_v: int = int(pair[0])
		var lbl_v: String = String(pair[1])
		var pb := Button.new()
		pb.text = lbl_v
		pb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		pb.custom_minimum_size = Vector2(0, 32)
		_style_btn(pb, 11, cnt_v == 4)
		pb.pressed.connect(func() -> void: set_party_size_requested.emit(cnt_v))
		preset_row.add_child(pb)

	var add_b := Button.new()
	add_b.text = "+ Thêm"
	add_b.custom_minimum_size = Vector2(78, 32)
	_style_btn(add_b, 11, false)
	add_b.pressed.connect(func() -> void: add_hunter_requested.emit())
	preset_row.add_child(add_b)

	var rem_b := Button.new()
	rem_b.text = "- Bớt"
	rem_b.custom_minimum_size = Vector2(68, 32)
	_style_btn(rem_b, 11, false)
	rem_b.pressed.connect(func() -> void: remove_hunter_requested.emit())
	preset_row.add_child(rem_b)

	_roster_lbl = Label.new()
	_roster_lbl.text = "Đội hình hiện tại: [P1] Bạn (Solo)"
	_roster_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_roster_lbl, 10, Color("#d4e8ff"), false, 2)
	s1_v.add_child(_roster_lbl)

	# 3. Section 2: Real ENet LAN / Localhost Networking
	var sec2_box := PanelContainer.new()
	sec2_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sec2_box.add_theme_stylebox_override("panel", _sb_panel_midnight)
	vb.add_child(sec2_box)

	var s2_v := VBoxContainer.new()
	s2_v.add_theme_constant_override("separation", 7)
	sec2_box.add_child(s2_v)

	var s2_t := Label.new()
	s2_t.text = "2) KẾT NỐI MẠNG LAN / NHIỀU CỬA SỔ GAME (GODOT ENET UDP):"
	_style_lbl(s2_t, 11, Color("#ffe38a"), true, 2)
	s2_v.add_child(s2_t)

	var net_row := HBoxContainer.new()
	net_row.add_theme_constant_override("separation", 8)
	s2_v.add_child(net_row)

	var ip_lbl := Label.new()
	ip_lbl.text = "IP:"
	_style_lbl(ip_lbl, 11, Color("#cfd6ef"), true, 2)
	net_row.add_child(ip_lbl)

	_ip_edit = LineEdit.new()
	_ip_edit.text = "127.0.0.1"
	_ip_edit.custom_minimum_size = Vector2(124, 30)
	_style_edit(_ip_edit)
	net_row.add_child(_ip_edit)

	var port_lbl := Label.new()
	port_lbl.text = "Cổng:"
	_style_lbl(port_lbl, 11, Color("#cfd6ef"), true, 2)
	net_row.add_child(port_lbl)

	_port_edit = LineEdit.new()
	_port_edit.text = "7777"
	_port_edit.custom_minimum_size = Vector2(68, 30)
	_style_edit(_port_edit)
	net_row.add_child(_port_edit)

	var name_lbl := Label.new()
	name_lbl.text = "Tên:"
	_style_lbl(name_lbl, 11, Color("#cfd6ef"), true, 2)
	net_row.add_child(name_lbl)

	_name_edit = LineEdit.new()
	_name_edit.text = "Thợ Săn Aether"
	_name_edit.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_name_edit.custom_minimum_size = Vector2(140, 30)
	_style_edit(_name_edit)
	net_row.add_child(_name_edit)

	var net_btns := HBoxContainer.new()
	net_btns.add_theme_constant_override("separation", 8)
	s2_v.add_child(net_btns)

	var host_b := Button.new()
	host_b.text = "TẠO PHÒNG LAN (HOST)"
	host_b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	host_b.custom_minimum_size = Vector2(0, 32)
	_style_btn(host_b, 11, true)
	host_b.pressed.connect(func() -> void:
		var p_i: int = clampi(int(_port_edit.text.to_int()), 1024, 65535)
		host_lan_requested.emit(p_i, _name_edit.text)
	)
	net_btns.add_child(host_b)

	var join_b := Button.new()
	join_b.text = "VÀO PHÒNG LAN (JOIN)"
	join_b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	join_b.custom_minimum_size = Vector2(0, 32)
	_style_btn(join_b, 11, false)
	join_b.pressed.connect(func() -> void:
		var p_i: int = clampi(int(_port_edit.text.to_int()), 1024, 65535)
		join_lan_requested.emit(_ip_edit.text, p_i, _name_edit.text)
	)
	net_btns.add_child(join_b)

	var disc_b := Button.new()
	disc_b.text = "NGẮT MẠNG"
	disc_b.custom_minimum_size = Vector2(114, 32)
	_style_btn(disc_b, 11, false)
	disc_b.add_theme_color_override("font_color", Color("#ffb4b8"))
	disc_b.pressed.connect(func() -> void: disconnect_lan_requested.emit())
	net_btns.add_child(disc_b)

	_status_lbl = Label.new()
	_status_lbl.text = "Trạng thái mạng: Offline (Chơi đơn / Tổ đội Co-op nội bộ)"
	_status_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_status_lbl, 10, Color("#9af5b8"), false, 2)
	s2_v.add_child(_status_lbl)

	# 4. Section 3: Live Boss Scaling & Multi-Target Adaptation Telemetry
	var sec3_box := PanelContainer.new()
	sec3_box.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sec3_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sec3_box.add_theme_stylebox_override("panel", _sb_panel_midnight)
	vb.add_child(sec3_box)

	var s3_v := VBoxContainer.new()
	s3_v.add_theme_constant_override("separation", 6)
	sec3_box.add_child(s3_v)

	var s3_t := Label.new()
	s3_t.text = "3) TỰ ĐỘNG TĂNG SỨC MẠNH & THÍCH NGHI CHIÊU BOSS ĐA MỤC TIÊU:"
	_style_lbl(s3_t, 11, Color("#ff98b2"), true, 2)
	s3_v.add_child(s3_t)

	_scaling_summary_lbl = Label.new()
	_scaling_summary_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_scaling_summary_lbl, 12, Color("#ffe38a"), true, 2)
	s3_v.add_child(_scaling_summary_lbl)

	_adapt_details_lbl = Label.new()
	_adapt_details_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_adapt_details_lbl, 10, Color("#d4e4f7"), false, 2)
	s3_v.add_child(_adapt_details_lbl)


func open_modal(session: MultiplayerSession) -> void:
	visible = true
	refresh_from_session(session)


func close_modal() -> void:
	visible = false
	closed.emit()


func refresh_from_session(session: MultiplayerSession) -> void:
	if session == null:
		return
	var n: int = session.get_total_party_count()
	var hp_m: float = BossBase.calc_hp_mult(n)
	var dmg_m: float = BossBase.calc_dmg_mult(n)
	var pace_m: float = BossBase.calc_pace_mult(n)
	var pace_pct: int = int(round((1.0 / maxf(0.5, pace_m) - 1.0) * 100.0))

	if _status_lbl != null:
		_status_lbl.text = "Trạng thái mạng: " + session.network_status

	var names: Array[String] = ["[P1] " + session.local_player_name]
	for pp in session.get_all_peers():
		var tag_net: String = "Co-op AI" if pp.is_bot else "LAN"
		names.append("[P" + str(pp.slot_number) + "] " + pp.display_name + " (" + tag_net + ")")
	if _roster_lbl != null:
		_roster_lbl.text = "Đội hình (" + str(n) + " Người): " + "  ·  ".join(names)

	if _scaling_summary_lbl != null:
		var mal_hp: int = int(round(1500.0 * hp_m))
		_scaling_summary_lbl.text = (
			"Quy mô: " + str(n) + " Người Chơi  |  Máu Boss: ×" + String.num(hp_m, 2)
			+ " (Malakor " + str(mal_hp) + " HP)  |  Sát thương: ×" + String.num(dmg_m, 2)
			+ "  |  Tốc chiêu: +" + str(pace_pct) + "%  |  Loot: ×" + str(n)
		)

	if _adapt_details_lbl != null:
		if n <= 1:
			_adapt_details_lbl.text = (
				"• Chế độ Solo (1P): Boss dùng chỉ số chuẩn ×1.00 và nhắm đơn mục tiêu.\n"
				+ "• Chọn 2P–4P ở trên hoặc kết nối LAN để kích hoạt ngay Boss Đa Mục Tiêu & Hồi Sinh Tổ Đội 4.5s!"
			)
		else:
			_adapt_details_lbl.text = (
				"• [BẬT] Mưa Trụ / Vòng Nguy Hiểm Đồng Loạt: Mọi người chơi đều bị khóa vòng đỏ & trụ nổ cùng lúc!\n"
				+ "• [BẬT] Chuỗi Xung Kích & Nhảy Bổ Đổi Mục Tiêu: Boss khóa lần lượt P1 → P2 → P3 → P4 theo chuỗi!\n"
				+ "• [BẬT] Quạt Sóng Kiếm / Xoáy Đạn Đa Hướng + Dịch Chuyển Ám Tập Hậu Tuyến (nhắm xạ thủ đứng xa nhất)!\n"
				+ "• [BẬT] Hồi Sinh Tổ Đội 4.5s: Boss chỉ rút lui khi toàn đội cùng gục; hạ Boss rơi ×" + str(n) + " chiến lợi phẩm!"
			)


func _style_lbl(lbl: Label, font_sz: int, col: Color, bold: bool = false, outline_px: int = 2) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(font_sz, bold)
	var snapped_font: Font = picked["font"] as Font
	var snapped_sz: int = int(picked["size"])
	lbl.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	lbl.add_theme_font_override("font", snapped_font)
	lbl.add_theme_font_size_override("font_size", snapped_sz)
	lbl.add_theme_color_override("font_color", col)
	lbl.add_theme_constant_override("outline_size", mini(outline_px, 3))
	lbl.add_theme_color_override("font_outline_color", Color(0.05, 0.04, 0.09, 0.98))


func _style_btn(btn: Button, font_sz: int = 11, is_ai: bool = false) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(font_sz, true)
	var snapped_font: Font = picked["font"] as Font
	var snapped_sz: int = int(picked["size"])
	btn.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	btn.focus_mode = Control.FOCUS_NONE
	btn.add_theme_font_override("font", snapped_font)
	btn.add_theme_font_size_override("font_size", snapped_sz)
	btn.add_theme_color_override("font_color", Color("#e6fbff") if is_ai else Color("#fff4d6"))
	btn.add_theme_color_override("font_hover_color", Color("#ffffff"))
	btn.add_theme_constant_override("outline_size", 2)
	btn.add_theme_color_override("font_outline_color", Color(0.05, 0.04, 0.09, 0.98))
	btn.add_theme_stylebox_override("normal", _sb_btn_ai if is_ai else _sb_btn_normal)
	btn.add_theme_stylebox_override("hover", _sb_btn_hover)
	btn.add_theme_stylebox_override("pressed", _sb_btn_hover)


func _style_edit(ed: LineEdit) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(11, false)
	ed.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	ed.add_theme_font_override("font", picked["font"] as Font)
	ed.add_theme_font_size_override("font_size", int(picked["size"]))
	ed.add_theme_color_override("font_color", Color("#eef7ff"))
	ed.add_theme_stylebox_override("normal", _sb_input_box)
	ed.add_theme_stylebox_override("focus", _sb_input_box)
