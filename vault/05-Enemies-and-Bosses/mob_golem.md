---
id: mob_golem
entity_type: mob
name: Người Đá Aether
tags:
- mob
max_hp: 165
touch_damage: 22
move_speed: 2.6
radius: 0.78
quad_size:
- 2.65
- 2.65
action_sheet_grid:
- 16
- 24
drops:
- item_crystal_aether
- item_ore_iron
code_refs:
- scripts/entities/enemy_actor.gd
- tools/bake_game_assets.py
---

# Người Đá Aether (`mob_golem`)

- Golem bazan cổ đại 24 góc nhìn 2D3D (`8 Yaw × 3 Pitch`: Ngang `+8.5°`, Nghiêng Trên `+28.0°`, Nghiêng Dưới `-16.0°`), lưới `16×24` (`1024×1536`, `64×64`/ô): `idle (0..3)`, `colossus_stomp_walk (4..9)`, `double_fist_seismic_slam (10..15)`.
- Rớt đồ: [[item_crystal_aether]] (2–3), [[item_ore_iron]] (2).
- Liên kết: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]].
