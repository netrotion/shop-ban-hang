"""Batch 07 Expansion Boss Baker (S20 Solar Obelisk Amun-Ra).

Bakes:
  - assets/creatures/boss_s20_solar_obelisk_amunra_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_s20_solar_ankh_lance_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_s20.png (128x128, solar_obelisk_sigil)
  - exports/turnaround_boss_batch_07.png
"""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path
from typing import Callable

import numpy as np
from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parent.parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import lib_expansion_boss_builder as _eb
if not hasattr(_eb, "ImageFont"):
    _eb.ImageFont = ImageFont
from lib_expansion_boss_builder import (
    CHARACTER_PITCH_BANDS,
    FOOT_FRAC_BY_BAND,
    M1,
    M2,
    M3,
    M4,
    M5,
    M6,
    RELIEF_FLUTED_ARMOR,
    RELIEF_NONE,
    RELIEF_VORONOI_BASALT,
    TURNAROUND_DIRS,
    ItemSculptBuilder,
    SculptBuffer,
    _cell_border_clipped,
    bake_boss_projectile_trio,
    bake_boss_sigil_png,
    bake_single_boss_trio,
    build_item_palettes,
    render_boss_batch_turnaround_board,
    rot_x,
    rot_y,
    rot_z,
    shade_sculpt_buffer,
)
from lib_item_sculptor import RELIEF_NEMES_STRIPES

M7 = 7  # Deep carved dark obsidian/basalt recesses (eye slits, chest reactor shrine cavity & shadowed mask backing)
M8 = 8  # Rich Egyptian turquoise-jade non-emissive jewel inlay (Usekh collar beads, scarab elytra & temple trim)


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    act_map = {8: 0.50, 9: 0.94, 10: 1.0, 11: 0.38}
    rec_map = {8: -0.60, 9: -0.90, 10: 1.0, 11: 0.35}
    return "act", ang, act_map[col], rec_map[col]


def _verify_zero_scale_pop(
    boss_id: str,
    build_frame_fn: Callable[[ItemSculptBuilder, int, float], None],
    mat_palette_keys: dict[int, str],
    emissive_map: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    spec_mats: set[int],
    frame_px: int,
    base_scale: float,
) -> tuple[float, int]:
    """Verify the exact locked eff_scale used by bake_single_boss_trio and count any per-cell shrinks (must be 0!)."""
    pals = build_item_palettes()
    ramps = {mid: pals[pk] for mid, pk in mat_palette_keys.items()}
    col_scenes: list[ItemSculptBuilder] = []
    for c in range(12):
        sc = ItemSculptBuilder()
        build_frame_fn(sc, c, (c % 4) / 4.0)
        col_scenes.append(sc)

    eff_scale = float(base_scale)
    for _ in range(5):
        clipped = False
        for band_i, (_, _, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS):
            foot = frame_px * FOOT_FRAC_BY_BAND[band_i]
            for dir_i in (0, 2, 4, 6):
                yaw_deg = float(TURNAROUND_DIRS[dir_i][2])
                for c_probe in (0, 6, 8, 9, 10):
                    buf = SculptBuffer(frame_px, frame_px, pitch_deg=pitch_deg, foot_row_from_bottom=foot)
                    buf.set_camera_yaw(yaw_deg)
                    col_scenes[c_probe].render_transformed(buf, scale=eff_scale, min_capsule_r=0.0)
                    alb, _, _ = shade_sculpt_buffer(buf, ramps, emissive_mats=emissive_map, spec_mat_ids=spec_mats)
                    if _cell_border_clipped(alb):
                        clipped = True
                        break
                if clipped:
                    break
            if clipped:
                break
        if not clipped:
            break
        eff_scale *= 0.88

    shrink_cells = 0
    for band_i, (_, _, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS):
        foot = frame_px * FOOT_FRAC_BY_BAND[band_i]
        for dir_i in range(8):
            yaw_deg = float(TURNAROUND_DIRS[dir_i][2])
            for c in range(12):
                buf = SculptBuffer(frame_px, frame_px, pitch_deg=pitch_deg, foot_row_from_bottom=foot)
                buf.set_camera_yaw(yaw_deg)
                col_scenes[c].render_transformed(buf, scale=eff_scale, min_capsule_r=0.0)
                alb, _, _ = shade_sculpt_buffer(buf, ramps, emissive_mats=emissive_map, spec_mat_ids=spec_mats)
                if _cell_border_clipped(alb):
                    shrink_cells += 1
                    print(f"    [WARN] {boss_id} scale-pop cell: band={band_i}, dir={dir_i}, col={c}")
    return eff_scale, shrink_cells


# ==============================================================================
# BOSS S20: SOLAR OBELISK AMUN-RA ("Cự Tháp Thái Dương Amun-Ra")
# Monumental levitating golden-sandstone Pharaoh Obelisk-Golem crowned with a
# blazing Solar Disk & rearing golden Cobra Uraeus, wide sweeping striped
# lapis-and-gold Nemes headdress fins, carved glowing turquoise-amber hieroglyph
# monolith chest housing a winged golden scarab reactor heart, and 4 chunky
# floating articulated sandstone-gold obelisk pylons/arms orbiting the torso!
# ==============================================================================
S20_PALETTES = {
    M1: "potato_gold",   # Carved warm desert golden-sandstone monolith torso, floating obelisk shafts & temple masonry
    M2: "solar_gold",    # Gleaming imperial Pharaoh gold (mask plates, Uraeus cobra, Nemes stripes, capstones, winged scarab)
    M3: "chrono_navy",   # Deep royal Egyptian Lapis Lazuli blue (Nemes headdress fins, collar stripes, chin-beard & obelisk inlays)
    M4: "bronze",        # Weathered desert bronze-sandstone plinth skirt, shoulder armor brackets & floating pylon collars
    M5: "gold_core",     # HDR Emissive #1: Blazing solar amber-gold (Solar Disk plasma core, scarab heart, prism beams, capstone tips)
    M6: "cyan_core",     # HDR Emissive #2: Mystical Egyptian turquoise-cyan (carved monolith hieroglyphs, Pharaoh eyes, levitation rings)
    M7: "obsidian",      # Deep basalt/obsidian recesses (eye sockets, recessed scarab heart shrine cavity & shadowed stone joints)
    M8: "soul_teal",     # Non-emissive inlaid turquoise-jade temple beads, Usekh collar jewels & scarab wing trims
}
S20_EMISSIVES = {
    M5: ((255, 198, 42), (242, 118, 16)),   # Saturated blazing solar amber-gold (NO white washout!)
    M6: ((34, 244, 218), (12, 182, 174)),   # Saturated mystical Egyptian turquoise-cyan (NO white washout!)
}


