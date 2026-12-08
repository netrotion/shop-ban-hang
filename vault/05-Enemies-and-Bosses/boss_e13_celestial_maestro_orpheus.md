---
id: boss_e13_celestial_maestro_orpheus
entity_type: boss
name: Nhạc Trưởng Thiên Cầu Orpheus
boss_category: event
event_order: 13
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 7600
touch_damage: 39
move_speed: 8.0
hover_height: 2.3
summon_item: summon_e13_celestial_baton
drops:
- relic_e13_orpheus_laurel_crown
- relic_e13_golden_astral_lyre
- relic_e13_nebula_gramophone_horn
- relic_e13_starlight_tuning_fork
- relic_e13_celestial_orrery_stand
- relic_e13_symphony_score_lectern
- relic_e13_prism_bell_chime
- relic_e13_maestro_constellation_mask
- mat_orpheus_astral_chord
- mat_nebula_prism_shard
- mat_celestial_symphony_dust
- mat_harmonic_star_filament
- item_shard_solar
- item_crystal_aether
- item_bar_aether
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
- 5.4
- 5.4
hit_radius: 2.1
sheet: res://assets/creatures/boss_e13_celestial_maestro_orpheus
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_e13_astral_clef_bolt
sigil_tex: res://assets/vfx/boss_skills/sigil_e13.png
bgm_track: boss_empress
arena_domain: Nhà Hát Giao Hưởng Tinh Vân Thiên Cầu (Orpheus)
code_refs:
- tools/boss_batches/boss_batch_10.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp4.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Nhạc Trưởng Thiên Cầu Orpheus (`boss_e13_celestial_maestro_orpheus`)

