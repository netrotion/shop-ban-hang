class_name HeldItem2D3D
extends Node3D

## True 2D3D Pixel-PBR Multi-Angle & 4-Posture Held Tool / Arm-Carry Rig (Godot 4.4 Forward+)
## Renders a synchronized 3-layer depth sandwich for ALL 47 items & ALL 8 playable hero skins across:
##   - 4 Hold/Carry Postures (8 hand cols):
##       * "tool"   (Cols 0, 1): Diagonal Combat / Mining Grip (Swords & Pickaxes) + live aim elevation
##       * "raised" (Cols 2, 3): Bent-Elbow High Lantern / Staff / Wand Hold (Torch, Starlight Staff, Hero Wands)
##       * "carry"  (Cols 4, 5): 1-Hand Open-Palm / Paw-Pad Cradle (Potions, Ores, Crystals, Bars, Accessories)
##       * "heavy"  (Cols 6, 7): 2-Hand / Chest-Brace Heavy Carry (Wood, Stone, Workbench, Furnace, Armor Plates)
##   - 24 Third-Person Viewing Angles (8 skins x 3 Pitch Bands [+8.5, +28, -16] x 5 Canonical Yaw Slots = 120 rows)
##     with authentic Dorsal Layer Swap on 3/4 BACK & BACK views + 4-Angle 3D Item Projections (8x24)!
##   - 3 First-Person Camera Pitch Bands (8 skins x 3 = 24 rows), incl. Two-Handed Heavy Carry!

const HELD_ATLAS_COLS: int = 8
const HELD_BASE_ROWS: int = 6
const HELD_ATLAS_ROWS: int = 24       # 4 3D Angle Bands x 6 Base Item Rows (DroppedItem uses Band 0: rows 0..5!)
const EXT_ATLAS_COLS: int = 12
const EXT_BASE_ROWS: int = 7
const EXT_ATLAS_ROWS: int = 28        # 4 3D Angle Bands x 7 Base Rows (84 slots, 0..72 used!)
const HAND_ATLAS_COLS: int = 8        # 4 Hold Postures x 2 Depth Layers (Back, Front)
const TP_HAND_ROWS: int = 165         # 11 skins x 3 pitch bands x 5 canonical yaw slots
const FP_HAND_ROWS: int = 33          # 11 skins x 3 FP camera pitch bands (Level, Look Down, Look Up)

const ITEM_MAP: Dictionary = {
	# Row 0 (0..7): Shafted tools, weapons, staff & handheld torch (grip pivot px (24, 36))
	"pickaxe_copper": {"idx": 0, "style": "tool"},
	"pickaxe_iron": {"idx": 1, "style": "tool"},
	"pickaxe_aether": {"idx": 2, "style": "tool"},
	"sword_explorer": {"idx": 3, "style": "tool"},
	"sword_rune": {"idx": 4, "style": "tool"},
	"sword_bloodmoon": {"idx": 5, "style": "tool"},
	"staff_starlight": {"idx": 6, "style": "raised"},
	"item_torch": {"idx": 7, "style": "raised"},
	# Row 1 (8..15): Hero wands/charms, armor & stations
	"skin_chiikawa": {"idx": 8, "style": "raised"},
	"skin_usagi": {"idx": 9, "style": "raised"},
	"skin_unicorn": {"idx": 10, "style": "raised"},
	"skin_purin": {"idx": 11, "style": "carry"},
	"skin_hachiware": {"idx": 12, "style": "carry"},
	"armor_vanguard": {"idx": 13, "style": "heavy"},
	"item_workbench": {"idx": 14, "style": "heavy"},
	"item_furnace": {"idx": 15, "style": "heavy"},
	# Row 2 (16..23): Structures, consumables, summon & raw materials
	"item_brick": {"idx": 16, "style": "heavy"},
	"item_potion_heal": {"idx": 17, "style": "carry"},
	"item_boss_idol": {"idx": 18, "style": "carry"},
	"item_wood": {"idx": 19, "style": "heavy"},
	"item_stone": {"idx": 20, "style": "heavy"},
	"item_gel": {"idx": 21, "style": "carry"},
	"item_lens": {"idx": 22, "style": "carry"},
	"item_ore_copper": {"idx": 23, "style": "carry"},
	# Row 3 (24..31): Ores, crystals, smelted bars, boss core & mana potion
	"item_ore_iron": {"idx": 24, "style": "carry"},
	"item_ore_crimson": {"idx": 25, "style": "carry"},
	"item_crystal_aether": {"idx": 26, "style": "carry"},
	"item_bar_copper": {"idx": 27, "style": "carry"},
	"item_bar_iron": {"idx": 28, "style": "carry"},
	"item_bar_aether": {"idx": 29, "style": "carry"},
	"item_core_crimson": {"idx": 30, "style": "carry"},
	"item_potion_mana": {"idx": 31, "style": "carry"},
	# Row 4 (32..39): 3-Piece Armor Sets (Copper Explorer, Dragonblood Vanguard, Aether Starlight)
	"helm_copper": {"idx": 32, "style": "carry"},
	"chest_copper": {"idx": 33, "style": "heavy"},
	"greaves_copper": {"idx": 34, "style": "carry"},
	"helm_vanguard": {"idx": 35, "style": "carry"},
	"greaves_vanguard": {"idx": 36, "style": "carry"},
	"helm_aether": {"idx": 37, "style": "carry"},
	"chest_aether": {"idx": 38, "style": "heavy"},
	"greaves_aether": {"idx": 39, "style": "carry"},
	# Row 5 (40..46): 5 Playable Accessories + Placeable Picture Banner Frame + Eggplant Courage Vanity
	"acc_hermes_boots": {"idx": 40, "style": "carry"},
	"acc_cloud_bottle": {"idx": 41, "style": "carry"},
	"acc_dash_shield": {"idx": 42, "style": "heavy"},
	"acc_mana_flower": {"idx": 43, "style": "carry"},
	"acc_warrior_emblem": {"idx": 44, "style": "carry"},
	"item_banner_frame": {"idx": 45, "style": "heavy"},
	"skin_courage_eggplant": {"idx": 46, "style": "carry"},
	"summon_terraprisma": {"idx": 47, "style": "raised"},
}