def _add_floating_obelisk_pylon(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    length: float,
    width: float,
    part_base: int,
    charge_glow: float = 0.0,
    is_upper: bool = True,
) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    """Sculpt a chunky articulated floating sandstone-gold obelisk pylon/arm with golden pyramidion capstone & turquoise glyphs."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def lp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def lv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    shaft_h = length * 0.65
    cap_h = length * 0.37
    base_y = -shaft_h * 0.52
    top_y = shaft_h * 0.48

    # Main carved tapered sandstone obelisk shaft (RELIEF_VORONOI_BASALT)
    sc.add_beveled_box(
        lp(0.0, 0.0, 0.0), (width, shaft_h, width), width * 0.16,
        M1, part_base, rot_mat=R, relief=RELIEF_VORONOI_BASALT, top_scale=0.72,
    )
    # Heavy bronze-and-gold temple base plinth collar + glowing turquoise levitation ring!
    sc.add_beveled_box(
        lp(0.0, base_y, 0.0), (width * 1.18, width * 0.56, width * 1.18), width * 0.14,
        M4, part_base + 1, rot_mat=R, relief=RELIEF_FLUTED_ARMOR, top_scale=0.88,
    )
    sc.add_ring_torus(
        lp(0.0, base_y - width * 0.36, 0.0), width * 0.60, max(0.42, width * 0.12),
        M6, part_base + 2, rot_mat=R @ rot_x(90.0), n_seg=14, n_sides=6,
    )
    # Upper gilded Pharaoh temple collar & lapis band directly beneath golden pyramidion capstone
    sc.add_beveled_box(
        lp(0.0, top_y - 0.12, 0.0), (width * 0.98, width * 0.46, width * 0.98), width * 0.12,
        M2, part_base + 3, rot_mat=R, top_scale=0.86,
    )
    sc.add_ring_torus(
        lp(0.0, top_y - width * 0.40, 0.0), width * 0.50, max(0.38, width * 0.11),
        M3, part_base + 3, rot_mat=R @ rot_x(90.0), n_seg=12, n_sides=6,
    )

    # Bold glowing turquoise & amber carved hieroglyph rune strips on ALL 4 obelisk faces!
    glyph_r = max(0.46, width * 0.13)
    for fi in range(4):
        fa = fi * math.pi * 0.5
        nx, nz = math.cos(fa), math.sin(fa)
        p_g0 = lp(nx * (width * 0.48), base_y + width * 0.44, nz * (width * 0.48))
        p_g1 = lp(nx * (width * 0.38), top_y - width * 0.34, nz * (width * 0.38))
        sc.sculpt_capsule(p_g0, p_g1, glyph_r, glyph_r * 0.86, M6, part_base + 4)
        sc.sculpt_ellipsoid(
            lp(nx * (width * 0.46), 0.0, nz * (width * 0.46)),
            (glyph_r * 1.48, glyph_r * 1.90, glyph_r * 1.48),
            M5 if (fi % 2 == 0 or charge_glow > 0.3) else M2,
            part_base + 4,
            local_rot=R,
        )

    # Monumental Gleaming Golden Pyramidion Capstone crowning the floating obelisk!
    sc.add_crystal_prism(
        lp(0.0, top_y + 0.05, 0.0), lv(0.0, 1.0, 0.0),
        cap_h, width * 0.58, M2, part_base + 5, n_sides=4, tip_frac=0.92, taper=0.94,
    )
    # Blazing Solar-Amber Prism Crystal Tip at the pyramidion apex!
    tip_scale = 1.0 + charge_glow * 0.44
    tip_pos = lp(0.0, top_y + cap_h * 0.94, 0.0)
    sc.add_faceted_gem(
        tip_pos,
        (max(0.86, width * 0.25) * tip_scale, max(1.15, width * 0.35) * tip_scale, max(0.86, width * 0.25) * tip_scale),
        M5, part_base + 6, rot_mat=R, n_sides=6,
    )
    if charge_glow > 0.35 and is_upper:
        sc.add_ring_torus(
            lp(0.0, top_y + cap_h * 0.62, 0.0), width * 0.70 * (0.92 + 0.22 * charge_glow), 0.50,
            M6, part_base + 7, rot_mat=R @ rot_x(90.0), n_seg=14, n_sides=6,
        )

    base_pos = lp(0.0, base_y - width * 0.42, 0.0)
    return tip_pos, base_pos


def _add_pharaoh_crown_and_nemes(
    sc: ItemSculptBuilder,
    tp: Callable[[float, float, float], tuple[float, float, float]],
    tv: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    R_t: np.ndarray,
    col: int,
    ang: float,
    part_base: int,
) -> None:
    """Sculpt Amun-Ra's Pharaoh mask, bold wide striped lapis-and-gold Nemes fins, Cobra Uraeus & Blazing Solar Disk!"""
    head_y = 12.6
    head_z = 0.8
    R_h = R_t

    # 1. Regal Golden-and-Obsidian Pharaoh Funerary Mask Head
    sc.add_beveled_box(tp(0.0, head_y, head_z), (7.4, 8.2, 7.4), 1.35, M7, part_base, rot_mat=R_h, top_scale=1.08)
    # Sculpted gleaming imperial-gold Pharaoh faceplate (forehead, cheekbones, jawline & nose bridge)
    sc.add_beveled_box(tp(0.0, head_y + 2.4, head_z + 2.5), (7.0, 2.3, 3.6), 0.60, M2, part_base + 1, rot_mat=R_h)
    sc.add_beveled_box(tp(0.0, head_y - 2.2, head_z + 2.3), (6.2, 3.1, 3.6), 0.80, M2, part_base + 1, rot_mat=R_h, top_scale=1.14)
    sc.add_beveled_box(tp(0.0, head_y + 0.1, head_z + 4.0), (1.70, 4.0, 1.75), 0.42, M2, part_base + 1, rot_mat=R_h)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(tp(sx * 3.0, head_y - 0.7, head_z + 2.6), (2.1, 2.4, 2.7), 0.48, M2, part_base + 1, rot_mat=R_h)
        # Fierce glowing Egyptian Turquoise-Cyan Almond Eyes recessed in dark basalt sockets!
        sc.sculpt_ellipsoid(
            tp(sx * 2.05, head_y + 0.75, head_z + 3.85), (1.72, 0.96, 0.96),
            M6, part_base + 2, local_rot=R_h @ rot_z(-sx * 12.0) @ rot_y(sx * 14.0),
        )
        sc.sculpt_capsule(
            tp(sx * 0.72, head_y + 1.85, head_z + 4.35),
            tp(sx * 3.55, head_y + 1.55, head_z + 3.70),
            0.46, 0.36, M2, part_base + 1,
        )

    # Classic Striped Gold-and-Lapis Royal Pharaoh Chin-Beard!
    beard_pts = [
        tp(0.0, head_y - 3.4, head_z + 3.5),
        tp(0.0, head_y - 6.0, head_z + 4.2),
        tp(0.0, head_y - 8.1, head_z + 5.1),
    ]
    sc.add_spline_tube(beard_pts, [1.55, 1.25, 1.05], [1.20, 1.02, 0.90], mat_id=M2, part_id=part_base + 3, n_rings=8, n_sides=8)
    for by_off, bz_off in ((-4.6, 3.85), (-6.5, 4.45)):
        sc.add_ring_torus(
            tp(0.0, head_y + by_off, head_z + bz_off), 1.32, 0.42,
            M3, part_base + 3, rot_mat=R_h @ rot_x(82.0), n_seg=12, n_sides=6,
        )

    # 2. WIDE SWEEPING STRIPED LAPIS-AND-GOLD NEMES HEADDRESS FINS & DRAPED CHEST LAPPETS!
    sc.add_ring_torus(
        tp(0.0, head_y + 3.1, head_z + 0.2), 4.5, 0.90,
        M2, part_base + 4, rot_mat=R_h @ rot_x(90.0), n_seg=18, n_sides=6,
    )
    sc.sculpt_ellipsoid(
        tp(0.0, head_y + 2.5, head_z - 0.8), (5.5, 4.3, 5.4),
        M3, part_base + 5, local_rot=R_h, relief=RELIEF_NEMES_STRIPES,
    )
    # Tapered Rear Striped Royal Nemes Queue (makes Back & Side views unmistakably Pharaoh!)
    queue_pts = [
        tp(0.0, head_y + 1.4, head_z - 4.7),
        tp(0.0, head_y - 3.8, head_z - 6.7),
        tp(0.0, head_y - 9.8, head_z - 6.1),
    ]
    sc.add_spline_tube(queue_pts, [2.65, 2.05, 1.15], [1.85, 1.55, 0.95], mat_id=M3, part_id=part_base + 5, n_rings=10, n_sides=8)
    for qy, qz, qr in ((-1.4, -5.8, 2.3), (-5.2, -6.7, 1.9), (-8.4, -6.3, 1.45)):
        sc.add_ring_torus(tp(0.0, head_y + qy, head_z + qz), qr, 0.48, M2, part_base + 6, rot_mat=R_h @ rot_x(82.0), n_seg=12, n_sides=6)

    # Iconic Wide-Swept Trapezoidal Lapis Lazuli Nemes Wings with Crisp Alternating 3D Solar-Gold Stripes!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 8.4, head_y + 0.9, head_z - 0.4), (8.2, 8.6, 3.8), 1.15,
            M3, part_base + 7, rot_mat=R_h @ rot_z(-sx * 20.0) @ rot_y(-sx * 14.0),
            relief=RELIEF_NEMES_STRIPES, top_scale=0.62,
        )
        # Sweeping golden outer Nemes wing rim framing the royal lapis fins!
        sc.add_spline_tube(
            [
                tp(sx * 4.2, head_y + 4.3, head_z + 0.9),
                tp(sx * 11.6, head_y + 3.0, head_z - 0.6),
                tp(sx * 12.4, head_y - 2.0, head_z - 0.8),
                tp(sx * 7.2, head_y - 4.8, head_z + 1.4),
            ],
            [0.92, 1.08, 1.00, 0.86], None, mat_id=M2, part_id=part_base + 8, n_rings=10, n_sides=6,
        )
        # 3 Widely Spaced Crisp 3D Solar-Gold Stripes leaving bold Royal Lapis Blue bands gleaming between them!
        for ry, rx_in, rx_out, rz_off in [
            (2.8, 4.4, 10.6, 0.8),
            (0.2, 4.6, 11.8, 1.0),
            (-2.4, 4.4, 10.8, 1.1),
        ]:
            sc.sculpt_capsule(
                tp(sx * rx_in, head_y + ry, head_z + rz_off + 0.6),
                tp(sx * rx_out, head_y + ry - 0.5, head_z + 0.1),
                0.56, 0.46, M2, part_base + 8,
            )
            sc.sculpt_capsule(
                tp(sx * rx_in, head_y + ry, head_z - 2.2),
                tp(sx * rx_out, head_y + ry - 0.5, head_z - 2.0),
                0.54, 0.44, M2, part_base + 8,
            )

        # Draped Front Striped Lapis-and-Gold Nemes Chest Lappets framing neck & collar!
        lap_pts = [
            tp(sx * 5.2, head_y - 2.0, head_z + 2.7),
            tp(sx * 5.8, head_y - 6.2, head_z + 4.4),
            tp(sx * 5.2, head_y - 9.6, head_z + 5.2),
        ]
        sc.add_spline_tube(lap_pts, [2.15, 2.05, 1.65], [1.15, 1.05, 0.85], mat_id=M3, part_id=part_base + 9, n_rings=8, n_sides=8)
        for ly_l, lz_l in ((-4.3, 3.8), (-7.0, 4.7), (-9.2, 5.2)):
            sc.sculpt_capsule(
                tp(sx * 3.8, head_y + ly_l, head_z + lz_l + 0.65),
                tp(sx * 7.2, head_y + ly_l, head_z + lz_l + 0.25),
                0.50, 0.46, M2, part_base + 9,
            )

    # 3. REARING GOLDEN COBRA URAEUS & BLAZING SOLAR DISK CROWN!
    sun_pulse = 1.15 if col in (8, 9) else (1.08 if col == 10 else 1.0 + 0.05 * math.sin(ang))
    disk_y = head_y + 9.2
    disk_z = head_z - 0.2
    for sx in (-1.0, 1.0):
        horn_pts = [
            tp(sx * 2.2, head_y + 4.0, head_z + 0.4),
            tp(sx * 6.8, head_y + 6.4, head_z + 0.2),
            tp(sx * 8.1, head_y + 11.0, head_z - 0.2),
            tp(sx * 5.4, head_y + 14.0, head_z - 0.4),
        ]
        sc.add_spline_tube(horn_pts, [1.26, 1.14, 0.88, 0.44], None, mat_id=M2, part_id=part_base + 10, n_rings=10, n_sides=8)

    # Blazing Radiant Solar Disk Crown (molten amber-gold HDR core + sculpted golden corona bezel + sunburst rays!)
    sc.add_ring_torus(
        tp(0.0, disk_y, disk_z), 4.8, 1.02,
        M2, part_base + 11, rot_mat=R_h, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR,
    )
    sc.sculpt_ellipsoid(
        tp(0.0, disk_y, disk_z), (4.10 * sun_pulse, 4.10 * sun_pulse, 1.85),
        M5, part_base + 12, local_rot=R_h,
    )
    for ri in range(8):
        ra = ri * (math.tau / 8.0) + math.pi * 0.125
        ca, sa = math.cos(ra), math.sin(ra)
        ray_len = (2.4 if ri % 2 == 0 else 1.75) * (1.10 if col in (8, 9) else 1.0)
        sc.add_crystal_prism(
            tp(ca * 4.9, disk_y + sa * 4.9, disk_z),
            tv((ca, sa, 0.0)),
            ray_len, 0.74, M5 if ri % 2 == 0 else M2, part_base + 12, n_sides=4,
        )

    # Prominent Rearing Golden Cobra Uraeus coiled proudly on Pharaoh brow in front of lower Solar Disk!
    ura_pts = [
        tp(0.0, head_y + 3.2, head_z + 4.3),
        tp(0.0, head_y + 5.5, head_z + 6.7),
        tp(0.0, head_y + 8.4, head_z + 5.8),
        tp(0.0, head_y + 9.2, head_z + 7.5),
    ]
    sc.add_spline_tube(ura_pts, [1.32, 1.60, 1.42, 0.74], [1.02, 1.15, 1.12, 0.60], mat_id=M2, part_id=part_base + 13, n_rings=10, n_sides=8)
    sc.sculpt_ellipsoid(tp(0.0, head_y + 7.1, head_z + 6.0), (3.05, 2.40, 1.12), M2, part_base + 13, local_rot=R_h)
    sc.sculpt_ellipsoid(tp(0.0, head_y + 7.1, head_z + 6.60), (1.92, 1.65, 0.78), M3, part_base + 13, local_rot=R_h)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(tp(sx * 0.80, head_y + 9.1, head_z + 7.65), (0.64, 0.64, 0.64), M6, part_base + 14)


