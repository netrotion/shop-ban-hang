class_name Player2D3D
extends Node3D

## True 8-Direction 2D3D Playable Hero in a 3D HD-2D Sandbox World (Godot 4.4 Forward+)
## Uses Actor2D3DVisual with hero_wanderer (faithful to reference sheet!) -> upgrades to hero_vanguard!
## Controls: Camera-relative 8-dir WASD, Space Jump, Shift Dodge Dash, LMB Harvest/Attack, RMB Place/Interact.

const RADIUS: float = 0.42
const MOVE_SPEED: float = 6.8
const JUMP_VEL: float = 9.4
const GRAVITY: float = 25.0
const ALL_ACC_SLOTS: Array[String] = ["acc_0", "acc_1", "acc_2", "acc_3", "acc_4", "acc_5"]

const DEFAULT_PREFIXES: Dictionary = {
	"normal": {"id": "normal", "name": "Thường", "dmg_mult": 1.00, "crit_add": 0.00, "haste_add": 0.00, "mana_disc": 0.00},
	"sharp": {"id": "sharp", "name": "Sắc Bén", "dmg_mult": 1.08, "crit_add": 0.03, "haste_add": 0.00, "mana_disc": 0.00},
	"furious": {"id": "furious", "name": "Cuồng Nộ", "dmg_mult": 1.14, "crit_add": 0.04, "haste_add": 0.05, "mana_disc": 0.00},
	"swift": {"id": "swift", "name": "Tốc Chiến", "dmg_mult": 1.06, "crit_add": 0.04, "haste_add": 0.14, "mana_disc": 0.04},
	"keen": {"id": "keen", "name": "Tinh Chuẩn", "dmg_mult": 1.10, "crit_add": 0.12, "haste_add": 0.04, "mana_disc": 0.05},
	"ruthless": {"id": "ruthless", "name": "Bá Chủ", "dmg_mult": 1.22, "crit_add": 0.06, "haste_add": 0.06, "mana_disc": 0.00},
	"starlit": {"id": "starlit", "name": "Ánh Sao", "dmg_mult": 1.16, "crit_add": 0.08, "haste_add": 0.08, "mana_disc": 0.16},
	"voidforged": {"id": "voidforged", "name": "Hư Không", "dmg_mult": 1.25, "crit_add": 0.10, "haste_add": 0.10, "mana_disc": 0.10},
	"legendary": {"id": "legendary", "name": "Huyền Thoại", "dmg_mult": 1.32, "crit_add": 0.14, "haste_add": 0.14, "mana_disc": 0.12},
	"mythic_aetherfall": {"id": "mythic_aetherfall", "name": "Thần Thoại Aetherfall", "dmg_mult": 1.45, "crit_add": 0.18, "haste_add": 0.18, "mana_disc": 0.20},
}

const CLASS_TRIAL_KITS: Dictionary = {
	"melee": {
		"label": "Chiến Binh Thái Dương (Melee)",
		"weapons": ["sword_zenith_aetherfall", "sword_bloodmoon"],
		"armor": ["helm_solar_vanguard", "chest_solar_vanguard", "greaves_solar_vanguard"],
		"emblem": "acc_warrior_emblem",
	},
	"ranger": {
		"label": "Xạ Thủ Ưng Nhãn (Ranger)",
		"weapons": ["bow_sakura_wind", "gun_supernova", "crossbow_clockwork"],
		"armor": ["helm_ranger", "chest_ranger", "greaves_ranger"],
		"emblem": "acc_ranger_quiver",
	},
	"mage": {
		"label": "Pháp Sư Tinh Quang (Mage)",
		"weapons": ["staff_eclipse_prism", "tome_verdant_spore"],
		"armor": ["helm_aether", "chest_aether", "greaves_aether"],
		"emblem": "acc_mage_emblem",
	},
	"summoner": {
		"label": "Triệu Hồi Sư Tinh Linh (Summoner)",
		"weapons": ["staff_vespera_bee", "whip_soul_vine", "summon_terraprisma"],
		"armor": ["helm_summoner", "chest_summoner", "greaves_summoner"],
		"emblem": "acc_summoner_scroll",
	},
	"rogue": {
		"label": "Ám Ảnh Sát Thủ (Rogue)",
		"weapons": ["dagger_shadow_kunai", "chakram_blood_jester"],
		"armor": ["helm_rogue", "chest_rogue", "greaves_rogue"],
		"emblem": "acc_rogue_cloak",
	},
	"paladin": {
		"label": "Thánh Kỵ Sĩ Bất Diệt (Paladin)",
		"weapons": ["hammer_sun_paladin", "lance_aegis_radiant"],
		"armor": ["helm_paladin", "chest_paladin", "greaves_paladin"],
		"emblem": "acc_paladin_aegis",
	},
	"bard": {
		"label": "Nhạc Sư Tinh Âm (Bard)",
		"weapons": ["lute_sakura_chime", "harp_celestial_symphony"],
		"armor": ["helm_bard", "chest_bard", "greaves_bard"],
		"emblem": "acc_bard_metronome",
	},
	"alchemist": {
		"label": "Giả Kim Bí Thuật (Alchemist)",
		"weapons": ["flask_volatile_acid", "launcher_hellfire_alembic"],
		"armor": ["helm_alchemist", "chest_alchemist", "greaves_alchemist"],
		"emblem": "acc_alchemist_stone",
	},
	"reaper": {
		"label": "Tử Thần Minh Giới (Reaper)",
		"weapons": ["scythe_samhain_harvester", "scythe_crypt_warden"],
		"armor": ["helm_reaper", "chest_reaper", "greaves_reaper"],
		"emblem": "acc_reaper_lantern",
	},
	"chrono": {
		"label": "Thời Không Vĩnh Cửu (Chrono)",
		"weapons": ["orb_chrono_pendulum", "scepter_omega_singularity"],
		"armor": ["helm_chrono", "chest_chrono", "greaves_chrono"],
		"emblem": "acc_chrono_pocketwatch",
	},
	"engineer": {
		"label": "Kỹ Sư Cơ Khí Aether (Engineer)",
		"weapons": ["turret_brass_sentinel", "wrench_brass_overclock", "drone_clockwork_gyro", "railgun_steam_gauss"],
		"armor": ["helm_engineer_brass", "chest_engineer_brass", "greaves_engineer_brass"],
		"emblem": "acc_engineer_cog_emblem",
	},
}

var pos3: Vector3 = Vector3(0.0, 0.0, 1.5)
var vel3: Vector3 = Vector3.ZERO
var on_floor: bool = true

var dash_timer: float = 0.0
var dash_cd: float = 0.0
var dash_dir: Vector3 = Vector3.FORWARD

var hp: int = 100
var max_hp: int = 100
var mana: float = 100.0
var max_mana: int = 100
var mana_regen_delay: float = 0.0
var mana_cd: float = 0.0
var mana_warn_flash: float = 0.0
var defense: int = 0
var armor_equipped: bool = false
var hero_skin: String = "hero_unicorn"
var _applying_vanity_skin: bool = false
var invuln_timer: float = 0.0
var hit_flash: float = 0.0
var transform_pop: float = 0.0
var aim_pitch_deg: float = 0.0
var heal_cd: float = 0.0

# 10-Slot Player Armor, 6-Accessory, Wings & Vanity Equipment System (sys_armor_and_equipment)
var equipment: Dictionary = {
	"head": "",
	"body": "",
	"legs": "",
	"acc_0": "",
	"acc_1": "",
	"acc_2": "",
	"acc_3": "",
	"acc_4": "",
	"acc_5": "",
	"vanity": "",
}
var unlocked_acc_slots: int = 6
var active_armor_set: String = ""
var set_bonus_title: String = ""
var set_bonus_desc: String = ""
var equip_speed_bonus: float = 0.0
var equip_dmg_bonus: float = 0.0
var equip_crit_bonus: float = 0.0
var equip_mine_bonus: float = 0.0
var equip_mana_discount: float = 0.0
var equip_mp_regen_bonus: float = 0.0
var equip_lifesteal: int = 0
var has_double_jump: bool = false
var air_jumps_left: int = 0
var equip_dash_cdr: float = 0.0
var equip_dash_bash: int = 0
var dash_hit_ids: Dictionary = {}
var has_auto_mana: bool = false
var equip_haste_bonus: float = 0.0
var equip_hp_regen: float = 0.0
var equip_potion_boost: float = 0.0
var equip_thorns_pct: float = 0.0
var equip_summon_slots: int = 0
var equip_turret_slots: int = 0
var equip_wing_tier: int = 0
var equip_dmg_reduction: float = 0.0
var wing_flight_max: float = 0.0
var wing_flight_left: float = 0.0
var is_wing_flying: bool = false
var is_wing_gliding: bool = false
var qa_wing_hover: bool = false
var wings_visual: Node3D = null

# Campaign, Soul Level 1-100, Reforge & Class Mechanic State
var soul_level: int = 1
var soul_xp: int = 0
var unspent_talents: int = 0
var talent_vit: int = 0
var talent_atk: int = 0
var talent_mob: int = 0
var crystal_hearts_used: int = 0
var worldtree_fruits_used: int = 0
var gold_coins: int = 350
var weapon_enhance: Dictionary = {}
var weapon_prefix: Dictionary = {}
var reforge_pity: int = 0
var active_elixirs: Dictionary = {}
var dungeon_progress: Dictionary = {}
var bestiary_kills: Dictionary = {}
var world_hardmode: bool = false
var rogue_stealth: float = 1.0
var reaper_souls: int = 0
var bard_melody_idx: int = -1
var bard_melody_timer: float = 0.0
var _hp_regen_acc: float = 0.0
var _wing_vfx_cd: float = 0.0
var _last_bard_idx: int = -1
var _last_bard_active: bool = false
var _last_elixir_count: int = 0
var _last_wings_visible: bool = false
var _class_registry_script: GDScript = null
var _class_registry_checked: bool = false
var _wings_update_args: Array[Dictionary] = []

# Fair Counterable Boss Crowd-Control System (Nihilus & Endgame Bosses)
var cc_type: String = "" # "" | "abyssal_shackle" | "chrono_stasis" | "nightmare_fear" | "gravity_crush"
var cc_timer: float = 0.0
var cc_max_dur: float = 0.0
var cc_anchor_pos: Vector3 = Vector3.ZERO
var cc_immune_timer: float = 0.0
var cc_struggle_taps: int = 0
var _cc_visual_root: Node3D = null
var _cc_sprite: MeshInstance3D = null
var _cc_sprite_mat: ShaderMaterial = null
var _cc_alb: Texture2D = null
var _cc_nrm: Texture2D = null
var _cc_emi: Texture2D = null

# Tuning Multipliers (/god, /gamemode) & Persistent Settings Reference
var speed_mult: float = 1.0
var jump_mult: float = 1.0
var dmg_mult: float = 1.0
var god_mode: bool = false
var settings_ref: GameSettings = null

var action_cd: float = 0.0
var attack_timer: float = 0.0
var attack_duration: float = 0.36
var anim_time: float = 0.0
var anim_state: String = "idle"

var hotbar: Array[Dictionary] = []
var selected_slot: int = 0
var bag: Dictionary = {}

var visual: Actor2D3DVisual
var held_rig: HeldItem2D3D
var slash_vfx: MeshInstance3D
var slash_mat: ShaderMaterial

# Movement-Driven Spinning Hat Propeller Rig for hero_lollipop_kid & hero_propeller_hamster (8x3 of 64x64)
const HAT_PROP_COL_BOB_PX: Array[float] = [
	0.0, 0.45, 0.0, -0.45,
	1.15, 0.50, -0.25, 1.15, 0.50, -0.25,
	0.20, 0.70, 0.95, 0.55, 0.25, 0.0,
]
var _hat_prop_quad: MeshInstance3D = null
var _hat_prop_shadow: MeshInstance3D = null
var _hat_prop_mat: ShaderMaterial = null
var _hat_prop_shadow_mat: ShaderMaterial = null
var _hat_prop_skin: String = ""
var _hat_prop_phase: float = 0.0
var _hat_prop_ang_vel: float = 0.0
var _hat_prop_boost_timer: float = 0.0
var qa_force_propeller_spin: bool = false


