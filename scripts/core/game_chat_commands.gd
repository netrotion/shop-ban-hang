class_name GameChatCommands
extends RefCounted

## Deterministic Minecraft-style '/' Slash Command Processor for Aetherfall: Terraria 3D2D.
## Zero AI dependency: every command maps directly to real gameplay systems, GameData.ITEMS,
## CampaignRoster.BOSSES, Player2D3D, SkyAndBackdrop, and MainGame helpers.

const COMMAND_SPECS: Array[Dictionary] = [
	{"cmd": "/help", "usage": "/help", "desc": "Xem danh sách lệnh chat"},
	{"cmd": "/give", "usage": "/give <item_id> [số_lượng]", "desc": "Nhận vật phẩm trong GameData"},
	{"cmd": "/summon", "usage": "/summon <boss|slime|raider|golem> [sl]", "desc": "Triệu hồi Boss hoặc quái"},
	{"cmd": "/tp", "usage": "/tp <x> <z> | /tp home", "desc": "Dịch chuyển tới tọa độ hoặc Thánh Địa"},
	{"cmd": "/time", "usage": "/time <day|sunset|night>", "desc": "Đổi thời gian sáng / chiều / đêm"},
	{"cmd": "/gamemode", "usage": "/gamemode <survival|creative>", "desc": "Chuyển chế độ Sinh Tồn / Sáng Tạo"},
	{"cmd": "/god", "usage": "/god [on|off]", "desc": "Bật / tắt chế độ Bất Tử"},
	{"cmd": "/heal", "usage": "/heal", "desc": "Hồi đầy HP, Mana & giải khống chế"},
	{"cmd": "/skin", "usage": "/skin <hero_id|next|list>", "desc": "Đổi ngoại hình nhân vật 24-view"},
	{"cmd": "/kill", "usage": "/kill [mobs|boss|all]", "desc": "Dọn quái thường hoặc Boss"},
	{"cmd": "/me", "usage": "/me <hành_động>", "desc": "Gửi dòng hành động biểu cảm (LAN)"},
	{"cmd": "/clear", "usage": "/clear", "desc": "Xóa khung lịch sử chat"},
]

const VALID_SKINS: Array[String] = [
	"hero_unicorn",
	"hero_purin",
	"hero_chiikawa",
	"hero_hachiware",
	"hero_usagi",
	"hero_courage_eggplant",
	"hero_tapi_potato",
	"hero_lollipop_kid",
	"hero_propeller_hamster",
	"hero_wanderer",
	"hero_vanguard",
]

const SKIN_SHORT_ALIASES: Dictionary = {
	"unicorn": "hero_unicorn",
	"kylan": "hero_unicorn",
	"purin": "hero_purin",
	"pudding": "hero_purin",
	"chiikawa": "hero_chiikawa",
	"hachiware": "hero_hachiware",
	"usagi": "hero_usagi",
	"courage": "hero_courage_eggplant",
	"eggplant": "hero_courage_eggplant",
	"tapi": "hero_tapi_potato",
	"potato": "hero_tapi_potato",
	"lollipop": "hero_lollipop_kid",
	"keomut": "hero_lollipop_kid",
	"hamster": "hero_propeller_hamster",
	"propeller": "hero_propeller_hamster",
	"chongchong": "hero_propeller_hamster",
	"wanderer": "hero_wanderer",
	"vanguard": "hero_vanguard",
}

const MOB_KINDS: Array[String] = ["slime", "raider", "golem"]


static func execute(raw_command: String, game: Node) -> Dictionary:
	var trimmed: String = raw_command.strip_edges()
	if not trimmed.begins_with("/"):
		return {"ok": false, "reply": "", "color": Color("#ff9d94")}

	var parts: PackedStringArray = _split_args(trimmed)
	if parts.is_empty():
		return {"ok": false, "reply": "Gõ /help để xem danh sách lệnh.", "color": Color("#ff9d94")}

	var cmd: String = parts[0].to_lower()
	match cmd:
		"/help", "/?":
			return _cmd_help()
		"/clear":
			return {"ok": true, "clear_chat": true, "reply": "", "color": Color("#b8f5c8")}
		"/me":
			if parts.size() < 2:
				return {"ok": false, "reply": "Cú pháp: /me <hành_động>", "color": Color("#ff9d94")}
			var action_txt: String = trimmed.substr(3).strip_edges()
			return {"ok": true, "emote": action_txt, "reply": "", "color": Color("#d8b8ff")}
		"/heal":
			return _cmd_heal(game)
		"/god":
			return _cmd_god(parts, game)
		"/gamemode", "/gm":
			return _cmd_gamemode(parts, game)
		"/time":
			return _cmd_time(parts, game)
		"/tp":
			return _cmd_tp(parts, game)
		"/skin":
			return _cmd_skin(parts, game)
		"/kill":
			return _cmd_kill(parts, game)
		"/give":
			return _cmd_give(parts, game)
		"/summon":
			return _cmd_summon(parts, game)
		_:
			return {
				"ok": false,
				"reply": "Không nhận diện lệnh '%s'. Gõ /help để xem danh sách lệnh." % cmd,
				"color": Color("#ff9d94"),
			}


