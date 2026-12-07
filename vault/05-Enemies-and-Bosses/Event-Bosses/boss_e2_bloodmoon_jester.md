---
id: boss_e2_bloodmoon_jester
entity_type: boss
name: Hề Rối Huyết Nguyệt Pierrot
boss_category: event
event_order: 2
campaign_mode: mode_1_begin_journey
status: implemented
max_hp: 920
terraria_inspiration: Lấy cảm hứng từ Mini-Boss Đêm Huyết Nguyệt (Terraria) — sáng tạo thành Bậc Thầy Rối Bóng Đêm cầm lá
  bài ma thuật.
planned_summon: Sự Kiện Đêm Huyết Nguyệt Sơ Cấp (10% mỗi đêm sau khi có `140 HP`, hoặc đốt *Nến Huyết Nguyệt* tại [[npc_mira_alchemist]]).
planned_loot:
- Áo Choàng Hút Máu Huyết Nguyệt (Hồi 4% sát thương gây ra!)
- Bộ Bài Ma Thuật (Vũ khí Pháp Sư/Xạ Thủ ném bài ngẫu nhiên hiệu ứng)
- Túi Ma Thuật (+10 ô hành trang vĩnh viễn)
tags:
- boss
- boss/event
action_sheet_grid:
- 12
- 24
quad_size:
- 3.1
- 3.1
hit_radius: 1.25
sheet: res://assets/creatures/boss_e2_bloodmoon_jester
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
- vfx_boss_e2_pierrot_crimson_card
sigil_tex: res://assets/vfx/boss_skills/sigil_e2.png
bgm_track: boss_carnival
arena_domain: Rạp Xiếc Đêm Huyết Sắc
---

# Hề Rối Huyết Nguyệt Pierrot (`boss_e2_bloodmoon_jester`)

> **Phân loại**: *Boss Sự Kiện / Tùy Chọn #2/7* (Không bắt buộc trong mạch truyện chính!)  
> **Giai đoạn đề xuất**: [[mode_1_begin_journey]] · **HP dự kiến**: `920 HP`  
> **Cách kích hoạt**: Sự Kiện Đêm Huyết Nguyệt Sơ Cấp (10% mỗi đêm sau khi có `140 HP`, hoặc đốt *Nến Huyết Nguyệt* tại [[npc_mira_alchemist]]).  
> **Nguồn cảm hứng & Sáng tạo riêng**: Lấy cảm hứng từ Mini-Boss Đêm Huyết Nguyệt (Terraria) — sáng tạo thành Bậc Thầy Rối Bóng Đêm cầm lá bài ma thuật.

## 1. Cơ Chế Chiến Đấu & Điểm Độc Đáo
- **Phase 1**: Nhảy lộn nhào ném quạt 5 lá bài huyết sắc nổ chậm trên mặt đất và kéo dây rối làm đổi hướng di chuyển tạm thời nếu trúng bùa.
- **Phase 2 (≤ 50% — Sân Khấu Ảo Ảnh)**: Tách làm 3 con rối cười vang (con thật có chuông mũ phát sáng đỏ!), liên tục dịch chuyển sau lưng người chơi.

## 2. Chiến Lợi Phẩm Độc Quyền (Lý Do Đáng Cày!)
- Áo Choàng Hút Máu Huyết Nguyệt (Hồi 4% sát thương gây ra!)
- Bộ Bài Ma Thuật (Vũ khí Pháp Sư/Xạ Thủ ném bài ngẫu nhiên hiệu ứng)
- Túi Ma Thuật (+10 ô hành trang vĩnh viễn)

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Hề Rối Huyết Nguyệt 112×112 mặt nạ sứ Venice cười quái dị có mắt đỏ rực & giọt lệ sơn, mũ hề 3 đuôi chuông vàng, áo đuôi tôm sọc quả trám đỏ-đen tay phồng cổ xếp nếp, khung gỗ điều khiển rối chạm vàng có dây nối và quạt 5 Lá Bài Tarot Huyết Sắc lớn.
- **Chiêu thức độc bản 3D**: Dây Rối Ảo Ảnh nhảy dịch chuyển ziczac ném loạt 3 lá bài mỗi lần đáp; Quạt 5 Lá Bài Huyết Sắc chia quạt 5/7 lá bài sắc lẹm đa tốc độ; Sân Khấu Phân Thân để lại 2 tàn ảnh hề + bẫy 4 góc chất Rô-Bích.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_e2_pierrot_crimson_card]] (`Lá Bài Tarot Huyết Sắc (E2 Pierrot)`) + Ấn trận pháp sàn `sigil_e2.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_carnival.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Rạp Xiếc Đêm Huyết Sắc` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_world_events_and_endgame]] · [[npc_mira_alchemist]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_e2_pierrot_crimson_card]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 QUẠT BÀI TAROT TỬ THẦN` · `#2 DÂY RỐI GIẬT NGƯỢC` · `#3 HỘP NHẠC BẤT NGỜ` · `#4 ĐIỆU NHÀO LỘN QUẢ TRÁM`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 PHÂN THÂN SÂN KHẤU KỊCH` · `#6 CHUÔNG VÀNG LENG KENG` · `#7 BỐN CHẤT BÀI ĐỊNH MỆNH` · `#8 DÂY TƠ RỐI CẮT CHÉO`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 NỤ CƯỜI MẶT NẠ SỨ` · `#10 ĐIỆU VAN XOÁY HUYẾT NGUYỆT` · `#11 MÀN KỊCH ĐẢO NGƯỢC` · `#12 ĐÊM DIỄN CUỐI CÙNG DƯỚI TRĂNG MÁU`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_e1_e4.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
