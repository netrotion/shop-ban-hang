---
id: 00-MOC-Gameplay-Graph
entity_type: hub
name: 'Bản Đồ Tri Thức Gameplay — Aetherfall: Terraria 3D2D'
tags:
- hub
code_refs:
- scripts/core/game_data.gd
- scripts/core/class_registry.gd
- scripts/core/campaign_roster.gd
- tools/gameplay_kg_engine.py
- tools/obsidian_kg_mcp.py
---

# Bản Đồ Tri Thức Gameplay — Aetherfall: Terraria 3D2D

> **Nguồn Chân Lý Duy Nhất (Single Source of Truth)** cho toàn bộ thiết kế gameplay, **11 Hệ Chiến Đấu (11 Classes — gồm Kỹ Sư Cơ Khí Aether)**, **2,520 Items**, **2,351 Công Thức**, **156 Bộ Giáp**, kịch bản phá đảo 3 giai đoạn, 12 cổng hầm ngục, 6 NPC, **37 Boss** (`454` tuyệt kỹ 3D chống bay độc bản) và kỹ năng 2D3D.

## 1. Kiến Trúc, Kịch Bản & Đồng Bộ
- [[01-Architecture-and-Sync-Spec]] — Quy trình Graph-First, Quy tắc 24-View Đa Góc Nghiêng & lệnh sync
- [[03-Campaign-Master-Scenario]] — **Kịch Bản Toàn Tập: Cày Cuốc Từ Cấp 1 Đến Phá Đảo (3 Giai Đoạn)**
- [[04-Campaign-Roadmap.canvas]] — Sơ đồ Canvas Lộ Trình 3 Giai Đoạn, 12 Cổng Hầm Ngục, 19 Boss & 6 NPC
- [[02-Progression-Tree.canvas]] — Sơ đồ Canvas tiến trình chế tạo hiện tại
- [[decisions-log]] — Nhật ký mọi thay đổi gameplay

## 2. Kịch Bản 3 Giai Đoạn (Campaign Modes)
- [[mode_1_begin_journey]] (`Lv 1–20`: 3 Boss Hành Trình + 2 Boss Sự Kiện)
- [[mode_2_pre_hardmode]] (`Lv 21–50`: 4 Boss Hành Trình + 2 Boss Sự Kiện)
- [[mode_3_hardmode]] (`Lv 51–100+`: 5 Boss Hành Trình + 3 Boss Sự Kiện & Phá Đảo!)

## 3. Dàn 6 NPC Tương Tác & Nhân Vật 8 Hướng (24-View)
- **NPC Thánh Địa**: [[npc_elder_lumina]] · [[npc_bobo_merchant]] · [[npc_torin_blacksmith]] · [[npc_lyra_huntress]] · [[npc_mira_alchemist]] · [[npc_chronos_gatekeeper]]
- **Nhân vật chơi được & Đồng hành**: [[hero_unicorn]] · [[hero_purin]] · [[hero_chiikawa]] · [[hero_hachiware]] · [[hero_usagi]] · [[hero_courage_eggplant]] · [[hero_tapi_potato]] · [[hero_lollipop_kid]] · [[hero_propeller_hamster]] · [[hero_wanderer]] · [[hero_vanguard]] · [[companion_gemini]]

## 4. 12 Cổng Hầm Ngục Viễn Chinh (0% → 100% Boss Seal)
- **Begin Journey**: [[dungeon_01_emerald_grove]] · [[dungeon_02_rusted_quarry]] · [[dungeon_03_whispering_catacombs]]
- **Pre-Hard Mode**: [[dungeon_04_spore_hive_caverns]] · [[dungeon_05_aether_crystal_grotto]] · [[dungeon_06_crimson_void_rift]] · [[dungeon_07_molten_underforge]]
- **Hard Mode**: [[dungeon_08_clockwork_citadel]] · [[dungeon_09_overgrown_worldtree]] · [[dungeon_10_sunken_abyss_trench]] · [[dungeon_11_solar_lunar_sanctum]] · [[dungeon_12_throne_of_eternity]]

