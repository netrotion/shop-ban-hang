class_name BannerEditorModal
extends PanelContainer

## Pixel Low-Poly 9-Slice Modal for Editing & Inserting Copied Images into Placed `BannerFrame3D`s.
## Supports instant Clipboard Paste [Ctrl+V], Computer File Picker, Built-in Sample Presets,
## Aspect Fit / HD-2D Pixel Mode toggles, 45-deg Rotation, Camera Billboard, and Frame Pickup!

signal paste_clipboard_requested(banner: BannerFrame3D)
signal file_selected_for_banner(banner: BannerFrame3D, file_path: String)
signal preset_selected_for_banner(banner: BannerFrame3D, res_path: String, label_text: String)
signal pickup_banner_requested(banner: BannerFrame3D)
signal closed()

var target_banner: BannerFrame3D = null

var _preview_rect: TextureRect
var _meta_lbl: Label
var _status_lbl: Label
var _fit_btn: Button
var _pixel_btn: Button
var _billboard_btn: Button
var _yaw_lbl: Label
var _file_dialog: FileDialog

var _sb_panel_slate: StyleBoxTexture
var _sb_panel_midnight: StyleBoxTexture
var _sb_btn_normal: StyleBoxTexture
var _sb_btn_hover: StyleBoxTexture
var _sb_btn_ai: StyleBoxTexture