const EXT_ITEM_MAP: Dictionary = {
	# Row 0 (0..11): 12 Campaign Weapons (Melee, Ranger, Mage, Summoner, Rogue, Paladin)
	"sword_zenith_aetherfall": {"idx": 0, "style": "tool"},
	"bow_sakura_wind": {"idx": 1, "style": "raised"},
	"crossbow_clockwork": {"idx": 2, "style": "tool"},
	"gun_supernova": {"idx": 3, "style": "tool"},
	"tome_verdant_spore": {"idx": 4, "style": "carry"},
	"staff_eclipse_prism": {"idx": 5, "style": "raised"},
	"staff_vespera_bee": {"idx": 6, "style": "raised"},
	"whip_soul_vine": {"idx": 7, "style": "tool"},
	"dagger_shadow_kunai": {"idx": 8, "style": "tool"},
	"chakram_blood_jester": {"idx": 9, "style": "tool"},
	"hammer_sun_paladin": {"idx": 10, "style": "tool"},
	"lance_aegis_radiant": {"idx": 11, "style": "tool"},
	# Row 1 (12..23): Bard / Alchemist / Reaper / Chrono Weapons (12..19) + Solar Vanguard & Ranger Head (20..23)
	"lute_sakura_chime": {"idx": 12, "style": "carry"},
	"harp_celestial_symphony": {"idx": 13, "style": "raised"},
	"flask_volatile_acid": {"idx": 14, "style": "carry"},
	"launcher_hellfire_alembic": {"idx": 15, "style": "heavy"},
	"scythe_crypt_warden": {"idx": 16, "style": "tool"},
	"scythe_samhain_harvester": {"idx": 17, "style": "tool"},
	"orb_chrono_pendulum": {"idx": 18, "style": "carry"},
	"scepter_omega_singularity": {"idx": 19, "style": "raised"},
	"helm_solar_vanguard": {"idx": 20, "style": "carry"},
	"chest_solar_vanguard": {"idx": 21, "style": "heavy"},
	"greaves_solar_vanguard": {"idx": 22, "style": "carry"},
	"helm_ranger": {"idx": 23, "style": "carry"},
	# Row 2 (24..35): Ranger, Summoner, Rogue, Paladin, Bard Helm
	"chest_ranger": {"idx": 24, "style": "heavy"},
	"greaves_ranger": {"idx": 25, "style": "carry"},
	"helm_summoner": {"idx": 26, "style": "carry"},
	"chest_summoner": {"idx": 27, "style": "heavy"},
	"greaves_summoner": {"idx": 28, "style": "carry"},
	"helm_rogue": {"idx": 29, "style": "carry"},
	"chest_rogue": {"idx": 30, "style": "heavy"},
	"greaves_rogue": {"idx": 31, "style": "carry"},
	"helm_paladin": {"idx": 32, "style": "carry"},
	"chest_paladin": {"idx": 33, "style": "heavy"},
	"greaves_paladin": {"idx": 34, "style": "carry"},
	"helm_bard": {"idx": 35, "style": "carry"},
	# Row 3 (36..47): Bard, Alchemist, Reaper, Chrono + Ranger Quiver
	"chest_bard": {"idx": 36, "style": "heavy"},
	"greaves_bard": {"idx": 37, "style": "carry"},
	"helm_alchemist": {"idx": 38, "style": "carry"},
	"chest_alchemist": {"idx": 39, "style": "heavy"},
	"greaves_alchemist": {"idx": 40, "style": "carry"},
	"helm_reaper": {"idx": 41, "style": "carry"},
	"chest_reaper": {"idx": 42, "style": "heavy"},
	"greaves_reaper": {"idx": 43, "style": "carry"},
	"helm_chrono": {"idx": 44, "style": "carry"},
	"chest_chrono": {"idx": 45, "style": "heavy"},
	"greaves_chrono": {"idx": 46, "style": "carry"},
	"acc_ranger_quiver": {"idx": 47, "style": "carry"},
	# Row 4 (48..59): Class Emblems, Wings & Stat Consumables
	"acc_mage_emblem": {"idx": 48, "style": "carry"},
	"acc_summoner_scroll": {"idx": 49, "style": "carry"},
	"acc_rogue_cloak": {"idx": 50, "style": "carry"},
	"acc_paladin_aegis": {"idx": 51, "style": "heavy"},
	"acc_bard_metronome": {"idx": 52, "style": "carry"},
	"acc_alchemist_stone": {"idx": 53, "style": "carry"},
	"acc_reaper_lantern": {"idx": 54, "style": "carry"},
	"acc_chrono_pocketwatch": {"idx": 55, "style": "carry"},
	"acc_wings_starlight": {"idx": 56, "style": "carry"},
	"acc_wings_architect": {"idx": 57, "style": "carry"},
	"item_crystal_heart": {"idx": 58, "style": "carry"},
	"item_worldtree_fruit": {"idx": 59, "style": "carry"},
	# Row 5 (60..65): Elixirs & Boss Essences
	"item_elixir_fury": {"idx": 60, "style": "carry"},
	"item_elixir_ironskin": {"idx": 61, "style": "carry"},
	"item_essence_nature": {"idx": 62, "style": "carry"},
	"item_gear_chrono": {"idx": 63, "style": "carry"},
	"item_soul_ectoplasm": {"idx": 64, "style": "carry"},
	"item_shard_solar": {"idx": 65, "style": "carry"},
	"skin_tapi_potato": {"idx": 66, "style": "carry"},
	"item_sigil_nihilus": {"idx": 67, "style": "carry"},
	"scepter_nihilus_apocalypse": {"idx": 68, "style": "raised"},
	"skin_lollipop_kid": {"idx": 69, "style": "carry"},
	"weapon_rainbow_lollipop": {"idx": 70, "style": "tool"},
	"skin_propeller_hamster": {"idx": 72, "style": "carry"},
}

const SKIN_ROW_MAP: Dictionary = {
	"hero_unicorn": 0,
	"hero_chiikawa": 1,
	"hero_hachiware": 2,
	"hero_usagi": 3,
	"hero_purin": 4,
	"hero_wanderer": 5,
	"hero_vanguard": 6,
	"hero_courage_eggplant": 7,
	"hero_tapi_potato": 8,
	"hero_lollipop_kid": 9,
	"hero_propeller_hamster": 10,
}

