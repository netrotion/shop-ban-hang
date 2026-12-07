---
id: npc_lyra_huntress
entity_type: npc
name: Hội Trưởng Thợ Săn Lyra — Nhiệm Vụ Săn Quái & Bestiary
campaign_mode: mode_1_begin_journey
role: Nhiệm Vụ Săn Tinh Anh Hàng Ngày, Sổ Tay Quái Vật (Bestiary) & Đổi Skin/Thú Cưỡi
status: implemented
tags:
- npc
action_sheet_grid:
- 12
- 24
quad_size:
- 2.05
- 2.05
sheet: res://assets/npcs/npc_lyra_huntress
code_refs:
- scripts/entities/npc_actor.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
---

# Hội Trưởng Thợ Săn Lyra — Nhiệm Vụ Săn Quái & Bestiary (`npc_lyra_huntress`)

> **Vai trò**: Nhiệm Vụ Săn Tinh Anh Hàng Ngày, Sổ Tay Quái Vật (Bestiary) & Đổi Skin/Thú Cưỡi  
> **Giai đoạn xuất hiện**: [[mode_1_begin_journey]]  
> **Điều kiện mở khóa**: Xuất hiện sau khi người chơi hạ 20 quái bất kỳ hoặc vượt mốc 50% [[dungeon_01_emerald_grove]].

## Thiết Kế Hình Ảnh 2D3D (`24-view`)
- Nữ cung thủ áo choàng xanh rêu, mắt diều hâu và ống tên tinh thể phát sáng (`24-view`).

## Tính Năng Tương Tác Chính
- **Bảng Nhiệm Vụ Săn Quái & Thử Thách Kỹ Năng (Bounty Board)**:
  - Nhiệm vụ farm XP nhanh: *"Hạ 25 [[mob_slime]]"*, *"Phá 5 mỏ [[node_ore_iron]]"*, *"Hạ [[boss_s1_prism_slime_emperor]] trong dưới 90 giây"*.
  - Phần thưởng: **Huy Chương Thợ Săn**, túi XP lớn, Chìa Khóa Rương Vàng Hầm Ngục.
- **Sổ Tay Bestiary**: Mở khóa tỷ lệ rớt đồ chính xác, điểm yếu nguyên tố của từng quái & Boss khi người chơi hạ đủ số lượng; đạt mốc `25% / 50% / 75% / 100%` Bestiary nhận buff vĩnh viễn `+3% ~ +12%` sát thương toàn diện!
- **Cửa Hàng Ngoại Hình & Thú Cưỡi**: Đổi Huy Chương lấy bùa hóa thân ([[skin_chiikawa]], [[skin_hachiware]], [[skin_usagi]], [[skin_purin]], [[skin_unicorn]]), thú cưng đi theo nhặt đồ và danh hiệu.

## Phong Cách Hội Thoại & Thân Thiết
- Sắc sảo, thực tế, luôn nhắc người chơi nâng cấp bình thuốc và né sóng xung kích trước khi vào Boss.

- Liên kết: [[sys_npc_town_and_quests]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
