"""Batch 05 Part B — Kỹ Sư Sinh Cơ, Giả Kim Độc Dịch & Rừng Cổ Thụ:
Armors, Exoskeletons, Wings & Equipment (66 Unique Items · 66 Recipes · 12 Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 unique crafting recipes using only existing GameData items & 8 Batch 05 Part C materials
  - `armor_sets`: 12 registered 3-piece set bonuses for `data/armor_sets_registry.json`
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
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4 = 1, 2, 3, 4


# ==============================================================================
# BESPOKE HIGH-CONTRAST HELM SCULPTORS (ZERO DARK-ON-DARK OBSIDIAN HOODS)
# ==============================================================================

def _sculpt_thornwood_hood(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """High-contrast Ranger forest-leaf hood with golden-oak thorn crest & gleaming amber eyes."""
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (8.6, 8.8, 8.4), M1, 1, relief=RELIEF_BARK)
    sc.add_crystal_prism((0.0, 18.6, -2.0), (0.0, 0.80, -0.58), 10.2, 4.9, M1, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.8, 0.0), (0.0, 8.8, 0.0), 7.4, 8.2, M2, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 13.5, 6.1), 5.9, 1.5, M2, 4, n_seg=18, n_sides=6)
    # Bright golden-oak leaf-thorn crown arch sweeping over the upper brow
    for sx in (-1.0, 1.0):
        branch = [(sx * 4.8, 17.6, 4.8), (sx * 8.4, 21.4, 1.6), (sx * 6.8, 25.4, -1.6)]
        sc.add_spline_tube(branch, [1.6, 1.45, 0.72], [1.35, 1.2, 0.6], M2, 5, n_rings=12, n_sides=8)
    sc.add_crystal_prism((0.0, 19.6, 5.6), (0.0, 0.92, 0.36), 5.4, 2.0, M3, 6, n_sides=4)
    sc.sculpt_ellipsoid((0.0, 13.4, 6.2), (4.4, 4.2, 1.7), M4, 7)
    for ex in (-2.5, 2.5):
        sc.sculpt_ellipsoid((ex, 13.8, 7.9), (1.65, 1.15, 1.3), M3, 8)


def _sculpt_venom_fang_cowl(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vibrant jade & toxic-lime Rogue viper-hood with curved twin fang-guards & glowing eyes."""
    sc.sculpt_ellipsoid((0.0, 13.5, 0.0), (8.5, 8.7, 8.5), M1, 1, relief=RELIEF_SCALES)
    sc.add_crystal_prism((0.0, 18.8, -2.0), (0.0, 0.84, -0.54), 10.4, 4.8, M1, 2, n_sides=6)
    # Bright toxic-lime dorsal hood ridge + twin serpent-fang cheek blades
    crest = [(0.0, 19.2, 5.2), (0.0, 23.0, 1.4), (0.0, 25.4, -3.4)]
    sc.add_spline_tube(crest, [1.55, 1.85, 1.15], [1.35, 1.6, 0.95], M2, 3, n_rings=12, n_sides=8)
    sc.sculpt_capsule((0.0, 5.8, 0.0), (0.0, 8.8, 0.0), 7.3, 8.1, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 13.4, 6.0), 5.8, 1.45, M2, 5, n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        fang = [(sx * 6.4, 15.8, 4.6), (sx * 8.6, 11.4, 6.2), (sx * 5.2, 7.2, 7.0)]
        sc.add_spline_tube(fang, [1.5, 1.35, 0.65], [1.25, 1.1, 0.55], M2, 6, n_rings=12, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 13.4, 6.1), (4.5, 4.2, 1.7), M4, 7)
    for ex in (-2.5, 2.5):
        sc.sculpt_ellipsoid((ex, 14.0, 7.9), (1.75, 1.15, 1.35), M3, 8)


def _sculpt_morbus_plague_mask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """High-contrast ivory-beaked Alchemist plague respirator helm with glowing green lenses."""
    # Main olive-armored dome + wide brimmed alchemist collar
    sc.sculpt_ellipsoid((0.0, 14.0, -0.4), (8.4, 8.4, 8.2), M2, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 18.8, -0.4), 9.4, 1.55, M2, 2, rot_mat=rot_x(86.0), n_seg=20, n_sides=6)
    sc.sculpt_capsule((0.0, 5.6, -0.4), (0.0, 8.8, -0.4), 7.4, 8.0, M4, 3, flat_caps=True)
    # Bright ivory-bone curved plague-doctor beak projecting forward-downward
    beak = [(0.0, 14.2, 6.2), (0.0, 12.2, 10.0), (0.0, 9.0, 12.2)]
    sc.add_spline_tube(beak, [3.6, 2.55, 1.1], [3.2, 2.2, 0.95], M1, 4, n_rings=14, n_sides=8, relief=RELIEF_BONE_VEIN)
    # Twin copper-rimmed glowing toxic-lime respirator lenses + cheek filter canisters
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 3.5, 15.2, 6.9), 2.75, 0.95, M4, 5, n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 3.5, 15.2, 7.5), (2.2, 2.2, 1.5), M3, 6)
        sc.sculpt_capsule((sx * 6.8, 10.6, 2.6), (sx * 8.6, 8.6, 4.6), 1.9, 1.7, M4, 7, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 8.9, 8.3, 4.9), (1.4, 1.4, 1.4), M3, 8)


def _sculpt_hive_brood_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Royal Honeycomb Summoner helm with swept beaded bee-antennae & hexagonal brood diadem."""
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (8.4, 8.5, 8.2), M1, 1, relief=RELIEF_CHITIN)
    sc.sculpt_capsule((0.0, 5.8, 0.0), (0.0, 8.8, 0.0), 7.2, 8.0, M4, 2, flat_caps=True)
    # Hexagonal royal honeycomb brow band & twin large glowing amber compound eye plates
    sc.add_ring_torus((0.0, 17.8, 0.0), 8.2, 1.35, M2, 3, rot_mat=rot_x(86.0), n_seg=6, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_faceted_gem((sx * 3.4, 13.6, 7.4), (2.7, 2.2, 1.7), M3, 4, n_sides=6)
        # Gracefully arched beaded royal queen-bee antennae sweeping forward-upward
        ant = [(sx * 3.4, 20.0, 2.6), (sx * 7.2, 24.4, 4.0), (sx * 10.4, 25.8, 2.0)]
        sc.add_spline_tube(ant, [1.55, 1.25, 0.85], [1.35, 1.1, 0.8], M2, 5, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 10.6, 25.8, 2.0), (1.75, 1.75, 1.75), M3, 6)
    sc.add_faceted_gem((0.0, 18.8, 6.8), (2.4, 2.8, 1.7), M3, 7, n_sides=6)


# ==============================================================================
# BESPOKE 3D PIXEL-PBR WEARABLE ACCESSORY & TIER-3 WING/JETPACK SCULPTORS
# ==============================================================================

def _sculpt_biomech_symbiont_emblem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hexagonal emerald bio-chitin clasp wrapped in brass hydraulic vines & triple root fangs."""
    sc.add_beveled_box((0.0, 21.8, -0.3), (11.2, 3.0, 3.8), 0.7, M2, 1)
    # Hexagonal armored bio-chitin medallion housing
    sc.add_faceted_gem((0.0, 12.6, -0.4), (7.6, 7.8, 3.4), M1, 2, n_sides=6)
    sc.add_ring_torus((0.0, 12.6, 0.9), 6.6, 1.45, M2, 3, n_seg=18, n_sides=6, relief=RELIEF_CHITIN)
    # Twin spiraling bio-mechanical vine pistons flanking left & right
    for sx in (-1.0, 1.0):
        vine = [(sx * 6.0, 7.8, -0.2), (sx * 10.6, 12.8, 0.6), (sx * 9.0, 19.6, 0.8)]
        sc.add_spline_tube(vine, [1.85, 2.2, 1.2], [1.45, 1.7, 0.95], M1, 4, n_rings=14, n_sides=8, relief=RELIEF_CHITIN)
        sc.sculpt_ellipsoid((sx * 9.2, 20.2, 0.8), (1.65, 1.65, 1.65), M3, 5)
    # Glowing emerald symbiosis heart + triple downward root-talon fangs
    sc.add_faceted_gem((0.0, 12.6, 2.7), (4.2, 4.6, 2.6), M3, 6, n_sides=6)
    sc.add_crystal_prism((0.0, 5.4, 0.4), (0.0, -1.0, 0.0), 4.0, 2.0, M2, 7, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 4.4, 6.8, 0.2), (sx * 0.22, -0.97, 0.0), 3.4, 1.35, M4, 8, n_sides=4)


def _sculpt_plague_compound_visor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Insectoid compound-eye bio-visor with asymmetrical triple hex lenses & breather hose."""
    # Curved wrap-around verdigris armored brow band
    brow = [(-10.4, 12.6, -3.0), (-6.6, 18.8, 1.0), (0.0, 20.2, 2.4), (7.2, 18.4, 0.8), (10.2, 12.4, -3.0)]
    sc.add_spline_tube(brow, [1.65, 2.05, 2.25, 1.95, 1.55], [1.4, 1.75, 1.9, 1.65, 1.35], M1, 1, n_rings=18, n_sides=8, relief=RELIEF_CHITIN)
    # Large primary hexagonal bio-optic on -X
    sc.add_ring_torus((-3.8, 13.0, 2.5), 5.8, 1.65, M2, 2, n_seg=18, n_sides=6)
    sc.add_faceted_gem((-3.8, 13.0, 3.2), (4.6, 4.6, 2.4), M3, 3, n_sides=6)
    # Cluster of twin smaller stacked compound lenses on +X
    for iy, (lx, ly, lr) in enumerate([(4.6, 15.0, 3.0), (5.8, 9.8, 2.4)]):
        sc.add_ring_torus((lx, ly, 2.6), lr, 0.95, M2, 4 + iy, n_seg=14, n_sides=6)
        sc.add_faceted_gem((lx, ly, 3.4), (lr * 0.78, lr * 0.78, 1.6), M3, 6 + iy, n_sides=6)
    # Curved corrugated brass respirator filter hose draping along lower -X cheek
    hose = [(-8.6, 10.6, -0.8), (-9.2, 6.2, 1.4), (-3.8, 4.4, 2.8), (1.6, 5.0, 2.6)]
    sc.add_spline_tube(hose, [1.6, 1.75, 1.75, 1.9], [1.4, 1.55, 1.55, 1.65], M4, 8, n_rings=14, n_sides=8)
    sc.sculpt_ellipsoid((2.2, 5.0, 2.6), (2.2, 2.0, 2.0), M2, 9)


def _sculpt_spore_overdrive_belt(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amethyst bio-exo utility belt with twin luminous mushroom-cap pressure pods & turbine core."""
    # Curved reinforced violet-jade belt strap plate
    sc.add_beveled_box((0.0, 11.4, -1.4), (19.0, 7.6, 3.8), 1.0, M4, 1, relief=RELIEF_CHITIN)
    # Twin overhanging bioluminescent mushroom-cap pressure pods on left & right hips
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 7.8, 9.6, 0.4), (sx * 8.4, 16.4, 0.8), 2.1, 1.85, M2, 2, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 8.4, 18.2, 0.8), (4.4, 2.8, 4.0), M1, 3, relief=RELIEF_GEL_CAUSTIC)
        sc.sculpt_ellipsoid((sx * 8.4, 16.8, 2.6), (2.0, 1.4, 1.6), M3, 4)
    # Central bio-spore turbine clasp with double tilted jade containment rings & bright core
    sc.add_ring_torus((0.0, 12.0, 1.4), 6.2, 1.4, M2, 5, rot_mat=rot_x(24.0) @ rot_y(16.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 12.0, 1.4), 4.6, 1.05, M1, 6, rot_mat=rot_x(-26.0) @ rot_y(-18.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.0, 2.8), (3.8, 4.2, 2.6), M3, 7, n_sides=8)


def _sculpt_worldtree_bio_jetpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Flagship Worldtree Dragon Mech Jetpack: twin gilded bark turbines + emerald wings."""
    # Central armored Worldtree reactor spine & glowing heartwood gem
    sc.add_beveled_box((0.0, 14.4, 0.0), (8.0, 11.8, 5.4), 1.3, M4, 1, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 15.0, 3.0), 3.6, 0.95, M1, 2, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 15.0, 3.6), (2.7, 3.4, 1.8), M3, 3, n_sides=6)
    # Twin sculpted gilded dragon-thruster cylinders with flared emerald stabilizer wings
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.8, 8.6, -0.4), (sx * 5.8, 21.8, -0.4), 3.1, 2.8, M1, 4, flat_caps=True, relief=RELIEF_SCALES)
        for ry in (11.2, 15.4, 19.6):
            sc.add_ring_torus((sx * 5.8, ry, -0.4), 3.4, 0.82, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        # Twin tiered upward-swept emerald leaf-blade jetpack winglets
        w_up = [(sx * 6.8, 17.6, -0.6), (sx * 11.6, 22.8, -1.2), (sx * 13.8, 25.4, -1.4)]
        sc.add_spline_tube(w_up, [2.1, 1.8, 0.9], [1.2, 1.0, 0.55], M2, 6, n_rings=12, n_sides=8, relief=RELIEF_FEATHER_BARBS)
        w_lo = [(sx * 7.0, 13.8, -0.6), (sx * 11.4, 16.4, -1.0), (sx * 13.0, 18.2, -1.2)]
        sc.add_spline_tube(w_lo, [1.7, 1.45, 0.75], [1.0, 0.85, 0.5], M1, 7, n_rings=10, n_sides=8)
        # Dual incandescent golden-sap plasma exhaust plumes
        sc.add_crystal_prism((sx * 5.8, 7.8, -0.4), (0.0, -1.0, 0.0), 6.2, 2.6, M3, 8, n_sides=6)
        sc.add_crystal_prism((sx * 3.0, 8.8, -0.2), (sx * 0.22, -0.97, 0.0), 4.2, 1.45, M3, 9, n_sides=4)


def _sculpt_botanical_lens_monocle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Leaf-rimmed botanical brass optical lens with twin swept fern wings & hanging dew crystal."""
    # Central scalloped botanical gold bezel + glowing emerald reticle glass
    sc.add_ring_torus((0.0, 14.8, 0.0), 7.2, 1.75, M2, 1, n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 14.8, 1.1), 5.6, 0.85, M1, 2, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 1.0), (5.2, 5.2, 2.2), M3, 3, n_sides=8)
    # Twin curving fern-frond leaf crests sweeping outward-upward from left & right rim
    for sx in (-1.0, 1.0):
        leaf = [(sx * 6.8, 14.4, 0.0), (sx * 11.2, 18.2, 0.4), (sx * 9.8, 23.8, 0.6)]
        sc.add_spline_tube(leaf, [1.85, 2.1, 0.9], [1.2, 1.35, 0.6], M1, 4, n_rings=14, n_sides=8, relief=RELIEF_BARK)
    # Sculpted oak-wood top calyx finial + hanging golden chain & luminous dew-drop crystal
    sc.add_beveled_box((0.0, 22.8, 0.0), (4.8, 3.0, 3.2), 0.7, M4, 5)
    chain = [(5.6, 9.8, 0.0), (7.6, 6.2, 0.2), (3.4, 3.8, 0.4)]
    sc.add_spline_tube(chain, [1.05, 0.95, 0.95], [0.95, 0.85, 0.85], M2, 6, n_rings=10, n_sides=6)
    sc.add_crystal_prism((2.6, 4.4, 0.4), (-0.45, -0.89, 0.0), 4.0, 1.8, M3, 7, n_sides=6)


