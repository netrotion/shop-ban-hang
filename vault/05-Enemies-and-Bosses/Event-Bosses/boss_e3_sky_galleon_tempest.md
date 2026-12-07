---
id: boss_e3_sky_galleon_tempest
entity_type: boss
name: Chiến Hạm Không Tặc Bão Tố Skydrake
boss_category: event
event_order: 3
campaign_mode: mode_2_pre_hardmode
status: implemented
max_hp: 2600
terraria_inspiration: Lấy cảm hứng từ Flying Dutchman / Pirate Invasion (Terraria) — sáng tạo thành Chiến Hạm Bay 3D thả neo
  câu xuống mặt sân.
planned_summon: Sự Kiện Bão Gió Lốc Xâm Lăng Thánh Địa (hoặc dùng *Cờ Hiệu Bão Tố* tại [[npc_mira_alchemist]]).
planned_loot:
- Nỏ Đại Bác Liên Thanh (Vũ khí Xạ Thủ Pre-Hardmode siêu mạnh)
- La Bàn Kho Báu Hoàng Kim (Tăng +35% vàng & hiện rương ẩn)
- Mũ Thuyền Trưởng Không Tặc
tags:
- boss
- boss/event
action_sheet_grid:
- 12
- 24
quad_size:
- 4.5
- 4.5
hit_radius: 1.95
sheet: res://assets/creatures/boss_e3_sky_galleon_tempest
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
- vfx_boss_e3_tempest_sky_cannonball
sigil_tex: res://assets/vfx/boss_skills/sigil_e3.png
bgm_track: boss_clockwork
arena_domain: Bầu Trời Bão Tố Không Tặc
---

# Chiến Hạm Không Tặc Bão Tố Skydrake (`boss_e3_sky_galleon_tempest`)

> **Phân loại**: *Boss Sự Kiện / Tùy Chọn #3/7* (Không bắt buộc trong mạch truyện chính!)  
> **Giai đoạn đề xuất**: [[mode_2_pre_hardmode]] · **HP dự kiến**: `2600 HP`  
> **Cách kích hoạt**: Sự Kiện Bão Gió Lốc Xâm Lăng Thánh Địa (hoặc dùng *Cờ Hiệu Bão Tố* tại [[npc_mira_alchemist]]).  
> **Nguồn cảm hứng & Sáng tạo riêng**: Lấy cảm hứng từ Flying Dutchman / Pirate Invasion (Terraria) — sáng tạo thành Chiến Hạm Bay 3D thả neo câu xuống mặt sân.

## 1. Cơ Chế Chiến Đấu & Điểm Độc Đáo
- **Phase 1**: Tàu bay lượn vòng ngoài rìa sân bắn đại bác bom hẹn giờ 3D (có thể đánh ngược bom bay trả lại thân tàu để gây sát thương chí mạng!) và thả lính không tặc.
- **Phase 2 (≤ 45% — Hạ Mỏ Neo Khổng Lồ)**: Thả mỏ neo nặng nề đập rung mặt sân 3D rồi tăng tốc quét gió lốc hất tung người chơi.

## 2. Chiến Lợi Phẩm Độc Quyền (Lý Do Đáng Cày!)
- Nỏ Đại Bác Liên Thanh (Vũ khí Xạ Thủ Pre-Hardmode siêu mạnh)
- La Bàn Kho Báu Hoàng Kim (Tăng +35% vàng & hiện rương ẩn)
- Mũ Thuyền Trưởng Không Tặc

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Chiến Hạm Không Tặc 128×128 thân tàu gỗ gụ tối màu đóng ván & viền đồng, khoang lái đuôi tàu có đèn lồng hổ phách, mũi tàu điêu khắc Đầu Rồng Vàng há hàm, 2 tầng buồm căng gió xanh bão-kem có nếp gấp vải đổ bóng & huy hiệu rồng vàng (không tự phát sáng), 2 tua-bin gió Aether hai mạn, 6 khẩu đại bác sắt và mỏ neo xích lớn.
- **Chiêu thức độc bản 3D**: Hạ Mỏ Neo Khổng Lồ lướt ngang mạn tàu nã đồng loạt pháo hai bên sườn; Loạt Đại Bác Bom 3D bay cao 2.6m dội mưa bom pháo cầu vồng chúc xuống; Bão Lốc Không Tặc rải thảm bom la bàn xuyên đấu trường.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_e3_tempest_sky_cannonball]] (`Đạn Đại Bác Không Tặc Aether (E3 Skydrake)`) + Ấn trận pháp sàn `sigil_e3.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_clockwork.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Bầu Trời Bão Tố Không Tặc` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_world_events_and_endgame]] · [[npc_mira_alchemist]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_e3_tempest_sky_cannonball]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 PHÁO HÔNG TỀ XẠ` · `#2 THẢ MỎ NEO NGHÌN CÂN` · `#3 HƠI THỞ ĐẦU RỒNG VÀNG` · `#4 ĐẠN PHÁO NẢY SÀN TÀU`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 CÁNH BUỒM BÃO TÁP` · `#6 MƯA PHÁO CỐI HẢI TẶC` · `#7 TUA-BIN KHÍ ĐỘNG QUÁ TẢI` · `#8 MŨI TÀU HÚC PHÁ BĂNG`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 THÙNG THUỐC SÚNG TRÔI DẠT` · `#10 ĐẠN XÍCH CẮT CỘT BUỒM` · `#11 ĐÈN LỒNG ĐÀI LÁI DẪN BẮN` · `#12 HẢI CHIẾN BÃO TỪ TINH GIỚI`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_e1_e4.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
