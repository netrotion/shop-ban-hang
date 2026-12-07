---
id: vfx_boss_s10_leviathan_storm_trident
entity_type: vfx
name: Đinh Ba Sấm Sét Hải Vương (S10 Thalassor)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s10_leviathan_storm_trident
sigil_tex: assets/vfx/boss_skills/sigil_s10.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_s10_leviathan_tidemaster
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

# Đinh Ba Sấm Sét Hải Vương (S10 Thalassor) (`vfx_boss_s10_leviathan_storm_trident`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`64×64`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s10.png` dành riêng cho [[boss_s10_leviathan_tidemaster]].

- **Chủ nhân**: [[boss_s10_leviathan_tidemaster]] · **Lãnh địa bầu trời**: `Bão Tố Vực Thẳm Hải Vương` · **Nhạc nền Boss**: `bgm_boss_abyss_eclipse.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s10_leviathan_tidemaster]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
