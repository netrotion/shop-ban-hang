---
id: hero_vanguard
entity_type: hero
name: Hộ Vệ Long Huyết (8-Dir)
tags:
- hero
sheet_prefix: res://assets/characters/hero_vanguard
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
dash_color: '#ff6268'
unlocked_by: armor_vanguard
code_refs:
- scripts/entities/player_2d3d.gd
- tools/bake_game_assets.py
---

# Hộ Vệ Long Huyết (`hero_vanguard`)

- Ngoại hình giáp đỏ cao cấp 8 hướng `64×64`, mở khóa khi trang bị [[armor_vanguard]] (+60 HP, +6 DEF) hoặc xoay `[P]`.
- Vũ khí cuối phù hợp: [[sword_bloodmoon]] (phóng [[vfx_sword_wave]]).
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]].
