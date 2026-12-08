---
id: boss_e14_grand_inquisitor_luxion
entity_type: boss
name: Đại Thẩm Phán Ánh Sáng Luxion
boss_category: event
event_order: 14
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 8500
touch_damage: 41
move_speed: 8.2
hover_height: 2.4
summon_item: summon_e14_radiant_seal
drops:
- relic_e14_luxion_halo_crown
- relic_e14_cathedral_aegis_crest
- relic_e14_seraphic_gavel_head
- relic_e14_radiant_rose_medallion
- relic_e14_templar_vow_codex
- relic_e14_inquisitor_torch_censer
- relic_e14_golden_judgment_bell
- relic_e14_seraph_wing_reliquary
- mat_luxion_radiant_crystal
- mat_seraph_gilded_feather
- mat_inquisitor_halo_shard
- mat_sanctuary_light_essence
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
sheet: res://assets/creatures/boss_e14_grand_inquisitor_luxion
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_e14_radiant_judgement_cross
sigil_tex: res://assets/vfx/boss_skills/sigil_e14.png
bgm_track: boss_empress
arena_domain: Thánh Đường Ánh Sáng Thiên Đỉnh (Luxion)
code_refs:
- tools/boss_batches/boss_batch_12.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp5.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Đại Thẩm Phán Ánh Sáng Luxion (`boss_e14_grand_inquisitor_luxion`)

