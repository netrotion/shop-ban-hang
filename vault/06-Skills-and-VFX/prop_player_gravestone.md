---
id: prop_player_gravestone
entity_type: vfx
name: Bia Mộ Tưởng Niệm Người Chơi Pixel 2D3D (24 Góc Nhìn × 4 Khung)
tags:
- vfx
- vfx/prop
- vfx/multiplayer
sheet_prefix: res://assets/vfx/prop_player_gravestone
frame_px:
- 64
- 64
hframes: 4
vframes: 24
code_refs:
- tools/bake_player_gravestone_2d3d.py
- scripts/combat/vfx_manager.gd
- scripts/entities/actor_2d3d_visual.gd
- shaders/char_2d3d_pbr.gdshader
- scripts/main_game.gd
---

# Bia Mộ Tưởng Niệm Người Chơi Pixel 2D3D (`prop_player_gravestone`)

- Tài nguyên Pixel-PBR chuẩn **True 2D3D / HD-2D** (`32 texels/m`, kích thước `256×1536` = `4 cols × 24 rows` ô `64×64`, đồng bộ Albedo + 3D Normal + Selective HDR Emissive) được bake cho đầy đủ **3 dải góc cao × 8 hướng xoay (`8 Yaw × 3 Pitch`)** cùng **4 khung hoạt ảnh** nến chập chờn và 2 linh hồn đom đóm bay quanh bia đá.
- Thiết kế điêu khắc khối thể tích sang pixel:
  - Ụ đất chôn mới phủ rêu xanh, sỏi suối và hoa dại tưởng niệm quanh chân đế đá phiến 2 tầng.
  - Bia đá hoa cương Gothic vòm tròn phủ rêu bên vai trái, bảng văn bia đá bazan khắc dòng chữ, thánh giá nổi mạ đồng vàng gắn ngọc phát sáng ở mặt trước và thánh giá khắc đá ở mặt sau.
  - Thanh kiếm gãy của nhà thám hiểm cắm nghiêng bên ụ cỏ trái + ngọn nến sáp & 2 đốm linh hồn phát sáng bên phải, được nhuộm màu phát quang (`emissive_tint`) theo màu chủ đạo của từng người chơi.
- Dựng trong game qua `Actor2D3DVisual` (`layers = 2`, bóng đổ mặt trời `SHADOWS_ONLY`, rơi đập nảy squash-stretch `0.24s`, biển tên UTF-8 `R.I.P <tên người chơi>` và tan rã pixel `defeat_dissolve` khi hết thời gian).
- Liên kết: [[sys_multiplayer_and_coop_raid]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
