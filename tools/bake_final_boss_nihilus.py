#!/usr/bin/env python3
"""
Monumental True 2D3D / HD-2D Multi-Part Final Boss Baker:
  Đấng Hư Vô Nihilus (`boss_x0_nihilus_abyssal_apocalypse`)

TRUE 24-VIEW (`vframes = 24` = `CHARACTER_PITCH_BANDS` [+8.5°, +28.0°, -16.0°] x `TURNAROUND_DIRS` 8-Dir)
Gothic-Cosmic Seraphim-Demon, Hooded Grim-Reaper Skull & X-Ray Skeletal Void Hands Pipeline:
  1. Main Seraphim-Demon Winged Body (16x24 of 256x208 = 4096x4992):
       assets/creatures/boss_x0_nihilus_abyssal_apocalypse_{albedo,normal,emissive}.png
  2. Hooded Grim-Reaper / Lich Skull Head (16x24 of 144x144 = 2304x3456):
       assets/creatures/boss_x0_nihilus_head_{albedo,normal,emissive}.png
  3. 4 Role-Modded Anatomical X-Ray Skeletal Void Hands (16x24 of 144x144 = 2304x3456 EACH):
       assets/creatures/boss_x0_nihilus_hand_ll_{albedo,normal,emissive}.png  (Left Lower — Violet Shackle)
       assets/creatures/boss_x0_nihilus_hand_lr_{albedo,normal,emissive}.png  (Right Lower — Crimson Scythe)
       assets/creatures/boss_x0_nihilus_hand_ul_{albedo,normal,emissive}.png  (Left Upper — Emerald Nightmare)
       assets/creatures/boss_x0_nihilus_hand_ur_{albedo,normal,emissive}.png  (Right Upper — Gold-Cyan Chrono)
  4. Main Chest Core (16x24 of 136x136 = 2176x3264):
       assets/creatures/boss_x0_nihilus_core_{albedo,normal,emissive}.png
  5. 4 Separate 24-View Invincible Possessed Hand Wraiths (8x24 of 80x80 = 640x1920 EACH):
       assets/creatures/nihilus_hand_wraith_{0,1,2,3}_{albedo,normal,emissive}.png
  6. Preserved Legacy & Bespoke Pixel-2D3D VFX Trios + Stereo BGM + Updated Anatomy Turnaround Board
"""
from __future__ import annotations

