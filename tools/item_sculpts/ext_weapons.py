"""
Studio-Grade 3D-Sculpted Extended Weapons Pack (23 Mythic / Class / Themed Weapons).

Covers Extended Held Atlas Slots 0..19, 68, 70, 71 and 22 matching 32x32 HD-2D inventory icons
(`weapon_rainbow_lollipop_special` at slot 71 is held-atlas-only with `icon_file=None`).

Every weapon is crafted with multi-part layered 3D geometry, distinct `part_id`s for crisp
part-aware crease AO, 3D surface reliefs (`RELIEF_*`), metallic specular highlights (`spec_mats`),
and strictly selective HDR `emissive` focal cores.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any, Callable

import numpy as np

_TOOLS_DIR = Path(__file__).resolve().parent.parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

from lib_item_sculptor import (  # noqa: E402
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_HARLEQUIN,
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    paint_pixel_glint,
    validate_module_specs,
)
from lib_boss_sculptor import _compute_smooth_vertex_normals, eval_catmull_rom  # noqa: E402


# ==============================================================================
# EXACT DEGREE-BASED 3x3 ROTATION & SHARED HIGH-CRAFT WEAPON SCULPT HELPERS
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


def _add_wrapped_grip(
    sc: ItemSculptBuilder,
    y0: float,
    y1: float,
    radius: float,
    mat_grip: int,
    mat_band: int,
    mat_pommel: int,
    part_base: int,
    mat_gem: int | None = None,
    n_wraps: int = 4,
    relief_grip: int = RELIEF_NONE,
) -> None:
    """Ergonomic contoured weapon grip centered around y=6.0 with ribbed wraps, ferrule & pommel."""
    ym = 0.5 * (y0 + y1)
    # Contoured spindle handle
    sc.add_spline_tube(
        [(0.0, y0, 0.0), (0.0, ym, 0.0), (0.0, y1, 0.0)],
        [radius * 0.92, radius * 1.10, radius * 0.96],
        [radius * 0.86, radius * 1.04, radius * 0.92],
        mat_id=mat_grip, part_id=part_base, relief=relief_grip, n_rings=10, n_sides=12,
    )
    # Angled grip wrap bands for tactile depth & AO creases
    for i in range(n_wraps):
        t = (i + 0.5) / float(n_wraps)
        yw = y0 + (y1 - y0) * (0.14 + 0.72 * t)
        sc.add_ring_torus(
            (0.0, yw, 0.0), radius * 1.06, max(0.32, radius * 0.24),
            mat_band, part_base + 1, rot_mat=_rx(90.0) @ _rz(14.0 if i % 2 == 0 else -14.0),
            n_seg=16, n_sides=6,
        )
    # Top collar ferrule & sculpted pommel cap
    sc.add_ring_torus(
        (0.0, y1, 0.0), radius * 1.25, max(0.45, radius * 0.38),
        mat_pommel, part_base + 2, rot_mat=_rx(90.0), n_seg=18, n_sides=8,
    )
    sc.sculpt_ellipsoid(
        (0.0, y0 - radius * 0.65, 0.0),
        (radius * 1.55, radius * 1.35, radius * 1.45),
        mat_pommel, part_base + 3, relief=RELIEF_FLUTED_ARMOR,
    )
    if mat_gem is not None:
        sc.add_faceted_gem(
            (0.0, y0 - radius * 1.35, 0.0),
            (radius * 1.05, radius * 1.25, radius * 1.05),
            mat_gem, part_base + 4, n_sides=6,
        )


def _add_sakura_blossom(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    radius: float,
    rot_mat: np.ndarray,
    mat_petal: int,
    mat_stamen: int,
    part_base: int,
) -> None:
    """True 3D 5-petal cupped cherry blossom with raised golden stamen center."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)
    for k in range(5):
        ang = k * (math.tau / 5.0) + 0.3
        ca, sa = math.cos(ang), math.sin(ang)
        p_loc = np.array([ca * radius * 0.64, sa * radius * 0.64, radius * 0.16], dtype=np.float32)
        p_w = c + R @ p_loc
        # Cup each petal slightly forward along +Z
        R_pet = R @ _rz(math.degrees(ang)) @ _ry(-16.0)
        sc.sculpt_ellipsoid(
            (float(p_w[0]), float(p_w[1]), float(p_w[2])),
            (radius * 0.56, radius * 0.40, radius * 0.22),
            mat_petal, part_base + (k % 2), local_rot=R_pet,
        )
    st_w = c + R @ np.array([0.0, 0.0, radius * 0.28], dtype=np.float32)
    sc.sculpt_ellipsoid(
        (float(st_w[0]), float(st_w[1]), float(st_w[2])),
        (radius * 0.28, radius * 0.28, radius * 0.26),
        mat_stamen, part_base + 2, local_rot=R,
    )


def _add_curved_scythe_blade(
    sc: ItemSculptBuilder,
    spine_pts: list[tuple[float, float, float]],
    width_fn: Callable[[float], float],
    thick_fn: Callable[[float], float],
    mat_spine: int,
    mat_body: int,
    mat_edge: int,
    part_base: int,
    inward_dir_fn: Callable[[float, np.ndarray], np.ndarray],
    relief_body: int = RELIEF_FLUTED_ARMOR,
    n_samples: int = 16,
) -> None:
    """
    Sculpted curved crescent reaping blade:
      - Heavy beveled outer spine ridge (mat_spine)
      - Smooth diamond-beveled curved dark steel blade web (mat_body)
      - Razor-sharp glowing inner reaping edge strip (mat_edge)
    """
    P, T, _, _, arc = eval_catmull_rom(spine_pts, n_samples)
    ts = np.linspace(0.0, 1.0, n_samples, dtype=np.float32)

    # Outer thickened spine tube
    spine_rs = [max(0.28, float(thick_fn(float(t))) * 0.72) for t in ts]
    sc.add_spline_tube(
        [tuple(p) for p in P], spine_rs, [r * 0.92 for r in spine_rs],
        mat_id=mat_spine, part_id=part_base, relief=RELIEF_FLUTED_ARMOR,
        n_rings=n_samples, n_sides=10,
    )

    # Blade web mesh: 4 profile vertices per ring (spine, front bevel crest, rear bevel crest, edge)
    # Plus separate glowing edge ribbon along the inner 22% of the chord!
    body_verts = np.zeros((n_samples * 4, 3), dtype=np.float32)
    body_uvw = np.zeros_like(body_verts)
    edge_verts = np.zeros((n_samples * 4, 3), dtype=np.float32)
    edge_uvw = np.zeros_like(edge_verts)

    for i in range(n_samples):
        t = float(ts[i])
        w = max(0.25, float(width_fn(t)))
        th = max(0.22, float(thick_fn(t)))
        in_v = inward_dir_fn(t, T[i])
        in_v = in_v / max(1e-5, float(np.linalg.norm(in_v)))
        lat = np.cross(T[i], in_v)
        llen = float(np.linalg.norm(lat))
        if llen < 1e-4:
            lat = np.array([0.0, 0.0, 1.0], dtype=np.float32)
        else:
            lat = lat / llen
        # Keep lat consistently pointing toward +Z for clean smooth shading
        if float(lat[2]) < 0.0:
            lat = -lat

        p_sp = P[i]
        p_mid = p_sp + in_v * (w * 0.56)
        p_seam = p_sp + in_v * (w * 0.74)
        p_tip = p_sp + in_v * w

        # Body ring: spine -> front ridge -> edge seam -> back ridge
        body_verts[i * 4 + 0] = p_sp
        body_verts[i * 4 + 1] = p_mid + lat * th
        body_verts[i * 4 + 2] = p_seam
        body_verts[i * 4 + 3] = p_mid - lat * th
        for k in range(4):
            body_uvw[i * 4 + k] = (arc[i], k * 2.4, t * 10.0)

        # Glowing razor edge ribbon: seam -> front thin bevel -> razor tip -> back thin bevel
        e_th = th * 0.44
        edge_verts[i * 4 + 0] = p_seam
        edge_verts[i * 4 + 1] = p_seam + in_v * (w * 0.12) + lat * e_th
        edge_verts[i * 4 + 2] = p_tip
        edge_verts[i * 4 + 3] = p_seam + in_v * (w * 0.12) - lat * e_th
        for k in range(4):
            edge_uvw[i * 4 + k] = (arc[i], k * 1.4, t * 10.0)

    tris: list[tuple[int, int, int]] = []
    for i in range(n_samples - 1):
        r0, r1 = i * 4, (i + 1) * 4
        for k in range(4):
            kn = (k + 1) % 4
            tris.append((r0 + k, r0 + kn, r1 + kn))
            tris.append((r0 + k, r1 + kn, r1 + k))
    t_arr = np.asarray(tris, dtype=np.int32)

    vn_b = _compute_smooth_vertex_normals(body_verts, t_arr)
    sc.add_smooth_mesh(
        body_verts, t_arr, vn_b, mat_body, part_base + 1,
        relief=relief_body, v_uvw=body_uvw, double_sided=True,
    )
    vn_e = _compute_smooth_vertex_normals(edge_verts, t_arr)
    sc.add_smooth_mesh(
        edge_verts, t_arr, vn_e, mat_edge, part_base + 2,
        relief=RELIEF_NONE, v_uvw=edge_uvw, double_sided=True,
    )


def _add_ribbon_bow(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    scale: float,
    mat_ribbon: int,
    mat_knot: int,
    part_base: int,
    double_loop: bool = False,
) -> None:
    """Cute plump 3D sculpted ribbon bow with pinched fabric loops, center knot & fluttering tails."""
    cx, cy, cz = center
    s = float(scale)

    # Central bow knot
    sc.sculpt_ellipsoid(
        (cx, cy, cz + 0.9 * s),
        (1.45 * s, 1.35 * s, 1.25 * s),
        mat_knot, part_base,
    )
    # Primary left/right plump pinched ribbon loops
    loop_specs = [(1.0, 0.0, 1.0)]
    if double_loop:
        loop_specs.append((0.86, 1.25 * s, 0.85))
    for li, (ls, dy_off, z_off) in enumerate(loop_specs):
        for side in (-1.0, 1.0):
            pts = [
                (cx + side * 0.4 * s, cy + dy_off * 0.3, cz + 0.8 * s * z_off),
                (cx + side * 3.8 * s * ls, cy + (1.75 * s * ls) + dy_off, cz + 1.3 * s * z_off),
                (cx + side * 4.8 * s * ls, cy + (0.15 * s) + dy_off * 0.7, cz + 0.5 * s * z_off),
                (cx + side * 3.4 * s * ls, cy - (1.45 * s * ls) + dy_off * 0.3, cz + 0.9 * s * z_off),
                (cx + side * 0.4 * s, cy - 0.1 * s + dy_off * 0.2, cz + 0.8 * s * z_off),
            ]
            sc.add_spline_tube(
                pts,
                [0.55 * s, 1.15 * s * ls, 1.25 * s * ls, 1.05 * s * ls, 0.55 * s],
                [0.45 * s, 0.52 * s, 0.58 * s, 0.48 * s, 0.45 * s],
                mat_id=mat_ribbon, part_id=part_base + 1 + li, n_rings=14, n_sides=8,
            )

    # Fluttering curved ribbon tails draping down
    for idx, side in enumerate((-1.0, 1.0)):
        t_pts = [
            (cx + side * 0.5 * s, cy - 0.4 * s, cz + 0.85 * s),
            (cx + side * (2.4 + 0.5 * idx) * s, cy - 2.9 * s, cz + 1.15 * s),
            (cx + side * (3.8 + 0.7 * idx) * s, cy - 5.4 * s, cz + 0.55 * s),
        ]
        sc.add_spline_tube(
            t_pts,
            [0.65 * s, 1.12 * s, 1.28 * s],
            [0.32 * s, 0.34 * s, 0.28 * s],
            mat_id=mat_ribbon, part_id=part_base + 3 + idx, n_rings=10, n_sides=8,
        )


def _make_glint_post_fn(
    target_mats: tuple[int, ...],
    rgb: tuple[int, int, int] = (255, 255, 255),
    emit: bool = False,
    cross: bool = True,
    max_glints: int = 1,
) -> Callable[[np.ndarray, np.ndarray, Any], None]:
    """
    Resolution- and transform-safe 1px specular jewel/candy/star glint post-painter:
    locates the highest camera-facing interior pixels of `target_mats` inside `buf` and
    stamps crisp studio pixel-art glints strictly away from borders.
    """
    def _post(albedo: np.ndarray, emissive: np.ndarray, buf: Any) -> None:
        h, w = albedo.shape[:2]
        mask = np.zeros((h, w), dtype=bool)
        for mid in target_mats:
            mask |= (buf.mat == mid)
        mask &= (albedo[..., 3] > 200)
        # Keep safely inside border margin
        mask[:2, :] = False
        mask[-2:, :] = False
        mask[:, :2] = False
        mask[:, -2:] = False
        ys, xs = np.nonzero(mask)
        if len(xs) == 0:
            return
        # Score by upper-left keylight alignment + front normal
        scores = buf.nrm[ys, xs, 2] * 0.6 + buf.nrm[ys, xs, 1] * 0.35 - buf.nrm[ys, xs, 0] * 0.25
        order = np.argsort(-scores)
        placed: list[tuple[int, int]] = []
        for idx in order:
            px, py = int(xs[idx]), int(ys[idx])
            if all((px - qx) ** 2 + (py - qy) ** 2 >= 25 for qx, qy in placed):
                paint_pixel_glint(albedo, emissive, px, py, rgb=rgb, emit=emit, cross=cross)
                placed.append((px, py))
                if len(placed) >= max_glints:
                    break

    return _post


# ==============================================================================
# 1. SWORD_ZENITH_AETHERFALL (Slot 0 | tool)
# ==============================================================================
def _build_sword_zenith_aetherfall(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    cyan = m["aether_cyan"]
    gold = m["gold"]
    obs = m["obsidian"]
    vio = m["aether_violet"]
    core = m["cyan_core"]
    mag = m["magenta_core"]

    # Contoured obsidian-and-gold two-handed grip centered at (0, 6.0, 0)
    _add_wrapped_grip(sc, 3.4, 10.6, 1.18, obs, gold, gold, part_base=1, mat_gem=core, n_wraps=4)

    # Multi-layered cosmic gold & obsidian winged crossguard
    for side in (-1.0, 1.0):
        # Sweeping golden outer cosmic quillons
        sc.add_spline_tube(
            [
                (0.0, 11.2, 0.0),
                (side * 4.8, 10.8, 0.4),
                (side * 8.6, 13.8, 0.2),
                (side * 10.2, 16.6, -0.3),
            ],
            [1.65, 1.45, 0.95, 0.35],
            [1.45, 1.20, 0.80, 0.30],
            mat_id=gold, part_id=10, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=10,
        )
        # Layered dark obsidian feather-wing guard fins tucked beneath the gold quillons
        sc.add_spline_tube(
            [
                (side * 1.4, 10.5, -0.3),
                (side * 5.6, 9.6, -0.5),
                (side * 9.0, 11.8, -0.6),
            ],
            [1.25, 0.95, 0.28], [0.85, 0.65, 0.22],
            mat_id=obs, part_id=11, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8,
        )
        # Aether-violet inlay accent wing blade
        sc.sculpt_capsule(
            (side * 2.2, 11.8, 0.65), (side * 6.5, 13.6, 0.45),
            0.72, 0.32, vio, part_id=12,
        )

    # Central crossguard crest housing & proud blazing starlight diamond gem (both faces!)
    sc.add_beveled_box((0.0, 11.8, 0.0), (5.0, 3.4, 2.8), 0.75, obs, part_id=13, relief=RELIEF_FLUTED_ARMOR)
    for sz in (-1.0, 1.0):
        sc.add_faceted_gem((0.0, 11.8, sz * 1.95), (1.75, 2.25, 1.15), core, part_id=14, n_sides=6)

    # Wide fluted diamond-bevel star-forged main blade (aether_cyan + obsidian shoulders)
    sc.add_ornate_blade(
        (0.0, 12.6, 0.0), (0.0, 37.0, 0.0),
        width=4.0, thickness=1.65,
        mat_blade=cyan, mat_fuller=core, mat_guard=gold,
        part_id=20, guard_span=0.0,
    )
    # Proud blazing prismatic cyan_core central rune fuller & starlight nodes on BOTH blade faces!
    for sz in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 14.5, sz * 1.38), (0.0, 31.8, sz * 0.72), 0.78, 0.28, core, part_id=23)
        for ry, rr in ((18.2, 1.05), (23.8, 0.88), (28.6, 0.68)):
            sc.add_faceted_gem((0.0, ry, sz * (1.42 - (ry - 14.0) * 0.028)), (rr, rr * 1.35, 0.62), core, part_id=24, n_sides=4)

    # Stepped obsidian cosmic ricasso shoulders flanking lower third of the blade
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                (side * 3.1, 13.2, 0.0),
                (side * 4.5, 18.0, 0.0),
                (side * 3.4, 23.0, 0.0),
            ],
            [0.85, 1.05, 0.30], [1.15, 1.05, 0.35],
            mat_id=obs, part_id=21, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8,
        )
        # Golden star-forged collar chevrons locking the blade fuller
        sc.sculpt_capsule(
            (side * 3.4, 17.5, 0.0), (0.0, 19.6, 1.15),
            0.55, 0.42, gold, part_id=22,
        )
        sc.sculpt_capsule(
            (side * 3.4, 17.5, 0.0), (0.0, 19.6, -1.15),
            0.55, 0.42, gold, part_id=22,
        )

    # 2 Orbiting mini astral energy blades flanking the upper blade!
    for idx, side in enumerate((-1.0, 1.0)):
        bx = side * 8.4
        z_off = 1.2 if side > 0 else -1.2
        blade_m = mag if idx == 0 else core
        core_m = core if idx == 0 else mag
        sc.add_ornate_blade(
            (bx, 22.8, z_off), (bx - side * 1.4, 34.0, z_off),
            width=1.85, thickness=0.85,
            mat_blade=vio, mat_fuller=blade_m, mat_guard=gold,
            part_id=25 + idx, guard_span=1.45,
        )
        # Proud glowing fuller ridge on each orbiting astral blade
        sc.sculpt_capsule((bx - side * 0.2, 24.0, z_off + 0.65), (bx - side * 1.1, 32.2, z_off + 0.45), 0.48, 0.22, blade_m, part_id=27 + idx)
        # Astral energy slipstream arc under each orbiting mini blade
        sc.add_spline_tube(
            [
                (bx + side * 0.4, 21.0, z_off),
                (bx + side * 1.1, 25.5, z_off),
                (bx - side * 0.5, 31.8, z_off),
            ],
            [0.35, 0.42, 0.18], None, mat_id=core_m, part_id=29 + idx, n_rings=8, n_sides=6,
        )


