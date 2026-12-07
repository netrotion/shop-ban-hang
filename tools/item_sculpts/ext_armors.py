"""
Extended Atlas Armor Sculpting Pack (Slots 20..46 — 9 Bespoke 3-Piece Class Armor Sets = 27 Items).

Studio-grade True 2D3D / HD-2D sculptural armor pieces for Aetherfall: Terraria 3D2D.
Every single class set has an unmistakable bespoke 3D silhouette (helms/hoods/hats/masks/miters,
cuirasses/longcoats/robes/hauberks/doublets/greatcoats/ribcages/clockwork-coats, and winged
sabatons/tracker boots/cloud-toe slippers/tabi/cathedral greaves/cavalier boots/pipe-gaiters/
bone-sabatons/cogwheel greaves), rich part-aware crease AO, 3D surface reliefs, metallic specular
response, and strictly selective HDR emissive focal cores.

Note on rotations: `rot_x`, `rot_y`, `rot_z` from `lib_item_sculptor` take DEGREES.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

_ROOT = Path(__file__).resolve().parent.parent.parent
_TOOLS = _ROOT / "tools"
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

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
    rot_x,
    rot_y,
    rot_z,
    validate_module_specs,
)


# ==============================================================================
# SHARED BESPOKE ITEM-SCALE SCULPTING HELPERS (DEGREES-SAFE ROTATIONS)
# ==============================================================================

def _h_torus(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    major_r: float,
    minor_r: float,
    mat_id: int,
    part_id: int,
    tilt_x_deg: float = 0.0,
    tilt_z_deg: float = 0.0,
    arc_rad: float = math.tau,
    start_rad: float = 0.0,
    n_seg: int = 20,
    n_sides: int = 8,
    relief: int = RELIEF_NONE,
) -> None:
    """Horizontal ring torus lying in XZ plane (axis +Y), with optional X/Z tilt in degrees."""
    R = rot_z(tilt_z_deg) @ rot_x(90.0 + tilt_x_deg)
    sc.add_ring_torus(
        center,
        major_r,
        minor_r,
        mat_id,
        part_id,
        rot_mat=R,
        arc_rad=arc_rad,
        start_rad=start_rad,
        n_seg=n_seg,
        n_sides=n_sides,
        relief=relief,
    )


def _add_plume_feather(
    sc: ItemSculptBuilder,
    p0: tuple[float, float, float],
    p_mid: tuple[float, float, float],
    p_tip: tuple[float, float, float],
    width: float,
    mat_id: int,
    part_id: int,
    normal_hint: tuple[float, float, float] = (0.0, 0.25, 0.96),
    relief: int = RELIEF_FEATHER_BARBS,
) -> None:
    """Curved individual plume/wing feather vane with cambered rachis at item scale."""
    sc._add_single_feather(
        np.asarray(p0, dtype=np.float32),
        np.asarray(p_mid, dtype=np.float32),
        np.asarray(p_tip, dtype=np.float32),
        width,
        mat_id,
        part_id,
        np.asarray(normal_hint, dtype=np.float32),
        relief=relief,
    )


def _add_mini_wing_crest(
    sc: ItemSculptBuilder,
    root: tuple[float, float, float],
    mid: tuple[float, float, float],
    tip: tuple[float, float, float],
    side: float,
    mat_arm: int,
    mat_primary: int,
    mat_tip: int,
    part_base: int,
    n_feathers: int = 5,
    feather_len: float = 5.4,
    feather_width: float = 1.35,
    sweep_vec: tuple[float, float, float] = (0.28, -0.45, -0.82),
) -> None:
    """Item-scale sculpted layered angelic/cathedral wing crest with fanned individual feathers."""
    r_p = np.asarray(root, dtype=np.float32)
    m_p = np.asarray(mid, dtype=np.float32)
    t_p = np.asarray(tip, dtype=np.float32)

    # Leading-edge sculpted gold/ivory wing-arm arch
    sc.add_spline_tube(
        [tuple(r_p), tuple(m_p), tuple(t_p)],
        [0.95, 0.72, 0.34],
        [0.75, 0.56, 0.28],
        mat_id=mat_arm,
        part_id=part_base,
        relief=RELIEF_FLUTED_ARMOR,
        n_rings=8,
        n_sides=8,
    )

    sw = np.asarray([sweep_vec[0] * side, sweep_vec[1], sweep_vec[2]], dtype=np.float32)
    sw = sw / max(1e-5, float(np.linalg.norm(sw)))
    n_hint = np.array([side * 0.25, 0.25, 0.94], dtype=np.float32)

    for fi in range(n_feathers):
        u = fi / max(1, n_feathers - 1)
        # Quadratic Bezier point along wing leading edge
        b0 = (1.0 - u) * (1.0 - u) * r_p + 2.0 * (1.0 - u) * u * m_p + (u * u) * t_p
        tang = 2.0 * (1.0 - u) * (m_p - r_p) + 2.0 * u * (t_p - m_p)
        tang = tang / max(1e-5, float(np.linalg.norm(tang)))
        fdir = sw * (1.0 - 0.42 * u) + tang * (0.22 + 0.52 * u)
        fdir = fdir / max(1e-5, float(np.linalg.norm(fdir)))
        flen = feather_len * (0.65 + 0.48 * math.sin(min(1.0, u * 1.15) * math.pi * 0.75))
        fmid = b0 + fdir * (flen * 0.52) + np.array([0.0, 0.35, 0.35], dtype=np.float32)
        ftip = b0 + fdir * flen + np.array([side * 0.35, -0.35, -0.35], dtype=np.float32)
        fmat = mat_tip if fi >= n_feathers - 1 else mat_primary
        _add_plume_feather(
            sc,
            tuple(b0),
            tuple(fmid),
            tuple(ftip),
            feather_width * (0.85 + 0.22 * (1.0 - abs(u - 0.5))),
            fmat,
            part_base + 1 + (fi % 3),
            normal_hint=tuple(n_hint),
        )


def _add_raised_cross(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    w_arm: float,
    h_up: float,
    h_down: float,
    thickness: float,
    mat_id: int,
    part_id: int,
    rot_mat: np.ndarray | None = None,
) -> None:
    """Crisp 3D raised Templar/Latin cross emblem with subtle flared pattee tips."""
    R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
    c = np.asarray(center, dtype=np.float32)

    def _pt(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = c + R @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Vertical post
    sc.sculpt_capsule(_pt(0.0, -h_down, 0.0), _pt(0.0, h_up, 0.0), thickness * 0.92, thickness * 0.92, mat_id, part_id, flat_caps=True)
    # Horizontal crossbar
    sc.sculpt_capsule(_pt(-w_arm, 0.0, 0.0), _pt(w_arm, 0.0, 0.0), thickness * 0.88, thickness * 0.88, mat_id, part_id, flat_caps=True)
    # Subtle flared terminals
    for px, py in ((0.0, h_up), (0.0, -h_down), (-w_arm, 0.0), (w_arm, 0.0)):
        sc.sculpt_ellipsoid(_pt(px, py, 0.0), (thickness * 1.15, thickness * 1.15, thickness * 0.85), mat_id, part_id, local_rot=R)


# ==============================================================================
# SET 1 — SOLAR VANGUARD (Slots 20..22)
# ==============================================================================

def _build_helm_solar_vanguard(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_gold = m["solar_gold"]
    m_obs = m["obsidian"]
    m_crim = m["crimson_metal"]
    m_flm = m["flame_orange"]
    m_core = m["flame_core"]

    # Heavy beveled obsidian & solar-gold gorget base collar
    _h_torus(sc, (0.0, 4.0, 0.0), 6.2, 1.35, m_obs, 1, n_seg=20, n_sides=8)
    _h_torus(sc, (0.0, 4.6, 0.2), 6.0, 0.85, m_gold, 2, n_seg=20, n_sides=8)

    # Fluted obsidian inner helm shell (dome + neck guard)
    def _dome_r(vt: float, th: float) -> tuple[float, float]:
        # Pointed chin-bevor at front (+Z, sin(th)>0), broad brow, crowned apex
        front = max(0.0, math.sin(th))
        back = max(0.0, -math.sin(th))
        if vt < 0.28:
            u = vt / 0.28
            rx = 5.4 + 1.0 * u
            rz = 5.6 + 1.2 * u + 1.1 * front * (1.0 - u * 0.4) + 0.8 * back * (1.0 - u)
        elif vt < 0.72:
            u = (vt - 0.28) / 0.44
            rx = 6.4 + 0.4 * math.sin(u * math.pi)
            rz = 6.8 + 0.5 * front * math.sin(u * math.pi)
        else:
            u = (vt - 0.72) / 0.28
            c = math.cos(u * math.pi * 0.48)
            rx = max(0.7, 6.4 * c)
            rz = max(0.7, 6.8 * c)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 4.2, 0.0), (0.0, 10.6, 0.0), (0.0, 17.0, -0.3)],
        _dome_r,
        m_obs,
        3,
        relief=RELIEF_FLUTED_ARMOR,
        n_rings=14,
        n_sides=22,
    )

    # Sculpted solar-gold layered cheek plates & angular chin bevor
    for side in (-1.0, 1.0):
        sc.add_beveled_box(
            (side * 4.5, 8.2, 3.8),
            (3.4, 5.8, 3.6),
            0.75,
            m_gold,
            4 if side < 0 else 5,
            rot_mat=rot_y(side * 34.0) @ rot_z(-side * 12.0),
            relief=RELIEF_FLUTED_ARMOR,
            top_scale=0.88,
        )
        # Swept golden temple wing-fins flanking the helm
        sc.add_spline_tube(
            [(side * 5.8, 10.6, 1.2), (side * 8.6, 12.2, -1.0), (side * 10.4, 15.2, -3.5)],
            [1.15, 0.85, 0.28],
            [0.55, 0.45, 0.18],
            mat_id=m_gold,
            part_id=6 if side < 0 else 7,
            n_rings=8,
            n_sides=8,
        )

    # Chin plate & golden brow diadem
    sc.add_beveled_box((0.0, 5.8, 5.6), (4.6, 2.8, 2.4), 0.6, m_gold, 8, rot_mat=rot_x(18.0), top_scale=0.82)
    _h_torus(sc, (0.0, 13.0, 0.4), 6.55, 0.95, m_gold, 9, tilt_x_deg=8.0, n_seg=22, n_sides=8)

    # Raised solar-gold T-visor brow & recessed blazing flame_core T-slit!
    sc.add_beveled_box((0.0, 12.0, 6.3), (6.8, 1.35, 1.8), 0.35, m_gold, 10, rot_mat=rot_x(-8.0))
    # Deep dark obsidian visor recess framing the fiery T-slit
    sc.add_beveled_box((0.0, 9.6, 6.15), (6.0, 3.6, 1.4), 0.25, m_obs, 11)
    # Blazing HDR flame_core T-visor (proud horizontal ocular bar + vertical nasal fire slit!)
    sc.sculpt_capsule((-3.1, 10.6, 7.05), (3.1, 10.6, 7.05), 0.72, 0.72, m_core, 12)
    sc.sculpt_capsule((0.0, 10.6, 7.20), (0.0, 6.9, 6.95), 0.68, 0.48, m_core, 12)
    # Crimson nasal bridge ridge above T-slit
    sc.sculpt_capsule((0.0, 11.8, 7.25), (0.0, 13.8, 6.75), 0.65, 0.50, m_crim, 13)

    # Iconic radiating 7-spike golden solar crest crown fanning over the brow
    ray_specs = [
        (-56.0, 5.4, 0.85),
        (-36.0, 6.8, 0.95),
        (-18.0, 5.8, 0.88),
        (0.0, 8.2, 1.15),
        (18.0, 5.8, 0.88),
        (36.0, 6.8, 0.95),
        (56.0, 5.4, 0.85),
    ]
    for idx, (ang_deg, rlen, rrad) in enumerate(ray_specs):
        rad = math.radians(ang_deg)
        sx = math.sin(rad)
        cy = math.cos(rad)
        base = (sx * 4.8, 13.6 + cy * 1.4, 2.6 - abs(sx) * 1.4)
        dvec = (sx * 0.92, cy * 0.96, -0.18)
        sc.add_crystal_prism(base, dvec, rlen, rrad, m_gold if idx % 2 == 0 else m_flm, 14 + idx, n_sides=6, tip_frac=0.45)

    # Central forehead sun-jewel at base of solar crown
    sc.add_faceted_gem((0.0, 13.6, 6.7), (1.35, 1.55, 1.05), m_core, 22, n_sides=6)

    # Swept phoenix-plume ridge arching over top crown toward the back (-Z)
    sc.add_spline_tube(
        [(0.0, 15.8, 1.5), (0.0, 18.8, -1.6), (0.0, 17.6, -5.8), (0.0, 13.2, -8.5)],
        [1.15, 1.45, 1.25, 0.45],
        [1.65, 2.05, 1.75, 0.55],
        mat_id=m_crim,
        part_id=23,
        relief=RELIEF_FEATHER_BARBS,
        n_rings=12,
        n_sides=10,
    )
    # Blazing flame-orange phoenix tail fronds sweeping off the ridge
    for dy_off, z_off, r_len in ((0.8, -2.5, 5.6), (-0.4, -4.8, 5.0)):
        _add_plume_feather(
            sc,
            (0.0, 17.2 + dy_off, z_off),
            (0.0, 18.8 + dy_off, z_off - r_len * 0.52),
            (0.0, 15.5 + dy_off, z_off - r_len),
            1.75,
            m_flm,
            24,
            normal_hint=(1.0, 0.2, 0.1),
        )


def _build_chest_solar_vanguard(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_gold = m["solar_gold"]
    m_obs = m["obsidian"]
    m_crim = m["crimson_metal"]
    m_flm = m["flame_orange"]
    m_core = m["flame_core"]

    # Obsidian armored midsection & under-cuirass core
    def _obs_core(vt: float, th: float) -> tuple[float, float]:
        front = max(0.0, math.sin(th))
        if vt < 0.35:
            u = vt / 0.35
            rx = 6.2 - 0.8 * u
            rz = 4.2 - 0.3 * u
        elif vt < 0.80:
            u = (vt - 0.35) / 0.45
            rx = 5.4 + 2.8 * math.sin(u * math.pi * 0.55)
            rz = 3.9 + 1.8 * math.sin(u * math.pi * 0.65) + 0.7 * front
        else:
            u = (vt - 0.80) / 0.20
            rx = 8.0 - 3.6 * (u ** 1.3)
            rz = 5.4 - 2.2 * (u ** 1.2)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 4.2, 0.0), (0.0, 12.2, 0.0), (0.0, 20.6, 0.0)],
        _obs_core,
        m_obs,
        1,
        relief=RELIEF_FLUTED_ARMOR,
        n_rings=14,
        n_sides=20,
    )

    # Sculpted broad V-tapered solar-gold pectoral breastplate shell over upper torso
    def _pec_plate(vt: float, th: float) -> tuple[float, float]:
        front = max(0.0, math.sin(th))
        rx = 6.2 + 2.6 * math.sin(vt * math.pi * 0.72)
        rz = 4.4 + 1.9 * math.sin(vt * math.pi * 0.78) + 1.15 * front * math.sin(vt * math.pi)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 10.6, 0.2), (0.0, 15.0, 0.3), (0.0, 19.6, 0.1)],
        _pec_plate,
        m_gold,
        2,
        relief=RELIEF_FLUTED_ARMOR,
        n_rings=10,
        n_sides=20,
    )

    # High standing volcanic-obsidian & gold collar gorget
    _h_torus(sc, (0.0, 20.4, 0.0), 4.8, 1.25, m_gold, 3, tilt_x_deg=8.0, n_seg=20, n_sides=8)
    _h_torus(sc, (0.0, 21.5, -0.4), 4.4, 0.95, m_obs, 4, tilt_x_deg=12.0, n_seg=18, n_sides=8)

    # Roaring blazing sun-core sternum medallion (dark obsidian contrast bezel + 8 sun spikes + HDR flame_core gem!)
    sc.sculpt_ellipsoid((0.0, 15.0, 6.05), (3.45, 3.45, 1.45), m_obs, 5)
    sc.add_ring_torus((0.0, 15.0, 6.45), 2.85, 0.78, m_obs, 5, n_seg=18, n_sides=8)
    for si in range(8):
        a = si * math.tau / 8.0
        ca, sa = math.cos(a), math.sin(a)
        p0 = (ca * 2.5, 15.0 + sa * 2.5, 6.35)
        sc.add_crystal_prism(p0, (ca * 0.95, sa * 0.95, 0.14), 2.05 if si % 2 == 0 else 1.35, 0.52, m_gold, 6, n_sides=5)
    sc.add_faceted_gem((0.0, 15.0, 7.25), (1.95, 2.05, 1.35), m_core, 7, n_sides=8)

    # Layered flame-edged winged pauldrons (multi-tiered solar-gold + obsidian + soaring flame tips!)
    for side in (-1.0, 1.0):
        pb = 8 if side < 0 else 13
        # Lower obsidian shoulder guard tier
        sc.sculpt_ellipsoid(
            (side * 9.0, 16.0, 0.0),
            (3.6, 2.5, 4.4),
            m_obs,
            pb,
            local_rot=rot_z(-side * 24.0),
            relief=RELIEF_FLUTED_ARMOR,
        )
        # Upper broad solar-gold domed pauldron
        sc.sculpt_ellipsoid(
            (side * 9.5, 18.2, 0.2),
            (4.1, 2.7, 4.8),
            m_gold,
            pb + 1,
            local_rot=rot_z(-side * 18.0),
            relief=RELIEF_FLUTED_ARMOR,
        )
        # Sweeping golden flame-wing blades rising dramatically from each pauldron!
        sc.add_spline_tube(
            [
                (side * 7.8, 19.6, 0.4),
                (side * 11.4, 21.4, -0.3),
                (side * 13.8, 23.4, -1.2),
            ],
            [1.15, 0.95, 0.28],
            [0.65, 0.55, 0.22],
            mat_id=m_flm,
            part_id=pb + 2,
            n_rings=8,
            n_sides=8,
        )
        sc.add_spline_tube(
            [
                (side * 9.8, 17.6, 0.8),
                (side * 12.8, 19.2, -0.2),
                (side * 14.2, 20.8, -1.0),
            ],
            [0.95, 0.72, 0.25],
            [0.55, 0.42, 0.18],
            mat_id=m_gold,
            part_id=pb + 3,
            n_rings=7,
            n_sides=8,
        )
        # Pauldron front glowing ember stud
        sc.add_faceted_gem((side * 9.6, 18.2, 4.7), (1.0, 1.15, 0.85), m_core, pb + 4, n_sides=6)

    # Heavy golden war-belt & sun clasp
    _h_torus(sc, (0.0, 8.8, 0.1), 6.25, 1.15, m_gold, 19, n_seg=22, n_sides=8)
    sc.add_beveled_box((0.0, 8.8, 6.2), (3.4, 2.5, 1.8), 0.45, m_obs, 20)
    sc.add_faceted_gem((0.0, 8.8, 7.1), (1.05, 1.05, 0.75), m_core, 21, n_sides=6)

    # Segmented crimson-gold faulds & overlapping angled hip tassets
    sc.add_beveled_box((0.0, 5.2, 4.6), (4.2, 5.2, 1.6), 0.45, m_crim, 22, rot_mat=rot_x(-8.0), top_scale=0.82)
    sc.sculpt_capsule((0.0, 3.0, 5.4), (0.0, 7.2, 5.1), 0.55, 0.55, m_gold, 23)
    for side in (-1.0, 1.0):
        sc.add_beveled_box(
            (side * 5.6, 5.4, 2.2),
            (3.8, 5.6, 3.6),
            0.55,
            m_gold,
            24 if side < 0 else 25,
            rot_mat=rot_z(side * 16.0) @ rot_y(side * 22.0),
            relief=RELIEF_FLUTED_ARMOR,
            top_scale=0.84,
        )
        sc.add_beveled_box(
            (side * 6.0, 4.0, 2.4),
            (3.2, 2.0, 3.0),
            0.40,
            m_crim,
            26 if side < 0 else 27,
            rot_mat=rot_z(side * 18.0) @ rot_y(side * 22.0),
        )


def _build_greaves_solar_vanguard(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_gold = m["solar_gold"]
    m_obs = m["obsidian"]
    m_crim = m["crimson_metal"]
    m_flm = m["flame_orange"]
    m_core = m["flame_core"]

    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * 4.9
        lz = 0.7 if side > 0 else -0.7
        pb = 1 + idx * 10

        # Upper obsidian molten-veined thigh cuisse + lower golden fluted shin greave
        sc.add_lofted_shell(
            [(lx, 15.0, lz), (lx, 18.6, lz), (lx, 22.0, lz)],
            lambda vt, th: (2.8 + 0.9 * vt, 3.0 + 0.9 * vt),
            m_obs,
            pb,
            relief=RELIEF_FLUTED_ARMOR,
            n_rings=8,
            n_sides=14,
        )
        _h_torus(sc, (lx, 21.5, lz), 3.7, 0.78, m_gold, pb + 1, n_seg=16, n_sides=8)

        # Lower fluted solar-gold shin plate
        sc.add_lofted_shell(
            [(lx, 5.6, lz), (lx, 10.4, lz + 0.2), (lx, 15.2, lz)],
            lambda vt, th: (2.4 + 0.85 * vt, 2.6 + 0.95 * vt + 0.55 * max(0.0, math.sin(th))),
            m_gold,
            pb + 2,
            relief=RELIEF_FLUTED_ARMOR,
            n_rings=10,
            n_sides=16,
        )
        # Molten vein energy ridge running down outer shin
        sc.add_spline_tube(
            [(lx + side * 2.6, 6.6, lz + 0.4), (lx + side * 3.1, 11.2, lz + 0.8), (lx + side * 3.4, 16.0, lz + 0.4)],
            [0.58, 0.75, 0.58],
            None,
            mat_id=m_flm,
            part_id=pb + 3,
            n_rings=7,
            n_sides=6,
        )

        # Flaring sun-wing knee poleyn & blazing flame_core knee gem!
        sc.sculpt_ellipsoid((lx, 14.6, lz + 2.4), (3.2, 2.4, 2.3), m_gold, pb + 4, relief=RELIEF_FLUTED_ARMOR)
        sc.add_spline_tube(
            [
                (lx + side * 2.2, 14.6, lz + 1.4),
                (lx + side * 5.0, 16.2, lz + 0.2),
                (lx + side * 6.4, 18.4, lz - 1.0),
            ],
            [1.15, 0.88, 0.34],
            [0.55, 0.44, 0.20],
            mat_id=m_gold,
            part_id=pb + 5,
            n_rings=7,
            n_sides=6,
        )
        sc.add_spline_tube(
            [
                (lx + side * 2.4, 13.6, lz + 1.2),
                (lx + side * 4.8, 14.5, lz + 0.0),
                (lx + side * 5.8, 15.8, lz - 1.0),
            ],
            [0.85, 0.65, 0.26],
            [0.42, 0.34, 0.18],
            mat_id=m_flm,
            part_id=pb + 5,
            n_rings=7,
            n_sides=6,
        )
        sc.add_faceted_gem((lx, 14.7, lz + 4.4), (1.22, 1.42, 0.98), m_core, pb + 6, n_sides=6)

        # Crimson ankle wrap + layered winged sun-plate sabaton boot!
        _h_torus(sc, (lx, 6.2, lz + 0.2), 2.55, 0.65, m_crim, pb + 7, n_seg=14, n_sides=8)
        sc.sculpt_capsule(
            (lx, 4.4, lz - 1.2),
            (lx + side * 0.7, 4.0, lz + 5.2),
            2.55,
            1.70,
            m_obs,
            pb + 8,
            relief=RELIEF_FLUTED_ARMOR,
        )
        # Golden armored toe-cap & upturned sun-point
        sc.add_beveled_box(
            (lx + side * 0.45, 4.8, lz + 3.4),
            (3.8, 2.4, 4.4),
            0.65,
            m_gold,
            pb + 9,
            rot_mat=rot_y(side * 8.0) @ rot_x(12.0),
            top_scale=0.72,
        )


# ==============================================================================
# SET 2 — WINDSTRIDER RANGER (Slots 23..25)
# ==============================================================================

def _build_helm_ranger(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_em = m["emerald"]
    m_leaf = m["forest_leaf"]
    m_lw = m["leather_warm"]
    m_ld = m["leather_dark"]
    m_br = m["brass"]
    m_lens = m["aether_cyan"]
    m_sak = m["sakura_pink"]
    m_iv = m["ivory_bone"]

    # Draped emerald mantle collar base
    sc.add_lofted_shell(
        [(0.0, 2.6, 0.0), (0.0, 5.2, 0.0), (0.0, 7.6, 0.0)],
        lambda vt, th: (8.6 - 2.6 * vt, 7.2 - 1.8 * vt),
        m_em,
        1,
        relief=RELIEF_NONE,
        n_rings=8,
        n_sides=20,
    )
    _h_torus(sc, (0.0, 3.2, 0.0), 8.2, 0.75, m_leaf, 2, n_seg=22, n_sides=8)

    # Sculpted pointed falconer hood sweeping backward to a graceful tail!
    sc.add_lofted_shell(
        [
            (0.0, 5.4, 0.4),
            (0.0, 11.4, 0.2),
            (0.0, 16.4, -1.2),
            (0.0, 17.8, -5.6),
            (0.0, 15.2, -9.2),
        ],
        lambda vt, th: (
            (6.8 - 1.8 * vt) * math.sin((0.18 + 0.80 * (1.0 - vt)) * math.pi * 0.55) + 0.5,
            (6.4 - 2.2 * vt) * math.sin((0.18 + 0.80 * (1.0 - vt)) * math.pi * 0.55) + 0.4,
        ),
        m_em,
        3,
        relief=RELIEF_BARK,
        n_rings=14,
        n_sides=20,
        axis_mode="frenet",
    )
    # Folded forest-leaf cowl ARCH framing top & sides of face (open cleanly at bottom for bandana!)
    sc.add_ring_torus(
        (0.0, 11.4, 4.5),
        5.5,
        1.05,
        m_leaf,
        4,
        rot_mat=rot_x(-14.0),
        arc_rad=math.pi * 1.28,
        start_rad=-math.pi * 0.14,
        n_seg=20,
        n_sides=10,
    )

    # Deep shadowy eye hollow inside hood + lower folded leather bandana mask!
    sc.sculpt_ellipsoid((0.0, 11.8, 2.7), (4.6, 4.8, 4.2), m_ld, 5)
    # Sculpted bandana scarf mask covering nose/jaw cleanly over front opening!
    sc.add_lofted_shell(
        [(0.0, 5.8, 3.4), (0.0, 8.6, 4.6), (0.0, 11.0, 4.5)],
        lambda vt, th: (
            4.8 + 0.45 * math.sin(vt * math.pi),
            2.8 + 1.1 * max(0.0, math.sin(th)) * (1.0 - 0.30 * abs(vt - 0.5)),
        ),
        m_lw,
        6,
        relief=RELIEF_BARK,
        n_rings=8,
        n_sides=16,
    )
    # Bandana nose-ridge fold & stitched knot creases
    sc.sculpt_capsule((-3.6, 10.6, 6.2), (3.6, 10.6, 6.2), 0.58, 0.58, m_ld, 7)
    sc.sculpt_capsule((-3.2, 8.2, 6.3), (3.2, 8.2, 6.3), 0.42, 0.42, m_ld, 7)

    # Leather goggle strap around hood brow + TWIN ROUND BRASS GOGGLES pushed onto brow!
    _h_torus(sc, (0.0, 14.0, 0.0), 6.5, 0.62, m_ld, 8, tilt_x_deg=14.0, n_seg=20, n_sides=8)
    for side in (-1.0, 1.0):
        gx = side * 2.45
        gy = 14.3
        gz = 5.6
        g_rot = rot_y(side * 16.0) @ rot_x(-20.0)
        # Round brass goggle bezel ring
        sc.add_ring_torus((gx, gy, gz), 1.85, 0.58, m_br, 9 if side < 0 else 10, rot_mat=g_rot, n_seg=18, n_sides=8)
        # Gleaming convex aether-cyan goggle glass lens
        sc.sculpt_ellipsoid((gx, gy, gz + 0.15), (1.45, 1.45, 0.85), m_lens, 11 if side < 0 else 12, local_rot=g_rot)
    # Brass goggle nose-bridge clasp
    sc.sculpt_capsule((-0.8, 14.4, 6.2), (0.8, 14.4, 6.2), 0.42, 0.42, m_br, 13)

    # Brass plume brooch clasp on right temple (+X) + LONG SWEPT HAWK/SAKURA PLUME FEATHER!
    sc.sculpt_ellipsoid((5.4, 13.8, 2.2), (1.1, 1.35, 1.1), m_br, 14)
    # Primary sweeping lush sakura-pink & ivory hawk feather arching high and back
    _add_plume_feather(
        sc,
        (5.6, 14.2, 2.0),
        (9.2, 20.6, -1.0),
        (12.2, 22.8, -5.8),
        2.35,
        m_sak,
        15,
        normal_hint=(0.15, 0.35, 0.92),
    )
    # Secondary overlapping ivory hawk feather beneath it for rich multi-tone crest
    _add_plume_feather(
        sc,
        (5.4, 13.6, 1.6),
        (8.6, 18.4, -1.8),
        (11.4, 19.6, -6.4),
        1.75,
        m_iv,
        16,
        normal_hint=(0.20, 0.25, 0.94),
    )
    # Feather quill shaft
    sc.add_spline_tube(
        [(5.4, 13.8, 2.1), (8.6, 19.8, -0.8), (11.6, 22.0, -5.2)],
        [0.42, 0.32, 0.16],
        None,
        mat_id=m_iv,
        part_id=17,
        n_rings=8,
        n_sides=6,
    )


def _build_chest_ranger(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_em = m["emerald"]
    m_leaf = m["forest_leaf"]
    m_lw = m["leather_warm"]
    m_ld = m["leather_dark"]
    m_br = m["brass"]
    m_sak = m["sakura_pink"]
    m_slv = m["silver"]

    # Forest-emerald leather brigandine & buckskin longcoat vest (slender agile silhouette with flared coat skirt!)
    def _coat_r(vt: float, th: float) -> tuple[float, float]:
        if vt < 0.38:
            u = vt / 0.38
            rx = 7.4 - 2.0 * u
            rz = 4.9 - 1.1 * u
        elif vt < 0.80:
            u = (vt - 0.38) / 0.42
            rx = 5.4 + 2.2 * math.sin(u * math.pi * 0.55)
            rz = 3.8 + 1.4 * math.sin(u * math.pi * 0.65)
        else:
            u = (vt - 0.80) / 0.20
            rx = 7.5 - 3.4 * (u ** 1.2)
            rz = 5.0 - 2.0 * (u ** 1.2)
        # Front coat-lapel parting notch at bottom
        if vt < 0.34 and math.sin(th) > 0.78:
            rz *= 0.82
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 2.4, 0.0), (0.0, 11.6, 0.0), (0.0, 20.4, 0.0)],
        _coat_r,
        m_em,
        1,
        relief=RELIEF_BARK,
        n_rings=14,
        n_sides=22,
    )

    # Buckskin leather_warm brigandine front chest vest panels & lapels
    for side in (-1.0, 1.0):
        sc.add_beveled_box(
            (side * 2.8, 13.8, 4.2),
            (4.2, 9.2, 2.2),
            0.55,
            m_lw,
            2 if side < 0 else 3,
            rot_mat=rot_y(side * 16.0),
            top_scale=0.92,
        )
        # Flared buckskin lower coat-tails
        sc.add_beveled_box(
            (side * 3.8, 5.4, 3.0),
            (4.6, 6.8, 2.4),
            0.55,
            m_lw,
            4 if side < 0 else 5,
            rot_mat=rot_z(side * 10.0) @ rot_y(side * 18.0),
            top_scale=0.82,
        )

    # Upturned forest-leaf ranger collar
    _h_torus(sc, (0.0, 20.2, 0.0), 4.4, 1.15, m_leaf, 6, tilt_x_deg=10.0, n_seg=20, n_sides=8)

    # Bold diagonal leather arrow-bandolier crossing chest (-X shoulder -> +X hip) with brass buckles!
    band_pts = [
        (-5.8, 19.6, 2.4),
        (-2.2, 16.2, 5.5),
        (1.6, 12.6, 5.7),
        (5.4, 9.0, 3.6),
        (6.4, 7.8, -1.2),
    ]
    sc.add_spline_tube(band_pts, [1.05, 1.15, 1.15, 1.10, 0.95], [0.55, 0.55, 0.55, 0.55, 0.50], mat_id=m_ld, part_id=7, n_rings=14, n_sides=8)
    # Brass bandolier buckles
    for bx, by, bz in ((-2.6, 16.5, 6.0), (1.8, 12.4, 6.2)):
        sc.add_beveled_box((bx, by, bz), (2.2, 1.6, 0.9), 0.25, m_br, 8, rot_mat=rot_z(-40.0))

    # 3 Fletched ranger arrows tucked into the diagonal chest bandolier!
    for ai, off in enumerate((-1.2, 0.0, 1.2)):
        ax0, ay0, az0 = -1.6 + off * 1.15, 14.4 - off * 0.95, 5.8
        ax1, ay1, az1 = ax0 + 2.8, ay0 + 3.2, az0 + 0.6
        sc.sculpt_capsule((ax0 - 1.2, ay0 - 1.4, az0), (ax1, ay1, az1), 0.36, 0.36, m_lw, 9 + ai)
        sc.sculpt_ellipsoid((ax1 + 0.4, ay1 + 0.45, az1 + 0.1), (0.85, 0.55, 0.55), m_sak, 12, local_rot=rot_z(45.0))
        sc.add_crystal_prism((ax0 - 1.2, ay0 - 1.4, az0), (-0.65, -0.75, 0.0), 1.4, 0.42, m_slv, 13, n_sides=4)

    # Waist hunter belt with brass buckle & leather hip pouch
    _h_torus(sc, (0.0, 8.8, 0.0), 5.9, 1.05, m_ld, 14, n_seg=22, n_sides=8)
    sc.add_beveled_box((0.0, 8.8, 5.9), (2.6, 2.1, 1.4), 0.35, m_br, 15)
    sc.add_beveled_box((-5.6, 7.4, 2.8), (2.6, 3.0, 2.2), 0.5, m_lw, 16, rot_mat=rot_y(-28.0))

    # ASYMMETRIC LEAF-SHAPED LEFT ARCHERY PAULDRON (+X side, foreground in 3/4 view!)
    sc.sculpt_ellipsoid((8.6, 17.8, 0.6), (3.8, 2.1, 4.3), m_em, 17, local_rot=rot_z(-22.0), relief=RELIEF_FEATHER_BARBS)
    # Sculpted curved overlapping botanical leaf blade atop the pauldron
    _add_plume_feather(
        sc,
        (5.6, 19.6, 1.2),
        (9.8, 19.0, 1.6),
        (13.6, 15.8, 0.2),
        3.15,
        m_leaf,
        18,
        normal_hint=(0.35, 0.85, 0.38),
        relief=RELIEF_FEATHER_BARBS,
    )
    # Central brass leaf-vein spine on archery pauldron
    sc.add_spline_tube(
        [(6.0, 19.5, 1.4), (9.8, 18.8, 1.8), (13.0, 16.0, 0.5)],
        [0.48, 0.42, 0.18],
        None,
        mat_id=m_br,
        part_id=19,
        n_rings=7,
        n_sides=6,
    )

    # HUNTER SHOULDER CAPELET billowing asymmetrically from the opposite (-X) shoulder!
    sc.sculpt_ellipsoid((-7.8, 18.2, 0.0), (2.9, 2.0, 3.6), m_leaf, 20, local_rot=rot_z(24.0))
    sc.sculpt_ellipsoid((-5.2, 18.8, 3.2), (1.15, 1.15, 0.9), m_br, 21)
    sc.add_billowing_cloth(
        [(-5.5, 19.4, 2.2), (-8.8, 18.2, -1.6), (-3.0, 19.2, -4.6), (4.5, 18.6, -4.4)],
        [(-12.2, 6.2, -1.4), (-9.8, 4.6, -6.2), (-2.0, 4.0, -7.8), (6.5, 5.2, -6.2)],
        mat_id=m_em,
        part_id=22,
        relief=RELIEF_NONE,
        belly=2.0,
        belly_dir=(-0.35, 0.0, -0.94),
        pleat_amp=0.85,
        pleat_freq=3,
        tatter_amp=0.14,
        seed=11,
        n_u=14,
        n_v=10,
        trim_mat=m_leaf,
    )


def _build_greaves_ranger(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_lw = m["leather_warm"]
    m_ld = m["leather_dark"]
    m_em = m["emerald"]
    m_leaf = m["forest_leaf"]
    m_br = m["brass"]

    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * 4.8
        lz = 0.8 if side > 0 else -0.8
        pb = 1 + idx * 10

        # Upper dark-leather riding trousers peeking above folded boot cuffs
        sc.add_lofted_shell(
            [(lx, 17.0, lz), (lx, 19.6, lz), (lx, 22.0, lz)],
            lambda vt, th: (2.75 + 0.65 * vt, 2.85 + 0.65 * vt),
            m_ld,
            pb,
            n_rings=6,
            n_sides=14,
        )

        # Agile buckskin tracker boot shaft with wide FOLDED OVER TOP CUFF!
        sc.add_lofted_shell(
            [(lx, 5.4, lz), (lx, 11.8, lz), (lx, 17.8, lz)],
            lambda vt, th: (
                2.35 + 0.75 * vt + (1.05 if vt > 0.76 else 0.0),
                2.45 + 0.75 * vt + (1.05 if vt > 0.76 else 0.0),
            ),
            m_lw,
            pb + 1,
            relief=RELIEF_BARK,
            n_rings=12,
            n_sides=16,
        )
        # Folded cuff lip roll rim
        _h_torus(sc, (lx, 15.2, lz), 3.35, 0.72, m_lw, pb + 2, tilt_x_deg=10.0, n_seg=16, n_sides=8)

        # Pointed forest-emerald LEAF-SHAPED SHIN GUARD strapped over front of shin!
        _add_plume_feather(
            sc,
            (lx, 6.6, lz + 2.8),
            (lx, 11.8, lz + 3.6),
            (lx, 17.4, lz + 3.2),
            2.45,
            m_em,
            pb + 3,
            normal_hint=(0.0, 0.1, 0.99),
            relief=RELIEF_FEATHER_BARBS,
        )
        sc.sculpt_capsule((lx, 7.6, lz + 3.4), (lx, 15.8, lz + 3.6), 0.38, 0.25, m_leaf, pb + 4)

        # Twin leather & brass buckle straps around shin & ankle
        for sy in (7.8, 12.2):
            _h_torus(sc, (lx, sy, lz), 2.85, 0.45, m_ld, pb + 5, n_seg=16, n_sides=6)
            sc.add_beveled_box((lx + side * 2.5, sy, lz + 1.5), (1.3, 1.15, 0.9), 0.22, m_br, pb + 6, rot_mat=rot_y(side * 45.0))

        # Sturdy buckskin boot foot + dark treaded sole + BRASS TRACKER SPUR!
        sc.sculpt_capsule((lx, 4.5, lz - 1.1), (lx + side * 0.5, 4.3, lz + 4.8), 2.35, 1.60, m_lw, pb + 7)
        sc.sculpt_capsule((lx, 3.6, lz - 1.2), (lx + side * 0.5, 3.4, lz + 4.9), 2.15, 1.50, m_ld, pb + 8)
        # Brass heel spur bracket & star rowel jutting backward (-Z)
        sc.sculpt_capsule((lx, 4.4, lz - 2.2), (lx, 4.6, lz - 4.8), 0.50, 0.35, m_br, pb + 9)
        sc.add_ring_torus((lx, 4.6, lz - 5.0), 0.95, 0.32, m_br, pb + 9, rot_mat=rot_y(90.0), n_seg=12, n_sides=6)


# ==============================================================================
# SET 3 — ASTRAL SUMMONER (Slots 26..28)
# ==============================================================================

def _build_helm_summoner(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_vio = m["aether_violet"]
    m_vel = m["royal_velvet"]
    m_gold = m["gold"]
    m_mag = m["magenta_core"]
    m_cyn = m["cyan_core"]

    # Flowing royal-violet spirit-caller mantle & pointed mystic hood (with open face cutout!)
    sc.add_lofted_shell(
        [(0.0, 2.4, 0.0), (0.0, 6.2, 0.0), (0.0, 12.2, -0.2), (0.0, 17.6, -1.8)],
        lambda vt, th: (
            8.2 * (1.0 - 0.55 * vt) + 1.2 * math.sin(vt * math.pi),
            6.8 * (1.0 - 0.52 * vt) + 1.4 * math.sin(vt * math.pi),
        ),
        m_vio,
        1,
        relief=RELIEF_BROCADE,
        n_rings=14,
        n_sides=22,
        cutout_fn=lambda vt, th: (0.20 < vt < 0.72) and (math.sin(th) > 0.35),
        double_sided=True,
    )
    # Shadowed inner royal-velvet spirit veil clearly visible inside hood arch!
    sc.sculpt_ellipsoid((0.0, 9.6, 2.2), (4.8, 5.2, 4.2), m_vel, 2)
    # Gold embroidered hood cowl border framing the dark mystic face opening
    sc.add_ring_torus(
        (0.0, 10.2, 4.4),
        5.1,
        0.88,
        m_gold,
        3,
        rot_mat=rot_x(-12.0),
        arc_rad=math.pi * 1.45,
        start_rad=-math.pi * 0.22,
        n_seg=22,
        n_sides=8,
    )

    # Ornate golden brow tiara-circlet with high central diamond peak
    _h_torus(sc, (0.0, 13.6, 0.4), 6.2, 0.92, m_gold, 4, tilt_x_deg=6.0, n_seg=22, n_sides=8)
    sc.add_crystal_prism((0.0, 14.2, 5.8), (0.0, 0.98, 0.16), 4.6, 1.45, m_gold, 5, n_sides=4, tip_frac=0.55)
    # Glowing HDR MAGENTA_CORE third-eye jewel on brow!
    sc.add_faceted_gem((0.0, 14.2, 6.8), (1.45, 1.85, 1.15), m_mag, 6, n_sides=6)

    # CURVED TWIN ASTRAL HORNS sweeping outward & gracefully upward in lyre curves!
    for side in (-1.0, 1.0):
        pts_h = [
            (side * 4.8, 14.0, 1.8),
            (side * 8.4, 15.6, 0.8),
            (side * 10.4, 18.8, -0.4),
            (side * 8.6, 22.6, -0.8),
        ]
        sc.add_spline_tube(
            pts_h,
            [1.45, 1.18, 0.78, 0.24],
            None,
            mat_id=m_gold,
            part_id=7 if side < 0 else 8,
            relief=RELIEF_FLUTED_ARMOR,
            n_rings=12,
            n_sides=10,
        )
        # Amethyst astral band rings around each horn
        sc.add_ring_torus(
            (side * 8.6, 16.0, 0.6),
            1.35,
            0.38,
            m_vio,
            9 if side < 0 else 10,
            rot_mat=rot_y(side * 65.0) @ rot_x(25.0),
            n_seg=12,
            n_sides=6,
        )

    # FLOATING GOLDEN HALO RING suspended behind the crown!
    halo_c = (0.0, 15.6, -4.4)
    sc.add_ring_torus(halo_c, 7.6, 0.75, m_gold, 11, n_seg=28, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # 4 Cardinal astral star-nodes on the halo ring (top, bottom-sides, sides)
    for ang_deg in (0.0, 45.0, 90.0, 135.0, 180.0):
        rad = math.radians(ang_deg)
        nx = math.cos(rad) * 7.6
        ny = 15.6 + math.sin(rad) * 7.6
        sc.add_faceted_gem((nx, ny, -4.4), (1.05, 1.05, 0.85), m_cyn if ang_deg == 90.0 else m_gold, 12, n_sides=4)


def _build_chest_summoner(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_vio = m["aether_violet"]
    m_vel = m["royal_velvet"]
    m_gold = m["gold"]
    m_cyn = m["cyan_core"]
    m_mag = m["magenta_core"]

    # Wide flared royal-violet embroidered liturgical robe body (distinct bell-flared robe silhouette!)
    def _robe_r(vt: float, th: float) -> tuple[float, float]:
        # Wide flowing hem at bottom (vt=0), graceful tapered waist (vt=0.45), noble chest (vt=0.80)
        pleat = 1.0 + 0.06 * math.cos(th * 6.0) * (1.0 - vt)
        if vt < 0.45:
            u = vt / 0.45
            rx = (9.2 - 3.6 * u) * pleat
            rz = (6.6 - 2.4 * u) * pleat
        elif vt < 0.82:
            u = (vt - 0.45) / 0.37
            rx = 5.6 + 2.2 * math.sin(u * math.pi * 0.55)
            rz = 4.2 + 1.3 * math.sin(u * math.pi * 0.65)
        else:
            u = (vt - 0.82) / 0.18
            rx = 7.6 - 3.2 * (u ** 1.3)
            rz = 5.2 - 1.8 * (u ** 1.2)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 2.0, 0.0), (0.0, 11.0, 0.0), (0.0, 20.0, 0.0)],
        _robe_r,
        m_vio,
        1,
        relief=RELIEF_BROCADE,
        n_rings=16,
        n_sides=24,
    )
    # Gold embroidered hem band at bottom of robe
    _h_torus(sc, (0.0, 2.7, 0.0), 8.9, 0.72, m_gold, 2, n_seg=24, n_sides=8)

    # Layered royal-velvet & gold liturgical shoulder mantle (amice capelet covering shoulders gracefully!)
    sc.add_lofted_shell(
        [(0.0, 13.8, 0.0), (0.0, 16.6, 0.0), (0.0, 19.8, 0.0)],
        lambda vt, th: (
            (11.6 - 6.2 * vt) * (1.0 + 0.07 * math.cos(th * 4.0)),
            (6.8 - 2.6 * vt),
        ),
        m_vel,
        3,
        relief=RELIEF_BROCADE,
        n_rings=10,
        n_sides=22,
    )
    _h_torus(sc, (0.0, 14.0, 0.0), 10.6, 0.68, m_gold, 4, n_seg=24, n_sides=8)

    # Clean sculpted golden collar rim (compact so the 5 floating prayer orbs orbit freely above!)
    _h_torus(sc, (0.0, 18.8, 0.0), 4.6, 0.85, m_gold, 5, tilt_x_deg=8.0, n_seg=20, n_sides=8)

    # Draped GOLDEN LITURGICAL STOLE SASH falling down both sides of chest to robe hem!
    for side in (-1.0, 1.0):
        stole_pts = [
            (side * 2.2, 18.4, 3.8),
            (side * 2.6, 13.8, 5.8),
            (side * 2.8, 8.6, 5.6),
            (side * 3.4, 3.2, 6.4),
        ]
        sc.add_spline_tube(
            stole_pts,
            [1.15, 1.25, 1.32, 1.45],
            [0.45, 0.45, 0.45, 0.48],
            mat_id=m_gold,
            part_id=6 if side < 0 else 7,
            relief=RELIEF_FLUTED_ARMOR,
            n_rings=12,
            n_sides=8,
        )
    # Central chest astral brooch & magenta jewel uniting the stole
    sc.add_ring_torus((0.0, 15.4, 6.2), 1.95, 0.55, m_gold, 8, n_seg=16, n_sides=8)
    sc.add_faceted_gem((0.0, 15.4, 6.6), (1.35, 1.55, 1.0), m_mag, 9, n_sides=6)

    # Waist silk cord belt
    _h_torus(sc, (0.0, 9.6, 0.0), 6.0, 0.78, m_gold, 10, n_seg=22, n_sides=8)

    # RING OF 5 LEVITATING GLOWING CYAN_CORE PRAYER ORBS cleanly separated in high halo arc above collar!
    orb_specs = [
        (-10.2, 18.8, 1.8),
        (-5.8, 21.6, 2.2),
        (0.0, 22.8, 2.2),
        (5.8, 21.6, 2.2),
        (10.2, 18.8, 1.8),
    ]
    for oi, (ox, oy, oz) in enumerate(orb_specs):
        sc.sculpt_ellipsoid((ox, oy, oz), (1.42, 1.42, 1.42), m_cyn, 11 + oi)


def _build_greaves_summoner(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_vio = m["aether_violet"]
    m_vel = m["royal_velvet"]
    m_gold = m["gold"]
    m_cyn = m["cyan_core"]

    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * 4.8
        lz = 0.7 if side > 0 else -0.7
        pb = 1 + idx * 9

        # Pleated royal-velvet silk upper trousers
        sc.add_lofted_shell(
            [(lx, 13.8, lz), (lx, 17.6, lz), (lx, 21.0, lz)],
            lambda vt, th: (3.2 + 0.5 * math.sin(vt * math.pi), 3.1 + 0.5 * math.sin(vt * math.pi)),
            m_vel,
            pb,
            relief=RELIEF_BROCADE,
            n_rings=8,
            n_sides=16,
        )
        _h_torus(sc, (lx, 20.6, lz), 3.4, 0.65, m_gold, pb + 1, n_seg=16, n_sides=8)

        # Gilded violet silk-plate shin greaves
        sc.add_lofted_shell(
            [(lx, 4.2, lz), (lx, 9.2, lz), (lx, 14.0, lz)],
            lambda vt, th: (2.25 + 0.85 * vt, 2.35 + 0.85 * vt),
            m_vio,
            pb + 2,
            relief=RELIEF_BROCADE,
            n_rings=10,
            n_sides=16,
        )
        # Golden filigree front shin stripe & lotus cuff
        sc.sculpt_capsule((lx, 5.2, lz + 2.5), (lx, 12.2, lz + 2.9), 0.52, 0.42, m_gold, pb + 3)
        _h_torus(sc, (lx, 13.8, lz), 3.25, 0.62, m_gold, pb + 4, n_seg=16, n_sides=8)

        # Gilded lotus knee arch + FLOATING RUNE KNEE GEM (cyan_core)!
        sc.add_ring_torus((lx, 13.6, lz + 2.8), 1.65, 0.42, m_gold, pb + 5, rot_mat=rot_x(-12.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((lx, 13.8, lz + 4.3), (1.15, 1.45, 0.95), m_cyn, pb + 6, n_sides=4)

        # CURLED ASTRAL CLOUD-TOE BOOTS (exaggerated upturned curled magic slipper tips!)
        toe_pts = [
            (lx, 3.8, lz - 1.0),
            (lx + side * 0.4, 3.1, lz + 2.6),
            (lx + side * 0.9, 3.6, lz + 5.6),
            (lx + side * 1.1, 6.8, lz + 6.3),
            (lx + side * 0.9, 7.6, lz + 4.4),
        ]
        sc.add_spline_tube(
            toe_pts,
            [2.30, 2.05, 1.42, 0.78, 0.46],
            [2.10, 1.80, 1.22, 0.72, 0.46],
            mat_id=m_vio,
            part_id=pb + 7,
            n_rings=14,
            n_sides=10,
        )
        # Gold cloud-scroll tip cap & ankle band
        sc.sculpt_ellipsoid((lx + side * 0.9, 7.5, lz + 4.5), (0.95, 0.95, 0.95), m_gold, pb + 8)
        _h_torus(sc, (lx, 5.2, lz), 2.5, 0.55, m_gold, pb + 8, n_seg=14, n_sides=6)


# ==============================================================================
# SET 4 — NIGHTBLADE ROGUE (Slots 29..31)
# ==============================================================================

def _build_helm_rogue(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_ind = m["rogue_indigo"]
    m_ds = m["dark_steel"]
    m_slv = m["silver"]
    m_crim = m["crimson_metal"]
    m_void = m["void_core"]

    # Sleek anatomical shinobi head-cowl (tapered ninja neck -> rounded stealth cranium dome!)
    def _cowl_r(vt: float, th: float) -> tuple[float, float]:
        if vt < 0.25:
            u = vt / 0.25
            rx = 4.6 + 1.1 * u
            rz = 4.4 + 1.2 * u
        elif vt < 0.70:
            u = (vt - 0.25) / 0.45
            rx = 5.7 + 0.8 * math.sin(u * math.pi)
            rz = 5.6 + 0.9 * math.sin(u * math.pi)
        else:
            u = (vt - 0.70) / 0.30
            c = math.cos(u * math.pi * 0.48)
            rx = max(0.7, 5.9 * c)
            rz = max(0.7, 5.9 * c)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 2.8, 0.0), (0.0, 11.2, 0.0), (0.0, 20.2, -0.4)],
        _cowl_r,
        m_ind,
        1,
        relief=RELIEF_SCALES,
        n_rings=15,
        n_sides=22,
    )
    # Draped ninja cowl shoulder scarf
    _h_torus(sc, (0.0, 4.0, 0.1), 5.6, 1.35, m_ind, 2, tilt_x_deg=8.0, n_seg=20, n_sides=8)
    _h_torus(sc, (0.0, 5.2, 0.3), 5.3, 0.65, m_crim, 3, tilt_x_deg=6.0, n_seg=20, n_sides=8)

    # Armored dark-steel forehead hachigane plate & crimson headband
    _h_torus(sc, (0.0, 14.6, 0.0), 6.25, 0.82, m_crim, 4, tilt_x_deg=6.0, n_seg=22, n_sides=8)
    sc.add_beveled_box((0.0, 14.6, 5.5), (6.4, 2.1, 1.8), 0.45, m_ds, 5, rot_mat=rot_x(-8.0), relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 14.7, 6.5), (0.85, 1.15, 0.65), m_slv, 6, n_sides=4)

    # Deep dark ocular brow visor slit + BRIGHT GLOWING VOID_CORE PREDATORY EYES!
    sc.add_beveled_box((0.0, 11.9, 5.4), (6.6, 2.5, 1.6), 0.25, m_ds, 7)
    for side in (-1.0, 1.0):
        sc.sculpt_capsule(
            (side * 1.05, 11.5, 6.55),
            (side * 3.25, 12.5, 6.05),
            0.72,
            0.42,
            m_void,
            8 if side < 0 else 9,
        )

    # SCULPTED ONI-FANGED DARK-STEEL MENPO HALF-MASK tightly hugging lower jaw!
    sc.add_lofted_shell(
        [(0.0, 5.6, 1.4), (0.0, 8.2, 2.2), (0.0, 10.6, 2.0)],
        lambda vt, th: (
            4.5 + 1.0 * math.sin(vt * math.pi),
            3.6 + 1.6 * max(0.0, math.sin(th)),
        ),
        m_ds,
        10,
        relief=RELIEF_FLUTED_ARMOR,
        n_rings=8,
        n_sides=18,
    )
    for side in (-1.0, 1.0):
        sc.add_beveled_box(
            (side * 3.6, 9.0, 5.0),
            (2.6, 2.4, 1.9),
            0.42,
            m_ds,
            11 if side < 0 else 12,
            rot_mat=rot_y(side * 32.0) @ rot_z(side * 16.0),
        )
        # Bold upturned silver ONI FANGS curving sharply upward from mouth corners!
        sc.add_spline_tube(
            [
                (side * 2.1, 6.8, 6.4),
                (side * 2.7, 8.6, 7.2),
                (side * 2.3, 10.6, 6.8),
            ],
            [0.72, 0.55, 0.20],
            None,
            mat_id=m_slv,
            part_id=13 if side < 0 else 14,
            n_rings=7,
            n_sides=6,
        )
    # Snarling jaw mouth grille vent
    sc.sculpt_capsule((-1.7, 7.2, 6.55), (1.7, 7.2, 6.55), 0.48, 0.48, m_crim, 15)

    # DUAL TRAILING CRIMSON HEADBAND TAILS whipping dynamically behind & sideways!
    sc.sculpt_ellipsoid((-5.0, 14.0, -3.4), (1.35, 1.25, 1.25), m_crim, 16)
    tail_a = [
        (-5.0, 14.0, -3.4),
        (-8.8, 15.6, -4.8),
        (-12.2, 13.6, -6.0),
        (-13.6, 10.0, -6.8),
    ]
    tail_b = [
        (-4.8, 13.2, -3.6),
        (-8.4, 11.4, -5.2),
        (-11.2, 8.8, -6.6),
        (-12.6, 5.4, -7.4),
    ]
    sc.add_spline_tube(tail_a, [1.05, 1.22, 1.00, 0.36], [0.38, 0.38, 0.32, 0.18], mat_id=m_crim, part_id=17, n_rings=12, n_sides=8)
    sc.add_spline_tube(tail_b, [0.95, 1.12, 0.90, 0.32], [0.34, 0.34, 0.30, 0.16], mat_id=m_crim, part_id=18, n_rings=12, n_sides=8)


def _build_chest_rogue(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_ind = m["rogue_indigo"]
    m_ds = m["dark_steel"]
    m_slv = m["silver"]
    m_crim = m["crimson_metal"]
    m_void = m["void_core"]

    # Sleek overlapping dark-indigo & shadow-steel scale hauberk (athletic lithe ninja taper!)
    def _hauberk_r(vt: float, th: float) -> tuple[float, float]:
        if vt < 0.36:
            u = vt / 0.36
            rx = 6.2 - 1.4 * u
            rz = 4.2 - 0.8 * u
        elif vt < 0.82:
            u = (vt - 0.36) / 0.46
            rx = 4.8 + 2.8 * math.sin(u * math.pi * 0.55)
            rz = 3.4 + 1.5 * math.sin(u * math.pi * 0.65)
        else:
            u = (vt - 0.82) / 0.18
            rx = 7.4 - 3.2 * (u ** 1.3)
            rz = 4.6 - 1.8 * (u ** 1.3)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 3.0, 0.0), (0.0, 11.4, 0.0), (0.0, 19.6, 0.0)],
        _hauberk_r,
        m_ind,
        1,
        relief=RELIEF_SCALES,
        n_rings=14,
        n_sides=22,
    )

    # Dark-steel shadow sternum plates layered over upper chest
    for side in (-1.0, 1.0):
        sc.add_beveled_box(
            (side * 3.0, 15.2, 3.8),
            (4.4, 5.4, 2.2),
            0.55,
            m_ds,
            2 if side < 0 else 3,
            rot_mat=rot_y(side * 20.0) @ rot_z(-side * 12.0),
            relief=RELIEF_SCALES,
            top_scale=0.86,
        )

    # HIGH UPTURNED SHADOW-COLLAR flaring sharply around back & sides of neck!
    sc.add_lofted_shell(
        [(0.0, 18.4, -0.4), (0.0, 20.8, -0.9), (0.0, 23.0, -1.6)],
        lambda vt, th: (4.8 + 1.9 * vt, 4.2 + 1.2 * vt),
        m_ind,
        4,
        relief=RELIEF_NONE,
        n_rings=8,
        n_sides=20,
        cap_start=False,
        cap_end=False,
        cutout_fn=lambda vt, th: math.sin(th) > 0.30,
        double_sided=True,
    )
    sc.add_ring_torus(
        (0.0, 22.8, -1.5),
        6.5,
        0.55,
        m_crim,
        5,
        rot_mat=rot_x(90.0),
        arc_rad=math.tau * 0.62,
        start_rad=math.pi * 0.88,
        n_seg=16,
        n_sides=6,
    )

    # Compact razor-sharp layered shadow-steel shinobi shoulder blades
    for side in (-1.0, 1.0):
        pb = 6 if side < 0 else 8
        sc.add_beveled_box(
            (side * 8.6, 17.6, 0.2),
            (4.6, 2.6, 4.6),
            0.55,
            m_ds,
            pb,
            rot_mat=rot_z(-side * 22.0),
            relief=RELIEF_FLUTED_ARMOR,
            top_scale=0.72,
        )
        sc.add_spline_tube(
            [(side * 7.8, 18.8, 0.4), (side * 11.4, 19.6, -0.4), (side * 13.0, 21.0, -1.2)],
            [0.85, 0.65, 0.22],
            [0.45, 0.35, 0.16],
            mat_id=m_slv,
            part_id=pb + 1,
            n_rings=7,
            n_sides=6,
        )

    # Diagonal chest bandolier & 2 BOLD CROSSED SILVER THROWING-KUNAI strapped cleanly across chest!
    sc.add_spline_tube(
        [(-5.6, 18.8, 2.6), (0.0, 14.0, 5.6), (5.2, 9.4, 3.8)],
        [0.95, 1.05, 0.95],
        [0.48, 0.48, 0.48],
        mat_id=m_ds,
        part_id=10,
        n_rings=10,
        n_sides=8,
    )
    for ki, (kx, ky, kz, ang) in enumerate(((-1.2, 14.6, 6.2, 42.0), (1.2, 14.6, 6.3, -42.0))):
        rad = math.radians(ang)
        dx, dy = math.sin(rad), math.cos(rad)
        # Bold razor-bright silver diamond kunai blade crossing cleanly in an X!
        sc.add_crystal_prism((kx - dx * 0.6, ky - dy * 0.6, kz), (dx, dy, 0.06), 4.6, 0.95, m_slv, 11 + ki, n_sides=4, tip_frac=0.65)
        hx, hy = kx - dx * 2.8, ky - dy * 2.8
        sc.sculpt_capsule((kx - dx * 0.6, ky - dy * 0.6, kz), (hx, hy, kz), 0.42, 0.42, m_ind, 14)
        sc.add_ring_torus((hx - dx * 0.85, hy - dy * 0.85, kz + 0.1), 0.78, 0.30, m_crim, 15, n_seg=10, n_sides=6)

    # CRIMSON OBI SASH wrapped snugly around waist + side knot + fluttering crimson sash tails!
    _h_torus(sc, (0.0, 8.6, 0.0), 5.65, 1.25, m_crim, 16, n_seg=22, n_sides=8)
    _h_torus(sc, (0.0, 9.8, 0.0), 5.55, 0.65, m_ds, 17, n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 8.8, 6.6), (0.95, 0.95, 0.75), m_void, 18, n_sides=4)
    # Fluttering crimson obi tails on +X hip
    sc.sculpt_ellipsoid((5.4, 8.2, 2.2), (1.35, 1.35, 1.25), m_crim, 19)
    sc.add_spline_tube(
        [(5.4, 8.0, 2.4), (7.0, 5.2, 3.0), (8.2, 2.4, 2.2)],
        [1.15, 1.05, 0.45],
        [0.42, 0.38, 0.20],
        mat_id=m_crim,
        part_id=20,
        n_rings=8,
        n_sides=8,
    )
    sc.add_spline_tube(
        [(4.8, 7.6, 2.6), (4.6, 4.4, 3.8), (5.2, 1.8, 3.4)],
        [0.95, 0.85, 0.38],
        [0.38, 0.35, 0.18],
        mat_id=m_crim,
        part_id=21,
        n_rings=8,
        n_sides=8,
    )


def _build_greaves_rogue(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_ind = m["rogue_indigo"]
    m_ds = m["dark_steel"]
    m_slv = m["silver"]
    m_crim = m["crimson_metal"]

    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * 4.8
        lz = 0.8 if side > 0 else -0.8
        pb = 1 + idx * 10

        # Tapered agile shinobi leg wraps
        sc.add_lofted_shell(
            [(lx, 4.2, lz), (lx, 12.2, lz), (lx, 20.8, lz)],
            lambda vt, th: (2.05 + 1.15 * vt, 2.15 + 1.15 * vt),
            m_ind,
            pb,
            relief=RELIEF_SCALES,
            n_rings=12,
            n_sides=14,
        )
        # Crisscrossed CRIMSON ANKLE & SHIN WRAPS!
        for wy in (5.2, 7.4, 9.6, 17.8):
            _h_torus(sc, (lx, wy, lz), 2.35 + (wy - 5.0) * 0.08, 0.48, m_crim, pb + 1, tilt_x_deg=12.0 if int(wy) % 2 == 0 else -12.0, n_seg=14, n_sides=6)

        # Compact angular dark-steel shin armor & knee blade guard
        sc.add_beveled_box((lx, 13.6, lz + 2.2), (3.4, 3.2, 2.2), 0.45, m_ds, pb + 2, rot_mat=rot_x(-10.0), top_scale=0.78)
        sc.sculpt_capsule((lx, 11.4, lz + 2.6), (lx, 15.2, lz + 2.8), 0.48, 0.28, m_slv, pb + 3)

        # SWEPT BLADED SHIN-FINS protruding aggressively along the outer calf/shin!
        sc.add_spline_tube(
            [
                (lx + side * 2.2, 6.8, lz - 0.2),
                (lx + side * 4.4, 11.2, lz - 1.2),
                (lx + side * 5.6, 15.8, lz - 2.2),
            ],
            [1.15, 0.92, 0.38],
            [0.48, 0.40, 0.22],
            mat_id=m_slv,
            part_id=pb + 4,
            n_rings=8,
            n_sides=6,
        )
        sc.add_spline_tube(
            [
                (lx + side * 2.1, 5.4, lz - 0.6),
                (lx + side * 3.8, 8.0, lz - 1.6),
                (lx + side * 4.6, 10.4, lz - 2.4),
            ],
            [0.85, 0.68, 0.30],
            [0.38, 0.32, 0.18],
            mat_id=m_ds,
            part_id=pb + 5,
            n_rings=7,
            n_sides=6,
        )

        # STEALTH SPLIT-TOE ARMORED TABI BOOTS (distinct twin forked toe silhouette!)
        sc.sculpt_ellipsoid((lx, 3.5, lz - 0.4), (2.2, 1.65, 2.4), m_ds, pb + 6)
        # Inner big-toe pod
        sc.sculpt_capsule((lx - side * 0.75, 3.0, lz + 0.8), (lx - side * 0.95, 2.8, lz + 4.9), 1.05, 0.82, m_ds, pb + 7)
        # Outer main-toes pod separated cleanly by split gap!
        sc.sculpt_capsule((lx + side * 0.85, 3.0, lz + 0.8), (lx + side * 1.15, 2.8, lz + 4.7), 1.25, 0.95, m_ind, pb + 8)
        # Silver stealth toe-claw tips
        sc.sculpt_ellipsoid((lx - side * 0.95, 2.8, lz + 5.3), (0.65, 0.55, 0.85), m_slv, pb + 9)


# ==============================================================================
# SET 5 — RADIANT PALADIN (Slots 32..34)
# ==============================================================================

def _build_helm_paladin(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_iv = m["paladin_ivory"]
    m_gold = m["gold"]
    m_slv = m["silver"]
    m_blu = m["starlight_blue"]
    m_gcore = m["gold_core"]
    m_obs = m["obsidian"]

    # Tall cathedral-fluted Templar Crusader greathelm barrel
    def _crusader_r(vt: float, th: float) -> tuple[float, float]:
        front = max(0.0, math.sin(th))
        if vt < 0.78:
            rx = 5.9 + 0.45 * math.sin(vt * math.pi)
            rz = 5.9 + 0.85 * front
        else:
            u = (vt - 0.78) / 0.22
            c = math.cos(u * math.pi * 0.46)
            rx = max(0.8, 6.1 * c)
            rz = max(0.8, 6.3 * c)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 3.0, 0.0), (0.0, 10.6, 0.0), (0.0, 17.8, 0.0)],
        _crusader_r,
        m_iv,
        1,
        relief=RELIEF_FLUTED_ARMOR,
        n_rings=14,
        n_sides=22,
    )
    # Golden gorget rim & crown circlet band
    _h_torus(sc, (0.0, 3.4, 0.0), 6.1, 1.08, m_gold, 2, n_seg=22, n_sides=8)
    _h_torus(sc, (0.0, 14.6, 0.1), 6.2, 0.90, m_gold, 3, n_seg=22, n_sides=8)
    # Crown spire finial
    sc.add_crystal_prism((0.0, 17.4, 0.0), (0.0, 1.0, 0.0), 3.4, 1.10, m_gold, 4, n_sides=4)

    # Dark shadowed obsidian Templar eye-slit & breather vents for razor contrast!
    sc.add_beveled_box((0.0, 11.4, 6.15), (7.0, 1.55, 1.35), 0.22, m_obs, 5)
    for side in (-1.0, 1.0):
        for vy in (6.6, 8.2):
            sc.sculpt_capsule((side * 1.8, vy, 6.45), (side * 3.7, vy - 0.2, 6.05), 0.36, 0.36, m_slv, 6)

    # PROMINENT RAISED GOLDEN LATIN CROSS FACIAL GUARD!
    _add_raised_cross(sc, (0.0, 11.4, 7.05), w_arm=4.5, h_up=3.8, h_down=6.2, thickness=0.86, mat_id=m_gold, part_id=7)
    # Central sapphire crest gem at cross brow
    sc.add_faceted_gem((0.0, 14.6, 7.05), (1.18, 1.38, 0.92), m_blu, 8, n_sides=6)

    # TWIN LUSH UPRIGHT-SWEPT IVORY-GOLD CATHEDRAL WING CRESTS flanking the greathelm!
    for side in (-1.0, 1.0):
        _add_mini_wing_crest(
            sc,
            root=(side * 5.8, 12.0, 0.6),
            mid=(side * 8.4, 16.0, -0.8),
            tip=(side * 10.6, 21.4, -2.4),
            side=side,
            mat_arm=m_gold,
            mat_primary=m_iv,
            mat_tip=m_gold,
            part_base=10 if side < 0 else 16,
            n_feathers=5,
            feather_len=5.6,
            feather_width=1.68,
            sweep_vec=(0.15, -0.68, -0.72),
        )

    # RADIANT HDR GOLD_CORE HALO ARCH rising behind the greathelm crown!
    sc.add_ring_torus(
        (0.0, 14.8, -3.6),
        7.8,
        0.78,
        m_gcore,
        22,
        arc_rad=math.pi * 1.18,
        start_rad=-math.pi * 0.09,
        n_seg=22,
        n_sides=8,
    )


def _build_chest_paladin(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_iv = m["paladin_ivory"]
    m_gold = m["gold"]
    m_slv = m["silver"]
    m_blu = m["starlight_blue"]
    m_gcore = m["gold_core"]

    # Cathedral-fluted ivory plate cuirass with proud broad chest taper
    def _paladin_torso(vt: float, th: float) -> tuple[float, float]:
        front = max(0.0, math.sin(th))
        if vt < 0.36:
            u = vt / 0.36
            rx = 6.6 - 1.2 * u
            rz = 4.6 - 0.6 * u
        elif vt < 0.80:
            u = (vt - 0.36) / 0.44
            rx = 5.4 + 3.0 * math.sin(u * math.pi * 0.55)
            rz = 4.0 + 1.9 * math.sin(u * math.pi * 0.68) + 0.9 * front
        else:
            u = (vt - 0.80) / 0.20
            rx = 8.2 - 3.6 * (u ** 1.3)
            rz = 5.6 - 2.2 * (u ** 1.2)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 4.4, 0.0), (0.0, 12.2, 0.0), (0.0, 20.4, 0.0)],
        _paladin_torso,
        m_iv,
        1,
        relief=RELIEF_FLUTED_ARMOR,
        n_rings=14,
        n_sides=22,
    )
    # Vaulted golden gorget & chest arch piping
    _h_torus(sc, (0.0, 20.2, 0.0), 4.9, 1.15, m_gold, 2, tilt_x_deg=8.0, n_seg=20, n_sides=8)
    _h_torus(sc, (0.0, 9.0, 0.0), 6.2, 1.05, m_gold, 3, n_seg=22, n_sides=8)

    # PROMINENT FRONT TABARD DRAPE & RAISED GOLDEN CROSS + SAPPHIRE STERNUM GEM!
    sc.add_beveled_box((0.0, 6.2, 5.2), (5.4, 8.6, 1.4), 0.35, m_blu, 4, rot_mat=rot_x(-6.0), relief=RELIEF_BROCADE, top_scale=0.88)
    # Gold border strips on tabard drape
    for side in (-1.0, 1.0):
        sc.sculpt_capsule((side * 2.4, 2.2, 5.95), (side * 2.1, 9.8, 5.65), 0.42, 0.42, m_gold, 5)
    # Raised golden Templar cross running across sternum and down tabard!
    _add_raised_cross(sc, (0.0, 14.8, 6.4), w_arm=3.8, h_up=3.4, h_down=4.4, thickness=0.78, mat_id=m_gold, part_id=6)
    _add_raised_cross(sc, (0.0, 5.8, 6.1), w_arm=1.8, h_up=1.6, h_down=2.6, thickness=0.48, mat_id=m_gold, part_id=7)
    # Brilliant sapphire sternum gem framed by subtle radiant gold_core setting
    sc.add_ring_torus((0.0, 14.8, 6.8), 1.65, 0.42, m_gcore, 8, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 7.15), (1.45, 1.75, 1.15), m_blu, 9, n_sides=8)

    # TOWERING WINGED CATHEDRAL PAULDRONS!
    for side in (-1.0, 1.0):
        pb = 10 if side < 0 else 17
        # Heavy vaulted ivory shoulder bell
        sc.sculpt_ellipsoid(
            (side * 9.0, 17.6, 0.2),
            (3.9, 2.9, 4.6),
            m_iv,
            pb,
            local_rot=rot_z(-side * 20.0),
            relief=RELIEF_FLUTED_ARMOR,
        )
        # Gold trim rim on pauldron
        sc.add_ring_torus(
            (side * 9.6, 16.4, 0.2),
            3.8,
            0.58,
            m_gold,
            pb + 1,
            rot_mat=rot_z(-side * 22.0) @ rot_x(90.0),
            n_seg=18,
            n_sides=6,
        )
        # Towering angelic wing crest soaring compactly & lushly up off each pauldron!
        _add_mini_wing_crest(
            sc,
            root=(side * 8.0, 18.6, 0.4),
            mid=(side * 10.0, 20.4, -0.5),
            tip=(side * 11.4, 22.2, -1.4),
            side=side,
            mat_arm=m_gold,
            mat_primary=m_iv,
            mat_tip=m_gold,
            part_base=pb + 2,
            n_feathers=5,
            feather_len=4.6,
            feather_width=1.60,
            sweep_vec=(0.14, -0.72, -0.68),
        )

    # Silver chainmail & ivory hip faulds flanking the blue tabard
    for side in (-1.0, 1.0):
        sc.add_beveled_box(
            (side * 5.6, 5.6, 1.8),
            (3.6, 5.4, 3.8),
            0.55,
            m_iv,
            24 if side < 0 else 25,
            rot_mat=rot_z(side * 14.0) @ rot_y(side * 22.0),
            relief=RELIEF_FLUTED_ARMOR,
        )
        sc.sculpt_ellipsoid((side * 5.2, 7.6, 3.2), (1.4, 0.8, 1.4), m_slv, 26)


def _build_greaves_paladin(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_iv = m["paladin_ivory"]
    m_gold = m["gold"]
    m_slv = m["silver"]
    m_blu = m["starlight_blue"]

    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * 4.9
        lz = 0.7 if side > 0 else -0.7
        pb = 1 + idx * 9

        # Heavy cathedral-fluted ivory thigh cuisses & greave shins
        sc.add_lofted_shell(
            [(lx, 5.6, lz), (lx, 13.8, lz), (lx, 22.0, lz)],
            lambda vt, th: (2.6 + 1.15 * vt, 2.8 + 1.15 * vt + 0.45 * max(0.0, math.sin(th))),
            m_iv,
            pb,
            relief=RELIEF_FLUTED_ARMOR,
            n_rings=12,
            n_sides=16,
        )
        # Gold top & ankle riveted plate bands + silver articulated joint ring
        _h_torus(sc, (lx, 21.6, lz), 3.75, 0.75, m_gold, pb + 1, n_seg=16, n_sides=8)
        _h_torus(sc, (lx, 16.8, lz), 3.45, 0.55, m_slv, pb + 2, n_seg=16, n_sides=6)
        _h_torus(sc, (lx, 6.2, lz), 2.75, 0.65, m_gold, pb + 3, n_seg=16, n_sides=8)

        # GOLDEN CROSS-EMBOSSED KNEE POLEYNS (shield-shaped ivory knee cap + bold raised gold cross!)
        sc.add_beveled_box(
            (lx, 14.6, lz + 2.6),
            (4.2, 4.4, 2.4),
            0.65,
            m_iv,
            pb + 4,
            rot_mat=rot_x(-8.0),
            top_scale=0.82,
        )
        _add_raised_cross(sc, (lx, 14.7, lz + 3.95), w_arm=1.55, h_up=1.55, h_down=1.85, thickness=0.48, mat_id=m_gold, part_id=pb + 5)
        sc.add_faceted_gem((lx, 14.7, lz + 4.35), (0.72, 0.85, 0.62), m_blu, pb + 6, n_sides=4)

        # Heavy ivory-and-gold armored crusader sabaton boots with silver lames
        sc.sculpt_capsule((lx, 4.4, lz - 1.2), (lx + side * 0.5, 4.1, lz + 5.0), 2.60, 1.90, m_iv, pb + 7, relief=RELIEF_FLUTED_ARMOR)
        sc.add_beveled_box((lx + side * 0.35, 4.8, lz + 3.6), (3.6, 2.2, 3.6), 0.65, m_gold, pb + 8, rot_mat=rot_x(12.0), top_scale=0.75)
        sc.sculpt_capsule((lx - 1.4, 5.0, lz + 1.8), (lx + 1.4, 5.0, lz + 1.8), 0.55, 0.55, m_slv, pb + 8)


# ==============================================================================
# SET 6 — SAKURA TROUBADOUR BARD (Slots 35..37)
# ==============================================================================

def _build_helm_bard(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_mag = m["bard_magenta"]
    m_iv = m["paladin_ivory"]
    m_sak = m["sakura_pink"]
    m_gold = m["gold"]

    # Jaunty rakish tilt matrix for the entire Cavalier Plumed Hat!
    R_hat = rot_z(11.0) @ rot_x(8.0)

    # Flamboyant WIDE-BRIMMED CAVALIER HAT BRIM (asymmetrically cocked upward on +X side!)
    def _brim_r(vt: float, th: float) -> tuple[float, float]:
        # Sweeping wide elliptical brim with dramatic upturned cavalier roll on right (+X)
        base_r = 6.2 + 7.2 * vt
        wave = 1.0 + 0.14 * math.cos(th * 2.0)
        return base_r * wave, base_r * 0.86 * wave

    # Build thick sculpted wide brim using lofted dome + curled up right lip
    sc.add_lofted_shell(
        [(0.0, 7.0, 0.0), (0.0, 7.9, 0.0), (0.0, 8.6, 0.0)],
        lambda vt, th: (
            (13.2 if vt < 0.5 else 12.6) * (1.0 - 0.08 * abs(math.sin(th))),
            (11.2 if vt < 0.5 else 10.6) * (1.0 - 0.05 * abs(math.cos(th))),
        ),
        m_mag,
        1,
        relief=RELIEF_BROCADE,
        n_rings=6,
        n_sides=28,
        rot_mat=R_hat,
    )
    # Upturned rolled Cavalier side-brim flare on +X side
    sc.add_spline_tube(
        [(6.4, 9.6, 6.2), (11.2, 11.4, 2.2), (12.4, 12.8, -2.0), (8.2, 10.8, -6.4)],
        [1.15, 1.35, 1.35, 1.05],
        [0.75, 0.85, 0.85, 0.70],
        mat_id=m_mag,
        part_id=2,
        n_rings=12,
        n_sides=10,
    )
    # Gold brim piping along the upturned cavalier edge
    sc.add_spline_tube(
        [(6.8, 10.0, 6.6), (11.8, 12.0, 2.2), (13.0, 13.4, -2.0), (8.6, 11.4, -6.6)],
        [0.42, 0.48, 0.48, 0.40],
        None,
        mat_id=m_gold,
        part_id=3,
        n_rings=12,
        n_sides=6,
    )

    # Tapered plush magenta-velvet Cavalier crown rising from center of brim
    sc.add_lofted_shell(
        [(0.0, 8.2, 0.0), (-0.8, 13.2, -0.3), (-1.8, 17.6, -0.6)],
        lambda vt, th: (
            6.5 * (1.0 - 0.34 * vt) + 0.6 * math.sin(vt * math.pi),
            6.2 * (1.0 - 0.34 * vt) + 0.6 * math.sin(vt * math.pi),
        ),
        m_mag,
        4,
        relief=RELIEF_BROCADE,
        n_rings=12,
        n_sides=22,
        rot_mat=R_hat,
    )

    # Braided GOLDEN HATBAND & ornate sakura-gold brooch pinning the upturned brim!
    _h_torus(sc, (-0.3, 9.4, 0.0), 6.75, 0.95, m_gold, 5, tilt_x_deg=8.0, tilt_z_deg=11.0, n_seg=24, n_sides=8)
    sc.add_ring_torus((6.6, 11.2, 2.8), 1.75, 0.55, m_gold, 6, rot_mat=rot_y(50.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((6.8, 11.2, 3.0), (1.15, 1.35, 0.95), m_sak, 7, n_sides=6)

    # SWEEPING LUSH WHITE-SAKURA OSTRICH PLUME cascading dramatically from the brooch!
    # Main monumental white ostrich plume arching high over the crown & curling down the back-left!
    _add_plume_feather(
        sc,
        (6.4, 11.4, 2.4),
        (5.0, 20.2, 0.2),
        (-5.6, 21.8, -3.2),
        3.55,
        m_iv,
        8,
        normal_hint=(0.05, 0.28, 0.96),
    )
    # Lush sakura-pink upper tip cascade feather sweeping beside it
    _add_plume_feather(
        sc,
        (6.8, 11.8, 2.0),
        (8.4, 18.8, -0.4),
        (2.4, 22.4, -2.6),
        2.85,
        m_sak,
        9,
        normal_hint=(0.18, 0.32, 0.93),
    )
    # Graceful third curling sakura plume trailing off to the side
    _add_plume_feather(
        sc,
        (6.8, 11.0, 1.4),
        (11.2, 16.4, -1.8),
        (12.8, 13.4, -5.0),
        2.35,
        m_sak,
        10,
        normal_hint=(0.25, 0.30, 0.92),
    )
    # Soft curly plume quill accents
    sc.add_spline_tube(
        [(6.4, 11.4, 2.4), (4.8, 19.4, 0.4), (-4.0, 20.8, -2.6)],
        [0.50, 0.36, 0.18],
        None,
        mat_id=m_iv,
        part_id=11,
        n_rings=10,
        n_sides=6,
    )


def _build_chest_bard(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_mag = m["bard_magenta"]
    m_iv = m["paladin_ivory"]
    m_sak = m["sakura_pink"]
    m_gold = m["gold"]

    # Tailored aristocratic Renaissance doublet (snug waist + flaring scalloped peplum + harlequin check!)
    def _doublet_r(vt: float, th: float) -> tuple[float, float]:
        if vt < 0.34:
            u = vt / 0.34
            # Flared scalloped peplum skirt tabs
            scallop = 1.0 + 0.08 * math.cos(th * 6.0) * (1.0 - u)
            rx = (7.2 - 2.4 * u) * scallop
            rz = (4.8 - 1.3 * u) * scallop
        elif vt < 0.80:
            u = (vt - 0.34) / 0.46
            rx = 4.8 + 2.4 * math.sin(u * math.pi * 0.55)
            rz = 3.5 + 1.5 * math.sin(u * math.pi * 0.65)
        else:
            u = (vt - 0.80) / 0.20
            rx = 7.0 - 2.8 * (u ** 1.3)
            rz = 4.8 - 1.8 * (u ** 1.2)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 3.2, 0.0), (0.0, 11.6, 0.0), (0.0, 19.8, 0.0)],
        _doublet_r,
        m_mag,
        1,
        relief=RELIEF_HARLEQUIN,
        n_rings=14,
        n_sides=22,
    )

    # Cream silk ruffled Renaissance neck collar & central V-plastron trim
    _h_torus(sc, (0.0, 20.0, 0.0), 4.5, 1.35, m_iv, 2, tilt_x_deg=8.0, n_seg=22, n_sides=10, relief=RELIEF_FEATHER_BARBS)
    _h_torus(sc, (0.0, 19.2, 0.1), 4.9, 0.62, m_gold, 3, tilt_x_deg=8.0, n_seg=20, n_sides=8)
    # Vertical golden doublet button placket
    sc.sculpt_capsule((0.0, 8.8, 5.15), (0.0, 18.6, 5.0), 0.65, 0.65, m_gold, 4)
    for by in (10.6, 13.0, 15.4, 17.6):
        sc.sculpt_ellipsoid((0.0, by, 5.65), (0.68, 0.68, 0.55), m_iv, 5)

    # PUFFED SLASHED RENAISSANCE SHOULDERS (bulbous magenta puffs with vertical cream silk slashes!)
    for side in (-1.0, 1.0):
        pb = 6 if side < 0 else 10
        px = side * 8.6
        py = 17.8
        sc.sculpt_ellipsoid((px, py, 0.2), (3.8, 3.3, 3.8), m_mag, pb, relief=RELIEF_BROCADE)
        # 3 cream silk vertical slash puffs bursting between magenta velvet strips
        for ang_deg in (-36.0, 0.0, 36.0):
            rad = math.radians(ang_deg)
            sx = px + side * 0.4 + math.sin(rad) * 1.4
            sz = 0.2 + math.cos(rad) * 3.2
            sc.sculpt_ellipsoid((sx, py, sz), (0.85, 2.45, 0.95), m_iv, pb + 1, local_rot=rot_y(ang_deg))
        # Gold sleeve cuff & sakura shoulder ribbon
        _h_torus(sc, (px + side * 0.5, py - 2.6, 0.2), 2.8, 0.58, m_gold, pb + 2, tilt_z_deg=-side * 16.0, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((px - side * 2.2, py + 2.0, 1.6), (1.15, 1.05, 1.05), m_gold, pb + 3)

    # GOLDEN BRAIDED AIGUILLETTE CHEST CORDS draping festively from shoulder to center!
    sc.add_spline_tube(
        [(6.4, 19.2, 2.2), (4.4, 15.2, 5.2), (0.6, 14.4, 5.7)],
        [0.48, 0.52, 0.48],
        None,
        mat_id=m_gold,
        part_id=14,
        n_rings=10,
        n_sides=6,
    )
    sc.add_spline_tube(
        [(6.6, 18.4, 2.0), (4.8, 12.6, 5.2), (0.6, 12.2, 5.6)],
        [0.45, 0.50, 0.45],
        None,
        mat_id=m_gold,
        part_id=15,
        n_rings=10,
        n_sides=6,
    )
    # Waist golden sash belt & sakura floral rose clasp
    _h_torus(sc, (0.0, 8.6, 0.0), 5.4, 0.95, m_gold, 16, n_seg=22, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 8.6, 5.6), (1.45, 1.45, 1.05), m_sak, 17)
    # Gold peplum trim hem
    _h_torus(sc, (0.0, 3.6, 0.0), 6.9, 0.58, m_gold, 18, n_seg=24, n_sides=8)

    # JAUNTY BILLOWING HALF-CAPE sweeping dramatically from -X shoulder!
    sc.add_billowing_cloth(
        [(-5.6, 19.4, 2.0), (-9.2, 18.6, -1.6), (-3.5, 19.2, -4.6), (3.8, 18.6, -4.2)],
        [(-13.4, 5.2, -0.8), (-10.6, 3.2, -5.6), (-2.6, 2.8, -7.2), (4.8, 4.2, -5.8)],
        mat_id=m_mag,
        part_id=19,
        relief=RELIEF_BROCADE,
        belly=2.4,
        belly_dir=(-0.45, 0.0, -0.89),
        pleat_amp=0.95,
        pleat_freq=3,
        tatter_amp=0.06,
        seed=23,
        n_u=14,
        n_v=10,
        trim_mat=m_gold,
    )


def _build_greaves_bard(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_mag = m["bard_magenta"]
    m_iv = m["paladin_ivory"]
    m_sak = m["sakura_pink"]
    m_gold = m["gold"]
    m_lw = m["leather_warm"]

    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * 4.9
        lz = 0.8 if side > 0 else -0.8
        pb = 1 + idx * 10

        # Cream silk stockings & ruffled ivory lace cuff peeking crisply above cavalier bucket cuffs!
        sc.add_lofted_shell(
            [(lx, 16.4, lz), (lx, 19.2, lz), (lx, 21.6, lz)],
            lambda vt, th: (2.65 + 0.45 * vt, 2.65 + 0.45 * vt),
            m_iv,
            pb,
            n_rings=8,
            n_sides=14,
        )
        _h_torus(sc, (lx, 18.2, lz), 3.35, 0.68, m_iv, pb + 1, n_seg=18, n_sides=8, relief=RELIEF_FEATHER_BARBS)

        # WIDE-CUFFED MAGENTA-VELVET CAVALIER BOOT with dramatic flared bucket cuff!
        sc.add_lofted_shell(
            [(lx, 5.2, lz), (lx, 11.6, lz), (lx, 17.6, lz)],
            lambda vt, th: (
                2.25 + 0.72 * vt + (1.95 * ((vt - 0.60) / 0.40) if vt > 0.60 else 0.0),
                2.35 + 0.72 * vt + (1.85 * ((vt - 0.60) / 0.40) if vt > 0.60 else 0.0),
            ),
            m_mag,
            pb + 2,
            relief=RELIEF_BROCADE,
            n_rings=12,
            n_sides=18,
        )
        # Gold trim rim on wide cavalier bucket cuff
        _h_torus(sc, (lx, 17.2, lz), 4.65, 0.62, m_gold, pb + 3, tilt_x_deg=8.0, n_seg=18, n_sides=8)

        # GOLDEN BELL-BUCKLES & SAKURA RIBBONS decorating cuff & instep!
        sc.add_beveled_box((lx, 13.8, lz + 3.4), (2.3, 1.9, 1.0), 0.25, m_gold, pb + 4)
        sc.sculpt_ellipsoid((lx + side * 4.2, 15.6, lz + 1.2), (1.12, 1.12, 1.12), m_gold, pb + 5)
        # Fluttering sakura ribbon bow tails hanging from cuff side
        sc.add_spline_tube(
            [(lx + side * 3.8, 15.4, lz + 1.2), (lx + side * 4.8, 12.6, lz + 1.6), (lx + side * 5.0, 9.8, lz + 1.0)],
            [0.68, 0.58, 0.28],
            [0.30, 0.26, 0.16],
            mat_id=m_sak,
            part_id=pb + 6,
            n_rings=7,
            n_sides=6,
        )

        # Cavalier boot foot, gold toe-cap & stacked leather_warm riding heel!
        sc.sculpt_capsule((lx, 4.5, lz - 0.8), (lx + side * 0.6, 4.1, lz + 5.0), 2.30, 1.55, m_mag, pb + 7)
        sc.sculpt_ellipsoid((lx + side * 0.6, 4.2, lz + 5.1), (1.45, 1.15, 1.35), m_gold, pb + 8)
        # Leather sole & distinct cavalier heel block
        sc.sculpt_capsule((lx, 3.4, lz - 1.1), (lx + side * 0.6, 3.2, lz + 4.9), 1.95, 1.35, m_lw, pb + 9)
        sc.add_beveled_box((lx, 3.3, lz - 1.4), (2.8, 1.8, 2.2), 0.3, m_lw, pb + 9)


# ==============================================================================
# SET 7 — PLAGUE-FORGE ALCHEMIST (Slots 38..40)
# ==============================================================================

def _build_helm_alchemist(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_olv = m["alchemist_olive"]
    m_ld = m["leather_dark"]
    m_lw = m["leather_warm"]
    m_br = m["brass"]
    m_lime = m["lime_core"]

    # Waxed olive-leather draped apothecary cowl base & fitted hood dome
    sc.add_lofted_shell(
        [(0.0, 2.6, 0.0), (0.0, 8.6, 0.0), (0.0, 16.4, -0.4)],
        lambda vt, th: (
            8.2 * (1.0 - 0.48 * vt) + 1.4 * math.sin(vt * math.pi),
            7.2 * (1.0 - 0.44 * vt) + 1.4 * math.sin(vt * math.pi),
        ),
        m_olv,
        1,
        relief=RELIEF_BARK,
        n_rings=14,
        n_sides=22,
    )
    # Dark stitched leather plague-doctor low-brimmed hat band atop hood!
    _h_torus(sc, (0.0, 15.2, -0.2), 8.2, 1.15, m_ld, 2, tilt_x_deg=8.0, n_seg=24, n_sides=8)
    sc.add_lofted_shell(
        [(0.0, 15.6, -0.2), (0.0, 18.2, -0.4), (0.0, 20.0, -0.5)],
        lambda vt, th: (5.8 - 1.2 * vt, 5.6 - 1.2 * vt),
        m_ld,
        3,
        relief=RELIEF_NONE,
        n_rings=8,
        n_sides=18,
    )
    _h_torus(sc, (0.0, 16.2, -0.2), 6.0, 0.65, m_br, 4, tilt_x_deg=8.0, n_seg=20, n_sides=8)

    # Riveted dark-leather plague faceplate covering front of hood
    sc.sculpt_ellipsoid((0.0, 10.6, 2.8), (5.2, 4.9, 4.4), m_ld, 5, relief=RELIEF_BARK)

    # ICONIC CURVED DOWNWARD LEATHER PLAGUE-DOCTOR BEAK (long bold forward-downward hook!)
    beak_pts = [
        (0.0, 11.0, 4.9),
        (0.0, 9.8, 8.3),
        (0.0, 7.2, 10.5),
        (0.0, 4.2, 10.7),
    ]
    sc.add_spline_tube(
        beak_pts,
        [2.75, 1.95, 1.15, 0.42],
        [2.95, 2.15, 1.25, 0.46],
        mat_id=m_ld,
        part_id=6,
        relief=RELIEF_BARK,
        n_rings=14,
        n_sides=12,
    )
    # Brass central stitched spine ridge along top of beak + brass breather tip!
    sc.add_spline_tube(
        [(0.0, 12.6, 5.7), (0.0, 11.0, 8.9), (0.0, 8.2, 10.9), (0.0, 4.6, 10.9)],
        [0.45, 0.42, 0.35, 0.28],
        None,
        mat_id=m_br,
        part_id=7,
        n_rings=10,
        n_sides=6,
    )
    sc.sculpt_ellipsoid((0.0, 4.3, 10.7), (0.85, 0.85, 0.85), m_br, 8)
    # Brass leather-strap bands gripping the beak
    sc.add_ring_torus((0.0, 9.0, 9.0), 1.75, 0.38, m_br, 9, rot_mat=rot_x(38.0), n_seg=14, n_sides=6)

    # TWIN GLOWING LIME_CORE CIRCULAR BRASS OCULAR LENSES!
    for side in (-1.0, 1.0):
        ex = side * 2.75
        ey = 12.4
        ez = 6.2
        erot = rot_y(side * 22.0) @ rot_x(-8.0)
        sc.add_ring_torus((ex, ey, ez), 2.05, 0.62, m_br, 10 if side < 0 else 11, rot_mat=erot, n_seg=18, n_sides=8)
        sc.sculpt_ellipsoid((ex, ey, ez + 0.15), (1.55, 1.55, 0.95), m_lime, 12 if side < 0 else 13, local_rot=erot)

    # SIDE RESPIRATOR FILTER CANISTERS with riveted brass housings & breather hoses!
    for side in (-1.0, 1.0):
        pb = 14 if side < 0 else 17
        # Cylindrical brass chemical filter canister projecting from cheek
        sc.sculpt_capsule((side * 4.4, 8.2, 3.8), (side * 7.6, 7.6, 5.2), 1.65, 1.75, m_br, pb, flat_caps=True)
        sc.add_ring_torus((side * 7.4, 7.6, 5.1), 1.75, 0.45, m_ld, pb + 1, rot_mat=rot_y(side * 65.0), n_seg=14, n_sides=6)
        # Ribbed leather breather hose curving down from canister into collar
        sc.add_spline_tube(
            [(side * 6.0, 7.2, 4.2), (side * 6.6, 4.8, 3.2), (side * 4.4, 3.4, 1.8)],
            [0.68, 0.68, 0.68],
            None,
            mat_id=m_lw,
            part_id=pb + 2,
            n_rings=8,
            n_sides=8,
        )


def _build_chest_alchemist(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_olv = m["alchemist_olive"]
    m_ld = m["leather_dark"]
    m_lw = m["leather_warm"]
    m_br = m["brass"]
    m_crim = m["potion_crimson"]
    m_lime = m["lime_core"]
    m_cyn = m["cyan_core"]
    m_gls = m["glass_ice"]

    # Heavy olive-leather apothecary greatcoat with broad buttoned chest & flared lower skirt
    def _greatcoat_r(vt: float, th: float) -> tuple[float, float]:
        if vt < 0.40:
            u = vt / 0.40
            rx = 8.4 - 2.2 * u
            rz = 5.6 - 1.2 * u
        elif vt < 0.80:
            u = (vt - 0.40) / 0.40
            rx = 6.2 + 2.0 * math.sin(u * math.pi * 0.55)
            rz = 4.4 + 1.3 * math.sin(u * math.pi * 0.65)
        else:
            u = (vt - 0.80) / 0.20
            rx = 8.0 - 3.4 * (u ** 1.3)
            rz = 5.5 - 2.0 * (u ** 1.3)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 2.0, 0.0), (0.0, 11.2, 0.0), (0.0, 20.2, 0.0)],
        _greatcoat_r,
        m_olv,
        1,
        relief=RELIEF_BARK,
        n_rings=14,
        n_sides=22,
    )
    # High protective stitched collar & wide brass-riveted shoulder lapels
    _h_torus(sc, (0.0, 20.0, 0.0), 4.9, 1.25, m_ld, 2, tilt_x_deg=10.0, n_seg=20, n_sides=8)

    # Buckled dark-leather heavy acid-proof work apron down lower front!
    sc.add_beveled_box((0.0, 5.8, 5.1), (6.8, 7.6, 1.8), 0.45, m_ld, 3, rot_mat=rot_x(-8.0), relief=RELIEF_BARK, top_scale=0.86)
    _h_torus(sc, (0.0, 9.2, 0.0), 6.5, 1.15, m_lw, 4, n_seg=22, n_sides=8)
    sc.add_beveled_box((0.0, 9.2, 6.5), (2.8, 2.2, 1.4), 0.35, m_br, 5)

    # DIAGONAL LEATHER BANDOLIER holding 3 BRIGHT COLORFUL GLOWING MINI POTION VIALS!
    sc.add_spline_tube(
        [(-6.0, 19.2, 2.4), (-2.2, 16.0, 5.6), (1.8, 12.8, 5.9), (5.6, 9.6, 4.0)],
        [1.25, 1.38, 1.38, 1.25],
        [0.58, 0.58, 0.58, 0.58],
        mat_id=m_ld,
        part_id=6,
        n_rings=12,
        n_sides=8,
    )
    vial_defs = [
        (-3.2, 16.6, 6.45, m_crim, 7),
        (0.0, 14.3, 6.85, m_lime, 8),
        (3.2, 11.9, 6.35, m_cyn, 9),
    ]
    for vx, vy, vz, vmat, vpid in vial_defs:
        # Bright plump glowing liquid potion bulb!
        sc.sculpt_capsule((vx, vy - 1.55, vz), (vx, vy + 0.65, vz), 1.25, 1.15, vmat, vpid)
        # Clear glass neck & brass holster collar + cork
        sc.sculpt_capsule((vx, vy + 0.65, vz), (vx, vy + 1.55, vz), 0.65, 0.58, m_gls, vpid + 3)
        _h_torus(sc, (vx, vy - 0.30, vz), 1.32, 0.34, m_br, vpid + 6, n_seg=12, n_sides=6)
        sc.sculpt_capsule((vx, vy + 1.45, vz), (vx, vy + 2.05, vz), 0.48, 0.54, m_lw, vpid + 3, flat_caps=True)

    # BRASS SHOULDER ALEMBIC BOILER mounted boldly on +X shoulder (foreground in 3/4 view!)
    sc.sculpt_ellipsoid((9.0, 18.2, 0.4), (3.4, 2.4, 3.8), m_ld, 16, local_rot=rot_z(-18.0))
    # Pressurized spherical brass alembic tank + glass sight-dome + glowing green core!
    sc.sculpt_ellipsoid((10.0, 20.6, 0.4), (2.8, 2.9, 2.8), m_br, 17, relief=RELIEF_FLUTED_ARMOR)
    _h_torus(sc, (10.0, 20.6, 0.4), 2.95, 0.48, m_ld, 18, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((10.0, 20.6, 2.8), (1.15, 1.15, 0.95), m_lime, 19)
    # Coiled brass alembic swan-neck condenser pipe curving cleanly over the boiler!
    sc.add_spline_tube(
        [(10.0, 23.0, 0.4), (12.4, 23.4, 0.0), (13.4, 20.6, -0.6), (12.0, 17.4, -0.8)],
        [0.62, 0.55, 0.52, 0.62],
        None,
        mat_id=m_br,
        part_id=20,
        n_rings=10,
        n_sides=8,
    )

    # Opposite (-X) riveted leather-and-brass reinforced pauldron
    sc.sculpt_ellipsoid((-8.8, 17.6, 0.2), (3.5, 2.6, 4.2), m_ld, 21, local_rot=rot_z(22.0), relief=RELIEF_BARK)
    sc.add_ring_torus((-9.4, 16.8, 0.2), 3.4, 0.52, m_br, 22, rot_mat=rot_z(22.0) @ rot_x(90.0), n_seg=16, n_sides=6)


def _build_greaves_alchemist(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_ld = m["leather_dark"]
    m_olv = m["alchemist_olive"]
    m_br = m["brass"]
    m_lime = m["lime_core"]

    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * 4.9
        lz = 0.7 if side > 0 else -0.7
        pb = 1 + idx * 10

        # Heavy acid-resistant olive-and-dark-leather boots
        sc.add_lofted_shell(
            [(lx, 5.8, lz), (lx, 13.8, lz), (lx, 21.8, lz)],
            lambda vt, th: (2.75 + 0.95 * vt, 2.85 + 0.95 * vt),
            m_ld,
            pb,
            relief=RELIEF_BARK,
            n_rings=12,
            n_sides=16,
        )
        # Olive-leather folded knee-cuff gaiter wrap
        sc.add_lofted_shell(
            [(lx, 15.6, lz), (lx, 18.6, lz), (lx, 21.2, lz)],
            lambda vt, th: (3.45 + 0.55 * vt, 3.55 + 0.55 * vt),
            m_olv,
            pb + 1,
            relief=RELIEF_BARK,
            n_rings=8,
            n_sides=16,
        )
        # Riveted brass gaiter buckle straps
        for sy in (8.4, 13.0, 18.0):
            _h_torus(sc, (lx, sy, lz), 3.15 + (sy - 7.6) * 0.08, 0.52, m_br, pb + 2, n_seg=16, n_sides=6)

        # RIVETED BRASS PIPE GAITERS running down the outer side of each boot!
        sc.add_spline_tube(
            [
                (lx + side * 3.3, 7.2, lz + 0.6),
                (lx + side * 4.2, 11.4, lz + 0.6),
                (lx + side * 4.4, 16.0, lz + 0.4),
                (lx + side * 3.6, 19.2, lz + 0.2),
            ],
            [0.78, 0.78, 0.78, 0.72],
            None,
            mat_id=m_br,
            part_id=pb + 3,
            n_rings=10,
            n_sides=8,
        )
        # Pressure flange rings on the pipe gaiter
        for py in (9.2, 14.2):
            _h_torus(sc, (lx + side * 4.2, py, lz + 0.5), 1.05, 0.32, m_ld, pb + 4, n_seg=10, n_sides=6)

        # GLOWING LIME_CORE GAUGE STUDS mounted on knee bezel!
        sc.add_ring_torus((lx, 15.2, lz + 3.3), 1.55, 0.48, m_br, pb + 5, rot_mat=rot_x(-8.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((lx, 15.2, lz + 3.55), (1.15, 1.15, 0.85), m_lime, pb + 6)

        # Heavy acid-resistant dark-leather boot + BULBOUS RIVETED BRASS TOE-CAP!
        sc.sculpt_capsule((lx, 4.7, lz - 1.2), (lx + side * 0.4, 4.4, lz + 4.4), 2.70, 2.30, m_ld, pb + 7)
        sc.sculpt_ellipsoid((lx + side * 0.5, 4.8, lz + 4.5), (2.40, 1.90, 2.20), m_br, pb + 8, relief=RELIEF_FLUTED_ARMOR)
        # Chunky heavy chemical-proof tread sole
        sc.sculpt_capsule((lx, 3.6, lz - 1.3), (lx + side * 0.4, 3.5, lz + 4.9), 2.30, 2.00, m_olv, pb + 9)


# ==============================================================================
# SET 8 — ABYSSAL REAPER (Slots 41..43)
# ==============================================================================

def _build_helm_reaper(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_clk = m["reaper_cloak"]
    m_obs = m["obsidian"]
    m_skl = m["skull_cream"]
    m_tl = m["soul_teal"]
    m_cyn = m["cyan_core"]

    # Tattered obsidian wraith mantle base & draped cowl framing the death-skull OPEN in front!
    sc.add_lofted_shell(
        [(0.0, 2.4, -0.4), (0.0, 5.2, -0.4), (0.0, 8.0, -0.4)],
        lambda vt, th: (
            (8.6 - 2.4 * vt) * (1.0 + 0.14 * math.cos(th * 6.0) * (1.0 - vt)),
            (6.8 - 1.6 * vt),
        ),
        m_clk,
        1,
        relief=RELIEF_BONE_VEIN,
        n_rings=8,
        n_sides=22,
    )
    # Draped pointed wraith hood arching OVER & sweeping BACK into a sharp reaper hood tail!
    sc.add_lofted_shell(
        [(0.0, 6.2, -0.6), (0.0, 12.2, -0.6), (0.0, 17.6, -1.8)],
        lambda vt, th: (
            (7.4 - 1.8 * vt) * (1.0 - 0.55 * max(0.0, vt - 0.72) / 0.28),
            (6.8 - 1.6 * vt) * (1.0 - 0.45 * max(0.0, vt - 0.72) / 0.28),
        ),
        m_clk,
        2,
        relief=RELIEF_BONE_VEIN,
        n_rings=12,
        n_sides=22,
        cutout_fn=lambda vt, th: (0.08 < vt < 0.84) and (math.sin(th) > 0.15),
        double_sided=True,
    )
    # Swept pointed drooping wraith hood tail curving cleanly backward (-Z)
    sc.add_spline_tube(
        [(0.0, 17.2, -2.0), (0.0, 18.2, -5.8), (0.0, 14.6, -9.2)],
        [3.6, 2.1, 0.45],
        [3.2, 1.9, 0.45],
        mat_id=m_clk,
        part_id=3,
        n_rings=10,
        n_sides=10,
    )
    # Overhanging shadowed hood rim framing the pale death-skull arch
    sc.add_ring_torus(
        (0.0, 11.4, 3.6),
        6.1,
        1.15,
        m_obs,
        4,
        rot_mat=rot_x(-14.0),
        arc_rad=math.pi * 1.42,
        start_rad=-math.pi * 0.21,
        n_seg=22,
        n_sides=10,
    )

    # Deep void shadow recess inside hood framing the skull
    sc.sculpt_ellipsoid((0.0, 10.6, 1.8), (5.0, 5.2, 3.8), m_obs, 5)

    # BOLDLY SCULPTED PALE BONE DEATH-SKULL MASK proud & unmistakable inside the cowl!
    # Rounded pale cranium & menacing brow ridge
    sc.sculpt_ellipsoid((0.0, 12.2, 4.4), (4.6, 3.8, 3.6), m_skl, 6, relief=RELIEF_BONE_VEIN)
    # Prominent skeletal cheekbones
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((side * 3.1, 9.6, 5.6), (1.95, 1.55, 1.75), m_skl, 7 if side < 0 else 8, relief=RELIEF_BONE_VEIN)
    # Narrowed grimacing upper skull maxilla & sculpted bone teeth!
    sc.add_beveled_box((0.0, 7.2, 6.0), (4.5, 2.8, 2.2), 0.55, m_skl, 9, relief=RELIEF_BONE_VEIN, top_scale=1.08)
    for tx in (-1.45, -0.48, 0.48, 1.45):
        sc.sculpt_capsule((tx, 5.4, 7.05), (tx, 7.2, 7.10), 0.42, 0.38, m_skl, 10)
    # Dark hollow triangular nasal cavity
    sc.sculpt_ellipsoid((0.0, 9.3, 7.45), (0.88, 1.25, 0.72), m_obs, 11)

    # Deep recessed dark obsidian eye sockets + BLAZING CYAN_CORE WRAITH PUPILS!
    for side in (-1.0, 1.0):
        sc.sculpt_ellipsoid((side * 2.05, 11.4, 6.75), (1.62, 1.38, 1.05), m_obs, 12 if side < 0 else 13)
        sc.sculpt_ellipsoid((side * 2.05, 11.4, 7.65), (0.85, 0.70, 0.72), m_cyn, 14 if side < 0 else 15)
        # Subtle trailing spectral wisp off each wraith eye
        sc.sculpt_capsule((side * 2.3, 11.6, 7.50), (side * 3.8, 12.4, 6.65), 0.42, 0.18, m_tl, 16)

    # JAGGED WROUGHT-IRON CROWN SPIKES rising fiercely ABOVE the dark hood into open silhouette!
    _h_torus(sc, (0.0, 16.0, 0.2), 6.4, 0.82, m_obs, 17, tilt_x_deg=10.0, n_seg=22, n_sides=8)
    crown_spikes = [
        (-52.0, 5.2, 0.88),
        (-26.0, 6.5, 1.00),
        (0.0, 7.5, 1.12),
        (26.0, 6.5, 1.00),
        (52.0, 5.2, 0.88),
    ]
    for ci, (ang_deg, slen, srad) in enumerate(crown_spikes):
        rad = math.radians(ang_deg)
        sx, cy = math.sin(rad), math.cos(rad)
        base = (sx * 5.8, 15.5 + cy * 1.1, 2.2 - abs(sx) * 1.4)
        dvec = (sx * 0.72, 0.96, 0.08)
        sc.add_crystal_prism(base, dvec, slen, srad, m_obs, 18 + ci, n_sides=5, tip_frac=0.52)


def _build_chest_reaper(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_clk = m["reaper_cloak"]
    m_obs = m["obsidian"]
    m_skl = m["skull_cream"]
    m_tl = m["soul_teal"]
    m_cyn = m["cyan_core"]

    # Gaunt shadowed dark-void torso core beneath the skeletal ribcage!
    def _void_torso(vt: float, th: float) -> tuple[float, float]:
        if vt < 0.38:
            u = vt / 0.38
            rx = 5.6 - 1.2 * u
            rz = 3.8 - 0.6 * u
        elif vt < 0.82:
            u = (vt - 0.38) / 0.44
            rx = 4.4 + 2.4 * math.sin(u * math.pi * 0.55)
            rz = 3.2 + 1.4 * math.sin(u * math.pi * 0.65)
        else:
            u = (vt - 0.82) / 0.18
            rx = 6.6 - 2.6 * (u ** 1.3)
            rz = 4.4 - 1.6 * (u ** 1.3)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 3.2, 0.0), (0.0, 11.4, 0.0), (0.0, 19.6, 0.0)],
        _void_torso,
        m_clk,
        1,
        relief=RELIEF_NONE,
        n_rings=12,
        n_sides=20,
    )

    # SCULPTED SKELETAL RIBCAGE wrapping around the dark-void torso!
    # Vertical pale-bone sternum spine (parted in middle for the glowing heart-wisp!)
    sc.sculpt_capsule((0.0, 17.6, 5.2), (0.0, 19.6, 4.6), 0.95, 1.15, m_skl, 2, relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((0.0, 8.6, 4.6), (0.0, 12.2, 4.9), 0.85, 0.95, m_skl, 3, relief=RELIEF_BONE_VEIN)

    # 4 pairs of boldly curved skeletal ribs arching around from back spine to front chest!
    rib_rows = [
        (17.8, 7.6, 5.6, 1.05),
        (15.2, 7.4, 5.8, 0.98),
        (12.6, 6.8, 5.4, 0.92),
        (10.2, 6.0, 4.8, 0.82),
    ]
    for ri, (ry, rx_w, rz_f, r_rad) in enumerate(rib_rows):
        for side in (-1.0, 1.0):
            # Leave chest gap around y=14.5..15.8 so the glowing soul heart-wisp shines right between the ribs!
            front_x = side * (2.4 if ri in (1, 2) else 1.2)
            rib_pts = [
                (side * 1.4, ry + 0.4, -4.4),
                (side * rx_w, ry + 0.2, -0.4),
                (side * (rx_w * 0.82), ry - 0.3, rz_f * 0.72),
                (front_x, ry - 0.6, rz_f),
            ]
            sc.add_spline_tube(
                rib_pts,
                [r_rad * 0.85, r_rad, r_rad * 0.95, r_rad * 0.72],
                None,
                mat_id=m_skl,
                part_id=4 + ri * 2 + (0 if side < 0 else 1),
                relief=RELIEF_BONE_VEIN,
                n_rings=10,
                n_sides=8,
            )

    # GLOWING SOUL_TEAL / CYAN_CORE HEART-WISP blazing inside the parted ribcage!
    sc.sculpt_ellipsoid((0.0, 14.4, 5.0), (1.95, 2.35, 1.75), m_cyn, 12)
    sc.add_spline_tube(
        [(0.0, 15.6, 5.2), (0.6, 17.6, 5.5), (-0.4, 19.4, 5.2)],
        [1.15, 0.65, 0.22],
        None,
        mat_id=m_tl,
        part_id=13,
        n_rings=7,
        n_sides=6,
    )

    # Wrought-iron dark waist belt with jagged bone buckle
    _h_torus(sc, (0.0, 8.2, 0.0), 5.6, 0.95, m_obs, 14, n_seg=20, n_sides=8)
    sc.add_beveled_box((0.0, 8.2, 5.6), (2.8, 2.2, 1.5), 0.35, m_skl, 15)

    # TWIN MINI SKULL PAULDRONS perched atop jagged obsidian mounts!
    for side in (-1.0, 1.0):
        pb = 16 if side < 0 else 21
        px, py = side * 9.0, 18.2
        # Dark wrought-iron spiked base plate
        sc.sculpt_ellipsoid((px, py - 1.2, 0.0), (3.8, 2.2, 4.2), m_obs, pb, local_rot=rot_z(-side * 22.0))
        # Mini pale-bone skull dome + jaw!
        sc.sculpt_ellipsoid((px + side * 0.4, py + 0.8, 0.4), (2.75, 2.55, 2.75), m_skl, pb + 1, relief=RELIEF_BONE_VEIN)
        sc.add_beveled_box((px + side * 0.6, py - 1.2, 1.6), (2.6, 1.6, 1.8), 0.35, m_skl, pb + 2, rot_mat=rot_y(side * 24.0))
        # Glowing wraith eye sockets on each mini shoulder skull!
        for es in (-1.0, 1.0):
            sc.sculpt_ellipsoid((px + side * 0.6 + es * 0.95, py + 0.6, 2.95), (0.55, 0.48, 0.52), m_cyn, pb + 3)
        # Curving wrought-iron horn spike jutting outward from pauldron
        sc.add_crystal_prism((px + side * 2.2, py + 1.6, -0.4), (side * 0.78, 0.62, -0.15), 3.8, 0.72, m_obs, pb + 4, n_sides=5)

    # TATTERED BILLOWING SPECTRAL CLOAK draping behind shoulders & ribs!
    sc.add_billowing_cloth(
        [(-8.6, 19.2, -1.2), (-3.0, 19.6, -4.4), (3.0, 19.6, -4.4), (8.6, 19.2, -1.2)],
        [(-12.6, 2.2, -4.6), (-4.5, 1.8, -7.8), (4.5, 1.8, -7.8), (12.6, 2.2, -4.6)],
        mat_id=m_clk,
        part_id=26,
        relief=RELIEF_BONE_VEIN,
        belly=2.4,
        belly_dir=(0.0, 0.0, -1.0),
        pleat_amp=1.0,
        pleat_freq=4,
        tatter_amp=0.28,
        seed=31,
        n_u=16,
        n_v=12,
        trim_mat=m_tl,
    )


def _build_greaves_reaper(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_clk = m["reaper_cloak"]
    m_obs = m["obsidian"]
    m_skl = m["skull_cream"]
    m_tl = m["soul_teal"]
    m_cyn = m["cyan_core"]

    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * 4.9
        lz = 0.7 if side > 0 else -0.7
        pb = 1 + idx * 11

        # Dark wrought-iron & wraith-shroud greave shaft
        sc.add_lofted_shell(
            [(lx, 5.4, lz), (lx, 13.6, lz), (lx, 21.8, lz)],
            lambda vt, th: (2.45 + 1.05 * vt, 2.55 + 1.05 * vt),
            m_obs,
            pb,
            relief=RELIEF_FLUTED_ARMOR,
            n_rings=12,
            n_sides=16,
        )
        # Tattered dark-cloak upper thigh cuff
        _h_torus(sc, (lx, 21.2, lz), 3.6, 0.85, m_clk, pb + 1, n_seg=16, n_sides=8)

        # SKELETAL BONE-RIBBED SHIN CRESTS & MINI SKULL KNEECAP!
        sc.sculpt_capsule((lx, 6.6, lz + 2.7), (lx, 13.6, lz + 3.0), 0.88, 0.78, m_skl, pb + 2, relief=RELIEF_BONE_VEIN)
        for ry in (8.6, 11.0, 18.0):
            sc.add_spline_tube(
                [(lx - 2.4, ry, lz + 0.6), (lx, ry - 0.3, lz + 3.2), (lx + 2.4, ry, lz + 0.6)],
                [0.48, 0.62, 0.48],
                None,
                mat_id=m_skl,
                part_id=pb + 3,
                n_rings=8,
                n_sides=6,
            )
        # Pale-bone skull-styled knee poleyn
        sc.sculpt_ellipsoid((lx, 14.8, lz + 2.9), (2.45, 2.25, 2.05), m_skl, pb + 4, relief=RELIEF_BONE_VEIN)
        for es in (-0.8, 0.8):
            sc.sculpt_ellipsoid((lx + es, 15.0, lz + 4.65), (0.48, 0.42, 0.42), m_obs, pb + 5)

        # SPECTRAL SOUL_TEAL / CYAN_CORE FLAME ANKLETS swirling boldly around ankles!
        _h_torus(sc, (lx, 6.2, lz), 2.85, 0.68, m_tl, pb + 6, tilt_x_deg=12.0, n_seg=16, n_sides=6)
        sc.add_spline_tube(
            [(lx + side * 2.4, 6.0, lz + 0.4), (lx + side * 3.8, 7.8, lz - 0.4), (lx + side * 4.4, 10.2, lz - 1.2)],
            [0.85, 0.68, 0.32],
            None,
            mat_id=m_cyn,
            part_id=pb + 7,
            n_rings=7,
            n_sides=6,
        )

        # Dark-iron sabaton foot + TRIPLE CLAWED IRON & BONE TOES!
        sc.sculpt_capsule((lx, 4.2, lz - 1.2), (lx + side * 0.3, 3.9, lz + 3.2), 2.40, 2.00, m_obs, pb + 8)
        for ci, c_dx in enumerate((-1.35, 0.0, 1.35)):
            tip_len = 2.6 if ci == 1 else 2.2
            sc.add_spline_tube(
                [
                    (lx + c_dx * 0.7, 4.0, lz + 2.8),
                    (lx + c_dx * 1.0, 4.1, lz + 2.8 + tip_len * 0.55),
                    (lx + c_dx * 1.15, 3.2, lz + 2.8 + tip_len),
                ],
                [0.68, 0.52, 0.20],
                None,
                mat_id=m_skl if ci == 1 else m_obs,
                part_id=pb + 9 + (ci % 2),
                n_rings=6,
                n_sides=6,
            )


# ==============================================================================
# SET 9 — AETHER CHRONOMANCER (Slots 44..46)
# ==============================================================================

def _build_helm_chrono(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_nvy = m["chrono_navy"]
    m_br = m["brass"]
    m_gold = m["gold"]
    m_tl = m["chrono_teal"]
    m_cyn = m["cyan_core"]

    # Celestial brass-and-navy timeweaver miter-hood (distinct peaked celestial miter crown!)
    def _miter_r(vt: float, th: float) -> tuple[float, float]:
        # Draped mantle base -> sculpted brow -> high pointed celestial miter peak!
        if vt < 0.25:
            u = vt / 0.25
            rx = 7.4 - 1.2 * u
            rz = 6.2 - 0.6 * u
        elif vt < 0.65:
            u = (vt - 0.25) / 0.40
            rx = 6.2 + 0.3 * math.sin(u * math.pi)
            rz = 5.6 + 0.5 * math.sin(u * math.pi)
        else:
            u = (vt - 0.65) / 0.35
            # Taper sharply in X into an unmistakable tall bishop/timeweaver miter peak!
            rx = max(0.8, 6.2 * (1.0 - 0.82 * (u ** 1.1)))
            rz = max(1.4, 5.6 * (1.0 - 0.52 * (u ** 1.15)))
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 2.8, 0.0), (0.0, 10.6, 0.0), (0.0, 19.8, -0.2)],
        _miter_r,
        m_nvy,
        1,
        relief=RELIEF_BROCADE,
        n_rings=15,
        n_sides=22,
    )
    # Brass & gold architectural miter trim arches + collar rim
    _h_torus(sc, (0.0, 3.2, 0.0), 7.2, 0.85, m_br, 2, n_seg=22, n_sides=8)
    _h_torus(sc, (0.0, 13.2, 0.2), 6.3, 0.82, m_gold, 3, tilt_x_deg=6.0, n_seg=22, n_sides=8)
    # Central vertical brass meridian rib up the front miter peak
    sc.add_spline_tube(
        [(0.0, 13.6, 6.0), (0.0, 17.2, 4.6), (0.0, 20.2, 0.4)],
        [0.65, 0.55, 0.42],
        None,
        mat_id=m_gold,
        part_id=4,
        n_rings=8,
        n_sides=6,
    )
    sc.add_faceted_gem((0.0, 16.0, 5.4), (1.05, 1.35, 0.85), m_tl, 5, n_sides=4)

    # Shadowed inner mystic visor face & lower brass chin filigree
    sc.sculpt_ellipsoid((0.0, 9.8, 3.2), (4.6, 4.4, 3.8), m["obsidian"], 6)
    sc.add_beveled_box((0.0, 6.4, 5.4), (4.6, 2.2, 1.8), 0.45, m_br, 7, rot_mat=rot_x(16.0), top_scale=0.82)

    # GLOWING CYAN_CORE BRASS TIMEPIECE MONOCLE LENS on +X eye (foreground in 3/4 view!)
    m_rot = rot_y(18.0) @ rot_x(-6.0)
    sc.add_ring_torus((2.5, 10.6, 6.4), 2.15, 0.58, m_br, 8, rot_mat=m_rot, n_seg=18, n_sides=8)
    # Precision side magnifying bezel dial & swing-arm mounting monocle to temple!
    sc.sculpt_capsule((4.5, 11.4, 5.4), (5.8, 12.8, 2.4), 0.45, 0.45, m_gold, 9)
    sc.sculpt_ellipsoid((2.5, 10.6, 6.6), (1.62, 1.62, 0.92), m_cyn, 10, local_rot=m_rot)
    # Subtle matching glowing pinpoint on opposite shadowed eye
    sc.sculpt_ellipsoid((-2.0, 10.6, 6.2), (0.65, 0.55, 0.55), m_tl, 11)

    # VERTICAL TOOTHED BRASS CLOCKWORK ASTROLABE HALO crowning behind the miter!
    halo_c = (0.0, 15.2, -3.6)
    sc.add_toothed_gear_ring(
        halo_c,
        r_inner=5.8,
        r_outer=7.3,
        thickness=0.95,
        n_teeth=12,
        n_spokes=6,
        mat_id=m_br,
        part_id=12,
        rot_mat=rot_z(15.0),
        relief=RELIEF_FLUTED_ARMOR,
    )
    # Tilted inner golden celestial meridian ring inside astrolabe
    sc.add_ring_torus(halo_c, 5.6, 0.48, m_gold, 13, rot_mat=rot_y(38.0) @ rot_x(24.0), n_seg=22, n_sides=6)


def _build_chest_chrono(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_nvy = m["chrono_navy"]
    m_br = m["brass"]
    m_gold = m["gold"]
    m_tl = m["chrono_teal"]
    m_cyn = m["cyan_core"]

    # Navy-and-brass clockwork tailored coat-cuirass with aristocratic high waist & flared coattails!
    def _chrono_coat(vt: float, th: float) -> tuple[float, float]:
        if vt < 0.36:
            u = vt / 0.36
            rx = 7.4 - 2.2 * u
            rz = 5.0 - 1.3 * u
            # Tailored front coattail split notch at bottom
            if math.sin(th) > 0.72:
                rz *= 0.72
        elif vt < 0.80:
            u = (vt - 0.36) / 0.44
            rx = 5.2 + 2.6 * math.sin(u * math.pi * 0.55)
            rz = 3.7 + 1.6 * math.sin(u * math.pi * 0.65)
        else:
            u = (vt - 0.80) / 0.20
            rx = 7.6 - 3.2 * (u ** 1.3)
            rz = 5.1 - 1.9 * (u ** 1.2)
        return rx, rz

    sc.add_lofted_shell(
        [(0.0, 2.0, 0.0), (0.0, 11.2, 0.0), (0.0, 20.2, 0.0)],
        _chrono_coat,
        m_nvy,
        1,
        relief=RELIEF_BROCADE,
        n_rings=15,
        n_sides=24,
    )
    # High gold-piped standing chronomancer scholar collar
    _h_torus(sc, (0.0, 20.2, 0.0), 4.7, 1.15, m_gold, 2, tilt_x_deg=10.0, n_seg=20, n_sides=8)
    _h_torus(sc, (0.0, 21.4, -0.4), 4.8, 0.75, m_nvy, 3, tilt_x_deg=14.0, n_seg=20, n_sides=8)

    # Gold-trimmed swallowtail coattail edging & waist clockwork belt
    _h_torus(sc, (0.0, 9.0, 0.0), 5.8, 0.95, m_br, 4, n_seg=22, n_sides=8)
    for side in (-1.0, 1.0):
        sc.add_spline_tube(
            [(side * 1.8, 8.6, 5.2), (side * 3.8, 5.0, 4.8), (side * 6.4, 2.2, 2.8)],
            [0.52, 0.55, 0.52],
            None,
            mat_id=m_gold,
            part_id=5 if side < 0 else 6,
            n_rings=8,
            n_sides=6,
        )
        # Double-breasted brass coat lapels flanking the hourglass core
        sc.sculpt_capsule((side * 3.4, 10.6, 5.2), (side * 4.4, 18.0, 4.2), 0.55, 0.65, m_gold, 7)

    # EMBEDDED GLOWING CYAN_CORE HOURGLASS REACTOR CENTERPIECE IN STERNUM!
    # Top & bottom brass reactor caps + twin side brass pillars
    sc.add_beveled_box((0.0, 18.0, 5.8), (5.0, 1.15, 2.0), 0.25, m_br, 8)
    sc.add_beveled_box((0.0, 11.2, 5.8), (5.0, 1.15, 2.0), 0.25, m_br, 9)
    for side in (-1.0, 1.0):
        sc.sculpt_capsule((side * 2.15, 11.4, 6.2), (side * 2.15, 17.8, 6.2), 0.44, 0.44, m_gold, 10)
    # Dramatic wide-coned glowing cyan_core hourglass bulbs pinched cleanly by a brass waist collar!
    sc.sculpt_capsule((0.0, 14.6, 6.35), (0.0, 17.2, 6.35), 0.45, 1.95, m_cyn, 11)
    sc.sculpt_capsule((0.0, 14.6, 6.35), (0.0, 12.0, 6.35), 0.45, 1.95, m_cyn, 11)
    sc.add_ring_torus((0.0, 14.6, 6.35), 1.05, 0.36, m_br, 12, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)

    # TWIN TOOTHED BRASS GEAR PAULDRONS mounted boldly at both shoulders!
    for side in (-1.0, 1.0):
        pb = 13 if side < 0 else 17
        px, py = side * 9.0, 18.0
        # Navy curved shoulder cap backing
        sc.sculpt_ellipsoid((px - side * 0.6, py - 0.6, 0.0), (3.4, 2.3, 3.8), m_nvy, pb, local_rot=rot_z(-side * 22.0))
        # Iconic toothed brass gear pauldron tilted cleanly in 3/4 view!
        g_rot = rot_y(side * 42.0) @ rot_z(-side * 20.0)
        sc.add_toothed_gear_ring(
            (px + side * 0.4, py + 0.6, 0.4),
            r_inner=2.2,
            r_outer=3.45,
            thickness=0.90,
            n_teeth=10,
            n_spokes=4,
            mat_id=m_br,
            part_id=pb + 1,
            rot_mat=g_rot,
            relief=RELIEF_FLUTED_ARMOR,
        )
        # Glowing chrono_teal / cyan_core gear axle hub!
        sc.sculpt_ellipsoid((px + side * 0.7, py + 0.7, 0.8), (1.35, 1.35, 1.35), m_tl, pb + 2)
        sc.sculpt_ellipsoid((px + side * 1.1, py + 0.8, 1.4), (0.85, 0.85, 0.85), m_cyn, pb + 3)


def _build_greaves_chrono(sc: ItemSculptBuilder, m: dict[str, int]) -> None:
    m_nvy = m["chrono_navy"]
    m_br = m["brass"]
    m_gold = m["gold"]
    m_tl = m["chrono_teal"]
    m_cyn = m["cyan_core"]

    for idx, side in enumerate((-1.0, 1.0)):
        lx = side * 4.9
        lz = 0.7 if side > 0 else -0.7
        pb = 1 + idx * 10

        # Sleek fluted navy chronomancer plate greaves
        sc.add_lofted_shell(
            [(lx, 5.4, lz), (lx, 13.6, lz), (lx, 21.8, lz)],
            lambda vt, th: (2.45 + 1.10 * vt, 2.65 + 1.10 * vt),
            m_nvy,
            pb,
            relief=RELIEF_FLUTED_ARMOR,
            n_rings=12,
            n_sides=16,
        )
        # Gold cuffed thigh rim & chrono-teal side conduit piping
        _h_torus(sc, (lx, 21.4, lz), 3.65, 0.72, m_gold, pb + 1, n_seg=16, n_sides=8)
        sc.sculpt_capsule((lx + side * 2.7, 6.6, lz + 0.2), (lx + side * 3.5, 19.6, lz + 0.2), 0.55, 0.55, m_tl, pb + 2)
        _h_torus(sc, (lx, 6.4, lz), 2.75, 0.58, m_br, pb + 3, n_seg=16, n_sides=6)

        # MINIATURE COGWHEEL KNEE GUARDS (toothed brass gear rings right on each knee!)
        k_rot = rot_y(side * 24.0) @ rot_x(-10.0)
        sc.add_toothed_gear_ring(
            (lx + side * 0.4, 14.8, lz + 3.1),
            r_inner=1.35,
            r_outer=2.25,
            thickness=0.68,
            n_teeth=8,
            n_spokes=4,
            mat_id=m_br,
            part_id=pb + 4,
            rot_mat=k_rot,
        )
        # Glowing cyan_core knee pinion axle
        sc.sculpt_ellipsoid((lx + side * 0.5, 14.8, lz + 3.6), (0.88, 0.88, 0.82), m_cyn, pb + 5)

        # Navy-and-brass chronomancer armored boots + GLOWING CYAN_CORE HEEL ACCENTS!
        sc.sculpt_capsule((lx, 4.3, lz - 1.2), (lx + side * 0.5, 4.0, lz + 4.8), 2.50, 1.75, m_nvy, pb + 6)
        sc.add_beveled_box((lx + side * 0.4, 4.7, lz + 3.5), (3.4, 2.1, 3.6), 0.55, m_br, pb + 7, rot_mat=rot_x(12.0), top_scale=0.75)
        # Glowing cyan_core temporal heel thruster & ankle energy wing!
        sc.sculpt_ellipsoid((lx, 4.2, lz - 2.6), (1.45, 1.35, 1.45), m_cyn, pb + 8)
        sc.sculpt_ellipsoid((lx + side * 2.4, 4.6, lz - 0.8), (0.95, 0.95, 1.25), m_cyn, pb + 8)
        sc.add_ring_torus((lx, 4.3, lz - 2.0), 1.65, 0.38, m_gold, pb + 9, n_seg=12, n_sides=6)


# ==============================================================================
# MASTER SPEC REGISTRY (27 SPECS: EXTENDED ATLAS SLOTS 20..46)
# ==============================================================================

def get_specs() -> list[dict[str, Any]]:
    """Return all 27 bespoke 3D-sculpted armor specs (9 class sets x 3 pieces, ext slots 20..46)."""
    return [
        # --- Set 1: Solar Vanguard (Slots 20..22) ---
        {
            "item_id": "helm_solar_vanguard",
            "icon_file": "helm_solar_vanguard.png",
            "atlas": "ext",
            "slot": 20,
            "style": "carry",
            "build_fn": _build_helm_solar_vanguard,
            "mats": {
                1: "solar_gold",
                2: "obsidian",
                3: "crimson_metal",
                4: "flame_orange",
                5: "flame_core",
            },
            "emissive": {
                5: ((255, 248, 195), (255, 138, 32)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "chest_solar_vanguard",
            "icon_file": "chest_solar_vanguard.png",
            "atlas": "ext",
            "slot": 21,
            "style": "heavy",
            "build_fn": _build_chest_solar_vanguard,
            "mats": {
                1: "solar_gold",
                2: "obsidian",
                3: "crimson_metal",
                4: "flame_orange",
                5: "flame_core",
            },
            "emissive": {
                5: ((255, 248, 195), (255, 138, 32)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -18.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "greaves_solar_vanguard",
            "icon_file": "greaves_solar_vanguard.png",
            "atlas": "ext",
            "slot": 22,
            "style": "carry",
            "build_fn": _build_greaves_solar_vanguard,
            "mats": {
                1: "solar_gold",
                2: "obsidian",
                3: "crimson_metal",
                4: "flame_orange",
                5: "flame_core",
            },
            "emissive": {
                5: ((255, 248, 195), (255, 138, 32)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },

        # --- Set 2: Windstrider Ranger (Slots 23..25) ---
        {
            "item_id": "helm_ranger",
            "icon_file": "helm_ranger.png",
            "atlas": "ext",
            "slot": 23,
            "style": "carry",
            "build_fn": _build_helm_ranger,
            "mats": {
                1: "emerald",
                2: "forest_leaf",
                3: "leather_warm",
                4: "leather_dark",
                5: "brass",
                6: "aether_cyan",
                7: "sakura_pink",
                8: "ivory_bone",
            },
            "emissive": {},
            "spec_mats": {5, 6},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "chest_ranger",
            "icon_file": "chest_ranger.png",
            "atlas": "ext",
            "slot": 24,
            "style": "heavy",
            "build_fn": _build_chest_ranger,
            "mats": {
                1: "emerald",
                2: "forest_leaf",
                3: "leather_warm",
                4: "leather_dark",
                5: "brass",
                6: "sakura_pink",
                7: "silver",
            },
            "emissive": {},
            "spec_mats": {5, 7},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "greaves_ranger",
            "icon_file": "greaves_ranger.png",
            "atlas": "ext",
            "slot": 25,
            "style": "carry",
            "build_fn": _build_greaves_ranger,
            "mats": {
                1: "leather_warm",
                2: "leather_dark",
                3: "emerald",
                4: "forest_leaf",
                5: "brass",
            },
            "emissive": {},
            "spec_mats": {5},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },

        # --- Set 3: Astral Summoner (Slots 26..28) ---
        {
            "item_id": "helm_summoner",
            "icon_file": "helm_summoner.png",
            "atlas": "ext",
            "slot": 26,
            "style": "carry",
            "build_fn": _build_helm_summoner,
            "mats": {
                1: "aether_violet",
                2: "royal_velvet",
                3: "gold",
                4: "magenta_core",
                5: "cyan_core",
            },
            "emissive": {
                4: ((255, 224, 255), (225, 76, 212)),
                5: ((218, 254, 255), (64, 212, 248)),
            },
            "spec_mats": {3},
            "pattern_swaps": {RELIEF_BROCADE: 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 13.0,
            "icon_fill": 26,
        },
        {
            "item_id": "chest_summoner",
            "icon_file": "chest_summoner.png",
            "atlas": "ext",
            "slot": 27,
            "style": "heavy",
            "build_fn": _build_chest_summoner,
            "mats": {
                1: "aether_violet",
                2: "royal_velvet",
                3: "gold",
                4: "cyan_core",
                5: "magenta_core",
            },
            "emissive": {
                4: ((218, 254, 255), (64, 212, 248)),
                5: ((255, 224, 255), (225, 76, 212)),
            },
            "spec_mats": {3},
            "pattern_swaps": {RELIEF_BROCADE: 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -18.0,
            "icon_pitch_deg": 13.0,
            "icon_fill": 26,
        },
        {
            "item_id": "greaves_summoner",
            "icon_file": "greaves_summoner.png",
            "atlas": "ext",
            "slot": 28,
            "style": "carry",
            "build_fn": _build_greaves_summoner,
            "mats": {
                1: "aether_violet",
                2: "royal_velvet",
                3: "gold",
                4: "cyan_core",
            },
            "emissive": {
                4: ((218, 254, 255), (64, 212, 248)),
            },
            "spec_mats": {3},
            "pattern_swaps": {RELIEF_BROCADE: 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },

        # --- Set 4: Nightblade Rogue (Slots 29..31) ---
        {
            "item_id": "helm_rogue",
            "icon_file": "helm_rogue.png",
            "atlas": "ext",
            "slot": 29,
            "style": "carry",
            "build_fn": _build_helm_rogue,
            "mats": {
                1: "rogue_indigo",
                2: "dark_steel",
                3: "silver",
                4: "crimson_metal",
                5: "void_core",
            },
            "emissive": {
                5: ((238, 206, 255), (156, 76, 238)),
            },
            "spec_mats": {2, 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "chest_rogue",
            "icon_file": "chest_rogue.png",
            "atlas": "ext",
            "slot": 30,
            "style": "heavy",
            "build_fn": _build_chest_rogue,
            "mats": {
                1: "rogue_indigo",
                2: "dark_steel",
                3: "silver",
                4: "crimson_metal",
                5: "void_core",
            },
            "emissive": {
                5: ((238, 206, 255), (156, 76, 238)),
            },
            "spec_mats": {2, 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "greaves_rogue",
            "icon_file": "greaves_rogue.png",
            "atlas": "ext",
            "slot": 31,
            "style": "carry",
            "build_fn": _build_greaves_rogue,
            "mats": {
                1: "rogue_indigo",
                2: "dark_steel",
                3: "silver",
                4: "crimson_metal",
            },
            "emissive": {},
            "spec_mats": {2, 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },

        # --- Set 5: Radiant Paladin (Slots 32..34) ---
        {
            "item_id": "helm_paladin",
            "icon_file": "helm_paladin.png",
            "atlas": "ext",
            "slot": 32,
            "style": "carry",
            "build_fn": _build_helm_paladin,
            "mats": {
                1: "paladin_ivory",
                2: "gold",
                3: "silver",
                4: "starlight_blue",
                5: "gold_core",
                6: "obsidian",
            },
            "emissive": {
                5: ((255, 252, 214), (246, 186, 48)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "chest_paladin",
            "icon_file": "chest_paladin.png",
            "atlas": "ext",
            "slot": 33,
            "style": "heavy",
            "build_fn": _build_chest_paladin,
            "mats": {
                1: "paladin_ivory",
                2: "gold",
                3: "silver",
                4: "starlight_blue",
                5: "gold_core",
            },
            "emissive": {
                5: ((255, 252, 214), (246, 186, 48)),
            },
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -18.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "greaves_paladin",
            "icon_file": "greaves_paladin.png",
            "atlas": "ext",
            "slot": 34,
            "style": "carry",
            "build_fn": _build_greaves_paladin,
            "mats": {
                1: "paladin_ivory",
                2: "gold",
                3: "silver",
                4: "starlight_blue",
            },
            "emissive": {},
            "spec_mats": {1, 2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },

        # --- Set 6: Sakura Troubadour Bard (Slots 35..37) ---
        {
            "item_id": "helm_bard",
            "icon_file": "helm_bard.png",
            "atlas": "ext",
            "slot": 35,
            "style": "carry",
            "build_fn": _build_helm_bard,
            "mats": {
                1: "bard_magenta",
                2: "paladin_ivory",
                3: "sakura_pink",
                4: "gold",
            },
            "emissive": {},
            "spec_mats": {4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 15.0,
            "icon_fill": 26,
        },
        {
            "item_id": "chest_bard",
            "icon_file": "chest_bard.png",
            "atlas": "ext",
            "slot": 36,
            "style": "heavy",
            "build_fn": _build_chest_bard,
            "mats": {
                1: "bard_magenta",
                2: "paladin_ivory",
                3: "sakura_pink",
                4: "gold",
            },
            "emissive": {},
            "spec_mats": {4},
            "pattern_swaps": {RELIEF_HARLEQUIN: 2},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "greaves_bard",
            "icon_file": "greaves_bard.png",
            "atlas": "ext",
            "slot": 37,
            "style": "carry",
            "build_fn": _build_greaves_bard,
            "mats": {
                1: "bard_magenta",
                2: "paladin_ivory",
                3: "sakura_pink",
                4: "gold",
                5: "leather_warm",
            },
            "emissive": {},
            "spec_mats": {4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },

        # --- Set 7: Plague-Forge Alchemist (Slots 38..40) ---
        {
            "item_id": "helm_alchemist",
            "icon_file": "helm_alchemist.png",
            "atlas": "ext",
            "slot": 38,
            "style": "carry",
            "build_fn": _build_helm_alchemist,
            "mats": {
                1: "alchemist_olive",
                2: "leather_dark",
                3: "leather_warm",
                4: "brass",
                5: "lime_core",
            },
            "emissive": {
                5: ((232, 255, 178), (118, 224, 52)),
            },
            "spec_mats": {4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -24.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "chest_alchemist",
            "icon_file": "chest_alchemist.png",
            "atlas": "ext",
            "slot": 39,
            "style": "heavy",
            "build_fn": _build_chest_alchemist,
            "mats": {
                1: "alchemist_olive",
                2: "leather_dark",
                3: "leather_warm",
                4: "brass",
                5: "potion_crimson",
                6: "lime_core",
                7: "cyan_core",
                8: "glass_ice",
            },
            "emissive": {
                5: ((255, 168, 174), (226, 46, 72)),
                6: ((232, 255, 178), (118, 224, 52)),
                7: ((218, 254, 255), (64, 212, 248)),
            },
            "spec_mats": {4, 8},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "greaves_alchemist",
            "icon_file": "greaves_alchemist.png",
            "atlas": "ext",
            "slot": 40,
            "style": "carry",
            "build_fn": _build_greaves_alchemist,
            "mats": {
                1: "leather_dark",
                2: "alchemist_olive",
                3: "brass",
                4: "lime_core",
            },
            "emissive": {
                4: ((232, 255, 178), (118, 224, 52)),
            },
            "spec_mats": {3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },

        # --- Set 8: Abyssal Reaper (Slots 41..43) ---
        {
            "item_id": "helm_reaper",
            "icon_file": "helm_reaper.png",
            "atlas": "ext",
            "slot": 41,
            "style": "carry",
            "build_fn": _build_helm_reaper,
            "mats": {
                1: "reaper_cloak",
                2: "obsidian",
                3: "skull_cream",
                4: "soul_teal",
                5: "cyan_core",
            },
            "emissive": {
                5: ((216, 255, 252), (56, 214, 218)),
            },
            "spec_mats": {2},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "chest_reaper",
            "icon_file": "chest_reaper.png",
            "atlas": "ext",
            "slot": 42,
            "style": "heavy",
            "build_fn": _build_chest_reaper,
            "mats": {
                1: "reaper_cloak",
                2: "obsidian",
                3: "skull_cream",
                4: "soul_teal",
                5: "cyan_core",
            },
            "emissive": {
                5: ((216, 255, 252), (56, 214, 218)),
            },
            "spec_mats": {2},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -18.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "greaves_reaper",
            "icon_file": "greaves_reaper.png",
            "atlas": "ext",
            "slot": 43,
            "style": "carry",
            "build_fn": _build_greaves_reaper,
            "mats": {
                1: "reaper_cloak",
                2: "obsidian",
                3: "skull_cream",
                4: "soul_teal",
                5: "cyan_core",
            },
            "emissive": {
                5: ((216, 255, 252), (56, 214, 218)),
            },
            "spec_mats": {2},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },

        # --- Set 9: Aether Chronomancer (Slots 44..46) ---
        {
            "item_id": "helm_chrono",
            "icon_file": "helm_chrono.png",
            "atlas": "ext",
            "slot": 44,
            "style": "carry",
            "build_fn": _build_helm_chrono,
            "mats": {
                1: "chrono_navy",
                2: "brass",
                3: "gold",
                4: "chrono_teal",
                5: "cyan_core",
                6: "obsidian",
            },
            "emissive": {
                5: ((218, 254, 255), (64, 212, 248)),
            },
            "spec_mats": {2, 3, 4},
            "pattern_swaps": {RELIEF_BROCADE: 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -20.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "chest_chrono",
            "icon_file": "chest_chrono.png",
            "atlas": "ext",
            "slot": 45,
            "style": "heavy",
            "build_fn": _build_chest_chrono,
            "mats": {
                1: "chrono_navy",
                2: "brass",
                3: "gold",
                4: "chrono_teal",
                5: "cyan_core",
            },
            "emissive": {
                5: ((218, 254, 255), (64, 212, 248)),
            },
            "spec_mats": {2, 3, 4},
            "pattern_swaps": {RELIEF_BROCADE: 3},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -18.0,
            "icon_pitch_deg": 12.0,
            "icon_fill": 26,
        },
        {
            "item_id": "greaves_chrono",
            "icon_file": "greaves_chrono.png",
            "atlas": "ext",
            "slot": 46,
            "style": "carry",
            "build_fn": _build_greaves_chrono,
            "mats": {
                1: "chrono_navy",
                2: "brass",
                3: "gold",
                4: "chrono_teal",
                5: "cyan_core",
            },
            "emissive": {
                5: ((218, 254, 255), (64, 212, 248)),
            },
            "spec_mats": {2, 3, 4},
            "icon_tilt_deg": 0.0,
            "icon_yaw_deg": -22.0,
            "icon_pitch_deg": 14.0,
            "icon_fill": 26,
        },
    ]


if __name__ == "__main__":
    validate_module_specs(get_specs(), label="ext_armors")
