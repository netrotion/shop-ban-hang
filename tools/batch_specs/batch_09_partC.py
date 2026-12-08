"""Batch 09 Part C: Kỹ Sư Không Hạm Aether & Bầu Trời Bão Tố —
Materials, Aether Skyship Tech Components, Consumables, Structures & Zephyrus Boss Relics.

EXACTLY 64 unique bespoke Pixel-PBR 2D3D items + 52 unique acyclic crafting recipes:
  - 28 Aether Skyship & Storm-Sky Materials, Components & Blueprints:
      * 8 required shared Batch 09 materials (B09_SHARED_MATS — craftable strictly from pre-Batch-09 gamedata!)
      * 4 raw Boss-Drop materials from Thiên Long Bão Tố Zephyrus (wired into optional non-blocking recipes)
      * 16 crafted advanced Skyship Tech materials (incl. 3 distinct blueprints, 0 dead-ends!)
  - 16 Consumables, Skyship Stimpacks & Storm Elixirs (ALL 16 craftable):
      * 2 Vitality vessels (+225, +285 Máu), 2 Mana vessels (+210, +265 Mana)
      * 2 Dual Vitality+Mana vessels (BOTH crimson + cyan glowing simultaneously in emissive!)
      * 10 Combat Stimpacks & Elixirs with 100% player_2d3d.gd runtime buff parity (buff_duration 275..330s)
  - 10 Placeable Skyship Drydock & Storm-Sky Tech Structures (ALL 10 craftable, valid struct_ids)
  - 10 Boss Zephyrus Summons & Relics:
      * 2 Boss Zephyrus Summons (crafted strictly from pre-Batch-09 + B09_SHARED_MATS, ZERO boss-drop lock!)
      * 8 Uncraftable Bespoke Boss Zephyrus Relics (exact loot IDs!)
"""
from __future__ import annotations

import math
from typing import Any

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NEMES_STRIPES,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

# Material slot constants
M1, M2, M3, M4, M5 = 1, 2, 3, 4, 5

# Selective HDR Emissive core color pairs: (bright_peak_rgb, mid_glow_rgb)
EMI_STORM_CYAN = ((188, 254, 255), (38, 218, 248))
EMI_SKY_SAPPHIRE = ((182, 224, 255), (58, 144, 252))
EMI_LIGHTNING_GOLD = ((255, 250, 186), (252, 206, 48))
EMI_TEMPEST_AMBER = ((255, 232, 148), (248, 152, 32))
EMI_GALE_EMERALD = ((208, 255, 178), (62, 236, 118))
EMI_VITAL_CRIMSON = ((255, 152, 166), (238, 38, 68))
EMI_STORM_VIOLET = ((230, 186, 255), (164, 78, 248))
EMI_SUNSET_MAGENTA = ((255, 184, 236), (236, 68, 188))


# ==============================================================================
# A. 28 BESPOKE 3D PIXEL-PBR MATERIAL SCULPTORS (SKYSHIP AETHER & STORM SKY)
# ==============================================================================

