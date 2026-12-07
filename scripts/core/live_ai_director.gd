class_name LiveAiDirector
extends RefCounted

## Layer 1 & Unified Structured In-Game AI Command Engine (< 3ms instant execution!).
## Supports:
##   1) Natural Vietnamese (with or without diacritics), English, typos ("triệu hồi boxx", "gollem", "itmes"),
##      and multi-clause compound prompts ("triệu hồi boxx và lấy 10 tinh thể aether, kiếm lục bảo").
##   2) Direct /slash commands (/summon, /boss, /give, /drop, /equip, /items, /build, /node, /tp, /stat, /clear...).
##   3) Universal 45-Item Catalog & Category Pack Resolver synced directly with GameData.ITEMS.
##   4) Structured JSON Command Batch Executor (`execute_command_batch`) shared by BOTH instant NLU
##      AND the Layer 2 Antigravity Carbon-High Agent (`live_bridge/live_commands.json` & `outbox_reply.json`).
##   5) Smart live autocomplete suggestions (`suggest_completions`) for the [Tab] Lumina AI Chat!

const ITEM_ALIASES: Dictionary = {
	"pickaxe_copper": ["cup dong", "copper pickaxe", "pickaxe copper", "cup khoi dau", "cup thuong"],
	"pickaxe_iron": ["cup sat co", "cup sat", "iron pickaxe", "pickaxe iron"],
	"pickaxe_aether": ["cup tinh the aether", "cup aether", "cup tinh the", "cup cuoi", "aether pickaxe", "pickaxe aether"],
	"sword_explorer": ["doan kiem tinh the aether", "doan kiem", "kiem aether", "kiem khoi dau", "kiem thuong", "explorer sword", "shortsword"],
	"sword_rune": ["linh kiem aether", "linh kiem", "kiem luc bao", "kiem co ngu", "kiem xanh", "rune sword", "sword rune"],
	"sword_bloodmoon": ["huyet nguyet dai kiem", "dai kiem", "huyet nguyet kiem", "kiem huyet nguyet", "kiem do", "kiem cuoi", "bloodmoon sword", "bloodmoon", "greatsword"],
	"summon_terraprisma": ["terraprisma", "thanh kiem quang lang", "kiem quang lang", "13 kiem", "summon terraprisma", "vu khi trieu hoi", "kiem cau vong"],
	"staff_starlight": ["truong tinh quang", "truong sao", "gay phep", "truong phep", "truong", "starlight staff", "staff", "wand"],
	"item_torch": ["dai lua", "duoc 3d", "duoc", "den lua", "torch"],
	"skin_chiikawa": ["gay hong chiikawa", "gay chiikawa", "sasumata", "bua chiikawa"],
	"skin_hachiware": ["no meo xanh hachiware", "no meo", "no hachiware", "bua hachiware"],
	"skin_usagi": ["truong tho vang usagi", "truong tho", "gay tho", "bua usagi"],
	"skin_purin": ["mu beret purin", "mu purin", "beret purin", "bua purin"],
	"skin_unicorn": ["tu va ky lan", "tu va", "sung ky lan", "bua ky lan"],
	"skin_courage_eggplant": ["chu cho nhut nhat", "cho nhut nhat", "courage", "cho hong", "bua courage", "skin courage", "do ca tim", "ca tim courage"],
	"skin_tapi_potato": ["tapi potato", "tapi", "tapioca", "khoai tay", "be khoai tay", "goi bim bim", "bim bim", "bua tapi", "skin tapi", "snack hong"],
	"skin_lollipop_kid": ["chong chong", "be chong chong", "keo mut", "lollipop", "lollipop kid", "skin chong chong", "bua chong chong", "mu chong chong"],
	"skin_propeller_hamster": ["hamster chong chong", "be hamster", "chuot hamster", "propeller hamster", "hamster keo hong", "hamster ba lo", "bua hamster", "skin hamster"],
	"weapon_rainbow_lollipop": ["keo mut xoáy", "keo mut cau vong", "cay keo mut", "keo mut", "rainbow lollipop", "lollipop"],
	"armor_vanguard": ["giap long huyet", "ao long huyet", "giap than do", "giap do", "vanguard chest", "vanguard armor"],
	"item_workbench": ["ban che tao", "ban tho", "workbench", "crafting table"],
	"item_furnace": ["lo nung da", "lo nung", "lo ren", "furnace", "forge"],
	"item_brick": ["tru tuong da", "tuong da", "tru da", "gach da", "gach", "brick", "pillar"],
	"item_banner_frame": ["khung anh banner 3d", "khung anh banner", "khung anh", "khung tranh", "bang anh", "banner frame", "picture frame", "banner", "tranh treo"],
	"item_wood": ["go soi", "bo go", "go", "cui", "oak wood", "wood", "log"],
	"item_stone": ["da tang", "cuc da", "da", "stone", "rock"],
	"item_gel": ["gel tinh the", "gel slime", "gel", "nhon"],
	"item_lens": ["hon cot hac am", "hon cot", "mat quy", "lens", "soul"],
	"item_ore_copper": ["quang dong", "copper ore"],
	"item_ore_iron": ["quang sat", "iron ore"],
	"item_ore_crimson": ["quang huyet tinh", "quang huyet", "huyet tinh", "quang do", "crimson ore"],
	"item_crystal_aether": ["tinh the aether", "tinh the", "pha le", "aether crystal", "crystal"],
	"item_bar_copper": ["thoi dong", "phoi dong", "copper bar", "copper ingot"],
	"item_bar_iron": ["thoi sat", "phoi sat", "iron bar", "iron ingot"],
	"item_bar_aether": ["thoi aether", "phoi aether", "aether bar", "aether ingot"],
	"item_core_crimson": ["loi hu khong", "loi boss", "tim boss", "crimson core", "boss core"],
	"item_potion_heal": ["binh mau do", "binh mau", "thuoc mau", "mau do", "heal potion", "health potion", "hp potion", "potion"],
	"item_potion_mana": ["binh mana tinh quang", "binh mana", "thuoc mana", "mana potion", "mp potion"],
	"item_boss_idol": ["an trieu hoi malakor", "an trieu hoi", "an malakor", "tuong boss", "boss idol", "summon idol"],
	"helm_copper": ["mu dong tham hiem", "mu dong", "non dong", "copper helm", "copper helmet"],
	"chest_copper": ["ao giap dong", "giap nguc dong", "ao dong", "copper chest"],
	"greaves_copper": ["quan giap dong", "giap chan dong", "quan dong", "ung dong", "copper greaves"],
	"helm_vanguard": ["mu long huyet", "mu ho ve", "mu rong", "mu do", "vanguard helm"],
	"greaves_vanguard": ["ung giap long huyet", "ung long huyet", "quan long huyet", "quan do", "vanguard greaves"],
	"helm_aether": ["vuong mien tinh the aether", "vuong mien aether", "mu aether", "mu tinh the", "aether helm"],
	"chest_aether": ["chien giap tinh the aether", "chien giap aether", "ao aether", "giap nguc aether", "aether chest"],
	"greaves_aether": ["giap chan tinh the aether", "giap chan aether", "quan aether", "ung aether", "aether greaves"],
	"acc_hermes_boots": ["giay canh hermes", "giay hermes", "giay chay nhanh", "ung gio", "hermes", "boots"],
	"acc_cloud_bottle": ["binh may nhay doi", "binh may", "nhay doi", "cloud bottle", "double jump"],
	"acc_dash_shield": ["khien huc hu khong", "khien huc", "khien luot", "khien", "dash shield", "shield"],
	"acc_mana_flower": ["hoa mana tinh van", "hoa mana", "mana flower"],
	"acc_warrior_emblem": ["an chien binh huyen thoai", "an chien binh", "huy hieu chien binh", "huy hieu", "warrior emblem", "emblem"],
}


static func fold_vn(text: String) -> String:
	var s: String = text.to_lower()
	const MAP: Array[Array] = [
		["àáạảãâầấậẩẫăằắặẳẵ", "a"],
		["èéẹẻẽêềếệểễ", "e"],
		["ìíịỉĩ", "i"],
		["òóọỏõôồốộổỗơờớợởỡ", "o"],
		["ùúụủũưừứựửữ", "u"],
		["ỳýỵỷỹ", "y"],
		["đ", "d"],
	]
	for pair in MAP:
		var chars: String = String(pair[0])
		var rep: String = String(pair[1])
		for ci in range(chars.length()):
			var ch: String = chars.substr(ci, 1)
			if s.find(ch) != -1:
				s = s.replace(ch, rep)
	var out: String = ""
	var prev_sp: bool = true
	for i in range(s.length()):
		var c: String = s.substr(i, 1)
		var code: int = c.unicode_at(0)
		var is_ok: bool = (
			(code >= 97 and code <= 122)
			or (code >= 48 and code <= 57)
			or c == "_" or c == "/" or c == "@" or c == "." or c == "-" or c == "+"
		)
		if is_ok:
			out += c
			prev_sp = false
		else:
			if not prev_sp:
				out += " "
				prev_sp = true
	return out.strip_edges()


static func _tokenize(folded: String) -> Array[String]:
	var res: Array[String] = []
	var parts: PackedStringArray = folded.split(" ", false)
	for p in parts:
		var t: String = p.strip_edges()
		if t != "":
			res.append(t)
	return res


static func _edit_dist(a: String, b: String) -> int:
	var la: int = a.length()
	var lb: int = b.length()
	if la == 0:
		return lb
	if lb == 0:
		return la
	if abs(la - lb) > 3:
		return 99
	var prev: PackedInt32Array = PackedInt32Array()
	prev.resize(lb + 1)
	var cur: PackedInt32Array = PackedInt32Array()
	cur.resize(lb + 1)
	for j in range(lb + 1):
		prev[j] = j
	for i in range(1, la + 1):
		cur[0] = i
		var ca: int = a.unicode_at(i - 1)
		for j in range(1, lb + 1):
			var cost: int = 0 if ca == b.unicode_at(j - 1) else 1
			var del_c: int = prev[j] + 1
			var ins_c: int = cur[j - 1] + 1
			var sub_c: int = prev[j - 1] + cost
			cur[j] = mini(mini(del_c, ins_c), sub_c)
		for j in range(lb + 1):
			prev[j] = cur[j]
	return prev[lb]


static func _has_any(folded: String, keywords: Array[String]) -> bool:
	for k in keywords:
		if folded.find(k) != -1:
			return true
	return false


static func _has_word(tokens: Array[String], targets: Array[String]) -> bool:
	for tok in tokens:
		if targets.has(tok):
			return true
	return false


static func _has_fuzzy_word(tokens: Array[String], targets: Array[String], max_d: int = 1) -> bool:
	for tok in tokens:
		for tgt in targets:
			if tok == tgt:
				return true
			if tok.length() >= 3 and tgt.length() >= 3:
				var allowed: int = max_d if tok.length() >= 4 else 1
				if _edit_dist(tok, tgt) <= allowed:
					return true
	return false


static func _has_boss_mention(folded: String, tokens: Array[String]) -> bool:
	if _has_any(folded, ["malakor", "chua te", "con trum", "boss", "boxx", "boos", "bosss", "b0ss"]):
		return true
	if _has_word(tokens, ["bos", "trum", "box"]):
		return true
	return _has_fuzzy_word(tokens, ["boss", "malakor"], 2)


static func _extract_number(text: String, default_val: float) -> float:
	var rx := RegEx.new()
	rx.compile("([0-9]+(?:\\.[0-9]+)?)")
	var m: RegExMatch = rx.search(text)
	if m != null:
		return float(m.get_string(1))
	return default_val


static func _extract_all_numbers(text: String) -> Array[float]:
	var out: Array[float] = []
	var rx := RegEx.new()
	rx.compile("(-?[0-9]+(?:\\.[0-9]+)?)")
	for m in rx.search_all(text):
		out.append(float(m.get_string(1)))
	return out


static func resolve_item_id(folded_query: String) -> String:
	var q: String = folded_query.strip_edges()
	if q == "":
		return ""
	# Remove leading numbers & filler words for pure item name scoring
	var q_tokens_raw: Array[String] = _tokenize(q)
	var stop_words: Array[String] = [
		"lay", "cho", "toi", "minh", "xin", "nhan", "them", "mua", "can", "give", "get", "add",
		"drop", "rot", "tha", "vut", "quang", "nem", "equip", "mac", "deo", "cam", "trang", "bi", "che", "tao", "ren", "craft",
		"cai", "cay", "chiec", "mon", "vien", "con", "bo", "goi", "vao", "tui", "kho", "do", "mot", "vai",
		"it", "them", "ra", "dat", "truoc", "mat", "giup", "voi", "nhe", "nha", "di", "ngay", "luon",
		"/give", "/drop", "/equip", "/craft", "/item", "item", "items", "vat", "pham",
	]
	var clean_toks: Array[String] = []
	for t in q_tokens_raw:
		if t.is_valid_float() or t.is_valid_int():
			continue
		if stop_words.has(t):
			continue
		clean_toks.append(t)
	var clean_q: String = " ".join(clean_toks)
	if clean_q == "":
		return ""

	if GameData.ITEMS.has(clean_q):
		return clean_q
	for tok in clean_toks:
		if GameData.ITEMS.has(tok):
			return tok

	var best_id: String = ""
	var best_score: int = 0
	var padded_q: String = " " + clean_q + " "

	for id_v in GameData.ITEMS.keys():
		var item_id: String = String(id_v)
		var info: Dictionary = GameData.ITEMS[item_id]
		var folded_name: String = fold_vn(String(info.get("name", "")))
		var sc: int = 0

		if clean_q == item_id:
			sc = 200
		elif clean_q == folded_name:
			sc = 180
		elif padded_q.find(" " + folded_name + " ") != -1:
			sc = maxi(sc, 145 + folded_name.length())
		elif folded_name.find(clean_q) != -1 and clean_q.length() >= 4:
			sc = maxi(sc, 105 + clean_q.length())

		if ITEM_ALIASES.has(item_id):
			var aliases: Array = ITEM_ALIASES[item_id]
			for al_v in aliases:
				var al: String = String(al_v)
				if clean_q == al:
					sc = maxi(sc, 175 + al.length())
				elif padded_q.find(" " + al + " ") != -1:
					sc = maxi(sc, 120 + al.length() * 2)
				elif al.length() >= 4 and clean_q.find(al) != -1:
					sc = maxi(sc, 96 + al.length())
				elif clean_q.length() >= 4 and al.find(clean_q) != -1:
					sc = maxi(sc, 84 + clean_q.length())

		# Fuzzy token overlap against folded item name + ID tokens
		var name_toks: Array[String] = _tokenize(folded_name + " " + item_id.replace("_", " "))
		var matched_toks: int = 0
		for ct in clean_toks:
			if ct.length() < 2:
				continue
			for nt in name_toks:
				if ct == nt:
					matched_toks += 2
					break
				elif ct.length() >= 4 and nt.length() >= 4 and _edit_dist(ct, nt) <= 1:
					matched_toks += 1
					break
		if matched_toks >= 2:
			sc = maxi(sc, 58 + matched_toks * 14)

		if sc > best_score:
			best_score = sc
			best_id = item_id

	return best_id if best_score >= 76 else ""


