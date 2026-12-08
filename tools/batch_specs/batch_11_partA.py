"""Batch 11 — Part A: Kỹ Sư Tử Linh Động Cơ Hồn & Địa Ngục U Minh — Weapons & Tools (70 Items + 70 Recipes).

Tier 9 Hardmode | Theme: Necro-Engine Soul-Machinery, Ectoplasm Turbines, Spectral Emerald-Teal &
Bone-Ivory Phylactery Tech, Underworld Brass-Obsidian Furnaces, Runic Grave-Chains.

Breakdown (EXACTLY 70 unique items + 70 unique crafting recipes, 70/70 bespoke 3D sculptors):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Soul-Furnace Gatling, Ectoplasm Mortar Sentry, Phylactery Beam Spire,
                             Bone-Piston Flak Battery, Grave-Chain Harpoon Turret, Underworld Rune-Coil Pylon,
                             Malphas Lich-Engine Siege Cannon | dmg 105..134)
      * engineer_drone   x6 (Mechanical Servo-Skull Drone, Ectoplasm Thruster Pod, Bone-Rotor Recon,
                             Soul-Lantern Laser Drone, Grave-Chain Swarmer, Phylactery Shield Interceptor | dmg 100..128)
      * engineer_railgun x7 (Ectoplasm Carbine, Grave-Chain Riveter, Soul-Optic Sniper, Hellfurnace Bellows,
                             Phylactery Lance, Ossuary Gauss Ring, Malphas Lich Cannon | 320.0..444.0 DPS <= 450)
      * engineer_tesla   x6 (Ectoplasm Spire Coil, Phylactery Urn Inductor, Necro Capacitor Rack,
                             Ribcage Arc Twin, Soul-Mirror Dish, Malphas Lich Arc | 320.0..439.0 DPS <= 450)
      * engineer_wrench  x6 (Soul-Optic Spanner, Bone Hex Socket, Furnace Caliper, Grave Ratchet Gear,
                             Ossuary Pipe Wrench, Malphas Phylactery Calibrator | 318.8..444.4 DPS <= 450 — NO skeleton key!)
      * engineer_mine    x6 (Ectoplasm Tripod Pod, Phylactery Spike Buoy, Grave Saw Disc, Soul-Furnace Canister,
                             Runic Ossuary Cube, Malphas Soul Core | 319.1..440.8 DPS <= 450, min_band_emi >= 45)
      * pickaxe          x4 (Mining power 375, 388, 402, 415 | combat dmg 56..66, 280.0..330.0 DPS < Melee min 354.8!)
  - 28 Necro-Engine & Underworld Multi-Class Weapons (All 10 other classes | 325.0..442.9 DPS <= 450):
      * melee_wave x4 (354.8..441.7 DPS >= 350) | ranger x4 | mage x3 (Chained Obsidian Rune-Slab — NOT a book! + 2 staves)
      * summoner (2x grave-chain/bone-spine whips + 1x bone-moth staff) x3 | rogue x3
      * paladin x3 (Flared Censer-Maul vs Raven-Beak Warhammer + Soul-Lance | strictly "Thánh Kỵ Sĩ")
      * bard x2 (Bone Xylophone-Lute & Spectral Cello-Harp — NO hand-bell!) | alchemist x2
      * reaper x2 (Twin-Pronged Lich Sovereign Scythes) | chronomancer x2 (Soul-Vortex & Underworld-Eclipse Orbs — NO hourglass!)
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
    RELIEF_NEMES_STRIPES,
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

# High-contrast Necro-Engine Soul-Machinery & Underworld Selective HDR Emissives: (peak_rgb, mid_glow_rgb)
# STRICT ALBEDO-EMISSIVE HUE MATCH: every M3 palette MUST match its exact emissive & glow hue!
# NEVER place M3 on organic shroud cloth, parchment, wood, or plain ivory bone — strictly soul-flame cores,
# spectral runes, lenses, arcs, crystals, ectoplasm canisters & phylactery gems!
EMI_SPECTRAL_EMERALD = ((226, 255, 200), (92, 244, 118))     # matches M3="lime_core"
EMI_ECTOPLASM_CYAN = ((222, 254, 255), (56, 224, 255))       # matches M3="cyan_core"
EMI_NECRO_VIOLET = ((244, 222, 255), (178, 86, 255))         # matches M3="void_core"
EMI_HELLFURNACE_AMBER = ((255, 240, 196), (255, 140, 38))    # matches M3="flame_core"
EMI_SOUL_GOLD = ((255, 252, 206), (255, 204, 54))            # matches M3="gold_core"
EMI_PHYLACTERY_RUBY = ((255, 224, 226), (255, 58, 78))       # matches M3="crimson_core"
EMI_WRAITH_MAGENTA = ((255, 226, 248), (248, 86, 188))       # matches M3="magenta_core"

# Canonical core-material -> emissive-pair map (guarantees 100% albedo-emissive harmony)
CORE_EMI_MAP: dict[str, tuple[tuple[int, int, int], tuple[int, int, int]]] = {
    "lime_core": EMI_SPECTRAL_EMERALD,
    "cyan_core": EMI_ECTOPLASM_CYAN,
    "void_core": EMI_NECRO_VIOLET,
    "flame_core": EMI_HELLFURNACE_AMBER,
    "gold_core": EMI_SOUL_GOLD,
    "crimson_core": EMI_PHYLACTERY_RUBY,
    "magenta_core": EMI_WRAITH_MAGENTA,
}

# Canonical core-material -> matching HUD/VFX glow RGB
CORE_GLOW_MAP: dict[str, list[float]] = {
    "lime_core": [0.36, 0.96, 0.48],
    "cyan_core": [0.24, 0.92, 0.98],
    "void_core": [0.72, 0.36, 1.0],
    "flame_core": [1.0, 0.54, 0.16],
    "gold_core": [1.0, 0.84, 0.24],
    "crimson_core": [1.0, 0.26, 0.36],
    "magenta_core": [0.98, 0.38, 0.76],
}


# ==============================================================================
# BESPOKE 3D NECRO-ENGINE & UNDERWORLD SCULPT BUILDERS (ALL 70 ICONIC SILHOUETTES!)
# ==============================================================================

# --- 1. ENGINEER TURRET SCULPTORS (ALL 7 BESPOKE) ---

def _build_soul_furnace_gatling_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soul-Furnace Gatling Turret: heavy iron tripod, glowing emerald firebox belly, dorsal exhaust chimney & quad bone-clamped barrels."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.48
        sc.sculpt_capsule((math.cos(la) * 8.6, 1.8, math.sin(la) * 7.6), (-1.8, 9.2, 0.0), 1.65, 1.95, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((-2.2, 14.4, 0.0), (9.8, 8.2, 8.4), 1.3, M1, 2, relief=RELIEF_VORONOI_BASALT)
    # Underslung glowing emerald soul-furnace firebox drum visible from FRT, SIDE & LOW!
    sc.sculpt_capsule((-2.2, 10.2, -4.6), (-2.2, 10.2, 4.6), 2.8, 2.8, M3, 3, flat_caps=True)
    # Side brass furnace grate louvers & glowing side inspection windows
    for sz in (-4.4, 4.4):
        sc.add_ring_torus((-2.2, 14.6, sz), 2.5, 0.7, M2, 4, n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((-2.2, 14.6, sz), (1.9, 1.9, 1.3), M3, 5)
    # Dorsal underworld furnace smokestack chimney & blazing soul-flame crown vent (shines from TOP!)
    sc.sculpt_capsule((-3.4, 18.2, 0.0), (-3.4, 24.4, 0.0), 2.2, 2.6, M2, 6, flat_caps=True)
    sc.add_ring_torus((-3.4, 24.4, 0.0), 3.0, 0.85, M1, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((-3.4, 26.2, 0.0), (2.7, 2.8, 2.7), M3, 8, n_sides=8)
    # Quad rotary gatling barrels pointing +X with brass clamp ring & glowing emerald muzzle lenses
    for by, bz in [(-2.0, -2.0), (-2.0, 2.0), (2.0, -2.0), (2.0, 2.0)]:
        sc.sculpt_capsule((1.8, 15.0 + by, bz), (11.6, 15.8 + by, bz), 1.2, 1.15, M1, 9, flat_caps=True)
        sc.add_faceted_gem((12.2, 15.9 + by, bz), (1.5, 1.5, 1.5), M3, 10, n_sides=6)
    sc.add_ring_torus((7.8, 15.5, 0.0), 3.9, 1.05, M2, 11, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)


def _build_ectoplasm_mortar_sentry_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ectoplasm Mortar Sentry: stepped basalt dais, twin rear pressurized ectoplasm urns, bronze recoil pistons & upturned phylactery bell."""
    sc.add_beveled_box((-1.4, 4.2, 0.0), (14.8, 5.0, 12.6), 1.1, M1, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.80)
    sc.add_beveled_box((-2.4, 10.6, 0.0), (9.4, 7.6, 8.8), 1.25, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Rear twin upright bone-banded ectoplasm pressure urns with glowing cyan pressure bands
    for sz in (-2.7, 2.7):
        sc.sculpt_capsule((-6.8, 8.4, sz), (-6.8, 21.4, sz), 2.2, 2.0, M4, 3, flat_caps=True, relief=RELIEF_BONE_VEIN)
        sc.add_ring_torus((-6.8, 14.8, sz), 2.6, 1.0, M3, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((-6.8, 22.6, sz), (1.9, 1.8, 1.9), M3, 5, n_sides=6)
    # Twin side bronze recoil damper pistons flanking the mortar barrel
    for sz in (-4.8, 4.8):
        sc.sculpt_capsule((-1.4, 10.4, sz), (5.6, 16.6, sz), 1.55, 1.3, M2, 6)
        sc.sculpt_ellipsoid((-2.4, 10.6, sz), (2.1, 2.1, 1.5), M3, 7)
    # Wide upturned underworld mortar bell (+X/+Y) loaded with a blazing cyan ectoplasm bomb orb!
    sc.sculpt_capsule((-0.2, 13.4, 0.0), (9.2, 22.2, 0.0), 3.3, 4.9, M2, 8, flat_caps=True)
    sc.add_ring_torus((8.8, 21.8, 0.0), 5.0, 1.25, M1, 9, rot_mat=rot_y(90.0) @ rot_x(-42.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((10.4, 23.4, 0.0), (3.9, 3.9, 3.9), M3, 10, n_sides=8)


def _build_phylactery_beam_spire_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Phylactery Beam Spire: crypt pedestal, vertical brass-ribbed phylactery cage cradling hovering violet gem & twin focusing prongs."""
    sc.add_beveled_box((-1.4, 4.0, 0.0), (14.4, 4.8, 12.6), 1.1, M4, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.76)
    sc.add_ring_torus((-1.4, 7.2, 0.0), 5.8, 1.25, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((-2.6, 12.4, 0.0), (8.8, 7.6, 8.4), 1.2, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Dorsal ribbed brass phylactery reactor cage housing a blazing violet soul-crystal!
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((-3.0 + math.cos(sa) * 3.4, 16.0, math.sin(sa) * 3.4), (-3.0 + math.cos(sa) * 2.2, 25.0, math.sin(sa) * 2.2), 0.95, 0.85, M2, 4)
    sc.add_ring_torus((-3.0, 24.8, 0.0), 2.8, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((-3.0, 20.4, 0.0), (3.4, 4.2, 3.4), M3, 6, n_sides=8)
    # Side glowing phylactery conduit lenses + rear condenser crystal
    for sz in (-4.6, 4.6):
        sc.sculpt_ellipsoid((-2.6, 12.4, sz), (2.4, 2.4, 1.5), M3, 7)
    sc.add_faceted_gem((-7.2, 12.8, 0.0), (2.5, 2.9, 2.7), M3, 8, n_sides=6)
    # Forward twin-prong focusing beam spire (+X/+Y) with tilted brass collar & violet beam prism
    rm = rot_y(90.0) @ rot_x(-18.0)
    sc.add_ring_torus((4.2, 15.6, 0.0), 5.2, 1.15, M2, 9, rot_mat=rm, n_seg=18, n_sides=8)
    for sz in (-3.4, 3.4):
        sc.sculpt_capsule((0.4, 14.0, sz), (9.0, 17.2, sz * 0.7), 1.2, 0.95, M2, 10)
    sc.add_crystal_prism((1.4, 14.6, 0.0), (0.95, 0.31, 0.0), 12.6, 3.4, M3, 11, n_sides=6, tip_frac=0.35)


def _build_bone_piston_flak_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone-Piston Flak Battery: toothed underworld gear base, curved bone-rib blast shield, side hydraulic pistons & twin upturned flak barrels."""
    sc.add_beveled_box((-1.6, 4.2, 0.0), (14.4, 4.8, 12.6), 1.0, M1, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.78)
    sc.add_ring_torus((-1.6, 7.2, 0.0), 6.2, 1.35, M4, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((-2.2, 12.4, 0.0), (9.4, 8.2, 8.8), 1.25, M1, 3, relief=RELIEF_VORONOI_BASALT)
    # Curved forward ivory-bone ribbed blast shield plate (STRICTLY non-emissive M2 bone!)
    sc.add_beveled_box((2.4, 14.8, 0.0), (2.4, 10.6, 10.8), 0.65, M2, 4, rot_mat=rot_z(-14.0), relief=RELIEF_BONE_VEIN)
    # Side glowing furnace pressure cores + dorsal bone-cradled rangefinder optic
    for sz in (-4.8, 4.8):
        sc.sculpt_ellipsoid((-2.2, 12.4, sz), (2.5, 2.5, 1.6), M3, 5)
    sc.sculpt_capsule((-5.8, 18.8, 0.0), (1.4, 22.8, 0.0), 1.55, 2.1, M4, 6, flat_caps=True)
    sc.add_faceted_gem((2.0, 23.2, 0.0), (2.5, 2.5, 2.5), M3, 7, n_sides=8)
    # Twin upturned heavy bone-piston flak barrels (+X/+Y) with blazing hellfire ember muzzles
    for bz in (-2.5, 2.5):
        sc.sculpt_capsule((1.8, 14.2, bz), (11.6, 20.8, bz), 1.8, 2.0, M1, 8, flat_caps=True)
        sc.add_ring_torus((7.8, 18.2, bz), 2.35, 0.7, M2, 9, rot_mat=rot_y(90.0) @ rot_x(-33.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((12.2, 21.2, bz), (2.0, 2.0, 2.0), M3, 10)
    sc.add_faceted_gem((-7.2, 12.6, 0.0), (2.6, 3.0, 3.0), M3, 11, n_sides=6)


def _build_grave_chain_harpoon_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grave-Chain Harpoon Turret: four-legged iron anchor base, twin rotary chain-winch drums, heavy breech & rail-mounted barbed harpoon."""
    for li in range(4):
        la = li * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((math.cos(la) * 8.4, 1.8, math.sin(la) * 7.6), (-1.4, 8.6, 0.0), 1.6, 1.85, M2, 1)
    sc.add_beveled_box((-2.2, 13.6, 0.0), (9.8, 7.6, 8.2), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Twin prominent side brass grave-chain winch drums (+/-Z) glowing crimson at hubs!
    for sz in (-5.2, 5.2):
        sc.add_ring_torus((-2.2, 13.8, sz), 3.6, 1.25, M4, 3, n_seg=16, n_sides=6)
        sc.add_faceted_gem((-2.2, 13.8, sz), (2.3, 2.3, 2.0), M3, 4, n_sides=6)
    # Heavy slotted harpoon launch rail (+X) with crimson electromagnetic drive strip & giant barbed spear!
    sc.add_beveled_box((4.4, 16.0, 0.0), (11.6, 3.6, 4.4), 0.7, M2, 5, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((0.2, 18.2, 0.0), (11.2, 20.6, 0.0), 1.6, 1.4, M3, 6)
    sc.add_crystal_prism((9.2, 20.2, 0.0), (0.98, 0.21, 0.0), 6.2, 2.7, M3, 7, n_sides=4)
    # Twin swept underworld iron harpoon barbs flaring behind the spearhead
    for sz in (-1.0, 1.0):
        sc.sculpt_capsule((10.6, 20.5, sz * 1.4), (6.4, 19.8, sz * 4.4), 1.15, 0.75, M4, 8)
    # Rear crimson power cell & ventral glowing anchor core
    sc.add_faceted_gem((-7.6, 14.0, 0.0), (2.6, 3.2, 3.2), M3, 9, n_sides=8)
    sc.sculpt_ellipsoid((-1.4, 8.8, 0.0), (3.0, 2.2, 3.0), M3, 10)


def _build_underworld_rune_pylon_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Underworld Rune-Coil Pylon: octagonal obsidian obelisk plinth, 4 bone-verdigris buttresses, 3 floating rune rings & apex necropolis crystal."""
    sc.add_beveled_box((0.0, 4.2, 0.0), (14.4, 4.8, 12.6), 1.1, M1, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.76)
    sc.add_ring_torus((0.0, 10.0, 0.0), 6.2, 1.5, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)
    # 4 curved ivory-bone & verdigris necropolis arch buttresses
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((math.cos(sa) * 5.8, 5.8, math.sin(sa) * 5.8), (math.cos(sa) * 2.6, 17.6, math.sin(sa) * 2.6), 1.35, 1.1, M4, 3, relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((0.0, 6.2, 0.0), (0.0, 25.4, 0.0), 2.5, 1.3, M1, 4, relief=RELIEF_VORONOI_BASALT)
    for ri in range(3):
        sc.add_ring_torus((0.0, 14.2 + ri * 3.6, 0.0), 5.4 - ri * 0.9, 1.0, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Blazing cyan underworld core + oversized apex crystal + flanking arc needles
    sc.add_faceted_gem((0.0, 10.0, 0.0), (3.6, 3.8, 3.6), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (4.1, 4.3, 4.1), M3, 7, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 17.2, 0.0), (sx * 7.8, 22.8, 0.0), 1.05, 0.85, M2, 8)
        sc.add_crystal_prism((sx * 7.4, 22.2, 0.0), (sx * 0.45, 0.89, 0.0), 4.2, 1.65, M3, 9, n_sides=4)


def _build_malphas_lich_siege_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Malphas Lich-Engine Siege Cannon: stepped crypt dais, sweeping bone rib-wings, crowned phylactery reactor & colossal barrel."""
    sc.add_beveled_box((-1.4, 4.4, 0.0), (15.2, 5.4, 13.4), 1.1, M1, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.74)
    sc.add_beveled_box((-2.0, 11.2, 0.0), (10.4, 8.0, 9.4), 1.25, M1, 2, relief=RELIEF_FLUTED_ARMOR, top_scale=0.84)
    # Sweeping skeletal bone-and-gold ribcage recoil wings flaring off both flanks (+/-Z, strictly non-emissive M4/M2!)
    for sz in (-1.0, 1.0):
        wpts = [(-2.6, 13.4, sz * 4.4), (-5.2, 20.6, sz * 8.6), (-3.0, 26.8, sz * 6.0)]
        sc.add_spline_tube(wpts, [2.5, 2.2, 1.0], [1.7, 1.45, 0.72], M4, 3, relief=RELIEF_BONE_VEIN, n_rings=14, n_sides=8)
        sc.add_ring_torus((-2.0, 11.2, sz * 4.8), 2.3, 0.65, M2, 4, n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((-2.0, 11.2, sz * 4.8), (1.7, 1.7, 1.3), M3, 5)
    # Twin intersecting golden Lich crown rings cradling dorsal blazing emerald phylactery reactor
    sc.add_ring_torus((-2.4, 22.0, 0.0), 5.0, 1.15, M2, 6, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-2.4, 22.0, 0.0), 5.0, 0.95, M4, 7, rot_mat=rot_x(45.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((-2.4, 22.0, 0.0), (3.9, 4.0, 3.9), M3, 8, n_sides=8)
    # Grand Lich-Engine siege barrel (+X) with twin golden containment rings & giant emerald beam core
    sc.sculpt_capsule((1.8, 13.0, 0.0), (11.0, 14.2, 0.0), 2.95, 2.45, M1, 9, flat_caps=True)
    for rx in (5.0, 8.6):
        sc.add_ring_torus((rx, 13.4 + (rx - 5.0) * 0.12, 0.0), 3.55, 0.95, M2, 10, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((10.0, 14.0, 0.0), (1.0, 0.11, 0.0), 5.8, 2.65, M3, 11, n_sides=6)


# --- 2. ENGINEER DRONE SCULPTORS (ALL 6 BESPOKE MECHANICAL ROTORS / JETS / LENSES / MINI-CANNONS!) ---

def _build_servo_skull_automaton_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mechanical Servo-Skull Drone: riveted ivory-brass skull chassis, emerald monocle optic lens, dorsal twin coaxial rotors & jaw mini-blaster."""
    # Armored skull cranium shell (non-emissive M1 ivory bone!) with riveted brass brow band & iron cheek plates
    sc.sculpt_ellipsoid((0.0, 15.0, 0.0), (6.0, 5.8, 6.2), M1, 1, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((0.0, 16.4, 0.0), 6.2, 1.1, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Mechanical brass chin mandible & forward jaw mini-blaster barrel (+Z)
    sc.add_beveled_box((0.0, 10.6, 2.2), (6.8, 3.4, 5.2), 0.75, M4, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 10.2, 3.6), (0.0, 10.0, 9.0), 1.55, 1.35, M2, 4, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.0, 9.6), (1.75, 1.75, 1.6), M3, 5)
    # Oversized brass-rimmed emerald optic monocle lens (+X/+Z) & twin glowing cyber-eye lenses!
    sc.add_ring_torus((2.4, 15.2, 5.4), 2.8, 0.85, M2, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((2.4, 15.2, 5.8), (2.2, 2.2, 1.9), M3, 7, n_sides=8)
    sc.sculpt_ellipsoid((-2.4, 15.2, 5.4), (1.75, 1.75, 1.5), M3, 8)
    # Dorsal mast & spinning crossed twin coaxial brass-steel rotor blades (clearly mechanical!)
    sc.sculpt_capsule((0.0, 20.4, 0.0), (0.0, 24.4, 0.0), 1.4, 1.15, M4, 9)
    sc.add_beveled_box((0.0, 24.0, 0.0), (17.2, 1.3, 2.2), 0.3, M2, 10, rot_mat=rot_y(24.0))
    sc.add_beveled_box((0.0, 24.0, 0.0), (2.2, 1.3, 17.2), 0.3, M4, 11, rot_mat=rot_y(24.0))
    sc.add_faceted_gem((0.0, 25.4, 0.0), (2.4, 2.0, 2.4), M3, 12, n_sides=6)
    # Rear brass thruster exhaust & side sensor pods (+/-X)
    sc.add_ring_torus((0.0, 14.8, -5.8), 3.2, 1.0, M2, 13, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.8, -6.4), (2.5, 2.5, 2.0), M3, 14)
    for sx in (-6.4, 6.4):
        sc.sculpt_ellipsoid((sx, 14.6, 0.0), (1.8, 2.1, 2.1), M2, 15)
        sc.sculpt_ellipsoid((sx * 1.12, 14.6, 0.0), (1.25, 1.4, 1.4), M3, 16)


def _build_ectoplasm_thruster_pod_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ectoplasm Thruster Pod Drone: pressurized turbine hull, large cyan front lens dish, twin gimbaled jet-thrusters & polar vents."""
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (6.4, 6.2, 6.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Forward brass-verdigris ringed cyan ectoplasm optic lens dish (+Z)
    sc.add_ring_torus((0.0, 14.8, 5.4), 5.0, 1.35, M2, 2, n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 14.8, 5.6), (4.0, 4.0, 2.8), M3, 3, n_sides=8)
    # Rear exhaust jet nozzle (-Z) + dorsal & ventral turbine vent crystals (vivid from TOP & LOW!)
    sc.add_ring_torus((0.0, 14.8, -5.8), 3.3, 1.0, M4, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.8, -6.2), (2.6, 2.6, 2.0), M3, 5)
    sc.add_faceted_gem((0.0, 21.4, 0.0), (3.1, 2.6, 3.1), M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 8.2, 0.0), (3.1, 2.4, 3.1), M3, 7, n_sides=6)
    # Twin articulated side bronze jet-thruster pods (+/-X) with glowing forward & aft plasma nozzles
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.8, 14.8, 0.0), (sx * 9.8, 15.6, 0.0), 1.4, 1.2, M2, 8)
        sc.sculpt_capsule((sx * 10.2, 15.6, -3.6), (sx * 10.2, 15.6, 3.8), 2.35, 1.95, M4, 9, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 10.2, 15.6, 4.2), (1.8, 1.8, 1.5), M3, 10)
        sc.sculpt_ellipsoid((sx * 10.2, 15.6, -4.0), (1.9, 1.9, 1.5), M3, 11)


def _build_bone_rotor_recon_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone-Rotor Recon Drone: hexagonal obsidian recon hub, 4 radial bone-ring ducted fans, front rangefinder & twin underslung cannons."""
    sc.add_beveled_box((0.0, 14.6, 0.0), (10.4, 7.6, 10.4), 2.0, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 14.6, 0.0), 6.2, 1.2, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing golden front rangefinder optic (+Z) & rear telemetry beacon (-Z)
    sc.add_faceted_gem((0.0, 15.0, 5.6), (3.5, 3.5, 2.2), M3, 3, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 15.0, -5.6), (2.6, 2.6, 1.8), M3, 4)
    # 4 radial articulated bone-strut ducted rotor fans
    for ri in range(4):
        ra = ri * math.tau / 4.0 + math.pi / 4.0
        rx, rz = math.cos(ra) * 10.2, math.sin(ra) * 10.2
        sc.sculpt_capsule((0.0, 16.0, 0.0), (rx, 17.8, rz), 1.25, 1.05, M2, 5, relief=RELIEF_BONE_VEIN)
        sc.add_ring_torus((rx, 18.6, rz), 2.9, 0.9, M4, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((rx, 18.6, rz), (1.75, 1.5, 1.75), M3, 7)
    # Dorsal bone antenna spire & twin underslung darksteel mini-cannons
    sc.sculpt_capsule((0.0, 18.6, 0.0), (0.0, 25.4, 0.0), 1.4, 0.9, M2, 8)
    sc.add_crystal_prism((0.0, 24.4, 0.0), (0.0, 1.0, 0.0), 4.8, 1.9, M3, 9, n_sides=4)
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 9.6, -1.6), (sx, 9.2, 5.4), 1.5, 1.2, M4, 10, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 9.2, 6.0), (1.6, 1.6, 1.5), M3, 11)


def _build_soul_lantern_laser_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soul-Lantern Laser Drone: domed brass-ringed saucer lantern, giant forward stepped laser lens barrel, top dome & twin rear ion jets."""
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (8.6, 4.8, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 0.0), 9.4, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    # Forward stepped brass soul-lantern laser lens cannon jutting along +Z
    sc.sculpt_capsule((0.0, 14.6, 4.4), (0.0, 14.6, 10.6), 3.1, 3.8, M2, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 14.6, 10.4), 3.9, 0.95, M4, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 14.6, 10.8), (3.3, 3.3, 2.2), M3, 5, n_sides=8)
    # Top & bottom blazing violet soul-lantern reactor domes (vivid from TOP & LOW!)
    sc.add_faceted_gem((0.0, 20.0, 0.0), (4.2, 3.2, 4.2), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 9.8, 0.0), (3.8, 2.6, 3.8), M3, 7, n_sides=8)
    # Twin rear bone-and-brass ion mini-thruster pods flanking -Z
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 14.2, -4.4), (sx, 14.2, -9.8), 2.1, 1.7, M4, 8, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 14.2, -10.2), (1.85, 1.85, 1.6), M3, 9)


def _build_grave_chain_swarmer_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grave-Chain Swarmer Drone: swept forward-angled delta fuselage, crimson sensor cockpit, under-wing rotary guns & twin rear jets."""
    sc.sculpt_capsule((0.0, 14.6, -7.8), (0.0, 14.6, 7.6), 2.8, 3.4, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Blazing crimson faceted cockpit optic, nose beam prism & ventral sensor dome
    sc.add_faceted_gem((0.0, 17.8, 1.6), (2.7, 2.4, 4.0), M3, 2, n_sides=6)
    sc.add_crystal_prism((0.0, 14.4, 6.8), (0.0, 0.0, 1.0), 4.6, 1.85, M3, 3, n_sides=4)
    sc.add_faceted_gem((0.0, 11.4, 0.8), (2.8, 2.2, 3.4), M3, 4, n_sides=6)
    # Swept forward-angled bronze-ribbed delta wings + under-wing mini-cannons + rear plasma thrusters
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.6, 15.2, 1.2), (sx * 8.6, 17.4, -1.6), (sx * 12.6, 15.0, -4.4)]
        sc.add_spline_tube(wpts, [2.8, 2.4, 1.15], [1.45, 1.25, 0.65], M2, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 6.4, 12.4, -4.4), (sx * 6.4, 12.2, 5.0), 1.65, 1.35, M4, 6, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 6.4, 12.2, 5.6), (1.75, 1.75, 1.5), M3, 7)
        sc.sculpt_ellipsoid((sx * 6.4, 12.4, -4.8), (1.9, 1.9, 1.5), M3, 8)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 2.6, 18.6, -5.8), (1.6, 4.8, 4.2), 0.4, M2, 9, rot_mat=rot_z(-sx * 20.0), top_scale=0.52)


