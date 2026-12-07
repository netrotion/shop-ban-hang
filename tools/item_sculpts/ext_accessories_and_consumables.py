"""
Studio-Grade High-Detail 2D3D / HD-2D Sculpted Item Pack #5:
  - 22 Extended Atlas Accessories, Wings, Life Upgrades, Elixirs, Essences, Boss Sigil & Mascot Charms
    (Ext Slots 47..67 and 69)
  - 12 Upgraded 24x24 Pixel-PBR Class & HUD UI Icons (`assets/ui/*.png`)

All geometry is sculpted in canonical 3D item space via `ItemSculptBuilder` (multi-part layered
silhouettes with part-aware crease AO, 3D surface reliefs, metallic specular peaks, and selective
HDR emissives strictly on glowing cores/runes/flames/liquids).
"""

from __future__ import annotations

import math
import sys
import tempfile
from pathlib import Path
from typing import Any, Callable

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from lib_boss_sculptor import eval_catmull_rom, shade_sculpt_buffer
from lib_item_sculptor import (
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_HARLEQUIN,
    RELIEF_NEMES_STRIPES,
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    ItemSculptBuilder,
    SculptBuffer,
    build_item_palettes,
    paint_pixel_glint,
    paint_pixel_line,
    rot_x,
    rot_y,
    rot_z,
    selective_outline_rgba,
    validate_module_specs,
)


# ==============================================================================
# SHARED 3D SCULPTING & POST-DETAIL HELPERS
# ==============================================================================
def _pt_rot(
    origin: tuple[float, float, float],
    local: tuple[float, float, float],
    rot_mat: np.ndarray | None = None,
) -> tuple[float, float, float]:
    o = np.asarray(origin, dtype=np.float32)
    v = np.asarray(local, dtype=np.float32)
    if rot_mat is not None:
        v = np.asarray(rot_mat, dtype=np.float32) @ v
    p = o + v
    return (float(p[0]), float(p[1]), float(p[2]))


def _add_leaf_blade(
    sc: ItemSculptBuilder,
    p0: tuple[float, float, float],
    p_mid: tuple[float, float, float],
    p_tip: tuple[float, float, float],
    width: float,
    mat_id: int,
    part_id: int,
    normal_hint: tuple[float, float, float] = (0.0, 0.25, 0.97),
    relief: int = RELIEF_FEATHER_BARBS,
) -> None:
    """Curved 3D cambered botanical leaf / fletching vane / feather blade."""
    sc._add_single_feather(
        np.asarray(p0, dtype=np.float32),
        np.asarray(p_mid, dtype=np.float32),
        np.asarray(p_tip, dtype=np.float32),
        float(width),
        mat_id,
        part_id,
        np.asarray(normal_hint, dtype=np.float32),
        relief=relief,
    )


def _add_faceted_heart_mesh(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rx: float,
    ry: float,
    rz: float,
    mat_id: int,
    part_id: int,
    n_seg: int = 24,
    rot_mat: np.ndarray | None = None,
) -> None:
    """
    True brilliant-cut 3D faceted crystal heart:
    twin plump upper lobes + crisp upper V-cleft + sharp pointed lower crystal apex,
    with polygonal crown table and beveled girdle/pavilion facets on both +Z and -Z faces.
    """
    R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
    c = np.asarray(center, dtype=np.float32)

    # Classic crisp parametric heart curve normalized to [-1, 1] x [-1, 1]
    ts = np.linspace(0.0, math.tau, n_seg, endpoint=False, dtype=np.float32)
    hx = 16.0 * (np.sin(ts) ** 3)
    hy = 13.0 * np.cos(ts) - 5.0 * np.cos(2.0 * ts) - 2.0 * np.cos(3.0 * ts) - np.cos(4.0 * ts)
    # Normalize cleanly so x in [-1..1], y in [-1..1] with sharp bottom apex at y=-1
    hx = hx / 16.0
    hy_min, hy_max = float(hy.min()), float(hy.max())
    hy = (hy - 0.5 * (hy_min + hy_max)) / (0.5 * (hy_max - hy_min))

    # 3 contour rings: outer girdle edge (z=0), front crown table rim (z=+0.76*rz), back table rim (z=-0.76*rz)
    # plus front/back central crystal apex peaks (0, +0.06*ry, +/-rz)
    verts = np.zeros((n_seg * 3 + 2, 3), dtype=np.float32)
    for i in range(n_seg):
        x, y = float(hx[i]) * rx, float(hy[i]) * ry
        verts[i] = (x, y, 0.0)
        verts[n_seg + i] = (x * 0.56, y * 0.58 + ry * 0.05, rz * 0.78)
        verts[n_seg * 2 + i] = (x * 0.56, y * 0.58 + ry * 0.05, -rz * 0.78)
    idx_f = n_seg * 3
    idx_b = idx_f + 1
    verts[idx_f] = (0.0, ry * 0.06, rz)
    verts[idx_b] = (0.0, ry * 0.06, -rz)

    verts_w = c[None, :] + (verts @ R.T)

    tris: list[tuple[int, int, int]] = []
    for i in range(n_seg):
        inext = (i + 1) % n_seg
        # Front bevel facets (girdle -> front table rim)
        tris.append((i, n_seg + inext, n_seg + i))
        tris.append((i, inext, n_seg + inext))
        # Front table cap
        tris.append((n_seg + i, n_seg + inext, idx_f))
        # Back bevel facets (girdle -> back table rim)
        tris.append((i, n_seg * 2 + i, n_seg * 2 + inext))
        tris.append((i, n_seg * 2 + inext, inext))
        # Back table cap
        tris.append((n_seg * 2 + inext, n_seg * 2 + i, idx_b))

    sc._add_faceted_mesh(verts_w, np.asarray(tris, dtype=np.int32), mat_id, part_id, double_sided=True)


def _add_sculpted_flask_vessel(
    sc: ItemSculptBuilder,
    base_pos: tuple[float, float, float],
    height: float,
    body_rx: float,
    neck_rx: float,
    liquid_fill: float,
    mat_glass: int,
    mat_liquid: int,
    mat_rim: int,
    part_base: int,
    shape: str = "gourd",
    n_sides: int = 18,
) -> None:
    """
    Studio-grade 3D blown-glass flask with properly horizontal (rot_x(90.0)) foot & neck collars,
    glowing caustic liquid core, and clear glass upper shoulder/neck.
    """
    bx, by, bz = float(base_pos[0]), float(base_pos[1]), float(base_pos[2])
    h = float(height)
    body_h = h * 0.70

    def _prof(vt: float, th: float, sr: float = 1.0) -> tuple[float, float]:
        if shape == "hex_erlenmeyer":
            # Broad dwarven hexagonal conical flask with subtle beveled shoulder
            r_base = body_rx * (1.04 - 0.66 * (vt ** 1.12))
            r_use = max(neck_rx * 0.92, r_base) * sr
            return r_use, r_use * 0.96
        if shape == "gourd":
            # Classic dragon-flask cinched double-bulb gourd silhouette
            r_base = body_rx * (0.48 + 0.56 * math.sin(vt * math.pi) - 0.24 * math.sin(vt * math.tau))
            r_use = max(neck_rx * 0.85, r_base) * sr
            return r_use, r_use * 0.94
        # Plump round apothecary bulb
        r_base = body_rx * (0.36 + 0.66 * math.sin((vt ** 0.82) * math.pi * 0.94))
        return r_base * sr, r_base * 0.94 * sr

    liq_h = max(2.2, body_h * float(liquid_fill))
    # Glowing/caustic liquid chamber
    sc.add_lofted_shell(
        [(bx, by + 0.35, bz), (bx, by + liq_h * 0.5, bz), (bx, by + liq_h, bz)],
        lambda vt, th: _prof(vt * float(liquid_fill), th, 1.0),
        mat_liquid, part_base, relief=RELIEF_GEL_CAUSTIC, n_rings=12, n_sides=n_sides,
        cap_start=True, cap_end=True,
    )
    # Clear blown-glass upper shoulder & neck above meniscus
    sc.add_lofted_shell(
        [(bx, by + liq_h - 0.35, bz), (bx, by + body_h, bz), (bx, by + h * 0.88, bz)],
        lambda vt, th: (
            _prof(float(liquid_fill) + (1.0 - float(liquid_fill)) * min(1.0, vt * 1.45), th, 0.98)[0]
            if vt < 0.55
            else neck_rx * (1.06 - 0.10 * (vt - 0.55)),
            _prof(float(liquid_fill) + (1.0 - float(liquid_fill)) * min(1.0, vt * 1.45), th, 0.98)[1]
            if vt < 0.55
            else neck_rx * (1.02 - 0.10 * (vt - 0.55)),
        ),
        mat_glass, part_base + 1, relief=RELIEF_NONE, n_rings=10, n_sides=n_sides,
        cap_start=False, cap_end=True,
    )
    # Properly horizontal metallic neck lip collar & grounded foot ring (`rot_x(90.0)`!)
    sc.add_ring_torus(
        (bx, by + h * 0.87, bz), neck_rx * 1.18, max(0.72, neck_rx * 0.28),
        mat_rim, part_base + 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=8,
    )
    sc.add_ring_torus(
        (bx, by + 0.85, bz), body_rx * (0.86 if shape == "hex_erlenmeyer" else 0.56),
        max(0.68, body_rx * 0.11),
        mat_rim, part_base + 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=8,
    )


def _paint_part_glint(
    albedo: np.ndarray,
    emissive: np.ndarray,
    buf: SculptBuffer,
    part_id: int,
    rgb: tuple[int, int, int] = (255, 255, 255),
    emit: bool = False,
    cross: bool = False,
    upper_left: bool = True,
) -> None:
    """Locate visible rendered pixels of `part_id` and place a crisp specular pixel glint inside them."""
    ys, xs = np.nonzero((buf.part == part_id) & (buf.mat > 0))
    if len(xs) == 0:
        return
    if upper_left:
        # Pick upper-left bright pixel within the cluster
        score = xs.astype(np.float32) * 0.9 + ys.astype(np.float32) * 1.1
        idx = int(np.argmin(score))
        cx = int(round(0.65 * float(xs[idx]) + 0.35 * float(np.mean(xs))))
        cy = int(round(0.65 * float(ys[idx]) + 0.35 * float(np.mean(ys))))
    else:
        cx = int(round(float(np.mean(xs))))
        cy = int(round(float(np.mean(ys))))
    paint_pixel_glint(albedo, emissive, cx, cy, rgb=rgb, emit=emit, cross=cross)


def _paint_eye_catchlights(
    albedo: np.ndarray,
    emissive: np.ndarray,
    buf: SculptBuffer,
    eye_parts: tuple[int, int],
    smile_part: int | None = None,
    tooth_part: int | None = None,
) -> None:
    """Paint razor-sharp kawaii eye catchlights (and optional bright buck-tooth highlight) by part mask."""
    h, w = albedo.shape[:2]
    for pid in eye_parts:
        ys, xs = np.nonzero((buf.part == pid) & (buf.mat > 0))
        if len(xs) == 0:
            continue
        # Ensure eye faces camera (z-normal > 0.20)
        if float(np.mean(buf.nrm[ys, xs, 2])) < 0.20:
            continue
        # Crisp glossy upper-left 1px white eye catchlight
        ex = int(xs.min())
        ey = int(ys.min())
        if len(xs) >= 4:
            ex = min(int(xs.max()), ex + 0)
        if 1 <= ex < w - 1 and 1 <= ey < h - 1:
            albedo[ey, ex] = (255, 255, 255, 255)
    if tooth_part is not None:
        ys, xs = np.nonzero((buf.part == tooth_part) & (buf.mat > 0))
        if len(xs) > 0:
            albedo[ys, xs] = (255, 255, 255, 255)
    if smile_part is not None:
        ys, xs = np.nonzero((buf.part == smile_part) & (buf.mat > 0))
        if len(xs) > 0:
            albedo[ys, xs] = (72, 34, 28, 255)


# ==============================================================================
# 22 HIGH-DETAIL 3D SCULPTED ITEM BUILDERS (EXT SLOTS 47..67 & 69)
# ==============================================================================

