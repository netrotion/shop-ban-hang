---
id: boss_s21_storm_dragon_zephyrus
entity_type: boss
name: Thiên Long Bão Tố Zephyrus
boss_category: story
story_order: 21
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 7200
touch_damage: 38
move_speed: 7.8
hover_height: 2.2
summon_item: summon_s21_tempest_horn
drops:
- relic_s21_zephyrus_storm_crown
- relic_s21_skyship_golden_helm
- relic_s21_cyclone_dragon_heart
- relic_s21_tempest_weathervane
- relic_s21_cloud_anchor_crest
- relic_s21_aether_anemometer
- relic_s21_thunder_wing_emblem
- relic_s21_sky_chart_scroll
- mat_zephyrus_storm_scale
- mat_cyclone_feather_plume
- mat_lightning_fulgurite_core
- mat_tempest_gale_essence
- item_bar_aether
- item_crystal_aether
- item_gear_chrono
- item_shard_solar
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
- 5.4
- 5.4
hit_radius: 2.1
sheet: res://assets/creatures/boss_s21_storm_dragon_zephyrus
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s21_tempest_harpoon
sigil_tex: res://assets/vfx/boss_skills/sigil_s21.png
bgm_track: boss_wild_hive
arena_domain: Biển Mây Đại Cuồng Phong Không Hạm (Zephyrus)
code_refs:
- tools/boss_batches/boss_batch_09.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp4.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Thiên Long Bão Tố Zephyrus (`boss_s21_storm_dragon_zephyrus`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S21** (Batch 09 — Thiên Long Thiết Giáp Không Hạm Đồng Thau, Đôi Cánh Buồm Tua-Bin Aether & Lốc Xoáy Mây Sấm)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `7200 HP` · **Sát thương chạm**: `38` · **Tốc độ**: `7.8 m/s` · **Độ cao bay mặc định**: `2.2m` (`aerial_tempest` tự động bám độ cao lên tới `+8.0m` và vọt tới `+9.5m` khi thi triển tuyệt kỹ chống bay 3D!)  
> **Lãnh địa bầu trời**: `Biển Mây Đại Cuồng Phong Không Hạm (Zephyrus)` · **Nhạc nền**: `bgm_boss_wild_hive.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Đầu Rồng Vương Miện Mào Đồng Thau Không Hạm & Đôi Mắt Sấm Hổ Phách**: Cổ rồng uốn lượn chữ S phủ vảy lam ngọc (`RELIEF_SCALES`) gắn giáp cổ họng đồng thau và vây sống lưng xanh cobalt nâng đỡ đầu rồng có mõm bọc giáp mũi tàu đồng thau nhọn vút; đôi mắt xếch hổ phách HDR rực lửa ẩn sâu trong hốc mắt thép tối tạo độ tương phản sắc lẹm, cặp sừng rồng ngà thép uốn cong bọc khoen đồng thau ôm lấy **Vương Miện Mào Đồng Thau Không Hạm** 4 mũi giáo đính tinh thể bão lam điện giữa trán và hàm răng nanh sắc nhọn mở rộng gầm vang.
- **Thân Rồng Vảy Lam Ngọc Cuộn Trên Lốc Mây Vàng-Lam & Trái Tim La Bàn Bão Tố**: Thân giáp ức đồng thau xẻ rãnh (`RELIEF_FLUTED_ARMOR`) nổi bật với **Trái Tim La Bàn Bão Tố** 8 cánh bằng đồng thau – xanh cobalt đặt nhô cao trước ngực ôm tinh thể hổ phách phát quang & vòng năng lượng lam điện; phía lưng lắp bộ **Khoang Tua-Bin Khí Động & Song Ống Xả Đồng Thau** hầm hố; thân dưới uốn lượn dạng rồng rắn bọc khoen đồng kết thúc bằng bánh lái đuôi không hạm chẻ tia sét, cuộn xoáy trên **Vòi Rồng Mây Tích Điện** quấn đôi dải bão vàng-lam.
- **Đôi Cánh Rồng Cánh Buồm Khung Đồng Thau Gắn Tua-Bin Xoay & Song Trảo Gió Thiết Giáp**: Sau vai sải rộng cặp **Cánh Buồm Rồng Khung Đồng Thau** căng màng vải buồm không hạm màu kem vàng (`RELIEF_BROCADE`) viền mép xanh cobalt, dọc sống cánh gắn **4 Tua-Bin Aether Thu Nhỏ** có cánh quạt thép xoay nhịp nhàng theo từng khung hình kèm các tia sét lam điện ziczac phóng giật giữa khớp cánh; hai chi trước phủ găng đồng thau gắn vây gió và bộ 3 vuốt bạc xé gió sắc lẹm.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` rướn cổ rồng kiêu hãnh giữ thông thoáng tuyệt đối khuôn mặt & vương miện đồng thau, giương rộng đôi cánh buồm tua-bin tụ **Song Cầu Sấm Lam-Hổ Phách** tại hai đầu cánh dẫn sét vào tim la bàn; `ATK:9` bung cực đại đôi cánh sấm sét thành hình chữ X khổng lồ đồng thời kích nổ **Siêu Tân Tinh La Bàn Cuồng Phong** 8 tia trước ngực; `ATK:10` lao đầu rồng mở rộng hàm cùng song trảo gió chém tung **Song Nguyệt Đao Cuồng Phong Điện** quét ngang tầm thấp-giữa; `ATK:11` cuộn thân vút thẳng lên trời gập cao đôi cánh tua-bin khai hỏa **Song Thương Sấm Sét Thẳng Đứng** chọc thủng tầng mây.
- **Đạn & Trận Pháp Độc Bản**: Lao Móc Sấm Sét Không Hạm góc ngang chéo thân đồng thau – lam ngọc hai ngạnh móc rộng quấn **3 Vòng Lốc Gió Lam Điện** xoay tròn quanh thân `vfx_boss_s21_tempest_harpoon` (`6×8` khung `48×48`) + Ấn trận pháp **La Bàn Hoa Gió 8 Hướng & Lốc Xoáy Cuồng Phong** `sigil_s21.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp4` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `LAO MÓC SẤM SÉT KHÔNG HẠM PHÓNG LOẠT TRÊN CAO` (`radial_3d` · `accel_lance`)
  2. `CÁNH BUỒM ĐỒNG THAU QUẠT LỐC CUỒNG PHONG HỒI XOÁY` (`radial_3d` · `boomerang`)
  3. `VÒI RỒNG MÂY SẤM TRỒI XOÁY XUYÊN TẦNG MÂY` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `THIÊN LONG BÃO TỐ LƯỚT GIÓ BỔ NHÀO XÉ MÂY` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG LÔI TUA-BIN CÁNH QUÉT CHÁY VÒM MÂY XANH` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `TRÁI TIM LA BÀN BÃO TỐ HÚT XOÁY KHÍ LƯU KHÔNG TRUNG` (`vortex_pull_3d` kéo dọc `14.5` · `spiral_expand`)
  7. `QUẢ CẦU SẤM HỔ PHÁCH NỔ MẢNH CHỚP LAM ĐỈNH TRỜI` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `HÀM RỒNG ĐỒNG THAU PHÓNG LƯỠI LIỀM BÃO ĐIỆN ZICZAC` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `MẮT BÃO BÁT PHƯƠNG NGƯNG ĐỌNG ÁP SUẤT KHÔNG TRUNG` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `SONG THƯƠNG SẤM TUA-BIN ĐỒNG THAU QUÉT SẠCH VÒM TRỜI` (`laser_sweep_3d` · `homing`)
  11. `HẢI ĐỒ LÔI ĐÌNH KHÓA TÂM BẮN TỈA TẦNG BÌNH LƯU` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `THIÊN LONG BÃO TỐ ZEPHYRUS — ĐẠI CUỒNG PHONG SẤM SÉT HỦY DIỆT BẦU TRỜI` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 16 lao móc sấm sét phân mảnh · `split_cluster`)

## 3. Vật Phẩm Triệu Hồi & Chiến Lợi Phẩm Rớt Ra
- **2 Vật phẩm triệu hồi Boss S21 (Batch 09)**:
  - [[summon_s21_tempest_horn]] — *Tù Và Gọi Bão Thiên Long Zephyrus*
  - [[summon_s21_skyship_beacon]] — *Đèn Hải Đăng Không Hạm Khiêu Chiến*
- **8 Thánh vật độc bản rớt từ S21 Zephyrus (Batch 09 · khai báo trong `CampaignRoster`)**:
  - [[relic_s21_zephyrus_storm_crown]] × 1 · [[relic_s21_skyship_golden_helm]] × 1 · [[relic_s21_cyclone_dragon_heart]] × 1 · [[relic_s21_tempest_weathervane]] × 1
  - [[relic_s21_cloud_anchor_crest]] × 1 · [[relic_s21_aether_anemometer]] × 1 · [[relic_s21_thunder_wing_emblem]] × 1 · [[relic_s21_sky_chart_scroll]] × 1
- **4 Nguyên liệu thô đặc trưng từ Boss S21 Zephyrus (Batch 09)**:
  - [[mat_zephyrus_storm_scale]] × 8 · [[mat_cyclone_feather_plume]] × 8 · [[mat_lightning_fulgurite_core]] × 8 · [[mat_tempest_gale_essence]] × 8
- **4 Nguyên liệu lõi nền tảng rớt thêm**:
  - [[item_bar_aether]] × 8
  - [[item_crystal_aether]] × 10
  - [[item_gear_chrono]] × 8
  - [[item_shard_solar]] × 8

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_08_clockwork_citadel]] · [[dungeon_12_throne_of_eternity]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Hành Trình Mở Rộng & Bão Tố Không Hạm / Thiên Long: [[boss_s20_solar_obelisk_amunra]] · [[boss_e12_crimson_count_nosferatu]] · [[boss_e3_sky_galleon_tempest]] · [[boss_s16_frost_wyvern_borealis]] · [[boss_s15_tesla_archon_voltaris]] · [[boss_s12_aetherion_eternal_architect]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
