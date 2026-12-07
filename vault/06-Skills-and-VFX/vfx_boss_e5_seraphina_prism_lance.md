---
id: vfx_boss_e5_seraphina_prism_lance
entity_type: vfx
name: Thánh Thương Hồ Điệp Cầu Vồng (E5 Seraphina)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_e5_seraphina_prism_lance
sigil_tex: assets/vfx/boss_skills/sigil_e5.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_e5_seraphina_prism_empress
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

# Thánh Thương Hồ Điệp Cầu Vồng (E5 Seraphina) (`vfx_boss_e5_seraphina_prism_lance`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`64×64`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_e5.png` dành riêng cho [[boss_e5_seraphina_prism_empress]].

- **Chủ nhân**: [[boss_e5_seraphina_prism_empress]] · **Lãnh địa bầu trời**: `Cực Quang Cầu Vồng Khúc Xạ` · **Nhạc nền Boss**: `bgm_boss_empress.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_e5_seraphina_prism_empress]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
