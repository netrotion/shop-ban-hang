---
id: hero_propeller_hamster
entity_type: hero
name: Bé Hamster Chong Chóng Kẹo Hồng (8-Dir)
tags:
- hero
sheet_prefix: res://assets/characters/hero_propeller_hamster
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
- 0.94
- 0.72
dash_color: '#ff96a8'
skin_item: skin_propeller_hamster
code_refs:
- scripts/entities/player_2d3d.gd
- scripts/entities/held_item_2d3d.gd
- scripts/multiplayer/peer_player_2d3d.gd
- tools/bake_game_assets.py
---

# Bé Hamster Chong Chóng Kẹo Hồng (`hero_propeller_hamster`)

- Nhân vật chibi **24 góc nhìn (`8 Yaw × 3 Pitch`: `+8.5°`, `+28.0°`, `-16.0°`, `64×64` px @ `32 texels/m`)** lấy cảm hứng từ chú hamster bánh mochi má phính đội mũ chong chóng kẹo hồng đeo ba lô mini:
  - Thân hình bầu bĩnh màu kem đào ấm áp (`#FFF0D6`) với cặp má phính cực rộng, đôi tai tròn kèm râu nhỏ cong ra hai bên, đôi mắt hạt đen bóng, mũi hồng pastel tí hon, vệt má hồng chéo (`//`, `\\`), miệng chữ `w` đang ngậm **viên kẹo mút xoáy hồng pastel** có que kẹo trắng nghiêng xuống dưới bụng, đôi tay chân mũm mĩm nhỏ xíu và **ba lô mini xanh cốm pastel viền túi hồng san hô** trên lưng.
  - Đội **mũ lưỡi trai hồng san hô (`#FF828B`) vành lưỡi trai xanh cốm pastel (`#D4F2A5`)** với trục đỉnh vàng gắn **Chong Chóng 3 Cánh Vàng Bơ Tự Quay (`prop_hat_propeller_hamster`, `8×3` khung `64×64`)**: tự động xoay mượt theo vận tốc di chuyển 3D (đi bộ, chạy, nhảy, lướt, bay cánh) và giảm tốc dừng êm khi nhân vật đứng yên giống hệt cơ chế của [[hero_lollipop_kid]]!
  - Sở hữu bộ tay cầm/bê 4 tư thế độc lập cho Góc Thứ 3 (`tp_grips_2d3d` hàng skin `10`) & Góc Thứ Nhất (`fp_hands_2d3d` hàng skin `10`).
- Vật phẩm kích hoạt: [[skin_propeller_hamster]] (hoặc nhấn `[P]` / gặp Lumina / lệnh AI `/skin hamster`).
- Đồng hành cùng: [[companion_gemini]] · Kỹ năng: [[skill_dash]] · [[vfx_slash_arc]] · [[vfx_transform_burst]].
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].
