"""Batch 08 Expansion Boss Baker (E12 Crimson Count Nosferatu).

Bakes:
  - assets/creatures/boss_e12_crimson_count_nosferatu_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_e12_blood_fang_blade_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_e12.png (128x128, crimson_bat_sigil)
  - exports/turnaround_boss_batch_08.png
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
from lib_boss_sculptor import _compute_smooth_vertex_normals, eval_catmull_rom

M7 = 7  # Pale alabaster aristocratic vampire visage, pointed ears, sharp twin fangs & clawed noble hands
M8 = 8  # Blackened gothic steel & deep shadow recesses (Diadem band, slicked-back widow's-peak hair, eye & heart cavities)


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    act_map = {8: 0.52, 9: 0.96, 10: 1.0, 11: 0.42}
    rec_map = {8: -0.58, 9: -0.88, 10: 1.0, 11: 0.40}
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
# BOSS E12: CRIMSON COUNT NOSFERATU ("Bá Tước Huyết Nguyệt Nosferatu")
# Aristocratic Gothic Vampire Lord in towering high-collared crimson-and-obsidian
# baroque cloak, pale alabaster fanged visage crowned with a jagged blood-ruby &
# blackened-silver Gothic Diadem, twin sweeping crimson-veined Vampire Bat Wings
# reinforced with rose-gold clockwork organ-ribs, glowing scarlet Blood-Heart
# reactor inside obsidian ribbed chestplate, floating twin crimson blood-swords /
# organ-batons flanking him, and swirling crimson mist tail below!
# ==============================================================================
E12_PALETTES = {
    M1: "obsidian",       # Baroque obsidian ribbed chestplate, outer vampire cloak, wing bone arms & vambraces
    M2: "rose_gold",      # Aristocratic rose-gold clockwork organ-ribs, baroque brocade rims, ribcage vault & crossguards
    M3: "crimson_metal",  # Deep regal crimson baroque cloak lining, high-collar interior, bat-wing membranes (non-emissive!)
    M4: "silver",         # Blackened/aristocratic Gothic silver: Diadem spires, cathedral organ pipes, fangs/claws, sword edges
    M5: "crimson_core",   # HDR Emissive #1: Saturated crimson-ruby glow (eyes, Blood-Heart reactor, crown ruby, chalices, beams)
    M6: "magenta_core",   # HDR Emissive #2: Saturated violet-rose arcane accents (mist runes, harmonic rings, fang sparks)
    M7: "paladin_ivory",  # Pale alabaster aristocratic vampire skin, pointed ears, sharp twin fangs & noble hands
    M8: "dark_steel",     # Deep gothic blackened-steel recesses (widow's-peak hair, Diadem circlet, eye & chest shrine cavity)
}
E12_EMISSIVES = {
    M5: ((252, 34, 68), (192, 12, 42)),     # Rich saturated scarlet-ruby (ZERO white washout!)
    M6: ((232, 72, 206), (154, 24, 146)),   # Rich gothic violet-rose glow (ZERO white washout!)
}


def _add_vampire_organ_bat_wing(
    sc: ItemSculptBuilder,
    root: tuple[float, float, float],
    rot_mat: np.ndarray,
    side: float,
    part_base: int,
    spread: float = 1.0,
    fold_up: float = 0.0,
    flare_glow: float = 0.0,
    z_sweep: float = 1.0,
) -> tuple[float, float, float]:
    """Sculpt a tall articulated crimson-veined Vampire Bat Wing reinforced with rose-gold clockwork organ-ribs!"""
    r0 = np.asarray(root, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def wp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = r0 + R @ np.array([side * x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def wv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([side * vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Tall regal sweeping bat-wing proportions (compact horizontal X for huge eff_scale, rich -Z depth for side views!)
    sp = float(spread)
    zs = float(z_sweep)
    elbow = np.array([3.9 * sp, 4.4 + fold_up * 2.4, -3.4 * zs], dtype=np.float32)
    wrist = np.array([8.8 * sp, 10.6 + fold_up * 4.2, -5.2 * zs], dtype=np.float32)
    flank = np.array([0.8, -12.6 + fold_up * 2.4, -2.4 * zs], dtype=np.float32)

    p_root = wp(0.0, 0.0, 0.0)
    p_elbow = wp(float(elbow[0]), float(elbow[1]), float(elbow[2]))
    p_wrist = wp(float(wrist[0]), float(wrist[1]), float(wrist[2]))
    p_flank = wp(float(flank[0]), float(flank[1]), float(flank[2]))

    # 1. Main Obsidian Wing-Arm Bone + Rose-Gold Clockwork Gear Joint Collars!
    sc.add_spline_tube(
        [p_root, p_elbow, p_wrist],
        [1.42, 1.20, 1.02], None,
        mat_id=M1, part_id=part_base, relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=8,
    )
    for jp, jr in ((p_elbow, 1.46), (p_wrist, 1.36)):
        sc.add_ring_torus(jp, jr, 0.42, M2, part_base + 1, rot_mat=R @ rot_y(90.0), n_seg=12, n_sides=6)
        sc.sculpt_ellipsoid(jp, (jr * 0.70, jr * 0.70, jr * 0.70), M5 if flare_glow > 0.55 else M2, part_base + 1, local_rot=R)

    # 2. Rose-Gold Clockwork Organ-Rib Pipes mounted along upper leading wing-arm ridge!
    for oi, (ot, olen) in enumerate([(0.24, 3.3), (0.48, 4.3), (0.72, 3.6), (0.92, 2.6)]):
        base_loc = (1.0 - ot) * elbow + ot * wrist
        p_ob = wp(float(base_loc[0]), float(base_loc[1]) + 0.3, float(base_loc[2]))
        p_ot = wp(float(base_loc[0]) + 0.4, float(base_loc[1]) + olen, float(base_loc[2]) - 0.8)
        sc.sculpt_capsule(p_ob, p_ot, 0.54, 0.46, M2 if oi % 2 == 0 else M4, part_base + 2, flat_caps=True)
        sc.add_ring_torus(p_ot, 0.56, 0.22, M2, part_base + 2, rot_mat=R @ rot_x(90.0), n_seg=10, n_sides=5)
        if flare_glow > 0.50 and oi in (1, 2):
            sc.add_crystal_prism(p_ot, wv(0.12, 0.96, -0.18), 1.8 + flare_glow * 1.4, 0.42, M5, part_base + 2, n_sides=4)

    # 3. Gleaming Gothic Silver Thumb-Claw Spur curving sharply off the Wing Wrist Apex!
    claw_m = wp(float(wrist[0]) + 0.8, float(wrist[1]) + 2.4, float(wrist[2]) + 1.0)
    claw_t = wp(float(wrist[0]) + 1.9, float(wrist[1]) + 3.6, float(wrist[2]) + 2.2)
    sc.add_spline_tube([p_wrist, claw_m, claw_t], [0.84, 0.54, 0.18], None, mat_id=M4, part_id=part_base + 3, n_rings=7, n_sides=6)

    # 4. Four Sweeping Articulated Bat Finger-Ribs (sweeping gracefully outward & aft for dramatic 3D profile!)
    f_specs = [
        (4.5 * sp, 1.4 + fold_up * 1.6, -2.2 * zs, 7.6 * sp, -2.4 + fold_up * 2.8, -4.6 * zs),
        (4.1 * sp, -3.6 + fold_up * 1.2, -1.9 * zs, 6.8 * sp, -11.2 + fold_up * 2.2, -4.0 * zs),
        (2.4 * sp, -7.8 + fold_up * 0.9, -1.5 * zs, 3.8 * sp, -17.6 + fold_up * 1.6, -3.2 * zs),
        (0.5 * sp, -9.8 + fold_up * 0.7, -1.1 * zs, 0.7 * sp, -18.8 + fold_up * 1.3, -2.2 * zs),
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
        rib_mat = M2 if fi in (0, 2) else M1
        sc.add_spline_tube(
            [p_wrist, p_m, p_t],
            [0.78, 0.52, 0.24], None,
            mat_id=rib_mat, part_id=part_base + 4, n_rings=8, n_sides=6,
        )
        sc.sculpt_ellipsoid(p_m, (0.62, 0.62, 0.62), M2, part_base + 4, local_rot=R)
        if flare_glow > 0.72 and fi < 3:
            sc.sculpt_capsule(p_m, p_t, 0.28, 0.14, M5, part_base + 5)

    p_mid_flank = wp(float(elbow[0]) * 0.55, float(elbow[1]) - 5.6, float(elbow[2]) - 0.8)
    P_flank, _, _, _, _ = eval_catmull_rom([p_wrist, p_mid_flank, p_flank], 8)
    finger_curves.append(P_flank)

    # 5. Deeply Scalloped Crimson-Veined Double-Sided Bat Wing Membranes (Non-Emissive Rich Velvet-Crimson!)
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
                scallop = (v * v) * math.sin(u * math.pi) * 0.30
                v_eff = max(0.0, v - scallop)
                fv = v_eff * (n_v - 1)
                k0 = min(n_v - 2, int(fv))
                fk = fv - k0
                pa = cA[k0] * (1.0 - fk) + cA[k0 + 1] * fk
                pb = cB[k0] * (1.0 - fk) + cB[k0 + 1] * fk
                p_mix = pa * (1.0 - u) + pb * u
                p_mix = p_mix + camber_dir * (math.sin(u * math.pi) * math.sin(v * math.pi) * 1.10)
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
            mat_id=M3, part_id=part_base + 6 + pi,
            relief=RELIEF_BONE_VEIN, v_uvw=v_uvw, double_sided=True,
        )

    return outer_tip_world


def _add_floating_blood_sword(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    length: float,
    part_base: int,
    glow_boost: float = 0.0,
) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    """Sculpt a floating aristocratic Gothic Crimson Blood-Sword / Organ-Baton flanking Nosferatu."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def lp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def lv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    hilt_y = -length * 0.28
    tip_y = length * 0.72
    hilt_p = lp(0.0, hilt_y, 0.0)
    tip_p = lp(0.0, tip_y, 0.0)
    pommel_p = lp(0.0, hilt_y - length * 0.24, 0.0)

    sc.add_ornate_blade(
        hilt_p, tip_p,
        width=1.42, thickness=0.62,
        mat_blade=M4, mat_fuller=M5, mat_guard=M2,
        part_id=part_base,
        side_hint=lv(0.0, 0.0, 1.0),
        guard_span=2.05,
    )
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism(
            lp(sx * 1.4, hilt_y + 0.35, 0.0),
            lv(sx * 0.84, 0.54, 0.0),
            2.1, 0.48, M2, part_base + 1, n_sides=4,
        )
    sc.sculpt_capsule(pommel_p, hilt_p, 0.58, 0.68, M1, part_base + 2)
    sc.add_faceted_gem(pommel_p, (0.85, 1.05, 0.85), M6, part_base + 2, rot_mat=R, n_sides=6)
    g_s = 1.0 + glow_boost * 0.38
    sc.add_faceted_gem(lp(0.0, hilt_y + 0.55, 0.0), (0.88 * g_s, 1.02 * g_s, 0.88 * g_s), M5, part_base + 3, rot_mat=R, n_sides=6)
    if glow_boost > 0.55:
        sc.add_ring_torus(lp(0.0, hilt_y + length * 0.42, 0.0), 1.45, 0.30, M6, part_base + 4, rot_mat=R @ rot_x(90.0), n_seg=12, n_sides=5)

    return tip_p, pommel_p


