"""Batch 04 Part C: Kỹ Sư Dung Nham & Lò Rèn Địa Ngục —
Materials, Tech Components, Consumables, Structures & S17/E10 Boss Relics.

EXACTLY 64 unique Pixel-PBR 2D3D items + 52 acyclic crafting recipes:
  - 28 Magma-Forge Materials, Components & Blueprints:
      * 8 required shared Batch 04 materials (craftable strictly from gamedata_compiled.json)
      * 4 raw Boss-Drop materials from S17 Pyroth & E10 Solenne (wired into optional non-blocking recipes)
      * 16 additional craftable Magma/Hellfire materials (0 dead-end materials, incl. 3 distinct blueprints)
  - 16 Consumables, Thermal Stimpacks & Phoenix Elixirs:
      * 6 Heal / Mana / Dual HP+MP thermal tonics (heal 140..200, mana 125..180)
      * 10 Combat Stimpacks & Elixirs with 100% runtime buff parity (buff_duration 220..280s)
  - 10 Placeable Magma-Forge Structures (torch_brazier, workbench, furnace, wall_pillar)
  - 10 Boss Summons & S17/E10 Relics:
      * 2 Boss Summon Idols (S17 Cự Xà Đa Đầu Dung Nham Pyroth & E10 Phượng Hoàng Tro Tàn Solenne)
      * 8 Boss Drop Relics (4 S17 Pyroth + 4 E10 Solenne, bespoke non-cloned silhouettes)
"""
from __future__ import annotations

import math
from typing import Any

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    rot_x,
    rot_y,
    rot_z,
)

# Material slot constants matching lib_expansion_archetypes
M1, M2, M3, M4 = 1, 2, 3, 4

# Selective HDR Emissive core color pairs: (bright_peak_rgb, mid_glow_rgb)
EMI_VOLCANIC_ORANGE = ((255, 224, 132), (252, 118, 28))
EMI_MOLTEN_ORANGE = ((255, 236, 152), (248, 138, 30))
EMI_MOLTEN_GOLD = ((255, 246, 168), (242, 178, 38))
EMI_SOLAR_GOLD = ((255, 248, 176), (246, 188, 44))
EMI_SOLAR_AMBER = ((255, 234, 144), (248, 148, 34))
EMI_AMBER_GLOW = ((255, 226, 124), (240, 132, 26))
EMI_MAGMA_RED = ((255, 166, 112), (238, 62, 42))
EMI_CRIMSON = ((255, 146, 158), (232, 46, 72))
EMI_BLUE = ((172, 226, 255), (62, 150, 248))
EMI_CYAN = ((184, 252, 255), (54, 210, 246))
EMI_EMERALD = ((182, 255, 212), (48, 216, 134))
EMI_LIME = ((216, 255, 152), (118, 232, 54))
EMI_VIOLET = ((230, 188, 255), (160, 92, 246))
EMI_MAGENTA = ((255, 178, 244), (232, 66, 208))


# ==============================================================================
# BESPOKE 3D PIXEL-PBR SCULPTORS (MAGMA-FORGE ENGINEER & HELLFIRE FOUNDRY)
# ==============================================================================

def _sculpt_cinder_core_cage(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bespoke faceted molten-core containment cage (NOT bare chrono_orb!) for mat_cinder_core."""
    # Stepped hexagonal volcanic-bronze & gold thermal pedestal cradle
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 5.2, 0.0), 6.2, 7.2, M4, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 5.4, 0.0), 7.6, 1.45, M1, 2, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    # Upper hexagonal forged gold containment crown & pressure vent finial
    sc.add_ring_torus((0.0, 20.6, 0.0), 6.8, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.sculpt_capsule((0.0, 21.0, 0.0), (0.0, 23.8, 0.0), 3.0, 2.1, M1, 4, flat_caps=True)
    # 4 arched forged bronze-crimson containment cage ribs enclosing the molten crystal heart
    for ci in range(4):
        ca = ci * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ca), math.sin(ca)
        pts = [
            (cx * 6.8, 5.4, cz * 6.8),
            (cx * 8.6, 13.0, cz * 8.6),
            (cx * 6.2, 20.6, cz * 6.2),
        ]
        sc.add_spline_tube(pts, [1.3, 1.2, 1.15], [1.2, 1.1, 1.05], M1 if ci % 2 == 0 else M4, 5 + ci, n_rings=10, n_sides=6)
    # Faceted blazing molten cinder crystal cluster + tilted solar-gold heat gimbal inside cage
    sc.add_faceted_gem((0.0, 13.0, 0.0), (4.8, 6.2, 4.8), M3, 9, n_sides=6)
    sc.add_crystal_prism((-2.4, 6.4, 1.2), (-0.22, 0.96, 0.12), 11.4, 2.3, M3, 10, n_sides=6)
    sc.add_crystal_prism((2.4, 6.4, -1.0), (0.24, 0.96, -0.10), 10.8, 2.2, M3, 11, n_sides=6)
    sc.add_ring_torus((0.0, 13.0, 0.0), 6.2, 0.9, M2, 12, rot_mat=rot_x(58.0) @ rot_z(24.0), n_seg=18, n_sides=6)


def _sculpt_thermal_pressure_valve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Brass-crimson magma pressure valve wheel with ribbed horizontal manifold & glowing sight dial."""
    # Heavy horizontal crimson-bronze manifold body with twin flanged collars
    sc.sculpt_capsule((-8.8, 8.2, 0.0), (8.8, 8.2, 0.0), 3.5, 3.5, M4, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.4, 8.4):
        sc.add_ring_torus((sx, 8.2, 0.0), 4.6, 1.2, M2, 2, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Central bronze pressure bonnet & glowing molten-orange sight gauge on front
    sc.sculpt_capsule((0.0, 8.2, 0.0), (0.0, 16.0, 0.0), 3.7, 2.9, M1, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 8.2, 3.3), 3.0, 0.75, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 8.2, 3.9), (2.4, 2.4, 1.5), M3, 5, n_sides=6)
    sc.add_ring_torus((0.0, 13.8, 0.0), 3.6, 0.95, M2, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Valve stem & bold 6-spoke crimson-brass handwheel tilted cleanly for 3D icon readability
    sc.sculpt_capsule((0.0, 15.6, 0.0), (0.0, 21.4, 0.0), 1.5, 1.5, M4, 7, flat_caps=True)
    rm_w = rot_x(68.0)
    sc.add_ring_torus((0.0, 21.2, 0.0), 6.8, 1.35, M1, 8, rot_mat=rm_w, n_seg=22, n_sides=8)
    for si in range(3):
        ang = si * math.pi / 3.0
        p0 = rm_w @ (-math.cos(ang) * 6.4, -math.sin(ang) * 6.4, 0.0)
        p1 = rm_w @ (math.cos(ang) * 6.4, math.sin(ang) * 6.4, 0.0)
        sc.sculpt_capsule(
            (float(p0[0]), 21.2 + float(p0[1]), float(p0[2])),
            (float(p1[0]), 21.2 + float(p1[1]), float(p1[2])),
            0.9, 0.9, M2, 9 + si,
        )
    sc.sculpt_ellipsoid((0.0, 21.8, 0.0), (2.1, 1.7, 2.1), M3, 12)


def _sculpt_furnace_optical_lens(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gilded crimson-amber furnace optical lens framed in octagonal shutter bezel & heat hood."""
    # Beveled bronze-gold mounting foot shoe
    sc.add_beveled_box((0.0, 4.0, 0.0), (10.6, 3.2, 6.8), 0.75, M4, 1)
    # Heavy octagonal crimson-metal outer housing & gleaming solar-gold inner bezel
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.4, 1.95, M1, 2, n_seg=8, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.0, 1.4), 6.8, 1.05, M2, 3, n_seg=8, n_sides=6)
    # Protective arched solar-gold thermal visor baffle crowning the upper lens rim
    sc.add_ring_torus((0.0, 14.2, 1.2), 9.4, 1.15, M2, 4, arc_rad=math.pi * 0.85, start_rad=math.pi * 0.075, n_seg=14, n_sides=6)
    # Multi-faceted blazing amber-orange furnace focusing lens core
    sc.add_faceted_gem((0.0, 14.0, 0.8), (6.0, 6.0, 3.2), M3, 5, n_sides=8)
    # Twin side brass calibration thumbscrews + top shutter dial
    for sx in (-10.0, 10.0):
        sc.sculpt_capsule((sx * 0.84, 14.0, 0.0), (sx, 14.0, 0.0), 1.6, 1.7, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.4, 0.0), (0.0, 25.0, 0.0), 1.7, 1.4, M2, 7, flat_caps=True)


def _sculpt_hydra_magma_scale(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S17 Drop: Overlapping volcanic-bronze & crimson hydra magma scale with blazing lava veins."""
    # Broad armored diamond volcanic-bronze dragon-hydra scale body
    sc.add_beveled_box((0.0, 14.0, -0.4), (15.4, 13.6, 3.8), 1.2, M1, 1, rot_mat=rot_z(45.0), relief=RELIEF_SCALES)
    # Overlapping lower fiery-red scaled plate tier
    sc.add_beveled_box((0.0, 8.6, 0.7), (12.0, 8.4, 3.5), 1.0, M2, 2, relief=RELIEF_SCALES)
    # Twin jagged magma-gold armored flank ridges framing the scale
    for sx in (-1.0, 1.0):
        pts = [(sx * 2.4, 4.0, 0.9), (sx * 8.0, 11.4, 0.5), (sx * 5.2, 20.8, 0.0)]
        sc.add_spline_tube(pts, [1.6, 1.85, 0.95], [1.25, 1.35, 0.75], M4, 3, n_rings=12, n_sides=6)
    # Central volcanic dorsal ridge & glowing forked molten-orange magma fissures
    sc.add_crystal_prism((0.0, 13.8, 1.3), (0.0, 1.0, 0.0), 10.6, 2.6, M1, 4, n_sides=6)
    sc.sculpt_capsule((0.0, 6.0, 2.7), (0.0, 19.6, 2.4), 1.4, 0.95, M3, 5)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 11.6, 2.6), (sx * 4.4, 15.6, 2.2), 1.0, 0.65, M3, 6)
    sc.add_faceted_gem((0.0, 13.0, 3.1), (2.9, 3.6, 1.8), M3, 7, n_sides=6)


