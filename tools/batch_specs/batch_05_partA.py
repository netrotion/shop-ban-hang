"""Batch 05 — Part A: Kỹ Sư Sinh Cơ, Giả Kim Độc Dịch & Rừng Cổ Thụ — Weapons & Tools (70 Items + 70 Recipes).

Tier 4 Mid-Late Hardmode | Theme: Bio-Mech Engineering, Toxic Alchemy, Glowing Spores & Ancient Worldtree Druidcraft.

Breakdown (EXACTLY 70 unique items + 70 crafting recipes):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Toxic sprayer sentries, bio-chitin gatlings, plague cauldrons, spore mortars, worldtree spires | dmg 68..92)
      * engineer_railgun x7 (Bio-venom injectors, chitin carbines, spore lances, worldtree amber snipers | 226.9..352.0 DPS)
      * engineer_drone   x6 (Bio-pollinators, plague mosquitoes, spore hornets, emerald dryad wings, biomech sentinels | dmg 64..88)
      * engineer_tesla   x6 (Bio-plasma arcs, venom storm coils, worldtree root-lightning projectors | 227.8..348.8 DPS)
      * engineer_wrench  x6 (Bio-hydraulic spanners, alchemical valve wheels, chitin ratchets, pincer/druid wrenches | 228.1..351.9 DPS)
      * engineer_mine    x6 (Plague spore sea-mines, corrosive acid canisters, thorn-snare pods | 229.2..349.0 DPS)
      * pickaxe          x4 (Mining power 195, 208, 222, 235 bio-drills & root-bores | combat dmg 38..48, 200.0..240.0 DPS)
  - 28 Bio-Mech / Toxic Alchemy / Worldtree Druid Multi-Class Weapons (All 10 other classes):
      * melee_wave x4 | ranger x4 | mage x3 | summoner (2x whip + 1x bee) x3 | rogue x3
      * paladin x3 | bard x2 | alchemist x2 | reaper x2 | chronomancer x2
"""
from __future__ import annotations

import math
from typing import Any, Callable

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

# Material slot aliases for bespoke ItemSculptBuilder functions
M1, M2, M3, M4 = 1, 2, 3, 4

# High-contrast Bio-Mech / Toxic Alchemy / Ancient Worldtree Selective HDR Emissive pairs: (peak_rgb, mid_glow_rgb)
EMI_TOXIC_LIME = ((236, 255, 196), (118, 246, 52))
EMI_EMERALD_SAP = ((216, 255, 228), (52, 232, 128))
EMI_WORLDTREE_AMBER = ((255, 248, 196), (255, 182, 38))
EMI_SPORE_VIOLET = ((246, 218, 255), (186, 86, 255))
EMI_VENOM_TEAL = ((214, 255, 252), (48, 234, 212))
EMI_BLOSSOM_MAGENTA = ((255, 224, 246), (248, 86, 188))
EMI_SUNSAP_GOLD = ((255, 254, 226), (252, 214, 82))


# ==============================================================================
# BESPOKE 3D BIO-MECH / TOXIC ALCHEMY / WORLDTREE SCULPT BUILDERS (28 SILHOUETTES)
# ==============================================================================

def _build_plague_cauldron_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Plague Alchemist Cauldron Turret: brass tripod, bubbling venom alembic vat & wide acid cannon."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.50
        sc.sculpt_capsule((math.cos(la) * 8.6, 1.8, math.sin(la) * 7.6), (-1.2, 9.0, 0.0), 1.7, 1.9, M4, 1)
    sc.sculpt_capsule((-1.2, 7.6, 0.0), (-1.2, 13.8, 0.0), 3.9, 3.5, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Bulging glass-and-chitin cauldron vat + bubbling glowing lime brew dome
    sc.sculpt_ellipsoid((-2.0, 17.8, 0.0), (6.0, 5.2, 6.0), M1, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((-2.0, 21.0, 0.0), 5.8, 1.25, M2, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-2.0, 22.6, 0.0), (4.6, 2.6, 4.6), M3, 5)
    # Twin curved rear alchemical condenser tubes venting glowing spores
    for sz in (-4.2, 4.2):
        pts = [(-5.4, 16.6, sz), (-7.8, 21.8, sz), (-5.8, 25.4, sz)]
        sc.add_spline_tube(pts, [1.5, 1.35, 1.15], [1.4, 1.25, 1.05], M2, 6, n_rings=10, n_sides=8)
        sc.sculpt_ellipsoid((-5.6, 25.8, sz), (1.65, 1.35, 1.65), M3, 7)
    # Wide flanged acid sprayer nozzle pointing +X
    sc.sculpt_capsule((2.6, 17.6, 0.0), (11.6, 18.8, 0.0), 2.55, 3.1, M1, 8, flat_caps=True)
    sc.add_ring_torus((9.2, 18.5, 0.0), 3.45, 0.9, M2, 9, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((12.0, 18.9, 0.0), (2.4, 2.5, 2.4), M3, 10, n_sides=6)


def _build_worldtree_canopy_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Ancient Worldtree Canopy Laser Spire: gnarled root tripod, gilded leaf wings & luminous sap spire."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.38
        rpts = [(math.cos(la) * 9.0, 1.8, math.sin(la) * 8.0), (math.cos(la) * 4.8, 5.6, math.sin(la) * 4.4), (0.0, 9.0, 0.0)]
        sc.add_spline_tube(rpts, [1.8, 1.9, 2.1], [1.6, 1.7, 1.9], M4, 1, relief=RELIEF_BARK, n_rings=10, n_sides=8)
    sc.add_beveled_box((0.0, 11.0, 0.0), (8.8, 6.6, 8.8), 1.35, M1, 2, relief=RELIEF_BROCADE)
    # Sweeping golden-emerald canopy leaf-wing reflectors flanking central sap crystal
    for sx in (-1.0, 1.0):
        w1 = [(sx * 3.8, 12.6, 0.0), (sx * 9.4, 18.6, -0.5), (sx * 10.8, 25.2, -1.0)]
        sc.add_spline_tube(w1, [2.35, 2.05, 0.95], [1.55, 1.35, 0.65], M2, 3, relief=RELIEF_BARK, n_rings=14, n_sides=8)
        w2 = [(sx * 4.0, 11.4, 0.0), (sx * 8.6, 14.0, -0.4), (sx * 10.0, 18.2, -0.8)]
        sc.add_spline_tube(w2, [1.75, 1.5, 0.8], [1.2, 1.0, 0.55], M1, 4, n_rings=10, n_sides=8)
    sc.add_ring_torus((0.0, 16.8, 0.0), 5.5, 1.15, M2, 5, rot_mat=rot_x(76.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 13.8, 0.0), (0.0, 1.0, 0.0), 12.8, 2.9, M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 26.2, 0.0), (3.4, 3.6, 3.4), M3, 7, n_sides=8)


def _build_bio_venom_injector_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Bio-Venom Injector Rifle: pressurized glowing venom bulb beneath receiver & needle lance barrel."""
    sc.add_beveled_box((-2.4, 4.2, 0.0), (5.6, 7.6, 3.2), 0.85, M4, 1, rot_mat=rot_z(14.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 13.2, 0.0), (8.2, 10.0, 4.6), 1.1, M1, 3, relief=RELIEF_CHITIN)
    # Pressurized translucent venom gland sac slung under -X underside
    sc.sculpt_ellipsoid((-5.6, 18.2, 0.0), (3.5, 4.3, 3.3), M3, 4)
    sc.add_ring_torus((-5.6, 18.2, 0.0), 3.75, 0.85, M2, 5, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Fluted syringe injector barrel + brass compression collars + luminous needle prism
    sc.sculpt_capsule((0.6, 17.8, 0.0), (0.6, 32.0, 0.0), 2.3, 1.8, M2, 6, flat_caps=True)
    for fi in range(4):
        fy = 19.8 + fi * 2.8
        sc.add_ring_torus((0.6, fy, 0.0), 2.95, 0.72, M1 if fi % 2 == 0 else M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.6, 31.0, 0.0), (0.0, 1.0, 0.0), 5.4, 2.1, M3, 8, n_sides=6)


def _build_chitin_needle_gauss(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Chitin Barbed Gauss Rifle: curved insectoid carapace rails, glowing venom core & dorsal spines."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 7.8, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (8.8, 9.4, 5.0), 1.15, M1, 3, relief=RELIEF_CHITIN)
    sc.add_faceted_gem((0.0, 13.0, 3.0), (2.8, 3.0, 1.8), M3, 4, n_sides=6)
    # Twin curved bio-chitin accelerator mandibles clamping a glowing central toxin stream
    for sx in (-1.0, 1.0):
        mpts = [(sx * 3.4, 16.4, 0.0), (sx * 4.4, 24.0, 0.0), (sx * 2.6, 31.6, 0.0)]
        sc.add_spline_tube(mpts, [1.95, 1.75, 1.15], [1.55, 1.4, 0.9], M2, 5, relief=RELIEF_CHITIN, n_rings=12, n_sides=8)
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 33.0, 0.0), 1.75, 1.3, M3, 6)
    # Sawtooth chitin spore fins along +X spine
    for fi in range(3):
        fy = 18.8 + fi * 4.0
        sc.add_crystal_prism((4.4, fy, 0.0), (0.94, 0.34, 0.0), 3.6, 1.3, M2, 7, n_sides=4)


def _build_worldtree_amber_sniper(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Worldtree Yggdrakon Amber Rail-Lance: sweeping gilded branch shrouds & luminous sap lance."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.8, 0.0), (-8.2, 4.0, 0.0), 1.85, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.6, 9.2, 4.8), 1.15, M1, 3, relief=RELIEF_BARK)
    sc.add_faceted_gem((0.0, 13.0, 3.0), (2.9, 3.2, 1.9), M3, 4, n_sides=8)
    # Sweeping gilded worldtree branch wing shrouds framing the glowing amber-lime barrel
    for sx in (-1.0, 1.0):
        pts = [(sx * 3.4, 15.6, 0.0), (sx * 6.4, 22.6, 0.0), (sx * 3.5, 31.8, 0.0)]
        sc.add_spline_tube(pts, [2.15, 2.35, 1.0], [1.55, 1.65, 0.8], M2, 5, relief=RELIEF_BARK, n_rings=14, n_sides=8)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 33.0, 0.0), 1.65, 1.25, M3, 6)
    sc.add_ring_torus((0.0, 23.4, 0.0), 5.6, 1.1, M1, 7, rot_mat=rot_x(80.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 31.6, 0.0), (0.0, 1.0, 0.0), 6.0, 2.4, M3, 8, n_sides=6)


def _build_plague_mosquito_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Mechanical Plague-Mosquito Drone: chitin thorax, swollen glowing venom sac, proboscis & swept wings."""
    sc.sculpt_ellipsoid((0.0, 15.4, 0.0), (5.4, 5.2, 6.0), M1, 1, relief=RELIEF_CHITIN)
    sc.add_faceted_gem((0.0, 16.0, 5.4), (3.3, 3.0, 2.2), M3, 2, n_sides=6)
    # Swollen glowing toxic-spore abdomen + piercing proboscis stinger needle
    sc.sculpt_ellipsoid((0.0, 10.4, -2.4), (4.4, 4.6, 4.4), M3, 3)
    sc.add_ring_torus((0.0, 10.6, -2.4), 4.6, 0.85, M2, 4, rot_mat=rot_x(78.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 14.2, 5.6), (0.0, -0.35, 0.94), 7.0, 1.85, M2, 5, n_sides=5)
    # Dual high-swept serrated insectoid wings + landing claws
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.8, 17.6, -0.4), (sx * 9.8, 23.4, -1.2), (sx * 12.6, 21.8, -1.8)]
        sc.add_spline_tube(wpts, [2.25, 2.05, 0.9], [1.35, 1.2, 0.6], M2, 6, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 4.2, 12.8, 2.8), (sx * 3.6, 7.6, 5.6), 1.25, 0.8, M4, 7)


def _build_emerald_dryad_wing_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Emerald Dryad Wing Drone: tilted worldtree halo, 4 swept botanical leaf-wings & sap pods."""
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (5.6, 6.0, 5.8), M1, 1, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 15.2, 5.4), (3.5, 3.6, 2.3), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 14.8, 0.0), 8.0, 1.3, M2, 3, rot_mat=rot_x(34.0) @ rot_y(-16.0), n_seg=18, n_sides=6)
    sc.add_crystal_prism((0.0, 19.6, -0.6), (0.0, 0.96, -0.25), 7.0, 2.2, M3, 4, n_sides=4)
    # Sweeping twin-tier luminous emerald leaf-wings + ventral spore pods
    for sx in (-1.0, 1.0):
        w1 = [(sx * 4.2, 16.0, 0.0), (sx * 10.0, 21.6, -0.8), (sx * 12.8, 24.0, -1.4)]
        sc.add_spline_tube(w1, [2.35, 2.05, 0.95], [1.55, 1.35, 0.65], M2, 5, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w2 = [(sx * 4.6, 12.4, 0.0), (sx * 9.6, 13.8, -0.6), (sx * 11.8, 11.4, -1.2)]
        sc.add_spline_tube(w2, [1.95, 1.7, 0.85], [1.35, 1.15, 0.6], M1, 6, n_rings=10, n_sides=8)
        sc.sculpt_capsule((sx * 6.2, 10.4, 1.2), (sx * 6.2, 15.6, 6.0), 1.5, 1.1, M4, 7)
        sc.sculpt_ellipsoid((sx * 6.2, 16.0, 6.6), (1.7, 1.7, 1.5), M3, 8)


def _build_venom_storm_coil_gun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Venom Storm Coil Projector: twin glowing venom condenser tanks, coiled spire & triple forks."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.2, 9.8, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (10.2, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_CHITIN)
    for sx in (-5.2, 5.2):
        sc.sculpt_capsule((sx, 12.4, -3.0), (sx, 12.4, 3.0), 2.55, 2.55, M2, 3, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 12.4, 3.5), (2.0, 2.0, 1.4), M3, 4)
    sc.sculpt_capsule((0.0, 15.8, 0.0), (0.0, 25.4, 0.0), 2.15, 1.45, M2, 5)
    for ri in range(3):
        sc.add_ring_torus((0.0, 17.8 + ri * 3.0, 0.0), 5.5 - ri * 0.9, 1.05, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-1.0, 1.0):
        pts = [(sx * 4.3, 16.2, 0.0), (sx * 6.8, 24.2, 0.0), (sx * 3.9, 30.8, 0.0)]
        sc.add_spline_tube(pts, [1.55, 1.4, 0.85], [1.25, 1.1, 0.65], M2, 7, n_rings=12, n_sides=8)
    sc.add_crystal_prism((0.0, 25.0, 0.0), (0.0, 1.0, 0.0), 7.6, 2.8, M3, 8, n_sides=6)


def _build_bio_plasma_twin_emitter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Twin-Barrel Bio-Plasma Arc Cannon: ribbed spore chamber & twin blazing venom arc rails."""
    sc.sculpt_capsule((-2.8, 2.4, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.sculpt_capsule((0.0, 9.0, 0.0), (0.0, 17.4, 0.0), 5.1, 4.7, M1, 2, flat_caps=True, relief=RELIEF_SCALES)
    sc.add_faceted_gem((0.0, 13.2, 4.8), (3.0, 3.2, 2.0), M3, 3, n_sides=6)
    for sx in (-3.5, 3.5):
        sc.sculpt_capsule((sx, 16.2, 0.0), (sx, 30.8, 0.0), 2.0, 1.65, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx, 21.2, 0.0), 2.5, 0.78, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx, 26.6, 0.0), 2.3, 0.76, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx, 29.8, 0.0), (0.0, 1.0, 0.0), 4.6, 1.75, M3, 6, n_sides=4)
    sc.sculpt_capsule((-2.9, 23.8, 0.0), (2.9, 23.8, 0.0), 1.2, 1.2, M3, 7)
    sc.sculpt_capsule((-2.9, 29.4, 0.0), (2.9, 29.4, 0.0), 1.05, 1.05, M3, 8)