import concurrent.futures
import math
import os
import sys
import time
from pathlib import Path
from typing import Callable

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
TOOLS_DIR = Path(__file__).resolve().parent
for p in (str(SKILL_SCRIPTS), str(TOOLS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

import compose_terraria_style_bgm as bgm
import lib_boss_sculptor as sc
from lib_pixel_pbr import (
    CHARACTER_PITCH_BANDS,
    TURNAROUND_DIRS,
    make_6tone_ramp,
    rot_x,
    rot_y,
    rot_z,
)

CREATURES_DIR = ROOT / "assets" / "creatures"
VFX_DIR = ROOT / "assets" / "vfx" / "boss_skills"
AUDIO_DIR = ROOT / "assets" / "audio"
EXPORTS_DIR = ROOT / "exports"

# Preserved Material Slot IDs (1..12) + Seraph, X-Ray Skeletal Void Hand & Reaper Skull IDs (13..19)
M_OBSIDIAN = 1
M_GOLD = 2
M_BONE = 3
M_VESTMENT = 4
M_CRIMSON = 5
M_EMI_CRIMSON = 6
M_EMI_VIOLET = 7
M_EMI_CYAN = 8
M_EMI_WHITEHOT = 9
M_CHRONO_ICE = 10
M_EMI_EMERALD = 11
M_IRON = 12
M_VOID_FLESH = 13
M_SKEL_BONE = 14
M_DARK_FEATHER = 15
M_SERAPH_FEATHER = 16
M_REAPER_HOOD = 17
M_DEATH_SKULL = 18
M_HOLLOW_VOID = 19

OUTLINE_INK: tuple[int, int, int] = (11, 7, 20)

# Canonical 24-View Table: Rows 0..7 = +8.5°, Rows 8..15 = +28.0°, Rows 16..23 = -16.0°
VIEWS_24: list[tuple[int, float, float]] = [
    (band_i * 8 + dir_i, float(yaw_deg), float(pitch_deg))
    for band_i, (_, _, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS)
    for dir_i, (_, _, yaw_deg) in enumerate(TURNAROUND_DIRS)
]

# Cols 0..7 subtle yaw sweep (-28..+28 deg) for preserved legacy nodes
YAW_SWEEP_8: list[float] = [-28.0 + (i / 7.0) * 56.0 for i in range(8)]


def build_nihilus_materials() -> tuple[
    dict[int, list[tuple[int, int, int]]],
    dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    set[int],
]:
    """Return 6-tone hue-shifted palettes, HDR emissive pairs, and specular material IDs."""
    ramps = {
        M_OBSIDIAN: make_6tone_ramp("#0b0714", "#170f28", "#271b40", "#3a2858", "#5a4282", "#876cb8"),
        M_GOLD: make_6tone_ramp("#4a3214", "#785320", "#ae7c32", "#dda848", "#ffd87a", "#fff5c8"),
        M_BONE: make_6tone_ramp("#584c68", "#7a6d8c", "#a093b5", "#c8bedb", "#ece4f8", "#ffffff"),
        M_VESTMENT: make_6tone_ramp("#120921", "#22133d", "#36205c", "#503182", "#724ea8", "#9d7ad4"),
        M_CRIMSON: make_6tone_ramp("#6b0722", "#ab0e38", "#e8194e", "#ff477a", "#ff8fb0", "#ffd4e2"),
        M_EMI_CRIMSON: make_6tone_ramp("#8c0a2c", "#cc1244", "#ff2262", "#ff6896", "#ffb8d0", "#fff2f6"),
        M_EMI_VIOLET: make_6tone_ramp("#5c1099", "#941ee0", "#d642ff", "#ea8cff", "#f6ccff", "#ffffff"),
        M_EMI_CYAN: make_6tone_ramp("#0e5470", "#1894b3", "#2ad4eb", "#4cf0ff", "#b8fbff", "#ffffff"),
        M_EMI_WHITEHOT: make_6tone_ramp("#ffb0cb", "#ffdeea", "#fff5fa", "#ffffff", "#ffffff", "#ffffff"),
        M_CHRONO_ICE: make_6tone_ramp("#124666", "#1d739c", "#32aad4", "#6ae0ff", "#b8f6ff", "#f2feff"),
        M_EMI_EMERALD: make_6tone_ramp("#0b4d34", "#148758", "#24c982", "#5affb4", "#b8ffe0", "#f2fff9"),
        M_IRON: make_6tone_ramp("#141521", "#24273b", "#3a3f5c", "#5a6287", "#848eb8", "#b8c2e6"),
        M_VOID_FLESH: make_6tone_ramp("#0a0f26", "#111a3d", "#1a285c", "#243778", "#344d9c", "#4d6bc2"),
        M_SKEL_BONE: make_6tone_ramp("#353f57", "#505d7a", "#7282a3", "#98a9c9", "#c4d2eb", "#e8f0ff"),
        M_DARK_FEATHER: make_6tone_ramp("#1a1428", "#2d2442", "#463963", "#67588a", "#8e7eb3", "#bfb1e0"),
        M_SERAPH_FEATHER: make_6tone_ramp("#584c68", "#746788", "#9689ad", "#b8acd0", "#d7cee8", "#ece4f8"),
        M_REAPER_HOOD: make_6tone_ramp("#0c101d", "#182136", "#283652", "#3e5173", "#566e96", "#7892bd"),
        M_DEATH_SKULL: make_6tone_ramp("#3d3730", "#695f54", "#9c8f7e", "#cfc2b0", "#f0e6d6", "#fffaf0"),
        M_HOLLOW_VOID: make_6tone_ramp("#040408", "#06050a", "#08070f", "#0b0a14", "#0f0d1b", "#141224"),
    }
    emi_mats = {
        M_EMI_CRIMSON: ((255, 118, 158), (242, 22, 82)),
        M_EMI_VIOLET: ((234, 158, 255), (196, 46, 255)),
        M_EMI_CYAN: ((168, 248, 255), (42, 222, 248)),
        M_EMI_WHITEHOT: ((255, 248, 232), (255, 96, 168)),
        M_EMI_EMERALD: ((196, 255, 228), (38, 228, 146)),
    }
    spec_mats = {M_OBSIDIAN, M_GOLD, M_BONE, M_CRIMSON, M_CHRONO_ICE, M_IRON, M_SKEL_BONE, M_DEATH_SKULL}
    return ramps, emi_mats, spec_mats


def _verify_margins_strict(name: str, alb: Image.Image, fw: int, fh: int, min_margin: int = 4) -> tuple[int, str]:
    """Verify every cell in `alb` keeps >= `min_margin` transparent pixels on all 4 edges and report bbox fill."""
    arr = np.asarray(alb, dtype=np.uint8)
    cols = alb.width // fw
    rows = alb.height // fh
    violations: list[tuple[int, int, str]] = []
    min_lr_m = 999
    min_tb_m = 999
    fill_w_list: list[float] = []
    fill_h_list: list[float] = []

    for r in range(rows):
        y0 = r * fh
        for c in range(cols):
            x0 = c * fw
            a = arr[y0 : y0 + fh, x0 : x0 + fw, 3]
            ys, xs = np.where(a > 0)
            if len(xs) < 40:
                violations.append((c, r, f"EMPTY({len(xs)})"))
                continue
            ml = int(xs.min())
            mr = int(fw - 1 - xs.max())
            mt = int(ys.min())
            mb = int(fh - 1 - ys.max())
            min_lr_m = min(min_lr_m, ml, mr)
            min_tb_m = min(min_tb_m, mt, mb)
            fill_w_list.append(float(xs.max() - xs.min() + 1) / float(fw))
            fill_h_list.append(float(ys.max() - ys.min() + 1) / float(fh))
            sides = ""
            if ml < min_margin:
                sides += f"L({ml})"
            if mr < min_margin:
                sides += f"R({mr})"
            if mt < min_margin:
                sides += f"T({mt})"
            if mb < min_margin:
                sides += f"B({mb})"
            if sides:
                violations.append((c, r, sides))

    avg_fw = (sum(fill_w_list) / len(fill_w_list) * 100.0) if fill_w_list else 0.0
    avg_fh = (sum(fill_h_list) / len(fill_h_list) * 100.0) if fill_h_list else 0.0
    max_fw = (max(fill_w_list) * 100.0) if fill_w_list else 0.0
    max_fh = (max(fill_h_list) * 100.0) if fill_h_list else 0.0
    if violations:
        samp = ", ".join(f"(c={c},r={r}:{s})" for c, r, s in violations[:6])
        return len(violations), (
            f"[Nihilus] FAIL {name} ({cols}x{rows} of {fw}x{fh}): "
            f"{len(violations)}/{cols * rows} margin<{min_margin}px -> {samp}"
        )
    return 0, (
        f"[Nihilus] {name} ({cols}x{rows} of {fw}x{fh}): OK "
        f"(0 violations, min_margin={min(min_lr_m, min_tb_m)}px >= {min_margin}px, "
        f"fill avg={avg_fw:.1f}%x{avg_fh:.1f}% max={max_fw:.1f}%x{max_fh:.1f}%)"
    )


def _verify_deathray_beam(alb: Image.Image) -> tuple[int, str]:
    """Verify seamless Y-wrap and strict horizontal transparency margin on x in [0..13] & [114..127]."""
    arr = np.asarray(alb, dtype=np.uint8)
    h, w, _ = arr.shape
    left_nz = int(np.count_nonzero(arr[:, :14, 3]))
    right_nz = int(np.count_nonzero(arr[:, 114:, 3]))
    row_top = arr[0, :, :].astype(np.int32)
    row_bot = arr[h - 1, :, :].astype(np.int32)
    wrap_diff = float(np.mean(np.abs(row_top - row_bot)))
    viol = (1 if left_nz > 0 else 0) + (1 if right_nz > 0 else 0)
    if viol > 0 or w != 128 or h != 256:
        return max(1, viol), f"[Nihilus] FAIL deathray ({w}x{h}): left_nz={left_nz} right_nz={right_nz}"
    return 0, (
        f"[Nihilus] vfx_boss_x0_nihilus_deathray ({w}x{h}): OK "
        f"(x[0..13] & x[114..127] alpha=0, Y-wrap mean diff={wrap_diff:.2f})"
    )


def _add_ring_tube(
    buf: sc.SculptBuffer,
    center: tuple[float, float, float],
    radius: float,
    tube_rx: float,
    tube_rz: float,
    mat_id: int,
    part_id: int,
    rot_mat: np.ndarray | None = None,
    segs: int = 24,
    arc_start: float = 0.0,
    arc_span: float = math.tau,
    relief: int = sc.RELIEF_FLUTED_ARMOR,
) -> None:
    """Smooth lofted spline ring/arc (zero flat faceted tubes!)."""
    R = np.eye(3, dtype=np.float32) if rot_mat is None else rot_mat
    c = np.asarray(center, dtype=np.float32)
    pts: list[tuple[float, float, float]] = []
    closed = abs(arc_span - math.tau) < 1e-3
    steps = segs + 1
    for i in range(steps):
        a = arc_start + (i / float(segs)) * arc_span
        p = c + R @ np.array([math.cos(a) * radius, math.sin(a) * radius, 0.0], dtype=np.float32)
        pts.append((float(p[0]), float(p[1]), float(p[2])))
    buf.add_spline_tube(
        pts, tube_rx, tube_rz, mat_id=mat_id, part_id=part_id,
        relief=relief, n_rings=max(8, segs + 1), n_sides=10,
        cap_start=not closed, cap_end=not closed,
    )


def _add_curving_scythe_blade(
    buf: sc.SculptBuffer,
    p_root: tuple[float, float, float],
    p_mid: tuple[float, float, float],
    p_tip: tuple[float, float, float],
    width_base: float,
    width_peak: float,
    thickness: float,
    mat_blade: int,
    mat_fuller: int,
    mat_mount: int,
    part_id: int,
    normal_hint: tuple[float, float, float] = (0.0, 0.0, 1.0),
) -> None:
    """Sculpt a curved razor-edged spatial-rift scythe blade along a Catmull-Rom curve (no rear pommel)."""
    P, T, _, _, arc = sc.eval_catmull_rom([p_root, p_mid, p_tip], 11)
    nh = np.asarray(normal_hint, dtype=np.float32)
    nh /= max(1e-6, float(np.linalg.norm(nh)))

    # Sculpted mount collar at root
    buf.sculpt_ellipsoid(p_root, (width_base * 0.65, width_base * 0.60, thickness * 1.65), mat_mount, part_id)

    n_s = len(P)
    verts = np.zeros((n_s * 4, 3), dtype=np.float32)
    v_uvw = np.zeros_like(verts)
    for i in range(n_s):
        t = i / float(n_s - 1)
        # Broad sweeping scythe swell around t=0.35..0.55 tapering to needle tip
        env = math.sin(min(1.0, (1.0 - t) ** 0.72) * math.pi * 0.5)
        w_t = max(0.18, (width_base * (1.0 - t) + width_peak * math.sin(t * math.pi * 0.88)) * (1.0 - max(0.0, (t - 0.62) / 0.38) ** 1.3))
        th_t = max(0.14, thickness * (1.0 - 0.75 * t) * (0.7 + 0.3 * env))
        w_dir = np.cross(T[i], nh)
        wl = float(np.linalg.norm(w_dir))
        w_dir = np.array([1.0, 0.0, 0.0], dtype=np.float32) if wl < 1e-4 else (w_dir / wl)
        th_dir = np.cross(w_dir, T[i])
        tl = float(np.linalg.norm(th_dir))
        th_dir = nh if tl < 1e-4 else (th_dir / tl)

        c_i = P[i]
        verts[i * 4 + 0] = c_i - w_dir * (w_t * 0.75)
        verts[i * 4 + 1] = c_i + th_dir * th_t
        verts[i * 4 + 2] = c_i + w_dir * (w_t * 1.15)
        verts[i * 4 + 3] = c_i - th_dir * th_t
        for k in range(4):
            v_uvw[i * 4 + k] = (arc[i], k * 3.0, t * 10.0)

    tris: list[tuple[int, int, int]] = []
    for i in range(n_s - 1):
        r0, r1 = i * 4, (i + 1) * 4
        for k in range(4):
            kn = (k + 1) % 4
            tris.append((r0 + k, r0 + kn, r1 + kn))
            tris.append((r0 + k, r1 + kn, r1 + k))
    t_arr = np.asarray(tris, dtype=np.int32)
    vn = sc._compute_smooth_vertex_normals(verts, t_arr)
    buf.add_smooth_mesh(verts, t_arr, vn, mat_blade, part_id, relief=sc.RELIEF_FLUTED_ARMOR, v_uvw=v_uvw, double_sided=True)

    # Glowing spatial-rift energy fuller running down the dorsal ridge
    fuller_pts = [tuple(P[k] + nh * (thickness * 0.25)) for k in range(1, n_s - 1)]
    if len(fuller_pts) >= 2:
        buf.add_spline_tube(
            fuller_pts,
            [thickness * 0.72, thickness * 0.58, thickness * 0.20],
            [thickness * 1.15, thickness * 0.95, thickness * 0.30],
            mat_id=mat_fuller, part_id=part_id, n_rings=8, n_sides=6,
        )


def _add_tattered_feather(
    buf: sc.SculptBuffer,
    p0: np.ndarray,
    p_mid: np.ndarray,
    p_tip: np.ndarray,
    width: float,
    mat_id: int,
    part_id: int,
    normal_hint: np.ndarray,
    tatter_seed: int = 0,
) -> None:
    """Sculpted curved dark-matter seraph feather vane with asymmetrical tattered edge taper."""
    P, T, _, _, arc = sc.eval_catmull_rom([tuple(p0), tuple(p_mid), tuple(p_tip)], 8)
    nh = normal_hint / max(1e-6, float(np.linalg.norm(normal_hint)))
    verts = np.zeros((8 * 3, 3), dtype=np.float32)
    v_uvw = np.zeros_like(verts)
    for i in range(8):
        t = i / 7.0
        notch = 1.0 - (0.28 if (i == 5 and (tatter_seed % 2 == 0)) else 0.0)
        w_prof = width * (math.sin(t * math.pi) ** 0.62) * (1.15 - 0.35 * t) * notch
        side_v = np.cross(T[i], nh)
        slen = float(np.linalg.norm(side_v))
        side_v = np.array([0.0, 1.0, 0.0], dtype=np.float32) if slen < 1e-4 else (side_v / slen)
        arch = nh * (w_prof * 0.22)
        verts[i * 3 + 0] = P[i] - side_v * (w_prof * 0.56)
        verts[i * 3 + 1] = P[i] + arch
        verts[i * 3 + 2] = P[i] + side_v * (w_prof * 0.96)
        v_uvw[i * 3 + 0] = (arc[i], -w_prof, t * 10.0)
        v_uvw[i * 3 + 1] = (arc[i], 0.0, t * 10.0)
        v_uvw[i * 3 + 2] = (arc[i], w_prof, t * 10.0)
    tris = []
    for i in range(7):
        r0, r1 = i * 3, (i + 1) * 3
        tris.extend([
            (r0, r0 + 1, r1 + 1), (r0, r1 + 1, r1),
            (r0 + 1, r0 + 2, r1 + 2), (r0 + 1, r1 + 2, r1 + 1),
        ])
    t_arr = np.asarray(tris, dtype=np.int32)
    vn = sc._compute_smooth_vertex_normals(verts, t_arr)
    buf.add_smooth_mesh(verts, t_arr, vn, mat_id, part_id, relief=sc.RELIEF_FEATHER_BARBS, v_uvw=v_uvw, double_sided=True)


def _add_nihilus_seraph_wing(
    buf: sc.SculptBuffer,
    root: tuple[float, float, float],
    elbow: tuple[float, float, float],
    tip: tuple[float, float, float],
    side: float,
    mat_arm: int,
    mat_covert: int,
    mat_primary: int,
    mat_vein_emi: int,
    part_base: int,
    n_feathers: int = 8,
    feather_len: float = 28.0,
    feather_w: float = 5.0,
    arm_radii: tuple[float, float, float] = (3.8, 2.9, 1.1),
    spur_scale: float = 1.65,
    down_vec: tuple[float, float, float] = (0.0, -1.0, -0.20),
    vein_flare: bool = False,
) -> None:
    """Gothic tattered dark-matter seraph wing with bone-gold leading spar, wrist talon, and layered pinions."""
    r_p = np.asarray(root, dtype=np.float32)
    e_p = np.asarray(elbow, dtype=np.float32)
    t_p = np.asarray(tip, dtype=np.float32)
    buf.add_spline_tube(
        [tuple(r_p), tuple(e_p), tuple(t_p)],
        [arm_radii[0], arm_radii[1], arm_radii[2]],
        [arm_radii[0] * 0.78, arm_radii[1] * 0.78, arm_radii[2] * 0.78],
        mat_id=mat_arm, part_id=part_base, relief=sc.RELIEF_BONE_VEIN, n_rings=10, n_sides=10,
    )
    # Sharp gothic wrist talon spur
    spur_m = e_p + np.array([side * 1.5 * spur_scale, 3.6 * spur_scale, 1.2 * spur_scale], dtype=np.float32)
    spur_t = e_p + np.array([side * 3.8 * spur_scale, 6.2 * spur_scale, 2.2 * spur_scale], dtype=np.float32)
    buf.add_spline_tube(
        [tuple(e_p), tuple(spur_m), tuple(spur_t)],
        [1.25 * spur_scale, 0.78 * spur_scale, 0.22],
        None, mat_id=M_BONE, part_id=part_base + 1, n_rings=7, n_sides=8,
    )

    P_arm, T_arm, _, _, _ = sc.eval_catmull_rom([tuple(r_p), tuple(e_p), tuple(t_p)], n_feathers)
    d_dir = np.asarray(down_vec, dtype=np.float32)
    d_dir /= max(1e-6, float(np.linalg.norm(d_dir)))
    n_hint = np.array([0.0, 0.14, 0.99], dtype=np.float32)

    for fi in range(n_feathers):
        u = fi / max(1, n_feathers - 1)
        fan_dir = d_dir * (1.0 - 0.58 * u) + T_arm[fi] * (0.28 + 0.72 * u) + np.array([side * 0.24 * u, -0.12 * (1.0 - u), -0.16], dtype=np.float32)
        fan_dir /= max(1e-6, float(np.linalg.norm(fan_dir)))
        flen = feather_len * (0.60 + 0.52 * math.sin(min(1.0, u * 1.15) * math.pi * 0.78))
        p0 = P_arm[fi]
        p_mid = p0 + fan_dir * (flen * 0.54) + np.array([0.0, 0.0, 1.1], dtype=np.float32)
        p_end = p0 + fan_dir * flen + np.array([side * 1.0, -1.2, -1.2], dtype=np.float32)
        f_mat = mat_vein_emi if (vein_flare and fi in (n_feathers - 1, n_feathers // 2)) else (mat_primary if fi >= 2 else mat_covert)
        _add_tattered_feather(
            buf, p0, p_mid, p_end,
            feather_w * (0.86 + 0.24 * (1.0 - abs(u - 0.55))),
            f_mat, part_base + 2 + (fi % 4), n_hint, tatter_seed=fi,
        )
        if fi < n_feathers - 1:
            c_end = p0 + fan_dir * (flen * 0.48) + np.array([0.0, 0.35, 1.3], dtype=np.float32)
            c_mid = 0.5 * (p0 + c_end) + np.array([0.0, 0.25, 0.75], dtype=np.float32)
            _add_tattered_feather(
                buf, p0 + np.array([0.0, 0.0, 0.75], dtype=np.float32), c_mid, c_end,
                feather_w * 0.92, mat_covert, part_base + 6 + (fi % 2), n_hint, tatter_seed=fi + 1,
            )


def _paint_pixel_crack_sparks(
    albedo: np.ndarray,
    emissive: np.ndarray,
    buf: sc.SculptBuffer,
    center3: tuple[float, float, float],
    primary_rgb: tuple[int, int, int],
    core_rgb: tuple[int, int, int],
    rays: int = 6,
    radius_px: int = 18,
    phase: float = 0.0,
    thickness: int = 1,
) -> None:
    """Paint crisp jagged angular pixel lightning bolts & fork sparks around a severed socket or hypernova core."""
    cx, cy, _ = sc.project_to_px(buf, center3)
    h, w = buf.h, buf.w

    def _plot_line(x0: float, y0: float, x1: float, y1: float, col: tuple[int, int, int], th: int) -> None:
        steps = max(2, int(math.ceil(max(abs(x1 - x0), abs(y1 - y0)))))
        for k in range(steps + 1):
            t = k / float(steps)
            px = int(round(x0 + (x1 - x0) * t))
            py = int(round(y0 + (y1 - y0) * t))
            for oy in range(th):
                for ox in range(th):
                    xx, yy = px + ox, py + oy
                    if 5 <= xx < w - 5 and 5 <= yy < h - 5:
                        albedo[yy, xx] = (*col, 255)
                        emissive[yy, xx] = (*col, 255)

    for i in range(rays):
        a = phase + i * math.tau / rays
        ca, sa = math.cos(a), math.sin(a)
        pa, pb = -sa, ca
        # 3-segment sharp angular zigzag lightning bolt
        sgn1 = 1.0 if ((i + int(round(phase * 2.0))) % 2 == 0) else -1.0
        r1 = radius_px * 0.36
        r2 = radius_px * 0.70
        r3 = float(radius_px)
        j1 = sgn1 * max(2.2, radius_px * 0.14)
        j2 = -sgn1 * max(2.2, radius_px * 0.16)
        p0 = (cx + ca * 2.0, cy + sa * 2.0)
        p1 = (cx + ca * r1 + pa * j1, cy + sa * r1 + pb * j1)
        p2 = (cx + ca * r2 + pa * j2, cy + sa * r2 + pb * j2)
        p3 = (cx + ca * r3 + pa * (j1 * 0.4), cy + sa * r3 + pb * (j1 * 0.4))
        _plot_line(p0[0], p0[1], p1[0], p1[1], core_rgb, thickness)
        _plot_line(p1[0], p1[1], p2[0], p2[1], primary_rgb, max(1, thickness))
        _plot_line(p2[0], p2[1], p3[0], p3[1], primary_rgb, 1)
        # Small sharp secondary fork from mid-elbow
        if i % 2 == 0 and radius_px >= 16:
            fa = a + sgn1 * 0.42
            fp = (p1[0] + math.cos(fa) * (radius_px * 0.34), p1[1] + math.sin(fa) * (radius_px * 0.34))
            _plot_line(p1[0], p1[1], fp[0], fp[1], primary_rgb, 1)


def _apply_selective_outline_np(
    albedo: np.ndarray,
    emissive: np.ndarray,
    ink: tuple[int, int, int] = OUTLINE_INK,
    clamp_x_range: tuple[int, int] | None = None,
) -> np.ndarray:
    """Apply crisp 1px selective dark outline strictly around opaque non-emissive pixels."""
    out = albedo.copy()
    h, w, _ = out.shape
    opaque = albedo[..., 3] > 200
    emi_mask = emissive[..., 3] > 40
    solid_non_emi = opaque & (~emi_mask)
    empty = albedo[..., 3] == 0

    sr = np.zeros((h, w), dtype=np.int32)
    sg = np.zeros((h, w), dtype=np.int32)
    sb = np.zeros((h, w), dtype=np.int32)
    cnt = np.zeros((h, w), dtype=np.int32)
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nb_m = np.roll(np.roll(solid_non_emi, dy, axis=0), dx, axis=1)
        nb_a = np.roll(np.roll(albedo, dy, axis=0), dx, axis=1)
        sr += np.where(nb_m, nb_a[..., 0].astype(np.int32), 0)
        sg += np.where(nb_m, nb_a[..., 1].astype(np.int32), 0)
        sb += np.where(nb_m, nb_a[..., 2].astype(np.int32), 0)
        cnt += nb_m.astype(np.int32)

    out_mask = empty & (cnt > 0)
    if clamp_x_range is not None:
        out_mask[:, : clamp_x_range[0]] = False
        out_mask[:, clamp_x_range[1] :] = False

    if np.any(out_mask):
        c_div = np.maximum(1, cnt[out_mask])
        ar = sr[out_mask] // c_div
        ag = sg[out_mask] // c_div
        ab = sb[out_mask] // c_div
        out[out_mask, 0] = np.clip((ar * 22 + ink[0] * 78) // 100, 8, 60).astype(np.uint8)
        out[out_mask, 1] = np.clip((ag * 22 + ink[1] * 78) // 100, 6, 52).astype(np.uint8)
        out[out_mask, 2] = np.clip((ab * 22 + ink[2] * 78) // 100, 12, 68).astype(np.uint8)
        out[out_mask, 3] = 255
    return out


# ==============================================================================
# 1. MAIN SERAPHIM-DEMON WINGED BODY (12x4 of 320x256 = 3840x1024)
#    Faithful 4-Tier Wing Architecture + Central Crowned Ophanim Eye +
#    Draped Cathedral Mantle + Flanking Lower-Outer Hooked Demonic Bat Wings
# ==============================================================================
def _add_seraph_feather(
    buf: sc.SculptBuffer,
    p0: tuple[float, float, float] | np.ndarray,
    p_mid: tuple[float, float, float] | np.ndarray,
    p_tip: tuple[float, float, float] | np.ndarray,
    width: float,
    mat_id: int,
    part_id: int,
    style: str = "needle",
    normal_hint: tuple[float, float, float] = (0.0, 0.08, 1.0),
    camber: float = 0.30,
) -> None:
    """
    Sculpted True 2D3D seraphim feather with angled chevron barb relief & central quill:
      - style="needle": slender sharp needle-pointed primary flight feather / dorsal plume
      - style="covert": plump scalloped rounded-tip overlapping shoulder covert petal
      - style="sickle": long sword-like draped mantle primary tapering to dramatic sickle point
    """
    n_steps = 5 if style == "covert" else 6
    P, T, _, _, arc = sc.eval_catmull_rom([tuple(p0), tuple(p_mid), tuple(p_tip)], n_steps)
    nh = np.asarray(normal_hint, dtype=np.float32)
    nh /= max(1e-6, float(np.linalg.norm(nh)))
    verts = np.zeros((n_steps * 3, 3), dtype=np.float32)
    v_uvw = np.zeros_like(verts)

    for i in range(n_steps):
        t = i / float(n_steps - 1)
        if style == "covert":
            # Broad plump scalloped petal with softly rounded overlapping tip
            w_prof = width * (0.45 + 0.65 * math.sin(min(1.0, t * 0.94 + 0.06) * math.pi)) * (1.0 - 0.55 * (t ** 3.2))
            if i == n_steps - 1:
                w_prof = max(0.35, width * 0.14)
        elif style == "sickle":
            # Long sword-like vertical primary holding width through mid-shaft then curving to sharp tip
            w_prof = width * (0.58 + 0.48 * math.sin(min(1.0, t * 1.08) * math.pi * 0.85)) * (1.0 - max(0.0, (t - 0.55) / 0.45) ** 1.35)
        else:
            # Needle-pointed ascending plume / lateral flight feather
            w_prof = width * (math.sin(max(0.04, t) * math.pi) ** 0.56) * (1.16 - 0.52 * t)
        w_prof = max(0.12, w_prof)

        side_v = np.cross(T[i], nh)
        slen = float(np.linalg.norm(side_v))
        side_v = np.array([1.0, 0.0, 0.0], dtype=np.float32) if slen < 1e-4 else (side_v / slen)
        arch = nh * (w_prof * camber)

        verts[i * 3 + 0] = P[i] - side_v * (w_prof * 0.88)
        verts[i * 3 + 1] = P[i] + arch
        verts[i * 3 + 2] = P[i] + side_v * (w_prof * 0.88)
        v_uvw[i * 3 + 0] = (arc[i], -w_prof, t * 10.0)
        v_uvw[i * 3 + 1] = (arc[i], 0.0, t * 10.0)
        v_uvw[i * 3 + 2] = (arc[i], w_prof, t * 10.0)

    tris: list[tuple[int, int, int]] = []
    for i in range(n_steps - 1):
        r0, r1 = i * 3, (i + 1) * 3
        tris.extend([
            (r0, r0 + 1, r1 + 1), (r0, r1 + 1, r1),
            (r0 + 1, r0 + 2, r1 + 2), (r0 + 1, r1 + 2, r1 + 1),
        ])
    t_arr = np.asarray(tris, dtype=np.int32)
    vn = sc._compute_smooth_vertex_normals(verts, t_arr)
    buf.add_smooth_mesh(verts, t_arr, vn, mat_id, part_id, relief=sc.RELIEF_FEATHER_BARBS, v_uvw=v_uvw, double_sided=True)


def _add_nihilus_demon_bat_wing_24(
    scene: sc.SculptScene,
    tp_fn: Callable[[float, float, float], tuple[float, float, float]],
    sw: float,
    spread: float,
    flap_deg: float,
    claw_cock: float,
    is_flare: bool,
    part_base: int,
    droop_y: float = 0.0,
) -> None:
    """
    Tier 4 Flanking Lower-Outer Hooked Demonic Bat-Membrane Wing (True 3D for 24-View):
      - Emerges behind/outside the draped feathered mantle with realistic swept-back 3D Z depth
      - Sharp upward-pointing bat-thumb claw spur at outer wrist-joint
      - 3 curved bony bat-finger struts with wicked downward outer hook tips
      - Taut dark indigo-obsidian ribbed webbing with deep dramatic scalloped concave bottom arches
    """
    pivot = np.array([sw * 34.0, 1.5 + droop_y * 0.35, -10.5], dtype=np.float32)
    R_fl = rot_z(sw * flap_deg)

    def bp(lx: float, ly: float, lz: float) -> np.ndarray:
        v = np.array([lx * spread, ly, lz], dtype=np.float32)
        vr = R_fl @ v + pivot
        return np.asarray(tp_fn(float(vr[0]), float(vr[1]), float(vr[2])), dtype=np.float32)

    p_root = bp(0.0, 3.0, 0.0)
    p_mid_arm = bp(sw * 16.5, -3.0, -3.5)
    p_wrist = bp(sw * 32.5, -7.0 + droop_y * 0.22, -6.5)

    mat_strut = M_DARK_FEATHER
    mat_mem = M_OBSIDIAN
    mat_claw = M_BONE if not is_flare else M_EMI_CRIMSON
    mat_vein = M_EMI_CRIMSON if is_flare else M_VESTMENT

    # Curved leading arm strut
    scene.add_spline_tube(
        [tuple(p_root), tuple(p_mid_arm), tuple(p_wrist)],
        [2.4, 1.9, 1.6], None, mat_id=mat_strut, part_id=part_base,
        relief=sc.RELIEF_BONE_VEIN, n_rings=7, n_sides=8,
    )

    # Sharp upward-pointing bat-thumb claw spur at outer wrist-joint!
    c_mid = bp(sw * 33.5, 1.5 + claw_cock * 0.5, -5.0)
    c_tip = bp(sw * 35.0 + sw * claw_cock * 0.14, 10.5 + claw_cock * 0.85, -3.5)
    scene.add_spline_tube(
        [tuple(p_wrist), tuple(c_mid), tuple(c_tip)],
        [1.55, 0.90, 0.22], None, mat_id=mat_claw, part_id=part_base + 1,
        relief=sc.RELIEF_BONE_VEIN, n_rings=6, n_sides=7,
    )
    scene.sculpt_ellipsoid(tuple(p_wrist), (2.2, 2.2, 1.9), M_GOLD, part_base + 2)

    # 3 curved bony bat-finger struts radiating down-outward & curving gracefully back in 3D Z
    f_specs = [
        (bp(sw * 50.0, -30.5, -10.0), bp(sw * 58.0, -64.0 + droop_y, -14.5), 1.55, 1.05, 0.25),
        (bp(sw * 38.5, -31.5, -8.5), bp(sw * 36.5, -56.0 + droop_y, -12.0), 1.32, 0.88, 0.23),
        (bp(sw * 21.0, -23.5, -6.5), bp(sw * 13.5, -44.0 + droop_y * 0.55, -9.5), 1.18, 0.76, 0.21),
    ]
    curves: list[np.ndarray] = []
    for fi, (fm, ft, r0, r1, r2) in enumerate(f_specs):
        P_f, _, _, _, _ = sc.eval_catmull_rom([tuple(p_wrist), tuple(fm), tuple(ft)], 7)
        curves.append(P_f)
        scene.add_spline_tube(
            [tuple(p_wrist), tuple(fm), tuple(ft)],
            [r0, r1, r2], None,
            mat_id=mat_vein if (is_flare and fi == 0) else mat_strut,
            part_id=part_base + 3 + fi, relief=sc.RELIEF_BONE_VEIN, n_rings=7, n_sides=7,
        )

    # Inner flank patagium curve tying membrane cleanly behind draped mantle
    P_flank, _, _, _, _ = sc.eval_catmull_rom(
        [tuple(p_wrist), tuple(bp(sw * 14.0, -14.0, -3.5)), tuple(bp(sw * 3.0, -38.0, -4.5))], 7
    )
    curves.append(P_flank)

    # 3 deeply scalloped concave dark indigo-obsidian ribbed webbing panels
    n_u, n_v = 6, 7
    scallops = (0.38, 0.36, 0.26)
    for pi in range(3):
        cA = curves[pi]
        cB = curves[pi + 1]
        sc_d = scallops[pi]
        verts = np.zeros((n_v * n_u, 3), dtype=np.float32)
        v_uvw = np.zeros_like(verts)
        for iv in range(n_v):
            v = iv / float(n_v - 1)
            for iu in range(n_u):
                u = iu / float(n_u - 1)
                v_eff = max(0.0, v - (v * v) * math.sin(u * math.pi) * sc_d)
                fv = v_eff * (n_v - 1)
                k0 = min(n_v - 2, int(fv))
                fk = fv - k0
                pa = cA[k0] * (1.0 - fk) + cA[k0 + 1] * fk
                pb = cB[k0] * (1.0 - fk) + cB[k0 + 1] * fk
                pm = pa * (1.0 - u) + pb * u
                cam = math.sin(u * math.pi) * math.sin(v * math.pi) * 1.9
                verts[iv * n_u + iu] = pm + np.array([0.0, 0.0, cam], dtype=np.float32)
                v_uvw[iv * n_u + iu] = (u * 12.0, v * 22.0, pi * 5.0)

        tris: list[tuple[int, int, int]] = []
        for iv in range(n_v - 1):
            for iu in range(n_u - 1):
                a = iv * n_u + iu
                tris.append((a, a + 1, a + n_u + 1))
                tris.append((a, a + n_u + 1, a + n_u))
        t_arr = np.asarray(tris, dtype=np.int32)
        vn = sc._compute_smooth_vertex_normals(verts, t_arr)
        scene.add_smooth_mesh(
            verts, t_arr, vn, mat_mem, part_base + 7 + pi,
            relief=sc.RELIEF_BONE_VEIN, v_uvw=v_uvw, double_sided=True,
        )


def _build_winged_body_scene(col: int) -> tuple[sc.SculptScene, dict]:
    """
    Build the TRUE 3D 4-Tier Seraphim-Demon Winged Cathedral Body SculptScene ONCE for column `col` (0..15):
      - Cols 0..5  : 6-frame fluid 4-tier wing-beat & feather-ripple flight cycle
      - Cols 6..8  : 3-frame coiled inward wing-hunch windup / anticipation
      - Cols 9..12 : 4-frame explosive full-wingspan strike/roar flare & recoil
      - Cols 13..14: 2-frame swept-back aerodynamic supersonic high-speed flight blitz
      - Col  15    : Buckled, torn, drooping asymmetrical body-collapse pose
    Leaves a recessed dark gothic collar/spine arch at the upper-center junction where the
    separate articulated Hooded Grim-Reaper Skull Head sits (ZERO giant eye in the head spot!).
    """
    scene = sc.SculptScene()

    if col <= 5:
        ph = (col / 6.0) * math.tau
        w_sin, w_cos = math.sin(ph), math.cos(ph)
        body_y = w_cos * 2.0
        hunch_x = w_sin * 2.5
        roll_z = 0.0
        t1_fan = w_sin * 4.5
        t2_flap = w_sin * 13.0
        t2_spread = 0.96 + 0.04 * w_cos
        t3_tuck = 0.0
        t3_wave = ph
        t3_amp = 2.8
        t4_flap = math.sin(ph - 0.65) * 12.0
        t4_spread = 0.96 + 0.04 * w_cos
        claw_cock = max(0.0, -w_sin) * 2.0
        is_windup = is_flare = is_blitz = is_collapse = False
    elif col <= 8:
        c_amt = (col - 5) / 3.0  # 0.33, 0.67, 1.0
        ph = 1.0 + col * 0.5
        body_y = -3.8 * c_amt
        hunch_x = 12.0 * c_amt
        roll_z = 0.0
        t1_fan = -10.5 * c_amt
        t2_flap = -22.0 * c_amt
        t2_spread = 1.0 - 0.28 * c_amt
        t3_tuck = 0.22 * c_amt
        t3_wave = 0.0
        t3_amp = 0.7
        t4_flap = 21.0 * c_amt
        t4_spread = 1.0 - 0.26 * c_amt
        claw_cock = 7.5 * c_amt
        is_windup = True
        is_flare = is_blitz = is_collapse = False
    elif col <= 12:
        # 9=burst, 10=peak majesty flare, 11=pulsing sustain, 12=recoil settle
        flare_env = (0.84, 1.0, 0.92, 0.45)[col - 9]
        ph = 2.2 + (col - 9) * 0.85
        body_y = 2.4 * flare_env
        hunch_x = -6.0 * flare_env
        roll_z = 0.0
        t1_fan = 7.5 * flare_env
        t2_flap = 11.0 * flare_env
        t2_spread = 0.99 + 0.045 * flare_env
        t3_tuck = -0.14 * flare_env
        t3_wave = 1.57 + (col - 9) * 0.4
        t3_amp = 3.8 * flare_env
        t4_flap = -8.5 * flare_env
        t4_spread = 0.99 + 0.045 * flare_env
        claw_cock = -1.5 * flare_env
        is_flare = flare_env > 0.6
        is_windup = is_blitz = is_collapse = False
    elif col <= 14:
        b_amt = 0.68 if col == 13 else 1.0
        ph = 4.1 + (col - 13) * 0.9
        body_y = 2.5 * b_amt
        hunch_x = 16.0 * b_amt
        roll_z = 0.0
        t1_fan = -13.0 * b_amt
        t2_flap = -34.0 * b_amt
        t2_spread = 1.0 - 0.24 * b_amt
        t3_tuck = 0.20 * b_amt
        t3_wave = 0.5
        t3_amp = 1.6
        t4_flap = -25.0 * b_amt
        t4_spread = 1.0 - 0.26 * b_amt
        claw_cock = -3.0 * b_amt
        is_blitz = True
        is_windup = is_flare = is_collapse = False
    else:
        ph = 5.4
        body_y = -2.2
        hunch_x = 13.0
        roll_z = -7.5
        t1_fan = -7.0
        t2_flap = -20.0
        t2_spread = 0.78
        t3_tuck = 0.12
        t3_wave = 2.2
        t3_amp = 3.2
        t4_flap = -15.0
        t4_spread = 0.78
        claw_cock = -3.0
        is_collapse = True
        is_windup = is_flare = is_blitz = False

    R_body = rot_z(roll_z) @ rot_x(hunch_x)

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        # Clean 0.90 uniform framing scale guarantees >= 5px transparent margin across all 24 views (incl. +28° Side!)
        v = R_body @ np.array([x * 0.90, (y + body_y) * 0.90, z * 0.90], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    m_f_light = M_SERAPH_FEATHER
    m_f_mid = M_BONE if is_flare else M_SERAPH_FEATHER
    m_f_dark = M_DARK_FEATHER
    m_tip_acc = M_EMI_CRIMSON if is_flare else (M_EMI_VIOLET if is_windup else m_f_light)

    # ------------------------------------------------------------------
    # A. RESTORED TOWERING GOTHIC OBSIDIAN-GOLD CATHEDRAL TORSO, RIBCAGE,
    #    SPIKED SHOULDER PAULDRONS & TATTERED ABYSSAL CATHEDRAL ROBES!
    #    Positioned boldly in FRONT-CENTER (z = -5..+14) while ALL 4 tiers of
    #    the new Seraphim-Demon wings mount BEHIND & FLANKING (z <= -10)!
    # ------------------------------------------------------------------
    cav_w = 22.5 - t3_tuck * 5.0 + (3.2 if is_flare else 0.0)
    rib_split = (5.2 if is_flare else (2.0 if is_windup else 0.0))

    # A1. Fractured Golden-Obsidian Eclipse Crown Halo Arch behind neck/collar (z = -15.5)
    halo_c = tp(0.0, 38.0, -15.5)
    if is_flare:
        for si in range(6):
            a0 = si * math.tau / 6.0 + 0.14
            hc_s = (halo_c[0] + math.cos(a0 + 0.4) * 3.8, halo_c[1] + math.sin(a0 + 0.4) * 3.8, halo_c[2])
            _add_ring_tube(scene, hc_s, 33.5, 2.6, 1.9, M_GOLD if si % 2 == 0 else M_OBSIDIAN, 10 + si, rot_mat=R_body @ rot_z(si * 5.0), segs=9, arc_start=a0, arc_span=math.tau / 8.5)
            sp0 = (hc_s[0] + math.cos(a0 + 0.4) * 34.0, hc_s[1] + math.sin(a0 + 0.4) * 34.0, hc_s[2])
            sp1 = (hc_s[0] + math.cos(a0 + 0.4) * 42.0, hc_s[1] + math.sin(a0 + 0.4) * 42.0, hc_s[2] - 1.5)
            scene.add_spline_tube([sp0, sp1], [2.1, 0.35], None, mat_id=M_EMI_CRIMSON, part_id=18, n_rings=5, n_sides=6)
        _add_ring_tube(scene, halo_c, 28.0, 1.8, 1.3, M_EMI_CRIMSON, 19, rot_mat=R_body, segs=22)
    else:
        _add_ring_tube(scene, halo_c, 36.0, 2.6, 1.9, M_GOLD, 10, rot_mat=R_body, segs=24, arc_start=-0.28, arc_span=math.pi + 0.56)
        _add_ring_tube(scene, halo_c, 30.5, 2.0, 1.5, M_OBSIDIAN, 11, rot_mat=R_body, segs=22, arc_start=-0.22, arc_span=math.pi + 0.44)
        for si in range(9):
            sa = -0.18 + (si / 8.0) * (math.pi + 0.36)
            sp0 = (halo_c[0] + math.cos(sa) * 36.5, halo_c[1] + math.sin(sa) * 36.5, halo_c[2])
            sp_l = 9.5 if si % 2 == 0 else 5.8
            sp1 = (halo_c[0] + math.cos(sa) * (36.5 + sp_l), halo_c[1] + math.sin(sa) * (36.5 + sp_l), halo_c[2])
            scene.add_spline_tube([sp0, sp1], [2.0, 0.35], None, mat_id=M_GOLD, part_id=12, n_rings=5, n_sides=6)

    # A2. GRAND LAYERED ABYSSAL VESTMENTS & TATTERED CATHEDRAL ROBES (y = -11 down to y = -82!)
    robe_sway = math.sin(t3_wave) * 3.0
    robe_back_z = -12.0 if not is_blitz else -18.0
    scene.add_billowing_cloth(
        [tp(-24.0, -11.0, -3.5), tp(0.0, -9.5, -5.5), tp(24.0, -11.0, -3.5)],
        [tp(-38.0 + robe_sway * 0.6, -78.0, robe_back_z), tp(robe_sway, -83.5, robe_back_z - 2.5), tp(38.0 + robe_sway * 0.6, -78.0, robe_back_z)],
        M_VESTMENT, 13, relief=sc.RELIEF_BROCADE, belly=6.2, pleat_amp=2.8, pleat_freq=6,
        tatter_amp=0.28, seed=41, n_u=12, n_v=9, trim_mat=M_GOLD,
    )
    # Central crimson-gold / dark-violet liturgical cathedral altar apron panel (+Z foreground!)
    scene.add_billowing_cloth(
        [tp(-12.5, -13.0, 4.2), tp(0.0, -11.5, 6.2), tp(12.5, -13.0, 4.2)],
        [tp(-16.5 + robe_sway * 0.4, -77.5, 3.0 if not is_blitz else -4.0), tp(robe_sway * 0.5, -82.0, 4.5 if not is_blitz else -3.0), tp(16.5 + robe_sway * 0.4, -77.5, 3.0 if not is_blitz else -4.0)],
        M_CRIMSON if is_flare else M_VESTMENT, 14, relief=sc.RELIEF_BROCADE, belly=3.4, belly_dir=(0.0, 0.0, 1.0),
        pleat_amp=1.6, pleat_freq=4, tatter_amp=0.24, seed=13, n_u=9, n_v=8, trim_mat=M_GOLD,
    )
    # Twin front tattered obsidian cathedral stole ribbons framing armored pelvis!
    for sx in (-1.0, 1.0):
        scene.add_billowing_cloth(
            [tp(sx * 8.0, -14.5, 8.8), tp(sx * 15.5, -15.5, 7.2), tp(sx * 22.0, -17.0, 4.5)],
            [tp(sx * 11.5 + robe_sway * 0.3, -72.0, 6.2 if not is_blitz else -1.5), tp(sx * 21.0 + robe_sway * 0.4, -76.5, 3.0 if not is_blitz else -4.5), tp(sx * 29.0 + robe_sway * 0.5, -68.0, -1.5 if not is_blitz else -8.0)],
            M_OBSIDIAN, 15 + int(sx > 0), relief=sc.RELIEF_BROCADE, belly=2.6, belly_dir=(0.0, 0.0, 1.0),
            pleat_amp=1.5, pleat_freq=3, tatter_amp=0.26, seed=19 + int(sx > 0), n_u=7, n_v=7,
            trim_mat=M_CRIMSON if is_flare else M_GOLD,
        )

    # A3. HEAVY ARMORED PELVIC SACRUM OBSIDIAN-GOLD PLATE & WAIST MEDALLION
    scene.add_lofted_shell(
        [tp(0.0, -30.0, 1.0), tp(0.0, -20.0, 2.5), tp(0.0, -11.0, 1.5)],
        lambda vt, th: (13.0 + 7.6 * vt + 2.2 * math.cos(th * 4.0), 8.2 + 3.6 * vt),
        M_OBSIDIAN, 17, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=18, rot_mat=R_body,
    )
    scene.sculpt_ellipsoid(tp(0.0, -18.5, 10.2), (6.4, 8.0, 4.0), M_GOLD, 18, local_rot=R_body, relief=sc.RELIEF_FLUTED_ARMOR)
    scene.sculpt_ellipsoid(tp(0.0, -18.5, 13.0), (2.7, 3.9, 1.9), M_EMI_CRIMSON if is_flare else M_OBSIDIAN, 19, local_rot=R_body)

    # A4. MONUMENTAL OBSIDIAN-AND-GOLD CATHEDRAL RIBCAGE & DORSAL THORACIC SPINE
    scene.sculpt_ellipsoid(
        tp(0.0, 10.0, -3.5), (cav_w, 24.5, 9.5), M_OBSIDIAN, 20,
        local_rot=R_body, relief=sc.RELIEF_VORONOI_BASALT if is_flare else sc.RELIEF_FLUTED_ARMOR,
    )
    if is_flare or is_windup:
        scene.sculpt_ellipsoid(tp(0.0, 9.5, 2.8), (cav_w * 0.56, 14.0, 4.2), M_EMI_CRIMSON if is_flare else M_CRIMSON, 21, local_rot=R_body)

    # Massive segmented dorsal vertebral spine column (visible on BACK 180° & BACK 3/4 ±135°!)
    scene.add_spline_tube(
        [tp(0.0, -30.0, -8.5), tp(0.0, -6.0, -11.5), tp(0.0, 16.0, -12.0), tp(0.0, 38.0, -8.5)],
        [4.8, 6.2, 5.8, 4.6], None, mat_id=M_OBSIDIAN, part_id=22, relief=sc.RELIEF_BONE_VEIN, n_rings=10, n_sides=8,
    )
    for vi in range(5):
        vy = -20.0 + vi * 12.5
        scene.add_spline_tube(
            [tp(0.0, vy, -11.0), tp(0.0, vy - 2.2, -17.5)],
            [2.4, 0.45], None, mat_id=M_GOLD if vi % 2 == 0 else M_BONE, part_id=23 + vi, n_rings=5, n_sides=6,
        )

    # 6 Pairs of Thick Curved Bone-and-Gold Gothic Cathedral Ribs framing the central Core socket!
    for ri in range(6):
        u_r = ri / 5.0
        ry = -8.5 + u_r * 38.0
        r_span = (22.5 + 8.5 * math.sin(u_r * math.pi * 0.85)) + rib_split * 0.8
        tip_gap = 9.0 + rib_split * 1.1 + (4.5 if ri in (1, 2, 3) else 0.0)
        rib_mat = M_BONE if ri % 2 == 0 else M_OBSIDIAN
        for sx in (-1.0, 1.0):
            p_spine = tp(sx * (5.2 + rib_split * 0.25), ry + 2.2, -7.5)
            p_mid = tp(sx * r_span, ry - 0.5, 4.5)
            p_tip = tp(sx * tip_gap, ry - 3.6, 13.2 + rib_split * 0.35)
            scene.add_spline_tube(
                [p_spine, p_mid, p_tip],
                [3.1, 2.6, 1.15], [2.5, 2.1, 0.90],
                mat_id=rib_mat, part_id=28 + ri * 2 + int(sx > 0),
                relief=sc.RELIEF_BONE_VEIN, n_rings=8, n_sides=8,
            )
            scene.sculpt_ellipsoid(p_tip, (1.6, 1.9, 1.6), M_GOLD, 39)

    # A5. BROAD ARMORED GOTHIC OBSIDIAN-GOLD SHOULDER PAULDRONS, CLAVICLES & HIGH-COLLAR SPIRES
    for sx in (-1.0, 1.0):
        # Ornate gilded clavicle arch bridging collar to shoulder pauldron
        scene.add_spline_tube(
            [tp(sx * 9.0, 31.5, 7.2), tp(sx * 19.5, 35.5, 6.0), tp(sx * 31.0, 32.5, 2.0)],
            [3.6, 3.4, 4.0], None, mat_id=M_GOLD, part_id=34, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=8,
        )
        # Heavy multi-tiered Gothic fluted obsidian shoulder pauldron + secondary shield plate
        scene.sculpt_ellipsoid(
            tp(sx * 33.0, 31.0, 1.5), (13.2, 10.5, 11.2), M_OBSIDIAN, 35 if sx < 0 else 36,
            local_rot=R_body @ rot_z(-sx * 22.0), relief=sc.RELIEF_FLUTED_ARMOR,
        )
        scene.sculpt_ellipsoid(
            tp(sx * 39.0, 33.5, 3.2), (9.6, 7.6, 8.4), M_GOLD if is_flare else M_VESTMENT, 37 if sx < 0 else 38,
            local_rot=R_body @ rot_z(-sx * 32.0), relief=sc.RELIEF_FLUTED_ARMOR,
        )
        # Twin spiked Gothic shoulder buttress horns (bone & gold!)
        scene.add_spline_tube(
            [tp(sx * 31.5, 36.0, 1.8), tp(sx * 41.5, 46.5, 0.5), tp(sx * 46.0, 59.0, -3.0)],
            [3.6, 2.3, 0.50], None, mat_id=M_BONE, part_id=31 + int(sx > 0), relief=sc.RELIEF_BONE_VEIN, n_rings=7, n_sides=7,
        )
        scene.add_spline_tube(
            [tp(sx * 38.0, 32.0, 2.5), tp(sx * 49.0, 39.0, 1.5), tp(sx * 55.5, 45.5, -1.5)],
            [2.8, 1.8, 0.42], None, mat_id=M_GOLD, part_id=33, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=7, n_sides=7,
        )
        # Glowing Gothic shoulder socket emblem where upper skeletal arms attach
        scene.sculpt_ellipsoid(tp(sx * 31.0, 31.5, 9.8), (3.1, 3.9, 2.0), M_EMI_CRIMSON if is_flare else M_GOLD, 39)
        # Flared Cathedral High-Collar Buttress Spires framing the Hooded Reaper Head neck socket!
        scene.add_spline_tube(
            [tp(sx * 11.5, 33.0, -3.5), tp(sx * 16.8, 45.5, -5.5), tp(sx * 11.8, 57.5, -4.0)],
            [3.4, 2.4, 0.55], None, mat_id=M_BONE if not is_collapse else M_OBSIDIAN, part_id=35 + int(sx > 0),
            relief=sc.RELIEF_FLUTED_ARMOR, n_rings=7, n_sides=7,
        )
    # Recessed dark Gothic neck/collar cradle directly behind & below Reaper Head!
    scene.sculpt_ellipsoid(tp(0.0, 38.0, -3.0), (10.5, 7.2, 7.0), M_OBSIDIAN, 39, local_rot=R_body, relief=sc.RELIEF_FLUTED_ARMOR)
    _add_ring_tube(scene, tp(0.0, 37.5, -2.5), 14.5, 2.0, 1.6, M_GOLD, 39, rot_mat=R_body @ rot_x(76.0), segs=18, arc_start=-0.25, arc_span=math.pi + 0.5)

    # ------------------------------------------------------------------
    # B. TIER 4 — 2 FLANKING LOWER-OUTER HOOKED DEMONIC BAT-MEMBRANE WINGS
    #    Mounted BEHIND torso (z <= -11) flaring cleanly outside the cathedral robes!
    # ------------------------------------------------------------------
    for sw in (-1.0, 1.0):
        side_fl = t4_flap + (-13.0 if (is_collapse and sw < 0) else (7.0 if (is_collapse and sw > 0) else 0.0))
        side_sp = t4_spread * (0.84 if (is_collapse and sw < 0) else 1.0)
        side_dr = -8.0 if (is_collapse and sw < 0) else (-2.5 if is_collapse else 0.0)
        def _tp_back(x: float, y: float, z: float, _sw=sw) -> tuple[float, float, float]:
            return tp(x + _sw * 7.5, y - 2.0, z - 6.5)
        _add_nihilus_demon_bat_wing_24(
            scene, _tp_back, sw=sw, spread=side_sp, flap_deg=side_fl,
            claw_cock=claw_cock, is_flare=is_flare, part_base=40 if sw < 0 else 54, droop_y=side_dr,
        )

    # ------------------------------------------------------------------
    # C. TIER 1 — 4 TOWERING ASCENDING DORSAL SERAPHIM CROWN PLUMES
    #    Mounted behind Eclipse Halo & Shoulder Pauldrons (z = -14..-22)!
    # ------------------------------------------------------------------
    for sw in (-1.0, 1.0):
        p_off = 0 if sw < 0 else 16
        asym_b = -12.0 if (is_collapse and sw < 0) else (5.5 if (is_collapse and sw > 0) else 0.0)

        in_specs = [
            (7.5, 34.0, 4.3, 10.5, 37.5, -14.0, m_f_dark),
            (12.5, 40.5, 4.7, 12.2, 38.0, -15.5, m_f_light),
            (17.0, 36.5, 4.4, 14.0, 37.0, -16.8, m_f_mid),
            (21.5, 29.5, 4.0, 15.8, 36.0, -17.8, m_f_dark),
        ]
        for fi, (adeg, flen, fw_f, rx, ry, z0, fmat) in enumerate(in_specs):
            ar = math.radians(adeg + t1_fan * 0.42 + asym_b * 0.45)
            dx_u, dy_u = sw * math.sin(ar), math.cos(ar)
            p0 = tp(sw * rx, ry, z0)
            pm = tp(sw * rx + dx_u * flen * 0.54 + sw * 1.0, ry + dy_u * flen * 0.54, z0 - 3.5)
            pt = tp(sw * rx + dx_u * flen, ry + dy_u * flen, z0 - 7.5)
            _add_seraph_feather(scene, p0, pm, pt, fw_f, m_tip_acc if (is_flare and fi == 1) else fmat, 70 + p_off + fi, style="needle")

        out_specs = [
            (32.5, 35.0, 4.3, 17.5, 35.5, -13.0, m_f_dark),
            (38.5, 45.0, 4.8, 19.2, 35.0, -14.2, m_f_light),
            (44.5, 41.5, 4.6, 21.0, 34.0, -15.4, m_f_mid),
            (50.5, 33.5, 4.2, 22.8, 33.0, -16.4, m_f_dark),
        ]
        for fi, (adeg, flen, fw_f, rx, ry, z0, fmat) in enumerate(out_specs):
            ar = math.radians(adeg + t1_fan * 0.85 + asym_b)
            dx_u, dy_u = sw * math.sin(ar), math.cos(ar)
            p0 = tp(sw * rx, ry, z0)
            pm = tp(sw * rx + dx_u * flen * 0.55 - sw * 1.1, ry + dy_u * flen * 0.55 + 0.9, z0 - 4.0)
            pt = tp(sw * rx + dx_u * flen, ry + dy_u * flen, z0 - 8.5)
            _add_seraph_feather(scene, p0, pm, pt, fw_f, m_tip_acc if (is_flare and fi == 1) else fmat, 76 + p_off + fi, style="needle")

    # ------------------------------------------------------------------
    # D. TIER 2 — 2 WIDE LUSH SWEEPING MID-LATERAL SERAPHIM PINIONS
    #    Mounted cleanly behind shoulder pauldrons (z = -12.5)!
    # ------------------------------------------------------------------
    for sw in (-1.0, 1.0):
        p_off = 0 if sw < 0 else 28
        asym_fl = -14.0 if (is_collapse and sw < 0) else (6.5 if (is_collapse and sw > 0) else 0.0)
        R_pin = rot_z(sw * (t2_flap + asym_fl))
        piv2 = np.array([sw * 34.5, 19.5, -12.5], dtype=np.float32)

        def p2(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
            v = R_pin @ np.array([lx * t2_spread, ly, lz], dtype=np.float32) + piv2
            return tp(float(v[0]), float(v[1]), float(v[2]))

        scene.add_spline_tube(
            [p2(0.0, 1.5, -1.0), p2(sw * 24.0, 5.5, -5.5), p2(sw * 43.0, 15.0, -11.0)],
            [3.5, 2.7, 1.0], None, mat_id=m_f_dark, part_id=104 + p_off,
            relief=sc.RELIEF_FEATHER_BARBS, n_rings=7, n_sides=7,
        )

        for fi in range(8):
            u = fi / 7.0
            rx = sw * (8.5 + u * 35.0)
            ry = -1.5 + (u ** 1.45) * 14.0
            rz = -1.8 - u * 9.5
            ar = math.radians(102.0 - u * 64.0)
            flen = 21.0 + u * 14.0 + (2.4 if fi in (5, 6) else 0.0)
            dx_u, dy_u = sw * math.sin(ar), math.cos(ar)
            p_a = p2(rx, ry, rz)
            p_m = p2(rx + dx_u * flen * 0.54, ry + dy_u * flen * 0.45 - 1.2 * (1.0 - u), rz - 2.2 + (fi % 2) * 0.7)
            p_e = p2(rx + dx_u * flen, ry + dy_u * flen + 4.8 * u, rz - 5.6)
            fm = m_tip_acc if ((is_flare or is_windup) and fi == 7) else (m_f_light if fi % 2 == 1 else m_f_mid)
            _add_seraph_feather(scene, p_a, p_m, p_e, 5.1 - u * 0.8, fm, 106 + p_off + (fi % 4), style="needle")

        for fi in range(6):
            u = fi / 5.0
            rx = sw * (6.5 + u * 30.0)
            ry = 0.5 + (u ** 1.3) * 10.5
            rz = 0.0 - u * 7.2
            ar = math.radians(100.0 - u * 54.0)
            flen = 17.0 + u * 8.0
            dx_u, dy_u = sw * math.sin(ar), math.cos(ar)
            p_a = p2(rx, ry, rz + 0.8)
            p_m = p2(rx + dx_u * flen * 0.55, ry + dy_u * flen * 0.48, rz + 0.0)
            p_e = p2(rx + dx_u * flen, ry + dy_u * flen + 2.8 * u, rz - 2.2)
            _add_seraph_feather(scene, p_a, p_m, p_e, 4.9, m_f_dark if fi % 2 == 0 else m_f_light, 112 + p_off + (fi % 4), style="needle")

    # ------------------------------------------------------------------
    # E. TIER 3 — 2 CASCADING DRAPED ANGEL-FEATHER MANTLE WINGS
    #    Positioned CLEANLY BEHIND & FLANKING OUTSIDE the Gothic Torso & Robes
    #    (z <= -10.5, |x| >= 26) so the obsidian cathedral torso & robes shine front-center!
    # ------------------------------------------------------------------
    for sw in (-1.0, 1.0):
        p_off = 0 if sw < 0 else 44
        tuck_x = 1.0 - t3_tuck * 0.55
        sh_drop = -2.5 if (is_collapse and sw < 0) else 0.0
        sweep_y = -3.5 if is_blitz else 0.0

        # Arched dorsal wing root behind shoulder pauldrons (z = -11..-14)
        scene.add_spline_tube(
            [
                tp(sw * (24.0 * tuck_x), 27.5 + sh_drop * 0.3, -11.5),
                tp(sw * (39.5 * tuck_x), 29.0 + sh_drop * 0.5, -12.5),
                tp(sw * (52.5 * tuck_x), 14.5 + sh_drop, -13.5),
                tp(sw * (54.5 * tuck_x), -7.0 + sh_drop, -14.5),
            ],
            [4.2, 5.4, 5.4, 4.0], [5.8, 7.2, 6.8, 5.0],
            mat_id=m_f_dark, part_id=152 + p_off, relief=sc.RELIEF_FEATHER_BARBS, n_rings=8, n_sides=8,
        )

        # E1. 5 Outer Cascading Sword-Like Primaries flanking outside the cathedral robes!
        outer_primaries = [
            (54.0, 2.5, 62.5, -75.0, 5.6, -12.5, m_f_light),
            (48.5, 1.0, 55.0, -68.0, 5.2, -11.8, m_f_mid),
            (43.0, -0.5, 48.0, -59.5, 4.9, -11.2, m_f_light),
            (37.5, -2.0, 41.5, -50.5, 4.6, -10.8, m_f_dark),
            (32.5, -3.0, 35.5, -42.0, 4.3, -10.5, m_f_light),
        ]
        for fi, (rx, ry, tx, ty, fw_p, zp, fmat) in enumerate(outer_primaries):
            w_rip = math.sin(t3_wave + fi * 0.55) * t3_amp * (1.0 - fi * 0.10)
            p_a = tp(sw * rx * tuck_x, ry + sh_drop, zp)
            p_m = tp(sw * (rx * 0.45 + tx * 0.55) * tuck_x + sw * (w_rip * 0.42), (ry + ty) * 0.52 + sh_drop + sweep_y * 0.5, zp + 1.8)
            sickle_x = sw * (tx * tuck_x + (3.4 if fi == 0 else (1.8 if fi == 1 else 0.4)) + w_rip)
            p_e = tp(sickle_x, ty + sh_drop + sweep_y, zp - 3.2)
            _add_seraph_feather(scene, p_a, p_m, p_e, fw_p, m_tip_acc if (is_flare and fi == 0) else fmat, 154 + p_off + fi, style="sickle")

        # E2. 3 Layered Scalloped Covert Rows on the FLANKING WING ARCH (x = 27..55, z = -10..-13 — NEVER over chest!)
        flank_coverts = [
            (2, 3.0, 21.0, 5.0, -10.2, 5, 29.0, 54.5, 5.5),
            (1, 13.5, 18.5, 4.7, -10.6, 5, 27.5, 51.5, 6.2),
            (0, 23.0, 15.5, 4.4, -11.0, 4, 26.0, 46.5, 5.2),
        ]
        for r_idx, yb, clen, cw_f, zb, n_c, xmin, xmax, ay in flank_coverts:
            for ci in range(n_c):
                u = ci / max(1, n_c - 1)
                arch_off = math.sin(u * math.pi * 0.88) * ay - (u ** 2.1) * (8.5 - r_idx * 1.0)
                rx = (xmin + (xmax - xmin) * u) * tuck_x
                ry = yb + arch_off + sh_drop * (0.3 + 0.7 * u)
                splay_x = sw * (2.0 + u * 5.4 + math.sin(t3_wave + u * 2.0) * (t3_amp * 0.20))
                zc = zb + (ci % 2) * 0.35 - u * 2.0
                p_a = tp(sw * rx, ry, zc)
                p_m = tp(sw * rx + splay_x * 0.52, ry - clen * 0.50, zc + 1.2)
                p_e = tp(sw * rx + splay_x, ry - clen, zc + 0.0)
                fmat = m_f_dark if (r_idx == 0 and ci == 0) else (m_f_light if (ci + r_idx) % 2 == 0 else m_f_mid)
                _add_seraph_feather(scene, p_a, p_m, p_e, cw_f, fmat, 166 + p_off + (r_idx * 4 + (ci % 4)), style="covert", camber=0.34)

        # Dorsal back-facing wing covert cloak for rich BACK 180° & BACK 3/4 depth!
        back_coverts = [
            (0, 23.0, 19.0, 5.2, -14.2, 5, 18.0, 49.0, 6.0),
            (1, 9.0, 22.0, 5.4, -15.4, 5, 20.0, 52.0, 5.0),
        ]
        for r_idx, yb, clen, cw_f, zb, n_c, xmin, xmax, ay in back_coverts:
            for ci in range(n_c):
                u = ci / max(1, n_c - 1)
                arch_off = math.sin(u * math.pi * 0.88) * ay - (u ** 2.2) * 7.5
                rx = (xmin + (xmax - xmin) * u) * tuck_x
                ry = yb + arch_off + sh_drop * (0.3 + 0.7 * u)
                splay_x = sw * (1.8 + u * 5.2)
                zc = zb - (ci % 2) * 0.45
                p_a = tp(sw * rx, ry, zc)
                p_m = tp(sw * rx + splay_x * 0.5, ry - clen * 0.50, zc - 1.4)
                p_e = tp(sw * rx + splay_x, ry - clen, zc - 0.5)
                fmat = m_f_dark if (ci + r_idx) % 2 == 0 else m_f_light
                _add_seraph_feather(
                    scene, p_a, p_m, p_e, cw_f, fmat,
                    182 + p_off + (r_idx * 4 + (ci % 4)), style="covert",
                    normal_hint=(0.0, 0.08, -1.0), camber=0.34,
                )

    meta = {
        "ph": ph, "is_flare": is_flare, "is_blitz": is_blitz, "is_collapse": is_collapse,
        "body_y": body_y, "R_body": R_body,
    }
    return scene, meta


def _bake_body_cols(col_start: int, col_end: int, ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, int, Image.Image, Image.Image, Image.Image]:
    """Parallel column-chunk worker for 16x24 (256x208) Main Seraphim-Demon Winged Body."""
    fw, fh = 256, 208
    n_cols = col_end - col_start
    alb_c = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))
    nrm_c = Image.new("RGBA", (fw * n_cols, fh * 24), (128, 128, 255, 0))
    emi_c = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))

    for ci_loc, col in enumerate(range(col_start, col_end)):
        scene, meta = _build_winged_body_scene(col)
        swaps = {sc.RELIEF_VORONOI_BASALT: M_EMI_CRIMSON} if meta["is_flare"] else None
        R_b = meta["R_body"]
        by = meta["body_y"]

        def _tp(x: float, y: float, z: float, _R=R_b, _by=by) -> tuple[float, float, float]:
            v = _R @ np.array([x, y + _by, z], dtype=np.float32)
            return (float(v[0]), float(v[1]), float(v[2]))

        for row_idx, yaw_deg, pitch_deg in VIEWS_24:
            buf = sc.SculptBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=103.5)
            buf.set_camera_yaw(yaw_deg)
            scene.render_to(buf)

            post_fn: Callable | None = None
            if meta["is_collapse"] or meta["is_flare"]:
                def _body_fx(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _m=meta) -> None:
                    if _m["is_collapse"]:
                        _paint_pixel_crack_sparks(albedo, emissive, rb, _tp(0.0, 2.0, 8.0), (214, 66, 255), (255, 118, 178), rays=7, radius_px=30, phase=_m["ph"], thickness=1)
                    elif _m["is_flare"]:
                        _paint_pixel_crack_sparks(albedo, emissive, rb, _tp(0.0, -8.0, 8.0), (255, 58, 124), (255, 242, 212), rays=6, radius_px=24, phase=_m["ph"], thickness=1)
                post_fn = _body_fx

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, pattern_swaps=swaps, post_paint_fn=post_fn,
            )
            alb_c.paste(a, (ci_loc * fw, row_idx * fh))
            nrm_c.paste(n, (ci_loc * fw, row_idx * fh))
            emi_c.paste(e, (ci_loc * fw, row_idx * fh))

    return "body_chunk", col_start, alb_c, nrm_c, emi_c


# ==============================================================================
# 1B. 4 ROLE-MODDED ANATOMICAL X-RAY SKELETAL VOID HANDS
#     (12x4 of 192x192 = 2304x768 EACH — Faithful to Image 2 X-Ray Skeleton!)
#     - boss_x0_nihilus_hand_ll : Left Lower  — Violet Shackle / Manacle + Chains + Palm Eye
#     - boss_x0_nihilus_hand_lr : Right Lower — Crimson Scythe Talons + Ulna Fin + Rift Eye
#     - boss_x0_nihilus_hand_ul : Left Upper  — Emerald-Cyan Nightmare Censer + Bone Spikes + Wisps
#     - boss_x0_nihilus_hand_ur : Right Upper — Gold-Cyan Chrono-Astrolabe Gear + Phalanx Rings
# ==============================================================================
def _sculpt_xray_bone_segment(
    buf: sc.SculptBuffer,
    p0: np.ndarray,
    p1: np.ndarray,
    r_base: float,
    r_shaft: float,
    r_head: float,
    part_id: int,
    mat_id: int = M_SKEL_BONE,
    inset_frac: float = 0.0,
) -> None:
    """
    Sculpt a chiseled anatomical hourglass pixel bone (flared proximal base + slender shaft
    + flared distal knuckle condyle) cleanly inset to preserve crisp dark-navy joint gaps!
    """
    vec = p1 - p0
    L = float(np.linalg.norm(vec))
    if L < 1.2:
        buf.sculpt_ellipsoid(tuple(0.5 * (p0 + p1)), (r_shaft, r_shaft, r_shaft * 0.85), mat_id, part_id)
        return
    u = vec / L
    trim = min(L * 0.28, inset_frac)
    a = p0 + u * trim
    b = p1 - u * trim
    mid = 0.5 * (a + b)
    # Slender concave diaphysis shaft
    buf.sculpt_capsule(tuple(a), tuple(mid), r_base * 0.88, r_shaft, mat_id, part_id)
    buf.sculpt_capsule(tuple(mid), tuple(b), r_shaft, r_head * 0.88, mat_id, part_id)
    # Flared proximal & distal bone condyles
    buf.sculpt_ellipsoid(tuple(a), (r_base * 1.12, r_base * 0.96, r_base * 0.86), mat_id, part_id)
    buf.sculpt_ellipsoid(tuple(b), (r_head * 1.16, r_head * 0.98, r_head * 0.88), mat_id, part_id)


def _paint_xray_bone_inner_ink(
    albedo: np.ndarray,
    emissive: np.ndarray,
    buf: sc.SculptBuffer,
    ink_rgb: tuple[int, int, int] = (7, 11, 28),
) -> None:
    """
    Vectorized X-Ray crispness pass: darkens the 1px M_VOID_FLESH rim directly adjacent to
    M_SKEL_BONE pixels (just like Reference Image 2!) so every radius/ulna shaft, 8 carpal
    pebbles, 5 metacarpals & 14 finger phalanges POP with razor-sharp pixel-art legibility!
    """
    is_bone = buf.mat == M_SKEL_BONE
    is_flesh = (buf.mat == M_VOID_FLESH) & (emissive[..., 3] < 40)
    adj_bone = np.zeros_like(is_bone)
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        adj_bone |= np.roll(np.roll(is_bone, dy, axis=0), dx, axis=1)
    rim = is_flesh & adj_bone
    if np.any(rim):
        albedo[rim, 0] = ink_rgb[0]
        albedo[rim, 1] = ink_rgb[1]
        albedo[rim, 2] = ink_rgb[2]
        albedo[rim, 3] = 255


def _render_xray_3pass(
    buf: sc.SculptBuffer,
    scene_flesh: sc.SculptScene,
    scene_bones: sc.SculptScene,
    scene_mods: sc.SculptScene,
) -> None:
    """
    True 360-degree 24-View 3-Pass X-Ray Skeletal Void Hand Renderer:
      1. Render outer 3D deep-navy M_VOID_FLESH silhouette & true 3D rounded normals.
      2. Push void-flesh Z-depth back so embedded M_SKEL_BONE skeleton shines cleanly from ALL
         24 angles (Front, 3/4, Side, Back 3/4, Back, Top-Tilt, Low-Tilt) while bones still
         depth-sort accurately against each other in 3D!
      3. Restore outer hand surface Z-depth before rendering 3D role mods so wrist manacles,
         chains, censer rings & astrolabe halos wrap realistically in front AND behind the hand,
         while palm eyes naturally occlude from the dorsal back view!
    """
    scene_flesh.render_to(buf)
    flesh_z = buf.z.copy()
    has_flesh = buf.mat == M_VOID_FLESH
    buf.z[has_flesh] = -1e5
    scene_bones.render_to(buf)
    buf.z = np.maximum(buf.z, flesh_z - 0.45)
    scene_mods.render_to(buf)


def _build_xray_hand_scenes(role: str, col: int) -> tuple[sc.SculptScene, sc.SculptScene, sc.SculptScene, dict]:
    """
    Build the 3 SculptScenes (flesh, bones, mods) ONCE per animation column `col` (0..15)
    for one of the 4 Role-Modded Anatomical X-Ray Skeletal Void Hands (`144x144` x 24 views):
      - Cols 0..4  : 5-frame fluid 5-finger phalangeal wave & wrist hover
      - Cols 5..7  : 3-frame wide splayed pullback anticipation / windup
      - Cols 8..11 : 4-frame curling talon grasp -> forceful fist/claw slam impact -> recoil
      - Cols 12..14: 3-frame iconic upright splayed X-ray open-palm spellcast / beam pulse (Image 2!)
      - Col  15    : Shattered severed radius/ulna & carpal bone-stump (`destroyed = true`)
    """
    sf = sc.SculptScene()
    sb = sc.SculptScene()
    sm = sc.SculptScene()

    # Left hands (ll, ul): thumb inward/right (+1); Right hands (lr, ur): thumb inward/left (-1)
    s = 1.0 if role in ("hand_ll", "hand_ul") else -1.0

    if role == "hand_ll":
        role_emi = M_EMI_VIOLET
        spark_c1, spark_c2 = (196, 46, 255), (242, 188, 255)
        eye_iris_rgb = (214, 66, 255)
    elif role == "hand_lr":
        role_emi = M_EMI_CRIMSON
        spark_c1, spark_c2 = (255, 36, 98), (255, 224, 182)
        eye_iris_rgb = (255, 38, 92)
    elif role == "hand_ul":
        role_emi = M_EMI_EMERALD
        spark_c1, spark_c2 = (38, 228, 146), (168, 255, 232)
        eye_iris_rgb = (44, 242, 168)
    else:
        role_emi = M_EMI_CYAN
        spark_c1, spark_c2 = (42, 222, 248), (255, 224, 132)
        eye_iris_rgb = (68, 238, 255)

    # ------------------------------------------------------------------
    # COL 15: SHATTERED SEVERED RADIUS/ULNA & FRACTURED CARPAL BONE-STUMP
    # ------------------------------------------------------------------
    if col == 15:
        R_st = rot_z(s * -9.0)
        def sp(x: float, y: float, z: float) -> np.ndarray:
            return R_st @ np.array([x, y, z], dtype=np.float32)

        # Torn dark-navy void-flesh forearm stump
        sf.sculpt_capsule(tuple(sp(0.0, -52.0, 0.0)), tuple(sp(0.0, -18.0, 0.0)), 13.5, 16.5, M_VOID_FLESH, 2)
        for tx, ty in ((-9.5, -13.0), (-1.5, -10.0), (8.5, -14.0)):
            sf.sculpt_ellipsoid(tuple(sp(s * tx, ty, 0.0)), (5.6, 6.4, 5.2), M_VOID_FLESH, 3)

        # Fractured jagged Radius & Ulna protruding cleanly out of stump
        _sculpt_xray_bone_segment(sb, sp(s * 5.8, -50.0, 0.0), sp(s * 7.2, -17.0, 0.0), 3.4, 3.0, 4.6, 10)
        _sculpt_xray_bone_segment(sb, sp(s * -7.8, -50.0, 0.0), sp(s * -8.6, -20.5, 0.0), 2.7, 2.3, 3.6, 11)
        sb.add_spline_tube([tuple(sp(s * 7.8, -16.5, 0.0)), tuple(sp(s * 11.8, -6.5, 1.5))], [2.4, 0.35], None, mat_id=M_SKEL_BONE, part_id=12, n_rings=5, n_sides=6)
        sb.add_spline_tube([tuple(sp(s * -9.0, -20.0, 0.0)), tuple(sp(s * -12.0, -9.5, 1.5))], [2.0, 0.35], None, mat_id=M_SKEL_BONE, part_id=13, n_rings=5, n_sides=6)

        # Bleeding dimensional rift tear above severed carpal socket
        sm.sculpt_ellipsoid(tuple(sp(0.0, -4.0, 0.0)), (13.0, 12.5, 11.0), role_emi, 15)
        sm.sculpt_ellipsoid(tuple(sp(0.0, -4.0, 4.5)), (7.2, 7.2, 6.5), M_OBSIDIAN, 16)
        sm.sculpt_ellipsoid(tuple(sp(0.0, -4.0, 0.0)), (4.0, 4.4, 4.0), M_EMI_WHITEHOT, 17)

        # Orbiting shattered carpal & phalanx bone shards
        shards = [
            (-22.0, 14.0, 2.0, -17.0, 22.0, 3.0, 2.5, 2.0, 2.4),
            (21.0, 16.0, -2.0, 27.0, 27.0, -1.0, 2.4, 1.9, 2.2),
            (-4.0, 28.0, 2.0, -2.0, 41.0, 3.0, 2.7, 2.1, 2.4),
            (13.0, 33.0, -2.0, 18.0, 43.0, -1.0, 2.1, 1.7, 2.0),
        ]
        for idx_sh, (ax, ay, az, bx, by, bz, r0, rs, r1) in enumerate(shards):
            pA, pB = sp(s * ax, ay, az), sp(s * bx, by, bz)
            sf.sculpt_capsule(tuple(pA), tuple(pB), r0 + 2.0, r1 + 2.0, M_VOID_FLESH, 20 + idx_sh)
            _sculpt_xray_bone_segment(sb, pA, pB, r0, rs, r1, 30 + idx_sh)

        if role == "hand_ll":
            _add_ring_tube(sm, tuple(sp(0.0, -32.0, 0.0)), 17.5, 2.8, 2.2, M_IRON, 40, rot_mat=R_st @ rot_x(82.0), segs=16, arc_start=0.4, arc_span=4.4)
            _add_ring_tube(sm, tuple(sp(s * -25.0, -38.0, 0.0)), 4.8, 1.5, 1.2, M_EMI_VIOLET, 41, rot_mat=R_st @ rot_y(35.0), segs=10)
        elif role == "hand_lr":
            _add_curving_scythe_blade(sm, tuple(sp(s * -18.0, -40.0, 0.0)), tuple(sp(s * -32.0, -28.0, 1.5)), tuple(sp(s * -38.0, -14.0, 1.0)), 3.6, 4.4, 1.4, M_OBSIDIAN, M_EMI_CRIMSON, M_GOLD, 40)
        elif role == "hand_ul":
            _add_ring_tube(sm, tuple(sp(0.0, -14.0, 0.0)), 27.0, 1.9, 1.4, M_GOLD, 40, rot_mat=R_st @ rot_x(58.0), segs=14, arc_start=0.5, arc_span=2.8)
        else:
            sm.add_toothed_gear_ring(tuple(sp(s * 18.0, -14.0, 0.0)), 10.5, 14.0, 1.7, 8, 2, M_GOLD, 40, rot_mat=R_st, phase_rad=0.4)

        meta = {
            "is_severed": True, "is_spell": False, "strike_impact": 0.0, "ph": 5.2,
            "palm_c": sp(0.0, -4.0, 0.0), "R_h": R_st, "tips": [],
            "spark_c1": spark_c1, "spark_c2": spark_c2, "eye_iris_rgb": eye_iris_rgb, "role": role,
        }
        return sf, sb, sm, meta

    # ------------------------------------------------------------------
    # COLS 0..14: FULL 3D ARTICULATED ANATOMICAL X-RAY SKELETAL VOID HAND
    # ------------------------------------------------------------------
    f_curls = [0.0, 0.0, 0.0, 0.0, 0.0]
    splay_mult = 1.0
    hand_shift_y = 0.0
    rot_x_deg = 0.0
    rot_z_deg = 0.0
    strike_impact = 0.0
    spell_pulse = 0.0
    is_spell = False

    if col <= 4:
        # Cols 0..4: 5-frame fluid 5-finger phalangeal wave & wrist hover
        ph = (col / 5.0) * math.tau
        w_sin, w_cos = math.sin(ph), math.cos(ph)
        rot_z_deg = s * (-4.0 + w_sin * 5.0)
        rot_x_deg = 3.5 + w_cos * 4.5
        hand_shift_y = w_cos * 2.0
        splay_mult = 0.96 + 0.07 * w_sin
        for fi in range(5):
            wv = 0.5 + 0.5 * math.sin(ph - fi * 0.80)
            f_curls[fi] = 0.06 + 0.42 * (wv ** 1.2)
    elif col <= 7:
        # Cols 5..7: 3-frame wide splayed pullback anticipation / windup
        u_w = (col - 4) / 3.0  # 0.33, 0.67, 1.0
        ph = 0.8 + col * 0.45
        rot_x_deg = -15.0 * u_w
        rot_z_deg = s * (-12.0 * u_w)
        hand_shift_y = 4.2 * u_w
        splay_mult = 1.04 + 0.14 * u_w
        f_curls = [0.03, 0.01, 0.0, 0.02, 0.05]
    elif col <= 11:
        # Cols 8..11: 8=talon grasp, 9..10=forceful fist/claw slam impact, 11=recoil
        ph = 2.0 + (col - 8) * 0.75
        if col == 8:
            rot_x_deg = 12.0
            rot_z_deg = s * 5.0
            hand_shift_y = -1.5
            splay_mult = 0.88
            f_curls = [0.68, 0.72, 0.76, 0.72, 0.58]
        elif col in (9, 10):
            u_s = 0.0 if col == 9 else 0.55
            rot_x_deg = 20.0 - 4.0 * u_s
            rot_z_deg = s * (8.0 - 3.5 * u_s)
            hand_shift_y = -2.2 + 1.2 * u_s
            splay_mult = 0.76 + 0.06 * u_s
            c_f = 1.08 - 0.10 * u_s
            f_curls = [c_f * 0.95, c_f * 1.02, c_f * 1.06, c_f * 1.00, c_f * 0.84]
            strike_impact = 1.0 if col == 9 else 0.65
        else:
            rot_x_deg = 8.0
            rot_z_deg = s * 2.0
            hand_shift_y = -1.5
            splay_mult = 0.96
            f_curls = [0.34, 0.32, 0.30, 0.32, 0.25]
    else:
        # Cols 12..14: 3-frame iconic upright splayed X-ray open-palm spellcast / beam pulse (Image 2!)
        is_spell = True
        u_sp = (col - 12) / 2.0  # 0.0, 0.5, 1.0
        ph = 3.8 + u_sp * 2.2
        spell_pulse = 0.65 + 0.35 * math.sin(u_sp * math.pi)
        rot_x_deg = -2.5 + math.sin(u_sp * math.pi) * 3.0
        rot_z_deg = s * (math.sin(u_sp * math.pi) * 2.0)
        hand_shift_y = math.sin(u_sp * math.pi) * 1.6
        splay_mult = 1.02 + 0.05 * spell_pulse
        f_curls = [0.04, 0.02, 0.02, 0.03, 0.05]

    R_h = rot_z(rot_z_deg) @ rot_x(rot_x_deg)

    def hp(x: float, y: float, z: float) -> np.ndarray:
        return R_h @ np.array([x, y + hand_shift_y, z], dtype=np.float32)

    # ------------------------------------------------------------------
    # 1. TRUE 3D VOID-FLESH SILHOUETTE ENVELOPE (sf -> M_VOID_FLESH)
    # ------------------------------------------------------------------
    sf.sculpt_ellipsoid(tuple(hp(s * -0.4, -41.5, 0.0)), (14.2, 16.5, 6.2), M_VOID_FLESH, 1, local_rot=R_h)
    sf.sculpt_capsule(tuple(hp(s * -7.8, -53.5, 0.0)), tuple(hp(s * -7.8, -31.0, 0.0)), 5.5, 6.2, M_VOID_FLESH, 1)
    sf.sculpt_capsule(tuple(hp(s * 6.4, -53.5, 0.0)), tuple(hp(s * 6.8, -31.0, 0.0)), 6.6, 7.4, M_VOID_FLESH, 1)
    # Wrist, Palm & Thenar Thumb-Webbing
    sf.sculpt_ellipsoid(tuple(hp(s * 0.4, -20.5, 0.0)), (17.0, 10.5, 5.8), M_VOID_FLESH, 2, local_rot=R_h)
    sf.sculpt_ellipsoid(tuple(hp(s * -3.0, -2.5, 0.0)), (21.5, 19.0, 5.4), M_VOID_FLESH, 2, local_rot=R_h)
    sf.sculpt_ellipsoid(tuple(hp(s * 15.0, -7.5, 0.0)), (11.8, 11.2, 5.0), M_VOID_FLESH, 2, local_rot=R_h @ rot_z(s * -24.0))

    # ------------------------------------------------------------------
    # 2. TRUE 3D ANATOMICAL SKELETON (sb -> M_SKEL_BONE, centered z = 0!)
    #    Twin Radius/Ulna + 8 Carpal Pebbles + 5 Metacarpals + 14 Phalanges
    # ------------------------------------------------------------------
    # Radius (thick flared distal head on thumb side s * +6.4)
    _sculpt_xray_bone_segment(sb, hp(s * 5.8, -52.5, 0.0), hp(s * 6.7, -32.2, 0.0), 3.3, 2.8, 4.6, 10)
    sb.sculpt_ellipsoid(tuple(hp(s * 6.1, -31.8, 0.0)), (5.6, 3.6, 3.3), M_SKEL_BONE, 10, local_rot=R_h)
    # Ulna (slimmer shaft on pinky side s * -8.0 with styloid knob)
    _sculpt_xray_bone_segment(sb, hp(s * -8.0, -52.5, 0.0), hp(s * -8.0, -32.6, 0.0), 2.5, 2.0, 3.3, 11)
    sb.sculpt_ellipsoid(tuple(hp(s * -8.1, -32.2, 0.0)), (3.6, 2.8, 2.8), M_SKEL_BONE, 11, local_rot=R_h)

    # 8 Distinct Carpal Wrist Pebbles (2 interlocking rows x 4!)
    carpals = [
        (-9.8, -25.4, 3.0, 2.5), (-3.1, -26.1, 3.3, 2.6), (3.6, -25.8, 3.4, 2.7), (9.8, -24.6, 3.0, 2.5),
        (-10.2, -19.0, 3.1, 2.7), (-3.0, -18.7, 3.4, 2.9), (4.1, -19.0, 3.1, 2.7), (10.6, -17.9, 3.2, 2.8),
    ]
    for ci, (cx_c, cy_c, rx_c, ry_c) in enumerate(carpals):
        sb.sculpt_ellipsoid(
            tuple(hp(s * cx_c, cy_c, 0.0)), (rx_c, ry_c, 2.8), M_SKEL_BONE, 20 + ci,
            local_rot=R_h @ rot_z(s * (ci % 3 - 1) * 10.0),
        )

    # 5 Fanning Metacarpals + 5 Articulated Fingers (Thumb: 2 phalanges; Others: 3 phalanges!)
    finger_defs = [
        (-12.0, -13.6, -19.6, 7.0, -16.5, (11.5, 8.8, 7.8), 1.9, 1.75),   # Pinky
        (-6.5, -13.9, -10.4, 10.7, -4.5, (14.4, 11.0, 9.0), 2.0, 1.9),    # Ring
        (-0.4, -13.6, -0.6, 12.2, 0.5, (15.8, 12.0, 9.8), 2.15, 2.0),     # Middle
        (6.0, -13.6, 9.0, 10.5, 6.5, (14.4, 11.0, 9.0), 2.1, 1.95),       # Index
        (13.0, -15.5, 24.8, -4.0, 38.5, (12.2, 10.0), 2.3, 2.0),          # Thumb (2 phalanges)
    ]

    mcp_world_pts: list[np.ndarray] = []
    pip_world_pts: list[np.ndarray] = []
    tip_world_pts: list[np.ndarray] = []
    tip_dirs_world: list[np.ndarray] = []

    for fi, (bx, by, mx, my, sp_deg, ph_lens, r_mc, r_ph) in enumerate(finger_defs):
        mc_p0 = hp(s * bx, by, 0.0)
        mc_p1 = hp(s * mx, my, 0.0)
        mcp_world_pts.append(mc_p1)
        sf.sculpt_capsule(tuple(mc_p0), tuple(mc_p1), r_mc + 2.6, r_mc + 2.7, M_VOID_FLESH, 3)
        _sculpt_xray_bone_segment(sb, mc_p0, mc_p1, r_mc * 1.15, r_mc * 0.80, r_mc * 1.35, 30 + fi, inset_frac=1.65)

        curl = f_curls[fi]
        ang_xy = math.radians(sp_deg * splay_mult)
        ux_base, uy_base = s * math.sin(ang_xy), math.cos(ang_xy)

        cur_local = np.array([s * mx, my, 0.0], dtype=np.float32)
        cum_pitch = 0.0
        joint_locals: list[np.ndarray] = [cur_local.copy()]
        seg_curls = (0.68, 0.92, 0.85) if len(ph_lens) == 3 else (0.52, 0.78)
        for si, plen in enumerate(ph_lens):
            cum_pitch += curl * seg_curls[si] * 1.12
            step_v = np.array([ux_base * plen * math.cos(cum_pitch), uy_base * plen * math.cos(cum_pitch), plen * math.sin(cum_pitch) * 0.65], dtype=np.float32)
            cur_local = cur_local + step_v
            joint_locals.append(cur_local.copy())

        # Void-flesh finger tube (wraps 360° around every finger!)
        for si in range(len(ph_lens)):
            ja, jb = joint_locals[si], joint_locals[si + 1]
            r_b = r_ph * (1.0 - 0.14 * si)
            r_f = r_b + 2.35
            fa = hp(float(ja[0]), float(ja[1]), float(ja[2]))
            fb = hp(float(jb[0]), float(jb[1]), float(jb[2]))
            sf.sculpt_capsule(tuple(fa), tuple(fb), r_f * 1.02, r_f * (0.94 if si < len(ph_lens) - 1 else 0.86), M_VOID_FLESH, 4 + fi)
            # Articulated phalanx bone with crisp dark-navy joint gaps!
            is_distal = si == len(ph_lens) - 1
            _sculpt_xray_bone_segment(
                sb, fa, fb,
                r_base=r_b * 1.22, r_shaft=r_b * 0.78,
                r_head=r_b * (0.84 if is_distal else 1.18),
                part_id=40 + fi * 4 + si, inset_frac=1.60,
            )

        pip_loc, tip_loc, prev_loc = joint_locals[1], joint_locals[-1], joint_locals[-2]
        pip_world_pts.append(hp(float(pip_loc[0]), float(pip_loc[1]), float(pip_loc[2])))
        tip_w = hp(float(tip_loc[0]), float(tip_loc[1]), float(tip_loc[2]))
        prev_w = hp(float(prev_loc[0]), float(prev_loc[1]), float(prev_loc[2]))
        tip_world_pts.append(tip_w)
        t_dir = tip_w - prev_w
        tip_dirs_world.append(t_dir / max(1e-5, float(np.linalg.norm(t_dir))))

    # ------------------------------------------------------------------
    # 3. TRUE 3D ROLE-SPECIFIC VISUAL MODS (sm -> wraps 360° around hand!)
    # ------------------------------------------------------------------
    palm_front = hp(s * -1.5, -2.5, 5.4)  # Front palmar face (+Z) — naturally occluded on BACK 180°!
    palm_mid = hp(s * -1.5, -2.5, 0.0)

    if role == "hand_ll":
        # Tả Hạ Thủ Xiềng Xích: Violet runic manacle cuff, dangling chains, dorsal knuckle runes & Palm Eye!
        cuff_c = hp(s * -0.4, -32.0, 0.0)
        _add_ring_tube(sm, tuple(cuff_c), 17.5, 3.0, 2.3, M_IRON, 70, rot_mat=R_h @ rot_x(90.0), segs=20)
        _add_ring_tube(sm, tuple(cuff_c), 19.0, 1.45, 1.25, M_EMI_VIOLET, 71, rot_mat=R_h @ rot_x(90.0), segs=20)
        for cx_s in (-17.5, 17.5):
            sm.sculpt_ellipsoid(tuple(hp(s * cx_s, -32.0, 0.0)), (3.3, 4.0, 3.3), M_GOLD, 72, local_rot=R_h)
        # Hanging forged chain links off outer & inner wrist (safely framed >= 6px margin across all 24 views!)
        for ci in range(4):
            sway = math.sin(ph + ci * 0.65) * (1.5 + ci * 0.4)
            _add_ring_tube(
                sm, tuple(hp(s * (-20.5 - ci * 6.2) + sway, -29.0 - ci * 3.0, math.sin(ci) * 1.8)),
                4.1, 1.35, 1.05, M_EMI_VIOLET if (ci % 2 == 1 or is_spell or strike_impact > 0.3) else M_IRON,
                74 + ci, rot_mat=R_h @ rot_y(45.0 if ci % 2 == 0 else -45.0), segs=12,
            )
        for ci in range(2):
            sway = math.sin(ph + 1.5 + ci) * 1.3
            _add_ring_tube(
                sm, tuple(hp(s * (20.5 + ci * 6.0) + sway, -30.5 - ci * 3.2, -1.2)),
                3.8, 1.25, 1.0, M_GOLD if ci == 0 else M_EMI_VIOLET, 79 + ci,
                rot_mat=R_h @ rot_y(-45.0 if ci == 0 else 45.0), segs=10,
            )
        # Glowing violet knuckle runes on dorsal & palmar knuckles
        for fi in range(4):
            for z_k in (-4.8, 4.8):
                kp = mcp_world_pts[fi] + R_h @ np.array([0.0, 0.0, z_k], dtype=np.float32)
                sm.sculpt_ellipsoid(tuple(kp), (2.1, 2.4, 1.5), M_EMI_VIOLET, 82 + fi)
        # Violet Shackle-Seal Eye embedded cleanly on palmar face (+Z)
        _add_ring_tube(sm, tuple(palm_front), 8.2, 1.7, 1.35, M_GOLD, 86, rot_mat=R_h, segs=16)
        sm.sculpt_ellipsoid(tuple(palm_front + R_h @ np.array([0.0, 0.0, 0.8], dtype=np.float32)), (6.6, 7.2 + spell_pulse * 1.0, 2.8), M_EMI_VIOLET, 87, local_rot=R_h)

    elif role == "hand_lr":
        # Hữu Hạ Thủ Lưỡi Hái: 5 curved crimson-obsidian spatial scythe talons, serrated ulna fin & Rift Eye!
        talon_lens = (10.5, 11.8, 12.2, 11.5, 10.8)
        for fi in range(5):
            tp_w, td = tip_world_pts[fi], tip_dirs_world[fi]
            tl = talon_lens[fi] * (1.06 if (col in (8, 9, 10)) else 0.96)
            in_hook = R_h @ np.array([s * 0.42 if fi < 4 else -s * 0.28, -0.18, 0.28], dtype=np.float32)
            p_m = tp_w + td * (tl * 0.55) + in_hook * (tl * 0.25)
            p_e = tp_w + td * (tl * 0.92) + in_hook * (tl * 0.65)
            if p_e[1] > 60.5:
                p_e[1] = 60.5
                p_m[1] = min(p_m[1], 57.5)
            _add_curving_scythe_blade(
                sm, tuple(tp_w), tuple(p_m), tuple(p_e),
                width_base=2.2, width_peak=2.8, thickness=1.0,
                mat_blade=M_CRIMSON if (strike_impact > 0.3 or is_spell) else M_OBSIDIAN,
                mat_fuller=M_EMI_CRIMSON, mat_mount=M_GOLD, part_id=70 + fi,
            )
        # Serrated crimson rift blade-fin along outer ulna (pinky side forearm!)
        sm.add_spline_tube(
            [tuple(hp(s * -14.2, -52.0, 0.0)), tuple(hp(s * -17.5, -37.0, 0.0)), tuple(hp(s * -16.5, -23.0, 0.0))],
            [2.0, 2.5, 1.8], None, mat_id=M_GOLD, part_id=76, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=7, n_sides=7,
        )
        fin_teeth = [
            ((-15.5, -25.0), (-27.5, -22.0), (-34.5, -29.0), 2.7, 3.6),
            ((-16.8, -36.0), (-30.0, -34.5), (-37.5, -41.5), 3.0, 4.0),
            ((-14.8, -44.5), (-26.0, -45.0), (-32.5, -50.0), 2.5, 3.3),
        ]
        for ti, ((rx, ry), (mxf, myf), (txf, tyf), wb, wp) in enumerate(fin_teeth):
            _add_curving_scythe_blade(
                sm, tuple(hp(s * rx, ry, 0.0)), tuple(hp(s * mxf, myf, 0.8)), tuple(hp(s * txf, tyf, 0.4)),
                wb, wp, 1.1, M_OBSIDIAN, M_EMI_CRIMSON, M_GOLD, 78 + ti,
            )
        # Crimson Slitted Rift Eye burning on palm (+Z)
        _add_ring_tube(sm, tuple(palm_front), 8.6, 1.75, 1.35, M_GOLD, 85, rot_mat=R_h, segs=16)
        sm.sculpt_ellipsoid(tuple(palm_front + R_h @ np.array([0.0, 0.0, 0.8], dtype=np.float32)), (7.2, 7.8 + spell_pulse * 1.1, 3.0), M_EMI_CRIMSON, 87, local_rot=R_h)

    elif role == "hand_ul":
        # Tả Thượng Thủ Ác Mộng: Orbiting emerald-cyan censer rings, bone wrist spikes & ectoplasm wisps!
        R_c1 = R_h @ rot_x(64.0) @ rot_y(16.0) @ rot_z(math.degrees(ph))
        R_c2 = R_h @ rot_x(-56.0) @ rot_y(-18.0) @ rot_z(math.degrees(-ph))
        c_cen = hp(s * -0.8, -26.5, 0.0)
        _add_ring_tube(sm, tuple(c_cen), 29.0, 1.85, 1.4, M_GOLD, 70, rot_mat=R_c1, segs=20)
        _add_ring_tube(sm, tuple(c_cen), 26.2, 1.25, 1.0, M_EMI_EMERALD, 71, rot_mat=R_c1, segs=18, arc_start=ph, arc_span=4.6)
        _add_ring_tube(sm, tuple(hp(s * -1.5, -18.0, 0.0)), 27.5, 1.25, 1.0, M_EMI_CYAN, 72, rot_mat=R_c2, segs=16, arc_start=-ph, arc_span=4.0)
        for oi in range(3):
            oa = ph + oi * math.tau / 3.0
            op = c_cen + R_c1 @ np.array([math.cos(oa) * 29.2, math.sin(oa) * 29.2, 0.0], dtype=np.float32)
            sm.sculpt_ellipsoid(tuple(op), (3.4, 4.0, 3.2), M_EMI_EMERALD if oi != 1 else M_EMI_CYAN, 74 + oi)
        # Cursed bone spikes erupting around wrist & dorsal knuckles
        wrist_spikes = [
            ((-13.5, -30.0), (-26.0, -25.0), (-34.5, -17.5)),
            ((-14.0, -40.5), (-26.0, -39.0), (-33.5, -34.5)),
            ((13.5, -31.5), (23.5, -28.0), (31.5, -23.0)),
        ]
        for si, (p0_s, pm_s, pt_s) in enumerate(wrist_spikes):
            sm.add_spline_tube(
                [tuple(hp(s * p0_s[0], p0_s[1], 0.0)), tuple(hp(s * pm_s[0], pm_s[1], 0.8)), tuple(hp(s * pt_s[0], pt_s[1], 0.0))],
                [2.6, 1.5, 0.3], None, mat_id=M_BONE, part_id=78 + si, relief=sc.RELIEF_BONE_VEIN, n_rings=6, n_sides=7,
            )
        for ki in (0, 1):
            kp0 = mcp_world_pts[ki] + R_h @ np.array([0.0, 0.0, -4.0], dtype=np.float32)
            kp1 = kp0 + R_h @ np.array([s * (-7.5 + ki * 1.5), 3.0, -5.5], dtype=np.float32)
            sm.add_spline_tube([tuple(kp0), tuple(kp1)], [1.9, 0.3], None, mat_id=M_BONE, part_id=82 + ki, n_rings=5, n_sides=6)
        # Emerald palm dread-eye + rising ghostly teal/emerald ectoplasm wisps!
        sm.sculpt_ellipsoid(tuple(palm_front + R_h @ np.array([0.0, 0.0, 0.6], dtype=np.float32)), (6.8, 7.2 + spell_pulse * 1.1, 2.8), M_EMI_EMERALD, 87, local_rot=R_h)
        for wi, wx0 in enumerate((-9.5, 0.0, 9.5)):
            wob = math.sin(ph + wi * 1.6) * 3.4
            w_h = 20.0 + (7.5 if (is_spell or strike_impact > 0.3) else 0.0)
            p_w0 = hp(s * wx0, -2.0, 5.2)
            p_w1 = hp(s * wx0 + wob, 9.0 + w_h * 0.45, 6.4)
            p_w2 = hp(s * wx0 - wob * 0.7, 12.0 + w_h, 5.4)
            p_w2[1] = min(p_w2[1], 59.0)
            sm.add_spline_tube(
                [tuple(p_w0), tuple(p_w1), tuple(p_w2)], [1.9, 1.3, 0.3], None,
                mat_id=M_EMI_EMERALD if wi % 2 == 0 else M_EMI_CYAN, part_id=88 + wi, n_rings=6, n_sides=6,
            )

    else:
        # Hữu Thượng Thủ Thời Không: Gold-cyan Chrono-Astrolabe gear halo & ice-cyan phalanx rings!
        R_g1 = R_h @ rot_z(math.degrees(ph * 0.5))
        R_g2 = R_h @ rot_x(54.0) @ rot_y(-16.0) @ rot_z(math.degrees(-ph))
        # Outer 3D tilted golden orbital astrolabe halo wrapping around wrist & palm!
        _add_ring_tube(sm, tuple(hp(s * -0.8, -6.0, 0.0)), 32.5, 1.75, 1.3, M_GOLD, 70, rot_mat=R_g2, segs=22)
        _add_ring_tube(sm, tuple(hp(s * -0.8, -6.0, 0.0)), 29.2, 1.15, 0.9, M_EMI_CYAN, 71, rot_mat=R_g2, segs=18, arc_start=ph, arc_span=4.4)
        # Dual front/back toothed golden clockwork gear halo framing the metacarpals
        sm.add_toothed_gear_ring(tuple(palm_front), 10.8, 14.8, 1.6, 12, 0, M_GOLD, 72, rot_mat=R_g1, phase_rad=ph * 0.5)
        sm.add_toothed_gear_ring(tuple(hp(s * -1.5, -2.5, -5.4)), 10.8, 14.8, 1.5, 12, 0, M_GOLD, 73, rot_mat=R_g1, phase_rad=-ph * 0.5)
        # Central ice-cyan Chrono-Dial Eye on palm (+Z)
        sm.sculpt_ellipsoid(tuple(palm_front + R_h @ np.array([0.0, 0.0, 0.8], dtype=np.float32)), (5.8, 6.2 + spell_pulse * 1.0, 2.6), M_EMI_CYAN, 87, local_rot=R_h)
        # Glowing ice-cyan energy rings encircling all 5 finger PIP joints in 3D!
        for fi in range(5):
            jp = pip_world_pts[fi]
            jr = 4.4 if fi in (1, 2, 3) else 3.9
            R_jr = R_h @ rot_x(78.0) @ rot_z(math.degrees(ph + fi * 0.8))
            _add_ring_tube(sm, tuple(jp), jr, 1.05, 0.88, M_EMI_CYAN if (fi % 2 == 0 or is_spell) else M_CHRONO_ICE, 78 + fi, rot_mat=R_jr, segs=12)
        _add_ring_tube(sm, tuple(hp(s * -0.4, -31.5, 0.0)), 17.0, 2.1, 1.6, M_GOLD, 84, rot_mat=R_h @ rot_x(86.0), segs=18)

    meta = {
        "is_severed": False, "is_spell": is_spell, "strike_impact": strike_impact, "spell_pulse": spell_pulse,
        "ph": ph, "palm_c": palm_front, "palm_mid": palm_mid, "R_h": R_h, "tips": tip_world_pts,
        "spark_c1": spark_c1, "spark_c2": spark_c2, "eye_iris_rgb": eye_iris_rgb, "role": role,
    }
    return sf, sb, sm, meta


def _bake_hand_cols(
    role: str,
    col_start: int,
    col_end: int,
    ramps: dict,
    emi_mats: dict,
    spec_mats: set[int],
) -> tuple[str, int, Image.Image, Image.Image, Image.Image]:
    """Parallel column-chunk worker for 16x24 (144x144) Role-Modded X-Ray Skeletal Void Hand."""
    fw = fh = 144
    n_cols = col_end - col_start
    alb_c = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))
    nrm_c = Image.new("RGBA", (fw * n_cols, fh * 24), (128, 128, 255, 0))
    emi_c = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))

    for ci_loc, col in enumerate(range(col_start, col_end)):
        sf, sb, sm, meta = _build_xray_hand_scenes(role, col)
        R_h = meta["R_h"]
        palm_c = meta["palm_c"]
        sp1, sp2 = meta["spark_c1"], meta["spark_c2"]
        eye_rgb = meta["eye_iris_rgb"]

        for row_idx, yaw_deg, pitch_deg in VIEWS_24:
            buf = sc.SculptBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=71.5)
            buf.set_camera_yaw(yaw_deg)
            _render_xray_3pass(buf, sf, sb, sm)

            # Check if front palmar eye is facing camera
            fwd_cam = buf.to_cam(R_h @ np.array([0.0, 0.0, 1.0], dtype=np.float32))
            show_palm_slit = float(fwd_cam[2]) > 0.12

            def _hand_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _m=meta, _slit=show_palm_slit) -> None:
                _paint_xray_bone_inner_ink(albedo, emissive, rb)
                if _m["is_severed"]:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, tuple(_m["palm_c"]), sp1, sp2, rays=8, radius_px=38, phase=_m["ph"], thickness=2)
                    return
                if _slit:
                    ecx, ecy, _ = sc.project_to_px(rb, tuple(palm_c + R_h @ np.array([0.0, 0.0, 2.2], dtype=np.float32)))
                    slit_h = 5 if not _m["is_spell"] else 6
                    for dy in range(-slit_h - 1, slit_h + 2):
                        for dx in range(-1, 2):
                            xx, yy = ecx + dx, ecy + dy
                            if 5 <= xx < rb.w - 5 and 5 <= yy < rb.h - 5 and rb.part[yy, xx] == 87:
                                if dx == 0 and abs(dy) <= slit_h - 1:
                                    if _m["role"] == "hand_ur" or _m["is_spell"]:
                                        albedo[yy, xx] = (255, 252, 242, 255)
                                        emissive[yy, xx] = (255, 252, 242, 255)
                                    else:
                                        albedo[yy, xx] = (10, 6, 22, 255)
                                        emissive[yy, xx] = (0, 0, 0, 0)
                                elif abs(dy) <= slit_h:
                                    albedo[yy, xx] = (*eye_rgb, 255)
                                    emissive[yy, xx] = (*eye_rgb, 255)
                if _m["strike_impact"] > 0.25:
                    _paint_pixel_crack_sparks(
                        albedo, emissive, rb, tuple(_m["palm_mid"]),
                        sp1, sp2, rays=8, radius_px=int(round(24 + _m["strike_impact"] * 12)), phase=_m["ph"], thickness=2,
                    )
                elif _m["is_spell"]:
                    _paint_pixel_crack_sparks(
                        albedo, emissive, rb, tuple(palm_c),
                        sp1, sp2, rays=6, radius_px=int(round(14 + _m["spell_pulse"] * 8)), phase=_m["ph"], thickness=1,
                    )
                    for tp_w in _m["tips"]:
                        fx, fy, _ = sc.project_to_px(rb, tuple(tp_w))
                        if 5 <= fx < rb.w - 6 and 5 <= fy < rb.h - 6:
                            albedo[fy - 1 : fy + 1, fx - 1 : fx + 1] = (*sp2, 255)
                            emissive[fy - 1 : fy + 1, fx - 1 : fx + 1] = (*sp2, 255)

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=(7, 10, 24), post_paint_fn=_hand_post,
            )
            alb_c.paste(a, (ci_loc * fw, row_idx * fh))
            nrm_c.paste(n, (ci_loc * fw, row_idx * fh))
            emi_c.paste(e, (ci_loc * fw, row_idx * fh))

    return f"hand_chunk:{role}", col_start, alb_c, nrm_c, emi_c