def _build_phylactery_shield_interceptor_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Phylactery Shield Interceptor Drone: hexagonal phylactery orbital hull, twin ribbed bone-gold wing arrays, top dish & emerald laser."""
    sc.add_beveled_box((0.0, 14.8, 0.0), (8.6, 8.6, 9.2), 1.6, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Twin extended bone-and-gold ward reflector wing arrays (+/-X, non-emissive bone ribs!)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.2, 14.8, 0.0), (sx * 6.8, 14.8, 0.0), 1.35, 1.35, M2, 2)
        sc.add_beveled_box((sx * 10.2, 14.8, 0.0), (6.4, 9.4, 1.8), 0.45, M4, 3, rot_mat=rot_x(18.0), relief=RELIEF_BONE_VEIN)
        sc.add_beveled_box((sx * 10.2, 14.8, 0.0), (6.8, 2.0, 2.3), 0.35, M2, 4, rot_mat=rot_x(18.0))
        sc.sculpt_ellipsoid((sx * 13.6, 14.8, 0.0), (1.55, 1.85, 1.55), M3, 5)
    # Forward stepped emerald phylactery beam cannon (+Z) + glowing rear jet ring (-Z)
    sc.sculpt_capsule((0.0, 14.6, 4.2), (0.0, 14.6, 9.8), 2.4, 1.8, M2, 6, flat_caps=True)
    sc.add_crystal_prism((0.0, 14.6, 8.8), (0.0, 0.0, 1.0), 4.8, 2.15, M3, 7, n_sides=6)
    sc.add_ring_torus((0.0, 14.6, -5.2), 3.4, 1.05, M3, 8, n_seg=16, n_sides=6)
    # Dorsal tilted golden shield-uplink dish + ventral phylactery core
    sc.add_ring_torus((0.0, 21.8, -0.4), 4.6, 1.05, M2, 9, rot_mat=rot_x(64.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (3.0, 2.9, 3.0), M3, 10, n_sides=8)
    sc.add_faceted_gem((0.0, 9.8, 0.0), (3.1, 2.2, 3.1), M3, 11, n_sides=6)


# --- 3. ENGINEER RAILGUN SCULPTORS (ALL 7 BESPOKE & CLEARLY DISTINCT!) ---

def _build_ectoplasm_carbine_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ectoplasm Carbine Railgun: bone-ribbed stock, beveled emerald ectoplasm chamber & wide flared brass accelerator hood."""
    sc.add_beveled_box((-2.4, 4.2, 0.0), (5.6, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(13.0), relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 3.8, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (9.4, 8.6, 4.8), 1.3, M1, 3, relief=RELIEF_FLUTED_ARMOR, top_scale=0.72)
    sc.add_faceted_gem((0.0, 12.8, 2.8), (3.0, 3.0, 1.9), M3, 4, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, -2.8), (2.8, 2.8, 1.7), M3, 4, n_sides=6)
    for sx in (-2.7, 2.7):
        sc.sculpt_capsule((sx, 16.8, 0.0), (sx, 29.8, 0.0), 1.15, 1.05, M2, 5)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.2, 0.0), 1.85, 1.5, M3, 6)
    sc.sculpt_capsule((0.0, 28.8, 0.0), (0.0, 34.4, 0.0), 2.5, 4.8, M2, 7, flat_caps=True)
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 4.4, 2.6, M3, 8, n_sides=3)


def _build_grave_chain_riveter_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grave-Chain Riveter Railgun: heavy iron frame, protruding circular chain-rivet drum (-X), serrated rails & hellfire striker tip."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.6, 7.8, 3.4), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 13.0, 0.0), (8.2, 9.2, 4.8), 1.1, M1, 3, relief=RELIEF_VORONOI_BASALT)
    # Protruding circular rotary grave-chain rivet drum on -X flank!
    sc.add_ring_torus((-5.8, 15.2, 0.0), 4.2, 1.45, M2, 4, n_seg=18, n_sides=8)
    sc.add_faceted_gem((-5.8, 15.2, 0.0), (2.8, 2.8, 2.8), M3, 5, n_sides=6)
    # Twin heavy notched underworld iron accelerator jaws + glowing hellfire rivet rod
    for sx in (-3.2, 3.2):
        sc.add_beveled_box((sx, 23.6, 0.0), (2.1, 13.6, 2.6), 0.45, M2, 6, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.2, 0.0), 1.9, 1.5, M3, 7)
    sc.add_faceted_gem((0.0, 13.0, 2.8), (2.8, 3.0, 1.8), M3, 8, n_sides=8)
    sc.add_crystal_prism((0.0, 29.8, 0.0), (0.0, 1.0, 0.0), 6.6, 2.8, M3, 9, n_sides=4)


def _build_soul_optic_sniper_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soul-Optic Sniper Railgun: extended stepped brass soul-lantern scope (+X), circular rune-dial (-X) & ultra-long parallel rails."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.4, 8.0, 3.2), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-4.8, 8.6, 0.0), (-7.8, 4.0, 0.0), 1.75, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (7.0, 9.2, 4.2), 1.0, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Extended stepped brass soul-lantern sniper scope mounted along +X
    sc.sculpt_capsule((5.4, 9.8, 0.0), (5.4, 24.0, 0.0), 1.55, 2.4, M2, 4, flat_caps=True)
    for sy in (13.6, 18.8):
        sc.add_ring_torus((5.4, sy, 0.0), 2.2, 0.55, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((5.4, 24.6, 0.0), (2.3, 1.5, 2.3), M3, 6)
    # Circular underworld brass rangefinder ring protruding on -X flank
    sc.add_ring_torus((-5.2, 15.6, 0.0), 3.4, 0.9, M2, 7, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.2, 15.6, 0.0), (2.1, 2.1, 2.0), M3, 8)
    for sx in (-2.3, 2.3):
        sc.add_beveled_box((sx, 25.4, 0.0), (1.55, 17.6, 2.2), 0.4, M2, 9)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 34.4, 0.0), 1.55, 1.15, M3, 10)
    sc.add_crystal_prism((0.0, 33.2, 0.0), (0.0, 1.0, 0.0), 4.4, 2.0, M3, 11, n_sides=6)


def _build_hellfurnace_bellows_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hellfurnace Bellows Cannon: 5 graduated bronze underworld exhaust chimney pipes stepping symmetrically around a golden soul-ember core."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.6, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.2, 0.0), (8.6, 7.8, 4.8), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sx, top_y in [(-4.8, 25.4), (-2.4, 29.2), (0.0, 32.6), (2.4, 29.2), (4.8, 25.4)]:
        sc.sculpt_capsule((sx, 15.6, 0.0), (sx, top_y, 0.0), 1.45, 1.35, M2 if sx != 0.0 else M1, 4, flat_caps=True)
        sc.sculpt_ellipsoid((sx, top_y + 0.5, 0.0), (1.25, 1.25, 1.25), M3, 5)
    sc.add_ring_torus((0.0, 20.6, 0.0), 5.6, 1.2, M3, 6, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 24.4, 0.0), 4.2, 0.9, M2, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 4.6, 2.2, M3, 8, n_sides=6)


def _build_phylactery_lance_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Phylactery Lance Railgun: twin tall parallel violet phylactery capacitor tubes flanking breech & tapered bone-ringed spire lance."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.6, 7.8, 3.4), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 13.0, 0.0), (7.6, 9.6, 4.6), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 11.4, 0.0), (sx, 21.8, 0.0), 2.15, 2.15, M3, 4, flat_caps=True)
        for ry in (13.4, 19.6):
            sc.add_ring_torus((sx, ry, 0.0), 2.45, 0.58, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 31.8, 0.0), 2.6, 1.35, M2, 6, flat_caps=True, relief=RELIEF_BONE_VEIN)
    for ri in range(3):
        sc.add_ring_torus((0.0, 21.6 + ri * 3.8, 0.0), 3.6 - ri * 0.55, 0.72, M1, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 30.8, 0.0), (0.0, 1.0, 0.0), 6.2, 2.4, M3, 8, n_sides=4)


def _build_ossuary_gauss_ring_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ossuary Gauss Ring Rifle: wide tilted bone-verdigris rune accelerator ring near muzzle with 4 angled fang inductor arms."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0), relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.6, 9.2, 4.8), 1.15, M1, 3, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((0.0, 12.6, 2.9), (2.7, 2.9, 1.8), M3, 4, n_sides=8)
    for sx in (-2.8, 2.8):
        sc.add_beveled_box((sx, 23.4, 0.0), (1.9, 14.2, 2.4), 0.45, M2, 5)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 33.0, 0.0), 1.7, 1.3, M3, 6)
    sc.add_ring_torus((0.0, 28.4, 0.0), 6.6, 1.3, M2, 7, rot_mat=rot_x(82.0), n_seg=20, n_sides=8)
    for vi in range(4):
        va = vi * math.tau / 4.0 + math.pi / 4.0
        mx, mz = math.cos(va) * 6.8, math.sin(va) * 6.8
        sc.add_beveled_box((mx, 28.8, mz), (2.8, 2.6, 2.0), 0.4, M4, 8, rot_mat=rot_y(-math.degrees(va)))
        sc.sculpt_ellipsoid((mx * 0.85, 29.4, mz * 0.85), (1.45, 1.45, 1.45), M3, 9)
    sc.add_faceted_gem((0.0, 33.4, 0.0), (2.8, 3.0, 2.8), M3, 10, n_sides=8)


def _build_malphas_lich_cannon_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Malphas Lich-Engine Cannon: sweeping skeletal ribcage recoil shrouds flaring wide off both flanks & emerald muzzle halo."""
    sc.add_beveled_box((-2.4, 4.4, 0.0), (6.2, 8.2, 3.6), 0.95, M4, 1, rot_mat=rot_z(13.0), relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((-5.4, 8.8, 0.0), (-8.6, 4.0, 0.0), 1.9, 1.55, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (10.0, 9.6, 5.4), 1.25, M1, 3, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((0.0, 12.8, 3.2), (3.1, 3.3, 2.0), M3, 4, n_sides=8)
    # Sweeping curved skeletal bone-gold rib shrouds flaring off +/-X (STRICTLY non-emissive bone!)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.8, 15.2, 0.0), (sx * 9.4, 21.0, 0.0), (sx * 8.2, 28.4, 0.0)]
        sc.add_spline_tube(wpts, [2.6, 2.3, 1.1], [1.7, 1.5, 0.8], M4, 5, relief=RELIEF_BONE_VEIN, n_rings=14, n_sides=8)
        sc.sculpt_capsule((sx * 4.4, 18.6, 0.0), (sx * 8.4, 21.8, 0.0), 0.95, 0.85, M3, 6)
    sc.sculpt_capsule((0.0, 16.6, 0.0), (0.0, 29.8, 0.0), 2.75, 2.4, M1, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 16.8, 2.2), (0.0, 29.6, 2.2), 1.4, 1.2, M3, 8)
    sc.add_ring_torus((0.0, 31.2, 0.0), 5.6, 1.35, M3, 9, rot_mat=rot_x(28.0), n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 31.2, 0.0), 6.2, 1.0, M2, 10, rot_mat=rot_x(80.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 31.4, 0.0), (3.5, 3.7, 3.5), M3, 11, n_sides=8)


# --- 4. ENGINEER TESLA / SOUL-ARC COIL SCULPTORS (ALL 6 BESPOKE!) ---

def _build_ectoplasm_spire_coil_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ectoplasm Spire Coil: underworld transformer box, tall central emerald spire, 3 tilted brass choke rings & twin spark horns."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.2, 9.8, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.8, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.4), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    sc.add_faceted_gem((0.0, 12.2, -3.4), (2.6, 2.6, 1.6), M3, 3, n_sides=8)
    sc.add_crystal_prism((0.0, 15.6, 0.0), (0.0, 1.0, 0.0), 19.2, 2.5, M3, 4, n_sides=6, tip_frac=0.38)
    for ri in range(3):
        ry = 18.6 + ri * 4.0
        rr = 5.6 - ri * 1.0
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.0, M2 if ri % 2 == 0 else M1, 5, rot_mat=rot_x(78.0) @ rot_z(14.0 if ri % 2 == 0 else -14.0), n_seg=16, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 2.4, 24.4, 0.0), (sx * 5.8, 30.8, 0.0), 1.05, 0.75, M2, 6)
        sc.sculpt_ellipsoid((sx * 6.0, 31.2, 0.0), (1.55, 1.55, 1.55), M3, 7)


def _build_phylactery_urn_inductor_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Phylactery Urn Inductor: bone-bronze arched cross-yoke cradling 3 upturned underworld phylactery urns blazing with cyan arcs."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.6, 7.6, 5.4), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.2), (2.8, 2.9, 1.8), M3, 3, n_sides=6)
    sc.sculpt_capsule((0.0, 15.8, 0.0), (0.0, 26.8, 0.0), 1.85, 1.45, M2, 4)
    sc.sculpt_capsule((-7.2, 23.0, 0.0), (7.2, 23.0, 0.0), 1.3, 1.3, M2, 5)
    sc.sculpt_capsule((0.0, 26.0, 0.0), (0.0, 31.4, 0.0), 2.2, 3.9, M2, 6, flat_caps=True)
    sc.add_faceted_gem((0.0, 32.0, 0.0), (3.1, 3.3, 3.1), M3, 7, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.6, 22.8, 0.0), (sx * 8.4, 27.6, 0.0), 1.6, 3.0, M1, 8, flat_caps=True)
        sc.add_faceted_gem((sx * 8.8, 28.4, 0.0), (2.4, 2.4, 2.4), M3, 9, n_sides=6)


def _build_necro_capacitor_rack_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Necro Capacitor Rack: crypt-iron lantern frame holding twin tall glowing violet Leyden ectoplasm tubes & gothic collector arch."""
    sc.sculpt_capsule((-2.6, 2.2, 0.0), (-0.8, 9.4, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 10.6, 0.0), (13.6, 3.6, 5.4), 0.85, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 24.2, 0.0), (13.2, 2.6, 4.8), 0.7, M2, 3)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 12.2, 0.0), (sx, 23.0, 0.0), 2.85, 2.85, M3, 4, flat_caps=True)
        for ry in (14.4, 17.8, 21.0):
            sc.add_ring_torus((sx, ry, 0.0), 3.15, 0.62, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx, 26.0, 0.0), (1.9, 1.8, 1.9), M2, 6)
        apts = [(sx, 26.2, 0.0), (sx * 0.62, 30.6, 0.0), (0.0, 31.4, 0.0)]
        sc.add_spline_tube(apts, [1.25, 1.15, 1.0], [1.1, 1.0, 0.9], M2, 7, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 12.2, 0.0), (0.0, 29.8, 0.0), 1.45, 1.25, M4, 8)
    sc.add_faceted_gem((0.0, 31.8, 0.0), (3.5, 3.8, 3.5), M3, 9, n_sides=8)


def _build_ribcage_arc_twin_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ribcage Arc Twin Coil: twin parallel bone-ringed tesla pylon towers bridged by two crackling horizontal hellfire arcs."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (11.6, 7.2, 5.4), 1.2, M1, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((0.0, 12.4, 3.3), (2.9, 3.0, 1.8), M3, 3, n_sides=8)
    for sx in (-4.2, 4.2):
        sc.sculpt_capsule((sx, 15.8, 0.0), (sx, 29.8, 0.0), 1.85, 1.45, M2, 4, flat_caps=True, relief=RELIEF_BONE_VEIN)
        for ry in (18.8, 22.8, 26.8):
            sc.add_ring_torus((sx, ry, 0.0), 2.65, 0.72, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 31.0, 0.0), (2.4, 2.6, 2.4), M3, 6, n_sides=6)
    for ay in (20.8, 27.2):
        zpts = [(-3.8, ay, 0.4), (-1.2, ay + 1.6, 0.4), (1.4, ay - 1.4, 0.4), (3.8, ay, 0.4)]
        sc.add_spline_tube(zpts, [1.3, 1.4, 1.4, 1.3], [1.0, 1.05, 1.05, 1.0], M3, 7, n_rings=10, n_sides=6)


def _build_soul_mirror_dish_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soul-Mirror Dish Gun: wide tilted concave underworld verdigris-obsidian reflector dish with 3 tripod rods & crimson focal crystal."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.4, 7.6, 5.4), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.3), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    sc.add_ring_torus((0.0, 20.0, 0.0), 7.8, 1.65, M2, 4, rot_mat=rot_x(72.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 23.6, 0.0), 5.6, 1.15, M3, 5, rot_mat=rot_x(72.0), n_seg=18, n_sides=6)
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(sa) * 7.0, 19.6, math.sin(sa) * 4.4), (0.0, 29.2, 0.0), 1.15, 0.85, M2, 6)
    sc.add_faceted_gem((0.0, 29.6, 0.0), (4.4, 4.8, 4.4), M3, 7, n_sides=8)


def _build_malphas_lich_arc_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Malphas Lich Arc: circular runic drum topped by sweeping twin horned bone-gold prongs & crackling cyan storm core."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((0.0, 13.8, 0.0), 5.6, 1.65, M2, 2, n_seg=20, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (4.6, 4.6, 3.0), M3, 3)
    for sx in (-1.0, 1.0):
        fpts = [(sx * 3.6, 17.6, 0.0), (sx * 8.8, 23.6, 0.0), (sx * 7.8, 30.2, 0.0), (sx * 3.6, 34.0, 0.0)]
        sc.add_spline_tube(fpts, [2.35, 2.15, 1.55, 0.85], [1.65, 1.45, 1.1, 0.55], M4, 4, relief=RELIEF_BONE_VEIN, n_rings=16, n_sides=8)
        sc.add_faceted_gem((sx * 3.8, 33.8, 0.0), (1.9, 1.9, 1.9), M3, 5, n_sides=6)
    z1 = [(-6.6, 24.4, 0.5), (-2.0, 26.4, 0.5), (2.2, 23.0, 0.5), (6.6, 24.8, 0.5)]
    sc.add_spline_tube(z1, [1.25, 1.35, 1.35, 1.25], [1.0, 1.05, 1.05, 1.0], M3, 6, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 26.8, 0.0), (3.5, 3.9, 3.5), M3, 7, n_sides=8)


