"""Batch 09 Part B — Kỹ Sư Không Hạm Aether & Bầu Trời Bão Tố:
Aether Skyship Brass Armors, Tempest-Turbine Exoskeletons, Skyship Wings & Storm Equipment
(66 Unique Items · 66 Unique Recipes · 12 Complete 3-Piece Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 unique 4-ingredient crafting recipes using 8 Batch 09 materials + purely base-craftable non-boss items
  - `armor_sets`: 12 registered 3-piece set bonuses for `data/armor_sets_registry.json`
"""
from __future__ import annotations

import math
from typing import Any, Callable

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_HARLEQUIN,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4, M5 = 1, 2, 3, 4, 5


# ==============================================================================
# 12 BESPOKE HIGH-CONTRAST SKYSHIP & TEMPEST SKY HELM SCULPTORS
# (ZERO GLOWING FEATHERS/CLOTHS/SAILS IN M3 · 100% DISTINCT SKYSHIP SILHOUETTES)
# ==============================================================================

def _sculpt_brass_aviator_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Riveted brass-and-leather skyship aviator helmet with oversized brow goggles & acoustic ear-cups."""
    # Warm leather aviator skullcap + stitched cheek-flaps draping smoothly down both sides
    sc.sculpt_ellipsoid((0.0, 12.8, 0.0), (8.4, 8.0, 8.4), M4, 1, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-1.0, 1.0):
        flap = [(sx * 7.4, 12.8, 0.8), (sx * 8.4, 8.2, 1.4), (sx * 6.4, 4.4, 2.2)]
        sc.add_spline_tube(flap, [2.4, 2.5, 1.5], [1.6, 1.7, 1.1], M4, 2, n_rings=10, n_sides=8)
        # Chunky riveted copper aviation radio ear-cups with side gauge lenses
        sc.add_ring_torus((sx * 8.6, 12.2, 0.0), 3.3, 1.05, M2, 3, rot_mat=rot_y(88.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 9.0, 12.2, 0.0), (1.7, 2.4, 2.4), M1, 4)
        sc.sculpt_ellipsoid((sx * 9.8, 12.2, 0.0), (1.1, 1.3, 1.3), M3, 5)
    # Central riveted brass flight-crest spine arch + bolted leather goggle strap
    crest = [(0.0, 17.8, -6.2), (0.0, 22.0, -0.4), (0.0, 19.6, 5.8)]
    sc.add_spline_tube(crest, [1.8, 2.5, 1.9], [1.4, 1.8, 1.5], M1, 6, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 15.6, 0.2), 8.6, 1.15, M2, 7, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    # Oversized twin brass aviator goggles perched boldly across the brow (proud cyan lenses on M3!)
    for gx in (-3.8, 3.8):
        sc.add_ring_torus((gx, 15.4, 7.2), 3.35, 1.05, M1, 8, n_seg=16, n_sides=6)
        sc.add_ring_torus((gx, 15.4, 8.2), 3.15, 0.75, M2, 9, n_seg=16, n_sides=6)
        sc.add_faceted_gem((gx, 15.4, 8.8), (2.65, 2.65, 2.1), M3, 10, n_sides=8)
    # Riveted copper chin-strap buckle
    sc.add_beveled_box((0.0, 6.2, 5.8), (7.6, 2.8, 3.2), 0.65, M2, 11)


def _sculpt_propeller_tactical_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Propeller-cap tactical wind-turbine engineer helm with top twin-blade rotor & wide amber visor."""
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (8.4, 7.6, 8.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 7.8, 0.0), 7.8, 8.2, M4, 2, flat_caps=True)
    # Reinforced brass rotor pedestal hub crowning the dome
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 23.0, 0.0), 3.4, 2.4, M2, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 20.6, 0.0), 4.0, 0.95, M4, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 0.0), (2.5, 2.2, 2.5), M3, 5, n_sides=6)
    # Bold swept twin horizontal brass rotor-blades pitched diagonally for instant propeller silhouette!
    for sx in (-1.0, 1.0):
        blade = [(sx * 1.6, 22.6, 0.0), (sx * 7.4, 23.4, sx * 1.4), (sx * 12.6, 23.0, sx * 2.2)]
        sc.add_spline_tube(blade, [1.5, 2.35, 1.1], [0.95, 1.15, 0.65], M2, 6, n_rings=12, n_sides=8)
        # Side cowled intake air-scoops on left & right cheeks
        sc.add_beveled_box((sx * 8.4, 11.2, 1.0), (3.4, 5.2, 6.2), 0.75, M4, 7)
        sc.sculpt_ellipsoid((sx * 8.6, 11.2, 4.2), (1.35, 1.85, 1.25), M3, 8)
    # Wide armored panoramic storm-amber aviator visor shield
    sc.add_beveled_box((0.0, 12.2, 6.6), (11.6, 4.6, 3.2), 0.75, M2, 9)
    sc.sculpt_capsule((-4.8, 12.2, 8.2), (4.8, 12.2, 8.2), 1.65, 1.65, M3, 10)


def _sculpt_lightning_conductor_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Sky-Captain Lightning-Conductor Crest Helm with stepped copper arrester mast & spark coils."""
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (8.4, 7.6, 8.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 5.8, 2.4), (10.6, 4.0, 7.6), 0.9, M4, 2, top_scale=0.88)
    # Towering central copper lightning-rod arrester mast rising boldly to y=27.5 with 3 stepped coil rings!
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 26.8, 0.0), 2.1, 1.15, M2, 3)
    for ri, (ry, rr) in enumerate([(19.4, 5.8), (22.2, 4.4), (24.8, 3.0)]):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 0.95, M2 if ri % 2 == 0 else M1, 4 + ri, rot_mat=rot_x(88.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (2.7, 2.7, 2.7), M3, 7, n_sides=8)
    # Twin curved copper induction discharge forks arching off the temples
    for sx in (-1.0, 1.0):
        fork = [(sx * 6.8, 15.0, 0.6), (sx * 10.4, 19.6, 0.4), (sx * 7.8, 24.4, 0.2)]
        sc.add_spline_tube(fork, [1.55, 1.35, 0.85], [1.3, 1.15, 0.75], M2, 8, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 7.6, 24.8, 0.2), (1.5, 1.5, 1.5), M3, 9)
    # Glowing cyan Faraday visor bar & forehead lightning-coil crystal
    sc.add_beveled_box((0.0, 12.0, 6.8), (11.2, 4.2, 3.0), 0.7, M4, 10)
    sc.sculpt_capsule((-4.6, 12.0, 8.2), (4.6, 12.0, 8.2), 1.55, 1.55, M3, 11)
    sc.add_faceted_gem((0.0, 16.4, 7.6), (2.1, 2.5, 1.6), M3, 12, n_sides=6)


def _sculpt_storm_dragon_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Storm-Dragon Horned Visor Greathelm with jagged swept drake horns, brow ridge & blaze visor."""
    sc.sculpt_ellipsoid((0.0, 12.6, 0.0), (8.5, 8.2, 8.6), M1, 1, relief=RELIEF_SCALES)
    # Angular armored dragon-jaw chin guard jutting proudly forward
    sc.add_beveled_box((0.0, 6.6, 3.6), (11.4, 4.6, 7.8), 1.0, M4, 2, top_scale=0.84)
    # Twin bold jagged lightning-swept Storm-Dragon horns flaring up-outward!
    for sx in (-1.0, 1.0):
        horn = [
            (sx * 5.6, 17.0, 0.8),
            (sx * 10.8, 19.8, -0.4),
            (sx * 12.6, 24.6, 1.0),
            (sx * 9.2, 27.6, 2.2),
        ]
        sc.add_spline_tube(horn, [2.45, 2.1, 1.55, 0.78], [2.1, 1.8, 1.35, 0.68], M2, 3, n_rings=16, n_sides=8)
        # Swept storm-drake plated cheek fins
        fin = [(sx * 7.8, 13.0, 1.2), (sx * 11.2, 14.8, -2.4), (sx * 10.2, 9.6, -3.2)]
        sc.add_spline_tube(fin, [1.8, 1.9, 1.0], [1.15, 1.2, 0.7], M1, 4, n_rings=10, n_sides=6)
    # Central serrated brass dragon-crest nose ridge & blazing fiery-amber T-visor
    sc.add_crystal_prism((0.0, 18.2, 4.2), (0.0, 0.90, 0.44), 7.4, 2.4, M2, 5, n_sides=4)
    sc.sculpt_capsule((-5.0, 13.0, 8.1), (5.0, 13.0, 8.1), 1.55, 1.55, M3, 6)
    sc.sculpt_capsule((0.0, 9.0, 8.2), (0.0, 13.6, 8.2), 1.3, 1.3, M3, 7)
    sc.add_faceted_gem((0.0, 17.6, 7.6), (2.3, 2.8, 1.7), M3, 8, n_sides=6)


def _sculpt_sky_captain_tricorne_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sky-Captain Mahogany & Brass Tricorne Hat with non-emissive cloud-silk lapel & sighting monocle."""
    sc.sculpt_ellipsoid((0.0, 11.0, 0.0), (7.6, 7.0, 7.6), M4, 1, relief=RELIEF_FLUTED_ARMOR)
    # Bold three-cornered upturned sky-corsair tricorne brim flaring dramatically!
    for ci in range(3):
        ang = ci * math.tau / 3.0 + math.pi / 2.0
        bx, bz = math.cos(ang) * 11.4, math.sin(ang) * 10.0
        flange = [(bx * 0.44, 15.4, bz * 0.44), (bx * 0.88, 17.6, bz * 0.88), (bx, 20.6, bz)]
        sc.add_spline_tube(flange, [3.0, 2.75, 1.4], [1.9, 1.75, 0.95], M1, 2 + ci, n_rings=12, n_sides=8)
    sc.add_ring_torus((0.0, 16.4, 0.0), 8.8, 1.45, M2, 5, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 23.0, 0.0), 6.2, 5.1, M1, 6, flat_caps=True)
    # Non-emissive billowing cloud-silk captain's plume (strictly M5, NEVER M3!)
    plume = [(5.2, 18.8, 0.6), (9.8, 22.8, -1.2), (10.4, 27.2, -3.6), (6.6, 27.8, -5.0)]
    sc.add_spline_tube(plume, [2.0, 2.35, 1.8, 0.85], [1.2, 1.35, 1.05, 0.55], M5, 7, n_rings=14, n_sides=8, relief=RELIEF_FEATHER_BARBS)
    # Brass skyship chevron hat-clasp + glowing cyan horizon-aiming monocle + right eye slit
    sc.add_beveled_box((0.0, 19.0, 5.8), (4.8, 3.8, 1.8), 0.45, M2, 8)
    sc.add_faceted_gem((0.0, 19.0, 7.0), (1.7, 2.1, 1.4), M3, 9, n_sides=6)
    sc.add_ring_torus((-3.4, 11.8, 7.1), 2.85, 0.92, M2, 10, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-3.4, 11.8, 7.7), (2.2, 2.2, 1.55), M3, 11)
    sc.sculpt_ellipsoid((3.2, 11.8, 7.4), (1.7, 1.15, 1.25), M3, 12)


def _sculpt_cloud_mage_hood_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """High-Contrast Cloud-Mage Pointed Storm-Hood (non-emissive M1/M4 cloth) with brass barometer brow."""
    # Layered sky-blue & ivory pointed cumulus archmage hood (100% non-emissive M1/M4!)
    sc.sculpt_ellipsoid((0.0, 11.6, -0.4), (8.2, 7.8, 8.2), M1, 1, relief=RELIEF_BROCADE)
    hood_tip = [(0.0, 16.4, -1.0), (0.0, 21.4, -3.4), (0.0, 26.2, -6.2), (0.0, 27.2, -9.2)]
    sc.add_spline_tube(hood_tip, [6.2, 4.4, 2.3, 0.9], [5.8, 4.0, 2.1, 0.85], M1, 2, n_rings=16, n_sides=10, relief=RELIEF_BROCADE)
    # Bright ivory-cloud trim rim framing the face opening so silhouette never goes dark-on-dark!
    sc.add_ring_torus((0.0, 12.0, 4.6), 6.8, 1.55, M4, 3, rot_mat=rot_x(12.0), n_seg=18, n_sides=8)
    # Ornate gilded brass barometer crescent crown spanning the upper hood brow
    sc.add_ring_torus((0.0, 16.6, 1.8), 7.8, 1.2, M2, 4, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 4.8, 17.8, 4.2), (sx * 0.34, 0.94, 0.08), 5.6, 1.45, M2, 5, n_sides=4)
    # Focal glowing cyan storm-crystal brow gem & luminous twin mage eyes inside the hood!
    sc.add_faceted_gem((0.0, 18.6, 5.8), (2.4, 3.2, 1.8), M3, 6, n_sides=6)
    for ex in (-2.9, 2.9):
        sc.sculpt_ellipsoid((ex, 12.2, 7.4), (2.05, 1.35, 1.45), M3, 7)


def _sculpt_zephyr_falconer_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Brass Sky-Falconer Helm with sculpted eagle-beak visor & swept non-emissive ivory wing-plumes."""
    sc.sculpt_ellipsoid((0.0, 12.4, 0.0), (8.0, 7.8, 8.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 8.2, 0.0), 7.2, 7.8, M4, 2, flat_caps=True)
    # Sculpted curved brass falcon-beak brow shield jutting proudly over the forehead
    beak = [(0.0, 17.2, 4.8), (0.0, 15.8, 8.6), (0.0, 13.0, 10.6)]
    sc.add_spline_tube(beak, [3.1, 2.4, 1.05], [2.6, 1.9, 0.85], M2, 3, n_rings=12, n_sides=8)
    # Swept twin non-emissive ivory-white falcon wing-crests fanning off both temples (strictly M5 + M2!)
    for sx in (-1.0, 1.0):
        wing_upper = [(sx * 6.2, 15.6, 1.2), (sx * 10.8, 20.8, -1.2), (sx * 12.2, 26.2, -3.4)]
        sc.add_spline_tube(wing_upper, [2.2, 2.35, 0.95], [1.25, 1.35, 0.6], M5, 4, n_rings=14, n_sides=8, relief=RELIEF_FEATHER_BARBS)
        wing_lower = [(sx * 6.8, 13.2, 0.4), (sx * 10.8, 16.4, -2.0), (sx * 11.4, 20.6, -3.8)]
        sc.add_spline_tube(wing_lower, [1.85, 1.95, 0.85], [1.1, 1.15, 0.55], M2, 5, n_rings=12, n_sides=8)
        # Keen glowing amber falcon-sight eyes flanking the beak bridge
        sc.sculpt_ellipsoid((sx * 3.5, 12.8, 7.5), (2.05, 1.3, 1.45), M3, 6)
    sc.add_faceted_gem((0.0, 19.0, 5.6), (2.4, 3.0, 1.8), M3, 7, n_sides=6)


def _sculpt_gale_glider_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aerodynamic Swept-Back Aviator Stealth Mask & High Wind-Collar with violet night-flight goggles."""
    # Sleek wind-tunnel teardrop indigo cowl swept dynamically backward
    sc.sculpt_ellipsoid((0.0, 12.6, -0.8), (7.8, 7.6, 8.8), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    aero = [(0.0, 16.6, -2.2), (0.0, 19.6, -6.2), (0.0, 21.8, -10.2)]
    sc.add_spline_tube(aero, [4.6, 3.2, 1.2], [4.2, 2.8, 1.0], M1, 2, n_rings=12, n_sides=8)
    # High upturned non-emissive wind-deflector storm collar cradling jaw & cheeks (M4)
    collar = [(-8.6, 12.6, -1.0), (-7.8, 7.2, 2.6), (0.0, 5.2, 6.2), (7.8, 7.2, 2.6), (8.6, 12.6, -1.0)]
    sc.add_spline_tube(collar, [2.0, 2.4, 2.6, 2.4, 2.0], [1.45, 1.75, 1.9, 1.75, 1.45], M4, 3, n_rings=18, n_sides=8)
    # Swept silver aerodynamic side-stabilizer fins
    for sx in (-1.0, 1.0):
        fin = [(sx * 6.8, 14.8, 0.2), (sx * 10.6, 18.2, -3.2), (sx * 9.8, 22.8, -6.2)]
        sc.add_spline_tube(fin, [1.65, 1.85, 0.85], [1.05, 1.15, 0.55], M2, 4, n_rings=12, n_sides=6)
    # Angled silver-rimmed dual night-glider goggles (lenses on M3)
    for gx in (-3.4, 3.4):
        sc.add_ring_torus((gx, 13.4, 7.2), 2.7, 0.9, M2, 5, rot_mat=rot_z(-12.0 if gx < 0 else 12.0), n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((gx, 13.4, 7.8), (2.1, 1.8, 1.45), M3, 6)
    sc.add_faceted_gem((0.0, 17.6, 6.4), (1.9, 2.2, 1.5), M3, 7, n_sides=6)


def _sculpt_skybastion_crest_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ivory & Solar-Gold Sky-Bastion Sallet Greathelm with soaring sun-compass crest & armored bevor."""
    sc.sculpt_ellipsoid((0.0, 13.0, -0.2), (8.4, 8.2, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Heavy armored sky-citadel bevor chin guard & swept sallet neck-tail
    sc.add_beveled_box((0.0, 7.4, 3.8), (11.4, 4.8, 7.0), 1.0, M4, 2, top_scale=0.86)
    sc.add_beveled_box((0.0, 10.6, -7.2), (10.6, 4.4, 5.4), 0.9, M1, 3, rot_mat=rot_x(-22.0))
    # Soaring gilded solar-compass bastion crest fin + flanking upright shield-wings
    sc.add_beveled_box((0.0, 22.4, 0.4), (3.4, 9.2, 10.6), 0.75, M2, 4, top_scale=0.72)
    sc.add_ring_torus((0.0, 22.8, 4.4), 3.8, 0.95, M2, 5, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 5.4), (2.4, 2.6, 1.7), M3, 6, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 6.8, 17.6, 1.2), (sx * 0.25, 0.96, 0.10), 6.8, 1.75, M2, 7, n_sides=4)
    # Blazing golden sky-bastion visor slit
    sc.sculpt_capsule((-5.2, 13.2, 7.9), (5.2, 13.2, 7.9), 1.5, 1.5, M3, 8)


