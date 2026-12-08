"""Batch 12 — Part A: Kỹ Sư Thánh Đường Quang Khiên & Thánh Kỵ Sĩ — Weapons & Tools (70 Items + 70 Recipes).

Tier 10 Hardmode | Theme: Radiant Cathedral Photonic-Shield Engineering, Templar Ivory-Gold &
Sapphire-Crystal Aegis Machinery, Stained-Glass Sun-Prism Cannons, Seraphic Halo-Turbines.

Breakdown (EXACTLY 70 unique items + 70 unique crafting recipes, 70/70 bespoke 3D sculptors):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Aegis Barrier Gatling, Cathedral Sun-Prism Tower, Seraph Halo Mortar,
                             Templar Shield-Wall Flak, Stained-Glass Arc Spire, Radiant Marble Rail-Pylon,
                             Luxion Inquisitor Judgement Cannon | dmg 112..142)
      * engineer_drone   x6 (Seraphic Halo Recon, Aegis Shield-Projector Pod, Cathedral Cherub-Mech,
                             Solar-Lens Laser Interceptor, Templar Cross-Rotor Swarmer,
                             Radiant Ark Sentinel | dmg 108..136)
      * engineer_railgun x7 (Aegis Prism Carbine, Templar Rivet Driver, Solar Cathedral Sniper,
                             Organ-Pipe Photonic Cannon, Seraphic Twin-Coil Lance,
                             Stained-Glass Gauss Ring, Luxion Judgement Railcannon | 334.0..462.0 DPS <= 470)
      * engineer_tesla   x6 (Sun-Prism Spire Coil, Trinity Lantern Inductor, Aegis Capacitor Rack,
                             Seraph Twin Pylon, Rose-Window Mirror Dish, Luxion Halo Arc | 331.4..462.5 DPS <= 470)
      * engineer_wrench  x6 (Aegis Prism Spanner, Templar Cross Socket, Cathedral Caliper Gauge,
                             Seraph Ratchet Wheel, Sanctuary Pipe Clamp, Luxion Halo Calibrator | 334.4..463.0 DPS <= 470)
      * engineer_mine    x6 (Aegis Tripod Beacon, Prism Octahedron Buoy, Seraph Halo Disc,
                             Sun Capacitor Cylinder, Templar Reliquary Cube,
                             Luxion Judgement Core | 331.9..459.2 DPS <= 470, min_band_emi >= 45)
      * pickaxe          x4 (Mining power 405, 418, 432, 445 | combat dmg 59..69, 295.0..345.0 DPS < Melee min 371.0!)
  - 28 Radiant Cathedral & Templar Multi-Class Weapons (All 10 other classes | 340.7..463.9 DPS <= 470):
      * melee_wave x4 (371.0..461.1 DPS >= 365) | ranger x4 | mage x3 (Inquisitor Solar Stele — NO open book! + 2 staves)
      * summoner (2x golden light-chain whips + 1x seraphic dove-automaton staff) x3 | rogue x3
      * paladin x3 (Flagship! Twin-Winged Crusade Greathammer vs Star-Flanged Morning-Mace + Seraphic Jousting Lance — NO gavel!)
      * bard x2 (Cathedral Harpsichord Lute & Gilded Brass Herald Trumpet — NO hanging bell!) | alchemist x2
      * reaper x2 (Inquisitor Golden-Crescent Judgement Scythes) | chronomancer x2 (Halo-Armillary & Cathedral-Rose Orbs!)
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

# High-contrast Radiant Cathedral & Photonic-Shield Selective HDR Emissives: (peak_rgb, mid_glow_rgb)
# STRICT ALBEDO-EMISSIVE HUE MATCH: every M3 palette MUST match its exact emissive & glow hue!
# NEVER place M3 on silk banners, feathers, wings, ivory marble, parchment, or wood — strictly photonic cores,
# stained-glass sun-prisms, sapphire Aegis lenses, halo-energy arcs, holy-oil plasma & radiant crystals!
EMI_SERAPH_GOLD = ((255, 252, 206), (255, 208, 56))          # matches M3="gold_core"
EMI_AEGIS_SAPPHIRE = ((222, 252, 255), (60, 222, 255))       # matches M3="cyan_core"
EMI_SUN_PRISM_AMBER = ((255, 242, 198), (255, 146, 40))      # matches M3="flame_core"
EMI_ROSE_RUBY = ((255, 224, 228), (255, 62, 82))             # matches M3="crimson_core"
EMI_CATHEDRAL_AMETHYST = ((244, 224, 255), (176, 92, 255))   # matches M3="void_core"
EMI_STAINED_EMERALD = ((226, 255, 204), (96, 242, 122))      # matches M3="lime_core"
EMI_ROSE_MAGENTA = ((255, 226, 248), (248, 92, 192))         # matches M3="magenta_core"

# Canonical core-material -> emissive-pair map (guarantees 100% albedo-emissive harmony)
CORE_EMI_MAP: dict[str, tuple[tuple[int, int, int], tuple[int, int, int]]] = {
    "gold_core": EMI_SERAPH_GOLD,
    "cyan_core": EMI_AEGIS_SAPPHIRE,
    "flame_core": EMI_SUN_PRISM_AMBER,
    "crimson_core": EMI_ROSE_RUBY,
    "void_core": EMI_CATHEDRAL_AMETHYST,
    "lime_core": EMI_STAINED_EMERALD,
    "magenta_core": EMI_ROSE_MAGENTA,
}

# Canonical core-material -> matching HUD/VFX glow RGB
CORE_GLOW_MAP: dict[str, list[float]] = {
    "gold_core": [1.0, 0.85, 0.26],
    "cyan_core": [0.25, 0.88, 1.0],
    "flame_core": [1.0, 0.58, 0.18],
    "crimson_core": [1.0, 0.28, 0.36],
    "void_core": [0.72, 0.38, 1.0],
    "lime_core": [0.38, 0.96, 0.48],
    "magenta_core": [0.98, 0.40, 0.78],
}


# ==============================================================================
# BESPOKE 3D RADIANT CATHEDRAL & PHOTONIC-SHIELD SCULPT BUILDERS (70/70 UNIQUE!)
# ==============================================================================

# --- 1. ENGINEER TURRET SCULPTORS (ALL 7 BESPOKE) ---

def _build_aegis_barrier_gatling_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aegis Barrier Gatling Turret: gilded marble tripod, front photonic shield bars, dorsal halo fin & quad ivory-gold gatling barrels."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.4, 1.8, math.sin(la) * 7.6), (-1.8, 9.2, 0.0), 1.65, 1.95, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-2.0, 14.2, 0.0), (9.6, 8.0, 8.6), 1.25, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Ventral glowing Aegis sapphire field capacitor cylinder (visible from FRT, SIDE & LOW!)
    sc.sculpt_capsule((-2.0, 9.8, -4.4), (-2.0, 9.8, 4.4), 2.75, 2.75, M3, 3, flat_caps=True)
    # Flank Templar gold shield medallions with glowing sapphire lenses
    for sz in (-4.6, 4.6):
        sc.add_ring_torus((-2.0, 14.4, sz), 2.6, 0.75, M2, 4, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((-2.0, 14.4, sz), (1.95, 1.95, 1.35), M3, 5)
    # Dorsal radiant halo ring & cathedral targeting crest (shines from TOP!)
    sc.add_ring_torus((-2.8, 22.0, 0.0), 4.4, 1.05, M2, 6, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((-2.8, 22.0, 0.0), (2.9, 3.0, 2.9), M3, 7, n_sides=8)
    # Quad rotary Templar gatling barrels (+X) clamped by golden halo collar & glowing sapphire muzzles
    for by, bz in [(-2.0, -2.0), (-2.0, 2.0), (2.0, -2.0), (2.0, 2.0)]:
        sc.sculpt_capsule((1.8, 14.8 + by, bz), (11.4, 15.6 + by, bz), 1.15, 1.15, M2, 8, flat_caps=True)
        sc.add_faceted_gem((12.0, 15.7 + by, bz), (1.45, 1.45, 1.45), M3, 9, n_sides=6)
    sc.add_ring_torus((7.4, 15.3, 0.0), 4.0, 1.1, M1, 10, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((-7.0, 14.2, 0.0), (2.5, 2.8, 2.8), M3, 11, n_sides=6)


def _build_cathedral_sun_prism_tower_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Sun-Prism Beam Tower: stepped marble dais, vertical gilded lantern prism cage cradling blazing sun-crystal & twin focusing arms."""
    sc.add_beveled_box((-1.4, 4.0, 0.0), (14.4, 4.8, 12.6), 1.1, M1, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.76)
    sc.add_ring_torus((-1.4, 7.0, 0.0), 5.8, 1.25, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((-2.4, 12.2, 0.0), (8.8, 7.6, 8.4), 1.2, M4, 3, relief=RELIEF_FLUTED_ARMOR)
    # Dorsal 4-ribbed cathedral belfry prism cage cradling a blazing solar octahedron!
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((-2.8 + math.cos(sa) * 3.5, 15.8, math.sin(sa) * 3.5), (-2.8 + math.cos(sa) * 2.2, 25.0, math.sin(sa) * 2.2), 0.95, 0.85, M2, 4)
    sc.add_ring_torus((-2.8, 24.8, 0.0), 2.8, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((-2.8, 20.4, 0.0), (3.5, 4.4, 3.5), M3, 6, n_sides=8)
    for sz in (-4.6, 4.6):
        sc.sculpt_ellipsoid((-2.4, 12.2, sz), (2.4, 2.4, 1.5), M3, 7)
    sc.add_faceted_gem((-7.0, 12.4, 0.0), (2.5, 2.8, 2.8), M3, 8, n_sides=6)
    # Forward tilted sun-prism collimator ring (+X/+Y) with twin gilded emitter arms & central prism lens
    rm = rot_y(90.0) @ rot_x(-18.0)
    sc.add_ring_torus((4.2, 15.4, 0.0), 5.2, 1.15, M2, 9, rot_mat=rm, n_seg=18, n_sides=8)
    for sz in (-3.4, 3.4):
        sc.sculpt_capsule((0.4, 13.8, sz), (9.2, 17.0, sz * 0.72), 1.2, 0.95, M2, 10)
    sc.add_crystal_prism((1.4, 14.4, 0.0), (0.95, 0.31, 0.0), 12.4, 3.4, M3, 11, n_sides=6, tip_frac=0.34)


def _build_seraph_halo_mortar_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraph Halo Mortar Sentry: marble-gold fortress plinth, twin rear photonic pressure vessels, wing struts & upturned radiant mortar bell."""
    sc.add_beveled_box((-1.4, 4.2, 0.0), (14.6, 5.0, 12.6), 1.1, M1, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.78)
    sc.add_beveled_box((-2.2, 10.6, 0.0), (9.4, 7.6, 8.8), 1.25, M4, 2, relief=RELIEF_FLUTED_ARMOR)
    # Rear twin upright ivory-and-gold photonic pressure canisters with glowing amber rings
    for sz in (-2.8, 2.8):
        sc.sculpt_capsule((-6.6, 8.4, sz), (-6.6, 21.4, sz), 2.15, 1.95, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((-6.6, 14.8, sz), 2.6, 1.0, M3, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((-6.6, 22.6, sz), (1.9, 1.85, 1.9), M3, 5, n_sides=6)
    # Twin flanking gilded recoil pistons + sapphire/amber inspection lenses
    for sz in (-4.8, 4.8):
        sc.sculpt_capsule((-1.2, 10.4, sz), (5.8, 16.6, sz), 1.5, 1.25, M2, 6)
        sc.sculpt_ellipsoid((-2.2, 10.6, sz), (2.2, 2.2, 1.5), M3, 7)
    # Wide upturned gilded mortar muzzle (+X/+Y) cradling a blazing solar mortar orb!
    sc.sculpt_capsule((-0.2, 13.4, 0.0), (9.2, 22.0, 0.0), 3.3, 4.85, M2, 8, flat_caps=True)
    sc.add_ring_torus((8.6, 21.4, 0.0), 5.0, 1.2, M1, 9, rot_mat=rot_y(90.0) @ rot_x(-42.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((10.2, 23.2, 0.0), (3.9, 3.9, 3.9), M3, 10, n_sides=8)
    sc.sculpt_ellipsoid((-1.4, 4.4, 0.0), (3.4, 1.9, 3.4), M3, 11)


def _build_templar_shield_flak_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Templar Shield-Wall Flak Battery: toothed bronze gear base, curved ivory Templar blast shield, dorsal optic & twin upturned flak guns."""
    sc.add_beveled_box((-1.6, 4.2, 0.0), (14.4, 4.8, 12.6), 1.0, M4, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.78)
    sc.add_ring_torus((-1.6, 7.2, 0.0), 6.2, 1.35, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((-2.2, 12.4, 0.0), (9.4, 8.2, 8.8), 1.25, M4, 3, relief=RELIEF_FLUTED_ARMOR)
    # Tall curved forward ivory-marble Templar tower-shield plate (STRICTLY non-emissive M1!) + embossed golden cross bars
    sc.add_beveled_box((2.4, 14.8, 0.0), (2.4, 11.0, 11.2), 0.65, M1, 4, rot_mat=rot_z(-14.0), relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((3.6, 15.0, 0.0), (1.0, 9.2, 2.2), 0.25, M2, 5, rot_mat=rot_z(-14.0))
    sc.add_beveled_box((3.6, 15.6, 0.0), (1.0, 2.2, 8.8), 0.25, M2, 6, rot_mat=rot_z(-14.0))
    # Side glowing rose-ruby pressure cores + dorsal optical rangefinder
    for sz in (-4.8, 4.8):
        sc.sculpt_ellipsoid((-2.2, 12.4, sz), (2.5, 2.5, 1.6), M3, 7)
    sc.sculpt_capsule((-5.8, 18.8, 0.0), (1.4, 22.8, 0.0), 1.55, 2.1, M2, 8, flat_caps=True)
    sc.add_faceted_gem((2.0, 23.2, 0.0), (2.5, 2.5, 2.5), M3, 9, n_sides=8)
    # Twin upturned gilded flak barrels (+X/+Y) with blazing ruby photonic muzzles
    for bz in (-2.5, 2.5):
        sc.sculpt_capsule((1.8, 14.2, bz), (11.6, 20.8, bz), 1.8, 2.0, M2, 10, flat_caps=True)
        sc.add_ring_torus((7.8, 18.2, bz), 2.35, 0.7, M1, 11, rot_mat=rot_y(90.0) @ rot_x(-33.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((12.2, 21.2, bz), (2.0, 2.0, 2.0), M3, 12)
    sc.add_faceted_gem((-7.2, 12.6, 0.0), (2.6, 3.0, 3.0), M3, 13, n_sides=6)


def _build_stained_glass_arc_spire_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stained-Glass Arc Spire: octagonal marble plinth, 4 gothic arch flying buttresses, 3 rose-gold rings & amethyst stained-glass spire."""
    sc.add_beveled_box((0.0, 4.2, 0.0), (14.4, 4.8, 12.6), 1.1, M1, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.76)
    sc.add_ring_torus((0.0, 9.8, 0.0), 6.2, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)
    # 4 sweeping gothic cathedral flying buttress ribs (strictly non-emissive M1!)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((math.cos(sa) * 5.8, 5.8, math.sin(sa) * 5.8), (math.cos(sa) * 2.5, 17.8, math.sin(sa) * 2.5), 1.35, 1.1, M4, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 6.2, 0.0), (0.0, 25.4, 0.0), 2.45, 1.3, M1, 4)
    for ri in range(3):
        sc.add_ring_torus((0.0, 14.0 + ri * 3.7, 0.0), 5.4 - ri * 0.9, 1.0, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 10.0, 0.0), (3.6, 3.8, 3.6), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (4.1, 4.3, 4.1), M3, 7, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 17.2, 0.0), (sx * 7.8, 22.8, 0.0), 1.05, 0.85, M2, 8)
        sc.add_crystal_prism((sx * 7.4, 22.2, 0.0), (sx * 0.45, 0.89, 0.0), 4.2, 1.65, M3, 9, n_sides=4)


def _build_radiant_marble_rail_pylon_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Radiant Marble Rail-Pylon: 4-legged gilded anchor frame, twin rotary sapphire capacitor drums & slotted accelerator rail with energy lance."""
    for li in range(4):
        la = li * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((math.cos(la) * 8.4, 1.8, math.sin(la) * 7.6), (-1.4, 8.6, 0.0), 1.6, 1.85, M2, 1)
    sc.add_beveled_box((-2.2, 13.6, 0.0), (9.8, 7.6, 8.2), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Twin large lateral gilded capacitor wheel drums (+/-Z) glowing sapphire at hubs
    for sz in (-5.2, 5.2):
        sc.add_ring_torus((-2.2, 13.8, sz), 3.6, 1.25, M2, 3, n_seg=16, n_sides=6)
        sc.add_faceted_gem((-2.2, 13.8, sz), (2.35, 2.35, 2.0), M3, 4, n_sides=6)
    # Slotted marble-and-gold photonic acceleration rail (+X) launching blazing sapphire lance
    sc.add_beveled_box((4.4, 16.0, 0.0), (11.6, 3.6, 4.4), 0.7, M4, 5, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((0.2, 18.2, 0.0), (11.2, 20.6, 0.0), 1.6, 1.4, M3, 6)
    sc.add_crystal_prism((9.2, 20.2, 0.0), (0.98, 0.21, 0.0), 6.2, 2.7, M3, 7, n_sides=4)
    for sz in (-1.0, 1.0):
        sc.sculpt_capsule((10.4, 20.4, sz * 1.4), (6.2, 19.8, sz * 4.4), 1.15, 0.75, M2, 8)
    sc.add_faceted_gem((-7.6, 14.0, 0.0), (2.6, 3.2, 3.2), M3, 9, n_sides=8)
    sc.sculpt_ellipsoid((-1.4, 8.8, 0.0), (3.0, 2.2, 3.0), M3, 10)


def _build_luxion_judgement_cannon_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Luxion Inquisitor Judgement Cannon: stepped cathedral marble dais, sweeping non-emissive ivory seraph wings, halo reactor & colossal barrel."""
    sc.add_beveled_box((-1.4, 4.4, 0.0), (15.2, 5.4, 13.4), 1.1, M1, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.74)
    sc.add_beveled_box((-2.0, 11.2, 0.0), (10.4, 8.0, 9.4), 1.25, M4, 2, relief=RELIEF_FLUTED_ARMOR, top_scale=0.84)
    # Sweeping sculpted ivory-gold seraphic wing-buttresses flaring off both flanks (+/-Z, STRICTLY non-emissive M1/M2!)
    for sz in (-1.0, 1.0):
        wpts = [(-2.6, 13.4, sz * 4.4), (-5.2, 20.6, sz * 8.6), (-3.0, 26.8, sz * 6.0)]
        sc.add_spline_tube(wpts, [2.5, 2.2, 1.0], [1.7, 1.45, 0.72], M1, 3, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        sc.add_ring_torus((-2.0, 11.2, sz * 4.8), 2.3, 0.65, M2, 4, n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((-2.0, 11.2, sz * 4.8), (1.75, 1.75, 1.35), M3, 5)
    # Twin intersecting gilded seraphic halo rings cradling blazing solar-gold judgement reactor
    sc.add_ring_torus((-2.4, 22.0, 0.0), 5.0, 1.15, M2, 6, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-2.4, 22.0, 0.0), 5.0, 0.95, M1, 7, rot_mat=rot_x(45.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((-2.4, 22.0, 0.0), (3.9, 4.0, 3.9), M3, 8, n_sides=8)
    # Grand Luxion Judgement photonic barrel (+X) with dual golden containment collars & solar-prism core
    sc.sculpt_capsule((1.8, 13.0, 0.0), (11.0, 14.2, 0.0), 2.95, 2.45, M4, 9, flat_caps=True)
    for rx in (5.0, 8.6):
        sc.add_ring_torus((rx, 13.4 + (rx - 5.0) * 0.12, 0.0), 3.55, 0.95, M2, 10, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((10.0, 14.0, 0.0), (1.0, 0.11, 0.0), 5.8, 2.65, M3, 11, n_sides=6)


# --- 2. ENGINEER DRONE SCULPTORS (ALL 6 BESPOKE MECHANICAL HALO-ROTORS / PROJECTORS / LENSES!) ---

def _build_seraphic_halo_recon_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraphic Halo Recon Drone: ivory-gold sphere hull inside tilted mechanical gyro-halo, coaxial rotor blades, sapphire optic & jaw blaster."""
    sc.sculpt_ellipsoid((0.0, 15.0, 0.0), (5.8, 5.6, 6.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Mechanical tilted gilded gyro-halo stabilizer ring
    sc.add_ring_torus((0.0, 15.4, 0.0), 7.6, 1.05, M2, 2, rot_mat=rot_x(78.0) @ rot_z(14.0), n_seg=20, n_sides=6)
    # Ventral gimbaled mechanical blaster cannon (+Z)
    sc.add_beveled_box((0.0, 10.6, 2.0), (6.4, 3.2, 4.8), 0.7, M4, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 10.2, 3.6), (0.0, 10.0, 9.0), 1.55, 1.35, M2, 4, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.0, 9.6), (1.75, 1.75, 1.6), M3, 5)
    # Forward brass-rimmed sapphire optical camera lens (+Z)
    sc.add_ring_torus((0.0, 15.4, 5.4), 3.4, 0.95, M2, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 15.4, 5.8), (2.7, 2.7, 2.0), M3, 7, n_sides=8)
    # Dorsal mast & spinning crossed twin coaxial metal rotor blades (clearly mechanical!)
    sc.sculpt_capsule((0.0, 20.2, 0.0), (0.0, 24.2, 0.0), 1.4, 1.15, M4, 8)
    sc.add_beveled_box((0.0, 23.8, 0.0), (17.2, 1.25, 2.2), 0.3, M2, 9, rot_mat=rot_y(24.0))
    sc.add_beveled_box((0.0, 23.8, 0.0), (2.2, 1.25, 17.2), 0.3, M4, 10, rot_mat=rot_y(24.0))
    sc.add_faceted_gem((0.0, 25.2, 0.0), (2.5, 2.0, 2.5), M3, 11, n_sides=6)
    # Rear plasma thruster nozzle & side sensor pods (+/-X)
    sc.add_ring_torus((0.0, 14.8, -5.8), 3.2, 1.0, M2, 12, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.8, -6.4), (2.5, 2.5, 2.0), M3, 13)
    for sx in (-6.2, 6.2):
        sc.sculpt_ellipsoid((sx, 14.6, 0.0), (1.8, 2.1, 2.1), M2, 14)
        sc.sculpt_ellipsoid((sx * 1.12, 14.6, 0.0), (1.3, 1.45, 1.45), M3, 15)


def _build_aegis_shield_pod_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aegis Shield-Projector Pod: pressurized ivory-cobalt pod, giant forward sapphire Aegis emitter dish & twin gimbaled jet-thrusters."""
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (6.4, 6.2, 6.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Oversized gilded Aegis shield-projector dish (+Z) with faceted sapphire emitter crystal
    sc.add_ring_torus((0.0, 14.8, 5.4), 5.2, 1.35, M2, 2, n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 14.8, 5.6), (4.1, 4.1, 2.8), M3, 3, n_sides=8)
    # Rear exhaust jet nozzle (-Z) + dorsal & ventral capacitor cores (vivid from TOP & LOW!)
    sc.add_ring_torus((0.0, 14.8, -5.8), 3.3, 1.0, M4, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.8, -6.2), (2.6, 2.6, 2.0), M3, 5)
    sc.add_faceted_gem((0.0, 21.4, 0.0), (3.1, 2.6, 3.1), M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 8.2, 0.0), (3.1, 2.4, 3.1), M3, 7, n_sides=6)
    # Twin articulated side gilded thruster pods (+/-X) with glowing forward & aft plasma nozzles
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.8, 14.8, 0.0), (sx * 9.8, 15.6, 0.0), 1.4, 1.2, M2, 8)
        sc.sculpt_capsule((sx * 10.2, 15.6, -3.6), (sx * 10.2, 15.6, 3.8), 2.35, 1.95, M4, 9, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 10.2, 15.6, 4.2), (1.8, 1.8, 1.5), M3, 10)
        sc.sculpt_ellipsoid((sx * 10.2, 15.6, -4.0), (1.9, 1.9, 1.5), M3, 11)


def _build_cathedral_cherub_mech_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Cherub-Mech Drone: hexagonal ivory-gold automaton core, 4 radial gilded ducted halo-fans, visor optic & twin underslung lasers."""
    sc.add_beveled_box((0.0, 14.6, 0.0), (10.4, 7.6, 10.4), 2.0, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.6, 0.0), 6.2, 1.2, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing solar-gold optical rangefinder visor (+Z) & rear telemetry beacon (-Z)
    sc.add_faceted_gem((0.0, 15.0, 5.6), (3.5, 3.5, 2.2), M3, 3, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 15.0, -5.6), (2.6, 2.6, 1.8), M3, 4)
    # 4 radial articulated mechanical gilded ducted halo-rotor fans
    for ri in range(4):
        ra = ri * math.tau / 4.0 + math.pi / 4.0
        rx, rz = math.cos(ra) * 10.2, math.sin(ra) * 10.2
        sc.sculpt_capsule((0.0, 16.0, 0.0), (rx, 17.8, rz), 1.25, 1.05, M2, 5)
        sc.add_ring_torus((rx, 18.6, rz), 2.9, 0.9, M4, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((rx, 18.6, rz), (1.75, 1.5, 1.75), M3, 7)
    # Dorsal cathedral spire antenna & twin underslung gilded mini-lasers
    sc.sculpt_capsule((0.0, 18.6, 0.0), (0.0, 25.4, 0.0), 1.4, 0.9, M2, 8)
    sc.add_crystal_prism((0.0, 24.4, 0.0), (0.0, 1.0, 0.0), 4.8, 1.9, M3, 9, n_sides=4)
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 9.6, -1.6), (sx, 9.2, 5.4), 1.5, 1.2, M4, 10, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 9.2, 6.0), (1.6, 1.6, 1.5), M3, 11)


def _build_solar_lens_interceptor_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Solar-Lens Laser Interceptor Drone: domed brass-ivory saucer, stepped forward solar-lens telescope barrel, polar domes & twin rear jets."""
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (8.6, 4.8, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 0.0), 9.4, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    # Forward stepped brass solar-lens telescope laser cannon (+Z)
    sc.sculpt_capsule((0.0, 14.6, 4.4), (0.0, 14.6, 10.6), 3.1, 3.8, M2, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 14.6, 10.4), 3.9, 0.95, M4, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 14.6, 10.8), (3.3, 3.3, 2.2), M3, 5, n_sides=8)
    # Top & bottom blazing amber solar-lens condenser domes (vivid from TOP & LOW!)
    sc.add_faceted_gem((0.0, 20.0, 0.0), (4.2, 3.2, 4.2), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 9.8, 0.0), (3.8, 2.6, 3.8), M3, 7, n_sides=8)
    # Twin rear sapphire-steel ion mini-thrusters (-Z)
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 14.2, -4.4), (sx, 14.2, -9.8), 2.1, 1.7, M4, 8, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 14.2, -10.2), (1.85, 1.85, 1.6), M3, 9)


def _build_templar_cross_swarmer_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Templar Cross-Rotor Swarmer Drone: swept forward-angled ivory-gold cross fuselage, ruby sensor cockpit, under-wing guns & twin rear jets."""
    sc.sculpt_capsule((0.0, 14.6, -7.8), (0.0, 14.6, 7.6), 2.8, 3.4, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 17.8, 1.6), (2.7, 2.4, 4.0), M3, 2, n_sides=6)
    sc.add_crystal_prism((0.0, 14.4, 6.8), (0.0, 0.0, 1.0), 4.6, 1.85, M3, 3, n_sides=4)
    sc.add_faceted_gem((0.0, 11.4, 0.8), (2.8, 2.2, 3.4), M3, 4, n_sides=6)
    # Swept forward-angled gilded armored delta wings (strictly non-emissive M2!) + under-wing blasters + rear thrusters
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.6, 15.2, 1.2), (sx * 8.6, 17.4, -1.6), (sx * 12.6, 15.0, -4.4)]
        sc.add_spline_tube(wpts, [2.8, 2.4, 1.15], [1.45, 1.25, 0.65], M2, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 6.4, 12.4, -4.4), (sx * 6.4, 12.2, 5.0), 1.65, 1.35, M4, 6, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 6.4, 12.2, 5.6), (1.75, 1.75, 1.5), M3, 7)
        sc.sculpt_ellipsoid((sx * 6.4, 12.4, -4.8), (1.9, 1.9, 1.5), M3, 8)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 2.6, 18.6, -5.8), (1.6, 4.8, 4.2), 0.4, M2, 9, rot_mat=rot_z(-sx * 20.0), top_scale=0.52)