def _add_nosferatu_head_and_diadem(
    sc: ItemSculptBuilder,
    tp: Callable[[float, float, float], tuple[float, float, float]],
    tv: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    R_t: np.ndarray,
    col: int,
    ang: float,
    part_base: int,
) -> None:
    """Sculpt Nosferatu's sharply peaked twin-point Dracula high-collar, alabaster fanged visage & Blood-Ruby Diadem!"""
    head_y = 12.2
    head_z = 1.25
    R_h = R_t

    # 1. TWIN-PEAKED GOTHIC BAROQUE DRACULA COLLAR (Dips at center behind Diadem, soars to wicked twin peaks!)
    collar_flare = 1.06 if col == 11 else (1.03 if col in (8, 9) else 1.0)
    col_top_outer = [
        tp(-8.4 * collar_flare, head_y + 7.2, head_z - 1.8),
        tp(-5.6 * collar_flare, head_y + 6.4, head_z - 4.8),
        tp(0.0, head_y + 2.8, head_z - 6.0),
        tp(5.6 * collar_flare, head_y + 6.4, head_z - 4.8),
        tp(8.4 * collar_flare, head_y + 7.2, head_z - 1.8),
    ]
    col_bot_outer = [
        tp(-5.2, head_y - 5.6, head_z - 0.6),
        tp(-3.8, head_y - 6.0, head_z - 3.6),
        tp(0.0, head_y - 6.2, head_z - 4.4),
        tp(3.8, head_y - 6.0, head_z - 3.6),
        tp(5.2, head_y - 5.6, head_z - 0.6),
    ]
    sc.add_billowing_cloth(
        col_top_outer, col_bot_outer,
        mat_id=M1, part_id=part_base, relief=RELIEF_BROCADE,
        belly=1.8, belly_dir=tv((0.0, 0.10, -1.0)),
        pleat_amp=0.35, pleat_freq=3, tatter_amp=0.0, n_u=14, n_v=10,
    )
    col_top_inner = [
        tp(-7.8 * collar_flare, head_y + 6.7, head_z - 1.1),
        tp(-5.0 * collar_flare, head_y + 5.9, head_z - 3.9),
        tp(0.0, head_y + 2.5, head_z - 5.0),
        tp(5.0 * collar_flare, head_y + 5.9, head_z - 3.9),
        tp(7.8 * collar_flare, head_y + 6.7, head_z - 1.1),
    ]
    col_bot_inner = [
        tp(-4.7, head_y - 5.3, head_z + 0.1),
        tp(-3.4, head_y - 5.7, head_z - 2.8),
        tp(0.0, head_y - 5.9, head_z - 3.6),
        tp(3.4, head_y - 5.7, head_z - 2.8),
        tp(4.7, head_y - 5.3, head_z + 0.1),
    ]
    sc.add_billowing_cloth(
        col_top_inner, col_bot_inner,
        mat_id=M3, part_id=part_base + 1, relief=RELIEF_BROCADE,
        belly=1.3, belly_dir=tv((0.0, 0.10, -1.0)),
        pleat_amp=0.25, pleat_freq=3, tatter_amp=0.0, n_u=14, n_v=10,
    )
    # Sculpted rose-gold filigree baroque crest & twin cathedral spire finials at collar tips!
    sc.add_spline_tube(
        col_top_outer, [0.54, 0.68, 0.56, 0.68, 0.54], None,
        mat_id=M2, part_id=part_base + 2, n_rings=14, n_sides=6,
    )
    for sx in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                tp(sx * 5.0, head_y - 5.4, head_z - 0.3),
                tp(sx * 7.2 * collar_flare, head_y + 1.0, head_z - 0.8),
                tp(sx * 8.4 * collar_flare, head_y + 7.2, head_z - 1.8),
            ],
            [0.62, 0.68, 0.48], None, mat_id=M2, part_id=part_base + 2, n_rings=10, n_sides=6,
        )
        sc.add_crystal_prism(
            tp(sx * 8.4 * collar_flare, head_y + 7.2, head_z - 1.8),
            tv((sx * 0.32, 0.92, -0.22)),
            2.2, 0.52, M2, part_base + 2, n_sides=4,
        )

    # 2. PALE ALABASTER CHISELED ARISTOCRATIC VAMPIRE VISAGE + POINTED EARS + SHARP TWIN FANGS!
    sc.sculpt_capsule(tp(0.0, head_y - 5.2, head_z - 0.2), tp(0.0, head_y - 2.6, head_z + 0.2), 1.85, 1.55, M7, part_base + 3)
    sc.add_beveled_box(tp(0.0, head_y - 4.7, head_z + 2.0), (2.7, 3.0, 1.2), 0.35, M7, part_base + 3, rot_mat=R_h, top_scale=1.25)
    sc.add_faceted_gem(tp(0.0, head_y - 4.1, head_z + 2.75), (0.95, 1.15, 0.62), M5, part_base + 3, rot_mat=R_h, n_sides=6)

    sc.sculpt_ellipsoid(tp(0.0, head_y + 0.55, head_z + 0.1), (3.50, 4.15, 3.70), M7, part_base + 4, local_rot=R_h)
    sc.sculpt_ellipsoid(tp(0.0, head_y - 1.78, head_z + 0.95), (2.55, 2.38, 2.78), M7, part_base + 4, local_rot=R_h)
    sc.sculpt_capsule(tp(0.0, head_y + 1.15, head_z + 3.45), tp(0.0, head_y - 0.45, head_z + 4.15), 0.56, 0.44, M7, part_base + 4)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(tp(sx * 2.15, head_y - 0.35, head_z + 2.40), (1.28, 1.12, 1.28), M7, part_base + 4, local_rot=R_h)
        sc.add_crystal_prism(
            tp(sx * 3.15, head_y + 0.20, head_z - 0.25),
            tv((sx * 0.82, 0.50, -0.28)),
            3.45, 0.92, M7, part_base + 5, n_sides=4, tip_frac=0.72,
        )

    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(
            tp(sx * 1.48, head_y + 0.72, head_z + 3.05), (1.28, 0.82, 0.78),
            M8, part_base + 6, local_rot=R_h @ rot_z(-sx * 16.0),
        )
        sc.sculpt_ellipsoid(
            tp(sx * 1.50, head_y + 0.75, head_z + 3.60), (1.02, 0.52, 0.54),
            M5, part_base + 7, local_rot=R_h @ rot_z(-sx * 18.0) @ rot_y(sx * 14.0),
        )
        sc.sculpt_capsule(
            tp(sx * 0.45, head_y + 1.28, head_z + 3.75),
            tp(sx * 2.58, head_y + 1.75, head_z + 3.08),
            0.35, 0.26, M8, part_base + 6,
        )

    # Open Snarl Cavity & Crisp Twin White Aristocratic Vampire Fangs!
    sc.sculpt_ellipsoid(tp(0.0, head_y - 1.72, head_z + 3.14), (1.76, 0.80, 0.82), M8, part_base + 8, local_rot=R_h)
    sc.sculpt_ellipsoid(tp(0.0, head_y - 1.66, head_z + 3.38), (1.46, 0.48, 0.48), M3, part_base + 8, local_rot=R_h)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism(
            tp(sx * 0.98, head_y - 1.32, head_z + 3.68),
            tv((sx * 0.08, -0.98, 0.16)),
            1.50, 0.38, M7, part_base + 9, n_sides=4, tip_frac=0.80,
        )

    # Slicked-Back Aristocratic Gothic Hair with Iconic Sharp Central Widow's Peak!
    sc.sculpt_ellipsoid(tp(0.0, head_y + 2.38, head_z - 0.65), (3.88, 2.88, 3.90), M8, part_base + 10, local_rot=R_h)
    sc.add_crystal_prism(
        tp(0.0, head_y + 3.48, head_z + 2.68),
        tv((0.0, -0.82, 0.57)),
        2.40, 1.38, M8, part_base + 10, n_sides=4, tip_frac=0.80,
    )
    for sx in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                tp(sx * 2.6, head_y + 2.5, head_z + 1.4),
                tp(sx * 3.7, head_y + 1.6, head_z - 1.6),
                tp(sx * 3.0, head_y - 1.6, head_z - 3.6),
            ],
            [1.10, 1.25, 0.85], None, mat_id=M8, part_id=part_base + 10, n_rings=8, n_sides=6,
        )

    # 3. TOWERING JAGGED BLOOD-RUBY & BLACKENED-SILVER GOTHIC DIADEM CROWN!
    crown_y = head_y + 3.55
    crown_z = head_z + 0.05
    sc.add_ring_torus(
        tp(0.0, crown_y, crown_z), 3.80, 0.66,
        M8, part_base + 11, rot_mat=R_h @ rot_x(90.0), n_seg=18, n_sides=6, relief=RELIEF_FLUTED_ARMOR,
    )
    sc.add_ring_torus(
        tp(0.0, crown_y + 0.45, crown_z), 3.85, 0.34,
        M2, part_base + 11, rot_mat=R_h @ rot_x(90.0), n_seg=18, n_sides=6,
    )
    spire_specs = [
        (0.0, 3.55, 7.2, 1.14, (0.0, 0.99, 0.14), M4),
        (-2.25, 2.95, 5.8, 0.92, (-0.32, 0.93, 0.16), M4),
        (2.25, 2.95, 5.8, 0.92, (0.32, 0.93, 0.16), M4),
        (-3.65, 0.65, 4.9, 0.80, (-0.52, 0.85, -0.06), M2),
        (3.65, 0.65, 4.9, 0.80, (0.52, 0.85, -0.06), M2),
        (-2.15, -2.85, 4.4, 0.76, (-0.26, 0.90, -0.35), M4),
        (2.15, -2.85, 4.4, 0.76, (0.26, 0.90, -0.35), M4),
    ]
    for sx_p, sz_p, slen, srad, sdir, smat in spire_specs:
        sc.add_crystal_prism(
            tp(sx_p, crown_y + 0.35, crown_z + sz_p),
            tv(sdir), slen, srad, smat, part_base + 12, n_sides=4, tip_frac=0.84,
        )
    ruby_s = 1.18 if col in (8, 9) else (1.10 if col == 10 else 1.0 + 0.05 * math.sin(ang))
    sc.add_faceted_gem(
        tp(0.0, crown_y + 2.55, crown_z + 4.00),
        (1.52 * ruby_s, 2.05 * ruby_s, 1.05),
        M5, part_base + 13, rot_mat=R_h, n_sides=6,
    )
    sc.add_ring_torus(
        tp(0.0, crown_y + 2.55, crown_z + 3.68), 1.72, 0.34,
        M2, part_base + 13, rot_mat=R_h, n_seg=14, n_sides=5,
    )