# Per-skin anatomical shoulder-socket anchors (exact 32 texels/m parity!) & carry kinematics
const SKIN_PROFILES: Dictionary = {
	"hero_unicorn": {
		"hy_tool": 1.04, "hx_tool": 0.34,
		"hy_carry": 1.07, "hx_carry": 0.30,
		"side_x_mult": 0.18, "fp_scale": 0.96, "carry_bob": 1.15,
	},
	"hero_chiikawa": {
		"hy_tool": 0.39, "hx_tool": 0.32,
		"hy_carry": 0.42, "hx_carry": 0.29,
		"side_x_mult": 0.62, "fp_scale": 1.00, "carry_bob": 1.25,
	},
	"hero_hachiware": {
		"hy_tool": 0.39, "hx_tool": 0.32,
		"hy_carry": 0.42, "hx_carry": 0.29,
		"side_x_mult": 0.62, "fp_scale": 1.00, "carry_bob": 1.20,
	},
	"hero_usagi": {
		"hy_tool": 0.41, "hx_tool": 0.33,
		"hy_carry": 0.44, "hx_carry": 0.30,
		"side_x_mult": 0.65, "fp_scale": 1.02, "carry_bob": 1.38,
	},
	"hero_purin": {
		"hy_tool": 0.40, "hx_tool": 0.38,
		"hy_carry": 0.43, "hx_carry": 0.35,
		"side_x_mult": 0.66, "fp_scale": 1.04, "carry_bob": 1.18,
	},
	"hero_wanderer": {
		"hy_tool": 0.57, "hx_tool": 0.21,
		"hy_carry": 0.60, "hx_carry": 0.19,
		"side_x_mult": 0.58, "fp_scale": 1.00, "carry_bob": 0.95,
	},
	"hero_vanguard": {
		"hy_tool": 0.58, "hx_tool": 0.22,
		"hy_carry": 0.61, "hx_carry": 0.20,
		"side_x_mult": 0.60, "fp_scale": 1.04, "carry_bob": 0.85,
	},
	"hero_courage_eggplant": {
		"hy_tool": 0.40, "hx_tool": 0.36,
		"hy_carry": 0.43, "hx_carry": 0.33,
		"side_x_mult": 0.64, "fp_scale": 1.00, "carry_bob": 1.32,
	},
	"hero_tapi_potato": {
		"hy_tool": 0.39, "hx_tool": 0.37,
		"hy_carry": 0.42, "hx_carry": 0.34,
		"side_x_mult": 0.65, "fp_scale": 1.02, "carry_bob": 1.30,
	},
	"hero_lollipop_kid": {
		"hy_tool": 0.28, "hx_tool": 0.28,
		"hy_carry": 0.30, "hx_carry": 0.26,
		"side_x_mult": 0.62, "fp_scale": 0.98, "carry_bob": 1.34,
	},
	"hero_propeller_hamster": {
		"hy_tool": 0.25, "hx_tool": 0.27,
		"hy_carry": 0.27, "hx_carry": 0.25,
		"side_x_mult": 0.62, "fp_scale": 0.98, "carry_bob": 1.32,
	},
}

# Exact 1:1 texel scale constants
const TP_QUAD_SIZE: float = 1.50         # 48px / 32 texels/m = 1.50m (exact 1:1 with 64px 2.0m heroes!)
const FP_PX_SIZE: float = 0.0085         # 1 art px = 8.5mm at z = -0.58m (~8.5x8.5 screen px @ 900p)
const FP_HAND_SIZE: float = 64.0 * FP_PX_SIZE   # 0.544m
const FP_TOOL_SIZE: float = 48.0 * FP_PX_SIZE   # 0.408m
const FP_VIEW_DEPTH: float = 0.58        # Canonical FP viewmodel depth in camera space
const FP_REF_HALF_H: float = 0.391215    # 0.58 * tan(34 deg) -> 68 deg baseline FOV

var is_first_person: bool = false
var pivot: Node3D
var tool_tilt_node: Node3D

var back_quad: MeshInstance3D
var tool_quad: MeshInstance3D
var front_quad: MeshInstance3D

var back_mat: ShaderMaterial
var tool_mat: ShaderMaterial
var front_mat: ShaderMaterial
var _base_tool_mat: ShaderMaterial
var _ext_tool_mat: ShaderMaterial
var _batch_tool_mats: Dictionary = {}

var _last_item_id: String = "__init__"
var _last_skin_id: String = "__init__"
var _base_item_col: int = 0
var _base_item_row: int = 0
var _cur_base_rows: int = HELD_BASE_ROWS
var _cur_style: String = "tool"
var _has_item: bool = false
var _is_single_icon_fallback: bool = false
var _is_lollipop_special_mode: bool = false


static func _res_exists(res_path: String) -> bool:
	return FileAccess.file_exists(ProjectSettings.globalize_path(res_path)) or ResourceLoader.exists(res_path)


static func has_ext_atlas() -> bool:
	return (
		_res_exists("res://assets/items/held_items_ext_2d3d_albedo.png")
		and _res_exists("res://assets/items/held_items_ext_2d3d_normal.png")
		and _res_exists("res://assets/items/held_items_ext_2d3d_emissive.png")
	)


static func get_item_cell(item_id: String) -> Dictionary:
	if ITEM_MAP.has(item_id):
		var entry: Dictionary = ITEM_MAP[item_id]
		var idx: int = int(entry["idx"])
		return {
			"col": idx % HELD_ATLAS_COLS,
			"row": idx / HELD_ATLAS_COLS,
			"style": String(entry["style"]),
			"atlas": "base",
			"cols": HELD_ATLAS_COLS,
			"rows": HELD_ATLAS_ROWS,
			"base_rows": HELD_BASE_ROWS,
			"valid": true,
		}
	if EXT_ITEM_MAP.has(item_id):
		var ext_entry: Dictionary = EXT_ITEM_MAP[item_id]
		var ext_idx: int = int(ext_entry["idx"])
		return {
			"col": ext_idx % EXT_ATLAS_COLS,
			"row": ext_idx / EXT_ATLAS_COLS,
			"style": String(ext_entry["style"]),
			"atlas": "ext",
			"cols": EXT_ATLAS_COLS,
			"rows": EXT_ATLAS_ROWS,
			"base_rows": EXT_BASE_ROWS,
			"valid": true,
		}
	var batch_entry: Dictionary = HeldItemAtlasRegistry.get_batch_entry(item_id)
	if not batch_entry.is_empty():
		var b_idx: int = int(batch_entry.get("idx", 0))
		var b_atl: String = String(batch_entry.get("atlas", "batch_01"))
		return {
			"col": b_idx % HeldItemAtlasRegistry.BATCH_COLS,
			"row": b_idx / HeldItemAtlasRegistry.BATCH_COLS,
			"style": String(batch_entry.get("style", "carry")),
			"atlas": b_atl,
			"cols": HeldItemAtlasRegistry.BATCH_COLS,
			"rows": HeldItemAtlasRegistry.BATCH_ROWS,
			"base_rows": HeldItemAtlasRegistry.BATCH_BASE_ROWS,
			"valid": true,
		}
	return {
		"col": 0,
		"row": 0,
		"style": "carry",
		"atlas": "base",
		"cols": HELD_ATLAS_COLS,
		"rows": HELD_ATLAS_ROWS,
		"base_rows": HELD_BASE_ROWS,
		"valid": false,
	}


