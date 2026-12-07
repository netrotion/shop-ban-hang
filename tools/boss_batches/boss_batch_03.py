"""Batch 03 Expansion Boss Baker (S16 Frost Wyvern Borealis & E9 Glacial Valkyrie Skadi).

Bakes:
  - assets/creatures/boss_s16_frost_wyvern_borealis_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/creatures/boss_e9_glacial_valkyrie_skadi_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_s16_cryo_fang_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/vfx_boss_e9_valkyrie_spear_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_s16.png & sigil_e9.png (128x128)
  - exports/turnaround_boss_batch_03.png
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
    RELIEF_BROCADE,
    RELIEF_FEATHER_BARBS,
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

M7 = 7  # Deep obsidian recessed shadow slot (dragon maw cavity / valkyrie helm eye recess)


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
# BOSS S16: FROST WYVERN BOREALIS ("Cự Long Băng Giá Borealis")
# Majestic airborne frost-wyvern clad in pearl-silver & deep glacier-indigo
# scales, crowned by swept jagged ice horns, wide crystalline frosted dragon
# wings with glowing cyan aurora membranes, glowing cyan chest frost-furnace
# ribs, armored serpentine tail with icicle mace tip, and fierce horned maw!
# ==============================================================================
S16_PALETTES = {
    M1: "silver",        # Pearl-silver overlapping dragon scales, horned brow, rib cage & wing armor spars
    M2: "chrono_navy",   # Deep glacier-indigo scaled dragon body, neck armor, legs & serpentine tail hide
    M3: "glass_ice",     # Crystalline frosted jagged ice horns, dorsal glacier spines, fangs & tail icicle mace
    M4: "aether_cyan",   # Frosted glacier-blue dragon wing membranes (rich midtone with glowing aurora veins!)
    M5: "cyan_core",     # HDR Emissive #1: Glacier cyan dragon eyes, chest frost-furnace, aurora veins & frost-breath
    M6: "aether_violet", # HDR Emissive #2: Aurora indigo membrane streaks, crown gem, cryo rings & breath rim
    M7: "obsidian",      # Deep midnight shadow inside roaring dragon maw & recessed rib furnace cavity
}
S16_EMISSIVES = {
    M5: ((118, 242, 255), (30, 194, 248)),   # Saturated glacier cyan (zero white washout!)
    M6: ((156, 168, 255), (86, 98, 232)),    # Saturated aurora indigo
}


def _add_frost_wyvern_wing(
    sc: ItemSculptBuilder,
    tp_fn: Callable[[float, float, float], tuple[float, float, float]],
    tv_fn: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    sx: float,
    root_l: tuple[float, float, float],
    elbow_l: tuple[float, float, float],
    wrist_l: tuple[float, float, float],
    finger_specs_l: list[tuple[tuple[float, float, float], tuple[float, float, float]]],
    flank_l: tuple[float, float, float],
    part_base: int,
    aurora_boost: float = 1.0,
) -> None:
    """Sculpt a bespoke wide crystalline frost-wyvern wing cleanly rotated in torso local space."""
    r_p = np.asarray(tp_fn(*root_l), dtype=np.float32)
    e_p = np.asarray(tp_fn(*elbow_l), dtype=np.float32)
    w_p = np.asarray(tp_fn(*wrist_l), dtype=np.float32)
    flank_p = np.asarray(tp_fn(*flank_l), dtype=np.float32)

    # Armored pearl-silver + glacier-indigo wing humerus & radius spar
    sc.add_spline_tube(
        [tuple(r_p), tuple(e_p), tuple(w_p)],
        [2.45, 2.05, 1.65], [2.1, 1.75, 1.35],
        mat_id=M2, part_id=part_base, relief=RELIEF_SCALES, n_rings=10, n_sides=10,
    )
    sc.sculpt_capsule(tuple(r_p), tuple(e_p), 2.15, 1.85, M1, part_base + 1, relief=RELIEF_SCALES)
    sc.sculpt_ellipsoid(tuple(w_p), (2.3, 2.3, 2.3), M1, part_base + 1)

    # Jagged crystalline icicle wrist-claw spur!
    claw_dir = tv_fn((sx * 0.42, 0.78, 0.46))
    sc.add_crystal_prism(tuple(w_p), claw_dir, 5.8, 1.25, M3, part_base + 2, n_sides=6)
    sc.add_crystal_prism(
        tuple(w_p + np.asarray(tv_fn((sx * 0.6, 0.3, -0.3)), dtype=np.float32) * 1.4),
        tv_fn((sx * 0.66, 0.68, 0.14)),
        4.2, 0.85, M3, part_base + 2, n_sides=6,
    )

    # 4 Curved armored wing finger ribs + ice-crystal tip shards
    finger_curves: list[np.ndarray] = []
    camber_n = np.asarray(tv_fn((0.0, 0.15, 0.98)), dtype=np.float32)
    for fi, (m_l, t_l) in enumerate(finger_specs_l):
        fm = np.asarray(tp_fn(*m_l), dtype=np.float32)
        ft = np.asarray(tp_fn(*t_l), dtype=np.float32)
        P_f, _, _, _, _ = eval_catmull_rom([tuple(w_p), tuple(fm), tuple(ft)], 8)
        finger_curves.append(P_f)
        sc.add_spline_tube(
            [tuple(w_p), tuple(fm), tuple(ft)],
            [1.22, 0.80, 0.36], None,
            mat_id=M1 if fi < 2 else M2, part_id=part_base + 3, n_rings=8, n_sides=8,
        )
        # Crystalline frosted tip shard + glowing aurora vein running along each rib
        tip_d = ft - fm
        tlen = float(np.linalg.norm(tip_d))
        if tlen > 1e-4:
            tip_d = tip_d / tlen
            sc.add_crystal_prism(tuple(ft - tip_d * 1.0), tuple(tip_d), 3.0, 0.68, M3, part_base + 4, n_sides=6)
        v_p0 = w_p * 0.72 + fm * 0.28 + camber_n * 0.45
        v_p1 = fm * 0.32 + ft * 0.68 + camber_n * 0.45
        sc.sculpt_capsule(
            tuple(v_p0), tuple(v_p1),
            0.66 * aurora_boost, 0.36 * aurora_boost,
            M5 if fi % 2 == 0 else M6, part_base + 5,
        )

    # Innermost flank patagium curve (wrist -> elbow_under -> flank)
    mid_flank = 0.5 * (e_p + flank_p) + np.asarray(tv_fn((sx * 1.2, -2.0, -1.0)), dtype=np.float32)
    P_flank, _, _, _, _ = eval_catmull_rom([tuple(w_p), tuple(mid_flank), tuple(flank_p)], 8)
    finger_curves.append(P_flank)

    # Deeply scalloped crystalline aurora wing membranes between ribs!
    n_u, n_v = 7, 8
    for pi in range(len(finger_curves) - 1):
        cA = finger_curves[pi]
        cB = finger_curves[pi + 1]
        verts = np.zeros((n_v * n_u, 3), dtype=np.float32)
        v_uvw = np.zeros_like(verts)
        for iv in range(n_v):
            v = iv / float(n_v - 1)
            for iu in range(n_u):
                u = iu / float(n_u - 1)
                scallop = (v * v) * math.sin(u * math.pi) * 0.28
                v_eff = max(0.0, v - scallop)
                fv = v_eff * (n_v - 1)
                k0 = min(n_v - 2, int(fv))
                fk = fv - k0
                pa = cA[k0] * (1.0 - fk) + cA[k0 + 1] * fk
                pb = cB[k0] * (1.0 - fk) + cB[k0 + 1] * fk
                p_mix = pa * (1.0 - u) + pb * u
                p_mix = p_mix + camber_n * (math.sin(u * math.pi) * math.sin(v * math.pi) * 1.45)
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
            verts, t_arr, vn, M4, part_base + 6,
            relief=RELIEF_BONE_VEIN, v_uvw=v_uvw, double_sided=True,
        )
        # Glowing aurora curtain streak pulsing inside the heart of each membrane panel!
        a_p0 = cA[3] * 0.52 + cB[3] * 0.48 + camber_n * 0.85
        a_p1 = cA[6] * 0.50 + cB[6] * 0.50 + camber_n * 0.55
        sc.sculpt_capsule(
            tuple(a_p0), tuple(a_p1),
            0.84 * aurora_boost, 0.38 * aurora_boost,
            M5 if pi in (0, 2) else M6, part_base + 7,
        )


def build_s16_borealis(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (1.1 if mode == "idle" else 0.9)
    if is_act:
        if col == 8:
            bob = 1.2   # Rears chest & neck high!
        elif col == 9:
            bob = 0.8   # Wide charging hover
        elif col == 10:
            bob = -1.8  # Aggressive forward swoop lunge!
        else:
            bob = 0.6   # Wing-gust recovery hover

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 12.0
        yaw_deg = math.sin(ang) * 4.5
    elif is_act:
        if col == 8:
            pitch_deg = -8.0   # Rearing dragon torso up!
        elif col == 9:
            pitch_deg = -4.0   # Chest & jaws open wide charging cryo core!
        elif col == 10:
            pitch_deg = 13.0   # Forward swoop lunge unleashing frost breath!
        else:
            pitch_deg = -4.0   # Wing-gust pullback recovery

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    chest_y = 25.0 + bob

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(chest_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # 1. ARMORED SERPENTINE TAIL WITH ICICLE MACE TIP (y = 4..20, coiled cleanly in bounds!)
    tail_sway = math.sin(ang) * 2.8 if not is_act else (3.6 if col == 10 else (-2.6 if col == 8 else 2.0))
    tail_pts = [
        tp(0.0, -7.2, -3.5),
        tp(tail_sway * 0.35, -13.2, -9.0),
        tp(tail_sway * 0.85, -17.2, -14.2),
        tp(tail_sway * 1.40 + 5.2, -15.6, -17.0),
        tp(tail_sway * 1.65 + 10.2, -10.2, -14.8),
    ]
    sc.add_lofted_shell(
        tail_pts,
        lambda vt, th: (
            max(1.3, (5.8 * (1.0 - 0.66 * (vt ** 1.15)))),
            max(1.2, (5.2 * (1.0 - 0.64 * (vt ** 1.15)))),
        ),
        M2, 10, relief=RELIEF_SCALES, n_rings=14, n_sides=14, axis_mode="frenet",
    )
    P_tail, _, _, _, _ = eval_catmull_rom(tail_pts, 7)
    for ti in range(1, 6):
        sc.sculpt_ellipsoid(
            (float(P_tail[ti][0]), float(P_tail[ti][1]) + 1.4, float(P_tail[ti][2]) - 0.4),
            (2.9 - ti * 0.32, 1.5, 2.3 - ti * 0.2),
            M1, 11, local_rot=R_t,
        )
    # Crystalline Icicle Mace Tip at end of serpentine tail!
    mace_c = tail_pts[-1]
    sc.sculpt_ellipsoid(mace_c, (3.2, 3.2, 3.2), M1, 12, local_rot=R_t)
    sc.add_faceted_gem(mace_c, (2.3, 2.3, 2.3), M6, 12, rot_mat=R_t, n_sides=6)
    sc.add_crystal_cluster(
        mace_c,
        [
            ((0.0, 0.8, 0.0), (0.35, 0.88, 0.25), 5.6, 1.35),
            ((1.4, 0.2, 0.6), (0.85, 0.42, 0.35), 4.6, 1.05),
            ((-1.2, 0.3, -0.8), (-0.75, 0.55, -0.45), 4.4, 0.95),
            ((0.4, -1.2, 1.0), (0.40, -0.65, 0.65), 4.2, 0.92),
        ],
        M3, M5, 13, rot_mat=R_t,
    )

    # 2. MUSCULAR WYVERN KEEL-CHEST, GLOWING CYAN FROST-FURNACE RIBS & HIND TALONS
    def _body_prof(vt: float, th: float) -> tuple[float, float]:
        rx = 6.6 + 6.0 * math.sin(vt * math.pi * 0.82)
        rz = 6.8 + 5.2 * math.sin(vt * math.pi * 0.78)
        return (rx, rz)

    sc.add_lofted_shell(
        [tp(0.0, -8.8, -3.0), tp(0.0, 0.8, 0.6), tp(0.0, 10.6, 1.8)],
        _body_prof, M2, 18, relief=RELIEF_SCALES, n_rings=12, n_sides=18, rot_mat=R_t,
    )
    # Pearl-silver shoulder carapace plates & glacier shoulder spikes
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 10.2, 6.8, 0.8), (7.2, 7.8, 8.8), 1.4, M1, 19,
            rot_mat=R_t @ rot_z(-sx * 22.0), relief=RELIEF_SCALES, top_scale=0.78,
        )
        sc.add_crystal_prism(tp(sx * 11.8, 10.0, -0.8), tv((sx * 0.58, 0.74, -0.34)), 5.8, 1.35, M3, 20, n_sides=6)

    # Dorsal jagged icicle spine plates along dragon back (-Z)
    for dy, dz, slen in ((8.5, -5.8, 5.4), (3.0, -7.6, 6.0), (-2.8, -8.0, 5.2)):
        sc.add_crystal_prism(tp(0.0, dy, dz), tv((0.0, 0.45, -0.88)), slen, 1.45, M3, 21, n_sides=6)

    # BLAZING HIGH-CONTRAST GLACIER-CYAN CHEST FROST-FURNACE RIBS (+Z front!)
    sc.sculpt_ellipsoid(tp(0.0, 1.2, 8.6), (7.0, 8.2, 2.8), M7, 22, local_rot=R_t)
    furnace_pulse = 1.0 + (0.28 if col in (8, 9, 10) else 0.08 * math.sin(ang))
    sc.sculpt_ellipsoid(
        tp(0.0, 1.2, 9.8), (5.0 * furnace_pulse, 6.6 * furnace_pulse, 2.5), M5, 23, local_rot=R_t,
    )
    sc.add_faceted_gem(tp(0.0, 1.5, 11.8), (2.5 * furnace_pulse, 3.2 * furnace_pulse, 1.6), M6, 24, rot_mat=R_t, n_sides=6)
    # 3 Curved pairs of bold pearl-silver armored ribs clasping the glowing frost-furnace!
    for ri, ry in enumerate((5.6, 1.6, -2.4)):
        for sx in (-1.0, 1.0):
            p_r0 = tp(sx * 8.4, ry + 1.0, 5.2)
            p_r1 = tp(sx * 5.6, ry + 0.4, 11.0)
            p_r2 = tp(sx * 2.2, ry - 0.8, 11.8)
            sc.add_spline_tube(
                [p_r0, p_r1, p_r2],
                [1.55, 1.22, 0.78], None, mat_id=M1, part_id=25 + ri, n_rings=7, n_sides=6,
            )

    # Airborne Wyvern Hind-Talons hanging dynamically below pelvis (y = 3.5 .. 17)
    for sx in (-1.0, 1.0):
        lpid = 30 if sx < 0 else 35
        leg_sw = math.sin(ang + (0.0 if sx < 0 else math.pi)) * 1.2
        hip = tp(sx * 6.8, -6.8, -1.2)
        knee = tp(sx * 9.0, -12.4 + leg_sw * 0.5, 1.6 if col != 10 else -2.0)
        ankle = tp(sx * 7.8, -17.0 + leg_sw, -1.8 if col != 10 else -4.6)
        foot = tp(sx * 8.4, -19.8 + leg_sw * 0.6, 2.2 if col != 10 else -1.2)
        sc.sculpt_capsule(hip, knee, 3.1, 2.4, M2, lpid, relief=RELIEF_SCALES)
        sc.sculpt_capsule(knee, ankle, 2.2, 1.65, M1, lpid + 1, relief=RELIEF_SCALES)
        sc.sculpt_capsule(ankle, foot, 1.55, 1.40, M2, lpid + 2)
        for tx in (-1.6, 0.0, 1.6):
            claw_end = (foot[0] + tx, foot[1] - 1.5, foot[2] + 3.8)
            sc.sculpt_capsule(foot, claw_end, 0.78, 0.24, M3, lpid + 3)

    # 3. SINUOUS S-CURVED ARMORED DRAGON NECK & BOLD FIERCE HORNED DRAGON MAW!
    head_yaw = 0.0
    if col == 8:
        # ATK:8 — Rears dragon neck high & proud!
        neck_pts = [tp(0.0, 8.6, 1.2), tp(0.0, 15.2, -1.2), tp(0.0, 21.8, 2.0)]
        head_c_l = (0.0, 23.6, 5.4)
        head_pitch = -16.0
        jaw_open = 22.0
    elif col == 9:
        # ATK:9 — Drops dragon jaw wide open facing viewer, charging cryo core squarely inside dark roaring maw!
        neck_pts = [tp(0.0, 8.6, 1.6), tp(0.0, 14.2, 0.8), tp(0.0, 19.6, 5.0)]
        head_c_l = (0.0, 21.0, 8.8)
        head_pitch = 10.0
        jaw_open = 62.0
    elif col == 10:
        # ATK:10 — Dramatic sweeping head-turn swoop unleashing expanding diagonal jagged frost-breath plume!
        neck_pts = [tp(0.0, 8.6, 2.0), tp(2.2, 13.8, 4.5), tp(4.8, 18.0, 7.4)]
        head_c_l = (6.2, 19.0, 10.0)
        head_yaw = 42.0
        head_pitch = 12.0
        jaw_open = 54.0
    else:
        neck_sw = math.sin(ang) * 1.0
        neck_pts = [tp(0.0, 8.6, 1.4), tp(neck_sw * 0.4, 14.8, 0.0), tp(neck_sw, 20.4, 3.8)]
        head_c_l = (neck_sw, 21.6, 7.6)
        head_pitch = 14.0 if is_move else 12.0  # Angled boldly toward viewer so face & eyes read super crisply!
        jaw_open = 16.0 + 4.0 * max(0.0, math.sin(ang))

    sc.add_lofted_shell(
        neck_pts,
        lambda vt, th: (4.8 - 1.1 * vt, 4.9 - 1.0 * vt),
        M2, 40, relief=RELIEF_SCALES, n_rings=10, n_sides=14, axis_mode="frenet",
    )
    P_nk, _, _, _, _ = eval_catmull_rom(neck_pts, 5)
    for ni in range(1, 4):
        sc.sculpt_ellipsoid(
            (float(P_nk[ni][0]), float(P_nk[ni][1]), float(P_nk[ni][2]) + 3.4),
            (3.6 - ni * 0.3, 1.9, 1.9), M1, 41, local_rot=R_t,
        )
        sc.add_crystal_prism(
            (float(P_nk[ni][0]), float(P_nk[ni][1]) + 0.6, float(P_nk[ni][2]) - 3.0),
            tv((0.0, 0.55, -0.82)), 4.6, 1.08, M3, 42, n_sides=6,
        )

    # Bold Dragon Head Frame (+20% chunkier with deep obsidian eye-socket & brow contrast!)
    R_hd = R_t @ rot_y(head_yaw) @ rot_x(head_pitch)
    hc = np.asarray(tp(*head_c_l), dtype=np.float32)

    def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = hc + R_hd @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def hv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_hd @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Armored Dragon Skull & Broad Snout
    sc.add_beveled_box(hp(0.0, 1.8, 0.2), (12.0, 7.2, 10.2), 1.5, M2, 44, rot_mat=R_hd, relief=RELIEF_SCALES, top_scale=0.84)
    sc.add_beveled_box(hp(0.0, 3.2, 5.2), (8.4, 3.8, 9.2), 1.1, M1, 45, rot_mat=R_hd @ rot_x(6.0), relief=RELIEF_SCALES, top_scale=0.72)
    # Deep Obsidian Recessed Eye-Mask & Snout Shadow Ridge so glowing cyan dragon eyes POP crisply in Y0:L0!
    sc.add_beveled_box(hp(0.0, 2.7, 4.6), (11.6, 3.6, 3.8), 0.7, M7, 45, rot_mat=R_hd)
    sc.add_crystal_prism(hp(0.0, 4.6, 9.0), hv((0.0, 0.65, 0.76)), 3.8, 1.0, M3, 46, n_sides=6)
    sc.add_faceted_gem(hp(0.0, 5.8, 2.4), (2.0, 2.4, 1.6), M6, 46, rot_mat=R_hd, n_sides=6)

    # Deep Obsidian Brow-Shadow + Crisp Silver Brow-Crests + Blazing Glacier-Cyan Slit Dragon Eyes!
    for sx in (-1.0, 1.0):
        # Dark obsidian recessed socket & heavy brow shadow
        sc.add_beveled_box(hp(sx * 4.5, 4.1, 3.4), (4.4, 2.1, 5.4), 0.6, M7, 47, rot_mat=R_hd @ rot_z(-sx * 24.0))
        sc.sculpt_ellipsoid(hp(sx * 4.6, 2.8, 4.4), (3.1, 2.2, 2.8), M7, 47, local_rot=R_hd)
        # Sharp pearl-silver armored upper brow ridge crowning the dark socket
        sc.add_beveled_box(hp(sx * 4.8, 5.2, 3.0), (4.0, 1.5, 5.4), 0.5, M1, 47, rot_mat=R_hd @ rot_z(-sx * 24.0))
        # Razor-bright glacier-cyan slit eye cleanly inset in dark obsidian socket!
        sc.sculpt_ellipsoid(
            hp(sx * 4.5, 2.8, 5.7), (2.4, 1.35, 1.8), M5, 48,
            local_rot=R_hd @ rot_z(-sx * 22.0) @ rot_y(sx * 16.0),
        )
        # Dark nostril indent on upper snout
        sc.sculpt_ellipsoid(hp(sx * 2.0, 3.3, 8.8), (1.05, 0.85, 0.95), M7, 48, local_rot=R_hd)
        # Cheek frill icicle blades!
        sc.add_crystal_prism(hp(sx * 5.6, 0.4, -0.4), hv((sx * 0.78, 0.14, -0.60)), 5.8, 1.20, M3, 49, n_sides=6)
        # Grand Swept Jagged Ice Crown Horns (compact top height <= 60.5u!)
        h0 = hp(sx * 3.8, 5.0, -0.8)
        h1 = hp(sx * 8.6, 9.2, -5.2)
        h2 = hp(sx * 12.2, 12.0, -10.2)
        sc.add_spline_tube([h0, h1, h2], [2.35, 1.50, 0.42], None, mat_id=M3, part_id=50, n_rings=9, n_sides=6)
        sc.sculpt_capsule(h0, h1, 2.45, 1.70, M1, 51)
        sc.add_crystal_prism(h1, hv((sx * 0.55, 0.80, -0.22)), 4.6, 0.92, M3, 50, n_sides=6)

    # Deep Recessed Obsidian Maw Cavity + Articulated Dropping Lower Dragon Jaw + Crisp Fangs!
    maw_h = 5.4 if col in (9, 10) else 3.4
    maw_w = 6.2 if col in (9, 10) else 5.2
    sc.sculpt_ellipsoid(hp(0.0, -1.6 if col in (9, 10) else 0.0, 4.8), (maw_w, maw_h, 5.0), M7, 52, local_rot=R_hd)
    R_jaw = R_hd @ rot_x(jaw_open)
    jaw_hinge = np.asarray(hp(0.0, -0.8, 0.6), dtype=np.float32)

    def jp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = jaw_hinge + R_jaw @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    sc.add_beveled_box(jp(0.0, -2.0, 4.6), (7.6, 2.8, 8.2), 0.9, M2, 53, rot_mat=R_jaw, top_scale=0.80)
    sc.add_crystal_prism(jp(0.0, -3.0, 8.0), tuple(R_jaw @ np.array([0.0, -0.5, 0.86], dtype=np.float32)), 3.4, 0.90, M1, 53, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(hp(sx * 2.9, 1.2, 7.8), hp(sx * 2.7, -1.5, 8.2), 0.84, 0.22, M3, 54)
        sc.sculpt_capsule(jp(sx * 2.4, -0.4, 7.0), jp(sx * 2.3, 1.7, 7.4), 0.72, 0.22, M3, 54)

    # 4. WIDE MAJESTIC CRYSTALLINE FROSTED DRAGON WINGS WITH GLOWING CYAN AURORA MEMBRANES!
    for sx in (-1.0, 1.0):
        wpid = 58 if sx < 0 else 68
        if mode == "idle":
            flap = math.sin(ang) * 3.4
            root_l = (sx * 8.4, 6.8, -1.8)
            elbow_l = (sx * 17.5, 13.5 + flap * 0.4, -4.6)
            wrist_l = (sx * 23.8, 22.8 + flap * 0.7, -1.4)
            fspecs = [
                ((sx * 28.5, 24.0 + flap * 0.5, -4.2), (sx * 31.2, 17.2 + flap * 0.3, -7.8)),
                ((sx * 28.0, 16.2 + flap * 0.3, -3.8), (sx * 29.6, 5.5 + flap * 0.15, -7.2)),
                ((sx * 23.2, 10.2 + flap * 0.2, -3.4), (sx * 23.6, -3.2, -6.4)),
                ((sx * 16.0, 6.0, -3.0), (sx * 15.0, -7.0, -5.0)),
            ]
            flank_l = (sx * 6.8, -6.6, -2.4)
            aboost = 1.05
        elif is_move:
            flap = math.sin(ang) * 4.0
            root_l = (sx * 8.4, 6.8, -2.2)
            elbow_l = (sx * 16.8, 12.2 + flap * 0.4, -7.2)
            wrist_l = (sx * 22.4, 21.5 + flap * 0.7, -5.8)
            fspecs = [
                ((sx * 27.2, 22.2 + flap * 0.5, -9.8), (sx * 29.5, 15.5 + flap * 0.3, -14.2)),
                ((sx * 26.5, 14.5 + flap * 0.3, -9.2), (sx * 27.8, 4.2 + flap * 0.15, -13.0)),
                ((sx * 21.8, 8.8 + flap * 0.2, -8.2), (sx * 22.0, -3.8, -11.4)),
                ((sx * 15.2, 5.0, -6.8), (sx * 14.2, -7.4, -9.2)),
            ]
            flank_l = (sx * 6.8, -6.6, -3.0)
            aboost = 1.10
        elif col == 8:
            # ATK:8 — Rears neck high & curls massive frost-wings FORWARD (+Z) like an icy cocoon!
            root_l = (sx * 8.4, 6.8, -1.0)
            elbow_l = (sx * 17.2, 12.2, 4.2)
            wrist_l = (sx * 20.6, 22.5, 11.4)
            fspecs = [
                ((sx * 16.8, 24.4, 15.0), (sx * 12.8, 18.2, 16.4)),
                ((sx * 19.2, 16.2, 14.6), (sx * 16.2, 6.6, 15.2)),
                ((sx * 18.6, 9.0, 10.8), (sx * 17.0, -3.0, 10.5)),
                ((sx * 14.2, 4.4, 5.2), (sx * 12.6, -7.4, 4.2)),
            ]
            flank_l = (sx * 6.8, -6.6, -1.4)
            aboost = 1.28
        elif col == 9:
            # ATK:9 — Flares crystalline aurora wings WIDE (bold silhouette locked inside eff_scale!)
            root_l = (sx * 8.4, 7.2, -1.6)
            elbow_l = (sx * 18.2, 14.8, -3.0)
            wrist_l = (sx * 25.0, 24.5, 0.8)
            fspecs = [
                ((sx * 29.8, 25.6, -1.8), (sx * 32.2, 18.5, -5.0)),
                ((sx * 29.4, 17.4, -1.5), (sx * 30.8, 6.4, -4.5)),
                ((sx * 24.6, 10.6, -1.4), (sx * 25.2, -2.8, -4.0)),
                ((sx * 16.8, 6.2, -1.6), (sx * 15.6, -7.4, -3.4)),
            ]
            flank_l = (sx * 6.8, -6.6, -2.0)
            aboost = 1.42
        elif col == 10:
            # ATK:10 — Wings swept powerfully back-upward during forward frost-breath swoop lunge!
            root_l = (sx * 8.4, 6.8, -2.0)
            elbow_l = (sx * 17.4, 14.2, -6.2)
            wrist_l = (sx * 23.8, 24.2, -5.0)
            fspecs = [
                ((sx * 28.4, 24.6, -9.2), (sx * 30.4, 17.5, -13.0)),
                ((sx * 27.6, 16.5, -8.5), (sx * 29.0, 5.8, -11.8)),
                ((sx * 22.8, 9.8, -7.4), (sx * 23.0, -3.0, -10.4)),
                ((sx * 15.8, 5.5, -6.0), (sx * 14.6, -7.0, -8.4)),
            ]
            flank_l = (sx * 6.8, -6.6, -2.8)
            aboost = 1.45
        else:
            # ATK:11 — Dramatic wing-gust recovery beat!
            root_l = (sx * 8.4, 7.0, -1.6)
            elbow_l = (sx * 17.8, 13.8, -1.8)
            wrist_l = (sx * 24.2, 23.0, 2.8)
            fspecs = [
                ((sx * 28.6, 22.8, 0.4), (sx * 30.8, 14.8, -2.0)),
                ((sx * 28.0, 14.8, 0.6), (sx * 29.2, 3.8, -1.6)),
                ((sx * 23.2, 8.6, 0.4), (sx * 23.4, -4.2, -1.8)),
                ((sx * 15.8, 4.6, -0.6), (sx * 14.6, -7.8, -2.4)),
            ]
            flank_l = (sx * 6.8, -6.6, -1.8)
            aboost = 1.22

        _add_frost_wyvern_wing(sc, tp, tv, sx, root_l, elbow_l, wrist_l, fspecs, flank_l, wpid, aurora_boost=aboost)

    # 5. SIGNATURE DRAMATIC FRONT ATK:8..11 CRYO CORE & EXPANDING DIAGONAL FROST-BREATH PLUME!
    if col == 8:
        sc.add_ring_torus(tp(0.0, 1.5, 12.6), 8.2, 0.92, M6, 80, rot_mat=R_t @ rot_z(18.0), n_seg=18, n_sides=6)
    elif col == 9:
        # ATK:9 — Blazing glacier-cyan cryo core nestled squarely INSIDE wide-open roaring dragon jaws!
        maw_orb = hp(0.0, -2.8, 6.4)
        sc.sculpt_ellipsoid(maw_orb, (3.3, 3.3, 3.3), M5, 81, local_rot=R_hd)
        # Tight inner aurora ring hugging the open jaw gap (zero halo floating above the head!)
        sc.add_ring_torus(maw_orb, 4.1, 0.72, M6, 82, rot_mat=R_hd @ rot_x(26.0) @ rot_z(24.0), n_seg=16, n_sides=6)
        # Crackling icy breath wisps spiraling right into the open mouth from left/right cheeks!
        for sx in (-1.0, 1.0):
            sc.sculpt_capsule(hp(sx * 7.5, -1.8, 9.2), maw_orb, 0.35, 0.95, M5, 82)
            sc.sculpt_capsule(hp(sx * 6.2, -5.2, 8.5), maw_orb, 0.32, 0.78, M6, 82)
    elif col == 10:
        # ATK:10 — EXPANDING DIAGONAL JAGGED ICE-BREATH PLUME sweeping clear of belly outward-forward-right!
        p0 = hp(0.0, -2.0, 6.2)
        p1 = tp(13.8, 13.0, 12.6)
        p2 = tp(19.8, 8.2, 14.4)
        p3 = tp(24.6, 3.6, 15.0)
        # Central surging tapered frost-breath jet (expanding plume, NOT a belly donut!)
        sc.add_spline_tube(
            [p0, p1, p2, p3],
            [1.9, 3.7, 5.0, 1.4], [1.9, 3.3, 4.4, 1.2],
            mat_id=M5, part_id=83, n_rings=12, n_sides=12,
        )
        # Twin helical aurora-indigo & glacier-cyan energy streams coiling diagonally along the breath plume!
        P_jet, T_jet, N_jet, B_jet, _ = eval_catmull_rom([p0, p1, p2, p3], 12)
        for hi, (m_h, ph_h) in enumerate(((M6, 0.0), (M5, math.pi))):
            h_pts = []
            for ki in range(12):
                u = ki / 11.0
                rad_h = (1.5 + 4.4 * u) * (1.0 - 0.18 * (u ** 3))
                th_h = ph_h + u * math.tau * 1.45
                hp_k = P_jet[ki] + (math.cos(th_h) * rad_h) * N_jet[ki] + (math.sin(th_h) * rad_h) * B_jet[ki]
                h_pts.append((float(hp_k[0]), float(hp_k[1]), float(hp_k[2])))
            sc.add_spline_tube(
                h_pts,
                [0.65, 0.92, 1.02, 0.42], None, mat_id=m_h, part_id=84 + hi, n_rings=12, n_sides=6,
            )
        # 8 Sharp forward-streaming jagged crystalline icicle shards fanning out of the diagonal breath plume!
        b_dir = np.asarray(p3, dtype=np.float32) - np.asarray(p0, dtype=np.float32)
        b_dir = b_dir / max(1e-5, float(np.linalg.norm(b_dir)))
        for k in range(8):
            frac = 0.30 + (k / 7.0) * 0.54
            ka = k * 1.65 + 0.4
            idx_k = min(11, int(frac * 11))
            spread_r = 2.2 + frac * 3.8
            off_v = (math.cos(ka) * N_jet[idx_k] + math.sin(ka) * B_jet[idx_k])
            s_base = P_jet[idx_k] + off_v * (spread_r * 0.52)
            s_dir = b_dir * 0.84 + off_v * 0.54
            s_dir = s_dir / max(1e-5, float(np.linalg.norm(s_dir)))
            sc.add_crystal_prism(tuple(s_base), tuple(s_dir), 4.4 + (k % 2) * 1.2, 0.92, M3 if k % 2 == 0 else M5, 86, n_sides=6)
    elif col == 11:
        sc.add_ring_torus(tp(0.0, 7.5, 12.2), 11.8, 0.78, M6, 87, rot_mat=R_t @ rot_x(55.0), arc_rad=math.pi * 1.1, start_rad=-0.2, n_seg=16, n_sides=6)


# ==============================================================================
# BOSS E9: GLACIAL VALKYRIE SKADI ("Nữ Thần Chiến Trận Băng Giá Skadi")
# Regal armored Norse ice-valkyrie in gleaming frost-silver & pale-gold plate
# armor with royal aurora-lavender cape, iconic winged golden valkyrie helm,
# massive upward-swept crystalline frost-feather angel wings, wielding a blazing
# glacier-cyan Frost Spear in right hand & hexagonal Ice Runic Aegis Shield in left!
# ==============================================================================
E9_PALETTES = {
    M1: "silver",        # Gleaming frost-silver plate armor, pauldrons, greaves, gauntlets & helm dome
    M2: "gold",          # Pale-gold Norse filigree, iconic winged helm-wings, cuirass & hexagonal shield rim
    M3: "aether_violet", # Royal aurora-lavender billowing cape, armored battle-skirt & shield recessed field
    M4: "glass_ice",     # Massive upward-swept crystalline frost-feather angel wings & shield ice facets
    M5: "cyan_core",     # HDR Emissive #1: Ice cyan blazing Frost Spearhead, helm eyes, shield runes & shock-crescent
    M6: "void_core",     # HDR Emissive #2: Aurora lavender twin charge runes, wingtip aura & levitation halo
    M7: "obsidian",      # Deep recessed shadow inside valkyrie helm visor & armor joints for razor contrast
}
E9_EMISSIVES = {
    M5: ((126, 244, 255), (42, 198, 245)),   # Saturated ice cyan (zero white washout!)
    M6: ((222, 166, 255), (168, 92, 238)),   # Saturated aurora lavender
}


def _add_valkyrie_frost_wing(
    sc: ItemSculptBuilder,
    tp_fn: Callable[[float, float, float], tuple[float, float, float]],
    tv_fn: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    sx: float,
    root_l: tuple[float, float, float],
    arch_l: tuple[float, float, float],
    tip_l: tuple[float, float, float],
    part_base: int,
    n_feathers: int = 8,
    f_len: float = 12.2,
    glow_boost: float = 1.0,
) -> None:
    """Upward-swept crystalline frost-feather angel wing rotated properly in torso local space."""
    r_p = np.asarray(tp_fn(*root_l), dtype=np.float32)
    a_p = np.asarray(tp_fn(*arch_l), dtype=np.float32)
    t_p = np.asarray(tp_fn(*tip_l), dtype=np.float32)

    sc.add_spline_tube(
        [tuple(r_p), tuple(a_p), tuple(t_p)],
        [2.25, 1.90, 0.90], [1.75, 1.45, 0.68],
        mat_id=M1, part_id=part_base, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=10,
    )
    sc.add_spline_tube(
        [tuple(r_p), tuple(a_p), tuple(t_p)],
        [1.18, 1.02, 0.58], None,
        mat_id=M2, part_id=part_base + 1, n_rings=8, n_sides=6,
    )

    P_arm, T_arm, _, _, _ = eval_catmull_rom([tuple(r_p), tuple(a_p), tuple(t_p)], n_feathers)
    down_w = np.asarray(tv_fn((sx * 0.16, -0.95, -0.24)), dtype=np.float32)
    down_w = down_w / max(1e-5, float(np.linalg.norm(down_w)))
    n_hint = np.asarray(tv_fn((0.0, 0.14, 0.98)), dtype=np.float32)
    z_out = np.asarray(tv_fn((0.0, 0.0, 1.0)), dtype=np.float32)
    x_side = np.asarray(tv_fn((sx, 0.0, 0.0)), dtype=np.float32)

    for fi in range(n_feathers):
        u = fi / max(1, n_feathers - 1)
        fan_dir = down_w * (1.0 - 0.50 * u) + T_arm[fi] * (0.16 + 0.50 * u) + x_side * (0.16 * u) - z_out * 0.14
        fan_dir = fan_dir / max(1e-5, float(np.linalg.norm(fan_dir)))
        flen_i = f_len * (0.64 + 0.42 * math.sin(min(1.0, u * 1.12) * math.pi * 0.80))
        p0 = P_arm[fi]
        p_mid = p0 + fan_dir * (flen_i * 0.52) + z_out * 0.8
        p_end = p0 + fan_dir * flen_i - z_out * 0.7

        if fi == n_feathers - 1:
            f_mat = M5
        elif fi == n_feathers - 2:
            f_mat = M6
        else:
            f_mat = M4
        sc._add_single_feather(
            p0, p_mid, p_end, 2.50 * (0.90 + 0.18 * (1.0 - abs(u - 0.55))),
            f_mat, part_base + 2 + (fi % 4), n_hint, relief=RELIEF_FEATHER_BARBS,
        )
        if fi < n_feathers - 1:
            c_end = p0 + fan_dir * (flen_i * 0.52) + z_out * 1.05
            c_mid = 0.5 * (p0 + c_end) + z_out * 0.5
            sc._add_single_feather(
                p0 + z_out * 0.5, c_mid, c_end,
                2.20, M1 if fi % 2 == 0 else M4, part_base + 6 + (fi % 2), n_hint, relief=RELIEF_FEATHER_BARBS,
            )
        if fi >= n_feathers - 3 and glow_boost > 1.05:
            sc.sculpt_capsule(tuple(p_mid * 0.35 + p_end * 0.65), tuple(p_end), 0.70 * glow_boost, 0.25, M5 if fi % 2 == 1 else M6, part_base + 8)


def _add_frost_spear(
    sc: ItemSculptBuilder,
    hand_p: tuple[float, float, float],
    dir_v: tuple[float, float, float],
    part_base: int,
    head_scale: float = 1.0,
    rune_ring: bool = False,
    shaft_fwd: float = 9.0,
    shaft_back: float = 10.5,
) -> tuple[float, float, float]:
    """Sculpt Skadi's blazing glacier-cyan Frost Spear and return the spearhead tip position."""
    h = np.asarray(hand_p, dtype=np.float32)
    d = np.asarray(dir_v, dtype=np.float32)
    d = d / max(1e-5, float(np.linalg.norm(d)))
    ref = np.array([0.0, 1.0, 0.0], dtype=np.float32) if abs(float(d[1])) < 0.90 else np.array([1.0, 0.0, 0.0], dtype=np.float32)
    u = np.cross(d, ref)
    u = u / max(1e-5, float(np.linalg.norm(u)))
    v = np.cross(d, u)
    R_sp = np.column_stack([u, v, d]).astype(np.float32)

    butt = h - d * shaft_back
    collar = h + d * shaft_fwd
    tip = collar + d * (10.5 * head_scale)

    sc.sculpt_capsule(tuple(butt), tuple(collar), 1.05, 1.15, M1, part_base, flat_caps=True)
    for frac in (-shaft_back * 0.80, -2.0, shaft_fwd * 0.45, shaft_fwd * 0.92):
        rp = h + d * frac
        sc.add_ring_torus(tuple(rp), 1.40, 0.46, M2, part_base + 1, rot_mat=R_sp, n_seg=12, n_sides=6)
    sc.add_crystal_prism(tuple(butt), tuple(-d), 3.0, 0.95, M4, part_base + 1, n_sides=6)

    # Sculpted Golden Winged Spear Cross-Guard Collar!
    sc.add_beveled_box(tuple(collar), (4.8, 3.2, 3.0), 0.7, M2, part_base + 2, rot_mat=R_sp)
    for side in (-1.0, 1.0):
        w_a = collar + u * (side * 2.0)
        w_b = collar + u * (side * 5.0) + d * 2.5
        sc.sculpt_capsule(tuple(w_a), tuple(w_b), 1.05, 0.35, M2, part_base + 2)

    # Blazing Glacier-Cyan Faceted Frost Spearhead!
    sc.add_crystal_prism(tuple(collar + d * 0.6), tuple(d), 10.2 * head_scale, 2.25 * head_scale, M5, part_base + 3, n_sides=6, tip_frac=0.58)
    for side in (-1.0, 1.0):
        fl_base = collar + d * 1.2 + u * (side * 1.35 * head_scale)
        fl_dir = d * 0.90 + u * (side * 0.44)
        sc.add_crystal_prism(tuple(fl_base), tuple(fl_dir), 5.2 * head_scale, 0.95 * head_scale, M4, part_base + 4, n_sides=4)

    if rune_ring:
        ring_c = collar + d * 3.8
        sc.add_ring_torus(tuple(ring_c), 5.0, 0.88, M6, part_base + 5, rot_mat=R_sp, n_seg=18, n_sides=6)
        sc.add_ring_torus(tuple(ring_c + d * 2.2), 3.6, 0.68, M5, part_base + 5, rot_mat=R_sp, n_seg=16, n_sides=6)

    return (float(tip[0]), float(tip[1]), float(tip[2]))


