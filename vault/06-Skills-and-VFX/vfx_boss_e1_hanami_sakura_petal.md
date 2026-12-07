---
id: vfx_boss_e1_hanami_sakura_petal
entity_type: vfx
name: Vũ Điệu Cánh Hoa Anh Đào Linh Phong (E1 Hanami)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_e1_hanami_sakura_petal
sigil_tex: assets/vfx/boss_skills/sigil_e1.png
frame_px:
- 48
- 48
hframes: 6
vframes: 8
owner_boss: boss_e1_sakura_stag_kami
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

# Vũ Điệu Cánh Hoa Anh Đào Linh Phong (E1 Hanami) (`vfx_boss_e1_hanami_sakura_petal`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`48×48`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_e1.png` dành riêng cho [[boss_e1_sakura_stag_kami]].

- **Chủ nhân**: [[boss_e1_sakura_stag_kami]] · **Lãnh địa bầu trời**: `Chiều Xuân Hoa Anh Đào` · **Nhạc nền Boss**: `bgm_boss_royal.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_e1_sakura_stag_kami]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