def _sculpt_basalt_ember_ore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S17 Drop: Bright bronze-iron volcanic ore chunk bursting with blazing molten orange magma veins."""
    # Bright metallic volcanic bronze-terracotta rocky matrix (NEVER muddy dark pebble!)
    sc.sculpt_ellipsoid((0.0, 9.4, 0.0), (8.8, 6.8, 7.8), M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((-4.4, 7.8, 2.8), (4.8, 4.4, 4.5), M4, 2, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((4.6, 8.0, -2.0), (4.6, 4.2, 4.4), M4, 3, relief=RELIEF_VORONOI_BASALT)
    # 5 bold blazing molten-orange & solar-gold crystal magma veins erupting upward & outward!
    veins = [
        ((0.0, 10.6, 0.4), (0.06, 1.0, 0.05), 14.0, 3.3, M3),
        ((-4.8, 9.8, 1.6), (-0.42, 0.90, 0.14), 10.8, 2.6, M3),
        ((4.8, 10.0, -0.8), (0.44, 0.88, -0.10), 10.4, 2.5, M2),
        ((1.4, 9.4, 4.4), (0.14, 0.78, 0.60), 8.4, 2.3, M3),
        ((-2.4, 9.6, -3.6), (-0.24, 0.84, -0.46), 8.6, 2.2, M2),
    ]
    for idx, (bp, bd, ln, rd, mid) in enumerate(veins):
        sc.add_crystal_prism(bp, bd, ln, rd, mid, 4 + idx, n_sides=6)
    sc.add_faceted_gem((0.2, 11.2, 5.4), (2.9, 3.0, 2.2), M3, 9, n_sides=6)


def _sculpt_phoenix_cinder_plume(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """E10 Drop: Sweeping solar-gold, crimson-flame & ivory-ash Phoenix cinder feather plume."""
    # Graceful arched solar-gold quill spine
    rachis = [(-5.0, 3.4, 0.0), (-1.4, 10.4, 0.4), (2.4, 17.6, 0.2), (6.0, 24.8, 0.0)]
    sc.add_spline_tube(rachis, [1.5, 1.35, 1.1, 0.7], [1.35, 1.2, 1.0, 0.65], M1, 1, n_rings=16, n_sides=8)
    # Ornate solar-gold quill cuff clasp
    sc.add_ring_torus((-3.8, 6.2, 0.2), 2.6, 0.95, M1, 2, rot_mat=rot_z(-28.0) @ rot_x(90.0), n_seg=14, n_sides=6)
    # Lush overlapping crimson-flame, solar-gold & ivory-ash phoenix feather vane barbs
    barbs = [
        ((-1.8, 8.6, 0.2), (-8.6, 14.6, -0.4), 2.5, M2),
        ((-0.2, 12.2, 0.2), (-7.4, 19.4, -0.4), 2.6, M4),
        ((1.6, 15.8, 0.2), (-4.4, 23.4, -0.2), 2.3, M1),
        ((-0.8, 9.2, 0.2), (6.6, 11.6, -0.4), 2.5, M2),
        ((0.8, 12.8, 0.2), (8.6, 16.4, -0.4), 2.6, M4),
        ((2.6, 16.8, 0.2), (8.8, 21.4, -0.2), 2.2, M1),
    ]
    for idx, (p0, p1, rad, mid) in enumerate(barbs):
        mx = (p0[0] + p1[0]) * 0.5
        my = (p0[1] + p1[1]) * 0.5 + 1.1
        sc.add_spline_tube(
            [p0, (mx, my, 0.0), p1],
            [rad * 0.85, rad, rad * 0.35],
            [1.15, 1.05, 0.48],
            mid, 3 + idx, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=8,
        )
    # Radiant solar-amber phoenix ember flame crystal at plume crown & center eye
    sc.add_crystal_prism((4.2, 21.2, 0.4), (0.42, 0.90, 0.0), 6.4, 2.3, M3, 9, n_sides=6)
    sc.add_faceted_gem((0.8, 14.2, 1.5), (2.5, 3.2, 1.5), M3, 10, n_sides=6)


def _sculpt_solar_ash_crystal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """E10 Drop: Ivory-ash & solar-gold filigree calyx holding ascending radiant amber phoenix crystals."""
    # Gilded solar-gold & ivory-ash pedestal calyx
    sc.sculpt_capsule((0.0, 2.8, 0.0), (0.0, 6.4, 0.0), 4.8, 6.2, M2, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 6.4, 0.0), 6.4, 1.2, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Three jagged ascending radiant amber, crimson-flame & ivory-ash crystal spires
    sc.add_crystal_prism((-1.0, 6.0, 0.0), (-0.10, 0.99, 0.0), 19.6, 4.3, M3, 3, n_sides=6)
    sc.add_crystal_prism((3.8, 6.0, 0.8), (0.28, 0.95, 0.12), 15.2, 3.2, M4, 4, n_sides=6)
    sc.add_crystal_prism((-5.0, 6.0, -0.8), (-0.36, 0.92, -0.10), 11.8, 2.5, M1, 5, n_sides=6)
    # Tilted solar-gold sunburst halo ring orbiting the crystal spires
    sc.add_ring_torus((0.2, 14.4, 0.0), 7.6, 1.05, M2, 6, rot_mat=rot_x(62.0) @ rot_z(-18.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.4, 14.2, 4.0), (2.7, 3.4, 1.8), M3, 7, n_sides=8)


def _sculpt_magma_fuel_canister(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pressurized bronze-copper magma fuel cylinder with glowing lava sight column & brass pressure dial."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.4, 0.0), 6.5, 6.5, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 17.8, 0.0), 6.3, 6.1, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry in (8.2, 15.2):
        sc.add_ring_torus((0.0, ry, 0.0), 6.8, 1.05, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing molten magma level column on front
    sc.sculpt_capsule((0.0, 7.6, 5.5), (0.0, 15.8, 5.5), 2.0, 2.0, M3, 4, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((0.0, 18.2, 0.0), (5.9, 3.2, 5.9), M1, 5)
    sc.sculpt_capsule((0.0, 20.6, 0.0), (0.0, 24.4, 0.0), 2.5, 2.0, M2, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 23.6, 0.0), 3.7, 0.9, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Side thermal pressure gauge
    sc.sculpt_capsule((4.4, 19.4, 0.0), (7.8, 21.4, 0.0), 1.25, 1.25, M4, 8)
    sc.sculpt_ellipsoid((8.2, 21.6, 0.0), (1.9, 1.9, 1.9), M3, 9)


def _sculpt_pyro_heating_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stacked helical solar-gold & crimson induction heating coil wrapping a molten core column."""
    sc.add_beveled_box((0.0, 4.0, 0.0), (14.6, 3.2, 10.8), 0.75, M1, 1)
    sc.add_beveled_box((0.0, 22.0, 0.0), (14.6, 3.2, 10.8), 0.75, M1, 2)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 20.4, 0.0), 3.5, 3.5, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ci in range(4):
        cy = 7.4 + ci * 3.8
        sc.add_ring_torus((0.0, cy, 0.0), 5.8, 1.4, M2 if ci % 2 == 0 else M4, 4 + ci, rot_mat=rot_x(82.0), n_seg=20, n_sides=8)
    for sx in (-6.8, 6.8):
        sc.sculpt_capsule((sx, 5.2, 0.0), (sx, 20.8, 0.0), 1.1, 1.1, M1, 8)
    sc.add_faceted_gem((0.0, 13.0, 6.0), (2.3, 2.9, 1.5), M3, 9, n_sides=6)


def _sculpt_solar_crucible_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gilded solar-gold & crimson open crucible cradle holding a blazing miniature sun-prism cluster."""
    # Wide footed ceremonial crucible chalice base
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.6, 0.0), 6.2, 5.0, M1, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 11.4, 0.0), 5.6, 8.8, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 11.6, 0.0), 8.6, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # 3 sweeping golden sun-crest prongs arching up around the blazing solar core
    for pi in range(3):
        pa = pi * math.tau / 3.0 + 0.52
        cx, cz = math.cos(pa), math.sin(pa)
        pts = [(cx * 8.2, 11.8, cz * 8.2), (cx * 9.0, 17.6, cz * 9.0), (cx * 5.8, 22.8, cz * 5.8)]
        sc.add_spline_tube(pts, [1.45, 1.3, 0.85], [1.2, 1.1, 0.75], M2, 4 + pi, n_rings=10, n_sides=6)
    # Blazing sun-prism crystal cluster erupting from the crucible heart
    sc.add_faceted_gem((0.0, 15.8, 0.0), (4.8, 5.8, 4.8), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 13.4, 0.0), (0.0, 1.0, 0.0), 11.2, 2.8, M3, 8, n_sides=6)
    sc.add_ring_torus((0.0, 16.2, 0.0), 6.8, 0.9, M4, 9, rot_mat=rot_x(42.0), n_seg=18, n_sides=6)


def _sculpt_magma_blower_turbine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """6-blade swept bronze-gold furnace blower impeller inside armored crimson-steel shroud."""
    rm = rot_x(18.0)
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.8, 2.0, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    for li in range(4):
        la = li * math.pi * 0.5 + math.pi * 0.25
        sc.sculpt_ellipsoid((math.cos(la) * 10.0, 13.0 + math.sin(la) * 9.6, 0.0), (1.9, 1.9, 2.1), M4, 2)
    for bi in range(6):
        ba = bi * math.tau / 6.0
        ca, sa = math.cos(ba), math.sin(ba)
        ca2, sa2 = math.cos(ba + 0.38), math.sin(ba + 0.38)
        pts = [
            (ca * 2.6, 13.0 + sa * 2.6, 0.4),
            (ca2 * 5.8, 13.0 + sa2 * 5.8, 0.0),
            (ca * 8.2, 13.0 + sa * 8.2, -0.4),
        ]
        sc.add_spline_tube(pts, [1.55, 1.8, 1.2], [1.0, 1.1, 0.78], M2 if bi % 2 == 0 else M1, 3 + bi, n_rings=8, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 13.0, 0.4), (3.5, 3.5, 2.9), M4, 9)
    sc.add_faceted_gem((0.0, 13.0, 2.5), (2.5, 2.5, 1.7), M3, 10, n_sides=6)


def _sculpt_thermal_heat_sink(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Finned copper-bronze hellfire heat-sink radiator block pierced by 3 glowing magma heat-pipes."""
    for idx, sx in enumerate((-7.6, 7.6)):
        sc.sculpt_capsule((sx, 4.2, 0.0), (sx, 21.8, 0.0), 2.9, 2.9, M1, 1 + idx, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx, 6.2, 0.0), 3.2, 0.85, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx, 19.8, 0.0), 3.2, 0.85, M2, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for fi, fx in enumerate((-4.4, -2.2, 0.0, 2.2, 4.4)):
        sc.add_beveled_box((fx, 13.0, 0.0), (1.35, 14.6, 6.4), 0.3, M4 if fi % 2 == 0 else M1, 5 + fi)
    for ry in (7.8, 13.0, 18.2):
        sc.sculpt_capsule((-6.4, ry, 2.3), (6.4, ry, 2.3), 1.4, 1.4, M3, 10)
        sc.sculpt_capsule((-6.4, ry, -2.3), (6.4, ry, -2.3), 1.2, 1.2, M3, 11)


def _sculpt_volcanic_sulfur_bowl(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wide flanged terracotta-brass apothecary crucible dish overflowing with tall golden sulfur prisms."""
    # Wide stable stepped foot & crisp flat-rimmed shallow mortar bowl
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.55, M4, 1)
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 10.2, 0.0), 6.2, 10.4, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.4, 0.0), 10.4, 1.45, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Tall dramatic cluster of glowing golden-amber sulfur crystal spires rising cleanly above the rim
    spires = [
        ((0.0, 10.6, 0.0), (0.02, 1.0, 0.04), 13.4, 3.3, M3),
        ((-4.2, 10.4, 1.2), (-0.30, 0.95, 0.10), 10.8, 2.5, M3),
        ((4.4, 10.4, -0.8), (0.32, 0.94, -0.08), 10.4, 2.4, M2),
        ((1.4, 10.4, 3.0), (0.12, 0.90, 0.40), 9.2, 2.2, M3),
        ((-2.2, 10.4, -2.6), (-0.18, 0.92, -0.34), 8.8, 2.1, M3),
    ]
    for idx, (bp, bd, ln, rd, mid) in enumerate(spires):
        sc.add_crystal_prism(bp, bd, ln, rd, mid, 4 + idx, n_sides=6)


def _sculpt_cinder_filament_spool(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ivory-ash & brass flanged ceramic spool wound with glowing incandescent amber-crimson wire."""
    for idx, sx in enumerate((-7.2, 7.2)):
        sc.sculpt_capsule((sx - 0.95, 13.0, 0.0), (sx + 0.95, 13.0, 0.0), 8.3, 8.3, M1, 1 + idx, flat_caps=True)
        sc.add_ring_torus((sx, 13.0, 0.0), 8.3, 1.2, M2, 3, rot_mat=rot_y(90.0), n_seg=20, n_sides=6)
    for ci in range(5):
        cx = -5.0 + ci * 2.5
        mid = M3 if ci % 2 == 0 else M4
        sc.add_ring_torus((cx, 13.0, 0.0), 6.3, 1.5, mid, 4 + ci, rot_mat=rot_y(90.0), n_seg=18, n_sides=8)
    lead = [(0.0, 6.4, 4.0), (4.4, 4.4, 5.8), (8.8, 7.6, 5.0)]
    sc.add_spline_tube(lead, [1.2, 1.1, 1.05], [1.15, 1.05, 1.0], M3, 9, n_rings=10, n_sides=6)
    sc.add_faceted_gem((9.4, 8.0, 5.0), (1.9, 1.9, 1.9), M2, 10, n_sides=6)


def _sculpt_lava_pressure_chamber(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin vertical glowing magma pressure chambers mounted on riveted bronze manifold with copper arch."""
    sc.add_beveled_box((0.0, 4.2, 0.0), (18.0, 3.8, 9.4), 0.85, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    for idx, sx in enumerate((-4.8, 4.8)):
        sc.sculpt_capsule((sx, 6.0, 0.0), (sx, 18.8, 0.0), 4.1, 3.9, M3 if idx == 0 else M4, 2 + idx, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        for ry in (8.6, 16.0):
            sc.add_ring_torus((sx, ry, 0.0), 4.5, 1.0, M2, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((sx, 19.6, 0.0), (3.5, 2.3, 3.5), M1, 5)
    bridge = [(-4.8, 20.8, 0.0), (-2.0, 24.4, 0.0), (2.0, 24.4, 0.0), (4.8, 20.8, 0.0)]
    sc.add_spline_tube(bridge, [1.4, 1.5, 1.5, 1.4], [1.35, 1.45, 1.45, 1.35], M2, 6, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 12.6, 4.3), (2.9, 3.5, 1.9), M3, 7, n_sides=6)


def _sculpt_pyro_gyro_ring(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual-axis solar-gold & crimson-bronze geothermal gyroscope with 4 heat clamps & floating ember gem."""
    rm = rot_x(24.0) @ rot_y(16.0)
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.6, 2.2, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.0, 0.0), 6.3, 1.0, M2, 2, rot_mat=rot_x(-30.0) @ rot_y(-18.0), n_seg=20, n_sides=6)
    for ci in range(4):
        ca = ci * math.pi * 0.5
        pt = rm @ (math.cos(ca) * 8.6, math.sin(ca) * 8.6, 0.0)
        sc.add_faceted_gem((float(pt[0]), 13.0 + float(pt[1]), float(pt[2])), (2.5, 2.5, 2.5), M2 if ci % 2 == 0 else M4, 3 + ci, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 0.4), (3.9, 4.7, 3.7), M3, 7, n_sides=8)


def _sculpt_obsidian_bulkhead(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy volcanic-bronze & terracotta reinforced bulkhead frame with circular glowing magma porthole & rivets."""
    # Heavy architectural bulkhead frame with stepped bottom sill & protruding corner flange lugs
    sc.add_beveled_box((0.0, 4.2, 0.0), (19.6, 3.6, 6.2), 0.75, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 21.8, 0.0), (19.6, 3.4, 6.2), 0.75, M4, 2, relief=RELIEF_FLUTED_ARMOR)
    for idx, sx in enumerate((-7.8, 7.8)):
        sc.add_beveled_box((sx, 13.0, 0.0), (4.2, 16.0, 5.6), 0.7, M1, 3 + idx, relief=RELIEF_FLUTED_ARMOR)
    # Recessed terracotta-bronze bulkhead inner backing wall
    sc.add_beveled_box((0.0, 13.0, -0.8), (13.2, 14.8, 3.2), 0.6, M4, 5)
    # Bold circular brass-gold bolted magma porthole ring framing glowing lava viewport cutout!
    sc.add_ring_torus((0.0, 13.0, 1.8), 6.2, 1.65, M2, 6, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 13.0, 1.2), (5.0, 5.0, 2.2), M3, 7, relief=RELIEF_GEL_CAUSTIC)
    # Twin forged bronze-terracotta protective porthole pressure grille bars across the glowing lens
    sc.sculpt_capsule((0.0, 8.6, 3.0), (0.0, 17.4, 3.0), 0.85, 0.85, M1, 8)
    sc.sculpt_capsule((-4.4, 13.0, 3.0), (4.4, 13.0, 3.0), 0.85, 0.85, M1, 9)
    # 4 corner bulkhead anchor bolts + 4 cardinal porthole rivets in gleaming solar-gold
    for bx in (-7.8, 7.8):
        for by in (4.2, 21.8):
            sc.sculpt_ellipsoid((bx, by, 3.1), (1.45, 1.45, 1.25), M2, 10)
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        sc.sculpt_ellipsoid((math.cos(ra) * 6.2, 13.0 + math.sin(ra) * 6.2, 3.3), (1.15, 1.15, 1.0), M1, 11)


def _sculpt_thermal_unfurled_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Unfurled upright crimson-bronze thermal schematic tablet pinned on solar-gold rollers."""
    rm = rot_y(-12.0)
    sc.add_beveled_box((0.0, 13.0, 0.0), (16.6, 17.0, 2.5), 0.55, M1, 1, rot_mat=rm)
    for ry in (4.4, 21.6):
        sc.sculpt_capsule((-9.8, ry, 0.4), (9.8, ry, 0.4), 1.9, 1.9, M2, 2, flat_caps=True)
        for sx in (-10.2, 10.2):
            sc.sculpt_ellipsoid((sx, ry, 0.4), (1.75, 2.25, 2.25), M4, 3)
    # Embossed glowing molten crucible & coiled hydra diagram on tablet face
    sc.add_ring_torus((0.0, 11.6, 1.8), 4.2, 0.95, M3, 4, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 12.8, 1.9), (0.0, 1.0, 0.0), 5.4, 2.1, M3, 5, n_sides=4)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 8.2, 1.8), (sx, 16.8, 1.8), 0.8, 0.8, M3, 6)


