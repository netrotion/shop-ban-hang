class_name ClipboardImageHelper
extends RefCounted

## Universal Multi-Tier Clipboard & File Image Loader for 3D Picture Banner Frames (Windows / Godot 4.4).
## Supports:
##   Tier 1: Raw clipboard bitmap pixels via DisplayServer.clipboard_get_image()
##           (Browser "Copy image", Zalo/Discord/Messenger, Win+Shift+S, PrintScreen, Paint)
##   Tier 2: Copied file path ("C:\...\img.png", file:///...) or base64 data:image/... URI in text clipboard
##   Tier 3: Windows File Explorer Ctrl+C on an image file (CF_HDROP FileDropList via PowerShell)
##   Tier 4: Direct file path loading (res://, user://, or OS filesystem path from FileDialog / Drag & Drop)

const MAX_CANVAS_DIM: int = 1024
const VALID_EXTS: PackedStringArray = ["png", "jpg", "jpeg", "webp", "bmp", "tga"]


static func is_supported_image_path(path_raw: String) -> bool:
	var ext: String = path_raw.get_extension().to_lower()
	return VALID_EXTS.has(ext)


static func clean_pasted_path(raw: String) -> String:
	var s: String = raw.strip_edges()
	if s.length() >= 2 and ((s.begins_with("\"") and s.ends_with("\"")) or (s.begins_with("'") and s.ends_with("'"))):
		s = s.substr(1, s.length() - 2).strip_edges()
	if s.begins_with("file:///"):
		s = s.substr(8)
		s = s.uri_decode()
	elif s.begins_with("file://"):
		s = s.substr(7)
		s = s.uri_decode()
	return s


static func load_image_from_file_any(path_in: String) -> Image:
	var p: String = clean_pasted_path(path_in)
	if p == "":
		return null
	var abs_p: String = p
	if p.begins_with("res://") or p.begins_with("user://"):
		abs_p = ProjectSettings.globalize_path(p)
	if not FileAccess.file_exists(abs_p):
		return null
	var img := Image.new()
	var err: int = img.load(abs_p)
	if err == OK and not img.is_empty():
		return img
	return null


static func _decode_data_uri_image(text: String) -> Image:
	var s: String = text.strip_edges()
	if not s.begins_with("data:image/"):
		return null
	var comma_idx: int = s.find(",")
	if comma_idx < 0:
		return null
	var header: String = s.substr(0, comma_idx).to_lower()
	var payload: String = s.substr(comma_idx + 1).strip_edges()
	if not header.contains("base64"):
		return null
	var raw: PackedByteArray = Marshalls.base64_to_raw(payload)
	if raw.is_empty():
		return null
	var img := Image.new()
	var err: int = ERR_INVALID_DATA
	if header.contains("png"):
		err = img.load_png_from_buffer(raw)
	elif header.contains("jpeg") or header.contains("jpg"):
		err = img.load_jpg_from_buffer(raw)
	elif header.contains("webp"):
		err = img.load_webp_from_buffer(raw)
	elif header.contains("bmp"):
		err = img.load_bmp_from_buffer(raw)
	else:
		err = img.load_png_from_buffer(raw)
		if err != OK:
			err = img.load_jpg_from_buffer(raw)
	if err == OK and not img.is_empty():
		return img
	return null


static func _try_windows_explorer_file_drop() -> String:
	if OS.get_name() != "Windows":
		return ""
	var out_lines: Array = []
	var args: PackedStringArray = PackedStringArray([
		"-NoProfile",
		"-NonInteractive",
		"-Sta",
		"-Command",
		"$f = Get-Clipboard -Format FileDropList -ErrorAction SilentlyContinue; if ($f) { $f | Select-Object -First 1 -ExpandProperty FullName }",
	])
	var rc: int = OS.execute("powershell", args, out_lines, false, false)
	if rc != 0 or out_lines.is_empty():
		return ""
	var joined: String = String(out_lines[0]).strip_edges()
	if joined == "":
		return ""
	var first_line: String = joined.split("\n")[0].strip_edges()
	if is_supported_image_path(first_line) and FileAccess.file_exists(first_line):
		return first_line
	return ""


