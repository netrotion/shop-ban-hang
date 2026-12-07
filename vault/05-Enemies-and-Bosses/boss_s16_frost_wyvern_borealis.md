---
id: boss_s16_frost_wyvern_borealis
entity_type: boss
name: Cự Long Băng Giá Borealis
boss_category: story
story_order: 16
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 4500
touch_damage: 34
move_speed: 6.8
hover_height: 2.2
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
- 4.9
- 4.9
hit_radius: 1.90
sheet: res://assets/creatures/boss_s16_frost_wyvern_borealis
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s16_cryo_fang
sigil_tex: res://assets/vfx/boss_skills/sigil_s16.png
bgm_track: boss_abyss_eclipse
arena_domain: Đỉnh Băng Hà Cực Quang Phương Bắc (Borealis)
code_refs:
- tools/boss_batches/boss_batch_03.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp2.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Cự Long Băng Giá Borealis (`boss_s16_frost_wyvern_borealis`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S16** (Batch 03 — Cự Long Cực Quang Băng Hà Phương Bắc)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `4500 HP` · **Sát thương chạm**: `34` · **Tốc độ**: `6.8 m/s` · **Độ cao bay mặc định**: `2.2m` (`aerial_tempest` tự động bám độ cao người chơi bay lên tới `+8.0m`!)  
> **Lãnh địa bầu trời**: `Đỉnh Băng Hà Cực Quang Phương Bắc (Borealis)` · **Nhạc nền**: `bgm_boss_abyss_eclipse.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Thân Rồng Băng Giá Vảy Bạc Ngọc Trai – Lam Chàm Băng Hà**: Thân rồng bay phủ vảy `RELIEF_SCALES` sắc nét xen kẽ bạc ngọc trai và lam chàm băng hà thẫm; ngực khoét rãnh hắc diện bọc 3 cặp xương sườn giáp bạc để lộ lò phản ứng băng lam phát sáng HDR và viên tim băng lục diện tím chàm.
- **Đầu Rồng Mõm Giáp, Sừng Băng Gãy Khúc & Đuôi Rắn Chùy Băng**: Cổ rồng uốn hình chữ S có hàng gai băng dọc sống lưng, cặp sừng băng pha lê vuốt ngược rẽ nhánh đầy uy lực, mắt xếch lam băng rực sáng dưới cung mày giáp bạc; đuôi rắn giáp dài kết thúc bằng quả chùy băng tinh thể đa đỉnh sắc nhọn.
- **Đôi Cánh Rồng Pha Lê Màng Cực Quang Lam – Chàm**: Bốn thanh xương cánh bọc giáp bạc-chàm kèm vuốt băng khớp cổ tay, nâng đỡ các tấm màng cánh lượn vỏ sò màu băng xanh dệt mạch năng lượng cực quang lam-chàm HDR sống động.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` rướn cổ cao và cuộn gập đôi cánh băng về phía trước tụ khí hàn; `ATK:9` dang rộng đôi cánh cực quang đồng thời há ngoác hàm rồng nạp lõi cầu băng lam sâu; `ATK:10` bổ nhào phóng tới phun luồng hơi thở băng giá kèm vòng xoáy cực quang và chùm gai băng rực cháy; `ATK:11` vỗ cánh tạo sóng gió thu thế.
- **Đạn & Trận Pháp Độc Bản**: Thương băng đa diện sắc lẹm quấn hai vòng cực quang xoay góc 3/4 `vfx_boss_s16_cryo_fang` (`6×8` khung `48×48`) + Ấn trận pháp hoa tuyết lục giác 12 khía `sigil_s16.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp2` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `NANH BĂNG CỰC QUANG LIÊN XẠ` (`radial_3d` · `accel_lance`)
  2. `CỰ LONG BĂNG LƯỢN BỔ NHÀO` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
  3. `BĂNG TRỤ BẮC CỰC TRỒI TRỜI` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `ĐÔI CÁNH BĂNG SƯƠNG QUẠT BÃO` (`radial_3d` · `boomerang`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `HƠI THỞ HÀN BĂNG QUÉT KHÔNG TRUNG` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `LỐC XOÁY BĂNG HÀ HÚT ĐỈNH TRỜI` (`vortex_pull_3d` kéo dọc `12.2` · `spiral_expand`)
  7. `TINH CẦU ĐÔNG CỨNG PHÂN MẢNH` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `CHÙY ĐUÔI BĂNG GIÁ QUẤT XUYÊN MÂY` (`aerial_blitz_dive` windup `0.38s` · `pendulum_arc`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `KỶ BĂNG HÀ NGƯNG ĐỌNG KHÔNG KHÍ` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `SONG TIA CỰC QUANG BOREALIS QUÉT TRỜI` (`laser_sweep_3d` · `homing`)
  11. `MƯA MẢNH BĂNG THIÊN HÀ ĐỊNH TÂM` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `TUYỆT ĐỐI KHÔNG ĐỘ BOREALIS TẬN THẾ` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 nanh băng phân mảnh · `split_cluster`)

## 3. Chiến Lợi Phẩm Rớt Ra
- Thánh vật & nguyên liệu mở rộng Batch 03 (khai báo trong `CampaignRoster`): `relic_s16_borealis_fang` × 1 · `relic_s16_cryo_heart` × 1 · `relic_s16_frost_crown` × 1 · `relic_s16_glacial_tablet` × 1 · `mat_wyvern_frost_scale` × 8 · `mat_glacier_ore` × 8
- Chiến lợi phẩm lõi nền tảng:
  - [[item_bar_aether]] × 6
  - [[item_crystal_aether]] × 10

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_10_sunken_abyss_trench]]
- Mạch Boss Hành Trình Mở Rộng & Cực Quang: [[boss_s15_tesla_archon_voltaris]] · [[boss_s10_leviathan_tidemaster]] · [[boss_s12_aetherion_eternal_architect]] · [[boss_e9_glacial_valkyrie_skadi]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
