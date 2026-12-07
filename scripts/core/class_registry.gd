class_name ClassRegistry
extends RefCounted

## Central 10-Class, 12-Dungeon, 7-Event Boss, Endless Tower, Terraria-Style Reforge Pity & Bobo Shop Registry.
## Synced with Obsidian Gameplay Knowledge Graph (`vault/07-Systems/sys_classes_leveling_and_accessories.md`).

const CLASS_ORDER: Array[String] = [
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

const CLASSES: Dictionary = {
	"melee": {
		"id": "melee",
		"name": "Chiến Binh Cận Chiến",
		"short_name": "Chiến Binh",
		"tier_tag": "Hệ Chính",
		"color": Color(1.0, 0.302, 0.384),
		"icon": "res://assets/ui/class_icon_melee.png",
		"role_desc": "Tiên phong chém vòng cung rộng, hút máu cận chiến & tung Thiên Kiếm đa tầng.",
		"mechanic_desc": "Đòn chém cận chiến hồi +4 MP, phóng sóng kiếm Huyết Nguyệt & triệu hồi Thiên Kiếm Zenith.",
		"armor_sets": ["vanguard", "solar_vanguard"],
		"weapons": ["sword_explorer", "sword_rune", "sword_bloodmoon", "sword_zenith_aetherfall"],
		"emblem": "acc_warrior_emblem",
		"trial_kit": {
			"weapon": "sword_zenith_aetherfall",
			"head": "helm_solar_vanguard",
			"body": "chest_solar_vanguard",
			"legs": "greaves_solar_vanguard",
			"accessory": "acc_warrior_emblem",
		},
	},
	"ranger": {
		"id": "ranger",
		"name": "Xạ Thủ Tinh Giới",
		"short_name": "Xạ Thủ",
		"tier_tag": "Hệ Chính",
		"color": Color(0.306, 0.949, 0.612),
		"icon": "res://assets/ui/class_icon_ranger.png",
		"role_desc": "Bắn tỉa tầm siêu xa, tỉ lệ chí mạng bùng nổ & cơ động giữ khoảng cách.",
		"mechanic_desc": "Không hao Mana; bắn chùm tên hoa đào, nỏ liên thanh dây cót và pháo năng lượng xuyên phá.",
		"armor_sets": ["ranger"],
		"weapons": ["bow_sakura_wind", "crossbow_clockwork", "gun_supernova"],
		"emblem": "acc_ranger_quiver",
		"trial_kit": {
			"weapon": "gun_supernova",
			"head": "helm_ranger",
			"body": "chest_ranger",
			"legs": "greaves_ranger",
			"accessory": "acc_ranger_quiver",
		},
	},
	"mage": {
		"id": "mage",
		"name": "Pháp Sư Tinh Quang",
		"short_name": "Pháp Sư",
		"tier_tag": "Hệ Chính",
		"color": Color(0.322, 0.847, 1.0),
		"icon": "res://assets/ui/class_icon_mage.png",
		"role_desc": "Thi triển tinh tú, bào tử dẫn đường & chùm lăng kính cầu vồng diện rộng.",
		"mechanic_desc": "Tiêu hao MP tung phép tầm xa tốc độ cao, kết hợp Bộ Aether hồi +12 MP/s & giảm hao Mana.",
		"armor_sets": ["aether"],
		"weapons": ["staff_starlight", "tome_verdant_spore", "staff_eclipse_prism"],
		"emblem": "acc_mage_emblem",
		"trial_kit": {
			"weapon": "staff_eclipse_prism",
			"head": "helm_aether",
			"body": "chest_aether",
			"legs": "greaves_aether",
			"accessory": "acc_mage_emblem",
		},
	},
	"summoner": {
		"id": "summoner",
		"name": "Triệu Hồi Sư Linh Thú",
		"short_name": "Triệu Hồi",
		"tier_tag": "Hệ Chính",
		"color": Color(0.620, 0.482, 1.0),
		"icon": "res://assets/ui/class_icon_summoner.png",
		"role_desc": "Điều khiển bầy Ong Pha Lê, Thánh Kiếm Quang Lăng & Roi Đánh Dấu mục tiêu.",
		"mechanic_desc": "Linh thú tự động truy sát Boss ở mọi độ cao 3D; quất Roi Cổ Thụ tăng +25% sát thương hội đồng.",
		"armor_sets": ["summoner"],
		"weapons": ["staff_vespera_bee", "whip_soul_vine", "summon_terraprisma"],
		"emblem": "acc_summoner_scroll",
		"trial_kit": {
			"weapon": "summon_terraprisma",
			"head": "helm_summoner",
			"body": "chest_summoner",
			"legs": "greaves_summoner",
			"accessory": "acc_summoner_scroll",
		},
	},
	"rogue": {
		"id": "rogue",
		"name": "Sát Thủ Ảnh Vũ",
		"short_name": "Sát Thủ",
		"tier_tag": "Hệ Mở Rộng",
		"color": Color(0.847, 0.361, 1.0),
		"icon": "res://assets/ui/class_icon_rogue.png",
		"role_desc": "Ám sát tốc độ cao với Tàng Hình Tích Tụ (Stealth Strike), ném Kunai & Luân Đao hồi quay.",
		"mechanic_desc": "Không tấn công 1.4s tích 100% Stealth: đòn tiếp theo gây x1.85 DMG & giảm hồi chiêu Lướt [Shift].",
		"armor_sets": ["rogue"],
		"weapons": ["dagger_shadow_kunai", "chakram_blood_jester"],
		"emblem": "acc_rogue_cloak",
		"trial_kit": {
			"weapon": "chakram_blood_jester",
			"head": "helm_rogue",
			"body": "chest_rogue",
			"legs": "greaves_rogue",
			"accessory": "acc_rogue_cloak",
		},
	},
	"paladin": {
		"id": "paladin",
		"name": "Thánh Kỵ Sĩ Quang Khiên",
		"short_name": "Thánh Kỵ Sĩ",
		"tier_tag": "Hệ Mở Rộng",
		"color": Color(1.0, 0.831, 0.329),
		"icon": "res://assets/ui/class_icon_paladin.png",
		"role_desc": "Pháo đài sống DEF tối đa, phản sát thương Thorns & tạo Giáp Ảo Hấp Thụ.",
		"mechanic_desc": "Đòn đánh cộng dồn Khiên Quang Minh hấp thụ sát thương & phản ngược đòn đánh vào Boss.",
		"armor_sets": ["paladin"],
		"weapons": ["hammer_sun_paladin", "lance_aegis_radiant"],
		"emblem": "acc_paladin_aegis",
		"trial_kit": {
			"weapon": "lance_aegis_radiant",
			"head": "helm_paladin",
			"body": "chest_paladin",
			"legs": "greaves_paladin",
			"accessory": "acc_paladin_aegis",
		},
	},
	"bard": {
		"id": "bard",
		"name": "Nhạc Sư Linh Âm",
		"short_name": "Nhạc Sư",
		"tier_tag": "Hệ Mở Rộng",
		"color": Color(1.0, 0.478, 0.784),
		"icon": "res://assets/ui/class_icon_bard.png",
		"role_desc": "Gảy đàn sóng âm xuyên quái & duy trì Nhịp Cộng Hưởng tăng Tốc Chiêu / Tốc Chạy.",
		"mechanic_desc": "Mỗi 3 nốt nhạc trúng đích kích hoạt Cao Trào Linh Âm (+18% Haste & +12% DMG cho toàn đội).",
		"armor_sets": ["bard"],
		"weapons": ["lute_sakura_chime", "harp_celestial_symphony"],
		"emblem": "acc_bard_metronome",
		"trial_kit": {
			"weapon": "harp_celestial_symphony",
			"head": "helm_bard",
			"body": "chest_bard",
			"legs": "greaves_bard",
			"accessory": "acc_bard_metronome",
		},
	},
	"alchemist": {
		"id": "alchemist",
		"name": "Giả Kim Thuật Sư",
		"short_name": "Giả Kim Sư",
		"tier_tag": "Hệ Mở Rộng",
		"color": Color(0.525, 0.961, 0.259),
		"icon": "res://assets/ui/class_icon_alchemist.png",
		"role_desc": "Ném bình axit & dung nham nổ vũng đốt DOT liên tục, khuếch đại hiệu quả mọi bình thuốc.",
		"mechanic_desc": "Tạo vũng hóa chất bào mòn giáp Boss mỗi giây & tăng +30%..+70% hiệu lực Bình Máu / Elixir.",
		"armor_sets": ["alchemist"],
		"weapons": ["flask_volatile_acid", "launcher_hellfire_alembic"],
		"emblem": "acc_alchemist_stone",
		"trial_kit": {
			"weapon": "launcher_hellfire_alembic",
			"head": "helm_alchemist",
			"body": "chest_alchemist",
			"legs": "greaves_alchemist",
			"accessory": "acc_alchemist_stone",
		},
	},
	"reaper": {
		"id": "reaper",
		"name": "Tử Thần Hắc Liêm",
		"short_name": "Tử Thần",
		"tier_tag": "Hệ Mở Rộng",
		"color": Color(1.0, 0.220, 0.439),
		"icon": "res://assets/ui/class_icon_reaper.png",
		"role_desc": "Vung đại liêm tích Hồn Ấn, hút sinh lực & giải phóng Phán Quyết Đoạt Mệnh.",
		"mechanic_desc": "Mỗi nhát chém tích 1–2 Soul Stacks (tối đa 5); đủ 5 Hồn Ấn kích hoạt Trảm Linh hồi máu & nổ chí mạng.",
		"armor_sets": ["reaper"],
		"weapons": ["scythe_crypt_warden", "scythe_samhain_harvester"],
		"emblem": "acc_reaper_lantern",
		"trial_kit": {
			"weapon": "scythe_samhain_harvester",
			"head": "helm_reaper",
			"body": "chest_reaper",
			"legs": "greaves_reaper",
			"accessory": "acc_reaper_lantern",
		},
	},
	"chronomancer": {
		"id": "chronomancer",
		"name": "Thời Không Tinh Sư",
		"short_name": "Thời Không",
		"tier_tag": "Hệ Mở Rộng",
		"color": Color(0.400, 0.969, 1.0),
		"icon": "res://assets/ui/class_icon_chronomancer.png",
		"role_desc": "Thao túng Con Lắc Kỳ Điểm làm chậm quái, giảm hồi chiêu Lướt & tua ngược thương tổn.",
		"mechanic_desc": "Đánh trúng mục tiêu áp Dấu Ấn Ngưng Đọng làm chậm Boss -35% & giảm mạnh tiêu hao Mana.",
		"armor_sets": ["chrono"],
		"weapons": ["orb_chrono_pendulum", "scepter_omega_singularity"],
		"emblem": "acc_chrono_pocketwatch",
		"trial_kit": {
			"weapon": "scepter_omega_singularity",
			"head": "helm_chrono",
			"body": "chest_chrono",
			"legs": "greaves_chrono",
			"accessory": "acc_chrono_pocketwatch",
		},
	},
	"engineer": {
		"id": "engineer",
		"name": "Kỹ Sư Cơ Khí Aether",
		"short_name": "Kỹ Sư",
		"tier_tag": "Hệ Chuyên Gia",
		"color": Color(1.0, 0.640, 0.220),
		"icon": "res://assets/ui/class_icon_engineer.png",
		"role_desc": "Triển khai Tháp Pháo Tự Động 3D, Drone Quay Hộ Vệ, Súng Điện Từ Tesla & Pháo Ray Gauss.",
		"mechanic_desc": "Đặt tối đa 2–6 Tháp Pháo 3D tự bắn Boss bay cao; vung Cờ-lê cạnh Tháp Pháo để Ép Xung +55% tốc bắn!",
		"armor_sets": ["engineer_brass", "engineer_steam", "engineer_clockwork", "engineer_pneumatic", "engineer_tesla", "engineer_mecha", "engineer_quantum"],
		"weapons": ["wrench_brass_overclock", "turret_brass_sentinel", "drone_clockwork_gyro", "railgun_steam_gauss"],
		"emblem": "acc_engineer_cog_emblem",
		"trial_kit": {
			"weapon": "turret_brass_sentinel",
			"head": "helm_engineer_brass",
			"body": "chest_engineer_brass",
			"legs": "greaves_engineer_brass",
			"accessory": "acc_engineer_cog_emblem",
		},
	},
}

const DUNGEONS: Array[Dictionary] = [
	{
		"id": "dungeon_01_emerald_grove",
		"num": 1,
		"name": "Cổng 1: Rừng Ngọc Lục Bảo Sương Mù",
		"mode_idx": 1,
		"mode_tag": "Mode 1 · Begin Journey",
		"level_range": "Lv 1–8",
		"boss_id": "boss_s1_prism_slime_emperor",
		"essence_id": "item_essence_nature",
		"color": Color(0.282, 0.902, 0.565),
		"desc": "Rừng sồi sương mù, đầm lầy Gel và Mỏ Đồng lộ thiên. Hạ Slime Đế Gelora mở khóa Cổng 2.",
		"waypoint_reward_id": "acc_hermes_boots",
	},
	{
		"id": "dungeon_02_rusted_quarry",
		"num": 2,
		"name": "Cổng 2: Hầm Mỏ Đá Rỉ Sét",
		"mode_idx": 1,
		"mode_tag": "Mode 1 · Begin Journey",
		"level_range": "Lv 8–14",
		"boss_id": "boss_s2_astral_watcher_oculus",
		"essence_id": "item_essence_nature",
		"color": Color(0.706, 0.408, 1.0),
		"desc": "Hầm mỏ sắt cổ & lồng giải cứu Thợ Rèn Torin ở mốc 50%. Hạ Nhãn Tinh Orbis mở Mộ Cổ.",
		"waypoint_reward_id": "item_crystal_heart",
	},
	{
		"id": "dungeon_03_whispering_catacombs",
		"num": 3,
		"name": "Cổng 3: Mộ Cổ Gió Hú",
		"mode_idx": 1,
		"mode_tag": "Mode 1 · Begin Journey",
		"level_range": "Lv 14–20",
		"boss_id": "boss_s3_warden_graveknight",
		"essence_id": "item_soul_ectoplasm",
		"color": Color(0.322, 0.910, 1.0),
		"desc": "Hầm mộ u minh của Kỵ Sĩ Ossian. Hạ Ossian để đánh thức Chronos và mở Mode 2!",
		"waypoint_reward_id": "acc_cloud_bottle",
	},
	{
		"id": "dungeon_04_spore_hive_caverns",
		"num": 4,
		"name": "Cổng 4: Động Tổ Ong Bào Tử Phát Quang",
		"mode_idx": 2,
		"mode_tag": "Mode 2 · Pre-Hardmode",
		"level_range": "Lv 21–28",
		"boss_id": "boss_s4_vespera_matriarch",
		"essence_id": "item_essence_nature",
		"color": Color(1.0, 0.831, 0.290),
		"desc": "Hang mật ong bào tử phát quang & giải cứu Giả Kim Mira ở mốc 50%. Boss: Nữ Hoàng Vespera.",
		"waypoint_reward_id": "item_elixir_fury",
	},
	{
		"id": "dungeon_05_aether_crystal_grotto",
		"num": 5,
		"name": "Cổng 5: Động Tinh Thể Aether Ngầm",
		"mode_idx": 2,
		"mode_tag": "Mode 2 · Pre-Hardmode",
		"level_range": "Lv 28–36",
		"boss_id": "boss_s5_abyssal_wyrm_ouroboros",
		"essence_id": "item_gear_chrono",
		"color": Color(0.282, 0.800, 1.0),
		"desc": "Hang tinh thể Aether rực sáng & Golem cổ đại. Boss: Minh Xà Khoan Đá Ouroboros.",
		"waypoint_reward_id": "item_crystal_heart",
	},
	{
		"id": "dungeon_06_crimson_void_rift",
		"num": 6,
		"name": "Cổng 6: Khe Nứt Hắc Diện Huyết Tinh",
		"mode_idx": 2,
		"mode_tag": "Mode 2 · Pre-Hardmode",
		"level_range": "Lv 36–44",
		"boss_id": "boss_malakor",
		"essence_id": "item_soul_ectoplasm",
		"color": Color(1.0, 0.220, 0.314),
		"desc": "Vết rách Huyết Nguyệt nơi Chúa Tể Hư Không Malakor ngự trị. Rớt Lõi Hư Không & Huyết Nguyệt Đại Kiếm.",
		"waypoint_reward_id": "item_elixir_ironskin",
	},
	{
		"id": "dungeon_07_molten_underforge",
		"num": 7,
		"name": "Cổng 7: Lò Rèn Địa Tâm Nóng Chảy",
		"mode_idx": 2,
		"mode_tag": "Mode 2 · Gatekeeper",
		"level_range": "Lv 44–50",
		"boss_id": "boss_s7_magma_bastion_vulcan",
		"essence_id": "item_shard_solar",
		"color": Color(1.0, 0.416, 0.133),
		"desc": "Pháo đài dung nham địa tâm của Vulcanus. Hạ Boss để phá phong ấn, chính thức mở HARD MODE!",
		"waypoint_reward_id": "item_crystal_heart",
	},
	{
		"id": "dungeon_08_clockwork_citadel",
		"num": 8,
		"name": "Cổng 8: Thành Cổ Cơ Giới Tinh Hà",
		"mode_idx": 3,
		"mode_tag": "Mode 3 · Hardmode",
		"level_range": "Lv 51–62",
		"boss_id": "boss_s8_chrono_twins_castor_pollux",
		"essence_id": "item_gear_chrono",
		"color": Color(0.329, 0.847, 1.0),
		"desc": "Thành phố bánh răng thời không. Hạ Song Tử Castor & Pollux thu Bánh Răng Thời Không chế Cánh 3D!",
		"waypoint_reward_id": "item_gear_chrono",
	},
	{
		"id": "dungeon_09_overgrown_worldtree",
		"num": 9,
		"name": "Cổng 9: Rễ Cây Thế Giới Ngầm Yggdra",
		"mode_idx": 3,
		"mode_tag": "Mode 3 · Hardmode",
		"level_range": "Lv 62–74",
		"boss_id": "boss_s9_verdant_behemoth_sylvanus",
		"essence_id": "item_essence_nature",
		"color": Color(0.369, 1.0, 0.533),
		"desc": "Khu rừng rễ Thần Mộc giàu Quả Thần Mộc (tăng trần HP tới 600). Boss: Cự Thú Sylvanus.",
		"waypoint_reward_id": "item_worldtree_fruit",
	},
	{
		"id": "dungeon_10_sunken_abyss_trench",
		"num": 10,
		"name": "Cổng 10: Vực Thẳm Đại Dương Đen",
		"mode_idx": 3,
		"mode_tag": "Mode 3 · Hardmode",
		"level_range": "Lv 74–86",
		"boss_id": "boss_s10_leviathan_tidemaster",
		"essence_id": "item_soul_ectoplasm",
		"color": Color(0.227, 0.894, 1.0),
		"desc": "Rãnh biển sâu thủy triều điện quang. Hạ Hải Vương Thalassor để tiến vào Thánh Điện Nhật Nguyệt.",
		"waypoint_reward_id": "item_worldtree_fruit",
	},
	{
		"id": "dungeon_11_solar_lunar_sanctum",
		"num": 11,
		"name": "Cổng 11: Thánh Điện Nhật Nguyệt Giao Hòa",
		"mode_idx": 3,
		"mode_tag": "Mode 3 · Hardmode",
		"level_range": "Lv 86–95",
		"boss_id": "boss_s11_eclipse_archbishop_solaris",
		"essence_id": "item_shard_solar",
		"color": Color(1.0, 0.745, 0.220),
		"desc": "Nơi ngự trị 4 Trụ Nguyên Tố & Đại Tư Tế Nhật Thực Solaris. Rớt Tinh Mảnh Nhật Quang Tier 4.",
		"waypoint_reward_id": "item_shard_solar",
	},
	{
		"id": "dungeon_12_throne_of_eternity",
		"num": 12,
		"name": "Cổng 12: Ngai Vàng Vô Cực Ngoài Tinh Không",
		"mode_idx": 3,
		"mode_tag": "FINAL BOSS · Phá Đảo",
		"level_range": "Lv 95–100",
		"boss_id": "boss_s12_aetherion_eternal_architect",
		"essence_id": "item_shard_solar",
		"color": Color(0.831, 0.361, 1.0),
		"desc": "Đấu trường kính sao tinh không. Hạ Vô Cực Tinh Thần Aetherion để PHÁ ĐẢO & mở Tháp Vô Tận!",
		"waypoint_reward_id": "acc_wings_architect",
	},
]

const ENDLESS_TOWER: Dictionary = {
	"id": "endless_tower_100",
	"name": "Tháp Vô Tận 100 Tầng (Boss Rush)",
	"max_floor": 100,
	"boss_floor": 100,
	"boss_id": "boss_e7_omega_chronos_prime",
	"mode_tag": "Hậu Phá Đảo · Tầng 100",
	"level_range": "Lv 100+",
	"color": Color(0.220, 0.894, 1.0),
	"desc": "Thử thách Hậu Phá Đảo tại Kiến Trúc Sư Chronos — leo tới Tầng 100 đối đầu Superboss ẩn Omega-Zero!",
	"unlock_req_boss": "boss_s12_aetherion_eternal_architect",
	"reward_id": "scepter_omega_singularity",
}

const EVENT_BOSSES: Array[Dictionary] = [
	{
		"boss_id": "boss_e1_sakura_stag_kami",
		"code": "E1",
		"event_name": "Mùa Hoa Anh Đào (Đêm Đom Đóm)",
		"incense_cost_gold": 150,
		"daytime_challenge": false,
		"mode_idx": 1,
		"color": Color(1.0, 0.533, 0.776),
		"desc": "Đốt Hương Anh Đào gọi Tinh Linh Hươu Hanami — rớt Cung & Đàn Tỳ Bà Hoa Anh Đào.",
	},
	{
		"boss_id": "boss_e2_bloodmoon_jester",
		"code": "E2",
		"event_name": "Đêm Huyết Nguyệt Sơ Cấp",
		"incense_cost_gold": 250,
		"daytime_challenge": false,
		"mode_idx": 1,
		"color": Color(1.0, 0.231, 0.400),
		"desc": "Đốt Hương Huyết Nguyệt gọi Hề Rối Pierrot — rớt Luân Đao Huyết Nguyệt & Áo Choàng Ảnh Vũ.",
	},
	{
		"boss_id": "boss_e3_sky_galleon_tempest",
		"code": "E3",
		"event_name": "Bão Gió Lốc Không Tặc",
		"incense_cost_gold": 400,
		"daytime_challenge": false,
		"mode_idx": 2,
		"color": Color(0.329, 0.859, 1.0),
		"desc": "Đốt Hương Bão Tố gọi Chiến Hạm Skydrake — rớt Nỏ Đại Bác Dây Cót & Ống Tên Tinh Giới.",
	},
	{
		"boss_id": "boss_e4_mirage_sand_sphinx",
		"code": "E4",
		"event_name": "Bão Cát Ảo Ảnh Kim Tự Tháp",
		"incense_cost_gold": 500,
		"daytime_challenge": false,
		"mode_idx": 2,
		"color": Color(1.0, 0.776, 0.259),
		"desc": "Đốt Hương Sa Mạc gọi Nhân Sư Aurea — rớt Đá Triết Gia, Thánh Khiên & Thuốc Cuồng Nộ.",
	},
	{
		"boss_id": "boss_e5_seraphina_prism_empress",
		"code": "E5",
		"event_name": "Đêm Đom Đóm Khúc Xạ (Ban Ngày 1-Hit)",
		"incense_cost_gold": 850,
		"daytime_challenge": true,
		"mode_idx": 3,
		"color": Color(1.0, 0.431, 0.831),
		"desc": "Gọi vào Ban Ngày để mở Chế Độ Tử Thần 1-Hit KO! Hạ Seraphina nhận Terraprisma, Đàn Hạc & Cánh Ánh Sao.",
	},
	{
		"boss_id": "boss_e6_pumpkin_dreadlord_samhain",
		"code": "E6",
		"event_name": "Đêm Hội Trăng Máu 15 Wave",
		"incense_cost_gold": 950,
		"daytime_challenge": false,
		"mode_idx": 3,
		"color": Color(0.298, 1.0, 0.533),
		"desc": "Đốt Hương Hắc Hỏa gọi Lãnh Chúa Samhain — rớt Tử Liêm Hắc Hỏa & Lò Phun Giả Kim Dung Nham.",
	},
	{
		"boss_id": "boss_e7_omega_chronos_prime",
		"code": "E7",
		"event_name": "Tháp Vô Tận Tầng 100 (Superboss)",
		"incense_cost_gold": 1500,
		"daytime_challenge": false,
		"mode_idx": 3,
		"color": Color(0.220, 0.894, 1.0),
		"desc": "Khiêu chiến trực tiếp Nguyên Mẫu Hư Không Omega-Zero — rớt Quyền Trượng Kỳ Điểm & Thiên Kiếm Aetherfall!",
	},
]

const REFORGE_PREFIXES: Array[Dictionary] = [
	{"id": "normal", "name": "Thường", "color": Color(0.816, 0.847, 0.910), "dmg_mult": 1.00, "crit_add": 0.00, "haste_add": 0.00, "mana_disc": 0.00},
	{"id": "sharp", "name": "Sắc Bén", "color": Color(0.659, 0.941, 0.722), "dmg_mult": 1.08, "crit_add": 0.03, "haste_add": 0.00, "mana_disc": 0.00},
	{"id": "furious", "name": "Cuồng Nộ", "color": Color(1.0, 0.557, 0.361), "dmg_mult": 1.14, "crit_add": 0.04, "haste_add": 0.05, "mana_disc": 0.00},
	{"id": "swift", "name": "Tốc Chiến", "color": Color(0.400, 0.949, 1.0), "dmg_mult": 1.06, "crit_add": 0.04, "haste_add": 0.14, "mana_disc": 0.04},
	{"id": "keen", "name": "Tinh Chuẩn", "color": Color(1.0, 0.886, 0.431), "dmg_mult": 1.10, "crit_add": 0.12, "haste_add": 0.04, "mana_disc": 0.05},
	{"id": "ruthless", "name": "Bá Chủ", "color": Color(1.0, 0.322, 0.471), "dmg_mult": 1.22, "crit_add": 0.06, "haste_add": 0.06, "mana_disc": 0.00},
	{"id": "starlit", "name": "Ánh Sao", "color": Color(0.510, 0.831, 1.0), "dmg_mult": 1.16, "crit_add": 0.08, "haste_add": 0.08, "mana_disc": 0.16},
	{"id": "voidforged", "name": "Hư Không", "color": Color(0.776, 0.471, 1.0), "dmg_mult": 1.25, "crit_add": 0.10, "haste_add": 0.10, "mana_disc": 0.10},
	{"id": "legendary", "name": "Huyền Thoại", "color": Color(1.0, 0.824, 0.290), "dmg_mult": 1.32, "crit_add": 0.14, "haste_add": 0.14, "mana_disc": 0.12},
	{"id": "mythic_aetherfall", "name": "Thần Thoại Aetherfall", "color": Color(1.0, 0.471, 0.910), "dmg_mult": 1.45, "crit_add": 0.18, "haste_add": 0.18, "mana_disc": 0.20},
]

const BOBO_SHOP_ITEMS: Array[Dictionary] = [
	{"item_id": "item_potion_heal", "count": 3, "price": 45, "category": "Thuốc & Buff"},
	{"item_id": "item_potion_mana", "count": 3, "price": 45, "category": "Thuốc & Buff"},
	{"item_id": "item_elixir_fury", "count": 1, "price": 120, "category": "Thuốc & Buff"},
	{"item_id": "item_elixir_ironskin", "count": 1, "price": 120, "category": "Thuốc & Buff"},
	{"item_id": "item_torch", "count": 10, "price": 25, "category": "Thám Hiểm"},
	{"item_id": "item_wood", "count": 10, "price": 30, "category": "Tiếp Tế"},
	{"item_id": "item_stone", "count": 10, "price": 35, "category": "Tiếp Tế"},
	{"item_id": "item_bar_copper", "count": 3, "price": 90, "category": "Tiếp Tế"},
	{"item_id": "item_bar_iron", "count": 3, "price": 160, "category": "Tiếp Tế"},
	{"item_id": "item_crystal_aether", "count": 2, "price": 240, "category": "Tiếp Tế"},
	{"item_id": "acc_hermes_boots", "count": 1, "price": 350, "category": "Phụ Kiện"},
	{"item_id": "acc_cloud_bottle", "count": 1, "price": 380, "category": "Phụ Kiện"},
	{"item_id": "item_boss_idol", "count": 1, "price": 300, "category": "Đặc Biệt"},
	{"item_id": "item_crystal_heart", "count": 1, "price": 500, "category": "Đặc Biệt"},
]


## Return class metadata dictionary for `class_id`, or empty Dictionary if unknown.
static func get_class_info(class_id: String) -> Dictionary:
	if CLASSES.has(class_id):
		var cls: Dictionary = CLASSES[class_id]
		return cls
	return {}


## Infer active combat class from equipped weapon first, falling back to full armor set, then "melee".
static func detect_active_class(weapon_id: String, active_armor_set: String) -> String:
	if weapon_id != "" and GameData.ITEMS.has(weapon_id):
		var info: Dictionary = GameData.ITEMS[weapon_id]
		var wc: String = String(info.get("weapon_class", "")).to_lower()
		if CLASSES.has(wc):
			return wc
		var kind_s: String = String(info.get("kind", "")).to_lower()
		match kind_s:
			"melee", "melee_wave", "melee_zenith":
				return "melee"
			"ranger", "ranged":
				return "ranger"
			"mage":
				return "mage"
			"summoner", "summoner_bee", "summoner_whip":
				return "summoner"
			"rogue", "paladin", "bard", "alchemist", "reaper", "chronomancer", "engineer":
				return kind_s
			"engineer_wrench", "engineer_turret", "engineer_drone", "engineer_railgun", "engineer_tesla", "engineer_mine":
				return "engineer"

	if active_armor_set != "":
		var reg_cls: String = ArmorSetRegistry.get_set_class(active_armor_set)
		if reg_cls != "" and CLASSES.has(reg_cls):
			return reg_cls
		for cid in CLASS_ORDER:
			var cls: Dictionary = CLASSES[cid]
			var sets_arr: Array = cls.get("armor_sets", [])
			if sets_arr.has(active_armor_set):
				return cid

	return "melee"


## XP required to advance from level `lv` (clamped 1..100) to `lv + 1`.
static func xp_for_level(lv: int) -> int:
	var l: int = clampi(lv, 1, 100)
	return int(round(80.0 + float(l) * 35.0 + pow(float(l), 1.65) * 8.5))


## Look up Terraria-style weapon prefix dictionary by `prefix_id`, defaulting to "normal".
static func get_prefix_info(prefix_id: String) -> Dictionary:
	for p_raw in REFORGE_PREFIXES:
		var p: Dictionary = p_raw
		if String(p.get("id", "")) == prefix_id:
			return p
	var fallback: Dictionary = REFORGE_PREFIXES[0]
	return fallback


## Roll a reforge prefix with Torin's Pity guarantee: 9th roll (`pity_count >= 8`) guarantees top tier.
static func roll_reforge_prefix(pity_count: int) -> Dictionary:
	if pity_count >= 8:
		var top: Dictionary = REFORGE_PREFIXES[REFORGE_PREFIXES.size() - 1]
		return top
	var weights: Array[int] = [0, 22, 18, 16, 14, 11, 8, 6, 4, 2]
	var total_w: int = 0
	for w in weights:
		total_w += w
	var roll: int = randi() % maxi(1, total_w)
	var acc: int = 0
	for i in range(REFORGE_PREFIXES.size()):
		acc += weights[i]
		if roll < acc:
			var picked: Dictionary = REFORGE_PREFIXES[i]
			return picked
	var default_pick: Dictionary = REFORGE_PREFIXES[1]
	return default_pick


## Compute Gold Coin sell price for any item in GameData.ITEMS.
static func get_item_sell_price(item_id: String) -> int:
	if item_id == "" or not GameData.ITEMS.has(item_id):
		return 5
	var info: Dictionary = GameData.ITEMS[item_id]
	var kind_s: String = String(info.get("kind", "material"))
	match kind_s:
		"melee", "melee_wave", "melee_zenith", "ranged", "ranger", "mage", "summoner", "summoner_bee", "summoner_whip", "rogue", "paladin", "bard", "alchemist", "reaper", "chronomancer", "engineer", "engineer_wrench", "engineer_turret", "engineer_drone", "engineer_railgun", "engineer_tesla", "engineer_mine":
			return maxi(18, int(round(float(info.get("damage", 20)) * 2.4)))
		"pickaxe":
			return maxi(20, int(info.get("power", 40)) * 2)
		"armor":
			return maxi(24, int(info.get("defense", 2)) * 20 + int(info.get("bonus_hp", 0)) / 2)
		"accessory":
			return maxi(60, 70 + int(info.get("defense", 0)) * 16 + int(info.get("wing_tier", 0)) * 180 + int(round(float(info.get("dmg_bonus", 0.0)) * 420.0)))
		"consumable":
			if int(info.get("perm_hp", 0)) > 0:
				return 180
			if int(info.get("perm_fruit_hp", 0)) > 0:
				return 280
			if String(info.get("buff_id", "")) != "":
				return 42
			return maxi(10, int(info.get("heal", 0)) / 3 + int(info.get("mana", 0)) / 3)
		"summon_boss":
			return 110
		"structure":
			return 16
		_:
			if kind_s.begins_with("skin_"):
				return 150
			var special_prices: Dictionary = {
				"item_core_crimson": 140,
				"item_shard_solar": 130,
				"item_soul_ectoplasm": 70,
				"item_gear_chrono": 65,
				"item_essence_nature": 55,
				"item_bar_aether": 42,
				"item_ore_crimson": 28,
				"item_crystal_aether": 24,
				"item_bar_iron": 20,
				"item_bar_copper": 12,
			}
			return int(special_prices.get(item_id, 6))


## Look up a campaign dungeon dictionary by ID, or return empty Dictionary if not found.
static func get_dungeon_by_id(d_id: String) -> Dictionary:
	for d_raw in DUNGEONS:
		var d: Dictionary = d_raw
		if String(d.get("id", "")) == d_id:
			return d
	return {}
