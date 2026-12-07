---
id: boss_s12_aetherion_eternal_architect
entity_type: boss
name: Vô Cực Tinh Thần Aetherion (FINAL BOSS — PHÁ ĐẢO)
boss_category: story
story_order: 12
campaign_mode: mode_3_hardmode
dungeon_portal: dungeon_12_throne_of_eternity
status: implemented
max_hp: 26000
terraria_inspiration: Lấy cảm hứng từ quy mô choáng ngợp của Moon Lord (Terraria) — sáng tạo độc bản thành Đấng Kiến Tạo Tinh
  Giới nửa thần giáp vàng trắng nửa tinh vân hư không.
planned_loot:
- Lõi Vô Cực Aetherion (Nguyên liệu tối thượng ghép Thiên Kiếm Aetherfall!)
- Vũ Khí Thần Khí Cuối cho 4 Nhánh (Kiếm Sao Băng / Súng Siêu Tân Tinh / Lăng Kính Vô Cực / Ấn Tinh Linh Tối Thượng)
- Cánh Kiến Tạo Vô Cực (Bay không giới hạn thời gian!)
- 'Danh Hiệu: Chúa Tể Tinh Giới & Chìa Khóa Tháp Vô Tận'
tags:
- boss
- boss/story
action_sheet_grid:
- 12
- 24
quad_size:
- 4.8
- 4.8
hit_radius: 2.05
sheet: res://assets/creatures/boss_s12_aetherion_eternal_architect
code_refs:
- tools/lib_boss_sculptor.py
- scripts/combat/projectile_3d.gd
- scripts/entities/boss_skills/boss_skills_s10_s12.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
- tools/bake_boss_skill_vfx.py
- scripts/world/sky_and_backdrop.gd
- scripts/core/audio_manager.gd
uses_vfx:
- vfx_boss_s12_aetherion_cosmic_comet
sigil_tex: res://assets/vfx/boss_skills/sigil_s12.png
bgm_track: boss_cosmic_final
arena_domain: Cõi Vĩnh Hằng Đấng Kiến Tạo
---

# Vô Cực Tinh Thần Aetherion (FINAL BOSS — PHÁ ĐẢO) (`boss_s12_aetherion_eternal_architect`)

> **Phân loại**: **Boss Hành Trình Chính #12/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[mode_3_hardmode]] · **Cổng Hầm Ngục**: [[dungeon_12_throne_of_eternity]] · **HP dự kiến**: `26000 HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: Lấy cảm hứng từ quy mô choáng ngợp của Moon Lord (Terraria) — sáng tạo độc bản thành Đấng Kiến Tạo Tinh Giới nửa thần giáp vàng trắng nửa tinh vân hư không.

## 1. Hình Ảnh & Phong Cách 2D3D
- Thực thể thần thánh khổng lồ (`160×160` thân chính + 2 Bàn Tay Thần Khí độc lập) nổi lên sau rìa đấu trường kính sao, tỏa hào quang vàng-lam-tím 2D3D tuyệt đỉnh.

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
- **Phase 1 (Phá Hủy 3 Ấn Thần Khí — 100% → 60%)**: Phải lần lượt phá hủy **Tay Trái (Kiếm Sao Chổi quét mặt sân)**, **Tay Phải (Lồng Giam Trọng Lực & đạn cầu tinh vân)** và **Con Mắt Tinh Hà Giữa Trán (Tia Quang Phổ Tử Thần quét 180° — né bằng bay vòng qua đỉnh đầu!)**.
- **Phase 2 (Mở Trái Tim Nguyên Thủy — 60% → 20%)**: Ba Ấn vỡ biến thành 3 Hồn Tinh Hà độc lập liên tục quấy rối, trong khi **Trái Tim Nguyên Thủy** ở ngực Aetherion mở ra nhận sát thương chính! Mặt sàn kính sao luân phiên nứt vỡ và tái tạo theo nhịp nhạc.
- **Phase 3 (Đại Hồng Thủy Tinh Quang — ≤ 20% HP)**: Nhạc chuyển cao trào giao hưởng 16-bit, Aetherion gom toàn bộ tinh vân kéo người chơi về tâm và tung **Vòng Xoáy Thiên Hà Đa Tầng** — đòi hỏi kết hợp nhuần nhuyễn Cánh 3D, [[skill_dash]] và toàn lực hỏa lực để tung đòn kết liễu **PHÁ ĐẢO**!

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
- Lõi Vô Cực Aetherion (Nguyên liệu tối thượng ghép Thiên Kiếm Aetherfall!)
- Vũ Khí Thần Khí Cuối cho 4 Nhánh (Kiếm Sao Băng / Súng Siêu Tân Tinh / Lăng Kính Vô Cực / Ấn Tinh Linh Tối Thượng)
- Cánh Kiến Tạo Vô Cực (Bay không giới hạn thời gian!)
- Danh Hiệu: Chúa Tể Tinh Giới & Chìa Khóa Tháp Vô Tận

## 4. Phần Thưởng Tiến Trình
- **CHÍNH THỨC PHÁ ĐẢO GAME (CAMPAIGN CLEAR)!** Mở Credits Vinh Danh, mở công thức **Thiên Kiếm Aetherfall** và **Tháp Vô Tận 100 Tầng** tại [[npc_chronos_gatekeeper]]!

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: FINAL BOSS Vô Cực Tinh Thần Aetherion 128×128: giáp thần chia đôi Lam Ngọc Hoàng Kim & Tinh Vân Tử Thạch (tông kim loại sâu sắc nét, không cháy trắng), đầu đội vương miện thiên sứ có mắt sao & Con Mắt Thứ Ba trên trán, 6 đại cánh Thiên Thần nhiều tầng lông vàng/cyan/tím có đầu lông phát quang, Hào Quang Hoàng Đạo 12 sao xoay vòng, hai tay thánh tích cầm Đại Kiếm Sao Chổi & Hố Đen Thiên Hà.
- **Chiêu thức độc bản 3D**: Kiếm Sao Chổi Quét Sân dịch chuyển biên đấu trường chém quạt 5 Đại Kiếm Sao Chổi + sóng xung kích kép; Quang Phổ Con Mắt Tinh Hà xoáy thiên hà 6 nhánh ngược chiều + sao chổi 3D đuổi độ cao; Đại Hồng Thủy Tinh Quang khai ấn 12 chòm sao + mưa thiên thạch từ độ cao 9m.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_s12_aetherion_cosmic_comet]] (`Đại Kiếm Sao Chổi Tinh Hà (S12 Aetherion)`) + Ấn trận pháp sàn `sigil_s12.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_cosmic_final.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Cõi Vĩnh Hằng Đấng Kiến Tạo` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_s12_aetherion_cosmic_comet]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 SÁU CÁNH THIÊN SỨ PHÓNG VŨ` · `#2 QUỸ ĐẠO SAO THỔ` · `#3 CHÒM SAO KIẾN TẠO` · `#4 LỖ ĐEN KỲ DỊ`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 ĐẠI KIẾM TINH HÀ TRẢM` · `#6 MƯA SAO CHỔI THIÊN ĐỈNH` · `#7 CON MẮT THỨ BA TOÀN THẤU` · `#8 LA BÀN HOÀNG ĐẠO 12 CUNG`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 BƯỚC NHẢY SIÊU KHÔNG GIAN` · `#10 TINH VÂN PHÂN TÁCH` · `#11 CÁNH CỔNG THIÊN GIỚI` · `#12 BẢN THIẾT KẾ VŨ TRỤ VĨNH HẰNG`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_s10_s12.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