# ==============================================================================
# 2. BOW_SAKURA_WIND (Slot 1 | raised)
# ==============================================================================
def _build_bow_sakura_wind(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    wood = m["mahogany"]
    sakura = m["sakura_pink"]
    jade = m["jade"]
    gold = m["gold"]
    core = m["cyan_core"]
    gold_c = m["gold_core"]

    # Asymmetric Japanese Yumi-inspired recurve spiritwood greatbow:
    # Wrapped ergonomic riser right around (0.8, 6.0..12.0, 0) so hand grips cleanly!
    bow_pts = [
        (-5.6, 1.8, 0.0),   # Lower recurve tip
        (-0.8, 3.2, 0.2),
        (1.6, 7.2, 0.0),    # Grip riser zone
        (2.4, 12.8, 0.0),
        (6.4, 20.8, 0.3),   # Broad sweeping upper spiritwood belly
        (5.2, 29.2, 0.2),
        (0.4, 34.8, 0.0),
        (-5.2, 36.2, 0.0),  # Upper recurve tip
    ]
    sc.add_spline_tube(
        bow_pts,
        [0.62, 1.12, 1.48, 1.55, 1.42, 1.18, 0.92, 0.58],
        [0.58, 1.05, 1.38, 1.45, 1.25, 1.05, 0.85, 0.55],
        mat_id=wood, part_id=1, relief=RELIEF_BARK, n_rings=24, n_sides=12,
    )

    # Sakura-pink silk grip wrapping & golden binding rings around grip (y=5.4..11.2)
    sc.add_spline_tube(
        [(1.2, 5.2, 0.0), (1.7, 8.2, 0.0), (2.2, 11.4, 0.0)],
        [1.58, 1.72, 1.60], [1.48, 1.62, 1.50],
        mat_id=sakura, part_id=2, relief=RELIEF_BROCADE, n_rings=10, n_sides=12,
    )
    for gy, gx in ((5.3, 1.2), (8.2, 1.7), (11.3, 2.2)):
        sc.add_ring_torus(
            (gx, gy, 0.0), 1.65, 0.38, gold, part_id=3,
            rot_mat=_rx(90.0) @ _rz(-10.0), n_seg=16, n_sides=6,
        )

    # Golden spiritwood recurve nock ferrules at both tips
    for tip_p, dir_v in (((-5.6, 1.8, 0.0), (-1.0, -0.4, 0.0)), ((-5.2, 36.2, 0.0), (-1.0, 0.3, 0.0))):
        sc.sculpt_ellipsoid(tip_p, (1.15, 0.95, 0.95), gold, part_id=4)
        sc.add_crystal_prism(tip_p, dir_v, 2.2, 0.65, gold, part_id=4, n_sides=6)

    # Living sprouting sakura branchlet off upper limb
    sc.add_spline_tube(
        [(5.5, 27.0, 0.2), (8.4, 30.2, 0.6), (9.8, 33.0, 0.2)],
        [0.75, 0.52, 0.25], None, mat_id=wood, part_id=5, relief=RELIEF_BARK, n_rings=8, n_sides=8,
    )

    # 3 Sculpted blooming 5-petal sakura blossoms along riser, upper limb & lower curve!
    _add_sakura_blossom(sc, (3.2, 13.0, 1.5), 3.1, _ry(18.0) @ _rx(-12.0), sakura, gold_c, part_base=10)
    _add_sakura_blossom(sc, (6.8, 25.2, 1.4), 3.4, _ry(12.0) @ _rz(22.0), sakura, gold_c, part_base=13)
    _add_sakura_blossom(sc, (-1.8, 34.4, 1.2), 2.7, _ry(-14.0) @ _rx(10.0), sakura, gold_c, part_base=16)

    # Sculpted jade spirit leaves nestled beside each blossom
    leaf_specs = [
        ((3.6, 15.8, 0.8), (1.9, 0.85, 0.35), _rz(42.0)),
        ((4.8, 11.4, 0.6), (1.7, 0.78, 0.32), _rz(-28.0)),
        ((8.2, 22.8, 0.8), (2.1, 0.90, 0.35), _rz(-22.0)),
        ((8.8, 28.6, 0.7), (1.85, 0.82, 0.32), _rz(36.0)),
        ((1.2, 35.4, 0.7), (1.75, 0.78, 0.32), _rz(18.0)),
        ((-2.6, 3.6, 0.7), (1.65, 0.75, 0.32), _rz(-45.0)),
    ]
    for idx, (pos, rad, lrot) in enumerate(leaf_specs):
        sc.sculpt_ellipsoid(pos, rad, jade, part_id=20 + (idx % 2), local_rot=lrot, relief=RELIEF_FEATHER_BARBS)

    # Crisp taut glowing pink-cyan spirit bowstring connecting both tips
    sc.sculpt_capsule((-5.3, 2.0, 0.0), (-5.0, 36.0, 0.0), 0.44, 0.44, core, part_id=24)
    # Glowing spirit wind ribbon trailing gently from upper nock
    sc.add_spline_tube(
        [(-5.0, 35.8, -0.2), (-8.8, 32.8, -0.8), (-10.8, 28.5, -0.4)],
        [0.42, 0.62, 0.18], [0.22, 0.25, 0.12],
        mat_id=sakura, part_id=25, n_rings=8, n_sides=6,
    )


# ==============================================================================
# 3. CROSSBOW_CLOCKWORK (Slot 2 | tool)
# ==============================================================================
def _build_crossbow_clockwork(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    wood = m["mahogany"]
    steel = m["dark_steel"]
    brass = m["brass"]
    gold = m["gold"]
    core = m["cyan_core"]

    # Ergonomic walnut/mahogany stock & contoured upright grip at (0, 6.0, 0)
    sc.add_spline_tube(
        [(0.0, 1.8, -1.2), (0.0, 6.0, 0.0), (0.0, 13.5, 0.4), (0.0, 29.0, 0.4)],
        [1.85, 1.45, 2.35, 1.65],
        [2.45, 1.75, 2.40, 1.55],
        mat_id=wood, part_id=1, relief=RELIEF_WOOD_PLANKS, n_rings=16, n_sides=12,
    )
    # Brass buttplate & curved trigger guard loop
    sc.add_beveled_box((0.0, 1.6, -1.2), (3.8, 1.2, 4.6), 0.4, brass, part_id=2)
    sc.add_ring_torus((2.0, 8.2, 0.3), 1.65, 0.42, brass, part_id=3, rot_mat=_ry(10.0), n_seg=16, n_sides=6)

    # Brass-trimmed armored repeating receiver housing
    sc.add_beveled_box((0.0, 17.5, 0.5), (5.4, 11.2, 4.4), 0.75, steel, part_id=5, relief=RELIEF_FLUTED_ARMOR)
    # Brass flight rail guides on front face
    for sx in (-1.35, 1.35):
        sc.sculpt_capsule((sx, 12.5, 2.2), (sx, 30.0, 1.7), 0.52, 0.46, brass, part_id=6)

    # Transverse curved recurve dark-steel prod bow limbs
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                (side * 1.4, 27.6, 0.4),
                (side * 6.8, 27.4, -0.3),
                (side * 11.2, 24.8, -1.2),
                (side * 13.2, 22.2, -1.6),
            ],
            [1.35, 1.20, 0.85, 0.52],
            [1.15, 0.95, 0.72, 0.48],
            mat_id=steel, part_id=10, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=10,
        )
        # Brass cam pulley wheel at each prod limb tip!
        sc.add_ring_torus(
            (side * 13.0, 22.0, -1.5), 1.15, 0.42, gold, part_id=11,
            rot_mat=_rx(15.0), n_seg=14, n_sides=6,
        )
        # Taut steel bowstring cable drawn back to the latch
        sc.sculpt_capsule((side * 12.8, 21.8, -1.2), (0.0, 18.2, 2.2), 0.38, 0.38, gold, part_id=12)

    # Dual interlocking toothed brass & gold clockwork gears prominently mounted on receiver!
    sc.add_toothed_gear_ring(
        (-4.2, 18.5, 1.6), r_inner=2.2, r_outer=3.3, thickness=0.85,
        n_teeth=10, n_spokes=4, mat_id=brass, part_id=15, rot_mat=_ry(-16.0),
    )
    sc.add_toothed_gear_ring(
        (3.8, 14.2, 1.7), r_inner=1.7, r_outer=2.6, thickness=0.78,
        n_teeth=8, n_spokes=4, mat_id=gold, part_id=16, rot_mat=_ry(16.0), phase_rad=0.35,
    )
    # Matching counter-gears on back face for full 360-degree 3D silhouette
    sc.add_toothed_gear_ring(
        (-3.8, 18.5, -1.7), r_inner=1.9, r_outer=2.9, thickness=0.75,
        n_teeth=8, n_spokes=4, mat_id=brass, part_id=17, rot_mat=_ry(12.0),
    )

    # Top cylindrical brass-banded repeating bolt drum magazine
    sc.sculpt_capsule((0.0, 20.6, 2.8), (0.0, 25.0, 2.5), 2.55, 2.45, brass, part_id=18, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 22.8, 2.65), 2.65, 0.42, gold, part_id=19, rot_mat=_rx(90.0), n_seg=18, n_sides=8)

    # Loaded arbalest bolt with blazing cyan_core energy arrowhead protruding forward!
    sc.sculpt_capsule((0.0, 25.2, 1.9), (0.0, 32.8, 1.5), 0.52, 0.45, steel, part_id=20)
    sc.add_crystal_prism((0.0, 31.8, 1.5), (0.0, 1.0, 0.0), 5.0, 1.55, core, part_id=21, n_sides=4, tip_frac=0.65)


