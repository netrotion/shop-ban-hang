---
id: boss_s2_astral_watcher_oculus
entity_type: boss
name: Nhãn Tinh Canh Gác Orbis
boss_category: story
story_order: 2
campaign_mode: mode_1_begin_journey
dungeon_portal: dungeon_02_rusted_quarry
status: implemented
max_hp: 780
terraria_inspiration: Lấy cảm hứng từ Eye of Cthulhu (Terraria) — sáng tạo thành cỗ máy thiên văn cổ đại bằng đồng thau &
  con ngươi tinh vân tím.
planned_loot:
- 'Mảnh Ấn Khởi Nguyên #2'
- Khiên Lướt Orbis (Cho phép húc phản đòn khi nhấn Shift)
- Thấu Kính Tinh Vân (Nguyên liệu chế Cung & Trượng Tinh Giới)
- Thỏi Sắt + Mảnh Trái Tim Pha Lê
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 3.2
- 3.2
hit_radius: 1.3
sheet: res://assets/creatures/boss_s2_astral_watcher_oculus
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
- vfx_boss_s2_astral_eye_ray
sigil_tex: res://assets/vfx/boss_skills/sigil_s2.png
bgm_track: boss_crypt
arena_domain: Tinh Vân Thiên Văn Cổ
---

# Nhãn Tinh Canh Gác Orbis (`boss_s2_astral_watcher_oculus`)

> **Phân loại**: **Boss Hành Trình Chính #2/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_1_begin_journey]] · **Cổng Hầm Ngục**: [[dungeon_02_rusted_quarry]] · **HP dự kiến**: `780 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ Eye of Cthulhu (Terraria) — sáng tạo thành cỗ máy thiên văn cổ đại bằng đồng thau & con ngươi tinh vân tím.

## 1. Hình Ảnh & Phong Cách 2D3D
- Quả cầu cơ học vỏ đồng khắc vòng sao bao bọc con ngươi pha lê tím khổng lồ (`96×96` 2D3D), xoay theo góc nhìn 3D.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (100% → 55%)**: Bay lượn ở độ cao trung bình (tận dụng cơ chế đa góc nhìn nghiêng dưới!), thả 4 Vệ Tinh Mắt Nhỏ và bắn loạt tia sao chậm theo vòng tròn.
- **Phase 2 (≤ 55% — Vỏ Đồng Vỡ Tung)**: Lớp giáp đồng tách ra để lộ đồng tử tinh vân rực sáng, quét **Tia Laser Thiên Văn 270°** buộc người chơi chạy vòng theo chiều kim đồng hồ, sau đó lao húc 3 nhịp liên tiếp có đường kẻ đỏ cảnh báo!

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Mảnh Ấn Khởi Nguyên #2
- Khiên Lướt Orbis (Cho phép húc phản đòn khi nhấn Shift)
- Thấu Kính Tinh Vân (Nguyên liệu chế Cung & Trượng Tinh Giới)
- Thỏi Sắt + Mảnh Trái Tim Pha Lê

## 4. Phần Thưởng Tiến Trình
- Mở khóa [[dungeon_03_whispering_catacombs]] và mở bán Đá Dịch Chuyển tại [[npc_bobo_merchant]].

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Nhãn Cầu Thiên Văn 112×112 bọc vỏ đồng cổ khắc cổ ngữ, mống mắt tinh vân chàm-tím với đồng tử khe sao rực sáng, 2 vòng thiên cầu đồng quay ngược chiều nạm ngọc sao và 4 xúc tu cánh quang học.
- **Chiêu thức độc bản 3D**: Húc Đồng Tử 3 Nhịp bổ nhào đa độ cao 2.4m→0.7m; Quét Laser Thiên Văn 270° phóng liên thanh tia mắt quét vòng tròn; Vệ Tinh Tinh Vân vẽ ấn thiên văn quanh mục tiêu + tia sao bổ từ trên cao.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s2_astral_eye_ray]] (`Tia Nhãn Tinh Thiên Văn (S2 Orbis)`) + Ấn trận pháp sàn `sigil_s2.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_crypt.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Tinh Vân Thiên Văn Cổ` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s2_astral_eye_ray]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 TIA TỬ QUANG QUÉT VÒNG` · `#2 ĐỒNG TỬ TRUY KÍCH` · `#3 TÁM XÚC TU NHÃN CẦU` · `#4 KÍNH THIÊN VĂN HỘI TỤ`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 NHÃN CẦU THÁM THÍNH` · `#6 LĂNG KÍNH KHÚC XẠ GẤP KHÚC` · `#7 VÒNG BÁNH RĂNG THIÊN CẦU` · `#8 ÁNH NHÌN HÓA ĐÁ`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 CHỚP MẮT KHÔNG GIAN` · `#10 THẬP TỰ TINH ĐỒ` · `#11 MƯA SAO BĂNG NHÃN TINH` · `#12 THIÊN NHÃN TOÀN TRI`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s1_s4.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