# ==============================================================================
# 1C. 4 SEPARATE 24-VIEW INVINCIBLE POSSESSED HAND WRAITHS
#     nihilus_hand_wraith_{0,1,2,3} — EACH 8 cols x 24 rows of 80x80 (640x1920)
#     Cols 0..4: fast 3D predatory flight + trailing ghostly severed spine-tail wave
#     Cols 5..7: open-palm X-ray skeletal spell-fire & recoil
# ==============================================================================
def _build_hand_wraith_scenes(wraith_idx: int, col: int) -> tuple[sc.SculptScene, sc.SculptScene, sc.SculptScene, dict]:
    sf, sb, sm = sc.SculptScene(), sc.SculptScene(), sc.SculptScene()
    row_cfg = [
        (1.0, M_EMI_VIOLET, (196, 46, 255), (240, 192, 255), (218, 72, 255)),      # 0: Violet Shackle
        (-1.0, M_EMI_CRIMSON, (255, 36, 98), (255, 224, 182), (255, 42, 98)),      # 1: Crimson Scythe
        (1.0, M_EMI_EMERALD, (38, 228, 146), (178, 255, 232), (44, 242, 168)),     # 2: Emerald Nightmare
        (-1.0, M_EMI_CYAN, (42, 222, 248), (255, 226, 138), (68, 238, 255)),       # 3: Gold-Cyan Chrono
    ]
    s, role_emi, sp1, sp2, eye_rgb = row_cfg[wraith_idx]

    is_flight = col <= 4
    is_charge = col == 5
    is_fire = col in (6, 7)
    ph = (col / 5.0) * math.tau if is_flight else (2.4 + (col - 5) * 1.1)
    w_sin, w_cos = math.sin(ph), math.cos(ph)

    bank_z = s * (w_sin * 11.0 if is_flight else (3.5 if is_charge else -5.5))
    pitch_x = (12.0 + w_cos * 5.0) if is_flight else (-8.0 if is_charge else 8.0)
    bob_y = 2.0 + (w_sin * 2.0 if is_flight else (2.5 if is_charge else 0.5))
    R_w = rot_z(bank_z) @ rot_x(pitch_x)

    def wp(x: float, y: float, z: float) -> np.ndarray:
        return R_w @ np.array([x, y + bob_y, z], dtype=np.float32)

    # 1) Trailing ghostly severed spine-tail waving in 3D behind/below carpal wrist!
    tail_pts = [
        tuple(wp(0.0, -7.0, 0.0)),
        tuple(wp(math.sin(ph) * 4.5, -14.5, -2.5)),
        tuple(wp(math.sin(ph - 1.1) * 6.8, -22.5, -5.0)),
        tuple(wp(math.sin(ph - 2.0) * 6.0, -29.0, -7.0)),
    ]
    sf.add_spline_tube(tail_pts, [4.5, 3.2, 1.9, 0.45], None, mat_id=M_VOID_FLESH, part_id=1, n_rings=8, n_sides=7)
    sm.add_spline_tube(tail_pts, [1.8, 1.2, 0.7, 0.25], None, mat_id=role_emi, part_id=2, n_rings=7, n_sides=6)
    for vi in range(3):
        vy = -10.5 - vi * 5.2
        vx = math.sin(ph - vi * 0.55) * (2.0 + vi * 1.5)
        vz = -1.2 - vi * 1.6
        sb.sculpt_ellipsoid(tuple(wp(vx, vy, vz)), (2.2 - vi * 0.25, 1.5, 1.5), M_SKEL_BONE, 4 + vi, local_rot=R_w)

    # 2) Compact 3D X-Ray Skeletal Void Palm & 5 Spread Fingers
    sf.sculpt_ellipsoid(tuple(wp(s * -0.8, 1.5, 0.0)), (10.8, 9.8, 4.2), M_VOID_FLESH, 10, local_rot=R_w)
    sf.sculpt_ellipsoid(tuple(wp(s * 6.4, -1.6, 0.0)), (5.8, 5.8, 3.8), M_VOID_FLESH, 10, local_rot=R_w)
    for ci, cx_c in enumerate((-4.8, 0.0, 4.8)):
        sb.sculpt_ellipsoid(tuple(wp(s * cx_c, -6.5, 0.0)), (1.9, 1.6, 1.6), M_SKEL_BONE, 12 + ci, local_rot=R_w)

    w_fings = [
        (-6.4, -3.5, -10.8, 6.0, -24.0, 11.5),
        (-3.2, -3.5, -5.4, 8.4, -8.0, 14.2),
        (0.0, -3.5, 0.0, 9.2, 0.5, 15.8),
        (3.4, -3.5, 5.4, 8.2, 9.0, 14.2),
        (6.8, -4.8, 12.2, 0.8, 42.0, 11.0),
    ]
    curl_w = 0.06 if is_charge else (0.24 if is_fire else 0.16 + 0.10 * w_sin)
    for fi, (bx, by, mx, my, sp_d, flen) in enumerate(w_fings):
        ar = math.radians(sp_d * (1.14 if is_charge else 1.0))
        ux, uy = s * math.sin(ar), math.cos(ar)
        p_mc0 = wp(s * bx, by, 0.0)
        p_mc1 = wp(s * mx, my, 0.0)
        p_j1 = wp(s * mx + ux * flen * 0.54, my + uy * flen * 0.54, curl_w * 3.0)
        p_j2 = wp(s * mx + ux * flen, my + uy * flen, curl_w * 6.2)
        sf.sculpt_capsule(tuple(p_mc1), tuple(p_j2), 3.1, 2.4, M_VOID_FLESH, 16 + fi)
        _sculpt_xray_bone_segment(sb, p_mc0, p_mc1, 1.2, 0.95, 1.35, 22 + fi, inset_frac=0.8)
        _sculpt_xray_bone_segment(sb, p_mc1, p_j1, 1.3, 0.92, 1.2, 28 + fi * 2, inset_frac=1.05)
        _sculpt_xray_bone_segment(sb, p_j1, p_j2, 1.1, 0.82, 0.9, 29 + fi * 2, inset_frac=1.05)
        if wraith_idx == 1:
            t_tip = wp(s * mx + ux * (flen + 5.0) + s * 1.8, my + uy * (flen + 4.0), 1.2)
            sm.add_spline_tube([tuple(p_j2), tuple(t_tip)], [1.25, 0.22], None, mat_id=M_EMI_CRIMSON, part_id=42 + fi, n_rings=5, n_sides=6)

    # 3) Role-specific 3D accents & glaring Palm Eye (+Z face)
    palm_front = wp(s * -0.4, 2.0, 4.4)
    if wraith_idx == 0:
        _add_ring_tube(sm, tuple(wp(0.0, -8.5, 0.0)), 9.2, 1.4, 1.1, M_IRON, 50, rot_mat=R_w @ rot_x(86.0), segs=14)
        _add_ring_tube(sm, tuple(wp(0.0, -8.5, 0.0)), 9.9, 0.85, 0.75, M_EMI_VIOLET, 51, rot_mat=R_w @ rot_x(86.0), segs=14)
    elif wraith_idx == 2:
        for wi, wx in enumerate((-8.0, 8.0)):
            sm.add_spline_tube(
                [tuple(wp(wx, 3.0, 0.0)), tuple(wp(wx + math.sin(ph + wi) * 3.2, 17.5, 1.5))],
                [1.3, 0.25], None, mat_id=M_EMI_CYAN if wi else M_EMI_EMERALD, part_id=50 + wi, n_rings=5, n_sides=6,
            )
    elif wraith_idx == 3:
        sm.add_toothed_gear_ring(tuple(palm_front), 7.8, 10.4, 1.2, 10, 0, M_GOLD, 50, rot_mat=R_w @ rot_z(math.degrees(ph)), phase_rad=ph)
        sm.add_toothed_gear_ring(tuple(wp(s * -0.4, 2.0, -4.4)), 7.8, 10.4, 1.1, 10, 0, M_GOLD, 51, rot_mat=R_w @ rot_z(math.degrees(-ph)), phase_rad=-ph)

    er = 4.9 + (1.0 if (is_charge or is_fire) else 0.0)
    sm.sculpt_ellipsoid(tuple(palm_front), (er, er * 1.08, 2.4), role_emi, 60, local_rot=R_w)

    meta = {
        "palm_front": palm_front, "R_w": R_w, "ph": ph, "is_fire": is_fire, "is_charge": is_charge,
        "sp1": sp1, "sp2": sp2, "eye_rgb": eye_rgb,
    }
    return sf, sb, sm, meta