def _add_hex_ice_aegis(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    part_base: int,
    scale: float = 1.0,
    rune_charge: bool = False,
) -> None:
    """Sculpt Skadi's iconic Hexagonal Ice Runic Aegis Shield (face normal along local +Z)."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)
    rx = 6.8 * scale
    ry = 8.8 * scale

    hex_pts_l = []
    for k in range(6):
        a = math.radians(90.0 + k * 60.0)
        hex_pts_l.append(np.array([math.cos(a) * rx, math.sin(a) * ry, 0.0], dtype=np.float32))

    sc.add_beveled_box(center, (rx * 1.72, ry * 1.62, 2.2 * scale), 0.7, M3, part_base, rot_mat=R, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem(
        tuple(c + R @ np.array([0.0, 0.0, 0.9 * scale], dtype=np.float32)),
        (rx * 0.92, ry * 0.94, 1.9 * scale),
        M4, part_base + 1, rot_mat=R @ rot_x(90.0), n_sides=6,
    )

    rim_w = [tuple(c + R @ (p + np.array([0.0, 0.0, 0.5 * scale], dtype=np.float32))) for p in hex_pts_l]
    rim_w.append(rim_w[0])
    sc.add_spline_tube(rim_w, 1.25 * scale, 1.15 * scale, mat_id=M2, part_id=part_base + 2, n_rings=13, n_sides=8, cap_start=False, cap_end=False)
    for k in range(6):
        cp = c + R @ (hex_pts_l[k] + np.array([0.0, 0.0, 0.65 * scale], dtype=np.float32))
        sc.sculpt_ellipsoid(tuple(cp), (1.35 * scale, 1.35 * scale, 1.15 * scale), M1, part_base + 3, local_rot=R)

    front_c = c + R @ np.array([0.0, 0.0, 2.15 * scale], dtype=np.float32)
    sc.add_faceted_gem(tuple(front_c), (2.3 * scale, 2.9 * scale, 1.15 * scale), M5, part_base + 4, rot_mat=R, n_sides=6)
    for k in range(6):
        a = math.radians(90.0 + k * 60.0)
        p_out = c + R @ np.array([math.cos(a) * rx * 0.68, math.sin(a) * ry * 0.68, 2.0 * scale], dtype=np.float32)
        sc.sculpt_capsule(tuple(front_c), tuple(p_out), 0.58 * scale, 0.36 * scale, M5 if k % 2 == 0 else M6, part_base + 5)

    if rune_charge:
        rc = c + R @ np.array([0.0, 0.0, 3.4 * scale], dtype=np.float32)
        sc.add_ring_torus(tuple(rc), 6.6 * scale, 0.85, M6, part_base + 6, rot_mat=R, n_seg=18, n_sides=6)
        sc.add_ring_torus(tuple(rc), 4.4 * scale, 0.65, M5, part_base + 6, rot_mat=R, n_seg=16, n_sides=6)


def build_e9_skadi(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (1.1 if mode == "idle" else 0.9)
    if is_act:
        if col == 8:
            bob = 1.1   # Shield raised high, spear drawn overhead!
        elif col == 9:
            bob = 1.0   # Wings flared wide charging twin aurora runes!
        elif col == 10:
            bob = -1.8  # Heroic airborne downward-forward spear thrust lunge!
        else:
            bob = 0.6   # Regal hovering recovery

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 13.0
        yaw_deg = math.sin(ang) * 4.5
    elif is_act:
        if col == 8:
            pitch_deg = -4.0
            yaw_deg = -12.0   # Turns left shield forward, draws right spear back-overhead!
        elif col == 9:
            pitch_deg = -4.0
            yaw_deg = 0.0
        elif col == 10:
            pitch_deg = 14.0  # Heroic downward-forward spear thrust lunge!
            yaw_deg = 12.0
        else:
            pitch_deg = -3.0
            yaw_deg = 4.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    waist_y = 22.0 + bob

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(waist_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # 1. HOVERING ARMORED VALKYRIE LEGS, BATTLE-SKIRT, SLEEK LEVITATION HALO & ROYAL CAPE
    sc.add_ring_torus(
        (0.0, 1.4 + bob * 0.25, -1.2 if is_move else 0.0),
        7.4 + (1.0 if col in (9, 10) else 0.35 * math.sin(ang)),
        0.52, M6, 10, rot_mat=rot_x(90.0), n_seg=20, n_sides=6,
    )

    for sx in (-1.0, 1.0):
        lpid = 12 if sx < 0 else 16
        stride = math.sin(ang + (0.0 if sx < 0 else math.pi)) * (2.4 if is_move else 0.7)
        hip = tp(sx * 4.4, -0.8, 0.0)
        if sx < 0:
            knee = tp(-5.2, -8.4, 3.6 + stride * 0.5 + (2.0 if col == 10 else 0.0))
            foot = tp(-5.6, -16.4, -1.0 + stride - (3.0 if is_move else 0.0))
        else:
            knee = tp(5.0, -9.0, 1.4 - stride * 0.5)
            foot = tp(5.6, -17.6, -2.2 - stride - (2.6 if is_move else 0.0))
        sc.sculpt_capsule(hip, knee, 2.7, 2.15, M1, lpid, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_ellipsoid(knee, (2.5, 2.7, 2.6), M2, lpid + 1)
        sc.sculpt_capsule(knee, foot, 2.0, 1.45, M1, lpid + 2, relief=RELIEF_FLUTED_ARMOR)
        sc.add_beveled_box((foot[0], foot[1] - 0.4, foot[2] + 1.4), (3.2, 2.4, 5.0), 0.6, M2, lpid + 3, rot_mat=R_t)

    # Armored Norse Battle-Skirt / Faulds
    sc.add_lofted_shell(
        [tp(0.0, -12.0, -1.0 if is_move else -0.2), tp(0.0, -5.4, -0.3), tp(0.0, 1.2, 0.0)],
        lambda vt, th: (
            (10.6 * (1.0 - 0.34 * vt) * (1.0 + 0.10 * math.cos(th * 6.0))),
            (8.6 * (1.0 - 0.32 * vt) * (1.0 + 0.10 * math.cos(th * 6.0))),
        ),
        M3, 20, relief=RELIEF_BROCADE, n_rings=10, n_sides=18, rot_mat=R_t,
    )
    sc.add_beveled_box(tp(0.0, -5.2, 6.8), (4.6, 11.6, 1.8), 0.5, M2, 21, rot_mat=R_t @ rot_x(8.0), top_scale=0.82)
    sc.sculpt_capsule(tp(0.0, -9.4, 7.9), tp(0.0, -0.8, 7.2), 0.65, 0.65, M5, 21)

    # Royal Billowing Aurora-Lavender Valkyrie Cape behind shoulders (-Z)!
    cape_z_billow = -11.0 if is_move else (-9.2 if col == 10 else (-7.8 if col == 9 else -6.2 - 1.0 * math.sin(ang)))
    sc.add_billowing_cloth(
        [tp(-9.2, 14.6, -4.6), tp(0.0, 15.4, -5.4), tp(9.2, 14.6, -4.6)],
        [tp(-12.2, -14.8, cape_z_billow), tp(0.0, -16.4, cape_z_billow - 1.8), tp(12.2, -14.8, cape_z_billow)],
        M3, 22, relief=RELIEF_BROCADE, belly=3.0, belly_dir=tv((0.0, -0.1, -0.99)),
        pleat_amp=1.0, pleat_freq=3, tatter_amp=0.06, n_u=12, n_v=10, trim_mat=M2,
    )

    # 2. GLEAMING FROST-SILVER & PALE-GOLD PLATE CUIRASS & WINGED PAULDRONS
    sc.add_ring_torus(tp(0.0, 0.8, 0.0), 6.8, 1.55, M2, 24, rot_mat=R_t @ rot_x(90.0), n_seg=18, n_sides=8)
    sc.add_lofted_shell(
        [tp(0.0, 1.0, 0.0), tp(0.0, 8.6, 0.8), tp(0.0, 16.0, 0.0)],
        lambda vt, th: (
            6.4 + 4.4 * (vt ** 0.72),
            5.6 + 2.8 * math.sin(vt * math.pi * 0.82),
        ),
        M1, 25, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=18, rot_mat=R_t,
    )
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(tp(0.0, 3.2, 8.0), tp(sx * 8.2, 14.8, 5.2), 1.25, 1.35, M2, 26)
        sc.sculpt_capsule(tp(0.0, 3.2, -7.0), tp(sx * 8.2, 14.8, -5.0), 1.15, 1.25, M2, 26)
    sc.add_faceted_gem(tp(0.0, 9.8, 8.6), (2.2 + act_u * 0.4, 2.9 + act_u * 0.4, 1.4), M5, 27, rot_mat=R_t, n_sides=6)
    sc.add_ring_torus(tp(0.0, 15.6, 0.2), 6.2, 1.25, M2, 27, rot_mat=R_t @ rot_x(90.0), n_seg=16, n_sides=6)

    for sx in (-1.0, 1.0):
        pid = 28 if sx < 0 else 31
        R_p = R_t @ rot_z(-sx * 24.0)
        sc.add_beveled_box(tp(sx * 11.4, 14.5, 0.2), (7.6, 5.8, 8.4), 1.3, M1, pid, rot_mat=R_p, relief=RELIEF_FLUTED_ARMOR, top_scale=0.72)
        sc.add_ring_torus(tp(sx * 11.4, 12.2, 0.2), 4.8, 0.95, M2, pid + 1, rot_mat=R_p @ rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism(tp(sx * 12.6, 16.4, -0.4), tv((sx * 0.58, 0.78, -0.22)), 4.6, 1.05, M4, pid + 2, n_sides=6)

    # 3. ICONIC WINGED GOLDEN VALKYRIE HELM, GLOWING EYES & AURORA HALO
    R_hd = R_t @ rot_x(6.0 if col == 10 else (-3.0 if col == 8 else 0.0))
    sc.sculpt_ellipsoid(tp(0.0, 21.8, 0.4), (6.3, 6.9, 6.6), M1, 36, local_rot=R_hd, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(tp(0.0, 20.8, 5.0), (8.0, 6.2, 3.2), 0.9, M7, 37, rot_mat=R_hd)
    sc.add_beveled_box(tp(0.0, 24.2, 5.8), (9.4, 2.4, 2.8), 0.6, M2, 38, rot_mat=R_hd @ rot_x(8.0), top_scale=0.80)
    sc.sculpt_capsule(tp(0.0, 24.5, 7.3), tp(0.0, 19.6, 7.3), 0.90, 0.65, M2, 38)
    sc.add_faceted_gem(tp(0.0, 25.4, 6.9), (1.4, 1.9, 1.15), M5, 39, rot_mat=R_hd, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(
            tp(sx * 2.35, 21.6, 7.0), (1.85, 1.10, 1.25), M5, 39,
            local_rot=R_hd @ rot_z(-sx * 14.0),
        )
        hw0 = tp(sx * 5.6, 23.0, 0.8)
        hw1 = tp(sx * 10.6, 27.0, -1.6)
        hw2 = tp(sx * 12.6, 31.2, -4.8)
        sc.add_spline_tube([hw0, hw1, hw2], [1.70, 1.28, 0.44], None, mat_id=M2, part_id=40, n_rings=8, n_sides=6)
        sc.sculpt_capsule(hw1, tp(sx * 13.4, 27.8, -4.2), 1.08, 0.32, M2, 40)
        sc.sculpt_capsule(tp(sx * 8.2, 24.8, -0.6), tp(sx * 11.6, 24.0, -4.0), 0.95, 0.28, M4, 41)

    sc.add_spline_tube(
        [tp(0.0, 27.6, 1.4), tp(0.0, 31.2, -2.4), tp(0.0, 27.0, -7.4)],
        [1.55, 2.0, 0.75], [2.4, 2.6, 1.0],
        mat_id=M3, part_id=42, relief=RELIEF_FEATHER_BARBS, n_rings=8, n_sides=8,
    )
    sc.add_ring_torus(tp(0.0, 24.6, -5.2), 8.2, 0.65, M6, 43, rot_mat=R_hd, n_seg=22, n_sides=6)

    # 4. MASSIVE UPWARD-SWEPT CRYSTALLINE FROST-FEATHER ANGEL WINGS (locked cleanly inside eff_scale!)
    for sx in (-1.0, 1.0):
        wpid = 46 if sx < 0 else 56
        if mode == "idle":
            flap = math.sin(ang) * 1.4
            root_l = (sx * 4.5, 13.0, -4.6)
            arch_l = (sx * 13.8, 22.8 + flap * 0.35, -6.6)
            tip_l = (sx * 22.6, 27.6 + flap * 0.5, -8.4)
            flen, gb = 12.2, 1.0
        elif is_move:
            flap = math.sin(ang) * 1.6
            root_l = (sx * 4.5, 13.0, -5.0)
            arch_l = (sx * 12.6, 21.8 + flap * 0.35, -8.8)
            tip_l = (sx * 20.8, 26.4 + flap * 0.5, -12.4)
            flen, gb = 12.0, 1.05
        elif col == 8:
            # Tuck right wing slightly inward/back so the raised Frost Spear separates crisply against dark sky!
            if sx < 0:
                root_l = (sx * 4.5, 13.2, -4.8)
                arch_l = (sx * 11.2, 22.8, -7.2)
                tip_l = (sx * 17.6, 26.8, -10.5)
                flen, gb = 11.2, 1.22
            else:
                root_l = (sx * 4.5, 13.2, -4.6)
                arch_l = (sx * 13.4, 23.4, -5.8)
                tip_l = (sx * 21.8, 28.2, -7.6)
                flen, gb = 12.2, 1.22
        elif col == 9:
            # ATK:9 — Wide angelic wing flare strictly inside locked eff_scale!
            root_l = (sx * 4.5, 13.2, -4.4)
            arch_l = (sx * 15.0, 23.6, -5.2)
            tip_l = (sx * 23.8, 28.0, -5.8)
            flen, gb = 12.4, 1.40
        elif col == 10:
            root_l = (sx * 4.5, 13.2, -4.8)
            arch_l = (sx * 14.0, 23.2, -8.0)
            tip_l = (sx * 22.4, 27.8, -11.4)
            flen, gb = 12.2, 1.42
        else:
            root_l = (sx * 4.5, 13.2, -4.6)
            arch_l = (sx * 14.2, 23.0, -6.0)
            tip_l = (sx * 22.6, 27.6, -7.8)
            flen, gb = 12.2, 1.15

        _add_valkyrie_frost_wing(sc, tp, tv, sx, root_l, arch_l, tip_l, wpid, n_feathers=8, f_len=flen, glow_boost=gb)

    # 5. ARTICULATED VALKYRIE ARMS, BLAZING FROST SPEAR (RIGHT/-X) & HEXAGONAL ICE AEGIS SHIELD (LEFT/+X)!
    sw_r = math.sin(ang) * 1.2
    sw_l = math.cos(ang) * 1.2

    # Right Arm (-X): Wields Blazing Glacier-Cyan Frost Spear!
    sh_r = tp(-11.2, 12.6, 0.4)
    if mode == "idle":
        el_r = tp(-15.5, 6.2 + sw_r * 0.5, 2.2)
        hd_r = tp(-14.2, 8.2 + sw_r, 8.4)
        sp_dir = tv((-0.14, 0.62, 0.77))
        sp_sc, sp_ring, sfwd, sback = 1.0, False, 8.8, 10.2
    elif is_move:
        el_r = tp(-16.0, 7.0 + sw_r * 0.5, -2.2)
        hd_r = tp(-15.0, 5.2 + sw_r, 4.2)
        sp_dir = tv((0.05, 0.14, 0.98))
        sp_sc, sp_ring, sfwd, sback = 1.0, False, 8.8, 10.2
    elif col == 8:
        # ATK:8 — Draws Frost Spear HIGH & WIDE outside right wing silhouette so golden haft & cyan point read cleanly!
        el_r = tp(-16.0, 13.2, 2.8)
        hd_r = tp(-18.8, 15.8, 4.4)
        sp_dir = tv((-0.62, 0.50, 0.60))
        sp_sc, sp_ring, sfwd, sback = 1.08, False, 5.2, 8.2
    elif col == 9:
        # ATK:9 — Holds Frost Spear raised outward-forward charging blazing aurora rune!
        el_r = tp(-16.4, 13.4, 2.4)
        hd_r = tp(-16.6, 15.6, 8.2)
        sp_dir = tv((-0.12, 0.52, 0.84))
        sp_sc, sp_ring, sfwd, sback = 1.18, True, 7.8, 9.6
    elif col == 10:
        # ATK:10 — Heroic downward-forward spear thrust lunge driving unobstructed spearhead cleanly through shock-wave apex!
        el_r = tp(-14.6, 11.6, 5.4)
        hd_r = tp(-11.4, 10.2, 11.2)
        sp_dir = tv((-0.42, -0.22, 0.88))
        sp_sc, sp_ring, sfwd, sback = 1.24, False, 7.4, 9.2
    else:
        el_r = tp(-16.2, 7.8, 1.6)
        hd_r = tp(-16.5, 5.8, 7.4)
        sp_dir = tv((-0.32, 0.36, 0.88))
        sp_sc, sp_ring, sfwd, sback = 1.04, False, 8.4, 9.8

    sc.sculpt_capsule(sh_r, el_r, 2.35, 1.95, M1, 66, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid(el_r, (2.3, 2.3, 2.3), M2, 66)
    sc.sculpt_capsule(el_r, hd_r, 2.0, 2.15, M1, 67, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(hd_r, (3.8, 3.8, 4.0), 0.8, M2, 67, rot_mat=R_t)
    spear_tip = _add_frost_spear(sc, hd_r, sp_dir, 68, head_scale=sp_sc, rune_ring=sp_ring, shaft_fwd=sfwd, shaft_back=sback)

    # Left Arm (+X): Bears Hexagonal Ice Runic Aegis Shield!
    sh_l = tp(11.2, 12.6, 0.4)
    if mode == "idle":
        el_l = tp(15.2, 6.2 + sw_l * 0.5, 2.8)
        hd_l = tp(13.8, 7.6 + sw_l, 9.0)
        sh_rot = R_t @ rot_y(24.0) @ rot_x(-6.0)
        sh_sc, sh_charge = 1.0, False
    elif is_move:
        el_l = tp(14.4, 7.8 + sw_l * 0.5, 4.6)
        hd_l = tp(11.0, 9.0 + sw_l, 11.0)
        sh_rot = R_t @ rot_y(16.0) @ rot_x(8.0)
        sh_sc, sh_charge = 1.0, False
    elif col == 8:
        # ATK:8 — Raises Hexagonal Ice Aegis Shield HIGH IN FRONT guarding chest & helm!
        el_l = tp(13.0, 10.6, 6.6)
        hd_l = tp(6.6, 13.6, 13.2)
        sh_rot = R_t @ rot_y(10.0) @ rot_x(-10.0)
        sh_sc, sh_charge = 1.08, False
    elif col == 9:
        # ATK:9 — Presents Aegis Shield outward-forward charging blazing twin aurora runes!
        el_l = tp(15.6, 10.6, 4.0)
        hd_l = tp(15.6, 11.4, 10.2)
        sh_rot = R_t @ rot_y(12.0) @ rot_x(-4.0)
        sh_sc, sh_charge = 1.12, True
    elif col == 10:
        # ATK:10 — Sweeps shield flank-back counterbalancing the heroic right-hand spear thrust!
        el_l = tp(16.2, 9.2, -1.6)
        hd_l = tp(17.8, 8.2, 3.6)
        sh_rot = R_t @ rot_y(46.0) @ rot_x(6.0)
        sh_sc, sh_charge = 1.04, False
    else:
        el_l = tp(15.2, 7.4, 3.0)
        hd_l = tp(14.0, 8.6, 9.4)
        sh_rot = R_t @ rot_y(22.0) @ rot_x(-4.0)
        sh_sc, sh_charge = 1.02, False

    sc.sculpt_capsule(sh_l, el_l, 2.35, 1.95, M1, 75, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid(el_l, (2.3, 2.3, 2.3), M2, 75)
    sc.sculpt_capsule(el_l, hd_l, 2.0, 2.15, M1, 76, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(hd_l, (3.8, 3.8, 4.0), 0.8, M2, 76, rot_mat=R_t)
    sh_center = tuple(np.asarray(hd_l, dtype=np.float32) + sh_rot @ np.array([0.0, 0.5, 2.4], dtype=np.float32))
    _add_hex_ice_aegis(sc, sh_center, sh_rot, 77, scale=sh_sc, rune_charge=sh_charge)

    # 6. SIGNATURE DRAMATIC FRONT ATK:8..10 FROST SPEAR SHOCK-CRESCENT & AURORA RUNES!
    if col == 8:
        sc.sculpt_ellipsoid(spear_tip, (2.2, 2.2, 2.2), M5, 84)
        sc.add_ring_torus(spear_tip, 3.2, 0.68, M6, 84, rot_mat=R_t @ rot_x(25.0), n_seg=16, n_sides=6)
    elif col == 10:
        # ATK:10 — BOLD WIDE HORIZONTAL/DIAGONAL THRUST-WAVE SHOCK-CRESCENT centered around unobstructed spearhead apex!
        d_w = np.asarray(sp_dir, dtype=np.float32)
        d_w = d_w / max(1e-5, float(np.linalg.norm(d_w)))
        u_w = np.cross(np.array([0.0, 1.0, 0.0], dtype=np.float32), d_w)
        u_w = u_w / max(1e-5, float(np.linalg.norm(u_w)))
        v_w = np.cross(d_w, u_w)
        # Local X = horizontal flank u_w, local Y = forward thrust d_w, local Z = wave normal v_w (slight diagonal bank!)
        R_wave = np.column_stack([u_w, d_w, v_w]).astype(np.float32) @ rot_y(16.0)
        tip_arr = np.asarray(spear_tip, dtype=np.float32)
        # Place crescent center behind spearhead so the glowing spear point pierces cleanly OUT of the leading apex!
        wave_c = tip_arr - d_w * 15.8
        sc.add_ring_torus(
            tuple(wave_c), 15.6, 2.05, M5, 85,
            rot_mat=R_wave, arc_rad=math.pi * 0.84, start_rad=math.pi * 0.08, n_seg=22, n_sides=8,
        )
        sc.add_ring_torus(
            tuple(wave_c - d_w * 1.4), 13.0, 1.35, M6, 86,
            rot_mat=R_wave, arc_rad=math.pi * 0.78, start_rad=math.pi * 0.11, n_seg=18, n_sides=6,
        )
        # Twin swept thrust-chevron shock wakes flaring symmetrically from the spear collar behind the unobstructed tip!
        collar_p = tip_arr - d_w * 8.6
        for side in (-1.0, 1.0):
            ch_end = collar_p + u_w * (side * 12.2) - d_w * 7.8 + v_w * (side * 1.6)
            sc.sculpt_capsule(tuple(collar_p + u_w * (side * 2.2)), tuple(ch_end), 1.45, 0.42, M5, 87)
            sc.sculpt_capsule(
                tuple(collar_p - d_w * 2.4 + u_w * (side * 2.8)),
                tuple(ch_end - d_w * 2.2),
                1.05, 0.32, M6, 87,
            )


# ==============================================================================
# BESPOKE PROJECTILES (6x8 of 48x48, crisp elongated 3/4 profile, 0 clips!)
# ==============================================================================
def build_proj_s16_cryo_fang(sc: ItemSculptBuilder, col: int) -> None:
    """Crisp 3/4 profile faceted razor icicle lance wreathed in rotating aurora frost rings."""
    spin = col * 60.0
    R_pose = rot_z(-26.0) @ rot_y(58.0) @ rot_x(16.0)
    R_spin = R_pose @ rot_z(spin)

    p_tail = R_pose @ np.array([0.0, 0.0, -14.0], dtype=np.float32)
    d_fwd = R_pose @ np.array([0.0, 0.0, 1.0], dtype=np.float32)
    # Elongated faceted razor icicle shaft & pyramidal point
    sc.add_crystal_prism(tuple(p_tail), tuple(d_fwd), 28.0, 3.6, M3, 1, n_sides=6, tip_frac=0.52)
    # Blazing glacier-cyan lance edge core & razor tip!
    p_mid = R_pose @ np.array([0.0, 0.0, -1.0], dtype=np.float32)
    sc.add_crystal_prism(tuple(p_mid), tuple(d_fwd), 16.0, 2.6, M5, 2, n_sides=6, tip_frac=0.66)
    # Pearl-silver faceted swept icicle tail fins
    for k in range(3):
        a = math.radians(spin * 0.5 + k * 120.0)
        f0 = R_pose @ np.array([math.cos(a) * 2.6, math.sin(a) * 2.6, -5.2], dtype=np.float32)
        fd = R_pose @ np.array([math.cos(a) * 0.46, math.sin(a) * 0.46, -0.88], dtype=np.float32)
        sc.add_crystal_prism(tuple(f0), tuple(fd), 6.8, 1.35, M1, 3, n_sides=4)

    # Twin tilted rotating aurora frost rings wreathing the lance waist!
    sc.add_ring_torus((0.0, 0.0, 0.0), 8.2, 1.10, M6, 4, rot_mat=R_spin @ rot_x(24.0), n_seg=18, n_sides=6)
    sc.add_ring_torus(
        tuple(R_pose @ np.array([0.0, 0.0, 4.2], dtype=np.float32)),
        6.2, 0.90, M5, 5, rot_mat=R_pose @ rot_z(-spin) @ rot_y(26.0), n_seg=16, n_sides=6,
    )


def build_proj_e9_valkyrie_spear(sc: ItemSculptBuilder, col: int) -> None:
    """Crisp 3/4 profile winged gilded frost javelin with glowing cyan spearhead & lavender fletching."""
    spin = col * 60.0
    R_pose = rot_z(-26.0) @ rot_y(60.0) @ rot_x(16.0)
    R_roll = R_pose @ rot_z(spin)

    p_tail = R_pose @ np.array([0.0, 0.0, -14.2], dtype=np.float32)
    p_col = R_pose @ np.array([0.0, 0.0, 2.2], dtype=np.float32)
    d_fwd = R_pose @ np.array([0.0, 0.0, 1.0], dtype=np.float32)
    # Gleaming gilded pale-gold javelin shaft
    sc.sculpt_capsule(tuple(p_tail), tuple(p_col), 1.30, 1.50, M2, 1, flat_caps=True)

    # Sculpted Golden Valkyrie Mini-Wings at javelin collar!
    sc.add_ring_torus(tuple(p_col), 2.3, 0.85, M1, 2, rot_mat=R_roll, n_seg=12, n_sides=6)
    for side in (-1.0, 1.0):
        w0 = R_roll @ np.array([side * 1.8, 0.0, 2.2], dtype=np.float32)
        w1 = R_roll @ np.array([side * 8.2, 1.8, -2.4], dtype=np.float32)
        w2 = R_roll @ np.array([side * 6.5, -1.0, -5.2], dtype=np.float32)
        sc.sculpt_capsule(tuple(w0), tuple(w1), 1.50, 0.50, M2, 3)
        sc.sculpt_capsule(tuple(w0), tuple(w2), 1.20, 0.40, M1, 3)

    # Blazing Glacier-Cyan Faceted Frost Spearhead!
    sc.add_crystal_prism(tuple(p_col), tuple(d_fwd), 13.0, 3.0, M5, 4, n_sides=6, tip_frac=0.64)
    sc.add_ring_torus(tuple(p_col + d_fwd * 3.0), 4.6, 0.78, M6, 5, rot_mat=R_roll, n_seg=16, n_sides=6)

    # Royal Aurora-Lavender Feather Fletching vanes at tail!
    for k in range(3):
        a = math.radians(spin + k * 120.0)
        fl0 = R_pose @ np.array([math.cos(a) * 1.3, math.sin(a) * 1.3, -8.5], dtype=np.float32)
        fl1 = R_pose @ np.array([math.cos(a) * 5.6, math.sin(a) * 5.6, -14.2], dtype=np.float32)
        sc.sculpt_capsule(tuple(fl0), tuple(fl1), 1.45, 0.50, M3 if k % 2 == 0 else M6, 6)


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


def run_batch_03() -> None:
    t0 = time.perf_counter()
    print("[Batch 03] Baking S16 Frost Wyvern Borealis (12x24 of 112x112)...")
    s16_base_scale = 1.38
    s16_alb, s16_nrm, s16_emi = bake_single_boss_trio(
        "boss_s16_frost_wyvern_borealis",
        build_s16_borealis,
        S16_PALETTES,
        S16_EMISSIVES,
        spec_mats={M1, M2, M3},
        frame_px=112,
        base_scale=s16_base_scale,
    )
    c16, h16, m16, fc16 = _measure_sheet_metrics(s16_alb, 12, 24, 112)
    eff16, pop16 = _verify_zero_scale_pop(
        "boss_s16_frost_wyvern_borealis", build_s16_borealis, S16_PALETTES, S16_EMISSIVES, {M1, M2, M3}, 112, s16_base_scale
    )
    print(f"  -> S16 baked in {time.perf_counter() - t0:.2f}s (clips={c16}, scale_pop_cells={pop16}, eff_scale={eff16:.3f}, band0 H-fill={h16:.1f}%, max-span fill={m16:.1f}%, front W/H={fc16})")
    assert c16 == 0, f"S16 clipped {c16} cells!"
    assert pop16 == 0, f"S16 had {pop16} scale-pop cells!"

    t1 = time.perf_counter()
    print("[Batch 03] Baking E9 Glacial Valkyrie Skadi (12x24 of 112x112)...")
    e9_base_scale = 1.42
    e9_alb, e9_nrm, e9_emi = bake_single_boss_trio(
        "boss_e9_glacial_valkyrie_skadi",
        build_e9_skadi,
        E9_PALETTES,
        E9_EMISSIVES,
        spec_mats={M1, M2, M4},
        frame_px=112,
        base_scale=e9_base_scale,
    )
    c9, h9, m9, fc9 = _measure_sheet_metrics(e9_alb, 12, 24, 112)
    eff9, pop9 = _verify_zero_scale_pop(
        "boss_e9_glacial_valkyrie_skadi", build_e9_skadi, E9_PALETTES, E9_EMISSIVES, {M1, M2, M4}, 112, e9_base_scale
    )
    print(f"  -> E9 baked in {time.perf_counter() - t1:.2f}s (clips={c9}, scale_pop_cells={pop9}, eff_scale={eff9:.3f}, band0 H-fill={h9:.1f}%, max-span fill={m9:.1f}%, front W/H={fc9})")
    assert c9 == 0, f"E9 clipped {c9} cells!"
    assert pop9 == 0, f"E9 had {pop9} scale-pop cells!"

    print("[Batch 03] Baking bespoke projectiles (6x8 of 48x48) & bespoke sigils (128x128)...")
    p_s16 = bake_boss_projectile_trio(
        "vfx_boss_s16_cryo_fang",
        build_proj_s16_cryo_fang,
        S16_PALETTES,
        S16_EMISSIVES,
        spec_mats={M1, M2, M3},
    )
    p_e9 = bake_boss_projectile_trio(
        "vfx_boss_e9_valkyrie_spear",
        build_proj_e9_valkyrie_spear,
        E9_PALETTES,
        E9_EMISSIVES,
        spec_mats={M1, M2, M4},
    )
    cp16, _, _, _ = _measure_sheet_metrics(Image.open(p_s16).convert("RGBA"), 6, 8, 48)
    cp9, _, _, _ = _measure_sheet_metrics(Image.open(p_e9).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectiles verified: S16 clips={cp16}, E9 clips={cp9}")
    assert cp16 == 0 and cp9 == 0, f"Projectile border clip! S16={cp16}, E9={cp9}"

    sig_s16 = bake_boss_sigil_png(
        "sigil_s16.png",
        primary_rgb=(90, 224, 248),
        secondary_rgb=(136, 152, 245),
        n_points=6,
        gear_notches=12,
        sigil_style="frost_snowflake",
    )
    sig_e9 = bake_boss_sigil_png(
        "sigil_e9.png",
        primary_rgb=(82, 208, 240),
        secondary_rgb=(196, 132, 236),
        n_points=8,
        gear_notches=16,
        sigil_style="valkyrie_aegis_rune",
    )

    board_p = render_boss_batch_turnaround_board(
        3,
        [
            ("boss_s16_frost_wyvern_borealis", "S16 Cự Long Băng Giá Borealis", 112, s16_alb, s16_nrm, s16_emi, p_s16, sig_s16),
            ("boss_e9_glacial_valkyrie_skadi", "E9 Nữ Thần Chiến Trận Băng Giá Skadi", 112, e9_alb, e9_nrm, e9_emi, p_e9, sig_e9),
        ],
    )
    print(f"[Batch 03] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_03()