static func _split_clauses(raw_prompt: String) -> Array[String]:
	var s: String = raw_prompt.strip_edges()
	for sep in ["\n", ";", " rồi ", " sau đó ", " sau do ", " và ", " va ", " cùng ", " cung ", " kèm ", " kem ", " với ", " voi ", " and ", " plus ", ","]:
		s = s.replace(sep, "|")
	var out: Array[String] = []
	for part in s.split("|", false):
		var p: String = part.strip_edges()
		if p != "":
			out.append(p)
	return out


static func execute(raw_prompt: String, game: Node) -> Dictionary:
	var prompt: String = raw_prompt.strip_edges()
	if prompt == "":
		return {"handled": true, "needs_code_edit": false, "is_command": false, "reply": "Hãy nhập lệnh trực tiếp (VD: 'triệu hồi boss', 'lấy items', 'lấy 10 tinh thể') hoặc mô tả điều bạn muốn sửa!"}

	var low: String = prompt.to_lower()
	var folded: String = fold_vn(prompt)
	var toks: Array[String] = _tokenize(folded)

	# 1. Explicit Antigravity deep code/shader/UI/feature edit routing
	if low.begins_with("@ai") or low.begins_with("/code") or low.begins_with("/edit") or _has_any(folded, [
		"sua code", "sua file", "sua shader", "chinh shader", "them tinh nang", "viet lai",
		"tao boss moi", "tao vu khi moi", "tao quai moi", "doi sprite", "sua giao dien",
		"sua ui", "them nut", "fix bug", "sua loi", "refactor", "doi font", "chinh code",
	]):
		return {"handled": false, "needs_code_edit": true, "is_command": false, "reply": ""}

	# 2. Friendly greetings
	if folded in ["hello", "hi", "hey", "yo", "alo", "test", "ok", "oke", "okay", "chao", "xin chao", "chao ban", "hi ai", "hello ai"] or _has_any(folded, ["ban la ai", "cam on", "thanks", "thank you"]):
		return {
			"handled": true,
			"needs_code_edit": false,
			"is_command": false,
			"reply": (
				"Xin chào! Mình là Lumina AI — có thể CHẠY LỆNH TRỰC TIẾP trong game ngay lập tức:\n"
				+ "• Triệu hồi: 'triệu hồi boss', 'triệu hồi boss phase 3', 'gọi 3 golem và 2 kỵ sĩ', 'hạ boss'\n"
				+ "• Lấy đồ: 'lấy items', 'lấy 20 gỗ, 5 bình máu và huyết nguyệt đại kiếm', 'rớt 5 tinh thể', '/items'\n"
				+ "• Thế giới & Nhân vật: 'xây đấu trường', 'ban đêm', 'bất tử', 'zoom 70', 'đổi chiikawa'\n"
				+ "• Sửa code thật: gõ 'sửa ...' hoặc khóa [🔒 Sửa Code] để Carbon-High sửa mã nguồn & Hot-Reload!"
			),
		}

	# 3. Obsidian Gameplay Knowledge Graph queries (<2ms!)
	if low.begins_with("tra cứu ") or low.begins_with("tra cuu ") or low.begins_with("kg "):
		var q_kg: String = prompt.substr(prompt.find(" ") + 1).strip_edges()
		if low.begins_with("tra cứu ") or low.begins_with("tra cuu "):
			q_kg = prompt.substr(8).strip_edges()
		return {"handled": true, "needs_code_edit": false, "is_command": false, "reply": _query_kg_snapshot(q_kg)}

	if _has_any(folded, ["mo obsidian", "obsidian", "kho tri thuc", "graph tri thuc"]):
		var summary_txt: String = _format_kg_overview()
		if not game.qa_mode and _has_any(folded, ["mo", "obsidian"]):
			var v_abs: String = ProjectSettings.globalize_path("res://vault")
			OS.shell_open("obsidian://open?path=" + v_abs.uri_encode())
			summary_txt += "\n• Đã gửi lệnh mở Vault trực tiếp trong ứng dụng Obsidian!"
		return {"handled": true, "needs_code_edit": false, "is_command": false, "reply": summary_txt}

	# 4. Help & Full 45-Item Directory
	if folded in ["help", "?", "/help", "/lenh"] or _has_any(folded, ["tro giup", "huong dan", "danh sach lenh"]):
		return {
			"handled": true,
			"needs_code_edit": false,
			"is_command": false,
			"reply": (
				"BẢNG LỆNH AI TRỰC TIẾP TRONG GAME (<3ms — hỗ trợ tiếng Việt tự nhiên, không dấu & /slash):\n"
				+ "• Boss & Quái: 'triệu hồi boss', 'boss phase 2/3', 'chiêu thiên giáng/xoáy đạn/mưa trụ', 'gọi 3 golem', 'sấm sét diệt quái', 'hạ boss'\n"
				+ "• Lấy & Rớt Items (đủ 45 món): 'lấy items', 'lấy 20 gỗ và kiếm lục bảo', 'rớt 5 bình máu', 'lấy hết vũ khí/giáp/phụ kiện/tất cả items', '/items'\n"
				+ "• Trang bị & Skin: 'mặc bộ aether/đồng/long huyết', 'full đồ cuối', 'đổi chiikawa/hachiware/usagi/purin/kỳ lân/kaelen'\n"
				+ "• Xây dựng & Môi trường: 'đặt bàn chế tạo/lò nung', 'xây đấu trường', 'thêm 4 cây hoa', 'ban ngày/hoàng hôn/ban đêm/huyết nguyệt', 'nhạc boss/hang'\n"
				+ "• Chỉ số & Camera: 'bất tử', 'hồi đầy', 'tốc độ 1.8', 'sát thương 3', 'zoom 70', 'góc thứ nhất', '/tp 0 0', 'reset'"
			),
		}

	if folded in ["/items", "/list", "items", "list items"] or _has_any(folded, ["danh sach item", "xem item", "tat ca ten item", "co nhung item nao", "co gi trong kho"]):
		return {"handled": true, "needs_code_edit": false, "is_command": false, "reply": _format_item_catalog()}

	if folded in ["/bosses", "/boss list", "boss list", "list boss"] or _has_any(folded, ["danh sach boss", "xem boss", "tat ca boss", "19 boss"]):
		return {"handled": true, "needs_code_edit": false, "is_command": false, "reply": _format_boss_catalog()}

	if folded in ["/npcs", "/npc list", "npc list", "list npc"] or _has_any(folded, ["danh sach npc", "xem npc", "tat ca npc", "6 npc"]):
		return {"handled": true, "needs_code_edit": false, "is_command": false, "reply": _format_npc_catalog()}

	# 5. Parse Slash Commands or Multi-Clause Natural-Language Commands into Structured Action Dicts!
	var cmds: Array = []
	if prompt.begins_with("/"):
		cmds = _parse_slash_command(prompt, folded, toks)
	else:
		cmds = _parse_natural_clauses(prompt)

	if not cmds.is_empty():
		var batch_res: Dictionary = execute_command_batch(cmds, game)
		if bool(batch_res.get("handled", false)):
			return {
				"handled": true,
				"needs_code_edit": false,
				"is_command": true,
				"reply": String(batch_res.get("reply", "Đã thực thi!")),
				"actions": batch_res.get("actions", []),
			}

	# Anything deeper/custom -> dispatch to Antigravity Carbon-High Live Daemon (which can ALSO emit live_commands!)
	return {"handled": false, "needs_code_edit": true, "is_command": false, "reply": ""}


