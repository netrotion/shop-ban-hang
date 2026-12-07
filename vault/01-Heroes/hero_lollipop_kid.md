---
id: hero_lollipop_kid
entity_type: hero
name: Bé Chong Chóng Kẹo Mút (8-Dir)
tags:
- hero
sheet_prefix: res://assets/characters/hero_lollipop_kid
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
- 0.92
- 0.70
dash_color: '#5ec8ff'
skin_item: skin_lollipop_kid
code_refs:
- scripts/entities/player_2d3d.gd
- scripts/entities/held_item_2d3d.gd
- scripts/combat/class_combat_system.gd
- tools/bake_game_assets.py
---

# Bé Chong Chóng Kẹo Mút (`hero_lollipop_kid`)

- Nhân vật chibi hài hước **24 góc nhìn (`8 Yaw × 3 Pitch`: `+8.5°`, `+28.0°`, `-16.0°`, `64×64` px @ `32 texels/m`)** lấy cảm hứng từ bé đội mũ chong chóng má phính cầm kẹo mút xoáy khổng lồ:
  - Thân chibi trắng nhỏ xíu với đôi tay chân ngắn dễ thương nâng đỡ **chiếc đầu trắng siêu to, má phính ửng hồng tròn xoe**, cặp **mắt to tròn lồi ngơ ngác**, nụ cười rộng hớn hở lộ **2 chiếc răng thỏ vuông đặc trưng** và chiếc **mũ nồi sọc dọc đỏ–vàng**.
  - **Cơ chế Chong Chóng Tự Quay (`prop_hat_propeller`, `8×3` khung `64×64`)**: Phần chong chóng 2 cánh màu xanh băng gắn trên đỉnh mũ **tự động quay mượt tỷ lệ theo vận tốc di chuyển 3D** (đi bộ, chạy, lướt, nhảy, bay cánh) và giảm tốc dừng đứng yên khi nhân vật ngừng di chuyển!
  - **Thiết kế đặc biệt khi cầm [[weapon_rainbow_lollipop]]**: Tự động kích hoạt biến thể cầm tay khổng lồ (`held_items_ext_2d3d` ô `71`, tỷ lệ `1.52×` to hơn cả đầu nhân vật giống hệt bản vẽ gốc), cường hóa `×1.45` sát thương cận chiến, quạt **5 lốc sóng kẹo cầu vồng 5 sắc màu**, hồi `+4 HP` khi đánh trúng và kích quay tăng tốc chong chóng trên mũ!
  - Sở hữu bộ tay cầm/bê 4 tư thế độc lập cho Góc Thứ 3 (`tp_grips_2d3d` hàng skin `9`) & Góc Thứ Nhất (`fp_hands_2d3d` hàng skin `9`).
- Vật phẩm kích hoạt: [[skin_lollipop_kid]] (hoặc nhấn `[P]` / gặp Lumina / lệnh AI `/skin chong chong`).
- Vũ khí đồng bộ đặc biệt: [[weapon_rainbow_lollipop]] (chế tạo qua [[recipe_weapon_rainbow_lollipop]] hoặc có sẵn trong Túi Đồ).
- Đồng hành cùng: [[companion_gemini]] · Kỹ năng: [[skill_dash]] · [[vfx_slash_arc]] · [[vfx_transform_burst]].
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].