static func get_skin_row(skin_id: String) -> int:
	if SKIN_ROW_MAP.has(skin_id):
		return int(SKIN_ROW_MAP[skin_id])
	return 5


static func get_skin_profile(skin_id: String) -> Dictionary:
	if SKIN_PROFILES.has(skin_id):
		return SKIN_PROFILES[skin_id]
	return SKIN_PROFILES["hero_wanderer"]


static func dir_to_yaw_slot(dir_idx: int) -> int:
	match posmod(dir_idx, 8):
		0:
			return 0  # FRONT
		1, 7:
			return 1  # 3/4 FRONT
		2, 6:
			return 2  # SIDE
		3, 5:
			return 3  # 3/4 BACK (dorsal swap)
		_:
			return 4  # BACK (dorsal swap)


static func style_to_col_pair(style: String) -> Vector2i:
	match style:
		"tool":
			return Vector2i(0, 1)
		"raised":
			return Vector2i(2, 3)
		"heavy":
			return Vector2i(6, 7)
		_:
			return Vector2i(4, 5)


static func _make_held_material(
	sheet_prefix: String,
	hframes: int,
	vframes: int,
	emi_energy: float,
	amb_boost: float
) -> ShaderMaterial:
	var sh: Shader = load("res://shaders/held_item_2d3d_pbr.gdshader") as Shader
	var mat := ShaderMaterial.new()
	mat.shader = sh
	mat.set_shader_parameter("albedo_sheet", AssetLoader.load_png(sheet_prefix + "_albedo.png"))
	mat.set_shader_parameter("normal_sheet", AssetLoader.load_png(sheet_prefix + "_normal.png"))
	mat.set_shader_parameter("emissive_sheet", AssetLoader.load_png(sheet_prefix + "_emissive.png"))
	mat.set_shader_parameter("hframes", float(hframes))
	mat.set_shader_parameter("vframes", float(vframes))
	mat.set_shader_parameter("col_idx", 0.0)
	mat.set_shader_parameter("row_idx", 0.0)
	mat.set_shader_parameter("flip_x", false)
	mat.set_shader_parameter("normal_strength", 1.05)
	mat.set_shader_parameter("emissive_energy", emi_energy)
	mat.set_shader_parameter("ambient_boost", amb_boost)
	return mat


static func _make_ext_held_material(emi_energy: float, amb_boost: float) -> ShaderMaterial:
	if not has_ext_atlas():
		return null
	return _make_held_material("res://assets/items/held_items_ext_2d3d", EXT_ATLAS_COLS, EXT_ATLAS_ROWS, emi_energy, amb_boost)


func _try_make_icon_fallback_material(item_id: String) -> ShaderMaterial:
	if not GameData.ITEMS.has(item_id):
		return null
	var info: Dictionary = GameData.ITEMS[item_id]
	var icon_path: String = String(info.get("icon", ""))
	if icon_path == "" or not _res_exists(icon_path):
		return null
	var tex: Texture2D = AssetLoader.load_png(icon_path)
	if tex == null:
		return null
	var sh: Shader = load("res://shaders/held_item_2d3d_pbr.gdshader") as Shader
	var mat := ShaderMaterial.new()
	mat.shader = sh
	mat.set_shader_parameter("albedo_sheet", tex)
	mat.set_shader_parameter("normal_sheet", tex)
	mat.set_shader_parameter("emissive_sheet", tex)
	mat.set_shader_parameter("hframes", 1.0)
	mat.set_shader_parameter("vframes", 1.0)
	mat.set_shader_parameter("col_idx", 0.0)
	mat.set_shader_parameter("row_idx", 0.0)
	mat.set_shader_parameter("flip_x", false)
	mat.set_shader_parameter("normal_strength", 0.0)
	mat.set_shader_parameter("emissive_energy", 0.35)
	mat.set_shader_parameter("ambient_boost", 0.25)
	return mat


func setup_third_person() -> void:
	is_first_person = false
	pivot = Node3D.new()
	pivot.rotation_order = EULER_ORDER_YXZ
	add_child(pivot)

	var qm := QuadMesh.new()
	qm.size = Vector2(TP_QUAD_SIZE, TP_QUAD_SIZE)

	back_mat = _make_held_material("res://assets/items/tp_grips_2d3d", HAND_ATLAS_COLS, TP_HAND_ROWS, 1.55, 0.14)
	back_mat.set_shader_parameter("col_idx", 0.0)
	_base_tool_mat = _make_held_material("res://assets/items/held_items_2d3d", HELD_ATLAS_COLS, HELD_ATLAS_ROWS, 1.45, 0.16)
	_ext_tool_mat = _make_ext_held_material(1.45, 0.16)
	tool_mat = _base_tool_mat
	_cur_base_rows = HELD_BASE_ROWS
	front_mat = _make_held_material("res://assets/items/tp_grips_2d3d", HAND_ATLAS_COLS, TP_HAND_ROWS, 1.55, 0.14)
	front_mat.set_shader_parameter("col_idx", 1.0)

	back_quad = _spawn_layer_quad(qm, back_mat, Vector3(0.0, 0.0, -0.011))
	pivot.add_child(back_quad)

	tool_quad = _spawn_layer_quad(qm, tool_mat, Vector3(0.0, 0.375, 0.0))
	pivot.add_child(tool_quad)

	front_quad = _spawn_layer_quad(qm, front_mat, Vector3(0.0, 0.0, 0.011))
	pivot.add_child(front_quad)