def _sculpt_sap_capacitor_harness(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin heartwood-banded golden sap accumulator canisters linked by braided root arch."""
    # Braided root-arch shoulder yoke + top mounting ring
    arch = [(-6.2, 17.8, 0.0), (-3.8, 21.8, 0.0), (0.0, 22.8, 0.0), (3.8, 21.8, 0.0), (6.2, 17.8, 0.0)]
    sc.add_spline_tube(arch, [1.75, 1.9, 2.1, 1.9, 1.75], [1.5, 1.65, 1.8, 1.65, 1.5], M1, 1, n_rings=16, n_sides=8, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 24.4, 0.0), 2.25, 0.85, M2, 2, n_seg=14, n_sides=6)
    # Twin diagonal-canted translucent amber sap vials banded in emerald living-wood hoops
    for idx, sx in enumerate((-5.8, 5.8)):
        sc.sculpt_capsule((sx * 0.92, 6.6, 0.0), (sx * 1.06, 17.6, 0.0), 3.25, 3.05, M3, 3 + idx, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        for ry in (7.4, 12.2, 17.0):
            sc.add_ring_torus((sx, ry, 0.0), 3.7, 0.9, M4, 5, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    # Lower carved oak manifold bar + central glowing sap-gauge heart & drip spire
    sc.add_beveled_box((0.0, 5.2, 0.0), (15.6, 3.6, 5.8), 0.85, M1, 6, relief=RELIEF_WOOD_PLANKS)
    sc.add_ring_torus((0.0, 12.2, 1.4), 3.6, 1.0, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.2, 2.3), (2.9, 3.4, 2.0), M3, 8, n_sides=6)
    sc.add_crystal_prism((0.0, 4.4, 0.0), (0.0, -1.0, 0.0), 3.4, 1.9, M2, 9, n_sides=6)


def _sculpt_chitin_drill_gauntlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Beetle-chitin power gauntlet with curved amber mandible-pincers & spiral emerald bore horn."""
    # Flared emerald-chitin forearm vambrace with amber articulation rings
    sc.sculpt_capsule((-1.8, 4.0, 0.0), (-0.6, 12.2, 0.0), 5.4, 4.8, M1, 1, flat_caps=True, relief=RELIEF_CHITIN)
    sc.add_ring_torus((-1.6, 5.4, 0.0), 5.7, 1.15, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-0.8, 11.8, 0.0), 5.2, 1.05, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Heavy chitinous armored fist housing + side thumb plate
    sc.add_beveled_box((0.2, 15.8, 0.4), (10.0, 6.6, 6.4), 1.3, M1, 4, rot_mat=rot_z(-6.0), relief=RELIEF_CHITIN)
    sc.sculpt_capsule((-4.8, 13.8, 1.8), (-7.8, 18.0, 2.2), 2.2, 1.7, M4, 5)
    # Twin fierce curved honey-amber beetle mandible pincers flanking central glowing bore-drill horn!
    for sx in (-1.0, 1.0):
        pinc = [(sx * 3.8, 18.6, 0.6), (sx * 6.8, 22.4, 0.8), (sx * 4.2, 25.4, 0.8)]
        sc.add_spline_tube(pinc, [1.85, 1.5, 0.72], [1.55, 1.25, 0.6], M2, 6, n_rings=12, n_sides=8)
    sc.add_crystal_prism((0.4, 18.8, 0.6), (0.04, 0.99, 0.04), 7.2, 2.5, M3, 7, n_sides=6)
    sc.add_faceted_gem((-1.0, 8.8, 4.6), (2.6, 3.2, 1.7), M3, 8, n_sides=6)


def _sculpt_root_climber_spurs(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twisted hardwood-and-emerald ankle climbing stirrup with vine strap & triple root talons."""
    # Curved mahogany-root U-stirrup frame
    clamp = [(-9.2, 19.2, -1.2), (-8.4, 12.4, 0.6), (0.0, 10.6, 1.6), (8.4, 12.4, 0.6), (9.2, 19.2, -1.2)]
    sc.add_spline_tube(clamp, [2.15, 2.5, 2.75, 2.5, 2.15], [1.8, 2.05, 2.25, 2.05, 1.8], M1, 1, n_rings=18, n_sides=8, relief=RELIEF_BARK)
    # Braided upper emerald vine cross-bar & bronze clasp blocks
    sc.sculpt_capsule((-8.8, 18.8, -0.6), (8.8, 18.8, -0.6), 1.6, 1.6, M2, 2, relief=RELIEF_CHITIN)
    for sx in (-8.8, 8.8):
        sc.add_beveled_box((sx, 19.2, -0.5), (3.4, 3.8, 3.4), 0.65, M4, 3)
    # Triple sweeping downward curved root-climbing claws
    sc.add_crystal_prism((-5.8, 10.2, 1.0), (-0.28, -0.95, 0.12), 7.6, 2.0, M2, 4, n_sides=4)
    sc.add_crystal_prism((5.8, 10.2, 1.0), (0.28, -0.95, 0.12), 7.6, 2.0, M2, 5, n_sides=4)
    sc.add_crystal_prism((0.0, 9.6, 1.4), (0.0, -0.98, 0.15), 8.6, 2.4, M3, 6, n_sides=6)
    # Central luminous emerald sap-gyro stabilizer ring
    sc.add_ring_torus((0.0, 15.2, 1.4), 4.1, 1.1, M4, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 15.2, 2.4), (2.9, 2.9, 1.9), M3, 8, n_sides=6)


def _sculpt_spore_impulse_boot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amethyst bio-spring thruster boot with glowing pneumatic spore-sac heel & fern winglets."""
    # Curved amethyst exoskeleton boot shaft + jade armored footplate & thick spring sole
    sc.sculpt_capsule((1.2, 6.4, 0.0), (0.6, 21.4, 0.0), 3.9, 4.3, M1, 1, flat_caps=True, relief=RELIEF_CHITIN)
    sc.sculpt_ellipsoid((4.6, 6.0, 0.0), (7.5, 3.7, 4.5), M1, 2, relief=RELIEF_CHITIN)
    sc.add_beveled_box((4.4, 3.6, 0.0), (13.4, 2.5, 7.4), 0.7, M4, 3)
    # Bright calyx-green scalloped mushroom-frill top cuff + glowing pneumatic heel spore-sac!
    sc.add_ring_torus((0.6, 20.6, 0.0), 4.9, 1.35, M2, 4, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-4.6, 9.0, 0.0), (3.8, 3.4, 3.6), M3, 5, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((-4.6, 9.0, 0.0), 4.1, 0.85, M2, 6, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Twin upward-swept fern jump-fins flaring backward-upward from rear ankle
    for fi, (y0, x1, y1) in enumerate([(15.4, -8.8, 22.8), (12.2, -9.2, 16.8)]):
        wing = [(-3.0, y0, 0.0), (-6.2, (y0 + y1) * 0.5 + 1.0, 0.0), (x1, y1, 0.0)]
        sc.add_spline_tube(wing, [1.75, 1.5, 0.7], [1.1, 0.95, 0.5], M2 if fi == 0 else M3, 7 + fi, n_rings=12, n_sides=8)


def _sculpt_mycelium_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stepped bracket-fungus shoulder mantle rimmed in ivory ridges with glowing spore-gill core."""
    # Three cascading stepped semicircular shelf-fungus shoulder armor tiers!
    sc.sculpt_ellipsoid((0.0, 17.8, -0.4), (9.6, 3.8, 7.6), M1, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 16.4, -0.2), 9.4, 1.25, M2, 2, rot_mat=rot_x(84.0), n_seg=20, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 12.4, 0.4), (8.6, 3.6, 7.0), M4, 3, relief=RELIEF_CHITIN)
    sc.add_ring_torus((0.0, 11.0, 0.6), 8.4, 1.15, M2, 4, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 6.8, 1.0), (7.0, 3.2, 5.8), M1, 5, relief=RELIEF_GEL_CAUSTIC)
    # Glowing mycelium filter core crystal nestled on the middle shelf + twin dorsal spore vents
    sc.add_ring_torus((0.0, 12.8, 6.4), 3.8, 1.05, M2, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 7.3), (2.9, 2.9, 1.8), M3, 7, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.0, 20.6, -1.0), (sx * 5.6, 24.4, -1.4), 1.6, 1.2, M2, 8, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 5.8, 25.0, -1.4), (1.8, 1.35, 1.8), M3, 9)


def _sculpt_venom_leech_vambrace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Serpent-scaled bio-vambrace coiled by glowing venom conduits & a curved viper siphon fang."""
    # Tapered scaled verdigris forearm cuff
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 21.4, 0.0), 6.0, 4.9, M1, 1, flat_caps=True, relief=RELIEF_SCALES)
    for ry, rr in ((6.0, 6.2), (19.6, 5.2)):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.15, M4, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Coiled helical toxic-lime venom conduit tubing wrapping around the bracer
    coil = [
        (-5.6, 7.2, 2.0), (0.0, 9.6, 6.0), (5.6, 12.2, 2.0),
        (0.0, 15.0, -5.6), (-5.4, 17.6, 1.8), (0.0, 19.6, 5.4),
    ]
    sc.add_spline_tube(coil, [1.45] * 6, [1.35] * 6, M2, 3, n_rings=24, n_sides=8)
    # Twin hooked serrated dorsal fang blades + central luminous toxic siphon crystal
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 5.4, 13.0, 0.0), (sx * 0.84, 0.54, 0.0), 5.6, 1.85, M2, 4, n_sides=4)
    sc.add_faceted_gem((0.0, 13.0, 5.8), (2.9, 5.0, 2.0), M3, 5, n_sides=6)


def _sculpt_bioservo_coil_ring(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Double-helix braided emerald-and-gold signet band cradling a floating lime bio-orb."""
    # Twin intertwined angled ring hoops forming a living helix band
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.4, 1.85, M1, 1, rot_mat=rot_x(28.0) @ rot_y(16.0), n_seg=22, n_sides=8, relief=RELIEF_CHITIN)
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.0, 1.45, M2, 2, rot_mat=rot_x(18.0) @ rot_y(-22.0), n_seg=22, n_sides=6)
    # Twin curved brass caliper prongs rising from top of band to cradle floating core orb
    for sx in (-1.0, 1.0):
        prong = [(sx * 3.8, 17.2, 1.4), (sx * 6.4, 21.4, 2.0), (sx * 3.6, 25.2, 2.4)]
        sc.add_spline_tube(prong, [1.55, 1.35, 0.78], [1.35, 1.15, 0.7], M2, 3, n_rings=12, n_sides=8)
    # Floating luminous bio-servo core orb suspended cleanly in the caliper cradle
    sc.add_faceted_gem((0.0, 21.4, 2.4), (3.8, 4.0, 3.4), M3, 4, n_sides=8)
    sc.add_ring_torus((0.0, 21.4, 2.4), 4.6, 0.75, M4, 5, rot_mat=rot_x(68.0), n_seg=16, n_sides=6)


def _sculpt_chitin_mandible_crest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stag-beetle pincer war-medallion with giant curved amber mandibles & emerald carapace boss."""
    # Heavy rounded emerald beetle-carapace medallion boss with lower spine plate
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.8, 7.0, 3.8), M1, 1, relief=RELIEF_CHITIN)
    sc.add_ring_torus((0.0, 10.6, 1.2), 7.2, 1.4, M4, 2, n_seg=18, n_sides=6)
    sc.add_crystal_prism((0.0, 4.4, 0.4), (0.0, -1.0, 0.0), 3.4, 2.2, M4, 3, n_sides=4)
    # Giant curved stag-beetle amber mandible pincers arching boldly overhead!
    for sx in (-1.0, 1.0):
        mand = [
            (sx * 4.4, 15.6, 0.6),
            (sx * 9.8, 19.2, 1.0),
            (sx * 9.4, 24.4, 1.2),
            (sx * 4.6, 26.2, 1.2),
        ]
        sc.add_spline_tube(mand, [2.35, 2.15, 1.55, 0.75], [1.9, 1.75, 1.25, 0.65], M2, 4, n_rings=16, n_sides=8)
        # Inner serrated beetle tooth spur
        sc.add_crystal_prism((sx * 8.4, 21.6, 1.0), (-sx * 0.88, -0.45, 0.0), 3.4, 1.25, M2, 5, n_sides=4)
    # Central glowing bio-fury emerald core gem
    sc.add_faceted_gem((0.0, 10.8, 3.6), (3.8, 4.2, 2.3), M3, 6, n_sides=6)


