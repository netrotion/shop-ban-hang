---
id: sys_sandbox_dev
entity_type: system
name: Mặt Phẳng Dev Sandbox (`Y = 0.0`) & Đồng Cỏ Hoa 3D
tags:
- system
code_refs:
- scripts/world/world_3d_map.gd
- scripts/main_game.gd
- shaders/pixel_world_pbr.gdshader
- shaders/meadow_flora_pbr.gdshader
- shaders/pixel_sky_lowpoly.gdshader
- scripts/world/sky_and_backdrop.gd
- tools/bake_game_assets.py
---

# Mặt Phẳng Dev Sandbox (`Y = 0.0`) & Đồng Cỏ Hoa 3D (`sys_sandbox_dev`)

> Mặt phẳng thử nghiệm `128m × 128m` tại `Y = 0.0` sử dụng texture đồng cỏ lục bảo-nắng ấm `256×256` (`8.0m × 8.0m`, `texel_world_scale = 0.125`, chuẩn `32 texels/m`) dệt 6 tông sắc mềm mại + chống lặp `organic_detile` + lọc dịu chân trời xa; kết hợp `MultiMeshInstance3D` hoa dại & bụi cỏ 3D **Y-Billboard HD-2D chuẩn `32 texels/m`** (`1.0m × 1.0m`, 8 biến thể không viền đen `meadow_flora_albedo.png` hòa màu rễ trực tiếp vào nền cỏ, gom cụm theo 3 tầng: viền quảng trường đá đa giác, khóm hoa đồng nội tự nhiên cách thoáng và thảm cỏ ba lá).
> **Bầu Trời HD-2D & Chân Trời 360° (`pixel_sky_lowpoly.gdshader` + `SkyAndBackdrop`)**: Gradient 4 điểm chuyển sắc mịn (`420` texel/rad + Bayer 4×4 siêu mịn), mây tích 2 tầng đổ bóng 4 tông ánh viền bạc, dải Ngân Hà / Cực Quang Aether, sao 3 cấp (bụi sao + sao lấp lánh 4 cánh `+` + sao băng), Mặt Trời tia nắng / Mặt Trăng có hố thiên thạch / Huyết Nguyệt, 3 lớp dãy núi & rặng thông chân trời 360° kèm sương mù chân trời chỉ tác động lên mặt đất (`fog_sky_affect = 0.0`) và 14 cụm mây 3D 2 tông sáng. Tắt tự sinh quái mặc định và hỗ trợ `clear_world_objects()`.

- Liên kết: [[00-MOC-Gameplay-Graph]] · [[01-Architecture-and-Sync-Spec]]
