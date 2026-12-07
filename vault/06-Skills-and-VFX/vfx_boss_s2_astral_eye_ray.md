---
id: vfx_boss_s2_astral_eye_ray
entity_type: vfx
name: Tia Nhãn Tinh Thiên Văn (S2 Orbis)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s2_astral_eye_ray
sigil_tex: assets/vfx/boss_skills/sigil_s2.png
frame_px:
- 48
- 48
hframes: 6
vframes: 8
owner_boss: boss_s2_astral_watcher_oculus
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

# Tia Nhãn Tinh Thiên Văn (S2 Orbis) (`vfx_boss_s2_astral_eye_ray`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`48×48`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s2.png` dành riêng cho [[boss_s2_astral_watcher_oculus]].

- **Chủ nhân**: [[boss_s2_astral_watcher_oculus]] · **Lãnh địa bầu trời**: `Tinh Vân Thiên Văn Cổ` · **Nhạc nền Boss**: `bgm_boss_crypt.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s2_astral_watcher_oculus]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
