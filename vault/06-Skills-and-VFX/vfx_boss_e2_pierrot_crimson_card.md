---
id: vfx_boss_e2_pierrot_crimson_card
entity_type: vfx
name: Lá Bài Tarot Huyết Sắc (E2 Pierrot)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_e2_pierrot_crimson_card
sigil_tex: assets/vfx/boss_skills/sigil_e2.png
frame_px:
- 48
- 48
hframes: 6
vframes: 8
owner_boss: boss_e2_bloodmoon_jester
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

# Lá Bài Tarot Huyết Sắc (E2 Pierrot) (`vfx_boss_e2_pierrot_crimson_card`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`48×48`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_e2.png` dành riêng cho [[boss_e2_bloodmoon_jester]].

- **Chủ nhân**: [[boss_e2_bloodmoon_jester]] · **Lãnh địa bầu trời**: `Rạp Xiếc Đêm Huyết Sắc` · **Nhạc nền Boss**: `bgm_boss_carnival.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_e2_bloodmoon_jester]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