## 5. Quái Vật & 20 Boss 2D3D (`12 Hành Trình` + `7 Sự Kiện` + `1 Final Boss Thử Nghiệm X0`)
- **Quái thường**: [[mob_slime]] · [[mob_raider]] · [[mob_golem]]
- **Boss Hành Trình Mode 1**: [[boss_s1_prism_slime_emperor]] · [[boss_s2_astral_watcher_oculus]] · [[boss_s3_warden_graveknight]]
- **Boss Hành Trình Mode 2**: [[boss_s4_vespera_matriarch]] · [[boss_s5_abyssal_wyrm_ouroboros]] · [[boss_malakor]] · [[boss_s7_magma_bastion_vulcan]]
- **Boss Hành Trình Mode 3**: [[boss_s8_chrono_twins_castor_pollux]] · [[boss_s9_verdant_behemoth_sylvanus]] · [[boss_s10_leviathan_tidemaster]] · [[boss_s11_eclipse_archbishop_solaris]] · [[boss_s12_aetherion_eternal_architect]]
- **Boss Sự Kiện (`T = 2 + 2 + 3`)**: [[boss_e1_sakura_stag_kami]] · [[boss_e2_bloodmoon_jester]] · [[boss_e3_sky_galleon_tempest]] · [[boss_e4_mirage_sand_sphinx]] · [[boss_e5_seraphina_prism_empress]] · [[boss_e6_pumpkin_dreadlord_samhain]] · [[boss_e7_omega_chronos_prime]]
- **Final Boss Thử Nghiệm Đa Bộ Phận (`X0`)**: [[boss_x0_nihilus_abyssal_apocalypse]] (6 Bộ Phận · 4 Pha · 22 Tuyệt Kỹ · Triệu hồi bằng [[item_sigil_nihilus]])

## 6. Vũ Khí Theo 10 Hệ Chiến Đấu (27 Vũ Khí)
- **Melee (`melee`)**: [[sword_explorer]] · [[sword_rune]] · [[sword_bloodmoon]] · [[sword_zenith_aetherfall]] · [[weapon_rainbow_lollipop]] (rèn qua [[recipe_weapon_rainbow_lollipop]])
- **Ranger (`ranger`)**: [[bow_sakura_wind]] · [[crossbow_clockwork]] · [[gun_supernova]]
- **Mage (`mage`)**: [[staff_starlight]] · [[tome_verdant_spore]] · [[staff_eclipse_prism]] · [[scepter_nihilus_apocalypse]]
- **Summoner (`summoner`)**: [[staff_vespera_bee]] · [[whip_soul_vine]] · [[summon_terraprisma]]
- **Rogue (`rogue`)**: [[dagger_shadow_kunai]] · [[chakram_blood_jester]]
- **Paladin (`paladin`)**: [[hammer_sun_paladin]] · [[lance_aegis_radiant]]
- **Bard (`bard`)**: [[lute_sakura_chime]] · [[harp_celestial_symphony]]
- **Alchemist (`alchemist`)**: [[flask_volatile_acid]] · [[launcher_hellfire_alembic]]
- **Reaper (`reaper`)**: [[scythe_crypt_warden]] · [[scythe_samhain_harvester]]
- **Chronomancer (`chronomancer`)**: [[orb_chrono_pendulum]] · [[scepter_omega_singularity]]