def _sculpt_skyship_brass_ingot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #1: Heavy angled burnished skyship brass bullion ingot clasped by twin riveted navy-iron wing-straps & gold crest."""
    rm = rot_y(20.0) @ rot_x(8.0)
    sc.add_beveled_ingot((0.0, 9.6, 0.0), 21.4, 12.2, 8.8, 2.0, M1, M2, part_id=1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Twin riveted navy-steel airship hull reinforcing straps clamping the brass bar shoulders
    for sx in (-6.6, 6.6):
        p = rm @ (sx, 0.3, 0.0)
        sc.add_beveled_box((float(p[0]), 9.8 + float(p[1]), float(p[2])), (2.8, 9.6, 11.4), 0.55, M4, 2, rot_mat=rm)
        for sz in (-3.6, 3.6):
            rv = rm @ (sx, 5.1, sz)
            sc.sculpt_ellipsoid((float(rv[0]), 9.6 + float(rv[1]), float(rv[2])), (1.15, 0.95, 1.15), M2, 3)
    # Glowing lightning-gold winged airship emblem inlaid proudly atop the ingot plateau!
    top_c = rm @ (0.0, 5.0, 0.0)
    sc.add_beveled_box((float(top_c[0]), 9.6 + float(top_c[1]), float(top_c[2])), (8.6, 1.8, 6.4), 0.45, M4, 4, rot_mat=rm)
    sc.add_faceted_gem((float(top_c[0]), 10.6 + float(top_c[1]), float(top_c[2])), (3.9, 2.4, 2.9), M3, 5, rot_mat=rm, n_sides=6)


def _sculpt_storm_cloud_silk(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #2: Sweeping diagonal skyship lateen storm-sail furled on tilted oak yardarm with brass rings & cyan compass pin."""
    rm_spar = rot_z(34.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm_spar @ pt
        return (float(v[0]), 14.2 + float(v[1]), float(v[2]))

    # Tilted oak yardarm mast spar running diagonally across top-left to upper-right
    sc.sculpt_capsule(_xf((-11.8, 4.4, -0.6)), _xf((11.6, 4.4, -0.6)), 1.55, 1.35, M4, 1, flat_caps=True, relief=RELIEF_WOOD_PLANKS)
    for sx in (-10.6, 10.4):
        sc.add_faceted_gem(_xf((sx, 4.4, -0.6)), (1.9, 2.3, 2.3), M2, 2, rot_mat=rm_spar, n_sides=6)
    # 3 brass sail-lashing grommet rings along the spar
    for rx in (-6.2, 0.0, 6.0):
        sc.add_ring_torus(_xf((rx, 3.6, -0.4)), 2.2, 0.65, M2, 3, rot_mat=rm_spar @ rot_y(90.0), n_seg=12, n_sides=6)
    # Billowing wind-filled triangular storm-cloud canvas sail (STRICTLY organic cloth M1, zero emissive on fabric!)
    sc.add_beveled_box((-2.6, 13.6, 0.6), (14.4, 6.6, 2.6), 0.7, M1, 4, rot_mat=rot_z(24.0) @ rot_x(-14.0), relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.8, 9.2, 1.8), (15.6, 6.8, 2.6), 0.7, M1, 5, rot_mat=rot_z(16.0) @ rot_x(14.0), relief=RELIEF_BROCADE, top_scale=1.08)
    sc.add_beveled_box((3.6, 5.2, 0.8), (11.6, 5.2, 2.4), 0.65, M1, 6, rot_mat=rot_z(8.0) @ rot_x(-8.0), relief=RELIEF_BROCADE, top_scale=1.18)
    # Compact brass-rimmed glowing storm-cyan wind-compass brooch pinned cleanly at sail clew!
    sc.add_ring_torus((1.6, 10.6, 3.5), 3.3, 0.9, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((1.6, 10.6, 4.1), (2.4, 2.6, 1.8), M3, 8, n_sides=8)


def _sculpt_zephyr_wind_turbine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #3: 5-blade swept brass-and-steel skyship wind-turbine impeller wheel caged in circular shroud with cyan hub."""
    rm = rot_y(-14.0) @ rot_x(10.0)
    # Heavy circular notched brass & dark-steel aerodynamic turbine shroud cowling
    sc.add_ring_torus((0.0, 12.6, 0.0), 9.4, 2.0, M4, 1, rot_mat=rm, n_seg=24, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.6, 1.4), 9.2, 0.95, M1, 2, rot_mat=rm, n_seg=22, n_sides=6)
    # 5 bold pitched silver-and-brass turbine fan blades radiating smoothly from central rotor hub!
    for bi in range(5):
        ba = bi * math.tau / 5.0 + 0.25
        rm_b = rm @ rot_z(math.degrees(ba)) @ rot_x(26.0)
        v = rm @ (math.cos(ba) * 5.2, math.sin(ba) * 5.2, 0.2)
        sc.add_beveled_box((float(v[0]), 12.6 + float(v[1]), float(v[2])), (6.6, 3.2, 1.8), 0.45, M2 if bi % 2 == 0 else M1, 3 + bi, rot_mat=rm_b, relief=RELIEF_FLUTED_ARMOR)
    # Central conical aerodynamic nose spinner housing a bright storm-cyan core jewel!
    sc.sculpt_ellipsoid((0.0, 12.6, 1.0), (3.6, 3.6, 3.0), M1, 8)
    sc.add_faceted_gem((0.0, 12.6, 3.2), (2.7, 2.7, 2.2), M3, 9, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((0.0, 12.6, -2.4), (2.4, 2.4, 1.8), M3, 10, rot_mat=rm, n_sides=8)


def _sculpt_tempest_amber_crystal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #4: Asymmetric 4-spire cluster of blazing tempest-amber fulgurite prisms bursting from storm-slate rock."""
    sc.add_beveled_box((0.0, 5.2, 0.0), (16.8, 5.8, 12.4), 1.35, M1, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.84)
    sc.sculpt_ellipsoid((4.0, 6.6, 2.0), (4.6, 3.4, 4.2), M4, 2, relief=RELIEF_VORONOI_BASALT)
    # Riveted brass mineral-extractor claw collar clasping the base crag
    sc.add_ring_torus((0.0, 6.8, 0.0), 6.8, 1.15, M2, 3, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    # 4 dramatic asymmetric faceted tempest-amber lightning crystal spires!
    sc.add_crystal_prism((-1.4, 6.6, 0.0), (-0.14, 0.99, 0.05), 17.8, 3.7, M3, 4, n_sides=6, tip_frac=0.36)
    sc.add_crystal_prism((3.8, 6.4, -0.6), (0.36, 0.92, -0.10), 14.4, 3.0, M3, 5, n_sides=6, tip_frac=0.38)
    sc.add_crystal_prism((-6.2, 6.2, 1.0), (-0.54, 0.83, 0.14), 11.2, 2.4, M2, 6, n_sides=5, tip_frac=0.40)
    sc.add_crystal_prism((6.6, 6.0, 1.4), (0.60, 0.78, 0.18), 9.4, 2.2, M3, 7, n_sides=5, tip_frac=0.40)
    sc.add_faceted_gem((0.2, 5.8, 5.6), (3.2, 2.2, 1.6), M3, 8, n_sides=6)


def _sculpt_aether_propeller_hub(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #5: Heavy 3-way Y-shaped cast dark-steel & brass propeller drive-hub with 3 blade sockets & golden thrust core."""
    rm = rot_y(-14.0)
    # Heavy cylindrical central engine drive-shaft collar & splined forward nose cone
    sc.sculpt_capsule((0.0, 11.4, -4.4), (0.0, 11.4, 4.4), 4.6, 4.2, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 11.4, 3.6), 4.4, 1.15, M2, 2, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 5.2), (3.2, 3.2, 2.4), M3, 3, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((0.0, 11.4, -5.0), (2.6, 2.6, 1.8), M3, 4, rot_mat=rm, n_sides=6)
    # 3 bold Y-spaced machined brass blade-mounting clamp sockets (120 degrees apart — unmistakable Y-silhouette!)
    for bi in range(3):
        ang = math.pi * 0.5 + bi * math.tau / 3.0
        ca, sa = math.cos(ang), math.sin(ang)
        p0 = (ca * 3.8, 11.4 + sa * 3.8, 0.0)
        p1 = (ca * 10.6, 11.4 + sa * 10.6, 0.0)
        sc.sculpt_capsule(p0, p1, 3.1, 2.6, M2, 5 + bi, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        rm_r = rot_z(math.degrees(ang)) @ rot_y(90.0)
        sc.add_ring_torus((ca * 9.8, 11.4 + sa * 9.8, 0.0), 3.2, 0.95, M4, 8 + bi, rot_mat=rm_r, n_seg=14, n_sides=6)
        sc.add_faceted_gem((ca * 11.2, 11.4 + sa * 11.2, 0.0), (1.9, 1.9, 1.9), M3, 11 + bi, n_sides=6)


def _sculpt_sky_barometer_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #6: Upright mahogany-and-brass twin-column sky-barometer plaque with circular bottom cistern & sapphire altitude dial."""
    rm = rot_y(-12.0)
    # Tall sculpted mahogany wall-instrument backboard plaque tapering gracefully upward
    sc.add_beveled_box((0.0, 12.6, -1.6), (11.8, 21.4, 3.0), 0.8, M2, 1, rot_mat=rm, relief=RELIEF_WOOD_PLANKS, top_scale=0.78)
    # Rounded heavy brass mercury cistern housing at bottom with glowing sapphire altitude dial!
    sc.sculpt_ellipsoid((0.0, 7.0, 0.6), (7.6, 5.2, 4.4), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 7.0, 3.6), 4.6, 1.15, M1, 3, rot_mat=rm, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 7.0, 4.4), (3.5, 3.5, 1.8), M3, 4, rot_mat=rm, n_sides=8)
    # Twin vertical glass barometer tubes rising along upper plaque + helical brass pressure coil!
    for sx in (-2.4, 2.4):
        sc.sculpt_capsule((sx, 11.8, 1.0), (sx, 22.0, 1.0), 1.35, 1.35, M3, 5, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (13.6, 16.4, 19.2):
        sc.add_ring_torus((0.0, ry, 1.0), 4.4, 0.85, M4, 6, rot_mat=rm @ rot_x(82.0), n_seg=16, n_sides=6)
    # Top brass hanging finial ring
    sc.add_ring_torus((0.0, 24.0, -0.6), 2.1, 0.72, M1, 7, rot_mat=rm, n_seg=14, n_sides=6)


def _sculpt_thunder_copper_cable(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #7: Tilted figure-8 coiled heavy braided copper lightning cable cinched with steel collar & twin sparking cyan lugs."""
    rm = rot_z(-24.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    # Twin interlocking figure-8 loops of thick braided copper high-voltage cable!
    sc.add_ring_torus(_xf((-5.2, 0.0, 0.0)), 5.4, 2.1, M1, 1, rot_mat=rm @ rot_x(18.0), n_seg=18, n_sides=8, relief=RELIEF_NEMES_STRIPES)
    sc.add_ring_torus(_xf((5.2, 0.0, 0.0)), 5.4, 2.1, M1, 2, rot_mat=rm @ rot_x(-18.0), n_seg=18, n_sides=8, relief=RELIEF_NEMES_STRIPES)
    # Heavy bolted dark-steel cinch clamp squeezing the center waist of the figure-8 bundle
    sc.add_beveled_box(_xf((0.0, 0.0, 0.0)), (4.4, 7.6, 7.0), 0.75, M4, 3, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Twin protruding silver & porcelain high-voltage terminal plugs + glowing storm-cyan arc tips!
    for sx, sy in ((-9.8, 4.4), (9.8, -4.4)):
        sc.sculpt_capsule(_xf((sx * 0.68, sy * 0.68, 0.8)), _xf((sx, sy, 1.4)), 1.75, 1.35, M2, 4, flat_caps=True)
        sc.add_faceted_gem(_xf((sx * 1.08, sy * 1.08, 1.6)), (2.4, 2.4, 2.4), M3, 5, rot_mat=rm, n_sides=6)
    # Glowing cyan induction spark across center clamp
    sc.add_faceted_gem(_xf((0.0, 0.0, 3.9)), (2.5, 2.8, 1.7), M3, 6, rot_mat=rm, n_sides=6)


def _sculpt_horizon_glass_optic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #8: 3/4 angled stepped telescopic brass skyship spyglass refractor with brass vernier bar & sapphire objective."""
    rm = rot_y(62.0) @ rot_x(-16.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    def _dir(dv: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ dv
        return (float(v[0]), float(v[1]), float(v[2]))

    # 3-stage telescoping stepped brass & navy-leather spyglass tube angled cleanly to +X/+Z
    sc.sculpt_capsule(_xf((0.0, 0.0, -11.4)), _xf((0.0, 0.0, -5.4)), 2.5, 2.9, M1, 1, flat_caps=True)
    sc.sculpt_capsule(_xf((0.0, 0.0, -5.8)), _xf((0.0, 0.0, 1.4)), 3.9, 4.4, M2, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Gleaming brass focusing collar rings & raised dorsal sighting bridge
    for rz, rad in ((-5.6, 4.2), (1.2, 5.1)):
        sc.add_ring_torus(_xf((0.0, 0.0, rz)), rad, 1.05, M1, 3, rot_mat=rm, n_seg=16, n_sides=6)
    sc.sculpt_capsule(_xf((0.0, 5.6, -7.2)), _xf((0.0, 5.6, 1.2)), 0.95, 0.95, M4, 4)
    sc.sculpt_capsule(_xf((0.0, 3.8, -6.4)), _xf((0.0, 5.6, -6.4)), 0.85, 0.85, M1, 5)
    sc.sculpt_capsule(_xf((0.0, 4.2, 0.4)), _xf((0.0, 5.6, 0.4)), 0.85, 0.85, M1, 6)
    # Bold protruding sky-sapphire faceted horizon refractor lens + crystal prism jutting cleanly beyond +Z bell!
    sc.add_ring_torus(_xf((0.0, 0.0, 2.4)), 4.6, 1.15, M3, 7, rot_mat=rm, n_seg=12, n_sides=6)
    sc.add_crystal_prism(_xf((0.0, 0.0, 1.8)), _dir((0.0, 0.0, 1.0)), 10.0, 3.6, M3, 8, n_sides=6, tip_frac=0.46)
    sc.add_faceted_gem(_xf((0.0, 0.0, -11.8)), (2.2, 2.2, 1.8), M3, 9, rot_mat=rm, n_sides=6)


def _sculpt_zephyrus_storm_scale(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Drop #1: Overlapping heraldic fan of 3 large serrated azure storm-dragon scales with silver keels & cyan lightning jewel."""
    # Rear-left & rear-right flanking serrated storm-dragon scales fanning outward!
    for sx, rz in ((-1.0, 26.0), (1.0, -26.0)):
        rm_s = rot_z(rz) @ rot_y(sx * 14.0)
        sc.add_beveled_box((sx * 5.2, 12.4, -1.2), (8.6, 13.4, 3.0), 1.1, M4, 1, rot_mat=rm_s, relief=RELIEF_SCALES, top_scale=0.35)
        sc.sculpt_capsule((sx * 3.8, 7.8, 0.4), (sx * 6.8, 17.8, 0.2), 1.05, 0.65, M2, 2)
    # Heroic foreground central armored storm-dragon shield-scale with bold dorsal silver ridge!
    sc.add_beveled_box((0.0, 11.4, 1.2), (10.8, 15.8, 3.8), 1.35, M1, 3, relief=RELIEF_SCALES, top_scale=0.28)
    sc.add_crystal_prism((0.0, 17.6, 1.4), (0.0, 1.0, 0.05), 6.2, 2.4, M2, 4, n_sides=4, tip_frac=0.55)
    sc.sculpt_capsule((0.0, 4.8, 3.2), (0.0, 17.4, 3.2), 1.35, 1.05, M2, 5)
    # Compact crackling storm-cyan lightning crest crystal nestled along scale ridge!
    sc.add_faceted_gem((0.0, 11.8, 3.8), (3.1, 3.8, 2.0), M3, 6, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 1.4, 11.8, 3.4), (sx * 5.0, 15.0, 1.8), 0.72, 0.48, M3, 7)


def _sculpt_cyclone_feather_plume(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Drop #2: Sweeping S-curved giant storm-dragon plume (organic M1/M4 barbs, M2 ivory quill — M3 ONLY on tiny lightning sparks & clasp!)."""
    # Graceful sweeping S-curved ivory-white dragon rachis quill shaft!
    quill = [(-7.4, 3.2, 0.4), (-3.8, 9.2, 0.8), (0.6, 15.4, 0.6), (5.8, 20.8, 0.0), (10.4, 24.4, -0.4)]
    sc.add_spline_tube(quill, [1.55, 1.45, 1.25, 0.95, 0.55], [1.4, 1.3, 1.1, 0.85, 0.45], M2, 1, relief=RELIEF_BONE_VEIN, n_rings=18, n_sides=8)
    # Rich layered organic blue-teal feather vane segments (STRICTLY M1 & M4 with RELIEF_FEATHER_BARBS — ZERO emissive on feather vane!)
    vanes = [
        ((-4.2, 10.6, 0.2), (3.8, 2.6, 1.4), -28.0, M1),
        ((-1.2, 13.8, 0.3), (5.6, 3.6, 1.5), -34.0, M4),
        ((2.2, 17.2, 0.2), (6.4, 4.0, 1.5), -38.0, M1),
        ((6.2, 20.6, -0.1), (5.6, 3.4, 1.4), -42.0, M4),
        ((8.8, 22.8, -0.3), (3.8, 2.4, 1.2), -46.0, M1),
        # Lower trailing side-barbs balancing the sweeping curved plume
        ((0.4, 10.6, 0.2), (4.6, 2.8, 1.3), -26.0, M4),
        ((4.4, 14.2, 0.1), (4.8, 3.0, 1.3), -34.0, M1),
    ]
    for vi, (vc, vr, vz, vm) in enumerate(vanes):
        sc.sculpt_ellipsoid(vc, vr, vm, 2 + vi, local_rot=rot_z(vz), relief=RELIEF_FEATHER_BARBS)
    # STRICTLY focal emissive (M3): tiny crackling lightning-gold clasp jewel at root & 2 tiny electric arc sparks dancing off barb tips!
    sc.add_ring_torus((-5.6, 6.2, 0.6), 2.3, 0.72, M2, 9, rot_mat=rot_z(-34.0) @ rot_x(82.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((-5.6, 6.2, 2.2), (2.0, 2.2, 1.5), M3, 10, n_sides=6)
    arc1 = [(-2.4, 16.4, 1.4), (0.8, 19.6, 1.6), (-0.4, 21.8, 1.4)]
    sc.add_spline_tube(arc1, [0.72, 0.85, 0.55], [0.65, 0.75, 0.48], M3, 11, n_rings=10, n_sides=6)
    arc2 = [(6.4, 16.2, 1.4), (9.6, 18.4, 1.4), (8.2, 20.6, 1.2)]
    sc.add_spline_tube(arc2, [0.72, 0.82, 0.55], [0.65, 0.72, 0.48], M3, 12, n_rings=10, n_sides=6)


def _sculpt_lightning_fulgurite_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Drop #3: Jagged dendritic obsidian-and-gold fulgurite lightning bolt tree caged inside tilted brass gyro ring."""
    # Stepped iron containment pedestal foot
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.8, 9.6), 0.7, M4, 1)
    # Tilted orbital brass containment gyroscope ring encircling the crackling fulgurite bolt!
    sc.add_ring_torus((0.0, 13.4, 0.0), 8.8, 1.35, M2, 2, rot_mat=rot_x(58.0) @ rot_z(-24.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 13.4, 0.0), 8.8, 1.15, M2, 3, rot_mat=rot_x(-58.0) @ rot_z(24.0), n_seg=22, n_sides=6)
    # Branched jagged dendritic fulgurite fossil-lightning trunk (obsidian shell + blazing lightning-gold core!)
    bolt_main = [(0.0, 4.4, 0.0), (-2.8, 9.4, 0.6), (2.4, 14.2, -0.4), (-1.8, 19.2, 0.4), (1.2, 24.4, 0.0)]
    sc.add_spline_tube(bolt_main, [2.1, 1.85, 1.75, 1.45, 0.85], [1.9, 1.65, 1.55, 1.3, 0.75], M3, 4, n_rings=18, n_sides=6)
    # Twin jagged obsidian fulgurite side-branches framing the lightning core
    sc.add_spline_tube([(-2.4, 9.4, 0.4), (-6.8, 13.6, 0.6), (-8.4, 17.4, 0.4)], [1.45, 1.15, 0.65], [1.3, 1.0, 0.55], M1, 5, n_rings=10, n_sides=6)
    sc.add_spline_tube([(2.2, 14.2, -0.4), (6.6, 17.2, -0.2), (8.2, 21.2, 0.0)], [1.45, 1.15, 0.65], [1.3, 1.0, 0.55], M1, 6, n_rings=10, n_sides=6)
    # Blazing faceted fulgurite nucleus gem suspended at bolt center
    sc.add_faceted_gem((0.0, 13.4, 0.4), (3.8, 4.4, 3.6), M3, 7, n_sides=8)


def _sculpt_tempest_gale_essence(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Drop #4: Inverted tornado funnel vortex of swirling emerald-teal wind ribbons rising from horned brass bowl."""
    # Horned brass wind-collector bowl base with 4 downward wing-feet
    sc.add_ring_torus((0.0, 5.2, 0.0), 5.6, 1.55, M1, 1, rot_mat=rot_x(84.0), n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    for fi in range(4):
        fa = fi * math.pi * 0.5 + math.pi * 0.25
        sc.add_crystal_prism((math.cos(fa) * 5.6, 5.2, math.sin(fa) * 5.6), (math.cos(fa) * 0.35, -0.94, math.sin(fa) * 0.35), 3.4, 1.2, M2, 2, n_sides=4)
    # Inverted expanding tornado-funnel vortex of twin swirling gale-emerald & teal wind ribbons!
    for phase, mid, pid in ((0.0, M3, 3), (math.pi, M4, 4)):
        pts, ra, rb = [], [], []
        for k in range(22):
            t = k / 21.0
            ang = phase + t * math.tau * 1.9
            rad = 2.0 + t * 6.8  # Widens cleanly upward like a real tornado funnel!
            pts.append((math.cos(ang) * rad, 5.6 + t * 17.6, math.sin(ang) * rad))
            w = 1.25 + t * 1.15
            ra.append(w)
            rb.append(w * 0.82)
        sc.add_spline_tube(pts, ra, rb, mid, pid, n_rings=24, n_sides=8)
    # Luminous gale-emerald hurricane eye diamond hovering inside the upper funnel!
    sc.add_faceted_gem((0.0, 16.4, 0.0), (4.0, 4.8, 4.0), M3, 5, n_sides=8)


def _sculpt_aether_ballast_valve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #13: Horizontal flanged brass airship ballast duct crowned with tilted 5-spoke valve wheel & amber pressure dial."""
    sc.sculpt_capsule((-9.6, 8.0, 0.0), (9.6, 8.0, 0.0), 3.4, 3.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.8, 8.8):
        sc.add_ring_torus((sx, 8.0, 0.0), 4.4, 1.25, M4, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Vertical valve riser stem + tilted 5-spoke burnished copper handwheel on top!
    sc.sculpt_capsule((0.0, 9.6, 0.0), (0.0, 18.8, 0.0), 2.2, 1.7, M4, 3, flat_caps=True)
    rm_w = rot_x(64.0)
    sc.add_ring_torus((0.0, 19.6, 0.0), 6.8, 1.45, M2, 4, rot_mat=rm_w, n_seg=20, n_sides=6)
    for si in range(5):
        sa = si * math.tau / 5.0 + 0.2
        p_end = rm_w @ (math.cos(sa) * 6.4, math.sin(sa) * 6.4, 0.0)
        sc.sculpt_capsule((0.0, 19.6, 0.0), (float(p_end[0]), 19.6 + float(p_end[1]), float(p_end[2])), 0.9, 0.9, M1, 5)
    # Front-mounted glowing tempest-amber ballast pressure gauge!
    sc.add_ring_torus((0.0, 8.0, 4.0), 3.6, 1.05, M4, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 8.0, 4.6), (3.0, 3.0, 1.6), M3, 7, n_sides=8)


def _sculpt_skyship_gyro_compass(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #14: Nested 3-axis brass gimbal compass rings on weighted deck tripod cradling a floating storm-cyan needle."""
    # Weighted 3-leg navy-steel deck tripod stand
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 7.2, 2.2, math.sin(la) * 6.4), (0.0, 6.8, 0.0), 1.35, 1.55, M4, 1)
    sc.add_ring_torus((0.0, 6.8, 0.0), 4.2, 1.0, M1, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # 3 orthogonal nested brass & silver gyroscope gimbal rings!
    sc.add_ring_torus((0.0, 14.8, 0.0), 8.0, 1.25, M1, 3, rot_mat=rot_y(16.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 14.8, 0.0), 6.2, 1.05, M2, 4, rot_mat=rot_x(66.0) @ rot_y(-24.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.8, 0.0), 4.6, 0.85, M1, 5, rot_mat=rot_y(76.0) @ rot_x(20.0), n_seg=18, n_sides=6)
    # Glowing storm-cyan levitating magnetic compass diamond needle at gimbal center!
    sc.add_crystal_prism((0.0, 14.8, 0.0), (0.45, 0.88, 0.16), 5.6, 1.85, M3, 6, n_sides=4, tip_frac=0.65)
    sc.add_crystal_prism((0.0, 14.8, 0.0), (-0.45, -0.88, -0.16), 5.6, 1.85, M3, 7, n_sides=4, tip_frac=0.65)
    sc.add_faceted_gem((0.0, 14.8, 0.0), (2.6, 2.6, 2.6), M3, 8, n_sides=8)


def _sculpt_cloud_condenser_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #15: Rectangular dark-steel radiator housing 4 horizontal zigzag serpentine copper pipes & dripping sapphire drop."""
    rm = rot_y(-14.0)
    # Twin vertical dark-steel header manifolds left & right
    for sx in (-7.8, 7.8):
        sc.add_beveled_box((sx, 12.6, 0.0), (3.4, 16.4, 5.6), 0.7, M2, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # 4 thick gleaming copper horizontal serpentine cooling coil pipes linking the headers!
    for ci, ry in enumerate((6.8, 10.6, 14.4, 18.2)):
        sc.sculpt_capsule((-6.4, ry, 0.4), (6.4, ry, 0.4), 1.45, 1.45, M1, 2 + ci, flat_caps=True)
        sc.add_ring_torus((0.0, ry, 0.4), 1.85, 0.55, M4, 6 + ci, rot_mat=rot_y(90.0), n_seg=10, n_sides=6)
    # Side brass bend-elbows & bottom-right condensing glowing sky-sapphire cloud droplet!
    sc.sculpt_capsule((7.8, 4.8, 0.0), (7.8, 2.6, 0.0), 1.45, 0.9, M4, 10)
    sc.add_faceted_gem((7.8, 2.4, 0.8), (2.4, 3.0, 2.4), M3, 11, n_sides=6)
    # Luminous sapphire frost-condensation core panel glowing behind center pipes
    sc.add_beveled_box((0.0, 12.6, -1.4), (10.6, 11.4, 2.2), 0.55, M3, 12, rot_mat=rm, relief=RELIEF_GEL_CAUSTIC)


def _sculpt_zephyr_rudder_fin(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #16: Swept trapezoidal navy-and-brass skyship tail-rudder blade mounted on vertical pintle shaft with cyan trim beacon."""
    # Heavy vertical oak-and-brass rudder pintle hinge shaft along left edge (-X)
    sc.sculpt_capsule((-7.8, 2.4, 0.0), (-7.8, 23.4, 0.0), 1.9, 1.7, M4, 1, flat_caps=True, relief=RELIEF_WOOD_PLANKS)
    for hy in (5.6, 13.0, 20.4):
        sc.add_ring_torus((-7.8, hy, 0.0), 2.5, 0.85, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Swept aerodynamic trapezoidal skyship rudder fin tapering dramatically toward upper-right (+X/+Y)!
    sc.add_beveled_box((0.8, 12.8, 0.0), (15.4, 16.4, 3.0), 0.9, M1, 3, rot_mat=rot_z(-10.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.62)
    # 3 raised brass aerodynamic stiffening rib spars radiating across the rudder face
    for y0, y1 in ((6.8, 7.6), (12.6, 13.2), (18.4, 17.6)):
        sc.sculpt_capsule((-6.4, y0, 1.6), (7.0, y1, 1.2), 0.85, 0.65, M2, 4)
        sc.sculpt_capsule((-6.4, y0, -1.6), (7.0, y1, -1.2), 0.85, 0.65, M2, 5)
    # Glowing storm-cyan aerodynamic trim-tab light bar on trailing right edge (+X)!
    sc.add_beveled_box((8.8, 12.2, 0.0), (2.8, 10.6, 2.4), 0.55, M3, 6, rot_mat=rot_z(-10.0))
    sc.add_faceted_gem((0.6, 12.8, 2.0), (2.6, 3.0, 1.5), M3, 7, n_sides=6)


def _sculpt_storm_rivet_plate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #17: Diagonal stepped L-notched riveted iron & brass skyship hull armor plate with round porthole & glowing weld."""
    rm = rot_z(-16.0) @ rot_y(-14.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.4 + float(v[1]), float(v[2]))

    # Distinct diagonal L-stepped armored skyship hull plate (asymmetric notched corner silhouette!)
    sc.add_beveled_box(_xf((-1.8, -1.8, -0.4)), (16.4, 11.4, 3.8), 1.0, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(_xf((3.4, 3.6, 0.8)), (11.6, 9.6, 3.2), 0.85, M2, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Heavy bolted dark-steel hull keel rib projecting on lower-left (-X/-Y)
    sc.add_beveled_box(_xf((-7.4, -5.6, 1.2)), (7.2, 4.2, 3.4), 0.65, M4, 3, rot_mat=rm)
    # Bold riveted brass hull porthole ring & blazing amber arc-weld core centered on upper plate!
    sc.add_ring_torus(_xf((3.4, 3.6, 2.6)), 3.6, 1.05, M4, 4, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem(_xf((3.4, 3.6, 3.2)), (2.8, 2.8, 1.8), M3, 5, rot_mat=rm, n_sides=8)
    # Glowing molten-amber weld seam joining the overlapping armor plates + 4 corner rivets!
    sc.sculpt_capsule(_xf((-7.6, -0.8, 2.0)), _xf((2.4, -0.8, 2.0)), 1.0, 1.0, M3, 6)
    for rx, ry in ((-8.2, 2.2), (8.0, 7.2), (8.0, -5.4), (-8.2, -5.6)):
        sc.sculpt_ellipsoid(_xf((rx, ry, 2.2)), (1.3, 1.3, 1.15), M2, 7)


def _sculpt_lightning_arrestor_rod(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #18: Diagonal stepped copper lightning-conductor mast with porcelain insulator skirts & 3-prong gold corona fork."""
    rm = rot_z(-32.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.4 + float(v[1]), float(v[2]))

    def _dir(dv: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ dv
        return (float(v[0]), float(v[1]), float(v[2]))

    # Grounding steel flange base & stepped copper conductor shaft
    sc.add_beveled_box(_xf((0.0, -9.8, 0.0)), (7.2, 2.8, 6.6), 0.65, M4, 1, rot_mat=rm)
    sc.sculpt_capsule(_xf((0.0, -8.8, 0.0)), _xf((0.0, 6.4, 0.0)), 2.2, 1.65, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # 3 ribbed ivory-white ceramic high-voltage insulator skirt discs!
    for ry in (-4.4, -0.6, 3.2):
        sc.add_ring_torus(_xf((0.0, ry, 0.0)), 4.0, 1.1, M2, 3, rot_mat=rm @ rot_x(90.0), n_seg=16, n_sides=6)
    # Iconic 3-prong trident lightning-collector discharge fork + blazing golden corona sphere!
    sc.add_crystal_prism(_xf((0.0, 6.2, 0.0)), _dir((0.0, 1.0, 0.0)), 6.4, 1.45, M1, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        prong = [_xf((0.0, 6.0, 0.0)), _xf((sx * 4.6, 8.2, 0.0)), _xf((sx * 4.2, 12.2, 0.0))]
        sc.add_spline_tube(prong, [1.25, 1.05, 0.65], [1.1, 0.95, 0.55], M1, 5, n_rings=10, n_sides=6)
    sc.add_faceted_gem(_xf((0.0, 9.8, 0.0)), (3.2, 3.2, 3.2), M3, 6, rot_mat=rm, n_sides=8)


def _sculpt_aether_boiler_drum(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #19: Squat horizontal riveted bronze pressure-boiler tank on twin iron saddle cradles with top steam-whistle dome."""
    # Twin cast-iron horizontal boiler saddle cradle feet
    for sx in (-6.0, 6.0):
        sc.add_beveled_box((sx, 4.0, 0.0), (3.4, 4.6, 9.8), 0.65, M4, 1)
    # Fat horizontal riveted bronze boiler drum cylinder with hemispherical end-caps!
    sc.sculpt_capsule((-7.8, 10.6, 0.0), (7.8, 10.6, 0.0), 6.2, 6.2, M1, 2, flat_caps=False, relief=RELIEF_FLUTED_ARMOR)
    for rx in (-5.6, 0.0, 5.6):
        sc.add_ring_torus((rx, 10.6, 0.0), 6.4, 0.95, M2, 3, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    # Top domed brass steam-collector turret & side whistle pipe
    sc.sculpt_capsule((-1.4, 16.0, 0.0), (-1.4, 21.6, 0.0), 3.0, 2.8, M2, 4, flat_caps=True)
    sc.add_ring_torus((-1.4, 21.4, 0.0), 3.3, 0.8, M4, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((4.2, 16.0, 0.0), (4.2, 22.8, 0.0), 1.3, 1.5, M2, 6, flat_caps=True)
    # Glowing amber boiler furnace sight-glass porthole on front belly!
    sc.add_ring_torus((0.0, 10.6, 6.0), 3.4, 0.95, M4, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 10.6, 6.5), (2.8, 2.8, 1.6), M3, 8, n_sides=8)


def _sculpt_sky_sextant_arc(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #20: Horizontal curved graduated brass protractor arc-rail & sliding silver vernier caliper carriage (NO triangular A-frame!)."""
    # Wide flat horizontal-bowed 140-degree graduated brass arc-rail lying low across the frame
    sc.add_ring_torus((0.0, 21.0, 0.0), 12.6, 2.2, M1, 1, arc_rad=math.radians(130.0), start_rad=math.radians(-155.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Thick mahogany base chord bar bridging the two brass end-stops
    sc.add_beveled_box((0.0, 12.4, -0.6), (20.4, 3.4, 3.8), 0.7, M4, 2)
    for sx in (-9.6, 9.6):
        sc.add_beveled_box((sx, 12.6, 0.2), (3.4, 5.2, 4.6), 0.65, M2, 3)
    # Central riveted silver vernier slider carriage clamped squarely onto the bottom curve + glowing sapphire vernier prism!
    sc.add_beveled_box((2.2, 9.4, 1.2), (6.4, 5.8, 5.2), 0.75, M2, 4)
    sc.add_faceted_gem((2.2, 9.4, 4.0), (2.9, 2.9, 2.1), M3, 5, n_sides=8)
    # Horizontal micrometer calibration drum & glowing sapphire index bead on left rail
    sc.sculpt_capsule((-6.2, 16.0, 0.8), (-1.4, 16.0, 0.8), 1.65, 1.65, M1, 6)
    sc.add_faceted_gem((-6.8, 16.0, 2.2), (2.2, 2.2, 1.8), M3, 7, n_sides=6)


def _sculpt_gale_bellows_duct(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #21: Flared trapezoidal bronze ram-air jet intake scoop with oak side-handles & roaring gale-emerald venturi mouth."""
    rm = rot_z(-14.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    # Wide flared rectangular-octagonal bronze ram-air funnel hood (wide intake at +X, tapered exhaust nozzle at -X!)
    sc.add_beveled_box(_xf((2.6, 0.0, 0.0)), (11.6, 11.4, 10.6), 1.1, M1, 1, rot_mat=rm @ rot_z(-90.0), relief=RELIEF_FLUTED_ARMOR, top_scale=1.32)
    sc.add_beveled_box(_xf((-6.6, 0.0, 0.0)), (7.4, 6.2, 6.4), 0.85, M4, 2, rot_mat=rm)
    # Twin carved oak thrust-control levers projecting on top & bottom shoulders
    sc.sculpt_capsule(_xf((-2.2, 6.4, 0.0)), _xf((-6.8, 8.8, 0.0)), 1.35, 1.15, M2, 3, relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_capsule(_xf((-2.2, -6.4, 0.0)), _xf((-6.8, -8.8, 0.0)), 1.35, 1.15, M2, 4, relief=RELIEF_WOOD_PLANKS)
    # Flanged intake lip & roaring glowing gale-emerald air-compression throat inside mouth (+X)!
    sc.add_ring_torus(_xf((8.2, 0.0, 0.0)), 6.0, 1.15, M4, 5, rot_mat=rm @ rot_y(90.0), n_seg=8, n_sides=6)
    sc.add_faceted_gem(_xf((8.6, 0.0, 0.0)), (2.4, 4.4, 4.4), M3, 6, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem(_xf((-10.6, 0.0, 0.0)), (2.2, 2.4, 2.4), M3, 7, rot_mat=rm, n_sides=6)


def _sculpt_tempest_transformer_cell(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #22: Twin vertical ribbed obsidian-steel storm transformer drums bridged by copper busbar & violet arc lightning."""
    # Heavy bolted brass & steel deck insulator plinth
    sc.add_beveled_box((0.0, 3.8, 0.0), (20.2, 3.6, 9.6), 0.8, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    # Twin vertical high-voltage transformer drums flanking center!
    for sx, pid in ((-5.4, 2), (5.4, 3)):
        sc.sculpt_capsule((sx, 5.4, 0.0), (sx, 17.6, 0.0), 3.6, 3.6, M1, pid, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (7.8, 11.4, 15.0):
            sc.add_ring_torus((sx, ry, 0.0), 4.1, 0.9, M2, pid + 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        sc.add_crystal_prism((sx, 18.0, 0.0), (0.0, 1.0, 0.0), 4.6, 1.75, M4, pid + 4, n_sides=6)
    # Horizontal copper shunt busbar + crackling violet high-voltage plasma arc bridging the twin spikes!
    sc.sculpt_capsule((-5.4, 11.4, 3.4), (5.4, 11.4, 3.4), 1.15, 1.15, M2, 8)
    arc = [(-5.4, 22.0, 0.0), (-2.2, 19.6, 0.8), (0.0, 23.4, 0.2), (2.2, 19.8, -0.4), (5.4, 22.0, 0.0)]
    sc.add_spline_tube(arc, [0.95, 1.15, 1.35, 1.15, 0.95], [0.85, 1.0, 1.2, 1.0, 0.85], M3, 9, n_rings=16, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 4.0), (2.8, 2.8, 1.8), M3, 10, n_sides=8)


def _sculpt_cloud_distiller_alembic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #23: Tripod copper sky-alchemist retort kettle on left with high arched swan-neck tube dripping emerald elixir drop."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 6.4, 2.2, math.sin(la) * 5.8), (-2.4 + math.cos(la) * 4.0, 8.2, math.sin(la) * 3.8), 1.25, 1.35, M4, 1)
    # Ribbed hammered copper boiling alembic kettle on left
    sc.sculpt_ellipsoid((-2.6, 10.6, 0.0), (5.8, 5.4, 5.6), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for ry in (8.6, 12.4):
        sc.add_ring_torus((-2.6, ry, 0.0), 6.2, 0.95, M4, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-2.6, 16.4, 0.0), (4.3, 3.5, 4.3), M2, 4)
    # Tall sweeping silver vapor swan-neck arcing right into spiral cooling coil + glowing gale-emerald drop!
    bridge = [(-2.6, 19.6, 0.0), (2.4, 22.8, 0.0), (7.4, 19.4, 0.0), (7.4, 13.0, 0.0)]
    sc.add_spline_tube(bridge, [1.8, 1.5, 1.35, 1.15], [1.65, 1.35, 1.25, 1.05], M2, 5, n_rings=14, n_sides=8)
    for ry in (16.0, 13.4):
        sc.add_ring_torus((7.4, ry, 0.0), 2.6, 0.8, M1, 6, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((7.4, 9.0, 0.0), (2.8, 3.8, 2.8), M3, 7, n_sides=6)
    sc.add_faceted_gem((-2.6, 10.6, 5.6), (2.4, 2.6, 1.6), M3, 8, n_sides=6)


def _sculpt_aether_cargo_winch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #24: Heavy toothed brass airship winch crank drum spooling braided chain to a curved cargo grappling hook."""
    # Heavy A-frame deck winch bracket base
    sc.add_beveled_box((-2.2, 4.0, 0.0), (14.4, 3.4, 9.8), 0.75, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-7.4, 3.0):
        sc.add_beveled_box((sx, 11.4, 0.0), (2.6, 12.2, 8.8), 0.65, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Horizontal ribbed steel cable winding drum + large toothed brass ratchet gear wheel on left!
    sc.sculpt_capsule((-6.2, 12.2, 0.0), (1.8, 12.2, 0.0), 4.0, 4.0, M4, 3, flat_caps=True, relief=RELIEF_NEMES_STRIPES)
    sc.add_ring_torus((-8.6, 12.2, 0.0), 5.2, 1.25, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # L-shaped brass crank handle projecting to the left (-X)
    sc.sculpt_capsule((-8.6, 12.2, 0.0), (-8.6, 18.8, 0.0), 1.15, 1.15, M2, 5)
    sc.sculpt_capsule((-8.6, 18.8, 0.0), (-12.2, 18.8, 0.0), 1.35, 1.35, M2, 6, flat_caps=True)
    # Cable line extending right (+X) down to a bold J-curved steel cargo crane hook + glowing gold tension core!
    cable = [(-2.0, 16.0, 0.4), (5.6, 17.6, 0.6), (8.6, 13.8, 0.6)]
    sc.add_spline_tube(cable, [1.1, 1.05, 1.0], [1.0, 0.95, 0.9], M4, 7, n_rings=12, n_sides=6)
    hook = [(8.6, 13.8, 0.6), (11.2, 9.8, 0.6), (8.8, 6.2, 0.6), (5.6, 7.8, 0.6)]
    sc.add_spline_tube(hook, [1.45, 1.55, 1.35, 0.85], [1.25, 1.35, 1.15, 0.75], M2, 8, n_rings=12, n_sides=6)
    sc.add_faceted_gem((-2.2, 12.2, 4.4), (2.7, 2.7, 1.8), M3, 9, n_sides=8)
    sc.add_faceted_gem((8.6, 13.8, 2.0), (1.9, 1.9, 1.4), M3, 10, n_sides=6)


def _sculpt_barometric_filter_sieve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #25: Tilted circular brass planetary sifting pan with riveted side loop handles & 5 glowing violet storm-salt crystals."""
    rm = rot_x(30.0) @ rot_y(-14.0)
    # Circular riveted brass rimmed concave atmospheric sifting pan!
    sc.add_ring_torus((0.0, 12.2, 0.0), 8.4, 2.2, M1, 1, rot_mat=rm @ rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (8.2, 3.0, 8.2), M2, 2, local_rot=rm, relief=RELIEF_BROCADE)
    # Twin riveted silver side carry-handles arching out left & right
    for sx in (-1.0, 1.0):
        hdl = [(sx * 8.6, 12.0, 0.0), (sx * 11.8, 14.4, 0.0), (sx * 9.0, 16.8, 0.0)]
        sc.add_spline_tube(hdl, [1.35, 1.4, 1.2], [1.15, 1.2, 1.05], M4, 3, n_rings=10, n_sides=6)
    # 5 faceted glowing storm-violet barometric crystals settled inside the concave sieve pan!
    for cx, cz, rad in ((-3.4, 1.6, 2.3), (3.4, -1.6, 2.2), (0.0, 0.4, 3.2), (-2.6, -2.6, 1.9), (2.8, 2.4, 2.0)):
        p = rm @ (cx, 2.8, cz)
        sc.add_faceted_gem((float(p[0]), 11.6 + float(p[1]), float(p[2])), (rad, rad * 1.25, rad), M3, 4, n_sides=6)


def _sculpt_blueprint_skyship_drydock(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Wide horizontal oak drafting clipboard with brass T-square ruler & glowing cyan dirigible hull blueprint."""
    rm = rot_x(18.0) @ rot_y(-12.0)
    # Wide oak architect drafting board backing + flat parchment blueprint sheet (ZERO emissive on wood/parchment!)
    sc.add_beveled_box((0.0, 12.0, -1.2), (20.2, 13.6, 2.2), 0.55, M4, 1, rot_mat=rm, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 12.4, 0.2), (17.4, 11.2, 1.4), 0.35, M1, 2, rot_mat=rm)
    # Iconic brass drafting T-square clamped diagonally across the left/bottom edge!
    sc.add_beveled_box((-8.8, 12.0, 1.4), (2.6, 14.6, 1.8), 0.35, M2, 3, rot_mat=rm)
    sc.add_beveled_box((0.6, 7.6, 1.6), (17.2, 2.0, 1.5), 0.3, M2, 4, rot_mat=rm)
    # Raised glowing storm-cyan airship dirigible hull & keel schematic diagram!
    sc.sculpt_ellipsoid((0.6, 14.2, 1.4), (6.2, 2.8, 1.2), M3, 5, local_rot=rm)
    sc.add_beveled_box((0.6, 10.6, 1.4), (8.2, 1.4, 1.1), 0.25, M3, 6, rot_mat=rm)
    sc.add_faceted_gem((6.8, 14.2, 1.6), (2.0, 2.2, 1.2), M3, 7, rot_mat=rm, n_sides=4)


def _sculpt_blueprint_propeller_rig(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Tilted octagonal warm-leather & brass aviator dispatch cylinder tube with glowing golden winged-prop seal."""
    sc.sculpt_capsule((-8.2, 12.8, 0.0), (8.2, 12.8, 0.0), 4.5, 4.5, M1, 1, flat_caps=True, relief=RELIEF_BARK)
    for sx in (-8.4, 8.4):
        sc.sculpt_capsule((sx - 1.5, 12.8, 0.0), (sx + 1.5, 12.8, 0.0), 5.4, 5.4, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 12.8, 0.0), 5.8, 1.0, M4, 3, rot_mat=rot_y(90.0), n_seg=8, n_sides=6)
    sc.add_ring_torus((0.0, 12.8, 0.0), 4.9, 1.2, M2, 4, rot_mat=rot_y(90.0), n_seg=8, n_sides=6)
    # Winged lightning-gold wax-crystal skyship seal clasp locked dead-center!
    sc.add_faceted_gem((0.0, 12.8, 5.0), (3.4, 3.8, 2.2), M3, 5, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 2.6, 12.8, 4.8), (sx * 6.4, 14.8, 4.0), 1.2, 0.65, M2, 6)
    sc.add_ring_torus((-4.4, 18.4, 0.0), 2.3, 0.85, M2, 7, n_seg=14, n_sides=6)


def _sculpt_blueprint_tempest_beacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Open V-hinged navy-leather & brass captain's logbook folio projecting a glowing amber lighthouse ray."""
    rm_l = rot_y(24.0)
    rm_r = rot_y(-24.0)
    sc.add_beveled_box((-5.2, 11.4, 0.4), (9.8, 16.4, 2.8), 0.65, M1, 1, rot_mat=rm_l, relief=RELIEF_BROCADE)
    sc.add_beveled_box((5.2, 11.4, 0.4), (9.8, 16.4, 2.8), 0.65, M1, 2, rot_mat=rm_r, relief=RELIEF_BROCADE)
    # Inner dark night-sky chart pages inside the navy folio so amber lighthouse hologram pops boldly!
    sc.add_beveled_box((-4.8, 11.4, 1.6), (8.2, 14.4, 1.2), 0.3, M4, 3, rot_mat=rm_l)
    sc.add_beveled_box((4.8, 11.4, 1.6), (8.2, 14.4, 1.2), 0.3, M4, 4, rot_mat=rm_r)
    sc.sculpt_capsule((0.0, 3.8, -0.6), (0.0, 19.2, -0.6), 1.65, 1.65, M2, 5, flat_caps=True)
    for sx in (-9.0, 9.0):
        sc.add_beveled_box((sx, 18.4, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 6)
        sc.add_beveled_box((sx, 4.4, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 7)
    # Holographic glowing tempest-amber sky-lighthouse tower & twin beacon rays hovering above the open folio!
    sc.add_crystal_prism((0.0, 8.8, 3.8), (0.0, 1.0, 0.0), 10.6, 2.5, M3, 8, n_sides=6, tip_frac=0.35)
    sc.sculpt_capsule((-6.2, 16.8, 3.8), (6.2, 16.8, 3.8), 0.95, 0.95, M3, 9)
    sc.add_faceted_gem((0.0, 16.8, 4.4), (2.9, 2.9, 2.0), M3, 10, n_sides=8)


# ==============================================================================
# B. 16 BESPOKE 3D PIXEL-PBR CONSUMABLE SCULPTORS
#    Gimbal flasks, winged syringes, faceted decanters, hourglass ampoules,
#    twin-vial racks, dual-dome aviator basins, hipflasks, drum-canteens — ZERO chalices!
# ==============================================================================

def _sculpt_skyship_vitality_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #1 (+225 Máu): Round brass-caged ship's gimbal lantern-flask with equatorial brass meridian ribs & crimson fluid."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.4, 0.0), 4.8, 6.2, M1, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.8, 7.2), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.8, 1.05, M1, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ra), math.sin(ra)
        rib = [(cx * 5.2, 5.2, cz * 5.2), (cx * 7.9, 10.8, cz * 7.9), (cx * 3.4, 17.2, cz * 3.4)]
        sc.add_spline_tube(rib, [1.0, 1.05, 0.85], [0.85, 0.9, 0.75], M1, 4, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.7, 2.1, M4, 5, flat_caps=True)
    sc.add_ring_torus((0.0, 20.8, 0.0), 2.9, 0.85, M1, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.8, 0.0), 1.85, 2.35, M2, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_zephyr_vital_injector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #2 (+285 Máu): Winged-piston pneumatic aviator stim-syringe with thumb-ring plunger, crimson barrel & silver needle."""
    sc.add_ring_torus((0.0, 3.4, 0.0), 3.0, 1.05, M1, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.0, 0.0), (0.0, 9.4, 0.0), 1.9, 2.1, M2, 2)
    # Swept aviator wing finger-guard flange
    for sx in (-1.0, 1.0):
        wing = [(0.0, 9.4, 0.0), (sx * 4.8, 10.8, 0.0), (sx * 8.0, 9.2, 0.0)]
        sc.add_spline_tube(wing, [1.45, 1.35, 0.85], [1.25, 1.15, 0.75], M4, 3, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.0, 0.0), 3.9, 3.7, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (12.8, 16.4):
        sc.add_ring_torus((0.0, ry, 0.0), 4.3, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 3.4, 1.5, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 1.05, 0.55, M2, 7)


def _sculpt_cloud_mana_decanter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #1 (+210 Mana): Wide-shouldered hexagonal faceted sky-sapphire decanter with tall brass neck & oak cork."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.6, M1, 1)
    sc.add_faceted_gem((0.0, 10.0, 0.0), (8.2, 6.2, 7.6), M3, 2, n_sides=6)
    sc.add_ring_torus((0.0, 13.8, 0.0), 6.2, 1.2, M4, 3, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.sculpt_capsule((0.0, 14.6, 0.0), (0.0, 21.4, 0.0), 2.8, 2.1, M1, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.2, 0.0), 3.2, 0.9, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 24.8, 0.0), 1.9, 2.4, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_barometer_mana_ampoule(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #2 (+265 Mana): Hourglass twin-bulb glowing storm-cyan barometer ampoule caged in 3 brass struts with plumb tip."""
    sc.add_crystal_prism((0.0, 6.4, 0.0), (0.0, -1.0, 0.0), 4.4, 3.2, M1, 1, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 9.0, 0.0), (5.6, 4.0, 5.6), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 12.6, 0.0), 4.2, 1.0, M1, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.8, 0.0), (5.2, 3.8, 5.2), M3, 4, relief=RELIEF_GEL_CAUSTIC)
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.52
        rx, rz = math.cos(sa) * 6.0, math.sin(sa) * 6.0
        sc.sculpt_capsule((rx, 6.6, rz), (rx, 18.8, rz), 0.95, 0.95, M1, 5 + si)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 2.4, 2.0, M4, 8, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 9, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_dual_skyship_vials(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #1: Riveted brass skyship rack holding V-tilted crimson (M2) & cyan (M3) corked glass ampoules!"""
    sc.add_beveled_box((0.0, 3.6, 0.0), (17.4, 3.2, 7.2), 0.7, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 12.0, 0.0), (12.4, 2.2, 5.6), 0.5, M1, 2)
    for sx, mid, pid in ((-1.0, M2, 3), (1.0, M3, 4)):
        rm_v = rot_z(sx * -16.0)
        v_bot = (sx * 2.8, 5.2, 0.0)
        v_top = (sx * 6.8, 19.0, 0.0)
        sc.sculpt_capsule(v_bot, v_top, 3.4, 3.1, mid, pid, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        neck_top = (sx * 7.6, 21.8, 0.0)
        cork_top = (sx * 8.2, 24.2, 0.0)
        sc.sculpt_capsule(v_top, neck_top, 2.1, 1.8, M1, pid + 2, flat_caps=True)
        sc.add_ring_torus(neck_top, 2.35, 0.65, M1, pid + 4, rot_mat=rm_v @ rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_capsule(neck_top, cork_top, 1.6, 2.0, M4, pid + 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_dual_horizon_thermos(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #2: Low wide two-handled silver-navy aviator vessel brimming crimson (M4) + cyan (M3) domes!"""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.0, 0.0), 7.8, 6.6, M2, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 5.0, 0.0), 7.4, 1.15, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 9.8, 0.0), (9.6, 4.8, 7.6), M2, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.4, 0.0), 9.6, 1.35, M5, 4, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 8.2, 8.0, 0.0), (sx * 12.2, 12.2, 0.0), (sx * 11.0, 17.4, 0.0), (sx * 7.8, 15.6, 0.0)]
        sc.add_spline_tube(hdl, [1.55, 1.75, 1.4, 1.2], [1.3, 1.45, 1.15, 1.0], M1, 5, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 11.2, 17.4, 0.0), (1.75, 1.75, 1.75), M5, 6)
    # Brimming dual glowing sky-elixir pools: left CRIMSON (M4) + right CYAN (M3)!
    sc.sculpt_ellipsoid((-3.5, 13.8, 0.4), (4.6, 3.0, 5.2), M4, 7, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((3.5, 13.8, 0.4), (4.6, 3.0, 5.2), M3, 8, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((-3.6, 17.2, 0.4), (2.7, 3.2, 2.7), M4, 9, n_sides=8)
    sc.add_faceted_gem((3.6, 17.2, 0.4), (2.7, 3.2, 2.7), M3, 10, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (1.9, 4.8, 5.8), 0.45, M5, 11)


def _sculpt_stim_turbine_overdrive(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #1 (engineer_overdrive): Brass turbine-collar stim-syringe with T-plunger, lightning-gold plasma & copper needle."""
    sc.add_beveled_box((0.0, 2.8, 0.0), (9.8, 2.5, 3.8), 0.6, M4, 1)
    sc.sculpt_capsule((0.0, 4.0, 0.0), (0.0, 9.2, 0.0), 1.9, 1.9, M4, 2)
    sc.add_ring_torus((0.0, 9.4, 0.0), 5.4, 1.35, M1, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.sculpt_capsule((math.cos(ta) * 5.0, 9.4, math.sin(ta) * 5.0), (math.cos(ta) * 7.4, 9.4, math.sin(ta) * 7.4), 1.15, 0.9, M2, 4, flat_caps=True)
    sc.sculpt_capsule((0.0, 10.2, 0.0), (0.0, 18.8, 0.0), 4.1, 3.9, M3, 5, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (12.8, 16.4):
        sc.add_ring_torus((0.0, ry, 0.0), 4.4, 0.85, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 3.3, 1.45, M1, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 27.0, 0.0), 1.05, 0.55, M2, 8)


def _sculpt_elixir_zephyrus_surge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #2 (solar_surge): Bulbous navy-and-brass storm-dragon amphora with twin S-scroll wing handles & amber belt."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 5.8, 4.8, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.4, 7.2), M1, 2, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.6, 2.15, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 10.8, 7.0), (3.4, 4.0, 2.2), M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 6.8, 12.2, 0.0), (sx * 10.6, 16.6, 0.0), (sx * 8.4, 21.0, 0.0), (sx * 2.8, 19.6, 0.0)]
        sc.add_spline_tube(hdl, [1.45, 1.5, 1.25, 1.05], [1.2, 1.25, 1.05, 0.9], M2, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.2, 0.0), 2.7, 2.2, M1, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 2.8, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.4, 0.0), 1.85, 2.3, M4, 8, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_skyhull_ward(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #3 (titan_ward): Wide squat riveted steel-and-brass pilot hipflask with off-center corked spout & cyan sight."""
    sc.add_beveled_box((0.0, 9.2, 0.0), (17.6, 10.8, 6.4), 1.5, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 9.2, 0.0), (13.4, 7.6, 8.0), 1.2, M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((-7.8, 4.8, 3.8), (7.8, 13.6, 3.8), 1.2, 1.2, M2, 3)
    sc.sculpt_capsule((7.8, 4.8, 3.8), (-7.8, 13.6, 3.8), 1.2, 1.2, M2, 4)
    sc.add_ring_torus((0.0, 9.2, 4.2), 2.8, 0.88, M4, 5, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 3.6, 0.0), (18.2, 2.2, 7.2), 0.65, M2, 6)
    sc.add_beveled_box((0.0, 14.8, 0.0), (17.4, 2.2, 7.0), 0.65, M4, 7)
    sc.sculpt_capsule((4.2, 15.6, 0.0), (4.2, 19.8, 0.0), 2.4, 2.0, M3, 8, flat_caps=True)
    sc.add_ring_torus((4.2, 19.4, 0.0), 2.7, 0.8, M4, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((4.2, 19.8, 0.0), (4.2, 22.8, 0.0), 1.8, 2.2, M5, 10, flat_caps=True, relief=RELIEF_BARK)
    sc.add_ring_torus((-6.4, 16.8, 0.0), 2.2, 0.75, M2, 11, n_seg=12, n_sides=6)


def _sculpt_elixir_horizon_focus(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #4 (starlight_focus): Steeple-pyramid glowing sky-sapphire prism decanter in brass corner-struts & gem stopper."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (16.2, 2.8, 12.6), 0.75, M1, 1)
    sc.add_beveled_box((0.0, 10.4, 0.0), (15.0, 12.4, 12.2), 1.15, M3, 2, top_scale=0.26, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-7.0, 7.0):
        for sz in (-5.6, 5.6):
            sc.sculpt_capsule((sx, 4.4, sz), (sx * 0.28, 16.4, sz * 0.28), 1.0, 0.75, M1, 3)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.5, 2.0, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.6, 0.0), 2.8, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.6, 3.0, 2.6), M4, 6, n_sides=6)


def _sculpt_stim_cyclone_haste(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #5 (hyper_haste): Aerodynamic twin-airfoil emerald gale-jet stim-syringe with pull-ring & silver needle."""
    sc.add_ring_torus((0.0, 3.6, 0.0), 3.3, 1.1, M4, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 0.0), (0.0, 10.0, 0.0), 1.9, 2.1, M1, 2)
    sc.add_beveled_box((0.0, 10.2, 0.0), (10.2, 2.2, 4.2), 0.5, M4, 3)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.4, 0.0), 3.4, 3.2, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-1.0, 1.0):
        wing = [(sx * 4.4, 10.4, 0.0), (sx * 8.4, 15.8, 0.0), (sx * 5.8, 22.0, 0.0)]
        sc.add_spline_tube(wing, [1.5, 1.35, 0.9], [1.25, 1.1, 0.75], M2, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 22.2, 0.0), 2.9, 1.35, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.2, 0.0), (0.0, 26.2, 0.0), 1.0, 0.55, M1, 7)


def _sculpt_elixir_gale_aether(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #6 (aether_flow): Double-bulb calabash navigator's gourd flask cinched in copper belt with side loop & cork."""
    sc.sculpt_ellipsoid((0.0, 7.2, 0.0), (7.6, 5.2, 7.4), M3, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 11.8, 0.0), 5.0, 1.35, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.2, 0.0), (5.4, 4.0, 5.4), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 18.6, 0.0), 3.6, 0.9, M4, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sling = [(4.8, 11.8, 0.0), (8.6, 13.6, 0.0), (7.6, 17.6, 0.0), (3.8, 18.4, 0.0)]
    sc.add_spline_tube(sling, [1.1, 1.15, 1.05, 0.95], [0.95, 1.0, 0.9, 0.85], M1, 5, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 2.4, 2.0, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_storm_instinct(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #7 (void_instinct): Wide conical Erlenmeyer storm-glass flask spiraled by twin copper lightning bands & cork."""
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 16.4, 0.0), 8.2, 2.6, M3, 1, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 4.2, 0.0), 8.2, 1.2, M1, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for sx in (-1.0, 1.0):
        rib = [(sx * 7.6, 4.6, 1.6), (sx * 6.8, 9.8, 2.8), (sx * 4.4, 15.2, 1.8)]
        sc.add_spline_tube(rib, [1.35, 1.25, 1.0], [1.15, 1.05, 0.85], M1, 3, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.4, 0.0), 2.6, 2.2, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.0, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 24.8, 0.0), 1.9, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_tempest_hunter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #8 (void_hunter): Faceted diamond-cut octahedral storm-violet hunter flask in brass bezel collar & crystal stopper."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.65, M4, 1)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (8.0, 7.6, 6.4), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.1, 1.15, M1, 3, rot_mat=rot_z(45.0), n_seg=8, n_sides=6)
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 21.6, 0.0), 2.5, 2.1, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.2, 0.0), 2.9, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.5, 2.4, 2.5), M4, 6, n_sides=6)


def _sculpt_elixir_frostcloud_shield(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #9 (cryo_shield): Flat circular leather-wrapped aviator canteen with twin brass strap rings & ice-cyan shield boss."""
    sc.add_faceted_gem((0.0, 11.2, 0.0), (8.6, 8.4, 4.8), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.2, 1.35, M2, 2, n_seg=8, n_sides=6)
    for sx in (-8.8, 8.8):
        sc.add_ring_torus((sx, 14.8, 0.0), 2.1, 0.75, M2, 3, n_seg=12, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 11.2, 4.4), (4.8, 5.4, 2.0), M4, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 11.2, 5.6), (3.8, 4.4, 2.2), M3, 5, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.0, 0.0), 2.7, 2.2, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.85, 2.25, M5, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_thunder_fury(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #10 (fury): Squat riveted bronze engine-room battle-jug with single bold C-handle, amber porthole & cork."""
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 5.2, 0.0), 6.6, 7.4, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((-1.2, 10.6, 0.0), (7.8, 6.4, 7.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    hdl = [(5.2, 16.4, 0.0), (10.4, 15.8, 0.0), (10.8, 9.8, 0.0), (5.8, 7.4, 0.0)]
    sc.add_spline_tube(hdl, [1.65, 1.75, 1.65, 1.5], [1.4, 1.5, 1.4, 1.3], M5, 3, n_rings=14, n_sides=8)
    sc.add_ring_torus((-1.2, 10.6, 6.6), 4.0, 1.0, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((-1.2, 10.6, 7.2), (3.3, 3.7, 2.0), M3, 5, n_sides=6)
    sc.sculpt_capsule((-1.2, 16.4, 0.0), (-1.2, 21.4, 0.0), 3.0, 2.3, M5, 6, flat_caps=True)
    sc.add_ring_torus((-1.2, 21.0, 0.0), 3.0, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((-1.2, 21.6, 0.0), (-1.2, 24.6, 0.0), 1.9, 2.35, M4, 8, flat_caps=True, relief=RELIEF_BARK)


# ==============================================================================
# C. 10 BESPOKE 3D PIXEL-PBR SKYSHIP STRUCTURE SCULPTORS
#    Drydock forge, naval drafting desk, propeller crane bench, wind-blast furnace,
#    storm sky-altar, lighthouse pavilion, arrestor spire, cargo vault, turbine tower, rivet anvil!
# ==============================================================================

def _sculpt_skyship_drydock_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #1 (furnace): Broad stepped steel-and-stone skyship drydock forge with arched amber hearth & tall right brass stack."""
    rm = rot_y(14.0)
    sc.add_beveled_box((-0.6, 4.2, 0.0), (21.2, 4.8, 13.4), 0.85, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-0.6, 9.0, 0.0), (17.0, 5.2, 11.2), 0.8, M4, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-0.6, 13.4, 0.0), (12.8, 4.0, 9.0), 0.7, M1, 3, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Tall off-center riveted brass drydock smokestack funnel on right (+X)!
    sc.sculpt_capsule((5.4, 14.8, -1.0), (5.4, 24.4, -1.0), 2.8, 2.3, M2, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((5.4, 23.6, -1.0), 2.9, 0.8, M4, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((5.4, 25.0, -1.0), (2.2, 2.0, 2.2), M3, 6, n_sides=6)
    # Left-side brass keel-clamp forge shelf breaking symmetry
    sc.add_beveled_box((-8.8, 11.2, 0.8), (5.4, 4.2, 7.6), 0.6, M2, 7, rot_mat=rm)
    # Roaring amber-gold drydock firebox mouth dead-center!
    sc.add_beveled_box((-1.0, 7.4, 6.2), (8.4, 6.8, 2.4), 0.8, M2, 8, rot_mat=rm)
    sc.sculpt_ellipsoid((-1.0, 7.4, 6.8), (3.6, 3.2, 2.2), M3, 9)


def _sculpt_aero_drafting_bench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #2 (workbench): Wide two-bay mahogany aerodynamic drafting desk with parchment hull chart, mini propeller & lamp."""
    rm = rot_y(14.0)
    for sx in (-7.4, 7.4):
        sc.add_beveled_box((sx, 6.8, 0.0), (3.2, 10.6, 9.8), 0.55, M5, 1, rot_mat=rm)
    sc.add_beveled_box((0.0, 4.4, 0.0), (15.4, 2.0, 7.4), 0.45, M5, 2, rot_mat=rm)
    sc.add_beveled_box((0.0, 12.6, 0.0), (20.6, 3.2, 12.4), 0.75, M1, 3, rot_mat=rm @ rot_x(10.0), relief=RELIEF_WOOD_PLANKS)
    # Left bay: Unrolled cream parchment hull schematic; Right bay: Miniature brass wind-tunnel propeller rig!
    sc.add_beveled_box((-3.8, 14.8, 0.8), (8.8, 1.4, 8.2), 0.3, M4, 4, rot_mat=rm @ rot_x(10.0))
    sc.sculpt_capsule((5.2, 14.0, 0.8), (5.2, 18.8, 0.8), 1.1, 1.1, M2, 5, flat_caps=True)
    sc.add_ring_torus((5.2, 18.8, 1.4), 2.8, 0.65, M2, 6, rot_mat=rm, n_seg=14, n_sides=6)
    # Arched brass navigator desk lamp casting bright storm-cyan light!
    arm = [(-7.4, 14.2, -3.2), (-6.8, 22.6, -2.4), (-1.4, 22.6, -0.4)]
    sc.add_spline_tube(arm, [1.25, 1.15, 1.0], [1.15, 1.05, 0.9], M2, 7, n_rings=12, n_sides=6)
    sc.add_faceted_gem((-1.0, 21.4, -0.2), (2.7, 2.2, 2.7), M3, 8, n_sides=8)


def _sculpt_propeller_assembly_table(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #3 (workbench): Armored dark-steel propeller assembly table with chuck vise, twin gold cells & overhead crane jib."""
    rm = rot_y(12.0)
    for sx in (-7.4, 6.6):
        sc.add_beveled_box((sx, 6.4, 0.0), (3.4, 9.6, 10.0), 0.55, M1, 1, rot_mat=rm)
    sc.add_beveled_box((-0.4, 4.2, 0.0), (14.6, 2.0, 8.8), 0.45, M4, 2, rot_mat=rm)
    sc.add_beveled_box((-0.4, 11.6, 0.0), (19.8, 3.0, 11.6), 0.75, M1, 3, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Left bay: Clamped brass propeller blade in heavy chuck vise; Right bay: Twin glowing lightning-gold power cells!
    sc.add_beveled_box((-4.6, 14.4, 1.8), (5.4, 3.0, 4.4), 0.5, M4, 4, rot_mat=rm)
    sc.add_beveled_box((-3.8, 16.2, 1.8), (8.2, 1.6, 2.4), 0.35, M2, 5, rot_mat=rm @ rot_z(12.0))
    for cx in (4.8, 7.6):
        sc.sculpt_capsule((cx, 13.0, 1.0), (cx, 17.8, 1.0), 1.65, 1.65, M3, 6, flat_caps=True)
        sc.add_ring_torus((cx, 15.6, 1.0), 1.9, 0.55, M4, 7, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    gantry = [(-7.8, 12.6, -2.8), (-7.8, 22.8, -2.8), (1.8, 22.8, -0.8)]
    sc.add_spline_tube(gantry, [1.55, 1.45, 1.3], [1.45, 1.35, 1.2], M2, 8, n_rings=14, n_sides=6)
    sc.sculpt_capsule((1.8, 18.8, -0.8), (1.8, 22.8, -0.8), 0.8, 0.8, M4, 9)
    sc.add_faceted_gem((1.8, 17.8, -0.8), (2.4, 2.5, 2.4), M3, 10, n_sides=8)


def _sculpt_windblast_furnace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #4 (furnace): Heavy cylindrical smelting crucible flanked by twin flaring brass wind-intake blast horns."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (19.6, 3.6, 12.2), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 10.6, 0.0), (10.6, 11.4, 9.4), 1.0, M4, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 10.6, 4.6), (3.8, 4.2, 2.0), M3, 3)
    sc.sculpt_capsule((0.0, 16.0, 0.0), (0.0, 22.4, 0.0), 3.6, 4.4, M4, 4, flat_caps=True)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (3.4, 2.8, 3.4), M3, 5, n_sides=8)
    # Twin symmetrical flaring brass turbine wind-blast intake horns left & right!
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.8, 6.2, 0.0), (sx * 9.8, 22.6, 0.0), 2.3, 2.7, M2, 6, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx * 9.6, 22.0, 0.0), 3.1, 0.8, M1, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_capsule((sx * 6.8, 14.4, 1.6), (sx * 2.2, 18.6, 1.6), 0.95, 0.75, M3, 8)


def _sculpt_tempest_sky_altar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #5 (workbench): Four-legged cloud-stone & navy-draped storm altar with corner spires & floating gale-emerald rune."""
    rm = rot_y(12.0)
    for sx in (-7.2, 7.2):
        for sz in (-4.0, 4.0):
            sc.add_beveled_box((sx, 6.2, sz), (3.6, 9.2, 3.4), 0.55, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 11.4, 0.0), (20.4, 3.4, 12.2), 0.8, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Draped navy-blue sky-banner altar apron across front!
    sc.add_beveled_box((0.0, 10.0, 5.6), (15.8, 4.4, 1.6), 0.45, M2, 3, rot_mat=rm, relief=RELIEF_BROCADE)
    # Twin corner pointed brass lightning-rod spires framing a levitating gale-emerald rune diamond!
    for sx in (-7.6, 7.6):
        sc.add_crystal_prism((sx, 12.8, 0.0), (0.0, 1.0, 0.0), 7.8, 1.85, M4, 4, n_sides=4)
    sc.add_beveled_box((0.0, 18.6, 0.0), (7.4, 7.6, 2.8), 0.7, M3, 5, rot_mat=rot_z(45.0))
    sc.add_ring_torus((0.0, 18.6, 0.0), 5.6, 0.85, M4, 6, rot_mat=rot_x(78.0), n_seg=18, n_sides=6)


def _sculpt_cloud_lighthouse_beacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #6 (torch_brazier): Octagonal stone-and-brass sky-lighthouse pavilion with cupola roof & suspended gold Fresnel core."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (17.6, 3.2, 15.2), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.2, 0.0), (14.2, 3.0, 12.2), 0.7, M4, 2)
    for sx in (-5.0, 5.0):
        for sz in (-4.4, 4.4):
            sc.sculpt_capsule((sx, 7.6, sz), (sx, 19.6, sz), 1.55, 1.35, M2, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
            sc.add_ring_torus((sx, 19.0, sz), 1.9, 0.6, M4, 4, rot_mat=rot_x(90.0), n_seg=10, n_sides=6)
    # Stepped brass gallery balcony + pointed copper lighthouse cupola roof!
    sc.add_beveled_box((0.0, 21.0, 0.0), (15.6, 2.8, 13.6), 0.7, M2, 5, top_scale=1.10)
    sc.add_beveled_box((0.0, 23.8, 0.0), (10.6, 3.4, 9.2), 0.55, M4, 6, top_scale=0.18)
    # Blazing lightning-gold Fresnel lighthouse beacon crystal suspended dead-center!
    sc.add_faceted_gem((0.0, 13.6, 0.0), (4.4, 5.8, 4.4), M3, 7, n_sides=8)


def _sculpt_lightning_arrestor_spire(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #7 (torch_brazier): Twin-dish skyship lightning-arrestor relay mast with twin copper collector dishes & cyan tip."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.4, 3.6, 11.2), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.8, 0.0), (10.4, 4.0, 8.0), 0.75, M1, 2, top_scale=0.80)
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 22.8, 0.0), 2.1, 1.25, M1, 3)
    sc.add_ring_torus((0.0, 15.2, 0.0), 3.6, 0.9, M2, 4, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 0.0), (2.9, 3.5, 2.9), M3, 5, n_sides=8)
    sc.sculpt_capsule((-8.2, 15.2, 0.0), (8.2, 15.2, 0.0), 1.2, 1.2, M2, 6)
    for sx, ang in ((-1.0, 28.0), (1.0, -28.0)):
        sc.add_ring_torus((sx * 8.6, 16.4, 0.6), 4.2, 1.15, M2, 7, rot_mat=rot_y(sx * 36.0) @ rot_z(ang), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 8.4, 16.4, 1.4), (2.4, 2.4, 1.9), M3, 8, n_sides=6)


def _sculpt_airship_cargo_vault(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #8 (wall_pillar): Wide armored navy-steel & oak airship cargo strongbox vault with double doors & sapphire lock."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (20.0, 3.4, 10.6), 0.75, M2, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (18.6, 15.8, 9.2), 1.1, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 21.2, 0.0), (20.4, 3.2, 11.2), 0.75, M2, 3, top_scale=1.08)
    for sx in (-4.4, 4.4):
        sc.add_beveled_box((sx, 12.4, 4.4), (7.2, 12.2, 1.8), 0.45, M4, 4, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 12.4, 5.4), (15.4, 2.6, 1.8), 0.45, M2, 5)
    sc.add_faceted_gem((0.0, 12.4, 6.4), (3.2, 3.8, 1.8), M3, 6, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 5.4), (0.0, 18.2, 5.4), 1.0, 1.0, M3, 7)


def _sculpt_gale_turbine_generator(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #9 (wall_pillar): Battered stone-and-steel wind-generator tower crowned with spinning 4-blade brass rotor & violet shaft."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (17.6, 3.6, 11.4), 0.8, M4, 1)
    sc.add_beveled_box((0.0, 11.2, 0.0), (12.4, 13.6, 8.8), 0.95, M1, 2, top_scale=0.68, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_capsule((0.0, 6.0, 4.6), (0.0, 16.4, 4.6), 1.7, 1.5, M3, 3, flat_caps=True)
    # Bold horizontal spinning brass turbine nacelle & 4-blade cross-rotor crowning the tower (y=19.8)!
    sc.sculpt_capsule((0.0, 19.6, -4.4), (0.0, 19.6, 4.4), 2.8, 2.6, M4, 4, flat_caps=True)
    for bi in range(4):
        ba = bi * math.pi * 0.5 + math.pi * 0.25
        bx, by = math.cos(ba) * 6.8, math.sin(ba) * 6.8
        sc.add_beveled_box((bx * 0.65, 19.6 + by * 0.65, 4.6), (7.6, 2.4, 1.6), 0.4, M2, 5 + bi, rot_mat=rot_z(math.degrees(ba)))
    sc.add_faceted_gem((0.0, 19.6, 5.8), (2.7, 2.7, 2.0), M3, 9, n_sides=8)


def _sculpt_brass_rivet_anvil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #10 (workbench): Heavy double-horned navy-steel & brass airship anvil on timber plinth with amber rune & hammer."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.8, 4.4, 11.2), 0.8, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 9.2, 0.0), (11.2, 6.8, 7.6), 0.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 14.8, 0.0), (16.4, 5.4, 8.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 17.6, 0.0), (15.8, 1.8, 8.0), 0.4, M2, 4)
    sc.sculpt_capsule((-6.4, 15.0, 0.0), (-13.6, 16.0, 0.0), 3.0, 1.05, M2, 5, flat_caps=False)
    sc.add_beveled_box((9.6, 15.6, 0.0), (5.2, 3.8, 6.8), 0.55, M2, 6)
    sc.add_faceted_gem((0.0, 9.4, 4.2), (3.2, 2.2, 1.6), M3, 7, n_sides=6)
    sc.sculpt_capsule((-3.2, 19.6, 0.4), (5.4, 24.4, 0.4), 1.15, 1.15, M4, 8)
    sc.add_beveled_box((5.2, 24.0, 0.4), (3.8, 5.4, 3.6), 0.6, M2, 9, rot_mat=rot_z(-32.0))


# ==============================================================================
# D. 2 BOSS ZEPHYRUS SUMMONS & 8 BESPOKE BOSS ZEPHYRUS RELIC SCULPTORS
# ==============================================================================

def _sculpt_summon_s21_tempest_horn(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Summon #1: Sweeping J-curved banded storm-dragon war-horn with brass acoustic rings & blazing cyan bell vortex!"""
    # Dramatic curved tapered dragon-horn body curving from lower-left mouthpiece up-and-right to wide acoustic bell!
    horn = [(-9.4, 5.4, 0.4), (-6.8, 3.2, 0.6), (-1.2, 4.4, 0.6), (4.6, 9.8, 0.2), (8.2, 17.6, -0.2)]
    sc.add_spline_tube(horn, [1.35, 1.95, 2.85, 4.05, 5.4], [1.25, 1.8, 2.65, 3.8, 5.0], M1, 1, relief=RELIEF_SCALES, n_rings=22, n_sides=10)
    # Turned ivory mouthpiece funnel at lower-left (-X)
    sc.sculpt_capsule((-11.2, 7.2, 0.4), (-9.0, 5.0, 0.4), 2.1, 1.25, M4, 2, flat_caps=True)
    # 3 heavy riveted burnished-brass acoustic bands cinching the curving horn!
    sc.add_ring_torus((-2.8, 3.8, 0.6), 3.1, 0.95, M2, 3, rot_mat=rot_y(78.0) @ rot_x(20.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((3.4, 8.6, 0.3), 4.3, 1.05, M2, 4, rot_mat=rot_z(48.0) @ rot_x(84.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((8.0, 17.4, -0.2), 5.6, 1.35, M2, 5, rot_mat=rot_z(-24.0) @ rot_x(82.0), n_seg=18, n_sides=8)
    # Twin brass dragon-fang carrying loops along inner curve
    sc.add_ring_torus((-1.6, 8.8, 0.6), 2.2, 0.72, M2, 6, n_seg=12, n_sides=6)
    # Blazing storm-cyan acoustic resonance crystal bursting from the flared horn bell (+X/+Y)!
    sc.add_faceted_gem((9.0, 19.4, -0.2), (4.2, 4.2, 4.2), M3, 7, n_sides=8)
    sc.add_crystal_prism((8.6, 19.0, -0.2), (0.38, 0.92, 0.0), 6.0, 2.2, M3, 8, n_sides=6, tip_frac=0.52)


def _sculpt_summon_s21_skyship_beacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Summon #2: Hanging caged hexagonal brass skyship signal lantern with arched bail handle, vents & blazing gold core."""
    # Stepped hexagonal brass lantern base foot
    sc.add_beveled_box((0.0, 3.4, 0.0), (12.8, 3.0, 12.2), 0.75, M4, 1, top_scale=0.82)
    sc.add_ring_torus((0.0, 5.2, 0.0), 6.0, 1.05, M1, 2, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    # Blazing lightning-gold Fresnel storm-signal beacon lens core inside cage!
    sc.add_faceted_gem((0.0, 11.4, 0.0), (5.2, 5.8, 5.2), M3, 3, n_sides=6)
    # 4 heavy angled brass lantern protective cage guard bars + equatorial rib
    sc.add_ring_torus((0.0, 11.4, 0.0), 6.4, 0.85, M1, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for bi in range(4):
        ba = bi * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ba) * 6.0, math.sin(ba) * 6.0
        sc.sculpt_capsule((cx, 5.2, cz), (cx * 0.92, 17.6, cz * 0.92), 0.95, 0.95, M1, 5 + bi)
    # Flared vented copper storm-hood cap + towering curved brass bail carry-handle arching to y=25.4!
    sc.add_beveled_box((0.0, 18.6, 0.0), (13.4, 3.2, 12.6), 0.75, M2, 9, top_scale=0.42, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.4, 0.0), 4.8, 1.1, M1, 10, arc_rad=math.pi, start_rad=0.0, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (2.2, 2.2, 2.2), M3, 11, n_sides=6)


def _sculpt_relic_zephyrus_storm_crown(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Relic #1: Grand 5-horn swept storm-dragon brass & azure circlet crown with dragon wing crests & cyan crystal."""
    rm = rot_x(16.0)
    sc.add_ring_torus((0.0, 7.2, 0.0), 8.2, 2.1, M1, 1, rot_mat=rm @ rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.2, 0.0), 7.8, 1.15, M2, 2, rot_mat=rm @ rot_x(90.0), n_seg=20, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 11.2, -0.4), (6.6, 4.4, 6.2), M4, 3, relief=RELIEF_SCALES)
    # 5 towering storm-dragon horns curving boldly skyward from the circlet!
    spires = [
        (0.0, 6.8, 15.6, 2.2),
        (-5.2, 4.8, 12.2, 1.85),
        (5.2, 4.8, 12.2, 1.85),
        (-8.2, -0.8, 10.6, 1.7),
        (8.2, -0.8, 10.6, 1.7),
    ]
    for si, (sx, sz, sh, sr) in enumerate(spires):
        sc.add_crystal_prism((sx, 8.6, sz), (sx * 0.05, 0.99, sz * 0.02), sh, sr, M2 if si == 0 else M1, 4 + si, n_sides=4, tip_frac=0.45)
    # Blazing storm-cyan dragon-eye sovereign crystal centered on crown brow!
    sc.add_faceted_gem((0.0, 14.8, 6.4), (3.4, 4.4, 2.4), M3, 9, n_sides=6)
    for sx in (-4.8, 4.8):
        sc.add_faceted_gem((sx, 11.6, 5.6), (1.8, 2.2, 1.5), M3, 10, n_sides=6)


def _sculpt_relic_skyship_golden_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Relic #2: Iconic 8-spoke circular golden-brass skyship captain's helm wheel with protruding mahogany handles."""
    # Bold outer turned golden-brass captain's wheel rim & inner hub ring
    sc.add_ring_torus((0.0, 12.6, 0.0), 7.4, 1.65, M1, 1, n_seg=24, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.6, 0.0), 3.2, 1.25, M4, 2, n_seg=18, n_sides=6)
    # 8 turned mahogany spoke handles piercing through the rim and protruding cleanly OUTSIDE the wheel!
    for si in range(8):
        sa = si * math.tau / 8.0
        ca, sa_s = math.cos(sa), math.sin(sa)
        sc.sculpt_capsule((ca * 2.2, 12.6 + sa_s * 2.2, 0.0), (ca * 11.4, 12.6 + sa_s * 11.4, 0.0), 1.15, 0.95, M2, 3 + si, flat_caps=False, relief=RELIEF_WOOD_PLANKS)
        sc.sculpt_ellipsoid((ca * 11.4, 12.6 + sa_s * 11.4, 0.0), (1.35, 1.35, 1.35), M1, 11 + si)
    # Glowing tempest-amber compass-rose hub jewel blazing at dead-center of the steering wheel!
    sc.add_faceted_gem((0.0, 12.6, 1.4), (3.2, 3.2, 2.4), M3, 19, n_sides=8)
    sc.add_faceted_gem((0.0, 12.6, -1.4), (2.6, 2.6, 1.8), M3, 20, n_sides=8)


def _sculpt_relic_cyclone_dragon_heart(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Relic #3: Sculpted faceted storm-dragon heart core bound in twin sweeping silver wind-ribbons & emerald nucleus."""
    # Organic tapered anatomical dragon-heart chambers sculpted in azure-navy scales!
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (7.0, 8.2, 6.2), M1, 1, relief=RELIEF_SCALES)
    sc.add_crystal_prism((0.0, 6.0, 0.0), (0.0, -1.0, 0.0), 4.6, 4.4, M4, 2, n_sides=6, tip_frac=0.72)
    # Twin curving dragon aorta-vessel crowns arching atop the heart!
    sc.add_spline_tube([(-3.2, 17.6, 0.0), (-5.2, 22.6, 0.4), (-2.4, 24.4, 0.4)], [2.1, 1.7, 1.3], [1.9, 1.5, 1.15], M4, 3, n_rings=12, n_sides=8)
    sc.add_spline_tube([(2.8, 17.8, 0.0), (5.4, 22.0, -0.2), (7.6, 20.4, -0.2)], [1.9, 1.55, 1.2], [1.7, 1.4, 1.05], M4, 4, n_rings=12, n_sides=8)
    # Twin sweeping silver cyclone arterial ribbons wrapping diagonally around the heart!
    rib1 = [(-7.8, 8.6, 3.2), (-2.4, 13.8, 6.6), (4.6, 15.8, 4.8), (8.2, 11.8, -1.2)]
    sc.add_spline_tube(rib1, [1.15, 1.35, 1.25, 0.95], [1.0, 1.15, 1.05, 0.85], M2, 5, n_rings=14, n_sides=6)
    rib2 = [(-7.2, 15.2, 2.4), (-1.4, 9.6, 6.6), (5.4, 8.4, 4.4), (7.8, 13.6, -1.4)]
    sc.add_spline_tube(rib2, [1.1, 1.3, 1.2, 0.95], [0.95, 1.1, 1.0, 0.85], M2, 6, n_rings=14, n_sides=6)
    # Blazing gale-emerald storm-dragon core diamond pulsing right through the heart chamber!
    sc.add_faceted_gem((0.0, 12.2, 5.2), (3.6, 4.4, 2.8), M3, 7, n_sides=8)
    sc.add_faceted_gem((0.0, 12.2, -5.0), (2.8, 3.4, 2.0), M3, 8, n_sides=8)


def _sculpt_relic_tempest_weathervane(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Relic #4: Classic tall skyship rooftop weathervane with N-E-S-W compass crossbars & horizontal dragon-arrow."""
    # Stepped dark-steel roof cupola mount & tall fluted vertical weathervane spindle
    sc.add_beveled_box((0.0, 3.0, 0.0), (11.2, 3.0, 10.2), 0.75, M2, 1, top_scale=0.65)
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 22.6, 0.0), 1.55, 1.25, M2, 2, flat_caps=True)
    # Orthogonal N-E-S-W brass compass directional crossbars mid-mast!
    sc.sculpt_capsule((-8.2, 11.4, 0.0), (8.2, 11.4, 0.0), 1.15, 1.15, M1, 3)
    sc.sculpt_capsule((0.0, 11.4, -7.2), (0.0, 11.4, 7.2), 1.15, 1.15, M1, 4)
    for sx in (-8.6, 8.6):
        sc.add_faceted_gem((sx, 11.4, 0.0), (1.8, 2.4, 1.6), M4, 5, n_sides=4)
    # Iconic wide horizontal dragon-head wind-arrow pointer mounted across top (y=20.0)!
    sc.sculpt_capsule((-10.2, 20.0, 0.0), (9.6, 20.0, 0.0), 1.45, 1.45, M1, 6)
    sc.add_crystal_prism((8.6, 20.0, 0.0), (1.0, 0.0, 0.0), 5.6, 3.1, M1, 7, n_sides=4, tip_frac=0.72)
    # Swept glowing lightning-gold dragon-tail wind vane fin at left (-X) + center beacon orb!
    sc.add_beveled_box((-8.4, 20.8, 0.0), (6.4, 6.8, 2.2), 0.55, M3, 8, rot_mat=rot_z(18.0))
    sc.add_faceted_gem((0.0, 20.0, 0.0), (3.2, 3.2, 3.2), M3, 9, n_sides=8)


def _sculpt_relic_cloud_anchor_crest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Relic #5: Heavy heraldic fluked steel-and-brass skyship anchor with oak cross-stock, mooring ring & sapphire gem."""
    # Top heavy forged brass mooring shackle ring (y=22.4)
    sc.add_ring_torus((0.0, 22.4, 0.0), 3.1, 1.05, M2, 1, n_seg=16, n_sides=6)
    # Horizontal timber-and-brass anchor cross-stock bar just beneath the ring!
    sc.add_beveled_box((0.0, 18.2, 0.0), (14.4, 2.8, 3.4), 0.55, M4, 2, relief=RELIEF_WOOD_PLANKS)
    for sx in (-6.6, 6.6):
        sc.add_beveled_box((sx, 18.2, 0.0), (2.0, 3.4, 4.0), 0.4, M2, 3)
    # Heavy vertical forged dark-steel anchor shank descending to curved crescent crown!
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 19.6, 0.0), 2.15, 1.75, M1, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Sweeping U-shaped twin anchor arms ending in broad pointed brass grappling flukes!
    arms = [(-10.2, 11.4, 0.0), (-7.8, 6.2, 0.0), (0.0, 3.6, 0.0), (7.8, 6.2, 0.0), (10.2, 11.4, 0.0)]
    sc.add_spline_tube(arms, [1.5, 2.0, 2.35, 2.0, 1.5], [1.3, 1.75, 2.05, 1.75, 1.3], M1, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 9.8, 10.6, 0.0), (sx * 0.35, 0.94, 0.0), 4.6, 2.4, M2, 6, n_sides=4, tip_frac=0.65)
    # Luminous sky-sapphire wind-anchor crest diamond set boldly at the anchor crown!
    sc.add_faceted_gem((0.0, 7.6, 2.4), (3.2, 3.8, 2.2), M3, 7, n_sides=8)
    sc.add_faceted_gem((0.0, 7.6, -2.2), (2.6, 3.0, 1.6), M3, 8, n_sides=8)


def _sculpt_relic_aether_anemometer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Relic #6: Precision 3-arm rotating hemispherical brass wind-cup anemometer on steel dial pedestal with cyan gauge."""
    # Stepped navy-steel wind-speed gauge pedestal housing
    sc.add_beveled_box((0.0, 4.8, 0.0), (12.2, 5.6, 8.6), 0.95, M4, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.82)
    sc.add_ring_torus((0.0, 5.0, 4.2), 3.2, 0.85, M2, 2, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 5.0, 4.7), (2.6, 2.6, 1.5), M3, 3, n_sides=8)
    # Tall polished silver vertical anemometer spindle rising to rotor hub (y=19.2)!
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 20.6, 0.0), 1.65, 1.35, M1, 4, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 18.8, 0.0), (3.0, 2.6, 3.0), M2, 5)
    sc.add_faceted_gem((0.0, 21.8, 0.0), (2.3, 2.6, 2.3), M3, 6, n_sides=8)
    # 3 radial horizontal silver spoke arms holding chunky hemispherical brass wind-catcher cups!
    for ci in range(3):
        ca = ci * math.tau / 3.0 + 0.35
        cx, cz = math.cos(ca) * 9.0, math.sin(ca) * 9.0
        sc.sculpt_capsule((0.0, 18.8, 0.0), (cx, 18.8, cz), 0.95, 0.95, M1, 7 + ci)
        sc.sculpt_ellipsoid((cx, 18.8, cz), (3.1, 3.2, 2.8), M2, 10 + ci, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((cx, 18.8, cz), 3.0, 0.72, M4, 13 + ci, rot_mat=rot_y(math.degrees(-ca)), n_seg=14, n_sides=6)
        sc.add_faceted_gem((cx, 18.8, cz), (1.8, 1.8, 1.8), M3, 16 + ci, n_sides=6)


def _sculpt_relic_thunder_wing_emblem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Relic #7: Wide heraldic outstretched twin-wing gilded silver aviator emblem cradling a violet thunderbolt shield."""
    # Central chamfered navy-steel & brass heraldic aviator shield plaque
    sc.add_beveled_box((0.0, 12.0, 0.6), (8.6, 11.4, 3.4), 0.95, M4, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=1.14)
    sc.add_ring_torus((0.0, 12.2, 2.2), 4.6, 0.95, M2, 2, n_seg=16, n_sides=6)
    # Twin wide heroic 3-tiered outstretched silver-and-brass aviator wings spanning left & right!
    for sx in (-1.0, 1.0):
        tiers = [
            ((sx * 7.8, 16.0, -0.2), (8.2, 2.8, 1.9), sx * 18.0, M1),
            ((sx * 7.2, 12.2, -0.3), (7.0, 2.6, 1.8), sx * 10.0, M2),
            ((sx * 5.8, 8.8, -0.4), (5.4, 2.3, 1.7), sx * 4.0, M1),
        ]
        for ti, (tc, ts, tz, tm) in enumerate(tiers):
            sc.add_beveled_box(tc, ts, 0.55, tm, 3 + ti, rot_mat=rot_z(tz), relief=RELIEF_FEATHER_BARBS)
    # Jagged glowing storm-violet thunderbolt emblem blazing dead-center on the shield!
    bolt = [(-1.4, 16.8, 3.0), (1.8, 12.8, 3.2), (-1.4, 12.2, 3.2), (1.6, 7.6, 3.0)]
    sc.add_spline_tube(bolt, [1.25, 1.35, 1.25, 0.95], [1.05, 1.15, 1.05, 0.85], M3, 8, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 12.2, 3.2), (2.8, 3.2, 1.8), M3, 9, n_sides=6)


def _sculpt_relic_sky_chart_scroll(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S21 Relic #8: Tall vertical astrolabe-hung celestial sky-chart banner with hanging tassels & magenta star-route."""
    rm = rot_y(-10.0)
    # Tall vertical cream parchment star-chart banner (ZERO emissive on parchment!)
    sc.add_beveled_box((0.0, 12.4, 0.0), (12.8, 16.2, 2.2), 0.45, M1, 1, rot_mat=rm)
    # Ornate mahogany & brass scroll dowels top & bottom + top arched brass astrolabe crescent finial!
    for ry in (4.4, 20.4):
        sc.sculpt_capsule((-8.2, ry, 0.4), (8.2, ry, 0.4), 1.55, 1.55, M4, 2, flat_caps=True, relief=RELIEF_WOOD_PLANKS)
        for sx in (-8.4, 8.4):
            sc.add_faceted_gem((sx, ry, 0.4), (1.8, 2.2, 2.2), M2, 3, n_sides=6)
    sc.add_ring_torus((0.0, 22.0, 0.2), 3.4, 0.85, M2, 4, arc_rad=math.pi, start_rad=0.0, n_seg=14, n_sides=6)
    # Hanging brass-and-mahogany chart plumb tassels dangling below bottom dowel!
    for sx in (-4.4, 0.0, 4.4):
        sc.add_crystal_prism((sx, 3.8, 0.4), (0.0, -1.0, 0.0), 2.8, 1.15, M2, 5, n_sides=4)
    # Tilted brass celestial astrolabe ring + glowing sunset-magenta constellation route & 3 star nodes!
    sc.add_ring_torus((0.0, 12.4, 2.2), 5.0, 0.82, M2, 6, rot_mat=rm @ rot_z(24.0), n_seg=18, n_sides=6)
    route = [(-3.4, 8.6, 2.0), (0.4, 12.6, 2.4), (3.6, 16.4, 2.0)]
    sc.add_spline_tube(route, [0.75, 0.85, 0.75], [0.65, 0.75, 0.65], M3, 7, n_rings=10, n_sides=6)
    for sx, sy, rad in ((-3.4, 8.6, 1.8), (0.4, 12.6, 2.5), (3.6, 16.4, 1.8)):
        sc.add_faceted_gem((sx, sy, 2.4), (rad, rad, 1.5), M3, 8, n_sides=6)


# ==============================================================================
# DECLARATIVE HELPER FOR BESPOKE SCULPTS
# ==============================================================================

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
# 64 UNIQUE BATCH 09 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 AETHER SKYSHIP & STORM-SKY MATERIALS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 09 MATERIALS (B09_SHARED_MATS — strictly pre-B09!)
    # --------------------------------------------------------------------------
    {
        "id": "mat_skyship_brass_ingot",
        "name": "Thỏi Đồng Không Hạm Aether",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Thỏi đồng thau siêu nhẹ rèn cùng tinh kim Aether kẹp đai thép lam và ấn vàng sáng chói — Vật liệu cốt lõi dựng vỏ tàu, van khí nén và Tù Và Gọi Bão.",
        "sculpt": _fn_sculpt(
            _sculpt_skyship_brass_ingot, {1: "brass", 2: "silver", 3: "gold_core", 4: "chrono_navy"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_storm_cloud_silk",
        "name": "Vải Cánh Buồm Mây Bão",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Tấm buồm mây trắng dệt sợi dẻo dai quấn trên trục gỗ sồi cài ghim la bàn bão lam dùng chế cánh lái đuôi, cuộn ngưng tụ mây và Đèn Hải Đăng Khiêu Chiến.",
        "sculpt": _fn_sculpt(
            _sculpt_storm_cloud_silk, {1: "paladin_ivory", 2: "brass", 3: "cyan_core", 4: "oak_wood"},
            emissive={3: EMI_STORM_CYAN}, spec_mats={2}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_zephyr_wind_turbine",
        "name": "Cánh Quạt Tua-Bin Gió Xoáy",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Vòng vỏ thép bọc năm cánh quạt tua-bin đồng bạc vát góc đẩy luồng khí xoáy mạnh mẽ cho ống thổi gió, trụ phát điện, ống tiêm ép xung và Tù Và Gọi Bão.",
        "sculpt": _fn_sculpt(
            _sculpt_zephyr_wind_turbine, {1: "brass", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_STORM_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_tempest_amber_crystal",
        "name": "Tinh Thể Sét Bão Hổ Phách",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Cụm bốn mũi tinh thể hổ phách nạp sét đâm lên từ nền đá bão bọc vòng đồng dùng chế nồi hơi Aether, cột thu lôi, bình chưng cất và Tù Và Gọi Bão.",
        "sculpt": _fn_sculpt(
            _sculpt_tempest_amber_crystal, {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_TEMPEST_AMBER}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_aether_propeller_hub",
        "name": "Trục Cánh Quạt Động Cơ Khí Cầu",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Khối trục ba nhánh chữ Y bằng thép đen và đồng thau lắp ổ bi vàng rực gánh lực quay cho tời cáp neo hàng, ống thổi gió và Bàn Lắp Ráp Cánh Quạt.",
        "sculpt": _fn_sculpt(
            _sculpt_aether_propeller_hub, {1: "dark_steel", 2: "brass", 3: "gold_core", 4: "copper"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_sky_barometer_coil",
        "name": "Cuộn Cảm Khí Áp Bầu Trời",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Bảng đo khí áp gỗ gụ lắp đôi ống thủy ngân xanh lam, cuộn vòng bạc và bầu đồng dưới chân dùng chế van xả khí nâng, bình chưng cất và ống ma năng khí áp.",
        "sculpt": _fn_sculpt(
            _sculpt_sky_barometer_coil, {1: "brass", 2: "mahogany", 3: "potion_sapphire", 4: "silver"},
            emissive={3: EMI_SKY_SAPPHIRE}, spec_mats={1, 4}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_thunder_copper_cable",
        "name": "Dây Cáp Đồng Dẫn Sét Cao Không",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Cuộn cáp đồng bện xoắn số tám siết kẹp thép gắn đôi đầu sứ phóng tia sét lam dẫn dòng cao áp cho cột thu lôi, biến áp bão tố và Đèn Hải Đăng Khiêu Chiến.",
        "sculpt": _fn_sculpt(
            _sculpt_thunder_copper_cable, {1: "copper", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_STORM_CYAN}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_horizon_glass_optic",
        "name": "Thấu Kính Chân Trời Quang Học",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Ống kính viễn vọng ba tầng đồng thau và da lam nạm thấu kính đá quý xanh da trời dùng chế la bàn con quay, cung đo thiên văn, đài hải đăng và Đèn Hải Đăng Khiêu Chiến.",
        "sculpt": _fn_sculpt(
            _sculpt_horizon_glass_optic, {1: "brass", 2: "chrono_navy", 3: "potion_sapphire", 4: "silver"},
            emissive={3: EMI_SKY_SAPPHIRE}, yaw=-18.0, pitch=14.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS ZEPHYRUS DROP MATERIALS (exact loot IDs!)
    {
        "id": "mat_zephyrus_storm_scale",
        "name": "Vảy Thiên Long Bão Tố Zephyrus",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chùm ba phiến vảy rồng xanh lam xếp cánh viền sống bạc nạm mạch sét lam rơi từ Thiên Long Bão Tố Zephyrus — Dùng chế Tủ Kho Không Hạm và Bình Tụ Quang Chân Trời.",
        "sculpt": _fn_sculpt(
            _sculpt_zephyrus_storm_scale, {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "chrono_teal"},
            emissive={3: EMI_STORM_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cyclone_feather_plume",
        "name": "Lông Vũ Lốc Xoáy Thiên Long",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chiếc lông vũ đại bàng rồng uốn chữ S xanh thiên thanh với ống lông ngà cài khuy vàng và tia sét nhỏ nhảy lách tách rơi từ Thiên Long Bão Tố Zephyrus — Chế Ống Tiêm Lốc Xoáy và Trụ Phát Điện.",
        "sculpt": _fn_sculpt(
            _sculpt_cyclone_feather_plume, {1: "starlight_blue", 2: "ivory_bone", 3: "gold_core", 4: "chrono_teal"},
            emissive={3: EMI_LIGHTNING_GOLD}, spec_mats={2}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_lightning_fulgurite_core",
        "name": "Lõi Sét Hóa Thạch Thiên Long",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Nhánh sét hóa thạch hắc diện nung sáng lõi vàng kim xoay trong đôi vòng đồng rơi từ Thiên Long Bão Tố Zephyrus — Tinh luyện Lò Luyện Gió Xoáy và Bình Bùng Nổ Thiên Long Bão.",
        "sculpt": _fn_sculpt(
            _sculpt_lightning_fulgurite_core, {1: "obsidian", 2: "brass", 3: "gold_core", 4: "iron"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_tempest_gale_essence",
        "name": "Tinh Hoa Cuồng Phong Bão Tố",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.96, 0.54],
        "desc": "Cột lốc xoáy đôi dải gió lục lam cuộn rộng lên trời từ chậu đồng bốn chân rơi từ Thiên Long Bão Tố Zephyrus — Dùng dựng Bàn Thờ Thiên Long và Bình Dòng Chảy Cuồng Phong.",
        "sculpt": _fn_sculpt(
            _sculpt_tempest_gale_essence, {1: "brass", 2: "silver", 3: "emerald", 4: "chrono_teal"},
            emissive={3: EMI_GALE_EMERALD}, yaw=20.0, pitch=16.0,
        ),
    },

    #    #13..#28 = 16 CRAFTED ADVANCED SKYSHIP TECH MATERIALS (0 dead-ends, incl. 3 blueprints!)
    {
        "id": "mat_aether_ballast_valve",
        "name": "Van Xả Khí Nâng Không Hạm",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Cụm ống dẫn khí đồng thau gắn vô lăng năm nan đỏ đồng và mặt áp kế hổ phách điều tiết độ cao cho tời cáp neo hàng và các ống tiêm tăng tốc cao không.",
        "sculpt": _fn_sculpt(
            _sculpt_aether_ballast_valve, {1: "brass", 2: "copper", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_TEMPEST_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_skyship_gyro_compass",
        "name": "La Bàn Con Quay Không Hạm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Ba vòng thăng bằng con quay đồng bạc trên kiềng ba chân nâng kim từ tính lam phát sáng dẫn đường cho Sổ Hải Đồ Hải Đăng và Huyết Thanh Bản Năng Bão Tố.",
        "sculpt": _fn_sculpt(
            _sculpt_skyship_gyro_compass, {1: "brass", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_STORM_CYAN}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cloud_condenser_coil",
        "name": "Cuộn Ngưng Tụ Mây Mù Aether",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Khung tản nhiệt thép đen kẹp bốn ống đồng uốn khúc nhỏ từng giọt sương mây xanh lam dùng chế Khay Lọc Khí Áp và Bình Khiên Mây Băng Cao Không.",
        "sculpt": _fn_sculpt(
            _sculpt_cloud_condenser_coil, {1: "copper", 2: "dark_steel", 3: "potion_sapphire", 4: "brass"},
            emissive={3: EMI_SKY_SAPPHIRE}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_zephyr_rudder_fin",
        "name": "Cánh Lái Đuôi Gió Xoáy",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Cánh lái khí động học xanh hải quân nẹp sườn đồng xoay quanh trục gỗ sồi có đèn tín hiệu lam dùng chế Ống Đồ Án Cánh Quạt và Ống Tiêm Siêu Tốc Lốc Xoáy.",
        "sculpt": _fn_sculpt(
            _sculpt_zephyr_rudder_fin, {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "oak_wood"},
            emissive={3: EMI_STORM_CYAN}, yaw=18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_storm_rivet_plate",
        "name": "Tấm Giáp Vỏ Không Hạm Đinh Tán",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Tấm thép đóng đinh tán đồng ghép bản lề chồng chắc chắn với đường hàn nóng hổ phách dùng dựng Bản Vẽ Ụ Tàu, Tủ Kho Không Hạm, Bàn Thờ và Bình Hộ Thuẫn Vỏ Tàu.",
        "sculpt": _fn_sculpt(
            _sculpt_storm_rivet_plate, {1: "iron", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_TEMPEST_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_lightning_arrestor_rod",
        "name": "Cột Thu Lôi Đồng Cao Không",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Trụ đồng thu sét gắn ba đĩa sứ trắng cách điện và chĩa ba phóng cầu hồ quang vàng dùng chế Biến Áp Tích Sét, Tháp Thu Sét Cao Không và Bình Thợ Săn Tầng Mây.",
        "sculpt": _fn_sculpt(
            _sculpt_lightning_arrestor_rod, {1: "copper", 2: "paladin_ivory", 3: "gold_core", 4: "dark_steel"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_aether_boiler_drum",
        "name": "Nồi Hơi Nén Khí Aether",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Thân nồi hơi đồng đỏ nằm ngang trên đôi giá sắt gắn còi hơi và mắt lò cam rực cung cấp áp suất cho Bản Vẽ Ụ Tàu, Lò Rèn Ụ Tàu và Bình Cuồng Nộ Sấm Sét.",
        "sculpt": _fn_sculpt(
            _sculpt_aether_boiler_drum, {1: "bronze", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_TEMPEST_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_sky_sextant_arc",
        "name": "Cung Đo Thiên Văn Không Hạm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Cung thước đo góc chữ A bằng đồng thau gắn kim chia độ bạc và gương sao xanh lam phục vụ chế Sổ Hải Đồ Hải Đăng, Bàn Thiết Kế Khí Động Học và Bình Tụ Quang.",
        "sculpt": _fn_sculpt(
            _sculpt_sky_sextant_arc, {1: "brass", 2: "silver", 3: "potion_sapphire", 4: "mahogany"},
            emissive={3: EMI_SKY_SAPPHIRE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_gale_bellows_duct",
        "name": "Ống Thổi Luồng Gió Xoáy",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.96, 0.54],
        "desc": "Họng hút gió phản lực bằng đồng đỏ kẹp đôi tay cầm gỗ sồi nén luồng khí xanh lục rực cháy dùng dựng Lò Rèn Ụ Tàu, Lò Luyện Gió Xoáy và các bình cường hóa.",
        "sculpt": _fn_sculpt(
            _sculpt_gale_bellows_duct, {1: "bronze", 2: "oak_wood", 3: "emerald", 4: "dark_steel"},
            emissive={3: EMI_GALE_EMERALD}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_tempest_transformer_cell",
        "name": "Biến Áp Tích Sét Bão Tố",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.78, 0.48, 1.0],
        "desc": "Đôi trụ biến áp thép đen quấn vòng đồng nối thanh dẫn phóng tia hồ quang tím rực cung cấp dòng điện siêu áp cho Tháp Thu Sét, Ống Tiêm Ép Xung và Bình Thợ Săn.",
        "sculpt": _fn_sculpt(
            _sculpt_tempest_transformer_cell, {1: "dark_steel", 2: "copper", 3: "void_core", 4: "brass"},
            emissive={3: EMI_STORM_VIOLET}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cloud_distiller_alembic",
        "name": "Bình Chưng Cất Sương Mây",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.96, 0.54],
        "desc": "Nồi chưng cất đồng ba chân nối ống cổ ngỗng bạc nhỏ từng giọt tinh chất xanh ngọc làm nền chế Khay Lọc Khí Áp, bình sinh lực, bình ma năng và bình kép chân trời.",
        "sculpt": _fn_sculpt(
            _sculpt_cloud_distiller_alembic, {1: "copper", 2: "silver", 3: "emerald", 4: "dark_steel"},
            emissive={3: EMI_GALE_EMERALD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_aether_cargo_winch",
        "name": "Tời Cáp Neo Hàng Không Hạm",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Cuộn tời cóc bánh răng đồng tay quay kéo móc cẩu thép chữ J gắn ngọc báo tải vàng dùng chế Ống Đồ Án Cánh Quạt, Bàn Lắp Ráp Cánh Quạt và Tủ Kho Không Hạm.",
        "sculpt": _fn_sculpt(
            _sculpt_aether_cargo_winch, {1: "dark_steel", 2: "brass", 3: "gold_core", 4: "iron"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_barometric_filter_sieve",
        "name": "Khay Lọc Khí Áp Bầu Trời",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.78, 0.48, 1.0],
        "desc": "Chảo sàng tròn viền đồng hai quai bạc hứng năm viên muối bão tím lấp lánh dùng tinh lọc Ống Ma Năng Khí Áp và Bình Bầu Dòng Chảy Cuồng Phong.",
        "sculpt": _fn_sculpt(
            _sculpt_barometric_filter_sieve, {1: "brass", 2: "chrono_navy", 3: "void_core", 4: "silver"},
            emissive={3: EMI_STORM_VIOLET}, yaw=-16.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_blueprint_skyship_drydock",
        "name": "Bản Vẽ Ụ Tàu Không Hạm Aether",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Bảng vẽ kỹ thuật gỗ sồi kẹp thước chữ T đồng thau hiện nổi sơ đồ thân tàu khí cầu ánh lam hướng dẫn xây dựng Lò Rèn Ụ Tàu và Bàn Thiết Kế Khí Động Học.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_skyship_drydock, {1: "parchment", 2: "brass", 3: "cyan_core", 4: "oak_wood"},
            emissive={3: EMI_STORM_CYAN}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blueprint_propeller_rig",
        "name": "Ống Đồ Án Cánh Quạt Tua-Bin",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Ống da nâu bát giác bịt nắp đồng thau đóng triện cánh vàng rực lưu giữ thiết kế chế tác Bàn Lắp Ráp Cánh Quạt và Đe Rèn Đinh Tán Không Hạm.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_propeller_rig, {1: "leather_warm", 2: "brass", 3: "gold_core", 4: "chrono_navy"},
            emissive={3: EMI_LIGHTNING_GOLD}, spec_mats={2}, yaw=20.0, pitch=14.0, tilt=-32.0,
        ),
    },
    {
        "id": "mat_blueprint_tempest_beacon",
        "name": "Sổ Hải Đồ Hải Đăng Bão Tố",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Cặp sổ da xanh hải quân nạm góc đồng mở chữ V chiếu nổi mô hình tháp đèn hải đăng hổ phách hướng dẫn dựng Bàn Thờ Thiên Long và Đài Hải Đăng Tầng Mây.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_tempest_beacon, {1: "chrono_navy", 2: "brass", 3: "flame_core", 4: "abyssal_slate"},
            emissive={3: EMI_TEMPEST_AMBER}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, SKYSHIP STIMPACKS & STORM ELIXIRS (kind: "consumable")
    #    #29..#34 = 2 Vitality (+225/+285 Máu) + 2 Mana (+210/+265 Mana) + 2 Dual vessels
    #    #35..#44 = 10 Combat Stimpacks/Elixirs (100% player_2d3d.gd parity, 275..330s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_skyship_vitality_flask",
        "name": "Bình Sinh Lực Không Hạm",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 225,
        "glow": [1.0, 0.28, 0.42],
        "desc": "Hồi ngay 225 Máu — Bình cầu bọc khung đồng thau nút bần gỗ sồi chứa dịch hồi sinh đỏ rực chuyên dụng cho thủy thủ đoàn không hạm.",
        "sculpt": _fn_sculpt(
            _sculpt_skyship_vitality_flask, {1: "brass", 2: "oak_wood", 3: "potion_crimson", 4: "glass_ice"},
            emissive={3: EMI_VITAL_CRIMSON}, spec_mats={1, 4}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_zephyr_vital_injector",
        "name": "Ống Tiêm Huyết Thanh Cao Không",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 285,
        "glow": [1.0, 0.28, 0.42],
        "desc": "Hồi ngay 285 Máu — Ống tiêm khí nén tay cánh xanh hải quân gắn kim bạc bơm huyết thanh đậm đặc phục hồi sinh lực tức thì giữa cơn bão.",
        "sculpt": _fn_sculpt(
            _sculpt_zephyr_vital_injector, {1: "brass", 2: "silver", 3: "crimson_core", 4: "chrono_navy"},
            emissive={3: EMI_VITAL_CRIMSON}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_cloud_mana_decanter",
        "name": "Bình Ma Năng Mây Xanh",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 210,
        "glow": [0.46, 0.78, 1.0],
        "desc": "Hồi ngay 210 Mana — Bình lục giác cổ dài viền đồng nút bần chứa tinh chất mây xanh cô đặc nạp đầy ma năng cho kỹ sư không hạm.",
        "sculpt": _fn_sculpt(
            _sculpt_cloud_mana_decanter, {1: "brass", 2: "oak_wood", 3: "potion_sapphire", 4: "chrono_navy"},
            emissive={3: EMI_SKY_SAPPHIRE}, spec_mats={1, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_barometer_mana_ampoule",
        "name": "Ống Ma Năng Khí Áp Lam",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 265,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Hồi ngay 265 Mana — Ống đồng hồ cát bọc lồng ba thanh đồng mũi nhọn chứa dịch khí áp xanh lam tinh khiết tiếp sức thi triển kỹ năng liên hoàn.",
        "sculpt": _fn_sculpt(
            _sculpt_barometer_mana_ampoule, {1: "brass", 2: "oak_wood", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_STORM_CYAN}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_skyship_vials",
        "name": "Giá Kép Song Dược Không Hạm",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 230,
        "mana": 215,
        "glow": [0.72, 0.58, 0.96],
        "desc": "Hồi ngay 230 Máu và 215 Mana — Giá đồng thau đỡ đôi ống thủy tinh nghiêng chữ V chứa song dược hồi sinh đỏ rực và ma năng xanh lam.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_skyship_vials, {1: "brass", 2: "crimson_core", 3: "cyan_core", 4: "oak_wood"},
            emissive={2: EMI_VITAL_CRIMSON, 3: EMI_STORM_CYAN}, spec_mats={1}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_horizon_thermos",
        "name": "Bình Kép Song Dược Chân Trời",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 290,
        "mana": 270,
        "glow": [0.76, 0.56, 0.96],
        "desc": "Hồi ngay 290 Máu và 270 Mana — Bát tàu hai quai bạc viền đồng thau chia đôi khoang song mật đỏ thắm và lam sáng hồi phục toàn diện.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_horizon_thermos, {1: "silver", 2: "chrono_navy", 3: "cyan_core", 4: "crimson_core", 5: "brass"},
            emissive={3: EMI_STORM_CYAN, 4: EMI_VITAL_CRIMSON}, spec_mats={1, 5}, yaw=18.0, pitch=18.0,
        ),
    },
    {
        "id": "cons_stim_turbine_overdrive",
        "name": "Ống Tiêm Ép Xung Tua-Bin",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 295.0,
        "mana": 85,
        "glow": [1.0, 0.86, 0.30],
        "desc": "Hồi 85 Mana và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Ô Tháp pháo trong 295 giây) đẩy tua-bin pháo đài không hạm tới cực hạn!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_turbine_overdrive, {1: "brass", 2: "copper", 3: "gold_core", 4: "dark_steel"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_zephyrus_surge",
        "name": "Bình Bùng Nổ Thiên Long Bão",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 330.0,
        "heal": 115,
        "glow": [1.0, 0.68, 0.24],
        "desc": "Hồi 115 Máu và kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 Máu/giây trong 330 giây) — Tinh luyện từ Lõi Sét Hóa Thạch Thiên Long Bão Tố Zephyrus!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_zephyrus_surge, {1: "chrono_navy", 2: "brass", 3: "flame_core", 4: "oak_wood"},
            emissive={3: EMI_TEMPEST_AMBER}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_skyhull_ward",
        "name": "Bình Hộ Thuẫn Vỏ Không Hạm",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 310.0,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 310 giây) từ bình dẹt vỏ thép nẹp đai đồng kiên cố chống chịu cuồng phong!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_skyhull_ward, {1: "iron", 2: "brass", 3: "cyan_core", 4: "chrono_navy", 5: "oak_wood"},
            emissive={3: EMI_STORM_CYAN}, spec_mats={1, 2}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_horizon_focus",
        "name": "Bình Tụ Quang Chân Trời",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 325.0,
        "glow": [0.46, 0.78, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 Mana/giây và giảm 16% tiêu hao Mana trong 325 giây) — Chưng cất từ Vảy Thiên Long Bão Tố Zephyrus!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_horizon_focus, {1: "brass", 2: "glass_ice", 3: "potion_sapphire", 4: "chrono_navy"},
            emissive={3: EMI_SKY_SAPPHIRE}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_cyclone_haste",
        "name": "Ống Tiêm Siêu Tốc Lốc Xoáy",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 285.0,
        "glow": [0.32, 0.96, 0.54],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 285 giây) — Tinh chế từ Lông Vũ Lốc Xoáy của Thiên Long Bão Tố Zephyrus lướt nhanh như cơn gió!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_cyclone_haste, {1: "silver", 2: "chrono_teal", 3: "emerald", 4: "brass"},
            emissive={3: EMI_GALE_EMERALD}, yaw=-22.0, pitch=14.0, tilt=-38.0,
        ),
    },
    {
        "id": "cons_elixir_gale_aether",
        "name": "Bình Bầu Dòng Chảy Cuồng Phong",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 305.0,
        "mana": 95,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Hồi 95 Mana và kích hoạt Dòng Chảy Aether (+8 Mana/giây và giảm 20% tiêu hao Mana trong 305 giây) — Điều chế từ Tinh Hoa Cuồng Phong của Thiên Long Bão Tố Zephyrus!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_gale_aether, {1: "copper", 2: "oak_wood", 3: "cyan_core", 4: "brass"},
            emissive={3: EMI_STORM_CYAN}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_storm_instinct",
        "name": "Huyết Thanh Bản Năng Bão Tố",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 290.0,
        "glow": [0.98, 0.44, 0.84],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 290 giây) đánh thức trực giác xạ thủ trên boong tàu giữa bầu trời giông bão!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_storm_instinct, {1: "copper", 2: "oak_wood", 3: "magenta_core", 4: "glass_ice"},
            emissive={3: EMI_SUNSET_MAGENTA}, spec_mats={1, 4}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_tempest_hunter",
        "name": "Bình Thợ Săn Tầng Mây",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 320.0,
        "glow": [0.78, 0.48, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Không (+30% Sát thương và +18% Chí mạng trong 320 giây) kết tinh dòng điện cao áp sắc bén giúp săn hạ quái thú bầu trời!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_tempest_hunter, {1: "brass", 2: "silver", 3: "void_core", 4: "dark_steel"},
            emissive={3: EMI_STORM_VIOLET}, spec_mats={1, 2}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_frostcloud_shield",
        "name": "Bình Khiên Mây Băng Cao Không",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "cryo_shield",
        "buff_duration": 300.0,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Kích hoạt Khiên Băng Giá (+12 Giáp và +50% Phản sát thương trong 300 giây) kết màn sương băng tầng cao phản đòn mọi kẻ địch lao tới!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_frostcloud_shield, {1: "leather_warm", 2: "brass", 3: "cyan_core", 4: "silver", 5: "oak_wood"},
            emissive={3: EMI_STORM_CYAN}, spec_mats={2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_thunder_fury",
        "name": "Bình Cuồng Nộ Sấm Sét",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 275.0,
        "glow": [1.0, 0.68, 0.24],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 275 giây) bùng phát khí thế chiến đấu rực lửa từ bầu rượu đồng phòng máy không hạm!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_thunder_fury, {1: "bronze", 2: "dark_steel", 3: "flame_core", 4: "oak_wood", 5: "brass"},
            emissive={3: EMI_TEMPEST_AMBER}, spec_mats={1, 5}, yaw=18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE SKYSHIP DRYDOCK & STORM-SKY STRUCTURES (kind: "structure")
    #    Uses verified struct_ids: furnace, workbench, torch_brazier, wall_pillar
    # --------------------------------------------------------------------------
    {
        "id": "struct_skyship_drydock_forge",
        "name": "Lò Rèn Ụ Tàu Không Hạm 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Chuột phải đặt lò rèn ụ tàu gắn ống khói đồng lệch cánh và miệng lò cam rực — Hoạt động như Lò Nung rèn hợp kim đóng tàu không hạm Aether.",
        "sculpt": _fn_sculpt(
            _sculpt_skyship_drydock_forge, {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_TEMPEST_AMBER}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_aero_drafting_bench",
        "name": "Bàn Thiết Kế Khí Động Học 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải đặt bàn thiết kế gỗ gụ hai khoang trải hải đồ thân tàu, mô hình cánh quạt và đèn đồng ánh lam — Hoạt động như Bàn Chế Tạo khí tài bầu trời.",
        "sculpt": _fn_sculpt(
            _sculpt_aero_drafting_bench, {1: "mahogany", 2: "brass", 3: "cyan_core", 4: "parchment", 5: "dark_steel"},
            emissive={3: EMI_STORM_CYAN}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_propeller_assembly_table",
        "name": "Bàn Lắp Ráp Cánh Quạt Aether 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải đặt bàn cơ khí bọc thép có ê-tô kẹp cánh quạt đồng, đôi tụ năng lượng vàng và cần cẩu giàn — Hoạt động như Bàn Chế Tạo động cơ khí cầu.",
        "sculpt": _fn_sculpt(
            _sculpt_propeller_assembly_table, {1: "dark_steel", 2: "brass", 3: "gold_core", 4: "copper"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_windblast_furnace",
        "name": "Lò Luyện Gió Xoáy Cao Áp 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Chuột phải đặt lò luyện kim đôi loa hút gió đồng rèn từ Lõi Sét Hóa Thạch Thiên Long Bão Tố Zephyrus — Hoạt động như Lò Nung siêu nhiệt.",
        "sculpt": _fn_sculpt(
            _sculpt_windblast_furnace, {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_TEMPEST_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_tempest_sky_altar",
        "name": "Bàn Thờ Thiên Long Bão Tố 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.32, 0.96, 0.54],
        "desc": "Chuột phải đặt bàn thờ bốn cột đá mây phủ cờ xanh hải quân nâng phiến cổ tự lục từ Tinh Hoa Cuồng Phong Zephyrus — Hoạt động như Bàn Chế Tạo cổ vật bầu trời.",
        "sculpt": _fn_sculpt(
            _sculpt_tempest_sky_altar, {1: "stone_grey", 2: "chrono_navy", 3: "emerald", 4: "brass"},
            emissive={3: EMI_GALE_EMERALD}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_cloud_lighthouse_beacon",
        "name": "Đài Hải Đăng Tầng Mây 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải đặt đài hải đăng bốn cột đồng mái chóp đỏ trên bệ đá thắp sáng pha lê vàng soi đường cho mọi không hạm giữa trời giông.",
        "sculpt": _fn_sculpt(
            _sculpt_cloud_lighthouse_beacon, {1: "stone_grey", 2: "brass", 3: "gold_core", 4: "copper"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_lightning_arrestor_spire",
        "name": "Tháp Thu Sét Cao Không 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải đặt tháp tiếp sóng bầu trời gắn đôi chảo thu sét đồng đối xứng và mũi phát quang lam dẫn tín hiệu bảo vệ căn cứ.",
        "sculpt": _fn_sculpt(
            _sculpt_lightning_arrestor_spire, {1: "dark_steel", 2: "copper", 3: "cyan_core", 4: "granite_slate"},
            emissive={3: EMI_STORM_CYAN}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_airship_cargo_vault",
        "name": "Tủ Kho Không Hạm Niêm Phong 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Chuột phải dựng kho hàng hai cánh gỗ sồi bọc thép gia cố bằng Vảy Thiên Long Bão Tố Zephyrus có khóa mật mã xanh lam kiên cố.",
        "sculpt": _fn_sculpt(
            _sculpt_airship_cargo_vault, {1: "chrono_navy", 2: "brass", 3: "potion_sapphire", 4: "oak_wood"},
            emissive={3: EMI_SKY_SAPPHIRE}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_gale_turbine_generator",
        "name": "Trụ Phát Điện Tua-Bin Gió 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.78, 0.48, 1.0],
        "desc": "Chuột phải dựng trụ phát điện hình thang gắn cánh quạt bốn lá đồng tinh chỉnh từ Lông Vũ Lốc Xoáy Zephyrus truyền dòng điện tím rực.",
        "sculpt": _fn_sculpt(
            _sculpt_gale_turbine_generator, {1: "granite_slate", 2: "brass", 3: "void_core", 4: "dark_steel"},
            emissive={3: EMI_STORM_VIOLET}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_brass_rivet_anvil",
        "name": "Đe Rèn Đinh Tán Không Hạm 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Chuột phải đặt đe rèn thép hải quân hai sừng bọc mặt đồng kèm búa tán đinh trên đế gỗ sồi — Hoạt động như Bàn Chế Tạo giáp và phụ kiện không hạm.",
        "sculpt": _fn_sculpt(
            _sculpt_brass_rivet_anvil, {1: "dark_steel", 2: "brass", 3: "flame_core", 4: "oak_wood"},
            emissive={3: EMI_TEMPEST_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 2 BOSS ZEPHYRUS SUMMONS & 8 UNCRAFTABLE BOSS ZEPHYRUS RELICS
    #    #55..#56 = Craftable STRICTLY from pre-B09 + B09_SHARED_MATS (0 boss-drop lock!)
    #    #57..#64 = 8 Bespoke Boss Zephyrus Loot Relics (exact loot IDs!)
    # --------------------------------------------------------------------------
    {
        "id": "summon_s21_tempest_horn",
        "name": "Tù Và Gọi Bão Thiên Long Zephyrus",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s21_storm_dragon_zephyrus",
        "held_style": "raised",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải thổi vang Tù Và Gọi Bão uốn cong nẹp vòng đồng thau phóng sóng cộng hưởng lam rực để triệu hồi Thiên Long Bão Tố Zephyrus!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_s21_tempest_horn, {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "ivory_bone"},
            emissive={3: EMI_STORM_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "summon_s21_skyship_beacon",
        "name": "Đèn Hải Đăng Không Hạm Khiêu Chiến",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s21_storm_dragon_zephyrus",
        "held_style": "raised",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải giương cao Đèn Hải Đăng lồng đồng thau thắp lõi pha lê sấm sét vàng rực phát tín hiệu bầu trời triệu hồi Thiên Long Bão Tố Zephyrus!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_s21_skyship_beacon, {1: "brass", 2: "copper", 3: "gold_core", 4: "dark_steel"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s21_zephyrus_storm_crown",
        "name": "Vương Miện Thiên Long Bão Tố",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chiến lợi phẩm Thiên Long Bão Tố Zephyrus — Vương miện năm sừng đồng bạc bọc vảy lam nạm viên tinh thể bão tố chói lọi uy nghi của chúa tể bầu trời.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_zephyrus_storm_crown, {1: "brass", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_STORM_CYAN}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s21_skyship_golden_helm",
        "name": "Vô Lăng Vàng Không Hạm Aether",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Thánh tích Thiên Long Bão Tố Zephyrus — Vô lăng tàu tám tay nắm gỗ gụ viền vàng rực khảm mặt la bàn hổ phách tượng trưng cho quyền chỉ huy hạm đội bầu trời.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_skyship_golden_helm, {1: "solar_gold", 2: "mahogany", 3: "flame_core", 4: "brass"},
            emissive={3: EMI_TEMPEST_AMBER}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s21_cyclone_dragon_heart",
        "name": "Trái Tim Thiên Long Lốc Xoáy",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.96, 0.54],
        "desc": "Chiến lợi phẩm Thiên Long Bão Tố Zephyrus — Trái tim rồng xanh lam quấn đôi dải gió bạc đập nhịp rực sáng lõi lốc xoáy xanh ngọc bất diệt.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_cyclone_dragon_heart, {1: "chrono_navy", 2: "silver", 3: "emerald", 4: "chrono_teal"},
            emissive={3: EMI_GALE_EMERALD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s21_tempest_weathervane",
        "name": "Chong Chóng Chỉ Gió Bão Tố",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Thánh tích Thiên Long Bão Tố Zephyrus — Trụ chỉ gió bốn phương đồng thau nâng mũi tên đầu rồng đuôi vàng sáng rực dự báo mọi luồng cuồng phong.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_tempest_weathervane, {1: "brass", 2: "dark_steel", 3: "gold_core", 4: "copper"},
            emissive={3: EMI_LIGHTNING_GOLD}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s21_cloud_anchor_crest",
        "name": "Huy Hiệu Mỏ Neo Tầng Mây",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Chiến lợi phẩm Thiên Long Bão Tố Zephyrus — Mỏ neo không hạm thép đen mũi đồng có thanh ngang gỗ sồi khảm ngọc lam giữ vững con tàu giữa giông tố.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_cloud_anchor_crest, {1: "dark_steel", 2: "brass", 3: "potion_sapphire", 4: "oak_wood"},
            emissive={3: EMI_SKY_SAPPHIRE}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s21_aether_anemometer",
        "name": "Phong Kế Đo Gió Aether",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Thánh tích Thiên Long Bão Tố Zephyrus — Máy đo tốc độ gió ba gáo đồng quay trên trục bạc gắn mặt đồng hồ lam tinh xảo của các hoa tiêu lão luyện.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_aether_anemometer, {1: "silver", 2: "brass", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_STORM_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s21_thunder_wing_emblem",
        "name": "Huy Chương Đôi Cánh Sấm Sét",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.78, 0.48, 1.0],
        "desc": "Chiến lợi phẩm Thiên Long Bão Tố Zephyrus — Huy chương đôi cánh bạc và đồng sải rộng ôm chặt tấm khiên tia sét tím chói lọi dành cho phi công chinh phục bầu trời.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_thunder_wing_emblem, {1: "silver", 2: "brass", 3: "void_core", 4: "chrono_navy"},
            emissive={3: EMI_STORM_VIOLET}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s21_sky_chart_scroll",
        "name": "Hải Đồ Bầu Trời Cổ Đại",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.84],
        "desc": "Thánh tích Thiên Long Bão Tố Zephyrus — Bức hải đồ treo dọc nẹp trục gỗ gụ tua rua đồng cài vòng thiên văn chiếu tuyến đường sao đỏ tím xuyên tầng mây.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_sky_chart_scroll, {1: "parchment", 2: "brass", 3: "magenta_core", 4: "mahogany"},
            emissive={3: EMI_SUNSET_MAGENTA}, spec_mats={2}, yaw=18.0, pitch=14.0,
        ),
    },
]


# ==============================================================================
# 52 UNIQUE ACYCLIC CRAFTING RECIPES
# - All 8 B09_SHARED_MATS craft strictly from pre-Batch-09 items in gamedata_compiled.json!
# - Both Boss Zephyrus Summons craft strictly from pre-Batch-09 + B09_SHARED_MATS (0 boss-drop lock!)
# - All 28 mat_* items (incl. 4 raw Zephyrus drops) are consumed in >=1 recipe (mat_dead_ends == 0)!
# - All 52 (station, frozenset(ing.keys())) signatures are 100% unique!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 09 Materials (01..08) ---
    # Strictly rooted in existing non-boss-locked pre-Batch-09 gamedata_compiled.json items!
    {
        "result": "mat_skyship_brass_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_brass_ingot": 2, "item_bar_aether": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_storm_cloud_silk",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "item_gel": 3, "item_bar_aether": 1},
    },
    {
        "result": "mat_zephyr_wind_turbine",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_turbine_blade": 2, "mat_brass_gear": 1, "item_bar_iron": 2},
    },
    {
        "result": "mat_tempest_amber_crystal",
        "count": 2,
        "station": "station_altar",
        "ing": {"item_crystal_aether": 3, "item_ore_copper": 2, "item_gel": 2},
    },
    {
        "result": "mat_aether_propeller_hub",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_flywheel_disc": 1, "mat_brass_ingot": 2, "item_gear_chrono": 1},
    },
    {
        "result": "mat_sky_barometer_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_pressure_gauge": 1, "mat_copper_coil": 2, "item_lens": 1},
    },
    {
        "result": "mat_thunder_copper_cable",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_copper_piping": 1, "mat_copper_coil": 2, "item_bar_copper": 2},
    },
    {
        "result": "mat_horizon_glass_optic",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_prism_lens": 1, "mat_brass_ingot": 1, "item_lens": 1},
    },

    # --- Tier 2a: 10 Primary Crafted Advanced Skyship Tech Materials (09..18) ---
    {
        "result": "mat_aether_ballast_valve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_skyship_brass_ingot": 1, "mat_sky_barometer_coil": 1, "mat_steam_piston": 1},
    },
    {
        "result": "mat_skyship_gyro_compass",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_skyship_brass_ingot": 1, "mat_horizon_glass_optic": 1, "item_gear_chrono": 1},
    },
    {
        "result": "mat_cloud_condenser_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_thunder_copper_cable": 1, "mat_storm_cloud_silk": 1, "mat_copper_piping": 1},
    },
    {
        "result": "mat_zephyr_rudder_fin",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_storm_cloud_silk": 2, "mat_skyship_brass_ingot": 1, "item_wood": 3},
    },
    {
        "result": "mat_storm_rivet_plate",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_skyship_brass_ingot": 2, "mat_boiler_plate": 1, "item_bar_iron": 2},
    },
    {
        "result": "mat_lightning_arrestor_rod",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_thunder_copper_cable": 2, "mat_tempest_amber_crystal": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_aether_boiler_drum",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_skyship_brass_ingot": 2, "mat_tempest_amber_crystal": 1, "mat_boiler_plate": 1},
    },
    {
        "result": "mat_sky_sextant_arc",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_horizon_glass_optic": 1, "mat_skyship_brass_ingot": 1, "mat_clockwork_spring": 1},
    },
    {
        "result": "mat_gale_bellows_duct",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_zephyr_wind_turbine": 1, "mat_storm_cloud_silk": 1, "mat_aether_propeller_hub": 1},
    },
    {
        "result": "mat_cloud_distiller_alembic",
        "count": 3,
        "station": "station_workbench",
        "ing": {"mat_sky_barometer_coil": 1, "mat_tempest_amber_crystal": 1, "item_essence_nature": 2},
    },

    # --- Tier 2b: 6 Secondary Crafted Advanced Materials & Blueprints (19..24) ---
    {
        "result": "mat_tempest_transformer_cell",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_lightning_arrestor_rod": 1, "mat_thunder_copper_cable": 1, "mat_aether_capacitor": 1},
    },
    {
        "result": "mat_aether_cargo_winch",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_propeller_hub": 1, "mat_aether_ballast_valve": 1, "mat_storm_rivet_plate": 1},
    },
    {
        "result": "mat_barometric_filter_sieve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cloud_distiller_alembic": 1, "mat_cloud_condenser_coil": 1, "item_gel": 3},
    },
    {
        "result": "mat_blueprint_skyship_drydock",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_storm_rivet_plate": 1, "mat_aether_boiler_drum": 1},
    },
    {
        "result": "mat_blueprint_propeller_rig",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_zephyr_rudder_fin": 1, "mat_aether_cargo_winch": 1},
    },
    {
        "result": "mat_blueprint_tempest_beacon",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_skyship_gyro_compass": 1, "mat_sky_sextant_arc": 1},
    },

    # --- Tier 3: 16 Consumables, Skyship Stimpacks & Storm Elixirs (25..40) ---
    {
        "result": "cons_skyship_vitality_flask",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_cloud_distiller_alembic": 1, "mat_tempest_amber_crystal": 1, "item_gel": 3},
    },
    {
        "result": "cons_zephyr_vital_injector",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_skyship_vitality_flask": 1, "mat_aether_ballast_valve": 1, "mat_aether_propeller_hub": 1},
    },
    {
        "result": "cons_cloud_mana_decanter",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_cloud_distiller_alembic": 1, "mat_horizon_glass_optic": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_barometer_mana_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_cloud_mana_decanter": 1, "mat_barometric_filter_sieve": 1, "mat_sky_barometer_coil": 1},
    },
    {
        "result": "cons_dual_skyship_vials",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_skyship_vitality_flask": 1, "mat_sky_barometer_coil": 1, "mat_horizon_glass_optic": 1},
    },
    {
        "result": "cons_dual_horizon_thermos",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_cloud_distiller_alembic": 2, "mat_storm_cloud_silk": 1, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_turbine_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_zephyr_wind_turbine": 1, "mat_aether_ballast_valve": 1, "mat_tempest_transformer_cell": 1},
    },
    {
        "result": "cons_elixir_zephyrus_surge",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_lightning_fulgurite_core": 2, "mat_tempest_amber_crystal": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_skyhull_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_storm_rivet_plate": 1, "mat_skyship_brass_ingot": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_horizon_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_zephyrus_storm_scale": 2, "mat_sky_sextant_arc": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_cyclone_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cyclone_feather_plume": 2, "mat_zephyr_rudder_fin": 1, "mat_gale_bellows_duct": 1},
    },
    {
        "result": "cons_elixir_gale_aether",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_tempest_gale_essence": 2, "mat_barometric_filter_sieve": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_storm_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_skyship_gyro_compass": 1, "mat_horizon_glass_optic": 1, "item_lens": 1},
    },
    {
        "result": "cons_elixir_tempest_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_tempest_transformer_cell": 1, "mat_lightning_arrestor_rod": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_frostcloud_shield",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cloud_condenser_coil": 1, "mat_storm_cloud_silk": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_thunder_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_aether_boiler_drum": 1, "mat_gale_bellows_duct": 1, "item_ore_copper": 3},
    },

    # --- Tier 4: 10 Placeable Skyship Drydock & Storm-Sky Structures (41..50) ---
    {
        "result": "struct_skyship_drydock_forge",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_aether_boiler_drum": 1, "mat_gale_bellows_duct": 1, "mat_blueprint_skyship_drydock": 1},
    },
    {
        "result": "struct_aero_drafting_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_sky_sextant_arc": 1, "mat_skyship_brass_ingot": 2, "mat_blueprint_skyship_drydock": 1},
    },
    {
        "result": "struct_propeller_assembly_table",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_aether_propeller_hub": 2, "mat_aether_cargo_winch": 1, "mat_blueprint_propeller_rig": 1},
    },
    {
        "result": "struct_windblast_furnace",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_lightning_fulgurite_core": 2, "mat_zephyr_wind_turbine": 2, "mat_gale_bellows_duct": 1},
    },
    {
        "result": "struct_tempest_sky_altar",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_storm_rivet_plate": 2, "mat_tempest_gale_essence": 2, "mat_blueprint_tempest_beacon": 1},
    },
    {
        "result": "struct_cloud_lighthouse_beacon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_horizon_glass_optic": 2, "mat_blueprint_tempest_beacon": 1},
    },
    {
        "result": "struct_lightning_arrestor_spire",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_lightning_arrestor_rod": 2, "mat_tempest_transformer_cell": 1},
    },
    {
        "result": "struct_airship_cargo_vault",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_cargo_winch": 1, "mat_zephyrus_storm_scale": 2, "mat_storm_rivet_plate": 2},
    },
    {
        "result": "struct_gale_turbine_generator",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_cyclone_feather_plume": 2, "mat_zephyr_wind_turbine": 2},
    },
    {
        "result": "struct_brass_rivet_anvil",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_skyship_brass_ingot": 2, "mat_thunder_copper_cable": 1, "mat_blueprint_propeller_rig": 1},
    },

    # --- Tier 5: 2 Boss Zephyrus Summon Items (51..52, strictly pre-B09 + B09_SHARED_MATS, ZERO boss-drop lock!) ---
    {
        "result": "summon_s21_tempest_horn",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_skyship_brass_ingot": 2,
            "mat_zephyr_wind_turbine": 2,
            "mat_tempest_amber_crystal": 1,
            "item_soul_ectoplasm": 3,
        },
    },
    {
        "result": "summon_s21_skyship_beacon",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_storm_cloud_silk": 2,
            "mat_horizon_glass_optic": 2,
            "mat_thunder_copper_cable": 2,
            "item_gear_chrono": 2,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 09 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
