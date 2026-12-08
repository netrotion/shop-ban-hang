class_name CampaignHubModal
extends Control

## Unified 4-Tab Pixel Low-Poly 9-Slice Campaign Hub (`[K]` / `[B]` / NPC Interact):
##   Tab 0: 10 Hệ Phái & Tinh Hồn (4 Core + 6 Expanded Classes, Trial Kits, Soul Lv.1-100 & 3 Talent Trees)
##   Tab 1: 12 Cổng Hầm Ngục & Tháp Vô Tận (Mode Filters, 3 Difficulty Gems, Attunement 0-100%, Boss Seal)
##   Tab 2: 6 NPC Thánh Địa (Lumina, Bobo Shop, Torin Enhance/Reforge Pity 9, Mira Elixirs/7 Event Bosses, Lyra & Chronos)
##   Tab 3: Sổ Tay Bestiary & Săn Thưởng (Live 2D3D Portraits, 12-22 Skills, Loot, Daily Hunt Bounty)

signal closed()
signal trial_class_requested(class_id: String)
signal talent_upgrade_requested(branch_key: String)   # "vit" | "atk" | "mob"
signal dungeon_wave_requested(dungeon_id: String, diff_tier: int)
signal dungeon_boss_summon_requested(boss_id: String, daytime_enraged: bool)
signal npc_shop_buy_requested(item_id: String, count: int, price: int)
signal npc_quick_sell_requested()
signal npc_reforge_requested()
signal npc_enhance_requested()
signal npc_unlock_acc_slot_requested()
signal npc_lumina_bless_requested()
signal npc_elixir_brew_requested(elixir_id: String, price: int)
signal npc_skin_select_requested(skin_id: String)
signal npc_bounty_claim_requested()

const ClassReg := preload("res://scripts/core/class_registry.gd")

const FALLBACK_CLASS_ORDER: Array[String] = [
	"melee",
	"ranger",
	"mage",
	"summoner",
	"rogue",
	"paladin",
	"bard",
	"alchemist",
	"reaper",
	"chronomancer",
	"engineer",
]

const HERO_SKIN_CARDS: Array[Dictionary] = [
	{"id": "hero_unicorn", "name": "Hamster Kỳ Lân"},
	{"id": "hero_chiikawa", "name": "Chiikawa Gấu Trắng"},
	{"id": "hero_hachiware", "name": "Hachiware Mèo Xanh"},
	{"id": "hero_usagi", "name": "Usagi Thỏ Vàng"},
	{"id": "hero_purin", "name": "Purin Pudding"},
	{"id": "hero_courage_eggplant", "name": "Chó Courage"},
	{"id": "hero_tapi_potato", "name": "Bé Khoai Tây Tapi"},
	{"id": "hero_lollipop_kid", "name": "Bé Chong Chóng Kẹo Mút"},
	{"id": "hero_propeller_hamster", "name": "Bé Hamster Chong Chóng"},
	{"id": "hero_wanderer", "name": "Kaelen Thợ Săn"},
	{"id": "hero_vanguard", "name": "Hộ Vệ Long Huyết"},
]

const EVENT_BOSS_IDS: Array[String] = [
	"boss_e1_sakura_stag_kami",
	"boss_e2_bloodmoon_jester",
	"boss_e3_sky_galleon_tempest",
	"boss_e4_mirage_sand_sphinx",
	"boss_e5_seraphina_prism_empress",
	"boss_e6_pumpkin_dreadlord_samhain",
	"boss_e7_omega_chronos_prime",
	"boss_e8_neon_cyber_mantis",
	"boss_e9_glacial_valkyrie_skadi",
	"boss_e10_cinder_phoenix_solenne",
	"boss_e11_ancient_treant_yggdrakon",
	"boss_e12_crimson_count_nosferatu",
	"boss_e13_celestial_maestro_orpheus",
	"boss_e14_grand_inquisitor_luxion",
]

var _sb_slate: StyleBoxTexture
var _sb_mid: StyleBoxTexture
var _sb_btn_n: StyleBoxTexture
var _sb_btn_h: StyleBoxTexture
var _sb_btn_d: StyleBoxTexture
var _sb_btn_ai: StyleBoxTexture
var _sb_input: StyleBoxTexture
var _sb_slot_n: StyleBoxTexture
var _sb_slot_s: StyleBoxTexture

var _sb_bar_frame: StyleBoxTexture
var _sb_fill_cyan: StyleBoxTexture
var _sb_fill_gold: StyleBoxTexture
var _sb_fill_green: StyleBoxTexture
var _sb_fill_purple: StyleBoxTexture
var _sb_fill_boss: StyleBoxTexture

var _backdrop: ColorRect
var _main_panel: PanelContainer
var _hdr_sub_lbl: Label
var _hdr_gold_lbl: Label
var _tab_btns: Array[Button] = []
var _tab_pages: Array[Control] = []

var _current_tab: int = 0
var _last_player: Variant = null
var _last_bosses_slain: int = 0

var _selected_class_id: String = "melee"
var _selected_dungeon_id: String = "dungeon_01_emerald_grove"
var _dungeon_filter: String = "all"
var _selected_diff_tier: int = 0
var _selected_npc_id: String = "npc_elder_lumina"
var _e5_daytime_enraged: bool = false
var _selected_boss_id: String = "boss_s1_prism_slime_emperor"

var _portrait_cache: Dictionary = {}

# Tab 0 refs
var _t0_active_badge: Label
var _t0_class_grid: GridContainer
var _t0_det_icon: TextureRect
var _t0_det_name: Label
var _t0_det_badge: Label
var _t0_det_lore: Label
var _t0_det_mech: Label
var _t0_kit_row: HBoxContainer
var _t0_trial_btn: Button
var _t0_soul_title: Label
var _t0_talent_pts_lbl: Label
var _t0_xp_bar: ProgressBar
var _t0_xp_lbl: Label
var _t0_btn_vit: Button
var _t0_btn_atk: Button
var _t0_btn_mob: Button
var _t0_hp_mile_lbl: Label
var _t0_hp_bar: ProgressBar

# Tab 1 refs
var _t1_filter_btns: Dictionary = {}
var _t1_diff_btns: Array[Button] = []
var _t1_hardmode_lbl: Label
var _t1_list_vbox: VBoxContainer
var _t1_ins_title: Label
var _t1_ins_stage: Label
var _t1_boss_portrait: TextureRect
var _t1_boss_name: Label
var _t1_boss_stats: Label
var _t1_ins_desc: Label
var _t1_att_bar: ProgressBar
var _t1_att_lbl: Label
var _t1_m50_lbl: Label
var _t1_m100_lbl: Label
var _t1_wave_btn: Button
var _t1_summon_btn: Button

# Tab 2 refs
var _t2_npc_btns: Dictionary = {}
var _t2_gold_lbl: Label
var _t2_npc_portrait: TextureRect
var _t2_npc_name: Label
var _t2_npc_role: Label
var _t2_npc_greet: Label
var _t2_workspace: Control

# Tab 3 refs
var _t3_comp_lbl: Label
var _t3_comp_bar: ProgressBar
var _t3_bounty_lbl: Label
var _t3_bounty_btn: Button
var _t3_grid: GridContainer
var _t3_portrait: TextureRect
var _t3_boss_name: Label
var _t3_boss_meta: Label
var _t3_boss_kills_lbl: Label
var _t3_skills_hdr: Label
var _t3_skills_grid: GridContainer
var _t3_loot_row: HBoxContainer
var _t3_e5_day_chk: Button
var _t3_fight_btn: Button


func setup(
	sb_slate: StyleBoxTexture,
	sb_mid: StyleBoxTexture,
	sb_btn_n: StyleBoxTexture,
	sb_btn_h: StyleBoxTexture,
	sb_btn_d: StyleBoxTexture,
	sb_btn_ai: StyleBoxTexture,
	sb_input: StyleBoxTexture,
	sb_slot_n: StyleBoxTexture,
	sb_slot_s: StyleBoxTexture
) -> void:
	_sb_slate = sb_slate
	_sb_mid = sb_mid
	_sb_btn_n = sb_btn_n
	_sb_btn_h = sb_btn_h
	_sb_btn_d = sb_btn_d
	_sb_btn_ai = sb_btn_ai
	_sb_input = sb_input
	_sb_slot_n = sb_slot_n
	_sb_slot_s = sb_slot_s

	_sb_bar_frame = _make_9slice_safe("res://assets/ui/ui_bar_frame.png", 5.0, 4.0, 4.0, _sb_input)
	_sb_fill_cyan = _make_bar_fill_safe("res://assets/ui/ui_hp_fill_cyan.png", Color("#3be2ff"))
	_sb_fill_gold = _make_bar_fill_safe("res://assets/ui/ui_hp_fill_gold.png", Color("#ffca4a"))
	_sb_fill_green = _make_bar_fill_safe("res://assets/ui/ui_hp_fill_green.png", Color("#4ee88a"))
	_sb_fill_purple = _make_bar_fill_safe("res://assets/ui/ui_hp_fill_purple.png", Color("#b86cff"))
	_sb_fill_boss = _make_bar_fill_safe("res://assets/ui/ui_boss_fill.png", Color("#ff4664"))

	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_STOP
	visible = false

	_backdrop = ColorRect.new()
	_backdrop.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_backdrop.color = Color(0.02, 0.03, 0.08, 0.66)
	_backdrop.mouse_filter = Control.MOUSE_FILTER_STOP
	add_child(_backdrop)

	_main_panel = PanelContainer.new()
	_main_panel.anchor_left = 0.5
	_main_panel.anchor_right = 0.5
	_main_panel.anchor_top = 0.5
	_main_panel.anchor_bottom = 0.5
	_main_panel.offset_left = -610
	_main_panel.offset_right = 610
	_main_panel.offset_top = -370
	_main_panel.offset_bottom = 370
	_main_panel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_main_panel.add_theme_stylebox_override("panel", _sb_slate)
	add_child(_main_panel)

	var root_v := VBoxContainer.new()
	root_v.add_theme_constant_override("separation", 7)
	_main_panel.add_child(root_v)

	# --- Header ---
	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 8)
	hdr.alignment = BoxContainer.ALIGNMENT_CENTER
	root_v.add_child(hdr)

	var emblem := TextureRect.new()
	emblem.custom_minimum_size = Vector2(30, 30)
	emblem.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	emblem.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	emblem.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var emb_tex: Texture2D = _safe_load_png("res://assets/ui/ui_portal_gem.png")
	if emb_tex == null:
		emb_tex = _safe_load_png("res://assets/ui/ui_mana_gem.png")
	if emb_tex != null:
		emblem.texture = emb_tex
	hdr.add_child(emblem)

	var title_col := VBoxContainer.new()
	title_col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	title_col.add_theme_constant_override("separation", 1)
	hdr.add_child(title_col)

	var title_lbl := Label.new()
	title_lbl.text = "AETHERFALL — TRUNG TÂM CHIẾN DỊCH · " + str(ClassRegistry.CLASS_ORDER.size()) + " HỆ PHÁI · 12 HẦM NGỤC · 6 NPC"
	_style_lbl(title_lbl, 14, Color("#ffe38a"), true, 3)
	title_col.add_child(title_lbl)

	_hdr_sub_lbl = Label.new()
	_hdr_sub_lbl.text = "Tinh Hồn Lv.1 · 0/" + str(CampaignRoster.BOSS_ORDER.size()) + " Boss Đã Hạ · Chế Độ Khởi Nguyên"
	_style_lbl(_hdr_sub_lbl, 10, Color("#a9c4e8"), false, 2)
	title_col.add_child(_hdr_sub_lbl)

	var gold_pill := PanelContainer.new()
	gold_pill.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	gold_pill.add_theme_stylebox_override("panel", _sb_input)
	hdr.add_child(gold_pill)

	var gold_hb := HBoxContainer.new()
	gold_hb.add_theme_constant_override("separation", 6)
	gold_pill.add_child(gold_hb)

	var coin_ico := TextureRect.new()
	coin_ico.custom_minimum_size = Vector2(18, 18)
	coin_ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	coin_ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	coin_ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var coin_tex: Texture2D = _get_coin_texture()
	if coin_tex != null:
		coin_ico.texture = coin_tex
	gold_hb.add_child(coin_ico)

	_hdr_gold_lbl = Label.new()
	_hdr_gold_lbl.text = "0 Vàng"
	_style_lbl(_hdr_gold_lbl, 12, Color("#ffd858"), true, 2)
	gold_hb.add_child(_hdr_gold_lbl)

	var close_btn := Button.new()
	close_btn.text = "ĐÓNG [ESC]"
	close_btn.custom_minimum_size = Vector2(102, 30)
	_style_btn(close_btn, 10, false)
	close_btn.pressed.connect(close_hub)
	hdr.add_child(close_btn)

	# --- 4 Main Navigation Tabs ---
	var tab_row := HBoxContainer.new()
	tab_row.add_theme_constant_override("separation", 6)
	root_v.add_child(tab_row)

	var tab_titles: Array[String] = [
		"⚔ " + str(ClassRegistry.CLASS_ORDER.size()) + " HỆ PHÁI & TINH HỒN",
		"🌀 12 CỔNG HẦM NGỤC & THÁP VÔ TẬN",
		"🏘 6 NPC THÁNH ĐỊA (Shop · Rèn · Giả Kim)",
		"📖 SỔ TAY BESTIARY " + str(CampaignRoster.BOSS_ORDER.size()) + " BOSS & SĂN THƯỞNG",
	]
	_tab_btns.clear()
	for ti in range(tab_titles.size()):
		var tb := Button.new()
		tb.text = tab_titles[ti]
		tb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		tb.custom_minimum_size = Vector2(0, 34)
		_style_btn(tb, 11, ti == 0)
		var cap_ti: int = ti
		tb.pressed.connect(func() -> void: _switch_tab(cap_ti))
		tab_row.add_child(tb)
		_tab_btns.append(tb)

	# --- Tab Body Stack ---
	var body_wrap := PanelContainer.new()
	body_wrap.size_flags_vertical = Control.SIZE_EXPAND_FILL
	body_wrap.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	body_wrap.add_theme_stylebox_override("panel", _sb_mid)
	root_v.add_child(body_wrap)

	var page_holder := Control.new()
	page_holder.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	page_holder.size_flags_vertical = Control.SIZE_EXPAND_FILL
	body_wrap.add_child(page_holder)

	_tab_pages.clear()
	_tab_pages.append(_build_tab_classes())
	_tab_pages.append(_build_tab_dungeons())
	_tab_pages.append(_build_tab_npcs())
	_tab_pages.append(_build_tab_bestiary())
	for p in _tab_pages:
		page_holder.add_child(p)
		p.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)

	_switch_tab(0)


func open_hub(tab_idx: int, player: Variant, bosses_slain: int, npc_focus_id: String = "") -> void:
	if npc_focus_id != "":
		var resolved_npc: String = _resolve_npc_id(npc_focus_id)
		if resolved_npc != "":
			_selected_npc_id = resolved_npc
	_last_player = player
	_last_bosses_slain = bosses_slain
	_selected_diff_tier = clampi(_p_int(player, ["dungeon_diff_tier", "diff_tier"], _selected_diff_tier), 0, 2)
	visible = true
	_switch_tab(clampi(tab_idx, 0, 3))
	refresh_view(player, bosses_slain)


func refresh_view(player: Variant, bosses_slain: int) -> void:
	_last_player = player
	_last_bosses_slain = bosses_slain

	var gold_v: int = _p_int(player, ["gold_coins", "gold", "coins"], 0)
	var soul_lv: int = _p_int(player, ["soul_level", "level"], 1)
	var is_hm: bool = _is_hardmode_unlocked(player, bosses_slain)
	var kills_map: Dictionary = _p_dict(player, ["boss_kills", "bestiary_kills"])
	var killed_unique: int = 0
	for bid in CampaignRoster.BOSS_ORDER:
		if int(kills_map.get(bid, 0)) > 0:
			killed_unique += 1
	var shown_slain: int = maxi(killed_unique, bosses_slain)

	if _hdr_gold_lbl != null:
		_hdr_gold_lbl.text = _fmt_num(gold_v) + " Vàng"
	if _hdr_sub_lbl != null:
		var mode_str: String = "GĐ3 HARDMODE ĐÃ MỞ" if is_hm else "GĐ1–2 Khởi Nguyên / Pre-Hard"
		_hdr_sub_lbl.text = (
			"Tinh Hồn Lv." + str(soul_lv)
			+ " · Đã hạ " + str(shown_slain) + " Boss"
			+ " · Bestiary " + str(killed_unique) + "/" + str(CampaignRoster.BOSS_ORDER.size())
			+ " · " + mode_str
		)

	_refresh_tab_classes(player)
	_refresh_tab_dungeons(player, bosses_slain)
	_refresh_tab_npcs(player, bosses_slain)
	_refresh_tab_bestiary(player, bosses_slain)


