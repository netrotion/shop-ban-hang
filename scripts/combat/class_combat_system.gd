class_name ClassCombatSystem
extends Node3D

## 10-Class Signature Combat & Skill Mechanics Engine for Aetherfall: Terraria 3D2D (Godot 4.4 Forward+)
## Handles all 10 Classes & 21 Signature Weapons:
##   1. Zenith / Vanguard : sword_zenith_aetherfall (5.5m sweep + 4 rainbow boomerang waves + Solar 3-hit Eruption)
##   2. Ranger            : bow_sakura_wind, crossbow_clockwork, gun_supernova (+ Ranger set homing bonus arrow)
##   3. Mage              : staff_starlight, tome_verdant_spore, staff_eclipse_prism (18m 3D prism beam + corona orbs)
##   4. Summoner (Bees)   : staff_vespera_bee (zero-churn pooled 8x 3D Golden Spirit Bees, zero shake/hitstop)
##   5. Summoner (Whip)   : whip_soul_vine (4.8m 3D whip crack + 5.0s Focus-Tag +20% Summon DMG)
##   6. Rogue             : dagger_shadow_kunai, chakram_blood_jester (Stealth Strike x2.2 burst/boomerangs)
##   7. Paladin           : hammer_sun_paladin, lance_aegis_radiant (Golden Consecration healing/burn rings + thrust)
##   8. Bard              : lute_sakura_chime, harp_celestial_symphony (3-Melody cycling aura + harmonic waves)
##   9. Alchemist         : flask_volatile_acid, launcher_hellfire_alembic (+ Alchemist set +/-16 deg mini-vials)
##  10. Reaper            : scythe_crypt_warden, scythe_samhain_harvester (360 cleave + 5-Soul Wraith Skulls)
##  11. Chronomancer      : orb_chrono_pendulum, scepter_omega_singularity (Temporal Star-Ring + 40% slow + dash refund)

const MAX_BEE_POOL: int = 8
const MAX_TURRET_POOL: int = 8
const MAX_DRONE_POOL: int = 8
const TURRET_LIFETIME: float = 28.0
const TURRET_AGGRO_RANGE: float = 24.0
const DRONE_AGGRO_RANGE: float = 22.0
const MAX_CONSECRATION_ZONES: int = 3
const CONSECRATION_DURATION: float = 4.5
const CONSECRATION_RADIUS: float = 3.8
const CONSECRATION_TICK: float = 1.1
const WHIP_TAG_DURATION: float = 5.0
const SUMMON_TAG_MULT: float = 1.20
const BEE_AGGRO_RANGE: float = 20.0

const SHEET_SWORD_WAVE: String = "res://assets/vfx/vfx_sword_wave"
const SHEET_STAR_BOLT: String = "res://assets/vfx/vfx_star_bolt"
const SHEET_BEE: String = "res://assets/vfx/boss_skills/vfx_boss_s4_vespera_honey_stinger"
const SHEET_SAKURA: String = "res://assets/vfx/boss_skills/vfx_boss_e1_hanami_sakura_petal"
const SHEET_GEAR_LANCE: String = "res://assets/vfx/boss_skills/vfx_boss_s8_chrono_gear_lance"
const SHEET_COSMIC_COMET: String = "res://assets/vfx/boss_skills/vfx_boss_s12_aetherion_cosmic_comet"
const SHEET_THORN_LOTUS: String = "res://assets/vfx/boss_skills/vfx_boss_s9_sylvanus_thorn_lotus"
const SHEET_ECLIPSE_CORONA: String = "res://assets/vfx/boss_skills/vfx_boss_s11_solaris_eclipse_corona"
const SHEET_CRIMSON_CARD: String = "res://assets/vfx/boss_skills/vfx_boss_e2_pierrot_crimson_card"
const SHEET_SAND_BLADE: String = "res://assets/vfx/boss_skills/vfx_boss_e4_sphinx_ankh_sandblade"
const SHEET_PRISM_LANCE: String = "res://assets/vfx/boss_skills/vfx_boss_e5_seraphina_prism_lance"
const SHEET_ROYAL_GEL: String = "res://assets/vfx/boss_skills/vfx_boss_s1_royal_gel_prism"
const SHEET_MAGMA_METEOR: String = "res://assets/vfx/boss_skills/vfx_boss_s7_vulcan_magma_meteor"
const SHEET_SOUL_SCYTHE: String = "res://assets/vfx/boss_skills/vfx_boss_s3_crypt_soul_scythe"
const SHEET_JACK_LANTERN: String = "res://assets/vfx/boss_skills/vfx_boss_e6_samhain_jack_lantern"
const SHEET_OMEGA_XBLADE: String = "res://assets/vfx/boss_skills/vfx_boss_e7_omega_phase_xblade"
const SHEET_NIHILUS_EYE: String = "res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_singularity_eye"
const SHEET_ENG_TURRET: String = "res://assets/vfx/vfx_engineer_turret"
const SHEET_ENG_DRONE: String = "res://assets/vfx/vfx_engineer_drone"

const ZENITH_COLORS: Array[Color] = [
	Color("#ff4688"),
	Color("#ffe048"),
	Color("#44f2a8"),
	Color("#56dcff"),
]

const MELODY_NAMES: Array[String] = [
	"♪ Chiến Ca (+18% DMG)",
	"♪ Phong Hành (+20% SPD)",
	"♪ Sinh Mệnh (+6 HP/s · +8 MP/s)",
]

const MELODY_COLORS: Array[Color] = [
	Color("#ff7898"),
	Color("#6ef2ff"),
	Color("#7eff9e"),
]

# Public Combat State Properties
var whip_tag_timer: float = 0.0
var whip_tag_pos: Vector3 = Vector3.ZERO
var solar_combo_step: int = 0
var enemy_slow_map: Dictionary = {}  # instance_id -> remaining_slow_sec

var _bee_pool: Array[Dictionary] = []
var _turret_pool: Array[Dictionary] = []
var _drone_pool: Array[Dictionary] = []
var _consecration_zones: Array[Dictionary] = []
var _bard_aura_ring: MeshInstance3D = null

# Cached Resources & Internal State (zero runtime churn for pooled bees & rings)
var _initialized: bool = false
var _time_acc: float = 0.0
var _bard_regen_cd: float = 0.5
var _bard_qa_forced: bool = false

var _vfx_sprite_shader: Shader = null
var _bee_alb: Texture2D = null
var _bee_nrm: Texture2D = null
var _bee_emi: Texture2D = null
var _bee_quad_mesh: QuadMesh = null
var _bee_shadow_mesh: QuadMesh = null
var _bee_shadow_mat: StandardMaterial3D = null
var _turret_alb: Texture2D = null
var _turret_nrm: Texture2D = null
var _turret_emi: Texture2D = null
var _drone_alb: Texture2D = null
var _drone_nrm: Texture2D = null
var _drone_emi: Texture2D = null
var _turret_quad_mesh: QuadMesh = null
var _drone_quad_mesh: QuadMesh = null

var _facet_tex: Texture2D = null
var _sigil_alb: Texture2D = null
var _sigil_emi: Texture2D = null
var _zone_outer_mesh: ArrayMesh = null
var _zone_inner_mesh: ArrayMesh = null
var _zone_sigil_mesh: QuadMesh = null
var _bard_aura_mesh: ArrayMesh = null
var _bard_aura_mat: StandardMaterial3D = null


func _ready() -> void:
	setup()


func setup() -> void:
	if _initialized:
		return
	_initialized = true

	_vfx_sprite_shader = load("res://shaders/vfx_2d3d_sprite.gdshader") as Shader
	_facet_tex = AssetLoader.load_png("res://assets/vfx/vfx_energy_facet.png")
	_sigil_alb = AssetLoader.load_png("res://assets/vfx/vfx_magic_sigil_albedo.png")
	_sigil_emi = AssetLoader.load_png("res://assets/vfx/vfx_magic_sigil_emissive.png")

	_bee_alb = AssetLoader.load_png(SHEET_BEE + "_albedo.png")
	_bee_nrm = AssetLoader.load_png(SHEET_BEE + "_normal.png")
	_bee_emi = AssetLoader.load_png(SHEET_BEE + "_emissive.png")
	if _bee_alb == null:
		_bee_alb = AssetLoader.load_png(SHEET_STAR_BOLT + "_albedo.png")
		_bee_nrm = AssetLoader.load_png(SHEET_STAR_BOLT + "_normal.png")
		_bee_emi = AssetLoader.load_png(SHEET_STAR_BOLT + "_emissive.png")

	_bee_quad_mesh = QuadMesh.new()
	_bee_quad_mesh.size = Vector2(1.22, 1.22)

	_bee_shadow_mesh = QuadMesh.new()
	_bee_shadow_mesh.size = Vector2(0.58, 0.42)
	_bee_shadow_mat = StandardMaterial3D.new()
	_bee_shadow_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	_bee_shadow_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	_bee_shadow_mat.albedo_texture = AssetLoader.load_png("res://assets/tiles/contact_shadow.png")
	_bee_shadow_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	_bee_shadow_mat.albedo_color = Color(1.0, 1.0, 1.0, 0.72)

	# Pre-allocate zero-churn pool of 8 Golden Spirit Bees
	_bee_pool.clear()
	for bi in range(MAX_BEE_POOL):
		var bmat := ShaderMaterial.new()
		bmat.shader = _vfx_sprite_shader
		bmat.set_shader_parameter("albedo_sheet", _bee_alb)
		bmat.set_shader_parameter("normal_sheet", _bee_nrm)
		bmat.set_shader_parameter("emissive_sheet", _bee_emi)
		bmat.set_shader_parameter("hframes", 6.0)
		bmat.set_shader_parameter("vframes", 8.0)
		bmat.set_shader_parameter("col_idx", float(bi % 6))
		bmat.set_shader_parameter("row_idx", 0.0)
		bmat.set_shader_parameter("tint", Color(1.0, 0.90, 0.42, 1.0))
		bmat.set_shader_parameter("emissive_tint", Color(1.0, 0.80, 0.24, 1.0))
		bmat.set_shader_parameter("emissive_energy", 1.65)
		bmat.set_shader_parameter("normal_strength", 0.95)

		var bmi := MeshInstance3D.new()
		bmi.mesh = _bee_quad_mesh
		bmi.layers = 2
		bmi.material_override = bmat
		bmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		bmi.rotation_order = EULER_ORDER_YXZ
		bmi.visible = false
		add_child(bmi)

		var bsh := MeshInstance3D.new()
		bsh.mesh = _bee_shadow_mesh
		bsh.material_override = _bee_shadow_mat
		bsh.rotation_degrees = Vector3(-90.0, 0.0, 0.0)
		bsh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		bsh.visible = false
		add_child(bsh)

		_bee_pool.append({
			"idx": bi,
			"active": false,
			"node": bmi,
			"mat": bmat,
			"shadow": bsh,
			"pos": Vector3.ZERO,
			"vel": Vector3.ZERO,
			"hit_cd": 0.0,
			"phase": float(bi) * (TAU / float(MAX_BEE_POOL)),
			"dmg": 28,
		})

	# Reusable Low-Poly Meshes for Paladin Consecration Sanctuary Zones
	_zone_outer_mesh = LowPolyMeshKit.make_faceted_ring_mesh(0.88, 1.0, 0.14, 12)
	_zone_inner_mesh = LowPolyMeshKit.make_faceted_ring_mesh(0.58, 0.70, 0.08, 12)
	_zone_sigil_mesh = QuadMesh.new()
	_zone_sigil_mesh.size = Vector2(CONSECRATION_RADIUS * 1.88, CONSECRATION_RADIUS * 1.88)

	# Bard Golden-Pink Musical Halo Ring
	_bard_aura_mesh = LowPolyMeshKit.make_faceted_ring_mesh(0.92, 1.12, 0.09, 12)
	_bard_aura_mat = StandardMaterial3D.new()
	_bard_aura_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	_bard_aura_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	_bard_aura_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	_bard_aura_mat.albedo_texture = _facet_tex
	_bard_aura_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	_bard_aura_mat.albedo_color = Color(1.0, 0.74, 0.86, 0.78)
	_bard_aura_mat.emission_enabled = true
	_bard_aura_mat.emission_texture = _facet_tex
	_bard_aura_mat.emission = Color("#ff8cd8")
	_bard_aura_mat.emission_energy_multiplier = 1.42

	_bard_aura_ring = MeshInstance3D.new()
	_bard_aura_ring.mesh = _bard_aura_mesh
	_bard_aura_ring.material_override = _bard_aura_mat
	_bard_aura_ring.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_bard_aura_ring.visible = false
	add_child(_bard_aura_ring)

	# Pre-allocate zero-churn pools for Engineer 2D3D Auto-Turrets (6) & Gyro-Combat Drones (6)
	_turret_alb = AssetLoader.load_png(SHEET_ENG_TURRET + "_albedo.png")
	_turret_nrm = AssetLoader.load_png(SHEET_ENG_TURRET + "_normal.png")
	_turret_emi = AssetLoader.load_png(SHEET_ENG_TURRET + "_emissive.png")
	if _turret_alb == null:
		_turret_alb = _bee_alb
		_turret_nrm = _bee_nrm
		_turret_emi = _bee_emi
	_drone_alb = AssetLoader.load_png(SHEET_ENG_DRONE + "_albedo.png")
	_drone_nrm = AssetLoader.load_png(SHEET_ENG_DRONE + "_normal.png")
	_drone_emi = AssetLoader.load_png(SHEET_ENG_DRONE + "_emissive.png")
	if _drone_alb == null:
		_drone_alb = _bee_alb
		_drone_nrm = _bee_nrm
		_drone_emi = _bee_emi

	_turret_quad_mesh = QuadMesh.new()
	_turret_quad_mesh.size = Vector2(2.0, 2.0)
	_drone_quad_mesh = QuadMesh.new()
	_drone_quad_mesh.size = Vector2(1.45, 1.45)

	_turret_pool.clear()
	for ti in range(MAX_TURRET_POOL):
		var tmat := ShaderMaterial.new()
		tmat.shader = _vfx_sprite_shader
		tmat.set_shader_parameter("albedo_sheet", _turret_alb)
		tmat.set_shader_parameter("normal_sheet", _turret_nrm)
		tmat.set_shader_parameter("emissive_sheet", _turret_emi)
		tmat.set_shader_parameter("hframes", 8.0)
		tmat.set_shader_parameter("vframes", 3.0)
		tmat.set_shader_parameter("col_idx", 0.0)
		tmat.set_shader_parameter("row_idx", 0.0)
		tmat.set_shader_parameter("tint", Color.WHITE)
		tmat.set_shader_parameter("emissive_tint", Color("#ffbe54"))
		tmat.set_shader_parameter("emissive_energy", 1.55)
		tmat.set_shader_parameter("normal_strength", 1.05)

		var tmi := MeshInstance3D.new()
		tmi.mesh = _turret_quad_mesh
		tmi.layers = 2
		tmi.material_override = tmat
		tmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		tmi.rotation_order = EULER_ORDER_YXZ
		tmi.visible = false
		add_child(tmi)

		var tsh := MeshInstance3D.new()
		tsh.mesh = _bee_shadow_mesh
		tsh.material_override = _bee_shadow_mat
		tsh.scale = Vector3(1.85, 1.85, 1.0)
		tsh.rotation_degrees = Vector3(-90.0, 0.0, 0.0)
		tsh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		tsh.visible = false
		add_child(tsh)

		_turret_pool.append({
			"idx": ti,
			"active": false,
			"node": tmi,
			"mat": tmat,
			"shadow": tsh,
			"pos": Vector3.ZERO,
			"life": 0.0,
			"fire_cd": 0.0,
			"overclock": 0.0,
			"dmg": 28,
			"col": Color("#ffaa38"),
			"style": "turret",
			"aim_col": 0,
		})

	_drone_pool.clear()
	for di in range(MAX_DRONE_POOL):
		var dmat := ShaderMaterial.new()
		dmat.shader = _vfx_sprite_shader
		dmat.set_shader_parameter("albedo_sheet", _drone_alb)
		dmat.set_shader_parameter("normal_sheet", _drone_nrm)
		dmat.set_shader_parameter("emissive_sheet", _drone_emi)
		dmat.set_shader_parameter("hframes", 8.0)
		dmat.set_shader_parameter("vframes", 3.0)
		dmat.set_shader_parameter("col_idx", float(di % 8))
		dmat.set_shader_parameter("row_idx", 0.0)
		dmat.set_shader_parameter("tint", Color.WHITE)
		dmat.set_shader_parameter("emissive_tint", Color("#56f2ff"))
		dmat.set_shader_parameter("emissive_energy", 1.55)
		dmat.set_shader_parameter("normal_strength", 1.05)

		var dmi := MeshInstance3D.new()
		dmi.mesh = _drone_quad_mesh
		dmi.layers = 2
		dmi.material_override = dmat
		dmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		dmi.rotation_order = EULER_ORDER_YXZ
		dmi.visible = false
		add_child(dmi)

		var dsh := MeshInstance3D.new()
		dsh.mesh = _bee_shadow_mesh
		dsh.material_override = _bee_shadow_mat
		dsh.rotation_degrees = Vector3(-90.0, 0.0, 0.0)
		dsh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		dsh.visible = false
		add_child(dsh)

		_drone_pool.append({
			"idx": di,
			"active": false,
			"node": dmi,
			"mat": dmat,
			"shadow": dsh,
			"pos": Vector3.ZERO,
			"fire_cd": 0.0,
			"phase": float(di) * (TAU / float(MAX_DRONE_POOL)),
			"dmg": 24,
			"col": Color("#56f2ff"),
		})