> **Phân loại**: **Boss Sự Kiện Mở Rộng #E13** (Batch 10 — Đại Nhạc Trưởng Giao Hưởng Vũ Trụ, Đôi Cánh Khung Đàn Hạc Hoàng Kim & Nhịp Đếm Lăng Kính Thiên Cầu)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `7600 HP` · **Sát thương chạm**: `39` · **Tốc độ**: `8.0 m/s` · **Độ cao bay mặc định**: `2.3m` (`aerial_tempest` tự động bám độ cao lên tới `+8.0m` và vọt tới `+9.5m` khi thi triển tuyệt kỹ chống bay 3D!)  
> **Lãnh địa bầu trời**: `Nhà Hát Giao Hưởng Tinh Vân Thiên Cầu (Orpheus)` · **Nhạc nền**: `bgm_boss_empress.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Mặt Nạ Dạ Hội Bán Tinh Tú Sứ-Vàng, Đôi Mắt Lam Lăng Kính & Vòng Nguyệt Quế Chòm Sao Hoàng Kim**: Dung mạo quý tộc nghệ sĩ sứ ngà (`paladin_ivory`) đội **Mặt Nạ Dạ Hội Bán Tinh Tú** kết hợp giữa cánh vàng chạm nổi (`RELIEF_FLUTED_ARMOR`) và mảng sứ trắng bất đối xứng, để lộ đôi mắt **Lam Lăng Kính HDR** sắc lạnh nổi bật trên nền hốc mắt hắc diện sâu thẳm; ôm trọn mái tóc chải ngược ánh trăng là **Vòng Nguyệt Quế Chòm Sao Hoàng Kim** uốn hình chữ U cổ điển với 10 lá nguyệt quế vàng vút cao bao quanh **Tinh Thạch Ngôi Sao Vàng-Lam** giữa vầng trán, được tôn lên trước cổ áo opera đứng cao màu chàm đêm lót tím tinh vân (`RELIEF_BROCADE`) và khăn cổ cravat sứ trắng đính trâm sao.
- **Áo Đuôi Tôm Tinh Quang Chàm-Tím Viền Vàng, Trái Tim Nhịp Đếm Lăng Kính & Dải Ngũ Tuyến Phổ Nhạc Lơ Lửng**: Thân trên mặc áo đuôi tôm nhạc trưởng chàm đêm xẻ tà viền ve áo vàng ròng khoe gile tím tinh vân gắn hai hàng nút vàng cùng cầu vai tua vàng quý phái; chính giữa ngực đặt **Trái Tim Nhịp Đếm Lăng Kính** dạng khung tam giác hoàng kim ôm tinh thể lam lăng kính phát quang, vòng hòa âm tím hồng và **Kim Đánh Nhịp Hoàng Kim** lắc trái–phải theo từng khung hình; sau lưng lắp **Bộ Cộng Hưởng Đàn Lia & Song Nhánh Âm Thoa Hoàng Kim** giúp góc nhìn sau (`Y4`) và trên đỉnh (`TOP+28`) uy nghi tuyệt đối; phần thân dưới lơ lửng giữa **Vòng Dải Ngũ Tuyến Phổ Nhạc Hoàng Kim** 3 dòng kẻ quấn song dải sóng âm lam–tím cùng 4 nốt móc đơn phát quang xoay tròn.
- **Đôi Cánh Khung Đàn Hạc Hoàng Kim Căng Dây Tinh Quang & Song Nhạc Cụ Chỉ Huy**: Sau vai xòe rộng cặp **Cánh Khung Đàn Hạc Hoàng Kim** uốn chữ S thanh thoát (`RELIEF_FLUTED_ARMOR`), khung lưng chạm viền lông vũ vàng và đỉnh xoắn ốc đính ngọc cộng hưởng, căng dọc **7 Dây Đàn Tinh Quang HDR** đan xen sắc lam lăng kính và tím hồng tinh vân tạo khoảng hở xuyên thấu đặc trưng không thể nhầm lẫn; tay phải cầm **Đũa Chỉ Huy Hoàng Kim Đỉnh Sao** quấn dải sáng lam và đầu sao 4 cánh rực sáng; tay trái nâng **Đàn Lia Thiên Cầu Thu Nhỏ** lơ lửng ôm trọn **Quả Cầu Âm Hưởng Lăng Kính** xoay nhịp.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` giơ cao Đũa Chỉ Huy và Đàn Lia ngang hai vai giữ thông thoáng tuyệt đối khuôn mặt đeo mặt nạ & vòng nguyệt quế, triệu tập các **Quả Cầu Nốt Nhạc Lam-Tím** dẫn dòng hòa âm về Trái Tim Nhịp Đếm; `ATK:9` bung cực đại cặp **Cánh Đàn Hạc Hoàng Kim** thành hình chữ X đế vương đồng thời kích nổ **Vòng Siêu Tân Tinh Hợp Âm Lăng Kính** trước ngực; `ATK:10` nghiêng người vung chéo Đũa Chỉ Huy ngang tầm ngực giải phóng **Song Nguyệt Sóng Âm Lăng Kính** lam–tím–vàng rực rỡ; `ATK:11` nâng vút đôi đỉnh cánh đàn hạc lên trời phóng **Song Trụ Quang Âm Cao Trào Hoàng Kim – Tím Hồng** thẳng đứng xuyên tầng sao.
- **Đạn & Trận Pháp Độc Bản**: Thương Cộng Hưởng Khóa Sol Tinh Quang góc ngang chéo thân vàng ròng uốn cuộn **Khóa Sol Hoàng Kim – Tím Hồng** nổi bật cùng **3 Vòng Hào Quang Hòa Âm Lam Lăng Kính** chuyển động nhịp nhàng `vfx_boss_e13_astral_clef_bolt` (`6×8` khung `48×48`) + Ấn trận pháp **Đàn Lia Thiên Cầu 5 Dây & 8 Nốt Sao Quỹ Đạo** `sigil_e13.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp4` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `KHÓA SOL TINH QUANG PHÓNG LOẠT TRÊN TẦNG SAO` (`radial_3d` · `accel_lance`)
  2. `CÁNH ĐÀN HẠC HOÀNG KIM GẢY VÒNG HÒA ÂM HỒI VANG` (`radial_3d` · `boomerang`)
  3. `NGŨ TUYẾN PHỔ NHẠC DỰNG CỘT NỐT SAO XUYÊN ĐỈNH MÂY` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `NHẠC TRƯỞNG THIÊN CẦU VUNG ĐŨA LƯỚT SÓNG NHỊP TRÊN KHÔNG` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `CHÙM QUANG ÂM ĐÀN THỤ CẦM QUÉT RẠCH DẢI NGÂN HÀ` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `TRÁI TIM NHỊP ĐẾM LĂNG KÍNH HÚT XOÁY CỘNG HƯỞNG TẦNG KHÔNG` (`vortex_pull_3d` kéo dọc `14.8` · `spiral_expand`)
  7. `QUẢ CẦU ÂM HƯỞNG ĐÀN LIA NỔ MẢNH HỢP ÂM ĐỈNH TRỜI` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `ĐŨA CHỈ HUY CHÒM SAO QUẤT SÓNG TẦN SỐ ZICZAC` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `DẤU LẶNG VĨNH HẰNG NGƯNG ĐỌNG NHỊP PHÁCH KHÔNG GIAN` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `SONG TRỤ CAO TRÀO HOÀNG KIM TÍM HỒNG QUÉT SẠCH VÒM SAO` (`laser_sweep_3d` · `homing`)
  11. `VƯƠNG MIỆN NGUYỆT QUẾ CHÒM SAO KHÓA TÂM BẮN TỈA HỢP XƯỚNG` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `NHẠC TRƯỞNG THIÊN CẦU ORPHEUS — ĐẠI HỢP XƯỚNG TINH TÚ HỦY DIỆT THIÊN HÀ` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 16 thương khóa Sol phân mảnh · `split_cluster`)

