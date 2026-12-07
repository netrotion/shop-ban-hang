---
id: sys_world_events_and_endgame
entity_type: system
name: Hệ Thống 7 Boss Sự Kiện, Chuyển Pha Hard Mode & Hậu Phá Đảo
status: implemented
tags:
- system
- campaign
code_refs:
- scripts/core/class_registry.gd
- scripts/core/campaign_roster.gd
- scripts/main_game.gd
---

# Hệ Thống 7 Boss Sự Kiện, Chuyển Pha Hard Mode & Hậu Phá Đảo (`sys_world_events_and_endgame`)

> Quản lý toàn bộ **7 Boss Sự Kiện (`ClassRegistry.EVENT_BOSSES`)**, nghi thức kích hoạt **Hardmode**, công thức rèn [[sword_zenith_aetherfall]] và **Tháp Vô Tận 100 Tầng**.

## 1. Danh Sách 7 Boss Sự Kiện & Hương Triệu Hồi (`npc_mira_alchemist`)
- **Begin Journey (`T = 2`)**:
  - *#E1* [[boss_e1_sakura_stag_kami]] (`150G`) — Rớt [[bow_sakura_wind]], [[lute_sakura_chime]], [[item_essence_nature]].
  - *#E2* [[boss_e2_bloodmoon_jester]] (`250G`) — Rớt [[chakram_blood_jester]], [[acc_rogue_cloak]], [[item_soul_ectoplasm]].
- **Pre-Hard Mode (`T = 2`)**:
  - *#E3* [[boss_e3_sky_galleon_tempest]] (`400G`) — Rớt [[crossbow_clockwork]], [[acc_ranger_quiver]], [[item_gear_chrono]].
  - *#E4* [[boss_e4_mirage_sand_sphinx]] (`500G`) — Rớt [[acc_alchemist_stone]], [[acc_paladin_aegis]], [[item_shard_solar]].
- **Hard Mode & Hậu Phá Đảo (`T = 3`)**:
  - *#E5* [[boss_e5_seraphina_prism_empress]] (`850G` · **Thử Thách Ban Ngày 1-Hit KO**) — Rớt [[summon_terraprisma]], [[harp_celestial_symphony]], [[acc_bard_metronome]], [[acc_wings_starlight]].
  - *#E6* [[boss_e6_pumpkin_dreadlord_samhain]] (`950G`) — Rớt [[scythe_samhain_harvester]], [[launcher_hellfire_alembic]], [[item_soul_ectoplasm]].
  - *#E7* [[boss_e7_omega_chronos_prime]] (`1500G` · **Superboss Tầng 100**) — Rớt [[scepter_omega_singularity]], [[sword_zenith_aetherfall]], [[acc_chrono_pocketwatch]].

## 2. Chuyển Pha Hard Mode & Hậu Phá Đảo 100%
- Hạ [[boss_s7_magma_bastion_vulcan]] mở khóa **Mode 3 Hardmode** cùng Cổng 8–12 & [[item_worldtree_fruit]].
- Hạ Final Boss [[boss_s12_aetherion_eternal_architect]] để rèn **[[sword_zenith_aetherfall]]** ([[recipe_sword_zenith_aetherfall]]) từ [[sword_explorer]] + [[sword_rune]] + [[sword_bloodmoon]] + [[item_shard_solar]] + [[item_core_crimson]] và chinh phục **Tháp Vô Tận 100 Tầng**!

- Liên kết: [[03-Campaign-Master-Scenario]] · [[sys_dungeon_portals_and_progress]] · [[sys_classes_leveling_and_accessories]] · [[00-MOC-Gameplay-Graph]]
