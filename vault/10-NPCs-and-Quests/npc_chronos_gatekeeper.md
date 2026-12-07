---
id: npc_chronos_gatekeeper
entity_type: npc
name: Kiến Trúc Sư Không Gian Chronos — Quản Lý Cổng Hầm Ngục & Tháp Vô Tận
campaign_mode: mode_2_pre_hardmode
role: Mở Khóa 12 Cổng Hầm Ngục, Khảm Ngọc Độ Khó Tăng Drop & Chủ Trì Tháp Vô Tận
status: implemented
tags:
- npc
action_sheet_grid:
- 12
- 24
quad_size:
- 2.05
- 2.05
sheet: res://assets/npcs/npc_chronos_gatekeeper
code_refs:
- scripts/entities/npc_actor.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
---

# Kiến Trúc Sư Không Gian Chronos — Quản Lý Cổng Hầm Ngục & Tháp Vô Tận (`npc_chronos_gatekeeper`)

> **Vai trò**: Mở Khóa 12 Cổng Hầm Ngục, Khảm Ngọc Độ Khó Tăng Drop & Chủ Trì Tháp Vô Tận  
> **Giai đoạn xuất hiện**: [[mode_2_pre_hardmode]]  
> **Điều kiện mở khóa**: Thức tỉnh bên cạnh Trụ Tinh Giới ngay sau khi hạ [[boss_s3_warden_graveknight]] (chuyển sang [[mode_2_pre_hardmode]]).

## Thiết Kế Hình Ảnh 2D3D (`24-view`)
- Thực thể mặc áo choàng tinh vân với vòng đồng hồ thiên văn xoay chậm sau lưng (`24-view`).

## Tính Năng Tương Tác Chính
- **Trạm Điều Phối 12 Cổng Hầm Ngục**: Cho phép người chơi dựng, sắp xếp và nâng cấp các **Cổng Hầm Ngục 3D** quanh Quảng Trường Thánh Địa, hoặc dịch chuyển tức thời tới tầng 50% đã mở khóa.
- **Ngọc Biến Đổi Hầm Ngục (Portal Modifiers — Risk vs Reward)**:
  - *Ngọc Hung Hãn*: Quái mạnh hơn +35% nhưng tăng **+50% XP & +40% tốc độ đầy Thanh Đồng Điệu**!
  - *Ngọc Kho Báu*: Tăng gấp đôi tỷ lệ rơi Quặng & Rương Hiếm.
  - *Ngọc Tái Đấu Boss*: Đi thẳng vào Đấu Trường Boss 100% để farm chiến lợi phẩm mà không cần chạy lại tầng 1–2.
- **Tháp Vô Tận 100 Tầng (Post-Game Boss Rush)**: Mở sau khi hạ [[boss_s12_aetherion_eternal_architect]], dẫn tới Superboss ẩn [[boss_e7_omega_chronos_prime]]!

## Phong Cách Hội Thoại & Thân Thiết
- Uy nghiêm, nói chuyện bằng thuật ngữ thời-không và ghi nhận mọi kỷ lục tốc độ hạ Boss của người chơi.

- Liên kết: [[sys_npc_town_and_quests]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
