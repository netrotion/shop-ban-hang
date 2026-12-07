---
id: chest_chrono
entity_type: item
order: 94
tier: 4
tags:
- item
- item/armor
name: Chiến Bào Thời Không Tinh Sư
kind: armor
slot: body
armor_set: chrono
bonus_hp: 50
bonus_mana: 90
defense: 10
dmg_bonus: 0.14
mana_discount: 0.12
icon: res://assets/items/chest_chrono.png
glow:
- 0.4
- 0.96
- 1.0
desc: '+50 HP, +90 MP, +10 DEF, +14% DMG, -12% MP · Chiến bào Thời Không (Trọn bộ: +16 MP/s & Ngưng Đọng).'
code_refs:
- scripts/core/game_data.gd
- scripts/core/class_registry.gd
- scripts/entities/player_2d3d.gd
- scripts/main_game.gd
---

# Chiến Bào Thời Không Tinh Sư (`chest_chrono`)

> +50 HP, +90 MP, +10 DEF, +14% DMG, -12% MP · Chiến bào Thời Không (Trọn bộ: +16 MP/s & Ngưng Đọng).

## Liên kết đồ thị (Knowledge Graph)
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_armor_and_equipment]] · [[sys_crafting_and_inventory]]
- Công thức tạo ra: [[recipe_chest_chrono]]
- Dùng làm nguyên liệu cho: _Trang bị / Tiêu hao trực tiếp_
- Nguồn thu thập / Rớt từ: _Chế tạo tại [[station_workbench]]_
- Hiệu ứng 2D3D VFX: _Không kích hoạt VFX đạn_
- Thuộc trọn bộ giáp (`chrono`): [[helm_chrono]] · [[chest_chrono]] · [[greaves_chrono]]