def _build_worldtree_root_lightning_projector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Worldtree Root-Lightning Projector: parabolic golden dish, branch emitters & hovering sap star."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (9.6, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_BARK)
    sc.add_faceted_gem((0.0, 12.0, 3.4), (2.8, 2.8, 1.8), M3, 3, n_sides=8)
    sc.add_ring_torus((0.0, 19.4, 0.0), 6.8, 1.35, M2, 4, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 24.0, 0.0), 5.0, 1.05, M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0), n_seg=16, n_sides=6)
    for sx in (-6.0, 0.0, 6.0):
        sc.add_crystal_prism((sx * 0.85, 17.6, 0.0), (sx * 0.08, 0.98, 0.0), 8.0 if sx == 0 else 6.4, 1.85, M2 if sx != 0 else M3, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 28.6, 0.0), (4.4, 4.6, 4.4), M3, 7, n_sides=8)


def _build_alchemical_valve_wheel_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D T-Handle Alchemical Pressure-Valve Wheel Wrench: crossbar grip, fluted stem & 4-spoke valve wheel."""
    sc.sculpt_capsule((-7.2, 4.4, 0.0), (7.2, 4.4, 0.0), 1.8, 1.8, M4, 1, flat_caps=True)
    for sx in (-7.4, 7.4):
        sc.sculpt_ellipsoid((sx, 4.4, 0.0), (1.65, 2.3, 2.3), M2, 2)
    sc.add_beveled_box((0.0, 4.4, 0.0), (4.6, 4.5, 4.0), 0.75, M1, 3)
    sc.add_beveled_box((0.0, 13.6, 0.0), (4.0, 15.0, 3.6), 0.8, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 7.6, 1.85), (0.0, 19.4, 1.85), 0.95, 0.95, M3, 5)
    sc.sculpt_capsule((0.0, 7.6, -1.85), (0.0, 19.4, -1.85), 0.95, 0.95, M3, 5)
    sc.add_ring_torus((0.0, 18.6, 0.0), 3.05, 0.9, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 24.8, 0.0), 6.8, 1.6, M2, 7, n_seg=20, n_sides=8)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi * 0.25
        sc.sculpt_capsule((0.0, 24.8, 0.0), (math.cos(sa) * 6.6, 24.8 + math.sin(sa) * 6.6, 0.0), 1.2, 1.05, M1, 8)
    sc.add_faceted_gem((0.0, 24.8, 0.0), (3.4, 3.4, 3.2), M3, 9, n_sides=6)
    sc.add_beveled_box((0.0, 31.8, 0.0), (3.5, 2.7, 2.9), 0.55, M1, 10)


def _build_chitin_hydraulic_ratchet_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Chitin Bio-Hydraulic Ratchet Wrench: external venom piston & 6-tooth carapace gear ring head."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.45, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 14.4, 0.0), (4.8, 15.0, 3.6), 0.85, M1, 2, relief=RELIEF_CHITIN)
    sc.sculpt_capsule((3.5, 11.2, 0.0), (3.5, 21.4, 0.0), 1.3, 1.3, M3, 3)
    sc.add_ring_torus((0.0, 11.2, 0.0), 3.05, 0.95, M2, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 25.6, 0.0), 6.0, 1.95, M1, 5, n_seg=18, n_sides=8)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.sculpt_capsule((math.cos(ta) * 6.2, 25.6 + math.sin(ta) * 6.2, 0.0), (math.cos(ta) * 8.6, 25.6 + math.sin(ta) * 8.6, 0.0), 1.4, 1.1, M2, 6, flat_caps=True)
    sc.add_faceted_gem((0.0, 25.6, 0.0), (3.5, 3.5, 3.2), M3, 7, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.9, 2.2, 2.6), M2, 8)


def _build_bio_pincer_calibrator_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Bio-Pincer Calibrator Wrench: curved insectoid mandible jaws cradling a tall luminous spore spire."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.2, 0.0), 2.35, 2.2, M4, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 3.3, 1.1, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 14.0, 0.0), (4.9, 11.2, 3.6), 0.9, M1, 3, relief=RELIEF_CHITIN)
    sc.add_beveled_box((0.0, 19.6, 0.0), (10.6, 3.4, 3.8), 0.75, M2, 4)
    # Curved inward-sweeping chitin mandible pincers
    for sx in (-1.0, 1.0):
        jpts = [(sx * 4.4, 20.6, 0.0), (sx * 6.4, 26.8, 0.0), (sx * 3.4, 32.8, 0.0)]
        sc.add_spline_tube(jpts, [2.1, 1.85, 0.9], [1.65, 1.45, 0.7], M1, 5, relief=RELIEF_CHITIN, n_rings=14, n_sides=8)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 9.4, 2.6, M3, 6, n_sides=6)


def _build_worldtree_tuning_spanner(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Worldtree Druid Tuning-Fork Wrench: flared botanical collar, twin rune prongs & twin glowing gems."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.4, 0.0), 2.35, 2.2, M4, 1, relief=RELIEF_BARK)
    sc.add_faceted_gem((0.0, 2.2, 0.0), (2.7, 2.5, 2.5), M3, 2, n_sides=6)
    sc.add_beveled_box((0.0, 14.2, 0.0), (5.0, 11.4, 3.6), 0.9, M1, 3, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 19.8, 0.0), (11.6, 3.3, 3.8), 0.75, M2, 4)
    for sx in (-4.7, 4.7):
        sc.add_beveled_box((sx, 26.6, 0.0), (2.5, 11.6, 3.1), 0.6, M1, 5)
        sc.add_crystal_prism((sx * 1.12, 29.4, 0.0), (sx * 0.14, 1.0, 0.0), 4.2, 1.45, M2, 6, n_sides=4)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 9.2, 2.6, M3, 7, n_sides=6)


def _build_corrosive_acid_canister_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Pressurized Corrosive Acid Cylinder-Mine with glowing lime waist band & 6 radial vents."""
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 22.6, 0.0), 6.6, 6.6, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 7.2, 0.0), 7.1, 1.4, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 20.6, 0.0), 7.1, 1.4, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.3, 3.5, 7.3), M3, 3)
    for si in range(6):
        ang = si * math.tau / 6.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.2, 14.0, dz * 6.2), (dx, 0.15 if si % 2 == 0 else -0.15, dz), 6.2, 2.1, M2 if si % 2 == 0 else M3, 4, n_sides=4)
    sc.sculpt_capsule((0.0, 22.2, 0.0), (0.0, 25.2, 0.0), 2.9, 2.3, M4, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 26.0, 0.0), (2.8, 2.4, 2.8), M3, 6, n_sides=6)


def _build_thorn_snare_pod_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Floating Thorn-Snare Spore Pod Mine: faceted spore core, dual thorny vine rings & 4 barbs."""
    sc.add_faceted_gem((0.0, 14.4, 0.0), (6.4, 8.6, 6.4), M3, 1, n_sides=6)
    sc.add_ring_torus((0.0, 14.4, 0.0), 9.0, 1.45, M1, 2, rot_mat=rot_x(58.0) @ rot_y(18.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.4, 0.0), 7.0, 1.15, M2, 3, rot_mat=rot_x(-42.0) @ rot_y(-24.0), n_seg=18, n_sides=6)
    for si in range(4):
        ang = si * math.tau / 4.0 + 0.55
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.4, 14.4, dz * 6.4), (dx * 0.85, 0.52 if si % 2 == 0 else -0.52, dz * 0.85), 6.0, 1.85, M2, 4, n_sides=4)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 5.2, 2.15, M1, 5, n_sides=4)


def _build_root_twin_auger_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Dual-Auger Worldtree Root-Bore Drill: armored bark-brass housing & twin spiral root-auger cones."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.2, 7.8, 6.4), 1.35, M1, 2, relief=RELIEF_BARK)
    sc.add_faceted_gem((0.0, 12.8, 3.6), (2.8, 2.8, 1.7), M3, 3, n_sides=6)
    for sx in (-3.2, 3.2):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 32.6, 0.0), 2.7, 0.65, M2, 4, flat_caps=False)
        for fi in range(4):
            t = (fi + 0.4) / 4.0
            y = 17.6 + t * 12.2
            rad = 2.85 * (1.0 - t * 0.68)
            sc.add_ring_torus((sx, y, 0.0), rad, 0.8, M3 if fi % 2 == 0 else M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0 if sx > 0 else -18.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 7.6, 1.85, M3, 6, n_sides=4)


def _build_venom_fang_claymore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Venom Fang Claymore: curved viper-fang crossguard, broad 5.4w blade & glowing venom spine barbs."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.65, 1.8, M4, 1)
    sc.add_faceted_gem((0.0, 1.5, 0.0), (2.6, 2.4, 2.4), M2, 2, n_sides=6)
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 9.8, 0.0), (sx * 7.0, 12.2, 0.0), (sx * 9.8, 16.2, 0.0)]
        sc.add_spline_tube(pts, [2.15, 1.9, 0.9], [1.6, 1.4, 0.7], M2, 3, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 10.6, 2.2), (2.7, 3.0, 1.8), M3, 4, n_sides=8)
    sc.add_ornate_blade((0.0, 10.0, 0.0), (0.0, 36.0, 0.0), 5.4, 1.8, M1, M3, M2, part_id=5, guard_span=1.75)
    for si in range(3):
        sy = 16.4 + si * 5.2
        sc.add_crystal_prism((0.0, sy, 1.55), (0.0, 0.92, 0.36), 3.6, 1.45, M3, 6 + si, n_sides=4)


def _build_worldtree_antler_greatsword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Ancient Worldtree Greatsword: branching golden antler crossguard, broad 5.6w bright blade & sap core."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.4, 0.0), 1.65, 1.8, M4, 1, relief=RELIEF_BARK)
    sc.add_faceted_gem((0.0, 1.6, 0.0), (2.6, 2.6, 2.6), M3, 2, n_sides=8)
    # Branching golden-amber Worldtree antlers arching symmetrically around the hilt
    for sx in (-1.0, 1.0):
        b1 = [(sx * 1.4, 9.8, 0.0), (sx * 6.8, 10.4, 0.0), (sx * 9.6, 14.6, 0.0)]
        sc.add_spline_tube(b1, [2.1, 1.75, 0.85], [1.6, 1.35, 0.65], M2, 3, relief=RELIEF_BARK, n_rings=12, n_sides=8)
        b2 = [(sx * 5.6, 11.2, 0.0), (sx * 8.2, 8.6, 0.0)]
        sc.sculpt_capsule(b2[0], b2[1], 1.15, 0.65, M2, 4)
    sc.add_ring_torus((0.0, 10.4, 0.0), 4.2, 1.1, M2, 5, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 10.4, 2.1), (2.6, 2.8, 1.8), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 10.0, 0.0), (0.0, 36.6, 0.0), 5.6, 1.85, M1, M3, M2, part_id=7, guard_span=1.65)


def _build_ranger_bio_needle_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Ranger Bio-Needle Sniper Rifle: carved living-wood stock, thorn bow-stabilizers & emerald scope."""
    pts_st = [(-5.4, 2.2, 0.0), (-3.8, 7.6, 0.0), (-0.8, 12.6, 0.0)]
    sc.add_spline_tube(pts_st, [2.55, 2.15, 2.45], [1.75, 1.55, 1.75], M4, 1, relief=RELIEF_BARK, n_rings=12, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (6.5, 9.6, 4.0), 1.0, M1, 2, relief=RELIEF_CHITIN)
    # Twin curved botanical thorn bow-stabilizer limbs (distinct Ranger hybrid silhouette vs Engineer railguns!)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.8, 18.0, 0.0), (sx * 7.6, 22.0, 0.0), (sx * 8.4, 27.0, 0.0)]
        sc.add_spline_tube(wpts, [1.8, 1.5, 0.85], [1.25, 1.05, 0.65], M2, 3, relief=RELIEF_BARK, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 7.6, 25.8, 0.0), (0.0, 17.6, 0.8), 0.78, 0.78, M3, 4)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 34.0, 0.0), 1.85, 1.35, M1, 5, flat_caps=True)
    sc.add_crystal_prism((0.0, 33.0, 0.0), (0.0, 1.0, 0.0), 4.8, 1.85, M3, 6, n_sides=4)
    sc.sculpt_capsule((4.5, 11.4, 0.0), (4.5, 21.0, 0.0), 1.5, 1.7, M2, 7)
    sc.sculpt_ellipsoid((4.5, 21.6, 0.0), (1.75, 1.25, 1.75), M3, 8)


