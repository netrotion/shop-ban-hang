---
id: boss_s14_steam_locomotive_leviathan
entity_type: boss
name: Thiết Giáp Hỏa Xa Ignis-Rail
boss_category: story
story_order: 14
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 3400
touch_damage: 34
move_speed: 7.2
hover_height: 1.8
drops:
- mat_sulfur_ash
- mat_aether_quartz_cell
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
- 4.8
- 4.8
hit_radius: 1.90
sheet: res://assets/creatures/boss_s14_steam_locomotive_leviathan
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s14_slag_shell
sigil_tex: res://assets/vfx/boss_skills/sigil_s14.png
bgm_track: boss_clockwork
arena_domain: Đường Ray Bầu Trời Lò Luyện (Ignis-Rail)
code_refs:
- tools/boss_batches/boss_batch_01.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp1.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Thiết Giáp Hỏa Xa Ignis-Rail (`boss_s14_steam_locomotive_leviathan`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S14** (Batch 01 — Chiến Hạm Hỏa Xa Luyện Kim)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `3400 HP` · **Sát thương chạm**: `34` · **Tốc độ**: `7.2 m/s` · **Độ cao bay mặc định**: `1.8m` (`aerial_tempest` tự động bám độ cao tới `+5.8m`!)  
> **Lãnh địa bầu trời**: `Đường Ray Bầu Trời Lò Luyện (Ignis-Rail)` · **Nhạc nền**: `bgm_boss_clockwork.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Thân Lò Hơi Chiến Hạm Rồng Thiết Giáp**: Đầu máy hơi nước bọc thép đen – đồng thau – giáp lưng đỏ thẫm bay lượn bằng 4 động cơ đẩy dung nham bụng, hai bánh đà thép có răng xoay tốc độ cao và đôi cánh lưỡi thiết giáp vươn rộng.
- **Hàm Rồng Mũi Cày Răng Nanh & Lõi Lò Luyện Nóng Chảy**: Mũi cày chữ V đầu tàu rèn 7 răng nanh thép sắc nhọn bảo vệ khoang miệng lò luyện rực lửa HDR, cùng cụm **3 đèn pha mắt rồng vàng kim** và cặp sừng rồng đồng uốn cong.
- **Vương Miện 3 Ống Khói Chọc Trời**: Ống khói kim cương khổng lồ trung tâm kẹp giữa hai ống xả nghiêng tạo dáng vương miện lửa rực cháy dữ dội trong pha tụ lực (`Cols 8..11`).
- **Song Tháp Pháo Phòng Không Hai Bên Sườn & Đuôi Rồng Khớp Xích**: Hai tháp pháo nòng đôi tự nâng góc bắn phòng không nhắm người chơi đang bay, kết hợp buồng lái bọc thép và đuôi rồng khớp vảy kim loại quất ngang.
- **Đạn & Trận Pháp Độc Bản**: Đạn pháo xỉ nóng chảy có cánh đỏ và lõi lửa `vfx_boss_s14_slag_shell` (`6×8` khung `48×48`) + Ấn trận pháp bánh đà bát giác `sigil_s14.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp1` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `ĐẠN XỈ HỎA XA ĐỊNH HƯỚNG` (`radial_3d` · `homing`)
  2. `MŨI CÀY THIẾT GIÁP LAO XUYÊN` (`aerial_blitz_dive` · `accel_lance`)
  3. `PHÁO PHÒNG KHÔNG BẮN CHẶN TRỜI` (`aerial_sphere_barrage` 4 cầu phòng không · `split_cluster`)
  4. `MÌN THAN ĐỎ RẢI ĐƯỜNG RAY` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG PHÁO ĐÈN PHA RỒNG LỬA` (`laser_sweep_3d` quét tia 3D · `accel_lance`)
  6. `LỐC HÚT ỐNG KHÓI LÒ LUYỆN` (`vortex_pull_3d` kéo dọc `11.8` · `spiral_expand`)
  7. `HỎA TIỄN RĂNG CƯA NGOẰN NGOÈO` (`radial_3d` · `zigzag_bolt`)
  8. `BÁNH ĐÀ ĐẦU MÁY QUĂNG VÒNG` (`radial_3d` · `boomerang`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `ĐOÀN TÀU TỬ THẦN VÒNG CUNG` (`aerial_blitz_dive` · `pendulum_arc`)
  10. `LIÊN PHÁO CAO XẠ CHÙM NỔ` (`aerial_sphere_barrage` 5 cầu · `split_cluster`)
  11. `TRẬN ĐỊA CỘT KHÓI DUNG XỈ` (`tall_pillar_grid` 7 trụ `11.5m` · `homing`)
  12. `HỎA XA ĐỊA NGỤC IGNIS-RAIL TẬN THẾ` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 đạn phân mảnh · `split_cluster`)

## 3. Chiến Lợi Phẩm Rớt Ra
- [[item_gear_chrono]] × 8
- [[item_bar_iron]] × 14
- [[item_bar_aether]] × 6
- [[item_crystal_aether]] × 8
- [[item_crystal_heart]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_08_clockwork_citadel]]
- Boss cùng kỷ nguyên cơ giới: [[boss_s13_clockwork_colossus_automat]] · [[boss_s8_chrono_twins_castor_pollux]] · [[boss_e3_sky_galleon_tempest]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