# --- 5. ENGINEER WRENCH SCULPTORS (ALL 6 DISTINCT — STRICTLY NO SKELETON KEY!) ---

def _build_soul_optic_spanner_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soul-Optic Spanner: S-curved shaft, rivet pommel, glowing emerald magnifier lug (-X) & bold crescent open jaw clamping soul-nut."""
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 11.4, 0.0), 2.25, 2.15, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_crystal_prism((0.0, 4.4, 0.0), (0.0, -1.0, 0.0), 4.0, 2.2, M2, 2, n_sides=6)
    spts = [(0.0, 10.6, 0.0), (-2.2, 16.4, 0.0), (1.4, 22.6, 0.0)]
    sc.add_spline_tube(spts, [2.4, 2.5, 2.6], [1.85, 1.9, 2.0], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    sc.add_ring_torus((-5.0, 16.4, 0.0), 3.1, 0.95, M2, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.0, 16.4, 0.0), (2.4, 2.4, 2.2), M3, 5)
    sc.add_ring_torus((1.6, 27.6, 0.0), 6.2, 1.9, M2, 6, arc_rad=math.pi * 1.48, start_rad=0.65, n_seg=18, n_sides=8)
    sc.add_faceted_gem((1.6, 27.6, 0.0), (3.3, 3.3, 3.4), M3, 7, n_sides=6)


def _build_bone_hex_socket_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone Hex Socket Wrench: fluted obsidian shaft topped by a 6-lugged ivory-bronze hex socket wheel & blazing cyan core."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.6, 0.0), 2.35, 2.2, M4, 1)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.2, 2.8), M2, 2)
    sc.add_beveled_box((0.0, 15.2, 0.0), (4.6, 12.6, 3.6), 0.85, M1, 3, relief=RELIEF_BONE_VEIN)
    for sz in (-1.9, 1.9):
        sc.sculpt_capsule((0.0, 10.8, sz), (0.0, 19.6, sz), 1.0, 1.0, M3, 4)
    sc.add_ring_torus((0.0, 25.4, 0.0), 5.6, 1.75, M2, 5, n_seg=18, n_sides=8)
    for bi in range(6):
        ba = bi * math.tau / 6.0
        sc.add_crystal_prism((math.cos(ba) * 5.2, 25.4 + math.sin(ba) * 5.2, 0.0), (math.cos(ba), math.sin(ba), 0.0), 4.8, 1.75, M1 if bi % 2 == 0 else M2, 6 + bi, n_sides=4)
    sc.add_faceted_gem((0.0, 25.4, 0.0), (4.1, 4.1, 3.9), M3, 12, n_sides=8)


def _build_furnace_caliper_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Furnace Caliper Wrench: graduated underworld steel beam, circular amber pressure gauge (-X) & twin sliding vernier jaws (+X)."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.4, 0.0), 2.35, 2.2, M4, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 3.1, 1.0, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 16.4, 0.0), (4.8, 15.8, 3.8), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-5.0, 16.4, 0.0), 3.8, 1.15, M2, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.0, 16.4, 0.0), (3.1, 3.1, 2.6), M3, 5)
    sc.add_beveled_box((3.2, 27.0, 0.0), (11.0, 4.2, 4.0), 0.75, M2, 6)
    sc.add_beveled_box((7.2, 24.0, 0.0), (3.2, 4.8, 3.8), 0.65, M2, 7)
    sc.add_beveled_box((2.6, 19.6, 0.0), (9.4, 3.4, 3.8), 0.7, M1, 8)
    sc.add_faceted_gem((0.0, 27.0, 0.0), (3.0, 3.0, 3.5), M3, 9, n_sides=6)


def _build_grave_ratchet_gear_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grave Ratchet Gear Wrench: enclosed circular underworld ratchet-gear wheel head, blazing violet drive rim & 4 heavy chain lugs."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.6, 0.0), 2.4, 2.2, M4, 1)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.3, 2.8), M2, 2)
    sc.add_beveled_box((0.0, 14.8, 0.0), (5.0, 11.4, 3.8), 0.9, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sz in (-2.0, 2.0):
        sc.sculpt_capsule((0.0, 11.0, sz), (0.0, 18.8, sz), 1.05, 1.05, M3, 4)
    sc.sculpt_ellipsoid((0.0, 25.4, 0.0), (6.6, 6.6, 3.8), M2, 5, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 25.4, 0.0), 7.2, 1.45, M3, 6, n_seg=20, n_sides=8)
    for fi in range(4):
        fa = fi * math.tau / 4.0 + math.pi / 4.0
        sc.add_beveled_box((math.cos(fa) * 8.6, 25.4 + math.sin(fa) * 8.6, 0.0), (3.4, 2.2, 3.4), 0.45, M4, 7, rot_mat=rot_z(math.degrees(fa)))
    sc.add_faceted_gem((0.0, 25.4, 0.0), (4.4, 4.4, 5.2), M3, 8, n_sides=8)


def _build_ossuary_pipe_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ossuary Pipe Wrench: heavy asymmetrical underworld pipe-wrench with serrated L-hook jaw (+X), knurled screw wheel & iron anvil (-X)."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 22.8, 0.0), 2.25, 2.4, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((0.0, 2.4, 0.0), 3.2, 1.05, M2, 2, n_seg=14, n_sides=6)
    # Knurled crimson-lit adjustment wheel collar gripping mid-upper shaft
    sc.add_ring_torus((0.0, 17.6, 0.0), 4.0, 1.25, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 17.6, 0.0), (3.2, 1.7, 3.2), M3, 4)
    # Heavy solid head housing with blunt anvil counterweight (-X) & stepped L-hook pipe jaw (+X)
    sc.add_beveled_box((0.0, 25.2, 0.0), (8.2, 7.2, 5.2), 1.15, M1, 5, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_capsule((-3.6, 25.2, 0.0), (-9.6, 25.2, 0.0), 3.1, 3.7, M2, 6, flat_caps=True)
    # Upper serrated L-hook pipe jaw + lower fixed heel jaw on +X
    sc.add_beveled_box((5.4, 29.0, 0.0), (9.2, 3.0, 4.2), 0.55, M2, 7)
    sc.add_beveled_box((8.6, 25.4, 0.0), (3.2, 6.2, 4.0), 0.55, M2, 8)
    sc.add_beveled_box((5.2, 21.8, 0.0), (6.6, 2.6, 4.0), 0.55, M1, 9)
    sc.add_faceted_gem((0.0, 25.2, 0.0), (3.6, 3.8, 5.0), M3, 10, n_sides=8)
    sc.sculpt_ellipsoid((9.2, 27.6, 0.0), (1.7, 1.8, 2.0), M3, 11)
    sc.add_crystal_prism((0.0, 28.8, 0.0), (0.0, 1.0, 0.0), 4.8, 2.2, M3, 12, n_sides=4)


def _build_malphas_phylactery_calibrator_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Malphas Phylactery Calibrator Wrench: wide swept bone-gold necrotech torque-arc clamp & blazing emerald phylactery spire."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.35, 2.2, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem((0.0, 2.2, 0.0), (2.9, 2.7, 2.8), M3, 2, n_sides=6)
    sc.add_beveled_box((0.0, 14.8, 0.0), (5.0, 11.2, 3.8), 0.9, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.0, 0.0), 10.2, 1.65, M2, 4, arc_rad=math.pi * 0.78, start_rad=math.pi * 0.11, n_seg=18, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 20.6, 0.0), (sx * 8.6, 26.8, 0.0), 1.4, 1.2, M4, 5, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((0.0, 26.0, 0.0), 4.6, 1.15, M1, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 26.0, 0.0), (3.9, 3.9, 4.5), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 30.8, 0.0), (0.0, 1.0, 0.0), 4.8, 2.0, M3, 8, n_sides=4)


# --- 6. ENGINEER MINE SCULPTORS (ALL 6 BESPOKE, min_band_emi >= 45 — NO CHALICES, NO HOURGLASSES, NO HAND-BELLS!) ---

def _build_ectoplasm_tripod_pod_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ectoplasm Tripod Pod Mine: tri-footed underworld containment drum, thick blazing emerald equator belt & polar lenses."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.4, 2.4, math.sin(la) * 8.4), (math.cos(la) * 4.6, 8.0, math.sin(la) * 4.6), 1.85, 2.05, M4, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (14.4, 10.4, 14.4), 2.3, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 8.2, 0.0), 7.8, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 15.8, 0.0), 7.8, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 12.0, 0.0), 8.2, 1.95, M3, 5, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    for si in range(4):
        ang = si * math.tau / 4.0 + math.pi / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_beveled_box((dx * 8.8, 12.0, dz * 8.8), (3.4, 3.2, 3.4), 0.55, M2, 6, rot_mat=rot_y(-math.degrees(ang)))
        sc.sculpt_ellipsoid((dx * 10.6, 12.0, dz * 10.6), (1.9, 1.9, 1.9), M3, 7)
    sc.add_faceted_gem((0.0, 19.6, 0.0), (5.0, 3.8, 5.0), M3, 8, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 6.0, 0.0), (4.7, 2.3, 4.7), M3, 9)


def _build_phylactery_spike_buoy_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Phylactery Spike Buoy Mine: faceted octahedral contact mine, thick cyan equator ring, 4 bone contact horns & polar detonator gems."""
    sc.add_faceted_gem((0.0, 14.0, 0.0), (8.4, 8.8, 8.4), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 2.0, M3, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    for si in range(4):
        ang = si * math.tau / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 7.8, 14.0, dz * 7.8), (dx, 0.0, dz), 4.6, 1.9, M2, 3, n_sides=4)
        sc.sculpt_ellipsoid((dx * 11.4, 14.0, dz * 11.4), (1.85, 1.85, 1.85), M3, 4)
    sc.add_ring_torus((0.0, 20.4, 0.0), 4.2, 1.05, M4, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (4.6, 4.0, 4.6), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 5.2, 0.0), (4.4, 3.6, 4.4), M3, 7, n_sides=8)


def _build_grave_saw_disc_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grave Saw Disc Mine: hexagonal soulsteel shrapnel disc, dual violet plasma rings, 6 angled bronze saw blades & tall central core."""
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 2.2, M1, 1, rot_mat=rot_x(90.0), n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 16.4, 0.0), 7.6, 1.75, M3, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 11.6, 0.0), 7.6, 1.75, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for bi in range(6):
        ba = bi * math.tau / 6.0 + 0.25
        dx, dz = math.cos(ba), math.sin(ba)
        sc.add_beveled_box((dx * 9.8, 14.0, dz * 9.8), (4.2, 2.8, 1.8), 0.4, M2, 4 + bi, rot_mat=rot_y(-math.degrees(ba)) @ rot_x(26.0))
    sc.add_faceted_gem((0.0, 14.0, 0.0), (5.5, 7.1, 5.5), M3, 10, n_sides=8)


def _build_soul_furnace_canister_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soul-Furnace Canister Mine: tilted horizontal blazing hellfire furnace fuel tube locked in copper-iron cage & polar igniters."""
    rm = rot_z(12.0) @ rot_y(-16.0)
    sc.sculpt_capsule((-7.8, 13.0, 0.0), (7.8, 15.2, 0.0), 5.2, 5.2, M3, 1, flat_caps=True)
    for bx in (-5.0, 0.0, 5.0):
        sc.add_ring_torus((bx, 14.1 + bx * 0.14, 0.0), 6.2, 1.45, M2 if bx != 0 else M1, 2, rot_mat=rm @ rot_y(90.0), n_seg=18, n_sides=8)
    for bi in range(4):
        ba = bi * math.tau / 4.0 + math.pi / 4.0
        dy, dz = math.cos(ba) * 6.0, math.sin(ba) * 6.0
        sc.sculpt_capsule((-8.2, 13.0 + dy, dz), (8.2, 15.2 + dy, dz), 1.15, 1.15, M4, 3)
    for sx, cy in ((-1.0, 12.8), (1.0, 15.4)):
        sc.sculpt_ellipsoid((sx * 8.4, cy, 0.0), (2.4, 5.4, 5.4), M1, 4)
        sc.add_faceted_gem((sx * 10.8, cy + sx * 0.3, 0.0), (3.8, 4.4, 4.4), M3, 5, n_sides=8)
    sc.add_beveled_box((0.0, 21.0, 0.0), (6.4, 2.2, 3.4), 0.5, M2, 6, rot_mat=rm)
    sc.add_faceted_gem((0.0, 23.2, 0.0), (3.0, 2.8, 3.0), M3, 7, n_sides=6)


def _build_runic_ossuary_cube_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Runic Ossuary Cube Mine: tilted chamfered obsidian rune-box with 6 blazing crimson soul-seal faces & twin bone-brass hoops."""
    rm = rot_y(24.0) @ rot_x(18.0) @ rot_z(12.0)
    sc.add_beveled_box((0.0, 14.0, 0.0), (13.6, 13.6, 13.6), 2.2, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    for axis in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        av = rm @ (axis[0] * 6.8, axis[1] * 6.8, axis[2] * 6.8)
        sc.add_faceted_gem((float(av[0]), 14.0 + float(av[1]), float(av[2])), (4.4, 4.4, 4.4), M3, 2, rot_mat=rm, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 0.0), 10.2, 1.25, M2, 3, rot_mat=rot_x(62.0) @ rot_y(20.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 0.0), 10.0, 1.1, M4, 4, rot_mat=rot_x(-36.0) @ rot_y(-28.0), n_seg=20, n_sides=6)


def _build_malphas_soul_core_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Malphas Soul Core Mine: armored tri-ribbed detonation sphere, blazing emerald equator, 3 skeletal fins & polar gems."""
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.6, 7.6, 7.6), M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.2, 2.05, M3, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 16.8, 0.0), 7.2, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.2, 0.0), 7.2, 1.0, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for fi in range(3):
        fa = fi * math.tau / 3.0 + 0.40
        dx, dz = math.cos(fa), math.sin(fa)
        sc.add_beveled_box((dx * 9.0, 14.0, dz * 9.0), (5.0, 9.6, 2.0), 0.5, M4, 5 + fi, rot_mat=rot_y(-math.degrees(fa)), top_scale=0.62, relief=RELIEF_BONE_VEIN)
        sc.sculpt_capsule((dx * 10.6, 10.4, dz * 10.6), (dx * 10.2, 17.6, dz * 10.2), 1.25, 1.1, M3, 8)
    sc.add_faceted_gem((0.0, 21.8, 0.0), (4.8, 4.0, 4.8), M3, 9, n_sides=8)
    sc.add_faceted_gem((0.0, 6.2, 0.0), (4.6, 3.8, 4.6), M3, 10, n_sides=8)


# --- 7. ENGINEER DRILL & PICKAXE SCULPTORS (ALL 4 BESPOKE!) ---

def _build_ectoplasm_auger_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ectoplasm Auger Drill: underworld gearbox housing, 3 tilted bronze exhaust fins & spiral emerald quartz-bone auger cone."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 11.0, 0.0), 2.5, 3.3, M4, 1)
    sc.add_beveled_box((0.0, 13.0, 0.0), (9.4, 7.8, 7.2), 1.4, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for vi in range(3):
        va = vi * math.tau / 3.0 + 0.35
        sc.add_beveled_box((math.cos(va) * 6.4, 15.8, math.sin(va) * 6.4), (4.4, 2.4, 1.6), 0.4, M2, 3, rot_mat=rot_y(-math.degrees(va)) @ rot_x(24.0))
    sc.add_faceted_gem((0.0, 13.0, 4.0), (2.8, 2.8, 1.9), M3, 4, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, -4.0), (2.5, 2.5, 1.7), M3, 4, n_sides=6)
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 33.8, 0.0), 4.2, 0.75, M2, 5, flat_caps=False)
    for fi in range(5):
        t = (fi + 0.45) / 5.0
        y = 17.6 + t * 14.0
        rad = 4.2 * (1.0 - t * 0.72)
        sc.add_ring_torus((0.0, y, 0.0), rad, 0.95, M3 if fi % 2 == 0 else M1, 6, rot_mat=rot_x(76.0) @ rot_z(20.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 4.4, 1.65, M3, 7, n_sides=4)


def _build_soulsteel_bone_breaker_pickaxe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soulsteel Bone-Breaker Pickaxe: fluted darksteel shaft, grave-chain ring pommel & sweeping twin curved bone-pick flukes with cyan veins."""
    sc.sculpt_capsule((0.0, 3.6, 0.0), (0.0, 30.2, 0.0), 1.9, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.4, 1.15, M2, 2, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 26.8, 0.0), (5.2, 4.6, 4.2), M2, 3, relief=RELIEF_FLUTED_ARMOR)
    pts = [(-13.4, 21.4, 0.0), (-6.8, 27.6, 0.0), (0.0, 29.2, 0.0), (6.8, 27.6, 0.0), (13.4, 21.4, 0.0)]
    sc.add_spline_tube(pts, [1.4, 3.1, 3.6, 3.1, 1.4], [1.1, 2.1, 2.5, 2.1, 1.1], M1, 4, relief=RELIEF_BONE_VEIN, n_rings=20, n_sides=10)
    sc.add_faceted_gem((0.0, 27.0, 0.0), (3.4, 3.6, 4.6), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 29.8, 0.0), (0.0, 1.0, 0.0), 5.4, 2.4, M3, 6, n_sides=4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 27.6, 2.1), (sx * 10.6, 23.8, 1.6), 1.25, 0.95, M3, 7)
        sc.sculpt_capsule((sx * 4.4, 27.6, -2.1), (sx * 10.6, 23.8, -1.6), 1.25, 0.95, M3, 7)
        sc.add_crystal_prism((sx * 11.4, 23.0, 0.0), (sx * 0.78, -0.62, 0.0), 4.2, 1.65, M3, 8, n_sides=4)


def _build_grave_twin_bore_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grave Twin-Bore Drill: wide dual-chamber underworld furnace casing & twin counter-rotating helical boring cones with central violet spire."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.8, 8.0, 6.6), 1.4, M1, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((0.0, 12.8, 3.7), (3.1, 3.1, 1.9), M3, 3, n_sides=8)
    sc.add_faceted_gem((0.0, 12.8, -3.7), (2.8, 2.8, 1.7), M3, 3, n_sides=8)
    for sx in (-3.4, 3.4):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 32.8, 0.0), 2.9, 0.65, M2, 4, flat_caps=False)
        for fi in range(4):
            t = (fi + 0.4) / 4.0
            y = 17.6 + t * 12.4
            rad = 3.0 * (1.0 - t * 0.68)
            sc.add_ring_torus((sx, y, 0.0), rad, 0.88, M3 if fi % 2 == 0 else M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0 if sx > 0 else -18.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 9.2, 2.1, M3, 6, n_sides=4)


def _build_malphas_phylactery_cutter_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Malphas Phylactery Cutter Drill: armored obsidian housing, 3 tilted gold-bone containment rings & towering emerald plasma-crystal bit."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 11.0, 0.0), 2.5, 3.3, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, 13.0, 0.0), (10.6, 8.2, 6.8), 1.4, M1, 2, relief=RELIEF_VORONOI_BASALT, top_scale=0.82)
    sc.add_faceted_gem((0.0, 13.0, 3.8), (3.0, 3.0, 1.9), M3, 3, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 17.6, 4.3, M3, 4, n_sides=6, tip_frac=0.60)
    for ri in range(3):
        ry = 18.8 + ri * 4.4
        rr = 5.6 - ri * 1.15
        sc.add_ring_torus((0.0, ry, 0.0), rr, 0.98, M2 if ri % 2 == 0 else M4, 5 + ri, rot_mat=rot_x(78.0) @ rot_z(16.0 if ri % 2 == 0 else -16.0), n_seg=16, n_sides=6)


# --- 8. MELEE SCULPTORS (ALL 4 DISTINCT SOULSTEEL / BONE / UNDERWORLD BLADES!) ---

def _build_soulsteel_reaver_saber(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soulsteel Reaver Saber: brass knuckle-bow D-guard, soul-gem pommel & curved heavy cavalry saber with blazing emerald edge."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 9.8, 0.0), 1.8, 1.95, M4, 1)
    sc.add_faceted_gem((0.0, 1.8, 0.0), (2.9, 2.7, 2.9), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 10.6, 0.0), 5.2, 1.35, M2, 3, rot_mat=rot_x(66.0), n_seg=18, n_sides=8)
    bow = [(0.0, 2.2, 0.0), (6.8, 5.4, 0.0), (7.6, 10.0, 0.0), (3.4, 11.4, 0.0)]
    sc.add_spline_tube(bow, [1.5, 1.8, 1.75, 1.5], [1.3, 1.45, 1.45, 1.3], M2, 4, n_rings=14, n_sides=8)
    sc.add_faceted_gem((0.0, 10.8, 0.0), (3.2, 3.4, 3.8), M3, 5, n_sides=8)
    bpts = [(0.0, 10.8, 0.0), (2.2, 18.8, 0.0), (5.4, 27.6, 0.0), (3.6, 35.8, 0.0)]
    sc.add_spline_tube(bpts, [4.6, 5.4, 4.4, 1.05], [1.95, 1.85, 1.5, 0.65], M1, 6, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=10)
    edge_outer = [(4.2, 13.4, 0.0), (6.8, 20.6, 0.0), (8.6, 27.8, 0.0), (4.6, 35.4, 0.0)]
    sc.add_spline_tube(edge_outer, [1.55, 1.75, 1.5, 0.95], [1.65, 1.75, 1.55, 0.95], M3, 7, n_rings=16, n_sides=8)
    for sz in (-1.7, 1.7):
        epts = [(1.4, 13.6, sz), (3.6, 20.4, sz), (6.0, 27.6, sz)]
        sc.add_spline_tube(epts, [1.45, 1.55, 1.25], [1.05, 1.05, 0.85], M3, 8, n_rings=12, n_sides=6)


def _build_bone_edge_claymore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone-Edge Claymore: massive ivory-bone two-handed broadsword with twin grave-chain guard rings & blazing cyan spine runes."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.8, 1.95, M4, 1)
    sc.add_ring_torus((0.0, 2.0, 0.0), 3.1, 1.05, M2, 2, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 10.6, 0.0), (15.2, 4.0, 4.4), 0.9, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-6.6, 6.6):
        sc.add_ring_torus((sx, 11.4, 0.0), 3.4, 1.05, M4, 4, n_seg=16, n_sides=6)
        sc.add_faceted_gem((sx, 11.4, 0.0), (2.4, 2.4, 2.8), M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 10.8, 0.0), (2.9, 3.2, 3.3), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 10.8, 0.0), (0.0, 36.4, 0.0), 5.9, 1.95, M1, M3, M2, part_id=7, guard_span=1.65)
    for si in range(3):
        sy = 16.4 + si * 5.2
        sc.add_crystal_prism((0.0, sy, 1.65), (0.0, 0.94, 0.34), 3.8, 1.55, M3, 8 + si, n_sides=4)


def _build_underworld_grave_glaive_halberd(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Underworld Grave Halberd: tall iron-chain polearm mounting hooked executioner axe blade (+X), curved bone beak (-X) & hellfire pike."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 28.0, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.2, 0.0), 2.9, 1.0, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 25.0, 0.0), (6.4, 6.8, 4.4), 1.0, M2, 3, relief=RELIEF_VORONOI_BASALT)
    apts = [(2.6, 29.6, 0.0), (8.4, 27.6, 0.0), (10.6, 22.8, 0.0), (7.6, 17.8, 0.0), (2.4, 19.6, 0.0)]
    sc.add_spline_tube(apts, [2.6, 3.8, 4.2, 3.4, 2.4], [1.45, 1.85, 1.95, 1.65, 1.35], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=8)
    epts = [(8.4, 27.8, 0.0), (11.2, 22.8, 0.0), (8.0, 17.6, 0.0)]
    sc.add_spline_tube(epts, [1.55, 1.85, 1.45], [1.1, 1.25, 1.0], M3, 5, n_rings=12, n_sides=6)
    fpts = [(-2.4, 26.2, 0.0), (-7.8, 25.4, 0.0), (-10.2, 21.8, 0.0)]
    sc.add_spline_tube(fpts, [2.2, 1.9, 0.95], [1.5, 1.3, 0.68], M2, 6, n_rings=10, n_sides=8)
    sc.add_faceted_gem((0.0, 25.0, 0.0), (3.1, 3.3, 3.6), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 27.6, 0.0), (0.0, 1.0, 0.0), 9.4, 2.7, M3, 8, n_sides=4)


def _build_malphas_sovereign_greatsword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Malphas Sovereign Greatsword: flaring skeletal bat-wing bone-gold guard, hovering violet phylactery heart & rune-split obsidian blade."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.4, 0.0), 1.8, 1.95, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem((0.0, 1.6, 0.0), (2.9, 2.7, 2.8), M3, 2, n_sides=8)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.4, 9.8, 0.0), (sx * 8.4, 11.6, 0.0), (sx * 10.8, 18.4, 0.0)]
        sc.add_spline_tube(wpts, [2.45, 2.05, 0.95], [1.7, 1.45, 0.72], M4, 3, relief=RELIEF_BONE_VEIN, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 4.8, 1.25, M2, 4, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (3.3, 3.5, 3.5), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 10.4, 0.0), (0.0, 36.8, 0.0), 6.2, 2.0, M1, M3, M2, part_id=6, guard_span=1.7)


# --- 9. RANGER SCULPTORS (ALL 4 BESPOKE BONE-COMPOUND, GRAVE-CHAIN ARBALEST, ECTOPLASM SNIPER & SOUL-FURNACE REPEATER!) ---

def _build_bone_compound_longbow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone-Compound Longbow: recurved pale bone limbs with dual circular bronze pulley cams, obsidian riser & blazing emerald arrow."""
    pts = [(-3.0, 3.6, 0.0), (7.8, 10.6, 0.0), (10.8, 18.5, 0.0), (7.8, 26.4, 0.0), (-3.0, 33.4, 0.0)]
    sc.add_spline_tube(pts, [2.6, 3.6, 4.2, 3.6, 2.6], [1.95, 2.6, 3.0, 2.6, 1.95], M1, 1, relief=RELIEF_BONE_VEIN, n_rings=22, n_sides=10)
    for cy in (4.2, 32.8):
        sc.add_ring_torus((-2.8, cy, 0.0), 3.6, 1.25, M2, 2, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((-2.8, cy, 0.0), (2.2, 2.2, 2.2), M3, 3)
    sc.add_beveled_box((10.8, 18.5, 0.0), (5.4, 10.6, 4.4), 0.9, M4, 4, relief=RELIEF_VORONOI_BASALT)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((7.0, 18.5 + sy * 9.8, 0.0), (0.82, sy * 0.57, 0.0), 5.6, 2.1, M2, 5, n_sides=4)
    sc.add_faceted_gem((12.0, 18.5, 0.0), (2.8, 3.4, 3.0), M3, 6, n_sides=8)
    sc.sculpt_capsule((-3.0, 4.4, 0.0), (-3.0, 32.6, 0.0), 1.15, 1.15, M3, 7)
    sc.sculpt_capsule((-3.8, 18.5, 0.6), (14.4, 18.5, 0.6), 1.5, 1.5, M2, 8)
    sc.add_crystal_prism((11.8, 18.5, 0.6), (1.0, 0.0, 0.0), 6.4, 2.8, M3, 9, n_sides=4)


def _build_grave_chain_arbalest_crossbow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grave-Chain Arbalest: heavy bone-steel stock, twin stacked prods, side grave-chain winch drum & blazing cyan soul-bolt."""
    sc.add_beveled_box((0.0, 14.2, 0.0), (5.0, 24.4, 3.8), 0.9, M4, 1, relief=RELIEF_BONE_VEIN)
    for py, span, m_id in [(21.0, 11.4, M1), (26.4, 13.0, M2)]:
        bpts = [(-span, py - 5.2, 0.0), (-span * 0.52, py - 0.8, 0.0), (0.0, py + 1.4, 0.0), (span * 0.52, py - 0.8, 0.0), (span, py - 5.2, 0.0)]
        sc.add_spline_tube(bpts, [1.5, 2.25, 2.6, 2.25, 1.5], [1.2, 1.7, 1.95, 1.7, 1.2], m_id, 2, n_rings=18, n_sides=8)
        sc.sculpt_capsule((-span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.95, 0.95, M3, 3)
        sc.sculpt_capsule((span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.95, 0.95, M3, 3)
    sc.sculpt_capsule((4.2, 10.6, -2.4), (4.2, 10.6, 2.4), 3.3, 3.3, M2, 4, flat_caps=True)
    sc.sculpt_capsule((0.0, 13.6, 1.8), (0.0, 30.8, 1.8), 1.4, 1.3, M2, 5)
    sc.add_crystal_prism((0.0, 29.4, 1.8), (0.0, 1.0, 0.0), 6.8, 2.7, M3, 6, n_sides=4)


def _build_ectoplasm_sniper_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ectoplasm Sniper Rifle: sleek obsidian chassis, glowing violet ectoplasm pressure canister (-X), brass optic scope (+X) & prism muzzle."""
    pts_st = [(-5.4, 2.2, 0.0), (-3.8, 7.6, 0.0), (-0.8, 12.6, 0.0)]
    sc.add_spline_tube(pts_st, [2.6, 2.2, 2.5], [1.8, 1.6, 1.8], M4, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (6.8, 9.8, 4.4), 1.0, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-4.6, 15.6, 0.0), 3.1, 0.95, M2, 3, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((-4.6, 15.6, 0.0), (2.4, 2.4, 2.2), M3, 4)
    sc.sculpt_capsule((4.8, 11.4, 0.0), (4.8, 22.0, 0.0), 1.55, 1.95, M2, 5, flat_caps=True)
    sc.sculpt_ellipsoid((4.8, 22.6, 0.0), (1.95, 1.4, 1.95), M3, 6)
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 33.4, 0.0), 1.95, 1.5, M1, 7, flat_caps=True)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 2.8, 27.0, 0.0), (2.2, 7.0, 2.0), 0.4, M2, 8)
    sc.add_ring_torus((0.0, 32.8, 0.0), 3.2, 0.9, M2, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 32.4, 0.0), (0.0, 1.0, 0.0), 4.6, 2.1, M3, 10, n_sides=4)