static func _parse_slash_command(raw_prompt: String, folded: String, toks: Array[String]) -> Array:
	var cmds: Array = []
	if toks.is_empty():
		return cmds
	var head: String = toks[0]
	var rest_folded: String = folded.substr(head.length()).strip_edges()
	var rest_toks: Array[String] = _tokenize(rest_folded)

	match head:
		"/npc":
			var req_npc: String = CampaignRoster.find_npc_id(rest_folded)
			if req_npc != "":
				cmds.append({"op": "interact_npc", "npc_id": req_npc})
			else:
				cmds.append({"op": "list_npcs"})
		"/summon", "/spawn", "/boss":
			var slash_bid: String = CampaignRoster.find_boss_id(rest_folded)
			if head == "/boss" and _has_any(rest_folded, ["list", "danh sach", "all"]):
				cmds.append({"op": "list_bosses"})
			elif head == "/boss" or slash_bid != "" or _has_boss_mention(rest_folded, rest_toks) or rest_folded == "":
				if _has_any(rest_folded, ["defeat", "after", "ket lieu", "tan vo"]):
					cmds.append({"op": "boss_action", "sub": "defeat_demo", "boss_id": slash_bid})
				elif _has_any(rest_folded, ["kill", "ha", "giet"]):
					cmds.append({"op": "boss_action", "sub": "kill"})
				elif _has_any(rest_folded, ["phase4", "phase 4", "pha 4", "p4"]):
					cmds.append({"op": "summon_boss", "phase": 4, "boss_id": slash_bid})
				elif _has_any(rest_folded, ["phase3", "phase 3", "p3"]):
					cmds.append({"op": "summon_boss", "phase": 3, "boss_id": slash_bid})
				elif _has_any(rest_folded, ["phase2", "phase 2", "p2"]):
					cmds.append({"op": "summon_boss", "phase": 2, "boss_id": slash_bid})
				elif _has_any(rest_folded, ["cleave", "meteor", "guillotine", "vortex", "ambush", "charge", "thien giang", "mua tru", "xoay dan"]):
					cmds.append({"op": "boss_action", "sub": "pipeline", "pipeline": rest_folded})
				else:
					cmds.append({"op": "summon_boss", "phase": 1, "boss_id": slash_bid})
			elif _has_fuzzy_word(rest_toks, ["golem"], 1):
				cmds.append({"op": "spawn_mob", "mob": "golem", "count": clampi(int(_extract_number(rest_folded, 2.0)), 1, 12)})
			elif _has_fuzzy_word(rest_toks, ["raider"], 1):
				cmds.append({"op": "spawn_mob", "mob": "raider", "count": clampi(int(_extract_number(rest_folded, 2.0)), 1, 12)})
			elif _has_fuzzy_word(rest_toks, ["slime"], 1):
				cmds.append({"op": "spawn_mob", "mob": "slime", "count": clampi(int(_extract_number(rest_folded, 3.0)), 1, 12)})
		"/terraprisma", "/tp13":
			var tp_c: int = clampi(int(_extract_number(rest_folded, 13.0)), 1, 13)
			cmds.append({"op": "summon_terraprisma", "count": tp_c})
		"/die", "/death", "/rip":
			cmds.append({"op": "demo_death"})
		"/give", "/item", "/get":
			if rest_folded == "" or rest_folded in ["all", "tat ca"]:
				cmds.append({"op": "give_pack", "pack": "all_items" if rest_folded != "" else "starter"})
			else:
				var iid: String = resolve_item_id(rest_folded)
				if iid != "":
					var cnt: int = clampi(int(_extract_number(rest_folded, 1.0)), 1, 99)
					cmds.append({"op": "give_item", "item_id": iid, "count": cnt, "select": true})
		"/drop":
			if rest_folded == "" or _has_any(rest_folded, ["dang cam", "held", "hand", "tren tay"]):
				cmds.append({"op": "drop_held", "all": _has_any(rest_folded, ["het", "all", "ca chong", "tat ca"])})
			else:
				var did: String = resolve_item_id(rest_folded)
				if did != "":
					var dcnt: int = clampi(int(_extract_number(rest_folded, 3.0)), 1, 30)
					cmds.append({"op": "drop_item", "item_id": did, "count": dcnt})
		"/equip":
			if _has_any(rest_folded, ["aether", "cuoi"]):
				cmds.append({"op": "equip_set", "set_id": "aether"})
			elif _has_any(rest_folded, ["vanguard", "long huyet", "do"]):
				cmds.append({"op": "equip_set", "set_id": "vanguard"})
			elif _has_any(rest_folded, ["copper", "dong"]):
				cmds.append({"op": "equip_set", "set_id": "copper"})
			else:
				var eid: String = resolve_item_id(rest_folded)
				if eid != "":
					cmds.append({"op": "equip_item", "item_id": eid})
		"/craft":
			var cid: String = resolve_item_id(rest_folded)
			if cid != "":
				cmds.append({"op": "craft_item", "item_id": cid, "count": clampi(int(_extract_number(rest_folded, 1.0)), 1, 20)})
		"/build", "/place":
			if _has_any(rest_folded, ["arena", "dau truong"]):
				cmds.append({"op": "place_structure", "struct_id": "arena", "count": 8})
			elif _has_any(rest_folded, ["furnace", "lo nung"]):
				cmds.append({"op": "place_structure", "struct_id": "furnace", "count": 1})
			elif _has_any(rest_folded, ["workbench", "ban che tao"]):
				cmds.append({"op": "place_structure", "struct_id": "workbench", "count": 1})
			elif _has_any(rest_folded, ["banner", "khung anh", "khung tranh", "tranh"]):
				cmds.append({"op": "place_structure", "struct_id": "banner_frame", "count": 1})
			elif _has_any(rest_folded, ["pillar", "wall", "tuong", "tru"]):
				cmds.append({"op": "place_structure", "struct_id": "wall_pillar", "count": clampi(int(_extract_number(rest_folded, 2.0)), 1, 8)})
			else:
				cmds.append({"op": "place_structure", "struct_id": "torch_brazier", "count": clampi(int(_extract_number(rest_folded, 4.0)), 1, 10)})
		"/tp", "/teleport":
			var nums: Array[float] = _extract_all_numbers(raw_prompt)
			if nums.size() >= 2:
				cmds.append({"op": "teleport", "x": clampf(nums[0], -38.0, 38.0), "z": clampf(nums[1], -36.0, 36.0), "label": "Tọa độ (" + str(int(round(nums[0]))) + ", " + str(int(round(nums[1]))) + ")"})
			else:
				cmds.append({"op": "teleport", "x": 0.0, "z": 1.5, "label": "Tâm Mặt Phẳng Sandbox (0, 0)"})
		"/god":
			cmds.append({"op": "set_stat", "stat": "god", "value": -1})
		"/heal":
			cmds.append({"op": "set_stat", "stat": "heal", "value": 1})
			cmds.append({"op": "set_stat", "stat": "mana_full", "value": 1})
		"/sky", "/time":
			if _has_any(rest_folded, ["blood", "huyet"]):
				cmds.append({"op": "set_sky", "preset": "bloodmoon"})
			elif _has_any(rest_folded, ["night", "dem"]):
				cmds.append({"op": "set_sky", "preset": "night"})
			elif _has_any(rest_folded, ["dusk", "sunset", "hoang hon"]):
				cmds.append({"op": "set_sky", "preset": "dusk"})
			else:
				cmds.append({"op": "set_sky", "preset": "day"})
		"/bgm", "/music":
			if _has_any(rest_folded, ["mute", "off", "tat"]):
				cmds.append({"op": "set_bgm", "track": "mute"})
			elif _has_any(rest_folded, ["auto", "tu dong"]):
				cmds.append({"op": "set_bgm", "track": "auto"})
			elif _has_any(rest_folded, ["title", "menu", "dao dau"]):
				cmds.append({"op": "set_bgm", "track": "title"})
			elif _has_any(rest_folded, ["town", "lang", "thanh dia"]):
				cmds.append({"op": "set_bgm", "track": "town_day"})
			elif _has_any(rest_folded, ["cosmic", "final", "aetherion", "omega", "kien tao"]):
				cmds.append({"op": "set_bgm", "track": "boss_cosmic_final"})
			elif _has_any(rest_folded, ["carnival", "pierrot", "samhain", "bi ngo", "vu hoi"]):
				cmds.append({"op": "set_bgm", "track": "boss_carnival"})
			elif _has_any(rest_folded, ["abyss", "eclipse", "nhat thuc", "thalassor", "solaris", "aurea"]):
				cmds.append({"op": "set_bgm", "track": "boss_abyss_eclipse"})
			elif _has_any(rest_folded, ["clockwork", "banh rang", "castor", "pollux", "skydrake"]):
				cmds.append({"op": "set_bgm", "track": "boss_clockwork"})
			elif _has_any(rest_folded, ["wild", "hive", "vespera", "sylvanus", "ouroboros", "rung sau"]):
				cmds.append({"op": "set_bgm", "track": "boss_wild_hive"})
			elif _has_any(rest_folded, ["crypt", "orbis", "ossian", "cau hon"]):
				cmds.append({"op": "set_bgm", "track": "boss_crypt"})
			elif _has_any(rest_folded, ["royal", "gelora", "hanami", "hoang gia"]):
				cmds.append({"op": "set_bgm", "track": "boss_royal"})
			elif _has_any(rest_folded, ["empress", "hardmode", "nu hoang", "cau vong", "cuc quang", "seraphina"]):
				cmds.append({"op": "set_bgm", "track": "boss_empress"})
			elif _has_any(rest_folded, ["boss"]):
				cmds.append({"op": "set_bgm", "track": "boss"})
			elif _has_any(rest_folded, ["under", "hang"]):
				cmds.append({"op": "set_bgm", "track": "underground"})
			elif _has_any(rest_folded, ["night", "dem"]):
				cmds.append({"op": "set_bgm", "track": "night"})
			elif _has_any(rest_folded, ["day", "overworld", "ngay"]):
				cmds.append({"op": "set_bgm", "track": "overworld"})
			else:
				cmds.append({"op": "set_bgm", "track": "cycle"})
		"/zoom":
			var zpct: float = clampf(_extract_number(rest_folded, 100.0), 50.0, 200.0)
			cmds.append({"op": "set_camera", "zoom_pct": int(round(zpct))})
		"/skin":
			var sk_id: String = _match_skin_id(rest_folded, rest_toks)
			cmds.append({"op": "set_skin", "skin_id": sk_id if sk_id != "" else "cycle"})
		"/clear":
			if _has_any(rest_folded, ["map", "all", "world"]):
				cmds.append({"op": "clear_world", "include_boss": true})
			else:
				cmds.append({"op": "clear_mobs", "include_boss": _has_boss_mention(rest_folded, rest_toks) or rest_folded == ""})
		"/mp", "/coop", "/party":
			var mp_n: int = clampi(int(_extract_number(rest_folded, 4.0)), 1, 6)
			if _has_any(rest_folded, ["solo", "off", "tat", "1"]):
				mp_n = 1
			cmds.append({"op": "set_multiplayer", "action": "party_size", "count": mp_n})
		"/host":
			var h_port: int = clampi(int(_extract_number(rest_folded, 7777.0)), 1024, 65535)
			cmds.append({"op": "set_multiplayer", "action": "host", "port": h_port})
		"/join":
			var j_ip: String = rest_folded.strip_edges().split(" ")[0] if rest_folded.strip_edges() != "" else "127.0.0.1"
			cmds.append({"op": "set_multiplayer", "action": "join", "ip": j_ip, "port": 7777})
		"/save":
			var s_slot: int = clampi(int(_extract_number(rest_folded, 1.0)), 1, 3)
			cmds.append({"op": "game_menu_save", "action": "save", "slot": s_slot})
		"/load":
			var l_slot: int = clampi(int(_extract_number(rest_folded, 1.0)), 1, 3)
			cmds.append({"op": "game_menu_save", "action": "load", "slot": l_slot})
		"/menu":
			cmds.append({"op": "game_menu_save", "action": "open_menu", "tab": 0})
		"/settings", "/caidat":
			cmds.append({"op": "game_menu_save", "action": "open_menu", "tab": 3})
		"/reset":
			cmds.append({"op": "reset_all"})
	return cmds


static func _match_skin_id(folded: String, toks: Array[String]) -> String:
	if _has_any(folded, ["chiikawa", "chikawa", "gau trang"]):
		return "hero_chiikawa"
	if _has_any(folded, ["hachiware", "hachi", "meo xanh", "meo mai xanh"]):
		return "hero_hachiware"
	if _has_any(folded, ["usagi", "tho vang", "yaha"]):
		return "hero_usagi"
	if _has_any(folded, ["hamster chong chong", "be hamster", "chuot hamster", "propeller hamster", "hamster keo hong", "hamster ba lo"]):
		return "hero_propeller_hamster"
	if _has_any(folded, ["ky lan", "unicorn", "hamster", "ngua cau vong"]):
		return "hero_unicorn"
	if _has_any(folded, ["purin", "pompompurin", "cho vang", "pudding"]):
		return "hero_purin"
	if _has_any(folded, ["courage", "cho nhut nhat", "chu cho nhut nhat", "cho hong", "ca tim", "eggplant"]):
		return "hero_courage_eggplant"
	if _has_any(folded, ["tapi potato", "tapi", "tapioca", "khoai tay", "be khoai tay", "goi bim bim", "bim bim"]):
		return "hero_tapi_potato"
	if _has_any(folded, ["chong chong", "be chong chong", "keo mut", "lollipop", "mu chong chong"]):
		return "hero_lollipop_kid"
	if _has_any(folded, ["kaelen", "tho san"]):
		return "hero_wanderer"
	if _has_any(folded, ["vanguard", "ho ve", "long huyet"]) and _has_any(folded, ["skin", "nhan vat", "doi", "hoa than"]):
		return "hero_vanguard"
	if _has_fuzzy_word(toks, ["chiikawa"], 1):
		return "hero_chiikawa"
	if _has_fuzzy_word(toks, ["hachiware"], 2):
		return "hero_hachiware"
	if _has_fuzzy_word(toks, ["courage"], 1):
		return "hero_courage_eggplant"
	if _has_fuzzy_word(toks, ["tapi", "potato", "tapioca"], 1):
		return "hero_tapi_potato"
	if _has_fuzzy_word(toks, ["lollipop", "chong"], 1):
		return "hero_lollipop_kid"
	return ""