# 1. acc_ranger_quiver (Ext #47)
def _build_acc_ranger_quiver(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=leather_warm, 2=emerald, 3=gold, 4=leather_dark, 5=oak_wood, 6=cyan_core, 7=sakura_pink, 8=starlight_blue
    tilt = rot_z(-24.0)
    origin = (-0.8, 10.6, 0.0)

    def p(x: float, y: float, z: float) -> tuple[float, float, float]:
        return _pt_rot(origin, (x, y, z), tilt)

    # Main stitched warm forest-leather tapered quiver body
    sc.add_lofted_shell(
        [p(0.0, -8.0, 0.0), p(0.0, -0.5, 0.0), p(0.0, 6.4, 0.0)],
        lambda vt, th: (3.2 + 1.95 * vt, 2.6 + 1.35 * vt),
        mat_id=1, part_id=1, relief=RELIEF_BARK, n_rings=12, n_sides=18,
        cap_start=True, cap_end=True, axis_mode="world_y", rot_mat=tilt,
    )
    # Dark leather reinforced base cup
    sc.sculpt_ellipsoid(
        p(0.0, -7.8, 0.0), (3.45, 2.0, 2.85), 4, part_id=2, local_rot=tilt,
    )
    # Emerald stitched decorative upper cuff & ranger side-pouch flap
    sc.add_lofted_shell(
        [p(0.0, 2.2, 0.0), p(0.0, 4.4, 0.0), p(0.0, 6.2, 0.0)],
        lambda vt, th: (4.85 + 0.55 * vt, 3.85 + 0.42 * vt),
        mat_id=2, part_id=3, relief=RELIEF_BROCADE, n_rings=8, n_sides=18,
        cap_start=False, cap_end=False, axis_mode="world_y", rot_mat=tilt,
    )
    # Lower emerald heraldic leaf-shield patch on front of quiver
    sc.sculpt_ellipsoid(
        p(0.0, -1.6, 3.3), (2.7, 3.2, 1.0), 2, part_id=4, local_rot=tilt, relief=RELIEF_BROCADE,
    )
    # 3 Riveted Gold Reinforcement Bands around the quiver barrel
    band_rot = tilt @ rot_x(90.0)
    for bi, (by, br) in enumerate(((-5.8, 3.65), (1.8, 4.95), (6.1, 5.45))):
        sc.add_ring_torus(
            p(0.0, by, 0.0), br, 0.68, mat_id=3, part_id=5 + bi,
            rot_mat=band_rot, n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR,
        )
        # Gleaming front rivets along each band
        for ang in (-0.75, 0.0, 0.75):
            rx = math.sin(ang) * (br + 0.55)
            rz = math.cos(ang) * (br * 0.82 + 0.55)
            sc.sculpt_ellipsoid(p(rx, by, rz), (0.65, 0.65, 0.65), 3, part_id=8 + bi, local_rot=tilt)

    # Diagonal Leather & Gold-Buckled Sling Shoulder Strap draping gracefully to the left/bottom
    strap_pts = [
        p(-4.6, 4.8, 1.2),
        p(-8.8, 1.2, 1.8),
        p(-9.0, -4.6, 0.6),
        p(-3.6, -7.2, -0.8),
    ]
    sc.add_spline_tube(
        strap_pts, [0.95, 1.05, 1.05, 0.90], [0.55, 0.60, 0.60, 0.52],
        mat_id=4, part_id=11, relief=RELIEF_BARK, n_rings=14, n_sides=8,
    )
    # Gold strap buckle clasp
    sc.add_beveled_box(
        p(-8.8, -1.4, 1.6), (2.1, 2.4, 1.5), 0.35, mat_id=3, part_id=12, rot_mat=tilt @ rot_z(16.0),
    )

    # Dark recessed quiver throat lip interior
    sc.sculpt_ellipsoid(p(0.0, 6.2, 0.0), (4.6, 1.1, 3.4), 4, part_id=13, local_rot=tilt)

    # 4 Packed Wooden Arrow Shafts with vivid alternating glowing cyan_core & sakura_pink feathered fletchings!
    arrows = [
        (-2.6, 0.8, -0.22, 6.8, 6),  # cyan_core (glowing!)
        (-0.8, 1.4, -0.06, 7.8, 7),  # sakura_pink
        (1.0, -0.8, 0.09, 7.6, 6),   # cyan_core (glowing!)
        (2.7, 0.4, 0.24, 6.9, 7),    # sakura_pink
    ]
    for ai, (ax, az, fan_dx, alen, f_mat) in enumerate(arrows):
        base_a = p(ax, 5.2, az)
        tip_a = p(ax + fan_dx * alen, 5.2 + alen, az * 0.9)
        sc.sculpt_capsule(base_a, tip_a, 0.58, 0.52, mat_id=5, part_id=14 + ai)
        # Tiny gold nock cap at arrow butt
        sc.sculpt_ellipsoid(tip_a, (0.72, 0.72, 0.72), 3, part_id=18 + ai)
        # Twin angled feather fletching vanes flaring out along each arrow shaft!
        for side in (-1.0, 1.0):
            f0 = p(ax + fan_dx * (alen * 0.36), 5.2 + alen * 0.36, az)
            fm = p(ax + fan_dx * (alen * 0.68) + side * 1.45, 5.2 + alen * 0.70, az + side * 0.35)
            ft = p(ax + fan_dx * (alen * 0.96) + side * 1.85, 5.2 + alen * 0.96, az + side * 0.20)
            _add_leaf_blade(sc, f0, fm, ft, width=1.45, mat_id=f_mat, part_id=22 + ai * 2 + (0 if side < 0 else 1))
        # Subtle starlight_blue binding wrap at fletching collar
        wrap_p = p(ax + fan_dx * (alen * 0.32), 5.2 + alen * 0.32, az)
        sc.sculpt_ellipsoid(wrap_p, (0.78, 0.62, 0.78), 8, part_id=30 + ai, local_rot=tilt)


# 2. acc_mage_emblem (Ext #48)
def _build_acc_mage_emblem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=gold, 2=starlight_blue, 3=cyan_core, 4=aether_violet, 5=solar_gold, 6=obsidian
    cy = 11.8
    # Dark obsidian recessed medallion backing plate
    sc.sculpt_ellipsoid((0.0, cy, -0.4), (7.4, 7.4, 2.2), 6, part_id=1)

    # Chunky sculpted outer gold bezel ring + inner filigree ring
    sc.add_ring_torus(
        (0.0, cy, 0.0), 7.5, 1.25, mat_id=1, part_id=2, n_seg=28, n_sides=10, relief=RELIEF_FLUTED_ARMOR,
    )
    sc.add_ring_torus(
        (0.0, cy, 0.8), 5.1, 0.72, mat_id=5, part_id=3, n_seg=24, n_sides=8,
    )

    # 8 Sculpted Gold Star Points radiating around the medallion bezel (4 long cardinal + 4 diagonal)
    for si in range(8):
        ang = si * (math.tau / 8.0)
        ca, sa = math.cos(ang), math.sin(ang)
        is_card = (si % 2 == 0)
        r_start = 6.9
        ray_len = 5.4 if is_card else 3.9
        ray_rad = 1.65 if is_card else 1.22
        sc.add_crystal_prism(
            (ca * r_start, cy + sa * r_start, 0.0),
            (ca, sa, 0.0),
            ray_len, ray_rad,
            mat_id=5 if is_card else 1,
            part_id=4 + (si % 4),
            n_sides=4, tip_frac=0.68, taper=0.55,
        )
        # Faceted violet arcane accent bead seated on the bezel at each ray base
        sc.sculpt_ellipsoid(
            (ca * 7.6, cy + sa * 7.6, 1.35),
            (1.05 if is_card else 0.82, 1.05 if is_card else 0.82, 0.95),
            mat_id=4 if is_card else 2,
            part_id=8 + (si % 2),
        )

    # Top pendant bail hanging ring behind upper star ray
    sc.add_ring_torus((0.0, cy + 10.6, -0.8), 1.9, 0.56, mat_id=1, part_id=10, n_seg=18, n_sides=8)

    # Grand Faceted Sapphire Arcane Crystal Centerpiece + Proud Glowing Cyan-Core Inner Star Gem!
    sc.add_faceted_gem(
        (0.0, cy, 0.9), (4.8, 3.1, 4.8), mat_gem=2, part_id=11, rot_mat=rot_x(90.0), n_sides=8,
    )
    sc.add_faceted_gem(
        (0.0, cy, 2.5), (2.4, 2.5, 2.4), mat_gem=3, part_id=12, rot_mat=rot_x(90.0), n_sides=8,
    )


def _post_mage_emblem(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer, _bi: int = 0) -> None:
    _paint_part_glint(albedo, emissive, buf, 11, rgb=(245, 254, 255), emit=False, cross=False, upper_left=True)
    _paint_part_glint(albedo, emissive, buf, 12, rgb=(255, 255, 255), emit=True, cross=True, upper_left=False)


# 3. acc_summoner_scroll (Ext #49)
def _build_acc_summoner_scroll(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=parchment, 2=mahogany, 3=gold, 4=jade, 5=blood_ruby, 6=void_core, 7=void_purple
    tilt = rot_z(-10.0)
    origin = (0.0, 12.2, 0.0)

    def p(x: float, y: float, z: float) -> tuple[float, float, float]:
        return _pt_rot(origin, (x, y, z), tilt)

    # Gently curled unrolled parchment sheet with gilded brocade trim border
    top_pts = [p(-7.2, 6.8, 0.6), p(-2.4, 7.0, 1.0), p(2.4, 7.0, 1.0), p(7.2, 6.8, 0.6)]
    bot_pts = [p(-7.2, -6.6, 0.4), p(-2.4, -6.8, 0.8), p(2.4, -6.8, 0.8), p(7.2, -6.6, 0.4)]
    sc.add_billowing_cloth(
        top_pts, bot_pts, mat_id=1, part_id=1, relief=RELIEF_BROCADE,
        belly=1.6, belly_dir=(0.0, 0.0, 1.0), pleat_amp=0.35, pleat_freq=2,
        tatter_amp=0.0, n_u=14, n_v=12, trim_mat=3,
    )

    # Upper & lower rolled parchment scroll cylinders + mahogany rods + gold ferrules + jade finial knobs
    for ri, (ry, roll_r) in enumerate(((7.4, 2.05), (-7.2, 2.35))):
        p_base = 2 + ri * 5
        # Rolled parchment cylinder
        sc.add_spline_tube(
            [p(-7.6, ry, 0.2), p(0.0, ry, 0.3), p(7.6, ry, 0.2)],
            [roll_r, roll_r * 1.02, roll_r], None,
            mat_id=1, part_id=p_base, relief=RELIEF_BROCADE, n_rings=12, n_sides=14,
        )
        # Exposed mahogany inner wooden roller rods at both ends
        sc.sculpt_capsule(p(-11.2, ry, 0.2), p(-7.2, ry, 0.2), 1.05, 1.15, mat_id=2, part_id=p_base + 1)
        sc.sculpt_capsule(p(7.2, ry, 0.2), p(11.2, ry, 0.2), 1.15, 1.05, mat_id=2, part_id=p_base + 1)
        # Decorative gold end-cap rings & jade finial knobs
        for sx in (-1.0, 1.0):
            sc.add_ring_torus(
                p(sx * 7.8, ry, 0.2), roll_r * 0.96, 0.56, mat_id=3, part_id=p_base + 2,
                rot_mat=tilt @ rot_y(90.0), n_seg=16, n_sides=8,
            )
            sc.sculpt_ellipsoid(
                p(sx * 9.5, ry, 0.2), (0.85, 1.45, 1.45), 3, part_id=p_base + 3, local_rot=tilt,
            )
            sc.add_faceted_gem(
                p(sx * 11.4, ry, 0.2), (1.45, 1.45, 1.45), mat_gem=4, part_id=p_base + 4,
                rot_mat=tilt @ rot_z(90.0), n_sides=6,
            )

    # Crimson wax seal & draped velvet ribbon at lower-right corner
    sc.add_spline_tube(
        [p(4.4, -4.6, 2.2), p(5.6, -8.4, 2.8), p(7.0, -10.4, 2.0)],
        [0.95, 1.10, 0.65], [0.42, 0.45, 0.30], mat_id=5, part_id=12, n_rings=8, n_sides=8,
    )
    sc.add_spline_tube(
        [p(4.2, -4.6, 2.2), p(3.0, -8.6, 2.9), p(2.4, -10.8, 2.2)],
        [0.90, 1.00, 0.58], [0.42, 0.45, 0.30], mat_id=5, part_id=13, n_rings=8, n_sides=8,
    )
    sc.sculpt_ellipsoid(p(4.4, -4.2, 2.55), (2.25, 2.25, 1.15), 5, part_id=14, local_rot=tilt)
    sc.add_ring_torus(p(4.4, -4.2, 2.9), 1.45, 0.42, mat_id=3, part_id=15, rot_mat=tilt, n_seg=16, n_sides=6)

    # Glowing void_core Summoning Rune Sigil floating proudly on the unrolled parchment!
    sc.add_ring_torus(p(-0.5, 0.5, 2.35), 3.75, 0.46, mat_id=7, part_id=16, rot_mat=tilt, n_seg=22, n_sides=6)
    sc.add_ring_torus(p(-0.5, 0.5, 2.65), 2.95, 0.42, mat_id=6, part_id=17, rot_mat=tilt, n_seg=20, n_sides=6)
    # Inscribed arcane summoning triangle bars inside sigil circle
    tri_pts = [p(-0.5, 3.4, 2.75), p(-3.0, -1.0, 2.75), p(2.0, -1.0, 2.75)]
    for ti in range(3):
        sc.sculpt_capsule(tri_pts[ti], tri_pts[(ti + 1) % 3], 0.38, 0.38, mat_id=6, part_id=18)
    # Central glowing summoning eye prism
    sc.add_faceted_gem(p(-0.5, 0.5, 2.95), (1.35, 1.35, 1.15), mat_gem=6, part_id=19, rot_mat=tilt @ rot_x(90.0), n_sides=6)


# 4. acc_rogue_cloak (Ext #50)
def _build_acc_rogue_cloak(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=rogue_indigo, 2=void_purple, 3=obsidian, 4=gold, 5=void_core, 6=leather_dark
    # Dramatic wind-swept pleated & tattered outer Assassin Cloak billowing toward +X
    top_cape = [(-5.4, 16.4, 1.4), (-2.2, 17.2, 2.2), (1.8, 17.2, 2.0), (5.4, 16.2, 1.0)]
    bot_cape = [(-9.4, 2.4, -0.6), (-2.4, 2.0, 0.8), (4.8, 2.8, 0.4), (12.2, 4.4, -1.2)]
    sc.add_billowing_cloth(
        top_cape, bot_cape, mat_id=1, part_id=1, relief=RELIEF_BROCADE,
        belly=3.2, belly_dir=(0.22, 0.0, 0.97), pleat_amp=1.45, pleat_freq=5,
        tatter_amp=0.22, seed=11, n_u=18, n_v=14, trim_mat=2,
    )
    # Deep obsidian inner shadow lining billowing slightly behind for rich 3D volume from side angles
    top_in = [(-4.8, 16.0, -0.8), (0.0, 16.6, -1.4), (4.8, 15.8, -1.0)]
    bot_in = [(-7.8, 3.0, -2.8), (0.8, 2.6, -2.4), (10.4, 4.6, -3.2)]
    sc.add_billowing_cloth(
        top_in, bot_in, mat_id=3, part_id=2, relief=RELIEF_NONE,
        belly=2.4, belly_dir=(0.15, 0.0, -0.98), pleat_amp=0.95, pleat_freq=4,
        tatter_amp=0.24, seed=19, n_u=14, n_v=10,
    )

    # Layered asymmetric nightshade shoulder mantle / capelet draping over upper shoulders
    top_m = [(-5.2, 17.2, 1.8), (0.0, 17.8, 2.6), (5.2, 17.0, 1.6)]
    bot_m = [(-8.6, 11.4, 1.8), (-1.0, 11.8, 3.6), (8.2, 12.2, 1.6)]
    sc.add_billowing_cloth(
        top_m, bot_m, mat_id=2, part_id=3, relief=RELIEF_BROCADE,
        belly=1.6, belly_dir=(0.0, 0.0, 1.0), pleat_amp=0.75, pleat_freq=4,
        tatter_amp=0.14, seed=5, n_u=14, n_v=8, trim_mat=4,
    )

    # Sculpted Upturned Shadowy Assassin Hood (pointed cowl + dark recessed shadow cavity!)
    sc.add_lofted_shell(
        [(0.0, 16.6, 0.4), (0.2, 20.6, 0.8), (-1.4, 24.0, -2.0)],
        lambda vt, th: (
            (5.2 - 3.6 * (vt ** 1.35)) * (1.0 + 0.08 * math.cos(th * 2.0)),
            (4.8 - 3.0 * (vt ** 1.25)) * (1.0 + 0.14 * max(0.0, math.sin(th))),
        ),
        mat_id=1, part_id=4, relief=RELIEF_BROCADE, n_rings=12, n_sides=20,
        cap_start=False, cap_end=True,
    )
    # Dark shadowy inner hood cavity & folded violet cowl rim
    sc.sculpt_ellipsoid((0.0, 19.6, 2.4), (3.4, 3.0, 2.4), 3, part_id=5)
    cowl_rim = [
        (-3.6, 17.4, 3.2), (-3.8, 20.4, 3.6), (0.0, 23.0, 3.0),
        (3.8, 20.4, 3.6), (3.6, 17.4, 3.2),
    ]
    sc.add_spline_tube(cowl_rim, [0.85, 0.95, 1.05, 0.95, 0.85], None, mat_id=2, part_id=6, n_rings=14, n_sides=8)

    # Leather shoulder harness straps tucked under the mantle
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.8, 17.0, 2.2), (sx * 6.8, 15.2, 2.0), 1.05, 0.85, mat_id=6, part_id=7)

    # Golden Crescent-Moon Neck Clasp & glowing void_core clasp stud
    sc.add_ring_torus(
        (0.0, 16.4, 4.0), 1.75, 0.54, mat_id=4, part_id=8,
        rot_mat=rot_z(-35.0), arc_rad=math.pi * 1.38, start_rad=0.45, n_seg=16, n_sides=8,
    )
    sc.add_spline_tube(
        [(-3.6, 16.8, 3.6), (0.0, 15.8, 4.2), (3.6, 16.8, 3.6)],
        0.44, 0.44, mat_id=4, part_id=9, n_rings=10, n_sides=6,
    )
    sc.add_faceted_gem((0.0, 16.5, 4.35), (0.85, 0.85, 0.72), mat_gem=5, part_id=10, rot_mat=rot_x(90.0), n_sides=6)

    # Subtle glowing void_core hem runes along the billowing lower-right fold!
    for rx, ry, rz in ((-4.2, 5.2, 3.0), (1.8, 4.8, 3.5), (7.2, 5.8, 2.4)):
        sc.add_faceted_gem((rx, ry, rz), (0.95, 1.25, 0.70), mat_gem=5, part_id=11, rot_mat=rot_x(90.0), n_sides=4)


# 5. acc_paladin_aegis (Ext #51, style="heavy")
def _build_acc_paladin_aegis(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=paladin_ivory, 2=gold, 3=starlight_blue, 4=solar_gold, 5=cyan_core, 6=silver
    cy = 12.2
    # Main cambered Aegis Tower-Shield hull
    sc.add_shield_crest(
        (0.0, cy, -0.4), width=17.0, height=21.2, thickness=2.1, curve_depth=3.3,
        mat_face=1, mat_trim=2, mat_boss=4, part_base=1, shape="aegis", relief=RELIEF_FLUTED_ARMOR,
    )

    # Heraldic starlight_blue quartered upper & lower inlay escutcheon plates hugging front camber
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            (sx * 4.2, cy + 4.4, 2.2), (5.0, 5.6, 1.4), 0.45,
            mat_id=3, part_id=5, rot_mat=rot_y(sx * 16.0), relief=RELIEF_BROCADE,
        )
        sc.add_beveled_box(
            (sx * 3.6, cy - 3.4, 2.1), (4.2, 5.4, 1.3), 0.45,
            mat_id=3, part_id=6, rot_mat=rot_y(sx * 14.0), relief=RELIEF_BROCADE, top_scale=0.82,
        )

    # Raised Golden Cathedral Cross Pillar spanning full shield height
    sc.sculpt_capsule((0.0, cy - 9.4, 3.1), (0.0, cy + 9.8, 3.1), 1.35, 1.45, mat_id=4, part_id=7, relief=RELIEF_FLUTED_ARMOR)
    # Horizontal cross bar with flared cathedral tips
    sc.add_spline_tube(
        [(-7.6, cy + 1.4, 1.6), (0.0, cy + 1.4, 3.6), (7.6, cy + 1.4, 1.6)],
        [1.15, 1.45, 1.15], [0.85, 1.05, 0.85], mat_id=4, part_id=8, n_rings=11, n_sides=8,
    )
    # Twin sculpted upswept golden cathedral wings embracing the heart-gem boss
    for side in (-1.0, 1.0):
        for tier, (y_off, span_x, tip_y, w_f) in enumerate(((1.8, 7.6, 7.2, 1.65), (0.2, 6.4, 4.4, 1.35), (-1.4, 5.2, 1.8, 1.15))):
            p0 = (side * 2.0, cy + y_off, 3.4)
            pm = (side * (span_x * 0.62), cy + y_off + (tip_y - y_off) * 0.55, 3.2 - tier * 0.15)
            pt = (side * span_x, cy + tip_y, 1.9 - tier * 0.15)
            _add_leaf_blade(
                sc, p0, pm, pt, width=w_f,
                mat_id=4 if tier == 0 else 2,
                part_id=9 + tier * 2 + (0 if side < 0 else 1),
                normal_hint=(side * 0.25, 0.15, 0.95),
            )

    # Regal golden top crown-finial & pointed base keel spike
    sc.add_crystal_prism((0.0, cy + 10.0, 2.2), (0.0, 1.0, 0.08), 3.0, 1.75, mat_id=4, part_id=15, n_sides=4, tip_frac=0.72)
    sc.add_crystal_prism((0.0, cy - 9.8, 2.0), (0.0, -1.0, 0.05), 2.6, 1.55, mat_id=2, part_id=16, n_sides=4, tip_frac=0.75)

    # Octagonal gold bezel + Luminous faceted cyan_core Heart-Gem Boss (proud of shield boss!)
    sc.add_ring_torus((0.0, cy + 1.4, 5.25), 2.85, 0.72, mat_id=2, part_id=17, n_seg=18, n_sides=8)
    sc.add_faceted_gem((0.0, cy + 1.4, 5.65), (2.45, 3.05, 2.35), mat_gem=5, part_id=18, rot_mat=rot_x(90.0), n_sides=8)

    # Rear silver arm-grip & strapped iron handle for solid Band 1 side profile!
    sc.add_ring_torus((0.0, cy, -1.8), 3.4, 0.75, mat_id=6, part_id=19, rot_mat=rot_y(90.0), arc_rad=math.pi, start_rad=math.pi * 0.5)
    sc.sculpt_capsule((0.0, cy - 4.2, -2.8), (0.0, cy + 4.2, -2.8), 0.75, 0.75, mat_id=6, part_id=20)


def _post_paladin_aegis(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer, _bi: int = 0) -> None:
    _paint_part_glint(albedo, emissive, buf, 18, rgb=(255, 255, 255), emit=True, cross=True, upper_left=False)


# 6. acc_bard_metronome (Ext #52)
def _build_acc_bard_metronome(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=mahogany, 2=brass, 3=paladin_ivory, 4=gold, 5=dark_steel, 6=sakura_pink, 7=gold_core, 8=bard_magenta
    # Ornate stepped mahogany & brass plinth base + 4 tiny brass ball feet
    for sx in (-1.0, 1.0):
        for sz in (-1.0, 1.0):
            sc.sculpt_ellipsoid((sx * 5.6, 2.2, sz * 4.0), (1.15, 0.95, 1.15), 2, part_id=1)
    sc.add_beveled_box((0.0, 3.6, 0.0), (13.6, 2.4, 10.2), 0.55, mat_id=1, part_id=2, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 4.9, 0.0), (12.6, 1.0, 9.4), 0.32, mat_id=2, part_id=3)

    # Carved Mahogany Pyramidal Metronome Cabinet (top_scale=0.38!)
    sc.add_beveled_box(
        (0.0, 12.6, 0.0), (11.6, 15.2, 8.8), 0.95,
        mat_id=1, part_id=4, relief=RELIEF_WOOD_PLANKS, top_scale=0.38,
    )
    # Brass corner edge moldings & regal pyramid finial cap
    sc.add_beveled_box((0.0, 20.5, 0.0), (4.8, 1.4, 3.8), 0.35, mat_id=2, part_id=5, top_scale=0.72)
    sc.sculpt_ellipsoid((0.0, 22.0, 0.0), (1.35, 1.55, 1.35), 4, part_id=6)
    # Side brass clockwork winding key protruding from +X flank
    sc.sculpt_capsule((4.8, 7.6, 0.0), (7.6, 7.6, 0.0), 0.62, 0.55, mat_id=2, part_id=7)
    sc.add_ring_torus((8.0, 7.6, 0.0), 1.45, 0.45, mat_id=4, part_id=8, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)

    # Recessed Silver-Ivory Beat Scale Face tilted back to hug front pyramid slope
    slope_rot = rot_x(-11.0)
    sc.add_beveled_box(
        (0.0, 12.4, 3.05), (5.6, 12.2, 1.2), 0.28,
        mat_id=2, part_id=9, rot_mat=slope_rot, top_scale=0.52,
    )
    sc.add_beveled_box(
        (0.0, 12.4, 3.35), (4.4, 11.0, 1.0), 0.22,
        mat_id=3, part_id=10, rot_mat=slope_rot, top_scale=0.52,
    )
    # Crisp dark-steel beat-tempo graduation ticks across scale face
    for ti, ty in enumerate((8.4, 10.6, 12.8, 15.0, 17.0)):
        tz = 3.85 - (ty - 8.4) * 0.19
        w_t = 1.6 - ti * 0.16
        sc.sculpt_capsule((-w_t, ty, tz), (w_t, ty, tz), 0.28, 0.28, mat_id=5, part_id=11)

    # Angled Swinging Golden Pendulum Rod + Weighted Magenta/Gold Trapezoidal Slider!
    p_bot = (0.0, 6.4, 4.45)
    p_top = (6.2, 20.6, 2.75)
    sc.sculpt_ellipsoid(p_bot, (1.25, 1.25, 1.10), 4, part_id=12)
    sc.sculpt_capsule(p_bot, p_top, 0.52, 0.44, mat_id=4, part_id=13)
    # Weighted trapezoidal tempo slider bob clamped partway up the swinging rod
    w_pos = (3.4, 14.2, 3.55)
    sc.add_beveled_box(
        w_pos, (3.2, 2.6, 1.9), 0.35, mat_id=8, part_id=14,
        rot_mat=rot_z(-24.0) @ rot_x(-10.0), top_scale=0.68,
    )
    sc.sculpt_ellipsoid(w_pos, (0.95, 0.95, 1.20), 4, part_id=15)

    # Tiny Floating Glowing Musical Eighth-Note Spark dancing beside the pendulum tip!
    sc.sculpt_ellipsoid((9.2, 18.8, 2.0), (1.45, 1.10, 1.05), 6, part_id=16, local_rot=rot_z(22.0))
    sc.sculpt_capsule((10.2, 19.0, 2.0), (10.2, 23.0, 2.0), 0.42, 0.40, mat_id=7, part_id=17)
    sc.add_spline_tube(
        [(10.2, 23.0, 2.0), (12.0, 22.0, 2.0), (12.4, 20.2, 2.0)],
        [0.48, 0.44, 0.26], None, mat_id=7, part_id=18, n_rings=7, n_sides=6,
    )
    sc.add_faceted_gem((7.4, 22.2, 2.2), (0.95, 0.95, 0.85), mat_gem=7, part_id=19, rot_mat=rot_x(90.0), n_sides=4)


# 7. acc_alchemist_stone (Ext #53)
def _build_acc_alchemist_stone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=blood_ruby, 2=crimson_core, 3=gold, 4=solar_gold, 5=brass, 6=gold_core
    cy = 12.2
    # Engraved Outer Golden Transmutation Ring
    sc.add_ring_torus(
        (0.0, cy, 0.0), 10.2, 1.22, mat_id=3, part_id=1, n_seg=30, n_sides=10, relief=RELIEF_FLUTED_ARMOR,
    )
    # Recessed inner brass alchemical circle
    sc.add_ring_torus(
        (0.0, cy, -0.35), 8.2, 0.58, mat_id=5, part_id=2, n_seg=26, n_sides=8,
    )
    # Subtle tilted secondary brass astrolabe arc for rich 3D volume in Band 1 side profile!
    sc.add_ring_torus(
        (0.0, cy, 0.0), 9.4, 0.52, mat_id=5, part_id=3, rot_mat=rot_y(42.0), n_seg=24, n_sides=6,
    )

    # Interlocking Sculpted Golden Alchemical Triangle inscribed inside the outer ring
    r_tri = 9.8
    tri_v = [
        (math.cos(math.radians(90.0 + k * 120.0)) * r_tri, cy + math.sin(math.radians(90.0 + k * 120.0)) * r_tri, 0.65)
        for k in range(3)
    ]
    for k in range(3):
        sc.sculpt_capsule(tri_v[k], tri_v[(k + 1) % 3], 0.82, 0.82, mat_id=4, part_id=4 + k)
        # Ornaments at triangle vertices
        sc.sculpt_ellipsoid(tri_v[k], (1.35, 1.35, 1.35), 4, part_id=7)

    # 6 Engraved cardinal & hexagram transmutation spire studs around outer ring
    for si in range(6):
        ang = math.radians(30.0 + si * 60.0)
        ca, sa = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism(
            (ca * 10.2, cy + sa * 10.2, 0.0), (ca, sa, 0.0),
            2.1, 0.95, mat_id=4 if si % 2 == 0 else 3, part_id=8, n_sides=4, tip_frac=0.72,
        )
    # Twin glowing gold_core top & bottom alchemical spark nodes
    sc.add_faceted_gem((0.0, cy + 10.2, 1.15), (1.05, 1.05, 0.95), mat_gem=6, part_id=9, rot_mat=rot_x(90.0), n_sides=6)
    sc.add_faceted_gem((0.0, cy - 10.2, 1.15), (1.05, 1.05, 0.95), mat_gem=6, part_id=10, rot_mat=rot_x(90.0), n_sides=6)

    # 4 Delicate golden claw prongs suspending the central Philosopher's Ruby
    for ang_d in (45.0, 135.0, 225.0, 315.0):
        a = math.radians(ang_d)
        sc.sculpt_capsule(
            (math.cos(a) * 7.8, cy + math.sin(a) * 7.8, 0.0),
            (math.cos(a) * 4.5, cy + math.sin(a) * 4.5, 0.6),
            0.55, 0.42, mat_id=3, part_id=11,
        )

    # Floating Brilliant-Cut Crimson Ruby Octagon Prism + glowing inner crimson_core heart!
    sc.add_faceted_gem(
        (0.0, cy - 0.2, 0.3), (4.8, 5.8, 4.2), mat_gem=1, part_id=12, rot_mat=rot_y(14.0), n_sides=8,
    )
    sc.add_faceted_gem(
        (0.0, cy - 0.2, 2.55), (2.4, 3.0, 2.1), mat_gem=2, part_id=13, rot_mat=rot_x(90.0), n_sides=8,
    )


def _post_alchemist_stone(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer, _bi: int = 0) -> None:
    _paint_part_glint(albedo, emissive, buf, 12, rgb=(255, 240, 244), emit=False, cross=False, upper_left=True)
    _paint_part_glint(albedo, emissive, buf, 13, rgb=(255, 255, 255), emit=True, cross=True, upper_left=False)


# 8. acc_reaper_lantern (Ext #54)
def _build_acc_reaper_lantern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=dark_steel, 2=reaper_cloak, 3=glass_ice, 4=soul_teal, 5=cyan_core, 6=silver
    # Heavy Gothic Octagonal Iron Base Plinth & 4 clawed iron feet
    for sx in (-1.0, 1.0):
        for sz in (-1.0, 1.0):
            sc.sculpt_capsule((sx * 4.8, 3.0, sz * 4.8), (sx * 5.8, 1.8, sz * 5.8), 0.95, 0.65, mat_id=1, part_id=1)
    sc.add_beveled_box((0.0, 3.6, 0.0), (10.6, 2.4, 10.6), 0.65, mat_id=1, part_id=2, relief=RELIEF_FLUTED_ARMOR, top_scale=0.80)
    sc.add_ring_torus((0.0, 5.1, 0.0), 4.8, 0.72, mat_id=2, part_id=3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)

    # Frosted pale glass rear-core columns & faceted edge mullions (leaving central windows crisp & clear for the soul flame!)
    for gi in range(4):
        ang = math.radians(45.0 + gi * 90.0)
        ca, sa = math.cos(ang), math.sin(ang)
        sc.add_spline_tube(
            [(ca * 3.8, 5.4, sa * 3.8), (ca * 4.5, 10.6, sa * 4.5), (ca * 4.2, 15.2, sa * 4.2)],
            [0.95, 1.15, 0.95], [0.55, 0.65, 0.55], mat_id=3, part_id=4, relief=RELIEF_GEL_CAUSTIC, n_rings=8, n_sides=6,
        )
    # Translucent pale glass top & bottom lens plates
    sc.sculpt_ellipsoid((0.0, 5.8, 0.0), (3.8, 0.85, 3.8), 3, part_id=5, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (4.0, 0.85, 4.0), 3, part_id=5, relief=RELIEF_GEL_CAUSTIC)

    # Blazing Sculpted Ghostly Soul-Wisp Flame inside the cage (`soul_teal` outer aura + proud `cyan_core` blazing flame!)
    sc.sculpt_ellipsoid((0.0, 8.6, -0.3), (3.1, 3.3, 2.6), 4, part_id=6, relief=RELIEF_GEL_CAUSTIC)
    sc.add_spline_tube(
        [(0.0, 7.6, -0.2), (-1.4, 10.6, 0.0), (1.2, 13.0, -0.4), (-0.4, 14.8, -0.2)],
        [2.7, 2.0, 1.15, 0.38], None, mat_id=4, part_id=7, relief=RELIEF_GEL_CAUSTIC, n_rings=10, n_sides=10,
    )
    # Intense glowing inner cyan_core soul flame visibly blazing through all 4 lantern windows!
    sc.sculpt_ellipsoid((0.0, 9.2, 0.8), (2.35, 2.85, 2.45), 5, part_id=8)
    sc.add_spline_tube(
        [(0.0, 9.0, 0.8), (-0.9, 11.8, 0.9), (0.8, 13.8, 0.7), (-0.2, 15.0, 0.5)],
        [1.75, 1.25, 0.75, 0.32], None, mat_id=5, part_id=9, n_rings=9, n_sides=8,
    )

    # 4 Gothic Wrought-Iron Corner Cage Ribs + Pointed Lancet Arches
    for gi in range(4):
        ang = math.radians(45.0 + gi * 90.0)
        ca, sa = math.cos(ang), math.sin(ang)
        sc.add_spline_tube(
            [(ca * 5.2, 4.8, sa * 5.2), (ca * 6.0, 10.4, sa * 6.0), (ca * 5.6, 15.8, sa * 5.6)],
            [0.88, 0.72, 0.88], None, mat_id=1, part_id=10 + gi, n_rings=9, n_sides=8,
        )
        # Gothic lancet window arch bar connecting adjacent corner pillars near top
        ang_n = math.radians(45.0 + ((gi + 1) % 4) * 90.0)
        ca2, sa2 = math.cos(ang_n), math.sin(ang_n)
        mid_a = 0.5 * (ang + ang_n)
        sc.add_spline_tube(
            [
                (ca * 5.6, 13.4, sa * 5.6),
                (math.cos(mid_a) * 5.1, 15.6, math.sin(mid_a) * 5.1),
                (ca2 * 5.6, 13.4, sa2 * 5.6),
            ],
            [0.58, 0.65, 0.58], None, mat_id=2, part_id=14, n_rings=7, n_sides=6,
        )

    # Pointed Spiked Gothic Pagoda Roof Cap (`y = 15.4 .. 21.4`)
    sc.add_lofted_shell(
        [(0.0, 15.4, 0.0), (0.0, 17.6, 0.0), (0.0, 21.2, 0.0)],
        lambda vt, th: (
            (7.4 * ((1.0 - vt) ** 1.32) + 0.95) * (1.0 + 0.14 * math.cos(th * 4.0 + math.pi)),
            (7.4 * ((1.0 - vt) ** 1.32) + 0.95) * (1.0 + 0.14 * math.cos(th * 4.0 + math.pi)),
        ),
        mat_id=1, part_id=15, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=16, cap_start=True, cap_end=True,
    )
    # 4 Dramatic upturned spiked gothic pagoda eaves horns
    for gi in range(4):
        ang = math.radians(45.0 + gi * 90.0)
        ca, sa = math.cos(ang), math.sin(ang)
        sc.add_spline_tube(
            [(ca * 6.2, 15.6, sa * 6.2), (ca * 7.8, 16.4, sa * 7.8), (ca * 8.6, 18.2, sa * 8.6)],
            [0.92, 0.62, 0.24], None, mat_id=1, part_id=16, n_rings=7, n_sides=6,
        )

    # Top Iron Finial Collar & Hanging Chain Ring
    sc.sculpt_ellipsoid((0.0, 21.2, 0.0), (1.45, 1.15, 1.45), 6, part_id=17)
    sc.add_ring_torus((0.0, 22.8, 0.0), 1.85, 0.55, mat_id=6, part_id=18, n_seg=18, n_sides=8)


# 9. acc_chrono_pocketwatch (Ext #55)
def _build_acc_chrono_pocketwatch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=gold, 2=brass, 3=parchment, 4=chrono_navy, 5=cyan_core, 6=chrono_teal, 7=solar_gold
    wx, wy = 2.0, 10.2
    # Chunky circular domed brass watch back-case
    sc.sculpt_ellipsoid((wx, wy, -0.8), (7.9, 7.9, 3.2), 2, part_id=1, relief=RELIEF_FLUTED_ARMOR)
    # Gleaming gold circular watch bezel ring
    sc.add_ring_torus((wx, wy, 0.4), 7.8, 1.28, mat_id=1, part_id=2, n_seg=28, n_sides=10, relief=RELIEF_FLUTED_ARMOR)

    # Crown Winder Stem, Fluted Knob & Top Pocketwatch Bow Loop
    sc.sculpt_capsule((wx, wy + 7.8, 0.2), (wx, wy + 10.1, 0.2), 1.05, 1.15, mat_id=2, part_id=3)
    sc.sculpt_ellipsoid((wx, wy + 10.4, 0.2), (1.75, 1.15, 1.55), 7, part_id=4)
    sc.add_ring_torus((wx, wy + 12.1, 0.2), 2.15, 0.54, mat_id=1, part_id=5, n_seg=20, n_sides=8)

    # Cream Parchment Watch Dial Face
    sc.sculpt_ellipsoid((wx, wy, 1.35), (6.6, 6.6, 1.25), 3, part_id=6)
    # Inner decorative gold chapter ring
    sc.add_ring_torus((wx, wy, 2.35), 5.9, 0.36, mat_id=1, part_id=7, n_seg=24, n_sides=6)

    # 12 Crisp Dark Clock-Face Hour Ticks around dial perimeter
    for hi in range(12):
        ang = math.radians(hi * 30.0)
        ca, sa = math.cos(ang), math.sin(ang)
        is_card = (hi % 3 == 0)
        r0 = 4.6 if is_card else 5.0
        r1 = 5.65
        sc.sculpt_capsule(
            (wx + ca * r0, wy + sa * r0, 2.48),
            (wx + ca * r1, wy + sa * r1, 2.48),
            0.34 if is_card else 0.26, 0.34 if is_card else 0.26,
            mat_id=4, part_id=8,
        )

    # Exposed Glowing Cyan_Core Miniature Clockwork Escapement Gear in lower-right open-heart dial cutout!
    gx, gy = wx + 2.2, wy - 2.0
    sc.sculpt_ellipsoid((gx, gy, 2.30), (2.5, 2.5, 0.65), 4, part_id=9)
    sc.add_toothed_gear_ring(
        (gx, gy, 2.68), r_inner=1.05, r_outer=1.95, thickness=0.68,
        n_teeth=8, n_spokes=4, mat_id=5, part_id=10, phase_rad=0.25, relief=RELIEF_NONE,
    )
    sc.sculpt_ellipsoid((gx, gy, 2.95), (0.72, 0.72, 0.65), 6, part_id=11)

    # Ornate Dark Chrono-Navy Clock Hands (pointing 10:12 cleanly above escapement)
    sc.sculpt_capsule((wx, wy, 2.95), (wx - 3.3, wy + 2.1, 2.95), 0.45, 0.28, mat_id=4, part_id=12)
    sc.sculpt_capsule((wx, wy, 3.05), (wx + 2.4, wy + 4.3, 3.05), 0.40, 0.24, mat_id=4, part_id=13)
    sc.sculpt_ellipsoid((wx, wy, 3.15), (0.85, 0.85, 0.68), 7, part_id=14)

    # Popped-Open Hinged Hunter-Case Lid angled dramatically to the upper-left!
    hx, hy, hz = wx - 7.5, wy + 3.0, 0.6
    sc.sculpt_capsule((hx - 0.3, hy - 1.2, hz), (hx + 0.5, hy + 1.2, hz), 0.85, 0.85, mat_id=2, part_id=15)
    lid_rot = rot_z(34.0) @ rot_y(-46.0)
    lid_c = (hx - 2.6, hy + 5.6, hz + 0.8)
    # Domed golden hunter lid shell + rim torus + recessed teal astrolabe inner medallion
    sc.sculpt_ellipsoid(lid_c, (6.4, 6.4, 1.55), 1, part_id=16, local_rot=lid_rot, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(lid_c, 6.3, 0.82, mat_id=7, part_id=17, rot_mat=lid_rot, n_seg=24, n_sides=8)
    inner_m = _pt_rot(lid_c, (0.0, 0.0, 1.05), lid_rot)
    sc.sculpt_ellipsoid(inner_m, (3.4, 3.4, 0.85), 6, part_id=18, local_rot=lid_rot)
    sc.add_faceted_gem(
        _pt_rot(lid_c, (0.0, 0.0, 1.55), lid_rot), (1.35, 1.35, 0.85),
        mat_gem=5, part_id=19, rot_mat=lid_rot @ rot_x(90.0), n_sides=6,
    )


# 10. acc_wings_starlight (Ext #56)
def _build_acc_wings_starlight(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=starlight_blue, 2=aether_cyan, 3=cyan_core, 4=gold, 5=paladin_ivory, 6=solar_gold
    # Golden Star-Gem Celestial Shoulder Harness connecting the tall angelic wing pair
    sc.add_spline_tube(
        [(-3.4, 15.8, 0.8), (0.0, 13.6, 1.6), (3.4, 15.8, 0.8)],
        [1.15, 1.45, 1.15], [0.85, 1.10, 0.85], mat_id=4, part_id=1, n_rings=10, n_sides=8,
    )
    sc.add_ring_torus((0.0, 13.8, 1.6), 2.55, 0.68, mat_id=6, part_id=2, n_seg=18, n_sides=8)
    sc.add_faceted_gem((0.0, 13.8, 2.15), (2.15, 2.65, 1.95), mat_gem=3, part_id=3, rot_mat=rot_x(90.0), n_sides=8)
    # Golden starlight rays crowning the harness medallion
    for ang_d in (0.0, 90.0, 180.0, 270.0):
        a = math.radians(ang_d)
        sc.add_crystal_prism(
            (math.cos(a) * 2.4, 13.8 + math.sin(a) * 2.4, 1.6),
            (math.cos(a), math.sin(a), 0.0),
            2.0, 0.72, mat_id=6, part_id=4, n_sides=4, tip_frac=0.72,
        )

    # Symmetric Pair of Tall, Sweeping Celestial Starlight Angel Wings (`X in [-14..+14], Y in [2.5..23.8]`)
    for idx, side in enumerate((-1.0, 1.0)):
        pb = 6 + idx * 18
        # Sculpted tall arched wing via `add_feathered_wing` with compact majestic span (`X in [-15..+15]`)!
        sc.add_feathered_wing(
            root=(side * 2.0, 14.8, 0.2),
            shoulder=(side * 5.2, 22.8, -0.4),
            tip=(side * 8.6, 20.4, -1.6),
            side=side,
            mat_covert=1,      # starlight_blue coverts
            mat_primary=2,     # aether_cyan mid primaries
            mat_tip=3,         # glowing cyan_core outer tips!
            part_base=pb,
            spread=0.80,
            flap_z=-0.8,
            n_feathers=7,
            feather_len=14.0,
            feather_width=2.15,
            down_vec=(-side * 0.18, -1.0, -0.14),
        )
        # Additional long graceful inner-trailing angelic flight feathers filling lower silhouette (`y = 2.6 .. 14.0`)!
        trailing_f = [
            ((side * 3.0, 13.6, -0.2), (side * 4.6, 8.2, 0.4), (side * 3.6, 3.0, -0.8), 2),
            ((side * 5.2, 15.2, -0.3), (side * 7.4, 9.4, 0.2), (side * 7.0, 3.4, -1.0), 3),
            ((side * 7.6, 16.8, -0.8), (side * 10.2, 11.0, -0.5), (side * 10.6, 5.2, -1.6), 2),
        ]
        for fi, (p0, pm, pt, fm) in enumerate(trailing_f):
            _add_leaf_blade(sc, p0, pm, pt, width=2.05, mat_id=fm, part_id=pb + 10 + fi, normal_hint=(0.0, 0.15, 0.98))

        # Gleaming gold & paladin_ivory celestial leading-edge arch crest crowning each wing shoulder!
        sc.add_spline_tube(
            [(side * 2.2, 15.6, 1.0), (side * 5.4, 23.4, 0.2), (side * 9.0, 21.2, -1.0)],
            [1.25, 1.40, 0.58], [0.90, 1.00, 0.45],
            mat_id=4, part_id=pb + 14, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8,
        )
        # Ivory upper covert plumes tucked crisply under the golden arch
        for ki, (kx, ky, tx, ty) in enumerate(((3.8, 18.8, 4.8, 12.2), (6.2, 21.4, 8.2, 14.2))):
            _add_leaf_blade(
                sc,
                (side * kx, ky, 1.2),
                (side * (0.5 * (kx + tx)), 0.5 * (ky + ty) + 0.4, 1.6),
                (side * tx, ty, 0.6),
                width=1.85, mat_id=5, part_id=pb + 15 + ki,
                normal_hint=(0.0, 0.15, 0.98),
            )


# 11. acc_wings_architect (Ext #57)
def _build_acc_wings_architect(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=obsidian, 2=solar_gold, 3=aether_violet, 4=gold_core, 5=cyan_core, 6=void_purple, 7=gold
    cy = 12.8
    # Central Cosmic Architect Astrolabe Core Harness
    sc.add_ring_torus((0.0, cy, 0.8), 2.8, 0.72, mat_id=2, part_id=1, n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, cy, 0.2), 3.6, 0.55, mat_id=1, part_id=2, rot_mat=rot_y(36.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, cy, 1.5), (2.15, 2.75, 1.95), mat_gem=4, part_id=3, rot_mat=rot_x(90.0), n_sides=8)
    # Celestial top & bottom golden halo crown needles on harness
    sc.add_crystal_prism((0.0, cy + 2.8, 0.8), (0.0, 1.0, 0.0), 3.6, 0.90, mat_id=2, part_id=4, n_sides=4, tip_frac=0.72)
    sc.add_crystal_prism((0.0, cy - 2.8, 0.8), (0.0, -1.0, 0.0), 3.4, 0.85, mat_id=1, part_id=5, n_sides=4, tip_frac=0.72)

    # Symmetric Dual-Tier Cosmic Architect Seraphim-Prismatic Wings (`X in [-14.5 .. +14.5]`)
    for idx, side in enumerate((-1.0, 1.0)):
        pb = 8 + idx * 16
        # Tier 1 Upper Ornate Solar-Gold & Obsidian Celestial Wing Frame Spar
        u_pts = [
            (side * 2.2, cy + 1.2, 0.4),
            (side * 6.0, cy + 9.0, -0.3),
            (side * 11.4, cy + 10.6, -1.6),
        ]
        sc.add_spline_tube(
            u_pts, [1.40, 1.50, 0.65], [1.05, 1.15, 0.50],
            mat_id=2, part_id=pb, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8,
        )
        # Obsidian armored socket joints along upper wing arch
        sc.sculpt_ellipsoid((side * 6.0, cy + 9.0, -0.1), (1.80, 1.60, 1.50), 1, part_id=pb + 1, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_ellipsoid((side * 2.8, cy + 1.8, 0.6), (1.50, 1.40, 1.35), 1, part_id=pb + 2)

        # 5 Dramatic Fanned Prismatic Crystal-Blade Pinions radiating from Upper Celestial Arch!
        upper_pinions = [
            ((side * 3.2, cy + 3.2, 0.1), (side * 0.22, -0.95, -0.14), 8.2, 1.40, 3),  # aether_violet
            ((side * 4.8, cy + 6.8, -0.2), (side * 0.36, -0.91, -0.18), 10.8, 1.60, 5), # glowing cyan_core
            ((side * 6.8, cy + 9.0, -0.5), (side * 0.48, -0.85, -0.20), 12.2, 1.70, 3), # aether_violet
            ((side * 9.0, cy + 9.8, -1.0), (side * 0.50, -0.84, -0.22), 11.2, 1.55, 4), # glowing gold_core
            ((side * 11.0, cy + 10.4, -1.5), (side * 0.44, -0.86, -0.24), 8.8, 1.30, 5), # glowing cyan_core
        ]
        for pi, (b_pt, d_vec, p_len, p_rad, p_mat) in enumerate(upper_pinions):
            sc.add_crystal_prism(
                b_pt, d_vec, p_len, p_rad,
                mat_id=p_mat, part_id=pb + 3 + pi, n_sides=6, tip_frac=0.45, taper=0.72,
            )
            # Obsidian/gold crystal socket collar at each pinion root
            sc.sculpt_ellipsoid(b_pt, (1.18, 1.18, 1.12), 1 if pi % 2 == 0 else 7, part_id=pb + 8)

        # Tier 2 Lower Seraphim Swept Feather-Crystal Sub-Wings (iconic double-wing Tier-2 silhouette!)
        l_pts = [
            (side * 2.2, cy - 1.4, -0.2),
            (side * 6.0, cy - 3.6, -1.2),
            (side * 9.8, cy - 6.8, -2.2),
        ]
        sc.add_spline_tube(
            l_pts, [1.10, 0.95, 0.44], [0.85, 0.72, 0.36],
            mat_id=1, part_id=pb + 9, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=8,
        )
        lower_plumes = [
            ((side * 3.6, cy - 2.2, -0.5), (side * 4.6, cy - 6.8, -0.6), (side * 4.0, cy - 10.4, -1.4), 6),
            ((side * 6.0, cy - 3.6, -1.1), (side * 7.6, cy - 7.6, -1.3), (side * 7.8, cy - 10.8, -2.0), 3),
            ((side * 8.4, cy - 5.6, -1.8), (side * 10.4, cy - 8.2, -2.0), (side * 11.4, cy - 10.4, -2.6), 4),
        ]
        for li, (p0, pm, pt, lm) in enumerate(lower_plumes):
            _add_leaf_blade(sc, p0, pm, pt, width=1.75, mat_id=lm, part_id=pb + 10 + li, normal_hint=(0.0, 0.1, 0.99))


# 12. item_crystal_heart (Ext #58)
def _build_item_crystal_heart(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=blood_ruby, 2=crimson_core, 3=gold, 4=solar_gold, 5=sakura_pink
    cy = 12.0
    # Brilliant-cut 3D faceted ruby Crystal Heart body
    _add_faceted_heart_mesh(sc, (0.0, cy, 0.0), rx=9.4, ry=9.8, rz=4.8, mat_id=1, part_id=1, n_seg=24)

    # Glowing crimson_core inner faceted heart jewel proud on front & back tables
    _add_faceted_heart_mesh(sc, (0.0, cy + 0.3, 2.55), rx=4.4, ry=4.6, rz=2.6, mat_id=2, part_id=2, n_seg=18)
    _add_faceted_heart_mesh(sc, (0.0, cy + 0.3, -2.55), rx=4.0, ry=4.2, rz=2.4, mat_id=2, part_id=2, n_seg=18)

    # Sparkling sakura_pink upper-left crystal highlight facet ridge
    sc.add_faceted_gem((-4.2, cy + 5.2, 2.8), (1.75, 1.55, 1.45), mat_gem=5, part_id=3, rot_mat=rot_z(24.0), n_sides=6)

    # Delicate Golden Filigree Ribbon spiraling gracefully around the Crystal Heart!
    ribbon_front = [
        (-8.8, cy - 1.2, 0.6),
        (-4.8, cy - 4.4, 4.4),
        (1.6, cy - 2.0, 5.2),
        (6.8, cy + 2.8, 3.8),
        (9.4, cy + 5.6, 0.4),
    ]
    sc.add_spline_tube(
        ribbon_front, [0.58, 0.85, 0.92, 0.80, 0.55], [0.42, 0.58, 0.62, 0.55, 0.40],
        mat_id=3, part_id=4, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=8,
    )
    ribbon_back = [
        (9.4, cy + 5.6, 0.4),
        (5.4, cy + 6.4, -3.8),
        (-1.2, cy + 3.2, -4.8),
        (-7.4, cy + 0.8, -3.4),
        (-8.8, cy - 1.2, 0.6),
    ]
    sc.add_spline_tube(
        ribbon_back, [0.55, 0.78, 0.84, 0.72, 0.58], [0.40, 0.54, 0.58, 0.50, 0.42],
        mat_id=3, part_id=5, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8,
    )
    # Ornate solar_gold crown filigree curl nestled in the upper heart cleft
    sc.add_spline_tube(
        [(-2.4, cy + 6.2, 2.6), (0.0, cy + 7.4, 3.0), (2.4, cy + 6.2, 2.6)],
        [0.48, 0.72, 0.48], None, mat_id=4, part_id=6, n_rings=9, n_sides=6,
    )
    sc.add_faceted_gem((0.0, cy + 8.6, 2.0), (1.35, 1.85, 1.35), mat_gem=4, part_id=7, n_sides=6)


def _post_crystal_heart(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer, _bi: int = 0) -> None:
    _paint_part_glint(albedo, emissive, buf, 3, rgb=(255, 255, 255), emit=False, cross=True, upper_left=True)
    _paint_part_glint(albedo, emissive, buf, 2, rgb=(255, 240, 244), emit=True, cross=False, upper_left=False)


# 13. item_worldtree_fruit (Ext #59)
def _build_item_worldtree_fruit(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=solar_gold, 2=gold, 3=emerald, 4=forest_leaf, 5=oak_wood, 6=gold_core, 7=lime_core
    # Lush Plump Yggdrasil Golden-Emerald Peach/Apple Silhouette (`y = 2.6 .. 17.6`)
    def _fruit_r(vt: float, th: float) -> tuple[float, float]:
        # Full plump golden peach contour with gentle 5-lobed organic fruit ribbing & dimpled crown
        env = math.sin((vt ** 0.82) * math.pi * 0.96)
        rib = 1.0 + 0.055 * math.cos(th * 5.0)
        # Slightly fuller cheeks around vt=0.55, delicate tapered point at bottom vt=0.05
        r_x = (1.6 + 6.8 * env) * rib
        r_z = (1.5 + 6.4 * env) * rib
        return r_x, r_z

    sc.add_lofted_shell(
        [(0.0, 2.6, 0.0), (0.0, 10.0, 0.0), (0.0, 17.4, 0.0)],
        _fruit_r, mat_id=1, part_id=1, relief=RELIEF_GEL_CAUSTIC,
        n_rings=16, n_sides=24, cap_start=True, cap_end=True,
    )

    # Sculpted Emerald Botanical Calyx Sepal Petals cradling the fruit base & blush cheeks
    for si in range(5):
        ang = math.radians(18.0 + si * 72.0)
        ca, sa = math.cos(ang), math.sin(ang)
        p0 = (ca * 2.2, 3.0, sa * 2.2)
        pm = (ca * 7.8, 6.2, sa * 7.4)
        pt = (ca * 8.3, 10.6, sa * 7.8)
        _add_leaf_blade(
            sc, p0, pm, pt, width=2.25, mat_id=3, part_id=2 + (si % 3),
            normal_hint=(ca, 0.12, sa), relief=RELIEF_FEATHER_BARBS,
        )

    # Luminous Gold-Core Yggdrasil Life-Rune Emblem inlaid on front golden cheek
    sc.add_faceted_gem((0.0, 10.8, 7.6), (2.15, 2.85, 1.35), mat_gem=6, part_id=5, rot_mat=rot_x(90.0), n_sides=4)
    sc.add_ring_torus((0.0, 10.8, 7.6), 2.55, 0.42, mat_id=2, part_id=6, n_seg=18, n_sides=6)

    # Curved Woody Stem rising from top crown dimple
    sc.add_spline_tube(
        [(0.0, 16.4, 0.0), (0.6, 19.8, 0.3), (2.0, 22.8, -0.2)],
        [1.15, 0.92, 0.65], None, mat_id=5, part_id=7, relief=RELIEF_BARK, n_rings=10, n_sides=8,
    )
    # Twin Sculpted Veined Emerald & Forest Leaves unfurling left and right from stem!
    _add_leaf_blade(
        sc, (0.2, 18.6, 0.4), (-5.2, 21.8, 1.8), (-10.2, 19.6, 0.6),
        width=2.85, mat_id=3, part_id=8, normal_hint=(-0.15, 0.55, 0.82),
    )
    _add_leaf_blade(
        sc, (1.0, 19.6, 0.2), (5.8, 22.6, 1.6), (10.4, 20.4, 0.2),
        width=2.55, mat_id=4, part_id=9, normal_hint=(0.15, 0.55, 0.82),
    )

    # Subtle Glowing Life-Rune Aura Ring & orbiting lime_core life motes!
    aura_rot = rot_z(-15.0) @ rot_x(72.0)
    sc.add_ring_torus((0.0, 10.4, 0.0), 11.4, 0.44, mat_id=7, part_id=10, rot_mat=aura_rot, n_seg=28, n_sides=6)
    for mi in range(4):
        a = math.radians(25.0 + mi * 90.0)
        mp = _pt_rot((0.0, 10.4, 0.0), (math.cos(a) * 11.4, math.sin(a) * 11.4, 0.0), aura_rot)
        sc.add_faceted_gem(mp, (0.95, 1.15, 0.95), mat_gem=6 if mi % 2 == 0 else 7, part_id=11 + mi, n_sides=6)


# 14. item_elixir_fury (Ext #60)
def _build_item_elixir_fury(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=potion_crimson, 2=flame_core, 3=glass_ice, 4=bronze, 5=gold, 6=obsidian, 7=flame_orange
    # Sculpted Gourd Dragon-Flask Vessel with glowing molten crimson liquid
    _add_sculpted_flask_vessel(
        sc, base_pos=(0.0, 1.8, 0.0), height=18.2, body_rx=7.5, neck_rx=2.55,
        liquid_fill=0.80, mat_glass=3, mat_liquid=1, mat_rim=4, part_base=1, shape="gourd", n_sides=18,
    )

    # Blazing Molten Flame-Core Inner Fury Heart & Rising Magma Bubbles gleaming proudly on the belly!
    sc.add_faceted_gem((0.0, 6.8, 7.1), (2.45, 3.05, 1.65), mat_gem=2, part_id=5, rot_mat=rot_x(90.0), n_sides=6)
    sc.add_faceted_gem((0.0, 6.8, -6.9), (2.25, 2.85, 1.55), mat_gem=2, part_id=5, rot_mat=rot_x(90.0), n_sides=6)
    sc.sculpt_ellipsoid((-3.4, 8.8, 6.2), (1.15, 1.15, 1.05), 2, part_id=6)
    sc.sculpt_ellipsoid((3.2, 9.6, 5.8), (1.05, 1.05, 0.95), 2, part_id=7)

    # Cinched Golden Dragon-Scale Waist Belt around the gourd pinch
    sc.add_ring_torus((0.0, 10.8, 0.0), 5.6, 0.78, mat_id=5, part_id=8, rot_mat=rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_SCALES)
    # Front fierce dragon-fang buckle clasp on waist belt
    sc.add_crystal_prism((0.0, 10.8, 6.0), (0.0, -1.0, 0.25), 2.5, 1.15, mat_id=5, part_id=9, n_sides=4, tip_frac=0.72)

    # Spiked Bronze-Gold Dragon Horn Collar around Neck (`y = 16.4 .. 22.8`)
    sc.add_ring_torus((0.0, 16.8, 0.0), 3.4, 0.95, mat_id=4, part_id=10, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    for side in (-1.0, 1.0):
        # Sweeping curved dragon horn rising from collar
        sc.add_spline_tube(
            [(side * 3.0, 16.6, 0.2), (side * 7.6, 18.6, 0.8), (side * 9.0, 23.0, 0.2)],
            [1.45, 1.02, 0.30], None, mat_id=4, part_id=11 if side < 0 else 12,
            relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=8,
        )
        # Sharp gold collar shoulder spike underneath horn
        sc.add_crystal_prism(
            (side * 3.8, 15.8, 1.0), (side * 0.85, -0.45, 0.25),
            3.2, 0.85, mat_id=5, part_id=13, n_sides=4, tip_frac=0.75,
        )
        # Gleaming gold horn band ring
        sc.add_ring_torus(
            (side * 5.8, 17.8, 0.6), 1.20, 0.38, mat_id=5, part_id=14,
            rot_mat=rot_z(side * 35.0) @ rot_y(90.0), n_seg=14, n_sides=6,
        )

    # Obsidian & Gold Stopper + Roaring Flame-Crest Finial (`y = 18.0 .. 24.2`)
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 19.8, 0.0), 2.0, 2.45, mat_id=6, part_id=15, flat_caps=True)
    # Sculpted 3-tongue fiery stopper crest with proud glowing inner ember core
    sc.add_spline_tube(
        [(0.0, 19.6, -0.3), (-0.8, 21.8, -0.1), (0.4, 24.2, -0.2)],
        [2.10, 1.38, 0.30], None, mat_id=7, part_id=16, n_rings=8, n_sides=8,
    )
    sc.add_spline_tube(
        [(0.0, 19.8, 1.0), (0.2, 21.8, 1.0), (-0.1, 23.5, 0.6)],
        [1.35, 0.95, 0.32], None, mat_id=2, part_id=17, n_rings=7, n_sides=8,
    )
    for sx in (-1.0, 1.0):
        sc.add_spline_tube(
            [(sx * 1.1, 19.6, 0.0), (sx * 2.5, 21.4, 0.2), (sx * 2.1, 23.0, 0.0)],
            [0.98, 0.65, 0.22], None, mat_id=7, part_id=18, n_rings=6, n_sides=6,
        )


# 15. item_elixir_ironskin (Ext #61)
def _build_item_elixir_ironskin(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=acid_amber, 2=gold_core, 3=glass_ice, 4=dark_steel, 5=iron, 6=brass, 7=leather_dark
    # Armored Hexagonal Erlenmeyer Dwarf-Flask Vessel
    _add_sculpted_flask_vessel(
        sc, base_pos=(0.0, 1.8, 0.0), height=17.4, body_rx=8.2, neck_rx=2.7,
        liquid_fill=0.78, mat_glass=3, mat_liquid=1, mat_rim=4, part_base=1,
        shape="hex_erlenmeyer", n_sides=6,
    )

    # Glowing Liquid Amber-Gold Core Facets & Molten Alchemy Bubbles gleaming between dark-steel cage straps!
    sc.add_faceted_gem((-2.6, 7.8, 6.2), (1.75, 2.35, 1.35), mat_gem=2, part_id=5, rot_mat=rot_x(90.0), n_sides=6)
    sc.add_faceted_gem((2.6, 8.6, 5.8), (1.55, 2.05, 1.25), mat_gem=2, part_id=6, rot_mat=rot_x(90.0), n_sides=6)
    sc.sculpt_ellipsoid((0.0, 10.4, 5.4), (1.25, 1.15, 1.05), 2, part_id=7)

    # Riveted Dark-Steel Armored Cage Straps wrapping all 6 hexagonal corners (sleek so amber liquid pops!)
    sc.add_ring_torus((0.0, 12.2, 0.0), 4.7, 0.62, mat_id=4, part_id=8, rot_mat=rot_x(90.0), n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 6.2, 0.0), 6.9, 0.58, mat_id=4, part_id=9, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)
    for ci in range(6):
        ang = ci * (math.tau / 6.0)
        ca, sa = math.cos(ang), math.sin(ang)
        sc.add_spline_tube(
            [
                (ca * 8.2, 2.6, sa * 8.2),
                (ca * 6.5, 7.6, sa * 6.5),
                (ca * 4.6, 12.6, sa * 4.6),
                (ca * 3.1, 16.8, sa * 3.1),
            ],
            [0.64, 0.58, 0.56, 0.56], None, mat_id=4, part_id=10 + (ci % 3), n_rings=10, n_sides=6,
        )
        # Gleaming brass & iron rivets along cage ribs
        sc.sculpt_ellipsoid((ca * 7.1, 6.2, sa * 7.1), (0.64, 0.64, 0.64), 6, part_id=13)
        sc.sculpt_ellipsoid((ca * 4.9, 12.2, sa * 4.9), (0.58, 0.58, 0.58), 5, part_id=14)

    # Mini Dwarven Armored Escutcheon Plate riveted on lower front waist strap
    sc.add_beveled_box((0.0, 5.6, 7.0), (3.1, 2.9, 1.15), 0.32, mat_id=5, part_id=15, relief=RELIEF_FLUTED_ARMOR, top_scale=0.84)
    sc.sculpt_ellipsoid((0.0, 5.6, 7.6), (0.88, 0.88, 0.62), 6, part_id=16)

    # Cork Seal & Hammered Iron Anvil-Cap Stopper (`y = 17.4 .. 23.6`)!
    sc.sculpt_capsule((0.0, 17.0, 0.0), (0.0, 19.2, 0.0), 2.15, 2.35, mat_id=7, part_id=17, flat_caps=True, relief=RELIEF_BARK)
    # Forged Iron Miniature Blacksmith Anvil crowning the stopper!
    sc.add_beveled_box((0.0, 19.8, 0.0), (5.6, 1.4, 3.6), 0.32, mat_id=4, part_id=18, top_scale=0.72)
    sc.add_beveled_box((0.0, 21.0, 0.0), (3.6, 1.5, 2.6), 0.28, mat_id=4, part_id=19)
    # Broad flat top anvil face + left tapered horn + right heel
    sc.add_beveled_box((0.4, 22.4, 0.0), (6.6, 1.85, 3.8), 0.35, mat_id=5, part_id=20, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-2.4, 22.4, 0.0), (-6.2, 22.8, 0.0), 1.15, 0.32, mat_id=5, part_id=21)


# 16. item_essence_nature (Ext #62)
def _build_item_essence_nature(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=emerald, 2=lime_core, 3=forest_leaf, 4=jade, 5=gold_core, 6=gold
    cy = 12.0
    # Floating Faceted Verdant Life-Seed Crystal Core
    sc.add_faceted_gem((0.0, cy, 0.0), (4.6, 6.8, 4.4), mat_gem=1, part_id=1, rot_mat=rot_y(16.0), n_sides=6)
    # Luminous Glowing Lime-Core Inner Life-Seed Prism peeking through crystal facets
    sc.add_faceted_gem((0.0, cy + 0.2, 2.2), (2.4, 3.7, 2.3), mat_gem=2, part_id=2, rot_mat=rot_x(90.0), n_sides=6)
    sc.add_faceted_gem((0.0, cy + 0.2, -2.2), (2.1, 3.4, 2.0), mat_gem=2, part_id=2, rot_mat=rot_x(90.0), n_sides=6)
    # Delicate jade crystalline spire accents top & bottom
    sc.add_crystal_prism((0.0, cy + 5.6, 0.0), (0.0, 1.0, 0.0), 3.8, 1.35, mat_id=4, part_id=3, n_sides=6, tip_frac=0.65)
    sc.add_crystal_prism((0.0, cy - 5.6, 0.0), (0.0, -1.0, 0.0), 3.6, 1.25, mat_id=4, part_id=4, n_sides=6, tip_frac=0.65)

    # 3 Sculpted Curling Orbiting Forest Leaves spiraling gracefully around the crystal in true 3D!
    for li in range(3):
        base_ang = math.radians(15.0 + li * 120.0)
        r_orb = 8.4
        # Helical curling vine stem sweeping 105 degrees upward around crystal
        vine_pts = []
        for k in range(6):
            t = k / 5.0
            a = base_ang + t * math.radians(105.0)
            y_v = cy - 6.6 + li * 2.2 + t * 9.8
            r_v = r_orb * (0.85 + 0.22 * math.sin(t * math.pi))
            vine_pts.append((math.cos(a) * r_v, y_v, math.sin(a) * r_v))
        sc.add_spline_tube(
            vine_pts, [0.42, 0.65, 0.72, 0.62, 0.45, 0.28], None,
            mat_id=3, part_id=5 + li, n_rings=10, n_sides=6,
        )
        # Sculpted curved veined botanical leaf blade unfurling off the outer crest of each swirl
        p_l0 = vine_pts[2]
        a_mid = base_ang + math.radians(68.0)
        a_tip = base_ang + math.radians(118.0)
        p_lm = (math.cos(a_mid) * (r_orb + 2.4), vine_pts[3][1] + 0.8, math.sin(a_mid) * (r_orb + 2.4))
        p_lt = (math.cos(a_tip) * (r_orb + 1.2), vine_pts[5][1] + 2.4, math.sin(a_tip) * (r_orb + 1.2))
        _add_leaf_blade(
            sc, p_l0, p_lm, p_lt, width=2.85,
            mat_id=3 if li != 1 else 1, part_id=8 + li,
            normal_hint=(math.cos(a_mid), 0.35, math.sin(a_mid)),
        )

    # Orbiting Golden Pollen Droplets & Glowing Life Sparks!
    pollen = [
        (-8.8, cy + 5.8, 3.2, 5),
        (9.2, cy + 4.4, 2.8, 5),
        (-7.4, cy - 6.2, 4.0, 6),
        (7.8, cy - 5.4, -3.2, 5),
        (1.6, cy + 9.4, 3.4, 5),
        (-2.2, cy - 8.6, 2.8, 2),
    ]
    for pi, (px, py, pz, pm) in enumerate(pollen):
        sc.sculpt_ellipsoid((px, py, pz), (1.05, 1.25, 1.05), pm, part_id=11 + pi)


# 17. item_gear_chrono (Ext #63)
def _build_item_gear_chrono(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=gold, 2=brass, 3=bronze, 4=chrono_teal, 5=cyan_core, 6=chrono_navy
    cy = 12.2
    R_main = rot_y(-12.0)

    # Outer Precision 12-Tooth Gold Gear Wheel with 6 radial spokes
    sc.add_toothed_gear_ring(
        (0.0, cy, 0.0), r_inner=7.2, r_outer=9.5, thickness=2.1,
        n_teeth=12, n_spokes=6, mat_id=1, part_id=1, rot_mat=R_main,
        phase_rad=0.12, relief=RELIEF_FLUTED_ARMOR,
    )
    # Concentric Inner Offset Brass Escapement Gear Ring (8 crisp teeth + 4 offset spokes)
    sc.add_toothed_gear_ring(
        (0.0, cy, 0.55), r_inner=4.4, r_outer=6.1, thickness=1.55,
        n_teeth=8, n_spokes=4, mat_id=2, part_id=2, rot_mat=R_main,
        phase_rad=0.45, relief=RELIEF_FLUTED_ARMOR,
    )
    # Astrolabe Meridian Bronze Arc sweeping at 55 deg for rich 3D silhouette in Band 1 side view!
    sc.add_ring_torus(
        (0.0, cy, 0.0), 8.5, 0.62, mat_id=3, part_id=3,
        rot_mat=R_main @ rot_y(58.0), n_seg=24, n_sides=8,
    )
    # Dark chrono_navy & brass precision hub collar + 6 micro-rivets
    sc.add_ring_torus((0.0, cy, 0.6), 4.0, 0.88, mat_id=6, part_id=4, rot_mat=R_main, n_seg=22, n_sides=8)
    for ri in range(6):
        a = ri * (math.tau / 6.0)
        rp = _pt_rot((0.0, cy, 0.0), (math.cos(a) * 8.3, math.sin(a) * 8.3, 1.15), R_main)
        sc.sculpt_ellipsoid(rp, (0.72, 0.72, 0.72), 3, part_id=5)

    # Blazing Chrono-Teal + Cyan-Core Temporal Crystal Hub Centerpiece!
    sc.add_faceted_gem(
        (0.0, cy, 0.6), (3.55, 2.55, 3.55), mat_gem=4, part_id=6,
        rot_mat=R_main @ rot_x(90.0), n_sides=8,
    )
    sc.add_faceted_gem(
        (0.0, cy, 2.15), (2.05, 2.25, 2.05), mat_gem=5, part_id=7,
        rot_mat=R_main @ rot_x(90.0), n_sides=6,
    )
    sc.add_faceted_gem(
        (0.0, cy, -1.55), (1.95, 2.15, 1.95), mat_gem=5, part_id=7,
        rot_mat=R_main @ rot_x(90.0), n_sides=6,
    )


def _post_gear_chrono(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer, _bi: int = 0) -> None:
    _paint_part_glint(albedo, emissive, buf, 7, rgb=(255, 255, 255), emit=True, cross=True, upper_left=False)


# 18. item_soul_ectoplasm (Ext #64)
def _build_item_soul_ectoplasm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=soul_teal, 2=aether_cyan, 3=cyan_core, 4=reaper_cloak, 5=chrono_navy
    # Plump Spectral Spirit Head Orb (smooth sculpted volume with caustic ectoplasm sheen)
    sc.sculpt_ellipsoid((0.0, 9.8, 0.2), (6.2, 6.0, 5.6), 1, part_id=1, relief=RELIEF_GEL_CAUSTIC)
    # Lower tapering ghostly ectoplasm tail curling playfully downward-left
    sc.add_spline_tube(
        [(0.0, 7.6, 0.0), (-1.4, 4.4, 0.6), (1.6, 2.4, -0.4)],
        [4.6, 2.6, 0.55], None, mat_id=1, part_id=2, relief=RELIEF_GEL_CAUSTIC, n_rings=10, n_sides=12,
    )

    # Main Fluid S-Curved Rising Spirit Flame Vortex tapering upward into curling ghost wisp!
    sc.add_spline_tube(
        [
            (0.0, 11.4, 0.0),
            (-2.6, 15.8, 0.8),
            (2.2, 19.8, -0.4),
            (-1.0, 23.4, 0.2),
        ],
        [4.8, 3.2, 1.65, 0.35], None, mat_id=2, part_id=3, relief=RELIEF_GEL_CAUSTIC, n_rings=14, n_sides=12,
    )
    # Blazing Luminous Cyan-Core Inner Spirit Flame Filament spiraling visibly up through the front of the vortex!
    sc.sculpt_ellipsoid((0.0, 11.4, 3.8), (2.25, 2.35, 2.15), 3, part_id=4)
    sc.add_spline_tube(
        [
            (0.0, 12.4, 3.2),
            (-2.0, 15.8, 2.8),
            (1.8, 19.6, 1.6),
            (-0.6, 22.8, 0.8),
        ],
        [2.05, 1.55, 0.95, 0.32], None, mat_id=3, part_id=5, n_rings=12, n_sides=10,
    )

    # Twin Curling Flanking Ghost Wisp Tendrils swirling dynamically around left & right
    sc.add_spline_tube(
        [(-5.4, 7.8, 0.8), (-9.2, 11.4, 1.6), (-8.4, 16.4, 0.2), (-5.8, 19.0, -0.8)],
        [1.55, 1.25, 0.78, 0.26], None, mat_id=2, part_id=6, relief=RELIEF_GEL_CAUSTIC, n_rings=10, n_sides=8,
    )
    sc.add_spline_tube(
        [(5.4, 7.4, -0.4), (9.4, 10.8, 1.0), (8.8, 15.8, 1.4), (6.0, 18.6, 0.4)],
        [1.45, 1.18, 0.72, 0.26], None, mat_id=1, part_id=7, relief=RELIEF_GEL_CAUSTIC, n_rings=10, n_sides=8,
    )
    # Detached floating ectoplasm spirit droplets
    sc.sculpt_ellipsoid((-8.6, 19.6, 1.4), (1.05, 1.25, 1.05), 3, part_id=8)
    sc.sculpt_ellipsoid((8.4, 19.8, 1.2), (0.95, 1.15, 0.95), 3, part_id=9)

    # Subtle Haunting Dark Spirit Eyes nestled cleanly on the glowing ectoplasm face
    for ei, sx in enumerate((-1.0, 1.0)):
        sc.sculpt_ellipsoid(
            (sx * 2.15, 10.2, 5.15), (1.15, 1.55, 0.85), 5, part_id=10 + ei, local_rot=rot_z(sx * 14.0),
        )
    # Subtle haunting spirit mouth wisp
    sc.sculpt_ellipsoid((0.0, 7.6, 5.15), (1.05, 1.35, 0.72), 4, part_id=12)


# 19. item_shard_solar (Ext #65)
def _build_item_shard_solar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=solar_gold, 2=flame_orange, 3=flame_core, 4=obsidian, 5=gold_core, 6=crimson_metal
    # Scorched Volcanic Obsidian & Magma-Veined Base Matrix
    sc.add_beveled_box(
        (0.0, 4.4, 0.0), (10.8, 4.2, 8.6), 1.15, mat_id=4, part_id=1,
        rot_mat=rot_y(18.0), relief=RELIEF_VORONOI_BASALT, top_scale=0.82,
    )
    sc.sculpt_ellipsoid((0.0, 5.2, 1.6), (4.6, 2.4, 3.6), 6, part_id=2, relief=RELIEF_VORONOI_BASALT)

    # Dramatic 7-Spire Jagged Solar Corona Crystal Cluster (central blazing flame_core spire + solar_gold flares!)
    spires = [
        ((0.0, 0.0, 0.4), (0.06, 1.0, 0.06), 17.6, 3.15),       # idx 0 -> blazing flame_core hero spire!
        ((-2.4, -0.2, 0.8), (-0.36, 0.91, 0.18), 14.4, 2.45),   # left-up solar_gold
        ((2.6, -0.2, -0.4), (0.42, 0.89, -0.14), 13.8, 2.35),   # right-up solar_gold
        ((-4.2, -0.6, -0.6), (-0.68, 0.72, -0.16), 10.6, 1.95), # far-left flare
        ((4.4, -0.6, 0.8), (0.72, 0.68, 0.18), 10.2, 1.90),     # far-right flare
        ((-1.2, 0.2, 2.2), (-0.18, 0.86, 0.46), 10.8, 1.85),    # front-leaning shard
        ((1.4, 0.0, -2.2), (0.22, 0.84, -0.48), 11.0, 1.95),    # rear-leaning shard
    ]
    sc.add_crystal_cluster((0.0, 5.2, 0.0), spires, mat_main=1, mat_core=3, part_base=3)

    # Secondary Jagged Flame-Orange Magma Shards wedged around the base of the solar crown
    orange_spires = [
        ((-1.6, 5.4, 2.4), (-0.34, 0.84, 0.42), 8.2, 1.55),
        ((2.0, 5.4, 2.2), (0.38, 0.82, 0.42), 7.8, 1.48),
        ((0.0, 5.2, -2.6), (0.04, 0.82, -0.56), 8.6, 1.65),
    ]
    for oi, (op, od, ol, orad) in enumerate(orange_spires):
        sc.add_crystal_prism(op, od, ol, orad, mat_id=2, part_id=10 + oi, n_sides=6, tip_frac=0.40)

    # Sculpted Curving Solar Corona Flame Tongues wreathing dynamically around the spires!
    sc.add_spline_tube(
        [(-5.4, 4.6, 2.2), (-8.8, 10.2, 3.0), (-6.8, 16.8, 1.2), (-3.8, 20.4, 0.4)],
        [1.45, 1.25, 0.78, 0.24], None, mat_id=2, part_id=13, n_rings=10, n_sides=8,
    )
    sc.add_spline_tube(
        [(5.2, 4.8, 1.8), (8.8, 10.6, 2.6), (7.2, 16.6, 0.8), (4.2, 19.8, 0.0)],
        [1.40, 1.18, 0.75, 0.24], None, mat_id=2, part_id=14, n_rings=10, n_sides=8,
    )
    # Glowing gold_core solar prominence arc & spark droplets
    sc.add_spline_tube(
        [(-4.2, 12.2, 3.2), (0.0, 15.6, 4.2), (4.6, 13.0, 3.0)],
        [0.45, 0.82, 0.42], None, mat_id=5, part_id=15, n_rings=9, n_sides=6,
    )
    sc.add_faceted_gem((-6.8, 20.6, 1.6), (1.05, 1.35, 1.05), mat_gem=5, part_id=16, n_sides=6)
    sc.add_faceted_gem((6.8, 20.2, 1.2), (0.95, 1.25, 0.95), mat_gem=3, part_id=17, n_sides=6)


# 20. skin_tapi_potato (Ext #66)
def _build_skin_tapi_potato(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=potato_gold, 2=snack_pink, 3=chiikawa_pink, 4=chiikawa_white, 5=obsidian, 6=gold, 7=lollipop_yellow
    # Cute Stubby Golden Potato Feet grounding the mascot charm
    sc.sculpt_ellipsoid((-3.4, 2.8, 0.8), (2.05, 1.35, 2.35), 1, part_id=1)
    sc.sculpt_ellipsoid((3.4, 2.8, 0.8), (2.05, 1.35, 2.35), 1, part_id=2)

    # Plump Adorable Golden Potato Bottom Body peeking cleanly out of the pink snack bag!
    sc.sculpt_ellipsoid((0.0, 8.8, 0.0), (7.6, 6.4, 6.6), 1, part_id=3)
    # Tiny stubby waving potato side arms
    sc.sculpt_ellipsoid((-7.4, 8.6, 1.2), (1.65, 1.25, 1.35), 1, part_id=4, local_rot=rot_z(24.0))
    sc.sculpt_ellipsoid((7.4, 8.6, 1.2), (1.65, 1.25, 1.35), 1, part_id=5, local_rot=rot_z(-24.0))

    # Cute Rosy Cheeks, Expressive Dark Kawaii Eyes (parts 20 & 21 for crisp catchlights!), and Happy Smile
    sc.sculpt_ellipsoid((-4.4, 8.2, 5.8), (1.75, 1.20, 0.95), 3, part_id=6)
    sc.sculpt_ellipsoid((4.4, 8.2, 5.8), (1.75, 1.20, 0.95), 3, part_id=7)
    sc.sculpt_ellipsoid((-2.5, 9.6, 6.25), (1.15, 1.35, 0.85), 5, part_id=20)
    sc.sculpt_ellipsoid((2.5, 9.6, 6.25), (1.15, 1.35, 0.85), 5, part_id=21)
    # Sweet curved happy smile mouth
    sc.add_spline_tube(
        [(-1.45, 8.25, 6.35), (0.0, 7.55, 6.55), (1.45, 8.25, 6.35)],
        0.34, 0.34, mat_id=5, part_id=22, n_rings=7, n_sides=6,
    )

    # Glossy Pillowy Pink Foil Snack Bag Top snugly crowning the potato (`y = 11.4 .. 21.6`)!
    def _bag_r(vt: float, th: float) -> tuple[float, float]:
        # Wide rounded snack-bag bottom collar flaring slightly then flattening cleanly into top foil seal
        rx = 8.4 + 0.9 * math.sin(vt * math.pi) + 1.1 * (vt ** 2.2)
        rz = 6.9 * (1.0 - 0.72 * (vt ** 1.45)) + 0.65 * math.sin(vt * math.pi)
        # Subtle crinkly snack-foil corner puffs
        crinkle = 1.0 + 0.04 * math.cos(th * 4.0)
        return rx * crinkle, max(1.35, rz)

    sc.add_lofted_shell(
        [(0.0, 11.4, 0.0), (0.0, 16.4, 0.0), (0.0, 21.4, 0.0)],
        _bag_r, mat_id=2, part_id=8, relief=RELIEF_NONE, n_rings=12, n_sides=22,
        cap_start=False, cap_end=True,
    )
    # Crisp Rolled Pink Foil Lower Cuff Rim framing the potato forehead cleanly
    sc.add_ring_torus(
        (0.0, 11.8, 0.0), 8.25, 0.78, mat_id=2, part_id=9, rot_mat=rot_x(90.0), n_seg=24, n_sides=8,
    )
    # Iconic Snack-Bag White & Yellow Front Label Band + cute golden star emblem!
    sc.add_beveled_box(
        (0.0, 16.4, 4.9), (9.8, 3.2, 1.5), 0.35, mat_id=4, part_id=10, rot_mat=rot_x(-14.0),
    )
    sc.add_beveled_box(
        (0.0, 16.4, 5.45), (7.6, 1.7, 1.05), 0.25, mat_id=7, part_id=11, rot_mat=rot_x(-14.0),
    )
    sc.sculpt_ellipsoid((0.0, 16.4, 5.95), (1.35, 1.35, 0.75), 2, part_id=12)

    # Scalloped Zig-Zag Crimped Foil Seal Edge along the top of the pink snack bag (`y = 21.2 .. 23.4`)!
    n_teeth = 9
    for ti in range(n_teeth):
        tx = -8.4 + ti * (16.8 / float(n_teeth - 1))
        h_tip = 23.4 if (ti % 2 == 0) else 22.4
        sc.sculpt_capsule((tx, 21.0, 0.0), (tx, h_tip, 0.0), 1.05, 0.55, mat_id=2, part_id=13)
    # Horizontal crimp crease bar just below scalloped top
    sc.sculpt_capsule((-9.2, 21.2, 0.0), (9.2, 21.2, 0.0), 0.92, 0.92, mat_id=3, part_id=14)
    # Tiny golden charm keychain ring at upper-right corner
    sc.add_ring_torus((8.4, 22.4, -0.4), 1.45, 0.42, mat_id=6, part_id=15, n_seg=14, n_sides=6)


def _post_tapi_potato(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer, _bi: int = 0) -> None:
    _paint_eye_catchlights(albedo, emissive, buf, eye_parts=(20, 21), smile_part=22)


# 21. item_sigil_nihilus (Ext #67)
def _build_item_sigil_nihilus(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=obsidian, 2=gold, 3=skull_cream, 4=crimson_core, 5=void_core, 6=void_purple, 7=crimson_metal
    cy = 11.8
    # Obsidian & Gold Forbidden Apocalypse Outer Halo Ring
    sc.add_ring_torus((0.0, cy, -0.4), 7.6, 1.15, mat_id=1, part_id=1, n_seg=28, n_sides=10, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, cy, 0.3), 6.5, 0.58, mat_id=2, part_id=2, n_seg=26, n_sides=8)
    # Dark obsidian apocalyptic base spike & top cathedral needle
    sc.add_crystal_prism((0.0, cy - 7.4, -0.2), (0.0, -1.0, 0.0), 3.0, 1.35, mat_id=1, part_id=3, n_sides=4, tip_frac=0.75)
    sc.add_crystal_prism((0.0, cy + 7.4, -0.2), (0.0, 1.0, 0.0), 3.8, 1.45, mat_id=2, part_id=4, n_sides=4, tip_frac=0.72)

    # 6-Wing Abyssal Seraphim Halo (3 razor-swept obsidian/gold/void wings per side!)
    wing_tiers = [
        # (y_root, tip_x, tip_y, z_tip, width, blade_mat, streak_mat)
        (cy + 3.4, 13.8, cy + 9.2, -1.4, 2.05, 1, 2),  # Upper soaring seraph wing
        (cy + 0.4, 14.2, cy + 1.4, -1.0, 1.95, 1, 5),  # Mid razor seraph wing w/ void_core streak
        (cy - 2.8, 12.6, cy - 6.8, -1.6, 1.75, 6, 2),  # Lower sweeping abyssal wing
    ]
    for side_i, side in enumerate((-1.0, 1.0)):
        for ti, (yr, tx, ty, zt, w_b, m_blade, m_trim) in enumerate(wing_tiers):
            p0 = (side * 6.8, yr, -0.2)
            pm = (side * (6.8 + (tx - 6.8) * 0.55), 0.5 * (yr + ty) + 1.4, zt * 0.5 + 0.5)
            pt = (side * tx, ty, zt)
            _add_leaf_blade(sc, p0, pm, pt, width=w_b, mat_id=m_blade, part_id=5 + side_i * 6 + ti * 2)
            # Gleaming golden / glowing void leading edge spine on each seraph wing
            sc.add_spline_tube(
                [p0, (pm[0], pm[1] + 0.45, pm[2] + 0.35), pt],
                [0.65, 0.52, 0.20], None, mat_id=m_trim, part_id=6 + side_i * 6 + ti * 2, n_rings=8, n_sides=6,
            )

    # Miniature Hooded Abyssal Reaper Skull inside the Sigil Halo (`y = 6.8 .. 16.4`)
    # Peaked dark void_purple/obsidian hood cowl
    sc.add_lofted_shell(
        [(0.0, cy - 4.4, 0.0), (0.0, cy + 0.6, 0.2), (0.0, cy + 5.6, -1.0)],
        lambda vt, th: (
            (5.0 - 3.6 * (vt ** 1.4)) * (1.0 + 0.06 * math.cos(th * 2.0)),
            (4.4 - 2.8 * (vt ** 1.3)),
        ),
        mat_id=6, part_id=17, relief=RELIEF_BROCADE, n_rings=10, n_sides=18, cap_start=True, cap_end=True,
    )
    # Sculpted Pale Skull Cranium, Cheekbones & Jaw peeking out of the dark cowl!
    sc.sculpt_ellipsoid((0.0, cy + 0.8, 1.8), (3.45, 3.35, 3.15), 3, part_id=18, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, cy - 2.2, 2.35), (3.4, 2.3, 2.5), 0.45, mat_id=3, part_id=19, top_scale=1.12)
    # Dark nasal cleft & twin crimson_metal cheekbones
    sc.sculpt_ellipsoid((0.0, cy - 0.5, 4.75), (0.58, 0.85, 0.55), 1, part_id=20)
    # Piercing Blazing Crimson-Core Skull Eye Sockets!
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 1.45, cy + 0.8, 4.35), (1.15, 0.95, 0.78), 1, part_id=21)
        sc.sculpt_ellipsoid((sx * 1.45, cy + 0.8, 4.82), (0.72, 0.58, 0.58), 4, part_id=22)

    # Blazing Apocalyptic Third-Eye Rune Crown hovering at the top of the Sigil (`(0, cy+6.8, 1.8)`)!
    ey_y = cy + 6.8
    # Golden almond eye bezel
    sc.add_spline_tube(
        [(-3.4, ey_y, 1.6), (0.0, ey_y + 1.85, 2.1), (3.4, ey_y, 1.6)],
        [0.45, 0.68, 0.45], None, mat_id=2, part_id=23, n_rings=9, n_sides=6,
    )
    sc.add_spline_tube(
        [(-3.4, ey_y, 1.6), (0.0, ey_y - 1.85, 2.1), (3.4, ey_y, 1.6)],
        [0.45, 0.68, 0.45], None, mat_id=2, part_id=24, n_rings=9, n_sides=6,
    )
    # Blazing crimson_core eye orb + vertical void_core apocalyptic slit pupil!
    sc.sculpt_ellipsoid((0.0, ey_y, 1.95), (2.25, 1.45, 1.35), 4, part_id=25)
    sc.sculpt_capsule((0.0, ey_y - 1.15, 3.15), (0.0, ey_y + 1.15, 3.15), 0.42, 0.42, mat_id=5, part_id=26)


# 22. skin_lollipop_kid (Ext #69)
def _build_skin_lollipop_kid(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=chiikawa_white, 2=chiikawa_pink, 3=lollipop_red, 4=lollipop_yellow, 5=lollipop_sky, 6=brass, 7=obsidian, 8=lollipop_green
    hy = 9.8
    # Adorable Round White Mascot Head (`Be Chong Chong`) + tiny cute side ears & neck collar tuft
    sc.sculpt_ellipsoid((0.0, hy, 0.0), (8.0, 7.4, 7.4), 1, part_id=1)
    sc.sculpt_ellipsoid((-7.8, hy + 0.6, -0.3), (1.75, 1.95, 1.60), 1, part_id=2)
    sc.sculpt_ellipsoid((7.8, hy + 0.6, -0.3), (1.75, 1.95, 1.60), 1, part_id=3)
    # Cute rounded candy-shirt collar base so charm sits stably grounded at y=2.0
    sc.add_ring_torus((0.0, 2.8, 0.0), 4.6, 1.15, mat_id=5, part_id=4, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 2.8, 4.4), (1.35, 1.05, 0.95), 3, part_id=5)  # cute red bow tie!

    # Big Adorable Round Pink Rosy Cheeks
    sc.sculpt_ellipsoid((-5.0, hy - 1.6, 6.0), (2.05, 1.45, 1.15), 2, part_id=6)
    sc.sculpt_ellipsoid((5.0, hy - 1.6, 6.0), (2.05, 1.45, 1.15), 2, part_id=7)

    # Big Expressive Glossy Dark Kawaii Eyes (parts 20 & 21 for crisp catchlights!)
    sc.sculpt_ellipsoid((-2.75, hy + 0.6, 6.75), (1.35, 1.75, 0.95), 7, part_id=20)
    sc.sculpt_ellipsoid((2.75, hy + 0.6, 6.75), (1.35, 1.75, 0.95), 7, part_id=21)

    # Cute Wide Happy Open Grin with iconic Buck-Tooth (part 23 -> pure white!)
    sc.sculpt_ellipsoid((0.0, hy - 2.6, 6.85), (1.95, 1.45, 0.92), 3, part_id=8)
    sc.add_beveled_box((0.0, hy - 1.85, 7.55), (1.65, 1.05, 0.78), 0.16, mat_id=1, part_id=23)

    # Iconic Red-and-Yellow Striped Beanie Cap perched snugly on top of the head (`y = 14.0 .. 19.4`)!
    # Build 8 alternating radial red/yellow beanie gore panels via sculpted curved wedges!
    n_gores = 8
    beanie_c = (0.0, 14.2, -0.2)
    cap_tilt = rot_x(-8.0)
    for gi in range(n_gores):
        a0 = gi * (math.tau / n_gores) - 0.03
        a1 = (gi + 1) * (math.tau / n_gores) + 0.03
        g_mat = 3 if (gi % 2 == 0) else 4
        # Build smooth spherical gore patch (7 lat rings x 5 lon sub-steps)
        n_lat, n_lon = 7, 5
        verts = np.zeros((n_lat * n_lon, 3), dtype=np.float32)
        for il in range(n_lat):
            phi = (il / float(n_lat - 1)) * (math.pi * 0.49)
            r_h = 7.45 * math.cos(phi)
            y_h = 5.35 * math.sin(phi)
            for io in range(n_lon):
                th = a0 + (io / float(n_lon - 1)) * (a1 - a0)
                v_loc = np.array([math.cos(th) * r_h, y_h, math.sin(th) * r_h], dtype=np.float32)
                verts[il * n_lon + io] = np.asarray(beanie_c, dtype=np.float32) + cap_tilt @ v_loc
        tris = []
        for il in range(n_lat - 1):
            for io in range(n_lon - 1):
                a = il * n_lon + io
                tris.append((a, a + n_lon, a + n_lon + 1))
                tris.append((a, a + n_lon + 1, a + 1))
        sc.add_smooth_mesh(
            verts, np.asarray(tris, dtype=np.int32), None,
            mat_id=g_mat, part_id=9 + (gi % 2), relief=RELIEF_NONE, double_sided=True,
        )

    # Rolled cuffed beanie brim ring framing the forehead
    sc.add_ring_torus(
        beanie_c, 7.45, 0.92, mat_id=3, part_id=11, rot_mat=cap_tilt @ rot_x(90.0), n_seg=24, n_sides=8,
    )
    # Bright yellow decorative button-piping studs along front cuff
    for ang_d in (-45.0, 0.0, 45.0):
        a = math.radians(ang_d)
        bp = _pt_rot(beanie_c, (math.sin(a) * 7.6, 0.2, math.cos(a) * 7.6), cap_tilt)
        sc.sculpt_ellipsoid(bp, (0.78, 0.78, 0.78), 4, part_id=12)

    # Gleaming Brass Propeller Pin Axle & Spinner Hub atop the beanie!
    pin_base = _pt_rot(beanie_c, (0.0, 5.0, 0.0), cap_tilt)
    pin_top = _pt_rot(beanie_c, (0.0, 7.5, 0.0), cap_tilt)
    sc.sculpt_ellipsoid(pin_base, (1.75, 0.95, 1.75), 6, part_id=13, local_rot=cap_tilt)
    sc.sculpt_capsule(pin_base, pin_top, 0.68, 0.62, mat_id=6, part_id=14)
    sc.sculpt_ellipsoid(_pt_rot(beanie_c, (0.0, 7.8, 0.0), cap_tilt), (1.45, 1.20, 1.45), 6, part_id=15)

    # Iconic Sky-Blue Twin-Blade Propeller (`lollipop_sky`) with punchy pitched airfoil blades!
    prop_c = _pt_rot(beanie_c, (0.0, 7.0, 0.0), cap_tilt)
    for side_i, side in enumerate((-1.0, 1.0)):
        b_rot = cap_tilt @ rot_y(side * 12.0) @ rot_x(side * 24.0)
        b_mid = _pt_rot(prop_c, (side * 5.0, 0.0, 0.0), b_rot)
        sc.sculpt_ellipsoid(b_mid, (4.8, 1.05, 2.35), 5, part_id=16 + side_i, local_rot=b_rot)
        # Cute bright green propeller tip stripe accent
        b_tip = _pt_rot(prop_c, (side * 8.6, 0.0, 0.0), b_rot)
        sc.sculpt_ellipsoid(b_tip, (1.20, 0.95, 1.65), 8, part_id=18, local_rot=b_rot)


def _post_lollipop_kid(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer, _bi: int = 0) -> None:
    _paint_eye_catchlights(albedo, emissive, buf, eye_parts=(20, 21), tooth_part=23)


# 23. skin_propeller_hamster (Ext #72)
def _build_skin_propeller_hamster(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # Mats: 1=hamster_cream, 2=hamster_coral, 3=hamster_lime, 4=lollipop_yellow,
    #       5=chiikawa_pink, 6=chiikawa_white, 7=obsidian
    # Squat chubby cream-peach mochi hamster head with huge puffed cheeks & round ears!
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (8.2, 6.4, 7.2), 1, part_id=1)
    sc.sculpt_ellipsoid((0.0, 7.6, 0.8), (10.4, 4.8, 7.6), 1, part_id=1)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 6.8, 7.8, 2.0), (4.2, 3.8, 3.8), 1, part_id=1)
        # Round hamster ears peeking beside the baseball cap
        sc.sculpt_ellipsoid((sx * 6.6, 15.2, -0.4), (2.2, 2.3, 1.5), 1, part_id=2 if sx < 0 else 3)

    # Glossy black bead eyes, coral-pink nose & diagonal cheek blushes!
    for sx, pid in ((-1.0, 20), (1.0, 21)):
        sc.sculpt_ellipsoid((sx * 3.8, 11.4, 7.2), (1.15, 1.20, 0.95), 7, part_id=pid)
        sc.sculpt_ellipsoid((sx * 6.4, 8.6, 6.5), (1.75, 1.25, 0.95), 2, part_id=22)
    sc.sculpt_ellipsoid((0.0, 10.3, 7.8), (1.10, 0.78, 0.85), 2, part_id=23)

    # Pastel-pink spiral lollipop held in the mouth + angled white candy stick down-right!
    sc.sculpt_ellipsoid((0.6, 5.4, 8.0), (3.1, 3.1, 1.15), 5, part_id=24)
    sc.sculpt_capsule((1.6, 3.0, 8.1), (3.4, -0.4, 8.2), 0.78, 0.72, mat_id=6, part_id=25)

    # Coral-pink baseball cap crown + pastel-lime curved front visor brim!
    cap_c = (0.0, 16.0, -0.2)
    cap_tilt = rot_z(-5.0)
    sc.sculpt_ellipsoid(cap_c, (6.2, 4.3, 6.2), 2, part_id=10, local_rot=cap_tilt)
    # Pastel-lime curved visor brim arching across the forehead
    brim_pts = [
        _pt_rot(cap_c, (-5.2, -2.0, 3.6), cap_tilt),
        _pt_rot(cap_c, (-2.6, -1.2, 6.4), cap_tilt),
        _pt_rot(cap_c, (0.0, -0.9, 7.3), cap_tilt),
        _pt_rot(cap_c, (2.6, -1.2, 6.4), cap_tilt),
        _pt_rot(cap_c, (5.2, -2.0, 3.6), cap_tilt),
    ]
    sc.add_spline_tube(brim_pts, [1.05, 1.35, 1.48, 1.35, 1.05], [0.85, 1.05, 1.12, 1.05, 0.85], mat_id=3, part_id=11, n_rings=12, n_sides=8)

    # Butter-yellow stem axle & 3-blade spinning propeller perched on cap crown!
    pin_b = _pt_rot(cap_c, (0.0, 4.0, 0.0), cap_tilt)
    pin_t = _pt_rot(cap_c, (0.0, 6.4, 0.0), cap_tilt)
    sc.sculpt_capsule(pin_b, pin_t, 0.75, 0.70, mat_id=4, part_id=12)
    sc.sculpt_ellipsoid(pin_t, (1.35, 1.15, 1.35), 4, part_id=13)
    for bi in range(3):
        ang_d = 24.0 + bi * 120.0
        b_rot = cap_tilt @ rot_y(ang_d) @ rot_x(16.0)
        b_mid = _pt_rot(pin_t, (3.6, 0.0, 0.0), b_rot)
        sc.sculpt_ellipsoid(b_mid, (3.4, 0.95, 1.75), 4, part_id=14 + bi, local_rot=b_rot)

    # Cute pastel-lime & coral-pink mini backpack peeking out behind the right cheek!
    sc.sculpt_ellipsoid((7.6, 4.8, -3.4), (3.8, 3.8, 3.2), 3, part_id=30)
    sc.sculpt_ellipsoid((9.2, 4.6, -2.6), (1.8, 2.2, 2.0), 2, part_id=31)


def _post_propeller_hamster(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer, _bi: int = 0) -> None:
    _paint_eye_catchlights(albedo, emissive, buf, eye_parts=(20, 21), tooth_part=None)
    # Paint crisp delicate spiral swirl inside the pastel-pink lollipop candy (part 24)
    ys, xs = np.nonzero(buf.part == 24)
    if len(xs) >= 9:
        cx = int(round(float(np.mean(xs))))
        cy = int(round(float(np.mean(ys))))
        swirl = (158, 72, 114, 255)
        for dx, dy in ((0, 0), (1, -1), (-1, 0), (0, 1)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < buf.w and 0 <= ny < buf.h and int(buf.part[ny, nx]) == 24:
                albedo[ny, nx] = swirl


# ==============================================================================
# EXPORTED 23 ITEM SPECS (EXT SLOTS 47..67, 69 & 72)
# ==============================================================================
def get_specs() -> list[dict[str, Any]]:
    return [
        # 1. acc_ranger_quiver (Ext #47)
        {
            "item_id": "acc_ranger_quiver",
            "icon_file": "acc_ranger_quiver.png",
            "atlas": "ext",
            "slot": 47,
            "style": "carry",
            "build_fn": _build_acc_ranger_quiver,
            "mats": {
                1: "leather_warm",
                2: "emerald",
                3: "gold",
                4: "leather_dark",
                5: "oak_wood",
                6: "cyan_core",
                7: "sakura_pink",
                8: "starlight_blue",
            },
            "emissive": {6: ((196, 254, 255), (68, 214, 248))},
            "spec_mats": {3},
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
        },
        # 2. acc_mage_emblem (Ext #48)
        {
            "item_id": "acc_mage_emblem",
            "icon_file": "acc_mage_emblem.png",
            "atlas": "ext",
            "slot": 48,
            "style": "carry",
            "build_fn": _build_acc_mage_emblem,
            "mats": {
                1: "gold",
                2: "starlight_blue",
                3: "cyan_core",
                4: "aether_violet",
                5: "solar_gold",
                6: "obsidian",
            },
            "emissive": {3: ((208, 254, 255), (72, 218, 252))},
            "spec_mats": {1, 2, 5},
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": _post_mage_emblem,
            "post_held_fn": _post_mage_emblem,
        },
        # 3. acc_summoner_scroll (Ext #49)
        {
            "item_id": "acc_summoner_scroll",
            "icon_file": "acc_summoner_scroll.png",
            "atlas": "ext",
            "slot": 49,
            "style": "carry",
            "build_fn": _build_acc_summoner_scroll,
            "mats": {
                1: "parchment",
                2: "mahogany",
                3: "gold",
                4: "jade",
                5: "blood_ruby",
                6: "void_core",
                7: "void_purple",
            },
            "emissive": {6: ((240, 206, 255), (160, 78, 238))},
            "spec_mats": {3, 4},
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 11.0,
        },
        # 4. acc_rogue_cloak (Ext #50)
        {
            "item_id": "acc_rogue_cloak",
            "icon_file": "acc_rogue_cloak.png",
            "atlas": "ext",
            "slot": 50,
            "style": "carry",
            "build_fn": _build_acc_rogue_cloak,
            "mats": {
                1: "rogue_indigo",
                2: "void_purple",
                3: "obsidian",
                4: "gold",
                5: "void_core",
                6: "leather_dark",
            },
            "emissive": {5: ((238, 204, 255), (156, 74, 236))},
            "spec_mats": {4},
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 10.0,
        },
        # 5. acc_paladin_aegis (Ext #51)
        {
            "item_id": "acc_paladin_aegis",
            "icon_file": "acc_paladin_aegis.png",
            "atlas": "ext",
            "slot": 51,
            "style": "heavy",
            "build_fn": _build_acc_paladin_aegis,
            "mats": {
                1: "paladin_ivory",
                2: "gold",
                3: "starlight_blue",
                4: "solar_gold",
                5: "cyan_core",
                6: "silver",
            },
            "emissive": {5: ((212, 254, 255), (80, 224, 254))},
            "spec_mats": {1, 2, 4, 6},
            "icon_yaw_deg": -18.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": _post_paladin_aegis,
            "post_held_fn": _post_paladin_aegis,
        },
        # 6. acc_bard_metronome (Ext #52)
        {
            "item_id": "acc_bard_metronome",
            "icon_file": "acc_bard_metronome.png",
            "atlas": "ext",
            "slot": 52,
            "style": "carry",
            "build_fn": _build_acc_bard_metronome,
            "mats": {
                1: "mahogany",
                2: "brass",
                3: "paladin_ivory",
                4: "gold",
                5: "dark_steel",
                6: "sakura_pink",
                7: "gold_core",
                8: "bard_magenta",
            },
            "emissive": {7: ((255, 252, 202), (255, 204, 68))},
            "spec_mats": {2, 4, 5},
            "icon_yaw_deg": -18.0,
            "icon_pitch_deg": 11.0,
        },
        # 7. acc_alchemist_stone (Ext #53)
        {
            "item_id": "acc_alchemist_stone",
            "icon_file": "acc_alchemist_stone.png",
            "atlas": "ext",
            "slot": 53,
            "style": "carry",
            "build_fn": _build_acc_alchemist_stone,
            "mats": {
                1: "blood_ruby",
                2: "crimson_core",
                3: "gold",
                4: "solar_gold",
                5: "brass",
                6: "gold_core",
            },
            "emissive": {
                2: ((255, 204, 208), (242, 48, 76)),
                6: ((255, 252, 202), (252, 198, 56)),
            },
            "spec_mats": {1, 3, 4, 5},
            "icon_yaw_deg": -15.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": _post_alchemist_stone,
            "post_held_fn": _post_alchemist_stone,
        },
        # 8. acc_reaper_lantern (Ext #54)
        {
            "item_id": "acc_reaper_lantern",
            "icon_file": "acc_reaper_lantern.png",
            "atlas": "ext",
            "slot": 54,
            "style": "carry",
            "build_fn": _build_acc_reaper_lantern,
            "mats": {
                1: "dark_steel",
                2: "reaper_cloak",
                3: "glass_ice",
                4: "soul_teal",
                5: "cyan_core",
                6: "silver",
            },
            "emissive": {5: ((210, 255, 255), (72, 232, 236))},
            "spec_mats": {1, 3, 6},
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 11.0,
        },
        # 9. acc_chrono_pocketwatch (Ext #55)
        {
            "item_id": "acc_chrono_pocketwatch",
            "icon_file": "acc_chrono_pocketwatch.png",
            "atlas": "ext",
            "slot": 55,
            "style": "carry",
            "build_fn": _build_acc_chrono_pocketwatch,
            "mats": {
                1: "gold",
                2: "brass",
                3: "parchment",
                4: "chrono_navy",
                5: "cyan_core",
                6: "chrono_teal",
                7: "solar_gold",
            },
            "emissive": {5: ((208, 254, 255), (70, 222, 250))},
            "spec_mats": {1, 2, 7},
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
        },
        # 10. acc_wings_starlight (Ext #56)
        {
            "item_id": "acc_wings_starlight",
            "icon_file": "acc_wings_starlight.png",
            "atlas": "ext",
            "slot": 56,
            "style": "carry",
            "build_fn": _build_acc_wings_starlight,
            "mats": {
                1: "starlight_blue",
                2: "aether_cyan",
                3: "cyan_core",
                4: "gold",
                5: "paladin_ivory",
                6: "solar_gold",
            },
            "emissive": {3: ((210, 254, 255), (78, 226, 255))},
            "spec_mats": {4, 5, 6},
            "icon_yaw_deg": -10.0,
            "icon_pitch_deg": 8.0,
        },
        # 11. acc_wings_architect (Ext #57)
        {
            "item_id": "acc_wings_architect",
            "icon_file": "acc_wings_architect.png",
            "atlas": "ext",
            "slot": 57,
            "style": "carry",
            "build_fn": _build_acc_wings_architect,
            "mats": {
                1: "obsidian",
                2: "solar_gold",
                3: "aether_violet",
                4: "gold_core",
                5: "cyan_core",
                6: "void_purple",
                7: "gold",
            },
            "emissive": {
                4: ((255, 252, 202), (255, 198, 56)),
                5: ((208, 254, 255), (74, 224, 255)),
            },
            "spec_mats": {1, 2, 7},
            "icon_yaw_deg": -10.0,
            "icon_pitch_deg": 8.0,
        },
        # 12. item_crystal_heart (Ext #58)
        {
            "item_id": "item_crystal_heart",
            "icon_file": "item_crystal_heart.png",
            "atlas": "ext",
            "slot": 58,
            "style": "carry",
            "build_fn": _build_item_crystal_heart,
            "mats": {
                1: "blood_ruby",
                2: "crimson_core",
                3: "gold",
                4: "solar_gold",
                5: "sakura_pink",
            },
            "emissive": {2: ((255, 210, 216), (244, 48, 82))},
            "spec_mats": {1, 3, 4, 5},
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": _post_crystal_heart,
            "post_held_fn": _post_crystal_heart,
        },
        # 13. item_worldtree_fruit (Ext #59)
        {
            "item_id": "item_worldtree_fruit",
            "icon_file": "item_worldtree_fruit.png",
            "atlas": "ext",
            "slot": 59,
            "style": "carry",
            "build_fn": _build_item_worldtree_fruit,
            "mats": {
                1: "solar_gold",
                2: "gold",
                3: "emerald",
                4: "forest_leaf",
                5: "oak_wood",
                6: "gold_core",
                7: "lime_core",
            },
            "emissive": {
                6: ((255, 252, 206), (255, 210, 68)),
                7: ((220, 255, 182), (118, 232, 66)),
            },
            "spec_mats": {1, 2, 3},
            "icon_yaw_deg": -15.0,
            "icon_pitch_deg": 12.0,
        },
        # 14. item_elixir_fury (Ext #60)
        {
            "item_id": "item_elixir_fury",
            "icon_file": "item_elixir_fury.png",
            "atlas": "ext",
            "slot": 60,
            "style": "carry",
            "build_fn": _build_item_elixir_fury,
            "mats": {
                1: "potion_crimson",
                2: "flame_core",
                3: "glass_ice",
                4: "bronze",
                5: "gold",
                6: "obsidian",
                7: "flame_orange",
            },
            "emissive": {2: ((255, 250, 200), (255, 134, 34))},
            "spec_mats": {3, 4, 5},
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
        },
        # 15. item_elixir_ironskin (Ext #61)
        {
            "item_id": "item_elixir_ironskin",
            "icon_file": "item_elixir_ironskin.png",
            "atlas": "ext",
            "slot": 61,
            "style": "carry",
            "build_fn": _build_item_elixir_ironskin,
            "mats": {
                1: "acid_amber",
                2: "gold_core",
                3: "glass_ice",
                4: "dark_steel",
                5: "iron",
                6: "brass",
                7: "leather_dark",
            },
            "emissive": {2: ((255, 252, 202), (252, 198, 52))},
            "spec_mats": {3, 4, 5, 6},
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 11.0,
        },
        # 16. item_essence_nature (Ext #62)
        {
            "item_id": "item_essence_nature",
            "icon_file": "item_essence_nature.png",
            "atlas": "ext",
            "slot": 62,
            "style": "carry",
            "build_fn": _build_item_essence_nature,
            "mats": {
                1: "emerald",
                2: "lime_core",
                3: "forest_leaf",
                4: "jade",
                5: "gold_core",
                6: "gold",
            },
            "emissive": {
                2: ((222, 255, 184), (114, 234, 62)),
                5: ((255, 252, 200), (254, 208, 62)),
            },
            "spec_mats": {1, 4, 6},
            "icon_yaw_deg": -16.0,
            "icon_pitch_deg": 12.0,
        },
        # 17. item_gear_chrono (Ext #63)
        {
            "item_id": "item_gear_chrono",
            "icon_file": "item_gear_chrono.png",
            "atlas": "ext",
            "slot": 63,
            "style": "carry",
            "build_fn": _build_item_gear_chrono,
            "mats": {
                1: "gold",
                2: "brass",
                3: "bronze",
                4: "chrono_teal",
                5: "cyan_core",
                6: "chrono_navy",
            },
            "emissive": {5: ((208, 254, 255), (72, 222, 252))},
            "spec_mats": {1, 2, 3, 4},
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
            "post_icon_fn": _post_gear_chrono,
            "post_held_fn": _post_gear_chrono,
        },
        # 18. item_soul_ectoplasm (Ext #64)
        {
            "item_id": "item_soul_ectoplasm",
            "icon_file": "item_soul_ectoplasm.png",
            "atlas": "ext",
            "slot": 64,
            "style": "carry",
            "build_fn": _build_item_soul_ectoplasm,
            "mats": {
                1: "soul_teal",
                2: "aether_cyan",
                3: "cyan_core",
                4: "reaper_cloak",
                5: "chrono_navy",
            },
            "emissive": {3: ((214, 255, 255), (78, 234, 242))},
            "spec_mats": {1, 2},
            "icon_yaw_deg": -12.0,
            "icon_pitch_deg": 8.0,
        },
        # 19. item_shard_solar (Ext #65)
        {
            "item_id": "item_shard_solar",
            "icon_file": "item_shard_solar.png",
            "atlas": "ext",
            "slot": 65,
            "style": "carry",
            "build_fn": _build_item_shard_solar,
            "mats": {
                1: "solar_gold",
                2: "flame_orange",
                3: "flame_core",
                4: "obsidian",
                5: "gold_core",
                6: "crimson_metal",
            },
            "emissive": {
                3: ((255, 252, 206), (255, 148, 36)),
                5: ((255, 252, 218), (255, 210, 68)),
            },
            "spec_mats": {1, 4},
            "icon_yaw_deg": -14.0,
            "icon_pitch_deg": 10.0,
        },
        # 20. skin_tapi_potato (Ext #66)
        {
            "item_id": "skin_tapi_potato",
            "icon_file": "skin_tapi_potato.png",
            "atlas": "ext",
            "slot": 66,
            "style": "carry",
            "build_fn": _build_skin_tapi_potato,
            "mats": {
                1: "potato_gold",
                2: "snack_pink",
                3: "chiikawa_pink",
                4: "chiikawa_white",
                5: "obsidian",
                6: "gold",
                7: "lollipop_yellow",
            },
            "spec_mats": {2, 6},
            "icon_yaw_deg": -10.0,
            "icon_pitch_deg": 8.0,
            "post_icon_fn": _post_tapi_potato,
            "post_held_fn": _post_tapi_potato,
        },
        # 21. item_sigil_nihilus (Ext #67)
        {
            "item_id": "item_sigil_nihilus",
            "icon_file": "item_sigil_nihilus.png",
            "atlas": "ext",
            "slot": 67,
            "style": "carry",
            "build_fn": _build_item_sigil_nihilus,
            "mats": {
                1: "obsidian",
                2: "gold",
                3: "skull_cream",
                4: "crimson_core",
                5: "void_core",
                6: "void_purple",
                7: "crimson_metal",
            },
            "emissive": {
                4: ((255, 202, 210), (244, 44, 78)),
                5: ((240, 202, 255), (162, 70, 240)),
            },
            "spec_mats": {1, 2, 7},
            "icon_yaw_deg": -10.0,
            "icon_pitch_deg": 8.0,
        },
        # 22. skin_lollipop_kid (Ext #69)
        {
            "item_id": "skin_lollipop_kid",
            "icon_file": "skin_lollipop_kid.png",
            "atlas": "ext",
            "slot": 69,
            "style": "carry",
            "build_fn": _build_skin_lollipop_kid,
            "mats": {
                1: "chiikawa_white",
                2: "chiikawa_pink",
                3: "lollipop_red",
                4: "lollipop_yellow",
                5: "lollipop_sky",
                6: "brass",
                7: "obsidian",
                8: "lollipop_green",
            },
            "spec_mats": {5, 6},
            "icon_yaw_deg": -10.0,
            "icon_pitch_deg": 8.0,
            "post_icon_fn": _post_lollipop_kid,
            "post_held_fn": _post_lollipop_kid,
        },
        # 23. skin_propeller_hamster (Ext #72)
        {
            "item_id": "skin_propeller_hamster",
            "icon_file": "skin_propeller_hamster.png",
            "atlas": "ext",
            "slot": 72,
            "style": "carry",
            "build_fn": _build_skin_propeller_hamster,
            "mats": {
                1: "hamster_cream",
                2: "hamster_coral",
                3: "hamster_lime",
                4: "lollipop_yellow",
                5: "chiikawa_pink",
                6: "chiikawa_white",
                7: "obsidian",
            },
            "spec_mats": {4, 5},
            "icon_yaw_deg": -10.0,
            "icon_pitch_deg": 8.0,
            "post_icon_fn": _post_propeller_hamster,
            "post_held_fn": _post_propeller_hamster,
        },
    ]


# ==============================================================================
# 12 CRISP UPGRADED 24x24 PIXEL-PBR CLASS & HUD UI ICONS
# ==============================================================================
def _has_border_touch_24(img: Image.Image) -> bool:
    a = np.asarray(img)[..., 3] > 0
    return bool(np.any(a[0, :]) or np.any(a[-1, :]) or np.any(a[:, 0]) or np.any(a[:, -1]))


def _render_ui_icon_24(
    build_fn: Callable[[ItemSculptBuilder], None],
    mats: dict[int, str],
    palettes: dict[str, list[tuple[int, int, int]]],
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]] | None = None,
    spec_mats: set[int] | None = None,
    yaw_deg: float = -12.0,
    pitch_deg: float = 10.0,
    extra_rot: np.ndarray | None = None,
    target_fill: float = 19.6,
    post_fn: Callable[[np.ndarray, np.ndarray, SculptBuffer], None] | None = None,
    force_outer_outline: bool = True,
) -> Image.Image:
    """
    Render a razor-sharp 24x24 RGBA Pixel-PBR UI emblem directly on a 24x24 SculptBuffer:
      - Auto-fits silhouette dead-center inside [1..22] x [1..22] with zero clipped edges
      - 6-tone hue-shifted shading + specular metal peaks + crisp 1px dark selective outline (16, 12, 24)
    """
    sc = ItemSculptBuilder()
    build_fn(sc)

    ramps: dict[int, list[tuple[int, int, int]]] = {}
    for mid, pname in mats.items():
        if pname not in palettes:
            raise KeyError(f"UI icon references unknown palette '{pname}'")
        ramps[int(mid)] = palettes[pname]

    bmin, bmax = sc.bounds_3d()
    mid3 = 0.5 * (bmin + bmax)
    R_icon = np.eye(3, dtype=np.float32) if extra_rot is None else np.asarray(extra_rot, dtype=np.float32)

    dry_w = 72
    dry_buf = SculptBuffer(dry_w, dry_w, pitch_deg=pitch_deg, foot_row_from_bottom=(dry_w - 1) * 0.5)
    dry_buf.set_camera_yaw(yaw_deg)
    off_c = -(R_icon @ mid3)
    sc.render_transformed(dry_buf, rot=R_icon, scale=1.0, offset=off_c, min_capsule_r=0.0)

    ys, xs = np.nonzero(dry_buf.mat > 0)
    if len(xs) == 0:
        raise RuntimeError("UI icon produced empty geometry on dry-run!")
    x0, x1 = float(xs.min()), float(xs.max())
    y0, y1 = float(ys.min()), float(ys.max())
    span = max(1.0, max(x1 - x0 + 1.0, y1 - y0 + 1.0))
    cx_dry = 0.5 * (x0 + x1) - dry_buf.cx_col
    cy_dry_up = (dry_w - 1.0 - dry_buf.foot_row_from_bottom) - 0.5 * (y0 + y1)

    s_fit = min(2.0, target_fill / span)
    ink = (16, 12, 24)
    final_img: Image.Image | None = None

    for _attempt in range(6):
        buf = SculptBuffer(24, 24, pitch_deg=pitch_deg, foot_row_from_bottom=11.5)
        buf.set_camera_yaw(yaw_deg)
        buf.cx_col = 11.5 - cx_dry * s_fit
        buf.foot_row_from_bottom = 11.5 + cy_dry_up * s_fit
        xs_g = np.arange(24, dtype=np.float32) - buf.cx_col
        ys_g = (23.0 - buf.foot_row_from_bottom) - np.arange(24, dtype=np.float32)
        buf.gx, buf.gy = np.meshgrid(xs_g, ys_g)

        sc.render_transformed(buf, rot=R_icon, scale=s_fit, offset=off_c * s_fit, min_capsule_r=0.45)
        alb, _, _ = shade_sculpt_buffer(
            buf, ramps,
            emissive_mats=emissive,
            spec_mat_ids=spec_mats or set(),
            outline_ink=ink,
            post_paint_fn=post_fn,
        )
        if force_outer_outline:
            # Ensure even emissive edge tips get razor-sharp 1px HUD silhouette separation
            arr = selective_outline_rgba(np.asarray(alb), emissive=None, ink=ink, blend_inner=0.22)
            alb = Image.fromarray(arr, mode="RGBA")
        final_img = alb
        if not _has_border_touch_24(alb):
            break
        s_fit *= 0.90

    assert final_img is not None
    return final_img


def _ui_build_melee(sc: ItemSculptBuilder) -> None:
    # 1=silver, 2=solar_gold, 3=blood_ruby, 4=dark_steel, 5=crimson_core
    # Armored dark-steel & silver heraldic crest shield behind crossed greatsword
    sc.add_shield_crest((0.0, 10.0, -2.0), 12.6, 14.0, 1.8, 2.0, mat_face=4, mat_trim=1, mat_boss=3, part_base=1, shape="heater")
    # Diagonal heroic solar-gold & crimson greatsword slashing across the steel crest!
    sc.add_ornate_blade(
        (-7.4, 2.8, 1.8), (8.2, 18.6, 1.8),
        width=2.55, thickness=1.25, mat_blade=1, mat_fuller=5, mat_guard=2,
        part_id=5, side_hint=(0.0, 0.0, 1.0), guard_span=1.9,
    )
    # Secondary crossing crimson-gold battle blade behind
    sc.add_ornate_blade(
        (6.8, 3.2, 0.2), (-7.8, 17.8, 0.2),
        width=2.15, thickness=1.05, mat_blade=2, mat_fuller=3, mat_guard=2,
        part_id=6, side_hint=(0.0, 0.0, 1.0), guard_span=1.6,
    )


def _ui_build_ranger(sc: ItemSculptBuilder) -> None:
    # 1=emerald, 2=gold, 3=oak_wood, 4=cyan_core, 5=starlight_blue
    # Sculpted Recurve Emerald & Gold Bow Limbs arcing boldly across left-to-top
    bow_pts = [
        (-7.6, 2.4, 0.0), (-5.8, 8.2, 0.4), (0.0, 12.6, 0.8),
        (5.6, 15.8, 0.4), (8.4, 18.4, 0.0),
    ]
    # Rotate bow 45 deg so curve faces upper-left and arrow shoots upper-right!
    R = rot_z(-42.0)
    b_rot = [_pt_rot((0.0, 10.0, 0.0), (x, y - 10.0, z), R) for (x, y, z) in [
        (-9.0, 14.5, 0.0), (-6.2, 11.2, 0.4), (0.0, 9.6, 0.8), (6.2, 11.2, 0.4), (9.0, 14.5, 0.0)
    ]]
    sc.add_spline_tube(b_rot, [0.95, 1.45, 1.75, 1.45, 0.95], None, mat_id=1, part_id=1, n_rings=14, n_sides=8)
    # Gold bow grip & recurve limb tips
    sc.sculpt_ellipsoid(b_rot[2], (1.9, 1.9, 1.8), 2, part_id=2)
    sc.sculpt_ellipsoid(b_rot[0], (1.35, 1.35, 1.35), 2, part_id=3)
    sc.sculpt_ellipsoid(b_rot[-1], (1.35, 1.35, 1.35), 2, part_id=4)
    # Taut glowing bowstring connecting the tips (drawn slightly back to arrow nock!)
    sc.sculpt_capsule(b_rot[0], (-4.2, 5.8, 0.4), 0.50, 0.50, mat_id=5, part_id=5)
    sc.sculpt_capsule(b_rot[-1], (-4.2, 5.8, 0.4), 0.50, 0.50, mat_id=5, part_id=5)
    # Nocked Glowing Cyan Arrow pointing boldly up-right!
    sc.sculpt_capsule((-6.2, 3.8, 1.2), (6.4, 16.4, 1.2), 0.82, 0.72, mat_id=3, part_id=6)
    sc.add_crystal_prism((5.0, 15.0, 1.2), (1.0, 1.0, 0.0), 5.2, 2.25, mat_id=4, part_id=7, n_sides=4, tip_frac=0.80)
    # Vibrant glowing cyan fletching tail
    _add_leaf_blade(sc, (-6.2, 3.8, 1.2), (-6.0, 6.4, 1.5), (-3.8, 7.6, 1.2), 1.65, 4, part_id=8)
    _add_leaf_blade(sc, (-6.2, 3.8, 1.2), (-3.6, 3.8, 1.5), (-2.4, 6.0, 1.2), 1.65, 4, part_id=9)


def _ui_build_mage(sc: ItemSculptBuilder) -> None:
    # 1=starlight_blue, 2=cyan_core, 3=gold, 4=aether_violet
    cy = 10.0
    # Golden arcane inner ring behind the 8-point sapphire star crystal
    sc.add_ring_torus((0.0, cy, -0.6), 5.8, 1.05, mat_id=3, part_id=1, n_seg=22, n_sides=8)
    # 8 Faceted Sapphire-Cyan Star Crystal Points!
    for si in range(8):
        ang = si * (math.tau / 8.0)
        ca, sa = math.cos(ang), math.sin(ang)
        is_card = (si % 2 == 0)
        sc.add_crystal_prism(
            (ca * 2.2, cy + sa * 2.2, 0.2), (ca, sa, 0.0),
            8.2 if is_card else 5.8,
            2.15 if is_card else 1.55,
            mat_id=1 if is_card else 4,
            part_id=2 + (si % 4), n_sides=4, tip_frac=0.75,
        )
    # Blazing faceted cyan_core heart crystal
    sc.add_faceted_gem((0.0, cy, 1.8), (3.4, 3.4, 2.8), mat_gem=2, part_id=6, rot_mat=rot_x(90.0), n_sides=8)


def _ui_build_summoner(sc: ItemSculptBuilder) -> None:
    # 1=aether_violet, 2=gold, 3=void_core, 4=cyan_core, 5=solar_gold
    cy = 10.0
    # Wide Royal Amethyst-Gold Floating Halo Ring with clean negative space & crown spikes!
    sc.add_ring_torus((0.0, cy, -1.2), 8.6, 1.05, mat_id=2, part_id=1, n_seg=26, n_sides=8)
    for si in range(4):
        a = math.radians(45.0 + si * 90.0)
        sc.add_crystal_prism(
            (math.cos(a) * 8.4, cy + math.sin(a) * 8.4, -1.0), (math.cos(a), math.sin(a), 0.0),
            2.4, 0.95, mat_id=5, part_id=2, n_sides=4, tip_frac=0.75,
        )
    # Crisp Levitating Prismatic Summon Sword hovering vertically inside the golden halo!
    sc.add_ornate_blade(
        (0.0, cy - 5.2, 1.8), (0.0, cy + 9.2, 1.8),
        width=2.15, thickness=1.15, mat_blade=1, mat_fuller=4, mat_guard=5,
        part_id=3, side_hint=(0.0, 0.0, 1.0), guard_span=2.1,
    )
    # Twin orbiting floating amethyst/cyan summon spirit wisps flanking the blade!
    sc.add_faceted_gem((-6.4, cy + 2.8, 2.2), (1.75, 2.25, 1.45), mat_gem=3, part_id=4, rot_mat=rot_x(90.0), n_sides=6)
    sc.add_faceted_gem((6.4, cy + 2.8, 2.2), (1.75, 2.25, 1.45), mat_gem=4, part_id=5, rot_mat=rot_x(90.0), n_sides=6)


def _ui_build_rogue(sc: ItemSculptBuilder) -> None:
    # 1=dark_steel, 2=void_purple, 3=blood_ruby, 4=silver, 5=crimson_core
    cy = 10.0
    # Dramatic Crossed Violet-Steel Shadow Kunai Blades in a crisp X with clear pommel rings!
    for side_i, (sx, z_off, b_mat) in enumerate(((-1.0, 0.8, 4), (1.0, -0.8, 1))):
        p_ring = (sx * 7.6, cy - 7.4, z_off)
        p_grip = (sx * 3.6, cy - 3.4, z_off)
        # Kunai pommel ring
        sc.add_ring_torus(p_ring, 1.95, 0.62, mat_id=2, part_id=1 + side_i * 4, n_seg=14, n_sides=6)
        # Wrapped violet grip shaft
        sc.sculpt_capsule(p_ring, p_grip, 0.72, 0.82, mat_id=2, part_id=2 + side_i * 4)
        # Sleek sharp diamond shadow-kunai blade extending far up-left / up-right!
        d_v = (-sx * 0.707, 0.707, 0.0)
        sc.add_crystal_prism(p_grip, d_v, 14.2, 2.55, mat_id=b_mat, part_id=3 + side_i * 4, n_sides=4, tip_frac=0.72, taper=0.80)
    # Sleek fluttering crimson ribbon sash crossing the middle hilts + glowing ruby knot!
    sc.add_spline_tube(
        [(-5.6, cy - 2.6, 1.8), (0.0, cy - 1.2, 2.2), (5.8, cy - 3.4, 1.8), (8.6, cy - 0.6, 1.2)],
        [0.85, 1.15, 0.95, 0.45], [0.48, 0.65, 0.55, 0.30], mat_id=3, part_id=9, n_rings=10, n_sides=6,
    )
    sc.add_faceted_gem((0.0, cy - 1.0, 2.5), (1.55, 1.55, 1.25), mat_gem=5, part_id=10, rot_mat=rot_x(90.0), n_sides=6)


def _ui_build_paladin(sc: ItemSculptBuilder) -> None:
    # 1=paladin_ivory, 2=gold, 3=solar_gold, 4=starlight_blue, 5=cyan_core
    cy = 10.0
    # Radiant Ivory-and-Gold Winged Cross Tower Shield
    sc.add_shield_crest((0.0, cy, 0.0), 13.6, 16.4, 2.0, 2.6, mat_face=1, mat_trim=2, mat_boss=3, part_base=1, shape="aegis")
    # Raised golden winged cross spanning the shield face
    sc.sculpt_capsule((0.0, cy - 6.8, 2.6), (0.0, cy + 7.2, 2.6), 1.35, 1.35, mat_id=3, part_id=5)
    sc.sculpt_capsule((-5.4, cy + 1.0, 2.2), (5.4, cy + 1.0, 2.2), 1.25, 1.25, mat_id=3, part_id=6)
    # Pair of radiant golden mini-wings fanning past upper shield sides!
    for sx in (-1.0, 1.0):
        _add_leaf_blade(sc, (sx * 5.2, cy + 3.2, 1.0), (sx * 8.6, cy + 6.4, 1.2), (sx * 10.2, cy + 8.6, 0.4), 2.35, 3, part_id=7)
        _add_leaf_blade(sc, (sx * 5.0, cy + 1.4, 0.8), (sx * 8.0, cy + 3.4, 0.9), (sx * 9.4, cy + 4.8, 0.2), 1.85, 2, part_id=8)
    # Glowing cyan heart boss
    sc.add_faceted_gem((0.0, cy + 1.0, 3.2), (2.25, 2.55, 1.85), mat_gem=5, part_id=9, rot_mat=rot_x(90.0), n_sides=8)


def _ui_build_bard(sc: ItemSculptBuilder) -> None:
    # 1=bard_magenta, 2=sakura_pink, 3=gold, 4=solar_gold, 5=gold_core
    # Gilded Sakura-Magenta Double Musical Eighth-Note & Lute Scroll Flourish!
    # Left & Right plump angled oval musical note heads
    sc.sculpt_ellipsoid((-4.6, 4.6, 0.8), (3.15, 2.35, 2.15), 1, part_id=1, local_rot=rot_z(24.0))
    sc.sculpt_ellipsoid((4.8, 6.4, 0.8), (3.15, 2.35, 2.15), 2, part_id=2, local_rot=rot_z(24.0))
    # Gilded note rims & stems rising cleanly to angled double beam
    sc.sculpt_capsule((-2.4, 5.2, 0.8), (-2.4, 16.2, 0.8), 1.05, 1.05, mat_id=3, part_id=3)
    sc.sculpt_capsule((7.0, 7.0, 0.8), (7.0, 18.2, 0.8), 1.05, 1.05, mat_id=3, part_id=4)
    # Bold gilded double musical beams spanning across the top!
    sc.sculpt_capsule((-2.8, 16.2, 0.8), (7.4, 18.2, 0.8), 1.45, 1.45, mat_id=4, part_id=5)
    sc.sculpt_capsule((-2.4, 13.0, 0.8), (7.0, 15.0, 0.8), 1.05, 1.05, mat_id=1, part_id=6)
    # Graceful golden lute scroll curl wrapping beneath the stems
    sc.add_spline_tube(
        [(-8.0, 11.4, -0.4), (-4.2, 10.0, -0.6), (1.8, 9.6, -0.6), (8.2, 12.2, -0.4)],
        [0.65, 0.95, 0.95, 0.65], None, mat_id=3, part_id=7, n_rings=10, n_sides=6,
    )
    # Glowing musical star spark floating beside the top beam
    sc.add_faceted_gem((-6.8, 16.4, 1.4), (1.75, 1.75, 1.45), mat_gem=5, part_id=8, rot_mat=rot_x(90.0), n_sides=4)


def _ui_build_alchemist(sc: ItemSculptBuilder) -> None:
    # 1=toxic_lime, 2=lime_core, 3=glass_ice, 4=brass, 5=oak_wood
    # Round Bubbling Neon-Lime Alchemical Flask with Cork & Sparkles!
    _add_sculpted_flask_vessel(
        sc, base_pos=(0.0, 1.8, 0.0), height=16.8, body_rx=7.4, neck_rx=2.7,
        liquid_fill=0.72, mat_glass=3, mat_liquid=1, mat_rim=4, part_base=1, shape="round", n_sides=16,
    )
    # Cork stopper
    sc.sculpt_capsule((0.0, 16.6, 0.0), (0.0, 19.2, 0.0), 2.1, 2.55, mat_id=5, part_id=5, flat_caps=True)
    # Bubbling glowing neon-lime core & rising effervescent potion bubbles!
    sc.sculpt_ellipsoid((0.0, 6.8, 5.4), (2.7, 2.5, 1.9), 2, part_id=6)
    sc.sculpt_ellipsoid((-2.4, 9.8, 4.8), (1.25, 1.25, 1.15), 2, part_id=7)
    sc.sculpt_ellipsoid((2.6, 12.4, 3.8), (1.15, 1.15, 1.05), 2, part_id=8)
    sc.sculpt_ellipsoid((-4.6, 17.6, 1.2), (1.35, 1.35, 1.15), 2, part_id=9)
    sc.sculpt_ellipsoid((5.4, 16.4, 1.2), (1.15, 1.15, 1.05), 2, part_id=10)


def _ui_build_reaper(sc: ItemSculptBuilder) -> None:
    # 1=obsidian, 2=ivory_bone, 3=soul_teal, 4=cyan_core, 5=dark_steel
    # Iconic Wide Open Grim-Reaper Crescent Soul-Scythe with Bone Haft & Glowing Teal Edge!
    # Diagonal bone scythe shaft rising from bottom-right up-right to top-right
    sc.add_spline_tube(
        [(1.2, 1.6, 0.0), (4.0, 7.6, 0.3), (6.4, 13.6, 0.4), (7.6, 18.2, 0.0)],
        [1.05, 1.15, 1.25, 1.15], None, mat_id=2, part_id=1, n_rings=12, n_sides=8,
    )
    # Obsidian skull-collar ferrule & back spur at top of scythe shaft
    sc.sculpt_ellipsoid((7.2, 17.6, 0.4), (2.25, 2.05, 1.95), 1, part_id=2)
    sc.add_crystal_prism((8.0, 18.2, 0.2), (0.85, 0.55, 0.0), 3.2, 1.05, mat_id=5, part_id=6, n_sides=4, tip_frac=0.75)
    # Wide Bold Sweeping Crescent Obsidian Scythe Blade arcing high & far left with crisp open void beneath!
    sc.add_spline_tube(
        [(7.6, 18.4, 0.2), (2.4, 20.4, 0.4), (-4.4, 18.4, 0.3), (-9.2, 12.2, 0.0)],
        [2.05, 2.35, 1.75, 0.34], [0.95, 1.08, 0.82, 0.22], mat_id=1, part_id=3, n_rings=14, n_sides=8,
    )
    # Blazing Glowing Cyan/Teal Crescent Soul Cutting Edge hugging the inner blade arc!
    sc.add_spline_tube(
        [(5.2, 16.6, 0.7), (1.0, 17.6, 0.9), (-4.4, 15.8, 0.7), (-8.8, 11.4, 0.3)],
        [0.92, 1.12, 0.88, 0.28], [0.68, 0.82, 0.68, 0.22], mat_id=4, part_id=4, n_rings=12, n_sides=6,
    )
    # Floating ghostly soul_teal wisp drop trailing below the scythe tip
    sc.sculpt_ellipsoid((-6.6, 7.6, 0.8), (1.55, 2.05, 1.35), 3, part_id=5)


def _ui_build_chronomancer(sc: ItemSculptBuilder) -> None:
    # 1=brass, 2=gold, 3=glass_ice, 4=cyan_core, 5=chrono_teal
    # Ornate Brass Celestial Hourglass with Glowing Cyan Time-Sand!
    # Top & bottom wide beveled brass end-plates
    sc.add_beveled_box((0.0, 2.2, 0.0), (12.8, 2.0, 8.8), 0.45, mat_id=1, part_id=1)
    sc.add_beveled_box((0.0, 18.2, 0.0), (12.8, 2.0, 8.8), 0.45, mat_id=1, part_id=2)
    # Twin lateral fluted gold frame pillars
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.2, 2.8, 0.0), (sx * 5.2, 17.6, 0.0), 0.95, 0.95, mat_id=2, part_id=3)
    # Twin glass hourglass bulbs meeting at pinched golden waist
    sc.add_lofted_shell(
        [(0.0, 3.2, 0.0), (0.0, 6.8, 0.0), (0.0, 10.2, 0.0)],
        lambda vt, th: (4.4 * (1.0 - 0.74 * (vt ** 1.2)), 4.0 * (1.0 - 0.74 * (vt ** 1.2))),
        mat_id=3, part_id=4, n_rings=8, n_sides=14, cap_start=True, cap_end=True,
    )
    sc.add_lofted_shell(
        [(0.0, 10.2, 0.0), (0.0, 13.6, 0.0), (0.0, 17.2, 0.0)],
        lambda vt, th: (4.4 * (0.26 + 0.74 * (vt ** 0.85)), 4.0 * (0.26 + 0.74 * (vt ** 0.85))),
        mat_id=3, part_id=5, n_rings=8, n_sides=14, cap_start=True, cap_end=True,
    )
    # Glowing Cyan Time-Sand cones inside upper & lower bulbs + falling sand stream!
    sc.sculpt_ellipsoid((0.0, 4.8, 1.8), (3.4, 2.1, 2.4), 4, part_id=6)
    sc.sculpt_ellipsoid((0.0, 14.4, 1.8), (2.8, 1.8, 2.1), 5, part_id=7)
    sc.sculpt_capsule((0.0, 5.4, 2.2), (0.0, 13.8, 2.2), 0.65, 0.65, mat_id=4, part_id=8)
    # Center gilded waist collar ring
    sc.add_ring_torus((0.0, 10.2, 0.0), 2.1, 0.62, mat_id=2, part_id=9, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)


