"""Batch 05 Expansion Boss Baker (S18 Plague Alchemist Morbus & E11 Ancient Treant Yggdrakon).

Bakes:
  - assets/creatures/boss_s18_plague_alchemist_morbus_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/creatures/boss_e11_ancient_treant_yggdrakon_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_s18_plague_flask_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/vfx_boss_e11_worldtree_thorn_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_s18.png & sigil_e11.png (128x128)
  - exports/turnaround_boss_batch_05.png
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
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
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

M7 = 7  # Deep obsidian recessed shadow slot (goggle sockets / cloak recesses / chest heart hollow / dragon maw)


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    act_map = {8: 0.48, 9: 0.92, 10: 1.0, 11: 0.36}
    rec_map = {8: -0.65, 9: -0.95, 10: 1.0, 11: 0.30}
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
# BOSS S18: PLAGUE ALCHEMIST MORBUS ("Đại Giả Kim Dịch Hạch Morbus")
# Towering gothic bio-alchemist plague doctor clad in royal amethyst-indigo
# trench coat with brass alchemical shoulder manifolds, iconic gleaming brass &
# ivory beaked plague doctor mask with blazing toxic lime-green goggle lenses &
# wide-brimmed alchemist hat, twin bubbling pressurized glass venom-tanks
# strapped to his back, wielding a giant smoking Brass Plague Censer Staff in
# right hand and oversized volatile Acid Flask in left hand!
# ==============================================================================
S18_PALETTES = {
    M1: "void_purple",  # Royal amethyst-indigo gothic trench coat, upturned collar, wide-brimmed alchemist hat & coat-tails
    M2: "brass",        # Gleaming brass alchemical shoulder manifolds, tank caps/pipes, censer staff, goggle rims & coat trim
    M3: "ivory_bone",   # Iconic gleaming ivory-and-brass beaked plague doctor mask, lapels & alchemical bandages
    M4: "glass_ice",    # Pressurized glass venom-tank housings, blown-glass acid flask upper dome & censer glass panes
    M5: "lime_core",    # HDR Emissive #1: Toxic lime goggles, tank venom liquid, acid flask core, exhaust plumes & miasma wave
    M6: "void_core",    # HDR Emissive #2: Blight amethyst censer incense plumes, hat sigil, alchemy rings & secondary wave rim
    M7: "obsidian",     # Deep dark recessed goggle sockets, dark cloak shadow lining, boots, gloves & hat shadow band
}
S18_EMISSIVES = {
    M5: ((118, 255, 86), (34, 212, 32)),    # Saturated toxic lime (NO white washout!)
    M6: ((206, 108, 255), (144, 38, 224)),  # Saturated blight amethyst
}


def _add_brass_censer_staff(
    sc: ItemSculptBuilder,
    hand_p: tuple[float, float, float],
    axis_dir: tuple[float, float, float],
    hook_side: tuple[float, float, float],
    part_base: int,
    fume_boost: float = 1.0,
    charge_ring: bool = False,
) -> tuple[float, float, float]:
    """Sculpt Morbus's giant smoking Brass Plague Censer Staff; returns the censer orb world center."""
    h = np.asarray(hand_p, dtype=np.float32)
    d = np.asarray(axis_dir, dtype=np.float32)
    d = d / max(1e-5, float(np.linalg.norm(d)))
    hs = np.asarray(hook_side, dtype=np.float32)
    hs = hs - d * float(np.dot(hs, d))
    if float(np.linalg.norm(hs)) < 1e-4:
        hs = np.array([1.0, 0.0, 0.0], dtype=np.float32)
    else:
        hs = hs / float(np.linalg.norm(hs))
    bn = np.cross(d, hs)
    bn = bn / max(1e-5, float(np.linalg.norm(bn)))
    R_st = np.column_stack([hs, bn, d]).astype(np.float32)

    butt = h - d * 9.6
    crown_base = h + d * 8.4
    # Obsidian-and-brass gothic staff shaft with decorative brass collars
    sc.sculpt_capsule(tuple(butt), tuple(crown_base), 1.08, 1.18, M7, part_base, flat_caps=True)
    for off_l in (-8.8, -4.0, 2.0, 6.6, 8.2):
        rp = h + d * off_l
        sc.add_ring_torus(tuple(rp), 1.50, 0.48, M2, part_base + 1, rot_mat=R_st, n_seg=12, n_sides=6)
    sc.add_crystal_prism(tuple(butt), tuple(-d), 2.4, 0.92, M2, part_base + 1, n_sides=5)

    # Ornate sweeping brass shepherd-crook arch crowning the staff!
    hk0 = crown_base
    hk1 = crown_base + d * 3.2 - hs * 0.5
    hk2 = crown_base + d * 5.0 + hs * 2.5
    hk3 = crown_base + d * 3.8 + hs * 4.8
    sc.add_spline_tube(
        [tuple(hk0), tuple(hk1), tuple(hk2), tuple(hk3)],
        [1.25, 1.10, 0.95, 0.65], None, mat_id=M2, part_id=part_base + 2, n_rings=10, n_sides=8,
    )
    # Alchemical brass cross-flange under crook
    sc.add_beveled_box(tuple(crown_base + d * 0.5), (4.6, 2.2, 2.2), 0.5, M2, part_base + 2, rot_mat=R_st)

    # Suspended Perforated Brass Plague Censer Lantern hanging cleanly from crook tip!
    cen_c = hk3 - np.array([0.0, 3.2, 0.0], dtype=np.float32)
    sc.sculpt_capsule(tuple(hk3), tuple(cen_c + np.array([0.0, 2.8, 0.0], dtype=np.float32)), 0.44, 0.44, M2, part_base + 3)
    # Glowing toxic lime ember core inside glass & brass-ribbed censer cage
    sc.sculpt_ellipsoid(tuple(cen_c), (2.85, 3.05, 2.85), M5, part_base + 4, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid(tuple(cen_c + np.array([0.0, 0.6, 0.0], dtype=np.float32)), (3.05, 2.05, 3.05), M4, part_base + 4)
    # Ornate brass top spire & bottom pointed finial on censer
    sc.add_beveled_box(tuple(cen_c + np.array([0.0, 2.7, 0.0], dtype=np.float32)), (4.5, 1.4, 4.5), 0.45, M2, part_base + 5, top_scale=0.62)
    sc.add_beveled_box(tuple(cen_c - np.array([0.0, 2.7, 0.0], dtype=np.float32)), (4.1, 1.4, 4.1), 0.45, M2, part_base + 5, top_scale=1.22)
    sc.add_crystal_prism(tuple(cen_c - np.array([0.0, 3.1, 0.0], dtype=np.float32)), (0.0, -1.0, 0.0), 2.5, 0.85, M2, part_base + 5, n_sides=5)
    # 4 Vertical brass cage ribs framing glowing toxic heart
    for ri in range(4):
        ra = ri * math.pi * 0.5 + 0.35
        r_off = np.array([math.cos(ra) * 2.95, 0.0, math.sin(ra) * 2.95], dtype=np.float32)
        sc.sculpt_capsule(
            tuple(cen_c + r_off - np.array([0.0, 2.3, 0.0], dtype=np.float32)),
            tuple(cen_c + r_off + np.array([0.0, 2.3, 0.0], dtype=np.float32)),
            0.52, 0.52, M2, part_base + 6,
        )

    # Swirling Blight-Amethyst & Toxic-Lime Incense Smoke Plumes curling out of the Plague Censer!
    sm_len = 3.5 * fume_boost
    p_s0 = cen_c + np.array([0.0, 2.1, 0.4], dtype=np.float32)
    p_s1 = cen_c + hs * (1.6 * fume_boost) + np.array([0.0, 2.1 + sm_len * 0.48, 0.8], dtype=np.float32)
    p_s2 = cen_c + hs * (0.5 * fume_boost) + np.array([0.0, 2.2 + sm_len, -0.4], dtype=np.float32)
    sc.add_spline_tube(
        [tuple(p_s0), tuple(p_s1), tuple(p_s2)],
        [1.15 * fume_boost, 1.55 * fume_boost, 0.46], None,
        mat_id=M6, part_id=part_base + 7, n_rings=8, n_sides=7,
    )
    if fume_boost > 1.15:
        p_t1 = cen_c - hs * (1.7 * fume_boost) + np.array([0.0, 2.0 + sm_len * 0.40, 1.2], dtype=np.float32)
        p_t2 = cen_c - hs * (2.5 * fume_boost) + np.array([0.0, 2.1 + sm_len * 0.78, 0.4], dtype=np.float32)
        sc.add_spline_tube(
            [tuple(p_s0), tuple(p_t1), tuple(p_t2)],
            [0.92, 1.28, 0.40], None, mat_id=M5, part_id=part_base + 7, n_rings=8, n_sides=6,
        )

    if charge_ring:
        sc.add_ring_torus(tuple(cen_c), 4.9, 0.80, M5, part_base + 8, rot_mat=rot_x(18.0) @ rot_y(16.0), n_seg=18, n_sides=6)
        sc.add_ring_torus(tuple(cen_c), 3.7, 0.60, M6, part_base + 8, rot_mat=rot_x(-30.0) @ rot_y(-24.0), n_seg=16, n_sides=6)

    return (float(cen_c[0]), float(cen_c[1]), float(cen_c[2]))


def _add_volatile_acid_flask(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    part_base: int,
    scale: float = 1.0,
    flare_aura: bool = False,
) -> None:
    """Sculpt Morbus's oversized volatile glowing toxic-lime Acid Flask held in left hand."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)
    s = float(scale)

    def fp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R @ (np.array([x, y, z], dtype=np.float32) * s)
        return (float(p[0]), float(p[1]), float(p[2]))

    # Boiling radiant toxic lime liquid core filling lower 75% of bulbous flask!
    sc.sculpt_ellipsoid(fp(0.0, -0.5, 0.0), (4.0 * s, 4.1 * s, 4.0 * s), M5, part_base, local_rot=R, relief=RELIEF_GEL_CAUSTIC)
    # Blown glass upper shoulder & neck
    sc.sculpt_ellipsoid(fp(0.0, 2.3, 0.0), (2.85 * s, 2.3 * s, 2.85 * s), M4, part_base + 1, local_rot=R)
    sc.sculpt_capsule(fp(0.0, 3.0, 0.0), fp(0.0, 5.8, 0.0), 1.65 * s, 1.45 * s, M4, part_base + 1)
    # Brass containment harness rings & flared neck lip
    sc.add_ring_torus(fp(0.0, -0.3, 0.0), 4.15 * s, 0.58 * s, M2, part_base + 2, rot_mat=R @ rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus(fp(0.0, 0.0, 0.0), 4.10 * s, 0.52 * s, M2, part_base + 2, rot_mat=R, n_seg=16, n_sides=6)
    sc.add_ring_torus(fp(0.0, 5.6, 0.0), 1.95 * s, 0.55 * s, M2, part_base + 2, rot_mat=R @ rot_x(90.0), n_seg=14, n_sides=6)
    # Waxed cork / bubbling emerald froth erupting out of flask mouth
    sc.sculpt_capsule(fp(0.0, 5.8, 0.0), fp(0.0, 7.1, 0.0), 1.18 * s, 1.35 * s, M7, part_base + 3, flat_caps=True)
    sc.sculpt_ellipsoid(fp(0.9, 7.2, 0.6), (1.15 * s, 1.15 * s, 1.15 * s), M5, part_base + 3)
    sc.sculpt_ellipsoid(fp(-1.1, 8.2, -0.4), (0.85 * s, 0.85 * s, 0.85 * s), M6, part_base + 3)

    if flare_aura:
        sc.add_ring_torus(fp(0.0, 1.2, 0.0), 6.0 * s, 0.78 * s, M5, part_base + 4, rot_mat=R @ rot_x(26.0), n_seg=18, n_sides=6)
        sc.add_ring_torus(fp(0.0, 1.8, 0.0), 4.9 * s, 0.58 * s, M6, part_base + 4, rot_mat=R @ rot_x(-34.0) @ rot_y(30.0), n_seg=16, n_sides=6)


def build_s18_morbus(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (0.90 if mode == "idle" else 0.80)
    if is_act:
        bob = {8: -1.6, 9: 0.4, 10: -1.8, 11: -4.2}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 10.0
        yaw_deg = math.sin(ang) * 5.0
    elif is_act:
        if col == 8:
            pitch_deg = 9.0
            yaw_deg = -10.0   # Hunches forward-left swinging giant Brass Censer Staff high overhead-right!
        elif col == 9:
            pitch_deg = -6.0
            yaw_deg = 0.0     # Chest & cloak flared wide, dorsal tanks erupting above shoulders!
        elif col == 10:
            pitch_deg = 12.0
            yaw_deg = 10.0    # Forward sweeping alchemical arc-slash!
        else:
            pitch_deg = 22.0
            yaw_deg = -3.0    # Deep hunched recoiling back-tank venting pose!

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    waist_y = 17.6 + bob * 0.65

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(waist_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # 1. COAT-HEM BLIGHT VAPOR RING, BOOTS & ROYAL AMETHYST-INDIGO TRENCH COAT SKIRT (Y = 2.0 .. 19)
    coat_flare = 1.42 if col == 9 else (1.16 if col == 10 else (0.98 if col == 11 else 1.08))
    sc.add_ring_torus(
        (0.0, 2.8, 0.0),
        8.6 + (2.4 if col == 9 else (1.0 if col == 10 else 0.35 * math.sin(ang))),
        0.58, M6 if col != 10 else M5, 10, rot_mat=rot_x(90.0), n_seg=22, n_sides=6,
    )

    # Dark gothic boots striding beneath coat hem
    for sx in (-1.0, 1.0):
        stride = math.sin(ang + (0.0 if sx < 0 else math.pi)) * (2.6 if is_move else 0.6)
        hip = tp(sx * 4.2, -1.0, 0.0)
        knee = tp(sx * 4.6, -7.8, 1.6 + stride * 0.5 + (2.2 if col == 11 else 0.0))
        foot = tp(sx * 4.8, -14.8 + (2.0 if col == 11 else 0.0), -0.4 + stride - (2.4 if is_move else 0.0))
        sc.sculpt_capsule(hip, knee, 2.7, 2.1, M7, 12)
        sc.sculpt_capsule(knee, foot, 2.0, 1.7, M7, 12)
        sc.add_beveled_box(
            (foot[0], foot[1] - 0.6, foot[2] + 1.6),
            (3.4, 2.2, 5.0), 0.6, M7, 13, rot_mat=rot_y(yaw_deg),
        )
        sc.add_beveled_box(
            (foot[0], foot[1] + 0.1, foot[2] + 2.4),
            (2.2, 1.2, 1.8), 0.3, M2, 13, rot_mat=rot_y(yaw_deg),
        )

    # Flared Royal Amethyst-Indigo Gothic Trench Coat Skirt (open front V-slit + dramatic flaring side/back coat-tails!)
    sc.add_lofted_shell(
        [tp(0.0, -15.2, -1.6), tp(0.0, -7.6, -0.8), tp(0.0, 0.6, 0.0)],
        lambda vt, th: (
            (11.4 * coat_flare * (1.0 - 0.36 * vt)) * (1.0 + 0.10 * math.cos(th * 4.0)),
            (9.8 * (1.0 - 0.30 * vt)) * (1.0 + 0.08 * math.sin(th * 3.0)),
        ),
        M1, 14, relief=RELIEF_BROCADE, n_rings=12, n_sides=18, rot_mat=R_t,
    )
    # Dark obsidian inner coat lining & waist apron tabard with brass coat buttons
    sc.add_beveled_box(tp(0.0, -6.8, 3.6), (6.4, 11.8, 2.6), 0.6, M7, 15, rot_mat=R_t, top_scale=0.88)
    for by in (-2.5, -6.2, -9.8):
        for sx in (-1.0, 1.0):
            sc.sculpt_ellipsoid(tp(sx * 3.6, by, 5.2), (0.95, 0.95, 0.75), M2, 15, local_rot=R_t)

    # Dramatic Flaring Coat-Tail Wing Flaps (spread WIDE open on ATK:9!)
    for sx in (-1.0, 1.0):
        f_top = [
            tp(sx * 6.8, 0.2, 3.8),
            tp(sx * 8.2, 0.4, -0.6),
            tp(sx * 6.6, 0.0, -5.8),
        ]
        x_hem = sx * (19.6 if col == 9 else (14.4 if col == 10 else 12.6))
        z_hem = -6.8 if is_move else (-3.2 if col == 9 else -4.6)
        f_bot = [
            tp(x_hem * 0.82, -14.2, 4.6 if col == 9 else 2.2),
            tp(x_hem, -13.6 if col == 9 else -15.2, z_hem * 0.45),
            tp(x_hem * 0.74, -14.8, z_hem - 4.4),
        ]
        sc.add_billowing_cloth(
            f_top, f_bot, M1, 16 if sx < 0 else 17, relief=RELIEF_BROCADE,
            belly=3.2 if col == 9 else 2.0, belly_dir=tv((sx * 0.78, 0.0, -0.62)),
            pleat_amp=1.0, pleat_freq=3, tatter_amp=0.06, n_u=10, n_v=8, trim_mat=M2,
        )

    # Gleaming Brass Alchemist Belt + Hanging Potion Vials at Waist
    sc.add_ring_torus(tp(0.0, 0.6, 0.0), 8.2, 1.35, M2, 18, rot_mat=R_t @ rot_x(90.0), n_seg=18, n_sides=8)
    sc.add_beveled_box(tp(0.0, 0.6, 8.4), (3.6, 3.2, 1.8), 0.5, M2, 18, rot_mat=R_t)
    sc.add_faceted_gem(tp(0.0, 0.6, 9.5), (1.2, 1.4, 0.8), M5, 18, rot_mat=R_t, n_sides=6)
    for vx, vm in ((-5.6, M5), (5.6, M6)):
        sc.sculpt_capsule(tp(vx, -0.8, 6.2), tp(vx, -4.4, 6.6), 1.25, 1.40, vm, 19)
        sc.add_ring_torus(tp(vx, -0.7, 6.2), 1.25, 0.42, M2, 19, rot_mat=R_t @ rot_x(90.0), n_seg=10, n_sides=6)

    # 2. GOTHIC TRENCH COAT TORSO, POTION BANDOLIER, HIGH COLLAR & BRASS SHOULDER MANIFOLDS (Y = 21 .. 38)
    sc.add_lofted_shell(
        [tp(0.0, 0.2, 0.0), tp(0.0, 7.6, 0.6), tp(0.0, 14.4, 0.0)],
        lambda vt, th: (
            7.4 + 3.4 * math.sin(vt * math.pi * 0.72),
            6.6 + 2.0 * math.sin(vt * math.pi * 0.78),
        ),
        M1, 20, relief=RELIEF_BROCADE, n_rings=10, n_sides=16, rot_mat=R_t,
    )
    # Ivory gothic coat lapels framing dark waistcoat + diagonal brass potion bandolier!
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(tp(sx * 2.2, 1.2, 7.8), tp(sx * 6.4, 13.0, 6.4), 1.35, 1.75, M3, 21)
    # Diagonal brass bandolier strap with 3 glowing toxic & blight mini-vials across chest!
    sc.add_spline_tube(
        [tp(-7.6, 12.6, 5.2), tp(0.0, 7.2, 8.8), tp(7.2, 1.8, 6.6)],
        [1.10, 1.22, 1.10], None, mat_id=M2, part_id=22, n_rings=9, n_sides=6,
    )
    for bx, by, bz, bm in ((-3.8, 10.0, 7.9, M5), (0.0, 7.2, 9.4, M6), (3.8, 4.4, 8.1, M5)):
        sc.sculpt_capsule(tp(bx, by - 1.4, bz), tp(bx, by + 1.5, bz), 1.05, 1.05, bm, 23)
        sc.add_ring_torus(tp(bx, by + 1.3, bz), 1.10, 0.36, M2, 23, rot_mat=R_t @ rot_x(90.0), n_seg=10, n_sides=6)

    # High Upturned Pointed Gothic Plague-Doctor Collar!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 5.8, 15.2, -2.4), (3.2, 7.0, 6.4), 0.7, M1, 24,
            rot_mat=R_t @ rot_y(sx * 26.0) @ rot_z(-sx * 24.0), top_scale=1.18,
        )
        sc.sculpt_capsule(tp(sx * 6.8, 18.2, 0.2), tp(sx * 4.8, 18.8, -5.2), 0.68, 0.68, M2, 24)

    # Gleaming Brass Alchemical Shoulder Manifolds with curved pressure pipes into back tanks!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 10.4, 12.2, 0.2), (6.8, 6.2, 8.4), 1.2, M2, 25,
            rot_mat=R_t @ rot_z(-sx * 22.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.78,
        )
        # Shoulder pressure dial & toxic glass indicator dome
        sc.add_ring_torus(tp(sx * 11.4, 15.2, 1.6), 1.85, 0.52, M2, 26, rot_mat=R_t @ rot_z(-sx * 22.0) @ rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_ellipsoid(tp(sx * 11.4, 15.6, 1.6), (1.35, 1.25, 1.35), M5, 26, local_rot=R_t)
        # Curved brass pressure manifold pipe arching cleanly from shoulder pauldron back into dorsal glass tank!
        pipe_pts = [
            tp(sx * 10.4, 14.4, -1.8),
            tp(sx * 10.6, 17.6, -5.8),
            tp(sx * 7.2, 17.4, -9.8),
        ]
        sc.add_spline_tube(pipe_pts, [1.15, 1.05, 1.10], None, mat_id=M2, part_id=27, n_rings=8, n_sides=8)

    # 3. TWIN BUBBLING PRESSURIZED GLASS VENOM-TANKS STRAPPED TO HIS BACK!
    # Unmistakable in 3/4, side & back views, with brass valves peeking proudly over shoulders in Front Y0!
    vent_erupt = (col in (9, 11))
    for sx in (-1.0, 1.0):
        tpid = 28 if sx < 0 else 33
        tx, tz = sx * 6.4, -10.2
        # Lower brass tank cap & mounting plate
        sc.add_beveled_box(tp(tx, 3.8, tz), (6.4, 2.8, 6.4), 0.7, M2, tpid, rot_mat=R_t, top_scale=1.08)
        # Bubbling pressurized toxic lime liquid cylinder (bottom 68% of tank)
        sc.sculpt_capsule(tp(tx, 5.2, tz), tp(tx, 14.4, tz), 3.35, 3.35, M5, tpid + 1, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        # Upper pressurized blown-glass chamber with rising toxic bubbles!
        sc.sculpt_capsule(tp(tx, 14.2, tz), tp(tx, 19.2, tz), 3.25, 3.15, M4, tpid + 2, flat_caps=True)
        sc.sculpt_ellipsoid(tp(tx + sx * 0.9, 16.4 + 0.6 * math.sin(ang + sx), tz - 0.8), (1.25, 1.25, 1.25), M5, tpid + 2)
        sc.sculpt_ellipsoid(tp(tx - sx * 0.8, 17.8 - 0.5 * math.sin(ang), tz + 0.6), (0.95, 0.95, 0.95), M5, tpid + 2)
        # Brass containment rings + 3 outer brass vertical cage struts + top valve chimney!
        for ty_r in (5.6, 11.4, 16.8, 19.4):
            sc.add_ring_torus(tp(tx, ty_r, tz), 3.45, 0.52, M2, tpid + 3, rot_mat=R_t @ rot_x(90.0), n_seg=14, n_sides=6)
        for ang_rib in (0.0, 2.1, 4.2):
            rx_o = math.cos(ang_rib) * 3.45
            rz_o = math.sin(ang_rib) * 3.45
            sc.sculpt_capsule(tp(tx + rx_o, 5.2, tz + rz_o), tp(tx + rx_o, 19.6, tz + rz_o), 0.45, 0.45, M2, tpid + 3)
        # Top brass dome & pressurized exhaust nozzle peeking cleanly above shoulder line!
        sc.sculpt_ellipsoid(tp(tx, 20.0, tz), (3.1, 1.9, 3.1), M2, tpid + 4, local_rot=R_t)
        sc.sculpt_capsule(tp(tx, 20.8, tz), tp(tx + sx * 1.4, 23.0, tz + 0.6), 1.35, 1.05, M2, tpid + 4, flat_caps=True)
        sc.sculpt_ellipsoid(tp(tx + sx * 1.5, 23.2, tz + 0.7), (1.05, 0.85, 1.05), M5 if col != 11 else M6, tpid + 4)

        # DORSAL EXHAUST PLUMES on ATK:9 (erupting bright emerald cleanly above shoulders!) & ATK:11 (venting recoil jets!)
        if col == 9:
            ex0 = tp(tx + sx * 1.5, 22.8, tz + 1.0)
            ex1 = tp(sx * 10.8, 26.8, -4.6)
            ex2 = tp(sx * 14.0, 29.2, -1.8)
            sc.add_spline_tube([ex0, ex1, ex2], [1.70, 2.55, 0.78], None, mat_id=M5, part_id=38, n_rings=10, n_sides=8)
            sc.add_crystal_prism(ex1, tv((sx * 0.60, 0.74, 0.28)), 4.2, 1.00, M5, 38, n_sides=5)
            sc.add_crystal_prism(ex1, tv((sx * 0.78, 0.52, 0.32)), 3.6, 0.78, M6, 38, n_sides=5)
        elif col == 11:
            # Dramatic hunched back-tank pressure venting recoil plumes flaring wide-upward!
            vx0 = tp(tx + sx * 1.5, 22.8, tz + 0.8)
            vx1 = tp(sx * 13.8, 28.0, -4.0)
            vx2 = tp(sx * 18.8, 32.2, -0.2)
            sc.add_spline_tube([vx0, vx1, vx2], [2.05, 3.15, 0.96], None, mat_id=M5, part_id=39, n_rings=10, n_sides=8)
            sc.add_spline_tube(
                [vx0, tp(sx * 12.2, 25.0, -1.8), tp(sx * 17.6, 29.0, 2.2)],
                [1.35, 2.05, 0.68], None, mat_id=M6, part_id=39, n_rings=9, n_sides=6,
            )
            sc.add_crystal_prism(vx1, tv((sx * 0.72, 0.64, 0.26)), 5.0, 1.05, M5, 39, n_sides=5)

    # Brass manifold crossbar & center pressure valve joining twin back tanks
    sc.sculpt_capsule(tp(-6.0, 12.2, -10.4), tp(6.0, 12.2, -10.4), 1.25, 1.25, M2, 40)
    sc.add_faceted_gem(tp(0.0, 12.2, -11.6), (2.0, 2.4, 1.2), M6, 40, rot_mat=R_t, n_sides=6)

    # 4. ICONIC BEAKED PLAGUE DOCTOR MASK, BLAZING LIME GOGGLES & WIDE-BRIMMED ALCHEMIST HAT!
    hd_pitch = 12.0 if col == 11 else (-6.0 if col == 9 else (6.0 if col == 8 else 4.0))
    R_hd = R_t @ rot_x(hd_pitch)
    hc = np.asarray(tp(0.0, 17.6, 1.2), dtype=np.float32)

    def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = hc + R_hd @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def hv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_hd @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Dark obsidian plague cowl wrapping cranium & neck
    sc.sculpt_ellipsoid(hp(0.0, 0.6, -0.4), (5.4, 5.6, 5.6), M7, 42, local_rot=R_hd)
    # Gleaming Ivory Face Shield & Sculpted Curved Bird-Beak Plague Mask!
    sc.sculpt_ellipsoid(hp(0.0, 0.4, 2.2), (4.6, 4.6, 3.8), M3, 43, local_rot=R_hd)
    # Prominent curved Plague Doctor Bird-Beak extending boldly forward & downward (+Z to +12.2)!
    bk_pts = [hp(0.0, 0.2, 4.4), hp(0.0, -0.3, 8.0), hp(0.0, -2.2, 11.0), hp(0.0, -4.2, 12.2)]
    sc.add_spline_tube(
        bk_pts, [2.85, 2.05, 1.15, 0.38], [3.05, 2.25, 1.30, 0.40],
        mat_id=M3, part_id=44, n_rings=10, n_sides=8,
    )
    # Gleaming Brass Central Seam Ridge & Pointed Brass Tip on the Plague Beak!
    sc.add_spline_tube(
        [hp(0.0, 1.9, 4.8), hp(0.0, 1.0, 8.4), hp(0.0, -1.5, 11.4), hp(0.0, -4.2, 12.4)],
        [0.65, 0.58, 0.50, 0.36], None, mat_id=M2, part_id=45, n_rings=8, n_sides=6,
    )
    # Side brass breather rivets & dark vent slits on beak flanks
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(hp(sx * 1.95, -0.4, 7.6), (0.68, 0.85, 1.35), M2, 45, local_rot=R_hd)
        sc.sculpt_ellipsoid(hp(sx * 2.15, -0.5, 7.8), (0.42, 0.42, 0.85), M7, 45, local_rot=R_hd)

    # Recessed Dark Obsidian Goggle Sockets + Gleaming Brass Goggle Bezels + BLAZING TOXIC LIME LENSES!
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(hp(sx * 2.75, 1.80, 4.2), (2.45, 2.35, 1.85), M7, 46, local_rot=R_hd @ rot_y(sx * 20.0))
        sc.add_ring_torus(
            hp(sx * 2.85, 1.80, 5.25), 1.95, 0.58, M2, 46,
            rot_mat=R_hd @ rot_y(sx * 20.0) @ rot_x(-6.0), n_seg=14, n_sides=6,
        )
        sc.sculpt_ellipsoid(
            hp(sx * 2.85, 1.80, 5.60), (1.72, 1.65, 1.25), M5, 47,
            local_rot=R_hd @ rot_y(sx * 20.0),
        )

    # Iconic Wide-Brimmed Royal Amethyst-Indigo Gothic Alchemist Hat!
    # Broad expressive sculpted hat brim with gleaming brass edge trim
    sc.sculpt_ellipsoid(hp(0.0, 4.4, -0.2), (11.2, 1.35, 11.0), M1, 48, local_rot=R_hd @ rot_x(-8.0))
    sc.add_ring_torus(hp(0.0, 4.5, -0.2), 11.0, 0.58, M2, 48, rot_mat=R_hd @ rot_x(82.0), n_seg=24, n_sides=6)
    # Tall tapered slightly-bent gothic witch/alchemist hat crown!
    hat_pts = [
        hp(0.0, 4.8, -0.4),
        hp(-0.6, 8.6, -1.2),
        hp(-1.8, 12.0, -2.4),
        hp(-3.4, 13.6, -4.0),
    ]
    sc.add_spline_tube(
        hat_pts, [5.4, 3.9, 2.0, 0.55], [5.4, 3.8, 1.9, 0.52],
        mat_id=M1, part_id=49, relief=RELIEF_BROCADE, n_rings=10, n_sides=14,
    )
    # Brass hatband + bold front brass buckle + glowing blight-amethyst gem!
    sc.add_ring_torus(hp(-0.1, 5.6, -0.5), 5.35, 0.85, M2, 50, rot_mat=R_hd @ rot_x(84.0), n_seg=18, n_sides=6)
    sc.add_beveled_box(hp(0.0, 6.2, 4.9), (3.6, 3.0, 1.4), 0.4, M2, 50, rot_mat=R_hd)
    sc.add_faceted_gem(hp(0.0, 6.2, 5.7), (1.15, 1.35, 0.75), M6, 50, rot_mat=R_hd, n_sides=6)

    # 5. ARTICULATED ARMS + GIANT SMOKING BRASS PLAGUE CENSER STAFF (R) & VOLATILE ACID FLASK (L)!
    arm_sw = math.sin(ang) * (2.2 if is_move else 0.7)
    # Right Arm (sx=+1 -> holds Brass Plague Censer Staff) & Left Arm (sx=-1 -> holds Volatile Acid Flask)
    if col == 8:
        # ATK:8 — Swings giant Brass Plague Censer Staff HIGH OVERHEAD-RIGHT in clean open negative space (unobstructed!)
        r_sh, r_el, r_hd = tp(10.0, 11.2, 0.8), tp(14.8, 14.4, 2.0), tp(14.0, 15.2, 3.2)
        st_dir = tv((0.46, 0.87, 0.18))
        st_hook = tv((-0.82, 0.44, 0.36))
        f_boost, st_ring = 1.18, True

        l_sh, l_el, l_hd = tp(-10.0, 11.2, 0.6), tp(-15.2, 5.4, 2.8), tp(-13.4, 2.2, 7.6)
        fl_rot, fl_aura = R_t @ rot_z(24.0) @ rot_x(14.0), False
    elif col == 9:
        # ATK:9 — Flares cloak WIDE & raises BOTH blazing Acid Flask (L) & smoking Censer Staff (R) outward cleanly within bounds!
        r_sh, r_el, r_hd = tp(10.2, 11.8, 0.4), tp(15.2, 11.0, 1.2), tp(18.0, 10.4, 2.2)
        st_dir = tv((0.22, 0.96, 0.14))
        st_hook = tv((0.68, -0.18, 0.70))
        f_boost, st_ring = 1.24, False

        l_sh, l_el, l_hd = tp(-10.2, 11.8, 0.4), tp(-16.0, 13.0, 1.8), tp(-19.6, 13.4, 3.8)
        fl_rot, fl_aura = R_t @ rot_z(22.0) @ rot_x(-8.0), True
    elif col == 10:
        # ATK:10 — Forward sweeping alchemical arc-slash unleashing wide horizontal toxic lime & amethyst miasma wave!
        r_sh, r_el, r_hd = tp(10.0, 11.2, 1.4), tp(14.8, 8.6, 6.2), tp(13.2, 5.6, 10.6)
        st_dir = tv((0.36, 0.68, 0.64))
        st_hook = tv((-0.72, 0.56, -0.40))
        f_boost, st_ring = 1.30, False

        l_sh, l_el, l_hd = tp(-10.0, 11.2, 1.2), tp(-15.4, 8.2, 5.6), tp(-16.8, 5.8, 9.8)
        fl_rot, fl_aura = R_t @ rot_z(-36.0) @ rot_x(28.0), True
    elif col == 11:
        # ATK:11 — Deep hunched recoiling back-tank venting pose (arms pulled low-defensive against flanks!)
        r_sh, r_el, r_hd = tp(10.0, 10.2, 0.0), tp(13.8, 3.8, -2.6), tp(12.8, -2.0, 2.0)
        st_dir = tv((0.24, 0.90, -0.36))
        st_hook = tv((0.86, -0.24, 0.44))
        f_boost, st_ring = 1.12, False

        l_sh, l_el, l_hd = tp(-10.0, 10.2, 0.0), tp(-13.8, 3.8, -2.2), tp(-12.6, -1.8, 2.8)
        fl_rot, fl_aura = R_t @ rot_z(16.0) @ rot_x(18.0), False
    else:
        # Idle (0..3) & Move (4..7) — Commanding upright gothic plague alchemist silhouette with clear negative space!
        r_sh, r_el, r_hd = tp(10.0, 11.4, 0.2), tp(14.8, 6.4, -0.6 + arm_sw * 0.4), tp(16.2, 3.4 + bob * 0.2, 4.4 + arm_sw * 0.5)
        st_dir = tv((0.10, 0.98, 0.14))
        st_hook = tv((0.92, -0.10, 0.36))
        f_boost, st_ring = 1.05, False

        l_sh, l_el, l_hd = tp(-10.0, 11.4, 0.2), tp(-15.0, 6.6, -0.4 - arm_sw * 0.4), tp(-15.8, 4.4 + bob * 0.2, 5.4 - arm_sw * 0.5)
        fl_rot, fl_aura = R_t @ rot_z(14.0) @ rot_x(8.0), False

    # Sculpt both armored trench-coat sleeves & gauntleted hands
    for s_p, e_p, h_p, apid in ((r_sh, r_el, r_hd, 52), (l_sh, l_el, l_hd, 56)):
        sc.sculpt_capsule(s_p, e_p, 2.7, 2.35, M1, apid, relief=RELIEF_BROCADE)
        sc.sculpt_capsule(e_p, h_p, 2.35, 1.95, M1, apid + 1, relief=RELIEF_BROCADE)
        # Flared brass-trimmed gothic cuff & dark gloved hand
        cuff_p = tuple(np.asarray(e_p) * 0.24 + np.asarray(h_p) * 0.76)
        sc.sculpt_ellipsoid(cuff_p, (2.35, 2.35, 2.35), M2, apid + 2)
        sc.sculpt_ellipsoid(h_p, (2.1, 2.1, 2.1), M7, apid + 2)

    # Render Giant Smoking Brass Plague Censer Staff in Right Hand!
    _add_brass_censer_staff(sc, r_hd, st_dir, st_hook, part_base=60, fume_boost=f_boost, charge_ring=st_ring)
    # Render Oversized Volatile Acid Flask in Left Hand!
    fl_center = tuple(np.asarray(l_hd, dtype=np.float32) + np.array([0.0, 2.2, 1.2], dtype=np.float32))
    _add_volatile_acid_flask(sc, fl_center, fl_rot, part_base=70, scale=1.08 if col == 9 else 1.0, flare_aura=fl_aura)

    # 6. ATK:10 FORWARD SWEEPING ALCHEMICAL ARC-SLASH & HORIZONTAL TOXIC LIME + AMETHYST MIASMA WAVE!
    if col == 10:
        wave_c = tp(0.0, 1.8, 2.6)
        R_wave = R_t @ rot_x(86.0) @ rot_y(-10.0)
        # Wide horizontal toxic lime outer miasma crescent cleanly clear of torso!
        sc.add_ring_torus(
            wave_c, 19.2, 2.35, M5, 78,
            rot_mat=R_wave, arc_rad=math.pi * 0.86, start_rad=math.pi * 0.07, n_seg=24, n_sides=8,
        )
        # Swirling blight-amethyst inner miasma slash ribbon!
        sc.add_ring_torus(
            tp(0.0, 1.0, 1.0), 16.4, 1.65, M6, 79,
            rot_mat=R_wave, arc_rad=math.pi * 0.80, start_rad=math.pi * 0.10, n_seg=20, n_sides=6,
        )
        # Dynamic toxic crystal spray wisps trailing smoothly off both wave tips!
        for sx in (-1.0, 1.0):
            wp0 = tp(sx * 15.2, 2.4, 13.0)
            wp1 = tp(sx * 21.0, 5.2, 7.6)
            wp2 = tp(sx * 19.8, -0.2, 5.8)
            sc.sculpt_capsule(wp0, wp1, 1.60, 0.42, M5, 80)
            sc.sculpt_capsule(wp0, wp2, 1.20, 0.34, M6, 80)


# ==============================================================================
# BOSS E11: ANCIENT TREANT YGGDRAKON ("Thần Mộc Cổ Long Yggdrakon")
# Colossal ancient wood-dragon treant guardian forged of sculpted warm
# bronze-oak bark & golden moss armor, crowned with massive branching Golden
# Antler-Canopy Horns laced with glowing emerald leaves, a radiant amber-gold
# Worldtree heart crystal glowing inside its ribbed wooden chest, sweeping
# gnarled root-claw forelimbs wrapped in glowing emerald vines, and leafy
# draconic wing-fronds!
# ==============================================================================
E11_PALETTES = {
    M1: "oak_wood",     # Sculpted warm oak ancient gnarled bark trunk, ribbed chest, dragon head, root-claws & dragon tail
    M2: "bronze",       # Warm bronze-oak shoulder armor plates, knuckle bolsters, antler collar plates & tail scutes
    M3: "forest_leaf",  # Lush golden-moss mantle, rich leafy draconic wing-fronds, antler canopy foliage & mossy dragon beard
    M4: "solar_gold",   # Massive branching Golden Antler-Canopy Horns, gilded moss filigree, curved fangs & golden claws
    M5: "emerald",      # HDR Emissive #1: Radiant emerald canopy leaves, glowing vines wrapping root-claws & root shockwave
    M6: "gold_core",    # HDR Emissive #2: Blazing amber-gold Worldtree heart crystal, fierce dragon eyes & golden energy core
    M7: "obsidian",     # Deep hollow dark-bark chest cavity, recessed dragon brow eye-sockets & roaring maw for razor contrast!
}
E11_EMISSIVES = {
    M5: ((96, 248, 146), (26, 206, 94)),    # Saturated radiant emerald (NO white washout!)
    M6: ((255, 214, 86), (236, 148, 22)),   # Saturated amber gold
}


def _add_leafy_draconic_wing_frond(
    sc: ItemSculptBuilder,
    tp_fn: Callable[[float, float, float], tuple[float, float, float]],
    tv_fn: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    sx: float,
    root_l: tuple[float, float, float],
    arch_l: tuple[float, float, float],
    tip_l: tuple[float, float, float],
    part_base: int,
    n_fronds: int = 7,
    frond_len: float = 12.6,
    emerald_boost: float = 1.0,
) -> None:
    """Sculpt Yggdrakon's sweeping leafy draconic wing-fronds (gnarled bronze-oak spar + layered botanical fronds!)."""
    r_p = np.asarray(tp_fn(*root_l), dtype=np.float32)
    a_p = np.asarray(tp_fn(*arch_l), dtype=np.float32)
    t_p = np.asarray(tp_fn(*tip_l), dtype=np.float32)

    # Gnarled bronze-oak draconic wing-arm spar + glowing emerald vine twist!
    sc.add_spline_tube(
        [tuple(r_p), tuple(a_p), tuple(t_p)],
        [2.35, 1.85, 0.90], [1.95, 1.50, 0.72],
        mat_id=M1, part_id=part_base, relief=RELIEF_BARK, n_rings=10, n_sides=10,
    )
    sc.sculpt_capsule(tuple(r_p), tuple(a_p), 1.65, 1.25, M2, part_base + 1)
    # Golden wooden claw-thorn crowning the wing arch joint!
    sc.add_crystal_prism(tuple(a_p), tv_fn((sx * 0.42, 0.84, 0.34)), 4.6, 0.95, M4, part_base + 1, n_sides=5)

    P_arm, T_arm, _, _, _ = eval_catmull_rom([tuple(r_p), tuple(a_p), tuple(t_p)], n_fronds)
    down_w = np.asarray(tv_fn((sx * 0.18, -0.94, -0.26)), dtype=np.float32)
    down_w = down_w / max(1e-5, float(np.linalg.norm(down_w)))
    n_hint = np.asarray(tv_fn((0.0, 0.16, 0.98)), dtype=np.float32)
    z_out = np.asarray(tv_fn((0.0, 0.0, 1.0)), dtype=np.float32)
    x_side = np.asarray(tv_fn((sx, 0.0, 0.0)), dtype=np.float32)
    y_up = np.asarray(tv_fn((0.0, 1.0, 0.0)), dtype=np.float32)

    for fi in range(n_fronds):
        u = fi / max(1, n_fronds - 1)
        up_lift = max(0.0, u - 0.55) * 0.48
        f_dir = down_w * (1.0 - 0.54 * u) + T_arm[fi] * (0.18 + 0.52 * u) + x_side * (0.20 * u) + y_up * up_lift - z_out * 0.14
        f_dir = f_dir / max(1e-5, float(np.linalg.norm(f_dir)))
        flen_i = frond_len * (0.68 + 0.42 * math.sin(min(1.0, u * 1.08) * math.pi * 0.80))
        p0 = P_arm[fi]
        p_mid = p0 + f_dir * (flen_i * 0.54) + z_out * 0.65
        p_end = p0 + f_dir * flen_i - z_out * 0.55

        # Outer lush leafy dragon wing-frond (glowing radiant emerald on outer tips, deep forest leaf inside!)
        m_frond = M5 if fi >= n_fronds - 2 else M3
        sc._add_single_feather(
            p0, p_mid, p_end, 3.35 * (0.90 + 0.15 * (1.0 - abs(u - 0.52))),
            m_frond, part_base + 2 + (fi % 3), n_hint, relief=RELIEF_FEATHER_BARBS,
        )
        # Golden-amber central frond leaf-rib & radiant emerald tip accent!
        sc.sculpt_capsule(
            tuple(p0 + z_out * 0.55), tuple(p_mid + z_out * 0.45),
            0.52, 0.28, M4 if fi % 2 == 0 else M5, part_base + 5,
        )
        if fi >= 2:
            sc.sculpt_capsule(
                tuple(p_mid * 0.45 + p_end * 0.55), tuple(p_end),
                0.72 * emerald_boost, 0.24, M5 if fi % 2 == 1 else M6, part_base + 6,
            )
        # Upper bronze-oak & golden moss covert frond layer
        if fi < n_fronds - 1:
            c_len = flen_i * 0.52
            c_end = p0 + f_dir * c_len + z_out * 1.15
            c_mid = 0.5 * (p0 + c_end) + z_out * 0.55
            sc._add_single_feather(
                p0 + z_out * 0.65, c_mid, c_end,
                2.85, M3 if fi % 2 == 0 else M2, part_base + 7, n_hint, relief=RELIEF_FEATHER_BARBS,
            )


def _add_root_claw_forelimb(
    sc: ItemSculptBuilder,
    sh_p: tuple[float, float, float],
    el_p: tuple[float, float, float],
    wr_p: tuple[float, float, float],
    claw_fwd: tuple[float, float, float],
    claw_side: tuple[float, float, float],
    part_base: int,
    vine_glow: float = 1.0,
) -> tuple[float, float, float]:
    """Sculpt Yggdrakon's massive gnarled oak-bark root-claw forelimb helically wrapped in glowing emerald vines."""
    s = np.asarray(sh_p, dtype=np.float32)
    e = np.asarray(el_p, dtype=np.float32)
    w = np.asarray(wr_p, dtype=np.float32)
    cf = np.asarray(claw_fwd, dtype=np.float32)
    cf = cf / max(1e-5, float(np.linalg.norm(cf)))
    cs = np.asarray(claw_side, dtype=np.float32)
    cs = cs - cf * float(np.dot(cs, cf))
    cs = cs / max(1e-5, float(np.linalg.norm(cs)))
    cu = np.cross(cf, cs)
    cu = cu / max(1e-5, float(np.linalg.norm(cu)))

    # Massive gnarled oak-bark upper arm & club-thick root forearm!
    sc.sculpt_capsule(tuple(s), tuple(e), 3.4, 2.9, M1, part_base, relief=RELIEF_BARK)
    sc.sculpt_ellipsoid(tuple(e), (3.4, 3.4, 3.4), M2, part_base + 1, relief=RELIEF_BARK)
    sc.sculpt_capsule(tuple(e), tuple(w), 3.1, 3.8, M1, part_base + 1, relief=RELIEF_BARK)
    # Warm bronze-oak mossy forearm bracer ridge + mossy shoulder tuft
    mid_fa = e * 0.42 + w * 0.58 + cu * 1.6
    sc.sculpt_ellipsoid(tuple(mid_fa), (3.2, 2.4, 3.6), M2, part_base + 2, relief=RELIEF_BARK)
    sc.sculpt_ellipsoid(tuple(e + cu * 2.2), (2.8, 2.0, 2.6), M3, part_base + 2, relief=RELIEF_FEATHER_BARBS)

    # Helical Glowing Emerald Vines wrapping tightly around the gnarled wood-arm!
    P_arm, _, N_arm, B_arm, _ = eval_catmull_rom([tuple(s), tuple(e), tuple(w)], 12)
    v_pts = []
    for ki in range(12):
        u = ki / 11.0
        th = u * math.tau * 2.0
        r_v = 3.1 + 0.85 * u
        pk = P_arm[ki] + (math.cos(th) * r_v) * N_arm[ki] + (math.sin(th) * r_v) * B_arm[ki]
        v_pts.append((float(pk[0]), float(pk[1]), float(pk[2])))
    sc.add_spline_tube(v_pts, [0.78 * vine_glow, 0.85 * vine_glow, 0.92 * vine_glow], None, mat_id=M5, part_id=part_base + 3, n_rings=12, n_sides=6)

    # Massive 3-Taloned Gnarled Root-Claw Fist with Gleaming Golden-Amber Claw Tips!
    palm_c = w + cf * 1.4
    sc.sculpt_ellipsoid(tuple(palm_c), (3.8, 3.4, 3.6), M1, part_base + 4, relief=RELIEF_BARK)
    sc.sculpt_ellipsoid(tuple(palm_c + cu * 1.2), (2.4, 1.8, 2.4), M4, part_base + 4)
    for fi, s_off in enumerate((-1.0, 0.0, 1.0)):
        kn = palm_c + cs * (s_off * 2.4) + cf * 2.0
        mid_f = kn + cf * 3.0 - cu * 1.0 + cs * (s_off * 0.8)
        tip_f = mid_f + cf * 2.8 - cu * 2.2
        sc.sculpt_capsule(tuple(kn), tuple(mid_f), 1.28, 0.95, M1, part_base + 5, relief=RELIEF_BARK)
        sc.sculpt_capsule(tuple(mid_f), tuple(tip_f), 0.92, 0.25, M4, part_base + 5)
    # Opposable gnarled thumb claw
    th0 = palm_c - cs * 2.6 - cu * 1.2
    th1 = th0 + cf * 2.8 - cs * 1.0 - cu * 1.2
    sc.sculpt_capsule(tuple(th0), tuple(th1), 1.15, 0.28, M4, part_base + 5)

    return (float(palm_c[0]), float(palm_c[1]), float(palm_c[2]))


def _add_golden_antler_canopy(
    sc: ItemSculptBuilder,
    hp_fn: Callable[[float, float, float], tuple[float, float, float]],
    hv_fn: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    R_hd: np.ndarray,
    sx: float,
    part_base: int,
    canopy_flare: float = 1.0,
) -> None:
    """Sculpt one side of Yggdrakon's massive branching Golden Antler-Canopy Horns laced with glowing emerald leaves!"""
    # Primary sweeping golden antler beam curving wide & high
    a0 = hp_fn(sx * 3.2, 4.4, -0.4)
    a1 = hp_fn(sx * 7.8, 8.6, -2.0)
    a2 = hp_fn(sx * 12.6, 12.4, -3.4)
    a3 = hp_fn(sx * 15.0, 15.8 * canopy_flare, -2.6)
    sc.add_spline_tube(
        [a0, a1, a2, a3], [2.15, 1.65, 1.20, 0.42], None,
        mat_id=M4, part_id=part_base, relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=8,
    )
    # Warm bronze-oak bark collar at antler base
    sc.sculpt_ellipsoid(a0, (2.4, 2.2, 2.4), M2, part_base + 1, local_rot=R_hd)

    # 3 Distinct Upward-Sweeping Golden Branching Tines!
    tines = [
        (a1, hp_fn(sx * 6.2, 13.8 * canopy_flare, 1.2), 1.25),   # Inner brow crown tine
        (a2, hp_fn(sx * 10.6, 16.4 * canopy_flare, -0.6), 1.15), # Tall crown pinnacle tine
        (a2, hp_fn(sx * 16.8, 12.6, -5.6), 1.05),                # Outer swept dragon-antler tine
    ]
    for ti, (t_start, t_end, tr0) in enumerate(tines):
        t_mid = tuple(0.5 * (np.asarray(t_start) + np.asarray(t_end)) + np.asarray(hv_fn((sx * 0.4, 1.0, 0.2)), dtype=np.float32))
        sc.add_spline_tube([t_start, t_mid, t_end], [tr0, tr0 * 0.72, 0.28], None, mat_id=M4, part_id=part_base + 2, n_rings=7, n_sides=6)

        # Lush Forest Leaves & Radiant Glowing Emerald Canopy Leaves lacing every golden antler fork!
        sc.sculpt_ellipsoid(t_mid, (2.35, 1.75, 2.05), M3, part_base + 3, local_rot=R_hd, relief=RELIEF_FEATHER_BARBS)
        sc.add_crystal_prism(
            t_mid, hv_fn((sx * (0.25 + 0.2 * ti), 0.85, 0.35)),
            3.6 * canopy_flare, 0.92, M5, part_base + 4, n_sides=5, tip_frac=0.52,
        )
        if ti < 2:
            # Radiant glowing emerald & amber-gold canopy buds sparkling along tines!
            sc.sculpt_ellipsoid(t_end, (1.28, 1.28, 1.28), M5 if ti == 0 else M6, part_base + 4, local_rot=R_hd)

    # Canopy leaf tuft nestled along outer antler elbow
    sc.sculpt_ellipsoid(a2, (2.6, 1.9, 2.3), M3, part_base + 3, local_rot=R_hd, relief=RELIEF_FEATHER_BARBS)
    sc.add_crystal_prism(a2, hv_fn((sx * 0.70, 0.65, 0.30)), 3.8, 0.88, M5, part_base + 4, n_sides=5)


def build_e11_yggdrakon(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (0.95 if mode == "idle" else 0.85)
    if is_act:
        bob = {8: 1.0, 9: 0.8, 10: -4.8, 11: 1.4}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 10.0
        yaw_deg = math.sin(ang) * 4.5
    elif is_act:
        if col == 8:
            pitch_deg = -6.0   # Lifts both massive clawed wood-arms high overhead gathering energy!
        elif col == 9:
            pitch_deg = -5.0   # Spreads root-claws & wing-fronds wide with blazing amber chest core!
        elif col == 10:
            pitch_deg = 18.0   # Thunderous crouching twin-fist ground-shatter slam!
        else:
            pitch_deg = -14.0  # Roaring upward canopy flare recovery!

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    waist_y = 20.5 + bob * 0.72

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(waist_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # 1. GNARLED ANCIENT ROOT-PILLAR LEGS, ANCHORING ROOTS & WOOD-DRAGON TAIL (Y = 3 .. 20)
    for sx in (-1.0, 1.0):
        lpid = 10 if sx < 0 else 14
        stride = math.sin(ang + (0.0 if sx < 0 else math.pi)) * (2.4 if is_move else 0.5)
        crouch_y = 3.2 if col == 10 else 0.0
        hip = tp(sx * 5.6, -1.6, 0.0)
        knee = tp(sx * 6.8, -8.2 + crouch_y * 0.6, 2.8 + stride * 0.5 + (3.2 if col == 10 else 0.0))
        foot = (sx * 7.6, 4.2, -0.4 + stride - (2.0 if is_move else 0.0))
        sc.sculpt_capsule(hip, knee, 3.6, 3.0, M1, lpid, relief=RELIEF_BARK)
        sc.sculpt_ellipsoid(knee, (3.4, 3.2, 3.4), M2, lpid + 1, relief=RELIEF_BARK)
        sc.sculpt_capsule(knee, foot, 3.0, 3.5, M1, lpid + 1, relief=RELIEF_BARK)
        # Glowing emerald root-vine hugging leg
        sc.add_spline_tube(
            [hip, (knee[0] + sx * 1.4, knee[1], knee[2] + 2.0), (foot[0], foot[1] + 1.4, foot[2] + 2.6)],
            [0.72, 0.80, 0.68], None, mat_id=M5, part_id=lpid + 2, n_rings=8, n_sides=6,
        )
        # 3 Splayed Gnarled Root-Toes anchoring firmly into the ground
        for rx_o, rz_o in ((-2.4, 3.4), (0.0, 4.4), (2.4, 3.0)):
            rtip = (foot[0] + rx_o, 2.8, foot[2] + rz_o)
            sc.sculpt_capsule(foot, rtip, 1.45, 0.45, M1, lpid + 3, relief=RELIEF_BARK)
            sc.sculpt_capsule((foot[0] + rx_o * 0.7, 3.2, foot[2] + rz_o * 0.7), rtip, 0.72, 0.25, M4, lpid + 3)

    # Sweeping Armored Wood-Dragon Tail curling back-right with leafy emerald crest!
    t_sw = math.sin(ang) * 2.0 if not is_act else (2.0 if col == 11 else -1.6)
    tail_pts = [
        tp(0.0, -5.2, -5.0),
        tp(4.6 + t_sw * 0.3, -9.0, -10.2),
        tp(10.6 + t_sw * 0.5, -9.8, -13.2),
        tp(14.2 + t_sw * 0.7, -4.6, -11.6),
    ]
    sc.add_lofted_shell(
        tail_pts,
        lambda vt, th: (max(1.2, 4.4 * (1.0 - 0.62 * vt)), max(1.1, 4.0 * (1.0 - 0.60 * vt))),
        M1, 18, relief=RELIEF_BARK, n_rings=12, n_sides=12, axis_mode="frenet",
    )
    # Leafy emerald & golden tail crest fin at tail tip!
    t_tip = np.asarray(tail_pts[-1], dtype=np.float32)
    sc.add_crystal_cluster(
        tuple(t_tip),
        [
            ((0.0, 0.5, 0.0), (0.35, 0.88, -0.30), 5.6, 1.25),
            ((0.8, 0.0, -0.4), (0.76, 0.54, -0.36), 4.4, 0.98),
            ((-0.8, 0.2, 0.4), (-0.52, 0.78, 0.34), 4.2, 0.92),
        ],
        M3, M5, 19,
    )

    # 2. COLOSSAL RIBBED ANCIENT WOODEN CHEST, BRONZE-OAK MOSS ARMOR & BLAZING AMBER-GOLD WORLDTREE HEART!
    sc.add_lofted_shell(
        [tp(0.0, -6.2, -0.6), tp(0.0, 2.8, 0.8), tp(0.0, 12.6, 0.2)],
        lambda vt, th: (
            7.8 + 4.8 * math.sin(vt * math.pi * 0.78),
            7.0 + 3.2 * math.sin(vt * math.pi * 0.76),
        ),
        M1, 20, relief=RELIEF_BARK, n_rings=12, n_sides=18, rot_mat=R_t,
    )
    # Warm bronze-oak shoulder bastion armor + lush golden-moss mantles draping shoulders!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 11.4, 10.6, 0.0), (7.6, 7.2, 9.2), 1.4, M2, 21,
            rot_mat=R_t @ rot_z(-sx * 24.0), relief=RELIEF_BARK, top_scale=0.78,
        )
        # Lush golden-moss & emerald shoulder canopy tufts!
        sc.sculpt_ellipsoid(tp(sx * 11.8, 13.8, 0.6), (4.6, 2.6, 4.8), M3, 22, local_rot=R_t @ rot_z(-sx * 20.0), relief=RELIEF_FEATHER_BARBS)
        sc.add_crystal_prism(tp(sx * 13.2, 14.4, -0.6), tv((sx * 0.62, 0.74, -0.26)), 4.8, 1.08, M4, 22, n_sides=5)
        sc.add_crystal_prism(tp(sx * 11.8, 15.0, 1.4), tv((sx * 0.45, 0.84, 0.30)), 3.8, 0.88, M5, 22, n_sides=5)

    # Dorsal ancient bark spine ridge & glowing amber sap seams down back (-Z)
    for dy, dz in ((9.2, -7.8), (3.8, -9.2), (-1.8, -8.4)):
        sc.add_crystal_prism(tp(0.0, dy, dz), tv((0.0, 0.44, -0.90)), 4.8, 1.35, M2, 23, n_sides=5)
        sc.sculpt_ellipsoid(tp(0.0, dy - 1.2, dz - 0.6), (1.35, 1.65, 1.05), M6, 23, local_rot=R_t)

    # DEEP HOLLOW WOODEN CHEST CAVITY + 4 CURVED OAK RIBS + RADIANT AMBER-GOLD WORLDTREE HEART CRYSTAL!
    sc.sculpt_ellipsoid(tp(0.0, 4.4, 8.2), (7.0, 7.6, 2.6), M7, 24, local_rot=R_t)
    heart_boost = 1.38 if col == 9 else (1.18 if col in (8, 10, 11) else 1.0 + 0.08 * math.sin(ang))
    sc.add_faceted_gem(tp(0.0, 4.6, 10.4), (3.6 * heart_boost, 4.8 * heart_boost, 2.2), M6, 25, rot_mat=R_t, n_sides=6)
    sc.add_ring_torus(tp(0.0, 4.6, 10.0), 4.8 * heart_boost, 0.72, M5, 25, rot_mat=R_t, n_seg=18, n_sides=6)
    # 3 Sculpted curving oak-bark chest ribs framing the blazing Worldtree Heart!
    for ri, ry in enumerate((8.4, 4.6, 0.8)):
        for sx in (-1.0, 1.0):
            rb0 = tp(sx * 9.8, ry + 1.0, 4.2)
            rb1 = tp(sx * 6.4, ry + 0.4, 10.4)
            rb2 = tp(sx * 3.0, ry - 0.4, 11.2)
            sc.add_spline_tube([rb0, rb1, rb2], [1.60, 1.25, 0.78], None, mat_id=M1, part_id=26 + ri, relief=RELIEF_BARK, n_rings=7, n_sides=6)
            sc.sculpt_ellipsoid(rb2, (0.95, 0.95, 0.95), M2, 26 + ri)
            if col == 9:
                # ATK:9 — Blazing golden-emerald forest energy arcs radiating from the wide-open heart core!
                sc.sculpt_capsule(
                    tp(sx * 3.6, ry + 0.2, 11.4),
                    tp(sx * 11.2, ry + 3.2, 10.6),
                    0.85, 0.28, M6 if ri % 2 == 0 else M5, 29,
                )

    # 3. FIERCE ANCIENT WOOD-DRAGON HEAD & MASSIVE BRANCHING GOLDEN ANTLER-CANOPY HORNS!
    hd_pitch = -24.0 if col == 11 else (-8.0 if col == 8 else (16.0 if col == 10 else 6.0))
    jaw_open = 52.0 if col == 11 else (36.0 if col in (9, 10) else (22.0 if col == 8 else 16.0 + 4.0 * max(0.0, math.sin(ang))))
    canopy_fl = 1.12 if col in (8, 11) else 1.0

    R_hd = R_t @ rot_x(hd_pitch)
    hc = np.asarray(tp(0.0, 15.8, 2.2), dtype=np.float32)

    def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = hc + R_hd @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def hv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_hd @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Sculpted Ancient Oak-Bark Wood-Dragon Cranium & Elongated Armored Snout
    sc.add_beveled_box(hp(0.0, 1.4, 0.0), (10.2, 6.6, 8.8), 1.3, M1, 32, rot_mat=R_hd, relief=RELIEF_BARK, top_scale=0.86)
    sc.add_beveled_box(hp(0.0, 2.2, 4.8), (7.2, 3.6, 7.6), 0.9, M1, 33, rot_mat=R_hd @ rot_x(6.0), relief=RELIEF_BARK, top_scale=0.74)
    # Bronze-gold carved forehead Worldtree crest & snout horn spur
    sc.add_faceted_gem(hp(0.0, 4.6, 2.8), (1.75, 2.25, 1.25), M6, 33, rot_mat=R_hd, n_sides=6)
    sc.add_crystal_prism(hp(0.0, 3.6, 7.8), hv((0.0, 0.65, 0.76)), 3.2, 0.85, M4, 33, n_sides=5)

    # Deep Dark Recessed Eye Sockets + Armored Bronze-Gold Brow + BLAZING AMBER-GOLD DRAGON EYES!
    sc.add_beveled_box(hp(0.0, 2.0, 4.2), (10.2, 3.4, 3.6), 0.6, M7, 34, rot_mat=R_hd)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(hp(sx * 3.8, 2.1, 4.3), (2.75, 2.05, 2.3), M7, 34, local_rot=R_hd)
        sc.add_beveled_box(hp(sx * 4.0, 4.0, 3.0), (3.8, 1.40, 4.8), 0.45, M4, 34, rot_mat=R_hd @ rot_z(-sx * 22.0))
        # Fierce Blazing Amber-Gold Wood-Dragon Slit Eyes popping crisply in Front Y0!
        sc.sculpt_ellipsoid(
            hp(sx * 3.8, 2.1, 5.5), (2.45, 1.42, 1.70), M6, 35,
            local_rot=R_hd @ rot_z(-sx * 20.0) @ rot_y(sx * 16.0),
        )
        # Leafy mossy cheek fronds framing the ancient dragon face
        sc.add_crystal_prism(hp(sx * 5.0, 0.2, 0.4), hv((sx * 0.84, -0.18, -0.50)), 4.8, 1.15, M3, 36, n_sides=5)

    # Deep Recessed Roaring Wooden Maw + Articulated Lower Jaw + Golden Fangs + Mossy Dragon Beard!
    sc.sculpt_ellipsoid(hp(0.0, -1.2 if jaw_open > 30.0 else -0.2, 4.2), (5.0, 4.4 if jaw_open > 30.0 else 2.8, 4.2), M7, 37, local_rot=R_hd)
    R_jaw = R_hd @ rot_x(jaw_open)
    jh = np.asarray(hp(0.0, -0.8, 0.6), dtype=np.float32)

    def jp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = jh + R_jaw @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    sc.add_beveled_box(jp(0.0, -1.7, 4.2), (6.6, 2.5, 7.0), 0.8, M1, 38, rot_mat=R_jaw, relief=RELIEF_BARK, top_scale=0.80)
    # Lush mossy treant beard fronds flowing under dragon chin
    sc.add_crystal_prism(jp(0.0, -2.6, 6.2), tuple(R_jaw @ np.array([0.0, -0.82, 0.56], dtype=np.float32)), 4.6, 1.35, M3, 38, n_sides=5)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(hp(sx * 2.4, 0.8, 7.0), hp(sx * 2.2, -1.6, 7.5), 0.80, 0.22, M4, 39)
        sc.sculpt_capsule(jp(sx * 2.0, -0.2, 6.4), jp(sx * 1.9, 1.7, 6.9), 0.72, 0.22, M4, 39)
    if jaw_open >= 32.0:
        sc.sculpt_ellipsoid(hp(0.0, -1.4, 5.4), (2.6 if col == 11 else 2.2, 2.4 if col == 11 else 2.0, 2.4), M5 if col == 11 else M6, 39, local_rot=R_hd)

    # MASSIVE BRANCHING GOLDEN ANTLER-CANOPY HORNS LACED WITH GLOWING EMERALD LEAVES!
    for sx in (-1.0, 1.0):
        _add_golden_antler_canopy(sc, hp, hv, R_hd, sx, part_base=40 if sx < 0 else 46, canopy_flare=canopy_fl)

    # 4. LEAFY DRACONIC WING-FRONDS SPROUTING BEHIND SHOULDERS!
    for sx in (-1.0, 1.0):
        wpid = 52 if sx < 0 else 62
        if mode == "idle":
            fl = math.sin(ang) * 1.4
            r_l, a_l, t_l = (sx * 6.8, 10.2, -3.2), (sx * 15.6, 18.2 + fl * 0.4, -5.8), (sx * 22.8, 21.8 + fl * 0.6, -7.8)
            f_len, e_boost = 12.0, 1.05
        elif is_move:
            fl = math.sin(ang) * 1.6
            r_l, a_l, t_l = (sx * 6.8, 10.0, -3.6), (sx * 14.4, 17.6 + fl * 0.4, -7.8), (sx * 21.0, 20.8 + fl * 0.6, -10.8)
            f_len, e_boost = 11.8, 1.12
        elif col == 8:
            # ATK:8 — Wing-fronds angle upward cupping the overhead antler energy orb!
            r_l, a_l, t_l = (sx * 6.8, 10.6, -3.0), (sx * 14.8, 19.8, -4.6), (sx * 20.8, 25.0, -5.2)
            f_len, e_boost = 12.2, 1.28
        elif col == 9:
            # ATK:9 — Leafy draconic wing-fronds SPREAD WIDE OPEN with blazing emerald tips!
            r_l, a_l, t_l = (sx * 6.8, 10.4, -2.8), (sx * 16.4, 18.6, -4.0), (sx * 23.6, 21.8, -4.6)
            f_len, e_boost = 12.4, 1.44
        elif col == 10:
            # ATK:10 — Wings swept high-back above crouching ground-shatter slam!
            r_l, a_l, t_l = (sx * 6.8, 10.2, -3.4), (sx * 15.6, 19.4, -7.6), (sx * 22.2, 23.2, -10.2)
            f_len, e_boost = 12.0, 1.38
        else:
            # ATK:11 — Roaring upward canopy flare: wing-fronds arched dramatically high!
            r_l, a_l, t_l = (sx * 6.8, 10.6, -3.0), (sx * 15.8, 20.6, -4.6), (sx * 22.4, 24.8, -5.8)
            f_len, e_boost = 12.2, 1.40

        _add_leafy_draconic_wing_frond(
            sc, tp, tv, sx, r_l, a_l, t_l, wpid,
            n_fronds=7, frond_len=f_len, emerald_boost=e_boost,
        )

    # 5. SWEEPING GNARLED ROOT-CLAW FORELIMBS WRAPPED IN GLOWING EMERALD VINES!
    arm_sw = math.sin(ang) * (2.2 if is_move else 0.7)
    for sx in (-1.0, 1.0):
        apid = 72 if sx < 0 else 80
        if col == 8:
            # ATK:8 — LIFTS BOTH MASSIVE CLAWED WOOD-ARMS HIGH OVERHEAD gathering emerald-gold forest energy between antlers!
            sh_p = tp(sx * 11.0, 10.4, 0.8)
            el_p = tp(sx * 15.6, 17.8, 3.2)
            wr_p = tp(sx * 10.4, 24.8, 5.4)
            cf_v = tv((-sx * 0.72, 0.52, 0.46))
            cs_v = tv((0.0, 0.62, -0.78))
            v_glow = 1.35
        elif col == 9:
            # ATK:9 — SPREADS GNARLED ROOT-CLAWS WIDE OPEN!
            sh_p = tp(sx * 11.0, 10.4, 0.4)
            el_p = tp(sx * 17.6, 8.8, 1.6)
            wr_p = tp(sx * 22.4, 7.6, 4.2)
            cf_v = tv((sx * 0.86, 0.16, 0.48))
            cs_v = tv((0.0, 0.94, -0.34))
            v_glow = 1.42
        elif col == 10:
            # ATK:10 — THUNDEROUS CROUCHING TWIN-FIST GROUND-SHATTER SLAM!
            sh_p = tp(sx * 10.6, 9.6, 2.2)
            el_p = tp(sx * 14.6, 0.8, 6.2)
            wr_p = (sx * 10.4, 7.0, 11.4)
            cf_v = (0.0, -0.82, 0.56)
            cs_v = (sx, 0.0, 0.0)
            v_glow = 1.45
        elif col == 11:
            # ATK:11 — Roaring upward canopy flare recovery: clawed arms thrown heroically outward-upward in roaring stance!
            sh_p = tp(sx * 11.0, 10.2, 0.2)
            el_p = tp(sx * 16.6, 6.4, -2.6)
            wr_p = tp(sx * 19.6, 12.6, 2.2)
            cf_v = tv((sx * 0.44, 0.82, 0.36))
            cs_v = tv((sx * 0.72, -0.52, 0.45))
            v_glow = 1.35
        else:
            # Idle (0..3) & Move (4..7) — Commanding gnarled guardian stance!
            sh_p = tp(sx * 11.0, 10.2, 0.4)
            el_p = tp(sx * 16.0, 3.8, -0.4 + sx * arm_sw * 0.4)
            wr_p = tp(sx * 16.8, -2.2 + bob * 0.3, 5.4 + sx * arm_sw * 0.5)
            cf_v = tv((-sx * 0.18, -0.58, 0.80))
            cs_v = tv((sx * 0.92, 0.14, 0.36))
            v_glow = 1.05

        _add_root_claw_forelimb(sc, sh_p, el_p, wr_p, cf_v, cs_v, apid, vine_glow=v_glow)

    # 6. SIGNATURE DRAMATIC FRONT ATK:8..11 FOREST ENERGY ORB, BASE ROOT-SHOCKWAVE & CANOPY FLARE!
    if col == 8:
        # Radiant emerald-gold forest energy orb & rune rings gathered cleanly BETWEEN towering golden antlers!
        orb_c = tp(0.0, 27.6, 5.2)
        sc.sculpt_ellipsoid(orb_c, (3.4, 3.4, 3.4), M6, 88, local_rot=R_t)
        sc.add_ring_torus(orb_c, 5.6, 0.82, M5, 88, rot_mat=R_t @ rot_x(26.0) @ rot_z(18.0), n_seg=18, n_sides=6)
        sc.add_ring_torus(orb_c, 4.2, 0.62, M6, 88, rot_mat=R_t @ rot_x(-34.0) @ rot_y(28.0), n_seg=16, n_sides=6)
        for sx in (-1.0, 1.0):
            sc.sculpt_capsule(tp(sx * 9.8, 25.4, 5.6), orb_c, 0.85, 0.42, M5, 89)
    elif col == 10:
        # WIDE GLOWING EMERALD-GOLD ROOT SHOCKWAVE & ERUPTING ROOT SPIKES CLEANLY ACROSS THE BASE!
        sc.add_ring_torus(
            (0.0, 4.4, 4.0), 19.6, 1.95, M5, 90,
            rot_mat=rot_x(90.0), arc_rad=math.pi * 1.10, start_rad=-0.05 * math.pi, n_seg=24, n_sides=8,
        )
        sc.add_ring_torus(
            (0.0, 5.0, 3.4), 15.8, 1.35, M6, 91,
            rot_mat=rot_x(90.0), arc_rad=math.pi * 1.00, start_rad=0.0, n_seg=20, n_sides=6,
        )
        # Jagged glowing emerald & golden root spikes erupting upward around the twin-fist slam arc!
        for k, (rx, rz, h_s, mat_s) in enumerate((
            (-19.2, 8.2, 7.6, M5), (-14.2, 13.6, 8.4, M6), (-5.2, 15.8, 6.8, M5),
            (5.2, 15.8, 6.8, M5), (14.2, 13.6, 8.4, M6), (19.2, 8.2, 7.6, M5),
        )):
            d_sp = (rx * 0.025, 0.90, 0.36)
            sc.add_crystal_prism((rx, 3.6, rz), d_sp, h_s, 1.18, mat_s, 92, n_sides=5, tip_frac=0.48)
    elif col == 11:
        # Ascending emerald-gold canopy flare spirals & blazing roar aura rising cleanly around Yggdrakon!
        sc.add_ring_torus((0.0, 4.8, 0.0), 13.8, 0.92, M5, 93, rot_mat=rot_x(90.0), n_seg=22, n_sides=6)
        sc.add_ring_torus((0.0, 6.0, 0.0), 10.4, 0.68, M6, 93, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
        for sx in (-1.0, 1.0):
            sp_pts = [
                (sx * 13.4, 6.8, 4.0),
                (sx * 18.0, 21.0, 2.4),
                (sx * 14.8, 36.5, -0.6),
            ]
            sc.add_spline_tube(sp_pts, [1.25, 1.65, 0.52], None, mat_id=M5 if sx < 0 else M6, part_id=94, n_rings=10, n_sides=6)
        # Blazing golden-emerald canopy roar plume venting skyward from open jaws!
        sc.add_crystal_prism(hp(0.0, -0.8, 6.8), hv((0.0, 0.72, 0.68)), 7.2, 1.45, M6, 94, n_sides=5)


# ==============================================================================
# BESPOKE PROJECTILES (6x8 of 48x48, crisp 3/4 profile, 0 border clips!)
# ==============================================================================
def build_proj_s18_plague_flask(sc: ItemSculptBuilder, col: int) -> None:
    """3/4 profile tumbling brass-caged toxic lime alchemical grenade flask trailing glowing venom droplets!"""
    tumble = col * 60.0
    R_pose = rot_z(-24.0 + math.sin(math.radians(tumble)) * 18.0) @ rot_y(46.0 + tumble * 0.5) @ rot_x(20.0)
    R_ring = rot_z(-24.0) @ rot_y(52.0) @ rot_z(tumble)

    # Bulbous boiling toxic lime grenade flask core + blown-glass upper neck
    sc.sculpt_ellipsoid((0.0, -1.2, 0.0), (7.6, 7.8, 7.6), M5, 1, local_rot=R_pose, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid(tuple(R_pose @ np.array([0.0, 4.4, 0.0], dtype=np.float32)), (4.8, 3.8, 4.8), M4, 2, local_rot=R_pose)
    sc.sculpt_capsule(
        tuple(R_pose @ np.array([0.0, 5.6, 0.0], dtype=np.float32)),
        tuple(R_pose @ np.array([0.0, 10.6, 0.0], dtype=np.float32)),
        2.9, 2.5, M4, 2,
    )
    # Ornate riveted brass containment cage rings + collar lip + fuse stopper!
    sc.add_ring_torus((0.0, -1.0, 0.0), 8.0, 1.15, M2, 3, rot_mat=R_pose @ rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, -1.0, 0.0), 7.9, 1.05, M2, 3, rot_mat=R_pose, n_seg=18, n_sides=6)
    sc.add_ring_torus(tuple(R_pose @ np.array([0.0, 10.2, 0.0], dtype=np.float32)), 3.3, 0.95, M2, 4, rot_mat=R_pose @ rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule(
        tuple(R_pose @ np.array([0.0, 10.4, 0.0], dtype=np.float32)),
        tuple(R_pose @ np.array([0.0, 13.0, 0.0], dtype=np.float32)),
        2.1, 2.4, M7, 4, flat_caps=True,
    )

    # Trailing glowing toxic lime & blight amethyst venom droplets + swirling fume ring!
    sc.add_ring_torus((0.0, 0.0, 0.0), 11.4, 1.05, M6, 5, rot_mat=R_ring @ rot_x(28.0), n_seg=18, n_sides=6)
    for k in range(4):
        ka = math.radians(tumble + k * 90.0)
        dp = np.array([math.cos(ka) * 11.6, math.sin(ka) * 10.2 - 1.5, math.sin(ka * 2.0) * 4.0], dtype=np.float32)
        sc.sculpt_ellipsoid(tuple(dp), (1.9, 1.9, 1.9), M5 if k % 2 == 0 else M6, 6)


def build_proj_e11_worldtree_thorn(sc: ItemSculptBuilder, col: int) -> None:
    """3/4 profile gilded emerald-thorned Worldtree amber spear-seed!"""
    spin = col * 60.0
    R_pose = rot_z(-26.0) @ rot_y(58.0) @ rot_x(16.0)
    R_spin = R_pose @ rot_z(spin)

    p_tail = R_pose @ np.array([0.0, 0.0, -13.6], dtype=np.float32)
    p_mid = R_pose @ np.array([0.0, 0.0, -1.6], dtype=np.float32)
    d_fwd = R_pose @ np.array([0.0, 0.0, 1.0], dtype=np.float32)

    # Sculpted ancient oak-bark & golden thorn seed body
    sc.add_crystal_prism(tuple(p_tail), tuple(d_fwd), 26.8, 3.6, M1, 1, n_sides=6, tip_frac=0.52)
    # Radiant glowing amber-gold Worldtree spear-seed core & razor spearhead!
    sc.add_crystal_prism(tuple(p_mid), tuple(d_fwd), 16.0, 2.75, M6, 2, n_sides=6, tip_frac=0.66)
    # Gilded bronze-gold collar & 3 swept glowing emerald thorn-leaf fins!
    sc.add_ring_torus(tuple(R_pose @ np.array([0.0, 0.0, -2.8], dtype=np.float32)), 3.9, 1.08, M4, 3, rot_mat=R_spin, n_seg=14, n_sides=6)
    for k in range(3):
        a = math.radians(spin * 0.5 + k * 120.0)
        b0 = R_pose @ np.array([math.cos(a) * 2.8, math.sin(a) * 2.8, -1.4], dtype=np.float32)
        bd = R_pose @ np.array([math.cos(a) * 0.54, math.sin(a) * 0.54, -0.84], dtype=np.float32)
        sc.add_crystal_prism(tuple(b0), tuple(bd), 7.2, 1.40, M5 if k != 1 else M4, 4, n_sides=4)

    # Spinning radiant emerald vine ring & trailing golden spore ring!
    sc.add_ring_torus((0.0, 0.0, 0.0), 7.8, 1.02, M5, 5, rot_mat=R_spin @ rot_x(24.0), n_seg=18, n_sides=6)
    sc.add_ring_torus(
        tuple(R_pose @ np.array([0.0, 0.0, -7.0], dtype=np.float32)),
        5.5, 0.85, M6, 6, rot_mat=R_pose @ rot_z(-spin) @ rot_y(24.0), n_seg=16, n_sides=6,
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


def run_batch_05() -> None:
    t0 = time.perf_counter()
    print("[Batch 05] Baking S18 Plague Alchemist Morbus (12x24 of 112x112)...")
    s18_base_scale = 1.72
    s18_alb, s18_nrm, s18_emi = bake_single_boss_trio(
        "boss_s18_plague_alchemist_morbus",
        build_s18_morbus,
        S18_PALETTES,
        S18_EMISSIVES,
        spec_mats={M2, M3, M4},
        frame_px=112,
        base_scale=s18_base_scale,
    )
    c18, h18, m18, fc18 = _measure_sheet_metrics(s18_alb, 12, 24, 112)
    eff18, pop18 = _verify_zero_scale_pop(
        "boss_s18_plague_alchemist_morbus", build_s18_morbus, S18_PALETTES, S18_EMISSIVES, {M2, M3, M4}, 112, s18_base_scale
    )
    print(f"  -> S18 baked in {time.perf_counter() - t0:.2f}s (clips={c18}, scale_pop_cells={pop18}, eff_scale={eff18:.3f}, band0 H-fill={h18:.1f}%, max-span fill={m18:.1f}%, front W/H={fc18})")
    assert c18 == 0, f"S18 clipped {c18} cells!"
    assert pop18 == 0, f"S18 had {pop18} scale-pop cells!"

    t1 = time.perf_counter()
    print("[Batch 05] Baking E11 Ancient Treant Yggdrakon (12x24 of 112x112)...")
    e11_base_scale = 1.50
    e11_alb, e11_nrm, e11_emi = bake_single_boss_trio(
        "boss_e11_ancient_treant_yggdrakon",
        build_e11_yggdrakon,
        E11_PALETTES,
        E11_EMISSIVES,
        spec_mats={M2, M4, M6},
        frame_px=112,
        base_scale=e11_base_scale,
    )
    c11, h11, m11, fc11 = _measure_sheet_metrics(e11_alb, 12, 24, 112)
    eff11, pop11 = _verify_zero_scale_pop(
        "boss_e11_ancient_treant_yggdrakon", build_e11_yggdrakon, E11_PALETTES, E11_EMISSIVES, {M2, M4, M6}, 112, e11_base_scale
    )
    print(f"  -> E11 baked in {time.perf_counter() - t1:.2f}s (clips={c11}, scale_pop_cells={pop11}, eff_scale={eff11:.3f}, band0 H-fill={h11:.1f}%, max-span fill={m11:.1f}%, front W/H={fc11})")
    assert c11 == 0, f"E11 clipped {c11} cells!"
    assert pop11 == 0, f"E11 had {pop11} scale-pop cells!"

    print("[Batch 05] Baking bespoke projectiles (6x8 of 48x48) & bespoke sigils (128x128)...")
    p_s18 = bake_boss_projectile_trio(
        "vfx_boss_s18_plague_flask",
        build_proj_s18_plague_flask,
        S18_PALETTES,
        S18_EMISSIVES,
        spec_mats={M2, M4},
    )
    p_e11 = bake_boss_projectile_trio(
        "vfx_boss_e11_worldtree_thorn",
        build_proj_e11_worldtree_thorn,
        E11_PALETTES,
        E11_EMISSIVES,
        spec_mats={M2, M4, M6},
    )
    cp18, _, _, _ = _measure_sheet_metrics(Image.open(p_s18).convert("RGBA"), 6, 8, 48)
    cp11, _, _, _ = _measure_sheet_metrics(Image.open(p_e11).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectiles verified: S18 clips={cp18}, E11 clips={cp11}")
    assert cp18 == 0 and cp11 == 0, f"Projectile border clip! S18={cp18}, E11={cp11}"

    sig_s18 = bake_boss_sigil_png(
        "sigil_s18.png",
        primary_rgb=(82, 238, 66),
        secondary_rgb=(188, 78, 245),
        n_points=6,
        gear_notches=12,
        sigil_style="bio_plague_sigil",
    )
    sig_e11 = bake_boss_sigil_png(
        "sigil_e11.png",
        primary_rgb=(68, 232, 134),
        secondary_rgb=(248, 204, 72),
        n_points=8,
        gear_notches=12,
        sigil_style="worldtree_root_sigil",
    )

    board_p = render_boss_batch_turnaround_board(
        5,
        [
            ("boss_s18_plague_alchemist_morbus", "S18 Đại Giả Kim Dịch Hạch Morbus", 112, s18_alb, s18_nrm, s18_emi, p_s18, sig_s18),
            ("boss_e11_ancient_treant_yggdrakon", "E11 Thần Mộc Cổ Long Yggdrakon", 112, e11_alb, e11_nrm, e11_emi, p_e11, sig_e11),
        ],
    )
    print(f"[Batch 05] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_05()
