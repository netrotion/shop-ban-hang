"""Batch 04 Expansion Boss Baker (S17 Magma Hydra Pyroth & E10 Cinder Phoenix Solenne).

Bakes:
  - assets/creatures/boss_s17_magma_hydra_pyroth_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/creatures/boss_e10_cinder_phoenix_solenne_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_s17_magma_fang_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/vfx_boss_e10_phoenix_plume_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_s17.png & sigil_e10.png (128x128)
  - exports/turnaround_boss_batch_04.png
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
    RELIEF_BONE_VEIN,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_NONE,
    RELIEF_SCALES,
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
from lib_boss_sculptor import eval_catmull_rom

M7 = 7  # Deep obsidian recessed shadow slot (hydra maws / eye sockets / phoenix raptor eye-mask)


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
# BOSS S17: MAGMA HYDRA PYROTH ("Cự Xà Đa Đầu Dung Nham Pyroth")
# Colossal THREE-HEADED volcanic magma hydra serpent rising from a coiled
# volcanic-bronze & molten-cracked armor base! Center alpha head crowned with
# obsidian-gold horns + flanking left & right snarling serpentine necks splayed
# cleanly with blazing molten-orange eyes, deep obsidian recessed maws, fiery
# dorsal magma spines & dramatic triple-head sweeping magma jets!
# ==============================================================================
S17_PALETTES = {
    M1: "abyssal_slate", # Volcanic basalt scales, dark obsidian horn shafts & dorsal carapace plates
    M2: "bronze",        # Coiled volcanic-bronze base armor, chest bastion ribs, throat scutes & caldera rims
    M3: "crimson_metal", # Fiery volcanic-crimson serpent hide, scaly muscular necks & flared neck-frills
    M4: "solar_gold",    # Gleaming obsidian-gold alpha crown horns, fangs, crest trim & serrated armor spurs
    M5: "flame_orange",  # HDR Emissive #1: Molten orange dragon eyes, magma cracks, mouth fire orbs & triple jets
    M6: "crimson_core",  # HDR Emissive #2: Lava crimson caldera heart, dorsal magma spines, flared frill fins & jet rims
    M7: "obsidian",      # Deep recessed shadow inside all 3 open roaring maws & brow eye-sockets for razor contrast!
}
S17_EMISSIVES = {
    M5: ((255, 198, 78), (242, 78, 16)),   # Saturated molten orange (zero white washout!)
    M6: ((255, 118, 62), (218, 34, 18)),   # Saturated lava crimson
}


def _add_hydra_head_and_neck(
    sc: ItemSculptBuilder,
    tp_fn: Callable[[float, float, float], tuple[float, float, float]],
    tv_fn: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    R_t: np.ndarray,
    neck_pts_l: list[tuple[float, float, float]],
    head_c_l: tuple[float, float, float],
    head_yaw_deg: float,
    head_pitch_deg: float,
    head_roll_deg: float,
    jaw_open_deg: float,
    head_scale: float,
    is_alpha: bool,
    frill_flare: float,
    charge_orb: float,
    part_base: int,
) -> tuple[tuple[float, float, float], np.ndarray]:
    """Sculpt one expressive volcanic hydra neck + snarling horned dragon head; returns (maw_pos, R_hd)."""
    neck_w = [tp_fn(*p) for p in neck_pts_l]
    r_base = 4.6 if is_alpha else 3.8
    r_tip = 3.1 if is_alpha else 2.65
    sc.add_lofted_shell(
        neck_w,
        lambda vt, th: (
            r_base * (1.0 - 0.30 * vt) + r_tip * 0.12 * math.sin(vt * math.pi),
            (r_base * 0.94) * (1.0 - 0.28 * vt),
        ),
        M3, part_base, relief=RELIEF_SCALES, n_rings=10, n_sides=12, axis_mode="frenet",
    )

    # Armored bronze throat scutes (+Z) & glowing fiery dorsal magma spines (-Z) along every neck!
    P_nk, T_nk, _, _, _ = eval_catmull_rom(neck_w, 6)
    z_fwd = np.asarray(tv_fn((0.0, 0.0, 1.0)), dtype=np.float32)
    y_up = np.asarray(tv_fn((0.0, 1.0, 0.0)), dtype=np.float32)
    for ni in range(1, 5):
        p_k = P_nk[ni]
        t_k = T_nk[ni]
        # Throat bronze plate facing outward-front
        scute_p = p_k + z_fwd * (2.2 * head_scale)
        sc.sculpt_ellipsoid(
            (float(scute_p[0]), float(scute_p[1]), float(scute_p[2])),
            (2.85 * head_scale, 1.55 * head_scale, 1.45 * head_scale),
            M2, part_base + 1, local_rot=R_t @ rot_y(head_yaw_deg * 0.6),
        )
        # Fiery dorsal magma spine + dark volcanic basalt ridge facing back/up so Y2/Y4/Y6 read fiercely!
        back_d = -z_fwd * 0.80 + y_up * 0.56 - t_k * 0.18
        back_d = back_d / max(1e-5, float(np.linalg.norm(back_d)))
        spine_base = p_k + back_d * (2.3 * head_scale)
        sc.add_crystal_prism(
            tuple(spine_base), tuple(back_d),
            (4.8 if is_alpha else 4.2) * head_scale,
            1.12 * head_scale,
            M6 if ni % 2 == 1 else M5, part_base + 2, n_sides=5, tip_frac=0.45,
        )
        # Dark basalt collar guard flanking spine base
        sc.sculpt_ellipsoid(
            tuple(p_k + back_d * (1.8 * head_scale)),
            (2.0 * head_scale, 1.6 * head_scale, 1.7 * head_scale),
            M1, part_base + 2, local_rot=R_t,
        )

    # Local head coordinate frame
    R_hd = R_t @ rot_y(head_yaw_deg) @ rot_x(head_pitch_deg) @ rot_z(head_roll_deg)
    hc = np.asarray(tp_fn(*head_c_l), dtype=np.float32)
    hs = float(head_scale)

    def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = hc + R_hd @ (np.array([x, y, z], dtype=np.float32) * hs)
        return (float(p[0]), float(p[1]), float(p[2]))

    def hv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_hd @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Volcanic basalt cranium & armored volcanic-bronze snout ridge!
    sc.add_beveled_box(hp(0.0, 1.6, 0.2), (10.6 * hs, 6.4 * hs, 9.2 * hs), 1.3 * hs, M1, part_base + 3, rot_mat=R_hd, relief=RELIEF_SCALES, top_scale=0.84)
    sc.add_beveled_box(hp(0.0, 2.9, 4.9), (7.6 * hs, 3.4 * hs, 8.6 * hs), 1.0 * hs, M2, part_base + 4, rot_mat=R_hd @ rot_x(6.0), relief=RELIEF_SCALES, top_scale=0.72)

    # Deep Obsidian Recessed Eye-Mask & Snout Shadow Band so blazing molten-orange eyes POP razor-sharp!
    sc.add_beveled_box(hp(0.0, 2.4, 4.3), (10.5 * hs, 3.4 * hs, 3.8 * hs), 0.65 * hs, M7, part_base + 4, rot_mat=R_hd)
    # Obsidian-gold nasal horn spur + forehead lava crest gem!
    sc.add_crystal_prism(hp(0.0, 4.2, 8.2), hv((0.0, 0.68, 0.73)), 3.6 * hs, 0.95 * hs, M4, part_base + 5, n_sides=5)
    sc.add_faceted_gem(hp(0.0, 5.2, 2.2), (1.85 * hs, 2.2 * hs, 1.45 * hs), M5 if is_alpha else M6, part_base + 5, rot_mat=R_hd, n_sides=6)

    # Recessed Dark Obsidian Eye Sockets, Gilded Brow Ridges, Blazing Molten-Orange Eyes & Horns!
    for sx in (-1.0, 1.0):
        # Deep dark recessed brow shadow + socket
        sc.add_beveled_box(hp(sx * 4.0, 3.7, 3.2), (4.0 * hs, 2.0 * hs, 4.8 * hs), 0.55 * hs, M7, part_base + 6, rot_mat=R_hd @ rot_z(-sx * 24.0))
        sc.sculpt_ellipsoid(hp(sx * 4.1, 2.5, 4.1), (2.8 * hs, 2.0 * hs, 2.5 * hs), M7, part_base + 6, local_rot=R_hd)
        # Sharp volcanic-gold / bronze armored brow ridge crowning the dark socket
        sc.add_beveled_box(hp(sx * 4.3, 4.7, 2.9), (3.7 * hs, 1.45 * hs, 4.9 * hs), 0.45 * hs, M4 if is_alpha else M2, part_base + 6, rot_mat=R_hd @ rot_z(-sx * 24.0))
        # Blazing saturated molten-orange slit dragon eye inset crisply in dark socket!
        sc.sculpt_ellipsoid(
            hp(sx * 4.0, 2.5, 5.3), (2.25 * hs, 1.28 * hs, 1.70 * hs), M5, part_base + 7,
            local_rot=R_hd @ rot_z(-sx * 22.0) @ rot_y(sx * 16.0),
        )
        # Dark nostril indent
        sc.sculpt_ellipsoid(hp(sx * 1.85, 3.0, 8.2), (0.95 * hs, 0.78 * hs, 0.88 * hs), M7, part_base + 7, local_rot=R_hd)

        # Swept Obsidian-Gold Horns (Grand Royal Crown Horns on Center Alpha Head, Fierce Curved Horns on Flankers!)
        if is_alpha:
            h0 = hp(sx * 3.5, 4.6, -0.6)
            h1 = hp(sx * 7.8, 8.6, -4.6)
            h2 = hp(sx * 10.6, 11.4, -8.8)
            sc.add_spline_tube([h0, h1, h2], [2.25 * hs, 1.45 * hs, 0.42 * hs], None, mat_id=M1, part_id=part_base + 8, n_rings=8, n_sides=6)
            sc.sculpt_capsule(h0, h1, 2.38 * hs, 1.60 * hs, M4, part_base + 9)
            sc.add_crystal_prism(h1, hv((sx * 0.45, 0.86, -0.22)), 4.6 * hs, 0.96 * hs, M4, part_base + 9, n_sides=5)
            # Inner crown lava-gold spikes
            sc.add_crystal_prism(hp(sx * 1.8, 5.1, -1.4), hv((sx * 0.25, 0.94, -0.22)), 5.0 * hs, 0.92 * hs, M4, part_base + 9, n_sides=5)
        else:
            h0 = hp(sx * 3.3, 4.4, -0.6)
            h1 = hp(sx * 6.8, 7.6, -4.4)
            h2 = hp(sx * 8.8, 9.5, -7.8)
            sc.add_spline_tube([h0, h1, h2], [1.85 * hs, 1.18 * hs, 0.36 * hs], None, mat_id=M1, part_id=part_base + 8, n_rings=7, n_sides=6)
            sc.sculpt_capsule(h0, h1, 1.95 * hs, 1.25 * hs, M4, part_base + 9)

        # Flaring Cobra-Hydra Volcanic Lava Neck-Frill Hoods (expand dramatically on ATK:9!)
        fr_ext = (1.0 + 0.82 * frill_flare) * hs
        for fi, (fy, fz, fd_y) in enumerate(((1.6, -1.8, 0.32), (-0.4, -2.0, -0.05), (-2.4, -1.8, -0.36))):
            f_base = hp(sx * 4.8, fy, fz)
            f_dir = hv((sx * 0.88, fd_y, -0.36))
            sc.add_crystal_prism(
                f_base, f_dir,
                (3.8 + 2.4 * frill_flare) * hs, (0.95 + 0.32 * frill_flare) * hs,
                M6 if (frill_flare > 0.35 or fi == 1) else M3,
                part_base + 10, n_sides=5, tip_frac=0.42,
            )
            if frill_flare > 0.45 and fi == 1:
                # Blazing molten-orange spine vein lighting up flared lava neck-frills!
                f_tip = np.asarray(f_base, dtype=np.float32) + np.asarray(f_dir, dtype=np.float32) * (5.2 * fr_ext * 0.62)
                sc.sculpt_capsule(f_base, tuple(f_tip), 0.72 * hs, 0.28 * hs, M5, part_base + 10)

    # Deep Obsidian Roaring Maw Cavity + Articulated Dropping Lower Dragon Jaw + Gilded Fangs!
    maw_h = (5.0 if jaw_open_deg >= 38.0 else 3.2) * hs
    maw_w = (5.6 if jaw_open_deg >= 38.0 else 4.7) * hs
    sc.sculpt_ellipsoid(hp(0.0, -1.4 if jaw_open_deg >= 38.0 else 0.0, 4.4), (maw_w, maw_h, 4.6 * hs), M7, part_base + 11, local_rot=R_hd)

    R_jaw = R_hd @ rot_x(jaw_open_deg)
    jaw_hinge = np.asarray(hp(0.0, -0.7, 0.5), dtype=np.float32)

    def jp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = jaw_hinge + R_jaw @ (np.array([x, y, z], dtype=np.float32) * hs)
        return (float(p[0]), float(p[1]), float(p[2]))

    sc.add_beveled_box(jp(0.0, -1.8, 4.4), (7.0 * hs, 2.6 * hs, 7.8 * hs), 0.85 * hs, M1, part_base + 12, rot_mat=R_jaw, top_scale=0.80)
    sc.add_crystal_prism(jp(0.0, -2.7, 7.6), tuple(R_jaw @ np.array([0.0, -0.48, 0.87], dtype=np.float32)), 3.2 * hs, 0.88 * hs, M2, part_base + 12, n_sides=5)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(hp(sx * 2.6, 1.1, 7.4), hp(sx * 2.4, -1.4, 7.8), 0.78 * hs, 0.20 * hs, M4, part_base + 13)
        sc.sculpt_capsule(jp(sx * 2.2, -0.3, 6.6), jp(sx * 2.1, 1.6, 7.0), 0.68 * hs, 0.20 * hs, M4, part_base + 13)

    # Molten glowing throat tongue/fire-orb inside open mouth!
    maw_orb = hp(0.0, -2.2 if jaw_open_deg >= 38.0 else -0.6, 5.8)
    if charge_orb > 0.05:
        r_orb = (2.3 + 1.1 * charge_orb) * hs
        sc.sculpt_ellipsoid(maw_orb, (r_orb, r_orb, r_orb), M5, part_base + 14, local_rot=R_hd)
        sc.add_ring_torus(maw_orb, r_orb * 1.25, 0.52 * hs, M6, part_base + 14, rot_mat=R_hd @ rot_x(25.0) @ rot_z(20.0), n_seg=14, n_sides=6)
    else:
        # Subtle glowing molten tongue/gullet inside snarling dragon maw!
        sc.sculpt_ellipsoid(hp(0.0, -0.8, 5.0), (1.9 * hs, 1.15 * hs, 2.0 * hs), M6, part_base + 14, local_rot=R_hd)

    return maw_orb, R_hd


def _add_magma_jet_plume(
    sc: ItemSculptBuilder,
    pts: list[tuple[float, float, float]],
    radii: list[float],
    part_base: int,
    spark_dir_sign: float = 1.0,
) -> None:
    """Sculpt a fiery molten-orange & lava-crimson sweeping magma breath jet with helical ember ribbon & sparks."""
    sc.add_spline_tube(pts, radii, [r * 0.90 for r in radii], mat_id=M5, part_id=part_base, n_rings=10, n_sides=10)
    P_j, _, N_j, B_j, _ = eval_catmull_rom(pts, 10)
    # Coiling lava-crimson flame helix hugging the molten stream
    h_pts = []
    for ki in range(10):
        u = ki / 9.0
        rad_h = (1.1 + 2.4 * u) * (1.0 - 0.22 * (u ** 3))
        th = spark_dir_sign * u * math.tau * 1.35
        pk = P_j[ki] + (math.cos(th) * rad_h) * N_j[ki] + (math.sin(th) * rad_h) * B_j[ki]
        h_pts.append((float(pk[0]), float(pk[1]), float(pk[2])))
    sc.add_spline_tube(h_pts, [0.55, 0.80, 0.85, 0.34], None, mat_id=M6, part_id=part_base + 1, n_rings=10, n_sides=6)
    # 4 jagged ember shards fanning forward out of the jet stream
    d_main = np.asarray(pts[-1], dtype=np.float32) - np.asarray(pts[0], dtype=np.float32)
    d_main = d_main / max(1e-5, float(np.linalg.norm(d_main)))
    for k in range(4):
        idx = 2 + k * 2
        ka = k * 1.85 + 0.3 * spark_dir_sign
        off = math.cos(ka) * N_j[idx] + math.sin(ka) * B_j[idx]
        s_b = P_j[idx] + off * (1.2 + 0.45 * k)
        s_d = d_main * 0.84 + off * 0.54
        s_d = s_d / max(1e-5, float(np.linalg.norm(s_d)))
        sc.add_crystal_prism(tuple(s_b), tuple(s_d), 2.8 + (k % 2) * 0.7, 0.68, M5 if k % 2 == 0 else M6, part_base + 2, n_sides=5)


def build_s17_pyroth(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (0.9 if mode == "idle" else 0.8)
    if is_act:
        bob = {8: 1.2, 9: 1.3, 10: -1.2, 11: -1.6}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 9.0
        yaw_deg = math.sin(ang) * 5.0
    elif is_act:
        if col == 8:
            pitch_deg = -7.0
        elif col == 9:
            pitch_deg = -8.0
        elif col == 10:
            pitch_deg = 9.0
        else:
            pitch_deg = 6.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    base_y = 18.0 + bob * 0.55

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(base_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # 1. COILED VOLCANIC-BRONZE & MOLTEN-CRACKED SERPENT ARMOR BASE (Y = 3.5 .. 16)
    coil_sway = math.sin(ang) * 1.4 if not is_act else (1.8 if col == 10 else -1.2)
    coil_pts = []
    for ci in range(11):
        u = ci / 10.0
        theta = -0.35 + u * (math.tau * 0.88)
        rad_c = 13.6 - 1.6 * u
        cx = math.cos(theta) * rad_c + coil_sway * (0.3 * u)
        cz = math.sin(theta) * rad_c * 0.90
        cy = 5.4 + 4.8 * u + 1.2 * math.sin(u * math.pi)
        coil_pts.append((float(cx), float(cy), float(cz)))
    # Coiled dark volcanic basalt serpent body
    sc.add_lofted_shell(
        coil_pts,
        lambda vt, th: (
            max(2.6, 5.4 - 1.9 * vt + 0.5 * math.sin(vt * math.pi)),
            max(2.2, 4.5 - 1.5 * vt),
        ),
        M1, 10, relief=RELIEF_VORONOI_BASALT, n_rings=18, n_sides=14, axis_mode="frenet",
    )
    # Segmented volcanic-bronze armor bands + glowing molten-orange fissure seams along the coil!
    P_coil, _, _, _, _ = eval_catmull_rom(coil_pts, 10)
    for ci in range(1, 9):
        pc = P_coil[ci]
        sc.sculpt_ellipsoid(
            (float(pc[0]), float(pc[1]) + 1.2, float(pc[2])),
            (3.4 - ci * 0.14, 2.35, 3.2 - ci * 0.12),
            M2, 11, relief=RELIEF_VORONOI_BASALT,
        )
        if ci % 2 == 1:
            sc.sculpt_ellipsoid(
                (float(pc[0]) * 1.07, float(pc[1]) + 0.4, float(pc[2]) * 1.07),
                (1.65, 1.35, 1.65),
                M5 if ci % 4 == 1 else M6, 12,
            )

    # Molten glowing lava caldera ring nestling beneath the coiled serpent armor base
    sc.add_ring_torus(
        (0.0, 3.6, 0.0),
        14.6 + (1.0 if col in (9, 10) else 0.3 * math.sin(ang)),
        1.10, M6, 13, rot_mat=rot_x(90.0), n_seg=22, n_sides=6,
    )
    sc.add_ring_torus(
        (0.0, 4.4, 0.0),
        11.2, 0.85, M5, 13, rot_mat=rot_x(90.0), n_seg=18, n_sides=6,
    )

    # Curled Volcanic Serpent Tail Tip rising behind right flank with obsidian-gold & magma spikes!
    t_sw = math.sin(ang) * 2.2 if not is_act else (2.8 if col == 10 else -2.0)
    tail_pts = [
        (11.0, 8.8, -6.8),
        (15.2 + t_sw * 0.4, 13.0, -11.4),
        (17.8 + t_sw * 0.7, 19.2, -12.6),
        (16.2 + t_sw * 0.9, 24.4, -10.2),
    ]
    sc.add_spline_tube(tail_pts, [3.4, 2.5, 1.7, 0.75], [3.1, 2.3, 1.5, 0.65], mat_id=M3, part_id=14, relief=RELIEF_SCALES, n_rings=10, n_sides=10)
    sc.add_crystal_cluster(
        tail_pts[-1],
        [
            ((0.0, 0.4, 0.0), (0.18, 0.92, -0.32), 5.0, 1.15),
            ((0.8, -0.3, -0.4), (0.72, 0.56, -0.40), 4.0, 0.88),
            ((-0.8, 0.0, 0.4), (-0.60, 0.70, 0.38), 3.6, 0.82),
        ],
        M4, M5, 15,
    )

    # 2. COLOSSAL ARMORED VOLCANIC HYDRA CHEST BASTION & MOLTEN-CRACKED CORE (Y = 10 .. 29)
    def _chest_prof(vt: float, th: float) -> tuple[float, float]:
        rx = 9.2 + 4.8 * math.sin(vt * math.pi * 0.84)
        rz = 8.4 + 3.4 * math.sin(vt * math.pi * 0.78)
        return (rx, rz)

    sc.add_lofted_shell(
        [tp(0.0, -8.2, -0.8), tp(0.0, 0.6, 0.8), tp(0.0, 10.0, 0.4)],
        _chest_prof, M1, 18, relief=RELIEF_VORONOI_BASALT, n_rings=12, n_sides=18, rot_mat=R_t,
    )

    # Volcanic-bronze layered shoulder bastion plates & caldera exhaust chimneys!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 11.4, 5.2, 0.8), (7.6, 8.2, 9.2), 1.4, M2, 19,
            rot_mat=R_t @ rot_z(-sx * 24.0), relief=RELIEF_VORONOI_BASALT, top_scale=0.76,
        )
        sc.add_crystal_prism(tp(sx * 13.4, 8.6, -0.8), tv((sx * 0.58, 0.76, -0.28)), 5.4, 1.30, M4, 20, n_sides=5)
        # Rear-shoulder volcanic caldera chimney vents!
        vent_p = tp(sx * 8.6, 9.2, -5.8)
        sc.add_beveled_box(vent_p, (4.8, 5.4, 4.8), 0.9, M2, 21, rot_mat=R_t @ rot_z(-sx * 18.0) @ rot_x(-16.0), top_scale=0.78)
        sc.sculpt_ellipsoid(tp(sx * 9.0, 11.6, -6.2), (2.0, 1.5, 2.0), M6, 21, local_rot=R_t)
        # On ATK:11 volcanic venting recoil, route twin caldera exhaust plumes cleanly ABOVE/BETWEEN
        # center and flanking necks into open negative space!
        if col == 11:
            vp0 = tp(sx * 8.8, 12.8, -3.2)
            vp1 = tp(sx * 12.2, 23.5, -1.2)
            vp2 = tp(sx * 14.6, 30.8, 0.4)
            sc.add_spline_tube([vp0, vp1, vp2], [2.1, 3.25, 1.15], None, mat_id=M6, part_id=22, n_rings=10, n_sides=8)
            sc.add_spline_tube([vp0, vp1, vp2], [1.35, 2.05, 0.62], None, mat_id=M5, part_id=22, n_rings=10, n_sides=6)
            sc.add_crystal_prism(vp1, tv((sx * 0.48, 0.84, 0.24)), 5.8, 1.10, M5, 22, n_sides=5)
            sc.add_crystal_prism(vp2, tv((sx * 0.36, 0.90, 0.22)), 4.6, 0.90, M6, 22, n_sides=5)

    # Dorsal jagged obsidian-and-lava spine ridge down center back (-Z)
    for dy, dz, slen in ((7.8, -7.8, 5.4), (2.2, -9.2, 5.8), (-3.6, -8.8, 4.8)):
        sc.add_crystal_prism(tp(0.0, dy, dz), tv((0.0, 0.42, -0.90)), slen, 1.45, M6, 23, n_sides=5)

    # Blazing Molten-Cracked Magma Heart on Hydra Chest (+Z front!)
    sc.sculpt_ellipsoid(tp(0.0, 1.2, 9.2), (7.6, 8.2, 2.8), M7, 24, local_rot=R_t)
    heart_p = 1.0 + (0.24 if col in (8, 9, 10) else 0.08 * math.sin(ang))
    sc.sculpt_ellipsoid(tp(0.0, 1.2, 10.3), (5.2 * heart_p, 6.4 * heart_p, 2.4), M5, 25, local_rot=R_t)
    sc.add_faceted_gem(tp(0.0, 1.4, 12.1), (2.4 * heart_p, 3.0 * heart_p, 1.5), M6, 25, rot_mat=R_t, n_sides=6)
    # 3 Curved volcanic-bronze chest armor ribs & vivid molten lava fissure cracks radiating outward!
    for ri, ry in enumerate((5.4, 1.2, -3.0)):
        for sx in (-1.0, 1.0):
            p0 = tp(sx * 9.8, ry + 0.8, 5.0)
            p1 = tp(sx * 6.2, ry + 0.3, 11.2)
            p2 = tp(sx * 2.2, ry - 0.8, 12.0)
            sc.add_spline_tube([p0, p1, p2], [1.65, 1.32, 0.82], None, mat_id=M2, part_id=26 + ri, n_rings=7, n_sides=6)
            sc.sculpt_capsule(tp(sx * 2.8, ry + 1.6, 11.6), tp(sx * 8.6, ry + 2.3, 7.8), 0.72, 0.42, M5, 29)
            # On ATK:11 volcanic venting recoil, add blazing front-chest vent wisps bursting along the bronze ribs!
            if col == 11:
                sc.sculpt_capsule(
                    tp(sx * 4.6, ry + 1.0, 11.8),
                    tp(sx * 11.6, ry + 4.4, 12.6),
                    0.95, 0.32, M5 if ri % 2 == 0 else M6, 29,
                )
                sc.sculpt_capsule(
                    tp(sx * 6.2, ry + 0.4, 11.4),
                    tp(sx * 10.8, ry + 2.6, 13.4),
                    0.65, 0.26, M6 if ri % 2 == 0 else M5, 29,
                )

    # 3. COLOSSAL THREE-HEADED VOLCANIC HYDRA NECKS & HEADS!
    # Staggered organically in Y & Z so ALL 3 heads read unmistakably in Y0, Y1/Y7, Y2/Y6, and Y4!
    sw_c = math.sin(ang) * 1.1
    sw_l = math.sin(ang + 2.1) * 1.3
    sw_r = math.sin(ang + 4.2) * 1.3

    if col == 8:
        # ATK:8 — All 3 hydra necks coil TIGHTER & HIGHER upward charging fiery-orange orbs + thick converging ember wisps!
        c_nk = [(0.0, 8.6, -1.0), (0.0, 18.8, -5.0), (0.0, 28.0, -1.4)]
        c_hd, c_yaw, c_pit, c_jaw, c_fr, c_orb = (0.0, 30.2, 1.4), 0.0, -10.0, 54.0, 0.42, 1.12

        l_nk = [(-8.6, 5.8, -0.8), (-13.8, 14.4, -4.6), (-16.0, 22.4, -1.2)]
        l_hd, l_yaw, l_pit, l_jaw, l_fr, l_orb = (-16.6, 23.4, 1.8), -16.0, -6.0, 52.0, 0.44, 1.06

        r_nk = [(8.6, 5.8, 0.0), (14.0, 15.6, -3.0), (16.2, 23.8, 0.4)]
        r_hd, r_yaw, r_pit, r_jaw, r_fr, r_orb = (16.6, 24.8, 3.4), 16.0, -6.0, 52.0, 0.44, 1.06
    elif col == 9:
        # ATK:9 — Outer two necks flare WIDE outward with blazing lava neck-frills while central neck rears skyward!
        c_nk = [(0.0, 8.6, -0.8), (0.0, 19.2, -4.0), (0.0, 29.2, -0.6)]
        c_hd, c_yaw, c_pit, c_jaw, c_fr, c_orb = (0.0, 31.4, 2.2), 0.0, -16.0, 58.0, 1.0, 1.0

        l_nk = [(-8.6, 5.8, 0.4), (-16.8, 11.4, -1.6), (-21.4, 17.4, 2.2)]
        l_hd, l_yaw, l_pit, l_jaw, l_fr, l_orb = (-22.0, 18.0, 5.6), -34.0, 6.0, 54.0, 1.0, 0.85

        r_nk = [(8.6, 5.8, 1.2), (16.8, 12.6, -0.2), (21.4, 18.8, 3.8)]
        r_hd, r_yaw, r_pit, r_jaw, r_fr, r_orb = (22.0, 19.4, 7.2), 34.0, 6.0, 54.0, 1.0, 0.85
    elif col == 10:
        # ATK:10 — Unobstructed Symmetrical 3-Stream Volcanic Trident Barrage!
        # Center alpha head aims straight forward-center (c_yaw=0.0, zero overlap with right head!)
        c_nk = [(0.0, 8.6, 0.8), (0.0, 17.4, 2.4), (0.0, 25.8, 6.0)]
        c_hd, c_yaw, c_pit, c_jaw, c_fr, c_orb = (0.0, 27.6, 8.8), 0.0, 14.0, 58.0, 0.90, 0.50

        l_nk = [(-8.6, 5.8, 1.2), (-15.8, 11.4, 2.4), (-18.6, 16.4, 6.2)]
        l_hd, l_yaw, l_pit, l_jaw, l_fr, l_orb = (-19.2, 16.8, 9.2), -36.0, 16.0, 54.0, 0.82, 0.40

        r_nk = [(8.6, 5.8, 1.8), (15.8, 12.6, 3.4), (18.6, 17.8, 7.2)]
        r_hd, r_yaw, r_pit, r_jaw, r_fr, r_orb = (19.2, 18.2, 10.4), 36.0, 16.0, 54.0, 0.82, 0.40
    elif col == 11:
        # ATK:11 — Dramatic Volcanic Venting Recoil: all 3 heads hunched low & wide-back snorting downward (pitch 24 deg, flared frills 0.75!)
        c_nk = [(0.0, 8.2, -1.0), (0.0, 15.6, -4.6), (0.0, 21.8, -0.8)]
        c_hd, c_yaw, c_pit, c_jaw, c_fr, c_orb = (0.0, 23.2, 2.4), 0.0, 24.0, 26.0, 0.75, 0.0

        l_nk = [(-8.6, 5.4, -0.6), (-16.2, 9.8, -3.4), (-20.4, 14.4, 0.2)]
        l_hd, l_yaw, l_pit, l_jaw, l_fr, l_orb = (-21.0, 15.2, 3.2), -30.0, 24.0, 24.0, 0.75, 0.0

        r_nk = [(8.6, 5.4, 0.4), (16.2, 10.8, -2.0), (20.4, 15.6, 1.6)]
        r_hd, r_yaw, r_pit, r_jaw, r_fr, r_orb = (21.0, 16.4, 4.6), 30.0, 24.0, 24.0, 0.75, 0.0
    else:
        # Idle (0..3) & Move (4..7) — Commanding splayed 3-headed volcanic hydra silhouette!
        z_adv = 2.0 if is_move else 0.0
        c_nk = [(0.0, 8.6, 0.2), (sw_c * 0.4, 17.6, -2.2 + z_adv * 0.5), (sw_c, 26.2, 2.0 + z_adv)]
        c_hd = (sw_c, 28.0 + bob * 0.3, 5.4 + z_adv)
        c_yaw, c_pit, c_jaw, c_fr, c_orb = sw_c * 4.0, 13.0, 20.0 + 4.0 * max(0.0, math.sin(ang)), 0.18, 0.0

        l_nk = [(-8.6, 5.8, 0.6), (-15.8 + sw_l * 0.4, 11.6, -1.8 + z_adv * 0.4), (-18.8 + sw_l * 0.7, 17.8, 2.4 + z_adv)]
        l_hd = (-19.4 + sw_l * 0.7, 18.6, 5.8 + z_adv)
        l_yaw, l_pit, l_jaw, l_fr, l_orb = -24.0 + sw_l * 3.5, 15.0, 22.0 + 4.0 * max(0.0, math.sin(ang + 2.0)), 0.16, 0.0

        r_nk = [(8.6, 5.8, 1.6), (15.8 + sw_r * 0.4, 13.0, -0.2 + z_adv * 0.4), (18.8 + sw_r * 0.7, 19.4, 4.2 + z_adv)]
        r_hd = (19.4 + sw_r * 0.7, 20.2, 7.6 + z_adv)
        r_yaw, r_pit, r_jaw, r_fr, r_orb = 24.0 + sw_r * 3.5, 15.0, 22.0 + 4.0 * max(0.0, math.sin(ang + 4.0)), 0.16, 0.0

    maw_c, _ = _add_hydra_head_and_neck(
        sc, tp, tv, R_t, c_nk, c_hd, c_yaw, c_pit, 0.0, c_jaw,
        head_scale=0.98, is_alpha=True, frill_flare=c_fr, charge_orb=c_orb, part_base=34,
    )
    maw_l, _ = _add_hydra_head_and_neck(
        sc, tp, tv, R_t, l_nk, l_hd, l_yaw, l_pit, 6.0, l_jaw,
        head_scale=0.82, is_alpha=False, frill_flare=l_fr, charge_orb=l_orb, part_base=50,
    )
    maw_r, _ = _add_hydra_head_and_neck(
        sc, tp, tv, R_t, r_nk, r_hd, r_yaw, r_pit, -6.0, r_jaw,
        head_scale=0.82, is_alpha=False, frill_flare=r_fr, charge_orb=r_orb, part_base=66,
    )

    # 4. DRAMATIC FRONT ATK:8..11 TRIPLE-HEAD MAGMA CHARGE, TRIDENT BARRAGE & RECOIL VENTING VFX!
    if col == 8:
        # Thick high-drama converging ember wisps & crimson tendrils pulling boldly into all 3 coiled charging maws!
        for maw_p, sx_w in ((maw_l, -1.0), (maw_r, 1.0), (maw_c, 0.0)):
            mp = np.asarray(maw_p, dtype=np.float32)
            for sgn in (-1.0, 1.0):
                w_start = mp + np.array([sgn * 5.2 + sx_w * 1.4, -1.4, 4.4], dtype=np.float32)
                sc.sculpt_capsule(tuple(w_start), maw_p, 0.58, 1.25, M5, 82)
                w_lo = mp + np.array([sgn * 3.8 + sx_w * 1.0, -4.4, 3.8], dtype=np.float32)
                sc.sculpt_capsule(tuple(w_lo), maw_p, 0.55, 1.05, M6, 82)
    elif col == 10:
        # SYMMETRICAL 3-STREAM VOLCANIC TRIDENT MAGMA BARRAGE (0 overlap between center & flanking heads!)
        # Left head prong sweeping cleanly outward-left-down-forward
        _add_magma_jet_plume(
            sc,
            [maw_l, tp(-21.6, 13.8, 11.6), tp(-24.2, 9.6, 13.4), tp(-25.6, 5.2, 14.2)],
            [1.45, 2.40, 2.95, 0.92],
            part_base=83, spark_dir_sign=-1.0,
        )
        # Right head prong sweeping cleanly outward-right-down-forward
        _add_magma_jet_plume(
            sc,
            [maw_r, tp(21.6, 15.0, 12.2), tp(24.0, 10.8, 13.6), tp(25.2, 6.4, 14.2)],
            [1.45, 2.40, 2.95, 0.92],
            part_base=87, spark_dir_sign=1.0,
        )
        # Center alpha prong blasting straight forward-center (x=0.0, cleanly clear of chest core & both flanking heads!)
        _add_magma_jet_plume(
            sc,
            [maw_c, tp(0.0, 21.8, 16.0), tp(0.0, 18.2, 18.8), tp(0.0, 14.4, 20.6)],
            [1.75, 2.85, 3.45, 1.08],
            part_base=91, spark_dir_sign=1.0,
        )
    elif col == 11:
        # Hot glowing molten snort/steam ember wisps drifting cleanly from all 3 hunched snorting jaws!
        for maw_p, sx_w in ((maw_l, -1.0), (maw_r, 1.0), (maw_c, 0.0)):
            mp = np.asarray(maw_p, dtype=np.float32)
            for sgn in (-1.0, 1.0):
                sn_end = mp + np.array([sx_w * 2.0 + sgn * 2.6, -2.4, 3.0], dtype=np.float32)
                sc.sculpt_capsule(maw_p, tuple(sn_end), 0.70, 0.24, M5 if sgn > 0 else M6, 95)


# ==============================================================================
# BOSS E10: CINDER PHOENIX SOLENNE ("Phượng Hoàng Tro Tàn Solenne")
# Radiant immortal golden-crimson cinder phoenix with sculpted ivory-gold regal
# raptor head, triple swept flame crest feathers, armored solar-gold chest crest
# with blazing ember heart, massive layered upward-soaring golden-orange-crimson
# fire wings (3 tiered feather banks!), and 3 long sweeping streaming ribbon tail
# plumes with glowing ember eye-spots!
# ==============================================================================
E10_PALETTES = {
    M1: "ivory_bone",    # Sculpted regal ivory-gold raptor head, inner face crown, chest trim & avian legs
    M2: "solar_gold",    # Armored solar-gold chest crest, curved raptor beak, wing shoulder armor & Tier-1 gold coverts
    M3: "crimson_metal", # Imperial crimson phoenix body feathers, Tier-2 layered wing feathers & streaming tail ribbons
    M4: "flame_orange",  # Warm fiery amber-orange mid/inner flame plumes & crest feather bases
    M5: "gold_core",     # HDR Emissive #1: Radiant solar gold eyes, ember heart, solar halo, wingtip flames, tail ocelli & supernova wave
    M6: "crimson_core",  # HDR Emissive #2: Phoenix crimson outer flame tips, halo flame rays, ocelli rings & supernova rim
    M7: "obsidian",      # Deep dark recessed raptor eye-mask & heart recess so ivory-gold face & ember heart POP!
}
E10_EMISSIVES = {
    M5: ((255, 222, 92), (242, 132, 22)),  # Saturated radiant solar gold (zero white washout!)
    M6: ((255, 114, 58), (226, 38, 20)),   # Saturated phoenix crimson
}


def _add_phoenix_tiered_wing(
    sc: ItemSculptBuilder,
    tp_fn: Callable[[float, float, float], tuple[float, float, float]],
    tv_fn: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    sx: float,
    root_l: tuple[float, float, float],
    arch_l: tuple[float, float, float],
    tip_l: tuple[float, float, float],
    part_base: int,
    n_primaries: int = 9,
    primary_len: float = 15.2,
    flame_boost: float = 1.0,
    chalice_wrap: float = 0.0,
) -> None:
    """Sculpt Solenne's massive 3-tiered golden-orange-crimson upward-soaring phoenix fire wing!"""
    r_p = np.asarray(tp_fn(*root_l), dtype=np.float32)
    a_p = np.asarray(tp_fn(*arch_l), dtype=np.float32)
    t_p = np.asarray(tp_fn(*tip_l), dtype=np.float32)

    # Armored solar-gold wing shoulder arch & inner ivory trim spar
    sc.add_spline_tube(
        [tuple(r_p), tuple(a_p), tuple(t_p)],
        [2.45, 2.05, 0.95], [1.95, 1.60, 0.72],
        mat_id=M2, part_id=part_base, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=10,
    )
    sc.sculpt_capsule(tuple(r_p), tuple(a_p), 1.65, 1.30, M1, part_base + 1)

    P_arm, T_arm, _, _, _ = eval_catmull_rom([tuple(r_p), tuple(a_p), tuple(t_p)], n_primaries)
    down_w = np.asarray(tv_fn((sx * (0.20 - 0.18 * chalice_wrap), -0.94, -0.24 + 0.36 * chalice_wrap)), dtype=np.float32)
    down_w = down_w / max(1e-5, float(np.linalg.norm(down_w)))
    n_hint = np.asarray(tv_fn((0.0, 0.16, 0.98)), dtype=np.float32)
    z_out = np.asarray(tv_fn((0.0, 0.0, 1.0)), dtype=np.float32)
    x_side = np.asarray(tv_fn((sx, 0.0, 0.0)), dtype=np.float32)
    y_up = np.asarray(tv_fn((0.0, 1.0, 0.0)), dtype=np.float32)

    for fi in range(n_primaries):
        u = fi / max(1, n_primaries - 1)
        # Lush sweeping phoenix wing fan: fuller downward-outward arch with outer soaring primaries kept inside Y<=57!
        up_sweep = max(0.0, u - 0.58) * 0.54
        fan_dir = (
            down_w * (1.0 - 0.56 * u)
            + T_arm[fi] * (0.20 + 0.54 * u)
            + x_side * (0.20 * u * (1.0 - 0.75 * chalice_wrap))
            + y_up * up_sweep
            - z_out * (0.12 - 0.24 * chalice_wrap)
        )
        fan_dir = fan_dir / max(1e-5, float(np.linalg.norm(fan_dir)))
        flen_i = primary_len * (0.68 + 0.44 * math.sin(min(1.0, u * 1.08) * math.pi * 0.78))
        p0 = P_arm[fi]

        # TIER 3 (Outermost Long Soaring Flame Primaries — lush radiant solar-gold & phoenix-crimson tips!)
        p3_mid = p0 + fan_dir * (flen_i * 0.56) + z_out * 0.5
        p3_end = p0 + fan_dir * flen_i - z_out * 0.60
        if fi >= n_primaries - 2:
            m_t3 = M5
        elif fi >= n_primaries - 4:
            m_t3 = M6 if fi % 2 == 0 else M5
        else:
            m_t3 = M6 if fi % 2 == 1 else M4
        sc._add_single_feather(
            p0, p3_mid, p3_end,
            3.05 * (0.90 + 0.16 * (1.0 - abs(u - 0.56))),
            m_t3, part_base + 2 + (fi % 3), n_hint, relief=RELIEF_FEATHER_BARBS,
        )
        # Blazing flame-tip wisps extending cleanly at primary tips (selective HDR glow!)
        if fi >= 2:
            tip_start = p0 + fan_dir * (flen_i * 0.66) + z_out * 0.25
            sc.sculpt_capsule(
                tuple(tip_start), tuple(p3_end),
                0.76 * flame_boost, 0.26,
                M5 if fi % 2 == 0 else M6, part_base + 5,
            )

        # TIER 2 (Middle Imperial Crimson & Fiery Amber-Orange Lush Feather Bank!)
        if fi < n_primaries - 1:
            t2_len = flen_i * 0.70
            p2_0 = p0 + z_out * 0.65
            p2_mid = p2_0 + fan_dir * (t2_len * 0.54) + z_out * 0.55
            p2_end = p2_0 + fan_dir * t2_len + z_out * 0.18
            sc._add_single_feather(
                p2_0, p2_mid, p2_end,
                3.15, M3 if fi % 2 == 0 else M4, part_base + 6 + (fi % 2), n_hint, relief=RELIEF_FEATHER_BARBS,
            )

        # TIER 1 (Upper Armored Solar-Gold & Ivory-Gold Covert Feather Bank!)
        if fi < n_primaries - 2:
            t1_len = flen_i * 0.44
            p1_0 = p0 + z_out * 1.25
            p1_mid = p1_0 + fan_dir * (t1_len * 0.52) + z_out * 0.35
            p1_end = p1_0 + fan_dir * t1_len + z_out * 0.30
            sc._add_single_feather(
                p1_0, p1_mid, p1_end,
                2.80, M2 if fi % 2 == 0 else M1, part_base + 8, n_hint, relief=RELIEF_FEATHER_BARBS,
            )