def _ui_build_coin_gold(sc: ItemSculptBuilder) -> None:
    # 1=gold, 2=solar_gold, 3=brass, 4=gold_core
    cy = 10.0
    # Gleaming Embossed 3D Terraria Gold Coin (slight 3/4 oval thickness + raised rim + vertical pillar stamp!)
    sc.sculpt_ellipsoid((0.0, cy, 0.0), (8.2, 9.2, 3.0), 1, part_id=1)
    sc.add_ring_torus((0.0, cy, 1.2), 7.6, 1.35, mat_id=2, part_id=2, n_seg=24, n_sides=8)
    # Recessed inner brass coin field for rich metallic step contrast
    sc.sculpt_ellipsoid((0.0, cy, 1.15), (6.0, 6.8, 1.45), 3, part_id=3)
    # Iconic Terraria Vertical Raised Gold Pillar Stamp + horizontal serif caps!
    sc.add_beveled_box((0.0, cy, 2.45), (2.7, 8.6, 1.55), 0.35, mat_id=2, part_id=4)
    sc.add_beveled_box((0.0, cy + 3.8, 2.50), (4.6, 1.5, 1.50), 0.28, mat_id=2, part_id=5)
    sc.add_beveled_box((0.0, cy - 3.8, 2.50), (4.6, 1.5, 1.50), 0.28, mat_id=2, part_id=6)


