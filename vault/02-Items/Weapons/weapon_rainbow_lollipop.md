---
id: weapon_rainbow_lollipop
entity_type: item
order: 118
tier: 2
tags:
- item
- item/weapon
- class/melee
name: Kẹo Mút Xoáy Cầu Vồng
kind: melee_zenith
weapon_class: melee
damage: 88
range: 5.2
proj_speed: 23.0
knockback: 6.4
cooldown: 0.30
mana_cost: 0
icon: res://assets/items/weapon_rainbow_lollipop.png
glow:
- 1.0
- 0.56
- 0.76
desc: "Kẹo mút xoáy 5 sắc màu! Đặc biệt khi Bé Chong Chóng Kẹo Mút cầm: hóa Kẹo Khổng Lồ x1.45 sát thương, quạt 5 lốc kẹo cầu vồng & hồi máu!"
uses_vfx:
- vfx_slash_arc
- vfx_sword_wave
code_refs:
- scripts/core/game_data.gd
- scripts/entities/held_item_2d3d.gd
- scripts/combat/class_combat_system.gd
- scripts/entities/player_2d3d.gd
- scripts/main_game.gd
---

# Kẹo Mút Xoáy Cầu Vồng (`weapon_rainbow_lollipop`)

> **Vật phẩm Kẹo Mút Xoáy 5 Sắc Màu (Đỏ · Cam · Vàng · Xanh Lá · Xanh Dương)** tách thành Item vũ khí độc lập!
> - **Mọi nhân vật khác cầm**: Đập kẹo ngọt tầm `3.8m` (`88 DMG`, `0 MP`) + phóng `1` sóng kẹo cầu vồng xuyên thấu.
> - **Thiết kế đặc biệt khi [[hero_lollipop_kid]] cầm**: Tự động đổi sang dáng cầm **Kẹo Mút Khổng Lồ siêu to (`held_items_ext_2d3d` ô `71`, `1.52×`)** dựng oai vệ ngay cạnh khuôn mặt má phính; mỗi nhát vung cường hóa **`×1.45` sát thương (`5.4m` vòng quét cầu vồng)**, bắn quạt **5 sóng xoáy 5 sắc màu**, hồi `+4 HP` khi trúng đích và tăng tốc quay chong chóng trên mũ!

## Liên kết đồ thị (Knowledge Graph)
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]] · [[sys_crafting_and_inventory]]
- Công thức tạo ra: [[recipe_weapon_rainbow_lollipop]]
- Nhân vật đồng bộ đặc biệt: [[hero_lollipop_kid]] · [[skin_lollipop_kid]]
- Hiệu ứng 2D3D VFX: [[vfx_slash_arc]] · [[vfx_sword_wave]]