static func _parse_natural_clauses(raw_prompt: String) -> Array:
	var cmds: Array = []
	var clauses: Array[String] = _split_clauses(raw_prompt)
	var inherited_verb: String = ""

	for clause_raw in clauses:
		var folded: String = fold_vn(clause_raw)
		if folded == "":
			continue
		var toks: Array[String] = _tokenize(folded)
		var clause_added: int = cmds.size()

		# A. Reset
		if _has_any(folded, ["reset", "mac dinh"]) and not _has_any(folded, ["co mac dinh"]):
			cmds.append({"op": "reset_all"})
			inherited_verb = ""
			continue

		# A.5. Multiplayer / Co-op Raid Party Controls (Natural Vietnamese & English)
		if _has_any(folded, ["multiplayer", "nhieu nguoi choi", "co-op", "coop", "to doi", "dong doi", "them nguoi choi", "nguoi choi danh boss", "ve solo", "tat multiplayer"]):
			if _has_any(folded, ["tao phong", "host lan", "mo phong"]):
				cmds.append({"op": "set_multiplayer", "action": "host", "port": 7777})
				continue
			elif _has_any(folded, ["ve solo", "tat multiplayer", "tat coop", "1 nguoi"]):
				cmds.append({"op": "set_multiplayer", "action": "party_size", "count": 1})
				continue
			else:
				var want_n: int = clampi(int(_extract_number(folded, 4.0)), 1, 6)
				if _has_any(folded, ["them ", "goi them"]) and want_n < 6:
					want_n = clampi(want_n + 1, 2, 6)
				cmds.append({"op": "set_multiplayer", "action": "party_size", "count": want_n})
				continue

		# A.6. Game Menu, Save/Load Progress & Settings Controls
		if _has_any(folded, ["luu game", "luu tien trinh", "save game", "tai game", "nap game", "load game", "mo menu", "mo cai dat", "cai dat do hoa", "cai dat phim", "keybind"]):
			if _has_any(folded, ["luu game", "luu tien trinh", "save game"]):
				cmds.append({"op": "game_menu_save", "action": "save", "slot": clampi(int(_extract_number(folded, 1.0)), 1, 3)})
			elif _has_any(folded, ["tai game", "nap game", "load game"]):
				cmds.append({"op": "game_menu_save", "action": "load", "slot": clampi(int(_extract_number(folded, 1.0)), 1, 3)})
			elif _has_any(folded, ["phim", "keybind"]):
				cmds.append({"op": "game_menu_save", "action": "open_menu", "tab": 4})
			elif _has_any(folded, ["do hoa"]):
				cmds.append({"op": "game_menu_save", "action": "open_menu", "tab": 3})
			elif _has_any(folded, ["di chuyen"]):
				cmds.append({"op": "game_menu_save", "action": "open_menu", "tab": 2})
			else:
				cmds.append({"op": "game_menu_save", "action": "open_menu", "tab": 0})
			continue

		# B. Clear / Smite / Auto-spawn
		if _has_any(folded, ["don map", "clear map", "don sach", "xoa dia hinh"]):
			cmds.append({"op": "clear_world", "include_boss": true})
			inherited_verb = ""
			continue
		if _has_any(folded, ["tu sinh quai", "auto spawn"]):
			cmds.append({"op": "toggle_autospawn", "off": _has_any(folded, ["tat", "off"])})
			continue
		if _has_any(folded, ["sam set", "tieu diet quai", "diet quai", "smite"]):
			cmds.append({"op": "smite_mobs", "include_boss": _has_boss_mention(folded, toks)})
			continue
		if _has_any(folded, ["xoa quai", "don quai", "clear mob", "giet het", "xoa boss", "xoa boxx"]):
			cmds.append({"op": "clear_mobs", "include_boss": _has_boss_mention(folded, toks) or _has_any(folded, ["het", "tat ca"])})
			continue

		# C0. Sanctuary NPC Visit / Interaction (Lumina, Bobo, Lyra, Torin, Mira, Chronos)
		var matched_npc_id: String = ""
		if not _has_any(folded, ["kaelen", "skin", "hoa than", "doi nhan vat", "tra cuu", "omega", "chronos prime"]):
			matched_npc_id = CampaignRoster.find_npc_id(folded)
		if matched_npc_id != "" and (_has_any(folded, ["gap ", "noi chuyen", "tim ", "den cho", "npc", "nang cap", "ren ", "tay ", "phuc lanh", "tiep te", "lumina", "bobo", "lyra", "torin", "mira", "chronos"])):
			cmds.append({"op": "interact_npc", "npc_id": matched_npc_id})
			continue

		# C. Boss Kill / Phases / Attack Pipelines / Summon Any of 19 Bosses (with full typo tolerance: boxx, bos, boos, trum!)
		var matched_boss_id: String = ""
		if not _has_any(folded, ["nhac boss", "boss music", "an trieu hoi", "tuong boss", "loi boss", "item_boss_idol", "item_core_crimson", "tra cuu", "skin", "hoa than", "ngua cau vong", "ky lan", "huyet nguyet dai kiem"]):
			matched_boss_id = CampaignRoster.find_boss_id(folded)
		var is_boss_clause: bool = (matched_boss_id != "" or _has_boss_mention(folded, toks)) and not _has_any(folded, ["nhac boss", "boss music", "an trieu hoi", "tuong boss", "loi boss", "item_boss_idol", "item_core_crimson", "tra cuu"])
		var has_summon_verb: bool = _has_any(folded, ["trieu hoi", "goi ", "spawn", "summon", "tha con", "tha ", "ra san"]) or _has_word(toks, ["goi", "spawn", "summon"])
		if is_boss_clause:
			if _has_any(folded, ["hoat anh", "hieu ung", "after defeated", "defeat"]):
				cmds.append({"op": "boss_action", "sub": "defeat_demo", "boss_id": matched_boss_id})
			elif _has_any(folded, ["ha ", "giet ", "kill", "ket lieu"]):
				cmds.append({"op": "boss_action", "sub": "kill"})
			elif _has_any(folded, ["phase 4", "pha 4", "p4"]):
				cmds.append({"op": "summon_boss", "phase": 4, "boss_id": matched_boss_id})
			elif _has_any(folded, ["phase 3", "pha 3", "thuc nhat"]):
				cmds.append({"op": "summon_boss", "phase": 3, "boss_id": matched_boss_id})
			elif _has_any(folded, ["phase 2", "pha 2"]):
				cmds.append({"op": "summon_boss", "phase": 2, "boss_id": matched_boss_id})
			elif _has_any(folded, ["thien giang", "guillotine", "mua tru", "meteor", "xoay dan", "vortex", "lien tram", "cleave", "ambush", "xung kich", "lao huc"]):
				cmds.append({"op": "boss_action", "sub": "pipeline", "pipeline": folded})
			else:
				cmds.append({"op": "summon_boss", "phase": 1, "boss_id": matched_boss_id})
			inherited_verb = "summon"
			continue

		if _has_any(folded, ["terraprisma", "13 kiem", "kiem quang lang", "thanh kiem quang lang"]):
			var tp_n: int = clampi(int(_extract_number(folded, 13.0)), 1, 13)
			cmds.append({"op": "summon_terraprisma", "count": tp_n})
			continue
		if _has_any(folded, ["hoat anh chet", "test chet", "bia mo", "manh co the"]):
			cmds.append({"op": "demo_death"})
			continue
		if _has_any(folded, ["phase 3", "pha 3", "thuc nhat"]):
			cmds.append({"op": "summon_boss", "phase": 3})
			continue
		if _has_any(folded, ["phase 2", "pha 2"]):
			cmds.append({"op": "summon_boss", "phase": 2})
			continue
		if _has_any(folded, ["thien giang", "guillotine", "mua tru", "meteor", "xoay dan", "vortex", "lien tram", "cleave", "ambush", "xung kich", "lao huc"]):
			cmds.append({"op": "boss_action", "sub": "pipeline", "pipeline": folded})
			continue

		# D. Summon Mobs (golem, raider, slime — with fuzzy typo support!)
		var matched_mob: String = ""
		if _has_any(folded, ["nguoi da"]) or _has_fuzzy_word(toks, ["golem"], 1):
			matched_mob = "golem"
		elif _has_any(folded, ["ky si", "cuop"]) or _has_fuzzy_word(toks, ["raider"], 1):
			matched_mob = "raider"
		elif _has_any(folded, ["chat nhon"]) or _has_fuzzy_word(toks, ["slime"], 1):
			matched_mob = "slime"
		if matched_mob != "" and not _has_any(folded, ["gel", "hon cot"]):
			var def_m: float = 3.0 if matched_mob == "slime" else 2.0
			cmds.append({"op": "spawn_mob", "mob": matched_mob, "count": clampi(int(_extract_number(folded, def_m)), 1, 12)})
			inherited_verb = "summon"
			continue

		# E. UI HP Bar Color Theme (keep high priority for qa_6!)
		if _has_any(folded, ["thanh mau", "mau mau", "hp bar", "hp color"]):
			var th: String = "red"
			if _has_any(folded, ["xanh la", "luc", "green"]):
				th = "green"
			elif _has_any(folded, ["xanh duong", "cyan", "xanh", "blue", "aether"]):
				th = "cyan"
			elif _has_any(folded, ["vang", "gold", "hoang kim"]):
				th = "gold"
			elif _has_any(folded, ["tim", "purple", "hu khong"]):
				th = "purple"
			cmds.append({"op": "set_hp_theme", "theme": th})
			continue

		# F. Determine clause intent: Inventory (Give / Drop / Equip / Craft) vs World Placement
		var is_drop_verb: bool = _has_any(folded, ["rot ", "tha do", "tha item", "tha vat pham", "drop ", "vut ", "quang ", "nem ", "bo ra"]) or _has_word(toks, ["rot", "drop", "vut", "quang", "nem"])
		if is_drop_verb and _has_any(folded, ["dang cam", "tren tay", "do nay", "mon nay", "held"]):
			cmds.append({"op": "drop_held", "all": _has_any(folded, ["het", "all", "ca chong", "tat ca"])})
			continue
		var is_equip_verb: bool = _has_any(folded, ["trang bi", "mac ", "deo ", "equip "]) or _has_word(toks, ["mac", "deo", "equip"])
		var is_craft_verb: bool = _has_any(folded, ["che tao", "ren ", "craft "]) or _has_word(toks, ["craft"])
		var is_give_verb: bool = (
			_has_any(folded, ["lay ", "cho toi", "cho minh", "cho xin", "cho it", "cho them", "nhan ", "xin ", "them vao tui", "bo vao kho", "give ", "get ", "add "])
			or _has_word(toks, ["lay", "cho", "xin", "give", "get"])
		)
		var is_build_verb: bool = (
			_has_any(folded, ["dat ", "xay ", "dung ", "trong ", "tao mo", "cam duoc", "place ", "build ", "plant "])
			or _has_word(toks, ["dat", "xay", "dung", "trong", "place", "build"])
		)

		# Full Endgame / Category Packs!
		if _has_any(folded, ["full do", "do cuoi", "max do", "full gear"]):
			cmds.append({"op": "give_pack", "pack": "endgame"})
			inherited_verb = "give"
			continue
		if _has_any(folded, ["tat ca item", "het item", "all item", "full kho", "45 item", "tat ca do", "het do"]):
			cmds.append({"op": "give_pack", "pack": "all_items"})
			inherited_verb = "give"
			continue
		if _has_any(folded, ["het vu khi", "tat ca vu khi", "all weapon", "bo vu khi", "lay vu khi"]):
			cmds.append({"op": "give_pack", "pack": "weapons"})
			inherited_verb = "give"
			continue
		if _has_any(folded, ["het cong cu", "het cup", "all tool", "all pickaxe"]):
			cmds.append({"op": "give_pack", "pack": "tools"})
			inherited_verb = "give"
			continue
		if _has_any(folded, ["het giap", "tat ca giap", "all armor"]):
			cmds.append({"op": "give_pack", "pack": "armor"})
			inherited_verb = "give"
			continue
		if _has_any(folded, ["het phu kien", "tat ca phu kien", "phu kien", "accessory", "all acc"]):
			cmds.append({"op": "give_pack", "pack": "accessories"})
			inherited_verb = "give"
			continue
		if _has_any(folded, ["nguyen lieu", "tai nguyen", "materials", "het nguyen lieu"]):
			cmds.append({"op": "give_pack", "pack": "materials"})
			inherited_verb = "give"
			continue
		if _has_any(folded, ["het skin", "tat ca skin", "all skin"]):
			cmds.append({"op": "give_pack", "pack": "skins"})
			inherited_verb = "give"
			continue

		# Armor Set Equipping
		if _has_any(folded, ["giap aether", "bo aether"]):
			cmds.append({"op": "equip_set", "set_id": "aether"})
			inherited_verb = "equip"
			continue
		if _has_any(folded, ["giap dong", "bo dong"]):
			cmds.append({"op": "equip_set", "set_id": "copper"})
			inherited_verb = "equip"
			continue
		if _has_any(folded, ["giap do", "bo long huyet", "giap long huyet", "mac giap", "bo vanguard"]):
			cmds.append({"op": "equip_set", "set_id": "vanguard"})
			inherited_verb = "equip"
			continue

		# G. Hero Skin Switch (only when NOT asking to give/drop an item like skin_chiikawa)
		if not is_give_verb and not is_drop_verb:
			var sk_match: String = _match_skin_id(folded, toks)
			if sk_match != "":
				cmds.append({"op": "set_skin", "skin_id": sk_match})
				continue
			if _has_any(folded, ["doi nhan vat", "doi skin", "chuyen nhan vat"]):
				cmds.append({"op": "set_skin", "skin_id": "cycle"})
				continue

		# H. Explicit Inventory Action (Give / Drop / Equip / Craft) OR Inherited Inventory Clause!
		var active_inv_verb: String = ""
		if is_drop_verb:
			active_inv_verb = "drop"
		elif is_equip_verb:
			active_inv_verb = "equip"
		elif is_craft_verb and not _has_any(folded, ["ban che tao"]):
			active_inv_verb = "craft"
		elif is_give_verb:
			active_inv_verb = "give"
		elif not is_build_verb and inherited_verb in ["give", "drop", "equip", "craft"]:
			active_inv_verb = inherited_verb

		if active_inv_verb != "":
			var resolved_id: String = resolve_item_id(folded)
			if resolved_id != "":
				var req_cnt: int = clampi(int(_extract_number(folded, 1.0)), 1, 99)
				if active_inv_verb == "drop":
					cmds.append({"op": "drop_item", "item_id": resolved_id, "count": clampi(req_cnt, 1, 25)})
				elif active_inv_verb == "equip":
					cmds.append({"op": "equip_item", "item_id": resolved_id})
				elif active_inv_verb == "craft":
					cmds.append({"op": "craft_item", "item_id": resolved_id, "count": clampi(req_cnt, 1, 20)})
				else:
					cmds.append({"op": "give_item", "item_id": resolved_id, "count": req_cnt, "select": true})
				inherited_verb = active_inv_verb
				continue
			elif _has_fuzzy_word(toks, ["items", "item"], 1) or _has_any(folded, ["vat pham", "lay do", "cho do", "it do", "them do"]):
				cmds.append({"op": "give_pack", "pack": "starter"})
				inherited_verb = "give"
				continue

		# I. Direct Item Mention Without Explicit Verb (e.g., user just types "huyết nguyệt đại kiếm", "5 bình máu", "cúp sắt", "10 gỗ")
		if not is_build_verb and not has_summon_verb and not _has_any(folded, ["ban ngay", "hoang hon", "ban dem", "nhac", "zoom", "fov", "camera", "goc nhin", "hoa", "co", "cay", "mo ", "ruong", "dich chuyen", "toc do", "sat thuong", "nhay cao", "bat tu", "hoi mau", "hoi mana", "tang mau", "tang mana", "ban xoay", "huyet nguyet"]):
			var bare_id: String = resolve_item_id(folded)
			if bare_id != "" and bare_id != "item_workbench" and bare_id != "item_furnace" and bare_id != "item_crystal_aether" and bare_id != "item_torch":
				var b_cnt: int = clampi(int(_extract_number(folded, 5.0 if bare_id.begins_with("item_potion_") else 1.0)), 1, 99)
				cmds.append({"op": "give_item", "item_id": bare_id, "count": b_cnt, "select": true})
				inherited_verb = "give"
				continue

		# J. Stats, Heal, Mana & God Mode
		if _has_any(folded, ["bat tu", "god mode", "godmode", "vo dich"]) or folded == "god":
			var off_g: bool = _has_any(folded, ["tat", "off", "huy"])
			cmds.append({"op": "set_stat", "stat": "god", "value": 0 if off_g else (-1 if (folded == "bat tu" or folded == "god") else 1)})
		if _has_any(folded, ["hoi mau", "full mau", "hoi day", "heal"]):
			cmds.append({"op": "set_stat", "stat": "heal", "value": 1})
		if _has_any(folded, ["hoi mana", "full mana", "day mana", "hoi day"]):
			cmds.append({"op": "set_stat", "stat": "mana_full", "value": 1})
		if _has_any(folded, ["tang mana", "mana toi da", "max mana"]):
			cmds.append({"op": "set_stat", "stat": "max_mana", "value": clampi(int(_extract_number(folded, 250.0)), 40, 9999)})
		if _has_any(folded, ["tang mau", "mau toi da", "max hp"]):
			cmds.append({"op": "set_stat", "stat": "max_hp", "value": clampi(int(_extract_number(folded, 300.0)), 50, 9999)})
		if _has_any(folded, ["toc do", "chay nhanh", "speed"]):
			cmds.append({"op": "set_stat", "stat": "speed", "value": clampf(_extract_number(folded, 1.6), 0.4, 3.5)})
		if _has_any(folded, ["nhay cao", "luc nhay", "jump"]):
			cmds.append({"op": "set_stat", "stat": "jump", "value": clampf(_extract_number(folded, 1.5), 0.5, 2.8)})
		if _has_any(folded, ["sat thuong", "damage", "dmg", "manh hon"]):
			cmds.append({"op": "set_stat", "stat": "dmg", "value": clampf(_extract_number(folded, 2.5), 0.5, 20.0)})
		if cmds.size() > clause_added:
			continue

		# K. World Structures, Arena & Resource Nodes
		if _has_any(folded, ["dau truong", "arena"]):
			cmds.append({"op": "place_structure", "struct_id": "arena", "count": 8})
		if _has_any(folded, ["ban che tao", "workbench"]):
			cmds.append({"op": "place_structure", "struct_id": "workbench", "count": 1})
		if _has_any(folded, ["lo nung", "furnace"]):
			cmds.append({"op": "place_structure", "struct_id": "furnace", "count": 1})
		if _has_any(folded, ["cam duoc", "them duoc", "dai lua", "spawn torch", "dat duoc"]):
			cmds.append({"op": "place_structure", "struct_id": "torch_brazier", "count": clampi(int(_extract_number(folded, 2.0)), 1, 10)})
		if _has_any(folded, ["xay tuong", "dat tuong", "tru da", "wall pillar"]):
			cmds.append({"op": "place_structure", "struct_id": "wall_pillar", "count": clampi(int(_extract_number(folded, 2.0)), 1, 8)})
		if _has_any(folded, ["dat khung anh", "dung khung anh", "dat banner", "dung banner", "spawn banner", "build banner"]):
			cmds.append({"op": "place_structure", "struct_id": "banner_frame", "count": 1})

		if _has_any(folded, ["cay hoa", "anh dao", "blossom"]):
			cmds.append({"op": "spawn_node", "node_kind": "tree_blossom", "count": clampi(int(_extract_number(folded, 3.0)), 1, 12)})
		elif _has_any(folded, ["xoa co", "an co", "tat hoa co", "xoa hoa"]):
			cmds.append({"op": "set_flora", "density": 0.0})
		elif _has_any(folded, ["nhieu hoa", "them hoa", "them co dai", "ram rap"]):
			cmds.append({"op": "set_flora", "density": 1.8})
		elif _has_any(folded, ["co mac dinh", "hien co"]):
			cmds.append({"op": "set_flora", "density": 1.0})
		elif _has_any(folded, ["trong cay", "them cay", "cay soi", "spawn tree"]):
			cmds.append({"op": "spawn_node", "node_kind": "tree_oak", "count": clampi(int(_extract_number(folded, 3.0)), 1, 12)})

		if _has_any(folded, ["tinh the", "crystal"]) and not _has_any(folded, ["cup", "truong"]):
			cmds.append({"op": "spawn_node", "node_kind": "crystal_aether", "count": clampi(int(_extract_number(folded, 3.0)), 1, 10)})
		if _has_any(folded, ["mo huyet", "quang huyet", "crimson ore"]):
			cmds.append({"op": "spawn_node", "node_kind": "ore_crimson", "count": clampi(int(_extract_number(folded, 2.0)), 1, 8)})
		if _has_any(folded, ["mo sat", "quang sat", "iron ore"]):
			cmds.append({"op": "spawn_node", "node_kind": "ore_iron", "count": clampi(int(_extract_number(folded, 3.0)), 1, 8)})
		if _has_any(folded, ["mo dong", "quang dong", "copper ore"]):
			cmds.append({"op": "spawn_node", "node_kind": "ore_copper", "count": clampi(int(_extract_number(folded, 3.0)), 1, 8)})
		if _has_any(folded, ["ruong", "kho bau", "chest"]):
			cmds.append({"op": "spawn_node", "node_kind": "treasure_chest", "count": clampi(int(_extract_number(folded, 1.0)), 1, 6)})
		if cmds.size() > clause_added:
			continue

		# L. Audio / BGM & Sky Lighting
		if _has_any(folded, ["tat nhac", "tat am", "mute"]):
			cmds.append({"op": "set_bgm", "track": "mute"})
		elif _has_any(folded, ["bat nhac", "bat am", "unmute"]):
			cmds.append({"op": "set_bgm", "track": "unmute"})
		elif _has_any(folded, ["nhac tu dong", "auto music"]):
			cmds.append({"op": "set_bgm", "track": "auto"})
		elif _has_any(folded, ["nhac menu", "nhac title", "title music"]):
			cmds.append({"op": "set_bgm", "track": "title"})
		elif _has_any(folded, ["nhac thanh dia", "nhac lang", "town music", "nhac npc"]):
			cmds.append({"op": "set_bgm", "track": "town_day"})
		elif _has_any(folded, ["nhac nu hoang", "nhac hardmode", "nhac cuc quang", "empress music", "nhac cau vong"]):
			cmds.append({"op": "set_bgm", "track": "boss_empress"})
		elif _has_any(folded, ["nhac hang", "nhac ham nguc", "underground music", "nhac underground"]):
			cmds.append({"op": "set_bgm", "track": "underground"})
		elif _has_any(folded, ["nhac dem", "night music"]):
			cmds.append({"op": "set_bgm", "track": "night"})
		elif _has_any(folded, ["nhac ngay", "day music", "nhac dong co"]):
			cmds.append({"op": "set_bgm", "track": "overworld"})
		elif _has_any(folded, ["nhac boss", "boss music"]):
			cmds.append({"op": "set_bgm", "track": "boss"})
		elif _has_any(folded, ["doi nhac", "chuyen nhac", "next music"]):
			cmds.append({"op": "set_bgm", "track": "cycle"})

		if _has_any(folded, ["ban ngay", "nang som", "troi sang", "morning", "day"]):
			cmds.append({"op": "set_sky", "preset": "day"})
		elif _has_any(folded, ["hoang hon", "chieu ta", "dusk", "sunset"]):
			cmds.append({"op": "set_sky", "preset": "dusk"})
		elif _has_any(folded, ["huyet nguyet", "blood moon"]) and not _has_any(folded, ["kiem", "dai kiem"]):
			cmds.append({"op": "set_sky", "preset": "bloodmoon"})
		elif _has_any(folded, ["ban dem", "dem trang", "troi toi", "night"]) and not _has_any(folded, ["nhac"]):
			cmds.append({"op": "set_sky", "preset": "night"})

		# M. Camera Mode, Terraria Zoom & Turnaround
		if _has_any(folded, ["thu nhat", "first person", "fps"]):
			cmds.append({"op": "set_camera", "mode": 2})
		elif _has_any(folded, ["goc phai", "vai phai", "right shoulder"]):
			cmds.append({"op": "set_camera", "mode": 1})
		elif _has_any(folded, ["chinh giua", "goc giua", "thu 3 giua", "center cam"]):
			cmds.append({"op": "set_camera", "mode": 0})
		if _has_any(folded, ["zoom gan", "gan hon"]):
			cmds.append({"op": "set_camera", "zoom_step": 0.20})
		elif _has_any(folded, ["zoom xa", "xa hon"]):
			cmds.append({"op": "set_camera", "zoom_step": -0.20})
		elif _has_any(folded, ["zoom"]):
			cmds.append({"op": "set_camera", "zoom_pct": int(clampf(_extract_number(folded, 100.0), 50.0, 200.0))})
		elif _has_any(folded, ["fov"]):
			cmds.append({"op": "set_camera", "fov": clampf(_extract_number(folded, 26.0), 16.0, 48.0)})
		if _has_any(folded, ["ban xoay", "turnaround"]):
			cmds.append({"op": "set_camera", "turnaround": -1})

		# N. Teleport
		if _has_any(folded, ["dich chuyen", "teleport", "ve san", "ve giua", "di toi"]):
			var t_nums: Array[float] = _extract_all_numbers(clause_raw)
			if t_nums.size() >= 2:
				cmds.append({"op": "teleport", "x": clampf(t_nums[0], -38.0, 38.0), "z": clampf(t_nums[1], -36.0, 36.0), "label": "Tọa độ (" + str(int(round(t_nums[0]))) + ", " + str(int(round(t_nums[1]))) + ")"})
			elif _has_any(folded, ["mo", "tinh the", "quarry"]):
				cmds.append({"op": "teleport", "x": 14.0, "z": -6.0, "label": "Động Tinh Thể & Mỏ Quặng (14, -6)"})
			elif _has_any(folded, ["rung", "forest"]):
				cmds.append({"op": "teleport", "x": -14.0, "z": -4.0, "label": "Rừng Sồi Phía Tây (-14, -4)"})
			else:
				cmds.append({"op": "teleport", "x": 0.0, "z": 1.5, "label": "Tâm Mặt Phẳng Sandbox (0, 0)"})

	return cmds