def _build_radiant_ark_sentinel_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Radiant Ark Sentinel Drone: hexagonal gilded ark hull, twin solar reflector wing panels, dorsal halo uplink dish & sapphire lance."""
    sc.add_beveled_box((0.0, 14.8, 0.0), (8.6, 8.6, 9.2), 1.6, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Twin extended gilded-ivory photonic reflector wing arrays (+/-X, strictly non-emissive M4/M2!)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.2, 14.8, 0.0), (sx * 6.8, 14.8, 0.0), 1.35, 1.35, M2, 2)
        sc.add_beveled_box((sx * 10.2, 14.8, 0.0), (6.4, 9.4, 1.8), 0.45, M4, 3, rot_mat=rot_x(18.0), relief=RELIEF_FLUTED_ARMOR)
        sc.add_beveled_box((sx * 10.2, 14.8, 0.0), (6.8, 2.0, 2.3), 0.35, M2, 4, rot_mat=rot_x(18.0))
        sc.sculpt_ellipsoid((sx * 13.6, 14.8, 0.0), (1.55, 1.85, 1.55), M3, 5)
    # Forward stepped sapphire photonic lance barrel (+Z) + glowing rear ring jet (-Z)
    sc.sculpt_capsule((0.0, 14.6, 4.2), (0.0, 14.6, 9.8), 2.4, 1.8, M2, 6, flat_caps=True)
    sc.add_crystal_prism((0.0, 14.6, 8.8), (0.0, 0.0, 1.0), 4.8, 2.15, M3, 7, n_sides=6)
    sc.add_ring_torus((0.0, 14.6, -5.2), 3.4, 1.05, M3, 8, n_seg=16, n_sides=6)
    # Dorsal tilted golden halo uplink dish + ventral ark reactor gem
    sc.add_ring_torus((0.0, 21.8, -0.4), 4.6, 1.05, M2, 9, rot_mat=rot_x(64.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (3.0, 2.9, 3.0), M3, 10, n_sides=8)
    sc.add_faceted_gem((0.0, 9.8, 0.0), (3.1, 2.2, 3.1), M3, 11, n_sides=6)


# --- 3. ENGINEER RAILGUN SCULPTORS (ALL 7 BESPOKE & CLEARLY DISTINCT!) ---

def _build_aegis_prism_carbine_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aegis Prism Carbine Railgun: ivory-gold stock, beveled sapphire chamber & wide flared golden prism accelerator hood."""
    sc.add_beveled_box((-2.4, 4.2, 0.0), (5.6, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(13.0), relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 3.8, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (9.4, 8.6, 4.8), 1.3, M1, 3, relief=RELIEF_FLUTED_ARMOR, top_scale=0.72)
    sc.add_faceted_gem((0.0, 12.8, 2.8), (3.0, 3.0, 1.9), M3, 4, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, -2.8), (2.8, 2.8, 1.7), M3, 4, n_sides=6)
    for sx in (-2.7, 2.7):
        sc.sculpt_capsule((sx, 16.8, 0.0), (sx, 29.8, 0.0), 1.15, 1.05, M2, 5)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.2, 0.0), 1.85, 1.5, M3, 6)
    sc.sculpt_capsule((0.0, 28.8, 0.0), (0.0, 34.4, 0.0), 2.5, 4.8, M2, 7, flat_caps=True)
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 4.4, 2.6, M3, 8, n_sides=3)


def _build_templar_rivet_driver_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Templar Rivet Driver Railgun: silver-gold frame, protruding circular gold-rivet drum (-X), serrated rails & blazing amber striker tip."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.6, 7.8, 3.4), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 13.0, 0.0), (8.2, 9.2, 4.8), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Protruding circular rotary Templar gold-rivet cassette drum (-X)
    sc.add_ring_torus((-5.8, 15.2, 0.0), 4.2, 1.45, M2, 4, n_seg=18, n_sides=8)
    sc.add_faceted_gem((-5.8, 15.2, 0.0), (2.8, 2.8, 2.8), M3, 5, n_sides=6)
    for sx in (-3.2, 3.2):
        sc.add_beveled_box((sx, 23.6, 0.0), (2.1, 13.6, 2.6), 0.45, M2, 6, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.2, 0.0), 1.9, 1.5, M3, 7)
    sc.add_faceted_gem((0.0, 13.0, 2.8), (2.8, 3.0, 1.8), M3, 8, n_sides=8)
    sc.add_crystal_prism((0.0, 29.8, 0.0), (0.0, 1.0, 0.0), 6.6, 2.8, M3, 9, n_sides=4)


def _build_solar_cathedral_sniper_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Solar Cathedral Sniper Railgun: extended stepped gilded solar-lens scope (+X), circular halo dial (-X) & ultra-long slender parallel rails."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.4, 8.0, 3.2), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-4.8, 8.6, 0.0), (-7.8, 4.0, 0.0), 1.75, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (7.0, 9.2, 4.2), 1.0, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Extended stepped brass-gold cathedral telescope scope (+X)
    sc.sculpt_capsule((5.4, 9.8, 0.0), (5.4, 24.0, 0.0), 1.55, 2.4, M2, 4, flat_caps=True)
    for sy in (13.6, 18.8):
        sc.add_ring_torus((5.4, sy, 0.0), 2.2, 0.55, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((5.4, 24.6, 0.0), (2.3, 1.5, 2.3), M3, 6)
    # Circular halo rangefinder ring (-X)
    sc.add_ring_torus((-5.2, 15.6, 0.0), 3.4, 0.9, M2, 7, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.2, 15.6, 0.0), (2.1, 2.1, 2.0), M3, 8)
    for sx in (-2.3, 2.3):
        sc.add_beveled_box((sx, 25.4, 0.0), (1.55, 17.6, 2.2), 0.4, M2, 9)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 34.4, 0.0), 1.55, 1.15, M3, 10)
    sc.add_crystal_prism((0.0, 33.2, 0.0), (0.0, 1.0, 0.0), 4.4, 2.0, M3, 11, n_sides=6)


def _build_organ_pipe_cannon_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Organ-Pipe Photonic Cannon: 5 graduated gilded pipe-organ barrels stepping symmetrically around a blazing rose-ruby harmonic core."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.6, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.2, 0.0), (8.6, 7.8, 4.8), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sx, top_y in [(-4.8, 25.4), (-2.4, 29.2), (0.0, 32.6), (2.4, 29.2), (4.8, 25.4)]:
        sc.sculpt_capsule((sx, 15.6, 0.0), (sx, top_y, 0.0), 1.45, 1.35, M2 if sx != 0.0 else M1, 4, flat_caps=True)
        sc.sculpt_ellipsoid((sx, top_y + 0.5, 0.0), (1.25, 1.25, 1.25), M3, 5)
    sc.add_ring_torus((0.0, 20.6, 0.0), 5.6, 1.2, M3, 6, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 24.4, 0.0), 4.2, 0.9, M2, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 4.6, 2.2, M3, 8, n_sides=6)


def _build_seraphic_twin_coil_lance_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraphic Twin-Coil Lance Railgun: twin tall parallel amethyst prism capacitor tubes flanking receiver & ring-banded tapered ivory lance."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.6, 7.8, 3.4), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 13.0, 0.0), (7.6, 9.6, 4.6), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 11.4, 0.0), (sx, 21.8, 0.0), 2.15, 2.15, M3, 4, flat_caps=True)
        for ry in (13.4, 19.6):
            sc.add_ring_torus((sx, ry, 0.0), 2.45, 0.58, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 31.8, 0.0), 2.6, 1.35, M2, 6, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ri in range(3):
        sc.add_ring_torus((0.0, 21.6 + ri * 3.8, 0.0), 3.6 - ri * 0.55, 0.72, M1, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 30.8, 0.0), (0.0, 1.0, 0.0), 6.2, 2.4, M3, 8, n_sides=4)


def _build_stained_glass_gauss_ring_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stained-Glass Gauss Ring Rifle: wide tilted emerald stained-glass accelerator hoop near muzzle with 4 radial gilded prism vanes."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0), relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.6, 9.2, 4.8), 1.15, M1, 3, relief=RELIEF_FLUTED_ARMOR)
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


def _build_luxion_judgement_railcannon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Luxion Judgement Railcannon: sweeping sculpted ivory seraphic recoil wings flaring wide off both flanks & dual golden muzzle halo."""
    sc.add_beveled_box((-2.4, 4.4, 0.0), (6.2, 8.2, 3.6), 0.95, M4, 1, rot_mat=rot_z(13.0), relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-5.4, 8.8, 0.0), (-8.6, 4.0, 0.0), 1.9, 1.55, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (10.0, 9.6, 5.4), 1.25, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 3.2), (3.1, 3.3, 2.0), M3, 4, n_sides=8)
    # Sweeping non-emissive sculpted ivory seraphic wing shrouds flaring off +/-X!
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.8, 15.2, 0.0), (sx * 9.4, 21.0, 0.0), (sx * 8.2, 28.4, 0.0)]
        sc.add_spline_tube(wpts, [2.6, 2.3, 1.1], [1.7, 1.5, 0.8], M1, 5, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        sc.sculpt_capsule((sx * 4.4, 18.6, 0.0), (sx * 8.4, 21.8, 0.0), 0.95, 0.85, M3, 6)
    sc.sculpt_capsule((0.0, 16.6, 0.0), (0.0, 29.8, 0.0), 2.75, 2.4, M4, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 16.8, 2.2), (0.0, 29.6, 2.2), 1.4, 1.2, M3, 8)
    sc.add_ring_torus((0.0, 31.2, 0.0), 5.6, 1.35, M3, 9, rot_mat=rot_x(28.0), n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 31.2, 0.0), 6.2, 1.0, M2, 10, rot_mat=rot_x(80.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 31.4, 0.0), (3.5, 3.7, 3.5), M3, 11, n_sides=8)


# --- 4. ENGINEER TESLA / PHOTONIC-ARC COIL SCULPTORS (ALL 6 BESPOKE!) ---

def _build_sun_prism_spire_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sun-Prism Spire Coil: marble transformer housing, tall central solar-gold prism spire, 3 tilted gilded halo rings & twin spark prongs."""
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


def _build_trinity_lantern_inductor_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Trinity Lantern Inductor: ivory-gold cross-yoke cradling 3 upturned faceted cathedral prism emitter lanterns blazing sapphire."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.6, 7.6, 5.4), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.2), (2.8, 2.9, 1.8), M3, 3, n_sides=6)
    sc.sculpt_capsule((0.0, 15.8, 0.0), (0.0, 26.8, 0.0), 1.85, 1.45, M2, 4)
    sc.sculpt_capsule((-7.2, 23.0, 0.0), (7.2, 23.0, 0.0), 1.3, 1.3, M2, 5)
    # 3 hexagonal gilded cathedral prism emitters (NOT chalices — sharp geometric optical projectors!)
    sc.add_beveled_box((0.0, 28.4, 0.0), (5.2, 4.8, 5.2), 0.7, M2, 6, top_scale=1.22)
    sc.add_faceted_gem((0.0, 32.0, 0.0), (3.2, 3.4, 3.2), M3, 7, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 7.6, 25.0, 0.0), (3.8, 4.4, 3.8), 0.6, M1, 8, top_scale=1.18)
        sc.add_faceted_gem((sx * 8.4, 28.4, 0.0), (2.4, 2.5, 2.4), M3, 9, n_sides=6)


def _build_aegis_capacitor_rack_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aegis Capacitor Rack: gothic gilded arch frame holding twin tall glowing amber photonic capacitor cells & pointed apex prism."""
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


def _build_seraph_twin_pylon_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraph Twin Pylon Coil: twin parallel ivory-gold cathedral arc towers bridged by two crackling horizontal amethyst arcs."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (11.6, 7.2, 5.4), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.4, 3.3), (2.9, 3.0, 1.8), M3, 3, n_sides=8)
    for sx in (-4.2, 4.2):
        sc.sculpt_capsule((sx, 15.8, 0.0), (sx, 29.8, 0.0), 1.85, 1.45, M2, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (18.8, 22.8, 26.8):
            sc.add_ring_torus((sx, ry, 0.0), 2.65, 0.72, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 31.0, 0.0), (2.4, 2.6, 2.4), M3, 6, n_sides=6)
    for ay in (20.8, 27.2):
        zpts = [(-3.8, ay, 0.4), (-1.2, ay + 1.6, 0.4), (1.4, ay - 1.4, 0.4), (3.8, ay, 0.4)]
        sc.add_spline_tube(zpts, [1.3, 1.4, 1.4, 1.3], [1.0, 1.05, 1.05, 1.0], M3, 7, n_rings=10, n_sides=6)


def _build_rose_window_mirror_dish_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Rose-Window Mirror Dish Gun: wide tilted concave gilded stained-glass reflector dish with 3 focus struts & rose-ruby focal crystal."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.4, 7.6, 5.4), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.3), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    sc.add_ring_torus((0.0, 20.0, 0.0), 7.8, 1.65, M2, 4, rot_mat=rot_x(72.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 23.6, 0.0), 5.6, 1.15, M3, 5, rot_mat=rot_x(72.0), n_seg=18, n_sides=6)
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(sa) * 7.0, 19.6, math.sin(sa) * 4.4), (0.0, 29.2, 0.0), 1.15, 0.85, M2, 6)
    sc.add_faceted_gem((0.0, 29.6, 0.0), (4.4, 4.8, 4.4), M3, 7, n_sides=8)


def _build_luxion_halo_arc_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Luxion Halo Arc: circular golden halo-turbine drum topped by sweeping sculpted ivory wings & crackling sapphire storm core."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.8, 0.0), 5.6, 1.65, M2, 2, n_seg=20, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (4.6, 4.6, 3.0), M3, 3)
    for sx in (-1.0, 1.0):
        fpts = [(sx * 3.6, 17.6, 0.0), (sx * 8.8, 23.6, 0.0), (sx * 7.8, 30.2, 0.0), (sx * 3.6, 34.0, 0.0)]
        sc.add_spline_tube(fpts, [2.35, 2.15, 1.55, 0.85], [1.65, 1.45, 1.1, 0.55], M1, 4, relief=RELIEF_FEATHER_BARBS, n_rings=16, n_sides=8)
        sc.add_faceted_gem((sx * 3.8, 33.8, 0.0), (1.9, 1.9, 1.9), M3, 5, n_sides=6)
    z1 = [(-6.6, 24.4, 0.5), (-2.0, 26.4, 0.5), (2.2, 23.0, 0.5), (6.6, 24.8, 0.5)]
    sc.add_spline_tube(z1, [1.25, 1.35, 1.35, 1.25], [1.0, 1.05, 1.05, 1.0], M3, 6, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 26.8, 0.0), (3.5, 3.9, 3.5), M3, 7, n_sides=8)


# --- 5. ENGINEER WRENCH SCULPTORS (ALL 6 DISTINCT SILHOUETTES!) ---

def _build_aegis_prism_spanner_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aegis Prism Spanner: S-curved ivory-gold shaft, faceted pommel, glowing sapphire inspection lens (-X) & crescent jaw clamping prism nut."""
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 11.4, 0.0), 2.25, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 4.4, 0.0), (0.0, -1.0, 0.0), 4.0, 2.2, M2, 2, n_sides=6)
    spts = [(0.0, 10.6, 0.0), (-2.2, 16.4, 0.0), (1.4, 22.6, 0.0)]
    sc.add_spline_tube(spts, [2.4, 2.5, 2.6], [1.85, 1.9, 2.0], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    sc.add_ring_torus((-5.0, 16.4, 0.0), 3.1, 0.95, M2, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.0, 16.4, 0.0), (2.4, 2.4, 2.2), M3, 5)
    sc.add_ring_torus((1.6, 27.6, 0.0), 6.2, 1.9, M2, 6, arc_rad=math.pi * 1.48, start_rad=0.65, n_seg=18, n_sides=8)
    sc.add_faceted_gem((1.6, 27.6, 0.0), (3.3, 3.3, 3.4), M3, 7, n_sides=6)


