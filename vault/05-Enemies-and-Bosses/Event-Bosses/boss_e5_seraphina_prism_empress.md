---
id: boss_e5_seraphina_prism_empress
entity_type: boss
name: Nữ Đế Khúc Xạ Cầu Vồng Seraphina
boss_category: event
event_order: 5
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 13500
terraria_inspiration: Lấy cảm hứng từ Empress of Light (Terraria) — sáng tạo thành Thiên Thần Khúc Xạ 2D3D với vũ điệu đạn
  cầu vồng đồng bộ nhịp nhạc & thử thách Ban Ngày 1-Hit!
planned_summon: Sự Kiện Đêm Đom Đóm Tinh Quang (đốt *Lồng Đèn Đom Đóm Khúc Xạ* tại [[npc_mira_alchemist]] — có thể cố tình
  gọi vào **Ban Ngày** để mở Chế Độ Tử Thần!).
planned_loot:
- Thánh Kiếm Tinh Quang Tự Hành (100% rơi khi hạ vào Ban Ngày — vũ khí Triệu Hồi mạnh nhất game!)
- Cánh Khúc Xạ Cầu Vồng
- Nhạc Khúc Lăng Kính (Vũ khí Pháp Sư bắn cầu vồng xuyên mục tiêu)
- Vương Miện Ánh Sáng (Phụ kiện tăng độ sáng toàn màn hình)
tags:
- boss
- boss/event
action_sheet_grid:
- 12
- 24
quad_size:
- 3.8
- 3.8
hit_radius: 1.5
sheet: res://assets/creatures/boss_e5_seraphina_prism_empress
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
- vfx_boss_e5_seraphina_prism_lance
sigil_tex: res://assets/vfx/boss_skills/sigil_e5.png
bgm_track: boss_empress
arena_domain: Cực Quang Cầu Vồng Khúc Xạ
---

# Nữ Đế Khúc Xạ Cầu Vồng Seraphina (`boss_e5_seraphina_prism_empress`)

> **Phân loại**: *Boss Sự Kiện / Tùy Chọn #5/7* (Không bắt buộc trong mạch truyện chính!)  
> **Giai đoạn đề xuất**: [[mode_3_hardmode]] · **HP dự kiến**: `13500 HP`  
> **Cách kích hoạt**: Sự Kiện Đêm Đom Đóm Tinh Quang (đốt *Lồng Đèn Đom Đóm Khúc Xạ* tại [[npc_mira_alchemist]] — có thể cố tình gọi vào **Ban Ngày** để mở Chế Độ Tử Thần!).  
> **Nguồn cảm hứng & Sáng tạo riêng**: Lấy cảm hứng từ Empress of Light (Terraria) — sáng tạo thành Thiên Thần Khúc Xạ 2D3D với vũ điệu đạn cầu vồng đồng bộ nhịp nhạc & thử thách Ban Ngày 1-Hit!

## 1. Cơ Chế Chiến Đấu & Điểm Độc Đáo
- **Chế Độ Ban Đêm (Chuẩn)**: Vũ điệu đạn đạo cầu vồng có nhịp điệu cực đẹp mắt — tia lăng kính chéo hình sao, vòng giáo ánh sáng đuổi theo quỹ đạo cong, đòi hỏi bay lượn 3D mượt mà.
- **Chế Độ Giữa Trưa Nắng Gắt (Thử Thách Kỹ Năng Đỉnh Cao!)**: Mọi đòn đánh của Seraphina phát ánh sáng chói lòa gây **9999 sát thương (1-Hit KO!)** — nhưng nếu hạ gục hoàn hảo 100% sát thương vào Ban Ngày sẽ chắc chắn rớt **Thánh Kiếm Tinh Quang Tự Hành**!

## 2. Chiến Lợi Phẩm Độc Quyền (Lý Do Đáng Cày!)
- [[summon_terraprisma]] — Thánh Kiếm Quang Lăng Terraprisma (100% rơi khi hạ Seraphina — vũ khí Triệu Hồi Summoner mạnh nhất game, gọi tối đa 13 kiếm cầu vồng!)
- Cánh Khúc Xạ Cầu Vồng
- Nhạc Khúc Lăng Kính (Vũ khí Pháp Sư bắn cầu vồng xuyên mục tiêu)
- Vương Miện Ánh Sáng (Phụ kiện tăng độ sáng toàn màn hình)

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: Nữ Đế Khúc Xạ Cầu Vồng 128×128 đại tu tuyệt mỹ: khuôn mặt thanh tú mắt hồng-cyan phát quang dịu, mái tóc dài hồng cực quang bay bồng, Vương Miện Mặt Trời 5 đỉnh kim cương-vàng, áo giáp Valkyrie vàng hồng-tím ngọc trên váy lụa sao nhiều tầng (xóa hoàn toàn hình nón trắng & dáng T-pose), đôi tay múa uyển chuyển, 4 đại cánh Bướm Kính Màu viền tối ôm các ô màu hồng-vàng-ngọc lam tinh xảo và 4 thanh kiếm lăng kính lơ lửng.
- **Chiêu thức độc bản 3D**: Vũ Điệu Giáo Ánh Sáng bay cao 2.4m triệu hồi hàng Thánh Thương Hồ Điệp Cầu Vồng nhắm 3D thẳng vào vị trí người chơi; Lăng Kính Hình Sao nở hoa 8 cánh đổi 5 sắc cầu vồng; Thử Thách Khúc Xạ Cầu Vồng kết hợp ấn sao 8 cánh & vũ điệu lướt tàn ảnh bướm (Ban ngày hóa Kim Quang Tử Thần!).
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_e5_seraphina_prism_lance]] (`Thánh Thương Hồ Điệp Cầu Vồng (E5 Seraphina)`) + Ấn trận pháp sàn `sigil_e5.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_empress.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Cực Quang Cầu Vồng Khúc Xạ` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_world_events_and_endgame]] · [[npc_mira_alchemist]] · [[summon_terraprisma]] · [[vfx_terraprisma_blade]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_e5_seraphina_prism_lance]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 THÁNH KIẾM PHÙ KHÔNG` · `#2 CẦU VỒNG VĨNH CỬU` · `#3 VŨ ĐIỆU THÁI DƯƠNG` · `#4 ĐẠN KHÚC XẠ TRUY TÂM`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 CÁNH BƯỚM LƯỚT ÁNH SÁNG` · `#6 LƯỠI KIẾM MẶT TRỜI XUYÊN PHÁ` · `#7 BỤI PHẤN CỰC QUANG` · `#8 GƯƠNG KÍNH MÀU PHẢN XẠ`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 ĐÓA HOA ÁNH SÁNG NỞ` · `#10 DẢI LỤA THIÊN NỮ` · `#11 MƯA SAO CỰC QUANG` · `#12 BẢN GIAO HƯỞNG NỮ HOÀNG ÁNH SÁNG`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_e5_e7.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
