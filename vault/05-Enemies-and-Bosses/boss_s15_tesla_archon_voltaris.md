---
id: boss_s15_tesla_archon_voltaris
entity_type: boss
name: Đại Pháp Sư Điện Từ Voltaris
boss_category: story
story_order: 15
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 3900
touch_damage: 38
move_speed: 6.8
hover_height: 2.0
drops:
- item_bar_aether
- item_crystal_aether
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
- 4.6
- 4.6
hit_radius: 1.80
sheet: res://assets/creatures/boss_s15_tesla_archon_voltaris
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s15_tesla_orb
sigil_tex: res://assets/vfx/boss_skills/sigil_s15.png
bgm_track: boss_cosmic_final
arena_domain: Thánh Điện Bão Điện Từ Faraday (Voltaris)
code_refs:
- tools/boss_batches/boss_batch_02.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp1.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Đại Pháp Sư Điện Từ Voltaris (`boss_s15_tesla_archon_voltaris`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S15** (Batch 02 — Kỷ Nguyên Pháp Thuật Điện Từ Tesla)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `3900 HP` · **Sát thương chạm**: `38` · **Tốc độ**: `6.8 m/s` · **Độ cao bay mặc định**: `2.0m` (`cosmic_architect` tự động bám độ cao người chơi bay lên tới `+5.8m`!)  
> **Lãnh địa bầu trời**: `Thánh Điện Bão Điện Từ Faraday (Voltaris)` · **Nhạc nền**: `bgm_boss_cosmic_final.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Đại Pháp Sư Lơ Lửng Áo Choàng Lam Chàm & Vai Lồng Faraday Bạc-Đồng**: Áo choàng pháp sư lam chàm thêu mạch cổ tự (`RELIEF_BROCADE`) lơ lửng trên vòng lực từ xanh lam HDR, đôi giáp vai lồng Faraday 3 nan bạc-đồng bọc cuộn cảm đồng đỏ và lõi tụ điện rực sáng.
- **Vương Miện Tháp Tesla Đa Vòng Đồng & Vòng Hào Quang Kép**: Trụ thu lôi đồng đỏ 3 vòng xoắn trên đỉnh đầu kết hợp vầng hào quang Faraday 2 tầng sau gáy gắn 6 điện cực phóng tia hồ quang vàng kim – lam điện.
- **Lò Phản Ứng Hồ Quang Ngực & Song Trụ Tụ Điện Bay Hai Bên Sườn**: Hốc ngực hắc diện nổi bật lõi cầu plasma lam điện kết hợp vòng hồ quang vàng kim xoay liên tục; hai trụ tụ điện 3 tầng đồng-bạc lơ lửng độc lập hai bên sườn, dang rộng cực đại ở `ATK:9` và hội tụ sóng plasma ở `ATK:10`.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` giơ hai găng cuộn cảm quá đầu kết nối thành vương miện sấm sét; `ATK:9` dang rộng hai trụ tụ điện tích cầu sét lam-vàng; `ATK:10` lao người đẩy song chưởng bùng nổ làn sóng plasma điện từ cực rộng; `ATK:11` giật lùi xả tĩnh điện.
- **Đạn & Trận Pháp Độc Bản**: Cầu plasma vòng con quay bạc kèm 4 chĩa sét đồng `vfx_boss_s15_tesla_orb` (`6×8` khung `48×48`) + Ấn trận pháp lục giác 12 khía điện từ `sigil_s15.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp1` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `HỒ QUANG CUỘN CẢM TESLA` (`radial_3d` · `zigzag_bolt`)
  2. `TỤ ĐIỆN CAO ÁP ĐỊNH HƯỚNG` (`aerial_sphere_barrage` 4 cầu không trung · `homing`)
  3. `CỘT THU LÔI FARADAY GIÁNG SÉT` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `SÓNG ĐIỆN TỪ HỒI QUY LƯỠNG CỰC` (`radial_3d` · `boomerang`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG TIA PLASMA PHÓNG ĐIỆN 3D` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `TỪ TRƯỜNG HÚT XOÁY CỰC ÂM` (`vortex_pull_3d` kéo dọc `12.0` · `spiral_expand`)
  7. `LÔI CẦU CHỚP GIẬT PHÂN NHÁNH` (`aerial_sphere_barrage` 4 cầu · `split_cluster`)
  8. `ĐỘT KÍCH CHỚP SÉT SIÊU DẪN` (`aerial_blitz_dive` · `halt_and_snipe`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `MẠNG LƯỚI LỒNG FARADAY KHÓA TRỜI` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `PHÁO HỒ QUANG KÉP QUÉT TINH KHÔNG` (`laser_sweep_3d` · `zigzag_bolt`)
  11. `CƠN BÃO TỤ ĐIỆN NGÀN VÔN` (`aerial_sphere_barrage` 5 cầu · `pendulum_arc`)
  12. `THẨM PHÁN ĐIỆN TỪ VOLTARIS ĐẠI BÃO` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 lôi cầu · `zigzag_bolt`)

## 3. Chiến Lợi Phẩm Rớt Ra
- Thánh vật & nguyên liệu mở rộng Batch 02 (khai báo trong `CampaignRoster`): `relic_s15_voltaris_crown` × 1 · `relic_s15_arc_dynamo` × 1 · `relic_s15_storm_capacitor` × 1 · `relic_s15_tesla_codex` × 1 · `mat_fulgurite_ore` × 8 · `mat_prism_dust` × 8
- Chiến lợi phẩm lõi nền tảng:
  - [[item_bar_aether]] × 6
  - [[item_crystal_aether]] × 8

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_08_clockwork_citadel]]
- Mạch Boss Hành Trình Mở Rộng & Cơ Giới: [[boss_s14_steam_locomotive_leviathan]] · [[boss_s13_clockwork_colossus_automat]] · [[boss_s12_aetherion_eternal_architect]] · [[boss_e8_neon_cyber_mantis]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
