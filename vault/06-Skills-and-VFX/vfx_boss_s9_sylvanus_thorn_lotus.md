---
id: vfx_boss_s9_sylvanus_thorn_lotus
entity_type: vfx
name: Đóa Sen Gai Bào Tử Thần Mộc (S9 Sylvanus)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s9_sylvanus_thorn_lotus
sigil_tex: assets/vfx/boss_skills/sigil_s9.png
frame_px:
- 48
- 48
hframes: 6
vframes: 8
owner_boss: boss_s9_verdant_behemoth_sylvanus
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

# Đóa Sen Gai Bào Tử Thần Mộc (S9 Sylvanus) (`vfx_boss_s9_sylvanus_thorn_lotus`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`48×48`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s9.png` dành riêng cho [[boss_s9_verdant_behemoth_sylvanus]].

- **Chủ nhân**: [[boss_s9_verdant_behemoth_sylvanus]] · **Lãnh địa bầu trời**: `Đại Ngàn Thần Mộc Phát Quang` · **Nhạc nền Boss**: `bgm_boss_wild_hive.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s9_verdant_behemoth_sylvanus]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
