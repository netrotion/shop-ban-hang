"""Batch 10 Expansion Boss Baker (E13 Celestial Maestro Orpheus).

Bakes:
  - assets/creatures/boss_e13_celestial_maestro_orpheus_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_e13_astral_clef_bolt_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_e13.png (128x128, astral_lyre_sigil)
  - exports/turnaround_boss_batch_10.png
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
    RELIEF_BROCADE,
    RELIEF_FLUTED_ARMOR,
    RELIEF_NONE,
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
from lib_boss_sculptor import eval_catmull_rom

M7 = 7  # HDR Emissive #3 (Selective star-gold sparks ONLY on brow star-gem, baton star tip & crescendo beam cores!)
M8 = 8  # Deep midnight-obsidian recesses (masquerade eye cutouts, metronome vault, dark-indigo sculpted maestro hair base)


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    act_map = {8: 0.55, 9: 0.96, 10: 1.0, 11: 0.46}
    rec_map = {8: -0.58, 9: -0.90, 10: 1.0, 11: 0.40}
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
    """Verify exact locked eff_scale used by bake_single_boss_trio and count any per-cell shrinks (must be 0!)."""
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
# BOSS E13: CELESTIAL MAESTRO ORPHEUS ("Nhạc Trưởng Thiên Cầu Orpheus")
# Majestic floating Cosmic Virtuoso / Celestial Conductor in an opulent
# indigo-violet & gold-trimmed starlight tailcoat levitating above a swirling
# golden musical-staff ribbon ring, crowned with a glowing Golden Star-Laurel
# Wreath & porcelain-gold half-constellation masquerade mask with luminous
# prism-cyan eyes, twin sweeping Golden Astral-Harp Wing Frames strung with
# luminous cyan-magenta starlight harp strings, a glowing Prismatic
# Metronome-Heart crystal on his gilded waistcoat, wielding a star-tipped
# Golden Conductor's Baton in his right hand and a floating Miniature Celestial
# Lyre / Acoustic Orb on his left!
# ==============================================================================
E13_PALETTES = {
    M1: "rogue_indigo",   # Opulent starlight midnight-indigo tailcoat outer brocade, sleeves, cuffs & outer cape (NON-emissive!)
    M2: "gold",           # Brushed celestial gold: Astral-Harp Wing frames, Star-Laurel wreath, baton shaft, lyre, trims (NON-emissive!)
    M3: "aether_violet",  # Opulent royal astral-violet waistcoat, inner coat lining, collar interior & sash drapes (NON-emissive!)
    M4: "paladin_ivory",  # Lustrous porcelain-ivory half-masquerade mask, aristocratic visage, baroque cravat & moonlit hair streaks
    M5: "cyan_core",      # HDR Emissive #1: Saturated prism-cyan (eyes, inner harp strings, metronome core, baton flare, wave arcs)
    M6: "magenta_core",   # HDR Emissive #2: Saturated astral magenta (outer harp strings, acoustic orb, chord halos, crescendo beams)
    M7: "gold_core",      # HDR Emissive #3: Selective star-gold glow ONLY on laurel brow star, baton star tip & crescendo beam cores!
    M8: "obsidian",       # Deep midnight-obsidian recesses (masquerade eye sockets, metronome shrine cavity, dark hair base)
}
E13_EMISSIVES = {
    M5: ((38, 228, 255), (12, 142, 236)),   # Crisp saturated prism-cyan (ZERO white washout!)
    M6: ((238, 72, 255), (156, 24, 212)),   # Crisp saturated astral-magenta (ZERO white washout!)
    M7: ((255, 204, 54), (218, 122, 16)),   # Crisp selective celestial star-gold (ZERO white washout!)
}


def _add_musical_note_orb(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    scale: float,
    head_mat: int,
    part_id: int,
    with_halo: bool = False,
) -> None:
    """Sculpt a charming glowing 3D musical eighth-note orb (note head + golden stem & curved flag)."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def np_pt(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R @ (np.array([x, y, z], dtype=np.float32) * scale)
        return (float(p[0]), float(p[1]), float(p[2]))

    # Tilted glowing musical note head
    sc.sculpt_ellipsoid(
        np_pt(0.0, 0.0, 0.0),
        (1.18 * scale, 0.92 * scale, 0.96 * scale),
        head_mat, part_id, local_rot=R @ rot_z(22.0),
    )
    # Crisp gilded stem + curved eighth-note pennant flag
    sc.sculpt_capsule(np_pt(0.85, 0.25, 0.0), np_pt(0.85, 3.35, 0.0), 0.30 * scale, 0.26 * scale, M2, part_id)
    sc.add_spline_tube(
        [np_pt(0.85, 3.35, 0.0), np_pt(2.15, 2.55, 0.25), np_pt(2.45, 1.35, 0.15)],
        [0.34 * scale, 0.28 * scale, 0.16 * scale], None,
        mat_id=M2, part_id=part_id, n_rings=6, n_sides=5,
    )
    if with_halo:
        halo_mat = M6 if head_mat == M5 else M5
        sc.add_ring_torus(
            np_pt(0.0, 0.0, 0.0), 1.85 * scale, 0.24 * scale,
            halo_mat, part_id, rot_mat=R @ rot_x(58.0), n_seg=14, n_sides=5,
        )