def _add_phoenix_tail_ribbon(
    sc: ItemSculptBuilder,
    pts: list[tuple[float, float, float]],
    part_base: int,
    R_tip: np.ndarray,
    ocellus_scale: float = 1.0,
) -> None:
    """Sculpt one long sweeping streaming phoenix tail ribbon plume with a glowing ember eye-spot ocellus tip!"""
    # Imperial crimson flowing ribbon with solar-gold center quill
    sc.add_spline_tube(
        pts,
        [2.0, 1.75, 1.55, 2.65 * ocellus_scale],
        [0.85, 0.72, 0.68, 0.85 * ocellus_scale],
        mat_id=M3, part_id=part_base, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8,
    )
    sc.add_spline_tube(
        pts,
        [0.62, 0.52, 0.48, 0.38],
        None, mat_id=M2, part_id=part_base + 1, n_rings=10, n_sides=6,
    )
    # Ornate Phoenix Fan Plume & Blazing Ember Eye-Spot (Ocellus) at tip!
    tip_p = np.asarray(pts[-1], dtype=np.float32)
    prev_p = np.asarray(pts[-2], dtype=np.float32)
    t_dir = tip_p - prev_p
    t_dir = t_dir / max(1e-5, float(np.linalg.norm(t_dir)))
    oc_c = tip_p + t_dir * (1.2 * ocellus_scale)

    # Outer fiery amber-orange feather fan + dark obsidian eye-ring + glowing crimson halo + radiant gold eye core!
    sc.sculpt_ellipsoid(tuple(oc_c), (3.4 * ocellus_scale, 3.8 * ocellus_scale, 1.15), M4, part_base + 2, local_rot=R_tip, relief=RELIEF_FEATHER_BARBS)
    sc.sculpt_ellipsoid(tuple(oc_c), (2.45 * ocellus_scale, 2.85 * ocellus_scale, 1.35), M7, part_base + 3, local_rot=R_tip)
    sc.sculpt_ellipsoid(tuple(oc_c), (2.05 * ocellus_scale, 2.40 * ocellus_scale, 1.55), M6, part_base + 3, local_rot=R_tip)
    sc.sculpt_ellipsoid(tuple(oc_c), (1.35 * ocellus_scale, 1.65 * ocellus_scale, 1.75), M5, part_base + 4, local_rot=R_tip)
    # Trailing flame tip flick
    sc.add_crystal_prism(tuple(oc_c + t_dir * (2.6 * ocellus_scale)), tuple(t_dir), 3.4 * ocellus_scale, 0.78 * ocellus_scale, M5, part_base + 4, n_sides=5)


