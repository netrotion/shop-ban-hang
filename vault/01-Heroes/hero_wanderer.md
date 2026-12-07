---
id: hero_wanderer
entity_type: hero
name: Kaelen Thợ Săn Aether (8-Dir)
tags:
- hero
sheet_prefix: res://assets/characters/hero_wanderer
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
starter_weapon: sword_explorer
code_refs:
- scripts/entities/player_2d3d.gd
- tools/bake_game_assets.py
---

# Kaelen Thợ Săn Aether (`hero_wanderer`)

- Nhân vật thám hiểm 8 hướng `64×64` với vũ khí khởi đầu [[sword_explorer]] và nâng cấp lên [[hero_vanguard]] khi mặc [[armor_vanguard]].
- Đồng hành cùng: [[companion_gemini]] · [[skill_dash]] · [[00-MOC-Gameplay-Graph]].