def _add_golden_astral_harp_wing(
    sc: ItemSculptBuilder,
    root: tuple[float, float, float],
    rot_mat: np.ndarray,
    side: float,
    part_base: int,
    spread: float = 1.0,
    lift_y: float = 0.0,
    z_sweep: float = 1.0,
    string_boost: float = 0.0,
    sky_finial: bool = False,
) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    """Sculpt a majestic sweeping Golden Astral-Harp Wing Frame strung with luminous cyan-magenta starlight strings!"""
    r0 = np.asarray(root, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def wp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = r0 + R @ np.array([side * x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def wv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([side * vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    sp = float(spread)
    zs = float(z_sweep)

    # 1. Sculpted Upper Golden Harmonic Arch (Tall sleek angelic-harp crest rising to an ornate scroll finial!)
    arch_ctrl = [
        wp(0.0, 0.0, 0.0),
        wp(3.2 * sp, 6.2 + lift_y * 2.4, -3.0 * zs),
        wp(7.6 * sp, 13.6 + lift_y * 4.6, -5.2 * zs),
        wp(12.2 * sp, 11.4 + lift_y * 4.0, -7.2 * zs),
        wp(14.4 * sp, 6.2 + lift_y * 2.8, -8.8 * zs),
    ]
    sc.add_spline_tube(
        arch_ctrl, [1.44, 1.30, 1.16, 0.94, 0.62], None,
        mat_id=M2, part_id=part_base, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8,
    )
    # Ornate Violet-Indigo Recessed Soundboard Inlay Band along inner harp shoulder arch (adds rich regal contrast!)
    inlay_ctrl = [
        wp(0.7, -0.6, -0.3),
        wp(3.7 * sp, 4.6 + lift_y * 1.9, -3.0 * zs),
        wp(7.8 * sp, 11.4 + lift_y * 3.9, -5.1 * zs),
        wp(11.4 * sp, 9.6 + lift_y * 3.4, -6.8 * zs),
    ]
    sc.add_spline_tube(
        inlay_ctrl, [0.80, 0.70, 0.60, 0.42], None,
        mat_id=M3, part_id=part_base + 1, n_rings=10, n_sides=6,
    )

    # 2. Lower Golden Harp Pillar & Sweeping Outer Wing-Frame Contour!
    p_apex = arch_ctrl[2]
    p_outer_tip = arch_ctrl[-1]
    lower_ctrl = [
        wp(0.2, -1.6, -0.4),
        wp(2.5 * sp, -8.6 + lift_y * 1.0, -3.0 * zs),
        wp(6.6 * sp, -13.8 + lift_y * 1.6, -5.4 * zs),
        wp(11.2 * sp, -7.8 + lift_y * 2.0, -7.4 * zs),
        p_outer_tip,
    ]
    sc.add_spline_tube(
        lower_ctrl, [1.24, 1.06, 0.90, 0.74, 0.56], None,
        mat_id=M2, part_id=part_base + 2, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=7,
    )

    # Secondary Golden Feather-Scroll Flanges projecting gracefully off the outer wing contour (compact angelic-harp silhouette!)
    feather_specs = [
        (arch_ctrl[3], (0.50, 0.80, -0.32), 3.4, 0.68, M2),
        (p_outer_tip, (0.78, 0.42, -0.46), 3.6, 0.72, M2),
        (lower_ctrl[3], (0.80, -0.38, -0.46), 3.3, 0.64, M2),
        (lower_ctrl[2], (0.44, -0.84, -0.32), 3.2, 0.58, M2),
    ]
    for f_pt, f_dir, f_len, f_rad, f_mat in feather_specs:
        sc.add_crystal_prism(f_pt, wv(*f_dir), f_len, f_rad, f_mat, part_base + 3, n_sides=4, tip_frac=0.76)

    # Towering Spiral-Scrolled Golden Harp-Finial & Star-Crown at the Upper Apex!
    fin_dir = wv(0.14 if sky_finial else 0.24, 0.96, -0.18)
    sc.add_ring_torus(p_apex, 1.75, 0.44, M2, part_base + 4, rot_mat=R @ rot_y(side * 12.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism(p_apex, fin_dir, 4.8 if sky_finial else 3.8, 0.82, M2, part_base + 4, n_sides=4, tip_frac=0.78)
    gem_s = 1.32 if (sky_finial or string_boost > 0.6) else 1.0
    sc.add_faceted_gem(p_apex, (1.12 * gem_s, 1.32 * gem_s, 0.96 * gem_s), M5 if side < 0 else M6, part_base + 5, rot_mat=R, n_sides=6)

    # Golden Harp Shoulder Joint Rosette & Acoustic Node Gem
    p_hinge = wp(1.4, 1.4, -1.0)
    sc.add_ring_torus(p_hinge, 1.55, 0.42, M2, part_base + 6, rot_mat=R, n_seg=12, n_sides=5)
    sc.add_faceted_gem(p_hinge, (0.92, 0.92, 0.85), M7 if string_boost > 0.5 else M5, part_base + 6, rot_mat=R, n_sides=6)

    # 3. SEVEN CRISP LUMINOUS CYAN-MAGENTA STARLIGHT HARP STRINGS stretched taut inside the Golden Harp Frame!
    P_top, _, _, _, _ = eval_catmull_rom(arch_ctrl, 16)
    P_bot, _, _, _, _ = eval_catmull_rom(lower_ctrl, 16)
    str_r = 0.34 + string_boost * 0.16
    sample_idx = (2, 4, 6, 8, 10, 12, 14)
    for si, idx in enumerate(sample_idx):
        p_t = tuple(P_top[idx])
        p_b = tuple(P_bot[idx])
        s_mat = M5 if (si % 2 == 0) else M6
        # Crisp luminous string capsule + tiny golden tuning-peg stud at the top arch!
        sc.sculpt_capsule(p_t, p_b, str_r, str_r * 0.92, s_mat, part_base + 7 + (si % 3))
        sc.sculpt_ellipsoid(p_t, (0.52, 0.52, 0.52), M2, part_base + 10, local_rot=R)
        # Subtle glowing star-node bead along the middle of alternate harp strings when energized!
        if si in (1, 3, 5):
            mid_u = 0.44 + 0.08 * (si % 2)
            pm = (
                p_t[0] * (1.0 - mid_u) + p_b[0] * mid_u,
                p_t[1] * (1.0 - mid_u) + p_b[1] * mid_u,
                p_t[2] * (1.0 - mid_u) + p_b[2] * mid_u,
            )
            node_s = 0.52 + string_boost * 0.28
            sc.sculpt_ellipsoid(pm, (node_s, node_s * 1.15, node_s), M7 if string_boost > 0.7 else s_mat, part_base + 11, local_rot=R)

    return p_apex, p_outer_tip


def _add_conductors_baton(
    sc: ItemSculptBuilder,
    grip_pos: tuple[float, float, float],
    rot_mat: np.ndarray,
    length: float,
    part_base: int,
    glow_boost: float = 0.0,
) -> tuple[float, float, float]:
    """Sculpt Orpheus's Star-Tipped Golden Conductor's Baton with spiral ribbon & blazing celestial star finial!"""
    g = np.asarray(grip_pos, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def bp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = g + R @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def bv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    p_pommel = bp(0.0, -3.2, 0.0)
    p_collar = bp(0.0, 1.4, 0.0)
    p_tip = bp(0.0, length, 0.0)

    # Velvet-indigo grip + golden filigree pommel & tapered conducting wand shaft
    sc.sculpt_capsule(p_pommel, p_collar, 0.72, 0.68, M1, part_base)
    sc.add_ring_torus(p_pommel, 0.92, 0.30, M2, part_base, rot_mat=R @ rot_x(90.0), n_seg=12, n_sides=5)
    sc.add_ring_torus(p_collar, 1.12, 0.34, M2, part_base, rot_mat=R @ rot_x(90.0), n_seg=12, n_sides=5)
    sc.sculpt_capsule(p_collar, p_tip, 0.64, 0.32, M2, part_base + 1, relief=RELIEF_FLUTED_ARMOR)

    # Delicate Luminous Prism-Cyan Starlight Ribbon spiraling along the baton shaft
    rib_pts = []
    for ri in range(8):
        u = ri / 7.0
        a = u * math.tau * 1.4
        rr = 0.86 * (1.0 - u * 0.35) + glow_boost * 0.28
        rib_pts.append(bp(math.cos(a) * rr, 2.0 + u * (length - 3.0), math.sin(a) * rr))
    sc.add_spline_tube(rib_pts, [0.22, 0.28, 0.26, 0.20], None, mat_id=M5, part_id=part_base + 2, n_rings=10, n_sides=5)

    # Blazing 4-Point Celestial Star-Tip Finial (Star-Gold M7 core + Prism-Cyan M5 rays + Magenta M6 halo!)
    star_s = 1.0 + glow_boost * 0.42
    sc.add_faceted_gem(p_tip, (1.18 * star_s, 1.48 * star_s, 1.18 * star_s), M7, part_base + 3, rot_mat=R, n_sides=6)
    for ray_v, r_len, r_mat in (
        ((0.0, 1.0, 0.0), 3.4 * star_s, M5),
        ((1.0, 0.0, 0.0), 2.5 * star_s, M7),
        ((-1.0, 0.0, 0.0), 2.5 * star_s, M7),
        ((0.0, 0.0, 1.0), 2.1 * star_s, M5),
        ((0.0, 0.0, -1.0), 2.1 * star_s, M5),
    ):
        sc.add_crystal_prism(p_tip, bv(*ray_v), r_len, 0.54 * star_s, r_mat, part_base + 4, n_sides=4, tip_frac=0.78)
    sc.add_ring_torus(p_tip, 2.15 * star_s, 0.30, M6, part_base + 5, rot_mat=R @ rot_x(54.0), n_seg=14, n_sides=5)

    return p_tip


def _add_floating_mini_lyre_orb(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    part_base: int,
    spin_deg: float = 0.0,
    glow_boost: float = 0.0,
) -> tuple[float, float, float]:
    """Sculpt a Floating Miniature Golden Celestial Lyre cradling a glowing Prismatic Acoustic Orb!"""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def lp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    # Ornate U-shaped Golden Miniature Celestial Lyre Frame + Crossbar
    sc.sculpt_ellipsoid(lp(0.0, -2.5, 0.0), (2.25, 1.15, 1.15), M2, part_base, local_rot=R)
    for sx in (-1.0, 1.0):
        horn_pts = [
            lp(sx * 1.4, -2.2, 0.0),
            lp(sx * 3.1, 0.2, 0.2),
            lp(sx * 2.5, 3.2, 0.0),
            lp(sx * 3.2, 4.3, -0.2),
        ]
        sc.add_spline_tube(horn_pts, [0.68, 0.56, 0.48, 0.34], None, mat_id=M2, part_id=part_base, n_rings=8, n_sides=6)
    sc.sculpt_capsule(lp(-2.7, 3.1, 0.0), lp(2.7, 3.1, 0.0), 0.44, 0.44, M2, part_base + 1)

    # 3 Crisp Luminous Mini Lyre Strings (Cyan-Magenta-Cyan)
    for si, sx_s in enumerate((-1.05, 0.0, 1.05)):
        sc.sculpt_capsule(lp(sx_s, -1.7, 0.0), lp(sx_s, 3.0, 0.0), 0.22, 0.22, M5 if si != 1 else M6, part_base + 2)

    # Hovering Glowing Prismatic Acoustic Orb right in the heart of the Miniature Lyre!
    orb_s = 1.0 + glow_boost * 0.42
    orb_c = lp(0.0, 0.7, 0.4)
    sc.add_faceted_gem(orb_c, (1.42 * orb_s, 1.42 * orb_s, 1.42 * orb_s), M6, part_base + 3, rot_mat=R @ rot_y(spin_deg), n_sides=8)
    sc.add_ring_torus(orb_c, 2.35 * orb_s, 0.30, M5, part_base + 4, rot_mat=R @ rot_x(62.0) @ rot_y(spin_deg), n_seg=14, n_sides=5)
    sc.add_ring_torus(orb_c, 2.75 * orb_s, 0.24, M7, part_base + 4, rot_mat=R @ rot_x(-48.0) @ rot_z(spin_deg * 0.8), n_seg=14, n_sides=5)
    return orb_c


def _add_orpheus_head_mask_laurel(
    sc: ItemSculptBuilder,
    tp: Callable[[float, float, float], tuple[float, float, float]],
    tv: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    R_t: np.ndarray,
    col: int,
    ang: float,
    part_base: int,
) -> None:
    """Sculpt Orpheus's high opera collar, porcelain-gold masquerade mask, luminous prism-cyan eyes & Golden Star-Laurel Wreath!"""
    head_y = 11.8
    head_z = 1.15
    R_h = R_t

    # 1. TAILORED STARLIGHT OPERA HIGH-COLLAR (Dips behind crown so Star-Laurel silhouette is 100% unobstructed!)
    c_flare = 1.05 if col == 11 else (1.02 if col in (8, 9) else 1.0)
    col_top_out = [
        tp(-7.6 * c_flare, head_y + 4.8, head_z - 1.6),
        tp(-5.2 * c_flare, head_y + 4.4, head_z - 4.4),
        tp(0.0, head_y + 1.4, head_z - 5.4),
        tp(5.2 * c_flare, head_y + 4.4, head_z - 4.4),
        tp(7.6 * c_flare, head_y + 4.8, head_z - 1.6),
    ]
    col_bot_out = [
        tp(-5.0, head_y - 5.2, head_z - 0.6),
        tp(-3.6, head_y - 5.6, head_z - 3.4),
        tp(0.0, head_y - 5.8, head_z - 4.2),
        tp(3.6, head_y - 5.6, head_z - 3.4),
        tp(5.0, head_y - 5.2, head_z - 0.6),
    ]
    sc.add_billowing_cloth(
        col_top_out, col_bot_out,
        mat_id=M1, part_id=part_base, relief=RELIEF_BROCADE,
        belly=1.6, belly_dir=tv((0.0, 0.12, -1.0)),
        pleat_amp=0.30, pleat_freq=3, tatter_amp=0.0, n_u=14, n_v=10,
    )
    col_top_in = [
        tp(-7.0 * c_flare, head_y + 4.4, head_z - 1.0),
        tp(-4.6 * c_flare, head_y + 4.0, head_z - 3.6),
        tp(0.0, head_y + 1.1, head_z - 4.6),
        tp(4.6 * c_flare, head_y + 4.0, head_z - 3.6),
        tp(7.0 * c_flare, head_y + 4.4, head_z - 1.0),
    ]
    col_bot_in = [
        tp(-4.5, head_y - 4.9, head_z + 0.1),
        tp(-3.2, head_y - 5.3, head_z - 2.6),
        tp(0.0, head_y - 5.5, head_z - 3.4),
        tp(3.2, head_y - 5.3, head_z - 2.6),
        tp(4.5, head_y - 4.9, head_z + 0.1),
    ]
    sc.add_billowing_cloth(
        col_top_in, col_bot_in,
        mat_id=M3, part_id=part_base + 1, relief=RELIEF_BROCADE,
        belly=1.2, belly_dir=tv((0.0, 0.12, -1.0)),
        pleat_amp=0.22, pleat_freq=3, tatter_amp=0.0, n_u=14, n_v=10,
    )
    # Crisp Golden Collar Trim Piping
    sc.add_spline_tube(
        col_top_out, [0.50, 0.62, 0.50, 0.62, 0.50], None,
        mat_id=M2, part_id=part_base + 2, n_rings=14, n_sides=6,
    )

    # 2. SCULPTED MAESTRO NECK, BAROQUE PORCELAIN CRAVAT & HEAD BASE
    sc.sculpt_capsule(tp(0.0, head_y - 5.0, head_z - 0.1), tp(0.0, head_y - 2.4, head_z + 0.2), 1.80, 1.50, M4, part_base + 3)
    # Ruffled Baroque White Cravat Jabot with Golden Star-Brooch at throat!
    sc.add_beveled_box(tp(0.0, head_y - 4.6, head_z + 2.05), (2.9, 3.2, 1.25), 0.38, M4, part_base + 3, rot_mat=R_h, top_scale=1.24)
    sc.add_ring_torus(tp(0.0, head_y - 3.9, head_z + 2.75), 0.98, 0.28, M2, part_base + 3, rot_mat=R_h, n_seg=12, n_sides=5)
    sc.add_faceted_gem(tp(0.0, head_y - 3.9, head_z + 2.95), (0.72, 0.88, 0.56), M5, part_base + 3, rot_mat=R_h, n_sides=6)

    # Refined Aristocratic Porcelain Visage (Lower face & chin)
    sc.sculpt_ellipsoid(tp(0.0, head_y + 0.55, head_z + 0.10), (3.45, 4.05, 3.65), M4, part_base + 4, local_rot=R_h)
    sc.sculpt_ellipsoid(tp(0.0, head_y - 1.75, head_z + 0.92), (2.48, 2.30, 2.72), M4, part_base + 4, local_rot=R_h)
    # Sculpted Nose Bridge (gives clean classical side-profile!)
    sc.sculpt_capsule(tp(0.0, head_y + 1.10, head_z + 3.45), tp(0.0, head_y - 0.40, head_z + 4.18), 0.54, 0.42, M4, part_base + 4)

    # 3. PORCELAIN-GOLD HALF-CONSTELLATION MASQUERADE MASK & LUMINOUS PRISM-CYAN EYES!
    # Gold sculpted upper Venetian-celestial mask plate spanning both cheekbones & flaring asymmetrically into star-wings!
    sc.add_beveled_box(
        tp(0.0, head_y + 0.92, head_z + 2.75), (6.8, 2.55, 2.15), 0.42,
        M2, part_base + 5, rot_mat=R_h, relief=RELIEF_FLUTED_ARMOR, top_scale=1.08,
    )
    # Porcelain half-mask inlay plate across viewer's right / character's left temple-cheek (signature half-constellation look!)
    sc.add_beveled_box(
        tp(1.65, head_y + 0.72, head_z + 3.05), (3.4, 2.10, 1.55), 0.34,
        M4, part_base + 6, rot_mat=R_h @ rot_y(10.0),
    )
    # Golden Masquerade Constellation Filigree Wings flaring off temples!
    for sx in (-1.0, 1.0):
        wing_len = 3.85 if sx < 0 else 2.85  # Elegant asymmetric masquerade plume flare!
        sc.add_crystal_prism(
            tp(sx * 3.10, head_y + 1.35, head_z + 2.35),
            tv((sx * 0.78, 0.56, -0.26)),
            wing_len, 0.76, M2, part_base + 5, n_sides=4, tip_frac=0.76,
        )
        sc.add_crystal_prism(
            tp(sx * 3.05, head_y + 0.55, head_z + 2.15),
            tv((sx * 0.86, 0.14, -0.48)),
            wing_len * 0.74, 0.56, M2 if sx < 0 else M4, part_base + 5, n_sides=4, tip_frac=0.74,
        )
        # Deep Midnight-Obsidian Masquerade Eye Cutouts so Luminous Prism-Cyan Eyes POP!
        sc.sculpt_ellipsoid(
            tp(sx * 1.52, head_y + 0.84, head_z + 3.42), (1.52, 0.98, 0.90),
            M8, part_base + 7, local_rot=R_h @ rot_z(-sx * 14.0),
        )
        # Piercing Luminous Prism-Cyan Eyes (HDR Emissive M5 — crisp & unmistakable across all front/3-4/pitch views!)
        sc.sculpt_ellipsoid(
            tp(sx * 1.54, head_y + 0.86, head_z + 4.06), (1.18, 0.62, 0.62),
            M5, part_base + 8, local_rot=R_h @ rot_z(-sx * 15.0) @ rot_y(sx * 14.0),
        )
        # Sculpted Golden Brow Ridge over each mask cutout
        sc.sculpt_capsule(
            tp(sx * 0.35, head_y + 1.66, head_z + 4.00),
            tp(sx * 2.82, head_y + 2.08, head_z + 3.16),
            0.34, 0.26, M2, part_base + 5,
        )
    # Constellation Star-Dot Emblem inlaid on right cheek of the golden mask
    sc.add_faceted_gem(tp(-2.15, head_y - 0.18, head_z + 3.68), (0.50, 0.50, 0.42), M6, part_base + 8, rot_mat=R_h, n_sides=4)

    # 4. FLOWING VIRTUOSO MAESTRO HAIR (Deep Midnight-Obsidian base + Moonlit-Ivory swept curls!)
    sc.sculpt_ellipsoid(tp(0.0, head_y + 2.35, head_z - 0.65), (3.85, 2.85, 3.88), M8, part_base + 9, local_rot=R_h)
    sc.sculpt_ellipsoid(tp(0.0, head_y + 1.05, head_z - 2.35), (3.55, 3.20, 2.65), M8, part_base + 9, local_rot=R_h)
    for sx in (-1.0, 1.0):
        # Swept maestro side-locks framing the masquerade mask & collar
        sc.add_spline_tube(
            [
                tp(sx * 2.5, head_y + 2.6, head_z + 1.2),
                tp(sx * 3.8, head_y + 1.4, head_z - 1.2),
                tp(sx * 3.4, head_y - 2.2, head_z - 3.0),
            ],
            [1.10, 1.24, 0.84], None, mat_id=M4, part_id=part_base + 10, n_rings=8, n_sides=6,
        )
        sc.add_spline_tube(
            [
                tp(sx * 1.4, head_y + 3.2, head_z - 0.2),
                tp(sx * 2.6, head_y + 1.8, head_z - 3.4),
                tp(sx * 1.8, head_y - 2.6, head_z - 4.4),
            ],
            [1.05, 1.12, 0.72], None, mat_id=M8, part_id=part_base + 9, n_rings=8, n_sides=6,
        )

    # 5. ICONIC GOLDEN STAR-LAUREL WREATH CROWN + GLOWING BROW STAR-CREST!
    crown_y = head_y + 3.45
    crown_z = head_z + 0.05
    # Twin Curved Golden Laurel Boughs hugging both temples and arcing into an unmistakable classical Greek U-wreath!
    for sx in (-1.0, 1.0):
        bough_pts = [
            tp(sx * 1.10, crown_y + 0.15, crown_z - 3.55),
            tp(sx * 3.95, crown_y + 0.65, crown_z - 1.15),
            tp(sx * 4.55, crown_y + 1.95, crown_z + 1.35),
            tp(sx * 3.55, crown_y + 4.35, crown_z + 2.35),
            tp(sx * 2.05, crown_y + 5.75, crown_z + 2.15),
        ]
        sc.add_spline_tube(bough_pts, [0.46, 0.58, 0.64, 0.54, 0.36], None, mat_id=M2, part_id=part_base + 11, n_rings=10, n_sides=6)
        # 5 Sculpted Golden Laurel Leaves fanning cleanly along the curved U-wreath (open negative space framing central star!)
        leaf_specs = [
            (tp(sx * 3.95, crown_y + 0.85, crown_z - 1.05), (sx * 0.78, 0.58, -0.22), 3.1, 0.82, M2),
            (tp(sx * 4.50, crown_y + 1.85, crown_z + 0.55), (sx * 0.82, 0.56, 0.08), 3.4, 0.86, M2),
            (tp(sx * 4.35, crown_y + 3.05, crown_z + 1.80), (sx * 0.70, 0.70, 0.14), 3.5, 0.84, M2),
            (tp(sx * 3.45, crown_y + 4.45, crown_z + 2.30), (sx * 0.54, 0.82, 0.18), 3.3, 0.78, M2),
            (tp(sx * 2.25, crown_y + 5.55, crown_z + 2.15), (sx * 0.36, 0.92, 0.16), 2.8, 0.66, M7),
        ]
        for l_p, l_dir, l_len, l_rad, l_mat in leaf_specs:
            sc.add_crystal_prism(l_p, tv(l_dir), l_len, l_rad, l_mat, part_base + 12, n_sides=4, tip_frac=0.72)

    # Central Celestial Star-Crescent & Blazing Star-Gold Laurel Crown Gem framed cleanly inside the U-wreath!
    star_s = 1.24 if col in (8, 9, 11) else (1.12 if col == 10 else 1.0 + 0.06 * math.sin(ang))
    sc.add_ring_torus(
        tp(0.0, crown_y + 3.45, crown_z + 2.55), 1.82, 0.36,
        M2, part_base + 13, rot_mat=R_h, n_seg=14, n_sides=5,
    )
    sc.add_faceted_gem(
        tp(0.0, crown_y + 3.45, crown_z + 2.95),
        (1.38 * star_s, 1.85 * star_s, 1.02),
        M7, part_base + 13, rot_mat=R_h, n_sides=6,
    )
    sc.add_crystal_prism(
        tp(0.0, crown_y + 4.45, crown_z + 2.65), tv((0.0, 0.98, 0.18)),
        3.6 * star_s, 0.70, M5, part_base + 13, n_sides=4, tip_frac=0.80,
    )


def build_e13_orpheus(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (0.78 if mode == "idle" else 0.62)
    if is_act:
        bob = {8: -0.5, 9: 0.0, 10: -0.7, 11: -1.1}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 10.0
        yaw_deg = math.sin(ang) * 4.0
    elif is_act:
        if col == 8:
            pitch_deg = -3.0   # Raises Golden Baton & Lyre high flanking shoulders gathering cyan-magenta musical note orbs!
            yaw_deg = 0.0
        elif col == 9:
            pitch_deg = -2.5   # Imperial X-Symphony Wing Burst + Chest Prismatic Chord Supernova Ring!
            yaw_deg = 0.0
        elif col == 10:
            pitch_deg = 9.5    # Diagonal Baton Sweep unleashing twin-arc prismatic acoustic wave crescent!
            yaw_deg = 6.0
        else:
            pitch_deg = -4.5   # Elevates twin harp-wing finials skyward firing dual vertical golden-magenta crescendo beams!
            yaw_deg = 0.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    # Regal floating stature: musical-staff ring down to y ~ +0.6, Star-Laurel crown / skyward beams up to y ~ +43.0!
    core_y = 18.8 + bob * 0.55

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(core_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # ==========================================================================
    # 1. LEVITATING SWIRLING GOLDEN MUSICAL-STAFF RIBBON RING & SPLIT STARLIGHT TAILCOAT!
    # ==========================================================================
    swirl_ph = ang + (col * 0.52 if is_act else 0.0)
    coat_pull = 5.0 if is_move else (4.0 if col == 10 else (1.5 if col == 11 else 2.6))
    coat_lift = 3.2 if col == 11 else 0.0

    # Gilded Waistband Sash & Star-Buckle
    sc.add_beveled_box(tp(0.0, -4.2, 0.2), (8.0, 2.7, 6.2), 0.68, M3, 10, rot_mat=R_t, relief=RELIEF_BROCADE)
    sc.add_ring_torus(tp(0.0, -4.2, 0.2), 4.25, 0.66, M2, 10, rot_mat=R_t @ rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem(tp(0.0, -4.2, 3.85), (1.18, 1.38, 0.72), M6, 11, rot_mat=R_t, n_sides=6)

    # Flowing Lower Starlight Tunic Taper hovering inside the swirling golden musical-staff ribbon!
    lower_pts = []
    lower_rx = []
    lower_rz = []
    for li in range(7):
        u = li / 6.0
        ly = -5.0 - u * 12.2
        lx = math.sin(swirl_ph + u * 2.8) * (1.25 * u)
        lz = -0.6 - u * (3.2 + coat_pull * 0.32)
        lower_pts.append(tp(lx, ly, lz))
        lower_rx.append(3.9 * (1.0 - u * 0.76))
        lower_rz.append(3.2 * (1.0 - u * 0.76))
    sc.add_spline_tube(lower_pts, lower_rx, lower_rz, mat_id=M1, part_id=12, relief=RELIEF_BROCADE, n_rings=14, n_sides=10)

    # Grand Sweeping Split Indigo-Violet & Gold-Trimmed Conductor's Tailcoat Tails (HUGE profile in Side & Back views!)
    for sx in (-1.0, 1.0):
        tc_top = [
            tp(sx * 0.6, -3.6, -3.2),
            tp(sx * 3.8, -3.6, -2.6),
            tp(sx * 6.4, -3.8, -0.4),
        ]
        tc_bot = [
            tp(sx * 1.4, -17.0 + coat_lift, -10.2 - coat_pull),
            tp(sx * 6.0, -17.4 + coat_lift, -8.8 - coat_pull * 0.85),
            tp(sx * 8.4, -15.4 + coat_lift, -4.4 - coat_pull * 0.55),
        ]
        sc.add_billowing_cloth(
            tc_top, tc_bot, mat_id=M1, part_id=13 + (0 if sx < 0 else 1),
            relief=RELIEF_BROCADE, belly=2.8, belly_dir=tv((sx * 0.22, -0.10, -0.96)),
            pleat_amp=0.65, pleat_freq=3, tatter_amp=0.06, seed=21 if sx < 0 else 27,
            n_u=12, n_v=10, trim_mat=M2,
        )
        # Opulent Royal Astral-Violet Tailcoat Inner Lining flashing gracefully on front/side turns!
        tc_top_in = [
            tp(sx * 0.8, -3.8, -2.3),
            tp(sx * 3.5, -3.8, -1.8),
            tp(sx * 5.8, -4.0, 0.2),
        ]
        tc_bot_in = [
            tp(sx * 1.5, -16.2 + coat_lift, -8.8 - coat_pull * 0.9),
            tp(sx * 5.4, -16.4 + coat_lift, -7.4 - coat_pull * 0.78),
            tp(sx * 7.6, -14.6 + coat_lift, -3.4 - coat_pull * 0.50),
        ]
        sc.add_billowing_cloth(
            tc_top_in, tc_bot_in, mat_id=M3, part_id=15 + (0 if sx < 0 else 1),
            relief=RELIEF_BROCADE, belly=2.1, belly_dir=tv((sx * 0.20, -0.10, -0.96)),
            pleat_amp=0.45, pleat_freq=3, tatter_amp=0.05, seed=21 if sx < 0 else 27,
            n_u=10, n_v=8,
        )

    # ICONIC SWIRLING GOLDEN MUSICAL-STAFF RIBBON RING (3 parallel golden stave lines + glowing floating musical notes!)
    for stave_i, (y_st, r_st, tilt_x, tilt_z) in enumerate([
        (-12.2, 7.6, 78.0, 8.0),
        (-14.2, 7.1, 78.0, 8.0),
        (-16.2, 6.4, 78.0, 8.0),
    ]):
        sc.add_ring_torus(
            tp(0.0, y_st, -1.2), r_st, 0.38 if stave_i == 1 else 0.30,
            M2, 17, rot_mat=R_t @ rot_x(tilt_x) @ rot_z(tilt_z), n_seg=24, n_sides=5,
        )
    # Twin Helical Glowing Starlight Harmonic Ribbons weaving between the golden musical staves!
    for hi, h_mat in enumerate((M5, M6)):
        h_pts = []
        for si in range(11):
            u = si / 10.0
            a = swirl_ph + hi * math.pi + u * math.tau * 1.35
            rr = 7.8 * (1.0 - u * 0.38) + 0.6
            ry = -10.0 - u * 7.8
            h_pts.append(tp(math.cos(a) * rr, ry, math.sin(a) * rr - 1.2))
        sc.add_spline_tube(h_pts, [0.46, 0.54, 0.50, 0.40, 0.26], None, mat_id=h_mat, part_id=18 + hi, n_rings=16, n_sides=5)

    # 4 Orbiting Glowing Musical Note Orbs dancing right along the Golden Musical-Staff Ring!
    for ni in range(4):
        na = swirl_ph + ni * (math.tau / 4.0) + 0.45
        nr = 7.7
        ny = -13.6 + math.sin(na * 2.0) * 1.1
        _add_musical_note_orb(
            sc, tp(math.cos(na) * nr, ny, math.sin(na) * nr - 1.0),
            R_t @ rot_y(-math.degrees(na) * 0.3), scale=0.88,
            head_mat=M5 if ni % 2 == 0 else M6, part_id=20 + ni,
        )

    # ==========================================================================
    # 2. OPULENT INDIGO-VIOLET & GOLD-TRIMMED TAILCOAT TORSO + PRISMATIC METRONOME-HEART!
    # ==========================================================================
    def _torso_prof(vt: float, th: float) -> tuple[float, float]:
        rx = 4.3 + 2.9 * math.sin(vt * math.pi * 0.82)
        rz = 3.1 + 1.8 * math.sin(vt * math.pi * 0.80)
        return (rx, rz)

    sc.add_lofted_shell(
        [tp(0.0, -4.6, -0.4), tp(0.0, 1.8, 0.2), tp(0.0, 8.2, 0.6)],
        _torso_prof, M3, 24, relief=RELIEF_BROCADE, n_rings=12, n_sides=16, rot_mat=R_t,
    )
    # Tailored Midnight-Indigo Tailcoat Jacket Sides & Sweeping Gold-Trimmed Lapels framing the Royal Violet Waistcoat!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 4.35, 2.0, 0.1), (4.6, 11.2, 8.6), 0.92,
            M1, 25, rot_mat=R_t @ rot_z(sx * 7.0), relief=RELIEF_BROCADE, top_scale=1.18,
        )
        # Crisp Sweeping Golden Tailcoat Lapel Curves!
        sc.add_spline_tube(
            [tp(sx * 2.6, 7.6, 3.6), tp(sx * 4.5, 3.2, 5.1), tp(sx * 3.0, -3.6, 4.4)],
            [1.05, 0.96, 0.74], None, mat_id=M2, part_id=26, relief=RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=6,
        )
        # Twin Rows of Gilded Maestro Coat Buttons
        for by_i in (-1.6, 0.6, 2.8):
            sc.sculpt_ellipsoid(tp(sx * 3.3, by_i, 4.95), (0.58, 0.58, 0.45), M2, 26, local_rot=R_t)

    # Ornate Gilded Conductor's Epaulette Shoulder-Boards with Hanging Gold Fringe Tassels!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 7.3, 6.4, 0.2), (5.0, 2.6, 6.8), 0.72,
            M2, 27, rot_mat=R_t @ rot_z(sx * 15.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.84,
        )
        sc.add_beveled_box(
            tp(sx * 7.2, 6.9, 0.3), (3.8, 1.3, 5.4), 0.40,
            M1, 27, rot_mat=R_t @ rot_z(sx * 15.0), relief=RELIEF_BROCADE,
        )
        # Hanging Golden Shoulder Tassels
        for tz_f in (-1.6, 0.0, 1.6):
            sc.sculpt_capsule(
                tp(sx * 9.3, 5.6, tz_f), tp(sx * 9.7, 3.0, tz_f),
                0.42, 0.30, M2, 28,
            )

    # UNMISTAKABLE PROUD PRISMATIC METRONOME-HEART CRYSTAL ON GILDED WAISTCOAT (z = +5.2..+7.0!)
    hz = 5.45
    # Deep Obsidian Triangular Metronome Vault framed in Gilded Metronome Pyramid Arch!
    sc.add_beveled_box(tp(0.0, 2.2, hz - 0.1), (5.8, 6.8, 1.8), 0.55, M8, 29, rot_mat=R_t, top_scale=0.58)
    # Ornate Golden Triangular Metronome Frame Bars
    m_top = tp(0.0, 6.0, hz + 0.55)
    m_bl = tp(-3.2, -1.2, hz + 0.55)
    m_br = tp(3.2, -1.2, hz + 0.55)
    sc.sculpt_capsule(m_top, m_bl, 0.54, 0.62, M2, 30)
    sc.sculpt_capsule(m_top, m_br, 0.54, 0.62, M2, 30)
    sc.sculpt_capsule(m_bl, m_br, 0.62, 0.62, M2, 30)
    sc.add_ring_torus(tp(0.0, 2.2, hz + 0.45), 2.55, 0.46, M2, 30, rot_mat=R_t, n_seg=16, n_sides=6)

    # Blazing Faceted Prismatic Metronome-Heart Crystal (Prism-Cyan M5 + Magenta M6 Harmonic Ring!)
    heart_s = 1.44 if col == 9 else (1.18 if col in (8, 10, 11) else 1.0 + 0.08 * math.sin(ang))
    sc.add_faceted_gem(
        tp(0.0, 2.1, hz + 1.05),
        (1.85 * heart_s, 2.45 * heart_s, 1.38),
        M5, 31, rot_mat=R_t, n_sides=8,
    )
    sc.add_ring_torus(tp(0.0, 2.1, hz + 0.85), 2.38 * min(1.18, heart_s), 0.34, M6, 31, rot_mat=R_t, n_seg=16, n_sides=5)
    # Animated Ticking Golden Metronome Pendulum Needle swinging rhythmically across the heart!
    tick_deg = math.sin(ang) * 28.0 if not is_act else ({8: -26.0, 9: 0.0, 10: 32.0, 11: 0.0}[col])
    p_piv = np.asarray(tp(0.0, -0.6, hz + 1.45), dtype=np.float32)
    p_vec = (R_t @ rot_z(tick_deg)) @ np.array([0.0, 5.2, 0.0], dtype=np.float32)
    p_end = (float(p_piv[0] + p_vec[0]), float(p_piv[1] + p_vec[1]), float(p_piv[2] + p_vec[2]))
    sc.sculpt_capsule(tuple(p_piv), p_end, 0.28, 0.24, M2, 32)
    sc.add_faceted_gem(p_end, (0.72, 0.84, 0.65), M7, 32, rot_mat=R_t @ rot_z(tick_deg), n_sides=4)

    # Back Celestial Resonator Lyre-Crest & Twin Golden Tuning-Fork Spires on Upper Back (-Z, epic Y4 Back & TOP+28 views!)
    sc.add_beveled_box(tp(0.0, 2.4, -4.8), (8.2, 9.6, 3.2), 0.72, M1, 33, rot_mat=R_t, relief=RELIEF_BROCADE)
    sc.add_ring_torus(tp(0.0, 2.6, -6.4), 3.3, 0.56, M2, 34, rot_mat=R_t, n_seg=18, n_sides=6)
    sc.add_faceted_gem(tp(0.0, 2.6, -6.7), (1.72, 2.05, 1.15), M6, 34, rot_mat=R_t, n_sides=6)
    for sx in (-1.0, 1.0):
        # Twin Golden Acoustic Tuning-Fork Prongs rising behind the back crest!
        sc.add_spline_tube(
            [tp(sx * 1.4, 2.8, -6.4), tp(sx * 3.0, 6.2, -7.2), tp(sx * 2.8, 10.6, -7.4)],
            [0.64, 0.58, 0.42], None, mat_id=M2, part_id=34, n_rings=8, n_sides=6,
        )
        if col in (9, 11):
            sc.add_crystal_prism(tp(sx * 2.8, 10.6, -7.4), tv((sx * 0.08, 0.96, -0.24)), 3.8 if col == 11 else 2.2, 0.55, M5, 34, n_sides=4)

    # ==========================================================================
    # 3. GOLDEN STAR-LAUREL WREATH, PORCELAIN-GOLD MASQUERADE MASK & PRISM-CYAN EYES
    # ==========================================================================
    _add_orpheus_head_mask_laurel(sc, tp, tv, R_t, col, ang, part_base=36)

    # ==========================================================================
    # 4. TWIN SWEEPING GOLDEN ASTRAL-HARP WING FRAMES WITH LUMINOUS CYAN-MAGENTA STRINGS!
    # ==========================================================================
    wing_flap = math.sin(ang) * (7.0 if mode == "idle" else 11.0)
    wing_apexes: dict[float, tuple[float, float, float]] = {}
    wing_tips: dict[float, tuple[float, float, float]] = {}

    for sx in (-1.0, 1.0):
        w_pid = 52 if sx < 0 else 66
        w_root = tp(sx * 4.2, 5.8, -3.0)
        sky_fin = False
        if col == 8:
            # ATK:8 — Sweeps Astral-Harp Wings wide open framing the raised Baton, Lyre & musical note orbs!
            w_rot = R_t @ rot_y(-sx * 22.0) @ rot_z(-sx * 4.0) @ rot_x(-4.0)
            w_spread, w_lift, w_zs, w_boost = 0.98, 0.14, 1.02, 0.78
        elif col == 9:
            # ATK:9 — COLOSSAL IMPERIAL X-SYMPHONY WING FLARE!
            w_rot = R_t @ rot_y(-sx * 12.0) @ rot_z(-sx * 16.0) @ rot_x(-2.0)
            w_spread, w_lift, w_zs, w_boost = 1.04, 0.24, 0.92, 1.0
        elif col == 10:
            # ATK:10 — Wings swept gracefully back during forward diagonal baton crescendo sweep!
            w_rot = R_t @ rot_y(-sx * 36.0) @ rot_z(sx * 6.0) @ rot_x(-10.0)
            w_spread, w_lift, w_zs, w_boost = 0.92, 0.04, 1.16, 0.85
        elif col == 11:
            # ATK:11 — Elevates Twin Harp-Wing Finials steeply SKYWARD firing dual golden-magenta crescendo beams!
            w_rot = R_t @ rot_y(-sx * 20.0) @ rot_z(-sx * 40.0) @ rot_x(6.0)
            w_spread, w_lift, w_zs, w_boost = 0.80, 0.42, 0.84, 1.0
            sky_fin = True
        elif is_move:
            w_rot = R_t @ rot_y(-sx * (34.0 + wing_flap * 0.45)) @ rot_z(sx * (wing_flap * 0.40)) @ rot_x(-8.0)
            w_spread, w_lift, w_zs, w_boost = 0.92, 0.06, 1.18, 0.35
        else:
            w_rot = R_t @ rot_y(-sx * (24.0 + wing_flap * 0.50)) @ rot_z(sx * (wing_flap * 0.35)) @ rot_x(-4.0)
            w_spread, w_lift, w_zs, w_boost = 0.96, 0.10, 1.12, 0.22

        wapex, wtip = _add_golden_astral_harp_wing(
            sc, w_root, w_rot, side=sx, part_base=w_pid,
            spread=w_spread, lift_y=w_lift, z_sweep=w_zs,
            string_boost=w_boost, sky_finial=sky_fin,
        )
        wing_apexes[sx] = wapex
        wing_tips[sx] = wtip

    # ==========================================================================
    # 5. EXPRESSIVE ARMS + GOLDEN CONDUCTOR'S BATON (RIGHT, sx=-1) + FLOATING MINI LYRE & ORB (LEFT, sx=+1)!
    # ==========================================================================
    cond_sw_x = math.sin(ang) * 1.4
    cond_sw_y = math.cos(ang) * 1.1

    # --- RIGHT ARM (Character's Right = sx=-1.0, viewer's left): Star-Tipped Golden Conductor's Baton ---
    r_sh = tp(-7.4, 5.2, 0.4)
    if col == 8:
        # ATK:8 — Raises Golden Baton HIGH flanking right shoulder (laurel head 100% unobstructed!)
        r_el = tp(-11.4, 5.0, 2.2)
        r_ha = tp(-12.6, 8.8, 4.4)
        baton_rot = R_t @ rot_z(24.0) @ rot_x(8.0)
        baton_len = 11.2
        baton_glow = 0.85
    elif col == 9:
        # ATK:9 — Sweeps baton arm wide outward-downward completing the imperial X-symphony silhouette!
        r_el = tp(-11.4, 1.0, 1.6)
        r_ha = tp(-14.6, -4.6, 3.8)
        baton_rot = R_t @ rot_z(132.0) @ rot_x(18.0)
        baton_len = 12.2
        baton_glow = 1.0
    elif col == 10:
        # ATK:10 — Sweeps Golden Baton DIAGONALLY FORWARD across chest unleashing twin-arc acoustic wave!
        r_el = tp(-9.2, 1.6, 4.8)
        r_ha = tp(-3.6, -1.6, 9.4)
        baton_rot = R_t @ rot_z(-62.0) @ rot_x(38.0)
        baton_len = 13.6
        baton_glow = 1.0
    elif col == 11:
        # ATK:11 — Elevates baton arm cleanly flanking shoulder conducting the twin skyward crescendo beams!
        r_el = tp(-10.8, 4.4, 2.0)
        r_ha = tp(-12.0, 8.8, 3.4)
        baton_rot = R_t @ rot_z(16.0) @ rot_x(4.0)
        baton_len = 11.2
        baton_glow = 1.0
    elif is_move:
        r_el = tp(-9.8, 1.6 + cond_sw_y * 0.4, 0.8)
        r_ha = tp(-10.8, -0.6 + cond_sw_y * 0.6, 6.0)
        baton_rot = R_t @ rot_z(24.0) @ rot_x(48.0)
        baton_len = 12.4
        baton_glow = 0.35
    else:
        r_el = tp(-9.8, 2.2 + cond_sw_y * 0.5, 2.0)
        r_ha = tp(-11.2 + cond_sw_x * 0.7, 4.2 + cond_sw_y * 0.8, 5.6)
        baton_rot = R_t @ rot_z(28.0 + cond_sw_x * 8.0) @ rot_x(24.0)
        baton_len = 12.4
        baton_glow = 0.25

    sc.sculpt_capsule(r_sh, r_el, 1.56, 1.32, M1, 80, relief=RELIEF_BROCADE)
    sc.sculpt_capsule(r_el, r_ha, 1.34, 1.18, M1, 81, relief=RELIEF_BROCADE)
    sc.add_ring_torus(r_ha, 1.32, 0.36, M2, 81, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=5)
    sc.sculpt_ellipsoid(r_ha, (1.28, 1.24, 1.28), M4, 82, local_rot=R_t)
    baton_tip = _add_conductors_baton(sc, r_ha, baton_rot, length=baton_len, part_base=83, glow_boost=baton_glow)

    # --- LEFT ARM (Character's Left = sx=+1.0, viewer's right): Floating Miniature Celestial Lyre & Acoustic Orb ---
    l_sh = tp(7.4, 5.2, 0.4)
    if col == 8:
        # ATK:8 — Raises Miniature Celestial Lyre & Orb HIGH flanking left shoulder!
        l_el = tp(11.4, 5.4, 2.2)
        l_ha = tp(12.6, 10.2, 4.4)
        lyre_c = tp(13.2, 13.8, 5.0)
        lyre_rot = R_t @ rot_y(-18.0) @ rot_z(-10.0)
        lyre_glow = 0.90
    elif col == 9:
        # ATK:9 — Sweeps left arm outward-downward completing the imperial X-symphony flare!
        l_el = tp(11.4, 1.0, 1.6)
        l_ha = tp(14.6, -4.6, 3.8)
        lyre_c = tp(15.6, -1.0, 4.6)
        lyre_rot = R_t @ rot_y(-16.0) @ rot_z(-18.0)
        lyre_glow = 1.0
    elif col == 10:
        # ATK:10 — Holds Floating Lyre braced outward amplifying the baton's prismatic acoustic crescent!
        l_el = tp(10.6, 2.2, 2.2)
        l_ha = tp(12.6, 4.8, 5.2)
        lyre_c = tp(13.6, 8.2, 6.2)
        lyre_rot = R_t @ rot_y(-22.0) @ rot_z(-12.0)
        lyre_glow = 0.85
    elif col == 11:
        # ATK:11 — Elevates Lyre hand flanking left shoulder empowering the twin skyward crescendo beams!
        l_el = tp(10.8, 4.8, 2.0)
        l_ha = tp(12.0, 10.0, 3.4)
        lyre_c = tp(12.8, 13.6, 4.2)
        lyre_rot = R_t @ rot_y(-14.0)
        lyre_glow = 1.0
    elif is_move:
        l_el = tp(9.8, 1.4 - cond_sw_y * 0.4, 0.8)
        l_ha = tp(10.6, -1.0 - cond_sw_y * 0.5, 5.4)
        lyre_c = tp(11.6, 2.4 - cond_sw_y * 0.6, 6.4)
        lyre_rot = R_t @ rot_y(-20.0) @ rot_x(8.0)
        lyre_glow = 0.35
    else:
        l_el = tp(9.8, 2.0 - cond_sw_y * 0.4, 1.8)
        l_ha = tp(10.8 - cond_sw_x * 0.5, 2.4 - cond_sw_y * 0.5, 5.4)
        lyre_c = tp(11.6 - cond_sw_x * 0.5, 6.0 + cond_sw_y * 0.7, 6.2)
        lyre_rot = R_t @ rot_y(-22.0) @ rot_z(-6.0)
        lyre_glow = 0.25

    sc.sculpt_capsule(l_sh, l_el, 1.56, 1.32, M1, 89, relief=RELIEF_BROCADE)
    sc.sculpt_capsule(l_el, l_ha, 1.34, 1.18, M1, 90, relief=RELIEF_BROCADE)
    sc.add_ring_torus(l_ha, 1.32, 0.36, M2, 90, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=5)
    sc.sculpt_ellipsoid(l_ha, (1.28, 1.24, 1.28), M4, 91, local_rot=R_t)
    lyre_orb = _add_floating_mini_lyre_orb(
        sc, lyre_c, lyre_rot, part_base=92,
        spin_deg=math.degrees(ang) + col * 35.0, glow_boost=lyre_glow,
    )

    # ==========================================================================
    # 6. SIGNATURE ATK:8..11 DRAMATIC CELESTIAL SYMPHONY UNLEASH EFFECTS!
    # ==========================================================================
    if col == 8:
        # ATK:8 — Gathers glowing Cyan & Magenta Musical Note Orbs orbiting raised Baton & Lyre (Head 100% clear!)
        note_specs = [
            (tp(-14.8, 14.8, 5.8), 1.05, M5),
            (tp(-10.2, 16.4, 5.6), 0.92, M6),
            (tp(14.8, 15.2, 5.8), 1.05, M6),
            (tp(10.2, 16.8, 5.4), 0.92, M5),
        ]
        for ni, (np_c, n_sc, n_mat) in enumerate(note_specs):
            _add_musical_note_orb(sc, np_c, R_t, scale=n_sc, head_mat=n_mat, part_id=98 + ni, with_halo=True)
        # Luminous Harmonic Arc Filaments siphoning music from Baton Tip & Lyre Orb down into Metronome-Heart!
        for src_p, arc_m, sx_a in ((baton_tip, M5, -1.0), (lyre_orb, M6, 1.0)):
            mid_p = tp(sx_a * 7.8, 8.2, 7.0)
            dst_p = tp(sx_a * 2.2, 2.8, 6.8)
            sc.add_spline_tube([src_p, mid_p, dst_p], [0.46, 0.54, 0.36], None, mat_id=arc_m, part_id=102, n_rings=10, n_sides=5)
    elif col == 9:
        # ATK:9 — CHEST PRISMATIC CHORD SUPERNOVA RING (Centered strictly on waistcoat chest, masked head 100% clear!)
        sc.add_ring_torus(tp(0.0, 2.1, 7.6), 5.6, 0.78, M5, 104, rot_mat=R_t, n_seg=22, n_sides=6)
        sc.add_ring_torus(tp(0.0, 2.1, 8.3), 8.4, 0.58, M6, 105, rot_mat=R_t @ rot_z(22.5), n_seg=8, n_sides=6)
        for ri in range(8):
            ra = ri * (math.tau / 8.0)
            ca, sa = math.cos(ra), math.sin(ra)
            is_card = (ri % 2 == 0)
            # Keep top vertical ray (ri == 2) shorter so it never intrudes into the porcelain-gold masquerade mask!
            ray_len = 2.6 if (ri == 2) else (4.4 if is_card else 3.2)
            ray_mat = M7 if is_card else (M5 if ri in (1, 5) else M6)
            sc.add_crystal_prism(
                tp(ca * 5.4, 2.1 + sa * 5.4, 8.0),
                tv((ca * 0.88, sa * 0.88, 0.42)),
                ray_len, 0.68 if is_card else 0.52, ray_mat, 106, n_sides=4,
            )
    elif col == 10:
        # ATK:10 — SWEEPING TWIN-ARC PRISMATIC ACOUSTIC WAVE CRESCENT cleanly below Orpheus's laurel-crowned mask!
        for ci, (roll_z, y_off, z_off, mat_main, mat_trail) in enumerate([
            (28.0, -2.4, 8.4, M5, M6),
            (-22.0, -3.4, 7.2, M6, M7),
        ]):
            R_c = R_t @ rot_z(roll_z)

            def cp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_c @ np.array([x, y, z], dtype=np.float32)
                return tp(float(v[0]), y_off + float(v[1]), z_off + float(v[2]))

            cres_pts = [
                cp(-14.0, 4.2, -2.0),
                cp(-7.4, 0.6, 4.0),
                cp(0.0, -1.0, 6.4),
                cp(7.4, 0.6, 4.0),
                cp(14.0, 4.2, -2.0),
            ]
            sc.add_spline_tube(
                cres_pts, [0.36, 1.38, 1.92, 1.38, 0.36], [0.32, 0.86, 1.18, 0.86, 0.32],
                mat_id=mat_main, part_id=108 + ci, n_rings=16, n_sides=6,
            )
            trail_pts = [
                cp(-11.4, 2.4, -2.8),
                cp(-5.6, -0.8, 2.0),
                cp(0.0, -2.2, 4.0),
                cp(5.6, -0.8, 2.0),
                cp(11.4, 2.4, -2.8),
            ]
            sc.add_spline_tube(
                trail_pts, [0.26, 0.86, 1.16, 0.86, 0.26], None,
                mat_id=mat_trail, part_id=110 + ci, n_rings=14, n_sides=5,
            )
    elif col == 11:
        # ATK:11 — DUAL VERTICAL GOLDEN-MAGENTA CRESCENDO BEAMS shooting high skyward from elevated Twin Harp-Wing Finials!
        for sx in (-1.0, 1.0):
            beam_base = tp(sx * 9.8, 11.6, 1.0)
            beam_dir = tv((sx * 0.05, 0.99, 0.05))
            # Outer Astral-Magenta Harmonic Pillar + Inner Star-Gold Crescendo Core!
            sc.add_crystal_prism(beam_base, beam_dir, 12.6, 1.82, M6, 112 + (0 if sx < 0 else 1), n_sides=6, tip_frac=0.40)
            sc.add_crystal_prism(
                (beam_base[0], beam_base[1] + 0.6, beam_base[2] + 0.5),
                beam_dir, 11.4, 0.96, M7, 114, n_sides=6, tip_frac=0.45,
            )
            for rb_d, rb_r, rb_m in ((2.4, 2.85, M5), (6.0, 2.25, M7), (9.4, 1.68, M5)):
                sc.add_ring_torus(
                    (beam_base[0] + beam_dir[0] * rb_d, beam_base[1] + beam_dir[1] * rb_d, beam_base[2] + beam_dir[2] * rb_d),
                    rb_r, 0.46, rb_m, 115, rot_mat=R_t @ rot_x(90.0), n_seg=14, n_sides=5,
                )


# ==============================================================================
# BESPOKE PROJECTILE: vfx_boss_e13_astral_clef_bolt (6x8 of 48x48, 0 clips!)
# Broadside diagonal golden-and-magenta Treble-Clef Starlight Resonance Lance
# ringed by animated glowing prism-cyan harmonic halos!
# ==============================================================================
def build_proj_e13_astral_clef_bolt(sc: ItemSculptBuilder, col: int) -> None:
    """True broadside diagonal golden-and-magenta Treble-Clef Starlight Resonance Lance with animated prism-cyan halos."""
    pulse = math.sin((col / 6.0) * math.tau)
    spin = col * 60.0
    R_pose = rot_z(34.0) @ rot_y(16.0) @ rot_x(-12.0)

    def pp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = R_pose @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def pv(v: tuple[float, float, float]) -> tuple[float, float, float]:
        d = R_pose @ np.asarray(v, dtype=np.float32)
        return (float(d[0]), float(d[1]), float(d[2]))

    # 1. Central Golden Resonance Lance Spine + Bold Unmistakable Golden Treble-Clef Scroll!
    sc.sculpt_capsule(pp(-13.4, 0.0, 0.0), pp(4.6, 0.0, 0.0), 1.32, 1.54, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Sculpted Golden Treble-Clef S-Spiral Scroll wrapping boldly around the rear/mid shaft (huge musical silhouette at 48x48!)
    clef_pts = [
        pp(-14.4, -3.2, 0.0),
        pp(-12.0, -5.2, 0.3),
        pp(-8.8, -2.6, 0.5),
        pp(-8.4, 4.4, 0.3),
        pp(-3.6, 7.6, 0.0),
        pp(0.6, 3.6, -0.3),
        pp(-1.6, -5.4, -0.4),
        pp(-6.2, -6.4, 0.0),
        pp(-6.6, -1.6, 0.4),
    ]
    sc.add_spline_tube(
        clef_pts, [1.05, 1.24, 1.38, 1.52, 1.62, 1.48, 1.34, 1.18, 0.90], None,
        mat_id=M2, part_id=2, n_rings=18, n_sides=6,
    )
    # Glowing Astral-Magenta Resonant Heart Orb nestled inside the Treble-Clef Belly!
    sc.add_faceted_gem(
        pp(-4.0, 0.8, 0.0),
        (2.85 + pulse * 0.30, 3.15 + pulse * 0.30, 2.85 + pulse * 0.30),
        M6, 3, rot_mat=R_pose @ rot_x(spin), n_sides=8,
    )

    # 2. Starlight Resonance Lance Blade Tip (Golden Guard + Blazing Astral-Magenta & Star-Gold Spearhead!)
    sc.add_ring_torus(pp(3.4, 0.0, 0.0), 3.25, 0.82, M2, 4, rot_mat=R_pose @ rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism(pp(4.4, 0.0, 0.0), pv((1.0, 0.0, 0.0)), 14.2, 2.95, M2, 5, n_sides=4, tip_frac=0.74)
    sc.add_crystal_prism(pp(4.8, 0.0, 0.0), pv((1.0, 0.0, 0.0)), 12.6, 1.78, M6, 6, n_sides=4, tip_frac=0.70)
    sc.add_crystal_prism(pp(9.2, 0.0, 0.0), pv((1.0, 0.0, 0.0)), 9.2, 1.04, M7, 7, n_sides=4, tip_frac=0.76)
    # Flared Twin Golden Star-Fin Guard Prongs
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism(pp(5.6, sy * 1.5, 0.0), pv((-0.45, sy * 0.89, 0.0)), 7.0, 1.34, M2, 8, n_sides=4, tip_frac=0.76)

    # 3. THREE ANIMATED GLOWING PRISM-CYAN HARMONIC HALO RINGS + HELICAL SOUNDWAVE RIBBON!
    ring_shift = ((col % 6) / 6.0) * 3.4
    for ri, rx_pos in enumerate((-7.2 + ring_shift, -1.2 + ring_shift * 0.8, 4.4 - ring_shift * 0.5)):
        rr = 5.4 if ri == 1 else (4.2 if ri == 0 else 5.0)
        tilt = 18.0 if ri % 2 == 0 else -18.0
        sc.add_ring_torus(
            pp(rx_pos, 0.0, 0.0), rr, 0.78,
            M5, 9 + ri,
            rot_mat=R_pose @ rot_y(90.0) @ rot_x(tilt) @ rot_z(spin + ri * 45.0),
            n_seg=16, n_sides=5,
        )
    helix_pts = []
    for hi in range(9):
        u = hi / 8.0
        hx = -11.0 + u * 18.6
        ha = math.radians(spin) + u * math.tau * 1.5
        hr = 3.2 + 2.3 * math.sin(u * math.pi)
        helix_pts.append(pp(hx, math.cos(ha) * hr, math.sin(ha) * hr))
    sc.add_spline_tube(helix_pts, [0.52, 0.94, 1.06, 0.86, 0.44], None, mat_id=M5, part_id=12, n_rings=12, n_sides=5)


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


def run_batch_10() -> None:
    t0 = time.perf_counter()
    print("[Batch 10] Baking E13 Celestial Maestro Orpheus (12x24 of 112x112)...")
    e13_base_scale = 1.92
    e13_spec = {M2, M4, M8}
    e13_alb, e13_nrm, e13_emi = bake_single_boss_trio(
        "boss_e13_celestial_maestro_orpheus",
        build_e13_orpheus,
        E13_PALETTES,
        E13_EMISSIVES,
        spec_mats=e13_spec,
        frame_px=112,
        base_scale=e13_base_scale,
    )
    c13, h13, m13, fc13 = _measure_sheet_metrics(e13_alb, 12, 24, 112)
    eff13, pop13 = _verify_zero_scale_pop(
        "boss_e13_celestial_maestro_orpheus",
        build_e13_orpheus,
        E13_PALETTES,
        E13_EMISSIVES,
        e13_spec,
        112,
        e13_base_scale,
    )
    print(
        f"  -> E13 baked in {time.perf_counter() - t0:.2f}s "
        f"(clips={c13}, scale_pop_cells={pop13}, eff_scale={eff13:.3f}, "
        f"band0 H-fill={h13:.1f}%, max-span fill={m13:.1f}%, front W/H={fc13})"
    )
    assert c13 == 0, f"E13 clipped {c13} cells!"
    assert pop13 == 0, f"E13 had {pop13} scale-pop cells!"

    print("[Batch 10] Baking bespoke projectile (6x8 of 48x48) & bespoke sigil (128x128)...")
    p_e13 = bake_boss_projectile_trio(
        "vfx_boss_e13_astral_clef_bolt",
        build_proj_e13_astral_clef_bolt,
        E13_PALETTES,
        E13_EMISSIVES,
        spec_mats={M2, M4, M8},
    )
    cp13, _, _, _ = _measure_sheet_metrics(Image.open(p_e13).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectile verified: E13 clips={cp13}")
    assert cp13 == 0, f"Projectile border clip! E13={cp13}"

    sig_e13 = bake_boss_sigil_png(
        "sigil_e13.png",
        primary_rgb=(255, 208, 68),
        secondary_rgb=(236, 92, 255),
        n_points=8,
        gear_notches=12,
        sigil_style="astral_lyre_sigil",
    )
    csig, _, _, _ = _measure_sheet_metrics(Image.open(sig_e13).convert("RGBA"), 1, 1, 128)
    print(f"  -> Sigil verified: sigil_e13.png clips={csig}")
    assert csig == 0, f"Sigil clipped! csig={csig}"

    board_p = render_boss_batch_turnaround_board(
        10,
        [
            (
                "boss_e13_celestial_maestro_orpheus",
                "E13 Nhạc Trưởng Thiên Cầu Orpheus",
                112,
                e13_alb,
                e13_nrm,
                e13_emi,
                p_e13,
                sig_e13,
            ),
        ],
    )
    print(f"[Batch 10] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_10()