func close_hub() -> void:
	if not visible:
		return
	visible = false
	closed.emit()


func is_open() -> bool:
	return visible


func _switch_tab(idx: int) -> void:
	_current_tab = clampi(idx, 0, _tab_pages.size() - 1)
	for i in range(_tab_pages.size()):
		_tab_pages[i].visible = (i == _current_tab)
		if i < _tab_btns.size():
			_style_btn(_tab_btns[i], 11, i == _current_tab)
			if i == _current_tab:
				_tab_btns[i].add_theme_color_override("font_color", Color("#ffe38a"))


# ==============================================================================
# TAB 0: 10 HỆ PHÁI & TINH HỒN
# ==============================================================================

func _build_tab_classes() -> Control:
	var hb := HBoxContainer.new()
	hb.add_theme_constant_override("separation", 10)

	# --- Left: 2x5 Class Grid ---
	var left_v := VBoxContainer.new()
	left_v.custom_minimum_size = Vector2(502, 0)
	left_v.add_theme_constant_override("separation", 6)
	hb.add_child(left_v)

	var left_hdr := HBoxContainer.new()
	left_hdr.add_theme_constant_override("separation", 6)
	left_v.add_child(left_hdr)

	var l_title := Label.new()
	l_title.text = str(ClassRegistry.CLASS_ORDER.size()) + " HỆ PHÁI (4 CHÍNH + 6 MỞ RỘNG + KỸ SƯ)"
	l_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(l_title, 11, Color("#7ef2ff"), true, 2)
	left_hdr.add_child(l_title)

	_t0_active_badge = Label.new()
	_t0_active_badge.text = "Đang kích hoạt: ---"
	_style_lbl(_t0_active_badge, 10, Color("#98ffca"), true, 2)
	left_hdr.add_child(_t0_active_badge)

	var sc := ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	left_v.add_child(sc)

	_t0_class_grid = GridContainer.new()
	_t0_class_grid.columns = 2
	_t0_class_grid.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t0_class_grid.add_theme_constant_override("h_separation", 8)
	_t0_class_grid.add_theme_constant_override("v_separation", 8)
	sc.add_child(_t0_class_grid)

	# --- Right: Showcase + Soul Level & Talents ---
	var right_v := VBoxContainer.new()
	right_v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	right_v.add_theme_constant_override("separation", 8)
	hb.add_child(right_v)

	# Top Showcase Card
	var det_panel := PanelContainer.new()
	det_panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	det_panel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	det_panel.add_theme_stylebox_override("panel", _sb_slate)
	right_v.add_child(det_panel)

	var det_v := VBoxContainer.new()
	det_v.add_theme_constant_override("separation", 6)
	det_panel.add_child(det_v)

	var det_hdr := HBoxContainer.new()
	det_hdr.add_theme_constant_override("separation", 10)
	det_v.add_child(det_hdr)

	var icon_box := PanelContainer.new()
	icon_box.custom_minimum_size = Vector2(52, 52)
	icon_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	icon_box.add_theme_stylebox_override("panel", _sb_slot_s)
	det_hdr.add_child(icon_box)

	_t0_det_icon = TextureRect.new()
	_t0_det_icon.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_t0_det_icon.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_t0_det_icon.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	icon_box.add_child(_t0_det_icon)

	var det_title_col := VBoxContainer.new()
	det_title_col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	det_title_col.add_theme_constant_override("separation", 2)
	det_hdr.add_child(det_title_col)

	_t0_det_name = Label.new()
	_t0_det_name.text = "HỆ PHÁI"
	_style_lbl(_t0_det_name, 14, Color("#ffe38a"), true, 2)
	det_title_col.add_child(_t0_det_name)

	_t0_det_badge = Label.new()
	_t0_det_badge.text = "Hệ Chính"
	_style_lbl(_t0_det_badge, 10, Color("#7ef2ff"), true, 2)
	det_title_col.add_child(_t0_det_badge)

	_t0_det_lore = Label.new()
	_t0_det_lore.text = ""
	_t0_det_lore.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t0_det_lore, 11, Color("#dce8ff"), false, 2)
	det_v.add_child(_t0_det_lore)

	var mech_box := PanelContainer.new()
	mech_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	mech_box.add_theme_stylebox_override("panel", _sb_input)
	det_v.add_child(mech_box)

	_t0_det_mech = Label.new()
	_t0_det_mech.text = "✦ Cơ chế chiến đấu:"
	_t0_det_mech.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t0_det_mech, 10, Color("#98ffca"), false, 2)
	mech_box.add_child(_t0_det_mech)

	var kit_lbl := Label.new()
	kit_lbl.text = "TRANG BỊ ĐẶC TRƯNG HỆ PHÁI (VŨ KHÍ · GIÁP · ẤN HỆ):"
	_style_lbl(kit_lbl, 10, Color("#ffd858"), true, 2)
	det_v.add_child(kit_lbl)

	_t0_kit_row = HBoxContainer.new()
	_t0_kit_row.add_theme_constant_override("separation", 8)
	det_v.add_child(_t0_kit_row)

	_t0_trial_btn = Button.new()
	_t0_trial_btn.text = "⚡ TRANG BỊ BỘ THỬ NGHIỆM HỆ PHÁI"
	_t0_trial_btn.custom_minimum_size = Vector2(0, 36)
	_style_btn(_t0_trial_btn, 12, true)
	_t0_trial_btn.add_theme_color_override("font_color", Color("#98ffca"))
	_t0_trial_btn.pressed.connect(func() -> void:
		trial_class_requested.emit(_selected_class_id)
	)
	det_v.add_child(_t0_trial_btn)

	# Bottom Soul Level & Talent Tree Box
	var soul_panel := PanelContainer.new()
	soul_panel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	soul_panel.add_theme_stylebox_override("panel", _sb_slate)
	right_v.add_child(soul_panel)

	var soul_v := VBoxContainer.new()
	soul_v.add_theme_constant_override("separation", 6)
	soul_panel.add_child(soul_v)

	var soul_hdr := HBoxContainer.new()
	soul_hdr.add_theme_constant_override("separation", 8)
	soul_v.add_child(soul_hdr)

	_t0_soul_title = Label.new()
	_t0_soul_title.text = "TINH HỒN CHIẾN BINH — Cấp 1 / 100"
	_t0_soul_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(_t0_soul_title, 12, Color("#7ef2ff"), true, 2)
	soul_hdr.add_child(_t0_soul_title)

	_t0_talent_pts_lbl = Label.new()
	_t0_talent_pts_lbl.text = "Điểm Tiềm Năng: 0"
	_style_lbl(_t0_talent_pts_lbl, 11, Color("#ffe38a"), true, 2)
	soul_hdr.add_child(_t0_talent_pts_lbl)

	var xp_wrap := Control.new()
	xp_wrap.custom_minimum_size = Vector2(0, 22)
	soul_v.add_child(xp_wrap)

	_t0_xp_bar = _make_progress_bar(_sb_fill_cyan, 100.0, 0.0)
	_t0_xp_bar.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	xp_wrap.add_child(_t0_xp_bar)

	_t0_xp_lbl = Label.new()
	_t0_xp_lbl.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_t0_xp_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_t0_xp_lbl.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_style_lbl(_t0_xp_lbl, 10, Color("#ffffff"), true, 2)
	xp_wrap.add_child(_t0_xp_lbl)

	var tal_row := HBoxContainer.new()
	tal_row.add_theme_constant_override("separation", 8)
	soul_v.add_child(tal_row)

	_t0_btn_vit = Button.new()
	_t0_btn_vit.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t0_btn_vit.custom_minimum_size = Vector2(0, 50)
	_style_btn(_t0_btn_vit, 10, false)
	_t0_btn_vit.pressed.connect(func() -> void: talent_upgrade_requested.emit("vit"))
	tal_row.add_child(_t0_btn_vit)

	_t0_btn_atk = Button.new()
	_t0_btn_atk.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t0_btn_atk.custom_minimum_size = Vector2(0, 50)
	_style_btn(_t0_btn_atk, 10, false)
	_t0_btn_atk.pressed.connect(func() -> void: talent_upgrade_requested.emit("atk"))
	tal_row.add_child(_t0_btn_atk)

	_t0_btn_mob = Button.new()
	_t0_btn_mob.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t0_btn_mob.custom_minimum_size = Vector2(0, 50)
	_style_btn(_t0_btn_mob, 10, false)
	_t0_btn_mob.pressed.connect(func() -> void: talent_upgrade_requested.emit("mob"))
	tal_row.add_child(_t0_btn_mob)

	var hp_row := HBoxContainer.new()
	hp_row.add_theme_constant_override("separation", 8)
	soul_v.add_child(hp_row)

	var heart_ico := TextureRect.new()
	heart_ico.custom_minimum_size = Vector2(20, 20)
	heart_ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	heart_ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	heart_ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var h_tex: Texture2D = _safe_load_png("res://assets/ui/ui_heart_gem.png")
	if h_tex != null:
		heart_ico.texture = h_tex
	hp_row.add_child(heart_ico)

	_t0_hp_mile_lbl = Label.new()
	_t0_hp_mile_lbl.text = "Trái Tim Pha Lê: 0/15 · Quả Thần Mộc: 0/20 -> Base HP: 100"
	_t0_hp_mile_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(_t0_hp_mile_lbl, 10, Color("#ffb2c8"), true, 2)
	hp_row.add_child(_t0_hp_mile_lbl)

	_t0_hp_bar = _make_progress_bar(_sb_fill_boss, 600.0, 100.0)
	_t0_hp_bar.custom_minimum_size = Vector2(0, 14)
	soul_v.add_child(_t0_hp_bar)

	return hb


func _refresh_tab_classes(player: Variant) -> void:
	if _t0_class_grid == null:
		return
	var order: Array[String] = _get_class_order()
	if not order.has(_selected_class_id) and order.size() > 0:
		_selected_class_id = order[0]

	var held_weapon_id: String = _get_held_item_id(player)
	var armor_set: String = _p_str(player, ["active_armor_set"], "")
	var active_cls: String = String(ClassReg.detect_active_class(held_weapon_id, armor_set))
	if _t0_active_badge != null:
		if active_cls != "" and ClassReg.CLASSES.has(active_cls):
			var ac_dict: Dictionary = ClassReg.CLASSES[active_cls]
			_t0_active_badge.text = "Đang kích hoạt: " + _dstr(ac_dict, ["name", "title", "vn_name"], active_cls)
			_t0_active_badge.add_theme_color_override("font_color", Color("#98ffca"))
		else:
			_t0_active_badge.text = "Đang kích hoạt: Tự Do (Đổi vũ khí/giáp)"
			_t0_active_badge.add_theme_color_override("font_color", Color("#a9c4e8"))

	_clear_children(_t0_class_grid)
	for cid in order:
		var cinfo: Dictionary = ClassReg.CLASSES.get(cid, {})
		var is_sel: bool = (cid == _selected_class_id)
		var is_act: bool = (cid == active_cls)
		var is_core: bool = _is_core_class(cid, cinfo)
		var cname: String = _dstr(cinfo, ["name", "title", "vn_name"], cid.capitalize())
		var icon_path: String = _dstr(cinfo, ["icon", "icon_path"], "res://assets/ui/class_icon_" + cid + ".png")

		var card := Button.new()
		card.custom_minimum_size = Vector2(236, 92)
		card.clip_contents = true
		_style_card_btn(card, is_sel)
		var cap_cid: String = cid
		card.pressed.connect(func() -> void:
			_selected_class_id = cap_cid
			_refresh_tab_classes(_last_player)
		)
		_t0_class_grid.add_child(card)

		var mg := MarginContainer.new()
		mg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
		mg.mouse_filter = Control.MOUSE_FILTER_IGNORE
		mg.add_theme_constant_override("margin_left", 8)
		mg.add_theme_constant_override("margin_right", 8)
		mg.add_theme_constant_override("margin_top", 6)
		mg.add_theme_constant_override("margin_bottom", 6)
		card.add_child(mg)

		var row := HBoxContainer.new()
		row.mouse_filter = Control.MOUSE_FILTER_IGNORE
		row.add_theme_constant_override("separation", 8)
		mg.add_child(row)

		var ico_wrap := PanelContainer.new()
		ico_wrap.custom_minimum_size = Vector2(40, 40)
		ico_wrap.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		ico_wrap.mouse_filter = Control.MOUSE_FILTER_IGNORE
		ico_wrap.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		ico_wrap.add_theme_stylebox_override("panel", _sb_slot_s if is_sel else _sb_slot_n)
		row.add_child(ico_wrap)

		var ico := TextureRect.new()
		ico.custom_minimum_size = Vector2(24, 24)
		ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		ico.mouse_filter = Control.MOUSE_FILTER_IGNORE
		ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var ctex: Texture2D = _safe_load_png(icon_path)
		if ctex != null:
			ico.texture = ctex
		ico_wrap.add_child(ico)

		var col := VBoxContainer.new()
		col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		col.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		col.mouse_filter = Control.MOUSE_FILTER_IGNORE
		col.add_theme_constant_override("separation", 3)
		row.add_child(col)

		var n_lbl := Label.new()
		n_lbl.text = cname
		n_lbl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		n_lbl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(n_lbl, 11, Color("#ffe38a") if is_sel else Color("#eef3ff"), true, 2)
		col.add_child(n_lbl)

		var b_lbl := Label.new()
		var badge_t: String = "Hệ Chính" if is_core else "Hệ Mở Rộng"
		if is_act:
			badge_t += " · ★ ĐANG DÙNG"
		b_lbl.text = badge_t
		b_lbl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		b_lbl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		var b_col: Color = Color("#98ffca") if is_act else (Color("#7ef2ff") if is_core else Color("#d8a6ff"))
		_style_lbl(b_lbl, 10, b_col, is_act, 2)
		col.add_child(b_lbl)

	# --- Selected Class Details ---
	var sel_info: Dictionary = ClassReg.CLASSES.get(_selected_class_id, {})
	var sel_name: String = _dstr(sel_info, ["name", "title", "vn_name"], _selected_class_id.capitalize())
	var sel_core: bool = _is_core_class(_selected_class_id, sel_info)
	var sel_icon: String = _dstr(sel_info, ["icon", "icon_path"], "res://assets/ui/class_icon_" + _selected_class_id + ".png")
	var sel_tex: Texture2D = _safe_load_png(sel_icon)
	_t0_det_icon.texture = sel_tex
	_t0_det_name.text = sel_name
	_t0_det_badge.text = _dstr(sel_info, ["tier_tag"], "Hệ Chính" if sel_core else "Hệ Mở Rộng") + " · " + _dstr(sel_info, ["short_name", "role", "archetype"], "")
	_t0_det_badge.add_theme_color_override("font_color", Color("#7ef2ff") if sel_core else Color("#d8a6ff"))
	_t0_det_lore.text = _dstr(sel_info, ["role_desc", "lore", "desc", "description", "story"], "Hệ phái tinh anh trong Aetherfall: Terraria 3D2D.")
	var mech_txt: String = _dstr(sel_info, ["mechanic_desc", "mechanic", "unique_mechanic", "combat_mechanic", "passive"], "Sở hữu chuỗi đòn đánh & cộng hưởng giáp chuyên biệt.")
	_t0_det_mech.text = "✦ Cơ chế chiến đấu: " + mech_txt

	_rebuild_class_kit_row(_selected_class_id, sel_info)

	# --- Soul Level & 3 Talents ---
	var soul_lv: int = clampi(_p_int(player, ["soul_level", "level"], 1), 1, 100)
	var soul_xp: int = maxi(0, _p_int(player, ["soul_xp", "xp"], 0))
	var xp_need: int = maxi(1, int(ClassReg.xp_for_level(soul_lv)))
	var t_pts: int = maxi(0, _p_int(player, ["unspent_talents", "talent_points"], 0))
	var t_dict: Dictionary = _p_dict(player, ["talents", "talent_ranks"])
	var r_vit: int = int(t_dict.get("vit", _p_int(player, ["talent_vit"], 0)))
	var r_atk: int = int(t_dict.get("atk", _p_int(player, ["talent_atk"], 0)))
	var r_mob: int = int(t_dict.get("mob", _p_int(player, ["talent_mob"], 0)))

	_t0_soul_title.text = "TINH HỒN CHIẾN BINH — Cấp " + str(soul_lv) + " / 100"
	_t0_talent_pts_lbl.text = "Điểm Tiềm Năng: " + str(t_pts)
	_t0_talent_pts_lbl.add_theme_color_override("font_color", Color("#ffe38a") if t_pts > 0 else Color("#8ea0be"))

	_t0_xp_bar.max_value = float(xp_need)
	_t0_xp_bar.value = float(xp_need if soul_lv >= 100 else mini(soul_xp, xp_need))
	var xp_pct: int = 100 if soul_lv >= 100 else int(round((float(mini(soul_xp, xp_need)) / float(xp_need)) * 100.0))
	_t0_xp_lbl.text = "ĐẠT CẤP TỐI ĐA LV.100!" if soul_lv >= 100 else ("XP Tinh Hồn: " + str(soul_xp) + " / " + str(xp_need) + " (" + str(xp_pct) + "%)")

	_t0_btn_vit.text = "+ Sinh Tồn [Lv." + str(r_vit) + "]\n(+15 HP, +1 DEF)"
	_t0_btn_atk.text = "+ Tấn Công [Lv." + str(r_atk) + "]\n(+4% DMG, +1.5% Crit)"
	_t0_btn_mob.text = "+ Cơ Động [Lv." + str(r_mob) + "]\n(+3% SPD, -3% Dash CD)"
	_t0_btn_vit.disabled = (t_pts <= 0)
	_t0_btn_atk.disabled = (t_pts <= 0)
	_t0_btn_mob.disabled = (t_pts <= 0)
	_style_btn(_t0_btn_vit, 10, t_pts > 0)
	_style_btn(_t0_btn_atk, 10, t_pts > 0)
	_style_btn(_t0_btn_mob, 10, t_pts > 0)

	var hearts: int = clampi(_p_int(player, ["crystal_hearts_used", "crystal_hearts"], 0), 0, 15)
	var fruits: int = clampi(_p_int(player, ["worldtree_fruits_used", "worldtree_fruits", "life_fruits"], 0), 0, 20)
	var base_hp: int = 100 + hearts * 20 + fruits * 10
	var tal_hp: int = r_vit * 15
	_t0_hp_mile_lbl.text = (
		"Trái Tim Pha Lê: " + str(hearts) + "/15 · Quả Thần Mộc: " + str(fruits) + "/20 -> Base HP: " + str(base_hp)
		+ (" (+" + str(tal_hp) + " Sinh Tồn)" if tal_hp > 0 else " / 600")
	)
	_t0_hp_bar.max_value = 600.0
	_t0_hp_bar.value = float(base_hp)