def _sculpt_thornwood_sniper_sight(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heartwood-and-gold hunter's sight wrapped in spiraling thorn vines & leaf-vane fins."""
    # Tapered heartwood optical barrel angling 3/4 forward-right
    sc.sculpt_capsule((-9.8, 10.4, -2.2), (-5.2, 11.6, -1.2), 2.3, 2.6, M4, 1, flat_caps=True, relief=RELIEF_BARK)
    sc.sculpt_capsule((-5.2, 11.6, -1.2), (3.4, 14.2, 1.4), 2.8, 3.7, M1, 2, flat_caps=True, relief=RELIEF_BARK)
    sc.sculpt_capsule((2.8, 14.0, 1.2), (8.4, 15.6, 2.8), 3.8, 5.2, M2, 3, flat_caps=True)
    sc.add_ring_torus((8.4, 15.6, 2.8), 5.3, 1.05, M2, 4, rot_mat=rot_y(66.0) @ rot_x(-14.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((9.2, 15.8, 3.8), (3.9, 4.3, 3.6), M3, 5)
    # Spiraling thorny vine coil hugging the barrel + twin sharp leaf-vane stabilizer crests
    vine = [(-6.0, 13.8, -0.4), (-2.0, 10.0, 2.8), (1.8, 16.8, 2.4), (5.2, 11.4, 3.8)]
    sc.add_spline_tube(vine, [1.2, 1.25, 1.25, 1.1], [1.1, 1.15, 1.15, 1.0], M1, 6, n_rings=16, n_sides=6)
    for fi, (x0, y0, x1, y1) in enumerate([(1.4, 17.4, -5.6, 24.4), (4.8, 18.2, -0.2, 23.4)]):
        vane = [(x0, y0, 0.4), ((x0 + x1) * 0.5, (y0 + y1) * 0.5 + 1.8, 0.0), (x1, y1, -0.8)]
        sc.add_spline_tube(vane, [1.9, 1.8, 0.65], [1.1, 0.95, 0.45], M1 if fi == 0 else M2, 7 + fi, n_rings=12, n_sides=8)
    # Underside brass mount clamps
    for mx, my, mz in ((-3.8, 8.6, -0.6), (1.8, 10.2, 0.8)):
        sc.add_beveled_box((mx, my, mz), (2.6, 3.6, 3.8), 0.6, M4, 9)


def _sculpt_spore_lotus_ring(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blooming amethyst lotus-mushroom crown ring cradling a glowing violet crystal spore-spire."""
    rm = rot_x(26.0) @ rot_y(-16.0)
    sc.add_ring_torus((0.0, 9.6, -0.4), 7.2, 2.25, M2, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_BROCADE)
    # Four splayed blooming amethyst lotus petals fanning out from the upper bezel
    for sx in (-1.0, 1.0):
        p_out = [(sx * 2.2, 16.6, 1.6), (sx * 6.8, 18.4, 2.0), (sx * 9.8, 21.6, 2.2)]
        sc.add_spline_tube(p_out, [2.0, 2.4, 0.95], [1.4, 1.6, 0.7], M1, 2, n_rings=12, n_sides=8)
        p_in = [(sx * 1.6, 17.6, 2.0), (sx * 4.4, 21.8, 2.4), (sx * 5.2, 25.0, 2.4)]
        sc.add_spline_tube(p_in, [1.7, 1.9, 0.8], [1.2, 1.3, 0.6], M4, 3, n_rings=12, n_sides=8)
    # Radiant vertical faceted violet spore crystal spire rising from center of lotus
    sc.add_crystal_prism((0.0, 17.6, 2.6), (0.0, 0.96, 0.24), 8.2, 3.4, M3, 4, n_sides=6)
    sc.add_faceted_gem((0.0, 17.2, 4.0), (3.1, 3.4, 2.0), M3, 5, n_sides=8)


def _sculpt_hive_queen_brooch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Royal honeycomb triptych clasp with three hexagonal brood cells, emerald bee wings & drops."""
    # Sweeping sculpted translucent emerald bee-wing mantle pins arching out left & right
    for sx in (-1.0, 1.0):
        w_top = [(sx * 4.6, 16.0, 0.2), (sx * 10.6, 20.6, -0.6), (sx * 11.4, 16.4, -0.8), (sx * 6.2, 14.0, 0.0)]
        sc.add_spline_tube(w_top, [1.9, 2.35, 1.85, 1.3], [1.1, 1.25, 1.0, 0.8], M2, 1, n_rings=14, n_sides=8, relief=RELIEF_CHITIN)
    # Triple clustered hexagonal golden honeycomb cells (1 top center + 2 lower flanking)
    for idx, (hx, hy, hr) in enumerate([(0.0, 18.2, 4.2), (-3.8, 12.6, 3.8), (3.8, 12.6, 3.8)]):
        sc.add_ring_torus((hx, hy, 1.2), hr, 1.15, M1, 2 + idx, n_seg=6, n_sides=6)
        sc.add_faceted_gem((hx, hy, 2.2), (hr * 0.72, hr * 0.72, 1.8), M3, 5 + idx, n_sides=6)
    # Triple hanging faceted honey-amber crystal teardrops below
    sc.add_crystal_prism((0.0, 9.6, 1.0), (0.0, -1.0, 0.0), 6.8, 2.0, M3, 8, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 4.4, 9.2, 0.8), (sx * 0.12, -0.99, 0.0), 5.6, 1.5, M1, 9, n_sides=6)


def _sculpt_venom_fang_pocketwatch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horned viper-jaw assassin chronometer with curved jade fang guards & glowing toxic dial."""
    # Upper suspension chain ring & winding crown stem
    sc.add_ring_torus((0.0, 23.0, 0.0), 2.5, 0.88, M2, 1, n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 21.0, 0.0), 1.8, 1.5, M4, 2, flat_caps=True)
    # Sculpted octagonal jade watch case + glowing lime face + bold assassin hands
    sc.sculpt_ellipsoid((0.0, 12.2, 0.0), (7.8, 7.8, 3.4), M1, 3, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 12.2, 1.4), 6.8, 1.2, M2, 4, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 12.2, 2.2), (5.6, 5.6, 1.5), M4, 5)
    sc.sculpt_capsule((0.0, 12.2, 3.6), (0.0, 16.8, 3.6), 0.95, 0.7, M3, 6)
    sc.sculpt_capsule((0.0, 12.2, 3.6), (3.8, 10.6, 3.6), 0.95, 0.7, M3, 7)
    sc.sculpt_ellipsoid((0.0, 12.2, 3.8), (1.7, 1.7, 1.3), M3, 8)
    # Twin curved venomous viper-fang guards hugging lower flanks & crossing into fangs
    for sx in (-1.0, 1.0):
        fang = [(sx * 7.6, 15.2, 0.8), (sx * 10.0, 10.6, 1.4), (sx * 6.8, 4.6, 1.8), (sx * 3.0, 3.0, 2.0)]
        sc.add_spline_tube(fang, [1.85, 1.9, 1.4, 0.65], [1.45, 1.5, 1.1, 0.55], M2, 9, n_rings=14, n_sides=8)


def _sculpt_forest_lyre_collar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blossom-pink & spring-leaf Bard collar with twin vine-lyre scrolls & triple crystal chimes."""
    # Sweeping petal-carved crescent collar torc
    torc = [(-9.4, 20.2, -1.0), (-7.0, 14.0, 0.6), (0.0, 11.6, 1.6), (7.0, 14.0, 0.6), (9.4, 20.2, -1.0)]
    sc.add_spline_tube(torc, [1.55, 2.2, 2.6, 2.2, 1.55], [1.3, 1.85, 2.15, 1.85, 1.3], M1, 1, n_rings=20, n_sides=8, relief=RELIEF_HARLEQUIN)
    # Twin blossoming sakura-and-leaf scroll finials at upper tips
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 9.2, 21.4, -1.0), 2.35, 0.9, M2, 2, n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 9.2, 21.4, 0.2), (1.7, 1.7, 1.3), M3, 3)
    # Central blooming blossom gem with leaf calyx collar
    sc.add_ring_torus((0.0, 12.8, 2.6), 3.6, 0.95, M2, 4, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 3.4), (3.0, 3.4, 2.1), M3, 5, n_sides=8)
    # Triple hanging tapered crystal dew-drop wind chimes
    for idx, (bx, by, blen) in enumerate([(-5.2, 11.6, 6.2), (0.0, 9.8, 7.6), (5.2, 11.6, 6.2)]):
        sc.sculpt_capsule((bx, by, 0.8), (bx, by - 1.8, 0.8), 1.3, 1.6, M2, 6 + idx, flat_caps=True)
        sc.add_crystal_prism((bx, by - 1.6, 0.8), (0.0, -1.0, 0.0), blen, 1.75 if idx == 1 else 1.45, M3, 9 + idx, n_sides=6)