# ==============================================================================
# 4. GUN_SUPERNOVA (Slot 3 | tool)
# ==============================================================================
def _build_gun_supernova(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    steel = m["dark_steel"]
    vio = m["aether_violet"]
    brass = m["brass"]
    gold = m["gold"]
    cyan = m["cyan_core"]
    mag = m["magenta_core"]

    # Ergonomic pistol grip centered right at (0.0, 6.0, 0.0)
    sc.add_spline_tube(
        [(-0.6, 2.2, 0.0), (0.0, 6.0, 0.0), (0.4, 10.2, 0.0)],
        [1.45, 1.55, 1.75], [1.65, 1.75, 1.90],
        mat_id=steel, part_id=1, relief=RELIEF_CHITIN, n_rings=10, n_sides=10,
    )
    # Trigger guard & grip pommel plate
    sc.add_ring_torus((2.2, 8.6, 0.0), 1.55, 0.40, brass, part_id=2, n_seg=14, n_sides=6)

    # Heavy angled armored rifle buttstock sweeping back-down
    sc.add_spline_tube(
        [(-0.8, 10.6, 0.0), (-4.4, 8.4, 0.0), (-7.2, 3.6, 0.0)],
        [2.25, 2.45, 2.85], [2.20, 2.35, 2.55],
        mat_id=vio, part_id=3, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=10,
    )
    sc.add_beveled_box((-7.6, 3.2, 0.0), (2.2, 5.4, 4.6), 0.55, gold, part_id=4, rot_mat=_rz(24.0))

    # Chunky sleek dark_steel & aether_violet armored rail-cannon receiver body
    sc.add_beveled_box((-0.6, 15.8, 0.0), (8.4, 12.0, 6.2), 1.25, steel, part_id=10, relief=RELIEF_FLUTED_ARMOR)
    # Sculpted violet armored side cowling plates
    for sz in (-1.0, 1.0):
        sc.add_beveled_box(
            (-0.4, 16.4, sz * 3.1), (6.6, 8.8, 1.4), 0.45,
            vio, part_id=11, relief=RELIEF_FLUTED_ARMOR,
        )
    # Glowing side supernova plasma capacitor core window on both sides
    for sz in (-1.0, 1.0):
        sc.add_faceted_gem((-0.4, 15.8, sz * 3.85), (1.85, 2.45, 0.85), mag, part_id=12, n_sides=6)

    # Top/dorsal holo-scope optic rail mounted on left/top edge (-x is dorsal when upright!)
    sc.sculpt_capsule((-5.4, 14.5, 0.0), (-5.4, 23.2, 0.0), 1.35, 1.65, steel, part_id=14, flat_caps=True)
    sc.add_ring_torus((-5.4, 22.8, 0.0), 1.65, 0.42, gold, part_id=15, rot_mat=_rx(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.4, 23.5, 0.0), (1.25, 0.85, 1.25), cyan, part_id=16)
    # Scope mounting stanchions
    for sy in (16.2, 20.6):
        sc.sculpt_capsule((-4.2, sy, 0.0), (-5.4, sy, 0.0), 0.65, 0.65, brass, part_id=17)

    # Twin heavy vented magnetic accelerator barrel rails framing open plasma channel!
    for side in (-1.0, 1.0):
        bx = side * 2.55
        sc.add_beveled_box(
            (bx, 28.4, 0.0), (2.25, 15.4, 3.6), 0.48,
            steel if side > 0 else vio, part_id=20 + (0 if side < 0 else 1),
            relief=RELIEF_FLUTED_ARMOR,
        )
        # Forward muzzle prongs
        sc.add_crystal_prism((bx, 35.4, 0.0), (0.0, 1.0, 0.0), 2.2, 1.15, gold, part_id=22, n_sides=4)

    # 3 Chunky brass accelerator barrel clamp bands
    for idx, cy in enumerate((22.6, 27.6, 32.6)):
        sc.add_beveled_box((0.0, cy, 0.0), (7.6, 1.55, 4.4), 0.42, brass if idx != 1 else gold, part_id=24 + idx)

    # Blazing cyan_core + magenta_core plasma core accelerator coil inside the open twin rails!
    sc.sculpt_capsule((0.0, 20.8, 0.0), (0.0, 34.4, 0.0), 1.22, 0.95, cyan, part_id=28)
    # Helical magenta plasma energy coil wrapping around the cyan plasma beam
    coil_pts = []
    for i in range(18):
        t = i / 17.0
        a = t * math.tau * 2.5
        coil_pts.append((math.cos(a) * 1.45, 21.5 + t * 12.2, math.sin(a) * 1.65))
    sc.add_spline_tube(coil_pts, 0.48, 0.48, mat_id=mag, part_id=29, n_rings=18, n_sides=6)


# ==============================================================================
# 5. TOME_VERDANT_SPORE (Slot 4 | carry)
# ==============================================================================
def _build_tome_verdant_spore(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    oak = m["oak_wood"]
    em = m["emerald"]
    leaf = m["forest_leaf"]
    page = m["parchment"]
    gold = m["gold"]
    lime = m["lime_core"]

    # Open living-druidic spell grimoire tilted warmly toward viewer with visible oak cover framing!
    R_book = _rx(-26.0) @ _rz(-4.0)
    sc.add_open_or_closed_tome(
        center=(0.0, 8.6, 0.0),
        width=18.8, height=13.2, thickness=4.0,
        mat_cover=oak, mat_pages=page, mat_trim=gold, mat_sigil=lime,
        part_base=1, open_angle_deg=28.0, rot_mat=R_book,
    )
    # Recessed dark-oak center book-crease gutter + gilded outer cover borders so the open book reads crisply!
    sc.sculpt_capsule((0.0, 3.2, 2.8), (0.0, 13.8, -1.6), 0.55, 0.55, oak, part_id=6)
    for side in (-1.0, 1.0):
        # Prominent oak cover rim rails framing the outer edges of the open pages
        sc.sculpt_capsule(
            (side * 8.6, 2.8, 1.2), (side * 8.6, 13.8, -3.4),
            0.95, 0.95, oak, part_id=7, relief=RELIEF_BARK,
        )
        # Sculpted mossy emerald corner overlays hugging the living oak covers
        sc.sculpt_ellipsoid(
            (side * 8.0, 13.0, -1.8), (2.4, 2.0, 1.5), em, part_id=8,
            local_rot=_rz(side * 25.0), relief=RELIEF_BARK,
        )
        sc.sculpt_ellipsoid(
            (side * 7.8, 3.8, 1.6), (2.2, 1.8, 1.5), leaf, part_id=9,
            local_rot=_rz(-side * 20.0), relief=RELIEF_BARK,
        )
        # Glowing druidic script runes across the left & right open pages
        for ry, rz in ((6.2, 2.8), (8.6, 1.9)):
            sc.sculpt_capsule((side * 2.2, ry, rz), (side * 5.6, ry, rz - 0.6), 0.36, 0.36, em, part_id=10)

    # Glowing bioluminescent rune pool on the open parchment pages
    sc.sculpt_ellipsoid((0.0, 9.6, 2.6), (3.8, 2.6, 1.0), lime, part_id=11, local_rot=R_book)

    # Hero sculpted glowing spore mushroom blooming out of the open pages!
    # Curved fleshy druidic stalk
    sc.add_spline_tube(
        [(0.0, 9.4, 2.0), (0.8, 14.0, 2.4), (0.2, 18.2, 1.8)],
        [1.55, 1.25, 1.05], None, mat_id=page, part_id=12, relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=10,
    )
    # Fluted umbrella emerald mushroom cap
    sc.add_lofted_shell(
        [(0.2, 17.6, 1.8), (0.2, 20.6, 1.8), (0.2, 23.2, 1.8)],
        lambda vt, th: (
            (5.5 * (1.0 - 0.86 * (vt ** 1.45))) * (1.0 + 0.07 * math.cos(th * 7.0)),
            (4.9 * (1.0 - 0.86 * (vt ** 1.45))) * (1.0 + 0.07 * math.cos(th * 7.0)),
        ),
        em, part_id=14, relief=RELIEF_GEL_CAUSTIC, n_rings=10, n_sides=18,
    )
    # Glowing lime_core under-gills + bold bioluminescent cap spots
    sc.sculpt_ellipsoid((0.2, 17.7, 1.8), (4.85, 1.25, 4.35), lime, part_id=15)
    for sx, sy, sz in ((-2.4, 20.4, 4.6), (2.2, 20.8, 4.3), (0.0, 22.0, 3.7), (-1.5, 21.8, -0.8), (2.2, 20.2, -1.0)):
        sc.sculpt_ellipsoid((sx, sy, sz), (1.12, 0.92, 0.98), lime, part_id=16)

    # 2 Companion baby glowing spore mushrooms flanking the central cap
    for side, bx, by, sc_m in ((-1.0, -4.6, 14.8, 0.56), (1.0, 4.8, 14.2, 0.52)):
        sc.add_spline_tube(
            [(side * 2.4, 10.2, 1.8), (bx * 0.85, by - 1.5, 2.0), (bx, by, 1.8)],
            [0.85 * sc_m, 0.65 * sc_m, 0.55 * sc_m], None, mat_id=page, part_id=17, n_rings=7, n_sides=8,
        )
        sc.sculpt_ellipsoid((bx, by + 1.0 * sc_m, 1.8), (3.4 * sc_m, 2.2 * sc_m, 3.2 * sc_m), em, part_id=18)
        sc.sculpt_ellipsoid((bx, by + 0.2 * sc_m, 1.8), (2.8 * sc_m, 0.8 * sc_m, 2.6 * sc_m), lime, part_id=19)

    # Curling thorny emerald vine tendrils spiraling out of the pages
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                (side * 1.5, 10.0, 2.0),
                (side * 6.8, 12.2, 3.2),
                (side * 10.8, 16.4, 2.2),
                (side * 8.6, 20.2, 0.8),
            ],
            [0.85, 0.68, 0.48, 0.22], None,
            mat_id=leaf, part_id=20 + (0 if side < 0 else 1), relief=RELIEF_BARK, n_rings=12, n_sides=8,
        )
        # Floating glowing spore motes
        sc.sculpt_ellipsoid((side * 7.6, 21.8, 1.6), (0.75, 0.75, 0.75), lime, part_id=22)


# ==============================================================================
# 6. STAFF_ECLIPSE_PRISM (Slot 5 | raised)
# ==============================================================================
def _build_staff_eclipse_prism(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    obs = m["obsidian"]
    sgold = m["solar_gold"]
    gold = m["gold"]
    vpurp = m["void_purple"]
    core = m["cyan_core"]

    # Twisted obsidian spire shaft with spiral flutes & gold grip at (0, 6.0, 0)
    sc.add_spline_tube(
        [(0.0, 1.6, 0.0), (0.0, 12.0, 0.0), (0.0, 22.8, 0.0)],
        [0.95, 1.25, 1.48], None,
        mat_id=obs, part_id=1, relief=RELIEF_FLUTED_ARMOR,
        n_rings=18, n_sides=12, ridge_amp=0.14, ridge_freq=4, twist=4.2,
    )
    _add_wrapped_grip(sc, 3.8, 9.2, 1.38, obs, gold, sgold, part_base=2, mat_gem=vpurp, n_wraps=3)

    # Helical gold filigree ribbon coiling up the upper shaft
    h_pts = []
    for i in range(14):
        t = i / 13.0
        a = t * math.tau * 1.5
        h_pts.append((math.cos(a) * 1.68, 10.4 + t * 11.6, math.sin(a) * 1.68))
    sc.add_spline_tube(h_pts, 0.42, 0.42, mat_id=gold, part_id=6, n_rings=14, n_sides=6)

    # Gothic obsidian & gold flaring calyx crown supporting the eclipse corona
    sc.add_lofted_shell(
        [(0.0, 20.6, 0.0), (0.0, 22.4, 0.0), (0.0, 23.8, 0.0)],
        lambda vt, th: (
            (1.6 + 2.2 * (vt ** 1.3)) * (1.0 + 0.14 * math.cos(th * 6.0)),
            (1.6 + 1.9 * (vt ** 1.3)) * (1.0 + 0.14 * math.cos(th * 6.0)),
        ),
        obs, part_id=7, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=16,
    )
    sc.add_ring_torus((0.0, 22.4, 0.0), 2.55, 0.55, sgold, part_id=8, rot_mat=_rx(90.0), n_seg=18, n_sides=8)

    # Blazing solar-gold corona ring centered at (0, 29.8, 0)
    cy = 29.8
    sc.add_ring_torus((0.0, cy, 0.0), 6.4, 1.05, sgold, part_id=10, relief=RELIEF_FLUTED_ARMOR, n_seg=28, n_sides=10)
    # Inner tilted obsidian eclipse crescent arc
    sc.add_ring_torus(
        (0.0, cy, 0.4), 5.3, 0.65, obs, part_id=11,
        rot_mat=_ry(22.0), arc_rad=math.pi * 1.35, start_rad=-0.45, n_seg=18, n_sides=8,
    )

    # 12 Alternating long & short solar-gold corona sun rays
    for ri in range(12):
        a = ri * (math.tau / 12.0)
        ca, sa = math.cos(a), math.sin(a)
        is_long = (ri % 2 == 0)
        r_len = 3.25 if is_long else 1.85
        r_rad = 0.88 if is_long else 0.62
        # Skip the bottom stem ray so it merges cleanly into the calyx
        if ri == 9:
            continue
        sc.add_crystal_prism(
            (ca * 6.9, cy + sa * 6.9, 0.0),
            (ca, sa, 0.0),
            r_len, r_rad, sgold if is_long else gold, part_id=12 + (ri % 2), n_sides=4, tip_frac=0.65,
        )

    # Floating faceted void_purple diamond prism eclipsed by blazing cyan_core inner shard!
    sc.add_faceted_gem((0.0, cy, 0.0), (3.1, 4.5, 2.8), vpurp, part_id=15, rot_mat=_ry(18.0), n_sides=8)
    sc.add_faceted_gem((0.0, cy, 0.0), (1.9, 5.2, 1.9), core, part_id=16, rot_mat=_ry(40.0), n_sides=6)
    # Orbiting mini starlight diamond ring
    sc.add_ring_torus((0.0, cy, 0.0), 4.1, 0.36, core, part_id=17, rot_mat=_rx(70.0) @ _rz(-18.0), n_seg=20, n_sides=6)


# ==============================================================================
# 7. STAFF_VESPERA_BEE (Slot 6 | raised)
# ==============================================================================
def _build_staff_vespera_bee(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    chitin = m["obsidian"]
    gold = m["gold"]
    honey = m["honey_amber"]
    gcore = m["gold_core"]
    glass = m["glass_ice"]

    # Dark chitin-and-gold crooked shepherd scepter shaft (RELIEF_CHITIN + gold stripe swap!)
    crook_pts = [
        (0.0, 1.8, 0.0),
        (0.0, 7.0, 0.0),
        (-0.4, 15.5, 0.0),
        (-1.2, 23.5, 0.0),
        (-2.6, 30.8, 0.2),
        (-0.5, 35.8, 0.2),
        (4.8, 36.6, 0.0),
        (8.4, 33.4, -0.2),
        (7.2, 29.6, 0.0),
    ]
    sc.add_spline_tube(
        crook_pts,
        [0.85, 1.32, 1.38, 1.42, 1.35, 1.22, 1.10, 0.92, 0.65],
        None,
        mat_id=chitin, part_id=1, relief=RELIEF_CHITIN, n_rings=24, n_sides=12,
    )
    # Gold grip ferrules & pointed bee-stinger butt finial
    _add_wrapped_grip(sc, 3.8, 8.8, 1.42, chitin, gold, gold, part_base=2, mat_gem=gcore, n_wraps=3, relief_grip=RELIEF_CHITIN)
    sc.add_crystal_prism((0.0, 2.0, 0.0), (0.0, -1.0, 0.0), 1.8, 0.85, chitin, part_id=6, n_sides=6)

    # Royal golden choker collar at the wing root (y=23.2)
    sc.add_ring_torus((-1.2, 23.2, 0.0), 2.0, 0.62, gold, part_id=7, rot_mat=_rx(90.0), n_seg=18, n_sides=8)

    # Suspended golden hexagonal honeycomb lantern hanging from the crook at (5.2, 25.0, 0.0)!
    lx, ly = 5.2, 24.8
    # Short golden chain suspension hook
    sc.sculpt_capsule((6.8, 30.0, 0.0), (lx, ly + 4.4, 0.0), 0.36, 0.36, gold, part_id=9)
    # Hexagonal golden crown cap & base saucer
    sc.add_crystal_prism((lx, ly + 2.8, 0.0), (0.0, 1.0, 0.0), 2.4, 3.6, gold, part_id=10, n_sides=6, tip_frac=0.62)
    sc.add_crystal_prism((lx, ly - 2.6, 0.0), (0.0, -1.0, 0.0), 2.0, 3.2, gold, part_id=10, n_sides=6, tip_frac=0.60)
    # Inner glowing hexagonal honeycomb nectar lantern core
    sc.add_crystal_prism((lx, ly - 2.6, 0.0), (0.0, 1.0, 0.0), 5.6, 2.85, gcore, part_id=11, n_sides=6, tip_frac=0.05)
    # 6 External golden honeycomb cage ribs framing the glowing honey core
    for k in range(6):
        a = k * (math.tau / 6.0)
        rx, rz = math.cos(a) * 3.1, math.sin(a) * 3.1
        sc.sculpt_capsule((lx + rx, ly - 2.6, rz), (lx + rx, ly + 2.8, rz), 0.42, 0.42, gold, part_id=12)
    sc.add_ring_torus((lx, ly + 0.1, 0.0), 3.15, 0.42, honey, part_id=13, rot_mat=_rx(90.0), n_seg=18, n_sides=6)

    # 3 Glowing sculpted nectar droplets dripping below the honeycomb lantern!
    for dy, dr, dm in ((20.6, 1.05, honey), (18.6, 0.82, gcore), (16.8, 0.58, gcore)):
        sc.sculpt_ellipsoid((lx, dy, 0.2), (dr * 0.82, dr * 1.25, dr * 0.82), dm, part_id=14)

    # Flanking delicate curved translucent crystal bee wings!
    sc.add_veined_insect_wing(
        (-1.4, 23.6, -0.6), (-11.6, 28.4, -1.6), width=3.8, side=-1.0,
        mat_membrane=glass, mat_vein=gold, part_base=18, arch_z=1.2,
    )
    sc.add_veined_insect_wing(
        (-1.4, 21.8, -0.8), (-9.4, 20.0, -1.8), width=2.5, side=-1.0,
        mat_membrane=glass, mat_vein=gold, part_base=20, arch_z=0.8,
    )
    sc.add_veined_insect_wing(
        (-0.8, 23.4, -0.6), (9.8, 20.8, -1.8), width=2.8, side=1.0,
        mat_membrane=glass, mat_vein=gold, part_base=22, arch_z=1.0,
    )


# ==============================================================================
# 8. WHIP_SOUL_VINE (Slot 7 | tool)
# ==============================================================================
def _build_whip_soul_vine(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    bone = m["ivory_bone"]
    em = m["emerald"]
    teal = m["soul_teal"]
    core = m["cyan_core"]
    dark = m["leather_dark"]

    # Gnarled bone-and-emerald handle centered at (0, 6.0, 0)
    _add_wrapped_grip(sc, 3.4, 10.8, 1.25, bone, em, bone, part_base=1, mat_gem=core, n_wraps=4, relief_grip=RELIEF_BONE_VEIN)
    # Horned bone knuckle collar guard at y=11.0
    sc.add_lofted_shell(
        [(0.0, 9.8, 0.0), (0.0, 11.2, 0.0), (0.0, 12.2, 0.0)],
        lambda vt, th: (
            (1.5 + 1.4 * math.sin(vt * math.pi)) * (1.0 + 0.18 * math.cos(th * 4.0)),
            (1.4 + 1.1 * math.sin(vt * math.pi)),
        ),
        bone, part_id=6, relief=RELIEF_BONE_VEIN, n_rings=8, n_sides=14,
    )
    sc.add_ring_torus((0.0, 10.6, 0.0), 1.65, 0.42, dark, part_id=7, rot_mat=_rx(90.0), n_seg=14, n_sides=6)

    # Dramatic S-coiled braided luminous soul_teal spectral vine lash
    whip_pts = [
        (0.0, 11.6, 0.0),
        (5.4, 14.6, 1.4),
        (9.4, 19.8, 0.6),
        (4.2, 24.0, -1.2),
        (-5.6, 25.4, -0.8),
        (-9.6, 30.2, 0.8),
        (-3.0, 35.4, 1.2),
        (6.4, 35.8, 0.2),
        (9.8, 33.2, -0.4),
    ]
    sc.add_spline_tube(
        whip_pts,
        [1.52, 1.38, 1.28, 1.15, 1.05, 0.94, 0.82, 0.66, 0.46],
        None,
        mat_id=teal, part_id=10, relief=RELIEF_BARK,
        n_rings=28, n_sides=10, ridge_amp=0.14, ridge_freq=3, twist=6.5,
    )

    # Intertwined luminous cyan_core spectral energy vine hugging the main whip
    P_w, T_w, N_w, B_w, _ = eval_catmull_rom(whip_pts, 28)
    strand_pts = []
    for i in range(28):
        t = i / 27.0
        a = t * math.tau * 3.5
        r_off = (1.35 - 0.82 * t)
        p_s = P_w[i] + (math.cos(a) * N_w[i] + math.sin(a) * B_w[i]) * r_off
        strand_pts.append((float(p_s[0]), float(p_s[1]), float(p_s[2])))
    sc.add_spline_tube(
        strand_pts,
        lambda t: 0.48 * (1.0 - 0.48 * t), None,
        mat_id=core, part_id=11, n_rings=26, n_sides=6,
    )

    # 12 Bristling emerald & bone thorn spikes along the S-coils
    for si in range(3, 25, 2):
        p_base = P_w[si]
        ang = si * 1.45
        d_thorn = math.cos(ang) * N_w[si] + math.sin(ang) * B_w[si] + 0.35 * T_w[si]
        d_thorn = d_thorn / max(1e-5, float(np.linalg.norm(d_thorn)))
        mat_th = bone if si % 4 == 3 else em
        sc.add_crystal_prism(
            (float(p_base[0]), float(p_base[1]), float(p_base[2])),
            (float(d_thorn[0]), float(d_thorn[1]), float(d_thorn[2])),
            2.65, 0.62, mat_th, part_id=14 + (si % 2), n_sides=4, tip_frac=0.65,
        )

    # Barbed spectral rose-fang lash tip at (9.8, 33.2, -0.4)
    tip_p = np.array([9.8, 33.2, -0.4], dtype=np.float32)
    sc.sculpt_ellipsoid(tuple(tip_p), (1.6, 1.5, 1.4), em, part_id=18)
    sc.add_crystal_prism(tuple(tip_p), (0.85, -0.52, 0.1), 4.4, 1.05, core, part_id=19, n_sides=4, tip_frac=0.72)
    sc.add_crystal_prism(tuple(tip_p), (0.35, -0.92, 0.2), 3.0, 0.72, bone, part_id=20, n_sides=4, tip_frac=0.70)
    sc.add_crystal_prism(tuple(tip_p), (0.95, 0.25, -0.1), 2.8, 0.68, bone, part_id=20, n_sides=4, tip_frac=0.70)


# ==============================================================================
# 9. DAGGER_SHADOW_KUNAI (Slot 8 | tool)
# ==============================================================================
def _build_dagger_shadow_kunai(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    obs = m["obsidian"]
    gold = m["gold"]
    crim = m["crimson_metal"]
    ind = m["rogue_indigo"]
    silv = m["silver"]
    vcore = m["void_core"]

    # Iconic golden kunai finger-ring pommel at y=3.2
    sc.add_ring_torus((0.0, 3.2, 0.0), 2.15, 0.68, gold, part_id=1, n_seg=20, n_sides=8)

    # Billowing crimson silk assassin ribbon streaming dynamically from finger-ring!
    sc.add_spline_tube(
        [
            (-2.0, 3.2, -0.3),
            (-6.8, 4.8, -1.0),
            (-11.4, 10.0, -0.6),
            (-10.2, 16.4, -1.2),
            (-7.8, 20.4, -0.8),
        ],
        [0.62, 1.32, 1.48, 1.15, 0.35],
        [0.32, 0.38, 0.42, 0.34, 0.18],
        mat_id=crim, part_id=2, relief=RELIEF_BROCADE, n_rings=16, n_sides=8,
    )
    # Gold ribbon clasp & tassel end bead
    sc.sculpt_ellipsoid((-2.2, 3.2, -0.3), (0.85, 0.85, 0.85), gold, part_id=3)
    sc.sculpt_ellipsoid((-7.8, 20.4, -0.8), (0.65, 0.65, 0.65), gold, part_id=3)

    # Diamond-wrapped indigo grip centered at (0, 6.0..12.2, 0)
    _add_wrapped_grip(sc, 5.2, 12.2, 1.16, ind, gold, gold, part_base=4, n_wraps=4)

    # Sharp twin-finned swept shadow assassin crossguard
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                (0.0, 12.6, 0.0),
                (side * 4.4, 12.0, 0.3),
                (side * 8.2, 16.2, 0.0),
            ],
            [1.35, 1.05, 0.28], [1.10, 0.82, 0.24],
            mat_id=obs, part_id=9, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8,
        )
        sc.sculpt_capsule((side * 1.4, 12.6, 0.8), (side * 5.8, 14.4, 0.4), 0.42, 0.25, gold, part_id=10)
        sc.sculpt_capsule((side * 1.4, 12.6, -0.8), (side * 5.8, 14.4, -0.4), 0.42, 0.25, gold, part_id=10)

    # Sleek razor-deadly swept obsidian leaf-blade (narrower diamond silhouette + blazing void_core fuller!)
    sc.add_ornate_blade(
        (0.0, 13.0, 0.0), (0.0, 36.8, 0.0),
        width=4.0, thickness=1.55,
        mat_blade=obs, mat_fuller=vcore, mat_guard=gold,
        part_id=12, guard_span=0.0,
    )
    # Proud blazing hollow void_core central shadow rune fuller on BOTH faces!
    for sz in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 15.2, sz * 1.38), (0.0, 30.8, sz * 0.72), 0.82, 0.26, vcore, part_id=13)
        sc.add_faceted_gem((0.0, 21.0, sz * 1.25), (1.05, 2.25, 0.65), vcore, part_id=13, n_sides=4)

    # Gleaming silver-amethyst beveled outer razor edges + mid-blade twin hooked kunai fins!
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                (side * 3.1, 14.0, 0.0),
                (side * 4.9, 19.6, 0.0),
                (side * 3.6, 27.0, 0.0),
                (side * 0.3, 36.4, 0.0),
            ],
            [0.50, 0.68, 0.50, 0.20], [0.44, 0.58, 0.44, 0.20],
            mat_id=silv, part_id=14, n_rings=14, n_sides=6,
        )
        # Sharp swept twin shadow kunai fin barbs jutting out at lower-mid blade
        sc.add_crystal_prism(
            (side * 4.2, 19.2, 0.0), (side * 0.90, -0.45, 0.0),
            3.8, 0.92, obs, part_id=15, n_sides=4, tip_frac=0.72,
        )
    # Prominent glowing void eye rune on guard collar (both faces!)
    for sz in (-1.0, 1.0):
        sc.add_faceted_gem((0.0, 13.4, sz * 1.75), (1.35, 1.85, 0.95), vcore, part_id=16, n_sides=6)


