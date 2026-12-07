---
id: vfx_boss_s5_ouroboros_drill_fang
entity_type: vfx
name: Mũi Khoan Tinh Thể Hắc Diện (S5 Ouroboros)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s5_ouroboros_drill_fang
sigil_tex: assets/vfx/boss_skills/sigil_s5.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_s5_abyssal_wyrm_ouroboros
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

# Mũi Khoan Tinh Thể Hắc Diện (S5 Ouroboros) (`vfx_boss_s5_ouroboros_drill_fang`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`64×64`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s5.png` dành riêng cho [[boss_s5_abyssal_wyrm_ouroboros]].

- **Chủ nhân**: [[boss_s5_abyssal_wyrm_ouroboros]] · **Lãnh địa bầu trời**: `Vực Thẳm Mạch Tinh Thể` · **Nhạc nền Boss**: `bgm_boss_wild_hive.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s5_abyssal_wyrm_ouroboros]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
