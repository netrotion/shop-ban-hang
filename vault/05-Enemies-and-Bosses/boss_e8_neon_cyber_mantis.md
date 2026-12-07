---
id: boss_e8_neon_cyber_mantis
entity_type: boss
name: Bọ Ngựa Cơ Khí Neon-Mantis
boss_category: event
event_order: 8
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 4200
touch_damage: 42
move_speed: 8.6
hover_height: 1.2
drops:
- item_gear_chrono
- item_crystal_heart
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
- 4.5
- 4.5
hit_radius: 1.75
sheet: res://assets/creatures/boss_e8_neon_cyber_mantis
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_e8_neon_scythe
sigil_tex: res://assets/vfx/boss_skills/sigil_e8.png
bgm_track: boss_empress
arena_domain: Đấu Trường Mạng Lưới Neon-Prism (Neon-Mantis)
code_refs:
- tools/boss_batches/boss_batch_02.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp1.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Bọ Ngựa Cơ Khí Neon-Mantis (`boss_e8_neon_cyber_mantis`)

> **Phân loại**: **Boss Sự Kiện Mở Rộng #E8** (Batch 02 — Sát Thủ Cơ Khí Cyberpunk Neon-Prism)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `4200 HP` · **Sát thương chạm**: `42` · **Tốc độ**: `8.6 m/s` · **Độ cao bay mặc định**: `1.2m` (`aerial_tempest` siêu tốc độ tự động bám độ cao lên tới `+5.8m`!)  
> **Lãnh địa bầu trời**: `Đấu Trường Mạng Lưới Neon-Prism (Neon-Mantis)` · **Nhạc nền**: `bgm_boss_empress.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Khung Giáp Bọ Ngựa Cơ Khí Bạc Ngọc Trai – Tím Đêm**: Cơ thể giáp phân đốt `RELIEF_CHITIN` sắc góc cạnh tương phản cao giữa tấm giáp bạc ngọc trai, khung giáp tím bóng đêm và khớp cơ học hắc diện; phần bụng uốn cong vểnh cao với 4 đốt giáp tách lớp và đuôi chẻ plasma hồng neon.
- **Đầu Tam Giác Mắt Kép Đa Diện & Râu Laser Quét Ngược**: Mắt kép tam giác đa diện phát sáng hồng neon HDR nổi bật hai góc trán, kèm cảm biến quang học xanh bạc hà ở giữa, càng hàm cơ khí và cặp ăng-ten laser vuốt dài ra sau.
- **Song Liềm Plasma Hồng Neon – Bạc Hà Khổng Lồ & 4 Cánh Lăng Kính**: Đôi tay trước bọ ngựa trang bị song liềm năng lượng cỡ lớn (sống lưỡi bạc, rãnh dẫn xanh bạc hà, lưỡi răng cưa hồng neon rực sáng) kết hợp 4 cánh dao lăng kính bán trong suốt và 4 chân nhảy cơ học khớp ngược.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` rướn ngực bắt chéo song liềm hồng neon thành thế thủ chữ X tóe tia bạc hà; `ATK:9` dang toang song liềm cực rộng và xòe tối đa 4 cánh lăng kính; `ATK:10` cúi thấp lao chém chéo siêu thanh tạo hai vòng cung năng lượng hồng-bạc hà khổng lồ; `ATK:11` bật lơ lửng thế săn mồi.
- **Đạn & Trận Pháp Độc Bản**: Lưỡi liềm bán nguyệt plasma xoay góc 3/4 hồng neon – bạc hà `vfx_boss_e8_neon_scythe` (`6×8` khung `48×48`) + Ấn trận pháp sao bát giác cyberpunk `sigil_e8.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp1` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `SONG LIỀM NEON CHÉM CHÉO` (`aerial_blitz_dive` · `accel_lance`)
  2. `LƯỠI CẮT PLASMA XOÁY HỒI` (`radial_3d` · `boomerang`)
  3. `CÁNH LĂNG KÍNH PHÁT XẠ RĂNG CƯA` (`radial_3d` · `sine_slither`)
  4. `LƯỚI BẪY QUANG ẢNH CYBER` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG TRẢM HỒNG NGOẠI QUÉT KHÔNG` (`laser_sweep_3d` quét tia 3D · `accel_lance`)
  6. `NHÃN PHỨC HỢP KHÓA MỤC TIÊU BẮN TỈA` (`aerial_sphere_barrage` 4 cầu · `halt_and_snipe`)
  7. `XOÁY LỰC TỪ BẠC HÀ KÉO SĂN` (`vortex_pull_3d` kéo dọc `11.5` · `spiral_expand`)
  8. `BƯỚC NHẢY ÉP XUNG HỒNG TÍM` (`aerial_blitz_dive` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `NGƯNG ĐỌNG GIAO THỨC TỬ THẦN` (`radial_3d` · `time_freeze_resume`)
  10. `CHÙM CẦU PLASMA HỒNG QUANG PHÂN TÁCH` (`aerial_sphere_barrage` 5 cầu · `split_cluster`)
  11. `TRẬN PHÁP CỘT LASER PHÒNG KHÔNG` (`tall_pillar_grid` 7 trụ `11.5m` · `homing`)
  12. `GIAO THỨC TÀN SÁT NEON-MANTIS TỐI THƯỢNG` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 liềm phân mảnh · `split_cluster`)

## 3. Chiến Lợi Phẩm Rớt Ra
- Thánh vật & nguyên liệu mở rộng Batch 02 (khai báo trong `CampaignRoster`): `relic_e8_mantis_blade_shard` × 1 · `relic_e8_neon_compound_eye` × 1 · `relic_e8_cyber_carapace` × 1 · `relic_e8_prism_protocol` × 1 · `mat_cyber_alloy_scrap` × 8 · `mat_neon_plasma_gel` × 8
- Chiến lợi phẩm lõi nền tảng:
  - [[item_gear_chrono]] × 5
  - [[item_crystal_heart]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[npc_mira_alchemist]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Sự Kiện & Cơ Khí: [[boss_e7_omega_chronos_prime]] · [[boss_e5_seraphina_prism_empress]] · [[boss_s15_tesla_archon_voltaris]] · [[boss_s14_steam_locomotive_leviathan]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
