"""Batch 05 Part C: Kỹ Sư Sinh Cơ, Giả Kim Độc Dịch & Rừng Cổ Thụ —
Materials, Tech Components, Consumables, Structures & S18/E11 Boss Relics.

EXACTLY 64 unique Pixel-PBR 2D3D items + 52 acyclic crafting recipes:
  - 28 Bio-Mech / Alchemy / Druid Materials, Components & Blueprints:
      * 8 required shared Batch 05 materials (craftable strictly from gamedata_compiled.json)
      * 4 raw Boss-Drop materials from S18 Morbus & E11 Yggdrakon (wired into optional non-blocking recipes)
      * 16 additional craftable Bio-Mech/Druid materials (0 dead-end materials, incl. 3 distinct blueprints)
  - 16 Consumables, Bio-Stimpacks & Alchemical Elixirs:
      * 6 Heal / Mana / Dual HP+MP bio-alchemical tonics (heal 160..220, mana 145..195)
      * 10 Combat Stimpacks & Elixirs with 100% runtime buff parity (buff_duration 240..300s)
  - 10 Placeable Bio-Mech & Druid Structures (torch_brazier, workbench, furnace, wall_pillar)
  - 10 Boss Summons & S18/E11 Relics:
      * 2 Boss Summon Idols (S18 Đại Giả Kim Dịch Hạch Morbus & E11 Thần Mộc Cổ Long Yggdrakon)
      * 8 Boss Drop Relics (4 S18 Morbus + 4 E11 Yggdrakon, bespoke non-cloned silhouettes)
"""
from __future__ import annotations

import math
from typing import Any

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

# Material slot constants matching lib_expansion_archetypes
M1, M2, M3, M4 = 1, 2, 3, 4

# Selective HDR Emissive core color pairs: (bright_peak_rgb, mid_glow_rgb)
EMI_TOXIC_LIME = ((226, 255, 148), (118, 236, 46))
EMI_SPORE_GREEN = ((196, 255, 178), (76, 224, 96))
EMI_EMERALD = ((182, 255, 212), (48, 218, 134))
EMI_AMETHYST = ((232, 184, 255), (164, 88, 248))
EMI_AMBER_RESIN = ((255, 242, 160), (244, 176, 38))
EMI_SOLAR_GOLD = ((255, 248, 176), (246, 188, 44))
EMI_CRIMSON = ((255, 148, 160), (234, 48, 74))
EMI_BLUE = ((172, 226, 255), (62, 150, 248))
EMI_CYAN = ((184, 252, 255), (54, 212, 246))
EMI_MAGENTA = ((255, 178, 244), (232, 66, 208))


# ==============================================================================
# BESPOKE 3D PIXEL-PBR SCULPTORS (BIO-MECH, PLAGUE ALCHEMY & WORLDTREE)
# ==============================================================================

def _sculpt_venom_gland(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #2: Pulsing organic toxic lime-green bio-gland suspended inside aged-brass rings."""
    # Bottom dripping venom droplet + narrow bio-duct nozzle
    sc.add_faceted_gem((0.0, 3.6, 0.0), (2.4, 3.0, 2.4), M3, 1, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.6, 0.0), 1.9, 3.4, M4, 2, relief=RELIEF_GEL_CAUSTIC)
    # Plump organic bi-lobed pulsing toxic-lime venom sac core
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (6.0, 6.8, 5.6), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((-3.4, 14.4, 0.6), (3.4, 4.2, 3.6), M4, 4, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((3.4, 14.4, -0.4), (3.4, 4.2, 3.6), M4, 5, relief=RELIEF_GEL_CAUSTIC)
    # Crossed aged-brass bio-containment gimbal rings strapping the pulsing gland
    sc.add_ring_torus((0.0, 13.0, 0.0), 7.6, 1.35, M1, 6, rot_mat=rot_x(56.0) @ rot_z(24.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 13.0, 0.0), 7.6, 1.35, M1, 7, rot_mat=rot_x(56.0) @ rot_z(-24.0), n_seg=20, n_sides=6)
    # Twin side silver extraction needle-valves + top brass clamp collar
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.2, 13.4, 0.0), (sx * 10.4, 15.2, 0.0), 1.45, 1.15, M2, 8, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 10.8, 15.4, 0.0), (1.4, 1.4, 1.4), M1, 9)
    sc.add_ring_torus((0.0, 19.6, 0.0), 4.0, 1.15, M1, 10, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.6, 0.0), (0.0, 23.6, 0.0), 2.8, 1.9, M2, 11, flat_caps=True)


def _sculpt_alchemical_valve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #5: Bronze-amethyst alchemical pressure valve wheel with gooseneck siphon & violet bulb."""
    # Curved vertical bronze-amethyst U-siphon pipe arch (distinct from horizontal T-manifold!)
    pipe_pts = [(-8.6, 4.8, 0.0), (-6.8, 11.4, 0.0), (0.0, 12.6, 0.0), (6.8, 11.4, 0.0), (8.6, 4.8, 0.0)]
    sc.add_spline_tube(pipe_pts, [2.7, 2.9, 3.2, 2.9, 2.7], [2.5, 2.7, 3.0, 2.7, 2.5], M1, 1, n_rings=18, n_sides=8)
    for sx in (-8.6, 8.6):
        sc.add_ring_torus((sx, 4.8, 0.0), 3.6, 1.1, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Central faceted amethyst-violet alchemical pressure sight-chamber bulb
    sc.add_ring_torus((0.0, 11.6, 2.4), 3.7, 0.95, M2, 3, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 11.6, 3.4), (3.1, 3.1, 2.1), M3, 4, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 7.6, 0.0), (3.6, 3.2, 3.4), M4, 5)
    # Tall brass valve spindle & bold 5-spoke tilted alchemical handwheel crowning the arch
    sc.sculpt_capsule((0.0, 14.2, 0.0), (0.0, 20.6, 0.0), 1.65, 1.55, M4, 6, flat_caps=True)
    rm_w = rot_x(62.0)
    sc.add_ring_torus((0.0, 21.0, 0.0), 7.2, 1.45, M2, 7, rot_mat=rm_w, n_seg=22, n_sides=8)
    for si in range(5):
        ang = si * math.tau / 5.0
        p1 = rm_w @ (math.cos(ang) * 6.8, math.sin(ang) * 6.8, 0.0)
        sc.sculpt_capsule((0.0, 21.0, 0.0), (float(p1[0]), 21.0 + float(p1[1]), float(p1[2])), 0.9, 0.85, M1, 8 + si)
    sc.add_faceted_gem((0.0, 22.0, 0.0), (2.2, 2.0, 2.2), M3, 13, n_sides=6)


def _sculpt_worldtree_sap(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #6: Radiant golden-amber Worldtree resin teardrop crystal nestled in an oak-leaf cradle."""
    # Carved ancient oak-wood lotus cup pedestal base
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.4, 0.0), 5.6, 7.0, M1, 1, flat_caps=True, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 5.6, 0.0), 7.2, 1.25, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # 4 gracefully curved wooden root-petals & emerald leaves embracing the glowing amber sap drop
    for ci in range(4):
        ca = ci * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ca), math.sin(ca)
        pts = [(cx * 6.6, 5.8, cz * 6.6), (cx * 8.6, 11.4, cz * 8.6), (cx * 5.8, 16.4, cz * 5.8)]
        sc.add_spline_tube(pts, [1.65, 1.55, 0.95], [1.25, 1.15, 0.72], M1 if ci % 2 == 0 else M4, 3 + ci, relief=RELIEF_BARK, n_rings=10, n_sides=6)
    # Iconic plump faceted golden-amber sap teardrop rising brightly above the cradle!
    sc.sculpt_ellipsoid((0.0, 12.2, 0.0), (5.5, 6.2, 5.5), M3, 7)
    sc.add_crystal_prism((0.0, 12.6, 0.0), (0.0, 1.0, 0.0), 12.2, 4.6, M3, 8, n_sides=8, tip_frac=0.58, taper=0.74)
    sc.add_ring_torus((0.0, 13.8, 0.0), 6.2, 0.85, M2, 9, rot_mat=rot_x(40.0), n_seg=18, n_sides=6)


