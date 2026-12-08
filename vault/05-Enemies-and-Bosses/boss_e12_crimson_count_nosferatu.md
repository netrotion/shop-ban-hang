---
id: boss_e12_crimson_count_nosferatu
entity_type: boss
name: Bá Tước Huyết Nguyệt Nosferatu
boss_category: event
event_order: 12
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 6800
touch_damage: 38
move_speed: 7.6
hover_height: 2.0
summon_item: summon_e12_crimson_goblet
drops:
- relic_e12_nosferatu_blood_crown
- relic_e12_crimson_organ_core
- relic_e12_vampire_fang_signet
- relic_e12_bloodmoon_stained_rose
- relic_e12_gothic_bat_candelabra
- relic_e12_obsidian_coffin_crest
- relic_e12_scarlet_velvet_medallion
- relic_e12_nosferatu_blood_mirror
- mat_nosferatu_blood_crystal
- mat_vampire_bat_membrane
- mat_gothic_silver_filigree
- mat_crimson_nocturne_essence
- item_soul_ectoplasm
- item_bar_aether
- item_core_crimson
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
- 5.3
- 5.3
hit_radius: 2.05
sheet: res://assets/creatures/boss_e12_crimson_count_nosferatu
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_e12_blood_fang_blade
sigil_tex: res://assets/vfx/boss_skills/sigil_e12.png
bgm_track: boss_crypt
arena_domain: Lâu Đài Huyết Nguyệt Đại Phong Cầm (Nosferatu)
code_refs:
- tools/boss_batches/boss_batch_08.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp4.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Bá Tước Huyết Nguyệt Nosferatu (`boss_e12_crimson_count_nosferatu`)