def _build_plague_censer_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Plague Censer Staff: arched alchemist crozier hook suspending a large glowing hexagonal censer."""
    sc.sculpt_capsule((-2.4, 1.6, 0.0), (-2.4, 25.4, 0.0), 1.65, 1.9, M4, 1, relief=RELIEF_BARK)
    sc.add_ring_torus((-2.4, 22.0, 0.0), 2.9, 0.95, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Sweeping brass crozier crook arching over +X to hold the suspended plague incense orb
    cpts = [(-2.4, 24.8, 0.0), (-2.0, 32.8, 0.0), (4.2, 34.4, 0.0), (7.6, 29.8, 0.0)]
    sc.add_spline_tube(cpts, [2.0, 1.8, 1.6, 1.15], [1.7, 1.55, 1.35, 0.95], M2, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=8)
    # Chain link + suspended faceted alchemical censer orb with glowing toxic lattice core
    sc.sculpt_capsule((7.4, 29.6, 0.0), (7.4, 25.4, 0.0), 0.85, 0.85, M2, 4)
    sc.add_ring_torus((7.4, 21.4, 0.0), 4.8, 1.15, M1, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((7.4, 21.4, 0.0), 4.8, 1.05, M2, 6, rot_mat=rot_y(28.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((7.4, 21.4, 0.0), (3.8, 4.4, 3.8), M3, 7, n_sides=6)
    sc.add_crystal_prism((7.4, 17.2, 0.0), (0.0, -1.0, 0.0), 4.2, 1.65, M2, 8, n_sides=4)


def _build_worldtree_antler_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Worldtree Antler Staff: living bark shaft crowned by branching stag antlers & floating amber sun-sap."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 23.2, 0.0), 1.65, 2.0, M4, 1, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 21.6, 0.0), 3.1, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Dual branching ancient stag antlers crowning the staff head
    for sx in (-1.0, 1.0):
        a1 = [(sx * 1.4, 22.8, 0.0), (sx * 6.8, 26.8, 0.0), (sx * 9.2, 33.8, 0.0)]
        sc.add_spline_tube(a1, [1.95, 1.65, 0.85], [1.6, 1.35, 0.7], M1, 3, relief=RELIEF_BARK, n_rings=14, n_sides=8)
        a2 = [(sx * 5.2, 26.2, 0.0), (sx * 3.8, 32.8, 0.6)]
        sc.sculpt_capsule(a2[0], a2[1], 1.25, 0.65, M2, 4)
        a3 = [(sx * 7.6, 29.4, 0.0), (sx * 10.6, 29.2, -0.4)]
        sc.sculpt_capsule(a3[0], a3[1], 1.1, 0.6, M2, 5)
    sc.add_ring_torus((0.0, 28.6, 0.0), 4.5, 1.0, M2, 6, rot_mat=rot_x(32.0) @ rot_y(20.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 28.6, 0.0), (3.6, 4.4, 3.4), M3, 7, n_sides=8)


def _build_barbed_thorn_twin_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Twin-Lashed Barbed Worldtree Vine Whip with botanical knuckle-guard & glowing spore thorns."""
    sc.sculpt_capsule((-4.8, 2.0, 0.0), (-3.6, 11.4, 0.0), 2.0, 2.2, M4, 1, relief=RELIEF_BARK)
    sc.add_beveled_box((-3.4, 12.4, 0.0), (6.8, 3.4, 3.6), 0.75, M2, 2, relief=RELIEF_SCALES)
    sc.add_faceted_gem((-3.4, 12.4, 2.4), (2.4, 2.4, 1.7), M3, 3, n_sides=6)
    pts_hi = [(-3.4, 14.0, 0.0), (-5.2, 23.4, 0.0), (2.2, 30.8, 0.0), (10.4, 26.8, 0.0), (12.2, 18.8, 0.0)]
    sc.add_spline_tube(pts_hi, [2.25, 2.05, 1.85, 1.55, 1.0], [1.75, 1.6, 1.45, 1.2, 0.8], M1, 4, relief=RELIEF_BARK, n_rings=22, n_sides=8)
    for idx, (pt, dv) in enumerate([
        ((-5.2, 23.4, 0.0), (-0.85, 0.52, 0.0)),
        ((2.2, 30.8, 0.0), (0.15, 0.98, 0.0)),
        ((10.4, 26.8, 0.0), (0.82, 0.56, 0.0)),
    ]):
        sc.add_crystal_prism(pt, dv, 4.5, 1.65, M3 if idx == 1 else M2, 5 + idx, n_sides=4)
    sc.add_crystal_prism((12.2, 18.8, 0.0), (0.40, -0.92, 0.0), 4.9, 1.9, M3, 8, n_sides=4)
    pts_lo = [(-1.8, 13.4, 0.6), (3.8, 20.2, 0.6), (8.6, 15.2, 0.6), (10.2, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.7, 1.55, 1.35, 0.9], [1.35, 1.25, 1.1, 0.75], M2, 9, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.2, 8.2, 0.6), (0.48, -0.88, 0.0), 4.5, 1.7, M3, 10, n_sides=4)


def _build_venom_fang_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Venom Fang Dagger with glowing lime pommel/guard jewels & thick blazing fuller (EMI >= 40px!)."""
    sc.add_ring_torus((0.0, 3.4, 0.0), 2.85, 0.95, M2, 1, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 3.4, 0.0), (2.35, 2.35, 2.45), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 12.6, 0.0), 1.6, 1.75, M4, 3)
    for sx in (-1.0, 1.0):
        gpts = [(sx * 1.2, 12.6, 0.0), (sx * 5.2, 13.8, 0.0), (sx * 7.0, 16.0, 0.0)]
        sc.add_spline_tube(gpts, [1.75, 1.5, 0.8], [1.4, 1.2, 0.65], M2, 4, n_rings=10, n_sides=8)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.6, 2.9, 3.1), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 31.8, 0.0), 5.0, 1.75, M1, M3, M2, part_id=6, guard_span=1.45)
    for sz in (-1.38, 1.38):
        sc.sculpt_capsule((0.0, 15.0, sz), (0.0, 27.6, sz), 1.32, 0.78, M3, 7)
    sc.add_crystal_prism((0.0, 27.4, 0.0), (0.0, 1.0, 0.0), 5.4, 1.95, M3, 8, n_sides=4)


def _build_morbus_plague_sai(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Plague Morbus Venom-Sai Dagger: pommel jewel, curved venomous side tines & glowing fuller (EMI >= 40px!)."""
    sc.add_ring_torus((0.0, 3.0, 0.0), 2.8, 1.0, M2, 1, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 3.0, 0.0), (2.25, 2.25, 2.4), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 12.6, 0.0), 1.6, 1.75, M4, 3)
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 12.8, 0.0), (sx * 6.4, 15.2, 0.0), (sx * 5.8, 23.6, 0.0)]
        sc.add_spline_tube(pts, [1.9, 1.65, 0.8], [1.4, 1.25, 0.6], M2, 4, relief=RELIEF_CHITIN, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 5.8, 22.8, 0.0), (sx * 0.12, 1.0, 0.0), 4.6, 1.45, M3, 5, n_sides=4)
    sc.add_ornate_blade((0.0, 12.6, 0.0), (0.0, 33.4, 0.0), 4.8, 1.75, M1, M3, M2, part_id=6, guard_span=1.35)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.5, 2.8, 3.0), M3, 7, n_sides=6)
    for sz in (-1.35, 1.35):
        sc.sculpt_capsule((0.0, 15.4, sz), (0.0, 28.4, sz), 1.25, 0.72, M3, 8)


def _build_chitin_bastion_maul(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Winged Chitin Bastion War-Maul: heavy armored carapace head, swept jade crests & glowing spire."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 25.0, 0.0), 1.75, 2.05, M4, 1)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.7, 2.2, 2.6), M2, 2)
    sc.add_ring_torus((0.0, 20.6, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 26.8, 0.0), (11.4, 10.6, 8.6), 1.6, M1, 4, relief=RELIEF_CHITIN)
    for sx in (-1.0, 1.0):
        pts = [(sx * 5.2, 23.6, 0.0), (sx * 9.6, 27.6, 0.0), (sx * 8.4, 32.8, 0.0)]
        sc.add_spline_tube(pts, [2.55, 2.25, 1.1], [2.15, 1.85, 0.9], M2, 5, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 26.8, 4.8), (3.5, 4.1, 2.1), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 31.0, 0.0), (0.0, 1.0, 0.0), 6.0, 2.7, M3, 7, n_sides=6)


def _build_worldtree_twin_crescent_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Double-Crescent Worldtree Yggdrakon Scythe: bright emerald & solar-gold blades (zero dark melt!)."""
    sc.sculpt_capsule((-4.8, 1.8, 0.0), (-1.8, 31.2, 0.0), 1.8, 2.1, M4, 1, relief=RELIEF_BARK)
    sc.sculpt_ellipsoid((-5.0, 2.0, 0.0), (2.6, 2.4, 2.4), M2, 2)
    sc.add_beveled_box((-2.2, 27.6, 0.0), (6.2, 6.2, 4.4), 1.0, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-2.2, 27.6, 2.8), (2.9, 3.1, 1.9), M3, 4, n_sides=6)
    pts_hi = [(-2.0, 30.8, 0.0), (5.2, 33.8, 0.0), (12.0, 28.6, 0.0), (14.2, 19.4, 0.0)]
    sc.add_spline_tube(pts_hi, [4.2, 5.4, 3.8, 0.95], [1.8, 1.7, 1.3, 0.55], M1, 5, relief=RELIEF_BARK, n_rings=20, n_sides=10)
    ehi = [(0.6, 28.6, 0.6), (6.4, 30.4, 0.6), (11.2, 26.2, 0.6), (13.4, 19.6, 0.6)]
    sc.add_spline_tube(ehi, [1.8, 2.1, 1.6, 0.65], [1.05, 1.05, 0.85, 0.45], M3, 6, n_rings=14, n_sides=8)
    sc.add_crystal_prism((5.6, 33.4, 0.0), (0.35, 0.92, 0.0), 4.2, 1.5, M2, 7, n_sides=4)
    pts_lo = [(-2.6, 22.8, 0.0), (3.8, 21.4, 0.0), (8.6, 16.0, 0.0), (9.8, 10.2, 0.0)]
    sc.add_spline_tube(pts_lo, [2.85, 3.45, 2.45, 0.85], [1.4, 1.35, 1.05, 0.5], M2, 8, n_rings=16, n_sides=8)
    elo = [(0.2, 20.4, 0.6), (5.0, 19.0, 0.6), (8.8, 14.6, 0.6)]
    sc.add_spline_tube(elo, [1.35, 1.45, 0.8], [0.9, 0.9, 0.5], M3, 9, n_rings=10, n_sides=6)
    sc.add_crystal_prism((-5.2, 29.2, 0.0), (-0.88, 0.46, 0.0), 5.6, 1.9, M3, 10, n_sides=4)


def _build_seasonal_cycle_hourglass_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Worldtree Seasonal-Cycle Hourglass Astrolabe framed by glowing amber ring & living-root pillars."""
    sc.add_beveled_box((0.0, 4.6, 0.0), (10.6, 2.4, 7.6), 0.65, M2, 1)
    sc.add_beveled_box((0.0, 24.6, 0.0), (10.6, 2.4, 7.6), 0.65, M2, 2)
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, 1.0, 0.0), 9.6, 3.25, M3, 3, n_sides=6, tip_frac=0.12, taper=1.42)
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, -1.0, 0.0), 9.6, 3.25, M3, 4, n_sides=6, tip_frac=0.12, taper=1.42)
    sc.add_ring_torus((0.0, 14.6, 0.0), 2.55, 1.05, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 5.4, 0.0), (sx, 23.8, 0.0), 1.15, 1.15, M4, 6, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 14.6, 0.0), 9.5, 1.35, M1, 7, rot_mat=rot_x(32.0) @ rot_y(-24.0), n_seg=22, n_sides=6)


