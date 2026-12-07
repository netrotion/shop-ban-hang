#!/usr/bin/env python3
"""
Monumental True 2D3D / HD-2D Multi-Part Final Boss Baker:
  Đấng Hư Vô Nihilus (`boss_x0_nihilus_abyssal_apocalypse`)

Bakes 100% original Gothic-Cosmic Shattered Eclipse Seraph-Leviathan assets
(ZERO Moon Lord squid copy, ZERO untextured 3D low-poly primitives!):
  1. Torso Cathedral Backdrop (4x4 of 320x256 = 1280x1024):
       assets/creatures/boss_x0_nihilus_abyssal_apocalypse_{albedo,normal,emissive}.png
  2. Node 1 — Head Crown Eye (8x4 of 192x192 = 1536x768):
       assets/creatures/boss_x0_nihilus_head_{albedo,normal,emissive}.png
  3. Node 2 — Left Shackle Claw (8x4 of 192x192 = 1536x768):
       assets/creatures/boss_x0_nihilus_claw_l_{albedo,normal,emissive}.png
  4. Node 3 — Right Reaper Claw (8x4 of 192x192 = 1536x768):
       assets/creatures/boss_x0_nihilus_claw_r_{albedo,normal,emissive}.png
  5. Nodes 4 & 5 — Wing Organs (8x4 of 160x160 = 1280x640):
       assets/creatures/boss_x0_nihilus_wing_organ_{albedo,normal,emissive}.png
  6. Node 6 — Singularity Heart Core (8x4 of 176x176 = 1408x704):
       assets/creatures/boss_x0_nihilus_core_{albedo,normal,emissive}.png
  7. Spine-Vertebrae & Tendril Connector (4x2 of 64x64 = 256x128):
       assets/creatures/boss_x0_nihilus_vertebra_{albedo,normal,emissive}.png
  8. Bespoke Projectile Sheet (6x8 of 48x48 = 288x384):
       assets/vfx/boss_skills/vfx_boss_x0_nihilus_singularity_eye_{albedo,normal,emissive}.png
  9. Seamless Colossal Deathray Beam Trio (128x256 seamless tileable along Y):
       assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_{albedo,normal,emissive}.png
 10. Deathray Muzzle Maw & Impact Obliteration Burst (4x2 of 96x96 = 384x192):
       assets/vfx/boss_skills/vfx_boss_x0_nihilus_deathray_cap_{albedo,normal,emissive}.png
 11. Abyssal Shackle Stake, Chain Link & 4 Player CC Sprites (4x6 of 64x64 = 256x384):
       assets/vfx/boss_skills/vfx_boss_x0_nihilus_cc_{albedo,normal,emissive}.png
 12. Abyssal Doom Singularity Sphere (6x2 of 96x96 = 576x192):
       assets/vfx/boss_skills/vfx_boss_x0_nihilus_doom_sphere_{albedo,normal,emissive}.png
 13. Bespoke Ground Telegraph Sigil (96x96):
       assets/vfx/boss_skills/sigil_x0.png
 14. Bespoke Final Boss Stereo BGM (44100 Hz 16-bit Stereo PCM seamless loop, 34.91s):
       assets/audio/bgm_boss_nihilus_apocalypse.wav
 15. Anatomy & Megalophobia Scale Turnaround Board:
       exports/turnaround_boss_x0_nihilus_anatomy.png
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

# Preserved Material Slot IDs (1..9) + Specialized VFX Material IDs (10..12)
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

OUTLINE_INK: tuple[int, int, int] = (11, 7, 20)

# Cols 0..7 subtle yaw sweep (-28..+28 deg) for multi-part nodes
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
    }
    emi_mats = {
        M_EMI_CRIMSON: ((255, 118, 158), (242, 22, 82)),
        M_EMI_VIOLET: ((234, 158, 255), (196, 46, 255)),
        M_EMI_CYAN: ((168, 248, 255), (42, 222, 248)),
        M_EMI_WHITEHOT: ((255, 248, 232), (255, 96, 168)),
        M_EMI_EMERALD: ((196, 255, 228), (38, 228, 146)),
    }
    spec_mats = {M_OBSIDIAN, M_GOLD, M_BONE, M_CRIMSON, M_CHRONO_ICE, M_IRON}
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
# 1. TORSO CATHEDRAL BACKDROP (4x4 of 320x256 = 1280x1024)
# ==============================================================================
def _bake_torso_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw, fh = 320, 256
    alb_s = Image.new("RGBA", (fw * 4, fh * 4), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 4, fh * 4), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 4, fh * 4), (0, 0, 0, 0))

    for row in range(4):
        for col in range(4):
            t_u = col / 4.0
            ang = t_u * math.tau
            s = math.sin(ang)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=8.5, foot_row_from_bottom=127.5)
            buf.set_camera_yaw(0.0)

            is_p23 = row == 1
            is_p4 = row == 2
            is_stag = row == 3

            # Monumental posing while strictly staying inside x in [-145, +145], y in [-115, +115]!
            breath = 1.0 + 0.045 * s
            rib_split = 0.0 if row == 0 else (4.6 if is_p23 else (12.0 + 1.8 * abs(s) if is_p4 else -1.2))
            hunch_deg = 18.0 if is_stag else (-4.5 * float(is_p4))
            roll_deg = -6.0 + 2.8 * s if is_stag else 0.0
            wing_spread = 0.96 if row == 0 else (1.02 if is_p23 else (1.04 if is_p4 else 0.86))
            wing_drop = -1.5 if row == 0 else (3.5 if is_p23 else (5.5 if is_p4 else -14.0))
            flap = s * (3.6 if not is_stag else 1.8)
            R_t = rot_z(roll_deg) @ rot_x(hunch_deg) @ rot_y(s * 2.2 if not is_stag else s * 5.2)

            def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_t @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(v[1]), float(v[2]))

            # 1. Giant Fractured Golden-Obsidian Eclipse Crown Arch behind neck (z = -18)
            halo_c = tp(0.0, 50.0, -18.0)
            if is_p4:
                for si in range(6):
                    a0 = si * math.tau / 6.0 + 0.14 + s * 0.04
                    blast = 5.5 + 1.5 * math.sin(ang + si)
                    hc_s = (halo_c[0] + math.cos(a0 + 0.4) * blast, halo_c[1] + math.sin(a0 + 0.4) * blast, halo_c[2])
                    _add_ring_tube(buf, hc_s, 47.0, 3.2, 2.2, M_GOLD if si % 2 == 0 else M_OBSIDIAN, 10 + si, rot_mat=R_t @ rot_z(si * 5.0), segs=9, arc_start=a0, arc_span=math.tau / 8.5)
                    sp0 = (hc_s[0] + math.cos(a0 + 0.4) * 48.0, hc_s[1] + math.sin(a0 + 0.4) * 48.0, hc_s[2])
                    sp1 = (hc_s[0] + math.cos(a0 + 0.4) * 59.0, hc_s[1] + math.sin(a0 + 0.4) * 59.0, hc_s[2] - 2.0)
                    buf.add_spline_tube([sp0, sp1], [2.6, 0.35], None, mat_id=M_EMI_CRIMSON, part_id=18 + si, n_rings=6, n_sides=8)
                _add_ring_tube(buf, halo_c, 39.0, 2.1, 1.5, M_EMI_CRIMSON, 19, rot_mat=R_t, segs=24)
            elif is_stag:
                for si in range(4):
                    a0 = -0.3 + si * 1.45
                    hc_s = (halo_c[0], halo_c[1] - 5.0 - si * 1.0, halo_c[2])
                    _add_ring_tube(buf, hc_s, 46.0, 2.8, 1.9, M_OBSIDIAN if si % 2 else M_GOLD, 10 + si, rot_mat=R_t @ rot_z(-8.0 + si * 4.0), segs=7, arc_start=a0, arc_span=0.95)
            else:
                _add_ring_tube(buf, halo_c, 52.0, 3.2, 2.2, M_GOLD, 10, rot_mat=R_t, segs=28, arc_start=-0.35, arc_span=math.pi + 0.70)
                _add_ring_tube(buf, halo_c, 44.0, 2.5, 1.7, M_OBSIDIAN, 11, rot_mat=R_t, segs=26, arc_start=-0.30, arc_span=math.pi + 0.60)
                if is_p23:
                    _add_ring_tube(buf, halo_c, 48.0, 1.7, 1.2, M_EMI_CRIMSON, 12, rot_mat=R_t, segs=26, arc_start=-0.25, arc_span=math.pi + 0.50)
                for si in range(11):
                    sa = -0.22 + (si / 10.0) * (math.pi + 0.44)
                    sp0 = (halo_c[0] + math.cos(sa) * 53.0, halo_c[1] + math.sin(sa) * 53.0, halo_c[2])
                    sp_l = 13.5 if si % 2 == 0 else 8.0
                    sp1 = (halo_c[0] + math.cos(sa) * (53.0 + sp_l), halo_c[1] + math.sin(sa) * (53.0 + sp_l), halo_c[2])
                    buf.add_spline_tube([sp0, sp1], [2.5, 0.35], None, mat_id=M_EMI_CRIMSON if (is_p23 and si % 2 == 0) else M_GOLD, part_id=13, n_rings=6, n_sides=8)

            # 2. 6 Horizon-Spanning Multi-Layered Tattered Seraph Wings (~88% of 320px width!)
            for sw in (-1.0, 1.0):
                p_off = 0 if sw < 0 else 10
                # Upper colossal seraph wing pair
                _add_nihilus_seraph_wing(
                    buf,
                    tp(sw * 20.0, 38.0, -10.0),
                    tp(sw * (66.0 * wing_spread), 62.0 + wing_drop + flap, -14.0),
                    tp(sw * (116.0 * wing_spread), 80.0 + wing_drop * 1.1 + flap, -16.0),
                    side=sw, mat_arm=M_GOLD, mat_covert=M_OBSIDIAN, mat_primary=M_VESTMENT,
                    mat_vein_emi=M_EMI_CRIMSON if (is_p23 or is_p4) else M_CRIMSON,
                    part_base=20 + p_off, n_feathers=10, feather_len=28.0, feather_w=5.0,
                    arm_radii=(4.2, 3.2, 1.15), spur_scale=1.75,
                    down_vec=(0.0, -1.0, -0.22), vein_flare=(is_p23 or is_p4),
                )
                # Middle broad obsidian-crimson wing pair
                _add_nihilus_seraph_wing(
                    buf,
                    tp(sw * 18.0, 18.0, -11.0),
                    tp(sw * (61.0 * wing_spread), 29.0 + wing_drop * 0.5 - flap * 0.6, -15.0),
                    tp(sw * (108.0 * wing_spread), 34.0 + wing_drop * 0.5 - flap * 0.8, -17.0),
                    side=sw, mat_arm=M_OBSIDIAN, mat_covert=M_VESTMENT, mat_primary=M_CRIMSON if is_p4 else M_OBSIDIAN,
                    mat_vein_emi=M_EMI_VIOLET if (is_p23 or is_p4) else M_CRIMSON,
                    part_base=40 + p_off, n_feathers=9, feather_len=25.0, feather_w=4.6,
                    arm_radii=(3.8, 2.8, 1.05), spur_scale=1.55,
                    down_vec=(0.0, -1.0, -0.20), vein_flare=(is_p23 or is_p4),
                )
                # Lower draped tattered pinion pair
                _add_nihilus_seraph_wing(
                    buf,
                    tp(sw * 15.0, 0.5, -10.5),
                    tp(sw * (46.0 * wing_spread), -8.0 + wing_drop * 0.4 - flap * 0.5, -14.0),
                    tp(sw * (78.0 * wing_spread), -22.0 + wing_drop * 0.4 - flap * 0.7, -16.0),
                    side=sw, mat_arm=M_BONE, mat_covert=M_OBSIDIAN, mat_primary=M_VESTMENT,
                    mat_vein_emi=M_EMI_CRIMSON if is_p4 else M_EMI_VIOLET,
                    part_base=60 + p_off, n_feathers=7, feather_len=21.5, feather_w=4.1,
                    arm_radii=(3.3, 2.4, 0.90), spur_scale=1.35,
                    down_vec=(0.0, -1.0, -0.18), vein_flare=is_p4,
                )

            # 3. Grand Layered Abyssal Vestments & Tattered Cathedral Robes below
            buf.add_billowing_cloth(
                [tp(-30.0, -16.0, -6.5), tp(0.0, -14.0, -9.0), tp(30.0, -16.0, -6.5)],
                [tp(-50.0, -106.0, -18.0), tp(0.0, -115.0, -21.0), tp(50.0, -106.0, -18.0)],
                M_VESTMENT, 80, relief=sc.RELIEF_BROCADE, belly=7.5, pleat_amp=3.2, pleat_freq=6, tatter_amp=0.32, seed=41, trim_mat=M_GOLD,
            )
            # Inner crimson-gold liturgical altar apron panel
            buf.add_billowing_cloth(
                [tp(-15.0, -18.0, 3.0), tp(0.0, -16.0, 5.0), tp(15.0, -18.0, 3.0)],
                [tp(-21.0, -104.0, 2.0), tp(0.0, -110.0, 3.5), tp(21.0, -104.0, 2.0)],
                M_CRIMSON if is_p4 else M_VESTMENT, 81, relief=sc.RELIEF_BROCADE, belly=3.8, belly_dir=(0.0, 0.0, 1.0),
                pleat_amp=1.8, pleat_freq=4, tatter_amp=0.26, seed=13, trim_mat=M_GOLD,
            )
            # Front tattered cathedral stole ribbons flanking lower pelvis
            for sx in (-1.0, 1.0):
                buf.add_billowing_cloth(
                    [tp(sx * 9.5, -20.0, 9.0), tp(sx * 18.0, -21.0, 7.0), tp(sx * 25.0, -23.0, 4.0)],
                    [tp(sx * 14.0, -96.0, 6.0), tp(sx * 26.0, -102.0, 2.0), tp(sx * 36.0, -90.0, -3.0)],
                    M_OBSIDIAN, 82 if sx < 0 else 83, relief=sc.RELIEF_BROCADE, belly=3.0, belly_dir=(0.0, 0.0, 1.0),
                    pleat_amp=1.8, pleat_freq=3, tatter_amp=0.28, seed=19 + int(sx > 0), trim_mat=M_CRIMSON if is_p4 else M_GOLD,
                )

            # 4. Monumental Cathedral Ribcage & Gaping Central Core Cavity!
            cav_relief = sc.RELIEF_VORONOI_BASALT if (is_p23 or is_p4) else sc.RELIEF_FLUTED_ARMOR
            buf.sculpt_ellipsoid(tp(0.0, 11.5, -8.5), (25.5 + rib_split * 0.65, 32.5, 9.0), M_OBSIDIAN, 85, local_rot=R_t, relief=cav_relief)
            if is_p23 or is_p4:
                buf.sculpt_ellipsoid(tp(0.0, 11.5, -4.5), (14.0 + rib_split * 0.55, 19.5, 4.6), M_CRIMSON if is_p23 else M_EMI_CRIMSON, 86, local_rot=R_t)

            # Massive Segmented Thoracic Spine
            buf.add_spline_tube(
                [tp(0.0, -42.0, -5.0), tp(0.0, -16.0, -7.5), tp(0.0, 14.0, -9.5), tp(0.0, 48.0, -7.0)],
                [5.8, 8.2, 7.4, 6.2], None, mat_id=M_OBSIDIAN, part_id=87, relief=sc.RELIEF_BONE_VEIN, n_rings=16, n_sides=12,
            )
            # Heavy Armored Pelvic Sacrum Obsidian-Gold Plate
            buf.add_lofted_shell(
                [tp(0.0, -40.0, 1.0), tp(0.0, -27.0, 2.5), tp(0.0, -16.5, 1.5)],
                lambda vt, th: (15.0 + 9.2 * vt + 2.6 * math.cos(th * 4.0), 9.5 + 4.2 * vt),
                M_OBSIDIAN, 88, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=20, rot_mat=R_t,
            )
            buf.sculpt_ellipsoid(tp(0.0, -25.0, 11.5), (7.5, 9.6, 4.4), M_GOLD, 89, local_rot=R_t, relief=sc.RELIEF_FLUTED_ARMOR)
            buf.sculpt_ellipsoid(tp(0.0, -25.0, 14.6), (3.2, 4.6, 2.0), M_EMI_CRIMSON if (is_p23 or is_p4) else M_OBSIDIAN, 130, local_rot=R_t)

            # 7 Pairs of Thick Curved Gothic Bone-Gold Cathedral Ribs sweeping around the gaping Core cavity!
            for ri in range(7):
                u_r = ri / 6.0
                ry = -13.0 + u_r * 50.0
                r_span = (27.5 + 11.5 * math.sin(u_r * math.pi * 0.85)) * breath + rib_split
                tip_gap = 10.5 + rib_split * 1.35 + (6.8 if ri in (1, 2, 3, 4) else 0.0)
                rib_mat = M_BONE if ri % 2 == 0 else M_OBSIDIAN
                for sx in (-1.0, 1.0):
                    p_spine = tp(sx * (6.2 + rib_split * 0.35), ry + 3.0, -8.0)
                    p_mid = tp(sx * r_span, ry - 0.8, 5.5)
                    p_tip = tp(sx * tip_gap, ry - 4.8, 16.5 + rib_split * 0.4)
                    buf.add_spline_tube(
                        [p_spine, p_mid, p_tip],
                        [3.8, 3.15, 1.25], [3.0, 2.5, 0.95],
                        mat_id=rib_mat, part_id=90 + ri * 2 + int(sx > 0),
                        relief=sc.RELIEF_BONE_VEIN, n_rings=10, n_sides=10,
                    )
                    buf.sculpt_ellipsoid(p_tip, (1.85, 2.2, 1.85), M_GOLD, 108 + ri)

            # 5. Broad Armored Gothic Obsidian Shoulder Pauldrons, Collar Buttresses & Spiked Horns
            for sx in (-1.0, 1.0):
                p_clav0 = tp(sx * (10.5 + rib_split * 0.55), 39.0, 8.0)
                p_clav1 = tp(sx * 37.5, 42.0, 2.0)
                buf.add_spline_tube([p_clav0, tp(sx * 23.0, 45.0, 7.0), p_clav1], [4.4, 4.2, 5.0], None, mat_id=M_GOLD, part_id=112, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=10)
                # Broad multi-tiered gothic fluted shoulder pauldron + secondary outer pauldron shield
                sh_c = tp(sx * 40.5, 39.0, 0.5)
                buf.sculpt_ellipsoid(sh_c, (16.5, 13.0, 14.0), M_OBSIDIAN, 114 if sx < 0 else 115, local_rot=R_t @ rot_z(-sx * 24.0), relief=sc.RELIEF_FLUTED_ARMOR)
                buf.sculpt_ellipsoid(tp(sx * 48.0, 42.0, 3.0), (12.0, 9.5, 10.5), M_GOLD if is_p4 else M_VESTMENT, 124 if sx < 0 else 125, local_rot=R_t @ rot_z(-sx * 34.0), relief=sc.RELIEF_FLUTED_ARMOR)
                # Dual towering spiked shoulder buttresses
                buf.add_spline_tube(
                    [tp(sx * 38.0, 45.0, 1.0), tp(sx * 51.0, 58.0, 0.0), tp(sx * 56.0, 75.0, -4.5)],
                    [4.4, 2.8, 0.55], None, mat_id=M_BONE, part_id=116 if sx < 0 else 117, relief=sc.RELIEF_BONE_VEIN, n_rings=9, n_sides=8,
                )
                buf.add_spline_tube(
                    [tp(sx * 46.0, 40.0, 2.0), tp(sx * 60.0, 49.0, 1.0), tp(sx * 68.0, 57.0, -2.5)],
                    [3.4, 2.1, 0.45], None, mat_id=M_GOLD, part_id=126 if sx < 0 else 127, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=8,
                )
                buf.sculpt_ellipsoid(tp(sx * 38.0, 40.0, 11.2), (3.8, 4.8, 2.4), M_EMI_CRIMSON if (is_p23 or is_p4) else M_GOLD, 118)
                # Flared Cathedral High-Collar Buttress Spires framing Head Socket
                buf.add_spline_tube(
                    [tp(sx * 13.5, 41.0, -5.0), tp(sx * 20.5, 56.0, -7.5), tp(sx * 13.5, 72.0, -5.5)],
                    [4.2, 3.0, 0.65], None, mat_id=M_BONE if not is_stag else M_OBSIDIAN, part_id=120 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=8,
                )
            buf.sculpt_ellipsoid(tp(0.0, 48.0, -4.0), (10.5, 7.6, 7.2), M_OBSIDIAN, 122, local_rot=R_t, relief=sc.RELIEF_FLUTED_ARMOR)

            swaps = {sc.RELIEF_VORONOI_BASALT: M_EMI_CRIMSON} if (is_p23 or is_p4) else None
            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, pattern_swaps=swaps,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "boss_x0_nihilus_abyssal_apocalypse", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 2. NODE 1 — HEAD CROWN EYE (8x4 of 192x192 = 1536x768)
# ==============================================================================
def _bake_head_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 192
    alb_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 4), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))

    for row in range(4):
        for col in range(8):
            yaw_deg = YAW_SWEEP_8[col]
            ph = (col / 8.0) * math.tau
            breath = math.sin(ph)
            pitch_mod = 8.5 + breath * 2.2 + (-13.0 if row == 2 else (6.0 if row == 3 else 0.0))

            buf = sc.SculptBuffer(fw, fh, pitch_deg=pitch_mod, foot_row_from_bottom=95.5)
            buf.set_camera_yaw(yaw_deg)

            is_beam = row == 1
            is_roar = row == 2
            is_severed = row == 3

            if is_severed:
                # Row 3: Cracked obsidian crown fragments hovering around an enormous bleeding violet dimensional tear!
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (24.0 + breath * 2.0, 28.0 + breath * 2.0, 16.0), M_EMI_VIOLET, 10)
                buf.sculpt_ellipsoid((0.0, 0.0, 9.5), (12.0, 19.5, 8.5), M_EMI_CRIMSON, 11)
                buf.sculpt_ellipsoid((0.0, 0.0, 15.0), (5.2, 14.5, 6.0), M_EMI_WHITEHOT, 12)
                shards = [
                    ((-38.0, 18.0 + breath * 3.0, 10.0), (14.5, 25.0, 8.5), M_BONE, rot_z(24.0) @ rot_y(-18.0)),
                    ((38.0, -12.0 - breath * 3.0, 9.0), (14.5, 23.0, 8.5), M_OBSIDIAN, rot_z(-22.0) @ rot_y(18.0)),
                    ((-24.0, -44.0, 7.0), (13.0, 16.0, 8.0), M_OBSIDIAN, rot_z(15.0)),
                    ((28.0, 44.0, 4.0), (12.0, 16.0, 7.5), M_GOLD, rot_z(-30.0)),
                    ((-56.0, -18.0, -2.0), (11.5, 18.5, 7.0), M_GOLD, rot_z(38.0)),
                    ((56.0, 18.0, -2.0), (11.5, 18.5, 7.0), M_BONE, rot_z(-38.0)),
                ]
                for idx_s, (sc_p, sc_r, smat, srot) in enumerate(shards):
                    buf.sculpt_ellipsoid(sc_p, sc_r, smat, 20 + idx_s, local_rot=srot, relief=sc.RELIEF_BONE_VEIN)
                for sx in (-1.0, 1.0):
                    buf.add_spline_tube(
                        [(sx * 28.0, 44.0, -3.0), (sx * 52.0, 66.0 + breath * 3.0, -7.0), (sx * 64.0, 80.0, -9.0)],
                        [5.6, 3.8, 0.85], None, mat_id=M_GOLD if sx > 0 else M_BONE, part_id=30 + int(sx > 0), relief=sc.RELIEF_BONE_VEIN, n_rings=9, n_sides=8,
                    )

                def _sev_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 10.0), (214, 66, 255), (255, 224, 255), rays=10, radius_px=54, phase=_ph, thickness=2)

                post_fn: Callable | None = _sev_post
            else:
                # Rows 0..2: Monumental Horned Porcelain-Obsidian Faceplates, Wider Temple Crests & Blazing Eclipse Eye!
                eye_open = 9.5 if row == 0 else (24.5 + 2.2 * abs(breath) if is_beam else 17.0)
                plate_gap = 4.6 if row == 0 else (19.5 if is_beam else 12.5)

                # Inner dark eclipse cranium & grand gothic halo rings behind skull
                _add_ring_tube(buf, (0.0, 8.0, -19.0), 52.0, 3.8, 2.6, M_OBSIDIAN, 10, segs=28)
                _add_ring_tube(buf, (0.0, 8.0, -18.0), 44.5, 2.4, 1.8, M_EMI_CRIMSON if is_beam else M_GOLD, 11, segs=26)
                buf.sculpt_ellipsoid((0.0, 2.0, -7.0), (32.0, 38.0, 25.0), M_OBSIDIAN, 12, relief=sc.RELIEF_FLUTED_ARMOR)

                # Enormous Blazing Solar-Eclipse Singularity Eye inside recessed skull socket:
                eye_r = 20.5 + (5.8 if is_beam else (2.8 if is_roar else 0.0))
                buf.sculpt_ellipsoid((0.0, 1.5, 11.5), (eye_r + 5.0, eye_open + 6.8, 11.0), M_EMI_CRIMSON, 15)
                buf.sculpt_ellipsoid((0.0, 1.5, 18.5), (eye_r * 0.62, max(8.8, eye_open * 0.72), 8.8), M_OBSIDIAN, 16)
                buf.sculpt_ellipsoid((0.0, 1.5, 23.5), (2.6 if is_beam else 1.8, max(7.5, eye_open * 0.65), 5.2), M_EMI_WHITEHOT, 17)

                # Left & Right Massive Horned Porcelain-Obsidian Mask Plates + Wide Armored Temple Crests!
                for sx in (-1.0, 1.0):
                    g_x = sx * plate_gap
                    g_y = plate_gap * 0.34
                    p_bridge = (g_x + sx * 5.0, 32.0 + g_y, 22.0)
                    p_temple = (g_x + sx * 28.0, 35.0 + g_y, 14.0)
                    p_cheek = (g_x + sx * 24.5, 3.0 + g_y, 16.5)
                    p_fang = (g_x + sx * 10.5, -25.0 + g_y * 0.35, 21.0)
                    buf.add_ornate_blade(
                        p_bridge, p_fang, 10.8, 4.6, M_BONE, M_GOLD, M_OBSIDIAN,
                        20 if sx < 0 else 21, side_hint=(0.0, 0.0, 1.0), guard_span=0.0, curve_bow=sx * 7.5,
                    )
                    buf.add_ornate_blade(
                        p_temple, p_cheek, 9.2, 4.0, M_BONE, M_OBSIDIAN, M_GOLD,
                        22 if sx < 0 else 23, side_hint=(0.0, 0.0, 1.0), guard_span=0.0, curve_bow=-sx * 4.0,
                    )
                    # Wide Armored Gothic Temple Wing-Crests flaring dramatically outward (~84% cell width!)
                    buf.sculpt_ellipsoid((g_x + sx * 35.0, 24.0 + g_y * 0.5, 3.0), (17.5, 13.5, 9.5), M_OBSIDIAN, 40 if sx < 0 else 41, local_rot=rot_z(sx * 24.0), relief=sc.RELIEF_FLUTED_ARMOR)
                    buf.add_spline_tube(
                        [(g_x + sx * 28.0, 26.0 + g_y * 0.5, 6.0),
                         (g_x + sx * 52.0, 36.0 + g_y * 0.5, 2.0),
                         (g_x + sx * 68.0, 48.0 + g_y * 0.5, -3.5)],
                        [5.6, 3.8, 0.75], None, mat_id=M_GOLD, part_id=42 if sx < 0 else 43, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=8,
                    )
                    buf.add_spline_tube(
                        [(g_x + sx * 30.0, 15.0 + g_y * 0.4, 5.0),
                         (g_x + sx * 54.0, 12.0 + g_y * 0.4, 1.0),
                         (g_x + sx * 70.0, 2.0 + g_y * 0.4, -3.0)],
                        [4.8, 3.0, 0.65], None, mat_id=M_BONE, part_id=44 if sx < 0 else 45, relief=sc.RELIEF_BONE_VEIN, n_rings=8, n_sides=8,
                    )
                    buf.add_spline_tube(
                        [(g_x + sx * 3.6, 33.0 + g_y, 24.0),
                         (g_x + sx * 23.0, 41.0 + g_y, 18.5),
                         (g_x + sx * 36.5, 26.0 + g_y, 8.0)],
                        [3.8, 4.2, 1.5], None, mat_id=M_GOLD, part_id=24 if sx < 0 else 25, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=8,
                    )
                    jaw_drop = 2.0 if row == 0 else (11.0 if is_beam else 15.0)
                    buf.add_ornate_blade(
                        (g_x + sx * 22.0, -8.0 - jaw_drop * 0.3, 14.5),
                        (g_x + sx * 7.0, -47.0 - jaw_drop * 0.6, 18.5),
                        8.2, 3.8, M_OBSIDIAN, M_GOLD, M_BONE,
                        26 if sx < 0 else 27, side_hint=(0.0, 0.0, 1.0), guard_span=0.0,
                    )
                    # Massive sweeping curved gothic obsidian-gold horns
                    buf.add_spline_tube(
                        [(sx * 24.0, 33.0, -2.0), (sx * 50.0, 56.0, -7.5), (sx * 48.0, 81.0, -4.0)],
                        [6.8, 4.4, 0.78], None, mat_id=M_OBSIDIAN, part_id=28 if sx < 0 else 29, relief=sc.RELIEF_BONE_VEIN, n_rings=10, n_sides=8,
                    )
                    buf.sculpt_ellipsoid((sx * 28.0, 40.0, -3.5), (8.2, 5.6, 7.2), M_GOLD, 30)

                # Towering 7-Spired Tarnished Eclipse-Gold Diadem Crown hovering above brow
                crown_y = 48.0 + (4.0 if is_beam else 0.0) + breath * 1.8
                for ci in range(-3, 4):
                    cx_d = ci * 9.4
                    h_sp = 34.0 - abs(ci) * 5.4
                    buf.add_spline_tube(
                        [(cx_d, crown_y - 4.0, 8.0 - abs(ci) * 1.8), (cx_d * 1.15, crown_y + h_sp * 0.58, 6.5 - abs(ci) * 1.8), (cx_d * 1.24, crown_y + h_sp, 4.8 - abs(ci) * 1.8)],
                        [3.8, 2.5, 0.50], None, mat_id=M_GOLD if ci % 2 == 0 else M_BONE, part_id=32 + ci, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=8,
                    )
                buf.sculpt_ellipsoid((0.0, crown_y + 4.0, 11.5), (5.0, 6.6, 3.2), M_EMI_CRIMSON, 39)

                # Jaw central chin fang & collar gorget
                buf.add_spline_tube([(0.0, -35.0 - (6.0 if is_roar else 0.0), 18.5), (0.0, -60.0 - (6.0 if is_roar else 0.0), 14.5)], [6.4, 1.1], None, mat_id=M_BONE, part_id=38, n_rings=7, n_sides=8)

                def _head_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _beam=is_beam, _ph=ph) -> None:
                    cx, cy, _ = sc.project_to_px(rb, (0.0, 1.5, 22.0))
                    h_i, w_i = rb.h, rb.w
                    slit_h = 16 if _beam else 10
                    slit_w = 3 if _beam else 2
                    for dy in range(-slit_h - 3, slit_h + 4):
                        for dx in range(-slit_w - 3, slit_w + 4):
                            xx, yy = cx + dx, cy + dy
                            if 5 <= xx < w_i - 5 and 5 <= yy < h_i - 5 and rb.part[yy, xx] in (15, 16, 17):
                                if abs(dx) <= slit_w - 1 and abs(dy) <= slit_h:
                                    albedo[yy, xx] = (255, 252, 242, 255)
                                    emissive[yy, xx] = (255, 252, 242, 255)
                                elif abs(dx) <= slit_w and abs(dy) <= slit_h + 2:
                                    albedo[yy, xx] = (255, 58, 124, 255)
                                    emissive[yy, xx] = (255, 58, 124, 255)
                    if _beam:
                        _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 1.5, 22.0), (255, 42, 118), (255, 242, 248), rays=8, radius_px=30, phase=_ph, thickness=2)

                post_fn = _head_post

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "boss_x0_nihilus_head", alb_s, nrm_s, emi_s, fw, fh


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
# 6. NODE 6 — SINGULARITY HEART CORE (8x4 of 176x176 = 1408x704)
# ==============================================================================
def _bake_core_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 176
    alb_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 4), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))

    for row in range(4):
        for col in range(8):
            yaw_deg = YAW_SWEEP_8[col]
            ph = (col / 8.0) * math.tau
            pulse = math.sin(ph)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=8.5, foot_row_from_bottom=87.5)
            buf.set_camera_yaw(yaw_deg)

            post_fn: Callable | None = None

            if row == 0:
                # Row 0: Colossal Armored Sealed Obsidian Aegis Vault (reaching r~76 -> ~85% cell fill!)
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (41.0, 47.0, 32.0), M_OBSIDIAN, 10, relief=sc.RELIEF_FLUTED_ARMOR)
                _add_ring_tube(buf, (0.0, 0.0, -2.0), 56.0, 5.6, 4.2, M_OBSIDIAN, 11, segs=24)
                for pi in range(8):
                    pa = pi * math.tau / 8.0
                    R_p = rot_z(math.degrees(pa)) @ rot_y(18.0)
                    buf.sculpt_ellipsoid(
                        (math.cos(pa) * 23.0, math.sin(pa) * 26.5, 19.5),
                        (21.5, 24.5, 11.5), M_OBSIDIAN if pi % 2 == 0 else M_VESTMENT, 12 + pi,
                        local_rot=R_p, relief=sc.RELIEF_FLUTED_ARMOR,
                    )
                    buf.add_spline_tube(
                        [(math.cos(pa) * 51.0, math.sin(pa) * 53.0, 2.0), (math.cos(pa) * 75.5, math.sin(pa) * 76.5, -3.0)],
                        [5.4, 0.75], None, mat_id=M_GOLD if pi % 2 == 0 else M_BONE, part_id=30 + pi, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=6, n_sides=8,
                    )
                for sign in (-1.0, 1.0):
                    buf.add_spline_tube(
                        [(-49.0, sign * 41.0, 15.0), (0.0, 0.0, 38.0), (49.0, -sign * 41.0, 15.0)],
                        [5.0, 6.0, 5.0], None, mat_id=M_GOLD, part_id=20 + int(sign > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=10,
                    )
                _add_ring_tube(buf, (0.0, 0.0, 27.0), 25.5, 4.4, 3.2, M_GOLD, 22, segs=20)
                buf.sculpt_ellipsoid((0.0, 0.0, 33.5), (12.0, 15.5, 7.6), M_OBSIDIAN, 23, relief=sc.RELIEF_FLUTED_ARMOR)
                buf.sculpt_ellipsoid((0.0, 0.0, 39.5), (4.5, 7.2, 2.8), M_EMI_VIOLET, 24)

            elif row == 1:
                # Row 1: Cracked / Overheated Aegis (plates splitting wide apart, roaring crimson-gold magma!)
                split = 9.0 + 2.4 * abs(pulse)
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (27.5 + pulse * 2.0, 31.5 + pulse * 2.0, 24.5), M_EMI_CRIMSON, 10)
                buf.sculpt_ellipsoid((0.0, 0.0, 14.5), (14.0, 17.5, 11.5), M_EMI_WHITEHOT, 11)
                for pi in range(8):
                    pa = pi * math.tau / 8.0 + 0.14
                    R_p = rot_z(math.degrees(pa)) @ rot_y(36.0)
                    buf.sculpt_ellipsoid(
                        (math.cos(pa) * (28.0 + split), math.sin(pa) * (30.0 + split), 15.0),
                        (18.5, 20.5, 10.0), M_OBSIDIAN, 12 + pi, local_rot=R_p, relief=sc.RELIEF_VORONOI_BASALT,
                    )
                    buf.sculpt_ellipsoid((math.cos(pa) * (41.0 + split), math.sin(pa) * (42.5 + split), 10.0), (7.5, 7.5, 6.2), M_GOLD, 22 + pi)
                    buf.add_spline_tube(
                        [(math.cos(pa) * (49.0 + split), math.sin(pa) * (50.0 + split), 6.0), (math.cos(pa) * (63.5 + split), math.sin(pa) * (64.5 + split), 2.0)],
                        [4.2, 0.6], None, mat_id=M_BONE, part_id=32 + pi, n_rings=6, n_sides=8,
                    )

                def _crk_core_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 18.0), (255, 42, 108), (255, 246, 210), rays=10, radius_px=52, phase=_ph, thickness=2)

                post_fn = _crk_core_post

            elif row == 2:
                # Row 2: Unsealed Beating Accretion Singularity Heart!
                hb = 1.0 + 0.11 * math.sin(ph * 2.0)
                for pi in range(4):
                    pa = pi * math.pi * 0.5 + 0.78
                    buf.add_spline_tube(
                        [(math.cos(pa) * 30.0, math.sin(pa) * 34.0, -8.0),
                         (math.cos(pa) * 56.0, math.sin(pa) * 59.0, -2.0),
                         (math.cos(pa) * 74.0, math.sin(pa) * 76.0, 7.0)],
                        [6.8, 4.6, 0.95], None, mat_id=M_OBSIDIAN if pi % 2 == 0 else M_GOLD, part_id=10 + pi, relief=sc.RELIEF_BONE_VEIN, n_rings=9, n_sides=8,
                    )
                R_acc = rot_x(58.0) @ rot_y(16.0) @ rot_z(math.degrees(ph))
                _add_ring_tube(buf, (0.0, 0.0, 0.0), 62.0, 4.2, 2.7, M_GOLD, 16, rot_mat=R_acc, segs=30)
                _add_ring_tube(buf, (0.0, 0.0, 0.0), 50.0, 2.9, 2.2, M_EMI_CRIMSON, 17, rot_mat=R_acc, segs=28)
                _add_ring_tube(buf, (0.0, 0.0, -7.0), 53.0, 2.4, 1.9, M_EMI_VIOLET, 18, rot_mat=rot_x(-42.0) @ rot_z(math.degrees(-ph)), segs=22, arc_start=ph, arc_span=4.3)
                # Beating Singularity Heart Chambers
                buf.sculpt_ellipsoid((0.0, 3.0, 0.0), (28.5 * hb, 35.5 * hb, 26.5 * hb), M_CRIMSON, 20, relief=sc.RELIEF_BONE_VEIN)
                buf.sculpt_ellipsoid((-9.5, 11.0, 8.5), (16.5 * hb, 19.5 * hb, 16.0), M_OBSIDIAN, 21, relief=sc.RELIEF_BONE_VEIN)
                buf.sculpt_ellipsoid((9.5, 8.5, 9.5), (15.2 * hb, 18.2 * hb, 15.5), M_CRIMSON, 22, relief=sc.RELIEF_BONE_VEIN)
                for sx in (-1.0, 1.0):
                    buf.add_spline_tube([(sx * 4.0, 26.5, 16.0), (sx * 17.5, 8.0, 21.5), (sx * 8.0, -22.0, 18.5)], [2.7, 2.1, 0.85], None, mat_id=M_EMI_CRIMSON, part_id=23, n_rings=8, n_sides=8)
                buf.sculpt_ellipsoid((0.0, -2.5, 17.5), (16.0 * hb, 19.5 * hb, 11.5), M_EMI_CRIMSON, 24)
                buf.sculpt_ellipsoid((0.0, -2.5, 24.5), (11.0 * hb, 14.0 * hb, 7.8), M_OBSIDIAN, 25)
                buf.sculpt_ellipsoid((0.0, -2.5, 29.5), (3.2 * hb, 8.5 * hb, 4.2), M_EMI_WHITEHOT, 26)

            else:
                # Row 3: Phase-4 Hypernova Apocalypse Core!
                hb = 1.0 + 0.13 * math.sin(ph * 2.0)
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (29.5 * hb, 29.5 * hb, 28.5 * hb), M_EMI_WHITEHOT, 10)
                buf.sculpt_ellipsoid((0.0, 0.0, 22.0), (16.5, 16.5, 9.5), M_OBSIDIAN, 11)
                buf.sculpt_ellipsoid((0.0, 0.0, 29.0), (3.6, 10.5, 4.8), M_EMI_WHITEHOT, 12)
                for ri in range(12):
                    ra = ri * math.tau / 12.0 + ph * 0.5
                    r_tip = (75.5 if ri % 2 == 0 else 56.0) * (0.94 + 0.06 * pulse)
                    p0 = (math.cos(ra) * 26.5, math.sin(ra) * 26.5, 0.0)
                    p1 = (math.cos(ra) * r_tip, math.sin(ra) * r_tip, -2.5)
                    buf.add_ornate_blade(
                        p0, p1, 6.0 if ri % 2 == 0 else 4.2, 2.5,
                        M_EMI_CRIMSON if ri % 2 == 0 else M_GOLD,
                        M_EMI_WHITEHOT, M_GOLD, 13 + ri, side_hint=(0.0, 0.0, 1.0), guard_span=0.0,
                    )
                _add_ring_tube(buf, (0.0, 0.0, 4.0), 54.0, 3.0, 2.2, M_EMI_VIOLET, 26, rot_mat=rot_x(42.0) @ rot_z(math.degrees(ph)), segs=22, arc_start=ph, arc_span=4.3)
                _add_ring_tube(buf, (0.0, 0.0, -4.0), 54.0, 2.8, 2.2, M_EMI_CYAN, 27, rot_mat=rot_x(-44.0) @ rot_z(math.degrees(-ph)), segs=22, arc_start=-ph, arc_span=4.3)

                def _hyp_core_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 22.0), (255, 92, 168), (255, 252, 244), rays=12, radius_px=56, phase=_ph, thickness=2)

                post_fn = _hyp_core_post

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return "boss_x0_nihilus_core", alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# 7. SPINE-VERTEBRAE & TENDRIL CONNECTOR (4x2 of 64x64 = 256x128)
# ==============================================================================
def _bake_vertebra_sheet(ramps: dict, emi_mats: dict, spec_mats: set[int]) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    fw = fh = 64
    alb_s = Image.new("RGBA", (fw * 4, fh * 2), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 4, fh * 2), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 4, fh * 2), (0, 0, 0, 0))

    for row in range(2):
        for col in range(4):
            ph = (col / 4.0) * math.tau
            pulse = math.sin(ph)
            yaw_deg = -14.0 + col * 9.3
            buf = sc.SculptBuffer(fw, fh, pitch_deg=14.0, foot_row_from_bottom=31.5)
            buf.set_camera_yaw(yaw_deg)

            post_fn: Callable | None = None
            if row == 0:
                # Row 0: Intact Armored Obsidian-Gold Dragon-Spine Vertebra Segment + Pulsing Crimson-Violet Marrow Core!
                R_v = rot_z(pulse * 4.0)
                # Central gothic bone-obsidian vertebral centrum drum
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (11.5, 13.0, 10.5), M_OBSIDIAN, 10, local_rot=R_v, relief=sc.RELIEF_FLUTED_ARMOR)
                # Gilded top & bottom articulating collar rings
                _add_ring_tube(buf, (0.0, 9.5, 0.0), 10.5, 2.2, 1.8, M_GOLD, 11, rot_mat=R_v @ rot_x(90.0), segs=18)
                _add_ring_tube(buf, (0.0, -9.5, 0.0), 10.5, 2.2, 1.8, M_GOLD, 12, rot_mat=R_v @ rot_x(90.0), segs=18)
                # Spiked dorsal fin rising above & lateral armored rib-wing fins fanning wide (x ~ +-25!)
                buf.add_spline_tube([(0.0, 6.0, -4.0), (0.0, 17.0, -6.0), (0.0, 25.0, -3.5)], [4.2, 2.8, 0.5], None, mat_id=M_BONE, part_id=13, relief=sc.RELIEF_BONE_VEIN, n_rings=7, n_sides=8)
                buf.add_spline_tube([(0.0, -6.0, -4.0), (0.0, -18.0, -5.0), (0.0, -24.5, -2.5)], [3.6, 2.2, 0.45], None, mat_id=M_OBSIDIAN, part_id=14, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=7, n_sides=8)
                for sx in (-1.0, 1.0):
                    # Upper swept dragon-vertebra transverse wing spurs
                    buf.add_spline_tube(
                        [(sx * 8.5, 3.0, 0.0), (sx * 19.0, 9.5 + pulse * 1.0, -2.0), (sx * 24.5, 16.0, -4.0)],
                        [4.0, 2.6, 0.50], None, mat_id=M_OBSIDIAN, part_id=15 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=8,
                    )
                    # Lower gilded claw-rib bracket
                    buf.add_spline_tube(
                        [(sx * 8.5, -3.5, 1.0), (sx * 17.5, -9.5, -1.0), (sx * 22.0, -15.5, -3.0)],
                        [3.4, 2.1, 0.45], None, mat_id=M_GOLD, part_id=17 + int(sx > 0), relief=sc.RELIEF_FLUTED_ARMOR, n_rings=7, n_sides=8,
                    )
                # Pulsing crimson-violet energy marrow core in center socket
                m_r = 5.4 + 0.9 * abs(pulse)
                buf.sculpt_ellipsoid((0.0, 0.0, 8.8), (m_r + 1.4, m_r * 1.2 + 1.2, 4.2), M_EMI_VIOLET if col % 2 == 1 else M_EMI_CRIMSON, 20)
                buf.sculpt_ellipsoid((0.0, 0.0, 11.4), (m_r * 0.58, m_r * 0.72, 2.8), M_EMI_CRIMSON if col % 2 == 1 else M_EMI_WHITEHOT, 21)
            else:
                # Row 1: Shattered Cracked Dark-Violet Vertebra Segment leaking void sparks!
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (7.5 + pulse * 0.8, 8.5 + pulse * 0.8, 6.0), M_EMI_VIOLET, 10)
                buf.sculpt_ellipsoid((0.0, 0.0, 4.5), (4.0, 5.2, 3.5), M_EMI_CRIMSON, 11)
                for sx in (-1.0, 1.0):
                    buf.sculpt_ellipsoid((sx * 12.5, 5.5 + sx * pulse * 1.5, 3.0), (7.5, 9.0, 5.5), M_OBSIDIAN, 12 + int(sx > 0), local_rot=rot_z(sx * 24.0), relief=sc.RELIEF_VORONOI_BASALT)
                    buf.add_spline_tube([(sx * 14.0, -4.0, 1.0), (sx * 22.0, -12.0, -1.5)], [2.8, 0.45], None, mat_id=M_GOLD if sx > 0 else M_BONE, part_id=15 + int(sx > 0), n_rings=6, n_sides=8)
                buf.sculpt_ellipsoid((0.0, 17.5, -2.0), (4.8, 6.2, 4.0), M_OBSIDIAN, 18, local_rot=rot_z(15.0))

                def _sev_vert(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    _paint_pixel_crack_sparks(albedo, emissive, rb, (0.0, 0.0, 5.0), (214, 66, 255), (255, 92, 168), rays=7, radius_px=20, phase=_ph)

                post_fn = _sev_vert

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats,
                outline_ink=OUTLINE_INK, post_paint_fn=post_fn,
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
    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
    bw, bh = 2520, 1260
    board = Image.new("RGBA", (bw, bh), (24, 24, 38, 255))
    dr = ImageDraw.Draw(board)
    f_hdr = _load_ui_font(18)
    f_sub = _load_ui_font(14)
    f_sm = _load_ui_font(11)

    dr.rectangle((0, 0, bw, 46), fill=(16, 15, 28, 255))
    dr.text(
        (24, 12),
        "AETHERFALL 3D2D — ĐẤNG HƯ VÔ NIHILUS (boss_x0_nihilus_abyssal_apocalypse) · COLOSSAL ANATOMY & 100% PIXEL 2D3D VFX BOARD",
        fill=(255, 224, 138, 255), font=f_hdr,
    )

    # --- LEFT PANEL: Monumental ~13x Scale Assembled Colossus vs 64x64 Hero Vanguard ---
    dr.rectangle((18, 56, 1260, 1242), fill=(32, 31, 48, 255), outline=(88, 72, 128, 255))
    dr.text((32, 66), "1) MONUMENTAL 6-PART ASSEMBLED NIHILUS + SPINE VERTEBRAE (TRUE 2x PIXEL SCALE vs HERO_VANGUARD 64x64 · ~13x SCALE)", fill=(255, 194, 214, 255), font=f_sub)

    def _cell(key: str, col: int, row: int) -> tuple[Image.Image, Image.Image, Image.Image]:
        alb, nrm, emi, fw, fh = sheets[key]
        box = (col * fw, row * fh, (col + 1) * fw, (row + 1) * fh)
        return alb.crop(box), nrm.crop(box), emi.crop(box)

    sc_f = 2
    cx_boss, cy_boss = 665, 595

    dr.line((36, 1080, 1240, 1080), fill=(94, 86, 132, 255), width=2)
    dr.text((36, 1090), "ARENA FLOOR HORIZON · TRUE 1:1 TEXEL PARITY (32 TEXELS / METER)", fill=(162, 170, 206, 255), font=f_sm)

    sig_up = sigil_img.resize((sigil_img.width * sc_f, sigil_img.height * sc_f), Image.Resampling.NEAREST)
    sig_ground = sig_up.resize((int(sig_up.width * 2.1), int(sig_up.height * 0.56)), Image.Resampling.NEAREST)
    board.alpha_composite(sig_ground, (cx_boss - sig_ground.width // 2, 1080 - sig_ground.height // 2))

    # Draw Spine-Vertebrae Tendril Connectors linking torso to all 5 outer organs!
    vert_a, _, vert_e = _cell("boss_x0_nihilus_vertebra", 1, 0)
    limb_anchors = [
        ((0, -68), (0, -148), 5),
        ((-42, -52), (-186, -104), 5),
        ((42, -52), (186, -104), 5),
        ((-50, -14), (-196, 48), 6),
        ((50, -14), (196, 48), 6),
    ]
    for (ax0, ay0), (ax1, ay1), n_seg in limb_anchors:
        for si in range(1, n_seg):
            u = si / float(n_seg)
            sag_y = math.sin(u * math.pi) * 18.0
            vx = cx_boss + int(round((ax0 + (ax1 - ax0) * u) * sc_f))
            vy = cy_boss + int(round((ay0 + (ay1 - ay0) * u + sag_y) * sc_f))
            _paste_with_bloom(board, vert_a, vert_e, vx - 32 * sc_f, vy - 32 * sc_f, sc_f)

    # Torso Cathedral (320x256)
    torso_a, _, torso_e = _cell("boss_x0_nihilus_abyssal_apocalypse", 0, 1)
    _paste_with_bloom(board, torso_a, torso_e, cx_boss - 160 * sc_f, cy_boss - 128 * sc_f, sc_f)

    # Wing Organs (160x160)
    wo_l_a, _, wo_l_e = _cell("boss_x0_nihilus_wing_organ", 2, 0)
    _paste_with_bloom(board, wo_l_a, wo_l_e, cx_boss - (186 + 80) * sc_f, cy_boss - (104 + 80) * sc_f, sc_f)
    wo_r_a, _, wo_r_e = _cell("boss_x0_nihilus_wing_organ", 5, 2)
    _paste_with_bloom(board, wo_r_a, wo_r_e, cx_boss + (186 - 80) * sc_f, cy_boss - (104 + 80) * sc_f, sc_f)

    # Singularity Heart Core (176x176) nestled inside gaping ribcage cavity
    core_a, _, core_e = _cell("boss_x0_nihilus_core", 3, 2)
    _paste_with_bloom(board, core_a, core_e, cx_boss - 88 * sc_f, cy_boss - (14 + 88) * sc_f, sc_f)

    # Head Crown Eye (192x192)
    head_a, _, head_e = _cell("boss_x0_nihilus_head", 3, 1)
    _paste_with_bloom(board, head_a, head_e, cx_boss - 96 * sc_f, cy_boss - (148 + 96) * sc_f, sc_f)

    # Left & Right Claws (192x192)
    cl_a, _, cl_e = _cell("boss_x0_nihilus_claw_l", 2, 1)
    _paste_with_bloom(board, cl_a, cl_e, cx_boss - (196 + 96) * sc_f, cy_boss + (48 - 96) * sc_f, sc_f)
    cr_a, _, cr_e = _cell("boss_x0_nihilus_claw_r", 5, 2)
    _paste_with_bloom(board, cr_a, cr_e, cx_boss + (196 - 96) * sc_f, cy_boss + (48 - 96) * sc_f, sc_f)

    # Hero Vanguard (64x64) at EXACT same 2x scale standing on the ground line!
    hv_path = ROOT / "assets" / "characters" / "hero_vanguard_albedo.png"
    hv_emi_path = ROOT / "assets" / "characters" / "hero_vanguard_emissive.png"
    if hv_path.exists():
        hv_a = Image.open(hv_path).convert("RGBA").crop((0, 0, 64, 64))
        hv_e = Image.open(hv_emi_path).convert("RGBA").crop((0, 0, 64, 64)) if hv_emi_path.exists() else None
        _paste_with_bloom(board, hv_a, hv_e, 64, 1080 - 64 * sc_f + 16, sc_f)
        dr.text((54, 1168), "HERO_VANGUARD (64x64)", fill=(154, 240, 255, 255), font=f_sm)
        dr.text((510, 1168), "ĐẤNG HƯ VÔ NIHILUS (~580x440px MULTI-PART COLOSSUS · ~13x SCALE)", fill=(255, 212, 130, 255), font=f_sm)

    # --- RIGHT PANEL: All Body Sheets + Normals + All 5 New Pixel 2D3D VFX Sheets ---
    dr.rectangle((1274, 56, 2502, 1242), fill=(32, 31, 48, 255), outline=(88, 72, 128, 255))
    dr.text((1290, 66), "2) ANATOMY SHEETS · 3D NORMALS · VERTEBRA · SEAMLESS DEATHRAY & CAPS · 6-ROW CC · DOOM SPHERE", fill=(148, 238, 224, 255), font=f_sub)

    _, head_nrm, _ = _cell("boss_x0_nihilus_head", 3, 1)
    _, core_nrm, _ = _cell("boss_x0_nihilus_core", 3, 2)
    head_idle_a, _, head_idle_e = _cell("boss_x0_nihilus_head", 3, 0)
    core_seal_a, _, core_seal_e = _cell("boss_x0_nihilus_core", 3, 0)
    core_hyp_a, _, core_hyp_e = _cell("boss_x0_nihilus_core", 4, 3)
    proj_a, _, proj_e = _cell("vfx_boss_x0_nihilus_singularity_eye", 0, 1)

    vert_brk_a, _, vert_brk_e = _cell("boss_x0_nihilus_vertebra", 1, 1)
    dr_alb, dr_nrm, dr_emi, _, _ = sheets["vfx_boss_x0_nihilus_deathray"]
    cap0_a, _, cap0_e = _cell("vfx_boss_x0_nihilus_deathray_cap", 1, 0)
    cap1_a, _, cap1_e = _cell("vfx_boss_x0_nihilus_deathray_cap", 2, 1)

    cc0_a, _, cc0_e = _cell("vfx_boss_x0_nihilus_cc", 1, 0)
    cc1_a, _, cc1_e = _cell("vfx_boss_x0_nihilus_cc", 1, 1)
    cc2_a, _, cc2_e = _cell("vfx_boss_x0_nihilus_cc", 1, 2)
    cc3_a, _, cc3_e = _cell("vfx_boss_x0_nihilus_cc", 1, 3)
    cc4_a, _, cc4_e = _cell("vfx_boss_x0_nihilus_cc", 1, 4)
    cc5_a, _, cc5_e = _cell("vfx_boss_x0_nihilus_cc", 1, 5)

    ds0_a, _, ds0_e = _cell("vfx_boss_x0_nihilus_doom_sphere", 2, 0)
    ds1_a, _, ds1_e = _cell("vfx_boss_x0_nihilus_doom_sphere", 3, 1)

    cards = [
        ("TORSO (320x256)", torso_a, torso_e),
        ("HEAD IDLE (192x192)", head_idle_a, head_idle_e),
        ("HEAD BEAM (192x192)", head_a, head_e),
        ("HEAD 3D NORMAL", head_nrm, None),
        ("CLAW L SHACKLE (192)", cl_a, cl_e),
        ("CLAW R REAPER (192)", cr_a, cr_e),

        ("WING L THURIBLE (160)", wo_l_a, wo_l_e),
        ("WING R ASTROLABE (160)", wo_r_a, wo_r_e),
        ("CORE SEALED (176)", core_seal_a, core_seal_e),
        ("CORE HEART (176)", core_a, core_e),
        ("CORE HYPERNOVA (176)", core_hyp_a, core_hyp_e),
        ("CORE 3D NORMAL", core_nrm, None),

        ("VERTEBRA R0 (64x64)", vert_a, vert_e),
        ("VERTEBRA R1 (64x64)", vert_brk_a, vert_brk_e),
        ("DEATHRAY ALB (128x256)", dr_alb, dr_emi),
        ("DEATHRAY NRM (128x256)", dr_nrm, None),
        ("DEATHRAY EMI (128x256)", dr_emi, None),
        ("SIGIL_X0 (96x96)", sigil_img, None),

        ("CAP R0 MUZZLE (96x96)", cap0_a, cap0_e),
        ("CAP R1 IMPACT (96x96)", cap1_a, cap1_e),
        ("DOOM R0 VORTEX (96)", ds0_a, ds0_e),
        ("DOOM R1 DETONATE (96)", ds1_a, ds1_e),
        ("PROJECTILE ALB (48)", proj_a, proj_e),
        ("PROJECTILE EMI (48)", proj_e, None),

        ("CC R0 STAKE (64x64)", cc0_a, cc0_e),
        ("CC R1 CHAIN LINK (64)", cc1_a, cc1_e),
        ("CC R2 SHACKLE (64)", cc2_a, cc2_e),
        ("CC R3 CHRONO (64)", cc3_a, cc3_e),
        ("CC R4 FEAR EYE (64)", cc4_a, cc4_e),
        ("CC R5 GRAVITY (64)", cc5_a, cc5_e),
    ]

    cols_r = 6
    disp = 138
    cw, ch = 198, 190
    for idx, (lbl, im_a, im_e) in enumerate(cards):
        rr, cc = divmod(idx, cols_r)
        px = 1292 + cc * cw
        py = 96 + rr * ch
        dr.rectangle((px, py, px + disp + 6, py + disp + 6), fill=(22, 22, 34, 255), outline=(74, 78, 114, 255))
        if im_a.width <= disp and im_a.height <= disp:
            scale_int = max(1, min(disp // max(1, im_a.width), disp // max(1, im_a.height)))
            rw, rh = im_a.width * scale_int, im_a.height * scale_int
            ox = px + 3 + (disp - rw) // 2
            oy = py + 3 + (disp - rh) // 2
            if im_e is not None:
                _paste_with_bloom(board, im_a, im_e, ox, oy, scale_int)
            else:
                board.alpha_composite(im_a.resize((rw, rh), Image.Resampling.NEAREST), (ox, oy))
        else:
            fit_sc = min(float(disp) / float(im_a.width), float(disp) / float(im_a.height))
            rw = max(1, int(round(im_a.width * fit_sc)))
            rh = max(1, int(round(im_a.height * fit_sc)))
            ox = px + 3 + (disp - rw) // 2
            oy = py + 3 + (disp - rh) // 2
            rs_a = im_a.resize((rw, rh), Image.Resampling.NEAREST)
            board.alpha_composite(rs_a, (ox, oy))
        dr.text((px + 2, py + disp + 12), lbl, fill=(226, 232, 248, 255), font=f_sm)

    dr.text((1292, 1064), "UPGRADED MONUMENTAL ASSET INVENTORY (12 SPRITE/VFX TRIOS + SIGIL_X0 + STEREO BGM):", fill=(255, 228, 146, 255), font=f_sub)
    summary_lines = [
        "- Anatomy: Torso 4x4(320x256) · Head 8x4(192x192) · Claw L/R 8x4(192x192) · Wing Organs 8x4(160x160) · Core 8x4(176x176)",
        "- Spine & Projectiles: Vertebra 4x2(64x64) · Singularity Comet 6x8(48x48) · Sigil_x0 (96x96) · 34.91s 165 BPM Stereo OST",
        "- Deathray & Sphere: Seamless Beam 128x256 (Al/Nrm/Emi) · Muzzle/Impact Cap 4x2(96x96) · Doom Sphere 6x2(96x96)",
        "- Crowd Control (4x6 of 64x64): R0 Stake · R1 Chain Link · R2 Shackle · R3 Chrono Crystal · R4 Fear Eye · R5 Gravity Anvil",
    ]
    for li, line in enumerate(summary_lines):
        dr.text((1292, 1090 + li * 24), line, fill=(188, 206, 236, 255), font=f_sm)

    out_path = EXPORTS_DIR / "turnaround_boss_x0_nihilus_anatomy.png"
    board.save(out_path)
    return out_path


# ==============================================================================
# WORKER DISPATCH & MAIN
# ==============================================================================
def _run_sprite_task(task_id: str) -> tuple[str, Image.Image, Image.Image, Image.Image, int, int]:
    ramps, emi_mats, spec_mats = build_nihilus_materials()
    if task_id == "torso":
        return _bake_torso_sheet(ramps, emi_mats, spec_mats)
    if task_id == "head":
        return _bake_head_sheet(ramps, emi_mats, spec_mats)
    if task_id == "claw_l":
        return _bake_claw_l_sheet(ramps, emi_mats, spec_mats)
    if task_id == "claw_r":
        return _bake_claw_r_sheet(ramps, emi_mats, spec_mats)
    if task_id == "wing_organ":
        return _bake_wing_organ_sheet(ramps, emi_mats, spec_mats)
    if task_id == "core":
        return _bake_core_sheet(ramps, emi_mats, spec_mats)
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

    tasks = [
        "torso", "head", "claw_l", "claw_r", "wing_organ", "core",
        "vertebra", "proj", "deathray", "deathray_cap", "cc", "doom_sphere",
    ]
    workers = min(len(tasks), max(2, min(12, os.cpu_count() or 4)))
    print(f"[Nihilus] Baking 12 multi-part sprite & Pixel-2D3D VFX trios across {workers} workers...")

    sheets: dict[str, tuple[Image.Image, Image.Image, Image.Image, int, int]] = {}
    total_violations = 0

    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        for key, alb, nrm, emi, fw, fh in ex.map(_run_sprite_task, tasks):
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
