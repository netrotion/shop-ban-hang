---
id: boss_e11_ancient_treant_yggdrakon
entity_type: boss
name: Thần Mộc Cổ Long Yggdrakon
boss_category: event
event_order: 11
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 5900
touch_damage: 36
move_speed: 6.2
hover_height: 1.0
drops:
- item_essence_nature
- item_worldtree_fruit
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
- 5.2
- 5.2
hit_radius: 2.05
sheet: res://assets/creatures/boss_e11_ancient_treant_yggdrakon
proj_sheet: res://assets/vfx/boss_skills/vfx_boss_e11_worldtree_thorn
sigil_tex: res://assets/vfx/boss_skills/sigil_e11.png
bgm_track: boss_wild_hive
arena_domain: Tán Rừng Thần Mộc Cổ Long (Yggdrakon)
code_refs:
- tools/boss_batches/boss_batch_05.py
- tools/lib_expansion_boss_builder.py
- scripts/entities/boss_skills/boss_skills_exp3.gd
- scripts/entities/boss_skills/boss_skills_exp_engine.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
---

# Thần Mộc Cổ Long Yggdrakon (`boss_e11_ancient_treant_yggdrakon`)

> **Phân loại**: **Boss Sự Kiện Mở Rộng #E11** (Batch 05 — Hộ Vệ Cổ Long Thần Mộc Thế Giới Thụ)  
> **Giai đoạn**: [[mode_3_hardmode]] · **HP**: `5900 HP` · **Sát thương chạm**: `36` · **Tốc độ**: `6.2 m/s` · **Độ cao bay mặc định**: `1.0m` (`aerial_tempest` cơ động tự động bay bám mục tiêu lên tới `+6.8m` và vọt cao tới `+9.5m` trong các chiêu chống bay 3D!)  
> **Lãnh địa bầu trời**: `Tán Rừng Thần Mộc Cổ Long (Yggdrakon)` · **Nhạc nền**: `bgm_boss_wild_hive.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Thiết Kế Giải Phẫu 24-View Đa Góc Nghiêng (`12×24` khung `112×112` px)
- **Thân Cổ Mộc Vỏ Sồi – Đồng Cổ & Trái Tim Thế Giới Thụ Hổ Phách**: Cơ thể cự thú rồng-mộc điêu khắc vỏ sồi sần `RELIEF_BARK` ốp giáp vai đồng-rêu vàng, lồng ngực gỗ khoét hốc sâu hắc diện với 3 cặp xương sườn cổ thụ ôm trọn tinh thể **Trái Tim Thế Giới Thụ Hổ Phách Vàng** rực sáng HDR trong vòng dây leo lục bảo.
- **Đầu Cổ Long Sừng Hươu Tán Rừng Hoàng Kim**: Hộp sọ cổ long vỏ sồi mang đôi mắt vàng hổ phách rực sáng và bộ hàm răng nanh vàng rêu phủ, trên đỉnh đầu vươn cặp **Sừng Hươu Tán Rừng Hoàng Kim** phân nhánh đồ sộ đan xen chùm lá lục bảo phát sáng HDR.
- **Đôi Cánh Tán Lá Cổ Long & Song Trảo Rễ Quấn Dây Leo Lục Bảo**: Sau vai xòe rộng đôi cánh cổ long gân gỗ phủ nhiều tầng lá rừng `RELIEF_FEATHER_BARBS` phát quang đầu lá; hai chi trước đồ sộ bằng rễ cổ thụ xoắn gân quấn dây leo lục bảo phát sáng kết thúc bằng móng vuốt vàng sắc bén cùng chiếc đuôi rồng gỗ xòe quạt lá phía sau.
- **Biên Đạo Tung Chiêu Độc Bản (`Cols 8..11`)**: `ATK:8` giơ cao cả hai tay trảo cổ thụ lên đỉnh đầu tụ quả cầu năng lượng rừng lục bảo – vàng hổ phách giữa cặp sừng hươu hoàng kim; `ATK:9` dang rộng đôi cánh tán lá và song trảo rễ để lộ Trái Tim Hổ Phách bùng sáng tia năng lượng khắp lồng ngực; `ATK:10` cúi thấp dậm nện song quyền trảo rễ giáng thẳng xuống đất tạo sóng chấn động rễ cây lục bảo – vàng hổ phách cùng hàng gai rễ trồi khắp nền; `ATK:11` ngửa đầu gầm vang trời bung cao tán sừng cùng hai dải luồng năng lượng rừng cuộn dâng.
- **Đạn & Trận Pháp Độc Bản**: Hạt giáo hổ phách Thế Giới Thụ gắn gai lục bảo mạ vàng góc 3/4 `vfx_boss_e11_worldtree_thorn` (`6×8` khung `48×48`) + Ấn trận pháp cội rễ Thế Giới Thụ `sigil_e11.png` (`128×128`).

## 2. Bộ 12 Tuyệt Kỹ Độc Bản 3D Chống Bay (`BossSkillsExp3` + `BossSkillsExpEngine`)
- **Phase 1 (`100% → 62% HP` · Chiêu #1–#4)**:
  1. `HẠT GIÁO HỔ PHÁCH THẾ GIỚI THỤ PHÓNG LOẠT` (`radial_3d` · `accel_lance`)
  2. `SONG TRẢO RỄ CỔ THỤ ĐẬP NỨT ĐẠI ĐỊA` (`tall_pillar_grid` 5 trụ `11.5m` · `lingering_mine`)
  3. `CÁNH LÁ CỔ LONG QUẠT VÒNG DÂY LEO LỤC BẢO` (`radial_3d` · `boomerang`)
  4. `THẦN MỘC CỔ LONG LƯỚT CÀNH XUYÊN VÒM MÂY` (`aerial_blitz_dive` windup `0.38s` · `sine_slither`)
- **Phase 2 (`62% → 28% HP` · Mở khóa Chiêu #5–#8)**:
  5. `QUANG LỰC LÕI HỔ PHÁCH QUÉT XUYÊN TÁN RỪNG` (`laser_sweep_3d` quét tia nghiêng 3D · `accel_lance`)
  6. `LỐC XOÁY TÁN LÁ CỔ ĐẠI HÚT VỀ TIM CÂY` (`vortex_pull_3d` kéo dọc `12.8` · `spiral_expand`)
  7. `QUẢ CẦU NHỰA HỔ PHÁCH NỞ GAI KHÔNG TRUNG` (`aerial_sphere_barrage` 4 cầu không trung · `split_cluster`)
  8. `SỪNG HƯƠU HOÀNG KIM HÚC NÁT TẦNG KHÔNG` (`aerial_blitz_dive` windup `0.38s` · `pendulum_arc`)
- **Phase 3 (`≤ 28% HP` · Tuyệt Kỹ #9–#12)**:
  9. `MẠCH RỄ VĨNH CỬU NGƯNG KẾT VÒM TRỜI` (`radial_3d` · `time_freeze_resume`)
  10. `MƯA MẦM GAI NGỌC LỤC KHÓA TÂM ĐỈNH MÂY` (`aerial_sphere_barrage` 5 cầu · `halt_and_snipe`)
  11. `RỪNG TRỤ CỔ MỘC HOÀNG KIM BAO VÂY THIÊN ĐỈNH` (`tall_pillar_grid` 7 trụ `11.5m` · `homing`)
  12. `THẦN MỘC CỔ LONG YGGDRAKON — ĐẠI THỨC TỈNH THẾ GIỚI THỤ` (`ultimate_cataclysm` cầu không trung + 4 trụ `12.5m` + bão 14 hạt giáo hổ phách phân mảnh · `split_cluster`)

## 3. Chiến Lợi Phẩm Rớt Ra
- Thánh vật & nguyên liệu mở rộng Batch 05 (khai báo trong `CampaignRoster`): `relic_e11_yggdrakon_antler` × 1 · `relic_e11_worldtree_heart` × 1 · `relic_e11_amber_aegis` × 1 · `relic_e11_druid_tablet` × 1 · `mat_yggdrakon_amber_bark` × 8 · `mat_emerald_root_crystal` × 8
- Chiến lợi phẩm lõi nền tảng:
  - [[item_essence_nature]] × 8
  - [[item_worldtree_fruit]] × 1

## 4. Liên Kết Đồ Thị (Knowledge Graph)
- Trung tâm: [[00-MOC-Gameplay-Graph]] · [[03-Campaign-Master-Scenario]] · [[mode_3_hardmode]] · [[dungeon_09_overgrown_worldtree]] · [[npc_mira_alchemist]] · [[npc_chronos_gatekeeper]]
- Mạch Boss Sự Kiện & Rừng Cổ Thụ: [[boss_e10_cinder_phoenix_solenne]] · [[boss_s9_verdant_behemoth_sylvanus]] · [[boss_e1_sakura_stag_kami]] · [[boss_s18_plague_alchemist_morbus]]
- Hệ thống & kỹ năng đối kháng: [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]] · [[skill_dash]] · [[acc_wings_starlight]] · [[vfx_boss_defeat_nova]]