func clear_all() -> void:
	whip_tag_timer = 0.0
	whip_tag_pos = Vector3.ZERO
	solar_combo_step = 0
	enemy_slow_map.clear()
	_bard_regen_cd = 0.5
	_bard_qa_forced = false

	for b in _bee_pool:
		b["active"] = false
		b["hit_cd"] = 0.0
		b["vel"] = Vector3.ZERO
		var bn: MeshInstance3D = b.get("node", null) as MeshInstance3D
		if bn != null and is_instance_valid(bn):
			bn.visible = false
		var bs: MeshInstance3D = b.get("shadow", null) as MeshInstance3D
		if bs != null and is_instance_valid(bs):
			bs.visible = false

	for t in _turret_pool:
		t["active"] = false
		t["life"] = 0.0
		t["overclock"] = 0.0
		var tn: MeshInstance3D = t.get("node", null) as MeshInstance3D
		if tn != null and is_instance_valid(tn):
			tn.visible = false
		var ts: MeshInstance3D = t.get("shadow", null) as MeshInstance3D
		if ts != null and is_instance_valid(ts):
			ts.visible = false

	for d in _drone_pool:
		d["active"] = false
		d["fire_cd"] = 0.0
		var dn: MeshInstance3D = d.get("node", null) as MeshInstance3D
		if dn != null and is_instance_valid(dn):
			dn.visible = false
		var ds: MeshInstance3D = d.get("shadow", null) as MeshInstance3D
		if ds != null and is_instance_valid(ds):
			ds.visible = false

	for z in _consecration_zones:
		var zr: Node = z.get("root", null) as Node
		if zr != null and is_instance_valid(zr):
			zr.queue_free()
	_consecration_zones.clear()

	if _bard_aura_ring != null and is_instance_valid(_bard_aura_ring):
		_bard_aura_ring.visible = false


func get_bee_count() -> int:
	var cnt: int = 0
	for b in _bee_pool:
		if bool(b.get("active", false)):
			cnt += 1
	return cnt


func get_turret_count() -> int:
	var cnt: int = 0
	for t in _turret_pool:
		if bool(t.get("active", false)):
			cnt += 1
	return cnt


func get_drone_count() -> int:
	var cnt: int = 0
	for d in _drone_pool:
		if bool(d.get("active", false)):
			cnt += 1
	return cnt


func get_summon_tag_mult() -> float:
	return SUMMON_TAG_MULT if whip_tag_timer > 0.0 else 1.0


func get_enemy_slow_mult(enemy_node: Variant) -> float:
	if enemy_node == null or not (enemy_node is Object) or not is_instance_valid(enemy_node):
		return 1.0
	var iid: int = (enemy_node as Object).get_instance_id()
	if float(enemy_slow_map.get(iid, 0.0)) > 0.0:
		return 0.60
	return 1.0


