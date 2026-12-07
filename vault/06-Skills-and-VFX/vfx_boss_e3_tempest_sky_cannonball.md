---
id: vfx_boss_e3_tempest_sky_cannonball
entity_type: vfx
name: Đạn Đại Bác Không Tặc Aether (E3 Skydrake)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_e3_tempest_sky_cannonball
sigil_tex: assets/vfx/boss_skills/sigil_e3.png
frame_px:
- 48
- 48
hframes: 6
vframes: 8
owner_boss: boss_e3_sky_galleon_tempest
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

# Đạn Đại Bác Không Tặc Aether (E3 Skydrake) (`vfx_boss_e3_tempest_sky_cannonball`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`48×48`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_e3.png` dành riêng cho [[boss_e3_sky_galleon_tempest]].

- **Chủ nhân**: [[boss_e3_sky_galleon_tempest]] · **Lãnh địa bầu trời**: `Bầu Trời Bão Tố Không Tặc` · **Nhạc nền Boss**: `bgm_boss_clockwork.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_e3_sky_galleon_tempest]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