def _build_templar_cross_socket_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Templar Cross Socket Wrench: fluted silver shaft topped by a 6-lugged gilded Templar cross-socket wheel & blazing solar-gold hub."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.6, 0.0), 2.35, 2.2, M4, 1)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.2, 2.8), M2, 2)
    sc.add_beveled_box((0.0, 15.2, 0.0), (4.6, 12.6, 3.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sz in (-1.9, 1.9):
        sc.sculpt_capsule((0.0, 10.8, sz), (0.0, 19.6, sz), 1.0, 1.0, M3, 4)
    sc.add_ring_torus((0.0, 25.4, 0.0), 5.6, 1.75, M2, 5, n_seg=18, n_sides=8)
    for bi in range(6):
        ba = bi * math.tau / 6.0
        sc.add_crystal_prism((math.cos(ba) * 5.2, 25.4 + math.sin(ba) * 5.2, 0.0), (math.cos(ba), math.sin(ba), 0.0), 4.8, 1.75, M1 if bi % 2 == 0 else M2, 6 + bi, n_sides=4)
    sc.add_faceted_gem((0.0, 25.4, 0.0), (4.1, 4.1, 3.9), M3, 12, n_sides=8)


def _build_cathedral_caliper_gauge_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Caliper Gauge Wrench: graduated marble-silver beam, circular rose-amber pressure dial (-X) & twin sliding vernier jaws (+X)."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.4, 0.0), 2.35, 2.2, M4, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 3.1, 1.0, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 16.4, 0.0), (4.8, 15.8, 3.8), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-5.0, 16.4, 0.0), 3.8, 1.15, M2, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.0, 16.4, 0.0), (3.1, 3.1, 2.6), M3, 5)
    sc.add_beveled_box((3.2, 27.0, 0.0), (11.0, 4.2, 4.0), 0.75, M2, 6)
    sc.add_beveled_box((7.2, 24.0, 0.0), (3.2, 4.8, 3.8), 0.65, M2, 7)
    sc.add_beveled_box((2.6, 19.6, 0.0), (9.4, 3.4, 3.8), 0.7, M1, 8)
    sc.add_faceted_gem((0.0, 27.0, 0.0), (3.0, 3.0, 3.5), M3, 9, n_sides=6)


def _build_seraph_ratchet_wheel_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraph Ratchet Wheel Wrench: enclosed circular gilded ratchet wheel head, blazing rose-ruby drive ring & 4 Templar armor lugs."""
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


def _build_sanctuary_pipe_clamp_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sanctuary Pipe Clamp Wrench: asymmetrical cathedral pipe-wrench with knurled amethyst screw wheel, counterweight anvil (-X) & L-hook jaw (+X)."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 22.8, 0.0), 2.25, 2.4, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.4, 0.0), 3.2, 1.05, M2, 2, n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 17.6, 0.0), 4.0, 1.25, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 17.6, 0.0), (3.2, 1.7, 3.2), M3, 4)
    sc.add_beveled_box((0.0, 25.2, 0.0), (8.2, 7.2, 5.2), 1.15, M1, 5, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-3.6, 25.2, 0.0), (-9.6, 25.2, 0.0), 3.1, 3.7, M2, 6, flat_caps=True)
    sc.add_beveled_box((5.4, 29.0, 0.0), (9.2, 3.0, 4.2), 0.55, M2, 7)
    sc.add_beveled_box((8.6, 25.4, 0.0), (3.2, 6.2, 4.0), 0.55, M2, 8)
    sc.add_beveled_box((5.2, 21.8, 0.0), (6.6, 2.6, 4.0), 0.55, M1, 9)
    sc.add_faceted_gem((0.0, 25.2, 0.0), (3.6, 3.8, 5.0), M3, 10, n_sides=8)
    sc.sculpt_ellipsoid((9.2, 27.6, 0.0), (1.7, 1.8, 2.0), M3, 11)
    sc.add_crystal_prism((0.0, 28.8, 0.0), (0.0, 1.0, 0.0), 4.8, 2.2, M3, 12, n_sides=4)


def _build_luxion_halo_calibrator_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Luxion Halo Calibrator Wrench: sweeping twin-wing gilded halo torque-arc clamp & towering sapphire Aegis prism spire."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.35, 2.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 2.2, 0.0), (2.9, 2.7, 2.8), M3, 2, n_sides=6)
    sc.add_beveled_box((0.0, 14.8, 0.0), (5.0, 11.2, 3.8), 0.9, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.0, 0.0), 10.2, 1.65, M2, 4, arc_rad=math.pi * 0.78, start_rad=math.pi * 0.11, n_seg=18, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 20.6, 0.0), (sx * 8.6, 26.8, 0.0), 1.4, 1.2, M1, 5, relief=RELIEF_FEATHER_BARBS)
    sc.add_ring_torus((0.0, 26.0, 0.0), 4.6, 1.15, M4, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 26.0, 0.0), (3.9, 3.9, 4.5), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 30.8, 0.0), (0.0, 1.0, 0.0), 4.8, 2.0, M3, 8, n_sides=4)


# --- 6. ENGINEER MINE SCULPTORS (ALL 6 BESPOKE, min_band_emi >= 45 — NO BELLS, NO SCALES, NO BOOKS, NO CHALICES!) ---

def _build_aegis_tripod_beacon_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aegis Tripod Beacon Mine: tri-legged ivory-gold barrier pod, thick sapphire equator shield ring, 4 lateral emitters & polar domes."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.4, 2.4, math.sin(la) * 8.4), (math.cos(la) * 4.6, 8.0, math.sin(la) * 4.6), 1.85, 2.05, M4, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (14.4, 10.4, 14.4), 2.3, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 8.2, 0.0), 7.8, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 15.8, 0.0), 7.8, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 12.0, 0.0), 8.2, 2.0, M3, 5, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    for si in range(4):
        ang = si * math.tau / 4.0 + math.pi / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_beveled_box((dx * 8.8, 12.0, dz * 8.8), (3.4, 3.2, 3.4), 0.55, M2, 6, rot_mat=rot_y(-math.degrees(ang)))
        sc.sculpt_ellipsoid((dx * 10.6, 12.0, dz * 10.6), (1.95, 1.95, 1.95), M3, 7)
    sc.add_faceted_gem((0.0, 19.6, 0.0), (5.0, 3.8, 5.0), M3, 8, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 6.0, 0.0), (4.8, 2.4, 4.8), M3, 9)


def _build_prism_octahedron_buoy_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Prism Octahedron Buoy Mine: faceted marble-gold octahedral contact mine, blazing solar-gold equator ring, 4 gilded horns & polar crystals."""
    sc.add_faceted_gem((0.0, 14.0, 0.0), (8.4, 8.8, 8.4), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 2.05, M3, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    for si in range(4):
        ang = si * math.tau / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 7.8, 14.0, dz * 7.8), (dx, 0.0, dz), 4.6, 1.9, M2, 3, n_sides=4)
        sc.sculpt_ellipsoid((dx * 11.4, 14.0, dz * 11.4), (1.9, 1.9, 1.9), M3, 4)
    sc.add_ring_torus((0.0, 20.4, 0.0), 4.2, 1.05, M4, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (4.7, 4.0, 4.7), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 5.2, 0.0), (4.5, 3.6, 4.5), M3, 7, n_sides=8)


def _build_seraph_halo_disc_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraph Halo Disc Mine: ringed ivory-gold halo-shrapnel rotor disc, dual amethyst plasma rings, 6 golden sunburst vanes & tall central gem."""
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 2.2, M1, 1, rot_mat=rot_x(90.0), n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 16.4, 0.0), 7.6, 1.8, M3, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 11.6, 0.0), 7.6, 1.8, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for bi in range(6):
        ba = bi * math.tau / 6.0 + 0.25
        dx, dz = math.cos(ba), math.sin(ba)
        sc.add_beveled_box((dx * 9.8, 14.0, dz * 9.8), (4.2, 2.8, 1.8), 0.4, M2, 4 + bi, rot_mat=rot_y(-math.degrees(ba)) @ rot_x(26.0))
    sc.add_faceted_gem((0.0, 14.0, 0.0), (5.6, 7.2, 5.6), M3, 10, n_sides=8)


def _build_sun_capacitor_cylinder_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sun Capacitor Cylinder Mine: tilted horizontal blazing amber photonic capacitor drum locked in a gilded Templar rib cage & polar igniters."""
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
    sc.add_faceted_gem((0.0, 23.2, 0.0), (3.1, 2.9, 3.1), M3, 7, n_sides=6)


def _build_templar_reliquary_cube_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Templar Reliquary Cube Mine: tilted chamfered marble cube mine with 6 blazing rose-ruby prism faces & twin gilded gyro rings."""
    rm = rot_y(24.0) @ rot_x(18.0) @ rot_z(12.0)
    sc.add_beveled_box((0.0, 14.0, 0.0), (13.6, 13.6, 13.6), 2.2, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    for axis in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        av = rm @ (axis[0] * 6.8, axis[1] * 6.8, axis[2] * 6.8)
        sc.add_faceted_gem((float(av[0]), 14.0 + float(av[1]), float(av[2])), (4.4, 4.4, 4.4), M3, 2, rot_mat=rm, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 0.0), 10.2, 1.25, M2, 3, rot_mat=rot_x(62.0) @ rot_y(20.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 0.0), 10.0, 1.1, M4, 4, rot_mat=rot_x(-36.0) @ rot_y(-28.0), n_seg=20, n_sides=6)


def _build_luxion_judgement_core_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Luxion Judgement Core Mine: armored ivory-gold sphere, thick blazing sapphire equator, 3 non-emissive winged fins & polar crystals."""
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.6, 7.6, 7.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.2, 2.1, M3, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 16.8, 0.0), 7.2, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.2, 0.0), 7.2, 1.0, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for fi in range(3):
        fa = fi * math.tau / 3.0 + 0.40
        dx, dz = math.cos(fa), math.sin(fa)
        sc.add_beveled_box((dx * 9.0, 14.0, dz * 9.0), (5.0, 9.6, 2.0), 0.5, M4, 5 + fi, rot_mat=rot_y(-math.degrees(fa)), top_scale=0.62, relief=RELIEF_FEATHER_BARBS)
        sc.sculpt_capsule((dx * 10.6, 10.4, dz * 10.6), (dx * 10.2, 17.6, dz * 10.2), 1.3, 1.15, M3, 8)
    sc.add_faceted_gem((0.0, 21.8, 0.0), (4.8, 4.0, 4.8), M3, 9, n_sides=8)
    sc.add_faceted_gem((0.0, 6.2, 0.0), (4.6, 3.8, 4.6), M3, 10, n_sides=8)


# --- 7. ENGINEER DRILL & PICKAXE SCULPTORS (ALL 4 BESPOKE!) ---

def _build_aegis_prism_auger_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aegis Prism Auger Drill: ivory-cobalt gearbox housing, 3 tilted golden cooling fins & spiral sapphire photonic auger cone."""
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


def _build_sanctified_ivory_breaker_pickaxe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sanctified Ivory Breaker Pickaxe: fluted cobalt-steel shaft, gilded halo pommel & sweeping curved ivory-gold pick flukes with solar veins."""
    sc.sculpt_capsule((0.0, 3.6, 0.0), (0.0, 30.2, 0.0), 1.9, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.4, 1.15, M2, 2, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 26.8, 0.0), (5.2, 4.6, 4.2), M2, 3, relief=RELIEF_FLUTED_ARMOR)
    pts = [(-13.4, 21.4, 0.0), (-6.8, 27.6, 0.0), (0.0, 29.2, 0.0), (6.8, 27.6, 0.0), (13.4, 21.4, 0.0)]
    sc.add_spline_tube(pts, [1.4, 3.1, 3.6, 3.1, 1.4], [1.1, 2.1, 2.5, 2.1, 1.1], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=10)
    sc.add_faceted_gem((0.0, 27.0, 0.0), (3.4, 3.6, 4.6), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 29.8, 0.0), (0.0, 1.0, 0.0), 5.4, 2.4, M3, 6, n_sides=4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 27.6, 2.1), (sx * 10.6, 23.8, 1.6), 1.25, 0.95, M3, 7)
        sc.sculpt_capsule((sx * 4.4, 27.6, -2.1), (sx * 10.6, 23.8, -1.6), 1.25, 0.95, M3, 7)
        sc.add_crystal_prism((sx * 11.4, 23.0, 0.0), (sx * 0.78, -0.62, 0.0), 4.2, 1.65, M3, 8, n_sides=4)


def _build_templar_twin_bore_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Templar Twin-Bore Drill: wide dual-chamber marble housing & twin counter-rotating gilded helical cones with central rose-ruby bit."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.8, 8.0, 6.6), 1.4, M1, 2, relief=RELIEF_FLUTED_ARMOR)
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


def _build_luxion_solar_cutter_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Luxion Solar Cutter Drill: armored marble-cobalt gearbox, 3 tilted golden halo containment rings & towering blazing amber prism cutter."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 11.0, 0.0), 2.5, 3.3, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 13.0, 0.0), (10.6, 8.2, 6.8), 1.4, M1, 2, relief=RELIEF_FLUTED_ARMOR, top_scale=0.82)
    sc.add_faceted_gem((0.0, 13.0, 3.8), (3.0, 3.0, 1.9), M3, 3, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 17.6, 4.3, M3, 4, n_sides=6, tip_frac=0.60)
    for ri in range(3):
        ry = 18.8 + ri * 4.4
        rr = 5.6 - ri * 1.15
        sc.add_ring_torus((0.0, ry, 0.0), rr, 0.98, M2 if ri % 2 == 0 else M4, 5 + ri, rot_mat=rot_x(78.0) @ rot_z(16.0 if ri % 2 == 0 else -16.0), n_seg=16, n_sides=6)


# --- 8. MELEE SCULPTORS (ALL 4 DISTINCT TEMPLAR / CATHEDRAL BLADES!) ---

def _build_templar_radiant_saber(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Templar Radiant Saber: gilded D-guard knuckle-bow, solar pommel & curved heavy silver-ivory cavalry blade with blazing gold edge."""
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


def _build_ivory_gold_claymore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ivory-Gold Claymore: massive two-handed Templar broadsword with twin golden halo guard-rings & glowing sapphire spine crystals."""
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


def _build_cathedral_pole_halberd_glaive(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Pole-Glaive Halberd: tall gilded sanctuary polearm mounting sweeping crescent blade (+X), Templar cross-beak (-X) & amber spear."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 28.0, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.2, 0.0), 2.9, 1.0, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 25.0, 0.0), (6.4, 6.8, 4.4), 1.0, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    apts = [(2.6, 29.6, 0.0), (8.4, 27.6, 0.0), (10.6, 22.8, 0.0), (7.6, 17.8, 0.0), (2.4, 19.6, 0.0)]
    sc.add_spline_tube(apts, [2.6, 3.8, 4.2, 3.4, 2.4], [1.45, 1.85, 1.95, 1.65, 1.35], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=8)
    epts = [(8.4, 27.8, 0.0), (11.2, 22.8, 0.0), (8.0, 17.6, 0.0)]
    sc.add_spline_tube(epts, [1.55, 1.85, 1.45], [1.1, 1.25, 1.0], M3, 5, n_rings=12, n_sides=6)
    fpts = [(-2.4, 26.2, 0.0), (-7.8, 25.4, 0.0), (-10.2, 21.8, 0.0)]
    sc.add_spline_tube(fpts, [2.2, 1.9, 0.95], [1.5, 1.3, 0.68], M2, 6, n_rings=10, n_sides=8)
    sc.add_faceted_gem((0.0, 25.0, 0.0), (3.1, 3.3, 3.6), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 27.6, 0.0), (0.0, 1.0, 0.0), 9.4, 2.7, M3, 8, n_sides=4)


def _build_luxion_seraph_greatsword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Luxion Seraph Greatsword: flaring twin non-emissive sculpted ivory seraph wings guard, halo ring & grand sapphire-core blade."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.4, 0.0), 1.8, 1.95, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 1.6, 0.0), (2.9, 2.7, 2.8), M3, 2, n_sides=8)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.4, 9.8, 0.0), (sx * 8.4, 11.6, 0.0), (sx * 10.8, 18.4, 0.0)]
        sc.add_spline_tube(wpts, [2.45, 2.05, 0.95], [1.7, 1.45, 0.72], M1, 3, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 4.8, 1.25, M2, 4, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (3.3, 3.5, 3.5), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 10.4, 0.0), (0.0, 36.8, 0.0), 6.2, 2.0, M1, M3, M2, part_id=6, guard_span=1.7)


# --- 9. RANGER SCULPTORS (ALL 4 BESPOKE PRISM BOW, SHIELD-CROSSBOW, SOLAR SNIPER & AEGIS REPEATER!) ---