def _sculpt_windchime_maestro_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sky-Maestro Harp-Diadem Helm with rose-gold acoustic arch & hanging tubular brass wind-chimes."""
    sc.sculpt_ellipsoid((0.0, 12.0, 0.0), (7.8, 7.4, 7.8), M1, 1, relief=RELIEF_HARLEQUIN)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.0, 0.0), 7.2, 7.4, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 16.0, 0.4), 8.0, 1.35, M2, 3, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    # Twin curved rose-gold lyre-arch crown arms rising gracefully above the brow
    for sx in (-1.0, 1.0):
        arch = [(sx * 3.4, 17.0, 1.2), (sx * 8.6, 20.6, 0.8), (sx * 9.8, 25.6, 0.2), (sx * 5.6, 27.0, 0.2)]
        sc.add_spline_tube(arch, [1.85, 1.95, 1.6, 1.0], [1.4, 1.5, 1.2, 0.8], M2, 4, n_rings=16, n_sides=8)
        # Graduated miniature tubular wind-chime pipes suspended cleanly beside both temples!
        for ci, (dx, clen) in enumerate([(8.4, 7.4), (10.4, 5.6)]):
            sc.sculpt_capsule((sx * dx, 14.8, 0.8), (sx * dx, 14.8 - clen, 0.8), 1.05, 1.05, M2 if ci == 0 else M4, 5 + ci, flat_caps=True)
            sc.sculpt_ellipsoid((sx * dx, 14.4 - clen, 0.8), (1.15, 1.15, 1.15), M3, 7)
    # Central luminous rose-magenta harmonic crystal & glowing acoustic visor strip
    sc.add_faceted_gem((0.0, 21.8, 1.8), (3.1, 3.9, 2.3), M3, 8, n_sides=8)
    sc.sculpt_capsule((-4.6, 12.2, 7.4), (4.6, 12.2, 7.4), 1.35, 1.35, M3, 9)


def _sculpt_high_altitude_respirator_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pressurized High-Altitude Brass Respirator Hood with twin cheek filter canisters & lime goggles."""
    sc.sculpt_ellipsoid((0.0, 13.0, -0.4), (8.0, 8.2, 8.0), M4, 1, relief=RELIEF_BONE_VEIN)
    # Riveted brass storm-dome cap & overhead pressure-equalizer tube
    sc.sculpt_ellipsoid((0.0, 18.2, -0.4), (7.8, 4.4, 7.8), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 17.6, -0.2), 8.2, 1.15, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Central pressurized brass snout-regulator + twin angled cylindrical cheek filter canisters!
    sc.sculpt_capsule((0.0, 9.6, 5.4), (0.0, 8.0, 10.6), 3.1, 2.7, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 8.2, 10.6), 2.8, 0.78, M1, 5, n_seg=14, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 8.6, 5.8), (sx * 8.6, 7.2, 8.8), 2.4, 2.6, M1, 6, flat_caps=True)
        sc.add_ring_torus((sx * 8.4, 7.3, 8.6), 2.7, 0.72, M2, 7, rot_mat=rot_y(sx * 46.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 9.2, 7.0, 9.2), (1.5, 1.5, 1.5), M3, 8)
    # Thick glowing emerald-lime pressurized optical goggles
    for gx in (-3.6, 3.6):
        sc.add_ring_torus((gx, 13.8, 6.8), 2.85, 0.95, M2, 9, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((gx, 13.8, 7.5), (2.25, 2.25, 1.65), M3, 10)
    sc.add_faceted_gem((0.0, 21.8, 2.4), (2.1, 2.4, 1.8), M3, 11, n_sides=6)


def _sculpt_sky_observatory_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Brass Sky-Observatory Meridian Crown Helm with arched compass dome & luminous horizon clock-dial."""
    sc.sculpt_ellipsoid((0.0, 11.6, 0.0), (8.2, 7.4, 8.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.2, 0.0), 7.6, 8.0, M4, 2, flat_caps=True)
    # Stepped brass observatory dome gallery + arched graduated meridian bridge crowning the top!
    sc.add_ring_torus((0.0, 16.4, 0.0), 8.2, 1.3, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    meridian = [(-7.4, 16.4, 0.0), (-5.2, 23.4, 0.0), (0.0, 26.6, 0.0), (5.2, 23.4, 0.0), (7.4, 16.4, 0.0)]
    sc.add_spline_tube(meridian, [1.65, 1.75, 1.9, 1.75, 1.65], [1.35, 1.45, 1.6, 1.45, 1.35], M2, 4, n_rings=20, n_sides=8)
    sc.add_crystal_prism((0.0, 26.4, 0.0), (0.0, 1.0, 0.0), 3.6, 1.65, M2, 5, n_sides=4)
    # Glowing cyan horizon-chronometer brow dial + brass cross-hands
    sc.add_ring_torus((0.0, 19.2, 4.4), 4.2, 1.05, M2, 6, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 19.2, 4.8), (3.25, 3.25, 1.65), M3, 7)
    sc.sculpt_capsule((0.0, 19.2, 6.3), (0.0, 21.8, 6.3), 0.62, 0.55, M1, 8)
    sc.sculpt_capsule((0.0, 19.2, 6.3), (2.3, 19.8, 6.3), 0.62, 0.55, M1, 9)
    # Twin side brass plumb-bobs & glowing horizon visor slit
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 8.8, 15.6, 0.4), (sx * 8.8, 9.4, 0.4), 0.85, 0.85, M2, 10)
        sc.add_faceted_gem((sx * 8.8, 8.2, 0.4), (1.85, 2.2, 1.85), M3, 11, n_sides=6)
    sc.sculpt_capsule((-4.8, 11.8, 7.6), (4.8, 11.8, 7.6), 1.4, 1.4, M3, 12)


# ==============================================================================
# 30 BESPOKE 3D SKYSHIP & TEMPEST SKY ACCESSORY & WING SCULPTORS
# (ZERO FORBIDDEN SHAPES · ZERO GLOWING CLOTH/FEATHERS/SAILS · MAX 1 RING!)
# ==============================================================================

def _sculpt_brass_aviator_goggles(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Chunky leather-strapped brass skyship aviator goggles with flip-down amber rangefinder loupe."""
    strap = [(-10.8, 13.6, -2.4), (-6.8, 19.0, 0.6), (0.0, 19.8, 1.8), (6.8, 19.0, 0.6), (10.8, 13.6, -2.4)]
    sc.add_spline_tube(strap, [1.85, 2.3, 2.4, 2.3, 1.85], [1.5, 1.85, 1.95, 1.85, 1.5], M4, 1, n_rings=18, n_sides=8)
    # Bolted brass brow bridge & nose-pad leather arch
    sc.add_beveled_box((0.0, 17.6, 2.2), (9.4, 2.8, 3.2), 0.6, M2, 2)
    sc.add_beveled_box((0.0, 7.2, 1.4), (8.6, 2.8, 3.2), 0.65, M4, 3)
    # Left wide riveted brass ocular ring + right stepped telephoto loupe cylinder with proud cyan glass lenses!
    sc.add_ring_torus((-4.8, 12.8, 2.8), 4.5, 1.35, M1, 4, n_seg=18, n_sides=6)
    sc.add_ring_torus((-4.8, 12.8, 4.0), 4.2, 0.85, M2, 5, n_seg=18, n_sides=6)
    sc.add_faceted_gem((-4.8, 12.8, 5.0), (3.65, 3.65, 2.45), M3, 6, n_sides=8)
    sc.add_ring_torus((4.8, 12.8, 2.4), 4.3, 1.25, M1, 7, n_seg=18, n_sides=6)
    sc.add_ring_torus((4.8, 12.8, 4.4), 4.4, 1.15, M2, 8, n_seg=18, n_sides=6)
    sc.add_faceted_gem((4.8, 12.8, 5.8), (3.55, 3.55, 2.55), M3, 9, n_sides=8)
    # Side brass flip-hinge wing-nut & glowing rangefinder indicator prism on upper right rim
    sc.add_ring_torus((8.8, 17.2, 4.2), 2.3, 0.8, M2, 10, rot_mat=rot_y(42.0), n_seg=12, n_sides=6)
    sc.add_faceted_gem((0.0, 17.8, 4.0), (1.7, 1.7, 1.5), M3, 11, n_sides=6)


def _sculpt_twin_turbine_rigger_belt(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy aviator utility belt mounting twin angled copper wind-turbines & barometer gauge buckle."""
    sc.add_beveled_box((0.0, 12.6, -1.2), (22.6, 7.2, 4.0), 0.9, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-11.0, 16.0, 0.8), (11.0, 16.0, 0.8), 1.05, 1.05, M2, 2)
    sc.sculpt_capsule((-11.0, 9.2, 0.8), (11.0, 9.2, 0.8), 1.05, 1.05, M2, 3)
    # Twin ducted brass hip wind-turbines with crossed rotor-vanes & glowing amber intakes!
    for sx in (-8.2, 8.2):
        sc.add_ring_torus((sx, 12.6, 2.4), 4.1, 1.25, M1, 4, n_seg=16, n_sides=6)
        sc.sculpt_capsule((sx - 3.0, 12.6, 2.6), (sx + 3.0, 12.6, 2.6), 0.85, 0.85, M2, 5)
        sc.sculpt_capsule((sx, 9.6, 2.6), (sx, 15.6, 2.6), 0.85, 0.85, M2, 6)
        sc.sculpt_ellipsoid((sx, 12.6, 3.2), (2.2, 2.2, 1.8), M3, 7)
    # Tall octagonal riveted brass barometer gauge buckle crowning the center
    sc.add_beveled_box((0.0, 13.0, 2.2), (7.6, 10.6, 3.6), 0.85, M2, 8, top_scale=0.84)
    sc.add_ring_torus((0.0, 13.0, 4.0), 3.3, 0.85, M1, 9, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 13.0, 4.3), (2.6, 2.6, 1.5), M3, 10)
    sc.sculpt_capsule((0.0, 13.0, 5.6), (1.8, 14.6, 5.6), 0.55, 0.45, M4, 11)


def _sculpt_skyship_grappling_winch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Compact hand-cranked brass skyship cable-winch drum firing a 3-pronged iron grappling hook."""
    # Chunky brass cable drum & side flange plates on lower-left
    sc.sculpt_capsule((-5.2, 8.2, -3.6), (-5.2, 8.2, 3.6), 5.2, 5.2, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sz in (-3.6, 3.6):
        sc.add_ring_torus((-5.2, 8.2, sz), 5.8, 1.25, M2, 2, n_seg=16, n_sides=6)
    # Wound copper cable coils + hand crank lever extending down-left
    for sz in (-2.0, 0.0, 2.0):
        sc.add_ring_torus((-5.2, 8.2, sz), 5.3, 0.85, M4, 3, n_seg=16, n_sides=6)
    sc.sculpt_capsule((-5.2, 8.2, 4.2), (-10.6, 4.2, 4.6), 1.25, 1.1, M2, 4)
    sc.sculpt_ellipsoid((-11.2, 3.8, 4.8), (1.8, 1.8, 1.8), M1, 5)
    # Diagonal glowing thunder-clutch axle & heavy steel cable feeding up-right to the 3-claw grappling hook!
    sc.add_faceted_gem((-5.2, 8.2, 4.6), (2.6, 2.6, 1.8), M3, 6, n_sides=6)
    sc.sculpt_capsule((-1.4, 11.4, 0.0), (5.4, 18.6, 0.0), 1.75, 1.95, M4, 7)
    sc.add_ring_torus((4.8, 18.0, 0.0), 2.8, 0.95, M3, 8, rot_mat=rot_z(-45.0) @ rot_x(86.0), n_seg=14, n_sides=6)
    # Bold unmistakable 3-fluke folding iron skyship grappling hook jutting up-right!
    sc.add_crystal_prism((5.6, 18.8, 0.0), (0.68, 0.73, 0.0), 8.2, 2.35, M2, 9, n_sides=4)
    for ang_deg in (-56.0, 56.0):
        rm = rot_z(ang_deg)
        p1 = rm @ (4.8, 5.2, 0.0)
        p2 = rm @ (2.2, 8.8, 0.0)
        fluke = [
            (5.4, 18.6, 0.0),
            (5.4 + float(p1[0]), 18.6 + float(p1[1]), 0.0),
            (5.4 + float(p2[0]), 18.6 + float(p2[1]), 0.0),
        ]
        sc.add_spline_tube(fluke, [1.85, 1.75, 0.85], [1.45, 1.35, 0.65], M1, 10, n_rings=12, n_sides=8)


def _sculpt_brass_propeller_glider_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Brass Propeller Glider Wings: stitched non-emissive canvas airfoils, brass spars & twin props."""
    # Riveted central dorsal wing-mount box + glowing cyan Aether hub crystal (ONLY crystal on M3!)
    sc.add_beveled_box((0.0, 14.2, 0.0), (7.6, 10.8, 5.0), 1.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.6, 2.8), 3.3, 0.92, M2, 2, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 14.6, 3.6), (2.7, 3.2, 2.0), M3, 3, n_sides=6)
    for sx in (-1.0, 1.0):
        # Swept brass upper & lower monoplane wing spars
        sc.sculpt_capsule((sx * 2.8, 17.6, 0.0), (sx * 14.8, 25.4, -0.8), 1.65, 1.15, M2, 4)
        sc.sculpt_capsule((sx * 2.8, 11.4, 0.0), (sx * 12.6, 15.2, -0.8), 1.45, 0.95, M2, 5)
        # Non-emissive taut skyship canvas wing-ribs (strictly M5/M1 — ZERO M3 cloth/sails!)
        for pi, (px, py, pw, ph, ang, mat_p) in enumerate([
            (6.4, 18.4, 4.6, 8.2, 28.0, M5),
            (10.6, 20.6, 4.6, 8.8, 30.0, M1),
            (13.8, 17.6, 3.6, 7.2, 22.0, M5),
        ]):
            sc.add_beveled_box(
                (sx * px, py, -0.6), (pw, ph, 1.55), 0.35, mat_p, 6 + pi,
                rot_mat=rot_z(sx * ang), relief=RELIEF_BROCADE,
            )
        # Twin mid-wing mounted brass 4-blade pusher propellers + glowing cyan spinner caps!
        px_hub, py_hub = sx * 9.2, 13.8
        sc.sculpt_capsule((px_hub, py_hub, -1.6), (px_hub, py_hub, 2.6), 1.9, 1.65, M4, 9, flat_caps=True)
        for bi in range(4):
            ba = bi * math.pi * 0.5 + 0.4
            sc.sculpt_capsule(
                (px_hub, py_hub, 1.8),
                (px_hub + math.cos(ba) * 4.4, py_hub + math.sin(ba) * 4.4, 1.8),
                1.05, 0.72, M2, 10, flat_caps=True,
            )
        sc.sculpt_ellipsoid((px_hub, py_hub, 2.8), (1.7, 1.7, 1.5), M3, 11)


def _sculpt_cloud_sail_paraglider_pack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Cloud-Sail Paraglider Pack: arched non-emissive cloud-silk canopy, rigging & amber nozzles."""
    # Compact brass-and-leather dorsal flight harness pack (lower center)
    sc.add_beveled_box((0.0, 9.6, 0.0), (8.6, 9.4, 5.4), 1.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.4, 2.8), 3.1, 0.85, M2, 2, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 10.4, 3.6), (2.4, 2.8, 1.8), M3, 3, n_sides=6)
    # Twin glowing amber lift-stabilizer nozzles below the dorsal harness
    for sx in (-3.2, 3.2):
        sc.sculpt_capsule((sx, 4.6, -0.4), (sx, 8.2, -0.4), 1.85, 1.65, M2, 4, flat_caps=True)
        sc.add_crystal_prism((sx, 4.6, -0.4), (0.0, -1.0, 0.0), 4.0, 1.75, M3, 5, n_sides=6)
    # Billowing arched multi-cell Cloud-Silk Paraglider Canopy spanning proudly overhead (100% non-emissive M5/M1!)
    canopy = [
        (-13.8, 18.8, -0.8),
        (-9.6, 24.4, -0.4),
        (-4.2, 26.8, 0.0),
        (0.0, 27.4, 0.2),
        (4.2, 26.8, 0.0),
        (9.6, 24.4, -0.4),
        (13.8, 18.8, -0.8),
    ]
    sc.add_spline_tube(canopy, [1.8, 2.75, 3.2, 3.3, 3.2, 2.75, 1.8], [2.4, 3.2, 3.6, 3.7, 3.6, 3.2, 2.4], M5, 6, n_rings=24, n_sides=10, relief=RELIEF_BROCADE)
    # Secondary storm-blue lower sail trim band + taut diagonal brass rigging struts connecting harness to canopy!
    trim = [(-12.6, 17.6, 0.2), (-6.8, 22.8, 0.6), (0.0, 24.4, 0.8), (6.8, 22.8, 0.6), (12.6, 17.6, 0.2)]
    sc.add_spline_tube(trim, [1.15, 1.45, 1.55, 1.45, 1.15], [1.1, 1.3, 1.4, 1.3, 1.1], M1, 7, n_rings=18, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 3.2, 13.6, 0.2), (sx * 11.4, 21.8, -0.2), 1.05, 0.9, M2, 8)
        sc.sculpt_capsule((sx * 2.4, 14.0, 0.4), (sx * 5.2, 25.2, 0.2), 0.95, 0.85, M2, 9)


def _sculpt_sky_sextant_compass(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Triangular brass aviation sextant with graduated copper degree arc & glowing horizon prism."""
    apex = (-1.0, 23.6, 0.0)
    left_end = (-10.4, 8.2, 0.0)
    right_end = (9.8, 8.2, 0.0)
    sc.sculpt_ellipsoid(apex, (2.85, 2.85, 2.6), M2, 1)
    sc.add_faceted_gem((-1.0, 23.6, 2.2), (2.4, 2.6, 1.8), M3, 2, n_sides=6)
    sc.sculpt_capsule(apex, left_end, 1.65, 1.65, M1, 3)
    sc.sculpt_capsule(apex, right_end, 1.65, 1.65, M1, 4)
    sc.sculpt_capsule((-6.0, 14.2, -0.4), (5.2, 14.2, -0.4), 1.4, 1.4, M4, 5)
    arc_pts = [(-11.0, 8.6, 0.0), (-6.0, 5.4, 0.0), (-0.4, 4.2, 0.0), (5.4, 5.4, 0.0), (10.2, 8.6, 0.0)]
    sc.add_spline_tube(arc_pts, [2.15, 2.4, 2.5, 2.4, 2.15], [1.55, 1.7, 1.8, 1.7, 1.55], M2, 6, n_rings=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Swinging vernier index arm & horizon optical scope barrel
    sc.sculpt_capsule(apex, (3.8, 5.0, 1.2), 1.3, 1.15, M1, 7)
    sc.add_beveled_box((3.8, 5.0, 1.4), (3.6, 2.6, 2.2), 0.5, M4, 8)
    sc.sculpt_capsule((-10.2, 15.8, 1.8), (8.2, 19.8, 1.8), 2.15, 2.75, M1, 9, flat_caps=True)
    sc.add_ring_torus((6.6, 19.4, 1.8), 2.95, 0.85, M2, 10, rot_mat=rot_y(82.0) @ rot_x(-14.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((8.0, 19.8, 1.8), (0.96, 0.24, 0.10), 4.2, 2.25, M3, 11, n_sides=6)


def _sculpt_pocket_barometer_watch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Open-lid brass skyship altitude barometer watch with upper bail crown & dual pressure ports."""
    # Main heavy brass barometer drum casing + twin lower brass air-intake manifold valves
    sc.sculpt_ellipsoid((0.0, 11.4, -0.4), (8.8, 8.8, 3.8), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 11.4, 0.8), 8.6, 1.45, M2, 2, n_seg=20, n_sides=8)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 3.6, 0.0), (sx, 6.2, 0.0), 1.65, 1.5, M2, 3, flat_caps=True)
    # Top winding stem & pocket-chain bail bow
    sc.sculpt_capsule((0.0, 19.6, 0.0), (0.0, 22.8, 0.0), 2.0, 1.6, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 24.4, 0.0), 2.8, 0.92, M2, 5, n_seg=16, n_sides=6)
    # Flipped-open hinged brass protective lid angled boldly up-left (unmistakable pocket barometer!)
    sc.sculpt_ellipsoid((-7.8, 19.8, 1.8), (6.4, 6.4, 1.6), M2, 6, local_rot=rot_y(44.0) @ rot_z(34.0))
    sc.add_ring_torus((-7.8, 19.8, 2.0), 6.2, 0.95, M4, 7, rot_mat=rot_y(44.0) @ rot_z(34.0), n_seg=16, n_sides=6)
    # Luminous cyan barometric pressure dial face + crisp crossing dark-steel pressure hands
    sc.sculpt_ellipsoid((0.0, 11.4, 2.5), (6.5, 6.5, 1.7), M3, 8)
    sc.sculpt_capsule((0.0, 11.4, 4.2), (0.0, 16.4, 4.2), 0.72, 0.55, M4, 9)
    sc.sculpt_capsule((0.0, 11.4, 4.2), (4.6, 13.0, 4.2), 0.72, 0.55, M4, 10)
    sc.sculpt_ellipsoid((0.0, 11.4, 4.4), (1.35, 1.35, 1.15), M2, 11)