static func get_command_hint(raw_input: String) -> String:
	if not raw_input.begins_with("/"):
		return ""
	var parts: PackedStringArray = _split_args(raw_input)
	if parts.is_empty() or (parts.size() == 1 and not raw_input.ends_with(" ")):
		var prefix: String = parts[0].to_lower() if not parts.is_empty() else "/"
		var matches: Array[String] = []
		for spec in COMMAND_SPECS:
			var c: String = String(spec["cmd"])
			if c.begins_with(prefix):
				matches.append(c)
		if matches.size() == 1:
			for spec in COMMAND_SPECS:
				if String(spec["cmd"]) == matches[0]:
					return "%s  —  %s  [Tab]" % [String(spec["usage"]), String(spec["desc"])]
		if not matches.is_empty():
			var shown: Array[String] = []
			for i in range(mini(matches.size(), 7)):
				shown.append(matches[i])
			return "Lệnh: " + "  ".join(shown) + (" ..." if matches.size() > 7 else "") + "  ([Tab] hoàn thiện)"
		return "Không tìm thấy lệnh khớp '%s' — gõ /help" % prefix

	var cmd: String = parts[0].to_lower()
	var arg1: String = parts[1].to_lower() if parts.size() >= 2 else ""
	match cmd:
		"/give":
			var sugg: Array[String] = _match_item_ids(arg1, 4)
			return "/give <item_id> [sl]  ·  Gợi ý: " + (", ".join(sugg) if not sugg.is_empty() else "sword_bloodmoon, item_potion_heal")
		"/summon":
			var sugg_s: Array[String] = _match_summon_targets(arg1, 4)
			return "/summon <boss|mob> [sl]  ·  Gợi ý: " + ", ".join(sugg_s)
		"/skin":
			var sugg_k: Array[String] = _match_skins(arg1, 4)
			return "/skin <hero_id>  ·  Gợi ý: " + ", ".join(sugg_k)
		"/time":
			return "/time <day | sunset | night>  —  Đổi bầu trời & ánh sáng"
		"/gamemode", "/gm":
			return "/gamemode <survival | creative>  —  Sinh tồn hoặc Bất tử Sáng tạo"
		"/god":
			return "/god [on | off]  —  Bật hoặc tắt chế độ Bất Tử"
		"/tp":
			return "/tp <x> <z> | /tp home | /tp <tên_npc>  —  Dịch chuyển tức thì"
		"/kill":
			return "/kill [mobs | boss | all]  —  Dọn quái hoặc Boss trên đấu trường"
		"/me":
			return "/me <hành_động>  —  Gửi thông điệp biểu cảm tới mọi người chơi"
		_:
			for spec in COMMAND_SPECS:
				if String(spec["cmd"]) == cmd:
					return "%s  —  %s" % [String(spec["usage"]), String(spec["desc"])]
			return "Gõ /help để xem toàn bộ danh sách lệnh."