func setup_first_person() -> void:
	is_first_person = true
	pivot = Node3D.new()
	pivot.rotation_order = EULER_ORDER_YXZ
	add_child(pivot)

	var hand_mesh := QuadMesh.new()
	hand_mesh.size = Vector2(FP_HAND_SIZE, FP_HAND_SIZE)
	var tool_mesh := QuadMesh.new()
	tool_mesh.size = Vector2(FP_TOOL_SIZE, FP_TOOL_SIZE)

	back_mat = _make_held_material("res://assets/items/fp_hands_2d3d", HAND_ATLAS_COLS, FP_HAND_ROWS, 1.55, 0.18)
	back_mat.set_shader_parameter("col_idx", 0.0)
	_base_tool_mat = _make_held_material("res://assets/items/held_items_2d3d", HELD_ATLAS_COLS, HELD_ATLAS_ROWS, 1.32, 0.20)
	_ext_tool_mat = _make_ext_held_material(1.32, 0.20)
	tool_mat = _base_tool_mat
	_cur_base_rows = HELD_BASE_ROWS
	front_mat = _make_held_material("res://assets/items/fp_hands_2d3d", HAND_ATLAS_COLS, FP_HAND_ROWS, 1.55, 0.18)
	front_mat.set_shader_parameter("col_idx", 1.0)

	# Grip pixel in 64x64 hand cell is (24, 28) -> offset (+8px, -4px) puts grip center right at pivot (0, 0)!
	var hand_off_x: float = (32.0 - 24.0) * FP_PX_SIZE
	var hand_off_y: float = (28.0 - 32.0) * FP_PX_SIZE

	back_quad = _spawn_layer_quad(hand_mesh, back_mat, Vector3(hand_off_x, hand_off_y, -0.012))
	pivot.add_child(back_quad)

	tool_tilt_node = Node3D.new()
	tool_tilt_node.rotation_degrees = Vector3(0.0, 0.0, 15.0)
	pivot.add_child(tool_tilt_node)

	tool_quad = _spawn_layer_quad(tool_mesh, tool_mat, Vector3(0.0, 12.0 * FP_PX_SIZE, 0.0))
	tool_tilt_node.add_child(tool_quad)

	front_quad = _spawn_layer_quad(hand_mesh, front_mat, Vector3(hand_off_x, hand_off_y, 0.012))
	pivot.add_child(front_quad)


func _spawn_layer_quad(qm: QuadMesh, mat: ShaderMaterial, pos: Vector3) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.mesh = qm
	mi.position = pos
	mi.layers = 2
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mi.material_override = mat
	return mi


func _apply_item_and_skin(item_id: String, hero_skin: String) -> void:
	var want_lolli_special: bool = (item_id == "weapon_rainbow_lollipop" and hero_skin == "hero_lollipop_kid")
	if item_id != _last_item_id or want_lolli_special != _is_lollipop_special_mode:
		_last_item_id = item_id
		_is_lollipop_special_mode = want_lolli_special
		var cell: Dictionary = get_item_cell(item_id)
		_has_item = bool(cell["valid"])
		if _has_item:
			var atlas_kind: String = String(cell.get("atlas", "base"))
			_base_item_col = int(cell["col"])
			_base_item_row = int(cell["row"])
			_cur_style = String(cell["style"])
			if want_lolli_special:
				# Exclusive Giant Rainbow Swirl Lollipop held design (ext slot #71: col 11, row 5)!
				atlas_kind = "ext"
				_base_item_col = 71 % EXT_ATLAS_COLS
				_base_item_row = 71 / EXT_ATLAS_COLS
				_cur_style = "raised"
			_is_single_icon_fallback = false
			if atlas_kind == "ext":
				if _ext_tool_mat == null and has_ext_atlas():
					var emi_e: float = 1.32 if is_first_person else 1.45
					var amb_b: float = 0.20 if is_first_person else 0.16
					_ext_tool_mat = _make_ext_held_material(emi_e, amb_b)
				if _ext_tool_mat != null:
					tool_mat = _ext_tool_mat
					_cur_base_rows = EXT_BASE_ROWS
				else:
					var fb_mat: ShaderMaterial = _try_make_icon_fallback_material(item_id)
					if fb_mat != null:
						tool_mat = fb_mat
						_cur_base_rows = 1
						_base_item_col = 0
						_base_item_row = 0
						_is_single_icon_fallback = true
					else:
						_has_item = false
			elif atlas_kind.begins_with("batch_"):
				var bmat: ShaderMaterial = _batch_tool_mats.get(atlas_kind, null) as ShaderMaterial
				if bmat == null and HeldItemAtlasRegistry.has_batch_atlas(atlas_kind):
					var b_emi: float = 1.32 if is_first_person else 1.45
					var b_amb: float = 0.20 if is_first_person else 0.16
					bmat = _make_held_material(
						"res://assets/items/batches/held_" + atlas_kind,
						HeldItemAtlasRegistry.BATCH_COLS,
						HeldItemAtlasRegistry.BATCH_ROWS,
						b_emi,
						b_amb
					)
					_batch_tool_mats[atlas_kind] = bmat
				if bmat != null:
					tool_mat = bmat
					_cur_base_rows = HeldItemAtlasRegistry.BATCH_BASE_ROWS
				else:
					var fb_mat2: ShaderMaterial = _try_make_icon_fallback_material(item_id)
					if fb_mat2 != null:
						tool_mat = fb_mat2
						_cur_base_rows = 1
						_base_item_col = 0
						_base_item_row = 0
						_is_single_icon_fallback = true
					else:
						_has_item = false
			else:
				tool_mat = _base_tool_mat
				_cur_base_rows = HELD_BASE_ROWS
			if tool_quad != null and tool_mat != null:
				tool_quad.material_override = tool_mat
		if _has_item:
			var cp: Vector2i = style_to_col_pair(_cur_style)
			tool_mat.set_shader_parameter("col_idx", float(_base_item_col))
			tool_mat.set_shader_parameter("row_idx", float(_base_item_row))
			back_mat.set_shader_parameter("col_idx", float(cp.x))
			front_mat.set_shader_parameter("col_idx", float(cp.y))
			if is_first_person:
				tool_quad.visible = true
				front_quad.visible = true
				if want_lolli_special:
					tool_tilt_node.rotation_degrees = Vector3(0.0, 0.0, 12.0)
					tool_quad.scale = Vector3(1.08, 1.08, 1.08)
					tool_quad.position = Vector3(1.2 * FP_PX_SIZE, 14.8 * FP_PX_SIZE, 0.0)
				else:
					match _cur_style:
						"tool":
							tool_tilt_node.rotation_degrees = Vector3(0.0, 0.0, 15.0)
							tool_quad.scale = Vector3.ONE
							tool_quad.position = Vector3(0.0, 12.0 * FP_PX_SIZE, 0.0)
						"raised":
							tool_tilt_node.rotation_degrees = Vector3(0.0, 0.0, 5.0)
							tool_quad.scale = Vector3.ONE
							tool_quad.position = Vector3(0.8 * FP_PX_SIZE, 14.2 * FP_PX_SIZE, 0.0)
						"heavy":
							tool_tilt_node.rotation_degrees = Vector3(0.0, 0.0, -2.0)
							tool_quad.scale = Vector3(1.04, 1.04, 1.04)
							tool_quad.position = Vector3(0.0, 9.2 * FP_PX_SIZE, 0.0)
						_:
							tool_tilt_node.rotation_degrees = Vector3(0.0, 0.0, -6.0)
							tool_quad.scale = Vector3(0.92, 0.92, 0.92)
							tool_quad.position = Vector3(1.5 * FP_PX_SIZE, 8.6 * FP_PX_SIZE, 0.0)
			else:
				if want_lolli_special:
					# Meme-faithful oversized Lollipop framing his chubby cheek & propeller hat cleanly without hiding his face!
					tool_quad.scale = Vector3(0.84, 0.84, 0.84)
					tool_quad.position = Vector3(0.05, 0.35, 0.0)
				elif item_id == "weapon_rainbow_lollipop":
					# Standard lollipop size on other heroes (contrasts sharply with Lollipop Kid's special 2x giant version!)
					tool_quad.scale = Vector3(0.72, 0.72, 0.72)
					tool_quad.position = Vector3(0.0, 0.30, 0.0)
				else:
					match _cur_style:
						"tool", "raised":
							tool_quad.scale = Vector3.ONE
							tool_quad.position = Vector3(0.0, 0.375, 0.0)
						"heavy":
							tool_quad.scale = Vector3(0.74, 0.74, 0.74)
							tool_quad.position = Vector3(0.0, 0.232, 0.0)
						_:
							tool_quad.scale = Vector3(0.66, 0.66, 0.66)
							tool_quad.position = Vector3(0.012, 0.228, 0.0)
		else:
			if is_first_person:
				tool_quad.visible = false
				front_quad.visible = false
				back_mat.set_shader_parameter("col_idx", 0.0)
	if hero_skin != _last_skin_id:
		_last_skin_id = hero_skin
		if is_first_person:
			var prof_fp: Dictionary = get_skin_profile(hero_skin)
			var fsc: float = float(prof_fp.get("fp_scale", 1.0))
			pivot.scale = Vector3(fsc, fsc, fsc)