def _sculpt_riveted_brass_skygauntlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Articulated riveted brass skyship engineer gauntlet with splayed armored fingers, thumb & wrist gauge."""
    # Flared armored aviator cuff & forearm vambrace
    sc.sculpt_capsule((-1.0, 3.6, 0.0), (-0.4, 11.4, 0.0), 5.6, 4.8, M4, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-0.9, 5.2, 0.0), 5.9, 1.2, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-0.5, 11.2, 0.0), 5.2, 1.05, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Chunky riveted brass backhand metacarpal plate + articulated armored thumb jutting out-left!
    sc.add_beveled_box((0.2, 15.2, 0.4), (10.4, 6.4, 5.6), 1.25, M1, 4, rot_mat=rot_z(-4.0), relief=RELIEF_FLUTED_ARMOR)
    thumb = [(-4.4, 13.8, 1.2), (-8.4, 16.4, 2.0), (-8.8, 20.6, 2.2)]
    sc.add_spline_tube(thumb, [2.1, 1.9, 1.25], [1.75, 1.6, 1.05], M2, 5, n_rings=10, n_sides=8)
    # Four articulated curved brass gauntlet fingers rising clearly above the armored knuckles!
    for fi, (fx, fh) in enumerate([(-3.2, 24.4), (-0.8, 25.8), (1.8, 25.2), (4.2, 23.2)]):
        finger = [(fx, 17.8, 0.6), (fx + 0.3, (17.8 + fh) * 0.52, 1.8), (fx + 0.4, fh, 0.6)]
        sc.add_spline_tube(finger, [1.55, 1.4, 1.05], [1.4, 1.25, 0.95], M1 if fi % 2 == 0 else M2, 6 + fi, n_rings=10, n_sides=8)
    # Glowing amber wrist pressure-gauge dial + glowing knuckle rivet-bar across backhand!
    sc.add_ring_torus((-0.6, 8.4, 4.6), 3.0, 0.9, M2, 10, n_seg=16, n_sides=6)
    sc.add_faceted_gem((-0.6, 8.4, 5.4), (2.4, 2.4, 1.8), M3, 11, n_sides=8)
    sc.sculpt_capsule((-3.6, 17.2, 3.2), (4.0, 17.2, 3.2), 1.2, 1.2, M3, 12)


def _sculpt_propeller_spur_skyboots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """High-laced aviator leather-and-brass flight boot fitted with a twin-blade heel propeller."""
    sc.add_beveled_box((4.0, 4.0, 0.0), (13.6, 2.8, 7.2), 0.7, M4, 1)
    sc.sculpt_ellipsoid((5.4, 6.6, 0.0), (6.8, 3.3, 4.3), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((1.8, 6.6, 0.0), (2.0, 21.0, 0.0), 3.7, 4.2, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry in (10.6, 15.4, 20.0):
        sc.add_ring_torus((2.0, ry, 0.0), 4.5, 1.05, M2, 4, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Swept aerodynamic brass ankle winglet fins + rear horizontal heel turbine-propeller!
    for fi, (y0, x1, y1, mat_w) in enumerate([(16.0, -9.8, 24.0, M2), (12.2, -10.4, 16.4, M1)]):
        wing = [(-1.4, y0, 0.0), (-5.8, (y0 + y1) * 0.5 + 1.0, 0.0), (x1, y1, 0.0)]
        sc.add_spline_tube(wing, [2.0, 1.85, 0.85], [1.15, 1.0, 0.55], mat_w, 5 + fi, n_rings=12, n_sides=8)
    # Glowing cyan rear jet-propeller intake & spinning brass cross-blades
    sc.sculpt_capsule((-2.2, 8.2, 0.0), (-6.8, 7.6, 0.0), 2.3, 2.6, M2, 7, flat_caps=True)
    sc.add_crystal_prism((-6.8, 7.6, 0.0), (-0.95, -0.30, 0.0), 5.2, 2.0, M3, 8, n_sides=6)
    sc.sculpt_ellipsoid((5.6, 13.4, 3.8), (1.7, 2.2, 1.4), M3, 9)


def _sculpt_storm_anchor_heels(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy storm-deck iron-and-brass armored deck boot with serrated cleats & hydraulic heel strut."""
    sc.sculpt_capsule((0.8, 6.8, 0.0), (0.4, 21.4, 0.0), 4.2, 4.5, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((4.8, 6.6, 0.0), (7.6, 3.9, 4.8), M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Heavy serrated storm-anchor sole plate with deck-gripping iron cleats
    sc.add_beveled_box((4.4, 3.6, 0.0), (14.4, 3.0, 8.4), 0.7, M4, 3)
    for cx in (-1.0, 3.4, 7.8):
        sc.add_crystal_prism((cx, 2.8, 0.0), (0.0, -1.0, 0.0), 2.4, 1.35, M2, 4, n_sides=4)
    sc.sculpt_capsule((-1.8, 4.4, 4.2), (10.4, 4.4, 4.2), 1.05, 1.05, M3, 5)
    sc.add_ring_torus((0.4, 20.4, 0.0), 5.1, 1.35, M2, 6, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Rear brass hydraulic deck-anchor shock piston + blazing amber stabilizer lamp
    sc.sculpt_capsule((-4.8, 8.8, 0.0), (-4.8, 18.6, 0.0), 2.4, 2.2, M2, 7, flat_caps=True)
    sc.sculpt_ellipsoid((-4.8, 13.8, 2.2), (1.95, 2.7, 1.8), M3, 8)


def _sculpt_hullplate_ram_buckler(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled 3/4 pointed skyship prow hull-plate buckler with bolted keel-rib & steel ramming prow."""
    rm = rot_y(28.0) @ rot_x(-6.0)
    sc.add_faceted_gem((-3.0, 13.4, 0.0), (9.4, 12.2, 3.4), M1, 1, rot_mat=rm, n_sides=4)
    sc.add_ring_torus((-2.4, 13.4, 0.8), 9.0, 1.75, M2, 2, rot_mat=rm, n_seg=4, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((-2.6, 22.4, 0.4), (0.12, 0.98, 0.14), 4.4, 2.3, M2, 3, n_sides=4)
    sc.add_crystal_prism((-2.6, 4.4, 0.4), (0.12, -0.98, 0.14), 4.4, 2.3, M2, 4, n_sides=4)
    # Glowing amber lightning-keel strips flanking the protruding skyship ramming prow
    for ang in (0.0, math.pi / 2.0, math.pi, 3.0 * math.pi / 2.0):
        p0 = rm @ (math.cos(ang) * 2.2, math.sin(ang) * 2.6, 2.3)
        p1 = rm @ (math.cos(ang) * 6.8, math.sin(ang) * 8.4, 1.9)
        sc.sculpt_capsule(
            (-2.0 + float(p0[0]), 13.4 + float(p0[1]), float(p0[2])),
            (-2.0 + float(p1[0]), 13.4 + float(p1[1]), float(p1[2])),
            1.45, 1.15, M3, 5,
        )
    sc.add_ring_torus((-0.4, 13.4, 2.2), 4.0, 1.3, M4, 6, rot_mat=rm, n_seg=6, n_sides=6)
    sdir = rm @ (0.0, 0.0, 1.0)
    sc.add_crystal_prism(
        (0.0, 13.4, 2.6),
        (float(sdir[0]), float(sdir[1]), float(sdir[2])),
        11.6, 3.3, M2, 7, n_sides=4, tip_frac=0.54,
    )


def _sculpt_tempest_bulkhead_aegis(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall hexagonal riveted skyship bulkhead tower shield with bolted storm-porthole beacon."""
    sc.add_beveled_box((0.0, 13.0, 0.0), (15.8, 20.6, 4.4), 1.5, M1, 1, top_scale=0.86, relief=RELIEF_FLUTED_ARMOR)
    # Upper armored storm-visor brow hood & reinforced bottom deck keel-plate
    sc.add_beveled_box((0.0, 22.8, 0.6), (13.6, 3.2, 4.8), 0.75, M2, 2)
    sc.add_beveled_box((0.0, 3.4, 0.6), (16.4, 2.8, 4.2), 0.75, M4, 3)
    # Corner bolted brass rivets & vertical glowing cyan condenser tubes
    for sx in (-5.4, 5.4):
        sc.sculpt_capsule((sx, 5.8, 2.4), (sx, 20.4, 2.4), 1.05, 1.05, M3, 4)
        for ry in (6.4, 19.8):
            sc.sculpt_ellipsoid((sx, ry, 2.8), (1.45, 1.45, 1.15), M2, 5)
    # Central thick bolted brass skyship porthole boss housing a bright cyan storm-lamp!
    sc.add_ring_torus((0.0, 13.2, 2.8), 5.0, 1.35, M2, 6, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 13.2, 3.6), (3.6, 3.6, 2.1), M3, 7)


def _sculpt_copper_arrester_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Layered angled aviator shoulder pauldron crowned by a forked copper lightning-arrester mast."""
    rm = rot_z(-24.0)
    sc.sculpt_ellipsoid((-1.8, 17.0, -0.2), (8.8, 5.2, 7.6), M1, 1, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-7.6, 20.4, 0.2), (3.4, 6.0, 7.2), 0.75, M2, 2, rot_mat=rot_z(18.0))
    # Cascading angled articulated brass shoulder lames draping down-right
    sc.sculpt_ellipsoid((1.8, 11.8, 0.4), (8.2, 4.0, 6.8), M4, 3, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((1.8, 11.0, 0.6), 7.8, 1.15, M2, 4, rot_mat=rm @ rot_x(84.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((4.6, 6.6, 1.0), (6.6, 3.4, 5.6), M1, 5, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((4.6, 5.8, 1.0), 6.2, 1.0, M2, 6, rot_mat=rm @ rot_x(84.0), n_seg=16, n_sides=6)
    # Upright forked copper lightning-arrester spire & insulator coils projecting off the upper ridge!
    sc.sculpt_capsule((1.8, 19.0, 0.0), (4.6, 26.8, 0.0), 1.65, 1.1, M2, 7)
    for t in (0.35, 0.68):
        sc.add_ring_torus((1.8 + 2.8 * t, 19.0 + 7.8 * t, 0.0), 2.5, 0.72, M4, 8, rot_mat=rot_z(-20.0) @ rot_x(86.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((4.8, 27.4, 0.0), (2.2, 2.4, 2.2), M3, 9, n_sides=6)
    # Central glowing cyan lightning-coil boss on the outer lame
    sc.add_ring_torus((0.8, 13.2, 6.0), 3.7, 1.05, M2, 10, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.8, 13.2, 7.0), (2.9, 2.9, 2.0), M3, 11, n_sides=8)


def _sculpt_storm_capacitor_bracer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored copper-and-slate forearm vambrace wrapped in triple helical thunder-induction coils."""
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 21.4, 0.0), 6.0, 5.0, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry, rr in ((6.0, 6.3), (19.6, 5.3)):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.15, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    coil = [
        (-5.6, 7.4, 2.0), (0.0, 9.8, 6.1), (5.6, 12.4, 2.0),
        (0.0, 15.0, -5.6), (-5.4, 17.6, 1.8), (0.0, 19.6, 5.5),
    ]
    sc.add_spline_tube(coil, [1.45] * 6, [1.35] * 6, M2, 3, n_rings=24, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.2, 11.4, 0.0), (sx * 8.6, 16.4, 0.0), 1.85, 1.45, M4, 4, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 8.8, 16.8, 0.0), (1.75, 1.75, 1.75), M3, 5)
    sc.add_faceted_gem((0.0, 13.0, 5.9), (3.1, 4.8, 2.2), M3, 6, n_sides=6)


def _sculpt_altitude_manifold_pack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin vertical riveted brass pressure-tanks joined by curved manifold pipes & central sight-glass."""
    sc.add_beveled_box((0.0, 5.4, 0.0), (16.4, 3.6, 6.0), 0.85, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    # Twin tall vertical brass pressure cylinders with bolted steel hoops
    for sx in (-6.0, 6.0):
        sc.sculpt_capsule((sx, 6.8, 0.0), (sx, 22.2, 0.0), 3.6, 3.4, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (9.6, 14.8, 20.0):
            sc.add_ring_torus((sx, ry, 0.0), 3.8, 0.8, M2, 3, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((sx, 23.2, 0.0), (2.4, 1.7, 2.4), M2, 4)
    # Curved overhead copper equalizer bridge pipe + central glowing cyan Aether sight-glass tube!
    bridge = [(-6.0, 23.6, 0.0), (-3.0, 26.4, 0.0), (3.0, 26.4, 0.0), (6.0, 23.6, 0.0)]
    sc.add_spline_tube(bridge, [1.35] * 4, [1.35] * 4, M2, 5, n_rings=14, n_sides=8)
    sc.sculpt_capsule((0.0, 7.2, 1.4), (0.0, 20.8, 1.4), 2.55, 2.55, M3, 6, flat_caps=True)
    for ry in (9.8, 14.2, 18.6):
        sc.add_ring_torus((0.0, ry, 1.4), 2.85, 0.65, M4, 7, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)


def _sculpt_stormdragon_claw_emblem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Three curved steel-and-brass storm-dragon talons clutching a faceted blazing amber lightning crystal."""
    # Heavy sculpted wrist-mount base bar
    sc.add_beveled_box((0.0, 6.4, 0.0), (14.6, 4.8, 5.2), 1.0, M4, 1, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 8.8, 0.0), 6.2, 1.3, M2, 2, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    # Three massive curved armored Storm-Dragon talons arching inward around the blazing amber core!
    for idx, (x0, x1, y1, x2, y2, z_off) in enumerate([
        (-5.6, -10.4, 14.4, -4.8, 25.2, 0.8),
        (0.0, 0.0, 16.4, 0.0, 26.8, -3.4),
        (5.6, 10.4, 14.4, 4.8, 25.2, 0.8),
    ]):
        claw = [(x0, 7.6, z_off), (x1, y1, z_off + 0.4), (x2, y2, z_off + 1.4)]
        sc.add_spline_tube(claw, [2.4, 2.15, 0.9], [1.9, 1.7, 0.75], M1 if idx != 1 else M2, 3 + idx, n_rings=16, n_sides=8, relief=RELIEF_SCALES)
    # Large radiant faceted amber tempest crystal held tightly inside the talons
    sc.add_faceted_gem((0.0, 15.8, 1.6), (5.2, 6.6, 4.4), M3, 6, n_sides=6)


def _sculpt_horizon_spyglass_sight(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stepped diagonal brass-and-mahogany skyship spyglass with sighting cross-vane & bright lenses."""
    sc.sculpt_capsule((-9.8, 10.2, -2.0), (-4.8, 11.6, -1.0), 2.4, 2.8, M4, 1, flat_caps=True)
    sc.sculpt_ellipsoid((-10.4, 10.0, -2.2), (2.1, 2.1, 2.1), M3, 9)
    sc.sculpt_capsule((-4.8, 11.6, -1.0), (3.4, 14.2, 1.4), 3.0, 3.9, M1, 2, flat_caps=True, relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_capsule((2.8, 14.0, 1.2), (8.6, 15.8, 2.8), 4.0, 5.3, M2, 3, flat_caps=True)
    sc.add_ring_torus((8.6, 15.8, 2.8), 5.4, 1.1, M2, 4, rot_mat=rot_y(66.0) @ rot_x(-14.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((9.4, 16.0, 3.8), (4.0, 4.4, 3.6), M3, 5)
    # Overhead brass windage-elevation turret with glowing horizon reticle crystal & sky-rail clamps
    sc.add_beveled_box((0.4, 17.8, 0.8), (5.4, 3.4, 3.2), 0.65, M2, 6, rot_mat=rot_z(16.0))
    sc.sculpt_capsule((0.4, 19.0, 0.8), (0.4, 22.2, 0.8), 1.45, 1.25, M1, 7, flat_caps=True)
    sc.add_faceted_gem((0.4, 23.0, 0.8), (1.9, 1.9, 1.9), M3, 10, n_sides=6)
    for mx, my, mz in ((-3.4, 8.6, -0.5), (2.0, 10.2, 0.8)):
        sc.add_beveled_box((mx, my, mz), (2.8, 3.6, 3.8), 0.6, M2, 8)


def _sculpt_cumulus_prism_codex_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hexagonal brass-and-sapphire storm-prism talisman frame with twin lightning prongs & azure crystal."""
    # Stepped hexagonal brass arcane containment bezel + upper & lower lightning prongs
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.2, 1.75, M2, 1, n_seg=6, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.0, -0.6), 6.4, 1.2, M1, 2, n_seg=6, n_sides=6)
    for sx in (-1.0, 1.0):
        prong = [(sx * 6.8, 17.6, 0.0), (sx * 10.2, 22.2, 0.0), (sx * 6.4, 26.2, 0.0)]
        sc.add_spline_tube(prong, [1.75, 1.6, 0.9], [1.4, 1.3, 0.75], M2, 3, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 6.8, 9.6, 0.0), (sx * 0.45, -0.89, 0.0), 6.2, 1.75, M4, 4, n_sides=4)
    # Tall radiant faceted storm-cyan hexagonal crystal prism at center
    sc.add_crystal_prism((0.0, 6.4, 0.6), (0.0, 1.0, 0.0), 15.8, 4.4, M3, 5, n_sides=6, tip_frac=0.66)
    sc.add_ring_torus((0.0, 14.0, 0.8), 4.6, 0.95, M2, 6, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)