def _build_seraphic_prism_longbow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraphic Prism Longbow: recurved ivory-gold limbs with twin gilded cam wheels, cobalt riser & blazing solar-prism arrow."""
    pts = [(-3.0, 3.6, 0.0), (7.8, 10.6, 0.0), (10.8, 18.5, 0.0), (7.8, 26.4, 0.0), (-3.0, 33.4, 0.0)]
    sc.add_spline_tube(pts, [2.6, 3.6, 4.2, 3.6, 2.6], [1.95, 2.6, 3.0, 2.6, 1.95], M1, 1, relief=RELIEF_FEATHER_BARBS, n_rings=22, n_sides=10)
    for cy in (4.2, 32.8):
        sc.add_ring_torus((-2.8, cy, 0.0), 3.6, 1.25, M2, 2, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((-2.8, cy, 0.0), (2.2, 2.2, 2.2), M3, 3)
    sc.add_beveled_box((10.8, 18.5, 0.0), (5.4, 10.6, 4.4), 0.9, M4, 4, relief=RELIEF_FLUTED_ARMOR)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((7.0, 18.5 + sy * 9.8, 0.0), (0.82, sy * 0.57, 0.0), 5.6, 2.1, M2, 5, n_sides=4)
    sc.add_faceted_gem((12.0, 18.5, 0.0), (2.8, 3.4, 3.0), M3, 6, n_sides=8)
    sc.sculpt_capsule((-3.0, 4.4, 0.0), (-3.0, 32.6, 0.0), 1.15, 1.15, M3, 7)
    sc.sculpt_capsule((-3.8, 18.5, 0.6), (14.4, 18.5, 0.6), 1.5, 1.5, M2, 8)
    sc.add_crystal_prism((11.8, 18.5, 0.6), (1.0, 0.0, 0.0), 6.4, 2.8, M3, 9, n_sides=4)


def _build_templar_shield_arbalest_crossbow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Templar Shield-Crossbow: ivory-gold stock, curved forward Templar buckler shield-guard, twin stacked prods & blazing sapphire bolt."""
    sc.add_beveled_box((0.0, 14.2, 0.0), (5.0, 24.4, 3.8), 0.9, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    # Forward curved Templar ivory shield-mantlet guarding the crossbow prod!
    sc.add_beveled_box((0.0, 26.8, 1.2), (10.6, 6.2, 2.4), 0.75, M1, 2, relief=RELIEF_FLUTED_ARMOR, top_scale=0.82)
    for py, span, m_id in [(20.6, 11.4, M1), (26.2, 13.0, M2)]:
        bpts = [(-span, py - 5.2, 0.0), (-span * 0.52, py - 0.8, 0.0), (0.0, py + 1.4, 0.0), (span * 0.52, py - 0.8, 0.0), (span, py - 5.2, 0.0)]
        sc.add_spline_tube(bpts, [1.5, 2.25, 2.6, 2.25, 1.5], [1.2, 1.7, 1.95, 1.7, 1.2], m_id, 3, n_rings=18, n_sides=8)
        sc.sculpt_capsule((-span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.95, 0.95, M3, 4)
        sc.sculpt_capsule((span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.95, 0.95, M3, 4)
    sc.sculpt_capsule((4.2, 10.6, -2.4), (4.2, 10.6, 2.4), 3.3, 3.3, M2, 5, flat_caps=True)
    sc.sculpt_capsule((0.0, 13.6, 2.0), (0.0, 30.8, 2.0), 1.4, 1.3, M2, 6)
    sc.add_crystal_prism((0.0, 29.4, 2.0), (0.0, 1.0, 0.0), 6.8, 2.7, M3, 7, n_sides=4)


def _build_solar_lens_sniper_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Solar-Lens Sniper Rifle: Ranger thumbhole stock, deployed V-bipod legs beneath barrel, long hooded scope & wide-flared octagonal muzzle brake."""
    # Classic Ranger sculpted crimson thumbhole buttstock (NO circular -X drum!)
    sc.add_beveled_box((-3.2, 4.6, 0.0), (7.0, 6.2, 3.2), 0.85, M4, 1, rot_mat=rot_z(18.0))
    sc.sculpt_capsule((-5.2, 7.6, 0.0), (-1.4, 13.0, 0.0), 1.55, 1.65, M4, 2)
    sc.sculpt_capsule((-0.8, 4.2, 0.0), (-0.8, 12.4, 0.0), 1.4, 1.55, M4, 3)
    # Sleek silver bolt-action receiver + glowing crimson magazine window
    sc.add_beveled_box((0.0, 15.6, 0.0), (5.4, 10.2, 3.8), 0.85, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-2.2, 16.4, 0.0), (2.4, 4.4, 2.6), 0.4, M3, 5)
    # Elongated overhanging brass hooded sniper telescope on +X with dual glowing crimson lenses
    sc.sculpt_capsule((4.8, 10.4, 0.0), (4.8, 25.4, 0.0), 1.45, 2.05, M2, 6, flat_caps=True)
    sc.sculpt_capsule((2.0, 14.2, 0.0), (4.6, 14.2, 0.0), 0.9, 0.9, M1, 7)
    sc.sculpt_capsule((2.0, 21.0, 0.0), (4.6, 21.0, 0.0), 0.9, 0.9, M1, 8)
    sc.sculpt_ellipsoid((4.8, 25.8, 0.0), (2.05, 1.4, 2.05), M3, 9)
    # Long tapered marksman barrel + deployed V-shaped front bipod legs (-X) + wide-flared octagonal muzzle brake!
    sc.sculpt_capsule((0.0, 20.2, 0.0), (0.0, 32.8, 0.0), 1.65, 1.25, M1, 10, flat_caps=True)
    for bz in (-1.0, 1.0):
        sc.sculpt_capsule((-1.4, 25.8, 0.0), (-8.4, 29.0, bz * 3.8), 1.05, 0.85, M2, 11)
    sc.add_beveled_box((0.0, 33.4, 0.0), (5.8, 3.8, 4.2), 0.55, M2, 12)
    sc.add_crystal_prism((0.0, 33.6, 0.0), (0.0, 1.0, 0.0), 4.0, 1.9, M3, 13, n_sides=6)


def _build_aegis_halo_carbine_repeater(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aegis Halo Repeater Carbine: heavy ivory-gold drum-carbine with protruding rotary sapphire capacitor drum, cooling vanes & golden muzzle."""
    sc.add_beveled_box((-2.6, 4.6, 0.0), (5.8, 8.2, 3.6), 0.95, M4, 1, rot_mat=rot_z(14.0), relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-5.4, 8.8, 0.0), (-8.4, 4.4, 0.0), 1.85, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 13.6, 0.0), (8.4, 9.6, 4.8), 1.15, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Horizontal gilded rotary photonic capacitor drum across receiver
    sc.sculpt_capsule((0.0, 14.4, -5.0), (0.0, 14.4, 5.0), 4.2, 4.2, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 14.4, 0.0), 4.5, 1.1, M3, 5, n_seg=18, n_sides=6)
    for sz in (-5.2, 5.2):
        sc.sculpt_ellipsoid((0.0, 14.4, sz), (2.8, 2.8, 1.4), M3, 6)
    sc.sculpt_capsule((0.0, 18.0, 0.0), (0.0, 32.0, 0.0), 2.5, 2.1, M1, 7, flat_caps=True)
    for ry in (22.0, 26.0, 29.6):
        sc.add_ring_torus((0.0, ry, 0.0), 3.3, 0.8, M2, 8, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((3.8, 21.0, 0.0), (2.6, 7.6, 2.4), 0.45, M4, 9, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 5.6, 2.5, M3, 10, n_sides=6)


# --- 10. MAGE SCULPTORS (INQUISITOR SOLAR STELE — NO OPEN BOOK! — + 2 CATHEDRAL STAVES!) ---

def _build_inquisitor_solar_stele_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Inquisitor Solar Tablet Stele: solid tapered radiant marble cathedral monolith stele bound by gilded cross-straps & solar-prism inlay (NO open book!)."""
    # Monolithic carved cathedral marble slab (strictly non-emissive M1!)
    sc.add_beveled_box((0.0, 14.0, 0.0), (15.4, 21.8, 5.4), 1.35, M1, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.72)
    sc.add_beveled_box((0.0, 3.6, 0.0), (16.8, 3.8, 6.6), 0.85, M4, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 24.4, 0.0), (10.8, 3.4, 5.2), 0.75, M1, 3, top_scale=0.58, relief=RELIEF_FLUTED_ARMOR)
    # Ornate golden Templar diagonal retaining straps front & back
    for sz in (-3.0, 3.0):
        c1 = [(-7.4, 6.4, sz), (-2.2, 11.8, sz * 1.05), (2.4, 16.4, sz * 1.05), (6.6, 21.2, sz)]
        c2 = [(7.4, 6.4, sz), (2.2, 11.8, sz * 1.05), (-2.4, 16.4, sz * 1.05), (-6.6, 21.2, sz)]
        sc.add_spline_tube(c1, [1.15, 1.25, 1.25, 1.15], [1.05, 1.1, 1.1, 1.05], M2, 4, n_rings=12, n_sides=6)
        sc.add_spline_tube(c2, [1.15, 1.25, 1.25, 1.15], [1.05, 1.1, 1.1, 1.05], M2, 5, n_rings=12, n_sides=6)
    for sx in (-1.0, 1.0):
        for ry in (9.4, 18.0):
            sc.add_ring_torus((sx * 7.6, ry, 0.0), 2.5, 0.85, M2, 6, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 7.8, 13.8, 0.0), (1.7, 2.8, 2.2), M3, 7)
    # Recessed glowing solar-gold cathedral cross-sigil & sun-prism core on front & back + apex crystal
    for sz in (-3.3, 3.3):
        sc.add_faceted_gem((0.0, 14.0, sz), (3.8, 4.4, 2.0), M3, 8, n_sides=6)
        sc.sculpt_capsule((0.0, 7.6, sz), (0.0, 20.6, sz), 1.05, 1.05, M3, 9)
        sc.sculpt_capsule((-3.8, 14.0, sz), (3.8, 14.0, sz), 0.95, 0.95, M3, 10)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (3.4, 3.8, 3.4), M3, 11, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 2.6, 0.0), (3.4, 1.8, 3.0), M3, 12)


def _build_stained_glass_crozier_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stained-Glass Cathedral Scepter Staff: curved ivory-gold bishop crozier arch framing a faceted octagonal stained-glass prism medallion."""
    sc.sculpt_capsule((-2.2, 1.6, 0.0), (-2.2, 23.8, 0.0), 1.9, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.2, 21.8, 0.0), 3.4, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    crook = [(-2.2, 23.0, 0.0), (-2.8, 31.2, 0.0), (2.4, 35.6, 0.0), (8.4, 33.4, 0.0), (9.4, 27.8, 0.0)]
    sc.add_spline_tube(crook, [2.35, 2.55, 2.4, 2.0, 1.3], [1.9, 2.05, 1.95, 1.65, 1.1], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=8)
    # Floating stained-glass octagonal rose-prism frame cradled inside the gilded crozier loop (NOT a hanging bell!)
    sc.add_ring_torus((5.0, 24.4, 0.0), 5.2, 1.15, M2, 4, n_seg=18, n_sides=6)
    sc.add_faceted_gem((5.0, 24.4, 0.0), (3.8, 4.2, 3.8), M3, 5, n_sides=8)
    for si in range(4):
        sa = si * math.tau / 4.0
        sc.add_crystal_prism((5.0 + math.cos(sa) * 4.4, 24.4 + math.sin(sa) * 4.4, 0.0), (math.cos(sa), math.sin(sa), 0.0), 2.8, 1.2, M3, 6 + si, n_sides=4)
    sc.add_crystal_prism((2.4, 35.4, 0.0), (0.15, 0.98, 0.0), 4.6, 1.9, M3, 10, n_sides=4)
    sc.add_faceted_gem((-2.2, 1.8, 0.0), (2.6, 2.5, 2.6), M3, 11, n_sides=6)


def _build_cathedral_sun_scepter_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Cathedral Sun-Staff: towering ivory-gold scepter with twin radiant arch-wings, sunburst halo ring & blazing sapphire sun-prism."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.8, 0.0), 1.9, 2.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.4, 0.0), 3.7, 1.1, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-1.0, 1.0):
        apts = [(sx * 1.4, 22.4, 0.0), (sx * 8.6, 26.8, 0.0), (sx * 7.0, 34.6, 0.0)]
        sc.add_spline_tube(apts, [2.35, 2.0, 1.0], [1.75, 1.5, 0.8], M1, 3, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 29.0, 0.0), 6.2, 1.25, M2, 4, rot_mat=rot_x(32.0) @ rot_y(24.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 29.0, 0.0), (4.7, 5.1, 4.7), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 33.6, 0.0), (0.0, 1.0, 0.0), 4.8, 2.0, M3, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 1.8, 0.0), (2.7, 2.5, 2.7), M3, 7, n_sides=6)


# --- 11. SUMMONER SCULPTORS (2x GOLDEN LIGHT-CHAIN WHIPS + 1x SERAPHIC DOVE-AUTOMATON STAFF!) ---

def _build_radiant_light_chain_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Radiant Light-Chain Whip: Templar gilded hilt, coiled ivory-gold cathedral link chain studded with glowing solar prism nodes & spear tip."""
    sc.sculpt_capsule((-5.0, 2.2, 0.0), (-3.8, 14.0, 0.0), 2.1, 2.3, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-5.2, 2.0, 0.0), (2.6, 2.4, 2.6), M3, 2, n_sides=6)
    sc.add_ring_torus((-3.6, 14.8, 0.0), 3.6, 1.2, M2, 3, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    pts = [(-3.4, 16.0, 0.0), (-4.6, 25.4, 0.0), (2.8, 32.0, 0.0), (10.4, 27.6, 0.0), (11.8, 17.6, 0.0), (7.0, 10.6, 0.0)]
    sc.add_spline_tube(pts, [2.4, 2.25, 2.05, 1.8, 1.45, 1.0], [1.65, 1.55, 1.4, 1.25, 1.05, 0.8], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=26, n_sides=8)
    for bpt in [(-4.4, 24.6, 0.0), (2.8, 31.8, 0.0), (10.4, 27.4, 0.0), (11.6, 18.0, 0.0)]:
        sc.add_ring_torus(bpt, 2.5, 0.75, M2, 5, rot_mat=rot_x(45.0), n_seg=12, n_sides=6)
        sc.add_faceted_gem(bpt, (2.3, 2.3, 2.4), M3, 6, n_sides=6)
    sc.add_crystal_prism((7.0, 10.6, 0.0), (-0.55, -0.83, 0.0), 5.8, 2.25, M3, 7, n_sides=4)


def _build_seraph_twin_cords_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraph Twin Light-Chain Whip: gilded cross-clasp guard splitting into twin articulated non-emissive ivory-gold & silver chains with sapphire tips."""
    sc.sculpt_capsule((-5.0, 2.0, 0.0), (-3.6, 14.0, 0.0), 2.05, 2.25, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-3.4, 15.0, 0.0), (7.4, 3.8, 4.2), 0.75, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-3.4, 15.0, 0.0), (2.7, 2.8, 3.2), M3, 3, n_sides=6)
    pts_hi = [(-3.2, 16.6, 0.0), (-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0), (12.2, 18.6, 0.0)]
    sc.add_spline_tube(pts_hi, [2.2, 2.0, 1.8, 1.55, 1.0], [1.65, 1.5, 1.35, 1.15, 0.8], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=8)
    for bpt in [(-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0)]:
        sc.add_faceted_gem(bpt, (2.25, 2.25, 2.35), M3, 5, n_sides=6)
    sc.add_crystal_prism((12.2, 18.6, 0.0), (0.35, -0.94, 0.0), 5.5, 2.15, M3, 6, n_sides=4)
    pts_lo = [(-1.8, 15.6, 0.6), (4.2, 20.8, 0.6), (8.8, 15.2, 0.6), (10.2, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.8, 1.6, 1.4, 0.95], [1.4, 1.3, 1.15, 0.8], M2, 7, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.2, 8.2, 0.6), (0.45, -0.89, 0.0), 5.1, 2.0, M3, 8, n_sides=4)


def _build_seraphic_dove_automaton_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraphic Dove-Automaton Staff: cathedral shaft crowned by a sculpted clockwork ivory-gold dove automaton (non-emissive wings!) & sapphire core."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.0, 0.0), 2.1, 2.35, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.4, 3.0), M2, 2)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.7, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Sculpted clockwork dove torso & crested head with golden beak (STRICTLY non-emissive M1/M2!)
    sc.sculpt_ellipsoid((0.0, 25.8, 0.0), (4.4, 5.0, 4.2), M1, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 31.2, 0.8), (2.5, 2.5, 2.6), M1, 5, relief=RELIEF_FEATHER_BARBS)
    sc.add_crystal_prism((0.0, 31.2, 2.8), (0.0, -0.18, 0.98), 3.4, 1.35, M2, 6, n_sides=4)
    # Sweeping layered mechanical ivory-gold dove wings (+/-X, strictly non-emissive M1/M2 with FEATHER_BARBS relief!)
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 3.0, 27.2, 0.0), (sx * 11.2, 32.4, -0.5), (sx * 12.8, 26.8, -0.8)]
        sc.add_spline_tube(w_hi, [2.8, 2.5, 1.15], [1.6, 1.4, 0.72], M1, 7, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w_lo = [(sx * 2.8, 24.4, 0.0), (sx * 8.8, 22.6, -0.4), (sx * 9.8, 19.0, -0.6)]
        sc.add_spline_tube(w_lo, [1.9, 1.6, 0.9], [1.2, 1.0, 0.58], M2, 8, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=8)
        sc.add_faceted_gem((sx * 8.4, 28.8, 0.6), (2.1, 2.1, 2.0), M3, 9, n_sides=6)
    # Gilded halo ring framing dove head + focal sapphire core in mechanical chest & crown beacon!
    sc.add_ring_torus((0.0, 32.6, -1.0), 4.6, 0.85, M2, 10, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 25.8, 0.0), (3.2, 3.6, 4.6), M3, 11, n_sides=8)
    sc.add_faceted_gem((0.0, 35.8, 0.0), (3.2, 3.2, 3.2), M3, 12, n_sides=8)


# --- 12. ROGUE SCULPTORS (ALL 3 BESPOKE SANCTIFIED STILETTO, HALO-DISC CHAKRAM & PRISM KATAR!) ---

def _build_sanctified_ivory_stiletto_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sanctified Ivory Stiletto: ring pommel, sweeping winged ivory-gold guard & slender silver-ivory blade glowing sapphire along fuller."""
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.0, 1.0, M2, 1, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 3.2, 0.0), (2.5, 2.5, 2.6), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 12.4, 0.0), 1.75, 1.9, M4, 3)
    for sx in (-1.0, 1.0):
        gpts = [(sx * 1.2, 12.4, 0.0), (sx * 6.8, 14.6, 0.0), (sx * 8.4, 18.6, 0.0)]
        sc.add_spline_tube(gpts, [2.2, 1.95, 1.0], [1.5, 1.3, 0.72], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        sc.add_crystal_prism((sx * 4.8, 13.0, 0.0), (sx * 0.88, 0.48, 0.0), 4.6, 1.45, M1, 5, n_sides=4)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.8, 3.1, 3.3), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 33.4, 0.0), 4.7, 1.85, M1, M3, M2, part_id=7, guard_span=1.45)
    for sz in (-1.45, 1.45):
        sc.sculpt_capsule((0.0, 14.8, sz), (0.0, 29.0, sz), 1.35, 0.85, M3, 8)
    sc.add_crystal_prism((0.0, 28.2, 0.0), (0.0, 1.0, 0.0), 6.0, 2.1, M3, 9, n_sides=4)


def _build_seraphic_halo_disc_chakram(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraphic Halo-Disc Chakram: gilded throwing halo ring, blazing rose-ruby inner energy hoop & 6 sweeping ivory sunburst blades."""
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.2, 2.35, M2, 1, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.2, 0.0), 5.6, 1.45, M3, 2, n_seg=20, n_sides=6)
    for bi in range(6):
        ba = bi * math.tau / 6.0 + 0.20
        bpts = [
            (math.cos(ba) * 7.8, 14.2 + math.sin(ba) * 7.8, 0.0),
            (math.cos(ba + 0.38) * 11.4, 14.2 + math.sin(ba + 0.38) * 11.4, 0.0),
            (math.cos(ba + 0.78) * 12.2, 14.2 + math.sin(ba + 0.78) * 12.2, 0.0),
        ]
        sc.add_spline_tube(bpts, [2.2, 2.0, 0.9], [1.35, 1.2, 0.58], M1, 3 + bi, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=8)
        sc.add_crystal_prism(
            (math.cos(ba + 0.58) * 11.0, 14.2 + math.sin(ba + 0.58) * 11.0, 0.0),
            (math.cos(ba + 1.12), math.sin(ba + 1.12), 0.0),
            3.6, 1.4, M3, 9 + bi, n_sides=4,
        )


def _build_inquisitor_prism_katar_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Inquisitor Prism Katar: twin gilded cathedral guard-prongs framing a blazing amber sun-prism triple-edged punch-katar."""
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


# --- 13. PALADIN SCULPTORS (FLAGSHIP CLASS! TWIN-WINGED CRUSADE GREATHAMMER vs STAR-FLANGED MORNING-MACE + SERAPHIC JOUSTING LANCE — NO GAVEL!) ---

def _build_templar_crusade_greathammer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin-Winged Templar Crusade Greathammer: massive cathedral marble siege block flanked by sweeping non-emissive ivory angel wing-flanges & blazing solar cross (NOT a courtroom gavel!)."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 25.0, 0.0), 1.9, 2.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.2, 0.0), 3.1, 1.05, M2, 2, n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 19.8, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Massive chamfered octagonal cathedral-pillar war-maul head (tall gothic arch-block, NOT a cylindrical gavel!)
    sc.add_beveled_box((0.0, 26.2, 0.0), (15.4, 10.8, 8.6), 1.55, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    # Heavy flared gilded striking faces on BOTH +/-X with inlaid solar glowing cross-plates
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 8.6, 26.2, 0.0), (3.4, 12.2, 9.4), 0.75, M2, 5, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_ellipsoid((sx * 10.6, 26.2, 0.0), (1.7, 3.6, 3.4), M3, 6)
        # Sweeping sculpted ivory-gold seraphic wing-crests rising up & back from the shoulder of the maul (non-emissive M1!)
        wpts = [(sx * 3.8, 29.8, 0.0), (sx * 8.8, 33.4, 0.0), (sx * 11.4, 31.0, 0.0)]
        sc.add_spline_tube(wpts, [2.1, 1.85, 0.95], [1.5, 1.3, 0.65], M1, 7, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=8)
    # Recessed blazing solar-gold Templar cross heart front & back + tall spear-crown finial
    for sz in (-4.6, 4.6):
        sc.add_faceted_gem((0.0, 26.2, sz), (3.8, 4.2, 1.9), M3, 8, n_sides=8)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 5.6, 2.4, M3, 9, n_sides=4)


def _build_seraphic_aegis_jousting_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Towering Seraphic Aegis Jousting Lance: flared conical sapphire-and-gold vamplate shield, soaring ivory wing-guards & spiral photonic spire."""
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 19.6, 0.0), 1.75, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 1.6, 0.0), (2.7, 2.2, 2.7), M2, 2)
    sc.add_beveled_box((0.0, 14.8, 0.0), (9.6, 6.2, 9.6), 1.15, M2, 3, top_scale=0.46)
    sc.add_ring_torus((0.0, 12.2, 0.0), 5.0, 0.95, M3, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.8, 20.0, 0.0), (sx * 8.4, 23.2, 0.0), (sx * 10.2, 28.4, 0.0)]
        sc.add_spline_tube(wpts, [2.25, 1.9, 0.95], [1.55, 1.3, 0.7], M1, 5, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (3.1, 3.3, 3.3), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 15.6, 3.3, M3, 7, n_sides=6)


