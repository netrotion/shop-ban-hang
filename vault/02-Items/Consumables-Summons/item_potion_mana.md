---
id: item_potion_mana
entity_type: item
order: 31
tier: 1
tags:
- item
- item/consumable
name: Bình Mana Tinh Quang
kind: consumable
mana: 60
icon: res://assets/items/item_potion_mana.png
glow:
- 0.34
- 0.82
- 1.0
desc: Hồi ngay 60 MP (Phím nhanh [M])
dropped_by:
- node_treasure_chest
- boss_malakor
code_refs:
- scripts/core/game_data.gd
- scripts/entities/player_2d3d.gd
- scripts/entities/held_item_2d3d.gd
- scripts/main_game.gd
---

# Bình Mana Tinh Quang (`item_potion_mana`)

> Hồi ngay 60 MP (Phím nhanh [M])

## Liên kết đồ thị (Knowledge Graph)
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_mana_and_arcane_regen]] · [[sys_crafting_and_inventory]]
- Công thức tạo ra: [[recipe_item_potion_mana]]
- Dùng làm nguyên liệu cho: _Chưa là nguyên liệu công thức nào_
- Nguồn thu thập / Rớt từ: [[node_treasure_chest]], [[boss_malakor]]
- Hiển thị cầm tay 2D3D: Ô 32 (`idx = 31`) trong `held_items_2d3d` (`HeldItem2D3D`)
