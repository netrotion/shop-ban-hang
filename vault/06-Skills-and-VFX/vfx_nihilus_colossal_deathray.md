---
id: vfx_nihilus_colossal_deathray
entity_type: vfx
name: Đại Pháo Tử Quang Nhật Thực & Nhãn Cầu Kỳ Dị (X0 Nihilus)
sheet_prefix: assets/vfx/boss_skills/vfx_boss_x0_nihilus_singularity_eye
sigil_tex: assets/vfx/boss_skills/sigil_x0.png
frame_px:
- 64
- 64
hframes: 6
vframes: 8
owner_boss: boss_x0_nihilus_abyssal_apocalypse
tags:
- vfx
- vfx/boss_skill
code_refs:
- tools/bake_final_boss_nihilus.py
- scripts/combat/vfx_manager.gd
- scripts/entities/nihilus_hand_wraith.gd
- scripts/entities/boss_final_experimental.gd
- scripts/entities/boss_skills/boss_skills_nihilus.gd
- scripts/entities/player_2d3d.gd
- scripts/combat/projectile_3d.gd
- scripts/combat/class_combat_system.gd
- scripts/core/campaign_roster.gd
---

# Đại Pháo Tử Quang Nhật Thực & Nhãn Cầu Kỳ Dị (`vfx_nihilus_colossal_deathray`)

> **Hệ Thống Hiệu Ứng 100% True Pixel 2D3D PBR Độc Bản (Boss X0 Nihilus)** — Toàn bộ chùm Tử Quang, dây xích, bia phong ấn, hiệu ứng khống chế CC, đốt sống nối chi, và cầu hố đen trên không đều được bake thành bộ 3 texture Pixel-PBR (`Albedo + 3D Normal + Selective HDR Emissive`, `FILTER_NEAREST`, `layers = 2`, hoàn toàn không dùng khối 3D wireframe/trụ thô):
> - `assets/vfx/boss_skills/vfx_boss_x0_nihilus_singularity_eye_{albedo,normal,emissive}.png` (`6×8` của `64×64` px): Đạn Nhãn Cầu Kỳ Dị 8 hướng.
> - `assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_{albedo,normal,emissive}.png` (`128×256` px seamless vertical scroll): Chùm Tử Quang plasma 3 mặt cắt giao chéo (`0° / 60° / 120°`, shader cuộn pixel bậc `24 FPS`, bề rộng `2.9m–4.2m`).
> - `assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_cap_{albedo,normal,emissive}.png` (`4×2` của `96×96` px): Hàng 0 Miệng Pháo Tụ Lực (Muzzle Maw), Hàng 1 Vòng Xoáy Chấn Động (Impact Vortex).
> - `assets/vfx/boss_skills/vfx_boss_x0_nihilus_cc_{albedo,normal,emissive}.png` (`4×6` của `64×64` px): Hàng 0 Bia Đá Phong Ấn (Obelisk Stake `2.2m`), Hàng 1 Mắt Xích Rèn Cổ (12 mắt xích tiếp tuyến), Hàng 2–5 4 trạng thái CC (`abyssal_shackle`, `chrono_stasis`, `nightmare_fear`, `gravity_crush`) billboard trực tiếp trên người chơi.
> - `assets/vfx/boss_skills/vfx_boss_x0_nihilus_doom_sphere_{albedo,normal,emissive}.png` (`6×2` của `96×96` px): Hàng 0 Cầu Hố Đen Hư Vô (`spawn_nihilus_pixel_doom_sphere`), Hàng 1 Vụ Nổ Siêu Tân Tinh (`spawn_nihilus_pixel_supernova`).
> - `assets/creatures/boss_x0_nihilus_vertebra_{albedo,normal,emissive}.png` (`4×2` của `64×64` px): Đốt sống rồng nối 4 chi ngoại vi (Hàng 0 nguyên vẹn, Hàng 1 nứt vỡ).
> - `assets/creatures/nihilus_hand_wraith_{0..3}_{albedo,normal,emissive}.png` (`8×24` của `80×80` px mỗi con): 4 Oán Linh Bàn Tay Xương Hư Vô Bất Tử 24 góc nhìn truy sát người chơi & spam chiêu Nihilus.
> - `assets/vfx/boss_skills/sigil_x0.png`: Ấn Trận Pháp Nhật Thực dưới mặt đất.

## Ứng Dụng Trong Chiến Đấu
1. **Phía Boss ([[boss_x0_nihilus_abyssal_apocalypse]])**: Thiên Nhãn & Tứ Đại Tử Quang quét chùm Deathray khổng lồ xuyên không trung 3D, phối hợp hiệu ứng áp chế viền màn hình (`_dread_edges`) và Nhãn Cầu Kỳ Dị truy sát đa độ cao.
2. **Phía Người Chơi ([[scepter_nihilus_apocalypse]])**: Phóng tia Tử Quang 3D dài `22.0m` (`1.18×` sát thương xuyên thấu đa bộ phận qua `_collect_ray_hits`) kèm 3 Nhãn Cầu Kỳ Dị dẫn đường `homing`.

## Liên kết đồ thị (Knowledge Graph)
- Chủ nhân: [[boss_x0_nihilus_abyssal_apocalypse]]
- Vũ khí sử dụng: [[scepter_nihilus_apocalypse]]
- Hệ thống: [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
