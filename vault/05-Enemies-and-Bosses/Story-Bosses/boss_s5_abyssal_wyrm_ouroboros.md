---
id: boss_s5_abyssal_wyrm_ouroboros
entity_type: boss
name: Minh Xà Khoan Đá Ouroboros
boss_category: story
story_order: 5
campaign_mode: mode_2_pre_hardmode
dungeon_portal: dungeon_05_aether_crystal_grotto
status: implemented
max_hp: 2200
terraria_inspiration: Lấy cảm hứng từ Eater of Worlds (Terraria) — sáng tạo thành Rồng Đá Tinh Thể 12 đốt trồi sụp xuyên mặt
  đất 3D.
planned_loot:
- Khăn Choàng Vảy Rồng Đá (Giảm 15% sát thương nhận vào!)
- Thương Khoan Aether (Vũ khí Cận Chiến đâm liên hoàn)
- 12–18 Tinh Thể Aether + Bản Vẽ Móc Câu 3D
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 3.8
- 3.8
hit_radius: 1.55
sheet: res://assets/creatures/boss_s5_abyssal_wyrm_ouroboros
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
- vfx_boss_s5_ouroboros_drill_fang
sigil_tex: res://assets/vfx/boss_skills/sigil_s5.png
bgm_track: boss_wild_hive
arena_domain: Vực Thẳm Mạch Tinh Thể
---

# Minh Xà Khoan Đá Ouroboros (`boss_s5_abyssal_wyrm_ouroboros`)

> **Phân loại**: **Boss Hành Trình Chính #5/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_2_pre_hardmode]] · **Cổng Hầm Ngục**: [[dungeon_05_aether_crystal_grotto]] · **HP dự kiến**: `2200 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ Eater of Worlds (Terraria) — sáng tạo thành Rồng Đá Tinh Thể 12 đốt trồi sụp xuyên mặt đất 3D.

## 1. Hình Ảnh & Phong Cách 2D3D
- Cơ thể phân đoạn 12 đốt bọc giáp đá hắc diện nạm gai [[item_crystal_aether]] phát sáng xanh lam, trườn theo đường cong Spline 3D.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (100% → 45%)**: Lao xuyên từ lòng đất lên không trung tạo vòng cung khổng lồ rồi đâm xuống (điểm trồi lên phát vòng sáng cảnh báo 1.2 giây); nhả đá tinh thể nổ mảnh.
- **Phase 2 (≤ 45% — Bánh Xe Lửa Tách Đốt)**: Khi phá hủy giáp 4 đốt giữa, Ouroboros tách thành 2 đoạn độc lập: đoạn Đầu phun tia Aether quét mặt sân, đoạn Đuôi cuộn tròn thành bánh xe tinh thể lăn ép góc đấu trường!

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Khăn Choàng Vảy Rồng Đá (Giảm 15% sát thương nhận vào!)
- Thương Khoan Aether (Vũ khí Cận Chiến đâm liên hoàn)
- 12–18 Tinh Thể Aether + Bản Vẽ Móc Câu 3D

## 4. Phần Thưởng Tiến Trình
- Mở khóa [[dungeon_06_crimson_void_rift]] dẫn tới sào huyệt của [[boss_malakor]]!

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Minh Xà Khoan Đá 128×128 thân chữ S cuộn vạm vỡ giáp bazan & vảy lam sẫm kèm vảy bụng bạc, hàng vây tinh thể Aether xanh-tím dọc sống lưng, đầu rồng có sừng mắt sáng và 4 hàm kìm khoan tinh thể xoay quanh lõi xoáy thạch anh tím.
- **Chiêu thức độc bản 3D**: Trồi Sụp Khoan Aether chui xuống rồi khoan trồi dưới chân mỗi người chơi bắn gai 3D lên trời; Bánh Xe Tinh Thể lăn xoay tròn quanh đấu trường phóng mũi khoan tỏa tròn; Phun Mảnh Hắc Diện quét hình sin + chuỗi trụ đứt gãy đuổi theo mục tiêu.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s5_ouroboros_drill_fang]] (`Mũi Khoan Tinh Thể Hắc Diện (S5 Ouroboros)`) + Ấn trận pháp sàn `sigil_s5.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_wild_hive.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Vực Thẳm Mạch Tinh Thể` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s5_ouroboros_drill_fang]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 MŨI KHOAN ĐỊA TÂM` · `#2 VÒNG SIẾT MINH XÀ` · `#3 HÀM NGHIỀN HÚT XOÁY` · `#4 SÓNG TRƯỜN THỦY QUÁI`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 CHUỖI TRỒI NGẦM LIÊN HOÀN` · `#6 MẠCH ĐỨT GÃY KIẾN TẠO` · `#7 VÂY LƯNG PHÓNG LAO` · `#8 ĐUÔI QUẤT ĐỊA CHẤN`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 XOÁY NƯỚC VỰC THẲM` · `#10 ĐÁ NGẦM PHẢN CHẤN` · `#11 SONG XÀ GIAO ĐẤU` · `#12 VÒNG LẶP VÔ TẬN OUROBOROS`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s5_s9.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