## 3. Vật Phẩm Triệu Hồi & Chiến Lợi Phẩm Rớt Ra
- **2 Vật phẩm triệu hồi Boss E13 (Batch 10)**:
  - [[summon_e13_celestial_baton]] — *Đũa Chỉ Huy Thiên Cầu Triệu Hồi Orpheus*
  - [[summon_e13_astral_metronome]] — *Máy Đánh Nhịp Tinh Vân Thức Tỉnh*
- **8 Thánh vật độc bản rớt từ E13 Orpheus (Batch 10 · khai báo trong `CampaignRoster`)**:
  - [[relic_e13_orpheus_laurel_crown]] × 1 · [[relic_e13_golden_astral_lyre]] × 1 · [[relic_e13_nebula_gramophone_horn]] × 1 · [[relic_e13_starlight_tuning_fork]] × 1
  - [[relic_e13_celestial_orrery_stand]] × 1 · [[relic_e13_symphony_score_lectern]] × 1 · [[relic_e13_prism_bell_chime]] × 1 · [[relic_e13_maestro_constellation_mask]] × 1
- **4 Nguyên liệu thô đặc trưng từ Boss E13 Orpheus (Batch 10)**:
  - [[mat_orpheus_astral_chord]] × 8 · [[mat_nebula_prism_shard]] × 8 · [[mat_celestial_symphony_dust]] × 8 · [[mat_harmonic_star_filament]] × 8
- **4 Nguyên liệu lõi nền tảng rớt thêm**:
  - [[item_shard_solar]] × 10
  - [[item_crystal_aether]] × 10
  - [[item_bar_aether]] × 8
  - [[item_crystal_heart]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_05_aether_crystal_grotto]] · [[dungeon_11_solar_lunar_sanctum]] · [[dungeon_12_throne_of_eternity]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Sự Kiện Mở Rộng & Giao Hưởng Tinh Tú / Lăng Kính: [[boss_s21_storm_dragon_zephyrus]] · [[boss_e12_crimson_count_nosferatu]] · [[boss_e5_seraphina_prism_empress]] · [[boss_s11_eclipse_archbishop_solaris]] · [[boss_s12_aetherion_eternal_architect]] · [[boss_e2_bloodmoon_jester]]
- Hệ thống & trang bị liên kết: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[harp_celestial_symphony]] · [[vfx_boss_defeat_nova]]
