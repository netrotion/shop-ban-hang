"""Batch 01 Part C: Foundational Engineer & Brass Steam-Tech —
Mechanical Components, Materials, Consumables, Structures & Boss Relics.

EXACTLY 64 unique Pixel-PBR 2D3D items + 52 acyclic crafting recipes:
  - 28 Engineer Components, Blueprints, Ores & Alloys (incl. 8 shared Batch 01 IDs)
  - 16 Consumables, Stimpacks & Engineering Elixirs (heal, mana, 7 buff_ids)
  - 10 Placeable Engineer Structures & Workstations (wall_pillar/torch_brazier/workbench/furnace)
  - 10 Boss Relics & Summon Idols (incl. S13 Clockwork Colossus Automat & S14 Ignis-Rail)
"""
from __future__ import annotations

import math
from typing import Any

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NONE,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

# Material slot constants matching lib_expansion_archetypes
M1, M2, M3, M4 = 1, 2, 3, 4

# Selective HDR Emissive core color pairs: (bright_peak_rgb, mid_glow_rgb)
EMI_CYAN = ((178, 248, 255), (56, 198, 244))
EMI_AMBER = ((255, 224, 108), (242, 132, 28))
EMI_FLAME = ((255, 212, 92), (236, 94, 24))
EMI_GOLD = ((255, 242, 152), (228, 174, 42))
EMI_CRIMSON = ((255, 134, 146), (228, 42, 66))
EMI_LIME = ((196, 255, 118), (94, 214, 48))
EMI_VIOLET = ((220, 162, 255), (144, 72, 232))
EMI_TEAL = ((156, 248, 242), (48, 194, 198))
EMI_BLUE = ((158, 214, 255), (62, 132, 248))
EMI_ROSE = ((255, 176, 226), (224, 78, 168))


# ==============================================================================
# BESPOKE 3D PIXEL-PBR ITEM SCULPTORS (ICONIC ENGINEER SILHOUETTES)
# ==============================================================================

def _sculpt_rivet_bundle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bundle of 3 chamfered hex-head steel rivets bound in a gleaming brass collar."""
    offsets = [(-4.2, -1.2), (4.2, -1.2), (0.0, 3.2)]
    for idx, (rx, rz) in enumerate(offsets):
        sc.sculpt_capsule((rx, 3.5, rz), (rx, 17.0, rz), 1.8, 1.85, M1, 1 + idx, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_faceted_gem((rx, 18.6, rz), (3.1, 2.2, 3.1), M3 if idx == 2 else M1, 4 + idx, n_sides=6)
        sc.sculpt_ellipsoid((rx, 3.4, rz), (2.2, 1.2, 2.2), M4, 7)
    sc.add_ring_torus((0.0, 10.6, 0.4), 6.2, 1.35, M2, 8, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 13.8, 0.4), 6.1, 1.0, M2, 9, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)


def _sculpt_steam_valve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Brass pipe T-junction topped with a 4-spoke crimson handwheel steam valve."""
    # Horizontal brass pipe & flanged collars
    sc.sculpt_capsule((-10.2, 6.2, 0.0), (10.2, 6.2, 0.0), 2.7, 2.7, M1, 1, flat_caps=True)
    for sx in (-9.2, 9.2):
        sc.add_ring_torus((sx, 6.2, 0.0), 3.3, 1.05, M4, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Central T-bonnet & vertical valve stem
    sc.sculpt_ellipsoid((0.0, 6.8, 0.0), (4.4, 3.8, 3.8), M1, 3)
    sc.sculpt_capsule((0.0, 8.5, 0.0), (0.0, 17.5, 0.0), 2.1, 1.65, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 11.4, 0.0), 2.8, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Tilted 4-spoke crimson wheel
    wheel_rot = rot_x(62.0)
    sc.add_ring_torus((0.0, 17.8, 0.0), 7.6, 1.45, M2, 6, rot_mat=wheel_rot, n_seg=20, n_sides=8)
    for si in range(4):
        ang = si * math.pi * 0.5 + 0.35
        dx, dy = math.cos(ang) * 7.2, math.sin(ang) * 7.2
        p_end = wheel_rot @ (dx, dy, 0.0)
        sc.sculpt_capsule((0.0, 17.8, 0.0), (float(p_end[0]), 17.8 + float(p_end[1]), float(p_end[2])), 1.0, 0.9, M2, 7)
    sc.add_faceted_gem((0.0, 18.4, 0.8), (2.2, 2.0, 2.0), M3, 8, n_sides=6)


def _sculpt_pressure_gauge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Victorian brass steam pressure dial gauge with ivory face, red needle & fitting."""
    # Threaded bottom brass stem & hex nut
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 7.2, 0.0), 2.0, 2.2, M4, 1, flat_caps=True)
    sc.add_faceted_gem((0.0, 5.8, 0.0), (3.4, 1.9, 3.4), M1, 2, n_sides=6)
    # Heavy circular brass bezel & recessed ivory dial
    sc.sculpt_ellipsoid((0.0, 14.5, -0.6), (8.6, 8.6, 4.0), M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.5, 2.0), 8.2, 1.65, M1, 4, n_seg=22, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 14.5, 2.2), (6.8, 6.8, 1.5), M2, 5)
    # Tick pips around top dial arc
    for ti in range(5):
        ang = math.radians(150.0 - ti * 30.0)
        tx, ty = math.cos(ang) * 5.2, 14.5 + math.sin(ang) * 5.2
        sc.sculpt_ellipsoid((tx, ty, 3.4), (0.8, 0.8, 0.7), M4 if ti < 3 else M3, 6)
    # Glowing crimson warning needle & pivot cap
    sc.sculpt_capsule((-1.0, 13.8, 3.8), (4.6, 17.4, 3.8), 0.85, 0.55, M3, 7)
    sc.add_faceted_gem((0.0, 14.2, 4.1), (1.7, 1.7, 1.3), M4, 8, n_sides=6)


def _sculpt_turbine_blade(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """4-blade angled bronze-steel steam turbine impeller with glowing Aether hub."""
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (4.2, 4.2, 3.2), M4, 1)
    sc.add_ring_torus((0.0, 13.0, 0.0), 4.6, 1.15, M2, 2, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 2.8), (2.7, 2.7, 1.8), M3, 3, n_sides=6)
    for bi in range(4):
        ang = bi * math.pi * 0.5 + 0.28
        ca, sa = math.cos(ang), math.sin(ang)
        cx, cy = ca * 7.8, 13.0 + sa * 7.8
        rm = rot_z(math.degrees(ang)) @ rot_y(24.0)
        sc.add_beveled_box((cx, cy, 0.0), (7.6, 4.2, 1.5), 0.5, M1, 4 + bi, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_capsule((ca * 4.5, 13.0 + sa * 4.5, 0.8), (ca * 10.6, 13.0 + sa * 10.6, 0.4), 0.75, 0.55, M2, 8)


def _sculpt_vacuum_diode(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Electronic brass-socketed vacuum tube diode with glowing tungsten filament."""
    # Contact pins & dark Bakelite/steel socket base
    for px in (-2.8, 0.0, 2.8):
        sc.sculpt_capsule((px, 1.8, 0.0), (px, 4.8, 0.0), 0.75, 0.75, M2, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 8.8, 0.0), 5.2, 5.4, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 8.8, 0.0), 5.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Recessed glass-ice vacuum envelope & top evacuation tip
    sc.sculpt_capsule((0.0, 9.2, -0.6), (0.0, 19.6, -0.6), 4.6, 4.3, M1, 4)
    sc.sculpt_ellipsoid((0.0, 19.8, -0.4), (4.3, 3.4, 4.0), M1, 5)
    sc.sculpt_capsule((0.0, 22.4, -0.4), (0.0, 24.4, -0.4), 1.3, 0.5, M1, 6)
    # Proud glowing filament coils on front half so HDR core shines cleanly
    for fy in (11.5, 14.5, 17.5):
        sc.add_ring_torus((0.0, fy, 1.2), 3.2, 0.9, M3, 7, rot_mat=rot_x(82.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 9.8, 2.6), (0.0, 19.2, 2.6), 1.05, 1.05, M3, 8)
    # Side brass stabilizer bars
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 9.0, 0.4), (sx * 0.9, 19.2, 0.4), 0.85, 0.75, M2, 9)


