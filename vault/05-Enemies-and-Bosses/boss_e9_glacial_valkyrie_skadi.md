---
id: boss_e9_glacial_valkyrie_skadi
entity_type: boss
name: Nữ Thần Chiến Trận Băng Giá Skadi
boss_category: event
event_order: 9
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 4800
touch_damage: 35
move_speed: 7.5
hover_height: 1.6
drops:
- item_shard_solar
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
- 4.6
- 4.6
hit_radius: 1.75
sheet: res://assets/creatures/boss_e9_glacial_valkyrie_skadi
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_e9_valkyrie_spear
sigil_tex: res://assets/vfx/boss_skills/sigil_e9.png
bgm_track: boss_empress
arena_domain: Thánh Điện Cực Quang Valhalla Băng Giá (Skadi)
code_refs:
- tools/boss_batches/boss_batch_03.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp2.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Nữ Thần Chiến Trận Băng Giá Skadi (`boss_e9_glacial_valkyrie_skadi`)

> **Phân loại**: **Boss Sự Kiện Mở Rộng #E9** (Batch 03 — Nữ Chiến Thần Băng Giá Valhalla)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `4800 HP` · **Sát thương chạm**: `35` · **Tốc độ**: `7.5 m/s` · **Độ cao bay mặc định**: `1.6m` (`aerial_tempest` cơ động tự động bám độ cao lên tới `+7.4m`!)  
> **Lãnh địa bầu trời**: `Thánh Điện Cực Quang Valhalla Băng Giá (Skadi)` · **Nhạc nền**: `bgm_boss_empress.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Chiến Giáp Bạc Sương – Vàng Nhạt Bắc Âu & Áo Choàng Tím Cực Quang**: Chiến giáp tấm `RELIEF_FLUTED_ARMOR` ánh bạc băng kết hợp đường viền chữ V mạ vàng nhạt, vòng thắt lưng chiến giáp, váy giáp tím oải hương viền vàng và áo choàng bay uốn lượn phía sau lưng lơ lửng trên vòng cổ ngữ tím cực quang.
- **Mũ Giáp Valkyrie Có Cánh Vàng & Đôi Cánh Thiên Sứ Lông Băng Pha Lê**: Mũ trụ giáp bạc kèm thanh hộ tỵ và đôi cánh vàng rực vút cao từ hai bên thái dương, đôi mắt lam băng sắc lạnh nổi bật trong hốc mặt nạ tối; đôi cánh thiên sứ lông băng xếp tầng vươn cao chĩa đầu lông phát sáng lam băng – tím cực quang.
- **Băng Thương Rực Sáng (Tay Phải) & Thánh Khiên Lục Giác Băng Cổ Ngữ (Tay Trái)**: Tay phải cầm ngọn Băng Thương cán bạc vòng vàng gắn mũi thương tinh thể lam băng rực sáng; tay trái giơ Thánh Khiên Aegis lục giác khảm tinh thể băng, viền vàng nhạt và cổ ngữ sao sáu cánh phát sáng ở tâm.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` giơ cao Thánh Khiên che trước ngực đồng thời kéo Băng Thương vòng ra sau đỉnh đầu nạp năng lượng; `ATK:9` xòe rộng đôi cánh lông băng pha lê và kích hoạt song vòng cổ ngữ cực quang rực sáng trên cả Thương lẫn Khiên; `ATK:10` bổ người đâm thương thẳng tới giải phóng lưỡi liềm xung kích băng lam – tím oải hương rực rỡ; `ATK:11` thu thế bay uy nghiêm.
- **Đạn & Trận Pháp Độc Bản**: Lao băng mạ vàng có cánh mũi lam băng và đuôi lông vũ tím cực quang góc 3/4 `vfx_boss_e9_valkyrie_spear` (`6×8` khung `48×48`) + Ấn trận pháp bát giác 16 khía Bắc Âu `sigil_e9.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp2` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `MŨI THƯƠNG NỮ THẦN BĂNG GIÁ` (`aerial_blitz_dive` windup `0.38s` · `accel_lance`)
  2. `VŨ ĐIỆU KHIÊN LỤC GIÁC BĂNG CỔ NGỮ` (`radial_3d` · `boomerang`)
  3. `LÔNG VŨ SƯƠNG GIÁ TÁN XẠ KHÔNG TRUNG` (`radial_3d` · `sine_slither`)
  4. `ẤN CHÚ BẮC ÂU TRỤ BĂNG PHÒNG KHÔNG` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `THƯƠNG QUANG CỰC QUANG XUYÊN TẦNG MÂY` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `PHÁO ĐÀI LỤC GIÁC KHÓA BẮN TRÊN KHÔNG` (`aerial_sphere_barrage` 4 cầu không trung · `halt_and_snipe`)
  7. `XOÁY BÃO TUYẾT VALKYRIE CUỐN TRỜI` (`vortex_pull_3d` kéo dọc `12.0` · `spiral_expand`)
  8. `CHIẾN THẦN BỔ THƯƠNG CỰC TỐC` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `KHÚC CA VALHALLA ĐÓNG BĂNG THỜI KHÔNG` (`radial_3d` · `time_freeze_resume`)
  10. `CHÙM THƯƠNG BĂNG TÍM PHÂN TÁCH LIÊN HOÀN` (`aerial_sphere_barrage` 5 cầu · `split_cluster`)
  11. `TRẬN ĐỒ THÁNH KHIÊN SKADI BAO VÂY TRỜI` (`tall_pillar_grid` 7 trụ `11.5m` · `homing`)
  12. `HOÀNG HÔN CHƯ THẦN SKADI — ĐẠI PHÁN QUYẾT BĂNG HÀ` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 băng thương hình cung · `pendulum_arc`)

## 3. Chiến Lợi Phẩm Rớt Ra
- Thánh vật & nguyên liệu mở rộng Batch 03 (khai báo trong `CampaignRoster`): `relic_e9_skadi_diadem` × 1 · `relic_e9_valkyrie_aegis` × 1 · `relic_e9_aurora_pinion` × 1 · `relic_e9_frost_rune_seal` × 1 · `mat_valkyrie_rime_feather` × 8 · `mat_aurora_ice_shard` × 8
- Chiến lợi phẩm lõi nền tảng:
  - [[item_shard_solar]] × 5
  - [[item_crystal_heart]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[npc_mira_alchemist]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Sự Kiện & Cực Quang: [[boss_e8_neon_cyber_mantis]] · [[boss_e5_seraphina_prism_empress]] · [[boss_s16_frost_wyvern_borealis]] · [[boss_e7_omega_chronos_prime]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