def _sculpt_zephyr_falcon_mantle_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Draped non-emissive sky-silk mantle collar pinned by a spread-winged brass falcon crest & amber gem."""
    # Draped high-collared non-emissive sky-blue storm-silk mantle (strictly M1/M5, ZERO M3 cloth!)
    cape = [(-10.4, 20.0, -1.0), (-9.4, 11.4, -0.2), (0.0, 4.8, 1.0), (9.4, 11.4, -0.2), (10.4, 20.0, -1.0)]
    sc.add_spline_tube(cape, [2.15, 3.05, 3.45, 3.05, 2.15], [1.55, 2.15, 2.45, 2.15, 1.55], M1, 1, n_rings=22, n_sides=8, relief=RELIEF_BROCADE)
    trim = [(-7.8, 21.6, -0.6), (-5.6, 15.2, 0.6), (0.0, 12.2, 1.4), (5.6, 15.2, 0.6), (7.8, 21.6, -0.6)]
    sc.add_spline_tube(trim, [1.6, 2.0, 2.2, 2.0, 1.6], [1.2, 1.5, 1.65, 1.5, 1.2], M5, 2, n_rings=18, n_sides=8)
    # Sculpted spread-winged brass falcon clasp pinning the throat jewel (non-emissive M2 + M4!)
    for sx in (-1.0, 1.0):
        wing = [(sx * 1.6, 14.0, 2.4), (sx * 6.8, 18.2, 2.6), (sx * 11.0, 16.4, 2.0)]
        sc.add_spline_tube(wing, [1.75, 2.0, 0.95], [1.15, 1.35, 0.65], M2, 3, n_rings=12, n_sides=8, relief=RELIEF_FEATHER_BARBS)
        tail = [(sx * 1.8, 12.6, 2.2), (sx * 4.6, 8.8, 2.2)]
        sc.add_spline_tube(tail, [1.45, 0.9], [1.0, 0.65], M4, 4, n_rings=8, n_sides=6)
    sc.add_faceted_gem((0.0, 13.8, 4.0), (3.2, 4.0, 2.4), M3, 5, n_sides=6)


def _sculpt_cloud_hook_karambit_badge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Swept crescent wind-hook karambit blade crossed with a riveted brass rigging carabiner."""
    # Heavy oval brass skyship rigging carabiner tilted diagonal
    sc.add_ring_torus((-2.8, 14.2, -0.6), 7.6, 1.95, M2, 1, rot_mat=rot_z(24.0), n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-8.2, 17.6, -0.6), (3.6, 4.8, 3.6), 0.7, M4, 2, rot_mat=rot_z(24.0))
    # Razor-swept curved steel sky-hook karambit blade arcing boldly across the carabiner!
    blade = [
        (-8.6, 6.0, 1.4),
        (-2.6, 10.6, 1.6),
        (5.4, 16.2, 1.6),
        (10.6, 22.8, 1.4),
        (6.4, 25.8, 1.2),
    ]
    sc.add_spline_tube(blade, [2.1, 2.55, 2.85, 2.1, 0.9], [1.4, 1.55, 1.6, 1.2, 0.6], M1, 3, n_rings=18, n_sides=8)
    # Finger-loop pommel ring & glowing violet core gem locked at the blade-carabiner junction
    sc.add_ring_torus((-9.4, 5.2, 1.4), 2.5, 0.95, M4, 4, n_seg=14, n_sides=6)
    sc.add_faceted_gem((1.2, 14.2, 3.2), (3.6, 4.2, 2.4), M3, 5, n_sides=6)