## 7. 12 Bộ Giáp (36 Món), 16 Phụ Kiện, Nguyên Liệu & Tiêu Hao (120 Items Tổng)
- **Công cụ & Xây dựng**: [[pickaxe_copper]] · [[pickaxe_iron]] · [[pickaxe_aether]] · [[item_torch]] · [[item_workbench]] · [[item_furnace]] · [[item_brick]] · [[item_banner_frame]] · [[item_boss_idol]] · [[item_sigil_nihilus]] (rèn qua [[recipe_sigil_nihilus]])
- **Skin Hóa Thân**: [[skin_purin]] · [[skin_unicorn]] · [[skin_chiikawa]] · [[skin_hachiware]] · [[skin_usagi]] · [[skin_courage_eggplant]] · [[skin_tapi_potato]] · [[skin_lollipop_kid]] · [[skin_propeller_hamster]]
- **Vật liệu & Tinh hoa Boss**: [[item_wood]] · [[item_stone]] · [[item_gel]] · [[item_lens]] · [[item_ore_copper]] · [[item_bar_copper]] · [[item_ore_iron]] · [[item_bar_iron]] · [[item_crystal_aether]] · [[item_ore_crimson]] · [[item_bar_aether]] · [[item_core_crimson]] · [[item_essence_nature]] · [[item_gear_chrono]] · [[item_soul_ectoplasm]] · [[item_shard_solar]]
- **Tiêu hao & Nâng Trần HP**: [[item_potion_heal]] · [[item_potion_mana]] · [[item_elixir_fury]] · [[item_elixir_ironskin]] · [[item_crystal_heart]] · [[item_worldtree_fruit]]
- **3 Bộ Giáp Cơ Bản**: [[helm_copper]]/[[chest_copper]]/[[greaves_copper]] · [[helm_vanguard]]/[[armor_vanguard]]/[[greaves_vanguard]] · [[helm_aether]]/[[chest_aether]]/[[greaves_aether]]
- **9 Bộ Giáp Chuyên Hệ**: [[helm_solar_vanguard]]/[[chest_solar_vanguard]]/[[greaves_solar_vanguard]] · [[helm_ranger]]/[[chest_ranger]]/[[greaves_ranger]] · [[helm_summoner]]/[[chest_summoner]]/[[greaves_summoner]] · [[helm_rogue]]/[[chest_rogue]]/[[greaves_rogue]] · [[helm_paladin]]/[[chest_paladin]]/[[greaves_paladin]] · [[helm_bard]]/[[chest_bard]]/[[greaves_bard]] · [[helm_alchemist]]/[[chest_alchemist]]/[[greaves_alchemist]] · [[helm_reaper]]/[[chest_reaper]]/[[greaves_reaper]] · [[helm_chrono]]/[[chest_chrono]]/[[greaves_chrono]]
- **16 Phụ Kiện**: [[acc_hermes_boots]] · [[acc_cloud_bottle]] · [[acc_dash_shield]] · [[acc_mana_flower]] · [[acc_warrior_emblem]] · [[acc_ranger_quiver]] · [[acc_mage_emblem]] · [[acc_summoner_scroll]] · [[acc_rogue_cloak]] · [[acc_paladin_aegis]] · [[acc_bard_metronome]] · [[acc_alchemist_stone]] · [[acc_reaper_lantern]] · [[acc_chrono_pocketwatch]] · [[acc_wings_starlight]] · [[acc_wings_architect]]

## 8. Trạm Chế Tạo, Tài Nguyên & Kỹ Năng 2D3D
- **Trạm**: [[station_anywhere]] · [[station_workbench]] · [[station_furnace]] · [[station_altar]]
- **Mỏ & Cây**: [[node_tree_oak]] · [[node_tree_blossom]] · [[node_rock_stone]] · [[node_ore_copper]] · [[node_ore_iron]] · [[node_crystal_aether]] · [[node_ore_crimson]] · [[node_treasure_chest]]
- **Kỹ năng & VFX**: [[vfx_slash_arc]] · [[vfx_sword_wave]] · [[vfx_star_bolt]] · [[vfx_void_orb]] · [[vfx_transform_burst]] · [[vfx_boss_defeat_nova]] · [[vfx_terraprisma_blade]] · [[vfx_terraprisma_slash]] · [[skill_dash]] · [[prop_player_gravestone]]
- **21 Texture Chiêu Thức & Điện Ảnh Boss Độc Bản**: [[vfx_boss_s1_royal_gel_prism]] · [[vfx_boss_s2_astral_eye_ray]] · [[vfx_boss_s3_crypt_soul_scythe]] · [[vfx_boss_s4_vespera_honey_stinger]] · [[vfx_boss_s5_ouroboros_drill_fang]] · [[vfx_boss_s6_malakor_blood_crescent]] · [[vfx_boss_s7_vulcan_magma_meteor]] · [[vfx_boss_s8_chrono_gear_lance]] · [[vfx_boss_s9_sylvanus_thorn_lotus]] · [[vfx_boss_s10_leviathan_storm_trident]] · [[vfx_boss_s11_solaris_eclipse_corona]] · [[vfx_boss_s12_aetherion_cosmic_comet]] · [[vfx_boss_e1_hanami_sakura_petal]] · [[vfx_boss_e2_pierrot_crimson_card]] · [[vfx_boss_e3_tempest_sky_cannonball]] · [[vfx_boss_e4_sphinx_ankh_sandblade]] · [[vfx_boss_e5_seraphina_prism_lance]] · [[vfx_boss_e6_samhain_jack_lantern]] · [[vfx_boss_e7_omega_phase_xblade]] · [[vfx_nihilus_colossal_deathray]] · [[vfx_nihilus_apocalypse_cinematic]]

