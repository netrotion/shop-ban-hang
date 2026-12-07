---
id: boss_s1_prism_slime_emperor
entity_type: boss
name: Hoàng Đế Slime Lăng Kính Gelora
boss_category: story
story_order: 1
campaign_mode: mode_1_begin_journey
dungeon_portal: dungeon_01_emerald_grove
status: implemented
max_hp: 450
terraria_inspiration: Lấy cảm hứng từ King Slime (Terraria) — sáng tạo thành khối địa chất ngọc lục bảo 6 mặt phản xạ ánh
  sáng 3D.
planned_loot:
- 'Mảnh Ấn Khởi Nguyên #1'
- Vương Miện Gelora (Phụ kiện tăng +25% tốc độ hồi phục & thân thiện Slime)
- Giày Bật Nhảy Lăng Kính
- 12–18 Gel Tinh Thể + Quặng Đồng
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 3.2
- 3.2
hit_radius: 1.35
sheet: res://assets/creatures/boss_s1_prism_slime_emperor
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
- vfx_boss_s1_royal_gel_prism
sigil_tex: res://assets/vfx/boss_skills/sigil_s1.png
bgm_track: boss_royal
arena_domain: Lãnh Địa Lăng Kính Ngọc Lục
---

# Hoàng Đế Slime Lăng Kính Gelora (`boss_s1_prism_slime_emperor`)

> **Phân loại**: **Boss Hành Trình Chính #1/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_1_begin_journey]] · **Cổng Hầm Ngục**: [[dungeon_01_emerald_grove]] · **HP dự kiến**: `450 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ King Slime (Terraria) — sáng tạo thành khối địa chất ngọc lục bảo 6 mặt phản xạ ánh sáng 3D.

## 1. Hình Ảnh & Phong Cách 2D3D
- Khối Slime ngọc lục bảo vát cạnh (`96×96` 2D3D) chứa vương miện pha lê lơ lửng bên trong; phát ánh sáng xanh lục phản xuống nền cỏ.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (100% → 50%)**: Nhảy vọt lên không trung (tạo bóng tròn báo điểm rơi trên sàn 3D) rồi dậm mạnh sinh **Sóng Gel Vòng Tròn** phải nhảy qua; triệu hồi [[mob_slime]].
- **Phase 2 (≤ 50%)**: Mỗi mốc `50%` và `25%` HP, Gelora tách ra **2 Phân Thân Lăng Kính Nhỏ** đứng đối diện và bắn tia sáng khúc xạ nối thẳng qua đấu trường — người chơi lướt [[skill_dash]] xuyên khoảng trống để đập vỡ phân thân làm choáng Boss chính!

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Mảnh Ấn Khởi Nguyên #1
- Vương Miện Gelora (Phụ kiện tăng +25% tốc độ hồi phục & thân thiện Slime)
- Giày Bật Nhảy Lăng Kính
- 12–18 Gel Tinh Thể + Quặng Đồng

## 4. Phần Thưởng Tiến Trình
- Mở khóa [[dungeon_02_rusted_quarry]] và hoàn thành Chương 1 của [[npc_elder_lumina]].

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Khối Hoàng Đế Slime Lăng Kính 112×112 cắt facet ngọc lục bảo với lõi vương miện lơ lửng bên trong, vương miện Hoàng Đế vàng 8 đỉnh khảm ngọc, cổ áo hoàng gia vàng-đỏ thẫm, 8 gai tinh thể cyan và đôi mắt pixel hoàng gia có lông mày vương giả.
- **Chiêu thức độc bản 3D**: Nhảy Địa Chấn Gel parabol 7.2m phóng vòng lăng kính 3D đa độ cao; Phân Thân Lăng Kính bắn chùm 3/5 tinh thể khúc xạ + gọi Slime con; Phát Xạ Vương Miện xoay tròn 360° + mưa tinh thể 3D.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s1_royal_gel_prism]] (`Mảnh Lăng Kính Gel Hoàng Gia (S1 Gelora)`) + Ấn trận pháp sàn `sigil_s1.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_royal.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Lãnh Địa Lăng Kính Ngọc Lục` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s1_royal_gel_prism]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 ĐẠI ĐỊA CHẤN HOÀNG THẠCH` · `#2 BONG BÓNG THẠCH NẢY` · `#3 PHÂN BÀO HOÀNG GIA` · `#4 VƯƠNG MIỆN TÁN SẮC`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 SÓNG THẠCH ĐÀN HỒI` · `#6 MƯA GIỌT THẠCH LĂNG KÍNH` · `#7 BẪY KEO NGỌC LỤC` · `#8 KIẾM THÁNH KHÚC XẠ`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 LĂN NGHIỀN HOÀNG ĐẾ` · `#10 THÁP PHÁO VƯƠNG MIỆN` · `#11 THỦY TRIỀU THẠCH CỘNG HƯỞNG` · `#12 ĐẠI HỒNG THỦY LĂNG KÍNH`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s1_s4.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