def _sculpt_skybastion_sun_kite(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heraldic ivory-and-gold sky-citadel kite shield embossed with compass-star cross & sunburst gem."""
    sc.add_shield_crest((0.0, 13.6, 0.0), 17.6, 22.4, 3.4, 3.0, M1, M2, M3, part_base=1, shape="kite", relief=RELIEF_FLUTED_ARMOR)
    # Raised 4-point solar-compass cross arms bolted across the kite face
    sc.add_beveled_box((0.0, 14.4, 3.0), (3.2, 14.2, 2.2), 0.55, M2, 8)
    sc.add_beveled_box((0.0, 15.8, 3.0), (12.4, 3.0, 2.2), 0.55, M2, 9)
    sc.add_ring_torus((0.0, 15.8, 3.6), 4.2, 0.95, M4, 10, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 15.8, 4.5), (3.1, 3.3, 2.1), M3, 11, n_sides=8)


def _sculpt_brass_windchime_brooch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Arched rose-gold crescent wind-chime hanger bar suspending 5 graduated tubular brass chime pipes."""
    # Upper hanging bail loop + sweeping rose-gold crescent chime suspension arch (NO violin, NO weathervane!)
    sc.add_ring_torus((0.0, 25.2, 0.0), 2.5, 0.88, M2, 1, n_seg=14, n_sides=6)
    arch = [(-10.4, 18.6, 0.0), (-5.6, 22.0, 0.0), (0.0, 23.0, 0.0), (5.6, 22.0, 0.0), (10.4, 18.6, 0.0)]
    sc.add_spline_tube(arch, [1.8, 2.25, 2.5, 2.25, 1.8], [1.45, 1.75, 1.95, 1.75, 1.45], M2, 2, n_rings=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Five graduated hollow-cut brass & ivory wind-chime tubes hanging neatly in an acoustic V-array!
    for idx, (cx, top_y, bot_y, mat_t) in enumerate([
        (-7.6, 18.6, 9.6, M1),
        (-3.8, 20.6, 6.4, M4),
        (0.0, 21.4, 4.2, M1),
        (3.8, 20.6, 6.4, M4),
        (7.6, 18.6, 9.6, M1),
    ]):
        sc.sculpt_capsule((cx, bot_y, 0.0), (cx, top_y, 0.0), 1.45, 1.35, mat_t, 3 + idx, flat_caps=True)
        sc.add_ring_torus((cx, top_y - 1.2, 0.0), 1.65, 0.52, M2, 8, rot_mat=rot_x(86.0), n_seg=12, n_sides=6)
    # Central luminous rose-magenta resonance crystal crown & bottom wind-catcher jewel
    sc.add_faceted_gem((0.0, 22.8, 2.2), (3.0, 3.4, 2.2), M3, 9, n_sides=6)
    sc.add_faceted_gem((0.0, 3.8, 0.8), (2.4, 2.8, 2.0), M3, 10, n_sides=6)


def _sculpt_barometer_elixir_satchel(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Riveted aviator leather belt satchel with brass buckle straps holding 3 glowing storm-elixir vials."""
    # Chunky stitched high-altitude leather belt pouch (NO hanging chained censer, NO chalice!)
    sc.add_beveled_box((0.0, 10.6, -0.4), (17.2, 12.6, 6.4), 1.4, M4, 1, top_scale=0.92, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 15.8, 0.6), (17.8, 4.6, 6.8), 1.0, M1, 2, top_scale=0.94)
    # Twin buckled brass harness straps wrapping vertically around the leather pouch
    for sx in (-5.2, 5.2):
        sc.add_beveled_box((sx, 11.4, 3.0), (2.4, 12.8, 1.8), 0.4, M2, 3)
        sc.add_ring_torus((sx, 11.2, 3.8), 1.9, 0.62, M2, 4, n_seg=12, n_sides=6)
    # Three upright corked glass storm-elixir vials tucked cleanly across the top leather rack!
    for idx, (vx, vy_top) in enumerate([(-5.2, 24.4), (0.0, 26.0), (5.2, 24.4)]):
        sc.sculpt_capsule((vx, 17.4, 0.4), (vx, vy_top - 2.2, 0.4), 2.15, 2.15, M3, 5 + idx, flat_caps=True)
        sc.add_ring_torus((vx, vy_top - 2.2, 0.4), 2.3, 0.62, M2, 8, rot_mat=rot_x(86.0), n_seg=12, n_sides=6)
        sc.sculpt_capsule((vx, vy_top - 2.0, 0.4), (vx, vy_top, 0.4), 1.35, 1.55, M1, 9, flat_caps=True)
    # Central brass barometer medallion emblem on front flap
    sc.add_faceted_gem((0.0, 10.8, 3.8), (2.6, 3.0, 1.8), M3, 10, n_sides=6)


def _sculpt_thunder_coil_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """THE ONLY RING (<=2 cap): Angled heavy steel-and-brass signet topped by jagged thunder-scythe claws."""
    rm = rot_x(26.0) @ rot_y(16.0)
    sc.add_ring_torus((0.0, 10.4, 0.0), 7.6, 2.45, M2, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.4, 0.0), 6.0, 1.15, M4, 2, rot_mat=rm, n_seg=18, n_sides=6)
    # Stepped angular storm-bezel housing twin miniature crossed reaper thunder-sickles
    sc.add_beveled_box((0.0, 18.2, 2.2), (8.4, 5.4, 5.2), 1.0, M1, 3)
    for sx in (-1.0, 1.0):
        claw = [(sx * 3.8, 18.0, 2.4), (sx * 7.8, 21.8, 2.8), (sx * 5.2, 25.8, 3.2)]
        sc.add_spline_tube(claw, [1.55, 1.45, 0.78], [1.2, 1.1, 0.6], M2, 4, n_rings=12, n_sides=6)
    # Faceted glowing violet-thunder soul gem crowning the signet
    sc.add_faceted_gem((0.0, 20.4, 3.4), (4.4, 5.0, 3.6), M3, 5, n_sides=8)


def _sculpt_horizon_sundial_chronometer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Rectangular brass marine-skyship box chronometer angled 3/4 with hinged corner clasps & clock dial."""
    rm = rot_y(-24.0) @ rot_x(18.0)
    # Solid mahogany & brass-cornered rectangular navigation chronometer case (NO gimbal orb, NO round disc!)
    sc.add_beveled_box((0.0, 12.6, 0.0), (17.2, 16.4, 8.8), 1.25, M4, 1, rot_mat=rm, relief=RELIEF_WOOD_PLANKS)
    # Heavy riveted brass frame collar & four corner reinforcement brackets
    sc.add_beveled_box((0.0, 12.6, 1.0), (18.0, 17.2, 2.6), 0.75, M2, 2, rot_mat=rm)
    for sx in (-7.2, 7.2):
        for sy in (-6.8, 6.8):
            pt = rm @ (sx, sy, 3.8)
            sc.sculpt_ellipsoid((float(pt[0]), 12.6 + float(pt[1]), float(pt[2])), (2.0, 2.0, 1.8), M1, 3)
    # Recessed luminous cyan sky-longitude chronometer dial & dark-steel horizon hands
    dp = rm @ (0.0, 0.0, 4.4)
    sc.add_ring_torus((float(dp[0]), 12.6 + float(dp[1]), float(dp[2])), 5.8, 1.25, M2, 4, rot_mat=rm, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((float(dp[0]), 12.6 + float(dp[1]), float(dp[2]) + 0.4), (4.8, 4.8, 1.6), M3, 5, local_rot=rm)
    hp1 = rm @ (0.0, 3.6, 5.4)
    hp2 = rm @ (3.2, 1.2, 5.4)
    sc.sculpt_capsule((float(dp[0]), 12.6 + float(dp[1]), float(dp[2]) + 1.4), (float(hp1[0]), 12.6 + float(hp1[1]), float(hp1[2])), 0.68, 0.55, M1, 6)
    sc.sculpt_capsule((float(dp[0]), 12.6 + float(dp[1]), float(dp[2]) + 1.4), (float(hp2[0]), 12.6 + float(hp2[1]), float(hp2[2])), 0.68, 0.55, M1, 7)


def _sculpt_gale_jet_spurs(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """U-shaped armored aviator boot-spur bracket fitted with twin wind-turbine rowels & fiery exhaust cone."""
    # Bold horizontal U-shaped brass boot-heel yoke opening toward +X
    yoke = [(8.6, 17.6, -2.6), (1.4, 17.0, -3.2), (-5.2, 14.2, 0.0), (1.4, 11.4, 3.2), (8.6, 10.8, 2.6)]
    sc.add_spline_tube(yoke, [2.0, 2.2, 2.75, 2.2, 2.0], [1.65, 1.85, 2.3, 1.85, 1.65], M1, 1, n_rings=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Leather ankle buckle strap arching up from the spur arms
    strap = [(7.8, 17.6, -2.4), (5.8, 23.6, 0.0), (7.8, 10.8, 2.4)]
    sc.add_spline_tube(strap, [1.6, 2.1, 1.6], [1.25, 1.55, 1.25], M4, 2, n_rings=14, n_sides=8)
    # Rear spur neck + 6-tooth spinning wind-turbine rowel wheel + blazing fiery jet cone!
    sc.sculpt_capsule((-5.4, 14.2, 0.0), (-9.6, 14.2, 0.0), 2.1, 1.75, M2, 3, flat_caps=True)
    sc.add_ring_torus((-10.0, 14.2, 0.0), 4.2, 1.15, M2, 4, n_seg=14, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.add_crystal_prism(
            (-10.0 + math.cos(ta) * 3.8, 14.2 + math.sin(ta) * 3.8, 0.0),
            (math.cos(ta), math.sin(ta), 0.0),
            3.6, 1.25, M1 if ti % 2 == 0 else M2, 5, n_sides=4,
        )
    sc.sculpt_ellipsoid((-10.0, 14.2, 0.0), (2.7, 2.7, 2.7), M3, 6)
    sc.add_crystal_prism((-5.4, 10.8, 0.0), (-0.70, -0.71, 0.0), 7.6, 2.35, M3, 7, n_sides=6)


def _sculpt_hull_rivet_bulwark(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Thick octagonal cambered iron-and-copper skyship hatch-shield studded with brass rivets & hot grill."""
    sc.add_ring_torus((0.0, 13.4, 0.0), 9.4, 2.35, M2, 1, n_seg=8, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 13.4, -0.4), (8.6, 8.8, 3.6), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Eight chunky dome brass hull-rivets bolted around the octagonal perimeter
    for ri in range(8):
        ra = ri * math.tau / 8.0 + math.pi / 8.0
        sc.sculpt_ellipsoid((math.cos(ra) * 9.2, 13.4 + math.sin(ra) * 9.2, 1.8), (1.65, 1.65, 1.45), M4, 3)
    # Bolted central blast-hatch shutter frame with glowing fiery-amber furnace viewport!
    sc.add_beveled_box((0.0, 13.4, 2.4), (9.8, 9.8, 3.0), 0.9, M4, 4, rot_mat=rot_z(45.0))
    sc.add_faceted_gem((0.0, 13.4, 3.8), (4.2, 4.2, 2.2), M3, 5, n_sides=8)
    # Crossed iron blast-bars over the glowing viewport
    sc.sculpt_capsule((-3.8, 13.4, 5.2), (3.8, 13.4, 5.2), 0.72, 0.72, M2, 6)
    sc.sculpt_capsule((0.0, 9.6, 5.2), (0.0, 17.2, 5.2), 0.72, 0.72, M2, 7)


def _sculpt_aether_condenser_flask_charm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin strapped angled skyship glass condenser flasks nested in a brass cradle bubbling with cyan mana."""
    # Upper brass carrier ring & horizontal manifold cross-yoke
    sc.add_ring_torus((0.0, 24.4, 0.0), 2.8, 0.95, M2, 1, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 19.6, 0.0), (14.6, 2.8, 3.8), 0.65, M2, 2)
    sc.sculpt_capsule((0.0, 20.6, 0.0), (0.0, 22.8, 0.0), 1.4, 1.25, M4, 3)
    # Twin canted bulbous skyship condenser vials clamped in brass wire cradles!
    for sx in (-1.0, 1.0):
        # Flask neck & stopper
        sc.sculpt_capsule((sx * 4.4, 18.8, 0.0), (sx * 5.2, 14.6, 0.0), 1.65, 1.85, M4, 4, flat_caps=True)
        sc.add_ring_torus((sx * 4.7, 17.2, 0.0), 2.1, 0.68, M2, 5, rot_mat=rot_z(-sx * 12.0) @ rot_x(86.0), n_seg=14, n_sides=6)
        # Bulbous glowing sapphire-cyan condensed cloud-mana glass chamber
        sc.sculpt_ellipsoid((sx * 5.8, 9.6, 0.0), (4.4, 5.2, 4.2), M3, 6)
        # Protective brass equatorial & bottom wire cradle hoops around each flask
        sc.add_ring_torus((sx * 5.8, 10.0, 0.0), 4.7, 0.85, M2, 7, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
        sc.add_ring_torus((sx * 5.8, 9.6, 0.0), 4.6, 0.78, M1, 8, rot_mat=rot_y(sx * 30.0), n_seg=16, n_sides=6)
    # Central non-emissive leather coupling bridge strap
    sc.add_beveled_box((0.0, 10.0, 0.0), (4.6, 3.2, 4.2), 0.65, M1, 9)


def _sculpt_aether_jet_turbine_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Aether Jet-Turbine Thruster Wings: twin canted turbofan nacelles, delta metal wings & plasma jets."""
    # Heavy central dorsal reactor spine pack
    sc.add_beveled_box((0.0, 14.6, 0.0), (7.6, 11.4, 5.4), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 15.2, 3.0), 3.4, 0.95, M2, 2, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 15.2, 3.8), (2.7, 3.2, 2.0), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Swept angular metallic skyship delta-wing fins (100% solid riveted metal M1/M2!)
        sc.add_beveled_box(
            (sx * 9.8, 20.6, -0.6), (11.4, 4.8, 1.8), 0.55, M1, 4,
            rot_mat=rot_z(sx * 32.0), relief=RELIEF_FLUTED_ARMOR,
        )
        sc.add_beveled_box(
            (sx * 11.4, 15.6, -0.8), (8.6, 3.6, 1.6), 0.45, M2, 5,
            rot_mat=rot_z(sx * 18.0),
        )
        # Canted cowled brass-and-steel turbofan jet-engine nacelle pod
        sc.sculpt_capsule((sx * 6.0, 9.0, 0.2), (sx * 6.6, 20.8, 0.2), 3.25, 2.95, M2, 6, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (11.4, 18.4):
            sc.add_ring_torus((sx * 6.2, ry, 0.2), 3.55, 0.85, M4, 7, rot_mat=rot_x(88.0), n_seg=16, n_sides=6)
        # Glowing cyan intake core ring + roaring high-altitude plasma jet exhaust cone!
        sc.sculpt_ellipsoid((sx * 6.6, 21.4, 0.2), (2.2, 1.5, 2.2), M3, 8)
        sc.add_crystal_prism((sx * 5.9, 8.2, 0.2), (-sx * 0.12, -0.99, 0.0), 6.8, 2.75, M3, 9, n_sides=6)


def _sculpt_zephyrus_stormdragon_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Zephyrus Storm-Dragon Tempest Wings: armored bone spars, non-emissive storm-navy webs & amber coils."""
    # Armored storm-dragon dorsal harness & blazing tempest-amber heart crystal (ONLY coils/core on M3!)
    sc.add_beveled_box((0.0, 14.2, 0.0), (7.6, 11.4, 5.4), 1.2, M4, 1, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.8, 1.0, M2, 2, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.8), (3.2, 4.2, 2.4), M3, 3, n_sides=6)
    for sx in (-1.0, 1.0):
        # Soaring armored silver-slate dragon wing-arm spar with prominent lightning-rod knuckle thumb!
        spar = [(sx * 2.8, 16.4, 0.0), (sx * 8.6, 24.6, -0.5), (sx * 14.6, 27.2, -1.0), (sx * 15.2, 21.8, -1.2)]
        sc.add_spline_tube(spar, [2.45, 2.25, 1.6, 0.9], [1.7, 1.5, 1.15, 0.65], M2, 4, n_rings=16, n_sides=8)
        # Sharp amber lightning-conductor prong & double discharge coils mounted on the metal wing spar!
        sc.add_crystal_prism((sx * 8.6, 24.6, -0.2), (sx * 0.15, 0.98, 0.10), 4.6, 1.55, M3, 5, n_sides=4)
        sc.add_ring_torus((sx * 6.2, 21.2, -0.1), 2.75, 0.85, M3, 6, rot_mat=rot_z(-sx * 42.0) @ rot_x(84.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx * 11.6, 25.8, -0.6), 2.25, 0.72, M3, 12, rot_mat=rot_z(-sx * 18.0) @ rot_y(78.0), n_seg=12, n_sides=6)
        # Four full scalloped NON-EMISSIVE storm-navy & teal leather dragon wing-webs (strictly M1/M5/M4 — ZERO M3 webs!)
        for fi, (fy0, fx1, fy1, frad, mat_w) in enumerate([
            (18.0, 14.8, 24.0, 2.65, M1),
            (15.0, 14.2, 18.6, 2.55, M5),
            (12.2, 12.6, 13.4, 2.35, M1),
            (9.6, 10.4, 8.6, 2.05, M4),
        ]):
            pts = [(sx * 3.0, fy0, 0.0), (sx * (fx1 * 0.60), (fy0 + fy1) * 0.5 + 1.8, -0.6), (sx * fx1, fy1, -1.1)]
            sc.add_spline_tube(pts, [frad, frad * 1.06, 0.92], [1.45, 1.25, 0.62], mat_w, 7 + fi, relief=RELIEF_SCALES, n_rings=12, n_sides=8)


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
    """Return Batch 09 Part B: 66 items, 66 unique recipes, 12 complete 3-piece armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Giáp: 31..43 · DR <= 0.18)
    # Tổng Giáp (tổng 3 mảnh + thưởng trọn bộ):
    #   Caster / Bard / Alchemist (31..34):
    #     windchime_maestro_bard (31), cumulus_archmage_mage (32),
    #     barometer_reaper_alchemist (34)
    #   Engineer / Ranger / Rogue / Summoner / Chrono (35..38):
    #     engineer_brass_skyship (35), sky_corsair_ranger (35),
    #     zephyr_falconer_summoner (35), gale_glider_rogue (36),
    #     engineer_tempest_turbine (37, DR 0.06), horizon_astrolabe_chrono (37),
    #     engineer_sky_lightningrod (38, DR 0.08)
    #   Melee / Paladin Tank Cap (41..43, max DR 0.18):
    #     storm_dragon_melee (41, DR 0.07),
    #     aegis_skybastion_paladin (43, DR 0.08 + 0.10 = 0.18)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_brass_skyship": {
            "title": "TRỌN BỘ KỸ SƯ KHÔNG HẠM ĐỒNG THAU",
            "desc": "+27% Sát thương · +1 Ô Tháp Pháo · +17% Tốc đánh · +8.0 Mana/giây & +6 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.27,
            "turret_slots": 1,
            "haste_bonus": 0.17,
            "mp_regen": 8.0,
            "defense": 6,
        },
        "engineer_tempest_turbine": {
            "title": "TRỌN BỘ KỸ SƯ TUA-BIN CUỒNG PHONG",
            "desc": "+29% Sát thương · +2 Ô Tháp Pháo · +17% Chí mạng · +17% Tốc đánh · +7 Giáp & Giảm 6% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.29,
            "turret_slots": 2,
            "crit_bonus": 0.17,
            "haste_bonus": 0.17,
            "defense": 7,
            "dmg_reduction": 0.06,
        },
        "engineer_sky_lightningrod": {
            "title": "TRỌN BỘ KỸ SƯ CỘT THU LÔI BẦU TRỜI",
            "desc": "+32% Sát thương · +2 Ô Tháp Pháo · +20% Tốc đánh · +17% Chí mạng · +9.5 Mana/giây · +7 Giáp & Giảm 8% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.32,
            "turret_slots": 2,
            "haste_bonus": 0.20,
            "crit_bonus": 0.17,
            "mp_regen": 9.5,
            "defense": 7,
            "dmg_reduction": 0.08,
        },
        "storm_dragon_melee": {
            "title": "TRỌN BỘ CHIẾN GIÁP BÃO LONG VÒM TRỜI",
            "desc": "+28% Sát thương Cận Chiến · Hút 4 Máu · +18% Tốc đánh · +7 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "melee",
            "dmg_bonus": 0.28,
            "lifesteal": 4,
            "haste_bonus": 0.18,
            "defense": 7,
            "dmg_reduction": 0.07,
        },
        "sky_corsair_ranger": {
            "title": "TRỌN BỘ XẠ THỦ KHÔNG TẶC CHÂN TRỜI",
            "desc": "+28% Sát thương Tầm Xa · +21% Chí mạng · +19% Tốc chạy · +16% Tốc đánh & +7 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.28,
            "crit_bonus": 0.21,
            "move_bonus": 0.19,
            "haste_bonus": 0.16,
            "defense": 7,
        },
        "cumulus_archmage_mage": {
            "title": "TRỌN BỘ ĐẠI PHÁP SƯ MÂY BÃO TỐ",
            "desc": "+31% Sát thương Phép · +16.5 Mana/giây Hồi Mana · -24% Hao Mana · +17% Tốc đánh & +6 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.31,
            "mp_regen": 16.5,
            "mana_discount": 0.24,
            "haste_bonus": 0.17,
            "defense": 6,
        },
        "zephyr_falconer_summoner": {
            "title": "TRỌN BỘ TRIỆU HỒI SƯ ĐẠI BÀNG GIÓ TÂY",
            "desc": "+30% Sát thương Triệu Hồi · +2 Ô Linh Thú · +14.5 Mana/giây Hồi Mana · +16% Tốc chạy & +7 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.30,
            "summon_slots": 2,
            "mp_regen": 14.5,
            "move_bonus": 0.16,
            "defense": 7,
        },
        "gale_glider_rogue": {
            "title": "TRỌN BỘ SÁT THỦ LƯỚT GIÓ ĐÁM MÂY",
            "desc": "+29% Sát thương Ám Sát · +21% Chí mạng · +22% Tốc chạy · -27% Hồi lướt & +7 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.29,
            "crit_bonus": 0.21,
            "move_bonus": 0.22,
            "dash_cdr": 0.27,
            "defense": 7,
        },
        "aegis_skybastion_paladin": {
            "title": "TRỌN BỘ THÁNH KỴ SĨ PHÁO ĐÀI KHÔNG TRUNG",
            "desc": "+8 Giáp · Giảm 10% Sát thương nhận · +6.0 Máu/giây · Phản đòn 64% & +20% Sát thương!",
            "class_id": "paladin",
            "defense": 8,
            "dmg_reduction": 0.10,
            "hp_regen": 6.0,
            "thorns_pct": 0.64,
            "dmg_bonus": 0.20,
        },
        "windchime_maestro_bard": {
            "title": "TRỌN BỘ NHẠC SƯ PHONG LINH BẦU TRỜI",
            "desc": "+26% Sát thương · +21% Tốc đánh · +20% Tốc chạy · +5.5 Máu/giây · +10.0 Mana/giây & +6 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.26,
            "haste_bonus": 0.21,
            "move_bonus": 0.20,
            "hp_regen": 5.5,
            "mp_regen": 10.0,
            "defense": 6,
        },
        "barometer_reaper_alchemist": {
            "title": "TRỌN BỘ GIẢ KIM SƯ KHÍ ÁP HỔ PHÁCH",
            "desc": "+28% Sát thương · +42% Hiệu lực Bình Thuốc · Hút 4 Máu · +5.0 Máu/giây & +6 Giáp!",
            "class_id": "alchemist",
            "dmg_bonus": 0.28,
            "potion_boost": 0.42,
            "lifesteal": 4,
            "hp_regen": 5.0,
            "defense": 6,
        },
        "horizon_astrolabe_chrono": {
            "title": "TRỌN BỘ THỜI KHÔNG SƯ ĐÀI THIÊN VĂN CHÂN TRỜI",
            "desc": "+29% Sát thương · +22% Tốc đánh · -22% Hao Mana · -25% Hồi lướt · +11.5 Mana/giây & +7 Giáp!",
            "class_id": "chronomancer",
            "dmg_bonus": 0.29,
            "haste_bonus": 0.22,
            "mana_discount": 0.22,
            "dash_cdr": 0.25,
            "mp_regen": 11.5,
            "defense": 7,
        },
    }

    # Hue-locked selective HDR emissive presets (strictly ONLY on focal Skyship/Storm cores M3)
    # 100% RGB hue parity between M3 albedo palette, emissive tuple, and item glow list:
    #   cyan_core    <-> EMI_SKY_AETHER     <-> [0.42, 0.92, 1.0]
    #   gold_core    <-> EMI_TEMPEST_AMBER  <-> [1.0, 0.84, 0.34]
    #   flame_core   <-> EMI_JET_BLAZE      <-> [1.0, 0.60, 0.24]
    #   lime_core    <-> EMI_BAROMETER_LIME <-> [0.54, 1.0, 0.42]
    #   magenta_core <-> EMI_WINDCHIME_ROSE <-> [1.0, 0.50, 0.86]
    #   void_core    <-> EMI_THUNDER_VIOLET <-> [0.74, 0.50, 1.0]
    EMI_SKY_AETHER = {3: ((182, 248, 255), (56, 210, 248))}
    EMI_TEMPEST_AMBER = {3: ((255, 242, 168), (244, 180, 44))}
    EMI_JET_BLAZE = {3: ((255, 216, 126), (248, 122, 34))}
    EMI_BAROMETER_LIME = {3: ((196, 255, 138), (82, 232, 62))}
    EMI_WINDCHIME_ROSE = {3: ((255, 174, 236), (226, 70, 198))}
    EMI_THUNDER_VIOLET = {3: ((216, 174, 255), (144, 78, 242))}

    GLOW_SKY = [0.42, 0.92, 1.0]
    GLOW_AMBER = [1.0, 0.84, 0.34]
    GLOW_BLAZE = [1.0, 0.60, 0.24]
    GLOW_LIME = [0.54, 1.0, 0.42]
    GLOW_ROSE = [1.0, 0.50, 0.86]
    GLOW_VIOLET = [0.74, 0.50, 1.0]

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_brass_skyship (Engineer — 35 Giáp total)
        # Disjoint Engineer Combo #1: boiler + plate
        # ======================================================================
        _armor_item(
            "helm_engineer_brass_skyship",
            "Mũ Phi Công Không Hạm Đồng Thau",
            "+44 Máu, +36 Mana, +9 Giáp, +10% Tốc đánh · Mũ phi công da ấm tán đinh đồng thau gắn kính quang học chân trời và tai nghe dẫn sóng không hạm (Trọn bộ: +27% Sát thương, +1 Ô Tháp Pháo & +17% Tốc đánh).",
            "head", "engineer_brass_skyship",
            {"bonus_hp": 44, "bonus_mana": 36, "defense": 9, "haste_bonus": 0.10},
            GLOW_SKY,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "leather_warm"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_brass_aviator_helm,
        ),
        _armor_item(
            "chest_engineer_brass_skyship",
            "Giáp Nồi Hơi Không Hạm Đồng Thau",
            "+64 Máu, +48 Mana, +12 Giáp, +14% Sát thương · Thân giáp đồng thau đúc gắn hai ống xả khí áp trên vai và lò tụ chân trời cấp điện cho dàn tháp pháo boong tàu (Trọn bộ: +27% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_brass_skyship",
            {"bonus_hp": 64, "bonus_mana": 48, "defense": 12, "dmg_bonus": 0.14},
            GLOW_SKY,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "leather_warm"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_brass_skyship",
            "Ủng Tấm Boong Không Hạm Đồng Thau",
            "+38 Máu, +8 Giáp, +16% Tốc chạy, +8% Tốc đánh · Ủng bọc phiến đồng thau tán đinh bám chắc sàn boong chao đảo giữa vùng trời giông bão (Trọn bộ: +27% Sát thương & +8.0 Mana/giây).",
            "legs", "engineer_brass_skyship",
            {"bonus_hp": 38, "defense": 8, "move_bonus": 0.16, "haste_bonus": 0.08},
            GLOW_SKY,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "leather_warm"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 02: engineer_tempest_turbine (Engineer — 37 Giáp total, DR 0.06)
        # Disjoint Engineer Combo #2: reactor + stride
        # ======================================================================
        _armor_item(
            "helm_engineer_tempest_turbine",
            "Mũ Cánh Quạt Tua-Bin Cuồng Phong",
            "+46 Máu, +40 Mana, +10 Giáp, +13% Chí mạng · Mũ chiến thuật đỉnh gắn cặp cánh quạt gió đồng thau và kính chắn cuồng phong hổ phách (Trọn bộ: +29% Sát thương, +2 Ô Tháp Pháo & Giảm 6% Sát thương nhận).",
            "head", "engineer_tempest_turbine",
            {"bonus_hp": 46, "bonus_mana": 40, "defense": 10, "crit_bonus": 0.13},
            GLOW_AMBER,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "brass", 3: "gold_core", 4: "chrono_navy"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_propeller_tactical_helm,
        ),
        _armor_item(
            "chest_engineer_tempest_turbine",
            "Giáp Lõi Tua-Bin Cuồng Phong",
            "+68 Máu, +52 Mana, +12 Giáp, +15% Sát thương, +8% Chí mạng · Thân giáp hợp kim bạc tích hợp buồng tua-bin hổ phách nén luồng gió cao áp tiếp sức cho hỏa lực không hạm (Trọn bộ: +29% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_tempest_turbine",
            {"bonus_hp": 68, "bonus_mana": 52, "defense": 12, "dmg_bonus": 0.15, "crit_bonus": 0.08},
            GLOW_AMBER,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "brass", 3: "gold_core", 4: "chrono_navy"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_tempest_turbine",
            "Ủng Lướt Gió Tua-Bin Cuồng Phong",
            "+38 Máu, +8 Giáp, +18% Tốc chạy, +9% Chí mạng · Ủng bọc bạc gắn cánh tản gió khí động học giúp kỹ sư đảo vị trí chớp nhoáng trên không trung (Trọn bộ: +29% Sát thương & +17% Tốc đánh).",
            "legs", "engineer_tempest_turbine",
            {"bonus_hp": 38, "defense": 8, "move_bonus": 0.18, "crit_bonus": 0.09},
            GLOW_AMBER,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "brass", 3: "gold_core", 4: "chrono_navy"},
            EMI_TEMPEST_AMBER, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 03: engineer_sky_lightningrod (Flagship Engineer — 38 Giáp, DR 0.08)
        # Disjoint Engineer Combo #3: cloak + servo
        # ======================================================================
        _armor_item(
            "helm_engineer_sky_lightningrod",
            "Mũ Cột Thu Lôi Bầu Trời Đỉnh Cao",
            "+52 Máu, +50 Mana, +10 Giáp, +13% Chí mạng, +11% Tốc đánh · Mũ hạm trưởng dựng cột thu lôi đồng ba vòng cảm ứng thu trực tiếp tia sét trời giáng nạp cho mạch điện (Trọn bộ: +32% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_sky_lightningrod",
            {"bonus_hp": 52, "bonus_mana": 50, "defense": 10, "crit_bonus": 0.13, "haste_bonus": 0.11},
            GLOW_SKY,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "copper", 2: "gold", 3: "cyan_core", 4: "dark_steel"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_lightning_conductor_helm,
        ),
        _armor_item(
            "chest_engineer_sky_lightningrod",
            "Áo Choàng Khung Điện Cột Thu Lôi",
            "+72 Máu, +60 Mana, +13 Giáp, +16% Sát thương, +10% Tốc đánh · Áo choàng hạm trưởng cổ cao nạm lá đồng dẫn sét điều phối mạng lưới tháp pháo phóng hồ quang đồng loạt (Trọn bộ: +32% Sát thương & Giảm 8% Sát thương nhận).",
            "body", "engineer_sky_lightningrod",
            {"bonus_hp": 72, "bonus_mana": 60, "defense": 13, "dmg_bonus": 0.16, "haste_bonus": 0.10},
            GLOW_SKY,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_FLUTED_ARMOR},
            {1: "copper", 2: "gold", 3: "cyan_core", 4: "dark_steel"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_sky_lightningrod",
            "Ủng Trợ Lực Tiếp Địa Cột Thu Lôi",
            "+44 Máu, +38 Mana, +8 Giáp, +18% Tốc chạy, +9% Tốc đánh · Ủng gắn thanh trợ lực dẫn dòng tiếp địa vững vàng giữa sấm chớp mây đen (Trọn bộ: +32% Sát thương & +9.5 Mana/giây).",
            "legs", "engineer_sky_lightningrod",
            {"bonus_hp": 44, "bonus_mana": 38, "defense": 8, "move_bonus": 0.18, "haste_bonus": 0.09},
            GLOW_SKY,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "copper", 2: "gold", 3: "cyan_core", 4: "dark_steel"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 04: storm_dragon_melee (Melee — 41 Giáp total, DR 0.07)
        # ======================================================================
        _armor_item(
            "helm_storm_dragon_melee",
            "Đại Mũ Sừng Rồng Bão Vòm Trời",
            "+56 Máu, +11 Giáp, +11% Sát thương, Hút 2 Máu · Đại mũ vảy thép xám bão dựng cặp sừng bão long uốn gãy khúc viền đồng thau rực sáng khe nhìn lửa sét (Trọn bộ: +28% Sát thương Cận Chiến, Hút 4 Máu & Giảm 7% Sát thương nhận).",
            "head", "storm_dragon_melee",
            {"bonus_hp": 56, "defense": 11, "dmg_bonus": 0.11, "lifesteal": 2},
            GLOW_BLAZE,
            "helm", {"helm_style": "horned", "relief": RELIEF_SCALES},
            {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "chrono_navy"},
            EMI_JET_BLAZE, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_storm_dragon_helm,
        ),
        _armor_item(
            "chest_storm_dragon_melee",
            "Trọng Giáp Vảy Rồng Bão Vòm Trời",
            "+78 Máu, +14 Giáp, +15% Sát thương, +10% Tốc đánh · Trọng giáp xếp lớp vảy thép giông bão nạm đai đồng dày dặn chống chịu mọi cơn cuồng nộ trên không (Trọn bộ: +28% Sát thương & Hút 4 Máu).",
            "body", "storm_dragon_melee",
            {"bonus_hp": 78, "defense": 14, "dmg_bonus": 0.15, "haste_bonus": 0.10},
            GLOW_BLAZE,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_SCALES},
            {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "chrono_navy"},
            EMI_JET_BLAZE, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_storm_dragon_melee",
            "Ủng Trọng Giáp Bão Long Vòm Trời",
            "+48 Máu, +9 Giáp, +15% Tốc chạy, +9% Tốc đánh · Ủng chiến binh đúc vảy thép dày dặm bước vang rền như sấm động giữa tầng mây bão (Trọn bộ: +28% Sát thương & +18% Tốc đánh).",
            "legs", "storm_dragon_melee",
            {"bonus_hp": 48, "defense": 9, "move_bonus": 0.15, "haste_bonus": 0.09},
            GLOW_BLAZE,
            "greaves", {"greave_style": "plate", "relief": RELIEF_SCALES},
            {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "chrono_navy"},
            EMI_JET_BLAZE, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 05: sky_corsair_ranger (Ranger — 35 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_sky_corsair_ranger",
            "Mũ Ba Góc Hạm Trưởng Không Tặc",
            "+40 Máu, +9 Giáp, +14% Chí mạng, +11% Tốc chạy · Mũ ba góc da gụ viền đồng thau đính chùm lông mây trắng và tròng kính ngắm chân trời sắc bén (Trọn bộ: +28% Sát thương Tầm Xa & +21% Chí mạng).",
            "head", "sky_corsair_ranger",
            {"bonus_hp": 40, "defense": 9, "crit_bonus": 0.14, "move_bonus": 0.11},
            GLOW_SKY,
            "helm", {"helm_style": "knight", "relief": RELIEF_FEATHER_BARBS},
            {1: "mahogany", 2: "brass", 3: "cyan_core", 4: "leather_dark", 5: "paladin_ivory"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_sky_captain_tricorne_helm,
        ),
        _armor_item(
            "chest_sky_corsair_ranger",
            "Áo Choàng Da Hạm Trưởng Không Tặc",
            "+54 Máu, +11 Giáp, +15% Sát thương, +10% Chí mạng · Áo choàng da thuộc gỗ gụ viền khóa đồng chắn gió giật giữ vững đường ngắm xuyên tầng mây (Trọn bộ: +28% Sát thương & +19% Tốc chạy).",
            "body", "sky_corsair_ranger",
            {"bonus_hp": 54, "defense": 11, "dmg_bonus": 0.15, "crit_bonus": 0.10},
            GLOW_SKY,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "mahogany", 2: "brass", 3: "cyan_core", 4: "leather_dark"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_sky_corsair_ranger",
            "Ủng Leo Dây Không Tặc Chân Trời",
            "+36 Máu, +8 Giáp, +20% Tốc chạy, +8% Chí mạng · Ủng da cao cổ gắn cánh gió cổ chân giúp xạ thủ di chuyển linh hoạt dọc dây buồm không hạm (Trọn bộ: +28% Sát thương & +21% Chí mạng).",
            "legs", "sky_corsair_ranger",
            {"bonus_hp": 36, "defense": 8, "move_bonus": 0.20, "crit_bonus": 0.08},
            GLOW_SKY,
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "mahogany", 2: "brass", 3: "cyan_core", 4: "leather_dark"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 06: cumulus_archmage_mage (Mage — 32 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_cumulus_archmage_mage",
            "Mũ Trùm Pháp Sư Mây Bão Tố",
            "+40 Máu, +84 Mana, +8 Giáp, -14% Hao Mana · Mũ trùm lụa mây xanh thiên thanh viền ngà trắng đính vòng trán khí áp vàng và tinh thể lam tụ sét (Trọn bộ: +31% Sát thương Phép & +16.5 Mana/giây).",
            "head", "cumulus_archmage_mage",
            {"bonus_hp": 40, "bonus_mana": 84, "defense": 8, "mana_discount": 0.14},
            GLOW_SKY,
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "paladin_ivory"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_cloud_mage_hood_helm,
        ),
        _armor_item(
            "chest_cumulus_archmage_mage",
            "Pháp Bào Lụa Mây Đại Pháp Sư",
            "+54 Máu, +104 Mana, +10 Giáp, +16% Sát thương, +9.0 Mana/giây · Pháp bào dệt lụa mây bão thêu chỉ vàng dẫn dòng điện tích bầu trời tuôn trào phép thuật không ngơi nghỉ (Trọn bộ: +31% Sát thương & -24% Hao Mana).",
            "body", "cumulus_archmage_mage",
            {"bonus_hp": 54, "bonus_mana": 104, "defense": 10, "dmg_bonus": 0.16, "mp_regen": 9.0},
            GLOW_SKY,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "paladin_ivory"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_cumulus_archmage_mage",
            "Giáp Chân Đạp Mây Đại Pháp Sư",
            "+36 Máu, +70 Mana, +8 Giáp, +17% Tốc chạy, -11% Hao Mana · Giáp chân thêu vân mây bão nâng bước pháp sư nhẹ nhàng lướt trên luồng gió điện tầng cao (Trọn bộ: +31% Sát thương & +16.5 Mana/giây).",
            "legs", "cumulus_archmage_mage",
            {"bonus_hp": 36, "bonus_mana": 70, "defense": 8, "move_bonus": 0.17, "mana_discount": 0.11},
            GLOW_SKY,
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "paladin_ivory"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 07: zephyr_falconer_summoner (Summoner — 35 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_zephyr_falconer_summoner",
            "Mũ Mỏ Ưng Triệu Hồi Sư Gió Tây",
            "+40 Máu, +68 Mana, +9 Giáp, +1 Ô Linh Thú, +14% Sát thương · Mũ đúc mỏ chim ưng đồng thau điểm cánh lông trắng ngà và ngọc hổ phách hiệu lệnh đàn chim bão (Trọn bộ: +30% Sát thương & +2 Ô Linh Thú).",
            "head", "zephyr_falconer_summoner",
            {"bonus_hp": 40, "bonus_mana": 68, "defense": 9, "summon_slots": 1, "dmg_bonus": 0.14},
            GLOW_AMBER,
            "helm", {"helm_style": "horned", "relief": RELIEF_FLUTED_ARMOR},
            {1: "hachiware_blue", 2: "brass", 3: "gold_core", 4: "leather_warm", 5: "paladin_ivory"},
            EMI_TEMPEST_AMBER, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_zephyr_falconer_helm,
        ),
        _armor_item(
            "chest_zephyr_falconer_summoner",
            "Chiến Giáp Huấn Ưng Gió Tây",
            "+56 Máu, +86 Mana, +11 Giáp, +2 Ô Linh Thú, +16% Sát thương · Chiến giáp xanh bầu trời khảm lõi hổ phách cuồng phong khuếch đại liên kết cùng binh đoàn linh thú trời cao (Trọn bộ: +2 Ô Linh Thú & +14.5 Mana/giây).",
            "body", "zephyr_falconer_summoner",
            {"bonus_hp": 56, "bonus_mana": 86, "defense": 11, "summon_slots": 2, "dmg_bonus": 0.16},
            GLOW_AMBER,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "hachiware_blue", 2: "brass", 3: "gold_core", 4: "leather_warm"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_zephyr_falconer_summoner",
            "Giáp Chân Sải Cánh Đại Bàng Gió Tây",
            "+36 Máu, +60 Mana, +8 Giáp, +1 Ô Linh Thú, +17% Tốc chạy · Giáp chân gắn khớp trợ lực đồng giúp triệu hồi sư bám sát đội hình linh thú bay lượn trên không (Trọn bộ: +30% Sát thương & +2 Ô Linh Thú).",
            "legs", "zephyr_falconer_summoner",
            {"bonus_hp": 36, "bonus_mana": 60, "defense": 8, "summon_slots": 1, "move_bonus": 0.17},
            GLOW_AMBER,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "hachiware_blue", 2: "brass", 3: "gold_core", 4: "leather_warm"},
            EMI_TEMPEST_AMBER, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 08: gale_glider_rogue (Rogue — 36 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_gale_glider_rogue",
            "Mặt Nạ Lướt Gió Đám Mây Đêm",
            "+38 Máu, +9 Giáp, +14% Chí mạng, -18% Hồi lướt · Mũ khí động học vuốt ngược chàm đêm kết hợp cổ áo chắn gió cao và cặp kính bay tím rực xé gió trong im lặng (Trọn bộ: +29% Sát thương Ám Sát & -27% Hồi lướt).",
            "head", "gale_glider_rogue",
            {"bonus_hp": 38, "defense": 9, "crit_bonus": 0.14, "dash_cdr": 0.18},
            GLOW_VIOLET,
            "helm", {"helm_style": "hood", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "void_core", 4: "abyssal_slate"},
            EMI_THUNDER_VIOLET, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_gale_glider_helm,
        ),
        _armor_item(
            "chest_gale_glider_rogue",
            "Giáp Khí Động Sát Thủ Lướt Gió",
            "+50 Máu, +12 Giáp, +15% Sát thương, +11% Chí mạng · Giáp ôm thân cắt gió sắc gọn dệt sợi lụa mây bọc viền bạc giúp sát thủ xoay chuyển tức thì giữa dòng khí xoáy (Trọn bộ: +29% Sát thương & +22% Tốc chạy).",
            "body", "gale_glider_rogue",
            {"bonus_hp": 50, "defense": 12, "dmg_bonus": 0.15, "crit_bonus": 0.11},
            GLOW_VIOLET,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "void_core", 4: "abyssal_slate"},
            EMI_THUNDER_VIOLET, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_gale_glider_rogue",
            "Ủng Cắt Gió Sát Thủ Đám Mây",
            "+34 Máu, +8 Giáp, +22% Tốc chạy, -20% Hồi lướt · Ủng mảnh nhẹ gắn vây cân bằng gió giúp sát thủ lướt xuyên màn mây tung nhát chí mạng (Trọn bộ: +29% Sát thương & -27% Hồi lướt).",
            "legs", "gale_glider_rogue",
            {"bonus_hp": 34, "defense": 8, "move_bonus": 0.22, "dash_cdr": 0.20},
            GLOW_VIOLET,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "void_core", 4: "abyssal_slate"},
            EMI_THUNDER_VIOLET, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 09: aegis_skybastion_paladin (Paladin Tank Cap — 43 Giáp, 0.18 DR)
        # ======================================================================
        _armor_item(
            "helm_aegis_skybastion_paladin",
            "Đại Mũ La Bàn Pháo Đài Không Trung",
            "+64 Máu, +11 Giáp, +4.0 Máu/giây · Đại mũ kỵ sĩ bạch ngọc dựng sống giáp la bàn thái dương vàng ròng che chở tiền tuyến trên boong pháo đài bay (Trọn bộ: +8 Giáp, Giảm 10% Sát thương nhận & Phản đòn 64%).",
            "head", "aegis_skybastion_paladin",
            {"bonus_hp": 64, "defense": 11, "hp_regen": 4.0},
            GLOW_AMBER,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
            build_fn=_sculpt_skybastion_crest_helm,
        ),
        _armor_item(
            "chest_aegis_skybastion_paladin",
            "Đại Giáp Tấm Pháo Đài Không Trung",
            "+90 Máu, +15 Giáp, Phản đòn 32%, Giảm 8% Sát thương nhận · Đại giáp bạch ngọc viền vàng thái dương đúc kiên cố như tường thành bay giữa giông tố (Trọn bộ: +8 Giáp & +6.0 Máu/giây).",
            "body", "aegis_skybastion_paladin",
            {"bonus_hp": 90, "defense": 15, "thorns_pct": 0.32, "dmg_reduction": 0.08},
            GLOW_AMBER,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_aegis_skybastion_paladin",
            "Ủng Đại Giáp Pháo Đài Không Trung",
            "+58 Máu, +9 Giáp, +15% Tốc chạy, Phản đòn 26% · Ủng tấm bọc vàng thái dương đứng hiên ngang giữa cuồng phong phản ngược mọi đòn công kích (Trọn bộ: +8 Giáp & Phản đòn 64%).",
            "legs", "aegis_skybastion_paladin",
            {"bonus_hp": 58, "defense": 9, "move_bonus": 0.15, "thorns_pct": 0.26},
            GLOW_AMBER,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 10: windchime_maestro_bard (Bard — 31 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_windchime_maestro_bard",
            "Vương Miện Phong Linh Nhạc Sư Bầu Trời",
            "+36 Máu, +54 Mana, +8 Giáp, +13% Tốc đánh · Vương miện uốn vòng đàn vàng hồng treo bộ ống phong linh hai bên thái dương ngân vang khúc nhạc tầng mây (Trọn bộ: +26% Sát thương, +21% Tốc đánh & +20% Tốc chạy).",
            "head", "windchime_maestro_bard",
            {"bonus_hp": 36, "bonus_mana": 54, "defense": 8, "haste_bonus": 0.13},
            GLOW_ROSE,
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_WINDCHIME_ROSE, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_windchime_maestro_helm,
        ),
        _armor_item(
            "chest_windchime_maestro_bard",
            "Lễ Phục Phong Linh Nhạc Sư Bầu Trời",
            "+48 Máu, +76 Mana, +10 Giáp, +14% Sát thương, +11% Tốc đánh · Lễ phục lụa mây hồng thẫm viền vàng hồng khuếch tán thanh âm gió ngân khích lệ toàn đội không hạm (Trọn bộ: +5.5 Máu/giây & +10.0 Mana/giây).",
            "body", "windchime_maestro_bard",
            {"bonus_hp": 48, "bonus_mana": 76, "defense": 10, "dmg_bonus": 0.14, "haste_bonus": 0.11},
            GLOW_ROSE,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_WINDCHIME_ROSE, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_windchime_maestro_bard",
            "Ủng Gió Ngân Nhạc Sư Phong Linh",
            "+34 Máu, +52 Mana, +7 Giáp, +19% Tốc chạy, +10% Tốc đánh · Ủng vũ khúc nhẹ bẫng lướt theo nhịp chuông gió giữa tầng mây lộng gió (Trọn bộ: +26% Sát thương & +21% Tốc đánh).",
            "legs", "windchime_maestro_bard",
            {"bonus_hp": 34, "bonus_mana": 52, "defense": 7, "move_bonus": 0.19, "haste_bonus": 0.10},
            GLOW_ROSE,
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_WINDCHIME_ROSE, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # SET 11: barometer_reaper_alchemist (Alchemist / Reaper — 34 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_barometer_reaper_alchemist",
            "Mũ Dưỡng Khí Áp Suất Cao Giả Kim",
            "+42 Máu, +46 Mana, +9 Giáp, +20% Hiệu lực Bình Thuốc · Mũ trùm mặt nạ dưỡng khí đồng thau lắp đôi bình lọc hổ phách hai má và kính lục bảo tầng cao (Trọn bộ: +28% Sát thương, +42% Hiệu lực Bình Thuốc & Hút 4 Máu).",
            "head", "barometer_reaper_alchemist",
            {"bonus_hp": 42, "bonus_mana": 46, "defense": 9, "potion_boost": 0.20},
            GLOW_LIME,
            "helm", {"helm_style": "goggles", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_BAROMETER_LIME, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_high_altitude_respirator_helm,
        ),
        _armor_item(
            "chest_barometer_reaper_alchemist",
            "Giáp Bình Nén Dược Khí Tầng Mây",
            "+58 Máu, +60 Mana, +11 Giáp, +15% Sát thương, +3.4 Máu/giây · Giáp giả kim tích hợp lò áp suất chưng cất sương mây thành tinh chất hồi phục và gặt sinh lực (Trọn bộ: +28% Sát thương & +42% Hiệu lực Bình Thuốc).",
            "body", "barometer_reaper_alchemist",
            {"bonus_hp": 58, "bonus_mana": 60, "defense": 11, "dmg_bonus": 0.15, "hp_regen": 3.4},
            GLOW_LIME,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_BAROMETER_LIME, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_barometer_reaper_alchemist",
            "Ủng Chịu Áp Giả Kim Tầng Mây",
            "+38 Máu, +40 Mana, +8 Giáp, +17% Tốc chạy, Hút 2 Máu · Ủng da phủ sáp chống lạnh tầng cao dẫn truyền sinh khí thu hoạch từ kẻ địch (Trọn bộ: +42% Hiệu lực Bình Thuốc & +5.0 Máu/giây).",
            "legs", "barometer_reaper_alchemist",
            {"bonus_hp": 38, "bonus_mana": 40, "defense": 8, "move_bonus": 0.17, "lifesteal": 2},
            GLOW_LIME,
            "greaves", {"greave_style": "default", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_BAROMETER_LIME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 12: horizon_astrolabe_chrono (Chronomancer — 37 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_horizon_astrolabe_chrono",
            "Mũ Đài Thiên Văn Kinh Tuyến Chân Trời",
            "+44 Máu, +74 Mana, +10 Giáp, +13% Tốc đánh, -13% Hao Mana · Mũ vòm thiên văn xanh thẫm bắc cầu kinh tuyến đồng thau, đôi quả dọi và mặt đồng hồ chân trời sáng lam (Trọn bộ: +29% Sát thương & +22% Tốc đánh).",
            "head", "horizon_astrolabe_chrono",
            {"bonus_hp": 44, "bonus_mana": 74, "defense": 10, "haste_bonus": 0.13, "mana_discount": 0.13},
            GLOW_SKY,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "glass_ice"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_sky_observatory_helm,
        ),
        _armor_item(
            "chest_horizon_astrolabe_chrono",
            "Chiến Giáp Kinh Tuyến Thời Không",
            "+60 Máu, +94 Mana, +12 Giáp, +16% Sát thương, +8.5 Mana/giây · Chiến giáp khảm lõi thiên văn chân trời làm chậm nhịp gió bão và đảo ngược thời khắc hiểm nguy (Trọn bộ: +29% Sát thương & -25% Hồi lướt).",
            "body", "horizon_astrolabe_chrono",
            {"bonus_hp": 60, "bonus_mana": 94, "defense": 12, "dmg_bonus": 0.16, "mp_regen": 8.5},
            GLOW_SKY,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "glass_ice"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_horizon_astrolabe_chrono",
            "Giáp Chân Nhịp Khí Áp Chân Trời",
            "+40 Máu, +60 Mana, +8 Giáp, +18% Tốc chạy, -17% Hồi lướt · Giáp chân cơ khí điều nhịp thời không mở lối lướt xuyên vùng trời bão tố (Trọn bộ: +22% Tốc đánh & -22% Hao Mana).",
            "legs", "horizon_astrolabe_chrono",
            {"bonus_hp": 40, "bonus_mana": 60, "defense": 8, "move_bonus": 0.18, "dash_cdr": 0.17},
            GLOW_SKY,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "glass_ice"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # 15 ENGINEER SKYSHIP & TEMPEST ACCESSORIES & TIER-3 WINGS (#37 .. #51)
        # Strict turret_slots cap: EXACTLY 3 accessories (+1 each):
        #   acc_brass_aviator_goggles (+1), acc_twin_turbine_rigger_belt (+1),
        #   acc_skyship_grappling_winch (+1).
        # Tier-3 Skyship Wings (2 of 4 total wings in Part B):
        #   acc_brass_propeller_glider_wings (Bậc 3),
        #   acc_cloud_sail_paraglider_pack (Bậc 3).
        # ======================================================================
        _acc_item(
            "acc_brass_aviator_goggles",
            "Kính Phi Công Đồng Thau Không Hạm",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +18% Sát thương & +16% Chí mạng với cặp kính da bọc ống đồng gắn thấu kính chân trời gập mở khóa mục tiêu qua mây mù!",
            {"turret_slots": 1, "dmg_bonus": 0.18, "crit_bonus": 0.16},
            GLOW_SKY,
            "emblem_ring", {"form": "monocle"},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "leather_warm"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_brass_aviator_goggles,
        ),
        _acc_item(
            "acc_twin_turbine_rigger_belt",
            "Thắt Lưng Tua-Bin Kép Thợ Máy",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +20% Tốc đánh & +17% Sát thương từ đai da gắn đôi tua-bin hút gió bên hông và khóa khí áp kế hổ phách tăng tốc nạp đạn!",
            {"turret_slots": 1, "haste_bonus": 0.20, "dmg_bonus": 0.17},
            GLOW_AMBER,
            "emblem_ring", {"form": "medallion"},
            {1: "brass", 2: "copper", 3: "gold_core", 4: "leather_dark"},
            EMI_TEMPEST_AMBER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_twin_turbine_rigger_belt,
        ),
        _acc_item(
            "acc_skyship_grappling_winch",
            "Tời Móc Neo Cáp Không Hạm",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +21% Sát thương & +15% Tốc chạy với cuộn tời đồng quấn cáp đồng sấm sét phóng móc neo ba ngạnh giữ vững vị trí chiến đấu!",
            {"turret_slots": 1, "dmg_bonus": 0.21, "move_bonus": 0.15},
            GLOW_SKY,
            "emblem_ring", {"form": "medallion"},
            {1: "brass", 2: "silver", 3: "cyan_core", 4: "copper"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_skyship_grappling_winch,
        ),
        _acc_item(
            "acc_brass_propeller_glider_wings",
            "Đôi Cánh Lượn Chân Vịt Đồng Thau",
            "Phụ kiện Bay Không Hạm (Bậc 3 Tế Đàn Cổ): Đôi cánh lượn khung đồng thau căng vải dù bền chắc gắn hai chân vịt đẩy bốn cánh và lõi tinh thể lam, Nhảy Đôi, +36% Tốc chạy, +16% Tốc đánh & +9 Giáp!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.36, "haste_bonus": 0.16, "defense": 9},
            GLOW_SKY,
            "wings", {"jetpack": False, "relief": RELIEF_BROCADE},
            {1: "hachiware_blue", 2: "brass", 3: "cyan_core", 4: "leather_warm", 5: "parchment"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_brass_propeller_glider_wings,
        ),
        _acc_item(
            "acc_cloud_sail_paraglider_pack",
            "Ba Lô Dù Lượn Cánh Buồm Mây",
            "Phụ kiện Bay Không Hạm (Bậc 3 Tế Đàn Cổ): Ba lô da đồng bung vòm dù lượn lụa mây căng gió kèm đôi ống đẩy khí áp hổ phách, Nhảy Đôi, +37% Tốc chạy, +17% Sát thương & +15% Chí mạng!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.37, "dmg_bonus": 0.17, "crit_bonus": 0.15},
            GLOW_AMBER,
            "wings", {"jetpack": False, "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "brass", 3: "gold_core", 4: "leather_dark", 5: "paladin_ivory"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_cloud_sail_paraglider_pack,
        ),
        _acc_item(
            "acc_sky_sextant_compass",
            "Kính Lục Phân La Bàn Không Hạm",
            "Phụ kiện Kỹ Sư: +22% Chí mạng, +17% Sát thương & +12% Tốc đánh từ kính lục phân đồng thau khắc cung độ đồng căn chuẩn đường bắn trên bầu trời bão tố!",
            {"crit_bonus": 0.22, "dmg_bonus": 0.17, "haste_bonus": 0.12},
            GLOW_SKY,
            "emblem_ring", {"form": "watch"},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "dark_steel"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_sky_sextant_compass,
        ),
        _acc_item(
            "acc_pocket_barometer_watch",
            "Khí Áp Kế Bỏ Túi Vỏ Đồng",
            "Phụ kiện Kỹ Sư: +19% Tốc đánh, -19% Hao Mana, +9.5 Mana/giây Hồi Mana & +75 Mana tối đa với nắp đồng bật mở đo chính xác từng biến đổi áp suất bầu trời!",
            {"haste_bonus": 0.19, "mana_discount": 0.19, "mp_regen": 9.5, "bonus_mana": 75},
            GLOW_SKY,
            "emblem_ring", {"form": "watch"},
            {1: "brass", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_pocket_barometer_watch,
        ),
        _acc_item(
            "acc_riveted_brass_skygauntlet",
            "Găng Tay Búa Đinh Đồng Không Hạm",
            "Phụ kiện Kỹ Sư: +52% Sức đào khoáng sản, +18% Tốc đánh, +13% Tốc chạy & +12% Chí mạng tích hợp đầu búa đinh tán khí nén và đồng hồ cổ tay rực sáng!",
            {"mine_bonus": 0.52, "haste_bonus": 0.18, "move_bonus": 0.13, "crit_bonus": 0.12},
            GLOW_AMBER,
            "emblem_ring", {"form": "medallion"},
            {1: "brass", 2: "copper", 3: "gold_core", 4: "leather_dark"},
            EMI_TEMPEST_AMBER, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_riveted_brass_skygauntlet,
        ),
        _acc_item(
            "acc_propeller_spur_skyboots",
            "Ủng Phản Lực Cánh Quạt Tầng Mây",
            "Phụ kiện Kỹ Sư: +31% Tốc chạy, Mở khóa Nhảy Đôi nhờ cánh quạt đẩy gót chân và đôi vây cắt gió đồng thau, -25% Hồi lướt & +8 Giáp!",
            {"move_bonus": 0.31, "double_jump": 1, "dash_cdr": 0.25, "defense": 8},
            GLOW_SKY,
            "emblem_ring", {"form": "boot"},
            {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "leather_dark"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_propeller_spur_skyboots,
        ),
        _acc_item(
            "acc_storm_anchor_heels",
            "Ủng Mỏ Neo Chống Gió Giật",
            "Phụ kiện Kỹ Sư: +28% Tốc chạy, -24% Hồi lướt, +38% Sức đào khoáng sản & +9 Giáp với đế đinh mỏ neo bám boong và giảm chấn thủy lực hổ phách!",
            {"move_bonus": 0.28, "dash_cdr": 0.24, "mine_bonus": 0.38, "defense": 9},
            GLOW_BLAZE,
            "emblem_ring", {"form": "boot"},
            {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            EMI_JET_BLAZE, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_storm_anchor_heels,
        ),
        _acc_item(
            "acc_hullplate_ram_buckler",
            "Khiên Mũi Tàu Thép Đồng Xung Kích",
            "Phụ kiện Kỹ Sư: +12 Giáp, -27% Hồi lướt, Giảm 6% Sát thương nhận & húc văng kẻ địch bằng mũi tàu đồng thau nhọn gây 68 Sát thương xung kích!",
            {"defense": 12, "dash_bash": 68, "dash_cdr": 0.27, "dmg_reduction": 0.06},
            GLOW_AMBER,
            "shield_acc", {"shape": "buckler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "brass", 3: "gold_core", 4: "dark_steel"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_hullplate_ram_buckler,
        ),
        _acc_item(
            "acc_tempest_bulkhead_aegis",
            "Đại Khiên Vách Khoang Bão Tố",
            "Phụ kiện Phòng Thủ Kỹ Sư: +14 Giáp, +80 Máu, Giảm 8% Sát thương nhận & Phản đòn 40% từ tấm vách khoang thép tán đinh gắn đèn pha bão tố!",
            {"defense": 14, "bonus_hp": 80, "dmg_reduction": 0.08, "thorns_pct": 0.40},
            GLOW_SKY,
            "shield_acc", {"shape": "aegis", "relief": RELIEF_FLUTED_ARMOR},
            {1: "iron", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_tempest_bulkhead_aegis,
        ),
        _acc_item(
            "acc_copper_arrester_pauldron",
            "Giáp Vai Cột Thu Lôi Đồng",
            "Phụ kiện Kỹ Sư: +12 Giáp, +85 Máu, hồi +4.6 Máu/giây & Giảm 6% Sát thương nhận với tầng giáp vai đồng thau dựng mũi thu lôi xả sét bảo vệ!",
            {"defense": 12, "bonus_hp": 85, "hp_regen": 4.6, "dmg_reduction": 0.06},
            GLOW_SKY,
            "shield_acc", {"shape": "heater"},
            {1: "copper", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_copper_arrester_pauldron,
        ),
        _acc_item(
            "acc_storm_capacitor_bracer",
            "Vòng Tay Cuộn Cảm Sấm Sét",
            "Phụ kiện Kỹ Sư: +19% Sát thương, Hút 3 Máu, +16% Tốc đánh & hồi +3.2 Máu/giây luân chuyển xung điện hổ phách qua ba vòng cuộn cảm đồng trên cẳng tay!",
            {"dmg_bonus": 0.19, "lifesteal": 3, "haste_bonus": 0.16, "hp_regen": 3.2},
            GLOW_AMBER,
            "emblem_ring", {"form": "medallion"},
            {1: "copper", 2: "brass", 3: "gold_core", 4: "chrono_navy"},
            EMI_TEMPEST_AMBER, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_storm_capacitor_bracer,
        ),
        _acc_item(
            "acc_altitude_manifold_pack",
            "Bình Nén Khí Áp Aether Đeo Lưng",
            "Phụ kiện Kỹ Sư: +90 Mana tối đa, +11.0 Mana/giây Hồi Mana, -23% Hao Mana & +12% Tốc đánh từ cặp bình đồng nén khí nối ống thủy tinh đo dòng năng lượng!",
            {"bonus_mana": 90, "mp_regen": 11.0, "mana_discount": 0.23, "haste_bonus": 0.12},
            GLOW_SKY,
            "emblem_ring", {"form": "medallion"},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "dark_steel"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_altitude_manifold_pack,
        ),

        # ======================================================================
        # 15 MULTI-CLASS SKYSHIP & TEMPEST ACCESSORIES & TIER-4 WINGS (#52 .. #66)
        # Covers ALL 10 non-Engineer classes (melee, ranger, mage, summoner,
        # rogue, paladin, bard, alchemist, reaper, chronomancer)
        # + 3 Universal Mobility / Bulwark / Auto-Mana + 2x Tier-4 Tempest Wings!
        # ======================================================================
        _acc_item(
            "acc_stormdragon_claw_emblem",
            "Huy Hiệu Móng Vuốt Bão Long",
            "Phụ kiện Chiến Binh: +22% Sát thương, Hút 4 Máu cận chiến, +15% Tốc đánh & +9 Giáp với bộ ba móng vuốt rồng bão ôm trọn tinh thể hổ phách cuồng phong!",
            {"dmg_bonus": 0.22, "lifesteal": 4, "haste_bonus": 0.15, "defense": 9},
            GLOW_BLAZE,
            "emblem_ring", {"form": "medallion"},
            {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "chrono_navy"},
            EMI_JET_BLAZE, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_stormdragon_claw_emblem,
        ),
        _acc_item(
            "acc_horizon_spyglass_sight",
            "Ống Nhòm Kính Chân Trời Không Tặc",
            "Phụ kiện Xạ Thủ: +23% Chí mạng, +19% Sát thương tầm xa & +15% Tốc chạy dẫn chuẩn từng phát bắn từ boong tàu xuyên qua màn mây dày đặc!",
            {"crit_bonus": 0.23, "dmg_bonus": 0.19, "move_bonus": 0.15},
            GLOW_SKY,
            "emblem_ring", {"form": "monocle"},
            {1: "mahogany", 2: "brass", 3: "cyan_core", 4: "leather_dark"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-34.0, icon_pitch_deg=11.0, icon_tilt_deg=10.0,
            build_fn=_sculpt_horizon_spyglass_sight,
        ),
        _acc_item(
            "acc_cumulus_prism_codex_clasp",
            "Khóa Lăng Kính Mây Sấm Pháp Sư",
            "Phụ kiện Pháp Sư: +90 Mana tối đa, -24% Hao Mana, +11.0 Mana/giây Hồi Mana & +17% Sát thương phép từ khung lục giác đồng ôm trụ tinh thể mây bão rực sáng!",
            {"bonus_mana": 90, "mana_discount": 0.24, "mp_regen": 11.0, "dmg_bonus": 0.17},
            GLOW_SKY,
            "emblem_ring", {"form": "medallion"},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_cumulus_prism_codex_clasp,
        ),
        _acc_item(
            "acc_zephyr_falcon_mantle_clasp",
            "Khóa Áo Choàng Đại Bàng Gió Tây",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +21% Sát thương triệu hồi & +9.0 Mana/giây Hồi Mana với áo choàng lụa xanh cài huy hiệu đại bàng đồng sải cánh!",
            {"summon_slots": 2, "dmg_bonus": 0.21, "mp_regen": 9.0},
            GLOW_AMBER,
            "emblem_ring", {"form": "medallion"},
            {1: "hachiware_blue", 2: "brass", 3: "gold_core", 4: "leather_warm", 5: "paladin_ivory"},
            EMI_TEMPEST_AMBER, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_zephyr_falcon_mantle_clasp,
        ),
        _acc_item(
            "acc_cloud_hook_karambit_badge",
            "Huy Hiệu Móc Cáp Sát Thủ Mây",
            "Phụ kiện Sát Thủ: +21% Chí mạng, -31% Hồi lướt & +21% Tốc chạy kết hợp móc khóa dây đồng và lưỡi móc cắt gió sắc lẹm!",
            {"crit_bonus": 0.21, "dash_cdr": 0.31, "move_bonus": 0.21},
            GLOW_VIOLET,
            "emblem_ring", {"form": "medallion"},
            {1: "silver", 2: "brass", 3: "void_core", 4: "rogue_indigo"},
            EMI_THUNDER_VIOLET, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_cloud_hook_karambit_badge,
        ),
        _acc_item(
            "acc_skybastion_sun_kite",
            "Khiên Mũi Nhọn Pháo Đài Bầu Trời",
            "Phụ kiện Thánh Kỵ Sĩ: +14 Giáp, +80 Máu, Phản đòn 48% & Giảm 8% Sát thương nhận dưới chữ thập la bàn thái dương vàng ròng hộ mệnh!",
            {"defense": 14, "bonus_hp": 80, "thorns_pct": 0.48, "dmg_reduction": 0.08},
            GLOW_AMBER,
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_skybastion_sun_kite,
        ),
        _acc_item(
            "acc_brass_windchime_brooch",
            "Trâm Phong Linh Đồng Đón Gió",
            "Phụ kiện Nhạc Sư: +22% Tốc đánh, +19% Sát thương, +18% Tốc chạy & hồi +3.8 Máu/giây với vòm cài vàng hồng treo năm ống phong linh ngân vang trước bão!",
            {"haste_bonus": 0.22, "dmg_bonus": 0.19, "move_bonus": 0.18, "hp_regen": 3.8},
            GLOW_ROSE,
            "emblem_ring", {"form": "medallion"},
            {1: "brass", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_WINDCHIME_ROSE, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_brass_windchime_brooch,
        ),
        _acc_item(
            "acc_barometer_elixir_satchel",
            "Túi Bình Khí Áp Giả Kim Tầng Mây",
            "Phụ kiện Giả Kim Sư: +50% Hiệu lực Bình Thuốc, hồi +5.0 Máu/giây, +18% Sát thương & +13% Tốc đánh với túi da đai đồng gài ba lọ tinh chất bão lục bảo!",
            {"potion_boost": 0.50, "hp_regen": 5.0, "dmg_bonus": 0.18, "haste_bonus": 0.13},
            GLOW_LIME,
            "emblem_ring", {"form": "medallion"},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_BAROMETER_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_barometer_elixir_satchel,
        ),
        _acc_item(
            "acc_thunder_coil_signet",
            "Nhẫn Cuộn Sét Tử Thần Bão Tố",
            "Phụ kiện Tử Thần: +22% Sát thương, +18% Chí mạng, Hút 4 Máu & +14% Tốc đánh với chiếc nhẫn thép đồng kẹp đôi móc sét thu linh hồn giữa cơn giông!",
            {"dmg_bonus": 0.22, "crit_bonus": 0.18, "lifesteal": 4, "haste_bonus": 0.14},
            GLOW_VIOLET,
            "emblem_ring", {"form": "ring"},
            {1: "silver", 2: "brass", 3: "void_core", 4: "abyssal_slate"},
            EMI_THUNDER_VIOLET, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_thunder_coil_signet,
        ),
        _acc_item(
            "acc_horizon_sundial_chronometer",
            "Bộ Đếm Kinh Độ Thời Không Chân Trời",
            "Phụ kiện Thời Không: +21% Tốc đánh, -21% Hao Mana, -28% Hồi lướt & +75 Mana tối đa với hộp gỗ bọc góc đồng khảm mặt số đo kinh độ tầng trời!",
            {"haste_bonus": 0.21, "mana_discount": 0.21, "dash_cdr": 0.28, "bonus_mana": 75},
            GLOW_SKY,
            "emblem_ring", {"form": "watch"},
            {1: "brass", 2: "gold", 3: "cyan_core", 4: "mahogany"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_horizon_sundial_chronometer,
        ),
        _acc_item(
            "acc_gale_jet_spurs",
            "Đôi Cựa Phản Lực Cắt Gió",
            "Phụ kiện Cơ Động: +28% Tốc chạy, -29% Hồi lướt, +8 Giáp & húc văng kẻ địch bằng bánh răng cắt gió phóng tia lửa gây 58 Sát thương xung kích!",
            {"move_bonus": 0.28, "dash_cdr": 0.29, "dash_bash": 58, "defense": 8},
            GLOW_BLAZE,
            "emblem_ring", {"form": "boot"},
            {1: "silver", 2: "brass", 3: "flame_core", 4: "leather_dark"},
            EMI_JET_BLAZE, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_gale_jet_spurs,
        ),
        _acc_item(
            "acc_hull_rivet_bulwark",
            "Khiên Đinh Tán Vỏ Giáp Không Hạm",
            "Phụ kiện Hộ Vệ: +13 Giáp, +70 Máu, Phản đòn 44% & hồi +4.2 Máu/giây từ tấm cửa khoang bát giác tán đinh đồng rực sáng ô lò nhiệt ở trung tâm!",
            {"defense": 13, "bonus_hp": 70, "thorns_pct": 0.44, "hp_regen": 4.2},
            GLOW_BLAZE,
            "shield_acc", {"shape": "heater", "relief": RELIEF_FLUTED_ARMOR},
            {1: "copper", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            EMI_JET_BLAZE, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_hull_rivet_bulwark,
        ),
        _acc_item(
            "acc_aether_condenser_flask_charm",
            "Bình Ngưng Sương Mây Tự Nạp Mana",
            "Phụ kiện Pháp Lực: +90 Mana tối đa, -23% Hao Mana, +9.5 Mana/giây Hồi Mana & Tự động uống Bình Mana từ cặp bình cầu ngưng sương mây khung đồng!",
            {"bonus_mana": 90, "auto_mana": 1, "mana_discount": 0.23, "mp_regen": 9.5},
            GLOW_SKY,
            "emblem_ring", {"form": "medallion"},
            {1: "leather_warm", 2: "brass", 3: "cyan_core", 4: "starlight_blue"},
            EMI_SKY_AETHER, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_aether_condenser_flask_charm,
        ),
        _acc_item(
            "acc_aether_jet_turbine_wings",
            "Đôi Cánh Phản Lực Tua-Bin Aether",
            "Phụ kiện Bay Tối Thượng (Bậc 4 Không Hạm): Đôi cánh kim loại góc cạnh gắn hai động cơ phản lực tua-bin đồng thau xả luồng sáng lam cực mạnh, Nhảy Đôi, +42% Tốc chạy, +18% Tốc đánh, +18% Sát thương & -25% Hồi lướt!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.42, "haste_bonus": 0.18, "dmg_bonus": 0.18, "dash_cdr": 0.25},
            GLOW_SKY,
            "wings", {"jetpack": True, "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "brass", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SKY_AETHER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_aether_jet_turbine_wings,
        ),
        _acc_item(
            "acc_zephyrus_stormdragon_wings",
            "Đôi Cánh Bão Long Phong Thần",
            "Phụ kiện Bay Tối Thượng (Bậc 4 Bão Tố): Đôi cánh rồng bão dựng khung xương thép bạc gắn cuộn sét hổ phách căng màng cánh xanh biển thẫm xé gió vượt mây, Nhảy Đôi, +44% Tốc chạy, +20% Sát thương, +18% Chí mạng & -26% Hồi lướt!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.44, "dmg_bonus": 0.20, "crit_bonus": 0.18, "dash_cdr": 0.26},
            GLOW_AMBER,
            "wings", {"jetpack": False, "relief": RELIEF_SCALES},
            {1: "chrono_navy", 2: "silver", 3: "gold_core", 4: "dark_steel", 5: "chrono_teal"},
            EMI_TEMPEST_AMBER, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_zephyrus_stormdragon_wings,
        ),
    ]

    # ==========================================================================
    # 66 UNIQUE 4-INGREDIENT CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS)
    # 66/66 unique (station, frozenset(ing.keys())) signatures · ZERO collisions
    # Ingredients STRICTLY: 3 of the 8 Batch 09 shared materials + 1 distinct,
    # slot-specific purely base-craftable non-boss-locked material verified in
    # `data/gamedata_compiled.json`!
    # Batch 09 materials:
    #   mat_skyship_brass_ingot, mat_storm_cloud_silk, mat_zephyr_wind_turbine,
    #   mat_tempest_amber_crystal, mat_aether_propeller_hub, mat_sky_barometer_coil,
    #   mat_thunder_copper_cable, mat_horizon_glass_optic
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_brass_skyship
        _recipe("helm_engineer_brass_skyship", "station_furnace", {"mat_skyship_brass_ingot": 4, "mat_horizon_glass_optic": 3, "mat_sky_barometer_coil": 2, "mat_abyssal_porthole": 2}),
        _recipe("chest_engineer_brass_skyship", "station_furnace", {"mat_skyship_brass_ingot": 6, "mat_aether_propeller_hub": 4, "mat_sky_barometer_coil": 3, "mat_boiler_plate": 3}),
        _recipe("greaves_engineer_brass_skyship", "station_furnace", {"mat_skyship_brass_ingot": 5, "mat_aether_propeller_hub": 3, "mat_thunder_copper_cable": 3, "mat_steam_piston": 2}),

        # Set 02: engineer_tempest_turbine
        _recipe("helm_engineer_tempest_turbine", "station_workbench", {"mat_zephyr_wind_turbine": 4, "mat_aether_propeller_hub": 3, "mat_horizon_glass_optic": 3, "mat_prism_lens": 2}),
        _recipe("chest_engineer_tempest_turbine", "station_workbench", {"mat_zephyr_wind_turbine": 6, "mat_skyship_brass_ingot": 5, "mat_tempest_amber_crystal": 4, "mat_pressure_hull_plate": 3}),
        _recipe("greaves_engineer_tempest_turbine", "station_workbench", {"mat_zephyr_wind_turbine": 4, "mat_aether_propeller_hub": 4, "mat_storm_cloud_silk": 3, "mat_frost_piston": 3}),

        # Set 03: engineer_sky_lightningrod
        _recipe("helm_engineer_sky_lightningrod", "station_altar", {"mat_thunder_copper_cable": 5, "mat_sky_barometer_coil": 3, "mat_tempest_amber_crystal": 3, "mat_tesla_transformer": 2}),
        _recipe("chest_engineer_sky_lightningrod", "station_altar", {"mat_thunder_copper_cable": 6, "mat_skyship_brass_ingot": 5, "mat_tempest_amber_crystal": 4, "mat_faraday_mesh": 3}),
        _recipe("greaves_engineer_sky_lightningrod", "station_altar", {"mat_thunder_copper_cable": 5, "mat_sky_barometer_coil": 4, "mat_aether_propeller_hub": 3, "mat_servo_motor": 3}),

        # Set 04: storm_dragon_melee
        _recipe("helm_storm_dragon_melee", "station_furnace", {"mat_skyship_brass_ingot": 5, "mat_tempest_amber_crystal": 4, "mat_thunder_copper_cable": 3, "mat_boreal_lens": 2}),
        _recipe("chest_storm_dragon_melee", "station_furnace", {"mat_skyship_brass_ingot": 7, "mat_tempest_amber_crystal": 5, "mat_zephyr_wind_turbine": 4, "mat_glacial_plate": 4}),
        _recipe("greaves_storm_dragon_melee", "station_furnace", {"mat_skyship_brass_ingot": 5, "mat_tempest_amber_crystal": 4, "mat_aether_propeller_hub": 3, "mat_hydro_piston": 2}),

        # Set 05: sky_corsair_ranger
        _recipe("helm_sky_corsair_ranger", "station_workbench", {"mat_storm_cloud_silk": 4, "mat_horizon_glass_optic": 3, "mat_skyship_brass_ingot": 4, "mat_deepsea_lens": 2}),
        _recipe("chest_sky_corsair_ranger", "station_workbench", {"mat_storm_cloud_silk": 5, "mat_skyship_brass_ingot": 5, "mat_zephyr_wind_turbine": 3, "mat_bulkhead_rib_frame": 3}),
        _recipe("greaves_sky_corsair_ranger", "station_workbench", {"mat_storm_cloud_silk": 4, "mat_zephyr_wind_turbine": 3, "mat_horizon_glass_optic": 3, "mat_clockwork_spring": 3}),

        # Set 06: cumulus_archmage_mage
        _recipe("helm_cumulus_archmage_mage", "station_altar", {"mat_storm_cloud_silk": 4, "mat_sky_barometer_coil": 4, "mat_horizon_glass_optic": 3, "mat_boreal_prism_core": 2}),
        _recipe("chest_cumulus_archmage_mage", "station_altar", {"mat_storm_cloud_silk": 6, "mat_tempest_amber_crystal": 4, "mat_horizon_glass_optic": 4, "item_bar_aether": 5}),
        _recipe("greaves_cumulus_archmage_mage", "station_altar", {"mat_storm_cloud_silk": 4, "mat_sky_barometer_coil": 3, "mat_thunder_copper_cable": 3, "mat_superconductor_ring": 2}),

        # Set 07: zephyr_falconer_summoner
        _recipe("helm_zephyr_falconer_summoner", "station_altar", {"mat_zephyr_wind_turbine": 4, "mat_storm_cloud_silk": 4, "mat_tempest_amber_crystal": 3, "mat_cyber_sensor": 2}),
        _recipe("chest_zephyr_falconer_summoner", "station_altar", {"mat_storm_cloud_silk": 6, "mat_zephyr_wind_turbine": 4, "mat_aether_propeller_hub": 4, "mat_aether_capacitor": 3}),
        _recipe("greaves_zephyr_falconer_summoner", "station_altar", {"mat_storm_cloud_silk": 4, "mat_zephyr_wind_turbine": 4, "mat_tempest_amber_crystal": 3, "mat_nautilus_servo": 2}),

        # Set 08: gale_glider_rogue
        _recipe("helm_gale_glider_rogue", "station_workbench", {"mat_storm_cloud_silk": 4, "mat_aether_propeller_hub": 3, "mat_horizon_glass_optic": 3, "mat_vacuum_diode": 2}),
        _recipe("chest_gale_glider_rogue", "station_workbench", {"mat_storm_cloud_silk": 5, "mat_aether_propeller_hub": 4, "mat_thunder_copper_cable": 4, "mat_glacial_bulkhead": 2}),
        _recipe("greaves_gale_glider_rogue", "station_workbench", {"mat_storm_cloud_silk": 4, "mat_aether_propeller_hub": 3, "mat_zephyr_wind_turbine": 3, "mat_flywheel_disc": 3}),

        # Set 09: aegis_skybastion_paladin
        _recipe("helm_aegis_skybastion_paladin", "station_altar", {"mat_skyship_brass_ingot": 5, "mat_tempest_amber_crystal": 4, "mat_sky_barometer_coil": 4, "mat_aurora_circuit": 2}),
        _recipe("chest_aegis_skybastion_paladin", "station_altar", {"mat_skyship_brass_ingot": 7, "mat_tempest_amber_crystal": 5, "mat_aether_propeller_hub": 5, "mat_steam_core": 3}),
        _recipe("greaves_aegis_skybastion_paladin", "station_altar", {"mat_skyship_brass_ingot": 5, "mat_thunder_copper_cable": 4, "mat_sky_barometer_coil": 4, "mat_ballast_valve": 3}),

        # Set 10: windchime_maestro_bard
        _recipe("helm_windchime_maestro_bard", "station_workbench", {"mat_storm_cloud_silk": 4, "mat_sky_barometer_coil": 4, "mat_zephyr_wind_turbine": 3, "mat_neon_tube": 2}),
        _recipe("chest_windchime_maestro_bard", "station_workbench", {"mat_storm_cloud_silk": 5, "mat_sky_barometer_coil": 4, "mat_tempest_amber_crystal": 3, "mat_aurora_fiber": 4}),
        _recipe("greaves_windchime_maestro_bard", "station_workbench", {"mat_storm_cloud_silk": 4, "mat_sky_barometer_coil": 3, "mat_horizon_glass_optic": 3, "mat_coolant_valve": 2}),

        # Set 11: barometer_reaper_alchemist
        _recipe("helm_barometer_reaper_alchemist", "station_workbench", {"mat_sky_barometer_coil": 4, "mat_horizon_glass_optic": 3, "mat_tempest_amber_crystal": 3, "mat_pressure_regulator": 2}),
        _recipe("chest_barometer_reaper_alchemist", "station_workbench", {"mat_sky_barometer_coil": 5, "mat_storm_cloud_silk": 4, "mat_thunder_copper_cable": 4, "mat_cryo_condenser": 2}),
        _recipe("greaves_barometer_reaper_alchemist", "station_workbench", {"mat_sky_barometer_coil": 4, "mat_tempest_amber_crystal": 4, "mat_storm_cloud_silk": 3, "mat_alchemical_valve": 2}),

        # Set 12: horizon_astrolabe_chrono
        _recipe("helm_horizon_astrolabe_chrono", "station_altar", {"mat_horizon_glass_optic": 4, "mat_sky_barometer_coil": 4, "mat_aether_propeller_hub": 3, "mat_polar_stabilizer": 2}),
        _recipe("chest_horizon_astrolabe_chrono", "station_altar", {"mat_horizon_glass_optic": 5, "mat_sky_barometer_coil": 5, "mat_tempest_amber_crystal": 4, "mat_aether_coil_bus": 2}),
        _recipe("greaves_horizon_astrolabe_chrono", "station_altar", {"mat_horizon_glass_optic": 4, "mat_sky_barometer_coil": 4, "mat_zephyr_wind_turbine": 3, "mat_cryo_coil": 2}),

        # 15 Engineer Skyship & Tempest Accessories + Tier-3 Wings
        _recipe("acc_brass_aviator_goggles", "station_workbench", {"mat_skyship_brass_ingot": 4, "mat_horizon_glass_optic": 4, "mat_storm_cloud_silk": 3, "mat_cyber_circuit": 2}),
        _recipe("acc_twin_turbine_rigger_belt", "station_altar", {"mat_zephyr_wind_turbine": 5, "mat_skyship_brass_ingot": 4, "mat_sky_barometer_coil": 4, "mat_pressure_gauge": 3}),
        _recipe("acc_skyship_grappling_winch", "station_furnace", {"mat_skyship_brass_ingot": 5, "mat_thunder_copper_cable": 5, "mat_aether_propeller_hub": 3, "mat_brass_gear": 4}),
        _recipe("acc_brass_propeller_glider_wings", "station_altar", {"mat_aether_propeller_hub": 6, "mat_skyship_brass_ingot": 5, "mat_storm_cloud_silk": 5, "mat_turbine_blade": 4}),
        _recipe("acc_cloud_sail_paraglider_pack", "station_altar", {"mat_storm_cloud_silk": 7, "mat_zephyr_wind_turbine": 5, "mat_sky_barometer_coil": 4, "mat_steam_valve": 3}),
        _recipe("acc_sky_sextant_compass", "station_workbench", {"mat_horizon_glass_optic": 4, "mat_skyship_brass_ingot": 4, "mat_sky_barometer_coil": 3, "mat_brass_ingot": 4}),
        _recipe("acc_pocket_barometer_watch", "station_workbench", {"mat_sky_barometer_coil": 5, "mat_skyship_brass_ingot": 4, "mat_horizon_glass_optic": 3, "mat_solder_bar": 3}),
        _recipe("acc_riveted_brass_skygauntlet", "station_furnace", {"mat_skyship_brass_ingot": 5, "mat_tempest_amber_crystal": 4, "mat_aether_propeller_hub": 3, "item_bar_copper": 6}),
        _recipe("acc_propeller_spur_skyboots", "station_workbench", {"mat_aether_propeller_hub": 5, "mat_zephyr_wind_turbine": 4, "mat_storm_cloud_silk": 4, "mat_copper_piping": 4}),
        _recipe("acc_storm_anchor_heels", "station_furnace", {"mat_skyship_brass_ingot": 5, "mat_thunder_copper_cable": 4, "mat_sky_barometer_coil": 4, "item_bar_iron": 6}),
        _recipe("acc_hullplate_ram_buckler", "station_furnace", {"mat_skyship_brass_ingot": 5, "mat_tempest_amber_crystal": 4, "mat_thunder_copper_cable": 4, "mat_abyssal_ingot": 4}),
        _recipe("acc_tempest_bulkhead_aegis", "station_altar", {"mat_skyship_brass_ingot": 7, "mat_horizon_glass_optic": 4, "mat_thunder_copper_cable": 5, "mat_cryo_ingot": 4}),
        _recipe("acc_copper_arrester_pauldron", "station_workbench", {"mat_thunder_copper_cable": 5, "mat_skyship_brass_ingot": 5, "mat_sky_barometer_coil": 3, "mat_arc_coil": 3}),
        _recipe("acc_storm_capacitor_bracer", "station_furnace", {"mat_thunder_copper_cable": 5, "mat_tempest_amber_crystal": 4, "mat_sky_barometer_coil": 3, "mat_hv_capacitor": 3}),
        _recipe("acc_altitude_manifold_pack", "station_furnace", {"mat_sky_barometer_coil": 5, "mat_zephyr_wind_turbine": 4, "mat_skyship_brass_ingot": 4, "mat_liquid_nitrogen_canister": 3}),

        # 15 Multi-Class Skyship & Tempest Accessories + Tier-4 Wings
        _recipe("acc_stormdragon_claw_emblem", "station_furnace", {"mat_tempest_amber_crystal": 5, "mat_skyship_brass_ingot": 5, "mat_thunder_copper_cable": 3, "mat_tesla_ingot": 4}),
        _recipe("acc_horizon_spyglass_sight", "station_workbench", {"mat_horizon_glass_optic": 5, "mat_zephyr_wind_turbine": 4, "mat_skyship_brass_ingot": 4, "mat_neon_filament": 3}),
        _recipe("acc_cumulus_prism_codex_clasp", "station_altar", {"mat_horizon_glass_optic": 5, "mat_tempest_amber_crystal": 4, "mat_storm_cloud_silk": 4, "item_crystal_aether": 5}),
        _recipe("acc_zephyr_falcon_mantle_clasp", "station_altar", {"mat_storm_cloud_silk": 5, "mat_zephyr_wind_turbine": 4, "mat_tempest_amber_crystal": 4, "mat_voltaic_cell": 3}),
        _recipe("acc_cloud_hook_karambit_badge", "station_workbench", {"mat_storm_cloud_silk": 4, "mat_thunder_copper_cable": 4, "mat_aether_propeller_hub": 4, "mat_dynamo_magnet": 3}),
        _recipe("acc_skybastion_sun_kite", "station_altar", {"mat_skyship_brass_ingot": 6, "mat_tempest_amber_crystal": 5, "mat_storm_cloud_silk": 4, "mat_mag_core": 3}),
        _recipe("acc_brass_windchime_brooch", "station_workbench", {"mat_skyship_brass_ingot": 4, "mat_sky_barometer_coil": 4, "mat_storm_cloud_silk": 4, "mat_copper_coil": 4}),
        _recipe("acc_barometer_elixir_satchel", "station_workbench", {"mat_sky_barometer_coil": 4, "mat_storm_cloud_silk": 4, "mat_tempest_amber_crystal": 4, "mat_electrolyte_salt": 3}),
        _recipe("acc_thunder_coil_signet", "station_altar", {"mat_thunder_copper_cable": 5, "mat_tempest_amber_crystal": 4, "mat_sky_barometer_coil": 4, "mat_frost_salt_crystal": 3}),
        _recipe("acc_horizon_sundial_chronometer", "station_altar", {"mat_horizon_glass_optic": 4, "mat_sky_barometer_coil": 5, "mat_skyship_brass_ingot": 4, "mat_cryo_radiator": 2}),
        _recipe("acc_gale_jet_spurs", "station_furnace", {"mat_zephyr_wind_turbine": 5, "mat_aether_propeller_hub": 4, "mat_tempest_amber_crystal": 4, "mat_frost_capacitor": 3}),
        _recipe("acc_hull_rivet_bulwark", "station_furnace", {"mat_skyship_brass_ingot": 6, "mat_sky_barometer_coil": 4, "mat_aether_propeller_hub": 4, "item_brick": 12}),
        _recipe("acc_aether_condenser_flask_charm", "station_altar", {"mat_horizon_glass_optic": 5, "mat_storm_cloud_silk": 4, "mat_sky_barometer_coil": 4, "mat_permafrost_crystal": 3}),
        _recipe("acc_aether_jet_turbine_wings", "station_altar", {"mat_zephyr_wind_turbine": 7, "mat_aether_propeller_hub": 6, "mat_thunder_copper_cable": 5, "mat_blueprint_rail_cannon": 2}),
        _recipe("acc_zephyrus_stormdragon_wings", "station_altar", {"mat_storm_cloud_silk": 7, "mat_tempest_amber_crystal": 6, "mat_zephyr_wind_turbine": 6, "mat_blueprint_tesla_coil": 2}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