static func grab_clipboard_image() -> Dictionary:
	# Tier 1: Native Godot DisplayServer clipboard bitmap (Browser Copy Image / Win+Shift+S / Zalo / Paint)
	if DisplayServer.clipboard_has_image():
		var clip_img: Image = DisplayServer.clipboard_get_image()
		if clip_img != null and not clip_img.is_empty():
			return {
				"ok": true,
				"image": clip_img,
				"source": "Clipboard (Ảnh đã Copy)",
				"orig_path": "",
				"error": "",
			}

	# Tier 2: Text clipboard containing local file path or data:image/...;base64 URI
	var txt: String = DisplayServer.clipboard_get()
	if txt != "":
		var data_img: Image = _decode_data_uri_image(txt)
		if data_img != null:
			return {
				"ok": true,
				"image": data_img,
				"source": "Clipboard (Data URI)",
				"orig_path": "",
				"error": "",
			}
		var maybe_path: String = clean_pasted_path(txt.split("\n")[0])
		if is_supported_image_path(maybe_path):
			var file_img: Image = load_image_from_file_any(maybe_path)
			if file_img != null:
				return {
					"ok": true,
					"image": file_img,
					"source": maybe_path.get_file(),
					"orig_path": maybe_path,
					"error": "",
				}

	# Tier 3: Windows Explorer Ctrl+C on an image file (CF_HDROP FileDropList)
	var drop_path: String = _try_windows_explorer_file_drop()
	if drop_path != "":
		var drop_img: Image = load_image_from_file_any(drop_path)
		if drop_img != null:
			return {
				"ok": true,
				"image": drop_img,
				"source": drop_path.get_file(),
				"orig_path": drop_path,
				"error": "",
			}

	return {
		"ok": false,
		"image": null,
		"source": "",
		"orig_path": "",
		"error": "Clipboard chưa có ảnh! Hãy Copy ảnh (Chuột phải -> Sao chép hình ảnh / Win+Shift+S / Ctrl+C tệp ảnh) rồi nhấn [Ctrl+V].",
	}


static func sample_border_mat_color(img: Image) -> Color:
	if img == null or img.is_empty():
		return Color(0.96, 0.95, 0.92)
	var w: int = img.get_width()
	var h: int = img.get_height()
	var pts: Array[Vector2i] = [
		Vector2i(1, 1),
		Vector2i(maxi(0, w - 2), 1),
		Vector2i(1, maxi(0, h - 2)),
		Vector2i(maxi(0, w - 2), maxi(0, h - 2)),
		Vector2i(w / 2, 1),
		Vector2i(w / 2, maxi(0, h - 2)),
	]
	var acc := Color(0.0, 0.0, 0.0, 0.0)
	var cnt: float = 0.0
	for pt in pts:
		var c: Color = img.get_pixel(clampi(pt.x, 0, w - 1), clampi(pt.y, 0, h - 1))
		if c.a > 0.45:
			acc.r += c.r
			acc.g += c.g
			acc.b += c.b
			cnt += 1.0
	if cnt <= 0.5:
		return Color(0.96, 0.95, 0.92)
	return Color(acc.r / cnt, acc.g / cnt, acc.b / cnt, 1.0)


static func normalize_and_persist_image(img_in: Image, prefix: String = "clip", persist_to_user: bool = true) -> Dictionary:
	if img_in == null or img_in.is_empty():
		return {"ok": false, "texture": null, "saved_path": "", "width": 0, "height": 0, "mat_color": Color(0.96, 0.95, 0.92)}
	var img: Image = img_in.duplicate() as Image
	if img.is_compressed():
		img.decompress()
	if img.get_format() != Image.FORMAT_RGBA8:
		img.convert(Image.FORMAT_RGBA8)

	var w: int = img.get_width()
	var h: int = img.get_height()
	if w > MAX_CANVAS_DIM or h > MAX_CANVAS_DIM:
		var sc: float = float(MAX_CANVAS_DIM) / float(maxi(w, h))
		var nw: int = maxi(16, int(round(float(w) * sc)))
		var nh: int = maxi(16, int(round(float(h) * sc)))
		img.resize(nw, nh, Image.INTERPOLATE_LANCZOS)
		w = nw
		h = nh

	var mat_col: Color = sample_border_mat_color(img)
	var saved_path: String = ""
	if persist_to_user:
		var dir_abs: String = ProjectSettings.globalize_path("user://custom_banners")
		DirAccess.make_dir_recursive_absolute(dir_abs)
		var stamp: int = int(Time.get_unix_time_from_system() * 1000.0)
		var fname: String = prefix + "_" + str(stamp) + "_" + str(randi() % 1000) + ".png"
		var rel_p: String = "user://custom_banners/" + fname
		var abs_out: String = ProjectSettings.globalize_path(rel_p)
		if img.save_png(abs_out) == OK:
			saved_path = rel_p

	img.generate_mipmaps()
	var tex: ImageTexture = ImageTexture.create_from_image(img)
	return {
		"ok": true,
		"texture": tex,
		"saved_path": saved_path,
		"width": w,
		"height": h,
		"mat_color": mat_col,
	}
