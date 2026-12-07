---
id: vfx_boss_s7_vulcan_magma_meteor
entity_type: vfx
name: Thiên Thạch Búa Lửa Địa Tâm (S7 Vulcanus)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s7_vulcan_magma_meteor
sigil_tex: assets/vfx/boss_skills/sigil_s7.png
frame_px:
- 48
- 48
hframes: 6
vframes: 8
owner_boss: boss_s7_magma_bastion_vulcan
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

# Thiên Thạch Búa Lửa Địa Tâm (S7 Vulcanus) (`vfx_boss_s7_vulcan_magma_meteor`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`48×48`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s7.png` dành riêng cho [[boss_s7_magma_bastion_vulcan]].

- **Chủ nhân**: [[boss_s7_magma_bastion_vulcan]] · **Lãnh địa bầu trời**: `Lò Luyện Địa Tâm Dung Nham` · **Nhạc nền Boss**: `bgm_boss.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s7_magma_bastion_vulcan]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
