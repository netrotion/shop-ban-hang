"""Parametric Studio-Grade 3D-to-Pixel Item Archetype Library (38+ Distinct Sculpt Geometries).

Built directly on `tools/lib_item_sculptor.py` (`ItemSculptBuilder`, Phong-interpolated lofted
meshes, faceted crystals, beveled boxes/ingots, cambered shields, blown-glass vessels, 12 procedural
3D surface reliefs, and 74+ 6-tone hue-shifted palettes).

Used by all 15 x 200-item Expansion Batches (`tools/batch_specs/batch_XX_part{A,B,C}.py`) so
every single one of the +3,000 items has a bold, studio-grade, instantly recognizable 3D
silhouette, 3D normal volume, 1px selective dark outline, and selective HDR emissive accents.
"""
from __future__ import annotations

import math
from typing import Any, Callable

import numpy as np

from lib_item_sculptor import (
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
    rot_x,
    rot_y,
    rot_z,
)

# Material IDs: 1=primary, 2=secondary/trim, 3=accent/emissive, 4=grip/dark, 5=extra
M1, M2, M3, M4, M5 = 1, 2, 3, 4, 5


def _p(params: dict[str, Any], key: str, default: float) -> float:
    return float(params.get(key, default))


def _pi(params: dict[str, Any], key: str, default: int) -> int:
    return int(params.get(key, default))


def _rel(params: dict[str, Any], default: int = RELIEF_NONE) -> int:
    return int(params.get("relief", default))


# ==============================================================================
# ENGINEER WEAPONS & GADGETS
# ==============================================================================