def _sculpt_hellfire_scroll_tube(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Rolled burnt-copper hellfire blueprint tube with heavy flanged brass caps & ember seal."""
    sc.sculpt_capsule((-8.2, 13.0, 0.0), (8.2, 13.0, 0.0), 4.4, 4.4, M1, 1, flat_caps=True)
    for sx in (-8.4, 8.4):
        sc.sculpt_capsule((sx - 1.5, 13.0, 0.0), (sx + 1.5, 13.0, 0.0), 5.3, 5.3, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 13.0, 0.0), 5.6, 1.0, M4, 3, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((0.0, 13.0, 0.0), 4.8, 1.15, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 4.9), (3.5, 3.9, 2.3), M3, 5, n_sides=6)
    sc.add_ring_torus((-4.6, 18.4, 0.0), 2.2, 0.75, M2, 6, n_seg=14, n_sides=6)


def _sculpt_fiery_holo_slate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Ivory-gold & bronze fiery holo-slate projecting a glowing phoenix-urn hologram."""
    rm = rot_y(-16.0) @ rot_x(8.0)
    sc.add_beveled_box((0.0, 12.4, 0.0), (17.0, 18.0, 3.7), 0.95, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 12.4, 1.5), (13.4, 14.2, 1.6), 0.45, M4, 2, rot_mat=rm)
    for sx in (-8.8, 8.8):
        sc.sculpt_capsule((sx, 7.6, 0.2), (sx, 17.2, 0.2), 1.4, 1.4, M2, 3, flat_caps=True)
    # Glowing floating phoenix-urn & twin fiery wings hologram above display face
    sc.sculpt_ellipsoid((0.0, 11.4, 3.6), (2.8, 3.4, 1.6), M3, 4)
    for sx in (-1.0, 1.0):
        wing = [(sx * 1.8, 12.2, 3.6), (sx * 5.0, 15.2, 3.8), (sx * 4.4, 18.2, 3.6)]
        sc.add_spline_tube(wing, [1.1, 1.0, 0.65], [0.95, 0.85, 0.55], M3, 5, n_rings=8, n_sides=6)
    sc.add_crystal_prism((0.0, 14.2, 3.7), (0.0, 1.0, 0.0), 4.6, 1.6, M3, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 21.8, 0.8), (2.4, 2.3, 1.8), M2, 7, n_sides=6)


def _sculpt_magma_syringe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Chunky Magma-Forge Auto-Injector Syringe with ergonomic plunger, armored barrel & needle."""
    sc.add_beveled_box((0.0, 3.0, 0.0), (9.8, 2.5, 3.4), 0.6, M2, 1)
    sc.sculpt_capsule((0.0, 4.0, 0.0), (0.0, 8.6, 0.0), 2.1, 2.2, M4, 2)
    sc.add_beveled_box((0.0, 8.8, 0.0), (11.6, 2.4, 4.6), 0.55, M1, 3)
    sc.sculpt_capsule((0.0, 9.4, 0.0), (0.0, 19.0, 0.0), 3.8, 3.7, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-3.8, 3.8):
        sc.sculpt_capsule((sx, 9.4, 0.0), (sx, 19.0, 0.0), 1.15, 1.15, M1, 5)
    for ry in (12.0, 16.0):
        sc.add_ring_torus((0.0, ry, 0.0), 4.3, 0.9, M2, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 3.4, 1.55, M1, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 1.05, 0.55, M2, 8)


def _sculpt_volcanic_carafe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Faceted octagonal crystal mana carafe cradled in 3 brass filigree ribs with flared collar."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.2, 0.0), 5.8, 6.4, M1, 1, flat_caps=True)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (7.2, 7.5, 7.2), M3, 2, n_sides=8)
    for ri in range(3):
        ra = ri * math.tau / 3.0 + 0.52
        rx, rz = math.cos(ra) * 7.0, math.sin(ra) * 7.0
        pts = [(rx * 0.84, 4.8, rz * 0.84), (rx * 1.06, 11.4, rz * 1.06), (rx * 0.58, 17.8, rz * 0.58)]
        sc.add_spline_tube(pts, [1.05, 1.1, 0.95], [1.0, 1.05, 0.9], M2, 3 + ri, n_rings=10, n_sides=6)
    sc.add_ring_torus((0.0, 18.0, 0.0), 4.0, 1.1, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 18.4, 0.0), (0.0, 21.6, 0.0), 2.6, 2.4, M4, 7, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.9, 2.8, 2.9), M2, 8, n_sides=6)


def _sculpt_magma_thermos_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Insulated industrial copper-gold Dewar thermos canister with twin fluid strips & bail handle."""
    sc.sculpt_capsule((0.0, 2.8, 0.0), (0.0, 5.4, 0.0), 6.3, 6.9, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 17.8, 0.0), 6.9, 6.5, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-3.0, 3.0):
        sc.sculpt_capsule((sx, 7.6, 5.3), (sx, 16.0, 5.3), 1.6, 1.6, M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 17.6, 0.0), 6.9, 1.3, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 6.2, 0.0), 7.0, 1.15, M2, 5, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 18.2, 0.0), (0.0, 21.6, 0.0), 4.3, 3.5, M4, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 23.0, 0.0), 3.0, 0.9, M2, 7, n_seg=14, n_sides=6)


def _sculpt_dual_thermal_ampoule(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin-chamber copper-gold thermal ampoule pairing crimson heal & sapphire mana elixirs."""
    sc.add_beveled_box((0.0, 4.4, 0.0), (14.6, 3.6, 6.6), 0.85, M4, 1)
    sc.sculpt_capsule((-4.3, 6.0, 0.0), (-4.3, 18.8, 0.0), 3.4, 3.3, M2, 2, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((4.3, 6.0, 0.0), (4.3, 18.8, 0.0), 3.4, 3.3, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-4.3, 4.3):
        sc.add_ring_torus((sx, 12.4, 0.0), 3.8, 0.95, M1, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 19.6, 0.0), (14.2, 3.4, 6.4), 0.85, M1, 5)
    sc.sculpt_capsule((0.0, 21.0, 0.0), (0.0, 24.4, 0.0), 2.7, 2.1, M4, 6, flat_caps=True)
    sc.add_faceted_gem((0.0, 12.4, 2.9), (2.5, 3.1, 1.7), M3, 7, n_sides=6)


def _sculpt_dual_phoenix_grail(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sacred Twin-Handled Solar-Gold & Ruby Phoenix Grail cradling a dual-core radiant heart gem."""
    # Ornate stepped crimson-gold pedestal base
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 4.6, 0.0), 6.4, 4.2, M2, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 4.8, 0.0), 4.6, 1.05, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Sculpted double-lobed heart-crested royal elixir vessel with twin arched scroll handles
    sc.sculpt_ellipsoid((-3.0, 12.8, 0.0), (4.6, 5.4, 4.8), M3, 3)
    sc.sculpt_ellipsoid((3.0, 12.8, 0.0), (4.6, 5.4, 4.8), M3, 4)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 11.6, 0.0), 2.8, 6.2, M1, 5, flat_caps=True)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 5.2, 8.2, 0.0), (sx * 10.2, 12.6, 0.0), (sx * 7.2, 18.2, 0.0)]
        sc.add_spline_tube(hdl, [1.35, 1.45, 1.2], [1.25, 1.35, 1.1], M1, 6, n_rings=12, n_sides=8)
    # Gilded phoenix crown collar & glowing flame-crystal finial lid
    sc.add_ring_torus((0.0, 18.4, 0.0), 4.6, 1.1, M1, 7, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 18.6, 0.0), (0.0, 21.8, 0.0), 3.6, 2.2, M2, 8, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.6, 0.0), (2.8, 3.0, 2.8), M3, 9, n_sides=6)
    sc.add_faceted_gem((0.0, 12.4, 4.6), (3.0, 3.6, 1.8), M4, 10, n_sides=8)


def _sculpt_phoenix_chalice_goblet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Winged solar-gold & ivory ceremonial Phoenix Sun-Chalice brimming with roaring flame nectar."""
    # Wide footed crimson-gold chalice pedestal & ribbed stem
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.6, 0.0), 6.4, 3.8, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 9.6, 0.0), 2.4, 2.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 7.0, 0.0), 3.4, 1.0, M1, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Gleaming solar-gold & ivory chalice bowl overflowing with blazing solar flame
    sc.sculpt_capsule((0.0, 9.4, 0.0), (0.0, 17.4, 0.0), 4.2, 7.8, M1, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 17.4, 0.0), 7.8, 1.25, M2, 5, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 18.0, 0.0), (6.5, 3.6, 6.5), M3, 6)
    sc.add_crystal_prism((0.0, 18.2, 0.0), (0.0, 1.0, 0.0), 7.6, 3.0, M3, 7, n_sides=6)
    # Twin layered feathered solar-gold & ivory phoenix wings flaring proudly off the bowl!
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 6.8, 14.4, 0.0), (sx * 11.4, 18.8, 0.0), (sx * 10.6, 24.4, 0.0)]
        sc.add_spline_tube(w_hi, [1.85, 1.75, 0.85], [1.2, 1.05, 0.55], M1, 8, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w_lo = [(sx * 6.6, 12.2, -0.3), (sx * 10.6, 14.8, -0.3), (sx * 10.4, 19.2, -0.4)]
        sc.add_spline_tube(w_lo, [1.5, 1.4, 0.72], [1.05, 0.95, 0.5], M2, 9, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=6)


def _sculpt_horned_magma_jug(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stout bronze-crimson dragon-horned magma battle jug with twin curved horn handles & lava window."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.2, 0.0), 6.2, 7.0, M4, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (8.4, 7.4, 7.6), M1, 2, relief=RELIEF_SCALES)
    # Glowing molten crimson-orange belly window & bronze reinforcement ring
    sc.add_ring_torus((0.0, 11.4, 6.2), 4.4, 1.0, M2, 3, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 6.8), (3.6, 4.0, 2.2), M3, 4, n_sides=6)
    # Twin sweeping dragon-horn shoulder handles arching up & inward
    for sx in (-1.0, 1.0):
        horn = [(sx * 7.2, 13.4, 0.0), (sx * 10.8, 17.4, 0.0), (sx * 6.4, 22.4, 0.0)]
        sc.add_spline_tube(horn, [1.8, 1.6, 0.85], [1.5, 1.3, 0.7], M2, 5, n_rings=12, n_sides=8)
    # Heavy ringed jug spout & glowing ember plug
    sc.sculpt_capsule((0.0, 17.6, 0.0), (0.0, 21.8, 0.0), 3.8, 3.2, M4, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 21.2, 0.0), 3.8, 1.0, M2, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 23.0, 0.0), (2.7, 2.0, 2.7), M3, 8)


def _sculpt_crested_forge_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stout faceted emerald-bronze armored shield-flask belted in gold with embossed ward crest."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.4, 0.0), 5.6, 6.2, M2, 1, flat_caps=True)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (9.2, 8.2, 8.2), M1, 2, n_sides=6)
    sc.add_beveled_box((0.0, 11.4, 0.0), (14.4, 10.4, 9.6), 1.4, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 7.6, 0.0), 7.8, 0.95, M2, 4, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.add_ring_torus((0.0, 15.8, 0.0), 6.4, 0.95, M2, 5, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    # Front golden shield plaque + glowing emerald ward crystal
    sc.add_beveled_box((0.0, 11.6, 5.2), (6.2, 6.8, 1.8), 0.65, M2, 6)
    sc.add_faceted_gem((0.0, 11.8, 6.6), (2.8, 3.5, 1.6), M3, 7, n_sides=6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.4, 0.0), 3.3, 2.6, M4, 8, flat_caps=True)
    sc.add_ring_torus((0.0, 20.4, 0.0), 3.2, 0.85, M2, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (3.1, 2.5, 3.1), M2, 10, n_sides=6)


def _sculpt_sunburst_perfume_flacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ornate solar-gold sunburst crystal flacon with 8 radiating sun rays & glowing violet-amber essence."""
    # Stepped ivory-gold perfume bottle base
    sc.add_beveled_box((0.0, 3.6, 0.0), (10.4, 3.0, 6.2), 0.7, M4, 1)
    # Flat-faceted circular sun-flacon glass chamber filled with luminous essence
    sc.sculpt_ellipsoid((0.0, 12.2, 0.0), (7.6, 7.6, 4.4), M3, 2)
    sc.add_ring_torus((0.0, 12.2, 0.0), 7.8, 1.45, M2, 3, n_seg=20, n_sides=8)
    # 8 crisp golden sunburst rays radiating symmetrically around the flacon rim
    for ri in range(8):
        ra = ri * math.tau / 8.0
        if abs(math.cos(ra)) < 0.15 and math.sin(ra) > 0.8:
            continue  # Leave room for bottle neck at top
        sc.add_crystal_prism(
            (math.cos(ra) * 7.6, 12.2 + math.sin(ra) * 7.6, 0.0),
            (math.cos(ra), math.sin(ra), 0.0),
            3.6 if ri % 2 == 0 else 2.6, 1.2, M2, 4 + ri, n_sides=4,
        )
    # Narrow gilded neck & radiant ivory-gold sunburst diamond stopper
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 22.2, 0.0), 2.5, 2.1, M1, 12, flat_caps=True)
    sc.add_faceted_gem((0.0, 24.4, 0.0), (3.6, 3.0, 2.8), M2, 13, n_sides=8)
    sc.add_faceted_gem((0.0, 12.2, 4.4), (3.2, 3.2, 1.8), M3, 14, n_sides=8)