> **Phân loại**: **Boss Sự Kiện Mở Rộng #E12** (Batch 08 — Lãnh Chúa Ma Cà Rồng Quý Tộc Gothic, Đại Phong Cầm Thánh Đường & Đôi Cánh Dơi Hồng Kim)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `6800 HP` · **Sát thương chạm**: `38` · **Tốc độ**: `7.6 m/s` · **Độ cao bay mặc định**: `2.0m` (`aerial_tempest` tự động bám độ cao lên tới `+8.0m` và vọt tới `+9.5m` khi thi triển tuyệt kỹ chống bay 3D!)  
> **Lãnh địa bầu trời**: `Lâu Đài Huyết Nguyệt Đại Phong Cầm (Nosferatu)` · **Nhạc nền**: `bgm_boss_crypt.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Dung Mạo Quý Tộc Bạch Thạch, Vương Miện Diadem Huyết Ngọc & Cổ Áo Choàng Baroque Cao Vút**: Đầu ma cà rồng quý tộc da bạch thạch sắc lạnh với đôi tai nhọn, mái tóc đen thép vuốt ngược chữ V (widow's peak), đôi mắt xếch đỏ rực HDR ẩn trong hốc mày tối và cặp răng nanh trắng sắc nhọn; trên trán đội **Vương Miện Gothic Diadem** bằng bạc đen – hồng kim mang 7 mũi tháp nhọn ôm viên **Huyết Ngọc Ruby** rực sáng, được tôn lên giữa cổ áo choàng Dracula baroque hắc diện lót nhung đỏ thẫm (`RELIEF_BROCADE`) viền chỉ hồng kim vươn cao phía sau gáy.
- **Giáp Ngực Xương Sườn Hắc Diện, Lò Phản Ứng Trái Tim Huyết Ngọc & Đại Phong Cầm Sau Lưng**: Thân giáp V quý tộc bằng đá hắc diện xẻ rãnh (`RELIEF_FLUTED_ARMOR`) có 3 cặp vòm xương sườn hồng kim – bạc ôm trọn tinh thể **Trái Tim Huyết Ngọc** rực đỏ giữa lồng ngực; mặt lưng gắn giàn **5 Ống Đại Phong Cầm Thánh Đường** bằng bạc – hồng kim tạo dáng lưng và góc nhìn trên đỉnh cực kỳ bề thế; phần thân dưới lơ lửng trên **Đuôi Xoáy Sương Máu** cuộn dải lụa đỏ – tím hồng cùng vạt áo đuôi tôm quý tộc xẻ tà.
- **Đôi Cánh Dơi Huyết Mạch Gia Cố Gân Phong Cầm Hồng Kim & Song Kiếm Nanh Huyết Lơ Lửng**: Sau vai xòe rộng cặp **Cánh Dơi Ma Cà Rồng** màng nhung đỏ thẫm xẻ rãnh gân cánh (`RELIEF_BONE_VEIN`), khớp khuỷu gắn bánh răng đồng hồ hồng kim, sống cánh trên dựng dàn ống sáo phong cầm thu nhỏ và vuốt cái bằng bạc nhọn; hai bên sườn lơ lửng cặp **Song Kiếm Nanh Huyết / Đũa Chỉ Huy Phong Cầm** lưỡi bạc sáng có rãnh máu HDR đỏ rực và chuôi ngọc tím hồng.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` dang rộng đôi cánh dơi và giơ hai tay nâng cặp **Chén Thánh Cầu Máu** hồng kim rực sáng ngang hai vai truyền huyết khí về ngực (giữ hoàn toàn thông thoáng khuôn mặt & vương miện Diadem!); `ATK:9` bung cực đại đôi cánh dơi thành hình chữ X khổng lồ đồng thời kích nổ **Vòng Siêu Tân Tinh Trăng Máu** đỏ – tím hồng trước lò phản ứng ngực; `ATK:10` lao tới chém chéo song kiếm phóng **Cặp Trăng Khuyết Nanh Máu** rực sáng tầm ngực; `ATK:11` gập cao cổ áo baroque cùng đôi cánh dơi dựng đứng hai bên vương miện và chĩa song kiếm lên trời xả **Song Luồng Huyết Quang Đại Phong Cầm** vút thẳng tầng không.
- **Đạn & Trận Pháp Độc Bản**: Lưỡi Kiếm Nanh Dơi răng cưa bạc – đỏ thẫm góc ngang chéo gắn lõi Trăng Máu rực sáng & tia lửa nanh tím hồng `vfx_boss_e12_blood_fang_blade` (`6×8` khung `48×48`) + Ấn trận pháp Trăng Khuyết Huyết Nguyệt – Cánh Dơi – Thập Tự Nanh `sigil_e12.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp4` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `SONG KIẾM NANH HUYẾT PHÓNG LOẠT TRÊN KHÔNG` (`radial_3d` · `accel_lance`)
  2. `ĐÔI CÁNH DƠI QUÝ TỘC QUẤT VÒNG HỒI HUYẾT` (`radial_3d` · `boomerang`)
  3. `CỘT SƯƠNG MÁU CỔ THÀNH TRỒI XUYÊN ĐỈNH MÂY` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `BÁ TƯỚC ÁO CHOÀNG HẮC ÁM LƯỚT ĐÊM BỔ NHÀO` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG ÂM ĐẠI PHONG CẦM QUÉT XUYÊN TRĂNG MÁU` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `CHÉN THÁNH HUYẾT NGUYỆT HÚT XOÁY SINH KHÍ` (`vortex_pull_3d` kéo dọc `14.2` · `spiral_expand`)
  7. `QUẢ CẦU HUYẾT NGỌC NỔ MẢNH NANH BẠC KHÔNG TRUNG` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `BẦY DƠI ĐỒNG HỒ HỒNG KIM XÉ TOẠC TẦNG ĐÊM` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `KHÚC DẠ KHÚC ĐỎ THẪM NGƯNG ĐỌNG KHÔNG GIAN` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `SONG LUỒNG HUYẾT QUANG ĐẠI PHONG CẦM QUÉT VÒM TRỜI` (`laser_sweep_3d` · `homing`)
  11. `TRÁI TIM HUYẾT TÂM KHÓA MỤC TIÊU BẮN TỈA ĐỈNH MÂY` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `BÁ TƯỚC HUYẾT NGUYỆT NOSFERATU — ĐẠI NHẬT THỰC ĐÊM VĨNH HẰNG` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 16 kiếm nanh huyết phân mảnh · `split_cluster`)

## 3. Vật Phẩm Triệu Hồi & Chiến Lợi Phẩm Rớt Ra
- **2 Vật phẩm triệu hồi Boss E12 (Batch 08)**:
  - [[summon_e12_crimson_goblet]] — *Chén Thánh Huyết Nguyệt Nosferatu*
  - [[summon_e12_vampire_casket_key]] — *Chìa Khóa Quan Tài Bá Tước*
- **8 Thánh vật độc bản rớt từ E12 Nosferatu (Batch 08 · khai báo trong `CampaignRoster`)**:
  - [[relic_e12_nosferatu_blood_crown]] × 1 · [[relic_e12_crimson_organ_core]] × 1 · [[relic_e12_vampire_fang_signet]] × 1 · [[relic_e12_bloodmoon_stained_rose]] × 1
  - [[relic_e12_gothic_bat_candelabra]] × 1 · [[relic_e12_obsidian_coffin_crest]] × 1 · [[relic_e12_scarlet_velvet_medallion]] × 1 · [[relic_e12_nosferatu_blood_mirror]] × 1
- **4 Nguyên liệu thô đặc trưng từ Boss E12 Nosferatu (Batch 08)**:
  - [[mat_nosferatu_blood_crystal]] × 8 · [[mat_vampire_bat_membrane]] × 8 · [[mat_gothic_silver_filigree]] × 8 · [[mat_crimson_nocturne_essence]] × 8
- **4 Nguyên liệu lõi nền tảng rớt thêm**:
  - [[item_soul_ectoplasm]] × 10
  - [[item_bar_aether]] × 8
  - [[item_core_crimson]] × 8
  - [[item_crystal_heart]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_03_whispering_catacombs]] · [[dungeon_06_crimson_void_rift]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Sự Kiện Mở Rộng & Huyết Nguyệt / Hầm Mộ Cổ: [[boss_s20_solar_obelisk_amunra]] · [[boss_e11_ancient_treant_yggdrakon]] · [[boss_e2_bloodmoon_jester]] · [[boss_malakor]] · [[boss_s3_warden_graveknight]] · [[boss_e6_pumpkin_dreadlord_samhain]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