func _rebuild_class_kit_row(cid: String, cinfo: Dictionary) -> void:
	_clear_children(_t0_kit_row)
	var kit: Dictionary = _extract_class_kit(cid, cinfo)
	var weapons: Array = kit["weapons"]
	var armors: Array = kit["armor"]
	var emblem_id: String = String(kit["emblem"])

	_add_kit_group(_t0_kit_row, "VŨ KHÍ", weapons, false)
	_add_kit_group(_t0_kit_row, "GIÁP", armors, false)
	if emblem_id != "":
		_add_kit_group(_t0_kit_row, "ẤN HỆ", [emblem_id], true)


func _add_kit_group(parent: HBoxContainer, title_txt: String, item_ids: Array, highlight: bool) -> void:
	var grp := PanelContainer.new()
	grp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	grp.add_theme_stylebox_override("panel", _sb_input)
	parent.add_child(grp)

	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 4)
	grp.add_child(v)

	var tl := Label.new()
	tl.text = title_txt
	tl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_style_lbl(tl, 10, Color("#ffe38a") if highlight else Color("#a9c4e8"), true, 2)
	v.add_child(tl)

	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", 6)
	v.add_child(row)

	for raw_id in item_ids:
		var item_id: String = String(raw_id)
		var slot := PanelContainer.new()
		slot.custom_minimum_size = Vector2(42, 42)
		slot.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		slot.add_theme_stylebox_override("panel", _sb_slot_s if highlight else _sb_slot_n)
		slot.tooltip_text = _get_item_tooltip(item_id)
		row.add_child(slot)

		var ico := TextureRect.new()
		ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		ico.tooltip_text = slot.tooltip_text
		var tex: Texture2D = _get_item_texture(item_id)
		if tex != null:
			ico.texture = tex
		slot.add_child(ico)


# ==============================================================================
# TAB 1: 12 CỔNG HẦM NGỤC & THÁP VÔ TẬN
# ==============================================================================

func _build_tab_dungeons() -> Control:
	var root := VBoxContainer.new()
	root.add_theme_constant_override("separation", 8)

	# --- Top Bar ---
	var top_bar := HBoxContainer.new()
	top_bar.add_theme_constant_override("separation", 6)
	root.add_child(top_bar)

	var filters: Array = [
		["all", "Tất Cả (12+1)"],
		["m1", "GĐ1 Khởi Nguyên"],
		["m2", "GĐ2 Pre-Hard"],
		["m3", "GĐ3 Hard Mode"],
	]
	_t1_filter_btns.clear()
	for f_pair in filters:
		var fk: String = String(f_pair[0])
		var fl: String = String(f_pair[1])
		var fb := Button.new()
		fb.text = fl
		fb.custom_minimum_size = Vector2(0, 30)
		_style_btn(fb, 10, fk == _dungeon_filter)
		fb.pressed.connect(func() -> void:
			_dungeon_filter = fk
			_refresh_tab_dungeons(_last_player, _last_bosses_slain)
		)
		top_bar.add_child(fb)
		_t1_filter_btns[fk] = fb

	var sp := Control.new()
	sp.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	top_bar.add_child(sp)

	var gem_ico := TextureRect.new()
	gem_ico.custom_minimum_size = Vector2(22, 22)
	gem_ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	gem_ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	gem_ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var g_tex: Texture2D = _safe_load_png("res://assets/ui/ui_portal_gem.png")
	if g_tex == null:
		g_tex = _safe_load_png("res://assets/ui/ui_mana_gem.png")
	if g_tex != null:
		gem_ico.texture = g_tex
	top_bar.add_child(gem_ico)

	var gem_names: Array[String] = ["Ngọc Chuẩn ×1.0", "Ngọc Tinh Anh ×1.5", "Ngọc Ác Mộng ×2.2"]
	_t1_diff_btns.clear()
	for gi in range(gem_names.size()):
		var gb := Button.new()
		gb.text = gem_names[gi]
		gb.custom_minimum_size = Vector2(0, 30)
		_style_btn(gb, 10, gi == _selected_diff_tier)
		var cap_gi: int = gi
		gb.pressed.connect(func() -> void:
			_selected_diff_tier = cap_gi
			_refresh_tab_dungeons(_last_player, _last_bosses_slain)
		)
		top_bar.add_child(gb)
		_t1_diff_btns.append(gb)

	var hm_box := PanelContainer.new()
	hm_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	hm_box.add_theme_stylebox_override("panel", _sb_input)
	top_bar.add_child(hm_box)

	_t1_hardmode_lbl = Label.new()
	_t1_hardmode_lbl.text = "🔒 PHONG ẤN HARDMODE"
	_style_lbl(_t1_hardmode_lbl, 10, Color("#ffae78"), true, 2)
	hm_box.add_child(_t1_hardmode_lbl)

	# --- Split Body ---
	var split := HBoxContainer.new()
	split.size_flags_vertical = Control.SIZE_EXPAND_FILL
	split.add_theme_constant_override("separation", 10)
	root.add_child(split)

	var list_sc := ScrollContainer.new()
	list_sc.custom_minimum_size = Vector2(536, 0)
	list_sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	split.add_child(list_sc)

	_t1_list_vbox = VBoxContainer.new()
	_t1_list_vbox.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t1_list_vbox.add_theme_constant_override("separation", 6)
	list_sc.add_child(_t1_list_vbox)

	# --- Right Inspector ---
	var ins_panel := PanelContainer.new()
	ins_panel.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	ins_panel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	ins_panel.add_theme_stylebox_override("panel", _sb_slate)
	split.add_child(ins_panel)

	var ins_v := VBoxContainer.new()
	ins_v.add_theme_constant_override("separation", 8)
	ins_panel.add_child(ins_v)

	var ins_hdr := HBoxContainer.new()
	ins_hdr.add_theme_constant_override("separation", 8)
	ins_v.add_child(ins_hdr)

	_t1_ins_title = Label.new()
	_t1_ins_title.text = "CỔNG HẦM NGỤC"
	_t1_ins_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(_t1_ins_title, 15, Color("#ffe38a"), true, 2)
	ins_hdr.add_child(_t1_ins_title)

	_t1_ins_stage = Label.new()
	_t1_ins_stage.text = "M1"
	_style_lbl(_t1_ins_stage, 11, Color("#7ef2ff"), true, 2)
	ins_hdr.add_child(_t1_ins_stage)

	var boss_row := HBoxContainer.new()
	boss_row.add_theme_constant_override("separation", 12)
	ins_v.add_child(boss_row)

	var port_frame := PanelContainer.new()
	port_frame.custom_minimum_size = Vector2(138, 138)
	port_frame.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	port_frame.add_theme_stylebox_override("panel", _sb_slot_s)
	boss_row.add_child(port_frame)

	_t1_boss_portrait = TextureRect.new()
	_t1_boss_portrait.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_t1_boss_portrait.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_t1_boss_portrait.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	port_frame.add_child(_t1_boss_portrait)

	var boss_col := VBoxContainer.new()
	boss_col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	boss_col.add_theme_constant_override("separation", 4)
	boss_row.add_child(boss_col)

	_t1_boss_name = Label.new()
	_t1_boss_name.text = "Boss Hầm Ngục"
	_t1_boss_name.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t1_boss_name, 13, Color("#ff98a4"), true, 2)
	boss_col.add_child(_t1_boss_name)

	_t1_boss_stats = Label.new()
	_t1_boss_stats.text = "HP: ---"
	_t1_boss_stats.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t1_boss_stats, 11, Color("#dce8ff"), false, 2)
	boss_col.add_child(_t1_boss_stats)

	_t1_ins_desc = Label.new()
	_t1_ins_desc.text = ""
	_t1_ins_desc.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t1_ins_desc, 10, Color("#b9d2f2"), false, 2)
	boss_col.add_child(_t1_ins_desc)

	# Attunement & Milestones Box
	var att_box := PanelContainer.new()
	att_box.size_flags_vertical = Control.SIZE_EXPAND_FILL
	att_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	att_box.add_theme_stylebox_override("panel", _sb_input)
	ins_v.add_child(att_box)

	var att_v := VBoxContainer.new()
	att_v.add_theme_constant_override("separation", 6)
	att_box.add_child(att_v)

	_t1_att_lbl = Label.new()
	_t1_att_lbl.text = "TIẾN ĐỘ ĐỒNG ĐIỆU: 0%"
	_style_lbl(_t1_att_lbl, 11, Color("#7ef2ff"), true, 2)
	att_v.add_child(_t1_att_lbl)

	_t1_att_bar = _make_progress_bar(_sb_fill_purple, 100.0, 0.0)
	_t1_att_bar.custom_minimum_size = Vector2(0, 20)
	att_v.add_child(_t1_att_bar)

	_t1_m50_lbl = Label.new()
	_t1_m50_lbl.text = "○ Mốc 50%: Mở Khóa Trạm Dịch Chuyển (Waypoint)"
	_t1_m50_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t1_m50_lbl, 10, Color("#a9c4e8"), false, 2)
	att_v.add_child(_t1_m50_lbl)

	_t1_m100_lbl = Label.new()
	_t1_m100_lbl.text = "○ Mốc 100%: Khai Mở Tế Đàn Phong Ấn Boss"
	_t1_m100_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t1_m100_lbl, 10, Color("#a9c4e8"), false, 2)
	att_v.add_child(_t1_m100_lbl)

	var act_row := HBoxContainer.new()
	act_row.add_theme_constant_override("separation", 10)
	ins_v.add_child(act_row)

	_t1_wave_btn = Button.new()
	_t1_wave_btn.text = "⚔ CÀY ĐỢT QUÁI HẦM NGỤC (+35%)"
	_t1_wave_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t1_wave_btn.custom_minimum_size = Vector2(0, 42)
	_style_btn(_t1_wave_btn, 11, false)
	_t1_wave_btn.add_theme_color_override("font_color", Color("#98ffca"))
	_t1_wave_btn.pressed.connect(func() -> void:
		dungeon_wave_requested.emit(_selected_dungeon_id, _selected_diff_tier)
	)
	act_row.add_child(_t1_wave_btn)

	_t1_summon_btn = Button.new()
	_t1_summon_btn.text = "★ TRIỆU HỒI PHONG ẤN BOSS"
	_t1_summon_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t1_summon_btn.custom_minimum_size = Vector2(0, 42)
	_style_btn(_t1_summon_btn, 11, true)
	_t1_summon_btn.pressed.connect(func() -> void:
		var bid: String = _get_selected_dungeon_boss_id()
		if bid != "":
			dungeon_boss_summon_requested.emit(bid, false)
	)
	act_row.add_child(_t1_summon_btn)

	return root