static func execute_command_batch(commands: Array, game: Node) -> Dictionary:
	var player: Player2D3D = game.player
	var world_map: World3DMap = game.world_map
	var sky: SkyAndBackdrop = game.sky
	var vfx: VfxManager = game.vfx
	var hud: GameHud = game.hud

	var fwd := Vector3(sin(player.visual.facing_yaw), 0.0, cos(player.visual.facing_yaw))
	var right_v := Vector3(cos(player.visual.facing_yaw), 0.0, -sin(player.visual.facing_yaw))
	var actions_done: Array[String] = []
	var extra_hint: String = ""
	var give_item_ops: int = 0
	for c_cnt_v in commands:
		if c_cnt_v is Dictionary and String((c_cnt_v as Dictionary).get("op", "")).to_lower() == "give_item":
			give_item_ops += 1
	var float_idx: int = 0

	for cmd_v in commands:
		if not (cmd_v is Dictionary):
			continue
		var cmd: Dictionary = cmd_v
		var op: String = String(cmd.get("op", "")).to_lower()
		match op:
			"give_item":
				var iid: String = String(cmd.get("item_id", ""))
				if not GameData.ITEMS.has(iid):
					iid = resolve_item_id(fold_vn(iid))
				if iid != "" and GameData.ITEMS.has(iid):
					var cnt: int = clampi(int(cmd.get("count", 1)), 1, 99)
					var do_sel: bool = bool(cmd.get("select", true))
					var ikind: String = String(GameData.ITEMS[iid].get("kind", ""))
					var should_sel: bool = do_sel and ((ikind != "material" and ikind != "armor" and ikind != "accessory") or give_item_ops == 1)
					player.add_item(iid, cnt)
					if should_sel:
						_select_or_equip_hotbar_item(player, iid)
					var iname: String = String(GameData.ITEMS[iid]["name"])
					var gcol: Color = GameData.ITEMS[iid].get("glow", Color("#72f0ff"))
					vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), gcol, 10, 4.4, true)
					vfx.spawn_floating_text(player.pos3 + Vector3(0.0, 1.75 + float(float_idx) * 0.56, 0.0), "+" + str(cnt) + " " + iname, gcol, 0.80)
					float_idx += 1
					actions_done.append("+" + str(cnt) + " " + iname)
			"set_multiplayer":
				var mp_act: String = String(cmd.get("action", "party_size"))
				if mp_act == "host":
					var hres: Dictionary = game.mp_session.host_lan(int(cmd.get("port", 7777)))
					actions_done.append(String(hres.get("msg", "Đã tạo phòng LAN!")))
				elif mp_act == "join":
					var jres: Dictionary = game.mp_session.join_lan(String(cmd.get("ip", "127.0.0.1")), int(cmd.get("port", 7777)))
					actions_done.append(String(jres.get("msg", "Đang kết nối LAN...")))
				else:
					var cnt_mp: int = clampi(int(cmd.get("count", 4)), 1, 6)
					var actual_n: int = game.mp_session.set_coop_party_size(cnt_mp, player.pos3, vfx)
					var hp_m: float = BossBase.calc_hp_mult(actual_n)
					var dmg_m: float = BossBase.calc_dmg_mult(actual_n)
					actions_done.append("Chế độ " + str(actual_n) + " Người Chơi (Boss HP ×" + String.num(hp_m, 2) + " · DMG ×" + String.num(dmg_m, 2) + " · Tấn công Đa Mục Tiêu!)")
			"drop_held":
				var drop_all_h: bool = bool(cmd.get("all", false))
				if game.drop_selected_hotbar_item(drop_all_h):
					actions_done.append("Đã ném " + ("cả chồng " if drop_all_h else "") + "vật phẩm đang cầm ra phía trước!")
				else:
					actions_done.append("Ô phím tắt đang trống — không có vật phẩm đang cầm để vứt!")
			"drop_item":
				var did: String = String(cmd.get("item_id", ""))
				if not GameData.ITEMS.has(did):
					did = resolve_item_id(fold_vn(did))
				if did != "" and GameData.ITEMS.has(did):
					var dcnt: int = clampi(int(cmd.get("count", 3)), 1, 25)
					var dname: String = String(GameData.ITEMS[did]["name"])
					var stacks: int = mini(dcnt, 6)
					var per_stack: int = maxi(1, dcnt / stacks)
					var rem: int = dcnt - per_stack * stacks
					for si in range(stacks):
						var c_here: int = per_stack + (1 if si < rem else 0)
						var spread: float = (float(si) - float(stacks - 1) * 0.5) * 0.55
						var dp: Vector3 = player.pos3 + fwd * 2.1 + right_v * spread + Vector3(0.0, 0.35, 0.0)
						game._spawn_drop(did, c_here, dp)
					vfx.spawn_burst(player.pos3 + fwd * 2.1 + Vector3(0.0, 0.7, 0.0), Color("#ffe066"), 14, 5.0, true)
					actions_done.append("Rớt " + str(dcnt) + "× " + dname + " 2D3D trước mặt bạn")
			"give_pack":
				var pack: String = String(cmd.get("pack", "starter"))
				var p_res: Dictionary = _grant_pack(pack, game, fwd, right_v)
				actions_done.append(String(p_res["summary"]))
				if String(p_res.get("hint", "")) != "":
					extra_hint = String(p_res["hint"])
			"equip_item":
				var eid: String = String(cmd.get("item_id", ""))
				if not GameData.ITEMS.has(eid):
					eid = resolve_item_id(fold_vn(eid))
				if eid != "" and GameData.ITEMS.has(eid):
					var einfo: Dictionary = GameData.ITEMS[eid]
					var ekind: String = String(einfo.get("kind", ""))
					var ename: String = String(einfo["name"])
					if ekind == "armor" or ekind == "accessory":
						player.equip_item(eid, false)
						player.hp = player.max_hp
						player.mana = float(player.max_mana)
						vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#ffe070"), 14, 5.0, true)
						actions_done.append("Trang bị ngay: " + ename)
					else:
						player.add_item(eid, 1)
						_select_or_equip_hotbar_item(player, eid)
						actions_done.append("Cầm ngay: " + ename)
			"equip_set":
				var set_id: String = String(cmd.get("set_id", "aether"))
				if set_id == "copper":
					player.equip_item("helm_copper", false)
					player.equip_item("chest_copper", false)
					player.equip_item("greaves_copper", false)
					player.hp = player.max_hp
					actions_done.append("Trang bị Trọn Bộ Đồng Thám Hiểm (+9 DEF, +20% Sức đào)")
				elif set_id == "vanguard":
					player.equip_item("helm_vanguard", false)
					player.equip_item("armor_vanguard", false)
					player.equip_item("greaves_vanguard", false)
					player.hp = player.max_hp
					player.mana = float(player.max_mana)
					actions_done.append("Trang bị Trọn Bộ Long Huyết Hộ Vệ (+14 DEF, +100 HP, +60 MP, Hút máu +3 HP)")
				else:
					player.equip_item("helm_aether", false)
					player.equip_item("chest_aether", false)
					player.equip_item("greaves_aether", false)
					player.hp = player.max_hp
					player.mana = float(player.max_mana)
					actions_done.append("Trang bị Trọn Bộ Tinh Thể Aether (+18 DEF, +80 HP, +130 MP, Set Bonus!)")
				vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#66e8ff"), 18, 5.6, true)
			"craft_item":
				var cid: String = String(cmd.get("item_id", ""))
				if not GameData.ITEMS.has(cid):
					cid = resolve_item_id(fold_vn(cid))
				if cid != "" and GameData.ITEMS.has(cid):
					var ccnt: int = clampi(int(cmd.get("count", 1)), 1, 20)
					player.add_item(cid, ccnt)
					_select_or_equip_hotbar_item(player, cid)
					var cname: String = String(GameData.ITEMS[cid]["name"])
					vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#ffd859"), 16, 5.2, true)
					actions_done.append("Rèn nhanh " + str(ccnt) + "× " + cname)
			"list_bosses":
				actions_done.append(_format_boss_catalog())
			"list_npcs":
				actions_done.append(_format_npc_catalog())
			"interact_npc":
				var req_nid: String = String(cmd.get("npc_id", ""))
				var npc_obj: NpcActor = game.find_npc_by_id(req_nid)
				if npc_obj != null and is_instance_valid(npc_obj):
					game._set_turnaround_mode(false)
					game.set_npcs_visible(true)
					_teleport(player, world_map, vfx, npc_obj.pos3.x, npc_obj.pos3.z + 1.8)
					var n_res: String = game.interact_with_npc(npc_obj)
					actions_done.append("Gặp " + npc_obj.display_name + ": " + n_res)
				else:
					actions_done.append(_format_npc_catalog())
			"summon_boss":
				var phase_req: int = clampi(int(cmd.get("phase", 1)), 1, 4)
				var req_bid: String = String(cmd.get("boss_id", ""))
				game._set_turnaround_mode(false)
				var spawned_new: bool = false
				if game.boss == null or not is_instance_valid(game.boss) or (req_bid != "" and game.boss.boss_id != req_bid):
					spawned_new = game._try_summon_boss(true, req_bid)
				if game.boss != null and is_instance_valid(game.boss):
					var b_nm: String = game.boss.display_name
					if phase_req == 4:
						game.boss.force_phase_4()
						actions_done.append("Triệu hồi " + b_nm + " ở PHASE 4 — Lõi Kỳ Dị Phơi Bày!")
					elif phase_req == 3:
						game.boss.force_phase_3()
						actions_done.append("Triệu hồi " + b_nm + " ở PHASE 3 — Cực Đại!")
					elif phase_req == 2:
						game.boss.force_phase_2()
						actions_done.append("Triệu hồi " + b_nm + " ở PHASE 2 — Cuồng Nộ!")
					elif spawned_new:
						actions_done.append("Triệu hồi " + b_nm + " (" + str(game.boss.max_hp) + " HP · Đa Góc Nhìn 3D2D)!")
					else:
						vfx.spawn_shockwave_ring(game.boss.pos3, 10.0, Color("#ff3850"), 8.0)
						actions_done.append(b_nm + " đã có mặt trên Đấu Trường (" + str(game.boss.hp) + "/" + str(game.boss.max_hp) + " HP)")
			"boss_action":
				var sub: String = String(cmd.get("sub", ""))
				if sub == "kill":
					if game.boss != null and is_instance_valid(game.boss) and not game.boss.is_defeated:
						var dead_nm: String = game.boss.display_name
						if game.boss.has_multi_parts():
							game._trigger_boss_defeat_sequence(true, game.boss.pos3)
						else:
							game._damage_boss(999999, game.boss.pos3)
						actions_done.append("Đã kết liễu " + dead_nm + " — kích hoạt hoạt ảnh After-Defeated 3 Hồi & Suối Kho Báu!")
					else:
						actions_done.append("Hiện chưa có Boss đang chiến đấu trên sân")
				elif sub == "defeat_demo":
					game._set_turnaround_mode(false)
					var demo_bid: String = String(cmd.get("boss_id", ""))
					if game.boss == null or not is_instance_valid(game.boss) or game.boss.is_defeated or (demo_bid != "" and game.boss.boss_id != demo_bid):
						game._try_summon_boss(true, demo_bid)
					if game.boss != null and is_instance_valid(game.boss):
						var d_nm: String = game.boss.display_name
						if game.boss.has_multi_parts():
							game._trigger_boss_defeat_sequence(true, game.boss.pos3)
						else:
							game._damage_boss(999999, game.boss.pos3)
						actions_done.append("Kích hoạt hoạt ảnh After-Defeated 3 Hồi của " + d_nm + "!")
				elif sub == "pipeline":
					game._set_turnaround_mode(false)
					if game.boss == null or not is_instance_valid(game.boss):
						game._try_summon_boss(true)
					if game.boss != null and is_instance_valid(game.boss):
						var pl_lbl: String = game.boss.force_pipeline(String(cmd.get("pipeline", "")), player.pos3, vfx, game.audio)
						actions_done.append(game.boss.display_name + " thi triển chiêu: " + pl_lbl + "!")
			"spawn_mob":
				var mkind: String = String(cmd.get("mob", "golem"))
				var mcnt: int = clampi(int(cmd.get("count", 2)), 1, 12)
				_spawn_enemies_ring(game, mkind, mcnt, player.pos3, fwd, right_v)
				var mlbl: String = "Người Đá Tinh Thể" if mkind == "golem" else ("Kỵ Sĩ Hắc Ám" if mkind == "raider" else "Slime Tinh Thể")
				actions_done.append("Triệu hồi " + str(mcnt) + " " + mlbl + " 2D3D")
			"smite_mobs":
				var smote: int = 0
				var ei: int = game.enemies.size() - 1
				while ei >= 0:
					var e_pos: Vector3 = game.enemies[ei].pos3
					vfx.spawn_burst(e_pos + Vector3(0.0, 1.2, 0.0), Color("#66f2ff"), 14, 6.2, true)
					game._damage_enemy(ei, 9999, Vector3.UP)
					smote += 1
					ei -= 1
				if bool(cmd.get("include_boss", false)) and game.boss != null and is_instance_valid(game.boss):
					game._damage_boss(99999, game.boss.pos3)
					smote += 1
				actions_done.append("Giáng Sấm Sét Aether tiêu diệt " + str(smote) + " mục tiêu (rơi đồ 2D3D!)")
			"clear_mobs":
				var cl_n: int = game.clear_all_enemies(bool(cmd.get("include_boss", false)))
				actions_done.append("Đã dọn sạch " + str(cl_n) + " quái vật/boss")
			"clear_world":
				var n_obj: int = world_map.clear_world_objects()
				var n_mob: int = game.clear_all_enemies(bool(cmd.get("include_boss", true)))
				vfx.clear_transient_vfx()
				actions_done.append("Dọn sạch Sandbox (" + str(n_obj) + " vật thể, " + str(n_mob) + " quái/boss)")
			"toggle_autospawn":
				var off_sp: bool = bool(cmd.get("off", false))
				game.auto_spawn_enemies = false if off_sp else (not game.auto_spawn_enemies)
				actions_done.append("Tự sinh quái ngẫu nhiên: " + ("BẬT" if game.auto_spawn_enemies else "TẮT"))
			"place_structure":
				var st_id: String = String(cmd.get("struct_id", "torch_brazier"))
				var st_cnt: int = clampi(int(cmd.get("count", 1)), 1, 10)
				if st_id == "arena":
					for ai in range(8):
						var ang_a: float = float(ai) * TAU / 8.0
						var ap: Vector3 = player.pos3 + Vector3(cos(ang_a) * 7.2, 0.0, sin(ang_a) * 7.2)
						world_map.place_structure("torch_brazier" if (ai % 2 == 0) else "wall_pillar", ap)
					vfx.spawn_shockwave_ring(player.pos3, 8.5, Color("#ffd466"), 7.0)
					actions_done.append("Xây Đấu Trường Boss 3D (4 Đài Lửa + 4 Trụ Đá quanh bạn)")
				elif st_id == "workbench":
					var p_wb: Vector3 = player.pos3 + fwd * 2.4
					world_map.place_structure("workbench", p_wb)
					vfx.spawn_burst(p_wb + Vector3(0.0, 0.8, 0.0), Color("#f2d080"), 10, 4.0, true)
					actions_done.append("Đặt Bàn Chế Tạo 3D trước mặt bạn")
				elif st_id == "furnace":
					var p_fn: Vector3 = player.pos3 + fwd * 2.6 + right_v * 1.4
					world_map.place_structure("furnace", p_fn)
					vfx.spawn_burst(p_fn + Vector3(0.0, 0.8, 0.0), Color("#ff8832"), 12, 4.5, true)
					actions_done.append("Đặt Lò Nung Đá 3D trước mặt bạn")
				elif st_id == "banner_frame":
					var p_bf: Vector3 = player.pos3 + fwd * 2.8
					var face_yaw: float = snappedf(rad_to_deg(atan2(player.pos3.x - p_bf.x, player.pos3.z - p_bf.z)), 45.0)
					world_map.place_banner_frame(p_bf, face_yaw, BannerFrame3D.DEFAULT_SAMPLE_PATH)
					vfx.spawn_burst(p_bf + Vector3(0.0, 1.3, 0.0), Color("#ffe082"), 12, 4.2, true)
					actions_done.append("Dựng Khung Ảnh Banner 3D trước mặt bạn (nhấn [Ctrl+V] hoặc chuột phải vào khung để dán ảnh đã Copy!)")
				else:
					for ti in range(st_cnt):
						var ang_t: float = float(ti) * TAU / float(st_cnt)
						var tp: Vector3 = player.pos3 + Vector3(cos(ang_t) * 3.2, 0.0, sin(ang_t) * 3.2)
						world_map.place_structure(st_id, tp)
					var st_lbl: String = "Trụ Tường Đá 3D" if st_id == "wall_pillar" else "Đài Lửa 3D"
					actions_done.append("Dựng " + str(st_cnt) + " " + st_lbl + " quanh bạn")
			"spawn_node":
				var nk: String = String(cmd.get("node_kind", "tree_oak"))
				var nc: int = clampi(int(cmd.get("count", 3)), 1, 12)
				var ncol: Color = Color("#66d977")
				var nlbl: String = "Cây Sồi 3D"
				match nk:
					"tree_blossom":
						ncol = Color("#ff99c8")
						nlbl = "Cây Hoa Anh Đào 3D"
					"crystal_aether":
						ncol = Color("#4ce8ff")
						nlbl = "Cụm Tinh Thể Aether 3D"
					"ore_crimson":
						ncol = Color("#ff475e")
						nlbl = "Mỏ Huyết Tinh 3D"
					"ore_iron":
						ncol = Color("#c0d4eb")
						nlbl = "Mỏ Quặng Sắt 3D"
					"ore_copper":
						ncol = Color("#f09042")
						nlbl = "Mỏ Quặng Đồng 3D"
					"treasure_chest":
						ncol = Color("#ffd859")
						nlbl = "Rương Kho Báu 3D"
				_spawn_nodes_ring(world_map, vfx, nk, nc, player.pos3, ncol)
				actions_done.append("Tạo " + str(nc) + " " + nlbl + " quanh bạn")
			"set_flora":
				var dens: float = clampf(float(cmd.get("density", 1.0)), 0.0, 2.5)
				var cnt_f: int = world_map.rebuild_meadow_flora(dens)
				actions_done.append("Cập nhật thảm hoa dại 3D (" + str(cnt_f) + " cụm)")
			"set_skin":
				var sk: String = String(cmd.get("skin_id", "cycle"))
				if sk == "cycle":
					var next_l: String = player.cycle_hero_skin()
					actions_done.append("Đổi nhân vật -> " + next_l)
				else:
					player.set_hero_skin(sk)
					actions_done.append("Đổi nhân vật -> " + player.get_hero_skin_label())
				if game.has_method("trigger_hero_transformation_vfx"):
					game.trigger_hero_transformation_vfx(player.hero_skin)
				else:
					player.transform_pop = 1.0
					vfx.spawn_transformation_vfx(player.pos3, Color("#6ec6ff") if player.hero_skin == "hero_hachiware" else Color("#ffe066"), Color("#ffffff"), 1.28 if player.hero_skin == "hero_unicorn" else 1.0)
			"set_stat":
				var stat_k: String = String(cmd.get("stat", ""))
				match stat_k:
					"god":
						var gv: int = int(cmd.get("value", -1))
						player.god_mode = (not player.god_mode) if gv < 0 else (gv != 0)
						actions_done.append("Chế độ Bất Tử: " + ("BẬT" if player.god_mode else "TẮT"))
					"heal":
						player.hp = player.max_hp
						vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#5cff8d"), 14, 4.8, true)
						actions_done.append("Hồi đầy " + str(player.max_hp) + " HP")
					"mana_full":
						player.mana = float(player.max_mana)
						player.mana_regen_delay = 0.0
						vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#5cd4ff"), 14, 4.8, true)
						actions_done.append("Hồi đầy " + str(player.max_mana) + " MP")
					"max_hp":
						var nhp: int = clampi(int(cmd.get("value", 300)), 50, 9999)
						player.max_hp = nhp
						player.hp = nhp
						actions_done.append("Máu tối đa = " + str(nhp) + " HP")
					"max_mana":
						var nmp: int = clampi(int(cmd.get("value", 250)), 40, 9999)
						player.max_mana = nmp
						player.mana = float(nmp)
						actions_done.append("Mana tối đa = " + str(nmp) + " MP")
					"speed":
						var sp: float = clampf(float(cmd.get("value", 1.6)), 0.4, 3.5)
						player.speed_mult = sp
						actions_done.append("Tốc độ chạy ×" + str(snappedf(sp, 0.1)))
					"jump":
						var jp: float = clampf(float(cmd.get("value", 1.5)), 0.5, 2.8)
						player.jump_mult = jp
						actions_done.append("Lực nhảy ×" + str(snappedf(jp, 0.1)))
					"dmg":
						var dm: float = clampf(float(cmd.get("value", 2.5)), 0.5, 20.0)
						player.dmg_mult = dm
						actions_done.append("Sát thương ×" + str(snappedf(dm, 0.1)))
			"set_sky":
				var pr: String = String(cmd.get("preset", "day"))
				if pr == "bloodmoon":
					sky.apply_preset(2)
					sky.boss_blood_moon = 1.0
					actions_done.append("Kích hoạt bầu trời Đêm Huyết Nguyệt")
				elif pr == "night":
					sky.apply_preset(2)
					sky.boss_blood_moon = 0.0
					game.audio.manual_bgm_track = ""
					actions_done.append("Đổi bầu trời -> Đêm Trăng Sao")
				elif pr == "dusk":
					sky.apply_preset(0)
					sky.boss_blood_moon = 0.0
					game.audio.manual_bgm_track = ""
					actions_done.append("Đổi bầu trời -> Hoàng Hôn Lửa Đuốc")
				else:
					sky.apply_preset(1)
					sky.boss_blood_moon = 0.0
					game.audio.manual_bgm_track = ""
					actions_done.append("Đổi bầu trời -> Nắng Sớm Trong Trẻo")
			"set_bgm":
				var trk: String = String(cmd.get("track", "cycle"))
				if trk == "mute":
					game.audio.set_muted(true)
					actions_done.append("Đã tắt nhạc nền & âm thanh")
				elif trk == "unmute":
					game.audio.set_muted(false)
					actions_done.append("Đã bật nhạc nền: " + game.audio.get_current_bgm_title())
				elif trk == "auto":
					game.audio.manual_bgm_track = ""
					game._sync_adaptive_bgm()
					actions_done.append("♪ Chuyển nhạc nền sang Tự Động 14 bài (" + game.audio.get_current_bgm_title() + ")")
				elif trk == "cycle":
					var cyc_lbl: String = game.audio.cycle_manual_bgm()
					game._sync_adaptive_bgm()
					actions_done.append("♪ Nhạc nền: " + cyc_lbl)
				else:
					game.audio.manual_bgm_track = trk
					game.audio.set_bgm(trk, 0.7)
					actions_done.append("♪ Chuyển nhạc nền -> " + game.audio.get_current_bgm_title())
			"set_camera":
				if cmd.has("mode"):
					var cm: int = clampi(int(cmd["mode"]), 0, 2)
					game.set_camera_mode(cm, false)
					actions_done.append("Góc nhìn -> " + game.get_camera_mode_label())
				if cmd.has("zoom_pct"):
					var zp: float = clampf(float(cmd["zoom_pct"]) / 100.0, 0.50, 2.00)
					game.set_camera_zoom_factor(zp, false)
					actions_done.append("Độ phóng đại Camera = " + str(game.get_camera_zoom_percent()) + "%")
				if cmd.has("zoom_step"):
					game.step_camera_zoom(float(cmd["zoom_step"]), false)
					actions_done.append("Chỉnh Zoom Camera -> " + str(game.get_camera_zoom_percent()) + "%")
				if cmd.has("fov"):
					var nfov: float = clampf(float(cmd["fov"]), 16.0, 48.0)
					game.main_cam.fov = nfov
					actions_done.append("Camera FOV = " + str(int(round(nfov))) + "°")
				if cmd.has("turnaround"):
					game._set_turnaround_mode(not game.turnaround_mode)
					actions_done.append("Chuyển chế độ Bàn Xoay 8 Hướng")
			"set_hp_theme":
				var tm: String = String(cmd.get("theme", "red"))
				hud.set_hp_bar_theme(tm)
				var tm_lbl: String = "Hồng Ngọc Đỏ"
				match tm:
					"green":
						tm_lbl = "Ngọc Lục Bảo"
					"cyan":
						tm_lbl = "Tinh Thể Aether Xanh"
					"gold":
						tm_lbl = "Hoàng Kim"
					"purple":
						tm_lbl = "Hư Không Tím"
				actions_done.append("Đổi Thanh Máu -> " + tm_lbl)
			"teleport":
				var tx: float = clampf(float(cmd.get("x", 0.0)), -38.0, 38.0)
				var tz: float = clampf(float(cmd.get("z", 1.5)), -36.0, 36.0)
				_teleport(player, world_map, vfx, tx, tz)
				actions_done.append("Dịch chuyển -> " + String(cmd.get("label", "Tâm Sandbox")))
			"game_menu_save":
				var gm_act: String = String(cmd.get("action", "open_menu"))
				if gm_act == "save":
					var sv_slot: int = clampi(int(cmd.get("slot", 1)), 1, 3)
					if game.has_method("save_game_to_slot") and game.save_game_to_slot(sv_slot, false):
						actions_done.append("Đã lưu tiến trình vào Ô Lưu #" + str(sv_slot))
				elif gm_act == "load":
					var ld_slot: int = clampi(int(cmd.get("slot", 1)), 1, 3)
					if game.has_method("load_game_from_slot") and game.load_game_from_slot(ld_slot):
						actions_done.append("Đã tải tiến trình từ Ô Lưu #" + str(ld_slot))
					else:
						actions_done.append("Ô Lưu #" + str(ld_slot) + " đang trống — hãy nhấn [F5] hoặc gõ /save 1 trước!")
				else:
					var t_idx: int = clampi(int(cmd.get("tab", 0)), 0, 4)
					if game.has_method("open_game_menu"):
						game.open_game_menu(false, t_idx)
						actions_done.append("Đã mở Menu Trò Chơi & Cài Đặt [ESC]")
			"summon_terraprisma":
				game._set_turnaround_mode(false)
				if player.count_item("summon_terraprisma") <= 0:
					player.add_item("summon_terraprisma", 1)
				_select_or_equip_hotbar_item(player, "summon_terraprisma")
				var req_b: int = clampi(int(cmd.get("count", 13)), 1, 13)
				if game.terraprisma_mgr != null:
					game.terraprisma_mgr.clear_blades()
					game.terraprisma_mgr.summon_full_arsenal(player.pos3, vfx, game.audio, req_b)
				actions_done.append("✦ Đã triệu hồi " + str(req_b) + "/13 Thánh Kiếm Quang Lăng Terraprisma (Summoner 3D đa độ cao)!")
			"demo_death":
				game._set_turnaround_mode(false)
				if game.has_method("trigger_local_player_death"):
					game.trigger_local_player_death()
					actions_done.append("☠ Đã kích hoạt hoạt ảnh chết mảnh cơ thể 3D văng tung tóe & Bia Mộ R.I.P!")
			"reset_all":
				player.speed_mult = 1.0
				player.jump_mult = 1.0
				player.dmg_mult = 1.0
				player.god_mode = false
				game.cam_zoom_mult = 1.0
				game.main_cam.fov = 23.0
				hud.set_hp_bar_theme("red")
				world_map.rebuild_meadow_flora(1.0)
				actions_done.append("Đặt lại toàn bộ tốc độ, nhảy, sát thương, camera, hoa cỏ & thanh máu về mặc định")

	if actions_done.is_empty():
		return {"handled": false, "reply": "", "actions": []}

	var lines: Array[String] = []
	for act in actions_done:
		lines.append("• " + act)
	var full_reply: String = "\n".join(lines)
	if extra_hint != "":
		full_reply += "\n" + extra_hint
	return {"handled": true, "reply": full_reply, "actions": actions_done}