func setup(spawn_p: Vector3) -> void:
	pos3 = spawn_p
	_init_starter_inventory()

	visual = Actor2D3DVisual.new()
	add_child(visual)
	var init_sz := Vector2(3.0, 3.0) if hero_skin == "hero_unicorn" else Vector2(2.0, 2.0)
	var init_y: float = 1.1875 if hero_skin == "hero_unicorn" else 0.71875
	var init_cs := Vector2(1.45, 0.95) if hero_skin == "hero_unicorn" else Vector2(0.95, 0.72)
	visual.setup(
		"res://assets/characters/" + hero_skin,
		init_sz,
		init_y,
		16,
		24,
		init_cs,
		Color(1.0, 0.82, 0.95),
		1.05,
		4.2
	)
	visual.facing_yaw = deg_to_rad(-38.0)

	# 3-Layer True 2D3D Pixel-PBR Equipped Tool & Skin-Matched Gripping Paw/Hand Rig!
	held_rig = HeldItem2D3D.new()
	add_child(held_rig)
	held_rig.setup_third_person()

	# True 2D3D Wings Visual Rig (created dynamically so parallel Wave 1 builds safely)
	_init_wings_visual()

	# Lightweight 3D Crowd-Control Shackle/Stasis Visual Rings
	_init_cc_visual()

	# Movement-Driven True 2D3D Spinning Hat Propeller Overlay (hero_lollipop_kid)
	_init_hat_propeller_visual()

	# Animated 6-Frame True 2D3D Pixel-PBR Crescent Slash Arc Sprite!
	var slash_shader: Shader = load("res://shaders/vfx_2d3d_sprite.gdshader") as Shader
	var sm := QuadMesh.new()
	sm.size = Vector2(2.35, 2.35)
	slash_mat = ShaderMaterial.new()
	slash_mat.shader = slash_shader
	slash_mat.set_shader_parameter("albedo_sheet", AssetLoader.load_png("res://assets/vfx/vfx_slash_arc_albedo.png"))
	slash_mat.set_shader_parameter("normal_sheet", AssetLoader.load_png("res://assets/vfx/vfx_slash_arc_normal.png"))
	slash_mat.set_shader_parameter("emissive_sheet", AssetLoader.load_png("res://assets/vfx/vfx_slash_arc_emissive.png"))
	slash_mat.set_shader_parameter("hframes", 6.0)
	slash_mat.set_shader_parameter("vframes", 1.0)
	slash_mat.set_shader_parameter("col_idx", 0.0)
	slash_mat.set_shader_parameter("row_idx", 0.0)
	slash_mat.set_shader_parameter("tint", Color(0.58, 0.92, 1.0, 1.0))
	slash_mat.set_shader_parameter("emissive_tint", Color(0.40, 0.86, 1.0, 1.0))
	slash_mat.set_shader_parameter("emissive_energy", 1.50)
	slash_vfx = MeshInstance3D.new()
	slash_vfx.mesh = sm
	slash_vfx.layers = 2
	slash_vfx.visible = false
	slash_vfx.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	slash_vfx.material_override = slash_mat
	add_child(slash_vfx)

	position = pos3


func _init_starter_inventory() -> void:
	hotbar.clear()
	for _i in range(9):
		hotbar.append({"id": "", "count": 0})
	hotbar[0] = {"id": "sword_explorer", "count": 1}
	hotbar[1] = {"id": "pickaxe_copper", "count": 1}
	hotbar[2] = {"id": "item_torch", "count": 12}
	hotbar[3] = {"id": "item_potion_heal", "count": 3}
	hotbar[4] = {"id": "skin_purin", "count": 1}
	hotbar[5] = {"id": "skin_unicorn", "count": 1}
	hotbar[6] = {"id": "skin_chiikawa", "count": 1}
	hotbar[7] = {"id": "summon_terraprisma", "count": 1}
	hotbar[8] = {"id": "item_banner_frame", "count": 4}
	bag.clear()
	bag["skin_hachiware"] = 1
	bag["skin_usagi"] = 1
	bag["skin_courage_eggplant"] = 1
	bag["skin_tapi_potato"] = 1
	bag["skin_lollipop_kid"] = 1
	bag["skin_propeller_hamster"] = 1
	bag["weapon_rainbow_lollipop"] = 1
	bag["item_wood"] = 8
	bag["item_potion_mana"] = 4
	bag["item_sigil_nihilus"] = 1
	equipment = {
		"head": "",
		"body": "",
		"legs": "",
		"acc_0": "",
		"acc_1": "",
		"acc_2": "",
		"acc_3": "",
		"acc_4": "",
		"acc_5": "",
		"vanity": "",
	}
	recalculate_equipment_stats(false)


func set_hero_skin(skin_id: String) -> void:
	var valid_skins: Array[String] = [
		"hero_unicorn",
		"hero_chiikawa",
		"hero_hachiware",
		"hero_usagi",
		"hero_purin",
		"hero_wanderer",
		"hero_vanguard",
		"hero_courage_eggplant",
		"hero_tapi_potato",
		"hero_lollipop_kid",
		"hero_propeller_hamster",
	]
	if not valid_skins.has(skin_id):
		skin_id = "hero_unicorn"
	# If player explicitly switched skin via [P] / hotbar charm / AI command, return any conflicting vanity charm safely to bag so recalculate_equipment_stats never reverts the skin!
	if not _applying_vanity_skin:
		var van_cur: String = String(equipment.get("vanity", ""))
		if van_cur != "":
			var van_to_skin: Dictionary = {
				"skin_unicorn": "hero_unicorn",
				"skin_purin": "hero_purin",
				"skin_chiikawa": "hero_chiikawa",
				"skin_hachiware": "hero_hachiware",
				"skin_usagi": "hero_usagi",
				"skin_courage_eggplant": "hero_courage_eggplant",
				"skin_tapi_potato": "hero_tapi_potato",
				"skin_lollipop_kid": "hero_lollipop_kid",
				"skin_propeller_hamster": "hero_propeller_hamster",
			}
			if String(van_to_skin.get(van_cur, "")) != skin_id:
				equipment["vanity"] = ""
				bag[van_cur] = int(bag.get(van_cur, 0)) + 1
	hero_skin = skin_id
	if visual != null:
		var q_sz := Vector2(3.0, 3.0) if hero_skin == "hero_unicorn" else Vector2(2.0, 2.0)
		var q_y: float = 1.1875 if hero_skin == "hero_unicorn" else 0.71875
		var c_sz := Vector2(1.45, 0.95) if hero_skin == "hero_unicorn" else Vector2(0.95, 0.72)
		visual.set_sheets("res://assets/characters/" + hero_skin, 16, 24, q_sz, q_y, c_sz)
		_refresh_weapon_light()


func cycle_hero_skin() -> String:
	var order: Array[String] = [
		"hero_unicorn",
		"hero_chiikawa",
		"hero_hachiware",
		"hero_usagi",
		"hero_purin",
		"hero_courage_eggplant",
		"hero_tapi_potato",
		"hero_lollipop_kid",
		"hero_propeller_hamster",
		"hero_wanderer",
		"hero_vanguard",
	]
	var idx: int = order.find(hero_skin)
	var next_skin: String = order[(idx + 1) % order.size()] if idx != -1 else "hero_unicorn"
	set_hero_skin(next_skin)
	return get_hero_skin_label()


func get_hero_skin_label() -> String:
	match hero_skin:
		"hero_unicorn":
			return "Hamster Kỳ Lân Cầu Vồng (8-Dir)"
		"hero_chiikawa":
			return "Chiikawa Gấu Trắng (8-Dir)"
		"hero_hachiware":
			return "Hachiware Mèo Mái Xanh (8-Dir)"
		"hero_usagi":
			return "Usagi Thỏ Vàng (8-Dir)"
		"hero_purin":
			return "Purin Pudding (8-Dir)"
		"hero_courage_eggplant":
			return "Chú Chó Nhút Nhát Courage (8-Dir)"
		"hero_tapi_potato":
			return "Bé Khoai Tây Tapi Potato (8-Dir)"
		"hero_lollipop_kid":
			return "Bé Chong Chóng Kẹo Mút (8-Dir)"
		"hero_propeller_hamster":
			return "Bé Hamster Chong Chóng Kẹo Hồng (8-Dir)"
		"hero_vanguard":
			return "Hộ Vệ Long Huyết (8-Dir)"
		_:
			return "Kaelen Thợ Săn Aether (8-Dir)"


func get_selected_item_id() -> String:
	var s: Dictionary = hotbar[selected_slot]
	return String(s["id"])


func select_slot(idx: int) -> void:
	selected_slot = posmod(idx, hotbar.size())
	_refresh_weapon_light()


func set_hotbar_slot(idx: int, item_id: String, count: int) -> void:
	if idx >= 0 and idx < hotbar.size():
		hotbar[idx] = {"id": item_id, "count": count}
		_refresh_weapon_light()


func _refresh_weapon_light() -> void:
	if visual == null or visual.aura_light == null:
		return
	var id_s: String = get_selected_item_id()
	if id_s != "" and GameData.ITEMS.has(id_s):
		var info: Dictionary = GameData.ITEMS[id_s]
		if info.has("glow"):
			var gc: Color = info["glow"]
			visual.aura_light.light_color = gc
			visual.aura_light.omni_range = 6.2 if id_s == "item_torch" else 4.6
			return
	visual.aura_light.light_color = Color(1.0, 0.56, 0.36) if armor_equipped else Color(0.40, 0.84, 1.0)
	visual.aura_light.omni_range = 4.2


func add_item(item_id: String, amount: int) -> void:
	if item_id == "" or amount <= 0:
		return
	for i in range(hotbar.size()):
		var s: Dictionary = hotbar[i]
		if String(s["id"]) == item_id:
			s["count"] = int(s["count"]) + amount
			return
	var kind_s: String = ""
	if GameData.ITEMS.has(item_id):
		var it_d: Dictionary = GameData.ITEMS[item_id]
		kind_s = String(it_d.get("kind", ""))
	# Armor, accessories & raw materials go cleanly into the 30-slot Bag without cluttering the Combat Hotbar
	var prefer_hotbar: bool = (kind_s != "armor" and kind_s != "accessory" and kind_s != "material")
	if prefer_hotbar:
		for i in range(hotbar.size()):
			var s2: Dictionary = hotbar[i]
			if String(s2["id"]) == "":
				s2["id"] = item_id
				s2["count"] = amount
				return
	bag[item_id] = int(bag.get(item_id, 0)) + amount


func add_to_bag(item_id: String, amount: int) -> void:
	if item_id == "" or amount <= 0:
		return
	bag[item_id] = int(bag.get(item_id, 0)) + amount


func assign_bag_item_to_hotbar(item_id: String, target_slot: int = -1) -> int:
	if item_id == "":
		return -1
	for i in range(hotbar.size()):
		var ex: Dictionary = hotbar[i]
		if String(ex["id"]) == item_id:
			select_slot(i)
			return i
	if not bag.has(item_id):
		return -1
	var cnt: int = int(bag[item_id])
	if cnt <= 0:
		bag.erase(item_id)
		return -1
	var slot_idx: int = target_slot
	if slot_idx < 0 or slot_idx >= hotbar.size():
		slot_idx = -1
		for i in range(hotbar.size()):
			var s_chk: Dictionary = hotbar[i]
			if String(s_chk["id"]) == "":
				slot_idx = i
				break
		if slot_idx == -1:
			slot_idx = selected_slot
	var prev: Dictionary = hotbar[slot_idx]
	var prev_id: String = String(prev["id"])
	var prev_cnt: int = int(prev["count"])
	bag.erase(item_id)
	if prev_id != "" and prev_cnt > 0:
		bag[prev_id] = int(bag.get(prev_id, 0)) + prev_cnt
	hotbar[slot_idx] = {"id": item_id, "count": cnt}
	select_slot(slot_idx)
	return slot_idx


func sort_inventory() -> void:
	var prio: Dictionary = {
		"melee_zenith": 0,
		"melee_wave": 0,
		"melee": 0,
		"ranged": 0,
		"ranger": 0,
		"mage": 0,
		"summoner": 0,
		"summoner_bee": 0,
		"summoner_whip": 0,
		"rogue": 0,
		"paladin": 0,
		"bard": 0,
		"alchemist": 0,
		"reaper": 0,
		"chrono": 0,
		"chronomancer": 0,
		"engineer": 0,
		"engineer_wrench": 0,
		"engineer_turret": 0,
		"engineer_drone": 0,
		"engineer_railgun": 0,
		"engineer_tesla": 0,
		"engineer_mine": 0,
		"pickaxe": 1,
		"armor": 2,
		"accessory": 3,
		"consumable": 5,
		"summon_boss": 6,
		"structure": 7,
		"material": 8,
	}
	var keys_arr: Array[String] = []
	for k in bag.keys():
		var ks: String = String(k)
		if int(bag[k]) > 0:
			keys_arr.append(ks)
	keys_arr.sort_custom(func(a: String, b: String) -> bool:
		var ka: String = String(GameData.ITEMS[a].get("kind", "material")) if GameData.ITEMS.has(a) else "material"
		var kb: String = String(GameData.ITEMS[b].get("kind", "material")) if GameData.ITEMS.has(b) else "material"
		var pa: int = 4 if ka.begins_with("skin_") else int(prio.get(ka, 9))
		var pb: int = 4 if kb.begins_with("skin_") else int(prio.get(kb, 9))
		if pa != pb:
			return pa < pb
		return a < b
	)
	var sorted_bag: Dictionary = {}
	for ks in keys_arr:
		sorted_bag[ks] = int(bag[ks])
	bag = sorted_bag


func count_item(item_id: String) -> int:
	var total: int = int(bag.get(item_id, 0))
	for i in range(hotbar.size()):
		var s: Dictionary = hotbar[i]
		if String(s["id"]) == item_id:
			total += int(s["count"])
	return total


func consume_item(item_id: String, amount: int) -> bool:
	if count_item(item_id) < amount:
		return false
	var rem: int = amount
	if bag.has(item_id):
		var b: int = int(bag[item_id])
		var take_b: int = mini(b, rem)
		rem -= take_b
		if b - take_b <= 0:
			bag.erase(item_id)
		else:
			bag[item_id] = b - take_b
	for i in range(hotbar.size()):
		if rem <= 0:
			break
		var s: Dictionary = hotbar[i]
		if String(s["id"]) == item_id:
			var c: int = int(s["count"])
			var take: int = mini(c, rem)
			rem -= take
			c -= take
			if c <= 0:
				s["id"] = ""
				s["count"] = 0
			else:
				s["count"] = c
	_refresh_weapon_light()
	return true


