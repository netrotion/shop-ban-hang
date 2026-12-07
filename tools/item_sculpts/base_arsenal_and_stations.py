"""
Studio-Grade True 2D3D / HD-2D Item Sculpting Pack: Base Arsenal, Skins & Stations (23 items).

Covers:
  - 21 Base Held Atlas slots (`atlas="base"`, slots 0..12, 14..18, 45..47) with 32x32 icons + 4-band 48x48 sprites
  - 2 Standalone 32x32 legacy terrain icons (`item_dirt`, `item_platform`, `atlas=None`, `slot=None`)

Exports `get_specs() -> list[dict]` consumed by `tools/bake_all_items_overhaul.py`.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

_TOOLS_DIR = Path(__file__).resolve().parent.parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NONE,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    paint_pixel_glint,
    validate_module_specs,
)


# ==============================================================================
# LOCAL DEGREE-EXACT 3D ROTATION & SHARED SCULPTING HELPERS
# ==============================================================================

def _rx(deg: float) -> np.ndarray:
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]], dtype=np.float32)


def _ry(deg: float) -> np.ndarray:
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return np.array([[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]], dtype=np.float32)


def _rz(deg: float) -> np.ndarray:
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]], dtype=np.float32)


def _make_post_detail(
    glint_parts: tuple[int, ...] = (),
    dark_eye_parts: tuple[int, ...] = (),
    sparkle_parts: tuple[tuple[int, tuple[int, int, int]], ...] = (),
    glass_glint_parts: tuple[int, ...] = (),
):
    """
    Resolution- & transform-invariant post-paint hook operating directly on `buf.part` masks.
    Works identically across 32x32 auto-framed icons and all 4 bands of 48x48 held sprites.
    """
    def _apply(albedo: np.ndarray, emissive: np.ndarray, buf: Any, _band: int = 0) -> None:
        h, w = albedo.shape[:2]

        # Crisp kawaii dark eyes / noses / smiles (immune to specular washout!)
        for pid in dark_eye_parts:
            mask = buf.part == pid
            if not np.any(mask):
                continue
            albedo[mask, 0] = 24
            albedo[mask, 1] = 18
            albedo[mask, 2] = 32
            albedo[mask, 3] = 255
            emissive[mask, 3] = 0
            # Add tiny 1px white catchlight on larger eyes (>= 7 px in 48x48 view)
            ys, xs = np.nonzero(mask)
            if len(xs) >= 7:
                # Split into left/right eye clusters if horizontally separated
                x_mid = 0.5 * (float(xs.min()) + float(xs.max()))
                if float(xs.max()) - float(xs.min()) >= 4.0:
                    groups = [xs <= x_mid, xs > x_mid]
                else:
                    groups = [np.ones(len(xs), dtype=bool)]
                for g in groups:
                    gxs, gys = xs[g], ys[g]
                    if len(gxs) >= 4:
                        bi = int(np.argmin(gys * 1.2 + gxs))
                        px, py = int(gxs[bi]), int(gys[bi])
                        if 1 <= px < w - 1 and 1 <= py < h - 1:
                            albedo[py, px] = (252, 250, 255, 255)

        # Crisp 1px jewel/metal specular glints on upper-left camera-facing pixels
        for pid in glint_parts:
            mask = (buf.part == pid) & (buf.nrm[..., 2] > 0.25)
            ys, xs = np.nonzero(mask)
            if len(xs) == 0:
                continue
            score = ys.astype(np.float32) * 1.1 + xs.astype(np.float32) * 0.75 - buf.nrm[ys, xs, 1] * 2.5
            bi = int(np.argmin(score))
            paint_pixel_glint(albedo, emissive, int(xs[bi]), int(ys[bi]), (255, 255, 255), emit=False, cross=False)

        # Curved 2px blown-glass / glossy highlight streak (potions, glossy eggplant)
        for pid in glass_glint_parts:
            mask = (buf.part == pid) & (buf.nrm[..., 2] > 0.35) & (buf.nrm[..., 0] < 0.25)
            ys, xs = np.nonzero(mask)
            if len(xs) < 4:
                continue
            score = ys.astype(np.float32) * 0.9 + xs.astype(np.float32) * 1.15 - buf.nrm[ys, xs, 1] * 3.0
            order = np.argsort(score)
            for idx in order[:2]:
                paint_pixel_glint(albedo, emissive, int(xs[idx]), int(ys[idx]), (250, 254, 255), emit=False, cross=False)

        # Selective HDR pinpoint star sparkles strictly on emissive cores
        for pid, rgb in sparkle_parts:
            mask = buf.part == pid
            ys, xs = np.nonzero(mask)
            if len(xs) == 0:
                continue
            cy = float(np.mean(ys))
            cx = float(np.mean(xs))
            d2 = (ys - cy) ** 2 + (xs - cx) ** 2
            bi = int(np.argmin(d2))
            paint_pixel_glint(albedo, emissive, int(xs[bi]), int(ys[bi]), rgb, emit=True, cross=False)

    def _icon_fn(albedo: np.ndarray, emissive: np.ndarray, buf: Any) -> None:
        _apply(albedo, emissive, buf, 0)

    def _held_fn(albedo: np.ndarray, emissive: np.ndarray, buf: Any, band_idx: int) -> None:
        _apply(albedo, emissive, buf, band_idx)

    return _icon_fn, _held_fn


def _add_grip_wraps(
    sc: ItemSculptBuilder,
    y_start: float,
    y_end: float,
    radius: float,
    mat_wrap: int,
    part_base: int,
    n_bands: int = 5,
    x_fn=None,
    tilt_deg: float = 10.0,
) -> None:
    """Sculpt tactile overlapping spiral leather/cloth grip bands centered around the hand pivot."""
    for i in range(n_bands):
        t = i / max(1, n_bands - 1)
        y = y_start + t * (y_end - y_start)
        x = 0.0 if x_fn is None else float(x_fn(y))
        rot = _rx(90.0) @ _ry(tilt_deg if i % 2 == 0 else -tilt_deg)
        sc.add_ring_torus(
            (x, y, 0.0), radius * 0.92, max(0.55, radius * 0.36),
            mat_id=mat_wrap, part_id=part_base + (i % 2),
            rot_mat=rot, n_seg=14, n_sides=8,
        )


def _add_cut_gem(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    radii: tuple[float, float, float],
    mat_gem: int,
    part_id: int,
    rot_mat: np.ndarray | None = None,
    n_sides: int = 8,
) -> None:
    """Brilliant-cut faceted 3D gemstone with guaranteed outward-facing CCW facet normals."""
    R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
    c = np.asarray(center, dtype=np.float32)
    rx, ry, rz = float(radii[0]), float(radii[1]), float(radii[2])
    ang = np.linspace(0.0, math.tau, n_sides, endpoint=False, dtype=np.float32)

    local_v = np.zeros((n_sides * 3 + 2, 3), dtype=np.float32)
    for i in range(n_sides):
        ca, sa = math.cos(float(ang[i])), -math.sin(float(ang[i]))
        local_v[i] = (ca * rx, 0.18 * ry, sa * rz)
        local_v[n_sides + i] = (ca * rx * 0.56, 0.80 * ry, sa * rz * 0.56)
        local_v[n_sides * 2 + i] = (ca * rx * 0.55, -0.45 * ry, sa * rz * 0.55)
    idx_top = n_sides * 3
    idx_bot = idx_top + 1
    local_v[idx_top] = (0.0, ry, 0.0)
    local_v[idx_bot] = (0.0, -ry, 0.0)

    tris: list[tuple[int, int, int]] = []
    for i in range(n_sides):
        inext = (i + 1) % n_sides
        candidates = [
            (i, inext, n_sides + inext),
            (i, n_sides + inext, n_sides + i),
            (n_sides + i, n_sides + inext, idx_top),
            (n_sides * 2 + i, n_sides * 2 + inext, inext),
            (n_sides * 2 + i, inext, i),
            (idx_bot, n_sides * 2 + inext, n_sides * 2 + i),
        ]
        for a, b, d in candidates:
            va, vb, vd = local_v[a], local_v[b], local_v[d]
            fn = np.cross(vb - va, vd - va)
            mid = (va + vb + vd) * (1.0 / 3.0)
            tris.append((a, d, b) if float(np.dot(fn, mid)) < 0.0 else (a, b, d))

    verts = c[None, :] + (local_v @ R.T)
    sc._add_faceted_mesh(verts, np.asarray(tris, dtype=np.int32), mat_gem, part_id)


def _add_star_finial(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    radius: float,
    mat_star: int,
    part_id: int,
    rot_mat: np.ndarray | None = None,
    n_points: int = 4,
) -> None:
    """Crisp faceted 3D 4- or 5-pointed star finial built from radiating crystal spires."""
    R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
    c = np.asarray(center, dtype=np.float32)
    _add_cut_gem(
        sc, (float(c[0]), float(c[1]), float(c[2])),
        (radius * 0.46, radius * 0.46, radius * 0.44),
        mat_star, part_id, rot_mat=R, n_sides=6,
    )
    for i in range(n_points):
        ang = math.pi * 0.5 + i * (math.tau / n_points)
        d_local = np.array([math.cos(ang), math.sin(ang), 0.0], dtype=np.float32)
        d_w = R @ d_local
        b_w = c + d_w * (radius * 0.16)
        sc.add_crystal_prism(
            (float(b_w[0]), float(b_w[1]), float(b_w[2])),
            (float(d_w[0]), float(d_w[1]), float(d_w[2])),
            length=radius * 0.94, radius=radius * 0.28,
            mat_id=mat_star, part_id=part_id, n_sides=4, tip_frac=0.68, taper=0.72,
        )


def _add_ribbon_bow(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    scale: float,
    mat_ribbon: int,
    mat_knot: int,
    part_base: int,
) -> None:
    """Layered 3D cute ribbon bow with center knot, arched side loops & fluttering tails."""
    cx, cy, cz = float(center[0]), float(center[1]), float(center[2])
    s = float(scale)
    # Central knot
    sc.sculpt_ellipsoid((cx, cy, cz + 0.35 * s), (1.15 * s, 1.05 * s, 0.95 * s), mat_knot, part_base)
    for side in (-1.0, 1.0):
        # Arched bow loop
        loop_pts = [
            (cx + side * 0.6 * s, cy + 0.15 * s, cz + 0.1 * s),
            (cx + side * 2.8 * s, cy + 1.55 * s, cz + 0.35 * s),
            (cx + side * 3.7 * s, cy - 0.10 * s, cz - 0.1 * s),
            (cx + side * 2.4 * s, cy - 1.25 * s, cz + 0.25 * s),
            (cx + side * 0.6 * s, cy - 0.15 * s, cz + 0.1 * s),
        ]
        sc.add_spline_tube(
            loop_pts, [0.55 * s, 0.95 * s, 0.85 * s, 0.85 * s, 0.55 * s],
            [0.45 * s, 0.58 * s, 0.52 * s, 0.52 * s, 0.45 * s],
            mat_id=mat_ribbon, part_id=part_base + 1, n_rings=12, n_sides=8,
        )
        # Fluttering tail streamer
        tail_pts = [
            (cx + side * 0.6 * s, cy - 0.4 * s, cz + 0.15 * s),
            (cx + side * 1.9 * s, cy - 2.4 * s, cz + 0.45 * s),
            (cx + side * 2.7 * s, cy - 4.2 * s, cz - 0.10 * s),
        ]
        sc.add_spline_tube(
            tail_pts, [0.55 * s, 0.85 * s, 0.42 * s], [0.35 * s, 0.42 * s, 0.28 * s],
            mat_id=mat_ribbon, part_id=part_base + 2, n_rings=8, n_sides=7,
        )


def _add_faceted_diamond_blade(
    sc: ItemSculptBuilder,
    y0: float,
    y1: float,
    max_width: float,
    thickness: float,
    mat_id: int,
    part_id: int,
    relief: int = RELIEF_NONE,
    shoulder_t: float = 0.24,
) -> None:
    """Crisp faceted diamond-section crystalline sword blade without extra auto-grip."""
    n_s = 13
    verts = np.zeros((n_s * 4, 3), dtype=np.float32)
    v_uvw = np.zeros_like(verts)
    blen = float(y1 - y0)
    for i in range(n_s):
        t = i / float(n_s - 1)
        if t < shoulder_t:
            u = t / max(1e-4, shoulder_t)
            w_t = max_width * (0.56 + 0.44 * math.sin(u * math.pi * 0.5))
        else:
            u = (t - shoulder_t) / max(1e-4, 1.0 - shoulder_t)
            w_t = max_width * (1.0 - (u ** 1.38))
        w_t = max(0.14, w_t)
        th_t = max(0.18, thickness * (1.0 - 0.72 * t))
        yy = y0 + t * blen
        verts[i * 4 + 0] = (-w_t, yy, 0.0)
        verts[i * 4 + 1] = (0.0, yy, th_t)
        verts[i * 4 + 2] = (w_t, yy, 0.0)
        verts[i * 4 + 3] = (0.0, yy, -th_t)
        for k in range(4):
            v_uvw[i * 4 + k] = (t * blen, k * 2.5, 0.0)
    tris: list[tuple[int, int, int]] = []
    for i in range(n_s - 1):
        r0, r1 = i * 4, (i + 1) * 4
        for k in range(4):
            kn = (k + 1) % 4
            tris.append((r0 + k, r0 + kn, r1 + kn))
            tris.append((r0 + k, r1 + kn, r1 + k))
    sc._add_faceted_mesh(verts, np.asarray(tris, dtype=np.int32), mat_id, part_id, relief=relief, double_sided=True)


# ==============================================================================
# 1..3 — MINING PICKAXES (Copper, Iron, Aether)
# ==============================================================================

def _build_pickaxe_copper(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    oak, leath, cop, verd, brass, iron = (
        m["oak_wood"], m["leather_warm"], m["copper"], m["verdigris"], m["brass"], m["iron"],
    )
    # Ergonomic slightly S-curved oak shaft (gripped cleanly at (0, 6.0, 0))
    shaft_pts = [
        (-0.8, 1.8, 0.0),
        (0.0, 6.0, 0.0),
        (0.45, 16.0, 0.0),
        (0.20, 26.0, 0.0),
        (0.0, 32.8, 0.0),
    ]
    sc.add_spline_tube(
        shaft_pts, [1.55, 1.35, 1.40, 1.55, 1.75], [1.45, 1.30, 1.35, 1.48, 1.65],
        mat_id=oak, part_id=1, relief=RELIEF_BARK, n_rings=18, n_sides=12,
    )
    # Brass pommel ferrule cap + iron end rivet
    sc.sculpt_capsule((-0.85, 1.1, 0.0), (-0.70, 2.7, 0.0), 1.68, 1.62, brass, 2, flat_caps=True)
    sc.sculpt_ellipsoid((-0.90, 1.0, 0.0), (0.85, 0.65, 0.85), iron, 3)

    # Warm leather grip wraps around y=4..9 + iron grip rivets
    _add_grip_wraps(sc, 3.8, 9.2, 1.50, leath, part_base=4, n_bands=5, x_fn=lambda y: -0.15 * max(0.0, 6.0 - y))
    for ry in (4.8, 6.5, 8.2):
        for sz in (-1.0, 1.0):
            sc.sculpt_ellipsoid((0.0, ry, sz * 1.58), (0.45, 0.45, 0.38), iron, 6)

    # Verdigris patina octagonal socket collar + twin brass binding rings
    sc.add_lofted_shell(
        [(0.0, 26.8, 0.0), (0.0, 29.8, 0.0), (0.0, 32.8, 0.0)],
        lambda vt, th: (
            (2.25 + 0.55 * math.sin(vt * math.pi)) * (1.0 + 0.08 * math.cos(th * 4.0)),
            (2.10 + 0.48 * math.sin(vt * math.pi)) * (1.0 + 0.08 * math.cos(th * 4.0)),
        ),
        verd, part_id=7, relief=RELIEF_VORONOI_BASALT, n_rings=10, n_sides=14,
    )
    for by, br in ((27.2, 2.25), (32.2, 2.35)):
        sc.add_ring_torus((0.0, by, 0.0), br, 0.58, brass, 8, rot_mat=_rx(90.0), n_seg=16, n_sides=8)
    for sx in (-1.0, 1.0):
        for sz in (-1.0, 1.0):
            sc.sculpt_ellipsoid((sx * 1.45, 29.8, sz * 2.15), (0.55, 0.55, 0.45), brass, 9)

    # Twin-tapered hammered copper pick head sweeping in a mining crescent
    left_pick = [
        (-1.4, 30.2, 0.0),
        (-5.8, 30.8, 0.0),
        (-10.2, 29.0, 0.0),
        (-14.2, 25.2, 0.0),
    ]
    sc.add_spline_tube(
        left_pick, [2.25, 1.85, 1.18, 0.30], [1.75, 1.35, 0.88, 0.26],
        mat_id=cop, part_id=10, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=10,
        ridge_amp=0.14, ridge_freq=4,
    )
    right_adze = [
        (1.4, 30.2, 0.0),
        (5.6, 30.8, 0.0),
        (9.8, 29.3, 0.0),
        (13.4, 26.2, 0.0),
    ]
    sc.add_spline_tube(
        right_adze, [2.25, 1.92, 1.42, 0.48], [1.75, 1.50, 1.45, 1.25],
        mat_id=cop, part_id=11, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=10,
        ridge_amp=0.10, ridge_freq=4,
    )
    # Hammered copper brow ridge & top chisel spike cap
    sc.add_beveled_box((0.0, 31.6, 0.0), (5.2, 2.2, 3.8), 0.55, cop, 12, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 32.5, 0.0), (0.0, 1.0, 0.0), 3.7, 1.55, cop, 13, n_sides=4, tip_frac=0.65, taper=0.72)


def _build_pickaxe_iron(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    wood, leath, iron, dsteel, silv = (
        m["mahogany"], m["leather_dark"], m["iron"], m["dark_steel"], m["silver"],
    )
    # Reinforced mahogany haft
    sc.add_spline_tube(
        [(0.0, 2.2, 0.0), (0.0, 12.0, 0.0), (0.0, 24.0, 0.0), (0.0, 33.2, 0.0)],
        [1.48, 1.38, 1.48, 1.72], [1.48, 1.38, 1.48, 1.72],
        mat_id=wood, part_id=1, relief=RELIEF_BARK, n_rings=16, n_sides=12,
    )
    # Iron-shod heavy faceted pommel cap
    sc.add_beveled_box((0.0, 1.9, 0.0), (3.8, 2.4, 3.6), 0.55, dsteel, 2, top_scale=0.88)
    sc.add_ring_torus((0.0, 3.1, 0.0), 1.60, 0.42, iron, 3, rot_mat=_rx(90.0), n_seg=14, n_sides=8)

    # Dark leather grip wraps around y=4..9.2
    _add_grip_wraps(sc, 3.9, 9.2, 1.52, leath, part_base=4, n_bands=5)

    # Twin forged dark-steel langet reinforcement straps bolted along upper haft
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 1.48, 24.2, 0.0), (0.72, 9.2, 1.75), 0.20, dsteel, 6)
        for ry in (21.2, 24.4, 27.4):
            sc.sculpt_ellipsoid((sx * 1.85, ry, 0.0), (0.36, 0.48, 0.48), silv, 7)

    # Heavy octagonal forged steel socket collar
    sc.add_beveled_box((0.0, 30.6, 0.0), (5.4, 5.2, 4.6), 0.85, dsteel, 8, relief=RELIEF_FLUTED_ARMOR)
    for by in (28.1, 33.0):
        sc.add_ring_torus((0.0, by, 0.0), 2.35, 0.55, iron, 9, rot_mat=_rx(90.0), n_seg=16, n_sides=8)

    # Right curved heavy mining point + silver specular cutting edge
    pick_pts = [
        (1.8, 31.0, 0.0),
        (6.4, 31.4, 0.0),
        (11.0, 29.2, 0.0),
        (14.8, 24.8, 0.0),
    ]
    sc.add_spline_tube(
        pick_pts, [2.35, 1.95, 1.25, 0.34], [1.85, 1.48, 0.92, 0.30],
        mat_id=iron, part_id=10, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8,
        ridge_amp=0.16, ridge_freq=4,
    )
    # Sharp honed silver outer pick blade tip
    sc.add_crystal_prism((11.4, 28.6, 0.0), (0.66, -0.75, 0.0), 5.6, 1.15, silv, 11, n_sides=4, tip_frac=0.72, taper=0.65)

    # Left beveled diamond chisel back-fluke
    fluke_pts = [
        (-1.8, 31.0, 0.0),
        (-6.2, 31.3, 0.0),
        (-10.6, 29.4, 0.0),
        (-13.4, 26.8, 0.0),
    ]
    sc.add_spline_tube(
        fluke_pts, [2.30, 1.90, 1.48, 0.52], [1.85, 1.75, 1.95, 1.85],
        mat_id=iron, part_id=12, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8,
    )
    sc.add_beveled_box(
        (-12.2, 27.6, 0.0), (3.8, 1.4, 3.9), 0.38, silv, 13,
        rot_mat=_rz(36.0), top_scale=0.62,
    )
    # Top forged anvil spike cap
    sc.add_crystal_prism((0.0, 33.2, 0.0), (0.0, 1.0, 0.0), 3.4, 1.55, silv, 14, n_sides=4, tip_frac=0.62, taper=0.76)


def _build_pickaxe_aether(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    viol, gold, cyan, core, sblue, obs = (
        m["aether_violet"], m["gold"], m["aether_cyan"], m["cyan_core"], m["starlight_blue"], m["obsidian"],
    )
    # Floating astral star-pommel with tiny glowing tether bead below shaft
    _add_star_finial(sc, (0.0, 2.0, 0.0), 1.95, gold, part_id=1)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (0.78, 0.78, 0.88), core, 2)
    sc.sculpt_ellipsoid((0.0, 3.55, 0.0), (0.58, 0.58, 0.58), core, 2)

    # Fluted astral gilded-violet haft (gripped cleanly around y=6.0)
    sc.add_spline_tube(
        [(0.0, 4.1, 0.0), (0.0, 13.0, 0.0), (0.0, 22.5, 0.0), (0.0, 31.0, 0.0)],
        [1.35, 1.30, 1.42, 1.78], [1.35, 1.30, 1.42, 1.78],
        mat_id=viol, part_id=3, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=12,
        ridge_amp=0.11, ridge_freq=4, twist=4.2,
    )
    # Obsidian & gold diagonal astral grip wraps around y=4.4..9.4
    _add_grip_wraps(sc, 4.5, 9.2, 1.44, obs, part_base=4, n_bands=4, tilt_deg=14.0)
    for gy in (4.3, 9.6, 17.5, 25.5):
        sc.add_ring_torus((0.0, gy, 0.0), 1.62, 0.40, gold, 6, rot_mat=_rx(90.0), n_seg=16, n_sides=8)

    # Golden filigree crescent collar cradle
    sc.add_lofted_shell(
        [(0.0, 26.8, 0.0), (0.0, 29.8, 0.0), (0.0, 32.8, 0.0)],
        lambda vt, th: (
            2.45 + 1.05 * math.sin(vt * math.pi) * (0.75 + 0.25 * math.cos(th * 2.0)),
            2.05 + 0.65 * math.sin(vt * math.pi),
        ),
        gold, part_id=7, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=16,
    )
    # Sweeping golden filigree horn wings embracing the crystal core
    for side in (-1.0, 1.0):
        wing_pts = [
            (side * 1.6, 27.6, 0.0),
            (side * 4.6, 29.0, 0.4),
            (side * 5.8, 32.2, 0.0),
            (side * 3.4, 34.4, 0.0),
        ]
        sc.add_spline_tube(
            wing_pts, [0.78, 0.72, 0.58, 0.26], None,
            mat_id=gold, part_id=8, n_rings=10, n_sides=8,
        )

    # Blazing cyan_core faceted rune gem proudly seated at collar center (both front & back)
    _add_cut_gem(sc, (0.0, 30.6, 2.20), (2.15, 2.65, 1.35), core, 9, n_sides=6)
    _add_cut_gem(sc, (0.0, 30.6, -2.20), (2.15, 2.65, 1.35), core, 9, n_sides=6)

    # Twin swept crescent Aether-crystal pick blades + faceted crystal prism tips
    for idx, side in enumerate((-1.0, 1.0)):
        arm_pts = [
            (side * 2.0, 30.8, 0.0),
            (side * 6.8, 31.6, 0.0),
            (side * 11.4, 29.0, 0.0),
            (side * 14.5, 24.4, 0.0),
        ]
        # Inner starlight-blue crystal ridge spine
        sc.add_spline_tube(
            arm_pts, [2.20, 1.90, 1.22, 0.34], [1.48, 1.18, 0.75, 0.25],
            mat_id=sblue, part_id=10 + idx * 2, n_rings=14, n_sides=6,
            ridge_amp=0.16, ridge_freq=4,
        )
        # Outer luminous aether-cyan crystal crescent blade
        tip_pts = [
            (side * 4.8, 31.9, 0.0),
            (side * 9.8, 30.4, 0.0),
            (side * 14.6, 25.2, 0.0),
        ]
        sc.add_spline_tube(
            tip_pts, [1.42, 1.48, 0.34], [1.05, 0.92, 0.28],
            mat_id=cyan, part_id=11 + idx * 2, n_rings=10, n_sides=6,
        )
        # Razor crystal prism termination (glowing cyan_core inner tips on both arms!)
        sc.add_crystal_prism(
            (side * 10.6, 29.0, 0.0), (side * 0.68, -0.73, 0.0),
            6.1, 1.25, cyan, 14 + idx, n_sides=6, tip_frac=0.58, taper=0.78,
        )
        sc.add_crystal_prism(
            (side * 12.0, 27.6, 0.0), (side * 0.68, -0.73, 0.0),
            4.3, 0.82, core, 15 + idx, n_sides=6, tip_frac=0.62, taper=0.72,
        )

    # Top celestial Aether crystal crown spire
    sc.add_crystal_prism((0.0, 32.6, 0.0), (0.0, 1.0, 0.0), 4.7, 1.48, cyan, 16, n_sides=6, tip_frac=0.45, taper=0.80)
    sc.add_crystal_prism((0.0, 33.4, 0.0), (0.0, 1.0, 0.0), 3.7, 0.96, core, 17, n_sides=6, tip_frac=0.50, taper=0.75)


# ==============================================================================
# 4..6 — SWORDS (Explorer Broadsword, Rune Spellblade, Bloodmoon Greatsword)
# ==============================================================================

def _build_sword_explorer(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    silv, iron, brass, bronze, leath = (
        m["silver"], m["iron"], m["brass"], m["bronze"], m["leather_warm"],
    )
    # Bronze wheel pommel at base (y=2.2) with brass collar rim & raised boss
    sc.sculpt_ellipsoid((0.0, 2.2, 0.0), (2.45, 2.05, 1.70), bronze, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 2.15, 0.48, brass, 2, n_seg=18, n_sides=8)
    for sz in (-1.0, 1.0):
        sc.sculpt_ellipsoid((0.0, 2.2, sz * 1.45), (1.05, 1.05, 0.55), brass, 3)

    # Warm leather-corded grip (y=3.5..9.5)
    sc.sculpt_capsule((0.0, 3.6, 0.0), (0.0, 9.8, 0.0), 1.28, 1.38, leath, 4)
    _add_grip_wraps(sc, 4.1, 9.0, 1.40, leath, part_base=5, n_bands=5, tilt_deg=12.0)

    # Swept S-curved brass crossguard (x=-8.4..+8.4)
    guard_pts = [
        (-8.4, 11.4, 0.0),
        (-4.5, 9.7, 0.0),
        (0.0, 10.4, 0.0),
        (4.5, 11.1, 0.0),
        (8.4, 9.4, 0.0),
    ]
    sc.add_spline_tube(
        guard_pts, [0.92, 1.15, 1.55, 1.15, 0.92], [0.92, 1.12, 1.48, 1.12, 0.92],
        mat_id=brass, part_id=7, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=10,
    )
    # Scrolled bronze quillon finials + central shield ecusson
    sc.sculpt_ellipsoid((-8.6, 11.5, 0.0), (1.15, 1.15, 1.15), bronze, 8)
    sc.sculpt_ellipsoid((8.6, 9.3, 0.0), (1.15, 1.15, 1.15), bronze, 8)
    sc.add_beveled_box((0.0, 10.8, 0.0), (4.4, 2.4, 3.0), 0.55, bronze, 9, top_scale=0.82)

    # Wide polished silver-steel double-edged blade with crisp iron central fuller
    sc.add_ornate_blade(
        (0.0, 9.0, 0.0), (0.0, 37.2, 0.0),
        width=3.20, thickness=1.35,
        mat_blade=silv, mat_fuller=iron, mat_guard=leath,
        part_id=10, guard_span=0.0,
    )
    # Visible dark iron central fuller channel proud along both blade faces (distinct part_id for crease AO!)
    for sz in (-1.0, 1.0):
        sc.add_spline_tube(
            [(0.0, 12.6, sz * 0.92), (0.0, 22.0, sz * 0.72), (0.0, 31.2, sz * 0.42)],
            [0.62, 0.52, 0.22], [0.92, 0.78, 0.28],
            mat_id=iron, part_id=12, n_rings=10, n_sides=6,
        )
    # Crisp raised steel ricasso collar embracing blade shoulder above crossguard
    sc.add_beveled_box((0.0, 12.1, 0.0), (5.2, 1.8, 2.2), 0.35, iron, 11, top_scale=0.88)


def _build_sword_rune(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    silv, cyan, core, sblue, sapp, dsteel = (
        m["silver"], m["aether_cyan"], m["cyan_core"], m["starlight_blue"], m["potion_sapphire"], m["dark_steel"],
    )
    # Tapered silver pommel housing a faceted sapphire finial
    _add_cut_gem(sc, (0.0, 2.0, 0.0), (2.05, 2.15, 1.75), sapp, 1, n_sides=6)
    sc.add_ring_torus((0.0, 3.2, 0.0), 1.65, 0.45, silv, 2, rot_mat=_rx(90.0), n_seg=16, n_sides=8)

    # Sapphire-wrapped fluted hilt (y=3.5..9.6)
    sc.sculpt_capsule((0.0, 3.4, 0.0), (0.0, 9.8, 0.0), 1.25, 1.38, sapp, 3)
    _add_grip_wraps(sc, 4.0, 9.0, 1.38, sblue, part_base=4, n_bands=5, tilt_deg=14.0)

    # Horned silver crossguard sweeping dramatically upward toward blade
    for side in (-1.0, 1.0):
        horn_pts = [
            (0.0, 10.2, 0.0),
            (side * 3.8, 10.0, 0.0),
            (side * 7.6, 11.4, 0.0),
            (side * 9.5, 14.2, 0.0),
        ]
        sc.add_spline_tube(
            horn_pts, [1.55, 1.25, 0.92, 0.32], [1.45, 1.15, 0.84, 0.30],
            mat_id=silv, part_id=6, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=10,
        )
        # Inner curved arcane silver prong hugging the blade ricasso
        sc.add_spline_tube(
            [(side * 3.2, 10.6, 0.0), (side * 5.2, 13.0, 0.0), (side * 3.8, 15.2, 0.0)],
            [0.62, 0.55, 0.25], None, mat_id=dsteel, part_id=7, n_rings=8, n_sides=8,
        )

    # Silver bezel + brilliant faceted sapphire cabochon at crossguard heart
    sc.add_beveled_box((0.0, 10.8, 0.0), (4.6, 3.4, 2.7), 0.65, silv, 8)
    for sz in (-1.0, 1.0):
        _add_cut_gem(sc, (0.0, 10.8, sz * 1.45), (1.85, 2.15, 1.05), sapp, 9, n_sides=8)

    # Broad fluted steel-cyan blade with glowing cyan_core Aether rune fuller
    sc.add_ornate_blade(
        (0.0, 9.2, 0.0), (0.0, 37.3, 0.0),
        width=3.35, thickness=1.38,
        mat_blade=silv, mat_fuller=core, mat_guard=sapp,
        part_id=10, guard_span=0.0,
    )
    # Visible luminous cyan_core Aether rune fuller channel gleaming along both blade faces
    for sz in (-1.0, 1.0):
        sc.add_spline_tube(
            [(0.0, 13.0, sz * 0.96), (0.0, 22.5, sz * 0.76), (0.0, 32.2, sz * 0.44)],
            [0.62, 0.54, 0.24], [0.88, 0.75, 0.28],
            mat_id=core, part_id=12, n_rings=10, n_sides=6,
        )
    # Twin aether-cyan beveled outer fuller ridges + 3 glowing Aether rune chevrons
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [(side * 1.95, 13.2, 0.0), (side * 2.15, 22.0, 0.0), (side * 1.25, 31.2, 0.0)],
            [0.58, 0.54, 0.24], [1.14, 0.98, 0.42],
            mat_id=cyan, part_id=11, n_rings=10, n_sides=6,
        )
    for ry, rw in ((16.2, 1.75), (21.6, 1.55), (27.0, 1.18)):
        for sz in (-1.0, 1.0):
            sc.sculpt_capsule((-rw, ry - 0.45, sz * 1.10), (0.0, ry + 0.85, sz * 1.28), 0.38, 0.40, core, 12)
            sc.sculpt_capsule((rw, ry - 0.45, sz * 1.10), (0.0, ry + 0.85, sz * 1.28), 0.38, 0.40, core, 12)


def _build_sword_bloodmoon(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    crim, obs, gold, ruby, core, dsteel = (
        m["crimson_metal"], m["obsidian"], m["gold"], m["blood_ruby"], m["crimson_core"], m["dark_steel"],
    )
    # Clawed obsidian-and-gold pommel clutching a blazing crimson orb
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (1.55, 1.65, 1.55), core, 1)
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [(side * 1.1, 3.6, 0.0), (side * 2.4, 2.2, 0.0), (side * 1.4, 0.9, 0.0)],
            [0.72, 0.62, 0.28], None, mat_id=obs, part_id=2, n_rings=8, n_sides=8,
        )
    sc.add_ring_torus((0.0, 3.5, 0.0), 1.68, 0.45, gold, 3, rot_mat=_rx(90.0), n_seg=14, n_sides=8)

    # Ribbed obsidian war-grip bound with crossed gold wire rings
    sc.sculpt_capsule((0.0, 3.6, 0.0), (0.0, 10.0, 0.0), 1.32, 1.45, obs, 4)
    _add_grip_wraps(sc, 4.3, 9.2, 1.46, gold, part_base=5, n_bands=4, tilt_deg=18.0)

    # Bat-wing obsidian-and-gold crossguard (dramatic wide spiked silhouette!)
    for side in (-1.0, 1.0):
        # Upper curved bat-wing leading arm
        wing_top = [
            (0.0, 10.6, 0.0),
            (side * 4.4, 12.6, 0.0),
            (side * 8.6, 13.8, 0.0),
            (side * 11.4, 11.2, 0.0),
        ]
        sc.add_spline_tube(
            wing_top, [1.55, 1.25, 0.95, 0.32], [1.45, 1.10, 0.82, 0.28],
            mat_id=obs, part_id=7, relief=RELIEF_BONE_VEIN, n_rings=12, n_sides=8,
        )
        # Golden bat-wing filigree trim rib
        sc.add_spline_tube(
            [(side * 1.6, 11.6, 0.5), (side * 6.2, 13.4, 0.4), (side * 10.2, 12.2, 0.1)],
            [0.52, 0.48, 0.22], None, mat_id=gold, part_id=8, n_rings=9, n_sides=6,
        )
        # Twin scalloped bat-wing lower membrane fingers
        for fx, fy in ((5.8, 8.8), (9.2, 9.0)):
            sc.add_spline_tube(
                [(side * (fx - 1.5), 11.8, 0.0), (side * fx, fy, 0.0)],
                [1.15, 0.30], [0.75, 0.22], mat_id=crim, part_id=9, n_rings=6, n_sides=6,
            )

    # Glowing ruby eye gem set into gilded ricasso housing
    sc.add_beveled_box((0.0, 11.2, 0.0), (5.0, 3.8, 2.8), 0.65, gold, 10)
    for sz in (-1.0, 1.0):
        _add_cut_gem(sc, (0.0, 11.2, sz * 1.50), (1.75, 2.15, 1.05), ruby, 11, n_sides=6)
        sc.sculpt_ellipsoid((0.0, 11.2, sz * 2.15), (0.62, 1.28, 0.48), core, 12)

    # Jagged blood-forged crimson-steel greatsword blade + blazing crimson_core blood-vein fuller
    sc.add_ornate_blade(
        (0.0, 9.6, 0.0), (0.0, 37.4, 0.0),
        width=3.65, thickness=1.45,
        mat_blade=crim, mat_fuller=core, mat_guard=obs,
        part_id=13, guard_span=0.0,
    )
    # Dark obsidian spine cheek-plates along lower blade
    sc.add_beveled_box((0.0, 14.8, 0.0), (3.4, 5.4, 2.2), 0.42, dsteel, 14, top_scale=0.72)
    # Blazing crimson_core blood-vein fuller pulsing proudly up both blade faces!
    for sz in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                (0.0, 13.6, sz * 1.08),
                (-0.45, 18.8, sz * 0.94),
                (0.45, 24.4, sz * 0.78),
                (-0.25, 29.6, sz * 0.58),
                (0.0, 33.4, sz * 0.40),
            ],
            [0.64, 0.58, 0.50, 0.36, 0.22], [0.85, 0.75, 0.65, 0.48, 0.26],
            mat_id=core, part_id=12, n_rings=14, n_sides=6,
        )

    # 4 pairs of wicked serrated outer saw-tooth barbs along both edges
    barb_specs = [
        (16.4, 2.9, 6.1, 18.9),
        (21.4, 3.0, 6.2, 24.1),
        (26.2, 2.7, 5.6, 28.7),
        (30.6, 2.0, 4.4, 32.7),
    ]
    for idx, (y_base, x_in, x_out, y_tip) in enumerate(barb_specs):
        for side in (-1.0, 1.0):
            sc.add_spline_tube(
                [
                    (side * x_in, y_base, 0.0),
                    (side * (0.5 * (x_in + x_out) + 0.5), y_base + 1.0, 0.0),
                    (side * x_out, y_tip, 0.0),
                ],
                [1.15, 0.78, 0.22], [0.85, 0.55, 0.18],
                mat_id=obs if idx % 2 == 0 else crim,
                part_id=15 + (idx % 2), n_rings=7, n_sides=6,
            )


# ==============================================================================
# 7..11 — STAVES, TORCH & WAND CHARMS (Starlight, Torch, Chiikawa, Usagi, Unicorn)
# ==============================================================================

def _build_staff_starlight(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    birch, gold, silv, cyan, core, sblue = (
        m["birch_wood"], m["gold"], m["silver"], m["aether_cyan"], m["cyan_core"], m["starlight_blue"],
    )
    # Silver-and-gold tapered bottom finial
    sc.add_crystal_prism((0.0, 2.9, 0.0), (0.0, -1.0, 0.0), 1.9, 1.25, gold, 1, n_sides=6, tip_frac=0.65)
    sc.add_ring_torus((0.0, 3.0, 0.0), 1.48, 0.42, silv, 2, rot_mat=_rx(90.0), n_seg=14, n_sides=8)

    # Spiraled silver-birch astral staff shaft
    staff_pts = [
        (0.0, 2.8, 0.0),
        (0.0, 7.5, 0.0),
        (-0.55, 16.0, 0.0),
        (0.35, 23.0, 0.0),
        (0.0, 26.8, 0.0),
    ]
    sc.add_spline_tube(
        staff_pts, [1.28, 1.25, 1.32, 1.45, 1.75], [1.28, 1.25, 1.32, 1.45, 1.75],
        mat_id=birch, part_id=3, relief=RELIEF_BARK, n_rings=20, n_sides=12,
        ridge_amp=0.14, ridge_freq=3, twist=7.2,
    )
    # Starlight-blue silk grip wraps at y=4.2..8.8
    _add_grip_wraps(sc, 4.3, 8.8, 1.38, sblue, part_base=4, n_bands=5, tilt_deg=12.0)

    # Helical golden astral vine spiraling up the upper shaft
    vine_pts = []
    for i in range(15):
        t = i / 14.0
        yy = 9.8 + t * 15.2
        ang = t * math.tau * 1.75
        rr = 1.65
        vine_pts.append((math.cos(ang) * rr, yy, math.sin(ang) * rr))
    sc.add_spline_tube(vine_pts, 0.42, 0.42, mat_id=gold, part_id=6, n_rings=18, n_sides=6)

    # Flared golden calyx socket collar
    sc.add_lofted_shell(
        [(0.0, 24.6, 0.0), (0.0, 26.2, 0.0), (0.0, 27.6, 0.0)],
        lambda vt, th: (1.75 + 1.55 * (vt ** 1.3), 1.65 + 1.35 * (vt ** 1.3)),
        gold, part_id=7, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=16,
    )
    sc.add_ring_torus((0.0, 25.2, 0.0), 2.15, 0.48, silv, 8, rot_mat=_rx(90.0), n_seg=16, n_sides=8)

    # Ornate golden crescent moon cradle (sweeping arc open to upper-right)
    crescent_pts = []
    crescent_r = []
    n_c = 15
    for i in range(n_c):
        t = i / float(n_c - 1)
        # Sweep from +58 deg counter-clockwise around left/bottom to +328 deg (270 deg crescent!)
        ang = math.radians(58.0 + t * 268.0)
        cx_c, cy_c, r_maj = 0.2, 31.8, 5.2
        crescent_pts.append((cx_c + math.cos(ang) * r_maj, cy_c + math.sin(ang) * r_maj, 0.0))
        # Tapered sharp crescent tips, fat proud lunar belly at middle
        belly = math.sin(t * math.pi)
        crescent_r.append(0.38 + 1.35 * (belly ** 0.72))
    sc.add_spline_tube(
        crescent_pts, crescent_r, [r * 0.78 for r in crescent_r],
        mat_id=gold, part_id=9, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=10,
    )
    # Inner silver crescent filigree rim accent
    sc.add_ring_torus(
        (0.2, 31.8, 0.0), 4.15, 0.36, silv, 10,
        arc_rad=math.radians(210.0), start_rad=math.radians(90.0), n_seg=14, n_sides=6,
    )

    # Multi-faceted glowing cyan_core starlight crystal nestled inside crescent moon
    _add_cut_gem(sc, (0.6, 31.8, 0.0), (2.65, 3.65, 2.55), core, 11, n_sides=8)
    _add_star_finial(sc, (0.6, 31.8, 0.0), 3.75, cyan, part_id=12, rot_mat=_rz(45.0), n_points=4)

    # Tiny orbiting star shard hovering outside the open crescent mouth
    _add_star_finial(sc, (6.5, 34.2, 0.8), 1.85, core, part_id=13, n_points=4)
    sc.add_ring_torus(
        (6.5, 34.2, 0.8), 2.15, 0.24, gold, 14,
        rot_mat=_rx(65.0) @ _ry(28.0), n_seg=14, n_sides=6,
    )


def _build_item_torch(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    oak, dsteel, iron, leath, f_org, f_core = (
        m["oak_wood"], m["dark_steel"], m["iron"], m["leather_dark"], m["flame_orange"], m["flame_core"],
    )
    # Gnarled oak handle widening toward brazier head
    sc.add_spline_tube(
        [(0.0, 1.8, 0.0), (0.0, 6.5, 0.0), (0.3, 14.0, 0.0), (0.0, 21.8, 0.0)],
        [1.45, 1.48, 1.75, 2.35], [1.45, 1.48, 1.75, 2.35],
        mat_id=oak, part_id=1, relief=RELIEF_BARK, n_rings=16, n_sides=12,
    )
    # Iron butt-cap & bound dark-leather grip wraps at y=4..9
    sc.sculpt_capsule((0.0, 1.1, 0.0), (0.0, 2.6, 0.0), 1.62, 1.56, dsteel, 2, flat_caps=True)
    _add_grip_wraps(sc, 4.0, 9.0, 1.62, leath, part_base=3, n_bands=5, tilt_deg=11.0)

    # Wrought-iron brazier cup base + lower/upper iron collar rings
    sc.add_lofted_shell(
        [(0.0, 20.0, 0.0), (0.0, 21.6, 0.0), (0.0, 23.2, 0.0)],
        lambda vt, th: (2.35 + 1.85 * vt, 2.35 + 1.85 * vt),
        dsteel, part_id=5, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=16,
    )
    sc.add_ring_torus((0.0, 21.2, 0.0), 3.35, 0.58, iron, 6, rot_mat=_rx(90.0), n_seg=18, n_sides=8)
    sc.add_ring_torus((0.0, 26.2, 0.0), 4.65, 0.62, iron, 7, rot_mat=_rx(90.0), n_seg=20, n_sides=8)

    # 4 curved wrought-iron fire-basket cage ribs + corner rivets
    for i in range(4):
        ang = math.radians(45.0 + i * 90.0)
        ca, sa = math.cos(ang), math.sin(ang)
        rib_pts = [
            (ca * 3.1, 20.8, sa * 3.1),
            (ca * 5.2, 23.6, sa * 5.2),
            (ca * 4.8, 26.8, sa * 4.8),
            (ca * 4.4, 28.0, sa * 4.4),
        ]
        sc.add_spline_tube(rib_pts, [0.68, 0.62, 0.58, 0.35], None, mat_id=dsteel, part_id=8, n_rings=10, n_sides=7)
        sc.sculpt_ellipsoid((ca * 4.95, 26.2, sa * 4.95), (0.48, 0.48, 0.48), iron, 9)

    # Glowing ember coals nestled inside fire basket
    coal_layout = [
        (0.0, 24.4, 0.0, 3.4, 1.9, 3.4, f_org, 10),
        (-2.2, 24.6, 1.8, 1.5, 1.3, 1.5, f_core, 11),
        (2.1, 24.8, 1.6, 1.6, 1.3, 1.5, f_org, 10),
        (-1.6, 25.0, -1.9, 1.5, 1.2, 1.5, f_org, 10),
        (1.8, 24.5, -1.8, 1.4, 1.2, 1.4, dsteel, 12),
        (0.0, 25.3, 2.3, 1.4, 1.2, 1.3, f_core, 11),
    ]
    for cx, cy, cz, rx, ry, rz, mat_c, pid in coal_layout:
        sc.sculpt_ellipsoid((cx, cy, cz), (rx, ry, rz), mat_c, pid, relief=RELIEF_VORONOI_BASALT)

    # Sculpted teardrop layered flame tongue (flame_orange outer + flame_core blazing inner)
    flame_spine = [
        (0.0, 25.2, 0.0),
        (-0.5, 28.4, 0.2),
        (0.6, 32.4, -0.1),
        (-0.3, 36.8, 0.0),
    ]
    sc.add_lofted_shell(
        flame_spine,
        lambda vt, th: (
            max(0.18, 4.15 * math.sin((vt ** 0.72) * math.pi * 0.96) * (1.0 - 0.55 * vt) * (1.0 + 0.16 * math.sin(th * 3.0 + vt * 4.0))),
            max(0.18, 3.75 * math.sin((vt ** 0.72) * math.pi * 0.96) * (1.0 - 0.55 * vt) * (1.0 + 0.14 * math.cos(th * 3.0 - vt * 3.0))),
        ),
        f_org, part_id=13, n_rings=14, n_sides=16,
    )
    # Secondary licking outer flame tendrils for dynamic silhouette
    sc.add_spline_tube(
        [(-2.4, 26.2, 0.5), (-3.8, 29.8, 0.2), (-2.6, 33.4, -0.2)],
        [1.45, 0.95, 0.22], None, mat_id=f_org, part_id=14, n_rings=9, n_sides=8,
    )
    sc.add_spline_tube(
        [(2.3, 26.5, -0.4), (3.6, 30.2, 0.2), (2.2, 33.8, 0.1)],
        [1.35, 0.88, 0.20], None, mat_id=f_org, part_id=15, n_rings=9, n_sides=8,
    )
    # Bright blazing inner flame core tongue
    sc.add_lofted_shell(
        [(0.0, 25.6, 0.35), (0.2, 28.8, 0.45), (0.0, 32.8, 0.25)],
        lambda vt, th: (
            max(0.16, 2.35 * math.sin((vt ** 0.75) * math.pi * 0.95) * (1.0 - 0.45 * vt)),
            max(0.16, 2.25 * math.sin((vt ** 0.75) * math.pi * 0.95) * (1.0 - 0.45 * vt)),
        ),
        f_core, part_id=16, n_rings=10, n_sides=14,
    )


def _build_skin_chiikawa(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    pink, white, sakura, obs, gold, gcore = (
        m["chiikawa_pink"], m["chiikawa_white"], m["sakura_pink"], m["obsidian"], m["gold"], m["gold_core"],
    )
    # Cute golden pommel heart-pearl cap at bottom (y=1.4..2.8)
    sc.sculpt_ellipsoid((0.0, 1.9, 0.0), (1.75, 1.55, 1.65), gold, 1)
    sc.add_ring_torus((0.0, 3.0, 0.0), 1.48, 0.38, sakura, 2, rot_mat=_rx(90.0), n_seg=14, n_sides=8)

    # Slender glossy pink Sasumata weeding-fork wand shaft (y=2.6..24.4)
    sc.add_spline_tube(
        [(0.0, 2.6, 0.0), (0.0, 12.0, 0.0), (0.0, 24.4, 0.0)],
        [1.22, 1.24, 1.42], [1.22, 1.24, 1.42],
        mat_id=pink, part_id=3, n_rings=14, n_sides=12,
    )
    _add_grip_wraps(sc, 4.2, 8.8, 1.34, sakura, part_base=4, n_bands=4, tilt_deg=14.0)

    # Twin iconic curved pink Sasumata U-prongs sweeping from fork collar up to y=35.8
    for side in (-1.0, 1.0):
        prong_pts = [
            (0.0, 23.8, 0.0),
            (side * 4.6, 24.8, 0.0),
            (side * 7.8, 29.2, 0.0),
            (side * 7.2, 34.4, 0.0),
            (side * 5.6, 35.8, 0.0),
        ]
        sc.add_spline_tube(
            prong_pts, [1.45, 1.28, 1.22, 1.12, 0.92], [1.35, 1.18, 1.12, 1.05, 0.88],
            mat_id=pink, part_id=6, n_rings=16, n_sides=10,
        )
        # Cute glossy pink tip bead on each Sasumata prong
        sc.sculpt_ellipsoid((side * 5.4, 35.8, 0.0), (1.15, 1.15, 1.15), sakura, 7)

    # Sculpted round white Chiikawa charm head nestled snugly inside the fork cradle
    hx, hy, hz = 0.0, 27.6, 0.55
    sc.sculpt_ellipsoid((hx, hy, hz), (4.85, 4.35, 4.15), white, 8)
    # Iconic round white Chiikawa ears
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((hx + side * 3.65, hy + 3.45, hz - 0.15), (1.72, 1.82, 1.45), white, 9)
        # Rosy pink cheek blushes
        sc.sculpt_ellipsoid((hx + side * 2.72, hy - 0.72, hz + 3.65), (1.12, 0.78, 0.58), sakura, 10)
        # Crisp dark kawaii eyes (part_id=20 darkened in post_paint)
        sc.sculpt_ellipsoid((hx + side * 1.65, hy + 0.55, hz + 3.98), (0.78, 0.88, 0.58), obs, 20)
    # Cute tiny dark 'w' smile beads
    sc.sculpt_ellipsoid((hx, hy - 0.55, hz + 4.05), (0.48, 0.42, 0.40), obs, 20)
    sc.sculpt_ellipsoid((hx - 0.62, hy - 0.90, hz + 3.98), (0.42, 0.36, 0.36), obs, 20)
    sc.sculpt_ellipsoid((hx + 0.62, hy - 0.90, hz + 3.98), (0.42, 0.36, 0.36), obs, 20)

    # Pink ribbon bow tied at the fork collar + tiny glowing golden star charm
    _add_ribbon_bow(sc, (0.0, 22.0, 1.15), 1.15, sakura, pink, part_base=11)
    _add_star_finial(sc, (0.0, 19.6, 1.75), 1.55, gcore, part_id=14, n_points=4)


def _build_skin_usagi(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    cream, gold, gcore, pink, sakura, obs = (
        m["usagi_cream"], m["gold"], m["gold_core"], m["chiikawa_pink"], m["sakura_pink"], m["obsidian"],
    )
    # Glowing golden star-pommel finial at bottom (y=1.4..3.2)
    _add_star_finial(sc, (0.0, 2.2, 0.0), 1.95, gcore, part_id=1, n_points=4)
    sc.add_ring_torus((0.0, 3.6, 0.0), 1.55, 0.42, gold, 2, rot_mat=_rx(90.0), n_seg=14, n_sides=8)

    # Cream-gold Usagi turret battle-staff shaft (y=3.4..25.0)
    sc.add_spline_tube(
        [(0.0, 3.4, 0.0), (0.0, 12.0, 0.0), (0.0, 24.8, 0.0)],
        [1.30, 1.32, 1.52], [1.30, 1.32, 1.52],
        mat_id=cream, part_id=3, n_rings=14, n_sides=12,
    )
    _add_grip_wraps(sc, 4.3, 9.0, 1.44, gold, part_base=4, n_bands=5, tilt_deg=12.0)

    # Golden turret crossbar with twin glowing gold_core star-pommel tips
    sc.add_spline_tube(
        [(-6.6, 25.4, 0.0), (0.0, 25.8, 0.0), (6.6, 25.4, 0.0)],
        [0.85, 1.38, 0.85], [0.85, 1.25, 0.85],
        mat_id=gold, part_id=6, n_rings=12, n_sides=10,
    )
    for side in (-1.0, 1.0):
        _add_star_finial(sc, (side * 7.8, 25.6, 0.0), 2.05, gcore, part_id=7, n_points=4)

    # Golden medallion bezel framing sculpted cute Usagi charm face
    hx, hy, hz = 0.0, 26.2, 0.45
    sc.add_ring_torus((hx, hy, hz - 0.35), 4.85, 0.72, gold, 8, n_seg=22, n_sides=8)
    sc.sculpt_ellipsoid((hx, hy, hz), (4.55, 4.15, 3.85), cream, 9)

    # Iconic LONG upright energetic bunny ears towering cleanly to y=36.8!
    for side in (-1.0, 1.0):
        ear_pts = [
            (hx + side * 1.95, hy + 3.4, hz - 0.1),
            (hx + side * 2.55, hy + 7.2, hz - 0.15),
            (hx + side * 2.75, hy + 10.6, hz - 0.25),
        ]
        sc.add_spline_tube(
            ear_pts, [1.42, 1.48, 0.92], [1.05, 0.98, 0.72],
            mat_id=cream, part_id=10, n_rings=12, n_sides=10,
        )
        # Rosy pink inner ear stripes facing front
        inner_pts = [
            (hx + side * 1.95, hy + 4.1, hz + 0.78),
            (hx + side * 2.50, hy + 7.2, hz + 0.72),
            (hx + side * 2.65, hy + 9.6, hz + 0.45),
        ]
        sc.add_spline_tube(inner_pts, [0.92, 0.88, 0.52], [0.48, 0.46, 0.30], mat_id=pink, part_id=11, n_rings=8, n_sides=8)

        # Rosy cheeks & energetic dark eyes
        sc.sculpt_ellipsoid((hx + side * 2.65, hy - 0.65, hz + 3.45), (1.15, 0.78, 0.58), sakura, 12)
        sc.sculpt_ellipsoid((hx + side * 1.55, hy + 0.62, hz + 3.85), (0.80, 0.90, 0.58), obs, 20)
    # Mischievous Usagi nose/mouth smile
    sc.sculpt_ellipsoid((hx, hy - 0.52, hz + 4.02), (0.64, 0.48, 0.44), obs, 20)
    sc.sculpt_ellipsoid((hx, hy - 1.15, hz + 3.92), (0.90, 0.38, 0.38), obs, 20)

    # Golden ribbon bow tied beneath the charm medallion
    _add_ribbon_bow(sc, (0.0, 21.0, 1.15), 1.15, gold, cream, part_base=13)


def _build_skin_unicorn(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    pastel, gold, sakura, cyan, mcore, white = (
        m["unicorn_pastel"], m["gold"], m["sakura_pink"], m["aether_cyan"], m["magenta_core"], m["chiikawa_white"],
    )
    # Faceted magenta-core pommel jewel in a golden bezel cup
    _add_cut_gem(sc, (0.0, 1.9, 0.0), (1.65, 1.85, 1.55), mcore, 1, n_sides=6)
    sc.add_ring_torus((0.0, 3.0, 0.0), 1.48, 0.42, gold, 2, rot_mat=_rx(90.0), n_seg=14, n_sides=8)

    # Pearlescent white-pastel grip shaft (y=3.0..12.4)
    sc.sculpt_capsule((0.0, 3.0, 0.0), (0.0, 12.2, 0.0), 1.24, 1.48, white, 3)
    _add_grip_wraps(sc, 4.2, 9.0, 1.40, gold, part_base=4, n_bands=5, tilt_deg=15.0)

    # Golden star filigree hilt & winged chalice guard
    sc.add_lofted_shell(
        [(0.0, 10.6, 0.0), (0.0, 12.2, 0.0), (0.0, 13.8, 0.0)],
        lambda vt, th: (
            (1.65 + 2.35 * (vt ** 1.15)) * (1.0 + 0.16 * math.cos(th * 5.0)),
            (1.55 + 1.85 * (vt ** 1.15)) * (1.0 + 0.14 * math.cos(th * 5.0)),
        ),
        gold, part_id=6, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=18,
    )
    for side in (-1.0, 1.0):
        wing_pts = [
            (side * 2.2, 12.2, 0.0),
            (side * 5.6, 13.8, 0.0),
            (side * 7.8, 16.4, 0.0),
        ]
        sc.add_spline_tube(wing_pts, [1.05, 0.85, 0.28], [0.75, 0.58, 0.22], mat_id=gold, part_id=7, n_rings=10, n_sides=8)
    _add_star_finial(sc, (0.0, 12.5, 2.25), 1.65, gold, part_id=8, n_points=4)

    # Sweeping pastel pink & cyan unicorn mane curls hugging lower horn
    pink_mane = [
        (-2.6, 13.0, 0.8),
        (-5.2, 15.8, 1.1),
        (-3.6, 19.2, 0.6),
        (-4.8, 21.8, -0.3),
    ]
    sc.add_spline_tube(pink_mane, [1.28, 1.12, 0.82, 0.28], None, mat_id=sakura, part_id=9, n_rings=12, n_sides=9)
    cyan_mane = [
        (2.6, 13.0, -0.5),
        (5.0, 16.4, 0.8),
        (3.4, 19.6, 0.9),
        (4.4, 22.4, 0.0),
    ]
    sc.add_spline_tube(cyan_mane, [1.22, 1.08, 0.78, 0.26], None, mat_id=cyan, part_id=10, n_rings=12, n_sides=9)

    # Spiraled pearlescent-pastel Unicorn alicorn horn (pronounced helical twist & 4-ridge flutes!)
    horn_pts = [
        (0.0, 12.8, 0.0),
        (0.0, 20.0, 0.0),
        (0.0, 27.5, 0.0),
        (0.0, 34.4, 0.0),
    ]
    sc.add_spline_tube(
        horn_pts, [3.05, 2.25, 1.35, 0.48], [3.05, 2.25, 1.35, 0.48],
        mat_id=pastel, part_id=11, n_rings=24, n_sides=16,
        ridge_amp=0.22, ridge_freq=4, twist=11.0,
    )
    # Delicate helical golden inlay ribbon coiling up the unicorn horn
    helix_pts = []
    for i in range(19):
        t = i / 18.0
        yy = 13.6 + t * 19.2
        rr = 3.0 * (1.0 - 0.78 * t) + 0.15
        ang = t * math.tau * 2.2
        helix_pts.append((math.cos(ang) * rr, yy, math.sin(ang) * rr))
    sc.add_spline_tube(helix_pts, [0.40 * (1.0 - 0.5 * (i / 18.0)) for i in range(19)], None, mat_id=gold, part_id=12, n_rings=20, n_sides=6)

    # Glowing magenta_core tip star atop the alicorn wand
    _add_star_finial(sc, (0.0, 35.4, 0.0), 2.80, mcore, part_id=13, n_points=4)


# ==============================================================================
# 12..13 — CRADLED PLUSH CHARMS (Purin Beret, Hachiware)
# ==============================================================================

def _build_skin_purin(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    yel, brn, leath, sakura, obs, gold = (
        m["purin_yellow"], m["purin_beret_brown"], m["leather_warm"], m["sakura_pink"], m["obsidian"], m["gold"],
    )
    # Plump pear-shaped golden pudding-dog plush body + cheeks (y=2.2..18.4)
    sc.add_lofted_shell(
        [(0.0, 2.2, 0.0), (0.0, 7.6, 0.0), (0.0, 13.4, 0.0), (0.0, 18.4, 0.0)],
        lambda vt, th: (
            max(0.5, 8.65 * math.sin((vt ** 0.76) * math.pi * 0.96) * (1.06 - 0.16 * vt)),
            max(0.5, 7.65 * math.sin((vt ** 0.76) * math.pi * 0.96) * (1.04 - 0.14 * vt)),
        ),
        yel, part_id=1, n_rings=16, n_sides=22,
    )
    # Stubby golden front paws, seated feet & fluffy tail
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((side * 4.5, 6.4, 5.8), (1.85, 1.65, 2.15), yel, 2)
        sc.sculpt_ellipsoid((side * 4.6, 2.9, 3.8), (2.25, 1.55, 2.65), yel, 3)
    sc.sculpt_ellipsoid((0.0, 4.8, -7.2), (1.85, 1.85, 1.95), yel, 4)

    # Floppy wide golden dog ears draping jauntily outward
    for side in (-1.0, 1.0):
        ear_pts = [
            (side * 6.5, 15.6, 0.4),
            (side * 9.8, 13.4, 0.9),
            (side * 11.4, 9.6, 1.2),
            (side * 10.6, 7.4, 1.4),
        ]
        sc.add_spline_tube(
            ear_pts, [1.85, 2.35, 2.15, 1.25], [1.25, 1.35, 1.15, 0.85],
            mat_id=yel, part_id=5, n_rings=12, n_sides=10,
        )

    # Caramel neck collar + golden charm bell
    sc.add_ring_torus((0.0, 9.8, 0.2), 7.55, 0.78, leath, 6, rot_mat=_rx(90.0), n_seg=22, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 9.1, 7.85), (1.35, 1.35, 1.25), gold, 7)

    # Sculpted iconic brown artist beret perched jauntily on top with curved stem
    R_beret = _rz(-8.0) @ _rx(6.0)
    sc.add_lofted_shell(
        [(0.2, 17.6, 0.0), (0.4, 19.8, 0.0), (0.6, 21.6, 0.0)],
        lambda vt, th: (
            max(0.6, 6.95 * (0.72 + 0.36 * math.sin(vt * math.pi * 0.88)) * (1.0 - 0.55 * (vt ** 2.2))),
            max(0.6, 6.45 * (0.72 + 0.36 * math.sin(vt * math.pi * 0.88)) * (1.0 - 0.55 * (vt ** 2.2))),
        ),
        brn, part_id=8, n_rings=10, n_sides=20, rot_mat=R_beret,
    )
    sc.add_spline_tube(
        [(0.5, 21.1, 0.0), (0.7, 22.4, 0.0), (1.3, 23.5, 0.1)],
        [0.72, 0.58, 0.52], None, mat_id=brn, part_id=9, n_rings=7, n_sides=8,
    )

    # Cute dark eyes, nose/mouth beads & rosy cheeks
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((side * 2.85, 14.3, 6.85), (0.82, 0.90, 0.55), obs, 20)
        sc.sculpt_ellipsoid((side * 4.55, 12.8, 6.25), (1.28, 0.85, 0.55), sakura, 10)
    sc.sculpt_ellipsoid((0.0, 13.4, 7.45), (0.78, 0.58, 0.52), obs, 20)
    sc.sculpt_ellipsoid((-0.78, 12.6, 7.38), (0.52, 0.42, 0.42), obs, 20)
    sc.sculpt_ellipsoid((0.78, 12.6, 7.38), (0.52, 0.42, 0.42), obs, 20)


def _build_skin_hachiware(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    white, blue, sakura, obs, dsteel, silv = (
        m["chiikawa_white"], m["hachiware_blue"], m["sakura_pink"], m["obsidian"], m["dark_steel"], m["silver"],
    )
    # Chubby white plush torso + big round kawaii cat head
    sc.sculpt_ellipsoid((0.0, 6.4, 0.0), (6.55, 5.15, 5.65), white, 1)
    sc.sculpt_ellipsoid((0.0, 14.2, 0.15), (7.95, 6.85, 6.95), white, 2)

    # Signature parted blue Hachiware ("八") hair bangs draping across forehead + blue crown back
    sc.sculpt_ellipsoid((0.0, 16.5, -1.2), (7.65, 5.25, 6.25), blue, 3)
    for side in (-1.0, 1.0):
        bang_pts = [
            (0.0, 19.6, 2.8),
            (side * 2.4, 18.4, 5.8),
            (side * 5.8, 16.2, 4.9),
            (side * 7.6, 13.8, 1.8),
        ]
        sc.add_spline_tube(
            bang_pts, [1.55, 2.05, 1.85, 1.35], [1.25, 1.45, 1.35, 1.05],
            mat_id=blue, part_id=4, n_rings=12, n_sides=10,
        )

    # Pointed blue-tipped cat ears with rosy pink inner triangles
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [(side * 4.2, 18.8, 0.0), (side * 5.5, 21.4, 0.0), (side * 6.4, 23.6, 0.0)],
            [2.45, 1.55, 0.48], [1.75, 1.18, 0.42],
            mat_id=blue, part_id=5, n_rings=9, n_sides=10,
        )
        sc.add_spline_tube(
            [(side * 4.4, 19.2, 1.15), (side * 5.6, 21.6, 0.72)],
            [1.25, 0.45], [0.55, 0.25],
            mat_id=sakura, part_id=6, n_rings=6, n_sides=8,
        )

    # Cute paws with pink paw pads + curling blue-tipped cat tail
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((side * 5.4, 7.6, 3.6), (1.75, 1.65, 1.85), white, 7)
        sc.sculpt_ellipsoid((side * 5.5, 7.4, 5.15), (0.82, 0.78, 0.45), sakura, 8)
        sc.sculpt_ellipsoid((side * 3.8, 2.7, 3.4), (2.15, 1.45, 2.45), white, 7)
        sc.sculpt_ellipsoid((side * 3.9, 2.6, 5.45), (0.95, 0.75, 0.45), sakura, 8)
    sc.add_spline_tube(
        [(0.0, 4.4, -5.2), (3.8, 5.4, -7.2), (6.2, 8.6, -6.4)],
        [1.15, 0.98, 0.85], None, mat_id=blue, part_id=9, n_rings=9, n_sides=8,
    )

    # Blue camera strap slung across torso + miniature vintage camera
    strap_pts = [
        (-4.8, 10.6, 3.8),
        (-1.4, 8.4, 5.9),
        (2.4, 6.2, 6.0),
        (5.4, 7.8, 3.2),
    ]
    sc.add_spline_tube(strap_pts, 0.58, 0.45, mat_id=blue, part_id=10, n_rings=12, n_sides=7)
    sc.add_beveled_box((2.0, 6.2, 6.1), (4.0, 2.8, 2.0), 0.38, dsteel, 11, rot_mat=_ry(-12.0))
    sc.sculpt_capsule((2.0, 6.1, 6.8), (2.2, 6.1, 7.7), 0.92, 0.85, silv, 12, flat_caps=True)

    # Rosy cheeks, dark kawaii cat eyes & tiny cat smile
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((side * 4.45, 12.2, 6.25), (1.25, 0.85, 0.58), sakura, 13)
        sc.sculpt_ellipsoid((side * 2.65, 13.6, 7.05), (0.88, 0.98, 0.60), obs, 20)
    sc.sculpt_ellipsoid((0.0, 12.7, 7.25), (0.58, 0.44, 0.44), obs, 20)
    sc.sculpt_ellipsoid((-0.72, 12.1, 7.15), (0.50, 0.38, 0.38), obs, 20)
    sc.sculpt_ellipsoid((0.72, 12.1, 7.15), (0.50, 0.38, 0.38), obs, 20)


# ==============================================================================
# 14..19 — CRAFTING STATIONS, MASONRY, POTION, BOSS IDOL & GALLERY FRAME
# ==============================================================================

def _build_item_workbench(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    oak, mah, birch, iron, dsteel, silv = (
        m["oak_wood"], m["mahogany"], m["birch_wood"], m["iron"], m["dark_steel"], m["silver"],
    )
    # Clinker 3-plank wooden tabletop (y=13.4..16.2)
    for idx, pz in enumerate((-4.6, 0.0, 4.6)):
        sc.add_beveled_box(
            (0.0, 14.8, pz), (25.6, 2.6, 4.3), 0.48,
            oak if idx != 1 else birch, part_id=1 + idx, relief=RELIEF_WOOD_PLANKS,
        )
    # Mahogany front & rear apron skirt beams under tabletop
    sc.add_beveled_box((0.0, 12.5, 5.4), (22.4, 2.2, 1.5), 0.32, mah, 4, relief=RELIEF_BARK)
    sc.add_beveled_box((0.0, 12.5, -5.4), (22.4, 2.2, 1.5), 0.32, mah, 4, relief=RELIEF_BARK)

    # Sturdy mortised trestle legs + splayed floor shoes
    for idx, sx in enumerate((-1.0, 1.0)):
        lx = sx * 9.4
        # Front & rear leg posts
        for sz in (-4.4, 4.4):
            sc.add_beveled_box((lx, 7.6, sz), (2.6, 11.4, 2.4), 0.38, oak, 5 + idx, relief=RELIEF_BARK)
        # Heavy bottom trestle foot-shoe
        sc.add_beveled_box((lx, 2.6, 0.0), (3.4, 2.2, 13.4), 0.45, mah, 7 + idx, relief=RELIEF_BARK)
        # Upper leg rail
        sc.add_beveled_box((lx, 12.2, 0.0), (2.4, 2.0, 11.4), 0.35, mah, 7 + idx)

    # Lower mortised cross-stretcher beam + dark iron tenon wedges
    sc.add_beveled_box((0.0, 5.4, 0.0), (22.6, 2.2, 2.4), 0.38, mah, 9, relief=RELIEF_WOOD_PLANKS)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 11.2, 5.4, 0.0), (1.1, 3.0, 1.4), 0.22, dsteel, 10)

    # Heavy front-left carpenter bench vise jaw + threaded iron lead screw & T-handle bar
    sc.add_beveled_box((-6.4, 12.8, 7.4), (5.8, 3.4, 1.8), 0.42, mah, 11)
    sc.sculpt_capsule((-6.4, 12.6, 6.8), (-6.4, 12.6, 9.6), 0.72, 0.72, dsteel, 12, flat_caps=True)
    sc.sculpt_capsule((-9.6, 12.6, 9.3), (-3.2, 12.6, 9.3), 0.45, 0.45, iron, 13)
    for vx in (-9.7, -3.1):
        sc.sculpt_ellipsoid((vx, 12.6, 9.3), (0.78, 0.78, 0.78), iron, 13)

    # Miniature wooden carpenter's mallet resting diagonally atop left-center
    R_mal = _ry(24.0)
    sc.sculpt_capsule((-7.8, 17.0, 2.2), (-2.4, 17.6, -1.6), 0.65, 0.72, birch, 14)
    sc.add_beveled_box((-3.0, 18.2, -1.2), (4.8, 2.9, 2.8), 0.52, mah, 15, rot_mat=R_mal, relief=RELIEF_BARK)

    # Miniature iron carpenter's hand-saw resting atop right-center
    R_saw = _ry(-18.0)
    sc.add_beveled_box((4.4, 16.7, 0.2), (8.2, 0.75, 2.8), 0.16, silv, 16, rot_mat=R_saw)
    sc.add_beveled_box((9.2, 17.5, -1.2), (2.8, 2.2, 2.2), 0.42, mah, 17, rot_mat=R_saw)
    # Iron bench-dog pegs protruding from tabletop
    for dx in (-10.4, 10.6):
        sc.sculpt_capsule((dx, 16.0, 4.4), (dx, 17.2, 4.4), 0.48, 0.48, iron, 18, flat_caps=True)


def _build_item_furnace(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    stone, gran, dsteel, iron, f_org, f_core = (
        m["stone_grey"], m["granite_slate"], m["dark_steel"], m["iron"], m["flame_orange"], m["flame_core"],
    )
    # Stepped beveled granite hearth plinth
    sc.add_beveled_box((0.0, 2.9, 0.0), (22.4, 2.8, 19.6), 0.68, gran, 1, relief=RELIEF_VORONOI_BASALT)

    # Domed stone-and-iron blacksmith forge furnace body
    sc.add_lofted_shell(
        [(0.0, 4.0, 0.0), (0.0, 9.6, 0.0), (0.0, 15.2, 0.0), (0.0, 18.6, 0.0)],
        lambda vt, th: (
            (10.6 - 5.2 * (vt ** 1.65)) * (1.0 + 0.05 * math.cos(th * 6.0)),
            (9.4 - 4.6 * (vt ** 1.65)) * (1.0 + 0.05 * math.cos(th * 6.0)),
        ),
        stone, part_id=2, relief=RELIEF_VORONOI_BASALT, n_rings=14, n_sides=20,
    )
    # Tapered stone chimney flue on top + flared iron smoke collar
    sc.add_lofted_shell(
        [(0.0, 17.6, -0.4), (0.0, 20.8, -0.4), (0.0, 23.6, -0.4)],
        lambda vt, th: (4.6 - 0.85 * vt, 4.2 - 0.75 * vt),
        gran, part_id=3, relief=RELIEF_VORONOI_BASALT, n_rings=8, n_sides=14,
    )
    sc.add_ring_torus((0.0, 23.4, -0.4), 4.05, 0.78, dsteel, 4, rot_mat=_rx(90.0), n_seg=18, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 23.6, -0.4), (3.1, 0.65, 2.9), dsteel, 5)

    # Riveted wrought-iron tension banding straps + side iron lifting lug
    sc.add_ring_torus((0.0, 13.8, 0.0), 8.25, 0.68, dsteel, 6, rot_mat=_rx(90.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 17.2, 0.0), 6.05, 0.62, dsteel, 7, rot_mat=_rx(90.0), n_seg=20, n_sides=8)
    for i in range(6):
        ang = math.radians(30.0 + i * 60.0)
        sc.sculpt_ellipsoid((math.cos(ang) * 8.65, 13.8, math.sin(ang) * 8.15), (0.55, 0.55, 0.55), iron, 8)
    # Side iron lifting lug ring on right flank
    sc.add_ring_torus((10.6, 10.6, 0.0), 1.85, 0.52, iron, 9, rot_mat=_ry(90.0), n_seg=14, n_sides=7)

    # Arched stone fire-mouth frame on front (+Z) + protruding hearth sill
    arch_pts = []
    for i in range(11):
        t = i / 10.0
        ang = math.radians(t * 180.0)
        arch_pts.append((math.cos(ang) * 5.7, 5.4 + math.sin(ang) * 6.8, 8.2))
    sc.add_spline_tube(arch_pts, 1.42, 1.52, mat_id=gran, part_id=10, relief=RELIEF_VORONOI_BASALT, n_rings=14, n_sides=8)
    sc.add_beveled_box((0.0, 4.9, 8.7), (13.0, 1.6, 3.8), 0.38, stone, 11, relief=RELIEF_VORONOI_BASALT)

    # Glowing molten magma coals & leaping hearth flame inside the arched fire-mouth
    sc.sculpt_ellipsoid((0.0, 8.2, 8.2), (4.6, 3.9, 1.9), f_org, 12, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((0.0, 7.6, 8.8), (3.6, 2.4, 1.6), f_core, 13)
    for cx, cy, r_c, mc in ((-2.3, 6.7, 1.25, f_core), (2.2, 6.6, 1.30, f_org), (0.0, 9.6, 1.75, f_core)):
        sc.sculpt_ellipsoid((cx, cy, 8.9), (r_c, r_c * 1.18, 1.15), mc, 14)
    # Twin flanking wrought-iron hearth grate bars framing the glowing core
    for gx in (-2.5, 2.5):
        sc.sculpt_capsule((gx, 5.4, 9.5), (gx, 8.8, 9.5), 0.34, 0.34, dsteel, 15)


def _build_item_brick(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    terra, mah, stone, gran, cop = (
        m["terracotta_brick"], m["mahogany"], m["stone_grey"], m["granite_slate"], m["copper"],
    )
    # Recessed stone mortar beds separating all 3 brick courses
    sc.add_beveled_box((0.0, 2.3, 0.0), (23.4, 1.4, 14.4), 0.32, gran, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 8.2, 0.0), (22.6, 1.3, 13.6), 0.30, stone, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-1.0, 14.2, 0.0), (17.2, 1.2, 12.2), 0.28, stone, 3, relief=RELIEF_VORONOI_BASALT)

    # Course 1 (bottom, y=2.6..8.0): twin staggered beveled masonry bricks
    sc.add_beveled_box((-6.2, 5.3, 0.2), (11.8, 5.2, 13.2), 0.78, terra, 4, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((6.2, 5.3, -0.2), (11.8, 5.2, 13.2), 0.78, mah, 5, relief=RELIEF_VORONOI_BASALT)

    # Course 2 (middle, y=8.6..14.0): classic running bond (broad center stretcher + twin end headers)
    sc.add_beveled_box((-0.6, 11.3, 0.3), (12.2, 5.2, 13.0), 0.78, terra, 6, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((8.8, 11.3, -0.3), (6.4, 5.2, 12.4), 0.72, terra, 7, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-9.2, 11.3, -0.2), (5.6, 5.2, 12.2), 0.72, mah, 8, relief=RELIEF_VORONOI_BASALT)

    # Course 3 (top stepped iconic hero brick slightly angled + companion half-brick)
    R_top = _ry(7.0)
    sc.add_beveled_box((-2.2, 17.3, 0.6), (12.4, 5.2, 11.6), 0.80, terra, 9, rot_mat=R_top, relief=RELIEF_VORONOI_BASALT)
    # Recessed terracotta brick frog-indent plateau on top face
    sc.add_beveled_box((-2.2, 19.9, 0.6), (7.6, 0.75, 5.8), 0.25, cop, 10, rot_mat=R_top, top_scale=0.84)
    sc.add_beveled_box((6.6, 16.9, -1.8), (6.2, 4.6, 8.6), 0.68, mah, 11, relief=RELIEF_VORONOI_BASALT)


def _build_item_potion_heal(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    glass, crim, core, gold, cork, ruby = (
        m["glass_ice"], m["potion_crimson"], m["crimson_core"], m["gold"], m["oak_wood"], m["blood_ruby"],
    )
    # Heart-bellied blown-glass healing flask using `add_potion_vessel(..., shape="heart")`
    # Generous ruby-crimson elixir fill (0.76) with curved blown-glass shoulder & gold neck ring
    sc.add_potion_vessel(
        (0.0, 2.0, 0.0), height=20.8, body_rx=9.2, neck_rx=2.95, liquid_fill=0.76,
        mat_glass=glass, mat_liquid=crim, mat_cork=cork, mat_rim=gold,
        part_base=1, shape="heart",
    )
    # Twin plump upper ruby heart-lobes accentuating the iconic heart-flask silhouette
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((side * 4.0, 11.4, 0.0), (5.3, 4.9, 4.5), crim, 5, relief=RELIEF_GEL_CAUSTIC)
    # Glowing crimson_core inner heart radiance gleaming visibly inside the ruby elixir
    for sz in (-1.0, 1.0):
        sc.sculpt_ellipsoid((-1.5, 10.6, sz * 4.8), (2.4, 2.3, 1.65), core, 6)
        sc.sculpt_ellipsoid((1.5, 10.6, sz * 4.8), (2.4, 2.3, 1.65), core, 6)
        sc.sculpt_ellipsoid((0.0, 8.6, sz * 4.9), (2.5, 2.2, 1.65), core, 6)

    # Flared gold filigree shoulder straps hugging the heart curve
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [(side * 3.1, 18.8, 0.0), (side * 8.6, 14.4, 0.0), (side * 9.0, 9.4, 0.0)],
            [0.62, 0.68, 0.45], None, mat_id=gold, part_id=9, n_rings=10, n_sides=7,
        )

    # Tiny sculpted golden healing Cross Seal medallion on front & back belly
    for sz in (-1.0, 1.0):
        sc.add_beveled_box((0.0, 9.6, sz * 6.4), (1.65, 4.4, 1.15), 0.25, gold, 10)
        sc.add_beveled_box((0.0, 9.6, sz * 6.4), (4.4, 1.65, 1.15), 0.25, gold, 10)
        _add_cut_gem(sc, (0.0, 9.6, sz * 6.95), (0.92, 0.92, 0.65), ruby, 11, n_sides=6)


def _build_item_boss_idol(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    obs, gold, crim, core, bone, ruby = (
        m["obsidian"], m["gold"], m["crimson_metal"], m["crimson_core"], m["skull_cream"], m["blood_ruby"],
    )
    # Stepped golden-trimmed sacrificial rune plinth (y=1.6..6.6)
    sc.add_beveled_box((0.0, 3.0, 0.0), (18.8, 2.8, 13.6), 0.65, obs, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 5.4, 0.0), (14.4, 2.4, 10.6), 0.55, obs, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 4.3, 0.0), (15.4, 0.85, 11.4), 0.25, gold, 3)
    sc.add_beveled_box((0.0, 6.6, 0.0), (12.8, 0.90, 9.6), 0.25, gold, 3)
    # 3 blazing sacrificial crimson rune bars etched across front altar plinth
    for rx in (-4.4, 0.0, 4.4):
        sc.sculpt_capsule((rx, 2.4, 6.85), (rx, 3.7, 6.85), 0.48, 0.48, core, 4, flat_caps=True)

    # Carved obsidian Malakor demonic skull-totem cranium & jaw (y=6.8..18.0)
    sc.add_lofted_shell(
        [(0.0, 7.0, 0.0), (0.0, 11.6, 0.2), (0.0, 15.6, 0.0), (0.0, 18.2, -0.2)],
        lambda vt, th: (
            (4.8 + 2.35 * math.sin(vt * math.pi * 0.92)) * (1.0 + 0.12 * math.cos(th * 2.0)),
            (4.5 + 1.85 * math.sin(vt * math.pi * 0.92)) * (1.0 + 0.14 * max(0.0, math.sin(th))),
        ),
        obs, part_id=5, relief=RELIEF_VORONOI_BASALT, n_rings=14, n_sides=18,
    )
    # Carved ivory-bone brow ridge, nasal bridge & grim clenched fangs
    sc.add_spline_tube(
        [(-4.6, 14.6, 4.8), (0.0, 13.6, 5.9), (4.6, 14.6, 4.8)],
        [1.05, 1.25, 1.05], [0.95, 1.05, 0.95], mat_id=bone, part_id=6, n_rings=10, n_sides=8,
    )
    for fx in (-2.4, -0.9, 0.9, 2.4):
        sc.add_crystal_prism((fx, 9.6, 5.4), (0.0, -1.0, 0.12), 2.1, 0.65, bone, 7, n_sides=4, tip_frac=0.65)

    # Blazing crimson_core demonic eyes recessed cleanly beneath the brow
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid(
            (side * 2.55, 12.8, 6.25), (1.58, 1.05, 0.85),
            core, 8, local_rot=_rz(-side * 16.0),
        )

    # Demonic golden crown perched on skull + forehead blood-ruby diadem
    sc.add_ring_torus((0.0, 17.4, 0.0), 5.65, 0.82, gold, 9, rot_mat=_rx(90.0), n_seg=20, n_sides=8)
    for ci, (ang_deg, h_sp) in enumerate(((90.0, 4.8), (42.0, 3.6), (138.0, 3.6), (0.0, 3.0), (180.0, 3.0))):
        a = math.radians(ang_deg)
        sc.add_crystal_prism(
            (math.cos(a) * 5.2, 17.6, math.sin(a) * 4.8),
            (math.cos(a) * 0.25, 1.0, math.sin(a) * 0.18),
            h_sp, 1.05, gold, 10, n_sides=4, tip_frac=0.62,
        )
    _add_cut_gem(sc, (0.0, 17.6, 5.6), (1.45, 1.75, 0.95), ruby, 11, n_sides=6)

    # Massive swept crimson-tipped ram horns arching outward & soaring upward
    for side in (-1.0, 1.0):
        horn_pts = [
            (side * 4.8, 15.6, -0.2),
            (side * 9.8, 15.2, -0.8),
            (side * 12.8, 18.2, 0.4),
            (side * 11.4, 23.0, 1.4),
        ]
        sc.add_spline_tube(
            horn_pts, [2.15, 1.65, 1.15, 0.32], [2.05, 1.55, 1.05, 0.30],
            mat_id=obs, part_id=12, relief=RELIEF_BONE_VEIN, n_rings=14, n_sides=10,
            ridge_amp=0.14, ridge_freq=5,
        )
        # Crimson-forged glowing horn tip caps
        sc.add_crystal_prism(
            (side * 12.2, 19.6, 0.7), (-side * 0.28, 0.94, 0.20),
            4.2, 1.02, crim, 13, n_sides=6, tip_frac=0.65,
        )
        sc.sculpt_ellipsoid((side * 11.4, 22.8, 1.35), (0.62, 0.72, 0.62), core, 14)


def _build_item_banner_frame(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    gold, brass, velvet, emr, leaf, gcore, crim = (
        m["gold"], m["brass"], m["royal_velvet"], m["emerald"], m["forest_leaf"], m["gold_core"], m["crimson_metal"],
    )
    cy = 12.6
    # Rich crimson-velvet recessed gallery canvas backing board
    sc.add_beveled_box((0.0, cy, -0.4), (20.6, 16.0, 2.4), 0.35, velvet, 1, relief=RELIEF_BROCADE)
    # Recessed crimson-velvet inner tapestry field behind diorama relief
    sc.add_beveled_box((0.0, cy + 0.4, 0.85), (17.4, 12.6, 0.8), 0.20, crim, 2, relief=RELIEF_BROCADE)

    # 4 ornate beveled outer gold molding rails forming deep mitered gallery frame
    sc.add_beveled_box((0.0, cy + 8.6, 0.6), (24.6, 2.6, 3.6), 0.55, gold, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, cy - 8.6, 0.6), (24.6, 2.6, 3.6), 0.55, gold, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-11.2, cy, 0.6), (2.6, 18.6, 3.6), 0.55, gold, 5, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((11.2, cy, 0.6), (2.6, 18.6, 3.6), 0.55, gold, 6, relief=RELIEF_FLUTED_ARMOR)

    # Inner stepped brass fillet liner
    sc.add_beveled_box((0.0, cy + 7.1, 1.1), (19.6, 0.95, 1.6), 0.20, brass, 7)
    sc.add_beveled_box((0.0, cy - 7.1, 1.1), (19.6, 0.95, 1.6), 0.20, brass, 7)
    sc.add_beveled_box((-9.4, cy, 1.1), (0.95, 14.8, 1.6), 0.20, brass, 7)
    sc.add_beveled_box((9.4, cy, 1.1), (0.95, 14.8, 1.6), 0.20, brass, 7)

    # 4 carved corner acanthus medallions + regal top crown crest
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            sc.sculpt_ellipsoid((sx * 11.3, cy + sy * 8.6, 2.1), (2.15, 2.15, 1.15), brass, 8)
            _add_cut_gem(sc, (sx * 11.3, cy + sy * 8.6, 2.75), (1.05, 1.05, 0.65), gold, 9, n_sides=6)
    _add_cut_gem(sc, (0.0, cy + 10.6, 1.2), (2.25, 1.95, 1.15), gold, 10, n_sides=6)

    # Miniature 3D sculpted diorama relief inside the canvas: golden sun + emerald mountain range!
    sc.sculpt_ellipsoid((4.6, cy + 3.6, 1.65), (2.15, 2.15, 0.95), gcore, 11)
    for i in range(6):
        ang = i * math.tau / 6.0
        sc.sculpt_capsule(
            (4.6 + math.cos(ang) * 2.1, cy + 3.6 + math.sin(ang) * 2.1, 1.55),
            (4.6 + math.cos(ang) * 3.1, cy + 3.6 + math.sin(ang) * 3.1, 1.45),
            0.34, 0.18, gold, 12,
        )
    # Sculpted twin emerald & forest-leaf mountain peaks rising across lower canvas
    sc.add_crystal_prism((-3.6, cy - 6.6, 1.55), (0.0, 1.0, 0.0), 10.2, 4.8, emr, 13, n_sides=4, tip_frac=0.82, taper=0.88)
    sc.add_crystal_prism((3.2, cy - 6.6, 1.75), (0.0, 1.0, 0.0), 7.8, 4.4, leaf, 14, n_sides=4, tip_frac=0.82, taper=0.88)
    sc.add_beveled_box((0.0, cy - 5.6, 1.85), (17.2, 2.2, 1.6), 0.35, leaf, 15)


# ==============================================================================
# 20..21 — COURAGE EGGPLANT CHARM & TERRAPRISMA SUMMON SWORD
# ==============================================================================

def _build_skin_courage_eggplant(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    egg, calyx, leaf, pink, sakura, obs, white = (
        m["eggplant_purple"], m["calyx_green"], m["forest_leaf"],
        m["chiikawa_pink"], m["sakura_pink"], m["obsidian"], m["chiikawa_white"],
    )
    # Glossy curved purple eggplant mascot body (plump pear belly tapering up a graceful curve)
    egg_spine = [
        (1.4, 2.2, 0.0),
        (0.6, 7.2, 0.2),
        (-0.8, 13.0, 0.1),
        (-1.6, 18.6, 0.0),
    ]
    sc.add_lofted_shell(
        egg_spine,
        lambda vt, th: (
            max(0.6, 8.35 * math.sin((vt ** 0.65) * math.pi * 0.88) * (1.10 - 0.56 * (vt ** 1.15))),
            max(0.6, 7.95 * math.sin((vt ** 0.65) * math.pi * 0.88) * (1.08 - 0.54 * (vt ** 1.15))),
        ),
        egg, part_id=1, n_rings=18, n_sides=22,
    )

    # Sculpted 5-sepal green leafy calyx crown + curved organic stem
    sc.sculpt_ellipsoid((-1.5, 18.6, 0.0), (4.65, 2.25, 4.45), calyx, 2)
    for i in range(5):
        ang = math.radians(18.0 + i * 72.0)
        ca, sa = math.cos(ang), math.sin(ang)
        sep_pts = [
            (-1.5 + ca * 2.2, 19.0, sa * 2.2),
            (-1.5 + ca * 4.9, 17.6, sa * 4.7),
            (-1.3 + ca * 6.0, 14.8, sa * 5.7),
        ]
        sc.add_spline_tube(
            sep_pts, [1.55, 1.35, 0.34], [0.85, 0.68, 0.24],
            mat_id=calyx if i % 2 == 0 else leaf, part_id=3 + (i % 2), n_rings=9, n_sides=8,
        )
    # Curved green stem rising jauntily from calyx crown
    sc.add_spline_tube(
        [(-1.5, 19.6, 0.0), (-0.8, 22.2, 0.0), (1.4, 24.0, 0.2)],
        [1.42, 1.05, 0.78], None, mat_id=leaf, part_id=5, relief=RELIEF_BARK, n_rings=10, n_sides=9,
    )

    # Cute pink cowardly-dog snout/ears badge sculpted proudly on the front belly!
    bx, by, bz = 0.4, 9.6, 7.25
    # Pink round badge face + plump protruding snout
    sc.sculpt_ellipsoid((bx, by, bz), (4.25, 3.65, 1.65), pink, 6)
    sc.sculpt_ellipsoid((bx, by - 0.95, bz + 1.15), (2.45, 1.65, 1.25), sakura, 7)
    # Cute dark button nose & startled smile
    sc.sculpt_ellipsoid((bx, by - 0.55, bz + 2.25), (0.88, 0.68, 0.62), obs, 20)
    # Wide expressive white cartoon eyes + startled dark pupils
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((bx + side * 1.45, by + 1.05, bz + 1.35), (1.18, 1.32, 0.75), white, 8)
        sc.sculpt_ellipsoid((bx + side * 1.45, by + 1.05, bz + 1.98), (0.58, 0.62, 0.42), obs, 20)
        # Floppy expressive dark-tipped cowardly dog ears popping out beside the badge
        ear_pts = [
            (bx + side * 3.5, by + 2.2, bz - 0.2),
            (bx + side * 5.6, by + 3.4, bz - 0.4),
            (bx + side * 6.4, by + 1.6, bz - 0.8),
        ]
        sc.add_spline_tube(ear_pts, [0.95, 1.05, 0.55], [0.65, 0.72, 0.42], mat_id=obs, part_id=9, n_rings=8, n_sides=8)


def _build_summon_terraprisma(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    gold, solar, cyan, ccore, mcore, gcore, ivory = (
        m["gold"], m["solar_gold"], m["aether_cyan"],
        m["cyan_core"], m["magenta_core"], m["gold_core"], m["paladin_ivory"],
    )
    # Ornate golden pommel finial with glowing gold_core prism drop
    _add_cut_gem(sc, (0.0, 2.0, 0.0), (1.75, 2.05, 1.55), gcore, 1, n_sides=6)
    sc.add_ring_torus((0.0, 3.3, 0.0), 1.55, 0.42, gold, 2, rot_mat=_rx(90.0), n_seg=14, n_sides=8)

    # Regal ivory-and-gold fluted grip (gripped cleanly at y=6.0)
    sc.sculpt_capsule((0.0, 3.4, 0.0), (0.0, 9.8, 0.0), 1.18, 1.32, ivory, 3)
    _add_grip_wraps(sc, 4.2, 8.9, 1.34, gold, part_base=4, n_bands=5, tilt_deg=15.0)

    # Radiant golden winged lotus crossguard
    sc.add_lofted_shell(
        [(0.0, 9.6, 0.0), (0.0, 11.4, 0.0), (0.0, 13.0, 0.0)],
        lambda vt, th: (
            (1.9 + 2.8 * math.sin(vt * math.pi * 0.85)) * (1.0 + 0.14 * math.cos(th * 4.0)),
            1.65 + 0.85 * math.sin(vt * math.pi),
        ),
        gold, part_id=6, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=16,
    )
    # Central blazing magenta_core faceted lotus heart gem (front & back)
    for sz in (-1.0, 1.0):
        _add_cut_gem(sc, (0.0, 11.4, sz * 1.65), (1.65, 2.15, 1.05), mcore, 7, n_sides=6)

    # Twin sculpted miniature golden feathered wings flaring out from crossguard!
    for idx, side in enumerate((-1.0, 1.0)):
        sc.add_feathered_wing(
            root=(side * 2.2, 11.2, 0.0),
            shoulder=(side * 6.2, 13.6, -0.2),
            tip=(side * 10.6, 15.6, -0.8),
            side=side,
            mat_covert=gold, mat_primary=solar, mat_tip=gcore,
            part_base=8 + idx * 7,
            spread=0.92, flap_z=0.0, n_feathers=5,
            feather_len=5.2, feather_width=1.35,
            down_vec=(side * 0.25, -0.88, -0.15),
        )

    # Wide faceted rainbow-cyan crystalline diamond blade (y=11.6..37.4)
    _add_faceted_diamond_blade(sc, 11.6, 37.4, max_width=4.45, thickness=1.55, mat_id=cyan, part_id=22)

    # Radiant prismatic tri-rib crystal core proud on both faces (cyan_core center + magenta_core left + gold_core right!)
    for sz in (-1.0, 1.0):
        sc.add_spline_tube(
            [(0.0, 12.8, sz * 1.18), (0.0, 24.0, sz * 0.92), (0.0, 34.8, sz * 0.48)],
            [0.82, 0.68, 0.26], [1.18, 0.96, 0.36],
            mat_id=ccore, part_id=23, n_rings=12, n_sides=6,
        )
        sc.add_spline_tube(
            [(-1.95, 14.4, sz * 0.86), (-2.10, 21.8, sz * 0.72), (-1.15, 29.2, sz * 0.42)],
            [0.64, 0.56, 0.22], [0.82, 0.72, 0.28],
            mat_id=mcore, part_id=24, n_rings=10, n_sides=6,
        )
        sc.add_spline_tube(
            [(1.95, 14.4, sz * 0.86), (2.10, 21.8, sz * 0.72), (1.15, 29.2, sz * 0.42)],
            [0.64, 0.56, 0.22], [0.82, 0.72, 0.28],
            mat_id=gcore, part_id=25, n_rings=10, n_sides=6,
        )

    # Twin floating ethereal side-shards hovering beside the blade
    sc.add_crystal_prism((-8.4, 21.8, 0.4), (0.14, 0.99, 0.0), 7.6, 1.18, mcore, 26, n_sides=4, tip_frac=0.48, taper=0.80)
    sc.add_crystal_prism((-8.4, 22.0, 0.4), (-0.14, -0.99, 0.0), 3.2, 1.05, cyan, 26, n_sides=4, tip_frac=0.80, taper=0.75)
    sc.add_crystal_prism((8.4, 21.8, -0.4), (-0.14, 0.99, 0.0), 7.6, 1.18, gcore, 27, n_sides=4, tip_frac=0.48, taper=0.80)
    sc.add_crystal_prism((8.4, 22.0, -0.4), (0.14, -0.99, 0.0), 3.2, 1.05, ccore, 27, n_sides=4, tip_frac=0.80, taper=0.75)


# ==============================================================================
# 22..23 — STANDALONE 32x32 LEGACY BLOCK ICONS (Dirt, Platform)
# ==============================================================================

def _build_item_dirt(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    oak, lwarm, ldark, leaf, emr, stone = (
        m["oak_wood"], m["leather_warm"], m["leather_dark"], m["forest_leaf"], m["emerald"], m["stone_grey"],
    )
    # Rich brown chamfered soil block base (RELIEF_VORONOI_BASALT earthen texture)
    sc.add_beveled_box((0.0, 9.6, 0.0), (18.4, 13.8, 18.4), 1.65, oak, 1, relief=RELIEF_VORONOI_BASALT)
    # Organic layered subsoil clods bulging naturally along base & corners
    clods = [
        (-6.8, 6.2, 7.6, 3.6, 2.8, 2.4, lwarm, 2),
        (5.4, 5.2, 8.2, 4.0, 2.6, 2.2, ldark, 3),
        (7.8, 9.4, -4.2, 2.6, 3.2, 3.6, lwarm, 2),
        (-7.4, 10.6, -5.8, 2.8, 2.8, 3.2, ldark, 3),
    ]
    for cx, cy, cz, rx, ry, rz, mc, pid in clods:
        sc.sculpt_ellipsoid((cx, cy, cz), (rx, ry, rz), mc, pid, relief=RELIEF_VORONOI_BASALT)

    # Studded tiny grey pebbles embedded in the soil faces
    pebbles = [
        (-4.6, 9.8, 9.2, 1.35, 1.05, 0.95),
        (3.8, 7.2, 9.1, 1.55, 1.15, 0.95),
        (0.4, 12.2, 9.3, 1.05, 0.85, 0.78),
        (9.2, 8.4, 3.4, 0.95, 1.15, 1.35),
        (9.1, 12.4, -2.6, 0.90, 0.95, 1.15),
        (-9.1, 7.6, 2.8, 0.95, 1.05, 1.25),
    ]
    for px, py, pz, rx, ry, rz in pebbles:
        _add_cut_gem(sc, (px, py, pz), (rx, ry, rz), stone, 4, n_sides=6)

    # Layered chamfered grassy turf sod cap overhanging the soil top
    sc.add_beveled_box((0.0, 17.6, 0.0), (19.6, 4.4, 19.6), 1.25, leaf, 5, relief=RELIEF_VORONOI_BASALT)
    # Scalloped overhanging grass sod fringes draping over front & right rims
    overhangs = [
        (-6.2, 15.0, 9.4, 3.2, 2.2, 1.4, leaf),
        (-0.8, 14.5, 9.6, 3.5, 2.6, 1.4, emr),
        (5.4, 15.1, 9.4, 3.3, 2.1, 1.4, leaf),
        (9.5, 14.8, 4.8, 1.4, 2.3, 3.2, leaf),
        (9.5, 14.5, -1.2, 1.4, 2.6, 3.4, emr),
        (9.4, 15.2, -6.2, 1.4, 2.0, 2.8, leaf),
        (-9.4, 14.9, 3.8, 1.4, 2.2, 3.2, emr),
    ]
    for ox, oy, oz, rx, ry, rz, mc in overhangs:
        sc.sculpt_ellipsoid((ox, oy, oz), (rx, ry, rz), mc, 6)

    # 5 lively sculpted grass-blade tufts sprouting atop the turf
    tufts = [
        ((-5.2, 19.6, 3.6), (-0.25, 0.96, 0.10), 3.4, leaf),
        ((-3.6, 19.6, 4.0), (0.18, 0.98, 0.08), 2.8, emr),
        ((1.8, 19.7, -2.4), (-0.12, 0.99, -0.10), 3.8, leaf),
        ((3.4, 19.6, -1.8), (0.30, 0.95, 0.08), 3.0, emr),
        ((5.6, 19.6, 4.4), (0.22, 0.97, 0.14), 3.1, leaf),
    ]
    for p0, dvec, slen, mc in tufts:
        sc.add_crystal_prism(p0, dvec, slen, 0.85, mc, 7, n_sides=4, tip_frac=0.78, taper=0.72)


def _build_item_platform(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    oak, mah, birch, dsteel, iron = (
        m["oak_wood"], m["mahogany"], m["birch_wood"], m["dark_steel"], m["iron"],
    )
    # 3 beveled carpenter deck planks side-by-side (RELIEF_WOOD_PLANKS)
    for idx, (pz, mat_p) in enumerate(((-4.2, oak), (0.0, birch), (4.2, oak))):
        sc.add_beveled_box(
            (0.0, 15.8, pz), (25.6, 2.4, 3.7), 0.45,
            mat_p, part_id=1 + idx, relief=RELIEF_WOOD_PLANKS,
        )

    # Twin longitudinal mahogany underside deck stringers
    for sz in (-3.6, 3.6):
        sc.add_beveled_box((0.0, 13.5, sz), (23.6, 2.0, 2.1), 0.34, mah, 4, relief=RELIEF_BARK)

    # Sturdy diagonal underside knee-brackets & vertical wall-cleat posts
    for idx, side in enumerate((-1.0, 1.0)):
        # Vertical outer cleat post
        sc.add_beveled_box((side * 10.6, 9.6, 0.0), (2.4, 6.4, 9.6), 0.40, mah, 5 + idx, relief=RELIEF_BARK)
        # Twin angled diagonal knee struts supporting the bridge deck
        for sz in (-3.2, 3.2):
            sc.add_spline_tube(
                [(side * 9.8, 7.6, sz), (side * 7.6, 10.4, sz), (side * 5.2, 13.2, sz)],
                [1.15, 1.15, 1.15], [1.05, 1.05, 1.05],
                mat_id=oak, part_id=7 + idx, relief=RELIEF_BARK, n_rings=8, n_sides=8,
            )

    # Riveted dark-iron end wrap-brackets clamping both deck ends + protruding iron bolt heads
    for idx, side in enumerate((-1.0, 1.0)):
        bx = side * 12.2
        sc.add_beveled_box((bx, 15.4, 0.0), (2.4, 3.6, 12.6), 0.42, dsteel, 9 + idx, relief=RELIEF_FLUTED_ARMOR)
        for rz in (-4.2, 0.0, 4.2):
            # Top plank bolt heads
            sc.sculpt_ellipsoid((bx, 17.35, rz), (0.62, 0.45, 0.62), iron, 11)
            # Outer end-cap rivet studs
            sc.sculpt_ellipsoid((bx + side * 1.25, 15.4, rz), (0.42, 0.62, 0.62), iron, 11)
        # Front-face bracket corner bolt
        sc.sculpt_ellipsoid((bx, 15.4, 6.35), (0.58, 0.58, 0.42), iron, 11)


# ==============================================================================
# SPEC REGISTRY (EXACTLY 23 ITEMS)
# ==============================================================================

def get_specs() -> list[dict[str, Any]]:
    """Return all 23 Base Arsenal, Skin Charm, Crafting Station & Legacy Block item specs."""
    glint_cop_i, glint_cop_h = _make_post_detail(glint_parts=(10, 11, 13))
    glint_iron_i, glint_iron_h = _make_post_detail(glint_parts=(11, 13, 14))
    glint_aeth_i, glint_aeth_h = _make_post_detail(glint_parts=(14, 16), sparkle_parts=((9, (228, 255, 255)), (17, (220, 255, 255))))
    glint_exp_i, glint_exp_h = _make_post_detail(glint_parts=(10, 7))
    glint_rune_i, glint_rune_h = _make_post_detail(glint_parts=(9, 10), sparkle_parts=((12, (224, 255, 255)),))
    glint_bm_i, glint_bm_h = _make_post_detail(glint_parts=(11, 13), sparkle_parts=((12, (255, 214, 214)),))
    glint_star_i, glint_star_h = _make_post_detail(glint_parts=(9,), sparkle_parts=((11, (236, 255, 255)), (13, (236, 255, 255))))
    glint_torch_i, glint_torch_h = _make_post_detail(sparkle_parts=((16, (255, 254, 224)),))
    chi_i, chi_h = _make_post_detail(dark_eye_parts=(20,), sparkle_parts=((14, (255, 252, 210)),))
    usa_i, usa_h = _make_post_detail(dark_eye_parts=(20,), sparkle_parts=((1, (255, 252, 210)), (7, (255, 252, 210))))
    uni_i, uni_h = _make_post_detail(glint_parts=(11,), sparkle_parts=((13, (255, 234, 254)),))
    pur_i, pur_h = _make_post_detail(dark_eye_parts=(20,), glint_parts=(7,))
    hac_i, hac_h = _make_post_detail(dark_eye_parts=(20,), glint_parts=(12,))
    pot_i, pot_h = _make_post_detail(glass_glint_parts=(2, 5), glint_parts=(11,), sparkle_parts=((6, (255, 218, 222)),))
    idol_i, idol_h = _make_post_detail(glint_parts=(11,), sparkle_parts=((8, (255, 210, 212)),))
    frame_i, frame_h = _make_post_detail(glint_parts=(3, 9), sparkle_parts=((11, (255, 252, 210)),))
    egg_i, egg_h = _make_post_detail(dark_eye_parts=(20,), glass_glint_parts=(1,))
    tp_i, tp_h = _make_post_detail(
        glint_parts=(22,),
        sparkle_parts=((7, (255, 224, 252)), (23, (232, 255, 255)), (26, (255, 224, 252)), (27, (255, 252, 210))),
    )

    return [
        # 1. Copper Pickaxe
        {
            "item_id": "pickaxe_copper",
            "icon_file": "pickaxe_copper.png",
            "atlas": "base",
            "slot": 0,
            "style": "tool",
            "build_fn": _build_pickaxe_copper,
            "mats": {
                1: "oak_wood", 2: "leather_warm", 3: "copper",
                4: "verdigris", 5: "brass", 6: "iron",
            },
            "spec_mats": {3, 5, 6},
            "icon_tilt_deg": -40.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": glint_cop_i,
            "post_held_fn": glint_cop_h,
        },
        # 2. Iron Pickaxe
        {
            "item_id": "pickaxe_iron",
            "icon_file": "pickaxe_iron.png",
            "atlas": "base",
            "slot": 1,
            "style": "tool",
            "build_fn": _build_pickaxe_iron,
            "mats": {
                1: "mahogany", 2: "leather_dark", 3: "iron",
                4: "dark_steel", 5: "silver",
            },
            "spec_mats": {3, 4, 5},
            "icon_tilt_deg": -40.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": glint_iron_i,
            "post_held_fn": glint_iron_h,
        },
        # 3. Aether Pickaxe
        {
            "item_id": "pickaxe_aether",
            "icon_file": "pickaxe_aether.png",
            "atlas": "base",
            "slot": 2,
            "style": "tool",
            "build_fn": _build_pickaxe_aether,
            "mats": {
                1: "aether_violet", 2: "gold", 3: "aether_cyan",
                4: "cyan_core", 5: "starlight_blue", 6: "obsidian",
            },
            "spec_mats": {2, 3, 5},
            "emissive": {4: ((216, 254, 255), (76, 224, 252))},
            "icon_tilt_deg": -40.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": glint_aeth_i,
            "post_held_fn": glint_aeth_h,
        },
        # 4. Explorer Broadsword
        {
            "item_id": "sword_explorer",
            "icon_file": "sword_explorer.png",
            "atlas": "base",
            "slot": 3,
            "style": "tool",
            "build_fn": _build_sword_explorer,
            "mats": {
                1: "silver", 2: "iron", 3: "brass",
                4: "bronze", 5: "leather_warm",
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": -42.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": glint_exp_i,
            "post_held_fn": glint_exp_h,
        },
        # 5. Runic Spellblade
        {
            "item_id": "sword_rune",
            "icon_file": "sword_rune.png",
            "atlas": "base",
            "slot": 4,
            "style": "tool",
            "build_fn": _build_sword_rune,
            "mats": {
                1: "silver", 2: "aether_cyan", 3: "cyan_core",
                4: "starlight_blue", 5: "potion_sapphire", 6: "dark_steel",
            },
            "spec_mats": {1, 2, 4, 5},
            "emissive": {3: ((214, 254, 255), (72, 220, 252))},
            "icon_tilt_deg": -42.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": glint_rune_i,
            "post_held_fn": glint_rune_h,
        },
        # 6. Bloodmoon Greatsword
        {
            "item_id": "sword_bloodmoon",
            "icon_file": "sword_bloodmoon.png",
            "atlas": "base",
            "slot": 5,
            "style": "tool",
            "build_fn": _build_sword_bloodmoon,
            "mats": {
                1: "crimson_metal", 2: "obsidian", 3: "gold",
                4: "blood_ruby", 5: "crimson_core", 6: "dark_steel",
            },
            "spec_mats": {1, 2, 3, 4},
            "emissive": {5: ((255, 168, 170), (236, 48, 68))},
            "icon_tilt_deg": -42.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": glint_bm_i,
            "post_held_fn": glint_bm_h,
        },
        # 7. Starlight Astral Staff
        {
            "item_id": "staff_starlight",
            "icon_file": "staff_starlight.png",
            "atlas": "base",
            "slot": 6,
            "style": "raised",
            "build_fn": _build_staff_starlight,
            "mats": {
                1: "birch_wood", 2: "gold", 3: "silver",
                4: "aether_cyan", 5: "cyan_core", 6: "starlight_blue",
            },
            "spec_mats": {2, 3, 4},
            "emissive": {5: ((218, 255, 255), (80, 224, 255))},
            "icon_tilt_deg": -38.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": glint_star_i,
            "post_held_fn": glint_star_h,
        },
        # 8. Iron-Caged Brazier Torch
        {
            "item_id": "item_torch",
            "icon_file": "item_torch.png",
            "atlas": "base",
            "slot": 7,
            "style": "raised",
            "build_fn": _build_item_torch,
            "mats": {
                1: "oak_wood", 2: "dark_steel", 3: "iron",
                4: "leather_dark", 5: "flame_orange", 6: "flame_core",
            },
            "spec_mats": {2, 3},
            "emissive": {
                5: ((255, 178, 56), (228, 86, 22)),
                6: ((255, 250, 208), (255, 194, 60)),
            },
            "icon_tilt_deg": -36.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": glint_torch_i,
            "post_held_fn": glint_torch_h,
        },
        # 9. Chiikawa Sasumata Charm Wand
        {
            "item_id": "skin_chiikawa",
            "icon_file": "item_chiikawa_charm.png",
            "atlas": "base",
            "slot": 8,
            "style": "raised",
            "build_fn": _build_skin_chiikawa,
            "mats": {
                1: "chiikawa_pink", 2: "chiikawa_white", 3: "sakura_pink",
                4: "obsidian", 5: "gold", 6: "gold_core",
            },
            "spec_mats": {1, 5},
            "emissive": {6: ((255, 250, 198), (255, 208, 68))},
            "icon_tilt_deg": -38.0,
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": chi_i,
            "post_held_fn": chi_h,
        },
        # 10. Usagi Battle-Staff Charm
        {
            "item_id": "skin_usagi",
            "icon_file": "item_usagi_charm.png",
            "atlas": "base",
            "slot": 9,
            "style": "raised",
            "build_fn": _build_skin_usagi,
            "mats": {
                1: "usagi_cream", 2: "gold", 3: "gold_core",
                4: "chiikawa_pink", 5: "sakura_pink", 6: "obsidian",
            },
            "spec_mats": {2},
            "emissive": {3: ((255, 252, 204), (255, 210, 72))},
            "icon_tilt_deg": -38.0,
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": usa_i,
            "post_held_fn": usa_h,
        },
        # 11. Unicorn Alicorn Wand
        {
            "item_id": "skin_unicorn",
            "icon_file": "item_unicorn_horn.png",
            "atlas": "base",
            "slot": 10,
            "style": "raised",
            "build_fn": _build_skin_unicorn,
            "mats": {
                1: "unicorn_pastel", 2: "gold", 3: "sakura_pink",
                4: "aether_cyan", 5: "magenta_core", 6: "chiikawa_white",
            },
            "spec_mats": {1, 2, 4},
            "emissive": {5: ((255, 214, 250), (242, 92, 224))},
            "icon_tilt_deg": -40.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": uni_i,
            "post_held_fn": uni_h,
        },
        # 12. Purin Beret Plush Charm
        {
            "item_id": "skin_purin",
            "icon_file": "item_purin_beret.png",
            "atlas": "base",
            "slot": 11,
            "style": "carry",
            "build_fn": _build_skin_purin,
            "mats": {
                1: "purin_yellow", 2: "purin_beret_brown", 3: "leather_warm",
                4: "sakura_pink", 5: "obsidian", 6: "gold",
            },
            "spec_mats": {2, 6},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 16.0,
            "post_icon_fn": pur_i,
            "post_held_fn": pur_h,
        },
        # 13. Hachiware Plush Charm
        {
            "item_id": "skin_hachiware",
            "icon_file": "item_hachiware_charm.png",
            "atlas": "base",
            "slot": 12,
            "style": "carry",
            "build_fn": _build_skin_hachiware,
            "mats": {
                1: "chiikawa_white", 2: "hachiware_blue", 3: "sakura_pink",
                4: "obsidian", 5: "dark_steel", 6: "silver",
            },
            "spec_mats": {5, 6},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 16.0,
            "post_icon_fn": hac_i,
            "post_held_fn": hac_h,
        },
        # 14. Carpenter's Joinery Workbench
        {
            "item_id": "item_workbench",
            "icon_file": "item_workbench.png",
            "atlas": "base",
            "slot": 14,
            "style": "heavy",
            "build_fn": _build_item_workbench,
            "mats": {
                1: "oak_wood", 2: "mahogany", 3: "birch_wood",
                4: "iron", 5: "dark_steel", 6: "silver",
            },
            "spec_mats": {4, 5, 6},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -24.0,
            "icon_pitch_deg": 18.0,
        },
        # 15. Blacksmith Forge Furnace
        {
            "item_id": "item_furnace",
            "icon_file": "item_furnace.png",
            "atlas": "base",
            "slot": 15,
            "style": "heavy",
            "build_fn": _build_item_furnace,
            "mats": {
                1: "stone_grey", 2: "granite_slate", 3: "dark_steel",
                4: "iron", 5: "flame_orange", 6: "flame_core",
            },
            "spec_mats": {3, 4},
            "emissive": {
                5: ((255, 168, 44), (226, 78, 18)),
                6: ((255, 250, 206), (255, 190, 54)),
            },
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 16.0,
        },
        # 16. Terracotta Masonry Brick Cluster
        {
            "item_id": "item_brick",
            "icon_file": "item_brick.png",
            "atlas": "base",
            "slot": 16,
            "style": "heavy",
            "build_fn": _build_item_brick,
            "mats": {
                1: "terracotta_brick", 2: "mahogany", 3: "stone_grey",
                4: "granite_slate", 5: "copper",
            },
            "spec_mats": set(),
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -26.0,
            "icon_pitch_deg": 18.0,
        },
        # 17. Heart-Bellied Healing Potion
        {
            "item_id": "item_potion_heal",
            "icon_file": "item_potion_heal.png",
            "atlas": "base",
            "slot": 17,
            "style": "carry",
            "build_fn": _build_item_potion_heal,
            "mats": {
                1: "glass_ice", 2: "potion_crimson", 3: "crimson_core",
                4: "gold", 5: "oak_wood", 6: "blood_ruby",
            },
            "spec_mats": {1, 2, 4, 6},
            "emissive": {3: ((255, 168, 176), (238, 46, 68))},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 14.0,
            "post_icon_fn": pot_i,
            "post_held_fn": pot_h,
        },
        # 18. Horned Malakor Boss Idol
        {
            "item_id": "item_boss_idol",
            "icon_file": "item_boss_idol.png",
            "atlas": "base",
            "slot": 18,
            "style": "carry",
            "build_fn": _build_item_boss_idol,
            "mats": {
                1: "obsidian", 2: "gold", 3: "crimson_metal",
                4: "crimson_core", 5: "skull_cream", 6: "blood_ruby",
            },
            "spec_mats": {1, 2, 3, 6},
            "emissive": {4: ((255, 166, 168), (236, 46, 66))},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 15.0,
            "post_icon_fn": idol_i,
            "post_held_fn": idol_h,
        },
        # 19. Gilded Gallery Picture Frame
        {
            "item_id": "item_banner_frame",
            "icon_file": "item_banner_frame.png",
            "atlas": "base",
            "slot": 45,
            "style": "heavy",
            "build_fn": _build_item_banner_frame,
            "mats": {
                1: "gold", 2: "brass", 3: "royal_velvet", 4: "emerald",
                5: "forest_leaf", 6: "gold_core", 7: "crimson_metal",
            },
            "spec_mats": {1, 2},
            "emissive": {6: ((255, 250, 198), (255, 206, 64))},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "post_icon_fn": frame_i,
            "post_held_fn": frame_h,
        },
        # 20. Courage Eggplant Mascot Charm
        {
            "item_id": "skin_courage_eggplant",
            "icon_file": "skin_courage_eggplant.png",
            "atlas": "base",
            "slot": 46,
            "style": "carry",
            "build_fn": _build_skin_courage_eggplant,
            "mats": {
                1: "eggplant_purple", 2: "calyx_green", 3: "forest_leaf",
                4: "chiikawa_pink", 5: "sakura_pink", 6: "obsidian", 7: "chiikawa_white",
            },
            "spec_mats": {1},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 15.0,
            "post_icon_fn": egg_i,
            "post_held_fn": egg_h,
        },
        # 21. Empress Terraprisma Prismatic Sword
        {
            "item_id": "summon_terraprisma",
            "icon_file": "summon_terraprisma.png",
            "atlas": "base",
            "slot": 47,
            "style": "raised",
            "build_fn": _build_summon_terraprisma,
            "mats": {
                1: "gold", 2: "solar_gold", 3: "aether_cyan",
                4: "cyan_core", 5: "magenta_core", 6: "gold_core", 7: "paladin_ivory",
            },
            "spec_mats": {1, 2, 3, 7},
            "emissive": {
                4: ((214, 254, 255), (74, 224, 255)),
                5: ((255, 208, 248), (242, 84, 220)),
                6: ((255, 252, 206), (255, 208, 66)),
            },
            "icon_tilt_deg": -42.0,
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": tp_i,
            "post_held_fn": tp_h,
        },
        # 22. Grassy Turf Dirt Sod Clod (Standalone 32x32 legacy block icon)
        {
            "item_id": "item_dirt",
            "icon_file": "item_dirt.png",
            "atlas": None,
            "slot": None,
            "style": "heavy",
            "build_fn": _build_item_dirt,
            "mats": {
                1: "oak_wood", 2: "leather_warm", 3: "leather_dark",
                4: "forest_leaf", 5: "emerald", 6: "stone_grey",
            },
            "spec_mats": set(),
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -28.0,
            "icon_pitch_deg": 20.0,
        },
        # 23. Wooden Bridge Platform (Standalone 32x32 legacy block icon)
        {
            "item_id": "item_platform",
            "icon_file": "item_platform.png",
            "atlas": None,
            "slot": None,
            "style": "heavy",
            "build_fn": _build_item_platform,
            "mats": {
                1: "oak_wood", 2: "mahogany", 3: "birch_wood",
                4: "dark_steel", 5: "iron",
            },
            "spec_mats": {4, 5},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -24.0,
            "icon_pitch_deg": 18.0,
        },
    ]


if __name__ == "__main__":
    validate_module_specs(get_specs(), label="base_arsenal_and_stations")