func _refresh_tab_dungeons(player: Variant, bosses_slain: int) -> void:
	if _t1_list_vbox == null:
		return

	for fk in _t1_filter_btns.keys():
		var fk_s: String = String(fk)
		var fb: Button = _t1_filter_btns[fk_s]
		_style_btn(fb, 10, fk_s == _dungeon_filter)

	for gi in range(_t1_diff_btns.size()):
		_style_btn(_t1_diff_btns[gi], 10, gi == _selected_diff_tier)

	var is_hm: bool = _is_hardmode_unlocked(player, bosses_slain)
	if is_hm:
		_t1_hardmode_lbl.text = "🔓 HARDMODE ĐÃ MỞ"
		_t1_hardmode_lbl.add_theme_color_override("font_color", Color("#98ffca"))
	else:
		_t1_hardmode_lbl.text = "🔒 CHẾ ĐỘ THƯỜNG (Hạ S7)"
		_t1_hardmode_lbl.add_theme_color_override("font_color", Color("#ffae78"))

	var all_d: Array[Dictionary] = _get_all_dungeons()
	var filtered: Array[Dictionary] = []
	for d in all_d:
		var d_mode: int = _get_dungeon_mode(d)
		var is_tw: bool = bool(d.get("_is_tower", false))
		if _dungeon_filter == "all":
			filtered.append(d)
		elif _dungeon_filter == "m1" and d_mode == 1 and not is_tw:
			filtered.append(d)
		elif _dungeon_filter == "m2" and d_mode == 2 and not is_tw:
			filtered.append(d)
		elif _dungeon_filter == "m3" and (d_mode >= 3 or is_tw):
			filtered.append(d)

	var found_sel: bool = false
	for fd in filtered:
		if _dstr(fd, ["id", "dungeon_id"], "") == _selected_dungeon_id:
			found_sel = true
			break
	if not found_sel and filtered.size() > 0:
		_selected_dungeon_id = _dstr(filtered[0], ["id", "dungeon_id"], "")

	var att_map: Dictionary = _p_dict(player, ["dungeon_progress", "dungeon_attunement", "attunement", "attunements"])
	_clear_children(_t1_list_vbox)

	var sel_d: Dictionary = {}
	for d in filtered:
		var d_id: String = _dstr(d, ["id", "dungeon_id"], "")
		var d_name: String = _dstr(d, ["name", "title", "vn_name"], d_id)
		var b_id: String = _dstr(d, ["boss_id", "boss"], "")
		var b_info: Dictionary = CampaignRoster.get_boss(b_id)
		var b_short: String = String(b_info.get("short_name", b_id))
		var b_code: String = String(b_info.get("code", ""))
		var d_mode: int = _get_dungeon_mode(d)
		var is_tw: bool = bool(d.get("_is_tower", false))
		var is_sel: bool = (d_id == _selected_dungeon_id)
		if is_sel:
			sel_d = d

		var att_pct: float = _read_attunement_pct(att_map, d_id)
		var st_col: Color = _dcolor(d, ["color"], _stage_color(d_mode, is_tw))
		var st_tag: String = "VÔ TẬN" if is_tw else ("M" + str(d_mode))

		var row_btn := Button.new()
		row_btn.custom_minimum_size = Vector2(0, 62)
		row_btn.clip_contents = true
		_style_card_btn(row_btn, is_sel)
		var cap_did: String = d_id
		row_btn.pressed.connect(func() -> void:
			_selected_dungeon_id = cap_did
			_refresh_tab_dungeons(_last_player, _last_bosses_slain)
		)
		_t1_list_vbox.add_child(row_btn)

		var mg := MarginContainer.new()
		mg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
		mg.mouse_filter = Control.MOUSE_FILTER_IGNORE
		mg.add_theme_constant_override("margin_left", 8)
		mg.add_theme_constant_override("margin_right", 8)
		mg.add_theme_constant_override("margin_top", 6)
		mg.add_theme_constant_override("margin_bottom", 6)
		row_btn.add_child(mg)

		var hb := HBoxContainer.new()
		hb.mouse_filter = Control.MOUSE_FILTER_IGNORE
		hb.add_theme_constant_override("separation", 8)
		mg.add_child(hb)

		var badge_p := PanelContainer.new()
		badge_p.custom_minimum_size = Vector2(54, 34)
		badge_p.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		badge_p.mouse_filter = Control.MOUSE_FILTER_IGNORE
		badge_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		badge_p.add_theme_stylebox_override("panel", _sb_input)
		hb.add_child(badge_p)

		var b_lbl := Label.new()
		b_lbl.text = st_tag
		b_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		b_lbl.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
		b_lbl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(b_lbl, 10, st_col, true, 2)
		badge_p.add_child(b_lbl)

		var info_v := VBoxContainer.new()
		info_v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		info_v.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		info_v.mouse_filter = Control.MOUSE_FILTER_IGNORE
		info_v.add_theme_constant_override("separation", 2)
		hb.add_child(info_v)

		var dn_lbl := Label.new()
		dn_lbl.text = d_name
		dn_lbl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		dn_lbl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(dn_lbl, 11, Color("#ffe38a") if is_sel else Color("#eef3ff"), true, 2)
		info_v.add_child(dn_lbl)

		var bs_lbl := Label.new()
		bs_lbl.text = "Boss [" + b_code + "]: " + b_short
		bs_lbl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		bs_lbl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(bs_lbl, 10, Color("#a9c4e8"), false, 2)
		info_v.add_child(bs_lbl)

		var prog_v := VBoxContainer.new()
		prog_v.custom_minimum_size = Vector2(142, 0)
		prog_v.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		prog_v.mouse_filter = Control.MOUSE_FILTER_IGNORE
		prog_v.add_theme_constant_override("separation", 3)
		hb.add_child(prog_v)

		var p_txt := Label.new()
		p_txt.text = ("✓ 100% PHONG ẤN" if att_pct >= 100.0 else ("◆ " if att_pct >= 50.0 else "") + str(int(round(att_pct))) + "% Đồng Điệu")
		p_txt.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
		p_txt.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(p_txt, 10, Color("#98ffca") if att_pct >= 100.0 else (Color("#7ef2ff") if att_pct >= 50.0 else Color("#d4e4ff")), true, 2)
		prog_v.add_child(p_txt)

		var pbar := _make_progress_bar(_sb_fill_green if att_pct >= 100.0 else _sb_fill_purple, 100.0, att_pct)
		pbar.custom_minimum_size = Vector2(140, 12)
		pbar.mouse_filter = Control.MOUSE_FILTER_IGNORE
		prog_v.add_child(pbar)

	# --- Populate Inspector ---
	if sel_d.is_empty():
		return
	var sel_id: String = _dstr(sel_d, ["id", "dungeon_id"], "")
	var sel_name: String = _dstr(sel_d, ["name", "title", "vn_name"], sel_id)
	var sel_boss_id: String = _dstr(sel_d, ["boss_id", "boss"], "")
	var sel_mode: int = _get_dungeon_mode(sel_d)
	var sel_tw: bool = bool(sel_d.get("_is_tower", false))
	var sel_att: float = _read_attunement_pct(att_map, sel_id)
	var binfo: Dictionary = CampaignRoster.get_boss(sel_boss_id)

	_t1_ins_title.text = sel_name
	_t1_ins_stage.text = "THÁP VÔ TẬN TẦNG 100" if sel_tw else (_dstr(sel_d, ["mode_tag"], "GIAI ĐOẠN " + str(sel_mode)) + " · " + _dstr(sel_d, ["level_range"], ""))
	_t1_ins_stage.add_theme_color_override("font_color", _stage_color(sel_mode, sel_tw))

	_t1_boss_portrait.texture = _get_boss_portrait(sel_boss_id)
	var diff_mults: Array[float] = [1.0, 1.5, 2.2]
	var dm: float = diff_mults[clampi(_selected_diff_tier, 0, 2)]
	var base_bhp: int = int(binfo.get("max_hp", 1000))
	var scaled_bhp: int = int(round(float(base_bhp) * dm))
	var bcode: String = String(binfo.get("code", ""))
	var bname: String = String(binfo.get("name", sel_boss_id))
	_t1_boss_name.text = "[" + bcode + "] " + bname
	_t1_boss_stats.text = (
		"Máu Boss (×" + String.num(dm, 1) + "): " + _fmt_num(scaled_bhp) + " HP"
		+ " · Chạm: " + str(int(binfo.get("touch_damage", 20))) + " DMG"
		+ "\nChế độ: " + String(binfo.get("mode_tag", ""))
	)
	var desc_s: String = _dstr(sel_d, ["desc", "description", "lore", "notes", "reward_hint"], "")
	if desc_s == "":
		var atmo: Dictionary = binfo.get("atmosphere", {})
		desc_s = "Lãnh địa: " + String(atmo.get("domain_label", sel_name))
	_t1_ins_desc.text = desc_s

	_t1_att_bar.value = sel_att
	if sel_tw:
		var t_floor: int = clampi(_p_int(player, ["endless_tower_floor", "tower_floor"], 1), 1, 100)
		_t1_att_lbl.text = "ĐỒNG ĐIỆU THÁP VÔ TẬN: " + str(int(round(sel_att))) + "%  ·  Tầng hiện tại: " + str(t_floor) + " / 100"
	else:
		_t1_att_lbl.text = "ĐỒNG ĐIỆU HẦM NGỤC: " + str(int(round(sel_att))) + "% / 100%"

	var wp_rew_id: String = _dstr(sel_d, ["waypoint_reward_id", "reward_id"], "")
	var wp_rew_name: String = ""
	if wp_rew_id != "" and GameData.ITEMS.has(wp_rew_id):
		wp_rew_name = String(GameData.ITEMS[wp_rew_id].get("name", wp_rew_id))
	var wp_note: String = "Mở Trạm Dịch Chuyển (Waypoint)" + (" · Rương thưởng: " + wp_rew_name if wp_rew_name != "" else "")
	if sel_att >= 50.0:
		_t1_m50_lbl.text = "✓ Mốc 50% ĐÃ ĐẠT: " + wp_note
		_t1_m50_lbl.add_theme_color_override("font_color", Color("#98ffca"))
	else:
		_t1_m50_lbl.text = "○ Mốc 50%: " + wp_note
		_t1_m50_lbl.add_theme_color_override("font_color", Color("#a9c4e8"))

	if sel_att >= 100.0:
		_t1_m100_lbl.text = "★ Mốc 100% ĐÃ KHAI MỞ: Tế Đàn Phong Ấn Boss đang sáng rực — Sẵn sàng triệu hồi!"
		_t1_m100_lbl.add_theme_color_override("font_color", Color("#ffe38a"))
	else:
		_t1_m100_lbl.text = "○ Mốc 100%: Đạt 100% Đồng Điệu để mở khóa Tế Đàn Phong Ấn Boss (Cày +35%/đợt)."
		_t1_m100_lbl.add_theme_color_override("font_color", Color("#a9c4e8"))


# ==============================================================================
# TAB 2: 6 NPC THÁNH ĐỊA (SHOP · RÈN · GIẢ KIM · PHÚC LÀNH · CỔNG)
# ==============================================================================

func _build_tab_npcs() -> Control:
	var root := VBoxContainer.new()
	root.add_theme_constant_override("separation", 8)

	# --- Top Sub-Tab Strip for 6 NPCs ---
	var npc_strip := HBoxContainer.new()
	npc_strip.add_theme_constant_override("separation", 6)
	root.add_child(npc_strip)

	var npc_order: Array[String] = [
		"npc_elder_lumina",
		"npc_bobo_merchant",
		"npc_torin_blacksmith",
		"npc_mira_alchemist",
		"npc_lyra_huntress",
		"npc_chronos_gatekeeper",
	]
	_t2_npc_btns.clear()
	for nid in npc_order:
		var ninfo: Dictionary = CampaignRoster.get_npc(nid)
		var nb := Button.new()
		nb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		nb.custom_minimum_size = Vector2(0, 38)
		_style_card_btn(nb, nid == _selected_npc_id)

		var hb := HBoxContainer.new()
		hb.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
		hb.alignment = BoxContainer.ALIGNMENT_CENTER
		hb.mouse_filter = Control.MOUSE_FILTER_IGNORE
		hb.add_theme_constant_override("separation", 5)
		nb.add_child(hb)

		var ico := TextureRect.new()
		ico.custom_minimum_size = Vector2(26, 26)
		ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		ico.mouse_filter = Control.MOUSE_FILTER_IGNORE
		ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		ico.texture = _get_npc_portrait(nid)
		hb.add_child(ico)

		var lbl := Label.new()
		lbl.text = String(ninfo.get("short_name", nid))
		lbl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		lbl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(lbl, 10, Color("#eef3ff"), true, 2)
		hb.add_child(lbl)

		var cap_nid: String = nid
		nb.pressed.connect(func() -> void:
			_selected_npc_id = cap_nid
			_refresh_tab_npcs(_last_player, _last_bosses_slain)
		)
		npc_strip.add_child(nb)
		_t2_npc_btns[nid] = nb

	var gold_chip := PanelContainer.new()
	gold_chip.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	gold_chip.add_theme_stylebox_override("panel", _sb_input)
	npc_strip.add_child(gold_chip)

	var ghb := HBoxContainer.new()
	ghb.add_theme_constant_override("separation", 5)
	gold_chip.add_child(ghb)

	var g_ico := TextureRect.new()
	g_ico.custom_minimum_size = Vector2(18, 18)
	g_ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	g_ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	g_ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var ct: Texture2D = _get_coin_texture()
	if ct != null:
		g_ico.texture = ct
	ghb.add_child(g_ico)

	_t2_gold_lbl = Label.new()
	_t2_gold_lbl.text = "0 Vàng"
	_style_lbl(_t2_gold_lbl, 11, Color("#ffd858"), true, 2)
	ghb.add_child(_t2_gold_lbl)

	# --- NPC Greeting Header ---
	var greet_box := PanelContainer.new()
	greet_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	greet_box.add_theme_stylebox_override("panel", _sb_input)
	root.add_child(greet_box)

	var gr_hb := HBoxContainer.new()
	gr_hb.add_theme_constant_override("separation", 10)
	greet_box.add_child(gr_hb)

	var p_frame := PanelContainer.new()
	p_frame.custom_minimum_size = Vector2(52, 52)
	p_frame.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	p_frame.add_theme_stylebox_override("panel", _sb_slot_s)
	gr_hb.add_child(p_frame)

	_t2_npc_portrait = TextureRect.new()
	_t2_npc_portrait.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_t2_npc_portrait.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_t2_npc_portrait.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	p_frame.add_child(_t2_npc_portrait)

	var gr_col := VBoxContainer.new()
	gr_col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	gr_col.add_theme_constant_override("separation", 2)
	gr_hb.add_child(gr_col)

	var gr_top := HBoxContainer.new()
	gr_top.add_theme_constant_override("separation", 8)
	gr_col.add_child(gr_top)

	_t2_npc_name = Label.new()
	_t2_npc_name.text = "Hiền Giả Lumina"
	_style_lbl(_t2_npc_name, 13, Color("#ffe38a"), true, 2)
	gr_top.add_child(_t2_npc_name)

	_t2_npc_role = Label.new()
	_t2_npc_role.text = "Cốt Truyện · Giải Mã Ấn"
	_style_lbl(_t2_npc_role, 10, Color("#7ef2ff"), true, 2)
	gr_top.add_child(_t2_npc_role)

	_t2_npc_greet = Label.new()
	_t2_npc_greet.text = ""
	_t2_npc_greet.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t2_npc_greet, 10, Color("#dce8ff"), false, 2)
	gr_col.add_child(_t2_npc_greet)

	# --- Active NPC Workspace ---
	_t2_workspace = Control.new()
	_t2_workspace.size_flags_vertical = Control.SIZE_EXPAND_FILL
	root.add_child(_t2_workspace)

	return root


func _refresh_tab_npcs(player: Variant, bosses_slain: int) -> void:
	if _t2_workspace == null:
		return
	var gold_v: int = _p_int(player, ["gold_coins", "gold", "coins"], 0)
	if _t2_gold_lbl != null:
		_t2_gold_lbl.text = _fmt_num(gold_v) + " Vàng"

	for nid in _t2_npc_btns.keys():
		var nid_s: String = String(nid)
		var btn: Button = _t2_npc_btns[nid_s]
		_style_card_btn(btn, nid_s == _selected_npc_id)

	var ninfo: Dictionary = CampaignRoster.get_npc(_selected_npc_id)
	_t2_npc_portrait.texture = _get_npc_portrait(_selected_npc_id)
	_t2_npc_name.text = String(ninfo.get("name", _selected_npc_id))
	_t2_npc_role.text = String(ninfo.get("role", "Cư Dân Thánh Địa"))
	_t2_npc_name.add_theme_color_override("font_color", ninfo.get("aura_color", Color("#ffe38a")) as Color)
	var greets: Array = ninfo.get("greetings", ["Chào mừng tới Thánh Địa!"])
	_t2_npc_greet.text = "“" + String(greets[0]) + "”" if greets.size() > 0 else ""

	_clear_children(_t2_workspace)

	match _selected_npc_id:
		"npc_elder_lumina":
			_build_npc_lumina_view(player, bosses_slain, gold_v)
		"npc_bobo_merchant":
			_build_npc_bobo_view(gold_v)
		"npc_torin_blacksmith":
			_build_npc_torin_view(player, gold_v)
		"npc_mira_alchemist":
			_build_npc_mira_view(player, gold_v)
		_:
			_build_npc_lyra_chronos_view(player)