static func _select_or_equip_hotbar_item(player: Player2D3D, item_id: String) -> void:
	for i in range(player.hotbar.size()):
		var sl: Dictionary = player.hotbar[i]
		if String(sl["id"]) == item_id:
			player.select_slot(i)
			return
	if player.bag.has(item_id):
		var placed: int = player.assign_bag_item_to_hotbar(item_id, -1)
		if placed >= 0:
			player.select_slot(placed)


static func _grant_pack(pack: String, game: Node, fwd: Vector3, right_v: Vector3) -> Dictionary:
	var player: Player2D3D = game.player
	var vfx: VfxManager = game.vfx
	match pack:
		"endgame":
			player.equip_item("helm_aether", false)
			player.equip_item("chest_aether", false)
			player.equip_item("greaves_aether", false)
			player.equip_item("acc_hermes_boots", false)
			player.equip_item("acc_cloud_bottle", false)
			player.equip_item("acc_mana_flower", false)
			player.hp = player.max_hp
			player.mana = float(player.max_mana)
			player.set_hotbar_slot(0, "sword_bloodmoon", 1)
			player.set_hotbar_slot(1, "pickaxe_aether", 1)
			player.set_hotbar_slot(2, "staff_starlight", 1)
			player.set_hotbar_slot(3, "item_potion_heal", 10)
			player.set_hotbar_slot(4, "item_potion_mana", 10)
			player.set_hotbar_slot(5, "item_torch", 24)
			player.set_hotbar_slot(6, "item_workbench", 1)
			player.set_hotbar_slot(7, "item_furnace", 1)
			player.set_hotbar_slot(8, "item_boss_idol", 2)
			for extra_id in ["helm_vanguard", "armor_vanguard", "greaves_vanguard", "acc_dash_shield", "acc_warrior_emblem", "skin_purin", "skin_unicorn", "skin_chiikawa", "skin_hachiware", "skin_usagi", "skin_courage_eggplant", "skin_tapi_potato", "skin_lollipop_kid", "skin_propeller_hamster", "weapon_rainbow_lollipop"]:
				player.add_to_bag(extra_id, 1)
			for mat_pair in [["item_wood", 30], ["item_stone", 30], ["item_bar_copper", 12], ["item_bar_iron", 12], ["item_bar_aether", 12], ["item_crystal_aether", 12], ["item_gel", 12], ["item_lens", 6]]:
				player.add_to_bag(String(mat_pair[0]), int(mat_pair[1]))
			player.sort_inventory()
			player.select_slot(0)
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#66e8ff"), 22, 6.2, true)
			return {"summary": "Trang bị Full Đồ Cuối (Bộ Tinh Thể Aether + 3 Phụ Kiện + Huyết Nguyệt Đại Kiếm + Kho nguyên liệu)", "hint": ""}
		"all_items":
			for id_v in GameData.ITEMS.keys():
				var iid: String = String(id_v)
				var k: String = String(GameData.ITEMS[iid].get("kind", ""))
				var qty: int = 20 if (k == "material" or k == "structure") else (10 if k == "consumable" else 1)
				player.add_to_bag(iid, qty)
			player.sort_inventory()
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#ffe066"), 24, 6.4, true)
			return {"summary": "Đã mở khóa & thêm toàn bộ 47 Vật Phẩm vào Kho Đồ [C]!", "hint": ""}
		"weapons":
			for wid in ["sword_explorer", "sword_rune", "staff_starlight", "sword_bloodmoon"]:
				player.add_item(wid, 1)
			_select_or_equip_hotbar_item(player, "sword_bloodmoon")
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#ff5c74"), 16, 5.2, true)
			return {"summary": "Cấp trọn bộ 4 Vũ Khí (Đoản Kiếm Aether · Linh Kiếm · Trượng Tinh Quang · Huyết Nguyệt Đại Kiếm)", "hint": ""}
		"tools":
			for tid in ["pickaxe_copper", "pickaxe_iron", "pickaxe_aether"]:
				player.add_item(tid, 1)
			player.add_item("item_torch", 20)
			_select_or_equip_hotbar_item(player, "pickaxe_aether")
			return {"summary": "Cấp trọn bộ 3 Cúp Đào Mỏ (Đồng · Sắt · Tinh Thể Aether) + 20 Đuốc 3D", "hint": ""}
		"armor":
			for aid in ["helm_copper", "chest_copper", "greaves_copper", "helm_vanguard", "armor_vanguard", "greaves_vanguard", "helm_aether", "chest_aether", "greaves_aether"]:
				player.add_to_bag(aid, 1)
			player.sort_inventory()
			return {"summary": "Cấp toàn bộ 3 Bộ Giáp (Đồng · Long Huyết · Tinh Thể Aether) vào Kho [C]", "hint": ""}
		"accessories":
			player.equip_item("acc_hermes_boots", false)
			player.equip_item("acc_cloud_bottle", false)
			player.equip_item("acc_dash_shield", false)
			player.add_to_bag("acc_mana_flower", 1)
			player.add_to_bag("acc_warrior_emblem", 1)
			return {"summary": "Trang bị 3 Phụ Kiện (Hermes · Bình Mây · Khiên Húc) & thêm Hoa Mana + Ấn Chiến Binh vào Túi!", "hint": ""}
		"materials":
			for mp in [["item_wood", 30], ["item_stone", 30], ["item_ore_copper", 20], ["item_ore_iron", 20], ["item_ore_crimson", 15], ["item_crystal_aether", 20], ["item_bar_copper", 15], ["item_bar_iron", 15], ["item_bar_aether", 15], ["item_gel", 20], ["item_lens", 10], ["item_core_crimson", 3]]:
				player.add_to_bag(String(mp[0]), int(mp[1]))
			player.sort_inventory()
			return {"summary": "Bơm đầy Kho Nguyên Liệu (Gỗ, Đá, Quặng, Phôi, Tinh Thể, Gel, Hồn Cốt & Lõi Boss)", "hint": ""}
		"skins":
			for sid in ["skin_unicorn", "skin_chiikawa", "skin_hachiware", "skin_usagi", "skin_purin", "skin_courage_eggplant", "skin_tapi_potato", "skin_lollipop_kid", "skin_propeller_hamster"]:
				player.add_to_bag(sid, 1)
			player.add_to_bag("weapon_rainbow_lollipop", 1)
			return {"summary": "Cấp đủ 9 Bùa Biến Hình 24-View (gồm Bé Chong Chóng Kẹo Mút & Bé Hamster Chong Chóng Kẹo Hồng) vào Túi [C]", "hint": ""}
		_:
			# Default 'starter' pack when user asks generically "lấy items" / "lấy đồ"!
			player.add_item("sword_rune", 1)
			player.add_item("pickaxe_iron", 1)
			player.add_item("staff_starlight", 1)
			player.add_item("item_potion_heal", 5)
			player.add_item("item_potion_mana", 5)
			player.add_to_bag("item_wood", 20)
			player.add_to_bag("item_crystal_aether", 12)
			player.add_item("item_boss_idol", 1)
			player.sort_inventory()
			# Also drop 3 visible sparkling 2D3D loot pickups right ahead so the player sees items pop out in 3D!
			var drop_items: Array[String] = ["item_crystal_aether", "item_potion_heal", "item_bar_aether"]
			for di in range(drop_items.size()):
				var sp_off: float = (float(di) - 1.0) * 0.95
				game._spawn_drop(drop_items[di], 1, player.pos3 + fwd * 2.2 + right_v * sp_off + Vector3(0.0, 0.35, 0.0))
			vfx.spawn_burst(player.pos3 + Vector3(0.0, 1.0, 0.0), Color("#6ef5c8"), 18, 5.4, true)
			return {
				"summary": "Cấp Gói Tiếp Tế Items (Linh Kiếm · Cúp Sắt · Trượng · 5 Bình Máu/Mana · 20 Gỗ · 12 Tinh Thể · Ấn Boss + Rớt đồ 2D3D)",
				"hint": "💡 Gõ 'lấy <tên món> [số lượng]', 'lấy tất cả items' hoặc '/items' để xem đủ 45 vật phẩm!",
			}