def _bake_hand_wraith_24(wraith_idx: int, ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    """Bake one complete 24-view Invincible Hand Wraith sheet (8x24 of 80x80 = 640x1920)."""
    fw = fh = 80
    alb_s = Image.new("RGBA", (fw * 8, fh * 24), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 24), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 24), (0, 0, 0, 0))

    for col in range(8):
        sf, sb, sm, meta = _build_hand_wraith_scenes(wraith_idx, col)
        R_w = meta["R_w"]
        pf = meta["palm_front"]

        for row_idx, yaw_deg, pitch_deg in VIEWS_24:
            buf = sc.SculptBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=39.5)
            buf.set_camera_yaw(yaw_deg)
            _render_xray_3pass(buf, sf, sb, sm)

            fwd_cam = buf.to_cam(R_w @ np.array([0.0, 0.0, 1.0], dtype=np.float32))
            show_slit = float(fwd_cam[2]) > 0.12

            def _wraith_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _m=meta, _sl=show_slit) -> None:
                _paint_xray_bone_inner_ink(albedo, emissive, rb)
                if _sl:
                    ecx, ecy, _ = sc.project_to_px(rb, tuple(pf + R_w @ np.array([0.0, 0.0, 1.6], dtype=np.float32)))
                    for dy in range(-4, 5):
                        for dx in range(-1, 2):
                            xx, yy = ecx + dx, ecy + dy
                            if 5 <= xx < rb.w - 5 and 5 <= yy < rb.h - 5 and rb.part[yy, xx] == 60:
                                if dx == 0 and abs(dy) <= 2:
                                    c_sl = (255, 252, 240, 255) if _m["is_fire"] else (10, 6, 22, 255)
                                    albedo[yy, xx] = c_sl
                                    emissive[yy, xx] = c_sl if _m["is_fire"] else (0, 0, 0, 0)
                                elif abs(dy) <= 3:
                                    albedo[yy, xx] = (*_m["eye_rgb"], 255)
                                    emissive[yy, xx] = (*_m["eye_rgb"], 255)
                if _m["is_fire"] or _m["is_charge"]:
                    _paint_pixel_crack_sparks(
                        albedo, emissive, rb, tuple(pf), _m["sp1"], _m["sp2"],
                        rays=6 if _m["is_fire"] else 4, radius_px=18 if _m["is_fire"] else 13, phase=_m["ph"], thickness=1,
                    )

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=(7, 10, 24), post_paint_fn=_wraith_post,
            )
            alb_s.paste(a, (col * fw, row_idx * fh))
            nrm_s.paste(n, (col * fw, row_idx * fh))
            emi_s.paste(e, (col * fw, row_idx * fh))

    return f"nihilus_hand_wraith_{wraith_idx}", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 2. HOODED GRIM-REAPER / LICH SKULL HEAD (16x24 of 144x144 = 2304x3456)
#    Faithful to Image 3 (media_1796664593319_e75e3bc5.png) across ALL 24 Views!
#      - Cols 0..5  : Eerie hovering hooded-skull sway, subtle jaw breathe & cowl billow
#      - Cols 6..8  : Menacing lowered-brow dark charge (windup)
#      - Cols 9..12 : Unhinged jaw Lich Roar / Deathray blast (crimson-gold eye-sparks!)
#      - Cols 13..14: Forward predatory flight lunge
#      - Col  15    : Slumped shattered-cowl collapse pose
# ==============================================================================
def _build_reaper_head_scene(col: int) -> tuple[sc.SculptScene, dict]:
    """Build the True 3D Hooded Grim-Reaper / Lich Skull Head SculptScene ONCE per column (0..15)."""
    scene = sc.SculptScene()

    is_roar = 9 <= col <= 12
    is_windup = 6 <= col <= 8
    is_lunge = col in (13, 14)
    is_collapse = col == 15

    if col <= 5:
        ph = (col / 6.0) * math.tau
        w_sin, w_cos = math.sin(ph), math.cos(ph)
        head_y = w_cos * 1.8
        tilt_x = 3.0 + w_sin * 2.5
        tilt_z = w_sin * 3.2
        jaw_open = 1.5 + max(0.0, w_sin) * 2.5
        cowl_billow = w_sin * 2.2
        roar_lvl = 0.0
    elif is_windup:
        u_w = (col - 5) / 3.0  # 0.33, 0.67, 1.0
        ph = 1.2 + col * 0.4
        head_y = -2.2 * u_w
        tilt_x = 16.0 * u_w  # Menacing lowered-brow shadow dip!
        tilt_z = 0.0
        jaw_open = 0.0
        cowl_billow = -2.0 * u_w
        roar_lvl = 0.0
    elif is_roar:
        roar_env = (0.78, 1.0, 0.94, 0.55)[col - 9]
        ph = 2.5 + (col - 9) * 0.8
        head_y = 2.6 * roar_env
        tilt_x = -12.0 * roar_env  # Head thrown back in terrifying Lich Roar / Deathray!
        tilt_z = math.sin((col - 9) * 1.7) * 2.5
        jaw_open = 18.0 + 12.0 * roar_env
        cowl_billow = 4.2 * roar_env
        roar_lvl = roar_env
    elif is_lunge:
        u_l = 0.65 if col == 13 else 1.0
        ph = 4.5 + (col - 13) * 0.7
        head_y = 1.2
        tilt_x = 14.0 * u_l
        tilt_z = 0.0
        jaw_open = 6.5 * u_l
        cowl_billow = 5.5 * u_l  # Hood tail swept dramatically back in flight wind!
        roar_lvl = 0.0
    else:
        ph = 5.6
        head_y = -2.4
        tilt_x = 16.0
        tilt_z = -12.0  # Slumped fractured collapse tilt!
        jaw_open = 12.0
        cowl_billow = -2.5
        roar_lvl = 0.0

    R_hd = rot_z(tilt_z) @ rot_x(tilt_x)

    def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_hd @ np.array([x, y + head_y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # ------------------------------------------------------------------
    # 1. POINTED GOTHIC REAPER COWL / HOOD (M_REAPER_HOOD + Front Arch Cutout!)
    #    Dramatic pointed Reaper peak sweeping backward + overhanging brow + wide cheek cutout
    #    so Side & 3/4 views clearly display the pointed hood profile & jutting Death Skull!
    # ------------------------------------------------------------------
    hood_spine = [
        hp(0.0, -41.5, -2.5),
        hp(0.0, -16.0, -2.5),
        hp(0.0, 12.0, -3.5),
        hp(0.0, 34.5, -9.5 - cowl_billow * 0.5),
        hp(0.0, 51.0, -22.0 - cowl_billow * 0.9),
    ]

    def _hood_rad(vt: float, th: float) -> tuple[float, float]:
        pleat = 1.8 * math.cos(th * 5.0 + vt * 1.4) * (1.0 - 0.65 * vt)
        if vt < 0.25:
            u = vt / 0.25
            rx = 42.0 - 13.5 * u + pleat
            rz = 26.5 - 3.0 * u + pleat * 0.7
        elif vt < 0.68:
            u = (vt - 0.25) / 0.43
            # Sculpted tapering pointed gothic hood narrowing cleanly from temples to pointed peak
            rx = 28.5 - 6.5 * (u ** 1.35) + pleat * 0.55
            # Deep dramatic Reaper brow overhang protruding forward (+Z) over skull forehead!
            front_ext = 9.5 * max(0.0, math.sin(th)) * math.sin(min(1.0, u * 1.1) * math.pi)
            rz = 23.5 + front_ext + pleat * 0.5
        else:
            u = (vt - 0.68) / 0.32
            # Sharp dramatic pointed Grim-Reaper cowl peak (Image 3 triangular hood silhouette!)
            env = max(0.03, (1.0 - u) ** 1.25)
            rx = 22.0 * env
            rz = 24.0 * env
        return (max(0.5, rx), max(0.5, rz))

    def _face_cutout(vt: float, th: float) -> bool:
        # Wide-cheek pointed Gothic arch opening all the way to bottom hem so Skull jaw & neck tendons show cleanly!
        if vt > 0.74:
            return False
        d_front = abs(math.atan2(math.sin(th - math.pi * 0.5), math.cos(th - math.pi * 0.5)))
        if vt < 0.44:
            max_ang = 1.08
        else:
            u_top = (vt - 0.44) / 0.30
            max_ang = 1.08 * max(0.0, 1.0 - (u_top ** 1.25))
        return d_front < max_ang

    scene.add_lofted_shell(
        hood_spine, _hood_rad, M_REAPER_HOOD, 10,
        relief=sc.RELIEF_BROCADE, n_rings=16, n_sides=24,
        cap_start=False, cap_end=True, cutout_fn=_face_cutout,
        double_sided=True, rot_mat=R_hd,
    )

    # Thick flowing draped hood rim folds sweeping back from overhanging brow past cheeks onto shoulders!
    for sx in (-1.0, 1.0):
        asym = 1.08 if sx > 0 else 0.94
        rim_pts = [
            hp(0.0, 32.5, 25.0),
            hp(sx * 16.0, 24.5, 21.0),
            hp(sx * 24.0, 3.0, 15.0),
            hp(sx * 26.5 * asym, -19.5, 13.5),
            hp(sx * 38.0 * asym, -40.5, 9.5),
        ]
        scene.add_spline_tube(
            rim_pts, [2.6, 3.4, 3.9, 4.2, 4.4], [2.2, 3.0, 3.3, 3.4, 3.2],
            mat_id=M_REAPER_HOOD, part_id=12 + int(sx > 0), relief=sc.RELIEF_BROCADE, n_rings=12, n_sides=8,
        )
        scene.add_billowing_cloth(
            [hp(sx * 16.0, -17.0, 12.0), hp(sx * 26.0, -15.0, 6.0), hp(sx * 34.0, -22.0, -5.0)],
            [hp(sx * 22.0, -41.5, 13.0), hp(sx * 36.0, -43.0, 5.0), hp(sx * 41.0, -41.5, -10.0)],
            M_REAPER_HOOD, 14 + int(sx > 0), relief=sc.RELIEF_BROCADE,
            belly=2.4, belly_dir=(sx * 0.5, 0.0, 0.85), pleat_amp=1.1, pleat_freq=3,
            tatter_amp=0.22 if is_collapse else 0.08, seed=17 + int(sx > 0), n_u=8, n_v=6, trim_mat=M_GOLD,
        )

    # Deep recessed inner-hood pitch-black shadow liner behind the skull temples!
    scene.sculpt_ellipsoid(hp(0.0, 6.0, 1.0), (21.0, 25.5, 16.5), M_HOLLOW_VOID, 17, local_rot=R_hd)

    # ------------------------------------------------------------------
    # 2. ORNATE TARNISHED-GOLD V-BROW FILIGREE, COLLAR TRIM & DORSAL SEAM!
    # ------------------------------------------------------------------
    # Signature V-shaped Gothic Gold Brow Filigree seated flush on pointed hood peak (Image 3!)
    for sx in (-1.0, 1.0):
        # Main ornate V-brow filigree sweeping from center brow apex up-outward
        scene.add_spline_tube(
            [hp(0.0, 29.0, 24.2), hp(sx * 8.5, 36.5, 21.2), hp(sx * 16.5, 33.0, 18.0)],
            [2.1, 1.6, 0.55], None, mat_id=M_GOLD, part_id=20 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=7,
        )
        # Delicate upper baroque filigree branch climbing toward hood crest
        scene.add_spline_tube(
            [hp(sx * 3.5, 34.5, 22.8), hp(sx * 10.5, 42.5, 16.2), hp(sx * 5.0, 46.5, 10.0)],
            [1.35, 1.05, 0.40], None, mat_id=M_GOLD, part_id=22 + int(sx > 0), n_rings=7, n_sides=6,
        )
        # Golden filigree collar trim draping across front shoulder lapels
        scene.add_spline_tube(
            [hp(sx * 11.0, -37.0, 16.5), hp(sx * 26.0, -38.5, 14.5), hp(sx * 41.0, -42.5, 5.5)],
            [1.65, 1.45, 0.85], None, mat_id=M_GOLD, part_id=24 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=6,
        )
    # Central tarnished-gold V-apex diamond finial at forehead peak
    scene.sculpt_ellipsoid(hp(0.0, 30.2, 24.8), (2.4, 3.6, 1.8), M_GOLD, 26, local_rot=R_hd)
    # Ornate golden vertical dorsal filigree seam along BACK of hood (visible on BACK & BACK 3/4!)
    scene.add_spline_tube(
        [hp(0.0, 48.0, -14.5 - cowl_billow * 0.7), hp(0.0, 26.0, -24.5), hp(0.0, -4.0, -26.5), hp(0.0, -42.0, -27.5)],
        [1.1, 1.8, 1.9, 1.5], None, mat_id=M_GOLD, part_id=27, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=7,
    )
    # Rear golden collar trim arc (raised slightly so it never peeks below lapels during Roar!)
    _add_ring_tube(scene, hp(0.0, -38.5, -2.0), 34.0, 1.45, 1.2, M_GOLD, 28, rot_mat=R_hd @ rot_x(84.0), segs=18, arc_start=math.pi + 0.3, arc_span=math.pi - 0.6)

    # ------------------------------------------------------------------
    # 3. TRUE ANATOMICAL HUMAN DEATH SKULL & SINEWY NECK TENDONS!
    #    Faithful to anatomical human skull reference (media_1796666623003_987281cb.jpg)
    #    inside the gold-filigree dark Reaper hood (media_1796664593319_e75e3bc5.png):
    #      - Broad smooth vaulted frontal/parietal cranium + subtle temporal hollows
    #      - Continuous arched supraorbital brow ridge & glabella furrow
    #      - Large angular-oval deep black orbital sockets framed by bone rims
    #      - Narrow nasal bridge + tall inverted-pear piriform nasal cavity
    #      - Chiseled slender angular zygomatic arches + sunken sub-zygomatic cheek hollows
    #        (ZERO round chipmunk/bubble cheek spheres!)
    #      - Flat vertical alveolar maxilla + two crisp horizontal human teeth rows + tapered chin!
    # ------------------------------------------------------------------
    # 3A. Broad smooth vaulted human cranium dome (tucked cleanly under overhanging hood brow in Side view!)
    scene.sculpt_ellipsoid(hp(0.0, 15.8, 8.2), (16.8, 15.6, 17.0), M_DEATH_SKULL, 30, local_rot=R_hd, relief=sc.RELIEF_BONE_VEIN)
    scene.sculpt_ellipsoid(hp(0.0, 16.2, 10.6), (14.0, 11.2, 11.0), M_DEATH_SKULL, 30, local_rot=R_hd, relief=sc.RELIEF_BONE_VEIN)

    # 3B. Arched Supraorbital Brow Ridge, Lateral Orbital Rims & Slender Angular Zygomatic Arches
    for sx in (-1.0, 1.0):
        # Temporal fossa dark shadow indentation at side temples behind outer brow!
        scene.sculpt_ellipsoid(hp(sx * 14.6, 11.6, 11.2), (2.4, 5.2, 4.2), M_HOLLOW_VOID, 29, local_rot=R_hd)
        # Continuous sculpted superciliary brow arch dipping at glabella
        scene.add_spline_tube(
            [hp(0.0, 10.6, 21.8), hp(sx * 6.8, 12.2, 21.4), hp(sx * 12.4, 9.2, 18.2)],
            [1.9, 2.2, 1.65], None, mat_id=M_DEATH_SKULL, part_id=30, n_rings=7, n_sides=7,
        )
        # Slender angular zygomatic / malar cheekbone crest (chiseled arch — NOT round puffball spheres!)
        scene.add_spline_tube(
            [hp(sx * 5.2, 2.2, 20.8), hp(sx * 11.8, 2.6, 18.0), hp(sx * 13.6, 4.0, 11.0)],
            [1.55, 2.05, 1.25], None, mat_id=M_DEATH_SKULL, part_id=31 + int(sx > 0), n_rings=7, n_sides=7,
        )
        # Outer orbital bone rim linking brow corner down to sharp malar cheekbone edge
        scene.add_spline_tube(
            [hp(sx * 12.2, 9.0, 18.0), hp(sx * 12.5, 5.6, 18.2), hp(sx * 11.8, 2.6, 18.0)],
            [1.45, 1.55, 1.75], None, mat_id=M_DEATH_SKULL, part_id=31 + int(sx > 0), n_rings=6, n_sides=7,
        )
        # Sculpted maxillary cheek bone wall framing gaunt sub-zygomatic buccal recess behind outer jaw ramus!
        scene.sculpt_ellipsoid(hp(sx * 7.0, -3.2, 17.8), (2.2, 3.2, 2.0), M_DEATH_SKULL, 38, local_rot=R_hd)
        scene.sculpt_ellipsoid(hp(sx * 8.4, -4.0, 15.0), (2.3, 3.8, 2.4), M_HOLLOW_VOID, 35 + int(sx > 0), local_rot=R_hd)

    # 3C. Sharp Nasal Bridge + Narrower Vertical Alveolar Maxilla (sits cleanly inside hollow cheeks!)
    scene.add_spline_tube(
        [hp(0.0, 10.8, 21.8), hp(0.0, 7.6, 22.8), hp(0.0, 4.6, 23.2)],
        [2.0, 1.6, 1.45], None, mat_id=M_DEATH_SKULL, part_id=37, n_rings=6, n_sides=7,
    )
    scene.sculpt_ellipsoid(hp(0.0, -4.4, 19.0), (7.6, 3.6, 5.8), M_DEATH_SKULL, 38, local_rot=R_hd)
    # Sculpted upper anatomical alveolar teeth arch (horizontal arch x in [-6.0..+6.0], y ~ -6.8!)
    scene.add_spline_tube(
        [hp(-6.2, -6.5, 17.6), hp(-3.6, -7.2, 21.2), hp(0.0, -7.4, 22.4), hp(3.6, -7.2, 21.2), hp(6.2, -6.5, 17.6)],
        [1.55, 1.95, 2.10, 1.95, 1.55], None, mat_id=M_DEATH_SKULL, part_id=39, n_rings=10, n_sides=7,
    )

    # 3D. Large Deep Angular-Oval Orbital Eye Sockets (wider horizontally than tall, human proportions!)
    for sx in (-1.0, 1.0):
        scene.sculpt_ellipsoid(
            hp(sx * 6.5, 6.4, 19.6), (5.1, 4.1, 4.5), M_HOLLOW_VOID, 40 + int(sx > 0),
            local_rot=R_hd @ rot_z(sx * 10.0) @ rot_y(sx * -12.0),
        )
        # ONLY during cols 9..12 (Lich Roar / Deathray): fierce crimson-gold sparks ignite deep inside!
        if is_roar:
            scene.sculpt_ellipsoid(hp(sx * 6.4, 6.4, 22.8), (1.7, 1.8, 1.5), M_EMI_CRIMSON, 46 + int(sx > 0))
            scene.sculpt_ellipsoid(hp(sx * 6.4, 6.4, 24.0), (0.85, 0.90, 0.85), M_EMI_WHITEHOT, 48 + int(sx > 0))

    # 3E. TALL INVERTED-PEAR / INVERTED-HEART PIRIFORM NASAL CAVITY (NOT a round dot!)
    scene.sculpt_ellipsoid(hp(0.0, 2.8, 22.0), (1.35, 2.6, 2.8), M_HOLLOW_VOID, 42, local_rot=R_hd)
    for sx in (-1.0, 1.0):
        scene.sculpt_ellipsoid(
            hp(sx * 1.35, -0.3, 21.7), (1.60, 2.2, 2.8), M_HOLLOW_VOID, 42,
            local_rot=R_hd @ rot_z(sx * 18.0),
        )
    # Tiny crisp pale-bone anterior nasal spine notch at the bottom center of piriform aperture
    scene.sculpt_ellipsoid(hp(0.0, -2.0, 22.3), (0.85, 1.05, 1.15), M_DEATH_SKULL, 38, local_rot=R_hd)

    # 3F. ARTICULATED ANGULAR HUMAN MANDIBLE (JAWBONE) & LOWER TEETH ARCH!
    R_jaw = R_hd @ rot_x(jaw_open)

    def jp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_hd @ np.array([0.0, -2.5 + head_y, 7.8], dtype=np.float32) + R_jaw @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Dark interior oral cavity behind clenched teeth (opens wide during cols 9..12 Roar/Deathray!)
    mouth_h = 2.4 + jaw_open * 0.30
    scene.sculpt_ellipsoid(hp(0.0, -8.2 - jaw_open * 0.16, 17.8), (7.2, mouth_h, 5.2), M_HOLLOW_VOID, 43, local_rot=R_hd)
    if is_roar:
        scene.sculpt_ellipsoid(hp(0.0, -10.5 - jaw_open * 0.16, 19.6), (5.5 * roar_lvl, 6.0 * roar_lvl, 4.4), M_EMI_CRIMSON, 44, local_rot=R_hd)
        scene.sculpt_ellipsoid(hp(0.0, -10.5 - jaw_open * 0.16, 22.6), (2.7 * roar_lvl, 3.0 * roar_lvl, 2.5), M_EMI_WHITEHOT, 45, local_rot=R_hd)

    # Lower anatomical teeth arch meeting upper arch cleanly when closed
    scene.add_spline_tube(
        [jp(-5.8, -6.2, 9.6), jp(-3.4, -7.2, 13.0), jp(0.0, -7.5, 14.2), jp(3.4, -7.2, 13.0), jp(5.8, -6.2, 9.6)],
        [1.35, 1.75, 1.85, 1.75, 1.35], None, mat_id=M_DEATH_SKULL, part_id=52, n_rings=10, n_sides=7,
    )
    # Angular ascending ramus -> gonial jaw corners -> chiseled tapered human chin (visibly framing gaunt cheeks!)
    for sx in (-1.0, 1.0):
        scene.add_spline_tube(
            [jp(sx * 10.8, 2.2, 6.5), jp(sx * 8.6, -6.8, 9.8), jp(sx * 5.6, -11.2, 12.0)],
            [1.9, 2.3, 2.5], None, mat_id=M_DEATH_SKULL, part_id=50, relief=sc.RELIEF_BONE_VEIN, n_rings=8, n_sides=7,
        )
    scene.add_spline_tube(
        [jp(-6.2, -10.8, 10.4), jp(-3.2, -12.2, 13.4), jp(0.0, -12.6, 14.0), jp(3.2, -12.2, 13.4), jp(6.2, -10.8, 10.4)],
        [2.3, 2.6, 2.8, 2.6, 2.3], None, mat_id=M_DEATH_SKULL, part_id=51, relief=sc.RELIEF_BONE_VEIN, n_rings=8, n_sides=7,
    )
    scene.sculpt_ellipsoid(jp(0.0, -12.4, 13.4), (4.4, 2.7, 3.2), M_DEATH_SKULL, 51, local_rot=R_jaw)

    # 4. Gaunt Sinewy Skeletal Neck Tendons & Knotted Cervical Vertebrae (Image 3 neck anatomy!)
    scene.add_spline_tube(
        [hp(0.0, -15.0, 4.5), hp(0.0, -29.0, 3.5), hp(0.0, -43.0, 2.5)],
        [4.2, 4.6, 5.2], None, mat_id=M_HOLLOW_VOID, part_id=53, n_rings=7, n_sides=8,
    )
    scene.add_spline_tube(
        [hp(0.0, -16.0, 5.5), hp(0.0, -30.0, 5.0), hp(0.0, -43.0, 4.5)],
        [2.6, 2.8, 3.2], None, mat_id=M_DEATH_SKULL, part_id=54, relief=sc.RELIEF_BONE_VEIN, n_rings=7, n_sides=7,
    )
    for sx in (-1.0, 1.0):
        # Outer diagonal sternocleidomastoid skeletal tendon cords
        scene.add_spline_tube(
            [hp(sx * 7.5, -15.5, 10.0), hp(sx * 10.5, -28.5, 11.5), hp(sx * 14.5, -41.5, 12.5)],
            [2.0, 1.7, 2.2], None, mat_id=M_DEATH_SKULL, part_id=55 + int(sx > 0), relief=sc.RELIEF_BONE_VEIN, n_rings=7, n_sides=6,
        )
        # Inner throat tendons framing deep gaunt sternal notch!
        scene.add_spline_tube(
            [hp(sx * 3.5, -17.5, 12.5), hp(sx * 4.8, -29.5, 13.5), hp(sx * 3.2, -41.5, 14.5)],
            [1.6, 1.3, 1.7], None, mat_id=M_DEATH_SKULL, part_id=57 + int(sx > 0), n_rings=6, n_sides=6,
        )

    meta = {
        "R_hd": R_hd, "head_y": head_y, "jaw_open": jaw_open,
        "is_roar": is_roar, "roar_lvl": roar_lvl, "is_collapse": is_collapse, "ph": ph,
    }
    return scene, meta


def _bake_head_cols(col_start: int, col_end: int, ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, int, Image.Image, Image.Image, Image.Image]:
    """Parallel column-chunk worker for 16x24 (144x144) Hooded Grim-Reaper Skull Head."""
    fw = fh = 144
    n_cols = col_end - col_start
    alb_c = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))
    nrm_c = Image.new("RGBA", (fw * n_cols, fh * 24), (128, 128, 255, 0))
    emi_c = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))

    for ci_loc, col in enumerate(range(col_start, col_end)):
        scene, meta = _build_reaper_head_scene(col)
        R_hd = meta["R_hd"]
        hy = meta["head_y"]
        j_op = meta["jaw_open"]

        def _hp(x: float, y: float, z: float, _R=R_hd, _hy=hy) -> tuple[float, float, float]:
            v = _R @ np.array([x, y + _hy, z], dtype=np.float32)
            return (float(v[0]), float(v[1]), float(v[2]))

        for row_idx, yaw_deg, pitch_deg in VIEWS_24:
            buf = sc.SculptBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=71.5)
            buf.set_camera_yaw(yaw_deg)
            scene.render_to(buf)

            fwd_cam = buf.to_cam(R_hd @ np.array([0.0, 0.0, 1.0], dtype=np.float32))
            face_vis = float(fwd_cam[2]) > 0.25

            def _reaper_head_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _m=meta, _fv=face_vis) -> None:
                if not _fv:
                    return
                h_i, w_i = rb.h, rb.w
                # 1) Etch razor-crisp ANATOMICAL HUMAN SKULL teeth rows (nearly-horizontal bite line + vertical
                #    interdental grooves separating upper & lower incisors/canines/premolars — ZERO cartoon smiley!)
                if not _m["is_roar"]:
                    bone_parts = (38, 39, 43, 50, 51, 52)
                    # Horizontal occlusal bite line separating upper & lower human teeth rows
                    for ti in range(-7, 8):
                        u = ti / 7.0
                        gx_3 = u * 6.4
                        gy_3 = -8.6 + (u * u) * 0.85  # Gentle anatomical dental cylinder perspective (NOT a U-smile!)
                        gz_3 = 22.8 - (u * u) * 3.8
                        px, py, _ = sc.project_to_px(rb, _hp(gx_3, gy_3, gz_3))
                        if 6 <= px < w_i - 6 and 6 <= py < h_i - 6 and rb.part[py, px] in bone_parts:
                            albedo[py, px] = (14, 12, 18, 255)
                            emissive[py, px] = (0, 0, 0, 0)
                            # Bright pale-ivory rectangular upper & lower human tooth crowns!
                            for dy_u in (-2, -1):
                                if rb.part[py + dy_u, px] in bone_parts:
                                    albedo[py + dy_u, px] = (238, 228, 212, 255) if dy_u == -1 else (218, 206, 188, 255)
                            for dy_l in (1, 2):
                                if rb.part[py + dy_l, px] in bone_parts:
                                    albedo[py + dy_l, px] = (224, 212, 194, 255) if dy_l == 1 else (196, 182, 164, 255)
                    # Crisp 1px vertical interdental shadow grooves between individual human teeth!
                    for seam_x in (-5.0, -3.4, -1.75, 0.0, 1.75, 3.4, 5.0):
                        u_s = seam_x / 6.4
                        sy_3 = -8.6 + (u_s * u_s) * 0.85
                        sz_3 = 22.8 - (u_s * u_s) * 3.8
                        spx, spy, _ = sc.project_to_px(rb, _hp(seam_x, sy_3, sz_3))
                        for dy_s in (-2, -1, 0, 1, 2):
                            yy_s = spy + dy_s
                            if 6 <= spx < w_i - 6 and 6 <= yy_s < h_i - 6 and rb.part[yy_s, spx] in bone_parts:
                                albedo[yy_s, spx] = (22, 18, 24, 255) if abs(dy_s) == 2 else (12, 10, 16, 255)
                                emissive[yy_s, spx] = (0, 0, 0, 0)
                else:
                    # Cols 9..12 Roar/Deathray: fierce crimson-gold eye-socket sparks + blazing Deathray maw!
                    for sx in (-1.0, 1.0):
                        ex, ey, _ = sc.project_to_px(rb, _hp(sx * 6.4, 6.4, 24.0))
                        if 6 <= ex < w_i - 6 and 6 <= ey < h_i - 6:
                            albedo[ey, ex] = (255, 248, 224, 255)
                            emissive[ey, ex] = (255, 248, 224, 255)
                            for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                                if rb.part[ey + oy, ex + ox] in (40, 41, 46, 47, 48, 49):
                                    albedo[ey + oy, ex + ox] = (255, 58, 96, 255)
                                    emissive[ey + oy, ex + ox] = (255, 58, 96, 255)
                    _paint_pixel_crack_sparks(
                        albedo, emissive, rb, _hp(0.0, -10.5 - j_op * 0.16, 22.6),
                        (255, 48, 98), (255, 238, 182), rays=6, radius_px=int(round(14 + _m["roar_lvl"] * 10)),
                        phase=_m["ph"], thickness=1,
                    )

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=(8, 10, 20), post_paint_fn=_reaper_head_post,
            )
            alb_c.paste(a, (ci_loc * fw, row_idx * fh))
            nrm_c.paste(n, (ci_loc * fw, row_idx * fh))
            emi_c.paste(e, (ci_loc * fw, row_idx * fh))

    return "head_chunk", col_start, alb_c, nrm_c, emi_c


