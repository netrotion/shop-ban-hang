class_name LiveAiBridge
extends Node

## Layer 2 Antigravity Agent Studio Bridge (Gemini 4 Carbon - High Edition!)
## - Spawns & animates the 3D Floating Low-Poly Cyan AI Companion Crystal hovering beside the Hero's shoulder
##   (turns spinning gold & pulses while Gemini 4 Carbon High is thinking/editing!).
## - Dispatches prompts with `model = "gemini-4-carbon-high"` (configurable: carbon-high / pro / flash),
##   optional live 3D viewport PNG screenshot capture, and full engine/debug telemetry!
## - Streams real-time thinking, active tool calls, verified model ID, token usage & elapsed time
##   from `live_bridge/agent_stream.json` into the in-game Agent Studio.
## - Supports Auto or Manual Hot-Reload, Full Project Script Reload, 1-Click Checkpoint Rollback, and Cancel!

signal ai_message(sender: String, text: String, kind: String)
signal daemon_status_changed(connected: bool, mode_label: String, model_label: String)
signal agent_stream_updated(stream: Dictionary)
signal checkpoints_updated(checkpoints: Array)
signal hot_reload_ready(reply_text: String, modified_files: Array)
signal pending_reload_changed(files: Array)
signal live_commands_received(commands: Array, source_label: String)

const SNAPSHOT_PATH: String = "user://live_reload_snapshot.json"

var bridge_dir: String = ""
var inbox_path: String = ""
var outbox_path: String = ""
var stream_path: String = ""
var status_path: String = ""
var cancel_path: String = ""
var ckpt_index_path: String = ""
var screenshot_path: String = ""
var live_commands_path: String = ""

var pending_request_id: String = ""
var last_working_notice: String = ""
var daemon_connected: bool = false
var daemon_mode_label: String = "AI TRONG GAME (CHẾ ĐỘ NHANH)"
var daemon_model_label: String = "Gemini 4 Carbon (High)"

var selected_model: String = "gemini-4-carbon-high"
var attach_screenshot: bool = false
var auto_hot_reload: bool = true
var pending_reload_files: Array = []

var _poll_timer: float = 0.0
var _cmd_poll_timer: float = 0.0
var _ckpt_sig: String = ""
var _stream_sig: String = ""
var _req_counter: int = 0

# True 8-Direction Animated 2D3D Pixel-PBR Gemini AI Star-Spirit Companion orbiting hero's shoulder!
var companion_root: Node3D
var companion_vis: Actor2D3DVisual
var qa_force_busy_visual: bool = false


func setup(parent_3d: Node3D) -> void:
	bridge_dir = ProjectSettings.globalize_path("res://live_bridge")
	DirAccess.make_dir_recursive_absolute(bridge_dir)
	inbox_path = bridge_dir.path_join("inbox_prompt.json")
	outbox_path = bridge_dir.path_join("outbox_reply.json")
	stream_path = bridge_dir.path_join("agent_stream.json")
	status_path = bridge_dir.path_join("daemon_status.json")
	cancel_path = bridge_dir.path_join("cancel_signal.json")
	ckpt_index_path = bridge_dir.path_join("checkpoints_index.json")
	screenshot_path = bridge_dir.path_join("latest_viewport.png")
	live_commands_path = bridge_dir.path_join("live_commands.json")

	_build_companion_crystal(parent_3d)
	_poll_daemon_status()
	_poll_checkpoints()


func _build_companion_crystal(parent_3d: Node3D) -> void:
	companion_root = Node3D.new()
	parent_3d.add_child(companion_root)

	companion_vis = Actor2D3DVisual.new()
	companion_root.add_child(companion_vis)
	companion_vis.setup(
		"res://assets/characters/companion_gemini",
		Vector2(1.5, 1.5),
		1.28,
		8,
		24,
		Vector2(0.58, 0.44),
		Color("#48dcff"),
		0.95,
		3.6
	)


