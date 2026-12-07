---
id: boss_e4_mirage_sand_sphinx
entity_type: boss
name: Nhân Sư Ảo Ảnh Cát Vàng Aurea
boss_category: event
event_order: 4
campaign_mode: mode_2_pre_hardmode
status: implemented
max_hp: 3100
terraria_inspiration: Ý tưởng hoàn toàn độc bản kết hợp Boss chiến đấu + giải đố nhanh ánh sáng 3D kiểu hầm mộ sa mạc!
planned_summon: Sự Kiện Bão Cát Hoàng Hôn / Giải Đố Bia Cổ (hoặc dùng *Đồng Hồ Cát Cổ* tại [[npc_mira_alchemist]]).
planned_loot:
- Giày Lướt Bão Cát (Tăng tốc chạy + lướt trên cát/nước)
- Pháp Khí Lốc Xoáy Sa Mạc (Vũ khí Pháp Sư gom quái cực đỉnh cho farm Hầm Ngục!)
- Bùa Miễn Nhiễm Làm Chậm
tags:
- boss
- boss/event
action_sheet_grid:
- 12
- 24
quad_size:
- 3.8
- 3.8
hit_radius: 1.6
sheet: res://assets/creatures/boss_e4_mirage_sand_sphinx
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
- vfx_boss_e4_sphinx_ankh_sandblade
sigil_tex: res://assets/vfx/boss_skills/sigil_e4.png
bgm_track: boss_abyss_eclipse
arena_domain: Ảo Ảnh Hoàng Hôn Sa Mạc
---

# Nhân Sư Ảo Ảnh Cát Vàng Aurea (`boss_e4_mirage_sand_sphinx`)

> **Phân loại**: *Boss Sự Kiện / Tùy Chọn #4/7* (Không bắt buộc trong mạch truyện chính!)  
> **Giai đoạn đề xuất**: [[mode_2_pre_hardmode]] · **HP dự kiến**: `3100 HP`  
> **Cách kích hoạt**: Sự Kiện Bão Cát Hoàng Hôn / Giải Đố Bia Cổ (hoặc dùng *Đồng Hồ Cát Cổ* tại [[npc_mira_alchemist]]).  
> **Nguồn cảm hứng & Sáng tạo riêng**: Ý tưởng hoàn toàn độc bản kết hợp Boss chiến đấu + giải đố nhanh ánh sáng 3D kiểu hầm mộ sa mạc!

## 1. Cơ Chế Chiến Đấu & Điểm Độc Đáo
- **Phase 1**: Tạo bão cát thu hẹp tầm nhìn, triệu hồi cột cát xoáy di chuyển chậm và phóng lưỡi liềm cát 8 hướng.
- **Phase 2 (≤ 50% — Khiên Câu Đố Ánh Sáng)**: Aurea dựng Khiên Cát Bất Tử và thắp sáng thứ tự `3 Bia Cổ` quanh đấu trường — người chơi chạm đúng thứ tự trong 8 giây sẽ đập vỡ khiên & khiến Boss nhận gấp đôi sát thương!

## 2. Chiến Lợi Phẩm Độc Quyền (Lý Do Đáng Cày!)
- Giày Lướt Bão Cát (Tăng tốc chạy + lướt trên cát/nước)
- Pháp Khí Lốc Xoáy Sa Mạc (Vũ khí Pháp Sư gom quái cực đỉnh cho farm Hầm Ngục!)
- Bùa Miễn Nhiễm Làm Chậm

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Nhân Sư Ảo Ảnh Cát Vàng 128×128 sư tử cái sa thạch vàng cơ bắp uy nghi có móng vuốt vàng, khăn trùm Pharaoh Nemes sọc Lưu Ly-Vàng + Rắn Hổ Mang Uraeus, khuôn mặt Nữ Hoàng Pharaoh mắt kẻ kohl ngọc lam sáng, vòng cổ Usekh, đôi cánh Chim Ưng nhiều lớp lông vàng-ngọc lam và 3 cột bia Ankh xoay quanh.
- **Chiêu thức độc bản 3D**: Lưỡi Liềm Cát 8 Hướng vồ nhảy tung 8 lưỡi liềm Ankh 8 phương; Khiên Bia Cổ Ánh Sáng bắn đội hình chữ V mũi tên Kim Tự Tháp; Cột Cát Xoáy Sa Mạc triệu hồi tam giác cột cát Mắt Horus + dịch chuyển ảo ảnh.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_e4_sphinx_ankh_sandblade]] (`Lưỡi Liềm Cát Phù Hiệu Ankh (E4 Aurea)`) + Ấn trận pháp sàn `sigil_e4.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_abyss_eclipse.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Ảo Ảnh Hoàng Hôn Sa Mạc` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_world_events_and_endgame]] · [[npc_mira_alchemist]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_e4_sphinx_ankh_sandblade]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 BỐN CỘT ĐÁ OBELISK VƯƠNG TRIỀU` · `#2 BÃO CÁT SA MẠC CUỐN` · `#3 ẢO ẢNH ỐC ĐẢO` · `#4 VŨ TIỄN CHIM ƯNG VÀNG`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 ÁNH NHÌN RẮN THẦN URAEUS` · `#6 CÁT LÚN KIM TỰ THÁP` · `#7 CÚ VỒ SƯ TỬ HOÀNG GIA` · `#8 PHÙ ĐIÊU ANKH HỒI TRIỀU`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 LÍNH CANH TƯỢNG CÁT` · `#10 LỜI NGUYỀN MỘ CỔ PHARAOH` · `#11 MẶT TRỜI SA MẠC THIÊU ĐỐT` · `#12 PHÁN QUYẾT NỮ VƯƠNG AI CẬP`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_e1_e4.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