func execute_weapon_attack(
	item_id: String,
	info: Dictionary,
	player: Variant,
	aim_pack: Dictionary,
	base_dmg: int,
	enemies: Array,
	boss: Variant,
	vfx: VfxManager,
	audio: AudioManager
) -> Dictionary:
	setup()

	var projs: Array[Dictionary] = []
	var hits: Array[Dictionary] = []
	var bundle: Dictionary = {
		"handled": false,
		"projectiles": projs,
		"melee_hits": hits,
		"heal_party": 0,
		"dash_cdr_refund": 0.0,
		"trigger_attack_dur": float(info.get("cooldown", 0.30)),
		"slash_vfx": false,
		"slash_col": Color.WHITE,
		"slash_scale": 1.0,
		"sfx": "magic",
		"sfx_pitch": 0.08,
		"toast": "",
	}

	var p_pos: Vector3 = _get_prop(player, "pos3", Vector3.ZERO)
	var origin: Vector3 = aim_pack.get("origin", p_pos + Vector3(0.0, 0.92, 0.0))
	var target_pos: Vector3 = aim_pack.get("target_pos", origin + Vector3(0.0, 0.0, 8.0))
	var dir3: Vector3 = aim_pack.get("dir3", Vector3(0.0, 0.0, 1.0))
	if dir3.length_squared() < 0.0001:
		dir3 = Vector3(0.0, 0.0, 1.0)
	else:
		dir3 = dir3.normalized()

	var flat_dir := Vector3(dir3.x, 0.0, dir3.z)
	flat_dir = flat_dir.normalized() if flat_dir.length_squared() > 0.0001 else Vector3(0.0, 0.0, 1.0)
	var right_3d := dir3.cross(Vector3.UP)
	right_3d = right_3d.normalized() if right_3d.length_squared() > 0.0001 else Vector3(1.0, 0.0, 0.0)

	var cd: float = float(info.get("cooldown", 0.30))
	var glow_col: Color = info.get("glow", Color("#7ceeff"))
	var proj_spd: float = float(info.get("proj_speed", 22.0))
	var knock_val: float = float(info.get("knockback", 7.5))
	var armor_set: String = String(_get_prop(player, "active_armor_set", ""))
	var p_start: Vector3 = origin + dir3 * 0.85

	match item_id:
		# ======================================================================
		# 1. ZENITH AETHERFALL (melee_zenith)
		# ======================================================================
		"sword_zenith_aetherfall":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.24, cd)
			bundle["slash_vfx"] = true
			bundle["slash_col"] = Color("#ffd85c")
			bundle["slash_scale"] = 2.10
			bundle["sfx"] = "swing"
			bundle["sfx_pitch"] = 0.12

			# Huge 5.5m 3D melee sweep
			var sweep_center: Vector3 = origin + dir3 * 2.55
			_collect_sphere_hits(hits, sweep_center, 3.25, base_dmg, dir3 * knock_val, enemies, boss, false)
			_apply_solar_combo_if_ready(armor_set, hits, sweep_center, base_dmg, enemies, boss, vfx, audio)

			# Golden impact shockwave & burst
			if vfx != null:
				vfx.spawn_shockwave_ring(Vector3(p_pos.x, p_pos.y, p_pos.z), 6.2, Color("#ffd85c"), 14.5, true)
				vfx.spawn_burst(origin + dir3 * 2.1, Color("#ffe982"), 12, 7.2, true)

			# Unleash 4 Rainbow Astral Boomerang Blades across alternating 3D heights
			var heights: Array[float] = [-0.28, 0.32, 0.92, 1.52]
			var angles_deg: Array[float] = [-20.0, -7.0, 7.0, 20.0]
			var blade_dmg: int = maxi(14, int(round(float(base_dmg) * 0.56)))
			for i in range(4):
				var b_dir: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(angles_deg[i]))
				b_dir.y = clampf(b_dir.y + heights[i] * 0.14, -0.65, 0.72)
				b_dir = b_dir.normalized()
				var b_pos: Vector3 = origin + b_dir * 0.9 + Vector3(0.0, heights[i] * 0.35, 0.0)
				projs.append({
					"pos": b_pos,
					"vel": b_dir * maxf(26.0, proj_spd),
					"dmg": blade_dmg,
					"col": ZENITH_COLORS[i],
					"piercing": true,
					"scale": 1.38 + float(i % 2) * 0.18,
					"sheet": SHEET_SWORD_WAVE,
					"kin": {
						"mode": "boomerang",
						"out_time": 0.42,
						"hover_time": 0.08,
						"return_speed": 32.0,
						"return_pos": origin,
					},
					"lifetime": 1.45,
				})

		# ======================================================================
		# 1B. RAINBOW SWIRL LOLLIPOP (Special Character Synergy for hero_lollipop_kid!)
		# ======================================================================
		"weapon_rainbow_lollipop":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.26, cd)
			bundle["slash_vfx"] = true
			bundle["sfx"] = "swing"
			var is_lolli_kid: bool = (String(_get_prop(player, "hero_skin", "")) == "hero_lollipop_kid")
			var candy_cols: Array[Color] = [
				Color("#ff3b4e"),
				Color("#ff9429"),
				Color("#ffe03d"),
				Color("#39d96c"),
				Color("#3bb8ff"),
			]
			var c_pick: Color = candy_cols[int(floor(_time_acc * 9.0)) % candy_cols.size()]
			if is_lolli_kid:
				# SPECIAL MODE: Colossal Lollipop Smash (x1.45 DMG, 5.4m arc, 5-Color Rainbow Swirl Fan, +4 HP & Propeller Boost!)
				bundle["slash_col"] = c_pick
				bundle["slash_scale"] = 1.65
				bundle["sfx_pitch"] = 0.22
				var big_dmg: int = maxi(18, int(round(float(base_dmg) * 1.45)))
				var hit_before: int = hits.size()
				_collect_sphere_hits(hits, origin + dir3 * 2.4, 3.1, big_dmg, dir3 * (knock_val * 1.25), enemies, boss, false)
				if hits.size() > hit_before:
					bundle["heal_party"] = 4
				if player != null and player is Object and (player as Object).has_method("boost_hat_propeller"):
					(player as Object).call("boost_hat_propeller", 0.95)
				if vfx != null:
					vfx.spawn_shockwave_ring(Vector3(p_pos.x, p_pos.y, p_pos.z), 5.2, c_pick, 14.0, true)
					vfx.spawn_burst(origin + dir3 * 1.9, Color("#ffe03d"), 10, 6.2, true)
					vfx.spawn_burst(origin + dir3 * 2.2, Color("#ff3b4e"), 8, 5.8, true)
				var fan_angles: Array[float] = [-20.0, -10.0, 0.0, 10.0, 20.0]
				var w_dmg: int = maxi(14, int(round(float(big_dmg) * 0.52)))
				for ci in range(5):
					var f_dir: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(fan_angles[ci])).normalized()
					projs.append({
						"pos": origin + f_dir * 0.95 + Vector3(0.0, 0.12 * sin(float(ci) * 1.2), 0.0),
						"vel": f_dir * maxf(23.0, proj_spd),
						"dmg": w_dmg,
						"col": candy_cols[ci],
						"piercing": true,
						"scale": 1.28,
						"sheet": SHEET_SWORD_WAVE,
						"kin": {"mode": "straight"},
						"lifetime": 1.10,
					})
			else:
				# Standard Hero Mode: Sweet Candy Bonk (3.8m) + 1 Rainbow Swirl Wave
				bundle["slash_col"] = Color("#ff6896")
				bundle["slash_scale"] = 1.15
				bundle["sfx_pitch"] = 0.12
				_collect_sphere_hits(hits, origin + dir3 * 1.85, 2.25, base_dmg, dir3 * knock_val, enemies, boss, false)
				if vfx != null:
					vfx.spawn_burst(origin + dir3 * 1.6, Color("#ff8cb8"), 6, 4.6, true)
				projs.append({
					"pos": p_start,
					"vel": dir3 * maxf(20.0, proj_spd),
					"dmg": maxi(12, int(round(float(base_dmg) * 0.72))),
					"col": c_pick,
					"piercing": true,
					"scale": 1.05,
					"sheet": SHEET_SWORD_WAVE,
					"kin": {"mode": "straight"},
					"lifetime": 0.95,
				})

		# ======================================================================
		# 2. RANGER (bow_sakura_wind, crossbow_clockwork, gun_supernova)
		# ======================================================================
		"bow_sakura_wind":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.22, cd)
			bundle["sfx"] = "swing"
			bundle["sfx_pitch"] = 0.16
			var arrow_dmg: int = maxi(8, int(round(float(base_dmg) * 0.52)))
			var bow_spd: float = maxf(22.0, proj_spd)
			for deg_a in [-8.0, 0.0, 8.0]:
				var v_dir: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(deg_a))
				var spd_m: float = 1.04 if absf(deg_a) < 1.0 else 0.96
				projs.append({
					"pos": p_start,
					"vel": v_dir * (bow_spd * spd_m),
					"dmg": arrow_dmg,
					"col": Color("#ff88c8"),
					"piercing": false,
					"scale": 0.96,
					"sheet": SHEET_SAKURA,
					"kin": {"mode": "straight"},
					"lifetime": 1.75,
				})
			if vfx != null:
				vfx.spawn_burst(p_start, Color("#ff9cd8"), 5, 4.4, true)
			_append_ranger_bonus_arrow(projs, armor_set, p_start, dir3, bow_spd, base_dmg)

		"crossbow_clockwork":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.24, cd)
			bundle["sfx"] = "swing"
			bundle["sfx_pitch"] = 0.08
			var xbow_spd: float = maxf(18.0, proj_spd * 0.85)
			projs.append({
				"pos": p_start,
				"vel": dir3 * xbow_spd,
				"dmg": base_dmg,
				"col": Color("#ffbe48"),
				"piercing": true,
				"scale": 1.15,
				"sheet": SHEET_GEAR_LANCE,
				"kin": {"mode": "accel_lance", "accel": 42.0, "max_speed": 38.0},
				"lifetime": 1.65,
			})
			if vfx != null:
				vfx.spawn_burst(p_start, Color("#ffd464"), 8, 6.2, true)
			_append_ranger_bonus_arrow(projs, armor_set, p_start, dir3, maxf(22.0, proj_spd), base_dmg)

		"gun_supernova":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.24, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = 0.14
			var rail_spd: float = maxf(25.0, proj_spd)
			projs.append({
				"pos": p_start,
				"vel": dir3 * rail_spd,
				"dmg": base_dmg,
				"col": Color("#64ecff"),
				"piercing": false,
				"scale": 1.22,
				"sheet": SHEET_COSMIC_COMET,
				"kin": {
					"mode": "split_cluster",
					"split_at": 0.34,
					"count": 4,
					"child_speed": 16.0,
					"child_kin": {
						"mode": "homing",
						"delay": 0.05,
						"homing_dur": 1.15,
						"turn_rate": 4.2,
						"lifetime": 1.15,
					},
				},
				"lifetime": 1.50,
			})
			if vfx != null:
				vfx.spawn_burst(p_start, Color("#6cf4ff"), 9, 7.0, true)
			_append_ranger_bonus_arrow(projs, armor_set, p_start, dir3, rail_spd, base_dmg)

		# ======================================================================
		# 3. MAGE (staff_starlight, tome_verdant_spore, staff_eclipse_prism)
		# ======================================================================
		"staff_starlight":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.24, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = 0.12
			projs.append({
				"pos": p_start,
				"vel": dir3 * maxf(20.0, proj_spd),
				"dmg": base_dmg,
				"col": glow_col,
				"piercing": false,
				"scale": 1.05,
				"sheet": SHEET_STAR_BOLT,
				"kin": {"mode": "homing", "delay": 0.10, "homing_dur": 1.45, "turn_rate": 2.2},
				"lifetime": 2.0,
			})

		"tome_verdant_spore":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.26, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = 0.10
			var spore_dmg: int = maxi(10, int(round(float(base_dmg) * 0.58)))
			var spore_spd: float = maxf(14.0, proj_spd * 0.72)
			for deg_s in [-14.0, 0.0, 14.0]:
				var s_dir: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(deg_s))
				var s_vel: Vector3 = s_dir * spore_spd + Vector3(0.0, 4.6, 0.0)
				projs.append({
					"pos": p_start,
					"vel": s_vel,
					"dmg": spore_dmg,
					"col": Color("#52f588"),
					"piercing": false,
					"scale": 1.06,
					"sheet": SHEET_THORN_LOTUS,
					"kin": {
						"mode": "gravity_bounce",
						"grav": 20.0,
						"bounces": 2,
						"restitution": 0.78,
						"splash_count": 3,
						"splash_speed": 11.5,
					},
					"lifetime": 2.4,
				})
			if vfx != null:
				vfx.spawn_burst(p_start, Color("#52f588"), 7, 5.0, true)

		"staff_eclipse_prism":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.28, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = 0.06
			var beam_len: float = 18.0
			var beam_end: Vector3 = origin + dir3 * beam_len
			var beam_dmg: int = maxi(15, int(round(float(base_dmg) * 1.12)))
			_collect_ray_hits(hits, origin, beam_end, 1.40, beam_dmg, dir3 * (knock_val * 0.8), enemies, boss, false)

			if vfx != null:
				# damage=0 so VfxManager draws the scrolling chevron prism lane safely without friendly fire
				vfx.spawn_hazard_lane(origin, beam_end, 1.35, 0.42, Color("#ff62d8"), 0)
				var prism_cols: Array[Color] = [Color("#ff62d8"), Color("#ffd858"), Color("#54ecff"), Color("#a874ff")]
				for bi in range(5):
					var d_m: float = 2.4 + float(bi) * 3.6
					vfx.spawn_burst(origin + dir3 * d_m, prism_cols[bi % prism_cols.size()], 5, 5.2, true)

			# Plus 2 halt_and_snipe solar corona orbs
			var corona_dmg: int = maxi(12, int(round(float(base_dmg) * 0.65)))
			for side in [-1.0, 1.0]:
				var orb_vel: Vector3 = (right_3d * side * 0.72 + Vector3(0.0, 0.48, 0.0) + dir3 * 0.45).normalized() * 11.5
				projs.append({
					"pos": origin + right_3d * (side * 0.65) + Vector3(0.0, 0.45, 0.0),
					"vel": orb_vel,
					"dmg": corona_dmg,
					"col": Color("#ffaa3c"),
					"piercing": false,
					"scale": 1.08,
					"sheet": SHEET_ECLIPSE_CORONA,
					"kin": {
						"mode": "halt_and_snipe",
						"halt_at": 0.24,
						"fire_at": 0.62,
						"snipe_at": 0.62,
						"snipe_speed": 26.0,
					},
					"lifetime": 2.1,
				})

		"scepter_nihilus_apocalypse":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.28, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = -0.04
			var ray_len_n: float = 22.0
			var ray_end_n: Vector3 = origin + dir3 * ray_len_n
			var ray_dmg_n: int = maxi(20, int(round(float(base_dmg) * 1.18)))
			_collect_ray_hits(hits, origin, ray_end_n, 1.55, ray_dmg_n, dir3 * (knock_val * 0.85), enemies, boss, false)

			if vfx != null:
				# damage=0 so VfxManager draws the 3D crimson-violet Mini-Deathray safely without friendly fire
				vfx.spawn_hazard_lane(origin, ray_end_n, 1.48, 0.44, Color("#ff2a68"), 0)
				vfx.spawn_hazard_lane(origin + Vector3(0.0, 0.06, 0.0), ray_end_n + Vector3(0.0, 0.06, 0.0), 0.72, 0.36, Color("#b05cff"), 0)
				for ni in range(6):
					var d_nm: float = 2.6 + float(ni) * 3.5
					var b_col: Color = Color("#ff3878") if (ni % 2 == 0) else Color("#b05cff")
					vfx.spawn_burst(origin + dir3 * d_nm, b_col, 5, 5.6, true)

			var eye_sheet_n: String = SHEET_NIHILUS_EYE if (ResourceLoader.exists(SHEET_NIHILUS_EYE + "_albedo.png") or FileAccess.file_exists(ProjectSettings.globalize_path(SHEET_NIHILUS_EYE + "_albedo.png"))) else SHEET_STAR_BOLT
			var eye_dmg_n: int = maxi(14, int(round(float(base_dmg) * 0.62)))
			var eye_spd_n: float = maxf(24.0, proj_spd)
			for deg_n in [-24.0, 0.0, 24.0]:
				var e_dir: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(deg_n))
				e_dir = (e_dir + Vector3(0.0, 0.24, 0.0)).normalized()
				projs.append({
					"pos": p_start + Vector3(0.0, 0.28, 0.0),
					"vel": e_dir * eye_spd_n,
					"dmg": eye_dmg_n,
					"col": Color("#ff3878"),
					"piercing": false,
					"scale": 1.12,
					"sheet": eye_sheet_n,
					"kin": {"mode": "homing", "delay": 0.12, "homing_dur": 2.25, "turn_rate": 4.4},
					"lifetime": 2.4,
				})

		# ======================================================================
		# 4. SUMMONER BEES (staff_vespera_bee)
		# ======================================================================
		"staff_vespera_bee":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.20, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = 0.14
			var summon_slots: int = _get_p_int(player, "equip_summon_slots", 0)
			var max_bees: int = clampi(6 + summon_slots, 1, _bee_pool.size())
			var bee_dmg: int = maxi(14, base_dmg)
			var full_swarm: bool = Input.is_key_pressed(KEY_SHIFT)
			var prev_cnt: int = get_bee_count()
			var spawned_cnt: int = 0

			if full_swarm:
				for bi in range(max_bees):
					var slot: Dictionary = _bee_pool[bi]
					slot["dmg"] = bee_dmg
					if not bool(slot["active"]):
						_activate_bee_slot(slot, origin, bi, max_bees)
						spawned_cnt += 1
				bundle["sfx"] = "craft"
				bundle["toast"] = "🐝 TRIỆU HỒI ĐỦ BẦY ONG TINH LINH VÀNG (" + str(get_bee_count()) + "/" + str(max_bees) + ")!"
			else:
				for bi in range(max_bees):
					var slot2: Dictionary = _bee_pool[bi]
					slot2["dmg"] = bee_dmg
					if not bool(slot2["active"]):
						_activate_bee_slot(slot2, origin, bi, max_bees)
						spawned_cnt += 1
						break
				if spawned_cnt == 0:
					# At cap: command bees toward aim target and refresh damage
					whip_tag_pos = target_pos
					bundle["toast"] = "🐝 Bầy Ong Tinh Linh Vàng tập kích mục tiêu (" + str(prev_cnt) + "/" + str(max_bees) + ")"
				else:
					bundle["toast"] = "🐝 Ong Tinh Linh Vàng (" + str(get_bee_count()) + "/" + str(max_bees) + ")"

			if vfx != null:
				if full_swarm:
					vfx.spawn_shockwave_ring(p_pos, 5.4, Color("#ffe054"), 13.0, true)
				vfx.spawn_burst(origin + Vector3(0.0, 0.55, 0.0), Color("#ffe25e"), 10 if full_swarm else 6, 5.8, true)

		# ======================================================================
		# 5. SUMMONER WHIP (whip_soul_vine)
		# ======================================================================
		"whip_soul_vine":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.24, cd)
			bundle["slash_vfx"] = true
			bundle["slash_col"] = Color("#68ff8a")
			bundle["slash_scale"] = 1.78
			bundle["sfx"] = "swing"
			bundle["sfx_pitch"] = 0.18

			var whip_len: float = 4.8
			var whip_tip: Vector3 = origin + dir3 * whip_len
			_collect_cone_hits(hits, origin, dir3, whip_len, 0.25, base_dmg, dir3 * knock_val, enemies, boss, false)
			_apply_solar_combo_if_ready(armor_set, hits, whip_tip, base_dmg, enemies, boss, vfx, audio)

			whip_tag_timer = WHIP_TAG_DURATION
			if not hits.is_empty():
				whip_tag_pos = hits[0].get("hit_pos", whip_tip)
			else:
				whip_tag_pos = origin + dir3 * 3.6

			if vfx != null:
				vfx.spawn_hazard_lane(origin, whip_tip, 0.92, 0.24, Color("#68ff8a"), 0)
				vfx.spawn_burst(whip_tag_pos, Color("#9aff68"), 9, 6.2, true)
				if not hits.is_empty():
					vfx.spawn_floating_text(whip_tag_pos + Vector3(0.0, 0.9, 0.0), "✦ ĐÁNH DẤU +20% TRIỆU HỒI!", Color("#b8ff72"), 1.05)

		# ======================================================================
		# 6. ROGUE (dagger_shadow_kunai, chakram_blood_jester)
		# ======================================================================
		"dagger_shadow_kunai":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.18, cd)
			bundle["sfx"] = "swing"
			bundle["sfx_pitch"] = 0.22
			var stealth_k: bool = _consume_rogue_stealth(player, origin, p_pos, vfx)
			var k_spd: float = maxf(25.0, proj_spd)
			if stealth_k:
				var sk_dmg: int = maxi(10, int(round(float(base_dmg) * 0.54 * 2.2)))
				for ang_k in [-16.0, -8.0, 0.0, 8.0, 16.0]:
					var kd: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(ang_k))
					projs.append({
						"pos": p_start,
						"vel": kd * k_spd,
						"dmg": sk_dmg,
						"col": Color("#c868ff"),
						"piercing": true,
						"scale": 0.92,
						"sheet": SHEET_SWORD_WAVE,
						"kin": {"mode": "straight"},
						"lifetime": 1.45,
					})
				bundle["toast"] = "★ ÁM SÁT ×2.2 — 5 PHI TIÊU BÓNG ĐÊM!"
			else:
				var nk_dmg: int = maxi(8, int(round(float(base_dmg) * 0.58)))
				for ang_k2 in [-4.0, 4.0]:
					var kd2: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(ang_k2))
					projs.append({
						"pos": p_start,
						"vel": kd2 * k_spd,
						"dmg": nk_dmg,
						"col": Color("#9a5eff"),
						"piercing": false,
						"scale": 0.78,
						"sheet": SHEET_SWORD_WAVE,
						"kin": {"mode": "straight"},
						"lifetime": 1.35,
					})

		"chakram_blood_jester":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.22, cd)
			bundle["sfx"] = "swing"
			bundle["sfx_pitch"] = 0.15
			var stealth_c: bool = _consume_rogue_stealth(player, origin, p_pos, vfx)
			var c_spd: float = maxf(22.0, proj_spd)
			if stealth_c:
				var sc_dmg: int = maxi(14, int(round(float(base_dmg) * 0.68 * 2.2)))
				for ang_c in [-14.0, 0.0, 14.0]:
					var cd_v: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(ang_c))
					projs.append({
						"pos": p_start,
						"vel": cd_v * c_spd,
						"dmg": sc_dmg,
						"col": Color("#ff3c6e"),
						"piercing": true,
						"scale": 1.24,
						"sheet": SHEET_CRIMSON_CARD,
						"kin": {
							"mode": "boomerang",
							"out_time": 0.48,
							"hover_time": 0.10,
							"return_speed": 26.0,
							"return_pos": origin,
						},
						"lifetime": 1.50,
					})
				bundle["toast"] = "★ ÁM SÁT ×2.2 — TAM LUÂN HUYẾT QUỶ!"
			else:
				projs.append({
					"pos": p_start,
					"vel": dir3 * c_spd,
					"dmg": base_dmg,
					"col": Color("#ff4878"),
					"piercing": true,
					"scale": 1.15,
					"sheet": SHEET_CRIMSON_CARD,
					"kin": {
						"mode": "boomerang",
						"out_time": 0.48,
						"hover_time": 0.08,
						"return_speed": 24.0,
						"return_pos": origin,
					},
					"lifetime": 1.42,
				})

		# ======================================================================
		# 7. PALADIN (hammer_sun_paladin, lance_aegis_radiant)
		# ======================================================================
		"hammer_sun_paladin":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.28, cd)
			bundle["slash_vfx"] = true
			bundle["slash_col"] = Color("#ffd448")
			bundle["slash_scale"] = 1.40
			bundle["sfx"] = "swing"
			bundle["sfx_pitch"] = -0.05

			projs.append({
				"pos": p_start,
				"vel": dir3 * maxf(19.0, proj_spd),
				"dmg": base_dmg,
				"col": Color("#ffd448"),
				"piercing": true,
				"scale": 1.38,
				"sheet": SHEET_SAND_BLADE,
				"kin": {
					"mode": "boomerang",
					"out_time": 0.50,
					"hover_time": 0.12,
					"return_speed": 23.0,
					"return_pos": origin,
				},
				"lifetime": 1.50,
			})

			var zx_p: float = p_pos.x + flat_dir.x * 2.9
			var zz_p: float = p_pos.z + flat_dir.z * 2.9
			var zone_pos := Vector3(zx_p, _resolve_ground_y(zx_p, zz_p, 0.0), zz_p)
			var burn_dmg: int = maxi(10, int(round(float(base_dmg) * 0.42)))
			var pulse_heal: int = 8 if armor_set == "paladin" else 6
			_spawn_consecration_zone(zone_pos, CONSECRATION_RADIUS, CONSECRATION_DURATION, pulse_heal, burn_dmg)
			if vfx != null:
				vfx.spawn_burst(zone_pos + Vector3(0.0, 0.35, 0.0), Color("#ffe46b"), 10, 5.8, true)

		"lance_aegis_radiant":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.26, cd)
			bundle["slash_vfx"] = true
			bundle["slash_col"] = Color("#ffe478")
			bundle["slash_scale"] = 1.65
			bundle["sfx"] = "swing"
			bundle["sfx_pitch"] = 0.05

			var lance_end: Vector3 = origin + dir3 * 4.4
			_collect_ray_hits(hits, origin, lance_end, 1.30, base_dmg, dir3 * knock_val, enemies, boss, false)
			_apply_solar_combo_if_ready(armor_set, hits, lance_end, base_dmg, enemies, boss, vfx, audio)

			projs.append({
				"pos": origin + dir3 * 1.1,
				"vel": dir3 * maxf(24.0, proj_spd),
				"dmg": maxi(12, int(round(float(base_dmg) * 0.74))),
				"col": Color("#ffe478"),
				"piercing": true,
				"scale": 1.24,
				"sheet": SHEET_PRISM_LANCE,
				"kin": {"mode": "straight"},
				"lifetime": 1.35,
			})

			var shield_heal: int = 12 if armor_set == "paladin" else 8
			bundle["heal_party"] = shield_heal
			if vfx != null:
				vfx.spawn_shockwave_ring(p_pos, 4.4, Color("#ffe478"), 12.5, true)
				vfx.spawn_burst(origin + dir3 * 1.7, Color("#fff298"), 10, 6.2, true)
				vfx.spawn_floating_text(p_pos + Vector3(0.0, 1.9, 0.0), "+" + str(shield_heal) + " HP KHIÊN QUANG", Color("#ffe878"), 0.95)

		# ======================================================================
		# 8. BARD (lute_sakura_chime, harp_celestial_symphony)
		# ======================================================================
		"lute_sakura_chime":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.24, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = 0.14
			var note_dmg: int = maxi(10, int(round(float(base_dmg) * 0.48)))
			var lute_spd: float = maxf(18.0, proj_spd)
			var angles_l: Array[float] = [-7.0, 0.0, 7.0]
			for i in range(3):
				var l_dir: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(angles_l[i]))
				projs.append({
					"pos": p_start,
					"vel": l_dir * lute_spd,
					"dmg": note_dmg,
					"col": Color("#ff92d0"),
					"piercing": false,
					"scale": 0.96,
					"sheet": SHEET_SAKURA,
					"kin": {"mode": "sine_slither", "freq": 9.0, "amp": 0.92, "phase": float(i) * 2.1},
					"lifetime": 1.85,
				})
			bundle["toast"] = _cycle_bard_melody(player, armor_set, p_pos, vfx)

		"harp_celestial_symphony":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.28, cd)
			bundle["sfx"] = "heal"
			bundle["sfx_pitch"] = 0.12

			if vfx != null:
				vfx.spawn_shockwave_ring(p_pos, 6.4, Color("#ffd870"), 13.5, true)
				vfx.spawn_burst(origin + Vector3(0.0, 0.45, 0.0), Color("#ffe890"), 10, 6.2, true)
			_collect_sphere_hits(hits, origin, 4.5, maxi(10, int(round(float(base_dmg) * 0.50))), dir3 * (knock_val * 0.7), enemies, boss, false)

			var star_dmg: int = maxi(12, int(round(float(base_dmg) * 0.58)))
			var harp_spd: float = maxf(18.0, proj_spd)
			for deg_h in [-18.0, 0.0, 18.0]:
				var h_dir: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(deg_h))
				var h_vel: Vector3 = (h_dir + Vector3(0.0, 0.24, 0.0)).normalized() * harp_spd
				projs.append({
					"pos": p_start + Vector3(0.0, 0.25, 0.0),
					"vel": h_vel,
					"dmg": star_dmg,
					"col": Color("#ffe278"),
					"piercing": false,
					"scale": 1.06,
					"sheet": SHEET_STAR_BOLT,
					"kin": {"mode": "homing", "delay": 0.10, "homing_dur": 1.85, "turn_rate": 4.2},
					"lifetime": 2.10,
				})
			bundle["toast"] = _cycle_bard_melody(player, armor_set, p_pos, vfx)

		# ======================================================================
		# 9. ALCHEMIST (flask_volatile_acid, launcher_hellfire_alembic)
		# ======================================================================
		"flask_volatile_acid":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.26, cd)
			bundle["sfx"] = "place"
			bundle["sfx_pitch"] = 0.12
			var f_spd: float = maxf(14.0, proj_spd * 0.74)
			projs.append({
				"pos": p_start,
				"vel": dir3 * f_spd + Vector3(0.0, 6.0, 0.0),
				"dmg": base_dmg,
				"col": Color("#64ff58"),
				"piercing": false,
				"scale": 1.10,
				"sheet": SHEET_ROYAL_GEL,
				"kin": {
					"mode": "gravity_bounce",
					"grav": 22.0,
					"bounces": 1,
					"restitution": 0.72,
					"splash_count": 5,
					"splash_speed": 11.5,
				},
				"lifetime": 2.40,
			})
			_append_alchemist_bonus_vials(projs, armor_set, p_start, dir3, f_spd, base_dmg, Color("#7eff6e"), SHEET_ROYAL_GEL)

		"launcher_hellfire_alembic":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.30, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = -0.05
			var l_spd: float = maxf(14.0, proj_spd * 0.78)
			projs.append({
				"pos": p_start,
				"vel": dir3 * l_spd + Vector3(0.0, 2.0, 0.0),
				"dmg": base_dmg,
				"col": Color("#ff6828"),
				"piercing": false,
				"scale": 1.26,
				"sheet": SHEET_MAGMA_METEOR,
				"kin": {
					"mode": "lingering_mine",
					"burst_count": 7,
					"burst_speed": 13.0,
					"rise_speed": 0.25,
				},
				"lifetime": 1.05,
			})
			if vfx != null:
				vfx.spawn_burst(p_start, Color("#ff8238"), 8, 5.5, true)
			_append_alchemist_bonus_vials(projs, armor_set, p_start, dir3, l_spd, base_dmg, Color("#ff7c3a"), SHEET_MAGMA_METEOR)

		# ======================================================================
		# 10. REAPER (scythe_crypt_warden, scythe_samhain_harvester)
		# ======================================================================
		"scythe_crypt_warden", "scythe_samhain_harvester":
			bundle["handled"] = true
			var is_samhain: bool = (item_id == "scythe_samhain_harvester")
			var scy_col: Color = Color("#ff7630") if is_samhain else Color("#52f0d8")
			var cleave_r: float = 4.4 if is_samhain else 3.6
			bundle["trigger_attack_dur"] = maxf(0.26, cd)
			bundle["slash_vfx"] = true
			bundle["slash_col"] = scy_col
			bundle["slash_scale"] = 1.85 if is_samhain else 1.55
			bundle["sfx"] = "swing"
			bundle["sfx_pitch"] = 0.04

			_collect_sphere_hits(hits, origin, cleave_r, base_dmg, dir3 * knock_val, enemies, boss, false)
			_apply_solar_combo_if_ready(armor_set, hits, origin, base_dmg, enemies, boss, vfx, audio)

			if vfx != null:
				vfx.spawn_shockwave_ring(p_pos, cleave_r + 0.6, scy_col, 13.0, true)

			if is_samhain:
				projs.append({
					"pos": p_start,
					"vel": dir3 * maxf(21.0, proj_spd),
					"dmg": base_dmg,
					"col": scy_col,
					"piercing": true,
					"scale": 1.44,
					"sheet": SHEET_JACK_LANTERN,
					"kin": {
						"mode": "boomerang",
						"out_time": 0.52,
						"hover_time": 0.14,
						"return_speed": 26.0,
						"return_pos": origin,
					},
					"lifetime": 1.55,
				})
			else:
				var base_ang: float = atan2(flat_dir.z, flat_dir.x)
				projs.append({
					"pos": origin + flat_dir * 1.2,
					"vel": dir3 * maxf(16.0, proj_spd * 0.8),
					"dmg": maxi(12, int(round(float(base_dmg) * 0.78))),
					"col": scy_col,
					"piercing": true,
					"scale": 1.26,
					"sheet": SHEET_SOUL_SCYTHE,
					"kin": {
						"mode": "spiral_expand",
						"center": origin,
						"ang_vel": 5.4,
						"rad_vel": 6.2,
						"angle": base_ang,
						"radius": 1.35,
						"base_y": origin.y,
						"y_osc": 0.45,
					},
					"lifetime": 1.65,
				})

			# Reaper 5-Soul Harvest Gauge
			if not hits.is_empty():
				var soul_gain: int = (2 if armor_set == "reaper" else 1) * hits.size()
				var souls_now: int = _get_p_int(player, "reaper_souls", 0) + soul_gain
				if souls_now >= 5:
					_set_prop(player, "reaper_souls", 0)
					var skull_dmg: int = maxi(16, int(round(float(base_dmg) * 0.85)))
					var r_heal: int = 14 if armor_set == "reaper" else 8
					bundle["heal_party"] = r_heal
					bundle["toast"] = "☠ 5 LINH HỒN BÙNG NỔ — 4 ĐẦU LÂU OAN HỒN!"
					for si in range(4):
						var s_ang: float = float(si) * (TAU / 4.0) + 0.35
						var s_vel := Vector3(cos(s_ang) * 14.0, 3.8 + float(si % 2) * 1.8, sin(s_ang) * 14.0)
						var s_col: Color = Color("#ff466e") if (si % 2 == 0) else Color("#54f5e0")
						projs.append({
							"pos": origin + Vector3(cos(s_ang) * 0.9, 0.55, sin(s_ang) * 0.9),
							"vel": s_vel,
							"dmg": skull_dmg,
							"col": s_col,
							"piercing": false,
							"scale": 1.05,
							"sheet": SHEET_SOUL_SCYTHE,
							"kin": {"mode": "homing", "delay": 0.08, "homing_dur": 2.0, "turn_rate": 4.8},
							"lifetime": 2.20,
						})
					if vfx != null:
						vfx.spawn_burst(origin + Vector3(0.0, 0.8, 0.0), Color("#62ffe8"), 14, 7.2, true)
						vfx.spawn_floating_text(p_pos + Vector3(0.0, 2.0, 0.0), "☠ 5 LINH HỒN! +" + str(r_heal) + " HP", Color("#62ffe8"), 1.2)
				else:
					_set_prop(player, "reaper_souls", souls_now)

		# ======================================================================
		# 11. CHRONOMANCER (orb_chrono_pendulum, scepter_omega_singularity)
		# ======================================================================
		"orb_chrono_pendulum":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.24, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = 0.14

			var piv: Vector3 = origin + flat_dir * 3.8
			var ang_c: float = atan2(origin.z - piv.z, origin.x - piv.x)
			projs.append({
				"pos": origin,
				"vel": dir3 * maxf(18.0, proj_spd),
				"dmg": maxi(12, int(round(float(base_dmg) * 0.72))),
				"col": Color("#72c8ff"),
				"piercing": true,
				"scale": 1.16,
				"sheet": SHEET_GEAR_LANCE,
				"kin": {
					"mode": "pendulum_arc",
					"pivot": piv,
					"a0": ang_c - 1.25,
					"a1": ang_c + 1.25,
					"radius": 3.8,
					"dur": 0.72,
					"base_y": origin.y,
				},
				"lifetime": 0.78,
			})
			projs.append({
				"pos": p_start,
				"vel": dir3 * maxf(20.0, proj_spd),
				"dmg": base_dmg,
				"col": Color("#9ce2ff"),
				"piercing": true,
				"scale": 1.18,
				"sheet": SHEET_GEAR_LANCE,
				"kin": {
					"mode": "time_freeze_resume",
					"freeze_at": 0.28,
					"freeze_dur": 0.37,
					"resume_at": 0.65,
					"resume_mult": 1.72,
				},
				"lifetime": 1.85,
			})
			_apply_chrono_slow(target_pos, 3.8, 2.2, enemies, vfx)

		"scepter_omega_singularity":
			bundle["handled"] = true
			bundle["trigger_attack_dur"] = maxf(0.28, cd)
			bundle["sfx"] = "magic"
			bundle["sfx_pitch"] = 0.08
			bundle["dash_cdr_refund"] = 0.50 if armor_set == "chronomancer" else 0.35

			var star_dmg: int = maxi(12, int(round(float(base_dmg) * 0.56)))
			for pi in range(5):
				var p_ang: float = float(pi) * (TAU / 5.0)
				var ring_pt: Vector3 = target_pos + Vector3(cos(p_ang) * 2.55, 0.45 + sin(p_ang * 2.0) * 0.55, sin(p_ang) * 2.55)
				var out_v: Vector3 = (ring_pt - target_pos).normalized() * 6.4
				projs.append({
					"pos": ring_pt,
					"vel": out_v,
					"dmg": star_dmg,
					"col": Color("#98a8ff"),
					"piercing": false,
					"scale": 1.08,
					"sheet": SHEET_OMEGA_XBLADE,
					"kin": {
						"mode": "halt_and_snipe",
						"halt_at": 0.25,
						"fire_at": 0.72,
						"snipe_at": 0.72,
						"snipe_speed": 26.0,
					},
					"lifetime": 1.90,
				})

			if vfx != null:
				vfx.spawn_shockwave_ring(Vector3(target_pos.x, maxf(0.0, target_pos.y - 0.5), target_pos.z), 5.4, Color("#88a4ff"), 12.5, true)
				vfx.spawn_burst(target_pos, Color("#9ee2ff"), 12, 6.8, true)

			var slowed_cnt: int = _apply_chrono_slow(target_pos, 6.2, 3.5, enemies, vfx)
			if slowed_cnt > 0:
				bundle["toast"] = "⧖ DỊCH CHUYỂN THỜI KHÔNG — LÀM CHẬM 40% (" + str(slowed_cnt) + " mục tiêu)!"

		_:
			# ==================================================================
			# UNIVERSAL DATA-DRIVEN 11-CLASS & ENGINEER WEAPON DISPATCH (3,000+ ITEMS!)
			# ==================================================================
			_execute_generic_class_weapon(
				bundle, projs, hits, item_id, info, player, p_pos, origin, target_pos,
				dir3, right_3d, p_start, base_dmg, cd, glow_col, proj_spd, knock_val, armor_set, enemies, boss, vfx
			)

	return bundle