func drop_from_hotbar_slot(slot_idx: int, drop_all: bool = false) -> Dictionary:
	if slot_idx < 0 or slot_idx >= hotbar.size():
		return {"ok": false, "item_id": "", "count": 0}
	var s: Dictionary = hotbar[slot_idx]
	var id_s: String = String(s["id"])
	var cnt: int = int(s["count"])
	if id_s == "" or cnt <= 0:
		return {"ok": false, "item_id": "", "count": 0}
	var take: int = cnt if drop_all else 1
	var rem: int = cnt - take
	if rem <= 0:
		s["id"] = ""
		s["count"] = 0
	else:
		s["count"] = rem
	_refresh_weapon_light()
	return {"ok": true, "item_id": id_s, "count": take}


func drop_from_selected_hotbar(drop_all: bool = false) -> Dictionary:
	return drop_from_hotbar_slot(selected_slot, drop_all)


func drop_inventory_item(item_id: String, drop_all: bool = false, prefer_bag: bool = true) -> Dictionary:
	if item_id == "":
		return {"ok": false, "item_id": "", "count": 0}
	if prefer_bag and int(bag.get(item_id, 0)) > 0:
		var b_cnt: int = int(bag[item_id])
		var take_b: int = b_cnt if drop_all else 1
		if b_cnt - take_b <= 0:
			bag.erase(item_id)
		else:
			bag[item_id] = b_cnt - take_b
		_refresh_weapon_light()
		return {"ok": true, "item_id": item_id, "count": take_b}

	# Check currently selected hotbar slot first, then remaining hotbar slots
	if selected_slot >= 0 and selected_slot < hotbar.size():
		if String(hotbar[selected_slot]["id"]) == item_id and int(hotbar[selected_slot]["count"]) > 0:
			return drop_from_hotbar_slot(selected_slot, drop_all)
	for i in range(hotbar.size()):
		if String(hotbar[i]["id"]) == item_id and int(hotbar[i]["count"]) > 0:
			return drop_from_hotbar_slot(i, drop_all)

	if int(bag.get(item_id, 0)) > 0:
		var b_cnt2: int = int(bag[item_id])
		var take_b2: int = b_cnt2 if drop_all else 1
		if b_cnt2 - take_b2 <= 0:
			bag.erase(item_id)
		else:
			bag[item_id] = b_cnt2 - take_b2
		_refresh_weapon_light()
		return {"ok": true, "item_id": item_id, "count": take_b2}
	return {"ok": false, "item_id": "", "count": 0}


func can_craft(recipe: Dictionary, world_map: World3DMap) -> bool:
	var st_req: int = int(recipe["station"])
	if st_req != 0 and not world_map.has_station_nearby(pos3, st_req):
		return false
	var ing: Dictionary = recipe["ing"]
	for k in ing.keys():
		if count_item(String(k)) < int(ing[k]):
			return false
	return true


func craft_recipe(recipe: Dictionary, world_map: World3DMap) -> bool:
	if not can_craft(recipe, world_map):
		return false
	var ing: Dictionary = recipe["ing"]
	for k in ing.keys():
		consume_item(String(k), int(ing[k]))
	var res_id: String = String(recipe["result"])
	var res_cnt: int = int(recipe["count"])
	# Auto-equip armor or accessory if its target slot is currently empty, otherwise place neatly in Bag!
	if GameData.ITEMS.has(res_id):
		var info: Dictionary = GameData.ITEMS[res_id]
		var kind_s: String = String(info.get("kind", ""))
		if kind_s == "armor":
			var slot_k: String = String(info.get("slot", "body"))
			if String(equipment.get(slot_k, "")) == "":
				equip_item(res_id, false)
				return true
		elif kind_s == "accessory":
			var acc_slots: Array[String] = get_unlocked_acc_slots()
			var has_dup: bool = false
			var empty_acc: bool = false
			for ak in acc_slots:
				var cur_a: String = String(equipment.get(ak, ""))
				if cur_a == res_id:
					has_dup = true
				elif cur_a == "":
					empty_acc = true
			if not has_dup and empty_acc:
				equip_item(res_id, false)
				return true
	add_item(res_id, res_cnt)
	return true


func get_unlocked_acc_slots() -> Array[String]:
	var cnt: int = clampi(unlocked_acc_slots, 1, ALL_ACC_SLOTS.size())
	var out: Array[String] = []
	for i in range(cnt):
		out.append(ALL_ACC_SLOTS[i])
	return out


func recalculate_equipment_stats(heal_delta: bool = false) -> void:
	var prev_max_hp: int = max_hp
	var prev_max_mp: int = max_mana
	var new_max_hp: int = 100 + crystal_hearts_used * 20 + worldtree_fruits_used * 10 + talent_vit * 15
	var new_max_mp: int = 100
	var new_def: int = talent_vit
	equip_speed_bonus = float(talent_mob) * 0.03
	equip_dmg_bonus = float(talent_atk) * 0.04
	equip_crit_bonus = float(talent_atk) * 0.015
	equip_mine_bonus = 0.0
	equip_mana_discount = 0.0
	equip_mp_regen_bonus = 0.0
	equip_lifesteal = 0
	has_double_jump = false
	equip_dash_cdr = float(talent_mob) * 0.03
	equip_dash_bash = 0
	has_auto_mana = false
	equip_haste_bonus = 0.0
	equip_hp_regen = 0.0
	equip_potion_boost = 0.0
	equip_thorns_pct = 0.0
	equip_summon_slots = 0
	equip_turret_slots = 0
	equip_wing_tier = 0
	equip_dmg_reduction = 0.0

	var active_slots: Array[String] = ["head", "body", "legs"]
	for ak in get_unlocked_acc_slots():
		active_slots.append(ak)
	for sk in active_slots:
		var eid: String = String(equipment.get(sk, ""))
		if eid == "" or not GameData.ITEMS.has(eid):
			continue
		var info: Dictionary = GameData.ITEMS[eid]
		new_max_hp += int(info.get("bonus_hp", 0))
		new_max_mp += int(info.get("bonus_mana", 0))
		new_def += int(info.get("defense", 0))
		equip_speed_bonus += float(info.get("move_bonus", 0.0))
		equip_dmg_bonus += float(info.get("dmg_bonus", 0.0))
		equip_crit_bonus += float(info.get("crit_bonus", 0.0))
		equip_mana_discount += float(info.get("mana_discount", 0.0))
		equip_dash_cdr += float(info.get("dash_cdr", 0.0))
		equip_dash_bash += int(info.get("dash_bash", 0))
		if int(info.get("double_jump", 0)) > 0:
			has_double_jump = true
		if int(info.get("auto_mana", 0)) > 0:
			has_auto_mana = true
		equip_haste_bonus += float(info.get("haste_bonus", 0.0))
		equip_hp_regen += float(info.get("hp_regen", 0.0))
		equip_mp_regen_bonus += float(info.get("mp_regen", 0.0))
		equip_lifesteal += int(info.get("lifesteal", 0))
		equip_potion_boost += float(info.get("potion_boost", 0.0))
		equip_thorns_pct += float(info.get("thorns_pct", 0.0))
		equip_summon_slots += int(info.get("summon_slots", 0))
		equip_turret_slots += int(info.get("turret_slots", 0))
		equip_mine_bonus += float(info.get("mine_bonus", 0.0))
		equip_dmg_reduction += float(info.get("dmg_reduction", 0.0))
		var w_tier_item: int = int(info.get("wing_tier", 0))
		if w_tier_item <= 0:
			if eid == "acc_wings_architect":
				w_tier_item = 2
			elif eid == "acc_wings_starlight":
				w_tier_item = 1
		equip_wing_tier = maxi(equip_wing_tier, w_tier_item)

	# Armor Set Bonus Check (all 3 armor slots matching same armor_set across all 12 sets!)
	active_armor_set = ""
	set_bonus_title = ""
	set_bonus_desc = ""
	var h_id: String = String(equipment.get("head", ""))
	var b_id: String = String(equipment.get("body", ""))
	var l_id: String = String(equipment.get("legs", ""))
	if h_id != "" and b_id != "" and l_id != "" and GameData.ITEMS.has(h_id) and GameData.ITEMS.has(b_id) and GameData.ITEMS.has(l_id):
		var hs: String = String(GameData.ITEMS[h_id].get("armor_set", ""))
		var bs: String = String(GameData.ITEMS[b_id].get("armor_set", ""))
		var ls: String = String(GameData.ITEMS[l_id].get("armor_set", ""))
		if hs != "" and hs == bs and bs == ls:
			active_armor_set = hs
			match hs:
				"copper":
					set_bonus_title = "TRỌN BỘ ĐỒNG THÁM HIỂM"
					set_bonus_desc = "+2 DEF · +20% Sức đào Cúp"
					new_def += 2
					equip_mine_bonus += 0.20
				"vanguard":
					set_bonus_title = "TRỌN BỘ LONG HUYẾT HỘ VỆ"
					set_bonus_desc = "+15% DMG · Hút máu cận chiến +3 HP"
					equip_dmg_bonus += 0.15
					equip_lifesteal += 3
				"aether":
					set_bonus_title = "TRỌN BỘ TINH THỂ AETHER"
					set_bonus_desc = "+22% DMG · +12 MP/s Hồi Mana · -20% Hao Mana"
					equip_dmg_bonus += 0.22
					equip_mp_regen_bonus += 12.0
					equip_mana_discount += 0.20
				"solar_vanguard":
					set_bonus_title = "TRỌN BỘ THÁI DƯƠNG CHIẾN THẦN"
					set_bonus_desc = "+28% DMG · +6 HP Lifesteal · +6 DEF & Bùng Nổ Thái Dương mỗi 3 đòn!"
					equip_dmg_bonus += 0.28
					equip_lifesteal += 6
					new_def += 6
				"ranger":
					set_bonus_title = "TRỌN BỘ XẠ THỦ ƯNG NHÃN"
					set_bonus_desc = "+24% DMG · +16% Crit · +12% SPD & Tên Sao Tự Tìm Mục Tiêu!"
					equip_dmg_bonus += 0.24
					equip_crit_bonus += 0.16
					equip_speed_bonus += 0.12
				"summoner":
					set_bonus_title = "TRỌN BỘ TRIỆU HỒI TINH LINH"
					set_bonus_desc = "+26% DMG · +3 Giới Hạn Triệu Hồi & +10 MP/s Hồi Mana!"
					equip_dmg_bonus += 0.26
					equip_summon_slots += 3
					equip_mp_regen_bonus += 10.0
				"rogue":
					set_bonus_title = "TRỌN BỘ ÁM ẢNH SÁT THỦ"
					set_bonus_desc = "+22% DMG · +18% SPD & Lướt [Shift] nạp ngay 100% Ám Sát ×2.2!"
					equip_dmg_bonus += 0.22
					equip_speed_bonus += 0.18
				"paladin":
					set_bonus_title = "TRỌN BỘ THÁNH KỴ SĨ BẤT DIỆT"
					set_bonus_desc = "+10 DEF · -18% Sát Thương Nhận · +4 HP/s & Phản Đòn Thánh Quang 120%!"
					new_def += 10
					equip_dmg_reduction += 0.18
					equip_hp_regen += 4.0
					equip_thorns_pct += 1.20
				"bard":
					set_bonus_title = "TRỌN BỘ NHẠC SƯ TINH ÂM"
					set_bonus_desc = "Kích hoạt đồng thời cả 3 Giai Điệu (+25% DMG, +24% SPD, +8 HP/s & +10 MP/s)!"
					equip_dmg_bonus += 0.25
					equip_speed_bonus += 0.24
					equip_hp_regen += 8.0
					equip_mp_regen_bonus += 10.0
				"alchemist":
					set_bonus_title = "TRỌN BỘ GIẢ KIM BÍ THUẬT"
					set_bonus_desc = "+25% DMG · +35% Hiệu Lực Bình Thuốc & Ném kèm +2 Lọ Phụ!"
					equip_dmg_bonus += 0.25
					equip_potion_boost += 0.35
				"reaper":
					set_bonus_title = "TRỌN BỘ TỬ THẦN MINH GIỚI"
					set_bonus_desc = "+24% DMG · +5 HP Hút Máu · Thu ×2 Linh Hồn & Bắn Hồn Ma Tự Tìm!"
					equip_dmg_bonus += 0.24
					equip_lifesteal += 5
				"chrono":
					set_bonus_title = "TRỌN BỘ THỜI KHÔNG VĨNH CỬU"
					set_bonus_desc = "+25% DMG · -22% Hao Mana · +18% Tốc Đánh & Làm Chậm Kẻ Địch!"
					equip_dmg_bonus += 0.25
					equip_mana_discount += 0.22
					equip_haste_bonus += 0.18
				_:
					var reg_set: Dictionary = ArmorSetRegistry.get_set_bonus(hs)
					if not reg_set.is_empty():
						set_bonus_title = String(reg_set.get("title", "TRỌN BỘ " + hs.to_upper()))
						set_bonus_desc = String(reg_set.get("desc", "+20% DMG · +4 DEF"))
						equip_dmg_bonus += float(reg_set.get("dmg_bonus", 0.0))
						new_def += int(reg_set.get("defense", 0))
						equip_crit_bonus += float(reg_set.get("crit_bonus", 0.0))
						equip_haste_bonus += float(reg_set.get("haste_bonus", 0.0))
						equip_speed_bonus += float(reg_set.get("move_bonus", 0.0))
						equip_mp_regen_bonus += float(reg_set.get("mp_regen", 0.0))
						equip_hp_regen += float(reg_set.get("hp_regen", 0.0))
						equip_mana_discount += float(reg_set.get("mana_discount", 0.0))
						equip_summon_slots += int(reg_set.get("summon_slots", 0))
						equip_turret_slots += int(reg_set.get("turret_slots", 0))
						equip_lifesteal += int(reg_set.get("lifesteal", 0))
						equip_thorns_pct += float(reg_set.get("thorns_pct", 0.0))
						equip_dmg_reduction += float(reg_set.get("dmg_reduction", 0.0))
						equip_mine_bonus += float(reg_set.get("mine_bonus", 0.0))
						equip_dash_cdr += float(reg_set.get("dash_cdr", 0.0))
						equip_potion_boost += float(reg_set.get("potion_boost", 0.0))

	# Active Elixir Buffs (all 11 elixir buff_ids synced 100% with main_game.gd ELIXIR_BUFF_META!)
	if float(active_elixirs.get("fury", 0.0)) > 0.0:
		equip_dmg_bonus += 0.25
		equip_crit_bonus += 0.12
	if float(active_elixirs.get("ironskin", 0.0)) > 0.0:
		new_def += 10
		equip_hp_regen += 4.0
	if float(active_elixirs.get("engineer_overdrive", 0.0)) > 0.0:
		equip_dmg_bonus += 0.22
		equip_haste_bonus += 0.18
		equip_turret_slots += 1
	if float(active_elixirs.get("titan_ward", 0.0)) > 0.0:
		new_def += 14
		equip_dmg_reduction += 0.12
	if float(active_elixirs.get("starlight_focus", 0.0)) > 0.0:
		equip_crit_bonus += 0.16
		equip_mp_regen_bonus += 14.0
		equip_mana_discount += 0.16
	if float(active_elixirs.get("hyper_haste", 0.0)) > 0.0:
		equip_speed_bonus += 0.22
		equip_haste_bonus += 0.20
	if float(active_elixirs.get("void_hunter", 0.0)) > 0.0:
		equip_dmg_bonus += 0.30
		equip_crit_bonus += 0.18
	if float(active_elixirs.get("cryo_shield", 0.0)) > 0.0:
		new_def += 12
		equip_thorns_pct += 0.50
	if float(active_elixirs.get("solar_surge", 0.0)) > 0.0:
		equip_dmg_bonus += 0.28
		equip_lifesteal += 5
		equip_hp_regen += 6.0
	if float(active_elixirs.get("aether_flow", 0.0)) > 0.0:
		equip_mp_regen_bonus += 8.0
		equip_mana_discount += 0.20
	if float(active_elixirs.get("void_instinct", 0.0)) > 0.0:
		equip_crit_bonus += 0.20
		equip_speed_bonus += 0.15

	# Active Bard Melody Buff (when not already using full Bard set which grants all 3!)
	if active_armor_set != "bard" and bard_melody_timer > 0.0 and bard_melody_idx >= 0:
		match posmod(bard_melody_idx, 3):
			0:
				equip_dmg_bonus += 0.18
			1:
				equip_speed_bonus += 0.20
			2:
				equip_hp_regen += 6.0
				equip_mp_regen_bonus += 8.0

	equip_mana_discount = clampf(equip_mana_discount, 0.0, 0.50)
	equip_dash_cdr = clampf(equip_dash_cdr, 0.0, 0.60)
	equip_haste_bonus = clampf(equip_haste_bonus, 0.0, 0.40)
	equip_dmg_reduction = clampf(equip_dmg_reduction, 0.0, 0.65)
	armor_equipped = (h_id != "" or b_id != "" or l_id != "")

	if equip_wing_tier >= 5:
		wing_flight_max = 8.5
	elif equip_wing_tier == 4:
		wing_flight_max = 7.0
	elif equip_wing_tier == 3:
		wing_flight_max = 5.8
	elif equip_wing_tier == 2:
		wing_flight_max = 4.5
	elif equip_wing_tier == 1:
		wing_flight_max = 1.85
	else:
		wing_flight_max = 0.0
		is_wing_flying = false
		is_wing_gliding = false
	if on_floor:
		wing_flight_left = wing_flight_max
	else:
		wing_flight_left = minf(wing_flight_left, wing_flight_max)

	max_hp = new_max_hp
	max_mana = new_max_mp
	defense = new_def
	if heal_delta:
		if max_hp > prev_max_hp:
			hp += (max_hp - prev_max_hp)
		if max_mana > prev_max_mp:
			mana += float(max_mana - prev_max_mp)
	hp = clampi(hp, 0, max_hp)
	mana = clampf(mana, 0.0, float(max_mana))
	if on_floor:
		air_jumps_left = 1 if has_double_jump else 0

	# Sync vanity charm / vanguard visual skin
	var van_id: String = String(equipment.get("vanity", ""))
	if van_id != "":
		var skin_map: Dictionary = {
			"skin_unicorn": "hero_unicorn",
			"skin_purin": "hero_purin",
			"skin_chiikawa": "hero_chiikawa",
			"skin_hachiware": "hero_hachiware",
			"skin_usagi": "hero_usagi",
			"skin_courage_eggplant": "hero_courage_eggplant",
			"skin_tapi_potato": "hero_tapi_potato",
			"skin_lollipop_kid": "hero_lollipop_kid",
			"skin_propeller_hamster": "hero_propeller_hamster",
		}
		if skin_map.has(van_id) and hero_skin != String(skin_map[van_id]):
			_applying_vanity_skin = true
			set_hero_skin(String(skin_map[van_id]))
			_applying_vanity_skin = false
	elif b_id == "armor_vanguard" and hero_skin == "hero_wanderer":
		_applying_vanity_skin = true
		set_hero_skin("hero_vanguard")
		_applying_vanity_skin = false
	else:
		_refresh_weapon_light()


