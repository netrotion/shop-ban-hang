---
id: npc_elder_lumina
entity_type: npc
name: Hiền Giả Lumina — Người Gác Đền Tinh Giới
campaign_mode: mode_1_begin_journey
role: Cốt Truyện Chính, Hướng Dẫn Tiến Trình & Mở Khóa Ô Phụ Kiện
status: implemented
tags:
- npc
action_sheet_grid:
- 12
- 24
quad_size:
- 2.05
- 2.05
sheet: res://assets/npcs/npc_elder_lumina
code_refs:
- scripts/entities/npc_actor.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
---

# Hiền Giả Lumina — Người Gác Đền Tinh Giới (`npc_elder_lumina`)

> **Vai trò**: Cốt Truyện Chính, Hướng Dẫn Tiến Trình & Mở Khóa Ô Phụ Kiện  
> **Giai đoạn xuất hiện**: [[mode_1_begin_journey]]  
> **Điều kiện mở khóa**: Có sẵn ngay từ đầu tại Quảng Trường Thánh Địa (không cần nhà ở để xuất hiện, xây Thư Viện sẽ tăng +10% XP nhận được).

## Thiết Kế Hình Ảnh 2D3D (`24-view`)
- Pháp sư cao tuổi áo choàng xanh lam ánh sao, gậy đồng hồ cát lơ lửng (`24-view` chuẩn đa góc nhìn).

## Tính Năng Tương Tác Chính
- **Chuỗi Nhiệm Vụ Cốt Truyện Chính (Main Story Questline)**: Dẫn dắt xuyên suốt 12 Boss Hành Trình từ [[mode_1_begin_journey]] → [[mode_2_pre_hardmode]] → [[mode_3_hardmode]].
- **Giải Mã Cổ Vật Boss**: Mỗi khi hạ Boss Hành Trình lần đầu, mang Mảnh Ấn về gặp Lumina để nhận **+1 Điểm Kỹ Năng** và mở khóa **Ô Phụ Kiện (Accessory Slot #4, #5, #6)** tại mốc Boss #3, #7, #10.
- **Tra Cứu Công Thức Nhanh**: Cho phép đặt bất kỳ nguyên liệu nào vào ô hỏi để xem toàn bộ công thức liên quan (kết nối trực tiếp với [[companion_gemini]] và Obsidian Knowledge Graph!).

## Phong Cách Hội Thoại & Thân Thiết
- Bình tĩnh, huyền bí, cập nhật lời thoại động theo từng Boss vừa hạ và thời tiết sự kiện.

- Liên kết: [[sys_npc_town_and_quests]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
