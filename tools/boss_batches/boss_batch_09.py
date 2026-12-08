"""Batch 09 Expansion Boss Baker (S21 Storm Dragon Zephyrus).

Bakes:
  - assets/creatures/boss_s21_storm_dragon_zephyrus_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_s21_tempest_harpoon_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_s21.png (128x128, storm_compass_sigil)
  - exports/turnaround_boss_batch_09.png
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
    RELIEF_SCALES,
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
from lib_boss_sculptor import _compute_smooth_vertex_normals, eval_catmull_rom

M7 = 7  # Storm-cumulus clouds, gleaming steel-ivory dragon horns, fangs, wind-talons & spinning turbine blades
M8 = 8  # Deep storm-iron dark recesses (dragon eye sockets, roaring maw cavity, compass housing, turbine intakes)


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    act_map = {8: 0.55, 9: 0.96, 10: 1.0, 11: 0.48}
    rec_map = {8: -0.58, 9: -0.90, 10: 1.0, 11: 0.38}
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
# BOSS S21: STORM DRAGON ZEPHYRUS ("Thiên Long Bão Tố Zephyrus")
# Majestic Skyship-Armored Tempest Dragon with sweeping azure-turquoise &
# brass-armored serpentine dragon body coiled over a swirling golden-cyan
# cyclone cloud-vortex, horned crowned dragon head with electric-amber eyes &
# skyship brass crest, twin colossal Brass-Strutted Sky-Sail Dragon Wings
# studded with spinning miniature aether turbines & crackling cyan lightning
# filaments, golden compass-rose tempest heart on chest, and twin armored
# wind-talon forelimbs!
# ==============================================================================
S21_PALETTES = {
    M1: "chrono_teal",   # Azure-turquoise overlapping dragon scales (serpentine body, chest, neck, horned head, forelimbs)
    M2: "brass",         # Skyship gilded brass armor, wing struts/yardarms, compass-rose bezel, turbine shrouds, crown crest
    M3: "chrono_navy",   # Deep storm-cobalt skyship hull plates, thunderhead cloud shadows, sail trim & dorsal fins
    M4: "parchment",     # Nautical skyship storm-canvas wing sails (non-emissive matte cream-gold cloth!)
    M5: "cyan_core",     # HDR Emissive #1: Saturated electric-cyan lightning filaments, cyclone arcs, storm orbs & lances
    M6: "gold_core",     # HDR Emissive #2: Saturated storm-amber dragon eyes, compass-rose heart core & turbine hubs
    M7: "glass_ice",     # Non-emissive swirling storm cumulus cloud puffs, gleaming ivory-steel horns, fangs, talons & blades
    M8: "dark_steel",    # Deep recessed storm-iron shadows (eye sockets, roaring maw recess, compass vault, turbine intakes)
}
S21_EMISSIVES = {
    M5: ((46, 226, 255), (14, 152, 236)),   # Crisp saturated electric cyan (ZERO white washout!)
    M6: ((255, 204, 58), (224, 126, 18)),   # Crisp saturated storm amber-gold (ZERO white washout!)
}


def _add_mini_aether_turbine(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    radius: float,
    spin_deg: float,
    part_base: int,
    overdrive: float = 0.0,
) -> tuple[float, float, float]:
    """Sculpt a riveted brass skyship Aether Turbine nacelle with 4 spinning steel blades & glowing core."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def lp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def lv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Brass cylindrical housing & front/rear flanged rings (local Z is turbine thrust axis!)
    sc.sculpt_capsule(
        lp(0.0, 0.0, -radius * 0.65), lp(0.0, 0.0, radius * 0.44),
        radius * 0.88, radius * 0.98, M2, part_base, flat_caps=True, relief=RELIEF_FLUTED_ARMOR,
    )
    sc.add_ring_torus(lp(0.0, 0.0, radius * 0.44), radius * 1.04, radius * 0.25, M2, part_base, rot_mat=R, n_seg=14, n_sides=6)
    sc.add_ring_torus(lp(0.0, 0.0, -radius * 0.58), radius * 0.92, radius * 0.22, M3, part_base, rot_mat=R, n_seg=12, n_sides=5)
    # Recessed dark-steel intake bore
    sc.sculpt_ellipsoid(lp(0.0, 0.0, radius * 0.42), (radius * 0.80, radius * 0.80, radius * 0.34), M8, part_base + 1, local_rot=R)

    # 4 Spinning silver-steel propeller blades inside the brass shroud!
    for bi in range(4):
        ba = math.radians(spin_deg + bi * 90.0)
        ca, sa = math.cos(ba), math.sin(ba)
        b_p0 = lp(ca * radius * 0.22, sa * radius * 0.22, radius * 0.52)
        b_p1 = lp(ca * radius * 0.90, sa * radius * 0.90, radius * 0.60)
        sc.sculpt_capsule(b_p0, b_p1, radius * 0.16, radius * 0.24, M7, part_base + 2)

    # Glowing storm-amber turbine hub spinner + aft cyan aether plasma exhaust!
    hub_s = 1.0 + overdrive * 0.38
    sc.add_faceted_gem(
        lp(0.0, 0.0, radius * 0.72),
        (radius * 0.42 * hub_s, radius * 0.42 * hub_s, radius * 0.54 * hub_s),
        M6, part_base + 3, rot_mat=R, n_sides=6,
    )
    if overdrive > 0.22:
        sc.add_crystal_prism(
            lp(0.0, 0.0, -radius * 0.68),
            lv(0.0, 0.0, -1.0),
            radius * (1.40 + overdrive * 1.35),
            radius * (0.44 + overdrive * 0.14),
            M5, part_base + 4, n_sides=6, tip_frac=0.65,
        )
    return lp(0.0, 0.0, radius * 0.84)


def _add_lightning_filament(
    sc: ItemSculptBuilder,
    p_start: tuple[float, float, float],
    p_end: tuple[float, float, float],
    jitter_axis: tuple[float, float, float],
    amp: float,
    radius: float,
    mat_id: int,
    part_id: int,
    phase_seed: float = 0.0,
) -> None:
    """Sculpt a sharp jagged electric-cyan/amber lightning filament arcing cleanly between two 3D points."""
    a = np.asarray(p_start, dtype=np.float32)
    b = np.asarray(p_end, dtype=np.float32)
    j = np.asarray(jitter_axis, dtype=np.float32)
    jn = float(np.linalg.norm(j))
    j = j / max(1e-5, jn)
    d = b - a
    dn = float(np.linalg.norm(d))
    if dn < 1e-4:
        return
    perp = np.cross(d / dn, j)
    pn = float(np.linalg.norm(perp))
    perp = perp / max(1e-5, pn)

    pts = [tuple(a)]
    n_kinks = 5
    for k in range(1, n_kinks):
        u = k / float(n_kinks)
        env = math.sin(u * math.pi)
        sign = 1.0 if (k % 2 == 1) else -1.0
        off_j = sign * amp * env * (0.72 + 0.28 * math.sin(phase_seed + k * 2.1))
        off_p = -sign * amp * 0.42 * env * math.cos(phase_seed + k * 1.7)
        pk = a * (1.0 - u) + b * u + j * off_j + perp * off_p
        pts.append((float(pk[0]), float(pk[1]), float(pk[2])))
    pts.append(tuple(b))
    for i in range(len(pts) - 1):
        r0 = radius * (1.0 - 0.16 * (i / float(len(pts))))
        r1 = radius * (1.0 - 0.16 * ((i + 1) / float(len(pts))))
        sc.sculpt_capsule(pts[i], pts[i + 1], r0, r1, mat_id, part_id)