# ==============================================================================
# 10. CHAKRAM_BLOOD_JESTER (Slot 9 | tool)
# ==============================================================================
def _build_chakram_blood_jester(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    crim = m["crimson_metal"]
    gold = m["gold"]
    silv = m["silver"]
    leath = m["leather_dark"]
    ccore = m["crimson_core"]

    cy = 17.5
    # Inner ergonomic wrapped leather grip bar near y=6.0..8.0 so player grips rim cleanly!
    sc.sculpt_capsule((-3.8, 7.6, 0.0), (3.8, 7.6, 0.0), 1.35, 1.35, leath, part_id=1, relief=RELIEF_BARK)
    for sx in (-3.6, 3.6):
        sc.sculpt_ellipsoid((sx, 7.6, 0.0), (1.45, 1.65, 1.55), gold, part_id=2)

    # Harlequin crimson-and-gold main chakram wheel (RELIEF_HARLEQUIN + gold diamond swap!)
    sc.add_ring_torus(
        (0.0, cy, 0.0), 9.4, 1.85, crim, part_id=5,
        relief=RELIEF_HARLEQUIN, n_seg=32, n_sides=12,
    )
    # Raised inner & outer gold filigree trim rings
    sc.add_ring_torus((0.0, cy, 0.0), 7.6, 0.58, gold, part_id=6, n_seg=28, n_sides=8)
    sc.add_ring_torus((0.0, cy, 0.0), 11.1, 0.52, gold, part_id=7, n_seg=28, n_sides=8)

    # 6 Swept curved razor-scythe blades swirling clockwise around the chakram perimeter!
    for bi in range(6):
        a0 = bi * (math.tau / 6.0) + 0.18
        a1 = a0 + 0.42
        a2 = a0 + 0.84
        p0 = (math.cos(a0) * 10.6, cy + math.sin(a0) * 10.6, 0.0)
        p1 = (math.cos(a1) * 13.8, cy + math.sin(a1) * 13.8, 0.25)
        p2 = (math.cos(a2) * 14.6, cy + math.sin(a2) * 14.6, 0.0)
        # Beveled metallic crescent razor blade
        sc.add_spline_tube(
            [p0, p1, p2],
            [1.45, 1.05, 0.24], [0.68, 0.48, 0.16],
            mat_id=silv, part_id=10 + (bi % 3), relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=6,
        )
        # Crimson blood-edge trim along outer blade arc
        p_e1 = (math.cos(a1) * 14.4, cy + math.sin(a1) * 14.4, 0.15)
        sc.sculpt_capsule(p0, p_e1, 0.56, 0.34, ccore, part_id=14)

    # 3 Internal jester-cap filigree spokes + 3 golden jester bells
    for si in range(3):
        a = si * (math.tau / 3.0) + math.pi * 0.5
        ca, sa = math.cos(a), math.sin(a)
        sc.sculpt_capsule((0.0, cy, 0.0), (ca * 7.6, cy + sa * 7.6, 0.0), 0.78, 0.62, gold, part_id=18)
        # Golden Pierrot jester bell seated on alternating rim vertices
        ba = a + math.pi / 3.0
        bx, by = math.cos(ba) * 11.4, cy + math.sin(ba) * 11.4
        sc.sculpt_ellipsoid((bx, by, 0.5), (1.35, 1.35, 1.35), gold, part_id=20)
        sc.add_ring_torus((bx, by, 0.5), 1.38, 0.25, crim, part_id=21, rot_mat=_rx(80.0), n_seg=12, n_sides=6)

    # Central crimson-gold hub & proud blazing faceted blood-ruby core gem!
    sc.add_ring_torus((0.0, cy, 0.0), 3.15, 0.85, gold, part_id=23, n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, cy, 0.0), (2.85, 2.85, 2.75), ccore, part_id=24, n_sides=8)


# ==============================================================================
# 11. HAMMER_SUN_PALADIN (Slot 10 | tool)
# ==============================================================================
def _build_hammer_sun_paladin(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    sgold = m["solar_gold"]
    gold = m["gold"]
    ivory = m["paladin_ivory"]
    leath = m["leather_warm"]
    fcore = m["flame_core"]

    # Fluted two-handed ivory-and-gold warhammer haft
    sc.add_spline_tube(
        [(0.0, 2.4, 0.0), (0.0, 12.5, 0.0), (0.0, 23.0, 0.0)],
        [1.25, 1.48, 1.72], None,
        mat_id=ivory, part_id=1, relief=RELIEF_FLUTED_ARMOR,
        n_rings=16, n_sides=12, ridge_amp=0.10, ridge_freq=6,
    )
    _add_wrapped_grip(sc, 4.3, 9.8, 1.54, leath, gold, sgold, part_base=2, mat_gem=fcore, n_wraps=4)
    # Flared golden neck collar below hammer head
    sc.add_lofted_shell(
        [(0.0, 20.0, 0.0), (0.0, 21.6, 0.0), (0.0, 22.8, 0.0)],
        lambda vt, th: (1.7 + 1.8 * (vt ** 1.2), 1.7 + 1.6 * (vt ** 1.2)),
        gold, part_id=7, relief=RELIEF_FLUTED_ARMOR, n_rings=7, n_sides=16,
    )

    # Heavy chamfered twin-faced golden warhammer head!
    hy = 27.4
    sc.add_beveled_box(
        (0.0, hy, 0.0), (18.4, 10.2, 8.8), 1.75,
        sgold, part_id=10, relief=RELIEF_FLUTED_ARMOR,
    )
    # Recessed paladin_ivory cathedral side relief panels
    sc.add_beveled_box((0.0, hy, 0.0), (11.6, 8.2, 9.4), 0.95, ivory, part_id=11, relief=RELIEF_FLUTED_ARMOR)

    # Twin forged heavy golden striking faces with pyramid impact bosses
    for side in (-1.0, 1.0):
        sc.add_beveled_box(
            (side * 9.5, hy, 0.0), (2.8, 11.2, 9.6), 0.85,
            gold, part_id=12 + (0 if side < 0 else 1), relief=RELIEF_FLUTED_ARMOR,
        )
        # Forged pyramid bosses on each striking face
        for dy in (-2.6, 2.6):
            for dz in (-2.2, 2.2):
                sc.add_crystal_prism(
                    (side * 10.6, hy + dy, dz), (side, 0.0, 0.0),
                    1.25, 0.95, sgold, part_id=14, n_sides=4, tip_frac=0.80,
                )

    # Embossed blazing 8-ray sunburst centerpiece proud on BOTH front (+Z) and back (-Z) faces!
    for sz in (-1.0, 1.0):
        zf = sz * 5.05
        sc.add_ring_torus((0.0, hy, zf), 2.95, 0.62, gold, part_id=16, n_seg=20, n_sides=8)
        sc.add_faceted_gem((0.0, hy, zf + sz * 0.55), (2.45, 2.45, 1.35), fcore, part_id=17, n_sides=8)
        for ri in range(8):
            a = ri * (math.tau / 8.0)
            ca, sa = math.cos(a), math.sin(a)
            sc.add_crystal_prism(
                (ca * 2.75, hy + sa * 2.75, zf), (ca, sa, 0.0),
                2.35 if ri % 2 == 0 else 1.65, 0.62, sgold, part_id=18, n_sides=4, tip_frac=0.70,
            )

    # Top regal golden paladin crown spike finial
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 5.2, 2.15, gold, part_id=20, n_sides=4, tip_frac=0.68)
    for side in (-1.0, 1.0):
        sc.add_crystal_prism(
            (side * 3.8, 32.2, 0.0), (side * 0.25, 1.0, 0.0),
            2.6, 1.05, sgold, part_id=21, n_sides=4, tip_frac=0.65,
        )


# ==============================================================================
# 12. LANCE_AEGIS_RADIANT (Slot 11 | tool)
# ==============================================================================
def _build_lance_aegis_radiant(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    ivory = m["paladin_ivory"]
    sgold = m["solar_gold"]
    gold = m["gold"]
    silv = m["silver"]
    blue = m["starlight_blue"]
    core = m["cyan_core"]

    # Weighted tournament butt counterweight & royal grip at (0, 6.0, 0)
    _add_wrapped_grip(sc, 3.4, 9.6, 1.32, blue, gold, sgold, part_base=1, mat_gem=core, n_wraps=4)

    # Flared fluted golden conical vamplate hand-guard above grip (y=9.4..17.2)
    sc.add_lofted_shell(
        [(0.0, 9.4, 0.0), (0.0, 12.6, 0.0), (0.0, 17.2, 0.0)],
        lambda vt, th: (
            (6.4 * (1.0 - 0.58 * (vt ** 0.85))) * (1.0 + 0.09 * math.cos(th * 8.0)),
            (5.8 * (1.0 - 0.56 * (vt ** 0.85))) * (1.0 + 0.09 * math.cos(th * 8.0)),
        ),
        sgold, part_id=6, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=24,
    )
    # Raised ivory & gold vamplate bottom lip rim + proud radiant heraldic starlight gems
    sc.add_ring_torus((0.0, 9.8, 0.0), 6.2, 0.72, gold, part_id=7, rot_mat=_rx(90.0), n_seg=24, n_sides=8)
    for k in range(4):
        a = k * (math.pi * 0.5)
        sc.add_faceted_gem((math.cos(a) * 5.65, 11.6, math.sin(a) * 5.35), (1.15, 1.48, 1.15), core, part_id=8, n_sides=6)

    # Spiraled tournament ivory-and-gold jousting lance shaft (ridge_freq=5, twist=5.0)
    sc.add_spline_tube(
        [(0.0, 16.4, 0.0), (0.0, 23.8, 0.0), (0.0, 30.8, 0.0)],
        [2.65, 1.95, 1.25], None,
        mat_id=ivory, part_id=12, relief=RELIEF_FLUTED_ARMOR,
        n_rings=20, n_sides=16, ridge_amp=0.16, ridge_freq=5, twist=5.0,
    )
    # Spiral inlaid gold filigree vine winding up the tournament shaft
    g_pts = []
    for i in range(18):
        t = i / 17.0
        a = t * math.tau * 2.0
        r = 2.72 - 1.35 * t
        g_pts.append((math.cos(a) * r, 16.8 + t * 13.5, math.sin(a) * r))
    sc.add_spline_tube(g_pts, lambda t: 0.46 - 0.16 * t, None, mat_id=gold, part_id=13, n_rings=18, n_sides=6)

    # Golden pennon collar ring & gleaming diamond jousting spear-point!
    sc.add_ring_torus((0.0, 30.2, 0.0), 1.65, 0.55, sgold, part_id=15, rot_mat=_rx(90.0), n_seg=18, n_sides=8)
    sc.add_ornate_blade(
        (0.0, 30.2, 0.0), (0.0, 37.5, 0.0),
        width=2.45, thickness=1.40,
        mat_blade=silv, mat_fuller=core, mat_guard=gold,
        part_id=16, guard_span=0.0,
    )
    for sz in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 31.2, sz * 1.15), (0.0, 36.2, sz * 0.52), 0.55, 0.22, core, part_id=17)

    # Fluttering sapphire-and-gold silk tournament pennon streaming from lance neck!
    sc.add_billowing_cloth(
        top_pts=[(1.2, 30.0, 0.0), (5.2, 29.6, 0.8), (9.2, 28.0, -0.4), (12.4, 27.2, 0.5)],
        bot_pts=[(1.2, 26.2, 0.0), (5.0, 24.4, 0.6), (8.8, 22.8, -0.5), (12.2, 22.2, 0.4)],
        mat_id=blue, part_id=20, relief=RELIEF_BROCADE,
        belly=1.6, belly_dir=(0.0, 0.0, 1.0), pleat_amp=0.65, pleat_freq=3,
        tatter_amp=0.26, seed=11, n_u=14, n_v=10, trim_mat=gold,
    )


