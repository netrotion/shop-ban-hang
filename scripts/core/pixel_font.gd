class_name PixelFont
extends RefCounted

## Centralized True Rectilinear Pixel-Grid Font Manager for Aetherfall: Terraria 3D2D.
## Loads the custom baked Vietnamese + UI-Symbol TTF trio (12px Regular, 12px Bold, 10px Compact)
## with FreeType anti-aliasing, hinting, MSDF, mipmaps, and subpixel positioning disabled so every
## pixel stem lands cleanly on integer screen/world texels with zero blur.

const PATH_REGULAR := "res://assets/fonts/aether_pixel_regular.ttf"
const PATH_BOLD := "res://assets/fonts/aether_pixel_bold.ttf"
const PATH_COMPACT := "res://assets/fonts/aether_pixel_compact.ttf"

static var _reg: Font = null
static var _bold: Font = null
static var _compact: Font = null
static var _fallback: SystemFont = null


static func _get_fallback() -> SystemFont:
	if _fallback != null:
		return _fallback
	var sf := SystemFont.new()
	sf.font_names = PackedStringArray(["Tahoma", "Segoe UI Symbol", "Segoe UI Emoji", "Consolas", "Arial"])
	sf.font_weight = 600
	sf.antialiasing = TextServer.FONT_ANTIALIASING_NONE
	sf.hinting = TextServer.HINTING_NONE
	sf.subpixel_positioning = TextServer.SUBPIXEL_POSITIONING_DISABLED
	sf.oversampling = 1.0
	_fallback = sf
	return _fallback


static func _load_pixel_ttf(res_path: String) -> Font:
	var f := FontFile.new()
	var err: Error = f.load_dynamic_font(res_path)
	if err != OK:
		var abs_path: String = ProjectSettings.globalize_path(res_path)
		if FileAccess.file_exists(abs_path):
			err = f.load_dynamic_font(abs_path)
	if err != OK:
		var res_loaded: FontFile = load(res_path) as FontFile
		if res_loaded != null:
			f = res_loaded
			err = OK
	if err != OK:
		push_warning("[PixelFont] Could not load '%s' (err=%d); falling back to SystemFont." % [res_path, err])
		return _get_fallback()

	f.antialiasing = TextServer.FONT_ANTIALIASING_NONE
	f.hinting = TextServer.HINTING_NONE
	f.subpixel_positioning = TextServer.SUBPIXEL_POSITIONING_DISABLED
	f.multichannel_signed_distance_field = false
	f.generate_mipmaps = false
	f.oversampling = 1.0
	var fbs: Array[Font] = [_get_fallback()]
	f.fallbacks = fbs
	return f


static func regular() -> Font:
	if _reg == null:
		_reg = _load_pixel_ttf(PATH_REGULAR)
	return _reg


static func bold() -> Font:
	if _bold == null:
		_bold = _load_pixel_ttf(PATH_BOLD)
	return _bold


static func compact() -> Font:
	if _compact == null:
		_compact = _load_pixel_ttf(PATH_COMPACT)
	return _compact


static func pick_hud_font_and_size(req_sz: int, is_bold: bool) -> Dictionary:
	## Snaps any requested HUD font size to exact integer pixel-grid multiples:
	##   <= 10 -> 10px native Compact pixel font (4x6/4x4, 1:1 crisp micro-UI)
	##   11..19 -> 12px native Regular / Bold pixel font (1:1 crisp HUD/chat)
	##   >= 20 -> 24px exact 2x integer Regular / Bold pixel font (titles)
	if req_sz <= 10:
		return {"font": compact(), "size": 10}
	if req_sz >= 20:
		return {"font": bold() if is_bold else regular(), "size": 24}
	var use_bold: bool = is_bold or req_sz >= 13
	return {"font": bold() if use_bold else regular(), "size": 12}


static func apply_global_theme(win: Window) -> void:
	if win == null:
		return
	var f_reg: Font = regular()
	var f_bold: Font = bold()
	var f_comp: Font = compact()

	var th := Theme.new()
	th.default_font = f_reg
	th.default_font_size = 12

	# Global widget defaults (guarantees zero SystemFont leakage on any unstyled Control/Tooltip)
	th.set_font("font", "Label", f_reg)
	th.set_font_size("font_size", "Label", 12)
	th.set_font("font", "Button", f_bold)
	th.set_font_size("font_size", "Button", 12)
	th.set_font("font", "LineEdit", f_reg)
	th.set_font_size("font_size", "LineEdit", 12)

	th.set_font("normal_font", "RichTextLabel", f_reg)
	th.set_font("bold_font", "RichTextLabel", f_bold)
	th.set_font("italics_font", "RichTextLabel", f_reg)
	th.set_font("bold_italics_font", "RichTextLabel", f_bold)
	th.set_font("mono_font", "RichTextLabel", f_reg)
	th.set_font_size("normal_font_size", "RichTextLabel", 12)
	th.set_font_size("bold_font_size", "RichTextLabel", 12)
	th.set_font_size("italics_font_size", "RichTextLabel", 12)
	th.set_font_size("bold_italics_font_size", "RichTextLabel", 12)
	th.set_font_size("mono_font_size", "RichTextLabel", 12)

	# Sharp Pixel Tooltip Panel & Label
	th.set_font("font", "TooltipLabel", f_comp)
	th.set_font_size("font_size", "TooltipLabel", 10)
	th.set_color("font_color", "TooltipLabel", Color("#eef4ff"))
	th.set_color("font_outline_color", "TooltipLabel", Color(0.03, 0.04, 0.08, 0.98))
	th.set_constant("outline_size", "TooltipLabel", 2)

	var sb_tip := StyleBoxFlat.new()
	sb_tip.bg_color = Color(0.045, 0.055, 0.115, 0.96)
	sb_tip.border_width_left = 2
	sb_tip.border_width_right = 2
	sb_tip.border_width_top = 2
	sb_tip.border_width_bottom = 2
	sb_tip.border_color = Color(0.36, 0.46, 0.72, 0.98)
	sb_tip.content_margin_left = 8.0
	sb_tip.content_margin_right = 8.0
	sb_tip.content_margin_top = 5.0
	sb_tip.content_margin_bottom = 5.0
	th.set_stylebox("panel", "TooltipPanel", sb_tip)

	win.theme = th
