"""
24-View Multi-Pitch (8 Yaw x 3 Pitch) x 8-Frame Animated Procedural 3D-to-Pixel Baker for
All Placeable Workshop & Light Structures:
  - assets/stations/station_torch_{albedo,normal,emissive}.png     (8x24 of 64x64  -> 2.0m x 2.0m @ 32 texels/m)
  - assets/stations/station_workbench_{albedo,normal,emissive}.png (8x24 of 80x80  -> 2.5m x 2.5m @ 32 texels/m)
  - assets/stations/station_furnace_{albedo,normal,emissive}.png   (8x24 of 96x96  -> 3.0m x 3.0m @ 32 texels/m)
  - exports/turnaround_placeable_stations_24view.png               (Composite 24-view + 8-frame fire QA board)

Uses multi-core ProcessPoolExecutor, authentic 4-zone volumetric pixel fire with warm crimson
ember rim (zero black charcoal border on flames!), and automated zero-clipping margin checks.
"""

from __future__ import annotations

import concurrent.futures
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
if str(SKILL_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SKILL_SCRIPTS))

from lib_pixel_pbr import (
    TURNAROUND_DIRS,
    OrthoPixelBuffer,
    make_6tone_ramp,
    render_8dir_turnaround_board,
    rot_x,
    rot_y,
    rot_z,
    shade_ortho_buffer,
)

ASSETS = ROOT / "assets"
EXPORTS = ROOT / "exports"

# Tailored 3-Pitch bands matching First-Person/TPS-Right (+10°), TPS-Center 3/4 (+26°), and Low-Tilt (-14°)
STATION_PITCH_BANDS: list[tuple[str, float]] = [
    ("LEVEL", 10.0),
    ("TOP", 26.0),
    ("LOW", -14.0),
]

STATION_IDS = [
    "station_torch",
    "station_workbench",
    "station_furnace",
]

# Shared material slot constants
M_STONE = 1
M_WOOD = 2
M_IRON_DARK = 3
M_IRON_BRIGHT = 4
M_GOLD = 5
M_LEATHER = 6
M_CYAN = 7
M_COAL = 8
M_FIRE_OUTER = 9
M_FIRE_MID = 10
M_FIRE_GOLD = 11
M_FIRE_CORE = 12

FIRE_MATS = {M_FIRE_OUTER, M_FIRE_MID, M_FIRE_GOLD, M_FIRE_CORE}


def _shared_ramps() -> dict[int, list[tuple[int, int, int]]]:
    return {
        M_STONE: make_6tone_ramp("#221f33", "#36324d", "#4d486b", "#68628a", "#8982ad", "#b5aed9"),
        M_WOOD: make_6tone_ramp("#381f14", "#5c331c", "#854d26", "#b06d34", "#d6944b", "#f2bd74"),
        M_IRON_DARK: make_6tone_ramp("#171926", "#282c40", "#3f4663", "#5c668a", "#828fb5", "#b2bfe3"),
        M_IRON_BRIGHT: make_6tone_ramp("#3a4257", "#5c6782", "#8492b3", "#b0c0de", "#d9e6fa", "#f5faff"),
        M_GOLD: make_6tone_ramp("#6b4414", "#a36c1e", "#db9b32", "#fad05a", "#fff2a8", "#ffffff"),
        M_LEATHER: make_6tone_ramp("#3b1019", "#691c28", "#9c2d3a", "#c94952", "#eb7578", "#ffb0b0"),
        M_CYAN: make_6tone_ramp("#143f6e", "#1e67a8", "#2d9ae0", "#5cd2ff", "#b8f4ff", "#eefcff"),
        M_COAL: make_6tone_ramp("#1a0c10", "#381214", "#6e1d14", "#b83612", "#f56e18", "#ffbf42"),
        M_FIRE_OUTER: make_6tone_ramp("#7a1218", "#a81d18", "#d43316", "#f05018", "#ff7420", "#ff9634"),
        M_FIRE_MID: make_6tone_ramp("#b83412", "#e05214", "#ff7c1c", "#ffa428", "#ffc842", "#ffe878"),
        M_FIRE_GOLD: make_6tone_ramp("#d97e12", "#f5a41c", "#ffc832", "#ffe45c", "#fff59e", "#ffffde"),
        M_FIRE_CORE: make_6tone_ramp("#ffcb48", "#ffe47a", "#fff4b0", "#fffbe0", "#ffffff", "#ffffff"),
    }


def _shared_fire_emi(scale: float = 1.0) -> dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]]:
    def _sc(rgb: tuple[int, int, int]) -> tuple[int, int, int]:
        return (
            min(255, int(round(rgb[0] * scale))),
            min(255, int(round(rgb[1] * scale))),
            min(255, int(round(rgb[2] * scale))),
        )

    return {
        M_COAL: (_sc((195, 76, 20)), _sc((118, 28, 8))),
        M_FIRE_MID: (_sc((164, 66, 16)), _sc((98, 28, 8))),
        M_FIRE_GOLD: (_sc((234, 168, 44)), _sc((184, 92, 20))),
        M_FIRE_CORE: (_sc((255, 244, 184)), _sc((245, 192, 72))),
    }


def _verify_margins(name: str, alb_sheet: Image.Image, fw: int, fh: int) -> tuple[int, str]:
    arr = np.array(alb_sheet, dtype=np.uint8)
    cols = alb_sheet.width // fw
    rows = alb_sheet.height // fh
    clipped: list[tuple[int, int, str]] = []
    for r in range(rows):
        y0 = r * fh
        for c in range(cols):
            x0 = c * fw
            a = arr[y0 : y0 + fh, x0 : x0 + fw, 3]
            sides = ""
            if np.any(a[0, :] > 0):
                sides += "T"
            if np.any(a[fh - 1, :] > 0):
                sides += "B"
            if np.any(a[:, 0] > 0):
                sides += "L"
            if np.any(a[:, fw - 1] > 0):
                sides += "R"
            if sides:
                clipped.append((c, r, sides))
    if clipped:
        sample = ", ".join(f"(c={c},r={r}:{s})" for c, r, s in clipped[:6])
        return len(clipped), f"[StationMargin] WARN {name}: {len(clipped)}/{cols * rows} clipped -> {sample}"
    return 0, f"[StationMargin] {name} ({cols}x{rows} of {fw}x{fh}): OK (0 clipped cells)"