func _build_npc_lumina_view(player: Variant, bosses_slain: int, gold_v: int) -> void:
	var hb := HBoxContainer.new()
	hb.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	hb.add_theme_constant_override("separation", 10)
	_t2_workspace.add_child(hb)

	# Left: Blessing + Story Chapters
	var left_p := PanelContainer.new()
	left_p.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	left_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	left_p.add_theme_stylebox_override("panel", _sb_slate)
	hb.add_child(left_p)

	var lv := VBoxContainer.new()
	lv.add_theme_constant_override("separation", 8)
	left_p.add_child(lv)

	var bless_lbl := Label.new()
	bless_lbl.text = "✦ PHÚC LÀNH TINH QUANG & BIÊN NIÊN SỬ CHIẾN DỊCH"
	_style_lbl(bless_lbl, 12, Color("#7ef2ff"), true, 2)
	lv.add_child(bless_lbl)

	var bless_btn := Button.new()
	bless_btn.text = "✨ BAN PHÚC LÀNH TINH QUANG (HỒI ĐẦY 100% HP & MP)"
	bless_btn.custom_minimum_size = Vector2(0, 42)
	_style_btn(bless_btn, 11, true)
	bless_btn.add_theme_color_override("font_color", Color("#98ffca"))
	bless_btn.pressed.connect(func() -> void: npc_lumina_bless_requested.emit())
	lv.add_child(bless_btn)

	var chap_title := Label.new()
	chap_title.text = "TIẾN TRÌNH CỐT TRUYỆN 4 CHƯƠNG:"
	_style_lbl(chap_title, 11, Color("#ffe38a"), true, 2)
	lv.add_child(chap_title)

	var kills_map: Dictionary = _p_dict(player, ["boss_kills", "bestiary_kills"])
	var is_hm: bool = _is_hardmode_unlocked(player, bosses_slain)
	var s3_done: bool = int(kills_map.get("boss_s3_warden_graveknight", 0)) > 0 or bosses_slain >= 3
	var s7_done: bool = is_hm or int(kills_map.get("boss_s7_magma_bastion_vulcan", 0)) > 0 or bosses_slain >= 7
	var s12_done: bool = int(kills_map.get("boss_s12_aetherion_eternal_architect", 0)) > 0 or bosses_slain >= 12
	var e7_done: bool = int(kills_map.get("boss_e7_omega_chronos_prime", 0)) > 0

	var chapters: Array = [
		["CHƯƠNG 1: GĐ1 KHỞI NGUYÊN (S1–S3)", "Cứu Torin ở Cổng 2 · Hạ Gelora, Orbis & Ossian", s3_done],
		["CHƯƠNG 2: GĐ2 PRE-HARDMODE (S4–S7)", "Cứu Mira · Hạ Malakor & Phá Phong Ấn Vulcanus", s7_done],
		["CHƯƠNG 3: GĐ3 HARD MODE (S8–S12)", "Thu Quả Thần Mộc · Hạ Đấng Kiến Tạo Aetherion", s12_done],
		["CHƯƠNG 4: HẬU PHÁ ĐẢO (100% COMPLETION)", "Chinh Phục Tháp Vô Tận Tầng 100 & Omega-Zero", e7_done],
	]
	for ch in chapters:
		var cp := PanelContainer.new()
		cp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		cp.add_theme_stylebox_override("panel", _sb_input)
		lv.add_child(cp)

		var cv := VBoxContainer.new()
		cv.add_theme_constant_override("separation", 2)
		cp.add_child(cv)

		var done: bool = bool(ch[2])
		var t_l := Label.new()
		t_l.text = ("✓ " if done else "▶ ") + String(ch[0])
		_style_lbl(t_l, 11, Color("#98ffca") if done else Color("#ffe38a"), true, 2)
		cv.add_child(t_l)

		var d_l := Label.new()
		d_l.text = String(ch[1])
		d_l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		_style_lbl(d_l, 10, Color("#b9d2f2"), false, 2)
		cv.add_child(d_l)

	# Right: Accessory Slot Unlocker
	var right_p := PanelContainer.new()
	right_p.custom_minimum_size = Vector2(460, 0)
	right_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	right_p.add_theme_stylebox_override("panel", _sb_slate)
	hb.add_child(right_p)

	var rv := VBoxContainer.new()
	rv.add_theme_constant_override("separation", 8)
	right_p.add_child(rv)

	var acc_slots: int = clampi(_p_int(player, ["unlocked_acc_slots", "acc_slots"], 3), 3, 6)
	var acc_hdr := Label.new()
	acc_hdr.text = "MỞ KHÓA Ô PHỤ KIỆN (" + str(acc_slots) + " / 6 Ô)"
	_style_lbl(acc_hdr, 12, Color("#ffe38a"), true, 2)
	rv.add_child(acc_hdr)

	var acc_desc := Label.new()
	acc_desc.text = "Hiền Giả Lumina giải mã Ấn Tinh Giới để mở rộng từ 3 lên tối đa 6 Ô Phụ Kiện giúp đeo cùng lúc Giày Hermes, Bình Mây, Khiên Húc, Hoa Mana & Ấn Chiến Binh!"
	acc_desc.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(acc_desc, 10, Color("#dce8ff"), false, 2)
	rv.add_child(acc_desc)

	var eq: Dictionary = _p_dict(player, ["equipment"])
	var slot_grid := GridContainer.new()
	slot_grid.columns = 3
	slot_grid.add_theme_constant_override("h_separation", 8)
	slot_grid.add_theme_constant_override("v_separation", 8)
	rv.add_child(slot_grid)

	for si in range(6):
		var unlocked: bool = (si < acc_slots)
		var sk: String = "acc_" + str(si)
		var eq_id: String = String(eq.get(sk, ""))
		var sp := PanelContainer.new()
		sp.custom_minimum_size = Vector2(134, 72)
		sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		sp.add_theme_stylebox_override("panel", _sb_slot_s if unlocked else _sb_input)
		slot_grid.add_child(sp)

		var sv := VBoxContainer.new()
		sv.alignment = BoxContainer.ALIGNMENT_CENTER
		sv.add_theme_constant_override("separation", 3)
		sp.add_child(sv)

		var sl := Label.new()
		sl.text = ("Ô #" + str(si + 1) + (" · ĐÃ MỞ" if unlocked else " · KHÓA"))
		sl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		_style_lbl(sl, 10, Color("#98ffca") if unlocked else Color("#8a94ad"), true, 2)
		sv.add_child(sl)

		var ico := TextureRect.new()
		ico.custom_minimum_size = Vector2(30, 30)
		ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var t_acc: Texture2D = _get_item_texture(eq_id) if eq_id != "" else _safe_load_png("res://assets/ui/ui_eq_acc.png")
		if t_acc != null:
			ico.texture = t_acc
		ico.modulate = Color.WHITE if unlocked else Color(0.5, 0.55, 0.65, 0.55)
		sv.add_child(ico)

	var next_cost: int = (acc_slots - 2) * 350
	var unl_btn := Button.new()
	if acc_slots >= 6:
		unl_btn.text = "✓ ĐÃ MỞ TỐI ĐA 6/6 Ô PHỤ KIỆN"
		unl_btn.disabled = true
		_style_btn(unl_btn, 11, false)
	else:
		unl_btn.text = "🔓 MỞ KHÓA Ô PHỤ KIỆN #" + str(acc_slots + 1) + " (" + _fmt_num(next_cost) + " Vàng)"
		unl_btn.disabled = (gold_v < next_cost)
		_style_btn(unl_btn, 11, gold_v >= next_cost)
	unl_btn.custom_minimum_size = Vector2(0, 42)
	unl_btn.pressed.connect(func() -> void: npc_unlock_acc_slot_requested.emit())
	rv.add_child(unl_btn)


func _build_npc_bobo_view(gold_v: int) -> void:
	var root := VBoxContainer.new()
	root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	root.add_theme_constant_override("separation", 8)
	_t2_workspace.add_child(root)

	var top_hb := HBoxContainer.new()
	top_hb.add_theme_constant_override("separation", 10)
	root.add_child(top_hb)

	var info_l := Label.new()
	info_l.text = "CỬA HÀNG TIẾP TẾ & BÌNH THUỐC BOBO (Nhấn MUA để chuyển ngay vào Túi / Hotbar):"
	info_l.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_style_lbl(info_l, 11, Color("#ffc65c"), true, 2)
	top_hb.add_child(info_l)

	var sell_btn := Button.new()
	sell_btn.text = "💰 BÁN NHANH NGUYÊN LIỆU THỪA"
	sell_btn.custom_minimum_size = Vector2(260, 34)
	_style_btn(sell_btn, 11, true)
	sell_btn.add_theme_color_override("font_color", Color("#ffe38a"))
	sell_btn.pressed.connect(func() -> void: npc_quick_sell_requested.emit())
	top_hb.add_child(sell_btn)

	var sc := ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	root.add_child(sc)

	var grid := GridContainer.new()
	grid.columns = 3
	grid.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_theme_constant_override("h_separation", 8)
	grid.add_theme_constant_override("v_separation", 8)
	sc.add_child(grid)

	var shop_items: Array[Dictionary] = _get_bobo_shop_items()
	for entry in shop_items:
		var item_id: String = _dstr(entry, ["id", "item_id"], "")
		if item_id == "":
			continue
		var cnt: int = maxi(1, _dint(entry, ["count", "qty", "amount"], 1))
		var price: int = maxi(1, _dint(entry, ["price", "cost", "gold"], 50))
		var g_info: Dictionary = GameData.ITEMS.get(item_id, {})
		var item_name: String = _dstr(entry, ["name", "title"], String(g_info.get("name", item_id)))
		var item_desc: String = _dstr(entry, ["desc", "description"], String(g_info.get("desc", "")))
		var can_buy: bool = (gold_v >= price)

		var card := PanelContainer.new()
		card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		card.custom_minimum_size = Vector2(360, 102)
		card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		card.add_theme_stylebox_override("panel", _sb_slate)
		grid.add_child(card)

		var hb := HBoxContainer.new()
		hb.add_theme_constant_override("separation", 8)
		card.add_child(hb)

		var slot := PanelContainer.new()
		slot.custom_minimum_size = Vector2(50, 50)
		slot.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		slot.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		slot.add_theme_stylebox_override("panel", _sb_slot_n)
		hb.add_child(slot)

		var ico := TextureRect.new()
		ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var itex: Texture2D = _get_item_texture(item_id, _dstr(entry, ["icon"], ""))
		if itex != null:
			ico.texture = itex
		slot.add_child(ico)

		var mid_v := VBoxContainer.new()
		mid_v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		mid_v.add_theme_constant_override("separation", 2)
		hb.add_child(mid_v)

		var nl := Label.new()
		var cat_s: String = _dstr(entry, ["category"], "")
		nl.text = item_name + (" ×" + str(cnt) if cnt > 1 else "")
		nl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		_style_lbl(nl, 11, Color("#ffe38a"), true, 2)
		mid_v.add_child(nl)

		var dl := Label.new()
		dl.text = (("[" + cat_s + "] ") if cat_s != "" else "") + item_desc
		dl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		dl.clip_text = true
		dl.size_flags_vertical = Control.SIZE_EXPAND_FILL
		_style_lbl(dl, 10, Color("#b9d2f2"), false, 2)
		mid_v.add_child(dl)

		var right_v := VBoxContainer.new()
		right_v.custom_minimum_size = Vector2(86, 0)
		right_v.alignment = BoxContainer.ALIGNMENT_CENTER
		right_v.add_theme_constant_override("separation", 4)
		hb.add_child(right_v)

		var pl := Label.new()
		pl.text = _fmt_num(price) + " Vàng"
		pl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		_style_lbl(pl, 10, Color("#ffd858") if can_buy else Color("#ff8a96"), true, 2)
		right_v.add_child(pl)

		var buy_b := Button.new()
		buy_b.text = "MUA"
		buy_b.custom_minimum_size = Vector2(80, 30)
		buy_b.disabled = not can_buy
		_style_btn(buy_b, 10, can_buy)
		var cap_id: String = item_id
		var cap_cnt: int = cnt
		var cap_price: int = price
		buy_b.pressed.connect(func() -> void: npc_shop_buy_requested.emit(cap_id, cap_cnt, cap_price))
		right_v.add_child(buy_b)


func _build_npc_torin_view(player: Variant, gold_v: int) -> void:
	var root := VBoxContainer.new()
	root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	root.add_theme_constant_override("separation", 10)
	_t2_workspace.add_child(root)

	var sel_slot_idx: int = _p_int(player, ["selected_slot"], 0)
	var held_slot: Dictionary = _get_held_slot_dict(player)
	var held_id: String = String(held_slot.get("id", ""))
	var g_info: Dictionary = GameData.ITEMS.get(held_id, {})
	var held_name: String = String(g_info.get("name", "Ô Trống" if held_id == "" else held_id))
	var enh_map: Dictionary = _p_dict(player, ["weapon_enhance", "enhance_levels", "enhancements"])
	var pfx_map: Dictionary = _p_dict(player, ["weapon_prefix", "item_prefixes", "weapon_prefixes", "prefixes"])
	var enh_lv: int = int(held_slot.get("enhance", enh_map.get(held_id, enh_map.get(str(sel_slot_idx), 0))))
	var pfx_id: String = String(held_slot.get("prefix", pfx_map.get(held_id, pfx_map.get(str(sel_slot_idx), ""))))
	var pity_cur: int = clampi(_p_int(player, ["reforge_pity", "torin_pity"], 0), 0, 9)

	# 1. Held Weapon Inspector
	var insp := PanelContainer.new()
	insp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	insp.add_theme_stylebox_override("panel", _sb_slate)
	root.add_child(insp)

	var ihb := HBoxContainer.new()
	ihb.add_theme_constant_override("separation", 12)
	insp.add_child(ihb)

	var slot_p := PanelContainer.new()
	slot_p.custom_minimum_size = Vector2(72, 72)
	slot_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	slot_p.add_theme_stylebox_override("panel", _sb_slot_s)
	ihb.add_child(slot_p)

	var ico := TextureRect.new()
	ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var itex: Texture2D = _get_item_texture(held_id)
	if itex != null:
		ico.texture = itex
	slot_p.add_child(ico)

	var iv := VBoxContainer.new()
	iv.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	iv.add_theme_constant_override("separation", 3)
	ihb.add_child(iv)

	var pfx_info: Dictionary = ClassReg.get_prefix_info(pfx_id) if pfx_id != "" else {}
	var pfx_name: String = _dstr(pfx_info, ["name", "title", "label"], "Phổ Thông (Chưa Tẩy)")
	var pfx_col: Color = _dcolor(pfx_info, ["color", "col"], Color("#a9c4e8"))
	var enh_tag: String = (" +" + str(enh_lv)) if enh_lv > 0 else " (+0)"

	var title_l := Label.new()
	title_l.text = "VŨ KHÍ / CÔNG CỤ ĐANG CẦM (Ô #" + str(sel_slot_idx + 1) + "): " + held_name + enh_tag
	_style_lbl(title_l, 13, Color("#ffe38a"), true, 2)
	iv.add_child(title_l)

	var pfx_l := Label.new()
	pfx_l.text = "Phẩm chất Phụ Trội: [" + pfx_name + "]"
	_style_lbl(pfx_l, 11, pfx_col, true, 2)
	iv.add_child(pfx_l)

	var base_dmg: int = int(g_info.get("damage", 0))
	var pfx_dmg_m: float = float(pfx_info.get("dmg_mult", 1.0))
	var pfx_dmg_b: float = maxf(0.0, pfx_dmg_m - 1.0) + float(pfx_info.get("dmg_bonus", 0.0))
	var pfx_crit_b: float = float(pfx_info.get("crit_add", pfx_info.get("crit_bonus", 0.0)))
	var pfx_haste_b: float = float(pfx_info.get("haste_add", 0.0))
	var stat_txt: String = "Sát thương gốc: " + str(base_dmg) + " · Cường hóa +" + str(enh_lv) + " (+" + str(enh_lv * 8) + "% DMG)"
	if pfx_dmg_b > 0.0 or pfx_crit_b > 0.0 or pfx_haste_b > 0.0:
		stat_txt += " · Phụ trội +" + str(int(round(pfx_dmg_b * 100.0))) + "% DMG, +" + str(int(round(pfx_crit_b * 100.0))) + "% Crit, +" + str(int(round(pfx_haste_b * 100.0))) + "% Tốc"
	var stat_l := Label.new()
	stat_l.text = stat_txt
	_style_lbl(stat_l, 10, Color("#dce8ff"), false, 2)
	iv.add_child(stat_l)

	# 2. Pity 9 Bar
	var pity_p := PanelContainer.new()
	pity_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	pity_p.add_theme_stylebox_override("panel", _sb_input)
	root.add_child(pity_p)

	var pv := VBoxContainer.new()
	pv.add_theme_constant_override("separation", 4)
	pity_p.add_child(pv)

	var pt_lbl := Label.new()
	var pity_msg: String = "BẢO HIỂM TẨY PHỤ TRỘI THẦN THOẠI (PITY 9): " + str(pity_cur) + " / 9"
	if pity_cur >= 8:
		pity_msg += "  — ★ LẦN TẨY TIẾP THEO CHẮC CHẮN RA PHỤ TRỘI THẦN THOẠI!"
	pt_lbl.text = pity_msg
	_style_lbl(pt_lbl, 11, Color("#ff88dc") if pity_cur >= 8 else Color("#7ef2ff"), true, 2)
	pv.add_child(pt_lbl)

	var pbar := _make_progress_bar(_sb_fill_gold if pity_cur >= 8 else _sb_fill_purple, 9.0, float(pity_cur))
	pbar.custom_minimum_size = Vector2(0, 18)
	pv.add_child(pbar)

	# 3. Two Action Cards
	var act_hb := HBoxContainer.new()
	act_hb.size_flags_vertical = Control.SIZE_EXPAND_FILL
	act_hb.add_theme_constant_override("separation", 12)
	root.add_child(act_hb)

	var enh_card := PanelContainer.new()
	enh_card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	enh_card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	enh_card.add_theme_stylebox_override("panel", _sb_slate)
	act_hb.add_child(enh_card)

	var ev := VBoxContainer.new()
	ev.add_theme_constant_override("separation", 6)
	enh_card.add_child(ev)

	var e_t := Label.new()
	e_t.text = "⚒ CƯỜNG HÓA LÒ RÈN (+0 → +10)"
	_style_lbl(e_t, 12, Color("#ff9c48"), true, 2)
	ev.add_child(e_t)

	var e_d := Label.new()
	var enh_cost: int = 100 + enh_lv * 75
	e_d.text = (
		"Mỗi bậc cường hóa tăng vĩnh viễn +8% Sát thương cơ bản cho vũ khí đang cầm trên Hotbar.\nCấp hiện tại: +"
		+ str(enh_lv) + " / +10 · Vàng hiện có: " + _fmt_num(gold_v) + " (Phí dự kiến ~" + str(enh_cost) + "G)"
	)
	e_d.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	e_d.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_style_lbl(e_d, 10, Color("#dce8ff"), false, 2)
	ev.add_child(e_d)

	var enh_btn := Button.new()
	enh_btn.text = "✓ ĐÃ ĐẠT CẤP TỐI ĐA +10" if enh_lv >= 10 else ("⚒ CƯỜNG HÓA +1 (LÊN +" + str(enh_lv + 1) + ")")
	enh_btn.custom_minimum_size = Vector2(0, 42)
	enh_btn.disabled = (enh_lv >= 10 or held_id == "")
	_style_btn(enh_btn, 11, enh_lv < 10 and held_id != "")
	enh_btn.pressed.connect(func() -> void: npc_enhance_requested.emit())
	ev.add_child(enh_btn)

	var ref_card := PanelContainer.new()
	ref_card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	ref_card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	ref_card.add_theme_stylebox_override("panel", _sb_slate)
	act_hb.add_child(ref_card)

	var rv := VBoxContainer.new()
	rv.add_theme_constant_override("separation", 6)
	ref_card.add_child(rv)

	var r_t := Label.new()
	r_t.text = "✨ TẨY PHỤ TRỘI ĐẶC BIỆT (MYTHIC PITY 9)"
	_style_lbl(r_t, 12, Color("#d8a6ff"), true, 2)
	rv.add_child(r_t)

	var r_d := Label.new()
	r_d.text = "Rèn lại phụ trội cho vũ khí (Sắc Bén, Cuồng Nộ, Thần Tốc, Thần Thoại...). Hệ thống tích lũy Pity 9 lần đảm bảo không bao giờ xui!"
	r_d.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	r_d.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_style_lbl(r_d, 10, Color("#dce8ff"), false, 2)
	rv.add_child(r_d)

	var ref_btn := Button.new()
	ref_btn.text = "✨ TẨY PHỤ TRỘI (PITY " + str(pity_cur) + "/9)"
	ref_btn.custom_minimum_size = Vector2(0, 42)
	ref_btn.disabled = (held_id == "")
	_style_btn(ref_btn, 11, held_id != "")
	ref_btn.pressed.connect(func() -> void: npc_reforge_requested.emit())
	rv.add_child(ref_btn)


