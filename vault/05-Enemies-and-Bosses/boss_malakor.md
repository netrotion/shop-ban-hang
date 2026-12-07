---
id: boss_malakor
entity_type: boss
name: Chúa Tể Hư Không Malakor
boss_category: story
story_order: 6
campaign_mode: mode_2_pre_hardmode
dungeon_portal: dungeon_06_crimson_void_rift
status: implemented
terraria_inspiration: Boss Hắc Ám / Tiền Địa Tâm (thiết kế độc bản 8-dir 2D3D đã implement trong Godot 4.4)
tags:
- boss
- boss/story
max_hp: 1500
phase_2_hp: 975
phase_3_hp: 450
touch_damage_p1: 20
touch_damage_p2: 26
touch_damage_p3: 32
hit_radius: 1.65
quad_size:
- 4.2
- 4.2
action_sheet_grid:
- 20
- 24
summon_item: item_boss_idol
uses_vfx:
- vfx_boss_s6_malakor_blood_crescent
- vfx_void_orb
drops:
- item_core_crimson
- item_bar_aether
- item_potion_heal
- item_potion_mana
- sword_bloodmoon
- acc_warrior_emblem
code_refs:
- scripts/combat/projectile_3d.gd
- scripts/entities/boss_malakor.gd
- scripts/combat/vfx_manager.gd
- scripts/main_game.gd
- scripts/ui/game_hud.gd
- scripts/core/live_ai_director.gd
- tools/bake_game_assets.py
- tools/lib_boss_sculptor.py
- tools/bake_boss_skill_vfx.py
- scripts/world/sky_and_backdrop.gd
- scripts/core/audio_manager.gd
sigil_tex: res://assets/vfx/boss_skills/sigil_s6.png
bgm_track: boss
arena_domain: Thực Nhật Huyết Nguyệt
---

# Chúa Tể Hư Không Malakor (`boss_malakor`)

> **Vai trò trong kịch bản**: **Boss Hành Trình #6/12** — Thủ Lĩnh Khe Nứt Huyết Tinh ([[mode_2_pre_hardmode]])  
> **Cổng Hầm Ngục**: [[dungeon_06_crimson_void_rift]] · **Trạng thái**: Đã implement hoàn chỉnh **20 cột × 24 hàng (`8 Yaw × 3 Pitch`: `+8.5°` / `+28.0°` / `-16.0°`, `2560×3072`, `128×128`/ô)** với 5 nhóm hoạt ảnh hành động (`idle 0..3`, `walk 4..7`, `cleave 8..11`, `leap_slam 12..15`, `cast_roar 16..19`)!  
> **Triệu hồi**: Đạt 100% tiến độ [[dungeon_06_crimson_void_rift]], hoặc dùng [[item_boss_idol]] tại [[station_altar]] / phím `[B]`.