func equip_item(item_id: String, consume_from_inventory: bool = true) -> Dictionary:
	if item_id == "" or not GameData.ITEMS.has(item_id):
		return {"ok": false, "msg": "Vật phẩm không hợp lệ!"}
	var info: Dictionary = GameData.ITEMS[item_id]
	var kind_s: String = String(info.get("kind", ""))
	var slot_key: String = ""
	if kind_s == "armor":
		slot_key = String(info.get("slot", "body"))
		if not equipment.has(slot_key):
			slot_key = "body"
	elif kind_s == "accessory":
		var acc_slots: Array[String] = get_unlocked_acc_slots()
		for ak in acc_slots:
			if String(equipment.get(ak, "")) == item_id:
				return {"ok": false, "msg": "Bạn đã đeo phụ kiện này rồi!"}
		for ak in acc_slots:
			if String(equipment.get(ak, "")) == "":
				slot_key = ak
				break
		if slot_key == "":
			slot_key = acc_slots[acc_slots.size() - 1]
	elif kind_s == "skin" or kind_s.begins_with("skin_"):
		slot_key = "vanity"
	else:
		return {"ok": false, "msg": "Vật phẩm này không thể mặc vào ô Trang Bị!"}

	if consume_from_inventory:
		if not consume_item(item_id, 1):
			return {"ok": false, "msg": "Không tìm thấy vật phẩm trong túi!"}

	var prev_id: String = String(equipment.get(slot_key, ""))
	equipment[slot_key] = item_id
	if prev_id != "" and prev_id != item_id:
		add_to_bag(prev_id, 1)
	recalculate_equipment_stats(true)
	return {
		"ok": true,
		"slot": slot_key,
		"replaced": prev_id,
		"set_bonus": set_bonus_title,
	}


func unequip_slot(slot_key: String) -> String:
	if not equipment.has(slot_key):
		return ""
	var prev_id: String = String(equipment[slot_key])
	if prev_id == "":
		return ""
	equipment[slot_key] = ""
	add_to_bag(prev_id, 1)
	if slot_key == "body" and prev_id == "armor_vanguard" and hero_skin == "hero_vanguard":
		set_hero_skin("hero_wanderer")
	recalculate_equipment_stats(false)
	return prev_id


func get_armor_summary_badge() -> String:
	if active_armor_set != "":
		return "★ " + set_bonus_title + " (+" + str(defense) + " DEF)"
	if defense > 0:
		var pieces: int = 0
		for ak in ["head", "body", "legs"]:
			if String(equipment.get(ak, "")) != "":
				pieces += 1
		if pieces > 0:
			return "GIÁP " + str(pieces) + "/3 · +" + str(defense) + " DEF"
		return "PHỤ KIỆN · +" + str(defense) + " DEF"
	return "CHƯA MẶC GIÁP"


func equip_vanguard_armor() -> void:
	equipment["body"] = "armor_vanguard"
	recalculate_equipment_stats(true)
	hp = max_hp
	mana = float(max_mana)


func get_mana_int() -> int:
	return clampi(int(floor(mana + 0.001)), 0, max_mana)


func get_effective_mana_cost(raw_cost: int) -> int:
	if raw_cost <= 0:
		return 0
	return maxi(1, int(round(float(raw_cost) * (1.0 - equip_mana_discount))))


func get_current_mana_regen_rate() -> float:
	if mana_regen_delay > 0.0:
		return 0.0
	var h_spd: float = Vector2(vel3.x, vel3.z).length()
	var base_rate: float = 18.0 if h_spd < 0.6 else 9.5
	return base_rate + equip_mp_regen_bonus


func try_spend_mana(cost: int) -> bool:
	if cost <= 0 or god_mode:
		return true
	if mana + 0.01 < float(cost):
		mana_warn_flash = 1.0
		return false
	mana = maxf(0.0, mana - float(cost))
	mana_regen_delay = 0.85
	return true


func restore_mana(amount: float) -> int:
	if amount <= 0.0:
		return 0
	var before: int = get_mana_int()
	mana = minf(float(max_mana), mana + amount)
	return maxi(0, get_mana_int() - before)


func trigger_attack(duration: float, show_slash: bool, slash_col: Color, slash_scale: float = 1.0) -> void:
	attack_duration = maxf(0.18, duration)
	attack_timer = attack_duration
	anim_state = "attack"
	if show_slash:
		slash_vfx.visible = true
		slash_vfx.scale = Vector3(slash_scale, slash_scale, slash_scale)
		var lit_col: Color = slash_col.lightened(0.22)
		slash_mat.set_shader_parameter("tint", Color(lit_col.r, lit_col.g, lit_col.b, 1.0))
		slash_mat.set_shader_parameter("emissive_tint", Color(slash_col.r, slash_col.g, slash_col.b, 1.0))
		slash_mat.set_shader_parameter("col_idx", 0.0)


func trigger_dash(cam_yaw: float, audio: AudioManager, vfx: VfxManager) -> void:
	if cc_timer > 0.0 and cc_type in ["abyssal_shackle", "chrono_stasis"]:
		return
	if dash_cd > 0.0 or dash_timer > 0.0:
		return
	var inp := _read_move_input_xz(cam_yaw)
	if inp.length_squared() < 0.01:
		inp = Vector3(sin(visual.facing_yaw), 0.0, cos(visual.facing_yaw))
	dash_dir = inp.normalized()
	visual.facing_yaw = atan2(dash_dir.x, dash_dir.z)
	dash_timer = 0.20
	dash_cd = maxf(0.28, 0.72 * (1.0 - equip_dash_cdr))
	dash_hit_ids.clear()
	if active_armor_set == "rogue":
		rogue_stealth = 1.0
	invuln_timer = maxf(invuln_timer, 0.28)
	audio.play_sfx("jump", 0.14, -7.0)
	var d_col: Color = Color("#7ceeff")
	var b_col: Color = Color("#8fe8ff")
	match hero_skin:
		"hero_unicorn":
			d_col = Color("#ff94d6")
			b_col = Color("#ffe066")
		"hero_chiikawa":
			d_col = Color("#ffb3d1")
			b_col = Color("#ffe0ec")
		"hero_hachiware":
			d_col = Color("#6ec6ff")
			b_col = Color("#c8ecff")
		"hero_usagi":
			d_col = Color("#ffe478")
			b_col = Color("#fff6b8")
		"hero_courage_eggplant":
			d_col = Color("#f49ad8")
			b_col = Color("#a8dcff")
		"hero_tapi_potato":
			d_col = Color("#ff78b6")
			b_col = Color("#fff0aa")
		"hero_lollipop_kid":
			d_col = Color("#5ec8ff")
			b_col = Color("#ffe470")
		"hero_propeller_hamster":
			d_col = Color("#ff96a8")
			b_col = Color("#fae086")
	vfx.spawn_dash_ring(pos3 + Vector3(0.0, 0.72, 0.0), visual.facing_yaw, d_col)
	vfx.spawn_burst(pos3 + Vector3(0.0, 0.35, 0.0), b_col, 7, 3.8, true)


func trigger_jump(audio: AudioManager, vfx: VfxManager = null) -> String:
	if cc_timer > 0.0 and cc_type in ["chrono_stasis", "gravity_crush"]:
		return ""
	if on_floor:
		vel3.y = JUMP_VEL * jump_mult
		on_floor = false
		air_jumps_left = 1 if has_double_jump else 0
		audio.play_sfx("jump", 0.08, -7.0)
		return "jump"
	if has_double_jump and air_jumps_left > 0:
		air_jumps_left -= 1
		vel3.y = JUMP_VEL * jump_mult * 0.94
		audio.play_sfx("jump", 0.26, -6.0)
		if vfx != null:
			vfx.spawn_dash_ring(pos3 + Vector3(0.0, 0.24, 0.0), visual.facing_yaw, Color("#d4f6ff"))
			vfx.spawn_burst(pos3 + Vector3(0.0, 0.16, 0.0), Color("#ffffff"), 9, 4.2, true)
		return "double_jump"
	return ""