def _build_star_flanged_morningstar_mace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Spiked Star-Flanged Morning-Mace: tall cobalt-gold cathedral shaft crowned by 6 radial jagged gold-steel flanges, blazing sapphire sun-spikes & spear tip (TOTALLY different silhouette from Greathammer!)."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 24.4, 0.0), 1.85, 2.1, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 1.8, 0.0), (2.8, 2.6, 2.8), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 19.2, 0.0), 3.6, 1.05, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Central blazing sapphire morningstar core sphere encircled by 6 sharp radial cathedral battle-flanges!
    sc.sculpt_ellipsoid((0.0, 26.2, 0.0), (5.2, 5.6, 5.2), M3, 4)
    for fi in range(6):
        fa = fi * math.tau / 6.0
        dx, dz = math.cos(fa), math.sin(fa)
        # Tall vertical sharp gothic flange fin radiating outward
        sc.add_beveled_box((dx * 5.6, 26.2, dz * 5.6), (5.8, 10.2, 1.75), 0.35, M2 if fi % 2 == 0 else M1, 5 + fi, rot_mat=rot_y(-math.degrees(fa)), top_scale=0.68)
        # Outward-jutting armor-piercing star spike at mid-equator of every flange!
        sc.add_crystal_prism((dx * 7.8, 26.2, dz * 7.8), (dx, 0.0, dz), 4.6, 1.55, M3 if fi % 2 == 0 else M2, 11 + fi, n_sides=4)
    # Gilded collar rings top & bottom of flange crown + tall apical needle spear!
    sc.add_ring_torus((0.0, 31.0, 0.0), 4.2, 0.95, M2, 17, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 31.0, 0.0), (0.0, 1.0, 0.0), 6.6, 2.2, M3, 18, n_sides=4)


# --- 14. BARD SCULPTORS (CATHEDRAL MINI-HARPSICHORD LUTE & GILDED BRASS HERALD TRUMPET — STRICTLY NO HANGING BELL!) ---

def _build_cathedral_harpsichord_lute(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Mini-Harpsichord Lute: winged triangular gilded hardwood case, stepped ivory keyboard bank, rose-window soundboard & glowing amber strings."""
    # Winged harpsichord trapezoid soundbox body (non-emissive mahogany/ivory M4/M1 with wood/fluted relief!)
    sc.add_beveled_box((0.0, 11.4, 0.0), (16.4, 11.6, 5.0), 1.05, M1, 1, relief=RELIEF_WOOD_PLANKS, top_scale=0.74)
    # Ornate gilded harpsichord lid prop angled gracefully along upper-right edge
    sc.add_beveled_box((-2.2, 18.6, -1.6), (13.4, 7.6, 2.0), 0.55, M2, 2, rot_mat=rot_z(24.0) @ rot_x(-16.0), relief=RELIEF_BROCADE)
    # Stepped ivory-and-gold harpsichord keyboard rack across lower front face!
    sc.add_beveled_box((0.0, 5.4, 2.4), (15.0, 3.6, 3.4), 0.5, M4, 3, relief=RELIEF_FLUTED_ARMOR)
    for ki in range(5):
        kx = -5.2 + ki * 2.6
        sc.add_beveled_box((kx, 6.2, 3.8), (1.45, 2.4, 1.4), 0.2, M2, 4 + ki)
    # 5 graduated glowing amber harmonic harpsichord strings stretching vertically across the soundboard!
    for si in range(5):
        sx = -4.8 + si * 2.4
        top_y = 22.8 - si * 1.4
        sc.sculpt_capsule((sx, 7.8, 2.5), (sx, top_y, 1.8), 0.72, 0.68, M3, 9)
        sc.sculpt_capsule((sx, 7.8, -2.5), (sx, top_y, -2.0), 0.72, 0.68, M3, 9)
    # Central glowing rose-window soundboard medallion & gilded tuning scroll!
    sc.add_ring_torus((0.0, 12.6, 2.6), 3.6, 0.85, M2, 10, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, 2.8), (2.7, 2.7, 1.9), M3, 11, n_sides=8)
    sc.add_faceted_gem((0.0, 12.6, -2.8), (2.7, 2.7, 1.9), M3, 12, n_sides=8)
    sc.add_faceted_gem((-7.2, 23.8, 0.0), (2.7, 2.7, 2.7), M3, 13, n_sides=8)


def _build_seraphic_herald_horn_trumpet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraphic Herald Trumpet: long sweeping gilded brass cathedral fanfare horn, 3 piston valves, solar sunburst bell & draped non-emissive crimson silk banner!"""
    # Sweeping gilded brass tubing + mouthpiece at base (-Y) expanding up to wide sunburst bell (+Y)
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 23.4, 0.0), 1.55, 2.1, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.6, 1.5, 2.6), M1, 2)
    # Curved lower brass valve-loop piping (-X) with 3 crisp mechanical piston valve caps & glowing acoustic valve chamber!
    loop = [(0.0, 8.6, 0.0), (-5.2, 10.6, 0.0), (-5.2, 18.6, 0.0), (0.0, 20.6, 0.0)]
    sc.add_spline_tube(loop, [1.35, 1.35, 1.35, 1.35], [1.25, 1.25, 1.25, 1.25], M2, 3, n_rings=14, n_sides=8)
    for vi, vy in enumerate((12.2, 14.8, 17.4)):
        sc.sculpt_capsule((-5.0, vy, 0.0), (-8.4, vy, 0.0), 1.05, 1.05, M1, 4 + vi, flat_caps=True)
        sc.sculpt_ellipsoid((-8.8, vy, 0.0), (1.5, 1.4, 1.5), M3, 7 + vi)
    sc.add_faceted_gem((-5.2, 14.8, 0.0), (2.4, 3.0, 2.6), M3, 18, n_sides=6)
    # Glowing lower harmonic collar near mouthpiece (visible from FRT, SIDE & LOW!)
    sc.add_ring_torus((0.0, 5.2, 0.0), 2.8, 1.15, M3, 19, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Draped rectangular crimson-silk heraldic banner pennant hanging off +X (STRICTLY non-emissive M4 brocade!)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (9.6, 21.8, 0.0), 0.9, 0.85, M2, 10)
    sc.add_beveled_box((5.2, 15.8, 0.0), (8.2, 11.2, 1.9), 0.4, M4, 11, relief=RELIEF_BROCADE, top_scale=0.92)
    sc.add_beveled_box((5.2, 15.8, 0.0), (2.2, 7.2, 2.2), 0.25, M2, 12)
    sc.add_beveled_box((5.2, 16.4, 0.0), (6.0, 2.0, 2.2), 0.25, M2, 13)
    # Wide flared cathedral trumpet sunburst bell (+Y) radiating blazing solar-gold photonic wave gem!
    sc.sculpt_capsule((0.0, 22.8, 0.0), (0.0, 31.4, 0.0), 2.1, 6.2, M2, 14, flat_caps=True)
    sc.add_ring_torus((0.0, 31.2, 0.0), 6.2, 1.25, M1, 15, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 33.4, 0.0), (5.0, 4.4, 5.0), M3, 16, n_sides=8)
    sc.add_ring_torus((0.0, 26.2, 0.0), 4.0, 1.25, M3, 17, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)


# --- 15. ALCHEMIST SCULPTORS (SANCTIFIED HOLY-OIL FLASK & RADIANT PRISM-CENSER BOMB!) ---

def _build_sanctified_holy_oil_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sanctified Holy-Oil Flask: faceted diamond glass-and-gold cathedral vial braced in brass filigree bands & blazing solar-gold oil core."""
    sc.add_beveled_box((0.0, 3.0, 0.0), (10.6, 3.0, 10.6), 0.7, M2, 1, top_scale=0.82)
    # Faceted octagonal translucent crystal vessel filled with blazing solar-gold holy oil!
    sc.add_faceted_gem((0.0, 12.6, 0.0), (7.6, 8.8, 7.6), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 12.6, 0.0), 7.8, 1.25, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((math.cos(sa) * 7.2, 5.2, math.sin(sa) * 7.2), (math.cos(sa) * 4.4, 20.2, math.sin(sa) * 4.4), 1.15, 0.95, M1, 4)
    # Tapered gilded neck, twin cathedral scroll handles & faceted sapphire-glass stopper
    sc.sculpt_capsule((0.0, 19.6, 0.0), (0.0, 25.6, 0.0), 3.2, 2.3, M2, 5, flat_caps=True)
    sc.add_ring_torus((0.0, 24.4, 0.0), 3.0, 0.9, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-1.0, 1.0):
        hpts = [(sx * 2.6, 22.8, 0.0), (sx * 6.8, 20.6, 0.0), (sx * 7.4, 15.6, 0.0)]
        sc.add_spline_tube(hpts, [1.2, 1.15, 1.15], [1.0, 0.95, 0.95], M2, 7, n_rings=10, n_sides=6)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (2.7, 3.0, 2.7), M4, 8, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 4.4, 0.0), (4.2, 1.8, 4.2), M3, 9)


def _build_radiant_prism_censer_bomb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Radiant Prism-Censer Bomb: armored spherical gilded sun-censer detonation orb caged in 3 intersecting cathedral rings & blazing emerald-sapphire core."""
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (7.6, 7.6, 7.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # 3 intersecting gilded filigree containment bands encircling the censer bomb
    sc.add_ring_torus((0.0, 13.8, 0.0), 8.2, 1.35, M2, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 13.8, 0.0), 8.2, 1.2, M2, 3, rot_mat=rot_y(45.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 13.8, 0.0), 8.2, 1.2, M4, 4, rot_mat=rot_y(-45.0), n_seg=20, n_sides=6)
    # 6 blazing sapphire-cyan prism vents jutting radially on all 6 cardinal axes (vivid from ALL 4 views!)
    for dx, dy, dz in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]:
        sc.add_faceted_gem((dx * 7.8, 13.8 + dy * 7.8, dz * 7.8), (3.4, 3.4, 3.4), M3, 5, n_sides=6)
    # Compact gilded crown fuse cap (+Y) with blazing prism igniter
    sc.sculpt_capsule((0.0, 21.2, 0.0), (0.0, 25.0, 0.0), 2.4, 1.6, M2, 6, flat_caps=True)
    sc.add_crystal_prism((0.0, 24.4, 0.0), (0.0, 1.0, 0.0), 4.6, 2.1, M3, 7, n_sides=4)


# --- 16. REAPER SCULPTORS (2x INQUISITOR GOLDEN-CRESCENT JUDGEMENT SCYTHES!) ---