func _execute_generic_class_weapon(
	bundle: Dictionary,
	projs: Array[Dictionary],
	hits: Array[Dictionary],
	_item_id: String,
	info: Dictionary,
	player: Variant,
	p_pos: Vector3,
	origin: Vector3,
	target_pos: Vector3,
	dir3: Vector3,
	right_3d: Vector3,
	p_start: Vector3,
	base_dmg: int,
	cd: float,
	glow_col: Color,
	proj_spd: float,
	knock_val: float,
	armor_set: String,
	enemies: Array,
	boss: Variant,
	vfx: VfxManager
) -> void:
	var kind_s: String = String(info.get("kind", "melee")).to_lower()
	var w_cls: String = String(info.get("weapon_class", "")).to_lower()
	var p_cnt: int = maxi(1, int(info.get("proj_count", 1)))
	var sp_deg: float = float(info.get("spread_deg", 10.0))
	var kin_mode: String = String(info.get("kin_mode", "straight"))
	var sheet_p: String = String(info.get("proj_sheet", ""))
	bundle["handled"] = true
	bundle["trigger_attack_dur"] = maxf(0.18, cd)
	bundle["slash_col"] = glow_col

	# --- CLASS #11: ENGINEER (Kỹ Sư Cơ Khí Aether) ---
	if kind_s == "engineer_turret" or (w_cls == "engineer" and kind_s == "engineer_turret"):
		bundle["sfx"] = "craft"
		bundle["sfx_pitch"] = 0.14
		var max_turrets: int = clampi(2 + _get_p_int(player, "equip_turret_slots", 0), 1, MAX_TURRET_POOL)
		var place_p: Vector3 = p_pos + Vector3(dir3.x, 0.0, dir3.z).normalized() * 2.6
		place_p.y = _resolve_ground_y(place_p.x, place_p.z, p_pos.y)
		var deployed: int = _deploy_engineer_turret(place_p, base_dmg, glow_col, max_turrets, vfx)
		bundle["toast"] = "⚙ ĐÃ TRIỂN KHAI THÁP PHÁO TỰ ĐỘNG (" + str(deployed) + "/" + str(max_turrets) + ")!"
		return

	if kind_s == "engineer_wrench":
		bundle["slash_vfx"] = true
		bundle["slash_scale"] = 1.45
		bundle["sfx"] = "swing"
		bundle["sfx_pitch"] = 0.06
		var rng_w: float = float(info.get("range", 3.6))
		_collect_sphere_hits(hits, origin + dir3 * (rng_w * 0.55), rng_w * 0.65, base_dmg, dir3 * knock_val, enemies, boss, false)
		var oc_cnt: int = _overclock_nearby_turrets(p_pos, 5.2, 6.0, vfx)
		if oc_cnt > 0:
			bundle["toast"] = "⚡ ÉP XUNG " + str(oc_cnt) + " THÁP PHÁO (+55% TỐC BẮN 6s)!"
		if vfx != null:
			vfx.spawn_burst(origin + dir3 * 1.5, glow_col, 8, 5.6, true)
		return

	if kind_s == "engineer_drone":
		bundle["sfx"] = "magic"
		bundle["sfx_pitch"] = 0.24
		var max_dr: int = clampi(2 + _get_p_int(player, "equip_turret_slots", 0) + _get_p_int(player, "equip_summon_slots", 0), 1, MAX_DRONE_POOL)
		var dr_cnt: int = _deploy_engineer_drone(p_pos, base_dmg, glow_col, max_dr, vfx)
		bundle["toast"] = "🛸 KÍCH HOẠT DRONE HỘ VỆ CƠ KHÍ (" + str(dr_cnt) + "/" + str(max_dr) + ")!"
		return

	if kind_s == "engineer_railgun":
		bundle["sfx"] = "boss_explode"
		bundle["sfx_pitch"] = 0.28
		var beam_len: float = float(info.get("beam_range", 24.0))
		var seg_b: Vector3 = origin + dir3 * beam_len
		_collect_ray_hits(hits, origin, seg_b, 1.35, int(round(float(base_dmg) * 1.25)), dir3 * (knock_val * 1.2), enemies, boss, false)
		if vfx != null:
			vfx.spawn_hazard_lane(origin + dir3 * 0.6, seg_b, 0.62, 0.42, glow_col, 0)
			vfx.spawn_shockwave_ring(Vector3(p_pos.x, p_pos.y + 0.2, p_pos.z), 5.0, glow_col, 15.0, true)
			vfx.spawn_burst(origin + dir3 * 1.2, glow_col, 10, 7.5, true)
		projs.append({
			"pos": p_start, "vel": dir3 * maxf(34.0, proj_spd), "dmg": maxi(12, int(round(float(base_dmg) * 0.65))),
			"col": glow_col, "piercing": true, "scale": 1.22,
			"sheet": sheet_p if sheet_p != "" else SHEET_GEAR_LANCE,
			"kin": {"mode": "accel_lance"}, "lifetime": 0.95,
		})
		return

	if kind_s == "engineer_tesla" or kind_s == "engineer":
		bundle["sfx"] = "magic"
		bundle["sfx_pitch"] = 0.22
		var arc_n: int = maxi(2, p_cnt)
		var arc_scale: float = 0.56 if arc_n >= 4 else (0.68 if arc_n == 3 else 0.78)
		for ai in range(arc_n):
			var a_off: float = (float(ai) - float(arc_n - 1) * 0.5) * deg_to_rad(maxf(8.0, sp_deg))
			var adir: Vector3 = dir3.rotated(Vector3.UP, a_off).normalized()
			projs.append({
				"pos": p_start, "vel": adir * maxf(24.0, proj_spd), "dmg": maxi(10, int(round(float(base_dmg) * arc_scale))),
				"col": glow_col, "piercing": true, "scale": 1.15,
				"sheet": sheet_p if sheet_p != "" else SHEET_GEAR_LANCE,
				"kin": {"mode": "zigzag_bolt"}, "lifetime": 1.15,
			})
		if vfx != null:
			vfx.spawn_burst(p_start, glow_col, 8, 6.2, true)
		return

	if kind_s == "engineer_mine":
		bundle["sfx"] = "craft"
		bundle["sfx_pitch"] = -0.05
		var mine_n: int = maxi(1, p_cnt)
		var mine_scale: float = 0.65 if mine_n >= 3 else (0.82 if mine_n == 2 else 1.10)
		for mi in range(mine_n):
			var m_off: float = (float(mi) - float(mine_n - 1) * 0.5) * deg_to_rad(14.0)
			var mdir: Vector3 = dir3.rotated(Vector3.UP, m_off).normalized()
			projs.append({
				"pos": p_start, "vel": mdir * maxf(14.0, proj_spd * 0.72) + Vector3(0.0, 2.8, 0.0),
				"dmg": maxi(12, int(round(float(base_dmg) * mine_scale))), "col": glow_col, "piercing": false, "scale": 1.24,
				"sheet": sheet_p if sheet_p != "" else SHEET_MAGMA_METEOR,
				"kin": {"mode": "lingering_mine"}, "lifetime": 4.2,
			})
		return

	# --- UNIVERSAL 10-CLASS DATA-DRIVEN FALLBACKS ---
	if kind_s == "melee_zenith" or kind_s == "melee_wave" or kind_s == "melee" or w_cls == "melee":
		bundle["slash_vfx"] = true
		bundle["slash_scale"] = 1.55
		bundle["sfx"] = "swing"
		var rng_m: float = float(info.get("range", 3.6))
		_collect_sphere_hits(hits, origin + dir3 * (rng_m * 0.55), rng_m * 0.72, base_dmg, dir3 * knock_val, enemies, boss, false)
		_apply_solar_combo_if_ready(armor_set, hits, origin + dir3 * 2.0, base_dmg, enemies, boss, vfx, null)
		var wave_n: int = maxi(1, p_cnt)
		for wi in range(wave_n):
			var wa: float = (float(wi) - float(wave_n - 1) * 0.5) * deg_to_rad(sp_deg)
			var wd: Vector3 = dir3.rotated(Vector3.UP, wa).normalized()
			projs.append({
				"pos": p_start, "vel": wd * maxf(22.0, proj_spd), "dmg": maxi(12, int(round(float(base_dmg) * 0.72))),
				"col": glow_col, "piercing": true, "scale": 1.22,
				"sheet": sheet_p if sheet_p != "" else SHEET_SWORD_WAVE,
				"kin": {"mode": kin_mode}, "lifetime": 1.15,
			})
	elif kind_s == "paladin" or w_cls == "paladin":
		bundle["slash_vfx"] = true
		bundle["slash_scale"] = 1.65
		bundle["sfx"] = "swing"
		_collect_sphere_hits(hits, origin + dir3 * 2.1, 2.8, base_dmg, dir3 * (knock_val * 1.15), enemies, boss, false)
		var z_c := Vector3(target_pos.x, _resolve_ground_y(target_pos.x, target_pos.z, p_pos.y), target_pos.z)
		_spawn_consecration_zone(z_c, CONSECRATION_RADIUS, CONSECRATION_DURATION, 5, maxi(12, int(round(float(base_dmg) * 0.35))))
		projs.append({
			"pos": p_start, "vel": dir3 * maxf(22.0, proj_spd), "dmg": maxi(14, int(round(float(base_dmg) * 0.78))),
			"col": glow_col, "piercing": true, "scale": 1.25,
			"sheet": sheet_p if sheet_p != "" else SHEET_PRISM_LANCE,
			"kin": {"mode": "accel_lance"}, "lifetime": 1.1,
		})
	elif kind_s == "bard" or w_cls == "bard":
		bundle["sfx"] = "magic"
		bundle["sfx_pitch"] = 0.20
		if player != null and player is Object and (player as Object).has_method("trigger_bard_melody"):
			(player as Object).call("trigger_bard_melody", -1, 8.5)
		var note_n: int = maxi(2, p_cnt)
		for bi in range(note_n):
			var ba: float = (float(bi) - float(note_n - 1) * 0.5) * deg_to_rad(maxf(9.0, sp_deg))
			var bd: Vector3 = dir3.rotated(Vector3.UP, ba).normalized()
			projs.append({
				"pos": p_start, "vel": bd * maxf(21.0, proj_spd), "dmg": maxi(12, int(round(float(base_dmg) * 0.78))),
				"col": glow_col, "piercing": true, "scale": 1.16,
				"sheet": sheet_p if sheet_p != "" else SHEET_SAKURA,
				"kin": {"mode": "sine_slither"}, "lifetime": 1.25,
			})
	elif kind_s == "reaper" or w_cls == "reaper":
		bundle["slash_vfx"] = true
		bundle["slash_scale"] = 1.75
		bundle["sfx"] = "swing"
		_collect_sphere_hits(hits, p_pos + Vector3(0.0, 1.0, 0.0), 4.0, base_dmg, dir3 * knock_val, enemies, boss, false)
		projs.append({
			"pos": p_start, "vel": dir3 * maxf(22.0, proj_spd), "dmg": maxi(14, int(round(float(base_dmg) * 0.80))),
			"col": glow_col, "piercing": true, "scale": 1.25,
			"sheet": sheet_p if sheet_p != "" else SHEET_SOUL_SCYTHE,
			"kin": {"mode": "boomerang", "out_time": 0.45, "hover_time": 0.08, "return_speed": 28.0, "return_pos": origin},
			"lifetime": 1.35,
		})
	elif kind_s == "rogue" or w_cls == "rogue":
		bundle["sfx"] = "swing"
		bundle["sfx_pitch"] = 0.25
		var r_mult: float = 1.0
		if _get_p_float(player, "rogue_stealth", 0.0) >= 0.95:
			r_mult = 2.0
			_set_prop(player, "rogue_stealth", 0.0)
			bundle["dash_cdr_refund"] = 0.45
		var kn_n: int = maxi(2, p_cnt)
		var kn_scale: float = 0.55 if kn_n >= 4 else (0.62 if kn_n == 3 else 0.72)
		for ki in range(kn_n):
			var ka: float = (float(ki) - float(kn_n - 1) * 0.5) * deg_to_rad(maxf(7.0, sp_deg))
			var kd: Vector3 = dir3.rotated(Vector3.UP, ka).normalized()
			projs.append({
				"pos": p_start + right_3d * ((float(ki) - 0.5) * 0.2), "vel": kd * maxf(28.0, proj_spd),
				"dmg": maxi(10, int(round(float(base_dmg) * r_mult * kn_scale))),
				"col": glow_col, "piercing": true, "scale": 1.12,
				"sheet": sheet_p if sheet_p != "" else SHEET_CRIMSON_CARD,
				"kin": {"mode": kin_mode}, "lifetime": 1.05,
			})
	elif kind_s == "alchemist" or w_cls == "alchemist":
		bundle["sfx"] = "magic"
		var fl_n: int = maxi(1, p_cnt) + (2 if armor_set == "alchemist" else 0)
		var fl_scale: float = 0.58 if fl_n >= 4 else (0.68 if fl_n == 3 else (0.78 if fl_n == 2 else 1.0))
		for fi in range(fl_n):
			var fa: float = (float(fi) - float(fl_n - 1) * 0.5) * deg_to_rad(14.0)
			var fd: Vector3 = dir3.rotated(Vector3.UP, fa).normalized()
			projs.append({
				"pos": p_start, "vel": fd * maxf(18.0, proj_spd) + Vector3(0.0, 2.2, 0.0),
				"dmg": maxi(10, int(round(float(base_dmg) * fl_scale))),
				"col": glow_col, "piercing": false, "scale": 1.18,
				"sheet": sheet_p if sheet_p != "" else SHEET_MAGMA_METEOR,
				"kin": {"mode": "gravity_bounce"}, "lifetime": 1.6,
			})
	elif kind_s == "chronomancer" or w_cls == "chronomancer":
		bundle["sfx"] = "magic"
		_apply_chrono_slow(target_pos, 5.5, 3.0, enemies, vfx)
		bundle["dash_cdr_refund"] = 0.25
		var ch_n: int = maxi(2, p_cnt)
		var ch_scale: float = 0.56 if ch_n >= 4 else (0.64 if ch_n == 3 else 0.76)
		for ci in range(ch_n):
			var ca: float = (float(ci) - float(ch_n - 1) * 0.5) * deg_to_rad(maxf(8.0, sp_deg))
			var cd_v: Vector3 = dir3.rotated(Vector3.UP, ca).normalized()
			projs.append({
				"pos": p_start, "vel": cd_v * maxf(24.0, proj_spd), "dmg": maxi(10, int(round(float(base_dmg) * ch_scale))),
				"col": glow_col, "piercing": true, "scale": 1.16,
				"sheet": sheet_p if sheet_p != "" else SHEET_OMEGA_XBLADE,
				"kin": {"mode": "homing"}, "lifetime": 1.35,
			})
	elif kind_s == "summoner_bee":
		bundle["sfx"] = "magic"
		bundle["sfx_pitch"] = 0.14
		var summon_slots_b: int = _get_p_int(player, "equip_summon_slots", 0)
		var base_cap_b: int = int(info.get("max_summons", 5))
		var max_bees_b: int = clampi(base_cap_b + summon_slots_b, 1, _bee_pool.size())
		var bee_dmg_b: int = maxi(12, base_dmg)
		var full_swarm_b: bool = Input.is_key_pressed(KEY_SHIFT)
		var spawned_b: int = 0
		for bi in range(max_bees_b):
			var slot_b: Dictionary = _bee_pool[bi]
			slot_b["dmg"] = bee_dmg_b
			if not bool(slot_b["active"]):
				_activate_bee_slot(slot_b, origin, bi, max_bees_b)
				spawned_b += 1
				if not full_swarm_b:
					break
		whip_tag_pos = target_pos
		if spawned_b > 0:
			bundle["toast"] = "🐝 Triệu hồi " + String(info.get("name", "Ong Cơ Khí")) + " (" + str(get_bee_count()) + "/" + str(max_bees_b) + ")!"
		else:
			bundle["toast"] = "🐝 Bầy Ong Tập Kích mục tiêu (" + str(get_bee_count()) + "/" + str(max_bees_b) + ")!"
		if vfx != null:
			vfx.spawn_burst(origin + Vector3(0.0, 0.55, 0.0), glow_col, 8, 5.4, true)
	elif kind_s == "summoner_whip" or w_cls == "summoner":
		bundle["slash_vfx"] = true
		bundle["sfx"] = "swing"
		whip_tag_timer = WHIP_TAG_DURATION
		whip_tag_pos = target_pos
		_collect_sphere_hits(hits, origin + dir3 * 2.6, 2.9, base_dmg, dir3 * knock_val, enemies, boss, true)
		projs.append({
			"pos": p_start, "vel": dir3 * maxf(22.0, proj_spd), "dmg": maxi(12, int(round(float(base_dmg) * 0.72))),
			"col": glow_col, "piercing": true, "scale": 1.14,
			"sheet": sheet_p if sheet_p != "" else SHEET_BEE,
			"kin": {"mode": "homing"}, "lifetime": 1.3,
		})
	else:
		# Ranger / Mage / General Ranged projectile volley
		bundle["sfx"] = "magic" if (w_cls == "mage" or kind_s == "mage") else "swing"
		var shot_n: int = maxi(1, p_cnt)
		var def_sh: String = SHEET_COSMIC_COMET if (w_cls == "mage" or kind_s == "mage") else SHEET_STAR_BOLT
		for si in range(shot_n):
			var sa: float = (float(si) - float(shot_n - 1) * 0.5) * deg_to_rad(sp_deg)
			var sd: Vector3 = dir3.rotated(Vector3.UP, sa).normalized()
			projs.append({
				"pos": p_start, "vel": sd * maxf(24.0, proj_spd),
				"dmg": maxi(12, int(round(float(base_dmg) * (0.78 if shot_n > 1 else 1.0)))),
				"col": glow_col, "piercing": (w_cls == "mage" or shot_n == 1),
				"scale": 1.15, "sheet": sheet_p if sheet_p != "" else def_sh,
				"kin": {"mode": kin_mode}, "lifetime": 1.30,
			})