func tick_companion(
	delta: float,
	time_acc: float,
	player_pos: Vector3,
	facing_yaw: float,
	show_companion: bool,
	cam: Camera3D = null,
	sun_dir: Vector3 = Vector3(0.3, -0.7, 0.5)
) -> void:
	if companion_root == null or companion_vis == null:
		return
	companion_root.visible = show_companion
	if not show_companion:
		return

	var busy_vis: bool = is_busy() or qa_force_busy_visual
	var right_v := Vector3(cos(facing_yaw), 0.0, -sin(facing_yaw))
	var back_v := Vector3(-sin(facing_yaw), 0.0, -cos(facing_yaw))
	var bob: float = sin(time_acc * (5.6 if busy_vis else 3.0)) * 0.11
	var target_ground: Vector3 = player_pos + right_v * 0.96 + back_v * 0.28
	if companion_root.position.distance_squared_to(target_ground) > 36.0:
		companion_root.position = target_ground
	else:
		companion_root.position = companion_root.position.lerp(target_ground, minf(1.0, delta * 7.5))

	# Keep contact_shadow flush on ground while hovering the 2D3D Gemini pixel sprite & shadow proxy!
	companion_vis.sprite_quad.position.y = 1.28 + bob
	companion_vis.shadow_proxy.position.y = 1.28 + bob
	companion_vis.facing_yaw = facing_yaw

	var col: int = (4 + (int(floor(time_acc * 10.0)) % 4)) if busy_vis else (int(floor(time_acc * 6.0)) % 4)
	if companion_vis.aura_light != null:
		var target_col: Color = Color("#ffcf48") if busy_vis else Color("#48dcff")
		companion_vis.aura_light.light_color = companion_vis.aura_light.light_color.lerp(target_col, minf(1.0, delta * 6.0))
		companion_vis.aura_light.light_energy = (1.55 + 0.35 * sin(time_acc * 9.0)) if busy_vis else 0.95
		companion_vis.aura_light.position = Vector3(0.0, 1.25 + bob, 0.15)
	companion_vis.update_billboard(cam, sun_dir, col, 0.0, 2.7 if busy_vis else 2.2, 1.05)


func is_busy() -> bool:
	return pending_request_id != ""


func get_model_short_label(model_id: String = "") -> String:
	var m: String = model_id if model_id != "" else selected_model
	if m == "gemini-4-carbon-high":
		return "CARBON-HIGH"
	if m == "pro":
		return "PRO-HIGH"
	return "FLASH-FAST"


func cycle_model() -> String:
	if selected_model == "gemini-4-carbon-high":
		selected_model = "pro"
	elif selected_model == "pro":
		selected_model = "flash"
	else:
		selected_model = "gemini-4-carbon-high"
	return selected_model


func dispatch_code_prompt(prompt: String, context: Dictionary, viewport_to_capture: Viewport = null, force_screenshot: bool = false) -> void:
	_req_counter += 1
	var req_id: String = "req_" + str(Time.get_unix_time_from_system()) + "_" + str(_req_counter)
	pending_request_id = req_id
	last_working_notice = ""
	_stream_sig = ""

	var saved_shot: String = ""
	if (attach_screenshot or force_screenshot) and viewport_to_capture != null:
		var img: Image = viewport_to_capture.get_texture().get_image()
		if img != null and img.save_png(screenshot_path) == OK:
			saved_shot = screenshot_path

	var payload: Dictionary = {
		"request_id": req_id,
		"action": "prompt",
		"model": selected_model,
		"prompt": prompt,
		"timestamp": Time.get_unix_time_from_system(),
		"screenshot_path": saved_shot,
		"context": context,
	}
	var f: FileAccess = FileAccess.open(inbox_path, FileAccess.WRITE)
	if f != null:
		f.store_string(JSON.stringify(payload, "  "))
		f.close()

	var m_lbl: String = get_model_short_label()
	var shot_tag: String = " (+ ảnh màn hình 3D)" if saved_shot != "" else ""
	if daemon_connected:
		ai_message.emit("AGENT [" + m_lbl + "]", "Đã gửi tới " + m_lbl + shot_tag + " — đang suy luận & phân tích dự án...", "working")
		agent_stream_updated.emit({
			"active": true,
			"actual_model": selected_model,
			"elapsed_sec": 0.0,
			"step_count": 0,
			"input_tokens": 0,
			"output_tokens": 0,
			"latest_thinking": "Đang khởi tạo phiên " + m_lbl + " với đầy đủ telemetry & lịch sử phiên...",
			"recent_tools": [],
			"modified_so_far": [],
		})
	else:
		ai_message.emit(
			"ANTIGRAVITY",
			"Đã ghi yêu cầu vào live_bridge/inbox_prompt.json (Chờ Daemon kết nối). Lệnh nhanh như 'full đồ cuối', 'thêm 3 cây hoa', 'góc nhìn thứ nhất' vẫn chạy tức thì!",
			"working"
		)


func request_rollback(ckpt_id: String = "") -> void:
	if is_busy():
		ai_message.emit("HỆ THỐNG", "Đang có tác vụ Agent chạy — hãy nhấn [HỦY] trước khi hoàn tác.", "error")
		return
	_req_counter += 1
	var req_id: String = "rb_" + str(Time.get_unix_time_from_system()) + "_" + str(_req_counter)
	pending_request_id = req_id
	var payload: Dictionary = {
		"request_id": req_id,
		"action": "rollback",
		"checkpoint_id": ckpt_id,
		"timestamp": Time.get_unix_time_from_system(),
	}
	var f: FileAccess = FileAccess.open(inbox_path, FileAccess.WRITE)
	if f != null:
		f.store_string(JSON.stringify(payload, "  "))
		f.close()
	ai_message.emit("UPDATE", "⏪ Đang hoàn tác về bản Checkpoint " + (ckpt_id if ckpt_id != "" else "gần nhất") + "...", "working")


