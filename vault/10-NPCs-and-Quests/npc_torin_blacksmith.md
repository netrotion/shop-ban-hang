---
id: npc_torin_blacksmith
entity_type: npc
name: Thợ Rèn Lùn Torin — Bậc Thầy Cường Hóa & Tẩy Phụ Trội
campaign_mode: mode_1_begin_journey
role: Tẩy Phụ Trội Vũ Khí (Reforge Pity), Cường Hóa Trang Bị & Khảm Ngọc Rune
status: implemented
tags:
- npc
rescued_in: dungeon_02_rusted_quarry
action_sheet_grid:
- 12
- 24
quad_size:
- 2.05
- 2.05
sheet: res://assets/npcs/npc_torin_blacksmith
code_refs:
- scripts/entities/npc_actor.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
---

# Thợ Rèn Lùn Torin — Bậc Thầy Cường Hóa & Tẩy Phụ Trội (`npc_torin_blacksmith`)

> **Vai trò**: Tẩy Phụ Trội Vũ Khí (Reforge Pity), Cường Hóa Trang Bị & Khảm Ngọc Rune  
> **Giai đoạn xuất hiện**: [[mode_1_begin_journey]]  
> **Điều kiện mở khóa**: Giải cứu khỏi lồng đá ở mốc **50% tiến độ** trong [[dungeon_02_rusted_quarry]], sau đó dựng Lò Rèn gần nhà để định cư.

## Thiết Kế Hình Ảnh 2D3D (`24-view`)
- Chiến binh người lùn râu bện vòng đồng, tạp dề da chống cháy và búa rèn phát sáng than hồng (`24-view`).

## Tính Năng Tương Tác Chính
- **Tẩy Phụ Trội Vũ Khí & Phụ Kiện (Reforge — Lấy cảm hứng từ Goblin Tinkerer nhưng có Pity!)**:
  - Cuộn dòng thuộc tính: *Huyền Thoại (+15% DMG, +10% Speed, +5% Crit)*, *Thần Tốc*, *Kiên Cố (+4 DEF)*, *Hút Hồn*.
  - **Cơ chế Bảo Hiểm Pity**: Sau tối đa `8 lần` tẩy không ra phẩm chất Vàng/Huyền Thoại, lần thứ `9` chắc chắn cho chọn 1 trong 3 dòng đỉnh cao (loại bỏ cảm giác cháy túi ức chế!).
- **Cường Hóa (+1 → +10) & Khảm Ngọc Rune**: Gắn Ngọc Nguyên Tố farm từ Hầm Ngục vào [[sword_explorer]], [[sword_rune]], [[sword_bloodmoon]], [[staff_starlight]] và các vũ khí Hard Mode.
- **Bán Bản Vẽ Trạm Nâng Cao**: Đe Sắt, Lò Nung Thần Thoại (`mode_3_hardmode`), Bàn Hợp Nhất Phụ Kiện.

## Phong Cách Hội Thoại & Thân Thiết
- Cộc cằn nhưng nhiệt huyết, cực kỳ phấn khích khi người chơi mang [[item_core_crimson]] hoặc quặng Hard Mode về khoe.

- Liên kết: [[sys_npc_town_and_quests]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