func _deploy_engineer_turret(place_p: Vector3, dmg: int, col: Color, max_slots: int, vfx: VfxManager) -> int:
	var pick_idx: int = -1
	var oldest_life: float = 999999.0
	var active_cnt: int = 0
	for i in range(mini(max_slots, _turret_pool.size())):
		var t: Dictionary = _turret_pool[i]
		if bool(t["active"]):
			active_cnt += 1
			if float(t["life"]) < oldest_life:
				oldest_life = float(t["life"])
				pick_idx = i
		elif pick_idx == -1 or active_cnt < max_slots:
			pick_idx = i
			break
	if pick_idx < 0:
		pick_idx = 0
	var slot: Dictionary = _turret_pool[pick_idx]
	slot["active"] = true
	slot["pos"] = place_p
	slot["life"] = TURRET_LIFETIME
	slot["fire_cd"] = 0.12
	slot["overclock"] = 0.0
	slot["dmg"] = maxi(14, int(round(float(dmg) * 0.72)))
	slot["col"] = col
	var tmi: MeshInstance3D = slot["node"] as MeshInstance3D
	var tsh: MeshInstance3D = slot["shadow"] as MeshInstance3D
	var tmat: ShaderMaterial = slot["mat"] as ShaderMaterial
	if tmat != null:
		tmat.set_shader_parameter("emissive_tint", col)
	if tmi != null and is_instance_valid(tmi):
		tmi.visible = true
		tmi.position = place_p + Vector3(0.0, 0.72, 0.0)
	if tsh != null and is_instance_valid(tsh):
		tsh.visible = true
		tsh.position = Vector3(place_p.x, place_p.y + 0.03, place_p.z)
	if vfx != null:
		vfx.spawn_shockwave_ring(place_p, 3.8, col, 12.0, true)
		vfx.spawn_burst(place_p + Vector3(0.0, 0.7, 0.0), col, 10, 5.4, true)
	return get_turret_count()


func _overclock_nearby_turrets(ref_pos: Vector3, radius: float, dur: float, vfx: VfxManager) -> int:
	var boosted: int = 0
	for t in _turret_pool:
		if not bool(t["active"]):
			continue
		var tp: Vector3 = t["pos"]
		if Vector2(tp.x - ref_pos.x, tp.z - ref_pos.z).length() <= radius:
			t["overclock"] = maxf(float(t["overclock"]), dur)
			t["life"] = minf(TURRET_LIFETIME, float(t["life"]) + 8.0)
			boosted += 1
			if vfx != null:
				vfx.spawn_burst(tp + Vector3(0.0, 1.0, 0.0), Color("#ffe45e"), 10, 5.8, true)
				vfx.spawn_shockwave_ring(tp, 3.2, Color("#ffe45e"), 12.0, true)
	return boosted


func _deploy_engineer_drone(p_pos: Vector3, dmg: int, col: Color, max_slots: int, vfx: VfxManager) -> int:
	var pick_idx: int = -1
	for i in range(mini(max_slots, _drone_pool.size())):
		if not bool(_drone_pool[i]["active"]):
			pick_idx = i
			break
	if pick_idx < 0:
		pick_idx = 0
	var slot: Dictionary = _drone_pool[pick_idx]
	slot["active"] = true
	slot["pos"] = p_pos + Vector3(cos(float(slot["phase"])) * 1.9, 2.2, sin(float(slot["phase"])) * 1.9)
	slot["fire_cd"] = 0.15
	slot["dmg"] = maxi(12, int(round(float(dmg) * 0.58)))
	slot["col"] = col
	var dmi: MeshInstance3D = slot["node"] as MeshInstance3D
	var dsh: MeshInstance3D = slot["shadow"] as MeshInstance3D
	var dmat: ShaderMaterial = slot["mat"] as ShaderMaterial
	if dmat != null:
		dmat.set_shader_parameter("emissive_tint", col)
	if dmi != null and is_instance_valid(dmi):
		dmi.visible = true
		dmi.position = slot["pos"]
	if dsh != null and is_instance_valid(dsh):
		dsh.visible = true
	if vfx != null:
		vfx.spawn_burst(slot["pos"], col, 8, 5.2, true)
	return get_drone_count()