def _add_skyship_sail_dragon_wing(
    sc: ItemSculptBuilder,
    root: tuple[float, float, float],
    rot_mat: np.ndarray,
    side: float,
    part_base: int,
    spread: float = 1.0,
    lift_y: float = 0.0,
    z_sweep: float = 1.0,
    turbine_spin: float = 0.0,
    bolt_boost: float = 0.0,
    turbine_sky_jet: bool = False,
) -> tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]]:
    """Sculpt a colossal Brass-Strutted Sky-Sail Dragon Wing with spinning Aether Turbines & cyan lightning!"""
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
    # Taller majestic sweep + deeper -Z aft sweep so Side views (Y2/Y6) & 3/4 views look EPIC!
    elbow = np.array([5.0 * sp, 4.8 + lift_y * 2.5, -4.4 * zs], dtype=np.float32)
    wrist = np.array([10.4 * sp, 12.2 + lift_y * 4.2, -6.8 * zs], dtype=np.float32)
    flank = np.array([1.2, -11.2 + lift_y * 1.6, -3.4 * zs], dtype=np.float32)

    p_root = wp(0.0, 0.0, 0.0)
    p_elbow = wp(float(elbow[0]), float(elbow[1]), float(elbow[2]))
    p_wrist = wp(float(wrist[0]), float(wrist[1]), float(wrist[2]))
    p_flank = wp(float(flank[0]), float(flank[1]), float(flank[2]))

    # 1. Heavy Azure-Scaled & Brass-Strutted Dragon Wing Arm + Skyship Yardarm Leading Spar!
    sc.add_spline_tube(
        [p_root, p_elbow, p_wrist],
        [1.76, 1.50, 1.26], None,
        mat_id=M2, part_id=part_base, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8,
    )
    sc.sculpt_capsule(p_root, p_elbow, 1.50, 1.26, M1, part_base, relief=RELIEF_SCALES)
    for jp, jr in ((p_elbow, 1.70), (p_wrist, 1.58)):
        sc.add_ring_torus(jp, jr, 0.44, M2, part_base + 1, rot_mat=R @ rot_y(90.0), n_seg=12, n_sides=6)
        sc.sculpt_ellipsoid(jp, (jr * 0.72, jr * 0.72, jr * 0.72), M3, part_base + 1, local_rot=R)

    # Swept Skyship Brass Bowsprit-Claw Finial crowning the Wing Wrist Apex!
    claw_m = wp(float(wrist[0]) + 1.0, float(wrist[1]) + 2.5, float(wrist[2]) + 1.2)
    claw_t = wp(float(wrist[0]) + 2.2, float(wrist[1]) + 4.0, float(wrist[2]) + 2.2)
    sc.add_spline_tube([p_wrist, claw_m, claw_t], [0.92, 0.58, 0.20], None, mat_id=M7, part_id=part_base + 2, n_rings=7, n_sides=6)
    sc.add_crystal_prism(p_wrist, wv(0.26, 0.92, 0.25), 3.2, 0.70, M2, part_base + 2, n_sides=4, tip_frac=0.72)

    # 2. TWIN SPINNING MINIATURE AETHER TURBINES mounted along each Brass Wing Spar!
    t_rot_primary = (R @ rot_x(-84.0)) if turbine_sky_jet else (R @ rot_y(side * 12.0) @ rot_x(-6.0))
    t_rot_outer = (R @ rot_x(-86.0)) if turbine_sky_jet else (R @ rot_y(side * 18.0) @ rot_x(-4.0))
    p_turb1 = wp(float(elbow[0]) + 0.5, float(elbow[1]) + 1.7, float(elbow[2]) + 1.9)
    mid_ew = 0.44 * elbow + 0.56 * wrist
    p_turb2 = wp(float(mid_ew[0]) + 0.7, float(mid_ew[1]) + 2.1, float(mid_ew[2]) + 1.8)
    t1_noz = _add_mini_aether_turbine(
        sc, p_turb1, t_rot_primary, radius=2.22, spin_deg=turbine_spin * side,
        part_base=part_base + 3, overdrive=0.95 if turbine_sky_jet else bolt_boost * 0.75,
    )
    t2_noz = _add_mini_aether_turbine(
        sc, p_turb2, t_rot_outer, radius=1.72, spin_deg=-turbine_spin * side * 1.35 + 45.0,
        part_base=part_base + 8, overdrive=0.95 if turbine_sky_jet else bolt_boost * 0.75,
    )

    # 3. Four Sweeping Brass-Strutted Sky-Sail Finger Ribs + Crackling Cyan Lightning Filaments!
    f_specs = [
        (4.3 * sp, 1.5 + lift_y * 1.6, -2.8 * zs, 7.6 * sp, -2.0 + lift_y * 2.4, -6.2 * zs),
        (3.9 * sp, -3.8 + lift_y * 1.2, -2.5 * zs, 6.8 * sp, -11.4 + lift_y * 1.8, -5.6 * zs),
        (2.2 * sp, -7.8 + lift_y * 0.8, -2.1 * zs, 3.8 * sp, -17.2 + lift_y * 1.4, -4.5 * zs),
        (0.4 * sp, -9.4 + lift_y * 0.6, -1.5 * zs, 0.8 * sp, -18.2 + lift_y * 1.1, -3.2 * zs),
    ]
    finger_curves: list[np.ndarray] = []
    outer_tip_world = p_wrist

    for fi, (mdx, mdy, mdz, tdx, tdy, tdz) in enumerate(f_specs):
        p_m = wp(float(wrist[0]) + mdx, float(wrist[1]) + mdy, float(wrist[2]) + mdz)
        p_t = wp(float(wrist[0]) + tdx, float(wrist[1]) + tdy, float(wrist[2]) + tdz)
        if fi == 0:
            outer_tip_world = p_t
        P_f, _, _, _, _ = eval_catmull_rom([p_wrist, p_m, p_t], 8)
        finger_curves.append(P_f)
        sc.add_spline_tube(
            [p_wrist, p_m, p_t],
            [0.88, 0.60, 0.28], None,
            mat_id=M2 if fi in (0, 2) else M3, part_id=part_base + 13, n_rings=8, n_sides=6,
        )
        sc.sculpt_ellipsoid(p_m, (0.74, 0.74, 0.74), M2, part_base + 13, local_rot=R)
        if fi in (0, 1) or bolt_boost > 0.45:
            bolt_r = 0.30 + bolt_boost * 0.24
            _add_lightning_filament(
                sc, p_turb2 if fi == 0 else p_m, p_t,
                wv(0.0, 0.4, 0.9), amp=0.95 + bolt_boost * 0.55,
                radius=bolt_r, mat_id=M5, part_id=part_base + 14,
                phase_seed=fi * 1.7 + turbine_spin * 0.04,
            )

    _add_lightning_filament(
        sc, p_turb1, p_turb2, wv(0.2, 0.8, 0.5),
        amp=0.82 + bolt_boost * 0.40, radius=0.28 + bolt_boost * 0.20,
        mat_id=M5, part_id=part_base + 14, phase_seed=turbine_spin * 0.05 + side,
    )

    p_mid_flank = wp(float(elbow[0]) * 0.55, float(elbow[1]) - 5.4, float(elbow[2]) - 1.2)
    P_flank, _, _, _, _ = eval_catmull_rom([p_wrist, p_mid_flank, p_flank], 8)
    finger_curves.append(P_flank)

    # 4. Taut Scalloped Skyship Canvas Sky-Sail Membranes (Matte Parchment Cloth M4 + Cobalt Edge Trim M3!)
    n_u, n_v = 7, 8
    camber_dir = R @ np.array([0.0, 0.0, 1.0], dtype=np.float32)
    for pi in range(4):
        cA = finger_curves[pi]
        cB = finger_curves[pi + 1]
        verts = np.zeros((n_v * n_u, 3), dtype=np.float32)
        v_uvw = np.zeros_like(verts)
        for iv in range(n_v):
            v = iv / float(n_v - 1)
            for iu in range(n_u):
                u = iu / float(n_u - 1)
                scallop = (v * v) * math.sin(u * math.pi) * 0.26
                v_eff = max(0.0, v - scallop)
                fv = v_eff * (n_v - 1)
                k0 = min(n_v - 2, int(fv))
                fk = fv - k0
                pa = cA[k0] * (1.0 - fk) + cA[k0 + 1] * fk
                pb = cB[k0] * (1.0 - fk) + cB[k0 + 1] * fk
                p_mix = pa * (1.0 - u) + pb * u
                p_mix = p_mix + camber_dir * (math.sin(u * math.pi) * math.sin(v * math.pi) * 1.35)
                verts[iv * n_u + iu] = p_mix
                v_uvw[iv * n_u + iu] = (v * 18.0, u * 12.0, pi * 4.0)

        tris = []
        for iv in range(n_v - 1):
            for iu in range(n_u - 1):
                a = iv * n_u + iu
                tris.append((a, a + 1, a + n_u + 1))
                tris.append((a, a + n_u + 1, a + n_u))
        t_arr = np.asarray(tris, dtype=np.int32)
        vn = _compute_smooth_vertex_normals(verts, t_arr)
        sc.add_smooth_mesh(
            verts, t_arr, vn,
            mat_id=M4, part_id=part_base + 15 + pi,
            relief=RELIEF_BROCADE, v_uvw=v_uvw, double_sided=True,
        )
        edge_pts = [tuple(verts[(n_v - 1) * n_u + iu]) for iu in range(0, n_u, 2)]
        sc.add_spline_tube(edge_pts, [0.42, 0.48, 0.48, 0.42], None, mat_id=M3, part_id=part_base + 19, n_rings=6, n_sides=5)

    return outer_tip_world, p_wrist, t1_noz