# ==============================================================================
# 3. NODE 2 — LEFT SHACKLE CLAW (8x4 of 192x192 = 1536x768)
# ==============================================================================
def _bake_claw_l_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 192
    alb_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 4), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))

    for row in range(4):
        for col in range(8):
            yaw_deg = YAW_SWEEP_8[col]
            ph = (col / 8.0) * math.tau
            breath = math.sin(ph)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=10.0 + breath * 2.0, foot_row_from_bottom=95.5)
            buf.set_camera_yaw(yaw_deg)

            is_shackle = row == 1
            is_slam = row == 2
            is_severed = row == 3

            if is_severed:
                # Row 3: Severed shattered gauntlet socket weeping violet plasma!
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (24.0 + breath * 2.0, 25.0 + breath * 2.0, 17.0), M_EMI_VIOLET, 10)
                buf.sculpt_ellipsoid((0.0, 0.0, 10.5), (13.5, 13.5, 9.5), M_EMI_CYAN, 11)
                buf.sculpt_ellipsoid((0.0, 0.0, 15.5), (6.0, 6.0, 6.0), M_EMI_WHITEHOT, 12)
                frags = [
                    ((-38.0, 32.0 + breath * 3.0, 6.0), (16.0, 12.0, 9.5), M_OBSIDIAN, rot_z(28.0)),
                    ((37.0, 26.0 - breath * 3.0, 5.0), (14.5, 11.0, 9.0), M_GOLD, rot_z(-22.0)),
                    ((-28.0, -44.0, 8.5), (11.0, 16.0, 8.0), M_BONE, rot_z(-15.0)),
                    ((27.0, -46.0, 7.0), (10.5, 15.0, 8.0), M_BONE, rot_z(18.0)),
                    ((-58.0, -6.0, 2.5), (10.5, 15.0, 7.5), M_OBSIDIAN, rot_z(42.0)),
                    ((56.0, -10.0, 2.5), (10.0, 14.0, 7.0), M_GOLD, rot_z(-35.0)),
                ]
                for idx_f, (fp, fr, fm, frot) in enumerate(frags):
                    buf.sculpt_ellipsoid(fp, fr, fm, 20 + idx_f, local_rot=frot, relief=sc.RELIEF_FLUTED_ARMOR)

                def _sev_cl_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 13.0), (214, 66, 255), (140, 248, 255), rays=10, radius_px=56, phase=_ph, thickness=2)

                post_fn: Callable | None = _sev_cl_post
            else:
                hand_rot = (
                    rot_x(12.0 if row == 0 else (26.0 if is_shackle else -18.0))
                    @ rot_z(6.0 if row == 0 else (-8.0 if is_shackle else 3.0))
                )

                def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
                    v = hand_rot @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))

                # Monumental Armored Forearm Gauntlet Bracer tapering to towering spiked elbow crest!
                buf.add_lofted_shell(
                    [hp(0.0, 18.0, -3.0), hp(0.0, 42.0, -5.5), hp(0.0, 62.0, -8.5), hp(0.0, 80.0, -11.5)],
                    lambda vt, th: (20.0 + 9.0 * math.sin(vt * math.pi * 0.72) - 12.5 * (vt ** 2.2),
                                    14.5 + 5.5 * math.sin(vt * math.pi * 0.72) - 9.5 * (vt ** 2.2)),
                    M_OBSIDIAN, 10, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=20, rot_mat=hand_rot,
                )
                # Broad Flaring Gothic Gauntlet Wing-Buttresses & Spiked Bracer Shields on BOTH sides!
                for sx in (-1.0, 1.0):
                    buf.sculpt_ellipsoid(hp(sx * 24.0, 42.0, -1.0), (14.5, 11.5, 8.5), M_OBSIDIAN, 54 if sx < 0 else 55, local_rot=hand_rot @ rot_z(sx * 28.0), relief=sc.RELIEF_FLUTED_ARMOR)
                    buf.add_spline_tube(
                        [hp(sx * 18.0, 28.0, -3.0), hp(sx * 44.0, 52.0, -6.5), hp(sx * 54.0, 74.0, -9.5)],
                        [5.6, 3.6, 0.75], None, mat_id=M_GOLD if sx < 0 else M_BONE, part_id=11 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=8,
                    )
                    buf.add_spline_tube(
                        [hp(sx * 24.0, 36.0, -2.0), hp(sx * 48.0, 44.0, -4.0), hp(sx * 64.0, 52.0, -7.0)],
                        [4.4, 2.8, 0.65], None, mat_id=M_OBSIDIAN, part_id=56 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=8,
                    )

                # Heavy Glowing Violet Rune-Shackle Manacle Collar clamped around wrist (y = 24)
                _add_ring_tube(buf, hp(0.0, 24.0, -2.5), 27.0, 4.8, 3.8, M_GOLD, 13, rot_mat=hand_rot @ rot_x(90.0), segs=24)
                _add_ring_tube(buf, hp(0.0, 24.0, -2.5), 28.8, 2.3, 2.0, M_EMI_VIOLET, 14, rot_mat=hand_rot @ rot_x(90.0), segs=24)
                # Wide Heavy Dangling Forged Runic Shackle Chains fanning BOTH flanks!
                for ci in range(5):
                    cy_l = 18.0 - ci * 10.5
                    cx_l = -34.0 - ci * 8.5 - math.sin(ph + ci) * 2.5
                    _add_ring_tube(
                        buf, hp(cx_l, cy_l, -2.0), 6.5, 2.1, 1.8,
                        M_EMI_VIOLET if (is_shackle or ci % 2 == 1) else M_OBSIDIAN,
                        15 + ci, rot_mat=hand_rot @ rot_y(45.0 if ci % 2 == 0 else -45.0), segs=14,
                    )
                for ci in range(4):
                    cy_r = 16.0 - ci * 10.0
                    cx_r = 35.0 + ci * 8.5 + math.sin(ph + ci) * 2.5
                    _add_ring_tube(
                        buf, hp(cx_r, cy_r, -2.0), 6.0, 1.9, 1.6,
                        M_EMI_VIOLET if (is_shackle or ci % 2 == 0) else M_GOLD,
                        58 + ci, rot_mat=hand_rot @ rot_y(-45.0 if ci % 2 == 0 else 45.0), segs=14,
                    )

                # Swirling Abyssal Singularity Vortex in the armored gauntlet CUFF (y = +44)
                vort_c = hp(0.0, 44.5, 10.5)
                _add_ring_tube(buf, vort_c, 13.5, 2.6, 2.0, M_GOLD, 20, rot_mat=hand_rot, segs=18)
                buf.sculpt_ellipsoid(vort_c, (10.5, 10.5, 4.8), M_OBSIDIAN, 21, local_rot=hand_rot)
                _add_ring_tube(buf, (vort_c[0], vort_c[1], vort_c[2] + 2.4), 7.8, 1.9, 1.5, M_EMI_CYAN if is_slam else M_EMI_VIOLET, 22, rot_mat=hand_rot @ rot_z(math.degrees(ph)), segs=16, arc_start=ph, arc_span=4.8)
                buf.sculpt_ellipsoid((vort_c[0], vort_c[1], vort_c[2] + 3.8), (4.0, 4.0, 2.5), M_EMI_WHITEHOT if is_shackle else M_EMI_CYAN, 23)

                # Broad Armored Metacarpal Hand Plate + Thick Jagged Knuckles + Chevron Rune Blades
                buf.sculpt_ellipsoid(hp(0.0, 4.0, 2.5), (30.5, 21.5, 13.0), M_OBSIDIAN, 24, local_rot=hand_rot, relief=sc.RELIEF_FLUTED_ARMOR)
                buf.sculpt_ellipsoid(hp(0.0, 13.0, 11.5), (18.5, 6.5, 5.5), M_GOLD, 25, local_rot=hand_rot, relief=sc.RELIEF_FLUTED_ARMOR)
                buf.add_ornate_blade(
                    hp(-12.5, 5.5, 14.0), hp(0.0, -7.5, 15.0), 3.6, 1.8,
                    M_EMI_VIOLET if is_shackle else (M_EMI_CYAN if is_slam else M_GOLD), M_GOLD, M_OBSIDIAN, 26,
                    side_hint=hp(0.0, 0.0, 1.0), guard_span=0.0,
                )
                buf.add_ornate_blade(
                    hp(12.5, 5.5, 14.0), hp(0.0, -7.5, 15.0), 3.6, 1.8,
                    M_EMI_VIOLET if is_shackle else (M_EMI_CYAN if is_slam else M_GOLD), M_GOLD, M_OBSIDIAN, 27,
                    side_hint=hp(0.0, 0.0, 1.0), guard_span=0.0,
                )

                # 5 Huge Wide-Splayed Articulated Curved Abyssal Talons with Thick Jagged Knuckles!
                curl = 0.25 if row == 0 else (0.85 if is_shackle else -0.20)
                finger_specs = [
                    (-32.0, 6.0, 20.5, 20.5, -0.78),   # Wide Thumb
                    (-22.0, -13.5, 24.5, 24.0, -0.44),  # Index
                    (-6.0, -16.5, 27.0, 26.0, -0.06),   # Middle
                    (11.0, -15.0, 25.0, 24.5, 0.30),    # Ring
                    (26.5, -10.5, 21.5, 21.5, 0.62),    # Wide Pinky
                ]
                for fi, (bx, by, l1, l2, ax) in enumerate(finger_specs):
                    spread_x = ax * (1.22 if is_slam else (0.78 if is_shackle else 1.0))
                    p0 = hp(bx, by, 4.5)
                    p1 = hp(bx + spread_x * l1 * 0.9, by - l1 * (1.0 - curl * 0.35), 8.0 + curl * 10.0)
                    p2 = hp(bx + spread_x * (l1 + l2) * 0.85, by - (l1 + l2 * (1.0 - curl * 0.65)), 2.5 + curl * 19.5)
                    p_tip = hp(bx + spread_x * (l1 + l2) * 0.74, by - (l1 + l2 * (1.0 - curl * 0.85)) - 10.5 * (1.0 - curl * 0.5), -5.0 + curl * 24.5)
                    buf.add_spline_tube([p0, p1, p2], [6.0, 4.8, 3.6], None, mat_id=M_OBSIDIAN, part_id=30 + fi * 2, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=8)
                    buf.sculpt_ellipsoid(p1, (5.4, 4.8, 4.8), M_GOLD, 42 + fi, relief=sc.RELIEF_FLUTED_ARMOR)
                    buf.sculpt_ellipsoid(p0, (4.8, 4.8, 4.8), M_EMI_VIOLET if is_shackle else M_GOLD, 48 + fi)
                    buf.add_spline_tube([p2, p_tip], [3.5, 0.50], None, mat_id=M_BONE, part_id=31 + fi * 2, relief=sc.RELIEF_BONE_VEIN, n_rings=8, n_sides=8)

                post_fn = None

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "boss_x0_nihilus_claw_l", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 4. NODE 3 — RIGHT REAPER CLAW (8x4 of 192x192 = 1536x768)
# ==============================================================================
def _bake_claw_r_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 192
    alb_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 4), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))

    for row in range(4):
        for col in range(8):
            yaw_deg = YAW_SWEEP_8[col]
            ph = (col / 8.0) * math.tau
            breath = math.sin(ph)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=10.0 + breath * 2.0, foot_row_from_bottom=95.5)
            buf.set_camera_yaw(yaw_deg)

            is_windup = row == 1
            is_slash = row == 2
            is_severed = row == 3

            if is_severed:
                # Row 3: Severed shattered reaper talon socket leaking crimson-violet sparks!
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (24.0 + breath * 2.0, 25.0 + breath * 2.0, 17.0), M_EMI_CRIMSON, 10)
                buf.sculpt_ellipsoid((0.0, 0.0, 10.5), (13.5, 13.5, 9.5), M_EMI_VIOLET, 11)
                buf.sculpt_ellipsoid((0.0, 0.0, 15.5), (5.8, 5.8, 5.8), M_EMI_WHITEHOT, 12)
                _add_curving_scythe_blade(buf, (-26.0, -16.0, 4.0), (-45.0, -34.0, 6.0), (-62.0, -54.0, 4.0), 5.6, 7.2, 2.5, M_OBSIDIAN, M_EMI_CRIMSON, M_GOLD, 20)
                _add_curving_scythe_blade(buf, (20.0, -18.0, 5.0), (40.0, -34.0, 4.0), (58.0, -52.0, 2.0), 5.2, 6.4, 2.2, M_GOLD, M_EMI_VIOLET, M_OBSIDIAN, 21)
                buf.sculpt_ellipsoid((36.0, 36.0 + breath * 3.0, 5.0), (16.5, 13.0, 10.0), M_OBSIDIAN, 22, local_rot=rot_z(-24.0), relief=sc.RELIEF_FLUTED_ARMOR)
                buf.sculpt_ellipsoid((-38.0, 32.0 - breath * 3.0, 5.0), (14.5, 12.0, 9.0), M_BONE, 23, local_rot=rot_z(24.0), relief=sc.RELIEF_BONE_VEIN)

                def _sev_cr_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 13.0), (255, 34, 98), (214, 66, 255), rays=10, radius_px=56, phase=_ph, thickness=2)

                post_fn: Callable | None = _sev_cr_post
            else:
                hand_rot = (
                    rot_x(8.0 if row == 0 else (-16.0 if is_windup else 20.0))
                    @ rot_z(-8.0 if row == 0 else (16.0 if is_windup else -18.0))
                )

                def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
                    v = hand_rot @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))

                # Massive Armored Bone-Obsidian Forearm Vambrace + Spiked Scythe Elbow Crests!
                buf.add_lofted_shell(
                    [hp(0.0, 20.0, -3.0), hp(0.0, 44.0, -5.5), hp(0.0, 62.0, -8.5), hp(0.0, 80.0, -11.5)],
                    lambda vt, th: (19.5 + 8.8 * math.sin(vt * math.pi * 0.72) - 12.0 * (vt ** 2.2),
                                    14.5 + 5.6 * math.sin(vt * math.pi * 0.72) - 9.4 * (vt ** 2.2)),
                    M_OBSIDIAN, 10, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=20, rot_mat=hand_rot,
                )
                # Twin Colossal Forearm Scythe-Wing Spurs flaring wide left & right!
                buf.add_spline_tube(
                    [hp(14.0, 38.0, -4.5), hp(39.0, 56.0, -7.0), hp(54.0, 74.0, -9.5)],
                    [6.0, 3.8, 0.75], None, mat_id=M_BONE, part_id=12, relief=sc.RELIEF_BONE_VEIN, n_rings=9, n_sides=8,
                )
                buf.add_spline_tube(
                    [hp(-14.0, 34.0, -4.5), hp(-34.0, 54.0, -7.0), hp(-46.0, 72.0, -9.0)],
                    [5.2, 3.3, 0.65], None, mat_id=M_GOLD, part_id=13, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=8,
                )
                buf.sculpt_ellipsoid(hp(0.0, 26.0, 2.5), (24.0, 8.2, 16.5), M_GOLD, 14, local_rot=hand_rot, relief=sc.RELIEF_FLUTED_ARMOR)

                # Broad Gauntlet Hand & Angular Knuckle Rune Crest
                buf.sculpt_ellipsoid(hp(0.0, 6.0, 2.5), (28.5, 20.5, 13.0), M_OBSIDIAN, 15, local_rot=hand_rot, relief=sc.RELIEF_FLUTED_ARMOR)
                buf.add_ornate_blade(
                    hp(0.0, 17.5, 13.5), hp(0.0, -7.0, 14.5), 4.4, 2.2,
                    M_GOLD, M_EMI_CRIMSON if not is_windup else M_EMI_WHITEHOT, M_OBSIDIAN, 16,
                    side_hint=hp(1.0, 0.0, 0.0), guard_span=0.0,
                )

                # 5 Gargantuan Wide-Sweeping Curving Crimson-Violet Spatial-Rift Scythe-Blades!
                flare = 1.0 if row == 0 else (1.10 if is_windup else 1.05)
                blade_mat = M_CRIMSON if is_slash else M_OBSIDIAN
                fuller_mat = M_EMI_VIOLET if is_slash else M_EMI_CRIMSON

                scythe_5 = [
                    (-25.0, -2.0, -52.0 * flare, -18.0, -72.0 * flare, -38.0, 5.2, 7.2, 2.4),  # Outer Thumb-Scythe
                    (-16.0, -11.0, -38.0 * flare, -40.0, -58.0 * flare, -68.0, 5.8, 8.0, 2.7), # Index Scythe
                    (-4.0, -14.0, -18.0 * flare, -48.0, -31.0 * flare, -79.0, 6.2, 8.6, 2.9),  # Primary Middle Scythe
                    (9.0, -12.5, 7.0 * flare, -44.0, 2.0 * flare, -74.0, 5.6, 7.6, 2.6),       # Ring Scythe
                    (22.0, -7.5, 36.0 * flare, -31.0, 48.0 * flare, -56.0, 5.0, 6.6, 2.3),     # Outer Pinky-Hook Scythe
                ]
                for si, (rx, ry, mx, my, tx, ty, wb, wp, th) in enumerate(scythe_5):
                    z_tip = 3.5 + (10.0 if is_slash else 0.0)
                    _add_curving_scythe_blade(
                        buf,
                        hp(rx, ry, 5.5),
                        hp(mx, my, 8.0 + (4.0 if is_slash else 0.0)),
                        hp(tx, ty, z_tip),
                        wb, wp, th,
                        M_BONE if si == 4 and not is_slash else blade_mat,
                        fuller_mat,
                        M_GOLD,
                        24 + si,
                        normal_hint=hp(0.0, 0.0, 1.0),
                    )

                if is_slash:
                    slash_pts = [
                        hp(-66.0, -44.0, 16.0),
                        hp(-26.0, -74.0, 18.0),
                        hp(16.0, -76.0, 16.0),
                        hp(56.0, -50.0, 11.0),
                    ]
                    buf.add_spline_tube(slash_pts, [0.9, 4.4, 3.6, 0.7], None, mat_id=M_EMI_VIOLET, part_id=40, n_rings=14, n_sides=8)

                post_fn = None

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "boss_x0_nihilus_claw_r", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 5. NODES 4 & 5 — WING ORGANS (8x4 of 160x160 = 1280x640)
# ==============================================================================
def _bake_wing_organ_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 160
    alb_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 4), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))

    for row in range(4):
        for col in range(8):
            yaw_deg = YAW_SWEEP_8[col]
            ph = (col / 8.0) * math.tau
            breath = math.sin(ph)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=9.0 + breath * 2.0, foot_row_from_bottom=79.5)
            buf.set_camera_yaw(yaw_deg)

            post_fn: Callable | None = None

            if row == 0:
                # Row 0: Left Wing Organ — Colossal Nightmare Gothic Thurible-Seraph!
                R_sw = rot_z(breath * 4.5)

                def tp0(x: float, y: float, z: float) -> tuple[float, float, float]:
                    v = R_sw @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))

                # Broad sweeping gothic tattered seraph wings framing censer
                for sw in (-1.0, 1.0):
                    _add_nihilus_seraph_wing(
                        buf, tp0(sw * 18.0, 10.0, -5.0), tp0(sw * 38.0, 26.0, -9.0), tp0(sw * 56.0, 36.0, -12.0),
                        side=sw, mat_arm=M_GOLD, mat_covert=M_OBSIDIAN, mat_primary=M_VESTMENT,
                        mat_vein_emi=M_EMI_CYAN, part_base=10 if sw < 0 else 20,
                        n_feathers=6, feather_len=18.0, feather_w=4.1, arm_radii=(3.4, 2.5, 0.95), spur_scale=1.35,
                        down_vec=(0.0, -1.0, -0.15), vein_flare=True,
                    )
                # Ornate Gothic Thurible Suspension Crown Ring & Heavy Chain Stem reaching y=+66..-68
                _add_ring_tube(buf, tp0(0.0, 56.0, 0.0), 10.0, 2.3, 1.8, M_GOLD, 30, rot_mat=R_sw, segs=18)
                buf.add_spline_tube([tp0(0.0, 47.0, 0.0), tp0(0.0, 28.0, 0.0)], [2.8, 3.6], None, mat_id=M_OBSIDIAN, part_id=31, n_rings=7, n_sides=8)
                # Blazing Eerie Violet-Cyan Nightmare Incense Core inside 8-Ribbed Cathedral Censer Cage
                buf.sculpt_ellipsoid(tp0(0.0, -2.0, 0.0), (18.5 + breath * 1.2, 22.0 + breath * 1.2, 17.5), M_EMI_CYAN, 32)
                buf.sculpt_ellipsoid(tp0(0.0, -2.0, 8.2), (10.5, 14.0, 9.5), M_EMI_VIOLET, 33)
                buf.sculpt_ellipsoid(tp0(0.0, 24.5, 0.0), (25.0, 7.0, 25.0), M_GOLD, 34, local_rot=R_sw, relief=sc.RELIEF_FLUTED_ARMOR)
                buf.sculpt_ellipsoid(tp0(0.0, -30.5, 0.0), (22.5, 7.6, 22.5), M_OBSIDIAN, 35, local_rot=R_sw, relief=sc.RELIEF_FLUTED_ARMOR)
                buf.add_spline_tube([tp0(0.0, -36.0, 0.0), tp0(0.0, -67.0, 0.0)], [6.0, 0.75], None, mat_id=M_GOLD, part_id=36, n_rings=8, n_sides=8)
                for ri in range(8):
                    ra = ri * math.tau / 8.0 + 0.25
                    ca, sa = math.cos(ra), math.sin(ra)
                    buf.add_spline_tube(
                        [tp0(ca * 21.0, 23.5, sa * 21.0), tp0(ca * 28.0, -2.0, sa * 28.0), tp0(ca * 19.0, -29.5, sa * 19.0)],
                        [2.8, 3.0, 2.4], None, mat_id=M_GOLD if ri % 2 == 0 else M_OBSIDIAN, part_id=38 + ri, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=8,
                    )

            elif row == 1:
                # Row 1: Left Wing Organ — Severed Shattered Censer Socket!
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (19.5 + breath * 1.5, 23.5 + breath * 1.5, 16.0), M_EMI_CYAN, 10)
                buf.sculpt_ellipsoid((0.0, 0.0, 9.5), (11.0, 13.5, 8.5), M_EMI_VIOLET, 11)
                for sx in (-1.0, 1.0):
                    buf.sculpt_ellipsoid((sx * 44.0, 26.0 + sx * breath * 3.0, 4.5), (13.0, 15.0, 9.0), M_GOLD if sx > 0 else M_OBSIDIAN, 15 + int(sx > 0), local_rot=rot_z(sx * 28.0), relief=sc.RELIEF_FLUTED_ARMOR)
                    buf.sculpt_ellipsoid((sx * 38.0, -30.0, 3.5), (11.5, 13.0, 8.0), M_OBSIDIAN if sx > 0 else M_GOLD, 17 + int(sx > 0), local_rot=rot_z(-sx * 22.0))
                    buf.add_spline_tube([(sx * 28.0, -34.0, 3.5), (sx * 52.0, -60.0, 0.0)], [3.8, 0.85], None, mat_id=M_VESTMENT, part_id=20 + int(sx > 0), n_rings=6, n_sides=8)
                buf.add_spline_tube([(0.0, 34.0, 2.0), (0.0, 62.0, -2.0)], [4.2, 0.75], None, mat_id=M_GOLD, part_id=24, n_rings=6, n_sides=8)

                def _sev_wo_l(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 10.0), (76, 240, 255), (214, 66, 255), rays=10, radius_px=52, phase=_ph, thickness=2)

                post_fn = _sev_wo_l

            elif row == 2:
                # Row 2: Right Wing Organ — Colossal Gilded Multi-Ring Doomsday Astrolabe-Seraph!
                R_a1 = rot_z(math.degrees(ph)) @ rot_x(26.0)
                R_a2 = rot_y(math.degrees(-ph * 0.5)) @ rot_x(-34.0)
                R_a3 = rot_x(58.0) @ rot_z(math.degrees(ph * 1.5))

                for sw in (-1.0, 1.0):
                    _add_nihilus_seraph_wing(
                        buf, (sw * 20.0, 5.0, -9.0), (sw * 39.0, 21.0, -13.0), (sw * 56.0, 30.0, -15.0),
                        side=sw, mat_arm=M_GOLD, mat_covert=M_OBSIDIAN, mat_primary=M_CRIMSON,
                        mat_vein_emi=M_EMI_CRIMSON, part_base=10 if sw < 0 else 20,
                        n_feathers=6, feather_len=17.5, feather_w=4.0, arm_radii=(3.3, 2.4, 0.90), spur_scale=1.35,
                        down_vec=(0.0, -1.0, -0.15), vein_flare=True,
                    )
                # Triple Interlocking Gilded Bone & Obsidian Planetary Gyroscope Gear Rings!
                buf.add_toothed_gear_ring((0.0, 0.0, 0.0), 39.5, 47.0, 3.8, 14, 0, M_GOLD, 30, rot_mat=R_a1, phase_rad=ph)
                buf.add_toothed_gear_ring((0.0, 0.0, 0.0), 27.5, 34.0, 3.1, 10, 4, M_OBSIDIAN, 31, rot_mat=R_a2, phase_rad=-ph * 0.5)
                _add_ring_tube(buf, (0.0, 0.0, 0.0), 20.5, 2.1, 1.6, M_EMI_CRIMSON, 32, rot_mat=R_a3, segs=22)
                for ci in range(4):
                    ca = ci * math.pi * 0.5
                    buf.add_spline_tube(
                        [(math.cos(ca) * 44.0, math.sin(ca) * 44.0, 0.0), (math.cos(ca) * 66.0, math.sin(ca) * 66.0, 0.0)],
                        [3.8, 0.55], None, mat_id=M_BONE, part_id=34 + ci, n_rings=6, n_sides=8,
                    )
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (14.5 + breath * 1.2, 14.5 + breath * 1.2, 14.5), M_EMI_CRIMSON, 40)
                buf.sculpt_ellipsoid((0.0, 0.0, 9.5), (6.5, 6.5, 5.5), M_EMI_WHITEHOT, 41)

            else:
                # Row 3: Right Wing Organ — Severed Broken Astrolabe Socket!
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (19.5 + breath * 1.5, 19.5 + breath * 1.5, 16.0), M_EMI_CRIMSON, 10)
                buf.sculpt_ellipsoid((0.0, 0.0, 9.5), (10.5, 10.5, 8.5), M_EMI_VIOLET, 11)
                for si in range(4):
                    a0 = si * 1.57 + 0.35
                    _add_ring_tube(buf, (math.cos(a0) * 14.0, math.sin(a0) * 14.0, 2.5), 46.0, 3.6, 2.6, M_GOLD if si % 2 == 0 else M_OBSIDIAN, 15 + si, rot_mat=rot_z(si * 18.0), segs=8, arc_start=a0, arc_span=1.05)

                def _sev_wo_r(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 10.0), (255, 34, 98), (214, 66, 255), rays=10, radius_px=52, phase=_ph, thickness=2)

                post_fn = _sev_wo_r

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "boss_x0_nihilus_wing_organ", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 6. MAIN CHEST CORE — SINGULARITY HEART (16x24 of 136x136 = 2176x3264)
#    True 3D 24-View Obsidian Rib-Cathedral Cage + Singularity Heart:
#      - Cols 0..5  : Quad-Locked 4-Chain Sealed Core (0 hands broken — Violet/Crimson/Emerald/Cyan locks!)
#      - Cols 6..9  : Cracking Straining Seal Core (1..3 hands broken — plates splitting, magma cracks!)
#      - Cols 10..14: Unsealed Exposed Bleeding Singularity Heart (4/4 hands broken!)
#      - Col  15    : Ruptured Collapsing Core (hypernova overload!)
# ==============================================================================
def _build_core_scene(col: int) -> tuple[sc.SculptScene, dict]:
    scene = sc.SculptScene()
    is_sealed = col <= 5
    is_crack = 6 <= col <= 9
    is_heart = 10 <= col <= 14
    is_collapse = col == 15

    if is_sealed:
        ph = (col / 6.0) * math.tau
        pulse = math.sin(ph)
        # Obsidian rib-cathedral core vault locked by 4 glowing hand-color chains!
        scene.sculpt_ellipsoid((0.0, 0.0, 0.0), (31.0, 35.5, 26.5), M_OBSIDIAN, 10, relief=sc.RELIEF_FLUTED_ARMOR)
        _add_ring_tube(scene, (0.0, 0.0, 0.0), 42.0, 3.8, 3.0, M_OBSIDIAN, 11, segs=22)
        for pi in range(8):
            pa = pi * math.tau / 8.0
            R_p = rot_z(math.degrees(pa)) @ rot_y(18.0)
            scene.sculpt_ellipsoid(
                (math.cos(pa) * 18.0, math.sin(pa) * 20.5, 14.5), (15.5, 18.0, 8.8),
                M_OBSIDIAN if pi % 2 == 0 else M_VESTMENT, 12 + pi, local_rot=R_p, relief=sc.RELIEF_FLUTED_ARMOR,
            )
            scene.sculpt_ellipsoid(
                (math.cos(pa) * 18.0, math.sin(pa) * 20.5, -14.5), (15.5, 18.0, 8.8),
                M_OBSIDIAN if pi % 2 == 1 else M_VESTMENT, 20 + pi, local_rot=R_p, relief=sc.RELIEF_FLUTED_ARMOR,
            )
            scene.add_spline_tube(
                [(math.cos(pa) * 38.0, math.sin(pa) * 40.0, 0.0), (math.cos(pa) * 54.0, math.sin(pa) * 55.0, 0.0)],
                [3.8, 0.6], None, mat_id=M_GOLD if pi % 2 == 0 else M_BONE, part_id=30 + pi, n_rings=6, n_sides=7,
            )
        # 4 Distinct Hand-Linked Diagonal Seal Chains & Glowing Padlock Nodes!
        # LL(225° Violet), LR(315° Crimson), UL(135° Emerald), UR(45° Cyan)
        lock_specs = [
            (math.radians(225.0), M_EMI_VIOLET),
            (math.radians(315.0), M_EMI_CRIMSON),
            (math.radians(135.0), M_EMI_EMERALD),
            (math.radians(45.0), M_EMI_CYAN),
        ]
        for li, (la, lmat) in enumerate(lock_specs):
            ca, sa = math.cos(la), math.sin(la)
            scene.add_spline_tube(
                [(ca * 44.0, sa * 44.0, -14.0), (ca * 32.0, sa * 32.0, 18.0), (ca * 14.0, sa * 14.0, 29.0)],
                [3.2, 3.6, 3.2], None, mat_id=M_GOLD, part_id=40 + li, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=8,
            )
            scene.sculpt_ellipsoid((ca * 26.0, sa * 26.0, 22.0), (5.0 + pulse * 0.4, 5.0 + pulse * 0.4, 3.8), lmat, 45 + li)
            scene.sculpt_ellipsoid((ca * 26.0, sa * 26.0, -22.0), (4.6, 4.6, 3.5), lmat, 49 + li)
        _add_ring_tube(scene, (0.0, 0.0, 22.0), 18.5, 3.2, 2.4, M_GOLD, 54, segs=18)
        scene.sculpt_ellipsoid((0.0, 0.0, 27.0), (9.5, 11.5, 6.2), M_OBSIDIAN, 55, relief=sc.RELIEF_FLUTED_ARMOR)
        scene.sculpt_ellipsoid((0.0, 0.0, 31.8), (3.6, 5.8 + 0.6 * abs(pulse), 2.4), M_EMI_VIOLET, 56)

    elif is_crack:
        u_c = (col - 6) / 3.0
        ph = 1.2 + u_c * math.pi
        pulse = math.sin(ph * 2.0)
        split = 6.5 + u_c * 4.5 + 1.4 * abs(pulse)
        # Glowing molten heart emerging through cracking Voronoi-basalt vault plates!
        scene.sculpt_ellipsoid((0.0, 0.0, 0.0), (21.5 + pulse * 1.4, 24.5 + pulse * 1.4, 20.5), M_EMI_CRIMSON, 10)
        scene.sculpt_ellipsoid((0.0, 0.0, 11.5), (10.5, 13.5, 8.5), M_EMI_WHITEHOT, 11)
        for pi in range(8):
            pa = pi * math.tau / 8.0 + 0.14
            R_p = rot_z(math.degrees(pa)) @ rot_y(36.0)
            scene.sculpt_ellipsoid(
                (math.cos(pa) * (20.0 + split), math.sin(pa) * (21.5 + split), 11.0 if pi % 2 == 0 else -11.0),
                (13.5, 15.0, 7.8), M_OBSIDIAN, 12 + pi, local_rot=R_p, relief=sc.RELIEF_VORONOI_BASALT,
            )
            scene.sculpt_ellipsoid((math.cos(pa) * (30.0 + split), math.sin(pa) * (31.0 + split), 4.0), (5.2, 5.2, 4.5), M_GOLD, 22 + pi)
            scene.add_spline_tube(
                [(math.cos(pa) * (35.0 + split), math.sin(pa) * (36.0 + split), 2.0), (math.cos(pa) * (45.0 + split), math.sin(pa) * (46.0 + split), -1.0)],
                [3.0, 0.5], None, mat_id=M_BONE, part_id=32 + pi, n_rings=5, n_sides=7,
            )

    elif is_heart:
        ph = ((col - 10) / 5.0) * math.tau
        hb = 1.0 + 0.11 * math.sin(ph * 2.0)
        # Unsealed Bleeding Singularity Heart framed by blown-back cathedral ribs & accretion rings!
        for pi in range(4):
            pa = pi * math.pi * 0.5 + 0.78
            scene.add_spline_tube(
                [(math.cos(pa) * 23.0, math.sin(pa) * 25.0, -7.0),
                 (math.cos(pa) * 42.0, math.sin(pa) * 44.0, -2.0),
                 (math.cos(pa) * 53.0, math.sin(pa) * 54.0, 5.0)],
                [5.0, 3.4, 0.75], None, mat_id=M_OBSIDIAN if pi % 2 == 0 else M_GOLD, part_id=10 + pi, relief=sc.RELIEF_BONE_VEIN, n_rings=8, n_sides=7,
            )
        R_acc = rot_x(58.0) @ rot_y(16.0) @ rot_z(math.degrees(ph))
        _add_ring_tube(scene, (0.0, 0.0, 0.0), 47.0, 3.0, 2.0, M_GOLD, 16, rot_mat=R_acc, segs=24)
        _add_ring_tube(scene, (0.0, 0.0, 0.0), 38.0, 2.2, 1.7, M_EMI_CRIMSON, 17, rot_mat=R_acc, segs=22)
        _add_ring_tube(scene, (0.0, 0.0, 0.0), 41.0, 1.9, 1.5, M_EMI_VIOLET, 18, rot_mat=rot_x(-44.0) @ rot_z(math.degrees(-ph)), segs=20, arc_start=ph, arc_span=4.3)
        # Beating Singularity Heart Chambers (3D symmetric back & front arterial veins!)
        scene.sculpt_ellipsoid((0.0, 2.0, 0.0), (22.0 * hb, 27.5 * hb, 21.0 * hb), M_CRIMSON, 20, relief=sc.RELIEF_BONE_VEIN)
        scene.sculpt_ellipsoid((-7.5, 8.5, 6.5), (12.5 * hb, 15.0 * hb, 12.0), M_OBSIDIAN, 21, relief=sc.RELIEF_BONE_VEIN)
        scene.sculpt_ellipsoid((7.5, 6.5, 7.5), (11.5 * hb, 14.0 * hb, 11.5), M_CRIMSON, 22, relief=sc.RELIEF_BONE_VEIN)
        for sx in (-1.0, 1.0):
            scene.add_spline_tube([(sx * 3.0, 20.0, 12.5), (sx * 13.5, 6.0, 16.5), (sx * 6.0, -17.0, 14.0)], [2.1, 1.6, 0.65], None, mat_id=M_EMI_CRIMSON, part_id=23, n_rings=7, n_sides=7)
            scene.add_spline_tube([(sx * 3.0, 20.0, -12.5), (sx * 13.5, 6.0, -16.5), (sx * 6.0, -17.0, -14.0)], [2.1, 1.6, 0.65], None, mat_id=M_EMI_CRIMSON, part_id=27, n_rings=7, n_sides=7)
        scene.sculpt_ellipsoid((0.0, -2.0, 13.5), (12.2 * hb, 15.0 * hb, 9.0), M_EMI_CRIMSON, 24)
        scene.sculpt_ellipsoid((0.0, -2.0, 19.0), (8.2 * hb, 10.6 * hb, 6.0), M_OBSIDIAN, 25)
        scene.sculpt_ellipsoid((0.0, -2.0, 22.8), (2.5 * hb, 6.8 * hb, 3.4), M_EMI_WHITEHOT, 26)

    else:
        # Col 15: Ruptured Collapsing Hypernova Core!
        ph = 5.4
        scene.sculpt_ellipsoid((0.0, 0.0, 0.0), (23.0, 23.0, 22.0), M_EMI_WHITEHOT, 10)
        scene.sculpt_ellipsoid((0.0, 0.0, 16.5), (12.5, 12.5, 7.5), M_OBSIDIAN, 11)
        scene.sculpt_ellipsoid((0.0, 0.0, 22.0), (3.0, 8.2, 4.0), M_EMI_WHITEHOT, 12)
        for ri in range(10):
            ra = ri * math.tau / 10.0 + 0.3
            r_tip = 54.0 if ri % 2 == 0 else 42.0
            scene.add_ornate_blade(
                (math.cos(ra) * 20.0, math.sin(ra) * 20.0, 0.0),
                (math.cos(ra) * r_tip, math.sin(ra) * r_tip, -2.0),
                4.4 if ri % 2 == 0 else 3.2, 2.0,
                M_EMI_CRIMSON if ri % 2 == 0 else M_GOLD, M_EMI_WHITEHOT, M_GOLD,
                13 + ri, side_hint=(0.0, 0.0, 1.0), guard_span=0.0,
            )
        _add_ring_tube(scene, (0.0, 0.0, 0.0), 42.0, 2.4, 1.8, M_EMI_VIOLET, 26, rot_mat=rot_x(44.0), segs=20, arc_start=0.5, arc_span=4.2)
        _add_ring_tube(scene, (0.0, 0.0, 0.0), 42.0, 2.2, 1.7, M_EMI_CYAN, 27, rot_mat=rot_x(-44.0), segs=20, arc_start=2.2, arc_span=4.2)

    meta = {"is_crack": is_crack, "is_collapse": is_collapse, "ph": ph}
    return scene, meta