def recolor_fire_outline(
    alb_img: Image.Image,
    emi_img: Image.Image,
    buf: OrthoPixelBuffer,
    fire_mats: set[int] = FIRE_MATS,
) -> tuple[Image.Image, Image.Image]:
    """
    Replaces dark charcoal sel-out border pixels that border ONLY fire materials with a
    warm deep-ruby glowing ember rim, while preserving crisp dark pixel ink outlines on
    all stone, wood, iron, and brass structure geometry!
    """
    alb = np.array(alb_img, dtype=np.uint8)
    emi = np.array(emi_img, dtype=np.uint8)
    mat = buf.mat
    h, w = mat.shape
    # Outline pixels added by shade_ortho_buffer have alpha > 0 while buf.mat == 0
    outline_mask = (mat == 0) & (alb[:, :, 3] > 0)
    ys, xs = np.where(outline_mask)
    for y, x in zip(ys, xs):
        has_fire = False
        has_solid = False
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w:
                m = int(mat[ny, nx])
                if m > 0:
                    if m in fire_mats:
                        has_fire = True
                    else:
                        has_solid = True
        if has_fire and not has_solid:
            alb[y, x] = (146, 26, 20, 255)
            emi[y, x] = (92, 18, 12, 255)
    return Image.fromarray(alb, "RGBA"), Image.fromarray(emi, "RGBA")


def add_animated_pixel_fire(
    buf: OrthoPixelBuffer,
    base_pos: tuple[float, float, float],
    radius: float,
    height: float,
    phase_rad: float,
    pid_base: int = 80,
    num_licks: int = 3,
    add_sparks: bool = True,
    depth_bias_z: float = 0.0,
) -> None:
    """
    True 3D Volumetric Multi-Tongue Animated Pixel Fire:
      - S-wave swaying outer vermilion/crimson plume + mid tangerine body + inner gold heart + white-cream core
      - Orbiting curling side flame tongues that rise & narrow naturally across the 8-frame loop
      - Optional detached floating flame-wisps & tiny glowing pixel sparks drifting above the tip!
    """
    bx, by, bz = base_pos
    sway_x = math.sin(phase_rad) * (radius * 0.44)
    sway_z = math.cos(phase_rad * 2.0) * (radius * 0.24)
    h_pulse = height * (0.94 + 0.12 * math.sin(phase_rad * 2.0 + 0.6))

    # Camera-facing Z-layer vector so all 4 authentic pixel-fire zones (Outer Crimson -> Mid Tangerine
    # -> Inner Brilliant Gold -> Incandescent White-Cream Core) shine visibly from ALL 24 camera views!
    cam_fwd = buf.char_to_cam.T @ np.array([0.0, 0.0, 1.0], dtype=np.float32)
    cfx, cfy, cfz = float(cam_fwd[0]), float(cam_fwd[1]), float(cam_fwd[2])

    def _bias(pt: tuple[float, float, float], d: float) -> tuple[float, float, float]:
        return (pt[0] + cfx * d, pt[1] + cfy * d, pt[2] + cfz * d)

    # 1. Plump glowing teardrop fire belly at base (cradled in coals)
    d_mid = radius * 0.36
    d_gold = radius * 0.66
    d_core = radius * 0.92

    buf.add_faceted_icosphere(
        (bx, by + radius * 0.52, bz),
        (radius * 1.04, radius * 0.94, radius * 1.04),
        M_FIRE_OUTER, pid_base, detail=1, jitter=0.07, seed=11,
    )
    buf.add_faceted_icosphere(
        _bias((bx + sway_x * 0.16, by + radius * 0.62, bz + depth_bias_z * 0.35), d_mid),
        (radius * 0.78, radius * 0.78, radius * 0.56),
        M_FIRE_MID, pid_base + 1, detail=1, jitter=0.05, seed=13,
    )

    # 2. Central S-Curving Multi-Segment Flame Plume (4 tapered segments -> fluid teardrop S-curve!)
    p0 = (bx, by + radius * 0.45, bz)
    p1 = (bx + sway_x * 0.48, by + h_pulse * 0.38, bz + sway_z * 0.45)
    p2 = (bx - sway_x * 0.32, by + h_pulse * 0.72, bz - sway_z * 0.35)
    p3 = (bx + sway_x * 0.55, by + h_pulse * 1.04, bz + sway_z * 0.28)
    buf.add_faceted_prism(p0, p1, radius * 0.96, radius * 0.72, 6, M_FIRE_OUTER, pid_base)
    buf.add_faceted_prism(p1, p2, radius * 0.70, radius * 0.40, 6, M_FIRE_OUTER, pid_base)
    buf.add_faceted_prism(p2, p3, radius * 0.38, max(0.35, radius * 0.08), 5, M_FIRE_OUTER, pid_base)

    # Mid Tangerine Flame Body rising cleanly in front of outer crimson contour
    m0 = _bias((bx, by + radius * 0.48, bz + depth_bias_z * 0.35), d_mid)
    m1 = _bias((bx + sway_x * 0.42, by + h_pulse * 0.38, bz + sway_z * 0.35 + depth_bias_z * 0.35), d_mid)
    m2 = _bias((bx - sway_x * 0.20, by + h_pulse * 0.74, bz - sway_z * 0.22 + depth_bias_z * 0.25), d_mid * 0.85)
    buf.add_faceted_prism(m0, m1, radius * 0.74, radius * 0.50, 6, M_FIRE_MID, pid_base + 1)
    buf.add_faceted_prism(m1, m2, radius * 0.48, max(0.32, radius * 0.12), 5, M_FIRE_MID, pid_base + 1)

    # Inner Brilliant Golden-Yellow Flame Heart
    g0 = _bias((bx, by + radius * 0.44, bz + depth_bias_z * 0.55), d_gold)
    g1 = _bias((bx + sway_x * 0.26, by + h_pulse * 0.34, bz + sway_z * 0.22 + depth_bias_z * 0.55), d_gold)
    g2 = _bias((bx - sway_x * 0.08, by + h_pulse * 0.58, bz + depth_bias_z * 0.45), d_gold * 0.85)
    buf.add_faceted_prism(g0, g1, radius * 0.54, radius * 0.34, 6, M_FIRE_GOLD, pid_base + 2)
    buf.add_faceted_prism(g1, g2, radius * 0.32, max(0.28, radius * 0.08), 5, M_FIRE_GOLD, pid_base + 2)

    # Incandescent White-Cream Core right at fuel ignition zone!
    buf.add_faceted_icosphere(
        _bias((bx + sway_x * 0.10, by + radius * 0.58, bz + depth_bias_z * 0.70), d_core),
        (radius * 0.38, radius * 0.46, radius * 0.28),
        M_FIRE_CORE, pid_base + 3, detail=0, jitter=0.0,
    )

    # 3. Curling Alternating Side Flame Tongues licking upward around the core!
    for li in range(num_licks):
        la = phase_rad * 0.5 + li * (math.tau / num_licks) + 0.45
        wave = 0.5 + 0.5 * math.sin(phase_rad + li * 2.15)
        lr = radius * (0.64 + 0.16 * wave)
        lh = h_pulse * (0.48 + 0.28 * wave)
        lb = (bx + math.cos(la) * lr, by + radius * 0.32, bz + math.sin(la) * lr)
        lm = (bx + math.cos(la) * (lr * 1.18), by + lh * 0.58, bz + math.sin(la) * (lr * 1.18))
        lt = (bx + math.cos(la + 0.25) * (lr * 0.52), by + lh, bz + math.sin(la + 0.25) * (lr * 0.52))
        buf.add_faceted_prism(lb, lm, radius * 0.44, radius * 0.28, 5, M_FIRE_OUTER, pid_base + 4 + li)
        buf.add_faceted_prism(lm, lt, radius * 0.26, max(0.28, radius * 0.06), 5, M_FIRE_MID, pid_base + 4 + li)
        if wave > 0.45:
            buf.add_faceted_icosphere(lm, (radius * 0.24, radius * 0.28, radius * 0.24), M_FIRE_GOLD, pid_base + 4 + li, detail=0, jitter=0.0)

    # 4. Detached Rising Flame-Wisp & Tiny Glowing Pixel Sparks cycling continuously over 8 frames!
    if add_sparks:
        u_loop = (phase_rad / math.tau) % 1.0
        for si in range(2):
            su = (u_loop + si * 0.50) % 1.0
            sa = si * 2.8 + su * 2.2
            sr = radius * (0.28 + 0.36 * math.sin(su * math.pi))
            sy = by + h_pulse * (0.82 + su * 0.36)
            sx = bx + math.cos(sa) * sr + sway_x * 0.35
            sz = bz + math.sin(sa) * sr
            spk_r = (0.92 if si == 0 else 0.78) * (1.0 - su * 0.32)
            spk_m = M_FIRE_GOLD if su < 0.55 else M_FIRE_MID
            buf.add_faceted_icosphere((sx, sy, sz), (spk_r, spk_r * 1.2, spk_r), spk_m, pid_base + 12 + si, detail=0, jitter=0.0)


