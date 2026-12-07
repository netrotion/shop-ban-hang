---
id: recipe_item_potion_mana
entity_type: recipe
order: 16
result: item_potion_mana
count: 2
station: station_workbench
ing:
  item_crystal_aether: 1
  item_gel: 2
tags:
- recipe
code_refs:
- scripts/core/game_data.gd
- scripts/ui/game_hud.gd
---

# Công thức: Bình Mana Tinh Quang (`recipe_item_potion_mana`)

- **Thành phẩm**: [[item_potion_mana]] × 2
- **Trạm yêu cầu**: [[station_workbench]]
- **Hệ thống**: [[sys_mana_and_arcane_regen]] · [[sys_crafting_and_inventory]] · [[00-MOC-Gameplay-Graph]]

## Nguyên liệu
- [[item_crystal_aether]] × 1 (Tinh Thể Aether)
- [[item_gel]] × 2 (Gel Tinh Thể)