static func complete_slash_input(raw_input: String) -> String:
	if not raw_input.begins_with("/"):
		return raw_input
	var ends_space: bool = raw_input.ends_with(" ")
	var parts: PackedStringArray = _split_args(raw_input)
	if parts.is_empty():
		return "/help"

	# Complete command token
	if parts.size() == 1 and not ends_space:
		var pref: String = parts[0].to_lower()
		for spec in COMMAND_SPECS:
			var c: String = String(spec["cmd"])
			if c.begins_with(pref):
				var needs_arg: bool = c in ["/give", "/summon", "/tp", "/time", "/gamemode", "/skin", "/kill", "/me"]
				return c + (" " if needs_arg else "")
		return raw_input

	# Complete first argument
	var cmd: String = parts[0].to_lower()
	var arg1: String = parts[1].to_lower() if parts.size() >= 2 else ""
	if parts.size() <= 2 and (not ends_space or parts.size() == 1):
		var cands: Array[String] = []
		match cmd:
			"/give":
				cands = _match_item_ids(arg1, 1)
			"/summon":
				cands = _match_summon_targets(arg1, 1)
			"/skin":
				cands = _match_skins(arg1, 1)
			"/time":
				for opt in ["day", "sunset", "night"]:
					if opt.begins_with(arg1):
						cands.append(opt)
			"/gamemode", "/gm":
				for opt in ["creative", "survival"]:
					if opt.begins_with(arg1):
						cands.append(opt)
			"/god":
				for opt in ["on", "off"]:
					if opt.begins_with(arg1):
						cands.append(opt)
			"/kill":
				for opt in ["mobs", "boss", "all"]:
					if opt.begins_with(arg1):
						cands.append(opt)
			"/tp":
				if "home".begins_with(arg1):
					cands.append("home")
				for nid in CampaignRoster.NPC_ORDER:
					if nid.begins_with(arg1) or nid.replace("npc_", "").begins_with(arg1):
						cands.append(nid.replace("npc_", ""))
		if not cands.is_empty():
			return cmd + " " + cands[0]
	return raw_input


static func _cmd_help() -> Dictionary:
	var lines: Array[String] = [
		"=== DANH SÁCH LỆNH CHAT ===",
		"/give <item_id> [sl] · /summon <boss|slime|raider|golem> [sl]",
		"/tp <x> <z> | /tp home · /time <day|sunset|night>",
		"/gamemode <survival|creative> · /god · /heal · /skin <hero_id>",
		"/kill [mobs|boss|all] · /me <hành_động> · /clear",
	]
	return {"ok": true, "lines": lines, "reply": "", "color": Color("#d8e6ff")}


static func _cmd_heal(game: Node) -> Dictionary:
	var p: Player2D3D = game.player
	p.hp = p.max_hp
	p.mana = float(p.max_mana)
	p.cc_timer = 0.0
	p.cc_type = ""
	game.audio.play_sfx("heal", 0.08, -4.0)
	game.vfx.spawn_burst(p.pos3 + Vector3(0.0, 1.0, 0.0), Color("#5cff8d"), 14, 4.6, true)
	return {
		"ok": true,
		"reply": "Đã hồi đầy %d HP & %d MP." % [p.max_hp, p.max_mana],
		"color": Color("#88f5a8"),
	}


static func _cmd_god(parts: PackedStringArray, game: Node) -> Dictionary:
	var p: Player2D3D = game.player
	if parts.size() >= 2:
		var v: String = parts[1].to_lower()
		if v in ["on", "1", "true", "bat"]:
			p.god_mode = true
		elif v in ["off", "0", "false", "tat"]:
			p.god_mode = false
		else:
			return {"ok": false, "reply": "Cú pháp: /god [on|off]", "color": Color("#ff9d94")}
	else:
		p.god_mode = not p.god_mode
	if p.god_mode:
		p.hp = p.max_hp
		p.mana = float(p.max_mana)
	return {
		"ok": true,
		"reply": "Chế độ Bất Tử: %s." % ("BẬT" if p.god_mode else "TẮT"),
		"color": Color("#ffe27c") if p.god_mode else Color("#d8e6ff"),
	}


static func _cmd_gamemode(parts: PackedStringArray, game: Node) -> Dictionary:
	if parts.size() < 2:
		return {"ok": false, "reply": "Cú pháp: /gamemode <survival|creative>", "color": Color("#ff9d94")}
	var mode: String = parts[1].to_lower()
	var p: Player2D3D = game.player
	if mode in ["creative", "c", "1", "god", "sangtao"]:
		p.god_mode = true
		p.hp = p.max_hp
		p.mana = float(p.max_mana)
		return {"ok": true, "reply": "Đã chuyển chế độ Sáng Tạo (Bất Tử + đầy HP/MP).", "color": Color("#ffe27c")}
	if mode in ["survival", "s", "0", "sinhton"]:
		p.god_mode = false
		return {"ok": true, "reply": "Đã chuyển chế độ Sinh Tồn.", "color": Color("#b8f5c8")}
	return {"ok": false, "reply": "Chế độ không hợp lệ '%s'. Dùng: survival hoặc creative." % mode, "color": Color("#ff9d94")}


