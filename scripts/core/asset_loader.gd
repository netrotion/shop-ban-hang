class_name AssetLoader
extends RefCounted

## Direct runtime PNG (ImageTexture) and 16-bit PCM WAV (AudioStreamWAV) loader
## with caching + ResourceLoader fallback so assets load with zero import-cache failures.

static var _tex_cache: Dictionary = {}
static var _sheet_img_cache: Dictionary = {}
static var _wav_cache: Dictionary = {}


static func clear_cache() -> void:
	_tex_cache.clear()
	_sheet_img_cache.clear()
	_wav_cache.clear()


static func load_png(res_path: String) -> Texture2D:
	if _tex_cache.has(res_path):
		var cached: Texture2D = _tex_cache[res_path]
		return cached
	var frag_pos: int = res_path.find("#idx=")
	if frag_pos != -1:
		var base_path: String = res_path.substr(0, frag_pos)
		var idx: int = int(res_path.substr(frag_pos + 5))
		var sheet_img: Image = _sheet_img_cache.get(base_path, null) as Image
		if sheet_img == null:
			var abs_sheet: String = ProjectSettings.globalize_path(base_path)
			sheet_img = Image.new()
			if sheet_img.load(abs_sheet) != OK:
				push_error("[AssetLoader] Missing Icon Sheet PNG: " + base_path)
				return null
			_sheet_img_cache[base_path] = sheet_img
		var cols_s: int = maxi(1, sheet_img.get_width() / 32)
		var c_x: int = (idx % cols_s) * 32
		var r_y: int = (idx / cols_s) * 32
		if c_x + 32 > sheet_img.get_width() or r_y + 32 > sheet_img.get_height():
			push_error("[AssetLoader] Icon index out of bounds: " + res_path)
			return null
		var sub_img: Image = sheet_img.get_region(Rect2i(c_x, r_y, 32, 32))
		var sub_tex := ImageTexture.create_from_image(sub_img)
		_tex_cache[res_path] = sub_tex
		return sub_tex
	var abs_path: String = ProjectSettings.globalize_path(res_path)
	var img := Image.new()
	var err: int = img.load(abs_path)
	if err == OK:
		var tex := ImageTexture.create_from_image(img)
		_tex_cache[res_path] = tex
		return tex
	if ResourceLoader.exists(res_path):
		var rtex: Texture2D = load(res_path) as Texture2D
		if rtex != null:
			_tex_cache[res_path] = rtex
			return rtex
	push_error("[AssetLoader] Missing PNG: " + res_path)
	return null


static func load_wav(res_path: String, looping: bool = false) -> AudioStreamWAV:
	var cache_key: String = res_path + ("|loop" if looping else "")
	if _wav_cache.has(cache_key):
		var cached: AudioStreamWAV = _wav_cache[cache_key]
		return cached

	var abs_path: String = ProjectSettings.globalize_path(res_path)
	if not FileAccess.file_exists(abs_path):
		push_error("[AssetLoader] Missing WAV: " + res_path)
		return null

	var f: FileAccess = FileAccess.open(abs_path, FileAccess.READ)
	if f == null:
		return null
	var bytes: PackedByteArray = f.get_buffer(f.get_length())
	f.close()
	if bytes.size() < 44:
		return null

	var channels: int = bytes.decode_u16(22)
	var sample_rate: int = bytes.decode_u32(24)
	var bits_per_sample: int = bytes.decode_u16(34)

	# Locate "data" subchunk safely
	var offset: int = 12
	var data_offset: int = 44
	var data_size: int = bytes.size() - 44
	while offset + 8 <= bytes.size():
		var chunk_id: String = bytes.slice(offset, offset + 4).get_string_from_ascii()
		var chunk_sz: int = bytes.decode_u32(offset + 4)
		if chunk_id == "data":
			data_offset = offset + 8
			data_size = mini(chunk_sz, bytes.size() - data_offset)
			break
		offset += 8 + chunk_sz

	var stream := AudioStreamWAV.new()
	stream.mix_rate = sample_rate
	stream.stereo = (channels >= 2)
	stream.format = AudioStreamWAV.FORMAT_16_BITS if bits_per_sample == 16 else AudioStreamWAV.FORMAT_8_BITS
	stream.data = bytes.slice(data_offset, data_offset + data_size)
	if looping:
		stream.loop_mode = AudioStreamWAV.LOOP_FORWARD
		stream.loop_begin = 0
		var bytes_per_frame: int = maxi(1, (bits_per_sample / 8) * maxi(1, channels))
		stream.loop_end = data_size / bytes_per_frame
	else:
		stream.loop_mode = AudioStreamWAV.LOOP_DISABLED

	_wav_cache[cache_key] = stream
	return stream
