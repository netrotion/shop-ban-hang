---
id: boss_s22_necro_lich_malphas
entity_type: boss
name: Đại Tử Linh Pháp Vương Malphas
boss_category: story
story_order: 22
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 8000
touch_damage: 40
move_speed: 8.1
hover_height: 2.3
summon_item: summon_s22_phylactery_key
drops:
- relic_s22_malphas_lich_crown
- relic_s22_soul_engine_phylactery
- relic_s22_underworld_ferry_lantern
- relic_s22_necro_grimoire_codex
- relic_s22_bone_hourglass_seal
- relic_s22_wraith_chain_medallion
- relic_s22_spectral_skull_chalice
- relic_s22_graveyard_bell_totem
- mat_malphas_soul_crystal
- mat_lich_marrow_ash
- mat_spectral_ectoplasm_core
- mat_underworld_rune_shard
- item_soul_ectoplasm
- item_bar_aether
- item_core_crimson
- item_crystal_heart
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
sheet: res://assets/creatures/boss_s22_necro_lich_malphas
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s22_spectral_soul_scythe
sigil_tex: res://assets/vfx/boss_skills/sigil_s22.png
bgm_track: boss_crypt
arena_domain: Đại Nghĩa Địa Lò Linh Hồn U Minh (Malphas)
code_refs:
- tools/boss_batches/boss_batch_11.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp4.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Đại Tử Linh Pháp Vương Malphas (`boss_s22_necro_lich_malphas`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S22** (Batch 11 — Đại Tử Linh Pháp Vương Động Cơ Hồn Cốt, Vương Miện 7 Sừng Cốt Thép, Lò Hộp Hồn Ngọc Lục Bảo & Đôi Cánh Xương Lồng Đèn U Minh · Hoàn tất Pack 9 `BossSkillsExp4` 4 Boss / 48 Tuyệt Kỹ Độc Bản)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `8000 HP` · **Sát thương chạm**: `40` · **Tốc độ**: `8.1 m/s` · **Độ cao bay mặc định**: `2.3m` (`aerial_tempest` tự động bám độ cao lên tới `+8.0m` và vọt tới `+9.5m` khi thi triển tuyệt kỹ chống bay 3D!)  
> **Lãnh địa bầu trời**: `Đại Nghĩa Địa Lò Linh Hồn U Minh (Malphas)` · **Nhạc nền**: `bgm_boss_crypt.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Đầu Lâu Bạch Cốt Chạm Khắc, Mũ Trùm Rách Đá Đen-Hắc Diện & Vương Miện Tử Linh 7 Sừng Cốt Thép**: Dung mạo hộp sọ bạch cốt (`ivory_bone`, `RELIEF_BONE_VEIN`) với gò má sắc nhọn, hốc mũi hắc diện sâu thẳm và hàm răng xương khớp mở rộng niệm chú; bên trong đôi hốc mắt obsidian tối mực bừng cháy cặp **Nhãn Hỏa Ngọc Lục Bảo HDR** `(36,246,162)` rực sáng lấn át bóng đêm; ôm trọn phía sau là **Mũ Trùm Áo Choàng Rách Đá Đen – Hắc Diện** (`reaper_cloak` lót tím u minh `aether_violet`, `RELIEF_BROCADE`, tuyệt đối không phát quang) uốn đỉnh nhọn gothic, nâng đỡ **Vương Miện Tử Linh 7 Sừng Cốt Thép** gồm 1 mũi giáo bạch cốt trung tâm gắn tinh thể hồn ngọc lục bảo và 3 cặp sừng thép rèn (`dark_steel`) – ngà cốt đan xen tỏa hình quạt đế vương thông thoáng 100% ở mọi góc quay.
- **Lồng Ngực Xương Bọc Đồng Hở Khung Ôm Lò Phản Ứng Hộp Hồn Ngọc Lục Bảo & Vòng Xoáy Hồn Phách Xích Mộ Sắt**: Khoang ngực rỗng hắc diện được bao quanh bởi 4 cặp xương sườn bạch cốt uốn cong nẹp đinh tán đồng cổ (`bronze`, `RELIEF_FLUTED_ARMOR`), mở toang chính giữa để lộ **Lò Phản Ứng Hộp Hồn (Soul-Engine Phylactery Reactor)** xoay liên tục với lõi tinh thể **Ngọc Lục Bảo HDR** cùng đôi vòng hồi chuyển đồng thau và tử sắc `(184,76,255)`; phía lưng gắn **Cụm Ống Xả Lò Linh Hồn Đôi Bằng Đồng Cổ** cùng sống lưng bạch cốt giúp góc nhìn sau (`Y4`) và trên đỉnh (`TOP+28`) đầy uy lực; thân dưới lơ lửng giữa **Vòng Xoáy Linh Hồn Ngọc Lục – Tử Sắc** quấn 4 đốm ma trơi bị khóa chặt bởi **2 Vòng Xích Mộ Sắt Nặng** liên kết từng mắt xích 3D.
- **Đôi Cánh Khung Xương Cơ Khí Gắn Lồng Đèn Hồn Hỏa & Song Pháp Khí Tử Linh**: Sau vai sải rộng cặp **Cánh Xương Cơ Khí & Lồng Đèn U Minh** tạo tác hoàn toàn từ cung xương bạch cốt uốn cong, ống xả lò hơi bằng đồng cổ, thanh giằng cơ khí và 4 nan xương lưỡi hái tạo khoảng hở sắc nét (tuyệt đối không dùng vải phát sáng!), treo nổi bật **3 Lồng Đèn Đồng Cổ Ôm Lửa Hồn Ngọc Lục – Tử Sắc** mỗi bên; tay phải cầm **Song Nguyệt Lưỡi Hái Linh Hồn** đồ sộ cán thép đen gắn sọ đồng cùng hai lưỡi cong phát quang ngọc lục bảo và tím địa ngục; tay trái điều khiển **Ma Điển Lục Giác Mở Trang** lơ lửng chiếu ấn **Ngôi Sao Lục Giác Tử Sắc 3D** ôm trọn **Quả Cầu Linh Hồn Ngọc Lục Bảo**.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` giơ cao Song Nguyệt Lưỡi Hái và Ma Điển Lục Giác ngang hai vai giữ thông thoáng tuyệt đối hộp sọ & Vương Miện 7 Sừng, triệu tập các **Cầu Ma Hỏa Ngọc Lục – Tử Sắc** dẫn dòng linh khí về Lò Hộp Hồn giữa ngực; `ATK:9` bung cực đại đôi **Cánh Xương Lồng Đèn** hình chữ X uy nghi đồng thời kích nổ **Siêu Tân Tinh Lục Giác Hộp Hồn** trước lồng ngực (hai tam giác ngược phát quang lồng nhau + vòng xung kích); `ATK:10` chồm người bổ chéo Song Nguyệt Lưỡi Hái giải phóng **Song Nguyệt Trảm Tử Khí Ngọc Lục – Tử Sắc** quét ngang tầm ngực; `ATK:11` cuộn ngược đôi cánh xương cơ khí hướng thẳng lên trời khai hỏa **Song Trụ Hỏa Lò Linh Hồn Ngọc Lục Bảo** dựng đứng xuyên tầng mây.
- **Đạn & Trận Pháp Độc Bản**: Song Nguyệt Lưỡi Hái Hồn Cốt góc rộng xoay tròn 6 khung hình thân xương bạch cốt – hắc diện quấn vòng ma hỏa ngọc lục – tử sắc `vfx_boss_s22_spectral_soul_scythe` (`6×8` khung `48×48`) + Ấn trận pháp **Ngôi Sao Lục Giác Tử Linh Kép, Song Liềm Giao Chéo & 6 Điểm Hộp Hồn** `sigil_s22.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp4` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `SONG NGUYỆT LƯỠI HÁI LINH HỒN PHÓNG LOẠT TRÊN KHÔNG` (`radial_3d` · `accel_lance`)
  2. `CÁNH XƯƠNG ĐÈN HỒN QUẠT VÒNG LỬA NGỌC HỒI XOÁY` (`radial_3d` · `boomerang`)
  3. `HỎA LÒ LINH HỒN DỰNG TRỤ NGỌC LỤC XUYÊN TẦNG MÂY` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `ĐẠI TỬ LINH PHÁP VƯƠNG LƯỚT BÓNG ĐÊM CHÉM BỔ NHÀO` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG LỰC LÒ HỘP HỒN QUÉT CHÁY VÒM TRỜI U MINH` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `XIỀNG MỘ SẮT ĐEN HÚT XOÁY HỒN PHÁCH KHÔNG TRUNG` (`vortex_pull_3d` kéo dọc `15.0` · `spiral_expand`)
  7. `MA ĐIỂN LỤC GIÁC NỔ CẦU OAN HỒN TỬ SẮC ĐỈNH TRỜI` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `LƯỠI HÁI BẠCH CỐT QUẤT SÓNG TỬ KHÍ ZICZAC` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `NGHĨA TRANG CỔ ẤN NGƯNG ĐỌNG HƠI THỞ KHÔNG GIAN` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `SONG TRỤ HỎA LÒ NGỌC LỤC QUÉT SẠCH THIÊN ĐỈNH` (`laser_sweep_3d` · `homing`)
  11. `VƯƠNG MIỆN BẢY SỪNG CỐT THÉP KHÓA HỒN BẮN TỈA TẦNG MÂY` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `ĐẠI TỬ LINH PHÁP VƯƠNG MALPHAS — SIÊU TÂN TINH HỘP HỒN HỦY DIỆT ÂM DƯƠNG` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 16 lưỡi hái linh hồn phân mảnh · `split_cluster`)

## 3. Vật Phẩm Triệu Hồi & Chiến Lợi Phẩm Rớt Ra
- **2 Vật phẩm triệu hồi Boss S22 (Batch 11)**:
  - [[summon_s22_phylactery_key]] — *Chìa Hộp Hồn Triệu Hồi Malphas*
  - [[summon_s22_soul_censer_bell]] — *Chuông Dẫn Hồn Thức Tỉnh Pháp Vương*
- **8 Thánh vật độc bản rớt từ S22 Malphas (Batch 11 · khai báo trong `CampaignRoster`)**:
  - [[relic_s22_malphas_lich_crown]] × 1 · [[relic_s22_soul_engine_phylactery]] × 1 · [[relic_s22_underworld_ferry_lantern]] × 1 · [[relic_s22_necro_grimoire_codex]] × 1
  - [[relic_s22_bone_hourglass_seal]] × 1 · [[relic_s22_wraith_chain_medallion]] × 1 · [[relic_s22_spectral_skull_chalice]] × 1 · [[relic_s22_graveyard_bell_totem]] × 1
- **4 Nguyên liệu thô đặc trưng từ Boss S22 Malphas (Batch 11)**:
  - [[mat_malphas_soul_crystal]] × 8 · [[mat_lich_marrow_ash]] × 8 · [[mat_spectral_ectoplasm_core]] × 8 · [[mat_underworld_rune_shard]] × 8
- **4 Nguyên liệu lõi nền tảng rớt thêm**:
  - [[item_soul_ectoplasm]] × 12
  - [[item_bar_aether]] × 8
  - [[item_core_crimson]] × 8
  - [[item_crystal_heart]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_03_whispering_catacombs]] · [[dungeon_06_crimson_void_rift]] · [[dungeon_12_throne_of_eternity]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Hành Trình Mở Rộng & Tử Linh / Hầm Mộ / Hắc Ám: [[boss_e13_celestial_maestro_orpheus]] · [[boss_s21_storm_dragon_zephyrus]] · [[boss_e12_crimson_count_nosferatu]] · [[boss_s18_plague_alchemist_morbus]] · [[boss_s3_warden_graveknight]] · [[boss_e6_pumpkin_dreadlord_samhain]] · [[boss_malakor]] · [[boss_x0_nihilus_abyssal_apocalypse]]
- Hệ thống & trang bị liên kết: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[scythe_crypt_warden]] · [[scythe_samhain_harvester]] · [[vfx_boss_defeat_nova]]