def build_s20_amunra(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (0.85 if mode == "idle" else 0.70)
    if is_act:
        bob = {8: -1.2, 9: -0.4, 10: -1.0, 11: -1.6}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 8.5
        yaw_deg = math.sin(ang) * 4.5
    elif is_act:
        if col == 8:
            pitch_deg = -4.0   # Majestic solar charge tilt: all 4 obelisk pylons fan wide & focus prism arcs!
            yaw_deg = 0.0
        elif col == 9:
            pitch_deg = -2.0   # Imperial X-Starburst pylon flare revealing blazing winged scarab heart supernova!
            yaw_deg = 0.0
        elif col == 10:
            pitch_deg = 9.5    # Forward twin-obelisk prism slam sweeping molten solar-turquoise crescent below head!
            yaw_deg = 6.0
        else:
            pitch_deg = -4.5   # Recoil stance bracing lower pylons while upper pylons vent skyward prism jets!
            yaw_deg = -4.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    core_y = 16.0 + bob * 0.60

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(core_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # ==========================================================================
    # 1. LEVITATING INVERTED-PYRAMID OBELISK BASE & TURQUOISE HOVER RING
    # ==========================================================================
    sc.add_beveled_box(tp(0.0, -5.6, 0.0), (13.4, 3.6, 10.6), 0.90, M4, 10, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR, top_scale=1.08)
    sc.add_beveled_box(tp(0.0, -5.6, 5.4), (5.2, 3.2, 1.8), 0.45, M2, 10, rot_mat=R_t)
    sc.add_faceted_gem(tp(0.0, -5.6, 6.4), (1.50, 1.50, 0.88), M6, 11, rot_mat=R_t, n_sides=6)
    # Inverted floating sandstone-gold obelisk keel tapering down toward hovering solar levitation ring!
    sc.add_crystal_prism(
        tp(0.0, -6.8, 0.0), tv((0.0, -1.0, 0.0)),
        6.8, 6.1, M1, 12, n_sides=4, tip_frac=0.88, taper=0.86,
    )
    for sz in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(0.0, -9.2, sz * 4.3), (4.8, 5.2, 1.5), 0.42,
            M3, 13, rot_mat=R_t @ rot_x(-sz * 10.0), top_scale=0.82,
        )
        sc.sculpt_capsule(tp(0.0, -7.0, sz * 5.1), tp(0.0, -11.2, sz * 4.7), 0.65, 0.52, M2, 13)

    # Rotating Glowing Turquoise-Gold Egyptian Levitation Ring orbiting beneath the floating obelisk keel!
    ring_y = -11.8 + math.sin(ang * 2.0) * 0.40
    ring_spin = col * 22.5
    sc.add_ring_torus(
        tp(0.0, ring_y, 0.0), 8.2, 0.88,
        M6, 14, rot_mat=R_t @ rot_x(90.0), n_seg=22, n_sides=6,
    )
    sc.add_ring_torus(
        tp(0.0, ring_y - 0.75, 0.0), 5.6, 0.74,
        M5, 14, rot_mat=R_t @ rot_x(90.0), n_seg=18, n_sides=6,
    )
    for ki in range(4):
        ka = math.radians(ring_spin + ki * 90.0)
        sc.add_faceted_gem(
            tp(math.cos(ka) * 8.4, ring_y, math.sin(ka) * 8.4),
            (1.15, 1.50, 1.15), M2, 15, rot_mat=R_t, n_sides=4,
        )

    # ==========================================================================
    # 2. CARVED HIEROGLYPH MONOLITH CHEST, USEKH COLLAR & WINGED SCARAB HEART
    # ==========================================================================
    sc.add_beveled_box(
        tp(0.0, 1.6, 0.0), (14.4, 12.8, 11.4), 1.40,
        M1, 20, rot_mat=R_t, relief=RELIEF_VORONOI_BASALT, top_scale=1.18,
    )
    # Four Monumental Gilded Corner Temple Pillar Ribs framing the sandstone monolith chest
    for sx in (-1.0, 1.0):
        for sz in (-1.0, 1.0):
            sc.sculpt_capsule(
                tp(sx * 6.8, -4.2, sz * 5.2),
                tp(sx * 8.2, 7.2, sz * 6.0),
                1.28, 1.42, M2, 21, relief=RELIEF_FLUTED_ARMOR,
            )

    # Bold Carved Glowing Turquoise & Solar-Amber Hieroglyph Monolith Cartouche Strips (Front + Flanks!)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 8.2, 1.6, 0.0), (1.4, 10.0, 5.4), 0.35,
            M7, 22, rot_mat=R_t,
        )
        for hy_off, hmat in ((4.5, M6), (1.8, M5), (-0.8, M6), (-3.2, M6)):
            sc.sculpt_capsule(
                tp(sx * 8.95, hy_off, -1.8),
                tp(sx * 8.95, hy_off, 1.8),
                0.62, 0.62, hmat, 22,
            )
        sc.sculpt_capsule(tp(sx * 8.95, 5.0, 0.0), tp(sx * 8.95, -3.6, 0.0), 0.54, 0.54, M6, 22)
        # Front vertical carved glowing hieroglyph columns flanking the Winged Scarab Heart!
        sc.sculpt_capsule(tp(sx * 5.8, -2.8, 6.2), tp(sx * 6.6, 5.2, 6.6), 0.66, 0.66, M6, 22)
        sc.sculpt_ellipsoid(tp(sx * 6.2, 1.2, 6.8), (0.95, 1.35, 0.72), M5, 22, local_rot=R_t)

    # Grand Back Monolith Solar-Ankh Stele Relief (-Z face)
    sc.add_beveled_box(tp(0.0, 1.6, -6.2), (10.4, 10.8, 1.6), 0.48, M4, 23, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(tp(0.0, 4.4, -7.2), 2.55, 0.74, M2, 24, rot_mat=R_t, n_seg=16, n_sides=6)
    sc.add_faceted_gem(tp(0.0, 4.4, -7.45), (1.60, 1.80, 0.88), M6, 24, rot_mat=R_t, n_sides=6)
    sc.sculpt_capsule(tp(0.0, 1.6, -7.2), tp(0.0, -3.4, -7.0), 0.90, 0.74, M2, 24)
    sc.sculpt_capsule(tp(-3.4, 1.2, -7.2), tp(3.4, 1.2, -7.2), 0.80, 0.80, M2, 24)
    sc.sculpt_capsule(tp(0.0, 1.0, -7.60), tp(0.0, -2.8, -7.40), 0.46, 0.40, M5, 24)

    # Grand Layered Egyptian Usekh Collar & Tiered Sculpted Shoulder Pauldrons (set compact so Nemes fins dominate above!)
    sc.add_ring_torus(tp(0.0, 7.6, 0.2), 8.6, 1.40, M2, 25, rot_mat=R_t @ rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(tp(0.0, 6.7, 0.4), 9.2, 1.08, M3, 25, rot_mat=R_t @ rot_x(90.0), n_seg=22, n_sides=6)
    sc.add_ring_torus(tp(0.0, 5.8, 0.6), 9.6, 0.88, M8, 25, rot_mat=R_t @ rot_x(90.0), n_seg=22, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 9.8, 6.4, 0.0), (5.0, 3.8, 7.8), 0.88,
            M2, 26, rot_mat=R_t @ rot_z(sx * 14.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.82,
        )
        sc.add_beveled_box(
            tp(sx * 10.2, 4.8, 0.0), (4.2, 2.8, 6.8), 0.68,
            M4, 26, rot_mat=R_t @ rot_z(sx * 10.0), top_scale=0.88,
        )
        sc.sculpt_ellipsoid(tp(sx * 10.8, 6.2, 3.0), (0.98, 0.98, 0.98), M6, 26, local_rot=R_t)

    # WINGED GOLDEN SCARAB REACTOR HEART DEAD-CENTER ON MONOLITH CHEST (+Z)!
    heart_boost = 1.38 if col == 9 else (1.18 if col in (8, 10) else 1.0 + 0.07 * math.sin(ang))
    sc.add_beveled_box(tp(0.0, 1.4, 5.8), (8.6, 7.4, 2.4), 0.65, M7, 27, rot_mat=R_t)
    sc.add_ring_torus(tp(0.0, 1.4, 6.6), 4.2, 0.88, M2, 27, rot_mat=R_t, n_seg=18, n_sides=6)
    sc.add_faceted_gem(
        tp(0.0, 1.4, 7.40), (2.65 * heart_boost, 3.10 * heart_boost, 1.70),
        M5, 28, rot_mat=R_t, n_sides=8,
    )
    sc.sculpt_ellipsoid(tp(0.0, 3.7, 7.60), (1.80, 1.15, 1.12), M2, 29, local_rot=R_t)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(tp(sx * 0.9, 4.2, 7.85), tp(sx * 1.9, 5.3, 7.75), 0.54, 0.36, M2, 29)
        sc.sculpt_ellipsoid(
            tp(sx * 1.48, 0.2, 7.65), (1.38, 2.05, 0.85),
            M8, 29, local_rot=R_t @ rot_z(-sx * 14.0),
        )
        w_flare = 1.15 if col == 9 else 1.0
        for row_i, (wy, wlen, wmat) in enumerate([(3.0, 7.2, M2), (1.5, 6.4, M3), (0.1, 5.4, M6)]):
            sc.sculpt_capsule(
                tp(sx * 2.2, wy, 7.15),
                tp(sx * (2.2 + wlen * w_flare), wy + 1.40 - row_i * 0.55, 6.15),
                0.78 - row_i * 0.12, 0.44, wmat, 30,
            )

    # ==========================================================================
    # 3. REGAL PHARAOH MASK HEAD, WIDE STRIPED NEMES FINS, URAEUS & SOLAR DISK
    # ==========================================================================
    _add_pharaoh_crown_and_nemes(sc, tp, tv, R_t, col, ang, part_base=34)

    # ==========================================================================
    # 4. FOUR CHUNKY FLOATING ARTICULATED SANDSTONE-GOLD OBELISK PYLONS / ARMS!
    # ==========================================================================
    sw = math.sin(ang) * (1.7 if is_move else 0.90)
    sw2 = math.cos(ang) * (1.4 if is_move else 0.70)

    for sx in (-1.0, 1.0):
        # --- UPPER FLOATING OBELISK-ARM PYLONS ---
        up_pid = 54 if sx < 0 else 64
        if col == 8:
            # ATK:8 — SOLAR PRISM CHARGE: Upper pylons fan HIGH & WIDE outward, angling golden capstones inward-up!
            u_pos = tp(sx * 17.8, 12.2, 2.2)
            u_rot = R_t @ rot_z(sx * 34.0) @ rot_x(16.0) @ rot_y(-sx * 16.0)
            u_charge = 0.88
        elif col == 9:
            # ATK:9 — IMPERIAL X-STARBURST: Upper pylons snap wide at 50° diagonal ray clearing crown!
            u_pos = tp(sx * 18.2, 13.0, 1.4)
            u_rot = R_t @ rot_z(-sx * 50.0) @ rot_x(12.0)
            u_charge = 1.0
        elif col == 10:
            # ATK:10 — FORWARD TWIN OBELISK PRISM SLAM: Upper pylons thrust boldly FORWARD-DOWN like solar prism cannons!
            u_pos = tp(sx * 14.8, 2.0, 10.6)
            u_rot = R_t @ rot_x(78.0) @ rot_z(-sx * 20.0)
            u_charge = 1.0
        elif col == 11:
            # ATK:11 — ROYAL RECOIL SKYWARD VENT: Upper pylons tilt sharply UP-OUTWARD venting prism jets!
            u_pos = tp(sx * 16.4, 13.2, -1.6)
            u_rot = R_t @ rot_z(-sx * 38.0) @ rot_x(-14.0)
            u_charge = 0.78
        elif is_move:
            u_pos = tp(sx * 17.0, 9.2 + sw * 0.55 * sx, -2.6 + sw2 * 0.4)
            u_rot = R_t @ rot_z(-sx * 24.0) @ rot_x(-22.0)
            u_charge = 0.28
        else:
            # Idle 0..3 — Monumental hovering obelisk sentinel arms flanking the monolith!
            u_pos = tp(sx * 17.0, 9.0 + sw * 0.80 * sx, 1.8)
            u_rot = R_t @ rot_z(-sx * 16.0) @ rot_x(8.0)
            u_charge = 0.18

        u_tip, u_base = _add_floating_obelisk_pylon(
            sc, u_pos, u_rot, length=13.4, width=4.05,
            part_base=up_pid, charge_glow=u_charge, is_upper=True,
        )
        sc.sculpt_capsule(tp(sx * 11.2, 6.2, 0.8), u_base, 0.50, 0.36, M6, up_pid + 8)

        # --- LOWER FLOATING SENTINEL OBELISK PYLONS ---
        lo_pid = 74 if sx < 0 else 84
        if col == 8:
            l_pos = tp(sx * 15.0, -4.4, 5.2)
            l_rot = R_t @ rot_z(sx * 24.0) @ rot_x(28.0)
            l_charge = 0.78
        elif col == 9:
            l_pos = tp(sx * 18.2, -5.4, 2.2)
            l_rot = R_t @ rot_z(-sx * 124.0) @ rot_x(10.0)
            l_charge = 0.95
        elif col == 10:
            l_pos = tp(sx * 17.6, -5.8, 4.6)
            l_rot = R_t @ rot_x(64.0) @ rot_z(-sx * 34.0)
            l_charge = 0.88
        elif col == 11:
            l_pos = tp(sx * 11.6, -4.8, 8.6)
            l_rot = R_t @ rot_z(sx * 30.0) @ rot_x(26.0)
            l_charge = 0.44
        elif is_move:
            l_pos = tp(sx * 15.6, -4.0 - sw * 0.50 * sx, -4.0)
            l_rot = R_t @ rot_z(-sx * 148.0) @ rot_x(-18.0)
            l_charge = 0.22
        else:
            l_pos = tp(sx * 15.8, -4.2 - sw2 * 0.70 * sx, -2.2)
            l_rot = R_t @ rot_z(-sx * 158.0) @ rot_x(-8.0)
            l_charge = 0.14

        l_tip, _ = _add_floating_obelisk_pylon(
            sc, l_pos, l_rot, length=10.8, width=3.45,
            part_base=lo_pid, charge_glow=l_charge, is_upper=False,
        )

        # --- ATK-SPECIFIC SOLAR PRISM EFFECTS (100% UNOBSTRUCTED HEAD & SOLAR DISK CROWN!) ---
        if col == 8:
            sc.sculpt_capsule(u_tip, tp(sx * 4.2, 3.8, 7.6), 0.76, 0.44, M5, 94)
            sc.sculpt_capsule(l_tip, tp(sx * 4.0, -0.8, 7.4), 0.64, 0.40, M6, 94)
            sc.add_crystal_prism(u_tip, tv((-sx * 0.45, 0.86, 0.22)), 3.2, 0.78, M5, 95, n_sides=4)
        elif col == 11:
            j_dir = tv((sx * 0.62, 0.74, -0.18))
            sc.add_crystal_prism(u_tip, j_dir, 5.8, 1.42, M5, 96, n_sides=5, tip_frac=0.65)
            sc.add_crystal_prism(u_tip, tv((sx * 0.74, 0.62, 0.20)), 4.4, 0.96, M6, 96, n_sides=4)

    # ==========================================================================
    # 5. SIGNATURE FRONT ATK:9 SCARAB SUPERNOVA & ATK:10 SOLAR PRISM CRESCENT!
    # ==========================================================================
    if col == 8:
        sc.add_ring_torus(tp(0.0, 1.4, 8.8), 5.6, 0.70, M6, 98, rot_mat=R_t, n_seg=22, n_sides=6)
        sc.add_ring_torus(tp(0.0, 1.4, 9.4), 3.6, 0.58, M5, 98, rot_mat=R_t, n_seg=18, n_sides=6)
    elif col == 9:
        sc.add_ring_torus(tp(0.0, 1.4, 9.2), 6.2, 0.86, M5, 99, rot_mat=R_t, n_seg=8, n_sides=6)
        sc.add_ring_torus(tp(0.0, 1.4, 10.0), 9.4, 0.68, M6, 99, rot_mat=R_t @ rot_z(22.5), n_seg=8, n_sides=6)
        for sx in (-1.0, 1.0):
            sc.add_crystal_prism(tp(sx * 4.4, 1.4, 9.0), tv((sx * 0.88, 0.22, 0.42)), 5.4, 0.80, M5, 100, n_sides=4)
            sc.add_crystal_prism(tp(sx * 4.4, 1.4, 9.0), tv((sx * 0.82, -0.34, 0.46)), 4.4, 0.68, M6, 100, n_sides=4)
    elif col == 10:
        wave_c = tp(0.0, -3.4, 4.0)
        R_wave = R_t @ rot_x(80.0) @ rot_y(-8.0)
        sc.add_ring_torus(
            wave_c, 18.6, 2.25, M5, 101,
            rot_mat=R_wave, arc_rad=math.pi * 0.86, start_rad=math.pi * 0.07, n_seg=26, n_sides=8,
        )
        sc.add_ring_torus(
            tp(0.0, -4.2, 2.6), 15.4, 1.58, M6, 102,
            rot_mat=R_wave, arc_rad=math.pi * 0.80, start_rad=math.pi * 0.10, n_seg=22, n_sides=6,
        )
        for sx in (-1.0, 1.0):
            wp0 = tp(sx * 14.6, -2.8, 13.0)
            wp1 = tp(sx * 19.6, -0.4, 8.4)
            wp2 = tp(sx * 18.4, -5.6, 7.0)
            sc.sculpt_capsule(wp0, wp1, 1.48, 0.40, M5, 103)
            sc.sculpt_capsule(wp0, wp2, 1.12, 0.34, M6, 103)


# ==============================================================================
# BESPOKE PROJECTILE: vfx_boss_s20_solar_ankh_lance (6x8 of 48x48, 0 clips!)
# Crisp broadside golden Solar Ankh-Spear oriented diagonally so Ankh loop,
# glowing Sun-Disc Crossbar, twin blazing wing trails & razor lance blade ALL
# read unmistakably at 48x48!
# ==============================================================================
def build_proj_s20_solar_ankh_lance(sc: ItemSculptBuilder, col: int) -> None:
    """True broadside diagonal golden Solar Ankh-Spear with glowing sun-disc crossbar & twin blazing wing trails."""
    pulse = math.sin((col / 6.0) * math.tau)
    wing_wave = math.cos((col / 6.0) * math.tau)
    spin = col * 60.0
    # True broadside diagonal orientation (+X local = spear tip pointing UP-RIGHT at +36 deg, +Y local = broadside crossbar wings!)
    R_pose = rot_z(36.0) @ rot_y(16.0) @ rot_x(-12.0)

    def pp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = R_pose @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def pv(v: tuple[float, float, float]) -> tuple[float, float, float]:
        d = R_pose @ np.asarray(v, dtype=np.float32)
        return (float(d[0]), float(d[1]), float(d[2]))

    # 1. Rear Golden Egyptian Ankh Loop (-X tail) + Glowing Turquoise Core Gem inside the open oval!
    sc.add_ring_torus(pp(-12.4, 0.0, 0.0), 4.0, 1.22, M2, 1, rot_mat=R_pose, n_seg=18, n_sides=6)
    sc.add_faceted_gem(pp(-12.4, 0.0, 0.0), (2.25, 2.25, 1.45), M6, 2, rot_mat=R_pose, n_sides=6)

    # 2. Fluted Imperial-Gold & Lapis Spear Shaft bridging Ankh Loop -> Sun-Disc Crossbar -> Lance Tip
    sc.sculpt_capsule(pp(-8.6, 0.0, 0.0), pp(3.0, 0.0, 0.0), 1.68, 1.92, M2, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(pp(-5.6, 0.0, 0.0), 2.45, 0.72, M3, 3, rot_mat=R_pose @ rot_y(90.0), n_seg=14, n_sides=6)

    # 3. Glowing Solar Sun-Disc Crossbar dead-center behind spearhead (+2.0 along shaft)!
    sc.add_ring_torus(pp(2.0, 0.0, 0.0), 3.95, 0.96, M2, 4, rot_mat=R_pose, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid(
        pp(2.0, 0.0, 0.0), (3.15 + pulse * 0.25, 3.15 + pulse * 0.25, 2.35),
        M5, 5, local_rot=R_pose,
    )
    # Wide Sweeping Golden & Lapis Crossbar Wing-Arms fanning cleanly in local +/-Y!
    sc.add_beveled_box(pp(2.0, 0.0, 0.0), (2.5, 15.6, 2.2), 0.50, M2, 6, rot_mat=R_pose)
    for sy in (-1.0, 1.0):
        sc.sculpt_ellipsoid(pp(2.0, sy * 7.6, 0.0), (1.65, 1.65, 1.50), M3, 6, local_rot=R_pose)

    # 4. Long Razor-Faceted Blazing Solar-Amber & Gold Spearhead (+X forward)!
    sc.add_crystal_prism(pp(3.4, 0.0, 0.0), pv((1.0, 0.0, 0.0)), 14.2, 2.85, M5, 7, n_sides=4, tip_frac=0.68)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism(pp(3.6, sy * 1.45, 0.0), pv((0.99, sy * 0.14, 0.0)), 9.6, 1.15, M2, 8, n_sides=4)

    # 5. Twin Blazing Wing Trails sweeping dramatically back from Crossbar Tips along -X!
    for sy in (-1.0, 1.0):
        flap = wing_wave * 1.10 * sy
        w_pts_amber = [
            pp(1.4, sy * 7.2, 0.0),
            pp(-2.8, sy * 10.6 + flap * 0.4, 0.0),
            pp(-8.4, sy * 9.4 + flap * 0.8, 0.0),
            pp(-13.8, sy * 6.4 + flap, 0.0),
        ]
        sc.add_spline_tube(w_pts_amber, [1.65, 1.52, 1.10, 0.46], [1.05, 0.96, 0.74, 0.36], mat_id=M5, part_id=9, n_rings=10, n_sides=6)
        w_pts_turq = [
            pp(0.2, sy * 5.2, 0.0),
            pp(-4.4, sy * 7.6 - flap * 0.3, 0.0),
            pp(-10.2, sy * 5.6 - flap * 0.6, 0.0),
        ]
        sc.add_spline_tube(w_pts_turq, [1.18, 1.02, 0.46], None, mat_id=M6, part_id=10, n_rings=8, n_sides=6)

    # Orbiting Turquoise & Solar Sparkles circling shaft aft of Sun-Disc
    for k in range(3):
        ka = math.radians(spin + k * 120.0)
        sc.sculpt_ellipsoid(
            pp(-2.4 - k * 2.2, math.cos(ka) * 4.4, math.sin(ka) * 4.4),
            (1.15, 1.15, 1.15), M6 if k == 0 else M5, 11,
        )


def _measure_sheet_metrics(sheet: Image.Image, cols: int, rows: int, fw: int) -> tuple[int, float, float, dict[int, tuple[float, float]]]:
    """Return (clipped_cells, avg_band0_h_fill_pct, avg_band0_max_fill_pct, front_col_fills)."""
    arr = np.asarray(sheet)[..., 3] > 0
    clips = 0
    h_fills = []
    max_fills = []
    front_cols: dict[int, tuple[float, float]] = {}
    for r in range(rows):
        for c in range(cols):
            cell = arr[r * fw : (r + 1) * fw, c * fw : (c + 1) * fw]
            if np.any(cell[0, :]) or np.any(cell[-1, :]) or np.any(cell[:, 0]) or np.any(cell[:, -1]):
                clips += 1
            if r < 8:
                ys, xs = np.nonzero(cell)
                if len(ys) > 0:
                    hf = (float(ys.max() - ys.min() + 1) / float(fw)) * 100.0
                    wf = (float(xs.max() - xs.min() + 1) / float(fw)) * 100.0
                    h_fills.append(hf)
                    max_fills.append(max(hf, wf))
                    if r == 0 and c in (0, 8, 9, 10, 11):
                        front_cols[c] = (round(wf, 1), round(hf, 1))
    return clips, float(np.mean(h_fills)), float(np.mean(max_fills)), front_cols


def run_batch_07() -> None:
    t0 = time.perf_counter()
    print("[Batch 07] Baking S20 Solar Obelisk Amun-Ra (12x24 of 112x112)...")
    s20_base_scale = 2.02
    s20_spec = {M2, M4, M7}
    s20_alb, s20_nrm, s20_emi = bake_single_boss_trio(
        "boss_s20_solar_obelisk_amunra",
        build_s20_amunra,
        S20_PALETTES,
        S20_EMISSIVES,
        spec_mats=s20_spec,
        frame_px=112,
        base_scale=s20_base_scale,
    )
    c20, h20, m20, fc20 = _measure_sheet_metrics(s20_alb, 12, 24, 112)
    eff20, pop20 = _verify_zero_scale_pop(
        "boss_s20_solar_obelisk_amunra",
        build_s20_amunra,
        S20_PALETTES,
        S20_EMISSIVES,
        s20_spec,
        112,
        s20_base_scale,
    )
    print(
        f"  -> S20 baked in {time.perf_counter() - t0:.2f}s "
        f"(clips={c20}, scale_pop_cells={pop20}, eff_scale={eff20:.3f}, "
        f"band0 H-fill={h20:.1f}%, max-span fill={m20:.1f}%, front W/H={fc20})"
    )
    assert c20 == 0, f"S20 clipped {c20} cells!"
    assert pop20 == 0, f"S20 had {pop20} scale-pop cells!"

    print("[Batch 07] Baking bespoke projectile (6x8 of 48x48) & bespoke sigil (128x128)...")
    p_s20 = bake_boss_projectile_trio(
        "vfx_boss_s20_solar_ankh_lance",
        build_proj_s20_solar_ankh_lance,
        S20_PALETTES,
        S20_EMISSIVES,
        spec_mats={M2, M4, M7},
    )
    cp20, _, _, _ = _measure_sheet_metrics(Image.open(p_s20).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectile verified: S20 clips={cp20}")
    assert cp20 == 0, f"Projectile border clip! S20={cp20}"

    sig_s20 = bake_boss_sigil_png(
        "sigil_s20.png",
        primary_rgb=(252, 186, 44),
        secondary_rgb=(28, 228, 206),
        n_points=12,
        gear_notches=12,
        sigil_style="solar_obelisk_sigil",
    )
    csig, _, _, _ = _measure_sheet_metrics(Image.open(sig_s20).convert("RGBA"), 1, 1, 128)
    print(f"  -> Sigil verified: sigil_s20.png clips={csig}")
    assert csig == 0, f"Sigil clipped! csig={csig}"

    board_p = render_boss_batch_turnaround_board(
        7,
        [
            (
                "boss_s20_solar_obelisk_amunra",
                "S20 Cự Tháp Thái Dương Amun-Ra",
                112,
                s20_alb,
                s20_nrm,
                s20_emi,
                p_s20,
                sig_s20,
            ),
        ],
    )
    print(f"[Batch 07] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_07()