func take_damage(raw_dmg: int, knock_dir_xz: Vector3) -> int:
	if god_mode or invuln_timer > 0.0:
		return 0
	var reduced_raw: int = int(round(float(raw_dmg) * (1.0 - clampf(equip_dmg_reduction, 0.0, 0.65))))
	var dmg: int = maxi(1, reduced_raw - defense)
	hp = maxi(0, hp - dmg)
	invuln_timer = 0.65
	hit_flash = 1.0
	var kd := Vector3(knock_dir_xz.x, 0.0, knock_dir_xz.z)
	if kd.length_squared() > 0.001:
		kd = kd.normalized()
	vel3.x = kd.x * 7.5
	vel3.z = kd.z * 7.5
	vel3.y = 4.2
	on_floor = false
	return dmg


func _read_move_input_xz(cam_yaw: float) -> Vector3:
	var ix: float = 0.0
	var iz: float = 0.0
	if settings_ref != null:
		if settings_ref.is_action_pressed("move_left"):
			ix -= 1.0
		if settings_ref.is_action_pressed("move_right"):
			ix += 1.0
		if settings_ref.is_action_pressed("move_forward"):
			iz -= 1.0
		if settings_ref.is_action_pressed("move_back"):
			iz += 1.0
	else:
		if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT):
			ix -= 1.0
		if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT):
			ix += 1.0
		if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP):
			iz -= 1.0
		if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN):
			iz += 1.0
	if absf(ix) < 0.01 and absf(iz) < 0.01:
		return Vector3.ZERO
	var v_cam := Vector3(ix, 0.0, iz).normalized()
	# Rotate by camera orbit yaw so Forward is ALWAYS "up-screen" regardless of orbit!
	return v_cam.rotated(Vector3.UP, cam_yaw)


func step_3d(
	delta: float,
	world_map: World3DMap,
	cam: Camera3D,
	cam_yaw: float,
	sun_dir: Vector3,
	allow_input: bool,
	vfx: VfxManager = null
) -> void:
	anim_time += delta
	action_cd = maxf(0.0, action_cd - delta)
	invuln_timer = maxf(0.0, invuln_timer - delta)
	heal_cd = maxf(0.0, heal_cd - delta)
	mana_cd = maxf(0.0, mana_cd - delta)
	mana_warn_flash = maxf(0.0, mana_warn_flash - delta * 3.2)
	dash_cd = maxf(0.0, dash_cd - delta)
	hit_flash = maxf(0.0, hit_flash - delta * 5.0)
	transform_pop = maxf(0.0, transform_pop - delta * 3.4)
	cc_immune_timer = maxf(0.0, cc_immune_timer - delta)
	if cc_timer > 0.0:
		cc_timer = maxf(0.0, cc_timer - delta)
		if cc_timer <= 0.0:
			clear_all_cc(true)
	var cc_active: bool = (cc_timer > 0.0 and cc_type != "")

	# Tick temporary Elixirs, Bard Melodies, Rogue Stealth & Passive HP Regeneration
	var needs_stat_refresh: bool = false
	if not active_elixirs.is_empty():
		var expired_elixirs: Array[String] = []
		for ek in active_elixirs.keys():
			var ek_s: String = String(ek)
			var rem_t: float = float(active_elixirs[ek]) - delta
			if rem_t <= 0.0:
				expired_elixirs.append(ek_s)
			else:
				active_elixirs[ek] = rem_t
		if not expired_elixirs.is_empty():
			for ek_rm in expired_elixirs:
				active_elixirs.erase(ek_rm)
			needs_stat_refresh = true
	if bard_melody_timer > 0.0:
		bard_melody_timer = maxf(0.0, bard_melody_timer - delta)
		if bard_melody_timer <= 0.0:
			bard_melody_idx = -1
			needs_stat_refresh = true
	var bard_active_now: bool = (bard_melody_timer > 0.0 and bard_melody_idx >= 0)
	if bard_active_now != _last_bard_active or (bard_active_now and bard_melody_idx != _last_bard_idx) or active_elixirs.size() != _last_elixir_count:
		needs_stat_refresh = true
	if needs_stat_refresh:
		recalculate_equipment_stats(false)
	_last_bard_active = (bard_melody_timer > 0.0 and bard_melody_idx >= 0)
	_last_bard_idx = bard_melody_idx
	_last_elixir_count = active_elixirs.size()

	if attack_timer <= 0.0:
		rogue_stealth = minf(1.0, rogue_stealth + 0.62 * delta)

	if equip_hp_regen > 0.0 and hp > 0 and hp < max_hp:
		_hp_regen_acc += equip_hp_regen * delta
		if _hp_regen_acc >= 1.0:
			var heal_tick: int = int(floor(_hp_regen_acc))
			_hp_regen_acc -= float(heal_tick)
			hp = mini(max_hp, hp + heal_tick)
	else:
		_hp_regen_acc = 0.0

	# Dynamic Terraria-style Aether Mana Regeneration (faster when standing still!)
	if god_mode:
		mana = float(max_mana)
		mana_regen_delay = 0.0
	elif mana_regen_delay > 0.0:
		mana_regen_delay = maxf(0.0, mana_regen_delay - delta)
	elif mana < float(max_mana):
		mana = minf(float(max_mana), mana + get_current_mana_regen_rate() * delta)

	if cc_active and cc_type == "chrono_stasis":
		dash_timer = 0.0
		vel3.x = move_toward(vel3.x, 0.0, 50.0 * delta)
		vel3.z = move_toward(vel3.z, 0.0, 50.0 * delta)
		if attack_timer <= 0.0:
			anim_state = "idle"
	elif dash_timer > 0.0:
		dash_timer = maxf(0.0, dash_timer - delta)
		vel3.x = dash_dir.x * 16.5
		vel3.z = dash_dir.z * 16.5
		anim_state = "walk"
	elif allow_input:
		var inp: Vector3 = _read_move_input_xz(cam_yaw)
		if cc_active and cc_type == "nightmare_fear":
			inp = -inp
		if inp.length_squared() > 0.01:
			if attack_timer <= 0.08:
				visual.facing_yaw = atan2(inp.x, inp.z)
			var sprint_m: float = 1.22 if (settings_ref != null and settings_ref.sprint_mode == 1) else 1.0
			var eff_spd: float = MOVE_SPEED * speed_mult * sprint_m * (1.0 + equip_speed_bonus)
			if cc_active:
				if cc_type == "abyssal_shackle":
					eff_spd *= 0.45
				elif cc_type == "gravity_crush":
					eff_spd *= 0.55
			vel3.x = move_toward(vel3.x, inp.x * eff_spd, 48.0 * delta)
			vel3.z = move_toward(vel3.z, inp.z * eff_spd, 48.0 * delta)
			# Optional Auto-Jump Ledge Step Assist for 1-block polygonal terraces
			if on_floor and settings_ref != null and settings_ref.auto_jump_ledge:
				var probe_p: Vector3 = pos3 + inp.normalized() * (RADIUS + 0.34)
				var ahead_gy: float = world_map.get_ground_y(probe_p.x, probe_p.z)
				if ahead_gy > pos3.y + 0.58 and ahead_gy <= pos3.y + 1.18:
					vel3.y = JUMP_VEL * jump_mult * 0.88
					on_floor = false
			if attack_timer <= 0.0:
				anim_state = "walk"
		else:
			vel3.x = move_toward(vel3.x, 0.0, 42.0 * delta)
			vel3.z = move_toward(vel3.z, 0.0, 42.0 * delta)
			if attack_timer <= 0.0:
				anim_state = "idle"
	else:
		vel3.x = move_toward(vel3.x, 0.0, 36.0 * delta)
		vel3.z = move_toward(vel3.z, 0.0, 36.0 * delta)

	# True 3D Wing Flight & Glide Physics
	var cc_blocks_flight: bool = cc_active and (cc_type in ["abyssal_shackle", "chrono_stasis", "gravity_crush"])
	var jump_held: bool = allow_input and (not cc_blocks_flight) and (Input.is_key_pressed(KEY_SPACE) or (settings_ref != null and settings_ref.is_action_pressed("jump")))
	var was_wing_flying: bool = is_wing_flying
	is_wing_flying = false
	is_wing_gliding = false
	if qa_wing_hover and equip_wing_tier > 0 and not cc_blocks_flight:
		is_wing_gliding = true
		on_floor = false
		vel3 = Vector3.ZERO
	elif equip_wing_tier > 0 and not on_floor and jump_held:
		if wing_flight_left > 0.0 and (was_wing_flying or vel3.y <= 6.2):
			var climb_cap: float = 7.6 if equip_wing_tier == 1 else 9.8
			vel3.y = minf(vel3.y + 38.0 * delta, climb_cap)
			wing_flight_left = maxf(0.0, wing_flight_left - delta)
			is_wing_flying = true
		elif wing_flight_left <= 0.0 and vel3.y < -1.8:
			vel3.y = maxf(vel3.y, -2.2)
			is_wing_gliding = true

	if qa_wing_hover and equip_wing_tier > 0 and not cc_blocks_flight:
		position = pos3
	else:
		if not is_wing_flying:
			vel3.y -= GRAVITY * delta
			if cc_active and cc_type == "gravity_crush":
				vel3.y -= 18.0 * delta
			if is_wing_gliding and not cc_blocks_flight:
				vel3.y = maxf(vel3.y, -2.2)

		var res: Dictionary = world_map.resolve_3d_body(pos3, vel3, RADIUS, delta)
		pos3 = res["pos"]
		vel3 = res["vel"]
		on_floor = bool(res["on_floor"])
		if on_floor:
			air_jumps_left = 1 if has_double_jump else 0
			wing_flight_left = wing_flight_max
			is_wing_flying = false
			is_wing_gliding = false
		if cc_active and cc_type == "abyssal_shackle":
			var off_xz := Vector2(pos3.x - cc_anchor_pos.x, pos3.z - cc_anchor_pos.z)
			var dist_xz: float = off_xz.length()
			if dist_xz > 4.2:
				var n_xz: Vector2 = off_xz / dist_xz
				pos3.x = cc_anchor_pos.x + n_xz.x * 4.2
				pos3.z = cc_anchor_pos.z + n_xz.y * 4.2
				var v_xz := Vector2(vel3.x, vel3.z)
				var rad_out: float = v_xz.dot(n_xz)
				if rad_out > 0.0:
					v_xz -= n_xz * (rad_out * 1.15)
					vel3.x = v_xz.x
					vel3.z = v_xz.y
		position = pos3

	if is_wing_flying:
		var eff_vfx: VfxManager = vfx
		if eff_vfx == null and get_parent() != null:
			var pv: Variant = get_parent().get("vfx")
			if pv is VfxManager:
				eff_vfx = pv as VfxManager
		if eff_vfx != null:
			_wing_vfx_cd -= delta
			if _wing_vfx_cd <= 0.0:
				_wing_vfx_cd = 0.085
				var wing_col: Color = Color("#7ceeff") if equip_wing_tier == 1 else Color("#ffe066")
				eff_vfx.spawn_burst(pos3 + Vector3(0.0, 0.55, 0.0), wing_col, 2, 2.4, true)
	else:
		_wing_vfx_cd = 0.0

	# Evaluate animation column (0..3 idle, 4..9 walk, 10..15 attack)
	var col: int = 0
	var attack_u: float = 0.0
	if attack_timer > 0.0:
		attack_timer = maxf(0.0, attack_timer - delta)
		var u: float = clampf(1.0 - (attack_timer / attack_duration), 0.0, 0.999)
		attack_u = u
		col = 10 + int(floor(u * 6.0))
		if slash_vfx.visible:
			var slash_frame: float = floor(clampf(u * 6.0, 0.0, 5.99))
			slash_mat.set_shader_parameter("col_idx", slash_frame)
			slash_vfx.rotation = Vector3(deg_to_rad(62.0), visual.facing_yaw, 0.0)
			slash_vfx.position = Vector3(sin(visual.facing_yaw) * 0.78, 0.84, cos(visual.facing_yaw) * 0.78)
			if attack_timer <= 0.0:
				slash_vfx.visible = false
		if visual.aura_light != null:
			visual.aura_light.light_energy = 2.4 * sin(u * PI) + 0.95
	elif anim_state == "walk":
		slash_vfx.visible = false
		col = 4 + (int(floor(anim_time * 10.5)) % 6)
		if visual.aura_light != null:
			visual.aura_light.light_energy = 1.0 + 0.15 * sin(anim_time * 8.0)
	else:
		slash_vfx.visible = false
		col = int(floor(anim_time * 3.2)) % 4
		if visual.aura_light != null:
			visual.aura_light.light_energy = 0.95 + 0.14 * sin(anim_time * 3.5)

	if visual.aura_light != null:
		var fwd_v := Vector3(sin(visual.facing_yaw), 0.0, cos(visual.facing_yaw))
		var left_v := Vector3(cos(visual.facing_yaw), 0.0, -sin(visual.facing_yaw))
		visual.aura_light.position = left_v * 0.30 + fwd_v * 0.20 + Vector3(0.0, 0.54, 0.0)

	visual.contact_shadow.visible = on_floor
	if visual.sprite_quad != null:
		if transform_pop > 0.001:
			var s_pop: float = sin(transform_pop * PI) * 0.12
			visual.sprite_quad.scale = Vector3(1.0 - s_pop * 0.45, 1.0 + s_pop, 1.0)
		else:
			visual.sprite_quad.scale = Vector3.ONE
	var eff_flash: float = maxf(hit_flash, transform_pop * 0.65)
	var row: int = visual.update_billboard(cam, sun_dir, col, eff_flash, 2.2, 1.05)
	if held_rig != null and visual.sprite_quad != null:
		var q_rot: Vector3 = visual.sprite_quad.global_rotation
		held_rig.update_third_person(
			get_selected_item_id(),
			hero_skin,
			row,
			q_rot.y,
			q_rot.x,
			anim_state,
			anim_time,
			attack_u,
			eff_flash,
			visual.sprite_quad.position.y,
			aim_pitch_deg
		)
	_update_wings_visual(cam, sun_dir, row, eff_flash, delta)
	_update_hat_propeller_visual(delta, cam, sun_dir, col, eff_flash)
	_update_cc_visual(delta, cam)


