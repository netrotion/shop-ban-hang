---
id: vfx_boss_e7_omega_phase_xblade
entity_type: vfx
name: Song Kiếm Laser Phase-X (E7 Omega-Zero)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_e7_omega_phase_xblade
sigil_tex: assets/vfx/boss_skills/sigil_e7.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_e7_omega_chronos_prime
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

# Song Kiếm Laser Phase-X (E7 Omega-Zero) (`vfx_boss_e7_omega_phase_xblade`)

> **Texture Chiêu Thức Độc Bản 100% (Không Dùng Chung Texture)** — Bộ sprite 8 hướng × 6 frame Pixel-PBR (`64×64`, Albedo + 3D Normal + Selective HDR Emissive) kết hợp Ấn Trận Pháp Sàn Độc Bản `sigil_e7.png` dành riêng cho [[boss_e7_omega_chronos_prime]].

- **Chủ nhân**: [[boss_e7_omega_chronos_prime]] · **Lãnh địa bầu trời**: `Không Thời Gian Vỡ Vụn Tầng 100` · **Nhạc nền Boss**: `bgm_boss_cosmic_final.wav` ([[sys_adaptive_soundtrack_bgm]])
- Liên kết: [[boss_e7_omega_chronos_prime]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