# ==============================================================================
# 13. LUTE_SAKURA_CHIME (Slot 12 | carry)
# ==============================================================================
def _build_lute_sakura_chime(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    wood = m["mahogany"]
    sakura = m["sakura_pink"]
    parch = m["parchment"]
    gold = m["gold"]
    silv = m["silver"]
    dark = m["leather_dark"]

    # Ribbed pear-shaped rosewood lute bowl (deep vaulted wooden back + curved front belly)
    sc.add_lofted_shell(
        [(0.0, 2.2, 0.0), (0.0, 6.8, 0.0), (0.0, 11.4, 0.0), (0.0, 14.8, 0.0)],
        lambda vt, th: (
            (1.9 + 5.6 * math.sin((vt ** 0.72) * math.pi * 0.92)) * (1.0 + 0.05 * abs(math.cos(th * 4.5))),
            # Deep vaulted back (sin(th) < 0), gently cambered front soundboard (sin(th) > 0)
            (1.6 + 4.4 * math.sin((vt ** 0.72) * math.pi * 0.92)) * (0.58 if math.sin(th) > 0 else 1.05),
        ),
        wood, part_id=1, relief=RELIEF_WOOD_PLANKS, n_rings=14, n_sides=22,
    )

    # Sculpted sakura-tinted birch/parchment front soundboard inlay face
    sc.add_lofted_shell(
        [(0.0, 2.9, 1.2), (0.0, 7.2, 1.2), (0.0, 11.6, 1.1), (0.0, 14.2, 0.8)],
        lambda vt, th: (
            (1.3 + 4.7 * math.sin((vt ** 0.74) * math.pi * 0.92)),
            (1.5 + 1.8 * math.sin((vt ** 0.74) * math.pi * 0.92)) * (1.0 if math.sin(th) >= 0 else 0.12),
        ),
        sakura, part_id=2, relief=RELIEF_BROCADE, n_rings=12, n_sides=18,
    )

    # Recessed dark sound-hole + golden sakura filigree rosette ring
    sc.sculpt_ellipsoid((0.0, 8.8, 3.65), (2.15, 2.15, 0.52), dark, part_id=4)
    sc.add_ring_torus((0.0, 8.8, 3.85), 2.35, 0.42, gold, part_id=5, n_seg=22, n_sides=8)
    _add_sakura_blossom(sc, (0.0, 8.8, 3.92), 1.65, np.eye(3, dtype=np.float32), sakura, gold, part_base=6)

    # Carved mahogany bridge & tailpiece
    sc.add_beveled_box((0.0, 4.9, 3.55), (5.2, 1.05, 1.05), 0.25, wood, part_id=9)
    sc.add_beveled_box((0.0, 4.9, 3.95), (4.4, 0.42, 0.42), 0.12, parch, part_id=9)

    # Slender fretted rosewood neck (y=14.2..21.4)
    sc.add_beveled_box((0.0, 17.8, 0.85), (2.25, 7.6, 1.55), 0.32, wood, part_id=10, relief=RELIEF_WOOD_PLANKS)
    for fy in (15.2, 16.6, 18.0, 19.4, 20.7):
        sc.sculpt_capsule((-1.1, fy, 1.68), (1.1, fy, 1.68), 0.18, 0.18, gold, part_id=11)

    # Classic angled lute pegbox bent backward with golden tuning pegs!
    sc.add_beveled_box((0.0, 22.4, -0.65), (2.3, 3.4, 1.45), 0.32, wood, part_id=12, rot_mat=_rx(-36.0))
    for side in (-1.0, 1.0):
        for py, pz in ((21.8, -0.3), (23.2, -1.2)):
            sc.sculpt_capsule((side * 1.1, py, pz), (side * 2.6, py + 0.1, pz), 0.30, 0.24, gold, part_id=13)
            sc.sculpt_ellipsoid((side * 2.75, py + 0.1, pz), (0.48, 0.58, 0.42), gold, part_id=13)

    # 4 Crisp taut silver lute strings stretching from bridge to nut
    for sx in (-0.75, -0.25, 0.25, 0.75):
        sc.sculpt_capsule((sx * 1.35, 5.2, 4.15), (sx * 0.88, 21.0, 1.85), 0.24, 0.22, silv, part_id=15)

    # Dangling golden sakura chime bell + pink ribbon tassel off the pegbox!
    sc.sculpt_capsule((2.5, 22.0, -0.3), (5.0, 19.6, 0.6), 0.24, 0.24, sakura, part_id=17)
    sc.add_lofted_shell(
        [(5.0, 17.2, 0.6), (5.0, 18.6, 0.6), (5.0, 19.8, 0.6)],
        lambda vt, th: (1.55 - 0.95 * (vt ** 1.3), 1.55 - 0.95 * (vt ** 1.3)),
        gold, part_id=18, n_rings=8, n_sides=14,
    )
    sc.sculpt_ellipsoid((5.0, 16.9, 0.6), (0.62, 0.62, 0.62), gold, part_id=19)
    sc.sculpt_capsule((5.0, 16.5, 0.6), (5.5, 14.4, 0.8), 0.45, 0.78, sakura, part_id=20)


# ==============================================================================
# 14. HARP_CELESTIAL_SYMPHONY (Slot 13 | raised)
# ==============================================================================
def _build_harp_celestial_symphony(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    ivory = m["paladin_ivory"]
    gold = m["gold"]
    sgold = m["solar_gold"]
    blue = m["starlight_blue"]
    core = m["cyan_core"]

    # Sculpted golden starlight pedestal grip base centered cleanly around (0, 6.0, 0)
    sc.add_lofted_shell(
        [(0.0, 2.0, 0.0), (0.0, 4.8, 0.0), (0.0, 7.8, 0.0)],
        lambda vt, th: (
            (3.4 - 1.4 * math.sin(vt * math.pi)) * (1.0 + 0.10 * math.cos(th * 6.0)),
            (2.8 - 0.9 * math.sin(vt * math.pi)),
        ),
        gold, part_id=1, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=16,
    )
    sc.add_ring_torus((0.0, 2.4, 0.0), 3.6, 0.65, sgold, part_id=2, rot_mat=_rx(90.0), n_seg=18, n_sides=8)

    # Vaulted starlight-blue & gold concert soundbox curving gracefully up-right
    sbox_pts = [
        (0.4, 6.2, 0.0),
        (4.6, 12.2, 0.0),
        (8.6, 19.6, 0.0),
        (10.6, 26.8, 0.0),
    ]
    sc.add_spline_tube(
        sbox_pts,
        [2.35, 2.15, 1.75, 1.25],
        [2.15, 1.95, 1.55, 1.15],
        mat_id=blue, part_id=4, relief=RELIEF_BROCADE, n_rings=14, n_sides=12,
    )
    # Raised golden trim spine along the outer edge of the soundbox
    sc.add_spline_tube(
        [(1.8, 6.0, 0.0), (6.2, 12.0, 0.0), (10.1, 19.5, 0.0), (11.5, 26.8, 0.0)],
        [0.65, 0.58, 0.52, 0.45], None, mat_id=gold, part_id=5, n_rings=12, n_sides=8,
    )

    # Sculpted golden swan-neck harmonic curve arching across the top!
    neck_pts = [
        (-8.6, 33.4, 0.0),
        (-3.6, 29.2, 0.0),
        (2.4, 30.2, 0.0),
        (7.4, 31.8, 0.0),
        (11.0, 27.2, 0.0),
    ]
    sc.add_spline_tube(
        neck_pts,
        [1.45, 1.18, 1.05, 1.12, 1.15],
        [1.15, 0.95, 0.88, 0.92, 0.95],
        mat_id=sgold, part_id=8, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=10,
    )
    # Starlight crown jewel at the upper harp apex
    sc.add_faceted_gem((-8.6, 34.4, 0.0), (1.75, 2.25, 1.55), core, part_id=9, n_sides=6)

    # Golden harp front pillar supporting the angel-wing crest
    sc.add_spline_tube(
        [(-1.0, 6.4, 0.0), (-5.2, 18.8, 0.2), (-8.6, 33.2, 0.0)],
        [1.35, 1.22, 1.15], None, mat_id=gold, part_id=10, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=10,
    )
    # Feathered angel-wing front pillar fanning gracefully along the left silhouette!
    sc.add_feathered_wing(
        root=(-1.8, 9.5, -0.2),
        shoulder=(-6.8, 22.0, 0.2),
        tip=(-9.2, 34.2, -0.2),
        side=-1.0,
        mat_covert=gold, mat_primary=ivory, mat_tip=core,
        part_base=12, spread=1.0, flap_z=0.0,
        n_feathers=7, feather_len=7.4, feather_width=1.85,
        down_vec=(-0.75, -0.66, -0.15),
    )

    # 5 Taut glowing cyan_core celestial harmonic strings spanning neck -> soundbox!
    string_pairs = [
        ((-5.2, 30.2, 0.0), (0.8, 8.2, 0.0)),
        ((-2.2, 29.4, 0.0), (2.8, 11.2, 0.0)),
        ((0.8, 29.8, 0.0), (5.0, 14.8, 0.0)),
        ((3.8, 30.8, 0.0), (7.2, 18.6, 0.0)),
        ((6.8, 31.2, 0.0), (9.2, 22.6, 0.0)),
    ]
    for p_top, p_bot in string_pairs:
        sc.sculpt_capsule(p_bot, p_top, 0.36, 0.36, core, part_id=20)
        # Golden tuning pin bead on the harmonic neck
        sc.sculpt_ellipsoid((p_top[0], p_top[1] + 0.5, 0.9), (0.48, 0.48, 0.58), gold, part_id=21)


# ==============================================================================
# 15. FLASK_VOLATILE_ACID (Slot 14 | carry)
# ==============================================================================
def _build_flask_volatile_acid(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    glass = m["glass_ice"]
    acid = m["toxic_lime"]
    lcore = m["lime_core"]
    brass = m["brass"]
    cork = m["oak_wood"]
    skull = m["skull_cream"]
    fcore = m["flame_core"]
    forange = m["flame_orange"]

    # Blown glass round alchemist's grenade flask brimming with neon-lime acid
    sc.add_potion_vessel(
        base_pos=(0.0, 2.0, 0.0),
        height=17.8, body_rx=7.5, neck_rx=2.45, liquid_fill=0.74,
        mat_glass=glass, mat_liquid=acid, mat_cork=cork, mat_rim=brass,
        part_base=1, shape="round",
    )

    # Glowing neon-lime bubbling acid meniscus & rising volatile bubbles!
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (6.45, 1.35, 5.95), lcore, part_id=7, relief=RELIEF_GEL_CAUSTIC)
    for bx, by, bz, br in (
        (-3.6, 7.6, 5.5, 1.15), (3.4, 9.2, 5.2, 0.95), (-1.4, 11.4, 5.2, 0.85),
        (2.0, 6.4, 5.8, 0.90), (-3.2, 8.8, -5.2, 1.05), (3.2, 7.8, -5.0, 0.95),
    ):
        sc.sculpt_ellipsoid((bx, by, bz), (br, br, br), lcore, part_id=8)

    # Riveted brass hazard cage straps wrapping equator & meridians
    sc.add_ring_torus((0.0, 8.2, 0.0), 7.65, 0.68, brass, part_id=10, rot_mat=_rx(90.0), n_seg=24, n_sides=8)
    for ang in (0.0, 90.0):
        sc.add_ring_torus(
            (0.0, 8.6, 0.0), 7.55, 0.56, brass, part_id=11,
            rot_mat=_ry(ang), arc_rad=math.pi * 1.18, start_rad=-math.pi * 0.59, n_seg=18, n_sides=6,
        )
    # Brass rivets around equatorial hazard band
    for ri in range(8):
        a = ri * (math.tau / 8.0) + 0.39
        sc.sculpt_ellipsoid((math.cos(a) * 8.05, 8.2, math.sin(a) * 8.05), (0.55, 0.55, 0.55), brass, part_id=12)

    # Sculpted miniature bone skull warning tag strapped onto front belly!
    sc.sculpt_ellipsoid((0.0, 8.6, 7.6), (2.25, 2.15, 1.15), skull, part_id=14)
    sc.add_beveled_box((0.0, 6.7, 7.55), (2.2, 1.25, 1.2), 0.25, skull, part_id=14)
    for sx in (-0.85, 0.85):
        sc.sculpt_ellipsoid((sx, 8.6, 8.55), (0.52, 0.58, 0.38), cork, part_id=15)

    # Braided sputtering fuse wick curving out of cork stopper + orange ignition spark!
    sc.add_spline_tube(
        [(0.0, 19.6, 0.0), (1.8, 22.0, 0.4), (5.2, 22.4, 0.6), (7.6, 20.6, 0.5)],
        [0.62, 0.56, 0.52, 0.44], None,
        mat_id=cork, part_id=17, relief=RELIEF_BARK, n_rings=10, n_sides=8,
    )
    # Blazing sputtering spark burst at fuse tip!
    sp = (7.8, 20.5, 0.5)
    sc.sculpt_ellipsoid(sp, (1.65, 1.65, 1.65), fcore, part_id=18)
    for dx, dy, dz in ((1.0, 0.7, 0.2), (-0.4, 1.0, 0.3), (0.9, -0.7, -0.2), (0.2, 0.4, 0.9)):
        sc.add_crystal_prism(sp, (dx, dy, dz), 2.55, 0.68, forange, part_id=19, n_sides=4, tip_frac=0.72)


# ==============================================================================
# 16. LAUNCHER_HELLFIRE_ALEMBIC (Slot 15 | heavy)
# ==============================================================================
def _build_launcher_hellfire_alembic(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    bronze = m["bronze"]
    gold = m["gold"]
    obs = m["obsidian"]
    cop = m["copper"]
    wood = m["mahogany"]
    glass = m["glass_ice"]
    forange = m["flame_orange"]
    fcore = m["flame_core"]

    # Heavy sculpted octagonal-fluted obsidian & bronze alchemical mortar barrel along X
    sc.add_lofted_shell(
        [(-10.2, 9.2, 0.0), (-2.0, 9.2, 0.0), (6.8, 9.2, 0.0)],
        lambda vt, th: (
            (3.7 + 0.65 * math.sin(vt * math.pi)) * (1.0 + 0.06 * math.cos(th * 8.0)),
            (3.6 + 0.65 * math.sin(vt * math.pi)) * (1.0 + 0.06 * math.cos(th * 8.0)),
        ),
        obs, part_id=1, relief=RELIEF_VORONOI_BASALT, n_rings=12, n_sides=16,
        axis_mode="frenet",
    )

    # 3 Heavy riveted bronze carriage reinforcement bands around the barrel
    for bi, bx in enumerate((-8.0, -2.0, 4.2)):
        sc.add_ring_torus((bx, 9.2, 0.0), 4.25, 0.88, bronze, part_id=2 + bi, rot_mat=_ry(90.0), n_seg=20, n_sides=8)
        for ri in range(6):
            a = ri * (math.tau / 6.0)
            sc.sculpt_ellipsoid((bx, 9.2 + math.cos(a) * 4.75, math.sin(a) * 4.75), (0.55, 0.55, 0.55), gold, part_id=5)

    # Rear mahogany handle stock, underside carriage grip rail & brass pressure wheel
    sc.add_spline_tube(
        [(-9.4, 9.0, 0.0), (-12.4, 6.4, 0.0), (-13.6, 3.6, 0.0)],
        [2.05, 1.85, 2.25], [2.0, 1.75, 1.95],
        mat_id=wood, part_id=6, relief=RELIEF_WOOD_PLANKS, n_rings=10, n_sides=10,
    )
    sc.add_beveled_box((-3.0, 4.8, 0.0), (11.5, 2.2, 4.4), 0.55, bronze, part_id=7, relief=RELIEF_FLUTED_ARMOR)
    sc.add_toothed_gear_ring((-10.8, 10.6, 0.0), 1.4, 2.2, 0.65, 8, 4, gold, part_id=8, rot_mat=_ry(90.0))

    # ROARING SCULPTED BRASS DRAGON-HEAD MUZZLE at the front (+X)!
    # Upper roaring dragon snout & brow ridge
    sc.add_lofted_shell(
        [(6.2, 10.8, 0.0), (10.2, 12.2, 0.0), (13.6, 12.8, 0.0)],
        lambda vt, th: (
            (3.6 - 1.4 * vt) * (1.0 + 0.14 * math.cos(th * 4.0)),
            (2.8 - 1.1 * vt) * (0.45 if math.sin(th) < 0 else 1.05),
        ),
        bronze, part_id=10, relief=RELIEF_SCALES, n_rings=10, n_sides=14,
        axis_mode="frenet",
    )
    # Lower hinged roaring dragon jaw
    sc.add_lofted_shell(
        [(6.2, 7.6, 0.0), (9.8, 6.2, 0.0), (13.2, 5.4, 0.0)],
        lambda vt, th: (3.2 - 1.3 * vt, 2.1 - 0.85 * vt),
        gold, part_id=11, relief=RELIEF_SCALES, n_rings=8, n_sides=12,
        axis_mode="frenet",
    )
    # Blazing hellfire magma maw glowing deep inside the open dragon jaws!
    sc.sculpt_ellipsoid((9.2, 9.2, 0.0), (3.4, 2.55, 2.65), fcore, part_id=12)
    sc.add_crystal_prism((11.2, 9.2, 0.0), (1.0, 0.05, 0.0), 3.2, 1.55, forange, part_id=13, n_sides=6, tip_frac=0.72)

    # Fierce swept golden dragon horns, glaring ember eyes & metallic fangs!
    for sz in (-1.0, 1.0):
        sc.add_spline_tube(
            [(7.8, 12.6, sz * 2.4), (5.2, 15.8, sz * 3.6), (2.2, 17.6, sz * 4.2)],
            [1.15, 0.78, 0.25], None, mat_id=gold, part_id=14, n_rings=9, n_sides=8,
        )
        sc.sculpt_ellipsoid((9.2, 12.0, sz * 2.55), (1.05, 0.82, 0.68), fcore, part_id=15)
        # Sharp upper & lower dragon muzzle fangs
        sc.add_crystal_prism((12.4, 11.4, sz * 1.45), (0.15, -1.0, 0.0), 2.1, 0.55, gold, part_id=16, n_sides=4)
        sc.add_crystal_prism((11.8, 6.8, sz * 1.35), (0.15, 1.0, 0.0), 1.75, 0.48, gold, part_id=16, n_sides=4)

    # Top Pressurized Magma Alembic Retort Tank strapped atop the mortar!
    # Lower 65% brimming with glowing exposed molten magma, upper 38% clear glass dome above meniscus!
    ax, ay = -2.8, 17.2
    sc.add_lofted_shell(
        [(ax, ay - 3.9, 0.0), (ax, ay - 1.4, 0.0), (ax, ay + 1.0, 0.0)],
        lambda vt, th: (
            4.55 * math.sin((0.18 + 0.55 * vt) * math.pi),
            4.35 * math.sin((0.18 + 0.55 * vt) * math.pi),
        ),
        forange, part_id=18, relief=RELIEF_GEL_CAUSTIC, n_rings=10, n_sides=18,
    )
    # Blazing HDR molten magma meniscus & rising volcanic bubbles on the retort belly!
    sc.sculpt_ellipsoid((ax, ay + 0.8, 0.0), (4.25, 1.05, 4.05), fcore, part_id=19)
    for bx, by, bz in ((-1.6, -1.0, 3.8), (1.4, -0.4, 3.8), (-1.4, -0.8, -3.8), (1.4, -0.4, -3.8)):
        sc.sculpt_ellipsoid((ax + bx, ay + by, bz), (0.95, 0.95, 0.85), fcore, part_id=19)
    # Blown glass upper shoulder dome above the blazing magma meniscus
    sc.add_lofted_shell(
        [(ax, ay + 0.9, 0.0), (ax, ay + 2.8, 0.0), (ax, ay + 4.3, 0.0)],
        lambda vt, th: (
            4.25 * math.cos(vt * math.pi * 0.42),
            4.05 * math.cos(vt * math.pi * 0.42),
        ),
        glass, part_id=20, relief=RELIEF_NONE, n_rings=8, n_sides=16,
    )
    # Brass retort collar, pressure dome cap & tank cradle straps
    sc.add_ring_torus((ax, ay + 0.6, 0.0), 4.65, 0.58, bronze, part_id=21, rot_mat=_rx(90.0), n_seg=20, n_sides=8)
    sc.sculpt_capsule((ax, ay + 3.8, 0.0), (ax, ay + 5.6, 0.0), 1.65, 2.05, gold, part_id=22, flat_caps=True)

    # Coiled copper pressure tubing feeding molten magma from retort into the dragon chamber!
    sc.add_spline_tube(
        [
            (ax + 1.8, ay + 4.4, 0.0),
            (2.2, 22.0, 1.8),
            (4.8, 19.2, 3.2),
            (3.2, 14.8, 3.8),
            (5.6, 11.8, 2.8),
        ],
        [0.78, 0.72, 0.72, 0.72, 0.78], None,
        mat_id=cop, part_id=24, relief=RELIEF_CHITIN, n_rings=16, n_sides=8,
    )


# ==============================================================================
# 17. SCYTHE_CRYPT_WARDEN (Slot 16 | tool)
# ==============================================================================
def _build_scythe_crypt_warden(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    bone = m["ivory_bone"]
    skull = m["skull_cream"]
    steel = m["dark_steel"]
    teal = m["soul_teal"]
    core = m["cyan_core"]

    # Gnarled spine-curved snath shaft gripped cleanly at (0, 6.0, 0)
    snath_pts = [
        (-0.8, 1.6, 0.0),
        (0.0, 6.0, 0.0),
        (1.4, 14.5, 0.3),
        (-0.6, 23.8, 0.0),
        (-2.4, 32.6, 0.0),
    ]
    sc.add_spline_tube(
        snath_pts,
        [0.95, 1.32, 1.25, 1.35, 1.52], None,
        mat_id=bone, part_id=1, relief=RELIEF_BONE_VEIN, n_rings=20, n_sides=12,
    )
    # Wrought-iron grip bands & butt-spike
    _add_wrapped_grip(sc, 3.6, 8.8, 1.42, steel, bone, steel, part_base=2, n_wraps=3)
    sc.add_crystal_prism((-0.8, 1.8, 0.0), (-0.15, -1.0, 0.0), 1.8, 0.85, steel, part_id=6, n_sides=4)

    # Vertebral iron bindings up the bone snath
    for vy, vx in ((14.5, 1.4), (22.0, -0.2), (28.0, -1.6)):
        sc.add_ring_torus((vx, vy, 0.1), 1.52, 0.42, steel, part_id=7, rot_mat=_rx(90.0), n_seg=14, n_sides=6)

    # Horned miniature crypt-warden skull collar mounted at the blade neck!
    sx, sy = -2.2, 31.8
    sc.sculpt_ellipsoid((sx, sy + 0.6, 0.2), (2.85, 2.95, 2.75), skull, part_id=8, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((sx, sy - 1.8, 0.5), (2.6, 1.9, 2.4), 0.35, skull, part_id=8)
    # Glowing cyan_core hollow skull eye sockets (front & back)
    for sz in (-1.0, 1.0):
        for ex in (-1.05, 1.05):
            sc.sculpt_ellipsoid((sx + ex, sy + 0.6, sz * 2.65), (0.82, 0.68, 0.52), core, part_id=9)
    # Swept wrought-iron ram horns curving back from skull temples
    for sz in (-1.0, 1.0):
        sc.add_spline_tube(
            [(sx - 1.2, sy + 1.8, sz * 1.4), (sx - 4.6, sy + 4.0, sz * 2.2), (sx - 6.0, sy + 1.6, sz * 1.6)],
            [0.92, 0.64, 0.25], None, mat_id=steel, part_id=10, n_rings=9, n_sides=8,
        )

    # Bold sweeping crescent dark-steel war-scythe blade with blazing soul_teal / cyan_core reaping edge!
    blade_spine = [
        (-4.8, 33.0, 0.0),
        (0.8, 36.2, 0.0),
        (7.0, 36.4, 0.0),
        (12.2, 32.2, 0.0),
        (14.4, 25.4, 0.0),
        (12.4, 20.0, 0.0),
    ]

    def _inward_crypt(t: float, tang: np.ndarray) -> np.ndarray:
        # Blade sweeps clockwise in XY; inner reaping edge points roughly toward (3.0, 24.0, 0)
        up_perp = np.cross(tang, np.array([0.0, 0.0, 1.0], dtype=np.float32))
        if float(up_perp[1]) > 0.3 and t < 0.5:
            up_perp = -up_perp
        return up_perp

    _add_curved_scythe_blade(
        sc, blade_spine,
        width_fn=lambda t: 6.6 * (math.sin(min(1.0, t * 1.06) * math.pi) ** 0.54 + 0.16 * (1.0 - t)),
        thick_fn=lambda t: 1.55 * (1.0 - 0.58 * t),
        mat_spine=steel, mat_body=teal, mat_edge=core,
        part_base=14, inward_dir_fn=_inward_crypt, relief_body=RELIEF_FLUTED_ARMOR, n_samples=18,
    )
    # Gothic dorsal spine barbs along the upper scythe arch
    for bx, by, dx, dy in ((1.8, 36.3, -0.2, 1.0), (6.8, 36.3, 0.25, 1.0), (11.6, 32.6, 0.75, 0.65)):
        sc.add_crystal_prism((bx, by, 0.0), (dx, dy, 0.0), 2.35, 0.72, steel, part_id=18, n_sides=4, tip_frac=0.72)


# ==============================================================================
# 18. SCYTHE_SAMHAIN_HARVESTER (Slot 17 | tool)
# ==============================================================================
def _build_scythe_samhain_harvester(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    wood = m["oak_wood"]
    leaf = m["forest_leaf"]
    steel = m["dark_steel"]
    pump = m["flame_orange"]
    fcore = m["flame_core"]
    leath = m["leather_dark"]

    # Twisted gnarly deadwood-vine shaft gripped at (0, 6.0, 0)
    shaft_pts = [
        (0.4, 1.5, 0.0),
        (0.0, 6.0, 0.0),
        (-1.2, 14.2, 0.3),
        (1.0, 22.8, -0.3),
        (-1.8, 30.8, 0.0),
    ]
    sc.add_spline_tube(
        shaft_pts,
        [1.05, 1.38, 1.32, 1.40, 1.62], None,
        mat_id=wood, part_id=1, relief=RELIEF_BARK,
        n_rings=20, n_sides=12, ridge_amp=0.14, ridge_freq=4, twist=3.8,
    )
    _add_wrapped_grip(sc, 3.8, 8.8, 1.48, leath, wood, steel, part_base=2, n_wraps=3)

    # Creeping twisted green pumpkin vine spiraling up the deadwood shaft
    P_s, _, N_s, B_s, _ = eval_catmull_rom(shaft_pts, 20)
    vine_pts = []
    for i in range(4, 19):
        t = (i - 4) / 14.0
        a = t * math.tau * 2.2
        p_v = P_s[i] + (math.cos(a) * N_s[i] + math.sin(a) * B_s[i]) * 1.68
        vine_pts.append((float(p_v[0]), float(p_v[1]), float(p_v[2])))
    sc.add_spline_tube(vine_pts, 0.45, 0.42, mat_id=leaf, part_id=6, relief=RELIEF_BARK, n_rings=16, n_sides=6)

    # Sculpted grinning Samhain Jack-o'-Lantern pumpkin-skull head at the blade socket!
    px, py = -2.2, 30.6
    sc.add_lofted_shell(
        [(px, py - 3.5, 0.0), (px, py, 0.0), (px, py + 3.5, 0.0)],
        lambda vt, th: (
            (4.35 * math.sin(max(0.06, min(0.94, vt)) * math.pi)) * (1.0 + 0.14 * abs(math.cos(th * 4.0))),
            (4.10 * math.sin(max(0.06, min(0.94, vt)) * math.pi)) * (1.0 + 0.14 * abs(math.cos(th * 4.0))),
        ),
        pump, part_id=8, relief=RELIEF_BARK, n_rings=12, n_sides=20,
    )
    # Curled gnarly pumpkin stalk stem on top
    sc.add_spline_tube(
        [(px, py + 3.2, 0.0), (px - 1.2, py + 5.6, 0.3), (px - 3.2, py + 6.2, -0.2)],
        [1.05, 0.72, 0.34], None, mat_id=leaf, part_id=9, relief=RELIEF_BARK, n_rings=8, n_sides=8,
    )
    # Bold carved blazing flame_core evil eyes & jagged grinning jack-o'-lantern mouth!
    for sz in (-1.0, 1.0):
        for ex in (-1.55, 1.55):
            sc.add_crystal_prism(
                (px + ex, py + 0.65, sz * 3.55), (0.0, 0.2, sz),
                1.25, 1.05, fcore, part_id=10, n_sides=3, tip_frac=0.65,
            )
        # Jagged glowing jack-o'-lantern grin teeth
        for mx, my in ((-1.6, -1.2), (-0.55, -1.55), (0.55, -1.55), (1.6, -1.2)):
            sc.sculpt_ellipsoid((px + mx, py + my, sz * 3.85), (0.75, 0.62, 0.52), fcore, part_id=10)

    # Massive hooked harvest-moon dark-steel blade rimmed with glowing ember fire!
    blade_pts = [
        (-4.5, 32.0, 0.0),
        (1.2, 36.2, 0.0),
        (8.0, 36.6, 0.0),
        (13.2, 31.8, 0.0),
        (14.6, 24.0, 0.0),
        (11.4, 18.2, 0.0),
    ]

    def _inward_samhain(t: float, tang: np.ndarray) -> np.ndarray:
        v = np.cross(tang, np.array([0.0, 0.0, 1.0], dtype=np.float32))
        if float(v[1]) > 0.3 and t < 0.5:
            v = -v
        return v

    _add_curved_scythe_blade(
        sc, blade_pts,
        width_fn=lambda t: 7.0 * (math.sin(min(1.0, t * 1.05) * math.pi) ** 0.52 + 0.18 * (1.0 - t)),
        thick_fn=lambda t: 1.62 * (1.0 - 0.58 * t),
        mat_spine=steel, mat_body=steel, mat_edge=fcore,
        part_base=14, inward_dir_fn=_inward_samhain, relief_body=RELIEF_VORONOI_BASALT, n_samples=18,
    )
    # Flickering carved ember fire tongues licking along the harvest-moon curve
    for fx, fy, dx, dy in ((4.2, 36.6, -0.35, 1.0), (10.0, 34.8, 0.45, 0.9), (14.2, 28.0, 0.95, 0.25)):
        sc.add_crystal_prism((fx, fy, 0.0), (dx, dy, 0.0), 2.55, 0.78, pump, part_id=18, n_sides=4, tip_frac=0.72)


# ==============================================================================
# 19. ORB_CHRONO_PENDULUM (Slot 18 | carry)
# ==============================================================================
def _build_orb_chrono_pendulum(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    brass = m["brass"]
    gold = m["gold"]
    navy = m["chrono_navy"]
    teal = m["chrono_teal"]
    core = m["cyan_core"]

    cy = 14.5
    # Top golden astrolabe suspension bail ring & finial
    sc.add_ring_torus((0.0, 23.0, 0.0), 1.45, 0.48, gold, part_id=1, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 21.8, 0.0), (1.25, 0.85, 1.25), brass, part_id=2)

    # 3 Orthogonal interlocking toothed brass & gold gimbal rings!
    # Ring 1: Outer upright toothed brass gear ring
    sc.add_toothed_gear_ring(
        (0.0, cy, 0.0), r_inner=7.2, r_outer=8.4, thickness=0.95,
        n_teeth=16, n_spokes=0, mat_id=brass, part_id=4,
        rot_mat=_ry(14.0) @ _rx(8.0),
    )
    # Ring 2: Tilted golden celestial meridian ring with cardinal astrolabe studs
    R_mid = _rx(58.0) @ _ry(36.0)
    sc.add_ring_torus((0.0, cy, 0.0), 6.7, 0.78, gold, part_id=5, rot_mat=R_mid, relief=RELIEF_FLUTED_ARMOR, n_seg=26, n_sides=8)
    for k in range(4):
        a = k * (math.pi * 0.5)
        p = np.array([0.0, cy, 0.0], dtype=np.float32) + R_mid @ np.array([math.cos(a) * 6.7, math.sin(a) * 6.7, 0.0], dtype=np.float32)
        sc.sculpt_ellipsoid((float(p[0]), float(p[1]), float(p[2])), (1.05, 1.05, 1.05), navy, part_id=6)

    # Ring 3: Counter-tilted inner toothed chronometer gimbal
    sc.add_toothed_gear_ring(
        (0.0, cy, 0.0), r_inner=4.9, r_outer=5.7, thickness=0.72,
        n_teeth=12, n_spokes=0, mat_id=gold, part_id=7,
        rot_mat=_rx(-54.0) @ _ry(-38.0),
    )

    # Levitating glowing chrono_teal + blazing cyan_core hourglass orb core!
    # Hourglass crystal core stands proud through an equatorial chrono_teal temporal sphere ring!
    sc.sculpt_ellipsoid((0.0, cy, 0.0), (2.75, 1.85, 2.75), teal, part_id=10, relief=RELIEF_GEL_CAUSTIC)
    # Twin faceted blazing cyan_core hourglass sand chambers bulging visibly at top & bottom!
    sc.add_crystal_prism((0.0, cy + 3.4, 0.0), (0.0, -1.0, 0.0), 3.6, 2.55, core, part_id=11, n_sides=6, tip_frac=0.72)
    sc.add_crystal_prism((0.0, cy - 3.4, 0.0), (0.0, 1.0, 0.0), 3.6, 2.55, core, part_id=11, n_sides=6, tip_frac=0.72)
    sc.sculpt_ellipsoid((0.0, cy, 0.0), (1.35, 1.35, 3.05), core, part_id=11)
    # Mini golden hourglass end-cap rings & 3 vertical hourglass brass struts
    for sy in (-3.45, 3.45):
        sc.add_ring_torus((0.0, cy + sy, 0.0), 2.65, 0.46, gold, part_id=12, rot_mat=_rx(90.0), n_seg=18, n_sides=6)
    for k in range(3):
        a = k * (math.tau / 3.0) + 0.5
        sc.sculpt_capsule((math.cos(a) * 2.75, cy - 3.4, math.sin(a) * 2.75), (math.cos(a) * 2.75, cy + 3.4, math.sin(a) * 2.75), 0.34, 0.34, gold, part_id=13)

    # Weighted brass pendulum bob hanging gracefully underneath!
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 6.8, 0.0), 0.45, 0.55, gold, part_id=15)
    sc.add_lofted_shell(
        [(0.0, 1.6, 0.0), (0.0, 3.6, 0.0), (0.0, 5.4, 0.0)],
        lambda vt, th: (
            (2.25 * math.sin(max(0.08, vt) * math.pi * 0.88)),
            (2.25 * math.sin(max(0.08, vt) * math.pi * 0.88)),
        ),
        brass, part_id=16, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=14,
    )
    sc.add_faceted_gem((0.0, 3.7, 2.15), (1.05, 1.25, 0.82), core, part_id=17, n_sides=6)
    sc.add_faceted_gem((0.0, 3.7, -2.15), (1.05, 1.25, 0.82), core, part_id=17, n_sides=6)


# ==============================================================================
# 20. SCEPTER_OMEGA_SINGULARITY (Slot 19 | raised)
# ==============================================================================
def _build_scepter_omega_singularity(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    obs = m["obsidian"]
    gold = m["gold"]
    vio = m["aether_violet"]
    mag = m["magenta_core"]
    cyan = m["cyan_core"]

    # Dark-matter obsidian core spire gripped at (0, 6.0, 0)
    sc.add_spline_tube(
        [(0.0, 1.6, 0.0), (0.0, 12.0, 0.0), (0.0, 22.8, 0.0)],
        [0.85, 1.18, 1.38], None,
        mat_id=obs, part_id=1, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=12,
    )
    _add_wrapped_grip(sc, 3.8, 8.8, 1.35, vio, gold, gold, part_base=2, mat_gem=cyan, n_wraps=3)

    # Twin-helix caduceus gold & violet ribbons winding up the spire
    for hi, (phase, h_mat) in enumerate(((0.0, gold), (math.pi, vio))):
        pts = []
        for i in range(16):
            t = i / 15.0
            a = phase + t * math.tau * 2.0
            r = 1.65 + 0.55 * (t ** 1.4)
            pts.append((math.cos(a) * r, 10.2 + t * 12.6, math.sin(a) * r))
        sc.add_spline_tube(pts, [0.48, 0.58, 0.45], None, mat_id=h_mat, part_id=6 + hi, n_rings=16, n_sides=8)

    # Flaring Omega (Ω) gravitational gold cradle arcs flanking the singularity!
    cy = 29.8
    sc.add_ring_torus((0.0, 22.8, 0.0), 2.4, 0.65, gold, part_id=9, rot_mat=_rx(90.0), n_seg=18, n_sides=8)
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                (side * 1.4, 22.8, 0.0),
                (side * 6.8, 24.4, 0.0),
                (side * 8.4, 29.8, 0.0),
                (side * 5.8, 35.0, 0.0),
                (side * 2.8, 36.6, 0.0),
            ],
            [1.15, 1.05, 0.92, 0.72, 0.34], None,
            mat_id=gold, part_id=10 + (0 if side < 0 else 1), relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8,
        )

    # Deep abyssal black-hole singularity sphere (obsidian) + photon ring halo
    sc.sculpt_ellipsoid((0.0, cy, 0.0), (3.55, 3.55, 3.55), obs, part_id=14)
    sc.add_ring_torus((0.0, cy, 0.0), 3.95, 0.42, cyan, part_id=15, n_seg=24, n_sides=6)

    # Dramatic tilted blazing accretion disc (magenta_core inner + cyan_core outer)!
    R_disc = _rz(-22.0) @ _rx(70.0)
    sc.add_ring_torus((0.0, cy, 0.0), 6.2, 0.85, mag, part_id=18, rot_mat=R_disc, n_seg=28, n_sides=8)
    sc.add_ring_torus((0.0, cy, 0.0), 8.2, 0.48, cyan, part_id=19, rot_mat=R_disc, n_seg=30, n_sides=6)

    # Polar relativistic energy jet spire above the singularity
    sc.add_crystal_prism((0.0, cy + 3.8, 0.0), (0.0, 1.0, 0.0), 3.8, 0.95, cyan, part_id=20, n_sides=6, tip_frac=0.75)


# ==============================================================================
# 21. SCEPTER_NIHILUS_APOCALYPSE (Slot 68 | raised)
# ==============================================================================
def _build_scepter_nihilus_apocalypse(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    skull = m["skull_cream"]
    gold = m["gold"]
    obs = m["obsidian"]
    vel = m["royal_velvet"]
    ccore = m["crimson_core"]
    vcore = m["void_core"]

    # Gothic cathedral bone-and-gold spire shaft gripped at (0, 6.0, 0)
    sc.add_spline_tube(
        [(0.0, 1.6, 0.0), (0.0, 12.5, 0.0), (0.0, 23.8, 0.0)],
        [0.95, 1.32, 1.55], None,
        mat_id=skull, part_id=1, relief=RELIEF_BONE_VEIN,
        n_rings=18, n_sides=12, ridge_amp=0.14, ridge_freq=6,
    )
    _add_wrapped_grip(sc, 3.8, 8.8, 1.42, vel, gold, gold, part_base=2, mat_gem=ccore, n_wraps=3)

    # Gothic cathedral buttress collars along upper spire
    for gy, gr in ((13.5, 2.0), (19.2, 2.2), (23.4, 2.75)):
        sc.add_ring_torus((0.0, gy, 0.0), gr, 0.56, gold, part_id=6, rot_mat=_rx(90.0), n_seg=18, n_sides=8)
        for sx in (-1.0, 1.0):
            sc.add_crystal_prism((sx * gr, gy, 0.0), (sx * 0.4, 1.0, 0.0), 2.4, 0.55, obs, part_id=7, n_sides=4)

    # Flanking sculpted obsidian-and-gold seraphim-bat wings (compact scepter scale=0.33)!
    for side, pbase in ((-1.0, 10), (1.0, 16)):
        sc.add_demon_bat_wing(
            root=(side * 1.8, 24.4, -0.6),
            elbow=(side * 4.8, 27.2, -0.8),
            wrist=(side * 6.8, 30.2, -0.4),
            side=side,
            mat_bone=gold, mat_membrane=obs, mat_claw=ccore,
            part_base=pbase, spread=0.92, flap_z=0.0, scale=0.30,
        )

    # Hooded golden-filigree reaper skull mounted at the cathedral crown (0, 27.0, 0.5)!
    sy = 26.8
    sc.sculpt_ellipsoid((0.0, sy + 0.5, 0.6), (2.55, 2.75, 2.55), skull, part_id=22, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, sy - 1.7, 0.9), (2.4, 1.75, 2.2), 0.35, skull, part_id=22)
    # Twin glowing crimson_core reaper eye slits inside skull
    for ex in (-0.95, 0.95):
        sc.sculpt_ellipsoid((ex, sy + 0.5, 2.85), (0.68, 0.52, 0.42), ccore, part_id=23)

    # Gothic cathedral pointed gold-and-obsidian hooded halo arch rising to y=37.4!
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [
                (side * 2.6, 24.0, 0.0),
                (side * 4.6, 28.4, 0.2),
                (side * 3.8, 33.4, 0.2),
                (0.0, 37.3, 0.2),
            ],
            [0.95, 0.88, 0.78, 0.52], None,
            mat_id=gold, part_id=24, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8,
        )
        # Obsidian hooded cowl framing behind the golden arch
        sc.add_spline_tube(
            [
                (side * 3.4, 24.2, -0.6),
                (side * 5.2, 28.6, -0.6),
                (side * 4.2, 33.6, -0.5),
                (0.0, 37.0, -0.5),
            ],
            [0.85, 0.95, 0.75, 0.45], None,
            mat_id=obs, part_id=25, n_rings=10, n_sides=8,
        )

    # Blazing crimson_core + void_core apocalypse singularity eye floating in the cathedral arch!
    ey = 32.4
    sc.add_ring_torus((0.0, ey, 0.5), 2.55, 0.52, vcore, part_id=28, n_seg=22, n_sides=8)
    sc.add_faceted_gem((0.0, ey, 0.6), (1.75, 2.35, 1.35), ccore, part_id=29, n_sides=6)
    # Abyssal vertical pupil slit across the singularity eye
    sc.sculpt_capsule((0.0, ey - 1.3, 1.75), (0.0, ey + 1.3, 1.75), 0.38, 0.38, obs, part_id=30)


# ==============================================================================
# 22. WEAPON_RAINBOW_LOLLIPOP (Slot 70 | tool)
# ==============================================================================
def _build_weapon_rainbow_lollipop(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    r = m["lollipop_red"]
    o = m["lollipop_orange"]
    y = m["lollipop_yellow"]
    g = m["lollipop_green"]
    b = m["lollipop_sky"]
    p = m["void_purple"]
    stick = m["lollipop_stick_white"]
    pink = m["snack_pink"]

    # Crisp sturdy white candy stick gripped cleanly at (0, 6.0, 0)
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 18.5, 0.0), 1.25, 1.25, stick, part_id=1)

    # Cute sculpted pink-red tied ribbon bow at the candy neck (y=16.5)!
    _add_ribbon_bow(sc, (0.0, 16.5, 0.4), scale=1.08, mat_ribbon=pink, mat_knot=r, part_base=4, double_loop=False)

    # Glossy 6-color Archimedean spiral Rainbow Candy Lollipop disc!
    sc.add_rainbow_swirl_disc(
        center=(0.0, 26.5, 0.0),
        radius=9.8,
        thickness=3.6,
        mats_rainbow=[r, o, y, g, b, p],
        part_id=10,
        turns=1.65,
    )


# ==============================================================================
# 23. WEAPON_RAINBOW_LOLLIPOP_SPECIAL (Slot 71 | tool | icon_file=None)
# ==============================================================================
def _build_weapon_rainbow_lollipop_special(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    r = m["lollipop_red"]
    o = m["lollipop_orange"]
    y = m["lollipop_yellow"]
    g = m["lollipop_green"]
    b = m["lollipop_sky"]
    p = m["void_purple"]
    stick = m["lollipop_stick_white"]
    pink = m["snack_pink"]
    gold = m["gold"]
    gcore = m["gold_core"]

    # Sturdy white candy stick gripped cleanly at (0, 6.0, 0) with festive gold base cuff
    sc.sculpt_capsule((0.0, 1.4, 0.0), (0.0, 16.5, 0.0), 1.52, 1.52, stick, part_id=1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 1.65, 0.48, gold, part_id=2, rot_mat=_rx(90.0), n_seg=16, n_sides=6)

    # Deluxe double-looped ribbon bow with fluttering tails at neck (y=12.6)!
    _add_ribbon_bow(sc, (0.0, 12.6, 0.5), scale=1.24, mat_ribbon=pink, mat_knot=r, part_base=4, double_loop=True)
    # Sparkling golden candy gem at bow center knot
    sc.add_faceted_gem((0.0, 12.6, 2.2), (1.05, 1.05, 0.85), gcore, part_id=9, n_sides=6)

    # Oversized chunky 6-color Archimedean spiral deluxe candy wheel!
    cy = 25.0
    sc.add_rainbow_swirl_disc(
        center=(0.0, cy, 0.0),
        radius=12.8,
        thickness=4.4,
        mats_rainbow=[r, o, y, g, b, p],
        part_id=10,
        turns=1.85,
    )

    # Sparkling gold_core star-glint candy rim charms (skip straight-up 90deg to preserve top margin!)
    for deg in (0.0, 35.0, 145.0, 180.0, 215.0, 325.0):
        rad = math.radians(deg)
        sx = math.cos(rad) * 12.85
        sy = cy + math.sin(rad) * 12.85
        sc.add_faceted_gem((sx, sy, 0.2), (1.05, 1.05, 1.05), gcore, part_id=14, n_sides=6)


# ==============================================================================
# MODULE EXPORT: ALL 23 EXTENDED WEAPON SPECS (Slots 0..19, 68, 70, 71)
# ==============================================================================
def get_specs() -> list[dict[str, Any]]:
    return [
        # 1. Zenith Aetherfall Greatsword (Slot 0)
        {
            "item_id": "sword_zenith_aetherfall",
            "icon_file": "sword_zenith_aetherfall.png",
            "atlas": "ext",
            "slot": 0,
            "style": "tool",
            "build_fn": _build_sword_zenith_aetherfall,
            "mats": {
                1: "aether_cyan",
                2: "gold",
                3: "obsidian",
                4: "aether_violet",
                5: "cyan_core",
                6: "magenta_core",
            },
            "emissive": {
                5: ((205, 252, 255), (65, 205, 248)),
                6: ((255, 204, 248), (226, 68, 206)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((5, 1), rgb=(255, 255, 255), emit=True, cross=True, max_glints=2),
        },
        # 2. Sakura Wind Greatbow (Slot 1)
        {
            "item_id": "bow_sakura_wind",
            "icon_file": "bow_sakura_wind.png",
            "atlas": "ext",
            "slot": 1,
            "style": "raised",
            "build_fn": _build_bow_sakura_wind,
            "mats": {
                1: "mahogany",
                2: "sakura_pink",
                3: "jade",
                4: "gold",
                5: "cyan_core",
                6: "gold_core",
            },
            "emissive": {
                5: ((255, 224, 244), (168, 232, 255)),
                6: ((255, 248, 195), (248, 186, 48)),
            },
            "spec_mats": {4},
            "icon_tilt_deg": -38.0,
            "post_icon_fn": _make_glint_post_fn((5, 2), rgb=(255, 242, 252), emit=True, cross=True, max_glints=1),
        },
        # 3. Clockwork Repeating Arbalest (Slot 2)
        {
            "item_id": "crossbow_clockwork",
            "icon_file": "crossbow_clockwork.png",
            "atlas": "ext",
            "slot": 2,
            "style": "tool",
            "build_fn": _build_crossbow_clockwork,
            "mats": {
                1: "mahogany",
                2: "dark_steel",
                3: "brass",
                4: "gold",
                5: "cyan_core",
            },
            "emissive": {
                5: ((205, 252, 255), (65, 205, 248)),
            },
            "spec_mats": {2, 3, 4},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((5, 4), rgb=(255, 255, 255), emit=True, cross=False, max_glints=2),
        },
        # 4. Supernova Rail-Cannon (Slot 3)
        {
            "item_id": "gun_supernova",
            "icon_file": "gun_supernova.png",
            "atlas": "ext",
            "slot": 3,
            "style": "tool",
            "build_fn": _build_gun_supernova,
            "mats": {
                1: "dark_steel",
                2: "aether_violet",
                3: "brass",
                4: "gold",
                5: "cyan_core",
                6: "magenta_core",
            },
            "emissive": {
                5: ((205, 252, 255), (65, 205, 248)),
                6: ((255, 204, 248), (225, 68, 205)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": -40.0,
            "held_rot": _rz(-40.0),
            "post_icon_fn": _make_glint_post_fn((5, 6), rgb=(255, 255, 255), emit=True, cross=True, max_glints=1),
        },
        # 5. Verdant Spore Druidic Tome (Slot 4)
        {
            "item_id": "tome_verdant_spore",
            "icon_file": "tome_verdant_spore.png",
            "atlas": "ext",
            "slot": 4,
            "style": "carry",
            "build_fn": _build_tome_verdant_spore,
            "mats": {
                1: "oak_wood",
                2: "emerald",
                3: "forest_leaf",
                4: "parchment",
                5: "gold",
                6: "lime_core",
            },
            "emissive": {
                6: ((226, 255, 174), (112, 234, 52)),
            },
            "spec_mats": {5},
            "icon_tilt_deg": 0.0,
            "post_icon_fn": _make_glint_post_fn((6,), rgb=(242, 255, 212), emit=True, cross=False, max_glints=2),
        },
        # 6. Eclipse Prism Archmage Staff (Slot 5)
        {
            "item_id": "staff_eclipse_prism",
            "icon_file": "staff_eclipse_prism.png",
            "atlas": "ext",
            "slot": 5,
            "style": "raised",
            "build_fn": _build_staff_eclipse_prism,
            "mats": {
                1: "obsidian",
                2: "solar_gold",
                3: "gold",
                4: "void_purple",
                5: "cyan_core",
            },
            "emissive": {
                5: ((212, 254, 255), (72, 212, 250)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((5, 2), rgb=(255, 255, 255), emit=True, cross=True, max_glints=1),
        },
        # 7. Royal Vespera Hive Scepter (Slot 6)
        {
            "item_id": "staff_vespera_bee",
            "icon_file": "staff_vespera_bee.png",
            "atlas": "ext",
            "slot": 6,
            "style": "raised",
            "build_fn": _build_staff_vespera_bee,
            "mats": {
                1: "obsidian",
                2: "gold",
                3: "honey_amber",
                4: "gold_core",
                5: "glass_ice",
            },
            "emissive": {
                4: ((255, 248, 196), (248, 184, 44)),
            },
            "pattern_swaps": {RELIEF_CHITIN: 2},
            "spec_mats": {1, 2, 3, 5},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((4, 5), rgb=(255, 252, 224), emit=True, cross=False, max_glints=2),
        },
        # 8. Spectral Soul-Vine Whip (Slot 7)
        {
            "item_id": "whip_soul_vine",
            "icon_file": "whip_soul_vine.png",
            "atlas": "ext",
            "slot": 7,
            "style": "tool",
            "build_fn": _build_whip_soul_vine,
            "mats": {
                1: "ivory_bone",
                2: "emerald",
                3: "soul_teal",
                4: "cyan_core",
                5: "leather_dark",
            },
            "emissive": {
                4: ((204, 255, 252), (56, 214, 210)),
            },
            "spec_mats": {2, 3},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((4,), rgb=(225, 255, 255), emit=True, cross=False, max_glints=2),
        },
        # 9. Shadow Assassin Kunai (Slot 8)
        {
            "item_id": "dagger_shadow_kunai",
            "icon_file": "dagger_shadow_kunai.png",
            "atlas": "ext",
            "slot": 8,
            "style": "tool",
            "build_fn": _build_dagger_shadow_kunai,
            "mats": {
                1: "obsidian",
                2: "gold",
                3: "crimson_metal",
                4: "rogue_indigo",
                5: "silver",
                6: "void_core",
            },
            "emissive": {
                6: ((236, 198, 255), (156, 72, 236)),
            },
            "spec_mats": {1, 2, 5},
            "icon_tilt_deg": -42.0,
            "post_icon_fn": _make_glint_post_fn((6, 5), rgb=(248, 236, 255), emit=True, cross=False, max_glints=2),
        },
        # 10. Pierrot Blood-Jester Chakram (Slot 9)
        {
            "item_id": "chakram_blood_jester",
            "icon_file": "chakram_blood_jester.png",
            "atlas": "ext",
            "slot": 9,
            "style": "tool",
            "build_fn": _build_chakram_blood_jester,
            "mats": {
                1: "crimson_metal",
                2: "gold",
                3: "silver",
                4: "leather_dark",
                5: "crimson_core",
            },
            "emissive": {
                5: ((255, 192, 198), (236, 46, 72)),
            },
            "pattern_swaps": {RELIEF_HARLEQUIN: 2},
            "spec_mats": {1, 2, 3},
            "icon_tilt_deg": -8.0,
            "post_icon_fn": _make_glint_post_fn((5, 3), rgb=(255, 240, 242), emit=True, cross=True, max_glints=1),
        },
        # 11. Radiant Sun Paladin Warhammer (Slot 10)
        {
            "item_id": "hammer_sun_paladin",
            "icon_file": "hammer_sun_paladin.png",
            "atlas": "ext",
            "slot": 10,
            "style": "tool",
            "build_fn": _build_hammer_sun_paladin,
            "mats": {
                1: "solar_gold",
                2: "gold",
                3: "paladin_ivory",
                4: "leather_warm",
                5: "flame_core",
            },
            "emissive": {
                5: ((255, 246, 184), (255, 146, 38)),
            },
            "spec_mats": {1, 2, 3},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((5, 1), rgb=(255, 254, 224), emit=True, cross=True, max_glints=1),
        },
        # 12. Radiant Aegis Paladin Greatlance (Slot 11)
        {
            "item_id": "lance_aegis_radiant",
            "icon_file": "lance_aegis_radiant.png",
            "atlas": "ext",
            "slot": 11,
            "style": "tool",
            "build_fn": _build_lance_aegis_radiant,
            "mats": {
                1: "paladin_ivory",
                2: "solar_gold",
                3: "gold",
                4: "silver",
                5: "starlight_blue",
                6: "cyan_core",
            },
            "emissive": {
                6: ((212, 254, 255), (72, 210, 250)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": -42.0,
            "post_icon_fn": _make_glint_post_fn((6, 4), rgb=(255, 255, 255), emit=True, cross=False, max_glints=2),
        },
        # 13. Sakura Chime Lute (Slot 12)
        {
            "item_id": "lute_sakura_chime",
            "icon_file": "lute_sakura_chime.png",
            "atlas": "ext",
            "slot": 12,
            "style": "carry",
            "build_fn": _build_lute_sakura_chime,
            "mats": {
                1: "mahogany",
                2: "sakura_pink",
                3: "parchment",
                4: "gold",
                5: "silver",
                6: "leather_dark",
            },
            "emissive": {},
            "spec_mats": {4, 5},
            "icon_tilt_deg": -12.0,
            "post_icon_fn": _make_glint_post_fn((4, 2), rgb=(255, 248, 240), emit=False, cross=False, max_glints=2),
        },
        # 14. Celestial Symphony Concert Harp (Slot 13)
        {
            "item_id": "harp_celestial_symphony",
            "icon_file": "harp_celestial_symphony.png",
            "atlas": "ext",
            "slot": 13,
            "style": "raised",
            "build_fn": _build_harp_celestial_symphony,
            "mats": {
                1: "paladin_ivory",
                2: "gold",
                3: "solar_gold",
                4: "starlight_blue",
                5: "cyan_core",
            },
            "emissive": {
                5: ((212, 254, 255), (76, 212, 252)),
            },
            "spec_mats": {2, 3},
            "icon_tilt_deg": 0.0,
            "post_icon_fn": _make_glint_post_fn((5, 3), rgb=(255, 255, 255), emit=True, cross=True, max_glints=1),
        },
        # 15. Volatile Acid Grenade Flask (Slot 14)
        {
            "item_id": "flask_volatile_acid",
            "icon_file": "flask_volatile_acid.png",
            "atlas": "ext",
            "slot": 14,
            "style": "carry",
            "build_fn": _build_flask_volatile_acid,
            "mats": {
                1: "glass_ice",
                2: "toxic_lime",
                3: "lime_core",
                4: "brass",
                5: "oak_wood",
                6: "skull_cream",
                7: "flame_core",
                8: "flame_orange",
            },
            "emissive": {
                3: ((226, 255, 174), (110, 236, 52)),
                7: ((255, 248, 188), (255, 152, 42)),
            },
            "spec_mats": {1, 4},
            "icon_tilt_deg": 6.0,
            "post_icon_fn": _make_glint_post_fn((1, 7), rgb=(255, 255, 255), emit=False, cross=False, max_glints=2),
        },
        # 16. Hellfire Alembic Dragon-Maw Cannon (Slot 15)
        {
            "item_id": "launcher_hellfire_alembic",
            "icon_file": "launcher_hellfire_alembic.png",
            "atlas": "ext",
            "slot": 15,
            "style": "heavy",
            "build_fn": _build_launcher_hellfire_alembic,
            "mats": {
                1: "bronze",
                2: "gold",
                3: "obsidian",
                4: "copper",
                5: "mahogany",
                6: "glass_ice",
                7: "flame_orange",
                8: "flame_core",
            },
            "emissive": {
                8: ((255, 246, 180), (255, 132, 32)),
            },
            "pattern_swaps": {RELIEF_VORONOI_BASALT: 7},
            "spec_mats": {1, 2, 3, 4, 6},
            "icon_tilt_deg": -8.0,
            "post_icon_fn": _make_glint_post_fn((8, 6), rgb=(255, 250, 224), emit=True, cross=False, max_glints=2),
        },
        # 17. Crypt Warden Soul War-Scythe (Slot 16)
        {
            "item_id": "scythe_crypt_warden",
            "icon_file": "scythe_crypt_warden.png",
            "atlas": "ext",
            "slot": 16,
            "style": "tool",
            "build_fn": _build_scythe_crypt_warden,
            "mats": {
                1: "ivory_bone",
                2: "skull_cream",
                3: "dark_steel",
                4: "soul_teal",
                5: "cyan_core",
            },
            "emissive": {
                5: ((206, 255, 252), (54, 214, 212)),
            },
            "spec_mats": {3, 4},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((5,), rgb=(232, 255, 255), emit=True, cross=False, max_glints=2),
        },
        # 18. Dread Samhain Harvester Greatscythe (Slot 17)
        {
            "item_id": "scythe_samhain_harvester",
            "icon_file": "scythe_samhain_harvester.png",
            "atlas": "ext",
            "slot": 17,
            "style": "tool",
            "build_fn": _build_scythe_samhain_harvester,
            "mats": {
                1: "oak_wood",
                2: "forest_leaf",
                3: "dark_steel",
                4: "flame_orange",
                5: "flame_core",
                6: "leather_dark",
            },
            "emissive": {
                5: ((255, 246, 178), (255, 128, 28)),
            },
            "pattern_swaps": {RELIEF_VORONOI_BASALT: 4},
            "spec_mats": {3},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((5,), rgb=(255, 252, 218), emit=True, cross=False, max_glints=2),
        },
        # 19. Chrono Pendulum Astrolabe Orb (Slot 18)
        {
            "item_id": "orb_chrono_pendulum",
            "icon_file": "orb_chrono_pendulum.png",
            "atlas": "ext",
            "slot": 18,
            "style": "carry",
            "build_fn": _build_orb_chrono_pendulum,
            "mats": {
                1: "brass",
                2: "gold",
                3: "chrono_navy",
                4: "chrono_teal",
                5: "cyan_core",
            },
            "emissive": {
                5: ((208, 254, 255), (62, 212, 246)),
            },
            "spec_mats": {1, 2, 4},
            "icon_tilt_deg": 0.0,
            "post_icon_fn": _make_glint_post_fn((5, 2), rgb=(255, 255, 255), emit=True, cross=True, max_glints=1),
        },
        # 20. Omega Singularity Scepter (Slot 19)
        {
            "item_id": "scepter_omega_singularity",
            "icon_file": "scepter_omega_singularity.png",
            "atlas": "ext",
            "slot": 19,
            "style": "raised",
            "build_fn": _build_scepter_omega_singularity,
            "mats": {
                1: "obsidian",
                2: "gold",
                3: "aether_violet",
                4: "magenta_core",
                5: "cyan_core",
            },
            "emissive": {
                4: ((255, 204, 248), (226, 66, 206)),
                5: ((208, 254, 255), (68, 212, 250)),
            },
            "spec_mats": {1, 2, 3},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((5, 4), rgb=(255, 255, 255), emit=True, cross=True, max_glints=1),
        },
        # 21. Nihilus Apocalypse Scepter (Slot 68)
        {
            "item_id": "scepter_nihilus_apocalypse",
            "icon_file": "scepter_nihilus_apocalypse.png",
            "atlas": "ext",
            "slot": 68,
            "style": "raised",
            "build_fn": _build_scepter_nihilus_apocalypse,
            "mats": {
                1: "skull_cream",
                2: "gold",
                3: "obsidian",
                4: "royal_velvet",
                5: "crimson_core",
                6: "void_core",
            },
            "emissive": {
                5: ((255, 186, 192), (236, 44, 68)),
                6: ((238, 200, 255), (156, 72, 236)),
            },
            "spec_mats": {2, 3},
            "icon_tilt_deg": -40.0,
            "post_icon_fn": _make_glint_post_fn((5, 6), rgb=(255, 236, 240), emit=True, cross=True, max_glints=1),
        },
        # 22. Rainbow Candy Lollipop (Slot 70)
        {
            "item_id": "weapon_rainbow_lollipop",
            "icon_file": "weapon_rainbow_lollipop.png",
            "atlas": "ext",
            "slot": 70,
            "style": "tool",
            "build_fn": _build_weapon_rainbow_lollipop,
            "mats": {
                1: "lollipop_red",
                2: "lollipop_orange",
                3: "lollipop_yellow",
                4: "lollipop_green",
                5: "lollipop_sky",
                6: "void_purple",
                7: "lollipop_stick_white",
                8: "snack_pink",
            },
            "emissive": {},
            # Keep rainbow candy vibrant across all 4 pitch bands (no low-angle whiteout!)
            "spec_mats": set(),
            "icon_tilt_deg": -38.0,
            "post_icon_fn": _make_glint_post_fn((1, 2, 3, 4, 5, 6), rgb=(255, 255, 255), emit=False, cross=True, max_glints=2),
            "post_held_fn": (
                lambda a, e, b, _bi: _make_glint_post_fn(
                    (1, 2, 3, 4, 5, 6), rgb=(255, 255, 255), emit=False, cross=True, max_glints=2
                )(a, e, b)
            ),
        },
        # 23. Oversized Deluxe Hero-Exclusive Rainbow Lollipop (Slot 71 | held-only)
        {
            "item_id": "weapon_rainbow_lollipop_special",
            "icon_file": None,
            "atlas": "ext",
            "slot": 71,
            "style": "tool",
            "build_fn": _build_weapon_rainbow_lollipop_special,
            "mats": {
                1: "lollipop_red",
                2: "lollipop_orange",
                3: "lollipop_yellow",
                4: "lollipop_green",
                5: "lollipop_sky",
                6: "void_purple",
                7: "lollipop_stick_white",
                8: "snack_pink",
                9: "gold",
                10: "gold_core",
            },
            "emissive": {
                10: ((255, 252, 210), (252, 206, 62)),
            },
            # Specular strictly on golden collar trim; rainbow spiral stays vivid in all 4 pitch bands!
            "spec_mats": {9},
            "icon_tilt_deg": -38.0,
            "post_held_fn": (
                lambda a, e, b, _bi: _make_glint_post_fn(
                    (1, 2, 3, 4, 5, 6), rgb=(255, 255, 255), emit=False, cross=True, max_glints=2
                )(a, e, b)
            ),
        },
    ]


if __name__ == "__main__":
    validate_module_specs(get_specs(), label="ext_weapons")
