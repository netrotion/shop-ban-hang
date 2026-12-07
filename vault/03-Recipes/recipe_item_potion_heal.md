---
id: recipe_item_potion_heal
entity_type: recipe
order: 8
result: item_potion_heal
count: 2
station: station_workbench
ing:
  item_gel: 3
  item_wood: 1
tags:
- recipe
code_refs:
- scripts/core/game_data.gd
- scripts/ui/game_hud.gd
---

# Công thức: Bình Máu Đỏ (`recipe_item_potion_heal`)

- **Thành phẩm**: [[item_potion_heal]] × 2
- **Trạm yêu cầu**: [[station_workbench]]
- **Hệ thống**: [[sys_crafting_and_inventory]] · [[00-MOC-Gameplay-Graph]]

## Nguyên liệu
- [[item_gel]] × 3 (Gel Tinh Thể)
- [[item_wood]] × 1 (Gỗ Sồi)