def _sculpt_crucible_keg_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Chunky riveted iron-gold dwarven forge keg-flask banded in brass hoops with glowing molten bung."""
    # Stout barrel-bellied iron-steel keg body
    sc.sculpt_capsule((0.0, 3.4, 0.0), (0.0, 18.2, 0.0), 6.2, 6.2, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 10.8, 0.0), (8.2, 7.6, 8.0), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # 3 heavy gleaming golden barrel reinforcement hoops
    for ry, rr in ((5.8, 7.4), (10.8, 8.4), (15.8, 7.4)):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Side brass pouring spigot & glowing molten honey-gold top stopper
    sc.sculpt_capsule((7.2, 10.8, 0.0), (10.6, 10.8, 0.0), 1.6, 1.3, M2, 4, flat_caps=True)
    sc.add_faceted_gem((0.0, 10.8, 8.0), (2.8, 2.8, 1.8), M3, 5, n_sides=6)
    sc.sculpt_capsule((0.0, 18.0, 0.0), (0.0, 21.4, 0.0), 3.6, 3.0, M4, 6, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 22.6, 0.0), (3.2, 2.4, 3.2), M3, 7)


def _sculpt_volcanic_tripod_brazier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Placeable Magma-Forge Tripod Brazier on 3 arched bronze-copper legs with roaring lava flames."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.0, 2.2, math.sin(la) * 7.0), (0.0, 9.6, 0.0), 1.7, 1.9, M1, 1)
    sc.sculpt_capsule((0.0, 8.8, 0.0), (0.0, 14.2, 0.0), 4.8, 8.4, M4, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.4, 0.0), 8.4, 1.3, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Roaring triple volcanic flame crystal spire rising out of the brazier bowl
    sc.add_crystal_prism((0.0, 13.4, 0.0), (0.0, 1.0, 0.0), 11.6, 4.4, M3, 4, n_sides=6)
    for sx in (-3.4, 3.4):
        sc.add_crystal_prism((sx, 13.6, 0.4), (sx * 0.14, 0.96, 0.05), 7.8, 2.3, M3, 5, n_sides=6)
    sc.add_ring_torus((0.0, 19.6, 0.0), 6.4, 1.0, M2, 6, rot_mat=rot_x(78.0), n_seg=18, n_sides=6)


def _sculpt_phoenix_sun_lantern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Placeable E10 Solenne Phoenix Winged Sanctuary Beacon in ivory-ash, solar-gold & crimson flame."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (13.0, 3.4, 13.0), 0.85, M1, 1)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 18.2, 0.0), 2.9, 1.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 11.4, 0.0), 3.8, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-1.0, 1.0):
        pts = [(sx * 2.2, 15.6, 0.0), (sx * 7.6, 20.2, 0.0), (sx * 8.8, 25.2, 0.0)]
        sc.add_spline_tube(pts, [1.85, 1.7, 0.9], [1.25, 1.1, 0.6], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        pts2 = [(sx * 2.0, 13.4, -0.4), (sx * 6.6, 16.4, -0.4), (sx * 7.4, 20.8, -0.4)]
        sc.add_spline_tube(pts2, [1.45, 1.35, 0.75], [1.05, 0.95, 0.55], M4, 5, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=6)
    sc.add_faceted_gem((0.0, 21.8, 0.0), (4.0, 4.6, 4.0), M3, 6, n_sides=8)


def _sculpt_hellfire_cresset_lamp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Placeable Hexagonal Crimson-Bronze & Brass Hellfire Cresset Lantern with pagoda heat-hood."""
    sc.add_crystal_prism((0.0, 6.0, 0.0), (0.0, -1.0, 0.0), 4.2, 2.1, M4, 1, n_sides=6)
    sc.add_beveled_box((0.0, 6.4, 0.0), (13.8, 2.5, 13.8), 0.55, M1, 2)
    sc.add_faceted_gem((0.0, 12.8, 0.0), (4.8, 5.6, 4.8), M3, 3, n_sides=6)
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        rx, rz = math.cos(ra) * 6.8, math.sin(ra) * 6.8
        sc.sculpt_capsule((rx, 7.2, rz), (rx, 17.8, rz), 1.0, 1.0, M2, 4 + ri)
    sc.add_beveled_box((0.0, 18.0, 0.0), (16.6, 2.3, 16.6), 0.55, M1, 8)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.0, 0.0), 6.9, 2.5, M4, 9, flat_caps=True)
    sc.add_ring_torus((0.0, 23.8, 0.0), 2.5, 0.9, M2, 10, n_seg=14, n_sides=6)


def _sculpt_hellfire_foundry_anvil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Placeable Horned Blacksmith Foundry Anvil in bright bronze-gold & terracotta with glowing magma bar."""
    rm = rot_y(14.0)
    # Stepped terracotta-crimson foundry anvil block plinth
    sc.add_beveled_box((0.0, 3.6, 0.0), (17.6, 3.6, 11.4), 0.8, M4, 1, rot_mat=rm)
    # Heavy sculpted anvil waist pedestal with blazing molten rune band
    sc.add_beveled_box((0.0, 8.4, 0.0), (11.2, 6.6, 8.2), 1.0, M1, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-4.8, 8.4, 4.3), (4.8, 8.4, 4.3), 1.25, 1.25, M3, 3)
    # Broad flat forged bronze-gold anvil table face + squared right heel
    sc.add_beveled_box((1.4, 14.2, 0.0), (14.4, 5.2, 9.6), 0.9, M1, 4, rot_mat=rm)
    sc.add_beveled_box((7.8, 15.0, 0.0), (4.8, 3.6, 8.4), 0.65, M2, 5, rot_mat=rm)
    # Sweeping tapered conical blacksmith anvil horn jutting boldly to the left (-X)!
    sc.sculpt_capsule((-4.2, 14.8, 0.0), (-11.6, 16.4, 0.0), 3.3, 1.05, M2, 6, flat_caps=False)
    # Glowing red-hot molten magma ingot resting atop the anvil face!
    sc.add_beveled_box((0.6, 18.0, 0.0), (7.6, 2.6, 4.2), 0.5, M3, 7, rot_mat=rm)


def _sculpt_magma_crucible_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Placeable Tilting Copper-Bronze Magma Crucible Furnace suspended in crimson trunnions over hearth."""
    # Stepped forged hearth base + glowing volcanic ember bed underneath
    sc.add_beveled_box((0.0, 3.4, 0.0), (18.8, 3.2, 12.6), 0.75, M4, 1)
    sc.sculpt_ellipsoid((0.0, 5.4, 0.0), (6.4, 2.2, 5.4), M3, 2)
    # Twin sturdy crimson-bronze trunnion stanchions flanking the crucible pot
    for idx, sx in enumerate((-7.8, 7.8)):
        sc.add_beveled_box((sx, 11.0, 0.0), (3.2, 12.6, 6.2), 0.65, M4, 3 + idx, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx, 15.6, 0.0), 3.0, 0.85, M2, 5, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Deep ribbed copper-bronze melting crucible cauldron brimming with molten lava!
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 17.8, 0.0), 5.6, 7.2, M1, 6, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 17.8, 0.0), 7.2, 1.2, M2, 7, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 18.2, 0.0), (6.2, 2.8, 6.2), M3, 8)
    sc.add_crystal_prism((0.0, 18.6, 0.0), (0.0, 1.0, 0.0), 6.0, 2.5, M3, 9, n_sides=6)


def _sculpt_magma_bastion_wall(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Placeable S17 Pyroth Volcanic-Bronze Bastion Wall with twin brazier towers & magma force bars."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (19.0, 3.6, 9.0), 0.8, M1, 1)
    for idx, sx in enumerate((-7.2, 7.2)):
        sc.add_beveled_box((sx, 12.6, 0.0), (4.5, 15.6, 6.8), 0.75, M1, 2 + idx, relief=RELIEF_SCALES)
        sc.add_ring_torus((sx, 20.0, 0.0), 2.8, 0.85, M2, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx, 19.8, 0.0), (0.0, 1.0, 0.0), 5.8, 2.1, M3, 5 + idx, n_sides=6)
    for ry in (8.6, 12.8, 17.0):
        sc.sculpt_capsule((-5.2, ry, 0.0), (5.2, ry, 0.0), 1.4, 1.4, M3, 7)
    sc.add_faceted_gem((0.0, 12.8, 1.5), (3.5, 4.5, 1.9), M4, 8, n_sides=6)


def _sculpt_pyroth_crucible_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S17 Summon: Ritual Volcanic-Bronze Hydra Magma Crucible framed by 3 flaring hydra heads."""
    # Three bold clawed volcanic-bronze tripod legs
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 7.8, 2.0, math.sin(la) * 6.8), (math.cos(la) * 3.2, 7.4, math.sin(la) * 3.0), 1.85, 2.05, M4, 1)
    # Chunky scaled bronze-crimson cauldron belly belted in solar-gold
    sc.sculpt_ellipsoid((0.0, 10.2, 0.0), (7.6, 5.4, 7.2), M1, 2, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 13.8, 0.0), 7.2, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Twin bold left & right bronze-gold hydra necks flaring dramatically outward + rear central hydra neck!
    for sx, pid in ((-1.0, 4), (1.0, 5)):
        neck = [(sx * 6.2, 13.6, 0.4), (sx * 10.6, 17.8, 0.8), (sx * 9.4, 22.8, 1.2)]
        sc.add_spline_tube(neck, [1.9, 1.7, 1.5], [1.65, 1.5, 1.3], M1, pid, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
        sc.sculpt_ellipsoid((sx * 10.4, 23.0, 1.6), (2.4, 1.7, 1.9), M2, pid + 2)
        sc.add_faceted_gem((sx * 11.4, 23.4, 2.4), (1.1, 1.1, 1.0), M3, pid + 4, n_sides=4)
    mid_neck = [(0.0, 13.8, -4.6), (0.0, 19.6, -5.6), (0.0, 24.8, -3.0)]
    sc.add_spline_tube(mid_neck, [2.0, 1.75, 1.55], [1.7, 1.5, 1.35], M4, 10, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 25.2, -1.8), (2.5, 1.8, 2.2), M2, 11)
    # Blazing roaring molten-orange lava flame core bursting out of the crucible center!
    sc.add_faceted_gem((0.0, 16.0, 0.4), (4.6, 5.2, 4.4), M3, 12, n_sides=6)
    sc.add_crystal_prism((0.0, 16.4, 0.4), (0.0, 1.0, 0.0), 7.8, 2.8, M3, 13, n_sides=6)


def _sculpt_solenne_ash_urn_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E10 Summon: Ceremonial Ivory-Ash & Solar-Gold Phoenix Ash Urn with soaring flame wing handles."""
    # Stepped gilded pedestal foot & graceful amphora urn body
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 5.0, 0.0), 5.8, 3.8, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (6.6, 7.2, 6.4), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 11.4, 0.0), 6.9, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 17.6, 0.0), 4.6, 1.1, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 17.4, 0.0), (0.0, 20.6, 0.0), 3.8, 4.4, M1, 5, flat_caps=True)
    # Twin grand sweeping crimson-flame & solar-gold phoenix wing handles!
    for sx in (-1.0, 1.0):
        w1 = [(sx * 6.0, 11.0, 0.0), (sx * 10.8, 16.2, 0.0), (sx * 9.8, 23.2, 0.0)]
        sc.add_spline_tube(w1, [1.8, 1.7, 0.85], [1.2, 1.05, 0.55], M4, 6, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w2 = [(sx * 5.8, 9.0, -0.4), (sx * 9.6, 12.6, -0.4), (sx * 9.0, 17.2, -0.4)]
        sc.add_spline_tube(w2, [1.4, 1.3, 0.7], [1.0, 0.9, 0.5], M2, 7, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=6)
    # Radiant golden-amber phoenix rebirth flame erupting from the urn mouth + front ember emblem
    sc.add_crystal_prism((0.0, 19.6, 0.0), (0.0, 1.0, 0.0), 7.8, 3.2, M3, 8, n_sides=6)
    sc.add_faceted_gem((0.0, 11.6, 6.2), (2.8, 3.6, 1.8), M3, 9, n_sides=8)


def _sculpt_pyroth_hydra_fang(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S17 Relic: Sweeping Curved Volcanic-Bronze Hydra Fang with fiery-red root socket & magma channel."""
    sc.sculpt_ellipsoid((-4.2, 5.4, 0.0), (4.7, 4.1, 4.1), M2, 1, relief=RELIEF_SCALES)
    sc.add_ring_torus((-3.6, 7.6, 0.0), 4.6, 1.2, M4, 2, rot_mat=rot_z(-16.0) @ rot_x(90.0), n_seg=18, n_sides=6)
    fang_pts = [(-3.6, 7.2, 0.0), (-2.8, 14.2, 0.0), (1.0, 20.4, 0.0), (7.6, 24.4, 0.0)]
    sc.add_spline_tube(fang_pts, [4.1, 3.6, 2.5, 0.7], [3.5, 2.9, 2.0, 0.6], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=10)
    # Blazing molten-orange magma venom channel along the outer fang spine
    rune_pts = [(-2.0, 9.6, 2.5), (-1.0, 14.8, 2.3), (2.2, 19.6, 1.7), (6.2, 23.0, 0.9)]
    sc.add_spline_tube(rune_pts, [1.25, 1.35, 1.05, 0.5], [1.0, 1.05, 0.85, 0.45], M3, 4, n_rings=14, n_sides=8)
    # Twin serrated magma-gold dorsal barbs jutting near the root
    sc.add_crystal_prism((-6.2, 9.8, 0.4), (-0.75, 0.66, 0.0), 5.0, 1.55, M4, 5, n_sides=4)
    sc.add_crystal_prism((-5.4, 14.2, 0.2), (-0.82, 0.56, 0.0), 4.2, 1.35, M4, 6, n_sides=4)
    sc.add_faceted_gem((-3.6, 6.2, 3.7), (2.3, 2.7, 1.7), M3, 7, n_sides=6)


def _sculpt_pyroth_magma_heart(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S17 Relic: Pulsing Faceted Molten-Orange Hydra Heart clutched in Volcanic-Bronze Rib Talons."""
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 5.6, 0.0), 5.3, 6.5, M4, 1, flat_caps=True)
    sc.add_faceted_gem((0.0, 14.2, 0.0), (5.9, 7.7, 5.5), M3, 2, n_sides=8)
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ra), math.sin(ra)
        pts = [
            (cx * 5.2, 5.6, cz * 5.2),
            (cx * 8.8, 13.6, cz * 8.8),
            (cx * 4.8, 21.8, cz * 4.8),
        ]
        sc.add_spline_tube(pts, [1.6, 1.5, 0.9], [1.35, 1.25, 0.8], M1, 3 + ri, relief=RELIEF_SCALES, n_rings=12, n_sides=6)
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.9, 1.05, M2, 7, rot_mat=rot_x(46.0) @ rot_z(24.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.9, 1.05, M2, 8, rot_mat=rot_x(46.0) @ rot_z(-24.0), n_seg=20, n_sides=6)