func setup(
	sb_slate: StyleBoxTexture,
	sb_midnight: StyleBoxTexture,
	sb_btn: StyleBoxTexture,
	sb_btn_hover: StyleBoxTexture,
	sb_btn_ai: StyleBoxTexture
) -> void:
	_sb_panel_slate = sb_slate
	_sb_panel_midnight = sb_midnight
	_sb_btn_normal = sb_btn
	_sb_btn_hover = sb_btn_hover
	_sb_btn_ai = sb_btn_ai

	anchor_left = 0.5
	anchor_right = 0.5
	anchor_top = 0.5
	anchor_bottom = 0.5
	offset_left = -360
	offset_right = 360
	offset_top = -245
	offset_bottom = 245
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	add_theme_stylebox_override("panel", _sb_panel_slate)
	visible = false

	var root_vb := VBoxContainer.new()
	root_vb.add_theme_constant_override("separation", 10)
	add_child(root_vb)

	# 1. Header Row
	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 8)
	root_vb.add_child(hdr)

	var title_lbl := Label.new()
	title_lbl.text = "KHUNG ẢNH BANNER 3D — CHÈN ẢNH ĐÃ COPY"
	title_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(title_lbl, 15, Color("#ffe38a"), true, 3)
	hdr.add_child(title_lbl)

	var close_btn := Button.new()
	close_btn.text = "ĐÓNG [ESC]"
	close_btn.custom_minimum_size = Vector2(96, 28)
	_style_btn(close_btn, 11, false)
	close_btn.pressed.connect(close_modal)
	hdr.add_child(close_btn)

	# 2. Main 2-Column Body (Left: Framed Live Preview | Right: Controls)
	var body_hb := HBoxContainer.new()
	body_hb.size_flags_vertical = Control.SIZE_EXPAND_FILL
	body_hb.add_theme_constant_override("separation", 14)
	root_vb.add_child(body_hb)

	# Left Column: Preview Frame + Resolution/Source Info
	var left_vb := VBoxContainer.new()
	left_vb.custom_minimum_size = Vector2(316, 0)
	left_vb.add_theme_constant_override("separation", 6)
	body_hb.add_child(left_vb)

	var prev_box := PanelContainer.new()
	prev_box.custom_minimum_size = Vector2(312, 278)
	prev_box.size_flags_vertical = Control.SIZE_EXPAND_FILL
	prev_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	prev_box.add_theme_stylebox_override("panel", _sb_panel_midnight)
	left_vb.add_child(prev_box)

	_preview_rect = TextureRect.new()
	_preview_rect.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_preview_rect.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_preview_rect.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_preview_rect.size_flags_vertical = Control.SIZE_EXPAND_FILL
	prev_box.add_child(_preview_rect)

	_meta_lbl = Label.new()
	_meta_lbl.text = "Nguồn: Ảnh Mẫu: Xuân Trường (640×566)"
	_meta_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_meta_lbl, 11, Color("#b8e8ff"), false, 2)
	left_vb.add_child(_meta_lbl)

	_status_lbl = Label.new()
	_status_lbl.text = "Sẵn sàng nhận ảnh từ Clipboard [Ctrl+V] hoặc kéo-thả!"
	_status_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_status_lbl, 10, Color("#9af5b8"), false, 2)
	left_vb.add_child(_status_lbl)

	# Right Column: Action Buttons
	var right_vb := VBoxContainer.new()
	right_vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	right_vb.add_theme_constant_override("separation", 8)
	body_hb.add_child(right_vb)

	var sec1 := Label.new()
	sec1.text = "1) CHÈN ẢNH VÀO KHUNG BANNER:"
	_style_lbl(sec1, 11, Color("#ffe38a"), true, 2)
	right_vb.add_child(sec1)

	var paste_btn := Button.new()
	paste_btn.text = "★ DÁN ẢNH ĐÃ COPY TỪ CLIPBOARD [Ctrl+V]"
	paste_btn.custom_minimum_size = Vector2(0, 38)
	_style_btn(paste_btn, 12, true)
	paste_btn.pressed.connect(func() -> void:
		if target_banner != null and is_instance_valid(target_banner):
			paste_clipboard_requested.emit(target_banner)
	)
	right_vb.add_child(paste_btn)

	var file_btn := Button.new()
	file_btn.text = "CHỌN TỆP ẢNH TỪ MÁY TÍNH (.PNG / .JPG / .WEBP)..."
	file_btn.custom_minimum_size = Vector2(0, 32)
	_style_btn(file_btn, 11, false)
	file_btn.pressed.connect(_open_file_picker)
	right_vb.add_child(file_btn)

	var sec2 := Label.new()
	sec2.text = "2) ẢNH MẪU CÓ SẴN:"
	_style_lbl(sec2, 11, Color("#ffe38a"), true, 2)
	right_vb.add_child(sec2)

	var preset_hb := HBoxContainer.new()
	preset_hb.add_theme_constant_override("separation", 8)
	right_vb.add_child(preset_hb)

	var sample_btn := Button.new()
	sample_btn.text = "Ảnh Mẫu: Xuân Trường"
	sample_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	sample_btn.custom_minimum_size = Vector2(0, 30)
	_style_btn(sample_btn, 11, false)
	sample_btn.pressed.connect(func() -> void:
		if target_banner != null and is_instance_valid(target_banner):
			preset_selected_for_banner.emit(target_banner, BannerFrame3D.DEFAULT_SAMPLE_PATH, "Ảnh Mẫu: Xuân Trường")
	)
	preset_hb.add_child(sample_btn)

	var crest_btn := Button.new()
	crest_btn.text = "Huy Hiệu Thánh Địa"
	crest_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	crest_btn.custom_minimum_size = Vector2(0, 30)
	_style_btn(crest_btn, 11, false)
	crest_btn.pressed.connect(func() -> void:
		if target_banner != null and is_instance_valid(target_banner):
			preset_selected_for_banner.emit(target_banner, BannerFrame3D.PRESET_CREST_PATH, "Huy Hiệu Thánh Địa Aether")
	)
	preset_hb.add_child(crest_btn)

	var sec3 := Label.new()
	sec3.text = "3) HIỂN THỊ & HƯỚNG ĐẶT 3D:"
	_style_lbl(sec3, 11, Color("#ffe38a"), true, 2)
	right_vb.add_child(sec3)

	var mode_hb := HBoxContainer.new()
	mode_hb.add_theme_constant_override("separation", 8)
	right_vb.add_child(mode_hb)

	_fit_btn = Button.new()
	_fit_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_fit_btn.custom_minimum_size = Vector2(0, 30)
	_style_btn(_fit_btn, 11, false)
	_fit_btn.pressed.connect(func() -> void:
		if target_banner != null and is_instance_valid(target_banner):
			target_banner.set_fit_mode(1 - target_banner.fit_mode)
			refresh_from_banner()
	)
	mode_hb.add_child(_fit_btn)

	_pixel_btn = Button.new()
	_pixel_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_pixel_btn.custom_minimum_size = Vector2(0, 30)
	_style_btn(_pixel_btn, 11, false)
	_pixel_btn.pressed.connect(func() -> void:
		if target_banner != null and is_instance_valid(target_banner):
			target_banner.set_pixel_mode(not target_banner.pixel_mode)
			refresh_from_banner()
	)
	mode_hb.add_child(_pixel_btn)

	var rot_hb := HBoxContainer.new()
	rot_hb.add_theme_constant_override("separation", 8)
	right_vb.add_child(rot_hb)

	var rot_l := Button.new()
	rot_l.text = "↺ Xoay -45°"
	rot_l.custom_minimum_size = Vector2(92, 30)
	_style_btn(rot_l, 11, false)
	rot_l.pressed.connect(func() -> void:
		if target_banner != null and is_instance_valid(target_banner):
			target_banner.rotate_step(-45.0)
			refresh_from_banner()
	)
	rot_hb.add_child(rot_l)

	var rot_r := Button.new()
	rot_r.text = "↻ Xoay +45°"
	rot_r.custom_minimum_size = Vector2(92, 30)
	_style_btn(rot_r, 11, false)
	rot_r.pressed.connect(func() -> void:
		if target_banner != null and is_instance_valid(target_banner):
			target_banner.rotate_step(45.0)
			refresh_from_banner()
	)
	rot_hb.add_child(rot_r)

	_billboard_btn = Button.new()
	_billboard_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_billboard_btn.custom_minimum_size = Vector2(0, 30)
	_style_btn(_billboard_btn, 11, false)
	_billboard_btn.pressed.connect(func() -> void:
		if target_banner != null and is_instance_valid(target_banner):
			target_banner.set_billboard_mode(not target_banner.billboard_mode)
			refresh_from_banner()
	)
	rot_hb.add_child(_billboard_btn)

	_yaw_lbl = Label.new()
	_yaw_lbl.text = "Góc xoay khung: 0°"
	_style_lbl(_yaw_lbl, 10, Color("#c6cce4"), false, 2)
	right_vb.add_child(_yaw_lbl)

	var spacer := Control.new()
	spacer.size_flags_vertical = Control.SIZE_EXPAND_FILL
	right_vb.add_child(spacer)

	var pickup_btn := Button.new()
	pickup_btn.text = "THU HỒI KHUNG ẢNH VỀ TÚI ĐỒ (+1)"
	pickup_btn.custom_minimum_size = Vector2(0, 32)
	_style_btn(pickup_btn, 11, false)
	pickup_btn.add_theme_color_override("font_color", Color("#ffb4b8"))
	pickup_btn.pressed.connect(func() -> void:
		if target_banner != null and is_instance_valid(target_banner):
			var b: BannerFrame3D = target_banner
			close_modal()
			pickup_banner_requested.emit(b)
	)
	right_vb.add_child(pickup_btn)

	# 3. Bottom Hint Footer
	var hint_panel := PanelContainer.new()
	hint_panel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	hint_panel.add_theme_stylebox_override("panel", _sb_panel_midnight)
	root_vb.add_child(hint_panel)

	var hint_lbl := Label.new()
	hint_lbl.text = "Mẹo nhanh: Copy ảnh bất kỳ (Chuột phải -> Sao chép hình ảnh / Win+Shift+S / Ctrl+C tệp ảnh) rồi nhấn [Ctrl+V] trực tiếp trong game hoặc kéo-thả tệp ảnh vào cửa sổ!"
	hint_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(hint_lbl, 10, Color("#d4e4f7"), false, 2)
	hint_panel.add_child(hint_lbl)

	# Native OS / Godot FileDialog for choosing an image file
	_file_dialog = FileDialog.new()
	_file_dialog.file_mode = FileDialog.FILE_MODE_OPEN_FILE
	_file_dialog.access = FileDialog.ACCESS_FILESYSTEM
	_file_dialog.title = "Chọn ảnh chèn vào Khung Ảnh Banner 3D"
	_file_dialog.filters = PackedStringArray(["*.png, *.jpg, *.jpeg, *.webp, *.bmp ; Tệp Ảnh"])
	_file_dialog.size = Vector2i(760, 480)
	_file_dialog.file_selected.connect(func(path: String) -> void:
		if target_banner != null and is_instance_valid(target_banner):
			file_selected_for_banner.emit(target_banner, path)
	)
	add_child(_file_dialog)


