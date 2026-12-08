---
id: boss_e10_cinder_phoenix_solenne
entity_type: boss
name: Phượng Hoàng Tro Tàn Solenne
boss_category: event
event_order: 10
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 5400
touch_damage: 36
move_speed: 7.8
hover_height: 2.4
drops:
- item_shard_solar
- item_worldtree_fruit
uses_vfx:
- vfx_boss_defeat_nova
tags:
- boss
- boss/event
- boss/expansion
action_sheet_grid:
- 12
- 24
quad_size:
- 4.9
- 4.9
hit_radius: 1.85
sheet: res://assets/creatures/boss_e10_cinder_phoenix_solenne
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_e10_phoenix_plume
sigil_tex: res://assets/vfx/boss_skills/sigil_e10.png
bgm_track: boss_abyss_eclipse
arena_domain: Thiên Đỉnh Niết Bàn Phượng Hoàng (Solenne)
code_refs:
- tools/boss_batches/boss_batch_04.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp2.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Phượng Hoàng Tro Tàn Solenne (`boss_e10_cinder_phoenix_solenne`)

> **Phân loại**: **Boss Sự Kiện Mở Rộng #E10** (Batch 04 — Phượng Hoàng Bất Tử Hoàng Kim – Hồng Diệm)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `5400 HP` · **Sát thương chạm**: `36` · **Tốc độ**: `7.8 m/s` · **Độ cao bay mặc định**: `2.4m` (`aerial_tempest` cơ động tự động bám độ cao lên tới `+8.2m`!)  
> **Lãnh địa bầu trời**: `Thiên Đỉnh Niết Bàn Phượng Hoàng (Solenne)` · **Nhạc nền**: `bgm_boss_abyss_eclipse.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Đầu Chim Săn Ngà Vàng Vương Giả, Mào Lửa 3 Nhánh & Hộ Tâm Giáp Thái Dương**: Đầu phượng hoàng điêu khắc ngà vàng sắc sảo, mỏ chim ưng uốn cong mạ vàng thái dương, hốc mắt hắc diện làm nổi bật đôi mắt vàng rực và ba chùm lông mào lửa vuốt ngược kiêu hãnh; ngực bọc chiến giáp cánh vàng thái dương `RELIEF_FLUTED_ARMOR` ôm trọn trái tim tàn lửa phát sáng HDR.
- **Đôi Cánh Lửa Ba Tầng Hoàng Kim – Cam Cháy – Hồng Diệm**: Ba lớp lông vũ `RELIEF_FEATHER_BARBS` xếp tầng rõ rệt (tầng trên lông phủ giáp vàng-ngà, tầng giữa lông đỏ thẫm-cam rực, tầng ngoài lông cánh sơ cấp vút cao cháy sáng vàng rực & đỏ phượng hoàng), tạo phom cánh phượng uy nghi từ mọi góc xoay.
- **Ba Dải Đuôi Lụa Phượng Hoàng Gắn Nhãn Lửa Phát Sáng**: Ba dải lông đuôi dài uốn lượn mềm mại phía sau và hai bên thân, kết thúc bằng quạt lông nhãn lửa (viền hắc diện – vòng hồng diệm – tâm vàng rực HDR) đầy mê hoặc.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` khép cao đôi cánh lửa ôm quanh đầu như chén thánh thái dương trong khi 3 dải đuôi xòe cong rộng hai bên; `ATK:9` bung rộng đôi cánh 3 tầng để lộ vầng hào quang mặt trời 10 tia cháy rực sau vương miện; `ATK:10` bổ nhào siêu tân tinh phóng làn sóng cánh lửa vàng-đỏ trải ngang rõ nét trước thân; `ATK:11` lơ lửng tái sinh uy nghi trên vòng lửa tro tàn.
- **Đạn & Trận Pháp Độc Bản**: Lưỡi kiếm lông phượng hoàng mạ vàng hồng diệm góc 3/4 `vfx_boss_e10_phoenix_plume` (`6×8` khung `48×48`) + Ấn trận pháp mặt trời cánh phượng 12 tia `sigil_e10.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp2` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `VŨ TIỄN PHƯỢNG HOÀNG BÙNG CHÁY KHÔNG TRUNG` (`radial_3d` · `accel_lance`)
  2. `CHIM LỬA BẤT TỬ LAO XUYÊN TẦNG MÂY` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
  3. `ĐUÔI LỤA TRO TÀN QUẤT VÒNG HỒI CHUYỂN` (`radial_3d` · `boomerang`)
  4. `TRỤ HỎA DIỆM TÁI SINH PHONG TỎA BẦU TRỜI` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `SÓNG CÁNH HOÀNG KIM QUÉT RỰC THIÊN KHÔNG` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `NHÃN LỬA ĐUÔI PHƯỢNG KHÓA ĐỈNH KHÔNG TRUNG` (`aerial_sphere_barrage` 4 cầu không trung · `halt_and_snipe`)
  7. `XOÁY BÃO TRO TÀN CUỐN VỀ LÕI NẮNG` (`vortex_pull_3d` kéo dọc `12.4` · `spiral_expand`)
  8. `LIÊN KÍCH MỎ VÀNG PHƯỢNG LỬA CỰC TỐC` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `CHÉN THÁNH THÁI DƯƠNG NGƯNG ĐỌNG HỎA QUANG` (`radial_3d` · `time_freeze_resume`)
  10. `CHÙM LÔNG HỒNG DIỆM NỞ HOA PHÂN MẢNH` (`aerial_sphere_barrage` 5 cầu · `split_cluster`)
  11. `VÒNG HÀO QUANG VƯƠNG MIỆN THIÊU RỤI VÒM TRỜI` (`tall_pillar_grid` 7 trụ `11.5m` · `homing`)
  12. `NIẾT BÀN TRO TÀN SOLENNE — SIÊU TÂN TINH BẤT TỬ` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 vũ tiễn vòng cung · `pendulum_arc`)

## 3. Chiến Lợi Phẩm Rớt Ra
- Thánh vật & nguyên liệu mở rộng Batch 04 (khai báo trong `CampaignRoster`): `relic_e10_solenne_crest` × 1 · `relic_e10_cinder_aegis` × 1 · `relic_e10_phoenix_tail_feather` × 1 · `relic_e10_ember_seal` × 1 · `mat_phoenix_cinder_plume` × 8 · `mat_solar_ash_crystal` × 8
- Chiến lợi phẩm lõi nền tảng:
  - [[item_shard_solar]] × 6
  - [[item_worldtree_fruit]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[npc_mira_alchemist]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Sự Kiện & Hỏa Dương: [[boss_e9_glacial_valkyrie_skadi]] · [[boss_s11_eclipse_archbishop_solaris]] · [[boss_s17_magma_hydra_pyroth]] · [[boss_e5_seraphina_prism_empress]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
