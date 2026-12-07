---
id: npc_mira_alchemist
entity_type: npc
name: Phù Thủy Dược Thảo Mira — Giả Kim & Triệu Hồi Sự Kiện
campaign_mode: mode_2_pre_hardmode
role: Điều Chế Thuốc Buff Chiến Đấu, Vườn Thảo Dược & Hương Triệu Hồi Boss Sự Kiện
status: implemented
tags:
- npc
rescued_in: dungeon_04_spore_hive_caverns
action_sheet_grid:
- 12
- 24
quad_size:
- 2.05
- 2.05
sheet: res://assets/npcs/npc_mira_alchemist
code_refs:
- scripts/entities/npc_actor.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
---

# Phù Thủy Dược Thảo Mira — Giả Kim & Triệu Hồi Sự Kiện (`npc_mira_alchemist`)

> **Vai trò**: Điều Chế Thuốc Buff Chiến Đấu, Vườn Thảo Dược & Hương Triệu Hồi Boss Sự Kiện  
> **Giai đoạn xuất hiện**: [[mode_2_pre_hardmode]]  
> **Điều kiện mở khóa**: Giải cứu khỏi kén bào tử ở mốc **50% tiến độ** trong [[dungeon_04_spore_hive_caverns]].

## Thiết Kế Hình Ảnh 2D3D (`24-view`)
- Phù thủy đội mũ nấm phát quang xanh ngọc, mang bình thủy tinh phát sáng bên hông (`24-view`).

## Tính Năng Tương Tác Chính
- **Xưởng Giả Kim Buff Boss**:
  - Chế hàng loạt thuốc buff kéo dài 5–8 phút: *Thuốc Da Sắt (+8 DEF)*, *Thuốc Tốc Hành (+20% Speed)*, *Thuốc Mắt Mỏ (phát sáng quặng xuyên đá)*, *Thuốc Hồi Sinh Linh Hồn*, *Thuốc Chí Mạng Tinh Quang*.
- **Hương Triệu Hồi Sự Kiện Chủ Động (Event Incense)**:
  - Không bắt người chơi chờ RNG mỏi mòn! Mira chế các loại Hương để kích hoạt ngay các sự kiện & **7 Boss Sự Kiện**:
    - *Hương Hoa Anh Đào* → [[boss_e1_sakura_stag_kami]]
    - *Nến Huyết Nguyệt* → [[boss_e2_bloodmoon_jester]]
    - *Cờ Hiệu Bão Tố* → [[boss_e3_sky_galleon_tempest]]
    - *Đồng Hồ Cát Cổ* → [[boss_e4_mirage_sand_sphinx]]
    - *Lồng Đèn Đom Đóm Khúc Xạ* → [[boss_e5_seraphina_prism_empress]]
    - *Bí Ngô Hắc Hỏa* → [[boss_e6_pumpkin_dreadlord_samhain]]

## Phong Cách Hội Thoại & Thân Thiết
- Mơ màng, mê nghiên cứu thảo dược và hay bình luận thú vị về ánh sáng bầu trời mỗi khi sự kiện nổ ra.

- Liên kết: [[sys_npc_town_and_quests]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
