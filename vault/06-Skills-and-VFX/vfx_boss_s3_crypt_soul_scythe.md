---
id: vfx_boss_s3_crypt_soul_scythe
entity_type: vfx
name: Lưỡi Hái Xích Hồn Chuông (S3 Ossian)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s3_crypt_soul_scythe
sigil_tex: assets/vfx/boss_skills/sigil_s3.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_s3_warden_graveknight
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

# Lưỡi Hái Xích Hồn Chuông (S3 Ossian) (`vfx_boss_s3_crypt_soul_scythe`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`64×64`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s3.png` dành riêng cho [[boss_s3_warden_graveknight]].

- **Chủ nhân**: [[boss_s3_warden_graveknight]] · **Lãnh địa bầu trời**: `Sương Mù Cổ Mộ Linh Hồn` · **Nhạc nền Boss**: `bgm_boss_crypt.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s3_warden_graveknight]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
