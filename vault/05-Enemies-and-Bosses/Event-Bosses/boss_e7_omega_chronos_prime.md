---
id: boss_e7_omega_chronos_prime
entity_type: boss
name: Nguyên Mẫu Hư Không Omega-Zero (Superboss Ẩn Hậu Phá Đảo)
boss_category: event
event_order: 7
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 45000
terraria_inspiration: Superboss ẩn hoàn toàn độc bản dành cho người chơi đã phá đảo và rèn xong *Thiên Kiếm Aetherfall*, lấy
  cảm hứng từ thử thách Boss Rush endgame.
planned_summon: 'Sự Kiện Hậu Phá Đảo: Vượt qua Tầng 100 **Tháp Vô Tận (Boss Rush)** tại [[npc_chronos_gatekeeper]] sau khi
  đã hạ [[boss_s12_aetherion_eternal_architect]].'
planned_loot:
- Hào Quang Vĩnh Cửu (Hiệu ứng 2D3D thiên hà quanh nhân vật)
- Tượng Vàng Omega-Zero trưng bày Quảng Trường Thánh Địa
- Chứng Nhận 100% True Completion — Huyền Thoại Aetherfall
tags:
- boss
- boss/event
action_sheet_grid:
- 12
- 24
quad_size:
- 4.6
- 4.6
hit_radius: 1.95
sheet: res://assets/creatures/boss_e7_omega_chronos_prime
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
- vfx_boss_e7_omega_phase_xblade
sigil_tex: res://assets/vfx/boss_skills/sigil_e7.png
bgm_track: boss_cosmic_final
arena_domain: Không Thời Gian Vỡ Vụn Tầng 100
---

# Nguyên Mẫu Hư Không Omega-Zero (Superboss Ẩn Hậu Phá Đảo) (`boss_e7_omega_chronos_prime`)

> **Phân loại**: *Boss Sự Kiện / Tùy Chọn #7/7* (Không bắt buộc trong mạch truyện chính!)  
> **Giai đoạn đề xuất**: [[mode_3_hardmode]] · **HP dự kiến**: `45000 HP`  
> **Cách kích hoạt**: Sự Kiện Hậu Phá Đảo: Vượt qua Tầng 100 **Tháp Vô Tận (Boss Rush)** tại [[npc_chronos_gatekeeper]] sau khi đã hạ [[boss_s12_aetherion_eternal_architect]].  
> **Nguồn cảm hứng & Sáng tạo riêng**: Superboss ẩn hoàn toàn độc bản dành cho người chơi đã phá đảo và rèn xong *Thiên Kiếm Aetherfall*, lấy cảm hứng từ thử thách Boss Rush endgame.

## 1. Cơ Chế Chiến Đấu & Điểm Độc Đáo
- **Phase 1 (Sao Chép Ký Ức Boss)**: Omega-Zero liên tục biến đổi tư thế mô phỏng các đòn biểu tượng của [[boss_malakor]], [[boss_s8_chrono_twins_castor_pollux]] và [[boss_e5_seraphina_prism_empress]] ở tốc độ +35%!
- **Phase 2 (Vùng Không Thời Gian Vỡ Vụn — ≤ 40%)**: Đảo chiều vòng xoay đạn đạo, giảm thời gian hồi [[skill_dash]] của người chơi xuống 0.35s để tạo nên màn đấu tốc độ ánh sáng nghẹt thở!

## 2. Chiến Lợi Phẩm Độc Quyền (Lý Do Đáng Cày!)
- Hào Quang Vĩnh Cửu (Hiệu ứng 2D3D thiên hà quanh nhân vật)
- Tượng Vàng Omega-Zero trưng bày Quảng Trường Thánh Địa
- Chứng Nhận 100% True Completion — Huyền Thoại Aetherfall

## Thiết Kế Đại Tu 2D3D (Ngoại Hình, Texture Chiêu Thức Độc Bản, Nhạc Nền & Bầu Trời)
- **Ngoại hình 24-View (`8 Yaw × 3 Pitch`)**: SUPERBOSS Omega-Zero 128×128: khung Mecha-Valkyrie thon nhọn hình chữ V chuẩn Gundam bằng titan đen, crôm-bạc & vàng hoàng kim (xóa hoàn toàn thân hộp trắng béo), mũ giáp sừng Cyber-Valkyrie có kính cảm biến chữ V đỏ thẫm, lò phản ứng Chronos trước ngực bọc sườn vàng, chân phản lực cơ động, vòng con quay đồng hồ vàng sau lưng, 6 cánh Laser Wing-Funnel xếp chữ X và Song Kiếm Phase Xanh Cyan / Đỏ Hư Không.
- **Chiêu thức độc bản 3D**: Song Kiếm Phase X-Burst chuỗi dịch chuyển siêu tốc chém sóng Song Kiếm Laser chữ X; Sao Chép Ký Ức Boss bay cao 2.6m khai hỏa vòng 6 Wing-Funnel + kiếm bắn tỉa 3D; Vùng Không Thời Gian Vỡ Vụn dựng lưới ấn ma trận không-thời gian + nổ xoáy kép.
- **Texture chiêu thức riêng (0 dùng chung)**: Đạn [[vfx_boss_e7_omega_phase_xblade]] (`Song Kiếm Laser Phase-X (E7 Omega-Zero)`) + Ấn trận pháp sàn `sigil_e7.png`.
- **Nhạc nền đặc trưng**: `bgm_boss_cosmic_final.wav` ([[sys_adaptive_soundtrack_bgm]]).
- **Bầu trời & ánh sáng lãnh địa**: `Không Thời Gian Vỡ Vụn Tầng 100` (chuyển đổi mượt bầu trời, mây 2.5D, núi xa, tinh vân, ánh sáng định hướng & hạt môi trường theo Phase 1 → 2 → 3).

- Liên kết: [[sys_world_events_and_endgame]] · [[npc_mira_alchemist]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[vfx_boss_e7_omega_phase_xblade]] · [[sys_adaptive_soundtrack_bgm]]

## Bộ 12 Chiêu Thức Độc Bản (Không Trùng Lặp · 3 Giai Đoạn)
- **Phase 1 (100% → 62% HP · Chiêu #1–#4)**: `#1 SÁU PHỄU BAY TỰ HÀNH` · `#2 SONG KIẾM PHA CAO TẦN` · `#3 ĐẠI PHÁO HẠT NHÂN THỜI KHÔNG` · `#4 NGƯNG ĐỌNG THỜI GIAN TUYỆT ĐỐI`
- **Phase 2 (62% → 28% HP · Mở khóa Chiêu #5–#8)**: `#5 TÊN LỬA DẪN ĐƯỜNG VI MÔ` · `#6 XUNG KÍCH PHẢN LỰC SIÊU THANH` · `#7 LƯỚI LASER TỌA ĐỘ` · `#8 KIẾM KHÍ BOOMERANG QUANG TỬ`
- **Phase 3 (≤ 28% HP · Mở khóa Tuyệt Kỹ #9–#12)**: `#9 PHÁO KÍCH QUỸ ĐẠO VỆ TINH` · `#10 BÁNH RĂNG GIA TỐC HẠT` · `#11 TRƯỜNG ĐIỆN TỪ PHẢN ĐẨY` · `#12 GIAO THỨC OMEGA-ZERO TẬN THẾ`
- **Mã nguồn chiêu thức độc quyền**: `scripts/entities/boss_skills/boss_skills_e5_e7.gd` (dùng 14 chế độ động học `Projectile3D` & chùm laser đa làn `VfxManager`).