def _sculpt(
    archetype: str,
    mats: dict[int, str],
    emissive_pair: tuple[tuple[int, int, int], tuple[int, int, int]],
    params: dict[str, Any],
    *,
    yaw: float,
    tilt: float,
    pitch: float = 13.0,
    spec_mats: set[int] | None = None,
    icon_fill: float = 26.0,
    held_scale: float = 1.0,
    build_fn: Callable[[ItemSculptBuilder, dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    cfg: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": {3: emissive_pair},
        "spec_mats": {1, 2} if spec_mats is None else spec_mats,
        "icon_yaw_deg": float(yaw),
        "icon_tilt_deg": float(tilt),
        "icon_pitch_deg": float(pitch),
        "icon_fill": float(icon_fill),
        "held_scale": float(held_scale),
    }
    if build_fn is not None:
        cfg["build_fn"] = build_fn
    return cfg


def _rec(result: str, ing: dict[str, int], station: str = "station_workbench", count: int = 1) -> dict[str, Any]:
    return {"result": result, "count": count, "station": station, "ing": ing}


def get_pack() -> dict[str, Any]:
    items: list[dict[str, Any]] = [
        # ======================================================================
        # 1. ENGINEER TURRETS (7) — Toxic Sprayers, Bio-Chitin Gatlings, Spore Mortars & Worldtree Spires (dmg 68..92)
        # ======================================================================
        {
            "id": "turret_toxic_sprayer_sentry",
            "name": "Trạm Phun Độc Dịch Sinh Cơ",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 68,
            "range": 27.0,
            "proj_speed": 35.0,
            "knockback": 6.0,
            "cooldown": 0.50,
            "mana_cost": 15,
            "glow": [0.48, 0.98, 0.24],
            "held_style": "heavy",
            "desc": "68 Sát thương Tháp Pháo (15 MP) — Bình độc dịch lắp sau phun luồng axit xanh ăn mòn giáp kẻ địch liên tục trong tầm 27m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "toxic_lime", 2: "brass", 3: "lime_core", 4: "oak_wood"},
                EMI_TOXIC_LIME,
                {"barrels": 2, "dome_r": 6.2, "barrel_style": "flamer", "relief": RELIEF_CHITIN},
                yaw=-22.0, tilt=2.0, pitch=14.0,
            ),
        },
        {
            "id": "turret_bio_chitin_gatling",
            "name": "Tháp Liên Thanh Giáp Kitin",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 28.0,
            "proj_speed": 38.0,
            "knockback": 6.4,
            "cooldown": 0.48,
            "mana_cost": 16,
            "glow": [0.24, 0.94, 0.54],
            "held_style": "heavy",
            "desc": "72 Sát thương Tháp Pháo (16 MP) — Ba nòng xoay bọc vỏ giáp Kitin xả mưa gai tẩm độc càn quét đám đông quái vật ở cự ly 28m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "emerald", 2: "honey_amber", 3: "lime_core", 4: "alchemist_olive"},
                EMI_EMERALD_SAP,
                {"barrels": 3, "dome_r": 6.5, "barrel_style": "gatling", "relief": RELIEF_SCALES},
                yaw=18.0, tilt=-4.0, pitch=16.0,
            ),
        },
        {
            "id": "turret_plague_cauldron_cannon",
            "name": "Pháo Đài Vạc Độc Morbus",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 76,
            "range": 28.0,
            "proj_speed": 37.0,
            "knockback": 7.0,
            "cooldown": 0.48,
            "mana_cost": 17,
            "glow": [0.76, 0.36, 1.0],
            "held_style": "heavy",
            "desc": "76 Sát thương Tháp Pháo (17 MP) — Vạc chưng cất độc dược kèm cặp ống dẫn đồng thau rót đợt sóng axit đậm đặc xuyên giáp tầm 28m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "aether_violet", 2: "brass", 3: "lime_core", 4: "eggplant_purple"},
                EMI_TOXIC_LIME,
                {},
                yaw=-30.0, tilt=5.0, pitch=13.0,
                build_fn=_build_plague_cauldron_turret,
            ),
        },
        {
            "id": "turret_spore_mortar_pod",
            "name": "Pháo Cối Kén Bào Tử Phát Sáng",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 80,
            "range": 30.0,
            "proj_speed": 33.0,
            "knockback": 9.4,
            "cooldown": 0.47,
            "mana_cost": 18,
            "glow": [0.98, 0.38, 0.78],
            "held_style": "heavy",
            "desc": "80 Sát thương Tháp Pháo (18 MP) — Nòng cối kén ngọc bích bắn bom bào tử phát sáng nổ tung làm tan rã phòng tuyến địch từ xa 30m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "jade", 2: "acid_amber", 3: "magenta_core", 4: "forest_leaf"},
                EMI_BLOSSOM_MAGENTA,
                {"barrels": 1, "dome_r": 7.3, "barrel_style": "mortar", "relief": RELIEF_GEL_CAUSTIC},
                yaw=26.0, tilt=3.0, pitch=17.0,
            ),
        },
        {
            "id": "turret_plague_acid_pylon",
            "name": "Trụ Tia Axit Dịch Hạch",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 84,
            "range": 30.0,
            "proj_speed": 41.0,
            "knockback": 7.4,
            "cooldown": 0.45,
            "mana_cost": 19,
            "glow": [0.74, 0.34, 1.0],
            "held_style": "heavy",
            "desc": "84 Sát thương Tháp Pháo (19 MP) — Cuộn kích hoạt tôi tại Tế Đàn Cổ phóng chùm tia axit dịch hạch xuyên thấu mục tiêu tới 30m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "toxic_lime", 2: "ivory_bone", 3: "void_core", 4: "emerald"},
                EMI_SPORE_VIOLET,
                {"barrels": 2, "dome_r": 6.6, "barrel_style": "tesla", "relief": RELIEF_HARLEQUIN},
                yaw=-14.0, tilt=-6.0, pitch=15.0,
            ),
        },
        {
            "id": "turret_venom_quad_blaster",
            "name": "Pháo Đài Bốn Nòng Nọc Độc",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 31.0,
            "proj_speed": 42.0,
            "knockback": 7.8,
            "cooldown": 0.45,
            "mana_cost": 20,
            "glow": [1.0, 0.78, 0.24],
            "held_style": "heavy",
            "desc": "88 Sát thương Tháp Pháo (20 MP) — Bốn nòng hổ phách viền ngọc lục đồng loạt khai hỏa loạt đạn nọc độc áp suất cao xa 31m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "honey_amber", 2: "emerald", 3: "lime_core", 4: "oak_wood"},
                EMI_TOXIC_LIME,
                {"barrels": 4, "dome_r": 6.8, "barrel_style": "default", "relief": RELIEF_BROCADE},
                yaw=12.0, tilt=7.0, pitch=14.0,
            ),
        },
        {
            "id": "turret_worldtree_canopy_spire",
            "name": "Tháp Tia Laser Cổ Thụ Yggdrakon",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 92,
            "range": 33.0,
            "proj_speed": 45.0,
            "knockback": 8.4,
            "cooldown": 0.43,
            "mana_cost": 21,
            "glow": [0.58, 1.0, 0.42],
            "held_style": "heavy",
            "desc": "92 Sát thương Tháp Pháo (21 MP) — Trụ tán lá bạch kim nạm vàng cổ thụ hội tụ tinh nhựa Yggdrakon bắn tia Laser xuyên giáp 33m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {},
                yaw=-24.0, tilt=-3.0, pitch=18.0,
                build_fn=_build_worldtree_canopy_turret,
            ),
        },

        # ======================================================================
        # 2. ENGINEER RAILGUNS (7) — Bio-Venom Injectors, Chitin Carbines, Spore Lances & Worldtree Snipers (226.9..352.0 DPS)
        # ======================================================================
        {
            "id": "railgun_bio_venom_injector",
            "name": "Súng Tiêm Nọc Độc Sinh Cơ",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 62,
            "range": 27.0,
            "beam_range": 27.0,
            "proj_speed": 42.0,
            "knockback": 8.4,
            "cooldown": 0.52,
            "mana_cost": 13,
            "crit_bonus": 0.15,
            "kin_mode": "accel_lance",
            "glow": [0.46, 0.98, 0.26],
            "held_style": "raised",
            "desc": "62 Sát thương Sinh Cơ (13 MP · +15% Chí mạng) — Túi nọc áp cao treo dưới nòng bơm trực tiếp luồng Laser độc tố xuyên thẳng 27m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "emerald", 2: "brass", 3: "lime_core", 4: "oak_wood"},
                EMI_TOXIC_LIME,
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_bio_venom_injector_rifle,
            ),
        },
        {
            "id": "railgun_chitin_needle_carbine",
            "name": "Súng Trường Kim Kitin",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 67,
            "range": 28.0,
            "beam_range": 28.0,
            "proj_speed": 44.0,
            "knockback": 8.8,
            "cooldown": 0.52,
            "mana_cost": 14,
            "crit_bonus": 0.17,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.80, 0.26],
            "held_style": "raised",
            "desc": "67 Sát thương Sinh Cơ (14 MP · +17% Chí mạng) — Bầu đạn giáp Kitin nén khí gia tốc mũi kim hợp kim xuyên hàng ngũ kẻ địch 28m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "toxic_lime", 2: "bronze", 3: "gold_core", 4: "leather_warm"},
                EMI_WORLDTREE_AMBER,
                {"coils": 3, "length": 25.4, "gun_style": "carbine", "relief": RELIEF_CHITIN},
                yaw=16.0, tilt=-42.0, pitch=14.0,
            ),
        },
        {
            "id": "railgun_spore_flux_gauss",
            "name": "Súng Gia Tốc Bào Tử Độc",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 29.0,
            "beam_range": 29.0,
            "proj_speed": 46.0,
            "knockback": 9.2,
            "cooldown": 0.52,
            "mana_cost": 15,
            "crit_bonus": 0.19,
            "kin_mode": "accel_lance",
            "glow": [0.76, 0.36, 1.0],
            "held_style": "raised",
            "desc": "72 Sát thương Sinh Cơ (15 MP · +19% Chí mạng) — Bốn cầu từ bào tử tím khuếch đại chùm tia độc dịch cắt ngọt lớp giáp dày xa 29m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "aether_violet", 2: "silver", 3: "lime_core", 4: "eggplant_purple"},
                EMI_TOXIC_LIME,
                {"coils": 4, "length": 26.4, "gun_style": "gauss", "relief": RELIEF_HARLEQUIN},
                yaw=-12.0, tilt=-46.0, pitch=15.0,
            ),
        },
        {
            "id": "railgun_chitin_barbed_gauss",
            "name": "Pháo Điện Từ Vỏ Giáp Kitin",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 74,
            "range": 30.0,
            "beam_range": 30.0,
            "proj_speed": 48.0,
            "knockback": 10.2,
            "cooldown": 0.50,
            "mana_cost": 16,
            "crit_bonus": 0.20,
            "kin_mode": "accel_lance",
            "glow": [0.24, 0.94, 0.86],
            "held_style": "raised",
            "desc": "74 Sát thương Sinh Cơ (16 MP · +20% Chí mạng) — Cặp ngàm vỏ Kitin ngọc bích kẹp luồng huyết tương xanh đẩy bật kẻ thù xa 30m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "jade", 2: "honey_amber", 3: "cyan_core", 4: "alchemist_olive"},
                EMI_VENOM_TEAL,
                {},
                yaw=24.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_chitin_needle_gauss,
            ),
        },
        {
            "id": "railgun_worldtree_amber_sniper",
            "name": "Súng Bắn Tỉa Hổ Phách Thần Mộc",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 81,
            "range": 32.0,
            "beam_range": 32.0,
            "proj_speed": 50.0,
            "knockback": 10.6,
            "cooldown": 0.50,
            "mana_cost": 17,
            "crit_bonus": 0.24,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.78, 0.24],
            "held_style": "raised",
            "desc": "81 Sát thương Sinh Cơ (17 MP · +24% Chí mạng) — Ống ngắm tinh thể hổ phách khóa điểm yếu Boss và phóng chùm tia xuyên giáp 32m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "honey_amber", 2: "emerald", 3: "gold_core", 4: "oak_wood"},
                EMI_WORLDTREE_AMBER,
                {"coils": 4, "length": 28.4, "gun_style": "sniper", "relief": RELIEF_BARK},
                yaw=-28.0, tilt=-38.0, pitch=16.0,
            ),
        },
        {
            "id": "railgun_spore_lance_cannon",
            "name": "Pháo Thương Bào Tử Morbus",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 87,
            "range": 33.0,
            "beam_range": 33.0,
            "proj_speed": 53.0,
            "knockback": 11.4,
            "cooldown": 0.50,
            "mana_cost": 19,
            "crit_bonus": 0.25,
            "kin_mode": "accel_lance",
            "glow": [0.98, 0.38, 0.78],
            "held_style": "raised",
            "desc": "87 Sát thương Sinh Cơ (19 MP · +25% Chí mạng) — Mũi thương tinh thể bào tử đầu nòng phóng luồng Laser kịch độc xuyên phá 33m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "royal_velvet", 2: "toxic_lime", 3: "magenta_core", 4: "aether_violet"},
                EMI_BLOSSOM_MAGENTA,
                {"coils": 4, "length": 28.0, "gun_style": "lance", "relief": RELIEF_BROCADE},
                yaw=12.0, tilt=-48.0, pitch=17.0,
            ),
        },
        {
            "id": "railgun_yggdrakon_amber_lance",
            "name": "Đại Pháo Thương Hổ Phách Yggdrakon",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 93,
            "range": 35.0,
            "beam_range": 35.0,
            "proj_speed": 56.0,
            "knockback": 12.2,
            "cooldown": 0.50,
            "mana_cost": 21,
            "crit_bonus": 0.28,
            "kin_mode": "accel_lance",
            "glow": [0.58, 1.0, 0.44],
            "held_style": "raised",
            "desc": "93 Sát thương Sinh Cơ (21 MP · +28% Chí mạng) — Tuyệt tác cánh cổ thụ bạch kim phóng mũi lao Laser tinh nhựa Yggdrakon xa 35m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_worldtree_amber_sniper,
            ),
        },

        # ======================================================================
        # 3. ENGINEER DRONES (6) — Plague Mosquitoes, Spore Hornets, Dryad Interceptors & Sentinels (dmg 64..88)
        # ======================================================================
        {
            "id": "drone_bio_gyro_pollinator",
            "name": "Drone Con Quay Phấn Độc",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 64,
            "range": 26.0,
            "proj_speed": 37.0,
            "knockback": 5.6,
            "cooldown": 0.42,
            "mana_cost": 15,
            "glow": [0.46, 0.98, 0.26],
            "held_style": "heavy",
            "desc": "64 Sát thương Drone (15 MP) — Vòng con quay ba cánh ngọc lục bay hộ vệ liên tục và bắn hạt phấn ăn mòn chuẩn xác tầm 26m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "emerald", 2: "brass", 3: "lime_core", 4: "oak_wood"},
                EMI_TOXIC_LIME,
                {"rotors": 3, "ring_r": 9.2, "drone_style": "gyro", "relief": RELIEF_CHITIN},
                yaw=-20.0, tilt=8.0, pitch=14.0,
            ),
        },
        {
            "id": "drone_plague_mosquito_needle",
            "name": "Drone Muỗi Dịch Hạch Chích Nọc",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 69,
            "range": 27.0,
            "proj_speed": 39.0,
            "knockback": 6.0,
            "cooldown": 0.41,
            "mana_cost": 16,
            "glow": [0.96, 0.38, 0.80],
            "held_style": "heavy",
            "desc": "69 Sát thương Drone (16 MP) — Vòi chích sắc bén cùng bụng chứa độc dịch phát sáng bám sát tiêm kịch độc vào mục tiêu.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "aether_violet", 2: "toxic_lime", 3: "magenta_core", 4: "alchemist_olive"},
                EMI_BLOSSOM_MAGENTA,
                {},
                yaw=22.0, tilt=-10.0, pitch=16.0,
                build_fn=_build_plague_mosquito_drone,
            ),
        },
        {
            "id": "drone_spore_hornet_striker",
            "name": "Drone Ong Bắp Cày Bào Tử",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 74,
            "range": 28.0,
            "proj_speed": 41.0,
            "knockback": 6.4,
            "cooldown": 0.40,
            "mana_cost": 17,
            "glow": [0.50, 0.98, 0.28],
            "held_style": "heavy",
            "desc": "74 Sát thương Drone (17 MP) — Bốn Tua-Bin hổ phách đẩy mũi ngòi bào tử lao xuyên lớp giáp cứng của Boss khắp đấu trường.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "honey_amber", 2: "emerald", 3: "lime_core", 4: "bronze"},
                EMI_TOXIC_LIME,
                {"rotors": 4, "ring_r": 9.6, "drone_style": "wasp", "relief": RELIEF_CHITIN},
                yaw=26.0, tilt=12.0, pitch=18.0,
            ),
        },
        {
            "id": "drone_chitin_interceptor",
            "name": "Drone Đánh Chặn Giáp Kitin",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 79,
            "range": 29.0,
            "proj_speed": 42.0,
            "knockback": 6.8,
            "cooldown": 0.40,
            "mana_cost": 18,
            "glow": [0.24, 0.94, 0.88],
            "held_style": "heavy",
            "desc": "79 Sát thương Drone (18 MP) — Hai khẩu pháo gai lắp hông tăng tốc đánh chặn mục tiêu cơ động từ khoảng cách 29m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "jade", 2: "gold", 3: "cyan_core", 4: "forest_leaf"},
                EMI_VENOM_TEAL,
                {"rotors": 4, "ring_r": 9.8, "drone_style": "interceptor", "relief": RELIEF_SCALES},
                yaw=-12.0, tilt=-14.0, pitch=12.0,
            ),
        },
        {
            "id": "drone_emerald_dryad_wing",
            "name": "Drone Cánh Mộc Tinh Ngọc Lục",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 83,
            "range": 30.0,
            "proj_speed": 44.0,
            "knockback": 7.2,
            "cooldown": 0.38,
            "mana_cost": 19,
            "glow": [1.0, 0.86, 0.32],
            "held_style": "heavy",
            "desc": "83 Sát thương Drone (19 MP) — Đôi cánh lá ngọc lục nạm bạch kim lướt gió phóng song tia nhựa thần mộc truy sát tầm 30m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "paladin_ivory", 2: "emerald", 3: "gold_core", 4: "solar_gold"},
                EMI_SUNSAP_GOLD,
                {},
                yaw=-28.0, tilt=16.0, pitch=15.0,
                build_fn=_build_emerald_dryad_wing_drone,
            ),
        },
        {
            "id": "drone_biomech_sentinel_orb",
            "name": "Drone Thiên Cầu Sinh Cơ Cổ Thụ",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 32.0,
            "proj_speed": 46.0,
            "knockback": 7.6,
            "cooldown": 0.38,
            "mana_cost": 21,
            "glow": [0.56, 1.0, 0.42],
            "held_style": "heavy",
            "desc": "88 Sát thương Drone (21 MP) — Thiên cầu vàng cổ thụ gắn bốn bộ phản lực sinh cơ tự động khóa mục tiêu và bắn Laser độc 32m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "solar_gold", 2: "aether_violet", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {"rotors": 4, "ring_r": 10.4, "drone_style": "sentinel", "relief": RELIEF_BROCADE},
                yaw=14.0, tilt=-18.0, pitch=17.0,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA (6) — Bio-Plasma Arcs, Venom Storm Coils & Worldtree Root-Lightning (227.8..348.8 DPS)
        # ======================================================================
        {
            "id": "tesla_bio_plasma_arc",
            "name": "Súng Hồ Quang Huyết Tương Sinh Cơ",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 53,
            "range": 25.0,
            "proj_speed": 33.0,
            "knockback": 6.0,
            "cooldown": 0.36,
            "mana_cost": 12,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.48, 0.98, 0.24],
            "held_style": "raised",
            "desc": "53 Sát thương Hồ Quang (12 MP · 2 Tia) — Ba vòng cuộn đồng ngọc phóng cặp tia sét huyết tương sinh cơ xuyên địch tầm 25m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "emerald", 2: "brass", 3: "lime_core", 4: "oak_wood"},
                EMI_TOXIC_LIME,
                {"rings": 3, "relief": RELIEF_CHITIN},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
            ),
        },
        {
            "id": "tesla_venom_storm_coil",
            "name": "Máy Phóng Cuộn Bão Nọc Độc",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 44,
            "range": 26.0,
            "proj_speed": 34.0,
            "knockback": 6.4,
            "cooldown": 0.36,
            "mana_cost": 13,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.46, 1.0, 0.30],
            "held_style": "raised",
            "desc": "44 Sát thương Hồ Quang (13 MP · 3 Tia) — Hai bầu ngưng tụ nọc độc khuếch đại điện trường xả ba tia hồ quang ăn mòn xa 26m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "toxic_lime", 2: "aether_violet", 3: "lime_core", 4: "alchemist_olive"},
                EMI_TOXIC_LIME,
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0,
                build_fn=_build_venom_storm_coil_gun,
            ),
        },
        {
            "id": "tesla_spore_surge_inductor",
            "name": "Bộ Cảm Ứng Xung Bào Tử",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 49,
            "range": 27.0,
            "proj_speed": 35.0,
            "knockback": 6.8,
            "cooldown": 0.36,
            "mana_cost": 14,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.96, 0.38, 0.80],
            "held_style": "raised",
            "desc": "49 Sát thương Hồ Quang (14 MP · 3 Tia) — Bốn tầng cuộn bào tử tím phóng ba luồng sét ziczac phát sáng xuyên qua hàng ngũ địch.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "aether_violet", 2: "gold", 3: "magenta_core", 4: "royal_velvet"},
                EMI_BLOSSOM_MAGENTA,
                {"rings": 4, "relief": RELIEF_HARLEQUIN},
                yaw=-26.0, tilt=-32.0, pitch=14.0,
            ),
        },
        {
            "id": "tesla_bio_twin_plasma",
            "name": "Pháo Song Nòng Huyết Tương Độc",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 48,
            "range": 28.0,
            "proj_speed": 37.0,
            "knockback": 7.2,
            "cooldown": 0.36,
            "mana_cost": 16,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.24, 0.96, 0.56],
            "held_style": "raised",
            "desc": "48 Sát thương Hồ Quang (16 MP · 4 Tia) — Hai nòng dẫn độc song song nối cầu điện áp xả chùm bốn tia sét huyết tương xuyên giáp Boss!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "jade", 2: "paladin_ivory", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {},
                yaw=22.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_bio_plasma_twin_emitter,
            ),
        },
        {
            "id": "tesla_amber_sap_arc",
            "name": "Súng Hồ Quang Nhựa Hổ Phách",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 53,
            "range": 29.0,
            "proj_speed": 39.0,
            "knockback": 7.6,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 4,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.78, 0.24],
            "held_style": "raised",
            "desc": "53 Sát thương Hồ Quang (17 MP · 4 Tia) — Lõi nhựa hổ phách cổ thụ giải phóng lưới bốn tia sét vàng rực cắt ngọt giáp trụ địch.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "honey_amber", 2: "emerald", 3: "gold_core", 4: "bronze"},
                EMI_WORLDTREE_AMBER,
                {"rings": 2, "relief": RELIEF_BARK},
                yaw=-12.0, tilt=-46.0, pitch=16.0,
            ),
        },
        {
            "id": "tesla_worldtree_root_lightning",
            "name": "Máy Phát Sét Rễ Cổ Thụ",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 53,
            "range": 31.0,
            "proj_speed": 42.0,
            "knockback": 8.4,
            "cooldown": 0.43,
            "mana_cost": 19,
            "proj_count": 5,
            "spread_deg": 18.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.58, 1.0, 0.44],
            "held_style": "raised",
            "desc": "53 Sát thương Hồ Quang (19 MP · 5 Tia) — Chảo gương bạch kim nạm cành vàng cổ thụ hội tụ sấm rễ rừng phóng 5 tia sét hủy diệt!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_worldtree_root_lightning_projector,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — ALL 6 VISUALLY DISTINCT (228.1..351.9 DPS)
        # ======================================================================
        {
            "id": "wrench_bio_hydraulic_spanner",
            "name": "Cờ Lê Thủy Lực Sinh Cơ",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 73,
            "range": 4.0,
            "knockback": 8.6,
            "cooldown": 0.32,
            "mana_cost": 5,
            "glow": [0.46, 0.98, 0.26],
            "held_style": "tool",
            "desc": "73 Sát thương Kỹ Sư (5 MP) — Ngàm hợp kim ngọc lục dẫn ống thủy lực quật văng địch và lập tức ép xung Tháp Pháo (+55% tốc bắn 6 giây).",
            "sculpt": _sculpt(
                "wrench",
                {1: "emerald", 2: "brass", 3: "lime_core", 4: "oak_wood"},
                EMI_TOXIC_LIME,
                {"jaw_span": 6.0, "length": 27.2, "double_end": False, "relief": RELIEF_CHITIN},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "wrench_alchemical_valve_key",
            "name": "Cờ Lê Vô-Lăng Van Giả Kim",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 78,
            "range": 4.1,
            "knockback": 9.2,
            "cooldown": 0.31,
            "mana_cost": 6,
            "glow": [0.76, 0.38, 1.0],
            "held_style": "tool",
            "desc": "78 Sát thương Kỹ Sư (6 MP) — Cờ lê chữ T gắn vô-lăng tím bốn chấu mở van giả kim cực nhanh và bơm công suất cho toàn bộ Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "silver", 2: "aether_violet", 3: "lime_core", 4: "bronze"},
                EMI_TOXIC_LIME,
                {},
                yaw=20.0, tilt=34.0, pitch=15.0,
                build_fn=_build_alchemical_valve_wheel_wrench,
            ),
        },
        {
            "id": "wrench_chitin_ratchet_key",
            "name": "Cờ Lê Bánh Cóc Giáp Kitin",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 84,
            "range": 4.3,
            "knockback": 9.8,
            "cooldown": 0.30,
            "mana_cost": 6,
            "glow": [1.0, 0.80, 0.26],
            "held_style": "tool",
            "desc": "84 Sát thương Kỹ Sư (6 MP) — Đầu bánh cóc sáu răng kết hợp Pít-Tông sinh cơ đập vỡ giáp kẻ địch và ép xung dây chuyền Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "toxic_lime", 2: "honey_amber", 3: "gold_core", 4: "alchemist_olive"},
                EMI_WORLDTREE_AMBER,
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_chitin_hydraulic_ratchet_wrench,
            ),
        },
        {
            "id": "wrench_bio_pincer_calibrator",
            "name": "Cờ Lê Kẹp Nanh Hiệu Chỉnh",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 4.4,
            "knockback": 10.4,
            "cooldown": 0.29,
            "mana_cost": 7,
            "glow": [0.74, 0.36, 1.0],
            "held_style": "tool",
            "desc": "88 Sát thương Kỹ Sư (7 MP) — Cặp ngàm kẹp Kitin cong ôm tinh thể bào tử tím đập tan phòng tuyến và kích hoạt quá tải Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "jade", 2: "ivory_bone", 3: "void_core", 4: "emerald"},
                EMI_SPORE_VIOLET,
                {},
                yaw=22.0, tilt=-34.0, pitch=15.0,
                build_fn=_build_bio_pincer_calibrator_wrench,
            ),
        },
        {
            "id": "wrench_worldtree_sap_spanner",
            "name": "Cờ Lê Hai Đầu Nhựa Thần Mộc",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 92,
            "range": 4.6,
            "knockback": 10.8,
            "cooldown": 0.28,
            "mana_cost": 8,
            "glow": [0.54, 1.0, 0.36],
            "held_style": "tool",
            "desc": "92 Sát thương Kỹ Sư (8 MP) — Cờ lê hai đầu bằng hợp kim hổ phách nạm nhựa thần mộc giáng đòn chấn động và đồng bộ tăng tốc Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "honey_amber", 2: "solar_gold", 3: "lime_core", 4: "oak_wood"},
                EMI_EMERALD_SAP,
                {"jaw_span": 7.4, "length": 30.2, "double_end": True, "relief": RELIEF_BARK},
                yaw=-12.0, tilt=-46.0, pitch=17.0,
            ),
        },
        {
            "id": "wrench_druid_tuning_wrench",
            "name": "Cờ Lê Điều Chỉnh Cổ Thụ Yggdrakon",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 95,
            "range": 4.7,
            "knockback": 11.4,
            "cooldown": 0.27,
            "mana_cost": 9,
            "glow": [1.0, 0.88, 0.34],
            "held_style": "tool",
            "desc": "95 Sát thương Kỹ Sư (9 MP) — Âm thoa bạch kim viền ngọc lục ôm lõi tinh nhựa Yggdrakon quật ngã Boss và ép xung toàn bộ hỏa lực cơ khí!",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "emerald", 3: "gold_core", 4: "solar_gold"},
                EMI_SUNSAP_GOLD,
                {},
                yaw=26.0, tilt=-28.0, pitch=16.0,
                build_fn=_build_worldtree_tuning_spanner,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — Plague Spore, Corrosive Acid & Thorn-Snare Mines (229.2..349.0 DPS)
        # ======================================================================
        {
            "id": "mine_plague_spore_sea",
            "name": "Thủy Lôi Bào Tử Dịch Hạch",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 67,
            "range": 20.0,
            "proj_speed": 20.0,
            "knockback": 9.0,
            "cooldown": 0.48,
            "mana_cost": 11,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [0.46, 0.98, 0.24],
            "held_style": "heavy",
            "desc": "67 Sát thương Mìn Nổ (11 MP · 2 Quả) — Rải đôi thủy lôi sáu gai chứa bào tử dịch hạch nổ tung tạo đám mây độc ăn mòn diện rộng.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "toxic_lime", 2: "brass", 3: "lime_core", 4: "alchemist_olive"},
                EMI_TOXIC_LIME,
                {"spikes": 6, "relief": RELIEF_CHITIN},
                yaw=-20.0, tilt=2.0, pitch=15.0,
            ),
        },
        {
            "id": "mine_corrosive_acid_canister",
            "name": "Mìn Bình Axit Ăn Mòn",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 73,
            "range": 21.0,
            "proj_speed": 21.0,
            "knockback": 9.6,
            "cooldown": 0.47,
            "mana_cost": 12,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [0.56, 1.0, 0.34],
            "held_style": "heavy",
            "desc": "73 Sát thương Mìn Nổ (12 MP · 2 Quả) — Bình trụ nén axit đậm đặc gắn sáu vòi phun phát nổ làm tan chảy lớp giáp của bầy quái vật.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "aether_violet", 2: "gold", 3: "lime_core", 4: "bronze"},
                EMI_TOXIC_LIME,
                {},
                yaw=24.0, tilt=-8.0, pitch=13.0,
                build_fn=_build_corrosive_acid_canister_mine,
            ),
        },
        {
            "id": "mine_chitin_shrapnel_bomb",
            "name": "Mìn Mảnh Vỡ Giáp Kitin",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 21.0,
            "proj_speed": 21.5,
            "knockback": 10.2,
            "cooldown": 0.50,
            "mana_cost": 14,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.80, 0.24],
            "held_style": "heavy",
            "desc": "72 Sát thương Mìn Nổ (14 MP · 3 Quả) — Chùm ba quả mìn tám gai nhồi mảnh vỏ Kitin sắc nhọn tạo vụ nổ dây chuyền càn quét địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "emerald", 2: "honey_amber", 3: "gold_core", 4: "oak_wood"},
                EMI_WORLDTREE_AMBER,
                {"spikes": 8, "relief": RELIEF_SCALES},
                yaw=16.0, tilt=12.0, pitch=16.0,
            ),
        },
        {
            "id": "mine_thorn_snare_pod",
            "name": "Mìn Bẫy Gai Rễ Bào Tử",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 78,
            "range": 22.0,
            "proj_speed": 22.0,
            "knockback": 11.0,
            "cooldown": 0.50,
            "mana_cost": 15,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.96, 0.38, 0.80],
            "held_style": "heavy",
            "desc": "78 Sát thương Mìn Nổ (15 MP · 3 Quả) — Bộ ba kén gai rễ lơ lửng kích nổ cụm dây leo tẩm độc giữ chân và xé toạc đội hình địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "jade", 2: "aether_violet", 3: "magenta_core", 4: "forest_leaf"},
                EMI_BLOSSOM_MAGENTA,
                {},
                yaw=-28.0, tilt=10.0, pitch=18.0,
                build_fn=_build_thorn_snare_pod_mine,
            ),
        },
        {
            "id": "mine_morbus_miasma_orb",
            "name": "Thủy Lôi Khí Độc Morbus",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 85,
            "range": 23.0,
            "proj_speed": 22.5,
            "knockback": 11.6,
            "cooldown": 0.50,
            "mana_cost": 17,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.46, 0.98, 0.28],
            "held_style": "heavy",
            "desc": "85 Sát thương Mìn Nổ (17 MP · 3 Quả) — Ba khối cầu tím năm gai nhồi chướng khí của Morbus phát nổ giải phóng luồng độc xanh hủy diệt.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "royal_velvet", 2: "toxic_lime", 3: "lime_core", 4: "eggplant_purple"},
                EMI_TOXIC_LIME,
                {"spikes": 5, "relief": RELIEF_HARLEQUIN},
                yaw=-14.0, tilt=-14.0, pitch=17.0,
            ),
        },
        {
            "id": "mine_worldtree_amber_burst",
            "name": "Thủy Lôi Hổ Phách Thần Mộc",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 24.0,
            "proj_speed": 23.5,
            "knockback": 12.4,
            "cooldown": 0.49,
            "mana_cost": 18,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.58, 1.0, 0.44],
            "held_style": "heavy",
            "desc": "88 Sát thương Mìn Nổ (18 MP · 3 Quả) — Bộ ba thủy lôi mười gai bạch kim nén tinh hoa nhựa thần mộc đánh sập mọi lớp phòng thủ Boss!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {"spikes": 10, "relief": RELIEF_BROCADE},
                yaw=28.0, tilt=-6.0, pitch=19.0,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & ROOT-BORES (4) — power: 195, 208, 222, 235 | combat dmg 38..48 (200.0..240.0 DPS < Melee!)
        # ======================================================================
        {
            "id": "drill_biomech_root_auger",
            "name": "Mũi Khoan Xoắn Rễ Sinh Cơ",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 195,
            "mine_dps": 304.0,
            "damage": 38,
            "range": 3.8,
            "knockback": 6.6,
            "cooldown": 0.19,
            "glow": [0.46, 0.98, 0.26],
            "held_style": "tool",
            "desc": "Sức đào 195 (Tốc phá đá 304/giây) — Mũi khoan bốn rãnh chạy Tua-Bin sinh cơ cắt xuyên tầng rễ hóa thạch và quặng độc nhanh gọn.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "emerald", 2: "brass", 3: "lime_core", 4: "oak_wood"},
                EMI_TOXIC_LIME,
                {"flutes": 4, "relief": RELIEF_CHITIN},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "pickaxe_chitin_root_breaker",
            "name": "Cúp Phá Rễ Giáp Kitin",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 208,
            "mine_dps": 332.0,
            "damage": 42,
            "range": 4.0,
            "knockback": 7.2,
            "cooldown": 0.20,
            "glow": [1.0, 0.80, 0.26],
            "held_style": "tool",
            "desc": "Sức đào 208 (Tốc phá đá 332/giây) — Lưỡi cúp đôi rèn từ vỏ giáp Kitin bổ vỡ đá mạch cổ thụ và tinh thể hổ phách dễ dàng.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "toxic_lime", 2: "honey_amber", 3: "gold_core", 4: "bronze"},
                EMI_WORLDTREE_AMBER,
                {"span": 12.8, "relief": RELIEF_SCALES},
                yaw=18.0, tilt=-42.0, pitch=15.0,
            ),
        },
        {
            "id": "drill_worldtree_twin_bore",
            "name": "Máy Khoan Đôi Rễ Cổ Thụ",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 222,
            "mine_dps": 362.0,
            "damage": 45,
            "range": 4.1,
            "knockback": 7.6,
            "cooldown": 0.20,
            "glow": [0.24, 0.96, 0.56],
            "held_style": "tool",
            "desc": "Sức đào 222 (Tốc phá đá 362/giây) — Cặp mũi xoắn ngược chiều đẩy bằng Pít-Tông sinh cơ nghiền nát mọi tầng khoáng thạch cứng nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "jade", 2: "solar_gold", 3: "lime_core", 4: "oak_wood"},
                EMI_EMERALD_SAP,
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_root_twin_auger_drill,
            ),
        },
        {
            "id": "drill_yggdrakon_amber_laser",
            "name": "Mũi Cắt Laser Hổ Phách Thần Mộc",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 235,
            "mine_dps": 396.0,
            "damage": 48,
            "range": 4.3,
            "knockback": 8.0,
            "cooldown": 0.20,
            "glow": [0.58, 1.0, 0.44],
            "held_style": "tool",
            "desc": "Sức đào 235 (Tốc phá đá 396/giây) — Mũi cắt bảy rãnh bạch kim hội tụ tia Laser hổ phách cổ thụ xẻ ngọt mọi tầng địa chất sâu nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {"flutes": 7, "relief": RELIEF_BROCADE},
                yaw=24.0, tilt=-32.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE — PLAGUE SABRE, EMERALD THORN, VENOM CLAYMORE & WORLDTREE GREATSWORD (4) — 253.1..350.0 DPS
        # ======================================================================
        {
            "id": "sword_plague_alchemist_sabre",
            "name": "Quân Đao Độc Dịch Morbus",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 47,
            "range": 3.9,
            "proj_speed": 31.0,
            "knockback": 8.6,
            "cooldown": 0.32,
            "proj_count": 1,
            "kin_mode": "zigzag_bolt",
            "glow": [0.48, 0.98, 0.24],
            "held_style": "tool",
            "desc": "47 Sát thương Cận Chiến — Lưỡi đao cong xanh lục viền thạch anh tím chém chớp nhoáng và phóng luồng sóng độc dịch ziczac xuyên địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "toxic_lime", 2: "aether_violet", 3: "lime_core", 4: "bronze"},
                EMI_TOXIC_LIME,
                {"blade_w": 4.8, "length": 34.6, "guard_span": 2.2, "curve": 4.8, "gear_guard": False, "relief": RELIEF_CHITIN},
                yaw=-22.0, tilt=-40.0, pitch=13.0, icon_fill=26.6,
            ),
        },
        {
            "id": "sword_emerald_thorn_blade",
            "name": "Kiếm Gai Ngọc Lục Bảo",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 44,
            "range": 4.2,
            "proj_speed": 29.0,
            "knockback": 10.6,
            "cooldown": 0.38,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": [0.24, 0.96, 0.56],
            "held_style": "tool",
            "desc": "44 Sát thương Cận Chiến (2 Sóng Gai) — Lưỡi kiếm ngọc lục viền vàng ròng tôi trong nhựa cổ thụ quét cặp sóng gai sắc bén càn quét địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "oak_wood"},
                EMI_EMERALD_SAP,
                {"blade_w": 5.0, "length": 36.2, "guard_span": 2.7, "curve": 0.0, "gear_guard": False, "relief": RELIEF_BARK},
                yaw=16.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
            ),
        },
        {
            "id": "sword_venom_fang_claymore",
            "name": "Đại Kiếm Nanh Độc Sinh Cơ",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 48,
            "range": 4.3,
            "proj_speed": 33.0,
            "knockback": 10.2,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": [0.46, 0.98, 0.28],
            "held_style": "tool",
            "desc": "48 Sát thương Cận Chiến (2 Tia Kiếm) — Chắn tay nanh độc hổ phách hội tụ axit sinh cơ phóng đôi kiếm khí gia tốc ăn mòn giáp Boss!",
            "sculpt": _sculpt(
                "sword",
                {1: "jade", 2: "honey_amber", 3: "lime_core", 4: "aether_violet"},
                EMI_TOXIC_LIME,
                {},
                yaw=-12.0, tilt=-46.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_venom_fang_claymore,
            ),
        },
        {
            "id": "sword_worldtree_ancient_greatsword",
            "name": "Trọng Kiếm Cổ Thụ Yggdrakon",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 52,
            "range": 4.5,
            "proj_speed": 33.0,
            "knockback": 11.8,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": [0.58, 1.0, 0.44],
            "held_style": "tool",
            "desc": "52 Sát thương Cận Chiến (2 Sóng Thần Mộc) — Trọng kiếm bản lớn bạch kim gắn chắn gạc vàng cổ thụ xả đôi sóng tinh nhựa chẻ đôi giáp Boss!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {},
                yaw=24.0, tilt=-30.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_worldtree_antler_greatsword,
            ),
        },

        # ======================================================================
        # 9. RANGER — THORN COMPOUND BOW, VENOM CROSSBOW, AMBER BOW & BIO-NEEDLE RIFLE (4) — 231.3..346.9 DPS
        # ======================================================================
        {
            "id": "bow_thorn_compound",
            "name": "Cung Ròng Rọc Gai Độc",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 48,
            "range": 25.0,
            "proj_speed": 34.0,
            "knockback": 6.2,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.15,
            "kin_mode": "straight",
            "glow": [0.46, 0.98, 0.26],
            "held_style": "raised",
            "desc": "48 Sát thương Xạ Thủ (2 Tên · +15% Chí mạng) — Ròng rọc đồng căng dây phóng đôi mũi tên gai độc xuyên phá mục tiêu tầm 25m.",
            "sculpt": _sculpt(
                "bow",
                {1: "emerald", 2: "brass", 3: "lime_core", 4: "oak_wood"},
                EMI_TOXIC_LIME,
                {"arch": 9.8, "compound": True, "relief": RELIEF_BARK},
                yaw=-22.0, tilt=-36.0, pitch=12.0, icon_fill=25.6,
            ),
        },
        {
            "id": "crossbow_venom_repeater",
            "name": "Nỏ Liên Thanh Nọc Độc",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 53,
            "range": 26.0,
            "proj_speed": 37.0,
            "knockback": 6.8,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.17,
            "kin_mode": "accel_lance",
            "glow": [0.74, 0.38, 1.0],
            "held_style": "raised",
            "desc": "53 Sát thương Xạ Thủ (2 Tiễn · +17% Chí mạng) — Cơ cấu tự nạp tinh vi bắn liên thanh hai mũi tiễn tẩm kịch độc gia tốc cực nhanh.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "aether_violet", 2: "toxic_lime", 3: "lime_core", 4: "mahogany"},
                EMI_TOXIC_LIME,
                {"span": 12.6, "relief": RELIEF_CHITIN},
                yaw=18.0, tilt=-40.0, pitch=14.0,
            ),
        },
        {
            "id": "bow_worldtree_amber_wood",
            "name": "Thần Cung Gỗ Hổ Phách",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 45,
            "range": 28.0,
            "proj_speed": 40.0,
            "knockback": 7.0,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.21,
            "kin_mode": "sine_slither",
            "glow": [1.0, 0.78, 0.24],
            "held_style": "raised",
            "desc": "45 Sát thương Xạ Thủ (3 Tên · +21% Chí mạng) — Thân cung gỗ hổ phách cổ thụ nạm ngọc lục bắn ba mũi tên lượn sóng truy sát Boss.",
            "sculpt": _sculpt(
                "bow",
                {1: "honey_amber", 2: "emerald", 3: "gold_core", 4: "oak_wood"},
                EMI_WORLDTREE_AMBER,
                {"arch": 10.8, "compound": False, "relief": RELIEF_BARK},
                yaw=-14.0, tilt=-44.0, pitch=16.0, icon_fill=26.2,
            ),
        },
        {
            "id": "rifle_bio_needle_sniper",
            "name": "Súng Bắn Tỉa Kim Sinh Cơ",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 48,
            "range": 31.0,
            "proj_speed": 44.0,
            "knockback": 7.4,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.25,
            "kin_mode": "accel_lance",
            "glow": [0.58, 1.0, 0.44],
            "held_style": "raised",
            "desc": "48 Sát thương Xạ Thủ (3 Phát · +25% Chí mạng) — Súng săn báng gỗ cổ thụ gắn cánh cung ngọc lục xả loạt ba kim sinh cơ xuyên giáp 31m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "emerald", 3: "lime_core", 4: "oak_wood"},
                EMI_EMERALD_SAP,
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_ranger_bio_needle_rifle,
            ),
        },

        # ======================================================================
        # 10. MAGE — ANCIENT ALCHEMY GRIMOIRE, PLAGUE CENSER STAFF & WORLDTREE ANTLER STAFF (3) — 243.8..350.0 DPS
        # ======================================================================
        {
            "id": "tome_ancient_alchemy_grimoire",
            "name": "Cổ Thư Giả Kim Độc Dịch",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 50,
            "range": 24.0,
            "proj_speed": 29.0,
            "knockback": 6.4,
            "cooldown": 0.32,
            "mana_cost": 13,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": [0.48, 0.98, 0.26],
            "held_style": "heavy",
            "desc": "50 Sát thương Phép (13 MP · 2 Cầu Truy Kích) — Bìa sách thạch anh tím nạm vàng cổ khắc bí chú giả kim phóng cặp cầu độc săn đuổi địch.",
            "sculpt": _sculpt(
                "tome",
                {1: "aether_violet", 2: "solar_gold", 3: "lime_core", 4: "eggplant_purple"},
                EMI_TOXIC_LIME,
                {"relief": RELIEF_BROCADE},
                yaw=-20.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "staff_plague_censer_morbus",
            "name": "Trượng Lư Hương Dịch Hạch",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 44,
            "range": 26.0,
            "proj_speed": 32.0,
            "knockback": 6.8,
            "cooldown": 0.36,
            "mana_cost": 15,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.76, 0.36, 1.0],
            "held_style": "raised",
            "desc": "44 Sát thương Phép (15 MP · 3 Tia) — Lư hương treo đầu gậy của Morbus tỏa khói độc phóng ba luồng sét dịch hạch sắc lẹm tầm 26m.",
            "sculpt": _sculpt(
                "staff",
                {1: "toxic_lime", 2: "brass", 3: "void_core", 4: "alchemist_olive"},
                EMI_SPORE_VIOLET,
                {},
                yaw=18.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_plague_censer_staff,
            ),
        },
        {
            "id": "staff_worldtree_antler",
            "name": "Quyền Trượng Gạc Cổ Thụ Yggdrakon",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 54,
            "range": 28.0,
            "proj_speed": 35.0,
            "knockback": 7.6,
            "cooldown": 0.36,
            "mana_cost": 18,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": [1.0, 0.84, 0.30],
            "held_style": "raised",
            "desc": "54 Sát thương Phép (18 MP · 3 Tia) — Cặp gạc cổ thụ ôm viên tinh nhựa hổ phách phóng ba luồng quang năng tự nhiên xuyên giáp Boss!",
            "sculpt": _sculpt(
                "staff",
                {1: "honey_amber", 2: "emerald", 3: "gold_core", 4: "oak_wood"},
                EMI_SUNSAP_GOLD,
                {},
                yaw=-24.0, tilt=-32.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_worldtree_antler_staff,
            ),
        },

        # ======================================================================
        # 11. SUMMONER — 2x THORN VINE WHIPS + 1x TOXIC HORNET SWARM STAFF (3)
        # ======================================================================
        {
            "id": "whip_thorn_vine_lash",
            "name": "Roi Dây Gai Rừng Cổ Thụ",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 51,
            "range": 5.6,
            "proj_speed": 31.0,
            "knockback": 6.8,
            "cooldown": 0.32,
            "glow": [0.24, 0.96, 0.56],
            "held_style": "tool",
            "desc": "51 Sát thương Triệu Hồi — Quất dây gai ngọc lục khắc Ấn Tập Trung (+20% sát thương Triệu Hồi 5 giây) và phóng tia truy kích.",
            "sculpt": _sculpt(
                "whip",
                {1: "emerald", 2: "honey_amber", 3: "lime_core", 4: "oak_wood"},
                EMI_EMERALD_SAP,
                {"relief": RELIEF_BARK},
                yaw=-24.0, tilt=-28.0, pitch=14.0, icon_fill=26.4,
            ),
        },
        {
            "id": "whip_worldtree_barbed_briar",
            "name": "Roi Song Dây Gai Bào Tử",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 61,
            "range": 6.0,
            "proj_speed": 34.0,
            "knockback": 7.6,
            "cooldown": 0.30,
            "glow": [0.96, 0.38, 0.80],
            "held_style": "tool",
            "desc": "61 Sát thương Triệu Hồi — Roi hai nhánh nạm gai bào tử phát sáng quất rộng 6.0m, hiệu triệu toàn bộ đàn ong và Drone dồn hỏa lực vào Boss!",
            "sculpt": _sculpt(
                "whip",
                {1: "toxic_lime", 2: "aether_violet", 3: "magenta_core", 4: "forest_leaf"},
                EMI_BLOSSOM_MAGENTA,
                {},
                yaw=26.0, tilt=26.0, pitch=15.0, icon_fill=26.4,
                build_fn=_build_barbed_thorn_twin_whip,
            ),
        },
        {
            "id": "staff_toxic_hornet_swarm",
            "name": "Gậy Triệu Hồi Đàn Ong Độc",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 70,
            "range": 25.0,
            "proj_speed": 33.0,
            "knockback": 6.2,
            "cooldown": 0.21,
            "mana_cost": 15,
            "max_summons": 6,
            "glow": [0.54, 1.0, 0.32],
            "held_style": "raised",
            "desc": "70 Sát thương Triệu Hồi (15 MP · Tối đa 6 Ong) — Triệu hồi đàn ong bắp cày độc cánh ngọc lục bám đuổi châm chích ăn mòn giáp mục tiêu!",
            "sculpt": _sculpt(
                "staff",
                {1: "solar_gold", 2: "emerald", 3: "lime_core", 4: "bronze"},
                EMI_TOXIC_LIME,
                {"head_r": 6.6, "staff_style": "hornet", "relief": RELIEF_CHITIN},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.0,
            ),
        },

        # ======================================================================
        # 12. ROGUE — VENOM FANG DAGGER, BIO-LEAF CHAKRAM & MORBUS PLAGUE SAI (3) — 244.4..353.6 DPS
        # ======================================================================
        {
            "id": "dagger_venom_fang",
            "name": "Đoản Kiếm Nanh Độc Dịch",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 46,
            "range": 22.0,
            "proj_speed": 37.0,
            "knockback": 5.8,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.19,
            "kin_mode": "straight",
            "glow": [0.46, 0.98, 0.26],
            "held_style": "tool",
            "desc": "46 Sát thương Sát Thủ (2 Phi Đao · +19% Chí mạng) — Cặp chủy thủ nanh ngọc rãnh phát quang phóng siêu tốc, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "bronze"},
                EMI_TOXIC_LIME,
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0, icon_fill=26.6,
                build_fn=_build_venom_fang_dagger,
            ),
        },
        {
            "id": "chakram_bio_leaf_serrated",
            "name": "Luân Đao Lá Răng Cưa Sinh Cơ",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 54,
            "range": 24.0,
            "proj_speed": 35.0,
            "knockback": 7.0,
            "cooldown": 0.28,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.23,
            "kin_mode": "boomerang",
            "glow": [0.54, 1.0, 0.36],
            "held_style": "heavy",
            "desc": "54 Sát thương Sát Thủ (2 Luân Đao · +23% Chí mạng) — Vành luân đao lá răng cưa viền hổ phách xoáy quay về cắt xuyên hàng địch hai chiều.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "toxic_lime", 2: "honey_amber", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {"is_chakram": True, "relief": RELIEF_CHITIN},
                yaw=-16.0, tilt=8.0, pitch=16.0,
            ),
        },
        {
            "id": "dagger_morbus_plague_sai",
            "name": "Song Trảo Độc Dược Morbus",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 53,
            "range": 25.0,
            "proj_speed": 41.0,
            "knockback": 6.6,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.27,
            "kin_mode": "zigzag_bolt",
            "glow": [0.56, 1.0, 0.34],
            "held_style": "tool",
            "desc": "53 Sát thương Sát Thủ (3 Phi Đao · +27% Chí mạng) — Chủy thủ ba ngạnh ngà trắng viền tím phóng đường ziczac tẩm kịch độc đánh úp chí mạng!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "ivory_bone", 2: "aether_violet", 3: "lime_core", 4: "emerald"},
                EMI_TOXIC_LIME,
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_morbus_plague_sai,
            ),
        },

        # ======================================================================
        # 13. PALADIN — WORLDTREE AMBER WARHAMMER, EMERALD DRUID LANCE & CHITIN BASTION MAUL (3) — 244.7..350.0 DPS
        # ======================================================================
        {
            "id": "hammer_worldtree_amber",
            "name": "Chiến Chùy Hổ Phách Thần Mộc",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 52,
            "range": 19.0,
            "proj_speed": 28.0,
            "knockback": 11.6,
            "cooldown": 0.38,
            "mana_cost": 11,
            "glow": [1.0, 0.80, 0.24],
            "held_style": "tool",
            "desc": "52 Sát thương Thánh Kỵ Sĩ (11 MP) — Đầu búa hổ phách viền ngọc lục giáng sấm mở Vòng Thánh Địa hồi máu và bắn thương cổ thụ xuyên địch.",
            "sculpt": _sculpt(
                "hammer",
                {1: "honey_amber", 2: "emerald", 3: "gold_core", 4: "oak_wood"},
                EMI_WORLDTREE_AMBER,
                {"head_w": 16.6, "relief": RELIEF_BARK},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
            ),
        },
        {
            "id": "lance_emerald_druid",
            "name": "Mộc Thương Ngọc Lục Bảo",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 59,
            "range": 5.1,
            "proj_speed": 32.0,
            "knockback": 12.4,
            "cooldown": 0.37,
            "mana_cost": 13,
            "glow": [0.24, 0.96, 0.56],
            "held_style": "tool",
            "desc": "59 Sát thương Thánh Kỵ Sĩ (13 MP) — Mũi thương bạch kim khắc cổ ngữ rừng sâu đâm xung kích hất văng kẻ địch và trải Thánh Địa hồi sinh.",
            "sculpt": _sculpt(
                "lance",
                {1: "paladin_ivory", 2: "emerald", 3: "lime_core", 4: "solar_gold"},
                EMI_EMERALD_SAP,
                {"relief": RELIEF_SCALES},
                yaw=18.0, tilt=-42.0, pitch=14.0, icon_fill=27.0,
            ),
        },
        {
            "id": "hammer_chitin_bastion_maul",
            "name": "Thánh Chùy Thành Lũy Giáp Kitin",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 71,
            "range": 21.0,
            "proj_speed": 32.0,
            "knockback": 13.2,
            "cooldown": 0.36,
            "mana_cost": 15,
            "glow": [0.58, 1.0, 0.44],
            "held_style": "tool",
            "desc": "71 Sát thương Thánh Kỵ Sĩ (15 MP) — Đại chùy thành lũy bọc cánh giáp Kitin ngọc bích giáng đòn phán quyết và triệu hồi Thánh Địa bất diệt!",
            "sculpt": _sculpt(
                "hammer",
                {1: "solar_gold", 2: "jade", 3: "lime_core", 4: "bronze"},
                EMI_EMERALD_SAP,
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_chitin_bastion_maul,
            ),
        },

        # ======================================================================
        # 14. BARD — FOREST CHIME LUTE & WORLDTREE BLOSSOM HARP (2) — 280.0..350.0 DPS
        # ======================================================================
        {
            "id": "lute_forest_chime",
            "name": "Đàn Tỳ Bà Chuông Rừng Cổ Thụ",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 54,
            "range": 23.0,
            "proj_speed": 28.0,
            "knockback": 6.2,
            "cooldown": 0.30,
            "mana_cost": 11,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": [0.46, 0.98, 0.28],
            "held_style": "heavy",
            "desc": "54 Sát thương Nhạc Sư (11 MP · 2 Nốt) — Hộp đàn gỗ cổ thụ viền vàng cộng hưởng ngân vang hai nốt chuông rừng xuyên giáp và xoay vòng 3 hào quang cổ vũ.",
            "sculpt": _sculpt(
                "instrument",
                {1: "oak_wood", 2: "solar_gold", 3: "lime_core", 4: "emerald"},
                EMI_EMERALD_SAP,
                {"is_harp": False, "relief": RELIEF_BARK},
                yaw=-20.0, tilt=-12.0, pitch=14.0,
            ),
        },
        {
            "id": "harp_worldtree_blossom",
            "name": "Đàn Hạc Hoa Nở Thần Mộc",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 54,
            "range": 25.0,
            "proj_speed": 31.0,
            "knockback": 7.0,
            "cooldown": 0.36,
            "mana_cost": 14,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": [1.0, 0.84, 0.34],
            "held_style": "heavy",
            "desc": "54 Sát thương Nhạc Sư (14 MP · 3 Nốt) — Khung đàn vàng cổ thụ điểm cánh hoa thần mộc tấu khúc giao hưởng sinh mệnh tiếp sức toàn đội!",
            "sculpt": _sculpt(
                "instrument",
                {1: "solar_gold", 2: "sakura_pink", 3: "gold_core", 4: "emerald"},
                EMI_SUNSAP_GOLD,
                {"is_harp": True, "relief": RELIEF_BROCADE},
                yaw=18.0, tilt=8.0, pitch=12.0,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST — PLAGUE MORBUS COMBAT GRENADE-ALEMBICS (2) — 277.4..352.9 DPS
        # ======================================================================
        {
            "id": "flask_morbus_plague_grenade",
            "name": "Bình Lựu Đạn Dịch Hạch Morbus",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 55,
            "range": 21.0,
            "proj_speed": 24.0,
            "knockback": 7.4,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": [0.46, 0.98, 0.24],
            "held_style": "heavy",
            "desc": "55 Sát thương Giả Kim (2 Bình) — Bình lồng đồng chứa hỗn hợp dịch hạch đậm đặc nảy bật hai lần làm tan chảy giáp kẻ địch diện rộng.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "emerald", 2: "brass", 3: "lime_core", 4: "alchemist_olive"},
                EMI_TOXIC_LIME,
                {"shape": "erlenmeyer"},
                yaw=-18.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "flask_morbus_venom_alembic",
            "name": "Bình Chưng Cất Kịch Độc Morbus",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 59,
            "range": 22.0,
            "proj_speed": 25.5,
            "knockback": 8.2,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": [0.96, 0.38, 0.80],
            "held_style": "heavy",
            "desc": "59 Sát thương Giả Kim (3 Bình) — Bộ ba bình hình thoi chứa tinh chất kịch độc Morbus nổ nảy dây chuyền nghiền nát đội hình Boss!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "aether_violet", 2: "solar_gold", 3: "magenta_core", 4: "toxic_lime"},
                EMI_BLOSSOM_MAGENTA,
                {"shape": "diamond"},
                yaw=22.0, tilt=-8.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 16. REAPER — BRIGHT TOXIC LIME/EMERALD & WORLDTREE GOLD SCYTHES (2) — 280.6..348.6 DPS
        # ======================================================================
        {
            "id": "scythe_plague_venom_reaper",
            "name": "Lưỡi Hái Kịch Độc Dịch Hạch",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 56,
            "range": 4.7,
            "proj_speed": 28.0,
            "knockback": 9.4,
            "cooldown": 0.36,
            "glow": [0.46, 0.98, 0.26],
            "held_style": "tool",
            "desc": "56 Sát thương Tử Thần — Lưỡi liềm xanh lục phát quang viền thạch anh tím quét vòng 360 độ và ném lưỡi hái kịch độc xoay hồi về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "toxic_lime", 2: "aether_violet", 3: "lime_core", 4: "brass"},
                EMI_TOXIC_LIME,
                {"relief": RELIEF_CHITIN},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.0,
            ),
        },
        {
            "id": "scythe_worldtree_twin_crescent",
            "name": "Song Liêm Cổ Thụ Yggdrakon",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 68,
            "range": 4.9,
            "proj_speed": 31.0,
            "knockback": 10.4,
            "cooldown": 0.35,
            "glow": [1.0, 0.86, 0.34],
            "held_style": "tool",
            "desc": "68 Sát thương Tử Thần — Đại liêm đôi ngọc lục viền vàng ròng gặt sinh lực cổ thụ và phóng vầng trăng hổ phách Yggdrakon hồi chuyển!",
            "sculpt": _sculpt(
                "scythe",
                {1: "emerald", 2: "solar_gold", 3: "gold_core", 4: "ivory_bone"},
                EMI_SUNSAP_GOLD,
                {},
                yaw=24.0, tilt=24.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_worldtree_twin_crescent_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER — WORLDTREE SEASONAL-CYCLE ASTROLABE ORBS (2) — 277.4..352.9 DPS
        # ======================================================================
        {
            "id": "orb_worldtree_season_astrolabe",
            "name": "Tinh Bàn Luân Hồi Bốn Mùa",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 57,
            "range": 24.0,
            "proj_speed": 30.0,
            "knockback": 7.0,
            "cooldown": 0.31,
            "mana_cost": 13,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": [0.24, 0.96, 0.56],
            "held_style": "heavy",
            "desc": "57 Sát thương Thời Không (13 MP · 2 Tia Truy Kích) — Tinh bàn ngọc lục viền vàng bẻ cong vòng tuần hoàn bốn mùa làm chậm địch diện rộng 3 giây và hồi chiêu Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "oak_wood"},
                EMI_EMERALD_SAP,
                {"relief": RELIEF_BARK},
                yaw=-20.0, tilt=4.0, pitch=14.0,
            ),
        },
        {
            "id": "orb_yggdrakon_cycle_hourglass",
            "name": "Thiên Cầu Đồng Hồ Mùa Thần Mộc",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 62,
            "range": 26.0,
            "proj_speed": 33.0,
            "knockback": 8.0,
            "cooldown": 0.34,
            "mana_cost": 16,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": [1.0, 0.86, 0.34],
            "held_style": "heavy",
            "desc": "62 Sát thương Thời Không (16 MP · 3 Tia Truy Kích) — Đồng hồ cát hổ phách trong vòng bạch kim ngưng đọng thời gian rừng cổ thụ và phóng 3 tia truy sát Boss!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "paladin_ivory", 2: "honey_amber", 3: "gold_core", 4: "emerald"},
                EMI_SUNSAP_GOLD,
                {},
                yaw=24.0, tilt=-10.0, pitch=18.0,
                build_fn=_build_seasonal_cycle_hourglass_orb,
            ),
        },
    ]

    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_toxic_sprayer_sentry", {"mat_biomech_ingot": 7, "mat_alchemical_valve": 4, "mat_bio_servo": 2, "mat_venom_gland": 3}),
        _rec("turret_bio_chitin_gatling", {"mat_biomech_ingot": 8, "mat_chitin_plate": 4, "mat_bio_servo": 3, "mat_brass_gear": 4}),
        _rec("turret_plague_cauldron_cannon", {"mat_biomech_ingot": 8, "mat_alchemical_valve": 5, "mat_venom_gland": 4, "mat_spore_capacitor": 3}),
        _rec("turret_spore_mortar_pod", {"mat_biomech_ingot": 9, "mat_spore_capacitor": 5, "mat_chitin_plate": 5, "mat_alchemical_valve": 4}, "station_furnace"),
        _rec("turret_plague_acid_pylon", {"mat_biomech_ingot": 9, "mat_spore_capacitor": 5, "mat_druid_circuit": 4, "mat_venom_gland": 5, "item_essence_nature": 6}, "station_altar"),
        _rec("turret_venom_quad_blaster", {"mat_biomech_ingot": 10, "mat_worldtree_sap": 6, "mat_chitin_plate": 5, "mat_bio_servo": 4, "item_bar_aether": 7}, "station_altar"),
        _rec("turret_worldtree_canopy_spire", {"mat_biomech_ingot": 12, "mat_worldtree_sap": 6, "mat_druid_circuit": 6, "mat_spore_capacitor": 5, "item_essence_nature": 8}, "station_altar"),
        # 2. Engineer Railguns (7)
        _rec("railgun_bio_venom_injector", {"mat_biomech_ingot": 6, "mat_alchemical_valve": 4, "mat_venom_gland": 3, "mat_copper_coil": 4}),
        _rec("railgun_chitin_needle_carbine", {"mat_biomech_ingot": 7, "mat_chitin_plate": 4, "mat_bio_servo": 3, "mat_spore_capacitor": 2}),
        _rec("railgun_spore_flux_gauss", {"mat_biomech_ingot": 8, "mat_spore_capacitor": 5, "mat_venom_gland": 4, "item_lens": 3}),
        _rec("railgun_chitin_barbed_gauss", {"mat_biomech_ingot": 8, "mat_chitin_plate": 5, "mat_alchemical_valve": 4, "mat_spore_capacitor": 4}, "station_furnace"),
        _rec("railgun_worldtree_amber_sniper", {"mat_biomech_ingot": 9, "mat_worldtree_sap": 6, "mat_druid_circuit": 4, "mat_chitin_plate": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("railgun_spore_lance_cannon", {"mat_biomech_ingot": 10, "mat_spore_capacitor": 6, "mat_druid_circuit": 5, "mat_venom_gland": 5, "item_essence_nature": 7}, "station_altar"),
        _rec("railgun_yggdrakon_amber_lance", {"mat_biomech_ingot": 12, "mat_worldtree_sap": 7, "mat_druid_circuit": 6, "mat_bio_servo": 5, "item_shard_solar": 8}, "station_altar"),
        # 3. Engineer Drones (6)
        _rec("drone_bio_gyro_pollinator", {"mat_biomech_ingot": 6, "mat_bio_servo": 3, "mat_alchemical_valve": 3, "mat_brass_gear": 4}),
        _rec("drone_plague_mosquito_needle", {"mat_biomech_ingot": 7, "mat_venom_gland": 4, "mat_bio_servo": 3, "mat_clockwork_spring": 3}),
        _rec("drone_spore_hornet_striker", {"mat_biomech_ingot": 8, "mat_chitin_plate": 4, "mat_spore_capacitor": 4, "mat_bio_servo": 3}, "station_furnace"),
        _rec("drone_chitin_interceptor", {"mat_biomech_ingot": 8, "mat_chitin_plate": 5, "mat_worldtree_sap": 4, "mat_druid_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("drone_emerald_dryad_wing", {"mat_biomech_ingot": 9, "mat_worldtree_sap": 5, "mat_druid_circuit": 5, "mat_bio_servo": 4, "item_essence_nature": 7}, "station_altar"),
        _rec("drone_biomech_sentinel_orb", {"mat_worldtree_sap": 6, "mat_spore_capacitor": 6, "mat_druid_circuit": 6, "mat_chitin_plate": 5, "item_shard_solar": 8}, "station_altar"),
        # 4. Engineer Tesla (6)
        _rec("tesla_bio_plasma_arc", {"mat_biomech_ingot": 6, "mat_spore_capacitor": 4, "mat_arc_coil": 4, "mat_alchemical_valve": 2}),
        _rec("tesla_venom_storm_coil", {"mat_biomech_ingot": 7, "mat_venom_gland": 5, "mat_spore_capacitor": 4, "mat_copper_coil": 4}),
        _rec("tesla_spore_surge_inductor", {"mat_biomech_ingot": 8, "mat_spore_capacitor": 5, "mat_alchemical_valve": 4, "mat_aether_capacitor": 2}, "station_furnace"),
        _rec("tesla_bio_twin_plasma", {"mat_biomech_ingot": 9, "mat_alchemical_valve": 6, "mat_spore_capacitor": 5, "mat_druid_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("tesla_amber_sap_arc", {"mat_biomech_ingot": 10, "mat_druid_circuit": 5, "mat_superconductor_ring": 4, "mat_worldtree_sap": 5, "item_essence_nature": 7}, "station_altar"),
        _rec("tesla_worldtree_root_lightning", {"mat_biomech_ingot": 11, "mat_worldtree_sap": 6, "mat_druid_circuit": 6, "mat_spore_capacitor": 6, "item_crystal_aether": 8}, "station_altar"),
        # 5. Engineer Wrenches (6)
        _rec("wrench_bio_hydraulic_spanner", {"mat_biomech_ingot": 6, "mat_alchemical_valve": 3, "mat_chitin_plate": 3}),
        _rec("wrench_alchemical_valve_key", {"mat_biomech_ingot": 7, "mat_alchemical_valve": 4, "mat_bio_servo": 2, "mat_brass_gear": 3}),
        _rec("wrench_chitin_ratchet_key", {"mat_biomech_ingot": 8, "mat_chitin_plate": 4, "mat_venom_gland": 4, "mat_steam_piston": 2}, "station_furnace"),
        _rec("wrench_bio_pincer_calibrator", {"mat_biomech_ingot": 8, "mat_spore_capacitor": 5, "mat_chitin_plate": 4, "mat_druid_circuit": 3, "item_bar_aether": 6}, "station_altar"),
        _rec("wrench_worldtree_sap_spanner", {"mat_biomech_ingot": 9, "mat_worldtree_sap": 5, "mat_druid_circuit": 5, "mat_bio_servo": 3, "item_essence_nature": 7}, "station_altar"),
        _rec("wrench_druid_tuning_wrench", {"mat_biomech_ingot": 10, "mat_worldtree_sap": 6, "mat_druid_circuit": 6, "mat_spore_capacitor": 5, "item_shard_solar": 8}, "station_altar"),
        # 6. Engineer Mines (6)
        _rec("mine_plague_spore_sea", {"mat_biomech_ingot": 5, "mat_venom_gland": 4, "mat_spore_capacitor": 2, "mat_sulfur_ash": 6}),
        _rec("mine_corrosive_acid_canister", {"mat_biomech_ingot": 6, "mat_alchemical_valve": 5, "mat_venom_gland": 3, "item_gel": 6}),
        _rec("mine_chitin_shrapnel_bomb", {"mat_biomech_ingot": 7, "mat_chitin_plate": 5, "mat_spore_capacitor": 3, "mat_alchemical_valve": 4}, "station_furnace"),
        _rec("mine_thorn_snare_pod", {"mat_biomech_ingot": 8, "mat_worldtree_sap": 5, "mat_druid_circuit": 4, "mat_spore_capacitor": 4, "item_bar_aether": 5}, "station_altar"),
        _rec("mine_morbus_miasma_orb", {"mat_biomech_ingot": 9, "mat_venom_gland": 6, "mat_spore_capacitor": 5, "mat_druid_circuit": 5, "item_essence_nature": 6}, "station_altar"),
        _rec("mine_worldtree_amber_burst", {"mat_biomech_ingot": 10, "mat_worldtree_sap": 6, "mat_druid_circuit": 6, "mat_chitin_plate": 5, "item_shard_solar": 7}, "station_altar"),
        # 7. Engineer Drills & Root-Bores (4)
        _rec("drill_biomech_root_auger", {"mat_biomech_ingot": 7, "mat_alchemical_valve": 4, "mat_bio_servo": 3, "mat_brass_gear": 4}),
        _rec("pickaxe_chitin_root_breaker", {"mat_biomech_ingot": 8, "mat_chitin_plate": 5, "mat_venom_gland": 4, "item_bar_iron": 6}),
        _rec("drill_worldtree_twin_bore", {"mat_biomech_ingot": 9, "mat_worldtree_sap": 5, "mat_bio_servo": 4, "mat_steam_piston": 3}, "station_furnace"),
        _rec("drill_yggdrakon_amber_laser", {"mat_biomech_ingot": 10, "mat_worldtree_sap": 6, "mat_druid_circuit": 5, "mat_spore_capacitor": 5, "item_essence_nature": 7}, "station_altar"),
        # 8. Melee Wave (4)
        _rec("sword_plague_alchemist_sabre", {"mat_biomech_ingot": 7, "mat_venom_gland": 4, "mat_alchemical_valve": 3}),
        _rec("sword_emerald_thorn_blade", {"mat_biomech_ingot": 8, "mat_chitin_plate": 5, "mat_worldtree_sap": 4, "mat_spore_capacitor": 3}, "station_furnace"),
        _rec("sword_venom_fang_claymore", {"mat_biomech_ingot": 9, "mat_venom_gland": 6, "mat_chitin_plate": 5, "mat_druid_circuit": 4, "item_essence_nature": 6}, "station_altar"),
        _rec("sword_worldtree_ancient_greatsword", {"mat_biomech_ingot": 10, "mat_worldtree_sap": 6, "mat_chitin_plate": 6, "mat_druid_circuit": 5, "item_bar_aether": 7}, "station_altar"),
        # 9. Ranger (4)
        _rec("bow_thorn_compound", {"mat_biomech_ingot": 6, "mat_chitin_plate": 4, "mat_bio_servo": 3, "mat_clockwork_spring": 3}),
        _rec("crossbow_venom_repeater", {"mat_biomech_ingot": 8, "mat_venom_gland": 5, "mat_alchemical_valve": 4, "mat_clockwork_spring": 3}, "station_furnace"),
        _rec("bow_worldtree_amber_wood", {"mat_biomech_ingot": 8, "mat_worldtree_sap": 6, "mat_chitin_plate": 4, "mat_druid_circuit": 4, "item_essence_nature": 6}, "station_altar"),
        _rec("rifle_bio_needle_sniper", {"mat_biomech_ingot": 10, "mat_worldtree_sap": 6, "mat_druid_circuit": 5, "mat_spore_capacitor": 4, "item_bar_aether": 7}, "station_altar"),
        # 10. Mage (3)
        _rec("tome_ancient_alchemy_grimoire", {"mat_venom_gland": 5, "mat_spore_capacitor": 4, "mat_alchemical_valve": 3, "item_crystal_aether": 5}),
        _rec("staff_plague_censer_morbus", {"mat_biomech_ingot": 8, "mat_venom_gland": 5, "mat_spore_capacitor": 4, "mat_aether_capacitor": 2}, "station_furnace"),
        _rec("staff_worldtree_antler", {"mat_worldtree_sap": 6, "mat_spore_capacitor": 5, "mat_druid_circuit": 5, "item_gear_chrono": 4, "item_essence_nature": 7}, "station_altar"),
        # 11. Summoner (3)
        _rec("whip_thorn_vine_lash", {"mat_biomech_ingot": 6, "mat_worldtree_sap": 5, "mat_alchemical_valve": 3, "mat_copper_coil": 4}, "station_furnace"),
        _rec("whip_worldtree_barbed_briar", {"mat_biomech_ingot": 9, "mat_worldtree_sap": 6, "mat_druid_circuit": 5, "mat_spore_capacitor": 4, "item_essence_nature": 6}, "station_altar"),
        _rec("staff_toxic_hornet_swarm", {"mat_biomech_ingot": 8, "mat_venom_gland": 5, "mat_bio_servo": 4, "mat_druid_circuit": 4, "item_gel": 8}, "station_altar"),
        # 12. Rogue (3)
        _rec("dagger_venom_fang", {"mat_biomech_ingot": 6, "mat_venom_gland": 4, "mat_alchemical_valve": 2, "mat_clockwork_spring": 2}),
        _rec("chakram_bio_leaf_serrated", {"mat_biomech_ingot": 8, "mat_chitin_plate": 5, "mat_worldtree_sap": 4, "mat_brass_gear": 4}, "station_furnace"),
        _rec("dagger_morbus_plague_sai", {"mat_biomech_ingot": 9, "mat_venom_gland": 6, "mat_druid_circuit": 5, "mat_alchemical_valve": 5, "item_soul_ectoplasm": 5}, "station_altar"),
        # 13. Paladin (3)
        _rec("hammer_worldtree_amber", {"mat_biomech_ingot": 8, "mat_worldtree_sap": 5, "mat_chitin_plate": 4, "mat_steam_piston": 2}),
        _rec("lance_emerald_druid", {"mat_biomech_ingot": 9, "mat_worldtree_sap": 5, "mat_chitin_plate": 5, "mat_alchemical_valve": 4}, "station_furnace"),
        _rec("hammer_chitin_bastion_maul", {"mat_biomech_ingot": 10, "mat_chitin_plate": 6, "mat_druid_circuit": 5, "mat_worldtree_sap": 5, "item_essence_nature": 7}, "station_altar"),
        # 14. Bard (2)
        _rec("lute_forest_chime", {"mat_biomech_ingot": 7, "mat_worldtree_sap": 4, "mat_bio_servo": 3, "mat_clockwork_spring": 3}, "station_furnace"),
        _rec("harp_worldtree_blossom", {"mat_worldtree_sap": 6, "mat_spore_capacitor": 5, "mat_druid_circuit": 5, "mat_bio_servo": 4, "item_essence_nature": 6}, "station_altar"),
        # 15. Alchemist (2)
        _rec("flask_morbus_plague_grenade", {"mat_alchemical_valve": 5, "mat_venom_gland": 5, "mat_sulfur_ash": 8, "item_lens": 3}, "station_furnace"),
        _rec("flask_morbus_venom_alembic", {"mat_venom_gland": 6, "mat_spore_capacitor": 5, "mat_alchemical_valve": 5, "mat_druid_circuit": 4, "item_essence_nature": 6}, "station_altar"),
        # 16. Reaper (2)
        _rec("scythe_plague_venom_reaper", {"mat_biomech_ingot": 9, "mat_venom_gland": 5, "mat_chitin_plate": 4, "item_soul_ectoplasm": 4}, "station_furnace"),
        _rec("scythe_worldtree_twin_crescent", {"mat_biomech_ingot": 10, "mat_worldtree_sap": 6, "mat_chitin_plate": 5, "mat_druid_circuit": 5, "item_essence_nature": 7}, "station_altar"),
        # 17. Chronomancer (2)
        _rec("orb_worldtree_season_astrolabe", {"mat_worldtree_sap": 4, "mat_spore_capacitor": 5, "mat_alchemical_valve": 4, "item_gear_chrono": 4}, "station_furnace"),
        _rec("orb_yggdrakon_cycle_hourglass", {"mat_worldtree_sap": 6, "mat_spore_capacitor": 6, "mat_druid_circuit": 5, "item_gear_chrono": 5, "item_essence_nature": 7}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Sinh Cơ, Giả Kim Độc Dịch & Rừng Cổ Thụ",
        "boss_ids": ["boss_s18_plague_alchemist_morbus", "boss_e11_ancient_treant_yggdrakon"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
