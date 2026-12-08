---
id: boss_s13_clockwork_colossus_automat
entity_type: boss
name: Khổng Lồ Dây Cót Automat
boss_category: story
story_order: 13
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 2600
touch_damage: 28
move_speed: 5.4
hover_height: 0.4
drops:
- mat_brass_ore
- mat_slag_scrap
- item_gear_chrono
- item_bar_iron
- item_bar_aether
- item_crystal_aether
- item_crystal_heart
uses_vfx:
- vfx_boss_defeat_nova
tags:
- boss
- boss/story
- boss/expansion
action_sheet_grid:
- 12
- 24
quad_size:
- 4.4
- 4.4
hit_radius: 1.75
sheet: res://assets/creatures/boss_s13_clockwork_colossus_automat
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s13_gear_saw
sigil_tex: res://assets/vfx/boss_skills/sigil_s13.png
bgm_track: boss_clockwork
arena_domain: Nhà Máy Dây Cót Đồng Thau (Automat)
code_refs:
- tools/boss_batches/boss_batch_01.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp1.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Khổng Lồ Dây Cót Automat (`boss_s13_clockwork_colossus_automat`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S13** (Batch 01 — Kỷ Nguyên Cơ Giới Hơi Nước)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `2600 HP` · **Sát thương chạm**: `28` · **Tốc độ**: `5.4 m/s` · **Độ cao bay mặc định**: `0.4m`  
> **Lãnh địa bầu trời**: `Nhà Máy Dây Cót Đồng Thau (Automat)` · **Nhạc nền**: `bgm_boss_clockwork.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Thân vỏ đồng thau – đồng đỏ – vàng ròng**: Cỗ máy người khổng lồ Steampunk mang thân lò hơi giáp rãnh `RELIEF_FLUTED_ARMOR`, khớp hông xoay bánh răng 12 răng, đôi chân pít-tông thép đen găm chắc mặt đất và **chìa vặn dây cót vàng khổng lồ xoay liên tục sau lưng**.
- **Lõi Lò Phản Ứng Bánh Răng Ngực**: Vòng bánh răng vàng 12 răng & bánh răng đồng 8 răng xoay ngược chiều quanh lõi cầu lam HDR phát sáng cùng cặp kim đồng hồ cơ học.
- **Đôi Tay Pít-Tông Thủy Lực & Ống Khói Vai**: Hai cánh tay xi-lanh thủy lực đòn bẩy tích hợp găng búa ép khí phát sáng lỗ thông hơi lam; cặp ống khói lò luyện nhô cao trên vai phun lửa cam khi tụ lực (`Cols 8..11`).
- **Đầu Mũ Lặn Đồng & Kính Đơn Nhãn Quang Học Lam**: Mũ giáp vòm đồng có mào vàng, hàm lưới thép và **kính đơn nhãn quang học lam phát sáng HDR** không viền.
- **Đạn & Trận Pháp Độc Bản**: Đạn đĩa cưa răng vàng lõi lam `vfx_boss_s13_gear_saw` (`6×8` khung `48×48`) + Ấn trận pháp đồng hồ 12 giờ `sigil_s13.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp1` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `ĐĨA CƯA DÂY CÓT HỒI ĐẢO` (`radial_3d` · `boomerang`)
  2. `CÚ ĐẤM THỦY LỰC ÉP KHÍ` (`aerial_blitz_dive` · `accel_lance`)
  3. `TRỤ HƠI NƯỚC CAO ÁP` (`tall_pillar_grid` `11.5m` · `lingering_mine`)
  4. `QUẢ LẮC BÁNH RĂNG ĐỒNG THAU` (`radial_3d` · `pendulum_arc`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `ĐƠN NHÃN QUANG HỌC QUÉT TRỜI` (`laser_sweep_3d` tia nghiêng 3D · `accel_lance`)
  6. `XOÁY HÚT BUỒNG ĐỐT HƠI NÉN` (`vortex_pull_3d` kéo dọc `0.72` · `spiral_expand`)
  7. `CẦU ÁP SUẤT KHÔNG TRUNG` (`aerial_sphere_barrage` 4 cầu trên không · `homing`)
  8. `CHUỖI RĂNG CƯA GIẬT TIA CHỚP` (`radial_3d` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `LÒ XO THẾ NĂNG PHÂN MẢNH` (`aerial_sphere_barrage` 5 cầu · `split_cluster`)
  10. `PHÁO HẠT NHÂN THẤU KÍNH LAM` (`laser_sweep_3d` · `homing`)
  11. `MA TRẬN CỘT PÍT-TÔNG NGHIỀN TRỜI` (`tall_pillar_grid` 7 trụ `11.5m` · `boomerang`)
  12. `QUÁ TẢI ĐẠI CƠ GIỚI AUTOMAT` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 đĩa cưa · `spiral_expand`)

## 3. Chiến Lợi Phẩm Rớt Ra
- [[item_gear_chrono]] × 6
- [[item_bar_iron]] × 10
- [[item_bar_aether]] × 4
- [[item_crystal_aether]] × 6
- [[item_crystal_heart]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_08_clockwork_citadel]]
- Boss cùng kỷ nguyên cơ giới: [[boss_s14_steam_locomotive_leviathan]] · [[boss_s8_chrono_twins_castor_pollux]] · [[boss_e3_sky_galleon_tempest]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
