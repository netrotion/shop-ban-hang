---
id: vfx_boss_s1_royal_gel_prism
entity_type: vfx
name: Mảnh Lăng Kính Gel Hoàng Gia (S1 Gelora)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s1_royal_gel_prism
sigil_tex: assets/vfx/boss_skills/sigil_s1.png
frame_px:
- 48
- 48
hframes: 6
vframes: 8
owner_boss: boss_s1_prism_slime_emperor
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

# Mảnh Lăng Kính Gel Hoàng Gia (S1 Gelora) (`vfx_boss_s1_royal_gel_prism`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`48×48`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s1.png` dành riêng cho [[boss_s1_prism_slime_emperor]].

- **Chủ nhân**: [[boss_s1_prism_slime_emperor]] · **Lãnh địa bầu trời**: `Lãnh Địa Lăng Kính Ngọc Lục` · **Nhạc nền Boss**: `bgm_boss_royal.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s1_prism_slime_emperor]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
