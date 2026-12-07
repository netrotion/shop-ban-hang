---
id: boss_e6_pumpkin_dreadlord_samhain
entity_type: boss
name: Lãnh Chúa Bí Ngô Hắc Hỏa Samhain
boss_category: event
event_order: 6
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 12000
terraria_inspiration: Lấy cảm hứng từ Pumpking & Pumpkin Moon (Terraria) — sáng tạo thành Kỵ Sĩ Không Đầu cưỡi chiến mã lửa
  xanh gặt linh hồn trên sân 3D.
planned_summon: Sự Kiện Đêm Hội Trăng Máu Mùa Thu 15 Wave (kích hoạt bằng *Bí Ngô Hắc Hỏa* tại [[npc_mira_alchemist]]).
planned_loot:
- Lưỡi Hái Hắc Hỏa (Thành phần quan trọng để ghép Thiên Kiếm Aetherfall!)
- Roi Linh Hồn Hắc Ám (Vũ khí Triệu Hồi Sư tăng tốc đánh đệ tử)
- Nhẫn Chí Mạng Tối Thượng (+15% Crit & +25% Crit DMG)
- Chiến Mã Lửa Xanh (Thú cưỡi siêu tốc)
tags:
- boss
- boss/event
action_sheet_grid:
- 12
- 24
quad_size:
- 4.3
- 4.3
hit_radius: 1.8
sheet: res://assets/creatures/boss_e6_pumpkin_dreadlord_samhain
code_refs:
- tools/lib_boss_sculptor.py
- scripts/combat/projectile_3d.gd
- scripts/entities/boss_skills/boss_skills_e5_e7.gd
- scripts/entities/campaign_boss.gd
- scripts/core/campaign_roster.gd
- tools/bake_npcs_and_campaign_bosses.py
- tools/bake_boss_skill_vfx.py
- scripts/world/sky_and_backdrop.gd
- scripts/core/audio_manager.gd
uses_vfx:
- vfx_boss_e6_samhain_jack_lantern
sigil_tex: res://assets/vfx/boss_skills/sigil_e6.png
bgm_track: boss_carnival
arena_domain: Đêm Hội Bí Ngô Hắc Hỏa
---

# Lãnh Chúa Bí Ngô Hắc Hỏa Samhain (`boss_e6_pumpkin_dreadlord_samhain`)

> **Phân loại**: *Boss Sự Kiện / Tùy Chọn #6/7* (Không bắt buộc trong mạch truyện chính!)  
> **Giai đoạn đề xuất**: [[mode_3_hardmode]] · **HP dự kiến**: `12000 HP`  
> **Cách kích hoạt**: Sự Kiện Đêm Hội Trăng Máu Mùa Thu 15 Wave (kích hoạt bằng *Bí Ngô Hắc Hỏa* tại [[npc_mira_alchemist]]).  
> **Nguồn cảm hứng & Sáng tạo riêng**: Lấy cảm hứng từ Pumpking & Pumpkin Moon (Terraria) — sáng tạo thành Kỵ Sĩ Không Đầu cưỡi chiến mã lửa xanh gặt linh hồn trên sân 3D.

## 1. Cơ Chế Chiến Đấu & Điểm Độc Đáo
- **Cơ chế Sự Kiện 15 Wave**: Cày điểm hạ quái bí ngô & ma cây càng nhanh càng sớm chạm Wave 10–15 nơi Samhain xuất hiện liên tục (tỷ lệ rớt đồ tăng tới 100% ở Wave 15!).
- **Bộ Chiêu Thức**: Phi ngựa để lại tường lửa xanh, ném đầu bí ngô nảy nổ thành 8 tia lửa ma và vung lưỡi hái khổng lồ quét vòng cung 270°.

## 2. Chiến Lợi Phẩm Độc Quyền (Lý Do Đáng Cày!)
- Lưỡi Hái Hắc Hỏa (Thành phần quan trọng để ghép Thiên Kiếm Aetherfall!)
- Roi Linh Hồn Hắc Ám (Vũ khí Triệu Hồi Sư tăng tốc đánh đệ tử)
- Nhẫn Chí Mạng Tối Thượng (+15% Crit & +25% Crit DMG)
- Chiến Mã Lửa Xanh (Thú cưỡi siêu tốc)

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Lãnh Chúa Bí Ngô Hắc Hỏa 128×128: Chiến Mã Ác Mộng giáp xương hắc diện với chân khớp giải phẫu, xương sườn, mắt, bờm, móng & đuôi cháy Hắc Hỏa lục bảo; Kỵ Sĩ Không Đầu giáp gai áo choàng đỏ rượu rách có lửa hồn xanh bùng ở cổ; tay trái giơ cao Đầu Bí Ngô Jack-o'-Lantern chạm khắc mắt tam giác & nụ cười răng cưa rực lửa cam; tay phải vung Đại Lưỡi Hái Hắc Hỏa.
- **Chiêu thức độc bản 3D**: Chiến Mã Lửa Xanh Xung Phong phi nước đại rải vệt cầu lửa hồn dọc đường chạy; Gặt Linh Hồn 270° chém quạt lưỡi hái + ném Bom Bí Ngô cười quái dị; Bom Bí Ngô 8 Tia Ma kích nổ ấn Ngũ Giác Bí Ngô bắn tỏa 8 tia ma hỏa.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_e6_samhain_jack_lantern]] (`Bom Bí Ngô Hắc Hỏa Linh Hồn (E6 Samhain)`) + Ấn trận pháp sàn `sigil_e6.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_carnival.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Đêm Hội Bí Ngô Hắc Hỏa` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_world_events_and_endgame]] · [[npc_mira_alchemist]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_e6_samhain_jack_lantern]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 THIẾT KỴ ÁC MỘNG XUNG KÍCH` · `#2 NÉM ĐẦU BÍ NGÔ NẢY LỬA` · `#3 LƯỠI HÁI THU HOẠCH LINH HỒN` · `#4 ĐÀN DƠI ĐÊM HỘI MA`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 NGŨ GIÁC HẮC HỎA SAMHAIN` · `#6 LỒNG NGỰC CHIẾN MÃ PHUN LỬA` · `#7 BÍ NGÔ NỔ MẢNH CƯỜI RỢN` · `#8 LƯỠI HÁI BAY ĐOẠT HỒN`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 ĐÈN LỒNG MA DẪN LỐI` · `#10 CÚ DẬM MÓNG GUỐC U MINH` · `#11 KỴ SĨ BÓNG ĐÊM TẬP KÍCH` · `#12 ĐÊM HỘI BÍ NGÔ ĐOẠT MỆNH`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_e5_e7.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