func boost_hat_propeller(dur: float = 0.90) -> void:
	_hat_prop_boost_timer = maxf(_hat_prop_boost_timer, dur)
	_hat_prop_ang_vel = maxf(_hat_prop_ang_vel, 26.0)


func _init_hat_propeller_visual() -> void:
	var char_shader: Shader = load("res://shaders/char_2d3d_pbr.gdshader") as Shader
	var qm := QuadMesh.new()
	qm.size = Vector2(2.0, 2.0)

	_hat_prop_mat = ShaderMaterial.new()
	_hat_prop_mat.shader = char_shader
	_hat_prop_shadow_mat = ShaderMaterial.new()
	_hat_prop_shadow_mat.shader = char_shader

	var p_alb: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_albedo.png")
	var p_nrm: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_normal.png")
	var p_emi: Texture2D = AssetLoader.load_png("res://assets/characters/prop_hat_propeller_emissive.png")
	for mat in [_hat_prop_mat, _hat_prop_shadow_mat]:
		mat.set_shader_parameter("albedo_sheet", p_alb)
		mat.set_shader_parameter("normal_sheet", p_nrm)
		mat.set_shader_parameter("emissive_sheet", p_emi)
		mat.set_shader_parameter("hframes", 8.0)
		mat.set_shader_parameter("vframes", 3.0)
		mat.set_shader_parameter("col_idx", 0.0)
		mat.set_shader_parameter("row_idx", 0.0)
		mat.set_shader_parameter("normal_strength", 1.05)
		mat.set_shader_parameter("emissive_energy", 1.6)
		mat.set_shader_parameter("defeat_dissolve", 0.0)

	_hat_prop_quad = MeshInstance3D.new()
	_hat_prop_quad.name = "HatPropellerQuad"
	_hat_prop_quad.layers = 2
	_hat_prop_quad.mesh = qm
	_hat_prop_quad.rotation_order = EULER_ORDER_YXZ
	_hat_prop_quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_hat_prop_quad.material_override = _hat_prop_mat
	_hat_prop_quad.visible = false
	add_child(_hat_prop_quad)

	_hat_prop_shadow = MeshInstance3D.new()
	_hat_prop_shadow.name = "HatPropellerShadow"
	_hat_prop_shadow.mesh = qm
	_hat_prop_shadow.rotation_order = EULER_ORDER_YXZ
	_hat_prop_shadow.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	_hat_prop_shadow.material_override = _hat_prop_shadow_mat
	_hat_prop_shadow.visible = false
	add_child(_hat_prop_shadow)


func _apply_hat_propeller_textures(skin_id: String) -> void:
	if _hat_prop_mat == null or _hat_prop_skin == skin_id:
		return
	var prefix: String = "res://assets/characters/prop_hat_propeller_hamster" if skin_id == "hero_propeller_hamster" else "res://assets/characters/prop_hat_propeller"
	var p_alb: Texture2D = AssetLoader.load_png(prefix + "_albedo.png")
	var p_nrm: Texture2D = AssetLoader.load_png(prefix + "_normal.png")
	var p_emi: Texture2D = AssetLoader.load_png(prefix + "_emissive.png")
	for mat in [_hat_prop_mat, _hat_prop_shadow_mat]:
		if mat != null:
			mat.set_shader_parameter("albedo_sheet", p_alb)
			mat.set_shader_parameter("normal_sheet", p_nrm)
			mat.set_shader_parameter("emissive_sheet", p_emi)
	_hat_prop_skin = skin_id


func _update_hat_propeller_visual(delta: float, cam: Camera3D, sun_dir: Vector3, anim_col: int, eff_flash: float) -> void:
	if _hat_prop_quad == null or _hat_prop_mat == null:
		return
	var active: bool = (hero_skin == "hero_lollipop_kid" or hero_skin == "hero_propeller_hamster") and visible and (visual != null and visual.visible)
	_hat_prop_quad.visible = active
	if _hat_prop_shadow != null:
		_hat_prop_shadow.visible = active
	if not active:
		_hat_prop_ang_vel = 0.0
		_hat_prop_boost_timer = 0.0
		return
	_apply_hat_propeller_textures(hero_skin)

	var dt: float = maxf(0.0, delta)
	_hat_prop_boost_timer = maxf(0.0, _hat_prop_boost_timer - dt)
	var move_spd_3d: float = Vector3(vel3.x, vel3.y * 0.65, vel3.z).length()
	var is_moving_now: bool = (move_spd_3d > 0.20) or is_wing_flying or is_wing_gliding or (dash_timer > 0.0) or (_hat_prop_boost_timer > 0.0) or qa_force_propeller_spin
	if is_moving_now:
		var spd_ref: float = maxf(move_spd_3d, 6.8 if (qa_force_propeller_spin or _hat_prop_boost_timer > 0.0) else 0.0)
		var target_spin: float = clampf(10.0 + spd_ref * 2.4, 11.0, 32.0)
		_hat_prop_ang_vel = move_toward(_hat_prop_ang_vel, target_spin, 48.0 * dt)
	else:
		# Decelerate smoothly to complete standstill whenever the player stops moving!
		_hat_prop_ang_vel = move_toward(_hat_prop_ang_vel, 0.0, 28.0 * dt)

	_hat_prop_phase = fposmod(_hat_prop_phase + _hat_prop_ang_vel * dt, 8.0)

	var bob_px: float = HAT_PROP_COL_BOB_PX[clampi(anim_col, 0, HAT_PROP_COL_BOB_PX.size() - 1)]
	var bob_m: float = bob_px / 32.0
	if visual != null and visual.sprite_quad != null:
		var qb: Basis = visual.sprite_quad.global_basis.orthonormalized()
		var sc_v: Vector3 = visual.sprite_quad.scale
		_hat_prop_quad.global_position = visual.sprite_quad.global_position + qb.y * (bob_m * sc_v.y) + qb.z * 0.008
		_hat_prop_quad.global_rotation = visual.sprite_quad.global_rotation
		_hat_prop_quad.scale = sc_v
	if _hat_prop_shadow != null and visual != null and visual.shadow_proxy != null:
		_hat_prop_shadow.global_position = visual.shadow_proxy.global_position + Vector3(0.0, bob_m, 0.0)
		_hat_prop_shadow.global_rotation = visual.shadow_proxy.global_rotation
		_hat_prop_shadow.scale = visual.shadow_proxy.scale

	var cam_yaw_now: float = visual.sprite_quad.global_rotation.y if (visual != null and visual.sprite_quad != null) else 0.0
	var yaw_phase_off: float = (wrapf(visual.facing_yaw - cam_yaw_now, -PI, PI) / PI) * 8.0 if visual != null else 0.0
	var prop_col: int = posmod(int(floor(_hat_prop_phase + yaw_phase_off)), 8)
	var pitch_row: int = clampi(visual.last_pitch_band if visual != null else 0, 0, 2)

	_hat_prop_mat.set_shader_parameter("col_idx", float(prop_col))
	_hat_prop_mat.set_shader_parameter("row_idx", float(pitch_row))
	_hat_prop_mat.set_shader_parameter("hit_flash", eff_flash)
	if _hat_prop_shadow_mat != null:
		_hat_prop_shadow_mat.set_shader_parameter("col_idx", float(prop_col))
		_hat_prop_shadow_mat.set_shader_parameter("row_idx", 0.0)


func export_state() -> Dictionary:
	return {
		"pos": [pos3.x, pos3.y, pos3.z],
		"facing_yaw": visual.facing_yaw if visual != null else 0.0,
		"hp": hp,
		"max_hp": max_hp,
		"mana": snappedf(mana, 0.1),
		"max_mana": max_mana,
		"defense": defense,
		"armor_equipped": armor_equipped,
		"unlocked_acc_slots": unlocked_acc_slots,
		"equipment": equipment.duplicate(true),
		"hero_skin": hero_skin,
		"selected_slot": selected_slot,
		"hotbar": hotbar.duplicate(true),
		"bag": bag.duplicate(true),
		"speed_mult": speed_mult,
		"jump_mult": jump_mult,
		"dmg_mult": dmg_mult,
		"god_mode": god_mode,
		"soul_level": soul_level,
		"soul_xp": soul_xp,
		"unspent_talents": unspent_talents,
		"talent_vit": talent_vit,
		"talent_atk": talent_atk,
		"talent_mob": talent_mob,
		"crystal_hearts_used": crystal_hearts_used,
		"worldtree_fruits_used": worldtree_fruits_used,
		"gold_coins": gold_coins,
		"weapon_enhance": weapon_enhance.duplicate(true),
		"weapon_prefix": weapon_prefix.duplicate(true),
		"reforge_pity": reforge_pity,
		"active_elixirs": active_elixirs.duplicate(true),
		"dungeon_progress": dungeon_progress.duplicate(true),
		"bestiary_kills": bestiary_kills.duplicate(true),
		"world_hardmode": world_hardmode,
		"reaper_souls": reaper_souls,
		"bard_melody_idx": bard_melody_idx,
		"bard_melody_timer": snappedf(bard_melody_timer, 0.1),
	}


func import_state(d: Dictionary) -> void:
	if d.has("pos") and d["pos"] is Array and (d["pos"] as Array).size() == 3:
		var pa: Array = d["pos"]
		pos3 = Vector3(float(pa[0]), float(pa[1]), float(pa[2]))
		position = pos3
	if d.has("facing_yaw") and visual != null:
		visual.facing_yaw = float(d["facing_yaw"])
	unlocked_acc_slots = clampi(int(d.get("unlocked_acc_slots", 6)), 3, 6)
	soul_level = clampi(int(d.get("soul_level", 1)), 1, 100)
	soul_xp = maxi(0, int(d.get("soul_xp", 0)))
	unspent_talents = maxi(0, int(d.get("unspent_talents", 0)))
	talent_vit = maxi(0, int(d.get("talent_vit", 0)))
	talent_atk = maxi(0, int(d.get("talent_atk", 0)))
	talent_mob = maxi(0, int(d.get("talent_mob", 0)))
	crystal_hearts_used = clampi(int(d.get("crystal_hearts_used", 0)), 0, 15)
	worldtree_fruits_used = clampi(int(d.get("worldtree_fruits_used", 0)), 0, 20)
	gold_coins = maxi(0, int(d.get("gold_coins", 350)))
	weapon_enhance.clear()
	if d.has("weapon_enhance") and d["weapon_enhance"] is Dictionary:
		var we_in: Dictionary = d["weapon_enhance"]
		for wk in we_in.keys():
			weapon_enhance[str(wk)] = clampi(int(we_in[wk]), 0, 10)
	weapon_prefix.clear()
	if d.has("weapon_prefix") and d["weapon_prefix"] is Dictionary:
		var wp_in: Dictionary = d["weapon_prefix"]
		for pk in wp_in.keys():
			weapon_prefix[str(pk)] = str(wp_in[pk])
	reforge_pity = maxi(0, int(d.get("reforge_pity", 0)))
	active_elixirs.clear()
	if d.has("active_elixirs") and d["active_elixirs"] is Dictionary:
		var ae_in: Dictionary = d["active_elixirs"]
		for ak in ae_in.keys():
			var t_val: float = float(ae_in[ak])
			if t_val > 0.0:
				active_elixirs[str(ak)] = t_val
	dungeon_progress.clear()
	if d.has("dungeon_progress") and d["dungeon_progress"] is Dictionary:
		var dp_in: Dictionary = d["dungeon_progress"]
		for dk in dp_in.keys():
			dungeon_progress[str(dk)] = clampi(int(dp_in[dk]), 0, 100)
	bestiary_kills.clear()
	if d.has("bestiary_kills") and d["bestiary_kills"] is Dictionary:
		var bk_in: Dictionary = d["bestiary_kills"]
		for bk in bk_in.keys():
			bestiary_kills[str(bk)] = maxi(0, int(bk_in[bk]))
	world_hardmode = bool(d.get("world_hardmode", false))
	reaper_souls = clampi(int(d.get("reaper_souls", 0)), 0, 5)
	bard_melody_idx = clampi(int(d.get("bard_melody_idx", -1)), -1, 2)
	bard_melody_timer = maxf(0.0, float(d.get("bard_melody_timer", 0.0)))
	if bard_melody_timer <= 0.0:
		bard_melody_idx = -1
	rogue_stealth = 1.0

	if d.has("equipment") and d["equipment"] is Dictionary:
		var eq_in: Dictionary = d["equipment"]
		for sk in ["head", "body", "legs", "acc_0", "acc_1", "acc_2", "acc_3", "acc_4", "acc_5", "vanity"]:
			equipment[sk] = str(eq_in.get(sk, ""))
		recalculate_equipment_stats(false)
	elif bool(d.get("armor_equipped", false)):
		equip_vanguard_armor()
	else:
		recalculate_equipment_stats(false)
	if d.has("hero_skin"):
		set_hero_skin(str(d["hero_skin"]))
	max_hp = int(d.get("max_hp", max_hp))
	hp = clampi(int(d.get("hp", hp)), 1, max_hp)
	max_mana = maxi(20, int(d.get("max_mana", max_mana)))
	mana = clampf(float(d.get("mana", mana)), 0.0, float(max_mana))
	defense = int(d.get("defense", defense))
	speed_mult = float(d.get("speed_mult", 1.0))
	jump_mult = float(d.get("jump_mult", 1.0))
	dmg_mult = float(d.get("dmg_mult", 1.0))
	god_mode = bool(d.get("god_mode", false))
	if d.has("hotbar") and d["hotbar"] is Array:
		var hb: Array = d["hotbar"]
		hotbar.clear()
		for i in range(9):
			if i < hb.size() and hb[i] is Dictionary:
				var slot_d: Dictionary = hb[i]
				hotbar.append({"id": str(slot_d.get("id", "")), "count": int(slot_d.get("count", 0))})
			else:
				hotbar.append({"id": "", "count": 0})
	if d.has("bag") and d["bag"] is Dictionary:
		bag.clear()
		var bd: Dictionary = d["bag"]
		for k in bd.keys():
			bag[str(k)] = int(bd[k])
	select_slot(int(d.get("selected_slot", 0)))
	cc_immune_timer = 0.0
	clear_all_cc(false)