func update_third_person(
	item_id: String,
	hero_skin: String,
	full_row: int,
	cam_yaw: float,
	quad_tilt_x: float,
	anim_state: String,
	anim_time: float,
	attack_u: float,
	hit_flash: float = 0.0,
	quad_y: float = 0.71875,
	aim_pitch_deg: float = 0.0
) -> void:
	_apply_item_and_skin(item_id, hero_skin)
	if not _has_item:
		pivot.visible = false
		return
	pivot.visible = true

	var dir_idx: int = posmod(full_row, 8)
	var pitch_band: int = clampi(full_row / 8, 0, 2)
	var yaw_slot: int = dir_to_yaw_slot(dir_idx)
	var skin_idx: int = get_skin_row(hero_skin)

	# Drive true 24-view TP hand atlas row (skin x pitch_band x yaw_slot) & 4-angle 3D item atlas row!
	var tp_row: int = skin_idx * 15 + pitch_band * 5 + yaw_slot
	back_mat.set_shader_parameter("row_idx", float(tp_row))
	front_mat.set_shader_parameter("row_idx", float(tp_row))

	var item_band: int = 0
	if pitch_band == 1:
		item_band = 2
	elif pitch_band == 2:
		item_band = 3
	elif yaw_slot >= 2:
		item_band = 1
	var tool_row: int = 0 if _is_single_icon_fallback else (item_band * _cur_base_rows + _base_item_row)
	tool_mat.set_shader_parameter("row_idx", float(tool_row))

	var is_carry: bool = (_cur_style == "carry" or _cur_style == "heavy")
	var is_raised: bool = (_cur_style == "raised")
	var is_heavy: bool = (_cur_style == "heavy")
	var prof: Dictionary = get_skin_profile(hero_skin)
	var hy_base: float = float(prof["hy_carry"]) if is_carry else float(prof["hy_tool"])
	var hx_abs: float = float(prof["hx_carry"]) if is_carry else float(prof["hx_tool"])
	var side_x_mult: float = float(prof["side_x_mult"])
	var carry_bob_mult: float = float(prof["carry_bob"])

	if is_raised:
		hy_base += 0.125
		hx_abs *= 0.94
	elif is_heavy:
		hy_base += 0.032
		hx_abs *= 0.82
	if _is_lollipop_special_mode:
		# Outward side grip so the giant rainbow swirl disc frames his smiling face & propeller hat clearly!
		hy_base = 0.25
		hx_abs = 0.42

	# Per-pitch-band shoulder tracking so arm socket stays glued across Top-Tilt (+28°) & Low-Tilt (-16°)
	if hero_skin == "hero_unicorn":
		if pitch_band == 1:
			hy_base += 0.050
		elif pitch_band == 2:
			hy_base += 0.130
	else:
		if pitch_band == 1:
			hy_base += 0.018
		elif pitch_band == 2:
			hy_base += 0.024

	# Facing left on screen (dir_idx 1=front-left, 2=left, 3=back-left) -> mirror arm & item cleanly to (-X)
	var facing_left: bool = (dir_idx == 1 or dir_idx == 2 or dir_idx == 3)
	var sign_x: float = -1.0 if facing_left else 1.0

	var hx_mult: float = 1.0
	var hz_depth: float = 0.042
	var ready_tilt_deg: float = 24.0
	if _is_lollipop_special_mode:
		ready_tilt_deg = 24.0
	elif is_raised:
		ready_tilt_deg = 9.0
	elif is_heavy:
		ready_tilt_deg = 4.0
	elif is_carry:
		ready_tilt_deg = 6.5

	match dir_idx:
		0:  # FRONT: foreshortened forward-reaching arm
			hx_mult = 0.88
			hz_depth = 0.042
		1, 7:  # 3/4 FRONT: diagonal foreground shoulder arm
			hx_mult = 0.92 if hero_skin != "hero_unicorn" else 0.56
			hz_depth = 0.044
			if not is_carry:
				ready_tilt_deg = 10.0 if is_raised else 27.0
		2, 6:  # SIDE: per-skin anatomical side anchor (keeps Unicorn Hamster clear of horn/face!)
			hx_mult = side_x_mult
			hz_depth = 0.046
			if not is_carry:
				ready_tilt_deg = 11.0 if is_raised else 30.0
		3, 5:  # 3/4 BACK: dorsal arm on outer shoulder holding item naturally ahead!
			hx_mult = 0.96 if hero_skin != "hero_unicorn" else 0.66
			hz_depth = 0.024
		4:  # BACK (incl. TPS_RIGHT over-the-shoulder!): shoulder tucks cleanly behind cape/back while arm & item stand clear on right!
			hx_mult = 1.16 if hero_skin != "hero_unicorn" else 0.86
			hz_depth = -0.024

	# Live Aim Elevation Angle Tracking (weapons/staves track high/low aim; carried items stay gravity-poised!)
	var aim_tilt_deg: float = 0.0
	var hy_aim: float = 0.0
	if absf(aim_pitch_deg) > 0.5:
		if is_carry:
			aim_tilt_deg = -clampf(aim_pitch_deg * 0.18, -6.0, 8.0)
			hy_aim = clampf(aim_pitch_deg, -25.0, 30.0) * 0.0016
		else:
			aim_tilt_deg = -clampf(aim_pitch_deg * 0.65, -26.0, 30.0)
			hy_aim = clampf(aim_pitch_deg, -25.0, 30.0) * 0.0022

	# Idle breathing + Walk arm swing/carry bounce + Snappy Chop/Slash, Staff Cast, or Heavy Heave Arc!
	var bob_y: float = 0.0
	var bob_x: float = 0.0
	var swing_deg: float = 0.0
	if attack_u > 0.001:
		var arc: float = 0.0
		if attack_u < 0.24:
			var u1: float = attack_u / 0.24
			arc = -0.42 * sin(u1 * PI * 0.5)
		elif attack_u < 0.62:
			var u2: float = (attack_u - 0.24) / 0.38
			arc = lerpf(-0.42, 1.0, 1.0 - pow(1.0 - u2, 2.0))
		else:
			var u3: float = (attack_u - 0.62) / 0.38
			arc = lerpf(1.0, 0.0, u3 * u3)
		if is_carry:
			swing_deg = arc * (22.0 if is_heavy else 32.0)
			bob_x = sign_x * (arc * 0.10)
			bob_y = sin(attack_u * PI) * 0.09
		elif is_raised:
			swing_deg = arc * 48.0
			bob_x = sign_x * (arc * 0.12)
			bob_y = sin(attack_u * PI) * 0.11
		else:
			swing_deg = arc * 82.0
			bob_x = sign_x * (arc * 0.14)
			bob_y = -arc * 0.08 + sin(attack_u * PI) * 0.08
	elif anim_state == "walk":
		var w_s: float = sin(anim_time * 10.5)
		if is_carry:
			bob_y = absf(cos(anim_time * 10.5)) * 0.048 * carry_bob_mult - 0.015
			bob_x = sign_x * w_s * (0.014 if is_heavy else 0.018)
			swing_deg = w_s * (3.2 if is_heavy else 4.5)
		elif is_raised:
			bob_y = absf(cos(anim_time * 10.5)) * 0.040 - 0.012
			bob_x = sign_x * w_s * 0.022
			swing_deg = w_s * 5.5
		else:
			bob_y = absf(cos(anim_time * 10.5)) * 0.045 - 0.015
			bob_x = sign_x * w_s * 0.035
			swing_deg = w_s * 10.0
	else:
		bob_y = sin(anim_time * 3.2) * (0.020 * carry_bob_mult if is_carry else 0.018)
		swing_deg = sin(anim_time * 2.4) * (1.4 if is_heavy else (1.8 if (is_carry or is_raised) else 2.5))

	var total_rot_z_deg: float = (ready_tilt_deg + aim_tilt_deg + swing_deg) if facing_left else -(ready_tilt_deg + aim_tilt_deg + swing_deg)

	var cam_basis: Basis = Basis.from_euler(Vector3(quad_tilt_x, cam_yaw, 0.0), EULER_ORDER_YXZ)
	var local_off := Vector3(sign_x * hx_abs * hx_mult + bob_x, (hy_base + hy_aim - quad_y) + bob_y, hz_depth)
	pivot.position = Vector3(0.0, quad_y, 0.0) + cam_basis * local_off
	pivot.basis = cam_basis * Basis.from_euler(Vector3(0.0, 0.0, deg_to_rad(total_rot_z_deg)), EULER_ORDER_YXZ)

	back_mat.set_shader_parameter("flip_x", facing_left)
	tool_mat.set_shader_parameter("flip_x", facing_left)
	front_mat.set_shader_parameter("flip_x", facing_left)
	back_mat.set_shader_parameter("hit_flash", hit_flash)
	tool_mat.set_shader_parameter("hit_flash", hit_flash)
	front_mat.set_shader_parameter("hit_flash", hit_flash)