func request_cancel() -> void:
	if not is_busy():
		return
	var f: FileAccess = FileAccess.open(cancel_path, FileAccess.WRITE)
	if f != null:
		f.store_string(JSON.stringify({"cancel_request_id": pending_request_id, "time": Time.get_unix_time_from_system()}))
		f.close()
	ai_message.emit("HỆ THỐNG", "Đang gửi tín hiệu dừng tác vụ Agent...", "working")


func tick_bridge(delta: float) -> void:
	_cmd_poll_timer -= delta
	if _cmd_poll_timer <= 0.0:
		_cmd_poll_timer = 0.22
		_poll_live_commands()
	_poll_timer -= delta
	if _poll_timer > 0.0:
		return
	_poll_timer = 0.28 if is_busy() else 0.75
	_poll_daemon_status()
	_poll_checkpoints()
	if pending_request_id != "":
		_poll_stream()
		_poll_outbox()


func _poll_live_commands() -> void:
	if live_commands_path == "" or not FileAccess.file_exists(live_commands_path):
		return
	var f: FileAccess = FileAccess.open(live_commands_path, FileAccess.READ)
	if f == null:
		return
	var raw: String = f.get_as_text()
	f.close()
	DirAccess.remove_absolute(live_commands_path)
	var parsed: Variant = JSON.parse_string(raw)
	if parsed is Array:
		var arr: Array = parsed
		if not arr.is_empty():
			live_commands_received.emit(arr, "AGENT LIVE")
	elif parsed is Dictionary:
		var dd: Dictionary = parsed
		var cmds_v: Variant = dd.get("commands", [])
		if cmds_v is Array and not (cmds_v as Array).is_empty():
			live_commands_received.emit(cmds_v as Array, str(dd.get("source", "AGENT LIVE")))


func _poll_daemon_status() -> void:
	var connected_now: bool = false
	var mode_lbl: String = "AI TRONG GAME (CHẾ ĐỘ NHANH)"
	var model_lbl: String = "Gemini 4 Carbon (High)"
	if FileAccess.file_exists(status_path):
		var f: FileAccess = FileAccess.open(status_path, FileAccess.READ)
		if f != null:
			var raw: String = f.get_as_text()
			f.close()
			var parsed: Variant = JSON.parse_string(raw)
			if parsed is Dictionary:
				var d: Dictionary = parsed
				var updated_at: float = float(d.get("updated_at", 0.0))
				var age_s: float = absf(float(Time.get_unix_time_from_system()) - updated_at)
				var alive: bool = bool(d.get("alive", false)) and age_s <= 14.0
				var ls_ok: bool = bool(d.get("ls_connected", false))
				model_lbl = str(d.get("active_model_label", "Gemini 4 Carbon (High)"))
				if alive and ls_ok:
					connected_now = true
					mode_lbl = "CARBON-HIGH LIVE • SỬA CODE & DEBUG"
				elif alive:
					connected_now = true
					mode_lbl = "BRIDGE SẴN SÀNG (CHỜ IDE)"
	if connected_now != daemon_connected or mode_lbl != daemon_mode_label or model_lbl != daemon_model_label:
		daemon_connected = connected_now
		daemon_mode_label = mode_lbl
		daemon_model_label = model_lbl
		daemon_status_changed.emit(daemon_connected, daemon_mode_label, daemon_model_label)


func _poll_checkpoints() -> void:
	if not FileAccess.file_exists(ckpt_index_path):
		return
	var f: FileAccess = FileAccess.open(ckpt_index_path, FileAccess.READ)
	if f == null:
		return
	var raw: String = f.get_as_text()
	f.close()
	if raw == _ckpt_sig:
		return
	_ckpt_sig = raw
	var parsed: Variant = JSON.parse_string(raw)
	if parsed is Array:
		checkpoints_updated.emit(parsed)


func _poll_stream() -> void:
	if not FileAccess.file_exists(stream_path):
		return
	var f: FileAccess = FileAccess.open(stream_path, FileAccess.READ)
	if f == null:
		return
	var raw: String = f.get_as_text()
	f.close()
	if raw == _stream_sig:
		return
	_stream_sig = raw
	var parsed: Variant = JSON.parse_string(raw)
	if parsed is Dictionary:
		var d: Dictionary = parsed
		if str(d.get("request_id", "")) == pending_request_id:
			agent_stream_updated.emit(d)


