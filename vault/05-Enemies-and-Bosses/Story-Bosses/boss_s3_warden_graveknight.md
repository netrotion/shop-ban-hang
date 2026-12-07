---
id: boss_s3_warden_graveknight
entity_type: boss
name: Hộ Mộ Cổ Kỵ Sĩ Ossian
boss_category: story
story_order: 3
campaign_mode: mode_1_begin_journey
dungeon_portal: dungeon_03_whispering_catacombs
status: implemented
max_hp: 1150
terraria_inspiration: Lấy cảm hứng từ Skeletron giữ cửa hầm ngục (Terraria) — sáng tạo thành Đại Kỵ Sĩ Giáp Đá Rêu Phong cầm
  Khiên Chuông Đồng & Lưỡi Hái Xích.
planned_loot:
- 'Mảnh Ấn Khởi Nguyên #3'
- Chuông Hồn Cổ (Vũ khí Pháp Sư/Triệu Hồi bắn sóng âm xuyên giáp)
- Lưỡi Hái Xích Ossian (Vũ khí Cận Chiến tầm xa)
- Hồn Cốt Hắc Ám + Chìa Khóa Mộ Cổ
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 3.7
- 3.7
hit_radius: 1.5
sheet: res://assets/creatures/boss_s3_warden_graveknight
code_refs:
- tools/lib_boss_sculptor.py
- scripts/combat/projectile_3d.gd
- scripts/entities/boss_skills/boss_skills_s1_s4.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
- tools/bake_boss_skill_vfx.py
- scripts/world/sky_and_backdrop.gd
- scripts/core/audio_manager.gd
uses_vfx:
- vfx_boss_s3_crypt_soul_scythe
sigil_tex: res://assets/vfx/boss_skills/sigil_s3.png
bgm_track: boss_crypt
arena_domain: Sương Mù Cổ Mộ Linh Hồn
---

# Hộ Mộ Cổ Kỵ Sĩ Ossian (`boss_s3_warden_graveknight`)

> **Phân loại**: **Boss Hành Trình Chính #3/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_1_begin_journey]] · **Cổng Hầm Ngục**: [[dungeon_03_whispering_catacombs]] · **HP dự kiến**: `1150 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ Skeletron giữ cửa hầm ngục (Terraria) — sáng tạo thành Đại Kỵ Sĩ Giáp Đá Rêu Phong cầm Khiên Chuông Đồng & Lưỡi Hái Xích.

## 1. Hình Ảnh & Phong Cách 2D3D
- Hiệp sĩ khổng lồ (`112×112` 2D3D) khoác giáp đá cổ nứt ánh lam, tay trái giữ Đại Khiên Chuông Đồng, tay phải vung Lưỡi Hái Xích.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (100% → 50%)**: Luân phiên 2 thế: *Thế Khiên Chuông* (chặn 70% sát thương phía trước — người chơi phải lướt [[skill_dash]] ra sau lưng đánh vỡ khóa giáp!) và *Quét Lưỡi Hái Xích* tầm trung.
- **Phase 2 (≤ 50% — Tiếng Chuông Triệu Hồn)**: Ossian ném Khiên Chuông cắm xuống giữa sân tạo sóng âm đẩy lùi 3 nhịp, hóa cuồng xoay lưỡi hái thành cơn lốc 3D truy đuổi và triệu hồi hàng cột xương trồi lên theo đường thẳng.

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Mảnh Ấn Khởi Nguyên #3
- Chuông Hồn Cổ (Vũ khí Pháp Sư/Triệu Hồi bắn sóng âm xuyên giáp)
- Lưỡi Hái Xích Ossian (Vũ khí Cận Chiến tầm xa)
- Hồn Cốt Hắc Ám + Chìa Khóa Mộ Cổ

## 4. Phần Thưởng Tiến Trình
- **Hoàn tất [[mode_1_begin_journey]]!** Đánh thức [[npc_chronos_gatekeeper]], nhận **Ô Phụ Kiện #4** từ [[npc_elder_lumina]] và mở cửa sang [[mode_2_pre_hardmode]]!

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Cổ Kỵ Sĩ Hộ Mộ 128×128 giáp đá rêu & đồng cổ nhiều lớp, lồng ngực xương sườn lộ lồng hồn xanh cyan, mũ giáp sọ có sừng mắt phát quang, áo choàng cổ mộ rách, Khiên Chuông Đồng Thánh Đường chạm khắc thánh giá và Lưỡi Hái Xích Hồn cong khổng lồ.
- **Chiêu thức độc bản 3D**: Thế Khiên Chuông Đồng húc phá trận kèm sóng âm & quạt lưỡi hái; Lốc Xoáy Lưỡi Hái Xích xoay 360° ném lưỡi hái bay vòng cung; Tiếng Chuông Triệu Hồn dựng chữ thập cột mộ & gọi vong linh.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s3_crypt_soul_scythe]] (`Lưỡi Hái Xích Hồn Chuông (S3 Ossian)`) + Ấn trận pháp sàn `sigil_s3.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_crypt.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Sương Mù Cổ Mộ Linh Hồn` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s3_crypt_soul_scythe]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 LƯỠI HÁI HỒI TOÀN` · `#2 ĐẠI KHIÊN XUNG PHONG` · `#3 VÒNG QUÉT XÍCH TỬ THẦN` · `#4 ĐÈN LỒNG TRIỆU HỒN`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 MỘ BIA TRỒI ĐẤT` · `#6 TIẾNG CHUÔNG NHÀ THỜ CỔ` · `#7 BƯỚC NHẢY ĐOẠT MỆNH` · `#8 LỒNG XƯƠNG GIAM CẦM`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 SONG TRẢM ÂM DƯƠNG` · `#10 SƯƠNG MÙ NGHĨA ĐỊA` · `#11 XÍCH HỒN KÉO NGƯỢC` · `#12 BẢN ÁN ĐẠI THÁNH ĐƯỜNG`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s1_s4.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