def _bake_core_cols(col_start: int, col_end: int, ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, int, Image.Image, Image.Image, Image.Image]:
    """Parallel column-chunk worker for 16x24 (136x136) Main Singularity Chest Core."""
    fw = fh = 136
    n_cols = col_end - col_start
    alb_c = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))
    nrm_c = Image.new("RGBA", (fw * n_cols, fh * 24), (128, 128, 255, 0))
    emi_c = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))

    for ci_loc, col in enumerate(range(col_start, col_end)):
        scene, meta = _build_core_scene(col)
        swaps = {sc.RELIEF_VORONOI_BASALT: M_EMI_CRIMSON} if meta["is_crack"] else None

        for row_idx, yaw_deg, pitch_deg in VIEWS_24:
            buf = sc.SculptBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=67.5)
            buf.set_camera_yaw(yaw_deg)
            scene.render_to(buf)

            post_fn: Callable | None = None
            if meta["is_crack"] or meta["is_collapse"]:
                def _core_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _m=meta) -> None:
                    if _m["is_collapse"]:
                        _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 12.0), (255, 92, 168), (255, 252, 244), rays=10, radius_px=42, phase=_m["ph"], thickness=2)
                    else:
                        _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 10.0), (255, 42, 108), (255, 246, 210), rays=8, radius_px=38, phase=_m["ph"], thickness=2)
                post_fn = _core_post

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, pattern_swaps=swaps, post_paint_fn=post_fn,
            )
            alb_c.paste(a, (ci_loc * fw, row_idx * fh))
            nrm_c.paste(n, (ci_loc * fw, row_idx * fh))
            emi_c.paste(e, (ci_loc * fw, row_idx * fh))

    return "core_chunk", col_start, alb_c, nrm_c, emi_c


# ==============================================================================
# 7. ANATOMICAL X-RAY VOID-FLESH SKELETAL ARM BONE & GOTHIC JOINT KIT
#    (4x2 of 80x80 = 320x160 — Matches X-Ray Hands + Gothic Cathedral Torso!)
#    Row 0 (Intact):
#      Col 0: Gothic Obsidian-Gold Spiked Shoulder Pauldron Socket
#      Col 1: Upper Arm — X-Ray Dark-Navy Void-Flesh + Single Thick Humerus Shaft
#      Col 2: Articulated Skeletal Elbow Condyle Hinge Joint + Spiked Obsidian-Gold Guard
#      Col 3: Forearm — X-Ray Dark-Navy Void-Flesh + Twin Parallel Radius & Ulna Shafts
#    Row 1 (Severed/Broken):
#      Cols 0..3: Fractured Void-Flesh & Shattered Slate-Bone Splinters!
# ==============================================================================
def _bake_vertebra_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 80
    alb_s = Image.new("RGBA", (fw * 4, fh * 2), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 4, fh * 2), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 4, fh * 2), (0, 0, 0, 0))

    for row in range(2):
        for col in range(4):
            sf, sb, sm = sc.SculptScene(), sc.SculptScene(), sc.SculptScene()
            buf = sc.SculptBuffer(fw, fh, pitch_deg=6.0, foot_row_from_bottom=39.5)
            buf.set_camera_yaw(0.0)
            ph = (col / 4.0) * math.tau

            if row == 0:
                if col == 0:
                    # COL 0: Gothic Obsidian-Gold Spiked Shoulder Ball-Socket gripping proximal Humerus head!
                    sf.sculpt_capsule((0.0, -19.5, 0.0), (0.0, 17.5, 0.0), 11.8, 13.2, M_VOID_FLESH, 1)
                    _sculpt_xray_bone_segment(sb, np.array([0.0, -19.0, 0.0], dtype=np.float32), np.array([0.0, 12.0, 0.0], dtype=np.float32), 4.4, 3.8, 7.2, 10)
                    sb.sculpt_ellipsoid((0.0, 12.0, 0.0), (8.0, 7.8, 7.0), M_SKEL_BONE, 10)
                    # Fluted obsidian-gold Gothic shoulder socket collar & dual armor spurs
                    _add_ring_tube(sm, (0.0, -7.5, 0.0), 15.2, 3.0, 2.5, M_OBSIDIAN, 20, rot_mat=rot_x(86.0), segs=18)
                    _add_ring_tube(sm, (0.0, -13.0, 0.0), 14.2, 1.9, 1.6, M_GOLD, 21, rot_mat=rot_x(86.0), segs=18)
                    _add_ring_tube(sm, (0.0, 7.0, 0.0), 15.8, 2.8, 2.4, M_OBSIDIAN, 22, rot_mat=rot_x(86.0), segs=18)
                    for sx in (-1.0, 1.0):
                        sm.add_spline_tube([(sx * 13.5, -3.5, 0.0), (sx * 23.5, 5.5, -1.5), (sx * 27.5, 15.5, -2.5)], [3.4, 2.1, 0.45], None, mat_id=M_OBSIDIAN, part_id=24 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=6, n_sides=7)
                        sm.add_spline_tube([(sx * 13.5, -10.5, 1.0), (sx * 21.5, -15.0, 0.0)], [2.3, 0.5], None, mat_id=M_GOLD, part_id=26 + int(sx > 0), n_rings=5, n_sides=6)
                    sm.sculpt_ellipsoid((0.0, -9.8, 11.2), (2.5, 3.2, 1.5), M_GOLD, 28)

                elif col == 1:
                    # COL 1: Upper Arm — Continuous X-Ray Dark-Navy Void-Flesh + Single Thick Humerus Bone Shaft!
                    sf.sculpt_capsule((0.0, -21.0, 0.0), (0.0, 21.0, 0.0), 11.2, 11.8, M_VOID_FLESH, 1)
                    _sculpt_xray_bone_segment(sb, np.array([0.0, -21.5, 0.0], dtype=np.float32), np.array([0.0, 21.5, 0.0], dtype=np.float32), 5.8, 4.1, 6.0, 10)
                    # Sleek Gothic obsidian-gold mid-humerus vambrace band (zero bulbous neon balls!)
                    _add_ring_tube(sm, (0.0, 0.0, 0.0), 13.6, 2.3, 1.9, M_OBSIDIAN, 20, rot_mat=rot_x(88.0), segs=18)
                    _add_ring_tube(sm, (0.0, 3.2, 0.0), 13.0, 1.2, 1.05, M_GOLD, 21, rot_mat=rot_x(88.0), segs=18)
                    _add_ring_tube(sm, (0.0, -3.2, 0.0), 13.0, 1.2, 1.05, M_GOLD, 22, rot_mat=rot_x(88.0), segs=18)
                    for sx in (-1.0, 1.0):
                        sm.add_spline_tube([(sx * 13.0, 0.0, 0.0), (sx * 20.5, -6.5, -1.0)], [2.1, 0.45], None, mat_id=M_OBSIDIAN, part_id=24 + int(sx > 0), n_rings=5, n_sides=6)

                elif col == 2:
                    # COL 2: Articulated Skeletal Elbow Condyle Hinge Joint + Spiked Gothic Elbow Guard!
                    sf.sculpt_capsule((0.0, -19.5, 0.0), (0.0, 19.5, 0.0), 12.2, 12.2, M_VOID_FLESH, 1)
                    sf.sculpt_ellipsoid((0.0, 0.0, 0.0), (15.4, 14.4, 12.0), M_VOID_FLESH, 1)
                    # Upper humerus trochlea condyle + lower olecranon socket with crisp dark joint space!
                    _sculpt_xray_bone_segment(sb, np.array([0.0, 4.2, 0.0], dtype=np.float32), np.array([0.0, 20.5, 0.0], dtype=np.float32), 6.4, 4.2, 4.8, 10)
                    _sculpt_xray_bone_segment(sb, np.array([-5.0, -20.5, 0.0], dtype=np.float32), np.array([-4.4, -4.2, 0.0], dtype=np.float32), 3.3, 2.7, 4.2, 11)
                    _sculpt_xray_bone_segment(sb, np.array([5.0, -20.5, 0.0], dtype=np.float32), np.array([4.4, -4.2, 0.0], dtype=np.float32), 3.6, 3.0, 4.5, 12)
                    # Spiked obsidian-gold Gothic elbow couter armor framing the skeletal hinge!
                    _add_ring_tube(sm, (0.0, 0.0, 0.0), 16.0, 2.7, 2.1, M_OBSIDIAN, 20, rot_mat=rot_x(86.0), segs=18)
                    _add_ring_tube(sm, (0.0, 0.0, 0.0), 17.0, 1.35, 1.15, M_GOLD, 21, rot_mat=rot_x(86.0), segs=18)
                    for sx in (-1.0, 1.0):
                        sm.add_spline_tube([(sx * 15.0, 1.5, 0.0), (sx * 25.5, 8.5, -1.5), (sx * 29.0, 15.5, -2.5)], [3.0, 1.8, 0.42], None, mat_id=M_OBSIDIAN, part_id=22 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=6, n_sides=7)
                        sm.add_spline_tube([(sx * 14.5, -2.0, 0.5), (sx * 23.5, -10.0, -1.0)], [2.4, 0.45], None, mat_id=M_GOLD, part_id=24 + int(sx > 0), n_rings=5, n_sides=6)
                    sm.sculpt_ellipsoid((0.0, 0.0, 11.4), (2.3, 2.8, 1.4), M_EMI_VIOLET, 28)

                else:
                    # COL 3: Forearm — Continuous X-Ray Dark-Navy Void-Flesh + TWIN PARALLEL RADIUS & ULNA SHAFTS!
                    # Matches the exact twin-bone forearm base of the 4 X-Ray Skeletal Hands (Image 2)!
                    sf.sculpt_capsule((-5.0, -24.5, 0.0), (-5.0, 24.5, 0.0), 5.8, 6.0, M_VOID_FLESH, 1)
                    sf.sculpt_capsule((5.0, -24.5, 0.0), (5.0, 24.5, 0.0), 6.2, 6.5, M_VOID_FLESH, 1)
                    sf.sculpt_ellipsoid((0.0, 0.0, 0.0), (11.0, 24.0, 6.0), M_VOID_FLESH, 1)
                    # Twin parallel Slate-Ash Radius (right, thicker) & Ulna (left, sleeker)
                    _sculpt_xray_bone_segment(sb, np.array([5.2, -24.0, 0.0], dtype=np.float32), np.array([5.4, 24.0, 0.0], dtype=np.float32), 3.4, 2.6, 3.6, 10)
                    _sculpt_xray_bone_segment(sb, np.array([-5.4, -24.0, 0.0], dtype=np.float32), np.array([-5.4, 24.0, 0.0], dtype=np.float32), 2.8, 2.1, 3.0, 11)
                    # Subtle Gothic iron-gold forearm cuff ring
                    _add_ring_tube(sm, (0.0, 0.0, 0.0), 13.4, 1.85, 1.55, M_IRON, 20, rot_mat=rot_x(88.0), segs=18)
                    _add_ring_tube(sm, (0.0, 0.0, 0.0), 14.1, 0.95, 0.85, M_GOLD, 21, rot_mat=rot_x(88.0), segs=18)

                _render_xray_3pass(buf, sf, sb, sm)
                post_fn: Callable | None = lambda a, e, rb: _paint_xray_bone_inner_ink(a, e, rb)
            else:
                # ROW 1 (Severed / Broken Arm Segments): Fractured Void-Flesh & Shattered Bone Splinters!
                tilt_b = -10.0 + col * 7.0
                R_br = rot_z(tilt_b)
                def bp(x: float, y: float, z: float) -> np.ndarray:
                    return R_br @ np.array([x, y, z], dtype=np.float32)

                sf.sculpt_capsule(tuple(bp(0.0, -24.0, 0.0)), tuple(bp(0.0, -4.0, 0.0)), 10.0, 11.5, M_VOID_FLESH, 1)
                sf.sculpt_capsule(tuple(bp(2.0, 6.0, 0.0)), tuple(bp(-1.0, 24.0, 0.0)), 9.5, 10.5, M_VOID_FLESH, 2)
                _sculpt_xray_bone_segment(sb, bp(-4.0, -23.0, 0.0), bp(-5.5, -2.0, 0.0), 2.8, 2.3, 3.4, 10)
                _sculpt_xray_bone_segment(sb, bp(4.5, 5.0, 0.0), bp(3.0, 23.0, 0.0), 3.2, 2.5, 3.5, 11)
                sm.sculpt_ellipsoid(tuple(bp(0.0, 1.0, 0.0)), (7.2, 5.8, 5.4), M_EMI_VIOLET, 20)
                sm.sculpt_ellipsoid(tuple(bp(0.0, 1.0, 4.0)), (3.8, 3.0, 3.0), M_OBSIDIAN, 21)
                for sx in (-1.0, 1.0):
                    sm.add_spline_tube([tuple(bp(sx * 10.0, -6.0, 0.0)), tuple(bp(sx * 20.0, -14.0, -1.0))], [2.2, 0.4], None, mat_id=M_OBSIDIAN if sx < 0 else M_GOLD, part_id=24 + int(sx > 0), n_rings=5, n_sides=6)
                _render_xray_3pass(buf, sf, sb, sm)

                def _sev_arm(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_xray_bone_inner_ink(albedo, emissive, rb)
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 1.0, 4.0), (196, 46, 255), (242, 188, 255), rays=6, radius_px=18, phase=_ph)

                post_fn = _sev_arm

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=(7, 10, 24), post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "boss_x0_nihilus_vertebra", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 8. BESPOKE PROJECTILE SHEET (6x8 of 48x48 = 288x384)
# ==============================================================================
def _bake_projectile_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 48
    alb_s = Image.new("RGBA", (fw * 6, fh * 8), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 6, fh * 8), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 6, fh * 8), (0, 0, 0, 0))

    for r_idx, (_dk, _dl, yaw_deg) in enumerate(TURNAROUND_DIRS):
        for c_idx in range(6):
            ph = c_idx / 6.0 * math.tau
            pulse = 1.0 + 0.08 * math.sin(ph)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=8.5, foot_row_from_bottom=23.5)
            buf.set_camera_yaw(yaw_deg)

            R_tilt = rot_x(34.0) @ rot_y(math.degrees(ph))
            buf.sculpt_ellipsoid((0.0, 0.0, 2.0), (5.0 * pulse, 5.0 * pulse, 5.0 * pulse), M_EMI_CRIMSON, 10)
            buf.sculpt_ellipsoid((0.0, 0.0, 5.2), (3.1, 3.1, 2.5), M_OBSIDIAN, 11)
            buf.sculpt_ellipsoid((0.0, 0.0, 6.8), (1.1, 2.4, 1.4), M_EMI_WHITEHOT, 12)
            _add_ring_tube(buf, (0.0, 0.0, 1.5), 8.2, 1.1, 0.9, M_GOLD, 13, rot_mat=R_tilt, segs=16)
            buf.add_ornate_blade((0.0, 0.0, 4.0), (0.0, 0.0, 15.5), 2.8, 1.2, M_EMI_VIOLET, M_EMI_WHITEHOT, M_GOLD, 14, side_hint=(1.0, 0.0, 0.0), guard_span=0.0)
            for sw in (-1.0, 1.0):
                buf.add_ornate_blade((sw * 3.5, 0.0, 0.5), (sw * 11.5, 0.0, -11.5), 2.4, 0.9, M_CRIMSON, M_EMI_CRIMSON, M_GOLD, 16 + int(sw > 0), side_hint=(0.0, 1.0, 0.0), guard_span=0.0)
            for si in range(3):
                sa = ph + si * math.tau / 3.0
                buf.sculpt_ellipsoid((math.cos(sa) * 5.2, math.sin(sa) * 5.2, -7.5 - si * 2.2), (1.7, 1.7, 2.0), M_EMI_VIOLET if si % 2 else M_GOLD, 20 + si)

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK,
            )
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    return "vfx_boss_x0_nihilus_singularity_eye", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 9. SEAMLESS COLOSSAL DEATHRAY BEAM TRIO (128x256 seamless along Y!)
# ==============================================================================
def _bake_deathray_beam_trio(ramps: dict) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    """Bake 128x256 seamless vertical pixel-art deathray beam trio (x[0..13] & x[114..127] alpha=0)."""
    W, H = 128, 256
    ys = np.arange(H, dtype=np.float32)[:, None]
    xs = np.arange(W, dtype=np.float32)[None, :]
    # 2px stepped vertical coordinate for authentic crisp pixel-art clusters that wrap cleanly!
    ys_q = (np.arange(H, dtype=np.int32) // 2 * 2)[:, None].astype(np.float32)
    xs_q = (np.arange(W, dtype=np.int32) // 2 * 2)[None, :].astype(np.float32)

    theta = (ys / float(H)) * math.tau
    theta_q = (ys_q / float(H)) * math.tau
    cx = 63.5
    dx = xs - cx
    dx_q = xs_q - cx
    adx = np.abs(dx)
    adx_q = np.abs(dx_q)

    # Active horizontal beam bounds strictly inside x in [15..112] (so outline stays within [14..113])
    col_r = 28.5 + 2.4 * np.sin(2.0 * theta_q) + 1.4 * np.cos(5.0 * theta_q)
    shroud_r = 35.5 + 3.2 * np.sin(3.0 * theta_q + 0.6) + 2.0 * np.cos(7.0 * theta_q)

    albedo = np.zeros((H, W, 4), dtype=np.uint8)
    emissive = np.zeros((H, W, 4), dtype=np.uint8)

    # Layer 1: Dark Obsidian-Violet Undulating Shroud Aura (non-emissive outer contrast sheath!)
    in_shroud = (adx_q <= shroud_r) & (xs >= 15) & (xs <= 112)
    shroud_shade = 0.45 + 0.35 * np.sin(4.0 * theta_q + dx_q * 0.16) - (adx / 42.0) * 0.35
    r_obs = np.asarray(ramps[M_OBSIDIAN], dtype=np.uint8)
    r_ves = np.asarray(ramps[M_VESTMENT], dtype=np.uint8)
    sh_band = np.clip(np.floor(shroud_shade * 5.0).astype(np.int32), 0, 4)
    use_ves = ((adx_q + np.sin(3.0 * theta_q) * 4.0) > 29.0)
    albedo[in_shroud & (~use_ves), :3] = r_obs[sh_band[in_shroud & (~use_ves)]]
    albedo[in_shroud & use_ves, :3] = r_ves[sh_band[in_shroud & use_ves]]
    albedo[in_shroud, 3] = 255

    # Layer 2: Blazing 6-Tone Crimson-Magenta Helical Plasma Waves (x ~ 32..52 & 76..95)
    in_col = (adx_q <= col_r) & (xs >= 15) & (xs <= 112)
    # Cylindrical base lighting + chevron pressure ripples
    cyl_lit = np.sqrt(np.maximum(0.05, 1.0 - (dx / 32.0) ** 2))
    chevron = 0.20 * np.cos(8.0 * theta_q - adx_q * 0.24)
    col_sv = np.clip(cyl_lit * 0.72 + chevron + 0.12, 0.0, 1.0)
    col_band = np.clip(np.floor(col_sv * 5.6).astype(np.int32), 0, 5)
    r_crim = np.asarray(ramps[M_CRIMSON], dtype=np.uint8)
    r_ecrim = np.asarray(ramps[M_EMI_CRIMSON], dtype=np.uint8)
    r_evio = np.asarray(ramps[M_EMI_VIOLET], dtype=np.uint8)
    r_gold = np.asarray(ramps[M_GOLD], dtype=np.uint8)
    r_wht = np.asarray(ramps[M_EMI_WHITEHOT], dtype=np.uint8)

    albedo[in_col, :3] = r_crim[col_band[in_col]]
    albedo[in_col, 3] = 255
    # Inner plasma bands emit subtly at bright wave crests
    emit_col = in_col & (col_band >= 3)
    emissive[emit_col, :3] = r_crim[col_band[emit_col]]
    emissive[emit_col, 3] = 255

    # Braided Double-Helix Plasma Streams wrapping seamlessly along Y!
    h1_x = 18.5 * np.sin(2.0 * theta_q)
    h2_x = 18.5 * np.sin(2.0 * theta_q + math.pi)
    h3_x = 24.0 * np.sin(4.0 * theta_q + 0.8)
    front_h1 = np.cos(2.0 * theta_q) >= 0.0
    front_h2 = np.cos(2.0 * theta_q + math.pi) >= 0.0

    m_h1 = in_col & (np.abs(dx - h1_x) <= 3.6) & (front_h1 | (adx > 13.0))
    m_h2 = in_col & (np.abs(dx - h2_x) <= 3.6) & (front_h2 | (adx > 13.0))
    m_h3 = in_col & (np.abs(dx - h3_x) <= 2.1)

    albedo[m_h3, :3] = r_evio[3]
    emissive[m_h3, :3] = r_evio[3]
    emissive[m_h3, 3] = 255

    albedo[m_h1, :3] = np.where((np.abs(dx - h1_x) <= 1.6)[m_h1, None], r_ecrim[4], r_ecrim[2])
    emissive[m_h1, :3] = albedo[m_h1, :3]
    emissive[m_h1, 3] = 255

    albedo[m_h2, :3] = np.where((np.abs(dx - h2_x) <= 1.6)[m_h2, None], r_evio[4], r_evio[2])
    emissive[m_h2, :3] = albedo[m_h2, :3]
    emissive[m_h2, 3] = 255

    # Layer 3: White-Pink / Gold Pixel-Stepped Annihilation Core (x ~ 52..75)
    core_rim_r = 11.4 + 1.4 * np.sin(4.0 * theta_q)
    core_hot_r = 6.4 + 1.4 * np.cos(8.0 * theta_q)
    in_core_rim = (adx <= core_rim_r)
    in_core_hot = (adx <= core_hot_r)
    # Crisp periodic Mach-diamond shock nodes along Y (32px period -> 8 nodes in 256px!)
    y_mod = (ys % 32.0) - 16.0
    mach_node = (adx * 0.55 + np.abs(y_mod) * 0.42) < 5.6

    albedo[in_core_rim, :3] = r_ecrim[4]
    emissive[in_core_rim, :3] = r_ecrim[4]
    emissive[in_core_rim, 3] = 255
    albedo[in_core_rim, 3] = 255

    gold_rim = in_core_rim & (~in_core_hot) & ((np.sin(6.0 * theta_q) + np.cos(adx * 0.6)) > 0.25)
    albedo[gold_rim, :3] = r_gold[4]
    emissive[gold_rim, :3] = r_gold[4]

    albedo[in_core_hot, :3] = r_wht[2]
    emissive[in_core_hot, :3] = r_wht[2]
    albedo[in_core_hot, 3] = 255
    emissive[in_core_hot, 3] = 255

    albedo[mach_node, :3] = (255, 250, 224)
    emissive[mach_node, :3] = (255, 250, 224)
    albedo[mach_node, 3] = 255
    emissive[mach_node, 3] = 255

    # Layer 4: Chaotic Crackling Periodic Pixel Lightning Sheath (x ~ 16..34 and 93..111)
    def _bolt(ph_arr: np.ndarray, seed: float) -> np.ndarray:
        return (
            0.46 * np.sin(3.0 * ph_arr + seed)
            + 0.30 * np.cos(7.0 * ph_arr + seed * 1.9)
            + 0.22 * np.sin(13.0 * ph_arr + seed * 0.7)
            + 0.16 * np.cos(19.0 * ph_arr + seed * 2.3)
        )

    arc_l1 = -34.0 + 9.5 * _bolt(theta_q, 0.4)
    arc_r1 = 34.0 + 9.5 * _bolt(theta_q, 2.7)
    arc_l2 = -40.5 + 7.5 * _bolt(theta_q, 1.8)
    arc_r2 = 40.5 + 7.5 * _bolt(theta_q, 4.1)

    for arc_x, col_halo, col_core in (
        (arc_l1, r_evio[2], r_evio[4]),
        (arc_r1, r_evio[2], r_evio[4]),
        (arc_l2, r_ecrim[2], (255, 224, 248)),
        (arc_r2, r_ecrim[2], (255, 224, 248)),
    ):
        d_arc = np.abs(dx - arc_x)
        bounds_ok = (xs >= 16) & (xs <= 111)
        m_halo = bounds_ok & (d_arc <= 2.0)
        m_core = bounds_ok & (d_arc <= 0.95)
        albedo[m_halo, :3] = col_halo
        albedo[m_halo, 3] = 255
        emissive[m_halo, :3] = col_halo
        emissive[m_halo, 3] = 255
        albedo[m_core, :3] = col_core
        emissive[m_core, :3] = col_core

    # Crisp periodic 2x2 pixel spark motes inside sheath [16..33] & [94..111]
    for si in range(28):
        sy_b = int(round((si / 28.0) * H)) % H
        side_s = -1.0 if si % 2 == 0 else 1.0
        sx_b = int(round(cx + side_s * (32.0 + ((si * 7) % 15))))
        if 16 <= sx_b <= 110:
            col_sp = r_gold[4] if si % 3 == 0 else r_evio[3]
            for oy in range(2):
                yy = (sy_b + oy) % H
                for ox in range(2):
                    xx = sx_b + ox
                    albedo[yy, xx] = (*col_sp, 255)
                    emissive[yy, xx] = (*col_sp, 255)

    # Selective 1px dark outline strictly on non-emissive outer dark shroud (clamped inside [14..113])
    albedo = _apply_selective_outline_np(albedo, emissive, OUTLINE_INK, clamp_x_range=(14, 114))
    # Ensure exact alpha=0 on x[0..13] and x[114..127]
    albedo[:, :14] = 0
    albedo[:, 114:] = 0
    emissive[:, :14] = 0
    emissive[:, 114:] = 0

    # True Smooth 3D Cylindrical Volume Normal Map with Helical Ridge Relief (ZERO center seam!)
    has_px = albedo[..., 3] > 0
    nx = np.clip(dx / 45.0, -0.92, 0.92)
    dx_smooth = np.tanh(dx / 8.0)
    ridge = np.cos(2.0 * theta - dx * 0.22) * 0.14 + np.cos(8.0 * theta - adx * 0.24) * 0.06
    nx_p = np.clip(nx + ridge * dx_smooth, -0.95, 0.95)
    ny_p = np.clip(np.sin(2.0 * theta - dx * 0.22) * 0.16, -0.42, 0.42)
    nz_p = np.sqrt(np.maximum(0.08, 1.0 - nx_p * nx_p - ny_p * ny_p))
    nlen = np.sqrt(nx_p * nx_p + ny_p * ny_p + nz_p * nz_p)
    nx_p /= nlen
    ny_p /= nlen
    nz_p /= nlen

    nrm_rgba = np.zeros((H, W, 4), dtype=np.uint8)
    nrm_rgba[..., 0] = 128
    nrm_rgba[..., 1] = 128
    nrm_rgba[..., 2] = 255
    nrm_rgba[has_px, 0] = np.clip(np.round((nx_p[has_px] * 0.5 + 0.5) * 255.0), 0, 255).astype(np.uint8)
    nrm_rgba[has_px, 1] = np.clip(np.round((ny_p[has_px] * 0.5 + 0.5) * 255.0), 0, 255).astype(np.uint8)
    nrm_rgba[has_px, 2] = np.clip(np.round((nz_p[has_px] * 0.5 + 0.5) * 255.0), 0, 255).astype(np.uint8)
    nrm_rgba[has_px, 3] = 255

    return (
        "vfx_boss_x0_nihilus_deathray",
        Image.fromarray(albedo, "RGBA"),
        Image.fromarray(nrm_rgba, "RGBA"),
        Image.fromarray(emissive, "RGBA"),
        W,
        H,
    )


# ==============================================================================
# 10. DEATHRAY MUZZLE MAW & IMPACT OBLITERATION BURST (4x2 of 96x96 = 384x192)
# ==============================================================================
def _bake_deathray_cap_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 96
    alb_s = Image.new("RGBA", (fw * 4, fh * 2), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 4, fh * 2), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 4, fh * 2), (0, 0, 0, 0))

    for row in range(2):
        for col in range(4):
            ph = (col / 4.0) * math.tau
            pulse = math.sin(ph)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=0.0 if row == 0 else 12.0, foot_row_from_bottom=47.5)
            buf.set_camera_yaw(0.0)

            if row == 0:
                # Row 0: Pixel 2D3D Eclipse Muzzle Maw / Sunburst Aperture
                R_spin = rot_z(math.degrees(ph * 0.5))
                _add_ring_tube(buf, (0.0, 0.0, -3.0), 27.5, 2.8, 2.2, M_OBSIDIAN, 10, rot_mat=R_spin, segs=22)
                _add_ring_tube(buf, (0.0, 0.0, 0.0), 23.0, 2.3, 1.8, M_GOLD, 11, rot_mat=R_spin, segs=22)
                _add_ring_tube(buf, (0.0, 0.0, 2.5), 18.0, 1.8, 1.4, M_EMI_CRIMSON, 12, rot_mat=R_spin, segs=20)
                # 8 Jagged Crimson-Gold Sunburst Corona Spikes
                for si in range(8):
                    sa = si * math.tau / 8.0 + ph * 0.25
                    r_tip = (38.5 if si % 2 == 0 else 32.0) + pulse * 1.5
                    buf.add_ornate_blade(
                        (math.cos(sa) * 18.5, math.sin(sa) * 18.5, 0.0),
                        (math.cos(sa) * r_tip, math.sin(sa) * r_tip, 0.5),
                        3.6 if si % 2 == 0 else 2.6, 1.4,
                        M_OBSIDIAN if si % 2 else M_CRIMSON, M_EMI_CRIMSON, M_GOLD,
                        14 + si, side_hint=(0.0, 0.0, 1.0), guard_span=0.0,
                    )
                # Dark-Matter Occultation Disc + Blazing White-Hot Iris Flare
                buf.sculpt_ellipsoid((0.0, 0.0, 4.0), (14.5 + pulse * 1.0, 14.5 + pulse * 1.0, 6.0), M_EMI_CRIMSON, 24)
                buf.sculpt_ellipsoid((0.0, 0.0, 7.2), (10.2, 10.2, 4.4), M_OBSIDIAN, 25)
                buf.sculpt_ellipsoid((0.0, 0.0, 9.6), (4.6, 4.6, 3.0), M_EMI_WHITEHOT, 26)
                # 4 Orbiting Pixel Shards
                for oi in range(4):
                    oa = ph + oi * math.pi * 0.5 + 0.38
                    buf.sculpt_ellipsoid((math.cos(oa) * 33.5, math.sin(oa) * 33.5, 2.0), (3.2, 3.2, 2.4), M_GOLD if oi % 2 == 0 else M_EMI_VIOLET, 30 + oi)

                def _muzzle_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    cx, cy, _ = sc.project_to_px(rb, (0.0, 0.0, 9.5))
                    h_i, w_i = rb.h, rb.w
                    # Crisp 4-point star flare at aperture center
                    for st in range(-13, 14):
                        for xx, yy in ((cx + st, cy), (cx, cy + st)):
                            if 5 <= xx < w_i - 5 and 5 <= yy < h_i - 5:
                                c_s = (255, 250, 236, 255) if abs(st) <= 6 else (255, 92, 168, 255)
                                albedo[yy, xx] = c_s
                                emissive[yy, xx] = c_s
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 8.0), (255, 58, 124), (255, 242, 212), rays=8, radius_px=24, phase=_ph)

                post_fn = _muzzle_post
            else:
                # Row 1: Pixel 2D3D Obliteration Impact Vortex
                expand = 0.88 + 0.14 * (col / 3.0)
                buf.sculpt_ellipsoid((0.0, -4.0, 0.0), (24.0 * expand, 16.0 * expand, 14.0), M_EMI_CRIMSON, 10)
                buf.sculpt_ellipsoid((0.0, -3.0, 8.0), (14.5 * expand, 10.5 * expand, 8.5), M_EMI_WHITEHOT, 11)
                _add_ring_tube(buf, (0.0, -10.0, 0.0), 31.0 * expand, 3.2, 2.0, M_OBSIDIAN, 12, rot_mat=rot_x(62.0), segs=22)
                _add_ring_tube(buf, (0.0, -10.0, 2.0), 27.5 * expand, 2.2, 1.5, M_EMI_VIOLET, 13, rot_mat=rot_x(62.0), segs=22)
                # 7 Rising Jagged Crimson-Violet Obliteration Lightning Spikes
                for ri in range(7):
                    u = (ri - 3) / 3.0
                    ang_s = u * 1.18 + pulse * 0.08
                    r_len = (34.0 if ri % 2 == 0 else 27.0) * expand
                    p0 = (math.sin(ang_s) * 9.0, -6.0, 2.0)
                    p1 = (math.sin(ang_s) * (r_len * 1.05), -6.0 + math.cos(ang_s) * r_len * 1.15, 0.0)
                    buf.add_ornate_blade(
                        p0, p1, 3.4 if ri % 2 == 0 else 2.6, 1.3,
                        M_CRIMSON if ri % 2 == 0 else M_OBSIDIAN, M_EMI_VIOLET, M_GOLD,
                        15 + ri, side_hint=(0.0, 0.0, 1.0), guard_span=0.0,
                    )
                # Flying debris rocks
                for di in range(4):
                    da = di * 1.57 + 0.6 + ph * 0.4
                    buf.sculpt_ellipsoid((math.cos(da) * 30.0 * expand, math.sin(da) * 26.0 * expand, 4.0), (3.4, 3.0, 2.4), M_OBSIDIAN if di % 2 else M_GOLD, 25 + di, rot_mat := rot_z(di * 30.0))

                def _impact_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, -2.0, 8.0), (214, 66, 255), (255, 232, 248), rays=10, radius_px=34, phase=_ph, thickness=2)

                post_fn = _impact_post

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "vfx_boss_x0_nihilus_deathray_cap", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 11. ABYSSAL SHACKLE STAKE, CHAIN LINK & 4 PLAYER CC SPRITES (4x6 of 64x64 = 256x384)
# ==============================================================================
def _bake_cc_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 64
    alb_s = Image.new("RGBA", (fw * 4, fh * 6), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 4, fh * 6), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 4, fh * 6), (0, 0, 0, 0))

    for row in range(6):
        for col in range(4):
            ph = (col / 4.0) * math.tau
            pulse = math.sin(ph)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=11.0 if row != 1 else 6.0, foot_row_from_bottom=31.5)
            buf.set_camera_yaw(0.0 if row in (1, 5) else (-8.0 + col * 5.3))
            post_fn: Callable | None = None

            if row == 0:
                # Row 0: Abyssal Rune Anchor Obelisk Stake (gothic obsidian-gold monolith driven into stone)
                buf.sculpt_ellipsoid((0.0, -18.5, 0.0), (19.0, 5.8, 14.0), M_OBSIDIAN, 10, relief=sc.RELIEF_VORONOI_BASALT)
                buf.sculpt_ellipsoid((-11.0, -15.5, 3.0), (7.5, 5.2, 6.0), M_OBSIDIAN, 11, local_rot=rot_z(24.0), relief=sc.RELIEF_VORONOI_BASALT)
                buf.sculpt_ellipsoid((11.0, -15.5, 3.0), (7.5, 5.2, 6.0), M_OBSIDIAN, 12, local_rot=rot_z(-24.0), relief=sc.RELIEF_VORONOI_BASALT)
                # Carved gothic monolith spire rising vertically
                buf.add_lofted_shell(
                    [(0.0, -19.0, 0.0), (0.0, -2.0, 0.0), (0.0, 14.0, 0.0), (0.0, 24.5, 0.0)],
                    lambda vt, th: (
                        (10.5 - 8.2 * (vt ** 1.3)) * (1.0 + 0.18 * math.cos(th * 4.0)),
                        (8.5 - 6.8 * (vt ** 1.3)) * (1.0 + 0.18 * math.cos(th * 4.0)),
                    ),
                    M_OBSIDIAN, 14, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=16,
                )
                # Gilded collar clamp & floating violet crown halo
                _add_ring_tube(buf, (0.0, -4.0, 0.0), 10.2, 2.0, 1.5, M_GOLD, 15, rot_mat=rot_x(82.0), segs=16)
                _add_ring_tube(buf, (0.0, 16.0 + pulse * 1.2, 0.0), 11.0, 1.5, 1.2, M_EMI_VIOLET, 16, rot_mat=rot_x(72.0) @ rot_z(math.degrees(ph)), segs=16)
                # Glowing carved crimson-violet runes down the obelisk front
                buf.sculpt_ellipsoid((0.0, 5.5, 7.0), (2.4, 7.2, 2.0), M_EMI_CRIMSON, 17)
                buf.sculpt_ellipsoid((0.0, -11.0, 8.2), (2.8, 3.6, 2.0), M_EMI_VIOLET, 18)

                def _stake_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    for ei in range(4):
                        ea = _ph + ei * math.pi * 0.5
                        ex, ey, _ = sc.project_to_px(rb, (math.cos(ea) * 16.5, -4.0 + ei * 6.5, 6.0))
                        if 5 <= ex < rb.w - 6 and 5 <= ey < rb.h - 6:
                            col_e = (255, 68, 138, 255) if ei % 2 else (214, 66, 255, 255)
                            albedo[ey : ey + 2, ex : ex + 2] = col_e
                            emissive[ey : ey + 2, ex : ex + 2] = col_e

                post_fn = _stake_post

            elif row == 1:
                # Row 1: Abyssal Rune Chain Link — oriented HORIZONTALLY for billboard chain tiling!
                pts_link: list[tuple[float, float, float]] = []
                n_lp = 24
                for li in range(n_lp + 1):
                    a = (li / float(n_lp)) * math.tau
                    ca, sa = math.cos(a), math.sin(a)
                    # Superellipse stadium chain link (long horizontal X in [-21, +21], height Y in [-12, +12])
                    sc_x = math.copysign(abs(ca) ** 0.68, ca) * 20.5
                    sc_y = math.copysign(abs(sa) ** 0.78, sa) * 11.2
                    pts_link.append((sc_x, sc_y, math.sin(a * 2.0) * 1.8))
                buf.add_spline_tube(pts_link, 3.8, 3.2, mat_id=M_IRON, part_id=10, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=26, n_sides=10, cap_start=False, cap_end=False)
                # Central forged cross-stud bar & end-interlock gold clasps
                buf.add_spline_tube([(0.0, -10.5, 1.5), (0.0, 10.5, 1.5)], [3.2, 3.2], None, mat_id=M_GOLD, part_id=11, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=7, n_sides=8)
                for sx in (-1.0, 1.0):
                    buf.sculpt_ellipsoid((sx * 21.5, 0.0, 0.0), (4.2, 5.2, 4.2), M_GOLD, 12 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR)
                    # Glowing violet rune inlay running horizontally along top/bottom link bars
                    buf.add_spline_tube([(sx * 12.0, 11.2, 2.8), (sx * 4.0, 11.2, 2.8)], [1.4, 1.4], None, mat_id=M_EMI_VIOLET, part_id=14 + int(sx > 0), n_rings=5, n_sides=6)
                    buf.add_spline_tube([(sx * 12.0, -11.2, 2.8), (sx * 4.0, -11.2, 2.8)], [1.4, 1.4], None, mat_id=M_EMI_VIOLET, part_id=16 + int(sx > 0), n_rings=5, n_sides=6)
                buf.sculpt_ellipsoid((0.0, 0.0, 4.2), (2.8, 3.8 + 0.5 * abs(pulse), 2.0), M_EMI_VIOLET if col % 2 == 0 else M_EMI_CRIMSON, 18)

            elif row == 2:
                # Row 2: `abyssal_shackle` Player Manacles (hinged dark-iron & glowing violet rune cuffs!)
                clamp_squeeze = 1.0 - 0.08 * abs(pulse)
                _add_ring_tube(buf, (0.0, 2.0, -1.5), 19.5 * clamp_squeeze, 3.6, 2.8, M_IRON, 10, rot_mat=rot_x(64.0), segs=22)
                _add_ring_tube(buf, (0.0, 2.0, 0.0), 21.0 * clamp_squeeze, 1.8, 1.5, M_EMI_VIOLET, 11, rot_mat=rot_x(64.0), segs=22)
                for sx in (-1.0, 1.0):
                    # Heavy curved manacle jaw clasp + gothic lock spike
                    _add_ring_tube(
                        buf, (sx * 4.0 * clamp_squeeze, 1.0, 2.0), 17.0, 3.4, 2.6, M_OBSIDIAN, 12 + int(sx > 0),
                        rot_mat=rot_y(sx * 18.0), segs=12, arc_start=-1.2 if sx > 0 else math.pi - 1.2, arc_span=2.4,
                    )
                    buf.sculpt_ellipsoid((sx * 21.0 * clamp_squeeze, 2.0, 2.5), (4.5, 6.2, 4.2), M_GOLD, 14 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR)
                    buf.add_spline_tube([(sx * 20.0, -6.0, 1.0), (sx * 22.0, -18.5, 0.0)], [2.2, 1.6], None, mat_id=M_IRON, part_id=16 + int(sx > 0), n_rings=6, n_sides=8)
                buf.sculpt_ellipsoid((0.0, -7.0, 14.0), (4.2, 5.4, 3.0), M_GOLD, 18, relief=sc.RELIEF_FLUTED_ARMOR)
                buf.sculpt_ellipsoid((0.0, -7.0, 16.5), (2.2, 3.2, 1.6), M_EMI_VIOLET, 19)

            elif row == 3:
                # Row 3: `chrono_stasis` Pixel Time-Crystal Prison (faceted cyan-gold shattered hourglass crystal cage!)
                # Top & bottom gilded hourglass rings
                _add_ring_tube(buf, (0.0, 20.0, 0.0), 17.5, 2.5, 1.8, M_GOLD, 10, rot_mat=rot_x(76.0), segs=20)
                _add_ring_tube(buf, (0.0, -20.0, 0.0), 17.5, 2.5, 1.8, M_GOLD, 11, rot_mat=rot_x(76.0), segs=20)
                # 4 curved hourglass frame struts
                for si in range(4):
                    sa = si * math.pi * 0.5 + 0.78 + ph * 0.15
                    ca, sa_v = math.cos(sa), math.sin(sa)
                    buf.add_spline_tube(
                        [(ca * 17.5, -20.0, sa_v * 17.5), (ca * 7.5, 0.0, sa_v * 7.5), (ca * 17.5, 20.0, sa_v * 17.5)],
                        [2.1, 1.5, 2.1], None, mat_id=M_GOLD, part_id=12 + si, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8,
                    )
                # Faceted Cyan Time-Crystal Shards enclosing center!
                crystal_specs = [
                    ((0.0, 0.0, 0.0), (0.0, 23.0, 2.0), 4.6, 2.2),
                    ((0.0, 0.0, 0.0), (0.0, -23.0, 2.0), 4.6, 2.2),
                    ((-5.0, -10.0, 3.0), (-19.0, 13.0, 4.0), 3.6, 1.8),
                    ((5.0, -10.0, 3.0), (19.0, 13.0, 4.0), 3.6, 1.8),
                    ((-4.0, 10.0, 3.0), (-18.0, -14.0, 4.0), 3.4, 1.7),
                    ((4.0, 10.0, 3.0), (18.0, -14.0, 4.0), 3.4, 1.7),
                ]
                for ci, (cp0, cp1, cw, ct) in enumerate(crystal_specs):
                    buf.add_ornate_blade(cp0, cp1, cw, ct, M_CHRONO_ICE, M_EMI_CYAN, M_GOLD, 20 + ci, side_hint=(0.0, 0.0, 1.0), guard_span=0.0)
                buf.sculpt_ellipsoid((0.0, 0.0, 6.0), (5.2 + pulse * 0.6, 6.2 + pulse * 0.6, 4.2), M_EMI_CYAN, 28)

            elif row == 4:
                # Row 4: `nightmare_fear` Pixel Eldritch Dread Eye (weeping violet-emerald madness eye + jagged aura!)
                # Jagged madness aura horns
                for ri in range(8):
                    ra = ri * math.tau / 8.0 + pulse * 0.1
                    r_tip = 24.5 if ri % 2 == 0 else 20.0
                    buf.add_ornate_blade(
                        (math.cos(ra) * 10.0, math.sin(ra) * 8.0 + 2.0, -2.0),
                        (math.cos(ra) * r_tip, math.sin(ra) * r_tip * 0.9 + 2.0, -1.0),
                        2.8, 1.2, M_OBSIDIAN, M_EMI_VIOLET, M_VESTMENT, 10 + ri, side_hint=(0.0, 0.0, 1.0), guard_span=0.0,
                    )
                # Hooded dread eye body + emerald-violet iris + dark slit pupil
                buf.sculpt_ellipsoid((0.0, 3.0, 0.0), (18.5, 12.8, 9.0), M_VESTMENT, 20, relief=sc.RELIEF_BONE_VEIN)
                buf.sculpt_ellipsoid((0.0, 3.0, 5.5), (12.5, 9.2 + pulse * 0.8, 5.8), M_EMI_VIOLET, 21)
                buf.sculpt_ellipsoid((0.0, 3.0, 8.8), (7.8, 7.4 + pulse * 0.6, 4.2), M_EMI_EMERALD, 22)
                buf.sculpt_ellipsoid((0.0, 3.0, 11.4), (2.2, 6.4, 2.2), M_OBSIDIAN, 23)
                # Weeping emerald-violet madness tear tendrils dripping downward
                for tx, tl in ((-10.0, -21.0), (-3.5, -24.5), (4.0, -23.5), (11.0, -19.5)):
                    wob_t = math.sin(ph + tx) * 1.8
                    buf.add_spline_tube(
                        [(tx, -5.5, 4.0), (tx + wob_t, -14.0, 3.0), (tx - wob_t * 0.5, tl, 1.0)],
                        [2.2, 1.5, 0.4], None, mat_id=M_EMI_EMERALD if abs(tx) < 6.0 else M_EMI_VIOLET, part_id=25, n_rings=7, n_sides=6,
                    )

            else:
                # Row 5: `gravity_crush` Pixel Gravity Seal (heavy dark-crimson rune-anvil press & downward chevrons!)
                drop_y = pulse * 1.6
                # Heavy Angular Beveled Gothic Gravity Anvil Monolith in upper half
                buf.sculpt_ellipsoid((0.0, 14.0 + drop_y, 0.0), (20.5, 8.2, 11.0), M_OBSIDIAN, 10, relief=sc.RELIEF_FLUTED_ARMOR)
                buf.sculpt_ellipsoid((0.0, 19.0 + drop_y, 1.0), (14.5, 4.4, 8.5), M_GOLD, 11, relief=sc.RELIEF_FLUTED_ARMOR)
                for sx in (-1.0, 1.0):
                    buf.add_spline_tube([(sx * 15.0, 13.5 + drop_y, 2.0), (sx * 24.0, 18.5 + drop_y, 0.0)], [3.4, 0.65], None, mat_id=M_GOLD, part_id=12 + int(sx > 0), n_rings=6, n_sides=8)
                # Glowing crimson gravity seal core on underside of anvil
                buf.sculpt_ellipsoid((0.0, 7.2 + drop_y, 6.0), (11.0, 3.8, 5.0), M_EMI_CRIMSON, 14)
                # 2 Crushing Downward Chevron Shockwave Rings below anvil (safely >= 5px margin from bottom!)
                for ci, cy_off in enumerate((-3.5, -13.5)):
                    cy_p = cy_off + (drop_y * 1.2 if ci == 0 else -drop_y * 0.7)
                    buf.add_spline_tube(
                        [(-18.5 + ci * 2.5, cy_p + 5.5, 3.0), (0.0, cy_p - 4.8, 5.0), (18.5 - ci * 2.5, cy_p + 5.5, 3.0)],
                        [2.2, 3.1, 2.2], None, mat_id=M_EMI_CRIMSON if ci == 0 else M_GOLD, part_id=16 + ci, n_rings=9, n_sides=8,
                    )

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "vfx_boss_x0_nihilus_cc", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 12. ABYSSAL DOOM SINGULARITY SPHERE (6x2 of 96x96 = 576x192)
# ==============================================================================
def _bake_doom_sphere_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 96
    alb_s = Image.new("RGBA", (fw * 6, fh * 2), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 6, fh * 2), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 6, fh * 2), (0, 0, 0, 0))

    for row in range(2):
        for col in range(6):
            ph = (col / 6.0) * math.tau
            pulse = math.sin(ph)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=14.0, foot_row_from_bottom=47.5)
            buf.set_camera_yaw(0.0)

            if row == 0:
                # Row 0: Swirling Obsidian-Crimson Black-Hole Accretion Vortex + Golden-Violet Rune Ring + Inward Sparks
                R_acc = rot_x(58.0) @ rot_y(14.0) @ rot_z(math.degrees(ph))
                R_orb = rot_x(-44.0) @ rot_y(-18.0) @ rot_z(math.degrees(-ph))
                # Outer gilded toothed rune ring
                buf.add_toothed_gear_ring((0.0, 0.0, 0.0), 31.0, 35.5, 2.2, 12, 0, M_GOLD, 10, rot_mat=R_acc, phase_rad=ph)
                _add_ring_tube(buf, (0.0, 0.0, 0.0), 26.5, 2.0, 1.5, M_EMI_CRIMSON, 11, rot_mat=R_acc, segs=24)
                _add_ring_tube(buf, (0.0, 0.0, 0.0), 29.0, 1.6, 1.3, M_EMI_VIOLET, 12, rot_mat=R_orb, segs=22, arc_start=ph, arc_span=4.6)
                # Crimson photon corona rimming deep black-hole event horizon sphere
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (19.5 + pulse * 0.8, 19.5 + pulse * 0.8, 18.0), M_EMI_CRIMSON, 14)
                buf.sculpt_ellipsoid((0.0, 0.0, 7.5), (14.5, 14.5, 12.0), M_OBSIDIAN, 15)
                buf.sculpt_ellipsoid((0.0, 0.0, 16.5), (4.5, 1.8, 2.4), M_EMI_WHITEHOT, 16, local_rot=rot_z(math.degrees(ph * 0.5)))

                def _vortex_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    h_i, w_i = rb.h, rb.w
                    cx, cy, _ = sc.project_to_px(rb, (0.0, 0.0, 8.0))
                    # Inward-pulling spiral pixel sparks across 6 frames
                    for si in range(18):
                        frac = ((si / 18.0) + (_ph / math.tau)) % 1.0
                        rad_s = 39.0 * (1.0 - frac) + 13.0 * frac
                        ang_s = si * 1.35 + frac * 3.8
                        sx = int(round(cx + math.cos(ang_s) * rad_s))
                        sy = int(round(cy + math.sin(ang_s) * rad_s * 0.85))
                        col_sp = (255, 224, 140, 255) if si % 3 == 0 else ((255, 68, 138, 255) if si % 3 == 1 else (214, 66, 255, 255))
                        if 5 <= sx < w_i - 6 and 5 <= sy < h_i - 6:
                            albedo[sy : sy + 2, sx : sx + 2] = col_sp
                            emissive[sy : sy + 2, sx : sx + 2] = col_sp

                post_fn = _vortex_post
            else:
                # Row 1: Explosive Cosmic Supernova Shatter Detonation expanding outward!
                t_exp = col / 5.0
                blast_r = 12.0 + t_exp * 24.5
                # Central fading flash core (brightest at col 0..2, hollowing into shock-ring by col 4..5)
                if col <= 3:
                    core_s = 17.5 * (1.0 - t_exp * 0.55)
                    buf.sculpt_ellipsoid((0.0, 0.0, 4.0), (core_s, core_s, core_s * 0.8), M_EMI_WHITEHOT if col <= 1 else M_EMI_CRIMSON, 10)
                # Expanding shattered plasma shock ring
                _add_ring_tube(
                    buf, (0.0, 0.0, 0.0), blast_r,
                    max(1.1, 3.4 - t_exp * 1.9), max(0.9, 2.5 - t_exp * 1.4),
                    M_EMI_CRIMSON if col < 4 else M_EMI_VIOLET, 12,
                    rot_mat=rot_x(24.0), segs=24,
                )
                # 10 Radial Expanding Plasma Shards & Fractured Obsidian-Gold Chunks
                for si in range(10):
                    sa = si * math.tau / 10.0 + 0.18
                    r_in = 6.0 + t_exp * 15.0
                    r_out = min(39.0, 17.0 + t_exp * 22.0)
                    buf.add_ornate_blade(
                        (math.cos(sa) * r_in, math.sin(sa) * r_in, 1.0),
                        (math.cos(sa) * r_out, math.sin(sa) * r_out, 2.0),
                        max(1.5, 3.5 - t_exp * 1.4), 1.3,
                        M_EMI_CRIMSON if si % 2 == 0 else M_OBSIDIAN,
                        M_EMI_WHITEHOT if col <= 2 else M_EMI_VIOLET,
                        M_GOLD, 15 + si, side_hint=(0.0, 0.0, 1.0), guard_span=0.0,
                    )

                def _det_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _t=t_exp, _ph=ph) -> None:
                    r_pk = int(round(18 + _t * 21))
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 4.0), (255, 68, 138), (255, 248, 224), rays=10, radius_px=min(39, r_pk), phase=_ph, thickness=2 if _t < 0.6 else 1)

                post_fn = _det_post

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "vfx_boss_x0_nihilus_doom_sphere", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 13. BESPOKE GROUND TELEGRAPH SIGIL (96x96)
# ==============================================================================
def bake_nihilus_sigil() -> Image.Image:
    """Bake 96x96 12-pointed Gothic-Eclipse Apocalypse magic circle sigil_x0.png."""
    S = 96
    cx = cy = 47.5
    arr = np.zeros((S, S, 4), dtype=np.uint8)
    mask_p = np.zeros((S, S), dtype=np.uint8)

    def _dist_seg(px: float, py: float, ax: float, ay: float, bx: float, by: float) -> float:
        vx, vy = bx - ax, by - ay
        l2 = vx * vx + vy * vy
        if l2 < 1e-6:
            return math.hypot(px - ax, py - ay)
        t = max(0.0, min(1.0, ((px - ax) * vx + (py - ay) * vy) / l2))
        return math.hypot(px - (ax + t * vx), py - (ay + t * vy))

    def _poly(n_sides: int, rad: float, rot0: float = 0.0) -> list[tuple[float, float, float, float]]:
        pts = [(cx + math.cos(rot0 + i * math.tau / n_sides) * rad, cy + math.sin(rot0 + i * math.tau / n_sides) * rad) for i in range(n_sides)]
        return [(pts[i][0], pts[i][1], pts[(i + 1) % n_sides][0], pts[(i + 1) % n_sides][1]) for i in range(n_sides)]

    def _star(n_pts: int, rad: float, step: int, rot0: float = 0.0) -> list[tuple[float, float, float, float]]:
        pts = [(cx + math.cos(rot0 + i * math.tau / n_pts) * rad, cy + math.sin(rot0 + i * math.tau / n_pts) * rad) for i in range(n_pts)]
        return [(pts[i][0], pts[i][1], pts[(i + step) % n_pts][0], pts[(i + step) % n_pts][1]) for i in range(n_pts)]

    segs_crimson = _star(12, 36.5, 5, -math.pi * 0.5)
    segs_gold = _poly(12, 36.5, -math.pi * 0.5) + _poly(4, 24.5, 0.0) + _poly(4, 24.5, math.pi * 0.25)
    segs_violet = _poly(6, 17.5, 0.0)
    for i in range(12):
        a = i * math.tau / 12.0 - math.pi * 0.5
        r_in = 37.0 if i % 2 == 0 else 38.0
        r_out = 41.2 if i % 2 == 0 else 40.0
        segs_gold.append((cx + math.cos(a) * r_in, cy + math.sin(a) * r_in, cx + math.cos(a) * r_out, cy + math.sin(a) * r_out))
        if i % 3 == 0:
            segs_crimson.append((cx + math.cos(a) * 16.5, cy + math.sin(a) * 16.5, cx + math.cos(a) * 35.5, cy + math.sin(a) * 35.5))

    for y in range(S):
        for x in range(S):
            dx, dy = x - cx, y - cy
            r = math.hypot(dx, dy)
            if r > 42.2:
                continue
            if 39.2 <= r <= 41.4:
                mask_p[y, x] = 2
            elif 34.5 <= r <= 36.4:
                mask_p[y, x] = 1
            elif 26.8 <= r <= 28.4:
                mask_p[y, x] = 3
            elif 9.0 <= r <= 11.4:
                mask_p[y, x] = 2
            elif 7.0 <= r < 9.0:
                mask_p[y, x] = 1
            elif r < 7.0:
                mask_p[y, x] = 4 if (abs(dx) <= 1.2 and abs(dy) <= 4.8) else 5

            for ax, ay, bx, by in segs_crimson:
                if _dist_seg(x, y, ax, ay, bx, by) <= 1.30:
                    mask_p[y, x] = max(mask_p[y, x], 1) if mask_p[y, x] != 5 else 5
            for ax, ay, bx, by in segs_gold:
                if _dist_seg(x, y, ax, ay, bx, by) <= 1.25:
                    mask_p[y, x] = max(mask_p[y, x], 2) if mask_p[y, x] != 5 else 5
            for ax, ay, bx, by in segs_violet:
                if _dist_seg(x, y, ax, ay, bx, by) <= 1.20:
                    mask_p[y, x] = max(mask_p[y, x], 3) if mask_p[y, x] != 5 else 5

    c_map = {
        1: (255, 34, 98, 245),
        2: (255, 216, 122, 248),
        3: (214, 66, 255, 240),
        4: (255, 248, 232, 255),
        5: (11, 7, 20, 250),
    }
    ink = (11, 7, 20)
    for y in range(S):
        for x in range(S):
            v = int(mask_p[y, x])
            if v in c_map:
                arr[y, x] = c_map[v]
            else:
                adj = False
                for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < S and 0 <= nx < S and mask_p[ny, nx] > 0:
                        adj = True
                        break
                if adj:
                    arr[y, x] = (*ink, 220)
                elif math.hypot(x - cx, y - cy) < 39.2:
                    arr[y, x] = (92, 16, 64, 38)

    sigil = Image.fromarray(arr, "RGBA")
    VFX_DIR.mkdir(parents=True, exist_ok=True)
    sigil.save(VFX_DIR / "sigil_x0.png")
    return sigil


