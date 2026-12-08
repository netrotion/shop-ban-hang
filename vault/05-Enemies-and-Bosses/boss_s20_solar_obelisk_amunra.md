---
id: boss_s20_solar_obelisk_amunra
entity_type: boss
name: Cự Tháp Thái Dương Amun-Ra
boss_category: story
story_order: 20
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 6500
touch_damage: 37
move_speed: 6.8
hover_height: 1.8
drops:
- mat_amunra_sunstone_shard
- mat_pharaoh_scarab_shell
- mat_mirage_sand_glass
- mat_obelisk_solar_filament
- item_shard_solar
- item_bar_aether
- item_crystal_aether
- item_gear_chrono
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
- 5.3
- 5.3
hit_radius: 2.05
sheet: res://assets/creatures/boss_s20_solar_obelisk_amunra
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s20_solar_ankh_lance
sigil_tex: res://assets/vfx/boss_skills/sigil_s20.png
bgm_track: boss_empress
arena_domain: Thánh Điện Cự Tháp Thái Dương (Amun-Ra)
code_refs:
- tools/boss_batches/boss_batch_07.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp3.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Cự Tháp Thái Dương Amun-Ra (`boss_s20_solar_obelisk_amunra`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S20** (Batch 07 — Cự Tháp Thần Khí Pharaoh Sa Thạch Hoàng Kim & Lò Phản Ứng Bọ Hung Có Cánh)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `6500 HP` · **Sát thương chạm**: `37` · **Tốc độ**: `6.8 m/s` · **Độ cao bay mặc định**: `1.8m` (`aerial_tempest` tự động bám độ cao lên tới `+7.8m` và vọt tới `+9.5m` khi thi triển tuyệt kỹ chống bay 3D!)  
> **Lãnh địa bầu trời**: `Thánh Điện Cự Tháp Thái Dương (Amun-Ra)` · **Nhạc nền**: `bgm_boss_empress.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Mặt Nạ Pharaoh Hoàng Kim, Khăn Trùm Nemes Sọc Lam-Vàng, Rắn Vương Uraeus & Đĩa Mặt Trời Rực Cháy**: Đỉnh thân cự tháp mang khuôn mặt nạ tử thần Pharaoh bằng vàng ròng nổi trên nền hắc diện sâu với đôi mắt hạnh nhân ngọc lam HDR sắc lạnh và bộ râu nghi lễ sọc vàng-lam; ôm hai bên đầu là cặp cánh khăn trùm **Nemes** xòe rộng điêu khắc sọc ngang xanh Lapis – vàng ròng (`RELIEF_NEMES_STRIPES`) cùng dải lụa rủ trước ngực và đuôi khăn phía sau; trên trán vươn **Rắn Hổ Mang Vương Uraeus** mạ vàng mang mắt ngọc lam canh giữ **Đĩa Mặt Trời Thái Dương** rực cháy hổ phách-vàng giữa cặp sừng vàng uốn cong.
- **Thân Cự Tháp Sa Thạch Khắc Chữ Tượng Hình & Trái Tim Bọ Hung Có Cánh**: Thân khối kiến trúc sa thạch vàng (`RELIEF_VORONOI_BASALT`) gia cố bốn sống trụ vàng góc và vòng cổ hoàng gia Usekh 3 tầng vàng – Lapis – ngọc lam, mặt sườn khắc cột chữ tượng hình phát quang ngọc lam-hổ phách, mặt lưng đắp phù điêu **Thập Tự Ankh Thái Dương** và lơ lửng trên mũi kim tự tháp ngược phía trên vòng lơ lửng ngọc lam xoay tròn; chính giữa lồng ngực đặt **Lò Phản Ứng Bọ Hung Có Cánh Hoàng Kim** ôm tinh thể mặt trời rực cháy.
- **4 Trụ Đá Obelisk Lơ Lửng Bọc Vàng & Chóp Kim Tự Tháp**: Bốn trụ tháp con sa thạch khắc chữ tượng hình ngọc lam, đội chóp **Pyramidion** vàng ròng gắn tinh thể thái dương lơ lửng quay quanh hai sườn thân đóng vai trò tứ chi pháo lăng kính cơ động.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` xòe cao 4 trụ Obelisk sang hai bên truyền tia năng lượng hổ phách-ngọc lam nạp vào vòng ấn ngực (giữ hoàn toàn thông thoáng mặt nạ Pharaoh & Đĩa Mặt Trời!); `ATK:9` bung mạnh 4 trụ thành hình chữ X đế vương để Lò Phản Ứng Bọ Hung bùng nổ song vòng bát giác siêu tân tinh; `ATK:10` đẩy đôi trụ trên chĩa thẳng về trước phóng làn sóng lưỡi liềm lăng kính thái dương vàng-ngọc lam quét ngang tầm thấp-giữa; `ATK:11` giật lùi thủ thế với cặp trụ dưới che trước sườn trong khi đôi trụ trên chúc chéo lên trời xả đôi cột tia lăng kính.
- **Đạn & Trận Pháp Độc Bản**: Thương Ankh Thái Dương góc ngang chéo với vòng Ankh ngọc lam, thanh ngang đĩa mặt trời và đôi cánh lửa vàng-ngọc lam `vfx_boss_s20_solar_ankh_lance` (`6×8` khung `48×48`) + Ấn trận pháp Kim Tự Tháp – Con Mắt Thần Ra 12 tia thái dương `sigil_s20.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp3` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `THƯƠNG ANKH THÁI DƯƠNG PHÓNG LOẠT` (`radial_3d` · `accel_lance`)
  2. `TỨ TRỤ ĐÁ SA THẠCH QUÉT VÒNG HỒI QUANG` (`radial_3d` · `boomerang`)
  3. `CỘT THÁP CHỮ TƯỢNG HÌNH TRỒI XUYÊN ĐỈNH MÂY` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `CỰ THÁP PHARAOH LƯỚT ÁNH NẮNG BỔ NHÀO` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG LỰC ĐĨA MẶT TRỜI QUÉT CHÁY VÒM TRỜI` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `LÕI BỌ HUNG CÓ CÁNH HÚT XOÁY KHÍ QUYỂN` (`vortex_pull_3d` kéo dọc `13.8` · `spiral_expand`)
  7. `NHẬT CẦU NGỌC LAM NỔ MẢNH KHÔNG TRUNG` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `RẮN VƯƠNG MÃO VÀNG LAO XUYÊN TẦNG NẮNG` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `ẤN TRẬN KIM TỰ THÁP NGƯNG ĐỌNG KHÔNG TRUNG` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `SONG LĂNG KÍNH THÁI DƯƠNG QUÉT SẠCH THIÊN ĐỈNH` (`laser_sweep_3d` · `homing`)
  11. `CHÙM ĐỈNH THÁP VÀNG KHÓA TÂM BẮN TỈA TRÊN CAO` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `THIÊN CỰ THÁP AMUN-RA — THÁI DƯƠNG TẬN DIỆT BẦU TRỜI` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 16 thương Ankh phân mảnh · `split_cluster`)

## 3. Vật Phẩm Triệu Hồi & Chiến Lợi Phẩm Rớt Ra
- **2 Vật phẩm triệu hồi Boss S20 (Batch 07)**:
  - [[summon_s20_solar_ankh]] — *Thập Tự Ankh Triệu Hồi Amun-Ra*
  - [[summon_s20_pharaoh_scarab]] — *Bọ Hung Vàng Thức Tỉnh Cự Tháp*
- **8 Thánh vật độc bản rớt từ S20 Amun-Ra (Batch 07 · khai báo trong `CampaignRoster`)**:
  - [[relic_s20_amunra_sun_crown]] × 1 · [[relic_s20_obelisk_capstone]] × 1 · [[relic_s20_scarab_royal_seal]] × 1 · [[relic_s20_eye_of_ra_tablet]] × 1
  - [[relic_s20_solar_chariot_wheel]] × 1 · [[relic_s20_mirage_sphinx_idol]] × 1 · [[relic_s20_desert_sundial_disc]] × 1 · [[relic_s20_pharaoh_canopic_urn]] × 1
- **4 Nguyên liệu thô đặc trưng từ Boss S20 Amun-Ra (Batch 07)**:
  - [[mat_amunra_sunstone_shard]] × 8 · [[mat_pharaoh_scarab_shell]] × 8 · [[mat_mirage_sand_glass]] × 8 · [[mat_obelisk_solar_filament]] × 8
- **4 Nguyên liệu lõi nền tảng rớt thêm**:
  - [[item_shard_solar]] × 8
  - [[item_bar_aether]] × 8
  - [[item_crystal_aether]] × 10
  - [[item_gear_chrono]] × 6

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_11_solar_lunar_sanctum]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Hành Trình Mở Rộng & Vương Triều Sa Mạc Thái Dương: [[boss_s19_abyssal_kraken_charybdis]] · [[boss_e4_mirage_sand_sphinx]] · [[boss_s11_eclipse_archbishop_solaris]] · [[boss_s18_plague_alchemist_morbus]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
