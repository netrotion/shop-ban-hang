---
id: boss_s9_verdant_behemoth_sylvanus
entity_type: boss
name: Cự Thú Rễ Thần Mộc Sylvanus
boss_category: story
story_order: 9
campaign_mode: mode_3_hardmode
dungeon_portal: dungeon_09_overgrown_worldtree
status: implemented
max_hp: 8200
terraria_inspiration: Lấy cảm hứng từ Plantera (Terraria) — sáng tạo thành Trái Tim Cổ Thụ Khổng Lồ bám dây leo vào 4 cột
  đá 3D trong rừng phát sáng.
planned_loot:
- Chìa Khóa Đại Dương Đen (Mở khóa Cổng 10!)
- Trường Thương Thần Mộc (Vũ khí Cận Chiến phóng lá tinh thể)
- Sách Phép Rừng Già (Pháp Sư triệu hồi cột gai 3D)
- Hạt Giống Thú Cưỡi Cổ Thụ
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 4.3
- 4.3
hit_radius: 1.8
sheet: res://assets/creatures/boss_s9_verdant_behemoth_sylvanus
code_refs:
- tools/lib_boss_sculptor.py
- scripts/combat/projectile_3d.gd
- scripts/entities/boss_skills/boss_skills_s5_s9.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
- tools/bake_boss_skill_vfx.py
- scripts/world/sky_and_backdrop.gd
- scripts/core/audio_manager.gd
uses_vfx:
- vfx_boss_s9_sylvanus_thorn_lotus
sigil_tex: res://assets/vfx/boss_skills/sigil_s9.png
bgm_track: boss_wild_hive
arena_domain: Đại Ngàn Thần Mộc Phát Quang
---

# Cự Thú Rễ Thần Mộc Sylvanus (`boss_s9_verdant_behemoth_sylvanus`)

> **Phân loại**: **Boss Hành Trình Chính #9/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_3_hardmode]] · **Cổng Hầm Ngục**: [[dungeon_09_overgrown_worldtree]] · **HP dự kiến**: `8200 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ Plantera (Terraria) — sáng tạo thành Trái Tim Cổ Thụ Khổng Lồ bám dây leo vào 4 cột đá 3D trong rừng phát sáng.

## 1. Hình Ảnh & Phong Cách 2D3D
- Bông hoa tinh thể cổ thụ khổng lồ (`128×128` 2D3D) có 4 xúc tu rễ cây neo vào 4 góc đấu trường, cánh hoa phát sáng xanh lục-hồng.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (100% → 50%)**: Neo thân vào 4 cột đá, vung roi gai quét mặt sàn 3D và bắn hạt giống nảy 3 nhịp tạo đám mây bào tử độc; phá 1 dây leo giúp giảm tốc độ hồi máu của Boss.
- **Phase 2 (≤ 50% — Cuồng Nộ Bứt Rễ)**: Cánh hoa bung nở để lộ hàm răng gỗ tinh thể khổng lồ, bứt đứt toàn bộ dây leo để lao đuổi trực diện tốc độ cao kèm 6 chồi hoa nhỏ xoay quanh cắn phá!

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Chìa Khóa Đại Dương Đen (Mở khóa Cổng 10!)
- Trường Thương Thần Mộc (Vũ khí Cận Chiến phóng lá tinh thể)
- Sách Phép Rừng Già (Pháp Sư triệu hồi cột gai 3D)
- Hạt Giống Thú Cưỡi Cổ Thụ

## 4. Phần Thưởng Tiến Trình
- Mở khóa [[dungeon_10_sunken_abyss_trench]] và mở Ngọc Độ Khó Ác Mộng tại [[npc_chronos_gatekeeper]].

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Cự Thú Rễ Thần Mộc 128×128 thân gỗ thiết mộc xoắn phủ rêu có khuôn mặt thần rừng cổ đại chạm khắc & đôi mắt ngọc lục bảo phát quang, hàm hoa hồng phát sáng trên đỉnh, 4 chân rễ có móng, tán vai phủ 8 cánh Sen Pha Lê hồng-tím nhiều tầng sắc độ và 2 roi dây gai.
- **Chiêu thức độc bản 3D**: Roi Gai Rễ Cổ Thụ quất đường cảnh báo kèm 3 luồng sen gai tốc độ cao; Đám Mây Bào Tử Nảy bung hoa sen 6 cánh tỏa đa tốc độ; Cuồng Nộ Bứt Rễ khóa vòng trụ rễ vây quanh đấu trường.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s9_sylvanus_thorn_lotus]] (`Đóa Sen Gai Bào Tử Thần Mộc (S9 Sylvanus)`) + Ấn trận pháp sàn `sigil_s9.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_wild_hive.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Đại Ngàn Thần Mộc Phát Quang` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s9_sylvanus_thorn_lotus]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 RỄ NGẦM TRÓI BUỘC` · `#2 SONG ROI GAI QUẤT NGANG` · `#3 ĐÓA SEN PHA LÊ NỞ RỘ` · `#4 BÀO TỬ ĐỘC LƠ LỬNG`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 TIẾNG GẦM THẦN MỘC` · `#6 HÀNG RÀO GAI CỔ THỤ` · `#7 HẠT GIỐNG NẢY MẦM` · `#8 DÂY LEO KÉO MỒI`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 MƯA PHẤN HOA SEN HỒNG` · `#10 QUANG HỢP ĐẠI NGÀN` · `#11 BƯỚC DẬM RỪNG GIÀ` · `#12 VẠN HOA KHAI NỞ THẾ GIỚI THỤ`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s5_s9.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
