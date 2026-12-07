---
id: npc_bobo_merchant
entity_type: npc
name: Thương Nhân Chuột Túi Bobo — Tạp Hóa & Kho Báu
campaign_mode: mode_1_begin_journey
role: Mua Bán Vật Phẩm, Nhu Yếu Phẩm, Rương Chứa Đồ & Thu Mua Chiến Lợi Phẩm
status: implemented
tags:
- npc
action_sheet_grid:
- 12
- 24
quad_size:
- 2.05
- 2.05
sheet: res://assets/npcs/npc_bobo_merchant
code_refs:
- scripts/entities/npc_actor.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
---

# Thương Nhân Chuột Túi Bobo — Tạp Hóa & Kho Báu (`npc_bobo_merchant`)

> **Vai trò**: Mua Bán Vật Phẩm, Nhu Yếu Phẩm, Rương Chứa Đồ & Thu Mua Chiến Lợi Phẩm  
> **Giai đoạn xuất hiện**: [[mode_1_begin_journey]]  
> **Điều kiện mở khóa**: Xuất hiện khi người chơi có ít nhất `500 Vàng` và dựng 1 căn nhà cơ bản tại Thánh Địa.

## Thiết Kế Hình Ảnh 2D3D (`24-view`)
- Chuột túi mũm mĩm đeo ba lô đầy đèn lồng & túi tiền đồng leng keng, phong cách dễ thương đồng bộ với [[hero_purin]] và [[hero_chiikawa]] (`24-view`).

## Tính Năng Tương Tác Chính
- **Kho Hàng Mở Rộng Theo 3 Giai Đoạn**:
  - *Begin Journey*: [[item_torch]], [[item_potion_heal]], Bom Phá Đá, Đèn Lồng Thắt Lưng, Ống Heo Chứa Đồ (kho di động).
  - *Pre-Hard Mode*: Bình Máu Lớn, Đá Dịch Chuyển Về Thánh Địa (Recall Stone), Mũ Đèn Mỏ, Dây Cáp Móc Câu.
  - *Hard Mode*: Bình Máu Tinh Quang, Đá Khảm Lò Rèn, Nguyên Liệu Chế Cánh 3D & Hộp Khung Trưng Bày Cúp Boss.
- **Thu Mua Tự Động ("Bán Nhanh Rác")**: Một nút bấm bán toàn bộ đồ trùng thừa sau mỗi chuyến đi hầm ngục.

## Phong Cách Hội Thoại & Thân Thiết
- Vui tính, hóm hỉnh, giảm giá 15% khi đạt Độ Thân Thiết tối đa hoặc xây tiệm gần [[npc_torin_blacksmith]].

- Liên kết: [[sys_npc_town_and_quests]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
