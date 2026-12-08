---
id: boss_s17_magma_hydra_pyroth
entity_type: boss
name: Cự Xà Đa Đầu Dung Nham Pyroth
boss_category: story
story_order: 17
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 5100
touch_damage: 35
move_speed: 6.6
hover_height: 0.6
drops:
- item_core_crimson
- item_bar_aether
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
- 5.1
- 5.1
hit_radius: 2.0
sheet: res://assets/creatures/boss_s17_magma_hydra_pyroth
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s17_magma_fang
sigil_tex: res://assets/vfx/boss_skills/sigil_s17.png
bgm_track: boss
arena_domain: Lòng Chảo Dung Nham Tam Đầu (Pyroth)
code_refs:
- tools/boss_batches/boss_batch_04.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp2.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Cự Xà Đa Đầu Dung Nham Pyroth (`boss_s17_magma_hydra_pyroth`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S17** (Batch 04 — Tam Đầu Cự Xà Dung Nham Địa Tâm)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `5100 HP` · **Sát thương chạm**: `35` · **Tốc độ**: `6.6 m/s` · **Độ cao bay mặc định**: `0.6m` (`serpent_tidal`, tự động trồi cao khi thi triển tuyệt kỹ 3D chống bay tới `+9.5m`!)  
> **Lãnh địa bầu trời**: `Lòng Chảo Dung Nham Tam Đầu (Pyroth)` · **Nhạc nền**: `bgm_boss.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Thân Cuộn Đồng Đỏ – Bazan Nứt Dung Nham & Lõi Hỏa Tâm**: Vòng thân rắn khổng lồ cuộn tròn bọc đá bazan `RELIEF_VORONOI_BASALT` nứt mạch dung nham cam-đỏ, ốp các đai giáp đồng đỏ cổ đại và ống xả miệng núi lửa đôi sau vai; ngực khoét hốc hắc diện bọc 3 cặp xương sườn đồng đỏ làm nổi bật trái tim dung nham rực lửa HDR.
- **Ba Đầu Cự Xà Độc Bản Xòe Vòm Đọc Rõ Mọi Góc Nhìn**: Đầu thủ lĩnh trung tâm đội cặp sừng hắc diện mạ vàng vương giả cùng hai cổ rắn trái–phải tách góc so le tinh tế, cả ba đều mang vảy `RELIEF_SCALES`, hàng gai dung nham đỏ rực dọc sống cổ, hốc mắt & khoang hàm hắc diện sâu tương phản sắc nét làm nổi bật đôi mắt cam rực và nanh vàng sắc lẹm.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` cả 3 cổ rắn cuộn cao rút thế, há rộng hàm tụ ba quả cầu dung nham cam rực sâu trong miệng; `ATK:9` hai cổ ngoài bung rộng kèm mang cổ hỏa diệm phồng rực trong khi đầu trung tâm vươn thẳng lên trời; `ATK:10` đồng loạt lao tới phun 3 luồng dung nham cam-đỏ quét chéo dứt khoát ra ngoài; `ATK:11` giật lùi xả luồng khí tro dung nham từ hai ống xả sau vai.
- **Đạn & Trận Pháp Độc Bản**: Nanh thiên thạch hắc diện răng cưa rực mạch dung nham góc 3/4 `vfx_boss_s17_magma_fang` (`6×8` khung `48×48`) + Ấn trận pháp tam đầu nứt lòng chảo `sigil_s17.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp2` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `TAM ĐẦU CỰ XÀ PHUN NANH DUNG NHAM` (`radial_3d` · `accel_lance`)
  2. `XÀ VƯƠNG HỎA NGỤC BỔ NHÀO XUYÊN KHÍ` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
  3. `CỘT NHAM THẠCH BAZAN TRỒI ĐỈNH TRỜI` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `CUỘN THÂN ĐỒNG ĐỎ QUẤT VÒNG LỬA` (`radial_3d` · `boomerang`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `TAM LIÊN DUNG NHAM QUÉT CHÁY BẦU TRỜI` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `MIỆNG HỎA SƠN HÚT XOÁY KHÍ QUYỂN` (`vortex_pull_3d` kéo dọc `12.6` · `spiral_expand`)
  7. `QUẢ CẦU NÓNG CHẢY NỔ MẢNH KHÔNG TRUNG` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `HÀM RỒNG HẮC DIỆN LAO TẤP LIÊN HOÀN` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `MẠCH DUNG NHAM NGƯNG KẾT KHÔNG TRUNG` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `TAM HỎA LONG QUANG XUYÊN TẦNG MÂY ĐỎ` (`laser_sweep_3d` · `homing`)
  11. `THIÊN THẠCH VẢY ĐỎ KHÓA BẮN TRÊN CAO` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `TAM ĐẦU HỎA XÀ PYROTH — ĐẠI HỦY DIỆT HỎA NGỤC` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 nanh dung nham phân mảnh · `split_cluster`)

## 3. Chiến Lợi Phẩm Rớt Ra
- Thánh vật & nguyên liệu mở rộng Batch 04 (khai báo trong `CampaignRoster`): `relic_s17_pyroth_fang` × 1 · `relic_s17_magma_heart` × 1 · `relic_s17_hydra_crown` × 1 · `relic_s17_basalt_codex` × 1 · `mat_hydra_magma_scale` × 8 · `mat_basalt_ember_ore` × 8
- Chiến lợi phẩm lõi nền tảng:
  - [[item_core_crimson]] × 4
  - [[item_bar_aether]] × 6

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_07_molten_underforge]]
- Mạch Boss Hành Trình Mở Rộng & Hỏa Ngục: [[boss_s16_frost_wyvern_borealis]] · [[boss_s7_magma_bastion_vulcan]] · [[boss_s14_steam_locomotive_leviathan]] · [[boss_e10_cinder_phoenix_solenne]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