> **Phân loại**: **Boss Sự Kiện Mở Rộng #E14** (Batch 12 — Đại Tổng Lãnh Thiên Sứ Thẩm Phán Thánh Đường, Vương Miện Hào Quang Nhật Luân Có Nan, Lục Dực Khiên Cơ Khí Ngà-Vàng & Lõi Cửa Sổ Hoa Hồng Thánh Đường · Mở màn Pack 10 `BossSkillsExp5` với Boss #37)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `8500 HP` · **Sát thương chạm**: `41` · **Tốc độ**: `8.2 m/s` · **Độ cao bay mặc định**: `2.4m` (`aerial_tempest` tự động bám độ cao lên tới `+8.0m` và vọt tới `+9.5m` khi thi triển tuyệt kỹ chống bay 3D!)  
> **Lãnh địa bầu trời**: `Thánh Đường Ánh Sáng Thiên Đỉnh (Luxion)` · **Nhạc nền**: `bgm_boss_empress.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Đại Mũ Giáp Hiệp Sĩ Có Cánh Mạ Vàng, Đôi Mắt Khe Giáp Lam Ngọc & Vương Miện Hào Quang Nhật Luân**: Khôi giáp đầu mang dáng dấp **Đại Mũ Giáp Hiệp Sĩ Thánh Đường** tạc từ đá cẩm thạch ngà (`paladin_ivory`, `RELIEF_FLUTED_ARMOR`) nẹp khung thập tự vàng đánh xước (`gold`) cùng đôi cánh nhỏ mạ vàng vút lên từ hai bên thái dương; bên trong khe kính obsidian chàm tối mực (`obsidian`) rực sáng cặp **Nhãn Quang Lam Ngọc HDR** `(56,204,255)` uy nghiêm; nổi bật phía sau đỉnh mũ là **Vương Miện Hào Quang Nhật Luân Có Nan** lơ lửng vòng tròn vàng kép gắn 12 tia hào quang mặt trời hổ phách `(255,206,56)` và lam ngọc đan xen thông thoáng 100% ở mọi góc quay.
- **Giáp Phiến Thánh Đường Cẩm Thạch Ngà – Vàng, Lõi Cửa Sổ Hoa Hồng Quang Minh & Vòng Hào Quang Chữ Thập Maltese**: Giáp ngực chiến thần đồ sộ chế tác từ giáp phiến cẩm thạch ngà chạm rãnh kết hợp áo choàng lễ phục xanh chàm hoàng gia (`chrono_navy`, `RELIEF_BROCADE`, tuyệt đối không phát quang) và cầu vai vòm thánh đường nẹp vàng; chính giữa ngực khảm **Lõi Aegis Cửa Sổ Hoa Hồng Thánh Đường** với khung nan vòm tròn bằng vàng ôm 8 cánh kính màu lam ngọc – vàng hổ phách phát quang xoay quanh viên ngọc tim quang học đa diện; sau lưng trang bị trụ chống thánh đường vàng và cửa sổ hoa hồng hậu điện cho góc nhìn `Y4`/`TOP+28`; đôi chân giáp trụ lơ lửng uy nghi bên trên **Vòng Hào Quang Chữ Thập Maltese Xoay Tròn** gắn 4 nhánh chữ thập xòe vàng-ngà và song vòng quang lượng tử lam–vàng.
- **Lục Dực Khiên Cơ Khí Ngà-Vàng Thiên Sứ & Song Thánh Khí Thẩm Phán**: Sau lưng xòe rộng **6 Cánh Khiên Cơ Khí Thiên Sứ Xếp 3 Tầng** (2 cánh vòm trên, 2 cánh đại phiến giữa, 2 cánh hộ vệ dưới — tạo tác hoàn toàn từ khung giáp phiến ngà-vàng, khớp pít-tông đồng cổ và **các hàng lông kiếm kim loại mạ vàng xen kẽ thanh lăng kính quang tử lam ngọc HDR**, tuyệt đối không dùng vải phát sáng!); tay phải nắm **Thập Tự Thương-Kích Phán Quyết** sừng sững thân thép bạc nẹp vàng, lưỡi thương mặt trời vàng rực và lưỡi rìu cánh thánh đường viền quang lam; tay trái nâng **Đại Khiên Quang Ảnh Thánh Kỵ Sĩ** khung vòm ngà-vàng chiếu mạng lưới phòng hộ lam ngọc khắc **Thập Tự Maltese Hoàng Kim** rực rỡ.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` giơ rộng Thập Tự Thương-Kích và Đại Khiên Quang Ảnh sang hai bên vai giữ thông thoáng tuyệt đối Đại Mũ Giáp Có Cánh & Vương Miện Hào Quang, triệu tập **Song Cầu Thẩm Phán Vàng-Lam** dẫn dòng quang năng về Lõi Hoa Hồng giữa ngực; `ATK:9` bung cực đại toàn bộ **Lục Dực Khiên Cơ Khí** thành chùm hào quang thiên sứ rực rỡ đồng thời kích nổ **Siêu Tân Tinh Aegis Cửa Sổ Hoa Hồng** trước ngực; `ATK:10` lao chồm về phía trước quét chéo Thập Tự Thương giải phóng **Song Nguyệt Thập Tự Trảm Vàng-Lam** uy lực dưới tầm mặt nạ; `ATK:11` nâng vút đôi cánh khiên tầng trên hướng thẳng lên trời khai hỏa **Song Trụ Nhật Quang Thánh Đường** dựng đứng xuyên tầng mây.
- **Đạn & Trận Pháp Độc Bản**: Thập Tự Thương Maltese Quang Minh góc rộng 4 nhánh cẩm thạch ngà – vàng rực vút mũi thương mặt trời quấn **Song Vòng Hào Quang Quang Tử Lam Ngọc** xoay nhịp `vfx_boss_e14_radiant_judgement_cross` (`6×8` khung `48×48`) + Ấn trận pháp **Thập Tự Maltese Thánh Đường & 8 Tia Nhật Quang Lam-Vàng** `sigil_e14.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp5` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `THẬP TỰ THƯƠNG PHÁN QUYẾT PHÓNG LOẠT TRÊN TẦNG MÂY` (`radial_3d` · `accel_lance`)
  2. `LỤC DỰC KHIÊN CƠ KHÍ QUẠT VÒNG THÁNH QUANG HỒI CHUYỂN` (`radial_3d` · `boomerang`)
  3. `VÒNG HÀO QUANG MALTESE DỰNG TRỤ NẮNG THÁNH ĐƯỜNG XUYÊN TRỜI` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `ĐẠI THẨM PHÁN THIÊN SỨ LƯỚT CÁNH BỔ THƯƠNG PHÁN XỬ` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG LỰC HOA HỒNG THÁNH ĐƯỜNG QUÉT RỰC VÒM TRỜI XANH` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `ĐẠI KHIÊN QUANG ẢNH HIỆP SĨ HÚT XOÁY ÁNH SÁNG TẦNG KHÔNG` (`vortex_pull_3d` kéo dọc `15.2` · `spiral_expand`)
  7. `SONG CẦU THẨM PHÁN LAM KIM NỔ MẢNH LĂNG KÍNH ĐỈNH MÂY` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `KÍCH THƯƠNG THIÊN ĐƯỜNG CHÉM CHÉO SÓNG THẬP TỰ ZICZAC` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `THÁNH LỆNH CỔ ĐẠI NGƯNG ĐỌNG TỘI LỖI GIỮA KHÔNG GIAN` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `SONG TRỤ NHẬT QUANG THÁNH ĐƯỜNG QUÉT SẠCH VÒM THIÊN ĐỈNH` (`laser_sweep_3d` · `homing`)
  11. `VƯƠNG MIỆN HÀO QUANG NHẬT LUÂN KHÓA TÂM BẮN TỈA TẦNG CAO` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `ĐẠI THẨM PHÁN ÁNH SÁNG LUXION — ĐẠI PHÁN QUYẾT THÁNH ĐƯỜNG THIÊU RỤI THIÊN KHÔNG` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 16 thập tự thương phán quyết phân mảnh · `split_cluster`)

## 3. Vật Phẩm Triệu Hồi & Chiến Lợi Phẩm Rớt Ra
- **2 Vật phẩm triệu hồi Boss E14 (Batch 12)**:
  - [[summon_e14_radiant_seal]] — *Thánh Ấn Thẩm Phán Triệu Hồi Luxion*
  - [[summon_e14_inquisitor_scales]] — *Cán Cân Quang Minh Thức Tỉnh Thẩm Phán*
- **8 Thánh vật độc bản rớt từ E14 Luxion (Batch 12 · khai báo trong `CampaignRoster`)**:
  - [[relic_e14_luxion_halo_crown]] × 1 · [[relic_e14_cathedral_aegis_crest]] × 1 · [[relic_e14_seraphic_gavel_head]] × 1 · [[relic_e14_radiant_rose_medallion]] × 1
  - [[relic_e14_templar_vow_codex]] × 1 · [[relic_e14_inquisitor_torch_censer]] × 1 · [[relic_e14_golden_judgment_bell]] × 1 · [[relic_e14_seraph_wing_reliquary]] × 1
- **4 Nguyên liệu thô đặc trưng từ Boss E14 Luxion (Batch 12)**:
  - [[mat_luxion_radiant_crystal]] × 8 · [[mat_seraph_gilded_feather]] × 8 · [[mat_inquisitor_halo_shard]] × 8 · [[mat_sanctuary_light_essence]] × 8
- **4 Nguyên liệu lõi nền tảng rớt thêm**:
  - [[item_shard_solar]] × 12
  - [[item_crystal_aether]] × 10
  - [[item_bar_aether]] × 8
  - [[item_crystal_heart]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_05_aether_crystal_grotto]] · [[dungeon_11_solar_lunar_sanctum]] · [[dungeon_12_throne_of_eternity]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Sự Kiện Mở Rộng & Thánh Quang / Thiên Sứ / Thái Dương: [[boss_s22_necro_lich_malphas]] · [[boss_e13_celestial_maestro_orpheus]] · [[boss_s20_solar_obelisk_amunra]] · [[boss_e9_glacial_valkyrie_skadi]] · [[boss_e5_seraphina_prism_empress]] · [[boss_s11_eclipse_archbishop_solaris]] · [[boss_s12_aetherion_eternal_architect]]
- Hệ thống & trang bị liên kết: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[acc_paladin_aegis]] · [[hammer_sun_paladin]] · [[vfx_boss_defeat_nova]]