func get_xp_to_next_level() -> int:
	if soul_level >= 100:
		return 0
	var creg: GDScript = _get_class_registry_script()
	if creg != null:
		if creg.has_method("xp_for_level"):
			return maxi(10, int(creg.call("xp_for_level", soul_level)))
		if creg.has_method("xp_for_next_level"):
			return maxi(10, int(creg.call("xp_for_next_level", soul_level)))
	return 60 + (soul_level - 1) * 32 + (soul_level * soul_level) / 4


func add_soul_xp(amount: int) -> int:
	if amount <= 0 or soul_level >= 100:
		if soul_level >= 100:
			soul_xp = 0
		return 0
	soul_xp += amount
	var gained: int = 0
	while soul_level < 100:
		var need: int = get_xp_to_next_level()
		if need <= 0 or soul_xp < need:
			break
		soul_xp -= need
		soul_level += 1
		unspent_talents += 1
		gained += 1
	if soul_level >= 100:
		soul_xp = 0
	if gained > 0:
		recalculate_equipment_stats(true)
		hp = mini(max_hp, hp + gained * 15)
		mana = minf(float(max_mana), mana + float(gained * 15))
	return gained


func spend_talent_point(branch: String) -> bool:
	if unspent_talents <= 0:
		return false
	match branch:
		"vit":
			talent_vit += 1
		"atk":
			talent_atk += 1
		"mob":
			talent_mob += 1
		_:
			return false
	unspent_talents -= 1
	recalculate_equipment_stats(true)
	return true


func get_weapon_power_mult(item_id: String) -> float:
	if item_id == "":
		return 1.0
	var enh: int = clampi(int(weapon_enhance.get(item_id, 0)), 0, 10)
	var enh_mult: float = 1.0 + float(enh) * 0.08
	var pfx_id: String = String(weapon_prefix.get(item_id, ""))
	if pfx_id == "":
		return enh_mult
	var pinfo: Dictionary = _lookup_prefix_info(pfx_id)
	if pinfo.has("dmg_mult"):
		var dm: float = float(pinfo["dmg_mult"])
		if dm >= 0.5:
			return enh_mult * dm
		return enh_mult + dm
	if pinfo.has("dmg_bonus"):
		return enh_mult + float(pinfo["dmg_bonus"])
	return enh_mult


func get_effective_cooldown(base_cd: float, item_id: String = "") -> float:
	var haste: float = equip_haste_bonus
	var pfx_cd_mult: float = 1.0
	if item_id != "":
		var pfx_id: String = String(weapon_prefix.get(item_id, ""))
		if pfx_id != "":
			var pinfo: Dictionary = _lookup_prefix_info(pfx_id)
			if pinfo.has("haste_add"):
				haste += float(pinfo["haste_add"])
			if pinfo.has("cd_mult"):
				pfx_cd_mult = clampf(float(pinfo["cd_mult"]), 0.60, 1.40)
			elif pinfo.has("spd_mult"):
				pfx_cd_mult = 1.0 / maxf(0.5, float(pinfo["spd_mult"]))
			elif pinfo.has("speed_bonus"):
				pfx_cd_mult = 1.0 / maxf(0.5, 1.0 + float(pinfo["speed_bonus"]))
	return maxf(0.08, base_cd * (1.0 - clampf(haste, 0.0, 0.40)) * pfx_cd_mult)


func trigger_bard_melody(idx: int = -1, duration: float = 8.0) -> int:
	var next_idx: int = clampi(idx, 0, 2) if idx >= 0 else ((bard_melody_idx + 1) % 3)
	bard_melody_idx = next_idx
	bard_melody_timer = maxf(bard_melody_timer, duration)
	recalculate_equipment_stats(false)
	return bard_melody_idx


func apply_elixir(elixir_id: String, duration: float = 90.0) -> void:
	if elixir_id == "" or duration <= 0.0:
		return
	active_elixirs[elixir_id] = maxf(float(active_elixirs.get(elixir_id, 0.0)), duration)
	recalculate_equipment_stats(false)


func grant_class_trial_kit(class_id: String) -> String:
	var cid: String = class_id.strip_edges().to_lower()
	match cid:
		"warrior", "vanguard", "solar_vanguard":
			cid = "melee"
		"arcanist":
			cid = "mage"
		"assassin":
			cid = "rogue"
		"chronomancer":
			cid = "chrono"

	var kit: Dictionary = _lookup_class_kit(cid)
	if kit.is_empty():
		return "Không tìm thấy bộ thử nghiệm cho hệ: " + class_id

	var weps: Array = kit.get("weapons", []) if (kit.get("weapons") is Array) else []
	if not weps.is_empty():
		var primary_w: String = String(weps[0])
		if primary_w != "":
			var prev_slot0: Dictionary = hotbar[0]
			var prev0_id: String = String(prev_slot0.get("id", ""))
			var prev0_cnt: int = int(prev_slot0.get("count", 0))
			if prev0_id != "" and prev0_cnt > 0 and prev0_id != primary_w:
				add_to_bag(prev0_id, prev0_cnt)
			# Remove duplicate copy from bag or other hotbar slots if already owned
			if bag.has(primary_w):
				bag.erase(primary_w)
			for hi in range(1, hotbar.size()):
				if String(hotbar[hi].get("id", "")) == primary_w:
					hotbar[hi] = {"id": "", "count": 0}
			hotbar[0] = {"id": primary_w, "count": 1}
			select_slot(0)
		for wi in range(1, weps.size()):
			var extra_w: String = String(weps[wi])
			if extra_w != "" and count_item(extra_w) <= 0:
				add_item(extra_w, 1)

	var armor_arr: Array = kit.get("armor", []) if (kit.get("armor") is Array) else []
	for a_item in armor_arr:
		var aid: String = String(a_item)
		if aid != "" and GameData.ITEMS.has(aid):
			equip_item(aid, false)

	var emblem_id: String = String(kit.get("emblem", ""))
	if emblem_id != "" and GameData.ITEMS.has(emblem_id):
		var already_has: bool = false
		for ak in get_unlocked_acc_slots():
			if String(equipment.get(ak, "")) == emblem_id:
				already_has = true
				break
		if not already_has:
			equip_item(emblem_id, false)

	recalculate_equipment_stats(true)
	hp = max_hp
	mana = float(max_mana)
	var lbl: String = String(kit.get("label", cid))
	if set_bonus_title != "":
		return "★ Đã trang bị " + lbl + " · " + set_bonus_title
	return "★ Đã trang bị " + lbl


static func _load_optional_script(class_id: String, candidate_paths: Array[String]) -> GDScript:
	for p in candidate_paths:
		if FileAccess.file_exists(ProjectSettings.globalize_path(p)) or ResourceLoader.exists(p):
			var res: Resource = load(p)
			if res is GDScript:
				return res as GDScript
	for entry in ProjectSettings.get_global_class_list():
		if entry is Dictionary and String((entry as Dictionary).get("class", "")) == class_id:
			var cp: String = String((entry as Dictionary).get("path", ""))
			if cp != "" and (FileAccess.file_exists(ProjectSettings.globalize_path(cp)) or ResourceLoader.exists(cp)):
				var res2: Resource = load(cp)
				if res2 is GDScript:
					return res2 as GDScript
	return null


func _get_class_registry_script() -> GDScript:
	if not _class_registry_checked:
		_class_registry_checked = true
		_class_registry_script = _load_optional_script(
			"ClassRegistry",
			[
				"res://scripts/core/class_registry.gd",
				"res://scripts/combat/class_registry.gd",
			]
		)
	return _class_registry_script


func _lookup_prefix_info(pfx_id: String) -> Dictionary:
	var creg: GDScript = _get_class_registry_script()
	if creg != null:
		if creg.has_method("get_prefix_info"):
			var r0: Variant = creg.call("get_prefix_info", pfx_id)
			if r0 is Dictionary and not (r0 as Dictionary).is_empty():
				return r0 as Dictionary
		if creg.has_method("get_prefix"):
			var r1: Variant = creg.call("get_prefix", pfx_id)
			if r1 is Dictionary and not (r1 as Dictionary).is_empty():
				return r1 as Dictionary
		if creg.has_method("get_prefix_data"):
			var r2: Variant = creg.call("get_prefix_data", pfx_id)
			if r2 is Dictionary and not (r2 as Dictionary).is_empty():
				return r2 as Dictionary
		var pdict: Variant = creg.get("PREFIXES")
		if pdict is Dictionary and (pdict as Dictionary).has(pfx_id):
			var p_entry: Variant = (pdict as Dictionary)[pfx_id]
			if p_entry is Dictionary:
				return p_entry as Dictionary
	if DEFAULT_PREFIXES.has(pfx_id):
		return DEFAULT_PREFIXES[pfx_id]
	return {}


func _lookup_class_kit(cid: String) -> Dictionary:
	var creg: GDScript = _get_class_registry_script()
	if creg != null:
		var reg_cid: String = "chronomancer" if cid == "chrono" else cid
		if creg.has_method("get_class_info"):
			var ci: Variant = creg.call("get_class_info", reg_cid)
			if ci is Dictionary and (ci as Dictionary).has("trial_kit"):
				var cd: Dictionary = ci as Dictionary
				var tk: Variant = cd["trial_kit"]
				if tk is Dictionary:
					var tkd: Dictionary = tk as Dictionary
					var w_list: Array = []
					var primary_w: String = String(tkd.get("weapon", ""))
					if primary_w != "":
						w_list.append(primary_w)
					if cd.get("weapons") is Array:
						for w_extra in (cd["weapons"] as Array):
							var ws: String = String(w_extra)
							if ws != "" and not w_list.has(ws):
								w_list.append(ws)
					var a_list: Array = []
					for slot_n in ["head", "body", "legs"]:
						var ap: String = String(tkd.get(slot_n, ""))
						if ap != "":
							a_list.append(ap)
					return {
						"label": String(cd.get("name", reg_cid)),
						"weapons": w_list,
						"armor": a_list,
						"emblem": String(tkd.get("accessory", cd.get("emblem", ""))),
					}
		if creg.has_method("get_trial_kit"):
			var k1: Variant = creg.call("get_trial_kit", reg_cid)
			if k1 is Dictionary and not (k1 as Dictionary).is_empty():
				return k1 as Dictionary
		if creg.has_method("get_class_kit"):
			var k2: Variant = creg.call("get_class_kit", reg_cid)
			if k2 is Dictionary and not (k2 as Dictionary).is_empty():
				return k2 as Dictionary
	if CLASS_TRIAL_KITS.has(cid):
		return CLASS_TRIAL_KITS[cid]
	return {}


func _init_wings_visual() -> void:
	var w_sc: GDScript = _load_optional_script(
		"Wings2D3DVisual",
		[
			"res://scripts/entities/wings_2d3d_visual.gd",
			"res://scripts/vfx/wings_2d3d_visual.gd",
			"res://scripts/combat/wings_2d3d_visual.gd",
		]
	)
	if w_sc == null:
		return
	var inst: Variant = w_sc.new()
	if not (inst is Node3D):
		return
	wings_visual = inst as Node3D
	add_child(wings_visual)
	_wings_update_args.clear()
	for m in wings_visual.get_method_list():
		if not (m is Dictionary):
			continue
		var md: Dictionary = m as Dictionary
		var m_name: String = String(md.get("name", ""))
		if m_name == "setup":
			var s_args: Array = md.get("args", []) if (md.get("args") is Array) else []
			if s_args.is_empty():
				wings_visual.call("setup")
			elif s_args.size() == 1:
				wings_visual.call("setup", equip_wing_tier)
		elif m_name == "update_wings":
			var u_args: Array = md.get("args", []) if (md.get("args") is Array) else []
			for a in u_args:
				if a is Dictionary:
					_wings_update_args.append(a as Dictionary)
	wings_visual.visible = (equip_wing_tier > 0)


