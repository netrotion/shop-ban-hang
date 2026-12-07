class_name GameSettings
extends RefCounted

## Persistent Movement, Forward+ Graphics, Audio & Basic Keybinding Settings (user://game_settings.json).
## Designed with strict QA isolation (never overwrites deterministic QA defaults or OS window size in --capture-qa).

const SETTINGS_PATH: String = "user://game_settings.json"

const ACTION_ORDER: Array[String] = [
	"move_forward",
	"move_back",
	"move_left",
	"move_right",
	"jump",
	"dash",
	"cam_orbit_left",
	"cam_orbit_right",
	"camera_mode",
	"inventory",
	"interact",
	"drop_item",
	"quick_heal",
	"quick_mana",
]

const ACTION_LABELS: Dictionary = {
	"move_forward": "Tiến Lên",
	"move_back": "Lùi Lại",
	"move_left": "Sang Trái",
	"move_right": "Sang Phải",
	"jump": "Nhảy / Nhảy Đôi",
	"dash": "Lướt Né Đòn (Dash)",
	"cam_orbit_left": "Xoay Camera Trái",
	"cam_orbit_right": "Xoay Camera Phải",
	"camera_mode": "Đổi Góc Nhìn 1st/3rd",
	"inventory": "Kho Đồ & Chế Tạo",
	"interact": "Tương Tác NPC / Đuốc",
	"drop_item": "Vứt Vật Phẩm",
	"quick_heal": "Uống Bình Máu",
	"quick_mana": "Uống Bình Mana",
}

const DEFAULT_KEYS: Dictionary = {
	"move_forward": KEY_W,
	"move_back": KEY_S,
	"move_left": KEY_A,
	"move_right": KEY_D,
	"jump": KEY_SPACE,
	"dash": KEY_SHIFT,
	"cam_orbit_left": KEY_Q,
	"cam_orbit_right": KEY_E,
	"camera_mode": KEY_V,
	"inventory": KEY_C,
	"interact": KEY_F,
	"drop_item": KEY_G,
	"quick_heal": KEY_H,
	"quick_mana": KEY_M,
}

const RESERVED_KEYS: Array[int] = [
	KEY_ESCAPE,
	KEY_ENTER,
	KEY_KP_ENTER,
	KEY_U,
	KEY_0, KEY_1, KEY_2, KEY_3, KEY_4, KEY_5, KEY_6, KEY_7, KEY_8, KEY_9,
	KEY_F1, KEY_F2, KEY_F3, KEY_F4, KEY_F5, KEY_F6, KEY_F7, KEY_F8, KEY_F9, KEY_F10, KEY_F11, KEY_F12,
]

# --- 1. Movement & Camera Settings ---
var mouse_sensitivity: float = 1.0      # 0.30 .. 2.50
var invert_mouse_y: bool = false
var orbit_speed: float = 1.0            # 0.50 .. 2.00
var sprint_mode: int = 0                # 0 = Chuẩn (100%), 1 = Tự Chạy Nhanh (+22%)
var auto_jump_ledge: bool = true        # Auto step-jump 1-block polygonal ledges
var hold_to_jump: bool = true           # Continuous jump while holding Jump key
var camera_bob_and_shake: float = 1.0   # 0.0 = Tắt, 0.5 = Nhẹ 50%, 1.0 = Chuẩn 100%
var auto_save_enabled: bool = true

# --- 2. Forward+ Graphics & Audio Settings ---
var quality_preset: int = 2             # 0 = Thấp, 1 = Trung Bình, 2 = Cao (HD-2D), 3 = Tối Đa, -1 = Tùy Chỉnh
var window_mode: int = 0                # 0 = Cửa Sổ, 1 = Toàn Màn Hình
var vsync_enabled: bool = true
var fps_limit: int = 0                  # 0 = Tự Do, 60, 120, 144
var msaa_3d: int = 2                    # 0 = Tắt, 1 = 2x, 2 = 4x, 3 = 8x
var shadows_quality: int = 2            # 0 = Tắt, 1 = Nhẹ (34m), 2 = Sắc Nét (58m)
var ssao_enabled: bool = true
var glow_enabled: bool = true
var flora_density: float = 1.0          # 0.0, 0.5, 1.0
var audio_muted: bool = false
var bgm_volume_pct: int = 80            # 0 .. 100

# --- 3. Keybindings ---
var keybinds: Dictionary = {}


func _init() -> void:
	reset_all_defaults()


func reset_all_defaults() -> void:
	reset_movement_defaults()
	reset_graphics_defaults()
	reset_key_defaults()


func reset_movement_defaults() -> void:
	mouse_sensitivity = 1.0
	invert_mouse_y = false
	orbit_speed = 1.0
	sprint_mode = 0
	auto_jump_ledge = true
	hold_to_jump = true
	camera_bob_and_shake = 1.0
	auto_save_enabled = true