static func _cmd_time(parts: PackedStringArray, game: Node) -> Dictionary:
	if parts.size() < 2:
		return {"ok": false, "reply": "Cú pháp: /time <day|sunset|night>", "color": Color("#ff9d94")}
	var arg: String = parts[1].to_lower()
	var idx: int = -1
	if arg in ["day", "0", "ngay", "sang"]:
		idx = 0
	elif arg in ["sunset", "dusk", "1", "chieu", "hoanghon"]:
		idx = 1
	elif arg in ["night", "2", "dem", "toi"]:
		idx = 2
	if idx < 0:
		return {"ok": false, "reply": "Cú pháp: /time <day|sunset|night>", "color": Color("#ff9d94")}
	game.sky.apply_preset(idx)
	game._sync_adaptive_bgm()
	return {
		"ok": true,
		"reply": "Đã đổi thời gian sang: %s." % game.sky.get_time_label(),
		"color": Color("#8ce8ff"),
	}


static func _cmd_tp(parts: PackedStringArray, game: Node) -> Dictionary:
	if parts.size() < 2:
		return {"ok": false, "reply": "Cú pháp: /tp <x> <z> hoặc /tp home", "color": Color("#ff9d94")}
	var p: Player2D3D = game.player
	var first: String = parts[1].to_lower()
	var target: Vector3 = p.pos3
	var label_dest: String = ""

	if first in ["home", "spawn", "hub"]:
		target = Vector3(0.0, 0.0, 2.0)
		label_dest = "Thánh Địa Khởi Nguyên (0, 2)"
	elif parts.size() >= 3 and parts[1].is_valid_float() and parts[2].is_valid_float():
		if parts.size() >= 4 and parts[3].is_valid_float():
			target = Vector3(
				clampf(parts[1].to_float(), -44.0, 44.0),
				clampf(parts[2].to_float(), 0.0, 24.0),
				clampf(parts[3].to_float(), -44.0, 44.0)
			)
		else:
			target = Vector3(
				clampf(parts[1].to_float(), -44.0, 44.0),
				0.0,
				clampf(parts[2].to_float(), -44.0, 44.0)
			)
		label_dest = "(%.1f, %.1f, %.1f)" % [target.x, target.y, target.z]
	else:
		# Try teleporting to an NPC by short name
		var found_npc: NpcActor = null
		for nid in CampaignRoster.NPC_ORDER:
			if nid.contains(first):
				found_npc = game.find_npc_by_id(nid)
				break
		if found_npc != null and is_instance_valid(found_npc):
			target = found_npc.pos3 + Vector3(0.0, 0.0, 1.8)
			label_dest = String(CampaignRoster.NPCS.get(found_npc.npc_id, {}).get("name", found_npc.npc_id))
		else:
			return {"ok": false, "reply": "Cú pháp: /tp <x> <z> hoặc /tp home", "color": Color("#ff9d94")}

	p.pos3 = target
	p.vel3 = Vector3.ZERO
	p.position = target
	game._cam_snap_next = true
	game.audio.play_sfx("dash", 0.14, -5.0)
	game.vfx.spawn_burst(target + Vector3(0.0, 1.0, 0.0), Color("#7ceeff"), 14, 4.8, true)
	return {"ok": true, "reply": "Đã dịch chuyển tới %s." % label_dest, "color": Color("#8ce8ff")}


static func _cmd_skin(parts: PackedStringArray, game: Node) -> Dictionary:
	var p: Player2D3D = game.player
	if parts.size() < 2 or parts[1].to_lower() == "list":
		var short_list: Array[String] = []
		for sid in VALID_SKINS:
			short_list.append(sid.replace("hero_", ""))
		return {
			"ok": true,
			"reply": "Skin khả dụng: " + ", ".join(short_list),
			"color": Color("#d8e6ff"),
		}
	var q: String = parts[1].to_lower()
	var resolved: String = ""
	if q == "next":
		var lbl_n: String = p.cycle_hero_skin()
		game.trigger_hero_transformation_vfx(p.hero_skin)
		game.audio.play_sfx("craft", 0.10, -5.0)
		return {"ok": true, "reply": "Đã đổi ngoại hình: %s." % lbl_n, "color": Color("#ffbeec")}

	if VALID_SKINS.has(q):
		resolved = q
	elif VALID_SKINS.has("hero_" + q):
		resolved = "hero_" + q
	elif SKIN_SHORT_ALIASES.has(q):
		resolved = String(SKIN_SHORT_ALIASES[q])
	else:
		for sid in VALID_SKINS:
			if sid.contains(q):
				resolved = sid
				break
	if resolved == "":
		return {"ok": false, "reply": "Không tìm thấy skin '%s'. Gõ /skin list để xem danh sách." % q, "color": Color("#ff9d94")}

	p.set_hero_skin(resolved)
	game.trigger_hero_transformation_vfx(resolved)
	game.audio.play_sfx("craft", 0.10, -5.0)
	return {"ok": true, "reply": "Đã hóa thân thành: %s." % p.get_hero_skin_label(), "color": Color("#ffbeec")}


