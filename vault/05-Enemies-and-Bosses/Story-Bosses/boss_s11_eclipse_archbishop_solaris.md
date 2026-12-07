---
id: boss_s11_eclipse_archbishop_solaris
entity_type: boss
name: Đại Tư Tế Nhật Thực Solaris
boss_category: story
story_order: 11
campaign_mode: mode_3_hardmode
dungeon_portal: dungeon_11_solar_lunar_sanctum
status: implemented
max_hp: 14800
terraria_inspiration: Lấy cảm hứng từ Lunatic Cultist (Terraria) — sáng tạo thành Pháp Sư Nhật Thực thử thách khả năng quan
  sát ánh sáng & bóng đổ 3D!
planned_loot:
- 'Ấn Tinh Không Vô Cực (Chìa khóa mở Cổng Cuối #12!)'
- Bàn Rèn Tinh Hà Cổ (Chế toàn bộ Bộ Giáp & Vũ Khí Tier 7 từ 4 Mảnh Tinh Hà)
- Gậy Nhật Thực (Vũ khí Pháp Sư bắn chùm quang học hội tụ)
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 3.3
- 3.3
hit_radius: 1.35
sheet: res://assets/creatures/boss_s11_eclipse_archbishop_solaris
code_refs:
- tools/lib_boss_sculptor.py
- scripts/combat/projectile_3d.gd
- scripts/entities/boss_skills/boss_skills_s10_s12.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
- tools/bake_boss_skill_vfx.py
- scripts/world/sky_and_backdrop.gd
- scripts/core/audio_manager.gd
uses_vfx:
- vfx_boss_s11_solaris_eclipse_corona
sigil_tex: res://assets/vfx/boss_skills/sigil_s11.png
bgm_track: boss_abyss_eclipse
arena_domain: Nhật Thực Hoàng Kim Thánh Điện
---

# Đại Tư Tế Nhật Thực Solaris (`boss_s11_eclipse_archbishop_solaris`)

> **Phân loại**: **Boss Hành Trình Chính #11/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_3_hardmode]] · **Cổng Hầm Ngục**: [[dungeon_11_solar_lunar_sanctum]] · **HP dự kiến**: `14800 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ Lunatic Cultist (Terraria) — sáng tạo thành Pháp Sư Nhật Thực thử thách khả năng quan sát ánh sáng & bóng đổ 3D!

## 1. Hình Ảnh & Phong Cách 2D3D
- Pháp sư áo choàng trắng-vàng-đen bay lơ lửng (`96×96` 2D3D) với vòng nhật thực quay quanh đầu và trượng thiên cầu.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (100% → 45%)**: Dịch chuyển quanh đấu trường, bắn luân phiên Cầu Lửa Mặt Trời (nổ diện rộng), Băng Tinh Nhật Thực (đạn 6 hướng) và Tia Sét Dọc từ trời xuống.
- **Phase 2 (≤ 45% — Pháp Trận Phân Thân Bóng Đổ 3D!)**: Solaris vẽ Pháp Trận Tinh Đồ khổng lồ và tách làm **4 Bản Thể** — **chỉ bản thể THẬT có bóng đổ 3D chuẩn hướng mặt trời và vòng hào quang ngược chiều**! Đánh trúng bản thể thật sẽ phá vỡ nghi thức và làm choáng Boss 4 giây; đánh nhầm sẽ triệu hồi Rồng Nhật Thực nhỏ!

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Ấn Tinh Không Vô Cực (Chìa khóa mở Cổng Cuối #12!)
- Bàn Rèn Tinh Hà Cổ (Chế toàn bộ Bộ Giáp & Vũ Khí Tier 7 từ 4 Mảnh Tinh Hà)
- Gậy Nhật Thực (Vũ khí Pháp Sư bắn chùm quang học hội tụ)

## 4. Phần Thưởng Tiến Trình
- Khai mở cánh cổng cuối cùng [[dungeon_12_throne_of_eternity]] dẫn tới **Trận Chiến Phá Đảo**!

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Đại Tư Tế Nhật Thực 112×112 lơ lửng trong lễ phục chàm-hắc diện, đỏ thẫm & vàng cổ nhiều lớp nếp (không cháy trắng), mũ tế Mặt Nạ Mặt Trời với mắt nhật thực rực sáng, Vòng Nhật Hoa Đen 12 tia sau lưng, Quyền Trượng Thái Dương và Nguyệt Cầu Lơ Lửng.
- **Chiêu thức độc bản 3D**: Pháp Trận Phân Thân Bóng Đổ dịch chuyển tam giác để lại 3 tàn ảnh bắn chéo luân xa; Cầu Lửa Nhật Thực luân phiên vòng Thái Dương vàng & sóng Nguyệt Thực lam; Băng Tinh 6 Hướng khai ấn Lục Giác + tia phán quyết từ trên cao.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s11_solaris_eclipse_corona]] (`Luân Xa Nhật Thực Hoàng Kim (S11 Solaris)`) + Ấn trận pháp sàn `sigil_s11.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_abyss_eclipse.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Nhật Thực Hoàng Kim Thánh Điện` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s11_solaris_eclipse_corona]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 CỘT SÁNG THÁNH PHÁN` · `#2 THẬP TỰ NHẬT NGUYỆT` · `#3 LƯ HƯƠNG ĐUNG ĐƯA` · `#4 HÀO QUANG THỰC NHẬT 16 TIA`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 TRĂNG LƯỠI LIỀM HỒI QUY` · `#6 ẢO ẢNH GIÁO HOÀNG` · `#7 CHUỖI KINH CẦU HÚT NĂNG LƯỢNG` · `#8 MẶT NẠ LỆ VÀNG`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 ÁNH HÀO QUANG THIÊU ĐỐT` · `#10 NGÔI SAO BĂNG NGUYỆT THỰC` · `#11 PHÚC LÀNH HẮC NHẬT` · `#12 THÁNH LỄ NHẬT THỰC TOÀN PHẦN`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s10_s12.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