func reset_graphics_defaults() -> void:
	quality_preset = 2
	window_mode = 0
	vsync_enabled = true
	fps_limit = 0
	msaa_3d = 2
	shadows_quality = 2
	ssao_enabled = true
	glow_enabled = true
	flora_density = 1.0
	audio_muted = false
	bgm_volume_pct = 80


func reset_key_defaults() -> void:
	keybinds.clear()
	for act_id in ACTION_ORDER:
		keybinds[act_id] = int(DEFAULT_KEYS[act_id])


func apply_quality_preset(preset_idx: int) -> void:
	quality_preset = clampi(preset_idx, 0, 3)
	match quality_preset:
		0: # Thấp (Tối ưu FPS)
			msaa_3d = 0
			shadows_quality = 0
			ssao_enabled = false
			glow_enabled = false
			flora_density = 0.0
		1: # Trung Bình
			msaa_3d = 1
			shadows_quality = 1
			ssao_enabled = false
			glow_enabled = true
			flora_density = 0.5
		2: # Cao (Chuẩn HD-2D)
			msaa_3d = 2
			shadows_quality = 2
			ssao_enabled = true
			glow_enabled = true
			flora_density = 1.0
		3: # Tối Đa (Ultra)
			msaa_3d = 3
			shadows_quality = 2
			ssao_enabled = true
			glow_enabled = true
			flora_density = 1.0


func mark_custom_quality() -> void:
	quality_preset = -1


func get_key(action_id: String) -> int:
	if keybinds.has(action_id):
		return int(keybinds[action_id])
	return int(DEFAULT_KEYS.get(action_id, KEY_NONE))


func set_key(action_id: String, keycode: int) -> Dictionary:
	if not ACTION_LABELS.has(action_id):
		return {"ok": false, "msg": "Hành động không hợp lệ!"}
	if keycode == KEY_NONE or keycode == KEY_UNKNOWN:
		return {"ok": false, "msg": "Phím không được hỗ trợ!"}
	if RESERVED_KEYS.has(keycode):
		return {"ok": false, "msg": "Phím [" + keycode_to_short_label(keycode) + "] là phím hệ thống/ô đồ cố định — hãy chọn phím khác!"}

	var prev_key: int = get_key(action_id)
	var swapped_with: String = ""
	for other_id in ACTION_ORDER:
		if other_id != action_id and get_key(other_id) == keycode:
			keybinds[other_id] = prev_key
			swapped_with = String(ACTION_LABELS[other_id])
			break
	keybinds[action_id] = keycode
	var lbl: String = String(ACTION_LABELS[action_id])
	var k_txt: String = keycode_to_short_label(keycode)
	if swapped_with != "":
		return {
			"ok": true,
			"msg": "Đã gán [" + k_txt + "] cho '" + lbl + "' (tự hoán đổi [" + keycode_to_short_label(prev_key) + "] sang '" + swapped_with + "')!"
		}
	return {"ok": true, "msg": "Đã gán phím [" + k_txt + "] cho '" + lbl + "'!"}


func matches_key_event(action_id: String, kc: int) -> bool:
	if kc == get_key(action_id):
		return true
	# Keep KEY_I as comfortable secondary alias for Inventory if unused elsewhere
	if action_id == "inventory" and kc == KEY_I:
		for other_id in ACTION_ORDER:
			if other_id != "inventory" and get_key(other_id) == KEY_I:
				return false
		return true
	return false


func is_action_pressed(action_id: String) -> bool:
	var kc: int = get_key(action_id)
	if kc != KEY_NONE and Input.is_key_pressed(kc):
		return true
	# Always allow Arrow Keys as secondary fallback for basic 4-way movement
	match action_id:
		"move_forward":
			return Input.is_key_pressed(KEY_UP)
		"move_back":
			return Input.is_key_pressed(KEY_DOWN)
		"move_left":
			return Input.is_key_pressed(KEY_LEFT)
		"move_right":
			return Input.is_key_pressed(KEY_RIGHT)
	return false


func get_bgm_target_db() -> float:
	if bgm_volume_pct <= 0:
		return -48.0
	return lerpf(-28.0, -4.5, clampf(float(bgm_volume_pct) / 100.0, 0.0, 1.0))


func get_quality_preset_label() -> String:
	match quality_preset:
		0:
			return "Thấp (Tối Ưu FPS)"
		1:
			return "Trung Bình"
		2:
			return "Cao (Chuẩn HD-2D)"
		3:
			return "Tối Đa (Ultra)"
		_:
			return "Tùy Chỉnh"