func _build_npc_mira_view(player: Variant, gold_v: int) -> void:
	var root := VBoxContainer.new()
	root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	root.add_theme_constant_override("separation", 8)
	_t2_workspace.add_child(root)

	# --- Top Row: Elixirs + Seraphina Daytime Toggle ---
	var top_hb := HBoxContainer.new()
	top_hb.add_theme_constant_override("separation", 8)
	root.add_child(top_hb)

	var fury_id: String = _resolve_elixir_id("fury", "elixir_fury")
	var iron_id: String = _resolve_elixir_id("ironskin", "elixir_ironskin")
	var elix_timers: Dictionary = _p_dict(player, ["active_elixirs", "elixir_timers", "buff_timers"])
	var fury_t: float = float(elix_timers.get("fury", elix_timers.get(fury_id, 0.0)))
	var iron_t: float = float(elix_timers.get("ironskin", elix_timers.get(iron_id, 0.0)))

	var elixirs: Array = [
		[fury_id, "Thuốc Cuồng Nộ", "+15% DMG · +10% Crit (90s)", 120, fury_t, Color("#ff8a64")],
		[iron_id, "Thuốc Da Sắt", "+8 DEF Giáp Vững Chãi (120s)", 120, iron_t, Color("#7ef2ff")],
	]
	for el in elixirs:
		var eid: String = String(el[0])
		var ename: String = String(el[1])
		var edesc: String = String(el[2])
		var eprice: int = int(el[3])
		var etime: float = float(el[4])
		var ecol: Color = el[5] as Color

		var ep := PanelContainer.new()
		ep.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		ep.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		ep.add_theme_stylebox_override("panel", _sb_slate)
		top_hb.add_child(ep)

		var ehb := HBoxContainer.new()
		ehb.add_theme_constant_override("separation", 8)
		ep.add_child(ehb)

		var e_slot := PanelContainer.new()
		e_slot.custom_minimum_size = Vector2(42, 42)
		e_slot.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		e_slot.add_theme_stylebox_override("panel", _sb_slot_n)
		ehb.add_child(e_slot)

		var e_ico := TextureRect.new()
		e_ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		e_ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		e_ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var etex: Texture2D = _get_item_texture(eid)
		if etex == null:
			etex = _safe_load_png("res://assets/items/item_potion_heal.png")
		if etex != null:
			e_ico.texture = etex
		e_slot.add_child(e_ico)

		var ev := VBoxContainer.new()
		ev.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		ev.add_theme_constant_override("separation", 2)
		ehb.add_child(ev)

		var et_l := Label.new()
		et_l.text = ename + (" (" + str(int(ceil(etime))) + "s)" if etime > 0.0 else "")
		_style_lbl(et_l, 11, ecol, true, 2)
		ev.add_child(et_l)

		var ed_l := Label.new()
		ed_l.text = edesc
		_style_lbl(ed_l, 10, Color("#dce8ff"), false, 2)
		ev.add_child(ed_l)

		var eb := Button.new()
		eb.text = "PHA (" + str(eprice) + "G)"
		eb.custom_minimum_size = Vector2(92, 34)
		eb.disabled = (gold_v < eprice)
		_style_btn(eb, 10, gold_v >= eprice)
		var cap_eid: String = eid
		var cap_ep: int = eprice
		eb.pressed.connect(func() -> void: npc_elixir_brew_requested.emit(cap_eid, cap_ep))
		ehb.add_child(eb)

	# Dedicated E5 Daytime 1-Hit Toggle
	var day_btn := Button.new()
	day_btn.custom_minimum_size = Vector2(276, 56)
	day_btn.text = (
		"☀ BAN NGÀY 1-HIT (E5 SERAPHINA): BẬT"
		if _e5_daytime_enraged
		else "☀ CHẾ ĐỘ BAN NGÀY 1-HIT (E5 SERAPHINA)"
	)
	_style_btn(day_btn, 10, _e5_daytime_enraged)
	day_btn.add_theme_color_override("font_color", Color("#ffe38a") if _e5_daytime_enraged else Color("#cbd8f0"))
	day_btn.tooltip_text = "Bật để triệu hồi E5 Seraphina trong Chế Độ Ban Ngày (1-Hit Kill nhưng rớt chắc chắn Thánh Kiếm Tự Hành Terraprisma!)"
	day_btn.pressed.connect(func() -> void:
		_e5_daytime_enraged = not _e5_daytime_enraged
		_refresh_tab_npcs(_last_player, _last_bosses_slain)
	)
	top_hb.add_child(day_btn)

	# --- 7 Event Boss Incense Cards ---
	var ev_lbl := Label.new()
	ev_lbl.text = "7 HƯƠNG TRIỆU HỒI BOSS SỰ KIỆN (E1 → E7):"
	_style_lbl(ev_lbl, 11, Color("#4cf7c2"), true, 2)
	root.add_child(ev_lbl)

	var sc := ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	root.add_child(sc)

	var grid := GridContainer.new()
	grid.columns = 2
	grid.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_theme_constant_override("h_separation", 8)
	grid.add_theme_constant_override("v_separation", 8)
	sc.add_child(grid)

	var ev_entries: Array[Dictionary] = _get_event_boss_entries()
	for ev_d in ev_entries:
		var bid: String = _dstr(ev_d, ["boss_id", "id"], "")
		var binfo: Dictionary = CampaignRoster.get_boss(bid)
		var bcode: String = String(binfo.get("code", ""))
		var bname: String = String(binfo.get("name", bid))
		var ev_title: String = _dstr(ev_d, ["event_name", "incense_name", "name", "title"], String(binfo.get("mode_tag", "Sự Kiện")))
		var ev_cost: int = _dint(ev_d, ["incense_cost_gold", "price", "cost"], 0)
		var ev_desc: String = _dstr(ev_d, ["desc", "description", "trigger"], "Hương triệu hồi sự kiện tức thời.")
		var is_e5: bool = (bid == "boss_e5_seraphina_prism_empress")

		var card := PanelContainer.new()
		card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		card.custom_minimum_size = Vector2(0, 82)
		card.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		card.add_theme_stylebox_override("panel", _sb_slate)
		grid.add_child(card)

		var hb := HBoxContainer.new()
		hb.add_theme_constant_override("separation", 8)
		card.add_child(hb)

		var pbox := PanelContainer.new()
		pbox.custom_minimum_size = Vector2(54, 54)
		pbox.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		pbox.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		pbox.add_theme_stylebox_override("panel", _sb_slot_s if (is_e5 and _e5_daytime_enraged) else _sb_slot_n)
		hb.add_child(pbox)

		var bport := TextureRect.new()
		bport.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		bport.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		bport.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		bport.texture = _get_boss_portrait(bid)
		pbox.add_child(bport)

		var col := VBoxContainer.new()
		col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		col.add_theme_constant_override("separation", 2)
		hb.add_child(col)

		var nl := Label.new()
		nl.text = "[" + bcode + "] " + bname
		nl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		_style_lbl(nl, 11, binfo.get("primary_color", Color("#ffe38a")) as Color, true, 2)
		col.add_child(nl)

		var tl := Label.new()
		tl.text = ev_title + (" · ☀ 1-HIT ĐANG BẬT!" if (is_e5 and _e5_daytime_enraged) else "")
		tl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		_style_lbl(tl, 10, Color("#ffe38a") if (is_e5 and _e5_daytime_enraged) else Color("#98ffca"), true, 2)
		col.add_child(tl)

		var dl := Label.new()
		dl.text = ev_desc
		dl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		_style_lbl(dl, 10, Color("#b9d2f2"), false, 2)
		col.add_child(dl)

		var s_btn := Button.new()
		s_btn.text = ("🔥 TRIỆU HỒI (" + str(ev_cost) + "G)") if ev_cost > 0 else "🔥 TRIỆU HỒI"
		s_btn.custom_minimum_size = Vector2(126, 36)
		s_btn.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		_style_btn(s_btn, 10, true)
		var cap_bid: String = bid
		var cap_day: bool = (_e5_daytime_enraged if is_e5 else false)
		s_btn.pressed.connect(func() -> void: dungeon_boss_summon_requested.emit(cap_bid, cap_day))
		hb.add_child(s_btn)


func _build_npc_lyra_chronos_view(player: Variant) -> void:
	var hb := HBoxContainer.new()
	hb.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	hb.add_theme_constant_override("separation", 10)
	_t2_workspace.add_child(hb)

	# Left: Quick Shortcuts to Bestiary, 12 Dungeons & Bounty
	var left_p := PanelContainer.new()
	left_p.custom_minimum_size = Vector2(410, 0)
	left_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	left_p.add_theme_stylebox_override("panel", _sb_slate)
	hb.add_child(left_p)

	var lv := VBoxContainer.new()
	lv.add_theme_constant_override("separation", 10)
	left_p.add_child(lv)

	var l_hdr := Label.new()
	l_hdr.text = "ĐIỀU HƯỚNG NHANH — LYRA & CHRONOS"
	_style_lbl(l_hdr, 12, Color("#5effc2"), true, 2)
	lv.add_child(l_hdr)

	var l_desc := Label.new()
	l_desc.text = "Hội Trưởng Lyra quản lý Sổ Tay Bestiary " + str(CampaignRoster.BOSS_ORDER.size()) + " Boss, Nhiệm Vụ Săn Thưởng & Kho Ngoại Hình 24-View.\nKiến Trúc Sư Chronos điều phối 12 Cổng Hầm Ngục & Tháp Vô Tận 100 Tầng."
	l_desc.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(l_desc, 10, Color("#dce8ff"), false, 2)
	lv.add_child(l_desc)

	var btn_bestiary := Button.new()
	btn_bestiary.text = "📖 MỞ SỔ TAY BESTIARY " + str(CampaignRoster.BOSS_ORDER.size()) + " BOSS (TAB 4)"
	btn_bestiary.custom_minimum_size = Vector2(0, 44)
	_style_btn(btn_bestiary, 11, true)
	btn_bestiary.pressed.connect(func() -> void: _switch_tab(3))
	lv.add_child(btn_bestiary)

	var btn_dungeons := Button.new()
	btn_dungeons.text = "🌀 MỞ 12 CỔNG HẦM NGỤC & THÁP VÔ TẬN (TAB 2)"
	btn_dungeons.custom_minimum_size = Vector2(0, 44)
	_style_btn(btn_dungeons, 11, true)
	btn_dungeons.pressed.connect(func() -> void: _switch_tab(1))
	lv.add_child(btn_dungeons)

	var btn_bounty := Button.new()
	btn_bounty.text = "🏆 NHẬN THƯỞNG SĂN BOSS HÀNG NGÀY (LYRA)"
	btn_bounty.custom_minimum_size = Vector2(0, 44)
	_style_btn(btn_bounty, 11, false)
	btn_bounty.add_theme_color_override("font_color", Color("#ffe38a"))
	btn_bounty.pressed.connect(func() -> void: npc_bounty_claim_requested.emit())
	lv.add_child(btn_bounty)

	# Right: 8 Hero Skin Quick-Switcher
	var right_p := PanelContainer.new()
	right_p.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	right_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	right_p.add_theme_stylebox_override("panel", _sb_slate)
	hb.add_child(right_p)

	var rv := VBoxContainer.new()
	rv.add_theme_constant_override("separation", 8)
	right_p.add_child(rv)

	var r_hdr := Label.new()
	r_hdr.text = "8 NGOẠI HÌNH ANH HÙNG 24-VIEW (CHUYỂN NHANH 1 CLICK):"
	_style_lbl(r_hdr, 12, Color("#ffe38a"), true, 2)
	rv.add_child(r_hdr)

	var cur_skin: String = _p_str(player, ["hero_skin"], "hero_unicorn")
	var skin_grid := GridContainer.new()
	skin_grid.columns = 4
	skin_grid.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	skin_grid.size_flags_vertical = Control.SIZE_EXPAND_FILL
	skin_grid.add_theme_constant_override("h_separation", 8)
	skin_grid.add_theme_constant_override("v_separation", 8)
	rv.add_child(skin_grid)

	for sk in HERO_SKIN_CARDS:
		var sid: String = String(sk["id"])
		var sname: String = String(sk["name"])
		var is_cur: bool = (sid == cur_skin)

		var sb := Button.new()
		sb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		sb.size_flags_vertical = Control.SIZE_EXPAND_FILL
		sb.custom_minimum_size = Vector2(150, 146)
		sb.clip_contents = true
		_style_card_btn(sb, is_cur)
		var cap_sid: String = sid
		sb.pressed.connect(func() -> void: npc_skin_select_requested.emit(cap_sid))
		skin_grid.add_child(sb)

		var sv := VBoxContainer.new()
		sv.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
		sv.alignment = BoxContainer.ALIGNMENT_CENTER
		sv.mouse_filter = Control.MOUSE_FILTER_IGNORE
		sv.add_theme_constant_override("separation", 4)
		sb.add_child(sv)

		var port := TextureRect.new()
		port.custom_minimum_size = Vector2(76, 76)
		port.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		port.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		port.mouse_filter = Control.MOUSE_FILTER_IGNORE
		port.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		port.texture = _get_hero_portrait(sid)
		sv.add_child(port)

		var nl := Label.new()
		nl.text = sname
		nl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		nl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		nl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(nl, 10, Color("#ffe38a") if is_cur else Color("#eef3ff"), true, 2)
		sv.add_child(nl)

		var tag := Label.new()
		tag.text = "★ ĐANG DÙNG" if is_cur else "Chọn Skin"
		tag.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		tag.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(tag, 10, Color("#98ffca") if is_cur else Color("#8fa2c4"), is_cur, 2)
		sv.add_child(tag)


# ==============================================================================
# TAB 3: SỔ TAY BESTIARY 19 BOSS & SĂN THƯỞNG
# ==============================================================================