func _step_engineer_units(
	delta: float,
	p_pos: Vector3,
	enemies: Array,
	boss: Variant,
	cam: Camera3D,
	vfx: VfxManager,
	qa_mode: bool
) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	var cam_b: Basis = cam.global_basis.orthonormalized() if (cam != null and is_instance_valid(cam)) else Basis.IDENTITY
	var pitch_row: float = 0.0
	if cam != null and is_instance_valid(cam):
		var cam_p: float = rad_to_deg(-cam.global_rotation.x)
		if cam_p >= 24.0:
			pitch_row = 1.0
		elif cam_p <= -8.0:
			pitch_row = 2.0

	# Nearest valid target center for auto-aiming turrets & drones
	var best_tgt_pos := Vector3.ZERO
	var best_tgt_type: String = ""
	var best_e_idx: int = -1
	var best_part_id: String = ""
	var best_d2: float = TURRET_AGGRO_RANGE * TURRET_AGGRO_RANGE
	if _is_boss_alive(boss):
		if _boss_has_multi_parts(boss):
			for bp in _get_boss_active_parts(boss):
				var bpc: Vector3 = bp.get("center", _get_target_center(boss))
				var d2b: float = p_pos.distance_squared_to(bpc)
				if d2b < best_d2:
					best_d2 = d2b
					best_tgt_pos = bpc
					best_tgt_type = "boss"
					best_part_id = String(bp.get("part_id", ""))
		else:
			var bc: Vector3 = _get_target_center(boss)
			var d2b2: float = p_pos.distance_squared_to(bc)
			if d2b2 < best_d2:
				best_d2 = d2b2
				best_tgt_pos = bc
				best_tgt_type = "boss"
				best_part_id = ""
	for ei in range(enemies.size()):
		var e: Variant = enemies[ei]
		if _is_enemy_alive(e):
			var ec: Vector3 = _get_target_center(e)
			var d2e: float = p_pos.distance_squared_to(ec)
			if d2e < best_d2:
				best_d2 = d2e
				best_tgt_pos = ec
				best_tgt_type = "enemy"
				best_e_idx = ei

	# 1. Step Engineer Auto-Turrets
	for t in _turret_pool:
		if not bool(t["active"]):
			continue
		var life_t: float = float(t["life"]) - (0.0 if qa_mode else delta)
		t["life"] = life_t
		var tmi: MeshInstance3D = t["node"] as MeshInstance3D
		var tsh: MeshInstance3D = t["shadow"] as MeshInstance3D
		var tmat: ShaderMaterial = t["mat"] as ShaderMaterial
		if life_t <= 0.0:
			t["active"] = false
			if tmi != null:
				tmi.visible = false
			if tsh != null:
				tsh.visible = false
			continue
		var oc: float = maxf(0.0, float(t["overclock"]) - delta)
		t["overclock"] = oc
		var tp: Vector3 = t["pos"]
		if tmi != null and is_instance_valid(tmi):
			tmi.position = tp + Vector3(0.0, 0.72, 0.0)
			tmi.global_basis = cam_b
		if tsh != null and is_instance_valid(tsh):
			tsh.position = Vector3(tp.x, tp.y + 0.03, tp.z)
		var fcd: float = float(t["fire_cd"]) - delta * (1.55 if oc > 0.0 else 1.0)
		var firing_now: bool = false
		if not qa_mode and best_tgt_type != "" and fcd <= 0.0:
			fcd = 0.42
			firing_now = true
			var muzzle: Vector3 = tp + Vector3(0.0, 1.05, 0.0)
			var tcol: Color = Color("#ffe45e") if oc > 0.0 else (t["col"] as Color)
			if vfx != null:
				vfx.spawn_hazard_lane(muzzle, best_tgt_pos, 0.28, 0.16, tcol, 0)
				vfx.spawn_burst(best_tgt_pos, tcol, 4, 4.0, true)
			out.append({
				"type": "hit",
				"target_type": best_tgt_type,
				"enemy_idx": best_e_idx,
				"part_id": best_part_id,
				"dmg": int(t["dmg"]),
				"hit_pos": best_tgt_pos,
				"knock": (best_tgt_pos - muzzle).normalized() * 1.8,
				"is_summon": true,
			})
		t["fire_cd"] = fcd
		if tmat != null:
			var aim_c: int = int(floor(fmod(_time_acc * (7.0 if oc > 0.0 else 3.5), 4.0))) * 2 + (1 if firing_now else 0)
			tmat.set_shader_parameter("col_idx", float(aim_c % 8))
			tmat.set_shader_parameter("row_idx", pitch_row)
			tmat.set_shader_parameter("emissive_energy", 2.05 if oc > 0.0 else 1.55)

	# 2. Step Engineer Orbiting Gyro-Drones
	for d in _drone_pool:
		if not bool(d["active"]):
			continue
		var ph: float = float(d["phase"]) + delta * 1.85
		d["phase"] = ph
		var goal: Vector3 = p_pos + Vector3(cos(ph) * 2.15, 2.25 + sin(ph * 2.2) * 0.28, sin(ph) * 2.15)
		var dp: Vector3 = (d["pos"] as Vector3).lerp(goal, minf(1.0, delta * 9.0))
		d["pos"] = dp
		var dmi: MeshInstance3D = d["node"] as MeshInstance3D
		var dsh: MeshInstance3D = d["shadow"] as MeshInstance3D
		var dmat: ShaderMaterial = d["mat"] as ShaderMaterial
		if dmi != null and is_instance_valid(dmi):
			dmi.position = dp
			dmi.global_basis = cam_b
		if dsh != null and is_instance_valid(dsh):
			var dgy: float = _resolve_ground_y(dp.x, dp.z, p_pos.y)
			dsh.position = Vector3(dp.x, dgy + 0.025, dp.z)
		if dmat != null:
			dmat.set_shader_parameter("col_idx", float(int(floor(_time_acc * 12.0 + ph)) % 8))
			dmat.set_shader_parameter("row_idx", pitch_row)
		var dfcd: float = float(d["fire_cd"]) - delta
		if not qa_mode and best_tgt_type != "" and dfcd <= 0.0:
			dfcd = 0.56
			var dcol: Color = d["col"] as Color
			if vfx != null:
				vfx.spawn_hazard_lane(dp, best_tgt_pos, 0.22, 0.14, dcol, 0)
			out.append({
				"type": "hit",
				"target_type": best_tgt_type,
				"enemy_idx": best_e_idx,
				"part_id": best_part_id,
				"dmg": int(d["dmg"]),
				"hit_pos": best_tgt_pos,
				"knock": Vector3.ZERO,
				"is_summon": true,
			})
		d["fire_cd"] = dfcd

	return out


func seed_engineer_qa_showcase(player_pos: Vector3, target_pos: Vector3, cam: Camera3D, vfx: VfxManager) -> void:
	setup()
	clear_all()
	var offsets: Array[Vector3] = [Vector3(-2.6, 0.0, -1.4), Vector3(2.6, 0.0, -1.4), Vector3(0.0, 0.0, -2.9)]
	var cols: Array[Color] = [Color("#ffaa38"), Color("#4ef2ff"), Color("#ffe45e")]
	for i in range(3):
		var tp: Vector3 = player_pos + offsets[i]
		tp.y = _resolve_ground_y(tp.x, tp.z, player_pos.y)
		_deploy_engineer_turret(tp, 48, cols[i], 4, vfx)
		if i == 0:
			_turret_pool[0]["overclock"] = 6.0
		if vfx != null:
			vfx.spawn_hazard_lane(tp + Vector3(0.0, 1.05, 0.0), target_pos, 0.34, 2.5, cols[i], 0)
	for j in range(3):
		_deploy_engineer_drone(player_pos, 34, Color("#56f2ff"), 4, vfx)
	_step_engineer_units(0.05, player_pos, [], null, cam, vfx, true)


func step_system(
	delta: float,
	player: Variant,
	enemies: Array,
	boss: Variant,
	cam: Camera3D,
	vfx: VfxManager,
	_audio: AudioManager,
	qa_mode: bool = false
) -> Array[Dictionary]:
	setup()
	_time_acc += delta
	whip_tag_timer = maxf(0.0, whip_tag_timer - delta)

	# Decay Chronomancer slow map
	if not enemy_slow_map.is_empty():
		var expired_keys: Array[Variant] = []
		for k in enemy_slow_map.keys():
			var rem: float = float(enemy_slow_map[k]) - delta
			if rem <= 0.0:
				expired_keys.append(k)
			else:
				enemy_slow_map[k] = rem
		for ek in expired_keys:
			enemy_slow_map.erase(ek)

	var actions: Array[Dictionary] = []
	var p_pos: Vector3 = _get_prop(player, "pos3", Vector3.ZERO)
	var armor_set: String = String(_get_prop(player, "active_armor_set", ""))

	# 1. Step Bard Aura Halo Ring + Periodic Sinh Menh Pulse
	var bard_t: float = _get_p_float(player, "bard_melody_timer", 0.0)
	var bard_idx: int = _get_p_int(player, "bard_melody_idx", 0)
	if _bard_aura_ring != null and is_instance_valid(_bard_aura_ring):
		if bard_t > 0.0 or _bard_qa_forced:
			_bard_aura_ring.visible = true
			_bard_aura_ring.position = p_pos + Vector3(0.0, 0.34 + sin(_time_acc * 3.4) * 0.05, 0.0)
			_bard_aura_ring.rotation.y += delta * 2.1
			_bard_aura_ring.rotation.x = sin(_time_acc * 2.2) * 0.14
			var halo_col: Color = MELODY_COLORS[posmod(bard_idx, 3)]
			if armor_set == "bard" or _bard_qa_forced:
				halo_col = Color("#ff8cd8").lerp(Color("#ffe278"), 0.5 + 0.5 * sin(_time_acc * 3.5))
			_bard_aura_mat.albedo_color = Color(halo_col.r, halo_col.g, halo_col.b, 0.78)
			_bard_aura_mat.emission = halo_col

			if not qa_mode and bard_t > 0.0 and (bard_idx == 2 or armor_set == "bard"):
				_bard_regen_cd -= delta
				if _bard_regen_cd <= 0.0:
					_bard_regen_cd = 1.0
					var h_amt: int = 8 if armor_set == "bard" else 6
					var m_amt: float = 11.0 if armor_set == "bard" else 8.0
					actions.append({
						"type": "heal",
						"amount": h_amt,
						"mana": m_amt,
						"pos": p_pos,
						"source": "bard",
					})
		else:
			_bard_aura_ring.visible = false

	# 2. Step Paladin Consecration Sanctuary Zones
	var zi: int = _consecration_zones.size() - 1
	while zi >= 0:
		var z: Dictionary = _consecration_zones[zi]
		var z_life: float = float(z["life"]) - delta
		z["life"] = z_life
		var z_root: Node3D = z.get("root", null) as Node3D
		if z_life <= 0.0 or z_root == null or not is_instance_valid(z_root):
			if z_root != null and is_instance_valid(z_root):
				z_root.queue_free()
			_consecration_zones.remove_at(zi)
			zi -= 1
			continue

		var fade: float = clampf(z_life / 0.65, 0.0, 1.0)
		var outer_mi: MeshInstance3D = z.get("outer", null) as MeshInstance3D
		var inner_mi: MeshInstance3D = z.get("inner", null) as MeshInstance3D
		var sigil_mi: MeshInstance3D = z.get("sigil", null) as MeshInstance3D
		var z_light: OmniLight3D = z.get("light", null) as OmniLight3D
		if outer_mi != null and is_instance_valid(outer_mi):
			outer_mi.rotation.y += delta * 1.4
		if inner_mi != null and is_instance_valid(inner_mi):
			inner_mi.rotation.y -= delta * 2.2
		if sigil_mi != null and is_instance_valid(sigil_mi):
			sigil_mi.rotation.y += delta * 0.85
		(z["o_mat"] as StandardMaterial3D).albedo_color.a = 0.90 * fade
		(z["i_mat"] as StandardMaterial3D).albedo_color.a = 0.72 * fade
		if z.get("s_mat", null) != null:
			(z["s_mat"] as StandardMaterial3D).albedo_color.a = 0.85 * fade
		if z_light != null and is_instance_valid(z_light):
			z_light.light_energy = (1.35 + 0.25 * sin(_time_acc * 5.0)) * fade

		if not qa_mode:
			var pcd: float = float(z["pulse_cd"]) - delta
			if pcd <= 0.0:
				pcd = CONSECRATION_TICK
				var ctr: Vector3 = z["center"]
				var zrad: float = float(z["radius"])
				if Vector2(p_pos.x - ctr.x, p_pos.z - ctr.z).length() <= zrad and absf(p_pos.y - ctr.y) <= 2.6:
					actions.append({
						"type": "heal",
						"amount": int(z["heal_amt"]),
						"mana": 0.0,
						"pos": ctr,
						"source": "consecration",
					})
				var burn_d: int = int(z["burn_dmg"])
				var ei_z: int = enemies.size() - 1
				while ei_z >= 0:
					var e_z: Variant = enemies[ei_z]
					if _is_enemy_alive(e_z):
						var ec_z: Vector3 = _get_target_center(e_z)
						if Vector2(ec_z.x - ctr.x, ec_z.z - ctr.z).length() <= zrad + _get_target_radius(e_z) and absf(ec_z.y - ctr.y) <= _get_target_half_h(e_z) + 2.4:
							actions.append({
								"type": "hit",
								"target_type": "enemy",
								"enemy_idx": ei_z,
								"dmg": burn_d,
								"hit_pos": ec_z,
								"knock": Vector3.UP * 0.2,
								"is_summon": true,
							})
					ei_z -= 1
				if _is_boss_alive(boss):
					if _boss_has_multi_parts(boss):
						for bp in _get_boss_active_parts(boss):
							var bp_c: Vector3 = bp.get("center", _get_target_center(boss))
							var bp_r: float = float(bp.get("radius", _get_target_radius(boss)))
							var bp_hh: float = float(bp.get("half_h", _get_target_half_h(boss)))
							if Vector2(bp_c.x - ctr.x, bp_c.z - ctr.z).length() <= zrad + bp_r and absf(bp_c.y - ctr.y) <= bp_hh + 2.8:
								actions.append({
									"type": "hit",
									"target_type": "boss",
									"enemy_idx": -1,
									"part_id": String(bp.get("part_id", "")),
									"dmg": burn_d,
									"hit_pos": bp_c,
									"knock": Vector3.ZERO,
									"is_summon": true,
								})
					else:
						var bc_z: Vector3 = _get_target_center(boss)
						if Vector2(bc_z.x - ctr.x, bc_z.z - ctr.z).length() <= zrad + _get_target_radius(boss) and absf(bc_z.y - ctr.y) <= _get_target_half_h(boss) + 2.8:
							actions.append({
								"type": "hit",
								"target_type": "boss",
								"enemy_idx": -1,
								"part_id": "",
								"dmg": burn_d,
								"hit_pos": bc_z,
								"knock": Vector3.ZERO,
								"is_summon": true,
							})
				if vfx != null:
					vfx.spawn_burst(ctr + Vector3(0.0, 0.28, 0.0), Color("#ffe46b"), 4, 3.2, true)
			z["pulse_cd"] = pcd
		zi -= 1

	# 3. Step Zero-Churn Pooled Golden Spirit Bees
	var bee_hits: Array[Dictionary] = _step_bees(delta, p_pos, enemies, boss, cam, vfx, qa_mode)
	for bh in bee_hits:
		actions.append(bh)

	# 4. Step Zero-Churn Pooled Engineer Auto-Turrets & Gyro-Drones
	var eng_hits: Array[Dictionary] = _step_engineer_units(delta, p_pos, enemies, boss, cam, vfx, qa_mode)
	for eh in eng_hits:
		actions.append(eh)

	return actions


func seed_qa_showcase(player_pos: Vector3, target_pos: Vector3, cam: Camera3D, vfx: VfxManager) -> void:
	setup()
	clear_all()
	_bard_qa_forced = true

	if _bard_aura_ring != null and is_instance_valid(_bard_aura_ring):
		_bard_aura_ring.visible = true
		_bard_aura_ring.position = player_pos + Vector3(0.0, 0.36, 0.0)
		_bard_aura_mat.albedo_color = Color(1.0, 0.80, 0.65, 0.84)
		_bard_aura_mat.emission = Color("#ff8cd8")

	var rc_x: float = lerpf(player_pos.x, target_pos.x, 0.36)
	var rc_z: float = lerpf(player_pos.z, target_pos.z, 0.36)
	var ring_center: Vector3 = Vector3(
		rc_x,
		_resolve_ground_y(rc_x, rc_z, 0.0),
		rc_z
	)
	_spawn_consecration_zone(ring_center, 3.35, 6.0, 6, 20)

	# Activate 5 Golden Spirit Bees arcing across 3D space toward target_pos
	var dir_to_t: Vector3 = (target_pos - player_pos)
	dir_to_t.y = 0.0
	dir_to_t = dir_to_t.normalized() if dir_to_t.length_squared() > 0.001 else Vector3.RIGHT
	var side_v := Vector3(-dir_to_t.z, 0.0, dir_to_t.x)

	for bi in range(5):
		var slot: Dictionary = _bee_pool[bi]
		var u: float = float(bi) / 4.0
		var arc_p: Vector3 = player_pos.lerp(target_pos, 0.25 + u * 0.58)
		arc_p.y = maxf(player_pos.y + 1.15, arc_p.y) + sin(u * PI) * 1.15 + float(bi % 2) * 0.45
		arc_p += side_v * ((float(bi % 3) - 1.0) * 0.95)

		slot["active"] = true
		slot["pos"] = arc_p
		slot["vel"] = (target_pos - arc_p).normalized() * 11.0
		slot["hit_cd"] = 0.0
		var bmi: MeshInstance3D = slot["node"] as MeshInstance3D
		var bsh: MeshInstance3D = slot["shadow"] as MeshInstance3D
		var bee_gy: float = _resolve_ground_y(arc_p.x, arc_p.z, 0.0)
		if bmi != null and is_instance_valid(bmi):
			bmi.visible = true
			bmi.position = arc_p
			_orient_bee_visual(slot, bee_gy, cam)
		if bsh != null and is_instance_valid(bsh):
			bsh.visible = true
			bsh.position = Vector3(arc_p.x, bee_gy + 0.025, arc_p.z)

	if vfx != null:
		vfx.spawn_burst(ring_center + Vector3(0.0, 0.4, 0.0), Color("#ffe46b"), 8, 4.5, true)