def _ui_post_coin_gold(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer) -> None:
    _paint_part_glint(albedo, emissive, buf, 2, rgb=(255, 255, 255), emit=False, cross=True, upper_left=True)


def _ui_build_portal_gem(sc: ItemSculptBuilder) -> None:
    # 1=aether_violet, 2=cyan_core, 3=gold, 4=solar_gold, 5=void_purple
    cy = 10.0
    # Ornate Golden Rune Arch framing the Dimensional Portal Crystal!
    sc.add_spline_tube(
        [(-7.2, 2.8, -0.4), (-7.6, 10.4, -0.4), (-5.2, 16.4, -0.2), (0.0, 19.2, 0.0),
         (5.2, 16.4, -0.2), (7.6, 10.4, -0.4), (7.2, 2.8, -0.4)],
        [1.25, 1.25, 1.35, 1.55, 1.35, 1.25, 1.25], None,
        mat_id=3, part_id=1, n_rings=18, n_sides=8,
    )
    # Arch pedestal base plinth
    sc.add_beveled_box((0.0, 2.4, -0.2), (16.4, 2.4, 4.6), 0.45, mat_id=4, part_id=2)
    # Faceted Amethyst-Cyan Dimensional Crystal hovering inside the golden rune arch!
    sc.add_faceted_gem((0.0, cy + 0.6, 0.8), (4.8, 6.8, 4.2), mat_gem=1, part_id=3, rot_mat=rot_y(16.0), n_sides=6)
    sc.add_faceted_gem((0.0, cy + 0.6, 2.9), (2.4, 3.8, 2.1), mat_gem=2, part_id=4, rot_mat=rot_x(90.0), n_sides=6)
    # Twin side rune studs on arch shoulders
    sc.sculpt_ellipsoid((-6.6, 13.8, 0.8), (1.15, 1.15, 1.05), 5, part_id=5)
    sc.sculpt_ellipsoid((6.6, 13.8, 0.8), (1.15, 1.15, 1.05), 5, part_id=6)


