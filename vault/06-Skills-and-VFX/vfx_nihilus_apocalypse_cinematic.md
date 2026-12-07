---
id: vfx_nihilus_apocalypse_cinematic
entity_type: vfx
name: Đại Cảnh Triệu Hồi Cổng Nhật Thực & Vụ Nổ Khải Huyền 5 Hồi (X0 Nihilus)
sheet_prefix: assets/vfx/boss_skills/vfx_nihilus_cataclysm_nova
frame_px:
- 160
- 160
hframes: 8
vframes: 3
owner_boss: boss_x0_nihilus_abyssal_apocalypse
tags:
- vfx
- vfx/boss_skill
code_refs:
- tools/bake_nihilus_apocalypse_vfx.py
- scripts/combat/vfx_manager.gd
- scripts/entities/boss_final_experimental.gd
- scripts/entities/nihilus_hand_wraith.gd
- scripts/ui/game_hud.gd
- scripts/world/sky_and_backdrop.gd
- scripts/main_game.gd
---

# Đại Cảnh Triệu Hồi Cổng Nhật Thực & Vụ Nổ Khải Huyền 5 Hồi (`vfx_nihilus_apocalypse_cinematic`)

> **Bộ Hiệu Ứng Điện Ảnh 100% True 2D3D Pixel-PBR (`FILTER_NEAREST`, `layers = 2`, 3D Normal + Selective HDR Emissive)** được bake riêng bằng `tools/bake_nihilus_apocalypse_vfx.py` nhằm nâng tầm cả **Nghi Thức Triệu Hồi (`5.40s`)** lẫn **Vụ Nổ Sụp Đổ Tận Thế (`8.60s`)** của Final Boss [[boss_x0_nihilus_abyssal_apocalypse]].

## 1. 3 Bộ Texture Pixel-PBR Độc Bản (`assets/vfx/boss_skills/`)
1. **`vfx_nihilus_cataclysm_nova_{albedo,normal,emissive}.png` (`8×3` của `160×160` px = `1280×480` px)**:
   - **Hàng 0 (`cols 0..7`) — Cổng Vực Thẳm Nhật Thực & Hố Đen Kỳ Dị (`spawn_nihilus_rift_portal`)**: Vết nứt không gian giáo đường có 12 răng hắc diện–vàng, 2 vòng bánh răng thiên văn quay ngược chiều, plasma đỏ thẫm–tím xoáy hội tụ và khe điểm kỳ dị trắng rực.
   - **Hàng 1 (`cols 0..7`) — Hào Quang 12 Mũi Thương Xuyên Tâm (`spawn_nihilus_godray_crown`)**: 12 mũi quang thương bất đối xứng vàng–đỏ thẫm–tím bùng xuyên ra từ Lõi Chính tâm ngực khi triệu hồi và khi nứt vỡ.
   - **Hàng 2 (`cols 0..7`) — Siêu Tân Tinh Khải Huyền Đa Tầng (`spawn_nihilus_hypernova`)**: Chuỗi 8 khung vụ nổ khổng lồ (chớp lõi trắng rực → song vòng xung kích plasma đỏ–vàng + 16 mảnh giáo đường/plasma văng tỏa → vương miện bụi sao tàn tro) có thể phóng tới `28m–36m` sắc nét không cắt viền.
2. **`vfx_nihilus_apocalypse_pillar_{albedo,normal,emissive}.png` (`128×256` px liền mạch theo trục Y)**:
   - Cột trụ quang năng 3 mặt cắt giao chéo (`0° / 60° / 120°`, `26m–36m` cao, không dùng trụ 3D thô) cho `spawn_nihilus_sky_pillar`: lõi hư vô tối bện xoắn kép plasma vàng–đỏ thẫm và cổ tự Gothic.
3. **`vfx_nihilus_debris_feathers_{albedo,normal,emissive}.png` (`8×2` của `64×64` px = `512×128` px)**:
   - **Hàng 0 (`cols 0..7`)**: 8 góc xoay lông vũ Hắc Thiên Thần viền than đỏ–vàng rơi lượn vật lý có cản gió.
   - **Hàng 1 (`cols 0..7`)**: 8 mảnh xương X-Quang, xương sườn giáo đường mạ vàng và mắt xích vỡ nảy trên mặt đất.

