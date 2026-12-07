---
id: sys_armor_and_equipment
entity_type: system
name: Hệ Thống 12 Bộ Giáp 3 Món, Set Bonus & 16 Phụ Kiện (7-Slot Equipment)
status: implemented
tags:
- system
- system/equipment
code_refs:
- scripts/core/game_data.gd
- scripts/core/class_registry.gd
- scripts/entities/player_2d3d.gd
- scripts/ui/game_hud.gd
- scripts/main_game.gd
---

# Hệ Thống 12 Bộ Giáp 3 Món, Set Bonus & 16 Phụ Kiện (`sys_armor_and_equipment`)

## 1. Cấu trúc 7 Ô Trang Bị (`Player2D3D.equipment`)
- **3 Ô Giáp Chính**: `head`, `body`, `legs` — mặc đủ 3 món cùng `armor_set` kích hoạt **Set Bonus** đặc trưng theo Class.
- **3 Ô Phụ Kiện**: `acc_0`, `acc_1`, `acc_2` — chống trùng mã vật phẩm.
- **1 Ô Ngoại Hình / Bùa Hóa Thân**: `vanity` — gắn [[skin_unicorn]], [[skin_purin]], [[skin_chiikawa]], [[skin_hachiware]], [[skin_usagi]], [[skin_courage_eggplant]], [[skin_tapi_potato]].

## 2. Toàn Bộ 12 Bộ Giáp Hoàn Chỉnh (36 Món)
1. **Bộ Đồng Thám Hiểm (`copper`)**: [[helm_copper]] + [[chest_copper]] + [[greaves_copper]] (+2 DEF & +20% Sức đào Cúp).
2. **Bộ Long Huyết Hộ Vệ (`vanguard`)**: [[helm_vanguard]] + [[armor_vanguard]] + [[greaves_vanguard]] (+15% DMG & Hút máu cận chiến +3 HP, hóa [[hero_vanguard]]).
3. **Bộ Tinh Thể Aether (`aether`)**: [[helm_aether]] + [[chest_aether]] + [[greaves_aether]] (+22% DMG, +12 MP/s, -20% Hao Mana).
4. **Bộ Nhật Quang Chiến Thần (`solar_vanguard` · Melee T4)**: [[helm_solar_vanguard]] + [[chest_solar_vanguard]] + [[greaves_solar_vanguard]].
5. **Bộ Xạ Thủ Tinh Giới (`ranger` · Ranger T3)**: [[helm_ranger]] + [[chest_ranger]] + [[greaves_ranger]].
6. **Bộ Triệu Hồi Linh Thú (`summoner` · Summoner T3)**: [[helm_summoner]] + [[chest_summoner]] + [[greaves_summoner]].
7. **Bộ Ảnh Vũ Sát Thủ (`rogue` · Rogue T3)**: [[helm_rogue]] + [[chest_rogue]] + [[greaves_rogue]].
8. **Bộ Thánh Kỵ Sĩ Quang Khiên (`paladin` · Paladin T3)**: [[helm_paladin]] + [[chest_paladin]] + [[greaves_paladin]].
9. **Bộ Nhạc Sư Linh Âm (`bard` · Bard T3)**: [[helm_bard]] + [[chest_bard]] + [[greaves_bard]].
10. **Bộ Giả Kim Bào Tử (`alchemist` · Alchemist T3)**: [[helm_alchemist]] + [[chest_alchemist]] + [[greaves_alchemist]].
11. **Bộ Tử Thần Hắc Liêm (`reaper` · Reaper T3)**: [[helm_reaper]] + [[chest_reaper]] + [[greaves_reaper]].
12. **Bộ Thời Không Tinh Sư (`chrono` · Chronomancer T4)**: [[helm_chrono]] + [[chest_chrono]] + [[greaves_chrono]].

## 3. Toàn Bộ 16 Phụ Kiện Hành Động Độc Bản
- **Cơ bản & Cơ động (5)**: [[acc_hermes_boots]] · [[acc_cloud_bottle]] · [[acc_dash_shield]] · [[acc_mana_flower]] · [[acc_warrior_emblem]].
- **Ấn 9 Hệ Mới (9)**: [[acc_ranger_quiver]] · [[acc_mage_emblem]] · [[acc_summoner_scroll]] · [[acc_rogue_cloak]] · [[acc_paladin_aegis]] · [[acc_bard_metronome]] · [[acc_alchemist_stone]] · [[acc_reaper_lantern]] · [[acc_chrono_pocketwatch]].
- **Cánh Bay 3D (2)**: [[acc_wings_starlight]] (Tier 1) · [[acc_wings_architect]] (Tier 2).

## Liên kết đồ thị
- Bản đồ tổng: [[00-MOC-Gameplay-Graph]] · [[sys_classes_leveling_and_accessories]] · [[sys_crafting_and_inventory]] · [[sys_combat_and_physics]]