def _ui_post_portal_gem(albedo: np.ndarray, emissive: np.ndarray, buf: SculptBuffer) -> None:
    _paint_part_glint(albedo, emissive, buf, 4, rgb=(255, 255, 255), emit=False, cross=True, upper_left=False)


def bake_upgraded_ui_icons(
    ui_dir: Path,
    palettes: dict[str, list[tuple[int, int, int]]],
) -> dict[str, Image.Image]:
    """
    Render and save all 12 crisp upgraded 24x24 RGBA Pixel-PBR Class & HUD UI icons into `ui_dir`.
    Returns dict mapping exact filename -> PIL RGBA Image (24x24).
    """
    out_dir = Path(ui_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    ui_specs: list[tuple[str, dict[str, Any]]] = [
        ("class_icon_melee.png", {
            "build_fn": _ui_build_melee,
            "mats": {1: "silver", 2: "solar_gold", 3: "blood_ruby", 4: "dark_steel", 5: "crimson_core"},
            "emissive": {5: ((255, 206, 212), (242, 48, 76))},
            "spec_mats": {1, 2, 4},
            "yaw_deg": -8.0, "pitch_deg": 8.0,
        }),
        ("class_icon_ranger.png", {
            "build_fn": _ui_build_ranger,
            "mats": {1: "emerald", 2: "gold", 3: "oak_wood", 4: "cyan_core", 5: "starlight_blue"},
            "emissive": {4: ((210, 254, 255), (76, 224, 255))},
            "spec_mats": {1, 2},
            "yaw_deg": -6.0, "pitch_deg": 6.0,
        }),
        ("class_icon_mage.png", {
            "build_fn": _ui_build_mage,
            "mats": {1: "starlight_blue", 2: "cyan_core", 3: "gold", 4: "aether_violet"},
            "emissive": {2: ((214, 255, 255), (82, 226, 255))},
            "spec_mats": {1, 3, 4},
            "yaw_deg": -10.0, "pitch_deg": 8.0,
        }),
        ("class_icon_summoner.png", {
            "build_fn": _ui_build_summoner,
            "mats": {1: "aether_violet", 2: "gold", 3: "void_core", 4: "cyan_core", 5: "solar_gold"},
            "emissive": {
                3: ((242, 208, 255), (168, 78, 242)),
                4: ((210, 254, 255), (76, 224, 255)),
            },
            "spec_mats": {1, 2, 5},
            "yaw_deg": -8.0, "pitch_deg": 8.0,
        }),
        ("class_icon_rogue.png", {
            "build_fn": _ui_build_rogue,
            "mats": {1: "dark_steel", 2: "void_purple", 3: "blood_ruby", 4: "silver", 5: "crimson_core"},
            "emissive": {5: ((255, 206, 212), (242, 46, 78))},
            "spec_mats": {1, 4},
            "yaw_deg": -6.0, "pitch_deg": 6.0,
        }),
        ("class_icon_paladin.png", {
            "build_fn": _ui_build_paladin,
            "mats": {1: "paladin_ivory", 2: "gold", 3: "solar_gold", 4: "starlight_blue", 5: "cyan_core"},
            "emissive": {5: ((214, 255, 255), (80, 226, 255))},
            "spec_mats": {1, 2, 3},
            "yaw_deg": -12.0, "pitch_deg": 8.0,
        }),
        ("class_icon_bard.png", {
            "build_fn": _ui_build_bard,
            "mats": {1: "bard_magenta", 2: "sakura_pink", 3: "gold", 4: "solar_gold", 5: "gold_core"},
            "emissive": {5: ((255, 252, 204), (255, 206, 68))},
            "spec_mats": {2, 3, 4},
            "yaw_deg": -8.0, "pitch_deg": 8.0,
        }),
        ("class_icon_alchemist.png", {
            "build_fn": _ui_build_alchemist,
            "mats": {1: "toxic_lime", 2: "lime_core", 3: "glass_ice", 4: "brass", 5: "oak_wood"},
            "emissive": {2: ((222, 255, 184), (118, 236, 62))},
            "spec_mats": {3, 4},
            "yaw_deg": -10.0, "pitch_deg": 9.0,
        }),
        ("class_icon_reaper.png", {
            "build_fn": _ui_build_reaper,
            "mats": {1: "obsidian", 2: "ivory_bone", 3: "soul_teal", 4: "cyan_core", 5: "dark_steel"},
            "emissive": {4: ((214, 255, 255), (76, 234, 240))},
            "spec_mats": {1, 5},
            "yaw_deg": -6.0, "pitch_deg": 6.0,
        }),
        ("class_icon_chronomancer.png", {
            "build_fn": _ui_build_chronomancer,
            "mats": {1: "brass", 2: "gold", 3: "glass_ice", 4: "cyan_core", 5: "chrono_teal"},
            "emissive": {4: ((210, 254, 255), (74, 224, 252))},
            "spec_mats": {1, 2, 3},
            "yaw_deg": -12.0, "pitch_deg": 10.0,
        }),
        ("ui_coin_gold.png", {
            "build_fn": _ui_build_coin_gold,
            "mats": {1: "gold", 2: "solar_gold", 3: "brass", 4: "gold_core"},
            "spec_mats": {1, 2, 3},
            "yaw_deg": -16.0, "pitch_deg": 10.0,
            "post_fn": _ui_post_coin_gold,
        }),
        ("ui_portal_gem.png", {
            "build_fn": _ui_build_portal_gem,
            "mats": {1: "aether_violet", 2: "cyan_core", 3: "gold", 4: "solar_gold", 5: "void_purple"},
            "emissive": {2: ((212, 255, 255), (78, 226, 255))},
            "spec_mats": {1, 3, 4},
            "yaw_deg": -10.0, "pitch_deg": 9.0,
            "post_fn": _ui_post_portal_gem,
        }),
    ]

    result: dict[str, Image.Image] = {}
    for fname, cfg in ui_specs:
        im = _render_ui_icon_24(
            build_fn=cfg["build_fn"],
            mats=cfg["mats"],
            palettes=palettes,
            emissive=cfg.get("emissive"),
            spec_mats=cfg.get("spec_mats"),
            yaw_deg=cfg.get("yaw_deg", -10.0),
            pitch_deg=cfg.get("pitch_deg", 8.0),
            post_fn=cfg.get("post_fn"),
        )
        im.save(out_dir / fname)
        result[fname] = im

    return result


# ==============================================================================
# STANDALONE VALIDATION GATE (22 ITEM SPECS + 12 UI ICONS, 0 CLIPS)
# ==============================================================================
if __name__ == "__main__":
    specs = get_specs()
    assert len(specs) == 23, f"Expected 23 specs, got {len(specs)}"
    validate_module_specs(specs, label="ext_accessories_and_consumables")

    palettes = build_item_palettes()
    with tempfile.TemporaryDirectory() as tmp_dir:
        ui_icons = bake_upgraded_ui_icons(Path(tmp_dir), palettes)
        assert len(ui_icons) == 12, f"Expected 12 UI icons, got {len(ui_icons)}"
        min_ui_px = 9999
        min_ui_name = ""
        for fname, im in ui_icons.items():
            assert im.size == (24, 24), f"{fname}: bad UI icon size {im.size}"
            alpha = np.asarray(im)[..., 3] > 0
            px_cnt = int(np.sum(alpha))
            assert px_cnt >= 70, f"{fname}: UI icon too sparse ({px_cnt} px < 70)"
            assert not _has_border_touch_24(im), f"{fname}: UI icon touches 24x24 border!"
            if px_cnt < min_ui_px:
                min_ui_px = px_cnt
                min_ui_name = fname
        print(
            f"[OK:ui_icons_24] Verified {len(ui_icons)} crisp 24x24 UI icons "
            f"(0 clips, min fill={min_ui_px}px on '{min_ui_name}')!"
        )
