---
id: sys_dungeon_portals_and_progress
entity_type: system
name: Hệ Thống 12 Cổng Hầm Ngục, Thanh Đồng Điệu (0–100%) & Phong Ấn Boss
status: implemented
tags:
- system
- campaign
code_refs:
- scripts/core/class_registry.gd
- scripts/core/campaign_roster.gd
- scripts/main_game.gd
---

# Hệ Thống 12 Cổng Hầm Ngục, Thanh Đồng Điệu & Phong Ấn Boss (`sys_dungeon_portals_and_progress`)

> Kết nối **Thánh Địa Khởi Nguyên** ([[npc_chronos_gatekeeper]] & 6 NPC) với **12 Cổng Hầm Ngục 3D** chia qua 3 giai đoạn và **Tháp Vô Tận 100 Tầng**!

## 1. Lộ Trình 12 Cổng & Tinh Hoa Rớt Boss (`ClassRegistry.DUNGEONS`)
1. [[dungeon_01_emerald_grove]] → [[boss_s1_prism_slime_emperor]] · Tinh hoa: [[item_essence_nature]]
2. [[dungeon_02_rusted_quarry]] (cứu [[npc_torin_blacksmith]] ở 50%) → [[boss_s2_astral_watcher_oculus]] · [[item_crystal_heart]]
3. [[dungeon_03_whispering_catacombs]] → [[boss_s3_warden_graveknight]] · Tinh hoa: [[item_soul_ectoplasm]] (Mở Mode 2!)
4. [[dungeon_04_spore_hive_caverns]] (cứu [[npc_mira_alchemist]] ở 50%) → [[boss_s4_vespera_matriarch]] · [[item_essence_nature]]
5. [[dungeon_05_aether_crystal_grotto]] → [[boss_s5_abyssal_wyrm_ouroboros]] · [[item_gear_chrono]]
6. [[dungeon_06_crimson_void_rift]] → [[boss_malakor]] · [[item_core_crimson]] & [[sword_bloodmoon]]
7. [[dungeon_07_molten_underforge]] → [[boss_s7_magma_bastion_vulcan]] · [[item_shard_solar]] (Mở Hardmode Mode 3!)
8. [[dungeon_08_clockwork_citadel]] → [[boss_s8_chrono_twins_castor_pollux]] · [[item_gear_chrono]] & [[acc_wings_starlight]]
9. [[dungeon_09_overgrown_worldtree]] → [[boss_s9_verdant_behemoth_sylvanus]] · [[item_worldtree_fruit]] (`600 HP`)
10. [[dungeon_10_sunken_abyss_trench]] → [[boss_s10_leviathan_tidemaster]] · [[item_soul_ectoplasm]]
11. [[dungeon_11_solar_lunar_sanctum]] → [[boss_s11_eclipse_archbishop_solaris]] · [[item_shard_solar]]
12. [[dungeon_12_throne_of_eternity]] → [[boss_s12_aetherion_eternal_architect]] · [[acc_wings_architect]] (PHÁ ĐẢO!)

## 2. Cơ Chế Thanh Tiến Độ (`0% → 50% Waypoint → 100% Boss Seal`) & Tháp Vô Tận
- Hạ quái, phá trụ & đào quặng tích lũy thanh đồng điệu `0% → 100%`; đạt `50%` mở điểm dịch chuyển vĩnh viễn + thưởng mốc (`waypoint_reward_id`).
- Đạt `100%` khai mở đấu trường Boss 3D; sau khi phá đảo [[boss_s12_aetherion_eternal_architect]], mở **Tháp Vô Tận 100 Tầng** tại [[npc_chronos_gatekeeper]] chạm trán [[boss_e7_omega_chronos_prime]].

- Liên kết: [[03-Campaign-Master-Scenario]] · [[sys_classes_leveling_and_accessories]] · [[sys_world_events_and_endgame]] · [[00-MOC-Gameplay-Graph]]