def _build_soul_furnace_carbine_repeater(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soul-Furnace Repeater Carbine: heavy bone-stock drum-carbine with protruding copper rotary furnace drum, twin cooling fins & hellfire muzzle."""
    sc.add_beveled_box((-2.6, 4.6, 0.0), (5.8, 8.2, 3.6), 0.95, M4, 1, rot_mat=rot_z(14.0), relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((-5.4, 8.8, 0.0), (-8.4, 4.4, 0.0), 1.85, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 13.6, 0.0), (8.4, 9.6, 4.8), 1.15, M1, 3, relief=RELIEF_VORONOI_BASALT)
    # Prominent horizontal copper-banded rotary soul-furnace cylinder drum across receiver!
    sc.sculpt_capsule((0.0, 14.4, -5.0), (0.0, 14.4, 5.0), 4.2, 4.2, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 14.4, 0.0), 4.5, 1.1, M3, 5, n_seg=18, n_sides=6)
    for sz in (-5.2, 5.2):
        sc.sculpt_ellipsoid((0.0, 14.4, sz), (2.8, 2.8, 1.4), M3, 6)
    # Heavy ribbed repeater barrel with bone-vane radiator fins (+/-X) & blazing hellfire muzzle brake
    sc.sculpt_capsule((0.0, 18.0, 0.0), (0.0, 32.0, 0.0), 2.5, 2.1, M1, 7, flat_caps=True)
    for ry in (22.0, 26.0, 29.6):
        sc.add_ring_torus((0.0, ry, 0.0), 3.3, 0.8, M2, 8, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((3.8, 21.0, 0.0), (2.6, 7.6, 2.4), 0.45, M4, 9, relief=RELIEF_BONE_VEIN)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 5.6, 2.5, M3, 10, n_sides=6)


# --- 10. MAGE SCULPTORS (CHAINED OBSIDIAN RUNE-SLAB — NOT A BOOK! — + 2 DISTINCT BONE/PHYLACTERY STAVES!) ---

def _build_chained_obsidian_rune_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Chained Obsidian Rune-Slab: tapered carved obsidian monolith stele bound by criss-crossing bronze grave-chains & glowing emerald runes (NOT a book!)."""
    # Tapered carved monolithic obsidian gravestone stele (M1 with Voronoi basalt relief — ZERO open book pages!)
    sc.add_beveled_box((0.0, 14.0, 0.0), (15.4, 21.8, 5.4), 1.35, M1, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.72)
    # Stepped carved obsidian-bone plinth foot & peaked tombstone cap
    sc.add_beveled_box((0.0, 3.6, 0.0), (16.8, 3.8, 6.6), 0.85, M4, 2, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, 24.4, 0.0), (10.8, 3.4, 5.2), 0.75, M1, 3, top_scale=0.58, relief=RELIEF_VORONOI_BASALT)
    # Heavy diagonal criss-crossing bronze grave-chain bands binding the slab tightly front & back!
    for sz in (-3.0, 3.0):
        c1 = [(-7.4, 6.4, sz), (-2.2, 11.8, sz * 1.05), (2.4, 16.4, sz * 1.05), (6.6, 21.2, sz)]
        c2 = [(7.4, 6.4, sz), (2.2, 11.8, sz * 1.05), (-2.4, 16.4, sz * 1.05), (-6.6, 21.2, sz)]
        sc.add_spline_tube(c1, [1.15, 1.25, 1.25, 1.15], [1.05, 1.1, 1.1, 1.05], M2, 4, n_rings=12, n_sides=6)
        sc.add_spline_tube(c2, [1.15, 1.25, 1.25, 1.15], [1.05, 1.1, 1.1, 1.05], M2, 5, n_rings=12, n_sides=6)
    # Heavy bronze side chain-anchor shackles wrapping both vertical flanks (+/-X, shines in SIDE view!)
    for sx in (-1.0, 1.0):
        for ry in (9.4, 18.0):
            sc.add_ring_torus((sx * 7.6, ry, 0.0), 2.5, 0.85, M2, 6, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 7.8, 13.8, 0.0), (1.7, 2.8, 2.2), M3, 7)
    # Recessed glowing emerald underworld rune bars & central hex-sigil crystal on BOTH front & back faces + top beacon!
    for sz in (-3.3, 3.3):
        sc.add_faceted_gem((0.0, 14.0, sz), (3.8, 4.4, 2.0), M3, 8, n_sides=6)
        sc.sculpt_capsule((0.0, 7.6, sz), (0.0, 20.6, sz), 1.05, 1.05, M3, 9)
        sc.sculpt_capsule((-3.8, 14.0, sz), (3.8, 14.0, sz), 0.95, 0.95, M3, 10)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (3.4, 3.8, 3.4), M3, 11, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 2.6, 0.0), (3.4, 1.8, 3.0), M3, 12)


def _build_bone_phylactery_crozier_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone Phylactery Crozier Staff: curved ivory-bone shepherd crook arching over a suspended hexagonal brass lantern glowing cyan inside!"""
    # Fluted dark shroud-wrapped lower grip & curving bone shepherd-crook neck (STRICTLY non-emissive M1/M4!)
    sc.sculpt_capsule((-2.2, 1.6, 0.0), (-2.2, 23.8, 0.0), 1.9, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.2, 21.8, 0.0), 3.4, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    crook = [(-2.2, 23.0, 0.0), (-2.8, 31.2, 0.0), (2.4, 35.6, 0.0), (8.4, 33.4, 0.0), (9.4, 27.8, 0.0)]
    sc.add_spline_tube(crook, [2.35, 2.55, 2.4, 2.0, 1.3], [1.9, 2.05, 1.95, 1.65, 1.1], M1, 3, relief=RELIEF_BONE_VEIN, n_rings=18, n_sides=8)
    # Chain link & suspended hexagonal brass phylactery lantern hanging beneath the crook tip (+X)!
    sc.sculpt_capsule((6.2, 31.8, 0.0), (6.2, 27.4, 0.0), 0.9, 0.9, M2, 4)
    sc.add_ring_torus((6.2, 26.8, 0.0), 3.8, 0.9, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((6.2, 19.6, 0.0), 3.8, 0.9, M2, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((6.2 + math.cos(sa) * 3.6, 19.6, math.sin(sa) * 3.6), (6.2 + math.cos(sa) * 3.6, 26.8, math.sin(sa) * 3.6), 0.75, 0.75, M2, 7)
    sc.add_faceted_gem((6.2, 23.2, 0.0), (3.5, 4.4, 3.5), M3, 8, n_sides=8)
    # Glowing dorsal crook crest crystal & bottom lantern tassel gem (vivid from TOP & LOW!)
    sc.add_crystal_prism((2.4, 35.4, 0.0), (0.15, 0.98, 0.0), 4.6, 1.9, M3, 9, n_sides=4)
    sc.add_faceted_gem((6.2, 17.6, 0.0), (2.4, 2.6, 2.4), M3, 10, n_sides=6)


def _build_malphas_necropolis_scepter_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Malphas Necropolis Scepter: towering obsidian Lich staff with twin flared horned bone-gold arches & blazing violet octahedron."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.8, 0.0), 1.9, 2.2, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 21.4, 0.0), 3.7, 1.1, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-1.0, 1.0):
        apts = [(sx * 1.4, 22.4, 0.0), (sx * 8.6, 26.8, 0.0), (sx * 7.0, 34.6, 0.0)]
        sc.add_spline_tube(apts, [2.35, 2.0, 1.0], [1.75, 1.5, 0.8], M4, 3, relief=RELIEF_BONE_VEIN, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 29.0, 0.0), 6.2, 1.25, M2, 4, rot_mat=rot_x(32.0) @ rot_y(24.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 29.0, 0.0), (4.7, 5.1, 4.7), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 33.6, 0.0), (0.0, 1.0, 0.0), 4.8, 2.0, M3, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 1.8, 0.0), (2.7, 2.5, 2.7), M3, 7, n_sides=6)


# --- 11. SUMMONER SCULPTORS (2x GRAVE-CHAIN/BONE-SPINE WHIPS + 1x BONE-MOTH STAFF — ZERO M3 ON BONE OR WINGS!) ---

def _build_grave_chain_soul_lash_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grave-Chain Soul Lash Whip: flanged iron hilt, coiled darksteel grave-chain S-lash studded with glowing emerald rune-shackles & barb tip."""
    sc.sculpt_capsule((-5.0, 2.2, 0.0), (-3.8, 14.0, 0.0), 2.1, 2.3, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-5.2, 2.0, 0.0), (2.6, 2.4, 2.6), M3, 2, n_sides=6)
    sc.add_ring_torus((-3.6, 14.8, 0.0), 3.6, 1.2, M2, 3, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    # Coiled darksteel grave-chain spline (STRICTLY non-emissive M1!) reinforced with bronze link rings
    pts = [(-3.4, 16.0, 0.0), (-4.6, 25.4, 0.0), (2.8, 32.0, 0.0), (10.4, 27.6, 0.0), (11.8, 17.6, 0.0), (7.0, 10.6, 0.0)]
    sc.add_spline_tube(pts, [2.4, 2.25, 2.05, 1.8, 1.45, 1.0], [1.65, 1.55, 1.4, 1.25, 1.05, 0.8], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=26, n_sides=8)
    for bpt in [(-4.4, 24.6, 0.0), (2.8, 31.8, 0.0), (10.4, 27.4, 0.0), (11.6, 18.0, 0.0)]:
        sc.add_ring_torus(bpt, 2.5, 0.75, M2, 5, rot_mat=rot_x(45.0), n_seg=12, n_sides=6)
        sc.add_faceted_gem(bpt, (2.3, 2.3, 2.4), M3, 6, n_sides=6)
    sc.add_crystal_prism((7.0, 10.6, 0.0), (-0.55, -0.83, 0.0), 5.8, 2.25, M3, 7, n_sides=4)


def _build_bone_spine_twin_chain_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone-Spine Twin Chain Whip: bronze coffin-clasp guard splitting into twin articulated non-emissive bone-vertebrae & chain lashes."""
    sc.sculpt_capsule((-5.0, 2.0, 0.0), (-3.6, 14.0, 0.0), 2.05, 2.25, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-3.4, 15.0, 0.0), (7.4, 3.8, 4.2), 0.75, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-3.4, 15.0, 0.0), (2.7, 2.8, 3.2), M3, 3, n_sides=6)
    # Upper articulated ivory-bone spine lash (M1 non-emissive bone!) studded with cyan spectral rune gems
    pts_hi = [(-3.2, 16.6, 0.0), (-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0), (12.2, 18.6, 0.0)]
    sc.add_spline_tube(pts_hi, [2.2, 2.0, 1.8, 1.55, 1.0], [1.65, 1.5, 1.35, 1.15, 0.8], M1, 4, relief=RELIEF_BONE_VEIN, n_rings=22, n_sides=8)
    for bpt in [(-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0)]:
        sc.add_faceted_gem(bpt, (2.25, 2.25, 2.35), M3, 5, n_sides=6)
    sc.add_crystal_prism((12.2, 18.6, 0.0), (0.35, -0.94, 0.0), 5.5, 2.15, M3, 6, n_sides=4)
    # Lower brass grave-chain lash (M2 non-emissive!) terminating in a faceted cyan fang spike
    pts_lo = [(-1.8, 15.6, 0.6), (4.2, 20.8, 0.6), (8.8, 15.2, 0.6), (10.2, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.8, 1.6, 1.4, 0.95], [1.4, 1.3, 1.15, 0.8], M2, 7, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.2, 8.2, 0.6), (0.45, -0.89, 0.0), 5.1, 2.0, M3, 8, n_sides=4)


def _build_wraith_moth_swarm_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wraith-Moth Swarm Staff: underworld shaft crowned by a sculpted death's-head bone-moth (non-emissive veined wings!) & violet thorax core."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.0, 0.0), 2.1, 2.35, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.4, 3.0), M1, 2)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.7, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Death's-head moth obsidian thorax & ivory-bone skull crest (STRICTLY non-emissive M1/M2!)
    sc.sculpt_ellipsoid((0.0, 25.8, 0.0), (4.6, 5.2, 4.2), M1, 4, relief=RELIEF_CHITIN)
    sc.sculpt_ellipsoid((0.0, 31.0, 0.8), (2.7, 2.6, 2.8), M2, 5, relief=RELIEF_BONE_VEIN)
    # Twin feathery moth antennae arching upward (non-emissive M2!)
    for sx in (-1.0, 1.0):
        apts = [(sx * 1.4, 32.8, 0.6), (sx * 4.4, 36.2, 0.8), (sx * 6.2, 35.4, 0.8)]
        sc.add_spline_tube(apts, [0.9, 0.75, 0.55], [0.8, 0.65, 0.5], M2, 6, n_rings=8, n_sides=6)
    # Sweeping layered bone-moth forewings & hindwings (+/-X, strictly non-emissive M2 & M1 with CHITIN relief!)
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 3.2, 27.2, 0.0), (sx * 11.2, 32.0, -0.5), (sx * 12.6, 26.2, -0.8)]
        sc.add_spline_tube(w_hi, [2.8, 2.5, 1.15], [1.6, 1.4, 0.72], M2, 7, relief=RELIEF_CHITIN, n_rings=12, n_sides=8)
        w_lo = [(sx * 3.0, 24.4, 0.0), (sx * 8.8, 22.4, -0.4), (sx * 9.8, 18.8, -0.6)]
        sc.add_spline_tube(w_lo, [1.9, 1.6, 0.9], [1.2, 1.0, 0.58], M1, 8, relief=RELIEF_CHITIN, n_rings=10, n_sides=8)
        # Focal glowing violet eyespot gem inset on each moth forewing center!
        sc.add_faceted_gem((sx * 8.4, 28.6, 0.6), (2.1, 2.1, 2.0), M3, 9, n_sides=6)
    # Focal blazing violet soul-heart crystal in chest & hovering crown beacon above head!
    sc.add_faceted_gem((0.0, 25.8, 0.0), (3.2, 3.6, 4.6), M3, 10, n_sides=8)
    sc.add_faceted_gem((0.0, 35.6, 0.0), (3.3, 3.3, 3.3), M3, 11, n_sides=8)


# --- 12. ROGUE SCULPTORS (ALL 3 BESPOKE SPECTRAL FANG DAGGER, BONE-SAW CHAKRAM & WRAITH CLAW KATAR!) ---

def _build_spectral_fang_stiletto_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Spectral Fang Stiletto: bone-ring pommel, swept serpentine bone-fang guard & soulsteel dagger blade glowing emerald along fuller."""
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.0, 1.0, M2, 1, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 3.2, 0.0), (2.5, 2.5, 2.6), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 12.4, 0.0), 1.75, 1.9, M4, 3)
    for sx in (-1.0, 1.0):
        gpts = [(sx * 1.2, 12.4, 0.0), (sx * 6.8, 14.6, 0.0), (sx * 8.4, 18.6, 0.0)]
        sc.add_spline_tube(gpts, [2.2, 1.95, 1.0], [1.5, 1.3, 0.72], M2, 4, relief=RELIEF_BONE_VEIN, n_rings=12, n_sides=8)
        sc.add_crystal_prism((sx * 4.8, 13.0, 0.0), (sx * 0.88, 0.48, 0.0), 4.6, 1.45, M1, 5, n_sides=4)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.8, 3.1, 3.3), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 33.4, 0.0), 4.7, 1.85, M1, M3, M2, part_id=7, guard_span=1.45)
    for sz in (-1.45, 1.45):
        sc.sculpt_capsule((0.0, 14.8, sz), (0.0, 29.0, sz), 1.35, 0.85, M3, 8)
    sc.add_crystal_prism((0.0, 28.2, 0.0), (0.0, 1.0, 0.0), 6.0, 2.1, M3, 9, n_sides=4)


