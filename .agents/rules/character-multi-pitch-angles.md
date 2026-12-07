---
description: Mandatory 24-View Multi-Pitch (8 Yaw x 3 Pitch) Viewing Angle Rule for True 2D3D Characters (Level, High-Angle Top-Tilt, Low-Angle Bottom-Tilt).
---

# Quy Tắc Thiết Kế Đa Góc Nhìn Nhân Vật 2D3D (`8 Yaw × 3 Pitch = 24 Hàng`)

Mọi nhân vật chơi được (`hero_*`), đồng hành (`companion_*`), quái vật (`mob_*`) và Boss (`boss_*`) trong **Aetherfall: Terraria 3D2D** bắt buộc phải thiết kế và bake đầy đủ **3 dải góc nghiêng dọc (Pitch Elevation Bands) × 8 hướng xoay ngang (Yaw Ring) = `24` hàng (`vframes = 24`)**, giữ nguyên chuẩn `32 texels/m`, `FILTER_NEAREST`, 6-tone hue-shifted, normal map 3D và selective HDR emissive:

## 1. Bố Cục Atlas `hframes × 24` Bắt Buộc
| Pitch Band | Hàng (`row_idx`) | Góc Camera `pitch_deg` | Ngưỡng Góc Nâng Camera (`elev_deg`) | Yêu Cầu Hình Khối & Phối Cảnh |
| :--- | :--- | :--- | :--- | :--- |
| **Band 0 — Góc Ngang Chuẩn (`LEVEL`)** | `0..7` | `+8.5°` | `-4.0° < elev_deg < +28.5°` | Góc nhìn ngang / 3/4 chuẩn; thấy rõ toàn bộ biểu cảm khuôn mặt, thân hình cân đối và vũ khí. |
| **Band 1 — Góc Nghiêng Trên (`TOP_TILT`)** | `8..15` | `+28.0°` | `elev_deg >= +28.5°` | Nhìn từ trên cao xuống (góc 3/4 trên cao / chuột cúi xuống); thấy rõ đỉnh đầu, mũ beret/mái tóc xanh chữ V/tai/vai và phần chân thu ngắn tự nhiên theo phối cảnh. |
| **Band 2 — Góc Nghiêng Dưới (`LOW_TILT`)** | `16..23` | `-16.0°` | `elev_deg <= -4.0°` | Nhìn từ dưới ngước lên (TPS/FPS ngước lên, nhân vật đang nhảy cao hoặc đồng hành bay); thấy rõ dưới cằm, khối bụng/ngực, mặt dưới tai/vành mũ và dáng vũ khí/sừng vươn lên oai vệ. |

Thứ tự 8 hướng ngang (`yaw_deg`) trong mỗi band cố định theo `TURNAROUND_DIRS`:
`0: FRONT (0°)`, `1: 3/4 (-45°)`, `2: SIDE (-90°)`, `3: BACK 3/4 (-135°)`, `4: BACK (180°)`, `5: BACK 3/4 (+135°)`, `6: SIDE (+90°)`, `7: 3/4 (+45°)`.

## 2. Quy Tắc Kỹ Thuật Khi Bake (`OrthoPixelBuffer` & `tools/bake_game_assets.py`)
1. **Ma Trận Chiếu Trực Giao 3D Chuẩn**: Dùng `CHARACTER_PITCH_BANDS` từ `.agents/skills/godot-3d2d-assets/scripts/lib_pixel_pbr.py` với `char_to_cam = rot_x(pitch_deg) @ rot_y(yaw_deg)` (luôn là ma trận trực giao `3×3` thuần túy để mọi phép chiếu ngược bề mặt 3D như mái tóc chữ V của Hachiware hoạt động chính xác 100%).
2. **Bù Lề Chân (`foot_row_from_bottom`) Chống Cắt Khung Hình**:
   - Nhân vật `64×64` & Quái vật `64×64` (`mob_slime`, `mob_raider`, `mob_golem`): `7.5..10.0` (Band 0), `10.5..12.5` (Band 1 `+28°`), `8.5..10.5` (Band 2 `-16°`).
   - Boss khổng lồ `128×128` (`boss_malakor`): `10.0` (Band 0), `14.0` (Band 1 `+28°`), `12.5` (Band 2 `-16°`) để sừng, vầng hào quang Eclipse, áo choàng 7 vạt và đại kiếm Huyết Nguyệt không chạm mép.
   - Nhân vật cưỡi thú `96×96` (như `hero_unicorn`): `10.0` (Band 0), `15.0` (Band 1 `+28°`), `16.0` (Band 2 `-16°`) để móng chân trước và đuôi cầu vồng phía sau không chạm mép.
   - Đồng hành bay `48×48` (như `companion_gemini`): `6.0` (Band 0), `8.0` (Band 1 `+28°`), `7.0` (Band 2 `-16°`).
3. **Chuẩn Hóa Vector Hướng Ngang Cho Face Stamper**:
   - Mọi hàm vẽ mắt/mũi/miệng/má hồng (`_stamp_*`) bắt buộc chuẩn hóa thành phần ngang:
     `h_len = max(1e-4, math.hypot(fwd_x, fwd_z)); fwd_z_h = fwd_z / h_len; fwd_x_h = fwd_x / h_len`
   - Không bao giờ dùng trực tiếp `fwd_z` chưa chuẩn hóa để phân loại `FRONT / 3/4 / SIDE / BACK` vì ở góc nghiêng `+28°` hoặc `-16°`, `cos(pitch)` làm giảm `fwd_z` gây nhận nhầm góc.

## 3. Quy Tắc Runtime Trong Godot 4.4 (`Actor2D3DVisual`)
1. Tính góc nâng camera so với tâm sprite: `elev_rad = atan2(cam.y - sprite_quad.global_position.y, horiz_dist)`.
2. Khi `vframes >= 24`, tự động chọn `pitch_band` (`0` / `1` / `2`) và `row = pitch_band * 8 + yaw_idx` (áp dụng đồng bộ cho toàn bộ Hero, Companion, Mobs và Boss).
3. Nghiêng nhẹ `sprite_quad` theo thứ tự `EULER_ORDER_YXZ` (`x = -clampf((elev_rad - deg_to_rad(8.5)) * 0.35, -14°, +18°)`) để mặt phẳng sprite không bị dẹt mỏng khi camera ở góc dốc.
4. Giữ `shadow_proxy` (`SHADOWS_ONLY`) luôn dùng `row % 8` để bóng đổ mặt trời trên đất khớp chính xác hình bóng ngang.

## 4. Cổng Kiểm Tra Trực Quan Bắt Buộc
- Sau khi tạo hoặc sửa bất kỳ nhân vật nào, bắt buộc xuất và kiểm tra trực quan bảng đối chiếu 3 dải góc `exports/turnaround_multipitch_angles.png` và ảnh chụp 3D Godot `exports/qa_13_character_multipitch_angles.png` (không cắt tai/mũ/chân/đuôi, không lệch mắt/miệng).
