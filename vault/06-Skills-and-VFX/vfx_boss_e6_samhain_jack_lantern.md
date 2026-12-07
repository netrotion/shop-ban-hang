---
id: vfx_boss_e6_samhain_jack_lantern
entity_type: vfx
name: Bom Bí Ngô Hắc Hỏa Linh Hồn (E6 Samhain)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_e6_samhain_jack_lantern
sigil_tex: assets/vfx/boss_skills/sigil_e6.png
frame_px:
- 48
- 48
hframes: 6
vframes: 8
owner_boss: boss_e6_pumpkin_dreadlord_samhain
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

# Bom Bí Ngô Hắc Hỏa Linh Hồn (E6 Samhain) (`vfx_boss_e6_samhain_jack_lantern`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`48×48`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_e6.png` dành riêng cho [[boss_e6_pumpkin_dreadlord_samhain]].

- **Chủ nhân**: [[boss_e6_pumpkin_dreadlord_samhain]] · **Lãnh địa bầu trời**: `Đêm Hội Bí Ngô Hắc Hỏa` · **Nhạc nền Boss**: `bgm_boss_carnival.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_e6_pumpkin_dreadlord_samhain]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