func notify_melee_hit(
	player: Variant,
	hit_pos: Vector3,
	base_dmg: int,
	enemies: Array,
	boss: Variant,
	vfx: VfxManager,
	audio: AudioManager
) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	var armor_set: String = String(_get_prop(player, "active_armor_set", ""))
	if armor_set != "solar_vanguard":
		return out
	_apply_solar_combo_if_ready(armor_set, out, hit_pos, base_dmg, enemies, boss, vfx, audio, true)
	return out


# ==============================================================================
# INTERNAL HELPERS
# ==============================================================================

func _step_bees(
	delta: float,
	p_pos: Vector3,
	enemies: Array,
	boss: Variant,
	cam: Camera3D,
	vfx: VfxManager,
	qa_mode: bool
) -> Array[Dictionary]:
	var bee_hits: Array[Dictionary] = []
	var active_count: int = get_bee_count()
	if active_count <= 0:
		return bee_hits

	var tag_mult: float = get_summon_tag_mult()
	var orb_anchor: Vector3 = p_pos + Vector3(0.0, 1.68, 0.0)
	var hit_enemy_ids: Dictionary = {}

	for bi in range(_bee_pool.size()):
		var slot: Dictionary = _bee_pool[bi]
		if not bool(slot.get("active", false)):
			continue
		var bmi: MeshInstance3D = slot.get("node", null) as MeshInstance3D
		var bsh: MeshInstance3D = slot.get("shadow", null) as MeshInstance3D
		if bmi == null or not is_instance_valid(bmi):
			continue

		var ph: float = float(slot["phase"])
		var b_pos: Vector3 = slot["pos"]
		var b_vel: Vector3 = slot["vel"]
		slot["hit_cd"] = maxf(0.0, float(slot["hit_cd"]) - delta)

		if qa_mode:
			var qa_ang: float = _time_acc * 1.4 + ph
			b_pos = b_pos + Vector3(cos(qa_ang) * 0.25, sin(_time_acc * 3.8 + ph) * 0.35, sin(qa_ang) * 0.25) * delta
			slot["pos"] = b_pos
			bmi.position = b_pos
			_orient_bee_visual(slot, _resolve_ground_y(b_pos.x, b_pos.z, 0.0), cam)
			continue

		var tgt: Dictionary = _pick_bee_target(p_pos, bi, enemies, boss)
		if bool(tgt.get("valid", false)):
			var t_center: Vector3 = tgt["center"]
			var t_rad: float = float(tgt["radius"])
			var weave := Vector3(
				cos(_time_acc * 5.2 + ph) * 0.42,
				sin(_time_acc * 6.8 + ph * 1.3) * 0.34,
				sin(_time_acc * 5.2 + ph) * 0.42
			)
			var to_t: Vector3 = (t_center + weave) - b_pos
			var dist_t: float = b_pos.distance_to(t_center)
			var want_dir: Vector3 = to_t.normalized() if to_t.length_squared() > 0.001 else Vector3.FORWARD
			b_vel = b_vel.lerp(want_dir * 15.2, minf(1.0, delta * 9.5))

			if dist_t <= 1.18 + t_rad and float(slot["hit_cd"]) <= 0.0:
				slot["hit_cd"] = 0.42
				var dmg_b: int = maxi(1, int(round(float(slot["dmg"]) * tag_mult)))
				var t_type: String = String(tgt["type"])
				var e_idx: int = int(tgt["idx"])
				if t_type == "enemy":
					if not hit_enemy_ids.has(e_idx):
						hit_enemy_ids[e_idx] = true
						bee_hits.append({
							"type": "hit",
							"target_type": "enemy",
							"enemy_idx": e_idx,
							"dmg": dmg_b,
							"hit_pos": t_center,
							"knock": want_dir * 2.2,
							"is_summon": true,
						})
				else:
					bee_hits.append({
						"type": "hit",
						"target_type": "boss",
						"enemy_idx": -1,
						"part_id": String(tgt.get("part_id", "")),
						"dmg": dmg_b,
						"hit_pos": t_center,
						"knock": want_dir * 2.2,
						"is_summon": true,
					})
				if vfx != null:
					vfx.spawn_burst(b_pos, Color("#ffe054"), 3, 3.6, true)
				# Deflect gracefully outward after stinging so bees loop cleanly
				var lat := Vector3(-want_dir.z, 0.25, want_dir.x).normalized()
				b_vel = (-want_dir * 0.65 + lat * 0.75).normalized() * 11.2
		else:
			var ang_o: float = _time_acc * 2.6 + ph
			var rad_o: float = 1.65 + 0.25 * sin(_time_acc * 3.1 + ph)
			var goal_o: Vector3 = orb_anchor + Vector3(cos(ang_o) * rad_o, sin(_time_acc * 4.2 + ph) * 0.42, sin(ang_o) * rad_o)
			var to_o: Vector3 = goal_o - b_pos
			var want_o: Vector3 = to_o * 6.5
			if want_o.length() > 14.0:
				want_o = want_o.normalized() * 14.0
			b_vel = b_vel.lerp(want_o, minf(1.0, delta * 8.0))

		b_pos += b_vel * delta
		slot["pos"] = b_pos
		slot["vel"] = b_vel
		bmi.position = b_pos
		_orient_bee_visual(slot, _resolve_ground_y(b_pos.x, b_pos.z, 0.0), cam)

	# Sort enemy hits in descending enemy_idx so main_game removals never shift lower indices
	bee_hits.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		return int(a.get("enemy_idx", -1)) > int(b.get("enemy_idx", -1))
	)
	return bee_hits


func _orient_bee_visual(slot: Dictionary, ground_y_ref: float, cam: Camera3D) -> void:
	var bmi: MeshInstance3D = slot.get("node", null) as MeshInstance3D
	var bmat: ShaderMaterial = slot.get("mat", null) as ShaderMaterial
	var bsh: MeshInstance3D = slot.get("shadow", null) as MeshInstance3D
	if bmi == null or bmat == null:
		return

	var b_pos: Vector3 = slot["pos"]
	var orient_v: Vector3 = slot["vel"]
	if orient_v.length_squared() < 0.01:
		orient_v = Vector3.FORWARD
	var horiz_s: float = Vector2(orient_v.x, orient_v.z).length()
	var facing_yaw: float = atan2(orient_v.x, orient_v.z) if horiz_s > 0.001 else 0.0
	var pitch_a: float = atan2(orient_v.y, maxf(0.1, horiz_s))
	var row: int = 0

	if cam != null and is_instance_valid(cam):
		var to_c: Vector3 = cam.global_position - bmi.global_position
		var h_c: float = Vector2(to_c.x, to_c.z).length()
		if h_c > 0.001:
			var cam_yaw: float = atan2(to_c.x, to_c.z)
			var cam_r := Vector3(cos(cam_yaw), 0.0, -sin(cam_yaw))
			var roll_sign: float = 1.0 if orient_v.normalized().dot(cam_r) >= 0.0 else -1.0
			bmi.global_rotation = Vector3(0.0, cam_yaw, clampf(pitch_a * 0.55 * roll_sign, -0.65, 0.65))
			var rel_deg: float = rad_to_deg(wrapf(facing_yaw - cam_yaw, -PI, PI))
			row = Actor2D3DVisual.yaw_to_row(rel_deg)

	var col: int = int(floor(_time_acc * 20.0 + float(slot["phase"]))) % 6
	bmat.set_shader_parameter("row_idx", float(row))
	bmat.set_shader_parameter("col_idx", float(col))
	var pulse_e: float = 1.85 if whip_tag_timer > 0.0 else 1.55
	bmat.set_shader_parameter("emissive_energy", pulse_e)

	if bsh != null and is_instance_valid(bsh):
		var alt: float = maxf(0.0, b_pos.y - ground_y_ref)
		bsh.visible = bmi.visible and alt < 9.0
		bsh.position = Vector3(b_pos.x, ground_y_ref + 0.025, b_pos.z)
		var sh_sc: float = clampf(1.0 - alt * 0.08, 0.25, 1.0)
		bsh.scale = Vector3(sh_sc, sh_sc, 1.0)


func _pick_bee_target(p_pos: Vector3, bee_idx: int, enemies: Array, boss: Variant) -> Dictionary:
	var best: Dictionary = {"valid": false}
	var best_score: float = 999999.0
	var max_r2: float = BEE_AGGRO_RANGE * BEE_AGGRO_RANGE

	if _is_boss_alive(boss):
		if _boss_has_multi_parts(boss):
			var active_parts: Array[Dictionary] = _get_boss_active_parts(boss)
			if not active_parts.is_empty():
				var pi: int = 0
				for bp in active_parts:
					var bp_c: Vector3 = bp.get("center", _get_target_center(boss))
					var d2_bp: float = p_pos.distance_squared_to(bp_c)
					if d2_bp <= max_r2 * 1.95:
						var sc_bp: float = sqrt(d2_bp) * 0.85 + float((pi + bee_idx) % active_parts.size()) * 0.55
						if whip_tag_timer > 0.0 and bp_c.distance_to(whip_tag_pos) <= 5.5:
							sc_bp -= 8.5
						if sc_bp < best_score:
							best_score = sc_bp
							best = {
								"valid": true,
								"type": "boss",
								"idx": -1,
								"part_id": String(bp.get("part_id", "")),
								"center": bp_c,
								"radius": float(bp.get("radius", _get_target_radius(boss))),
							}
					pi += 1
		else:
			var bc: Vector3 = _get_target_center(boss)
			var d2_b: float = p_pos.distance_squared_to(bc)
			if d2_b <= max_r2 * 1.35:
				var sc_b: float = sqrt(d2_b) * 0.85
				if whip_tag_timer > 0.0 and bc.distance_to(whip_tag_pos) <= 4.5:
					sc_b -= 8.0
				best_score = sc_b
				best = {
					"valid": true,
					"type": "boss",
					"idx": -1,
					"part_id": "",
					"center": bc,
					"radius": _get_target_radius(boss),
				}

	for i in range(enemies.size()):
		var e: Variant = enemies[i]
		if not _is_enemy_alive(e):
			continue
		var ec: Vector3 = _get_target_center(e)
		var d2_e: float = p_pos.distance_squared_to(ec)
		if d2_e > max_r2:
			continue
		var sc_e: float = sqrt(d2_e) + float((i + bee_idx) % 3) * 0.45
		if whip_tag_timer > 0.0 and ec.distance_to(whip_tag_pos) <= 3.8:
			sc_e -= 8.0
		if sc_e < best_score:
			best_score = sc_e
			best = {
				"valid": true,
				"type": "enemy",
				"idx": i,
				"center": ec,
				"radius": _get_target_radius(e),
			}

	return best


func _activate_bee_slot(slot: Dictionary, origin: Vector3, idx: int, total_cap: int) -> void:
	var ang: float = float(idx) * (TAU / float(maxi(1, total_cap)))
	var sp: Vector3 = origin + Vector3(cos(ang) * 0.95, 0.75 + float(idx % 3) * 0.25, sin(ang) * 0.95)
	slot["active"] = true
	slot["pos"] = sp
	slot["vel"] = Vector3(cos(ang) * 6.0, 2.5, sin(ang) * 6.0)
	slot["hit_cd"] = 0.08
	var bmi: MeshInstance3D = slot.get("node", null) as MeshInstance3D
	if bmi != null and is_instance_valid(bmi):
		bmi.position = sp
		bmi.visible = true
	var bsh: MeshInstance3D = slot.get("shadow", null) as MeshInstance3D
	if bsh != null and is_instance_valid(bsh):
		bsh.visible = true


func _resolve_ground_y(x: float, z: float, fallback_y: float = 0.0) -> float:
	var par: Node = get_parent()
	if par != null and is_instance_valid(par):
		var wm: Variant = par.get("world_map")
		if wm is Object and is_instance_valid(wm) and (wm as Object).has_method("get_ground_y"):
			return float((wm as Object).call("get_ground_y", x, z))
	return fallback_y


func _spawn_consecration_zone(center: Vector3, radius: float, duration: float, heal_amt: int, burn_dmg: int) -> void:
	while _consecration_zones.size() >= MAX_CONSECRATION_ZONES:
		var oldest: Dictionary = _consecration_zones.pop_front()
		var old_root: Node = oldest.get("root", null) as Node
		if old_root != null and is_instance_valid(old_root):
			old_root.queue_free()

	var root := Node3D.new()
	root.position = center
	add_child(root)

	var gold_col := Color("#ffd858")
	var o_mat := StandardMaterial3D.new()
	o_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	o_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	o_mat.albedo_texture = _facet_tex
	o_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	o_mat.albedo_color = Color(gold_col.r, gold_col.g, gold_col.b, 0.90)
	o_mat.emission_enabled = true
	o_mat.emission_texture = _facet_tex
	o_mat.emission = gold_col
	o_mat.emission_energy_multiplier = 1.48

	var o_mi := MeshInstance3D.new()
	o_mi.mesh = _zone_outer_mesh
	o_mi.material_override = o_mat
	o_mi.position = Vector3(0.0, 0.10, 0.0)
	o_mi.scale = Vector3(radius, 0.78, radius)
	o_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(o_mi)

	var i_mat := StandardMaterial3D.new()
	i_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	i_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	i_mat.albedo_texture = _facet_tex
	i_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	i_mat.albedo_color = Color(1.0, 0.94, 0.62, 0.72)
	i_mat.emission_enabled = true
	i_mat.emission = Color("#ffe884")
	i_mat.emission_energy_multiplier = 1.32

	var i_mi := MeshInstance3D.new()
	i_mi.mesh = _zone_inner_mesh
	i_mi.material_override = i_mat
	i_mi.position = Vector3(0.0, 0.08, 0.0)
	i_mi.scale = Vector3(radius, 0.72, radius)
	i_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(i_mi)

	var s_mat: StandardMaterial3D = null
	var s_mi: MeshInstance3D = null
	if _sigil_alb != null:
		s_mat = StandardMaterial3D.new()
		s_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		s_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		s_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
		s_mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
		s_mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		s_mat.albedo_texture = _sigil_alb
		s_mat.albedo_color = Color(1.0, 0.92, 0.56, 0.85)
		s_mat.emission_enabled = true
		s_mat.emission_texture = _sigil_emi if _sigil_emi != null else _sigil_alb
		s_mat.emission = Color("#ffd448")
		s_mat.emission_energy_multiplier = 1.24

		s_mi = MeshInstance3D.new()
		s_mi.mesh = _zone_sigil_mesh
		s_mi.material_override = s_mat
		s_mi.position = Vector3(0.0, 0.055, 0.0)
		s_mi.rotation = Vector3(-PI * 0.5, 0.0, 0.0)
		var sig_sc: float = radius / CONSECRATION_RADIUS
		s_mi.scale = Vector3(sig_sc, sig_sc, sig_sc)
		s_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		root.add_child(s_mi)

	var z_light := OmniLight3D.new()
	z_light.light_cull_mask = 1
	z_light.light_color = Color("#ffd452")
	z_light.light_energy = 1.45
	z_light.omni_range = radius + 1.4
	z_light.omni_attenuation = 1.45
	z_light.shadow_enabled = false
	z_light.position = Vector3(0.0, 0.65, 0.0)
	root.add_child(z_light)

	_consecration_zones.append({
		"root": root,
		"outer": o_mi,
		"inner": i_mi,
		"sigil": s_mi,
		"light": z_light,
		"o_mat": o_mat,
		"i_mat": i_mat,
		"s_mat": s_mat,
		"center": center,
		"radius": radius,
		"life": duration,
		"max_life": duration,
		"pulse_cd": 0.25,
		"heal_amt": heal_amt,
		"burn_dmg": burn_dmg,
	})


func _append_ranger_bonus_arrow(projs: Array[Dictionary], armor_set: String, start_pos: Vector3, dir3: Vector3, spd: float, base_dmg: int) -> void:
	if armor_set != "ranger":
		return
	projs.append({
		"pos": start_pos + Vector3(0.0, 0.35, 0.0),
		"vel": (dir3 + Vector3(0.0, 0.16, 0.0)).normalized() * maxf(21.0, spd),
		"dmg": maxi(8, int(round(float(base_dmg) * 0.65))),
		"col": Color("#52ff98"),
		"piercing": false,
		"scale": 0.92,
		"sheet": SHEET_STAR_BOLT,
		"kin": {"mode": "homing", "delay": 0.08, "homing_dur": 1.65, "turn_rate": 4.6},
		"lifetime": 1.90,
	})


