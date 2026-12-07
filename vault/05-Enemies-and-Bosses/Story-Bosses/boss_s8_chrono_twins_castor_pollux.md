---
id: boss_s8_chrono_twins_castor_pollux
entity_type: boss
name: Song Tử Cơ Giới Thời Không Castor & Pollux
boss_category: story
story_order: 8
campaign_mode: mode_3_hardmode
dungeon_portal: dungeon_08_clockwork_citadel
status: implemented
max_hp: 5800
terraria_inspiration: Lấy cảm hứng từ The Twins / Bộ 3 Cơ Giới (Terraria) — sáng tạo thành cặp Thiên Thần Dây Cót Băng (Làm
  Chậm Thời Gian) & Lửa (Kiếm Nhiệt Siêu Tốc).
planned_loot:
- Linh Hồn Thời Gian (Chế Cuốc/Giáp Mythril & Nâng Cấp Cánh 3D)
- Song Kiếm Nhị Nguyên (Kiếm thành phần cho Thiên Kiếm Aetherfall!)
- Đồng Hồ Dừng Nhịp (Phụ kiện làm chậm đạn địch khi sắp trúng đòn)
- Phôi Vũ Khí Cơ Giới Tier 5
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 3.9
- 3.9
hit_radius: 1.65
sheet: res://assets/creatures/boss_s8_chrono_twins_castor_pollux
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
- vfx_boss_s8_chrono_gear_lance
sigil_tex: res://assets/vfx/boss_skills/sigil_s8.png
bgm_track: boss_clockwork
arena_domain: Đấu Trường Dây Cót Lưỡng Cực
---

# Song Tử Cơ Giới Thời Không Castor & Pollux (`boss_s8_chrono_twins_castor_pollux`)

> **Phân loại**: **Boss Hành Trình Chính #8/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_3_hardmode]] · **Cổng Hầm Ngục**: [[dungeon_08_clockwork_citadel]] · **HP dự kiến**: `5800 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ The Twins / Bộ 3 Cơ Giới (Terraria) — sáng tạo thành cặp Thiên Thần Dây Cót Băng (Làm Chậm Thời Gian) & Lửa (Kiếm Nhiệt Siêu Tốc).

## 1. Hình Ảnh & Phong Cách 2D3D
- 2 thực thể 2D3D bay song hành (`96×96` mỗi con): **Castor** giáp bạc-lam cầm Đồng Hồ Băng, **Pollux** giáp vàng-đỏ cầm Song Kiếm Mặt Trời.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (Cả 2 còn sống)**: Castor thả vùng cầu băng làm chậm tốc độ di chuyển trong bán kính 4m để tạo bẫy cho Pollux lao chém hình chữ X tốc độ cao; người chơi phải dùng **Cánh Ánh Sao (3D Wings)** bay vượt vùng băng.
- **Phase 2 (Hợp Nhất Dây Cót — khi 1 con bị hạ)**: Con còn sống hấp thụ lõi của đồng đội, tua ngược 2 giây vị trí cũ để né đòn và tung chuỗi đạn đồng hồ 12 hướng kết hợp lao húc rực lửa!

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Linh Hồn Thời Gian (Chế Cuốc/Giáp Mythril & Nâng Cấp Cánh 3D)
- Song Kiếm Nhị Nguyên (Kiếm thành phần cho Thiên Kiếm Aetherfall!)
- Đồng Hồ Dừng Nhịp (Phụ kiện làm chậm đạn địch khi sắp trúng đòn)
- Phôi Vũ Khí Cơ Giới Tier 5

## 4. Phần Thưởng Tiến Trình
- Làm thức tỉnh Rễ Cây Thế Giới và mở khóa [[dungeon_09_overgrown_worldtree]]!

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Song Tử Thời Không 128×128 hai Kỵ Sĩ Thiên Thần Cơ Giới cân đối nối nhau bởi cầu thiên văn đồng vàng: Castor (giáp bạc-lam, cánh cơ giới băng, Khiên Mặt Đồng Hồ La Mã & Thương Băng) và Pollux (giáp đỏ-đồng, cánh mặt trời, Song Kiếm Nhiệt Nhật), mỗi người mang hào quang bánh răng quay ngược chiều.
- **Chiêu thức độc bản 3D**: Song Kiếm Mặt Trời Chữ X lướt cắt chéo phóng hai quạt bánh răng thương Băng-Lửa từ hai cánh trái/phải; Tua Ngược Dây Cót 12 Hướng xả 12 mũi thương kim đồng hồ tuần tự 30°; Đồng Hồ Băng Hãm Tốc dựng mặt đồng hồ 12 giờ trên sàn + loạt đạn 3D hai tầng.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s8_chrono_gear_lance]] (`Bánh Răng Thương Thời Không (S8 Castor & Pollux)`) + Ấn trận pháp sàn `sigil_s8.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_clockwork.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Đấu Trường Dây Cót Lưỡng Cực` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s8_chrono_gear_lance]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 GIAO ĐIỂM SONG THƯƠNG` · `#2 BÁNH RĂNG ĐỊNH GIỜ` · `#3 KIM GIỜ VÀ KIM PHÚT` · `#4 HOÁN VỊ CỰC TÍNH`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 VÒNG XOÁY BĂNG HỎA SONG HÀNH` · `#6 MƯỜI HAI ĐIỂM GIỜ ĐỒNG HỒ` · `#7 KHIÊN MẶT TRỜI PHẢN QUANG` · `#8 LÔNG VŨ THỜI KHÔNG TRÚ VŨ`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 CON LẮC ĐỊNH MỆNH` · `#10 TUA NGƯỢC TÀN ẢNH` · `#11 TRƯỜNG TRỌNG LỰC ĐỒNG HỒ CÁT` · `#12 BẢN GIAO HƯỞNG TẬN THẾ THỜI KHÔNG`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s5_s9.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
