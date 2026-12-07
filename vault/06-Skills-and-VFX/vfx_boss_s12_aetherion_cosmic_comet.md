---
id: vfx_boss_s12_aetherion_cosmic_comet
entity_type: vfx
name: Đại Kiếm Sao Chổi Tinh Hà (S12 Aetherion)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s12_aetherion_cosmic_comet
sigil_tex: assets/vfx/boss_skills/sigil_s12.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_s12_aetherion_eternal_architect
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

# Đại Kiếm Sao Chổi Tinh Hà (S12 Aetherion) (`vfx_boss_s12_aetherion_cosmic_comet`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`64×64`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s12.png` dành riêng cho [[boss_s12_aetherion_eternal_architect]].

- **Chủ nhân**: [[boss_s12_aetherion_eternal_architect]] · **Lãnh địa bầu trời**: `Cõi Vĩnh Hằng Đấng Kiến Tạo` · **Nhạc nền Boss**: `bgm_boss_cosmic_final.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s12_aetherion_eternal_architect]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