def sculpt_wrench(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Overclocking Engineer Spanner / Pipe-Wrench with chunky jaws, hex bolt & glowing conduit."""
    jaw = _p(params, "jaw_span", 6.2)
    hlen = _p(params, "length", 27.5)
    double_end = bool(params.get("double_end", False))
    # Substantial 3D beam shaft so FRT & SIDE angles both read chunky and crisp
    sc.add_beveled_box((0.0, hlen * 0.42, 0.0), (4.4, hlen * 0.70, 3.4), 0.85, M1, 1, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    sc.sculpt_capsule((0.0, 2.8, 0.0), (0.0, 10.6, 0.0), 2.55, 2.4, M4, 2)
    sc.add_ring_torus((0.0, 11.4, 0.0), 2.8, 0.92, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Glowing overdrive power conduit along the upper shaft + collar
    sc.sculpt_capsule((0.0, 13.0, 1.85), (0.0, hlen * 0.70, 1.85), 0.95, 0.95, M3, 8)
    sc.sculpt_capsule((0.0, 13.0, -1.85), (0.0, hlen * 0.70, -1.85), 0.95, 0.95, M3, 8)
    # Bold crescent wrench jaws with thick 3D depth
    top = hlen * 0.79
    sc.sculpt_ellipsoid((0.0, top, 0.0), (jaw * 0.90, 4.4, 3.2), M1, 4)
    sc.sculpt_capsule((-jaw * 0.58, top + 0.6, 0.0), (-jaw * 0.42, top + 6.8, 0.0), 2.3, 1.75, M2, 5, flat_caps=True)
    sc.sculpt_capsule((jaw * 0.58, top + 0.6, 0.0), (jaw * 0.42, top + 6.8, 0.0), 2.3, 1.75, M2, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, top - 1.6, 2.7), (2.5, 2.7, 1.9), M3, 6, n_sides=6)
    if double_end:
        sc.add_ring_torus((0.0, 1.6, 0.0), 3.7, 1.35, M2, 7, n_seg=14, n_sides=6)
    else:
        sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.9, 2.2, 2.6), M2, 7)


def sculpt_turret_kit(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Deployable 3D Auto-Turret Kit: tripod legs, armored housing & side-profile +X cannon barrels."""
    barrels = _pi(params, "barrels", 2)
    dome_r = _p(params, "dome_r", 5.8)
    bstyle = str(params.get("barrel_style", "default"))  # default | gatling | flamer | mortar | tesla
    # Wide stable tripod legs
    for li in range(3):
        la = li * math.tau / 3.0 + 0.55
        sc.sculpt_capsule((math.cos(la) * 9.2, 1.8, math.sin(la) * 8.0), (-1.2, 9.6, 0.0), 1.65, 1.85, M4, 1)
    # Swivel pedestal + glowing capacitor collar
    sc.sculpt_capsule((-1.2, 7.6, 0.0), (-1.2, 14.2, 0.0), 3.6, 3.2, M2, 2, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    sc.add_ring_torus((-1.2, 12.6, 0.0), 4.4, 1.05, M3, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Armored turret receiver housing
    sc.add_beveled_box((-2.4, 17.2, 0.0), (dome_r * 1.65, 7.2, dome_r * 1.45), 1.4, M1, 4, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    sc.add_faceted_gem((-3.4, 22.6, 0.0), (2.6, 2.8, 2.4), M3, 7, n_sides=6)
    # Side-profile barrels pointing along +X so barrel count & attachments pop cleanly!
    if bstyle == "mortar":
        sc.sculpt_capsule((0.5, 18.0, 0.0), (10.8, 23.8, 0.0), 3.4, 4.4, M4, 5, flat_caps=True)
        sc.add_ring_torus((10.2, 23.4, 0.0), 4.2, 1.15, M2, 6, rot_mat=rot_y(90.0) @ rot_x(-28.0), n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((11.0, 23.9, 0.0), (2.2, 2.4, 2.4), M3, 8)
    elif bstyle == "flamer":
        # Rear pressurized fuel tank + wide igniter nozzle
        sc.sculpt_capsule((-8.8, 17.6, 0.0), (-8.8, 24.0, 0.0), 2.8, 2.8, M3, 8)
        sc.sculpt_capsule((1.2, 17.6, 0.0), (12.0, 18.2, 0.0), 2.3, 2.6, M4, 5, flat_caps=True)
        sc.add_ring_torus((10.4, 18.1, 0.0), 2.9, 0.9, M2, 6, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((11.8, 18.2, 0.0), (1.0, 0.0, 0.0), 4.0, 1.8, M3, 9, n_sides=4)
    elif bstyle == "tesla":
        sc.sculpt_capsule((0.8, 17.6, 0.0), (10.5, 19.6, 0.0), 2.0, 1.5, M2, 5)
        for ri in range(3):
            sc.add_ring_torus((3.5 + ri * 2.7, 18.1 + ri * 0.5, 0.0), 3.6 - ri * 0.5, 0.85, M2, 6, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((12.0, 20.0, 0.0), (2.9, 2.9, 2.9), M3, 8, n_sides=8)
    else:
        if bstyle == "gatling":
            sc.sculpt_ellipsoid((-1.8, 12.6, 3.8), (3.6, 3.4, 2.4), M2, 8)
        for bi in range(barrels):
            by_off = (bi - (barrels - 1) * 0.5) * 2.5 if barrels <= 2 else ((bi % 2) - 0.5) * 2.6
            bz_off = 0.0 if barrels <= 2 else ((bi // 2) - 0.5) * 2.6
            sc.sculpt_capsule((1.0, 17.5 + by_off, bz_off), (12.4, 18.5 + by_off, bz_off), 1.35, 1.25, M4, 5, flat_caps=True)
            sc.sculpt_ellipsoid((12.9, 18.6 + by_off, bz_off), (1.5, 1.8, 1.8), M3, 6)
        sc.add_ring_torus((7.8, 18.0, 0.0), 2.9 if barrels > 1 else 2.0, 0.85, M2, 9, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)


def sculpt_drone_core(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Hovering 3D Gyro-Combat Drone: tilted volumetric chassis, twin/quad rotors, fins & optic."""
    rotors = _pi(params, "rotors", 4)
    ring_r = _p(params, "ring_r", 9.0)
    dstyle = str(params.get("drone_style", "gyro"))  # gyro | wasp | interceptor | sentinel
    # Chunky 3D spherical-armored core with taller vertical silhouette
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (6.0, 5.8, 5.8), M1, 1, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    # Tilted gyro halo ring at 42 deg so the circle clearly reads at 32x32 & 48x48!
    sc.add_ring_torus((0.0, 14.8, 0.0), ring_r, 1.3, M2, 2, rot_mat=rot_x(42.0) @ rot_z(-14.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.0, 15.2, 5.4), (3.4, 3.2, 2.2), M3, 3, n_sides=8)
    # Upper sensor crest & ventral cannon pod
    sc.sculpt_capsule((0.0, 19.8, -1.0), (0.0, 25.5, -1.8), 1.4, 0.8, M2, 8)
    sc.sculpt_ellipsoid((0.0, 26.2, -1.8), (1.8, 1.8, 1.8), M3, 9)
    if dstyle == "wasp":
        sc.add_crystal_prism((0.0, 9.6, -2.0), (0.0, -0.85, -0.52), 8.2, 2.5, M3, 7, n_sides=5)
        for sx in (-1.0, 1.0):
            sc.sculpt_capsule((sx * 4.2, 18.2, 0.0), (sx * 11.5, 24.0, -1.0), 2.0, 0.9, M2, 5)
    elif dstyle == "interceptor":
        for sx in (-1.0, 1.0):
            sc.sculpt_capsule((sx * 7.8, 11.2, 1.5), (sx * 7.8, 17.5, 7.0), 1.6, 1.2, M4, 7)
            sc.sculpt_ellipsoid((sx * 7.8, 17.8, 7.6), (1.7, 1.7, 1.5), M3, 6)
    else:
        sc.sculpt_capsule((0.0, 9.8, 0.0), (0.0, 5.8, 4.2), 1.8, 1.2, M4, 7)
    for ri in range(min(rotors, 4)):
        ang = ri * math.tau / min(rotors, 4) + 0.45
        rx, rz = math.cos(ang) * ring_r, math.sin(ang) * ring_r
        ry = 14.8 + math.sin(ang) * 2.8
        sc.sculpt_capsule((0.0, 14.8, 0.0), (rx, ry, rz), 1.15, 1.15, M4, 4)
        sc.sculpt_ellipsoid((rx, ry + 1.4, rz), (2.7, 1.3, 2.7), M2, 5)
        sc.sculpt_ellipsoid((rx, ry - 1.2, rz), (1.6, 1.4, 1.6), M3, 6)


def sculpt_railgun(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """True Side-Profile Twin-Rail Gauss Rifle: angled stock, grip, split open twin rails & scope."""
    coils = _pi(params, "coils", 3)
    blen = _p(params, "length", 25.0)
    gstyle = str(params.get("gun_style", "gauss"))  # gauss | carbine | lance | sniper
    # Rifle built upright along +Y with profile in X-Y plane (buttstock + grip offset to -X, scope to +X)
    # Angled buttstock & downward pistol grip
    sc.add_beveled_box((-2.2, 4.5, 0.0), (5.8, 8.2, 3.2), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.8, 0.0), (-8.6, 4.2, 0.0), 1.8, 1.5, M4, 8)
    # Chunky beveled central receiver
    sc.add_beveled_box((0.0, 12.2, 0.0), (7.6, 8.8, 4.4), 1.1, M1, 2, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    # Wide open split twin parallel rails with crisp negative space + glowing core bolt between them!
    tip_y = 15.5 + blen * 0.72
    for sx in (-3.2, 3.2):
        sc.add_beveled_box((sx, (15.8 + tip_y) * 0.5, 0.0), (2.1, tip_y - 15.2, 2.6), 0.55, M2, 3)
    sc.sculpt_capsule((0.0, 15.6, 0.0), (0.0, tip_y - 0.8, 0.0), 1.35, 1.1, M3, 4)
    # Magnetic bridge clamps spaced cleanly along the rails
    for ci in range(min(coils, 4)):
        cy = 17.5 + ci * ((tip_y - 19.0) / max(1, min(coils, 4)))
        sc.add_beveled_box((0.0, cy, 0.0), (8.6, 1.9, 3.6), 0.45, M1 if ci % 2 == 0 else M2, 5)
    # Distinct silhouette attachments by gun_style (all in X-Y plane so clearly visible!)
    if gstyle == "sniper":
        sc.sculpt_capsule((5.4, 9.5, 0.0), (5.4, 21.0, 0.0), 1.55, 1.75, M4, 6)
        sc.sculpt_ellipsoid((5.4, 21.6, 0.0), (1.7, 1.1, 1.7), M3, 7)
    elif gstyle == "lance":
        sc.add_crystal_prism((0.0, tip_y - 1.5, 0.0), (0.0, 1.0, 0.0), 6.2, 2.4, M3, 7, n_sides=4)
    elif gstyle == "carbine":
        sc.sculpt_ellipsoid((-4.6, 15.2, 0.0), (2.8, 3.6, 2.8), M2, 6)
        sc.add_faceted_gem((-4.6, 15.2, 2.4), (1.6, 2.0, 1.3), M3, 7, n_sides=6)
    else:
        # Elevated reflex scope on +X rail spine
        sc.sculpt_capsule((4.8, 10.0, 0.0), (4.8, 17.2, 0.0), 1.5, 1.65, M4, 6)
        sc.sculpt_ellipsoid((4.8, 17.6, 0.0), (1.7, 1.1, 1.7), M3, 7)


def sculpt_tesla_coil_gun(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Chunky Tesla Arc Projector: wide box generator, stepped conical brass coils & crackling fork."""
    rings = _pi(params, "rings", 3)
    # Chunky box capacitor generator housing + bottom pistol grip
    sc.sculpt_capsule((-3.2, 2.4, 0.0), (-1.4, 10.0, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 11.4, 0.0), (9.8, 7.6, 5.8), 1.2, M1, 2, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    sc.add_faceted_gem((0.0, 11.4, 3.4), (2.8, 2.4, 1.6), M3, 7, n_sides=6)
    # Central copper spire + wide stepped conical rings
    sc.sculpt_capsule((0.0, 14.5, 0.0), (0.0, 27.0, 0.0), 2.0, 1.3, M2, 3)
    for ri in range(min(rings, 4)):
        ry = 16.5 + ri * 3.1
        rad = 6.4 - ri * 1.1
        sc.add_ring_torus((0.0, ry, 0.0), rad, 1.15, M2 if ri % 2 == 0 else M1, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Twin wide arched lightning prong forks flanking a huge glowing plasma orb!
    for sx in (-1.0, 1.0):
        pts = [(sx * 4.8, 14.2, 0.0), (sx * 6.8, 22.0, 0.0), (sx * 4.4, 29.8, 0.0)]
        sc.add_spline_tube(pts, [1.35, 1.15, 0.8], [1.2, 1.0, 0.7], M2, 6, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 29.6, 0.0), (4.2, 4.4, 4.2), M3, 5, n_sides=8)


def sculpt_mine_bomb(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Chunky 3D Spherical Naval Sea-Mine with bold multi-elevation contact horns & pulsing core."""
    spikes = _pi(params, "spikes", 6)
    # True volumetric 3D sphere (not a flat UFO disk!)
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.8, 7.8, 7.8), M1, 1, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.0, 1.45, M2, 2, rot_mat=rot_x(65.0), n_seg=18, n_sides=6)
    # Long bold protruding contact horns across equatorial AND upper/lower angles
    for si in range(spikes):
        sa = si * math.tau / spikes
        elev = 0.38 if (si % 2 == 0) else -0.28
        cx, cy, cz = math.cos(sa) * math.cos(elev), math.sin(elev), math.sin(sa) * math.cos(elev)
        sc.sculpt_capsule(
            (cx * 6.4, 14.0 + cy * 6.4, cz * 6.4),
            (cx * 12.6, 14.0 + cy * 12.6, cz * 12.6),
            1.75, 0.95, M4, 3, flat_caps=True,
        )
        sc.sculpt_ellipsoid((cx * 12.9, 14.0 + cy * 12.9, cz * 12.9), (1.3, 1.3, 1.3), M2, 5)
    # Glowing upper crown detonator beacon
    sc.add_ring_torus((0.0, 21.2, 0.0), 3.6, 1.0, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (3.4, 3.0, 3.4), M3, 4, n_sides=6)


def sculpt_drill_tool(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """High-Torque Rotary Mining Drill / Laser Cutter with spiral fluted auger cone."""
    flutes = _pi(params, "flutes", 5)
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 11.8, 0.0), 2.5, 3.5, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (8.8, 7.6, 6.8), 1.4, M1, 2, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    sc.add_ring_torus((0.0, 16.4, 0.0), 4.6, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 33.4, 0.0), 4.0, 0.75, M2, 4, flat_caps=False)
    for fi in range(flutes):
        t = (fi + 0.5) / float(flutes)
        y = 17.6 + t * 13.8
        rad = 4.0 * (1.0 - t * 0.75)
        sc.add_ring_torus((0.0, y, 0.0), rad, 0.9, M3 if fi % 2 == 0 else M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0), n_seg=14, n_sides=6)


# ==============================================================================
# 10-CLASS WEAPONS (SWORDS, BOWS, STAVES, SCYTHES, HAMMERS, LANCES, HARPS, FLASKS...)
# ==============================================================================

def sculpt_sword(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Multi-style 3D Sword / Greatsword / Cutlass / Gearblade with bold beveled blade."""
    bw = _p(params, "blade_w", 4.0)
    blen = _p(params, "length", 35.0)
    gspan = _p(params, "guard_span", 2.2)
    curve = _p(params, "curve", 0.0)
    gear_guard = bool(params.get("gear_guard", False))
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.4, 0.0), 1.5, 1.6, M4, 1)
    sc.sculpt_ellipsoid((0.0, 1.4, 0.0), (2.4, 2.0, 2.2), M2, 2)
    if abs(curve) > 0.2:
        # Bold wide curved sabre/cutlass blade + knucklebow D-guard!
        cbw = max(bw, 4.6)
        pts = [(0.0, 9.4, 0.0), (curve * 0.30, 9.4 + (blen - 9.4) * 0.45, 0.0), (curve * 0.85, 9.4 + (blen - 9.4) * 0.80, 0.0), (curve, blen, 0.0)]
        sc.add_spline_tube(pts, [cbw * 0.72, cbw * 0.78, cbw * 0.62, 0.85], [1.6, 1.5, 1.2, 0.55], M1, 3, relief=_rel(params, RELIEF_FLUTED_ARMOR), n_rings=18, n_sides=10)
        # Glowing fuller edge along curved spine
        epts = [(p[0] + (1.2 if curve >= 0 else -1.2), p[1], 0.9) for p in pts[:3]]
        sc.add_spline_tube(epts, [1.0, 1.1, 0.7], [0.8, 0.8, 0.5], M3, 6, n_rings=12, n_sides=6)
        # Knucklebow D-guard + crossguard
        sc.sculpt_capsule((-cbw * gspan * 0.58, 9.6, 0.0), (cbw * gspan * 0.58, 9.6, 0.0), 1.7, 1.7, M2, 4)
        sc.add_spline_tube([(cbw * 0.9, 9.6, 0.0), (cbw * 1.15, 5.5, 0.0), (2.2, 1.6, 0.0)], [1.1, 1.0, 1.0], [1.0, 0.9, 0.9], M2, 7, n_rings=10, n_sides=6)
        sc.add_faceted_gem((0.0, 9.7, 1.9), (2.1, 2.3, 1.6), M3, 5, n_sides=6)
    else:
        sc.add_ornate_blade((0.0, 9.0, 0.0), (0.0, blen, 0.0), max(bw, 3.8), 1.65, M1, M3, M2, part_id=3, guard_span=gspan)
        if gear_guard:
            sc.add_ring_torus((0.0, 9.8, 0.0), 4.6, 1.35, M2, 8, n_seg=14, n_sides=6)
            sc.add_faceted_gem((0.0, 9.8, 1.9), (2.3, 2.3, 1.7), M3, 9, n_sides=6)


def sculpt_pickaxe(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Curved Double-Headed Pickaxe / War-Pick with riveted collar & glowing core."""
    span = _p(params, "span", 11.8)
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 30.0, 0.0), 1.55, 1.75, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_ellipsoid((0.0, 27.2, 0.0), (3.7, 3.4, 3.0), M2, 2)
    pts = [(-span, 22.4, 0.0), (-span * 0.5, 27.6, 0.0), (0.0, 28.8, 0.0), (span * 0.5, 27.6, 0.0), (span, 22.4, 0.0)]
    sc.add_spline_tube(pts, [0.95, 2.35, 2.85, 2.35, 0.95], [0.85, 1.65, 2.1, 1.65, 0.85], M1, 3, relief=_rel(params, RELIEF_FLUTED_ARMOR), n_rings=18, n_sides=10)
    sc.add_faceted_gem((0.0, 27.6, 2.6), (2.3, 2.5, 1.7), M3, 4, n_sides=6)


def sculpt_bow(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Thick Muscular Recurve / Compound Bow with sculpted limbs, pulley cams & glowing arrow."""
    arch = _p(params, "arch", 9.6)
    compound = bool(params.get("compound", False))
    pts = [(-3.4, 2.8, 0.0), (arch * 0.72, 10.2, 0.0), (arch, 18.5, 0.0), (arch * 0.72, 26.8, 0.0), (-3.4, 34.2, 0.0)]
    sc.add_spline_tube(pts, [1.75, 2.55, 3.05, 2.55, 1.75], [1.4, 2.0, 2.35, 2.0, 1.4], M1, 1, relief=_rel(params, RELIEF_BARK), n_rings=20, n_sides=10)
    sc.sculpt_capsule((arch * 0.92, 14.5, 0.0), (arch * 0.92, 22.5, 0.0), 2.55, 2.55, M2, 2)
    if compound:
        # Visible compound pulley wheels at both limb tips
        for cy in (4.2, 32.8):
            sc.add_ring_torus((-2.8, cy, 0.0), 2.7, 0.95, M2, 6, n_seg=12, n_sides=6)
    # Bold unbroken glowing energy bowstring + heavy glowing nocked arrow
    sc.sculpt_capsule((-2.8, 3.6, 0.0), (-2.8, 33.4, 0.0), 0.95, 0.95, M3, 3)
    sc.sculpt_capsule((-3.6, 18.5, 0.6), (arch + 4.8, 18.5, 0.6), 1.25, 1.25, M2, 4)
    sc.add_crystal_prism((arch + 2.6, 18.5, 0.6), (1.0, 0.0, 0.0), 5.6, 2.3, M3, 5, n_sides=4)


def sculpt_crossbow(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Heavy Clockwork Crossbow / Repeater with transverse prod limbs & stock."""
    span = _p(params, "span", 11.8)
    sc.sculpt_capsule((0.0, 3.0, 0.0), (0.0, 28.2, 0.0), 2.4, 2.1, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 15.2, 0.4), (6.6, 9.2, 4.6), 1.0, M1, 2)
    pts = [(-span, 21.5, 0.0), (-span * 0.45, 26.2, 0.0), (0.0, 27.2, 0.0), (span * 0.45, 26.2, 0.0), (span, 21.5, 0.0)]
    sc.add_spline_tube(pts, [1.25, 2.1, 2.6, 2.1, 1.25], [1.05, 1.6, 1.9, 1.6, 1.05], M2, 3, n_rings=16, n_sides=8)
    sc.sculpt_capsule((-span * 0.92, 21.5, 0.5), (0.0, 14.8, 1.8), 0.85, 0.85, M3, 4)
    sc.sculpt_capsule((span * 0.92, 21.5, 0.5), (0.0, 14.8, 1.8), 0.85, 0.85, M3, 4)
    sc.add_crystal_prism((0.0, 24.5, 1.5), (0.0, 1.0, 0.0), 8.2, 2.1, M3, 5, n_sides=4)


def sculpt_staff(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Arcane Staff / Scepter / Summon Rod with distinct finials (astrolabe, condenser, hornet, crescent)."""
    head_r = _p(params, "head_r", 5.6)
    sstyle = str(params.get("staff_style", "default"))  # default | astrolabe | condenser | hornet
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 23.5, 0.0), 1.65, 1.95, M4, 1, relief=_rel(params, RELIEF_BARK))
    sc.add_ring_torus((0.0, 21.8, 0.0), 3.0, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    if sstyle == "astrolabe":
        sc.add_ring_torus((0.0, 28.8, 0.0), head_r * 1.15, 1.35, M2, 3, rot_mat=rot_y(25.0), n_seg=18, n_sides=6)
        sc.add_ring_torus((0.0, 28.8, 0.0), head_r * 0.82, 1.15, M1, 5, rot_mat=rot_x(55.0) @ rot_y(-30.0), n_seg=16, n_sides=6)
        sc.add_faceted_gem((0.0, 28.8, 0.0), (3.0, 3.4, 2.8), M3, 4, n_sides=8)
    elif sstyle == "condenser":
        sc.add_beveled_box((0.0, 25.0, 0.0), (10.5, 3.2, 3.6), 0.7, M1, 5)
        for sx in (-4.4, 4.4):
            sc.sculpt_capsule((sx, 25.2, 0.0), (sx, 33.8, 0.0), 1.45, 1.25, M2, 3)
            sc.sculpt_ellipsoid((sx, 34.4, 0.0), (2.0, 2.0, 2.0), M3, 4)
        sc.sculpt_capsule((-3.6, 33.4, 0.0), (3.6, 33.4, 0.0), 1.0, 1.0, M3, 6)
    elif sstyle == "hornet":
        # Hexagonal clockwork hive cage + twin golden wing blades
        sc.add_faceted_gem((0.0, 28.5, 0.0), (4.8, 5.4, 4.4), M1, 3, n_sides=6)
        sc.add_faceted_gem((0.0, 28.5, 3.2), (2.6, 2.8, 1.8), M3, 4, n_sides=6)
        for sx in (-1.0, 1.0):
            sc.sculpt_capsule((sx * 4.2, 28.0, 0.0), (sx * 10.2, 33.8, -0.5), 2.2, 0.8, M2, 5)
    else:
        # Sweeping twin crescent prongs cradling a large faceted crystal spire
        for sx in (-1.0, 1.0):
            pts = [(sx * 1.8, 22.5, 0.0), (sx * (head_r + 1.8), 27.6, 0.0), (sx * (head_r * 0.55), 34.2, 0.0)]
            sc.add_spline_tube(pts, [1.8, 1.5, 0.85], [1.5, 1.3, 0.7], M2, 5, n_rings=14, n_sides=8)
        sc.add_crystal_prism((0.0, 24.5, 0.0), (0.0, 1.0, 0.0), 10.5, 3.2, M3, 4, n_sides=6)


def sculpt_tome(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """FIXED Upright Grimoire / Engineering Codex using add_beveled_box (correct X,Y,Z order!)."""
    rm = rot_y(-22.0) @ rot_x(8.0)
    # Upright hard cover: width X=15.0, height Y=20.2, thickness Z=6.2
    sc.add_beveled_box((0.0, 13.5, 0.0), (15.0, 20.2, 6.2), 1.1, M1, 1, rot_mat=rm, relief=_rel(params, RELIEF_BROCADE))
    # Slightly inset cream/metallic page block poking cleanly on the +X edge
    sc.add_beveled_box((1.2, 13.5, 0.0), (13.6, 18.2, 4.4), 0.6, M2, 2, rot_mat=rm)
    # Spine leather rib & corner clasps
    sc.sculpt_capsule((-6.8, 4.2, 0.0), (-6.8, 22.8, 0.0), 2.4, 2.4, M4, 5)
    # Front embossed ring & glowing arcane/blueprint emblem
    sc.add_ring_torus((0.2, 13.8, 3.3), 4.6, 0.95, M2, 4, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.2, 13.8, 3.7), (3.2, 3.8, 1.6), M3, 3, n_sides=6)


def sculpt_scythe(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Bold Wide Crescent Reaper War-Scythe with broad double-bevel blade & glowing harvest edge."""
    sc.sculpt_capsule((-4.2, 1.5, 0.0), (-2.6, 31.8, 0.0), 1.8, 2.05, M4, 1)
    sc.add_beveled_box((-2.5, 30.2, 0.0), (5.8, 5.2, 4.2), 1.0, M2, 2)
    # Wide bold sweeping crescent blade (width 5.4..6.2 -> unmistakable silhouette!)
    pts = [(-3.0, 31.2, 0.0), (4.8, 34.4, 0.0), (12.2, 29.4, 0.0), (15.2, 19.2, 0.0)]
    sc.add_spline_tube(pts, [4.2, 5.4, 3.8, 0.95], [1.8, 1.7, 1.3, 0.55], M1, 3, relief=_rel(params, RELIEF_BONE_VEIN), n_rings=20, n_sides=10)
    # Bright glowing inner harvest edge + back spur
    i_pts = [(0.5, 28.8, 0.6), (6.5, 30.8, 0.6), (11.6, 26.8, 0.6), (14.4, 19.4, 0.6)]
    sc.add_spline_tube(i_pts, [1.8, 2.1, 1.6, 0.65], [1.1, 1.1, 0.9, 0.45], M3, 4, n_rings=14, n_sides=8)
    sc.add_crystal_prism((-5.0, 30.5, 0.0), (-0.88, 0.45, 0.0), 5.6, 1.9, M2, 6, n_sides=4)
    sc.add_faceted_gem((-2.5, 30.2, 2.8), (2.6, 2.8, 1.8), M3, 5, n_sides=6)


def sculpt_hammer(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Paladin Sun-Hammer / Pneumatic Sledgehammer with flanged impact head."""
    hw = _p(params, "head_w", 16.0)
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 29.2, 0.0), 1.75, 2.0, M4, 1)
    sc.add_beveled_box((0.0, 26.2, 0.0), (hw, 9.6, 8.8), 1.7, M1, 2, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    sc.add_ring_torus((-hw * 0.45, 26.2, 0.0), 4.6, 1.15, M2, 3, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((hw * 0.45, 26.2, 0.0), 4.6, 1.15, M2, 3, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 26.2, 4.8), (3.0, 3.4, 1.7), M3, 4, n_sides=8)


def sculpt_lance(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Jousting Lance / Steam Piledriver / Spear with spiral-fluted shaft & conical vamplate."""
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 14.0, 0.0), 1.55, 2.25, M4, 1)
    sc.sculpt_capsule((0.0, 12.2, 0.0), (0.0, 17.8, 0.0), 5.2, 2.4, M2, 2, flat_caps=True)
    sc.add_crystal_prism((0.0, 17.2, 0.0), (0.0, 1.0, 0.0), 19.2, 3.5, M1, 3, n_sides=6)
    sc.add_ring_torus((0.0, 17.2, 0.0), 3.9, 1.0, M3, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def sculpt_dagger_chakram(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Rogue Shadow Kunai or Serrated Throwing Chakram."""
    is_chakram = bool(params.get("is_chakram", False))
    if is_chakram:
        sc.add_ring_torus((0.0, 14.0, 0.0), 8.2, 2.25, M1, 1, n_seg=22, n_sides=8, relief=_rel(params, RELIEF_FLUTED_ARMOR))
        sc.add_ring_torus((0.0, 14.0, 0.0), 5.5, 1.1, M2, 2, n_seg=18, n_sides=6)
        for bi in range(6):
            ba = bi * math.tau / 6.0
            sc.add_crystal_prism((math.cos(ba) * 8.4, 14.0 + math.sin(ba) * 8.4, 0.0), (math.cos(ba + 0.35), math.sin(ba + 0.35), 0.0), 4.8, 1.65, M3 if bi % 2 == 0 else M2, 3, n_sides=4)
    else:
        sc.add_ring_torus((0.0, 3.4, 0.0), 2.6, 0.95, M2, 1, n_seg=14, n_sides=6)
        sc.sculpt_capsule((0.0, 5.5, 0.0), (0.0, 13.0, 0.0), 1.5, 1.65, M4, 2)
        sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 31.8, 0.0), 4.8, 1.65, M1, M3, M2, part_id=3, guard_span=1.65)


def sculpt_instrument(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Bard Celestial Harp / Calliope or Acoustic Resonator Lute."""
    is_harp = bool(params.get("is_harp", True))
    if is_harp:
        pts = [(-6.8, 4.0, 0.0), (-7.4, 16.0, 0.0), (-4.0, 27.8, 0.0), (4.6, 29.8, 0.0), (8.4, 22.0, 0.0), (2.6, 4.5, 0.0)]
        sc.add_spline_tube(pts, [2.3, 2.5, 2.2, 2.1, 1.9, 2.4], [1.7, 1.8, 1.6, 1.5, 1.4, 1.7], M2, 1, n_rings=22, n_sides=10)
        sc.sculpt_capsule((-6.8, 4.0, 0.0), (3.2, 4.5, 0.0), 2.4, 2.4, M1, 2)
        for sx in (-3.5, -1.0, 1.5, 4.0):
            sc.sculpt_capsule((sx, 5.5, 0.0), (sx * 0.9, 25.0 - abs(sx) * 0.8, 0.0), 0.75, 0.75, M3, 3)
    else:
        sc.sculpt_ellipsoid((0.0, 10.5, 0.0), (7.8, 8.8, 4.6), M1, 1, relief=RELIEF_WOOD_PLANKS)
        sc.add_ring_torus((0.0, 11.2, 4.2), 3.2, 0.95, M2, 2, n_seg=16, n_sides=6)
        sc.sculpt_capsule((0.0, 18.0, 0.6), (0.0, 32.0, 0.6), 1.8, 1.5, M4, 3)
        sc.sculpt_ellipsoid((0.0, 32.5, 0.6), (3.0, 2.6, 1.6), M2, 4)
        sc.add_faceted_gem((0.0, 11.2, 4.6), (2.2, 2.2, 1.3), M3, 5, n_sides=6)


def sculpt_whip(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Bold Thick Coiled Chain / Filament Summoner Whip with riveted collars & glowing lash tip."""
    sc.sculpt_capsule((-5.2, 2.0, 0.0), (-4.0, 12.2, 0.0), 1.95, 2.15, M4, 1)
    sc.add_ring_torus((-4.0, 12.6, 0.0), 2.8, 1.0, M2, 2, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)
    pts = [(-4.0, 13.0, 0.0), (-6.2, 22.8, 0.0), (1.8, 30.2, 0.0), (10.2, 25.2, 0.0), (6.5, 14.8, 0.0), (12.2, 9.8, 0.0)]
    sc.add_spline_tube(pts, [2.25, 2.05, 1.85, 1.65, 1.45, 0.95], [1.8, 1.65, 1.5, 1.35, 1.15, 0.8], M1, 3, n_rings=24, n_sides=8)
    for idx, pt in enumerate(pts[1:]):
        sc.sculpt_ellipsoid(pt, (2.0, 2.0, 2.0), M3 if idx >= 3 else M2, 4 + idx)
    sc.add_crystal_prism((12.2, 9.8, 0.0), (0.75, -0.65, 0.0), 4.6, 1.8, M3, 9, n_sides=4)


def sculpt_flask_weapon(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Alchemist Combat Grenade-Alembic: armored brass cage straps, diagonal ignition fuse & glowing core."""
    shape = str(params.get("shape", "erlenmeyer"))
    sc.add_potion_vessel((0.0, 2.4, 0.0), 22.5, 8.4, 2.8, 0.72, M4, M3, M2, M1, part_base=1, shape=shape)
    # Armored equatorial & vertical grenade cage bands so combat flasks read distinct from potions!
    sc.add_ring_torus((0.0, 10.5, 0.0), 8.2, 1.25, M2, 6, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.2, 0.0), 7.8, 1.05, M4, 7, rot_mat=rot_y(25.0), n_seg=18, n_sides=6)
    # Sparking fuse & side ignition nozzle
    sc.sculpt_capsule((0.0, 23.5, 0.0), (5.5, 28.2, 0.0), 1.05, 0.85, M2, 8)
    sc.add_faceted_gem((6.4, 28.8, 0.0), (2.6, 2.6, 2.6), M3, 9, n_sides=6)


def sculpt_chrono_orb(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Chronomancer Armillary Pendulum / Astral Astrolabe with tilted gimbal rings."""
    sc.add_faceted_gem((0.0, 14.8, 0.0), (4.8, 4.8, 4.8), M3, 1, n_sides=8)
    sc.add_ring_torus((0.0, 14.8, 0.0), 8.4, 1.25, M2, 2, rot_mat=rot_x(28.0) @ rot_y(18.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.8, 0.0), 10.6, 1.15, M1, 3, rot_mat=rot_x(-34.0) @ rot_y(-28.0), n_seg=22, n_sides=6)
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 6.4, 0.0), 1.6, 2.4, M4, 4)


# ==============================================================================
# ARMOR (3-PIECE SETS: HELM, CHESTPLATE, GREAVES) & EQUIPMENT (WINGS, ACCESSORIES)
# ==============================================================================

def sculpt_helm(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Class/Engineer Helmet with dome, visor slit or engineer goggles, tapered crown, hood or horns."""
    style = str(params.get("helm_style", "knight"))  # knight | goggles | horned | hood | crown
    sc.sculpt_ellipsoid((0.0, 13.5, 0.0), (8.6, 8.8, 8.6), M1, 1, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    sc.sculpt_capsule((0.0, 6.0, 0.0), (0.0, 8.8, 0.0), 7.2, 8.0, M2, 2, flat_caps=True)
    if style == "goggles":
        for gx in (-3.6, 3.6):
            sc.add_ring_torus((gx, 14.6, 7.2), 2.9, 1.0, M2, 3, n_seg=14, n_sides=6)
            sc.sculpt_ellipsoid((gx, 14.6, 7.7), (2.3, 2.3, 1.5), M3, 4)
        sc.sculpt_capsule((-8.0, 14.6, 2.0), (8.0, 14.6, 2.0), 1.35, 1.35, M4, 5)
        sc.sculpt_capsule((6.2, 18.5, -1.0), (7.8, 25.8, -1.0), 1.1, 0.75, M2, 6)
        sc.sculpt_ellipsoid((7.8, 26.4, -1.0), (1.9, 1.9, 1.9), M3, 7)
    elif style == "horned":
        sc.sculpt_capsule((-5.5, 13.2, 7.6), (5.5, 13.2, 7.6), 1.4, 1.4, M3, 3)
        for sx in (-1.0, 1.0):
            pts = [(sx * 6.8, 17.5, 0.0), (sx * 11.4, 22.2, 1.2), (sx * 9.8, 27.8, 2.5)]
            sc.add_spline_tube(pts, [2.5, 1.9, 0.75], [2.3, 1.7, 0.7], M2, 4, n_rings=12, n_sides=8)
    elif style == "crown":
        # Tapered cheek-guard crown helm with bold glowing central spire gem (no bucket shape!)
        sc.add_ring_torus((0.0, 18.2, 0.0), 7.8, 1.45, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
        sc.sculpt_capsule((-4.8, 13.0, 7.6), (4.8, 13.0, 7.6), 1.35, 1.35, M3, 6)
        for ci in range(5):
            ca = (ci - 2) * 0.48
            sc.add_crystal_prism((math.sin(ca) * 7.4, 18.6, math.cos(ca) * 7.4), (math.sin(ca) * 0.30, 1.0, math.cos(ca) * 0.25), 9.0 if ci == 2 else 5.8, 1.75, M3 if ci == 2 else M2, 4, n_sides=4)
    elif style == "hood":
        # Pointed stealth/arcane cowl hood with glowing mask eyes
        sc.add_crystal_prism((0.0, 18.8, -2.5), (0.0, 0.82, -0.55), 11.0, 5.2, M1, 6, n_sides=6)
        sc.add_ring_torus((0.0, 13.4, 6.2), 5.8, 1.35, M2, 3, n_seg=16, n_sides=6)
        for ex in (-2.5, 2.5):
            sc.sculpt_ellipsoid((ex, 13.8, 7.8), (1.5, 1.1, 1.2), M3, 4)
    else:
        sc.sculpt_capsule((-5.2, 13.2, 7.6), (5.2, 13.2, 7.6), 1.4, 1.4, M3, 3)
        sc.sculpt_capsule((0.0, 19.5, -5.5), (0.0, 25.0, 4.5), 1.9, 1.5, M2, 4)
        sc.add_faceted_gem((0.0, 17.8, 7.6), (2.2, 2.6, 1.6), M3, 5, n_sides=6)


def sculpt_chestplate(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Armored Cuirass / Engineer Exoskeleton Rig with style variants (reactor, boiler, cloak, plate)."""
    has_reactor = bool(params.get("reactor", False))
    cstyle = str(params.get("chest_style", "reactor" if has_reactor else "plate"))
    sc.sculpt_ellipsoid((0.0, 13.2, 0.0), (8.2, 9.6, 5.6), M1, 1, relief=_rel(params, RELIEF_FLUTED_ARMOR))
    for sx in (-1.0, 1.0):
        prad = (5.2, 4.8, 5.0) if cstyle == "plate" else (4.6, 4.4, 4.8)
        sc.sculpt_ellipsoid((sx * 9.8, 18.4, 0.0), prad, M2, 2, relief=_rel(params, RELIEF_FLUTED_ARMOR))
        sc.sculpt_capsule((sx * 9.4, 15.2, 0.0), (sx * 10.6, 8.8, 0.0), 2.8, 2.2, M4, 3)
    sc.add_ring_torus((0.0, 5.8, 0.0), 7.2, 1.6, M2, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    if cstyle == "boiler":
        # Twin vertical brass shoulder exhaust pipes + furnace grate chest core
        for sx in (-5.5, 5.5):
            sc.sculpt_capsule((sx, 20.0, -3.5), (sx, 27.5, -3.5), 1.6, 1.4, M2, 7)
            sc.sculpt_ellipsoid((sx, 28.0, -3.5), (1.7, 1.2, 1.7), M3, 8)
        sc.add_beveled_box((0.0, 14.0, 4.8), (6.6, 6.2, 2.2), 0.7, M2, 5)
        sc.add_faceted_gem((0.0, 14.0, 5.8), (2.8, 2.8, 1.6), M3, 6, n_sides=6)
    elif cstyle == "cloak":
        # High flared collar + glowing rune chest brooch
        sc.add_ring_torus((0.0, 21.2, -1.5), 6.2, 1.5, M2, 7, rot_mat=rot_x(65.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((0.0, 15.8, 5.4), (3.0, 3.6, 1.8), M3, 5, n_sides=8)
    elif cstyle == "reactor":
        sc.add_ring_torus((0.0, 14.5, 5.0), 3.9, 1.05, M2, 5, n_seg=14, n_sides=6)
        sc.add_faceted_gem((0.0, 14.5, 5.6), (3.0, 3.0, 1.9), M3, 6, n_sides=6)
    else:
        sc.add_faceted_gem((0.0, 15.2, 5.2), (2.6, 3.4, 1.6), M3, 5, n_sides=6)


def sculpt_greaves(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Twin Armored Greaves / Exoskeleton Servo-Boots with distinct leg silhouette variants."""
    gstyle = str(params.get("greave_style", "default"))  # default | servo | plate | stride
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 4.2, 0.0), (sx, 20.5, 0.0), 3.1, 3.6, M1, 1, flat_caps=True, relief=_rel(params, RELIEF_FLUTED_ARMOR))
        sc.sculpt_ellipsoid((sx, 14.5, 2.8), (2.9, 2.7, 2.1), M2, 2)
        sc.sculpt_ellipsoid((sx, 3.6, 1.8), (3.5, 2.5, 4.7), M4, 3)
        sc.add_faceted_gem((sx, 14.5, 4.5), (1.5, 1.7, 1.2), M3, 4, n_sides=6)
        if gstyle == "servo":
            # External hydraulic servo piston strut along outer shin
            out_x = sx + (2.6 if sx > 0 else -2.6)
            sc.sculpt_capsule((out_x, 5.5, 0.0), (out_x, 18.5, 0.0), 1.15, 1.0, M2, 6)
            sc.sculpt_ellipsoid((out_x, 12.0, 0.0), (1.6, 2.0, 1.6), M3, 7)
        elif gstyle == "plate":
            # Heavy flared tasset plates & winged knee cops
            out_x = sx + (2.2 if sx > 0 else -2.2)
            sc.add_beveled_box((out_x, 17.5, 0.5), (3.2, 6.2, 4.2), 0.7, M2, 6)
        elif gstyle == "stride":
            # Aerodynamic rear ankle fins
            out_x = sx + (1.8 if sx > 0 else -1.8)
            sc.sculpt_capsule((out_x, 7.2, -1.5), (out_x * 1.35, 12.5, -3.5), 1.4, 0.7, M3, 6)
    sc.sculpt_capsule((-5.5, 21.2, 0.0), (5.5, 21.2, 0.0), 2.5, 2.5, M2, 5)


def sculpt_wings(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Heroic Upward-Swept Mechanical/Feathered Wings OR Twin-Tank Thruster Jetpack."""
    is_jetpack = bool(params.get("jetpack", False))
    sc.add_beveled_box((0.0, 14.6, 0.0), (7.6, 11.4, 5.2), 1.3, M2, 1)
    sc.add_faceted_gem((0.0, 15.2, 3.0), (2.7, 3.3, 1.6), M3, 2, n_sides=6)
    if is_jetpack:
        # Chunky twin vertical pressurized thruster tanks + angled upper stabilizers + bright exhaust cones!
        for sx in (-6.0, 6.0):
            sc.sculpt_capsule((sx, 8.2, -0.5), (sx, 22.5, -0.5), 3.2, 3.0, M1, 3, flat_caps=True, relief=_rel(params, RELIEF_FLUTED_ARMOR))
            sc.add_ring_torus((sx, 19.2, -0.5), 3.4, 0.9, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
            sc.add_ring_torus((sx, 11.5, -0.5), 3.4, 0.9, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
            # Flaring glowing plasma/steam exhaust flame cone below each nozzle
            sc.add_crystal_prism((sx, 7.2, -0.5), (0.0, -1.0, 0.0), 6.2, 2.5, M3, 4, n_sides=6)
            # Swept aerodynamic winglet fins
            sc.sculpt_capsule((sx * 1.15, 17.5, -0.5), (sx * 2.1, 24.5, -1.5), 1.8, 0.9, M2, 5)
    else:
        # Bold heroic UPWARD-swept V-spread wing pinions (soaring high, NEVER drooping like spiders!)
        for sx in (-1.0, 1.0):
            # Primary upper wing spar arching high and outward
            spar = [(sx * 3.0, 16.5, 0.0), (sx * 8.8, 24.0, -0.6), (sx * 14.2, 27.5, -1.2)]
            sc.add_spline_tube(spar, [2.4, 2.0, 1.1], [1.6, 1.3, 0.8], M2, 3, n_rings=12, n_sides=8)
            for fi, (fy0, fx1, fy1, frad) in enumerate([
                (17.5, 14.4, 24.8, 2.4),
                (14.5, 13.6, 18.8, 2.1),
                (11.5, 11.2, 13.0, 1.8),
            ]):
                pts = [(sx * 3.2, fy0, 0.0), (sx * (fx1 * 0.62), (fy0 + fy1) * 0.5 + 1.8, -0.6), (sx * fx1, fy1, -1.2)]
                sc.add_spline_tube(pts, [frad, frad * 1.05, 0.8], [1.3, 1.15, 0.55], M1 if fi != 1 else M3, 4 + fi, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)


def sculpt_shield_acc(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Heraldic Aegis / Energy Buckler Shield Accessory."""
    shape = str(params.get("shape", "aegis"))
    sc.add_shield_crest((0.0, 13.5, 0.0), 17.8, 21.8, 3.3, 2.9, M1, M2, M3, part_base=1, shape=shape, relief=_rel(params, RELIEF_FLUTED_ARMOR))


def sculpt_emblem_ring(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Class Emblem / Medallion / Signet Ring / Pocketwatch / Optical Monocle / Boot Accessory."""
    form = str(params.get("form", "medallion"))  # medallion | ring | watch | monocle | boot | cloak
    if form == "ring":
        # Chunky signet band angled 3/4 so both FRT & SIDE read bold + oversized radiant crest gem!
        rm = rot_x(26.0) @ rot_y(16.0)
        sc.add_ring_torus((0.0, 11.2, 0.0), 7.6, 2.45, M2, 1, rot_mat=rm, n_seg=20, n_sides=8)
        sc.add_beveled_box((0.0, 18.8, 2.2), (6.4, 5.2, 4.8), 1.1, M1, 3)
        sc.add_faceted_gem((0.0, 20.4, 3.2), (4.4, 4.6, 3.6), M3, 2, n_sides=8)
    elif form == "monocle":
        # Precision Brass Optical Rangefinder Monocle with glowing sapphire/cyan crystal lens & hanging chain!
        sc.add_ring_torus((0.0, 15.2, 0.0), 7.6, 1.85, M2, 1, n_seg=20, n_sides=8)
        sc.add_ring_torus((0.0, 15.2, 1.2), 6.2, 0.9, M1, 5, n_seg=18, n_sides=6)
        sc.sculpt_ellipsoid((0.0, 15.2, 0.6), (5.8, 5.8, 2.2), M3, 2)
        # Focus dial knob on side + draped brass chain below
        sc.sculpt_capsule((7.6, 15.2, 0.0), (11.0, 15.2, 0.0), 1.6, 1.4, M2, 3, flat_caps=True)
        c_pts = [(7.4, 12.6, 0.0), (8.8, 7.0, 0.0), (5.2, 2.8, 0.0)]
        sc.add_spline_tube(c_pts, [1.0, 0.95, 0.9], [0.9, 0.85, 0.8], M2, 4, n_rings=10, n_sides=6)
    elif form == "watch":
        sc.sculpt_ellipsoid((0.0, 11.5, 0.0), (8.4, 8.4, 3.6), M2, 1)
        sc.sculpt_ellipsoid((0.0, 11.5, 2.5), (6.4, 6.4, 1.5), M1, 2)
        sc.add_ring_torus((0.0, 21.4, 0.0), 2.4, 0.85, M2, 3, n_seg=14, n_sides=6)
        sc.sculpt_capsule((0.0, 11.5, 3.8), (0.0, 16.2, 3.8), 0.85, 0.65, M3, 4)
        sc.sculpt_capsule((0.0, 11.5, 3.8), (3.8, 11.5, 3.8), 0.85, 0.65, M3, 4)
    elif form == "boot":
        sc.sculpt_capsule((-1.5, 5.5, 0.0), (-1.5, 21.0, 0.0), 4.1, 4.5, M1, 1, flat_caps=True)
        sc.sculpt_ellipsoid((2.2, 5.5, 0.0), (7.8, 3.9, 4.7), M1, 2)
        sc.add_ring_torus((-1.5, 20.0, 0.0), 4.7, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_capsule((-6.2, 15.0, 0.0), (-10.8, 21.8, 0.0), 1.6, 0.9, M3, 4)
    else:
        sc.add_ring_torus((0.0, 13.0, 0.0), 8.5, 1.9, M2, 1, n_seg=18, n_sides=8)
        sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (6.7, 6.7, 2.6), M1, 2, relief=_rel(params, RELIEF_FLUTED_ARMOR))
        sc.add_faceted_gem((0.0, 13.0, 2.6), (3.9, 4.3, 2.3), M3, 3, n_sides=6)


# ==============================================================================
# ENGINEER COMPONENTS, MATERIALS, CONSUMABLES, STATIONS & BOSS RELICS
# ==============================================================================

def sculpt_gear_component(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Precision Gear / Circuit PCB / Reactor Core / Servo / Piston / Spiral Spring / Blueprint."""
    comp = str(params.get("comp", "gear"))  # gear | circuit | reactor | servo | piston | spring | blueprint | plate
    if comp == "circuit":
        # FIXED upright beveled PCB using add_beveled_box (traces strictly INSIDE board bounds!)
        sc.add_beveled_box((0.0, 13.0, 0.0), (18.4, 15.2, 3.2), 0.75, M1, 1)
        sc.add_beveled_box((0.0, 13.0, 1.8), (7.6, 6.8, 2.2), 0.5, M4, 2)
        for px in (-6.4, -2.2, 2.2, 6.4):
            sc.sculpt_capsule((px, 7.6, 1.6), (px, 18.4, 1.6), 0.65, 0.65, M3, 3)
        for py in (9.2, 16.8):
            sc.sculpt_capsule((-7.2, py, 1.6), (7.2, py, 1.6), 0.55, 0.55, M2, 5)
        sc.add_faceted_gem((0.0, 13.0, 3.2), (2.4, 2.4, 1.2), M3, 4, n_sides=4)
    elif comp == "reactor":
        sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 22.8, 0.0), 5.6, 5.6, M4, 1, flat_caps=True)
        sc.add_ring_torus((0.0, 5.5, 0.0), 6.5, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        sc.add_ring_torus((0.0, 20.5, 0.0), 6.5, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (6.8, 6.2, 6.8), M3, 3)
        for si in range(3):
            sa = si * math.tau / 3.0
            sc.sculpt_capsule((math.cos(sa) * 6.8, 5.5, math.sin(sa) * 6.8), (math.cos(sa) * 6.8, 20.5, math.sin(sa) * 6.8), 1.15, 1.15, M1, 4)
    elif comp == "servo":
        # FIXED beveled servo actuator housing (X,Y,Z order!) + shaft + torque horn
        sc.add_beveled_box((-2.2, 12.2, 0.0), (13.6, 11.4, 8.6), 1.3, M1, 1)
        sc.sculpt_capsule((4.4, 12.2, 0.0), (11.6, 12.2, 0.0), 2.8, 2.2, M4, 2, flat_caps=True)
        sc.add_ring_torus((9.8, 12.2, 0.0), 3.6, 1.05, M2, 3, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((-2.2, 12.2, 4.8), (2.9, 2.9, 1.6), M3, 4, n_sides=6)
    elif comp == "piston":
        # Hydraulic Steam Piston Cylinder + Telescoping Chrome Rod + Clevis Eye
        sc.sculpt_capsule((-9.5, 12.5, 0.0), (1.5, 12.5, 0.0), 4.6, 4.6, M1, 1, flat_caps=True, relief=_rel(params, RELIEF_FLUTED_ARMOR))
        sc.add_ring_torus((-7.5, 12.5, 0.0), 5.0, 1.1, M2, 2, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
        sc.add_ring_torus((0.8, 12.5, 0.0), 5.0, 1.1, M2, 2, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
        sc.sculpt_capsule((1.2, 12.5, 0.0), (9.8, 12.5, 0.0), 2.1, 2.1, M4, 3, flat_caps=True)
        sc.add_ring_torus((10.6, 12.5, 0.0), 2.8, 1.05, M2, 4, n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((-3.5, 17.2, 0.0), (2.2, 1.6, 2.2), M3, 5)
    elif comp == "spring":
        # Coiled Archimedean Clockwork Mainspring Spiral + Central Arbor Hub
        s_pts = []
        rads_a, rads_b = [], []
        for k in range(28):
            t = k / 27.0
            ang = t * math.tau * 2.15
            rr = 2.6 + t * 7.6
            s_pts.append((math.cos(ang) * rr, 13.0 + math.sin(ang) * rr, 0.0))
            rads_a.append(1.15)
            rads_b.append(2.2)
        sc.add_spline_tube(s_pts, rads_a, rads_b, M1, 1, n_rings=32, n_sides=8)
        sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (2.8, 2.8, 3.0), M2, 2)
        sc.add_faceted_gem((0.0, 13.0, 2.6), (1.8, 1.8, 1.4), M3, 3, n_sides=6)
    elif comp == "plate":
        # Riveted Boiler Armor Plate with raised corner bolts & diagonal brace
        sc.add_beveled_box((0.0, 13.0, 0.0), (18.4, 15.6, 4.2), 1.0, M1, 1, relief=_rel(params, RELIEF_FLUTED_ARMOR))
        sc.sculpt_capsule((-7.2, 7.6, 2.0), (7.2, 18.4, 2.0), 1.35, 1.35, M2, 2)
        for rx in (-6.8, 6.8):
            for ry in (7.4, 18.6):
                sc.sculpt_ellipsoid((rx, ry, 2.3), (1.5, 1.5, 1.1), M2, 3)
        sc.add_faceted_gem((0.0, 13.0, 2.5), (2.4, 2.4, 1.2), M3, 4, n_sides=4)
    elif comp == "blueprint":
        sc.sculpt_capsule((-8.5, 12.5, 0.0), (8.5, 12.5, 0.0), 4.6, 4.6, M1, 1, flat_caps=True)
        sc.add_ring_torus((-6.5, 12.5, 0.0), 4.9, 1.0, M2, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((6.5, 12.5, 0.0), 4.9, 1.0, M2, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((0.0, 12.5, 4.8), (2.4, 2.4, 1.4), M3, 3, n_sides=6)
    else:
        teeth = _pi(params, "teeth", 8)
        sc.add_ring_torus((0.0, 13.0, 0.0), 7.6, 2.05, M1, 1, n_seg=20, n_sides=8)
        for ti in range(teeth):
            ta = ti * math.tau / teeth
            sc.sculpt_capsule((math.cos(ta) * 7.8, 13.0 + math.sin(ta) * 7.8, 0.0), (math.cos(ta) * 10.8, 13.0 + math.sin(ta) * 10.8, 0.0), 1.7, 1.4, M2, 2, flat_caps=True)
        sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (4.2, 4.2, 2.6), M4, 3)
        sc.add_faceted_gem((0.0, 13.0, 2.5), (2.6, 2.6, 1.6), M3, 4, n_sides=6)


def sculpt_ingot_ore(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Beveled Smelted Ingot Bar, Faceted Crystal Cluster, Riveted Plate, or Raw Ore Chunk."""
    form = str(params.get("form", "ingot"))  # ingot | crystal | ore | gem | plate
    if form == "plate":
        sculpt_gear_component(sc, {**params, "comp": "plate"})
        return
    if form == "crystal":
        spires = [
            ((0.0, 0.0, 0.0), (0.0, 1.0, 0.0), 18.0, 3.8),
            ((-4.5, 0.0, 1.2), (-0.42, 0.90, 0.12), 13.5, 2.8),
            ((4.8, 0.0, -1.0), (0.46, 0.88, -0.10), 12.5, 2.6),
            ((0.5, 0.0, 3.8), (0.08, 0.86, 0.48), 10.5, 2.4),
        ]
        sc.add_crystal_cluster((0.0, 3.2, 0.0), spires, M1, M3, part_base=1)
    elif form == "ore":
        sc.sculpt_ellipsoid((0.0, 10.5, 0.0), (8.8, 7.6, 7.8), M4, 1, relief=RELIEF_VORONOI_BASALT)
        for ox, oy, oz in [(-4.2, 13.5, 4.2), (4.0, 11.2, 4.6), (0.4, 15.8, 2.2), (-2.2, 7.2, 5.2)]:
            sc.add_faceted_gem((ox, oy, oz), (2.8, 2.8, 2.6), M3 if oy > 13.0 else M1, 2, n_sides=6)
    elif form == "gem":
        sc.add_faceted_gem((0.0, 12.5, 0.0), (8.6, 10.2, 7.2), M3, 1, n_sides=8)
        sc.add_ring_torus((0.0, 12.5, 0.0), 9.4, 1.0, M2, 2, rot_mat=rot_x(30.0), n_seg=18, n_sides=6)
    else:
        sc.add_beveled_ingot((0.0, 9.5, 0.0), 20.5, 11.5, 8.8, 2.1, M1, M2, part_id=1, rot_mat=rot_y(16.0))
        sc.add_faceted_gem((0.0, 14.5, 0.0), (3.2, 1.8, 2.4), M3, 2, n_sides=4)


def sculpt_potion(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """Apothecary Potion / Stimpack / Elixir Vessel."""
    shape = str(params.get("shape", "round"))
    sc.add_potion_vessel((0.0, 2.0, 0.0), 22.5, 7.8, 2.6, 0.66, M4, M3, M2, M1, part_base=1, shape=shape)


def sculpt_boss_relic(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """FIXED Boss Summon Idol / Altar Sigil / Monumental Relic Totem with compact pedestal."""
    # Compact stepped pedestal (height Y=4.8, not 12.0!) cradling floating boss ring & gem!
    sc.add_beveled_box((0.0, 4.0, 0.0), (15.6, 4.8, 10.8), 1.0, M4, 1)
    sc.add_beveled_box((0.0, 6.8, 0.0), (11.2, 2.2, 8.2), 0.6, M2, 5)
    sc.add_ring_torus((0.0, 16.5, 0.0), 8.0, 1.75, M2, 2, n_seg=18, n_sides=8)
    sc.add_faceted_gem((0.0, 16.5, 0.0), (4.6, 5.8, 3.8), M3, 3, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 6.8, 7.2, 0.0), (sx * 0.25, 1.0, 0.0), 9.6, 1.85, M1, 4, n_sides=4)


def sculpt_station_block(sc: ItemSculptBuilder, params: dict[str, Any]) -> None:
    """FIXED Placeable 3D Crafting Station / Smelter / Bulkhead Pillar / Fabricator (4 distinct silhouettes!)."""
    sstyle = str(params.get("station_style", "fabricator"))  # bench | smelter | pillar | fabricator
    rm = rot_y(16.0)
    if sstyle == "bench":
        # Engineer Drafting Table: twin sturdy trestle legs + wide angled drawing tabletop + glowing blueprint lamp!
        for sx in (-7.2, 7.2):
            sc.add_beveled_box((sx, 7.2, 0.0), (3.4, 12.4, 9.6), 0.6, M4, 1, rot_mat=rm)
        sc.add_beveled_box((0.0, 14.2, 0.0), (20.4, 3.6, 12.6), 0.8, M1, 2, rot_mat=rm @ rot_x(12.0))
        sc.add_beveled_box((-2.2, 16.4, 0.5), (10.5, 1.6, 8.2), 0.3, M2, 3, rot_mat=rm @ rot_x(12.0))
        sc.sculpt_capsule((6.5, 15.8, -2.5), (4.5, 22.8, -1.5), 1.1, 0.9, M2, 4)
        sc.sculpt_ellipsoid((4.0, 23.0, -1.0), (2.5, 1.8, 2.5), M3, 5)
    elif sstyle == "smelter":
        # Industrial Steam Blast Smelter: vaulted masonry furnace + glowing fiery hearth arch + brass smokestack!
        sc.add_beveled_box((0.0, 9.2, 0.0), (17.2, 14.5, 12.6), 1.4, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
        sc.sculpt_ellipsoid((0.0, 7.4, 6.0), (4.8, 4.4, 2.2), M3, 3)
        sc.add_ring_torus((0.0, 7.4, 5.8), 5.2, 1.1, M2, 2, n_seg=14, n_sides=6)
        sc.sculpt_capsule((4.5, 15.5, -1.5), (4.5, 26.8, -1.5), 3.0, 2.5, M4, 4, flat_caps=True)
        sc.add_ring_torus((4.5, 25.8, -1.5), 3.1, 0.9, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    elif sstyle == "pillar":
        # Armored Bulkhead Structural Column: tall ribbed steel pillar + flanged base/capital + vertical Aether core slit!
        sc.add_beveled_box((0.0, 3.4, 0.0), (14.4, 4.4, 12.4), 0.9, M2, 1, rot_mat=rm)
        sc.add_beveled_box((0.0, 14.0, 0.0), (9.6, 17.6, 9.4), 1.1, M1, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
        sc.add_beveled_box((0.0, 23.8, 0.0), (14.4, 4.2, 12.4), 0.9, M2, 3, rot_mat=rm)
        sc.sculpt_capsule((0.0, 7.0, 4.9), (0.0, 20.8, 4.9), 1.35, 1.35, M3, 4)
    else:
        # Chrono/Aether Arcane Fabricator Console: stepped heavy chassis + twin glowing containment rings + floating core!
        sc.add_beveled_box((0.0, 8.2, 0.0), (18.0, 11.4, 12.2), 1.3, M1, 1, rot_mat=rm)
        sc.add_beveled_box((0.0, 14.8, 0.0), (19.6, 3.4, 13.4), 0.8, M2, 2, rot_mat=rm)
        sc.add_ring_torus((0.0, 21.8, 0.0), 5.6, 1.2, M2, 4, rot_mat=rot_x(24.0), n_seg=16, n_sides=6)
        sc.add_faceted_gem((0.0, 21.8, 0.0), (3.4, 3.8, 3.0), M3, 3, n_sides=6)


ARCHETYPE_BUILDERS: dict[str, Callable[[ItemSculptBuilder, dict[str, Any]], None]] = {
    "wrench": sculpt_wrench,
    "turret_kit": sculpt_turret_kit,
    "drone_core": sculpt_drone_core,
    "railgun": sculpt_railgun,
    "tesla_gun": sculpt_tesla_coil_gun,
    "mine_bomb": sculpt_mine_bomb,
    "drill_tool": sculpt_drill_tool,
    "sword": sculpt_sword,
    "pickaxe": sculpt_pickaxe,
    "bow": sculpt_bow,
    "crossbow": sculpt_crossbow,
    "staff": sculpt_staff,
    "tome": sculpt_tome,
    "scythe": sculpt_scythe,
    "hammer": sculpt_hammer,
    "lance": sculpt_lance,
    "dagger_chakram": sculpt_dagger_chakram,
    "instrument": sculpt_instrument,
    "whip": sculpt_whip,
    "flask_weapon": sculpt_flask_weapon,
    "chrono_orb": sculpt_chrono_orb,
    "helm": sculpt_helm,
    "chestplate": sculpt_chestplate,
    "greaves": sculpt_greaves,
    "wings": sculpt_wings,
    "shield_acc": sculpt_shield_acc,
    "emblem_ring": sculpt_emblem_ring,
    "gear_component": sculpt_gear_component,
    "ingot_ore": sculpt_ingot_ore,
    "potion": sculpt_potion,
    "boss_relic": sculpt_boss_relic,
    "station_block": sculpt_station_block,
}


def build_from_archetype(archetype: str, params: dict[str, Any]) -> Callable[[ItemSculptBuilder, dict[str, int]], None]:
    fn = ARCHETYPE_BUILDERS[archetype]

    def _builder(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        fn(sc, params)

    return _builder
