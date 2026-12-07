---
id: vfx_boss_s8_chrono_gear_lance
entity_type: vfx
name: Bánh Răng Thương Thời Không (S8 Castor & Pollux)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_s8_chrono_gear_lance
sigil_tex: assets/vfx/boss_skills/sigil_s8.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_s8_chrono_twins_castor_pollux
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

# Bánh Răng Thương Thời Không (S8 Castor & Pollux) (`vfx_boss_s8_chrono_gear_lance`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`64×64`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_s8.png` dành riêng cho [[boss_s8_chrono_twins_castor_pollux]].

- **Chủ nhân**: [[boss_s8_chrono_twins_castor_pollux]] · **Lãnh địa bầu trời**: `Đấu Trường Dây Cót Lưỡng Cực` · **Nhạc nền Boss**: `bgm_boss_clockwork.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_s8_chrono_twins_castor_pollux]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
