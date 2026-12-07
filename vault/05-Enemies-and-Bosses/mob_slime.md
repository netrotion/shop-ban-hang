---
id: mob_slime
entity_type: mob
name: Slime Tinh Thể
tags:
- mob
max_hp: 52
touch_damage: 10
move_speed: 3.2
radius: 0.52
quad_size:
- 1.65
- 1.65
action_sheet_grid:
- 16
- 24
drops:
- item_gel
- item_ore_copper
code_refs:
- scripts/entities/enemy_actor.gd
- tools/bake_game_assets.py
---

# Slime Tinh Thể (`mob_slime`)

- Quái 24 góc nhìn 2D3D (`8 Yaw × 3 Pitch`: Ngang `+8.5°`, Nghiêng Trên `+28.0°`, Nghiêng Dưới `-16.0°`), lưới `16×24` (`1024×1536`, `64×64`/ô): `idle (0..3)`, `hop/move (4..9)`, `crystal_lunge_attack (10..15)`.
- Rớt đồ: [[item_gel]] (1–2), [[item_ore_copper]] (1).
- Liên kết: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]].