def build_e10_solenne(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (1.2 if mode == "idle" else 1.0)
    if is_act:
        bob = {8: 1.0, 9: 1.4, 10: -1.6, 11: 1.2}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 14.0
        yaw_deg = math.sin(ang) * 4.5
    elif is_act:
        if col == 8:
            pitch_deg = -4.0   # Regal solar chalice wing-fold hover
        elif col == 9:
            pitch_deg = -6.0   # Explosive wing burst revealing blazing solar halo!
        elif col == 10:
            pitch_deg = 15.0   # Diving radiant supernova strike!
        else:
            pitch_deg = -5.0   # Regal rebirth hover

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    chest_y = 24.4 + bob * 0.75

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(chest_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # 1. SLEEK AERODYNAMIC PHOENIX TORSO, ARMORED SOLAR-GOLD CHEST CREST & BLAZING EMBER HEART
    def _phoenix_body(vt: float, th: float) -> tuple[float, float]:
        rx = 4.9 + 5.1 * math.sin(vt * math.pi * 0.84)
        rz = 5.2 + 4.4 * math.sin(vt * math.pi * 0.80)
        return (rx, rz)

    sc.add_lofted_shell(
        [tp(0.0, -9.2, -2.0), tp(0.0, 0.2, 0.8), tp(0.0, 10.0, 1.0)],
        _phoenix_body, M3, 10, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=18, rot_mat=R_t,
    )

    # Armored Solar-Gold Winged Chest Crest Plate (+Z front)
    sc.add_beveled_box(tp(0.0, 2.2, 6.6), (10.6, 11.6, 3.8), 1.2, M2, 12, rot_mat=R_t @ rot_x(6.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.86)
    for sx in (-1.0, 1.0):
        # Swept ivory-gold chest filigree wings hugging the breastplate
        sc.sculpt_capsule(tp(0.0, -3.2, 8.4), tp(sx * 7.8, 7.8, 5.6), 1.45, 1.60, M2, 13)
        sc.sculpt_capsule(tp(sx * 1.8, -1.6, 8.8), tp(sx * 8.6, 6.0, 4.8), 0.95, 1.10, M1, 13)
        # Solar-gold wing shoulder pauldrons!
        sc.add_beveled_box(
            tp(sx * 9.2, 7.4, -0.4), (6.6, 5.8, 7.4), 1.1, M2, 14,
            rot_mat=R_t @ rot_z(-sx * 24.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.75,
        )
        sc.add_crystal_prism(tp(sx * 10.8, 9.6, -1.4), tv((sx * 0.62, 0.72, -0.32)), 4.6, 1.05, M5, 15, n_sides=5)

    # Radiant Blazing Ember Heart nestled cleanly inside armored solar-gold chest crest!
    sc.sculpt_ellipsoid(tp(0.0, 2.6, 8.4), (3.6, 4.5, 1.5), M7, 16, local_rot=R_t)
    h_boost = 1.0 + (0.28 if col in (8, 9, 10) else 0.10 * math.sin(ang))
    sc.add_faceted_gem(tp(0.0, 2.8, 9.6), (3.1 * h_boost, 4.0 * h_boost, 1.9), M5, 17, rot_mat=R_t, n_sides=6)
    sc.add_ring_torus(tp(0.0, 2.8, 9.4), 4.0 * h_boost, 0.66, M6, 17, rot_mat=R_t, n_seg=16, n_sides=6)

    # Regal Gilded Avian Talons tucked gracefully beneath body (Y = 7 .. 18)
    for sx in (-1.0, 1.0):
        lpid = 20 if sx < 0 else 24
        leg_sw = math.sin(ang + (0.0 if sx < 0 else math.pi)) * 0.8
        hip = tp(sx * 4.4, -7.2, -0.6)
        knee = tp(sx * 5.2, -11.2 + leg_sw * 0.4, 2.2 if col != 10 else -0.8)
        foot = tp(sx * 5.0, -15.0 + leg_sw * 0.6, 0.6 if col != 10 else -2.6)
        sc.sculpt_capsule(hip, knee, 2.2, 1.55, M3, lpid, relief=RELIEF_FEATHER_BARBS)
        sc.sculpt_capsule(knee, foot, 1.35, 1.05, M1, lpid + 1)
        for tx in (-1.3, 0.0, 1.3):
            claw_end = (foot[0] + tx, foot[1] - 1.5, foot[2] + 3.0)
            sc.sculpt_capsule(foot, claw_end, 0.64, 0.20, M2, lpid + 2)

    # 2. THREE LONG SWEEPING STREAMING RIBBON TAIL PLUMES WITH GLOWING EMBER EYE-SPOTS!
    t_sw = math.sin(ang) * 2.0
    tail_spread = 1.46 if col == 8 else (1.18 if col == 9 else (0.98 if col == 10 else 1.12))
    tail_z_pull = -10.8 if is_move else (-9.8 if col == 10 else -7.8)
    oc_sc = 1.15 if col in (8, 9) else 1.02

    # Center streaming ribbon tail plume (keeps Y >= 3.2 across all 24 views!)
    c_tail = [
        tp(0.0, -8.2, -3.0),
        tp(t_sw * 0.4, -13.2, tail_z_pull * 0.65),
        tp(t_sw * 0.8, -17.2, tail_z_pull * 0.95),
        tp(t_sw * 1.0, -18.2, tail_z_pull * 1.12),
    ]
    _add_phoenix_tail_ribbon(sc, c_tail, 28, R_t @ rot_x(24.0), ocellus_scale=oc_sc)

    # Left & Right graceful S-curving ribbon tail plumes curling wide with glowing ember eye-spots!
    for sx in (-1.0, 1.0):
        tp_id = 34 if sx < 0 else 40
        side_tail = [
            tp(sx * 2.2, -8.0, -2.8),
            tp(sx * 8.6 * tail_spread + t_sw * 0.3, -12.8, tail_z_pull * 0.55),
            tp(sx * 14.6 * tail_spread + t_sw * 0.5, -15.4, tail_z_pull * 0.72),
            tp(sx * 16.0 * tail_spread + t_sw * 0.6, -11.4 if col == 8 else -16.8, tail_z_pull * 0.48 if col == 8 else tail_z_pull * 0.80),
        ]
        _add_phoenix_tail_ribbon(sc, side_tail, tp_id, R_t @ rot_y(sx * 22.0) @ rot_x(18.0), ocellus_scale=oc_sc * 0.96)

    # 3. SCULPTED IVORY-GOLD REGAL RAPTOR HEAD, CURVED BEAK & TRIPLE SWEPT FLAME CREST FEATHERS!
    neck_sw = math.sin(ang) * 0.7
    if col == 8:
        neck_pts = [tp(0.0, 8.6, 0.8), tp(0.0, 13.8, 0.2), tp(0.0, 18.6, 2.2)]
        hd_c = (0.0, 19.8, 4.2)
        hd_pitch = -6.0
        beak_open = 18.0
    elif col == 9:
        neck_pts = [tp(0.0, 8.6, 0.8), tp(0.0, 14.4, -0.4), tp(0.0, 19.6, 1.8)]
        hd_c = (0.0, 21.0, 3.8)
        hd_pitch = -10.0
        beak_open = 36.0
    elif col == 10:
        neck_pts = [tp(0.0, 8.6, 1.6), tp(0.0, 13.4, 3.6), tp(0.0, 17.6, 6.4)]
        hd_c = (0.0, 18.4, 8.6)
        hd_pitch = 16.0
        beak_open = 34.0
    else:
        neck_pts = [tp(0.0, 8.6, 1.0), tp(neck_sw * 0.4, 14.0, 0.6), tp(neck_sw, 18.8, 2.8)]
        hd_c = (neck_sw, 19.8, 4.8)
        hd_pitch = 10.0
        beak_open = 10.0 + 4.0 * max(0.0, math.sin(ang))

    sc.add_lofted_shell(
        neck_pts,
        lambda vt, th: (4.1 - 1.15 * vt, 4.2 - 1.10 * vt),
        M3, 46, relief=RELIEF_FEATHER_BARBS, n_rings=9, n_sides=14, axis_mode="frenet",
    )
    # Solar-gold royal gorget collar around neck base
    sc.add_ring_torus(tp(0.0, 9.6, 1.0), 5.0, 1.15, M2, 47, rot_mat=R_t @ rot_x(82.0), n_seg=16, n_sides=6)

    R_hd = R_t @ rot_x(hd_pitch)
    hc = np.asarray(tp(*hd_c), dtype=np.float32)

    def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = hc + R_hd @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def hv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_hd @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Sculpted Regal Ivory-Gold Raptor Skull & Forehead Diadem
    sc.sculpt_ellipsoid(hp(0.0, 1.2, 0.0), (5.0, 5.2, 5.6), M1, 48, local_rot=R_hd, relief=RELIEF_FEATHER_BARBS)
    sc.add_beveled_box(hp(0.0, 3.8, 2.4), (7.0, 2.1, 4.2), 0.6, M2, 49, rot_mat=R_hd @ rot_x(8.0), top_scale=0.78)
    sc.add_faceted_gem(hp(0.0, 4.8, 3.8), (1.35, 1.85, 1.15), M5, 49, rot_mat=R_hd, n_sides=6)

    # Deep dark recessed raptor eye-mask + blazing golden-amber phoenix eyes!
    sc.add_beveled_box(hp(0.0, 1.6, 3.2), (8.2, 2.8, 3.0), 0.55, M7, 50, rot_mat=R_hd)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(hp(sx * 3.1, 1.7, 3.5), (2.2, 1.55, 2.0), M7, 50, local_rot=R_hd)
        sc.add_beveled_box(hp(sx * 3.3, 3.2, 2.8), (3.0, 1.15, 3.8), 0.4, M2, 50, rot_mat=R_hd @ rot_z(-sx * 20.0))
        # Blazing radiant solar-gold eagle eye cleanly inset in dark obsidian eye-mask!
        sc.sculpt_ellipsoid(
            hp(sx * 3.0, 1.7, 4.7), (2.05, 1.20, 1.50), M5, 51,
            local_rot=R_hd @ rot_z(-sx * 18.0) @ rot_y(sx * 18.0),
        )
        # Swept cheek flame-feather plumes flanking ivory face
        sc.add_crystal_prism(hp(sx * 4.4, 0.4, 0.0), hv((sx * 0.72, 0.28, -0.64)), 5.0, 1.05, M4, 52, n_sides=5)

    # Curved Regal Solar-Gold Hooked Phoenix Beak (upper hooked eagle beak + articulated lower mandible!)
    bk0 = hp(0.0, 1.2, 4.6)
    bk1 = hp(0.0, 0.6, 8.6)
    bk2 = hp(0.0, -1.6, 10.6)
    sc.add_spline_tube([bk0, bk1, bk2], [2.15, 1.35, 0.28], [2.25, 1.45, 0.28], mat_id=M2, part_id=53, n_rings=8, n_sides=8)
    # Lower articulated golden beak mandible
    R_bk = R_hd @ rot_x(beak_open)
    bk_hinge = np.asarray(hp(0.0, -0.6, 3.6), dtype=np.float32)
    lb1 = tuple(bk_hinge + R_bk @ np.array([0.0, -0.8, 4.2], dtype=np.float32))
    lb2 = tuple(bk_hinge + R_bk @ np.array([0.0, -1.2, 6.0], dtype=np.float32))
    sc.add_spline_tube([tuple(bk_hinge), lb1, lb2], [1.60, 0.95, 0.24], [1.40, 0.85, 0.22], mat_id=M2, part_id=53, n_rings=6, n_sides=6)
    if beak_open >= 25.0:
        sc.sculpt_ellipsoid(hp(0.0, -0.8, 5.4), (1.7, 1.5, 1.8), M5, 53, local_rot=R_hd)

    # TRIPLE SWEPT FLAME CREST FEATHERS crowning Solenne's head!
    crest_specs = [
        (0.0, 12.2, 1.55, M5, M4),     # Center tall regal flame crest plume
        (-1.0, 10.4, 1.35, M6, M2),    # Left swept flame crest plume
        (1.0, 10.4, 1.35, M6, M2),     # Right swept flame crest plume
    ]
    for sx_c, clen, cw, m_tip_c, m_base_c in crest_specs:
        c0 = hp(sx_c * 1.8, 4.4, 0.4)
        c1 = hp(sx_c * 5.2, 8.8 + (1.4 if sx_c == 0.0 else 0.0), -3.8)
        c2 = hp(sx_c * 7.8, 10.4 + (2.4 if sx_c == 0.0 else 0.0), -9.0)
        sc.add_spline_tube([c0, c1, c2], [cw, cw * 1.15, 0.35], [0.8, 0.85, 0.25], mat_id=m_base_c, part_id=54, relief=RELIEF_FEATHER_BARBS, n_rings=8, n_sides=6)
        sc.sculpt_capsule(c1, c2, 1.05, 0.32, m_tip_c, 55)

    # 4. MASSIVE LAYERED UPWARD-SOARING GOLDEN-ORANGE-CRIMSON FIRE WINGS (3 TIERED FEATHER BANKS!)
    for sx in (-1.0, 1.0):
        wpid = 58 if sx < 0 else 70
        if mode == "idle":
            flap = math.sin(ang) * 1.8
            root_l = (sx * 5.8, 7.2, -2.4)
            arch_l = (sx * 15.2, 16.4 + flap * 0.40, -4.4)
            tip_l = (sx * 23.4, 20.6 + flap * 0.55, -5.8)
            plen, fboost, cwrap = 13.6, 1.05, 0.0
        elif is_move:
            flap = math.sin(ang) * 2.0
            root_l = (sx * 5.8, 7.2, -2.8)
            arch_l = (sx * 14.0, 15.6 + flap * 0.40, -6.6)
            tip_l = (sx * 21.6, 19.6 + flap * 0.55, -9.2)
            plen, fboost, cwrap = 13.4, 1.12, 0.0
        elif col == 8:
            # ATK:8 — Folds golden flame wings HIGH & INWARD around her head like a radiant solar chalice!
            root_l = (sx * 6.0, 7.4, -1.2)
            arch_l = (sx * 13.8, 16.4, 4.4)
            tip_l = (sx * 11.8, 22.8, 8.6)
            plen, fboost, cwrap = 13.0, 1.32, 1.0
        elif col == 9:
            # ATK:9 — Bursts massive layered phoenix wings WIDE OPEN revealing blazing solar halo crest!
            root_l = (sx * 5.8, 7.4, -2.2)
            arch_l = (sx * 16.0, 17.2, -3.2)
            tip_l = (sx * 24.4, 21.0, -3.6)
            plen, fboost, cwrap = 13.8, 1.42, 0.0
        elif col == 10:
            # ATK:10 — Diving supernova strike: massive wings swept heroically back-upward!
            root_l = (sx * 5.8, 7.2, -2.8)
            arch_l = (sx * 14.8, 16.8, -6.2)
            tip_l = (sx * 22.8, 21.0, -8.8)
            plen, fboost, cwrap = 13.4, 1.45, 0.0
        else:
            # ATK:11 — Regal rebirth hover
            root_l = (sx * 5.8, 7.4, -2.4)
            arch_l = (sx * 15.4, 16.8, -3.8)
            tip_l = (sx * 23.6, 20.8, -5.2)
            plen, fboost, cwrap = 13.6, 1.24, 0.0

        _add_phoenix_tiered_wing(
            sc, tp, tv, sx, root_l, arch_l, tip_l, wpid,
            n_primaries=9, primary_len=plen, flame_boost=fboost, chalice_wrap=cwrap,
        )

    # 5. SIGNATURE DRAMATIC FRONT ATK:8..11 SOLAR HALO CREST & HORIZONTAL SUPERNOVA FLAME WING-WAVE!
    if col == 8:
        # Glowing solar ember chalice orb pulsing inside folded golden wings above her chest!
        sc.add_ring_torus(tp(0.0, 14.5, 9.0), 5.8, 0.72, M5, 84, rot_mat=R_t @ rot_x(24.0), n_seg=18, n_sides=6)
    elif col == 9:
        # ATK:9 — BLAZING SOLAR HALO CREST bursting behind her golden crown!
        halo_c = tp(0.0, 20.2, -3.6)
        sc.add_ring_torus(halo_c, 9.6, 1.10, M5, 85, rot_mat=R_t, n_seg=24, n_sides=8)
        sc.add_ring_torus(halo_c, 7.4, 0.75, M6, 85, rot_mat=R_t, n_seg=20, n_sides=6)
        for ri in range(10):
            ra = ri * (math.tau / 10.0) + 0.15
            ray_d = tv((math.cos(ra), math.sin(ra), -0.06))
            ray_b = np.asarray(halo_c, dtype=np.float32) + np.asarray(ray_d, dtype=np.float32) * 9.3
            sc.add_crystal_prism(tuple(ray_b), ray_d, 3.6 if ri % 2 == 0 else 2.6, 0.88, M5 if ri % 2 == 0 else M6, 86, n_sides=5)
    elif col == 10:
        # ATK:10 — BOLD WIDE HORIZONTAL GOLDEN-CRIMSON FLAME WING-WAVE cleanly clear of her body (NO belly donut!)
        wave_c = tp(0.0, -0.4, -1.6)
        R_wave = R_t @ rot_x(90.0) @ rot_y(4.0)
        sc.add_ring_torus(
            wave_c, 18.8, 2.25, M5, 87,
            rot_mat=R_wave, arc_rad=math.pi * 0.80, start_rad=math.pi * 0.10, n_seg=24, n_sides=8,
        )
        sc.add_ring_torus(
            tp(0.0, -0.8, -3.2), 16.4, 1.55, M6, 88,
            rot_mat=R_wave, arc_rad=math.pi * 0.74, start_rad=math.pi * 0.13, n_seg=20, n_sides=6,
        )
        for sx in (-1.0, 1.0):
            w_p0 = tp(sx * 15.2, 0.2, 9.4)
            w_p1 = tp(sx * 22.0, 2.4, 3.8)
            w_p2 = tp(sx * 20.6, -2.0, 1.6)
            sc.sculpt_capsule(w_p0, w_p1, 1.65, 0.45, M5, 89)
            sc.sculpt_capsule(w_p0, w_p2, 1.25, 0.35, M6, 89)
    elif col == 11:
        # ATK:11 — Regal rebirth hover golden-crimson ember ring shimmering gracefully beneath talons!
        sc.add_ring_torus((0.0, 4.6, 0.0), 11.4, 0.78, M5, 90, rot_mat=rot_x(90.0), n_seg=22, n_sides=6)
        sc.add_ring_torus((0.0, 5.8, 0.0), 8.6, 0.58, M6, 90, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)


# ==============================================================================
# BESPOKE PROJECTILES (6x8 of 48x48, crisp elongated 3/4 profile, 0 clips!)
# ==============================================================================
def build_proj_s17_magma_fang(sc: ItemSculptBuilder, col: int) -> None:
    """Crisp 3/4 profile volcanic obsidian-and-lava serrated meteor fang trailing fiery embers!"""
    spin = col * 60.0
    R_pose = rot_z(-26.0) @ rot_y(58.0) @ rot_x(16.0)
    R_spin = R_pose @ rot_z(spin)

    p_tail = R_pose @ np.array([0.0, 0.0, -13.6], dtype=np.float32)
    p_mid = R_pose @ np.array([0.0, 0.0, -2.0], dtype=np.float32)
    d_fwd = R_pose @ np.array([0.0, 0.0, 1.0], dtype=np.float32)

    # Dark volcanic obsidian faceted meteor fang body
    sc.add_crystal_prism(tuple(p_tail), tuple(d_fwd), 27.0, 3.7, M1, 1, n_sides=6, tip_frac=0.54)
    # Molten glowing lava-orange razor edge core & scorching fang tip!
    sc.add_crystal_prism(tuple(p_mid), tuple(d_fwd), 16.0, 2.65, M5, 2, n_sides=6, tip_frac=0.66)
    # Volcanic-bronze forged collar ring + serrated lava fang barbs along flanks!
    sc.add_ring_torus(tuple(R_pose @ np.array([0.0, 0.0, -3.0], dtype=np.float32)), 3.8, 1.05, M2, 3, rot_mat=R_spin, n_seg=14, n_sides=6)
    for k in range(3):
        a = math.radians(spin * 0.5 + k * 120.0)
        b0 = R_pose @ np.array([math.cos(a) * 2.8, math.sin(a) * 2.8, -1.5], dtype=np.float32)
        bd = R_pose @ np.array([math.cos(a) * 0.52, math.sin(a) * 0.52, -0.85], dtype=np.float32)
        sc.add_crystal_prism(tuple(b0), tuple(bd), 6.8, 1.35, M4 if k == 0 else M6, 4, n_sides=4)

    # Rotating fiery crimson-and-orange magma ember rings wreathing the meteor fang!
    sc.add_ring_torus((0.0, 0.0, 0.0), 7.8, 1.05, M6, 5, rot_mat=R_spin @ rot_x(24.0), n_seg=18, n_sides=6)
    sc.add_ring_torus(
        tuple(R_pose @ np.array([0.0, 0.0, -7.2], dtype=np.float32)),
        5.6, 0.85, M5, 6, rot_mat=R_pose @ rot_z(-spin) @ rot_y(24.0), n_seg=16, n_sides=6,
    )


def build_proj_e10_phoenix_plume(sc: ItemSculptBuilder, col: int) -> None:
    """Crisp 3/4 profile blazing gilded crimson-gold phoenix flame feather blade!"""
    spin = col * 60.0
    R_pose = rot_z(-26.0) @ rot_y(60.0) @ rot_x(16.0)
    R_roll = R_pose @ rot_z(spin)

    p_tail = R_pose @ np.array([0.0, 0.0, -14.0], dtype=np.float32)
    p_tip = R_pose @ np.array([0.0, 0.0, 14.0], dtype=np.float32)
    p_mid = R_pose @ np.array([0.0, 0.0, 0.5], dtype=np.float32)
    d_fwd = R_pose @ np.array([0.0, 0.0, 1.0], dtype=np.float32)

    # Sculpted solar-gold central quill shaft + ivory-gold clasp collar!
    sc.sculpt_capsule(tuple(p_tail), tuple(p_tip), 0.95, 0.42, M2, 1)
    sc.add_ring_torus(tuple(R_pose @ np.array([0.0, 0.0, -7.6], dtype=np.float32)), 2.2, 0.80, M1, 2, rot_mat=R_roll, n_seg=12, n_sides=6)

    # Broad Layered Imperial-Crimson & Fiery-Orange Feather Blade Vanes!
    sc.sculpt_ellipsoid(tuple(p_mid), (5.4, 1.55, 11.2), M3, 3, local_rot=R_pose, relief=RELIEF_FEATHER_BARBS)
    sc.sculpt_ellipsoid(tuple(R_pose @ np.array([0.0, 0.0, 2.2], dtype=np.float32)), (4.0, 1.75, 8.8), M4, 4, local_rot=R_pose, relief=RELIEF_FEATHER_BARBS)
    # Blazing radiant solar-gold razor blade tip & glowing ember eye-spot ocellus!
    sc.add_crystal_prism(tuple(R_pose @ np.array([0.0, 0.0, 4.2], dtype=np.float32)), tuple(d_fwd), 10.6, 2.8, M5, 5, n_sides=6, tip_frac=0.68)
    oc_p = R_pose @ np.array([0.0, 0.0, 3.6], dtype=np.float32)
    sc.sculpt_ellipsoid(tuple(oc_p), (2.2, 2.05, 3.0), M6, 6, local_rot=R_pose)
    sc.sculpt_ellipsoid(tuple(oc_p), (1.35, 2.25, 1.9), M5, 6, local_rot=R_pose)

    # Twin swept crimson-gold flame aura wakes spinning around the feather blade!
    sc.add_ring_torus(tuple(R_pose @ np.array([0.0, 0.0, -1.8], dtype=np.float32)), 7.0, 0.92, M6, 7, rot_mat=R_roll @ rot_x(22.0), n_seg=18, n_sides=6)
    for side in (-1.0, 1.0):
        w0 = R_roll @ np.array([side * 2.2, 0.0, -6.5], dtype=np.float32)
        w1 = R_roll @ np.array([side * 6.4, 0.8, -12.8], dtype=np.float32)
        sc.sculpt_capsule(tuple(w0), tuple(w1), 1.25, 0.36, M5 if side > 0 else M6, 8)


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


def run_batch_04() -> None:
    t0 = time.perf_counter()
    print("[Batch 04] Baking S17 Magma Hydra Pyroth (12x24 of 112x112)...")
    s17_base_scale = 1.44
    s17_alb, s17_nrm, s17_emi = bake_single_boss_trio(
        "boss_s17_magma_hydra_pyroth",
        build_s17_pyroth,
        S17_PALETTES,
        S17_EMISSIVES,
        spec_mats={M1, M2, M4},
        frame_px=112,
        base_scale=s17_base_scale,
    )
    c17, h17, m17, fc17 = _measure_sheet_metrics(s17_alb, 12, 24, 112)
    eff17, pop17 = _verify_zero_scale_pop(
        "boss_s17_magma_hydra_pyroth", build_s17_pyroth, S17_PALETTES, S17_EMISSIVES, {M1, M2, M4}, 112, s17_base_scale
    )
    print(f"  -> S17 baked in {time.perf_counter() - t0:.2f}s (clips={c17}, scale_pop_cells={pop17}, eff_scale={eff17:.3f}, band0 H-fill={h17:.1f}%, max-span fill={m17:.1f}%, front W/H={fc17})")
    assert c17 == 0, f"S17 clipped {c17} cells!"
    assert pop17 == 0, f"S17 had {pop17} scale-pop cells!"

    t1 = time.perf_counter()
    print("[Batch 04] Baking E10 Cinder Phoenix Solenne (12x24 of 112x112)...")
    e10_base_scale = 1.42
    e10_alb, e10_nrm, e10_emi = bake_single_boss_trio(
        "boss_e10_cinder_phoenix_solenne",
        build_e10_solenne,
        E10_PALETTES,
        E10_EMISSIVES,
        spec_mats={M1, M2, M3},
        frame_px=112,
        base_scale=e10_base_scale,
    )
    c10, h10, m10, fc10 = _measure_sheet_metrics(e10_alb, 12, 24, 112)
    eff10, pop10 = _verify_zero_scale_pop(
        "boss_e10_cinder_phoenix_solenne", build_e10_solenne, E10_PALETTES, E10_EMISSIVES, {M1, M2, M3}, 112, e10_base_scale
    )
    print(f"  -> E10 baked in {time.perf_counter() - t1:.2f}s (clips={c10}, scale_pop_cells={pop10}, eff_scale={eff10:.3f}, band0 H-fill={h10:.1f}%, max-span fill={m10:.1f}%, front W/H={fc10})")
    assert c10 == 0, f"E10 clipped {c10} cells!"
    assert pop10 == 0, f"E10 had {pop10} scale-pop cells!"

    print("[Batch 04] Baking bespoke projectiles (6x8 of 48x48) & bespoke sigils (128x128)...")
    p_s17 = bake_boss_projectile_trio(
        "vfx_boss_s17_magma_fang",
        build_proj_s17_magma_fang,
        S17_PALETTES,
        S17_EMISSIVES,
        spec_mats={M1, M2, M4},
    )
    p_e10 = bake_boss_projectile_trio(
        "vfx_boss_e10_phoenix_plume",
        build_proj_e10_phoenix_plume,
        E10_PALETTES,
        E10_EMISSIVES,
        spec_mats={M1, M2, M3},
    )
    cp17, _, _, _ = _measure_sheet_metrics(Image.open(p_s17).convert("RGBA"), 6, 8, 48)
    cp10, _, _, _ = _measure_sheet_metrics(Image.open(p_e10).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectiles verified: S17 clips={cp17}, E10 clips={cp10}")
    assert cp17 == 0 and cp10 == 0, f"Projectile border clip! S17={cp17}, E10={cp10}"

    sig_s17 = bake_boss_sigil_png(
        "sigil_s17.png",
        primary_rgb=(245, 92, 24),
        secondary_rgb=(250, 204, 58),
        n_points=6,
        gear_notches=12,
        sigil_style="magma_hydra_sigil",
    )
    sig_e10 = bake_boss_sigil_png(
        "sigil_e10.png",
        primary_rgb=(248, 134, 34),
        secondary_rgb=(252, 218, 76),
        n_points=12,
        gear_notches=16,
        sigil_style="phoenix_sun_sigil",
    )

    board_p = render_boss_batch_turnaround_board(
        4,
        [
            ("boss_s17_magma_hydra_pyroth", "S17 Cự Xà Đa Đầu Dung Nham Pyroth", 112, s17_alb, s17_nrm, s17_emi, p_s17, sig_s17),
            ("boss_e10_cinder_phoenix_solenne", "E10 Phượng Hoàng Tro Tàn Solenne", 112, e10_alb, e10_nrm, e10_emi, p_e10, sig_e10),
        ],
    )
    print(f"[Batch 04] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_04()