def _sculpt_pyroth_hydra_crown(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S17 Relic: Fierce Volcanic-Bronze & Magma-Gold Hydra Sovereign Crown with 5 curved horn spires."""
    sc.add_ring_torus((0.0, 8.2, 0.0), 8.3, 2.25, M1, 1, rot_mat=rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 11.0, 0.0), 8.5, 1.3, M4, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=6)
    # 5 towering magma-gold & bronze hydra horn tines fanning boldly upward
    for ti in range(5):
        ang = (ti - 2) * 0.56
        tx, tz = math.sin(ang) * 8.1, math.cos(ang) * 8.1
        h = 12.2 if ti == 2 else (9.0 if abs(ti - 2) == 1 else 6.8)
        sc.add_crystal_prism(
            (tx, 11.0, tz),
            (math.sin(ang) * 0.26, 1.0, math.cos(ang) * 0.16),
            h, 2.1 if ti == 2 else 1.6,
            M2 if ti != 2 else M1, 3 + ti, n_sides=4,
        )
    sc.add_faceted_gem((0.0, 14.8, 8.5), (3.9, 4.9, 2.7), M3, 8, n_sides=6)
    for sx in (-4.6, 4.6):
        sc.add_faceted_gem((sx, 11.4, 6.9), (2.0, 2.4, 1.7), M3, 9, n_sides=6)


def _sculpt_pyroth_basalt_codex(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S17 Relic: Bound Ancient Volcanic-Bronze Basalt Codex Grimoire with gold clasps & hydra flame."""
    rm = rot_y(-20.0) @ rot_x(8.0)
    # Recessed gilded ivory-gold page block peeking visibly on the right/top/bottom edges!
    sc.add_beveled_box((1.0, 12.8, 0.0), (14.4, 16.4, 4.2), 0.45, M2, 1, rot_mat=rm)
    # Thick armored volcanic-bronze front & back codex covers framing the pages
    sc.add_beveled_box((0.0, 12.8, 2.2), (15.4, 17.8, 1.4), 0.55, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 12.8, -2.2), (15.4, 17.8, 1.4), 0.55, M1, 3, rot_mat=rm)
    # Heavy ribbed fiery-red spine along the left edge (-X)
    sc.sculpt_capsule((-7.6, 4.2, 0.0), (-7.6, 21.4, 0.0), 3.0, 3.0, M4, 4, flat_caps=True)
    for sy in (6.8, 12.8, 18.8):
        sc.add_ring_torus((-7.6, sy, 0.0), 3.3, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Twin armored solar-gold latch clasps locking the right page edge
    for cy in (8.6, 17.0):
        sc.add_beveled_box((7.2, cy, 1.2), (3.2, 2.2, 3.6), 0.4, M2, 6, rot_mat=rm)
    # Embossed blazing triple-flame hydra sigil crystal on the front cover
    sc.add_crystal_prism((0.4, 9.0, 3.2), (0.0, 1.0, 0.0), 8.2, 2.4, M3, 7, n_sides=6)
    for sx in (-3.0, 3.0):
        sc.add_crystal_prism((0.4 + sx, 9.6, 3.1), (sx * 0.14, 0.96, 0.0), 5.6, 1.55, M3, 8, n_sides=4)
    sc.add_faceted_gem((0.4, 11.4, 3.6), (2.8, 3.2, 1.6), M3, 9, n_sides=6)


def _sculpt_solenne_phoenix_crest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E10 Relic: Solar-Gold, Crimson-Flame & Ivory-Ash Phoenix Crown Crest with amber starburst."""
    # Sweeping solar-gold royal brow arch
    brow = [(-7.4, 8.0, -1.6), (-4.6, 9.8, 3.2), (0.0, 12.2, 5.0), (4.6, 9.8, 3.2), (7.4, 8.0, -1.6)]
    sc.add_spline_tube(brow, [1.85, 2.15, 2.6, 2.15, 1.85], [1.45, 1.65, 1.85, 1.65, 1.45], M1, 1, n_rings=18, n_sides=8)
    # Twin grand ascending ivory-ash & crimson-flame phoenix crest plumes flaring dramatically upward
    for sx in (-1.0, 1.0):
        p_hi = [(sx * 5.0, 10.6, 1.8), (sx * 9.8, 16.6, 0.4), (sx * 10.8, 24.0, -1.0)]
        sc.add_spline_tube(p_hi, [2.25, 2.15, 0.95], [1.35, 1.2, 0.6], M2, 2, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        p_mid = [(sx * 5.4, 9.6, 1.4), (sx * 9.6, 13.6, 0.0), (sx * 10.4, 19.0, -1.2)]
        sc.add_spline_tube(p_mid, [1.85, 1.7, 0.8], [1.15, 1.05, 0.55], M4, 3, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=6)
        p_lo = [(sx * 5.8, 8.4, 0.8), (sx * 8.8, 10.8, -0.4), (sx * 9.0, 14.2, -1.2)]
        sc.add_spline_tube(p_lo, [1.55, 1.4, 0.7], [1.0, 0.9, 0.5], M1, 4, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=6)
    # Central tall solar-gold sun-peak & blazing radiant amber phoenix jewel
    sc.add_crystal_prism((0.0, 12.4, 4.6), (0.0, 1.0, 0.05), 9.2, 2.3, M1, 5, n_sides=4)
    sc.add_faceted_gem((0.0, 13.8, 5.9), (3.5, 4.5, 2.3), M3, 6, n_sides=8)


def _sculpt_solenne_cinder_aegis(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E10 Relic: Distinct Sun-Winged CIRCULAR Phoenix Crest Aegis (NOT a kite shield!)."""
    # Bold perfectly CIRCULAR crimson-flame sun-disc core + ivory-ash inner sun-plate
    sc.sculpt_ellipsoid((0.0, 12.6, 0.0), (8.6, 8.6, 2.7), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 12.6, 1.5), (5.8, 5.8, 1.8), M4, 2)
    # Gleaming circular solar-gold sun-ring locking around the round disc perimeter
    sc.add_ring_torus((0.0, 12.6, 0.6), 8.8, 1.6, M2, 3, n_seg=24, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # 8 radiating golden sunburst spikes jutting symmetrically around the circular crest!
    for ri in range(8):
        ra = ri * math.tau / 8.0
        sc.add_crystal_prism(
            (math.cos(ra) * 8.6, 12.6 + math.sin(ra) * 8.6, 0.4),
            (math.cos(ra), math.sin(ra), 0.0),
            3.2 if ri % 2 == 0 else 2.4, 1.25, M2, 4 + ri, n_sides=4,
        )
    # Twin heroic soaring solar-gold phoenix wings sweeping proudly up & out from the upper circle!
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 6.4, 17.4, 0.4), (sx * 11.4, 21.8, 0.0), (sx * 10.6, 26.8, -0.4)]
        sc.add_spline_tube(w_hi, [2.15, 1.95, 0.88], [1.3, 1.15, 0.6], M2, 12, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w_lo = [(sx * 7.8, 14.4, 0.2), (sx * 11.8, 17.4, -0.2), (sx * 11.4, 21.2, -0.6)]
        sc.add_spline_tube(w_lo, [1.7, 1.55, 0.72], [1.1, 1.0, 0.55], M4, 13, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=6)
    # Radiant golden-amber phoenix sunburst emblem embossed dead-center on the circular disc!
    for si in range(4):
        sa = si * math.pi * 0.25
        dx, dy = math.cos(sa) * 5.2, math.sin(sa) * 5.2
        sc.sculpt_capsule((-dx, 12.6 - dy, 3.0), (dx, 12.6 + dy, 3.0), 0.95, 0.95, M3, 14 + si)
    sc.add_faceted_gem((0.0, 12.6, 3.7), (3.4, 3.4, 2.1), M3, 18, n_sides=8)


def _sculpt_solenne_tail_feather(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E10 Relic: Lush Cohesive Sweeping Phoenix Tail-Feather Plume crowned with radiant burning eye-spot."""
    # Ornate solar-gold & ivory clasp cuff gripping the sweeping tail plume base
    sc.sculpt_capsule((-4.6, 2.6, 0.0), (-2.2, 7.6, 0.0), 3.0, 3.8, M1, 1, flat_caps=True)
    sc.add_ring_torus((-2.8, 6.8, 0.0), 4.0, 1.15, M1, 2, rot_mat=rot_z(-28.0) @ rot_x(90.0), n_seg=16, n_sides=6)
    # Three tightly overlapping, cohesive sweeping crimson-flame & ivory-ash tail plumes (ZERO gap!)
    plumes = [
        ([(-2.8, 6.8, 0.5), (-2.6, 15.0, 0.7), (-0.8, 22.8, 0.5)], 3.8, M2),
        ([(-1.8, 7.2, 0.0), (0.8, 16.0, 0.2), (4.2, 24.8, 0.0)], 4.8, M4),
        ([(-0.8, 6.8, -0.5), (3.8, 13.8, -0.4), (7.6, 20.6, -0.5)], 3.9, M2),
    ]
    for idx, (pts, w, mid) in enumerate(plumes):
        sc.add_spline_tube(pts, [w * 0.75, w, w * 0.52], [1.45, 1.35, 0.72], mid, 3 + idx, relief=RELIEF_FEATHER_BARBS, n_rings=16, n_sides=10)
    # Prominent blazing golden-amber phoenix ocellus (burning eye-spot) crowning the broad plume fan!
    sc.add_ring_torus((3.2, 21.6, 1.4), 3.6, 1.0, M1, 6, n_seg=18, n_sides=6)
    sc.add_faceted_gem((3.2, 21.6, 2.0), (3.0, 3.6, 2.0), M3, 7, n_sides=8)
    sc.add_faceted_gem((-2.6, 6.2, 3.2), (2.3, 2.7, 1.6), M3, 8, n_sides=6)


def _sculpt_solenne_ember_seal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E10 Relic: 12-Ray Solar-Gold Starburst Ember Seal Medallion with Ivory Ring & Crimson Ribbons."""
    # Twin flowing crimson-flame ceremonial wax ribbons trailing beneath the seal
    for sx in (-1.0, 1.0):
        rib = [(sx * 2.6, 7.8, -0.4), (sx * 4.5, 4.6, -0.4), (sx * 5.8, 2.0, -0.4)]
        sc.add_spline_tube(rib, [1.55, 1.45, 1.15], [0.95, 0.9, 0.72], M4, 1, n_rings=8, n_sides=6)
    # Outer solar-gold medallion ring + ivory-ash inner engraved rune plate
    sc.add_ring_torus((0.0, 14.6, 0.0), 8.6, 1.9, M1, 2, n_seg=12, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.6, 0.8), 6.4, 1.15, M2, 3, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.6, -0.4), (6.4, 6.4, 2.3), M2, 4)
    # 8 cardinal & diagonal golden sunburst finials around the seal perimeter
    for ci in range(8):
        ca = ci * math.tau / 8.0
        sc.add_faceted_gem((math.cos(ca) * 9.8, 14.6 + math.sin(ca) * 9.8, 0.0), (1.8, 1.8, 1.5), M1, 5 + ci, n_sides=4)
    # Blazing radiant amber phoenix-sun diamond crystal & horizontal solar bar on front
    sc.add_faceted_gem((0.0, 14.6, 2.7), (3.9, 4.7, 2.3), M3, 13, n_sides=8)
    sc.sculpt_capsule((-4.6, 14.6, 2.8), (4.6, 14.6, 2.8), 0.85, 0.85, M3, 14)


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
# 64 UNIQUE BATCH 04 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 MAGMA-FORGE MATERIALS, COMPONENTS & BLUEPRINTS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 04 MATERIALS (craftable from base gamedata)
    # --------------------------------------------------------------------------
    {
        "id": "mat_magma_ingot",
        "name": "Thỏi Hợp Kim Dung Nham",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.52, 0.18],
        "desc": "Thỏi đồng đỏ pha vàng nóng chảy rèn trong lửa núi lửa — Hợp kim nền tảng chế tạo vũ khí dung nham, giáp rèn và tháp pháo địa ngục.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            params={"form": "ingot"}, emissive={3: EMI_MOLTEN_ORANGE}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_cinder_core",
        "name": "Lõi Tro Lửa Nung Chảy",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.60, 0.18],
        "desc": "Tinh thể tro lửa đa diện khóa trong lồng đồng-vàng giữ nhiệt độ rực cháy vĩnh cửu cấp năng lượng cho lò luyện và pháp khí hỏa lực.",
        "sculpt": _fn_sculpt(
            _sculpt_cinder_core_cage, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_thermal_valve",
        "name": "Van Điều Áp Nhiệt Dung Nham",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.54, 0.20],
        "desc": "Van đồng thau đỏ gắn bánh lái sáu chấu điều tiết dòng dung nham áp suất cao cho bình nhiên liệu, xi-lanh và lò nung địa ngục.",
        "sculpt": _fn_sculpt(
            _sculpt_thermal_pressure_valve, {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_AMBER_GLOW}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_obsidian_plate",
        "name": "Tấm Giáp Đá Đen Khảm Dung Nham",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.22],
        "desc": "Tấm thép xám than tán đinh vàng rực khảm mạch dung nham chịu nhiệt cực đại — Cốt lõi cho giáp nặng, vách chắn và đe rèn.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "granite_slate", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            params={"comp": "plate"}, emissive={3: EMI_MOLTEN_GOLD}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_pyro_capacitor",
        "name": "Tụ Điện Hỏa Nhiệt Dung Nham",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.48, 0.16],
        "desc": "Lõi tụ điện tích trữ xung nhiệt núi lửa rực cam cung cấp dòng công suất bùng nổ cho cuộn gia nhiệt, buồng ép và pháo hỏa lực.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            params={"comp": "reactor"}, emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-22.0, pitch=15.0,
        ),
    },
    {
        "id": "mat_furnace_lens",
        "name": "Thấu Kính Quang Nhiệt Lò Rèn",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.66, 0.24],
        "desc": "Thấu kính hổ phách đa diện bọc vành đồng đỏ mạ vàng hội tụ tia bức xạ nhiệt thành luồng hỏa quang thiêu đốt chuẩn xác.",
        "sculpt": _fn_sculpt(
            _sculpt_furnace_optical_lens, {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_SOLAR_AMBER}, yaw=-16.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_hellfire_servo",
        "name": "Bộ Truyền Động Địa Ngục Hỏa",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.42, 0.22],
        "desc": "Cơ cấu truyền động thủy lực vỏ đồng đỏ chịu lửa truyền mô-men xoắn mạnh mẽ cho cánh quạt thổi bễ, lò xo nhiệt và tháp pháo.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            params={"comp": "servo"}, emissive={3: EMI_MAGMA_RED}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_volcanic_circuit",
        "name": "Vi Mạch Địa Nhiệt Cấp IV",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.58, 0.18],
        "desc": "Bo mạch siêu nhiệt Cấp IV khắc đường dẫn hổ phách-đỏ rực điều phối hệ thống tự hành cho máy chế tạo, vòng hồi chuyển và toàn ảnh.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            params={"comp": "circuit"}, emissive={3: EMI_AMBER_GLOW}, yaw=-24.0, pitch=16.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS-DROP MATERIALS (S17 Pyroth & E10 Solenne — wired into optional recipes!)
    {
        "id": "mat_hydra_magma_scale",
        "name": "Vảy Dung Nham Cự Xà Pyroth",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.48, 0.18],
        "desc": "Lớp vảy đồng núi lửa nứt mạch dung nham rớt từ Cự Xà Đa Đầu Dung Nham Pyroth (S17) — Rèn vách thành vảy và bình hộ thuẫn.",
        "sculpt": _fn_sculpt(
            _sculpt_hydra_magma_scale, {1: "bronze", 2: "crimson_metal", 3: "flame_core", 4: "solar_gold"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_basalt_ember_ore",
        "name": "Quặng Bazan Dung Nham Nóng Chảy",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.54, 0.16],
        "desc": "Khối quặng đồng-sắt núi lửa rực mạch dung nham cam rớt từ Cự Xà Đa Đầu Dung Nham Pyroth (S17) — Đúc lò cao bazan và thuốc cuồng nộ.",
        "sculpt": _fn_sculpt(
            _sculpt_basalt_ember_ore, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "terracotta_brick"},
            emissive={3: EMI_MOLTEN_ORANGE}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_phoenix_cinder_plume",
        "name": "Lông Vũ Tro Lửa Phượng Hoàng",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.72, 0.24],
        "desc": "Chiếc lông vũ vàng thái dương pha đỏ lửa và tro ngà rớt từ Phượng Hoàng Tro Tàn Solenne (E10) — Chế đèn lồng và chén tinh chất.",
        "sculpt": _fn_sculpt(
            _sculpt_phoenix_cinder_plume, {1: "solar_gold", 2: "crimson_metal", 3: "flame_core", 4: "paladin_ivory"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_solar_ash_crystal",
        "name": "Tinh Thể Tro Thái Dương Solenne",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.78, 0.30],
        "desc": "Cụm pha lê tro ngà viền vàng rực ánh mặt trời rớt từ Phượng Hoàng Tro Tàn Solenne (E10) — Chế máy địa nhiệt và tinh dầu tụ quang.",
        "sculpt": _fn_sculpt(
            _sculpt_solar_ash_crystal, {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
            emissive={3: EMI_SOLAR_AMBER}, yaw=18.0, pitch=14.0,
        ),
    },

    #    #13..#28 = 16 ADDITIONAL CRAFTABLE MAGMA/HELLFIRE MATERIALS (0 dead-ends!)
    {
        "id": "mat_magma_fuel_cell",
        "name": "Bình Nhiên Liệu Dung Nham Nén",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.50, 0.16],
        "desc": "Bình đồng đỏ chịu áp nén dung nham lỏng nhiệt độ cao cấp nhiên liệu cho két tản nhiệt, vạc luyện kim và huyết thanh nhiệt dung.",
        "sculpt": _fn_sculpt(
            _sculpt_magma_fuel_canister, {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_pyro_heating_coil",
        "name": "Cuộn Gia Nhiệt Hỏa Lò",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.56, 0.18],
        "desc": "Cuộn ống xoắn vàng-đồng truyền nhiệt cảm ứng siêu tốc cho buồng ép dung nham, đài lửa ba chân và vạc triệu hồi Pyroth.",
        "sculpt": _fn_sculpt(
            _sculpt_pyro_heating_coil, {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "copper"},
            emissive={3: EMI_MOLTEN_ORANGE}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_forge_hydraulic_piston",
        "name": "Xi-Lanh Thủy Lực Lò Rèn",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.52, 0.18],
        "desc": "Xi-lanh hợp kim đồng tạo lực dập cực đại bằng áp suất khí nóng phục vụ cánh quạt thổi bễ, đe rèn địa ngục và ống tiêm ép xung.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            params={"comp": "piston"}, emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_solar_crucible_core",
        "name": "Lõi Chén Nung Thái Dương",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.74, 0.24],
        "desc": "Chén vàng đỏ hội tụ tinh thể thái dương rực cháy cung cấp quang năng cho trụ đèn bazan, dược tề cao cấp và bình tro Solenne.",
        "sculpt": _fn_sculpt(
            _sculpt_solar_crucible_core, {1: "crimson_metal", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_magma_blower_turbine",
        "name": "Cánh Quạt Thổi Bễ Dung Nham",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.54, 0.18],
        "desc": "Cánh quạt sáu lá bằng đồng rèn quay siêu tốc thổi bùng luồng khí nóng cho bàn kỹ sư dung nham và ống tiêm siêu tốc nhiệt áp.",
        "sculpt": _fn_sculpt(
            _sculpt_magma_blower_turbine, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_AMBER_GLOW}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_thermal_heat_sink",
        "name": "Két Tản Nhiệt Địa Ngục",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.50, 0.16],
        "desc": "Khối lá đồng tản nhiệt xuyên ba ống dẫn dung nham giúp cân bằng nhiệt lượng cho vạc luyện kim và bình nạp mana nhiệt quang.",
        "sculpt": _fn_sculpt(
            _sculpt_thermal_heat_sink, {1: "copper", 2: "brass", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_volcanic_sulfur_bowl",
        "name": "Chén Lưu Huỳnh Nhiệt Hạch",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.76, 0.24],
        "desc": "Chén đồng nung đầy tinh thể lưu huỳnh vàng rực tạo nền dung môi tinh luyện cho mọi loại bình thuốc hồi phục địa nhiệt.",
        "sculpt": _fn_sculpt(
            _sculpt_volcanic_sulfur_bowl, {1: "terracotta_brick", 2: "brass", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_SOLAR_AMBER}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cinder_filament_spool",
        "name": "Cuộn Dây Đốt Tro Lửa",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.62, 0.22],
        "desc": "Cuộn dây đốt nóng sáng quấn trên trục gốm ngà viền đồng dẫn quang nhiệt cho bảng toàn ảnh, đèn phượng hoàng và bình tro Solenne.",
        "sculpt": _fn_sculpt(
            _sculpt_cinder_filament_spool, {1: "paladin_ivory", 2: "brass", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_MOLTEN_ORANGE}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_lava_pressure_chamber",
        "name": "Buồng Ép Áp Suất Dung Nham",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.48, 0.18],
        "desc": "Cặp xi-lanh ép dung nham cao áp dùng chế tạo ống tiêm huyết tương, bình nén mana địa nhiệt và vạc triệu hồi Cự Xà Pyroth.",
        "sculpt": _fn_sculpt(
            _sculpt_lava_pressure_chamber, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_hellfire_cogwheel",
        "name": "Bánh Răng Hỏa Ngục Tám Chấu",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.44, 0.20],
        "desc": "Bánh răng đồng đỏ tám chấu tôi trong dung nham chịu ma sát cực lớn cho bàn kỹ sư, bản vẽ vạc dung nham và ống tiêm ép xung.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            params={"comp": "gear", "teeth": 8}, emissive={3: EMI_MAGMA_RED}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_pyro_gyro_ring",
        "name": "Vòng Hồi Chuyển Địa Nhiệt",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Vòng hồi chuyển vàng-đồng giữ ổn định xung lực nhiệt cao dùng chế tạo huyết thanh bản năng, bình thợ săn và bình tro Solenne.",
        "sculpt": _fn_sculpt(
            _sculpt_pyro_gyro_ring, {1: "solar_gold", 2: "crimson_metal", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_SOLAR_AMBER}, yaw=18.0, pitch=18.0,
        ),
    },
    {
        "id": "mat_obsidian_bulkhead",
        "name": "Khung Vách Chống Chảy Bazan",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.54, 0.18],
        "desc": "Khung vách đồng-đất nung gia cường gắn cửa sổ tròn dung nham chịu nhiệt nóng chảy dùng dựng trụ tường đá đen, vách Pyroth và bình giáp sắt.",
        "sculpt": _fn_sculpt(
            _sculpt_obsidian_bulkhead, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "terracotta_brick"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_thermal_coil_spring",
        "name": "Lò Xo Nhiệt Hợp Kim Đồng",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.56, 0.20],
        "desc": "Cuộn lò xo hợp kim đồng-vàng đàn hồi bền bỉ giữa lửa đỏ, dùng lắp cuộn đồ án lò rèn địa ngục và bình cuồng nộ Cự Xà.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            params={"comp": "spring"}, emissive={3: EMI_AMBER_GLOW}, yaw=24.0, pitch=15.0,
        ),
    },
    {
        "id": "mat_blueprint_pyroth_crucible",
        "name": "Bản Vẽ Vạc Dung Nham Pyroth",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.52, 0.18],
        "desc": "Bảng vẽ địa nhiệt trải rộng trên trục vàng ghi rõ sơ đồ đúc Vạc Dung Nham Triệu Hồi Pyroth và bàn kỹ sư dung nham.",
        "sculpt": _fn_sculpt(
            _sculpt_thermal_unfurled_tablet, {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_blueprint_hellfire_forge",
        "name": "Cuộn Đồ Án Lò Rèn Địa Ngục",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Ống cuộn đồ án đồng đỏ bịt nắp đồng thau niêm phong ấn lửa chứa thiết kế của Đe Rèn Địa Ngục, Vạc Luyện Kim và Lò Cao Bazan.",
        "sculpt": _fn_sculpt(
            _sculpt_hellfire_scroll_tube, {1: "terracotta_brick", 2: "brass", 3: "flame_core", 4: "solar_gold"},
            emissive={3: EMI_MOLTEN_ORANGE}, yaw=20.0, pitch=16.0, tilt=-30.0,
        ),
    },
    {
        "id": "mat_blueprint_solenne_urn",
        "name": "Bảng Toàn Ảnh Phượng Hoàng Solenne",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.74, 0.28],
        "desc": "Bảng dữ liệu toàn ảnh ngà-vàng tái hiện cổ tự hồi sinh của Bình Tro Phượng Hoàng Solenne và kết cấu Máy Chế Tạo Địa Nhiệt.",
        "sculpt": _fn_sculpt(
            _sculpt_fiery_holo_slate, {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_SOLAR_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, THERMAL STIMPACKS & PHOENIX ELIXIRS (kind: "consumable")
    #    #29..#34 = 6 Heal / Mana / Dual HP+MP Thermal Tonics (heal 140..200, mana 125..180)
    #    #35..#44 = 10 Combat Stimpacks & Elixirs (100% runtime buff parity, 220..280s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_magma_heal_tonic",
        "name": "Bình Huyết Thanh Nhiệt Dung",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 145,
        "glow": [1.0, 0.30, 0.40],
        "desc": "Hồi ngay 145 HP — Huyết thanh lưu huỳnh ấm nóng kích thích tái tạo vết thương tức thời giữa biển lửa địa ngục.",
        "sculpt": _arch_sculpt(
            "potion", {1: "bronze", 2: "solar_gold", 3: "potion_crimson", 4: "glass_ice"},
            params={"shape": "round"}, emissive={3: EMI_CRIMSON}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_magma_med_syringe",
        "name": "Ống Tiêm Huyết Tương Hỏa Lực",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 195,
        "glow": [1.0, 0.34, 0.32],
        "desc": "Hồi ngay 195 HP — Ống tiêm áp suất dung nham bơm huyết tương siêu đặc cứu nguy tức khắc trong giao tranh khốc liệt.",
        "sculpt": _fn_sculpt(
            _sculpt_magma_syringe, {1: "copper", 2: "solar_gold", 3: "crimson_core", 4: "bronze"},
            emissive={3: EMI_CRIMSON}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_thermal_mana_flask",
        "name": "Bình Nạp Mana Nhiệt Quang",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 130,
        "glow": [0.34, 0.72, 1.0],
        "desc": "Hồi ngay 130 MP — Bình pha lê tám mặt viền đồng thau chưng cất tinh chất giải nhiệt giúp nạp lại ma năng lập tức.",
        "sculpt": _fn_sculpt(
            _sculpt_volcanic_carafe, {1: "bronze", 2: "brass", 3: "potion_sapphire", 4: "glass_ice"},
            emissive={3: EMI_BLUE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_pyro_mana_cell",
        "name": "Bình Nén Mana Địa Nhiệt",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 180,
        "glow": [0.34, 0.92, 1.0],
        "desc": "Hồi ngay 180 MP — Bình áp suất vỏ đồng chịu nhiệt nén đầy tinh chất ma năng giải phóng liên hoàn không gián đoạn.",
        "sculpt": _fn_sculpt(
            _sculpt_magma_thermos_flask, {1: "copper", 2: "solar_gold", 3: "cyan_core", 4: "bronze"},
            emissive={3: EMI_CYAN}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_cinder_ampoule",
        "name": "Ống Kép Hồi Phục Hỏa Lò",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 150,
        "mana": 135,
        "glow": [0.96, 0.48, 0.88],
        "desc": "Hồi ngay 150 HP & 135 MP — Ống song buồng vỏ đồng hòa quyện huyết thanh hồng ngọc và tinh chất lam quang thanh lọc.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_thermal_ampoule, {1: "brass", 2: "potion_crimson", 3: "cyan_core", 4: "bronze"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "cons_dual_phoenix_chalice",
        "name": "Chén Thánh Phượng Hoàng Song Năng",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 200,
        "mana": 175,
        "glow": [1.0, 0.78, 0.30],
        "desc": "Hồi ngay 200 HP & 175 MP — Chén thánh hai quai bằng vàng ròng chứa mật lửa hồi sinh khôi phục song toàn sinh lực lẫn ma năng đỉnh cao.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_phoenix_grail, {1: "solar_gold", 2: "crimson_metal", 3: "gold_core", 4: "potion_crimson"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_phoenix_surge",
        "name": "Chén Tinh Chất Phượng Hoàng Thái Dương",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 280.0,
        "heal": 70,
        "glow": [1.0, 0.68, 0.22],
        "desc": "Hồi 70 HP và kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 HP/s trong 280 giây) — Tinh luyện từ Lông Vũ Tro Lửa Phượng Hoàng E10!",
        "sculpt": _fn_sculpt(
            _sculpt_phoenix_chalice_goblet, {1: "solar_gold", 2: "paladin_ivory", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_MOLTEN_ORANGE}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_hydra_fury",
        "name": "Bình Dược Tề Cuồng Nộ Cự Xà",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 250.0,
        "glow": [1.0, 0.38, 0.22],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 250 giây) — Chiết xuất từ Quặng Bazan Dung Nham Pyroth S17!",
        "sculpt": _fn_sculpt(
            _sculpt_horned_magma_jug, {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_MAGMA_RED}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_hellfire_overdrive",
        "name": "Ống Tiêm Ép Xung Lò Địa Ngục",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 240.0,
        "mana": 55,
        "glow": [1.0, 0.78, 0.28],
        "desc": "Hồi 55 MP và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Ô Tháp Pháo trong 240 giây) đẩy hỏa lực cơ khí lên cực đại!",
        "sculpt": _fn_sculpt(
            _sculpt_magma_syringe, {1: "solar_gold", 2: "bronze", 3: "gold_core", 4: "crimson_metal"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_basalt_ward",
        "name": "Bình Hộ Thuẫn Vảy Dung Nham",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 270.0,
        "glow": [0.34, 0.94, 0.60],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 270 giây) — Rèn luyện từ Vảy Dung Nham Pyroth S17!",
        "sculpt": _fn_sculpt(
            _sculpt_crested_forge_flask, {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "bronze"},
            emissive={3: EMI_EMERALD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_solenne_focus",
        "name": "Tinh Dầu Tụ Quang Tro Thái Dương",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 280.0,
        "glow": [0.84, 0.62, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 MP/s và giảm 16% tiêu hao MP trong 280 giây) — Chưng cất từ Tinh Thể Tro Thái Dương E10!",
        "sculpt": _fn_sculpt(
            _sculpt_sunburst_perfume_flacon, {1: "paladin_ivory", 2: "solar_gold", 3: "void_core", 4: "bronze"},
            emissive={3: EMI_VIOLET}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_cinder_haste",
        "name": "Ống Tiêm Siêu Tốc Nhiệt Áp",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 240.0,
        "glow": [0.62, 1.0, 0.34],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 240 giây) nhờ xung đẩy áp suất khí nóng nén cao!",
        "sculpt": _fn_sculpt(
            _sculpt_magma_syringe, {1: "silver", 2: "bronze", 3: "lime_core", 4: "alchemist_olive"},
            emissive={3: EMI_LIME}, yaw=-22.0, pitch=14.0, tilt=-42.0,
        ),
    },
    {
        "id": "cons_elixir_magma_aether_flow",
        "name": "Bình Bầu Dòng Chảy Địa Nhiệt",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 250.0,
        "mana": 65,
        "glow": [0.36, 0.96, 0.96],
        "desc": "Hồi 65 MP và kích hoạt Dòng Chảy Aether (+8 MP/s và giảm 20% tiêu hao MP trong 250 giây) duy trì nguồn ma năng bất tận!",
        "sculpt": _arch_sculpt(
            "potion", {1: "brass", 2: "copper", 3: "cyan_core", 4: "glass_ice"},
            params={"shape": "gourd"}, emissive={3: EMI_CYAN}, yaw=-24.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_ember_instinct",
        "name": "Huyết Thanh Bản Năng Tro Hỏa",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 240.0,
        "glow": [0.96, 0.42, 0.92],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 240 giây) đánh thức phản xạ sắc bén giữa bão tro!",
        "sculpt": _arch_sculpt(
            "potion", {1: "rose_gold", 2: "solar_gold", 3: "magenta_core", 4: "glass_ice"},
            params={"shape": "erlenmeyer"}, emissive={3: EMI_MAGENTA}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_inferno_hunter",
        "name": "Bình Kim Cương Thợ Săn Địa Ngục",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 260.0,
        "glow": [0.76, 0.44, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Không (+30% Sát thương và +18% Chí mạng trong 260 giây) cường hóa đòn kết liễu chí mạng tuyệt đối!",
        "sculpt": _arch_sculpt(
            "potion", {1: "solar_gold", 2: "void_purple", 3: "void_core", 4: "glass_ice"},
            params={"shape": "diamond"}, emissive={3: EMI_VIOLET}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_slag_ironskin",
        "name": "Bình Giáp Sắt Xỉ Dung Nham",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "ironskin",
        "buff_duration": 220.0,
        "glow": [1.0, 0.78, 0.30],
        "desc": "Kích hoạt Thiết Giáp (+10 Giáp và +4 HP/s trong 220 giây) phủ lớp hợp kim nóng chảy rèn cứng thân thể trước lửa đạn!",
        "sculpt": _fn_sculpt(
            _sculpt_crucible_keg_flask, {1: "iron", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_MOLTEN_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE MAGMA-FORGE STRUCTURES (kind: "structure")
    #    Uses all 4 struct_ids + all 4 station_styles + 6 bespoke volcanic sculpts
    #    Bright bronze / copper / crimson-metal / solar-gold contrast (ZERO dark melt!)
    # --------------------------------------------------------------------------
    {
        "id": "struct_magma_tripod_brazier",
        "name": "Đài Lửa Dung Nham Ba Chân 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [1.0, 0.56, 0.18],
        "desc": "Chuột phải đặt đài lửa đồng đỏ ba chân rực cháy ngọn lửa dung nham soi sáng xưởng rèn và đấu trường núi lửa.",
        "sculpt": _fn_sculpt(
            _sculpt_volcanic_tripod_brazier, {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_phoenix_cinder_lantern",
        "name": "Đèn Lồng Phượng Hoàng Tro Lửa 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [1.0, 0.74, 0.26],
        "desc": "Chuột phải đặt trụ đèn có cánh chế tác từ Lông Vũ Solenne E10 tỏa hào quang thái dương ấm áp xua tan bóng tối.",
        "sculpt": _fn_sculpt(
            _sculpt_phoenix_sun_lantern, {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=-20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_basalt_flame_cresset",
        "name": "Trụ Đèn Hỏa Ngục Bazan 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "carry",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Chuột phải đặt đèn lồng lồng sắt đồng đỏ hội tụ lõi chén nung thái dương chiếu rọi hầm lò sâu thẳm.",
        "sculpt": _fn_sculpt(
            _sculpt_hellfire_cresset_lamp, {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_MOLTEN_ORANGE}, yaw=20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_magma_drafting_bench",
        "name": "Bàn Chế Tác Kỹ Sư Dung Nham 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Chuột phải đặt bàn thiết kế bọc đồng-vàng chịu nhiệt — Hoạt động như Bàn Chế Tạo lắp ráp khí tài và tháp pháo dung nham.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            params={"station_style": "bench"}, emissive={3: EMI_AMBER_GLOW}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_hellfire_foundry_anvil",
        "name": "Đe Rèn Địa Ngục Hỏa Lò 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.54, 0.18],
        "desc": "Chuột phải đặt đe rèn mỏ nhọn bọc đồng vàng khảm mạch lửa — Hoạt động như Bàn Chế Tạo rèn vũ khí và giáp địa ngục.",
        "sculpt": _fn_sculpt(
            _sculpt_hellfire_foundry_anvil, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "terracotta_brick"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_pyro_auto_fabricator",
        "name": "Máy Chế Tạo Địa Nhiệt Tự Động 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Chuột phải đặt máy gia công khảm Tinh Thể Tro Solenne E10 — Bàn Chế Tạo tối tân tự động hóa của đại sư Kỹ Sư Dung Nham.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "crimson_metal", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
            params={"station_style": "fabricator"}, emissive={3: EMI_SOLAR_AMBER}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_magma_crucible_furnace",
        "name": "Vạc Luyện Kim Dung Nham 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.52, 0.16],
        "desc": "Chuột phải đặt vạc nấu chảy treo trục đồng đỏ sôi trào dung nham — Hoạt động như Lò Nung chuyên đúc hợp kim hỏa lực.",
        "sculpt": _fn_sculpt(
            _sculpt_magma_crucible_forge, {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_basalt_blast_smelter",
        "name": "Lò Cao Bazan Pyroth 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.50, 0.16],
        "desc": "Chuột phải đặt lò cao cường hóa từ Quặng Bazan Pyroth S17 — Hoạt động như Lò Nung siêu nhiệt luyện kim loại núi lửa.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            params={"station_style": "smelter"}, emissive={3: EMI_MOLTEN_ORANGE}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_obsidian_gold_pillar",
        "name": "Trụ Tường Đá Đen Viền Vàng 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Chuột phải dựng cột tường xám bazan viền vàng sáng rực mạch lửa bảo vệ tuyến tháp pháo và xưởng rèn địa ngục.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "granite_slate", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            params={"station_style": "pillar"}, emissive={3: EMI_MOLTEN_GOLD}, yaw=-22.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_hydra_magma_bulwark",
        "name": "Vách Thành Vảy Dung Nham Pyroth 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [1.0, 0.48, 0.16],
        "desc": "Chuột phải dựng vách phòng ngự rèn từ Vảy Dung Nham Pyroth S17 giăng ba tầng thanh chắn hỏa lực cản bước kẻ thù.",
        "sculpt": _fn_sculpt(
            _sculpt_magma_bastion_wall, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=16.0, pitch=12.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 10 BOSS SUMMONS & S17/E10 BOSS RELICS
    #    #55..#56 = 2 Boss Summon Idols (craftable strictly from gamedata leaves!)
    #    #57..#60 = 4 S17 Pyroth Relics (volcanic bronze + molten orange + magma gold + fiery red)
    #    #61..#64 = 4 E10 Solenne Relics (solar gold + radiant amber + crimson flame + ivory-ash)
    # --------------------------------------------------------------------------
    {
        "id": "summon_s17_pyroth_crucible",
        "name": "Vạc Dung Nham Triệu Hồi Pyroth",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s17_magma_hydra_pyroth",
        "held_style": "raised",
        "glow": [1.0, 0.50, 0.16],
        "desc": "Chuột phải thổi bùng ngọn lửa địa ngục trong vạc dung nham ba đầu để triệu hồi Boss S17: Cự Xà Đa Đầu Dung Nham Pyroth!",
        "sculpt": _fn_sculpt(
            _sculpt_pyroth_crucible_idol, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "summon_e10_solenne_ash_urn",
        "name": "Bình Tro Phượng Hoàng Solenne",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e10_cinder_phoenix_solenne",
        "held_style": "raised",
        "glow": [1.0, 0.74, 0.26],
        "desc": "Chuột phải đánh thức ngọn lửa tái sinh từ bình tro thái dương để triệu hồi Boss Sự Kiện E10: Phượng Hoàng Tro Tàn Solenne!",
        "sculpt": _fn_sculpt(
            _sculpt_solenne_ash_urn_idol, {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_SOLAR_AMBER}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s17_pyroth_fang",
        "name": "Nanh Dung Nham Cự Xà Pyroth",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.48, 0.16],
        "desc": "Chiến lợi phẩm Boss S17 Cự Xà Đa Đầu Dung Nham Pyroth — Chiếc nanh rồng cong bằng đồng núi lửa rực mạch nọc dung nham cam đỏ.",
        "sculpt": _fn_sculpt(
            _sculpt_pyroth_hydra_fang, {1: "bronze", 2: "crimson_metal", 3: "flame_core", 4: "solar_gold"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-16.0, pitch=10.0, tilt=-26.0,
        ),
    },
    {
        "id": "relic_s17_magma_heart",
        "name": "Trái Tim Dung Nham Pyroth",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.54, 0.16],
        "desc": "Thánh tích Boss S17 Cự Xà Đa Đầu Dung Nham Pyroth — Lõi tim dung nham cam rực đập nhịp bất diệt trong lồng vuốt đồng núi lửa.",
        "sculpt": _fn_sculpt(
            _sculpt_pyroth_magma_heart, {1: "bronze", 2: "crimson_metal", 3: "flame_core", 4: "solar_gold"},
            emissive={3: EMI_MOLTEN_ORANGE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s17_hydra_crown",
        "name": "Vương Miện Đa Đầu Pyroth",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.44, 0.18],
        "desc": "Thánh tích Boss S17 Cự Xà Đa Đầu Dung Nham Pyroth — Vương miện đồng núi lửa năm sừng vàng nóng chảy nạm hồng ngọc hỏa diệm.",
        "sculpt": _fn_sculpt(
            _sculpt_pyroth_hydra_crown, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_MAGMA_RED}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s17_basalt_codex",
        "name": "Cổ Điển Bazan Cự Xà Pyroth",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.52, 0.16],
        "desc": "Thánh tích Boss S17 Cự Xà Đa Đầu Dung Nham Pyroth — Cuốn cổ điển bìa đồng núi lửa khóa móc vàng khắc ấn tam đầu hỏa xà.",
        "sculpt": _fn_sculpt(
            _sculpt_pyroth_basalt_codex, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_VOLCANIC_ORANGE}, yaw=-14.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e10_solenne_crest",
        "name": "Mão Lửa Phượng Hoàng Solenne",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.72, 0.24],
        "desc": "Thánh tích Boss E10 Phượng Hoàng Tro Tàn Solenne — Mão vương miện vàng thái dương vút cánh lông tro ngà và đỏ lửa rực rỡ.",
        "sculpt": _fn_sculpt(
            _sculpt_solenne_phoenix_crest, {1: "solar_gold", 2: "paladin_ivory", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_SOLAR_AMBER}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e10_cinder_aegis",
        "name": "Vòng Khiên Thái Dương Solenne",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.78, 0.28],
        "desc": "Chiến lợi phẩm Boss E10 Phượng Hoàng Tro Tàn Solenne — Huy hiệu khiên tròn mặt trời viền cánh vàng phượng hoàng rực tia hổ phách.",
        "sculpt": _fn_sculpt(
            _sculpt_solenne_cinder_aegis, {1: "crimson_metal", 2: "solar_gold", 3: "gold_core", 4: "paladin_ivory"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=-14.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e10_phoenix_tail_feather",
        "name": "Lông Đuôi Phượng Hoàng Solenne",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.68, 0.22],
        "desc": "Chiến lợi phẩm Boss E10 Phượng Hoàng Tro Tàn Solenne — Bó ba lông đuôi phượng hoàng đỏ lửa và tro ngà tỏa mắt lửa thái dương.",
        "sculpt": _fn_sculpt(
            _sculpt_solenne_tail_feather, {1: "solar_gold", 2: "crimson_metal", 3: "flame_core", 4: "paladin_ivory"},
            emissive={3: EMI_SOLAR_AMBER}, yaw=-18.0, pitch=10.0, tilt=-22.0,
        ),
    },
    {
        "id": "relic_e10_ember_seal",
        "name": "Ấn Tro Lửa Thái Dương Solenne",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.76, 0.26],
        "desc": "Thánh tích Boss E10 Phượng Hoàng Tro Tàn Solenne — Ấn chương mặt trời vàng ròng lồng vòng tro ngà buộc dải ruy-băng đỏ lửa.",
        "sculpt": _fn_sculpt(
            _sculpt_solenne_ember_seal, {1: "solar_gold", 2: "paladin_ivory", 3: "gold_core", 4: "crimson_metal"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=20.0, pitch=16.0,
        ),
    },
]


# ==============================================================================
# 52 ACYCLIC CRAFTING RECIPES
# - All 8 shared materials & both Boss Summons resolve strictly to gamedata_compiled.json!
# - All 28 mat_* items (incl. 4 raw S17/E10 drops) are used in >=1 recipe (0 dead-ends)!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 04 Materials (01..08) ---
    # Strictly rooted in existing gamedata_compiled.json leaves (zero Batch 04 deps, zero boss drops)!
    {
        "result": "mat_magma_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_iron": 2, "item_bar_copper": 2, "item_shard_solar": 1},
    },
    {
        "result": "mat_cinder_core",
        "count": 2,
        "station": "station_altar",
        "ing": {"item_shard_solar": 2, "item_crystal_aether": 2, "item_ore_crimson": 2},
    },
    {
        "result": "mat_thermal_valve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_steam_valve": 1, "item_bar_copper": 2, "item_shard_solar": 1},
    },
    {
        "result": "mat_obsidian_plate",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_boiler_plate": 1, "item_stone": 4, "item_shard_solar": 1},
    },
    {
        "result": "mat_pyro_capacitor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "item_shard_solar": 2, "item_ore_crimson": 2},
    },
    {
        "result": "mat_furnace_lens",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_prism_lens": 1, "item_shard_solar": 2, "item_lens": 1},
    },
    {
        "result": "mat_hellfire_servo",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_servo_motor": 1, "item_bar_copper": 2, "item_shard_solar": 1},
    },
    {
        "result": "mat_volcanic_circuit",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aurora_circuit": 1, "item_bar_copper": 2, "item_shard_solar": 2},
    },

    # --- Tier 2: 16 Additional Craftable Magma/Hellfire Materials (09..24) ---
    {
        "result": "mat_magma_fuel_cell",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_magma_ingot": 1, "mat_thermal_valve": 1, "item_gel": 2},
    },
    {
        "result": "mat_pyro_heating_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_magma_ingot": 1, "mat_pyro_capacitor": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_forge_hydraulic_piston",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_thermal_valve": 1, "mat_obsidian_plate": 1, "item_bar_iron": 2},
    },
    {
        "result": "mat_solar_crucible_core",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_cinder_core": 2, "mat_furnace_lens": 1, "item_shard_solar": 2},
    },
    {
        "result": "mat_magma_blower_turbine",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_hellfire_servo": 1, "mat_forge_hydraulic_piston": 1, "mat_magma_ingot": 1},
    },
    {
        "result": "mat_thermal_heat_sink",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_magma_fuel_cell": 1, "mat_obsidian_plate": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_volcanic_sulfur_bowl",
        "count": 3,
        "station": "station_furnace",
        "ing": {"mat_cinder_core": 1, "item_gel": 3, "item_ore_crimson": 2},
    },
    {
        "result": "mat_cinder_filament_spool",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_furnace_lens": 1, "mat_volcanic_circuit": 1, "item_gel": 2},
    },
    {
        "result": "mat_lava_pressure_chamber",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_pyro_heating_coil": 1, "mat_pyro_capacitor": 1, "mat_cinder_core": 1},
    },
    {
        "result": "mat_hellfire_cogwheel",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_magma_ingot": 1, "mat_cinder_core": 1, "item_gear_chrono": 1},
    },
    {
        "result": "mat_pyro_gyro_ring",
        "count": 1,
        "station": "station_furnace",
        "ing": {"mat_magma_ingot": 2, "mat_volcanic_circuit": 1, "item_shard_solar": 1},
    },
    {
        "result": "mat_obsidian_bulkhead",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_obsidian_plate": 2, "mat_magma_ingot": 1, "item_brick": 1},
    },
    {
        "result": "mat_thermal_coil_spring",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_magma_ingot": 1, "mat_hellfire_servo": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_blueprint_pyroth_crucible",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_hellfire_cogwheel": 1, "mat_magma_ingot": 1},
    },
    {
        "result": "mat_blueprint_hellfire_forge",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_thermal_coil_spring": 1, "mat_thermal_valve": 1},
    },
    {
        "result": "mat_blueprint_solenne_urn",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_cinder_filament_spool": 1, "mat_volcanic_circuit": 1},
    },

    # --- Tier 3: 16 Consumables, Thermal Stimpacks & Phoenix Elixirs (25..40) ---
    {
        "result": "cons_magma_heal_tonic",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_volcanic_sulfur_bowl": 1, "mat_magma_fuel_cell": 1, "item_gel": 3},
    },
    {
        "result": "cons_magma_med_syringe",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_magma_heal_tonic": 1, "mat_lava_pressure_chamber": 1, "item_shard_solar": 2},
    },
    {
        "result": "cons_thermal_mana_flask",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_volcanic_sulfur_bowl": 1, "mat_thermal_heat_sink": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_pyro_mana_cell",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_thermal_mana_flask": 1, "mat_lava_pressure_chamber": 1, "mat_pyro_capacitor": 1},
    },
    {
        "result": "cons_dual_cinder_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_magma_heal_tonic": 1, "mat_volcanic_sulfur_bowl": 2, "mat_cinder_core": 1},
    },
    {
        "result": "cons_dual_phoenix_chalice",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_solar_crucible_core": 1, "mat_volcanic_sulfur_bowl": 2, "item_bar_aether": 1},
    },
    {
        "result": "cons_elixir_phoenix_surge",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_phoenix_cinder_plume": 2, "mat_solar_crucible_core": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_hydra_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_basalt_ember_ore": 2, "mat_thermal_coil_spring": 1, "item_gel": 3},
    },
    {
        "result": "cons_stim_hellfire_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_forge_hydraulic_piston": 1, "mat_hellfire_cogwheel": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_basalt_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_hydra_magma_scale": 2, "mat_obsidian_plate": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_solenne_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_solar_ash_crystal": 2, "mat_furnace_lens": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_cinder_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_magma_blower_turbine": 1, "mat_hellfire_servo": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_magma_aether_flow",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cinder_filament_spool": 1, "mat_cinder_core": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_ember_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_pyro_gyro_ring": 1, "mat_volcanic_circuit": 1, "item_lens": 1},
    },
    {
        "result": "cons_elixir_inferno_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_pyro_gyro_ring": 1, "mat_solar_crucible_core": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_slag_ironskin",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_obsidian_bulkhead": 1, "mat_magma_ingot": 1, "item_gel": 3},
    },

    # --- Tier 4: 10 Placeable Magma-Forge Structures (41..50) ---
    {
        "result": "struct_magma_tripod_brazier",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_pyro_heating_coil": 1, "mat_magma_ingot": 1, "item_torch": 1},
    },
    {
        "result": "struct_phoenix_cinder_lantern",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_phoenix_cinder_plume": 2, "mat_cinder_filament_spool": 1, "item_torch": 1},
    },
    {
        "result": "struct_basalt_flame_cresset",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_solar_crucible_core": 1, "mat_furnace_lens": 1, "item_torch": 1},
    },
    {
        "result": "struct_magma_drafting_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_magma_blower_turbine": 1, "mat_hellfire_cogwheel": 1, "mat_blueprint_pyroth_crucible": 1},
    },
    {
        "result": "struct_hellfire_foundry_anvil",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_forge_hydraulic_piston": 1, "mat_obsidian_plate": 2, "mat_blueprint_hellfire_forge": 1},
    },
    {
        "result": "struct_pyro_auto_fabricator",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_solar_ash_crystal": 2, "mat_volcanic_circuit": 1, "mat_blueprint_solenne_urn": 1},
    },
    {
        "result": "struct_magma_crucible_furnace",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_magma_fuel_cell": 2, "mat_thermal_heat_sink": 1, "mat_blueprint_hellfire_forge": 1},
    },
    {
        "result": "struct_basalt_blast_smelter",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_basalt_ember_ore": 2, "mat_magma_ingot": 2, "mat_blueprint_hellfire_forge": 1},
    },
    {
        "result": "struct_obsidian_gold_pillar",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_obsidian_bulkhead": 2, "mat_magma_ingot": 1},
    },
    {
        "result": "struct_hydra_magma_bulwark",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_obsidian_bulkhead": 1, "mat_hydra_magma_scale": 2, "mat_cinder_core": 1},
    },

    # --- Tier 5: 2 Boss Summon Idols (51..52, strictly craftable from gamedata_compiled.json leaves!) ---
    {
        "result": "summon_s17_pyroth_crucible",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_lava_pressure_chamber": 1,
            "mat_pyro_heating_coil": 2,
            "mat_blueprint_pyroth_crucible": 1,
            "mat_magma_ingot": 2,
        },
    },
    {
        "result": "summon_e10_solenne_ash_urn",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_solar_crucible_core": 1,
            "mat_pyro_gyro_ring": 1,
            "mat_cinder_filament_spool": 2,
            "mat_blueprint_solenne_urn": 1,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 04 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