def _add_zephyrus_dragon_head(
    sc: ItemSculptBuilder,
    tp: Callable[[float, float, float], tuple[float, float, float]],
    tv: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    R_t: np.ndarray,
    col: int,
    ang: float,
    is_move: bool,
    part_base: int,
) -> tuple[float, float, float]:
    """Sculpt Zephyrus's sinuous armored dragon neck, fierce crowned dragon head, electric-amber eyes & brass crest!"""
    head_yaw = 0.0
    if col == 8:
        # ATK:8 — Proudly rears dragon neck high & regal, horned head 100% unobstructed!
        neck_pts = [tp(0.0, 6.2, 1.0), tp(0.0, 11.8, -0.2), tp(0.0, 16.8, 2.2)]
        head_c_l = (0.0, 18.0, 5.2)
        head_pitch = 4.0
        jaw_open = 24.0
    elif col == 9:
        # ATK:9 — Head held high & roaring fiercely above the chest cyclone compass supernova!
        neck_pts = [tp(0.0, 6.2, 1.0), tp(0.0, 11.6, 0.0), tp(0.0, 16.4, 2.4)]
        head_c_l = (0.0, 17.6, 5.4)
        head_pitch = 6.0
        jaw_open = 46.0
    elif col == 10:
        # ATK:10 — Lunges jaws forward snapping wide open roaring over the sweeping twin-arc gale crescent!
        neck_pts = [tp(0.0, 6.0, 1.6), tp(0.0, 10.6, 4.2), tp(0.0, 14.2, 7.2)]
        head_c_l = (0.0, 14.8, 9.6)
        head_pitch = 10.0
        jaw_open = 54.0
    elif col == 11:
        # ATK:11 — Coils neck skyward roaring boldly FORWARD between the twin vertical turbine storm lances!
        neck_pts = [tp(0.0, 6.6, 0.8), tp(0.0, 12.2, -0.4), tp(0.0, 17.4, 2.0)]
        head_c_l = (0.0, 18.6, 4.8)
        head_pitch = 6.0   # Keeps fierce eyes, brass crest & roaring jaws squarely facing viewer!
        jaw_open = 40.0
    else:
        neck_sw = math.sin(ang) * (0.75 if is_move else 0.55)
        neck_pts = [tp(0.0, 6.2, 1.0), tp(neck_sw * 0.4, 11.4, 0.4), tp(neck_sw, 16.0, 3.2)]
        head_c_l = (neck_sw, 16.8, 6.2)
        head_pitch = 12.0 if is_move else 10.0
        jaw_open = 18.0 + 4.0 * max(0.0, math.sin(ang))

    # 1. Sinuous Azure-Turquoise Armored Dragon Neck with Brass Throat Gorget & Dorsal Keel Fins
    sc.add_lofted_shell(
        neck_pts,
        lambda vt, th: (3.35 - 0.72 * vt, 3.55 - 0.65 * vt),
        M1, part_base, relief=RELIEF_SCALES, n_rings=10, n_sides=14, axis_mode="frenet",
    )
    P_nk, _, _, _, _ = eval_catmull_rom(neck_pts, 5)
    for ni in range(1, 4):
        sc.sculpt_ellipsoid(
            (float(P_nk[ni][0]), float(P_nk[ni][1]), float(P_nk[ni][2]) + 2.35),
            (2.45 - ni * 0.18, 1.25, 1.35), M2, part_base + 1, local_rot=R_t,
        )
        sc.add_crystal_prism(
            (float(P_nk[ni][0]), float(P_nk[ni][1]) + 0.4, float(P_nk[ni][2]) - 2.2),
            tv((0.0, 0.46, -0.88)), 3.4, 0.76, M2 if ni % 2 == 1 else M3, part_base + 2, n_sides=4,
        )

    # 2. Fierce Crowned Tempest Dragon Skull, Skyship Brass Prow-Snout & Electric-Amber Eyes!
    R_hd = R_t @ rot_y(head_yaw) @ rot_x(head_pitch)
    hc = np.asarray(tp(*head_c_l), dtype=np.float32)

    def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = hc + R_hd @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def hv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_hd @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Broad Armored Azure Dragon Cranium & Sculpted Elongated Snout (strong side-profile!)
    sc.add_beveled_box(hp(0.0, 1.1, 0.2), (8.2, 5.1, 7.2), 1.05, M1, part_base + 3, rot_mat=R_hd, relief=RELIEF_SCALES, top_scale=0.84)
    sc.add_beveled_box(hp(0.0, 2.0, 4.2), (5.8, 2.8, 6.8), 0.75, M1, part_base + 4, rot_mat=R_hd @ rot_x(5.0), relief=RELIEF_SCALES, top_scale=0.72)
    # Gilded Skyship Brass Armored Nose-Bridge & Upturned Brass Prow-Horn!
    sc.add_beveled_box(hp(0.0, 3.0, 4.6), (3.2, 1.38, 5.8), 0.35, M2, part_base + 5, rot_mat=R_hd @ rot_x(5.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.72)
    sc.add_crystal_prism(hp(0.0, 3.15, 7.2), hv((0.0, 0.68, 0.73)), 3.0, 0.76, M2, part_base + 5, n_sides=4, tip_frac=0.75)

    # Deep Dark-Steel Eye-Mask & Recessed Sockets so Blazing Electric-Amber Dragon Eyes POP!
    sc.add_beveled_box(hp(0.0, 1.85, 3.4), (8.0, 2.60, 2.8), 0.45, M8, part_base + 6, rot_mat=R_hd)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(hp(sx * 3.15, 1.95, 3.35), (2.15, 1.56, 1.95), M8, part_base + 6, local_rot=R_hd)
        sc.add_beveled_box(hp(sx * 3.30, 3.55, 2.40), (2.90, 1.10, 4.10), 0.35, M2, part_base + 7, rot_mat=R_hd @ rot_z(-sx * 24.0))
        # Blazing Saturated Electric-Amber Slit Dragon Eye!
        sc.sculpt_ellipsoid(
            hp(sx * 3.18, 1.98, 4.28), (1.82, 1.05, 1.38),
            M6, part_base + 8, local_rot=R_hd @ rot_z(-sx * 20.0) @ rot_y(sx * 16.0),
        )
        # Flared Skyship Brass Cheek-Rudder Fins
        sc.add_crystal_prism(hp(sx * 4.0, 0.3, -0.4), hv((sx * 0.74, 0.16, -0.65)), 4.4, 0.90, M2, part_base + 9, n_sides=4)
        sc.add_crystal_prism(hp(sx * 3.6, -0.6, -0.8), hv((sx * 0.68, -0.22, -0.70)), 3.4, 0.68, M3, part_base + 9, n_sides=4)

        # Grand Swept Twin Dragon Horns (Ivory-Steel M7 banded with Brass Collars M2!)
        h0 = hp(sx * 2.65, 3.55, -0.5)
        h1 = hp(sx * 6.05, 6.45, -3.6)
        h2 = hp(sx * 8.45, 8.40, -7.0)
        sc.add_spline_tube([h0, h1, h2], [1.62, 1.05, 0.30], None, mat_id=M7, part_id=part_base + 10, n_rings=9, n_sides=6)
        sc.add_ring_torus(h0, 1.70, 0.44, M2, part_base + 11, rot_mat=R_hd @ rot_y(sx * 35.0), n_seg=12, n_sides=5)
        sc.add_ring_torus(h1, 1.18, 0.34, M2, part_base + 11, rot_mat=R_hd @ rot_y(sx * 40.0), n_seg=10, n_sides=5)
        sc.add_crystal_prism(h1, hv((sx * 0.46, 0.86, -0.20)), 3.1, 0.60, M2, part_base + 11, n_sides=4)

    # 3. ICONIC SKYSHIP BRASS ADMIRAL CREST CROWN & ELECTRIC-CYAN STORM GEM ON BROW!
    sc.add_beveled_box(hp(0.0, 3.95, 0.9), (3.5, 1.55, 4.8), 0.40, M2, part_base + 12, rot_mat=R_hd, relief=RELIEF_FLUTED_ARMOR)
    crest_specs = [
        (0.0, 1.9, 5.6, 0.98, (0.0, 0.96, 0.28), M2),
        (-1.50, 0.6, 4.4, 0.74, (-0.28, 0.94, 0.16), M2),
        (1.50, 0.6, 4.4, 0.74, (0.28, 0.94, 0.16), M2),
        (0.0, -1.0, 4.6, 0.80, (0.0, 0.84, -0.54), M3),
    ]
    for cx_s, cz_s, clen, crad, cdir, cmat in crest_specs:
        sc.add_crystal_prism(hp(cx_s, 4.4, cz_s), hv(cdir), clen, crad, cmat, part_base + 12, n_sides=4, tip_frac=0.80)
    gem_s = 1.24 if col in (8, 9, 10, 11) else 1.0 + 0.05 * math.sin(ang)
    sc.add_faceted_gem(hp(0.0, 5.2, 2.55), (1.34 * gem_s, 1.72 * gem_s, 0.98), M5, part_base + 13, rot_mat=R_hd, n_sides=6)

    # 4. Deep Recessed Dark-Steel Roaring Maw + Articulated Dropping Lower Jaw + Gleaming Fangs!
    maw_h = 3.7 if col in (9, 10, 11) else 2.2
    sc.sculpt_ellipsoid(hp(0.0, -1.0 if col in (9, 10) else 0.0, 3.8), (4.2, maw_h, 3.6), M8, part_base + 14, local_rot=R_hd)
    R_jaw = R_hd @ rot_x(jaw_open)
    jaw_hinge = np.asarray(hp(0.0, -0.5, 0.5), dtype=np.float32)

    def jp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = jaw_hinge + R_jaw @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    sc.add_beveled_box(jp(0.0, -1.35, 3.5), (5.2, 2.0, 6.0), 0.62, M1, part_base + 15, rot_mat=R_jaw, top_scale=0.80)
    sc.add_crystal_prism(jp(0.0, -2.05, 6.1), tuple(R_jaw @ np.array([0.0, -0.45, 0.89], dtype=np.float32)), 2.5, 0.70, M2, part_base + 15, n_sides=4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(hp(sx * 2.05, 0.85, 6.1), hp(sx * 1.95, -1.10, 6.35), 0.58, 0.16, M7, part_base + 16)
        sc.sculpt_capsule(jp(sx * 1.72, -0.25, 5.4), jp(sx * 1.66, 1.25, 5.7), 0.50, 0.15, M7, part_base + 16)

    maw_c = hp(0.0, -1.4, 5.0)
    if col == 10:
        sc.sculpt_ellipsoid(maw_c, (1.95, 1.60, 1.95), M5, part_base + 17, local_rot=R_hd)
        sc.sculpt_ellipsoid(maw_c, (1.12, 1.00, 1.12), M6, part_base + 17, local_rot=R_hd)
    return maw_c


def build_s21_zephyrus(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (0.80 if mode == "idle" else 0.65)
    if is_act:
        bob = {8: 0.4, 9: 0.1, 10: -0.9, 11: 0.9}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 10.5
        yaw_deg = math.sin(ang) * 4.5
    elif is_act:
        if col == 8:
            pitch_deg = -4.0   # Proud dragon rear spreading wings wide & gathering twin storm orbs!
            yaw_deg = 0.0
        elif col == 9:
            pitch_deg = -2.5   # Colossal lightning-wing X-span + chest compass supernova burst!
            yaw_deg = 0.0
        elif col == 10:
            pitch_deg = 11.0   # Forward lunge jaws & claws unleashing sweeping twin-arc electric gale crescent!
            yaw_deg = 4.0
        else:
            pitch_deg = -4.5   # Coils skyward with twin thunder-turbine wing jets firing vertical storm lances!
            yaw_deg = 0.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    # Centered vertical stature: cyclone vortex down to y ~ +2.6, horned crown / storm lances up to y ~ +43.8!
    core_y = 20.2 + bob * 0.55

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(core_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # ==========================================================================
    # 1. SWEEPING SERPENTINE DRAGON BODY COILED OVER SWIRLING GOLDEN-CYAN CYCLONE CLOUD-VORTEX!
    # ==========================================================================
    swirl_ph = ang + (col * 0.55 if is_act else 0.0)
    coil_lift = 1.6 if col == 11 else (0.0 if not is_move else -0.6)

    # Central Swirling Thunderhead Funnel Core (deep storm-cobalt M3 tapering down to y ~ -18.5!)
    vortex_pts = []
    vortex_rx = []
    vortex_rz = []
    for vi in range(8):
        u = vi / 7.0
        vy = -5.4 - u * 12.2 + coil_lift * (1.0 - u)
        vx = math.sin(swirl_ph + u * 3.6) * (1.6 * u)
        vz = -1.2 - u * 2.4 + math.cos(swirl_ph + u * 3.6) * (1.5 * u)
        vortex_pts.append(tp(vx, vy, vz))
        vortex_rx.append(4.8 * (1.0 - u * 0.80))
        vortex_rz.append(4.4 * (1.0 - u * 0.80))
    sc.add_spline_tube(vortex_pts, vortex_rx, vortex_rz, mat_id=M3, part_id=10, n_rings=16, n_sides=10)

    # Billowing Volumetric Storm-Cumulus Cloud Collar Ring (M7 cool clouds + M3 shadowed thunderhead undersides!)
    for ci in range(8):
        ca = swirl_ph * 0.65 + ci * (math.tau / 8.0)
        cr = 5.6 + 0.75 * math.sin(ci * 2.0)
        cy = -8.6 + math.sin(ca * 2.0) * 1.1 + coil_lift * 0.4
        cx, cz = math.cos(ca) * cr, math.sin(ca) * cr - 1.0
        sc.sculpt_ellipsoid(tp(cx, cy + 0.55, cz), (2.80, 1.98, 2.65), M7, 11, local_rot=R_t)
        sc.sculpt_ellipsoid(tp(cx * 0.92, cy - 0.85, cz * 0.92), (2.50, 1.48, 2.35), M3, 11, local_rot=R_t)
    for ci in range(5):
        ca = -swirl_ph * 0.85 + ci * (math.tau / 5.0)
        cr = 3.5
        cy = -13.4 + coil_lift * 0.25
        sc.sculpt_ellipsoid(tp(math.cos(ca) * cr, cy, math.sin(ca) * cr - 1.6), (2.10, 1.38, 2.00), M7, 12, local_rot=R_t)

    # Sweeping Azure-Turquoise & Brass-Armored Serpentine Dragon Body & Tail (sweeps deeper -Z for EPIC Side views!)
    tail_sw = math.sin(ang) * 1.4 if not is_act else (2.2 if col == 10 else (-1.4 if col == 8 else 0.6))
    serp_pts = [
        tp(0.0, -4.6, -0.8),
        tp(4.0 + tail_sw * 0.3, -8.4, 2.0),
        tp(6.2 + tail_sw * 0.5, -13.0, -2.4),
        tp(0.2 + tail_sw * 0.4, -15.6, -8.8),
        tp(-6.4 + tail_sw * 0.5, -12.0 + coil_lift * 0.7, -10.8),
        tp(-9.2 + tail_sw * 0.7, -6.2 + coil_lift * 1.6, -9.8),
    ]
    sc.add_lofted_shell(
        serp_pts,
        lambda vt, th: (
            max(1.10, 4.05 * (1.0 - 0.66 * (vt ** 1.15))),
            max(1.00, 3.65 * (1.0 - 0.64 * (vt ** 1.15))),
        ),
        M1, 13, relief=RELIEF_SCALES, n_rings=16, n_sides=12, axis_mode="frenet",
    )
    P_serp, _, _, _, _ = eval_catmull_rom(serp_pts, 8)
    for si in (1, 3, 5):
        r_ring = 3.5 - si * 0.38
        sc.add_ring_torus(tuple(P_serp[si]), r_ring, 0.54, M2, 14, rot_mat=R_t @ rot_x(58.0) @ rot_y(si * 28.0), n_seg=14, n_sides=5)
    # Skyship Brass Rudder-Spade & Electric-Cyan Lightning Fork flicking off the swept tail!
    t_tip = serp_pts[-1]
    t_dir = tv((-0.56, 0.58, -0.58))
    sc.add_crystal_prism(t_tip, t_dir, 4.8, 1.42, M2, 15, n_sides=4, tip_frac=0.65)
    sc.add_crystal_prism(t_tip, tv((-0.24, 0.84, -0.48)), 3.5, 0.78, M3, 15, n_sides=4)
    sc.add_crystal_prism(
        (t_tip[0] + t_dir[0] * 1.8, t_tip[1] + t_dir[1] * 1.8, t_tip[2] + t_dir[2] * 1.8),
        t_dir, 3.8, 0.68, M5, 15, n_sides=4, tip_frac=0.72,
    )

    # Twin Swirling Golden-Amber (M6) & Electric-Cyan (M5) Cyclone Ribbons Spiraling Proudly Outside the Cloud Vortex!
    for ri, r_mat in enumerate((M5, M6)):
        r_off = ri * math.pi
        rib_pts = []
        for si in range(11):
            u = si / 10.0
            a = swirl_ph + r_off + u * math.tau * 1.55
            rr = 8.4 * (1.0 - u * 0.62) + 1.2
            ry = -5.6 - u * 11.8 + coil_lift * (1.0 - u)
            rib_pts.append(tp(math.cos(a) * rr, ry, math.sin(a) * rr - 1.0 - u * 1.8))
        sc.add_spline_tube(
            rib_pts, [0.88, 0.80, 0.68, 0.56, 0.36], None,
            mat_id=r_mat, part_id=16 + ri, n_rings=16, n_sides=6,
        )
    sc.add_ring_torus(tp(0.0, -15.2, -2.0), 5.8, 0.54, M5, 18, rot_mat=R_t @ rot_x(84.0), n_seg=20, n_sides=6)
    sc.add_ring_torus(tp(0.0, -17.0, -2.6), 3.6, 0.44, M6, 18, rot_mat=R_t @ rot_x(82.0), n_seg=16, n_sides=5)

    # ==========================================================================
    # 2. AZURE-TURQUOISE & BRASS-ARMORED DRAGON CHEST + PROUD GOLDEN COMPASS-ROSE HEART!
    # ==========================================================================
    def _chest_prof(vt: float, th: float) -> tuple[float, float]:
        # Sculpted heroic V-keel torso with controlled +Z depth (max z ~ 5.0) so Brass Cuirass & Compass Heart sit PROUD!
        rx = 4.6 + 3.4 * math.sin(vt * math.pi * 0.82)
        rz = 3.4 + 2.0 * math.sin(vt * math.pi * 0.80)
        return (rx, rz)

    sc.add_lofted_shell(
        [tp(0.0, -5.4, -0.8), tp(0.0, 1.4, 0.2), tp(0.0, 8.0, 0.8)],
        _chest_prof, M1, 20, relief=RELIEF_SCALES, n_rings=12, n_sides=16, rot_mat=R_t,
    )
    # Skyship Brass Ribbed Breastplate Cuirass & Cobalt Hull Trim sitting crisply around torso!
    sc.add_beveled_box(
        tp(0.0, 2.2, 0.6), (11.6, 10.4, 9.4), 1.40,
        M2, 21, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR, top_scale=1.18,
    )
    # Curved Azure-Turquoise Chest Shoulder-Straps framing the Brass Cuirass!
    for sx in (-1.0, 1.0):
        sc.add_spline_tube(
            [tp(sx * 5.2, 7.0, 2.2), tp(sx * 4.8, 2.4, 5.2), tp(sx * 3.2, -3.4, 4.4)],
            [1.35, 1.15, 0.95], None, mat_id=M1, part_id=21, relief=RELIEF_SCALES, n_rings=8, n_sides=6,
        )
    sc.add_ring_torus(tp(0.0, -4.4, -0.2), 4.9, 0.76, M2, 21, rot_mat=R_t @ rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_beveled_box(tp(0.0, -4.4, 4.4), (3.8, 2.4, 1.8), 0.45, M3, 21, rot_mat=R_t)
    sc.add_faceted_gem(tp(0.0, -4.4, 5.4), (1.15, 1.25, 0.72), M5, 21, rot_mat=R_t, n_sides=6)

    # UNMISTAKABLE PROUD GOLDEN COMPASS-ROSE TEMPEST HEART ON CHEST FRONT (z = +5.6 .. +7.4!)
    heart_z = 6.05
    sc.sculpt_ellipsoid(tp(0.0, 2.2, heart_z - 0.35), (4.15, 4.35, 1.45), M8, 22, local_rot=R_t)
    sc.add_ring_torus(tp(0.0, 2.2, heart_z + 0.15), 3.85, 0.68, M2, 23, rot_mat=R_t, n_seg=18, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    # 8-Point Golden Compass-Rose Needles jutting boldly over the brass chestplate!
    for ci in range(8):
        ca = ci * (math.tau / 8.0)
        is_card = (ci % 2 == 0)
        nx, ny = math.cos(ca), math.sin(ca)
        slen = 3.65 if is_card else 2.55
        srad = 0.72 if is_card else 0.52
        sc.add_crystal_prism(
            tp(nx * 2.1, 2.2 + ny * 2.1, heart_z + 0.35),
            tv((nx * 0.96, ny * 0.96, 0.24)),
            slen, srad, M2 if is_card else M3, 23, n_sides=4, tip_frac=0.78,
        )
    # Blazing Storm-Amber Faceted Compass Heart Core + Electric-Cyan Halo Ring (100% VISIBLE & HDR GLOWING!)
    heart_s = 1.46 if col == 9 else (1.20 if col in (8, 10, 11) else 1.0 + 0.08 * math.sin(ang))
    sc.add_faceted_gem(
        tp(0.0, 2.2, heart_z + 0.85),
        (2.25 * heart_s, 2.55 * heart_s, 1.48),
        M6, 24, rot_mat=R_t, n_sides=8,
    )
    sc.add_ring_torus(tp(0.0, 2.2, heart_z + 0.65), 2.85 * min(1.20, heart_s), 0.40, M5, 24, rot_mat=R_t, n_seg=16, n_sides=5)

    # Grand Skyship Dorsal Aether-Turbine Keel Pack & Twin Exhaust Stacks on Dragon Back (-Z)!
    sc.add_beveled_box(tp(0.0, 2.4, -5.2), (8.6, 9.0, 3.6), 0.72, M3, 25, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(tp(0.0, 2.4, -7.0), 3.2, 0.58, M2, 25, rot_mat=R_t, n_seg=16, n_sides=6)
    sc.add_faceted_gem(tp(0.0, 2.4, -7.4), (1.85, 1.85, 1.25), M5, 25, rot_mat=R_t, n_sides=6)
    for sx in (-1.0, 1.0):
        st_b = tp(sx * 3.2, 0.4, -6.8)
        st_t = tp(sx * 3.8, 9.0, -9.2)
        sc.sculpt_capsule(st_b, st_t, 1.08, 0.88, M2, 26, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus(st_t, 1.12, 0.32, M2, 26, rot_mat=R_t @ rot_x(76.0), n_seg=12, n_sides=5)
        if col in (9, 11):
            sc.add_crystal_prism(st_t, tv((sx * 0.12, 0.94, -0.32)), 4.4 if col == 11 else 2.2, 0.64, M5, 26, n_sides=4)

    # Layered Skyship Brass & Cobalt Dragon Shoulder Pauldrons
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 7.6, 6.2, 0.4), (5.2, 3.9, 7.2), 0.85,
            M2, 28, rot_mat=R_t @ rot_z(sx * 18.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.78,
        )
        sc.add_beveled_box(
            tp(sx * 8.0, 4.5, 0.6), (4.4, 2.3, 6.2), 0.58,
            M3, 29, rot_mat=R_t @ rot_z(sx * 14.0), top_scale=0.88,
        )
        sc.add_crystal_prism(tp(sx * 9.4, 7.2, 0.2), tv((sx * 0.82, 0.56, 0.0)), 3.3, 1.08, M2, 28, n_sides=4, tip_frac=0.78)

    # ==========================================================================
    # 3. HORNED CROWNED DRAGON HEAD WITH ELECTRIC-AMBER EYES & SKYSHIP BRASS CREST
    # ==========================================================================
    _add_zephyrus_dragon_head(sc, tp, tv, R_t, col, ang, is_move=is_move, part_base=32)

    # ==========================================================================
    # 4. TWIN COLOSSAL BRASS-STRUTTED SKY-SAIL DRAGON WINGS WITH SPINNING TURBINES!
    # ==========================================================================
    wing_flap = math.sin(ang) * (8.0 if mode == "idle" else 13.0)
    turb_spin = (col * 45.0) + math.degrees(ang) * 0.5
    wing_tips: dict[float, tuple[float, float, float]] = {}
    wing_wrists: dict[float, tuple[float, float, float]] = {}
    turb_nozzles: dict[float, tuple[float, float, float]] = {}

    for sx in (-1.0, 1.0):
        w_pid = 52 if sx < 0 else 72
        w_root = tp(sx * 4.4, 5.8, -3.2)
        sky_jet = False
        if col == 8:
            # ATK:8 — Spreads Brass-Turbine Sky-Sail Wings WIDE & gathers twin crackling cyan-amber orbs at wingtips!
            w_rot = R_t @ rot_y(-sx * 24.0) @ rot_z(-sx * 4.0) @ rot_x(-4.0)
            w_spread, w_lift, w_zs, w_bolt = 1.00, 0.14, 1.05, 0.82
        elif col == 9:
            # ATK:9 — COLOSSAL LIGHTNING-WING X-SPAN FLARE!
            w_rot = R_t @ rot_y(-sx * 14.0) @ rot_z(-sx * 16.0) @ rot_x(-2.0)
            w_spread, w_lift, w_zs, w_bolt = 1.04, 0.24, 0.96, 1.0
        elif col == 10:
            # ATK:10 — Wings swept briskly aft in aerodynamic dive-thrust during forward gale-crescent slash!
            w_rot = R_t @ rot_y(-sx * 38.0) @ rot_z(sx * 8.0) @ rot_x(-10.0)
            w_spread, w_lift, w_zs, w_bolt = 0.92, 0.04, 1.18, 0.88
        elif col == 11:
            # ATK:11 — Angles twin turbine wings steeply skyward firing twin vertical storm lances!
            w_rot = R_t @ rot_y(-sx * 24.0) @ rot_z(-sx * 42.0) @ rot_x(8.0)
            w_spread, w_lift, w_zs, w_bolt = 0.82, 0.42, 0.86, 1.0
            sky_jet = True
        elif is_move:
            # Move 4..7 — Swift aerodynamic tempest glide beat with rich -Z depth!
            w_rot = R_t @ rot_y(-sx * (34.0 + wing_flap * 0.45)) @ rot_z(sx * (wing_flap * 0.45)) @ rot_x(-10.0)
            w_spread, w_lift, w_zs, w_bolt = 0.94, 0.06, 1.18, 0.35
        else:
            # Idle 0..3 — Regal hovering tempest wing sweep with sweeping -Z aft profile!
            w_rot = R_t @ rot_y(-sx * (26.0 + wing_flap * 0.55)) @ rot_z(sx * (wing_flap * 0.35)) @ rot_x(-4.0)
            w_spread, w_lift, w_zs, w_bolt = 0.96, 0.08, 1.14, 0.22

        wtip, wwr, tnoz = _add_skyship_sail_dragon_wing(
            sc, w_root, w_rot, side=sx, part_base=w_pid,
            spread=w_spread, lift_y=w_lift, z_sweep=w_zs,
            turbine_spin=turb_spin, bolt_boost=w_bolt, turbine_sky_jet=sky_jet,
        )
        wing_tips[sx] = wtip
        wing_wrists[sx] = wwr
        turb_nozzles[sx] = tnoz

    # ==========================================================================
    # 5. TWIN ARMORED WIND-TALON FORELIMBS!
    # ==========================================================================
    sw = math.sin(ang) * (1.2 if is_move else 0.75)
    for sx in (-1.0, 1.0):
        arm_pid = 94 if sx < 0 else 99
        sh_p = tp(sx * 7.8, 4.8, 0.6)

        if col == 8:
            # ATK:8 — Flared outward-wide channeling tempest currents toward wingtip storm orbs (head 100% clear!)
            el_p = tp(sx * 11.4, 2.0, 3.0)
            ha_p = tp(sx * 14.4, 5.0, 6.0)
        elif col == 9:
            # ATK:9 — Thrown wide OUTWARD-DOWNWARD completing colossal lightning-wing X-span!
            el_p = tp(sx * 11.4, 0.4, 1.6)
            ha_p = tp(sx * 15.2, -5.6, 4.0)
        elif col == 10:
            # ATK:10 — Lunges twin wind-talons boldly FORWARD slashing across front!
            el_p = tp(sx * 9.8, 0.8, 5.8)
            ha_p = tp(sx * 6.4, -1.8, 11.0)
        elif col == 11:
            # ATK:11 — Braces armored claws up beside shoulders channeling turbine storm lances!
            el_p = tp(sx * 10.6, 3.6, 2.4)
            ha_p = tp(sx * 11.8, 8.6, 3.8)
        elif is_move:
            el_p = tp(sx * 9.8, 0.6 + sw * 0.5 * sx, -1.2)
            ha_p = tp(sx * 11.0, -3.0 + sw * 0.7 * sx, 3.0)
        else:
            el_p = tp(sx * 10.0, 1.0 + sw * 0.4 * sx, 1.8)
            ha_p = tp(sx * 10.4, -2.4 + sw * 0.5 * sx, 5.4)

        sc.sculpt_capsule(sh_p, el_p, 1.72, 1.42, M1, arm_pid, relief=RELIEF_SCALES)
        sc.sculpt_capsule(el_p, ha_p, 1.48, 1.26, M2, arm_pid + 1, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus(ha_p, 1.38, 0.36, M2, arm_pid + 1, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=5)
        sc.sculpt_ellipsoid(ha_p, (1.44, 1.40, 1.44), M1, arm_pid + 2, local_rot=R_t)
        arm_dir = np.asarray(ha_p, dtype=np.float32) - np.asarray(el_p, dtype=np.float32)
        ad = arm_dir / max(1e-4, float(np.linalg.norm(arm_dir)))
        sc.add_crystal_prism(el_p, tv((sx * 0.65, -0.35, -0.66)), 3.3, 0.74, M3, arm_pid + 1, n_sides=4)

        for fi_c in (-0.36, 0.0, 0.36):
            c_dir = ad + np.array([fi_c * sx, -0.18 if col != 8 else 0.16, 0.24], dtype=np.float32)
            c_dir = c_dir / max(1e-4, float(np.linalg.norm(c_dir)))
            sc.add_crystal_prism(ha_p, (float(c_dir[0]), float(c_dir[1]), float(c_dir[2])), 2.75, 0.44, M7, arm_pid + 2, n_sides=4, tip_frac=0.78)
        if col in (8, 9):
            sc.add_ring_torus(ha_p, 2.30, 0.36, M5 if col == 8 else M6, arm_pid + 3, rot_mat=R_t @ rot_y(sx * 40.0), n_seg=14, n_sides=5)

    # ==========================================================================
    # 6. SIGNATURE ATK:8..11 DRAMATIC TEMPEST UNLEASH EFFECTS!
    # ==========================================================================
    if col == 8:
        # ATK:8 — Twin Blazing Crackling Cyan-Amber Storm Orbs crowning the upper wingtip wrists (head 100% clear!)
        for sx in (-1.0, 1.0):
            wwr = wing_wrists[sx]
            orb_c = (wwr[0] + sx * 2.8, wwr[1] + 0.5, wwr[2] + 4.4)
            sc.add_faceted_gem(orb_c, (2.65, 2.65, 2.65), M5, 106, rot_mat=R_t, n_sides=8)
            sc.sculpt_ellipsoid(orb_c, (1.50, 1.50, 1.50), M6, 106, local_rot=R_t)
            sc.add_ring_torus(orb_c, 3.85, 0.46, M6, 107, rot_mat=R_t @ rot_x(64.0) @ rot_y(sx * 28.0), n_seg=16, n_sides=5)
            # Bold jagged cyan lightning siphon arcing from each wingtip orb straight into the chest Compass Heart!
            _add_lightning_filament(
                sc, orb_c, tp(sx * 3.0, 2.6, 7.2),
                tv((0.0, 0.4, 0.9)), amp=1.45, radius=0.46, mat_id=M5, part_id=108, phase_seed=sx * 2.1,
            )
    elif col == 9:
        # ATK:9 — CHEST CYCLONE COMPASS SUPERNOVA BURST (strictly centered on chest, horned head 100% clear!)
        sc.add_ring_torus(tp(0.0, 2.2, 8.2), 6.0, 0.88, M5, 109, rot_mat=R_t, n_seg=22, n_sides=6)
        sc.add_ring_torus(tp(0.0, 2.2, 9.0), 9.0, 0.64, M6, 110, rot_mat=R_t @ rot_z(22.5), n_seg=8, n_sides=6)
        for ri in range(8):
            ra = ri * (math.tau / 8.0)
            ca, sa = math.cos(ra), math.sin(ra)
            is_card = (ri % 2 == 0)
            ray_len = 3.0 if (ri == 2) else (4.6 if is_card else 3.4)
            sc.add_crystal_prism(
                tp(ca * 5.8, 2.2 + sa * 5.8, 8.4),
                tv((ca * 0.88, sa * 0.88, 0.40)),
                ray_len, 0.74 if is_card else 0.54, M5 if is_card else M6, 111, n_sides=4,
            )
    elif col == 10:
        # ATK:10 — SWEEPING TWIN-ARC ELECTRIC GALE CRESCENT cleanly below roaring dragon jaws!
        for ci, (roll_z, y_off, z_off, mat_main, mat_trail) in enumerate([
            (24.0, -2.8, 8.6, M5, M6),
            (-24.0, -3.6, 7.4, M5, M6),
        ]):
            R_c = R_t @ rot_z(roll_z)

            def cp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_c @ np.array([x, y, z], dtype=np.float32)
                return tp(float(v[0]), y_off + float(v[1]), z_off + float(v[2]))

            cres_pts = [
                cp(-14.2, 4.0, -2.2),
                cp(-7.6, 0.4, 3.8),
                cp(0.0, -1.2, 6.2),
                cp(7.6, 0.4, 3.8),
                cp(14.2, 4.0, -2.2),
            ]
            sc.add_spline_tube(
                cres_pts, [0.38, 1.46, 2.02, 1.46, 0.38], [0.34, 0.90, 1.24, 0.90, 0.34],
                mat_id=mat_main, part_id=112 + ci, n_rings=16, n_sides=6,
            )
            trail_pts = [
                cp(-11.8, 2.4, -3.0),
                cp(-5.8, -0.9, 1.8),
                cp(0.0, -2.2, 3.8),
                cp(5.8, -0.9, 1.8),
                cp(11.8, 2.4, -3.0),
            ]
            sc.add_spline_tube(
                trail_pts, [0.28, 0.90, 1.20, 0.90, 0.28], None,
                mat_id=mat_trail, part_id=114 + ci, n_rings=14, n_sides=5,
            )
    elif col == 11:
        # ATK:11 — TWIN THUNDER-TURBINE WING JETS FIRING VERTICAL STORM LANCES SKYWARD!
        for sx in (-1.0, 1.0):
            lance_base = tp(sx * 11.4, 11.4, 1.6)
            lance_dir = tv((sx * 0.08, 0.99, 0.06))
            sc.add_crystal_prism(lance_base, lance_dir, 12.2, 1.68, M5, 116 + (0 if sx < 0 else 1), n_sides=6, tip_frac=0.45)
            for rb_d, rb_r, rb_m in ((2.6, 2.65, M6), (6.2, 2.15, M5), (9.4, 1.60, M6)):
                sc.add_ring_torus(
                    (lance_base[0] + lance_dir[0] * rb_d, lance_base[1] + lance_dir[1] * rb_d, lance_base[2] + lance_dir[2] * rb_d),
                    rb_r, 0.44, rb_m, 118, rot_mat=R_t @ rot_x(90.0), n_seg=14, n_sides=5,
                )
            _add_lightning_filament(
                sc, turb_nozzles[sx],
                (lance_base[0] + lance_dir[0] * 8.2, lance_base[1] + lance_dir[1] * 8.2, lance_base[2] + lance_dir[2] * 8.2),
                tv((sx, 0.0, 0.6)), amp=1.08, radius=0.40, mat_id=M6, part_id=119, phase_seed=sx * 1.4,
            )


# ==============================================================================
# BESPOKE PROJECTILE: vfx_boss_s21_tempest_harpoon (6x8 of 48x48, 0 clips!)
# Broadside diagonal barbed brass-and-azure Skyship Lightning Harpoon wrapped in
# swirling electric-cyan wind-vortex rings & storm-amber energy core!
# ==============================================================================
def build_proj_s21_tempest_harpoon(sc: ItemSculptBuilder, col: int) -> None:
    """True broadside diagonal barbed brass-and-azure Skyship Lightning Harpoon wrapped in cyan wind-vortex rings."""
    pulse = math.sin((col / 6.0) * math.tau)
    spin = col * 60.0
    R_pose = rot_z(34.0) @ rot_y(16.0) @ rot_x(-12.0)

    def pp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = R_pose @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def pv(v: tuple[float, float, float]) -> tuple[float, float, float]:
        d = R_pose @ np.asarray(v, dtype=np.float32)
        return (float(d[0]), float(d[1]), float(d[2]))

    sc.sculpt_capsule(pp(-13.2, 0.0, 0.0), pp(4.6, 0.0, 0.0), 1.42, 1.56, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule(pp(-8.4, 0.0, 0.0), pp(2.2, 0.0, 0.0), 1.72, 1.72, M1, 2, flat_caps=True, relief=RELIEF_SCALES)
    sc.add_ring_torus(pp(-14.2, 0.0, 0.0), 2.35, 0.72, M2, 1, rot_mat=R_pose, n_seg=14, n_sides=6)

    for sy in (-1.0, 1.0):
        sc.add_crystal_prism(pp(-9.8, sy * 1.2, 0.0), pv((-0.68, sy * 0.73, 0.0)), 6.6, 1.38, M3, 3, n_sides=4, tip_frac=0.68)
        sc.add_crystal_prism(pp(-9.4, sy * 1.5, 0.0), pv((-0.62, sy * 0.78, 0.0)), 4.8, 0.78, M2, 3, n_sides=4, tip_frac=0.72)

    sc.add_ring_torus(pp(3.4, 0.0, 0.0), 3.15, 0.85, M2, 4, rot_mat=R_pose @ rot_y(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid(pp(3.8, 0.0, 0.0), (2.45 + pulse * 0.25, 2.55 + pulse * 0.25, 2.55 + pulse * 0.25), M6, 5, local_rot=R_pose)

    sc.add_crystal_prism(pp(4.6, 0.0, 0.0), pv((1.0, 0.0, 0.0)), 13.8, 2.95, M7, 6, n_sides=4, tip_frac=0.74)
    sc.add_crystal_prism(pp(5.0, 0.0, 0.0), pv((1.0, 0.0, 0.0)), 11.4, 1.52, M5, 7, n_sides=4, tip_frac=0.70)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism(pp(8.6, sy * 1.4, 0.0), pv((-0.64, sy * 0.77, 0.0)), 8.4, 1.62, M2, 8, n_sides=4, tip_frac=0.76)
        sc.add_crystal_prism(pp(11.4, sy * 1.0, 0.0), pv((-0.56, sy * 0.83, 0.0)), 5.0, 1.05, M7, 8, n_sides=4, tip_frac=0.78)

    ring_shift = ((col % 6) / 6.0) * 3.8
    for ri, rx_pos in enumerate((-6.8 + ring_shift, -1.6 + ring_shift * 0.8, 3.2 - ring_shift * 0.5)):
        rr = 4.6 if ri == 1 else (3.8 if ri == 0 else 5.2)
        tilt = 16.0 if ri % 2 == 0 else -16.0
        sc.add_ring_torus(
            pp(rx_pos, 0.0, 0.0), rr, 0.78,
            M5 if ri != 2 else M6, 9 + ri,
            rot_mat=R_pose @ rot_y(90.0) @ rot_x(tilt) @ rot_z(spin + ri * 45.0),
            n_seg=16, n_sides=5,
        )
    helix_pts = []
    for hi in range(9):
        u = hi / 8.0
        hx = -11.5 + u * 18.0
        ha = math.radians(spin) + u * math.tau * 1.5
        hr = 3.2 + 2.2 * math.sin(u * math.pi)
        helix_pts.append(pp(hx, math.cos(ha) * hr, math.sin(ha) * hr))
    sc.add_spline_tube(helix_pts, [0.55, 0.96, 1.08, 0.88, 0.45], None, mat_id=M5, part_id=12, n_rings=12, n_sides=5)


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


def run_batch_09() -> None:
    t0 = time.perf_counter()
    print("[Batch 09] Baking S21 Storm Dragon Zephyrus (12x24 of 112x112)...")
    s21_base_scale = 1.84
    s21_spec = {M1, M2, M8}
    s21_alb, s21_nrm, s21_emi = bake_single_boss_trio(
        "boss_s21_storm_dragon_zephyrus",
        build_s21_zephyrus,
        S21_PALETTES,
        S21_EMISSIVES,
        spec_mats=s21_spec,
        frame_px=112,
        base_scale=s21_base_scale,
    )
    c21, h21, m21, fc21 = _measure_sheet_metrics(s21_alb, 12, 24, 112)
    eff21, pop21 = _verify_zero_scale_pop(
        "boss_s21_storm_dragon_zephyrus",
        build_s21_zephyrus,
        S21_PALETTES,
        S21_EMISSIVES,
        s21_spec,
        112,
        s21_base_scale,
    )
    print(
        f"  -> S21 baked in {time.perf_counter() - t0:.2f}s "
        f"(clips={c21}, scale_pop_cells={pop21}, eff_scale={eff21:.3f}, "
        f"band0 H-fill={h21:.1f}%, max-span fill={m21:.1f}%, front W/H={fc21})"
    )
    assert c21 == 0, f"S21 clipped {c21} cells!"
    assert pop21 == 0, f"S21 had {pop21} scale-pop cells!"

    print("[Batch 09] Baking bespoke projectile (6x8 of 48x48) & bespoke sigil (128x128)...")
    p_s21 = bake_boss_projectile_trio(
        "vfx_boss_s21_tempest_harpoon",
        build_proj_s21_tempest_harpoon,
        S21_PALETTES,
        S21_EMISSIVES,
        spec_mats={M1, M2, M7, M8},
    )
    cp21, _, _, _ = _measure_sheet_metrics(Image.open(p_s21).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectile verified: S21 clips={cp21}")
    assert cp21 == 0, f"Projectile border clip! S21={cp21}"

    sig_s21 = bake_boss_sigil_png(
        "sigil_s21.png",
        primary_rgb=(46, 226, 255),
        secondary_rgb=(255, 204, 58),
        n_points=8,
        gear_notches=12,
        sigil_style="storm_compass_sigil",
    )
    csig, _, _, _ = _measure_sheet_metrics(Image.open(sig_s21).convert("RGBA"), 1, 1, 128)
    print(f"  -> Sigil verified: sigil_s21.png clips={csig}")
    assert csig == 0, f"Sigil clipped! csig={csig}"

    board_p = render_boss_batch_turnaround_board(
        9,
        [
            (
                "boss_s21_storm_dragon_zephyrus",
                "S21 Thiên Long Bão Tố Zephyrus",
                112,
                s21_alb,
                s21_nrm,
                s21_emi,
                p_s21,
                sig_s21,
            ),
        ],
    )
    print(f"[Batch 09] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_09()
