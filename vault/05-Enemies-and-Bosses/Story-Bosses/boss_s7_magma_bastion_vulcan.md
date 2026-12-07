---
id: boss_s7_magma_bastion_vulcan
entity_type: boss
name: Thành Trì Dung Nham Sống Vulcanus
boss_category: story
story_order: 7
campaign_mode: mode_2_pre_hardmode
dungeon_portal: dungeon_07_molten_underforge
status: implemented
max_hp: 3600
terraria_inspiration: Lấy cảm hứng từ vai trò chốt chặn mở Hard Mode của Wall of Flesh (Terraria) — sáng tạo thành Pháo Đài
  Dung Nham Sống tiến ép trên Cầu Địa Tâm 3D.
planned_loot:
- Búa Phá Phong Ấn Vulcanus (Phá Mạch Quặng Thần Thoại Hard Mode!)
- Huy Hiệu 4 Nhánh Nghề (Tăng +15% DMG cho Cận Chiến / Xạ Thủ / Pháp Sư / Triệu Hồi)
- Lõi Địa Tâm Rực Cháy
- Rương Báu Khai Mở Hard Mode
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 4.4
- 4.4
hit_radius: 1.9
sheet: res://assets/creatures/boss_s7_magma_bastion_vulcan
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
- vfx_boss_s7_vulcan_magma_meteor
sigil_tex: res://assets/vfx/boss_skills/sigil_s7.png
bgm_track: boss
arena_domain: Lò Luyện Địa Tâm Dung Nham
---

# Thành Trì Dung Nham Sống Vulcanus (`boss_s7_magma_bastion_vulcan`)

> **Phân loại**: **Boss Hành Trình Chính #7/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_2_pre_hardmode]] · **Cổng Hầm Ngục**: [[dungeon_07_molten_underforge]] · **HP dự kiến**: `3600 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ vai trò chốt chặn mở Hard Mode của Wall of Flesh (Terraria) — sáng tạo thành Pháo Đài Dung Nham Sống tiến ép trên Cầu Địa Tâm 3D.

## 1. Hình Ảnh & Phong Cách 2D3D
- Cự tượng pháo đài khổng lồ (`144×144` 2D3D) rộng chắn ngang cầu đá, gồm **2 Tay Búa Đập Sàn + Lò Tim Hỏa Ngục** rực sáng ở chính giữa.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (100% → 50%)**: Tiến chậm dọc hành lang Cầu Địa Tâm buộc người chơi vừa lùi vừa đánh; 2 Tay Búa luân phiên đập vỡ ô cầu tạo vùng nham thạch nóng (phải nhảy/lướt qua), mắt pháo đài bắn tia nhiệt đuổi chậm.
- **Phase 2 (≤ 50% — Mở Lò Tim Hỏa Ngục)**: Khi 2 Tay Búa bị phá hủy, cửa lò ở ngực mở toang lộ Trái Tim Địa Tâm! Vulcanus tăng tốc tiến ép, phun mưa cầu lửa 3D và hút luồng khí nóng đòi hỏi xả toàn lực [[sword_bloodmoon]] / [[staff_starlight]] để kết liễu trước khi hết cầu!

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Búa Phá Phong Ấn Vulcanus (Phá Mạch Quặng Thần Thoại Hard Mode!)
- Huy Hiệu 4 Nhánh Nghề (Tăng +15% DMG cho Cận Chiến / Xạ Thủ / Pháp Sư / Triệu Hồi)
- Lõi Địa Tâm Rực Cháy
- Rương Báu Khai Mở Hard Mode

## 4. Phần Thưởng Tiến Trình
- **PHÁ VỠ PHONG ẤN THẾ GIỚI!** Chính thức kích hoạt **[[mode_3_hardmode]]**, mở khóa [[dungeon_08_clockwork_citadel]], nhận **Ô Phụ Kiện #5** từ [[npc_elder_lumina]] và giải phóng Quặng Thần Thoại!

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Thành Trì Dung Nham Sống 128×128 điêu khắc đá núi lửa hắc diện & đinh tán đồng (loại bỏ khối hộp thô), đầu Ác Quỷ Lò Rèn có sừng mắt dung nham & răng nanh sắt, cửa sắt lồng ngực mở rộng để lộ lò tim hỏa ngục, 2 tháp pháo đài vai rực lửa, chân trụ nứt dung nham và cặp Búa Chiến Địa Tâm khắc cổ ngữ.
- **Chiêu thức độc bản 3D**: Song Búa Địa Tâm nhảy giáng mở chữ thập 4 đường nứt trụ dung nham; Mở Lò Tim Hỏa Ngục bắn loạt thiên thạch dung nham dạng shotgun nặng; Mưa Cầu Lửa Dung Nham bắn pháo cầu vồng 3D rơi từ độ cao 7.5m xuống lưới lò rèn.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s7_vulcan_magma_meteor]] (`Thiên Thạch Búa Lửa Địa Tâm (S7 Vulcanus)`) + Ấn trận pháp sàn `sigil_s7.png`.
- **Nhạc nền đặc trưng**: `bgm_boss.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Lò Luyện Địa Tâm Dung Nham` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s7_vulcan_magma_meteor]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 SONG CHÙY ĐẬP ĐE` · `#2 NÚI LỬA ĐÔI PHUN TRÀO` · `#3 LÒ LUYỆN PHUN LỬA` · `#4 TẢNG ĐÁ NÓNG CHẢY NỨT VỠ`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 XÍCH SẮT KÉO ĐẬP` · `#6 ĐẬP NỨT MẠCH DUNG NHAM` · `#7 CÚ NHẢY THIÊN THẠCH BAZAN` · `#8 TƯỜNG LÒ RÈN SẮT NUNG`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 BÁNH XE BÚA NGHIỀN` · `#10 MƯA XỈ VÀNG NÓNG CHẢY` · `#11 ÁP SUẤT ĐỊA NHIỆT` · `#12 ĐẠI PHUN TRÀO HỎA DIỆM SƠN`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s5_s9.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
