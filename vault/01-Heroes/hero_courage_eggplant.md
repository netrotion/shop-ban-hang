---
id: hero_courage_eggplant
entity_type: hero
name: Chú Chó Nhút Nhát Courage (8-Dir)
tags:
- hero
sheet_prefix: res://assets/characters/hero_courage_eggplant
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
dash_color: '#f49ad8'
skin_item: skin_courage_eggplant
code_refs:
- scripts/entities/player_2d3d.gd
- scripts/entities/held_item_2d3d.gd
- tools/bake_game_assets.py
---

# Chú Chó Nhút Nhát Courage (`hero_courage_eggplant`)

- Nhân vật chibi bầu bĩnh rưng rưng lệ **24 góc nhìn (`8 Yaw × 3 Pitch`: `+8.5°`, `+28.0°`, `-16.0°`, `64×64` px @ `32 texels/m`)** tái hiện 1:1 chú chó con Courage hồng phấn mũm mĩm:
  - Thân hình quả trứng bầu bĩnh liền khối (không thắt cổ) chuyển sắc 6 tông **hồng phấn phong lan (`Pastel Bubblegum-Orchid Pink`) -> tím oải hương dịu (`Periwinkle-Lilac Lavender`)** ở vùng khuất sáng.
  - Mõm chó ngắn phúng phính hình `:3` với 2 má ria tròn mềm mại và chiếc **mũi bầu dục đen tuyền bóng mượt** (không pha nâu), kết hợp **đôi mắt cún to tròn cách đều long lanh ngấn nước mắt xanh băng** (con ngươi đen to tròn, vệt sáng long lanh, giọt lệ xanh nhỏ bên gò má) cùng cặp lông mày nhút nhát.
  - Đôi tai dải đen tuyền mảnh cong mềm vuốt lên đầu giọt nước, lưng sau trơn mịn chuyển hồng-tím cùng chiếc **đuôi 3 múi bông xù** đáng yêu và tay chân mũm mĩm 3 ngón cỏ ba lá.
  - Có riêng bộ tay cầm/bê 4 tư thế hồng phấn-oải hương bầu bĩnh cho cả Góc Thứ 3 (`tp_grips_2d3d` hàng skin `7`) & Góc Thứ Nhất (`fp_hands_2d3d` hàng skin `7`).
- Vật phẩm kích hoạt: [[skin_courage_eggplant]] (hoặc nhấn `[P]` / lệnh AI `/skin courage`).
- Đồng hành cùng: [[companion_gemini]] · Kỹ năng: [[skill_dash]] · [[vfx_slash_arc]] · [[vfx_transform_burst]].
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].