func _update_wings_visual(cam: Camera3D, sun_dir: Vector3, row: int, eff_flash: float, delta: float) -> void:
	if wings_visual == null:
		return
	var vis_ok: bool = (equip_wing_tier > 0) and (visual == null or visual.sprite_quad == null or visual.sprite_quad.visible)
	if not vis_ok and not _last_wings_visible:
		wings_visual.visible = false
		return
	_last_wings_visible = vis_ok
	if not wings_visual.has_method("update_wings"):
		wings_visual.visible = vis_ok
		return
	var call_args: Array = []
	var q_y: float = visual.sprite_quad.position.y if (visual != null and visual.sprite_quad != null) else 0.71875
	var f_yaw: float = visual.facing_yaw if visual != null else 0.0
	var c_yaw: float = visual.sprite_quad.global_rotation.y if (visual != null and visual.sprite_quad != null) else 0.0
	var f_ratio: float = (wing_flight_left / wing_flight_max) if wing_flight_max > 0.0 else 0.0
	for ad in _wings_update_args:
		var aname: String = String(ad.get("name", "")).to_lower()
		var atype: int = int(ad.get("type", TYPE_NIL))
		if aname.contains("tier"):
			call_args.append(equip_wing_tier)
		elif aname.contains("fly"):
			call_args.append(is_wing_flying)
		elif aname.contains("glid"):
			call_args.append(is_wing_gliding)
		elif aname == "cam" or aname == "camera" or aname.contains("cam_node"):
			call_args.append(cam)
		elif aname.contains("sun"):
			call_args.append(sun_dir)
		elif aname.contains("cam_yaw") or aname == "q_yaw":
			call_args.append(c_yaw)
		elif aname.contains("yaw"):
			call_args.append(f_yaw)
		elif aname.contains("row"):
			call_args.append(row)
		elif aname == "time" or aname == "t" or aname.contains("anim_time") or aname.contains("time_acc"):
			call_args.append(anim_time)
		elif aname.contains("vel"):
			call_args.append(vel3)
		elif aname.contains("quad_y") or aname.contains("y_off") or aname.contains("height"):
			call_args.append(q_y)
		elif aname.contains("skin"):
			call_args.append(hero_skin)
		elif aname.contains("floor") or aname.contains("ground"):
			call_args.append(on_floor)
		elif aname.contains("ratio") or aname.contains("fuel"):
			call_args.append(f_ratio)
		elif aname.contains("flash"):
			call_args.append(eff_flash)
		elif aname == "delta" or aname == "dt":
			call_args.append(delta)
		elif atype == TYPE_OBJECT:
			call_args.append(cam)
		elif atype == TYPE_VECTOR3:
			call_args.append(sun_dir)
		elif atype == TYPE_INT:
			call_args.append(equip_wing_tier)
		elif atype == TYPE_BOOL:
			call_args.append(is_wing_flying)
		elif atype == TYPE_FLOAT:
			call_args.append(anim_time)
		elif atype == TYPE_STRING:
			call_args.append(hero_skin)
		else:
			call_args.append(null)
	wings_visual.callv("update_wings", call_args)
	wings_visual.visible = vis_ok


func _ensure_cc_textures() -> void:
	if _cc_alb == null:
		_cc_alb = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_cc_albedo.png")
	if _cc_nrm == null:
		_cc_nrm = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_cc_normal.png")
	if _cc_emi == null:
		_cc_emi = AssetLoader.load_png("res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_cc_emissive.png")
	if _cc_sprite_mat != null:
		if _cc_alb != null:
			_cc_sprite_mat.set_shader_parameter("albedo_sheet", _cc_alb)
		if _cc_nrm != null:
			_cc_sprite_mat.set_shader_parameter("normal_sheet", _cc_nrm)
		if _cc_emi != null:
			_cc_sprite_mat.set_shader_parameter("emissive_sheet", _cc_emi)


func _init_cc_visual() -> void:
	_cc_visual_root = Node3D.new()
	_cc_visual_root.position = Vector3.ZERO
	_cc_visual_root.visible = false
	add_child(_cc_visual_root)

	var sprite_sh: Shader = load("res://shaders/vfx_2d3d_sprite.gdshader") as Shader
	var qm := QuadMesh.new()
	qm.size = Vector2(1.0, 1.0)
	_cc_sprite_mat = ShaderMaterial.new()
	if sprite_sh != null:
		_cc_sprite_mat.shader = sprite_sh
	_cc_sprite_mat.set_shader_parameter("hframes", 4.0)
	_cc_sprite_mat.set_shader_parameter("vframes", 6.0)
	_cc_sprite_mat.set_shader_parameter("col_idx", 0.0)
	_cc_sprite_mat.set_shader_parameter("row_idx", 2.0)
	_cc_sprite_mat.set_shader_parameter("tint", Color(1.0, 1.0, 1.0, 1.0))
	_cc_sprite_mat.set_shader_parameter("emissive_tint", Color(1.0, 1.0, 1.0, 1.0))
	_cc_sprite_mat.set_shader_parameter("emissive_energy", 1.60)
	_cc_sprite_mat.set_shader_parameter("normal_strength", 1.0)
	_ensure_cc_textures()

	_cc_sprite = MeshInstance3D.new()
	_cc_sprite.layers = 2
	_cc_sprite.mesh = qm
	_cc_sprite.material_override = _cc_sprite_mat
	_cc_sprite.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_cc_visual_root.add_child(_cc_sprite)


func _get_cc_meta(p_type: String) -> Dictionary:
	match p_type:
		"abyssal_shackle":
			return {
				"pop": "⛓ BỊ XIỀNG XÍCH!",
				"label": "⛓ BỊ XIỀNG XÍCH HƯ VÔ",
				"color": Color("#d254ff"),
			}
		"chrono_stasis":
			return {
				"pop": "⏳ NGƯNG ĐỌNG!",
				"label": "⏳ NGƯNG ĐỌNG THỜI KHÔNG",
				"color": Color("#74f2ff"),
			}
		"nightmare_fear":
			return {
				"pop": "👁 HOẢNG LOẠN ĐẢO PHÍM!",
				"label": "👁 HOẢNG LOẠN ĐẢO PHÍM",
				"color": Color("#ff4a8d"),
			}
		"gravity_crush":
			return {
				"pop": "⬇ TRỌNG TRƯỜNG ĐÈ BẸP!",
				"label": "⬇ TRỌNG TRƯỜNG ĐÈ BẸP",
				"color": Color("#ffb84d"),
			}
		_:
			return {
				"pop": "",
				"label": "",
				"color": Color.WHITE,
			}


func _resolve_vfx_ref(vfx: VfxManager) -> VfxManager:
	if vfx != null:
		return vfx
	if get_parent() != null:
		var pv: Variant = get_parent().get("vfx")
		if pv is VfxManager:
			return pv as VfxManager
	return null


func _update_cc_visual(_delta: float, cam: Camera3D = null) -> void:
	if _cc_visual_root == null:
		return
	if cc_timer <= 0.0 or cc_type == "":
		_cc_visual_root.visible = false
		return
	var fp_hidden: bool = (visual != null and visual.sprite_quad != null and not visual.sprite_quad.visible)
	if fp_hidden:
		_cc_visual_root.visible = false
		return
	if _cc_alb == null or _cc_nrm == null or _cc_emi == null:
		_ensure_cc_textures()

	_cc_visual_root.visible = true
	var meta: Dictionary = _get_cc_meta(cc_type)
	var col: Color = meta.get("color", Color("#d254ff"))
	var row_i: float = 2.0
	var pos_y: float = 0.88
	var cc_sc: float = 1.85
	match cc_type:
		"abyssal_shackle":
			row_i = 2.0
			pos_y = 0.88
			cc_sc = 1.85
		"chrono_stasis":
			row_i = 3.0
			pos_y = 0.96
			cc_sc = 2.25
		"nightmare_fear":
			row_i = 4.0
			pos_y = 2.05
			cc_sc = 1.55
		"gravity_crush":
			row_i = 5.0
			pos_y = 1.60
			cc_sc = 1.95

	var col_i: float = floor(fmod(anim_time * 9.0, 4.0))
	var pulse: float = 0.85 + 0.22 * absf(sin(anim_time * 14.0))
	if _cc_sprite_mat != null:
		_cc_sprite_mat.set_shader_parameter("row_idx", row_i)
		_cc_sprite_mat.set_shader_parameter("col_idx", col_i)
		_cc_sprite_mat.set_shader_parameter("tint", Color.WHITE.lerp(col, 0.20))
		_cc_sprite_mat.set_shader_parameter("emissive_tint", Color.WHITE.lerp(col, 0.45))
		_cc_sprite_mat.set_shader_parameter("emissive_energy", 1.48 + 0.42 * pulse)

	if _cc_sprite != null:
		var eff_cam: Camera3D = cam
		if eff_cam == null and is_inside_tree() and get_viewport() != null:
			eff_cam = get_viewport().get_camera_3d()
		if is_inside_tree() and eff_cam != null and is_instance_valid(eff_cam):
			var target_world: Vector3 = global_position + Vector3(0.0, pos_y, 0.0)
			var to_c: Vector3 = eff_cam.global_position - target_world
			var dir_c: Vector3 = to_c.normalized() if to_c.length_squared() > 0.0001 else Vector3.BACK
			_cc_sprite.global_position = target_world + dir_c * 0.24
			_cc_sprite.global_basis = eff_cam.global_basis
		else:
			_cc_sprite.position = Vector3(0.0, pos_y, 0.24)
		_cc_sprite.scale = Vector3.ONE * cc_sc


func apply_boss_cc(
	p_type: String,
	duration: float,
	anchor_pos: Vector3 = Vector3.ZERO,
	vfx: VfxManager = null,
	audio: AudioManager = null
) -> bool:
	if p_type == "" or god_mode or cc_immune_timer > 0.0 or dash_timer > 0.04:
		return false
	cc_type = p_type
	cc_timer = clampf(duration, 0.4, 4.0)
	cc_max_dur = cc_timer
	cc_anchor_pos = anchor_pos
	cc_struggle_taps = 0
	if p_type == "abyssal_shackle" or p_type == "gravity_crush" or p_type == "chrono_stasis":
		is_wing_flying = false
		is_wing_gliding = false
		dash_timer = 0.0
	if p_type == "gravity_crush":
		vel3.y = minf(vel3.y, -21.0)
	var meta: Dictionary = _get_cc_meta(p_type)
	var col: Color = meta.get("color", Color("#d254ff"))
	var pop_txt: String = String(meta.get("pop", ""))
	var eff_vfx: VfxManager = _resolve_vfx_ref(vfx)
	if eff_vfx != null:
		if pop_txt != "":
			eff_vfx.spawn_floating_text(pos3 + Vector3(0.0, 2.05, 0.0), pop_txt, col, 1.15)
		eff_vfx.spawn_burst(pos3 + Vector3(0.0, 0.90, 0.0), col, 10, 5.4, true)
	if audio != null:
		audio.play_sfx("hurt", 0.14, -7.0)
	_update_cc_visual(0.0)
	return true


func struggle_break_cc(vfx: VfxManager = null, audio: AudioManager = null) -> bool:
	if cc_timer <= 0.0 or cc_type == "":
		return false
	var meta: Dictionary = _get_cc_meta(cc_type)
	var col: Color = meta.get("color", Color("#d254ff"))
	cc_struggle_taps += 1
	cc_timer = maxf(0.0, cc_timer - 0.42)
	var eff_vfx: VfxManager = _resolve_vfx_ref(vfx)
	if eff_vfx != null:
		eff_vfx.spawn_burst(pos3 + Vector3(0.0, 0.85, 0.0), col, 5, 4.4, true)
	if cc_timer <= 0.0:
		clear_all_cc(true)
		if eff_vfx != null:
			eff_vfx.spawn_floating_text(pos3 + Vector3(0.0, 2.10, 0.0), "⚡ PHÁ VỠ KHỐNG CHẾ!", Color("#88ffaa"), 1.15)
			eff_vfx.spawn_burst(pos3 + Vector3(0.0, 0.90, 0.0), Color("#88ffaa"), 12, 6.0, true)
		if audio != null:
			audio.play_sfx("craft", 0.12, -5.5)
		return true
	return false


func clear_all_cc(grant_immunity: bool = false) -> void:
	cc_type = ""
	cc_timer = 0.0
	cc_max_dur = 0.0
	cc_struggle_taps = 0
	cc_anchor_pos = Vector3.ZERO
	if grant_immunity:
		cc_immune_timer = 2.4
	if _cc_visual_root != null:
		_cc_visual_root.visible = false


func get_active_cc_hud_info() -> Dictionary:
	if cc_timer <= 0.0 or cc_type == "":
		return {
			"active": false,
			"type": "",
			"label": "",
			"hint": "",
			"remaining": 0.0,
			"ratio": 0.0,
			"color": Color.WHITE,
		}
	var meta: Dictionary = _get_cc_meta(cc_type)
	return {
		"active": true,
		"type": cc_type,
		"label": String(meta.get("label", cc_type)),
		"hint": "Nhấn liên tục [SPACE / A / D] để vùng thoát!",
		"remaining": cc_timer,
		"ratio": clampf(cc_timer / maxf(0.01, cc_max_dur), 0.0, 1.0),
		"color": meta.get("color", Color("#d254ff")),
	}
