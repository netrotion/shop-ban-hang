---
id: boss_s4_vespera_matriarch
entity_type: boss
name: Nữ Hoàng Ong Pha Lê Vespera
boss_category: story
story_order: 4
campaign_mode: mode_2_pre_hardmode
dungeon_portal: dungeon_04_spore_hive_caverns
status: implemented
max_hp: 1650
terraria_inspiration: Lấy cảm hứng từ Queen Bee (Terraria) — sáng tạo thành Nữ Hoàng Ong Cánh Kính Màu điều khiển tổ mật &
  kim pha lê nảy tường.
planned_loot:
- Mật Hoàng Gia (Tăng vĩnh viễn tốc độ hồi phục trong hầm ngục)
- Cung Kim Pha Lê Vespera (Vũ khí Xạ Thủ bắn 3 tia)
- Gậy Triệu Hồi Đàn Ong Kính (Vũ khí Triệu Hồi Sư)
- Tinh Chất Bào Tử Cao Cấp
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 3.7
- 3.7
hit_radius: 1.45
sheet: res://assets/creatures/boss_s4_vespera_matriarch
code_refs:
- tools/lib_boss_sculptor.py
- scripts/combat/projectile_3d.gd
- scripts/entities/boss_skills/boss_skills_s1_s4.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
- tools/bake_boss_skill_vfx.py
- scripts/world/sky_and_backdrop.gd
- scripts/core/audio_manager.gd
uses_vfx:
- vfx_boss_s4_vespera_honey_stinger
sigil_tex: res://assets/vfx/boss_skills/sigil_s4.png
bgm_track: boss_wild_hive
arena_domain: Tổ Pha Lê Mật Hoàng Kim
---

# Nữ Hoàng Ong Pha Lê Vespera (`boss_s4_vespera_matriarch`)

> **Phân loại**: **Boss Hành Trình Chính #4/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_2_pre_hardmode]] · **Cổng Hầm Ngục**: [[dungeon_04_spore_hive_caverns]] · **HP dự kiến**: `1650 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ Queen Bee (Terraria) — sáng tạo thành Nữ Hoàng Ong Cánh Kính Màu điều khiển tổ mật & kim pha lê nảy tường.

## 1. Hình Ảnh & Phong Cách 2D3D
- Ong chúa khổng lồ (`112×112` 2D3D) đôi cánh kính màu vàng-lục phát sáng selective HDR, vương miện mật ong.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (100% → 50%)**: Lao ngang cực nhanh ở 3 tầng độ cao trên đấu trường 3D; bay cao thả 2 **Tổ Mật Hồi Máu** (nếu người chơi phá vỡ trước 5 giây sẽ được hồi +30 HP thay vì Boss hồi máu!).
- **Phase 2 (≤ 50% — Vũ Điệu Kim Pha Lê)**: Cánh kính phát sáng rực rỡ, bắn loạt kim pha lê nảy 1 lần trên vách đá đấu trường và gọi đàn ong nhỏ bay theo đường xoắn ốc.

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Mật Hoàng Gia (Tăng vĩnh viễn tốc độ hồi phục trong hầm ngục)
- Cung Kim Pha Lê Vespera (Vũ khí Xạ Thủ bắn 3 tia)
- Gậy Triệu Hồi Đàn Ong Kính (Vũ khí Triệu Hồi Sư)
- Tinh Chất Bào Tử Cao Cấp

## 4. Phần Thưởng Tiến Trình
- Mở khóa [[dungeon_05_aether_crystal_grotto]] và nâng cấp kho thuốc Buff của [[npc_mira_alchemist]].

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Nữ Hoàng Ong Pha Lê 128×128 ngực giáp hắc diện & vàng mật ong có cổ lông hoàng gia, bụng hổ phách phân đốt viền độc ngọc lục + ngòi kim pha lê sắc nhọn, đầu đội vương miện có hàm kìm & mắt kép hổ phách, 6 chân giáp và 4 cánh kính màu viền đen phát gân sáng có chọn lọc.
- **Chiêu thức độc bản 3D**: Lao Ngang Tầm Cao rải thảm kim độc hai bên sườn; Vũ Điệu Kim Pha Lê bay cao 2.8m bắn loạt kim bắn tỉa 3D góc chúc; Xoắn Ốc Đàn Ong Kính xoáy lục giác kép + bẫy tổ ong trên sàn.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s4_vespera_honey_stinger]] (`Kim Độc Mật Pha Lê (S4 Vespera)`) + Ấn trận pháp sàn `sigil_s4.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_wild_hive.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Tổ Pha Lê Mật Hoàng Kim` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s4_vespera_honey_stinger]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 LIÊN TIỄN NGÒI PHA LÊ` · `#2 VŨ ĐIỆU LƯỚT NGANG HOÀNG HẬU` · `#3 BẦY ONG CẢM TỬ` · `#4 MẬT ĐỘC NHỎ GIỌT`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 TRẬN PHÁP LỤC GIÁC TỔ ONG` · `#6 THỦY LÔI PHẤN HOA KHÔNG TRUNG` · `#7 CÚ CHÍCH XUYÊN GIÁP` · `#8 CÁNH KÍNH BÃO PHẤN`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 TRỨNG ONG PHA LÊ NỞ RỘ` · `#10 ĐƯỜNG BAY SỐ TÁM TỬ THẦN` · `#11 MƯA KIM THIÊN ĐỈNH` · `#12 CƠN THỊNH NỘ TỔ ONG HOÀNG GIA`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s1_s4.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