static func suggest_completions(partial: String) -> Array[String]:
	var raw: String = partial.strip_edges()
	if raw == "":
		return []
	var f: String = fold_vn(raw)
	var out: Array[String] = []

	if raw.begins_with("/"):
		var slash_pool: Array[String] = [
			"/summon boss",
			"/summon golem 3",
			"/give sword_bloodmoon 1",
			"/give item_crystal_aether 15",
			"/drop item_potion_heal 5",
			"/equip aether",
			"/build arena",
			"/items",
			"/boss phase3",
			"/god",
			"/heal",
			"/zoom 70",
			"/clear",
		]
		for sc in slash_pool:
			if sc.begins_with(f) or sc.find(f.trim_prefix("/")) != -1:
				out.append(sc)
				if out.size() >= 3:
					return out
		return out

	if _has_any(f, ["trieu", "goi", "spawn", "box", "bos", "boss", "malakor", "trum"]):
		var boss_sugs: Array[String] = ["triệu hồi boss", "triệu hồi boss phase 3", "triệu hồi 3 golem", "triệu hồi 2 kỵ sĩ"]
		for bs in boss_sugs:
			if out.size() < 3:
				out.append(bs)
		return out

	if _has_any(f, ["lay", "cho", "xin", "give", "rot", "drop", "mac", "equip"]):
		var prefix_v: String = "rớt " if _has_any(f, ["rot", "drop"]) else ("mặc " if _has_any(f, ["mac", "equip"]) else "lấy ")
		# Match specific GameData.ITEMS against the rest of the typed phrase!
		var rest_toks: Array[String] = _tokenize(f)
		var q_part: String = ""
		for rt in rest_toks:
			if not ["lay", "cho", "xin", "give", "rot", "drop", "mac", "equip", "toi", "minh"].has(rt) and not rt.is_valid_int():
				q_part += ("" if q_part == "" else " ") + rt
		if q_part != "":
			for id_v in GameData.ITEMS.keys():
				var iid: String = String(id_v)
				var nm: String = String(GameData.ITEMS[iid]["name"])
				var fnm: String = fold_vn(nm)
				if fnm.find(q_part) != -1 or iid.find(q_part) != -1:
					out.append(prefix_v + nm.to_lower())
					if out.size() >= 3:
						return out
		for fallback_s in ["lấy items", "lấy huyết nguyệt đại kiếm", "lấy 20 gỗ sồi", "lấy tất cả items"]:
			if not out.has(fallback_s) and out.size() < 3:
				out.append(fallback_s)
		return out

	# General item / command matching
	var quick_pool: Array[Array] = [
		["triệu hồi boss", "trieu hoi boss malakor boxx"],
		["lấy items", "lay items do vat pham"],
		["full đồ cuối", "full do cuoi giap aether"],
		["xây đấu trường", "xay dau truong arena"],
		["bất tử", "bat tu god mode"],
		["ban đêm", "ban dem night sao"],
		["đổi hachiware", "doi hachiware meo xanh"],
		["đổi chiikawa", "doi chiikawa gau trang"],
		["đổi courage hồng", "doi courage cho nhut nhat cho hong"],
		["/items", "danh sach 47 items"],
	]
	for qp in quick_pool:
		if String(qp[1]).find(f) != -1:
			out.append(String(qp[0]))
			if out.size() >= 3:
				return out
	# Also search items directly
	if f.length() >= 2:
		for id_v in GameData.ITEMS.keys():
			var iid: String = String(id_v)
			var nm: String = String(GameData.ITEMS[iid]["name"])
			if fold_vn(nm).find(f) != -1 or iid.find(f) != -1:
				out.append("lấy " + nm.to_lower())
				if out.size() >= 3:
					return out
	return out


