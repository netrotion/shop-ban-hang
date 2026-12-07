"""
Studio-Grade True 2D3D / HD-2D Item Sculpt Pack: Base Materials, Ores, Ingots,
Potions, Armors & Accessories (27 Items — Base Atlas Slots 13 and 19..44).

Crafted to Terraria 1.4.4 / Calamity Mod / Octopath Traveler II standard:
  - Layered multi-part 3D sculptural silhouettes with distinct `part_id`s for crisp crease AO
  - Faceted quarried stone/ore polyhedra, trapezoidal beveled bullion ingots, diamond blown-glass
    vessels, horned Dragonblood & winged Valkyrie armors, arcane lotus petals & embossed crests
  - 3D object-space `RELIEF_*` textures, metallic `spec_mats`, and strictly selective HDR emissives
  - Canonical grounded `"carry"` / `"heavy"` bounds (`y in [1.5..24.5]`, `x in [-15..+15]`, `z in [-12..+12]`)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any, Callable

import numpy as np

TOOLS_DIR = Path(__file__).resolve().parent.parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    SculptBuffer,
    paint_pixel_glint,
    rot_x,
    rot_y,
    rot_z,
    validate_module_specs,
)
from lib_boss_sculptor import _compute_smooth_vertex_normals, eval_catmull_rom


# ==============================================================================
# SHARED SCULPTURAL HELPERS (ROCK FACETS, PETALS, MINI FEATHERED WINGS, GLINTS)
# ==============================================================================

def _add_quarried_rock_chunk(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    radii: tuple[float, float, float],
    mat_id: int,
    part_id: int,
    rot_mat: np.ndarray | None = None,
    relief: int = RELIEF_VORONOI_BASALT,
    seed: int = 1,
    n_lat: int = 4,
    n_lon: int = 7,
    sharpness: float = 0.28,
) -> None:
    """
    Angular chiseled multifaceted granite/basalt/ore polyhedron with flat cleavage planes
    (zero rounded potato ellipsoids!).
    """
    R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
    c = np.asarray(center, dtype=np.float32)
    rx, ry, rz = float(radii[0]), float(radii[1]), float(radii[2])

    verts_local: list[tuple[float, float, float]] = []
    # Top & bottom cleavage poles
    top_j = 1.0 + 0.14 * math.sin(seed * 3.17)
    bot_j = 0.84 + 0.10 * math.cos(seed * 2.41)
    verts_local.append((0.10 * rx * math.sin(seed * 1.9), ry * top_j, 0.10 * rz * math.cos(seed * 2.3)))
    verts_local.append((0.08 * rx * math.cos(seed * 1.3), -ry * bot_j, -0.08 * rz * math.sin(seed * 1.7)))

    # Intermediate jagged cleavage rings
    ring_count = max(2, n_lat - 1)
    for il in range(ring_count):
        phi = math.pi * (il + 1) / float(ring_count + 1)
        sp, cp = math.sin(phi), math.cos(phi)
        phase = seed * 0.87 + il * 0.62
        for j in range(n_lon):
            th = (j / float(n_lon)) * math.tau + phase
            # Deterministic angular fracture perturbation
            n1 = math.sin(th * 2.0 + seed * 1.7 + il * 2.3)
            n2 = math.cos(th * 3.0 - seed * 2.9 + il * 1.4)
            n3 = math.sin(th * 5.0 + seed * 4.1)
            scale_j = 1.0 + sharpness * (0.55 * n1 + 0.30 * n2 + 0.15 * n3)
            # Flatten bottom cleavage face subtly so rock sits grounded
            y_val = cp * ry * (0.86 if cp < -0.35 else 1.0) * (1.0 + 0.10 * n2)
            verts_local.append((math.cos(th) * sp * rx * scale_j, y_val, math.sin(th) * sp * rz * scale_j))

    v_arr = c[None, :] + (np.asarray(verts_local, dtype=np.float32) @ R.T)
    tris: list[tuple[int, int, int]] = []
    # Top cap (pole 0 -> first ring starting at idx 2)
    for j in range(n_lon):
        jn = (j + 1) % n_lon
        tris.append((0, 2 + jn, 2 + j))
    # Side cleavage bands
    for il in range(ring_count - 1):
        r0 = 2 + il * n_lon
        r1 = 2 + (il + 1) * n_lon
        for j in range(n_lon):
            jn = (j + 1) % n_lon
            tris.append((r0 + j, r0 + jn, r1 + jn))
            tris.append((r0 + j, r1 + jn, r1 + j))
    # Bottom cap (pole 1 -> last ring)
    rl = 2 + (ring_count - 1) * n_lon
    for j in range(n_lon):
        jn = (j + 1) % n_lon
        tris.append((1, rl + j, rl + jn))

    sc._add_faceted_mesh(v_arr, np.asarray(tris, dtype=np.int32), mat_id, part_id, relief=relief)


def _add_curved_petal(
    sc: ItemSculptBuilder,
    root: tuple[float, float, float],
    direction: tuple[float, float, float],
    normal_up: tuple[float, float, float],
    length: float,
    width: float,
    cup_depth: float,
    curl_drop: float,
    mat_id: int,
    part_id: int,
    relief: int = RELIEF_NONE,
    n_steps: int = 7,
) -> None:
    """Smooth 3D cupped lotus petal or botanical leaf with graceful arch & pointed tip."""
    r0 = np.asarray(root, dtype=np.float32)
    d = np.asarray(direction, dtype=np.float32)
    d /= max(1e-6, float(np.linalg.norm(d)))
    up = np.asarray(normal_up, dtype=np.float32)
    # Orthogonalize up against d
    up = up - float(np.dot(up, d)) * d
    ulen = float(np.linalg.norm(up))
    if ulen < 1e-4:
        up = np.array([0.0, 1.0, 0.0], dtype=np.float32)
    else:
        up /= ulen
    side = np.cross(d, up)
    side /= max(1e-6, float(np.linalg.norm(side)))

    verts = np.zeros((n_steps * 3, 3), dtype=np.float32)
    v_uvw = np.zeros_like(verts)
    for i in range(n_steps):
        t = i / float(n_steps - 1)
        # Elegant lotus teardrop width profile: tapered base -> plump belly -> crisp pointed tip
        w_t = float(width) * (math.sin(t * math.pi) ** 0.72) * (1.10 - 0.25 * t)
        arch = math.sin(t * math.pi) * float(cup_depth) - (t ** 2.2) * float(curl_drop)
        mid_p = r0 + d * (t * float(length)) + up * arch
        # Cupped sides rise slightly relative to center spine for true 3D concavity
        edge_lift = up * (w_t * 0.26 * math.sin(t * math.pi))
        verts[i * 3 + 0] = mid_p - side * w_t + edge_lift
        verts[i * 3 + 1] = mid_p - up * (w_t * 0.10)
        verts[i * 3 + 2] = mid_p + side * w_t + edge_lift
        v_uvw[i * 3 + 0] = (t * float(length), -w_t, t * 10.0)
        v_uvw[i * 3 + 1] = (t * float(length), 0.0, t * 10.0)
        v_uvw[i * 3 + 2] = (t * float(length), w_t, t * 10.0)

    tris: list[tuple[int, int, int]] = []
    for i in range(n_steps - 1):
        b0, b1 = i * 3, (i + 1) * 3
        tris.extend([
            (b0, b0 + 1, b1 + 1), (b0, b1 + 1, b1),
            (b0 + 1, b0 + 2, b1 + 2), (b0 + 1, b1 + 2, b1 + 1),
        ])
    t_arr = np.asarray(tris, dtype=np.int32)
    vn = _compute_smooth_vertex_normals(verts, t_arr)
    sc.add_smooth_mesh(verts, t_arr, vn, mat_id, part_id, relief=relief, v_uvw=v_uvw, double_sided=True)


def _add_scaled_feathered_wing(
    sc: ItemSculptBuilder,
    root: tuple[float, float, float],
    shoulder: tuple[float, float, float],
    tip: tuple[float, float, float],
    side: float,
    mat_covert: int,
    mat_primary: int,
    mat_tip: int,
    part_base: int,
    n_feathers: int = 6,
    feather_len: float = 6.2,
    feather_width: float = 1.45,
    arm_r: float = 0.85,
    down_vec: tuple[float, float, float] = (0.0, -0.85, -0.52),
    normal_hint: tuple[float, float, float] = (0.0, 0.15, 0.98),
) -> None:
    """
    Item-scale anatomical feathered wing using `sc._add_single_feather` vanes + proportional
    curved leading-edge covert bar, with distinct per-feather `part_id`s for crisp feather AO!
    """
    r_p = np.asarray(root, dtype=np.float32)
    s_p = np.asarray(shoulder, dtype=np.float32)
    t_p = np.asarray(tip, dtype=np.float32)

    # Graceful curved covert leading-edge bar
    sc.add_spline_tube(
        [tuple(r_p), tuple(s_p), tuple(t_p)],
        [arm_r, arm_r * 0.78, arm_r * 0.34],
        [arm_r * 0.82, arm_r * 0.64, arm_r * 0.28],
        mat_id=mat_covert, part_id=part_base, relief=RELIEF_FEATHER_BARBS, n_rings=8, n_sides=8,
    )

    P_arm, T_arm, _, _, _ = eval_catmull_rom([tuple(r_p), tuple(s_p), tuple(t_p)], n_feathers)
    d_dir = np.asarray(down_vec, dtype=np.float32)
    d_dir /= max(1e-6, float(np.linalg.norm(d_dir)))
    nh = np.asarray(normal_hint, dtype=np.float32)
    nh /= max(1e-6, float(np.linalg.norm(nh)))

    for fi in range(n_feathers):
        u = fi / max(1, n_feathers - 1)
        # Fan feathers gracefully from trailing/downward at root to swept outward at tip
        fan_dir = d_dir * (1.0 - 0.36 * u) + T_arm[fi] * (0.14 + 0.56 * u) + np.array(
            [side * 0.16 * u, -0.18 * (1.0 - u), -0.12], dtype=np.float32
        )
        fan_dir /= max(1e-6, float(np.linalg.norm(fan_dir)))
        flen = feather_len * (0.62 + 0.50 * math.sin(min(1.0, u * 1.12) * math.pi * 0.80))
        p0 = P_arm[fi]
        p_mid = p0 + fan_dir * (flen * 0.52) + nh * 0.38
        p_end = p0 + fan_dir * flen + np.array([side * 0.25, -0.22, -0.32], dtype=np.float32)
        f_mat = mat_tip if fi >= n_feathers - 2 else (mat_primary if fi >= 1 else mat_covert)
        sc._add_single_feather(
            p0, p_mid, p_end,
            feather_width * (0.90 + 0.24 * (1.0 - abs(u - 0.55))),
            f_mat, part_base + 1 + (fi % 4), nh, relief=RELIEF_FEATHER_BARBS,
        )
        # Shorter overlapping covert tier for plush layered silhouette
        if fi < n_feathers - 1:
            c_end = p0 + fan_dir * (flen * 0.48) + nh * 0.48
            c_mid = 0.5 * (p0 + c_end) + nh * 0.30
            sc._add_single_feather(
                p0 + nh * 0.22, c_mid, c_end,
                feather_width * 0.92, mat_covert, part_base + 5 + (fi % 2), nh, relief=RELIEF_FEATHER_BARBS,
            )


def _make_glint_hooks(
    target_mats: tuple[int, ...],
    rgb: tuple[int, int, int] = (255, 255, 255),
    emit: bool = False,
    cross: bool = False,
    count: int = 1,
) -> tuple[Callable[..., None], Callable[..., None]]:
    """
    Scale-invariant specular highlight glint hook for both 32x32 icons and 4-band 48x48 held views.
    Finds the top-left-front facing peak normal pixel inside `target_mats` and paints a crisp 1px glint.
    """
    def _paint(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer) -> None:
        mask = np.zeros(buf.mat.shape, dtype=bool)
        for mid in target_mats:
            mask |= (buf.mat == mid)
        ys, xs = np.nonzero(mask)
        if len(xs) == 0:
            return
        # Prefer upper-left-front facing highlights (matches key_dir [-0.48, +0.58, +0.66])
        score = (
            -0.48 * buf.nrm[ys, xs, 0]
            + 0.58 * buf.nrm[ys, xs, 1]
            + 0.66 * buf.nrm[ys, xs, 2]
            + 0.012 * (buf.h - ys)
            - 0.006 * xs
        )
        order = np.argsort(score)[::-1]
        picked: list[tuple[int, int]] = []
        for idx in order:
            px, py = int(xs[idx]), int(ys[idx])
            if all(abs(px - ox) + abs(py - oy) >= 4 for ox, oy in picked):
                paint_pixel_glint(albedo, emissive, px, py, rgb=rgb, emit=emit, cross=(cross and len(picked) == 0))
                picked.append((px, py))
                if len(picked) >= count:
                    break

    def _post_icon(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer) -> None:
        _paint(albedo, emissive, buf)

    def _post_held(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer, _band_idx: int) -> None:
        _paint(albedo, emissive, buf)

    return _post_icon, _post_held


# ==============================================================================
# 1..13: RAW MATERIALS, ORES, CRYSTALS, BULLION INGOTS, CORE & MANA POTION
# ==============================================================================

def _build_item_wood(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 19: Tied pyramid bundle of 3 oak timber logs with concentric end-grain, leather strap, brass buckle & sprouting leaf."""
    R_bundle = rot_y(-18.0)
    c_base = np.array([0.0, 4.6, 0.0], dtype=np.float32)

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = c_base + R_bundle @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # 3 rough-barked oak logs stacked in tight triangle pyramid
    log_defs = [
        # (y_off, z_off, x0, x1, radius, part_id)
        (0.0, 3.25, -10.8, 10.6, 3.20, 1),
        (0.0, -3.25, -11.2, 10.2, 3.20, 2),
        (5.45, 0.0, -10.4, 11.2, 3.30, 3),
    ]
    for li, (yo, zo, x0, x1, rad, pid) in enumerate(log_defs):
        # Slightly organic rough-barked log trunk via fluted spline tube
        p_s = tp(x0, yo, zo)
        p_m = tp(0.5 * (x0 + x1), yo + 0.18 * (1 if li == 2 else -1), zo)
        p_e = tp(x1, yo, zo)
        sc.add_spline_tube(
            [p_s, p_m, p_e],
            [rad * 0.98, rad * 1.03, rad * 0.97],
            [rad * 0.98, rad * 1.01, rad * 0.97],
            mat_id=m["oak_wood"], part_id=pid, relief=RELIEF_BARK,
            n_rings=10, n_sides=14, ridge_amp=0.07, ridge_freq=6,
            cap_start=False, cap_end=False,
        )
        # Lighter concentric heartwood end-grain discs on BOTH ends (+X front-right & -X back-left)
        for end_s, ex in ((1.0, x1), (-1.0, x0)):
            # Outer pale birch sapwood ring
            sc.sculpt_capsule(
                tp(ex - end_s * 0.45, yo, zo), tp(ex + end_s * 0.35, yo, zo),
                rad * 0.84, rad * 0.82, m["birch_wood"], 10 + li, flat_caps=True,
            )
            # Mid annual growth ring in oak
            sc.sculpt_capsule(
                tp(ex - end_s * 0.25, yo, zo), tp(ex + end_s * 0.44, yo, zo),
                rad * 0.56, rad * 0.55, m["oak_wood"], 13 + li, flat_caps=True,
            )
            # Warm mahogany inner pith heartwood core
            sc.sculpt_capsule(
                tp(ex - end_s * 0.10, yo, zo), tp(ex + end_s * 0.52, yo, zo),
                rad * 0.28, rad * 0.28, m["mahogany"], 16 + li, flat_caps=True,
            )

    # Warm leather cinch strap wrapping tightly around the 3-log triangle perimeter
    strap_x = -0.4
    strap_pts_local = [
        (strap_x, -3.55, 0.0),
        (strap_x, -3.45, 4.10),
        (strap_x, -0.60, 6.75),
        (strap_x, 3.60, 4.65),
        (strap_x, 7.65, 2.50),
        (strap_x, 9.05, 0.0),
        (strap_x, 7.65, -2.50),
        (strap_x, 3.60, -4.65),
        (strap_x, -0.60, -6.75),
        (strap_x, -3.45, -4.10),
        (strap_x, -3.55, 0.0),
    ]
    strap_pts = [tp(x, y, z) for (x, y, z) in strap_pts_local]
    sc.add_spline_tube(
        strap_pts, 1.35, 0.72, mat_id=m["leather_warm"], part_id=20,
        relief=RELIEF_NONE, n_rings=24, n_sides=10, cap_start=False, cap_end=False,
    )
    # Parallel slim leather keeper band beside main strap
    strap2_pts = [tp(x + 1.85, y, z) for (x, y, z) in strap_pts_local]
    sc.add_spline_tube(
        strap2_pts, 0.62, 0.48, mat_id=m["leather_warm"], part_id=21,
        relief=RELIEF_NONE, n_rings=22, n_sides=8, cap_start=False, cap_end=False,
    )

    # Heavy gleaming brass cinch buckle on the upper-front face of the leather strap
    R_buckle = R_bundle @ rot_x(-34.0)
    sc.add_beveled_box(
        tp(strap_x + 0.5, 4.8, 4.6), (3.4, 3.4, 1.45), 0.45,
        m["brass"], part_id=22, rot_mat=R_buckle, relief=RELIEF_FLUTED_ARMOR,
    )
    # Recessed leather strap tongue through buckle center + brass prong pin
    sc.add_beveled_box(
        tp(strap_x + 0.5, 4.8, 5.0), (1.7, 1.8, 0.9), 0.25,
        m["leather_warm"], part_id=23, rot_mat=R_buckle,
    )
    sc.sculpt_capsule(
        tp(strap_x - 0.6, 4.8, 5.35), tp(strap_x + 1.5, 4.8, 5.35),
        0.34, 0.28, m["brass"], part_id=24,
    )

    # Tiny sprouting oak twig + twin fresh emerald leaves emerging from the upper-left log
    twig_pts = [tp(-4.2, 8.2, 0.2), tp(-5.2, 11.4, 0.6), tp(-6.6, 13.8, 1.2)]
    sc.add_spline_tube(
        twig_pts, [0.72, 0.50, 0.26], None, mat_id=m["oak_wood"], part_id=25, n_rings=7, n_sides=7,
    )
    # Main lush emerald leaf curling right-upward
    _add_curved_petal(
        sc, tp(-5.8, 12.6, 0.9), (-0.45, 0.82, 0.35), (0.3, 0.3, 0.9),
        length=5.6, width=2.4, cup_depth=1.0, curl_drop=0.6,
        mat_id=m["emerald"], part_id=26, relief=RELIEF_FEATHER_BARBS,
    )
    # Companion forest-leaf sprout curling outward-left
    _add_curved_petal(
        sc, tp(-5.0, 11.2, 0.5), (-0.88, 0.42, 0.20), (0.2, 0.85, 0.45),
        length=4.6, width=1.9, cup_depth=0.8, curl_drop=0.5,
        mat_id=m["forest_leaf"], part_id=27, relief=RELIEF_FEATHER_BARBS,
    )