def _sculpt_morbus_distiller_sash(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Plague-Alchemist waist bandolier with triple copper-caged acid phials & condenser coil."""
    # Diagonal bandolier belt harness bar + central brass-ivory pressure valve clasp
    sc.add_beveled_box((0.0, 13.0, -1.2), (19.6, 7.2, 3.6), 0.95, M1, 1, rot_mat=rot_z(-14.0), relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 22.4, 0.0), 2.8, 0.95, M2, 2, n_seg=14, n_sides=6)
    # Triple angled glowing toxic-lime acid phials strapped across the sash
    for idx, (px, py) in enumerate([(-6.4, 14.6), (0.0, 12.8), (6.4, 11.0)]):
        sc.sculpt_capsule((px, py - 4.6, 1.4), (px, py + 4.4, 1.4), 2.35, 2.1, M3, 3 + idx, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        sc.add_ring_torus((px, py - 2.2, 1.4), 2.65, 0.72, M2, 6, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((px, py + 2.2, 1.4), 2.65, 0.72, M2, 6, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
        sc.sculpt_capsule((px, py + 4.2, 1.4), (px, py + 6.2, 1.4), 1.45, 1.6, M4, 7, flat_caps=True)
    # Lower curved copper distillation siphon loop connecting the three phials
    loop = [(-6.4, 8.8, 1.4), (-2.2, 5.4, 1.8), (2.4, 4.8, 1.8), (6.4, 6.2, 1.4)]
    sc.add_spline_tube(loop, [1.25, 1.4, 1.4, 1.25], [1.15, 1.25, 1.25, 1.15], M2, 8, n_rings=14, n_sides=8)


def _sculpt_blight_reaper_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twisted root-bone Reaper signet with twin thorny scythe-crescents & spectral blight gem."""
    rm = rot_x(24.0) @ rot_y(14.0)
    sc.add_ring_torus((0.0, 10.2, -0.4), 7.0, 2.25, M1, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    # Twin sweeping violet thorn-scythe crescents framing the ivory bone bezel
    for sx in (-1.0, 1.0):
        scy = [(sx * 3.8, 16.0, 0.8), (sx * 10.0, 20.0, 1.2), (sx * 10.6, 13.6, 0.6), (sx * 7.6, 9.2, 0.4)]
        sc.add_spline_tube(scy, [1.85, 2.15, 1.5, 0.72], [1.3, 1.45, 1.0, 0.55], M2, 2, n_rings=14, n_sides=8)
    # Sculpted bleached bone crest + glowing spectral cyan-teal diamond soul stone + thorn spire
    sc.add_beveled_box((0.0, 17.6, 1.8), (7.4, 6.0, 4.6), 1.2, M4, 3, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem((0.0, 18.2, 3.8), (3.8, 4.5, 2.6), M3, 4, n_sides=6)
    sc.add_crystal_prism((0.0, 21.2, 1.8), (0.0, 1.0, 0.0), 4.2, 1.8, M1, 5, n_sides=4)


def _sculpt_worldtree_amber_pendulum(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Chronomancer twin tree-ring brass astrolabe arcs suspending a timeless amber sap drop."""
    sc.add_ring_torus((0.0, 24.4, 0.0), 2.35, 0.88, M2, 1, n_seg=14, n_sides=6)
    # Outer gilded celestial ring + inner tilted chrono-teal tree-ring gimbal
    sc.add_ring_torus((0.0, 13.4, 0.0), 9.4, 1.4, M2, 2, rot_mat=rot_x(20.0) @ rot_y(16.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 13.4, 0.0), 7.4, 1.15, M1, 3, rot_mat=rot_x(-28.0) @ rot_y(-24.0), n_seg=20, n_sides=6)
    # Twin emerald crescent leaf brackets clasping the outer ring flanks
    for sx in (-1.0, 1.0):
        leaf = [(sx * 8.6, 17.4, 0.4), (sx * 11.4, 13.4, 0.8), (sx * 8.6, 9.4, 0.4)]
        sc.add_spline_tube(leaf, [1.4, 1.85, 1.4], [1.1, 1.4, 1.1], M4, 4, n_rings=12, n_sides=8)
    # Central suspended faceted double-ended timeless amber sap pendulum crystal
    sc.add_crystal_prism((0.0, 13.4, 0.6), (0.0, 1.0, 0.0), 6.2, 3.6, M3, 5, n_sides=6)
    sc.add_crystal_prism((0.0, 13.4, 0.6), (0.0, -1.0, 0.0), 7.8, 3.6, M3, 6, n_sides=6)
    sc.add_ring_torus((0.0, 13.4, 0.6), 4.0, 0.85, M2, 7, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)


def _sculpt_thorn_stride_boot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Leaf-winged emerald ranger sprint boot with bronze ankle spurs & glowing heel leaf-blade."""
    # Sleek tapered forest-leaf greave boot + armored bronze toe prow
    sc.sculpt_capsule((1.0, 6.2, 0.0), (0.2, 21.2, 0.0), 3.8, 4.2, M1, 1, flat_caps=True, relief=RELIEF_BARK)
    sc.sculpt_ellipsoid((4.6, 5.8, 0.0), (7.6, 3.6, 4.4), M1, 2, relief=RELIEF_BARK)
    sc.add_beveled_box((4.4, 3.6, 0.0), (13.6, 2.3, 7.2), 0.65, M4, 3)
    # Sculpted upward-pointing leaf-tip cuff + bronze front shin thorn-guard
    sc.add_ring_torus((0.2, 20.4, 0.0), 4.6, 1.2, M2, 4, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((3.6, 14.0, 0.0), (0.18, 0.98, 0.0), 7.8, 2.1, M2, 5, n_sides=4)
    # Sweeping radiant lime-emerald wing-leaf heel blade + bronze ankle spur
    wing = [(-3.0, 10.0, 0.0), (-7.8, 15.2, 0.0), (-10.4, 21.8, 0.0)]
    sc.add_spline_tube(wing, [2.1, 2.0, 0.85], [1.25, 1.15, 0.55], M3, 6, n_rings=14, n_sides=8, relief=RELIEF_FEATHER_BARBS)
    sc.add_crystal_prism((-3.4, 6.8, 0.0), (-0.94, -0.32, 0.0), 5.6, 1.55, M2, 7, n_sides=4)


def _sculpt_bark_thorn_bulwark(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Organic oval heartwood tower-buckler ringed with 8 emerald thorns & glowing sap heart knot."""
    # Thick sculpted oval mahogany bark shield body + warm oak inner ring
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (8.4, 10.6, 3.4), M1, 1, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 13.4, 0.8), 8.2, 1.45, M4, 2, n_seg=22, n_sides=8, relief=RELIEF_WOOD_PLANKS)
    # Eight sharp outward-radiating emerald living thorns around the entire shield rim!
    for ti in range(8):
        ang = ti * math.tau / 8.0 + 0.39
        cx, cy = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism(
            (cx * 7.6, 13.4 + cy * 9.4, 0.4),
            (cx, cy, 0.12),
            4.2, 1.65, M2, 3 + (ti % 2), n_sides=4,
        )
    # Glowing golden-amber heartwood sap gem embedded in knotted center boss
    sc.add_ring_torus((0.0, 13.4, 2.4), 4.2, 1.05, M2, 5, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 3.2), (3.2, 4.0, 2.1), M3, 6, n_sides=6)


def _sculpt_heartwood_mana_chalice(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Elven carved-birch & emerald sap-chalice talisman cradled in arching golden branches."""
    # Stepped carved birch-wood chalice base, slender stem & wide fluted emerald goblet cup
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 5.4, 0.0), 5.4, 3.8, M1, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 11.2, 0.0), 2.2, 1.85, M4, 2)
    sc.add_ring_torus((0.0, 8.2, 0.0), 3.0, 0.9, M2, 3, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 11.0, 0.0), (0.0, 18.2, 0.0), 3.6, 6.6, M1, 4, flat_caps=True, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 18.0, 0.0), 6.8, 1.2, M4, 5, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Twin graceful arching emerald branch handles sweeping around the chalice bowl
    for sx in (-1.0, 1.0):
        arm = [(sx * 3.0, 8.2, 0.0), (sx * 9.0, 12.6, 0.4), (sx * 8.4, 19.6, 0.4), (sx * 5.8, 22.6, 0.2)]
        sc.add_spline_tube(arm, [1.35, 1.6, 1.4, 0.8], [1.15, 1.35, 1.15, 0.65], M2, 6, n_rings=14, n_sides=8)
    # Floating luminous iridescent violet mana drop levitating above the chalice rim
    sc.add_crystal_prism((0.0, 20.0, 0.0), (0.0, 1.0, 0.0), 5.8, 3.1, M3, 7, n_sides=6)
    sc.add_faceted_gem((0.0, 19.8, 0.0), (3.1, 3.1, 3.1), M3, 8, n_sides=8)


def _sculpt_yggdrakon_dragon_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Flagship Yggdrakon Worldtree Dragon Wings: curved golden dragon spars & emerald pinions."""
    # Central ivory-and-gold dragon heartwood spine clasp + radiant sap core
    sc.add_beveled_box((0.0, 13.8, 0.0), (6.8, 10.6, 4.8), 1.2, M4, 1, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 14.4, 2.7), 3.2, 0.85, M2, 2, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 14.4, 3.3), (2.4, 3.2, 1.7), M3, 3, n_sides=6)
    # Majestic high-arching golden dragon-wing bones with hooked apex claws & 4 sweeping emerald pinions
    for sx in (-1.0, 1.0):
        spar = [
            (sx * 2.8, 16.0, 0.0),
            (sx * 8.4, 24.4, -0.5),
            (sx * 14.2, 26.8, -1.0),
            (sx * 15.2, 22.6, -1.2),
        ]
        sc.add_spline_tube(spar, [2.35, 2.15, 1.55, 0.85], [1.65, 1.45, 1.1, 0.65], M2, 4, n_rings=16, n_sides=8)
        # Dragon apex wing-thumb horn
        sc.add_crystal_prism((sx * 8.6, 24.6, -0.4), (sx * 0.28, 0.96, 0.0), 4.2, 1.35, M4, 5, n_sides=4)
        # Four fanned emerald & golden-vein soaring dragon-leaf pinions
        for fi, (fy0, fx1, fy1, frad, mat) in enumerate([
            (17.8, 14.8, 24.4, 2.25, M1),
            (15.2, 14.2, 19.2, 2.1, M3),
            (12.6, 12.6, 14.2, 1.9, M1),
            (10.0, 10.2, 9.6, 1.65, M4),
        ]):
            pts = [
                (sx * 3.0, fy0, 0.0),
                (sx * (fx1 * 0.60), (fy0 + fy1) * 0.5 + 1.6, -0.6),
                (sx * fx1, fy1, -1.1),
            ]
            sc.add_spline_tube(pts, [frad, frad * 1.02, 0.78], [1.25, 1.1, 0.55], mat, 6 + fi, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)


# ==============================================================================
# DECLARATIVE ITEM & RECIPE BUILDERS
# ==============================================================================

def _armor_item(
    item_id: str,
    name: str,
    desc: str,
    slot: str,
    armor_set: str,
    stats: dict[str, Any],
    glow: list[float],
    archetype: str,
    params: dict[str, Any],
    mats: dict[int, str],
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    *,
    held_style: str = "carry",
    icon_yaw_deg: float = -18.0,
    icon_pitch_deg: float = 12.0,
    icon_tilt_deg: float = 0.0,
    icon_fill: float = 25.5,
    spec_mats: set[int] | None = None,
    build_fn: Callable[[ItemSculptBuilder, dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    sculpt: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": emissive,
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": icon_yaw_deg,
        "icon_pitch_deg": icon_pitch_deg,
        "icon_tilt_deg": icon_tilt_deg,
        "icon_fill": icon_fill,
    }
    if build_fn is not None:
        sculpt["build_fn"] = build_fn
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "armor",
        "slot": slot,
        "armor_set": armor_set,
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": sculpt,
    }
    it.update(stats)
    return it


def _acc_item(
    item_id: str,
    name: str,
    desc: str,
    stats: dict[str, Any],
    glow: list[float],
    archetype: str,
    params: dict[str, Any],
    mats: dict[int, str],
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    *,
    held_style: str = "carry",
    icon_yaw_deg: float = -18.0,
    icon_pitch_deg: float = 12.0,
    icon_tilt_deg: float = 0.0,
    icon_fill: float = 25.5,
    spec_mats: set[int] | None = None,
    build_fn: Callable[[ItemSculptBuilder, dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    sculpt: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": emissive,
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": icon_yaw_deg,
        "icon_pitch_deg": icon_pitch_deg,
        "icon_tilt_deg": icon_tilt_deg,
        "icon_fill": icon_fill,
    }
    if build_fn is not None:
        sculpt["build_fn"] = build_fn
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "accessory",
        "slot": "accessory",
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": sculpt,
    }
    it.update(stats)
    return it


def _recipe(result: str, station: str, ing: dict[str, int], count: int = 1) -> dict[str, Any]:
    return {
        "result": result,
        "count": count,
        "station": station,
        "ing": ing,
    }


def get_pack() -> dict[str, Any]:
    """Return Batch 05 Part B: 66 items, 66 recipes, 12 armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Tier 4 DEF 26..38)
    # DEF Totals (sum of 3 pieces + set bonus):
    #   Caster / Rogue / Bard (26..30):
    #     forest_symphony_bard (26), spore_archdruid_mage (28),
    #     venom_fang_rogue (28, wired dash_cdr: 0.22)
    #   Engineer / Melee / Ranger / Summoner / Alchemist (29..35):
    #     engineer_biomech (29), thornwood_stalker_ranger (29),
    #     hive_brood_summoner (30), engineer_plague_tech (31),
    #     morbus_plague_alchemist (32, wired potion_boost: 0.42),
    #     engineer_spore_exo (33), engineer_worldtree_mech (35),
    #     chitin_juggernaut_melee (35)
    #   Tank Worldtree Dragon Paladin Cap (38 DEF, total dmg_reduction 0.15 <= 0.15):
    #     yggdrakon_warden_paladin (38)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_biomech": {
            "title": "TRỌN BỘ GIÁP KỸ SƯ SINH CƠ",
            "desc": "+22% Sát thương · +1 Ô Tháp Pháo · +14% Tốc đánh · +6.0 MP/s & +6 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.22,
            "turret_slots": 1,
            "haste_bonus": 0.14,
            "mp_regen": 6.0,
            "defense": 6,
        },
        "engineer_plague_tech": {
            "title": "TRỌN BỘ GIÁP KỸ SƯ ĐỘC KHÍ GIẢ KIM",
            "desc": "+24% Sát thương · +1 Ô Tháp Pháo · +13% Chí mạng · +14% Tốc đánh & +6 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.24,
            "turret_slots": 1,
            "crit_bonus": 0.13,
            "haste_bonus": 0.14,
            "defense": 6,
        },
        "engineer_spore_exo": {
            "title": "TRỌN BỘ KHUNG XƯƠNG BÀO TỬ HUỲNH QUANG",
            "desc": "+26% Sát thương · +2 Ô Tháp Pháo · +16% Tốc đánh · +7.5 MP/s · +7 Giáp & Giảm 5% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.26,
            "turret_slots": 2,
            "haste_bonus": 0.16,
            "mp_regen": 7.5,
            "defense": 7,
            "dmg_reduction": 0.05,
        },
        "engineer_worldtree_mech": {
            "title": "TRỌN BỘ GIÁP CƠ KHÍ THẦN MỘC CỔ LONG",
            "desc": "+28% Sát thương · +2 Ô Tháp Pháo · +17% Tốc đánh · +13% Chí mạng · +7 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.28,
            "turret_slots": 2,
            "haste_bonus": 0.17,
            "crit_bonus": 0.13,
            "defense": 7,
            "dmg_reduction": 0.07,
        },
        "chitin_juggernaut_melee": {
            "title": "TRỌN BỘ TRỌNG GIÁP GIÁP XÁC CỔ RỪNG",
            "desc": "+23% Sát thương Cận Chiến · +4 HP Hút máu · +14% Tốc đánh & +7 Giáp!",
            "class_id": "melee",
            "dmg_bonus": 0.23,
            "lifesteal": 4,
            "haste_bonus": 0.14,
            "defense": 7,
        },
        "thornwood_stalker_ranger": {
            "title": "TRỌN BỘ LIỆP THỦ GAI RỪNG CỔ THỤ",
            "desc": "+24% Sát thương Tầm Xa · +17% Chí mạng · +16% Tốc chạy · +12% Tốc đánh & +6 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.24,
            "crit_bonus": 0.17,
            "move_bonus": 0.16,
            "haste_bonus": 0.12,
            "defense": 6,
        },
        "spore_archdruid_mage": {
            "title": "TRỌN BỘ ĐẠI ĐẠO SĨ BÀO TỬ",
            "desc": "+27% Sát thương Phép · +14.0 MP/s Hồi Mana · -20% Hao Mana · +13% Tốc đánh & +5 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.27,
            "mp_regen": 14.0,
            "mana_discount": 0.20,
            "haste_bonus": 0.13,
            "defense": 5,
        },
        "hive_brood_summoner": {
            "title": "TRỌN BỘ TRIỆU HỒI MẪU CHÚA TỔ ONG",
            "desc": "+26% Sát thương Triệu Hồi · +2 Ô Linh Thú · +12.0 MP/s Hồi Mana · +12% Tốc chạy & +6 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.26,
            "summon_slots": 2,
            "mp_regen": 12.0,
            "move_bonus": 0.12,
            "defense": 6,
        },
        "venom_fang_rogue": {
            "title": "TRỌN BỘ SÁT THỦ NANH ĐỘC",
            "desc": "+25% Sát thương Ám Sát · +17% Chí mạng · +18% Tốc chạy · -22% Hồi lướt & +5 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.25,
            "crit_bonus": 0.17,
            "move_bonus": 0.18,
            "dash_cdr": 0.22,
            "defense": 5,
        },
        "yggdrakon_warden_paladin": {
            "title": "TRỌN BỘ HỘ VỆ THẦN MỘC CỔ LONG",
            "desc": "+7 Giáp · Giảm 10% Sát thương nhận · +4.5 HP/s · Phản đòn 48% & +16% Sát thương!",
            "class_id": "paladin",
            "defense": 7,
            "dmg_reduction": 0.10,
            "hp_regen": 4.5,
            "thorns_pct": 0.48,
            "dmg_bonus": 0.16,
        },
        "forest_symphony_bard": {
            "title": "TRỌN BỘ GIAO HƯỞNG RỪNG SÂU",
            "desc": "+22% Sát thương · +17% Tốc đánh · +17% Tốc chạy · +4.5 HP/s · +8.0 MP/s & +5 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.22,
            "haste_bonus": 0.17,
            "move_bonus": 0.17,
            "hp_regen": 4.5,
            "mp_regen": 8.0,
            "defense": 5,
        },
        "morbus_plague_alchemist": {
            "title": "TRỌN BỘ ĐẠI GIẢ KIM ĐỘC DỊCH MORBUS",
            "desc": "+24% Sát thương · +42% Hiệu lực Bình Thuốc · +4.6 HP/s · +12% Tốc đánh & +6 Giáp!",
            "class_id": "alchemist",
            "dmg_bonus": 0.24,
            "potion_boost": 0.42,
            "hp_regen": 4.6,
            "haste_bonus": 0.12,
            "defense": 6,
        },
    }

    # Selective HDR emissive presets (applied ONLY on focal bio-luminescent cores M3)
    EMI_BIO_LIME = {3: ((214, 255, 132), (102, 232, 48))}
    EMI_VENOM_TOXIN = {3: ((188, 255, 110), (74, 218, 42))}
    EMI_EMERALD_DEW = {3: ((164, 255, 198), (44, 224, 118))}
    EMI_SPORE_VIOLET = {3: ((242, 178, 255), (176, 86, 244))}
    EMI_WORLDTREE_GOLD = {3: ((255, 246, 152), (242, 184, 42))}
    EMI_AMBER_SAP = {3: ((255, 228, 118), (236, 154, 34))}
    EMI_MYCELIUM_MINT = {3: ((178, 255, 216), (62, 224, 156))}
    EMI_BLOSSOM_GOLD = {3: ((255, 234, 168), (244, 148, 128))}
    EMI_BLIGHT_TEAL = {3: ((162, 252, 255), (48, 206, 214))}

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_biomech (Tier 4 Bio-Mech Engineer — 29 DEF total)
        # Distinct Engineer Combo #1: goggles + reactor + servo
        # ======================================================================
        _armor_item(
            "helm_engineer_biomech",
            "Mũ Kính Kỹ Sư Sinh Cơ",
            "+34 HP, +26 MP, +7 Giáp, +7% Tốc đánh · Mũ kính ngọc lục bảo viền đồng thau liên kết trực tiếp hệ thần kinh thực vật (Trọn bộ: +22% Sát thương, +1 Ô Tháp Pháo & +14% Tốc đánh).",
            "head", "engineer_biomech",
            {"bonus_hp": 34, "bonus_mana": 26, "defense": 7, "haste_bonus": 0.07},
            [0.44, 1.0, 0.42],
            "helm", {"helm_style": "goggles", "relief": RELIEF_CHITIN},
            {1: "emerald", 2: "brass", 3: "lime_core", 4: "alchemist_olive"},
            EMI_BIO_LIME, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_engineer_biomech",
            "Giáp Lõi Sinh Cơ Lục Bảo",
            "+50 HP, +36 MP, +10 Giáp, +10% Sát thương · Thân giáp vỏ giáp xác sinh học tích hợp lò tuần hoàn nhựa sống (Trọn bộ: +22% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_biomech",
            {"bonus_hp": 50, "bonus_mana": 36, "defense": 10, "dmg_bonus": 0.10},
            [0.44, 1.0, 0.42],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_CHITIN},
            {1: "emerald", 2: "brass", 3: "lime_core", 4: "alchemist_olive"},
            EMI_BIO_LIME, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_biomech",
            "Giáp Chân Trợ Lực Sinh Cơ",
            "+28 HP, +6 Giáp, +13% Tốc chạy, +6% Tốc đánh · Giáp chân thủy lực sinh cơ đàn hồi như rễ cây cổ thụ (Trọn bộ: +22% Sát thương & +6.0 MP/s).",
            "legs", "engineer_biomech",
            {"bonus_hp": 28, "defense": 6, "move_bonus": 0.13, "haste_bonus": 0.06},
            [0.44, 1.0, 0.42],
            "greaves", {"greave_style": "servo", "relief": RELIEF_CHITIN},
            {1: "emerald", 2: "brass", 3: "lime_core", 4: "alchemist_olive"},
            EMI_BIO_LIME, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 02: engineer_plague_tech (Tier 4 Plague-Tech Engineer — 31 DEF)
        # Distinct Engineer Combo #2: knight + boiler + plate
        # ======================================================================
        _armor_item(
            "helm_engineer_plague_tech",
            "Mũ Kỵ Sĩ Độc Khí Giả Kim",
            "+38 HP, +30 MP, +8 Giáp, +9% Chí mạng · Mũ giáp đồng xanh nạm hổ phách lọc sạch sương độc đậm đặc (Trọn bộ: +24% Sát thương, +1 Ô Tháp Pháo & +13% Chí mạng).",
            "head", "engineer_plague_tech",
            {"bonus_hp": 38, "bonus_mana": 30, "defense": 8, "crit_bonus": 0.09},
            [0.64, 1.0, 0.28],
            "helm", {"helm_style": "knight", "relief": RELIEF_GEL_CAUSTIC},
            {1: "verdigris", 2: "acid_amber", 3: "lime_core", 4: "bronze"},
            EMI_VENOM_TOXIN, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "chest_engineer_plague_tech",
            "Lò Giáp Độc Khí Giả Kim",
            "+54 HP, +42 MP, +10 Giáp, +11% Sát thương, +6% Chí mạng · Lò giáp giả kim hai ống xả hơi độc ăn mòn áp suất lớn (Trọn bộ: +24% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_plague_tech",
            {"bonus_hp": 54, "bonus_mana": 42, "defense": 10, "dmg_bonus": 0.11, "crit_bonus": 0.06},
            [0.64, 1.0, 0.28],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_GEL_CAUSTIC},
            {1: "verdigris", 2: "acid_amber", 3: "lime_core", 4: "bronze"},
            EMI_VENOM_TOXIN, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_plague_tech",
            "Ủng Giáp Tấm Độc Khí Giả Kim",
            "+30 HP, +7 Giáp, +13% Tốc chạy, +6% Chí mạng · Ủng giáp tấm chống axit sải bước vững vàng qua đầm lầy độc dịch (Trọn bộ: +24% Sát thương & +14% Tốc đánh).",
            "legs", "engineer_plague_tech",
            {"bonus_hp": 30, "defense": 7, "move_bonus": 0.13, "crit_bonus": 0.06},
            [0.64, 1.0, 0.28],
            "greaves", {"greave_style": "plate", "relief": RELIEF_GEL_CAUSTIC},
            {1: "verdigris", 2: "acid_amber", 3: "lime_core", 4: "bronze"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 03: engineer_spore_exo (Tier 4 Bioluminescent Spore Exo — 33 DEF)
        # Distinct Engineer Combo #3: crown + cloak + stride
        # ======================================================================
        _armor_item(
            "helm_engineer_spore_exo",
            "Vương Miện Bào Tử Huỳnh Quang",
            "+40 HP, +36 MP, +8 Giáp, +9% Tốc đánh, -8% Hao Mana · Vương miện thạch anh tím phát sáng huỳnh quang điều phối mạng lưới tháp pháo (Trọn bộ: +26% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_spore_exo",
            {"bonus_hp": 40, "bonus_mana": 36, "defense": 8, "haste_bonus": 0.09, "mana_discount": 0.08},
            [0.84, 0.48, 1.0],
            "helm", {"helm_style": "crown", "relief": RELIEF_BROCADE},
            {1: "aether_violet", 2: "jade", 3: "magenta_core", 4: "void_purple"},
            EMI_SPORE_VIOLET, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_engineer_spore_exo",
            "Khung Choàng Bào Tử Huỳnh Quang",
            "+58 HP, +46 MP, +11 Giáp, +12% Sát thương, +7% Tốc đánh · Ngoại khung cổ cao phủ tơ nấm phát quang tự phục hồi trước va đập (Trọn bộ: +26% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_spore_exo",
            {"bonus_hp": 58, "bonus_mana": 46, "defense": 11, "dmg_bonus": 0.12, "haste_bonus": 0.07},
            [0.84, 0.48, 1.0],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "aether_violet", 2: "jade", 3: "magenta_core", 4: "void_purple"},
            EMI_SPORE_VIOLET, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_spore_exo",
            "Ủng Lướt Bào Tử Huỳnh Quang",
            "+32 HP, +7 Giáp, +16% Tốc chạy, +7% Tốc đánh · Ủng gắn cánh bào tử huỳnh quang lướt nhẹ giữa tầng tán rừng đêm (Trọn bộ: +26% Sát thương & Giảm 5% Sát thương nhận).",
            "legs", "engineer_spore_exo",
            {"bonus_hp": 32, "defense": 7, "move_bonus": 0.16, "haste_bonus": 0.07},
            [0.84, 0.48, 1.0],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "aether_violet", 2: "jade", 3: "magenta_core", 4: "void_purple"},
            EMI_SPORE_VIOLET, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 04: engineer_worldtree_mech (Tier 4 Flagship Worldtree Mech — 35 DEF)
        # Distinct Engineer Combo #4: horned + plate + default
        # ======================================================================
        _armor_item(
            "helm_engineer_worldtree_mech",
            "Mũ Sừng Cơ Khí Thần Mộc Cổ Long",
            "+44 HP, +42 MP, +9 Giáp, +10% Chí mạng, +7% Tốc đánh · Mũ sừng vàng ròng khảm ngọc lục bảo kết tinh sức mạnh Thần Mộc Cổ Long (Trọn bộ: +28% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_worldtree_mech",
            {"bonus_hp": 44, "bonus_mana": 42, "defense": 9, "crit_bonus": 0.10, "haste_bonus": 0.07},
            [1.0, 0.88, 0.36],
            "helm", {"helm_style": "horned", "relief": RELIEF_SCALES},
            {1: "solar_gold", 2: "emerald", 3: "gold_core", 4: "mahogany"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=26.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_engineer_worldtree_mech",
            "Chiến Giáp Cơ Khí Thần Mộc Cổ Long",
            "+64 HP, +52 MP, +12 Giáp, +13% Sát thương, +7% Chí mạng · Chiến giáp cơ khí vảy cổ long bọc vàng ròng truyền năng lượng nhựa thần mộc (Trọn bộ: +28% Sát thương & Giảm 7% Sát thương nhận).",
            "body", "engineer_worldtree_mech",
            {"bonus_hp": 64, "bonus_mana": 52, "defense": 12, "dmg_bonus": 0.13, "crit_bonus": 0.07},
            [1.0, 0.88, 0.36],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_SCALES},
            {1: "solar_gold", 2: "emerald", 3: "gold_core", 4: "mahogany"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_worldtree_mech",
            "Giáp Chân Cơ Khí Thần Mộc Cổ Long",
            "+38 HP, +7 Giáp, +16% Tốc chạy, +7% Tốc đánh · Giáp chân cơ khí khắc vảy cổ long đạp rung mặt đất đại ngàn (Trọn bộ: +28% Sát thương & +17% Tốc đánh).",
            "legs", "engineer_worldtree_mech",
            {"bonus_hp": 38, "defense": 7, "move_bonus": 0.16, "haste_bonus": 0.07},
            [1.0, 0.88, 0.36],
            "greaves", {"greave_style": "default", "relief": RELIEF_SCALES},
            {1: "solar_gold", 2: "emerald", 3: "gold_core", 4: "mahogany"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 05: chitin_juggernaut_melee (Tier 4 Melee — 35 DEF total)
        # ======================================================================
        _armor_item(
            "helm_chitin_juggernaut_melee",
            "Mũ Sừng Giáp Xác Cổ Rừng",
            "+44 HP, +9 Giáp, +9% Sát thương, +6% Tốc đánh · Mũ sừng bọ khổng lồ màu lục diệp viền hổ phách bất khả xâm phạm (Trọn bộ: +23% Sát thương Cận Chiến & +4 HP Hút máu).",
            "head", "chitin_juggernaut_melee",
            {"bonus_hp": 44, "defense": 9, "dmg_bonus": 0.09, "haste_bonus": 0.06},
            [0.54, 0.96, 0.38],
            "helm", {"helm_style": "horned", "relief": RELIEF_CHITIN},
            {1: "calyx_green", 2: "honey_amber", 3: "lime_core", 4: "mahogany"},
            EMI_BIO_LIME, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_chitin_juggernaut_melee",
            "Trọng Giáp Giáp Xác Cổ Rừng",
            "+64 HP, +12 Giáp, +11% Sát thương, +2 HP Hút máu · Đại giáp vỏ giáp xác cứng hơn thép tôi nghiền nát mọi tuyến phòng thủ (Trọn bộ: +23% Sát thương & +4 HP Hút máu).",
            "body", "chitin_juggernaut_melee",
            {"bonus_hp": 64, "defense": 12, "dmg_bonus": 0.11, "lifesteal": 2},
            [0.54, 0.96, 0.38],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_CHITIN},
            {1: "calyx_green", 2: "honey_amber", 3: "lime_core", 4: "mahogany"},
            EMI_BIO_LIME, held_style="heavy", icon_yaw_deg=-14.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_chitin_juggernaut_melee",
            "Ủng Giáp Giáp Xác Cổ Rừng",
            "+36 HP, +7 Giáp, +13% Tốc chạy, +7% Sát thương · Ủng giáp vỏ bọ cổ thụ lao thẳng vào chiến trận không hề chùn bước (Trọn bộ: +23% Sát thương & +14% Tốc đánh).",
            "legs", "chitin_juggernaut_melee",
            {"bonus_hp": 36, "defense": 7, "move_bonus": 0.13, "dmg_bonus": 0.07},
            [0.54, 0.96, 0.38],
            "greaves", {"greave_style": "plate", "relief": RELIEF_CHITIN},
            {1: "calyx_green", 2: "honey_amber", 3: "lime_core", 4: "mahogany"},
            EMI_BIO_LIME, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 06: thornwood_stalker_ranger (Tier 4 Ranger — 29 DEF total)
        # ======================================================================
        _armor_item(
            "helm_thornwood_stalker_ranger",
            "Mũ Trùm Liệp Thủ Gai Rừng",
            "+32 HP, +7 Giáp, +11% Chí mạng, +7% Sát thương · Mũ trùm lá xanh viền cành sồi vàng ẩn mình săn mồi giữa tán rừng cổ thụ (Trọn bộ: +24% Sát thương Tầm Xa & +17% Chí mạng).",
            "head", "thornwood_stalker_ranger",
            {"bonus_hp": 32, "defense": 7, "crit_bonus": 0.11, "dmg_bonus": 0.07},
            [0.72, 0.96, 0.38],
            "helm", {"helm_style": "hood", "relief": RELIEF_BARK},
            {1: "forest_leaf", 2: "oak_wood", 3: "gold_core", 4: "leather_warm"},
            EMI_AMBER_SAP, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_thornwood_hood,
        ),
        _armor_item(
            "chest_thornwood_stalker_ranger",
            "Áo Choàng Liệp Thủ Gai Rừng",
            "+46 HP, +10 Giáp, +11% Sát thương, +9% Chí mạng · Áo choàng vỏ sồi mềm dẻo khảm lá rừng giúp xạ thủ bắn xuyên tán cổ thụ (Trọn bộ: +24% Sát thương & +16% Tốc chạy).",
            "body", "thornwood_stalker_ranger",
            {"bonus_hp": 46, "defense": 10, "dmg_bonus": 0.11, "crit_bonus": 0.09},
            [0.72, 0.96, 0.38],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BARK},
            {1: "forest_leaf", 2: "oak_wood", 3: "gold_core", 4: "leather_warm"},
            EMI_AMBER_SAP, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_thornwood_stalker_ranger",
            "Ủng Lướt Liệp Thủ Gai Rừng",
            "+28 HP, +6 Giáp, +17% Tốc chạy, +7% Chí mạng · Ủng da sồi gắn lá gió băng qua cành cổ thụ không gây một tiếng động (Trọn bộ: +24% Sát thương & +17% Chí mạng).",
            "legs", "thornwood_stalker_ranger",
            {"bonus_hp": 28, "defense": 6, "move_bonus": 0.17, "crit_bonus": 0.07},
            [0.72, 0.96, 0.38],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BARK},
            {1: "forest_leaf", 2: "oak_wood", 3: "gold_core", 4: "leather_warm"},
            EMI_AMBER_SAP, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 07: spore_archdruid_mage (Tier 4 Mage — 28 DEF total)
        # ======================================================================
        _armor_item(
            "helm_spore_archdruid_mage",
            "Vương Miện Đại Đạo Sĩ Bào Tử",
            "+32 HP, +68 MP, +7 Giáp, -11% Hao Mana · Vương miện đạo sĩ nạm gỗ bạch dương và vàng khế ước với mạng lưới bào tử cổ đại (Trọn bộ: +27% Sát thương Phép & +14.0 MP/s).",
            "head", "spore_archdruid_mage",
            {"bonus_hp": 32, "bonus_mana": 68, "defense": 7, "mana_discount": 0.11},
            [0.76, 0.46, 1.0],
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "royal_velvet", 2: "solar_gold", 3: "lime_core", 4: "birch_wood"},
            EMI_BIO_LIME, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "chest_spore_archdruid_mage",
            "Pháp Bào Đại Đạo Sĩ Bào Tử",
            "+46 HP, +88 MP, +10 Giáp, +13% Sát thương, +7.2 MP/s · Pháp bào nhung tía viền vàng dệt từ sợi nấm linh quang dẫn nguồn ma lực đại ngàn vô tận (Trọn bộ: +27% Sát thương & -20% Hao Mana).",
            "body", "spore_archdruid_mage",
            {"bonus_hp": 46, "bonus_mana": 88, "defense": 10, "dmg_bonus": 0.13, "mp_regen": 7.2},
            [0.76, 0.46, 1.0],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_BROCADE},
            {1: "royal_velvet", 2: "solar_gold", 3: "lime_core", 4: "birch_wood"},
            EMI_BIO_LIME, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_spore_archdruid_mage",
            "Giáp Chân Đại Đạo Sĩ Bào Tử",
            "+28 HP, +56 MP, +6 Giáp, +14% Tốc chạy, -9% Hao Mana · Giáp chân khắc cổ ngữ rừng linh duy trì dòng ma pháp tuần hoàn bất tận (Trọn bộ: +27% Sát thương & +14.0 MP/s).",
            "legs", "spore_archdruid_mage",
            {"bonus_hp": 28, "bonus_mana": 56, "defense": 6, "move_bonus": 0.14, "mana_discount": 0.09},
            [0.76, 0.46, 1.0],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "royal_velvet", 2: "solar_gold", 3: "lime_core", 4: "birch_wood"},
            EMI_BIO_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 08: hive_brood_summoner (Tier 4 Summoner — 30 DEF total)
        # ======================================================================
        _armor_item(
            "helm_hive_brood_summoner",
            "Mũ Râu Mẫu Chúa Tổ Ong",
            "+32 HP, +54 MP, +7 Giáp, +1 Ô Linh Thú, +10% Sát thương · Mũ râu ong chúa mật hổ phách viền lục bảo phát hiệu lệnh triệu hồi cả đàn ong chúa (Trọn bộ: +26% Sát thương & +2 Ô Linh Thú).",
            "head", "hive_brood_summoner",
            {"bonus_hp": 32, "bonus_mana": 54, "defense": 7, "summon_slots": 1, "dmg_bonus": 0.10},
            [1.0, 0.80, 0.24],
            "helm", {"helm_style": "horned", "relief": RELIEF_CHITIN},
            {1: "honey_amber", 2: "emerald", 3: "gold_core", 4: "bronze"},
            EMI_AMBER_SAP, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_hive_brood_helm,
        ),
        _armor_item(
            "chest_hive_brood_summoner",
            "Giáp Tổ Mật Mẫu Chúa",
            "+48 HP, +72 MP, +10 Giáp, +2 Ô Linh Thú, +13% Sát thương · Thân giáp tổ mật hổ phách nuôi dưỡng linh thú ong chúa hùng mạnh (Trọn bộ: +2 Ô Linh Thú & +12.0 MP/s).",
            "body", "hive_brood_summoner",
            {"bonus_hp": 48, "bonus_mana": 72, "defense": 10, "summon_slots": 2, "dmg_bonus": 0.13},
            [1.0, 0.80, 0.24],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_CHITIN},
            {1: "honey_amber", 2: "emerald", 3: "gold_core", 4: "leather_warm"},
            EMI_AMBER_SAP, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_hive_brood_summoner",
            "Giáp Chân Chỉ Huy Tổ Ong",
            "+28 HP, +48 MP, +7 Giáp, +1 Ô Linh Thú, +14% Tốc chạy · Giáp chân trợ lực đồng bộ tốc độ tấn công của toàn bầy ong hộ vệ (Trọn bộ: +26% Sát thương & +2 Ô Linh Thú).",
            "legs", "hive_brood_summoner",
            {"bonus_hp": 28, "bonus_mana": 48, "defense": 7, "summon_slots": 1, "move_bonus": 0.14},
            [1.0, 0.80, 0.24],
            "greaves", {"greave_style": "servo", "relief": RELIEF_CHITIN},
            {1: "honey_amber", 2: "emerald", 3: "gold_core", 4: "leather_warm"},
            EMI_AMBER_SAP, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 09: venom_fang_rogue (Tier 4 Rogue — 28 DEF, wired dash_cdr: 0.22)
        # ======================================================================
        _armor_item(
            "helm_venom_fang_rogue",
            "Mũ Trùm Sát Thủ Nanh Độc",
            "+30 HP, +7 Giáp, +11% Chí mạng, -14% Hồi lướt · Mũ trùm ngọc bích nạm cặp nanh độc huỳnh quang ẩn mình tung đòn kết liễu (Trọn bộ: +25% Sát thương Ám Sát & -22% Hồi lướt).",
            "head", "venom_fang_rogue",
            {"bonus_hp": 30, "defense": 7, "crit_bonus": 0.11, "dash_cdr": 0.14},
            [0.42, 1.0, 0.56],
            "helm", {"helm_style": "hood", "relief": RELIEF_SCALES},
            {1: "jade", 2: "toxic_lime", 3: "lime_core", 4: "verdigris"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_venom_fang_cowl,
        ),
        _armor_item(
            "chest_venom_fang_rogue",
            "Giáp Vảy Sát Thủ Nanh Độc",
            "+42 HP, +10 Giáp, +11% Sát thương, +10% Chí mạng · Chiến giáp vảy lục xà ôm sát nhẹ nhàng tẩm kịch độc rừng sâu (Trọn bộ: +25% Sát thương & +18% Tốc chạy).",
            "body", "venom_fang_rogue",
            {"bonus_hp": 42, "defense": 10, "dmg_bonus": 0.11, "crit_bonus": 0.10},
            [0.42, 1.0, 0.56],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_SCALES},
            {1: "jade", 2: "toxic_lime", 3: "lime_core", 4: "verdigris"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_venom_fang_rogue",
            "Ủng Lướt Bóng Nanh Độc",
            "+26 HP, +6 Giáp, +19% Tốc chạy, -16% Hồi lướt · Ủng cánh lục độc biến ảnh chớp nhoáng xuyên màn sương rừng cổ (Trọn bộ: +25% Sát thương & -22% Hồi lướt).",
            "legs", "venom_fang_rogue",
            {"bonus_hp": 26, "defense": 6, "move_bonus": 0.19, "dash_cdr": 0.16},
            [0.42, 1.0, 0.56],
            "greaves", {"greave_style": "stride", "relief": RELIEF_SCALES},
            {1: "jade", 2: "toxic_lime", 3: "lime_core", 4: "verdigris"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 10: yggdrakon_warden_paladin (Tier 4 Tank Cap — 38 DEF, 0.15 DR)
        # ======================================================================
        _armor_item(
            "helm_yggdrakon_warden_paladin",
            "Mũ Thánh Giáp Thần Mộc Cổ Long",
            "+48 HP, +10 Giáp, +2.8 HP/s · Mũ chiến giáp bạch ngà khảm ngọc lục bảo tôn vinh lời thề hộ vệ Thần Mộc Cổ Long (Trọn bộ: +7 Giáp, Giảm 10% Sát thương nhận & Phản đòn 48%).",
            "head", "yggdrakon_warden_paladin",
            {"bonus_hp": 48, "defense": 10, "hp_regen": 2.8},
            [0.86, 1.0, 0.58],
            "helm", {"helm_style": "knight", "relief": RELIEF_SCALES},
            {1: "paladin_ivory", 2: "emerald", 3: "gold_core", 4: "solar_gold"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "chest_yggdrakon_warden_paladin",
            "Đại Giáp Hộ Vệ Thần Mộc Cổ Long",
            "+72 HP, +13 Giáp, Phản đòn 24%, Giảm 5% Sát thương nhận · Đại giáp tấm bạch ngà viền lục bảo vững như gốc cổ thụ nghìn năm (Trọn bộ: +7 Giáp & +4.5 HP/s).",
            "body", "yggdrakon_warden_paladin",
            {"bonus_hp": 72, "defense": 13, "thorns_pct": 0.24, "dmg_reduction": 0.05},
            [0.86, 1.0, 0.58],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_SCALES},
            {1: "paladin_ivory", 2: "emerald", 3: "gold_core", 4: "solar_gold"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_yggdrakon_warden_paladin",
            "Ủng Giáp Hộ Vệ Thần Mộc Cổ Long",
            "+46 HP, +8 Giáp, +11% Tốc chạy, Phản đòn 18% · Ủng giáp pháo đài bạch ngà cắm rễ vững vàng cản bước đại quân (Trọn bộ: +7 Giáp & Phản đòn 48%).",
            "legs", "yggdrakon_warden_paladin",
            {"bonus_hp": 46, "defense": 8, "move_bonus": 0.11, "thorns_pct": 0.18},
            [0.86, 1.0, 0.58],
            "greaves", {"greave_style": "plate", "relief": RELIEF_SCALES},
            {1: "paladin_ivory", 2: "emerald", 3: "gold_core", 4: "solar_gold"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 11: forest_symphony_bard (Tier 4 Bard — 26 DEF total)
        # ======================================================================
        _armor_item(
            "helm_forest_symphony_bard",
            "Vương Miện Giao Hưởng Rừng Sâu",
            "+28 HP, +42 MP, +6 Giáp, +9% Tốc đánh · Vương miện cánh hoa anh đào viền lá xanh ngân vang bản giao hưởng đại ngàn (Trọn bộ: +22% Sát thương, +17% Tốc đánh & +17% Tốc chạy).",
            "head", "forest_symphony_bard",
            {"bonus_hp": 28, "bonus_mana": 42, "defense": 6, "haste_bonus": 0.09},
            [1.0, 0.72, 0.84],
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "sakura_pink", 2: "calyx_green", 3: "gold_core", 4: "birch_wood"},
            EMI_BLOSSOM_GOLD, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=16.0,
        ),
        _armor_item(
            "chest_forest_symphony_bard",
            "Lễ Phục Giao Hưởng Rừng Sâu",
            "+40 HP, +60 MP, +9 Giáp, +10% Sát thương, +10% Tốc đánh · Lễ phục dệt cánh hoa rừng lan tỏa âm hưởng hồi sinh cả đồng đội (Trọn bộ: +4.5 HP/s & +8.0 MP/s).",
            "body", "forest_symphony_bard",
            {"bonus_hp": 40, "bonus_mana": 60, "defense": 9, "dmg_bonus": 0.10, "haste_bonus": 0.10},
            [1.0, 0.72, 0.84],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "sakura_pink", 2: "calyx_green", 3: "gold_core", 4: "birch_wood"},
            EMI_BLOSSOM_GOLD, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_forest_symphony_bard",
            "Ủng Vũ Điệu Giao Hưởng Rừng Sâu",
            "+26 HP, +38 MP, +6 Giáp, +16% Tốc chạy, +8% Tốc đánh · Ủng vũ điệu lướt nhẹ rải phấn hoa vàng theo từng giai điệu rừng sâu (Trọn bộ: +22% Sát thương & +17% Tốc đánh).",
            "legs", "forest_symphony_bard",
            {"bonus_hp": 26, "bonus_mana": 38, "defense": 6, "move_bonus": 0.16, "haste_bonus": 0.08},
            [1.0, 0.72, 0.84],
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "sakura_pink", 2: "calyx_green", 3: "gold_core", 4: "birch_wood"},
            EMI_BLOSSOM_GOLD, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # SET 12: morbus_plague_alchemist (Tier 4 Alchemist — 32 DEF, potion_boost 0.42)
        # ======================================================================
        _armor_item(
            "helm_morbus_plague_alchemist",
            "Mặt Nạ Mỏ Chim Độc Dịch Morbus",
            "+36 HP, +36 MP, +8 Giáp, +14% Hiệu lực Bình Thuốc · Mặt nạ mỏ chim ngà trắng tích hợp bộ lọc độc dịch tối tân của Đại Giả Kim Morbus (Trọn bộ: +24% Sát thương & +42% Hiệu lực Bình Thuốc).",
            "head", "morbus_plague_alchemist",
            {"bonus_hp": 36, "bonus_mana": 36, "defense": 8, "potion_boost": 0.14},
            [0.68, 1.0, 0.34],
            "helm", {"helm_style": "goggles", "relief": RELIEF_BONE_VEIN},
            {1: "ivory_bone", 2: "alchemist_olive", 3: "lime_core", 4: "copper"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_morbus_plague_mask,
        ),
        _armor_item(
            "chest_morbus_plague_alchemist",
            "Áo Lò Chưng Độc Dịch Morbus",
            "+52 HP, +48 MP, +11 Giáp, +11% Sát thương, +2.8 HP/s · Áo giáp giả kim tích hợp bình chưng cất đôi tăng cường dược lực cực đại (Trọn bộ: +42% Hiệu lực Bình Thuốc & +4.6 HP/s).",
            "body", "morbus_plague_alchemist",
            {"bonus_hp": 52, "bonus_mana": 48, "defense": 11, "dmg_bonus": 0.11, "hp_regen": 2.8},
            [0.68, 1.0, 0.34],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_GEL_CAUSTIC},
            {1: "alchemist_olive", 2: "acid_amber", 3: "lime_core", 4: "bronze"},
            EMI_VENOM_TOXIN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_morbus_plague_alchemist",
            "Giáp Chân Giả Kim Độc Dịch Morbus",
            "+32 HP, +30 MP, +7 Giáp, +14% Tốc chạy, +7% Tốc đánh · Giáp chân thủy lực chống ăn mòn rải sương dược tính trên từng bước chạy (Trọn bộ: +24% Sát thương & +12% Tốc đánh).",
            "legs", "morbus_plague_alchemist",
            {"bonus_hp": 32, "bonus_mana": 30, "defense": 7, "move_bonus": 0.14, "haste_bonus": 0.07},
            [0.68, 1.0, 0.34],
            "greaves", {"greave_style": "servo", "relief": RELIEF_GEL_CAUSTIC},
            {1: "alchemist_olive", 2: "acid_amber", 3: "lime_core", 4: "bronze"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # 15 ENGINEER BIO-MECH ACCESSORIES & JETPACKS (#37 .. #51)
        # Strict turret_slots budget: AT MOST 3 accessories (+1 each):
        #   acc_biomech_symbiont_emblem (+1), acc_plague_compound_visor (+1),
        #   acc_spore_overdrive_belt (+1).
        # Bio-Mech Jetpacks (2): acc_biomech_spore_jetpack (Tier 2),
        #   acc_worldtree_mech_jetpack (Tier 3 Flagship).
        # ======================================================================
        _acc_item(
            "acc_biomech_symbiont_emblem",
            "Ấn Cộng Sinh Sinh Cơ",
            "Phụ kiện Kỹ Sư (Biểu tượng): +1 Ô Tháp Pháo, +18% Sát thương & +10% Tốc đánh nhờ ấn lục giác cộng sinh cùng mạch nhựa sống!",
            {"turret_slots": 1, "dmg_bonus": 0.18, "haste_bonus": 0.10},
            [0.44, 1.0, 0.42],
            "emblem_ring", {"form": "medallion"},
            {1: "emerald", 2: "brass", 3: "lime_core", 4: "alchemist_olive"},
            EMI_BIO_LIME, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_biomech_symbiont_emblem,
        ),
        _acc_item(
            "acc_plague_compound_visor",
            "Kính Kép Đa Giác Độc Khí",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +14% Sát thương & +12% Chí mạng nhờ kính mắt kép đa giác xuyên màn sương độc!",
            {"turret_slots": 1, "dmg_bonus": 0.14, "crit_bonus": 0.12},
            [0.64, 1.0, 0.28],
            "emblem_ring", {"form": "monocle"},
            {1: "verdigris", 2: "acid_amber", 3: "lime_core", 4: "bronze"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_plague_compound_visor,
        ),
        _acc_item(
            "acc_spore_overdrive_belt",
            "Đai Xung Bào Tử Huỳnh Quang",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +16% Tốc đánh & +13% Sát thương khi tua-bin bào tử phát xung tăng tốc toàn hệ thống!",
            {"turret_slots": 1, "haste_bonus": 0.16, "dmg_bonus": 0.13},
            [0.84, 0.48, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "aether_violet", 2: "jade", 3: "magenta_core", 4: "void_purple"},
            EMI_SPORE_VIOLET, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_spore_overdrive_belt,
        ),
        _acc_item(
            "acc_biomech_spore_jetpack",
            "Ba Lô Phản Lực Bào Tử Sinh Cơ",
            "Phụ kiện Bay Kỹ Sư (Bậc 2): Động cơ phản lực nén khí bào tử sinh học, Nhảy Đôi, +26% Tốc chạy, +11% Tốc đánh & +6 Giáp!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.26, "haste_bonus": 0.11, "defense": 6},
            [0.44, 1.0, 0.42],
            "wings", {"jetpack": True, "relief": RELIEF_CHITIN},
            {1: "emerald", 2: "acid_amber", 3: "lime_core", 4: "alchemist_olive"},
            EMI_BIO_LIME, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_worldtree_mech_jetpack",
            "Động Cơ Phản Lực Thần Mộc Cổ Long",
            "Phụ kiện Bay Kỹ Sư (Bậc 3 Tế Đàn Cổ): Động cơ phản lực cổ long mạ vàng tối thượng, Nhảy Đôi, +32% Tốc chạy, +13% Tốc đánh & +13% Sát thương!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.32, "haste_bonus": 0.13, "dmg_bonus": 0.13},
            [1.0, 0.88, 0.36],
            "wings", {"jetpack": True, "relief": RELIEF_SCALES},
            {1: "solar_gold", 2: "emerald", 3: "gold_core", 4: "mahogany"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_worldtree_bio_jetpack,
        ),
        _acc_item(
            "acc_druid_botanical_monocle",
            "Kính Quét Sinh Học Rừng Cổ",
            "Phụ kiện Kỹ Sư: +18% Chí mạng, +13% Sát thương & +8% Tốc đánh phân tích chính xác điểm yếu sinh học của mục tiêu!",
            {"crit_bonus": 0.18, "dmg_bonus": 0.13, "haste_bonus": 0.08},
            [0.52, 1.0, 0.48],
            "emblem_ring", {"form": "monocle"},
            {1: "calyx_green", 2: "solar_gold", 3: "lime_core", 4: "oak_wood"},
            EMI_EMERALD_DEW, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_botanical_lens_monocle,
        ),
        _acc_item(
            "acc_sap_capacitor_harness",
            "Bộ Tích Nhựa Cây Thần Mộc",
            "Phụ kiện Kỹ Sư: +70 MP tối đa, +9.0 MP/s Hồi Mana, -19% Hao Mana & +9% Tốc đánh chiết xuất năng lượng từ nhựa cổ thụ!",
            {"bonus_mana": 70, "mp_regen": 9.0, "mana_discount": 0.19, "haste_bonus": 0.09},
            [1.0, 0.82, 0.30],
            "emblem_ring", {"form": "medallion"},
            {1: "oak_wood", 2: "honey_amber", 3: "gold_core", 4: "emerald"},
            EMI_AMBER_SAP, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_sap_capacitor_harness,
        ),
        _acc_item(
            "acc_chitin_drill_gauntlet",
            "Găng Khoan Giáp Xác Cổ Thụ",
            "Phụ kiện Kỹ Sư: +44% Sức đào khoáng sản, +14% Tốc đánh, +11% Tốc chạy & +8% Chí mạng khoan thủng lớp rễ hóa thạch!",
            {"mine_bonus": 0.44, "haste_bonus": 0.14, "move_bonus": 0.11, "crit_bonus": 0.08},
            [0.54, 0.96, 0.38],
            "emblem_ring", {"form": "medallion"},
            {1: "calyx_green", 2: "honey_amber", 3: "lime_core", 4: "alchemist_olive"},
            EMI_BIO_LIME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_chitin_drill_gauntlet,
        ),
        _acc_item(
            "acc_root_climber_greave_spurs",
            "Móng Bám Rễ Cổ Thụ Trợ Lực",
            "Phụ kiện Kỹ Sư: +23% Tốc chạy, -20% Hồi lướt, +30% Sức đào khoáng sản & +6 Giáp bám chặt vách rễ đại ngàn!",
            {"move_bonus": 0.23, "dash_cdr": 0.20, "mine_bonus": 0.30, "defense": 6},
            [0.44, 0.98, 0.52],
            "emblem_ring", {"form": "boot"},
            {1: "mahogany", 2: "emerald", 3: "lime_core", 4: "bronze"},
            EMI_EMERALD_DEW, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_root_climber_spurs,
        ),
        _acc_item(
            "acc_spore_impulse_boots",
            "Ủng Bật Nhảy Bào Tử Nén",
            "Phụ kiện Kỹ Sư: +26% Tốc chạy, Mở khóa Nhảy Đôi nhờ túi khí bào tử nén, -21% Hồi lướt & +5 Giáp!",
            {"move_bonus": 0.26, "double_jump": 1, "dash_cdr": 0.21, "defense": 5},
            [0.84, 0.48, 1.0],
            "emblem_ring", {"form": "boot"},
            {1: "aether_violet", 2: "calyx_green", 3: "magenta_core", 4: "jade"},
            EMI_SPORE_VIOLET, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_spore_impulse_boot,
        ),
        _acc_item(
            "acc_chitin_carapace_buckler",
            "Khiên Giáp Xác Húc Xung Kích",
            "Phụ kiện Kỹ Sư: +8 Giáp, -23% Hồi lướt, Giảm 5% Sát thương nhận & húc văng kẻ địch gây 52 Sát thương!",
            {"defense": 8, "dash_bash": 52, "dash_cdr": 0.23, "dmg_reduction": 0.05},
            [0.44, 1.0, 0.42],
            "shield_acc", {"shape": "buckler", "relief": RELIEF_CHITIN},
            {1: "emerald", 2: "honey_amber", 3: "lime_core", 4: "alchemist_olive"},
            EMI_BIO_LIME, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_worldtree_bastion_aegis",
            "Đại Khiên Thành Lũy Cổ Mộc",
            "Phụ kiện Phòng Thủ Kỹ Sư: +10 Giáp, +60 HP, Giảm 8% Sát thương nhận & Phản đòn 30% gai gỗ hóa thạch!",
            {"defense": 10, "bonus_hp": 60, "dmg_reduction": 0.08, "thorns_pct": 0.30},
            [1.0, 0.88, 0.36],
            "shield_acc", {"shape": "aegis", "relief": RELIEF_BARK},
            {1: "oak_wood", 2: "solar_gold", 3: "gold_core", 4: "emerald"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_mycelium_filter_pauldron",
            "Giáp Vai Lọc Khuẩn Tơ Nấm",
            "Phụ kiện Kỹ Sư: +8 Giáp, +65 HP, hồi +3.8 HP/s & Giảm 6% Sát thương nhận nhờ tầng nấm lọc độc tự tái tạo!",
            {"defense": 8, "bonus_hp": 65, "hp_regen": 3.8, "dmg_reduction": 0.06},
            [0.46, 1.0, 0.78],
            "shield_acc", {"shape": "heater"},
            {1: "jade", 2: "birch_wood", 3: "lime_core", 4: "aether_violet"},
            EMI_MYCELIUM_MINT, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_mycelium_pauldron,
        ),
        _acc_item(
            "acc_venom_leech_vambrace",
            "Vòng Tay Hút Độc Sinh Cơ",
            "Phụ kiện Kỹ Sư: +15% Sát thương, +3 HP Hút máu, +12% Tốc đánh & hồi +2.4 HP/s chuyển hóa độc tố thành sinh lực!",
            {"dmg_bonus": 0.15, "lifesteal": 3, "haste_bonus": 0.12, "hp_regen": 2.4},
            [0.64, 1.0, 0.28],
            "emblem_ring", {"form": "medallion"},
            {1: "verdigris", 2: "toxic_lime", 3: "lime_core", 4: "eggplant_purple"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_venom_leech_vambrace,
        ),
        _acc_item(
            "acc_bioservo_pulse_ring",
            "Nhẫn Điều Nhịp Sinh Cơ",
            "Phụ kiện Kỹ Sư: +16% Tốc đánh, +7.5 MP/s Hồi Mana, hồi +2.8 HP/s & -14% Hao Mana ổn định xung mạch sinh cơ!",
            {"haste_bonus": 0.16, "mp_regen": 7.5, "hp_regen": 2.8, "mana_discount": 0.14},
            [0.44, 0.98, 0.56],
            "emblem_ring", {"form": "ring"},
            {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "brass"},
            EMI_EMERALD_DEW, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=16.0, icon_tilt_deg=-12.0,
            build_fn=_sculpt_bioservo_coil_ring,
        ),

        # ======================================================================
        # 15 MULTI-CLASS BIO / ALCHEMIST / DRUID ACCESSORIES & WINGS (#52 .. #66)
        # Covers ALL 10 non-Engineer classes (incl. reaper & chronomancer)
        # + 3 Bio-Druid Utility/Ward/Auto-Mana + 2x Spore/Worldtree Dragon Wings (T2 & T3)
        # ======================================================================
        _acc_item(
            "acc_chitin_mandible_crest",
            "Huy Hiệu Hàm Bọ Giáp Xác",
            "Phụ kiện Chiến Binh: +18% Sát thương, +3 HP Hút máu cận chiến, +11% Tốc đánh & +6 Giáp từ cặp hàm bọ kìm hổ phách!",
            {"dmg_bonus": 0.18, "lifesteal": 3, "haste_bonus": 0.11, "defense": 6},
            [0.54, 0.96, 0.38],
            "emblem_ring", {"form": "medallion"},
            {1: "calyx_green", 2: "honey_amber", 3: "lime_core", 4: "mahogany"},
            EMI_BIO_LIME, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_chitin_mandible_crest,
        ),
        _acc_item(
            "acc_thornwood_falcon_sight",
            "Ống Ngắm Gai Rừng Ưng Nhãn",
            "Phụ kiện Xạ Thủ: +19% Chí mạng, +15% Sát thương tầm xa & +11% Tốc chạy khóa chuẩn mục tiêu xuyên rừng rậm!",
            {"crit_bonus": 0.19, "dmg_bonus": 0.15, "move_bonus": 0.11},
            [0.86, 0.96, 0.36],
            "emblem_ring", {"form": "monocle"},
            {1: "forest_leaf", 2: "solar_gold", 3: "gold_core", 4: "oak_wood"},
            EMI_AMBER_SAP, held_style="carry", icon_yaw_deg=-34.0, icon_pitch_deg=11.0, icon_tilt_deg=10.0,
            build_fn=_sculpt_thornwood_sniper_sight,
        ),
        _acc_item(
            "acc_spore_archdruid_band",
            "Nhẫn Ấn Bào Tử Đại Đạo Sĩ",
            "Phụ kiện Pháp Sư: +70 MP tối đa, -20% Hao Mana, +9.0 MP/s Hồi Mana & +13% Sát thương phép bào tử linh quang!",
            {"bonus_mana": 70, "mana_discount": 0.20, "mp_regen": 9.0, "dmg_bonus": 0.13},
            [0.76, 0.46, 1.0],
            "emblem_ring", {"form": "ring"},
            {1: "aether_violet", 2: "solar_gold", 3: "void_core", 4: "royal_velvet"},
            EMI_SPORE_VIOLET, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=12.0, icon_tilt_deg=8.0,
            build_fn=_sculpt_spore_lotus_ring,
        ),
        _acc_item(
            "acc_hive_queen_brooch",
            "Trâm Cài Mẫu Chúa Tổ Ong",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +17% Sát thương triệu hồi & +7.0 MP/s Hồi Mana thống lĩnh bầy ong hoàng gia!",
            {"summon_slots": 2, "dmg_bonus": 0.17, "mp_regen": 7.0},
            [1.0, 0.80, 0.24],
            "emblem_ring", {"form": "medallion"},
            {1: "honey_amber", 2: "emerald", 3: "gold_core", 4: "bronze"},
            EMI_AMBER_SAP, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_hive_queen_brooch,
        ),
        _acc_item(
            "acc_venom_fang_chronometer",
            "Đồng Hồ Nanh Độc Ám Sát",
            "Phụ kiện Sát Thủ: +17% Chí mạng, -27% Hồi lướt & +17% Tốc chạy đo nhịp tim kẻ thù giữa màn sương độc!",
            {"crit_bonus": 0.17, "dash_cdr": 0.27, "move_bonus": 0.17},
            [0.42, 1.0, 0.56],
            "emblem_ring", {"form": "watch"},
            {1: "jade", 2: "toxic_lime", 3: "lime_core", 4: "verdigris"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_venom_fang_pocketwatch,
        ),
        _acc_item(
            "acc_yggdrakon_scale_kite",
            "Khiên Vảy Thần Mộc Cổ Long",
            "Phụ kiện Thánh Kỵ Sĩ: +10 Giáp, +60 HP, Phản đòn 38% & Giảm 8% Sát thương nhận dưới che chở của Cổ Long Yggdrakon!",
            {"defense": 10, "bonus_hp": 60, "thorns_pct": 0.38, "dmg_reduction": 0.08},
            [0.86, 1.0, 0.58],
            "shield_acc", {"shape": "kite", "relief": RELIEF_SCALES},
            {1: "paladin_ivory", 2: "emerald", 3: "gold_core", 4: "solar_gold"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_forest_lyre_collar",
            "Vòng Cổ Đàn Hạc Giao Hưởng Rừng",
            "Phụ kiện Nhạc Sư: +18% Tốc đánh, +15% Sát thương, +14% Tốc chạy & hồi +3.0 HP/s theo tiếng chuông hoa rừng sâu!",
            {"haste_bonus": 0.18, "dmg_bonus": 0.15, "move_bonus": 0.14, "hp_regen": 3.0},
            [1.0, 0.72, 0.84],
            "emblem_ring", {"form": "medallion"},
            {1: "sakura_pink", 2: "calyx_green", 3: "gold_core", 4: "birch_wood"},
            EMI_BLOSSOM_GOLD, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_forest_lyre_collar,
        ),
        _acc_item(
            "acc_morbus_distiller_sash",
            "Đai Lọc Độc Dịch Morbus",
            "Phụ kiện Giả Kim Sư: +42% Hiệu lực Bình Thuốc, hồi +4.2 HP/s, +14% Sát thương & +9% Tốc đánh từ ba ống chưng độc dịch!",
            {"potion_boost": 0.42, "hp_regen": 4.2, "dmg_bonus": 0.14, "haste_bonus": 0.09},
            [0.68, 1.0, 0.34],
            "emblem_ring", {"form": "medallion"},
            {1: "alchemist_olive", 2: "acid_amber", 3: "lime_core", 4: "ivory_bone"},
            EMI_VENOM_TOXIN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_morbus_distiller_sash,
        ),
        _acc_item(
            "acc_blight_reaper_signet",
            "Nhẫn Lưỡi Hái Khô Héo",
            "Phụ kiện Tử Thần: +18% Sát thương, +14% Chí mạng, +3 HP Hút máu & +10% Tốc đánh gặt cạn nhựa sống kẻ địch!",
            {"dmg_bonus": 0.18, "crit_bonus": 0.14, "lifesteal": 3, "haste_bonus": 0.10},
            [0.44, 0.96, 1.0],
            "emblem_ring", {"form": "ring"},
            {1: "ivory_bone", 2: "aether_violet", 3: "cyan_core", 4: "eggplant_purple"},
            EMI_BLIGHT_TEAL, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_blight_reaper_signet,
        ),
        _acc_item(
            "acc_worldtree_amber_pendulum",
            "Quả Lắc Hổ Phách Thần Mộc",
            "Phụ kiện Thời Không: +17% Tốc đánh, -17% Hao Mana, -24% Hồi lướt & +55 MP tối đa đóng băng khoảnh khắc trong nhựa hổ phách!",
            {"haste_bonus": 0.17, "mana_discount": 0.17, "dash_cdr": 0.24, "bonus_mana": 55},
            [1.0, 0.84, 0.34],
            "emblem_ring", {"form": "watch"},
            {1: "chrono_teal", 2: "solar_gold", 3: "gold_core", 4: "emerald"},
            EMI_AMBER_SAP, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_worldtree_amber_pendulum,
        ),
        _acc_item(
            "acc_thorn_stride_greaves",
            "Ủng Đạp Gai Rừng Bứt Tốc",
            "Phụ kiện Cơ Động: +24% Tốc chạy, -25% Hồi lướt, +6 Giáp & húc văng kẻ địch gây 42 Sát thương gai xoáy!",
            {"move_bonus": 0.24, "dash_cdr": 0.25, "dash_bash": 42, "defense": 6},
            [0.54, 1.0, 0.44],
            "emblem_ring", {"form": "boot"},
            {1: "forest_leaf", 2: "bronze", 3: "lime_core", 4: "leather_warm"},
            EMI_EMERALD_DEW, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_thorn_stride_boot,
        ),
        _acc_item(
            "acc_bark_thorn_bulwark",
            "Khiên Vỏ Cổ Thụ Phản Gai",
            "Phụ kiện Hộ Vệ: +9 Giáp, +50 HP, Phản đòn 35% & hồi +3.4 HP/s nhờ vòng gai lục bảo bao bọc lõi gỗ cổ thụ!",
            {"defense": 9, "bonus_hp": 50, "thorns_pct": 0.35, "hp_regen": 3.4},
            [0.82, 0.94, 0.36],
            "shield_acc", {"shape": "heater", "relief": RELIEF_BARK},
            {1: "mahogany", 2: "calyx_green", 3: "gold_core", 4: "oak_wood"},
            EMI_AMBER_SAP, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_bark_thorn_bulwark,
        ),
        _acc_item(
            "acc_heartwood_mana_chalice",
            "Chén Nhựa Thần Mộc Hút Ma Lực",
            "Phụ kiện Pháp Lực: +70 MP tối đa, -19% Hao Mana, +7.5 MP/s Hồi Mana & Tự động uống Bình Mana khi cạn MP!",
            {"bonus_mana": 70, "auto_mana": 1, "mana_discount": 0.19, "mp_regen": 7.5},
            [0.82, 0.54, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "birch_wood", 2: "emerald", 3: "void_core", 4: "solar_gold"},
            EMI_SPORE_VIOLET, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_heartwood_mana_chalice,
        ),
        _acc_item(
            "acc_bioluminescent_spore_wings",
            "Đôi Cánh Bào Tử Huỳnh Quang",
            "Phụ kiện Bay Đa Hệ (Bậc 2): Đôi cánh tơ nấm huỳnh quang vươn cao, Nhảy Đôi, +27% Tốc chạy, +13% Chí mạng & -17% Hồi lướt!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.27, "crit_bonus": 0.13, "dash_cdr": 0.17},
            [0.72, 1.0, 0.56],
            "wings", {"jetpack": False},
            {1: "aether_violet", 2: "emerald", 3: "lime_core", 4: "void_purple"},
            EMI_BIO_LIME, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_yggdrakon_worldtree_wings",
            "Đôi Cánh Cổ Long Thần Mộc Yggdrakon",
            "Phụ kiện Bay Đa Hệ (Bậc 3 Tế Đàn Cổ): Đôi cánh rồng cổ thụ lục bảo viền vàng ròng uy nghi, Nhảy Đôi, +33% Tốc chạy, +14% Sát thương, +13% Chí mạng & -20% Hồi lướt!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.33, "dmg_bonus": 0.14, "crit_bonus": 0.13, "dash_cdr": 0.20},
            [0.86, 1.0, 0.48],
            "wings", {"jetpack": False},
            {1: "emerald", 2: "solar_gold", 3: "gold_core", 4: "paladin_ivory"},
            EMI_WORLDTREE_GOLD, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_yggdrakon_dragon_wings,
        ),
    ]

    # ==========================================================================
    # 66 UNIQUE CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS · 66 UNIQUE ING DICTS)
    # Allowed ingredients ONLY: existing GameData items + 8 Batch 05 Part C materials
    #   (mat_biomech_ingot, mat_venom_gland, mat_spore_capacitor, mat_chitin_plate,
    #    mat_alchemical_valve, mat_worldtree_sap, mat_bio_servo, mat_druid_circuit)
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_biomech
        _recipe("helm_engineer_biomech", "station_workbench", {"mat_biomech_ingot": 4, "mat_alchemical_valve": 2, "mat_spore_capacitor": 2}),
        _recipe("chest_engineer_biomech", "station_furnace", {"mat_biomech_ingot": 6, "mat_alchemical_valve": 3, "mat_spore_capacitor": 3}),
        _recipe("greaves_engineer_biomech", "station_workbench", {"mat_biomech_ingot": 5, "mat_bio_servo": 2, "mat_alchemical_valve": 2}),

        # Set 02: engineer_plague_tech
        _recipe("helm_engineer_plague_tech", "station_furnace", {"mat_venom_gland": 4, "mat_biomech_ingot": 4, "mat_alchemical_valve": 2}),
        _recipe("chest_engineer_plague_tech", "station_furnace", {"mat_venom_gland": 6, "mat_chitin_plate": 4, "mat_alchemical_valve": 3}),
        _recipe("greaves_engineer_plague_tech", "station_furnace", {"mat_venom_gland": 5, "mat_chitin_plate": 3, "mat_bio_servo": 2}),

        # Set 03: engineer_spore_exo
        _recipe("helm_engineer_spore_exo", "station_altar", {"mat_spore_capacitor": 4, "mat_druid_circuit": 2, "mat_worldtree_sap": 2}),
        _recipe("chest_engineer_spore_exo", "station_altar", {"mat_spore_capacitor": 5, "mat_druid_circuit": 3, "mat_chitin_plate": 4}),
        _recipe("greaves_engineer_spore_exo", "station_altar", {"mat_spore_capacitor": 4, "mat_druid_circuit": 2, "mat_bio_servo": 3}),

        # Set 04: engineer_worldtree_mech
        _recipe("helm_engineer_worldtree_mech", "station_altar", {"mat_druid_circuit": 3, "mat_worldtree_sap": 4, "mat_chitin_plate": 3}),
        _recipe("chest_engineer_worldtree_mech", "station_altar", {"mat_druid_circuit": 5, "mat_worldtree_sap": 6, "mat_chitin_plate": 5}),
        _recipe("greaves_engineer_worldtree_mech", "station_altar", {"mat_druid_circuit": 4, "mat_worldtree_sap": 4, "mat_bio_servo": 4}),

        # Set 05: chitin_juggernaut_melee
        _recipe("helm_chitin_juggernaut_melee", "station_furnace", {"mat_chitin_plate": 5, "mat_biomech_ingot": 4, "item_bar_iron": 6}),
        _recipe("chest_chitin_juggernaut_melee", "station_furnace", {"mat_chitin_plate": 7, "mat_biomech_ingot": 6, "mat_worldtree_sap": 3}),
        _recipe("greaves_chitin_juggernaut_melee", "station_furnace", {"mat_chitin_plate": 5, "mat_biomech_ingot": 5, "mat_bio_servo": 3}),

        # Set 06: thornwood_stalker_ranger
        _recipe("helm_thornwood_stalker_ranger", "station_workbench", {"mat_worldtree_sap": 3, "mat_chitin_plate": 3, "item_wood": 12}),
        _recipe("chest_thornwood_stalker_ranger", "station_workbench", {"mat_worldtree_sap": 5, "mat_chitin_plate": 4, "item_essence_nature": 4}),
        _recipe("greaves_thornwood_stalker_ranger", "station_workbench", {"mat_worldtree_sap": 4, "mat_bio_servo": 2, "item_wood": 10}),

        # Set 07: spore_archdruid_mage
        _recipe("helm_spore_archdruid_mage", "station_altar", {"mat_spore_capacitor": 4, "mat_druid_circuit": 2, "item_bar_aether": 4}),
        _recipe("chest_spore_archdruid_mage", "station_altar", {"mat_spore_capacitor": 6, "mat_druid_circuit": 3, "item_bar_aether": 5}),
        _recipe("greaves_spore_archdruid_mage", "station_altar", {"mat_spore_capacitor": 4, "mat_worldtree_sap": 3, "item_bar_aether": 4}),

        # Set 08: hive_brood_summoner
        _recipe("helm_hive_brood_summoner", "station_altar", {"mat_worldtree_sap": 4, "mat_druid_circuit": 2, "item_crystal_aether": 4}),
        _recipe("chest_hive_brood_summoner", "station_altar", {"mat_worldtree_sap": 5, "mat_druid_circuit": 4, "mat_chitin_plate": 4}),
        _recipe("greaves_hive_brood_summoner", "station_altar", {"mat_worldtree_sap": 4, "mat_bio_servo": 3, "mat_chitin_plate": 3}),

        # Set 09: venom_fang_rogue
        _recipe("helm_venom_fang_rogue", "station_workbench", {"mat_venom_gland": 4, "mat_chitin_plate": 3, "mat_bio_servo": 1}),
        _recipe("chest_venom_fang_rogue", "station_altar", {"mat_venom_gland": 6, "mat_chitin_plate": 4, "mat_druid_circuit": 2}),
        _recipe("greaves_venom_fang_rogue", "station_workbench", {"mat_venom_gland": 5, "mat_bio_servo": 2, "mat_chitin_plate": 2}),

        # Set 10: yggdrakon_warden_paladin
        _recipe("helm_yggdrakon_warden_paladin", "station_altar", {"mat_worldtree_sap": 5, "mat_chitin_plate": 5, "item_shard_solar": 3}),
        _recipe("chest_yggdrakon_warden_paladin", "station_altar", {"mat_worldtree_sap": 7, "mat_chitin_plate": 6, "item_shard_solar": 4}),
        _recipe("greaves_yggdrakon_warden_paladin", "station_altar", {"mat_worldtree_sap": 5, "mat_biomech_ingot": 6, "item_shard_solar": 3}),

        # Set 11: forest_symphony_bard
        _recipe("helm_forest_symphony_bard", "station_workbench", {"mat_worldtree_sap": 3, "mat_spore_capacitor": 3, "item_essence_nature": 3}),
        _recipe("chest_forest_symphony_bard", "station_workbench", {"mat_worldtree_sap": 5, "mat_spore_capacitor": 4, "item_essence_nature": 5}),
        _recipe("greaves_forest_symphony_bard", "station_workbench", {"mat_worldtree_sap": 4, "mat_bio_servo": 2, "item_essence_nature": 3}),

        # Set 12: morbus_plague_alchemist
        _recipe("helm_morbus_plague_alchemist", "station_workbench", {"mat_venom_gland": 5, "mat_alchemical_valve": 3, "item_gel": 8}),
        _recipe("chest_morbus_plague_alchemist", "station_altar", {"mat_venom_gland": 7, "mat_alchemical_valve": 4, "mat_spore_capacitor": 3}),
        _recipe("greaves_morbus_plague_alchemist", "station_furnace", {"mat_venom_gland": 5, "mat_alchemical_valve": 3, "mat_bio_servo": 2}),

        # 15 Engineer Bio-Mech Accessories & Jetpacks
        _recipe("acc_biomech_symbiont_emblem", "station_workbench", {"mat_biomech_ingot": 5, "mat_worldtree_sap": 4, "mat_spore_capacitor": 2}),
        _recipe("acc_plague_compound_visor", "station_altar", {"mat_venom_gland": 4, "mat_druid_circuit": 3, "item_lens": 3}),
        _recipe("acc_spore_overdrive_belt", "station_altar", {"mat_spore_capacitor": 5, "mat_druid_circuit": 3, "mat_bio_servo": 2}),
        _recipe("acc_biomech_spore_jetpack", "station_furnace", {"mat_biomech_ingot": 6, "mat_alchemical_valve": 4, "mat_spore_capacitor": 4}),
        _recipe("acc_worldtree_mech_jetpack", "station_altar", {"mat_druid_circuit": 5, "mat_worldtree_sap": 5, "mat_bio_servo": 4, "item_shard_solar": 4}),
        _recipe("acc_druid_botanical_monocle", "station_workbench", {"mat_worldtree_sap": 3, "mat_biomech_ingot": 4, "item_lens": 2}),
        _recipe("acc_sap_capacitor_harness", "station_furnace", {"mat_worldtree_sap": 5, "mat_alchemical_valve": 3, "mat_spore_capacitor": 3}),
        _recipe("acc_chitin_drill_gauntlet", "station_furnace", {"mat_chitin_plate": 5, "mat_bio_servo": 3, "mat_biomech_ingot": 4}),
        _recipe("acc_root_climber_greave_spurs", "station_workbench", {"mat_chitin_plate": 4, "mat_bio_servo": 3, "item_wood": 14}),
        _recipe("acc_spore_impulse_boots", "station_furnace", {"mat_spore_capacitor": 4, "mat_bio_servo": 3, "mat_alchemical_valve": 2}),
        _recipe("acc_chitin_carapace_buckler", "station_workbench", {"mat_chitin_plate": 5, "mat_biomech_ingot": 4, "mat_alchemical_valve": 2}),
        _recipe("acc_worldtree_bastion_aegis", "station_altar", {"mat_chitin_plate": 6, "mat_worldtree_sap": 5, "mat_boiler_plate": 3}),
        _recipe("acc_mycelium_filter_pauldron", "station_furnace", {"mat_spore_capacitor": 4, "mat_alchemical_valve": 4, "mat_chitin_plate": 4}),
        _recipe("acc_venom_leech_vambrace", "station_altar", {"mat_venom_gland": 5, "mat_druid_circuit": 3, "mat_alchemical_valve": 3}),
        _recipe("acc_bioservo_pulse_ring", "station_workbench", {"mat_bio_servo": 3, "mat_spore_capacitor": 3, "mat_worldtree_sap": 3}),

        # 15 Multi-Class Bio / Alchemist / Druid Accessories & Wings
        _recipe("acc_chitin_mandible_crest", "station_furnace", {"mat_chitin_plate": 5, "mat_venom_gland": 3, "item_bar_iron": 5}),
        _recipe("acc_thornwood_falcon_sight", "station_workbench", {"mat_worldtree_sap": 4, "mat_bio_servo": 2, "item_lens": 3, "item_essence_nature": 3}),
        _recipe("acc_spore_archdruid_band", "station_altar", {"mat_druid_circuit": 3, "mat_spore_capacitor": 5, "item_bar_aether": 4}),
        _recipe("acc_hive_queen_brooch", "station_altar", {"mat_worldtree_sap": 4, "mat_druid_circuit": 3, "item_crystal_aether": 5}),
        _recipe("acc_venom_fang_chronometer", "station_workbench", {"mat_venom_gland": 4, "mat_chitin_plate": 3, "item_gear_chrono": 1}),
        _recipe("acc_yggdrakon_scale_kite", "station_altar", {"mat_worldtree_sap": 6, "mat_chitin_plate": 5, "item_shard_solar": 3}),
        _recipe("acc_forest_lyre_collar", "station_workbench", {"mat_worldtree_sap": 4, "mat_spore_capacitor": 3, "item_bar_copper": 5}),
        _recipe("acc_morbus_distiller_sash", "station_workbench", {"mat_venom_gland": 5, "mat_alchemical_valve": 4, "mat_sulfur_ash": 5}),
        _recipe("acc_blight_reaper_signet", "station_altar", {"mat_venom_gland": 4, "mat_druid_circuit": 2, "item_soul_ectoplasm": 6}),
        _recipe("acc_worldtree_amber_pendulum", "station_altar", {"mat_worldtree_sap": 4, "mat_druid_circuit": 3, "item_gear_chrono": 2}),
        _recipe("acc_thorn_stride_greaves", "station_furnace", {"mat_biomech_ingot": 5, "mat_bio_servo": 3, "item_essence_nature": 4}),
        _recipe("acc_bark_thorn_bulwark", "station_furnace", {"mat_chitin_plate": 5, "mat_worldtree_sap": 4, "item_wood": 16}),
        _recipe("acc_heartwood_mana_chalice", "station_altar", {"mat_worldtree_sap": 4, "mat_spore_capacitor": 4, "item_crystal_aether": 4}),
        _recipe("acc_bioluminescent_spore_wings", "station_furnace", {"mat_spore_capacitor": 5, "mat_druid_circuit": 3, "item_essence_nature": 5}),
        _recipe("acc_yggdrakon_worldtree_wings", "station_altar", {"mat_worldtree_sap": 6, "mat_druid_circuit": 4, "mat_chitin_plate": 5, "item_shard_solar": 4}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