def _build_bone_saw_disc_chakram(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone-Saw Disc Chakram: heavy obsidian throwing wheel, blazing crimson inner soul-ring & 6 hooked ivory-bone saw teeth."""
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.2, 2.35, M1, 1, n_seg=22, n_sides=8, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 14.2, 0.0), 5.6, 1.45, M3, 2, n_seg=20, n_sides=6)
    for bi in range(6):
        ba = bi * math.tau / 6.0 + 0.20
        bpts = [
            (math.cos(ba) * 7.8, 14.2 + math.sin(ba) * 7.8, 0.0),
            (math.cos(ba + 0.38) * 11.4, 14.2 + math.sin(ba + 0.38) * 11.4, 0.0),
            (math.cos(ba + 0.78) * 12.2, 14.2 + math.sin(ba + 0.78) * 12.2, 0.0),
        ]
        sc.add_spline_tube(bpts, [2.2, 2.0, 0.9], [1.35, 1.2, 0.58], M2, 3 + bi, relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=8)
        sc.add_crystal_prism(
            (math.cos(ba + 0.58) * 11.0, 14.2 + math.sin(ba + 0.58) * 11.0, 0.0),
            (math.cos(ba + 1.12), math.sin(ba + 1.12), 0.0),
            3.6, 1.4, M3, 9 + bi, n_sides=4,
        )


def _build_wraith_claw_katar_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wraith Claw Katar: twin hooked brass-obsidian reaper prongs flanking a blazing cyan ectoplasm triple-blade punch-katar."""
    sc.add_ring_torus((0.0, 3.0, 0.0), 2.9, 1.05, M2, 1, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 3.0, 0.0), (2.45, 2.45, 2.55), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 12.6, 0.0), 1.75, 1.9, M4, 3)
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 12.8, 0.0), (sx * 7.2, 15.8, 0.0), (sx * 6.0, 24.8, 0.0)]
        sc.add_spline_tube(pts, [2.1, 1.85, 0.95], [1.5, 1.3, 0.68], M2, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 6.0, 23.8, 0.0), (sx * -0.10, 1.0, 0.0), 5.0, 1.7, M3, 5, n_sides=4)
    sc.add_ornate_blade((0.0, 12.6, 0.0), (0.0, 33.4, 0.0), 5.4, 1.9, M1, M3, M2, part_id=6, guard_span=1.4)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.8, 3.1, 3.25), M3, 7, n_sides=8)
    for sz in (-1.45, 1.45):
        sc.sculpt_capsule((0.0, 15.2, sz), (0.0, 28.6, sz), 1.45, 0.9, M3, 8)
    sc.add_crystal_prism((0.0, 28.0, 0.0), (0.0, 1.0, 0.0), 5.6, 2.15, M3, 9, n_sides=4)


# --- 13. PALADIN SCULPTORS (2 CLEARLY DIFFERENT ASYMMETRIC WARHAMMERS: FLARED CENSER-MAUL vs RAVEN-BEAK PICK-HAMMER + SOUL-LANCE!) ---

def _build_underworld_censer_maul_hammer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Underworld Censer-Maul: heavy broad flared octagonal bronze censer-drum strike head (+X) blazing golden fire & stout spiked cap (-X)."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 25.4, 0.0), 1.9, 2.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.6, 0.0), 3.1, 1.05, M2, 2, n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 20.0, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Broad heavy obsidian-bronze octagonal censer furnace chamber offset heavily toward +X!
    sc.add_beveled_box((1.2, 26.4, 0.0), (11.2, 10.6, 9.2), 1.65, M1, 4, relief=RELIEF_VORONOI_BASALT)
    # Huge outward-flared brass censer-maul striking bell on +X with glowing golden brazier grate ring
    sc.sculpt_capsule((5.2, 26.4, 0.0), (12.2, 26.4, 0.0), 4.0, 5.8, M2, 5, flat_caps=True)
    sc.add_ring_torus((11.2, 26.4, 0.0), 5.8, 1.15, M1, 6, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((8.2, 26.4, 0.0), 4.9, 1.05, M3, 7, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((12.4, 26.4, 0.0), (2.2, 3.6, 3.6), M3, 8)
    # Compact stout bolted counterweight boss on -X (NO beak — broad blunt censer silhouette!)
    sc.sculpt_capsule((-4.2, 26.4, 0.0), (-8.4, 26.4, 0.0), 3.6, 2.8, M2, 9, flat_caps=True)
    sc.add_faceted_gem((-9.2, 26.4, 0.0), (2.2, 2.4, 2.4), M3, 10, n_sides=6)
    # Central blazing censer grate core & domed top brazier finial
    sc.add_faceted_gem((1.2, 26.4, 0.0), (3.8, 4.2, 5.4), M3, 11, n_sides=8)
    sc.add_faceted_gem((1.2, 33.0, 0.0), (3.2, 2.8, 3.2), M3, 12, n_sides=8)


def _build_underworld_soul_pike_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Underworld Soul-Pike Lance: conical gilded vamplate, soaring ivory-gold paladin wing guards & towering emerald purifying lance."""
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 19.6, 0.0), 1.75, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 1.6, 0.0), (2.7, 2.2, 2.7), M2, 2)
    sc.add_beveled_box((0.0, 14.8, 0.0), (9.0, 5.8, 9.0), 1.1, M2, 3, top_scale=0.50)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.8, 20.0, 0.0), (sx * 8.2, 23.0, 0.0), (sx * 10.0, 28.0, 0.0)]
        sc.add_spline_tube(wpts, [2.25, 1.9, 0.95], [1.55, 1.3, 0.7], M1, 4, relief=RELIEF_BONE_VEIN, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (3.0, 3.2, 3.2), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 15.2, 3.25, M3, 6, n_sides=6)


def _build_raven_beak_warhammer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Raven-Beak Judgement Warhammer: sleek knightly lucerne pick-hammer with long curved raven-beak spike (-X), 4-pronged crown (+X) & tall needle pike!"""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 27.6, 0.0), 1.8, 2.0, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 1.8, 0.0), (2.8, 2.6, 2.8), M3, 2, n_sides=8)
    # Sleek armored rectangular socket block (much slimmer than censer-maul!)
    sc.add_beveled_box((0.0, 25.0, 0.0), (6.4, 6.2, 5.6), 1.0, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 25.0, 0.0), (2.8, 3.0, 3.8), M3, 4, n_sides=8)
    # Long dramatic sweeping curved steel raven-beak armor-piercing pick curving downward to -X!
    beak = [(-2.6, 26.2, 0.0), (-8.4, 25.4, 0.0), (-12.8, 21.6, 0.0), (-14.2, 16.8, 0.0)]
    sc.add_spline_tube(beak, [2.7, 2.2, 1.4, 0.65], [2.1, 1.75, 1.1, 0.5], M2, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=8)
    b_glow = [(-4.2, 24.4, 0.0), (-9.2, 23.2, 0.0), (-12.6, 19.6, 0.0)]
    sc.add_spline_tube(b_glow, [1.1, 1.0, 0.7], [1.2, 1.1, 0.75], M3, 6, n_rings=10, n_sides=6)
    # Compact 4-pronged rectangular lucerne warhammer striking head on +X!
    sc.add_beveled_box((5.2, 25.0, 0.0), (5.8, 5.2, 5.2), 0.75, M2, 7)
    for dy, dz in [(-1.8, -1.8), (-1.8, 1.8), (1.8, -1.8), (1.8, 1.8)]:
        sc.add_crystal_prism((7.6, 25.0 + dy, dz), (1.0, 0.0, 0.0), 3.6, 1.25, M2, 8, n_sides=4)
    sc.add_faceted_gem((8.6, 25.0, 0.0), (1.9, 2.2, 2.2), M3, 9, n_sides=6)
    # Tall gothic needle top-spike piercing skyward (+Y) for unmistakable pole-hammer profile!
    sc.add_crystal_prism((0.0, 27.6, 0.0), (0.0, 1.0, 0.0), 9.6, 2.2, M3, 10, n_sides=4)


# --- 14. BARD SCULPTORS (BONE XYLOPHONE-LUTE & SPECTRAL CELLO-HARP — STRICTLY NO HAND-BELL!) ---

def _build_bone_xylophone_marimba_lute(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone Xylophone-Lute: angled obsidian-bronze resonator chassis holding 5 graduated ivory-bone xylophone rib-keys (NON-emissive!) & fretted lute neck."""
    rm = rot_z(-24.0)
    sc.add_beveled_box((-2.2, 12.8, 0.0), (14.4, 9.6, 4.4), 0.95, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # 5 graduated ivory-bone xylophone rib-bars mounted across the front soundbox (STRICTLY non-emissive M4 bone!)
    for ki in range(5):
        kx = -7.6 + ki * 2.5
        ky = 12.2 - ki * 1.12
        bar_len = 7.4 - ki * 0.55
        sc.add_beveled_box((kx, ky, 2.4), (1.65, bar_len, 1.6), 0.3, M4, 2 + ki, rot_mat=rm, relief=RELIEF_BONE_VEIN)
    # Extended bronze-fretted lute neck & skull-scroll headstock jutting upper-right (+X/+Y)
    sc.sculpt_capsule((3.4, 15.2, 0.0), (12.0, 24.4, 0.0), 1.65, 1.35, M2, 7, flat_caps=True)
    sc.add_beveled_box((12.4, 25.0, 0.0), (3.4, 4.2, 2.6), 0.45, M1, 8, rot_mat=rot_z(-42.0))
    # Glowing emerald spectral sound-chamber strip on BOTH sides + central resonance heart + neck tuning gems!
    for sz in (-2.5, 2.5):
        sc.add_beveled_box((-1.6, 15.0, sz), (10.6, 2.1, 1.4), 0.35, M3, 9, rot_mat=rm)
    sc.add_faceted_gem((-2.8, 13.8, 0.0), (3.5, 3.5, 4.0), M3, 10, n_sides=8)
    sc.add_crystal_prism((-8.8, 12.4, 0.0), (-0.88, -0.47, 0.0), 4.6, 1.9, M2, 11, n_sides=4)
    sc.add_faceted_gem((-7.6, 16.4, 0.0), (2.4, 2.4, 2.6), M3, 12, n_sides=6)
    sc.sculpt_ellipsoid((9.0, 21.2, 1.4), (1.75, 1.75, 1.75), M3, 13)
    sc.sculpt_ellipsoid((12.8, 25.4, 0.0), (1.85, 1.85, 1.85), M3, 14)


def _build_spectral_cello_dirge_harp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Spectral Cello-Harp: sculpted curved bone-rib open figure-8 cello-harp frame, carved brass pillar, glowing cyan strings & bow."""
    sc.sculpt_capsule((0.0, 1.4, 0.0), (0.0, 32.8, 0.0), 1.15, 1.65, M4, 1)
    # Sculpted curved figure-8 ivory-bone cello-harp bout ribs (+/-X, STRICTLY non-emissive M2 bone!)
    for sx in (-1.0, 1.0):
        cpts = [
            (sx * 1.4, 5.0, 0.0),
            (sx * 8.8, 7.6, 0.0),
            (sx * 7.8, 12.6, 0.0),
            (sx * 4.4, 15.6, 0.0),
            (sx * 7.2, 19.6, 0.0),
            (sx * 5.6, 23.6, 0.0),
            (sx * 1.4, 25.0, 0.0),
        ]
        sc.add_spline_tube(cpts, [1.5, 1.85, 1.75, 1.4, 1.65, 1.55, 1.35], [1.4, 1.65, 1.55, 1.25, 1.45, 1.35, 1.2], M2, 2, relief=RELIEF_BONE_VEIN, n_rings=24, n_sides=8)
    sc.add_beveled_box((0.0, 13.6, 0.0), (7.6, 11.4, 3.8), 1.0, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 33.4, 0.0), 2.2, 0.9, M4, 4, n_seg=14, n_sides=6)
    for sx in (-2.6, 2.6):
        sc.sculpt_capsule((sx, 29.8, 0.0), (sx * 1.55, 29.8, 0.0), 0.7, 0.7, M4, 5)
    # Blazing cyan soul-crystal acoustic resonance heart + upper bout crystal + side sound emitters
    sc.add_faceted_gem((0.0, 13.6, 0.0), (4.0, 4.6, 4.4), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (2.7, 2.9, 3.0), M3, 7, n_sides=6)
    for sx in (-7.6, 7.6):
        sc.sculpt_ellipsoid((sx, 11.4, 0.0), (1.75, 1.75, 1.75), M3, 8)
    # Diagonal spectral bow sweeping cleanly across the strings!
    sc.sculpt_capsule((-9.8, 12.0, 2.4), (10.4, 20.6, 2.4), 0.85, 0.75, M4, 9)
    sc.sculpt_capsule((-9.4, 11.2, 2.2), (10.0, 19.8, 2.2), 0.85, 0.85, M3, 10)


# --- 15. ALCHEMIST SCULPTORS (ECTOPLASM PRESSURE FLASK & BONE-ASH MORTAR BOMB!) ---

def _build_ectoplasm_pressure_vial_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ectoplasm Pressure Flask: diamond blown-glass vessel brimming with glowing emerald ectoplasm clamped in a brass boiler harness."""
    sc.add_potion_vessel((0.0, 2.2, 0.0), 22.8, 8.6, 2.9, 0.78, M4, M3, M2, M1, part_base=1, shape="diamond")
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.8, 1.35, M2, 6, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.6, 0.0), 8.4, 1.15, M1, 7, rot_mat=rot_y(28.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 25.4, 0.0), (3.2, 3.4, 3.2), M3, 8, n_sides=8)
    sc.add_ring_torus((0.0, 22.6, 0.0), 3.6, 0.9, M2, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _build_bone_ash_mortar_shell_bomb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone-Ash Mortar Bomb: heavy ribbed obsidian-bone spherical mortar shell bound in bronze grave-chains & blazing hellfire vents."""
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (8.6, 8.4, 8.6), M1, 1, relief=RELIEF_VORONOI_BASALT)
    # Crossed bronze grave-chain harness bands clamping the mortar sphere
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.8, 1.35, M2, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.6, 1.25, M4, 3, n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.6, 1.25, M2, 4, rot_mat=rot_y(90.0), n_seg=20, n_sides=6)
    # 4 cardinal blazing hellfire ash pressure vents + bottom glowing detonation plug (vivid from FRT, SIDE, TOP & LOW!)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.add_faceted_gem((math.cos(sa) * 8.2, 11.4, math.sin(sa) * 8.2), (3.2, 3.4, 3.2), M3, 5 + si, n_sides=6)
    sc.add_faceted_gem((0.0, 3.6, 0.0), (3.8, 2.2, 3.8), M3, 9, n_sides=6)
    # Heavy bronze mortar neck collar + burning twisted fuse ending in a blazing amber spark gem!
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.8, 0.0), 3.4, 3.0, M2, 10, flat_caps=True)
    fpts = [(0.0, 22.8, 0.0), (2.4, 26.8, 0.0), (6.4, 28.4, 0.0)]
    sc.add_spline_tube(fpts, [1.25, 1.1, 0.95], [1.1, 1.0, 0.85], M4, 11, n_rings=10, n_sides=6)
    sc.add_faceted_gem((7.2, 29.0, 0.0), (3.5, 3.5, 3.5), M3, 12, n_sides=8)


# --- 16. REAPER SCULPTORS (TWIN-PRONGED LICH SOVEREIGN SCYTHES — FLAGSHIP NECROMANCER THEME!) ---

def _build_phylactery_lich_reaver_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Phylactery Lich Reaver Scythe: segmented bone-spine shaft, dangling bronze chain collar, caged emerald phylactery & twin-pronged crescent blade."""
    sc.sculpt_capsule((-4.6, 2.4, 0.0), (-2.0, 31.0, 0.0), 2.3, 2.6, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((-4.8, 2.6, 0.0), 3.2, 1.15, M2, 2, n_seg=14, n_sides=6)
    for wy in (11.6, 18.0, 24.0):
        sc.add_ring_torus((-3.6 + (wy - 11.6) * 0.09, wy, 0.0), 3.1, 1.05, M2, 3, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    # Hanging bronze grave-chain loop draping off the collar
    chain = [(-2.6, 23.6, 0.0), (1.8, 19.8, 0.0), (4.4, 14.4, 0.0)]
    sc.add_spline_tube(chain, [2.1, 1.85, 0.95], [1.25, 1.15, 0.65], M2, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    # Caged emerald phylactery gem socket + sweeping twin-pronged curved Lich reaper blade!
    sc.add_ring_torus((-2.2, 29.0, 0.0), 4.6, 1.15, M2, 5, n_seg=18, n_sides=6)
    sc.add_faceted_gem((-2.2, 29.0, 0.0), (3.4, 3.6, 3.7), M3, 6, n_sides=8)
    pts = [(-2.4, 31.0, 0.0), (5.4, 34.6, 0.0), (12.8, 29.0, 0.0), (14.8, 17.6, 0.0)]
    sc.add_spline_tube(pts, [5.2, 6.4, 4.8, 1.25], [2.2, 2.1, 1.65, 0.7], M1, 7, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=10)
    epts = [(0.6, 28.2, 0.7), (6.6, 30.6, 0.7), (11.8, 26.0, 0.7), (14.0, 17.8, 0.7)]
    sc.add_spline_tube(epts, [2.2, 2.5, 2.0, 0.85], [1.25, 1.25, 1.0, 0.52], M3, 8, n_rings=16, n_sides=8)
    # Rear upper bone-blade counter-prong for bold Lich silhouette
    sc.add_crystal_prism((-5.2, 30.2, 0.0), (-0.86, 0.50, 0.0), 6.4, 2.2, M3, 9, n_sides=4)


def _build_malphas_twin_sovereign_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Malphas Twin Sovereign Scythe: dual-tiered counter-arching Lich crescent blades, horned bone-gold crown & cyan soul-edge."""
    sc.sculpt_capsule((-4.8, 1.8, 0.0), (-1.8, 31.2, 0.0), 1.95, 2.25, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.sculpt_ellipsoid((-5.0, 2.0, 0.0), (2.8, 2.5, 2.6), M2, 2)
    sc.add_beveled_box((-2.2, 27.6, 0.0), (6.8, 6.2, 4.6), 1.0, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-2.2, 27.6, 0.0), (3.3, 3.5, 3.7), M3, 4, n_sides=8)
    sc.add_crystal_prism((-5.0, 29.2, 0.0), (-0.75, 0.66, 0.0), 6.6, 2.2, M3, 5, n_sides=4)
    # Upper colossal sovereign crescent blade
    pts_hi = [(-2.0, 30.8, 0.0), (5.4, 34.0, 0.0), (12.2, 28.6, 0.0), (14.4, 19.4, 0.0)]
    sc.add_spline_tube(pts_hi, [4.6, 5.8, 4.2, 1.15], [1.95, 1.85, 1.45, 0.65], M1, 6, relief=RELIEF_VORONOI_BASALT, n_rings=20, n_sides=10)
    ehi = [(0.6, 28.6, 0.6), (6.5, 30.6, 0.6), (11.4, 26.2, 0.6), (13.6, 19.6, 0.6)]
    sc.add_spline_tube(ehi, [2.05, 2.35, 1.85, 0.85], [1.15, 1.15, 0.92, 0.5], M3, 7, n_rings=14, n_sides=8)
    # Lower hooked soul-reaping secondary crescent prong!
    pts_lo = [(-2.6, 22.8, 0.0), (3.8, 21.4, 0.0), (8.6, 16.0, 0.0), (9.8, 10.2, 0.0)]
    sc.add_spline_tube(pts_lo, [3.0, 3.6, 2.6, 0.95], [1.5, 1.45, 1.15, 0.55], M2, 8, n_rings=16, n_sides=8)
    elo = [(0.2, 20.4, 0.6), (5.0, 19.0, 0.6), (8.8, 14.6, 0.6)]
    sc.add_spline_tube(elo, [1.55, 1.65, 0.95], [0.95, 0.95, 0.55], M3, 9, n_rings=10, n_sides=6)


# --- 17. CHRONOMANCER SCULPTORS (SOUL-VORTEX & UNDERWORLD-ECLIPSE FLOATING ORBS — STRICTLY NO SAND-HOURGLASS!) ---

def _build_soul_vortex_chronos_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soul-Vortex Chronos Orb: blazing cyan faceted soul-vortex core orbited by 4 sweeping bone-brass spiral arms & twin tilted runic hoops."""
    sc.add_faceted_gem((0.0, 15.6, 0.0), (5.4, 5.4, 5.4), M3, 1, n_sides=8)
    sc.add_ring_torus((0.0, 15.6, 0.0), 8.8, 1.6, M2, 2, rot_mat=rot_x(24.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 15.6, 0.0), 10.6, 1.15, M1, 3, rot_mat=rot_x(68.0) @ rot_z(-18.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 15.6, 0.0), 9.6, 0.95, M4, 4, rot_mat=rot_y(54.0) @ rot_x(18.0), n_seg=20, n_sides=6)
    for si in range(4):
        sa = si * math.tau / 4.0 + 0.35
        apts = [
            (math.cos(sa) * 8.6, 15.6 + math.sin(sa) * 8.6, 0.0),
            (math.cos(sa + 0.55) * 11.4, 15.6 + math.sin(sa + 0.55) * 11.4, 0.0),
            (math.cos(sa + 1.05) * 10.8, 15.6 + math.sin(sa + 1.05) * 10.8, 0.0),
        ]
        sc.add_spline_tube(apts, [1.85, 1.65, 0.85], [1.3, 1.15, 0.65], M4 if si % 2 == 0 else M2, 5 + si, relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=6)
        sc.sculpt_ellipsoid((math.cos(sa + 1.05) * 10.8, 15.6 + math.sin(sa + 1.05) * 10.8, 0.0), (1.7, 1.7, 1.7), M3, 9)
    sc.add_crystal_prism((0.0, 23.8, 0.0), (0.0, 1.0, 0.0), 4.8, 1.85, M3, 10, n_sides=4)
    sc.sculpt_capsule((0.0, 6.8, 0.0), (0.0, 3.0, 0.0), 1.3, 0.9, M4, 11)


def _build_underworld_eclipse_sphere_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Underworld Eclipse Sphere Orb: dark-obsidian eclipsed globe ringed by blazing violet corona halo, twin gold meridians & 4 cardinal spires."""
    sc.sculpt_ellipsoid((0.0, 15.2, 0.0), (4.6, 4.6, 4.6), M1, 1, relief=RELIEF_VORONOI_BASALT)
    # Thick blazing violet eclipse corona ring surrounding the dark central sphere (vivid from all 4 angles!)
    sc.add_ring_torus((0.0, 15.2, 0.0), 6.2, 1.65, M3, 2, n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 15.2, 0.0), 6.2, 1.45, M3, 3, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 15.2, 0.0), 9.2, 1.5, M2, 4, rot_mat=rot_x(52.0) @ rot_y(16.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 15.2, 0.0), 10.6, 1.2, M4, 5, rot_mat=rot_x(-34.0) @ rot_y(-20.0), n_seg=22, n_sides=6)
    for ci, (dx, dy) in enumerate([(0.0, 1.0), (0.0, -1.0), (1.0, 0.0), (-1.0, 0.0)]):
        sc.add_crystal_prism((dx * 8.6, 15.2 + dy * 8.6, 0.0), (dx, dy, 0.0), 4.6 if ci < 2 else 4.0, 1.65, M2 if ci % 2 == 0 else M3, 6 + ci, n_sides=4)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.add_faceted_gem((math.cos(sa) * 9.8, 15.2 + math.sin(sa) * 9.8, 1.6), (1.95, 1.95, 1.95), M3, 10 + si, n_sides=6)