def _sculpt_dynamo_magnet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horseshoe electromagnetic dynamo magnet with crimson/blue poles & glowing cyan arc."""
    # Left crimson pole limb -> arch
    pts_l = [(-6.4, 4.2, 0.0), (-6.8, 13.5, 0.0), (-4.6, 19.8, 0.0), (0.0, 21.6, 0.0)]
    sc.add_spline_tube(pts_l, [2.7, 2.7, 2.6, 2.6], [2.4, 2.4, 2.3, 2.3], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=10)
    # Right starlight-blue pole limb -> arch
    pts_r = [(0.0, 21.6, 0.0), (4.6, 19.8, 0.0), (6.8, 13.5, 0.0), (6.4, 4.2, 0.0)]
    sc.add_spline_tube(pts_r, [2.6, 2.6, 2.7, 2.7], [2.3, 2.3, 2.4, 2.4], M2, 2, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=10)
    # Iron metallic pole shoes at both tips
    for sx in (-6.4, 6.4):
        sc.add_beveled_box((sx, 4.4, 0.0), (5.6, 3.6, 5.2), 0.7, M4, 3)
    # Crackling cyan electromagnetic flux bridge between poles
    pts_arc = [(-4.2, 5.0, 0.5), (-1.4, 7.6, 1.0), (1.4, 3.8, 1.0), (4.2, 5.4, 0.5)]
    sc.add_spline_tube(pts_arc, [1.0, 1.25, 1.25, 1.0], [1.0, 1.2, 1.2, 1.0], M3, 4, n_rings=14, n_sides=8)
    sc.add_faceted_gem((0.0, 10.6, 0.8), (2.4, 2.6, 2.0), M3, 5, n_sides=6)


def _sculpt_copper_piping(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S-curved flanged copper steam conduit pipe with verdigris solder seams."""
    pts = [(-8.6, 4.8, 0.0), (-7.8, 12.6, 0.0), (0.0, 12.8, 0.0), (7.8, 13.0, 0.0), (8.6, 20.6, 0.0)]
    sc.add_spline_tube(pts, [2.9, 2.7, 2.7, 2.7, 2.9], [2.9, 2.7, 2.7, 2.7, 2.9], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=12)
    sc.add_ring_torus((-8.6, 5.0, 0.0), 3.6, 1.1, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((8.6, 20.4, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((0.0, 12.8, 0.0), 3.5, 1.2, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((-4.2, 12.7, 0.0), 3.0, 0.8, M3, 5, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((4.2, 12.9, 0.0), 3.0, 0.8, M3, 6, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)


def _sculpt_stim_injector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pneumatic brass auto-injector stimpack syringe with glowing serum ampoule."""
    # T-plunger handle at bottom
    sc.sculpt_capsule((-4.2, 3.2, 0.0), (4.2, 3.2, 0.0), 1.3, 1.3, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 3.5, 0.0), (0.0, 8.2, 0.0), 1.5, 1.5, M2, 2)
    # Glowing serum cylinder core
    sc.sculpt_capsule((0.0, 8.0, 0.0), (0.0, 18.2, 0.0), 4.0, 4.0, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # Twin brass pressure collars & armored side ribs
    sc.add_ring_torus((0.0, 8.4, 0.0), 4.5, 1.2, M1, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((0.0, 17.8, 0.0), 4.5, 1.2, M1, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 8.4, 0.0), (sx, 17.8, 0.0), 0.95, 0.95, M1, 6)
    # Tapered injector nozzle & steel needle tip
    sc.sculpt_capsule((0.0, 18.4, 0.0), (0.0, 21.4, 0.0), 3.2, 1.5, M4, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 25.8, 0.0), 1.0, 0.38, M2, 8)


def _sculpt_coolant_canister(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pressurized ribbed mechanical coolant canister with glowing gauge strip & handle."""
    sc.sculpt_capsule((0.0, 3.4, 0.0), (0.0, 19.6, 0.0), 6.2, 6.0, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry in (5.2, 11.5, 17.8):
        sc.add_ring_torus((0.0, ry, 0.0), 6.6, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing vertical coolant sight-glass on front (+Z)
    sc.sculpt_capsule((0.0, 6.2, 5.8), (0.0, 16.8, 5.8), 2.1, 2.1, M3, 3, relief=RELIEF_GEL_CAUSTIC)
    # Top valve cap & side carry loop
    sc.sculpt_capsule((0.0, 19.8, 0.0), (0.0, 23.0, 0.0), 3.2, 2.6, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 23.2, 0.0), 2.6, 0.8, M2, 5, n_seg=14, n_sides=6)
    pts_h = [(6.2, 7.2, 0.0), (9.4, 10.5, 0.0), (9.4, 15.2, 0.0), (6.2, 17.5, 0.0)]
    sc.add_spline_tube(pts_h, [1.1, 1.1, 1.1, 1.1], [1.1, 1.1, 1.1, 1.1], M4, 6, n_rings=12, n_sides=8)


def _sculpt_tall_riveted_vial(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall slender riveted armored-steel alchemical phial with glowing emerald serum."""
    # Heavy metallic plinth base
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 4.9, 4.5, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Tall glowing serum column
    sc.sculpt_capsule((0.0, 4.6, 0.0), (0.0, 16.4, 0.0), 4.0, 3.85, M3, 2, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # Clear glass shoulder & narrow neck
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 19.2, 0.0), 3.85, 2.2, M4, 3, flat_caps=True)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 21.8, 0.0), 2.2, 2.35, M4, 4, flat_caps=True)
    # Riveted brass reinforcement belts & twin steel guard struts
    for ry in (7.4, 13.8):
        sc.add_ring_torus((0.0, ry, 0.0), 4.35, 0.95, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-4.2, 4.2):
        sc.sculpt_capsule((sx, 4.6, 0.0), (sx, 16.2, 0.0), 0.78, 0.78, M1, 6)
    # Neck collar & cork stopper
    sc.add_ring_torus((0.0, 21.5, 0.0), 2.75, 0.8, M1, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.25, M2, 8, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_brass_lamppost(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Victorian fluted brass streetlamp with curved scroll arm & glowing amber lantern."""
    # Stepped pedestal base
    sc.add_beveled_box((-3.2, 3.6, 0.0), (8.4, 3.2, 8.4), 0.7, M2, 1)
    sc.sculpt_capsule((-3.2, 5.0, 0.0), (-3.2, 22.8, 0.0), 2.1, 1.45, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-3.2, 11.5, 0.0), 2.5, 0.8, M4, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Curved top scroll arm reaching right
    pts_arm = [(-3.2, 21.8, 0.0), (-0.6, 25.0, 0.0), (4.8, 24.4, 0.0), (6.0, 21.4, 0.0)]
    sc.add_spline_tube(pts_arm, [1.4, 1.3, 1.2, 1.0], [1.3, 1.2, 1.1, 0.9], M1, 4, n_rings=14, n_sides=8)
    # Hanging lantern hat & glowing amber globe
    sc.sculpt_capsule((6.0, 19.6, 0.0), (6.0, 21.8, 0.0), 4.4, 1.0, M2, 5, flat_caps=True)
    sc.sculpt_ellipsoid((6.0, 16.0, 0.0), (3.8, 4.2, 3.8), M3, 6)
    sc.add_ring_torus((6.0, 12.4, 0.0), 3.0, 0.9, M1, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((6.0, 11.2, 0.0), (1.8, 1.4, 1.8), M4, 8)


def _sculpt_clockwork_lantern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Caged octagonal brass clockwork lantern with gear cornice & cyan Aether crystal."""
    sc.add_beveled_box((0.0, 4.0, 0.0), (11.6, 3.0, 11.6), 0.7, M4, 1)
    # Glowing Aether core crystal inside lantern cage
    sc.add_faceted_gem((0.0, 11.8, 0.0), (4.8, 6.2, 4.8), M3, 2, n_sides=6)
    # 4 corner vertical brass struts
    for ci in range(4):
        ca = ci * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ca) * 5.8, math.sin(ca) * 5.8
        sc.sculpt_capsule((cx, 5.2, cz), (cx, 17.6, cz), 1.05, 1.05, M1, 3)
    # Toothed gear cornice & copper domed roof
    sc.add_ring_torus((0.0, 17.8, 0.0), 6.2, 1.35, M1, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 18.4, 0.0), (0.0, 22.0, 0.0), 5.6, 1.8, M2, 5, flat_caps=True)
    sc.add_ring_torus((0.0, 23.4, 0.0), 2.1, 0.75, M1, 6, n_seg=14, n_sides=6)


def _sculpt_steam_anvil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy horn-tipped steam blacksmith anvil with brass pressure collar & hearth vent."""
    # Grounded flanged base & tapered waist
    sc.add_beveled_box((-1.0, 4.2, 0.0), (15.0, 3.6, 10.6), 0.8, M4, 1)
    sc.sculpt_capsule((-1.0, 5.8, 0.0), (-1.0, 12.6, 0.0), 4.6, 3.8, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-1.0, 9.2, 0.0), 4.8, 1.2, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Flat upper forging block + tapered horn on +X + heel on -X
    sc.add_beveled_box((-2.2, 15.2, 0.0), (13.4, 5.6, 8.6), 0.9, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((4.0, 15.6, 0.0), (12.0, 16.4, 0.0), 3.1, 0.85, M4, 5)
    # Glowing steam furnace vent embedded in anvil waist
    sc.add_faceted_gem((-1.2, 15.0, 4.6), (2.8, 2.2, 1.5), M3, 6, n_sides=6)
    sc.add_ring_torus((-7.2, 15.2, 0.0), 2.4, 0.8, M2, 7, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)


def _sculpt_gear_barricade(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Riveted iron boiler-plate fortification barricade studded with interlocking brass gears."""
    sc.add_beveled_box((0.0, 11.4, -0.4), (18.4, 16.4, 6.2), 1.1, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Heavy vertical side I-beam pillars
    for sx in (-8.6, 8.6):
        sc.add_beveled_box((sx, 11.4, 0.4), (3.0, 18.0, 7.2), 0.6, M4, 2)
    # Twin interlocking brass gears mounted across front face
    for gx, gy, gr in ((-3.2, 13.0, 4.4), (3.4, 8.8, 3.6)):
        sc.add_ring_torus((gx, gy, 3.3), gr, 1.1, M2, 3, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((gx, gy, 3.3), (gr * 0.48, gr * 0.48, 1.4), M3, 4)
    # Top barbed defensive crest bar
    sc.sculpt_capsule((-9.2, 20.2, 0.4), (9.2, 20.2, 0.4), 1.4, 1.4, M2, 5, flat_caps=True)


def _sculpt_aether_pylon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tesla-style brass Aether conduit pylon with copper insulator rings & levitating crystal."""
    sc.add_beveled_box((0.0, 4.0, 0.0), (13.4, 3.6, 13.4), 0.9, M4, 1)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 17.8, 0.0), 3.0, 1.8, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for ri, (ry, rr) in enumerate([(8.8, 5.4), (12.2, 4.6), (15.4, 3.8)]):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.0, M2 if ri % 2 == 0 else M1, 3 + ri, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Levitating faceted cyan crystal diamond crowning the pylon
    sc.add_faceted_gem((0.0, 21.8, 0.0), (4.4, 5.4, 4.4), M3, 6, n_sides=6)
    sc.add_ring_torus((0.0, 21.8, 0.0), 5.6, 0.85, M2, 7, rot_mat=rot_x(26.0) @ rot_y(18.0), n_seg=18, n_sides=6)


def _sculpt_blast_furnace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored domed bronze boiler blast-furnace with glowing firebox grate & smokestack."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (16.4, 3.2, 14.4), 0.8, M4, 1)
    sc.sculpt_capsule((-0.8, 5.0, 0.0), (-0.8, 16.5, 0.0), 7.4, 7.0, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((-0.8, 16.6, 0.0), (7.0, 4.0, 7.0), M2, 3)
    sc.add_ring_torus((-0.8, 11.8, 0.0), 7.6, 1.15, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing arched furnace firebox mouth on front (+Z)
    sc.sculpt_ellipsoid((-0.8, 8.8, 6.2), (4.2, 3.8, 2.2), M3, 5)
    sc.add_ring_torus((-0.8, 8.8, 6.6), 4.4, 0.95, M4, 6, n_seg=16, n_sides=6)
    # Tall right-hand smokestack pipe with flanged top lip
    sc.sculpt_capsule((5.8, 11.2, -1.2), (5.8, 24.0, -1.2), 2.3, 2.0, M4, 7, flat_caps=True)
    sc.add_ring_torus((5.8, 23.6, -1.2), 2.8, 0.9, M1, 8, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _sculpt_automat_windup_key(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Monumental ornate brass clockwork wind-up key summoning Boss S13 Automat."""
    # Fluted upright key shaft & collar
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 22.8, 0.0), 2.0, 2.2, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 18.6, 0.0), 3.4, 1.0, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Twin grand scrolled wind-up bow rings at top
    for sx in (-6.2, 6.2):
        sc.add_ring_torus((sx, 25.4, 0.0), 5.2, 1.55, M2, 3, n_seg=18, n_sides=8)
    # Central glowing Aether clockwork jewel bridge
    sc.sculpt_ellipsoid((0.0, 25.0, 0.0), (3.8, 4.2, 3.0), M4, 4)
    sc.add_faceted_gem((0.0, 25.0, 2.4), (3.2, 3.6, 2.4), M3, 5, n_sides=8)
    # Stepped double-ward key teeth at lower shaft
    sc.add_beveled_box((4.4, 7.6, 0.0), (6.6, 2.4, 2.4), 0.45, M2, 6)
    sc.add_beveled_box((3.8, 4.4, 0.0), (5.4, 2.2, 2.4), 0.45, M1, 7)
    sc.sculpt_ellipsoid((0.0, 2.6, 0.0), (2.4, 1.6, 2.4), M4, 8)


def _sculpt_locomotive_whistle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Triple-chime brass steam locomotive whistle summoning Boss S14 Ignis-Rail."""
    # Threaded brass pressure chamber base & steam pull-lever
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 10.0, 0.0), 3.2, 4.4, M4, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 9.8, 0.0), 5.4, 1.25, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((4.0, 7.2, 0.0), (10.2, 11.4, 0.0), 1.15, 0.95, M2, 3)
    sc.sculpt_ellipsoid((10.6, 11.6, 0.0), (1.8, 1.8, 1.8), M1, 4)
    # Triple staggered fluted brass chime pipes (center tallest)
    chimes = [(-3.4, 24.8, 1.9), (0.0, 31.2, 2.25), (3.4, 26.8, 1.9)]
    for ci, (cx, ctop, crad) in enumerate(chimes):
        sc.sculpt_capsule((cx, 10.6, 0.0), (cx, ctop, 0.0), crad, crad * 0.96, M1, 5 + ci, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_ellipsoid((cx, ctop + 0.5, 0.0), (crad * 1.15, 1.4, crad * 1.15), M2, 8)
        # Glowing magma-steam vent slot at lower whistle mouth
        sc.sculpt_ellipsoid((cx, 13.0, crad * 0.85), (1.35, 1.8, 1.1), M3, 9)
    # Heavy crimson boiler clamp band binding all 3 chimes
    sc.add_beveled_box((0.0, 19.2, 0.0), (11.2, 2.8, 5.2), 0.6, M2, 10)


# ==============================================================================
# HELPER CONSTRUCTORS FOR CLEAN DECLARATIVE SPECS
# ==============================================================================

def _arch_sculpt(
    archetype: str,
    mats: dict[int, str],
    *,
    params: dict[str, Any] | None = None,
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]] | None = None,
    yaw: float = -18.0,
    pitch: float = 12.0,
    tilt: float = 0.0,
    spec_mats: set[int] | None = None,
    icon_fill: float = 26.0,
    held_scale: float = 1.0,
) -> dict[str, Any]:
    return {
        "archetype": archetype,
        "params": params or {},
        "mats": mats,
        "emissive": emissive or {},
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": yaw,
        "icon_pitch_deg": pitch,
        "icon_tilt_deg": tilt,
        "icon_fill": icon_fill,
        "held_scale": held_scale,
    }


def _fn_sculpt(
    build_fn: Any,
    mats: dict[int, str],
    *,
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]] | None = None,
    yaw: float = -18.0,
    pitch: float = 12.0,
    tilt: float = 0.0,
    spec_mats: set[int] | None = None,
    icon_fill: float = 26.0,
    held_scale: float = 1.0,
) -> dict[str, Any]:
    return {
        "build_fn": build_fn,
        "mats": mats,
        "emissive": emissive or {},
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": yaw,
        "icon_pitch_deg": pitch,
        "icon_tilt_deg": tilt,
        "icon_fill": icon_fill,
        "held_scale": held_scale,
    }


# ==============================================================================
# 64 UNIQUE BATCH 01 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 ENGINEER COMPONENTS, BLUEPRINTS, ORES & ALLOYS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 01 COMPONENT IDS
    # --------------------------------------------------------------------------
    {
        "id": "mat_brass_ingot",
        "name": "Thỏi Đồng Thau",
        "kind": "material",
        "held_style": "carry",
        "desc": "Hợp kim đồng thau vàng óng chịu áp suất cao — Nền tảng đúc linh kiện, tháp pháo và giáp Kỹ Sư.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "brass", 2: "gold", 3: "gold_core", 4: "bronze"},
            params={"form": "ingot"}, yaw=-16.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_brass_gear",
        "name": "Bánh Răng Đồng Thau",
        "kind": "material",
        "held_style": "carry",
        "desc": "Bánh răng 8 khía tiện chuẩn xác đến từng milimet — Truyền động cho vũ khí và cơ cấu dây cót.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "brass", 2: "copper", 3: "gold_core", 4: "dark_steel"},
            params={"comp": "gear", "teeth": 8}, emissive={3: EMI_GOLD}, yaw=-14.0, pitch=10.0,
        ),
    },
    {
        "id": "mat_steam_piston",
        "name": "Pít-Tông Hơi Nước",
        "kind": "material",
        "held_style": "carry",
        "desc": "Xi-lanh Pít-Tông nén hơi áp suất lớn tạo xung lực đẩy cực mạnh cho búa khí nén và súng đinh tán.",
        "glow": [1.0, 0.56, 0.22],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "brass", 2: "iron", 3: "flame_core", 4: "silver"},
            params={"comp": "piston"}, emissive={3: EMI_FLAME}, yaw=-22.0, pitch=14.0, tilt=-24.0,
        ),
    },
    {
        "id": "mat_copper_coil",
        "name": "Cuộn Dây Đồng Cảm Ứng",
        "kind": "material",
        "held_style": "carry",
        "desc": "Cuộn dây đồng quấn lõi sắt từ tích phóng dòng điện cao thế cho tháp Tesla và súng từ trường.",
        "glow": [0.36, 0.90, 1.0],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "copper", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
            params={"comp": "reactor"}, emissive={3: EMI_CYAN}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_clockwork_spring",
        "name": "Lò Xo Dây Cót Tinh Xảo",
        "kind": "material",
        "held_style": "carry",
        "desc": "Cuộn lò xo dây cót xoắn ốc tôi thép tích trữ thế năng đàn hồi cho drone trinh sát và súng nạp liên thanh.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "silver", 2: "brass", 3: "gold_core", 4: "bronze"},
            params={"comp": "spring"}, emissive={3: EMI_GOLD}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_servo_motor",
        "name": "Động Cơ Servo Cơ Khí",
        "kind": "material",
        "held_style": "carry",
        "desc": "Bộ chấp hành servo xoay trục linh hoạt giúp tháp pháo tự động bám mục tiêu 360 độ.",
        "glow": [0.38, 0.88, 1.0],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "dark_steel", 2: "copper", 3: "cyan_core", 4: "iron"},
            params={"comp": "servo"}, emissive={3: EMI_CYAN}, yaw=18.0, pitch=18.0,
        ),
    },
    {
        "id": "mat_aether_capacitor",
        "name": "Tụ Điện Tinh Thể Aether",
        "kind": "material",
        "held_style": "carry",
        "desc": "Bảng tụ điện khảm mảnh Aether dự trữ xung năng lượng lớn cho pháo ray và lá chắn từ.",
        "glow": [0.32, 0.92, 1.0],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
            params={"comp": "circuit"}, emissive={3: EMI_CYAN}, yaw=-20.0, pitch=15.0,
        ),
    },
    {
        "id": "mat_boiler_plate",
        "name": "Tấm Giáp Nồi Hơi Đúc",
        "kind": "material",
        "held_style": "heavy",
        "desc": "Tấm thép nồi hơi rèn dày ghép đinh tán đồng thau chống nổ áp suất và chịu đòn hạng nặng.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "dark_steel", 2: "brass", 3: "flame_orange", 4: "obsidian"},
            params={"form": "plate"}, emissive={3: EMI_AMBER}, yaw=22.0, pitch=14.0,
        ),
    },
    # #09..#28: 20 Additional Mechanical & Alchemical Materials
    {
        "id": "mat_brass_ore",
        "name": "Quặng Đồng Thau Thô",
        "kind": "material",
        "held_style": "carry",
        "desc": "Mỏ đá găm mạch khoáng đồng-kẽm tự nhiên óng ánh, thu từ mỏ sâu và quái máy cổ đại.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "brass", 2: "copper", 3: "gold_core", 4: "granite_slate"},
            params={"form": "ore"}, yaw=-22.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_bronze_alloy",
        "name": "Thỏi Hợp Kim Thanh Đồng",
        "kind": "material",
        "held_style": "carry",
        "desc": "Hợp kim thanh đồng cổ chống ăn mòn, lý tưởng để đúc vỏ động cơ và khung giáp hơi nước.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "bronze", 2: "verdigris", 3: "acid_amber", 4: "leather_dark"},
            params={"form": "ingot"}, yaw=-30.0, pitch=10.0,
        ),
    },
    {
        "id": "mat_solder_bar",
        "name": "Thanh Thiếc Hàn Bạc",
        "kind": "material",
        "held_style": "carry",
        "desc": "Thanh hợp kim thiếc-bạc nóng chảy thấp dùng hàn kín mạch tụ Aether và ống dẫn hơi.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "silver", 2: "iron", 3: "glass_ice", 4: "abyssal_slate"},
            params={"form": "ingot"}, yaw=32.0, pitch=20.0, tilt=-24.0,
        ),
    },
    {
        "id": "mat_rivet_pack",
        "name": "Bộ Đinh Tán Thép Rèn",
        "kind": "material",
        "held_style": "carry",
        "desc": "Chùm đinh tán đầu lục giác rèn nguội bó trong đai đồng thau để cố định vách giáp.",
        "sculpt": _fn_sculpt(
            _sculpt_rivet_bundle, {1: "iron", 2: "brass", 3: "silver", 4: "dark_steel"},
            yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_flywheel_disc",
        "name": "Bánh Đà Đồng Trục",
        "kind": "material",
        "held_style": "carry",
        "desc": "Bánh đà 6 vấu nặng cân bằng quán tính quay tốc độ cao cho máy phát điện hơi nước.",
        "glow": [1.0, 0.72, 0.28],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "bronze", 2: "gold", 3: "flame_core", 4: "obsidian"},
            params={"comp": "gear", "teeth": 6}, emissive={3: EMI_AMBER}, yaw=28.0, pitch=18.0,
        ),
    },
    {
        "id": "mat_steam_valve",
        "name": "Van Xả Áp Hơi Nước",
        "kind": "material",
        "held_style": "carry",
        "desc": "Cụm van chữ T đồng thau kèm tay quay đỏ điều tiết luồng hơi nén ở áp suất cực đại.",
        "sculpt": _fn_sculpt(
            _sculpt_steam_valve, {1: "brass", 2: "crimson_metal", 3: "flame_orange", 4: "dark_steel"},
            yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_pressure_gauge",
        "name": "Đồng Hồ Đo Áp Suất Hơi",
        "kind": "material",
        "held_style": "carry",
        "desc": "Áp kế viền đồng mặt ngà có kim cảnh báo đỏ giúp Kỹ Sư ép xung nồi hơi sát ngưỡng nổ.",
        "glow": [1.0, 0.36, 0.42],
        "sculpt": _fn_sculpt(
            _sculpt_pressure_gauge, {1: "brass", 2: "ivory_bone", 3: "crimson_core", 4: "dark_steel"},
            emissive={3: EMI_CRIMSON}, yaw=-14.0, pitch=10.0,
        ),
    },
    {
        "id": "mat_turbine_blade",
        "name": "Cánh Quạt Tua-Bin Thép",
        "kind": "material",
        "held_style": "carry",
        "desc": "Cụm 4 cánh Tua-Bin nghiêng khí động học đón luồng hơi siêu nhiệt quay hàng nghìn vòng/phút.",
        "glow": [0.38, 0.90, 1.0],
        "sculpt": _fn_sculpt(
            _sculpt_turbine_blade, {1: "silver", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_steam_core",
        "name": "Lõi Nồi Hơi Áp Suất Cao",
        "kind": "material",
        "held_style": "carry",
        "desc": "Buồng đốt hơi nén rực lửa cung cấp nguồn nhiệt năng bền bỉ cho giáp nặng và lò cao áp.",
        "glow": [1.0, 0.56, 0.18],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "brass", 2: "crimson_metal", 3: "flame_core", 4: "obsidian"},
            params={"comp": "reactor"}, emissive={3: EMI_FLAME}, yaw=24.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_vacuum_diode",
        "name": "Bóng Đèn Chân Không Diode",
        "kind": "material",
        "held_style": "carry",
        "desc": "Bóng thủy tinh chân không đế đồng với sợi đốt phát sáng điều chỉnh xung tín hiệu tự động.",
        "glow": [1.0, 0.72, 0.28],
        "sculpt": _fn_sculpt(
            _sculpt_vacuum_diode, {1: "glass_ice", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_AMBER}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_dynamo_magnet",
        "name": "Nam Châm Phát Điện U-Từ",
        "kind": "material",
        "held_style": "carry",
        "desc": "Nam châm móng ngựa hai cực đỏ-xanh phóng tia từ thông Aether cho máy phát và pháo ray.",
        "glow": [0.36, 0.88, 1.0],
        "sculpt": _fn_sculpt(
            _sculpt_dynamo_magnet, {1: "crimson_metal", 2: "starlight_blue", 3: "cyan_core", 4: "iron"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_copper_piping",
        "name": "Ống Dẫn Hơi Đồng Uốn",
        "kind": "material",
        "held_style": "carry",
        "desc": "Đoạn ống đồng chữ S ghép bích thau dẫn hơi nóng kín áp cho công trình và súng phun hơi.",
        "sculpt": _fn_sculpt(
            _sculpt_copper_piping, {1: "copper", 2: "brass", 3: "verdigris", 4: "bronze"},
            yaw=-14.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_clockwork_escapement",
        "name": "Bộ Hồi Nhịp Dây Cót",
        "kind": "material",
        "held_style": "carry",
        "desc": "Cơ cấu bánh răng 10 khía đồng bộ thời gian chuẩn xác nhờ mảnh bánh răng Thời Không.",
        "glow": [0.32, 0.92, 0.88],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "gold", 2: "rose_gold", 3: "chrono_teal", 4: "obsidian"},
            params={"comp": "gear", "teeth": 10}, emissive={3: EMI_TEAL}, yaw=-28.0, pitch=20.0,
        ),
    },
    {
        "id": "mat_aether_coil_bus",
        "name": "Bảng Mạch Bus Aether",
        "kind": "material",
        "held_style": "carry",
        "desc": "Bo mạch chủ phủ lục bảo dẫn đồng thời nhiều luồng Aether tới tháp pháo và máy gia công.",
        "glow": [0.56, 1.0, 0.36],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "emerald", 2: "gold", 3: "lime_core", 4: "dark_steel"},
            params={"comp": "circuit"}, emissive={3: EMI_LIME}, yaw=26.0, pitch=18.0,
        ),
    },
    {
        "id": "mat_blueprint_turret",
        "name": "Bản Thiết Kế Tháp Pháo Đồng",
        "kind": "material",
        "held_style": "carry",
        "desc": "Cuộn bản vẽ kỹ thuật màu lam ghi chép sơ đồ lắp ráp giá ba chân và cơ cấu nạp đạn tự động.",
        "glow": [0.42, 0.88, 1.0],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "starlight_blue", 2: "brass", 3: "cyan_core", 4: "parchment"},
            params={"comp": "blueprint"}, emissive={3: EMI_CYAN}, yaw=-18.0, pitch=14.0, tilt=-22.0,
        ),
    },
    {
        "id": "mat_blueprint_automaton",
        "name": "Cuộn Bản Vẽ Tự Hành Máy",
        "kind": "material",
        "held_style": "carry",
        "desc": "Tài liệu cổ chép tay trên giấy da niêm phong đỏ, giải mã khớp nối động cơ người máy dây cót.",
        "glow": [1.0, 0.84, 0.36],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "parchment", 2: "crimson_metal", 3: "gold_core", 4: "leather_warm"},
            params={"comp": "blueprint"}, emissive={3: EMI_GOLD}, yaw=22.0, pitch=16.0, tilt=26.0,
        ),
    },
    {
        "id": "mat_blueprint_rail_cannon",
        "name": "Đồ Án Pháo Điện Từ Ray",
        "kind": "material",
        "held_style": "carry",
        "desc": "Cuộn sơ đồ tuyệt mật tính toán gia tốc từ trường dọc đôi thanh ray dẫn bắn xuyên giáp.",
        "glow": [0.76, 0.48, 1.0],
        "sculpt": _arch_sculpt(
            "gear_component", {1: "chrono_navy", 2: "silver", 3: "void_core", 4: "dark_steel"},
            params={"comp": "blueprint"}, emissive={3: EMI_VIOLET}, yaw=-26.0, pitch=18.0, tilt=18.0,
        ),
    },
    {
        "id": "mat_sulfur_ash",
        "name": "Bột Lưu Huỳnh Lò Hơi",
        "kind": "material",
        "held_style": "carry",
        "desc": "Quặng tinh thể lưu huỳnh vàng rực giàu nhiệt lượng, thường lẫn trong đá núi lửa và xỉ lò.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "acid_amber", 2: "flame_orange", 3: "gold_core", 4: "abyssal_slate"},
            params={"form": "ore"}, yaw=26.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_aether_quartz_cell",
        "name": "Tinh Thể Thạch Anh Dao Động",
        "kind": "material",
        "held_style": "carry",
        "desc": "Cụm tinh thể thạch anh cộng hưởng tần số cao ổn định nhịp xung cho máy móc Aether.",
        "glow": [0.38, 0.92, 1.0],
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            params={"form": "crystal"}, emissive={3: EMI_CYAN}, yaw=-16.0, pitch=10.0,
        ),
    },
    {
        "id": "mat_slag_scrap",
        "name": "Phế Liệu Cơ Khí Cổ",
        "kind": "material",
        "held_style": "carry",
        "desc": "Mảnh sắt thép han rỉ màu xanh đồng rớt từ cỗ máy hỏng, có thể tái luyện tại xưởng cơ khí.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "iron", 2: "verdigris", 3: "bronze", 4: "stone_grey"},
            params={"form": "ore"}, yaw=-32.0, pitch=20.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, STIMPACKS & ENGINEERING ELIXIRS (kind: "consumable")
    # --------------------------------------------------------------------------
    {
        "id": "cons_brass_tonic_hp",
        "name": "Thuốc Hồi Phục Thợ Máy",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 75,
        "glow": [1.0, 0.34, 0.42],
        "desc": "Hồi ngay 75 HP — Bình thuốc thảo dược pha khoáng đồng thau ấm bụng của Kỹ Sư chiến trường.",
        "sculpt": _arch_sculpt(
            "potion", {1: "brass", 2: "oak_wood", 3: "potion_crimson", 4: "glass_ice"},
            params={"shape": "round"}, emissive={3: EMI_CRIMSON}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "cons_steam_med_stim",
        "name": "Ống Tiêm Hồi Sinh Áp Lực",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 120,
        "glow": [1.0, 0.34, 0.42],
        "desc": "Hồi ngay 120 HP — Ống tiêm khí nén đẩy huyết thanh phục hồi tức thì ngay giữa giao tranh Boss.",
        "sculpt": _fn_sculpt(
            _sculpt_stim_injector, {1: "brass", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            emissive={3: EMI_CRIMSON}, yaw=-14.0, pitch=10.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_alchemical_heart_flask",
        "name": "Bình Huyết Tương Lò Hơi",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 165,
        "glow": [1.0, 0.28, 0.44],
        "desc": "Hồi ngay 165 HP — Bình hình tim tinh luyện từ tinh thể Aether giúp vá thương siêu tốc.",
        "sculpt": _arch_sculpt(
            "potion", {1: "rose_gold", 2: "gold", 3: "blood_ruby", 4: "glass_ice"},
            params={"shape": "heart"}, emissive={3: EMI_CRIMSON}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_aether_coolant_mp",
        "name": "Dung Dịch Tản Nhiệt Aether",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 85,
        "glow": [0.34, 0.72, 1.0],
        "desc": "Hồi ngay 85 MP — Dung dịch xanh mát nạp lại năng lượng cho tháp pháo và vũ khí điện từ.",
        "sculpt": _arch_sculpt(
            "potion", {1: "copper", 2: "birch_wood", 3: "potion_sapphire", 4: "glass_ice"},
            params={"shape": "erlenmeyer"}, emissive={3: EMI_BLUE}, yaw=-20.0, pitch=12.0,
        ),
    },
    {
        "id": "cons_cryo_mana_canister",
        "name": "Bình Nén Mana Hạ Nhiệt",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 140,
        "glow": [0.32, 0.92, 1.0],
        "desc": "Hồi ngay 140 MP — Bình nén lạnh siêu dẫn làm nguội lõi Aether tức thời để xả chiêu liên tục.",
        "sculpt": _fn_sculpt(
            _sculpt_coolant_canister, {1: "silver", 2: "brass", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_CYAN}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_flux_ampoule",
        "name": "Ống Tinh Chất Song Lực",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 90,
        "mana": 90,
        "glow": [1.0, 0.46, 0.84],
        "desc": "Hồi ngay 90 HP & 90 MP — Bình hồ lô pha trộn huyết thanh và tinh chất Aether cân bằng hoàn hảo.",
        "sculpt": _arch_sculpt(
            "potion", {1: "gold", 2: "copper", 3: "magenta_core", 4: "glass_ice"},
            params={"shape": "gourd"}, emissive={3: EMI_ROSE}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_stim_overdrive",
        "name": "Huyết Thanh Quá Tải Kỹ Sư",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "glow": [1.0, 0.68, 0.22],
        "desc": "Buff Quá Tải Kỹ Sư: +22% Sát thương, +18% Tốc đánh & +1 Ô Tháp Pháo tối đa!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_injector, {1: "copper", 2: "gold", 3: "flame_core", 4: "obsidian"},
            emissive={3: EMI_AMBER}, yaw=18.0, pitch=12.0, tilt=32.0,
        ),
    },
    {
        "id": "cons_elixir_overclock_brew",
        "name": "Rượu Dầu Ép Xung Dây Cót",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "mana": 45,
        "glow": [1.0, 0.86, 0.36],
        "desc": "Hồi 45 MP + Buff Quá Tải Kỹ Sư: +22% DMG, +18% Haste & +1 Tháp Pháo khi vận hành dây cót!",
        "sculpt": _arch_sculpt(
            "potion", {1: "brass", 2: "dark_steel", 3: "gold_core", 4: "glass_ice"},
            params={"shape": "diamond"}, emissive={3: EMI_GOLD}, yaw=-22.0, pitch=15.0,
        ),
    },
    {
        "id": "cons_elixir_titan_plating",
        "name": "Dung Dịch Phủ Giáp Titan",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "glow": [0.76, 0.88, 1.0],
        "desc": "Buff Khiên Titan: +14 Giáp (DEF) & Giảm 12% sát thương nhận vào trước các đòn hạng nặng!",
        "sculpt": _arch_sculpt(
            "potion", {1: "dark_steel", 2: "brass", 3: "silver", 4: "glass_ice"},
            params={"shape": "gourd"}, emissive={3: EMI_BLUE}, yaw=26.0, pitch=12.0,
        ),
    },
    {
        "id": "cons_stim_aegis_boiler",
        "name": "Ống Tiêm Hộ Thuẫn Nồi Hơi",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "heal": 50,
        "glow": [1.0, 0.78, 0.32],
        "desc": "Hồi 50 HP + Buff Khiên Titan (+14 DEF & -12% sát thương nhận vào) bảo vệ Kỹ Sư tiền tuyến!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_injector, {1: "bronze", 2: "gold", 3: "acid_amber", 4: "dark_steel"},
            emissive={3: EMI_GOLD}, yaw=-24.0, pitch=16.0, tilt=42.0,
        ),
    },
    {
        "id": "cons_elixir_starlight_focus",
        "name": "Tinh Dầu Tụ Quang Aether",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Buff Tụ Quang Tinh Tú: +14 Hồi MP/giây & Giảm 16% tiêu hao Mana khi triển khai tháp pháo!",
        "sculpt": _arch_sculpt(
            "potion", {1: "silver", 2: "chrono_navy", 3: "aether_cyan", 4: "glass_ice"},
            params={"shape": "diamond"}, emissive={3: EMI_CYAN}, yaw=20.0, pitch=18.0,
        ),
    },
    {
        "id": "cons_elixir_hyper_piston",
        "name": "Thuốc Tăng Tốc Siêu Pít-Tông",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "glow": [0.58, 1.0, 0.36],
        "desc": "Buff Siêu Tăng Tốc: +22% Tốc chạy & +20% Tốc đánh giúp né đạn và sửa tháp pháo chớp nhoáng!",
        "sculpt": _arch_sculpt(
            "potion", {1: "brass", 2: "verdigris", 3: "lime_core", 4: "glass_ice"},
            params={"shape": "erlenmeyer"}, emissive={3: EMI_LIME}, yaw=24.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_chrono_nitro",
        "name": "Ống Tiêm Nitro Dây Cót",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "mana": 40,
        "glow": [0.48, 1.0, 0.62],
        "desc": "Hồi 40 MP + Buff Siêu Tăng Tốc (+22% Tốc chạy & +20% Tốc đánh) tăng nhịp chiến đấu tối đa!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_injector, {1: "silver", 2: "chrono_teal", 3: "lime_core", 4: "dark_steel"},
            emissive={3: EMI_LIME}, yaw=28.0, pitch=14.0, tilt=-44.0,
        ),
    },
    {
        "id": "cons_elixir_boiler_fury",
        "name": "Dược Tề Cuồng Nhiệt Lò Rèn",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "glow": [1.0, 0.24, 0.36],
        "desc": "Buff Cuồng Nộ: +25% Sát thương & +12% Tỉ lệ chí mạng thiêu đốt chiến trường!",
        "sculpt": _arch_sculpt(
            "potion", {1: "gold", 2: "obsidian", 3: "crimson_core", 4: "glass_ice"},
            params={"shape": "round"}, emissive={3: EMI_CRIMSON}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_rivet_skin",
        "name": "Thuốc Da Đinh Tán Thép",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "ironskin",
        "glow": [0.42, 0.96, 0.62],
        "desc": "Buff Da Sắt: +10 Giáp (DEF) & +4 Hồi HP/giây cường hóa thân thể rắn chắc như thép nồi hơi!",
        "sculpt": _fn_sculpt(
            _sculpt_tall_riveted_vial, {1: "iron", 2: "brass", 3: "emerald", 4: "glass_ice"},
            emissive={3: EMI_LIME}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_solar_furnace",
        "name": "Tinh Chất Lò Nhật Quang",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "glow": [1.0, 0.42, 0.78],
        "desc": "Buff Xung Nhật Quang: +28% Sát thương & Hút máu +5 HP mỗi đòn đánh bùng cháy!",
        "sculpt": _arch_sculpt(
            "potion", {1: "solar_gold", 2: "royal_velvet", 3: "magenta_core", 4: "glass_ice"},
            params={"shape": "diamond"}, emissive={3: EMI_ROSE}, yaw=18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE ENGINEER STRUCTURES & WORKSTATIONS (kind: "structure")
    # --------------------------------------------------------------------------
    {
        "id": "struct_eng_brass_lamppost",
        "name": "Trụ Đèn Đường Đồng Thau 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "carry",
        "glow": [1.0, 0.76, 0.34],
        "desc": "Chuột phải đặt trụ đèn hơi nước kiểu cổ điển chiếu sáng rực rỡ quảng trường và xưởng máy.",
        "sculpt": _fn_sculpt(
            _sculpt_brass_lamppost, {1: "brass", 2: "dark_steel", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_AMBER}, yaw=-18.0, pitch=10.0,
        ),
    },
    {
        "id": "struct_eng_clockwork_lantern",
        "name": "Đèn Lồng Dây Cót Aether 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "carry",
        "glow": [0.38, 0.92, 1.0],
        "desc": "Chuột phải đặt đèn lồng khung đồng tỏa ánh sáng lam Aether ổn định trong hầm mỏ tối.",
        "sculpt": _fn_sculpt(
            _sculpt_clockwork_lantern, {1: "brass", 2: "copper", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_CYAN}, yaw=20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_eng_steam_anvil",
        "name": "Đe Rèn Hơi Nước 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.56, 0.22],
        "desc": "Chuột phải đặt Đe Rèn Hơi Nước — Hoạt động như Bàn Chế Tạo mở khóa vũ khí & linh kiện cơ khí.",
        "sculpt": _fn_sculpt(
            _sculpt_steam_anvil, {1: "dark_steel", 2: "brass", 3: "flame_core", 4: "iron"},
            emissive={3: EMI_FLAME}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_eng_gear_barricade",
        "name": "Rào Chắn Bánh Răng Thép 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "desc": "Chuột phải dựng vách chắn thép đinh tán gia cố bánh răng đồng chặn đòn tấn công trong đấu trường.",
        "sculpt": _fn_sculpt(
            _sculpt_gear_barricade, {1: "iron", 2: "brass", 3: "copper", 4: "dark_steel"},
            yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_eng_aether_pylon",
        "name": "Trụ Dẫn Điện Aether 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.34, 0.90, 1.0],
        "desc": "Chuột phải đặt trụ Tesla đồng thau nâng tinh thể Aether tỏa hào quang soi sáng bãi chiến trường.",
        "sculpt": _fn_sculpt(
            _sculpt_aether_pylon, {1: "brass", 2: "copper", 3: "cyan_core", 4: "obsidian"},
            emissive={3: EMI_CYAN}, yaw=16.0, pitch=10.0,
        ),
    },
    {
        "id": "struct_eng_drafting_bench",
        "name": "Bàn Chế Tác Bản Vẽ Cơ Khí 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.42, 0.86, 1.0],
        "desc": "Chuột phải đặt bàn thiết kế Kỹ Sư gỗ sồi viền đồng — Chế tạo linh kiện, bản vẽ và tháp pháo.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "oak_wood", 2: "brass", 3: "cyan_core", 4: "starlight_blue"},
            params={"station_style": "bench"}, emissive={3: EMI_CYAN}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_eng_steam_smelter",
        "name": "Lò Luyện Kim Hơi Nước 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.52, 0.18],
        "desc": "Chuột phải đặt lò gạch nung tăng áp bằng hơi nước — Luyện quặng thành Thỏi Đồng Thau & Hợp Kim.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "terracotta_brick", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            params={"station_style": "smelter"}, emissive={3: EMI_FLAME}, yaw=24.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_eng_blast_furnace",
        "name": "Lò Cao Áp Lực Đồng Thau 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.46, 0.16],
        "desc": "Chuột phải đặt lò cao ống khói bằng thanh đồng đúc — Nung chảy kim loại cứng ở nhiệt độ siêu cao.",
        "sculpt": _fn_sculpt(
            _sculpt_blast_furnace, {1: "bronze", 2: "dark_steel", 3: "flame_orange", 4: "obsidian"},
            emissive={3: EMI_FLAME}, yaw=-14.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_eng_bulkhead_pillar",
        "name": "Trụ Vách Ngăn Thép Chống Nổ 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "desc": "Chuột phải dựng trụ vách thép bọc đồng kín áp làm điểm tựa phòng thủ cho đội hình tháp pháo.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "abyssal_slate", 2: "bronze", 3: "gold_core", 4: "dark_steel"},
            params={"station_style": "pillar"}, emissive={3: EMI_AMBER}, yaw=-28.0, pitch=18.0,
        ),
    },
    {
        "id": "struct_eng_chrono_fabricator",
        "name": "Máy Gia Công Dây Cót 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.68, 0.48, 1.0],
        "desc": "Chuột phải đặt máy gia công chính xác mạ vàng — Trạm chế tạo cơ khí cấp cao của đại sư Kỹ Sư.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "chrono_navy", 2: "gold", 3: "void_core", 4: "silver"},
            params={"station_style": "fabricator"}, emissive={3: EMI_VIOLET}, yaw=14.0, pitch=20.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 10 BOSS RELICS & SUMMON IDOLS (kind: "summon_boss" or "material")
    # --------------------------------------------------------------------------
    {
        "id": "summon_s13_automat_key",
        "name": "Chìa Khóa Dây Cót Automat",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s13_clockwork_colossus_automat",
        "held_style": "raised",
        "glow": [0.42, 0.94, 1.0],
        "desc": "Chuột phải vặn dây cót triệu hồi Boss Cơ Khí S13: Khổng Lồ Dây Cót Automat!",
        "sculpt": _fn_sculpt(
            _sculpt_automat_windup_key, {1: "brass", 2: "gold", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=10.0, tilt=-36.0,
        ),
    },
    {
        "id": "summon_s14_ignis_whistle",
        "name": "Còi Hỏa Xa Ignis-Rail",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s14_steam_locomotive_leviathan",
        "held_style": "raised",
        "glow": [1.0, 0.46, 0.18],
        "desc": "Chuột phải thổi hồi còi hơi triệu hồi Boss Hỏa Xa S14: Thiết Giáp Hỏa Xa Ignis-Rail!",
        "sculpt": _fn_sculpt(
            _sculpt_locomotive_whistle, {1: "brass", 2: "crimson_metal", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_FLAME}, yaw=-18.0, pitch=10.0, tilt=-32.0,
        ),
    },
    {
        "id": "relic_s13_automat_crown_gear",
        "name": "Bánh Răng Vương Miện Automat",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.34],
        "desc": "Thánh tích Boss S13 Khổng Lồ Dây Cót Automat — Vòng bánh răng hoàng kim chứa xung nhịp vận hành cốt lõi.",
        "sculpt": _arch_sculpt(
            "boss_relic", {1: "brass", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            emissive={3: EMI_GOLD}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s13_pendulum_heart",
        "name": "Trái Tim Quả Lắc Automat",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Chiến lợi phẩm Boss S13 Khổng Lồ Dây Cót Automat — Quả cầu hồi chuyển tinh thể quay bất tận không chịu ma sát.",
        "sculpt": _arch_sculpt(
            "chrono_orb", {1: "brass", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            emissive={3: EMI_CYAN}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s13_golem_optics",
        "name": "Thấu Kính Thị Giác Automat",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Thấu kính đơn tròng phát sáng lam Aether tách từ Khổng Lồ Dây Cót Automat, ghi nhớ toàn bộ quỹ đạo ngắm bắn.",
        "sculpt": _arch_sculpt(
            "emblem_ring", {1: "brass", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            params={"form": "monocle"}, emissive={3: EMI_CYAN}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s13_automaton_codex",
        "name": "Cơ Khí Bí Điển Thất Truyền",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.44, 0.92, 1.0],
        "desc": "Quyển mật thư bọc thanh đồng rớt từ Khổng Lồ Dây Cót Automat, lưu giữ bí kíp rèn lõi năng lượng tự trị.",
        "sculpt": _arch_sculpt(
            "tome", {1: "bronze", 2: "gold", 3: "cyan_core", 4: "parchment"},
            emissive={3: EMI_CYAN}, yaw=-14.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s14_ignis_furnace_heart",
        "name": "Trái Tim Lò Hỏa Xa Ignis",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.44, 0.18],
        "desc": "Thánh tích Boss S14 Thiết Giáp Hỏa Xa Ignis-Rail — Lõi buồng đốt hỏa ngục vẫn rền vang tiếng hơi áp suất cực đại.",
        "sculpt": _arch_sculpt(
            "boss_relic", {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "obsidian"},
            emissive={3: EMI_FLAME}, yaw=24.0, pitch=16.0,
        ),
    },
    {
        "id": "relic_s14_leviathan_cowcatcher",
        "name": "Khiên Mũi Đầu Máy Hỏa Xa",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.62, 0.22],
        "desc": "Mảnh cản mũi bọc thép rèn nóng rớt từ Thiết Giáp Hỏa Xa Ignis-Rail, từng nghiền nát cả núi đá.",
        "sculpt": _arch_sculpt(
            "shield_acc", {1: "dark_steel", 2: "copper", 3: "flame_orange", 4: "obsidian"},
            params={"shape": "aegis"}, emissive={3: EMI_AMBER}, yaw=-20.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s14_aether_coal_gem",
        "name": "Hồng Ngọc Than Aether Rực Cháy",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.36, 0.28],
        "desc": "Viên than Aether kết tinh dưới áp suất nồi hơi của Thiết Giáp Hỏa Xa Ignis-Rail, tỏa nhiệt năng bất diệt cho lò rèn.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "obsidian", 2: "solar_gold", 3: "crimson_core", 4: "dark_steel"},
            params={"form": "gem"}, emissive={3: EMI_CRIMSON}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s14_rail_emblem",
        "name": "Huy Hiệu Đế Chế Hỏa Xa",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.84, 0.32],
        "desc": "Huân chương hoàng kim vinh danh người khuất phục Thiết Giáp Hỏa Xa Ignis-Rail trên tuyến đường sắt cổ.",
        "sculpt": _arch_sculpt(
            "emblem_ring", {1: "crimson_metal", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            params={"form": "medallion"}, emissive={3: EMI_GOLD}, yaw=-16.0, pitch=14.0,
        ),
    },
]


# ==============================================================================
# 52 ACYCLIC CRAFTING RECIPES (ROOTED STRICTLY IN BASE GAMEDATA + PART C DAG)
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1 & 2: The 8 Required Shared Engineer Components (01..08) ---
    {
        "result": "mat_brass_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_copper": 2, "item_bar_iron": 1},
    },
    {
        "result": "mat_boiler_plate",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_brass_ingot": 2, "item_bar_iron": 2},
    },
    {
        "result": "mat_brass_gear",
        "count": 3,
        "station": "station_workbench",
        "ing": {"mat_brass_ingot": 2, "item_bar_copper": 1},
    },
    {
        "result": "mat_clockwork_spring",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_bar_iron": 2, "mat_brass_ingot": 1},
    },
    {
        "result": "mat_copper_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_bar_copper": 3, "item_wood": 2},
    },
    {
        "result": "mat_steam_piston",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_brass_ingot": 2, "item_bar_iron": 2, "item_gel": 2},
    },
    {
        "result": "mat_servo_motor",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_brass_gear": 2, "mat_copper_coil": 2, "mat_clockwork_spring": 1},
    },
    {
        "result": "mat_aether_capacitor",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_copper_coil": 2, "item_crystal_aether": 2, "item_bar_aether": 1},
    },

    # --- 16 Additional Engineer Materials & Blueprints (09..24) ---
    {
        "result": "mat_bronze_alloy",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_brass_ore": 2, "item_bar_copper": 2, "item_stone": 1},
    },
    {
        "result": "mat_solder_bar",
        "count": 3,
        "station": "station_furnace",
        "ing": {"item_ore_iron": 2, "item_ore_copper": 1},
    },
    {
        "result": "mat_rivet_pack",
        "count": 4,
        "station": "station_workbench",
        "ing": {"mat_slag_scrap": 2, "item_bar_iron": 1, "mat_brass_ingot": 1},
    },
    {
        "result": "mat_flywheel_disc",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_brass_gear": 2, "item_bar_iron": 2},
    },
    {
        "result": "mat_steam_valve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_brass_ingot": 2, "item_bar_copper": 1},
    },
    {
        "result": "mat_pressure_gauge",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_brass_ingot": 2, "item_lens": 1, "mat_clockwork_spring": 1},
    },
    {
        "result": "mat_turbine_blade",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_boiler_plate": 1, "mat_brass_gear": 1},
    },
    {
        "result": "mat_steam_core",
        "count": 1,
        "station": "station_furnace",
        "ing": {"mat_boiler_plate": 2, "mat_steam_piston": 1, "mat_pressure_gauge": 1, "item_gel": 4},
    },
    {
        "result": "mat_vacuum_diode",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_copper_coil": 1, "item_lens": 1, "mat_solder_bar": 1},
    },
    {
        "result": "mat_dynamo_magnet",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_bar_iron": 3, "mat_copper_coil": 1},
    },
    {
        "result": "mat_copper_piping",
        "count": 3,
        "station": "station_workbench",
        "ing": {"item_bar_copper": 2, "mat_solder_bar": 1},
    },
    {
        "result": "mat_clockwork_escapement",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_brass_gear": 2, "mat_clockwork_spring": 2, "item_gear_chrono": 1},
    },
    {
        "result": "mat_aether_coil_bus",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "mat_solder_bar": 2, "mat_vacuum_diode": 1},
    },
    {
        "result": "mat_blueprint_turret",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_brass_gear": 2, "item_gel": 2},
    },
    {
        "result": "mat_blueprint_automaton",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_servo_motor": 1, "item_lens": 1},
    },
    {
        "result": "mat_blueprint_rail_cannon",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_aether_capacitor": 1, "mat_dynamo_magnet": 1},
    },

    # --- 16 Consumables, Stimpacks & Engineering Elixirs (25..40) ---
    {
        "result": "cons_brass_tonic_hp",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"item_gel": 3, "mat_brass_ingot": 1, "item_wood": 1},
    },
    {
        "result": "cons_steam_med_stim",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_brass_tonic_hp": 2, "mat_steam_piston": 1},
    },
    {
        "result": "cons_alchemical_heart_flask",
        "count": 2,
        "station": "station_altar",
        "ing": {"cons_steam_med_stim": 1, "item_crystal_aether": 2, "item_gel": 4},
    },
    {
        "result": "cons_aether_coolant_mp",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"item_crystal_aether": 1, "item_gel": 3, "mat_copper_coil": 1},
    },
    {
        "result": "cons_cryo_mana_canister",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_aether_coolant_mp": 2, "mat_aether_capacitor": 1},
    },
    {
        "result": "cons_dual_flux_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_brass_tonic_hp": 1, "cons_aether_coolant_mp": 1, "mat_aether_quartz_cell": 1, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_brass_gear": 2, "mat_steam_piston": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_overclock_brew",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_clockwork_spring": 2, "mat_servo_motor": 1, "item_gel": 2},
    },
    {
        "result": "cons_elixir_titan_plating",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_boiler_plate": 1, "item_bar_iron": 2, "item_gel": 3},
    },
    {
        "result": "cons_stim_aegis_boiler",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_steam_core": 1, "item_bar_iron": 2, "item_stone": 4},
    },
    {
        "result": "cons_elixir_starlight_focus",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "item_crystal_aether": 2, "item_gel": 2},
    },
    {
        "result": "cons_elixir_hyper_piston",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_turbine_blade": 1, "mat_clockwork_spring": 1, "item_gel": 3},
    },
    {
        "result": "cons_stim_chrono_nitro",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_servo_motor": 1, "item_gear_chrono": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_boiler_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_steam_piston": 1, "mat_sulfur_ash": 2, "item_bar_copper": 2},
    },
    {
        "result": "cons_elixir_rivet_skin",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_rivet_pack": 2, "item_ore_iron": 2, "item_gel": 2},
    },
    {
        "result": "cons_elixir_solar_furnace",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_steam_core": 1, "item_bar_aether": 2, "item_crystal_aether": 2},
    },

    # --- 10 Placeable Engineer Structures & Workstations (41..50) ---
    {
        "result": "struct_eng_brass_lamppost",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_brass_ingot": 2, "item_torch": 1, "mat_copper_piping": 1},
    },
    {
        "result": "struct_eng_clockwork_lantern",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_brass_gear": 2, "mat_vacuum_diode": 1, "item_crystal_aether": 1},
    },
    {
        "result": "struct_eng_steam_anvil",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_boiler_plate": 2, "mat_steam_piston": 1, "item_bar_iron": 4},
    },
    {
        "result": "struct_eng_gear_barricade",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_boiler_plate": 2, "mat_rivet_pack": 2, "item_stone": 4},
    },
    {
        "result": "struct_eng_aether_pylon",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_copper_coil": 2, "mat_aether_capacitor": 1, "mat_blueprint_rail_cannon": 1, "item_bar_aether": 2},
    },
    {
        "result": "struct_eng_drafting_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_brass_gear": 3, "mat_blueprint_turret": 1},
    },
    {
        "result": "struct_eng_steam_smelter",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_furnace": 1, "mat_bronze_alloy": 2, "mat_boiler_plate": 2, "mat_steam_valve": 1},
    },
    {
        "result": "struct_eng_blast_furnace",
        "count": 1,
        "station": "station_furnace",
        "ing": {"mat_steam_core": 1, "mat_bronze_alloy": 2, "mat_boiler_plate": 2, "mat_copper_piping": 2},
    },
    {
        "result": "struct_eng_bulkhead_pillar",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_boiler_plate": 1, "mat_rivet_pack": 2},
    },
    {
        "result": "struct_eng_chrono_fabricator",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_servo_motor": 2, "mat_flywheel_disc": 1, "mat_clockwork_escapement": 1, "mat_aether_coil_bus": 1},
    },

    # --- 2 Boss Summon Idols (51..52) ---
    {
        "result": "summon_s13_automat_key",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_brass_gear": 4, "mat_clockwork_spring": 3, "mat_flywheel_disc": 1, "mat_blueprint_automaton": 1},
    },
    {
        "result": "summon_s14_ignis_whistle",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_steam_core": 2, "mat_boiler_plate": 3, "mat_pressure_gauge": 1, "mat_steam_valve": 2, "item_bar_aether": 2},
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 01 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