def _sculpt_plague_vial_essence(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S18 Drop: Tilted aged-brass & silver plague ampoule swirling with toxic-lime & violet miasma."""
    rm = rot_z(-18.0)
    # Ornate clawed silver & brass alchemical base foot
    sc.sculpt_capsule((-2.2, 2.4, 0.0), (-1.4, 5.6, 0.0), 5.0, 3.8, M1, 1, flat_caps=True)
    # Plump swirling bulbous plague vial body wrapped in silver-brass cage straps
    sc.sculpt_ellipsoid((-0.4, 11.4, 0.0), (6.8, 6.6, 6.4), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((-0.4, 11.4, 0.0), 7.1, 1.15, M1, 3, rot_mat=rm @ rot_x(90.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((-0.4, 11.4, 0.0), 7.0, 1.0, M2, 4, rot_mat=rm @ rot_y(40.0), n_seg=20, n_sides=6)
    # Flared amethyst-violet neck collar + twin curving vapor curls billowing from top!
    sc.sculpt_capsule((1.2, 16.6, 0.0), (2.6, 20.6, 0.0), 2.9, 2.4, M4, 5, flat_caps=True)
    sc.add_ring_torus((2.4, 20.2, 0.0), 3.3, 0.95, M2, 6, rot_mat=rm @ rot_x(90.0), n_seg=16, n_sides=6)
    wisp1 = [(2.6, 21.0, 0.0), (5.8, 23.6, 0.8), (2.4, 25.8, 0.0)]
    sc.add_spline_tube(wisp1, [1.55, 1.8, 1.05], [1.4, 1.6, 0.95], M3, 7, n_rings=10, n_sides=8)
    wisp2 = [(2.4, 20.8, -0.4), (-2.2, 22.8, -0.6), (-5.0, 25.0, 0.0)]
    sc.add_spline_tube(wisp2, [1.3, 1.5, 0.95], [1.2, 1.35, 0.85], M4, 8, n_rings=10, n_sides=8)
    sc.add_faceted_gem((-0.4, 11.4, 6.0), (2.7, 3.0, 1.6), M4, 9, n_sides=6)


def _sculpt_blight_ore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S18 Drop: Bright jade-iron mineral chunk erupting with blazing toxic-lime & amethyst veins."""
    # Bright verdigris-jade & silver mineral matrix (crisp contrast, NEVER dark mud!)
    sc.sculpt_ellipsoid((0.0, 9.2, 0.0), (8.6, 6.6, 7.6), M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((-4.5, 7.6, 2.8), (4.8, 4.3, 4.4), M4, 2, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((4.6, 7.8, -2.0), (4.6, 4.2, 4.4), M4, 3, relief=RELIEF_VORONOI_BASALT)
    # 5 jagged blazing toxic lime-green (M3) & alchemical amethyst-violet (M2) crystal veins!
    veins = [
        ((0.0, 10.6, 0.4), (0.06, 1.0, 0.04), 14.2, 3.3, M3),
        ((-4.8, 9.6, 1.5), (-0.42, 0.90, 0.14), 11.0, 2.6, M2),
        ((4.8, 9.8, -0.8), (0.44, 0.88, -0.10), 10.8, 2.5, M3),
        ((1.4, 9.2, 4.4), (0.14, 0.78, 0.60), 8.6, 2.3, M2),
        ((-2.4, 9.4, -3.6), (-0.24, 0.84, -0.46), 8.8, 2.2, M3),
    ]
    for idx, (bp, bd, ln, rd, mid) in enumerate(veins):
        sc.add_crystal_prism(bp, bd, ln, rd, mid, 4 + idx, n_sides=6)
    sc.add_faceted_gem((0.2, 10.8, 5.5), (2.9, 3.0, 2.2), M3, 9, n_sides=6)


def _sculpt_yggdrakon_amber_bark(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """E11 Drop: Curved ancient oak-gold dragon-bark slab veined with glowing amber & emerald leaves."""
    # Thick arched ancient golden-oak bark shield-slab with deep organic bark ridges
    sc.add_beveled_box((0.0, 12.6, 0.0), (13.6, 17.6, 4.4), 1.3, M1, 1, rot_mat=rot_y(-14.0), relief=RELIEF_BARK)
    # Flanking twisted gilded oak-gold root ribs cradling the bark slab
    for sx in (-1.0, 1.0):
        rib = [(sx * 5.8, 3.8, 0.6), (sx * 8.2, 12.6, 0.8), (sx * 5.4, 21.4, 0.4)]
        sc.add_spline_tube(rib, [1.85, 1.95, 1.15], [1.45, 1.55, 0.95], M2, 2, relief=RELIEF_BARK, n_rings=12, n_sides=6)
    # Blazing branching golden-amber sap veins glowing down the bark front!
    sc.sculpt_capsule((0.0, 5.2, 2.6), (0.0, 19.6, 2.4), 1.4, 1.0, M3, 4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 11.4, 2.6), (sx * 4.4, 15.8, 2.2), 1.05, 0.7, M3, 5)
    sc.add_faceted_gem((0.0, 12.6, 3.2), (3.1, 3.8, 1.9), M3, 6, n_sides=8)
    # Twin vibrant sprouting emerald Worldtree leaves crowning the upper corner
    for sx, ang in ((-1.0, 32.0), (1.0, -26.0)):
        leaf = [(sx * 2.4, 20.6, 0.8), (sx * 6.4, 23.4, 0.4), (sx * 9.2, 22.0, -0.2)]
        sc.add_spline_tube(leaf, [1.5, 2.2, 0.7], [1.0, 1.1, 0.5], M4, 7, n_rings=8, n_sides=6)


def _sculpt_emerald_root_crystal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """E11 Drop: Gnarled golden-oak roots clutching a radiant cluster of emerald-jade crystal spires."""
    # Gnarled curling oak-gold Worldtree root nest gripping the crystal base
    for ri in range(4):
        ra = ri * math.pi * 0.5 + 0.35
        cx, cz = math.cos(ra), math.sin(ra)
        root = [(cx * 8.6, 2.4, cz * 8.0), (cx * 6.4, 7.6, cz * 6.0), (cx * 4.4, 12.2, cz * 4.4)]
        sc.add_spline_tube(root, [1.9, 1.75, 1.15], [1.55, 1.45, 0.95], M1, 1 + ri, relief=RELIEF_BARK, n_rings=10, n_sides=6)
    # Soaring emerald-lime & radiant jade crystal cluster bursting out of the roots!
    sc.add_crystal_prism((-0.6, 6.2, 0.0), (-0.08, 0.99, 0.0), 19.2, 4.2, M3, 5, n_sides=6)
    sc.add_crystal_prism((3.8, 6.0, 0.8), (0.30, 0.94, 0.12), 14.8, 3.1, M4, 6, n_sides=6)
    sc.add_crystal_prism((-4.8, 6.0, -0.8), (-0.36, 0.92, -0.10), 12.2, 2.5, M4, 7, n_sides=6)
    # Tilted golden blossom halo ring encircling the emerald spires
    sc.add_ring_torus((0.0, 14.2, 0.0), 7.8, 1.1, M2, 8, rot_mat=rot_x(60.0) @ rot_z(-16.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.0, 13.8, 4.2), (2.6, 3.2, 1.8), M2, 9, n_sides=8)


def _sculpt_alchemical_retort(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #13: Classic bent-neck brass-and-glass alchemical retort mounted on bronze tripod ring."""
    # Tripod stand holding the retort ring
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 7.0, 2.0, math.sin(la) * 6.4), (math.cos(la) * 4.6, 9.6, math.sin(la) * 4.2), 1.2, 1.3, M1, 1)
    sc.add_ring_torus((-2.0, 9.6, 0.0), 6.2, 1.15, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing bubbling bulbous alchemical distillation belly
    sc.sculpt_ellipsoid((-2.4, 13.8, 0.0), (6.0, 6.0, 5.8), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((-2.4, 16.6, 0.0), (4.8, 3.4, 4.8), M2, 4)
    # Sweeping curved glass-and-amethyst gooseneck condenser tube curving downward to +X!
    neck = [(-2.4, 18.8, 0.0), (1.2, 22.8, 0.0), (6.6, 20.6, 0.0), (9.8, 12.8, 0.0)]
    sc.add_spline_tube(neck, [2.7, 2.1, 1.5, 1.05], [2.5, 1.9, 1.4, 0.95], M2, 5, n_rings=16, n_sides=8)
    sc.add_ring_torus((6.6, 20.4, 0.0), 2.1, 0.75, M1, 6, rot_mat=rot_z(45.0), n_seg=12, n_sides=6)
    # Glowing amethyst condensate drop dangling at the spout tip
    sc.add_faceted_gem((9.8, 10.6, 0.0), (2.2, 2.8, 2.2), M4, 7, n_sides=6)


def _sculpt_bio_catalyst_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #14: Double-helix emerald-and-brass serpentine bio-catalyst coil around spore core."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (13.6, 3.0, 10.2), 0.7, M4, 1)
    sc.add_beveled_box((0.0, 22.4, 0.0), (13.6, 3.0, 10.2), 0.7, M4, 2)
    # Glowing central spore catalyst plasma rod
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 21.0, 0.0), 3.1, 3.1, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # Twin interlocking helical serpentine coils spiraling upward!
    for phase, mid, pid in ((0.0, M1, 4), (math.pi, M2, 5)):
        pts = []
        for k in range(24):
            t = k / 23.0
            ang = phase + t * math.tau * 2.0
            pts.append((math.cos(ang) * 5.8, 5.6 + t * 14.8, math.sin(ang) * 5.8))
        sc.add_spline_tube(pts, [1.25] * 24, [1.2] * 24, mid, pid, n_rings=26, n_sides=8)
    sc.add_faceted_gem((0.0, 13.0, 6.2), (2.4, 3.0, 1.6), M3, 6, n_sides=6)


def _sculpt_living_amber_lens(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #16: Botanical oak-and-gold leaf-framed optical magnifying ring with golden-amber lens."""
    # Wooden ergonomic botanical handle stem below the lens bezel
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 8.2, 0.0), 2.3, 2.8, M1, 1, flat_caps=True, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 7.8, 0.0), 3.2, 0.95, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Ornate gilded circular frame rimmed with 4 emerald leaf-crest lugs
    sc.add_ring_torus((0.0, 16.0, 0.0), 7.8, 1.75, M2, 3, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    for li in range(4):
        la = li * math.pi * 0.5 + math.pi * 0.25
        lx, ly = math.cos(la) * 9.0, 16.0 + math.sin(la) * 9.0
        sc.add_crystal_prism((lx * 0.86, 16.0 + math.sin(la) * 7.8, 0.0), (math.cos(la), math.sin(la), 0.0), 3.6, 1.5, M4, 4 + li, n_sides=4)
    # Brilliant radiant golden-amber multifaceted focusing crystal lens!
    sc.add_faceted_gem((0.0, 16.0, 0.8), (6.0, 6.0, 3.0), M3, 8, n_sides=8)


def _sculpt_spore_bellows_fan(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #17: 5-petal botanical leaf-blade spore diffuser fan inside verdigris-brass shroud."""
    rm = rot_x(18.0)
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.9, 1.95, M1, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # 5 broad curved leaf-shaped brass & verdigris diffuser impeller petals
    for bi in range(5):
        ba = bi * math.tau / 5.0
        ca, sa = math.cos(ba), math.sin(ba)
        ca2, sa2 = math.cos(ba + 0.45), math.sin(ba + 0.45)
        pts = [
            (ca * 2.5, 13.0 + sa * 2.5, 0.5),
            (ca2 * 5.8, 13.0 + sa2 * 5.8, 0.0),
            (ca * 8.4, 13.0 + sa * 8.4, -0.4),
        ]
        sc.add_spline_tube(pts, [1.7, 2.2, 1.1], [1.05, 1.15, 0.72], M2 if bi % 2 == 0 else M4, 2 + bi, n_rings=8, n_sides=6)
    # Outer nozzle vents + glowing spore-lime center hub
    for vi in range(4):
        va = vi * math.pi * 0.5
        sc.sculpt_ellipsoid((math.cos(va) * 10.2, 13.0 + math.sin(va) * 9.8, 0.0), (1.7, 1.7, 1.9), M2, 7)
    sc.sculpt_ellipsoid((0.0, 13.0, 0.4), (3.4, 3.4, 2.8), M4, 8)
    sc.add_faceted_gem((0.0, 13.0, 2.6), (2.6, 2.6, 1.7), M3, 9, n_sides=6)


def _sculpt_mycelium_filter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #18: Hexagonal oak-and-brass honeycomb biological mycelium filter sieve."""
    # Bold hexagonal wooden-brass outer sieve housing
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.8, 2.1, M1, 1, n_seg=6, n_sides=8, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 13.0, 1.3), 7.6, 1.0, M2, 2, n_seg=6, n_sides=6)
    # Inner jade perforated backing disc
    sc.sculpt_ellipsoid((0.0, 13.0, -0.4), (7.4, 7.4, 2.0), M4, 3, relief=RELIEF_CHITIN)
    # 7 luminous cyan-emerald honeycomb mycelium filter nodes arranged in crisp flower-of-life grid!
    sc.add_faceted_gem((0.0, 13.0, 1.6), (2.2, 2.2, 1.6), M3, 4, n_sides=6)
    for ni in range(6):
        na = ni * math.tau / 6.0
        sc.add_faceted_gem((math.cos(na) * 4.5, 13.0 + math.sin(na) * 4.5, 1.4), (1.85, 1.85, 1.4), M3, 5 + ni, n_sides=6)


def _sculpt_herb_mortar_bowl(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #19: Jade-and-brass apothecary herb mortar bowl with diagonal oak pestle & glowing herbs."""
    # Heavy flared carved jade mortar bowl on stepped brass foot
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.2, 0.0), 6.2, 5.6, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 13.2, 0.0), 6.2, 9.6, M1, 2, flat_caps=True, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 13.2, 0.0), 9.6, 1.35, M4, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Glowing mound of freshly crushed luminous emerald-lime herbs & crystals inside the bowl
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (7.2, 3.2, 7.2), M3, 4, relief=RELIEF_GEL_CAUSTIC)
    sc.add_crystal_prism((-3.2, 13.8, 1.2), (-0.35, 0.92, 0.14), 6.2, 2.0, M3, 5, n_sides=6)
    # Bold diagonal carved oak-wood pestle leaning cleanly out to the upper right (+X, +Y)!
    sc.sculpt_capsule((-1.4, 12.6, 0.4), (7.8, 24.4, -0.4), 2.5, 1.85, M2, 6, relief=RELIEF_BARK)
    sc.sculpt_ellipsoid((8.2, 24.8, -0.4), (2.3, 2.3, 2.3), M4, 7)


def _sculpt_vine_cable_spool(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #20: Oak-and-gold double-flanged botanical reel wound with glowing luminescent vine coils."""
    for idx, sx in enumerate((-7.0, 7.0)):
        sc.sculpt_capsule((sx - 0.95, 13.0, 0.0), (sx + 0.95, 13.0, 0.0), 8.2, 8.2, M1, 1 + idx, flat_caps=True, relief=RELIEF_BARK)
        sc.add_ring_torus((sx, 13.0, 0.0), 8.2, 1.2, M2, 3, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    for ci in range(5):
        cx = -4.8 + ci * 2.4
        mid = M3 if ci % 2 == 0 else M4
        sc.add_ring_torus((cx, 13.0, 0.0), 6.2, 1.5, mid, 4 + ci, rot_mat=rot_y(90.0), n_seg=18, n_sides=8)
    # Trailing glowing vine tendril sprouting an emerald leaf tip on the lower right
    lead = [(0.0, 6.4, 4.0), (4.6, 4.6, 5.6), (9.0, 8.4, 4.6)]
    sc.add_spline_tube(lead, [1.25, 1.15, 0.9], [1.15, 1.05, 0.85], M3, 9, n_rings=10, n_sides=6)
    sc.add_faceted_gem((9.4, 9.0, 4.6), (2.0, 2.4, 1.6), M4, 10, n_sides=6)


def _sculpt_venom_injector_chamber(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #21: Triangular 3-cylinder silver-brass alchemical mixing carousel manifold with dome valve."""
    # Circular stepped silver-brass mixing manifold base & top yoke
    sc.sculpt_capsule((0.0, 2.8, 0.0), (0.0, 5.8, 0.0), 8.6, 8.8, M1, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 5.8, 0.0), 8.8, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # 3 vertical pressurized venom & violet-amethyst mixing cylinders (2 upfront + 1 rear so all 3 read clearly!)
    for ci, (cx, cz, mid) in enumerate(((-4.6, 2.2, M4), (4.6, 2.2, M3), (0.0, -4.4, M1))):
        sc.sculpt_capsule((cx, 5.8, cz), (cx, 18.2, cz), 2.85, 2.75, mid, 3 + ci, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        sc.add_ring_torus((cx, 12.0, cz), 3.15, 0.85, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Heavy arched brass top mixing crown + glowing pressure gem
    sc.sculpt_capsule((0.0, 18.0, 0.0), (0.0, 21.4, 0.0), 7.8, 4.4, M2, 7, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.6, 0.0), (3.0, 2.8, 3.0), M3, 8, n_sides=6)


def _sculpt_amber_gyro_compass(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #23: Botanical armillary astrolabe with gilded gold & jade rings and suspended amber core."""
    rm1 = rot_x(26.0) @ rot_y(16.0)
    rm2 = rot_x(-34.0) @ rot_y(-22.0)
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.8, 1.9, M1, 1, rot_mat=rm1, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.0, 0.0), 6.5, 1.15, M2, 2, rot_mat=rm2, n_seg=20, n_sides=6)
    # 4 botanical leaf compass finials on the outer gold ring
    for ci in range(4):
        ca = ci * math.pi * 0.5
        pt = rm1 @ (math.cos(ca) * 9.0, math.sin(ca) * 9.0, 0.0)
        sc.add_crystal_prism((float(pt[0]), 13.0 + float(pt[1]), float(pt[2])), (math.cos(ca), math.sin(ca), 0.0), 3.2, 1.4, M2 if ci % 2 == 0 else M4, 3 + ci, n_sides=4)
    # Pointed compass needle bar + suspended glowing amber crystal heart
    sc.sculpt_capsule((0.0, 7.6, 0.6), (0.0, 18.4, 0.6), 0.95, 0.95, M1, 7)
    sc.add_faceted_gem((0.0, 13.0, 0.6), (3.6, 4.4, 3.4), M3, 8, n_sides=8)


def _sculpt_root_lattice_frame(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #24: Arched Gothic-druid cathedral trellis frame woven of oak-gold roots & rose window."""
    # Stepped oak-gold sill base
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.4, 3.4, 5.8), 0.75, M1, 1, relief=RELIEF_BARK)
    # Pointed Gothic living-oak arch framing open trellis space (totally unlike flat chitin plate!)
    arch_l = [(-7.4, 5.0, 0.0), (-8.0, 14.4, 0.0), (-4.2, 21.0, 0.0), (0.0, 24.4, 0.0)]
    arch_r = [(7.4, 5.0, 0.0), (8.0, 14.4, 0.0), (4.2, 21.0, 0.0), (0.0, 24.4, 0.0)]
    sc.add_spline_tube(arch_l, [2.1, 2.0, 1.8, 1.5], [1.8, 1.7, 1.5, 1.3], M1, 2, relief=RELIEF_BARK, n_rings=14, n_sides=8)
    sc.add_spline_tube(arch_r, [2.1, 2.0, 1.8, 1.5], [1.8, 1.7, 1.5, 1.3], M1, 3, relief=RELIEF_BARK, n_rings=14, n_sides=8)
    # Diagonal emerald-gold diamond trellis braces crossing the lower arch
    sc.sculpt_capsule((-6.6, 6.2, 0.0), (6.4, 15.6, 0.0), 1.15, 1.15, M4, 4)
    sc.sculpt_capsule((6.6, 6.2, 0.0), (-6.4, 15.6, 0.0), 1.15, 1.15, M4, 5)
    # Radiant gilded circular rose-window ring & glowing emerald-lime gem suspended in upper arch!
    sc.add_ring_torus((0.0, 15.8, 0.4), 5.0, 1.25, M2, 6, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 15.8, 0.8), (3.4, 3.4, 2.2), M3, 7, n_sides=8)


def _sculpt_alchemy_chart_blueprint(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Unfurled parchment alchemical chart on brass rollers with glowing censer sigil."""
    rm = rot_y(-12.0)
    sc.add_beveled_box((0.0, 13.0, 0.0), (16.2, 16.8, 2.4), 0.5, M1, 1, rot_mat=rm)
    for ry in (4.6, 21.4):
        sc.sculpt_capsule((-9.6, ry, 0.4), (9.6, ry, 0.4), 1.85, 1.85, M2, 2, flat_caps=True)
        for sx in (-10.0, 10.0):
            sc.sculpt_ellipsoid((sx, ry, 0.4), (1.7, 2.2, 2.2), M4, 3)
    # Glowing alchemical transmutation circle & central censer-flame diagram on parchment face
    sc.add_ring_torus((0.0, 13.0, 1.7), 5.0, 0.9, M3, 4, rot_mat=rm, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 2.0), (2.7, 3.4, 1.4), M3, 5, n_sides=6)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 8.6, 1.6), (sx, 17.4, 1.6), 0.75, 0.75, M4, 6)


def _sculpt_biomech_scroll_tube(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Diagonal riveted emerald-jade & brass blueprint scroll canister with amber seal."""
    sc.sculpt_capsule((-8.0, 13.0, 0.0), (8.0, 13.0, 0.0), 4.3, 4.3, M1, 1, flat_caps=True, relief=RELIEF_CHITIN)
    for sx in (-8.2, 8.2):
        sc.sculpt_capsule((sx - 1.5, 13.0, 0.0), (sx + 1.5, 13.0, 0.0), 5.2, 5.2, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 13.0, 0.0), 5.5, 1.0, M4, 3, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((0.0, 13.0, 0.0), 4.7, 1.1, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 4.8), (3.4, 3.8, 2.2), M3, 5, n_sides=6)
    sc.add_ring_torus((-4.4, 18.2, 0.0), 2.1, 0.75, M2, 6, n_seg=14, n_sides=6)


def _sculpt_worldtree_holo_slate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Arched oak-gold botanical slate projecting a glowing Worldtree canopy hologram."""
    rm = rot_y(-16.0) @ rot_x(8.0)
    sc.add_beveled_box((0.0, 11.8, 0.0), (16.4, 17.2, 3.6), 1.0, M1, 1, rot_mat=rm, relief=RELIEF_BARK)
    sc.add_beveled_box((0.0, 11.8, 1.5), (12.8, 13.6, 1.5), 0.45, M4, 2, rot_mat=rm)
    for sx in (-8.6, 8.6):
        sc.sculpt_capsule((sx, 6.8, 0.2), (sx, 16.8, 0.2), 1.4, 1.4, M2, 3, flat_caps=True)
    # Glowing floating Worldtree trunk + spreading branching emerald hologram canopy
    sc.sculpt_capsule((0.0, 7.6, 3.4), (0.0, 13.8, 3.4), 1.15, 0.9, M2, 4)
    sc.sculpt_ellipsoid((0.0, 16.2, 3.6), (3.8, 2.5, 1.5), M3, 5)
    for sx in (-3.2, 3.2):
        sc.sculpt_ellipsoid((sx, 14.0, 3.5), (2.2, 1.8, 1.4), M3, 6)
    sc.add_faceted_gem((0.0, 21.4, 0.8), (2.5, 2.5, 1.9), M2, 7, n_sides=8)


# --- Consumables & Stimpacks Bespoke Sculptors ---

def _sculpt_biomech_syringe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Chunky Bio-Mech Auto-Injector Syringe with T-plunger, armored bio-ribs, liquid barrel & needle."""
    sc.add_beveled_box((0.0, 2.8, 0.0), (9.6, 2.4, 3.4), 0.6, M2, 1)
    sc.sculpt_capsule((0.0, 3.8, 0.0), (0.0, 8.4, 0.0), 2.1, 2.1, M4, 2)
    sc.add_beveled_box((0.0, 8.6, 0.0), (11.8, 2.4, 4.6), 0.55, M1, 3)
    sc.sculpt_capsule((0.0, 9.2, 0.0), (0.0, 18.8, 0.0), 3.8, 3.7, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-3.9, 3.9):
        sc.sculpt_capsule((sx, 9.2, 0.0), (sx, 18.8, 0.0), 1.15, 1.15, M1, 5)
    for ry in (11.8, 15.8):
        sc.add_ring_torus((0.0, ry, 0.0), 4.3, 0.9, M2, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 3.4, 1.55, M1, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 26.2, 0.0), 1.05, 0.55, M2, 8)