func _build_tab_bestiary() -> Control:
	var root := VBoxContainer.new()
	root.add_theme_constant_override("separation", 8)

	# --- Top Bestiary Completion + Daily Hunt Bounty ---
	var top_p := PanelContainer.new()
	top_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	top_p.add_theme_stylebox_override("panel", _sb_input)
	root.add_child(top_p)

	var top_hb := HBoxContainer.new()
	top_hb.add_theme_constant_override("separation", 10)
	top_p.add_child(top_hb)

	var comp_v := VBoxContainer.new()
	comp_v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	comp_v.add_theme_constant_override("separation", 3)
	top_hb.add_child(comp_v)

	_t3_comp_lbl = Label.new()
	_t3_comp_lbl.text = "SỔ TAY BESTIARY: 0 / " + str(CampaignRoster.BOSS_ORDER.size()) + " Boss (0%) · Thưởng Ấn Thợ Săn: +0.0% / +12.0% DMG"
	_style_lbl(_t3_comp_lbl, 11, Color("#5effc2"), true, 2)
	comp_v.add_child(_t3_comp_lbl)

	_t3_comp_bar = _make_progress_bar(_sb_fill_green, float(maxi(1, CampaignRoster.BOSS_ORDER.size())), 0.0)
	_t3_comp_bar.custom_minimum_size = Vector2(0, 14)
	comp_v.add_child(_t3_comp_bar)

	var bounty_v := VBoxContainer.new()
	bounty_v.custom_minimum_size = Vector2(310, 0)
	bounty_v.add_theme_constant_override("separation", 2)
	top_hb.add_child(bounty_v)

	_t3_bounty_lbl = Label.new()
	_t3_bounty_lbl.text = "Nhiệm Vụ Săn Boss Hàng Ngày: ---"
	_t3_bounty_lbl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
	_style_lbl(_t3_bounty_lbl, 10, Color("#ffe38a"), true, 2)
	bounty_v.add_child(_t3_bounty_lbl)

	var b_sub := Label.new()
	b_sub.text = "Thưởng Lyra: +250 Vàng · +120 Tinh Hồn XP"
	_style_lbl(b_sub, 10, Color("#b9d2f2"), false, 2)
	bounty_v.add_child(b_sub)

	_t3_bounty_btn = Button.new()
	_t3_bounty_btn.text = "🎁 NHẬN THƯỞNG SĂN BOSS"
	_t3_bounty_btn.custom_minimum_size = Vector2(204, 34)
	_style_btn(_t3_bounty_btn, 10, true)
	_t3_bounty_btn.pressed.connect(func() -> void: npc_bounty_claim_requested.emit())
	top_hb.add_child(_t3_bounty_btn)

	# --- Split: Left 4-Column 19 Boss Grid | Right Boss Detail Card ---
	var split := HBoxContainer.new()
	split.size_flags_vertical = Control.SIZE_EXPAND_FILL
	split.add_theme_constant_override("separation", 10)
	root.add_child(split)

	var sc := ScrollContainer.new()
	sc.custom_minimum_size = Vector2(560, 0)
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	split.add_child(sc)

	_t3_grid = GridContainer.new()
	_t3_grid.columns = 4
	_t3_grid.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t3_grid.add_theme_constant_override("h_separation", 6)
	_t3_grid.add_theme_constant_override("v_separation", 6)
	sc.add_child(_t3_grid)

	# Right Boss Detail Card
	var det_p := PanelContainer.new()
	det_p.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	det_p.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	det_p.add_theme_stylebox_override("panel", _sb_slate)
	split.add_child(det_p)

	var dv := VBoxContainer.new()
	dv.add_theme_constant_override("separation", 6)
	det_p.add_child(dv)

	var hdr_hb := HBoxContainer.new()
	hdr_hb.add_theme_constant_override("separation", 10)
	dv.add_child(hdr_hb)

	var p_frame := PanelContainer.new()
	p_frame.custom_minimum_size = Vector2(114, 114)
	p_frame.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	p_frame.add_theme_stylebox_override("panel", _sb_slot_s)
	hdr_hb.add_child(p_frame)

	_t3_portrait = TextureRect.new()
	_t3_portrait.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_t3_portrait.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_t3_portrait.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	p_frame.add_child(_t3_portrait)

	var info_col := VBoxContainer.new()
	info_col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	info_col.add_theme_constant_override("separation", 3)
	hdr_hb.add_child(info_col)

	_t3_boss_name = Label.new()
	_t3_boss_name.text = "Boss"
	_t3_boss_name.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t3_boss_name, 13, Color("#ffe38a"), true, 2)
	info_col.add_child(_t3_boss_name)

	_t3_boss_meta = Label.new()
	_t3_boss_meta.text = "Code · Mode · HP"
	_t3_boss_meta.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_style_lbl(_t3_boss_meta, 10, Color("#dce8ff"), false, 2)
	info_col.add_child(_t3_boss_meta)

	_t3_boss_kills_lbl = Label.new()
	_t3_boss_kills_lbl.text = "Thành tích: Chưa hạ"
	_style_lbl(_t3_boss_kills_lbl, 11, Color("#98ffca"), true, 2)
	info_col.add_child(_t3_boss_kills_lbl)

	_t3_skills_hdr = Label.new()
	_t3_skills_hdr.text = "12 TUYỆT KỸ ĐỘC BẢN (PHA 1 · PHA 2 · TUYỆT CHIÊU PHA 3):"
	_style_lbl(_t3_skills_hdr, 10, Color("#7ef2ff"), true, 2)
	dv.add_child(_t3_skills_hdr)

	var sk_box := PanelContainer.new()
	sk_box.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sk_box.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sk_box.add_theme_stylebox_override("panel", _sb_input)
	dv.add_child(sk_box)

	var sk_scroll := ScrollContainer.new()
	sk_scroll.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	sk_scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sk_scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	sk_box.add_child(sk_scroll)

	_t3_skills_grid = GridContainer.new()
	_t3_skills_grid.columns = 2
	_t3_skills_grid.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t3_skills_grid.add_theme_constant_override("h_separation", 8)
	_t3_skills_grid.add_theme_constant_override("v_separation", 3)
	sk_scroll.add_child(_t3_skills_grid)

	var loot_hdr := Label.new()
	loot_hdr.text = "CHIẾN LỢI PHẨM RƠI RA:"
	_style_lbl(loot_hdr, 10, Color("#ffd858"), true, 2)
	dv.add_child(loot_hdr)

	_t3_loot_row = HBoxContainer.new()
	_t3_loot_row.add_theme_constant_override("separation", 6)
	dv.add_child(_t3_loot_row)

	var foot_hb := HBoxContainer.new()
	foot_hb.add_theme_constant_override("separation", 8)
	dv.add_child(foot_hb)

	_t3_e5_day_chk = Button.new()
	_t3_e5_day_chk.text = "☀ Ban Ngày 1-Hit"
	_t3_e5_day_chk.custom_minimum_size = Vector2(154, 38)
	_t3_e5_day_chk.visible = false
	_style_btn(_t3_e5_day_chk, 10, false)
	_t3_e5_day_chk.pressed.connect(func() -> void:
		_e5_daytime_enraged = not _e5_daytime_enraged
		_refresh_tab_bestiary(_last_player, _last_bosses_slain)
	)
	foot_hb.add_child(_t3_e5_day_chk)

	_t3_fight_btn = Button.new()
	_t3_fight_btn.text = "⚔ TÁI ĐẤU BOSS NGAY"
	_t3_fight_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_t3_fight_btn.custom_minimum_size = Vector2(0, 38)
	_style_btn(_t3_fight_btn, 12, true)
	_t3_fight_btn.pressed.connect(func() -> void:
		var is_day: bool = (_e5_daytime_enraged if _selected_boss_id == "boss_e5_seraphina_prism_empress" else false)
		dungeon_boss_summon_requested.emit(_selected_boss_id, is_day)
	)
	foot_hb.add_child(_t3_fight_btn)

	return root


func _refresh_tab_bestiary(player: Variant, bosses_slain: int) -> void:
	if _t3_grid == null:
		return
	var kills_map: Dictionary = _p_dict(player, ["boss_kills", "bestiary_kills"])
	var killed_unique: int = 0
	for bid in CampaignRoster.BOSS_ORDER:
		if int(kills_map.get(bid, 0)) > 0:
			killed_unique += 1

	var total_bosses: int = maxi(1, CampaignRoster.BOSS_ORDER.size())
	var pct: int = int(round((float(killed_unique) / float(total_bosses)) * 100.0))
	var dmg_b: float = (float(killed_unique) / float(total_bosses)) * 12.0
	_t3_comp_bar.max_value = float(total_bosses)
	_t3_comp_lbl.text = (
		"SỔ TAY BESTIARY: " + str(killed_unique) + " / " + str(total_bosses) + " Boss (" + str(pct) + "%)"
		+ " · Ấn Thợ Săn: +" + String.num(dmg_b, 1) + "% / +12.0% DMG"
	)
	_t3_comp_bar.value = float(killed_unique)

	var bounty_bid: String = _p_str(player, ["daily_bounty_boss", "bounty_boss_id"], "")
	if bounty_bid == "" or not CampaignRoster.BOSSES.has(bounty_bid):
		bounty_bid = CampaignRoster.BOSS_ORDER[bosses_slain % CampaignRoster.BOSS_ORDER.size()]
	var b_target: Dictionary = CampaignRoster.get_boss(bounty_bid)
	var b_claimed: bool = _p_bool(player, ["daily_bounty_claimed", "bounty_claimed"], false)
	var b_ready: bool = _p_bool(player, ["daily_bounty_progress", "bounty_done"], int(kills_map.get(bounty_bid, 0)) > 0)
	_t3_bounty_lbl.text = (
		"Mục tiêu hôm nay: [" + String(b_target.get("code", "")) + "] "
		+ String(b_target.get("short_name", bounty_bid))
		+ (" · ✓ ĐÃ NHẬN" if b_claimed else (" · ★ HOÀN THÀNH!" if b_ready else " · Chưa hạ"))
	)
	_t3_bounty_btn.disabled = b_claimed
	_t3_bounty_btn.text = "✓ ĐÃ NHẬN THƯỞNG" if b_claimed else "🎁 NHẬN THƯỞNG SĂN BOSS"
	_style_btn(_t3_bounty_btn, 10, not b_claimed and b_ready)

	_clear_children(_t3_grid)
	for bid in CampaignRoster.BOSS_ORDER:
		var binfo: Dictionary = CampaignRoster.get_boss(bid)
		var bcode: String = String(binfo.get("code", ""))
		var bshort: String = String(binfo.get("short_name", bid))
		var kc: int = int(kills_map.get(bid, 0))
		var is_sel: bool = (bid == _selected_boss_id)
		var is_ev: bool = (String(binfo.get("category", "story")) == "event")

		var card := Button.new()
		card.custom_minimum_size = Vector2(128, 122)
		card.clip_contents = true
		_style_card_btn(card, is_sel)
		var cap_bid: String = bid
		card.pressed.connect(func() -> void:
			_selected_boss_id = cap_bid
			_refresh_tab_bestiary(_last_player, _last_bosses_slain)
		)
		_t3_grid.add_child(card)

		var cv := VBoxContainer.new()
		cv.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
		cv.alignment = BoxContainer.ALIGNMENT_CENTER
		cv.mouse_filter = Control.MOUSE_FILTER_IGNORE
		cv.add_theme_constant_override("separation", 2)
		card.add_child(cv)

		var code_l := Label.new()
		code_l.text = bcode
		code_l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		code_l.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(code_l, 10, Color("#ff88dc") if is_ev else Color("#7ef2ff"), true, 2)
		cv.add_child(code_l)

		var thumb := TextureRect.new()
		thumb.custom_minimum_size = Vector2(54, 54)
		thumb.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		thumb.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		thumb.mouse_filter = Control.MOUSE_FILTER_IGNORE
		thumb.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		thumb.texture = _get_boss_portrait(bid)
		cv.add_child(thumb)

		var sn_l := Label.new()
		sn_l.text = bshort
		sn_l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		sn_l.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		sn_l.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(sn_l, 10, Color("#ffe38a") if is_sel else Color("#eef3ff"), true, 2)
		cv.add_child(sn_l)

		var k_l := Label.new()
		k_l.text = ("✓ ×" + str(kc)) if kc > 0 else "Chưa hạ"
		k_l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		k_l.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_style_lbl(k_l, 10, Color("#98ffca") if kc > 0 else Color("#8a94ad"), kc > 0, 2)
		cv.add_child(k_l)

	# --- Right Boss Detail Card ---
	var sel_b: Dictionary = CampaignRoster.get_boss(_selected_boss_id)
	if sel_b.is_empty():
		return
	var sel_code: String = String(sel_b.get("code", ""))
	var sel_name: String = String(sel_b.get("name", _selected_boss_id))
	var sel_mode: String = String(sel_b.get("mode_tag", ""))
	var sel_hp: int = int(sel_b.get("max_hp", 0))
	var sel_td: int = int(sel_b.get("touch_damage", 0))
	var sel_atmo: Dictionary = sel_b.get("atmosphere", {})
	var sel_dom: String = String(sel_atmo.get("domain_label", ""))
	var sel_kc: int = int(kills_map.get(_selected_boss_id, 0))

	_t3_portrait.texture = _get_boss_portrait(_selected_boss_id)
	_t3_boss_name.text = "[" + sel_code + "] " + sel_name
	_t3_boss_name.add_theme_color_override("font_color", sel_b.get("primary_color", Color("#ffe38a")) as Color)
	_t3_boss_meta.text = (
		sel_mode + " · HP Gốc: " + _fmt_num(sel_hp) + " · Chạm: " + str(sel_td) + " DMG"
		+ ("\nLãnh địa: " + sel_dom if sel_dom != "" else "")
	)
	_t3_boss_kills_lbl.text = "Đã tiêu diệt: " + str(sel_kc) + " lần" if sel_kc > 0 else "Trạng thái: Chưa tiêu diệt (Hãy thách đấu!)"
	_t3_boss_kills_lbl.add_theme_color_override("font_color", Color("#98ffca") if sel_kc > 0 else Color("#ffae78"))

	_clear_children(_t3_skills_grid)
	var pipes: Array = sel_b.get("pipe_labels", [])
	if _t3_skills_hdr != null:
		_t3_skills_hdr.text = str(pipes.size()) + " TUYỆT KỸ ĐỘC BẢN (" + ("4 PHA · DEATHRAY & KHỐNG CHẾ" if pipes.size() > 12 else "PHA 1 · PHA 2 · TUYỆT CHIÊU PHA 3") + "):"
	for si in range(pipes.size()):
		var sk_txt: String = String(pipes[si])
		var ph_col: Color
		if pipes.size() > 12:
			ph_col = Color("#98f2ff") if si < 5 else (Color("#ffd278") if si < 11 else (Color("#ff82b8") if si < 17 else Color("#ff477e")))
		else:
			ph_col = Color("#98f2ff") if si < 4 else (Color("#ffd278") if si < 8 else Color("#ff82b8"))
		var sl := Label.new()
		sl.text = str(si + 1) + ". " + sk_txt
		sl.tooltip_text = str(si + 1) + ". " + sk_txt
		sl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		sl.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		_style_lbl(sl, 10, ph_col, si >= 8, 2)
		_t3_skills_grid.add_child(sl)

	_clear_children(_t3_loot_row)
	var loot_arr: Array = sel_b.get("loot", [])
	for le_raw in loot_arr:
		if not (le_raw is Dictionary):
			continue
		var le: Dictionary = le_raw
		var lid: String = String(le.get("id", ""))
		var lcnt: int = int(le.get("count", 1))
		var sp := PanelContainer.new()
		sp.custom_minimum_size = Vector2(44, 44)
		sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		sp.add_theme_stylebox_override("panel", _sb_slot_n)
		sp.tooltip_text = _get_item_tooltip(lid)
		_t3_loot_row.add_child(sp)

		var l_ico := TextureRect.new()
		l_ico.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		l_ico.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		l_ico.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		l_ico.tooltip_text = sp.tooltip_text
		var ltex: Texture2D = _get_item_texture(lid)
		if ltex != null:
			l_ico.texture = ltex
		sp.add_child(l_ico)

		var c_lbl := Label.new()
		c_lbl.text = "×" + str(lcnt)
		c_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
		c_lbl.vertical_alignment = VERTICAL_ALIGNMENT_BOTTOM
		_style_lbl(c_lbl, 10, Color("#ffe38a"), true, 2)
		sp.add_child(c_lbl)

	var is_e5_sel: bool = (_selected_boss_id == "boss_e5_seraphina_prism_empress")
	_t3_e5_day_chk.visible = is_e5_sel
	if is_e5_sel:
		_t3_e5_day_chk.text = "☀ Ban Ngày 1-Hit: BẬT" if _e5_daytime_enraged else "☀ Ban Ngày 1-Hit: TẮT"
		_style_btn(_t3_e5_day_chk, 10, _e5_daytime_enraged)


# ==============================================================================
# DATA & REGISTRY HELPERS (SAFE MULTI-KEY + VARIANT SAFE)
# ==============================================================================

func _get_class_order() -> Array[String]:
	var out: Array[String] = []
	for cid_raw in ClassReg.CLASS_ORDER:
		out.append(String(cid_raw))
	if out.is_empty():
		return FALLBACK_CLASS_ORDER
	return out


func _is_core_class(cid: String, cinfo: Dictionary) -> bool:
	if cinfo.has("is_core"):
		return bool(cinfo["is_core"])
	var tier_s: String = _dstr(cinfo, ["tier_tag", "tier", "category", "group"], "").to_lower()
	if tier_s != "":
		return tier_s.find("core") != -1 or tier_s.find("chính") != -1 or tier_s.find("chinh") != -1
	return cid in ["melee", "ranger", "mage", "summoner"]


func _extract_class_kit(cid: String, cinfo: Dictionary) -> Dictionary:
	var tk: Dictionary = cinfo.get("trial_kit", {}) if (cinfo.get("trial_kit") is Dictionary) else {}
	var w_raw: Variant = null
	for wk in ["weapons", "weapon_ids", "trial_weapons", "kit_weapons"]:
		if cinfo.has(wk):
			w_raw = cinfo[wk]
			break
	var a_raw: Variant = null
	for ak in ["armor", "armors", "armor_ids", "trial_armor", "kit_armor"]:
		if cinfo.has(ak):
			a_raw = cinfo[ak]
			break
	var emb: String = _dstr(cinfo, ["emblem", "emblem_id", "accessory", "acc_id", "kit_emblem"], "")

	if not tk.is_empty():
		if a_raw == null:
			var tk_armor: Array = []
			for slot_k in ["head", "body", "legs"]:
				var av: String = String(tk.get(slot_k, ""))
				if av != "":
					tk_armor.append(av)
			if not tk_armor.is_empty():
				a_raw = tk_armor
		if emb == "":
			emb = _dstr(tk, ["accessory", "emblem", "acc_id"], "")

	var weapons: Array = []
	if w_raw is Array:
		for x in w_raw as Array:
			weapons.append(String(x))
	if weapons.is_empty() and not tk.is_empty():
		var tw: String = String(tk.get("weapon", ""))
		if tw != "":
			weapons.append(tw)

	var armor: Array = []
	if a_raw is Array:
		for x in a_raw as Array:
			armor.append(String(x))

	if emb == "":
		emb = "acc_mana_flower" if (cid == "mage" or cid == "alchemist" or cid == "chronomancer") else "acc_warrior_emblem"

	return {"weapons": weapons.slice(0, 4), "armor": armor.slice(0, 3), "emblem": emb}