static func _cmd_kill(parts: PackedStringArray, game: Node) -> Dictionary:
	var target: String = parts[1].to_lower() if parts.size() >= 2 else "mobs"
	match target:
		"mobs", "mob", "enemies":
			var n_m: int = game.clear_all_enemies(false)
			return {"ok": true, "reply": "Đã dọn %d quái thường trên sân." % n_m, "color": Color("#ffe27c")}
		"boss":
			if game.boss != null and is_instance_valid(game.boss):
				var bname: String = game.boss.display_name
				game.vfx.spawn_burst(game.boss.pos3 + Vector3(0.0, 1.5, 0.0), Color("#ff4252"), 18, 7.0, true)
				game.boss.queue_free()
				game.boss = null
				game._sync_adaptive_bgm()
				return {"ok": true, "reply": "Đã loại bỏ Boss %s khỏi đấu trường." % bname, "color": Color("#ffe27c")}
			return {"ok": true, "reply": "Hiện không có Boss nào trên đấu trường.", "color": Color("#d8e6ff")}
		"all":
			var n_all: int = game.clear_all_enemies(true)
			return {"ok": true, "reply": "Đã dọn toàn bộ %d mục tiêu (quái + Boss)." % n_all, "color": Color("#ffe27c")}
		_:
			return {"ok": false, "reply": "Cú pháp: /kill [mobs|boss|all]", "color": Color("#ff9d94")}


static func _cmd_give(parts: PackedStringArray, game: Node) -> Dictionary:
	if parts.size() < 2:
		return {"ok": false, "reply": "Cú pháp: /give <item_id> [số_lượng]", "color": Color("#ff9d94")}
	var q: String = parts[1].to_lower()
	var count: int = 1
	if parts.size() >= 3 and parts[2].is_valid_int():
		count = clampi(parts[2].to_int(), 1, 999)

	if q == "kit" or q == "starter":
		game.player.add_item("item_potion_heal", 10)
		game.player.add_item("item_potion_mana", 10)
		game.player.add_item("sword_bloodmoon", 1)
		game.player.add_item("acc_wings_starlight", 1)
		game.audio.play_sfx("craft", 0.08, -6.0)
		return {"ok": true, "reply": "Đã nhận gói trang bị chiến đấu (Huyết Nguyệt Kiếm, Cánh Ánh Sao, 10 Máu/Mana).", "color": Color("#88f5a8")}

	var resolved_id: String = _resolve_item_id(q)
	if resolved_id == "":
		return {"ok": false, "reply": "Không tìm thấy vật phẩm '%s'. Nhấn [Tab] sau /give để gợi ý." % parts[1], "color": Color("#ff9d94")}

	game.player.add_item(resolved_id, count)
	var iname: String = String(GameData.ITEMS[resolved_id].get("name", resolved_id))
	var gcol: Color = GameData.ITEMS[resolved_id].get("glow", Color("#88f5a8"))
	game.audio.play_sfx("craft", 0.10, -6.0)
	game.vfx.spawn_burst(game.player.pos3 + Vector3(0.0, 1.1, 0.0), gcol, 10, 3.8, false)
	return {
		"ok": true,
		"reply": "Đã nhận ×%d %s (%s)." % [count, iname, resolved_id],
		"color": Color("#88f5a8"),
	}