static func _format_item_catalog() -> String:
	var weapons: Array[String] = []
	var tools: Array[String] = []
	var armor: Array[String] = []
	var accs: Array[String] = []
	var mats: Array[String] = []
	for id_v in GameData.ITEMS.keys():
		var iid: String = String(id_v)
		var info: Dictionary = GameData.ITEMS[iid]
		var k: String = String(info.get("kind", ""))
		var nm: String = String(info.get("name", iid))
		if k in ["melee", "melee_wave", "ranged"]:
			weapons.append(nm)
		elif k == "pickaxe" or k == "structure":
			tools.append(nm)
		elif k == "armor":
			armor.append(nm)
		elif k == "accessory":
			accs.append(nm)
		else:
			mats.append(nm)
	return (
		"DANH SÁCH 47 ITEMS TRONG GAME (gõ 'lấy <tên> [SL]' hoặc 'rớt <tên>'):\n"
		+ "• Vũ khí: " + ", ".join(weapons) + "\n"
		+ "• Cúp & Công trình: " + ", ".join(tools) + "\n"
		+ "• Giáp (3 bộ): " + ", ".join(armor) + "\n"
		+ "• Phụ kiện (5): " + ", ".join(accs) + "\n"
		+ "• Bình thuốc, Nguyên liệu & Skin (" + str(mats.size()) + "): Gỗ Sồi, Đá Tảng, Quặng/Thỏi Đồng-Sắt-Aether, Tinh Thể, Bình Máu/Mana, Ấn Boss, 6 Skin (gồm Courage Cà Tím)...\n"
		+ "• Gói nhanh: 'lấy items' | 'lấy hết vũ khí' | 'lấy hết nguyên liệu' | 'lấy tất cả items'"
	)


static func _format_boss_catalog() -> String:
	var story_parts: Array[String] = []
	var event_parts: Array[String] = []
	for bid in CampaignRoster.BOSS_ORDER:
		var bi: Dictionary = CampaignRoster.get_boss(bid)
		var entry: String = "[" + String(bi.get("code", "")) + "] " + String(bi.get("short_name", bid)) + " (" + str(int(bi.get("max_hp", 0))) + " HP)"
		if String(bi.get("category", "story")) == "event":
			event_parts.append(entry)
		else:
			story_parts.append(entry)
	return (
		"DANH SÁCH 19 BOSS CHIẾN DỊCH & SỰ KIỆN (gõ 'triệu hồi <tên/mã>' hoặc '/boss s12', hoặc nhấn [Shift+B]):\n"
		+ "• 12 Boss Hành Trình: " + ", ".join(story_parts) + "\n"
		+ "• 7 Boss Sự Kiện & Superboss: " + ", ".join(event_parts)
	)


static func _format_npc_catalog() -> String:
	var parts: Array[String] = []
	for nid in CampaignRoster.NPC_ORDER:
		var ni: Dictionary = CampaignRoster.get_npc(nid)
		parts.append(String(ni.get("name", nid)) + " (" + String(ni.get("role", "")) + ")")
	return (
		"DANH SÁCH 6 NPC THÁNH ĐỊA (nhấn [F] khi đứng gần hoặc gõ 'gặp <tên NPC>' / '/npc torin'):\n"
		+ "• " + "\n• ".join(parts)
	)


static func _teleport(player: Player2D3D, world_map: World3DMap, vfx: VfxManager, x: float, z: float) -> void:
	var y: float = world_map.get_ground_y(x, z)
	player.pos3 = Vector3(x, y, z)
	player.vel3 = Vector3.ZERO
	player.position = player.pos3
	vfx.spawn_burst(player.pos3 + Vector3(0.0, 0.9, 0.0), Color("#5ce8ff"), 16, 5.2, true)


static func _spawn_nodes_ring(world_map: World3DMap, vfx: VfxManager, kind: String, count: int, origin: Vector3, fx_col: Color) -> void:
	for i in range(count):
		var t: float = float(i) / float(maxi(1, count - 1)) if count > 1 else 0.5
		var ang: float = lerpf(deg_to_rad(-160.0), deg_to_rad(-20.0), t) + randf_range(-0.10, 0.10)
		var dist: float = randf_range(3.8, 5.6)
		var nx: float = clampf(origin.x + cos(ang) * dist, -38.0, 38.0)
		var nz: float = clampf(origin.z + sin(ang) * dist, -36.0, 36.0)
		if world_map.is_in_water(nx, nz):
			nx += 4.5 if nx > -21.0 else -4.5
		var rn: ResourceNode3D = world_map.spawn_node_at(kind, nx, nz)
		vfx.spawn_burst(rn.position + Vector3(0.0, 0.9, 0.0), fx_col, 10, 4.4, true)


static func _spawn_enemies_ring(game: Node, kind: String, count: int, origin: Vector3, fwd: Vector3, right_v: Vector3) -> void:
	for i in range(count):
		var spread: float = (float(i) - float(count - 1) * 0.5) * 2.2
		var target: Vector3 = origin + fwd * 5.2 + right_v * spread
		target.x = clampf(target.x, -38.0, 38.0)
		target.z = clampf(target.z, -36.0, 36.0)
		target.y = game.world_map.get_ground_y(target.x, target.z)
		game._spawn_enemy(kind, target)
		game.vfx.spawn_burst(target + Vector3(0.0, 0.8, 0.0), Color("#ff5c8a"), 10, 4.8, true)


static func _load_kg_snapshot() -> Dictionary:
	var p: String = ProjectSettings.globalize_path("res://vault/.kg_cache/graph_snapshot.json")
	if not FileAccess.file_exists(p):
		return {}
	var f: FileAccess = FileAccess.open(p, FileAccess.READ)
	if f == null:
		return {}
	var raw: String = f.get_as_text()
	f.close()
	var parsed: Variant = JSON.parse_string(raw)
	return parsed if (parsed is Dictionary) else {}


static func _format_kg_overview() -> String:
	var snap: Dictionary = _load_kg_snapshot()
	if snap.is_empty():
		return "Chưa tìm thấy vault/.kg_cache/graph_snapshot.json — hãy chạy `tools/gameplay_kg_engine.py sync`."
	var sm: Dictionary = snap.get("summary", {})
	var cnts: Dictionary = sm.get("counts_by_type", {})
	var sync_lbl: String = "ĐỒNG BỘ 100%" if bool(sm.get("in_sync", false)) else "CÓ LỆCH DỮ LIỆU"
	return (
		"OBSIDIAN GAMEPLAY KNOWLEDGE GRAPH (MCP `terraria3d-kg`):\n"
		+ "• Tổng: " + str(int(sm.get("total_nodes", 0))) + " nodes · " + str(int(sm.get("total_edges", 0))) + " liên kết [[wikilink]] · Trạng thái: " + sync_lbl + "\n"
		+ "• Items: " + str(int(cnts.get("item", 0))) + " | Công thức: " + str(int(cnts.get("recipe", 0)))
		+ " | Heroes: " + str(int(cnts.get("hero", 0))) + " | Mobs/Boss: " + str(int(cnts.get("mob", 0)) + int(cnts.get("boss", 0)))
		+ " | 2D3D VFX: " + str(int(cnts.get("vfx", 0))) + "\n"
		+ "• Vault: " + str(snap.get("vault_path", "vault/")) + "\n"
		+ "• Mẹo: Gõ `tra cứu <tên item/boss>` (VD: `tra cứu huyết nguyệt`) hoặc `mở obsidian` để xem Graph View!"
	)


static func _query_kg_snapshot(query: String) -> String:
	var snap: Dictionary = _load_kg_snapshot()
	if snap.is_empty() or not (snap.get("nodes", null) is Dictionary):
		return "Kho tri thức chưa sẵn sàng — chạy `gameplay_kg_engine.py sync`."
	var nodes: Dictionary = snap["nodes"]
	var ql: String = fold_vn(query)
	var best_id: String = ""
	var best_score: int = 0
	for k in nodes.keys():
		var nd: Dictionary = nodes[k]
		var nid: String = fold_vn(str(nd.get("id", k)))
		var nname: String = fold_vn(str(nd.get("name", "")))
		var ndesc: String = fold_vn(str(nd.get("desc", "")))
		var sc: int = 0
		if ql == nid or ql == nname:
			sc = 100
		elif nid.find(ql) != -1:
			sc = 75
		elif nname.find(ql) != -1:
			sc = 60
		elif ndesc.find(ql) != -1:
			sc = 30
		if sc > best_score:
			best_score = sc
			best_id = str(k)
	if best_id == "":
		return "Không tìm thấy node '" + query + "' trong Obsidian Knowledge Graph."
	var node_d: Dictionary = nodes[best_id]
	var stats: Dictionary = node_d.get("stats", {})
	var stat_parts: Array[String] = []
	for sk in stats.keys():
		if sk != "ing":
			stat_parts.append(str(sk) + "=" + str(stats[sk]))
	var out_a: Array = node_d.get("out", [])
	var in_a: Array = node_d.get("in", [])
	var out_s: Array[String] = []
	for o_v in out_a:
		var os: String = str(o_v)
		if os != "00-MOC-Gameplay-Graph" and out_s.size() < 6:
			out_s.append("[[" + os + "]]")
	var in_s: Array[String] = []
	for i_v in in_a:
		var is_s: String = str(i_v)
		if is_s != "00-MOC-Gameplay-Graph" and in_s.size() < 6:
			in_s.append("[[" + is_s + "]]")
	return (
		"GRAPH NODE: " + str(node_d.get("name", best_id)) + " (`" + best_id + "` | " + str(node_d.get("type", "")) + ")\n"
		+ "• Thông số: " + (", ".join(stat_parts) if not stat_parts.is_empty() else "Xem chi tiết trong Obsidian") + "\n"
		+ "• Liên kết ra: " + (", ".join(out_s) if not out_s.is_empty() else "—") + "\n"
		+ "• Liên kết vào: " + (", ".join(in_s) if not in_s.is_empty() else "—") + "\n"
		+ "• File Obsidian: `vault/" + str(node_d.get("path", "")) + "`"
	)