func _get_all_dungeons() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	var raw_d: Variant = ClassReg.DUNGEONS
	if raw_d is Array:
		for item in raw_d as Array:
			if item is Dictionary:
				out.append((item as Dictionary).duplicate())
	elif raw_d is Dictionary:
		var dd: Dictionary = raw_d
		var keys: Array = dd.keys()
		keys.sort()
		for k in keys:
			var v: Variant = dd[k]
			if v is Dictionary:
				var copy_d: Dictionary = (v as Dictionary).duplicate()
				if not copy_d.has("id"):
					copy_d["id"] = String(k)
				out.append(copy_d)
	var tw: Variant = ClassReg.ENDLESS_TOWER
	if tw is Dictionary:
		var tw_d: Dictionary = (tw as Dictionary).duplicate()
		if not tw_d.has("id"):
			tw_d["id"] = "endless_tower"
		tw_d["_is_tower"] = true
		out.append(tw_d)
	return out


func _get_dungeon_mode(d: Dictionary) -> int:
	if d.has("mode_idx") and (d["mode_idx"] is int or d["mode_idx"] is float):
		return int(d["mode_idx"])
	if d.has("mode") and (d["mode"] is int or d["mode"] is float):
		return int(d["mode"])
	if d.has("stage") and (d["stage"] is int or d["stage"] is float):
		return int(d["stage"])
	var tag: String = _dstr(d, ["mode_tag", "stage_tag", "mode"], "").to_lower()
	if tag.find("3") != -1 or tag.find("hard") != -1:
		return 3
	if tag.find("2") != -1 or tag.find("pre") != -1:
		return 2
	return 1


func _get_selected_dungeon_boss_id() -> String:
	for d in _get_all_dungeons():
		if _dstr(d, ["id", "dungeon_id"], "") == _selected_dungeon_id:
			return _dstr(d, ["boss_id", "boss"], "")
	return "boss_s1_prism_slime_emperor"


func _get_bobo_shop_items() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	var raw_s: Variant = ClassReg.BOBO_SHOP_ITEMS
	if raw_s is Array:
		for x in raw_s as Array:
			if x is Dictionary:
				out.append(x as Dictionary)
	elif raw_s is Dictionary:
		var sd: Dictionary = raw_s
		for k in sd.keys():
			var v: Variant = sd[k]
			if v is Dictionary:
				var c: Dictionary = (v as Dictionary).duplicate()
				if not c.has("id"):
					c["id"] = String(k)
				out.append(c)
	return out


func _get_event_boss_entries() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	var seen: Dictionary = {}
	var raw_e: Variant = ClassReg.EVENT_BOSSES
	if raw_e is Array:
		for x in raw_e as Array:
			if x is Dictionary:
				var d: Dictionary = x
				var bid: String = _dstr(d, ["boss_id", "id"], "")
				if bid != "":
					seen[bid] = true
				out.append(d)
	elif raw_e is Dictionary:
		var ed: Dictionary = raw_e
		for k in ed.keys():
			var v: Variant = ed[k]
			if v is Dictionary:
				var c: Dictionary = (v as Dictionary).duplicate()
				var bid: String = _dstr(c, ["boss_id", "id"], String(k))
				c["boss_id"] = bid
				seen[bid] = true
				out.append(c)
	for bid in EVENT_BOSS_IDS:
		if not seen.has(bid):
			var binfo: Dictionary = CampaignRoster.get_boss(bid)
			out.append({
				"boss_id": bid,
				"name": String(binfo.get("mode_tag", "Sự Kiện")),
				"desc": "Hương Triệu Hồi Sự Kiện Mira",
			})
	return out


func _resolve_elixir_id(keyword: String, default_id: String) -> String:
	for k in GameData.ITEMS.keys():
		var ks: String = String(k)
		if ks.find("elixir") != -1 and ks.find(keyword) != -1:
			return ks
	for entry in _get_bobo_shop_items():
		var eid: String = _dstr(entry, ["id", "item_id"], "")
		if eid.find("elixir") != -1 and eid.find(keyword) != -1:
			return eid
	return default_id


func _resolve_npc_id(raw_id: String) -> String:
	if CampaignRoster.NPCS.has(raw_id):
		return raw_id
	var found: String = CampaignRoster.find_npc_id(raw_id)
	if found != "":
		return found
	return ""


func _is_hardmode_unlocked(player: Variant, bosses_slain: int) -> bool:
	if _p_bool(player, ["world_hardmode", "hardmode"], false):
		return true
	var kills: Dictionary = _p_dict(player, ["boss_kills", "bestiary_kills"])
	if int(kills.get("boss_s7_magma_bastion_vulcan", 0)) > 0:
		return true
	return bosses_slain >= 7


func _read_attunement_pct(att_map: Dictionary, dungeon_id: String) -> float:
	if not att_map.has(dungeon_id):
		return 0.0
	var raw: Variant = att_map[dungeon_id]
	var v: float = float(raw)
	if typeof(raw) == TYPE_FLOAT and v > 0.0 and v < 1.0:
		v *= 100.0
	return clampf(v, 0.0, 100.0)


func _get_held_slot_dict(player: Variant) -> Dictionary:
	var hb_raw: Variant = _p_val(player, ["hotbar"], [])
	var sel_i: int = _p_int(player, ["selected_slot"], 0)
	if hb_raw is Array:
		var hb: Array = hb_raw
		if sel_i >= 0 and sel_i < hb.size() and hb[sel_i] is Dictionary:
			return hb[sel_i] as Dictionary
	return {}


func _get_held_item_id(player: Variant) -> String:
	var sd: Dictionary = _get_held_slot_dict(player)
	return String(sd.get("id", ""))


# ==============================================================================
# PORTRAIT & ICON TEXTURE HELPERS
# ==============================================================================

func _safe_load_png(res_path: String) -> Texture2D:
	if res_path == "":
		return null
	var abs_path: String = ProjectSettings.globalize_path(res_path)
	if FileAccess.file_exists(abs_path) or ResourceLoader.exists(res_path):
		return AssetLoader.load_png(res_path)
	return null


func _get_coin_texture() -> Texture2D:
	var tex: Texture2D = _safe_load_png("res://assets/ui/ui_coin_gold.png")
	if tex == null:
		tex = _safe_load_png("res://assets/ui/ui_heart_gem.png")
	return tex


func _get_item_texture(item_id: String, explicit_path: String = "") -> Texture2D:
	if explicit_path != "":
		var etex: Texture2D = _safe_load_png(explicit_path)
		if etex != null:
			return etex
	if item_id == "":
		return null
	if GameData.ITEMS.has(item_id):
		var d: Dictionary = GameData.ITEMS[item_id]
		var ip: String = String(d.get("icon", ""))
		if ip != "":
			var tex: Texture2D = _safe_load_png(ip)
			if tex != null:
				return tex
	return _safe_load_png("res://assets/items/" + item_id + ".png")


func _get_item_tooltip(item_id: String) -> String:
	if item_id == "":
		return ""
	if GameData.ITEMS.has(item_id):
		var d: Dictionary = GameData.ITEMS[item_id]
		return String(d.get("name", item_id)) + "\n" + String(d.get("desc", ""))
	return item_id


func _get_cropped_portrait(sheet_png: String, hframes: int, vframes: int, col: int = 0, row: int = 0) -> Texture2D:
	var key: String = sheet_png + "|" + str(hframes) + "|" + str(vframes) + "|" + str(col) + "|" + str(row)
	if _portrait_cache.has(key):
		return _portrait_cache[key] as Texture2D
	var full_tex: Texture2D = _safe_load_png(sheet_png)
	if full_tex == null:
		return null
	var fw: float = float(full_tex.get_width()) / float(maxi(1, hframes))
	var fh: float = float(full_tex.get_height()) / float(maxi(1, vframes))
	var at := AtlasTexture.new()
	at.atlas = full_tex
	at.region = Rect2(float(col) * fw, float(row) * fh, fw, fh)
	_portrait_cache[key] = at
	return at


func _get_boss_portrait(boss_id: String) -> Texture2D:
	var binfo: Dictionary = CampaignRoster.get_boss(boss_id)
	var sheet_base: String = String(binfo.get("sheet", "res://assets/creatures/" + boss_id))
	var hf: int = int(binfo.get("hframes", 12))
	var vf: int = int(binfo.get("vframes", 24))
	return _get_cropped_portrait(sheet_base + "_albedo.png", hf, vf, 0, 0)


func _get_npc_portrait(npc_id: String) -> Texture2D:
	var ninfo: Dictionary = CampaignRoster.get_npc(npc_id)
	var sheet_base: String = String(ninfo.get("sheet", "res://assets/npcs/" + npc_id))
	return _get_cropped_portrait(sheet_base + "_albedo.png", 12, 24, 0, 0)


func _get_hero_portrait(skin_id: String) -> Texture2D:
	return _get_cropped_portrait("res://assets/characters/" + skin_id + "_albedo.png", 16, 24, 0, 0)


# ==============================================================================
# SAFE VARIANT / DICTIONARY READERS & STYLING HELPERS
# ==============================================================================

func _p_val(player: Variant, keys: Array[String], fallback: Variant) -> Variant:
	if player == null:
		return fallback
	if player is Dictionary:
		var pd: Dictionary = player
		for k in keys:
			if pd.has(k):
				return pd[k]
		return fallback
	if player is Object:
		var po: Object = player
		for k in keys:
			var v: Variant = po.get(k)
			if v != null:
				return v
	return fallback


func _p_int(player: Variant, keys: Array[String], fallback: int = 0) -> int:
	var v: Variant = _p_val(player, keys, fallback)
	if v is int or v is float:
		return int(v)
	return fallback


func _p_bool(player: Variant, keys: Array[String], fallback: bool = false) -> bool:
	var v: Variant = _p_val(player, keys, fallback)
	if v is bool:
		return v
	return fallback


func _p_str(player: Variant, keys: Array[String], fallback: String = "") -> String:
	var v: Variant = _p_val(player, keys, fallback)
	if v != null:
		return String(v)
	return fallback


func _p_dict(player: Variant, keys: Array[String]) -> Dictionary:
	var v: Variant = _p_val(player, keys, {})
	if v is Dictionary:
		return v as Dictionary
	return {}


func _dstr(d: Dictionary, keys: Array[String], fallback: String = "") -> String:
	for k in keys:
		if d.has(k) and d[k] != null:
			var s: String = String(d[k])
			if s != "":
				return s
	return fallback


func _dint(d: Dictionary, keys: Array[String], fallback: int = 0) -> int:
	for k in keys:
		if d.has(k) and (d[k] is int or d[k] is float):
			return int(d[k])
	return fallback


func _dcolor(d: Dictionary, keys: Array[String], fallback: Color) -> Color:
	for k in keys:
		if not d.has(k):
			continue
		var v: Variant = d[k]
		if v is Color:
			return v as Color
		if v is String and String(v) != "":
			return Color.from_string(String(v), fallback)
	return fallback


func _stage_color(mode_num: int, is_tower: bool) -> Color:
	if is_tower:
		return Color("#5ce8ff")
	if mode_num <= 1:
		return Color("#5effa8")
	if mode_num == 2:
		return Color("#ff9c48")
	return Color("#c488ff")


func _fmt_num(n: int) -> String:
	var s: String = str(abs(n))
	var res: String = ""
	var cnt: int = 0
	for i in range(s.length() - 1, -1, -1):
		if cnt > 0 and cnt % 3 == 0:
			res = "," + res
		res = s[i] + res
		cnt += 1
	return ("-" + res) if n < 0 else res


func _clear_children(node: Node) -> void:
	if node == null:
		return
	var kids: Array[Node] = node.get_children()
	for k in kids:
		node.remove_child(k)
		k.queue_free()


func _make_9slice_safe(res_path: String, margin: float, pad_x: float, pad_y: float, fallback_sb: StyleBoxTexture) -> StyleBoxTexture:
	var tex: Texture2D = _safe_load_png(res_path)
	if tex == null:
		return fallback_sb
	var sb := StyleBoxTexture.new()
	sb.texture = tex
	sb.texture_margin_left = margin
	sb.texture_margin_right = margin
	sb.texture_margin_top = margin
	sb.texture_margin_bottom = margin
	sb.content_margin_left = pad_x
	sb.content_margin_right = pad_x
	sb.content_margin_top = pad_y
	sb.content_margin_bottom = pad_y
	sb.axis_stretch_horizontal = StyleBoxTexture.AXIS_STRETCH_MODE_STRETCH
	sb.axis_stretch_vertical = StyleBoxTexture.AXIS_STRETCH_MODE_STRETCH
	return sb


func _make_bar_fill_safe(res_path: String, fallback_col: Color) -> StyleBoxTexture:
	var tex: Texture2D = _safe_load_png(res_path)
	if tex == null:
		var img := Image.create(8, 8, false, Image.FORMAT_RGBA8)
		img.fill(fallback_col)
		tex = ImageTexture.create_from_image(img)
	var sb := StyleBoxTexture.new()
	sb.texture = tex
	sb.texture_margin_left = 4.0
	sb.texture_margin_right = 4.0
	sb.texture_margin_top = 3.0
	sb.texture_margin_bottom = 3.0
	sb.axis_stretch_horizontal = StyleBoxTexture.AXIS_STRETCH_MODE_TILE
	sb.axis_stretch_vertical = StyleBoxTexture.AXIS_STRETCH_MODE_STRETCH
	return sb


func _make_progress_bar(fill_sb: StyleBoxTexture, max_val: float, cur_val: float) -> ProgressBar:
	var pb := ProgressBar.new()
	pb.show_percentage = false
	pb.min_value = 0.0
	pb.max_value = maxf(1.0, max_val)
	pb.value = clampf(cur_val, 0.0, pb.max_value)
	pb.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	pb.add_theme_stylebox_override("background", _sb_bar_frame)
	pb.add_theme_stylebox_override("fill", fill_sb)
	return pb


func _style_lbl(lbl: Label, req_sz: int, col: Color, is_bold: bool = false, outline_px: int = 2) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(req_sz, is_bold)
	var snapped_font: Font = picked["font"] as Font
	var snapped_sz: int = int(picked["size"])
	var max_out: int = 2 if snapped_sz <= 10 else (3 if snapped_sz <= 12 else 4)
	lbl.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	lbl.add_theme_font_override("font", snapped_font)
	lbl.add_theme_font_size_override("font_size", snapped_sz)
	lbl.add_theme_color_override("font_color", col)
	lbl.add_theme_constant_override("outline_size", mini(outline_px, max_out))
	lbl.add_theme_color_override("font_outline_color", Color(0.05, 0.04, 0.09, 0.98))


func _style_btn(btn: Button, req_sz: int, accent: bool) -> void:
	var picked: Dictionary = PixelFont.pick_hud_font_and_size(req_sz, true)
	var snapped_font: Font = picked["font"] as Font
	var snapped_sz: int = int(picked["size"])
	btn.focus_mode = Control.FOCUS_NONE
	btn.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	btn.add_theme_font_override("font", snapped_font)
	btn.add_theme_font_size_override("font_size", snapped_sz)
	btn.add_theme_color_override("font_color", Color("#e6fbff") if accent else Color("#fff4d6"))
	btn.add_theme_color_override("font_hover_color", Color("#ffe38a"))
	btn.add_theme_color_override("font_disabled_color", Color("#757e96"))
	btn.add_theme_color_override("font_outline_color", Color(0.05, 0.04, 0.09, 0.98))
	btn.add_theme_constant_override("outline_size", 2)
	btn.add_theme_stylebox_override("normal", _sb_btn_ai if accent else _sb_btn_n)
	btn.add_theme_stylebox_override("hover", _sb_btn_h)
	btn.add_theme_stylebox_override("pressed", _sb_btn_h)
	btn.add_theme_stylebox_override("disabled", _sb_btn_d)


func _style_card_btn(btn: Button, selected: bool) -> void:
	btn.focus_mode = Control.FOCUS_NONE
	btn.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	btn.add_theme_stylebox_override("normal", _sb_slot_s if selected else _sb_btn_n)
	btn.add_theme_stylebox_override("hover", _sb_slot_s if selected else _sb_btn_h)
	btn.add_theme_stylebox_override("pressed", _sb_slot_s)
	btn.add_theme_stylebox_override("disabled", _sb_btn_d)