def _sculpt(
    archetype: str,
    mats: dict[int, str],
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
    """Build declarative sculpt spec with automatic Albedo-Emissive hue matching on slot M3."""
    core_mat = mats[3]
    if core_mat not in CORE_EMI_MAP:
        raise ValueError(f"M3 core palette '{core_mat}' is not in CORE_EMI_MAP!")
    cfg: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": {3: CORE_EMI_MAP[core_mat]},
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
        # 1. ENGINEER TURRETS (7) — Necro-Engine & Underworld Sentries (dmg 105..134)
        # ======================================================================
        {
            "id": "turret_soul_furnace_gatling",
            "name": "Tháp Pháo Liên Thanh Lò Hồn",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 105,
            "range": 33.0,
            "proj_speed": 43.0,
            "knockback": 7.8,
            "cooldown": 0.45,
            "mana_cost": 19,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "105 Sát thương Tháp Pháo (19 Pháp Lực) — Lò đốt hồn hắc diện đặt trên chân kiềng xương vận hành bốn nòng quay xả mưa đạn lục quang tự động xa 33m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "obsidian", 2: "brass", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=-24.0, tilt=4.0, pitch=14.0,
                build_fn=_build_soul_furnace_gatling_turret,
            ),
        },
        {
            "id": "turret_ectoplasm_mortar_sentry",
            "name": "Pháo Cối Linh Chất U Minh",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 110,
            "range": 34.0,
            "proj_speed": 44.0,
            "knockback": 8.6,
            "cooldown": 0.44,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "110 Sát thương Tháp Pháo (20 Pháp Lực) — Hai bình nén linh chất dựng sau thân cối đồng thau dội bom cầu u minh xanh ngọc bùng nổ đội hình địch xa 34m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "abyssal_slate", 2: "bronze", 3: "cyan_core", 4: "skull_cream"},
                {},
                yaw=22.0, tilt=-5.0, pitch=15.0,
                build_fn=_build_ectoplasm_mortar_sentry_turret,
            ),
        },
        {
            "id": "turret_phylactery_beam_spire",
            "name": "Tháp Quang Trụ Hồn Hạp",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 115,
            "range": 35.0,
            "proj_speed": 46.0,
            "knockback": 9.0,
            "cooldown": 0.43,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "115 Sát thương Tháp Pháo (21 Pháp Lực) — Lồng hồn hạp viền đồng treo tinh thể tím hội tụ qua cặp ngạnh dẫn hướng chiếu tia tử linh xuyên giáp tầm 35m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "soul_teal", 2: "brass", 3: "void_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=5.0, pitch=16.0,
                build_fn=_build_phylactery_beam_spire_turret,
            ),
        },
        {
            "id": "turret_bone_piston_flak",
            "name": "Pháo Phòng Không Pít-Tông Xương",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 119,
            "range": 36.0,
            "proj_speed": 49.0,
            "knockback": 9.6,
            "cooldown": 0.42,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "119 Sát thương Tháp Pháo (22 Pháp Lực) — Khiên xương sườn cong che chắn cho cặp nòng phòng không chạy pít-tông nã đạn lửa địa ngục đánh chặn xa 36m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "dark_steel", 2: "ivory_bone", 3: "flame_core", 4: "bronze"},
                {},
                yaw=18.0, tilt=-6.0, pitch=15.0,
                build_fn=_build_bone_piston_flak_turret,
            ),
        },
        {
            "id": "turret_grave_chain_harpoon",
            "name": "Tháp Lao Xích Mộ Địa Ngục",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 124,
            "range": 37.0,
            "proj_speed": 51.0,
            "knockback": 10.6,
            "cooldown": 0.41,
            "mana_cost": 23,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "124 Sát thương Tháp Pháo (23 Pháp Lực) — Đôi tang cuốn xích mộ kéo căng ray phóng mũi lao có ngạnh đỏ rực ghim thủng hàng quân địch từ xa 37m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "granite_slate", 2: "iron", 3: "crimson_core", 4: "brass"},
                {},
                yaw=-26.0, tilt=6.0, pitch=14.0,
                build_fn=_build_grave_chain_harpoon_turret,
            ),
        },
        {
            "id": "turret_underworld_rune_pylon",
            "name": "Trụ Ấn Chú Địa Ngục U Minh",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 129,
            "range": 38.0,
            "proj_speed": 52.0,
            "knockback": 10.2,
            "cooldown": 0.40,
            "mana_cost": 24,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "129 Sát thương Tháp Pháo (24 Pháp Lực) — Bốn vòm xương ngà đỡ trụ hắc diện ba vòng ấn chú phóng luồng xung u minh xanh ngọc chuẩn xác xa 38m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "obsidian", 2: "verdigris", 3: "cyan_core", 4: "ivory_bone"},
                {},
                yaw=20.0, tilt=7.0, pitch=16.0,
                build_fn=_build_underworld_rune_pylon_turret,
            ),
        },
        {
            "id": "turret_malphas_lich_siege",
            "name": "Đại Pháo Hồn Máy Tử Linh Malphas",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 134,
            "range": 39.5,
            "proj_speed": 55.0,
            "knockback": 11.8,
            "cooldown": 0.39,
            "mana_cost": 26,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "134 Sát thương Tháp Pháo (26 Pháp Lực) — Tuyệt tác pháo công thành của Malphas vươn đôi cánh sườn xương nâng lò hồn hạp nghiền nát trùm từ xa 39.5m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "reaper_cloak", 2: "gold", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=-28.0, tilt=-5.0, pitch=17.0,
                build_fn=_build_malphas_lich_siege_turret,
            ),
        },

        # ======================================================================
        # 2. ENGINEER DRONES (6) — Mechanical Necro-Engine Drones (dmg 100..128)
        # ======================================================================
        {
            "id": "drone_servo_skull_automaton",
            "name": "Phi Cơ Đầu Lâu Cơ Khí",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 100,
            "range": 32.0,
            "proj_speed": 43.0,
            "knockback": 7.0,
            "cooldown": 0.39,
            "mana_cost": 19,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "100 Sát thương Phi Cơ Hộ Vệ (19 Pháp Lực) — Khung đầu lâu bọc đồng tán đinh gắn cánh quạt đồng trục và thấu kính lục quang bay quanh xả pháo hàm xa 32m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "ivory_bone", 2: "brass", 3: "lime_core", 4: "obsidian"},
                {},
                yaw=-22.0, tilt=6.0, pitch=14.0,
                build_fn=_build_servo_skull_automaton_drone,
            ),
        },
        {
            "id": "drone_ectoplasm_thruster_pod",
            "name": "Phi Cơ Buồng Đẩy Linh Chất",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 105,
            "range": 33.0,
            "proj_speed": 45.0,
            "knockback": 7.4,
            "cooldown": 0.38,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "105 Sát thương Phi Cơ Hộ Vệ (20 Pháp Lực) — Buồng tua-bin linh chất lắp cặp ống phản lực hai bên hông bắn luồng quang năng lam hộ tống xa 33m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "abyssal_slate", 2: "verdigris", 3: "cyan_core", 4: "bronze"},
                {},
                yaw=20.0, tilt=-8.0, pitch=15.0,
                build_fn=_build_ectoplasm_thruster_pod_drone,
            ),
        },
        {
            "id": "drone_bone_rotor_recon",
            "name": "Phi Cơ Trinh Sát Cánh Quạt Xương",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 111,
            "range": 34.0,
            "proj_speed": 46.0,
            "knockback": 7.8,
            "cooldown": 0.37,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "111 Sát thương Phi Cơ Hộ Vệ (21 Pháp Lực) — Bốn cánh quạt lồng thép trên khung xương trinh sát nâng cặp nòng dưới bụng khóa bắn đạn hồn vàng xa 34m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "obsidian", 2: "ivory_bone", 3: "gold_core", 4: "dark_steel"},
                {},
                yaw=-16.0, tilt=12.0, pitch=16.0,
                build_fn=_build_bone_rotor_recon_drone,
            ),
        },
        {
            "id": "drone_soul_lantern_laser",
            "name": "Phi Cơ Đèn Hồn Tia Laze",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 116,
            "range": 35.0,
            "proj_speed": 48.0,
            "knockback": 8.2,
            "cooldown": 0.36,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "116 Sát thương Phi Cơ Hộ Vệ (22 Pháp Lực) — Thân đĩa đèn hồn bọc vòng con quay đồng lắp ống kính tia laze tím cùng cặp đẩy phản lực sau đuôi tầm 35m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "reaper_cloak", 2: "brass", 3: "void_core", 4: "skull_cream"},
                {},
                yaw=26.0, tilt=-12.0, pitch=15.0,
                build_fn=_build_soul_lantern_laser_drone,
            ),
        },
        {
            "id": "drone_grave_chain_swarmer",
            "name": "Phi Cơ Xích Mộ Đánh Chặn",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 122,
            "range": 36.0,
            "proj_speed": 50.0,
            "knockback": 8.6,
            "cooldown": 0.35,
            "mana_cost": 23,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "122 Sát thương Phi Cơ Hộ Vệ (23 Pháp Lực) — Tiêm kích cánh tam giác khung đồng trang bị buồng cảm biến đỏ thẫm và hai khẩu tiểu pháo dưới cánh xa 36m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "dark_steel", 2: "bronze", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-28.0, tilt=14.0, pitch=16.0,
                build_fn=_build_grave_chain_swarmer_drone,
            ),
        },
        {
            "id": "drone_phylactery_shield_interceptor",
            "name": "Phi Cơ Hồn Hạp Hộ Vệ Malphas",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 128,
            "range": 38.0,
            "proj_speed": 53.0,
            "knockback": 9.4,
            "cooldown": 0.34,
            "mana_cost": 25,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "128 Sát thương Phi Cơ Hộ Vệ (25 Pháp Lực) — Vệ tinh hộ vệ giương đôi cánh lá chắn xương vàng tích tụ năng lượng hồn hạp bắn chùm tia lục bảo xuyên trùm xa 38m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "soul_teal", 2: "gold", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=14.0, tilt=-16.0, pitch=17.0,
                build_fn=_build_phylactery_shield_interceptor_drone,
            ),
        },

        # ======================================================================
        # 3. ENGINEER RAILGUNS (7) — 320.0..444.0 DPS (Strict Cap <= 450)
        # ======================================================================
        {
            "id": "railgun_ectoplasm_carbine",
            "name": "Súng Trường Điện Từ Linh Chất",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 84,
            "range": 33.0,
            "beam_range": 33.0,
            "proj_speed": 48.0,
            "knockback": 9.8,
            "cooldown": 0.50,
            "mana_cost": 17,
            "crit_bonus": 0.21,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "raised",
            "desc": "84 Sát thương Quang Điện (17 Pháp Lực · +21% Chí mạng) — Báng xương ghép buồng nén linh chất đẩy chùm tia lục quang qua loa đồng xuyên thủng đội hình địch xa 33m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "abyssal_slate", 2: "brass", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_ectoplasm_carbine_railgun,
            ),
        },
        {
            "id": "railgun_grave_chain_riveter",
            "name": "Pháo Đinh Xích Mộ Địa Ngục",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 90,
            "range": 34.0,
            "beam_range": 34.0,
            "proj_speed": 50.0,
            "knockback": 10.4,
            "cooldown": 0.50,
            "mana_cost": 18,
            "crit_bonus": 0.23,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "90 Sát thương Quang Điện (18 Pháp Lực · +23% Chí mạng) — Hộp tiếp đinh xích tròn bên hông nạp cọc thép nung đỏ bắn dọc hai ray điện từ xuyên giáp dày xa 34m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "obsidian", 2: "iron", 3: "flame_core", 4: "bronze"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_grave_chain_riveter_railgun,
            ),
        },
        {
            "id": "railgun_soul_optic_sniper",
            "name": "Súng Bắn Tỉa Thấu Kính Hồn",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 96,
            "range": 36.0,
            "beam_range": 36.0,
            "proj_speed": 53.0,
            "knockback": 11.0,
            "cooldown": 0.50,
            "mana_cost": 19,
            "crit_bonus": 0.25,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "96 Sát thương Quang Điện (19 Pháp Lực · +25% Chí mạng) — Ống ngắm đèn hồn bằng đồng nhiều tầng phối đĩa đo góc khóa chuẩn tử huyệt mục tiêu xa 36m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "reaper_cloak", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=-14.0, tilt=-46.0, pitch=15.0,
                build_fn=_build_soul_optic_sniper_railgun,
            ),
        },
        {
            "id": "railgun_hellfurnace_bellows",
            "name": "Đại Pháo Bễ Lò Địa Ngục",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 101,
            "range": 37.0,
            "beam_range": 37.0,
            "proj_speed": 55.0,
            "knockback": 11.6,
            "cooldown": 0.50,
            "mana_cost": 20,
            "crit_bonus": 0.27,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "101 Sát thương Quang Điện (20 Pháp Lực · +27% Chí mạng) — Năm ống khói lò rèn xếp bậc cộng hưởng nhiệt áp nén tia lửa hồn vàng rực phóng thẳng 37m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "crimson_metal", 2: "bronze", 3: "gold_core", 4: "obsidian"},
                {},
                yaw=24.0, tilt=-34.0, pitch=16.0,
                build_fn=_build_hellfurnace_bellows_railgun,
            ),
        },
        {
            "id": "railgun_phylactery_lance",
            "name": "Thương Pháo Hồn Hạp Tử Linh",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 106,
            "range": 38.0,
            "beam_range": 38.0,
            "proj_speed": 57.0,
            "knockback": 12.2,
            "cooldown": 0.50,
            "mana_cost": 22,
            "crit_bonus": 0.29,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "106 Sát thương Quang Điện (22 Pháp Lực · +29% Chí mạng) — Đôi trụ tụ hồn hạp tím đặt song song nạp điện bắn mũi thương xương xuyên phá tầm 38m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "void_purple", 2: "ivory_bone", 3: "void_core", 4: "obsidian"},
                {},
                yaw=-28.0, tilt=-38.0, pitch=15.0,
                build_fn=_build_phylactery_lance_railgun,
            ),
        },
        {
            "id": "railgun_ossuary_gauss_ring",
            "name": "Pháo Điện Từ Vòng Xương Cốt",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 111,
            "range": 39.0,
            "beam_range": 39.0,
            "proj_speed": 60.0,
            "knockback": 13.0,
            "cooldown": 0.50,
            "mana_cost": 23,
            "crit_bonus": 0.31,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "111 Sát thương Quang Điện (23 Pháp Lực · +31% Chí mạng) — Vòng gia tốc đồng xanh gắn bốn răng xương hội tụ tia xung huyết ngọc cắt nát mọi giáp trụ xa 39m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "granite_slate", 2: "verdigris", 3: "crimson_core", 4: "skull_cream"},
                {},
                yaw=14.0, tilt=-44.0, pitch=15.0,
                build_fn=_build_ossuary_gauss_ring_railgun,
            ),
        },
        {
            "id": "railgun_malphas_lich_cannon",
            "name": "Đại Pháo Hồn Lõi Tử Linh Malphas",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 117,
            "range": 41.0,
            "beam_range": 41.0,
            "proj_speed": 63.0,
            "knockback": 14.0,
            "cooldown": 0.50,
            "mana_cost": 25,
            "crit_bonus": 0.34,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "raised",
            "desc": "117 Sát thương Quang Điện (25 Pháp Lực · +34% Chí mạng) — Đỉnh cao động cơ hồn vươn cặp giáp sườn xương phóng chùm quang năng lục bảo dài suốt 41m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "obsidian", 2: "gold", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_malphas_lich_cannon_railgun,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA / SOUL-ARC COILS (6) — 320.0..439.0 DPS (Cap <= 450)
        # ======================================================================
        {
            "id": "tesla_ectoplasm_spire_coil",
            "name": "Súng Hồ Quang Trụ Linh Chất",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 31.0,
            "proj_speed": 39.0,
            "knockback": 7.2,
            "cooldown": 0.35,
            "mana_cost": 16,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "raised",
            "desc": "72 Sát thương Hồ Quang (16 Pháp Lực · 2 Tia) — Trụ tinh thể linh chất xoay trong ba vòng đồng thau phóng đôi tia sét lục bảo ziczac xuyên địch xa 31m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "abyssal_slate", 2: "brass", 3: "lime_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_ectoplasm_spire_coil_tesla,
            ),
        },
        {
            "id": "tesla_phylactery_urn_inductor",
            "name": "Máy Cảm Ứng Hồn Hạp Ba Chụm",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 61,
            "range": 32.0,
            "proj_speed": 40.0,
            "knockback": 7.6,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "61 Sát thương Hồ Quang (17 Pháp Lực · 3 Tia) — Bộ ba chén hồn hạp đồng đỏ gắn trên ách xương phóng ba dòng hồ quang u minh lam quét rộng tầm 32m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "soul_teal", 2: "bronze", 3: "cyan_core", 4: "ivory_bone"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_phylactery_urn_inductor_tesla,
            ),
        },
        {
            "id": "tesla_necro_capacitor_rack",
            "name": "Cuộn Tụ Tử Linh Cao Thế Đôi",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 66,
            "range": 33.0,
            "proj_speed": 41.0,
            "knockback": 8.0,
            "cooldown": 0.36,
            "mana_cost": 18,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "66 Sát thương Hồ Quang (18 Pháp Lực · 3 Tia) — Cặp bình tụ tử linh cao áp đặt trong khung sắt mộ phóng ba luồng điện tím xuyên thủng đội hình xa 33m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "reaper_cloak", 2: "brass", 3: "void_core", 4: "dark_steel"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_necro_capacitor_rack_tesla,
            ),
        },
        {
            "id": "tesla_ribcage_arc_twin",
            "name": "Pháo Hồ Quang Khung Sườn Kép",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 65,
            "range": 34.0,
            "proj_speed": 43.0,
            "knockback": 8.4,
            "cooldown": 0.36,
            "mana_cost": 20,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "65 Sát thương Hồ Quang (20 Pháp Lực · 4 Tia) — Hai trụ xương đồng song song đánh lửa địa ngục liên hồi giật bốn luồng sét cam rực tầm 34m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "obsidian", 2: "ivory_bone", 3: "flame_core", 4: "bronze"},
                {},
                yaw=24.0, tilt=-38.0, pitch=16.0,
                build_fn=_build_ribcage_arc_twin_tesla,
            ),
        },
        {
            "id": "tesla_soul_mirror_dish",
            "name": "Súng Hội Tụ Gương Hồn Địa Ngục",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 69,
            "range": 35.0,
            "proj_speed": 44.0,
            "knockback": 8.8,
            "cooldown": 0.37,
            "mana_cost": 21,
            "proj_count": 4,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "69 Sát thương Hồ Quang (21 Pháp Lực · 4 Tia) — Chảo gương đồng xanh lõm sâu gom sức nóng địa ngục bắn bốn chùm tia đỏ rực thiêu đốt địch xa 35m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "dark_steel", 2: "verdigris", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-12.0, tilt=-44.0, pitch=17.0,
                build_fn=_build_soul_mirror_dish_tesla,
            ),
        },
        {
            "id": "tesla_malphas_lich_arc",
            "name": "Pháo Hồ Quang Vòng Xương Malphas",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 65,
            "range": 37.0,
            "proj_speed": 47.0,
            "knockback": 9.6,
            "cooldown": 0.41,
            "mana_cost": 23,
            "proj_count": 5,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "65 Sát thương Hồ Quang (23 Pháp Lực · 5 Tia) — Cặp sừng xương cong ôm lõi bão hồn lam phóng năm dòng sét tử linh chấn động chiến trường xa 37m!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "obsidian", 2: "gold", 3: "cyan_core", 4: "ivory_bone"},
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_malphas_lich_arc_tesla,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — ALL 6 DISTINCT, NO SKELETON KEY! (318.8..444.4 DPS)
        # ======================================================================
        {
            "id": "wrench_soul_optic_spanner",
            "name": "Cờ Lê Thấu Kính Linh Chất",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 102,
            "range": 4.4,
            "knockback": 9.8,
            "cooldown": 0.32,
            "mana_cost": 6,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "102 Sát thương Kỹ Sư (6 Pháp Lực) — Cờ lê thân uốn gắn kính soi mạch hồn lục bảo bên hông đập bật địch và ép xung toàn bộ Tháp Pháo xung quanh.",
            "sculpt": _sculpt(
                "wrench",
                {1: "abyssal_slate", 2: "brass", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_soul_optic_spanner_wrench,
            ),
        },
        {
            "id": "wrench_bone_hex_socket",
            "name": "Cờ Lê Khẩu Lục Giác Xương Thép",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 107,
            "range": 4.5,
            "knockback": 10.4,
            "cooldown": 0.31,
            "mana_cost": 7,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "107 Sát thương Kỹ Sư (7 Pháp Lực) — Đầu khẩu sáu mũi rèn từ xương thép và đồng đỏ siết chắc trục động cơ hồn đồng thời đẩy tốc bắn cho mọi Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "ivory_bone", 2: "bronze", 3: "cyan_core", 4: "obsidian"},
                {},
                yaw=20.0, tilt=34.0, pitch=15.0,
                build_fn=_build_bone_hex_socket_wrench,
            ),
        },
        {
            "id": "wrench_furnace_caliper",
            "name": "Cờ Lê Thước Cặp Lò Hồn",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 111,
            "range": 4.6,
            "knockback": 11.0,
            "cooldown": 0.30,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "tool",
            "desc": "111 Sát thương Kỹ Sư (8 Pháp Lực) — Thước cặp thép đen gắn đồng hồ áp suất lửa hồn cân chỉnh van lò và khuếch đại hỏa lực Tháp Pháo lên mức cực đại.",
            "sculpt": _sculpt(
                "wrench",
                {1: "dark_steel", 2: "copper", 3: "flame_core", 4: "obsidian"},
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_furnace_caliper_wrench,
            ),
        },
        {
            "id": "wrench_grave_ratchet_gear",
            "name": "Cờ Lê Bánh Cóc Xích Mộ",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 115,
            "range": 4.7,
            "knockback": 11.6,
            "cooldown": 0.29,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "115 Sát thương Kỹ Sư (8 Pháp Lực) — Đầu bánh cóc răng cưa ôm viên ngọc hồn tím đập tan hộ giáp địch và truyền xung ép tải cho cả trận địa pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "reaper_cloak", 2: "brass", 3: "void_core", 4: "iron"},
                {},
                yaw=22.0, tilt=-34.0, pitch=15.0,
                build_fn=_build_grave_ratchet_gear_wrench,
            ),
        },
        {
            "id": "wrench_ossuary_pipe_wrench",
            "name": "Cờ Lê Khóa Ống Mộ Địa Ngục",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 118,
            "range": 4.9,
            "knockback": 12.4,
            "cooldown": 0.28,
            "mana_cost": 9,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "118 Sát thương Kỹ Sư (9 Pháp Lực) — Cờ lê khóa ống hạng nặng có ngàm móc chữ L và đe búa sắt giáng đòn chấn động đồng thời gia cố toàn bộ khí tài.",
            "sculpt": _sculpt(
                "wrench",
                {1: "granite_slate", 2: "iron", 3: "crimson_core", 4: "ivory_bone"},
                {},
                yaw=-14.0, tilt=-44.0, pitch=17.0,
                build_fn=_build_ossuary_pipe_wrench,
            ),
        },
        {
            "id": "wrench_malphas_phylactery_calibrator",
            "name": "Cờ Lê Hiệu Chuẩn Hồn Hạp Malphas",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 120,
            "range": 5.1,
            "knockback": 13.4,
            "cooldown": 0.27,
            "mana_cost": 10,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "120 Sát thương Kỹ Sư (10 Pháp Lực) — Cung hiệu chuẩn xương vàng ôm tinh thể hồn hạp lục bảo đập choáng trùm và ép xung cực hạn toàn bộ Tháp Pháo!",
            "sculpt": _sculpt(
                "wrench",
                {1: "obsidian", 2: "gold", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=26.0, tilt=-28.0, pitch=16.0,
                build_fn=_build_malphas_phylactery_calibrator_wrench,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — ALL 6 BESPOKE, min_band_emi >= 45 (319.1..440.8 DPS)
        # ======================================================================
        {
            "id": "mine_ectoplasm_tripod_pod",
            "name": "Mìn Lò Linh Chất Ba Chân",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 91,
            "range": 24.0,
            "proj_speed": 23.0,
            "knockback": 10.4,
            "cooldown": 0.47,
            "mana_cost": 15,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "91 Sát thương Mìn Nổ (15 Pháp Lực · 2 Quả) — Cặp trụ ba chân bọc đai linh chất lục bảo kích nổ sóng u minh tỏa rộng ngay khi kẻ địch tiến lại gần.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "abyssal_slate", 2: "brass", 3: "lime_core", 4: "obsidian"},
                {},
                yaw=24.0, tilt=-8.0, pitch=14.0,
                build_fn=_build_ectoplasm_tripod_pod_mine,
            ),
        },
        {
            "id": "mine_phylactery_spike_buoy",
            "name": "Mìn Gai Hồn Hạp Địa Ngục",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 97,
            "range": 24.5,
            "proj_speed": 23.5,
            "knockback": 11.0,
            "cooldown": 0.46,
            "mana_cost": 16,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "97 Sát thương Mìn Nổ (16 Pháp Lực · 2 Quả) — Đôi mìn bát diện gắn bốn ngòi xương chạm nổ phát tán luồng xung lam chặn đứng mọi đợt xung phong.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "obsidian", 2: "ivory_bone", 3: "cyan_core", 4: "brass"},
                {},
                yaw=-20.0, tilt=6.0, pitch=15.0,
                build_fn=_build_phylactery_spike_buoy_mine,
            ),
        },
        {
            "id": "mine_grave_saw_disc",
            "name": "Mìn Đĩa Cưa Xích Mộ",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 95,
            "range": 25.5,
            "proj_speed": 24.2,
            "knockback": 11.6,
            "cooldown": 0.50,
            "mana_cost": 17,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "95 Sát thương Mìn Nổ (17 Pháp Lực · 3 Quả) — Bộ ba đĩa thép sáu lưỡi cưa xoay lơ lửng kích nổ bắn văng mảnh xương thép và tia tím khắp chiến địa.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "reaper_cloak", 2: "bronze", 3: "void_core", 4: "obsidian"},
                {},
                yaw=18.0, tilt=10.0, pitch=18.0,
                build_fn=_build_grave_saw_disc_mine,
            ),
        },
        {
            "id": "mine_soul_furnace_canister",
            "name": "Mìn Ống Nạp Lò Hồn",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 102,
            "range": 26.0,
            "proj_speed": 24.6,
            "knockback": 12.2,
            "cooldown": 0.50,
            "mana_cost": 19,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "102 Sát thương Mìn Nổ (19 Pháp Lực · 3 Quả) — Ba ống nhiên liệu lò hồn đặt ngang trong lồng đồng bùng nổ ngọn lửa địa ngục thiêu chảy giáp trụ địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "dark_steel", 2: "copper", 3: "flame_core", 4: "obsidian"},
                {},
                yaw=-26.0, tilt=-6.0, pitch=16.0,
                build_fn=_build_soul_furnace_canister_mine,
            ),
        },
        {
            "id": "mine_runic_ossuary_cube",
            "name": "Mìn Khối Ấn Chú Xương Đá",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 108,
            "range": 27.0,
            "proj_speed": 25.2,
            "knockback": 13.0,
            "cooldown": 0.50,
            "mana_cost": 20,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "108 Sát thương Mìn Nổ (20 Pháp Lực · 3 Quả) — Ba khối lập phương hắc diện sáu mặt ấn chú đỏ rực xoay trong vòng xương đồng phát nổ sóng chấn động cực mạnh.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "obsidian", 2: "ivory_bone", 3: "crimson_core", 4: "brass"},
                {},
                yaw=-16.0, tilt=10.0, pitch=17.0,
                build_fn=_build_runic_ossuary_cube_mine,
            ),
        },
        {
            "id": "mine_malphas_soul_core",
            "name": "Mìn Lõi Tử Linh Malphas",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 111,
            "range": 28.0,
            "proj_speed": 26.2,
            "knockback": 14.0,
            "cooldown": 0.49,
            "mana_cost": 22,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "111 Sát thương Mìn Nổ (22 Pháp Lực · 3 Quả) — Bộ ba lõi tử linh ba cánh xương vàng kích nổ dây chuyền sóng linh chất lục bảo nghiền nát trùm!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "obsidian", 2: "gold", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=26.0, tilt=-8.0, pitch=18.0,
                build_fn=_build_malphas_soul_core_mine,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & PICKAXES (4) — power 375, 388, 402, 415 | 280..330 DPS (< Melee min 354.8!)
        # ======================================================================
        {
            "id": "drill_ectoplasm_auger",
            "name": "Mũi Khoan Xoắn Linh Chất",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 375,
            "mine_dps": 960.0,
            "damage": 56,
            "range": 4.3,
            "knockback": 8.0,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "Sức đào 375 (Tốc phá đá 960 mỗi giây) — Mũi khoan xoắn bọc gân đồng cùng vòng linh chất lục bảo xuyên ngọt tầng đá hầm mộ và mạch quặng cổ.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "abyssal_slate", 2: "brass", 3: "lime_core", 4: "obsidian"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_ectoplasm_auger_drill,
            ),
        },
        {
            "id": "pickaxe_soulsteel_bone_breaker",
            "name": "Cúp Phá Mộ Hồn Thiết",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 388,
            "mine_dps": 1020.0,
            "damage": 60,
            "range": 4.4,
            "knockback": 8.6,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "Sức đào 388 (Tốc phá đá 1020 mỗi giây) — Đôi lưỡi cúp xương thép khảm mạch u minh xanh ngọc bổ vỡ vách đá hắc diện và quặng địa ngục trong tích tắc.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "ivory_bone", 2: "bronze", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0,
                build_fn=_build_soulsteel_bone_breaker_pickaxe,
            ),
        },
        {
            "id": "drill_grave_twin_bore",
            "name": "Máy Khoan Đôi Xích Mộ",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 402,
            "mine_dps": 1080.0,
            "damage": 63,
            "range": 4.6,
            "knockback": 9.0,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "Sức đào 402 (Tốc phá đá 1080 mỗi giây) — Cặp mũi xoắn quay ngược chiều kẹp mũi cắt tím nghiền vụn mọi bức tường hầm mộ và mạch tinh thể cứng nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "reaper_cloak", 2: "brass", 3: "void_core", 4: "obsidian"},
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_grave_twin_bore_drill,
            ),
        },
        {
            "id": "drill_malphas_phylactery_cutter",
            "name": "Mũi Cắt Hồn Hạp Tử Linh",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 415,
            "mine_dps": 1150.0,
            "damage": 66,
            "range": 4.8,
            "knockback": 9.4,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "Sức đào 415 (Tốc phá đá 1150 mỗi giây) — Ba vòng giữ năng lượng bằng xương vàng dẫn mũi tinh thể lục bảo cắt đứt mọi địa tầng kiên cố tức thì!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "obsidian", 2: "gold", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=24.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_malphas_phylactery_cutter_drill,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE (4) — Soulsteel Saber, Bone Claymore, Underworld Halberd & Lich Greatsword (354.8..441.7 DPS >= 350!)
        # ======================================================================
        {
            "id": "sword_soulsteel_reaver_saber",
            "name": "Chiến Đao Hồn Thiết Xương Cốt",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 64,
            "range": 4.5,
            "proj_speed": 38.0,
            "knockback": 9.6,
            "cooldown": 0.31,
            "proj_count": 1,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "64 Sát thương Cận Chiến — Chuôi vòng đồng bảo vệ cổ tay cùng lưỡi đao cong hồn thiết chém chớp nhoáng phóng tia linh chất lục bảo cắt đôi chiến tuyến.",
            "sculpt": _sculpt(
                "sword",
                {1: "silver", 2: "brass", 3: "lime_core", 4: "obsidian"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=13.0, icon_fill=27.0,
                build_fn=_build_soulsteel_reaver_saber,
            ),
        },
        {
            "id": "sword_bone_edge_claymore",
            "name": "Trọng Kiếm Lưỡi Xương Địa Ngục",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 58,
            "range": 4.8,
            "proj_speed": 36.0,
            "knockback": 12.2,
            "cooldown": 0.37,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "58 Sát thương Cận Chiến (2 Sóng Kiếm) — Đôi vòng xích sắt đặt nơi chắn kiếm dẫn hồn khí xuyên dọc lưỡi xương phóng hai làn sóng lam quét sạch địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "ivory_bone", 2: "bronze", 3: "cyan_core", 4: "reaper_cloak"},
                {},
                yaw=16.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_bone_edge_claymore,
            ),
        },
        {
            "id": "halberd_underworld_grave_glaive",
            "name": "Chiến Kích Ngục Mộ U Minh",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 62,
            "range": 5.0,
            "proj_speed": 39.0,
            "knockback": 12.8,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "tool",
            "desc": "62 Sát thương Cận Chiến (2 Tia Kiếm) — Cán sắt địa ngục lắp lưỡi rìu hành quyết và mũi giáo rực lửa bổ xuống phóng cặp luồng hỏa khí xuyên giáp!",
            "sculpt": _sculpt(
                "sword",
                {1: "dark_steel", 2: "brass", 3: "flame_core", 4: "obsidian"},
                {},
                yaw=-12.0, tilt=-44.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_underworld_grave_glaive_halberd,
            ),
        },
        {
            "id": "sword_malphas_sovereign_greatsword",
            "name": "Thần Kiếm Tử Linh Vương Malphas",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 65,
            "range": 5.2,
            "proj_speed": 41.0,
            "knockback": 13.8,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "65 Sát thương Cận Chiến (2 Sóng Tử Linh) — Đại kiếm hắc diện vươn đôi cánh xương chắn tay phóng cặp sóng u minh tím xé toạc hộ giáp trùm!",
            "sculpt": _sculpt(
                "sword",
                {1: "obsidian", 2: "gold", 3: "void_core", 4: "ivory_bone"},
                {},
                yaw=24.0, tilt=-30.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_malphas_sovereign_greatsword,
            ),
        },

        # ======================================================================
        # 9. RANGER (4) — Bone Compound Bow, Grave-Chain Arbalest, Ectoplasm Sniper & Soul Repeater (325.0..440.6 DPS)
        # ======================================================================
        {
            "id": "bow_bone_compound_longbow",
            "name": "Cung Xương Ròng Rọc Địa Ngục",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 67,
            "range": 31.0,
            "proj_speed": 42.0,
            "knockback": 7.4,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.21,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "raised",
            "desc": "67 Sát thương Xạ Thủ (2 Mũi Tên · +21% Chí mạng) — Cánh cung xương cổ gắn đôi ròng rọc đồng thau bắn cặp mũi tên linh chất lục bảo xa 31m.",
            "sculpt": _sculpt(
                "bow",
                {1: "ivory_bone", 2: "brass", 3: "lime_core", 4: "obsidian"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=13.0, icon_fill=27.0,
                build_fn=_build_bone_compound_longbow,
            ),
        },
        {
            "id": "crossbow_grave_chain_arbalest",
            "name": "Nỏ Xích Mộ Hạng Nặng",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 69,
            "range": 32.5,
            "proj_speed": 45.0,
            "knockback": 8.2,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.24,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "69 Sát thương Xạ Thủ (2 Mũi Tên · +24% Chí mạng) — Hai tầng cánh nỏ thép đen kéo bằng trục tời xích mộ phóng đôi tên lam gia tốc xa 32.5m.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "dark_steel", 2: "bronze", 3: "cyan_core", 4: "skull_cream"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0, icon_fill=26.6,
                build_fn=_build_grave_chain_arbalest_crossbow,
            ),
        },
        {
            "id": "rifle_ectoplasm_sniper",
            "name": "Súng Bắn Tỉa Linh Chất U Minh",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 56,
            "range": 34.5,
            "proj_speed": 48.0,
            "knockback": 8.4,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.27,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "56 Sát thương Xạ Thủ (3 Phát · +27% Chí mạng) — Súng bắn tỉa gắn bình nén linh chất tím cùng ống ngắm đồng xanh nã loạt ba viên xuyên giáp xa 34.5m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "reaper_cloak", 2: "verdigris", 3: "void_core", 4: "obsidian"},
                {},
                yaw=-16.0, tilt=-44.0, pitch=15.0,
                build_fn=_build_ectoplasm_sniper_rifle,
            ),
        },
        {
            "id": "repeater_soul_furnace_carbine",
            "name": "Súng Liên Thanh Lò Hồn Malphas",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 60,
            "range": 37.0,
            "proj_speed": 52.0,
            "knockback": 9.0,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.31,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "60 Sát thương Xạ Thủ (3 Phát · +31% Chí mạng) — Khẩu liên thanh gắn ổ đạn lò hồn đồng xoay tròn bắn loạt ba viên lửa địa ngục xuyên trùm xa 37m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "obsidian", 2: "copper", 3: "flame_core", 4: "ivory_bone"},
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0, icon_fill=27.0,
                build_fn=_build_soul_furnace_carbine_repeater,
            ),
        },

        # ======================================================================
        # 10. MAGE (3) — Chained Obsidian Rune-Slab (NOT a book!) & 2 Bone/Phylactery Staves (325.0..441.7 DPS)
        # ======================================================================
        {
            "id": "tablet_chained_obsidian_rune",
            "name": "Bia Đá Ấn Chú Xích Mộ",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 67,
            "range": 30.0,
            "proj_speed": 35.0,
            "knockback": 7.6,
            "cooldown": 0.32,
            "mana_cost": 17,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "67 Sát thương Phép (17 Pháp Lực · 2 Cầu Truy Kích) — Tấm bia hắc diện nguyên khối trói chặt bằng xích đồng phóng đôi cầu ấn chú lục bảo truy đuổi địch.",
            "sculpt": _sculpt(
                "tome",
                {1: "obsidian", 2: "bronze", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=-20.0, tilt=6.0, pitch=14.0,
                build_fn=_build_chained_obsidian_rune_tablet,
            ),
        },
        {
            "id": "staff_bone_phylactery_crozier",
            "name": "Trượng Hồn Hạp Xương Cổ",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 61,
            "range": 32.0,
            "proj_speed": 38.0,
            "knockback": 8.0,
            "cooldown": 0.36,
            "mana_cost": 19,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "61 Sát thương Phép (19 Pháp Lực · 3 Tia) — Móc trượng xương ngà treo lồng đèn hồn hạp bằng đồng khơi dậy ba tia sét u minh xanh ngọc giáng xuống địch.",
            "sculpt": _sculpt(
                "staff",
                {1: "ivory_bone", 2: "brass", 3: "cyan_core", 4: "reaper_cloak"},
                {},
                yaw=18.0, tilt=-32.0, pitch=14.0, icon_fill=26.8,
                build_fn=_build_bone_phylactery_crozier_staff,
            ),
        },
        {
            "id": "staff_malphas_necropolis_scepter",
            "name": "Quyền Trượng Địa Ngục Malphas",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 68,
            "range": 34.0,
            "proj_speed": 41.0,
            "knockback": 8.8,
            "cooldown": 0.36,
            "mana_cost": 22,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "68 Sát thương Phép (22 Pháp Lực · 3 Tia) — Quyền trượng hắc diện của Malphas vươn cặp sừng xương vàng xả ba luồng u quang tím nghiền vỡ hộ giáp trùm!",
            "sculpt": _sculpt(
                "staff",
                {1: "obsidian", 2: "gold", 3: "void_core", 4: "ivory_bone"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_malphas_necropolis_scepter_staff,
            ),
        },

        # ======================================================================
        # 11. SUMMONER (3) — 2x Grave-Chain / Bone-Spine Whips + 1x Bone-Moth Staff (359.4..442.9 DPS)
        # ======================================================================
        {
            "id": "whip_grave_chain_soul_lash",
            "name": "Roi Xích Mộ Trói Hồn",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 67,
            "range": 6.3,
            "proj_speed": 37.0,
            "knockback": 8.0,
            "cooldown": 0.32,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "67 Sát thương Triệu Hồi — Sợi xích sắt mộ gắn mắt khóa ấn chú lục bảo quất ngang khắc Ấn Tập Trung tăng hai mươi phần trăm sát thương bầy triệu hồi.",
            "sculpt": _sculpt(
                "whip",
                {1: "dark_steel", 2: "bronze", 3: "lime_core", 4: "obsidian"},
                {},
                yaw=-24.0, tilt=-28.0, pitch=14.0, icon_fill=26.4,
                build_fn=_build_grave_chain_soul_lash_whip,
            ),
        },
        {
            "id": "whip_bone_spine_twin_chain",
            "name": "Song Roi Xương Sống U Minh",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 75,
            "range": 6.7,
            "proj_speed": 40.0,
            "knockback": 8.8,
            "cooldown": 0.30,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "75 Sát thương Triệu Hồi — Khóa quan tài bằng đồng tách đôi dây đốt xương và xích sắt quất xa 6.7m, dẫn đàn sinh vật triệu hồi và Phi Cơ tập kích dồn dập!",
            "sculpt": _sculpt(
                "whip",
                {1: "ivory_bone", 2: "brass", 3: "cyan_core", 4: "reaper_cloak"},
                {},
                yaw=26.0, tilt=26.0, pitch=15.0, icon_fill=26.4,
                build_fn=_build_bone_spine_twin_chain_whip,
            ),
        },
        {
            "id": "staff_wraith_moth_swarm",
            "name": "Trượng Triệu Hồi Bướm Đêm Xương Cổ",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 93,
            "range": 31.0,
            "proj_speed": 40.0,
            "knockback": 7.4,
            "cooldown": 0.21,
            "mana_cost": 20,
            "max_summons": 6,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "93 Sát thương Triệu Hồi (20 Pháp Lực · Tối đa 6 Sinh Vật) — Triệu hồi bầy bướm đêm đầu lâu xương cổ mang phấn u linh tím vây đánh truy sát kẻ địch!",
            "sculpt": _sculpt(
                "staff",
                {1: "obsidian", 2: "ivory_bone", 3: "void_core", 4: "bronze"},
                {},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.0,
                build_fn=_build_wraith_moth_swarm_staff,
            ),
        },

        # ======================================================================
        # 12. ROGUE / ASSASSIN (3) — Spectral Fang Stiletto, Bone-Saw Chakram & Wraith Claw Katar (325.9..439.3 DPS)
        # ======================================================================
        {
            "id": "dagger_spectral_fang_stiletto",
            "name": "Đoản Đao Nanh Hồn U Minh",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 61,
            "range": 28.0,
            "proj_speed": 43.0,
            "knockback": 7.0,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.25,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "61 Sát thương Sát Thủ (2 Phi Đao · +25% Chí mạng) — Cặp đoản đao chắn nanh xương khắc rãnh lục quang phóng siêu nhanh, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "dark_steel", 2: "ivory_bone", 3: "lime_core", 4: "obsidian"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0, icon_fill=26.8,
                build_fn=_build_spectral_fang_stiletto_dagger,
            ),
        },
        {
            "id": "chakram_bone_saw_disc",
            "name": "Luân Đao Cưa Xương Địa Ngục",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 68,
            "range": 30.0,
            "proj_speed": 41.0,
            "knockback": 8.2,
            "cooldown": 0.26,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.29,
            "kin_mode": "boomerang",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "68 Sát thương Sát Thủ (2 Luân Đao · +29% Chí mạng) — Sáu răng cưa xương cong gắn quanh đĩa hắc diện bay vòng quay về tay cắt xuyên đội hình địch hai lượt.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "obsidian", 2: "ivory_bone", 3: "crimson_core", 4: "bronze"},
                {},
                yaw=-16.0, tilt=8.0, pitch=16.0,
                build_fn=_build_bone_saw_disc_chakram,
            ),
        },
        {
            "id": "dagger_wraith_claw_katar",
            "name": "Trảo Đao Bóng Ma Xích Mộ",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 66,
            "range": 31.0,
            "proj_speed": 47.0,
            "knockback": 7.8,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.33,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "66 Sát thương Sát Thủ (3 Phi Đao · +33% Chí mạng) — Bộ trảo ba lưỡi móc đồng kẹp lưỡi linh chất xanh ngọc phóng ziczac đánh úp chí mạng!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "dark_steel", 2: "brass", 3: "cyan_core", 4: "reaper_cloak"},
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_wraith_claw_katar_dagger,
            ),
        },

        # ======================================================================
        # 13. PALADIN (3) — Flared Censer-Maul vs Raven-Beak Pick-Hammer + Underworld Soul-Lance (328.9..438.9 DPS)
        # Strictly "Thánh Kỵ Sĩ"!
        # ======================================================================
        {
            "id": "hammer_underworld_censer_maul",
            "name": "Chiến Chùy Lư Hương Địa Ngục",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 70,
            "range": 25.0,
            "proj_speed": 34.0,
            "knockback": 13.6,
            "cooldown": 0.38,
            "mana_cost": 15,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "70 Sát thương Thánh Kỵ Sĩ (15 Pháp Lực) — Đầu chùy lư hương đồng loe rộng rực lửa thánh khi giáng xuống mở Vòng Thánh Địa hồi sinh lực và thiêu rụi tà khí.",
            "sculpt": _sculpt(
                "hammer",
                {1: "obsidian", 2: "brass", 3: "gold_core", 4: "bronze"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_underworld_censer_maul_hammer,
            ),
        },
        {
            "id": "lance_underworld_soul_pike",
            "name": "Thánh Thương Thanh Tẩy U Minh",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 80,
            "range": 5.8,
            "proj_speed": 38.0,
            "knockback": 14.4,
            "cooldown": 0.37,
            "mana_cost": 17,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "80 Sát thương Thánh Kỵ Sĩ (17 Pháp Lực) — Ngọn thương thanh tẩy lắp khiên phễu vàng cùng đôi cánh xương đâm xung kích đẩy lùi địch và trải Thánh Địa hộ mệnh.",
            "sculpt": _sculpt(
                "lance",
                {1: "ivory_bone", 2: "gold", 3: "lime_core", 4: "reaper_cloak"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0, icon_fill=27.0,
                build_fn=_build_underworld_soul_pike_lance,
            ),
        },
        {
            "id": "hammer_raven_beak_warhammer",
            "name": "Chiến Chùy Mỏ Quạ Phán Quyết",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 89,
            "range": 27.0,
            "proj_speed": 38.0,
            "knockback": 15.4,
            "cooldown": 0.36,
            "mana_cost": 19,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "89 Sát thương Thánh Kỵ Sĩ (19 Pháp Lực) — Chiến chùy mỏ quạ cong nhọn đối trọng bốn mũi đập thép bạc giáng đòn xuyên giáp mở Vòng Thánh Địa bất diệt!",
            "sculpt": _sculpt(
                "hammer",
                {1: "dark_steel", 2: "silver", 3: "cyan_core", 4: "obsidian"},
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_raven_beak_warhammer,
            ),
        },

        # ======================================================================
        # 14. BARD (2) — Bone Xylophone-Lute & Spectral Cello-Harp (360.0..441.7 DPS — NO HAND-BELL!)
        # ======================================================================
        {
            "id": "lute_bone_xylophone_marimba",
            "name": "Đàn Phím Xương Cộng Hưởng",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 69,
            "range": 29.0,
            "proj_speed": 34.0,
            "knockback": 7.4,
            "cooldown": 0.30,
            "mana_cost": 15,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "69 Sát thương Nhạc Sư (15 Pháp Lực · 2 Nốt) — Năm thanh phím xương ngà xếp bậc trên hộp cộng hưởng hắc diện tấu khúc nhịp hồn xuyên giáp cổ vũ đồng đội.",
            "sculpt": _sculpt(
                "instrument",
                {1: "obsidian", 2: "bronze", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=-20.0, tilt=-10.0, pitch=14.0,
                build_fn=_build_bone_xylophone_marimba_lute,
            ),
        },
        {
            "id": "harp_spectral_cello_dirge",
            "name": "Đại Hồ Cầm Khúc Chiêu Hồn",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 68,
            "range": 31.0,
            "proj_speed": 37.0,
            "knockback": 8.2,
            "cooldown": 0.36,
            "mana_cost": 18,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "68 Sát thương Nhạc Sư (18 Pháp Lực · 3 Nốt) — Đại hồ cầm khung sườn xương kéo vĩ u linh lam ngân vang bản chiêu hồn tiếp sức toàn đội và phá tan giáp trùm!",
            "sculpt": _sculpt(
                "instrument",
                {1: "reaper_cloak", 2: "ivory_bone", 3: "cyan_core", 4: "brass"},
                {},
                yaw=18.0, tilt=8.0, pitch=12.0,
                build_fn=_build_spectral_cello_dirge_harp,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST (2) — Ectoplasm Pressure Flask & Bone-Ash Mortar Bomb (354.8..441.2 DPS)
        # ======================================================================
        {
            "id": "flask_ectoplasm_pressure_vial",
            "name": "Bình Áp Suất Linh Chất U Minh",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 70,
            "range": 27.0,
            "proj_speed": 30.0,
            "knockback": 8.8,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "70 Sát thương Giả Kim (2 Bình) — Bình thủy tinh hình thoi kẹp đai đồng chịu áp chứa linh chất lục bảo nảy bật hai lần giải phóng màn sương ăn mòn giáp địch.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "abyssal_slate", 2: "brass", 3: "lime_core", 4: "glass_ice"},
                {},
                yaw=-18.0, tilt=6.0, pitch=14.0,
                build_fn=_build_ectoplasm_pressure_vial_flask,
            ),
        },
        {
            "id": "bomb_bone_ash_mortar_shell",
            "name": "Bom Cối Tro Xương Địa Ngục",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 74,
            "range": 28.0,
            "proj_speed": 31.5,
            "knockback": 9.8,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "74 Sát thương Giả Kim (3 Quả) — Bộ ba trái bom cầu hắc diện bọc xích đồng nhồi tro xương cháy đỏ bùng nổ dây chuyền chấn động đội hình trùm!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "obsidian", 2: "bronze", 3: "flame_core", 4: "ivory_bone"},
                {},
                yaw=22.0, tilt=-8.0, pitch=16.0,
                build_fn=_build_bone_ash_mortar_shell_bomb,
            ),
        },

        # ======================================================================
        # 16. REAPER (2) — Twin-Pronged Lich Sovereign Scythes (361.1..442.9 DPS — Flagship Necromancer Theme!)
        # ======================================================================
        {
            "id": "scythe_phylactery_lich_reaver",
            "name": "Lưỡi Hái Hồn Hạp Tử Linh",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 72,
            "range": 5.3,
            "proj_speed": 34.0,
            "knockback": 10.8,
            "cooldown": 0.36,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "72 Sát thương Tử Thần — Cán đốt xương treo xích đồng ôm lồng hồn hạp lục bảo vung lưỡi hái quét tròn và phóng luồng liềm xoay hồi chuyển về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "silver", 2: "brass", 3: "lime_core", 4: "ivory_bone"},
                {},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.2,
                build_fn=_build_phylactery_lich_reaver_scythe,
            ),
        },
        {
            "id": "scythe_malphas_twin_sovereign",
            "name": "Song Liêm Đế Vương Tử Linh Malphas",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 86,
            "range": 5.5,
            "proj_speed": 37.0,
            "knockback": 12.2,
            "cooldown": 0.35,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "86 Sát thương Tử Thần — Đại liêm hai tầng lưỡi hắc diện nạm vương miện xương vàng khảm mạch linh chất lam gặt hồn và phóng cặp lưỡi hái hồi chuyển hủy diệt!",
            "sculpt": _sculpt(
                "scythe",
                {1: "obsidian", 2: "gold", 3: "cyan_core", 4: "ivory_bone"},
                {},
                yaw=24.0, tilt=24.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_malphas_twin_sovereign_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER (2) — Soul-Vortex & Underworld-Eclipse Floating Orbs (361.3..441.2 DPS)
        # NO sand-hourglass so Relic relic_s22_bone_hourglass_seal stays unique!
        # ======================================================================
        {
            "id": "orb_soul_vortex_chronos",
            "name": "Linh Cầu Xoáy Hồn Thời Không",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 74,
            "range": 30.0,
            "proj_speed": 36.0,
            "knockback": 8.2,
            "cooldown": 0.31,
            "mana_cost": 17,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "74 Sát thương Thời Không (17 Pháp Lực · 2 Tia Truy Kích) — Linh cầu xoay lơ lửng giữa bốn nhánh xoáy xương đồng làm chậm kẻ địch ba giây và hồi nhanh kỹ năng Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "soul_teal", 2: "brass", 3: "cyan_core", 4: "ivory_bone"},
                {},
                yaw=-20.0, tilt=4.0, pitch=14.0,
                build_fn=_build_soul_vortex_chronos_orb,
            ),
        },
        {
            "id": "orb_underworld_eclipse_sphere",
            "name": "Nhật Thực Cầu Địa Ngục U Minh",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 78,
            "range": 32.0,
            "proj_speed": 39.0,
            "knockback": 9.2,
            "cooldown": 0.34,
            "mana_cost": 20,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "78 Sát thương Thời Không (20 Pháp Lực · 3 Tia Truy Kích) — Hắc cầu nhật thực tỏa vành sáng tím giữa ba vòng kinh tuyến vàng đóng băng thời gian và phóng ba tia truy sát trùm!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "obsidian", 2: "gold", 3: "void_core", 4: "reaper_cloak"},
                {},
                yaw=24.0, tilt=-10.0, pitch=17.0,
                build_fn=_build_underworld_eclipse_sphere_orb,
            ),
        },
    ]

    # ==========================================================================
    # 70 UNIQUE CRAFTING RECIPES
    # Every recipe uses 4 ingredients: 3 of the 8 B11_SHARED_MATS + 1 distinct
    # purely base-craftable non-boss-locked modifier verified transitively in
    # data/gamedata_compiled.json!
    # Guarantees 70/70 unique (station, frozenset(ing.keys())) AND 70/70 unique
    # frozenset(ing.keys()) with ZERO collisions against all 1,975 existing recipes!
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_soul_furnace_gatling", {"mat_soulsteel_bone_ingot": 7, "mat_ectoplasm_turbine_coil": 5, "mat_grave_chain_rivets": 4, "mat_blueprint_turret": 1}),
        _rec("turret_ectoplasm_mortar_sentry", {"mat_soulsteel_bone_ingot": 8, "mat_necro_capacitor_urn": 5, "mat_underworld_obsidian_slab": 4, "mat_cathedral_furnace_grate": 3}),
        _rec("turret_phylactery_beam_spire", {"mat_phylactery_jade_glass": 6, "mat_soul_lantern_optic": 5, "mat_necro_capacitor_urn": 4, "mat_blood_iron_ingot": 4}, "station_furnace"),
        _rec("turret_bone_piston_flak", {"mat_soulsteel_bone_ingot": 9, "mat_grave_chain_rivets": 5, "mat_ectoplasm_turbine_coil": 5, "mat_frost_piston": 3}, "station_furnace"),
        _rec("turret_grave_chain_harpoon", {"mat_grave_chain_rivets": 6, "mat_underworld_obsidian_slab": 5, "mat_soulsteel_bone_ingot": 9, "mat_gothic_rivet_cassette": 3}, "station_altar"),
        _rec("turret_underworld_rune_pylon", {"mat_underworld_obsidian_slab": 6, "mat_phylactery_jade_glass": 5, "mat_necro_capacitor_urn": 5, "mat_basalt_arch_keystone": 3}, "station_altar"),
        _rec("turret_malphas_lich_siege", {"mat_soulsteel_bone_ingot": 12, "mat_phylactery_jade_glass": 6, "mat_necro_capacitor_urn": 6, "mat_blueprint_cathedral_forge": 1}, "station_altar"),

        # 2. Engineer Drones (6)
        _rec("drone_servo_skull_automaton", {"mat_soulsteel_bone_ingot": 6, "mat_soul_lantern_optic": 4, "mat_ectoplasm_turbine_coil": 4, "mat_blueprint_automaton": 1}),
        _rec("drone_ectoplasm_thruster_pod", {"mat_ectoplasm_turbine_coil": 5, "mat_phylactery_jade_glass": 4, "mat_necro_capacitor_urn": 4, "mat_servo_motor": 3}),
        _rec("drone_bone_rotor_recon", {"mat_soulsteel_bone_ingot": 7, "mat_ectoplasm_turbine_coil": 5, "mat_grave_chain_rivets": 4, "mat_turbine_blade": 4}, "station_furnace"),
        _rec("drone_soul_lantern_laser", {"mat_soul_lantern_optic": 6, "mat_phylactery_jade_glass": 5, "mat_necro_capacitor_urn": 4, "mat_bloodmoon_lens_prism": 3}, "station_altar"),
        _rec("drone_grave_chain_swarmer", {"mat_grave_chain_rivets": 6, "mat_soulsteel_bone_ingot": 8, "mat_ectoplasm_turbine_coil": 5, "mat_nautilus_servo": 3}, "station_altar"),
        _rec("drone_phylactery_shield_interceptor", {"mat_phylactery_jade_glass": 6, "mat_soul_lantern_optic": 6, "mat_necro_capacitor_urn": 6, "mat_aurora_circuit": 3}, "station_altar"),

        # 3. Engineer Railguns (7)
        _rec("railgun_ectoplasm_carbine", {"mat_soulsteel_bone_ingot": 7, "mat_ectoplasm_turbine_coil": 4, "mat_phylactery_jade_glass": 4, "mat_blueprint_rail_cannon": 1}),
        _rec("railgun_grave_chain_riveter", {"mat_grave_chain_rivets": 6, "mat_soulsteel_bone_ingot": 7, "mat_underworld_obsidian_slab": 4, "mat_liquid_nitrogen_canister": 3}),
        _rec("railgun_soul_optic_sniper", {"mat_soul_lantern_optic": 6, "mat_soulsteel_bone_ingot": 8, "mat_phylactery_jade_glass": 4, "mat_deepsea_lens": 3}, "station_furnace"),
        _rec("railgun_hellfurnace_bellows", {"mat_underworld_obsidian_slab": 6, "mat_ectoplasm_turbine_coil": 5, "mat_necro_capacitor_urn": 5, "mat_gothic_organ_pipe": 3}, "station_furnace"),
        _rec("railgun_phylactery_lance", {"mat_phylactery_jade_glass": 6, "mat_necro_capacitor_urn": 6, "mat_soulsteel_bone_ingot": 8, "mat_hv_capacitor": 4}, "station_altar"),
        _rec("railgun_ossuary_gauss_ring", {"mat_soulsteel_bone_ingot": 9, "mat_ectoplasm_turbine_coil": 6, "mat_grave_chain_rivets": 5, "mat_superconductor_ring": 3}, "station_altar"),
        _rec("railgun_malphas_lich_cannon", {"mat_soulsteel_bone_ingot": 12, "mat_phylactery_jade_glass": 6, "mat_soul_lantern_optic": 6, "mat_crimson_optical_shutter": 3}, "station_altar"),

        # 4. Engineer Tesla / Soul-Arc Coils (6)
        _rec("tesla_ectoplasm_spire_coil", {"mat_ectoplasm_turbine_coil": 6, "mat_soulsteel_bone_ingot": 6, "mat_necro_capacitor_urn": 4, "mat_blueprint_tesla_coil": 1}),
        _rec("tesla_phylactery_urn_inductor", {"mat_necro_capacitor_urn": 6, "mat_phylactery_jade_glass": 5, "mat_soulsteel_bone_ingot": 6, "mat_copper_coil": 4}),
        _rec("tesla_necro_capacitor_rack", {"mat_necro_capacitor_urn": 6, "mat_underworld_obsidian_slab": 5, "mat_ectoplasm_turbine_coil": 5, "mat_vampire_ruby_capacitor": 3}, "station_furnace"),
        _rec("tesla_ribcage_arc_twin", {"mat_soulsteel_bone_ingot": 8, "mat_ectoplasm_turbine_coil": 6, "mat_grave_chain_rivets": 5, "mat_arc_coil": 4}, "station_altar"),
        _rec("tesla_soul_mirror_dish", {"mat_soul_lantern_optic": 6, "mat_phylactery_jade_glass": 6, "mat_underworld_obsidian_slab": 5, "mat_voltaic_cell": 4}, "station_altar"),
        _rec("tesla_malphas_lich_arc", {"mat_necro_capacitor_urn": 6, "mat_ectoplasm_turbine_coil": 6, "mat_soulsteel_bone_ingot": 10, "mat_faraday_mesh": 4}, "station_altar"),

        # 5. Engineer Wrenches (6)
        _rec("wrench_soul_optic_spanner", {"mat_soulsteel_bone_ingot": 6, "mat_soul_lantern_optic": 4, "mat_grave_chain_rivets": 4, "mat_brass_gear": 4}),
        _rec("wrench_bone_hex_socket", {"mat_soulsteel_bone_ingot": 7, "mat_grave_chain_rivets": 5, "mat_phylactery_jade_glass": 4, "mat_solder_bar": 4}),
        _rec("wrench_furnace_caliper", {"mat_underworld_obsidian_slab": 5, "mat_soulsteel_bone_ingot": 7, "mat_ectoplasm_turbine_coil": 4, "mat_pressure_gauge": 4}, "station_furnace"),
        _rec("wrench_grave_ratchet_gear", {"mat_grave_chain_rivets": 6, "mat_soulsteel_bone_ingot": 8, "mat_necro_capacitor_urn": 4, "mat_flywheel_disc": 3}, "station_altar"),
        _rec("wrench_ossuary_pipe_wrench", {"mat_soulsteel_bone_ingot": 9, "mat_underworld_obsidian_slab": 5, "mat_grave_chain_rivets": 5, "mat_copper_piping": 4}, "station_altar"),
        _rec("wrench_malphas_phylactery_calibrator", {"mat_phylactery_jade_glass": 6, "mat_soul_lantern_optic": 6, "mat_necro_capacitor_urn": 5, "mat_mag_core": 3}, "station_altar"),

        # 6. Engineer Mines (6)
        _rec("mine_ectoplasm_tripod_pod", {"mat_soulsteel_bone_ingot": 6, "mat_ectoplasm_turbine_coil": 4, "mat_necro_capacitor_urn": 4, "mat_steam_valve": 4}),
        _rec("mine_phylactery_spike_buoy", {"mat_phylactery_jade_glass": 5, "mat_soulsteel_bone_ingot": 7, "mat_grave_chain_rivets": 4, "mat_crimson_pneumatic_valve": 3}),
        _rec("mine_grave_saw_disc", {"mat_grave_chain_rivets": 6, "mat_soulsteel_bone_ingot": 7, "mat_ectoplasm_turbine_coil": 4, "mat_coolant_valve": 3}, "station_furnace"),
        _rec("mine_soul_furnace_canister", {"mat_necro_capacitor_urn": 6, "mat_underworld_obsidian_slab": 5, "mat_ectoplasm_turbine_coil": 5, "mat_steam_core": 3}, "station_altar"),
        _rec("mine_runic_ossuary_cube", {"mat_underworld_obsidian_slab": 6, "mat_phylactery_jade_glass": 5, "mat_grave_chain_rivets": 5, "mat_neon_tube": 3}, "station_altar"),
        _rec("mine_malphas_soul_core", {"mat_soulsteel_bone_ingot": 10, "mat_phylactery_jade_glass": 6, "mat_necro_capacitor_urn": 6, "mat_polar_stabilizer": 3}, "station_altar"),

        # 7. Engineer Drills & Pickaxes (4)
        _rec("drill_ectoplasm_auger", {"mat_soulsteel_bone_ingot": 7, "mat_ectoplasm_turbine_coil": 5, "mat_grave_chain_rivets": 4, "mat_boiler_plate": 4}),
        _rec("pickaxe_soulsteel_bone_breaker", {"mat_soulsteel_bone_ingot": 8, "mat_underworld_obsidian_slab": 5, "mat_phylactery_jade_glass": 4, "mat_abyssal_ingot": 4}),
        _rec("drill_grave_twin_bore", {"mat_ectoplasm_turbine_coil": 6, "mat_grave_chain_rivets": 6, "mat_soulsteel_bone_ingot": 9, "mat_hydro_piston": 3}, "station_furnace"),
        _rec("drill_malphas_phylactery_cutter", {"mat_phylactery_jade_glass": 6, "mat_soul_lantern_optic": 6, "mat_necro_capacitor_urn": 6, "mat_neon_filament": 4}, "station_altar"),

        # 8. Melee Wave (4)
        _rec("sword_soulsteel_reaver_saber", {"mat_soulsteel_bone_ingot": 7, "mat_phylactery_jade_glass": 4, "mat_wraith_shroud_cloth": 4, "mat_silver_stake_alloy": 4}),
        _rec("sword_bone_edge_claymore", {"mat_soulsteel_bone_ingot": 9, "mat_grave_chain_rivets": 5, "mat_underworld_obsidian_slab": 4, "mat_bulkhead_rib_frame": 3}, "station_furnace"),
        _rec("halberd_underworld_grave_glaive", {"mat_soulsteel_bone_ingot": 9, "mat_underworld_obsidian_slab": 5, "mat_grave_chain_rivets": 5, "mat_glacial_bulkhead": 3}, "station_altar"),
        _rec("sword_malphas_sovereign_greatsword", {"mat_soulsteel_bone_ingot": 11, "mat_necro_capacitor_urn": 6, "mat_phylactery_jade_glass": 5, "mat_tesla_ingot": 4}, "station_altar"),

        # 9. Ranger (4)
        _rec("bow_bone_compound_longbow", {"mat_soulsteel_bone_ingot": 6, "mat_ectoplasm_turbine_coil": 5, "mat_wraith_shroud_cloth": 4, "mat_aurora_fiber": 4}),
        _rec("crossbow_grave_chain_arbalest", {"mat_grave_chain_rivets": 6, "mat_soulsteel_bone_ingot": 7, "mat_underworld_obsidian_slab": 4, "mat_clockwork_spring": 4}, "station_workbench"),
        _rec("rifle_ectoplasm_sniper", {"mat_soul_lantern_optic": 6, "mat_phylactery_jade_glass": 5, "mat_soulsteel_bone_ingot": 8, "mat_horizon_glass_optic": 3}, "station_altar"),
        _rec("repeater_soul_furnace_carbine", {"mat_necro_capacitor_urn": 6, "mat_ectoplasm_turbine_coil": 6, "mat_soulsteel_bone_ingot": 9, "mat_aether_boiler_drum": 3}, "station_altar"),

        # 10. Mage (3)
        _rec("tablet_chained_obsidian_rune", {"mat_underworld_obsidian_slab": 7, "mat_grave_chain_rivets": 5, "mat_phylactery_jade_glass": 4, "mat_crimson_stained_glass": 3}),
        _rec("staff_bone_phylactery_crozier", {"mat_soulsteel_bone_ingot": 6, "mat_phylactery_jade_glass": 5, "mat_soul_lantern_optic": 5, "mat_aether_capacitor": 3}, "station_furnace"),
        _rec("staff_malphas_necropolis_scepter", {"mat_underworld_obsidian_slab": 6, "mat_necro_capacitor_urn": 6, "mat_phylactery_jade_glass": 6, "mat_blueprint_nocturne_altar": 1}, "station_altar"),

        # 11. Summoner (3)
        _rec("whip_grave_chain_soul_lash", {"mat_grave_chain_rivets": 6, "mat_wraith_shroud_cloth": 5, "mat_phylactery_jade_glass": 4, "mat_silver_wire_spool": 4}, "station_furnace"),
        _rec("whip_bone_spine_twin_chain", {"mat_soulsteel_bone_ingot": 7, "mat_grave_chain_rivets": 6, "mat_wraith_shroud_cloth": 5, "mat_thunder_copper_cable": 4}, "station_altar"),
        _rec("staff_wraith_moth_swarm", {"mat_wraith_shroud_cloth": 6, "mat_soulsteel_bone_ingot": 8, "mat_necro_capacitor_urn": 5, "item_lens": 6}, "station_altar"),

        # 12. Rogue / Assassin (3)
        _rec("dagger_spectral_fang_stiletto", {"mat_soulsteel_bone_ingot": 6, "mat_phylactery_jade_glass": 5, "mat_wraith_shroud_cloth": 4, "mat_vacuum_diode": 4}),
        _rec("chakram_bone_saw_disc", {"mat_soulsteel_bone_ingot": 7, "mat_underworld_obsidian_slab": 5, "mat_grave_chain_rivets": 5, "mat_storm_rivet_plate": 3}, "station_furnace"),
        _rec("dagger_wraith_claw_katar", {"mat_soulsteel_bone_ingot": 8, "mat_wraith_shroud_cloth": 5, "mat_ectoplasm_turbine_coil": 5, "mat_tempest_transformer_cell": 3}, "station_altar"),

        # 13. Paladin (3)
        _rec("hammer_underworld_censer_maul", {"mat_underworld_obsidian_slab": 7, "mat_necro_capacitor_urn": 5, "mat_grave_chain_rivets": 5, "mat_vampire_coil_inductor": 3}),
        _rec("lance_underworld_soul_pike", {"mat_soulsteel_bone_ingot": 9, "mat_phylactery_jade_glass": 5, "mat_soul_lantern_optic": 5, "mat_lightning_arrestor_rod": 3}, "station_furnace"),
        _rec("hammer_raven_beak_warhammer", {"mat_soulsteel_bone_ingot": 10, "mat_underworld_obsidian_slab": 6, "mat_grave_chain_rivets": 6, "mat_pressure_hull_plate": 4}, "station_altar"),

        # 14. Bard (2)
        _rec("lute_bone_xylophone_marimba", {"mat_soulsteel_bone_ingot": 6, "mat_underworld_obsidian_slab": 5, "mat_ectoplasm_turbine_coil": 5, "mat_acoustic_brass_reed": 4}, "station_furnace"),
        _rec("harp_spectral_cello_dirge", {"mat_soulsteel_bone_ingot": 7, "mat_wraith_shroud_cloth": 5, "mat_phylactery_jade_glass": 5, "mat_nocturne_acoustic_reed": 4}, "station_altar"),

        # 15. Alchemist (2)
        _rec("flask_ectoplasm_pressure_vial", {"mat_phylactery_jade_glass": 6, "mat_necro_capacitor_urn": 5, "mat_ectoplasm_turbine_coil": 4, "mat_alchemical_valve": 4}, "station_furnace"),
        _rec("bomb_bone_ash_mortar_shell", {"mat_underworld_obsidian_slab": 6, "mat_grave_chain_rivets": 5, "mat_necro_capacitor_urn": 5, "mat_electrolyte_salt": 4}, "station_altar"),

        # 16. Reaper (2)
        _rec("scythe_phylactery_lich_reaver", {"mat_soulsteel_bone_ingot": 9, "mat_wraith_shroud_cloth": 5, "mat_phylactery_jade_glass": 5, "mat_dynamo_magnet": 3}, "station_furnace"),
        _rec("scythe_malphas_twin_sovereign", {"mat_soulsteel_bone_ingot": 10, "mat_necro_capacitor_urn": 6, "mat_soul_lantern_optic": 5, "mat_tesla_transformer": 3}, "station_altar"),

        # 17. Chronomancer (2)
        _rec("orb_soul_vortex_chronos", {"mat_phylactery_jade_glass": 6, "mat_soul_lantern_optic": 5, "mat_ectoplasm_turbine_coil": 5, "mat_prism_lens": 4}, "station_furnace"),
        _rec("orb_underworld_eclipse_sphere", {"mat_underworld_obsidian_slab": 6, "mat_necro_capacitor_urn": 6, "mat_phylactery_jade_glass": 5, "mat_boreal_prism_core": 3}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Tử Linh Động Cơ Hồn & Địa Ngục U Minh",
        "boss_ids": ["boss_s22_necro_lich_malphas"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