def _iter_24_views():
    for p_i, (_b_name, pitch_deg) in enumerate(STATION_PITCH_BANDS):
        for d_i, (_dk, _dl, yaw_deg) in enumerate(TURNAROUND_DIRS):
            yield p_i * 8 + d_i, pitch_deg, yaw_deg


def _bake_station(station_id: str) -> tuple[Image.Image, Image.Image, Image.Image, int, int]:
    size_map = {
        "station_torch": 64,
        "station_workbench": 80,
        "station_furnace": 96,
    }
    fw = fh = size_map[station_id]
    n_cols = 8
    alb_s = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * n_cols, fh * 24), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * n_cols, fh * 24), (0, 0, 0, 0))

    ramps = _shared_ramps()
    emi_mats = _shared_fire_emi(1.0)
    if station_id == "station_workbench":
        emi_mats[M_CYAN] = ((124, 212, 245), (42, 134, 188))
    spec_mats = {M_IRON_DARK, M_IRON_BRIGHT, M_GOLD}
    outline = (20, 14, 24)

    for r_idx, pitch_deg, yaw_deg in _iter_24_views():
        if station_id == "station_torch":
            foot_row = 13.5 if pitch_deg > 20.0 else (9.0 if pitch_deg < 0.0 else 10.5)
        elif station_id == "station_workbench":
            foot_row = 20.5 if pitch_deg > 20.0 else (13.0 if pitch_deg < 0.0 else 14.5)
        else:
            foot_row = 22.5 if pitch_deg > 20.0 else (14.0 if pitch_deg < 0.0 else 16.0)

        for c_idx in range(n_cols):
            ang = (c_idx / float(n_cols)) * math.tau
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)

            # ------------------------------------------------------------------
            # 1. STATION TORCH (64x64 -> 2.0m x 2.0m): Iconic Oak & Wrought-Iron Standing Torch + 8-Frame Pixel Fire!
            # ------------------------------------------------------------------
            if station_id == "station_torch":
                # Compact octagonal Sanctuary stone socket-foot + 4 forged dark-iron anchor claws
                buf.add_faceted_prism((0.0, 0.8, 0.0), (0.0, 4.6, 0.0), 6.8, 4.8, 8, M_STONE, 10, phase_deg=22.5)
                for ci in range(4):
                    ca = math.radians(ci * 90.0 + 45.0)
                    buf.add_faceted_prism(
                        (math.cos(ca) * 7.6, 1.0, math.sin(ca) * 7.6),
                        (math.cos(ca) * 3.8, 5.2, math.sin(ca) * 3.8),
                        1.45, 1.15, 5, M_IRON_DARK, 11 + ci,
                    )
                buf.add_faceted_prism((0.0, 4.4, 0.0), (0.0, 6.2, 0.0), 4.2, 3.8, 8, M_GOLD, 15, phase_deg=22.5)

                # Classic Tapered Honey-Oak Wooden Torch Shaft + Wrapped Leather & Gold Grip Rings!
                buf.add_faceted_prism((0.0, 5.8, 0.0), (0.0, 21.2, 0.0), 2.55, 3.35, 6, M_WOOD, 16)
                buf.add_faceted_prism((0.0, 10.6, 0.0), (0.0, 13.6, 0.0), 3.10, 3.25, 8, M_LEATHER, 17, phase_deg=22.5)
                buf.add_faceted_prism((0.0, 13.4, 0.0), (0.0, 14.8, 0.0), 3.45, 3.45, 8, M_GOLD, 18, phase_deg=22.5)
                buf.add_faceted_prism((0.0, 19.6, 0.0), (0.0, 21.4, 0.0), 4.05, 4.45, 8, M_GOLD, 19, phase_deg=22.5)

                # Wrought Dark-Iron Cresset Cup + 4 Curved Forged-Iron Basket Prongs cradling Glowing Pitch Coals!
                buf.add_faceted_prism((0.0, 21.0, 0.0), (0.0, 24.4, 0.0), 3.8, 6.1, 8, M_IRON_DARK, 20, phase_deg=22.5)
                # Glowing red-orange pitch-soaked coal mound nestled inside the iron cage
                buf.add_faceted_icosphere((0.0, 25.0, 0.0), (4.8, 3.0, 4.8), M_COAL, 21, detail=1, jitter=0.10, seed=5)
                for pi in range(4):
                    pa = math.radians(pi * 90.0 + 45.0)
                    p_lo = (math.cos(pa) * 4.8, 22.8, math.sin(pa) * 4.8)
                    p_mid = (math.cos(pa) * 6.5, 25.8, math.sin(pa) * 6.5)
                    p_hi = (math.cos(pa) * 5.7, 29.2, math.sin(pa) * 5.7)
                    buf.add_faceted_prism(p_lo, p_mid, 1.05, 0.92, 5, M_IRON_DARK, 22 + pi)
                    buf.add_faceted_prism(p_mid, p_hi, 0.90, 0.60, 5, M_IRON_DARK, 22 + pi)
                # Upper iron cage rim ring tying the 4 prongs together cleanly
                for ri in range(8):
                    a0 = ri * math.tau / 8.0 + math.pi / 8.0
                    a1 = (ri + 1) * math.tau / 8.0 + math.pi / 8.0
                    buf.add_faceted_prism(
                        (math.cos(a0) * 6.0, 25.8, math.sin(a0) * 6.0),
                        (math.cos(a1) * 6.0, 25.8, math.sin(a1) * 6.0),
                        0.68, 0.68, 4, M_IRON_DARK, 26,
                    )

                # Blazing 8-Frame Animated Multi-Tongue Pixel Fire + Rising Sparks!
                add_animated_pixel_fire(
                    buf, (0.0, 24.4, 0.0),
                    radius=4.5, height=16.5, phase_rad=ang,
                    pid_base=50, num_licks=3, add_sparks=True, depth_bias_z=0.0,
                )

            # ------------------------------------------------------------------
            # 2. STATION WORKBENCH (80x80 -> 2.5m x 2.5m): Master Craftsman Table + Lantern + Anvil + Vise + Saw!
            # ------------------------------------------------------------------
            elif station_id == "station_workbench":
                # 4 Octagonal Sanctuary Stone Foot-Pads + Heavy Mortised Honey-Oak Legs + Lower Tool Shelf
                for lx in (-18.5, 18.5):
                    for lz in (-10.2, 10.2):
                        buf.add_faceted_prism((lx, 0.8, lz), (lx, 4.4, lz), 4.0, 3.4, 8, M_STONE, 10, phase_deg=22.5)
                        buf.add_faceted_prism((lx, 4.2, lz), (lx, 21.8, lz), 2.7, 2.7, 4, M_WOOD, 11, phase_deg=45.0)
                # Lower stretcher beams + plank shelf holding tied oak logs & copper/iron ingots!
                buf.add_obb((0.0, 9.2, 0.0), (19.0, 1.5, 9.8), M_WOOD, 12)
                for log_z in (-3.2, 0.8, 4.6):
                    buf.add_faceted_prism((-14.0, 12.0, log_z), (-4.0, 12.0, log_z), 1.75, 1.75, 6, M_WOOD, 13)
                buf.add_faceted_prism((-9.0, 14.3, -1.0), (-9.0, 14.3, 3.0), 1.65, 1.65, 6, M_WOOD, 13)
                for ix, iz, imat in ((6.0, -2.5, M_GOLD), (10.5, -2.5, M_IRON_BRIGHT), (8.2, 2.5, M_IRON_BRIGHT)):
                    buf.add_faceted_prism((ix, 10.7, iz), (ix, 13.4, iz), 2.6, 1.9, 4, imat, 14, phase_deg=45.0)

                # Multi-Plank Chamfered Butcher-Block Honey-Oak Tabletop + Forged Iron Corner Brackets & Golden Rivets!
                for pz, pid_p in ((-9.2, 15), (-3.1, 16), (3.1, 17), (9.2, 18)):
                    buf.add_obb((0.0, 23.4, pz), (23.2, 2.5, 2.85), M_WOOD, pid_p)
                for lx, pid_b in ((-21.8, 19), (21.8, 20)):
                    for lz in (-11.6, 11.6):
                        buf.add_obb((lx, 23.4, lz), (2.7, 3.0, 2.7), M_IRON_DARK, pid_b)
                        buf.add_faceted_icosphere((lx, 26.8, lz), (1.1, 1.0, 1.1), M_GOLD, 21, detail=0, jitter=0.0)

                # Front-Left Forged-Iron Woodworker's Screw-Vise!
                buf.add_obb((-12.5, 22.0, 14.2), (4.6, 2.2, 1.6), M_IRON_DARK, 22)
                buf.add_faceted_prism((-12.5, 21.8, 14.5), (-12.5, 21.8, 17.8), 1.0, 1.0, 6, M_IRON_BRIGHT, 23)
                buf.add_faceted_prism((-16.2, 21.8, 17.5), (-8.8, 21.8, 17.5), 0.75, 0.75, 5, M_IRON_BRIGHT, 23)

                # Right-Side Hanging Steel Hand-Saw!
                buf.add_obb((24.2, 19.8, 0.0), (1.1, 2.2, 2.6), M_WOOD, 24)
                buf.add_obb((24.2, 13.2, 0.0), (0.65, 5.8, 2.2), M_IRON_BRIGHT, 25)

                # Center-Left: Unrolled Glowing Aether Blueprint Scroll + Golden Scroll Rods!
                buf.add_obb((-4.0, 26.4, 2.2), (8.2, 0.75, 6.2), M_CYAN, 26)
                for rx in (-12.6, 4.6):
                    buf.add_faceted_prism((rx, 26.8, -4.4), (rx, 26.8, 8.8), 1.35, 1.35, 6, M_GOLD, 27)

                # Right Corner: Sculpted Two-Tone Horned Blacksmith Anvil + Resting Cross-Peen Hammer!
                buf.add_faceted_prism((12.8, 25.8, -1.2), (12.8, 29.4, -1.2), 4.8, 3.2, 4, M_IRON_DARK, 28, phase_deg=45.0)
                buf.add_obb((13.0, 31.0, -1.2), (5.8, 2.0, 3.2), M_IRON_BRIGHT, 29)
                buf.add_faceted_prism((18.2, 31.2, -1.2), (23.2, 31.8, -1.2), 2.1, 0.55, 5, M_IRON_BRIGHT, 29)
                # Hammer resting diagonally near anvil
                buf.add_faceted_prism((7.2, 26.8, 8.5), (14.5, 26.8, 5.2), 0.85, 0.85, 5, M_WOOD, 30)
                buf.add_obb((14.8, 27.2, 5.0), (1.6, 1.7, 2.4), M_IRON_DARK, 31, rot_y(24.0))

                # Back-Left Corner: Brass & Wrought-Iron Craftsman Oil Lantern with 8-Frame Flickering Pixel Flame!
                ln_x, ln_y, ln_z = -16.8, 25.8, -6.8
                buf.add_faceted_prism((ln_x, ln_y, ln_z), (ln_x, ln_y + 2.2, ln_z), 3.4, 2.9, 6, M_GOLD, 32)
                for lpi in range(4):
                    la = math.radians(lpi * 90.0 + 45.0)
                    buf.add_faceted_prism(
                        (ln_x + math.cos(la) * 2.7, ln_y + 2.0, ln_z + math.sin(la) * 2.7),
                        (ln_x + math.cos(la) * 2.7, ln_y + 8.6, ln_z + math.sin(la) * 2.7),
                        0.55, 0.55, 4, M_IRON_DARK, 33,
                    )
                buf.add_faceted_prism((ln_x, ln_y + 8.2, ln_z), (ln_x, ln_y + 11.4, ln_z), 3.6, 1.0, 6, M_IRON_DARK, 34)
                buf.add_faceted_icosphere((ln_x, ln_y + 12.2, ln_z), (1.0, 1.0, 1.0), M_GOLD, 35, detail=0, jitter=0.0)
                add_animated_pixel_fire(
                    buf, (ln_x, ln_y + 1.8, ln_z),
                    radius=1.95, height=5.8, phase_rad=ang,
                    pid_base=60, num_licks=2, add_sparks=False, depth_bias_z=0.0,
                )

            # ------------------------------------------------------------------
            # 3. STATION FURNACE (96x96 -> 3.0m x 3.0m): Sanctuary Bellows Smelter + Roaring 8-Frame Forge Fire!
            # ------------------------------------------------------------------
            else:
                # Stepped Octagonal Polygonal Hearth Plinth + Interlocking Stone Smelter Body
                buf.add_faceted_prism((0.0, 0.8, 0.0), (0.0, 6.2, 0.0), 23.6, 22.0, 8, M_STONE, 10, phase_deg=22.5)
                buf.add_faceted_prism((0.0, 5.8, 0.0), (0.0, 32.5, 0.0), 20.6, 18.6, 8, M_STONE, 11, phase_deg=22.5)
                # Protruding Sculpted Corner Stone Quoins (crisp 3D pixel stone masonry crevices!)
                for qy, qoff, pid_q in ((11.0, 45.0, 12), (20.5, 45.0, 16), (28.5, 45.0, 20)):
                    for qi in range(4):
                        qa = math.radians(qi * 90.0 + qoff)
                        buf.add_obb(
                            (math.cos(qa) * 16.4, qy, math.sin(qa) * 16.4),
                            (4.6, 3.2, 4.6), M_STONE, pid_q + qi, rot_y(qi * 90.0 + 45.0),
                        )

                # Hammered Bronze-Gold Sanctuary Rune Shoulder Belt + Tapered Stone Dome + Hex Chimney!
                buf.add_faceted_prism((0.0, 31.6, 0.0), (0.0, 35.4, 0.0), 19.4, 18.2, 8, M_GOLD, 24, phase_deg=22.5)
                buf.add_faceted_prism((0.0, 35.0, 0.0), (0.0, 40.8, 0.0), 17.4, 11.4, 8, M_STONE, 25, phase_deg=22.5)
                buf.add_faceted_prism((0.0, 40.0, -2.0), (0.0, 55.2, -2.0), 9.4, 6.8, 6, M_STONE, 26)
                buf.add_faceted_prism((0.0, 50.8, -2.0), (0.0, 52.8, -2.0), 7.8, 7.8, 6, M_GOLD, 27)
                buf.add_faceted_prism((0.0, 54.4, -2.0), (0.0, 58.6, -2.0), 7.8, 9.0, 6, M_IRON_DARK, 28)

                # Chimney Spark Motes drifting up out of the smokestack across 8 frames!
                u_ch = (ang / math.tau) % 1.0
                for ci_s in range(2):
                    cu = (u_ch + ci_s * 0.5) % 1.0
                    csx = math.sin(cu * math.tau + ci_s * 2.1) * 3.2
                    csy = 59.2 + cu * 7.8
                    csz = -2.0 + math.cos(cu * math.tau + ci_s * 2.1) * 2.6
                    buf.add_faceted_icosphere((csx, csy, csz), (1.15, 1.35, 1.15), M_FIRE_GOLD if cu < 0.55 else M_FIRE_MID, 29 + ci_s, detail=0, jitter=0.0)

                # Left Flank: Animated Oak & Crimson-Leather Blacksmith Bellows (pumps smoothly over 8 frames!)
                pump = 0.5 + 0.5 * math.sin(ang)
                buf.add_faceted_prism((-19.5, 13.5, 0.0), (-24.5, 13.5, 0.0), 2.0, 1.6, 6, M_GOLD, 32)  # Bronze tuyere nozzle
                # Lower stationary oak paddle + expanding crimson leather accordion + pumping upper oak paddle!
                buf.add_obb((-28.5, 10.6, 0.0), (6.5, 1.1, 4.8), M_WOOD, 33, rot_z(-10.0))
                buf.add_faceted_icosphere((-28.2, 13.8 + pump * 1.4, 0.0), (5.6, 2.8 + pump * 1.6, 4.4), M_LEATHER, 34, detail=1, jitter=0.05)
                buf.add_obb((-28.5, 16.5 + pump * 3.0, 0.0), (6.8, 1.1, 4.8), M_WOOD, 35, rot_z(12.0 + pump * 16.0))

                # Right Flank: Stone Ingot Casting Ledge + Iron Mold + Glowing Molten Bar!
                buf.add_obb((22.2, 11.2, 1.0), (4.6, 2.2, 6.2), M_STONE, 36)
                buf.add_obb((22.8, 14.0, 1.0), (3.2, 1.2, 4.6), M_IRON_DARK, 37)
                buf.add_obb((22.8, 14.9, 1.0), (2.0, 0.9, 3.2), M_FIRE_GOLD, 38)

                # Front Arched Forged Dark-Iron Firebox + Grate Bars + Pulsing Coals + Roaring 8-Frame Forge Fire!
                buf.add_obb((0.0, 7.6, 18.8), (13.4, 2.0, 4.0), M_IRON_DARK, 40)  # Hearth ash sill
                for sx_j in (-11.0, 11.0):
                    buf.add_obb((sx_j, 15.8, 18.2), (2.2, 7.6, 3.4), M_IRON_DARK, 41)  # Side iron jambs
                # Arched iron lintel (3-segment arch)
                buf.add_obb((0.0, 24.4, 18.4), (8.4, 2.2, 3.4), M_IRON_DARK, 42)
                buf.add_obb((-8.6, 22.8, 18.4), (3.8, 2.0, 3.2), M_IRON_DARK, 42, rot_z(28.0))
                buf.add_obb((8.6, 22.8, 18.4), (3.8, 2.0, 3.2), M_IRON_DARK, 42, rot_z(-28.0))
                buf.add_faceted_icosphere((0.0, 25.0, 20.6), (2.4, 2.4, 1.5), M_GOLD, 43, detail=0, jitter=0.0)  # Arch keystone

                # Incandescent glowing charcoal bed inside hearth
                buf.add_obb((0.0, 10.6, 16.4), (8.6, 2.4, 3.2), M_COAL, 44)
                # Roaring 8-frame pixel forge flames licking inside hearth chamber!
                add_animated_pixel_fire(
                    buf, (0.0, 10.8, 16.8),
                    radius=5.2, height=12.6, phase_rad=ang,
                    pid_base=50, num_licks=3, add_sparks=False, depth_bias_z=1.2,
                )
                # 3 Crisp Vertical Wrought-Iron Grate Bars framing the roaring forge fire!
                for gx_b in (-5.4, 0.0, 5.4):
                    buf.add_faceted_prism((gx_b, 9.2, 20.6), (gx_b, 23.0, 20.6), 0.78, 0.78, 4, M_IRON_DARK, 46)

            a, n, e = shade_ortho_buffer(
                buf, ramps,
                emissive_mats=emi_mats,
                spec_mat_ids=spec_mats,
                outline_ink=outline,
            )
            a, e = recolor_fire_outline(a, e, buf, FIRE_MATS)
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    return alb_s, nrm_s, emi_s, fw, fh