## Kiến Trúc Chiến Đấu 3 Giai Đoạn (`MAX_HP = 1500`)
- **Phase 1 — *Hộ Pháp Hắc Diện* (`100% → 65% HP`, `1500..976 HP`)**: Hào quang đỏ thẫm `#ff3850`, `touch_damage = 20`. Luân phiên 3 pipeline cơ bản (#1 Liên Trảm, #2 Xung Kích, #3 Mưa Trụ) theo khoảng cách.
- **Phase 2 — *Cuồng Nộ Huyết Nguyệt* (`65% → 30% HP`, `975..451 HP`)**: Kích hoạt hoạt ảnh gầm bất tử `ASCEND_ROAR` (`cast_roar` + Hitstop + Sóng Xung Kích 3D), bầu trời hóa Huyết Nguyệt đỏ cam `#ff5824`, `touch_damage = 26`. Mở khóa **#4 Thiên Giáng Đoạt Mệnh**, **#5 Xoáy Tinh Vân Tử Thần**, và nâng cấp #1 thành quạt 3 sóng kiếm + #2 thành 3 nhịp lao liên hoàn (mở #6 khi máu xuống dưới 45%).
- **Phase 3 — *Thực Nhật Vĩnh Hằng* (`≤ 30% HP`, `450..1 HP`)**: Thăng hoa Thực Nhật bất tử (`cast_roar` + hào quang tím-huyết `#e038ff` + tint giáp `vec4(1.06, 0.90, 1.08, 1.0)` + Sóng Xung Kích Kép), `touch_damage = 32`, tăng tốc 30% nhịp ra chiêu, mở toàn lực **#6 Dịch Chuyển Ảnh Vũ**, xoáy đạn **xoắn kép 4 cánh ngược chiều**, 8 trụ Hắc Diện và để lại **Tàn Ảnh Ma 2D3D** sau mỗi cú lướt/nhảy/dịch chuyển.

## 6 Attack Pipeline Đa Giai Đoạn (`Telegraph → Windup → Execute → Aftermath → Recovery`)
1. **`BLOODMOON_CLEAVE` — *Liên Trảm Huyết Nguyệt*** (`cleave 8..11`): Thủ thế vung đại kiếm → lướt ngắn chém phóng 1 sóng [[vfx_sword_wave]] xuyên thấu (P1) hoặc quạt 3 sóng + đòn chém bồi chéo (P2/P3).
2. **`PHANTOM_CHARGE` — *Hư Không Xung Kích*** (`leap_slam 12` → `cleave 9..10` → `15`): Kẻ làn mũi tên cảnh báo trên mặt sàn 3D → lao tốc độ cao kèm Tàn Ảnh 2D3D & tia lửa hai bên (nối chuỗi 2 nhịp ở P1, 3 nhịp ở P2/P3) → phanh dậm tạo Sóng Xung Kích.
3. **`ABYSSAL_METEORS` — *Mưa Trụ Hắc Diện*** (`cast_roar 16..19`): Vận khí cầu Hư Không trên tay phụ → vẽ `4 / 6 / 8` **Vòng Cảnh Báo Nguy Hiểm 3D** đón đầu đường chạy người chơi → kích nổ thành **Trụ Hắc Diện 3D** trồi lên gây sát thương AoE diện rộng.
4. **`SKY_GUILLOTINE` — *Thiên Giáng Đoạt Mệnh*** (`leap_slam 12..15` — P2+): Nhún co nén (`squash`) → phóng vút lên không trung `7.4m` khóa vòng tâm theo người chơi → lao bổ thẳng đứng kiểu máy chém → giáng xuống tạo dư chấn, Sóng Xung Kích (né bằng Nhảy / [[skill_dash]]) + `8 / 12` mảnh đạn tỏa tròn.
5. **`ECLIPSE_VORTEX` — *Xoáy Tinh Vân Tử Thần*** (`cast_roar 16..19` — P2+): Bay lơ lửng `0.85m` mở khóa 6 loạt đạn [[vfx_void_orb]] xoáy 3 cánh đỏ (P2) hoặc **xoắn kép 4 cánh ngược chiều đỏ-tím** (P3), đồng thời triệu hồi [[mob_raider]] áp sát và chốt bằng Sóng Xung Kích.
6. **`RIFT_AMBUSH` — *Dịch Chuyển Ảnh Vũ*** (`cast_roar 16` → `cleave 8..11` — Late P2 / P3): Lưu lại tàn ảnh tím phân thân → dịch chuyển chớp nhoáng ra sau lưng/mạn sườn `4.4m` kèm vệt cảnh báo `0.42s` → chém X-slash tung 3 sóng [[vfx_sword_wave]] tốc độ cao + Sóng Xung Kích.

## Chiến Lợi Phẩm & Mở Khóa
- **Rớt trực tiếp**: [[item_core_crimson]] ×1, [[item_bar_aether]] ×6, [[item_potion_heal]] ×3, [[item_potion_mana]] ×2, [[sword_bloodmoon]] ×1, [[acc_warrior_emblem]] ×1.
- **Mở khóa tiến trình**: Cho phép tiến vào [[dungeon_07_molten_underforge]] đối đầu Gatekeeper [[boss_s7_magma_bastion_vulcan]]!

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Chúa Tể Hư Không Malakor 128×128 (20×24) đại tu: mũ ác quỷ có sừng mắt đỏ thẫm rực lửa + vương miện 5 mảnh thực nhật bay quanh, giáp sườn hắc diện chạm khắc vàng-đỏ với ấn tim Huyết Nguyệt, 4 cánh thiên thần sa ngã nhiều tầng lông hắc diện viền huyết quang có chọn lọc, và Đại Kiếm Huyết Nguyệt có rãnh máu khắc cổ ngữ.
- **Chiêu thức độc bản 3D**: 6 Attack Pipeline đa giai đoạn + bám độ cao 3D: Liên Trảm Huyết Nguyệt phóng Trăng Khuyết Đoạt Mệnh độc bản; Hư Không Xung Kích đa mục tiêu; Mưa Trụ Hắc Diện với Ấn Thực Nhật; Thiên Giáng Đoạt Mệnh; Xoáy Tinh Vân Tử Thần dùng Cầu Lửa Hư Không độc quyền; Dịch Chuyển Ảnh Vũ.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s6_malakor_blood_crescent]] (`Trăng Khuyết Đoạt Mệnh Huyết Nguyệt (S6 Malakor)`) + Ấn trận pháp sàn `sigil_s6.png`.
- **Nhạc nền đặc trưng**: `bgm_boss.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Thực Nhật Huyết Nguyệt` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s6_malakor_blood_crescent]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 LIÊN TRẢM HUYẾT NGUYỆT` · `#2 HƯ KHÔNG XUNG KÍCH` · `#3 MƯA TRỤ HẮC DIỆN` · `#4 THIÊN GIÁNG ĐOẠT MỆNH`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 XOÁY TINH VÂN TỬ THẦN` · `#6 DỊCH CHUYỂN ẢNH VŨ` · `#7 ĐẠI KIẾM HỒI TOÀN TRẢM` · `#8 LỒNG GIAM HẮC NGUYỆT`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 ĐÔI CÁNH QUỶ VƯƠNG QUÉT LỬA` · `#10 VẾT RÁCH HƯ KHÔNG CHÉO` · `#11 ẤN TIM HUYẾT TẾ` · `#12 THỰC NHẬT TUYỆT DIỆT`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_malakor.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