func open_for_banner(banner: BannerFrame3D, status_msg: String = "") -> void:
	target_banner = banner
	visible = true
	refresh_from_banner()
	if status_msg != "":
		set_status(status_msg, Color("#9af5b8"))
	else:
		set_status("Sẵn sàng dán ảnh từ Clipboard [Ctrl+V] hoặc kéo-thả tệp ảnh!", Color("#9af5b8"))


func close_modal() -> void:
	if _file_dialog != null and _file_dialog.visible:
		_file_dialog.hide()
	visible = false
	target_banner = null
	closed.emit()


func set_status(msg: String, col: Color = Color("#9af5b8")) -> void:
	if _status_lbl != null:
		_status_lbl.text = msg
		_status_lbl.add_theme_color_override("font_color", col)


func refresh_from_banner() -> void:
	if target_banner == null or not is_instance_valid(target_banner):
		return
	if _preview_rect != null:
		_preview_rect.texture = target_banner.current_texture
		_preview_rect.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST if target_banner.pixel_mode else CanvasItem.TEXTURE_FILTER_LINEAR
	if _meta_lbl != null:
		_meta_lbl.text = "Ảnh hiện tại: " + target_banner.image_label + " (" + str(target_banner.image_size_px.x) + "×" + str(target_banner.image_size_px.y) + ")"
	if _fit_btn != null:
		_fit_btn.text = "Tỉ Lệ: Giữ Nguyên" if target_banner.fit_mode == 0 else "Tỉ Lệ: Lấp Đầy Khung"
	if _pixel_btn != null:
		_pixel_btn.text = "Chế Độ: Pixel HD-2D" if target_banner.pixel_mode else "Chế Độ: Sắc Nét"
	if _billboard_btn != null:
		_billboard_btn.text = "Hướng Cam: BẬT" if target_banner.billboard_mode else "Hướng Cam: TẮT"
	if _yaw_lbl != null:
		_yaw_lbl.text = "Hướng khung 3D: " + ("Luôn xoay nhìn Camera" if target_banner.billboard_mode else (str(int(round(target_banner.yaw_deg))) + "° cố định"))


func _open_file_picker() -> void:
	if _file_dialog != null:
		_file_dialog.popup_centered()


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
