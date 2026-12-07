---
id: vfx_boss_e4_sphinx_ankh_sandblade
entity_type: vfx
name: Lưỡi Liềm Cát Phù Hiệu Ankh (E4 Aurea)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_e4_sphinx_ankh_sandblade
sigil_tex: assets/vfx/boss_skills/sigil_e4.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_e4_mirage_sand_sphinx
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

# Lưỡi Liềm Cát Phù Hiệu Ankh (E4 Aurea) (`vfx_boss_e4_sphinx_ankh_sandblade`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`64×64`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_e4.png` dành riêng cho [[boss_e4_mirage_sand_sphinx]].

- **Chủ nhân**: [[boss_e4_mirage_sand_sphinx]] · **Lãnh địa bầu trời**: `Ảo Ảnh Hoàng Hôn Sa Mạc` · **Nhạc nền Boss**: `bgm_boss_abyss_eclipse.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_e4_mirage_sand_sphinx]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
