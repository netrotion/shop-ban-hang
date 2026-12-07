---
id: boss_s10_leviathan_tidemaster
entity_type: boss
name: Hải Vương Vực Thẳm Thalassor
boss_category: story
story_order: 10
campaign_mode: mode_3_hardmode
dungeon_portal: dungeon_10_sunken_abyss_trench
status: implemented
max_hp: 11500
terraria_inspiration: Lấy cảm hứng từ Duke Fishron + Golem (Terraria) — sáng tạo thành Thủy Long Giáp Đồng Atlantis điều khiển
  mực nước 3D dâng rút!
planned_loot:
- Đinh Ba Sấm Biển (Vũ khí tầm trung gọi sét dây chuyền)
- Cánh Vây Hải Vương (Cánh 3D tốc độ bay & lướt nước đỉnh cao!)
- Bong Bóng Khiên Vực Thẳm (Phụ kiện hấp thụ 1 đòn chí tử mỗi 20 giây)
- Vảy Hải Long (Giáp Tier 6)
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
sheet: res://assets/creatures/boss_s10_leviathan_tidemaster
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
- vfx_boss_s10_leviathan_storm_trident
sigil_tex: res://assets/vfx/boss_skills/sigil_s10.png
bgm_track: boss_abyss_eclipse
arena_domain: Bão Tố Vực Thẳm Hải Vương
---

# Hải Vương Vực Thẳm Thalassor (`boss_s10_leviathan_tidemaster`)

> **Phân loại**: **Boss Hành Trình Chính #10/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_3_hardmode]] · **Cổng Hầm Ngục**: [[dungeon_10_sunken_abyss_trench]] · **HP dự kiến**: `11500 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ Duke Fishron + Golem (Terraria) — sáng tạo thành Thủy Long Giáp Đồng Atlantis điều khiển mực nước 3D dâng rút!

## 1. Hình Ảnh & Phong Cách 2D3D
- Hải Long khổng lồ (`128×128` 2D3D) phủ vảy lam sẫm, giáp vai đồng Atlantis và bờm tia sét thủy triều.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (100% → 55%)**: Triệu hồi **Vòi Rồng Xoáy Điện** đứng dọc mặt sân 3D và lao húc 3 nhịp liên hoàn góc hẹp.
- **Phase 2 (≤ 55% — Thủy Triều Dâng Ngập Sân)**: Mực nước điện quang dâng cao nhấn chìm mặt sàn thấp, buộc người chơi bay bằng **Cánh Ánh Sao** hoặc nhảy giữa 5 trụ đá Atlantis nổi để né những cú đớp tàng hình từ dưới mặt nước!

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Đinh Ba Sấm Biển (Vũ khí tầm trung gọi sét dây chuyền)
- Cánh Vây Hải Vương (Cánh 3D tốc độ bay & lướt nước đỉnh cao!)
- Bong Bóng Khiên Vực Thẳm (Phụ kiện hấp thụ 1 đòn chí tử mỗi 20 giây)
- Vảy Hải Long (Giáp Tier 6)

## 4. Phần Thưởng Tiến Trình
- Nhận **Ô Phụ Kiện #6** từ [[npc_elder_lumina]] và mở khóa [[dungeon_11_solar_lunar_sanctum]]!

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Hải Vương Vực Thẳm 128×128 thân Hải Long uốn lượn vảy lam bích & đuôi vây phát quang cyan, giáp ngực đồng Atlantis & vai rồng biển, đầu rồng có râu, vương miện thủy triều vàng & mắt sấm sét, cánh vây san hô và Đinh Ba Bão Tố 3 nhánh xẹt tia chớp vàng.
- **Chiêu thức độc bản 3D**: Vòi Rồng Xoáy Điện lướt sóng rồng để lại hai hàng đinh ba sấm; Đinh Ba Sấm Biển phóng đội hình 3 mũi đinh ba (mũi giữa xuyên thấu + 2 mũi sườn góc 3D); Thủy Triều Vực Thẳm dựng đôi vòng xoáy trụ nước + mưa sét.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s10_leviathan_storm_trident]] (`Đinh Ba Sấm Sét Hải Vương (S10 Thalassor)`) + Ấn trận pháp sàn `sigil_s10.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_abyss_eclipse.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Bão Tố Vực Thẳm Hải Vương` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s10_leviathan_storm_trident]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 THỦY LONG XUNG KÍCH` · `#2 ĐINH BA SÉT BIỂN` · `#3 XOÁY NƯỚC ĐẠI DƯƠNG` · `#4 SÓNG THẦN DÂNG TRÀO`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 THỦY LÔI ÁP SUẤT SÂU` · `#6 MẠCH NƯỚC PHUN NGẦM` · `#7 VÂY LƯNG LỐC NƯỚC` · `#8 TIẾNG GẦM SÓNG ÂM BIỂN THẲM`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 PHÓNG ĐINH BA HỒI THỦY` · `#10 MƯA BÃO SÉT HẢI VƯƠNG` · `#11 HẢI LONG ẨN SƯƠNG` · `#12 ĐẠI NỘ HẢI THẦN POSEIDON`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s10_s12.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