static func _cmd_summon(parts: PackedStringArray, game: Node) -> Dictionary:
	if parts.size() < 2:
		return {"ok": false, "reply": "Cú pháp: /summon <boss_id|slime|raider|golem> [số_lượng]", "color": Color("#ff9d94")}
	var q: String = parts[1].to_lower()
	var count: int = 1
	if parts.size() >= 3 and parts[2].is_valid_int():
		count = clampi(parts[2].to_int(), 1, 8)

	if MOB_KINDS.has(q):
		for i in range(count):
			var ang: float = TAU * float(i) / float(maxi(count, 1)) + randf_range(-0.25, 0.25)
			var dist: float = randf_range(5.2, 8.2)
			var sp := Vector3(
				clampf(game.player.pos3.x + cos(ang) * dist, -42.0, 42.0),
				0.0,
				clampf(game.player.pos3.z + sin(ang) * dist, -42.0, 42.0)
			)
			game._spawn_enemy(q, sp)
		game.audio.play_sfx("place", 0.10, -5.0)
		return {"ok": true, "reply": "Đã triệu hồi ×%d %s gần bạn." % [count, q.capitalize()], "color": Color("#ffe27c")}

	var resolved_boss: String = _resolve_boss_id(q)
	if resolved_boss != "":
		var ok: bool = game._try_summon_boss(true, resolved_boss)
		if ok:
			var bname: String = String(CampaignRoster.get_boss(resolved_boss).get("name", resolved_boss))
			return {"ok": true, "reply": "Đã triệu hồi Boss: %s!" % bname, "color": Color("#ff9e7c")}
		return {"ok": false, "reply": "Boss đó hiện đang có mặt trên đấu trường.", "color": Color("#ffe27c")}

	return {"ok": false, "reply": "Không tìm thấy mục tiêu '%s'. Dùng: slime, raider, golem hoặc tên/ID Boss." % parts[1], "color": Color("#ff9d94")}


static func _resolve_item_id(query: String) -> String:
	if GameData.ITEMS.has(query):
		return query
	# Prefix match on item_id
	for k in GameData.ITEMS.keys():
		var ks: String = String(k)
		if ks.to_lower().begins_with(query):
			return ks
	# Substring match on item_id or display name
	for k in GameData.ITEMS.keys():
		var ks: String = String(k)
		var nm: String = String(GameData.ITEMS[ks].get("name", "")).to_lower()
		if ks.to_lower().contains(query) or nm.contains(query):
			return ks
	return ""


static func _resolve_boss_id(query: String) -> String:
	if query == "boss":
		return "boss_malakor"
	if CampaignRoster.BOSSES.has(query):
		return query
	for bid in CampaignRoster.BOSS_ORDER:
		var info: Dictionary = CampaignRoster.get_boss(bid)
		var code: String = String(info.get("code", "")).to_lower()
		if code == query or bid.to_lower().contains(query):
			return bid
		var bname: String = String(info.get("name", "")).to_lower()
		if bname.contains(query):
			return bid
		var aliases: Variant = info.get("aliases", [])
		if aliases is Array:
			for al in aliases:
				if String(al).to_lower().contains(query):
					return bid
	return ""


static func _match_item_ids(prefix: String, max_count: int) -> Array[String]:
	var out: Array[String] = []
	var keys: Array = GameData.ITEMS.keys()
	keys.sort()
	for k in keys:
		var ks: String = String(k)
		if prefix == "" or ks.to_lower().begins_with(prefix):
			out.append(ks)
			if out.size() >= max_count:
				return out
	if prefix != "":
		for k in keys:
			var ks: String = String(k)
			if not out.has(ks) and ks.to_lower().contains(prefix):
				out.append(ks)
				if out.size() >= max_count:
					return out
	return out


static func _match_summon_targets(prefix: String, max_count: int) -> Array[String]:
	var out: Array[String] = []
	var pool: Array[String] = ["slime", "raider", "golem", "boss_malakor", "boss_x0_nihilus_abyssal_apocalypse"]
	for bid in CampaignRoster.BOSS_ORDER:
		if not pool.has(bid):
			pool.append(bid)
	for cand in pool:
		if prefix == "" or cand.to_lower().begins_with(prefix) or cand.to_lower().contains(prefix):
			out.append(cand)
			if out.size() >= max_count:
				return out
	return out


static func _match_skins(prefix: String, max_count: int) -> Array[String]:
	var out: Array[String] = []
	for sid in VALID_SKINS:
		var short_s: String = sid.replace("hero_", "")
		if prefix == "" or short_s.begins_with(prefix) or sid.begins_with(prefix):
			out.append(short_s)
			if out.size() >= max_count:
				return out
	return out


static func _split_args(raw: String) -> PackedStringArray:
	var out := PackedStringArray()
	for tok in raw.strip_edges().split(" ", false):
		var s: String = tok.strip_edges()
		if s != "":
			out.append(s)
	return out