def _build_item_stone(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 20: Multi-faceted quarried granite boulder cluster with chiseled cleavage, quartz vein & emerald moss."""
    # Main tall angular quarried granite block
    _add_quarried_rock_chunk(
        sc, (0.4, 11.4, -0.2), (8.2, 9.6, 7.2),
        m["stone_grey"], part_id=1, rot_mat=rot_y(-16.0) @ rot_z(8.0),
        relief=RELIEF_VORONOI_BASALT, seed=11, n_lat=4, n_lon=7, sharpness=0.28,
    )
    # Left dark granite-slate cleaved shoulder slab
    _add_quarried_rock_chunk(
        sc, (-6.2, 7.0, 2.2), (5.8, 5.8, 5.2),
        m["granite_slate"], part_id=2, rot_mat=rot_y(24.0) @ rot_z(-18.0),
        relief=RELIEF_VORONOI_BASALT, seed=23, n_lat=4, n_lon=6, sharpness=0.30,
    )
    # Right chiseled angular stone wedge
    _add_quarried_rock_chunk(
        sc, (6.4, 6.6, 1.4), (5.4, 5.2, 4.8),
        m["stone_grey"], part_id=3, rot_mat=rot_y(-32.0) @ rot_z(22.0),
        relief=RELIEF_VORONOI_BASALT, seed=37, n_lat=4, n_lon=6, sharpness=0.28,
    )
    # Rear dark basalt quarry ridge for rich 4-angle depth
    _add_quarried_rock_chunk(
        sc, (-0.8, 13.8, -3.4), (5.8, 6.0, 4.4),
        m["granite_slate"], part_id=4, rot_mat=rot_x(-14.0) @ rot_y(18.0),
        relief=RELIEF_VORONOI_BASALT, seed=51, n_lat=3, n_lon=6, sharpness=0.26,
    )
    # Small foreground chiseled granite chip
    _add_quarried_rock_chunk(
        sc, (1.8, 4.4, 5.8), (3.4, 2.8, 3.0),
        m["granite_slate"], part_id=5, rot_mat=rot_y(12.0),
        relief=RELIEF_VORONOI_BASALT, seed=67, n_lat=3, n_lon=6, sharpness=0.25,
    )

    # Pale sparkling quartz mineral vein cleaving diagonally across the main granite boulder
    vein_pts = [(-3.4, 16.8, 3.6), (-0.4, 13.4, 6.1), (2.6, 10.2, 6.4), (5.6, 7.6, 4.8)]
    sc.add_spline_tube(
        vein_pts, [0.85, 1.25, 1.15, 0.70], [0.65, 1.00, 0.85, 0.55],
        mat_id=m["paladin_ivory"], part_id=6, relief=RELIEF_NONE, n_rings=10, n_sides=6,
    )
    # Faceted protruding quartz crystal cluster teeth along the mineral vein
    sc.add_crystal_prism((1.4, 11.2, 5.6), (0.35, 0.55, 0.75), 4.4, 1.40, m["paladin_ivory"], part_id=7, n_sides=6)
    sc.add_crystal_prism((-1.2, 14.2, 5.2), (-0.25, 0.65, 0.72), 3.6, 1.15, m["paladin_ivory"], part_id=8, n_sides=6)

    # Subtle lush emerald moss patch nestled in upper-left cleavage saddle
    moss_blobs = [
        ((-4.2, 14.0, 2.6), (3.1, 1.8, 2.5), m["forest_leaf"], 9),
        ((-6.0, 12.0, 3.4), (2.5, 1.5, 2.2), m["emerald"], 10),
        ((-2.2, 15.6, 1.8), (2.2, 1.4, 2.0), m["emerald"], 11),
        ((-4.8, 13.0, 4.4), (1.8, 1.2, 1.6), m["emerald"], 12),
    ]
    for pos, rads, mat_id, pid in moss_blobs:
        sc.sculpt_ellipsoid(pos, rads, mat_id, pid, relief=RELIEF_BARK)


def _build_item_gel(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 21: Glossy translucent royal-blue slime droplet with resting satellite gel bead & glowing cyan bubbles."""
    # Main plump glossy royal-blue teardrop slime cushion (rounded bulbous belly + graceful curled apex!)
    spine_main = [
        (0.6, 2.4, 0.0),
        (0.6, 6.2, 0.2),
        (0.7, 10.6, 0.1),
        (1.4, 14.4, -0.2),
        (2.8, 17.6, -0.5),
    ]

    def _drop_r(vt: float, th: float) -> tuple[float, float]:
        # Classic plump rounded slime-drop silhouette (bulbous lower dome -> pinched curved teardrop crest!)
        if vt < 0.52:
            u = vt / 0.52
            r_b = 5.4 + 4.4 * math.sin((u ** 0.78) * math.pi * 0.72)
        else:
            u = (vt - 0.52) / 0.48
            # Smooth S-pinch into cute rounded droplet tip (never sharp traffic cone!)
            r_b = 8.4 * ((1.0 - u) ** 1.45) + 1.1 * math.sin(u * math.pi)
        wobble = 1.0 + 0.05 * math.cos(th * 3.0 + 0.4) * math.sin(vt * math.pi)
        return max(0.55, r_b * wobble), max(0.55, r_b * 0.92 * wobble)

    sc.add_lofted_shell(
        spine_main, _drop_r, m["gel_blue"], part_id=1,
        relief=RELIEF_GEL_CAUSTIC, n_rings=18, n_sides=24, cap_start=True, cap_end=True,
    )

    # Plump glossy base cushion resting warmly on floor
    sc.sculpt_ellipsoid(
        (0.6, 3.6, 0.2), (10.2, 2.8, 9.2), m["gel_blue"], part_id=1, relief=RELIEF_GEL_CAUSTIC,
    )

    # Prominent resting satellite gel bead beside it (front-left) — distinct twin-droplet silhouette!
    sat_spine = [(-9.2, 2.4, 3.2), (-9.1, 5.2, 3.3), (-8.4, 9.2, 3.0)]
    sc.add_lofted_shell(
        sat_spine,
        lambda vt, th: (
            max(0.45, 4.4 * (0.62 + 0.42 * math.sin(vt * math.pi * 0.78)) * ((1.0 - vt * 0.82) ** 0.95)),
            max(0.45, 4.1 * (0.62 + 0.42 * math.sin(vt * math.pi * 0.78)) * ((1.0 - vt * 0.82) ** 0.95)),
        ),
        m["gel_blue"], part_id=2, relief=RELIEF_GEL_CAUSTIC, n_rings=12, n_sides=16,
    )

    # Small glossy companion bead on back-right for organic wet cluster
    sc.sculpt_ellipsoid((9.2, 4.2, -1.8), (3.0, 2.5, 2.8), m["gel_blue"], part_id=3, relief=RELIEF_GEL_CAUSTIC)

    # Suspended glowing inner cyan bubbles nestled gently inside the translucent dome
    bubbles = [
        ((-2.2, 9.6, 6.8), (1.75, 1.85, 1.35), m["cyan_core"], 4),
        ((3.6, 6.8, 7.6), (1.45, 1.45, 1.20), m["aether_cyan"], 5),
        ((0.4, 12.6, 4.6), (1.20, 1.25, 1.05), m["cyan_core"], 6),
        ((-8.8, 5.6, 6.1), (1.10, 1.15, 0.95), m["cyan_core"], 7),
        ((-1.2, 7.6, -7.2), (1.5, 1.6, 1.2), m["aether_cyan"], 8),
    ]
    for pos, rads, mid, pid in bubbles:
        sc.sculpt_ellipsoid(pos, rads, mid, pid)

    # Crisp curved glossy wet specular sheen crescent on upper-left dome curve
    sc.add_spline_tube(
        [(-5.4, 8.6, 6.2), (-4.4, 11.4, 5.2), (-2.2, 13.6, 3.8)],
        [0.68, 0.96, 0.48], [0.40, 0.55, 0.28],
        mat_id=m["glass_ice"], part_id=9, n_rings=8, n_sides=8,
    )


def _build_item_lens(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 22: Horned Dark-Knight Soul Lens — obsidian & silver ocular ring frame with twin shadow horns & demon eye."""
    cy = 11.4

    # Outer sculpted fluted obsidian ocular ring frame
    sc.add_ring_torus(
        (0.0, cy, 0.0), 7.6, 1.85, m["obsidian"], part_id=1,
        n_seg=28, n_sides=10, relief=RELIEF_FLUTED_ARMOR,
    )
    # Inner chased silver bezel rim gripping the convex demon eye
    sc.add_ring_torus(
        (0.0, cy, 0.65), 6.2, 0.92, m["silver"], part_id=2,
        n_seg=24, n_sides=8, relief=RELIEF_NONE,
    )
    sc.add_ring_torus(
        (0.0, cy, -0.65), 6.2, 0.85, m["silver"], part_id=2,
        n_seg=24, n_sides=8, relief=RELIEF_NONE,
    )

    # 4 clawed silver cardinal bezel prongs gripping the lens
    for ai in range(4):
        ang = math.radians(ai * 90.0 + 45.0)
        ca, sa = math.cos(ang), math.sin(ang)
        sc.sculpt_capsule(
            (ca * 8.4, cy + sa * 8.4, 0.4),
            (ca * 5.2, cy + sa * 5.2, 2.3),
            1.05, 0.45, m["silver"], part_id=3 + ai,
        )

    # Twin fierce curved Dark-Knight shadow horns sweeping outward & upward from temples
    for side in (-1.0, 1.0):
        pid = 8 if side < 0 else 9
        horn_pts = [
            (side * 6.2, cy + 4.8, 0.0),
            (side * 10.2, cy + 6.4, -0.6),
            (side * 12.6, cy + 9.2, 0.4),
            (side * 10.8, cy + 12.0, 1.4),
        ]
        sc.add_spline_tube(
            horn_pts, [2.15, 1.55, 0.92, 0.24], [1.75, 1.25, 0.78, 0.22],
            mat_id=m["obsidian"], part_id=pid, relief=RELIEF_BONE_VEIN,
            n_rings=12, n_sides=10, ridge_amp=0.10, ridge_freq=5,
        )
        # Silver segmented horn base collar
        sc.add_ring_torus(
            (side * 7.6, cy + 5.4, -0.2), 2.1, 0.58, m["silver"], part_id=pid + 2,
            rot_mat=rot_y(90.0) @ rot_x(side * 26.0), n_seg=14, n_sides=8,
        )

    # Jagged lower obsidian knight-crest chin spike
    sc.add_spline_tube(
        [(0.0, cy - 7.8, 0.0), (0.0, cy - 9.6, 0.5), (0.0, 1.8, 1.1)],
        [1.75, 1.05, 0.24], [1.25, 0.85, 0.22],
        mat_id=m["dark_steel"], part_id=12, n_rings=7, n_sides=8,
    )
    sc.sculpt_ellipsoid((0.0, cy - 7.6, 1.4), (1.4, 1.4, 1.0), m["silver"], part_id=13)

    # Convex glowing amethyst-crimson demon eye lens (protruding front & back!)
    sc.sculpt_ellipsoid(
        (0.0, cy, 0.0), (5.8, 5.8, 3.6), m["void_purple"], part_id=14, relief=RELIEF_GEL_CAUSTIC,
    )
    # Mid blood-ruby iris ring
    sc.sculpt_ellipsoid(
        (0.0, cy, 1.7), (4.2, 4.3, 2.5), m["blood_ruby"], part_id=15, relief=RELIEF_GEL_CAUSTIC,
    )
    sc.sculpt_ellipsoid(
        (0.0, cy, -1.7), (4.0, 4.0, 2.4), m["blood_ruby"], part_id=15, relief=RELIEF_GEL_CAUSTIC,
    )
    # Glowing crimson core inner iris
    sc.sculpt_ellipsoid(
        (0.0, cy, 2.8), (2.7, 3.2, 1.8), m["crimson_core"], part_id=16,
    )
    sc.sculpt_ellipsoid(
        (0.0, cy, -2.8), (2.5, 2.9, 1.7), m["crimson_core"], part_id=16,
    )
    # Razor-sharp vertical dark obsidian demon slit pupil (non-emissive so it cuts dramatically!)
    sc.sculpt_ellipsoid(
        (0.0, cy, 4.25), (0.78, 3.35, 0.85), m["obsidian"], part_id=17,
    )
    sc.sculpt_ellipsoid(
        (0.0, cy, -4.15), (0.75, 3.0, 0.80), m["obsidian"], part_id=17,
    )


def _build_item_ore_copper(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 23: Craggy dark-slate host rock bursting with 5 chunky copper nuggets & verdigris malachite seams."""
    # Dark slate craggy host-rock matrix (2 interlocked angular rock bodies)
    _add_quarried_rock_chunk(
        sc, (-0.6, 9.6, -0.4), (9.2, 7.8, 7.6),
        m["granite_slate"], part_id=1, rot_mat=rot_y(-18.0) @ rot_z(6.0),
        relief=RELIEF_VORONOI_BASALT, seed=14, n_lat=4, n_lon=7, sharpness=0.28,
    )
    _add_quarried_rock_chunk(
        sc, (4.2, 7.2, -2.2), (6.0, 5.8, 5.4),
        m["abyssal_slate"], part_id=2, rot_mat=rot_y(32.0) @ rot_x(14.0),
        relief=RELIEF_VORONOI_BASALT, seed=29, n_lat=4, n_lon=6, sharpness=0.28,
    )

    # 5 chunky gleaming metallic copper ore nuggets bursting out from the slate matrix
    nuggets = [
        # (center, radii, rot, mat_key, part_id, seed)
        ((-1.6, 14.8, 2.2), (4.2, 3.8, 3.6), rot_y(18.0) @ rot_z(-15.0), "copper", 3, 101),
        ((5.4, 11.4, 3.6), (3.8, 3.4, 3.4), rot_y(-28.0) @ rot_x(16.0), "copper", 4, 107),
        ((-6.8, 9.2, 3.4), (3.5, 3.2, 3.2), rot_y(34.0) @ rot_z(24.0), "copper", 5, 113),
        ((0.8, 6.2, 6.2), (3.6, 2.9, 3.2), rot_x(-20.0) @ rot_y(-12.0), "copper", 6, 127),
        ((3.2, 13.6, -4.4), (3.6, 3.4, 3.1), rot_y(42.0) @ rot_x(-18.0), "bronze", 7, 131),
    ]
    for pos, rads, rmat, mk, pid, sd in nuggets:
        _add_quarried_rock_chunk(
            sc, pos, rads, m[mk], part_id=pid, rot_mat=rmat,
            relief=RELIEF_FLUTED_ARMOR, seed=sd, n_lat=3, n_lon=6, sharpness=0.24,
        )

    # Bright verdigris malachite seams & crystalline crusts nestled beside the copper nuggets
    seam_defs = [
        ([(-5.2, 11.6, 4.6), (-1.4, 10.6, 6.4), (2.8, 9.4, 6.2)], 1.05, 8),
        ([(2.4, 14.6, 3.2), (4.8, 13.4, 1.4), (6.4, 9.2, 1.8)], 0.92, 9),
        ([(-3.8, 6.0, 5.2), (-0.8, 4.6, 6.8)], 0.88, 10),
    ]
    for pts, rad, pid in seam_defs:
        sc.add_spline_tube(pts, [rad * 0.7, rad, rad * 0.65], None, mat_id=m["verdigris"], part_id=pid, n_rings=7, n_sides=6)
    sc.add_crystal_prism((-3.4, 10.6, 5.2), (-0.35, 0.55, 0.75), 3.4, 1.25, m["verdigris"], part_id=11, n_sides=6)


def _build_item_ore_iron(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 24: Angular dark-basalt ore chunk embedded with heavy specular iron/hematite crystalline plates."""
    # Angular dark-basalt host ore matrix
    _add_quarried_rock_chunk(
        sc, (0.0, 9.6, -0.4), (9.0, 8.2, 7.6),
        m["abyssal_slate"], part_id=1, rot_mat=rot_y(-22.0) @ rot_z(-8.0),
        relief=RELIEF_VORONOI_BASALT, seed=41, n_lat=4, n_lon=7, sharpness=0.30,
    )
    _add_quarried_rock_chunk(
        sc, (-4.8, 6.8, -1.8), (5.8, 5.4, 5.0),
        m["granite_slate"], part_id=2, rot_mat=rot_y(28.0) @ rot_z(16.0),
        relief=RELIEF_VORONOI_BASALT, seed=47, n_lat=4, n_lon=6, sharpness=0.28,
    )

    # Heavy specular faceted iron & silver hematite crystalline plates (sharp geometric blocks!)
    plates = [
        # (center, size, bevel, rot, mat_key, part_id)
        ((1.8, 15.0, 1.6), (6.4, 5.4, 4.8), 0.75, rot_y(-24.0) @ rot_z(-22.0) @ rot_x(14.0), "iron", 3),
        ((-5.2, 11.4, 3.6), (5.4, 4.8, 4.4), 0.65, rot_y(32.0) @ rot_z(28.0) @ rot_x(-12.0), "iron", 4),
        ((5.8, 9.2, 3.2), (5.2, 4.6, 4.2), 0.65, rot_y(-38.0) @ rot_z(-16.0), "silver", 5),
        ((0.2, 6.6, 5.8), (5.6, 4.2, 4.0), 0.60, rot_x(-24.0) @ rot_y(16.0), "iron", 6),
        ((-1.8, 12.8, 4.6), (3.8, 3.4, 3.2), 0.50, rot_y(14.0) @ rot_z(-36.0), "silver", 7),
        ((-2.2, 12.2, -4.6), (5.4, 4.6, 4.0), 0.65, rot_y(44.0) @ rot_x(-20.0), "dark_steel", 8),
    ]
    for pos, sz, bev, rmat, mk, pid in plates:
        sc.add_beveled_box(
            pos, sz, bev, m[mk], part_id=pid, rot_mat=rmat,
            relief=RELIEF_FLUTED_ARMOR, top_scale=0.88,
        )

    # Gleaming silver metallic specular crystal edge prism peeking up top
    sc.add_faceted_gem(
        (2.4, 16.4, 2.2), (2.4, 2.6, 2.2), m["silver"], part_id=9,
        rot_mat=rot_z(-22.0) @ rot_y(-18.0), n_sides=6,
    )


def _build_item_ore_crimson(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 25: Jagged volcanic obsidian ore cluster pulsing with glowing crimson veins & faceted ruby spikes."""
    # Jagged volcanic obsidian host rock (RELIEF_VORONOI_BASALT swaps deep cracks to glowing crimson_core!)
    _add_quarried_rock_chunk(
        sc, (0.0, 8.6, -0.4), (8.8, 7.4, 7.2),
        m["obsidian"], part_id=1, rot_mat=rot_y(-20.0) @ rot_z(6.0),
        relief=RELIEF_VORONOI_BASALT, seed=61, n_lat=4, n_lon=7, sharpness=0.34,
    )
    _add_quarried_rock_chunk(
        sc, (-5.2, 6.2, 1.8), (5.2, 4.8, 4.8),
        m["abyssal_slate"], part_id=2, rot_mat=rot_y(25.0) @ rot_z(-16.0),
        relief=RELIEF_VORONOI_BASALT, seed=73, n_lat=3, n_lon=6, sharpness=0.32,
    )

    # Rich deep blood-ruby & crimson-metal faceted spikes bursting outward; glowing crimson_core strictly on inner veins/heart!
    spikes = [
        # (base, dir, length, radius, mat_key, part_id)
        ((0.4, 11.4, 0.8), (0.14, 0.96, 0.22), 11.4, 2.75, "blood_ruby", 3),
        ((-3.8, 10.6, 1.8), (-0.52, 0.80, 0.30), 9.8, 2.40, "crimson_metal", 4),
        ((4.4, 9.8, 1.6), (0.64, 0.72, 0.26), 9.6, 2.30, "blood_ruby", 5),
        ((1.2, 8.2, 4.4), (0.22, 0.45, 0.86), 6.4, 1.70, "crimson_core", 6),
        ((-5.8, 7.4, 2.4), (-0.78, 0.42, 0.46), 6.8, 1.80, "blood_ruby", 7),
        ((2.6, 10.2, -3.2), (0.35, 0.78, -0.52), 8.4, 2.05, "crimson_metal", 8),
        ((-1.2, 11.8, 2.4), (-0.12, 0.84, 0.52), 6.8, 1.50, "crimson_core", 9),
    ]
    for base, dvec, slen, srad, mk, pid in spikes:
        sc.add_crystal_prism(base, dvec, slen, srad, m[mk], part_id=pid, n_sides=6, tip_frac=0.38, taper=0.84)

    # Sculpted glowing crimson blood-crystal fissure vein pulsing across front obsidian matrix
    sc.add_spline_tube(
        [(-5.0, 8.6, 5.2), (-0.8, 7.0, 6.7), (3.8, 8.4, 5.5)],
        [0.45, 0.85, 0.48], None, mat_id=m["crimson_core"], part_id=10, n_rings=8, n_sides=6,
    )


def _build_item_crystal_aether(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 26: Multi-spire radiating Aether quartz crystal cluster rising from a dark astral geode base."""
    # Dark astral obsidian geode cradle base
    _add_quarried_rock_chunk(
        sc, (0.0, 4.6, 0.0), (8.6, 3.6, 7.4),
        m["obsidian"], part_id=1, rot_mat=rot_y(-16.0),
        relief=RELIEF_VORONOI_BASALT, seed=83, n_lat=3, n_lon=7, sharpness=0.28,
    )
    _add_quarried_rock_chunk(
        sc, (0.2, 6.0, 0.2), (6.4, 2.2, 5.4),
        m["aether_violet"], part_id=2, rot_mat=rot_y(24.0),
        relief=RELIEF_VORONOI_BASALT, seed=89, n_lat=3, n_lon=6, sharpness=0.24,
    )

    # Radiating multi-spire Aether crystal cluster (central glowing cyan_core + aether_cyan spires)
    spires_main = [
        # (local_base_offset, local_dir, length, radius)
        ((0.0, 0.4, 0.2), (0.06, 0.99, 0.08), 16.8, 2.85),    # idx 0 => cyan_core hero central spire!
        ((-3.0, 0.2, 1.0), (-0.36, 0.91, 0.18), 13.8, 2.35),  # tall left cyan spire
        ((3.2, 0.3, -0.4), (0.40, 0.90, -0.10), 13.2, 2.25),  # tall right cyan spire
        ((0.6, 0.0, 2.8), (0.12, 0.80, 0.58), 10.0, 1.85),    # front jutting spire
    ]
    sc.add_crystal_cluster(
        (0.0, 5.6, 0.0), spires_main,
        mat_main=m["aether_cyan"], mat_core=m["cyan_core"], part_base=3,
    )

    # Flanking iridescent aether_violet & starlight_blue outer side crystal spires
    violet_spires = [
        ((-5.2, 5.0, -0.6), (-0.70, 0.68, -0.18), 10.6, 2.05, m["aether_violet"], 8),
        ((5.4, 5.0, 1.4), (0.72, 0.64, 0.26), 10.2, 1.95, m["aether_violet"], 9),
        ((-1.8, 5.4, -2.6), (-0.28, 0.84, -0.46), 11.4, 2.00, m["starlight_blue"], 10),
    ]
    for base, dvec, slen, srad, mid, pid in violet_spires:
        sc.add_crystal_prism(base, dvec, slen, srad, mid, part_id=pid, n_sides=6, tip_frac=0.34, taper=0.86)


def _build_item_bar_copper(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 27: Chunky 3D chamfered smelted Copper Bullion Ingot with gold stamped emblem & beveled highlights."""
    R_bar = rot_y(-12.0) @ rot_x(5.0)
    c_bar = np.array([0.0, 9.6, 0.0], dtype=np.float32)

    def bp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = c_bar + R_bar @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Heavy bronze foundation plinth lip under bullion bar for chunky weight
    sc.add_beveled_box(
        bp(0.0, -4.4, 0.0), (22.0, 2.2, 13.4), 0.75,
        m["bronze"], part_id=1, rot_mat=R_bar, relief=RELIEF_NONE, top_scale=0.94,
    )
    # Main true 3D trapezoidal smelted copper ingot + raised gold bullion stamp
    sc.add_beveled_ingot(
        (float(c_bar[0]), float(c_bar[1]), float(c_bar[2])),
        length=21.0, width=12.6, height=9.4, bevel=1.9,
        mat_body=m["copper"], mat_stamp=m["gold"], part_id=2,
        rot_mat=R_bar, relief=RELIEF_FLUTED_ARMOR,
    )
    # Gold central bullion bar hallmark cross-bar & bronze recessed frame lip
    sc.add_beveled_box(
        bp(0.0, 5.25, 0.0), (5.2, 1.15, 2.4), 0.30,
        m["gold"], part_id=6, rot_mat=R_bar, top_scale=0.78,
    )
    sc.add_beveled_box(
        bp(0.0, 5.25, 0.0), (2.4, 1.15, 4.4), 0.30,
        m["gold"], part_id=7, rot_mat=R_bar, top_scale=0.78,
    )
    # Corner cast-mold bronze grip notches at both ends
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            bp(sx * 9.2, 0.2, 0.0), (1.8, 5.4, 7.6), 0.45,
            m["bronze"], part_id=8 if sx < 0 else 9, rot_mat=R_bar, top_scale=0.82,
        )


def _build_item_bar_iron(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 28: Chunky 3D chamfered forged Iron/Steel Bullion Ingot with silver top ridge & stamped anvil crest."""
    R_bar = rot_y(-12.0) @ rot_x(5.0)
    c_bar = np.array([0.0, 9.6, 0.0], dtype=np.float32)

    def bp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = c_bar + R_bar @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Dark-steel forged base bevel skirt for bold gunmetal contrast
    sc.add_beveled_box(
        bp(0.0, -4.4, 0.0), (22.0, 2.4, 13.4), 0.75,
        m["dark_steel"], part_id=1, rot_mat=R_bar, relief=RELIEF_NONE, top_scale=0.94,
    )
    # Main cool gunmetal iron beveled bullion ingot with gleaming bright silver top ridge
    sc.add_beveled_ingot(
        (float(c_bar[0]), float(c_bar[1]), float(c_bar[2])),
        length=21.0, width=12.6, height=9.4, bevel=1.9,
        mat_body=m["iron"], mat_stamp=m["silver"], part_id=2,
        rot_mat=R_bar, relief=RELIEF_FLUTED_ARMOR,
    )
    # Forged dark-steel stamped anvil/recessed bullion crest framed by gleaming silver rim
    sc.add_beveled_box(
        bp(0.0, 4.95, 0.0), (13.6, 1.00, 6.2), 0.36,
        m["dark_steel"], part_id=6, rot_mat=R_bar, top_scale=0.88,
    )
    sc.add_beveled_box(
        bp(0.0, 5.55, 0.0), (6.4, 1.15, 2.8), 0.30,
        m["silver"], part_id=7, rot_mat=R_bar, top_scale=0.80,
    )
    # 4 crisp corner forge rivets + dark steel end clasps
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            bp(sx * 9.1, 0.2, 0.0), (1.8, 5.6, 7.8), 0.45,
            m["dark_steel"], part_id=8 if sx < 0 else 9, rot_mat=R_bar, top_scale=0.80,
        )
    for idx, (sx, sz) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        sc.sculpt_ellipsoid(
            bp(sx * 7.2, 4.90, sz * 2.4), (0.90, 0.70, 0.90),
            m["silver"], part_id=10 + idx, local_rot=R_bar,
        )


def _build_item_bar_aether(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 29: Iridescent Astral Aether Bullion Ingot trimmed in gold with glowing cyan rune strip & star medallion."""
    R_bar = rot_y(-12.0) @ rot_x(5.0)
    c_bar = np.array([0.0, 9.6, 0.0], dtype=np.float32)

    def bp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = c_bar + R_bar @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Deep obsidian astral plinth lip
    sc.add_beveled_box(
        bp(0.0, -4.4, 0.0), (22.0, 2.2, 13.4), 0.75,
        m["obsidian"], part_id=1, rot_mat=R_bar, top_scale=0.94,
    )
    # Iridescent aether_violet bullion ingot with gold trim stamp
    sc.add_beveled_ingot(
        (float(c_bar[0]), float(c_bar[1]), float(c_bar[2])),
        length=21.0, width=12.6, height=9.4, bevel=1.9,
        mat_body=m["aether_violet"], mat_stamp=m["gold"], part_id=2,
        rot_mat=R_bar, relief=RELIEF_FLUTED_ARMOR,
    )
    # Ornate gold end-cap brackets clasping both short ends
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            bp(sx * 8.6, 0.2, 0.0), (2.6, 7.6, 10.6), 0.65,
            m["gold"], part_id=6 if sx < 0 else 7, rot_mat=R_bar, top_scale=0.76,
        )
    # Inlaid luminous glowing cyan_core rune strip running down top center
    sc.add_beveled_box(
        bp(0.0, 5.55, 0.0), (12.8, 0.95, 1.75), 0.25,
        m["cyan_core"], part_id=8, rot_mat=R_bar, top_scale=0.80,
    )
    # Faceted glowing star medallion centered atop the ingot
    sc.add_faceted_gem(
        bp(0.0, 6.25, 0.0), (2.6, 1.85, 2.6),
        m["cyan_core"], part_id=9, rot_mat=R_bar @ rot_y(45.0), n_sides=4,
    )
    # Glowing aether_cyan side rune inlays on front & back bevel walls
    for sz in (-1.0, 1.0):
        sc.add_beveled_box(
            bp(0.0, 0.4, sz * 5.65), (9.0, 1.45, 0.85), 0.25,
            m["aether_cyan"], part_id=10, rot_mat=R_bar,
        )


def _build_item_core_crimson(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 30: Malakor's Crimson Singularity Core — 2 interlocking obsidian & gold spiked astrolabe rings & plasma sphere."""
    cy = 12.2
    center = (0.0, cy, 0.0)

    # Outer tilted obsidian & gold gyroscopic astrolabe cage ring 1
    R1 = rot_y(24.0) @ rot_x(34.0)
    sc.add_ring_torus(center, 9.6, 1.30, m["obsidian"], part_id=1, rot_mat=R1, n_seg=28, n_sides=10, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(center, 8.6, 0.62, m["gold"], part_id=2, rot_mat=R1, n_seg=26, n_sides=8)

    # 8 gold spikes radiating symmetrically from outer ring 1
    c_arr = np.array(center, dtype=np.float32)
    for si in range(8):
        ang = si * math.tau / 8.0
        dir_l = np.array([math.cos(ang), math.sin(ang), 0.0], dtype=np.float32)
        p0 = c_arr + R1 @ (dir_l * 9.8)
        p1 = c_arr + R1 @ (dir_l * 12.6)
        sc.sculpt_capsule(
            (float(p0[0]), float(p0[1]), float(p0[2])),
            (float(p1[0]), float(p1[1]), float(p1[2])),
            1.05, 0.22, m["gold"], part_id=3,
        )

    # Inner counter-tilted interlocking astrolabe cage ring 2
    R2 = rot_y(-38.0) @ rot_x(-44.0)
    sc.add_ring_torus(center, 7.8, 1.05, m["gold"], part_id=4, rot_mat=R2, n_seg=26, n_sides=10)
    sc.add_ring_torus(center, 7.1, 0.55, m["crimson_metal"], part_id=5, rot_mat=R2, n_seg=24, n_sides=8)

    # 4 cardinal obsidian locking clasps & spikes on inner ring 2
    for si in range(4):
        ang = si * math.tau / 4.0 + math.pi * 0.25
        dir_l = np.array([math.cos(ang), math.sin(ang), 0.0], dtype=np.float32)
        p0 = c_arr + R2 @ (dir_l * 7.8)
        p1 = c_arr + R2 @ (dir_l * 10.4)
        sc.sculpt_capsule(
            (float(p0[0]), float(p0[1]), float(p0[2])),
            (float(p1[0]), float(p1[1]), float(p1[2])),
            1.05, 0.24, m["obsidian"], part_id=6,
        )

    # Blazing Crimson Singularity plasma sphere suspended inside the gyroscope
    sc.sculpt_ellipsoid(center, (4.8, 4.8, 4.8), m["crimson_core"], part_id=7, relief=RELIEF_GEL_CAUSTIC)
    # Swirling solar flame_core equatorial plasma flare & hot singularity heart
    sc.add_ring_torus(center, 4.6, 1.05, m["flame_core"], part_id=8, rot_mat=rot_x(62.0) @ rot_y(20.0), n_seg=22, n_sides=8)
    sc.add_faceted_gem(center, (3.4, 3.6, 5.2), m["flame_core"], part_id=9, rot_mat=rot_z(45.0), n_sides=6)


def _build_item_potion_mana(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 31: Faceted diamond-bellied blown-glass mana flask filled with sapphire elixir, star core & silver filigree."""
    # Core diamond blown-glass apothecary flask via lib_item_sculptor.add_potion_vessel
    sc.add_potion_vessel(
        base_pos=(0.0, 2.0, 0.0),
        height=21.2,
        body_rx=9.2,
        neck_rx=2.5,
        liquid_fill=0.76,
        mat_glass=m["glass_ice"],
        mat_liquid=m["potion_sapphire"],
        mat_cork=m["oak_wood"],
        mat_rim=m["silver"],
        part_base=1,
        shape="diamond",
    )

    # Sharp faceted octagonal diamond equatorial bevel collar emphasizing the diamond flask profile!
    sc.add_faceted_gem(
        (0.0, 9.2, 0.0), (9.4, 5.4, 7.6), m["potion_sapphire"], part_id=5,
        rot_mat=rot_y(22.5), n_sides=8,
    )

    # Glowing luminous cyan_core faceted astral star crystal proudly embossed on front & back diamond faces!
    sc.add_faceted_gem(
        (0.0, 9.2, 7.5), (3.1, 3.6, 2.3), m["cyan_core"], part_id=6,
        rot_mat=rot_z(45.0), n_sides=4,
    )
    sc.add_faceted_gem(
        (0.0, 9.2, -7.2), (2.8, 3.2, 2.1), m["cyan_core"], part_id=6,
        rot_mat=rot_z(45.0), n_sides=4,
    )

    # Silver filigree diamond shoulder & waist straps hugging the sharp diamond corners
    for side in (-1.0, 1.0):
        pid = 7 if side < 0 else 8
        sc.add_spline_tube(
            [
                (side * 4.2, 3.2, 0.0),
                (side * 9.5, 9.2, 0.0),
                (side * 4.6, 15.8, 0.0),
                (side * 2.8, 19.2, 0.0),
            ],
            [0.65, 0.88, 0.68, 0.62], None,
            mat_id=m["silver"], part_id=pid, n_rings=12, n_sides=8,
        )
        # Ornate silver scroll ear-loop at neck collar
        sc.add_spline_tube(
            [
                (side * 2.8, 19.0, 0.0),
                (side * 5.0, 18.4, 0.0),
                (side * 4.5, 16.0, 0.0),
            ],
            [0.54, 0.58, 0.42], None,
            mat_id=m["silver"], part_id=9, n_rings=8, n_sides=7,
        )

    # Bright astral aether_cyan meniscus glow ring at liquid surface
    sc.add_ring_torus(
        (0.0, 13.0, 0.0), 5.9, 0.56, m["aether_cyan"], part_id=10,
        rot_mat=rot_x(90.0), n_seg=20, n_sides=7,
    )


# ==============================================================================
# 14..22: THREE COMPLETE 3-PIECE ARMOR SETS (COPPER, VANGUARD, AETHER)
# ==============================================================================

def _build_helm_copper(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 32: Riveted hammered-copper explorer nasal kettle-helm with domed crown, flared brim, nasal bar & cheek-straps."""
    # Dark shadowed inner helmet cavity
    sc.sculpt_ellipsoid((0.0, 8.2, 0.0), (6.4, 5.2, 6.6), m["leather_dark"], part_id=1)

    # True hemispherical hammered-copper kettle dome crown (round medieval dome, zero cone!)
    sc.add_lofted_shell(
        [(0.0, 9.4, 0.0), (0.0, 14.8, 0.0), (0.0, 19.8, 0.0)],
        lambda vt, th: (
            7.8 * math.sqrt(max(0.015, 1.0 - (vt * 0.96) ** 2.15)),
            8.2 * math.sqrt(max(0.015, 1.0 - (vt * 0.96) ** 2.15)),
        ),
        m["copper"], part_id=2, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=22,
        cap_start=False, cap_end=True,
    )

    # Wide gently sloped flared explorer kettle brim
    sc.add_lofted_shell(
        [(0.0, 7.6, 0.0), (0.0, 8.8, 0.0), (0.0, 10.2, 0.0)],
        lambda vt, th: (
            11.0 - 3.1 * vt,
            11.4 - 3.1 * vt + 0.65 * max(0.0, math.sin(th)),
        ),
        m["copper"], part_id=3, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=22,
        cap_start=False, cap_end=False, double_sided=True,
    )
    # Rolled hammered bronze edge rim around kettle brim
    sc.add_ring_torus(
        (0.0, 7.6, 0.2), 11.0, 0.88, m["bronze"], part_id=4,
        rot_mat=rot_x(90.0), n_seg=24, n_sides=8,
    )

    # Raised riveted bronze sagittal comb band hugging the hemispherical dome + brass finial button
    comb_pts = [(0.0, 10.2, 8.4), (0.0, 16.6, 6.4), (0.0, 20.1, 0.0), (0.0, 16.4, -6.4), (0.0, 10.0, -8.2)]
    sc.add_spline_tube(
        comb_pts, [0.95, 1.05, 1.15, 1.05, 0.90], [0.90, 1.00, 1.10, 1.00, 0.85],
        mat_id=m["bronze"], part_id=5, n_rings=14, n_sides=8,
    )
    sc.sculpt_ellipsoid((0.0, 20.5, 0.0), (1.85, 1.25, 1.85), m["brass"], part_id=6)

    # Heavy riveted bronze brow ridge & bold vertical nasal guard bar descending down front center (+Z)
    sc.add_ring_torus(
        (0.0, 10.2, 0.0), 8.0, 0.92, m["bronze"], part_id=7,
        rot_mat=rot_x(90.0), n_seg=22, n_sides=8,
    )
    sc.add_beveled_box(
        (0.0, 5.8, 8.8), (2.7, 7.4, 1.45), 0.38,
        m["bronze"], part_id=8, rot_mat=rot_x(-8.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.84,
    )
    sc.sculpt_ellipsoid((0.0, 9.8, 9.2), (1.1, 1.1, 0.8), m["brass"], part_id=8)

    # Warm leather explorer cheek-straps hanging down both sides with brass buckle rivets
    for side in (-1.0, 1.0):
        pid = 9 if side < 0 else 10
        sc.add_spline_tube(
            [
                (side * 7.2, 8.2, 1.2),
                (side * 6.8, 4.8, 2.8),
                (side * 4.4, 2.6, 4.4),
            ],
            [1.65, 1.40, 1.05], [0.72, 0.64, 0.50],
            mat_id=m["leather_warm"], part_id=pid, n_rings=8, n_sides=8,
        )
        sc.sculpt_ellipsoid((side * 6.8, 5.2, 3.3), (0.92, 0.92, 0.80), m["brass"], part_id=11)

    # Verdigris patina rivet studs ringing the crown-brim band
    for ai in range(8):
        ang = math.radians(ai * 45.0 + 22.5)
        sc.sculpt_ellipsoid(
            (math.cos(ang) * 8.5, 10.4, math.sin(ang) * 8.7),
            (0.80, 0.80, 0.80), m["verdigris"], part_id=12,
        )


def _build_chest_copper(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 33: Sculpted copper explorer brigandine breastplate with layered pauldrons, diagonal strap & buckled tassets."""
    # Anatomical sculpted copper breastplate cuirass + gorget + belt + pauldrons
    sc.add_armor_cuirass(
        center=(0.0, 12.2, 0.0),
        width=14.8,
        height=17.4,
        depth=9.4,
        mat_plate=m["copper"],
        mat_trim=m["leather_warm"],
        mat_accent=m["brass"],
        part_base=1,
        relief=RELIEF_FLUTED_ARMOR,
        pauldron_scale=1.08,
        waist_flare=0.88,
    )

    # Second lower articulated copper pauldron lame + brass shoulder studs
    for side in (-1.0, 1.0):
        pid = 10 if side < 0 else 11
        sc.sculpt_ellipsoid(
            (side * 8.2, 15.2, 0.0), (3.1, 2.2, 3.9),
            m["bronze"], part_id=pid, local_rot=rot_z(-side * 24.0), relief=RELIEF_FLUTED_ARMOR,
        )
        sc.sculpt_ellipsoid(
            (side * 7.8, 17.6, 2.4), (0.95, 0.95, 0.85), m["brass"], part_id=12,
        )

    # Diagonal warm-leather explorer bandolier strap sweeping across the chest + brass chest clasp
    bandolier_pts = [
        (-5.6, 19.2, 1.8),
        (-2.2, 15.6, 5.4),
        (2.0, 11.4, 5.5),
        (5.4, 7.4, 3.6),
    ]
    sc.add_spline_tube(
        bandolier_pts, [1.25, 1.30, 1.25, 1.15], [0.62, 0.65, 0.62, 0.58],
        mat_id=m["leather_warm"], part_id=13, n_rings=12, n_sides=8,
    )
    sc.add_beveled_box(
        (-0.8, 14.2, 5.65), (2.6, 2.4, 1.1), 0.30,
        m["brass"], part_id=14, rot_mat=rot_z(-40.0),
    )

    # 3 buckled explorer copper & leather waist tassets hanging below belt
    for ti, tx in enumerate((-4.0, 0.0, 4.0)):
        tz = 3.6 if ti == 1 else 2.8
        sc.add_beveled_box(
            (tx, 4.6, tz), (3.4, 4.2, 1.35), 0.35,
            m["copper"] if ti == 1 else m["bronze"], part_id=15 + ti,
            rot_mat=rot_y(-tx * 4.5) @ rot_x(-10.0), relief=RELIEF_FLUTED_ARMOR,
        )
        sc.sculpt_ellipsoid((tx, 5.4, tz + 0.7), (0.65, 0.65, 0.55), m["verdigris"], part_id=18)

    # Dark leather inner neck collar liner
    sc.sculpt_ellipsoid((0.0, 20.0, 0.0), (3.4, 1.2, 3.2), m["leather_dark"], part_id=19)


def _build_greaves_copper(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 34: Paired articulated copper explorer shin-greaves & buckled leather boots with riveted knee poleyns."""
    sc.add_armor_greaves(
        center=(0.0, 11.6, 0.0),
        width=14.4,
        height=18.0,
        depth=8.8,
        mat_plate=m["copper"],
        mat_trim=m["brass"],
        mat_boot=m["leather_warm"],
        part_base=1,
        relief=RELIEF_FLUTED_ARMOR,
    )

    # Extra explorer details: dark leather boot soles, shin cinch straps, riveted bronze knee wings & copper toe caps
    leg_dx = 14.4 * 0.5 * 0.52
    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * leg_dx
        lz = 0.6 if side > 0 else -0.6
        p0 = 12 + idx * 5
        # Flared bronze knee side-wing guard & brass central rivet
        sc.sculpt_ellipsoid((lx + side * 2.1, 13.8, lz + 1.1), (1.3, 1.6, 1.5), m["bronze"], part_id=p0)
        sc.sculpt_ellipsoid((lx, 13.8, lz + 3.0), (0.85, 0.85, 0.65), m["brass"], part_id=p0 + 1)
        # Warm leather shin cinch strap with brass buckle
        sc.add_ring_torus(
            (lx, 8.6, lz), 2.55, 0.52, m["leather_warm"], part_id=p0 + 2,
            rot_mat=rot_x(90.0), n_seg=14, n_sides=7,
        )
        sc.add_beveled_box((lx + side * 2.3, 8.6, lz + 1.0), (1.2, 1.4, 0.9), 0.25, m["brass"], part_id=p0 + 3)
        # Reinforced riveted copper boot toe-cap & dark-leather sole
        sc.sculpt_ellipsoid((lx + side * 0.4, 4.1, lz + 3.8), (1.95, 1.45, 2.0), m["copper"], part_id=p0 + 4)
        sc.add_beveled_box((lx + side * 0.2, 2.6, lz + 1.6), (3.8, 1.1, 6.2), 0.30, m["leather_dark"], part_id=p0 + 4)


def _build_helm_vanguard(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 35: Horned dark-steel & crimson Dragonblood close-helm with swept dragon horns, flame T-visor & gold crest."""
    # Main sculpted Dragonblood close-helm dome & pointed knightly visor/bevor
    def _helm_r(vt: float, th: float) -> tuple[float, float]:
        # vt=0 chin/gorget, vt=0.45 fierce brow/cheekbone, vt=1.0 crowned skull apex
        if vt < 0.22:
            u = vt / 0.22
            rx = 5.6 + 1.4 * u
            rz = 6.2 + 1.8 * u
        elif vt < 0.72:
            u = (vt - 0.22) / 0.50
            rx = 7.0 + 0.6 * math.sin(u * math.pi)
            rz = 8.0 + 0.8 * math.sin(u * math.pi)
        else:
            u = (vt - 0.72) / 0.28
            rx = 7.0 * (math.cos(u * math.pi * 0.48) ** 0.72)
            rz = 8.0 * (math.cos(u * math.pi * 0.48) ** 0.72)
        # Pointed forward dragon-snout keel along +Z (sin(th) > 0)
        keel = 1.0 + 0.22 * (max(0.0, math.sin(th)) ** 2) * math.sin(vt * math.pi)
        return max(0.4, rx), max(0.4, rz * keel)

    sc.add_lofted_shell(
        [(0.0, 4.2, 0.0), (0.0, 11.4, 0.0), (0.0, 19.6, 0.0)],
        _helm_r, m["dark_steel"], part_id=1, relief=RELIEF_FLUTED_ARMOR,
        n_rings=14, n_sides=22, cap_start=True, cap_end=True,
    )

    # Armored crimson cheek-plates & fierce overhanging brow cowl
    for side in (-1.0, 1.0):
        sc.add_beveled_box(
            (side * 5.2, 8.6, 4.4), (3.4, 6.2, 4.4), 0.65,
            m["crimson_metal"], part_id=2 if side < 0 else 3,
            rot_mat=rot_y(-side * 34.0) @ rot_z(side * 8.0), relief=RELIEF_SCALES,
        )
    # Crimson armored brow ridge
    sc.add_spline_tube(
        [(-6.6, 12.6, 3.6), (-3.2, 13.8, 7.8), (0.0, 12.8, 9.2), (3.2, 13.8, 7.8), (6.6, 12.6, 3.6)],
        [1.1, 1.3, 1.45, 1.3, 1.1], None, mat_id=m["crimson_metal"], part_id=4, n_rings=12, n_sides=8,
    )

    # Burnished gold sagittal dragon-crest ridge sweeping over skull + throat gorget ring
    crest_pts = [(0.0, 13.2, 8.8), (0.0, 19.4, 4.8), (0.0, 21.4, -0.4), (0.0, 18.6, -6.2), (0.0, 11.0, -8.2)]
    sc.add_spline_tube(
        crest_pts, [0.85, 1.15, 1.35, 1.10, 0.80], [1.25, 1.85, 2.05, 1.65, 1.05],
        mat_id=m["gold"], part_id=5, n_rings=14, n_sides=8,
    )
    sc.add_ring_torus(
        (0.0, 4.4, 0.2), 6.2, 1.05, m["gold"], part_id=6, rot_mat=rot_x(90.0), n_seg=20, n_sides=8,
    )

    # Recessed dark obsidian visor well + blazing protruding flame_core T-visor slit!
    sc.add_beveled_box(
        (0.0, 10.6, 8.6), (7.8, 3.8, 2.4), 0.45, m["obsidian"], part_id=7,
    )
    # Glowing fierce V-angled eye slits (cleanly proud of snout keel so they burn vividly!)
    sc.add_spline_tube(
        [(-3.7, 12.1, 9.2), (-1.4, 11.4, 10.1), (0.0, 11.2, 10.35), (1.4, 11.4, 10.1), (3.7, 12.1, 9.2)],
        [0.62, 0.78, 0.82, 0.78, 0.62], None, mat_id=m["flame_core"], part_id=8, n_rings=10, n_sides=6,
    )
    # Glowing vertical T-visor breather slit
    sc.sculpt_capsule(
        (0.0, 11.2, 10.35), (0.0, 6.8, 9.95), 0.75, 0.44, m["flame_core"], part_id=8,
    )
    # Gold visor cheek trim framing the glowing slit
    for side in (-1.0, 1.0):
        sc.sculpt_capsule(
            (side * 1.3, 6.8, 9.6), (side * 4.4, 10.2, 8.6),
            0.52, 0.58, m["gold"], part_id=9,
        )

    # Twin bold dramatic swept dragon horns with burnished gold socket collars
    for side in (-1.0, 1.0):
        pid = 10 if side < 0 else 11
        h_pts = [
            (side * 5.6, 15.0, 0.6),
            (side * 10.6, 16.4, -0.6),
            (side * 13.8, 20.2, 0.8),
            (side * 12.0, 23.8, 2.8),
        ]
        sc.add_spline_tube(
            h_pts, [2.45, 1.85, 1.15, 0.28], [2.15, 1.60, 1.00, 0.25],
            mat_id=m["obsidian"], part_id=pid, relief=RELIEF_BONE_VEIN,
            n_rings=12, n_sides=10, ridge_amp=0.12, ridge_freq=5,
        )
        sc.add_ring_torus(
            (side * 6.8, 15.5, 0.2), 2.45, 0.72, m["gold"], part_id=pid + 2,
            rot_mat=rot_y(90.0) @ rot_x(side * 18.0), n_seg=14, n_sides=8,
        )


def _build_armor_vanguard(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 13: Fluted crimson & obsidian Dragonblood Vanguard cuirass with spiked pauldrons, dragon medallion & ember heart."""
    # Heroic dragon-scale crimson breastplate cuirass + gold gorget/belt + massive pauldrons
    sc.add_armor_cuirass(
        center=(0.0, 12.2, 0.0),
        width=15.6,
        height=17.8,
        depth=9.8,
        mat_plate=m["crimson_metal"],
        mat_trim=m["gold"],
        mat_accent=m["obsidian"],
        part_base=1,
        relief=RELIEF_SCALES,
        pauldron_scale=1.18,
        waist_flare=0.90,
    )

    # Layered obsidian ribbed abdomen plates & dark-steel upper pauldron carapaces
    for ri, ry in enumerate((9.2, 11.0)):
        sc.add_beveled_box(
            (0.0, ry, 4.4), (7.6 - ri * 0.8, 1.75, 2.2), 0.35,
            m["obsidian"], part_id=10 + ri, relief=RELIEF_FLUTED_ARMOR,
        )

    # Spiked dragon-wing pauldrons (obsidian upper crest + twin sharp outward dragon spikes!)
    for side in (-1.0, 1.0):
        pid = 12 if side < 0 else 13
        sc.sculpt_ellipsoid(
            (side * 8.4, 18.2, 0.0), (3.8, 2.4, 4.2),
            m["obsidian"], part_id=pid, local_rot=rot_z(-side * 24.0), relief=RELIEF_SCALES,
        )
        # Upper outer curved dragon shoulder spike
        sc.add_spline_tube(
            [
                (side * 9.0, 19.2, 0.2),
                (side * 11.8, 21.4, 0.0),
                (side * 13.4, 23.2, 0.6),
            ],
            [1.35, 0.78, 0.22], None, mat_id=m["gold"], part_id=pid + 2, n_rings=8, n_sides=8,
        )
        # Lower flanking dark-steel pauldron spur
        sc.sculpt_capsule(
            (side * 9.4, 15.8, 0.4), (side * 12.6, 17.2, 0.8),
            1.15, 0.24, m["dark_steel"], part_id=pid + 4,
        )
        # Gold pectoral dragon-rib chevron sweeping from shoulders to sternum
        sc.add_spline_tube(
            [(side * 6.2, 18.4, 2.8), (side * 3.2, 16.0, 5.4), (0.0, 14.6, 5.9)],
            [0.82, 0.78, 0.68], None, mat_id=m["gold"], part_id=18, n_rings=8, n_sides=7,
        )

    # Golden sternum dragon-medallion housing glowing flame_core ember heart!
    sc.add_ring_torus(
        (0.0, 14.8, 5.75), 2.55, 0.72, m["gold"], part_id=19, n_seg=18, n_sides=8,
    )
    sc.add_faceted_gem(
        (0.0, 14.8, 6.45), (2.05, 2.35, 1.75), m["flame_core"], part_id=20,
        rot_mat=rot_z(45.0), n_sides=6,
    )

    # Pointed spiked crimson & obsidian dragon fauld tassets
    for ti, tx in enumerate((-4.2, 0.0, 4.2)):
        tz = 4.0 if ti == 1 else 3.0
        sc.add_beveled_box(
            (tx, 4.6, tz), (3.4, 4.4, 1.45), 0.35,
            m["obsidian"] if ti == 1 else m["crimson_metal"], part_id=21 + ti,
            rot_mat=rot_y(-tx * 4.5) @ rot_x(-10.0), relief=RELIEF_SCALES, top_scale=1.18,
        )
        sc.sculpt_capsule((tx, 3.0, tz + 0.6), (tx, 1.9, tz + 0.9), 0.72, 0.22, m["gold"], part_id=24)


def _build_greaves_vanguard(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 36: Paired clawed dragon-knight steel & crimson greaves with flared spiked knee-guards."""
    sc.add_armor_greaves(
        center=(0.0, 11.6, 0.0),
        width=14.8,
        height=18.2,
        depth=9.0,
        mat_plate=m["dark_steel"],
        mat_trim=m["gold"],
        mat_boot=m["obsidian"],
        part_base=1,
        relief=RELIEF_FLUTED_ARMOR,
    )

    leg_dx = 14.8 * 0.5 * 0.52
    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * leg_dx
        lz = 0.6 if side > 0 else -0.6
        p0 = 12 + idx * 6
        # Crimson armored shin ridge keel & thigh plate overlay
        sc.add_beveled_box(
            (lx, 9.2, lz + 2.3), (2.2, 6.2, 1.6), 0.40,
            m["crimson_metal"], part_id=p0, relief=RELIEF_SCALES, top_scale=0.84,
        )
        # Flared spiked gold & crimson dragon knee-guards
        sc.add_beveled_box(
            (lx, 14.0, lz + 3.0), (3.6, 3.4, 2.2), 0.50,
            m["crimson_metal"], part_id=p0 + 1, rot_mat=rot_z(45.0),
        )
        # Sharp gold upward knee-spike + outward knee wing
        sc.sculpt_capsule(
            (lx, 14.4, lz + 3.5), (lx, 17.0, lz + 4.3), 0.95, 0.22, m["gold"], part_id=p0 + 2,
        )
        sc.sculpt_capsule(
            (lx + side * 1.8, 13.8, lz + 1.4), (lx + side * 4.2, 15.2, lz + 1.8),
            0.92, 0.24, m["gold"], part_id=p0 + 3,
        )
        # 3 gleaming silver dragon toe-claws tipping each armored sabaton boot
        for ci, c_dx in enumerate((-1.1, 0.0, 1.1)):
            sc.sculpt_capsule(
                (lx + side * 0.3 + c_dx * 0.85, 3.8, lz + 4.0),
                (lx + side * 0.5 + c_dx * 1.15, 2.7, lz + 5.9 + (0.45 if ci == 1 else 0.0)),
                0.56, 0.16, m["silver"], part_id=p0 + 4,
            )


def _build_helm_aether(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 37: Winged celestial Aether Starlight Valkyrie diadem-helm with starlight ear-wings & glowing brow gem."""
    # Sleek sculpted open-face Valkyrie crown-helm dome
    sc.add_lofted_shell(
        [(0.0, 6.6, -0.4), (0.0, 12.6, -0.2), (0.0, 19.8, 0.0)],
        lambda vt, th: (
            6.8 * (0.86 + 0.18 * math.sin(vt * math.pi)) * (math.cos(max(0.0, vt - 0.50) * math.pi * 0.92) ** 0.72),
            7.4 * (0.86 + 0.18 * math.sin(vt * math.pi)) * (math.cos(max(0.0, vt - 0.50) * math.pi * 0.92) ** 0.72),
        ),
        m["aether_violet"], part_id=1, relief=RELIEF_FLUTED_ARMOR,
        n_rings=14, n_sides=20, cap_start=True, cap_end=True,
        cutout_fn=lambda vt, th: (vt < 0.42 and math.sin(th) > 0.38),
        double_sided=True,
    )

    # Swept silver Valkyrie cheek-guards framing the open face
    for side in (-1.0, 1.0):
        pid = 2 if side < 0 else 3
        sc.add_spline_tube(
            [
                (side * 6.5, 11.4, 1.8),
                (side * 5.8, 7.6, 4.4),
                (side * 3.4, 4.6, 6.2),
                (side * 1.6, 3.8, 6.8),
            ],
            [1.65, 1.45, 1.05, 0.42], [0.75, 0.68, 0.55, 0.30],
            mat_id=m["silver"], part_id=pid, n_rings=10, n_sides=8,
        )

    # Ornate golden celestial brow diadem arch rising to a sharp forehead tiara peak
    sc.add_spline_tube(
        [
            (-6.8, 12.2, 2.2),
            (-3.8, 13.6, 6.4),
            (0.0, 16.4, 7.8),
            (3.8, 13.6, 6.4),
            (6.8, 12.2, 2.2),
        ],
        [0.95, 1.10, 1.45, 1.10, 0.95], [0.75, 0.85, 1.05, 0.85, 0.75],
        mat_id=m["gold"], part_id=4, n_rings=14, n_sides=8,
    )
    # Slender gold & silver celestial crown crest arching over top
    sc.add_spline_tube(
        [(0.0, 16.4, 7.6), (0.0, 20.8, 3.2), (0.0, 21.4, -1.8), (0.0, 17.0, -6.6)],
        [0.72, 1.05, 0.95, 0.65], [1.0, 1.45, 1.30, 0.85],
        mat_id=m["gold"], part_id=5, n_rings=10, n_sides=8,
    )

    # Glowing faceted cyan_core celestial brow gem nestled at tiara peak
    sc.add_faceted_gem(
        (0.0, 15.6, 8.2), (2.05, 2.55, 1.65), m["cyan_core"], part_id=6,
        rot_mat=rot_x(-12.0), n_sides=6,
    )
    # Gold side gem bezel claws
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((side * 1.9, 15.2, 7.8), (0.65, 0.95, 0.65), m["gold"], part_id=7)

    # Swept feathered starlight Valkyrie ear-wings fanning generously on BOTH temples!
    for side in (-1.0, 1.0):
        p_base = 10 if side < 0 else 20
        # Gold sculpted wing-clasp rosette at temple
        sc.sculpt_ellipsoid((side * 6.8, 12.6, 1.2), (1.4, 1.8, 1.6), m["gold"], part_id=p_base)
        _add_scaled_feathered_wing(
            sc,
            root=(side * 6.8, 12.6, 0.8),
            shoulder=(side * 10.4, 16.4, -0.6),
            tip=(side * 13.4, 22.0, -2.0),
            side=side,
            mat_covert=m["gold"],
            mat_primary=m["paladin_ivory"],
            mat_tip=m["aether_cyan"],
            part_base=p_base + 1,
            n_feathers=6,
            feather_len=8.4,
            feather_width=2.05,
            arm_r=0.92,
            down_vec=(side * 0.42, -0.88, -0.22),
            normal_hint=(0.0, 0.16, 0.98),
        )


def _build_chest_aether(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 38: Astral Starlight plate-mantle with brocade cuirass, crystal shoulder spikes, star core & draped cape collar."""
    # Royal astral-brocade cuirass with gold filigree gorget/belt & winged shoulder mantles
    sc.add_armor_cuirass(
        center=(0.0, 11.8, 0.0),
        width=15.0,
        height=17.4,
        depth=9.4,
        mat_plate=m["aether_violet"],
        mat_trim=m["gold"],
        mat_accent=m["aether_cyan"],
        part_base=1,
        relief=RELIEF_BROCADE,
        pauldron_scale=1.08,
        waist_flare=0.86,
    )

    # Draped high celestial cape collar arching gracefully behind neck (`add_billowing_cloth`)
    sc.add_billowing_cloth(
        top_pts=[(-7.2, 22.8, -3.8), (-3.8, 24.0, -5.2), (0.0, 24.4, -5.6), (3.8, 24.0, -5.2), (7.2, 22.8, -3.8)],
        bot_pts=[(-7.6, 15.2, -2.2), (-4.0, 14.4, -3.6), (0.0, 14.2, -4.0), (4.0, 14.4, -3.6), (7.6, 15.2, -2.2)],
        mat_id=m["starlight_blue"], part_id=10, relief=RELIEF_BROCADE,
        belly=1.8, belly_dir=(0.0, 0.2, -1.0), pleat_amp=0.65, pleat_freq=3,
        tatter_amp=0.0, n_u=12, n_v=8, trim_mat=m["gold"],
    )

    # Floating / perched faceted crystal shoulder spikes atop BOTH pauldrons
    for side in (-1.0, 1.0):
        pid = 11 if side < 0 else 14
        # Gold crystalline socket cradle
        sc.sculpt_ellipsoid(
            (side * 8.4, 17.6, 0.2), (2.8, 1.5, 2.8), m["gold"], part_id=pid,
            local_rot=rot_z(-side * 24.0),
        )
        # Tall outer aether_cyan crystal spire
        sc.add_crystal_prism(
            (side * 8.8, 18.0, 0.2), (side * 0.56, 0.80, 0.16),
            6.8, 1.65, m["aether_cyan"], part_id=pid + 1, n_sides=6,
        )
        # Glowing inner cyan_core companion shard
        sc.add_crystal_prism(
            (side * 7.8, 18.2, 1.2), (side * 0.34, 0.90, 0.28),
            4.8, 1.15, m["cyan_core"], part_id=pid + 2, n_sides=6,
        )

    # Glowing sternum star crystal framed by golden 4-point celestial sunburst rays
    sc.add_faceted_gem(
        (0.0, 14.4, 5.8), (2.25, 2.75, 1.65), m["cyan_core"], part_id=17,
        rot_mat=rot_z(45.0), n_sides=4,
    )
    for ray_dir in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        sc.sculpt_capsule(
            (ray_dir[0] * 1.4, 14.4 + ray_dir[1] * 1.6, 5.45),
            (ray_dir[0] * 4.4, 14.4 + ray_dir[1] * 4.2, 5.15),
            0.62, 0.18, m["gold"], part_id=18,
        )

    # Silver-trimmed astral waist sash & pointed celestial diamond tasset tabard
    sc.add_beveled_box(
        (0.0, 4.6, 3.9), (4.4, 4.8, 1.35), 0.35,
        m["starlight_blue"], part_id=19, rot_mat=rot_x(-8.0), relief=RELIEF_BROCADE, top_scale=1.22,
    )
    sc.add_spline_tube(
        [(-2.4, 6.8, 4.3), (0.0, 2.2, 4.9), (2.4, 6.8, 4.3)],
        [0.48, 0.62, 0.48], None, mat_id=m["gold"], part_id=20, n_rings=8, n_sides=6,
    )


def _build_greaves_aether(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 39: Paired winged astral silver-violet greaves with tiny glowing cyan ankle wings."""
    sc.add_armor_greaves(
        center=(0.0, 11.6, 0.0),
        width=14.4,
        height=18.0,
        depth=8.8,
        mat_plate=m["aether_violet"],
        mat_trim=m["gold"],
        mat_boot=m["silver"],
        part_base=1,
        relief=RELIEF_FLUTED_ARMOR,
    )

    leg_dx = 14.4 * 0.5 * 0.52
    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * leg_dx
        lz = 0.6 if side > 0 else -0.6
        p0 = 12 + idx * 7
        # Gleaming silver vertical shin filigree keel
        sc.sculpt_capsule(
            (lx, 5.4, lz + 2.6), (lx, 13.0, lz + 2.7), 0.72, 0.95, m["silver"], part_id=p0,
        )
        # Tiny glowing cyan_core star gem set in each golden knee poleyn
        sc.add_faceted_gem(
            (lx, 13.8, lz + 3.1), (1.15, 1.45, 1.0), m["cyan_core"], part_id=p0 + 1,
            rot_mat=rot_z(45.0), n_sides=4,
        )
        # Swept tiny glowing cyan_core & aether_cyan feathered ankle wings on outer ankles!
        _add_scaled_feathered_wing(
            sc,
            root=(lx + side * 2.2, 6.2, lz + 0.2),
            shoulder=(lx + side * 4.8, 8.2, lz - 1.2),
            tip=(lx + side * 6.8, 10.6, lz - 2.4),
            side=side,
            mat_covert=m["gold"],
            mat_primary=m["aether_cyan"],
            mat_tip=m["cyan_core"],
            part_base=p0 + 2,
            n_feathers=4,
            feather_len=3.8,
            feather_width=1.05,
            arm_r=0.55,
            down_vec=(side * 0.28, -0.72, -0.62),
            normal_hint=(0.0, 0.20, 0.98),
        )


# ==============================================================================
# 23..27: ICONIC ACCESSORIES (HERMES BOOTS, CLOUD BOTTLE, DASH SHIELD, MANA FLOWER, WARRIOR EMBLEM)
# ==============================================================================

def _build_acc_hermes_boots(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 40: Iconic emerald & leather winged sprint boot with upturned elfin toe, gold buckle & white-gold Hermes wings."""
    # Grounded dark-leather stacked heel & curved sprint sole
    sc.add_beveled_box(
        (-1.8, 3.0, 0.2), (6.0, 2.2, 5.8), 0.55,
        m["leather_dark"], part_id=1, rot_mat=rot_y(-8.0),
    )
    sc.add_spline_tube(
        [(-4.2, 3.0, 0.2), (1.0, 2.8, 0.4), (6.2, 3.8, 0.6), (9.2, 6.2, 0.8)],
        [2.5, 2.3, 1.9, 0.9], [1.15, 1.05, 0.95, 0.65],
        mat_id=m["leather_dark"], part_id=2, n_rings=10, n_sides=10,
    )

    # Sculpted emerald leather boot foot sweeping forward into perky curled elfin toe!
    sc.add_spline_tube(
        [
            (-3.4, 6.2, 0.2),
            (0.8, 5.6, 0.4),
            (5.4, 5.5, 0.6),
            (8.8, 7.4, 0.9),
            (9.8, 10.6, 1.1),
        ],
        [3.60, 3.50, 3.00, 1.95, 0.56],
        [3.40, 3.25, 2.75, 1.80, 0.52],
        mat_id=m["emerald"], part_id=3, relief=RELIEF_BROCADE, n_rings=14, n_sides=14,
    )
    # Gleaming gold elfin toe-tip cap
    sc.sculpt_ellipsoid((9.7, 10.3, 1.1), (1.15, 1.15, 1.05), m["gold"], part_id=3)

    # Tall sleek upright sculpted emerald sprint-boot calf shaft
    sc.add_lofted_shell(
        [(-1.8, 6.4, 0.0), (-2.0, 12.8, -0.2), (-2.2, 18.8, -0.3)],
        lambda vt, th: (
            3.30 + 0.95 * vt,
            3.40 + 0.85 * vt,
        ),
        m["emerald"], part_id=4, relief=RELIEF_BROCADE, n_rings=10, n_sides=16,
        cap_start=True, cap_end=False,
    )

    # Turned-down folded warm-leather explorer cuff at boot top + recessed dark interior
    sc.add_lofted_shell(
        [(-2.1, 16.4, -0.2), (-2.2, 18.8, -0.3), (-2.2, 21.2, -0.3)],
        lambda vt, th: (
            4.65 + 0.45 * math.sin(vt * math.pi),
            4.55 + 0.45 * math.sin(vt * math.pi),
        ),
        m["leather_warm"], part_id=5, relief=RELIEF_NONE, n_rings=8, n_sides=16,
        cap_start=True, cap_end=True,
    )
    sc.sculpt_ellipsoid((-2.2, 21.0, -0.3), (3.4, 1.0, 3.3), m["leather_dark"], part_id=6)
    # Gold piping ring along lower cuff hem
    sc.add_ring_torus(
        (-2.1, 16.5, -0.2), 4.55, 0.58, m["gold"], part_id=7,
        rot_mat=rot_x(90.0), n_seg=18, n_sides=8,
    )

    # Warm-leather ankle cinch strap & gleaming gold sprint buckle across vamp
    sc.add_ring_torus(
        (-0.8, 8.8, 0.2), 3.75, 0.72, m["leather_warm"], part_id=8,
        rot_mat=rot_x(76.0) @ rot_z(-18.0), n_seg=18, n_sides=8,
    )
    sc.add_beveled_box(
        (2.8, 8.6, 2.7), (2.6, 2.6, 1.45), 0.35,
        m["gold"], part_id=9, rot_mat=rot_y(-24.0) @ rot_z(-14.0),
    )

    # Lush fanned white-gold feathered Hermes wings sweeping back & up from BOTH sides of the ankle!
    sc.sculpt_ellipsoid((-2.4, 13.0, 3.6), (1.5, 1.6, 1.2), m["gold"], part_id=10)
    _add_scaled_feathered_wing(
        sc,
        root=(-2.6, 13.0, 3.6),
        shoulder=(-7.4, 17.2, 3.2),
        tip=(-12.4, 22.0, 2.2),
        side=-1.0,
        mat_covert=m["gold"],
        mat_primary=m["paladin_ivory"],
        mat_tip=m["gold"],
        part_base=11,
        n_feathers=6,
        feather_len=9.2,
        feather_width=2.15,
        arm_r=0.92,
        down_vec=(-0.56, -0.82, -0.08),
        normal_hint=(0.05, 0.12, 0.99),
    )
    # Matching back-side (-Z) Hermes wing peeking gracefully behind heel
    _add_scaled_feathered_wing(
        sc,
        root=(-2.6, 13.0, -3.6),
        shoulder=(-7.2, 17.0, -3.4),
        tip=(-11.8, 21.6, -2.6),
        side=-1.0,
        mat_covert=m["gold"],
        mat_primary=m["paladin_ivory"],
        mat_tip=m["gold"],
        part_base=19,
        n_feathers=6,
        feather_len=8.4,
        feather_width=1.95,
        arm_r=0.84,
        down_vec=(-0.56, -0.82, 0.08),
        normal_hint=(0.05, 0.12, -0.99),
    )


def _build_acc_cloud_bottle(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 41: Corked crystal apothecary bottle housing a swirling 3-puff cumulus cloud & glowing lightning spark."""
    # Grounded silver chalice foot-ring & crystal glass bottle base
    sc.add_ring_torus(
        (0.0, 2.6, 0.0), 6.2, 0.85, m["silver"], part_id=1,
        rot_mat=rot_x(90.0), n_seg=22, n_sides=8,
    )
    sc.add_lofted_shell(
        [(0.0, 2.2, 0.0), (0.0, 4.6, 0.0), (0.0, 6.6, 0.0)],
        lambda vt, th: (5.8 + 2.8 * math.sin(vt * math.pi * 0.55), 5.6 + 2.6 * math.sin(vt * math.pi * 0.55)),
        m["starlight_blue"], part_id=2, relief=RELIEF_GEL_CAUSTIC, n_rings=8, n_sides=20, cap_start=True, cap_end=False,
    )

    # Deep sky-blue inner glass bottle backdrop so pure white cumulus cloud POPS with razor contrast!
    sc.add_lofted_shell(
        [(0.0, 6.0, 0.0), (0.0, 10.4, 0.0), (0.0, 15.0, 0.0), (0.0, 18.6, 0.0)],
        lambda vt, th: (
            (8.6 * (1.0 - 0.14 * abs(vt - 0.34)) if vt < 0.70 else 2.6 + 5.0 * (1.0 - (vt - 0.70) / 0.30)),
            (8.2 * (1.0 - 0.14 * abs(vt - 0.34)) if vt < 0.70 else 2.5 + 4.8 * (1.0 - (vt - 0.70) / 0.30)),
        ),
        m["starlight_blue"], part_id=3, relief=RELIEF_GEL_CAUSTIC, n_rings=14, n_sides=22,
        cap_start=False, cap_end=True,
        # Clear front viewing window on belly (`vt < 0.60`, front arc `sin(th) > 0.56` so side profile stays plump!)
        cutout_fn=lambda vt, th: (vt < 0.60 and math.sin(th) > 0.56),
        double_sided=True,
    )

    # Crystal glass upper shoulders & sleek apothecary bottle neck (`glass_ice`)
    sc.add_lofted_shell(
        [(0.0, 14.4, 0.0), (0.0, 16.4, 0.0), (0.0, 19.0, 0.0)],
        lambda vt, th: (
            7.4 * (1.0 - vt) + 2.7 * vt,
            7.1 * (1.0 - vt) + 2.6 * vt,
        ),
        m["glass_ice"], part_id=4, relief=RELIEF_NONE, n_rings=8, n_sides=18, cap_start=False, cap_end=True,
    )

    # Silver filigree neck collar rim & slender side framing ribs
    sc.add_ring_torus(
        (0.0, 18.9, 0.0), 3.1, 0.85, m["silver"], part_id=5,
        rot_mat=rot_x(90.0), n_seg=20, n_sides=8,
    )
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [(side * 6.0, 2.8, 0.0), (side * 8.9, 10.2, 0.0), (side * 6.6, 15.0, 0.0), (side * 3.0, 18.8, 0.0)],
            [0.58, 0.72, 0.62, 0.52], None, mat_id=m["silver"], part_id=6, n_rings=10, n_sides=7,
        )

    # Tall warm tapered oak-wood cork stopper
    sc.sculpt_capsule(
        (0.0, 19.0, 0.0), (0.0, 23.2, 0.0),
        2.15, 2.80, m["oak_wood"], part_id=7, flat_caps=True, relief=RELIEF_BARK,
    )

    # Sculpted fluffy 3-puff swirling cumulus cloud popping cleanly inside the sky-blue bottle!
    cloud_puffs = [
        # (center, radii, mat_key, part_id)
        ((0.0, 12.2, 2.5), (3.9, 3.4, 3.5), "paladin_ivory", 8),     # tall central cumulus crown puff
        ((-3.5, 10.2, 2.8), (3.3, 2.7, 3.0), "paladin_ivory", 9),    # left cumulus puff
        ((3.5, 10.5, 2.6), (3.2, 2.6, 2.9), "paladin_ivory", 10),    # right cumulus puff
        ((-1.2, 8.2, 3.2), (3.5, 1.9, 2.6), "glass_ice", 11),        # softly shaded cloud underbelly
        ((2.2, 8.3, 2.8), (2.9, 1.8, 2.4), "glass_ice", 12),         # right shaded cloud underbelly
    ]
    for pos, rads, mk, pid in cloud_puffs:
        sc.sculpt_ellipsoid(pos, rads, m[mk], part_id=pid)

    # Swirling soft wind-wisp tail curling beneath cloud puffs
    sc.add_spline_tube(
        [(-5.0, 8.0, 3.6), (-1.4, 5.8, 5.0), (3.4, 6.4, 4.6), (5.2, 8.6, 3.4)],
        [0.52, 0.80, 0.68, 0.40], None, mat_id=m["glass_ice"], part_id=13, n_rings=10, n_sides=7,
    )

    # Glowing bright cyan_core miniature lightning bolt spark crackling below the cloud!
    sc.add_spline_tube(
        [(0.9, 11.4, 5.6), (-1.1, 9.0, 6.3), (1.3, 8.4, 6.4), (-0.8, 5.8, 5.9)],
        [0.64, 0.82, 0.78, 0.42], None, mat_id=m["cyan_core"], part_id=14, n_rings=8, n_sides=6,
    )

    # Glossy crystal highlight arc along left glass wall
    sc.add_spline_tube(
        [(-5.8, 15.2, 4.4), (-7.0, 12.2, 5.2), (-6.4, 8.0, 5.4)],
        [0.52, 0.68, 0.42], None, mat_id=m["glass_ice"], part_id=15, n_rings=8, n_sides=6,
    )


def _build_acc_dash_shield(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 42: Sculpted Demon/Cthulhu ramming kite-shield with curved silver bull horns & menacing fanged maw relief."""
    # Bold cambered 3D dragon-scaled crimson kite-shield with sleek forged iron border trim
    sc.add_shield_crest(
        center=(0.0, 11.0, -0.6),
        width=16.0,
        height=18.2,
        thickness=1.35,
        curve_depth=3.2,
        mat_face=m["crimson_metal"],
        mat_trim=m["iron"],
        mat_boss=m["crimson_metal"],
        part_base=1,
        shape="kite",
        relief=RELIEF_SCALES,
    )

    # Fierce curved silver & ivory bull horns erupting grandly from upper shield corners
    for side in (-1.0, 1.0):
        pid = 5 if side < 0 else 6
        horn_pts = [
            (side * 6.0, 18.6, 0.6),
            (side * 10.8, 19.6, 1.6),
            (side * 13.4, 21.8, 3.0),
            (side * 11.4, 24.2, 4.2),
        ]
        sc.add_spline_tube(
            horn_pts, [2.05, 1.50, 0.92, 0.24], [1.80, 1.32, 0.82, 0.22],
            mat_id=m["silver"], part_id=pid, relief=RELIEF_BONE_VEIN,
            n_rings=10, n_sides=10, ridge_amp=0.10, ridge_freq=5,
        )
        # Heavy iron horn socket collar
        sc.add_ring_torus(
            (side * 6.8, 18.8, 0.9), 2.15, 0.68, m["iron"], part_id=pid + 2,
            rot_mat=rot_y(90.0) @ rot_x(side * 18.0), n_seg=14, n_sides=8,
        )

    # Menacing grinning fanged demon maw relief across the crimson front boss!
    # Wide dark recessed obsidian crescent mouth cavity
    sc.sculpt_ellipsoid((0.0, 10.6, 3.2), (5.0, 3.4, 1.7), m["obsidian"], part_id=9)
    # Raised crimson armored upper brow lip & lower jaw ridge (no bulky grey circle!)
    sc.add_spline_tube(
        [(-5.2, 11.4, 3.2), (-2.6, 13.8, 4.1), (0.0, 14.2, 4.3), (2.6, 13.8, 4.1), (5.2, 11.4, 3.2)],
        [0.85, 1.05, 1.15, 1.05, 0.85], None, mat_id=m["iron"], part_id=10, n_rings=10, n_sides=8,
    )
    sc.add_spline_tube(
        [(-4.6, 10.0, 3.2), (-2.2, 7.6, 4.0), (0.0, 7.2, 4.2), (2.2, 7.6, 4.0), (4.6, 10.0, 3.2)],
        [0.75, 0.92, 1.00, 0.92, 0.75], None, mat_id=m["iron"], part_id=11, n_rings=10, n_sides=8,
    )
    # Bold chunky upper demon fangs (4 clean crisp teeth that read unmistakably at 32x32!)
    upper_fangs = [
        (-3.2, 13.2, 4.1, -2.5, 10.2, 5.2, 1.05, "ivory_bone"),
        (-1.0, 13.6, 4.4, -0.8, 11.0, 5.3, 0.82, "silver"),
        (1.0, 13.6, 4.4, 0.8, 11.0, 5.3, 0.82, "silver"),
        (3.2, 13.2, 4.1, 2.5, 10.2, 5.2, 1.05, "ivory_bone"),
    ]
    for fi, (x0, y0, z0, x1, y1, z1, r0, mk) in enumerate(upper_fangs):
        sc.sculpt_capsule((x0, y0, z0), (x1, y1, z1), r0, 0.18, m[mk], part_id=12 + fi)
    # 3 bold upturned lower fangs snapping up between upper canines
    lower_fangs = [
        (-2.2, 7.9, 4.1, -1.8, 10.2, 5.1, 0.90, "ivory_bone"),
        (0.0, 7.5, 4.3, 0.0, 10.2, 5.2, 0.85, "silver"),
        (2.2, 7.9, 4.1, 1.8, 10.2, 5.1, 0.90, "ivory_bone"),
    ]
    for fi, (x0, y0, z0, x1, y1, z1, r0, mk) in enumerate(lower_fangs):
        sc.sculpt_capsule((x0, y0, z0), (x1, y1, z1), r0, 0.18, m[mk], part_id=16 + fi)

    # Twin sinister gleaming blood-ruby demon eyes above the grinning maw + iron ramming bottom keel
    for side in (-1.0, 1.0):
        sc.add_faceted_gem(
            (side * 3.0, 16.0, 3.6), (1.65, 1.15, 1.25), m["blood_ruby"], part_id=19,
            rot_mat=rot_z(-side * 24.0), n_sides=6,
        )
    sc.sculpt_capsule((0.0, 6.8, 3.8), (0.0, 2.2, 2.9), 1.05, 0.50, m["iron"], part_id=20)


def _build_acc_mana_flower(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 43: Blooming 6-petal glowing azure-violet arcane lotus opening around sapphire crystal stamen & emerald calyx."""
    # Tilt lotus blossom gracefully forward so corolla & glowing crystal stamen face camera heroically
    R_fl = rot_x(26.0)
    c_fl = np.array([0.0, 11.0, 0.2], dtype=np.float32)

    def fp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = c_fl + R_fl @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    def fd(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_fl @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Curved botanical forest-leaf stem & swollen emerald flower receptacle at bottom
    sc.add_spline_tube(
        [(0.0, 1.8, -1.6), (0.2, 4.8, -1.2), (0.0, 8.6, -0.5)],
        [1.15, 1.25, 2.35], None, mat_id=m["forest_leaf"], part_id=1, relief=RELIEF_BARK, n_rings=8, n_sides=10,
    )
    sc.sculpt_ellipsoid(fp(0.0, -1.8, 0.0), (3.4, 2.2, 3.4), m["emerald"], part_id=2, local_rot=R_fl)

    # 5 radiating sculpted emerald calyx leaves cradling the lotus underside
    for ci in range(5):
        ang = math.radians(ci * 72.0 + 18.0)
        ca, sa = math.cos(ang), math.sin(ang)
        _add_curved_petal(
            sc,
            root=fp(ca * 1.8, -1.6, sa * 1.8),
            direction=fd(ca * 0.94, -0.32, sa * 0.94),
            normal_up=fd(ca * 0.30, 0.94, sa * 0.30),
            length=8.6, width=2.8, cup_depth=1.1, curl_drop=1.5,
            mat_id=m["emerald"] if ci % 2 == 0 else m["forest_leaf"],
            part_id=3 + ci, relief=RELIEF_FEATHER_BARBS,
        )

    # Outer ring of 6 broad curved cupped azure-violet arcane lotus petals!
    for pi in range(6):
        ang = math.radians(pi * 60.0)
        ca, sa = math.cos(ang), math.sin(ang)
        p_mat = m["aether_violet"] if pi % 2 == 0 else m["starlight_blue"]
        _add_curved_petal(
            sc,
            root=fp(ca * 1.6, -0.4, sa * 1.6),
            direction=fd(ca * 0.88, 0.44, sa * 0.88),
            normal_up=fd(-ca * 0.42, 0.90, -sa * 0.42),
            length=10.6, width=4.2, cup_depth=2.0, curl_drop=1.4,
            mat_id=p_mat, part_id=10 + pi, relief=RELIEF_FEATHER_BARBS,
        )

    # Inner ring of 6 rich upright cupped starlight-blue & violet petals framing the blazing central crystal
    for pi in range(6):
        ang = math.radians(pi * 60.0 + 30.0)
        ca, sa = math.cos(ang), math.sin(ang)
        p_mat = m["starlight_blue"] if pi % 2 == 0 else m["aether_violet"]
        _add_curved_petal(
            sc,
            root=fp(ca * 1.3, 0.4, sa * 1.3),
            direction=fd(ca * 0.62, 0.78, sa * 0.62),
            normal_up=fd(-ca * 0.76, 0.64, -sa * 0.76),
            length=7.8, width=3.1, cup_depth=1.6, curl_drop=0.5,
            mat_id=p_mat, part_id=16 + pi, relief=RELIEF_FEATHER_BARBS,
        )

    # Luminous tall central sapphire crystal stamen spire + 4 glowing stamen crystal filaments
    sc.add_crystal_prism(
        fp(0.0, 0.4, 0.0), fd(0.0, 1.0, 0.0),
        8.6, 2.25, m["cyan_core"], part_id=22, n_sides=6, tip_frac=0.38, taper=0.84,
    )
    for si in range(4):
        ang = math.radians(si * 90.0 + 45.0)
        ca, sa = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism(
            fp(ca * 1.3, 0.8, sa * 1.3), fd(ca * 0.36, 0.92, sa * 0.36),
            5.4, 0.92, m["cyan_core"], part_id=23 + si, n_sides=6, tip_frac=0.40,
        )


def _build_acc_warrior_emblem(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    """Slot 44: Heavy embossed golden sun-crest warrior medallion with crimson disc, crossed greatswords & faceted ruby."""
    cy = 12.0
    center = (0.0, cy, 0.0)

    # Thick embossed outer golden bezel ring + top suspension bail loop
    sc.add_ring_torus(
        center, 8.2, 1.55, m["gold"], part_id=1,
        n_seg=28, n_sides=10, relief=RELIEF_FLUTED_ARMOR,
    )
    sc.add_ring_torus(
        (0.0, cy + 10.0, 0.0), 1.9, 0.72, m["gold"], part_id=2,
        rot_mat=rot_y(25.0), n_seg=16, n_sides=8,
    )

    # 8 embossed golden sun-crest rays radiating around the medallion bezel
    for ri in range(8):
        ang = math.radians(ri * 45.0)
        ca, sa = math.cos(ang), math.sin(ang)
        is_card = (ri % 2 == 0)
        r_tip = 12.2 if is_card else 10.9
        sc.sculpt_capsule(
            (ca * 8.6, cy + sa * 8.6, 0.0),
            (ca * r_tip, cy + sa * r_tip, 0.2),
            1.45 if is_card else 1.10, 0.24,
            m["solar_gold"] if is_card else m["gold"], part_id=3 + ri,
        )

    # Beveled crimson velvet/enamel heraldic shield disc recessed inside bezel (front & back!)
    sc.sculpt_ellipsoid(
        center, (7.6, 7.6, 2.2), m["crimson_metal"], part_id=11, relief=RELIEF_BROCADE,
    )
    # Inner chased gold medallion accent ring
    sc.add_ring_torus(
        (0.0, cy, 1.55), 6.2, 0.55, m["solar_gold"], part_id=12, n_seg=24, n_sides=8,
    )

    # Crossed miniature silver & gold greatswords embossed boldly across the front face!
    for idx, side in enumerate((-1.0, 1.0)):
        pid = 13 + idx * 3
        z_off = 2.55 + idx * 0.45
        # Crossed diagonal blade axis
        hilt = (side * -4.6, cy - 4.4, z_off)
        tip = (side * 5.2, cy + 5.4, z_off)
        sc.add_ornate_blade(
            hilt_pos=hilt,
            tip_pos=tip,
            width=1.45,
            thickness=0.68,
            mat_blade=m["silver"],
            mat_fuller=m["solar_gold"],
            mat_guard=m["gold"],
            part_id=pid,
            side_hint=(0.0, 0.0, 1.0),
            guard_span=1.75,
        )

    # Brilliant-cut faceted blood-ruby centerpiece + glowing crimson_core inner heart over sword crossing!
    sc.add_ring_torus((0.0, cy, 3.15), 2.35, 0.62, m["gold"], part_id=19, n_seg=18, n_sides=8)
    sc.add_faceted_gem(
        (0.0, cy, 3.45), (2.2, 2.5, 1.85), m["blood_ruby"], part_id=20,
        rot_mat=rot_z(45.0), n_sides=8,
    )
    sc.add_faceted_gem(
        (0.0, cy, 4.45), (1.05, 1.25, 0.95), m["crimson_core"], part_id=21,
        rot_mat=rot_z(45.0), n_sides=4,
    )


# ==============================================================================
# PUBLIC SPEC EXPORT: 27 BASE MATERIALS, ORES, INGOTS, POTIONS, ARMORS & ACCESSORIES
# ==============================================================================

def get_specs() -> list[dict[str, Any]]:
    """Return all 27 studio-grade 3D-sculpted specs for Base Atlas Slots 13 and 19..44."""
    glint_gel_i, glint_gel_h = _make_glint_hooks((1, 4), rgb=(248, 254, 255), emit=False, cross=False, count=2)
    glint_lens_i, glint_lens_h = _make_glint_hooks((3, 5), rgb=(255, 240, 252), emit=False, cross=False, count=1)
    glint_crys_i, glint_crys_h = _make_glint_hooks((2, 4), rgb=(238, 255, 255), emit=True, cross=True, count=1)
    glint_bar_c_i, glint_bar_c_h = _make_glint_hooks((1, 2), rgb=(255, 246, 214), emit=False, cross=False, count=2)
    glint_bar_i_i, glint_bar_i_h = _make_glint_hooks((2,), rgb=(252, 254, 255), emit=False, cross=False, count=2)
    glint_bar_a_i, glint_bar_a_h = _make_glint_hooks((2, 4), rgb=(234, 255, 255), emit=True, cross=True, count=1)
    glint_pot_i, glint_pot_h = _make_glint_hooks((1, 2), rgb=(244, 254, 255), emit=False, cross=False, count=2)
    glint_cld_i, glint_cld_h = _make_glint_hooks((1,), rgb=(248, 254, 255), emit=False, cross=False, count=1)
    glint_emb_i, glint_emb_h = _make_glint_hooks((2, 4, 5), rgb=(255, 252, 224), emit=False, cross=False, count=2)

    return [
        # 1. item_wood (Slot 19)
        {
            "item_id": "item_wood",
            "icon_file": "item_wood.png",
            "atlas": "base",
            "slot": 19,
            "style": "heavy",
            "build_fn": _build_item_wood,
            "mats": {
                1: "oak_wood",
                2: "birch_wood",
                3: "mahogany",
                4: "leather_warm",
                5: "brass",
                6: "emerald",
                7: "forest_leaf",
            },
            "spec_mats": {5},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -32.0,
            "icon_pitch_deg": 18.0,
            "icon_fill": 26,
        },
        # 2. item_stone (Slot 20)
        {
            "item_id": "item_stone",
            "icon_file": "item_stone.png",
            "atlas": "base",
            "slot": 20,
            "style": "heavy",
            "build_fn": _build_item_stone,
            "mats": {
                1: "stone_grey",
                2: "granite_slate",
                3: "paladin_ivory",
                4: "emerald",
                5: "forest_leaf",
            },
            "spec_mats": {3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -24.0,
            "icon_pitch_deg": 16.0,
            "icon_fill": 26,
        },
        # 3. item_gel (Slot 21)
        {
            "item_id": "item_gel",
            "icon_file": "item_gel.png",
            "atlas": "base",
            "slot": 21,
            "style": "carry",
            "build_fn": _build_item_gel,
            "mats": {
                1: "gel_blue",
                2: "aether_cyan",
                3: "cyan_core",
                4: "glass_ice",
            },
            "emissive": {
                3: ((218, 254, 255), (86, 214, 255)),
            },
            "spec_mats": {2, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 16.0,
            "icon_fill": 26,
            "post_icon_fn": glint_gel_i,
            "post_held_fn": glint_gel_h,
        },
        # 4. item_lens (Slot 22)
        {
            "item_id": "item_lens",
            "icon_file": "item_lens.png",
            "atlas": "base",
            "slot": 22,
            "style": "carry",
            "build_fn": _build_item_lens,
            "mats": {
                1: "obsidian",
                2: "silver",
                3: "void_purple",
                4: "crimson_core",
                5: "blood_ruby",
                6: "dark_steel",
            },
            "emissive": {
                4: ((255, 198, 202), (236, 52, 74)),
            },
            "spec_mats": {1, 2, 3, 5},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
            "post_icon_fn": glint_lens_i,
            "post_held_fn": glint_lens_h,
        },
        # 5. item_ore_copper (Slot 23)
        {
            "item_id": "item_ore_copper",
            "icon_file": "item_ore_copper.png",
            "atlas": "base",
            "slot": 23,
            "style": "carry",
            "build_fn": _build_item_ore_copper,
            "mats": {
                1: "granite_slate",
                2: "abyssal_slate",
                3: "copper",
                4: "verdigris",
                5: "bronze",
            },
            "spec_mats": {3, 5},
            "pattern_swaps": {RELIEF_VORONOI_BASALT: 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -24.0,
            "icon_pitch_deg": 18.0,
            "icon_fill": 26,
        },
        # 6. item_ore_iron (Slot 24)
        {
            "item_id": "item_ore_iron",
            "icon_file": "item_ore_iron.png",
            "atlas": "base",
            "slot": 24,
            "style": "carry",
            "build_fn": _build_item_ore_iron,
            "mats": {
                1: "abyssal_slate",
                2: "granite_slate",
                3: "iron",
                4: "silver",
                5: "dark_steel",
            },
            "spec_mats": {3, 4, 5},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -24.0,
            "icon_pitch_deg": 18.0,
            "icon_fill": 26,
        },
        # 7. item_ore_crimson (Slot 25)
        {
            "item_id": "item_ore_crimson",
            "icon_file": "item_ore_crimson.png",
            "atlas": "base",
            "slot": 25,
            "style": "carry",
            "build_fn": _build_item_ore_crimson,
            "mats": {
                1: "obsidian",
                2: "abyssal_slate",
                3: "blood_ruby",
                4: "crimson_core",
                5: "crimson_metal",
            },
            "emissive": {
                4: ((255, 136, 138), (222, 28, 50)),
            },
            "spec_mats": {3, 5},
            "pattern_swaps": {RELIEF_VORONOI_BASALT: 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 18.0,
            "icon_fill": 26,
        },
        # 8. item_crystal_aether (Slot 26)
        {
            "item_id": "item_crystal_aether",
            "icon_file": "item_crystal_aether.png",
            "atlas": "base",
            "slot": 26,
            "style": "carry",
            "build_fn": _build_item_crystal_aether,
            "mats": {
                1: "obsidian",
                2: "aether_cyan",
                3: "aether_violet",
                4: "cyan_core",
                5: "starlight_blue",
            },
            "emissive": {
                4: ((220, 254, 255), (76, 212, 252)),
            },
            "spec_mats": {2, 3, 5},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 16.0,
            "icon_fill": 26,
            "post_icon_fn": glint_crys_i,
            "post_held_fn": glint_crys_h,
        },
        # 9. item_bar_copper (Slot 27)
        {
            "item_id": "item_bar_copper",
            "icon_file": "item_bar_copper.png",
            "atlas": "base",
            "slot": 27,
            "style": "carry",
            "build_fn": _build_item_bar_copper,
            "mats": {
                1: "copper",
                2: "gold",
                3: "bronze",
                4: "verdigris",
            },
            "spec_mats": {1, 2, 3},
            "icon_tilt_deg": -8.0,
            "icon_yaw_deg": -28.0,
            "icon_pitch_deg": 20.0,
            "icon_fill": 26,
            "post_icon_fn": glint_bar_c_i,
            "post_held_fn": glint_bar_c_h,
        },
        # 10. item_bar_iron (Slot 28)
        {
            "item_id": "item_bar_iron",
            "icon_file": "item_bar_iron.png",
            "atlas": "base",
            "slot": 28,
            "style": "carry",
            "build_fn": _build_item_bar_iron,
            "mats": {
                1: "iron",
                2: "silver",
                3: "dark_steel",
                4: "brass",
            },
            "spec_mats": {2, 4},
            "icon_tilt_deg": -8.0,
            "icon_yaw_deg": -28.0,
            "icon_pitch_deg": 20.0,
            "icon_fill": 26,
            "post_icon_fn": glint_bar_i_i,
            "post_held_fn": glint_bar_i_h,
        },
        # 11. item_bar_aether (Slot 29)
        {
            "item_id": "item_bar_aether",
            "icon_file": "item_bar_aether.png",
            "atlas": "base",
            "slot": 29,
            "style": "carry",
            "build_fn": _build_item_bar_aether,
            "mats": {
                1: "aether_violet",
                2: "gold",
                3: "aether_cyan",
                4: "cyan_core",
                5: "obsidian",
            },
            "emissive": {
                4: ((222, 254, 255), (78, 214, 252)),
            },
            "spec_mats": {1, 2, 3},
            "icon_tilt_deg": -8.0,
            "icon_yaw_deg": -28.0,
            "icon_pitch_deg": 20.0,
            "icon_fill": 26,
            "post_icon_fn": glint_bar_a_i,
            "post_held_fn": glint_bar_a_h,
        },
        # 12. item_core_crimson (Slot 30)
        {
            "item_id": "item_core_crimson",
            "icon_file": "item_core_crimson.png",
            "atlas": "base",
            "slot": 30,
            "style": "carry",
            "build_fn": _build_item_core_crimson,
            "mats": {
                1: "obsidian",
                2: "gold",
                3: "crimson_metal",
                4: "crimson_core",
                5: "flame_core",
            },
            "emissive": {
                4: ((255, 174, 178), (235, 42, 68)),
                5: ((255, 252, 224), (255, 148, 38)),
            },
            "spec_mats": {1, 2, 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 16.0,
            "icon_fill": 26,
        },
        # 13. item_potion_mana (Slot 31)
        {
            "item_id": "item_potion_mana",
            "icon_file": "item_potion_mana.png",
            "atlas": "base",
            "slot": 31,
            "style": "carry",
            "build_fn": _build_item_potion_mana,
            "mats": {
                1: "glass_ice",
                2: "potion_sapphire",
                3: "cyan_core",
                4: "silver",
                5: "oak_wood",
                6: "aether_cyan",
            },
            "emissive": {
                3: ((220, 254, 255), (76, 214, 255)),
            },
            "spec_mats": {1, 2, 4, 6},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 15.0,
            "icon_fill": 26,
            "post_icon_fn": glint_pot_i,
            "post_held_fn": glint_pot_h,
        },
        # 14. helm_copper (Slot 32)
        {
            "item_id": "helm_copper",
            "icon_file": "helm_copper.png",
            "atlas": "base",
            "slot": 32,
            "style": "carry",
            "build_fn": _build_helm_copper,
            "mats": {
                1: "copper",
                2: "bronze",
                3: "brass",
                4: "leather_warm",
                5: "verdigris",
                6: "leather_dark",
            },
            "spec_mats": {1, 2, 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -24.0,
            "icon_pitch_deg": 15.0,
            "icon_fill": 26,
        },
        # 15. chest_copper (Slot 33)
        {
            "item_id": "chest_copper",
            "icon_file": "chest_copper.png",
            "atlas": "base",
            "slot": 33,
            "style": "heavy",
            "build_fn": _build_chest_copper,
            "mats": {
                1: "copper",
                2: "leather_warm",
                3: "brass",
                4: "bronze",
                5: "verdigris",
                6: "leather_dark",
            },
            "spec_mats": {1, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 16. greaves_copper (Slot 34)
        {
            "item_id": "greaves_copper",
            "icon_file": "greaves_copper.png",
            "atlas": "base",
            "slot": 34,
            "style": "carry",
            "build_fn": _build_greaves_copper,
            "mats": {
                1: "copper",
                2: "brass",
                3: "leather_warm",
                4: "bronze",
                5: "leather_dark",
            },
            "spec_mats": {1, 2, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -24.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 17. helm_vanguard (Slot 35)
        {
            "item_id": "helm_vanguard",
            "icon_file": "helm_vanguard.png",
            "atlas": "base",
            "slot": 35,
            "style": "carry",
            "build_fn": _build_helm_vanguard,
            "mats": {
                1: "dark_steel",
                2: "crimson_metal",
                3: "gold",
                4: "obsidian",
                5: "flame_core",
            },
            "emissive": {
                5: ((255, 248, 200), (255, 132, 34)),
            },
            "spec_mats": {1, 2, 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 18. armor_vanguard (Slot 13)
        {
            "item_id": "armor_vanguard",
            "icon_file": "armor_vanguard.png",
            "atlas": "base",
            "slot": 13,
            "style": "heavy",
            "build_fn": _build_armor_vanguard,
            "mats": {
                1: "crimson_metal",
                2: "obsidian",
                3: "gold",
                4: "dark_steel",
                5: "flame_core",
            },
            "emissive": {
                5: ((255, 248, 198), (255, 118, 32)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 19. greaves_vanguard (Slot 36)
        {
            "item_id": "greaves_vanguard",
            "icon_file": "greaves_vanguard.png",
            "atlas": "base",
            "slot": 36,
            "style": "carry",
            "build_fn": _build_greaves_vanguard,
            "mats": {
                1: "dark_steel",
                2: "gold",
                3: "crimson_metal",
                4: "obsidian",
                5: "silver",
            },
            "spec_mats": {1, 2, 3, 5},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 20. helm_aether (Slot 37)
        {
            "item_id": "helm_aether",
            "icon_file": "helm_aether.png",
            "atlas": "base",
            "slot": 37,
            "style": "carry",
            "build_fn": _build_helm_aether,
            "mats": {
                1: "aether_violet",
                2: "silver",
                3: "gold",
                4: "aether_cyan",
                5: "cyan_core",
                6: "paladin_ivory",
            },
            "emissive": {
                5: ((220, 254, 255), (78, 214, 255)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 21. chest_aether (Slot 38)
        {
            "item_id": "chest_aether",
            "icon_file": "chest_aether.png",
            "atlas": "base",
            "slot": 38,
            "style": "heavy",
            "build_fn": _build_chest_aether,
            "mats": {
                1: "aether_violet",
                2: "gold",
                3: "aether_cyan",
                4: "cyan_core",
                5: "silver",
                6: "starlight_blue",
            },
            "emissive": {
                4: ((222, 254, 255), (82, 216, 255)),
            },
            "spec_mats": {1, 2, 3, 5},
            "pattern_swaps": {RELIEF_BROCADE: 2},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 22. greaves_aether (Slot 39)
        {
            "item_id": "greaves_aether",
            "icon_file": "greaves_aether.png",
            "atlas": "base",
            "slot": 39,
            "style": "carry",
            "build_fn": _build_greaves_aether,
            "mats": {
                1: "aether_violet",
                2: "gold",
                3: "silver",
                4: "aether_cyan",
                5: "cyan_core",
            },
            "emissive": {
                5: ((220, 254, 255), (80, 216, 255)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -24.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 23. acc_hermes_boots (Slot 40)
        {
            "item_id": "acc_hermes_boots",
            "icon_file": "acc_hermes_boots.png",
            "atlas": "base",
            "slot": 40,
            "style": "carry",
            "build_fn": _build_acc_hermes_boots,
            "mats": {
                1: "emerald",
                2: "leather_warm",
                3: "gold",
                4: "paladin_ivory",
                5: "leather_dark",
                6: "forest_leaf",
            },
            "spec_mats": {3, 4},
            "icon_tilt_deg": 6.0,
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 24. acc_cloud_bottle (Slot 41)
        {
            "item_id": "acc_cloud_bottle",
            "icon_file": "acc_cloud_bottle.png",
            "atlas": "base",
            "slot": 41,
            "style": "carry",
            "build_fn": _build_acc_cloud_bottle,
            "mats": {
                1: "glass_ice",
                2: "silver",
                3: "oak_wood",
                4: "paladin_ivory",
                5: "starlight_blue",
                6: "cyan_core",
            },
            "emissive": {
                6: ((226, 255, 255), (86, 218, 255)),
            },
            "spec_mats": {1, 2},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 15.0,
            "icon_fill": 26,
            "post_icon_fn": glint_cld_i,
            "post_held_fn": glint_cld_h,
        },
        # 25. acc_dash_shield (Slot 42)
        {
            "item_id": "acc_dash_shield",
            "icon_file": "acc_dash_shield.png",
            "atlas": "base",
            "slot": 42,
            "style": "heavy",
            "build_fn": _build_acc_dash_shield,
            "mats": {
                1: "crimson_metal",
                2: "iron",
                3: "ivory_bone",
                4: "silver",
                5: "obsidian",
                6: "blood_ruby",
            },
            "spec_mats": {1, 2, 4, 6},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
        # 26. acc_mana_flower (Slot 43)
        {
            "item_id": "acc_mana_flower",
            "icon_file": "acc_mana_flower.png",
            "atlas": "base",
            "slot": 43,
            "style": "carry",
            "build_fn": _build_acc_mana_flower,
            "mats": {
                1: "starlight_blue",
                2: "aether_violet",
                3: "aether_cyan",
                4: "cyan_core",
                5: "emerald",
                6: "forest_leaf",
            },
            "emissive": {
                4: ((226, 255, 255), (84, 218, 255)),
            },
            "spec_mats": {1, 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -18.0,
            "icon_pitch_deg": 16.0,
            "icon_fill": 26,
        },
        # 27. acc_warrior_emblem (Slot 44)
        {
            "item_id": "acc_warrior_emblem",
            "icon_file": "acc_warrior_emblem.png",
            "atlas": "base",
            "slot": 44,
            "style": "carry",
            "build_fn": _build_acc_warrior_emblem,
            "mats": {
                1: "gold",
                2: "solar_gold",
                3: "crimson_metal",
                4: "silver",
                5: "blood_ruby",
                6: "crimson_core",
            },
            "emissive": {
                6: ((255, 212, 214), (242, 62, 82)),
            },
            "spec_mats": {1, 2, 4, 5},
            "icon_tilt_deg": -6.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 15.0,
            "icon_fill": 26,
            "post_icon_fn": glint_emb_i,
            "post_held_fn": glint_emb_h,
        },
    ]


if __name__ == "__main__":
    validate_module_specs(get_specs(), label="base_materials_and_gear")