func update_first_person(
	item_id: String,
	hero_skin: String,
	anim_state: String,
	anim_time: float,
	time_acc: float,
	attack_u: float,
	cam_pitch_deg: float = 0.0,
	cam_fov_deg: float = 68.0,
	cam_aspect: float = 1.7778,
	transform_pop: float = 0.0
) -> void:
	_apply_item_and_skin(item_id, hero_skin)
	var is_carry: bool = (_cur_style == "carry" or _cur_style == "heavy")
	var is_heavy: bool = (_cur_style == "heavy")
	var is_raised: bool = (_cur_style == "raised")
	var prof: Dictionary = get_skin_profile(hero_skin)
	var carry_bob_mult: float = float(prof["carry_bob"])
	var fsc: float = float(prof.get("fp_scale", 1.0))

	# FOV-Invariant & Aspect-Aware Screen-Corner Lock (zero floating arm cutoff at ANY zoom 50%..200% or aspect!)
	var half_h: float = FP_VIEW_DEPTH * tan(deg_to_rad(clampf(cam_fov_deg, 25.0, 120.0) * 0.5))
	var half_w: float = half_h * clampf(cam_aspect, 1.0, 3.6)
	var fov_scale: float = half_h / FP_REF_HALF_H
	var posture_scale: float = 0.86 if is_heavy else 0.92
	var rig_scale: float = fsc * fov_scale * posture_scale
	pivot.scale = Vector3(rig_scale, rig_scale, rig_scale)

	# Dynamic First-Person 3-Band Pitch Views (Level / Looking Down / Looking Up) for BOTH arms & held item!
	var fp_pitch_band: int = 0
	if cam_pitch_deg <= -14.0:
		fp_pitch_band = 1
	elif cam_pitch_deg >= 14.0:
		fp_pitch_band = 2
	var fp_row: int = get_skin_row(hero_skin) * 3 + fp_pitch_band
	back_mat.set_shader_parameter("row_idx", float(fp_row))
	front_mat.set_shader_parameter("row_idx", float(fp_row))
	if _has_item:
		var fp_it_band: int = 2 if fp_pitch_band == 1 else (3 if fp_pitch_band == 2 else 0)
		var fp_tool_row: int = 0 if _is_single_icon_fallback else (fp_it_band * _cur_base_rows + _base_item_row)
		tool_mat.set_shader_parameter("row_idx", float(fp_tool_row))

	var sway_x: float = 0.0
	var sway_y: float = 0.0
	if anim_state == "walk":
		sway_x = sin(anim_time * 10.5) * (0.008 if is_heavy else (0.011 if is_carry else 0.016)) * fov_scale
		sway_y = absf(cos(anim_time * 10.5)) * (0.018 * carry_bob_mult if is_carry else 0.017) * fov_scale
	else:
		sway_y = sin(time_acc * 2.6) * 0.006 * fov_scale

	var swing_arc: float = 0.0
	var windup: float = 0.0
	if attack_u > 0.001:
		if attack_u < 0.22:
			var u1: float = attack_u / 0.22
			windup = sin(u1 * PI * 0.5)
		elif attack_u < 0.62:
			var u2: float = (attack_u - 0.22) / 0.40
			var e2: float = 1.0 - pow(1.0 - u2, 2.0)
			windup = 1.0 - e2
			swing_arc = e2
		else:
			var u3: float = (attack_u - 0.62) / 0.38
			swing_arc = 1.0 - u3 * u3

	# Anchor the 64x64 hand quad's right (+0.340) & bottom (-0.306) borders past the viewport edge with calibrated overscan!
	var overscan_x: float = 0.050
	var overscan_y: float = 0.050
	var swing_mult: float = 1.0
	var base_x: float = 0.0
	var base_y: float = 0.0
	var base_z: float = -FP_VIEW_DEPTH
	if is_heavy:
		# Two-Handed Heavy Carry: neatly in lower-right clear of Bottom-Center Minecraft Hotbar, both sleeves exit cleanly past bottom!
		overscan_y = 0.062
		base_x = half_w - 0.285 * rig_scale
		base_y = -half_h + (0.306 - overscan_y) * rig_scale
		swing_mult = 0.45
	elif is_carry:
		overscan_x = 0.048
		overscan_y = 0.048
		base_x = half_w - (0.340 - overscan_x) * rig_scale
		base_y = -half_h + (0.306 - overscan_y) * rig_scale
		swing_mult = 0.55
	elif is_raised:
		overscan_x = 0.054
		overscan_y = 0.048
		base_x = half_w - (0.340 - overscan_x) * rig_scale
		base_y = -half_h + (0.306 - overscan_y) * rig_scale
		swing_mult = 0.72
	else:
		overscan_x = 0.050
		overscan_y = 0.050
		base_x = half_w - (0.340 - overscan_x) * rig_scale
		base_y = -half_h + (0.306 - overscan_y) * rig_scale
		swing_mult = 1.0

	var pitch_off_y: float = clampf(cam_pitch_deg, -45.0, 45.0) * 0.00045 * fov_scale
	var pitch_rot_x: float = clampf(cam_pitch_deg, -45.0, 45.0) * 0.09

	var pop_y: float = sin(clampf(transform_pop, 0.0, 1.0) * PI) * 0.036 * fov_scale
	var pop_rot_z: float = sin(clampf(transform_pop, 0.0, 1.0) * PI * 2.0) * 7.5
	var final_x: float = base_x + sway_x + (windup * 0.032 - swing_arc * 0.125) * swing_mult * fov_scale
	var final_y: float = base_y + pitch_off_y + sway_y + pop_y + (windup * 0.024 - swing_arc * (0.04 if is_carry else 0.14)) * swing_mult * fov_scale
	final_y = minf(final_y, -half_h + 0.278 * rig_scale)
	var final_z: float = base_z + (windup * 0.018 - swing_arc * 0.060) * swing_mult * minf(fov_scale, 1.25)

	# Natural inward viewmodel cant (aligned to camera view ray; gently attenuated at ultra-wide FOV 96 deg!)
	var persp_damp: float = clampf(1.0 / maxf(0.85, fov_scale), 0.65, 1.0)
	var base_rot_x: float = -3.0 if is_heavy else -4.0
	var base_rot_y: float = (-6.0 if is_heavy else -13.0) * persp_damp
	var base_rot_z: float = -2.0 if is_heavy else -4.0

	pivot.position = Vector3(final_x, final_y, final_z)
	pivot.rotation_degrees = Vector3(
		base_rot_x + pitch_rot_x + (windup * 7.0 - swing_arc * 20.0) * swing_mult,
		base_rot_y + swing_arc * 12.0 * swing_mult,
		base_rot_z + pop_rot_z + (-windup * 10.0 + swing_arc * 32.0) * swing_mult
	)
	var fp_flash: float = clampf(transform_pop * 0.65, 0.0, 1.0)
	back_mat.set_shader_parameter("hit_flash", fp_flash)
	tool_mat.set_shader_parameter("hit_flash", fp_flash)
	front_mat.set_shader_parameter("hit_flash", fp_flash)