## 9. Hệ Thống Cốt Lõi & Mở Rộng
- [[sys_combat_and_physics]] · [[sys_mana_and_arcane_regen]] · [[sys_adaptive_soundtrack_bgm]] · [[sys_camera_3modes]] · [[sys_armor_and_equipment]] · [[sys_crafting_and_inventory]] · [[sys_sandbox_dev]] · [[sys_ingame_chat]] · [[sys_polygonal_world_blocks]] · [[sys_multiplayer_and_coop_raid]] · [[sys_game_menu_save_and_settings]] · [[sys_dungeon_portals_and_progress]] · [[sys_npc_town_and_quests]] · [[sys_classes_leveling_and_accessories]] · [[sys_world_events_and_endgame]]

## 10. Mở Rộng Lô 01–12: Hệ Kỹ Sư Cơ Khí Aether, +2,400 Items & +17 Boss Mới
- **Danh mục Vật phẩm Lô 01–12 (`+2,400` items -> `2,520` tổng)**: [[catalog_batch_01]] · [[catalog_batch_02]] · [[catalog_batch_03]] · [[catalog_batch_04]] · [[catalog_batch_05]] · [[catalog_batch_06]] · [[catalog_batch_07]] · [[catalog_batch_08]] · [[catalog_batch_09]] · [[catalog_batch_10]] · [[catalog_batch_11]] · [[catalog_batch_12]]
- **Danh mục Công thức Lô 01–12 (`+2,256` công thức -> `2,351` tổng)**: [[recipes_batch_01]] · [[recipes_batch_02]] · [[recipes_batch_03]] · [[recipes_batch_04]] · [[recipes_batch_05]] · [[recipes_batch_06]] · [[recipes_batch_07]] · [[recipes_batch_08]] · [[recipes_batch_09]] · [[recipes_batch_10]] · [[recipes_batch_11]] · [[recipes_batch_12]]
- **10 Boss Hành Trình Mở Rộng (`S13..S22`)**: [[boss_s13_clockwork_colossus_automat]] · [[boss_s14_steam_locomotive_leviathan]] · [[boss_s15_tesla_archon_voltaris]] · [[boss_s16_frost_wyvern_borealis]] · [[boss_s17_magma_hydra_pyroth]] · [[boss_s18_plague_alchemist_morbus]] · [[boss_s19_abyssal_kraken_charybdis]] · [[boss_s20_solar_obelisk_amunra]] · [[boss_s21_storm_dragon_zephyrus]] · [[boss_s22_necro_lich_malphas]]
- **7 Boss Sự Kiện Mở Rộng (`E8..E14`)**: [[boss_e8_neon_cyber_mantis]] · [[boss_e9_glacial_valkyrie_skadi]] · [[boss_e10_cinder_phoenix_solenne]] · [[boss_e11_ancient_treant_yggdrakon]] · [[boss_e12_crimson_count_nosferatu]] · [[boss_e13_celestial_maestro_orpheus]] · [[boss_e14_grand_inquisitor_luxion]]
