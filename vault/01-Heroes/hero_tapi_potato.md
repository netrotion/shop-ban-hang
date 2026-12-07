---
id: hero_tapi_potato
entity_type: hero
name: Bé Khoai Tây Tapi Potato (8-Dir)
tags:
- hero
sheet_prefix: res://assets/characters/hero_tapi_potato
frame_px:
- 64
- 64
hframes: 16
vframes: 24
pitch_bands_deg:
- 8.5
- 28.0
- -16.0
quad_size:
- 2.0
- 2.0
quad_y: 0.71875
contact_scale:
- 0.95
- 0.72
dash_color: '#ff78b6'
skin_item: skin_tapi_potato
code_refs:
- scripts/entities/player_2d3d.gd
- scripts/entities/held_item_2d3d.gd
- tools/bake_game_assets.py
---

# Bé Khoai Tây Tapi Potato (`hero_tapi_potato`)

- Nhân vật chibi mũm mĩm **24 góc nhìn (`8 Yaw × 3 Pitch`: `+8.5°`, `+28.0°`, `-16.0°`, `64×64` px @ `32 texels/m`)** mô phỏng **Bé Khoai Tây Tapioca mặc gói bim bim hồng "TAPI POTATO"** với dáng người béo tròn đáng yêu:
  - Thân dưới tròn mập màu **vàng kem bơ (`Cream-Yellow Tapioca`)** nhô đầy đặn bên dưới gói bim bim kèm nếp gập bụng cong `ɔ` dễ thương và 2 chân ngắn lạch bạch.
  - Trang phục **gói bim bim hồng căng phồng 360°** (`TAPI POTATO` chữ trắng cong phía trên, viền răng cưa hồng phấn đỉnh túi, viền bèo váy hồng dưới đáy túi, tem sao vàng 8 cánh bên trái, đống khoai tây chiên giòn vàng bao quanh ô cửa sổ mặt và bảng thông tin dinh dưỡng + mã vạch mặt sau túi).
  - Khuôn mặt bầu bĩnh màu vàng kem ló ra qua ô bầu dục hồng với cặp mắt hạt đậu nâu đậm cách đều và miệng gạch ngang `• — •`, cùng đôi tay mũm mĩm ló qua lỗ túi phía trước.
  - Sở hữu bộ tay cầm/bê 4 tư thế độc lập cho Góc Thứ 3 (`tp_grips_2d3d` hàng skin `8`) & Góc Thứ Nhất (`fp_hands_2d3d` hàng skin `8`).
- Vật phẩm kích hoạt: [[skin_tapi_potato]] (hoặc nhấn `[P]` / gặp Lumina / lệnh AI `/skin tapi`).
- Đồng hành cùng: [[companion_gemini]] · Kỹ năng: [[skill_dash]] · [[vfx_slash_arc]] · [[vfx_transform_burst]].
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].
