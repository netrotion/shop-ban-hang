---
id: hero_unicorn
entity_type: hero
name: Hamster Cưỡi Kỳ Lân Cầu Vồng (8-Dir)
tags:
- hero
- hero/default
sheet_prefix: res://assets/characters/hero_unicorn
frame_px:
- 96
- 96
hframes: 16
vframes: 24
pitch_bands_deg:
- 8.5
- 28.0
- -16.0
quad_size:
- 3.0
- 3.0
quad_y: 1.1875
contact_scale:
- 1.45
- 0.95
dash_color: '#ff94d6'
skin_item: skin_unicorn
code_refs:
- scripts/entities/player_2d3d.gd
- tools/bake_game_assets.py
---

# Hamster Cưỡi Kỳ Lân Cầu Vồng (`hero_unicorn`)

- Nhân vật mặc định chuẩn **True 2D3D 96×96 (`32 texels/m`)**.
- Toàn bộ animation di chuyển (`walk` 6 frame phi nước đại 4 chân) & tấn công (`attack` 6 frame chồm cao húc sừng vàng) thuộc về **Kỳ Lân Cầu Vồng**, Hamster dáng tam giác onigiri nhún trên lưng.
- Vật phẩm kích hoạt: [[skin_unicorn]] (hoặc nhấn `[P]`).
- Đồng hành cùng: [[companion_gemini]] · Kỹ năng lướt: [[skill_dash]] · Cận chiến: [[vfx_slash_arc]].
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].