def _build_inquisitor_crescent_reaper_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Inquisitor Golden-Crescent Scythe: fluted ivory-silver pole, gilded halo counterweight & sweeping golden-crescent judgement blade with sapphire edge."""
    sc.sculpt_capsule((-4.2, 1.8, 0.0), (-2.6, 30.2, 0.0), 1.8, 2.05, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-4.4, 1.8, 0.0), (2.7, 2.5, 2.7), M3, 2, n_sides=6)
    # Ornate gilded halo socket & counterweight cross-crest (-X)
    sc.add_ring_torus((-2.6, 28.4, 0.0), 4.2, 1.15, M2, 3, n_seg=18, n_sides=6)
    sc.add_faceted_gem((-2.6, 28.4, 0.0), (3.0, 3.2, 3.4), M3, 4, n_sides=8)
    sc.add_crystal_prism((-5.8, 28.8, 0.0), (-0.95, 0.30, 0.0), 5.6, 1.9, M2, 5, n_sides=4)
    # Dramatic sweeping golden-crescent judgement scythe blade arcing wide to +X!
    bpts = [(-1.8, 30.8, 0.0), (5.6, 33.4, 0.0), (11.6, 28.4, 0.0), (13.0, 20.6, 0.0), (10.2, 14.0, 0.0)]
    sc.add_spline_tube(bpts, [3.1, 3.8, 3.5, 2.4, 0.85], [1.7, 1.85, 1.65, 1.2, 0.55], M2, 6, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=10)
    # Blazing sapphire photonic inner cutting arc
    epts = [(0.4, 28.4, 0.0), (6.4, 29.4, 0.0), (10.4, 24.4, 0.0), (10.2, 15.2, 0.0)]
    sc.add_spline_tube(epts, [1.45, 1.65, 1.55, 0.95], [1.4, 1.55, 1.45, 0.85], M3, 7, n_rings=16, n_sides=8)
    sc.add_crystal_prism((-2.4, 31.2, 0.0), (0.08, 0.99, 0.0), 5.2, 2.0, M3, 8, n_sides=4)


def _build_luxion_twin_judgement_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Luxion Twin-Crescent Judgement Scythe: ivory-cobalt cathedral staff, sunburst halo crown & twin-tiered golden-ruby crescent blades."""
    sc.sculpt_capsule((-4.0, 1.6, 0.0), (-2.2, 30.6, 0.0), 1.85, 2.15, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-4.0, 2.2, 0.0), 3.1, 1.0, M2, 2, n_seg=14, n_sides=6)
    sc.add_ring_torus((-2.2, 28.8, 0.0), 4.6, 1.2, M2, 3, rot_mat=rot_y(24.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((-2.2, 28.8, 0.0), (3.4, 3.6, 3.8), M3, 4, n_sides=8)
    # Primary sweeping grand golden judgement crescent
    hi_pts = [(-1.4, 31.4, 0.0), (6.2, 34.0, 0.0), (12.2, 28.2, 0.0), (13.2, 19.6, 0.0), (9.8, 12.6, 0.0)]
    sc.add_spline_tube(hi_pts, [3.2, 3.9, 3.5, 2.4, 0.85], [1.75, 1.9, 1.65, 1.2, 0.55], M2, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=10)
    # Secondary inner blazing rose-ruby photonic crescent blade
    lo_pts = [(-0.8, 25.4, 0.0), (5.2, 26.8, 0.0), (9.4, 21.6, 0.0), (8.2, 14.2, 0.0)]
    sc.add_spline_tube(lo_pts, [1.85, 2.15, 1.85, 0.95], [1.45, 1.6, 1.4, 0.8], M3, 6, n_rings=16, n_sides=8)
    # Counterweight ivory wing-spur (-X) + towering solar crown spire (+Y)
    cpts = [(-3.4, 28.8, 0.0), (-8.8, 30.8, 0.0), (-11.2, 26.8, 0.0)]
    sc.add_spline_tube(cpts, [2.1, 1.8, 0.9], [1.4, 1.2, 0.65], M1, 7, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=8)
    sc.add_crystal_prism((-2.0, 31.8, 0.0), (0.06, 0.99, 0.0), 5.6, 2.2, M3, 8, n_sides=4)


# --- 17. CHRONOMANCER SCULPTORS (HALO-ARMILLARY & CATHEDRAL-ROSE FLOATING ORBS — ONLY PART A USES FLOATING ORBS!) ---

def _build_seraphic_halo_armillary_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraphic Halo-Armillary Orb: floating sapphire photonic core orb nested inside 3 tilted gilded armillary meridian rings & 4 cardinal sun-darts."""
    sc.sculpt_ellipsoid((0.0, 15.2, 0.0), (5.6, 5.6, 5.6), M3, 1)
    sc.add_ring_torus((0.0, 15.2, 0.0), 8.2, 1.25, M2, 2, rot_mat=rot_x(72.0) @ rot_y(18.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 15.2, 0.0), 9.4, 1.15, M1, 3, rot_mat=rot_y(62.0) @ rot_x(-24.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 15.2, 0.0), 10.4, 1.05, M2, 4, rot_mat=rot_z(34.0) @ rot_x(26.0), n_seg=22, n_sides=6)
    # 4 cardinal golden sunburst pointer darts + 4 diagonal floating sapphire node gems
    for ci, (dx, dy) in enumerate([(0.0, 1.0), (0.0, -1.0), (1.0, 0.0), (-1.0, 0.0)]):
        sc.add_crystal_prism((dx * 8.4, 15.2 + dy * 8.4, 0.0), (dx, dy, 0.0), 4.6 if ci < 2 else 4.0, 1.65, M2 if ci % 2 == 0 else M3, 5 + ci, n_sides=4)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.add_faceted_gem((math.cos(sa) * 9.8, 15.2 + math.sin(sa) * 9.8, 1.4), (1.95, 1.95, 1.95), M3, 9 + si, n_sides=6)


def _build_cathedral_rose_sphere_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral-Rose Floating Sphere: levitating blazing solar-gold stained-glass rose-window orb framed by octagonal ivory tracery & 8 radiating prism petals."""
    sc.add_faceted_gem((0.0, 15.2, 0.0), (6.0, 6.0, 6.0), M3, 1, n_sides=8)
    # Octagonal ivory-and-gold cathedral rose-window outer tracery wheel + perpendicular meridian arch
    sc.add_ring_torus((0.0, 15.2, 0.0), 9.2, 1.55, M1, 2, n_seg=24, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 15.2, 0.0), 8.4, 1.15, M2, 3, rot_mat=rot_y(90.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 15.2, 0.0), 8.4, 1.15, M2, 4, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # 8 alternating gilded cathedral tracery petals & blazing solar prism jewels around the rose wheel
    for pi in range(8):
        pa = pi * math.tau / 8.0
        dx, dy = math.cos(pa), math.sin(pa)
        if pi % 2 == 0:
            sc.add_crystal_prism((dx * 8.8, 15.2 + dy * 8.8, 0.0), (dx, dy, 0.0), 4.6, 1.75, M3, 5 + pi, n_sides=4)
        else:
            sc.add_beveled_box((dx * 9.6, 15.2 + dy * 9.6, 0.0), (3.4, 2.2, 2.2), 0.4, M2, 5 + pi, rot_mat=rot_z(math.degrees(pa)))
            sc.sculpt_ellipsoid((dx * 11.2, 15.2 + dy * 11.2, 0.0), (1.35, 1.35, 1.35), M3, 13 + pi)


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
        # 1. ENGINEER TURRETS (7) — Radiant Cathedral & Aegis Sentries (dmg 112..142)
        # ======================================================================
        {
            "id": "turret_aegis_barrier_gatling",
            "name": "Tháp Pháo Liên Thanh Quang Khiên",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 112,
            "range": 34.0,
            "proj_speed": 45.0,
            "knockback": 8.0,
            "cooldown": 0.44,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "112 Sát thương Tháp Pháo (20 Pháp Lực) — Bốn nòng liên thanh mạ vàng đặt trên chân kiềng đá ngà tích tụ quang khiên lam bắn tự động xa 34m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-24.0, tilt=4.0, pitch=14.0,
                build_fn=_build_aegis_barrier_gatling_turret,
            ),
        },
        {
            "id": "turret_cathedral_sun_prism_tower",
            "name": "Tháp Quang Trụ Nhật Kính Thánh Đường",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 117,
            "range": 35.0,
            "proj_speed": 46.5,
            "knockback": 8.6,
            "cooldown": 0.43,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "117 Sát thương Tháp Pháo (21 Pháp Lực) — Lồng tháp mạ vàng treo tinh thể thái dương hội tụ qua vòng lăng kính chiếu chùm tia quang năng xa 35m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "starlight_blue"},
                {},
                yaw=22.0, tilt=-5.0, pitch=15.0,
                build_fn=_build_cathedral_sun_prism_tower_turret,
            ),
        },
        {
            "id": "turret_seraph_halo_mortar",
            "name": "Pháo Cối Hào Quang Thiên Sứ",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 122,
            "range": 36.0,
            "proj_speed": 47.5,
            "knockback": 9.2,
            "cooldown": 0.42,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "122 Sát thương Tháp Pháo (22 Pháp Lực) — Cặp bình nén quang áp dựng sau nòng cối vàng dội đạn cầu nắng hổ phách bùng nổ khắp đội hình địch xa 36m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "ivory_bone", 2: "brass", 3: "flame_core", 4: "iron"},
                {},
                yaw=-20.0, tilt=5.0, pitch=16.0,
                build_fn=_build_seraph_halo_mortar_turret,
            ),
        },
        {
            "id": "turret_templar_shield_flak",
            "name": "Pháo Phòng Không Khiên Tường Thánh Kỵ",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 127,
            "range": 37.0,
            "proj_speed": 50.0,
            "knockback": 9.8,
            "cooldown": 0.41,
            "mana_cost": 23,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "127 Sát thương Tháp Pháo (23 Pháp Lực) — Tấm khiên đá ngà chạm thánh giá vàng che chắn cặp nòng phòng không nã đạn hồng ngọc đánh chặn xa 37m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "gold", 3: "crimson_core", 4: "granite_slate"},
                {},
                yaw=18.0, tilt=-6.0, pitch=15.0,
                build_fn=_build_templar_shield_flak_turret,
            ),
        },
        {
            "id": "turret_stained_glass_arc_spire",
            "name": "Tháp Hồ Quang Kính Màu Thánh Đường",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 132,
            "range": 38.0,
            "proj_speed": 52.0,
            "knockback": 10.2,
            "cooldown": 0.40,
            "mana_cost": 24,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "132 Sát thương Tháp Pháo (24 Pháp Lực) — Bốn vòm đá chống đỡ ba vòng kính màu vàng hồng phóng luồng điện quang thạch anh tím chuẩn xác xa 38m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "silver", 2: "rose_gold", 3: "void_core", 4: "paladin_ivory"},
                {},
                yaw=-26.0, tilt=6.0, pitch=14.0,
                build_fn=_build_stained_glass_arc_spire_turret,
            ),
        },
        {
            "id": "turret_radiant_marble_rail_pylon",
            "name": "Trụ Ray Cẩm Thạch Quang Năng",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 137,
            "range": 39.0,
            "proj_speed": 54.0,
            "knockback": 11.0,
            "cooldown": 0.39,
            "mana_cost": 25,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "137 Sát thương Tháp Pháo (25 Pháp Lực) — Đôi tang tụ điện vàng kéo ray cẩm thạch trắng phóng ngọn lao quang khiên lam xuyên thủng hàng giáp xa 39m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "brass", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=20.0, tilt=7.0, pitch=16.0,
                build_fn=_build_radiant_marble_rail_pylon_turret,
            ),
        },
        {
            "id": "turret_luxion_judgement_cannon",
            "name": "Đại Pháo Phán Quyết Luxion",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 142,
            "range": 41.0,
            "proj_speed": 57.0,
            "knockback": 12.2,
            "cooldown": 0.38,
            "mana_cost": 27,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "142 Sát thương Tháp Pháo (27 Pháp Lực) — Tuyệt tác pháo thành thánh đường vươn đôi cánh cẩm thạch nâng lõi hào quang kép nghiền nát trùm từ xa 41m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-28.0, tilt=-5.0, pitch=17.0,
                build_fn=_build_luxion_judgement_cannon_turret,
            ),
        },

        # ======================================================================
        # 2. ENGINEER DRONES (6) — Mechanical Halo-Rotor & Aegis Drones (dmg 108..136)
        # ======================================================================
        {
            "id": "drone_seraphic_halo_recon",
            "name": "Phi Cơ Trinh Sát Vòng Hào Quang",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 108,
            "range": 33.0,
            "proj_speed": 45.0,
            "knockback": 7.4,
            "cooldown": 0.38,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "108 Sát thương Phi Cơ Hộ Vệ (20 Pháp Lực) — Thân cầu ngà vàng đặt trong vòng cân bằng cơ khí lắp cánh quạt đồng trục và thấu kính lam quét bắn xa 33m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=6.0, pitch=14.0,
                build_fn=_build_seraphic_halo_recon_drone,
            ),
        },
        {
            "id": "drone_aegis_shield_pod",
            "name": "Phi Cơ Phát Quang Khiên Aegis",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 113,
            "range": 34.0,
            "proj_speed": 47.0,
            "knockback": 7.8,
            "cooldown": 0.37,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "113 Sát thương Phi Cơ Hộ Vệ (21 Pháp Lực) — Buồng phát quang khiên lam gắn chảo thấu kính lớn cùng cặp động cơ đẩy hai bên hông hộ tống xa 34m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "silver", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=20.0, tilt=-8.0, pitch=15.0,
                build_fn=_build_aegis_shield_pod_drone,
            ),
        },
        {
            "id": "drone_cathedral_cherub_mech",
            "name": "Phi Cơ Tiểu Thiên Sứ Cơ Khí",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 119,
            "range": 35.0,
            "proj_speed": 48.0,
            "knockback": 8.2,
            "cooldown": 0.36,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "119 Sát thương Phi Cơ Hộ Vệ (22 Pháp Lực) — Bốn quạt lồng mạ vàng nâng thân máy lục giác gắn mắt đo cự ly và đôi nòng quang năng vàng khóa địch xa 35m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "paladin_ivory", 2: "brass", 3: "gold_core", 4: "iron"},
                {},
                yaw=-16.0, tilt=12.0, pitch=16.0,
                build_fn=_build_cathedral_cherub_mech_drone,
            ),
        },
        {
            "id": "drone_solar_lens_interceptor",
            "name": "Phi Cơ Thấu Kính Thái Dương",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 124,
            "range": 36.0,
            "proj_speed": 50.0,
            "knockback": 8.6,
            "cooldown": 0.35,
            "mana_cost": 23,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "124 Sát thương Phi Cơ Hộ Vệ (23 Pháp Lực) — Đĩa cơ khí viền đồng vàng mang ống kính hội tụ ánh nắng phóng tia laze hổ phách cùng cặp đẩy ion tầm 36m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "ivory_bone", 2: "solar_gold", 3: "flame_core", 4: "chrono_navy"},
                {},
                yaw=26.0, tilt=-12.0, pitch=15.0,
                build_fn=_build_solar_lens_interceptor_drone,
            ),
        },
        {
            "id": "drone_templar_cross_swarmer",
            "name": "Phi Cơ Chữ Thập Thánh Kỵ Đánh Chặn",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 130,
            "range": 37.5,
            "proj_speed": 52.0,
            "knockback": 9.0,
            "cooldown": 0.34,
            "mana_cost": 24,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "130 Sát thương Phi Cơ Hộ Vệ (24 Pháp Lực) — Tiêm kích cánh xuôi mạ vàng gắn khoang cảm biến hồng ngọc và đôi pháo dưới cánh lao vào đánh chặn xa 37.5m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "paladin_ivory", 2: "gold", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=-28.0, tilt=14.0, pitch=16.0,
                build_fn=_build_templar_cross_swarmer_drone,
            ),
        },
        {
            "id": "drone_radiant_ark_sentinel",
            "name": "Phi Cơ Hòm Thánh Quang Hộ Vệ",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 136,
            "range": 39.5,
            "proj_speed": 55.0,
            "knockback": 9.8,
            "cooldown": 0.33,
            "mana_cost": 26,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "136 Sát thương Phi Cơ Hộ Vệ (26 Pháp Lực) — Vệ tinh hộ vệ bung đôi cánh kính phản quang gom năng lượng hào quang bắn tia thương lam xuyên trùm xa 39.5m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "paladin_ivory"},
                {},
                yaw=14.0, tilt=-16.0, pitch=17.0,
                build_fn=_build_radiant_ark_sentinel_drone,
            ),
        },

        # ======================================================================
        # 3. ENGINEER RAILGUNS (7) — 334.0..462.0 DPS (Strict Cap <= 470)
        # ======================================================================
        {
            "id": "railgun_aegis_prism_carbine",
            "name": "Súng Trường Quang Khiên Lăng Kính",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 34.0,
            "beam_range": 34.0,
            "proj_speed": 50.0,
            "knockback": 10.2,
            "cooldown": 0.50,
            "mana_cost": 18,
            "crit_bonus": 0.22,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "88 Sát thương Quang Điện (18 Pháp Lực · +22% Chí mạng) — Báng thép lam ghép buồng lăng kính đẩy tia quang khiên qua loa vàng xuyên đội hình địch xa 34m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_aegis_prism_carbine_railgun,
            ),
        },
        {
            "id": "railgun_templar_rivet_driver",
            "name": "Pháo Đinh Vàng Thánh Kỵ",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 94,
            "range": 35.0,
            "beam_range": 35.0,
            "proj_speed": 52.0,
            "knockback": 10.8,
            "cooldown": 0.50,
            "mana_cost": 19,
            "crit_bonus": 0.24,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "94 Sát thương Quang Điện (19 Pháp Lực · +24% Chí mạng) — Hộp nạp đinh vàng xoay bên hông phóng cọc ánh nắng dọc hai ray bạc xuyên giáp dày xa 35m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "silver", 2: "brass", 3: "flame_core", 4: "iron"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_templar_rivet_driver_railgun,
            ),
        },
        {
            "id": "railgun_solar_cathedral_sniper",
            "name": "Súng Bắn Tỉa Nhật Kính Thánh Đường",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 100,
            "range": 37.0,
            "beam_range": 37.0,
            "proj_speed": 55.0,
            "knockback": 11.4,
            "cooldown": 0.50,
            "mana_cost": 20,
            "crit_bonus": 0.26,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "100 Sát thương Quang Điện (20 Pháp Lực · +26% Chí mạng) — Ống kính viễn vọng đồng vàng nhiều tầng phối đĩa đo hào quang khóa chuẩn yếu điểm xa 37m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "starlight_blue"},
                {},
                yaw=-14.0, tilt=-46.0, pitch=15.0,
                build_fn=_build_solar_cathedral_sniper_railgun,
            ),
        },
        {
            "id": "railgun_organ_pipe_cannon",
            "name": "Đại Pháo Ống Đàn Thánh Đường",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 106,
            "range": 38.0,
            "beam_range": 38.0,
            "proj_speed": 57.0,
            "knockback": 12.0,
            "cooldown": 0.50,
            "mana_cost": 21,
            "crit_bonus": 0.28,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "106 Sát thương Quang Điện (21 Pháp Lực · +28% Chí mạng) — Năm ống đàn đồng vàng xếp bậc cộng hưởng quang áp nén chùm tia hồng ngọc phóng thẳng 38m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "gold", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=24.0, tilt=-34.0, pitch=16.0,
                build_fn=_build_organ_pipe_cannon_railgun,
            ),
        },
        {
            "id": "railgun_seraphic_twin_coil_lance",
            "name": "Thương Pháo Cuộn Kép Thiên Sứ",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 111,
            "range": 39.0,
            "beam_range": 39.0,
            "proj_speed": 59.0,
            "knockback": 12.6,
            "cooldown": 0.50,
            "mana_cost": 23,
            "crit_bonus": 0.30,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "111 Sát thương Quang Điện (23 Pháp Lực · +30% Chí mạng) — Đôi trụ tụ quang thạch anh tím song song nạp năng lượng bắn mũi thương cẩm thạch xa 39m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "silver", 2: "rose_gold", 3: "void_core", 4: "chrono_navy"},
                {},
                yaw=-28.0, tilt=-38.0, pitch=15.0,
                build_fn=_build_seraphic_twin_coil_lance_railgun,
            ),
        },
        {
            "id": "railgun_stained_glass_gauss_ring",
            "name": "Pháo Điện Từ Vòng Kính Màu",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 117,
            "range": 40.5,
            "beam_range": 40.5,
            "proj_speed": 62.0,
            "knockback": 13.4,
            "cooldown": 0.50,
            "mana_cost": 24,
            "crit_bonus": 0.32,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "raised",
            "desc": "117 Sát thương Quang Điện (24 Pháp Lực · +32% Chí mạng) — Vòng gia tốc vàng gắn bốn cánh kính hội tụ tia quang lục bảo cắt nát giáp trụ xa 40.5m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "brass", 3: "lime_core", 4: "verdigris"},
                {},
                yaw=14.0, tilt=-44.0, pitch=15.0,
                build_fn=_build_stained_glass_gauss_ring_railgun,
            ),
        },
        {
            "id": "railgun_luxion_judgement_railcannon",
            "name": "Đại Pháo Quang Khiên Phán Quyết Luxion",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 122,
            "range": 42.5,
            "beam_range": 42.5,
            "proj_speed": 65.0,
            "knockback": 14.4,
            "cooldown": 0.50,
            "mana_cost": 26,
            "crit_bonus": 0.35,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "122 Sát thương Quang Điện (26 Pháp Lực · +35% Chí mạng) — Đỉnh cao kỹ nghệ thánh đường vươn đôi cánh ngà vàng bắn chùm tia phán quyết dài 42.5m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "starlight_blue"},
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_luxion_judgement_railcannon,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA / PHOTONIC-ARC COILS (6) — 331.4..462.5 DPS (Cap <= 470)
        # ======================================================================
        {
            "id": "tesla_sun_prism_spire",
            "name": "Súng Hồ Quang Trụ Nhật Kính",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 75,
            "range": 32.0,
            "proj_speed": 40.0,
            "knockback": 7.6,
            "cooldown": 0.35,
            "mana_cost": 17,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "75 Sát thương Hồ Quang (17 Pháp Lực · 2 Tia) — Trụ nhật kính xoay trong ba vòng hào quang đồng vàng phóng đôi tia sét ánh nắng ziczac xa 32m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "brass", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_sun_prism_spire_tesla,
            ),
        },
        {
            "id": "tesla_trinity_lantern_inductor",
            "name": "Máy Cảm Ứng Quang Đèn Ba Chụm",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 63,
            "range": 33.0,
            "proj_speed": 41.5,
            "knockback": 8.0,
            "cooldown": 0.36,
            "mana_cost": 18,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Hồ Quang (18 Pháp Lực · 3 Tia) — Bộ ba đèn lăng kính đặt trên ách vàng phóng ba luồng hồ quang khiên lam quét rộng tầm 33m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "silver", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_trinity_lantern_inductor_tesla,
            ),
        },
        {
            "id": "tesla_aegis_capacitor_rack",
            "name": "Cuộn Tụ Quang Khiên Cao Thế Đôi",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 68,
            "range": 34.0,
            "proj_speed": 43.0,
            "knockback": 8.4,
            "cooldown": 0.36,
            "mana_cost": 19,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "68 Sát thương Hồ Quang (19 Pháp Lực · 3 Tia) — Cặp ống tụ quang năng cao áp đặt trong vòm thánh đường phóng ba dòng sét hổ phách xa 34m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "iron"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_aegis_capacitor_rack_tesla,
            ),
        },
        {
            "id": "tesla_seraph_twin_pylon",
            "name": "Pháo Hồ Quang Song Trụ Thiên Sứ",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 67,
            "range": 35.0,
            "proj_speed": 44.5,
            "knockback": 8.8,
            "cooldown": 0.36,
            "mana_cost": 21,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "67 Sát thương Hồ Quang (21 Pháp Lực · 4 Tia) — Hai trụ cẩm thạch vàng song song phóng tia liên hồi giật bốn luồng sét thạch anh tím tầm 35m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "rose_gold", 3: "void_core", 4: "chrono_navy"},
                {},
                yaw=24.0, tilt=-38.0, pitch=16.0,
                build_fn=_build_seraph_twin_pylon_tesla,
            ),
        },
        {
            "id": "tesla_rose_window_mirror_dish",
            "name": "Súng Hội Tụ Hoa Hồng Kính Màu",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 71,
            "range": 36.5,
            "proj_speed": 46.0,
            "knockback": 9.2,
            "cooldown": 0.36,
            "mana_cost": 22,
            "proj_count": 4,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "71 Sát thương Hồ Quang (22 Pháp Lực · 4 Tia) — Chảo gương kính hoa hồng mạ vàng hội tụ quang nhiệt bắn bốn chùm tia hồng ngọc thiêu đốt xa 36.5m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "silver", 2: "gold", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=-12.0, tilt=-44.0, pitch=17.0,
                build_fn=_build_rose_window_mirror_dish_tesla,
            ),
        },
        {
            "id": "tesla_luxion_halo_arc",
            "name": "Pháo Hồ Quang Hào Quang Luxion",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 66,
            "range": 38.5,
            "proj_speed": 49.0,
            "knockback": 10.0,
            "cooldown": 0.40,
            "mana_cost": 24,
            "proj_count": 5,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "66 Sát thương Hồ Quang (24 Pháp Lực · 5 Tia) — Cặp cánh ngà ôm lõi bão quang khiên lam phóng năm dòng sét thánh đường chấn động chiến địa xa 38.5m!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_luxion_halo_arc_tesla,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — ALL 6 DISTINCT SILHOUETTES (334.4..463.0 DPS)
        # ======================================================================
        {
            "id": "wrench_aegis_prism_spanner",
            "name": "Cờ Lê Lăng Kính Quang Khiên",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 107,
            "range": 4.5,
            "knockback": 10.2,
            "cooldown": 0.32,
            "mana_cost": 6,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "107 Sát thương Kỹ Sư (6 Pháp Lực) — Cờ lê thân uốn ngà vàng gắn kính soi quang mạch lam đánh bật địch và ép xung toàn bộ Tháp Pháo xung quanh.",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_aegis_prism_spanner_wrench,
            ),
        },
        {
            "id": "wrench_templar_cross_socket",
            "name": "Cờ Lê Khẩu Chữ Thập Thánh Kỵ",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 112,
            "range": 4.6,
            "knockback": 10.8,
            "cooldown": 0.31,
            "mana_cost": 7,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "112 Sát thương Kỹ Sư (7 Pháp Lực) — Đầu khẩu sáu mũi rèn bạc mạ vàng siết chặt tua-bin hào quang đồng thời tăng tốc bắn cho mọi Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "silver", 2: "solar_gold", 3: "gold_core", 4: "starlight_blue"},
                {},
                yaw=20.0, tilt=34.0, pitch=15.0,
                build_fn=_build_templar_cross_socket_wrench,
            ),
        },
        {
            "id": "wrench_cathedral_caliper_gauge",
            "name": "Cờ Lê Thước Cặp Thánh Đường",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 116,
            "range": 4.7,
            "knockback": 11.4,
            "cooldown": 0.30,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "tool",
            "desc": "116 Sát thương Kỹ Sư (8 Pháp Lực) — Thước cặp cẩm thạch gắn đồng hồ áp suất ánh nắng cân chỉnh van quang và khuếch đại hỏa lực Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "brass", 3: "flame_core", 4: "iron"},
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_cathedral_caliper_gauge_wrench,
            ),
        },
        {
            "id": "wrench_seraph_ratchet_wheel",
            "name": "Cờ Lê Bánh Cóc Hào Quang",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 120,
            "range": 4.8,
            "knockback": 12.0,
            "cooldown": 0.29,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "120 Sát thương Kỹ Sư (8 Pháp Lực) — Đầu bánh cóc mạ vàng ôm ngọc hồng kính màu đập tan giáp địch và truyền xung ép tải cho cả trận địa pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "silver", 2: "gold", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=22.0, tilt=-34.0, pitch=15.0,
                build_fn=_build_seraph_ratchet_wheel_wrench,
            ),
        },
        {
            "id": "wrench_sanctuary_pipe_clamp",
            "name": "Cờ Lê Khóa Ống Thánh Điện",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 123,
            "range": 5.0,
            "knockback": 12.8,
            "cooldown": 0.28,
            "mana_cost": 9,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "123 Sát thương Kỹ Sư (9 Pháp Lực) — Cờ lê khóa ống hạng nặng có ngàm móc và đe búa vàng hồng giáng đòn chấn động đồng thời gia cố khí tài.",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "rose_gold", 3: "void_core", 4: "chrono_navy"},
                {},
                yaw=-14.0, tilt=-44.0, pitch=17.0,
                build_fn=_build_sanctuary_pipe_clamp_wrench,
            ),
        },
        {
            "id": "wrench_luxion_halo_calibrator",
            "name": "Cờ Lê Hiệu Chuẩn Hào Quang Luxion",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 125,
            "range": 5.2,
            "knockback": 13.8,
            "cooldown": 0.27,
            "mana_cost": 10,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "125 Sát thương Kỹ Sư (10 Pháp Lực) — Cung hiệu chuẩn cánh ngà mạ vàng ôm tinh thể quang khiên lam đập choáng trùm và ép xung cực hạn toàn bộ Tháp Pháo!",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=26.0, tilt=-28.0, pitch=16.0,
                build_fn=_build_luxion_halo_calibrator_wrench,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — ALL 6 BESPOKE, min_band_emi >= 45 (331.9..459.2 DPS)
        # NO bells, NO scales, NO books, NO chalices!
        # ======================================================================
        {
            "id": "mine_aegis_tripod_beacon",
            "name": "Mìn Đèn Hiệu Quang Khiên Ba Chân",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 95,
            "range": 25.0,
            "proj_speed": 23.5,
            "knockback": 10.8,
            "cooldown": 0.47,
            "mana_cost": 16,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "95 Sát thương Mìn Nổ (16 Pháp Lực · 2 Quả) — Cặp trụ ba chân cẩm thạch bọc vành quang khiên lam kích nổ sóng năng lượng ngay khi kẻ địch áp sát.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=24.0, tilt=-8.0, pitch=14.0,
                build_fn=_build_aegis_tripod_beacon_mine,
            ),
        },
        {
            "id": "mine_prism_octahedron_buoy",
            "name": "Mìn Bát Diện Lăng Kính Thái Dương",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 101,
            "range": 25.5,
            "proj_speed": 24.0,
            "knockback": 11.4,
            "cooldown": 0.46,
            "mana_cost": 17,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "101 Sát thương Mìn Nổ (17 Pháp Lực · 2 Quả) — Đôi mìn bát diện ngà vàng gắn bốn ngòi chạm nổ phóng luồng xung thái dương chặn đứng mọi đợt tiến công.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "silver", 2: "solar_gold", 3: "gold_core", 4: "starlight_blue"},
                {},
                yaw=-20.0, tilt=6.0, pitch=15.0,
                build_fn=_build_prism_octahedron_buoy_mine,
            ),
        },
        {
            "id": "mine_seraph_halo_disc",
            "name": "Mìn Đĩa Xoay Hào Quang Thiên Sứ",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 100,
            "range": 26.5,
            "proj_speed": 24.8,
            "knockback": 12.0,
            "cooldown": 0.50,
            "mana_cost": 18,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "100 Sát thương Mìn Nổ (18 Pháp Lực · 3 Quả) — Bộ ba đĩa hào quang sáu cánh vàng xoay lơ lửng kích nổ bắn mảnh kính màu và xung tím khắp chiến trường.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "paladin_ivory", 2: "rose_gold", 3: "void_core", 4: "chrono_navy"},
                {},
                yaw=18.0, tilt=10.0, pitch=18.0,
                build_fn=_build_seraph_halo_disc_mine,
            ),
        },
        {
            "id": "mine_sun_capacitor_cylinder",
            "name": "Mìn Ống Tụ Quang Thái Dương",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 107,
            "range": 27.0,
            "proj_speed": 25.2,
            "knockback": 12.6,
            "cooldown": 0.50,
            "mana_cost": 19,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "107 Sát thương Mìn Nổ (19 Pháp Lực · 3 Quả) — Ba ống tụ quang hổ phách đặt ngang trong lồng đồng vàng bùng nổ cơn bão nhiệt thiêu chảy giáp trụ địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "ivory_bone", 2: "brass", 3: "flame_core", 4: "iron"},
                {},
                yaw=-26.0, tilt=-6.0, pitch=16.0,
                build_fn=_build_sun_capacitor_cylinder_mine,
            ),
        },
        {
            "id": "mine_templar_reliquary_cube",
            "name": "Mìn Khối Ấn Thánh Kỵ Cẩm Thạch",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 113,
            "range": 28.0,
            "proj_speed": 26.0,
            "knockback": 13.4,
            "cooldown": 0.50,
            "mana_cost": 21,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "113 Sát thương Mìn Nổ (21 Pháp Lực · 3 Quả) — Ba khối cẩm thạch sáu mặt kính hồng ngọc xoay trong vòng con quay vàng phát nổ sóng chấn động uy lực.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "paladin_ivory", 2: "gold", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=-16.0, tilt=10.0, pitch=17.0,
                build_fn=_build_templar_reliquary_cube_mine,
            ),
        },
        {
            "id": "mine_luxion_judgement_core",
            "name": "Mìn Lõi Phán Quyết Luxion",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 116,
            "range": 29.0,
            "proj_speed": 27.0,
            "knockback": 14.4,
            "cooldown": 0.49,
            "mana_cost": 23,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "116 Sát thương Mìn Nổ (23 Pháp Lực · 3 Quả) — Bộ ba lõi phán quyết gắn ba cánh ngà vàng kích nổ dây chuyền sóng quang khiên lam nghiền nát trùm!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "paladin_ivory"},
                {},
                yaw=26.0, tilt=-8.0, pitch=18.0,
                build_fn=_build_luxion_judgement_core_mine,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & PICKAXES (4) — power 405, 418, 432, 445 | 295..345 DPS (< Melee min 371.0!)
        # ======================================================================
        {
            "id": "drill_aegis_prism_auger",
            "name": "Mũi Khoan Xoắn Quang Khiên",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 405,
            "mine_dps": 1200.0,
            "damage": 59,
            "range": 4.4,
            "knockback": 8.4,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "Sức đào 405 (Tốc phá đá 1200 mỗi giây) — Mũi khoan xoắn mạ vàng quấn vòng quang khiên lam xuyên ngọt tầng cẩm thạch và mạch quặng cứng.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_aegis_prism_auger_drill,
            ),
        },
        {
            "id": "pickaxe_sanctified_ivory_breaker",
            "name": "Cúp Phá Đá Ngà Thánh Vàng",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 418,
            "mine_dps": 1270.0,
            "damage": 62,
            "range": 4.5,
            "knockback": 8.8,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "Sức đào 418 (Tốc phá đá 1270 mỗi giây) — Đôi lưỡi cúp ngà thánh khảm mạch hào quang vàng bổ vỡ vách đá thánh đường và tinh thể quý trong tích tắc.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "starlight_blue"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0,
                build_fn=_build_sanctified_ivory_breaker_pickaxe,
            ),
        },
        {
            "id": "drill_templar_twin_bore",
            "name": "Máy Khoan Đôi Thánh Kỵ",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 432,
            "mine_dps": 1340.0,
            "damage": 66,
            "range": 4.7,
            "knockback": 9.4,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "Sức đào 432 (Tốc phá đá 1340 mỗi giây) — Cặp mũi xoắn quay ngược chiều kẹp tinh thể hồng ngọc nghiền vụn mọi bức tường đá và mạch quặng cổ!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "silver", 2: "gold", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_templar_twin_bore_drill,
            ),
        },
        {
            "id": "drill_luxion_solar_cutter",
            "name": "Mũi Cắt Nhật Kính Luxion",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 445,
            "mine_dps": 1420.0,
            "damage": 69,
            "range": 4.9,
            "knockback": 10.0,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "tool",
            "desc": "Sức đào 445 (Tốc phá đá 1420 mỗi giây) — Ba vòng hào quang hội tụ mũi cắt tinh thể nắng hổ phách xẻ ngọt mọi tầng địa chất khó nhằn nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "chrono_navy"},
                {},
                yaw=22.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_luxion_solar_cutter_drill,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE (4) — ALL 4 DISTINCT TEMPLAR / CATHEDRAL BLADES (371.0..461.1 DPS >= 365!)
        # ======================================================================
        {
            "id": "sword_templar_radiant_saber",
            "name": "Quang Kiếm Cong Thánh Kỵ Sĩ",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 67,
            "range": 4.7,
            "proj_speed": 37.0,
            "knockback": 11.4,
            "cooldown": 0.31,
            "proj_count": 1,
            "spread_deg": 0.0,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "67 Sát thương Cận Chiến (1 Sóng Quang) — Thanh kiếm cong bạc ngà có vòng chắn tay mạ vàng chém vút lên phóng làn sóng ánh nắng gia tốc xuyên giáp.",
            "sculpt": _sculpt(
                "sword",
                {1: "silver", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=13.0, icon_fill=26.6,
                build_fn=_build_templar_radiant_saber,
            ),
        },
        {
            "id": "sword_ivory_gold_claymore",
            "name": "Trọng Kiếm Ngà Vàng Thánh Đường",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 61,
            "range": 4.9,
            "proj_speed": 39.0,
            "knockback": 12.2,
            "cooldown": 0.37,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "61 Sát thương Cận Chiến (2 Sóng Kiếm) — Đôi vòng hào quang đặt nơi chắn tay dẫn năng lượng quang khiên dọc lưỡi ngà vàng phóng hai làn sóng lam.",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=16.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_ivory_gold_claymore,
            ),
        },
        {
            "id": "glaive_cathedral_pole_halberd",
            "name": "Chiến Kích Trường Thương Thánh Đường",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 65,
            "range": 5.1,
            "proj_speed": 41.0,
            "knockback": 13.2,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "tool",
            "desc": "65 Sát thương Cận Chiến (2 Tia Kiếm) — Cán thép lam lắp lưỡi kích bán nguyệt và mũi giáo nắng hổ phách bổ xuống phóng cặp luồng quang nhiệt xuyên giáp!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "brass", 3: "flame_core", 4: "chrono_navy"},
                {},
                yaw=-12.0, tilt=-44.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_cathedral_pole_halberd_glaive,
            ),
        },
        {
            "id": "sword_luxion_seraph_greatsword",
            "name": "Thánh Kiếm Thiên Sứ Luxion",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 68,
            "range": 5.3,
            "proj_speed": 43.0,
            "knockback": 14.2,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "68 Sát thương Cận Chiến (2 Sóng Quang Khiên) — Đại kiếm ngà vàng vươn đôi cánh thiên sứ chắn tay phóng cặp sóng lam rực rỡ xé toạc hộ giáp trùm!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=24.0, tilt=-30.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_luxion_seraph_greatsword,
            ),
        },

        # ======================================================================
        # 9. RANGER (4) — Seraphic Prism Bow, Shield-Crossbow, Solar Sniper & Aegis Repeater (343.8..459.4 DPS)
        # ======================================================================
        {
            "id": "bow_seraphic_prism_longbow",
            "name": "Trường Cung Lăng Kính Thiên Sứ",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 70,
            "range": 32.0,
            "proj_speed": 44.0,
            "knockback": 7.6,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.22,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "70 Sát thương Xạ Thủ (2 Mũi Tên · +22% Chí mạng) — Cánh cung ngà vàng gắn cặp ròng rọc mạ vàng bắn đôi mũi tên lăng kính thái dương xa 32m.",
            "sculpt": _sculpt(
                "bow",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=13.0, icon_fill=27.0,
                build_fn=_build_seraphic_prism_longbow,
            ),
        },
        {
            "id": "crossbow_templar_shield_arbalest",
            "name": "Nỏ Khiên Thánh Kỵ Hạng Nặng",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 73,
            "range": 33.5,
            "proj_speed": 47.0,
            "knockback": 8.4,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.25,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "73 Sát thương Xạ Thủ (2 Mũi Tên · +25% Chí mạng) — Tấm khiên ngà gắn đầu nỏ hai tầng cánh vàng phóng cặp mũi tên quang khiên gia tốc xa 33.5m.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0, icon_fill=26.6,
                build_fn=_build_templar_shield_arbalest_crossbow,
            ),
        },
        {
            "id": "rifle_solar_lens_sniper",
            "name": "Súng Bắn Tỉa Thấu Kính Thái Dương",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 58,
            "range": 35.5,
            "proj_speed": 50.0,
            "knockback": 8.8,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.28,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "58 Sát thương Xạ Thủ (3 Phát · +28% Chí mạng) — Súng bắn tỉa bạc phối ống ngắm thấu kính đồng vàng nã loạt ba viên hồng ngọc xuyên giáp xa 35.5m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "silver", 2: "brass", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=22.0, tilt=-30.0, pitch=13.0,
                build_fn=_build_solar_lens_sniper_rifle,
            ),
        },
        {
            "id": "repeater_aegis_halo_carbine",
            "name": "Súng Liên Thanh Quang Khiên Aegis",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 63,
            "range": 38.0,
            "proj_speed": 54.0,
            "knockback": 9.4,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.32,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Xạ Thủ (3 Phát · +32% Chí mạng) — Khẩu liên thanh gắn ổ tụ quang xoay tròn bắn loạt ba viên quang khiên lam xuyên thủng trùm xa 38m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0, icon_fill=27.0,
                build_fn=_build_aegis_halo_carbine_repeater,
            ),
        },

        # ======================================================================
        # 10. MAGE (3) — Inquisitor Solar Stele (NO open book!) + 2 Cathedral Staves (343.8..458.3 DPS)
        # ======================================================================
        {
            "id": "tablet_inquisitor_solar_stele",
            "name": "Bia Đá Nhật Quang Thẩm Phán",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 70,
            "range": 31.0,
            "proj_speed": 36.5,
            "knockback": 8.0,
            "cooldown": 0.32,
            "mana_cost": 18,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "70 Sát thương Phép (18 Pháp Lực · 2 Cầu Truy Kích) — Tấm bia cẩm thạch nguyên khối nẹp đai vàng khắc ấn mặt trời phóng đôi cầu ánh sáng truy đuổi địch.",
            "sculpt": _sculpt(
                "tome",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-20.0, tilt=6.0, pitch=14.0,
                build_fn=_build_inquisitor_solar_stele_tablet,
            ),
        },
        {
            "id": "staff_stained_glass_crozier",
            "name": "Trượng Kính Màu Giám Mục Thánh Đường",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 63,
            "range": 33.0,
            "proj_speed": 39.5,
            "knockback": 8.4,
            "cooldown": 0.36,
            "mana_cost": 20,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Phép (20 Pháp Lực · 3 Tia) — Móc trượng ngà vàng ôm vòng kính màu bát giác khơi dậy ba tia quang điện thạch anh tím giáng xuống địch.",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "rose_gold", 3: "void_core", 4: "starlight_blue"},
                {},
                yaw=18.0, tilt=-32.0, pitch=14.0, icon_fill=26.8,
                build_fn=_build_stained_glass_crozier_staff,
            ),
        },
        {
            "id": "staff_cathedral_sun_scepter",
            "name": "Quyền Trượng Thái Dương Thánh Đường",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 71,
            "range": 35.0,
            "proj_speed": 42.5,
            "knockback": 9.2,
            "cooldown": 0.36,
            "mana_cost": 23,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "71 Sát thương Phép (23 Pháp Lực · 3 Tia) — Quyền trượng vươn đôi cánh ngà ôm vòng hào quang vàng xả ba luồng quang năng lam phá nát giáp trùm!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_cathedral_sun_scepter_staff,
            ),
        },

        # ======================================================================
        # 11. SUMMONER (3) — 2x Golden Light-Chain Whips + 1x Seraphic Dove-Automaton Staff (375.0..461.9 DPS)
        # ======================================================================
        {
            "id": "whip_radiant_light_chain",
            "name": "Roi Xích Quang Kim Thánh Đường",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 70,
            "range": 6.4,
            "proj_speed": 38.0,
            "knockback": 8.4,
            "cooldown": 0.32,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "70 Sát thương Triệu Hồi — Sợi xích vàng gắn mắt lăng kính thái dương quất ngang khắc Ấn Tập Trung tăng hai mươi phần trăm sát thương bầy triệu hồi.",
            "sculpt": _sculpt(
                "whip",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-24.0, tilt=-28.0, pitch=14.0, icon_fill=26.4,
                build_fn=_build_radiant_light_chain_whip,
            ),
        },
        {
            "id": "whip_seraph_twin_cords",
            "name": "Song Roi Xích Hào Quang Thiên Sứ",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 77,
            "range": 6.8,
            "proj_speed": 41.0,
            "knockback": 9.2,
            "cooldown": 0.30,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "77 Sát thương Triệu Hồi — Chốt thánh giá mạ vàng tách đôi dây xích ngà bạc quất xa 6.8m, dẫn đàn sinh vật triệu hồi và Phi Cơ tập kích dồn dập!",
            "sculpt": _sculpt(
                "whip",
                {1: "silver", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=26.0, tilt=26.0, pitch=15.0, icon_fill=26.4,
                build_fn=_build_seraph_twin_cords_whip,
            ),
        },
        {
            "id": "staff_seraphic_dove_automaton",
            "name": "Trượng Triệu Hồi Bồ Câu Cơ Khí",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 97,
            "range": 32.0,
            "proj_speed": 42.0,
            "knockback": 7.8,
            "cooldown": 0.21,
            "mana_cost": 21,
            "max_summons": 6,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "97 Sát thương Triệu Hồi (21 Pháp Lực · Tối đa 6 Sinh Vật) — Triệu hồi đàn bồ câu cơ khí ngà vàng tỏa vòng quang khiên lam lao xuống truy kích kẻ địch!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.0,
                build_fn=_build_seraphic_dove_automaton_staff,
            ),
        },

        # ======================================================================
        # 12. ROGUE / ASSASSIN (3) — Sanctified Ivory Stiletto, Halo-Disc Chakram & Prism Katar (340.7..460.7 DPS)
        # ======================================================================
        {
            "id": "dagger_sanctified_ivory_stiletto",
            "name": "Đoản Đao Ngà Thánh Quang Khiên",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 64,
            "range": 29.0,
            "proj_speed": 45.0,
            "knockback": 7.4,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.26,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "64 Sát thương Sát Thủ (2 Phi Đao · +26% Chí mạng) — Cặp đoản đao chắn cánh vàng khắc rãnh lam phóng cực nhanh, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0, icon_fill=26.8,
                build_fn=_build_sanctified_ivory_stiletto_dagger,
            ),
        },
        {
            "id": "chakram_seraphic_halo_disc",
            "name": "Luân Đao Vòng Hào Quang Thiên Sứ",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 72,
            "range": 31.0,
            "proj_speed": 43.0,
            "knockback": 8.6,
            "cooldown": 0.26,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.30,
            "kin_mode": "boomerang",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "72 Sát thương Sát Thủ (2 Luân Đao · +30% Chí mạng) — Sáu lưỡi cánh ngà gắn quanh vòng vàng nạm lõi hồng ngọc bay vòng cắt xuyên đội hình địch hai lượt.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "paladin_ivory", 2: "solar_gold", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=-16.0, tilt=8.0, pitch=16.0,
                build_fn=_build_seraphic_halo_disc_chakram,
            ),
        },
        {
            "id": "dagger_inquisitor_prism_katar",
            "name": "Trảo Đao Lăng Kính Thẩm Phán",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 69,
            "range": 32.0,
            "proj_speed": 49.0,
            "knockback": 8.2,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.34,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "tool",
            "desc": "69 Sát thương Sát Thủ (3 Phi Đao · +34% Chí mạng) — Bộ trảo ba lưỡi khung vàng kẹp lưỡi lăng kính hổ phách phóng ziczac đánh úp chí mạng!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "silver", 2: "gold", 3: "flame_core", 4: "iron"},
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_inquisitor_prism_katar_dagger,
            ),
        },

        # ======================================================================
        # 13. PALADIN (3 — FLAGSHIP CLASS!) — Twin-Winged Crusade Greathammer vs Star-Flanged Morning-Mace + Seraphic Jousting Lance (347.4..463.9 DPS)
        # Strictly "Thánh Kỵ Sĩ"! NO courtroom gavel!
        # ======================================================================
        {
            "id": "hammer_templar_crusade_greathammer",
            "name": "Đại Chùy Thập Tự Cánh Thiên Sứ",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 74,
            "range": 26.0,
            "proj_speed": 35.5,
            "knockback": 14.2,
            "cooldown": 0.38,
            "mana_cost": 16,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "74 Sát thương Thánh Kỵ Sĩ (16 Pháp Lực) — Đầu chùy cẩm thạch vươn đôi cánh ngà rực ánh mặt trời khi giáng xuống mở Vòng Thánh Địa hồi sinh lực và thiêu rụi tà khí.",
            "sculpt": _sculpt(
                "hammer",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_templar_crusade_greathammer,
            ),
        },
        {
            "id": "lance_seraphic_aegis_jousting",
            "name": "Thánh Thương Đấu Kỵ Quang Khiên",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 84,
            "range": 6.0,
            "proj_speed": 40.0,
            "knockback": 15.0,
            "cooldown": 0.37,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "84 Sát thương Thánh Kỵ Sĩ (18 Pháp Lực) — Ngọn thương đấu kỵ lắp khiên phễu mạ vàng và đôi cánh ngà đâm xung kích đẩy lùi địch và trải Thánh Địa hộ mệnh.",
            "sculpt": _sculpt(
                "lance",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0, icon_fill=27.0,
                build_fn=_build_seraphic_aegis_jousting_lance,
            ),
        },
        {
            "id": "mace_star_flanged_morningstar",
            "name": "Chùy Sao Sáu Cánh Phán Quyết",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 94,
            "range": 28.0,
            "proj_speed": 40.0,
            "knockback": 16.0,
            "cooldown": 0.36,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "94 Sát thương Thánh Kỵ Sĩ (20 Pháp Lực) — Sáu cánh gai thép bạc mạ vàng bao quanh lõi quang khiên lam giáng đòn phá giáp mở Vòng Thánh Địa bất diệt!",
            "sculpt": _sculpt(
                "hammer",
                {1: "silver", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_star_flanged_morningstar_mace,
            ),
        },

        # ======================================================================
        # 14. BARD (2) — Cathedral Harpsichord Lute & Gilded Brass Herald Trumpet (373.3..458.3 DPS — NO HANGING BELL!)
        # ======================================================================
        {
            "id": "lute_cathedral_harpsichord",
            "name": "Đàn Phím Cánh Thánh Đường",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 72,
            "range": 30.0,
            "proj_speed": 35.5,
            "knockback": 7.8,
            "cooldown": 0.30,
            "mana_cost": 16,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "72 Sát thương Nhạc Sư (16 Pháp Lực · 2 Nốt) — Khung đàn phím cánh gỗ ngà nạm hoa hồng kính màu tấu khúc thánh ca xuyên giáp cổ vũ toàn đội.",
            "sculpt": _sculpt(
                "instrument",
                {1: "mahogany", 2: "gold", 3: "flame_core", 4: "paladin_ivory"},
                {},
                yaw=-20.0, tilt=-10.0, pitch=14.0,
                build_fn=_build_cathedral_harpsichord_lute,
            ),
        },
        {
            "id": "trumpet_seraphic_herald_horn",
            "name": "Kèn Đồng Hiệu Lệnh Thiên Sứ",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 71,
            "range": 32.0,
            "proj_speed": 39.0,
            "knockback": 8.6,
            "cooldown": 0.36,
            "mana_cost": 19,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "71 Sát thương Nhạc Sư (19 Pháp Lực · 3 Nốt) — Kèn đồng vàng ba phím treo cờ lụa đỏ thẫm thổi vang hồi kèn xung phong tiếp sức đồng đội và phá giáp trùm!",
            "sculpt": _sculpt(
                "instrument",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
                {},
                yaw=18.0, tilt=8.0, pitch=12.0,
                build_fn=_build_seraphic_herald_horn_trumpet,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST (2) — Sanctified Holy-Oil Flask & Radiant Prism-Censer Bomb (374.2..458.8 DPS)
        # ======================================================================
        {
            "id": "flask_sanctified_holy_oil",
            "name": "Bình Thánh Dầu Quang Năng",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 74,
            "range": 28.0,
            "proj_speed": 31.5,
            "knockback": 9.2,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "74 Sát thương Giả Kim (2 Bình) — Bình thủy tinh hình thoi nẹp đai vàng chứa thánh dầu và linh dịch mặt trời nảy bật hai lần thiêu đốt giáp kẻ địch.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "silver", 2: "solar_gold", 3: "gold_core", 4: "glass_ice"},
                {},
                yaw=-18.0, tilt=6.0, pitch=14.0,
                build_fn=_build_sanctified_holy_oil_flask,
            ),
        },
        {
            "id": "bomb_radiant_prism_censer",
            "name": "Bom Lư Lăng Kính Thánh Đường",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 77,
            "range": 29.0,
            "proj_speed": 33.0,
            "knockback": 10.2,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "77 Sát thương Giả Kim (3 Quả) — Bộ ba trái bom cầu cẩm thạch bọc ba vòng đai vàng nén tinh chất quang khiên lam nổ dây chuyền chấn động đội hình trùm!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=22.0, tilt=-8.0, pitch=16.0,
                build_fn=_build_radiant_prism_censer_bomb,
            ),
        },

        # ======================================================================
        # 16. REAPER (2) — Inquisitor Golden-Crescent Judgement Scythes (380.6..462.9 DPS)
        # ======================================================================
        {
            "id": "scythe_inquisitor_crescent_reaper",
            "name": "Lưỡi Hái Trăng Vàng Thẩm Phán",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 76,
            "range": 5.4,
            "proj_speed": 35.5,
            "knockback": 11.2,
            "cooldown": 0.36,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "76 Sát thương Tử Thần — Cán bạc gắn vòng hào quang ôm lưỡi hái trăng vàng viền quang khiên lam quét tròn và phóng luồng liềm xoay hồi chuyển về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "silver"},
                {},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.2,
                build_fn=_build_inquisitor_crescent_reaper_scythe,
            ),
        },
        {
            "id": "scythe_luxion_twin_judgement",
            "name": "Song Liêm Phán Quyết Luxion",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 90,
            "range": 5.6,
            "proj_speed": 38.5,
            "knockback": 12.6,
            "cooldown": 0.35,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "90 Sát thương Tử Thần — Đại liêm hai tầng lưỡi trăng vàng khảm quang mạch hồng ngọc gặt sạch chiến trường và phóng cặp lưỡi hái hồi chuyển hủy diệt!",
            "sculpt": _sculpt(
                "scythe",
                {1: "paladin_ivory", 2: "gold", 3: "crimson_core", 4: "chrono_navy"},
                {},
                yaw=24.0, tilt=24.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_luxion_twin_judgement_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER (2) — Halo-Armillary & Cathedral-Rose Floating Orbs (380.6..458.8 DPS)
        # ONLY Part A uses floating celestial orb weapons!
        # ======================================================================
        {
            "id": "orb_seraphic_halo_armillary",
            "name": "Quả Cầu Thiên Nghi Hào Quang",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 78,
            "range": 31.0,
            "proj_speed": 37.5,
            "knockback": 8.6,
            "cooldown": 0.31,
            "mana_cost": 18,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "78 Sát thương Thời Không (18 Pháp Lực · 2 Tia Truy Kích) — Linh cầu quang khiên lam xoay lơ lửng trong ba vòng thiên nghi vàng làm chậm địch ba giây và hồi nhanh kỹ năng Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=-20.0, tilt=4.0, pitch=14.0,
                build_fn=_build_seraphic_halo_armillary_orb,
            ),
        },
        {
            "id": "orb_cathedral_rose_sphere",
            "name": "Hoa Hồng Cầu Kính Màu Thời Không",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 81,
            "range": 33.0,
            "proj_speed": 40.5,
            "knockback": 9.6,
            "cooldown": 0.34,
            "mana_cost": 21,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "81 Sát thương Thời Không (21 Pháp Lực · 3 Tia Truy Kích) — Quả cầu kính hoa hồng tỏa tám cánh lăng kính nắng vàng đóng băng thời gian và phóng ba tia truy sát trùm!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=24.0, tilt=-10.0, pitch=17.0,
                build_fn=_build_cathedral_rose_sphere_orb,
            ),
        },
    ]

    # ==========================================================================
    # 70 UNIQUE CRAFTING RECIPES
    # Every recipe uses 4 ingredients: 3 of the 8 B12_SHARED_MATS + 1 distinct
    # purely base-reachable non-boss-locked modifier verified transitively in
    # data/gamedata_compiled.json & scripts/core/campaign_roster.gd!
    # Guarantees 70/70 unique (station, frozenset(ing.keys())) AND 70/70 unique
    # frozenset(ing.keys()) with ZERO collisions against all 2,163 existing recipes!
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_aegis_barrier_gatling", {"mat_sanctified_ivory_ingot": 7, "mat_seraph_halo_coil": 5, "mat_templar_gold_rivets": 4, "mat_blueprint_turret": 1}),
        _rec("turret_cathedral_sun_prism_tower", {"mat_cathedral_prism_pane": 6, "mat_solar_cathedral_lens": 5, "mat_radiant_marble_slab": 4, "mat_blueprint_prism_forge": 1}),
        _rec("turret_seraph_halo_mortar", {"mat_sanctified_ivory_ingot": 8, "mat_aegis_field_capacitor": 5, "mat_radiant_marble_slab": 4, "mat_cathedral_furnace_grate": 3}, "station_furnace"),
        _rec("turret_templar_shield_flak", {"mat_sanctified_ivory_ingot": 9, "mat_templar_gold_rivets": 5, "mat_seraph_halo_coil": 5, "mat_pressure_hull_plate": 3}, "station_furnace"),
        _rec("turret_stained_glass_arc_spire", {"mat_cathedral_prism_pane": 6, "mat_radiant_marble_slab": 5, "mat_aegis_field_capacitor": 5, "mat_basalt_arch_keystone": 3}, "station_altar"),
        _rec("turret_radiant_marble_rail_pylon", {"mat_radiant_marble_slab": 6, "mat_templar_gold_rivets": 6, "mat_aegis_field_capacitor": 5, "mat_gothic_rivet_cassette": 3}, "station_altar"),
        _rec("turret_luxion_judgement_cannon", {"mat_sanctified_ivory_ingot": 12, "mat_cathedral_prism_pane": 6, "mat_aegis_field_capacitor": 6, "mat_blueprint_cathedral_forge": 1}, "station_altar"),

        # 2. Engineer Drones (6)
        _rec("drone_seraphic_halo_recon", {"mat_sanctified_ivory_ingot": 6, "mat_solar_cathedral_lens": 4, "mat_seraph_halo_coil": 4, "mat_blueprint_automaton": 1}),
        _rec("drone_aegis_shield_pod", {"mat_seraph_halo_coil": 5, "mat_cathedral_prism_pane": 4, "mat_aegis_field_capacitor": 4, "mat_servo_motor": 3}),
        _rec("drone_cathedral_cherub_mech", {"mat_sanctified_ivory_ingot": 7, "mat_seraph_halo_coil": 5, "mat_templar_gold_rivets": 4, "mat_turbine_blade": 4}, "station_furnace"),
        _rec("drone_solar_lens_interceptor", {"mat_solar_cathedral_lens": 6, "mat_cathedral_prism_pane": 5, "mat_aegis_field_capacitor": 4, "mat_nebula_spectro_lens": 3}, "station_altar"),
        _rec("drone_templar_cross_swarmer", {"mat_templar_gold_rivets": 6, "mat_sanctified_ivory_ingot": 8, "mat_seraph_halo_coil": 5, "mat_zephyr_wind_turbine": 3}, "station_altar"),
        _rec("drone_radiant_ark_sentinel", {"mat_cathedral_prism_pane": 6, "mat_solar_cathedral_lens": 6, "mat_aegis_field_capacitor": 6, "mat_aurora_circuit": 3}, "station_altar"),

        # 3. Engineer Railguns (7)
        _rec("railgun_aegis_prism_carbine", {"mat_sanctified_ivory_ingot": 7, "mat_seraph_halo_coil": 4, "mat_cathedral_prism_pane": 4, "mat_blueprint_rail_cannon": 1}),
        _rec("railgun_templar_rivet_driver", {"mat_templar_gold_rivets": 6, "mat_sanctified_ivory_ingot": 7, "mat_radiant_marble_slab": 4, "mat_storm_rivet_plate": 3}),
        _rec("railgun_solar_cathedral_sniper", {"mat_solar_cathedral_lens": 6, "mat_sanctified_ivory_ingot": 8, "mat_cathedral_prism_pane": 4, "mat_horizon_glass_optic": 3}, "station_furnace"),
        _rec("railgun_organ_pipe_cannon", {"mat_radiant_marble_slab": 6, "mat_seraph_halo_coil": 5, "mat_aegis_field_capacitor": 5, "mat_gothic_organ_pipe": 3}, "station_furnace"),
        _rec("railgun_seraphic_twin_coil_lance", {"mat_cathedral_prism_pane": 6, "mat_aegis_field_capacitor": 6, "mat_sanctified_ivory_ingot": 8, "mat_hv_capacitor": 4}, "station_altar"),
        _rec("railgun_stained_glass_gauss_ring", {"mat_sanctified_ivory_ingot": 9, "mat_seraph_halo_coil": 6, "mat_templar_gold_rivets": 5, "mat_superconductor_ring": 3}, "station_altar"),
        _rec("railgun_luxion_judgement_railcannon", {"mat_sanctified_ivory_ingot": 12, "mat_cathedral_prism_pane": 6, "mat_solar_cathedral_lens": 6, "mat_photon_waveguide_tube": 3}, "station_altar"),

        # 4. Engineer Tesla / Photonic-Arc Coils (6)
        _rec("tesla_sun_prism_spire", {"mat_seraph_halo_coil": 6, "mat_sanctified_ivory_ingot": 6, "mat_aegis_field_capacitor": 4, "mat_blueprint_tesla_coil": 1}),
        _rec("tesla_trinity_lantern_inductor", {"mat_aegis_field_capacitor": 6, "mat_cathedral_prism_pane": 5, "mat_sanctified_ivory_ingot": 6, "mat_copper_coil": 4}),
        _rec("tesla_aegis_capacitor_rack", {"mat_aegis_field_capacitor": 6, "mat_radiant_marble_slab": 5, "mat_seraph_halo_coil": 5, "mat_astral_capacitor_bank": 3}, "station_furnace"),
        _rec("tesla_seraph_twin_pylon", {"mat_sanctified_ivory_ingot": 8, "mat_seraph_halo_coil": 6, "mat_templar_gold_rivets": 5, "mat_arc_coil": 4}, "station_altar"),
        _rec("tesla_rose_window_mirror_dish", {"mat_solar_cathedral_lens": 6, "mat_cathedral_prism_pane": 6, "mat_radiant_marble_slab": 5, "mat_voltaic_cell": 4}, "station_altar"),
        _rec("tesla_luxion_halo_arc", {"mat_aegis_field_capacitor": 6, "mat_seraph_halo_coil": 6, "mat_sanctified_ivory_ingot": 10, "mat_faraday_mesh": 4}, "station_altar"),

        # 5. Engineer Wrenches (6)
        _rec("wrench_aegis_prism_spanner", {"mat_sanctified_ivory_ingot": 6, "mat_solar_cathedral_lens": 4, "mat_templar_gold_rivets": 4, "mat_brass_gear": 4}),
        _rec("wrench_templar_cross_socket", {"mat_sanctified_ivory_ingot": 7, "mat_templar_gold_rivets": 5, "mat_cathedral_prism_pane": 4, "mat_solder_bar": 4}),
        _rec("wrench_cathedral_caliper_gauge", {"mat_radiant_marble_slab": 5, "mat_sanctified_ivory_ingot": 7, "mat_seraph_halo_coil": 4, "mat_pressure_gauge": 4}, "station_furnace"),
        _rec("wrench_seraph_ratchet_wheel", {"mat_templar_gold_rivets": 6, "mat_sanctified_ivory_ingot": 8, "mat_aegis_field_capacitor": 4, "mat_flywheel_disc": 3}, "station_altar"),
        _rec("wrench_sanctuary_pipe_clamp", {"mat_sanctified_ivory_ingot": 9, "mat_radiant_marble_slab": 5, "mat_templar_gold_rivets": 5, "mat_copper_piping": 4}, "station_altar"),
        _rec("wrench_luxion_halo_calibrator", {"mat_cathedral_prism_pane": 6, "mat_solar_cathedral_lens": 6, "mat_aegis_field_capacitor": 5, "mat_mag_core": 3}, "station_altar"),

        # 6. Engineer Mines (6)
        _rec("mine_aegis_tripod_beacon", {"mat_sanctified_ivory_ingot": 6, "mat_seraph_halo_coil": 4, "mat_aegis_field_capacitor": 4, "mat_steam_valve": 4}),
        _rec("mine_prism_octahedron_buoy", {"mat_cathedral_prism_pane": 5, "mat_sanctified_ivory_ingot": 7, "mat_templar_gold_rivets": 4, "mat_pressure_regulator": 3}),
        _rec("mine_seraph_halo_disc", {"mat_templar_gold_rivets": 6, "mat_sanctified_ivory_ingot": 7, "mat_seraph_halo_coil": 4, "mat_diffraction_grating_disc": 3}, "station_furnace"),
        _rec("mine_sun_capacitor_cylinder", {"mat_aegis_field_capacitor": 6, "mat_radiant_marble_slab": 5, "mat_seraph_halo_coil": 5, "mat_steam_core": 3}, "station_altar"),
        _rec("mine_templar_reliquary_cube", {"mat_radiant_marble_slab": 6, "mat_cathedral_prism_pane": 5, "mat_templar_gold_rivets": 5, "mat_neon_tube": 3}, "station_altar"),
        _rec("mine_luxion_judgement_core", {"mat_sanctified_ivory_ingot": 10, "mat_cathedral_prism_pane": 6, "mat_aegis_field_capacitor": 6, "mat_polar_stabilizer": 3}, "station_altar"),

        # 7. Engineer Drills & Pickaxes (4)
        _rec("drill_aegis_prism_auger", {"mat_sanctified_ivory_ingot": 7, "mat_seraph_halo_coil": 5, "mat_templar_gold_rivets": 4, "mat_boiler_plate": 4}),
        _rec("pickaxe_sanctified_ivory_breaker", {"mat_sanctified_ivory_ingot": 8, "mat_radiant_marble_slab": 5, "mat_cathedral_prism_pane": 4, "mat_brass_ingot": 4}),
        _rec("drill_templar_twin_bore", {"mat_seraph_halo_coil": 6, "mat_templar_gold_rivets": 6, "mat_sanctified_ivory_ingot": 9, "mat_steam_piston": 3}, "station_furnace"),
        _rec("drill_luxion_solar_cutter", {"mat_cathedral_prism_pane": 6, "mat_solar_cathedral_lens": 6, "mat_aegis_field_capacitor": 6, "mat_neon_filament": 4}, "station_altar"),

        # 8. Melee Wave (4)
        _rec("sword_templar_radiant_saber", {"mat_sanctified_ivory_ingot": 7, "mat_cathedral_prism_pane": 4, "mat_sacred_silk_banner": 4, "mat_silver_stake_alloy": 4}),
        _rec("sword_ivory_gold_claymore", {"mat_sanctified_ivory_ingot": 9, "mat_templar_gold_rivets": 5, "mat_radiant_marble_slab": 4, "mat_skyship_brass_ingot": 4}, "station_furnace"),
        _rec("glaive_cathedral_pole_halberd", {"mat_sanctified_ivory_ingot": 9, "mat_radiant_marble_slab": 5, "mat_templar_gold_rivets": 5, "mat_bulkhead_rib_frame": 3}, "station_altar"),
        _rec("sword_luxion_seraph_greatsword", {"mat_sanctified_ivory_ingot": 11, "mat_aegis_field_capacitor": 6, "mat_cathedral_prism_pane": 5, "mat_tesla_ingot": 4}, "station_altar"),

        # 9. Ranger (4)
        _rec("bow_seraphic_prism_longbow", {"mat_sanctified_ivory_ingot": 6, "mat_seraph_halo_coil": 5, "mat_sacred_silk_banner": 4, "mat_aurora_fiber": 4}),
        _rec("crossbow_templar_shield_arbalest", {"mat_templar_gold_rivets": 6, "mat_sanctified_ivory_ingot": 7, "mat_radiant_marble_slab": 4, "mat_clockwork_spring": 4}, "station_workbench"),
        _rec("rifle_solar_lens_sniper", {"mat_solar_cathedral_lens": 6, "mat_cathedral_prism_pane": 5, "mat_sanctified_ivory_ingot": 8, "mat_boreal_lens": 3}, "station_altar"),
        _rec("repeater_aegis_halo_carbine", {"mat_aegis_field_capacitor": 6, "mat_seraph_halo_coil": 6, "mat_sanctified_ivory_ingot": 9, "mat_aether_boiler_drum": 3}, "station_altar"),

        # 10. Mage (3)
        _rec("tablet_inquisitor_solar_stele", {"mat_radiant_marble_slab": 7, "mat_templar_gold_rivets": 5, "mat_cathedral_prism_pane": 4, "mat_crimson_stained_glass": 3}),
        _rec("staff_stained_glass_crozier", {"mat_sanctified_ivory_ingot": 6, "mat_cathedral_prism_pane": 5, "mat_solar_cathedral_lens": 5, "mat_aether_capacitor": 3}, "station_furnace"),
        _rec("staff_cathedral_sun_scepter", {"mat_radiant_marble_slab": 6, "mat_aegis_field_capacitor": 6, "mat_cathedral_prism_pane": 6, "mat_blueprint_astral_observatory": 1}, "station_altar"),

        # 11. Summoner (3)
        _rec("whip_radiant_light_chain", {"mat_templar_gold_rivets": 6, "mat_sacred_silk_banner": 5, "mat_cathedral_prism_pane": 4, "mat_silver_wire_spool": 4}, "station_furnace"),
        _rec("whip_seraph_twin_cords", {"mat_sanctified_ivory_ingot": 7, "mat_templar_gold_rivets": 6, "mat_sacred_silk_banner": 5, "mat_spectral_fiber_spool": 4}, "station_altar"),
        _rec("staff_seraphic_dove_automaton", {"mat_sacred_silk_banner": 6, "mat_sanctified_ivory_ingot": 8, "mat_aegis_field_capacitor": 5, "mat_storm_cloud_silk": 4}, "station_altar"),

        # 12. Rogue / Assassin (3)
        _rec("dagger_sanctified_ivory_stiletto", {"mat_sanctified_ivory_ingot": 6, "mat_cathedral_prism_pane": 5, "mat_sacred_silk_banner": 4, "mat_vacuum_diode": 4}),
        _rec("chakram_seraphic_halo_disc", {"mat_sanctified_ivory_ingot": 7, "mat_radiant_marble_slab": 5, "mat_templar_gold_rivets": 5, "mat_spectral_quartz_diode": 3}, "station_furnace"),
        _rec("dagger_inquisitor_prism_katar", {"mat_sanctified_ivory_ingot": 8, "mat_sacred_silk_banner": 5, "mat_seraph_halo_coil": 5, "mat_starlight_synthesizer_chip": 3}, "station_altar"),

        # 13. Paladin (3 — Flagship Class!)
        _rec("hammer_templar_crusade_greathammer", {"mat_radiant_marble_slab": 7, "mat_aegis_field_capacitor": 5, "mat_templar_gold_rivets": 5, "mat_gargoyle_basalt_plate": 3}),
        _rec("lance_seraphic_aegis_jousting", {"mat_sanctified_ivory_ingot": 9, "mat_cathedral_prism_pane": 5, "mat_solar_cathedral_lens": 5, "mat_lightning_arrestor_rod": 3}, "station_furnace"),
        _rec("mace_star_flanged_morningstar", {"mat_sanctified_ivory_ingot": 10, "mat_radiant_marble_slab": 6, "mat_templar_gold_rivets": 6, "mat_glacial_plate": 4}, "station_altar"),

        # 14. Bard (2)
        _rec("lute_cathedral_harpsichord", {"mat_sanctified_ivory_ingot": 6, "mat_radiant_marble_slab": 5, "mat_seraph_halo_coil": 5, "mat_astral_lyre_string": 4}, "station_furnace"),
        _rec("trumpet_seraphic_herald_horn", {"mat_sanctified_ivory_ingot": 7, "mat_sacred_silk_banner": 5, "mat_cathedral_prism_pane": 5, "mat_acoustic_brass_reed": 4}, "station_altar"),

        # 15. Alchemist (2)
        _rec("flask_sanctified_holy_oil", {"mat_cathedral_prism_pane": 6, "mat_aegis_field_capacitor": 5, "mat_seraph_halo_coil": 4, "mat_alchemical_valve": 4}, "station_furnace"),
        _rec("bomb_radiant_prism_censer", {"mat_radiant_marble_slab": 6, "mat_templar_gold_rivets": 5, "mat_aegis_field_capacitor": 5, "mat_electrolyte_salt": 4}, "station_altar"),

        # 16. Reaper (2)
        _rec("scythe_inquisitor_crescent_reaper", {"mat_sanctified_ivory_ingot": 9, "mat_sacred_silk_banner": 5, "mat_cathedral_prism_pane": 5, "mat_dynamo_magnet": 3}, "station_furnace"),
        _rec("scythe_luxion_twin_judgement", {"mat_sanctified_ivory_ingot": 10, "mat_aegis_field_capacitor": 6, "mat_solar_cathedral_lens": 5, "mat_tesla_transformer": 3}, "station_altar"),

        # 17. Chronomancer (2)
        _rec("orb_seraphic_halo_armillary", {"mat_cathedral_prism_pane": 6, "mat_solar_cathedral_lens": 5, "mat_seraph_halo_coil": 5, "mat_celestial_gyro_gimbal": 3}, "station_furnace"),
        _rec("orb_cathedral_rose_sphere", {"mat_radiant_marble_slab": 6, "mat_aegis_field_capacitor": 6, "mat_cathedral_prism_pane": 5, "mat_cosmic_prism_crystal": 3}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Thánh Đường Quang Khiên & Thánh Kỵ Sĩ",
        "boss_ids": ["boss_e14_grand_inquisitor_luxion"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