def _sculpt_twin_cartridge_syringe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Distinct Twin-Cartridge Spore Booster Syringe with side accelerator pod & forked nozzle."""
    # Ergonomic looped thumb-ring plunger base
    sc.add_ring_torus((0.0, 3.4, 0.0), 3.4, 1.15, M2, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.2, 0.0), (0.0, 9.6, 0.0), 2.0, 2.2, M4, 2)
    sc.add_beveled_box((0.0, 9.6, 0.0), (11.4, 2.4, 4.8), 0.55, M1, 3)
    # Twin parallel glowing spore-lime booster glass ampoule barrels!
    for sx in (-2.5, 2.5):
        sc.sculpt_capsule((sx, 10.2, 0.0), (sx, 19.2, 0.0), 2.35, 2.3, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.add_beveled_box((0.0, 14.8, 0.0), (9.8, 2.0, 4.2), 0.45, M2, 5)
    # Tapered injector manifold collar & long chrome needle spire
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 4.4, 1.6, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.4, 0.0), 1.05, 0.55, M1, 7)


def _sculpt_botanical_decanter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall leaf-cradled teardrop crystal mana decanter with sapphire spore nectar & leaf stopper."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 5.6, 6.4, M2, 1, flat_caps=True)
    # Teardrop glowing mana decanter belly
    sc.sculpt_ellipsoid((0.0, 10.2, 0.0), (7.0, 6.4, 6.8), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((0.0, 13.0, 0.0), (0.0, 20.0, 0.0), 5.4, 2.3, M4, 3, flat_caps=True)
    # 3 upward curved jade botanical cradle leaves gripping the decanter belly
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        cx, cz = math.cos(la), math.sin(la)
        pts = [(cx * 5.4, 4.6, cz * 5.4), (cx * 7.8, 10.4, cz * 7.8), (cx * 4.4, 16.2, cz * 4.4)]
        sc.add_spline_tube(pts, [1.5, 1.65, 0.85], [1.05, 1.15, 0.65], M1, 4 + li, n_rings=10, n_sides=6)
    sc.add_ring_torus((0.0, 19.6, 0.0), 3.2, 0.95, M2, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 20.0, 0.0), (0.0, 1.0, 0.0), 5.4, 2.3, M2, 8, n_sides=6)


def _sculpt_sap_pressurized_canister(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hexagonal silver-and-gold pressurized druid mana canister with twin sight strips & pressure dome."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (12.8, 3.0, 11.4), 0.7, M4, 1)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 18.0, 0.0), 6.6, 6.4, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-3.0, 3.0):
        sc.sculpt_capsule((sx, 7.2, 5.2), (sx, 16.0, 5.2), 1.65, 1.65, M3, 3, relief=RELIEF_GEL_CAUSTIC)
    for ry in (6.6, 17.2):
        sc.add_ring_torus((0.0, ry, 0.0), 7.0, 1.2, M2, 4, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.sculpt_capsule((0.0, 18.0, 0.0), (0.0, 21.4, 0.0), 4.2, 3.2, M4, 5, flat_caps=True)
    # Top pressure gauge wheel loop
    sc.add_ring_torus((0.0, 23.0, 0.0), 2.8, 0.9, M2, 6, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 23.0, 0.0), (1.7, 1.7, 1.7), M3, 7)


def _sculpt_crossed_alchemical_vials(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """X-crossed twin crimson HP & cyan MP glass ampoules locked in a central brass alchemical clasp."""
    # Left-leaning crimson heal tube & right-leaning cyan mana tube forming an iconic X!
    sc.sculpt_capsule((-6.2, 4.0, -0.4), (5.6, 21.8, -0.4), 3.3, 3.1, M2, 1, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((6.2, 4.0, 0.4), (-5.6, 21.8, 0.4), 3.3, 3.1, M3, 2, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # Cork stoppers & brass collars capping both crossed tops & bottoms
    for sx, mid_cap in ((-5.6, M1), (5.6, M1)):
        sc.sculpt_ellipsoid((sx, 22.8, 0.0), (2.4, 2.2, 2.4), M4, 3)
        sc.sculpt_ellipsoid((-sx * 1.1, 3.6, 0.0), (2.8, 2.4, 2.8), mid_cap, 4)
    # Ornate central brass cross-clasp ring & radiant crystal core locking front of both ampoules
    sc.add_ring_torus((0.0, 13.0, 2.2), 4.6, 1.25, M1, 5, n_seg=18, n_sides=8)
    sc.add_faceted_gem((0.0, 13.0, 3.6), (2.5, 2.9, 1.7), M1, 6, n_sides=6)


def _sculpt_worldtree_nectar_chalice(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Living oak-and-gold tree-branch chalice with twining emerald vine handles & golden nectar dome."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 6.2, 3.8, M1, 1, flat_caps=True, relief=RELIEF_BARK)
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M1, 2, relief=RELIEF_BARK)
    # Flared golden-oak ritual cup brimming with luminous amber-gold nectar
    sc.sculpt_capsule((0.0, 10.2, 0.0), (0.0, 17.8, 0.0), 4.2, 7.6, M2, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 17.8, 0.0), 7.6, 1.25, M2, 4, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 18.6, 0.0), (6.4, 3.6, 6.4), M3, 5)
    sc.add_faceted_gem((0.0, 22.0, 0.0), (3.1, 3.8, 3.1), M3, 6, n_sides=8)
    # Twin upward curling emerald vine scroll handles!
    for sx in (-1.0, 1.0):
        vine = [(sx * 5.0, 10.4, 0.0), (sx * 10.4, 14.4, 0.0), (sx * 7.8, 20.6, 0.0)]
        sc.add_spline_tube(vine, [1.45, 1.55, 1.0], [1.2, 1.25, 0.85], M4, 7, n_rings=12, n_sides=8)


def _sculpt_hex_chitin_canteen(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flat hexagonal beetle-chitin armored ward canteen with twin strap lugs & glowing shield crest."""
    # Broad flat-sided hexagonal armored beetle-carapace canteen body
    sc.add_faceted_gem((0.0, 11.6, 0.0), (9.0, 8.6, 5.2), M1, 1, n_sides=6)
    sc.add_ring_torus((0.0, 11.6, 0.0), 8.6, 1.45, M2, 2, n_seg=6, n_sides=6)
    # Embossed golden shield crest & glowing emerald ward jewel on front face
    sc.add_beveled_box((0.0, 11.6, 4.4), (6.2, 7.0, 1.8), 0.65, M2, 3)
    sc.add_faceted_gem((0.0, 11.8, 5.8), (2.9, 3.6, 1.6), M3, 4, n_sides=6)
    # Twin side strap rings + stout canteen cap spout
    for sx in (-8.8, 8.8):
        sc.add_ring_torus((sx, 14.4, 0.0), 2.1, 0.75, M4, 5, n_seg=12, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 22.8, 0.0), 3.0, 2.5, M4, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 22.4, 0.0), 3.1, 0.9, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _sculpt_blossom_lotus_flacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blooming 6-petal gilded lotus crystal flacon holding luminous violet starlight essence."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.6, 0.0), 5.6, 4.6, M4, 1, flat_caps=True)
    # 6 outward-curling emerald & gold lotus calyx petals cradling the glowing flacon heart
    for pi in range(6):
        pa = pi * math.tau / 6.0
        cx, cz = math.cos(pa), math.sin(pa)
        petal = [(cx * 3.8, 4.8, cz * 3.8), (cx * 8.4, 9.2, cz * 8.4), (cx * 9.8, 13.8, cz * 9.8)]
        sc.add_spline_tube(petal, [1.8, 2.1, 0.95], [1.25, 1.35, 0.7], M2 if pi % 2 == 0 else M1, 2 + pi, n_rings=10, n_sides=6)
    # Luminous faceted starlight crystal sphere sitting inside the lotus bloom
    sc.add_faceted_gem((0.0, 12.6, 0.0), (5.8, 6.2, 5.8), M3, 8, n_sides=8)
    # Slim gilded neck & lotus-bud stopper
    sc.sculpt_capsule((0.0, 18.2, 0.0), (0.0, 21.4, 0.0), 2.2, 1.9, M1, 9, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.6, 0.0), (3.1, 2.9, 3.1), M1, 10, n_sides=6)


