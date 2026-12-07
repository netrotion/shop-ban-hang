---
id: hero_purin
entity_type: hero
name: Purin Pudding (8-Dir)
tags:
- hero
sheet_prefix: res://assets/characters/hero_purin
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
dash_color: '#7ceeff'
skin_item: skin_purin
code_refs:
- scripts/entities/player_2d3d.gd
- tools/bake_game_assets.py
---

# Purin Pudding (`hero_purin`)

- Ngoại hình 8 hướng `64×64` béo tròn, tai nhỏ cụp sát đầu, mũ beret nâu có cuống, mặt `:3`, đuôi vẫy và dấu `*` phía sau.
- Vật phẩm kích hoạt: [[skin_purin]] (hoặc nhấn `[P]`).
- Đồng hành cùng: [[companion_gemini]] · Kỹ năng: [[skill_dash]] · [[vfx_slash_arc]].
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].
