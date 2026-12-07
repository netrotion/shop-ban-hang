---
id: sys_classes_leveling_and_accessories
entity_type: system
name: Hệ Thống 11 Class Chiến Đấu (Gồm Kỹ Sư Cơ Khí), Cấp Tinh Hồn 1–100 & Lộ Trình Trang Bị
status: implemented
tags:
- system
- campaign
- system/classes
code_refs:
- scripts/core/class_registry.gd
- scripts/core/game_data.gd
- scripts/entities/player_2d3d.gd
- scripts/main_game.gd
---

# Hệ Thống 10 Class Chiến Đấu, Cấp Tinh Hồn 1–100 & Lộ Trình Trang Bị (`sys_classes_leveling_and_accessories`)

> Tự do chuyển đổi linh hoạt giữa **10 Hệ Chiến Đấu (4 Hệ Chính + 6 Hệ Mở Rộng)** dựa theo vũ khí đang cầm hoặc trọn bộ giáp đang mặc (`ClassRegistry.detect_active_class`), kết hợp Cấp Tinh Hồn **Lv 1 → 100**, nâng trần Máu `100 → 400 → 600 HP` và **Tẩy Phụ Trội Pity 9 lần** tại [[npc_torin_blacksmith]]!

## 1. Bảng 10 Hệ Chiến Đấu (`ClassRegistry.CLASS_ORDER`)
| # | ID | Tên Hệ | Phân Loại | Vũ Khí Tiêu Biểu | Ấn Tộc / Giáp |
| --- | --- | --- | --- | --- | --- |
| 1 | `melee` | **Chiến Binh Cận Chiến** | Hệ Chính | [[sword_explorer]] → [[sword_rune]] → [[sword_bloodmoon]] → [[sword_zenith_aetherfall]] | [[acc_warrior_emblem]] · `vanguard`, `solar_vanguard` |
| 2 | `ranger` | **Xạ Thủ Tinh Giới** | Hệ Chính | [[bow_sakura_wind]] → [[crossbow_clockwork]] → [[gun_supernova]] | [[acc_ranger_quiver]] · `ranger` |
| 3 | `mage` | **Pháp Sư Tinh Quang** | Hệ Chính | [[staff_starlight]] → [[tome_verdant_spore]] → [[staff_eclipse_prism]] | [[acc_mage_emblem]] · `aether` |
| 4 | `summoner` | **Triệu Hồi Sư Linh Thú** | Hệ Chính | [[staff_vespera_bee]] → [[whip_soul_vine]] → [[summon_terraprisma]] | [[acc_summoner_scroll]] · `summoner` |
| 5 | `rogue` | **Sát Thủ Ảnh Vũ** | Hệ Mở Rộng | [[dagger_shadow_kunai]] → [[chakram_blood_jester]] | [[acc_rogue_cloak]] · `rogue` |
| 6 | `paladin` | **Thánh Kỵ Sĩ Quang Khiên** | Hệ Mở Rộng | [[hammer_sun_paladin]] → [[lance_aegis_radiant]] | [[acc_paladin_aegis]] · `paladin` |
| 7 | `bard` | **Nhạc Sư Linh Âm** | Hệ Mở Rộng | [[lute_sakura_chime]] → [[harp_celestial_symphony]] | [[acc_bard_metronome]] · `bard` |
| 8 | `alchemist` | **Giả Kim Thuật Sư** | Hệ Mở Rộng | [[flask_volatile_acid]] → [[launcher_hellfire_alembic]] | [[acc_alchemist_stone]] · `alchemist` |
| 9 | `reaper` | **Tử Thần Hắc Liêm** | Hệ Mở Rộng | [[scythe_crypt_warden]] → [[scythe_samhain_harvester]] | [[acc_reaper_lantern]] · `reaper` |
| 10 | `chronomancer` | **Thời Không Tinh Sư** | Hệ Mở Rộng | [[orb_chrono_pendulum]] → [[scepter_omega_singularity]] | [[acc_chrono_pocketwatch]] · `chrono` |
| 11 | `engineer` | **Kỹ Sư Cơ Khí Aether** | Hệ Chuyên Gia | Cờ-lê Ép Xung · Tháp Pháo Tự Động 3D · Drone Quay Hộ Vệ · Pháo Ray Gauss · Súng Điện Từ Tesla | `engineer_brass`, `engineer_steam`, `engineer_tesla`, `engineer_mecha`, `engineer_quantum` |

## 2. Cấp Tinh Hồn (Lv 1 → 100) & Tăng Trần Máu Vĩnh Viễn
- **Cấp Tinh Hồn (`xp_for_level`)**: Cày XP từ quái & 19 Boss trong 12 Cổng Hầm Ngục (`Lv 1 → 100`).
- **Trần Máu Tối Đa (`100 → 400 → 600 HP`)**:
  - Khởi đầu: `100 HP`.
  - [[item_crystal_heart]]: `+20 HP` vĩnh viễn mỗi viên (tối đa 15 viên → `400 HP`).
  - [[item_worldtree_fruit]]: `+10 HP` vĩnh viễn mỗi quả trong Hardmode (tối đa 20 quả → `600 HP`).
- **Thuốc Buff Giả Kim**: [[item_elixir_fury]] & [[item_elixir_ironskin]] (cộng hưởng mạnh với set `alchemist` & [[acc_alchemist_stone]]).
- **Cánh 3D (3D Wings)**: [[acc_wings_starlight]] (Tier 1) → [[acc_wings_architect]] (Tier 2).
- **Tẩy Phụ Trội Pity (`REFORGE_PREFIXES`)**: 10 phẩm chất từ *Thường* tới *Thần Thoại Aetherfall* — lần thứ 9 chắc chắn bảo hiểm tối đa!

- Liên kết: [[03-Campaign-Master-Scenario]] · [[sys_armor_and_equipment]] · [[sys_combat_and_physics]] · [[npc_torin_blacksmith]] · [[00-MOC-Gameplay-Graph]]