# ==============================================================================
# 14. BESPOKE FINAL BOSS STEREO BGM (44100 Hz, 16-bit Stereo PCM, 34.91s)
# ==============================================================================
def _synth_sub_heartbeat_pulse(dur_s: float = 0.72, vel: float = 1.0) -> np.ndarray:
    """Oppressive 42 Hz & 55 Hz systolic/diastolic dread heartbeat pulse."""
    sr = bgm.SR
    n = max(16, int(round(dur_s * sr)))
    t = np.arange(n, dtype=np.float32) / sr

    def _beat(t0: float, f_hi: float, f_lo: float, decay: float, amp: float) -> np.ndarray:
        dt = np.maximum(0.0, t - t0)
        active = t >= t0
        freq = f_lo + (f_hi - f_lo) * np.exp(-dt * 26.0)
        ph = np.cumsum(np.where(active, freq, 0.0) / sr) * math.tau
        env = np.where(active, np.minimum(1.0, dt / 0.008) * np.exp(-dt * decay), 0.0)
        return (np.sin(ph) * env * amp).astype(np.float32)

    lub = _beat(0.0, 55.0, 42.0, 9.5, 0.96)
    dub = _beat(0.24, 55.0, 42.0, 12.5, 0.72)
    thump_harm = _beat(0.0, 110.0, 84.0, 18.0, 0.22) + _beat(0.24, 96.0, 84.0, 22.0, 0.14)
    return np.tanh((lub + dub + thump_harm) * 1.18).astype(np.float32) * vel


def _synth_cathedral_pipe_organ(
    chord_midis: list[int],
    dur_s: float,
    vel: float = 1.0,
    attack_s: float = 0.08,
    release_s: float = 0.45,
) -> np.ndarray:
    """Multi-rank Gothic Cathedral Pipe Organ (16' Bourdon, 8' Principal, 4' Octave, 2-2/3' Quint, 2' Mixture)."""
    sr = bgm.SR
    n = max(32, int(round((dur_s + release_s) * sr)))
    t = np.arange(n, dtype=np.float32) / sr
    out = np.zeros((n, 2), dtype=np.float32)
    ranks = (
        (0.5, 0.46),
        (1.0, 0.58),
        (2.0, 0.36),
        (3.0, 0.20),
        (4.0, 0.14),
    )
    norm_n = 1.0 / max(1.0, math.sqrt(len(chord_midis)))

    for idx_m, m in enumerate(chord_midis):
        f0 = bgm.midi_to_hz(m)
        for det_c, pan in ((-7.5, -0.78), (0.0, 0.0), (7.5, 0.78)):
            f_voice = f0 * (2.0 ** (det_c / 1200.0))
            vib = 1.0 + 0.0022 * np.sin(math.tau * 3.8 * t + idx_m * 0.9)
            sig = np.zeros(n, dtype=np.float32)
            for mult, r_amp in ranks:
                fr = f_voice * mult * vib
                if float(np.max(fr)) < 9800.0:
                    sig += bgm.polyblep_saw(fr.astype(np.float32), 0.11 * mult + 0.17 * idx_m) * r_amp
            gl, gr = bgm.pan_gains(pan)
            out[:, 0] += sig * gl * (0.28 * norm_n)
            out[:, 1] += sig * gr * (0.28 * norm_n)

    out = bgm._lpf_fft(out, 4600.0, order=3.0)
    atk_n = max(1, min(n, int(attack_s * sr)))
    hold_n = max(1, min(n, int(dur_s * sr)))
    env = np.ones(n, dtype=np.float32)
    env[:atk_n] = np.linspace(0.0, 1.0, atk_n, dtype=np.float32) ** 0.75
    if hold_n < n:
        env[hold_n:] = np.linspace(1.0, 0.0, n - hold_n, dtype=np.float32) ** 1.45
    return (np.tanh(out * 1.15) * env[:, None] * (0.52 * vel)).astype(np.float32)


def _synth_metallic_death_bell(midi: float, dur_s: float = 2.4, vel: float = 1.0) -> np.ndarray:
    """Eerie metallic Gothic cathedral death-bell with inharmonic bronze partials."""
    sr = bgm.SR
    n = max(32, int(round(dur_s * sr)))
    t = np.arange(n, dtype=np.float32) / sr
    f0 = bgm.midi_to_hz(midi)
    partials = (
        (0.50, 0.34, 1.4),
        (1.00, 0.72, 1.9),
        (1.20, 0.44, 2.5),
        (2.00, 0.48, 3.2),
        (2.42, 0.28, 4.8),
        (3.01, 0.20, 6.6),
        (4.18, 0.14, 9.5),
    )
    sig = np.zeros(n, dtype=np.float32)
    for ratio, amp, dec in partials:
        if f0 * ratio < 11000.0:
            sig += amp * np.sin(math.tau * (f0 * ratio) * t + ratio * 0.7) * np.exp(-t * dec)
    atk = np.minimum(1.0, t / 0.0025)
    fade = 1.0 - np.linspace(0.0, 1.0, n, dtype=np.float32) ** 6
    return (np.tanh(sig * 1.15) * atk * fade * (0.58 * vel)).astype(np.float32)


