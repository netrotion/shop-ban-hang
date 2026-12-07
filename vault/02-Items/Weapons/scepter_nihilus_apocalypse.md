---
id: scepter_nihilus_apocalypse
entity_type: item
order: 117
tier: 4
tags:
- item
- item/weapon
- class/mage
name: Quyền Trượng Hư Vô Tử Quang
kind: mage
weapon_class: mage
class_id: mage
damage: 168
mana_cost: 14
cooldown: 0.3
range: 22.0
proj_speed: 28.0
knockback: 7.5
icon: res://assets/items/scepter_nihilus_apocalypse.png
glow:
- 1.0
- 0.22
- 0.56
desc: Chiến lợi phẩm Đấng Hư Vô Nihilus — Bắn tia Tử Quang 3D xuyên phá 22m kèm 3 Nhãn Cầu Kỳ Dị truy sát!
uses_vfx:
- vfx_nihilus_colossal_deathray
- vfx_star_bolt
dropped_by:
- boss_x0_nihilus_abyssal_apocalypse
code_refs:
- scripts/core/game_data.gd
- scripts/core/campaign_roster.gd
- scripts/combat/class_combat_system.gd
- scripts/entities/held_item_2d3d.gd
- scripts/entities/player_2d3d.gd
- scripts/main_game.gd
---

# Quyền Trượng Hư Vô Tử Quang (`scepter_nihilus_apocalypse`)

> Chiến lợi phẩm Đấng Hư Vô Nihilus — Bắn tia Tử Quang 3D xuyên phá 22m kèm 3 Nhãn Cầu Kỳ Dị truy sát!

## Cơ Chế Chiến Đấu 3D (`ClassCombatSystem`)
- **Tia Tử Quang 3D (`22m`)**: Phóng chùm Deathray Đỏ Thẫm – Tím Hư Vô dài `22.0m` xuyên thấu mọi mục tiêu và từng bộ phận Boss (`_collect_ray_hits` ở `1.18×` sát thương gốc = ~198 DMG cơ bản trước cộng hưởng giáp/nhân).
- **3 Nhãn Cầu Kỳ Dị Truy Sát**: Đồng thời phóng 3 quả cầu mắt `res://assets/vfx/boss_skills/vfx_boss_x0_nihilus_singularity_eye` bay theo quỹ đạo `homing` bám đuổi độ cao 3D thật.

## Liên kết đồ thị (Knowledge Graph)
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_classes_leveling_and_accessories]] · [[sys_combat_and_physics]]
- Công thức tạo ra: _Chiến lợi phẩm độc quyền từ Boss tối thượng_
- Nguồn thu thập / Rớt từ: [[boss_x0_nihilus_abyssal_apocalypse]]
- Hiệu ứng 2D3D VFX: [[vfx_nihilus_colossal_deathray]], [[vfx_star_bolt]]
- Vũ khí cùng nhánh `mage`: [[staff_eclipse_prism]] · [[scepter_omega_singularity]]
