---
id: mob_raider
entity_type: mob
name: Kỵ Sĩ Hắc Ám
tags:
- mob
max_hp: 88
touch_damage: 16
move_speed: 4.3
radius: 0.48
quad_size:
- 2.0
- 2.0
action_sheet_grid:
- 16
- 24
drops:
- item_lens
- item_ore_iron
code_refs:
- scripts/entities/enemy_actor.gd
- tools/bake_game_assets.py
---

# Kỵ Sĩ Hắc Ám (`mob_raider`)

- Sát thủ Oni mặt nạ xương 24 góc nhìn 2D3D (`8 Yaw × 3 Pitch`: Ngang `+8.5°`, Nghiêng Trên `+28.0°`, Nghiêng Dưới `-16.0°`), lưới `16×24` (`1024×1536`, `64×64`/ô): `idle (0..3)`, `stalk_sprint (4..9)`, `twin_scythe_x_cleave (10..15)`.
- Rớt đồ: [[item_lens]] (1–2), [[item_ore_iron]] (1).
- Liên kết: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]].
