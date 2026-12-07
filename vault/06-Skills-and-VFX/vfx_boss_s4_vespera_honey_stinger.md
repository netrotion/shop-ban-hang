---
id: vfx_boss_s4_vespera_honey_stinger
entity_type: vfx
name: Kim Độc Mật Pha Lê (S4 Vespera)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s4_vespera_honey_stinger
sigil_tex: assets/vfx/boss_skills/sigil_s4.png
frame_px:
- 48
- 48
hframes: 6
vframes: 8
owner_boss: boss_s4_vespera_matriarch
tags:
- vfx
- vfx/boss_skill
code_refs:
- tools/bake_boss_skill_vfx.py
- scripts/combat/projectile_3d.gd
- scripts/combat/vfx_manager.gd
- scripts/core/campaign_roster.gd
- scripts/entities/campaign_boss.gd
---

# Kim Độc Mật Pha Lê (S4 Vespera) (`vfx_boss_s4_vespera_honey_stinger`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`48×48`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s4.png` dành riêng cho [[boss_s4_vespera_matriarch]].

- **Chủ nhân**: [[boss_s4_vespera_matriarch]] · **Lãnh địa bầu trời**: `Tổ Pha Lê Mật Hoàng Kim` · **Nhạc nền Boss**: `bgm_boss_wild_hive.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s4_vespera_matriarch]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