def _sculpt_acorn_nectar_goblet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Regal golden-oak acorn goblet crowned with twin branching antler handles & glowing amber sun."""
    # Tapering acorn-cup base with textured oak-bark crosshatching
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 5.0, 0.0), 5.4, 3.6, M1, 1, flat_caps=True, relief=RELIEF_BARK)
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (7.2, 6.6, 7.0), M1, 2, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 14.6, 0.0), 7.4, 1.4, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Overflowing blazing amber-sun nectar crystal dome!
    sc.sculpt_ellipsoid((0.0, 16.4, 0.0), (6.0, 4.4, 6.0), M3, 4)
    sc.add_crystal_prism((0.0, 17.0, 0.0), (0.0, 1.0, 0.0), 7.8, 2.9, M3, 5, n_sides=6)
    # Twin upward branching oak-gold antler handles flanking the acorn cup
    for sx in (-1.0, 1.0):
        ant1 = [(sx * 6.6, 13.8, 0.0), (sx * 10.6, 18.2, 0.0), (sx * 9.8, 24.0, 0.0)]
        sc.add_spline_tube(ant1, [1.55, 1.4, 0.8], [1.3, 1.15, 0.7], M2, 6, n_rings=10, n_sides=6)
        ant2 = [(sx * 8.6, 16.4, 0.0), (sx * 11.2, 19.6, 0.0)]
        sc.sculpt_capsule(ant2[0], ant2[1], 1.05, 0.65, M4, 7)


def _sculpt_spined_resin_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stout faceted jade-silver globe flask ringed with 6 frost-thorn spikes & cyan frost core."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 4.8, 0.0), 5.6, 6.4, M4, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (7.4, 7.2, 7.2), M1, 2, relief=RELIEF_CHITIN)
    sc.add_ring_torus((0.0, 11.4, 0.0), 7.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # 6 bold crystalline frost-resin thorns jutting radially around the equator!
    for si in range(6):
        sa = si * math.tau / 6.0
        sc.add_crystal_prism((math.cos(sa) * 6.8, 11.4, math.sin(sa) * 6.8), (math.cos(sa), 0.16, math.sin(sa)), 4.6, 1.65, M3, 4 + si, n_sides=4)
    sc.add_faceted_gem((0.0, 11.4, 6.8), (3.0, 3.4, 2.0), M3, 10, n_sides=6)
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 21.8, 0.0), 3.1, 2.6, M2, 11, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.8, 2.4, 2.8), M3, 12, n_sides=6)


def _sculpt_plague_skull_jug(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pot-bellied amethyst-and-brass alchemical battle jug with twin serpent-neck handles & lime eye."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.2, 0.0), 6.0, 6.8, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (8.2, 7.2, 7.6), M1, 2, relief=RELIEF_SCALES)
    # Front silver alchemical seal ring & glowing toxic-lime eye jewel
    sc.add_ring_torus((0.0, 11.4, 6.4), 4.2, 1.0, M4, 3, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 7.0), (3.4, 3.8, 2.1), M3, 4, n_sides=6)
    # Twin S-curved brass serpent-neck shoulder handles
    for sx in (-1.0, 1.0):
        serp = [(sx * 7.2, 11.4, 0.0), (sx * 11.0, 15.8, 0.0), (sx * 6.4, 21.6, 0.0)]
        sc.add_spline_tube(serp, [1.65, 1.5, 0.9], [1.4, 1.25, 0.75], M2, 5, n_rings=12, n_sides=8)
    sc.sculpt_capsule((0.0, 17.6, 0.0), (0.0, 21.8, 0.0), 3.8, 3.1, M4, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 21.2, 0.0), 3.8, 1.0, M2, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 23.0, 0.0), (2.7, 2.1, 2.7), M3, 8)


# --- Structures Bespoke Sculptors ---

def _sculpt_spore_cap_lantern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #1: Curved oak-and-brass shepherd stem holding a glowing spotted mushroom spore lantern."""
    # Grounded oak-wood root pedestal + gently arching shepherd trunk
    sc.add_beveled_box((0.0, 3.2, 0.0), (13.4, 3.0, 11.8), 0.8, M1, 1, relief=RELIEF_BARK)
    stem = [(-3.2, 4.4, 0.0), (-4.6, 11.6, 0.0), (-1.4, 17.4, 0.0), (1.0, 20.4, 0.0)]
    sc.add_spline_tube(stem, [2.6, 2.2, 1.85, 1.65], [2.4, 2.0, 1.7, 1.5], M1, 2, relief=RELIEF_BARK, n_rings=14, n_sides=8)
    # Broad umbrella mushroom cap in radiant emerald-jade rimmed in brass & glowing lime spots!
    sc.sculpt_ellipsoid((0.8, 20.6, 0.0), (9.4, 4.6, 8.8), M4, 3, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.8, 18.8, 0.0), 9.0, 1.15, M2, 4, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Glowing spore gill underside + 3 dangling luminescent lime spore droplets!
    sc.sculpt_ellipsoid((0.8, 18.0, 0.0), (7.4, 2.4, 7.0), M3, 5)
    for dx, dy, dz in ((-3.6, 13.8, 1.4), (5.2, 14.4, 1.0), (1.4, 12.6, 2.8)):
        sc.add_faceted_gem((dx, dy, dz), (1.7, 2.3, 1.7), M3, 6, n_sides=6)
    for sx, sy, sz in ((-3.4, 22.8, 3.4), (3.8, 22.4, 3.0), (0.8, 24.4, 1.2)):
        sc.sculpt_ellipsoid((sx, sy, sz), (1.7, 1.2, 1.7), M3, 7)


def _sculpt_worldtree_beacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #2: Twining golden-oak Worldtree beacon cradling a floating emerald crystal & leaf halo."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (13.4, 3.2, 13.4), 0.85, M1, 1, relief=RELIEF_BARK)
    # Twin spiraling golden-oak root pillars rising around a glowing sap vein
    for phase, pid in ((0.0, 2), (math.pi, 3)):
        pts = []
        for k in range(14):
            t = k / 13.0
            ang = phase + t * math.pi * 1.4
            r = 3.2 - t * 0.8
            pts.append((math.cos(ang) * r, 4.8 + t * 12.8, math.sin(ang) * r))
        sc.add_spline_tube(pts, [1.75] * 14, [1.55] * 14, M1, pid, relief=RELIEF_BARK, n_rings=14, n_sides=6)
    # Spreading emerald-gold blossom calyx cradling the radiant floating emerald crystal!
    sc.add_ring_torus((0.0, 17.6, 0.0), 6.2, 1.2, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        leaf = [(sx * 4.4, 17.2, 0.0), (sx * 8.8, 20.6, 0.0), (sx * 8.2, 24.6, 0.0)]
        sc.add_spline_tube(leaf, [1.7, 1.6, 0.85], [1.15, 1.05, 0.6], M4, 5, n_rings=10, n_sides=6)
    sc.add_faceted_gem((0.0, 21.8, 0.0), (4.2, 5.0, 4.2), M3, 6, n_sides=8)


def _sculpt_alchemical_hanging_lamp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #3: Octagonal aged-brass & silver plague street lantern with swirling amethyst orb."""
    sc.add_crystal_prism((0.0, 6.0, 0.0), (0.0, -1.0, 0.0), 4.0, 2.2, M4, 1, n_sides=6)
    sc.add_beveled_box((0.0, 6.4, 0.0), (13.4, 2.5, 13.4), 0.55, M1, 2)
    sc.add_faceted_gem((0.0, 12.8, 0.0), (5.0, 5.6, 5.0), M3, 3, n_sides=8)
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        rx, rz = math.cos(ra) * 6.6, math.sin(ra) * 6.6
        sc.sculpt_capsule((rx, 7.2, rz), (rx, 17.8, rz), 1.0, 1.0, M2, 4 + ri)
    sc.add_beveled_box((0.0, 18.0, 0.0), (16.2, 2.3, 16.2), 0.55, M1, 8)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.4, 0.0), 6.6, 2.2, M4, 9, flat_caps=True)
    sc.add_ring_torus((0.0, 24.0, 0.0), 2.4, 0.85, M2, 10, n_seg=14, n_sides=6)


def _sculpt_bio_incubator_vat(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #5: Cylindrical brass-and-jade bio-incubator tank with glowing emerald embryo core."""
    # Heavy riveted jade-silver laboratory console plinth
    sc.add_beveled_box((0.0, 4.2, 0.0), (17.6, 4.8, 12.4), 0.9, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Tall glowing translucent spore-lime cylindrical incubation chamber!
    sc.sculpt_capsule((0.0, 6.6, 0.0), (0.0, 19.8, 0.0), 5.6, 5.6, M3, 2, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # Heavy brass lower & upper containment flanges + 3 protective silver struts
    for ry in (7.4, 19.2):
        sc.add_ring_torus((0.0, ry, 0.0), 6.4, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(sa) * 6.6, 7.0, math.sin(sa) * 6.6), (math.cos(sa) * 6.6, 19.6, math.sin(sa) * 6.6), 1.05, 1.05, M4, 4 + si)
    # Domed brass pressure lid + curved side bio-feed siphon pipe
    sc.sculpt_ellipsoid((0.0, 20.6, 0.0), (5.8, 3.0, 5.8), M2, 7)
    sc.sculpt_capsule((0.0, 22.8, 0.0), (0.0, 25.2, 0.0), 2.2, 1.6, M4, 8, flat_caps=True)
    feed = [(6.2, 17.6, 0.0), (9.8, 14.4, 0.0), (8.2, 6.2, 0.0)]
    sc.add_spline_tube(feed, [1.25, 1.25, 1.25], [1.2, 1.2, 1.2], M4, 9, n_rings=10, n_sides=6)


def _sculpt_alchemy_distillation_still(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #7: Master brass-and-amethyst alchemy distillation still with dome hood & spiral coil."""
    # Stepped laboratory hearth platform
    sc.add_beveled_box((0.0, 3.4, 0.0), (19.2, 3.4, 11.8), 0.75, M4, 1)
    # Left brass-amethyst boiling alembic kettle + domed copper-brass swan-neck hood
    sc.sculpt_ellipsoid((-3.8, 10.6, 0.0), (6.0, 5.6, 5.8), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-3.8, 14.4, 0.0), 5.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((-3.8, 14.4, 0.0), (-3.8, 20.2, 0.0), 4.6, 2.2, M1, 4, flat_caps=True)
    sc.add_faceted_gem((-3.8, 10.6, 5.6), (2.4, 2.6, 1.6), M3, 5, n_sides=6)
    # Sweeping overhead silver vapor pipe arching to the right condenser coil & glowing lime flask!
    arch = [(-3.8, 20.4, 0.0), (0.8, 24.4, 0.0), (6.2, 21.8, 0.0), (6.4, 15.0, 0.0)]
    sc.add_spline_tube(arch, [1.5, 1.4, 1.3, 1.2], [1.4, 1.3, 1.2, 1.15], M2, 6, n_rings=14, n_sides=8)
    for ry in (15.6, 13.0, 10.4):
        sc.add_ring_torus((6.4, ry, 0.0), 2.8, 0.85, M2, 7, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)
    # Glowing toxic-lime distillate receiver flask on right side of plinth
    sc.sculpt_ellipsoid((6.4, 7.6, 0.0), (3.8, 3.6, 3.8), M3, 8, relief=RELIEF_GEL_CAUSTIC)


def _sculpt_worldtree_root_pillar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #10: Massive living golden-oak twin root-buttress barrier wall with glowing amber core."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (19.0, 3.6, 9.2), 0.85, M1, 1, relief=RELIEF_BARK)
    # Twin gnarled oak-gold treant buttress columns crowned with emerald foliage
    for idx, sx in enumerate((-7.0, 7.0)):
        sc.add_beveled_box((sx, 12.6, 0.0), (4.6, 15.6, 6.8), 0.9, M1, 2 + idx, relief=RELIEF_BARK)
        sc.add_ring_torus((sx, 19.8, 0.0), 3.0, 0.9, M2, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx, 22.0, 0.0), (3.6, 2.8, 3.4), M4, 5 + idx, relief=RELIEF_SCALES)
    # Woven living golden-amber energy vines spanning between the twin root buttresses!
    for ry in (8.6, 12.8, 17.0):
        sc.sculpt_capsule((-5.0, ry, 0.0), (5.0, ry, 0.0), 1.45, 1.45, M3, 7)
    sc.add_faceted_gem((0.0, 12.8, 1.6), (3.6, 4.6, 2.1), M3, 8, n_sides=8)


# --- Boss Summons & S18/E11 Relics Bespoke Sculptors ---

def _sculpt_morbus_censer_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S18 Summon: Ritual Aged-Brass & Silver Plague Censer Thurible billowing toxic-lime crystal."""
    # Ornate footed brass Gothic censer pedestal
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 5.0, 0.0), 6.2, 3.6, M1, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 5.2, 0.0), 4.4, 1.0, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Wide scalloped brass-and-amethyst incense cauldron bowl
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.4, 5.2, 7.0), M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.0, 0.0), 7.6, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Twin sweeping silver-amethyst side suspension chains arching up to a top hanging ring!
    for sx in (-1.0, 1.0):
        ch = [(sx * 7.2, 13.2, 0.0), (sx * 8.6, 18.6, 0.0), (sx * 2.8, 24.0, 0.0)]
        sc.add_spline_tube(ch, [1.25, 1.15, 1.05], [1.15, 1.05, 0.95], M2, 5, n_rings=12, n_sides=6)
        # Side alchemical plague exhaust spouts venting amethyst gas
        sc.sculpt_capsule((sx * 6.8, 10.8, 0.0), (sx * 10.4, 12.0, 0.0), 1.65, 1.25, M4, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 24.4, 0.0), 2.4, 0.9, M1, 7, n_seg=14, n_sides=6)
    # Billowing toxic-lime plague incense flame-crystal rising through the open thurible!
    sc.add_faceted_gem((0.0, 15.6, 0.0), (4.8, 5.2, 4.6), M3, 8, n_sides=6)
    sc.add_crystal_prism((0.0, 16.0, 0.0), (0.0, 1.0, 0.0), 7.8, 2.7, M3, 9, n_sides=6)
    sc.add_faceted_gem((0.0, 10.6, 6.8), (2.4, 2.8, 1.6), M4, 10, n_sides=6)


def _sculpt_yggdrakon_acorn_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E11 Summon: Monumental Golden-Oak & Amber Worldtree Dragon-Acorn flanked by emerald antlers."""
    # Tapering gleaming golden-amber acorn seed body coming to a proud tip at the base
    sc.add_crystal_prism((0.0, 8.6, 0.0), (0.0, -1.0, 0.0), 6.6, 4.2, M3, 1, n_sides=8, tip_frac=0.65)
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (6.4, 7.2, 6.2), M3, 2)
    # Sculpted ancient oak-gold textured cupola cap crowning the giant acorn!
    sc.sculpt_ellipsoid((0.0, 16.6, 0.0), (7.6, 4.4, 7.2), M1, 3, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 14.8, 0.0), 7.6, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.sculpt_capsule((0.0, 20.0, 0.0), (0.0, 24.8, 0.0), 2.0, 1.35, M1, 5, relief=RELIEF_BARK)
    # Twin heroic sweeping emerald-wood & gold dragon antlers arching proudly upward from the cap!
    for sx in (-1.0, 1.0):
        ant = [(sx * 6.0, 16.6, 0.0), (sx * 10.6, 20.4, 0.0), (sx * 9.8, 25.6, 0.0)]
        sc.add_spline_tube(ant, [1.75, 1.5, 0.85], [1.45, 1.25, 0.7], M4, 6, relief=RELIEF_BARK, n_rings=12, n_sides=8)
        tine = [(sx * 8.8, 19.0, 0.0), (sx * 6.0, 23.6, 0.0)]
        sc.sculpt_capsule(tine[0], tine[1], 1.15, 0.65, M2, 7)
    # Luminous emerald-gold Worldtree heart sigil embossed on the front of the acorn
    sc.add_faceted_gem((0.0, 10.6, 6.0), (2.9, 3.6, 1.8), M4, 8, n_sides=8)


def _sculpt_morbus_beak_mask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S18 Relic #1: Iconic 3D Plague-Doctor Amethyst & Brass Bird-Beak Mask with glowing lime goggles."""
    # Sculpted curved amethyst-leather cranial mask hood
    sc.sculpt_ellipsoid((-1.6, 13.8, -1.6), (6.8, 8.2, 6.4), M4, 1, relief=RELIEF_BROCADE)
    # Brass forehead ridge & stitched temple trim band
    sc.add_ring_torus((-1.6, 18.2, -1.2), 6.4, 1.15, M1, 2, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    # Iconic long curving hooked aged-brass plague-doctor bird beak jutting boldly toward +X/+Z!
    beak = [(-0.2, 13.0, 2.2), (4.2, 11.6, 5.2), (8.6, 8.8, 6.8), (11.2, 5.6, 6.4)]
    sc.add_spline_tube(beak, [4.0, 3.0, 1.9, 0.65], [3.6, 2.6, 1.6, 0.55], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=8)
    # Twin prominent silver-rimmed circular goggle lenses glowing toxic lime-green!
    for sx, pz in ((-3.4, 3.8), (2.2, 4.4)):
        sc.add_ring_torus((sx, 16.0, pz), 3.1, 0.95, M2, 4, rot_mat=rot_y(-22.0), n_seg=16, n_sides=6)
        sc.add_faceted_gem((sx, 16.0, pz + 0.6), (2.4, 2.4, 1.5), M3, 5, n_sides=8)
    # Side brass-and-silver plague filtration respirator canister on cheek
    sc.sculpt_capsule((-6.8, 10.0, 0.4), (-9.6, 9.2, 1.6), 2.4, 2.2, M2, 6, flat_caps=True)
    sc.add_ring_torus((-9.2, 9.3, 1.5), 2.3, 0.7, M1, 7, rot_mat=rot_y(70.0), n_seg=14, n_sides=6)


def _sculpt_morbus_plague_alembic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S18 Relic #2: Master Twin-Bulb Hourglass Alembic in silver-brass Gothic frame."""
    # Ornate silver laboratory base & tall arched brass frame pillars
    sc.add_beveled_box((0.0, 3.2, 0.0), (14.6, 3.0, 9.6), 0.75, M2, 1)
    for sx in (-6.4, 6.4):
        sc.sculpt_capsule((sx, 4.6, 0.0), (sx, 20.6, 0.0), 1.35, 1.35, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 12.6, 0.0), 1.9, 0.7, M1, 3, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    sc.add_beveled_box((0.0, 21.2, 0.0), (14.4, 2.6, 9.2), 0.7, M2, 4)
    # Lower glowing toxic-lime distillation bulb + upper amethyst-violet vapor condenser bulb!
    sc.sculpt_ellipsoid((0.0, 8.6, 0.0), (5.0, 4.4, 4.8), M3, 5, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((0.0, 12.4, 0.0), (0.0, 15.2, 0.0), 1.9, 1.9, M1, 6)
    sc.sculpt_ellipsoid((0.0, 17.6, 0.0), (4.4, 3.8, 4.2), M4, 7, relief=RELIEF_GEL_CAUSTIC)
    # Curved top siphon finial & brass calibration ring
    sc.add_ring_torus((0.0, 13.8, 0.0), 3.6, 0.9, M1, 8, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 0.0), (2.7, 2.6, 2.7), M3, 9, n_sides=6)


def _sculpt_morbus_blight_censer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S18 Relic #3: Suspended Spherical Perforated Armillary Plague-Orb (distinct from footed censer!)."""
    # Top silver hanging suspension ring & finial post
    sc.add_ring_torus((0.0, 23.4, 0.0), 2.7, 0.9, M4, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 21.6, 0.0), 1.6, 1.4, M1, 2)
    # Blazing toxic-lime incense core orb glowing inside crossed aged-brass & silver armillary cage rings!
    sc.add_faceted_gem((0.0, 12.2, 0.0), (5.4, 5.4, 5.4), M3, 3, n_sides=8)
    sc.add_ring_torus((0.0, 12.2, 0.0), 7.6, 1.45, M1, 4, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 12.2, 0.0), 7.4, 1.35, M4, 5, rot_mat=rot_y(45.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 12.2, 0.0), 7.4, 1.35, M1, 6, rot_mat=rot_y(-45.0), n_seg=22, n_sides=8)
    # 6 protruding amethyst-violet alchemical spice-spikes jutting around the armillary sphere + bottom tassel!
    for si in range(6):
        sa = si * math.tau / 6.0
        sc.add_crystal_prism((math.cos(sa) * 7.4, 12.2, math.sin(sa) * 7.4), (math.cos(sa), 0.0, math.sin(sa)), 3.8, 1.35, M2, 7 + si, n_sides=4)
    sc.add_crystal_prism((0.0, 4.8, 0.0), (0.0, -1.0, 0.0), 3.4, 1.8, M2, 13, n_sides=6)