func _poll_outbox() -> void:
	if not FileAccess.file_exists(outbox_path):
		return
	var f: FileAccess = FileAccess.open(outbox_path, FileAccess.READ)
	if f == null:
		return
	var raw: String = f.get_as_text()
	f.close()
	var parsed: Variant = JSON.parse_string(raw)
	if not (parsed is Dictionary):
		return
	var d: Dictionary = parsed
	if str(d.get("request_id", "")) != pending_request_id:
		return

	var status_s: String = str(d.get("status", ""))
	var reply_s: String = str(d.get("reply", ""))
	if status_s == "working":
		if reply_s != "" and reply_s != last_working_notice:
			last_working_notice = reply_s
			ai_message.emit("AGENT", reply_s, "working")
	elif status_s == "done":
		pending_request_id = ""
		agent_stream_updated.emit({"active": false})
		_poll_checkpoints()
		var out_cmds_v: Variant = d.get("commands", [])
		if out_cmds_v is Array and not (out_cmds_v as Array).is_empty():
			live_commands_received.emit(out_cmds_v as Array, "CARBON-HIGH")
		var mod_files: Array = d.get("modified_files", []) if (d.get("modified_files", []) is Array) else []
		var do_reload: bool = bool(d.get("reload_scene", false))
		if do_reload:
			if auto_hot_reload:
				hot_reload_ready.emit(reply_s, mod_files)
			else:
				pending_reload_files = mod_files.duplicate()
				pending_reload_changed.emit(pending_reload_files)
				ai_message.emit("CARBON-HIGH", reply_s + "\n⚡ (Đang tắt Tự Động Hot-Reload — bấm [Hot-Reload Ngay] trong tab Update để áp dụng!)", "done")
		else:
			ai_message.emit("CARBON-HIGH", reply_s if reply_s != "" else "Đã hoàn tất!", "done")
	elif status_s == "error":
		pending_request_id = ""
		agent_stream_updated.emit({"active": false})
		ai_message.emit("LỖI AGENT", reply_s if reply_s != "" else "Không thể áp dụng sửa đổi.", "error")


static func read_recent_godot_logs(max_lines: int = 24) -> Array[String]:
	var log_path: String = "user://logs/godot.log"
	var out: Array[String] = []
	if not FileAccess.file_exists(log_path):
		return out
	var f: FileAccess = FileAccess.open(log_path, FileAccess.READ)
	if f == null:
		return out
	var txt: String = f.get_as_text()
	f.close()
	var all_lines: PackedStringArray = txt.split("\n", false)
	var start_i: int = maxi(0, all_lines.size() - max_lines)
	for i in range(start_i, all_lines.size()):
		var ln: String = all_lines[i].strip_edges()
		if ln != "":
			out.append(ln)
	return out


static func save_reload_snapshot(snapshot: Dictionary) -> void:
	var f: FileAccess = FileAccess.open(SNAPSHOT_PATH, FileAccess.WRITE)
	if f != null:
		f.store_string(JSON.stringify(snapshot, "  "))
		f.close()


static func consume_reload_snapshot() -> Dictionary:
	if not FileAccess.file_exists(SNAPSHOT_PATH):
		return {}
	var f: FileAccess = FileAccess.open(SNAPSHOT_PATH, FileAccess.READ)
	if f == null:
		return {}
	var raw: String = f.get_as_text()
	f.close()
	DirAccess.remove_absolute(ProjectSettings.globalize_path(SNAPSHOT_PATH))
	var parsed: Variant = JSON.parse_string(raw)
	return parsed if (parsed is Dictionary) else {}


static func _collect_reloadable_files(dir_res: String, out: Array[String]) -> void:
	var da: DirAccess = DirAccess.open(dir_res)
	if da == null:
		return
	da.list_dir_begin()
	var fname: String = da.get_next()
	while fname != "":
		if not fname.begins_with("."):
			var full: String = dir_res.path_join(fname)
			if da.current_is_dir():
				_collect_reloadable_files(full, out)
			elif fname.ends_with(".gd") or fname.ends_with(".gdshader"):
				out.append(full)
		fname = da.get_next()
	da.list_dir_end()


static func perform_hot_reload(tree: SceneTree, modified_files: Array = []) -> void:
	AssetLoader.clear_cache()
	LowPolyMeshKit.clear_cache()
	var targets: Array[String] = []
	if modified_files.is_empty():
		_collect_reloadable_files("res://scripts", targets)
		_collect_reloadable_files("res://shaders", targets)
	else:
		for fp in modified_files:
			var rel: String = str(fp).replace("\\", "/")
			if not rel.begins_with("res://"):
				rel = "res://" + rel.trim_prefix("/")
			if rel.ends_with(".gd") or rel.ends_with(".gdshader") or rel.ends_with(".tscn"):
				targets.append(rel)
	for rel_p in targets:
		if ResourceLoader.exists(rel_p):
			ResourceLoader.load(rel_p, "", ResourceLoader.CACHE_MODE_REPLACE)
	tree.reload_current_scene()
