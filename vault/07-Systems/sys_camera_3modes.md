---
id: sys_camera_3modes
entity_type: system
name: Hệ Thống 3 Góc Nhìn Camera ([V]), Tay Cầm 2D3D & Đa Góc Nghiêng 24-View
tags:
- system
- held-tools-2d3d
code_refs:
- scripts/main_game.gd
- scripts/entities/actor_2d3d_visual.gd
- scripts/entities/held_item_2d3d.gd
- shaders/held_item_2d3d_pbr.gdshader
- scripts/ui/game_hud.gd
- .agents/rules/character-multi-pitch-angles.md
---

# Hệ Thống 3 Góc Nhìn Camera ([V]), Tay Cầm 2D3D & Đa Góc Nghiêng 24-View (`sys_camera_3modes`)

> Phím `[V]` luân phiên 3 chế độ: (0) Thứ 3 Chính Giữa 3/4 Tilt-Shift, (1) Thứ 3 Góc Phải Over-the-Shoulder (hiện nhân vật cùng tay cầm/bê vật phẩm 2D3D đa góc độ có đảo lớp mu bàn tay `BACK` gọn sau áo choàng), (2) Thứ Nhất First-Person với **Hệ Thống Tay Cầm & Bê Vật Phẩm 2D3D Đa Góc Độ × 4 Tư Thế (`8×21` FP & `8×105` TP)** (`assets/items/fp_hands_2d3d_{albedo,normal,emissive}.png` `512×1344` + `assets/items/tp_grips_2d3d_{albedo,normal,emissive}.png` `384×5040` + `held_items_2d3d` `384×1152` 4 góc chiếu + `shaders/held_item_2d3d_pbr.gdshader`, `layers = 2`, gồm 4 tư thế: **Cột `0..1` Vũ Khí**, **Cột `2..3` Giơ Cao Đuốc/Trượng**, **Cột `4..5` Bê 1 Tay**, **Cột `6..7` Bê 2 Tay Đồ Nặng** và tự chuyển 3 góc nhìn cúi/ngang/ngẩng theo `cam_pitch`).
>
> Kết hợp `Actor2D3DVisual` tự động chuyển 3 dải góc nghiêng dọc (`vframes = 24`: Hàng `0..7` Góc Ngang Chuẩn `+8.5°`, Hàng `8..15` Góc Nghiêng Trên `+28.0°` khi `elev >= 28.5°`, Hàng `16..23` Góc Nghiêng Dưới `-16.0°` khi `elev <= -4.0°`).
>
> **Thu Phóng Độ Xa Góc Nhìn Kiểu Terraria (`[-]` / `[+]` / `[0]`)**: Hỗ trợ phím `-` (kéo camera ra xa, giảm `%` xuống `50%` toàn cảnh), `+` / `=` (đưa camera lại gần, tăng `%` lên `200%` cận cảnh — hỗ trợ cả nhấn từng nấc `±10%`, giữ liền mượt `75%/s`, `Numpad -/+` và `Ctrl + Cuộn chuột`) và phím `0` (khôi phục `100%` mặc định). Hoạt động trên cả 3 chế độ camera (tự đồng bộ cự ly DOF để không mờ nhân vật khi kéo xa, tự co giãn FOV ở góc nhìn thứ nhất và tự tắt khi đang gõ chat `[TAB]`).

- Liên kết: [[00-MOC-Gameplay-Graph]] · [[01-Architecture-and-Sync-Spec]] · [[sys_combat_and_physics]]
