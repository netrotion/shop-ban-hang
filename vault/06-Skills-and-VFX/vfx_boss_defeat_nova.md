---
id: vfx_boss_defeat_nova
entity_type: vfx
name: Tinh Vân & Ấn Linh Hồn Boss Tan Vỡ 2D3D (8 Frame)
sheet_prefix: assets/vfx/vfx_boss_defeat_nova
frame_px:
- 96
- 96
hframes: 8
vframes: 1
tags:
- vfx
code_refs:
- scripts/combat/vfx_manager.gd
- scripts/entities/boss_base.gd
- scripts/main_game.gd
- shaders/char_2d3d_pbr.gdshader
- shaders/vfx_2d3d_sprite.gdshader
---

# Tinh Vân & Ấn Linh Hồn Boss Tan Vỡ 2D3D (8 Frame) (`vfx_boss_defeat_nova`)

> Hiệu ứng kết liễu Boss True 2D3D Pixel-PBR (`96×96 × 8 frame`, Albedo 6 tông ngọc trai-bạc + 3D Normal Map + HDR Emissive chọn lọc nhuộm màu linh hoạt theo `primary_color` & `secondary_color` của toàn bộ 19 Boss):
> - **Frame 0–1**: Vòng phong ấn thu tụ năng lượng & tia nứt linh hồn bung tỏa.
> - **Frame 2–4**: Biểu tượng Vương Miện / Hồn Cốt Boss vỡ tan giữa sao 8 cánh HDR & quầng mây chấn động.
> - **Frame 5–7**: Dải tinh vân, mảnh vương miện và sao bụi tan biến lên không trung.
> - Phối hợp đồng bộ với hiệu ứng nứt vỡ pixel-grid `defeat_dissolve` trên `char_2d3d_pbr.gdshader` (cả sprite lẫn bóng đổ mặt trời), Cột Ánh Sáng Linh Hồn 3D, Đài Chiến Tích `★ CHIẾN TÍCH ★` (`7.5s`) và Suối Kho Báu 360° cho [[boss_malakor]] cùng 18 Boss Hành Trình & Sự Kiện.

- Liên kết: [[sys_combat_and_physics]] · [[boss_malakor]] · [[00-MOC-Gameplay-Graph]]