def _sculpt_morbus_alchemy_tome(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S18 Relic #4: Open Spread Alchemical Plague Grimoire with rising glowing toxic biohazard sigil!"""
    # Left & right open violet covers angled like an open spellbook cradle
    rm_l = rot_z(24.0) @ rot_x(20.0)
    rm_r = rot_z(-24.0) @ rot_x(20.0)
    sc.add_beveled_box((-5.6, 8.6, 0.0), (11.2, 2.2, 13.4), 0.45, M1, 1, rot_mat=rm_l, relief=RELIEF_BROCADE)
    sc.add_beveled_box((5.6, 8.6, 0.0), (11.2, 2.2, 13.4), 0.45, M1, 2, rot_mat=rm_r, relief=RELIEF_BROCADE)
    # Bright open silver-parchment pages fanning above covers
    sc.add_beveled_box((-5.0, 10.2, 0.2), (9.8, 2.0, 11.8), 0.35, M4, 3, rot_mat=rm_l)
    sc.add_beveled_box((5.0, 10.2, 0.2), (9.8, 2.0, 11.8), 0.35, M4, 4, rot_mat=rm_r)
    # Brass central spine bar beneath the open crease
    sc.sculpt_capsule((0.0, 6.4, -6.2), (0.0, 6.4, 6.2), 2.1, 2.1, M2, 5, flat_caps=True)
    # Floating rising glowing toxic-lime tri-lobe biohazard crystal hovering above the open pages!
    sc.add_ring_torus((0.0, 18.2, 0.5), 4.8, 0.95, M2, 6, rot_mat=rot_x(12.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 18.2, 0.5), (2.8, 3.2, 2.4), M3, 7, n_sides=6)
    for bi in range(3):
        ba = bi * math.tau / 3.0 + math.pi * 0.5
        sc.add_ring_torus((math.cos(ba) * 3.8, 18.2 + math.sin(ba) * 3.8, 1.0), 1.9, 0.65, M3, 8 + bi, n_seg=12, n_sides=6)


def _sculpt_yggdrakon_antler(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E11 Relic #1: Majestic Branching Ancient Oak-Gold Treant-Dragon Antler with emerald blooms."""
    # Gilded ancient oak-wood antler crown bur base
    sc.sculpt_ellipsoid((0.0, 5.0, 0.0), (5.8, 3.2, 4.2), M2, 1, relief=RELIEF_BARK)
    sc.add_faceted_gem((0.0, 6.0, 3.4), (2.7, 3.2, 1.9), M3, 2, n_sides=8)
    # Twin grand symmetrical multi-forked ancient oak-gold stag-dragon antlers!
    for sx in (-1.0, 1.0):
        main = [(sx * 2.4, 5.4, 0.0), (sx * 8.2, 10.6, 0.0), (sx * 10.2, 18.2, -0.4), (sx * 7.8, 24.4, -0.8)]
        sc.add_spline_tube(main, [2.4, 2.1, 1.6, 0.8], [2.0, 1.75, 1.35, 0.7], M1, 3, relief=RELIEF_BARK, n_rings=14, n_sides=8)
        # Inner upper golden-tipped fork tine
        tine1 = [(sx * 8.6, 13.6, 0.0), (sx * 5.2, 18.6, 0.6), (sx * 3.6, 22.8, 0.8)]
        sc.add_spline_tube(tine1, [1.5, 1.25, 0.7], [1.3, 1.1, 0.65], M2, 4, n_rings=10, n_sides=6)
        # Outer brow tine crowned with emerald foliage leaf tuft & suspended amber bud!
        tine2 = [(sx * 7.6, 10.2, 0.2), (sx * 11.4, 12.8, 0.6)]
        sc.sculpt_capsule(tine2[0], tine2[1], 1.35, 0.75, M1, 5)
        sc.sculpt_ellipsoid((sx * 9.8, 17.6, 0.8), (2.6, 2.0, 2.0), M4, 6)
        sc.add_faceted_gem((sx * 5.6, 18.4, 1.4), (1.8, 2.3, 1.6), M3, 7, n_sides=6)


def _sculpt_yggdrakon_worldtree_heart(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E11 Relic #2: Radiant Faceted Emerald-Jade Worldtree Life-Heart embraced by golden oak roots."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.4, 0.0), 5.2, 6.4, M1, 1, flat_caps=True, relief=RELIEF_BARK)
    # Brilliant faceted radiant emerald-jade heart crystal
    sc.add_faceted_gem((0.0, 14.2, 0.0), (6.0, 7.6, 5.6), M3, 2, n_sides=8)
    # 4 spiraling ancient oak-gold root ribs cradling the beating emerald heart
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ra), math.sin(ra)
        pts = [(cx * 5.2, 5.4, cz * 5.2), (cx * 8.8, 13.6, cz * 8.8), (cx * 4.8, 21.8, cz * 4.8)]
        sc.add_spline_tube(pts, [1.6, 1.5, 0.9], [1.35, 1.25, 0.8], M1 if ri % 2 == 0 else M4, 3 + ri, relief=RELIEF_BARK, n_rings=12, n_sides=6)
    # Golden blossom crown & tilted gold sun-vine ring
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.6, 1.05, M2, 7, rot_mat=rot_x(44.0) @ rot_z(22.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (2.7, 2.9, 2.7), M2, 8, n_sides=6)


def _sculpt_yggdrakon_amber_aegis(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E11 Relic #3: Leaf-Crested Oval Emerald & Oak-Gold Forest Aegis Shield with amber dragon-eye."""
    # Broad cambered living-emerald oval shield body framed by thick golden-oak border rim
    sc.add_shield_crest((0.0, 13.0, 0.0), 16.8, 21.2, 3.0, 2.8, M1, M2, M3, part_base=1, shape="heater", relief=RELIEF_BARK)
    # Twin arching golden-oak branch crest flourishes jutting from upper corners
    for sx in (-1.0, 1.0):
        br = [(sx * 7.2, 19.6, 0.6), (sx * 10.6, 23.2, 0.2), (sx * 8.6, 26.0, -0.2)]
        sc.add_spline_tube(br, [1.65, 1.45, 0.85], [1.2, 1.1, 0.65], M4, 5, relief=RELIEF_BARK, n_rings=10, n_sides=6)
    # Blazing golden-amber dragon-eye resin jewel & golden ring locked dead-center on shield boss
    sc.add_ring_torus((0.0, 13.4, 3.8), 4.6, 1.05, M2, 6, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 4.5), (3.5, 4.4, 2.2), M3, 7, n_sides=8)


def _sculpt_yggdrakon_druid_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E11 Relic #4: Carved Arched Jade-Emerald Monolith Rune-Stele bound in golden oak roots."""
    rm = rot_y(12.0)
    # Weathered jade monolith stepped pedestal & arched stone tablet body
    sc.add_beveled_box((0.0, 3.6, 0.0), (15.8, 3.4, 6.8), 0.8, M4, 1, rot_mat=rm, relief=RELIEF_BARK)
    sc.add_beveled_box((0.0, 13.4, 0.0), (14.4, 17.4, 4.8), 1.4, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT, top_scale=0.80)
    # Gilded oak-gold root brackets clasping the stone edges
    for sx in (-1.0, 1.0):
        br = [(sx * 7.2, 5.2, 1.2), (sx * 7.6, 12.8, 1.4), (sx * 5.8, 21.0, 1.0)]
        sc.add_spline_tube(br, [1.5, 1.4, 1.05], [1.3, 1.2, 0.9], M2, 3, relief=RELIEF_BARK, n_rings=12, n_sides=6)
    # Glowing ancient branching Worldtree rune carvings etched boldly across the jade stele!
    sc.sculpt_capsule((0.0, 7.2, 2.7), (0.0, 19.6, 2.4), 1.15, 1.0, M3, 5)
    for sy, span in ((16.2, 4.4), (12.2, 3.8), (8.6, 3.0)):
        sc.sculpt_capsule((-span, sy, 2.6), (span, sy, 2.6), 0.95, 0.95, M3, 6)
    sc.add_faceted_gem((0.0, 18.8, 2.9), (2.4, 2.6, 1.5), M3, 7, n_sides=6)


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
# 64 UNIQUE BATCH 05 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 BIO-MECH / ALCHEMY / DRUID MATERIALS, COMPONENTS & BLUEPRINTS
    #    #01..#08 = REQUIRED SHARED BATCH 05 MATERIALS (strictly from base gamedata!)
    # --------------------------------------------------------------------------
    {
        "id": "mat_biomech_ingot",
        "name": "Thỏi Hợp Kim Sinh Cơ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.96, 0.44],
        "desc": "Thỏi hợp kim lục bảo-đồng thau pha bạc ngọc tôi bằng tinh chất thiên nhiên — Vật liệu cốt lõi rèn vũ khí sinh cơ, giáp vỏ và tháp pháo.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "emerald", 2: "brass", 3: "lime_core", 4: "silver"},
            params={"form": "ingot"}, emissive={3: EMI_TOXIC_LIME}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_venom_gland",
        "name": "Tuyến Nọc Độc Sinh Cơ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.58, 1.0, 0.24],
        "desc": "Tuyến nọc xanh chanh phập phồng cố định trong vòng kẹp đồng cổ, trích xuất độc dịch ăn mòn cho bình chưng cất, buồng nén và dược tề giả kim.",
        "sculpt": _fn_sculpt(
            _sculpt_venom_gland, {1: "brass", 2: "silver", 3: "lime_core", 4: "toxic_lime"},
            emissive={3: EMI_TOXIC_LIME}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_spore_capacitor",
        "name": "Tụ Điện Bào Tử Phát Quang",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.48, 0.98, 0.42],
        "desc": "Lõi thủy tinh tích trữ bào tử phát quang màu xanh chanh đặt trong khung ngọc bích-đồng cấp năng lượng sinh học cho ống xúc tác và đèn nấm.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "jade", 2: "brass", 3: "lime_core", 4: "bronze"},
            params={"comp": "reactor"}, emissive={3: EMI_SPORE_GREEN}, yaw=-22.0, pitch=15.0,
        ),
    },
    {
        "id": "mat_chitin_plate",
        "name": "Tấm Giáp Vỏ Kiến Lục Bảo",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 0.56],
        "desc": "Tấm giáp vỏ sinh cơ lục bảo tán đinh đồng thau dẻo dai nhưng siêu cứng, dùng chế tạo xi-lanh gân thép, lưới lọc nấm, khung rễ và bình hộ thuẫn.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "emerald", 2: "brass", 3: "lime_core", 4: "bronze"},
            params={"comp": "plate", "relief": RELIEF_CHITIN}, emissive={3: EMI_EMERALD}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_alchemical_valve",
        "name": "Van Áp Suất Giả Kim",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.76, 0.44, 1.0],
        "desc": "Van đồng-thạch anh tím gắn bánh lái năm chấu điều áp luồng độc dịch và hơi giả kim cho bình cổ ngỗng, tháp chưng cất và đồ án sinh cơ.",
        "sculpt": _fn_sculpt(
            _sculpt_alchemical_valve, {1: "bronze", 2: "brass", 3: "void_core", 4: "aether_violet"},
            emissive={3: EMI_AMETHYST}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_worldtree_sap",
        "name": "Nhựa Cổ Thụ Hổ Phách",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.78, 0.24],
        "desc": "Giọt nhựa hổ phách vàng ròng kết tinh trong đài gỗ sồi khắc phù văn — Nguồn sinh lực tinh khiết chế thấu kính, dây leo, thuốc hồi phục và vách rễ.",
        "sculpt": _fn_sculpt(
            _sculpt_worldtree_sap, {1: "oak_wood", 2: "gold", 3: "gold_core", 4: "emerald"},
            emissive={3: EMI_AMBER_RESIN}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_bio_servo",
        "name": "Bộ Truyền Động Gân Sinh Cơ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.96, 0.54],
        "desc": "Cơ cấu truyền động gân sinh cơ bọc đồng-lục bảo tạo lực kéo linh hoạt cho xi-lanh gân thép, cánh quạt bào tử, lò xo vỏ và ống tiêm siêu tốc.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "emerald", 2: "gold", 3: "lime_core", 4: "bronze"},
            params={"comp": "servo"}, emissive={3: EMI_EMERALD}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_druid_circuit",
        "name": "Vi Mạch Cổ Mộc Cấp V",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.96, 0.62],
        "desc": "Bo mạch sinh cơ Cấp V nền ngọc bích khắc đường dẫn vàng-lục bảo điều khiển tự động cho máy chế tạo cổ mộc, la bàn hồi chuyển và dây leo dẫn năng.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "jade", 2: "gold", 3: "lime_core", 4: "bronze"},
            params={"comp": "circuit"}, emissive={3: EMI_EMERALD}, yaw=-24.0, pitch=16.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS-DROP MATERIALS (S18 Morbus & E11 Yggdrakon — optional recipes!)
    {
        "id": "mat_plague_vial_essence",
        "name": "Tinh Chất Lọ Dịch Hạch Morbus",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.60, 1.0, 0.28],
        "desc": "Tinh chất mù sương độc xanh chanh pha tím thạch anh rớt từ Đại Giả Kim Dịch Hạch Morbus (S18) — Chế tháp chưng cất và bình thợ săn.",
        "sculpt": _fn_sculpt(
            _sculpt_plague_vial_essence, {1: "brass", 2: "silver", 3: "lime_core", 4: "aether_violet"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blight_ore",
        "name": "Quặng Độc Bích Ngọc Morbus",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.58, 1.0, 0.34],
        "desc": "Khối quặng ngọc bích-sắt sáng rực mạch tinh thể độc xanh chanh và tím thạch anh rớt từ Đại Giả Kim Dịch Hạch Morbus (S18) — Đúc lò luyện và thuốc cuồng nộ.",
        "sculpt": _fn_sculpt(
            _sculpt_blight_ore, {1: "verdigris", 2: "aether_violet", 3: "lime_core", 4: "silver"},
            emissive={3: EMI_TOXIC_LIME}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_yggdrakon_amber_bark",
        "name": "Vỏ Gỗ Hổ Phách Cổ Long",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.78, 0.24],
        "desc": "Phiến vỏ gỗ sồi vàng cổ đại rực mạch nhựa hổ phách rớt từ Thần Mộc Cổ Long Yggdrakon (E11) — Dựng vách rễ cổ thụ và chén mật bùng nổ.",
        "sculpt": _fn_sculpt(
            _sculpt_yggdrakon_amber_bark, {1: "oak_wood", 2: "gold", 3: "gold_core", 4: "emerald"},
            emissive={3: EMI_AMBER_RESIN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_emerald_root_crystal",
        "name": "Tinh Thể Rễ Lục Bảo Yggdrakon",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.98, 0.58],
        "desc": "Cụm tinh thể lục bảo-ngọc bích vươn từ chùm rễ sồi vàng rớt từ Thần Mộc Cổ Long Yggdrakon (E11) — Chế trụ đèn cổ thụ và tinh dầu tụ quang.",
        "sculpt": _fn_sculpt(
            _sculpt_emerald_root_crystal, {1: "oak_wood", 2: "gold", 3: "lime_core", 4: "emerald"},
            emissive={3: EMI_EMERALD}, yaw=18.0, pitch=14.0,
        ),
    },

    #    #13..#28 = 16 ADDITIONAL CRAFTABLE BIO-MECH / ALCHEMY / DRUID MATERIALS (0 dead-ends!)
    {
        "id": "mat_alchemical_retort",
        "name": "Bình Chưng Cất Cổ Ngỗng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.62, 1.0, 0.30],
        "desc": "Bình chưng cất thủy tinh cổ cong đặt trên kiềng đồng thau giúp tinh lọc độc dịch cho lưới lọc nấm, buồng nén nọc, đèn sương và ống kép.",
        "sculpt": _fn_sculpt(
            _sculpt_alchemical_retort, {1: "brass", 2: "glass_ice", 3: "lime_core", 4: "aether_violet"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_bio_catalyst_coil",
        "name": "Ống Xoắn Xúc Tác Sinh Cơ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.98, 0.44],
        "desc": "Ống xoắn kép đồng-ngọc bích gia tốc phản ứng xúc tác bào tử cho buồng nén nọc, đèn nấm phát quang và Lư Hương Dịch Hạch Morbus.",
        "sculpt": _fn_sculpt(
            _sculpt_bio_catalyst_coil, {1: "brass", 2: "jade", 3: "lime_core", 4: "bronze"},
            emissive={3: EMI_SPORE_GREEN}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_tendon_piston",
        "name": "Xi-Lanh Gân Thép Lục Bảo",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.78, 0.26],
        "desc": "Xi-lanh thủy lực gân thép nén nhựa sinh cơ tạo lực đẩy chuẩn xác cho cánh quạt phát tán bào tử và ống tiêm ép xung sinh cơ.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "emerald", 2: "gold", 3: "gold_core", 4: "silver"},
            params={"comp": "piston"}, emissive={3: EMI_AMBER_RESIN}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_living_amber_lens",
        "name": "Thấu Kính Hổ Phách Cổ Mộc",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.80, 0.26],
        "desc": "Thấu kính hổ phách đa diện viền lá vàng hội tụ ánh sáng rừng cổ thụ dùng chế la bàn hồi chuyển, đèn sương, tinh dầu tụ quang và hạt giống Yggdrakon.",
        "sculpt": _fn_sculpt(
            _sculpt_living_amber_lens, {1: "oak_wood", 2: "gold", 3: "gold_core", 4: "emerald"},
            emissive={3: EMI_AMBER_RESIN}, yaw=-16.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_spore_bellows_fan",
        "name": "Cánh Quạt Phát Tán Bào Tử",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 1.0, 0.30],
        "desc": "Cánh quạt năm lá đồng-ngọc quay êm khuếch tán làn sương bào tử cho bàn chế tác kỹ sư sinh cơ và ống tiêm siêu tốc bào tử.",
        "sculpt": _fn_sculpt(
            _sculpt_spore_bellows_fan, {1: "verdigris", 2: "brass", 3: "lime_core", 4: "bronze"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_mycelium_filter",
        "name": "Lưới Lọc Sợi Nấm Sinh Học",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 0.98],
        "desc": "Khung lọc lục giác gỗ-đồng đan sợi nấm phát quang thanh lọc tinh chất cho lồng ấp nuôi cấy sinh cơ, bình mana bào tử và dòng chảy nhựa.",
        "sculpt": _fn_sculpt(
            _sculpt_mycelium_filter, {1: "oak_wood", 2: "brass", 3: "cyan_core", 4: "jade"},
            emissive={3: EMI_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_herb_mortar_bowl",
        "name": "Cối Nghiền Thảo Dược Cổ Thụ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.96, 0.56],
        "desc": "Cối đá ngọc bích kèm chày gỗ sồi nghiền nhuyễn thảo dược phát sáng làm nền bào chế mọi bình thuốc hồi phục sinh cơ và chén thánh cổ thụ.",
        "sculpt": _fn_sculpt(
            _sculpt_herb_mortar_bowl, {1: "jade", 2: "oak_wood", 3: "lime_core", 4: "brass"},
            emissive={3: EMI_EMERALD}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_vine_cable_spool",
        "name": "Cuộn Dây Leo Dẫn Sinh Năng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.40, 0.96, 0.52],
        "desc": "Cuộn dây leo phát quang quấn trên trục gỗ sồi-vàng truyền tải ma năng thiên nhiên cho bảng cổ tự, trụ đèn cổ thụ, bình bầu và hạt giống Yggdrakon.",
        "sculpt": _fn_sculpt(
            _sculpt_vine_cable_spool, {1: "oak_wood", 2: "gold", 3: "lime_core", 4: "forest_leaf"},
            emissive={3: EMI_EMERALD}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_venom_injector_chamber",
        "name": "Buồng Nén Nọc Giả Kim",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.76, 0.44, 1.0],
        "desc": "Cụm ba xi-lanh hòa trộn độc dịch áp suất cao bằng bạc-đồng phục vụ ống tiêm tái tạo, bình thợ săn dịch hạch, lồng ấp và Lư Hương Morbus.",
        "sculpt": _fn_sculpt(
            _sculpt_venom_injector_chamber, {1: "silver", 2: "brass", 3: "void_core", 4: "toxic_lime"},
            emissive={3: EMI_AMETHYST}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_druid_cogwheel",
        "name": "Bánh Răng Thần Mộc Mười Chấu",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.96, 0.56],
        "desc": "Bánh răng mười chấu chế từ gỗ sồi hóa đá bọc đồng vàng ăn khớp chuẩn xác cho bàn kỹ sư sinh cơ, bản vẽ lư hương và ống tiêm ép xung.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "brass", 2: "gold", 3: "lime_core", 4: "oak_wood"},
            params={"comp": "gear", "teeth": 10}, emissive={3: EMI_EMERALD}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_amber_gyro_compass",
        "name": "La Bàn Hồi Chuyển Hổ Phách",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.80, 0.28],
        "desc": "Khí cụ hồi chuyển đa vòng bằng vàng-lục bảo giữ cân bằng linh mạch cho máy chế tạo cổ mộc, huyết thanh bản năng và Hạt Giống Cổ Long Yggdrakon.",
        "sculpt": _fn_sculpt(
            _sculpt_amber_gyro_compass, {1: "gold", 2: "emerald", 3: "gold_core", 4: "oak_wood"},
            emissive={3: EMI_AMBER_RESIN}, yaw=18.0, pitch=18.0,
        ),
    },
    {
        "id": "mat_root_lattice_frame",
        "name": "Khung Rễ Mạng Đan Hợp Kim",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.36, 0.96, 0.56],
        "desc": "Khung vòm rễ sồi đan chéo nạm cửa hoa hồng lục bảo cực bền chắc dùng dựng trụ tường ngọc bích, vách rễ Yggdrakon và dược tề phòng hộ.",
        "sculpt": _fn_sculpt(
            _sculpt_root_lattice_frame, {1: "oak_wood", 2: "gold", 3: "lime_core", 4: "emerald"},
            emissive={3: EMI_EMERALD}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_chitin_leaf_spring",
        "name": "Lò Xo Đàn Hồi Vỏ Sinh Cơ",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.78, 0.26],
        "desc": "Cuộn lò xo đàn hồi chế từ hợp kim vỏ kiến xanh-vàng chịu mỏi vĩnh cửu, dùng lắp cuộn đồ án xưởng sinh cơ, bình khiên sương và bình cuồng nộ.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "verdigris", 2: "gold", 3: "gold_core", 4: "emerald"},
            params={"comp": "spring"}, emissive={3: EMI_AMBER_RESIN}, yaw=24.0, pitch=15.0,
        ),
    },
    {
        "id": "mat_blueprint_morbus_censer",
        "name": "Bản Vẽ Lư Hương Dịch Hạch",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.58, 1.0, 0.28],
        "desc": "Bản vẽ giấy da trải rộng trên trục đồng thau khắc họa pháp trận giả kim dùng chế tác Lư Hương Dịch Hạch Morbus.",
        "sculpt": _fn_sculpt(
            _sculpt_alchemy_chart_blueprint, {1: "parchment", 2: "brass", 3: "lime_core", 4: "aether_violet"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_blueprint_biomech_lab",
        "name": "Cuộn Đồ Án Xưởng Sinh Cơ",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.78, 0.26],
        "desc": "Ống cuộn đồ án vỏ lục bảo bịt nắp đồng thau niêm phong dấu sáp hổ phách chứa thiết kế bàn kỹ sư sinh cơ, lồng ấp, tháp chưng cất và lò luyện độc bích.",
        "sculpt": _fn_sculpt(
            _sculpt_biomech_scroll_tube, {1: "emerald", 2: "brass", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_AMBER_RESIN}, yaw=20.0, pitch=16.0, tilt=-32.0,
        ),
    },
    {
        "id": "mat_blueprint_yggdrakon_seed",
        "name": "Bảng Cổ Tự Rừng Cổ Thụ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.40, 0.98, 0.56],
        "desc": "Bảng cổ tự gỗ sồi viền vàng chiếu toàn ảnh tán cây cổ thụ hướng dẫn chế tác Hạt Giống Cổ Long Yggdrakon và Máy Chế Tạo Sinh Cơ Cổ Mộc.",
        "sculpt": _fn_sculpt(
            _sculpt_worldtree_holo_slate, {1: "oak_wood", 2: "gold", 3: "lime_core", 4: "emerald"},
            emissive={3: EMI_EMERALD}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, BIO-STIMPACKS & ALCHEMICAL ELIXIRS (kind: "consumable")
    #    #29..#34 = 6 Heal / Mana / Dual Bio-Alchemical Tonics (heal 160..220, mana 145..195)
    #    #35..#44 = 10 Combat Stimpacks & Elixirs (100% player_2d3d.gd parity, 240..300s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_biomech_heal_tonic",
        "name": "Bình Sinh Lực Nhựa Cổ Thụ",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 165,
        "glow": [1.0, 0.30, 0.42],
        "desc": "Hồi ngay 165 HP — Bình thủy tinh hình tim pha nhựa cổ thụ và thảo dược nghiền giúp phục hồi thương tổn tức thời.",
        "sculpt": _arch_sculpt(
            "potion", {1: "oak_wood", 2: "gold", 3: "potion_crimson", 4: "glass_ice"},
            params={"shape": "heart"}, emissive={3: EMI_CRIMSON}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_bio_regen_syringe",
        "name": "Ống Tiêm Tái Tạo Sinh Cơ",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 215,
        "glow": [1.0, 0.34, 0.38],
        "desc": "Hồi ngay 215 HP — Ống tiêm sinh cơ áp suất cao bơm thẳng huyết thanh tái tạo tế bào cấp tốc giữa trận chiến sinh tử.",
        "sculpt": _fn_sculpt(
            _sculpt_biomech_syringe, {1: "emerald", 2: "gold", 3: "crimson_core", 4: "silver"},
            emissive={3: EMI_CRIMSON}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_spore_mana_flask",
        "name": "Bình Nạp Mana Bào Tử Lam",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 150,
        "glow": [0.34, 0.72, 1.0],
        "desc": "Hồi ngay 150 MP — Bình thủy tinh ôm lá ngọc bích chứa dịch lọc bào tử lam khôi phục nguồn ma năng lập tức.",
        "sculpt": _fn_sculpt(
            _sculpt_botanical_decanter, {1: "jade", 2: "brass", 3: "potion_sapphire", 4: "glass_ice"},
            emissive={3: EMI_BLUE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_druid_mana_cell",
        "name": "Bình Nén Mana Dịch Cổ Thụ",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 195,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Hồi ngay 195 MP — Bình áp suất lục giác vỏ bạc-vàng nén đầy dịch ma năng tinh khiết duy trì thi triển kỹ năng liên hoàn.",
        "sculpt": _fn_sculpt(
            _sculpt_sap_pressurized_canister, {1: "silver", 2: "gold", 3: "cyan_core", 4: "jade"},
            emissive={3: EMI_CYAN}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_alchemy_ampoule",
        "name": "Ống Kép Giả Kim Song Dược",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 170,
        "mana": 155,
        "glow": [0.84, 0.56, 0.98],
        "desc": "Hồi ngay 170 HP & 155 MP — Cặp ống thủy tinh bắt chéo khóa vòng đồng thau kết hợp hoàn hảo huyết thanh đỏ và tinh dịch lam.",
        "sculpt": _fn_sculpt(
            _sculpt_crossed_alchemical_vials, {1: "brass", 2: "potion_crimson", 3: "cyan_core", 4: "bronze"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "cons_dual_worldtree_chalice",
        "name": "Chén Thánh Cổ Thụ Song Năng",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 220,
        "mana": 195,
        "glow": [1.0, 0.80, 0.30],
        "desc": "Hồi ngay 220 HP & 195 MP — Chén thánh quai dây leo vàng ròng chứa mật cổ thụ tinh túy phục hồi đỉnh cao cả sinh lực lẫn ma năng.",
        "sculpt": _fn_sculpt(
            _sculpt_worldtree_nectar_chalice, {1: "oak_wood", 2: "gold", 3: "gold_core", 4: "emerald"},
            emissive={3: EMI_AMBER_RESIN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_biomech_overdrive",
        "name": "Ống Tiêm Ép Xung Sinh Cơ",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 260.0,
        "mana": 60,
        "glow": [1.0, 0.80, 0.28],
        "desc": "Hồi 60 MP và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Ô Tháp Pháo trong 260 giây) kích phát công suất sinh cơ cực đại!",
        "sculpt": _fn_sculpt(
            _sculpt_biomech_syringe, {1: "jade", 2: "gold", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_AMBER_RESIN}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_chitin_ward",
        "name": "Bình Hộ Thuẫn Vỏ Giáp Lục Bảo",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 280.0,
        "glow": [0.34, 0.96, 0.60],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 280 giây) bao bọc cơ thể bằng lớp giáp vỏ sinh cơ vững chắc!",
        "sculpt": _fn_sculpt(
            _sculpt_hex_chitin_canteen, {1: "emerald", 2: "gold", 3: "lime_core", 4: "bronze"},
            emissive={3: EMI_EMERALD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_worldtree_focus",
        "name": "Tinh Dầu Tụ Quang Rễ Lục Bảo",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 300.0,
        "glow": [0.84, 0.60, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 MP/s và giảm 16% tiêu hao MP trong 300 giây) — Chưng cất từ Tinh Thể Rễ Lục Bảo Yggdrakon E11!",
        "sculpt": _fn_sculpt(
            _sculpt_blossom_lotus_flacon, {1: "gold", 2: "emerald", 3: "void_core", 4: "oak_wood"},
            emissive={3: EMI_AMETHYST}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_spore_haste",
        "name": "Ống Tiêm Siêu Tốc Bào Tử",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 250.0,
        "glow": [0.60, 1.0, 0.30],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 250 giây) nhờ nòng kép bơm xung bào tử kích thích phản xạ thần tốc!",
        "sculpt": _fn_sculpt(
            _sculpt_twin_cartridge_syringe, {1: "silver", 2: "brass", 3: "lime_core", 4: "alchemist_olive"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-22.0, pitch=14.0, tilt=-40.0,
        ),
    },
    {
        "id": "cons_elixir_yggdrakon_surge",
        "name": "Chén Mật Nhựa Cổ Long Yggdrakon",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 300.0,
        "heal": 80,
        "glow": [1.0, 0.78, 0.24],
        "desc": "Hồi 80 HP và kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 HP/s trong 300 giây) — Tinh luyện từ Vỏ Gỗ Hổ Phách Cổ Long E11!",
        "sculpt": _fn_sculpt(
            _sculpt_acorn_nectar_goblet, {1: "oak_wood", 2: "solar_gold", 3: "gold_core", 4: "emerald"},
            emissive={3: EMI_AMBER_RESIN}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_sap_aether_flow",
        "name": "Bình Bầu Dòng Chảy Nhựa Thần Mộc",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 270.0,
        "mana": 70,
        "glow": [0.36, 0.96, 0.98],
        "desc": "Hồi 70 MP và kích hoạt Dòng Chảy Aether (+8 MP/s và giảm 20% tiêu hao MP trong 270 giây) dẫn truyền mạch suối ma năng rừng cổ thụ!",
        "sculpt": _arch_sculpt(
            "potion", {1: "jade", 2: "gold", 3: "cyan_core", 4: "glass_ice"},
            params={"shape": "gourd"}, emissive={3: EMI_CYAN}, yaw=-24.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_venom_instinct",
        "name": "Huyết Thanh Bản Năng Độc Giả Kim",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 260.0,
        "glow": [0.96, 0.42, 0.92],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 260 giây) đánh thức giác quan săn mồi sắc bén trong làn sương độc!",
        "sculpt": _arch_sculpt(
            "potion", {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "glass_ice"},
            params={"shape": "erlenmeyer"}, emissive={3: EMI_MAGENTA}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_morbus_hunter",
        "name": "Bình Kim Cương Thợ Săn Dịch Hạch",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 290.0,
        "glow": [0.76, 0.44, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Không (+30% Sát thương và +18% Chí mạng trong 290 giây) — Chưng cất từ Tinh Chất Lọ Dịch Hạch Morbus S18!",
        "sculpt": _arch_sculpt(
            "potion", {1: "brass", 2: "silver", 3: "void_core", 4: "glass_ice"},
            params={"shape": "diamond"}, emissive={3: EMI_AMETHYST}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_bark_cryo_shield",
        "name": "Bình Khiên Sương Nhựa Cổ Mộc",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "cryo_shield",
        "buff_duration": 260.0,
        "glow": [0.36, 0.92, 1.0],
        "desc": "Kích hoạt Khiên Băng Giá (+12 Giáp và +50% Phản sát thương trong 260 giây) kết tinh giáp gai nhựa sương phản đòn sắc lạnh trước mọi đòn đánh!",
        "sculpt": _fn_sculpt(
            _sculpt_spined_resin_flask, {1: "jade", 2: "silver", 3: "cyan_core", 4: "emerald"},
            emissive={3: EMI_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_blight_fury",
        "name": "Bình Dược Tề Cuồng Nộ Độc Bích",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 240.0,
        "glow": [0.60, 1.0, 0.30],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 240 giây) — Chiết xuất từ Quặng Độc Bích Ngọc Morbus S18!",
        "sculpt": _fn_sculpt(
            _sculpt_plague_skull_jug, {1: "aether_violet", 2: "brass", 3: "lime_core", 4: "silver"},
            emissive={3: EMI_TOXIC_LIME}, yaw=18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE BIO-MECH & DRUID STRUCTURES (kind: "structure")
    #    Uses all 4 struct_ids + all 4 station_styles + 6 bespoke glowing sculpts!
    # --------------------------------------------------------------------------
    {
        "id": "struct_spore_cap_lantern",
        "name": "Đèn Nấm Bào Tử Phát Quang 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.48, 0.98, 0.44],
        "desc": "Chuột phải đặt trụ đèn nấm bào tử khổng lồ tỏa ánh sáng xanh dịu chiếu sáng xưởng sinh cơ và khu vườn thảo dược.",
        "sculpt": _fn_sculpt(
            _sculpt_spore_cap_lantern, {1: "oak_wood", 2: "brass", 3: "lime_core", 4: "emerald"},
            emissive={3: EMI_SPORE_GREEN}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_worldtree_spore_beacon",
        "name": "Trụ Đèn Rễ Lục Bảo Cổ Thụ 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.36, 0.98, 0.58],
        "desc": "Chuột phải đặt trụ đèn rễ sồi xoắn chế tác từ Tinh Thể Rễ Lục Bảo Yggdrakon E11 tỏa hào quang cổ thụ rực rỡ.",
        "sculpt": _fn_sculpt(
            _sculpt_worldtree_beacon, {1: "oak_wood", 2: "gold", 3: "lime_core", 4: "emerald"},
            emissive={3: EMI_EMERALD}, yaw=-20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_morbus_miasma_lamp",
        "name": "Đèn Lồng Sương Độc Giả Kim 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "carry",
        "glow": [0.76, 0.44, 1.0],
        "desc": "Chuột phải đặt đèn lồng đồng cổ bát giác chứa tinh cầu thạch anh tím soi rõ phòng thí nghiệm giả kim giữa màn đêm.",
        "sculpt": _fn_sculpt(
            _sculpt_alchemical_hanging_lamp, {1: "brass", 2: "silver", 3: "void_core", 4: "aether_violet"},
            emissive={3: EMI_AMETHYST}, yaw=20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_biomech_drafting_bench",
        "name": "Bàn Chế Tác Kỹ Sư Sinh Cơ 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.40, 0.96, 0.56],
        "desc": "Chuột phải đặt bàn thiết kế gỗ sồi-lục bảo gắn đèn bào tử — Hoạt động như Bàn Chế Tạo lắp ráp khí tài và giáp sinh cơ.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "emerald", 2: "gold", 3: "lime_core", 4: "oak_wood"},
            params={"station_style": "bench"}, emissive={3: EMI_EMERALD}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_bio_incubator_vat",
        "name": "Lồng Ấp Nuôi Cấy Sinh Cơ 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.48, 0.98, 0.44],
        "desc": "Chuột phải đặt lồng ấp ống thủy tinh viền đồng nuôi cấy mô bào tử — Hoạt động như Bàn Chế Tạo điều chế dược tề và linh kiện sinh học.",
        "sculpt": _fn_sculpt(
            _sculpt_bio_incubator_vat, {1: "jade", 2: "brass", 3: "lime_core", 4: "silver"},
            emissive={3: EMI_SPORE_GREEN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_druid_auto_fabricator",
        "name": "Máy Chế Tạo Sinh Cơ Cổ Mộc 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.80, 0.28],
        "desc": "Chuột phải đặt máy gia công khảm Vi Mạch Cổ Mộc Cấp V — Bàn Chế Tạo tự động tối tân hội tụ tinh hoa cơ khí và rừng cổ thụ.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "jade", 2: "gold", 3: "gold_core", 4: "oak_wood"},
            params={"station_style": "fabricator"}, emissive={3: EMI_AMBER_RESIN}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_morbus_plague_still",
        "name": "Tháp Chưng Cất Giả Kim Morbus 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [0.58, 1.0, 0.28],
        "desc": "Chuột phải đặt tháp chưng cất đồng-bạc cường hóa từ Tinh Chất Morbus S18 — Hoạt động như Lò Nung chuyên luyện hợp kim và độc dược.",
        "sculpt": _fn_sculpt(
            _sculpt_alchemy_distillation_still, {1: "brass", 2: "silver", 3: "lime_core", 4: "aether_violet"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_blight_alchemical_smelter",
        "name": "Lò Luyện Kim Độc Bích Morbus 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [0.56, 1.0, 0.32],
        "desc": "Chuột phải đặt lò luyện vòm đồng xanh đúc từ Quặng Độc Bích Ngọc Morbus S18 — Hoạt động như Lò Nung tinh luyện hợp kim sinh cơ.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "verdigris", 2: "brass", 3: "lime_core", 4: "aether_violet"},
            params={"station_style": "smelter"}, emissive={3: EMI_TOXIC_LIME}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_biomech_jade_pillar",
        "name": "Trụ Tường Ngọc Bích Sinh Cơ 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.36, 0.96, 0.56],
        "desc": "Chuột phải dựng cột tường ngọc bích viền vàng rực mạch dẫn sinh năng bảo vệ tuyến phòng thủ xưởng sinh cơ.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "jade", 2: "gold", 3: "lime_core", 4: "oak_wood"},
            params={"station_style": "pillar"}, emissive={3: EMI_EMERALD}, yaw=-22.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_yggdrakon_root_bulwark",
        "name": "Vách Rễ Cổ Thụ Yggdrakon 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [1.0, 0.78, 0.26],
        "desc": "Chuột phải dựng vách thành kết từ Vỏ Gỗ Hổ Phách Cổ Long E11 giăng ba tầng dây leo ánh sáng cản phá mọi đợt tấn công.",
        "sculpt": _fn_sculpt(
            _sculpt_worldtree_root_pillar, {1: "oak_wood", 2: "gold", 3: "gold_core", 4: "emerald"},
            emissive={3: EMI_AMBER_RESIN}, yaw=16.0, pitch=12.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 10 BOSS SUMMONS & S18/E11 BOSS RELICS
    #    #55..#56 = 2 Boss Summon Idols (strictly craftable from gamedata leaves!)
    #    #57..#60 = 4 S18 Morbus Relics (aged brass + toxic lime + amethyst-violet + silver)
    #    #61..#64 = 4 E11 Yggdrakon Relics (oak-gold + radiant emerald-jade + amber resin + blossom gold)
    # --------------------------------------------------------------------------
    {
        "id": "summon_s18_morbus_censer",
        "name": "Lư Hương Dịch Hạch Morbus",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s18_plague_alchemist_morbus",
        "held_style": "raised",
        "glow": [0.58, 1.0, 0.26],
        "desc": "Chuột phải châm khói độc dịch xanh chanh từ lư hương đồng cổ để triệu hồi Boss S18: Đại Giả Kim Dịch Hạch Morbus!",
        "sculpt": _fn_sculpt(
            _sculpt_morbus_censer_idol, {1: "brass", 2: "silver", 3: "lime_core", 4: "aether_violet"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "summon_e11_yggdrakon_acorn",
        "name": "Hạt Giống Cổ Long Yggdrakon",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e11_ancient_treant_yggdrakon",
        "held_style": "raised",
        "glow": [1.0, 0.80, 0.26],
        "desc": "Chuột phải đánh thức mầm sống nghìn năm trong hạt sồi hổ phách có gạc rồng để triệu hồi Boss Sự Kiện E11: Thần Mộc Cổ Long Yggdrakon!",
        "sculpt": _fn_sculpt(
            _sculpt_yggdrakon_acorn_idol, {1: "oak_wood", 2: "gold", 3: "gold_core", 4: "emerald"},
            emissive={3: EMI_AMBER_RESIN}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s18_morbus_beak_mask",
        "name": "Mặt Nạ Mỏ Chim Dịch Hạch Morbus",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.58, 1.0, 0.26],
        "desc": "Chiến lợi phẩm Boss S18 Đại Giả Kim Dịch Hạch Morbus — Mặt nạ mỏ chim đồng cổ pha da thạch anh tím gắn kính lọc sáng rực độc lục.",
        "sculpt": _fn_sculpt(
            _sculpt_morbus_beak_mask, {1: "brass", 2: "silver", 3: "lime_core", 4: "aether_violet"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-24.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s18_plague_alembic",
        "name": "Bình Cất Độc Dịch Morbus",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 1.0, 0.30],
        "desc": "Thánh tích Boss S18 Đại Giả Kim Dịch Hạch Morbus — Khí cụ chưng cất hai bầu khung bạc-đồng cổ cô đặc tinh chất độc xanh và sương tím.",
        "sculpt": _fn_sculpt(
            _sculpt_morbus_plague_alembic, {1: "silver", 2: "brass", 3: "lime_core", 4: "aether_violet"},
            emissive={3: EMI_TOXIC_LIME}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s18_blight_censer",
        "name": "Quả Cầu Xông Độc Bích Morbus",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.60, 1.0, 0.28],
        "desc": "Thánh tích Boss S18 Đại Giả Kim Dịch Hạch Morbus — Quả cầu xông hương đa vòng bằng đồng cổ và bạc chạm gai thạch anh tím rực lõi độc lục.",
        "sculpt": _fn_sculpt(
            _sculpt_morbus_blight_censer, {1: "brass", 2: "aether_violet", 3: "lime_core", 4: "silver"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s18_alchemy_tome",
        "name": "Cổ Điển Giả Kim Dịch Hạch Morbus",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.58, 1.0, 0.30],
        "desc": "Thánh tích Boss S18 Đại Giả Kim Dịch Hạch Morbus — Cuốn cổ điển bìa tím thạch anh gáy đồng cổ khóa bạc ghi chép mật thuật độc dịch.",
        "sculpt": _fn_sculpt(
            _sculpt_morbus_alchemy_tome, {1: "aether_violet", 2: "brass", 3: "lime_core", 4: "silver"},
            emissive={3: EMI_TOXIC_LIME}, yaw=-14.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e11_yggdrakon_antler",
        "name": "Gạc Cổ Long Thần Mộc Yggdrakon",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.80, 0.26],
        "desc": "Chiến lợi phẩm Boss E11 Thần Mộc Cổ Long Yggdrakon — Đôi gạc cổ mộc phân nhánh bằng gỗ sồi vàng nảy lộc lục bảo treo giọt hổ phách rực rỡ.",
        "sculpt": _fn_sculpt(
            _sculpt_yggdrakon_antler, {1: "oak_wood", 2: "gold", 3: "gold_core", 4: "emerald"},
            emissive={3: EMI_AMBER_RESIN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e11_worldtree_heart",
        "name": "Trái Tim Cổ Thụ Yggdrakon",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.98, 0.58],
        "desc": "Thánh tích Boss E11 Thần Mộc Cổ Long Yggdrakon — Trái tim ngọc lục bảo đa diện đập nhịp sinh mệnh vĩnh cửu trong lồng rễ sồi dát vàng.",
        "sculpt": _fn_sculpt(
            _sculpt_yggdrakon_worldtree_heart, {1: "oak_wood", 2: "gold", 3: "lime_core", 4: "emerald"},
            emissive={3: EMI_EMERALD}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e11_amber_aegis",
        "name": "Khiên Hổ Phách Cổ Long Yggdrakon",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.82, 0.28],
        "desc": "Chiến lợi phẩm Boss E11 Thần Mộc Cổ Long Yggdrakon — Tấm khiên hộ mệnh ngọc lục bảo viền cành sồi vàng nạm mắt rồng hổ phách tỏa sáng.",
        "sculpt": _fn_sculpt(
            _sculpt_yggdrakon_amber_aegis, {1: "emerald", 2: "gold", 3: "gold_core", 4: "oak_wood"},
            emissive={3: EMI_AMBER_RESIN}, yaw=-14.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e11_druid_tablet",
        "name": "Thạch Bản Cổ Ngữ Yggdrakon",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.80, 0.28],
        "desc": "Thánh tích Boss E11 Thần Mộc Cổ Long Yggdrakon — Bia đá ngọc bích vòm cổ quấn rễ vàng khắc đại thụ cổ ngữ sáng rực ánh hổ phách.",
        "sculpt": _fn_sculpt(
            _sculpt_yggdrakon_druid_tablet, {1: "jade", 2: "gold", 3: "gold_core", 4: "oak_wood"},
            emissive={3: EMI_AMBER_RESIN}, yaw=20.0, pitch=14.0,
        ),
    },
]


# ==============================================================================
# 52 ACYCLIC CRAFTING RECIPES
# - All 8 shared materials & both Boss Summons resolve strictly to gamedata_compiled.json!
# - All 28 mat_* items (incl. 4 raw S18/E11 drops) are used in >=1 recipe (0 dead-ends)!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 05 Materials (01..08) ---
    # Strictly rooted in existing gamedata_compiled.json leaves (zero Batch 05 deps, zero boss drops)!
    {
        "result": "mat_biomech_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_iron": 2, "item_bar_copper": 2, "item_essence_nature": 2},
    },
    {
        "result": "mat_venom_gland",
        "count": 2,
        "station": "station_altar",
        "ing": {"item_essence_nature": 2, "item_gel": 4, "item_crystal_aether": 1},
    },
    {
        "result": "mat_spore_capacitor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "item_essence_nature": 2, "item_gel": 2},
    },
    {
        "result": "mat_chitin_plate",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_boiler_plate": 1, "item_essence_nature": 2, "item_wood": 4},
    },
    {
        "result": "mat_alchemical_valve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_steam_valve": 1, "item_bar_copper": 2, "item_crystal_aether": 2},
    },
    {
        "result": "mat_worldtree_sap",
        "count": 2,
        "station": "station_altar",
        "ing": {"item_wood": 6, "item_essence_nature": 3, "item_shard_solar": 1},
    },
    {
        "result": "mat_bio_servo",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_servo_motor": 1, "item_essence_nature": 2, "item_bar_copper": 2},
    },
    {
        "result": "mat_druid_circuit",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_volcanic_circuit": 1, "item_essence_nature": 3, "item_crystal_aether": 2},
    },

    # --- Tier 2: 16 Additional Craftable Bio-Mech / Alchemy / Druid Materials (09..24) ---
    {
        "result": "mat_alchemical_retort",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_alchemical_valve": 1, "mat_venom_gland": 1, "item_lens": 1},
    },
    {
        "result": "mat_bio_catalyst_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_biomech_ingot": 1, "mat_spore_capacitor": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_tendon_piston",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_bio_servo": 1, "mat_chitin_plate": 1, "item_bar_iron": 2},
    },
    {
        "result": "mat_living_amber_lens",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_worldtree_sap": 2, "item_lens": 1, "item_shard_solar": 1},
    },
    {
        "result": "mat_spore_bellows_fan",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_bio_servo": 1, "mat_tendon_piston": 1, "mat_biomech_ingot": 1},
    },
    {
        "result": "mat_mycelium_filter",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_alchemical_retort": 1, "mat_chitin_plate": 1, "item_wood": 4},
    },
    {
        "result": "mat_herb_mortar_bowl",
        "count": 3,
        "station": "station_workbench",
        "ing": {"mat_worldtree_sap": 1, "item_essence_nature": 2, "item_stone": 4},
    },
    {
        "result": "mat_vine_cable_spool",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_worldtree_sap": 1, "mat_druid_circuit": 1, "item_wood": 4},
    },
    {
        "result": "mat_venom_injector_chamber",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_alchemical_retort": 1, "mat_bio_catalyst_coil": 1, "mat_venom_gland": 1},
    },
    {
        "result": "mat_druid_cogwheel",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_biomech_ingot": 1, "mat_worldtree_sap": 1, "item_gear_chrono": 1},
    },
    {
        "result": "mat_amber_gyro_compass",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_living_amber_lens": 1, "mat_druid_circuit": 1, "mat_biomech_ingot": 1},
    },
    {
        "result": "mat_root_lattice_frame",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_chitin_plate": 2, "mat_biomech_ingot": 1, "item_wood": 6},
    },
    {
        "result": "mat_chitin_leaf_spring",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_chitin_plate": 1, "mat_bio_servo": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_blueprint_morbus_censer",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_alchemical_valve": 1, "mat_venom_gland": 1, "mat_druid_cogwheel": 1},
    },
    {
        "result": "mat_blueprint_biomech_lab",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_chitin_leaf_spring": 1, "mat_alchemical_valve": 1},
    },
    {
        "result": "mat_blueprint_yggdrakon_seed",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_vine_cable_spool": 1, "mat_druid_circuit": 1},
    },

    # --- Tier 3: 16 Consumables, Bio-Stimpacks & Alchemical Elixirs (25..40) ---
    {
        "result": "cons_biomech_heal_tonic",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_herb_mortar_bowl": 1, "mat_worldtree_sap": 1, "item_gel": 3},
    },
    {
        "result": "cons_bio_regen_syringe",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_biomech_heal_tonic": 1, "mat_venom_injector_chamber": 1, "item_essence_nature": 2},
    },
    {
        "result": "cons_spore_mana_flask",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_herb_mortar_bowl": 1, "mat_mycelium_filter": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_druid_mana_cell",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_spore_mana_flask": 1, "mat_spore_capacitor": 1, "mat_alchemical_retort": 1},
    },
    {
        "result": "cons_dual_alchemy_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_biomech_heal_tonic": 1, "mat_alchemical_retort": 1, "mat_venom_gland": 1},
    },
    {
        "result": "cons_dual_worldtree_chalice",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_living_amber_lens": 1, "mat_herb_mortar_bowl": 2, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_biomech_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_tendon_piston": 1, "mat_druid_cogwheel": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_chitin_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_chitin_plate": 2, "mat_root_lattice_frame": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_worldtree_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_emerald_root_crystal": 2, "mat_living_amber_lens": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_spore_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_spore_bellows_fan": 1, "mat_bio_servo": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_yggdrakon_surge",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_yggdrakon_amber_bark": 2, "mat_worldtree_sap": 2, "item_gel": 3},
    },
    {
        "result": "cons_elixir_sap_aether_flow",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_vine_cable_spool": 1, "mat_mycelium_filter": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_venom_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_amber_gyro_compass": 1, "mat_venom_gland": 1, "item_lens": 1},
    },
    {
        "result": "cons_elixir_morbus_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_plague_vial_essence": 2, "mat_venom_injector_chamber": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_bark_cryo_shield",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_root_lattice_frame": 1, "mat_chitin_leaf_spring": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_blight_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_blight_ore": 2, "mat_chitin_leaf_spring": 1, "item_gel": 3},
    },

    # --- Tier 4: 10 Placeable Bio-Mech & Druid Structures (41..50) ---
    {
        "result": "struct_spore_cap_lantern",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_spore_capacitor": 1, "mat_bio_catalyst_coil": 1, "item_torch": 1},
    },
    {
        "result": "struct_worldtree_spore_beacon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_emerald_root_crystal": 2, "mat_vine_cable_spool": 1, "item_torch": 1},
    },
    {
        "result": "struct_morbus_miasma_lamp",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_alchemical_retort": 1, "mat_living_amber_lens": 1, "item_torch": 1},
    },
    {
        "result": "struct_biomech_drafting_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_spore_bellows_fan": 1, "mat_druid_cogwheel": 1, "mat_blueprint_biomech_lab": 1},
    },
    {
        "result": "struct_bio_incubator_vat",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_mycelium_filter": 1, "mat_venom_injector_chamber": 1, "mat_blueprint_biomech_lab": 1},
    },
    {
        "result": "struct_druid_auto_fabricator",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_druid_circuit": 2, "mat_amber_gyro_compass": 1, "mat_blueprint_yggdrakon_seed": 1},
    },
    {
        "result": "struct_morbus_plague_still",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_plague_vial_essence": 2, "mat_alchemical_valve": 1, "mat_blueprint_biomech_lab": 1},
    },
    {
        "result": "struct_blight_alchemical_smelter",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_blight_ore": 2, "mat_biomech_ingot": 2, "mat_blueprint_biomech_lab": 1},
    },
    {
        "result": "struct_biomech_jade_pillar",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_root_lattice_frame": 2, "mat_biomech_ingot": 1},
    },
    {
        "result": "struct_yggdrakon_root_bulwark",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_root_lattice_frame": 1, "mat_yggdrakon_amber_bark": 2, "mat_worldtree_sap": 1},
    },

    # --- Tier 5: 2 Boss Summon Idols (51..52, strictly craftable from gamedata_compiled.json leaves!) ---
    {
        "result": "summon_s18_morbus_censer",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_venom_injector_chamber": 1,
            "mat_bio_catalyst_coil": 2,
            "mat_blueprint_morbus_censer": 1,
            "mat_biomech_ingot": 2,
        },
    },
    {
        "result": "summon_e11_yggdrakon_acorn",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_living_amber_lens": 1,
            "mat_amber_gyro_compass": 1,
            "mat_vine_cable_spool": 2,
            "mat_blueprint_yggdrakon_seed": 1,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 05 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
