---
id: boss_s19_abyssal_kraken_charybdis
entity_type: boss
name: Bạch Tuộc Vực Thẳm Charybdis
boss_category: story
story_order: 19
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 6200
touch_damage: 36
move_speed: 6.8
hover_height: 1.6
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
- 5.2
- 5.2
hit_radius: 2.0
sheet: res://assets/creatures/boss_s19_abyssal_kraken_charybdis
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s19_maelstrom_harpoon
sigil_tex: res://assets/vfx/boss_skills/sigil_s19.png
bgm_track: boss_abyss_eclipse
arena_domain: Rãnh Đại Dương Huỳnh Quang Vực Thẳm (Charybdis)
code_refs:
- tools/boss_batches/boss_batch_06.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp3.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Bạch Tuộc Vực Thẳm Charybdis (`boss_s19_abyssal_kraken_charybdis`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S19** (Batch 06 — Đại Bạch Tuộc Vực Thẳm Giáp Đồng Thau & Huỳnh Quang Đại Dương)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `6200 HP` · **Sát thương chạm**: `36` · **Tốc độ**: `6.8 m/s` · **Độ cao bay mặc định**: `1.6m` (`aerial_tempest` tự động bám độ cao lên tới `+7.4m` và vọt tới `+9.5m` khi thi triển tuyệt kỹ chống bay 3D!)  
> **Lãnh địa bầu trời**: `Rãnh Đại Dương Huỳnh Quang Vực Thẳm (Charybdis)` · **Nhạc nền**: `bgm_boss_abyss_eclipse.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Vòm Đầu Bạch Tuộc Lam Chàm Huỳnh Quang & Vương Miện Tàu Đắm Đồng Thau**: Thân vòm cephalopod to lớn phủ da xanh ngọc-chàm phát quang (`RELIEF_GEL_CAUSTIC`) cùng cặp vây tai đại dương và 7 dải sọc phát quang HDR xanh lam điện – hồng san hô xen kẽ, được ràng bằng đai giáp cầu lặn đồng thau rỉ xanh `RELIEF_FLUTED_ARMOR` và đội **Vương Miện Tàu Đắm** 7 gai đồng vàng gắn ngọc trai vực thẳm hồng san hô.
- **Mày Giáp Đồng Thau, Đôi Mắt Săn Mồi Vàng-Hồng, Mỏ Hắc Diện & Lõi Sóng Âm Ngực**: Cặp mày giáp đồng thau trĩu sâu che hốc mắt hắc diện làm bật đôi mắt săn mồi lớn rực sáng hồng san hô viền vàng ròng; chính giữa mặt là mỏ bạch tuộc hắc diện viền vàng cong sắc bén mở rộng để lộ họng phát quang; ngay dưới cổ giáp là cửa sổ tròn cầu lặn tán đinh bao quanh **Lõi Sóng Âm Ngực** rực cháy hồng san hô – lam điện.
- **8 Xúc Tu Bọc Giáp Đồng Gắn Giác Hút Lam Điện & Móc Neo Vàng**: Sáu xúc tu chiến đấu phía trước/sườn cùng hai xúc tu giữ thăng bằng phía sau uốn lượn dày dặn (`RELIEF_SCALES`), đeo còng giáp cầu lặn đồng thau, nạm hàng giác hút phát sáng xanh lam điện dọc mặt trong và gắn móc neo hai ngạnh bằng vàng ròng ở đầu roi.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` cuộn cặp xúc tu trước vươn cao ôm quanh vòm đầu tụ cầu hải xoáy lam-hồng rực sáng trên trán; `ATK:9` bung xòe toàn bộ 6 xúc tu bọc giáp ra như ngôi sao vực thẳm để lộ trọn vẹn mỏ hắc diện há lớn và lõi sóng âm ngực bùng vòng xung; `ATK:10` lao tới vung roi xúc tu quất ngang phóng sóng lưỡi liềm hải xoáy lam điện – hồng san hô rộng rõ phía trước thân; `ATK:11` gập thấp giật lùi xả áp phun đôi cột mực huỳnh quang vọt chéo lên từ hai vòi áp suất lưng.
- **Đạn & Trận Pháp Độc Bản**: Lao móc đinh ba san hô vàng-hồng quấn đôi vòng xoáy nước lam điện góc 3/4 `vfx_boss_s19_maelstrom_harpoon` (`6×8` khung `48×48`) + Ấn trận pháp 8 xúc tu xoắn ốc & đinh ba neo vực thẳm `sigil_s19.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp3` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `LAO MÓC SAN HÔ VỰC THẲM PHÓNG LOẠT` (`radial_3d` · `accel_lance`)
  2. `SÁU XÚC TU BỌC ĐỒNG QUẤT VÒNG HỒI TRIỀU` (`radial_3d` · `boomerang`)
  3. `CỘT MỰC ÁP SUẤT ĐÁY BIỂN PHUN XUYÊN TRỜI` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `ĐẠI BẠCH TUỘC VỰC THẲM LƯỚT SÓNG BỔ NHÀO` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG TIA LÕI SÓNG ÂM QUÉT NGANG ĐỈNH MÂY` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `HẢI XOÁY NUỐT TÀU HÚT CHÌM TẦNG KHÔNG` (`vortex_pull_3d` kéo dọc `13.4` · `spiral_expand`)
  7. `QUẢ CẦU NGỌC TRAI PHÁT QUANG NỔ MẢNH KHÔNG TRUNG` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `MỎ HẮC DIỆN ĐẠI BẠCH TUỘC ĐỚP XUYÊN HẢI LƯU` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `ÁP SUẤT RÃNH ĐẠI DƯƠNG NGƯNG ĐỌNG KHÔNG TRUNG` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `SONG VÒI PHUN HUỲNH QUANG QUÉT SẠCH VÒM TRỜI` (`laser_sweep_3d` · `homing`)
  11. `CHÙM MỎ NEO HOÀNG KIM KHÓA TÂM BẮN TỈA TRÊN CAO` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `ĐẠI HẢI XOÁY CHARYBDIS — VỰC THẲM NUỐT CHỬNG BẦU TRỜI` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 15 lao móc phân mảnh · `split_cluster`)

## 3. Chiến Lợi Phẩm Rớt Ra
- 8 Thánh vật & 4 nguyên liệu thô mở rộng Batch 06 (khai báo trong `CampaignRoster`): `relic_s19_charybdis_crown` × 1 · `relic_s19_abyssal_eye` × 1 · `relic_s19_kraken_beak` × 1 · `relic_s19_nautilus_codex` × 1 · `relic_s19_sonar_heart` × 1 · `relic_s19_coral_trident_crest` × 1 · `relic_s19_trench_anchor_seal` × 1 · `relic_s19_maelstrom_pearl` × 1 · `mat_kraken_ink_sac` × 8 · `mat_abyssal_pearl_ore` × 8 · `mat_charybdis_tentacle_plate` × 6 · `mat_bioluminescent_kelp_core` × 6
- Chiến lợi phẩm lõi nền tảng:
  - [[item_bar_aether]] × 8
  - [[item_crystal_aether]] × 10

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_10_sunken_abyss_trench]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Hành Trình Mở Rộng & Đại Dương Vực Thẳm: [[boss_s18_plague_alchemist_morbus]] · [[boss_s10_leviathan_tidemaster]] · [[boss_e11_ancient_treant_yggdrakon]] · [[boss_s5_abyssal_wyrm_ouroboros]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
