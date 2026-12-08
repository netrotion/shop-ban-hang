---
id: boss_s18_plague_alchemist_morbus
entity_type: boss
name: Đại Giả Kim Dịch Hạch Morbus
boss_category: story
story_order: 18
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 5600
touch_damage: 35
move_speed: 6.5
hover_height: 0.8
drops:
- item_essence_nature
- item_bar_aether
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
- 4.7
- 4.7
hit_radius: 1.8
sheet: res://assets/creatures/boss_s18_plague_alchemist_morbus
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_s18_plague_flask
sigil_tex: res://assets/vfx/boss_skills/sigil_s18.png
bgm_track: boss_crypt
arena_domain: Thánh Đường Chướng Khí Giả Kim (Morbus)
code_refs:
- tools/boss_batches/boss_batch_05.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp3.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Đại Giả Kim Dịch Hạch Morbus (`boss_s18_plague_alchemist_morbus`)

> **Phân loại**: **Boss Hành Trình Mở Rộng #S18** (Batch 05 — Đại Giả Kim Dịch Hạch & Chướng Khí Sinh Học)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `5600 HP` · **Sát thương chạm**: `35` · **Tốc độ**: `6.5 m/s` · **Độ cao bay mặc định**: `0.8m` (`astral_beam` tự động bám độ cao lên tới `+5.3m` và vọt cao tới `+9.5m` khi thi triển tuyệt kỹ chống bay 3D!)  
> **Lãnh địa bầu trời**: `Thánh Đường Chướng Khí Giả Kim (Morbus)` · **Nhạc nền**: `bgm_boss_crypt.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Áo Choàng Trường Bào Tím Thạch Anh & Ống Dẫn Vai Đồng Thau**: Thân hình cao ngạo khoác trường bào giả kim tím thạch anh-chàm `RELIEF_BROCADE`, cổ áo dựng cao kiểu bác sĩ dịch hạch, đai da vắt chéo 3 lọ dược chất phát sáng cùng bộ giáp vai đồng thau `RELIEF_FLUTED_ARMOR` nối ống áp suất uốn cong ra sau lưng.
- **Mặt Nạ Mỏ Chim Ngà – Đồng Thau, Kính Lục Huỳnh Quang & Mũ Rộng Vành**: Mặt nạ mỏ chim cong dài điêu khắc ngà sáng ghép sống mỏ đồng thau tán đinh, tròng kính tròn phát quang xanh lục độc HDR nổi bật trên hốc mắt hắc diện, đội chiếc mũ giả kim rộng vành viền đồng gắn khóa thạch anh tím.
- **Cặp Bình Thủy Tinh Nén Nọc Độc Sau Lưng & Song Vũ Khí Độc Bản**: Sau lưng đeo hai bình thủy tinh nén áp suất bọc khung đồng thau chứa dung dịch nọc xanh lục sủi bọt (đọc cực rõ ở góc 3/4, ngang và lưng!). Tay phải vung **Trượng Lư Hương Dịch Hạch Đồng Thau** bốc khói tím-lục; tay trái cầm **Bình Axit Bất Ổn** sôi sục.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` khom người vung cao Trượng Lư Hương Đồng Thau quá đầu tụ vòng hào quang nọc xanh; `ATK:9` bung rộng vạt áo choàng giơ ngang cả Bình Axit bốc sáng lẫn Trượng Lư Hương bốc khói tím trong khi hai bình sau lưng phun cột khí lục vượt vai; `ATK:10` lao tới quét ngang phóng làn sóng chướng khí xanh lục – tím thạch anh rộng rõ trước thân; `ATK:11` khom thấp giật lùi xả van áp suất phun hai luồng khí nén từ bình lưng.
- **Đạn & Trận Pháp Độc Bản**: Lựu đạn bình thủy tinh nọc xanh bọc lồng đồng thau quay lộn góc 3/4 `vfx_boss_s18_plague_flask` (`6×8` khung `48×48`) + Ấn trận pháp sinh học ba cánh `sigil_s18.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp3` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `BÌNH ĐỘC DỊCH HẠCH NÉM LIÊN HOÀN` (`radial_3d` · `accel_lance`)
  2. `LƯ HƯƠNG ĐỒNG THAU VUNG QUÉT CHƯỚNG KHÍ` (`radial_3d` · `boomerang`)
  3. `CỘT ĐỘC TỐ GIẢ KIM TRỒI PHUN XUYÊN MÂY` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  4. `BÓNG ÁO DỊCH HẠCH LƯỚT ĐỘT KÍCH KHÔNG TRUNG` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `LUỒNG CHƯỚNG KHÍ HUỲNH QUANG QUÉT ĐỈNH TRỜI` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `BÌNH NÉN NỌC ĐỘC HÚT XOÁY HƠI THỞ` (`vortex_pull_3d` kéo dọc `12.6` · `spiral_expand`)
  7. `QUẢ CẦU THỦY TINH NỌC XANH NỔ MẢNH KHÔNG TRUNG` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `MỎ CHIM BÁC SĨ DỊCH HẠCH LAO XUYÊN SƯƠNG ĐỘC` (`aerial_blitz_dive` windup `0.38s` · `zigzag_bolt`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `ĐỊNH CHẾ HÓA ĐỘC NGƯNG ĐỌNG KHÔNG KHÍ` (`tall_pillar_grid` 7 trụ `11.5m` · `time_freeze_resume`)
  10. `SONG LƯU DỊCH TỬ SẮC QUÉT SẠCH BẦU TRỜI` (`laser_sweep_3d` · `homing`)
  11. `CHÙM DƯỢC CHẤT ĂN MÒN KHÓA BẮN TRÊN CAO` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  12. `ĐẠI DỊCH GIẢ KIM MORBUS — THIÊN TAI NỌC XANH TẬN DIỆT` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 bình độc phân mảnh · `split_cluster`)

## 3. Chiến Lợi Phẩm Rớt Ra
- Thánh vật & nguyên liệu mở rộng Batch 05 (khai báo trong `CampaignRoster`): `relic_s18_morbus_beak_mask` × 1 · `relic_s18_plague_alembic` × 1 · `relic_s18_blight_censer` × 1 · `relic_s18_alchemy_tome` × 1 · `mat_plague_vial_essence` × 8 · `mat_blight_ore` × 8
- Chiến lợi phẩm lõi nền tảng:
  - [[item_essence_nature]] × 6
  - [[item_bar_aether]] × 6

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_04_spore_hive_caverns]] · [[npc_mira_alchemist]]
- Mạch Boss Hành Trình Mở Rộng & Hắc Ám: [[boss_s17_magma_hydra_pyroth]] · [[boss_s3_warden_graveknight]] · [[boss_s9_verdant_behemoth_sylvanus]] · [[boss_e11_ancient_treant_yggdrakon]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