def build_e12_nosferatu(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (0.75 if mode == "idle" else 0.60)
    if is_act:
        bob = {8: -0.7, 9: -0.1, 10: -0.6, 11: -1.2}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 11.0
        yaw_deg = math.sin(ang) * 4.0
    elif is_act:
        if col == 8:
            pitch_deg = -3.0   # Aristocratic Blood-Chalice invocation: wide wings + large raised chalices flanking shoulders!
            yaw_deg = 0.0
        elif col == 9:
            pitch_deg = -3.5   # Colossal Crimson Bat-Wing X-Span + Chest Blood-Moon Supernova Ring!
            yaw_deg = 0.0
        elif col == 10:
            pitch_deg = 10.5   # Twin Crossed Glowing Crimson Fang-Crescent slash cleanly below unobstructed face!
            yaw_deg = 4.5
        else:
            pitch_deg = -5.0   # High baroque cloak & bat wings folded sharply UPWARD unleashing twin skyward organ-beams!
            yaw_deg = 0.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    # Tall regal floating stature: feet/mist tip down near y=+2.0, Diadem central spire up near y=+42.0!
    core_y = 20.0 + bob * 0.55

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(core_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # ==========================================================================
    # 1. TALL SWIRLING CRIMSON MIST TAIL & SWEEPING FULL-LENGTH BAROQUE VAMPIRE CAPE
    # ==========================================================================
    sc.add_beveled_box(tp(0.0, -4.4, 0.2), (8.2, 2.8, 6.4), 0.70, M1, 10, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(tp(0.0, -4.4, 0.2), 4.3, 0.72, M2, 10, rot_mat=R_t @ rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem(tp(0.0, -4.4, 3.9), (1.28, 1.48, 0.75), M5, 11, rot_mat=R_t, n_sides=6)

    # Tall Dramatic Swirling Gothic Crimson-and-Obsidian Mist Vortex Tail descending gracefully to y ~ -17.5!
    swirl_phase = ang + (col * 0.45 if is_act else 0.0)
    tail_pts = []
    tail_rx = []
    tail_rz = []
    for ti in range(8):
        u = ti / 7.0
        ty = -5.0 - u * 12.6
        tx = math.sin(swirl_phase + u * 3.8) * (2.2 * u)
        tz = -0.8 - u * 3.6 + math.cos(swirl_phase + u * 3.8) * (1.8 * u)
        tail_pts.append(tp(tx, ty, tz))
        tail_rx.append(4.0 * (1.0 - u * 0.80))
        tail_rz.append(3.4 * (1.0 - u * 0.80))
    sc.add_spline_tube(tail_pts, tail_rx, tail_rz, mat_id=M1, part_id=12, n_rings=16, n_sides=10)

    # Twin Spiral Swirling Crimson Velvet & Glowing Violet-Rose Mist Ribbons coiling down the full vortex!
    for ri in range(2):
        r_off = ri * math.pi
        rib_pts = []
        for si in range(11):
            u = si / 10.0
            a = swirl_phase + r_off + u * math.tau * 1.45
            rr = 5.4 * (1.0 - u * 0.62) + 0.95
            ry = -5.2 - u * 12.0
            rib_pts.append(tp(math.cos(a) * rr, ry, math.sin(a) * rr - 1.0 - u * 2.4))
        sc.add_spline_tube(
            rib_pts, [1.02, 0.90, 0.76, 0.58, 0.36], None,
            mat_id=M3 if ri == 0 else M6, part_id=13 + ri, n_rings=16, n_sides=6,
        )
    # Dual Glowing Blood-Crimson & Violet-Rose Arcane Vortex Rings orbiting lower mist tail
    sc.add_ring_torus(tp(0.0, -14.2, -2.2), 5.6, 0.56, M5, 15, rot_mat=R_t @ rot_x(84.0), n_seg=20, n_sides=6)
    sc.add_ring_torus(tp(0.0, -16.2, -3.0), 3.6, 0.44, M6, 15, rot_mat=R_t @ rot_x(82.0), n_seg=16, n_sides=5)

    # Grand Full-Length Sweeping Gothic Dracula Back Cloak (gives HUGE sweeping profile in Side Y2/Y6 & Back Y4!)
    cloak_pull = 5.2 if is_move else (4.2 if col == 10 else (1.4 if col == 11 else 2.8))
    cloak_lift = 4.6 if col == 11 else 0.0
    cape_top = [
        tp(-8.6, 5.2, -2.6),
        tp(-4.6, 6.2, -5.2),
        tp(0.0, 6.4, -6.2),
        tp(4.6, 6.2, -5.2),
        tp(8.6, 5.2, -2.6),
    ]
    cape_bot = [
        tp(-10.8, -14.8 + cloak_lift, -4.8 - cloak_pull * 0.75),
        tp(-6.4, -16.4 + cloak_lift, -8.8 - cloak_pull),
        tp(0.0, -16.8 + cloak_lift, -10.2 - cloak_pull),
        tp(6.4, -16.4 + cloak_lift, -8.8 - cloak_pull),
        tp(10.8, -14.8 + cloak_lift, -4.8 - cloak_pull * 0.75),
    ]
    sc.add_billowing_cloth(
        cape_top, cape_bot, mat_id=M1, part_id=16,
        relief=RELIEF_BROCADE, belly=3.4, belly_dir=tv((0.0, -0.1, -1.0)),
        pleat_amp=0.85, pleat_freq=5, tatter_amp=0.14, seed=13,
        n_u=16, n_v=12, trim_mat=M2,
    )
    # Inner Crimson Velvet Cloak Lining (slightly forward so front/side views flash rich crimson velvet!)
    cape_top_in = [
        tp(-7.8, 4.8, -1.8),
        tp(-4.0, 5.6, -4.2),
        tp(0.0, 5.8, -5.0),
        tp(4.0, 5.6, -4.2),
        tp(7.8, 4.8, -1.8),
    ]
    cape_bot_in = [
        tp(-9.8, -14.0 + cloak_lift, -3.6 - cloak_pull * 0.7),
        tp(-5.6, -15.4 + cloak_lift, -7.2 - cloak_pull * 0.9),
        tp(0.0, -15.8 + cloak_lift, -8.6 - cloak_pull * 0.9),
        tp(5.6, -15.4 + cloak_lift, -7.2 - cloak_pull * 0.9),
        tp(9.8, -14.0 + cloak_lift, -3.6 - cloak_pull * 0.7),
    ]
    sc.add_billowing_cloth(
        cape_top_in, cape_bot_in, mat_id=M3, part_id=17,
        relief=RELIEF_BROCADE, belly=2.6, belly_dir=tv((0.0, -0.1, -1.0)),
        pleat_amp=0.65, pleat_freq=5, tatter_amp=0.12, seed=13,
        n_u=14, n_v=10,
    )

    # Twin Front Aristocratic Hip Coat-Tails Framing the Swirling Mist Vortex
    for sx in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                tp(sx * 4.4, -4.4, 2.2),
                tp(sx * 6.4, -9.6, 1.4),
                tp(sx * 7.2, -14.6, -0.6 - cloak_pull * 0.35),
            ],
            [1.45, 1.18, 0.56], [0.65, 0.52, 0.32],
            mat_id=M1, part_id=18, n_rings=10, n_sides=6,
        )
        sc.add_spline_tube(
            [
                tp(sx * 4.7, -4.6, 2.7),
                tp(sx * 6.7, -9.8, 1.8),
                tp(sx * 7.4, -14.4, -0.2 - cloak_pull * 0.35),
            ],
            [0.42, 0.38, 0.24], None, mat_id=M2, part_id=18, n_rings=10, n_sides=5,
        )

    # ==========================================================================
    # 2. OBSIDIAN RIBBED CHESTPLATE, BLOOD-HEART REACTOR & CATHEDRAL PIPE-ORGAN BACK
    # ==========================================================================
    sc.add_beveled_box(
        tp(0.0, 1.9, 0.0), (10.8, 11.6, 7.6), 1.35,
        M1, 20, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR, top_scale=1.24,
    )
    sc.add_beveled_box(tp(0.0, 2.2, 3.6), (6.4, 6.8, 1.8), 0.55, M8, 21, rot_mat=R_t)
    heart_s = 1.44 if col == 9 else (1.20 if col in (8, 10) else 1.0 + 0.07 * math.sin(ang))
    sc.add_ring_torus(tp(0.0, 2.2, 4.35), 2.95, 0.56, M2, 22, rot_mat=R_t, n_seg=16, n_sides=6)
    sc.add_faceted_gem(
        tp(0.0, 2.2, 4.95),
        (2.08 * heart_s, 2.60 * heart_s, 1.48),
        M5, 23, rot_mat=R_t, n_sides=8,
    )
    for ri, ry in enumerate((4.6, 2.1, -0.4)):
        r_mat = M2 if ri != 1 else M4
        for sx in (-1.0, 1.0):
            rib_p = [
                tp(sx * 5.6, ry + 0.4, 1.6),
                tp(sx * 4.3, ry - 0.1, 4.2),
                tp(sx * 2.1, ry - 0.4, 4.75),
            ]
            sc.add_spline_tube(rib_p, [0.74, 0.62, 0.44], None, mat_id=r_mat, part_id=24, n_rings=8, n_sides=6)

    # Grand Gothic Cathedral Pipe-Organ Rack protruding boldly behind upper back (-Z)!
    sc.add_beveled_box(tp(0.0, 2.0, -5.0), (9.0, 8.6, 2.8), 0.62, M8, 25, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(tp(0.0, 2.0, -6.5), 3.4, 0.54, M2, 25, rot_mat=R_t, n_seg=16, n_sides=6)
    pipe_specs = [
        (0.0, 12.6, 0.94, -6.8),
        (-2.2, 10.6, 0.82, -6.5),
        (2.2, 10.6, 0.82, -6.5),
        (-4.2, 8.4, 0.70, -6.1),
        (4.2, 8.4, 0.70, -6.1),
    ]
    for pi_idx, (px_o, plen, prad, pz_o) in enumerate(pipe_specs):
        p_b = tp(px_o, -1.8, pz_o)
        p_t = tp(px_o, -1.8 + plen, pz_o - 0.9)
        sc.sculpt_capsule(p_b, p_t, prad, prad * 0.90, M4 if pi_idx % 2 == 0 else M2, 26, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus(p_t, prad * 1.12, 0.28, M2, 26, rot_mat=R_t @ rot_x(90.0), n_seg=10, n_sides=5)
        if col in (9, 11):
            sc.add_crystal_prism(p_t, tv((px_o * 0.05, 0.95, -0.24)), 4.6 if col == 11 else 2.2, prad * 0.68, M5 if pi_idx % 2 == 0 else M6, 27, n_sides=4)

    # Layered Pointed Baroque Gothic Shoulder Pauldrons & Crimson Mantle Drapes
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 7.6, 6.4, 0.2), (4.8, 3.6, 6.8), 0.85,
            M1, 28, rot_mat=R_t @ rot_z(sx * 18.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.76,
        )
        sc.add_crystal_prism(
            tp(sx * 9.5, 7.4, 0.2), tv((sx * 0.84, 0.54, 0.0)),
            3.1, 1.12, M2, 28, n_sides=4, tip_frac=0.78,
        )
        sc.add_beveled_box(
            tp(sx * 8.0, 4.6, 0.4), (4.0, 2.4, 5.8), 0.60,
            M3, 29, rot_mat=R_t @ rot_z(sx * 12.0), top_scale=0.88,
        )

    # ==========================================================================
    # 3. TOWERING PEAKED HIGH-COLLAR, PALE ALABASTER FANGED VISAGE & DIADEM
    # ==========================================================================
    _add_nosferatu_head_and_diadem(sc, tp, tv, R_t, col, ang, part_base=32)

    # ==========================================================================
    # 4. TWIN SWEEPING ARTICULATED CRIMSON-VEINED VAMPIRE ORGAN-BAT WINGS!
    # ==========================================================================
    wing_flap = math.sin(ang) * (8.5 if mode == "idle" else 13.5)
    for sx in (-1.0, 1.0):
        w_pid = 52 if sx < 0 else 64
        w_root = tp(sx * 4.2, 5.6, -3.4)
        if col == 8:
            # ATK:8 — Wide majestic bat-wing spread swept slightly aft framing twin raised Blood-Chalices!
            w_rot = R_t @ rot_y(-sx * 24.0) @ rot_z(sx * 2.0) @ rot_x(-4.0)
            w_spread, w_fold, w_glow, w_zs = 1.02, 0.10, 0.55, 1.05
        elif col == 9:
            # ATK:9 — COLOSSAL CRIMSON BAT-WING X-SPAN FLARE!
            w_rot = R_t @ rot_y(-sx * 10.0) @ rot_z(-sx * 14.0) @ rot_x(-2.0)
            w_spread, w_fold, w_glow, w_zs = 1.08, 0.22, 1.0, 0.95
        elif col == 10:
            # ATK:10 — Wings swept briskly aft during twin forward fang-crescent slash!
            w_rot = R_t @ rot_y(-sx * 36.0) @ rot_z(sx * 8.0) @ rot_x(-8.0)
            w_spread, w_fold, w_glow, w_zs = 0.92, 0.04, 0.62, 1.15
        elif col == 11:
            # ATK:11 — Folds twin bat wings sharply UPWARD flanking his crown like gothic cathedral spires!
            w_rot = R_t @ rot_y(-sx * 26.0) @ rot_z(-sx * 48.0) @ rot_x(10.0)
            w_spread, w_fold, w_glow, w_zs = 0.78, 0.55, 0.92, 0.85
        elif is_move:
            # Move 4..7 — Swift sweeping predatory bat-wing glide beat with rich -Z depth!
            w_rot = R_t @ rot_y(-sx * (34.0 + wing_flap * 0.45)) @ rot_z(sx * (wing_flap * 0.45)) @ rot_x(-10.0)
            w_spread, w_fold, w_glow, w_zs = 0.94, 0.06, 0.22, 1.18
        else:
            # Idle 0..3 — Regal hovering sweep with bold 3D depth for side & 3/4 views!
            w_rot = R_t @ rot_y(-sx * (24.0 + wing_flap * 0.55)) @ rot_z(sx * (wing_flap * 0.35)) @ rot_x(-4.0)
            w_spread, w_fold, w_glow, w_zs = 0.98, 0.06, 0.14, 1.12

        _add_vampire_organ_bat_wing(
            sc, w_root, w_rot, side=sx, part_base=w_pid,
            spread=w_spread, fold_up=w_fold, flare_glow=w_glow, z_sweep=w_zs,
        )

    # ==========================================================================
    # 5. ARTICULATED ARISTOCRATIC ARMS & FLOATING TWIN CRIMSON BLOOD-SWORDS / BATONS
    # ==========================================================================
    sw = math.sin(ang) * (1.2 if is_move else 0.75)
    sw2 = math.cos(ang) * (1.0 if is_move else 0.60)

    for sx in (-1.0, 1.0):
        arm_pid = 76 if sx < 0 else 80
        swd_pid = 84 if sx < 0 else 92
        sh_p = tp(sx * 8.0, 5.2, 0.2)

        if col == 8:
            # ATK:8 — Extends aristocratic hands HIGH & WIDE raising twin large glowing Blood-Chalice Orbs!
            el_p = tp(sx * 11.2, 2.8, 3.6)
            ha_p = tp(sx * 14.0, 7.6, 7.0)
            cup_b = tp(sx * 14.4, 7.8, 7.6)
            cup_t = tp(sx * 14.8, 10.6, 8.0)
            sc.sculpt_capsule(cup_b, cup_t, 0.58, 1.85, M2, arm_pid + 2)
            sc.add_ring_torus(cup_t, 1.92, 0.38, M2, arm_pid + 2, rot_mat=R_t @ rot_x(90.0), n_seg=14, n_sides=5)
            # Large unmistakable blazing Scarlet Blood-Chalice Orb + Tilted Violet-Rose Halo flanking shoulders!
            orb_c = tp(sx * 15.0, 13.0, 8.2)
            sc.add_faceted_gem(orb_c, (2.65, 2.65, 2.65), M5, arm_pid + 3, rot_mat=R_t, n_sides=8)
            sc.add_ring_torus(orb_c, 3.85, 0.48, M6, arm_pid + 3, rot_mat=R_t @ rot_x(68.0) @ rot_y(sx * 26.0), n_seg=16, n_sides=5)
            # Glowing crimson siphon arc channeling blood-magic into chest Blood-Heart (strictly below head!)
            sc.sculpt_capsule(tp(sx * 13.2, 10.8, 7.6), tp(sx * 2.6, 3.2, 5.4), 0.54, 0.38, M5, arm_pid + 3)

            s_pos = tp(sx * 15.6, -5.8, 3.8)
            s_rot = R_t @ rot_z(-sx * 32.0) @ rot_x(18.0)
            s_glow = 0.85
        elif col == 9:
            # ATK:9 — Throws arms wide open & angles floating swords sharply OUTWARD-DOWNWARD completing giant X-span!
            el_p = tp(sx * 11.4, 3.6, 0.8)
            ha_p = tp(sx * 14.6, 5.4, 3.2)
            s_pos = tp(sx * 16.4, -7.8, 3.6)
            s_rot = R_t @ rot_z(-sx * 134.0) @ rot_x(12.0)
            s_glow = 1.0
        elif col == 10:
            # ATK:10 — Sweeps arms & twin blood-swords boldly FORWARD-ACROSS unleashing crossed crimson fang-crescents!
            el_p = tp(sx * 9.8, 1.4, 5.0)
            ha_p = tp(sx * 6.4, -0.4, 10.0)
            s_pos = tp(sx * 11.8, -2.4, 10.6)
            s_rot = R_t @ rot_x(82.0) @ rot_z(-sx * 38.0)
            s_glow = 1.0
        elif col == 11:
            # ATK:11 — Raises both arms & twin organ-batons straight SKYWARD unleashing blazing scarlet organ-beams!
            el_p = tp(sx * 10.4, 5.2, 2.4)
            ha_p = tp(sx * 11.6, 10.8, 3.8)
            s_pos = tp(sx * 12.6, 10.4, 3.0)
            s_rot = R_t @ rot_z(-sx * 8.0) @ rot_x(-6.0)
            s_glow = 1.0
        elif is_move:
            el_p = tp(sx * 10.0, 1.2 + sw * 0.5 * sx, -2.2)
            ha_p = tp(sx * 11.4, -2.4 + sw * 0.7 * sx, -5.2)
            s_pos = tp(sx * 13.8, -0.6 - sw2 * 0.7 * sx, 4.4)
            s_rot = R_t @ rot_x(78.0) @ rot_z(-sx * 10.0)
            s_glow = 0.35
        else:
            # Idle 0..3 — Noble poised aristocratic stance with floating crimson blood-swords flanking his cloak!
            el_p = tp(sx * 10.0, 1.2 + sw * 0.4 * sx, 1.2)
            ha_p = tp(sx * 10.8, -1.8 + sw * 0.5 * sx, 4.2)
            s_pos = tp(sx * 14.0, -1.6 + sw2 * 0.8 * sx, 3.4)
            s_rot = R_t @ rot_z(-sx * 18.0) @ rot_x(12.0)
            s_glow = 0.22

        sc.sculpt_capsule(sh_p, el_p, 1.50, 1.24, M1, arm_pid, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_capsule(el_p, ha_p, 1.20, 1.00, M1, arm_pid)
        sc.add_ring_torus(ha_p, 1.15, 0.36, M2, arm_pid, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=5)
        sc.sculpt_ellipsoid(ha_p, (1.22, 1.22, 1.22), M7, arm_pid + 1, local_rot=R_t)
        hand_dir = np.asarray(ha_p, dtype=np.float32) - np.asarray(el_p, dtype=np.float32)
        hd = hand_dir / max(1e-4, float(np.linalg.norm(hand_dir)))
        for fi_c in (-0.32, 0.0, 0.32):
            c_dir = hd + np.array([fi_c * sx, 0.22, 0.15], dtype=np.float32)
            c_dir = c_dir / max(1e-4, float(np.linalg.norm(c_dir)))
            sc.add_crystal_prism(ha_p, (float(c_dir[0]), float(c_dir[1]), float(c_dir[2])), 2.0, 0.32, M4, arm_pid + 1, n_sides=4)

        s_tip, _ = _add_floating_blood_sword(sc, s_pos, s_rot, length=11.4, part_base=swd_pid, glow_boost=s_glow)

        # ATK:11 — Twin Blazing Skyward Scarlet Organ-Beams with Dual Harmonic Rings!
        if col == 11:
            beam_dir = tv((sx * 0.14, 0.98, 0.08))
            sc.add_crystal_prism(s_tip, beam_dir, 6.2, 1.56, M5, 100 + (0 if sx < 0 else 1), n_sides=6, tip_frac=0.52)
            for rb_d, rb_r, rb_m in ((1.6, 2.35, M6), (3.8, 1.85, M5)):
                sc.add_ring_torus(
                    (s_tip[0] + beam_dir[0] * rb_d, s_tip[1] + beam_dir[1] * rb_d, s_tip[2] + beam_dir[2] * rb_d),
                    rb_r, 0.42, rb_m, 100 + (0 if sx < 0 else 1), rot_mat=R_t @ rot_x(90.0), n_seg=14, n_sides=5,
                )

    # ==========================================================================
    # 6. SIGNATURE ATK:9 CHEST BLOOD-MOON SUPERNOVA & ATK:10 TWIN CROSSED FANG-CRESCENTS!
    # ==========================================================================
    if col == 9:
        sc.add_ring_torus(tp(0.0, 2.2, 6.8), 6.0, 0.88, M5, 102, rot_mat=R_t, n_seg=22, n_sides=6)
        sc.add_ring_torus(tp(0.0, 2.2, 7.5), 9.2, 0.66, M6, 103, rot_mat=R_t @ rot_z(22.5), n_seg=8, n_sides=6)
        for ri in range(8):
            ra = ri * (math.tau / 8.0) + math.pi / 8.0
            ca, sa = math.cos(ra), math.sin(ra)
            sc.add_crystal_prism(
                tp(ca * 5.8, 2.2 + sa * 5.8, 7.0),
                tv((ca * 0.86, sa * 0.86, 0.44)),
                4.4, 0.70, M5 if ri % 2 == 0 else M6, 104, n_sides=4,
            )
    elif col == 10:
        # Twin Dramatic Diagonal X-Crossed Glowing Crimson & Violet-Rose Fang-Crescent Slashes below face!
        for ci, (sx_c, roll_z, y_off, z_off, mat_main, mat_trail) in enumerate([
            (-1.0, 32.0, -2.2, 7.4, M5, M6),
            (1.0, -32.0, -2.8, 6.4, M5, M6),
        ]):
            # Swept curved razor crescent spline with thick glowing fang belly tapering sharply to both horns!
            R_c = R_t @ rot_z(roll_z)
            def cp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_c @ np.array([x, y, z], dtype=np.float32)
                return tp(float(v[0]), y_off + float(v[1]), z_off + float(v[2]))

            cres_pts = [
                cp(-14.6, 4.4, -2.6),
                cp(-7.8, 0.6, 3.8),
                cp(0.0, -1.2, 6.2),
                cp(7.8, 0.6, 3.8),
                cp(14.6, 4.4, -2.6),
            ]
            sc.add_spline_tube(
                cres_pts, [0.38, 1.48, 2.05, 1.48, 0.38], [0.34, 0.92, 1.25, 0.92, 0.34],
                mat_id=mat_main, part_id=105 + ci, n_rings=16, n_sides=6,
            )
            trail_pts = [
                cp(-12.2, 2.8, -3.4),
                cp(-6.0, -0.8, 1.8),
                cp(0.0, -2.2, 3.8),
                cp(6.0, -0.8, 1.8),
                cp(12.2, 2.8, -3.4),
            ]
            sc.add_spline_tube(
                trail_pts, [0.28, 0.92, 1.22, 0.92, 0.28], None,
                mat_id=mat_trail, part_id=107 + ci, n_rings=14, n_sides=5,
            )


# ==============================================================================
# BESPOKE PROJECTILE: vfx_boss_e12_blood_fang_blade (6x8 of 48x48, 0 clips!)
# Crisp broadside diagonal Serrated Crimson-and-Silver Vampire Bat-Wing Fang
# Blade with glowing scarlet blood-moon core & animated trailing fang-sparks!
# ==============================================================================
def build_proj_e12_blood_fang_blade(sc: ItemSculptBuilder, col: int) -> None:
    """True broadside diagonal serrated crimson-and-silver Vampire Bat-Wing Fang Blade with blood-moon core."""
    pulse = math.sin((col / 6.0) * math.tau)
    wing_wave = math.cos((col / 6.0) * math.tau)
    spin = col * 60.0
    R_pose = rot_z(36.0) @ rot_y(16.0) @ rot_x(-12.0)

    def pp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = R_pose @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def pv(v: tuple[float, float, float]) -> tuple[float, float, float]:
        d = R_pose @ np.asarray(v, dtype=np.float32)
        return (float(d[0]), float(d[1]), float(d[2]))

    sc.sculpt_capsule(pp(-12.8, 0.0, 0.0), pp(-2.4, 0.0, 0.0), 1.45, 1.75, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(pp(-8.4, 0.0, 0.0), 2.35, 0.68, M2, 1, rot_mat=R_pose @ rot_y(90.0), n_seg=12, n_sides=6)
    sc.add_faceted_gem(pp(-13.4, 0.0, 0.0), (2.40, 2.40, 1.85), M6, 2, rot_mat=R_pose, n_sides=6)

    sc.add_ring_torus(pp(-1.0, 0.0, 0.0), 3.85, 0.92, M2, 3, rot_mat=R_pose, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid(
        pp(-1.0, 0.0, 0.0), (3.05 + pulse * 0.28, 3.05 + pulse * 0.28, 2.25),
        M5, 4, local_rot=R_pose,
    )

    for sy in (-1.0, 1.0):
        flap = wing_wave * 0.85 * sy
        g_pts = [
            pp(-1.0, sy * 2.8, 0.0),
            pp(-2.2, sy * 7.8 + flap * 0.4, 0.0),
            pp(-6.6, sy * 10.6 + flap * 0.8, 0.0),
        ]
        sc.add_spline_tube(g_pts, [1.55, 1.25, 0.52], None, mat_id=M2, part_id=5, n_rings=8, n_sides=6)
        sc.sculpt_ellipsoid(
            pp(-4.4, sy * 6.8 + flap * 0.5, 0.0),
            (3.4, 2.4, 1.05), M3, 6, local_rot=R_pose @ rot_z(-sy * 28.0),
        )
        sc.add_crystal_prism(pp(-1.2, sy * 7.6, 0.0), pv((0.86, sy * 0.50, 0.0)), 4.2, 0.95, M4, 5, n_sides=4)

    sc.add_crystal_prism(pp(2.2, 0.0, 0.0), pv((1.0, 0.0, 0.0)), 15.8, 2.95, M4, 7, n_sides=4, tip_frac=0.72)
    sc.add_crystal_prism(pp(2.4, 0.0, 0.0), pv((1.0, 0.0, 0.0)), 13.4, 1.65, M5, 8, n_sides=4, tip_frac=0.68)
    for sy in (-1.0, 1.0):
        for sx_tooth, t_len in ((4.2, 3.6), (7.6, 3.1), (10.8, 2.5)):
            sc.add_crystal_prism(
                pp(sx_tooth, sy * 1.45, 0.0),
                pv((-0.26, sy * 0.96, 0.0)),
                t_len, 0.86, M4, 9, n_sides=4, tip_frac=0.78,
            )

    for sy in (-1.0, 1.0):
        w_off = wing_wave * 1.10 * sy
        trail_pts = [
            pp(-5.0, sy * 7.2, 0.0),
            pp(-9.2, sy * 8.6 + w_off * 0.5, 0.0),
            pp(-14.2, sy * 6.2 + w_off, 0.0),
        ]
        sc.add_spline_tube(trail_pts, [1.32, 1.02, 0.42], None, mat_id=M5 if sy > 0 else M6, part_id=10, n_rings=8, n_sides=6)
    for k in range(3):
        ka = math.radians(spin + k * 120.0)
        sc.add_faceted_gem(
            pp(-4.0 - k * 3.0, math.cos(ka) * 4.5, math.sin(ka) * 4.2),
            (1.18, 1.18, 1.18), M6 if k % 2 == 0 else M5, 11, rot_mat=R_pose, n_sides=6,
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


def run_batch_08() -> None:
    t0 = time.perf_counter()
    print("[Batch 08] Baking E12 Crimson Count Nosferatu (12x24 of 112x112)...")
    e12_base_scale = 1.90
    e12_spec = {M2, M4, M8}
    e12_alb, e12_nrm, e12_emi = bake_single_boss_trio(
        "boss_e12_crimson_count_nosferatu",
        build_e12_nosferatu,
        E12_PALETTES,
        E12_EMISSIVES,
        spec_mats=e12_spec,
        frame_px=112,
        base_scale=e12_base_scale,
    )
    c12, h12, m12, fc12 = _measure_sheet_metrics(e12_alb, 12, 24, 112)
    eff12, pop12 = _verify_zero_scale_pop(
        "boss_e12_crimson_count_nosferatu",
        build_e12_nosferatu,
        E12_PALETTES,
        E12_EMISSIVES,
        e12_spec,
        112,
        e12_base_scale,
    )
    print(
        f"  -> E12 baked in {time.perf_counter() - t0:.2f}s "
        f"(clips={c12}, scale_pop_cells={pop12}, eff_scale={eff12:.3f}, "
        f"band0 H-fill={h12:.1f}%, max-span fill={m12:.1f}%, front W/H={fc12})"
    )
    assert c12 == 0, f"E12 clipped {c12} cells!"
    assert pop12 == 0, f"E12 had {pop12} scale-pop cells!"

    print("[Batch 08] Baking bespoke projectile (6x8 of 48x48) & bespoke sigil (128x128)...")
    p_e12 = bake_boss_projectile_trio(
        "vfx_boss_e12_blood_fang_blade",
        build_proj_e12_blood_fang_blade,
        E12_PALETTES,
        E12_EMISSIVES,
        spec_mats={M2, M4, M8},
    )
    cp12, _, _, _ = _measure_sheet_metrics(Image.open(p_e12).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectile verified: E12 clips={cp12}")
    assert cp12 == 0, f"Projectile border clip! E12={cp12}"

    sig_e12 = bake_boss_sigil_png(
        "sigil_e12.png",
        primary_rgb=(242, 38, 76),
        secondary_rgb=(255, 134, 196),
        n_points=8,
        gear_notches=12,
        sigil_style="crimson_bat_sigil",
    )
    csig, _, _, _ = _measure_sheet_metrics(Image.open(sig_e12).convert("RGBA"), 1, 1, 128)
    print(f"  -> Sigil verified: sigil_e12.png clips={csig}")
    assert csig == 0, f"Sigil clipped! csig={csig}"

    board_p = render_boss_batch_turnaround_board(
        8,
        [
            (
                "boss_e12_crimson_count_nosferatu",
                "E12 Bá Tước Huyết Nguyệt Nosferatu",
                112,
                e12_alb,
                e12_nrm,
                e12_emi,
                p_e12,
                sig_e12,
            ),
        ],
    )
    print(f"[Batch 08] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_08()