def bake_nihilus_bgm() -> tuple[dict[str, float], Path]:
    """Compose & master bgm_boss_nihilus_apocalypse.wav (165 BPM, 24 bars = 34.91s, D Phrygian)."""
    bpm = 165.0
    beat = 60.0 / bpm
    bar = beat * 4.0
    n_bars = 24
    loop_samples = int(round(n_bars * bar * bgm.SR))
    total_len = loop_samples + int(4.0 * bgm.SR)

    dry = np.zeros((total_len, 2), dtype=np.float32)
    dly_send = np.zeros((total_len, 2), dtype=np.float32)
    rev_send = np.zeros((total_len, 2), dtype=np.float32)

    prog_8 = [
        (38, [50, 57, 62, 65], [62, 63, 69, 70, 74, 70, 69, 63], "ohh"),
        (39, [51, 58, 62, 67], [63, 67, 70, 74, 79, 74, 70, 67], "ohh"),
        (37, [49, 55, 61, 64], [61, 64, 67, 73, 76, 73, 67, 64], "ehh"),
        (38, [50, 57, 62, 65], [62, 65, 69, 74, 77, 74, 69, 65], "ohh"),
        (46, [53, 58, 61, 65], [65, 70, 73, 77, 82, 77, 73, 70], "ohh"),
        (44, [50, 56, 59, 65], [62, 68, 71, 77, 80, 77, 71, 68], "ehh"),
        (39, [51, 55, 61, 67], [63, 67, 70, 75, 79, 75, 70, 67], "ohh"),
        (45, [52, 57, 61, 67], [64, 69, 73, 76, 81, 76, 73, 69], "ahh"),
    ]
    chords = prog_8[:4] + prog_8 + prog_8[:4] + prog_8

    for b_i, (bass_m, pad_v, arp_ns, vow) in enumerate(chords):
        t0 = b_i * bar
        is_intro = b_i < 4
        is_break = 12 <= b_i <= 15
        is_climax = b_i >= 16
        dyn = 0.56 if is_intro else (0.70 if is_break else (0.94 if not is_climax else 1.12))

        for h_b in (0.0, 2.0):
            hb_sig = _synth_sub_heartbeat_pulse(0.68, vel=(0.88 if h_b == 0.0 else 0.70) * (0.95 if not is_climax else 1.05))
            bgm.add_mono_panned(dry, t0 + h_b * beat, hb_sig, 0.38, 0.0)

        if is_intro or is_break or (b_i % 2 == 0) or is_climax:
            org_dur = bar * (1.85 if (is_intro or is_break) and b_i % 2 == 0 else 0.94)
            if not (is_intro and b_i % 2 == 1) and not (is_break and b_i % 2 == 1):
                org = _synth_cathedral_pipe_organ(pad_v, org_dur, vel=0.92 * dyn, attack_s=0.10, release_s=0.52)
                bgm.add_stereo(dry, t0, org, 0.27)
                bgm.add_stereo(rev_send, t0, org, 0.34)

        if is_intro or is_break or (b_i % 2 == 0) or is_climax:
            bell_notes = (74, 75) if b_i % 2 == 0 else (69, 68)
            for bi_k, b_midi in enumerate(bell_notes):
                if is_climax or bi_k == 0 or is_break:
                    bl_sig = _synth_metallic_death_bell(b_midi, dur_s=2.2, vel=0.78 * dyn)
                    pan_b = -0.58 if bi_k == 0 else 0.58
                    bgm.add_mono_panned(dry, t0 + bi_k * 2.0 * beat, bl_sig, 0.16, pan_b)
                    bgm.add_mono_panned(rev_send, t0 + bi_k * 2.0 * beat, bl_sig, 0.30, -pan_b * 0.6)

        if b_i % 2 == 0 or is_climax:
            ch = bgm.synth_formant_choir(pad_v, bar * (2.0 if b_i % 2 == 0 and not is_climax else 1.0), vowel=vow, width=0.90, attack_s=0.34, release_s=0.70)
            bgm.add_stereo(dry, t0, ch, 0.19 * dyn)
            bgm.add_stereo(rev_send, t0, ch, 0.28 * dyn)

        if not is_intro and not is_break:
            for sb in (0.0, 1.5, 3.0):
                st_sig = bgm.synth_spiccato_brass_strings(pad_v, dur_s=0.30 * beat, vel=(0.88 if sb == 0.0 else 0.68) * dyn)
                bgm.add_stereo(dry, t0 + sb * beat, st_sig, 0.23)
                bgm.add_stereo(rev_send, t0 + sb * beat, st_sig, 0.22)

            cut_v = 2480.0 if is_climax else 1820.0
            for s8 in range(8):
                bm = bass_m + (12 if s8 in (1, 3, 5, 7) else 0)
                bs = bgm.synth_hornet_bass(bm, beat * 0.42, vel=0.98 if s8 in (0, 4) else 0.80, cutoff_peak=cut_v, res_q=2.6, grit=1.48)
                bgm.add_mono_panned(dry, t0 + s8 * (beat * 0.5), bs, 0.32, 0.0)

        if not is_intro:
            n_arp = 16 if is_climax else 8
            arp_dt = bar / float(n_arp)
            for ak in range(n_arp):
                st_t = t0 + ak * arp_dt
                nm = arp_ns[ak % len(arp_ns)] + (12 if (ak >= 8 and is_climax) else 0)
                pan_a = -0.82 + (ak / max(1.0, float(n_arp - 1))) * 1.64 * (1.0 if b_i % 2 == 0 else -1.0)
                if is_break and ak % 2 == 1:
                    continue
                blp = bgm.synth_terraria_bleep(nm, dur_s=0.095, vel=0.60 * dyn, chirp_semi=-2.0 if ak % 4 == 0 else 0.0, duty=0.20)
                bgm.add_mono_panned(dry, st_t, blp, 0.14, pan_a)
                bgm.add_mono_panned(dly_send, st_t, blp, 0.20, -pan_a)

        if b_i in (4, 16):
            bgm.mix_drum(dry, t0, "crash_swell", 0.40, 0.34, seed=900 + b_i)
            bgm.mix_drum(rev_send, t0, "crash_swell", 0.34, -0.34, seed=900 + b_i)

        if not is_intro and not is_break:
            bgm.add_mono_panned(dry, t0, bgm.synth_timpani(bass_m, 0.92 * dyn), 0.36, -0.22 if b_i % 2 == 0 else 0.22)
            for s16 in range(16):
                st = t0 + s16 * (beat * 0.25)
                kick_pat = (0, 2, 6, 8, 10, 14) if is_climax else (0, 3, 6, 8, 10)
                if s16 in kick_pat:
                    bgm.mix_drum(dry, st, "kick", (0.56 if s16 in (0, 8) else 0.40) * dyn, 0.0)
                if s16 in (4, 12):
                    bgm.mix_drum(dry, st, "snare", 0.52 * dyn, -0.05)
                    bgm.mix_drum(rev_send, st, "snare", 0.24 * dyn, 0.10)
                if s16 % 2 == 0:
                    bgm.mix_drum(dry, st, "hat_o" if s16 == 14 else "hat_c", (0.22 if s16 % 4 == 0 else 0.14) * dyn, 0.28 if s16 % 4 == 0 else -0.28)
            if b_i in (7, 11, 19, 23):
                for ti, t_off in enumerate((2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75)):
                    tv = 0.38 + ti * 0.07
                    bgm.add_mono_panned(dry, t0 + t_off * beat, bgm.synth_timpani(bass_m + (7 if ti >= 6 else 0), tv), 0.30, -0.45 + ti * 0.13)
                    bgm.mix_drum(dry, t0 + t_off * beat, "tom" if ti % 2 == 0 else "snare", 0.38, 0.40 - ti * 0.11)
        elif b_i in (3, 15):
            for ti, t_off in enumerate((1.5, 2.0, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75)):
                tv = 0.32 + ti * 0.08
                bgm.add_mono_panned(dry, t0 + t_off * beat, bgm.synth_timpani(38 + (1 if ti >= 6 else 0), tv), 0.34, -0.35 + ti * 0.10)
                bgm.mix_drum(dry, t0 + t_off * beat, "snare" if ti >= 4 else "tom", 0.34 + ti * 0.04, 0.35 - ti * 0.10)

    mel_raw = [
        (4, 0.0, 1.5, 74, 0.96), (4, 1.5, 0.5, 75, 0.94), (4, 2.0, 2.0, 81, 1.00),
        (5, 0.0, 1.5, 79, 0.96), (5, 1.5, 0.5, 75, 0.92), (5, 2.0, 2.0, 74, 0.94),
        (6, 0.0, 1.5, 73, 0.98), (6, 1.5, 0.5, 76, 0.94), (6, 2.0, 2.0, 81, 1.00),
        (7, 0.0, 2.5, 77, 0.98), (7, 2.5, 1.5, 74, 0.92),
        (8, 0.0, 1.5, 82, 1.00), (8, 1.5, 0.5, 81, 0.96), (8, 2.0, 2.0, 77, 0.96),
        (9, 0.0, 1.5, 80, 0.98), (9, 1.5, 0.5, 77, 0.94), (9, 2.0, 2.0, 74, 0.94),
        (10, 0.0, 1.5, 75, 0.98), (10, 1.5, 0.5, 79, 0.96), (10, 2.0, 2.0, 82, 1.00),
        (11, 0.0, 3.0, 81, 1.00),
        (16, 0.0, 1.0, 86, 1.00), (16, 1.0, 1.0, 87, 1.00), (16, 2.0, 2.0, 93, 1.00),
        (17, 0.0, 1.5, 91, 0.98), (17, 1.5, 0.5, 87, 0.96), (17, 2.0, 2.0, 86, 0.98),
        (18, 0.0, 1.5, 85, 1.00), (18, 1.5, 0.5, 88, 0.98), (18, 2.0, 2.0, 93, 1.00),
        (19, 0.0, 2.5, 89, 0.98), (19, 2.5, 1.5, 86, 0.94),
        (20, 0.0, 1.0, 94, 1.00), (20, 1.0, 1.0, 93, 1.00), (20, 2.0, 2.0, 89, 0.98),
        (21, 0.0, 1.5, 92, 1.00), (21, 1.5, 0.5, 89, 0.96), (21, 2.0, 2.0, 86, 0.98),
        (22, 0.0, 1.5, 87, 1.00), (22, 1.5, 0.5, 91, 0.98), (22, 2.0, 2.0, 94, 1.00),
        (23, 0.0, 3.0, 93, 1.00),
    ]
    lead_ev = [(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in mel_raw]
    lead_hi = bgm.render_expressive_lead(lead_ev, total_len, style="empress_lead", pan=-0.08)
    lead_grit = bgm.render_expressive_lead(lead_ev, total_len, style="boss_lead", pan=0.08)
    dry += lead_hi * 0.28 + lead_grit * 0.18
    dly_send += lead_hi * 0.22
    rev_send += (lead_hi + lead_grit) * 0.24

    master = bgm.master_and_wrap_loop(
        dry, dly_send, rev_send, loop_samples, bpm,
        reverb_rt60=1.85, reverb_wet=0.31, delay_wet=0.25, target_rms=0.174, seed=2099,
    )
    out_wav = AUDIO_DIR / "bgm_boss_nihilus_apocalypse.wav"
    stats = bgm.save_stereo_wav(master, out_wav)
    return stats, out_wav


# ==============================================================================
# 15. ANATOMY TURNAROUND & MEGALOPHOBIA SCALE BOARD
# ==============================================================================
def _paste_with_bloom(board: Image.Image, alb_c: Image.Image, emi_c: Image.Image | None, dx: int, dy: int, sc_f: int) -> None:
    up_a = alb_c.resize((alb_c.width * sc_f, alb_c.height * sc_f), Image.Resampling.NEAREST)
    if emi_c is not None:
        up_e = emi_c.resize((emi_c.width * sc_f, emi_c.height * sc_f), Image.Resampling.NEAREST)
        for rad, boost in ((sc_f * 2.4, 0.72), (sc_f * 0.9, 0.92)):
            g_img = up_e.filter(ImageFilter.GaussianBlur(radius=rad))
            ga = np.asarray(g_img, dtype=np.float32)
            if ga[..., 3].max() > 1:
                x0 = max(0, dx)
                y0 = max(0, dy)
                x1 = min(board.width, dx + up_a.width)
                y1 = min(board.height, dy + up_a.height)
                if x1 > x0 and y1 > y0:
                    sub = np.asarray(board.crop((x0, y0, x1, y1)), dtype=np.float32).copy()
                    ga_sub = ga[y0 - dy : y1 - dy, x0 - dx : x1 - dx]
                    af = (ga_sub[..., 3:4] / 255.0) * boost
                    sub[..., :3] = np.clip(sub[..., :3] + ga_sub[..., :3] * af, 0, 255)
                    board.paste(Image.fromarray(sub.astype(np.uint8), "RGBA"), (x0, y0))
    board.alpha_composite(up_a, (dx, dy))


def _load_ui_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for cand in (
        ROOT / "assets" / "fonts" / "aether_pixel_bold.ttf",
        ROOT / "assets" / "fonts" / "aether_pixel_regular.ttf",
        Path("C:/Windows/Fonts/segoeui.ttf"),
        Path("C:/Windows/Fonts/arial.ttf"),
    ):
        if cand.exists():
            return ImageFont.truetype(str(cand), size=size)
    return ImageFont.load_default()


def render_anatomy_turnaround(
    sheets: dict[str, tuple[Image.Image, Image.Image, Image.Image, int, int]],
    sigil_img: Image.Image,
) -> Path:
    """
    Render comprehensive True 24-View Anatomy & Scale Turnaround Board:
      1) 1:1 Scale Assembled Nihilus Colossus (Winged Body + Hooded Reaper Skull Head +
         Main Chest Core + all 4 Role-Modded X-Ray Skeletal Void Hands) vs 64x64 hero_vanguard
      2) 8-Direction Turnaround Strip (rows 0..7) + Action Keyframes of 4-Tier Seraph-Demon Winged Body
      3) 8-Direction x 3-Pitch Preview + Roar/Normal of Hooded Grim-Reaper Skull Head (Image 3!)
      4) All 4 Role-Modded X-Ray Skeletal Void Hands (Front/Side/Back + Spell/Slam/Severed, Image 2!)
      5) Chest Core States (Sealed / Cracking / Unsealed Heart / Collapsed) & all 4 24-View Hand Wraiths!
    """
    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
    bw, bh = 2880, 1620
    board = Image.new("RGBA", (bw, bh), (20, 20, 32, 255))
    dr = ImageDraw.Draw(board)
    f_hdr = _load_ui_font(18)
    f_sub = _load_ui_font(14)
    f_sm = _load_ui_font(11)

    dr.rectangle((0, 0, bw, 46), fill=(12, 12, 24, 255))
    dr.text(
        (24, 12),
        "AETHERFALL 3D2D — ĐẤNG HƯ VÔ NIHILUS · TRUE 24-VIEW (8 YAW x 3 PITCH) SERAPH-DEMON BODY · REAPER SKULL HEAD · 4 X-RAY HANDS · 4 HAND WRAITHS",
        fill=(255, 224, 138, 255), font=f_hdr,
    )

    def _cell(key: str, col: int, row: int) -> tuple[Image.Image, Image.Image, Image.Image]:
        alb, nrm, emi, fw, fh = sheets[key]
        box = (col * fw, row * fh, (col + 1) * fw, (row + 1) * fh)
        return alb.crop(box), nrm.crop(box), emi.crop(box)

    def _draw_fit_card(px: int, py: int, box_w: int, box_h: int, lbl: str, im_a: Image.Image, im_e: Image.Image | None = None, lbl_col=(224, 232, 248, 255)) -> None:
        dr.rectangle((px, py, px + box_w, py + box_h), fill=(26, 26, 40, 255), outline=(74, 78, 114, 255))
        inner_w, inner_h = box_w - 6, box_h - 6
        if im_a.width <= inner_w and im_a.height <= inner_h:
            sc_i = max(1, min(inner_w // max(1, im_a.width), inner_h // max(1, im_a.height)))
            rw, rh = im_a.width * sc_i, im_a.height * sc_i
            ox, oy = px + 3 + (inner_w - rw) // 2, py + 3 + (inner_h - rh) // 2
            if im_e is not None:
                _paste_with_bloom(board, im_a, im_e, ox, oy, sc_i)
            else:
                board.alpha_composite(im_a.resize((rw, rh), Image.Resampling.NEAREST), (ox, oy))
        else:
            fit = min(float(inner_w) / float(im_a.width), float(inner_h) / float(im_a.height))
            rw, rh = max(1, int(round(im_a.width * fit))), max(1, int(round(im_a.height * fit)))
            ox, oy = px + 3 + (inner_w - rw) // 2, py + 3 + (inner_h - rh) // 2
            board.alpha_composite(im_a.resize((rw, rh), Image.Resampling.NEAREST), (ox, oy))
        dr.text((px + 2, py + box_h + 4), lbl, fill=lbl_col, font=f_sm)

    # ==========================================================================
    # PANEL 1 (TOP-LEFT): 1:1 SCALE ASSEMBLED NIHILUS vs 64x64 HERO_VANGUARD
    # ==========================================================================
    dr.rectangle((16, 56, 1160, 1020), fill=(28, 28, 44, 255), outline=(92, 76, 134, 255))
    dr.text((30, 66), "1) 1:1 TEXEL-PARITY ASSEMBLED NIHILUS (BODY 256x208 + REAPER HEAD 144 + CORE 136 + 4 X-RAY HANDS 144) vs HERO_VANGUARD (64x64)", fill=(255, 198, 214, 255), font=f_sub)

    sc_f = 2
    cx_b, cy_b = 620, 515
    dr.line((32, 920, 1144, 920), fill=(94, 86, 132, 255), width=2)
    dr.text((32, 930), "ARENA HORIZON · TRUE 2x INTEGER PIXEL SCALE (ZERO BLUR)", fill=(162, 170, 206, 255), font=f_sm)

    sig_up = sigil_img.resize((sigil_img.width * sc_f, sigil_img.height * sc_f), Image.Resampling.NEAREST)
    sig_g = sig_up.resize((int(sig_up.width * 2.1), int(sig_up.height * 0.50)), Image.Resampling.NEAREST)
    board.alpha_composite(sig_g, (cx_b - sig_g.width // 2, 920 - sig_g.height // 2))

    # Main Restored Gothic Cathedral Torso + 4-Tier Dorsal Seraphim-Demon Wings (256x208, Front row=0, col=0)
    body_a, _, body_e = _cell("boss_x0_nihilus_abyssal_apocalypse", 0, 0)
    _paste_with_bloom(board, body_a, body_e, cx_b - 128 * sc_f, cy_b - 104 * sc_f, sc_f)

    # Main Chest Core (136x136, Sealed/Heart) seated cleanly INSIDE the Gothic Cathedral Ribcage (leaving robes visible below!)
    core_a, _, core_e = _cell("boss_x0_nihilus_core", 11, 0)
    core_sz = (int(round(136 * 0.78 * sc_f)), int(round(136 * 0.78 * sc_f)))
    board.alpha_composite(core_a.resize(core_sz, Image.Resampling.NEAREST), (cx_b - core_sz[0] // 2, cy_b - 12 * sc_f - core_sz[1] // 2))

    # Anatomical Hooded Grim-Reaper Skull Head (144x144, Front col=0, row=0) seated proudly on the high Gothic collar!
    head_a, _, head_e = _cell("boss_x0_nihilus_head", 0, 0)
    _paste_with_bloom(board, head_a, head_e, cx_b - 72 * sc_f, cy_b - 68 * sc_f - 72 * sc_f, sc_f)

    # Anatomical 2-Bone X-Ray Skeletal Arms (Shoulder -> Humerus -> Elbow -> Twin Radius/Ulna) + NATURALLY ROTATED 4 Hands!
    arm_specs_p1 = [
        # (hand_key, col, row, shoulder_xy, elbow_xy, hand_center_xy)
        ("boss_x0_nihilus_hand_ul", 13, 0, (-40, -34), (-118, -14), (-168, -68)),
        ("boss_x0_nihilus_hand_ur", 13, 0, (40, -34), (118, -14), (168, -68)),
        ("boss_x0_nihilus_hand_ll", 13, 0, (-34, 8), (-118, 68), (-166, 32)),
        ("boss_x0_nihilus_hand_lr", 13, 0, (34, 8), (118, 68), (166, 32)),
    ]
    has_arm_kit = "boss_x0_nihilus_vertebra" in sheets
    for h_key, h_col, h_row, (sx0, sy0), (ex0, ey0), (hx0, hy0) in arm_specs_p1:
        # Forearm vector from elbow -> hand center (screen coords: +Y down!)
        fdx, fdy = float(hx0 - ex0), float(hy0 - ey0)
        flen = max(1e-4, math.hypot(fdx, fdy))
        ux_f, uy_f = fdx / flen, fdy / flen
        # PIL rotate(deg) rotates CCW; quad +Y up is (0, -1) in screen coords -> angle from (0, -1) to (ux_f, uy_f)!
        hand_rot_deg = -math.degrees(math.atan2(ux_f, -uy_f))
        # Exact wrist docking point at 0.34 * 144px back along forearm from hand center
        wx0 = hx0 - ux_f * 46.0
        wy0 = hy0 - uy_f * 46.0
        if has_arm_kit:
            # Draw 7 anatomical skeletal arm segments: shoulder(0) -> humerus(1) -> elbow(2) -> twin forearm(3)
            seg_pts = [
                (0, sx0, sy0, ex0 - sx0, ey0 - sy0, 0.85),
                (1, sx0 * 0.65 + ex0 * 0.35, sy0 * 0.65 + ey0 * 0.35, ex0 - sx0, ey0 - sy0, 0.82),
                (1, sx0 * 0.30 + ex0 * 0.70, sy0 * 0.30 + ey0 * 0.70, ex0 - sx0, ey0 - sy0, 0.80),
                (2, ex0, ey0, (ex0 - sx0) * 0.5 + fdx * 0.5, (ey0 - sy0) * 0.5 + fdy * 0.5, 0.82),
                (3, ex0 * 0.68 + wx0 * 0.32, ey0 * 0.68 + wy0 * 0.32, fdx, fdy, 0.76),
                (3, ex0 * 0.25 + wx0 * 0.75, ey0 * 0.25 + wy0 * 0.75, fdx, fdy, 0.74),
            ]
            for seg_col, px_s, py_s, tdx, tdy, sc_seg in seg_pts:
                sa, _, _ = _cell("boss_x0_nihilus_vertebra", seg_col, 0)
                s_ang = -math.degrees(math.atan2(tdx, -tdy))
                rsz = max(16, int(round(sa.width * sc_seg * sc_f)))
                sa_r = sa.resize((rsz, rsz), Image.Resampling.NEAREST).rotate(s_ang, resample=Image.Resampling.NEAREST, expand=True)
                board.alpha_composite(sa_r, (int(round(cx_b + px_s * sc_f - sa_r.width * 0.5)), int(round(cy_b + py_s * sc_f - sa_r.height * 0.5))))
        ha, _, _ = _cell(h_key, h_col, h_row)
        ha_up = ha.resize((144 * sc_f, 144 * sc_f), Image.Resampling.NEAREST).rotate(hand_rot_deg, resample=Image.Resampling.NEAREST, expand=True)
        board.alpha_composite(ha_up, (int(round(cx_b + hx0 * sc_f - ha_up.width * 0.5)), int(round(cy_b + hy0 * sc_f - ha_up.height * 0.5))))

    # Hero Vanguard (64x64) standing at EXACT same 2x scale!
    hv_path = ROOT / "assets" / "characters" / "hero_vanguard_albedo.png"
    hv_emi_path = ROOT / "assets" / "characters" / "hero_vanguard_emissive.png"
    if hv_path.exists():
        hv_a = Image.open(hv_path).convert("RGBA").crop((0, 0, 64, 64))
        hv_e = Image.open(hv_emi_path).convert("RGBA").crop((0, 0, 64, 64)) if hv_emi_path.exists() else None
        _paste_with_bloom(board, hv_a, hv_e, 56, 920 - 64 * sc_f + 16, sc_f)
        dr.text((46, 954), "HERO_VANGUARD (64x64)", fill=(154, 240, 255, 255), font=f_sm)

    # ==========================================================================
    # PANEL 2 (BOTTOM-LEFT): 8-DIRECTION BODY TURNAROUND (ROWS 0..7) + ACTIONS
    # ==========================================================================
    dr.rectangle((16, 1032, 1656, 1604), fill=(28, 28, 44, 255), outline=(92, 76, 134, 255))
    dr.text((30, 1042), "2) SERAPH-DEMON WINGED BODY (16x24 of 256x208) — 8-DIRECTION TURNAROUND (ROWS 0..7) & KEY ACTIONS (IDLE / WINDUP / FLARE / BLITZ / COLLAPSE / PITCH)", fill=(148, 238, 224, 255), font=f_sub)

    dir_lbls = ["R0 FRONT", "R1 FR-L", "R2 SIDE-L", "R3 BK-L", "R4 BACK", "R5 BK-R", "R6 SIDE-R", "R7 FR-R"]
    for di in range(8):
        da, _, de = _cell("boss_x0_nihilus_abyssal_apocalypse", 0, di)
        _draw_fit_card(28 + di * 202, 1070, 194, 164, f"BODY {dir_lbls[di]}", da, de)

    body_actions = [
        ("C0 IDLE", 0, 0, False),
        ("C3 FLAP", 3, 0, False),
        ("C8 WINDUP", 8, 0, False),
        ("C10 FLARE", 10, 0, False),
        ("C14 BLITZ", 14, 0, False),
        ("C15 COLLAPSE", 15, 0, False),
        ("TOP +28° (R8)", 0, 8, False),
        ("LOW -16° / NRM", 0, 16, True),
    ]
    for ai, (albl, ac, ar, is_nrm) in enumerate(body_actions):
        aa, an, ae = _cell("boss_x0_nihilus_abyssal_apocalypse", ac, ar)
        _draw_fit_card(28 + ai * 202, 1318, 194, 164, albl, an if is_nrm else aa, None if is_nrm else ae)

    # ==========================================================================
    # PANEL 3 (TOP-RIGHT): HOODED GRIM-REAPER SKULL HEAD (8-DIR x 3-PITCH + ROAR)
    # ==========================================================================
    dr.rectangle((1174, 56, 2864, 534), fill=(28, 28, 44, 255), outline=(92, 76, 134, 255))
    dr.text((1188, 66), "3) HOODED GRIM-REAPER / LICH SKULL HEAD (16x24 of 144x144, IMAGE 3) — 8-DIR TURNAROUND + 3 PITCH BANDS + ROAR & NORMAL", fill=(255, 224, 152, 255), font=f_sub)

    head_top_row = [
        ("R0 FRONT", 0, 0, False), ("R1 3/4-L", 0, 1, False), ("R2 SIDE-L", 0, 2, False), ("R3 BK-3/4", 0, 3, False),
        ("R4 BACK", 0, 4, False), ("R6 SIDE-R", 0, 6, False), ("R7 3/4-R", 0, 7, False), ("C7 WINDUP", 7, 0, False),
        ("C10 ROAR!", 10, 0, False), ("C10 ROAR 3/4", 10, 1, False), ("C15 COLLAPSE", 15, 0, False),
    ]
    for hi, (hlbl, hc, hr, hn) in enumerate(head_top_row):
        ha, hnm, he = _cell("boss_x0_nihilus_head", hc, hr)
        _draw_fit_card(1188 + hi * 151, 94, 144, 144, hlbl, hnm if hn else ha, None if hn else he)

    head_pitch_row = [
        ("TOP +28° FRONT", 0, 8, False), ("TOP +28° 3/4", 0, 9, False), ("TOP +28° SIDE", 0, 10, False), ("TOP +28° BACK", 0, 12, False),
        ("LOW -16° FRONT", 0, 16, False), ("LOW -16° 3/4", 0, 17, False), ("LOW -16° SIDE", 0, 18, False), ("LOW -16° BACK", 0, 20, False),
        ("ROAR TOP +28°", 10, 8, False), ("ROAR LOW -16°", 10, 16, False), ("HEAD 3D NORMAL", 0, 0, True),
    ]
    for hi, (hlbl, hc, hr, hn) in enumerate(head_pitch_row):
        ha, hnm, he = _cell("boss_x0_nihilus_head", hc, hr)
        _draw_fit_card(1188 + hi * 151, 286, 144, 144, hlbl, hnm if hn else ha, None if hn else he)

    # ==========================================================================
    # PANEL 4 (MID-RIGHT): ALL 4 ROLE-MODDED X-RAY SKELETAL VOID HANDS (IMAGE 2)
    # ==========================================================================
    dr.rectangle((1174, 546, 2864, 1020), fill=(28, 28, 44, 255), outline=(92, 76, 134, 255))
    dr.text((1188, 556), "4) 4 ROLE-MODDED ANATOMICAL X-RAY SKELETAL VOID HANDS (16x24 of 144x144, IMAGE 2) — FRONT / 3/4 / SIDE / BACK / SLAM / SPELL / SEVERED", fill=(168, 224, 255, 255), font=f_sub)

    hand_rows_ui = [
        ("boss_x0_nihilus_hand_ll", "LL SHACKLE"),
        ("boss_x0_nihilus_hand_lr", "LR SCYTHE"),
        ("boss_x0_nihilus_hand_ul", "UL NIGHTMARE"),
        ("boss_x0_nihilus_hand_ur", "UR CHRONO"),
    ]
    hand_cols_ui = [
        ("X-RAY C13 FRONT", 13, 0),
        ("WAVE C2 3/4", 2, 1),
        ("SIDE R2", 13, 2),
        ("BACK R4", 13, 4),
        ("SLAM C9", 9, 0),
        ("SEVERED C15", 15, 0),
    ]
    # Lay out 2x2 quadrants inside Panel 4 (each hand shows 5 crisp 102x102 previews!)
    for h_i, (h_key, h_tag) in enumerate(hand_rows_ui):
        qx = 1188 + (h_i % 2) * 836
        qy = 584 + (h_i // 2) * 214
        dr.text((qx, qy), f"{h_tag} ({h_key})", fill=(255, 214, 146, 255), font=f_sm)
        for ci_u, (clbl, cc, cr) in enumerate(hand_cols_ui):
            ha, _, he = _cell(h_key, cc, cr)
            _draw_fit_card(qx + ci_u * 137, qy + 18, 130, 130, clbl, ha, he)

    # ==========================================================================
    # PANEL 5 (BOTTOM-RIGHT): MAIN CHEST CORE (R0..R23) & 4 INVINCIBLE HAND WRAITHS
    # ==========================================================================
    dr.rectangle((1668, 1032, 2864, 1604), fill=(28, 28, 44, 255), outline=(92, 76, 134, 255))
    dr.text((1682, 1042), "5) CHEST CORE (16x24 of 136x136) & 4 SEPARATE 24-VIEW INVINCIBLE HAND WRAITHS (8x24 of 80x80)", fill=(255, 198, 224, 255), font=f_sub)

    core_cards = [
        ("CORE C0 SEALED", 0, 0, False),
        ("CORE C0 SIDE", 0, 2, False),
        ("CORE C0 BACK", 0, 4, False),
        ("CORE C8 CRACK", 8, 0, False),
        ("CORE C12 HEART", 12, 0, False),
        ("CORE C15 OVERLOAD", 15, 0, False),
        ("CORE 3D NORMAL", 12, 0, True),
    ]
    for ci_c, (clbl, cc, cr, cn) in enumerate(core_cards):
        ca, cnm, ce = _cell("boss_x0_nihilus_core", cc, cr)
        _draw_fit_card(1682 + ci_c * 168, 1072, 158, 158, clbl, cnm if cn else ca, None if cn else ce)

    wraith_names = ["WRAITH 0 VIOLET", "WRAITH 1 CRIMSON", "WRAITH 2 EMERALD", "WRAITH 3 CHRONO"]
    for wi in range(4):
        wk = f"nihilus_hand_wraith_{wi}"
        wx0 = 1682 + wi * 294
        dr.text((wx0, 1262), f"{wraith_names[wi]} (8x24 of 80x80)", fill=(182, 240, 255, 255), font=f_sm)
        for si_w, (slbl, wc, wr) in enumerate([("FLY F", 1, 0), ("SIDE", 1, 2), ("FIRE!", 6, 0)]):
            wa, _, we = _cell(wk, wc, wr)
            _draw_fit_card(wx0 + si_w * 94, 1282, 88, 88, slbl, wa, we)

    summary_lines = [
        "TRUE 24-VIEW (8 YAW x 3 PITCH) ASSET MANIFEST (10 CORE SHEETS + VFX + BGM):",
        "- Body: 16x24 of 256x208 (4096x4992) · Head (Reaper Skull): 16x24 of 144x144 (2304x3456)",
        "- 4 Role-Modded X-Ray Hands (ll/lr/ul/ur): EACH 16x24 of 144x144 (2304x3456) · Chest Core: 16x24 of 136x136 (2176x3264)",
        "- 4 Invincible Hand Wraiths (0/1/2/3): EACH 8x24 of 80x80 (640x1920) · Preserved VFX & 165 BPM Stereo OST intact!",
    ]
    for li, line in enumerate(summary_lines):
        dr.text((1682, 1424 + li * 28), line, fill=(255, 228, 146, 255) if li == 0 else (188, 206, 236, 255), font=f_sub if li == 0 else f_sm)

    out_path = EXPORTS_DIR / "turnaround_boss_x0_nihilus_anatomy.png"
    tmp_path = EXPORTS_DIR / "turnaround_boss_x0_nihilus_anatomy.tmp.png"
    board.save(tmp_path)
    for attempt in range(5):
        try:
            os.replace(tmp_path, out_path)
            break
        except OSError:
            if attempt == 4:
                raise
            time.sleep(0.25)
    return out_path


# ==============================================================================
# WORKER DISPATCH & MAIN
# ==============================================================================
def _run_sprite_task(task_id: str) -> tuple:
    ramps, emi_mats, spec_mats = build_nihilus_materials()
    if task_id.startswith("body_chunk:"):
        _, cs, ce = task_id.split(":")
        return _bake_body_cols(int(cs), int(ce), ramps, emi_mats, spec_mats)
    if task_id.startswith("head_chunk:"):
        _, cs, ce = task_id.split(":")
        return _bake_head_cols(int(cs), int(ce), ramps, emi_mats, spec_mats)
    if task_id.startswith("hand_chunk:"):
        _, role, cs, ce = task_id.split(":")
        return _bake_hand_cols(role, int(cs), int(ce), ramps, emi_mats, spec_mats)
    if task_id.startswith("core_chunk:"):
        _, cs, ce = task_id.split(":")
        return _bake_core_cols(int(cs), int(ce), ramps, emi_mats, spec_mats)
    if task_id.startswith("wraith:"):
        wi = int(task_id.split(":")[1])
        return _bake_hand_wraith_24(wi, ramps, emi_mats, spec_mats)
    if task_id == "claw_l":
        return _bake_claw_l_sheet(ramps, emi_mats, spec_mats)
    if task_id == "claw_r":
        return _bake_claw_r_sheet(ramps, emi_mats, spec_mats)
    if task_id == "wing_organ":
        return _bake_wing_organ_sheet(ramps, emi_mats, spec_mats)
    if task_id == "vertebra":
        return _bake_vertebra_sheet(ramps, emi_mats, spec_mats)
    if task_id == "deathray":
        return _bake_deathray_beam_trio(ramps)
    if task_id == "deathray_cap":
        return _bake_deathray_cap_sheet(ramps, emi_mats, spec_mats)
    if task_id == "cc":
        return _bake_cc_sheet(ramps, emi_mats, spec_mats)
    if task_id == "doom_sphere":
        return _bake_doom_sphere_sheet(ramps, emi_mats, spec_mats)
    return _bake_projectile_sheet(ramps, emi_mats, spec_mats)


def bake_all_nihilus() -> int:
    t0 = time.perf_counter()
    CREATURES_DIR.mkdir(parents=True, exist_ok=True)
    VFX_DIR.mkdir(parents=True, exist_ok=True)
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)

    only_bha = "--only-body-head-arm" in sys.argv
    tasks: list[str] = []
    # Fine 2-col chunks for heaviest sheet (256x208 Body) for even multi-core load balancing!
    for cs in range(0, 16, 2):
        tasks.append(f"body_chunk:{cs}:{cs + 2}")
    for cs in (0, 4, 8, 12):
        tasks.append(f"head_chunk:{cs}:{cs + 4}")
        if not only_bha:
            tasks.append(f"core_chunk:{cs}:{cs + 4}")
            for role in ("hand_ll", "hand_lr", "hand_ul", "hand_ur"):
                tasks.append(f"hand_chunk:{role}:{cs}:{cs + 4}")
    if not only_bha:
        for wi in range(4):
            tasks.append(f"wraith:{wi}")

    # Preserve existing legacy sheets on disk unless missing or --rebuild-legacy passed!
    rebuild_legacy = "--rebuild-legacy" in sys.argv
    if not only_bha:
        for leg_task, leg_key in (
            ("claw_l", "boss_x0_nihilus_claw_l"),
            ("claw_r", "boss_x0_nihilus_claw_r"),
            ("wing_organ", "boss_x0_nihilus_wing_organ"),
        ):
            if rebuild_legacy or not (CREATURES_DIR / f"{leg_key}_albedo.png").exists():
                tasks.append(leg_task)
            else:
                print(f"[Nihilus] Preserved existing legacy {leg_key}_{{albedo,normal,emissive}}.png")

    # Always bake redesigned skeletal arm joint sheet (`vertebra`); full VFX unless --only-body-head-arm or --skip-vfx
    if only_bha:
        tasks.append("vertebra")
    elif "--skip-vfx" not in sys.argv:
        tasks.extend(["vertebra", "proj", "deathray", "deathray_cap", "cc", "doom_sphere"])

    workers = min(len(tasks), max(2, min(16, os.cpu_count() or 8)))
    print(f"[Nihilus] Baking TRUE 24-View Nihilus ({'Body+Head+ArmJoints' if only_bha else '10 x 24-view sheets + VFX'}) via {len(tasks)} parallel jobs on {workers} workers...")

    # Pre-allocate stitched canvases for active chunked 24-view sheets
    all_chunk_targets: dict[str, tuple[str, int, int, int]] = {
        "body_chunk": ("boss_x0_nihilus_abyssal_apocalypse", 256, 208, 16),
        "head_chunk": ("boss_x0_nihilus_head", 144, 144, 16),
        "core_chunk": ("boss_x0_nihilus_core", 136, 136, 16),
        "hand_chunk:hand_ll": ("boss_x0_nihilus_hand_ll", 144, 144, 16),
        "hand_chunk:hand_lr": ("boss_x0_nihilus_hand_lr", 144, 144, 16),
        "hand_chunk:hand_ul": ("boss_x0_nihilus_hand_ul", 144, 144, 16),
        "hand_chunk:hand_ur": ("boss_x0_nihilus_hand_ur", 144, 144, 16),
    }
    chunk_targets = {k: v for k, v in all_chunk_targets.items() if (not only_bha) or k in ("body_chunk", "head_chunk")}
    stitched: dict[str, tuple[Image.Image, Image.Image, Image.Image, int, int]] = {}
    for ck, (_, fw, fh, ncols) in chunk_targets.items():
        stitched[ck] = (
            Image.new("RGBA", (fw * ncols, fh * 24), (0, 0, 0, 0)),
            Image.new("RGBA", (fw * ncols, fh * 24), (128, 128, 255, 0)),
            Image.new("RGBA", (fw * ncols, fh * 24), (0, 0, 0, 0)),
            fw,
            fh,
        )

    sheets: dict[str, tuple[Image.Image, Image.Image, Image.Image, int, int]] = {}
    total_violations = 0

    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        for res in ex.map(_run_sprite_task, tasks):
            tag = res[0]
            if tag in stitched:
                _, col_start, alb_c, nrm_c, emi_c = res
                alb_s, nrm_s, emi_s, fw, fh = stitched[tag]
                alb_s.paste(alb_c, (col_start * fw, 0))
                nrm_s.paste(nrm_c, (col_start * fw, 0))
                emi_s.paste(emi_c, (col_start * fw, 0))
            else:
                key, alb, nrm, emi, fw, fh = res
                out_dir = VFX_DIR if key.startswith("vfx_") else CREATURES_DIR
                alb.save(out_dir / f"{key}_albedo.png")
                nrm.save(out_dir / f"{key}_normal.png")
                emi.save(out_dir / f"{key}_emissive.png")
                sheets[key] = (alb, nrm, emi, fw, fh)
                if key == "vfx_boss_x0_nihilus_deathray":
                    n_viol, msg = _verify_deathray_beam(alb)
                else:
                    n_viol, msg = _verify_margins_strict(key, alb, fw, fh, min_margin=4)
                print(msg)
                total_violations += n_viol

    # Save & strictly verify all stitched 24-view sheets!
    for ck, (key, fw, fh, _) in chunk_targets.items():
        alb, nrm, emi, _, _ = stitched[ck]
        alb.save(CREATURES_DIR / f"{key}_albedo.png")
        nrm.save(CREATURES_DIR / f"{key}_normal.png")
        emi.save(CREATURES_DIR / f"{key}_emissive.png")
        sheets[key] = (alb, nrm, emi, fw, fh)
        n_viol, msg = _verify_margins_strict(key, alb, fw, fh, min_margin=4)
        print(msg)
        total_violations += n_viol

    # Load unchanged existing 24-view sheets when running --only-body-head-arm so Turnaround Board renders completely!
    if only_bha:
        for ex_key, fw_e, fh_e in (
            ("boss_x0_nihilus_core", 136, 136),
            ("boss_x0_nihilus_hand_ll", 144, 144),
            ("boss_x0_nihilus_hand_lr", 144, 144),
            ("boss_x0_nihilus_hand_ul", 144, 144),
            ("boss_x0_nihilus_hand_ur", 144, 144),
            ("nihilus_hand_wraith_0", 80, 80),
            ("nihilus_hand_wraith_1", 80, 80),
            ("nihilus_hand_wraith_2", 80, 80),
            ("nihilus_hand_wraith_3", 80, 80),
        ):
            sheets[ex_key] = (
                Image.open(CREATURES_DIR / f"{ex_key}_albedo.png").convert("RGBA"),
                Image.open(CREATURES_DIR / f"{ex_key}_normal.png").convert("RGBA"),
                Image.open(CREATURES_DIR / f"{ex_key}_emissive.png").convert("RGBA"),
                fw_e,
                fh_e,
            )

    sigil_img = bake_nihilus_sigil()
    n_sig_viol, sig_msg = _verify_margins_strict("sigil_x0", sigil_img, 96, 96, min_margin=4)
    print(sig_msg)
    total_violations += n_sig_viol

    out_wav = AUDIO_DIR / "bgm_boss_nihilus_apocalypse.wav"
    if out_wav.exists() and out_wav.stat().st_size > 1_000_000 and "--rebuild-bgm" not in sys.argv:
        print(f"[Nihilus OST] Preserved existing {out_wav.name} ({out_wav.stat().st_size} bytes; pass --rebuild-bgm to resynthesize)")
    else:
        stats, wav_path = bake_nihilus_bgm()
        print(
            f"[Nihilus OST] Baked {wav_path.name}: {stats['dur_s']:.2f}s stereo | "
            f"RMS={stats['rms']:.3f} Peak={stats['peak']:.3f} Dyn={stats['dyn_contrast']:.2f}x "
            f"Corr={stats['stereo_corr']:.2f} LoopJump={stats['loop_jump']:.5f}"
        )

    board_path = render_anatomy_turnaround(sheets, sigil_img)
    dt = time.perf_counter() - t0
    print(f"[Nihilus] Turnaround board saved: {board_path}")
    print(f"[Nihilus] COMPLETE in {dt:.2f}s (total margin violations = {total_violations})!")
    return total_violations


if __name__ == "__main__":
    sys.exit(1 if bake_all_nihilus() > 0 else 0)