def _bake_station_worker(station_id: str) -> tuple[str, int, str, int]:
    alb, nrm, emi, fw, fh = _bake_station(station_id)
    out_dir = ASSETS / "stations"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb.save(out_dir / f"{station_id}_albedo.png")
    nrm.save(out_dir / f"{station_id}_normal.png")
    emi.save(out_dir / f"{station_id}_emissive.png")
    n_clip, msg = _verify_margins(station_id, alb, fw, fh)
    return station_id, n_clip, msg, fw


def render_stations_qa_board() -> None:
    EXPORTS.mkdir(parents=True, exist_ok=True)
    st_dir = ASSETS / "stations"
    rows = []
    for sid in STATION_IDS:
        a = Image.open(st_dir / f"{sid}_albedo.png").convert("RGBA")
        n = Image.open(st_dir / f"{sid}_normal.png").convert("RGBA")
        e = Image.open(st_dir / f"{sid}_emissive.png").convert("RGBA")
        fw = a.width // 8
        sc = 3 if fw <= 64 else 2
        rows.append(
            render_8dir_turnaround_board(
                a, e, n, fw, fw, scale=sc,
                extra_cols=[
                    ("FIRE F1", 0, 9), ("FIRE F3", 2, 9), ("FIRE F5", 4, 9), ("FIRE F7", 6, 9),
                    ("LVL +10", 2, 1), ("LOW -14", 2, 17), ("3D NRM", 0, 9),
                ],
            )
        )
    bw = max(im.width for im in rows)
    bh = sum(im.height for im in rows) + 42
    board = Image.new("RGBA", (bw, bh), (38, 40, 56, 255))
    dr = ImageDraw.Draw(board)
    dr.text((24, 14), "TRUE 2D3D PLACEABLE STATIONS (8-FRAME PIXEL FIRE x 24-VIEW: +10 EYE / +26 3-4 / -14 LOW) — TORCH · WORKBENCH · FURNACE", fill=(242, 246, 255, 255))
    cy = 42
    for im in rows:
        board.alpha_composite(im, ((bw - im.width) // 2, cy))
        cy += im.height
    board.save(EXPORTS / "turnaround_placeable_stations_24view.png")


def bake_banner_sample_and_presets() -> None:
    """Bundle the user's sample banner image (`sample_xuan_truong.png`) & pixel Sanctuary Crest preset."""
    b_dir = ASSETS / "banners"
    b_dir.mkdir(parents=True, exist_ok=True)

    # 1. User's sample image ("Xuân Trường") — preserve crisp text at 640x566 RGB PNG!
    sample_out = b_dir / "sample_xuan_truong.png"
    uploaded_src = Path(
        r"C:/Users/admin/.gemini/antigravity/brain/e6a19825-26b9-44d6-be69-8042d7f1baec/.user_uploaded/media_1796626324235_0c096e21.jpg"
    )
    if uploaded_src.exists():
        im = Image.open(uploaded_src).convert("RGB")
        # Clean Lanczos resize keeping exact 1024:906 (~1.13:1) aspect ratio for razor-sharp Vietnamese text
        target_w = 640
        target_h = int(round(im.height * (target_w / float(im.width))))
        im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
        im.save(sample_out, format="PNG", optimize=True)
        print(f"[BannerAssets] Saved sample_xuan_truong.png ({target_w}x{target_h}) from uploaded sample.")
    elif not sample_out.exists():
        # Deterministic fallback card if run on a machine without the temp upload
        fb = Image.new("RGB", (640, 566), (249, 246, 240))
        dr = ImageDraw.Draw(fb)
        dr.rectangle((24, 24, 616, 542), outline=(42, 38, 52), width=6)
        dr.text((180, 260), "AETHERFALL BANNER FRAME", fill=(28, 24, 36))
        fb.save(sample_out, format="PNG")

    # 2. Second built-in preset: Royal Aether Sanctuary Golden Crest on Deep Indigo Velvet (256x224 pixel art)
    pw, ph = 256, 224
    crest = Image.new("RGBA", (pw, ph), (26, 28, 54, 255))
    arr = np.array(crest, dtype=np.uint8)
    yy, xx = np.mgrid[0:ph, 0:pw]
    # Subtle woven tapestry diamond damask pattern + top-to-bottom lighting gradient
    damask = (((xx // 8 + yy // 8) % 2) == 0).astype(np.int16) * 5
    grad = np.clip((1.0 - yy / float(ph)) * 18.0 - 6.0, -8.0, 14.0).astype(np.int16)
    arr[:, :, 0] = np.clip(26 + damask + grad // 2, 16, 62)
    arr[:, :, 1] = np.clip(28 + damask + grad // 2, 18, 66)
    arr[:, :, 2] = np.clip(54 + damask * 2 + grad, 32, 98)
    crest = Image.fromarray(arr, mode="RGBA")
    dr_c = ImageDraw.Draw(crest)
    # Double ornate golden border + corner fleurons
    dr_c.rectangle((10, 10, pw - 11, ph - 11), outline=(218, 158, 52, 255), width=4)
    dr_c.rectangle((18, 18, pw - 19, ph - 19), outline=(146, 94, 30, 255), width=2)
    for cx_b, cy_b in ((22, 22), (pw - 23, 22), (22, ph - 23), (pw - 23, ph - 23)):
        dr_c.rectangle((cx_b - 6, cy_b - 6, cx_b + 6, cy_b + 6), fill=(248, 206, 90, 255), outline=(92, 54, 18, 255), width=2)
    # Center radiant Aether crystal emblem + golden sword & wings silhouette
    cx0, cy0 = pw // 2, ph // 2
    # Radiant star rays
    for ri in range(8):
        ang_r = math.radians(ri * 45.0)
        r_len = 74 if ri % 2 == 0 else 54
        dr_c.line(
            [(cx0, cy0), (int(cx0 + math.cos(ang_r) * r_len), int(cy0 + math.sin(ang_r) * r_len))],
            fill=(164, 114, 38, 255),
            width=4,
        )
    # Golden shield silhouette
    shield_pts = [(cx0, cy0 - 58), (cx0 + 48, cy0 - 38), (cx0 + 42, cy0 + 18), (cx0, cy0 + 60), (cx0 - 42, cy0 + 18), (cx0 - 48, cy0 - 38)]
    dr_c.polygon(shield_pts, fill=(134, 34, 48, 255), outline=(248, 204, 88, 255))
    inner_pts = [(cx0, cy0 - 46), (cx0 + 36, cy0 - 28), (cx0 + 30, cy0 + 12), (cx0, cy0 + 46), (cx0 - 30, cy0 + 12), (cx0 - 36, cy0 - 28)]
    dr_c.polygon(inner_pts, fill=(32, 46, 86, 255), outline=(218, 158, 52, 255))
    # Central glowing Cyan Aether Diamond
    dia_pts = [(cx0, cy0 - 30), (cx0 + 22, cy0), (cx0, cy0 + 30), (cx0 - 22, cy0)]
    dr_c.polygon(dia_pts, fill=(68, 206, 248, 255), outline=(230, 252, 255, 255))
    dia_hi = [(cx0, cy0 - 20), (cx0 + 10, cy0 - 2), (cx0, cy0 + 14), (cx0 - 10, cy0 - 2)]
    dr_c.polygon(dia_hi, fill=(192, 246, 255, 255))
    crest.convert("RGB").save(b_dir / "preset_sanctuary_crest.png", format="PNG", optimize=True)
    print(f"[BannerAssets] Saved preset_sanctuary_crest.png ({pw}x{ph}).")


def bake_banner_frame_rig() -> int:
    """
    Bake True 2D3D Ornate Sanctuary Picture Banner Frame (96x96 -> 3.0m x 3.0m @ 32 texels/m):
      - assets/stations/banner_frame_front_{albedo,normal,emissive}.png (transparent 55x48px inner aperture!)
      - assets/stations/banner_frame_back_{albedo,normal,emissive}.png  (solid oak planks + X-brace & shadow proxy!)
    """
    out_dir = ASSETS / "stations"
    out_dir.mkdir(parents=True, exist_ok=True)
    fw = fh = 96
    ramps = _shared_ramps()
    emi_mats = {M_CYAN: ((140, 232, 255), (42, 148, 212))}
    spec_mats = {M_IRON_DARK, M_IRON_BRIGHT, M_GOLD}
    outline = (20, 14, 24)

    def _build_frame_skeleton(buf: OrthoPixelBuffer, solid_back: bool) -> None:
        # 1. Twin Octagonal Sanctuary Stone Plinth Feet + Wrought Dark-Iron Ground Claws (y = 0..8)
        for sx, pid_b in ((-1.0, 10), (1.0, 14)):
            px = sx * 31.5
            buf.add_faceted_prism((px, 0.4, 0.0), (px, 5.2, 0.0), 6.8, 5.4, 8, M_STONE, pid_b, phase_deg=22.5)
            buf.add_faceted_prism((px, 4.8, 0.0), (px, 7.6, 0.0), 5.0, 4.4, 8, M_IRON_DARK, pid_b + 1, phase_deg=22.5)
            # Twin iron ground bracket toes
            buf.add_obb((px + sx * 4.4, 2.2, 1.5), (2.2, 1.5, 2.0), M_IRON_DARK, pid_b + 2, rot_z(-sx * 24.0))
            buf.add_obb((px - sx * 3.8, 2.2, 1.5), (2.0, 1.4, 1.8), M_IRON_DARK, pid_b + 3, rot_z(sx * 22.0))

        # 2. Left & Right Carved Honey-Oak Upright Posts (x = +-31.5, y = 7..83) + Crimson Wraps & Gold Collars
        for sx, pid_p in ((-1.0, 20), (1.0, 25)):
            px = sx * 31.5
            buf.add_obb((px, 45.0, 0.0), (2.8, 37.8, 2.8), M_WOOD, pid_p)
            # Decorative gold bands & crimson leather wraps
            for wy in (16.5, 48.0, 74.5):
                buf.add_obb((px, wy, 0.3), (3.25, 2.2, 3.1), M_LEATHER, pid_p + 1)
                buf.add_obb((px, wy + 2.4, 0.4), (3.45, 0.95, 3.2), M_GOLD, pid_p + 2)
                buf.add_obb((px, wy - 2.4, 0.4), (3.45, 0.95, 3.2), M_GOLD, pid_p + 2)

        # 3. Grand Royal Horizontal Crossbar (y = 81.5, x = -39.5..+39.5) + Spear Gold Finials + Crown Medallion
        buf.add_obb((0.0, 81.5, 0.5), (38.8, 2.5, 2.8), M_WOOD, 30)
        buf.add_obb((0.0, 81.5, 2.2), (35.5, 1.15, 1.2), M_GOLD, 31)
        for sx in (-1.0, 1.0):
            # Wrought-iron end cap + flared golden fleur-de-lis spear finial (stays <= x=+-44 -> >=4px margin!)
            buf.add_faceted_prism((sx * 37.5, 81.5, 0.5), (sx * 40.0, 81.5, 0.5), 3.4, 2.8, 6, M_IRON_DARK, 32)
            buf.add_faceted_prism((sx * 39.8, 81.5, 0.5), (sx * 44.2, 81.5, 0.5), 3.0, 0.55, 6, M_GOLD, 33)
            # Glowing Cyan Aether corner gem set in gold bezel atop each post!
            buf.add_faceted_icosphere((sx * 31.5, 81.8, 3.0), (2.4, 2.4, 1.6), M_GOLD, 34, detail=0, jitter=0.0)
            buf.add_faceted_icosphere((sx * 31.5, 81.8, 4.1), (1.45, 1.45, 1.1), M_CYAN, 35, detail=0, jitter=0.0)
        # Central Sanctuary Royal Arch Crown atop crossbar (y = 84..89 -> >=3px top margin!)
        buf.add_faceted_prism((0.0, 83.6, 0.8), (0.0, 88.6, 0.8), 6.2, 2.2, 6, M_GOLD, 36)
        buf.add_faceted_icosphere((0.0, 86.2, 2.8), (2.2, 2.2, 1.4), M_CYAN, 37, detail=0, jitter=0.0)
        # Golden hanging rings connecting crossbar to top golden picture frame rail
        for hx in (-20.0, -7.0, 7.0, 20.0):
            buf.add_obb((hx, 78.8, 1.2), (1.2, 1.9, 1.4), M_GOLD, 38)

        # 4. Lower Crimson Velvet Banner Valance + Golden Tassels + Dark-Iron Stabilizer Tie-Bar (y = 10..25)
        buf.add_obb((0.0, 11.2, -0.6), (29.2, 1.25, 1.6), M_IRON_DARK, 40)
        for vx_i, vx in enumerate((-21.6, -10.8, 0.0, 10.8, 21.6)):
            buf.add_obb((vx, 21.0, -0.4), (5.3, 3.8, 1.2), M_LEATHER, 41 + vx_i)
            buf.add_faceted_prism((vx, 17.6, -0.4), (vx, 13.4, -0.4), 4.8, 0.9, 4, M_LEATHER, 41 + vx_i, phase_deg=45.0)
            buf.add_faceted_icosphere((vx, 13.0, 0.2), (1.35, 1.45, 1.2), M_GOLD, 46, detail=0, jitter=0.0)
        # Golden embroidered trim along bottom edge of valance top
        buf.add_obb((0.0, 24.0, 0.8), (27.6, 0.95, 1.2), M_GOLD, 47)

        # 5. Ornate Beveled Hammered-Gold & Dark-Iron Gallery Picture Frame Rails
        # Exact inner clear aperture: x in [-27.5, +27.5] (55px = 1.71875m), y in [27.5, 75.5] (48px = 1.500m)!
        # Outer dark-iron frame shell (gives crisp architectural weight) + Inner beveled gold molding!
        # Top rail (y = 75.5 .. 78.6)
        buf.add_obb((0.0, 77.2, 1.2), (30.2, 1.65, 2.0), M_IRON_DARK, 50)
        buf.add_obb((0.0, 76.5, 2.2), (28.8, 1.15, 1.5), M_GOLD, 51)
        # Bottom rail (y = 24.4 .. 27.5)
        buf.add_obb((0.0, 25.8, 1.2), (30.2, 1.65, 2.0), M_IRON_DARK, 52)
        buf.add_obb((0.0, 26.5, 2.2), (28.8, 1.15, 1.5), M_GOLD, 53)
        # Left & Right rails (x = +-27.5 .. +-30.4, y = 25.5 .. 77.5)
        for sx, pid_r in ((-1.0, 54), (1.0, 56)):
            buf.add_obb((sx * 29.0, 51.5, 1.2), (1.55, 26.2, 2.0), M_IRON_DARK, pid_r)
            buf.add_obb((sx * 28.4, 51.5, 2.2), (1.05, 25.2, 1.5), M_GOLD, pid_r + 1)
        # Sculpted Golden Corner Rosettes at all 4 frame corners
        for cx_c in (-28.6, 28.6):
            for cy_c in (26.2, 76.8):
                buf.add_faceted_icosphere((cx_c, cy_c, 3.0), (2.2, 2.2, 1.4), M_GOLD, 58, detail=0, jitter=0.0)

        # 6. Rear Wooden Backing Board + Diagonal Oak X-Braces (ONLY on solid_back!)
        if solid_back:
            # Horizontal Honey-Oak backing planks filling entire aperture cleanly
            for pi_b in range(6):
                py_b = 31.5 + pi_b * 8.0
                buf.add_obb((0.0, py_b, 0.2), (28.2, 3.9, 1.5), M_WOOD, 60 + pi_b)
            # Diagonal structural cross-braces + iron corner brackets on rear
            buf.add_obb((0.0, 51.5, 1.6), (32.0, 2.0, 1.2), M_WOOD, 67, rot_z(39.0))
            buf.add_obb((0.0, 51.5, 1.8), (32.0, 2.0, 1.2), M_WOOD, 68, rot_z(-39.0))
            buf.add_faceted_icosphere((0.0, 51.5, 2.8), (3.4, 3.4, 1.5), M_IRON_DARK, 69, detail=0, jitter=0.0)
            buf.add_faceted_icosphere((0.0, 51.5, 3.6), (1.8, 1.8, 1.2), M_GOLD, 70, detail=0, jitter=0.0)

    total_clip = 0
    for suffix, is_back in (("front", False), ("back", True)):
        buf = OrthoPixelBuffer(fw, fh, pitch_deg=0.0, foot_row_from_bottom=4.0)
        buf.set_camera_yaw(0.0)
        _build_frame_skeleton(buf, solid_back=is_back)
        alb, nrm, emi = shade_ortho_buffer(
            buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats, outline_ink=outline
        )
        alb.save(out_dir / f"banner_frame_{suffix}_albedo.png")
        nrm.save(out_dir / f"banner_frame_{suffix}_normal.png")
        emi.save(out_dir / f"banner_frame_{suffix}_emissive.png")
        n_clip, msg = _verify_margins(f"banner_frame_{suffix}", alb, fw, fh)
        print(msg)
        total_clip += n_clip
        # Sanity check inner center transparency on front vs opacity on back
        center_a = int(alb.getpixel((fw // 2, fh // 2))[3])
        if not is_back and center_a != 0:
            print(f"[BannerRig] WARN front center pixel alpha = {center_a} (expected 0!)")
        elif is_back and center_a == 0:
            print(f"[BannerRig] WARN back center pixel alpha = {center_a} (expected 255!)")
    return total_clip


def bake_all_placeable_stations() -> int:
    t0 = time.perf_counter()
    workers = min(len(STATION_IDS), max(2, min(4, os.cpu_count() or 3)))
    total_clipped = 0
    print(f"[StationBaker] Baking {len(STATION_IDS)} 24-view x 8-frame stations ({len(STATION_IDS) * 192} frames) across {workers} workers...")
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        for _sid, n_clip, msg, _fw in ex.map(_bake_station_worker, STATION_IDS):
            print(msg)
            total_clipped += n_clip
    bake_banner_sample_and_presets()
    total_clipped += bake_banner_frame_rig()
    render_stations_qa_board()
    dt = time.perf_counter() - t0
    print(f"[StationBaker] Finished {len(STATION_IDS)} stations + Banner Frame rig + QA board in {dt:.2f}s (total clipped cells = {total_clipped})!")
    return total_clipped


if __name__ == "__main__":
    bake_all_placeable_stations()