static func keycode_to_short_label(kc: int) -> String:
	match kc:
		KEY_SPACE:
			return "SPACE"
		KEY_SHIFT:
			return "SHIFT"
		KEY_CTRL:
			return "CTRL"
		KEY_ALT:
			return "ALT"
		KEY_ENTER, KEY_KP_ENTER:
			return "ENTER"
		KEY_BACKSPACE:
			return "BKSP"
		KEY_UP:
			return "LÊN"
		KEY_DOWN:
			return "XUỐNG"
		KEY_LEFT:
			return "TRÁI"
		KEY_RIGHT:
			return "PHẢI"
		_:
			var s: String = OS.get_keycode_string(kc)
			return s.to_upper() if s != "" else ("KEY " + str(kc))


func to_dict() -> Dictionary:
	var kb_out: Dictionary = {}
	for act_id in ACTION_ORDER:
		kb_out[act_id] = get_key(act_id)
	return {
		"version": 1,
		"movement": {
			"mouse_sensitivity": snappedf(mouse_sensitivity, 0.01),
			"invert_mouse_y": invert_mouse_y,
			"orbit_speed": snappedf(orbit_speed, 0.01),
			"sprint_mode": sprint_mode,
			"auto_jump_ledge": auto_jump_ledge,
			"hold_to_jump": hold_to_jump,
			"camera_bob_and_shake": snappedf(camera_bob_and_shake, 0.05),
			"auto_save_enabled": auto_save_enabled,
		},
		"graphics": {
			"quality_preset": quality_preset,
			"window_mode": window_mode,
			"vsync_enabled": vsync_enabled,
			"fps_limit": fps_limit,
			"msaa_3d": msaa_3d,
			"shadows_quality": shadows_quality,
			"ssao_enabled": ssao_enabled,
			"glow_enabled": glow_enabled,
			"flora_density": snappedf(flora_density, 0.05),
			"audio_muted": audio_muted,
			"bgm_volume_pct": bgm_volume_pct,
		},
		"keybinds": kb_out,
	}


func from_dict(d: Dictionary) -> void:
	if d.has("movement") and d["movement"] is Dictionary:
		var mv: Dictionary = d["movement"]
		mouse_sensitivity = clampf(float(mv.get("mouse_sensitivity", 1.0)), 0.30, 2.50)
		invert_mouse_y = bool(mv.get("invert_mouse_y", false))
		orbit_speed = clampf(float(mv.get("orbit_speed", 1.0)), 0.50, 2.00)
		sprint_mode = clampi(int(mv.get("sprint_mode", 0)), 0, 1)
		auto_jump_ledge = bool(mv.get("auto_jump_ledge", true))
		hold_to_jump = bool(mv.get("hold_to_jump", true))
		camera_bob_and_shake = clampf(float(mv.get("camera_bob_and_shake", 1.0)), 0.0, 1.0)
		auto_save_enabled = bool(mv.get("auto_save_enabled", true))
	if d.has("graphics") and d["graphics"] is Dictionary:
		var gr: Dictionary = d["graphics"]
		quality_preset = clampi(int(gr.get("quality_preset", 2)), -1, 3)
		window_mode = clampi(int(gr.get("window_mode", 0)), 0, 1)
		vsync_enabled = bool(gr.get("vsync_enabled", true))
		var fl: int = int(gr.get("fps_limit", 0))
		fps_limit = fl if fl in [0, 60, 120, 144] else 0
		msaa_3d = clampi(int(gr.get("msaa_3d", 2)), 0, 3)
		shadows_quality = clampi(int(gr.get("shadows_quality", 2)), 0, 2)
		ssao_enabled = bool(gr.get("ssao_enabled", true))
		glow_enabled = bool(gr.get("glow_enabled", true))
		flora_density = clampf(float(gr.get("flora_density", 1.0)), 0.0, 1.0)
		audio_muted = bool(gr.get("audio_muted", false))
		bgm_volume_pct = clampi(int(gr.get("bgm_volume_pct", 80)), 0, 100)
	if d.has("keybinds") and d["keybinds"] is Dictionary:
		var kb: Dictionary = d["keybinds"]
		for act_id in ACTION_ORDER:
			if kb.has(act_id):
				var kc: int = int(kb[act_id])
				if kc != KEY_NONE and not RESERVED_KEYS.has(kc):
					keybinds[act_id] = kc


func load_from_disk(skip_if_qa: bool = false) -> bool:
	if skip_if_qa:
		reset_all_defaults()
		return false
	if not FileAccess.file_exists(SETTINGS_PATH):
		return false
	var f: FileAccess = FileAccess.open(SETTINGS_PATH, FileAccess.READ)
	if f == null:
		return false
	var txt: String = f.get_as_text()
	f.close()
	var parsed: Variant = JSON.parse_string(txt)
	if parsed is Dictionary:
		from_dict(parsed as Dictionary)
		return true
	return false


func save_to_disk(skip_if_qa: bool = false) -> bool:
	if skip_if_qa:
		return false
	var f: FileAccess = FileAccess.open(SETTINGS_PATH, FileAccess.WRITE)
	if f == null:
		return false
	f.store_string(JSON.stringify(to_dict(), "  "))
	f.close()
	return true
