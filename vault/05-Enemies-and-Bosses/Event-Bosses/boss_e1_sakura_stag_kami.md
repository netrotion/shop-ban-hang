---
id: boss_e1_sakura_stag_kami
entity_type: boss
name: Tinh Linh Hươu Anh Đào Hanami
boss_category: event
event_order: 1
campaign_mode: mode_1_begin_journey
status: implemented
max_hp: 680
terraria_inspiration: Lấy cảm hứng từ Boss Sinh Cảnh/Thời Tiết như Deerclops (Terraria) — sáng tạo theo mỹ học HD-2D thơ mộng
  với sừng pha lê anh đào.
planned_summon: Sự Kiện Đêm Đom Đóm / Mùa Hoa Anh Đào (tự nhiên hoặc đốt *Hương Hoa Anh Đào* tại [[npc_mira_alchemist]]).
planned_loot:
- Cung Hoa Anh Đào (Bắn mũi tên tách thành 3 cánh hoa truy đuổi)
- Tù Và Lộc Thần (Thú cưỡi chạy nhanh + nhảy đôi cực đẹp)
- Cành Hoa Vĩnh Cửu (Trang trí Thánh Địa & tăng +10% tốc độ hồi máu gần đó)
tags:
- boss
- boss/event
action_sheet_grid:
- 12
- 24
quad_size:
- 3.6
- 3.6
hit_radius: 1.45
sheet: res://assets/creatures/boss_e1_sakura_stag_kami
code_refs:
- tools/lib_boss_sculptor.py
- scripts/combat/projectile_3d.gd
- scripts/entities/boss_skills/boss_skills_e1_e4.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
- tools/bake_boss_skill_vfx.py
- scripts/world/sky_and_backdrop.gd
- scripts/core/audio_manager.gd
uses_vfx:
- vfx_boss_e1_hanami_sakura_petal
sigil_tex: res://assets/vfx/boss_skills/sigil_e1.png
bgm_track: boss_royal
arena_domain: Chiều Xuân Hoa Anh Đào
---

# Tinh Linh Hươu Anh Đào Hanami (`boss_e1_sakura_stag_kami`)

> **Phân loại**: *Boss Sự Kiện / Tùy Chọn #1/7* (Không bắt buộc trong mạch truyện chính!)  
> **Giai đoạn đề xuất**: [[mode_1_begin_journey]] · **HP dự kiến**: `680 HP`  
> **Cách kích hoạt**: Sự Kiện Đêm Đom Đóm / Mùa Hoa Anh Đào (tự nhiên hoặc đốt *Hương Hoa Anh Đào* tại [[npc_mira_alchemist]]).  
> **Nguồn cảm hứng & Sáng tạo riêng**: Lấy cảm hứng từ Boss Sinh Cảnh/Thời Tiết như Deerclops (Terraria) — sáng tạo theo mỹ học HD-2D thơ mộng với sừng pha lê anh đào.

## 1. Cơ Chế Chiến Đấu & Điểm Độc Đáo
- **Phase 1**: Phi nước đại tạo vệt cánh hoa phát sáng trên cỏ 3D, gõ móng gọi 5 cột rễ hoa bật lên từ vị trí người chơi đứng 0.8 giây trước.
- **Phase 2 (≤ 45% — Bão Cánh Hoa Xoay Chiều)**: Tạo vòng bão cánh hoa xoay quanh đấu trường, đổi chiều đột ngột mỗi 4 giây — đánh thưởng sự linh hoạt!

## 2. Chiến Lợi Phẩm Độc Quyền (Lý Do Đáng Cày!)
- Cung Hoa Anh Đào (Bắn mũi tên tách thành 3 cánh hoa truy đuổi)
- Tù Và Lộc Thần (Thú cưỡi chạy nhanh + nhảy đôi cực đẹp)
- Cành Hoa Vĩnh Cửu (Trang trí Thánh Địa & tăng +10% tốc độ hồi máu gần đó)

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Tinh Linh Hươu Anh Đào 128×128 tạo hình Kỳ Lân/Hươu Thần giải phẫu thanh thoát với khớp gối gập tự nhiên, bộ lông ngọc trai ánh hồng, yên đền Thần Đạo đỏ-vàng có chuông vàng, mắt ngọc bích dịu dàng, đuôi hoa bay và cặp gạc gỗ pha lê nhiều nhánh trĩu cụm hoa anh đào 3D.
- **Chiêu thức độc bản 3D**: Phi Nước Đại Cánh Hoa phóng nhảy mềm mại rải vệt cánh hoa anh đào; Bão Cánh Hoa Xoay Chiều thổi lốc xoáy hoa hồng-ngọc bích; 5 Cột Rễ Anh Đào vẽ ấn Ngũ Giác Hoa Đào bùng nổ quanh người chơi.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_e1_hanami_sakura_petal]] (`Vũ Điệu Cánh Hoa Anh Đào Linh Phong (E1 Hanami)`) + Ấn trận pháp sàn `sigil_e1.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_royal.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Chiều Xuân Hoa Anh Đào` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_world_events_and_endgame]] · [[npc_mira_alchemist]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_e1_hanami_sakura_petal]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 BƯỚC NHẢY KỲ LÂN ĐẠP MÂY` · `#2 CƠN LỐC CÁNH HOA ANH ĐÀO` · `#3 NGŨ GIÁC LINH ĐÀN SHINTO` · `#4 TIẾNG CHUÔNG ĐỀN THẦN SUZU`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 LỘC GIÁC XUNG PHONG` · `#6 MƯA HOA XUÂN RƠI` · `#7 DÂY THỪNG THIÊNG SHIMENAWA` · `#8 LINH HỒN RỪNG XUÂN`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 CÀNH ĐÀO ĐÂM CHỒI` · `#10 VŨ ĐIỆU GIÓ XUÂN XOÁY` · `#11 ÁNH NGỌC BÍCH THẦN THÚ` · `#12 BÁCH HOA KHAI XUÂN THẦN LỘC`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_e1_e4.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