## 2. Nghi Thức Triệu Hồi 5 Giai Đoạn (`SPAWN_INTRO` — `5.40s`)
1. **Giai đoạn 0 (`0.00–1.25s`)**: Mở Cổng Vực Thẳm Nhật Thực ở độ cao `21.5m`, đốt sáng Song Trận Pháp Nhật Thực `18.5m` trên mặt đất và giáng **6 Cột Trụ Giáo Đường (`26m`)** xếp hình lục giác quanh đấu trường.
2. **Giai đoạn 1 (`1.25–2.45s`)**: Trụ Quang Thiên Địa `30m` giáng xuống tâm ấn; **4 Bàn Tay Xương X-Quang** lần lượt đâm xuyên Cổng Không Gian xé toạc bầu trời kèm Hypernova và mưa lông vũ.
3. **Giai đoạn 2 (`2.45–3.60s`)**: Lao thiên thạch xuống `2.6m` → **Bùng Nổ Bung 10 Cánh Thiên Thần–Ác Quỷ**, chớp màn hình chuẩn hóa, Hào Quang 12 Tia `16m`, 3 vòng sóng chấn động mặt đất (`34m/25m/16m`) + 2 vòng hào quang 3D nghiêng và bão `38` lông vũ Hắc Thiên Thần.
4. **Giai đoạn 3 (`3.60–4.65s`)**: 4 Bàn Tay bắn 4 Chùm Tia Phong Ấn Pixel-2D3D vào tâm ngực rèn khóa Lõi Chính kèm Hào Quang Vàng–Tím.
5. **Giai đoạn 4 (`4.65–5.40s`)**: Gầm vang tuyên án, sóng âm `30m` và khai chiến!

## 3. Vụ Nổ Sụp Đổ Khải Huyền 5 Hồi (`8.60s`)
1. **Hồi I (`0.00–1.75s`)**: Lõi Chính quá tải bắn **Hào Quang 12 Tia `17m`**, nổ dây chuyền dọc xương sườn–cánh và hút **4 Oán Linh Bàn Tay Bất Tử** xoáy nổ theo **4 nhịp crescendo** (`0.92s → 1.52s`).
2. **Hồi II (`1.75–3.85s`)**: Đứt lìa lần lượt 4 Bàn Tay Xương (`1.85s..3.05s`) kèm `36` đốt sống vỡ văng nảy mặt đất + cột quang khi tay đập sàn; thân 30m nghiêng gãy sập mạnh xuống đấu trường tạo 3 sóng chấn động `36m/28m/20m`.
3. **Hồi III (`3.85–5.85s`)**: Xác Boss co giật rạn nứt (`dissolve 0.08 → 0.62`), phun nổ vết nứt vàng–đỏ và kích hoạt **8 Cột Trụ Khải Huyền (`28m`)** trồi lên theo vòng bát giác quanh thân.
4. **Hồi IV (`5.85–7.00s`)**: **Điểm Kỳ Dị Hố Đen (`20m`)** mở ra hút trọn thân xác, hộp sọ và 4 tay co rút vào điểm trắng rực (bầu trời Nhật Thực & viền áp chế đạt cực đại `0.96`).
5. **Hồi V (`7.00–8.60s`)**: **Đại Vụ Nổ Khải Huyền Big Bang** — Cột Quang Xuyên Trời `36m`, Siêu Tân Tinh tâm `27m` + **6 Siêu Tân Tinh vòng ngoài**, Hào Quang 12 Tia `23m`, 5 vòng xung kích mặt đất & 3D cầu nghiêng (`44m`), bão **60 lông vũ & mảnh xương mạ vàng** phá tan bầu trời Nhật Thực và mở ra Suối Kho Báu + Đài Chiến Tích Vĩnh Cửu (`14s`)!

## Liên kết đồ thị (Knowledge Graph)
- Chủ nhân: [[boss_x0_nihilus_abyssal_apocalypse]]
- Hiệu ứng liên quan: [[vfx_nihilus_colossal_deathray]] · [[vfx_boss_defeat_nova]]
- Hệ thống: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
