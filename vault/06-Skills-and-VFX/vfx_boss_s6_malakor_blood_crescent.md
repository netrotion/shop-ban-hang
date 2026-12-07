---
id: vfx_boss_s6_malakor_blood_crescent
entity_type: vfx
name: Trăng Khuyết Đoạt Mệnh Huyết Nguyệt (S6 Malakor)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s6_malakor_blood_crescent
sigil_tex: assets/vfx/boss_skills/sigil_s6.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_malakor
tags:
- vfx
- vfx/boss_skill
code_refs:
- tools/bake_boss_skill_vfx.py
- scripts/combat/projectile_3d.gd
- scripts/combat/vfx_manager.gd
- scripts/core/campaign_roster.gd
- scripts/entities/boss_malakor.gd
---

# Trăng Khuyết Đoạt Mệnh Huyết Nguyệt (S6 Malakor) (`vfx_boss_s6_malakor_blood_crescent`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`64×64`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s6.png` dành riêng cho [[boss_malakor]].

- **Chủ nhân**: [[boss_malakor]] · **Lãnh địa bầu trời**: `Thực Nhật Huyết Nguyệt` · **Nhạc nền Boss**: `bgm_boss.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_malakor]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