func _append_alchemist_bonus_vials(projs: Array[Dictionary], armor_set: String, start_pos: Vector3, dir3: Vector3, spd: float, base_dmg: int, col: Color, sheet: String) -> void:
	if armor_set != "alchemist":
		return
	var mini_dmg: int = maxi(8, int(round(float(base_dmg) * 0.54)))
	for deg_a in [-16.0, 16.0]:
		var a_dir: Vector3 = dir3.rotated(Vector3.UP, deg_to_rad(deg_a))
		projs.append({
			"pos": start_pos,
			"vel": a_dir * (spd * 0.92) + Vector3(0.0, 5.4, 0.0),
			"dmg": mini_dmg,
			"col": col,
			"piercing": false,
			"scale": 0.78,
			"sheet": sheet,
			"kin": {
				"mode": "gravity_bounce",
				"grav": 22.0,
				"bounces": 1,
				"restitution": 0.72,
				"splash_count": 3,
				"splash_speed": 10.5,
			},
			"lifetime": 2.1,
		})


func _consume_rogue_stealth(player: Variant, origin: Vector3, p_pos: Vector3, vfx: VfxManager) -> bool:
	var stealth: float = clampf(_get_p_float(player, "rogue_stealth", 0.0), 0.0, 1.0)
	if stealth < 0.98:
		return false
	_set_prop(player, "rogue_stealth", 0.0)
	if vfx != null:
		vfx.spawn_burst(origin, Color("#c058ff"), 14, 7.5, true)
		vfx.spawn_shockwave_ring(p_pos, 4.8, Color("#b848ff"), 12.0, true)
		vfx.spawn_floating_text(p_pos + Vector3(0.0, 2.0, 0.0), "★ ÁM SÁT ×2.2!", Color("#ff88ff"), 1.35)
	return true


func _cycle_bard_melody(player: Variant, armor_set: String, p_pos: Vector3, vfx: VfxManager) -> String:
	var cur_idx: int = _get_p_int(player, "bard_melody_idx", 0)
	var next_idx: int = (cur_idx + 1) % 3
	_set_prop(player, "bard_melody_idx", next_idx)
	_set_prop(player, "bard_melody_timer", 10.0)
	var msg: String = MELODY_NAMES[next_idx]
	var mcol: Color = MELODY_COLORS[next_idx]
	if armor_set == "bard":
		msg = "♫ HỢP ÂM THIÊN CẦM ×1.4 (3 Giai Điệu!)"
		mcol = Color("#ffe278")
	if vfx != null:
		vfx.spawn_floating_text(p_pos + Vector3(0.0, 2.05, 0.0), msg, mcol, 0.98)
	return msg


func _apply_chrono_slow(center: Vector3, radius: float, duration: float, enemies: Array, vfx: VfxManager) -> int:
	var count: int = 0
	for e in enemies:
		if not _is_enemy_alive(e):
			continue
		var ec: Vector3 = _get_target_center(e)
		if ec.distance_to(center) <= radius + _get_target_radius(e):
			if e is Object:
				var iid: int = (e as Object).get_instance_id()
				enemy_slow_map[iid] = maxf(float(enemy_slow_map.get(iid, 0.0)), duration)
				count += 1
				if vfx != null:
					vfx.spawn_burst(ec, Color("#78d4ff"), 5, 4.2, true)
	if count > 0 and vfx != null:
		vfx.spawn_floating_text(center + Vector3(0.0, 1.3, 0.0), "⧖ LÀM CHẬM 40%!", Color("#8ae2ff"), 1.05)
	return count


func _apply_solar_combo_if_ready(
	armor_set: String,
	hits_out: Array[Dictionary],
	center: Vector3,
	base_dmg: int,
	enemies: Array,
	boss: Variant,
	vfx: VfxManager,
	audio: AudioManager,
	force_step: bool = false
) -> void:
	if armor_set != "solar_vanguard":
		return
	if not force_step and hits_out.is_empty():
		return
	solar_combo_step += 1
	if solar_combo_step < 3:
		return
	solar_combo_step = 0

	var solar_dmg: int = maxi(12, int(round(float(base_dmg) * 0.65)))
	_collect_sphere_hits(hits_out, center, 5.2, solar_dmg, Vector3.UP * 4.0, enemies, boss, false)
	if vfx != null:
		vfx.spawn_shockwave_ring(Vector3(center.x, maxf(0.0, center.y - 0.6), center.z), 6.2, Color("#ff8a2b"), 14.0, true)
		vfx.spawn_burst(center + Vector3(0.0, 0.45, 0.0), Color("#ffb838"), 12, 7.2, true)
		vfx.spawn_floating_text(center + Vector3(0.0, 1.5, 0.0), "☀ BÙNG NỔ THÁI DƯƠNG!", Color("#ffc84a"), 1.2)
	if audio != null:
		audio.play_sfx("magic", 0.08, -4.5)


func _collect_sphere_hits(
	hits_out: Array[Dictionary],
	center: Vector3,
	radius: float,
	dmg: int,
	knock: Vector3,
	enemies: Array,
	boss: Variant,
	is_summon: bool
) -> void:
	var ei: int = enemies.size() - 1
	while ei >= 0:
		var e: Variant = enemies[ei]
		if _is_enemy_alive(e):
			var ec: Vector3 = _get_target_center(e)
			if Vector2(ec.x - center.x, ec.z - center.z).length() <= radius + _get_target_radius(e) and absf(ec.y - center.y) <= _get_target_half_h(e) + radius * 0.72:
				hits_out.append({
					"target_type": "enemy",
					"enemy_idx": ei,
					"dmg": dmg,
					"hit_pos": ec,
					"knock": knock,
					"is_summon": is_summon,
				})
		ei -= 1

	if _is_boss_alive(boss):
		if _boss_has_multi_parts(boss):
			for bp in _get_boss_active_parts(boss):
				var bp_c: Vector3 = bp.get("center", _get_target_center(boss))
				var bp_r: float = float(bp.get("radius", _get_target_radius(boss)))
				var bp_hh: float = float(bp.get("half_h", _get_target_half_h(boss)))
				if Vector2(bp_c.x - center.x, bp_c.z - center.z).length() <= radius + bp_r and absf(bp_c.y - center.y) <= bp_hh + radius * 0.78:
					hits_out.append({
						"target_type": "boss",
						"enemy_idx": -1,
						"part_id": String(bp.get("part_id", "")),
						"dmg": dmg,
						"hit_pos": center.lerp(bp_c, 0.5),
						"knock": knock,
						"is_summon": is_summon,
					})
		else:
			var bc: Vector3 = _get_target_center(boss)
			if Vector2(bc.x - center.x, bc.z - center.z).length() <= radius + _get_target_radius(boss) and absf(bc.y - center.y) <= _get_target_half_h(boss) + radius * 0.78:
				hits_out.append({
					"target_type": "boss",
					"enemy_idx": -1,
					"part_id": "",
					"dmg": dmg,
					"hit_pos": center.lerp(bc, 0.5),
					"knock": knock,
					"is_summon": is_summon,
				})


func _collect_cone_hits(
	hits_out: Array[Dictionary],
	origin: Vector3,
	dir3: Vector3,
	max_range: float,
	min_dot: float,
	dmg: int,
	knock: Vector3,
	enemies: Array,
	boss: Variant,
	is_summon: bool
) -> void:
	var ei: int = enemies.size() - 1
	while ei >= 0:
		var e: Variant = enemies[ei]
		if _is_enemy_alive(e):
			var ec: Vector3 = _get_target_center(e)
			var to_e: Vector3 = ec - origin
			var d_xz: float = Vector2(to_e.x, to_e.z).length()
			if d_xz <= max_range + _get_target_radius(e) and absf(to_e.y) <= _get_target_half_h(e) + 1.95:
				var d_n: Vector3 = to_e.normalized() if to_e.length_squared() > 0.001 else dir3
				if d_xz <= 1.25 or d_n.dot(dir3) >= min_dot:
					hits_out.append({
						"target_type": "enemy",
						"enemy_idx": ei,
						"dmg": dmg,
						"hit_pos": ec,
						"knock": knock,
						"is_summon": is_summon,
					})
		ei -= 1

	if _is_boss_alive(boss):
		if _boss_has_multi_parts(boss):
			for bp in _get_boss_active_parts(boss):
				var bp_c: Vector3 = bp.get("center", _get_target_center(boss))
				var bp_r: float = float(bp.get("radius", _get_target_radius(boss)))
				var bp_hh: float = float(bp.get("half_h", _get_target_half_h(boss)))
				var to_bp: Vector3 = bp_c - origin
				var d_xz_bp: float = Vector2(to_bp.x, to_bp.z).length()
				if d_xz_bp <= max_range + bp_r and absf(to_bp.y) <= bp_hh + 2.2:
					var d_nbp: Vector3 = to_bp.normalized() if to_bp.length_squared() > 0.001 else dir3
					if d_xz_bp <= 1.65 or d_nbp.dot(dir3) >= min_dot:
						hits_out.append({
							"target_type": "boss",
							"enemy_idx": -1,
							"part_id": String(bp.get("part_id", "")),
							"dmg": dmg,
							"hit_pos": origin.lerp(bp_c, 0.5),
							"knock": knock,
							"is_summon": is_summon,
						})
		else:
			var bc: Vector3 = _get_target_center(boss)
			var to_b: Vector3 = bc - origin
			var d_xz_b: float = Vector2(to_b.x, to_b.z).length()
			if d_xz_b <= max_range + _get_target_radius(boss) and absf(to_b.y) <= _get_target_half_h(boss) + 2.2:
				var d_nb: Vector3 = to_b.normalized() if to_b.length_squared() > 0.001 else dir3
				if d_xz_b <= 1.65 or d_nb.dot(dir3) >= min_dot:
					hits_out.append({
						"target_type": "boss",
						"enemy_idx": -1,
						"part_id": "",
						"dmg": dmg,
						"hit_pos": origin.lerp(bc, 0.5),
						"knock": knock,
						"is_summon": is_summon,
					})


func _collect_ray_hits(
	hits_out: Array[Dictionary],
	seg_a: Vector3,
	seg_b: Vector3,
	ray_radius: float,
	dmg: int,
	knock: Vector3,
	enemies: Array,
	boss: Variant,
	is_summon: bool
) -> void:
	var ei: int = enemies.size() - 1
	while ei >= 0:
		var e: Variant = enemies[ei]
		if _is_enemy_alive(e):
			var ec: Vector3 = _get_target_center(e)
			var cp: Vector3 = _closest_point_on_segment_3d(seg_a, seg_b, ec)
			if Vector2(ec.x - cp.x, ec.z - cp.z).length() <= ray_radius + _get_target_radius(e) and absf(ec.y - cp.y) <= _get_target_half_h(e) + ray_radius:
				hits_out.append({
					"target_type": "enemy",
					"enemy_idx": ei,
					"dmg": dmg,
					"hit_pos": ec,
					"knock": knock,
					"is_summon": is_summon,
				})
		ei -= 1

	if _is_boss_alive(boss):
		if _boss_has_multi_parts(boss):
			for bp in _get_boss_active_parts(boss):
				var bp_c: Vector3 = bp.get("center", _get_target_center(boss))
				var bp_r: float = float(bp.get("radius", _get_target_radius(boss)))
				var bp_hh: float = float(bp.get("half_h", _get_target_half_h(boss)))
				var cp_bp: Vector3 = _closest_point_on_segment_3d(seg_a, seg_b, bp_c)
				if Vector2(bp_c.x - cp_bp.x, bp_c.z - cp_bp.z).length() <= ray_radius + bp_r and absf(bp_c.y - cp_bp.y) <= bp_hh + ray_radius:
					hits_out.append({
						"target_type": "boss",
						"enemy_idx": -1,
						"part_id": String(bp.get("part_id", "")),
						"dmg": dmg,
						"hit_pos": cp_bp.lerp(bp_c, 0.5),
						"knock": knock,
						"is_summon": is_summon,
					})
		else:
			var bc: Vector3 = _get_target_center(boss)
			var cpb: Vector3 = _closest_point_on_segment_3d(seg_a, seg_b, bc)
			if Vector2(bc.x - cpb.x, bc.z - cpb.z).length() <= ray_radius + _get_target_radius(boss) and absf(bc.y - cpb.y) <= _get_target_half_h(boss) + ray_radius:
				hits_out.append({
					"target_type": "boss",
					"enemy_idx": -1,
					"part_id": "",
					"dmg": dmg,
					"hit_pos": cpb.lerp(bc, 0.5),
					"knock": knock,
					"is_summon": is_summon,
				})


static func _closest_point_on_segment_3d(a: Vector3, b: Vector3, p: Vector3) -> Vector3:
	var ab: Vector3 = b - a
	var len2: float = ab.length_squared()
	if len2 < 0.0001:
		return a
	var t: float = clampf((p - a).dot(ab) / len2, 0.0, 1.0)
	return a + ab * t


static func _get_prop(obj: Variant, prop: String, fallback: Variant) -> Variant:
	if obj == null:
		return fallback
	if obj is Dictionary:
		return (obj as Dictionary).get(prop, fallback)
	if obj is Object and is_instance_valid(obj):
		var val: Variant = (obj as Object).get(prop)
		return val if val != null else fallback
	return fallback


static func _get_p_int(obj: Variant, prop: String, fallback: int = 0) -> int:
	var v: Variant = _get_prop(obj, prop, fallback)
	return int(v)


static func _get_p_float(obj: Variant, prop: String, fallback: float = 0.0) -> float:
	var v: Variant = _get_prop(obj, prop, fallback)
	return float(v)


static func _set_prop(obj: Variant, prop: String, val: Variant) -> void:
	if obj == null:
		return
	if obj is Dictionary:
		(obj as Dictionary)[prop] = val
	elif obj is Object and is_instance_valid(obj):
		(obj as Object).set(prop, val)


static func _is_enemy_alive(e: Variant) -> bool:
	if e == null:
		return false
	if e is Object:
		if not is_instance_valid(e):
			return false
		return _get_p_int(e, "hp", 0) > 0
	if e is Dictionary:
		return _get_p_int(e, "hp", 0) > 0
	return false


static func _is_boss_alive(b: Variant) -> bool:
	if b == null:
		return false
	if b is Object:
		if not is_instance_valid(b):
			return false
		var is_def: Variant = _get_prop(b, "is_defeated", false)
		return (not bool(is_def)) and _get_p_int(b, "hp", 0) > 0
	if b is Dictionary:
		return (not bool((b as Dictionary).get("is_defeated", false))) and _get_p_int(b, "hp", 0) > 0
	return false


static func _get_target_center(tgt: Variant) -> Vector3:
	if tgt is Object and is_instance_valid(tgt) and (tgt as Object).has_method("get_combat_center_3d"):
		var res: Variant = (tgt as Object).call("get_combat_center_3d")
		if res is Vector3:
			return res
	var p: Vector3 = _get_prop(tgt, "pos3", Vector3.ZERO)
	return p + Vector3(0.0, 0.9, 0.0)


static func _get_target_radius(tgt: Variant) -> float:
	if tgt is Object and is_instance_valid(tgt):
		var hr: Variant = (tgt as Object).get("hit_radius")
		if hr != null:
			return float(hr)
		var r: Variant = (tgt as Object).get("radius")
		if r != null:
			return float(r)
	if tgt is Dictionary:
		var td: Dictionary = tgt as Dictionary
		if td.has("hit_radius"):
			return float(td["hit_radius"])
		if td.has("radius"):
			return float(td["radius"])
	return 0.75


static func _get_target_half_h(tgt: Variant) -> float:
	if tgt is Object and is_instance_valid(tgt) and (tgt as Object).has_method("get_combat_half_height"):
		var res: Variant = (tgt as Object).call("get_combat_half_height")
		if res != null:
			return float(res)
	return 1.05


static func _boss_has_multi_parts(boss: Variant) -> bool:
	if boss is Object and is_instance_valid(boss) and (boss as Object).has_method("has_multi_parts"):
		return bool((boss as Object).call("has_multi_parts"))
	return false


static func _get_boss_active_parts(boss: Variant) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	if not (boss is Object and is_instance_valid(boss) and (boss as Object).has_method("get_targetable_parts")):
		return out
	var raw: Variant = (boss as Object).call("get_targetable_parts")
	if not (raw is Array):
		return out
	for bp_v in raw as Array:
		if not (bp_v is Dictionary):
			continue
		var bp: Dictionary = bp_v as Dictionary
		if bool(bp.get("destroyed", false)) or bool(bp.get("sealed", false)):
			continue
		out.append(bp)
	return out
