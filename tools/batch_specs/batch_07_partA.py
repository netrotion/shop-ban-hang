"""Batch 07 — Part A: Kỹ Sư Kim Tự Tháp Thái Dương & Ảo Ảnh Cát Vàng — Weapons & Tools (70 Items + 70 Recipes).

Tier 5 Hardmode | Theme: Egyptian Solar Steampunk, Sandstone Obelisks, Golden Scarab Clockwork,
Amber Sun-Prisms, Lapis-Turquoise Hieroglyphs & Amun-Ra Pyramid Engineering.

Breakdown (EXACTLY 70 unique items + 70 unique crafting recipes):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Solar Obelisk, Scarab Mortar, Helios Mirror, Sandstone Gatling, Pharaoh Sun-Disc, Ankh Arc, Amun-Ra Pyramid | dmg 80..105)
      * engineer_railgun x7 (Obelisk Lance, Scarab Carbine, Helios Mirror Rifle, Mirage Sniper, Lapis Gauss, Pharaoh Ankh, Amun-Ra Cannon | 257.7..384.0 DPS)
      * engineer_drone   x6 (Golden Scarab, Horus Falcon, Canopic Guardian, Mirage Prism, Anubis Seeker, Amun-Ra Solar Eye | dmg 76..100)
      * engineer_tesla   x6 (Amber Sun-Arc, Scarab Voltaic, Lapis Obelisk, Helios Twin-Arc, Mirage Storm, Amun-Ra Solar Dish | 261.1..381.0 DPS)
      * engineer_wrench  x6 (Sandstone Caliper, Sundial Wheel, Scarab Mandible, Ankh Spanner, Obelisk Socket, Amun-Ra Scepter | ALL 6 distinct | 259.4..381.5 DPS)
      * engineer_mine    x6 (Canopic Jar, Scarab Burrow, Amber Cluster, Mirage Prism Pod, Anubis Curse Orb, Amun-Ra Pyramid | 258.3..379.6 DPS)
      * pickaxe          x4 (Mining power 255, 268, 282, 295 desert drills & scarab picks | combat dmg 45..54, 225.0..270.0 DPS < Melee min 285!)
  - 28 Egyptian Solar-Steampunk Multi-Class Weapons (All 10 other classes | 262.5..384.4 DPS):
      * melee_wave x4 (293.5..377.8 DPS >= 285) | ranger x4 | mage x3 | summoner (2x whip + 1x bee) x3
      * rogue x3 | paladin x3 | bard x2 | alchemist x2 | reaper x2 | chronomancer x2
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

# High-contrast Egyptian Solar Steampunk Selective HDR Emissives: (peak_rgb, mid_glow_rgb)
# STRICT ALBEDO-EMISSIVE HUE MATCH: every M3 palette MUST match its exact emissive & glow hue!
EMI_SOLAR_GOLD = ((255, 252, 206), (255, 204, 48))       # matches M3="gold_core"
EMI_HELIOS_AMBER = ((255, 240, 194), (255, 148, 36))     # matches M3="flame_core"
EMI_LAPIS_TURQUOISE = ((216, 255, 252), (44, 232, 246))  # matches M3="cyan_core"
EMI_SCARAB_EMERALD = ((226, 255, 198), (94, 244, 118))   # matches M3="lime_core"
EMI_MIRAGE_QUARTZ = ((255, 224, 246), (248, 92, 186))    # matches M3="magenta_core"
EMI_PHARAOH_RUBY = ((255, 220, 224), (255, 76, 92))      # matches M3="crimson_core"
EMI_ANUBIS_AMETHYST = ((244, 218, 255), (176, 86, 255))  # matches M3="void_core"

# Canonical core-material -> emissive-pair map (guarantees 100% albedo-emissive harmony)
CORE_EMI_MAP: dict[str, tuple[tuple[int, int, int], tuple[int, int, int]]] = {
    "gold_core": EMI_SOLAR_GOLD,
    "flame_core": EMI_HELIOS_AMBER,
    "cyan_core": EMI_LAPIS_TURQUOISE,
    "lime_core": EMI_SCARAB_EMERALD,
    "magenta_core": EMI_MIRAGE_QUARTZ,
    "crimson_core": EMI_PHARAOH_RUBY,
    "void_core": EMI_ANUBIS_AMETHYST,
}


# ==============================================================================
# BESPOKE 3D EGYPTIAN SOLAR-STEAMPUNK SCULPT BUILDERS (40 ICONIC SILHOUETTES)
# ==============================================================================

# --- 1. ENGINEER TURRET SCULPTORS (6 BESPOKE + 1 GATLING) ---

def _build_solar_obelisk_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stepped sandstone pyramid plinth, fluted obelisk housing, blazing pyramidion cap & solar-beam barrel."""
    sc.add_beveled_box((-1.5, 4.2, 0.0), (14.4, 5.0, 12.6), 1.0, M4, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.76)
    sc.add_beveled_box((-1.5, 9.2, 0.0), (10.4, 5.4, 9.4), 0.9, M1, 2, relief=RELIEF_NEMES_STRIPES, top_scale=0.78)
    sc.add_beveled_box((-1.8, 16.4, 0.0), (7.6, 10.2, 7.6), 0.95, M1, 3, relief=RELIEF_NEMES_STRIPES, top_scale=0.68)
    # Glowing hieroglyph vertical conduit inlays & radiant pyramidion apex
    sc.sculpt_capsule((-1.8, 12.0, 3.8), (-1.8, 20.6, 3.0), 1.15, 0.85, M3, 4)
    sc.add_ring_torus((-1.8, 21.8, 0.0), 3.6, 0.95, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((-1.8, 22.0, 0.0), (0.0, 1.0, 0.0), 6.2, 3.2, M3, 6, n_sides=4, tip_frac=0.75)
    # Forward solar focus cannon barrel (+X) with dual golden mirror collars
    sc.sculpt_capsule((1.6, 16.4, 0.0), (11.2, 17.2, 0.0), 2.35, 1.9, M2, 7, flat_caps=True)
    sc.add_ring_torus((6.6, 16.8, 0.0), 2.95, 0.85, M4, 8, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((10.4, 17.1, 0.0), (1.0, 0.08, 0.0), 4.6, 2.2, M3, 9, n_sides=4)


def _build_scarab_mortar_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Brass tripod, domed gilded scarab carapace housing & elevated amber sun-mortar bell."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.50
        sc.sculpt_capsule((math.cos(la) * 8.8, 2.0, math.sin(la) * 7.8), (-1.6, 9.2, 0.0), 1.7, 1.9, M4, 1)
    sc.sculpt_capsule((-1.6, 7.4, 0.0), (-1.6, 13.4, 0.0), 3.9, 3.4, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Armored Scarab beetle elytra shell + glowing amber dorsal capacitor & side vents
    sc.sculpt_ellipsoid((-2.4, 16.4, 0.0), (6.4, 4.8, 5.8), M1, 3, relief=RELIEF_CHITIN)
    for sz in (-4.4, 4.4):
        sc.sculpt_ellipsoid((-3.4, 16.8, sz), (4.6, 3.4, 1.8), M2, 4, relief=RELIEF_CHITIN)
        sc.sculpt_ellipsoid((-2.4, 16.6, sz * 1.24), (2.2, 2.0, 1.5), M3, 9)
    sc.add_faceted_gem((-3.0, 21.4, 0.0), (3.4, 2.8, 3.4), M3, 5, n_sides=6)
    # Wide tilted solar mortar tube pointing +X/+Y with glowing sun-bomb in muzzle
    sc.sculpt_capsule((0.6, 17.0, 0.0), (10.4, 23.2, 0.0), 3.2, 4.2, M4, 6, flat_caps=True)
    sc.add_ring_torus((9.8, 22.8, 0.0), 4.3, 1.15, M2, 7, rot_mat=rot_y(90.0) @ rot_x(-30.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((10.8, 23.4, 0.0), (3.1, 3.2, 3.2), M3, 8)


def _build_helios_mirror_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sandstone pillar base supporting a huge gilded parabolic Helios sun-mirror dish & focusing prism."""
    sc.add_beveled_box((-2.2, 4.0, 0.0), (13.4, 4.6, 11.4), 0.95, M4, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.72)
    sc.sculpt_capsule((-2.2, 6.2, 0.0), (-2.2, 16.2, 0.0), 3.1, 2.6, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Angled giant parabolic solar mirror reflector facing +X
    rm = rot_y(76.0) @ rot_x(-12.0)
    sc.add_ring_torus((-1.0, 18.8, 0.0), 7.6, 1.55, M2, 3, rot_mat=rm, n_seg=20, n_sides=8)
    sc.add_ring_torus((-0.2, 18.8, 0.0), 5.0, 1.15, M1, 4, rot_mat=rm, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-2.4, 18.8, 0.0), (2.8, 6.4, 6.4), M4, 5)
    # 3 golden focal arms holding blazing prism crystal ahead of dish (+X)
    for ai in range(3):
        ang = ai * math.tau / 3.0 + 0.35
        sc.sculpt_capsule((-0.8, 18.8 + math.cos(ang) * 7.0, math.sin(ang) * 7.0), (7.6, 19.8, 0.0), 1.0, 0.75, M2, 6)
    sc.add_faceted_gem((7.6, 19.8, 0.0), (3.4, 3.6, 3.6), M3, 7, n_sides=8)
    sc.add_crystal_prism((9.4, 20.0, 0.0), (1.0, 0.10, 0.0), 4.8, 1.85, M3, 8, n_sides=6)


def _build_pharaoh_sundisc_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pharaoh Nemes-striped plinth, twin bull-horn sun-crown cradling a giant glowing solar-disc cannon."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.6, 2.0, math.sin(la) * 7.6), (-1.2, 9.2, 0.0), 1.75, 1.95, M4, 1)
    sc.add_beveled_box((-1.2, 11.4, 0.0), (9.2, 6.2, 8.6), 1.25, M1, 2, relief=RELIEF_NEMES_STRIPES)
    # Twin curved Hathor/Pharaoh horns embracing giant luminous dorsal sun-disc
    for sz in (-1.0, 1.0):
        hpts = [(-1.4, 14.2, sz * 3.4), (-1.6, 19.6, sz * 6.8), (-1.4, 25.6, sz * 4.4)]
        sc.add_spline_tube(hpts, [1.85, 1.55, 0.85], [1.5, 1.25, 0.7], M2, 3, n_rings=12, n_sides=8)
    sc.add_ring_torus((-1.4, 21.0, 0.0), 4.6, 1.15, M2, 4, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-1.4, 21.0, 0.0), (3.6, 3.8, 3.8), M3, 5)
    # Twin side solar-capacitor drums + wide gilded cannon barrel pointing +X
    sc.sculpt_capsule((2.2, 13.8, 0.0), (11.6, 14.8, 0.0), 2.5, 2.2, M2, 6, flat_caps=True)
    sc.add_ring_torus((8.6, 14.5, 0.0), 3.1, 0.9, M1, 7, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((12.0, 14.9, 0.0), (2.6, 2.6, 2.6), M3, 8, n_sides=6)


def _build_ankh_arc_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stepped golden base crowned by an upright sacred Ankh plasma loop with crackling turquoise arc emitter."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.42
        sc.sculpt_capsule((math.cos(la) * 8.8, 1.8, math.sin(la) * 7.8), (0.0, 8.8, 0.0), 1.7, 1.9, M4, 1)
    sc.add_beveled_box((0.0, 10.6, 0.0), (9.2, 5.6, 8.2), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Upright iconic golden Ankh crossbar + tall sculpted Ankh tear-loop
    sc.add_beveled_box((0.0, 16.4, 0.0), (13.2, 2.8, 3.2), 0.7, M2, 3)
    for sx in (-6.2, 6.2):
        sc.add_faceted_gem((sx, 16.4, 0.0), (2.0, 2.1, 2.1), M3, 4, n_sides=6)
    ankh_pts = [
        (0.0, 17.6, 0.0), (-4.2, 21.8, 0.0), (-3.8, 27.0, 0.0),
        (0.0, 29.8, 0.0), (3.8, 27.0, 0.0), (4.2, 21.8, 0.0), (0.0, 17.6, 0.0),
    ]
    sc.add_spline_tube(ankh_pts, [1.85] * 7, [1.5] * 7, M2, 5, relief=RELIEF_BROCADE, n_rings=24, n_sides=8, cap_start=False, cap_end=False)
    # Suspended blazing turquoise plasma crystal inside the Ankh loop
    sc.add_faceted_gem((0.0, 23.6, 0.0), (3.3, 4.1, 3.0), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 27.4, 0.0), (0.0, 1.0, 0.0), 4.6, 1.75, M3, 7, n_sides=4)


def _build_amunra_pyramid_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Amun-Ra Pyramid Sentinel: stepped golden pyramid, twin Horus wings & floating blazing pyramidion."""
    sc.add_beveled_box((0.0, 5.0, 0.0), (15.4, 6.6, 14.0), 1.15, M1, 1, relief=RELIEF_NEMES_STRIPES, top_scale=0.66)
    sc.add_beveled_box((0.0, 11.4, 0.0), (10.4, 6.6, 9.6), 0.95, M2, 2, relief=RELIEF_BROCADE, top_scale=0.52)
    sc.add_ring_torus((0.0, 15.6, 0.0), 6.2, 1.15, M2, 3, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    # Twin upward-swept gilded Horus falcon wings flanking the levitating apex
    for sx in (-1.0, 1.0):
        wpts = [(sx * 4.4, 12.0, 0.0), (sx * 10.6, 17.8, -0.5), (sx * 11.8, 25.0, -1.0)]
        sc.add_spline_tube(wpts, [2.4, 2.1, 1.0], [1.55, 1.35, 0.7], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 11.4, 25.4, -1.0), (1.7, 1.7, 1.7), M3, 5)
    # Levitating blazing solar pyramidion capstone + radiant eye gem
    sc.add_crystal_prism((0.0, 17.6, 0.0), (0.0, 1.0, 0.0), 11.8, 4.4, M3, 6, n_sides=4, tip_frac=0.78)
    sc.add_faceted_gem((0.0, 11.2, 5.2), (2.9, 3.0, 1.8), M3, 7, n_sides=8)


# --- 2. ENGINEER DRONE SCULPTORS (5 BESPOKE + 1 INTERCEPTOR) ---

def _build_golden_scarab_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mechanical Golden Scarab Beetle Drone: segmented chitin carapace, fanned wings & clasped sun-orb."""
    sc.sculpt_ellipsoid((0.0, 14.6, 0.0), (6.4, 7.6, 4.8), M1, 1, relief=RELIEF_CHITIN)
    sc.add_ring_torus((0.0, 15.2, 0.0), 6.6, 1.1, M2, 2, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    # Glowing emerald-gold dorsal jewel + spread clockwork scarab wings
    sc.add_faceted_gem((0.0, 14.4, 4.5), (3.4, 4.2, 2.0), M3, 3, n_sides=6)
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 4.4, 17.0, 0.0), (sx * 11.0, 21.8, -0.6), (sx * 13.0, 17.6, -1.2)]
        sc.add_spline_tube(w_hi, [2.3, 2.0, 0.95], [1.35, 1.2, 0.6], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w_lo = [(sx * 4.2, 13.4, 0.0), (sx * 9.8, 12.6, -0.8), (sx * 11.4, 9.6, -1.2)]
        sc.add_spline_tube(w_lo, [1.85, 1.55, 0.8], [1.15, 1.0, 0.55], M4, 5, n_rings=10, n_sides=8)
        # Forward twin underslung micro-blaster gun barrels + top spinning mechanical rotor crossbar!
        sc.sculpt_capsule((sx * 4.4, 8.8, 2.2), (sx * 4.4, 5.4, 3.2), 1.25, 0.95, M4, 6)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 25.8, 0.0), 1.25, 1.05, M4, 7)
    sc.sculpt_capsule((-9.8, 25.8, 0.0), (9.8, 25.8, 0.0), 1.15, 1.15, M2, 8)
    sc.sculpt_ellipsoid((0.0, 25.8, 0.0), (2.4, 2.2, 2.4), M3, 9)


def _build_horus_falcon_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Soaring Mechanical Horus Falcon Drone: sweeping golden wing pinions, solar-disc crown & beak visor."""
    sc.sculpt_ellipsoid((0.0, 14.6, 0.0), (5.2, 6.8, 5.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 15.6, 4.8), (3.0, 2.8, 2.2), M3, 2, n_sides=8)
    # Solar disc crown above falcon head
    sc.add_ring_torus((0.0, 23.6, 0.0), 3.9, 1.0, M2, 3, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 23.6, 0.0), (2.7, 2.7, 2.7), M3, 4)
    # Broad heroic upward-sweeping golden falcon wings + fanned tail
    for sx in (-1.0, 1.0):
        for wi, (wy0, wx1, wy1, wr) in enumerate([(16.8, 13.4, 22.8, 2.5), (13.8, 12.0, 15.6, 2.0)]):
            wpts = [(sx * 3.6, wy0, 0.0), (sx * wx1 * 0.62, (wy0 + wy1) * 0.5 + 1.4, -0.6), (sx * wx1, wy1, -1.2)]
            sc.add_spline_tube(wpts, [wr, wr * 0.9, 0.85], [1.4, 1.2, 0.55], M2 if wi == 0 else M1, 5 + wi, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
    for ti in (-1.0, 0.0, 1.0):
        sc.add_crystal_prism((ti * 2.2, 9.0, -0.6), (ti * 0.28, -0.95, -0.15), 6.2, 1.65, M2 if ti != 0 else M3, 8, n_sides=4)


def _build_canopic_guardian_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Floating Canopic Jar Guardian Drone: alabaster-gold urn, jackal-ear stopper, gyro ring & twin emitters."""
    sc.sculpt_capsule((0.0, 6.2, 0.0), (0.0, 18.8, 0.0), 4.4, 6.2, M1, 1, flat_caps=True, relief=RELIEF_NEMES_STRIPES)
    sc.add_ring_torus((0.0, 13.0, 0.0), 9.4, 1.35, M2, 2, rot_mat=rot_x(62.0) @ rot_z(-14.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 5.4), (3.1, 3.6, 2.0), M3, 3, n_sides=6)
    # Ornate jackal-eared canopic lid
    sc.sculpt_ellipsoid((0.0, 20.6, 0.0), (5.0, 3.8, 5.0), M2, 4, relief=RELIEF_BROCADE)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 2.6, 22.8, 0.0), (sx * 0.22, 0.96, 0.0), 6.2, 1.65, M4, 5, n_sides=4)
        # Side floating blaster pods on gyro ring
        sc.sculpt_capsule((sx * 8.6, 11.4, 0.0), (sx * 8.6, 15.0, 4.8), 1.65, 1.25, M4, 6)
        sc.sculpt_ellipsoid((sx * 8.6, 15.4, 5.4), (1.85, 1.85, 1.65), M3, 7)
    sc.add_crystal_prism((0.0, 6.0, 0.0), (0.0, -1.0, 0.0), 4.2, 2.2, M3, 8, n_sides=6)


def _build_anubis_seeker_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Anubis Sand-Seeker Drone: sleek angular jackal-crest armored hull, tall gold ears & amethyst optics."""
    sc.add_beveled_box((0.0, 13.8, 0.0), (9.4, 9.2, 8.6), 1.6, M1, 1, relief=RELIEF_NEMES_STRIPES, top_scale=0.80)
    # Glowing amethyst dual eye optics + central brow gem
    for sx in (-2.6, 2.6):
        sc.sculpt_ellipsoid((sx, 14.8, 4.4), (1.85, 1.35, 1.35), M3, 2)
    sc.add_faceted_gem((0.0, 11.2, 4.5), (2.4, 2.4, 1.6), M3, 3, n_sides=6)
    # Tall dramatic upright Anubis jackal ears edged in gold
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 3.0, 18.0, -0.4), (sx * 0.14, 0.98, 0.0), 10.6, 2.35, M2, 4, n_sides=4)
        # Swept side turbine pods
        sc.sculpt_capsule((sx * 8.2, 11.6, -1.0), (sx * 8.2, 16.0, 4.4), 2.1, 1.5, M4, 5)
        sc.sculpt_ellipsoid((sx * 8.2, 16.4, 4.9), (1.9, 1.9, 1.6), M3, 6)
    sc.add_ring_torus((0.0, 13.8, 0.0), 9.4, 1.15, M2, 7, rot_mat=rot_x(72.0) @ rot_y(16.0), n_seg=20, n_sides=6)
    sc.add_crystal_prism((0.0, 9.0, 0.0), (0.0, -1.0, 0.0), 6.0, 2.3, M3, 8, n_sides=4)


def _build_amunra_eye_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Iconic Eye of Amun-Ra Floating Drone: gilded eye-frame with curled spiral flourish & radiant solar iris."""
    # Sweeping upper & lower gilded Eye-of-Horus frame arcs
    upper = [(-11.2, 16.6, 0.0), (-5.6, 22.8, 0.0), (0.0, 24.4, 0.0), (5.6, 22.8, 0.0), (11.2, 16.6, 0.0)]
    lower = [(-10.8, 16.2, 0.0), (-5.2, 11.2, 0.0), (0.0, 10.2, 0.0), (5.2, 11.2, 0.0), (10.8, 16.2, 0.0)]
    sc.add_spline_tube(upper, [1.5, 2.2, 2.4, 2.2, 1.5], [1.3, 1.75, 1.9, 1.75, 1.3], M2, 1, relief=RELIEF_BROCADE, n_rings=18, n_sides=8)
    sc.add_spline_tube(lower, [1.4, 1.9, 2.0, 1.9, 1.4], [1.2, 1.55, 1.65, 1.55, 1.2], M1, 2, n_rings=16, n_sides=8)
    # Iconic lower teardrop vertical bar & spiral curl beneath the eye
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 4.0, 0.0), 1.65, 1.2, M2, 3)
    curl = [(3.8, 11.0, 0.0), (8.6, 7.6, 0.0), (9.8, 3.6, 0.0), (6.4, 2.8, 0.0)]
    sc.add_spline_tube(curl, [1.55, 1.4, 1.25, 0.95], [1.3, 1.2, 1.05, 0.85], M2, 4, n_rings=14, n_sides=6)
    # Giant radiant solar iris + orbital lens ring
    sc.add_ring_torus((0.0, 17.0, 0.0), 5.6, 1.25, M4, 5, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 17.0, 0.0), (4.6, 4.6, 4.2), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 24.4, 0.0), (0.0, 1.0, 0.0), 4.6, 1.85, M3, 7, n_sides=4)


# --- 3. ENGINEER RAILGUN SCULPTORS (4 BESPOKE + 3 RAILGUN ARCHETYPES) ---

def _build_obelisk_lance_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sandstone-and-brass Obelisk Railgun: tapered hieroglyph barrel shrouds & blazing pyramidion bayonet."""
    sc.add_beveled_box((-2.4, 4.2, 0.0), (5.8, 7.8, 3.3), 0.85, M4, 1, rot_mat=rot_z(13.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (8.4, 9.2, 4.8), 1.1, M1, 3, relief=RELIEF_NEMES_STRIPES)
    sc.add_faceted_gem((0.0, 12.8, 2.9), (2.7, 3.0, 1.8), M3, 4, n_sides=6)
    for sx in (-2.9, 2.9):
        sc.add_beveled_box((sx, 23.4, 0.0), (2.2, 13.8, 2.6), 0.55, M2, 5, top_scale=0.68)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.6, 0.0), 1.7, 1.3, M3, 6)
    sc.add_crystal_prism((0.0, 30.6, 0.0), (0.0, 1.0, 0.0), 6.2, 2.7, M3, 7, n_sides=4)


def _build_helios_mirror_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Helios Sun-Mirror Rifle: twin angled golden heliostat wing-fins focusing an incandescent sun beam."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 7.8, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.6, 9.2, 4.8), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.6, 2.8), 2.9, 0.85, M2, 4, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, 3.2), (2.4, 2.4, 1.6), M3, 5, n_sides=8)
    for sx in (-1.0, 1.0):
        mpts = [(sx * 3.4, 16.8, 0.0), (sx * 6.4, 23.6, 0.0), (sx * 3.2, 32.0, 0.0)]
        sc.add_spline_tube(mpts, [2.1, 2.3, 1.05], [1.45, 1.55, 0.75], M2, 6, relief=RELIEF_BROCADE, n_rings=14, n_sides=8)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 33.4, 0.0), 1.8, 1.35, M3, 7)
    for fi in range(3):
        sc.add_ring_torus((0.0, 19.6 + fi * 4.4, 0.0), 4.6 - fi * 0.5, 0.85, M1, 8, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _build_pharaoh_ankh_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pharaoh Ankh Pulse Accelerator: glowing Ankh-loop receiver, lapis rails & blazing turquoise spear."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 7.8, 3.3), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.8, 9.0, 4.8), 1.1, M1, 3, relief=RELIEF_NEMES_STRIPES)
    # Protruding golden Ankh capacitor loop mounted on dorsal +X spine
    sc.add_ring_torus((5.6, 15.8, 0.0), 3.1, 1.0, M2, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((5.6, 15.8, 0.0), (2.2, 2.2, 2.0), M3, 5)
    for sx in (-2.8, 2.8):
        sc.add_beveled_box((sx, 24.4, 0.0), (1.95, 15.2, 2.5), 0.5, M2, 6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 32.8, 0.0), 1.75, 1.3, M3, 7)
    sc.add_crystal_prism((0.0, 31.6, 0.0), (0.0, 1.0, 0.0), 5.6, 2.4, M3, 8, n_sides=6)


def _build_amunra_obelisk_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Amun-Ra Solar Rail-Cannon: winged Horus shrouds, golden sun-disc halo & towering sun-spear."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.8, 0.0), (-8.2, 4.0, 0.0), 1.85, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (9.0, 9.4, 5.0), 1.15, M1, 3, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 12.6, 2.8), 3.3, 0.9, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, 3.2), (2.7, 2.9, 1.8), M3, 5, n_sides=8)
    for sx in (-1.0, 1.0):
        pts = [(sx * 3.4, 15.6, 0.0), (sx * 6.8, 22.8, 0.0), (sx * 3.6, 31.8, 0.0)]
        sc.add_spline_tube(pts, [2.3, 2.4, 1.1], [1.6, 1.7, 0.8], M2, 6, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 33.4, 0.0), 1.8, 1.35, M3, 7)
    sc.add_ring_torus((0.0, 23.8, 0.0), 5.8, 1.15, M1, 8, rot_mat=rot_x(80.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 31.4, 0.0), (0.0, 1.0, 0.0), 6.4, 2.6, M3, 9, n_sides=4)


# --- 4. ENGINEER TESLA / SOLAR-ARC COIL SCULPTORS (4 BESPOKE + 2 TESLA ARCHETYPES) ---

def _build_amber_sun_arc_gun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amber Sun-Capacitor Arc Gun: twin side amber-glass drums, stepped brass rings & blazing sun-horn."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.2, 9.8, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (10.2, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_NEMES_STRIPES)
    for sx in (-5.2, 5.2):
        sc.sculpt_capsule((sx, 12.4, -3.0), (sx, 12.4, 3.0), 2.55, 2.55, M2, 3, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 12.4, 3.5), (2.0, 2.0, 1.5), M3, 4)
    sc.sculpt_capsule((0.0, 15.8, 0.0), (0.0, 25.4, 0.0), 2.2, 1.5, M2, 5)
    for ri in range(3):
        sc.add_ring_torus((0.0, 17.8 + ri * 3.0, 0.0), 5.6 - ri * 0.9, 1.05, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 24.8, 0.0), (0.0, 1.0, 0.0), 8.0, 2.9, M3, 7, n_sides=6)


def _build_lapis_obelisk_inductor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Lapis Hieroglyph Obelisk Inductor: stepped mini-obelisk emitter flanked by twin cobra-hood arc prongs."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.6, 0.0), (9.4, 8.0, 5.6), 1.2, M1, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((0.0, 12.6, 3.3), (2.9, 3.1, 1.8), M3, 3, n_sides=6)
    sc.add_beveled_box((0.0, 21.8, 0.0), (4.6, 11.4, 4.6), 0.7, M2, 4, top_scale=0.58)
    for sx in (-1.0, 1.0):
        cpts = [(sx * 4.4, 15.6, 0.0), (sx * 7.2, 23.4, 0.0), (sx * 4.2, 30.8, 0.0)]
        sc.add_spline_tube(cpts, [1.85, 1.6, 0.9], [1.4, 1.2, 0.7], M1, 5, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
        sc.sculpt_ellipsoid((sx * 4.2, 31.0, 0.0), (1.45, 1.45, 1.45), M3, 6)
    sc.add_crystal_prism((0.0, 26.8, 0.0), (0.0, 1.0, 0.0), 6.2, 2.6, M3, 7, n_sides=4)


def _build_helios_twin_arc_gun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Helios Twin-Barrel Solar Arc Cannon: ribbed gilded drum & twin blazing amber-gold plasma rods."""
    sc.sculpt_capsule((-2.8, 2.4, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.sculpt_capsule((0.0, 9.0, 0.0), (0.0, 17.4, 0.0), 5.2, 4.8, M1, 2, flat_caps=True, relief=RELIEF_NEMES_STRIPES)
    sc.add_faceted_gem((0.0, 13.2, 4.9), (3.1, 3.3, 2.0), M3, 3, n_sides=8)
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 16.2, 0.0), (sx, 30.8, 0.0), 2.05, 1.65, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx, 21.2, 0.0), 2.6, 0.8, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx, 26.6, 0.0), 2.4, 0.78, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx, 29.8, 0.0), (0.0, 1.0, 0.0), 4.8, 1.85, M3, 6, n_sides=4)
    sc.sculpt_capsule((-3.0, 23.8, 0.0), (3.0, 23.8, 0.0), 1.3, 1.3, M3, 7)
    sc.sculpt_capsule((-3.0, 29.4, 0.0), (3.0, 29.4, 0.0), 1.15, 1.15, M3, 8)


def _build_amunra_solar_dish_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amun-Ra Parabolic Sun-Dish Coil: wide gilded solar dish, triple pyramidion prongs & blazing sun core."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (9.6, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.0, 3.4), (3.0, 3.0, 1.8), M3, 3, n_sides=8)
    sc.add_ring_torus((0.0, 19.4, 0.0), 7.0, 1.4, M2, 4, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 24.0, 0.0), 5.1, 1.1, M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0), n_seg=16, n_sides=6)
    for sx in (-6.0, 0.0, 6.0):
        sc.add_crystal_prism((sx * 0.85, 17.6, 0.0), (sx * 0.08, 0.98, 0.0), 8.2 if sx == 0 else 6.6, 1.9, M2 if sx != 0 else M3, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 28.6, 0.0), (4.6, 4.7, 4.6), M3, 7, n_sides=8)


# --- 5. ENGINEER WRENCH SCULPTORS (5 BESPOKE + 1 DOUBLE-END = ALL 6 DISTINCT!) ---

def _build_sandstone_caliper_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mason's Sandstone Bevel-Block Caliper Wrench: heavy stepped slider clamp & carved hieroglyph jewel."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.6, 0.0), 2.4, 2.2, M4, 1)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.9, 2.2, 2.6), M2, 2)
    sc.add_beveled_box((0.0, 16.0, 0.0), (5.0, 15.0, 3.8), 0.85, M1, 3, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_capsule((0.0, 10.2, 2.0), (0.0, 21.8, 2.0), 1.05, 1.05, M3, 4)
    # Asymmetric heavy L-hook upper mason jaw + sliding lower brass jaw
    sc.add_beveled_box((2.4, 26.8, 0.0), (10.6, 4.2, 4.0), 0.8, M2, 5)
    sc.add_beveled_box((6.2, 24.0, 0.0), (3.4, 4.6, 3.8), 0.65, M2, 6)
    sc.add_beveled_box((2.2, 19.6, 0.0), (9.2, 3.4, 3.8), 0.7, M1, 7)
    sc.add_faceted_gem((0.0, 26.8, 2.6), (2.7, 2.7, 1.8), M3, 8, n_sides=6)


def _build_solar_sundial_wheel_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """T-Bar Solar Sundial Valve-Wheel Wrench: 6-rayed golden sun-wheel head with blazing sun center."""
    sc.sculpt_capsule((-7.2, 4.4, 0.0), (7.2, 4.4, 0.0), 1.8, 1.8, M4, 1, flat_caps=True)
    for sx in (-7.4, 7.4):
        sc.sculpt_ellipsoid((sx, 4.4, 0.0), (1.7, 2.3, 2.3), M2, 2)
    sc.add_beveled_box((0.0, 13.6, 0.0), (4.2, 14.8, 3.6), 0.8, M1, 3, relief=RELIEF_NEMES_STRIPES)
    sc.sculpt_capsule((0.0, 7.6, 1.9), (0.0, 19.2, 1.9), 1.0, 1.0, M3, 4)
    sc.add_ring_torus((0.0, 24.8, 0.0), 7.0, 1.65, M2, 5, n_seg=20, n_sides=8)
    for si in range(6):
        sa = si * math.tau / 6.0
        sc.sculpt_capsule((0.0, 24.8, 0.0), (math.cos(sa) * 6.8, 24.8 + math.sin(sa) * 6.8, 0.0), 1.1, 0.95, M1, 6)
    sc.add_faceted_gem((0.0, 24.8, 0.0), (3.7, 3.7, 3.4), M3, 7, n_sides=8)


def _build_scarab_mandible_ratchet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Scarab Beetle Mandible Ratchet Wrench: armored beetle-chitin grip & curved golden pincer jaws."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.4, 2.25, M4, 1)
    sc.add_ring_torus((0.0, 2.4, 0.0), 3.3, 1.05, M2, 2, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 16.0, 0.0), (4.6, 7.2, 3.8), M1, 3, relief=RELIEF_CHITIN)
    sc.add_faceted_gem((0.0, 16.0, 3.4), (2.3, 2.7, 1.5), M3, 4, n_sides=6)
    # Twin curved serrated golden scarab pincers clamping a central emerald sun-prism
    for sx in (-1.0, 1.0):
        jpts = [(sx * 3.0, 20.6, 0.0), (sx * 7.2, 26.2, 0.0), (sx * 3.0, 32.8, 0.0)]
        sc.add_spline_tube(jpts, [2.25, 2.0, 1.0], [1.7, 1.5, 0.75], M2, 5, relief=RELIEF_CHITIN, n_rings=14, n_sides=8)
        sc.sculpt_capsule((sx * 6.6, 26.2, 0.0), (sx * 3.8, 26.2, 0.0), 1.0, 0.7, M1, 6)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 9.0, 2.6, M3, 7, n_sides=6)


def _build_ankh_key_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Iconic Golden Ankh Key Spanner: gilded shaft, rune crossbar & bold oval Ankh loop enclosing blazing core."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.2, 0.0), 2.35, 2.2, M4, 1)
    sc.add_beveled_box((0.0, 13.8, 0.0), (4.4, 10.0, 3.5), 0.8, M1, 2, relief=RELIEF_NEMES_STRIPES)
    sc.add_beveled_box((0.0, 18.8, 0.0), (13.0, 3.2, 3.6), 0.75, M2, 3)
    for sx in (-5.8, 5.8):
        sc.sculpt_ellipsoid((sx, 18.8, 0.0), (1.7, 2.0, 2.0), M3, 4)
    ankh_loop = [
        (0.0, 19.8, 0.0), (-4.8, 24.0, 0.0), (-4.2, 29.8, 0.0),
        (0.0, 33.0, 0.0), (4.2, 29.8, 0.0), (4.8, 24.0, 0.0), (0.0, 19.8, 0.0),
    ]
    sc.add_spline_tube(ankh_loop, [2.0] * 7, [1.6] * 7, M2, 5, relief=RELIEF_BROCADE, n_rings=24, n_sides=8, cap_start=False, cap_end=False)
    sc.add_faceted_gem((0.0, 26.2, 0.0), (3.4, 4.2, 3.0), M3, 6, n_sides=8)


def _build_amunra_tuning_scepter_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amun-Ra Solar Tuning-Scepter Wrench: winged golden prongs & suspended solar-prism resonator."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.4, 0.0), 2.35, 2.2, M4, 1)
    sc.add_faceted_gem((0.0, 2.2, 0.0), (2.8, 2.6, 2.6), M3, 2, n_sides=6)
    sc.add_beveled_box((0.0, 14.2, 0.0), (5.0, 11.4, 3.6), 0.9, M1, 3, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 19.8, 0.0), (12.2, 3.4, 3.8), 0.75, M2, 4)
    for sx in (-5.0, 5.0):
        sc.add_beveled_box((sx, 26.8, 0.0), (2.4, 11.8, 3.0), 0.6, M2, 5)
        sc.add_crystal_prism((sx, 32.0, 0.0), (sx * 0.14, 0.98, 0.0), 4.0, 1.5, M1, 6, n_sides=4)
    sc.add_ring_torus((0.0, 26.8, 0.0), 3.7, 0.9, M1, 7, rot_mat=rot_y(24.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 9.6, 2.7, M3, 8, n_sides=6)


# --- 6. ENGINEER MINE SCULPTORS (4 BESPOKE + 2 MINE_BOMB ARCHETYPES) ---

def _build_canopic_pressure_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Canopic Sandstone Pressure-Jar Mine: banded ceramic drum, glowing amber charge belt & detonator fins."""
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 21.6, 0.0), 5.6, 7.0, M1, 1, flat_caps=True, relief=RELIEF_NEMES_STRIPES)
    sc.add_ring_torus((0.0, 8.0, 0.0), 6.8, 1.35, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 19.6, 0.0), 7.4, 1.4, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.5, 3.2, 7.5), M3, 3)
    for si in range(4):
        ang = si * math.tau / 4.0 + 0.45
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.4, 14.0, dz * 6.4), (dx, 0.18 if si % 2 == 0 else -0.18, dz), 5.6, 2.0, M2, 4, n_sides=4)
    sc.sculpt_ellipsoid((0.0, 23.4, 0.0), (4.6, 2.8, 4.6), M4, 5)
    sc.add_faceted_gem((0.0, 26.2, 0.0), (2.9, 2.6, 2.9), M3, 6, n_sides=8)


def _build_scarab_burrow_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Clockwork Scarab Burrow Mine: domed golden-emerald carapace with 6 splayed digger spikes & pulsing dome."""
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (8.4, 6.2, 8.4), M1, 1, relief=RELIEF_CHITIN)
    sc.add_ring_torus((0.0, 12.6, 0.0), 8.6, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for si in range(6):
        ang = si * math.tau / 6.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.sculpt_capsule((dx * 6.8, 12.6, dz * 6.8), (dx * 12.6, 8.4, dz * 12.6), 1.65, 0.9, M4, 3)
        sc.sculpt_ellipsoid((dx * 12.8, 8.2, dz * 12.8), (1.3, 1.3, 1.3), M2, 4)
    sc.add_faceted_gem((0.0, 19.6, 0.0), (4.5, 3.8, 4.5), M3, 5, n_sides=8)


def _build_mirage_prism_pod_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mirage Quartz Prism-Pod Mine: suspended rose-quartz octahedron core, tilted mirror rings & 4 sun vanes."""
    sc.add_faceted_gem((0.0, 14.4, 0.0), (6.6, 8.8, 6.6), M3, 1, n_sides=8)
    sc.add_ring_torus((0.0, 14.4, 0.0), 9.2, 1.45, M2, 2, rot_mat=rot_x(58.0) @ rot_y(18.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.4, 0.0), 7.2, 1.15, M1, 3, rot_mat=rot_x(-42.0) @ rot_y(-24.0), n_seg=18, n_sides=6)
    for si in range(4):
        ang = si * math.tau / 4.0 + 0.50
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.4, 14.4, dz * 6.4), (dx * 0.85, 0.50 if si % 2 == 0 else -0.50, dz * 0.85), 6.2, 1.9, M2, 4, n_sides=4)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 5.2, 2.2, M1, 5, n_sides=4)


def _build_amunra_pyramid_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amun-Ra Gilded Pyramid Detonator: stepped golden pyramid, corner contact horns & blazing apex crystal."""
    sc.add_beveled_box((0.0, 9.6, 0.0), (15.6, 11.4, 15.6), 1.25, M1, 1, relief=RELIEF_NEMES_STRIPES, top_scale=0.38)
    sc.add_ring_torus((0.0, 10.6, 0.0), 8.2, 1.35, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for ci in range(4):
        ang = ci * math.tau / 4.0 + math.pi / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.sculpt_capsule((dx * 6.8, 8.6, dz * 6.8), (dx * 12.2, 11.2, dz * 12.2), 1.75, 0.95, M4, 3)
        sc.sculpt_ellipsoid((dx * 12.4, 11.4, dz * 12.4), (1.45, 1.45, 1.45), M3, 4)
    sc.add_crystal_prism((0.0, 15.4, 0.0), (0.0, 1.0, 0.0), 10.2, 4.4, M3, 5, n_sides=4, tip_frac=0.76)


# --- 7. ENGINEER DRILL SCULPTORS (2 BESPOKE + 1 DRILL + 1 PICKAXE) ---

def _build_scarab_gold_pickaxe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Golden Scarab-Wing Breaker Pickaxe: gilded shaft, scarab-shell collar, broad arched pick & emerald crest."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 30.2, 0.0), 1.85, 2.1, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (2.8, 2.3, 2.6), M2, 2)
    sc.sculpt_ellipsoid((0.0, 27.0, 0.0), (4.8, 4.4, 3.8), M2, 3, relief=RELIEF_CHITIN)
    pts = [(-13.4, 21.4, 0.0), (-6.8, 27.6, 0.0), (0.0, 29.2, 0.0), (6.8, 27.6, 0.0), (13.4, 21.4, 0.0)]
    sc.add_spline_tube(pts, [1.2, 2.9, 3.5, 2.9, 1.2], [1.0, 2.0, 2.4, 2.0, 1.0], M1, 4, relief=RELIEF_CHITIN, n_rings=20, n_sides=10)
    # Prominent glowing emerald scarab centerpiece, top prism crown & glowing pick-tip edges
    sc.add_faceted_gem((0.0, 27.2, 0.0), (3.2, 3.5, 4.4), M3, 5, n_sides=6)
    sc.add_crystal_prism((0.0, 30.0, 0.0), (0.0, 1.0, 0.0), 5.4, 2.35, M3, 7, n_sides=4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 27.8, 2.15), (sx * 10.8, 24.0, 1.55), 1.25, 0.95, M3, 6)
        sc.sculpt_capsule((sx * 4.4, 27.8, -2.15), (sx * 10.8, 24.0, -1.55), 1.25, 0.95, M3, 6)
        sc.add_crystal_prism((sx * 11.4, 23.2, 0.0), (sx * 0.78, -0.62, 0.0), 4.0, 1.45, M3, 8, n_sides=4)


def _build_helios_twin_sandbore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual-Auger Helios Solar Sand-Bore: gilded sandstone motor housing & twin counter-rotating spiral cones."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.4, 7.8, 6.4), 1.35, M1, 2, relief=RELIEF_NEMES_STRIPES)
    sc.add_faceted_gem((0.0, 12.8, 3.6), (3.0, 3.0, 1.9), M3, 3, n_sides=8)
    for sx in (-3.2, 3.2):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 32.8, 0.0), 2.8, 0.65, M2, 4, flat_caps=False)
        for fi in range(4):
            t = (fi + 0.4) / 4.0
            y = 17.6 + t * 12.4
            rad = 2.9 * (1.0 - t * 0.68)
            sc.add_ring_torus((sx, y, 0.0), rad, 0.82, M3 if fi % 2 == 0 else M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0 if sx > 0 else -18.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 8.2, 2.0, M3, 6, n_sides=4)


def _build_amunra_prism_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amun-Ra Pyramid Prism Laser-Cutter: stepped golden chassis, 3 solar focus rings & giant prism auger."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 11.2, 0.0), 2.5, 3.3, M4, 1)
    sc.add_beveled_box((0.0, 13.0, 0.0), (10.4, 8.2, 6.8), 1.4, M1, 2, relief=RELIEF_BROCADE, top_scale=0.82)
    sc.add_faceted_gem((0.0, 13.0, 3.8), (2.9, 2.9, 1.8), M3, 3, n_sides=6)
    # Towering blazing faceted crystal drill bit encircled by 3 golden focusing rings
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 17.4, 4.2, M3, 4, n_sides=6, tip_frac=0.62)
    for ri in range(3):
        ry = 18.8 + ri * 4.4
        rr = 5.4 - ri * 1.15
        sc.add_ring_torus((0.0, ry, 0.0), rr, 0.95, M2 if ri % 2 == 0 else M1, 5 + ri, rot_mat=rot_x(78.0) @ rot_z(16.0 if ri % 2 == 0 else -16.0), n_seg=16, n_sides=6)


# --- 8. MELEE SCULPTORS (ALL 4 BESPOKE EGYPTIAN BLADES!) ---

def _build_pharaoh_khopesh(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Authentic Egyptian Pharaoh Khopesh Sickle-Sword: wide gilded crossguard & bold sweeping sickle hook blade."""
    sc.sculpt_capsule((-2.2, 1.8, 0.0), (-2.2, 10.0, 0.0), 1.9, 2.1, M4, 1)
    sc.add_faceted_gem((-2.2, 1.8, 0.0), (2.9, 2.6, 2.6), M2, 2, n_sides=6)
    sc.add_beveled_box((-1.6, 10.4, 0.0), (10.4, 3.2, 3.8), 0.75, M2, 3)
    sc.add_faceted_gem((-1.6, 10.4, 2.2), (2.6, 2.8, 1.8), M3, 4, n_sides=6)
    # Iconic Khopesh S-hook sickle contour: chunky tang -> bold broad +X curved hook blade!
    kpts = [(-1.8, 11.2, 0.0), (-1.4, 18.0, 0.0), (4.4, 23.8, 0.0), (8.2, 30.2, 0.0), (3.4, 35.8, 0.0)]
    sc.add_spline_tube(kpts, [3.9, 4.6, 5.6, 5.0, 1.3], [1.9, 1.95, 2.1, 1.85, 0.75], M1, 5, relief=RELIEF_NEMES_STRIPES, n_rings=22, n_sides=10)
    # Blazing amber-gold outer cutting edge tracing the Khopesh sickle arc on both sides
    for sz in (-1.0, 1.0):
        epts = [(0.2, 17.6, sz), (6.8, 23.2, sz), (10.4, 29.8, sz), (4.8, 35.4, sz)]
        sc.add_spline_tube(epts, [1.6, 2.0, 1.9, 0.85], [1.05, 1.15, 1.05, 0.55], M3, 6, n_rings=16, n_sides=8)
    sc.add_crystal_prism((3.6, 34.8, 0.0), (-0.42, 0.90, 0.0), 4.6, 1.85, M3, 7, n_sides=4)


def _build_obelisk_claymore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sandstone Obelisk Greatsword: stepped pyramid crossguard, carved hieroglyph blade & blazing turquoise fuller."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.65, 1.8, M4, 1)
    sc.add_crystal_prism((0.0, 2.6, 0.0), (0.0, -1.0, 0.0), 3.2, 2.2, M2, 2, n_sides=4)
    sc.add_beveled_box((0.0, 10.4, 0.0), (13.4, 3.6, 4.0), 0.85, M2, 3, relief=RELIEF_VORONOI_BASALT, top_scale=0.72)
    sc.add_faceted_gem((0.0, 10.6, 2.4), (2.7, 3.0, 1.8), M3, 4, n_sides=6)
    sc.add_ornate_blade((0.0, 10.8, 0.0), (0.0, 36.4, 0.0), 5.6, 1.9, M1, M3, M2, part_id=5, guard_span=1.65)
    for si in range(3):
        sy = 16.4 + si * 5.2
        sc.add_crystal_prism((0.0, sy, 1.6), (0.0, 0.94, 0.34), 3.6, 1.5, M3, 6 + si, n_sides=4)


def _build_horus_sunwing_sword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horus Sun-Wing Greatsword: soaring twin golden falcon-wing crossguard & radiant emerald-gold blade."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.65, 1.8, M4, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 2.7, 0.95, M2, 2, n_seg=14, n_sides=6)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.4, 10.0, 0.0), (sx * 7.6, 12.2, 0.0), (sx * 10.4, 17.6, 0.0)]
        sc.add_spline_tube(wpts, [2.3, 2.0, 0.95], [1.6, 1.4, 0.7], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        sc.sculpt_capsule((sx * 5.6, 11.4, 0.0), (sx * 8.6, 9.0, 0.0), 1.2, 0.7, M2, 4)
    sc.add_faceted_gem((0.0, 10.6, 2.2), (2.8, 3.1, 1.9), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 10.2, 0.0), (0.0, 36.6, 0.0), 5.5, 1.85, M1, M3, M2, part_id=6, guard_span=1.6)


def _build_amunra_solar_greatsword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Amun-Ra Solar Greatsword: bull-horn sun-disc guard, gleaming ivory-gold blade & blazing ruby spine."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.4, 0.0), 1.65, 1.8, M4, 1)
    sc.add_faceted_gem((0.0, 1.6, 0.0), (2.7, 2.6, 2.6), M3, 2, n_sides=8)
    for sx in (-1.0, 1.0):
        hpts = [(sx * 1.4, 9.8, 0.0), (sx * 7.4, 10.8, 0.0), (sx * 9.8, 16.4, 0.0)]
        sc.add_spline_tube(hpts, [2.2, 1.85, 0.9], [1.6, 1.35, 0.7], M2, 3, relief=RELIEF_BROCADE, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 11.2, 0.0), 4.5, 1.15, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 11.2, 2.2), (2.9, 3.1, 2.0), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 10.4, 0.0), (0.0, 36.8, 0.0), 5.8, 1.9, M1, M3, M2, part_id=6, guard_span=1.65)


# --- 9. RANGER SCULPTORS (2 BESPOKE + 1 COMPOUND BOW + 1 CROSSBOW) ---

def _build_sand_viper_compound_bow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Muscular Sand-Viper Compound Bow: flared cobra-hood limbs, dual golden pulley wheels & blazing amber arrow."""
    pts = [(-3.2, 3.0, 0.0), (7.6, 10.2, 0.0), (10.4, 18.5, 0.0), (7.6, 26.8, 0.0), (-3.2, 34.0, 0.0)]
    sc.add_spline_tube(pts, [2.45, 3.55, 4.1, 3.55, 2.45], [1.9, 2.65, 3.05, 2.65, 1.9], M1, 1, relief=RELIEF_SCALES, n_rings=22, n_sides=10)
    # Armored golden cobra-hood riser grip + flared side stabilizer hoods + glowing sight gem
    sc.add_beveled_box((9.6, 18.5, 0.0), (5.6, 9.6, 4.6), 0.95, M2, 2, relief=RELIEF_NEMES_STRIPES)
    sc.add_faceted_gem((11.8, 18.5, 2.2), (2.6, 2.8, 1.9), M3, 3, n_sides=6)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((6.8, 18.5 + sy * 9.8, 0.0), (0.85, sy * 0.52, 0.0), 4.6, 1.85, M2, 9, n_sides=4)
    # Dual oversized golden compound pulley wheels at limb tips
    for cy in (4.6, 32.4):
        sc.add_ring_torus((-2.8, cy, 0.0), 3.6, 1.35, M2, 4, n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((-2.8, cy, 0.0), (2.0, 2.0, 2.0), M3, 5)
    sc.sculpt_capsule((-2.8, 4.2, 0.0), (-2.8, 32.8, 0.0), 1.25, 1.25, M3, 6)
    sc.sculpt_capsule((-3.8, 18.5, 0.6), (14.4, 18.5, 0.6), 1.55, 1.55, M2, 7)
    sc.add_crystal_prism((12.0, 18.5, 0.6), (1.0, 0.0, 0.0), 6.4, 2.8, M3, 8, n_sides=4)


def _build_horus_winged_bow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horus Golden Wing Recurve Bow: broad feathered solar limbs, sun-disc riser & blazing turquoise solar arrow."""
    pts = [(-3.4, 2.8, 0.0), (7.8, 10.4, 0.0), (10.8, 18.5, 0.0), (7.8, 26.6, 0.0), (-3.4, 34.2, 0.0)]
    sc.add_spline_tube(pts, [2.25, 3.25, 3.7, 3.25, 2.25], [1.75, 2.4, 2.75, 2.4, 1.75], M1, 1, relief=RELIEF_FEATHER_BARBS, n_rings=22, n_sides=10)
    # Broad feathered lapis-gold wing crests sweeping off upper & lower bow limbs
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((6.8, 18.5 + sy * 10.0, 0.0), (0.85, sy * 0.52, 0.0), 5.6, 2.05, M2, 2, n_sides=4)
        sc.add_crystal_prism((2.6, 18.5 + sy * 13.0, 0.0), (0.55, sy * 0.82, 0.0), 4.6, 1.75, M2, 7, n_sides=4)
    sc.add_ring_torus((10.4, 18.5, 0.0), 4.2, 1.25, M2, 3, n_seg=16, n_sides=6)
    sc.add_faceted_gem((10.4, 18.5, 1.6), (2.5, 2.7, 1.8), M3, 8, n_sides=6)
    sc.sculpt_capsule((-2.8, 3.6, 0.0), (-2.8, 33.4, 0.0), 1.15, 1.15, M3, 4)
    sc.sculpt_capsule((-3.6, 18.5, 0.6), (14.4, 18.5, 0.6), 1.45, 1.45, M2, 5)
    sc.add_crystal_prism((12.0, 18.5, 0.6), (1.0, 0.0, 0.0), 6.2, 2.6, M3, 6, n_sides=4)


def _build_helios_sun_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ranger Helios Sun-Hunter Rifle: carved desert-wood stock, swept heliostat bow-wings & brass sun-scope."""
    pts_st = [(-5.4, 2.2, 0.0), (-3.8, 7.6, 0.0), (-0.8, 12.6, 0.0)]
    sc.add_spline_tube(pts_st, [2.55, 2.15, 2.45], [1.75, 1.55, 1.75], M4, 1, relief=RELIEF_WOOD_PLANKS, n_rings=12, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (6.6, 9.6, 4.2), 1.0, M1, 2, relief=RELIEF_NEMES_STRIPES)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.8, 18.0, 0.0), (sx * 8.0, 22.2, 0.0), (sx * 8.8, 27.4, 0.0)]
        sc.add_spline_tube(wpts, [1.9, 1.6, 0.85], [1.3, 1.1, 0.65], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 8.0, 26.2, 0.0), (0.0, 17.6, 0.8), 0.85, 0.85, M3, 4)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 34.0, 0.0), 1.85, 1.35, M1, 5, flat_caps=True)
    sc.add_crystal_prism((0.0, 33.0, 0.0), (0.0, 1.0, 0.0), 5.0, 2.0, M3, 6, n_sides=4)
    sc.sculpt_capsule((4.7, 11.4, 0.0), (4.7, 21.0, 0.0), 1.55, 1.75, M2, 7)
    sc.sculpt_ellipsoid((4.7, 21.6, 0.0), (1.85, 1.35, 1.85), M3, 8)


# --- 10. MAGE SCULPTORS (2 BESPOKE + 1 ORNATE TOME) ---

def _build_ankh_solar_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sacred Golden Ankh Solar Staff: banded desert-wood shaft, flared uraeus arms & blazing sun-prism Ankh."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.0, 0.0), 1.65, 1.95, M4, 1, relief=RELIEF_NEMES_STRIPES)
    sc.add_beveled_box((0.0, 22.6, 0.0), (12.0, 2.8, 3.2), 0.65, M2, 2)
    for sx in (-1.0, 1.0):
        # Twin flared cobra-wing curls at the crossbar ends
        cpts = [(sx * 5.6, 22.8, 0.0), (sx * 8.6, 26.4, 0.0), (sx * 7.2, 30.0, 0.0)]
        sc.add_spline_tube(cpts, [1.55, 1.3, 0.85], [1.25, 1.05, 0.7], M1, 3, relief=RELIEF_SCALES, n_rings=10, n_sides=8)
    ankh_top = [
        (0.0, 23.8, 0.0), (-4.6, 27.8, 0.0), (-4.0, 33.0, 0.0),
        (0.0, 36.2, 0.0), (4.0, 33.0, 0.0), (4.6, 27.8, 0.0), (0.0, 23.8, 0.0),
    ]
    sc.add_spline_tube(ankh_top, [1.85] * 7, [1.5] * 7, M2, 4, relief=RELIEF_BROCADE, n_rings=24, n_sides=8, cap_start=False, cap_end=False)
    sc.add_faceted_gem((0.0, 29.8, 0.0), (3.4, 4.2, 3.0), M3, 5, n_sides=8)


def _build_amunra_sun_scepter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amun-Ra Solar Scepter: sweeping golden bull-horns cradling a blazing sun sphere & tilted orbital ring."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.8, 0.0), 1.65, 2.0, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.4, 0.0), 3.3, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-1.0, 1.0):
        hpts = [(sx * 1.4, 22.4, 0.0), (sx * 7.8, 26.8, 0.0), (sx * 6.4, 34.4, 0.0)]
        sc.add_spline_tube(hpts, [2.1, 1.85, 0.95], [1.65, 1.45, 0.75], M2, 3, relief=RELIEF_BROCADE, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 29.2, 0.0), 5.8, 1.15, M1, 4, rot_mat=rot_x(32.0) @ rot_y(24.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 29.2, 0.0), (4.4, 4.4, 4.4), M3, 5)
    sc.add_crystal_prism((0.0, 33.4, 0.0), (0.0, 1.0, 0.0), 4.4, 1.75, M3, 6, n_sides=4)


# --- 11. SUMMONER SCULPTORS (2 BESPOKE + 1 WHIP ARCHETYPE) ---

def _build_pharaoh_flail_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pharaoh Royal Nekhakha Flail-Whip: gilded Nemes-striped crook splitting into dual beaded golden lashes."""
    sc.sculpt_capsule((-5.0, 2.0, 0.0), (-3.6, 14.0, 0.0), 2.0, 2.2, M4, 1, relief=RELIEF_NEMES_STRIPES)
    sc.add_beveled_box((-3.4, 15.0, 0.0), (6.8, 3.6, 3.8), 0.75, M2, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-3.4, 15.0, 2.5), (2.5, 2.6, 1.8), M3, 3, n_sides=6)
    # Upper sweeping gilded beaded flail lash
    pts_hi = [(-3.2, 16.6, 0.0), (-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0), (12.2, 18.6, 0.0)]
    sc.add_spline_tube(pts_hi, [2.15, 1.95, 1.75, 1.5, 0.95], [1.7, 1.55, 1.4, 1.2, 0.8], M1, 4, n_rings=22, n_sides=8)
    for bpt in [(-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0)]:
        sc.sculpt_ellipsoid(bpt, (2.3, 2.3, 2.3), M2, 5)
    sc.add_crystal_prism((12.2, 18.6, 0.0), (0.35, -0.94, 0.0), 5.0, 1.95, M3, 6, n_sides=4)
    # Lower secondary beaded flail lash
    pts_lo = [(-1.8, 15.6, 0.6), (4.2, 20.8, 0.6), (8.8, 15.2, 0.6), (10.2, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.75, 1.55, 1.35, 0.9], [1.35, 1.25, 1.1, 0.75], M2, 7, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.2, 8.2, 0.6), (0.45, -0.89, 0.0), 4.6, 1.8, M3, 8, n_sides=4)


def _build_scarab_swarm_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Golden Scarab Swarm Summoning Staff: gilded shaft crowned by a winged beetle holding an emerald sun orb."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.8, 0.0), 1.65, 1.95, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.8, 0.0), 3.1, 1.0, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Sculpted winged scarab totem head
    sc.sculpt_ellipsoid((0.0, 26.2, 0.0), (4.6, 4.8, 3.8), M1, 3, relief=RELIEF_CHITIN)
    sc.add_faceted_gem((0.0, 26.2, 3.4), (2.4, 2.8, 1.6), M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.4, 26.8, 0.0), (sx * 9.8, 31.0, -0.4), (sx * 11.4, 26.8, -0.8)]
        sc.add_spline_tube(wpts, [2.2, 1.9, 0.9], [1.35, 1.15, 0.6], M2, 5, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 33.4, 0.0), (3.6, 3.6, 3.6), M3, 6)


# --- 12. ROGUE SCULPTORS (ALL 3 BESPOKE — GUARANTEED VIVID EMI!) ---

def _build_sand_asp_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sand-Asp Cobra Fang Dagger: flared cobra-hood guard, bright ivory-gold blade & thick blazing amber vein."""
    sc.add_ring_torus((0.0, 3.2, 0.0), 2.9, 0.95, M2, 1, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 3.2, 0.0), (2.45, 2.45, 2.55), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 12.4, 0.0), 1.6, 1.75, M4, 3)
    # Flared cobra-hood crossguard
    for sx in (-1.0, 1.0):
        gpts = [(sx * 1.2, 12.6, 0.0), (sx * 5.8, 14.4, 0.0), (sx * 7.4, 17.6, 0.0)]
        sc.add_spline_tube(gpts, [2.0, 1.75, 0.9], [1.45, 1.25, 0.65], M2, 4, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.8, 3.1, 3.25), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 32.2, 0.0), 5.4, 1.85, M1, M3, M2, part_id=6, guard_span=1.4)
    for sz in (-1.45, 1.45):
        sc.sculpt_capsule((0.0, 14.8, sz), (0.0, 28.0, sz), 1.48, 0.9, M3, 7)
    sc.add_crystal_prism((0.0, 27.4, 0.0), (0.0, 1.0, 0.0), 5.8, 2.2, M3, 8, n_sides=4)


def _build_solar_disc_chakram(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Radiant Solar-Disc Chakram: gilded sun-ring, inner lapis halo & 8 blazing solar razor rays."""
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.2, 2.3, M1, 1, n_seg=22, n_sides=8, relief=RELIEF_NEMES_STRIPES)
    sc.add_ring_torus((0.0, 14.2, 0.0), 5.4, 1.2, M2, 2, n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 14.2, 0.0), 6.8, 0.95, M3, 3, n_seg=20, n_sides=6)
    for bi in range(8):
        ba = bi * math.tau / 8.0
        sc.add_crystal_prism(
            (math.cos(ba) * 8.4, 14.2 + math.sin(ba) * 8.4, 0.0),
            (math.cos(ba + 0.25), math.sin(ba + 0.25), 0.0),
            4.9 if bi % 2 == 0 else 3.8,
            1.75 if bi % 2 == 0 else 1.4,
            M3 if bi % 2 == 0 else M2,
            4 + bi,
            n_sides=4,
        )


def _build_horus_talon_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horus Twin-Talon Fang-Sai Dagger: curved golden falcon-talon side prongs & blazing turquoise fuller."""
    sc.add_ring_torus((0.0, 3.0, 0.0), 2.85, 1.0, M2, 1, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 3.0, 0.0), (2.4, 2.4, 2.5), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 12.6, 0.0), 1.6, 1.75, M4, 3)
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 12.8, 0.0), (sx * 6.8, 15.6, 0.0), (sx * 5.8, 24.4, 0.0)]
        sc.add_spline_tube(pts, [2.0, 1.75, 0.85], [1.45, 1.25, 0.65], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 5.8, 23.4, 0.0), (sx * -0.10, 1.0, 0.0), 5.0, 1.65, M3, 5, n_sides=4)
    sc.add_ornate_blade((0.0, 12.6, 0.0), (0.0, 33.4, 0.0), 5.1, 1.85, M1, M3, M2, part_id=6, guard_span=1.35)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.75, 3.05, 3.2), M3, 7, n_sides=8)
    for sz in (-1.42, 1.42):
        sc.sculpt_capsule((0.0, 15.2, sz), (0.0, 28.6, sz), 1.42, 0.85, M3, 8)
    sc.add_crystal_prism((0.0, 28.0, 0.0), (0.0, 1.0, 0.0), 5.6, 2.0, M3, 9, n_sides=4)


# --- 13. PALADIN SCULPTORS (2 BESPOKE + 1 HAMMER ARCHETYPE) ---

def _build_horus_solar_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horus Solar Jousting Lance: stepped pyramid vamplate, wide golden falcon-wing crossbar & blazing prism spear."""
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 19.4, 0.0), 1.6, 2.0, M4, 1, relief=RELIEF_NEMES_STRIPES)
    sc.sculpt_ellipsoid((0.0, 1.6, 0.0), (2.5, 2.1, 2.5), M2, 2)
    sc.add_beveled_box((0.0, 14.8, 0.0), (8.4, 5.4, 8.4), 1.0, M2, 3, top_scale=0.52)
    # Sweeping golden falcon wings at spear collar
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.8, 20.0, 0.0), (sx * 7.8, 22.8, 0.0), (sx * 9.6, 27.6, 0.0)]
        sc.add_spline_tube(wpts, [2.1, 1.75, 0.9], [1.5, 1.25, 0.65], M1, 4, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 20.6, 2.5), (2.8, 3.0, 1.9), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 15.2, 3.0, M3, 6, n_sides=4)


def _build_amunra_bastion_maul(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amun-Ra Pyramid Bastion War-Maul: colossal double-pyramid golden head, cobra-wing cheeks & sun-crystal crown."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 25.0, 0.0), 1.75, 2.05, M4, 1)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.7, 2.2, 2.6), M2, 2)
    sc.add_ring_torus((0.0, 20.4, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 26.8, 0.0), (12.2, 10.6, 8.8), 1.6, M1, 4, relief=RELIEF_NEMES_STRIPES)
    # Twin stepped pyramidion striking faces protruding along +/-X
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 5.8, 26.8, 0.0), (sx * 1.0, 0.0, 0.0), 5.6, 4.4, M2, 5, n_sides=4, tip_frac=0.68)
    sc.add_faceted_gem((0.0, 26.8, 4.9), (3.6, 4.1, 2.1), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 6.2, 2.8, M3, 7, n_sides=4)


# --- 14. BARD SCULPTORS (ALL 2 BESPOKE EGYPTIAN INSTRUMENTS!) ---

def _build_egyptian_sistrum(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Authentic Egyptian Hathor Sistrum: gilded handle, U-shaped golden rattle arch & 3 glowing chime rods."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 13.0, 0.0), 1.8, 2.1, M4, 1, relief=RELIEF_NEMES_STRIPES)
    sc.add_faceted_gem((0.0, 2.0, 0.0), (2.5, 2.4, 2.4), M2, 2, n_sides=6)
    sc.add_beveled_box((0.0, 14.2, 0.0), (7.6, 4.2, 4.2), 0.9, M1, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 14.2, 2.6), (2.4, 2.6, 1.6), M3, 4, n_sides=8)
    # Iconic U-shaped Sistrum arch framing 3 horizontal glowing turquoise chime bars + hanging rattle discs
    arch_pts = [(-3.4, 15.8, 0.0), (-6.8, 21.8, 0.0), (-5.8, 29.8, 0.0), (0.0, 33.4, 0.0), (5.8, 29.8, 0.0), (6.8, 21.8, 0.0), (3.4, 15.8, 0.0)]
    sc.add_spline_tube(arch_pts, [1.85] * 7, [1.5] * 7, M2, 5, n_rings=24, n_sides=8)
    for ry in (19.8, 24.4, 29.0):
        span = 7.4 if ry < 26.0 else 6.0
        sc.sculpt_capsule((-span, ry, 0.0), (span, ry, 0.0), 0.95, 0.95, M3, 6)
        for dx in (-2.4, 2.4):
            sc.add_ring_torus((dx, ry, 0.0), 1.75, 0.65, M2, 7, rot_mat=rot_y(90.0), n_seg=12, n_sides=6)


def _build_egyptian_arched_harp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Regal Nile Boat-Shaped Arched Harp: gilded curved soundbox, lotus-crowned neck & 5 luminous gold strings."""
    # Sweeping curved Egyptian boat-harp frame from broad soundbox up to ornate lotus finial
    pts = [
        (-7.4, 4.2, 0.0), (-7.8, 13.6, 0.0), (-5.2, 24.4, 0.0),
        (2.4, 30.8, 0.0), (9.6, 28.4, 0.0),
    ]
    sc.add_spline_tube(pts, [3.8, 3.4, 2.5, 2.0, 1.45], [2.8, 2.5, 1.8, 1.5, 1.2], M1, 1, relief=RELIEF_BROCADE, n_rings=22, n_sides=10)
    # Gilded base soundbox keel + sculpted lotus head finial
    sc.sculpt_capsule((-7.4, 4.2, 0.0), (6.6, 7.6, 0.0), 2.8, 1.9, M2, 2)
    sc.add_faceted_gem((9.8, 28.4, 0.0), (2.8, 2.8, 2.6), M3, 3, n_sides=6)
    sc.add_faceted_gem((-7.4, 8.6, 2.6), (2.7, 3.0, 1.7), M3, 4, n_sides=8)
    # 5 glowing golden musical strings spanning diagonally from curved neck down to soundbox
    for idx, (tx, ty, bx, by) in enumerate([
        (-4.0, 24.4, -4.6, 5.2),
        (-1.4, 27.6, -2.0, 5.8),
        (1.4, 29.6, 0.6, 6.4),
        (4.2, 29.8, 3.0, 7.0),
        (7.0, 29.0, 5.4, 7.5),
    ]):
        sc.sculpt_capsule((tx, ty, 0.0), (bx, by, 0.0), 0.78, 0.78, M3, 5 + idx)


# --- 15. ALCHEMIST SCULPTOR (1 BESPOKE + 1 ERLENMEYER FLASK) ---

def _build_canopic_mirage_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Canopic Mirage Alembic Grenade: bulbous faceted desert vessel, golden straps & blazing mirage fuse."""
    sc.add_potion_vessel((0.0, 2.2, 0.0), 22.8, 8.6, 2.9, 0.74, M4, M3, M2, M1, part_base=1, shape="diamond")
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.6, 1.35, M2, 6, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.8, 0.0), 8.1, 1.1, M1, 7, rot_mat=rot_y(26.0), n_seg=18, n_sides=6)
    # Twin small gilded lotus handles on bottle neck + sparking curved mirage fuse
    for sx in (-1.0, 1.0):
        hpts = [(sx * 3.0, 18.8, 0.0), (sx * 5.8, 16.6, 0.0), (sx * 5.6, 12.6, 0.0)]
        sc.add_spline_tube(hpts, [1.1, 1.0, 1.0], [1.0, 0.9, 0.9], M2, 8, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 23.6, 0.0), (5.8, 28.4, 0.0), 1.1, 0.9, M2, 9)
    sc.add_faceted_gem((6.6, 29.0, 0.0), (2.8, 2.8, 2.8), M3, 10, n_sides=6)


# --- 16. REAPER / NECROMANCER SCULPTOR (1 BESPOKE + 1 BRIGHT GOLDEN SCYTHE) ---

def _build_mummy_gold_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mummy-Gold Pharaoh Scythe: wrapped gilded shaft, Nemes collar, broad sweeping solar crescent & tassel fin."""
    sc.sculpt_capsule((-4.6, 2.6, 0.0), (-2.0, 31.0, 0.0), 2.3, 2.6, M4, 1, relief=RELIEF_NEMES_STRIPES)
    sc.add_ring_torus((-4.8, 2.8, 0.0), 3.2, 1.15, M2, 2, n_seg=14, n_sides=6)
    # Banded parchment-and-gold mummy wrappings + fluttering gilded sash fin along mid-shaft
    for wy in (11.6, 18.0, 24.0):
        sc.add_ring_torus((-3.6 + (wy - 11.6) * 0.09, wy, 0.0), 3.1, 1.05, M2, 3, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sash = [(-2.6, 23.6, 0.0), (1.6, 19.8, 0.0), (4.2, 14.2, 0.0)]
    sc.add_spline_tube(sash, [2.1, 1.85, 0.95], [1.25, 1.15, 0.65], M2, 9, relief=RELIEF_NEMES_STRIPES, n_rings=12, n_sides=8)
    sc.add_beveled_box((-2.2, 29.0, 0.0), (7.6, 6.6, 4.8), 1.1, M2, 4, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-2.2, 29.0, 3.0), (3.2, 3.4, 2.1), M3, 5, n_sides=8)
    # Broad heroic sweeping solar-gold harvest crescent blade
    pts = [(-2.4, 31.0, 0.0), (5.4, 34.6, 0.0), (12.8, 29.0, 0.0), (14.8, 17.6, 0.0)]
    sc.add_spline_tube(pts, [5.2, 6.4, 4.8, 1.25], [2.2, 2.1, 1.65, 0.7], M1, 6, relief=RELIEF_NEMES_STRIPES, n_rings=22, n_sides=10)
    epts = [(0.6, 28.2, 0.7), (6.6, 30.6, 0.7), (11.8, 26.0, 0.7), (14.0, 17.8, 0.7)]
    sc.add_spline_tube(epts, [2.2, 2.5, 2.0, 0.85], [1.25, 1.25, 1.0, 0.52], M3, 7, n_rings=16, n_sides=8)
    sc.add_crystal_prism((-5.2, 30.2, 0.0), (-0.86, 0.50, 0.0), 6.2, 2.2, M3, 8, n_sides=4)


def _build_anubis_twin_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Anubis Twin-Crescent Solar Scythe: ivory-gold shaft, jackal-ear mount & blazing amethyst-gold blades."""
    sc.sculpt_capsule((-4.8, 1.8, 0.0), (-1.8, 31.2, 0.0), 1.8, 2.1, M4, 1, relief=RELIEF_NEMES_STRIPES)
    sc.sculpt_ellipsoid((-5.0, 2.0, 0.0), (2.6, 2.4, 2.4), M2, 2)
    sc.add_beveled_box((-2.2, 27.6, 0.0), (6.4, 6.2, 4.4), 1.0, M2, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-2.2, 27.6, 2.8), (3.1, 3.3, 2.0), M3, 4, n_sides=8)
    # Iconic upright Anubis jackal-ear back-blade spur
    sc.add_crystal_prism((-5.0, 29.2, 0.0), (-0.75, 0.66, 0.0), 6.2, 2.0, M3, 5, n_sides=4)
    # Main broad upper gilded-amethyst crescent blade + blazing edge
    pts_hi = [(-2.0, 30.8, 0.0), (5.4, 34.0, 0.0), (12.2, 28.6, 0.0), (14.4, 19.4, 0.0)]
    sc.add_spline_tube(pts_hi, [4.3, 5.5, 3.9, 1.0], [1.85, 1.75, 1.35, 0.6], M1, 6, relief=RELIEF_SCALES, n_rings=20, n_sides=10)
    ehi = [(0.6, 28.6, 0.6), (6.5, 30.6, 0.6), (11.4, 26.2, 0.6), (13.6, 19.6, 0.6)]
    sc.add_spline_tube(ehi, [1.9, 2.2, 1.7, 0.75], [1.1, 1.1, 0.9, 0.48], M3, 7, n_rings=14, n_sides=8)
    # Secondary lower crescent sickle blade
    pts_lo = [(-2.6, 22.8, 0.0), (3.8, 21.4, 0.0), (8.6, 16.0, 0.0), (9.8, 10.2, 0.0)]
    sc.add_spline_tube(pts_lo, [2.9, 3.5, 2.5, 0.9], [1.45, 1.4, 1.1, 0.52], M2, 8, n_rings=16, n_sides=8)
    elo = [(0.2, 20.4, 0.6), (5.0, 19.0, 0.6), (8.8, 14.6, 0.6)]
    sc.add_spline_tube(elo, [1.4, 1.5, 0.85], [0.95, 0.95, 0.55], M3, 9, n_rings=10, n_sides=6)


# --- 17. CHRONOMANCER SCULPTORS (ALL 2 BESPOKE CELESTIAL SOLAR-TIME ORBS!) ---

def _build_solar_sundial_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Floating Solar Sundial Astrolabe Orb: engraved golden dial ring, triangular gnomon & blazing sun core."""
    sc.add_faceted_gem((0.0, 14.6, 0.0), (4.6, 4.6, 4.6), M3, 1, n_sides=8)
    # Tilted engraved golden sundial disc ring + orthogonal lapis gimbal ring
    sc.add_ring_torus((0.0, 14.6, 0.0), 8.6, 1.6, M2, 2, rot_mat=rot_x(54.0) @ rot_y(16.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 14.6, 0.0), 10.6, 1.25, M1, 3, rot_mat=rot_x(-30.0) @ rot_y(-22.0), n_seg=22, n_sides=6)
    # Iconic triangular sundial gnomon spire pointing skyward from the dial heart
    sc.add_crystal_prism((0.0, 17.8, 0.0), (0.36, 0.93, 0.0), 9.4, 2.4, M2, 4, n_sides=4)
    # 4 cardinal sun-hour markers around the outer gimbal
    for ci in range(4):
        ca = ci * math.tau / 4.0 + 0.30
        sc.add_crystal_prism((math.cos(ca) * 9.8, 14.6 + math.sin(ca) * 8.4, 0.0), (math.cos(ca), math.sin(ca), 0.0), 3.8, 1.4, M3 if ci % 2 == 0 else M2, 5 + ci, n_sides=4)


def _build_sand_hourglass_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Amun-Ra Golden Sand-Hourglass Orb: twin stepped pyramid end-caps, brass pillars & glowing golden sand cones."""
    sc.add_beveled_box((0.0, 4.4, 0.0), (11.0, 2.8, 8.2), 0.7, M2, 1, relief=RELIEF_NEMES_STRIPES, top_scale=0.82)
    sc.add_beveled_box((0.0, 24.8, 0.0), (11.0, 2.8, 8.2), 0.7, M2, 2, relief=RELIEF_NEMES_STRIPES, top_scale=0.82)
    # Twin glowing golden sand-crystal cones meeting at waist
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, 1.0, 0.0), 9.6, 3.5, M3, 3, n_sides=6, tip_frac=0.14, taper=1.42)
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, -1.0, 0.0), 9.6, 3.5, M3, 4, n_sides=6, tip_frac=0.14, taper=1.42)
    sc.add_ring_torus((0.0, 14.6, 0.0), 2.7, 1.05, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 5.4, 0.0), (sx, 23.8, 0.0), 1.2, 1.2, M4, 6)
    sc.add_ring_torus((0.0, 14.6, 0.0), 9.8, 1.35, M1, 7, rot_mat=rot_x(28.0) @ rot_y(-24.0), n_seg=22, n_sides=6)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((0.0, 14.6 + sy * 11.4, 0.0), (0.0, sy, 0.0), 3.6, 1.75, M3, 8, n_sides=4)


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
        # 1. ENGINEER TURRETS (7) — Obelisk, Scarab, Helios, Sandstone, Sun-Disc, Ankh & Amun-Ra (dmg 80..105)
        # ======================================================================
        {
            "id": "turret_solar_obelisk_pylon",
            "name": "Tháp Pháo Đài Tưởng Niệm Thái Dương",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 80,
            "range": 29.0,
            "proj_speed": 39.0,
            "knockback": 6.8,
            "cooldown": 0.47,
            "mana_cost": 17,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "heavy",
            "desc": "80 Sát thương Tháp Pháo (17 Pháp Lực) — Bệ sa thạch khắc cổ tự dựng cột đài vàng ròng tự động phóng chùm quang tuyến mặt trời xa 29m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "parchment", 2: "solar_gold", 3: "gold_core", 4: "terracotta_brick"},
                {},
                yaw=-24.0, tilt=4.0, pitch=14.0,
                build_fn=_build_solar_obelisk_turret,
            ),
        },
        {
            "id": "turret_scarab_mortar_sentry",
            "name": "Pháo Cối Bọ Hung Cơ Khí",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 84,
            "range": 30.0,
            "proj_speed": 35.0,
            "knockback": 9.6,
            "cooldown": 0.46,
            "mana_cost": 18,
            "glow": [1.0, 0.62, 0.18],
            "held_style": "heavy",
            "desc": "84 Sát thương Tháp Pháo (18 Pháp Lực) — Vỏ giáp bọ hung đồng thau đặt trên ba chân nã liên tiếp cầu lửa hổ phách nổ tung đội hình địch xa 30m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "brass", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
                {},
                yaw=22.0, tilt=5.0, pitch=16.0,
                build_fn=_build_scarab_mortar_turret,
            ),
        },
        {
            "id": "turret_helios_mirror_beam",
            "name": "Tháp Gương Hội Tụ Nhật Quang",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 31.0,
            "proj_speed": 43.0,
            "knockback": 7.4,
            "cooldown": 0.45,
            "mana_cost": 19,
            "glow": [0.22, 0.92, 0.98],
            "held_style": "heavy",
            "desc": "88 Sát thương Tháp Pháo (19 Pháp Lực) — Chảo gương đồng mạ vàng hội tụ tia nắng qua lăng kính lưu ly bắn xuyên giáp kẻ địch tầm 31m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "aether_cyan", 2: "gold", 3: "cyan_core", 4: "parchment"},
                {},
                yaw=-18.0, tilt=-4.0, pitch=15.0,
                build_fn=_build_helios_mirror_turret,
            ),
        },
        {
            "id": "turret_sandstone_prism_gatling",
            "name": "Pháo Liên Thanh Lăng Kính Sa Thạch",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 92,
            "range": 31.0,
            "proj_speed": 44.0,
            "knockback": 7.8,
            "cooldown": 0.44,
            "mana_cost": 20,
            "glow": [0.38, 0.96, 0.48],
            "held_style": "heavy",
            "desc": "92 Sát thương Tháp Pháo (20 Pháp Lực) — Ba nòng xoay lăng kính sa thạch dẫn động bằng dây cót bọ hung xả mưa đạn quang năng tầm 31m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "parchment", 2: "emerald", 3: "lime_core", 4: "brass"},
                {"barrels": 3, "dome_r": 6.6, "barrel_style": "gatling", "relief": RELIEF_NEMES_STRIPES},
                yaw=16.0, tilt=-6.0, pitch=16.0,
            ),
        },
        {
            "id": "turret_pharaoh_sundisc_cannon",
            "name": "Đại Pháo Vầng Dương Pha-ra-ông",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 96,
            "range": 32.0,
            "proj_speed": 45.0,
            "knockback": 8.6,
            "cooldown": 0.43,
            "mana_cost": 21,
            "glow": [1.0, 0.34, 0.40],
            "held_style": "heavy",
            "desc": "96 Sát thương Tháp Pháo (21 Pháp Lực) — Đôi sừng hoàng gia nâng vầng nhật nguyệt đỏ rực tiếp năng lượng cho đại pháo nghiền nát giáp trùm xa 32m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "crimson_metal", 2: "solar_gold", 3: "crimson_core", 4: "ivory_bone"},
                {},
                yaw=-26.0, tilt=6.0, pitch=15.0,
                build_fn=_build_pharaoh_sundisc_turret,
            ),
        },
        {
            "id": "turret_ankh_arc_pylon",
            "name": "Trụ Hồ Quang Chìa Khóa Ankh",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 101,
            "range": 33.0,
            "proj_speed": 46.0,
            "knockback": 8.4,
            "cooldown": 0.42,
            "mana_cost": 22,
            "glow": [0.22, 0.92, 0.98],
            "held_style": "heavy",
            "desc": "101 Sát thương Tháp Pháo (22 Pháp Lực) — Biểu tượng Ankh hoàng kim dựng thẳng trên trụ đá phóng tia hồ quang lưu ly quét sạch mục tiêu tầm 33m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "bronze"},
                {},
                yaw=18.0, tilt=7.0, pitch=14.0,
                build_fn=_build_ankh_arc_turret,
            ),
        },
        {
            "id": "turret_amunra_pyramid_sentinel",
            "name": "Tháp Vệ Binh Kim Tự Tháp Amun-Ra",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 105,
            "range": 35.0,
            "proj_speed": 49.0,
            "knockback": 9.4,
            "cooldown": 0.41,
            "mana_cost": 23,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "heavy",
            "desc": "105 Sát thương Tháp Pháo (23 Pháp Lực) — Đỉnh kim tự tháp lơ lửng giữa đôi cánh thần ưng Amun-Ra chiếu tia thái dương hủy diệt tầm 35m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-28.0, tilt=-5.0, pitch=18.0,
                build_fn=_build_amunra_pyramid_turret,
            ),
        },

        # ======================================================================
        # 2. ENGINEER RAILGUNS (7) — 257.7..384.0 DPS (Cap <= 390)
        # ======================================================================
        {
            "id": "railgun_sandstone_obelisk_lance",
            "name": "Súng Điện Từ Mũi Obelisk Sa Thạch",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 70,
            "range": 29.0,
            "beam_range": 29.0,
            "proj_speed": 44.0,
            "knockback": 8.8,
            "cooldown": 0.52,
            "mana_cost": 15,
            "crit_bonus": 0.17,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.62, 0.18],
            "held_style": "raised",
            "desc": "70 Sát thương Quang Điện (15 Pháp Lực · +17% Chí mạng) — Thân súng ốp bia sa thạch phóng mũi thương hổ phách xuyên thẳng hàng địch 29m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "parchment", 2: "brass", 3: "flame_core", 4: "terracotta_brick"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_obelisk_lance_railgun,
            ),
        },
        {
            "id": "railgun_scarab_solar_carbine",
            "name": "Súng Trường Điện Từ Bọ Hung Vàng",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 75,
            "range": 30.0,
            "beam_range": 30.0,
            "proj_speed": 46.0,
            "knockback": 9.2,
            "cooldown": 0.51,
            "mana_cost": 16,
            "crit_bonus": 0.19,
            "kin_mode": "accel_lance",
            "glow": [0.38, 0.96, 0.48],
            "held_style": "raised",
            "desc": "75 Sát thương Quang Điện (16 Pháp Lực · +19% Chí mạng) — Bầu tích điện bọ hung ngọc lục bảo tăng tốc chùm tia nắng xuyên thủng giáp địch xa 30m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "oak_wood"},
                {"coils": 3, "length": 25.4, "gun_style": "carbine", "relief": RELIEF_CHITIN},
                yaw=16.0, tilt=-42.0, pitch=14.0,
            ),
        },
        {
            "id": "railgun_helios_mirror_rifle",
            "name": "Súng Quang Năng Gương Mặt Trời",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 79,
            "range": 31.0,
            "beam_range": 31.0,
            "proj_speed": 48.0,
            "knockback": 9.8,
            "cooldown": 0.50,
            "mana_cost": 17,
            "crit_bonus": 0.20,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.84, 0.24],
            "held_style": "raised",
            "desc": "79 Sát thương Quang Điện (17 Pháp Lực · +20% Chí mạng) — Cặp vây gương mặt trời mạ vàng phản xạ chùm quang tuyến thiêu đốt mọi mục tiêu xa 31m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "brass", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
                {},
                yaw=-12.0, tilt=-46.0, pitch=15.0,
                build_fn=_build_helios_mirror_railgun,
            ),
        },
        {
            "id": "railgun_mirage_quartz_sniper",
            "name": "Súng Bắn Tỉa Thạch Anh Ảo Ảnh",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 84,
            "range": 33.0,
            "beam_range": 33.0,
            "proj_speed": 51.0,
            "knockback": 10.6,
            "cooldown": 0.50,
            "mana_cost": 18,
            "crit_bonus": 0.23,
            "kin_mode": "accel_lance",
            "glow": [0.98, 0.40, 0.76],
            "held_style": "raised",
            "desc": "84 Sát thương Quang Điện (18 Pháp Lực · +23% Chí mạng) — Ống ngắm thạch anh ảo ảnh nhìn xuyên bão cát và khóa chuẩn điểm yếu kẻ địch xa 33m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "rose_gold", 2: "paladin_ivory", 3: "magenta_core", 4: "royal_velvet"},
                {"coils": 4, "length": 28.4, "gun_style": "sniper", "relief": RELIEF_FLUTED_ARMOR},
                yaw=24.0, tilt=-34.0, pitch=16.0,
            ),
        },
        {
            "id": "railgun_lapis_hieroglyph_gauss",
            "name": "Pháo Gia Tốc Cổ Tự Lưu Ly",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 89,
            "range": 34.0,
            "beam_range": 34.0,
            "proj_speed": 53.0,
            "knockback": 11.2,
            "cooldown": 0.50,
            "mana_cost": 19,
            "crit_bonus": 0.25,
            "kin_mode": "accel_lance",
            "glow": [0.22, 0.92, 0.98],
            "held_style": "raised",
            "desc": "89 Sát thương Quang Điện (19 Pháp Lực · +25% Chí mạng) — Bốn cầu cảm ứng khắc cổ tự lưu ly gia tốc tia sáng xanh ngọc cắt nát lớp giáp dày xa 34m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {"coils": 4, "length": 27.0, "gun_style": "gauss", "relief": RELIEF_NEMES_STRIPES},
                yaw=-28.0, tilt=-38.0, pitch=15.0,
            ),
        },
        {
            "id": "railgun_pharaoh_ankh_accelerator",
            "name": "Súng Xung Nhịp Ankh Pha-ra-ông",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 95,
            "range": 35.0,
            "beam_range": 35.0,
            "proj_speed": 56.0,
            "knockback": 12.0,
            "cooldown": 0.50,
            "mana_cost": 21,
            "crit_bonus": 0.27,
            "kin_mode": "accel_lance",
            "glow": [0.22, 0.92, 0.98],
            "held_style": "raised",
            "desc": "95 Sát thương Quang Điện (21 Pháp Lực · +27% Chí mạng) — Vòng tụ điện Ankh hoàng kim giải phóng luồng xung kích xuyên phá hàng phòng ngự xa 35m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "chrono_teal", 2: "solar_gold", 3: "cyan_core", 4: "parchment"},
                {},
                yaw=12.0, tilt=-48.0, pitch=17.0,
                build_fn=_build_pharaoh_ankh_railgun,
            ),
        },
        {
            "id": "railgun_amunra_obelisk_cannon",
            "name": "Đại Pháo Thương Thái Dương Amun-Ra",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 101,
            "range": 37.0,
            "beam_range": 37.0,
            "proj_speed": 60.0,
            "knockback": 13.0,
            "cooldown": 0.50,
            "mana_cost": 23,
            "crit_bonus": 0.30,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.84, 0.24],
            "held_style": "raised",
            "desc": "101 Sát thương Quang Điện (23 Pháp Lực · +30% Chí mạng) — Tuyệt tác pháo cánh ưng bạch kim phóng chùm quang thương Amun-Ra xuyên thẳng 37m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "starlight_blue"},
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_amunra_obelisk_railgun,
            ),
        },

        # ======================================================================
        # 3. ENGINEER DRONES (6) — Scarab, Horus, Canopic, Mirage, Anubis & Amun-Ra (dmg 76..100)
        # ======================================================================
        {
            "id": "drone_golden_scarab_recon",
            "name": "Phi Cơ Trinh Sát Bọ Hung Vàng",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 76,
            "range": 28.0,
            "proj_speed": 39.0,
            "knockback": 6.0,
            "cooldown": 0.41,
            "mana_cost": 17,
            "glow": [0.38, 0.96, 0.48],
            "held_style": "heavy",
            "desc": "76 Sát thương Phi Cơ Hộ Vệ (17 Pháp Lực) — Bọ hung máy bằng vàng thau nâng quả cầu nắng lục bảo bay quanh chủ nhân bắn tia truy kích tầm 28m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "brass", 2: "solar_gold", 3: "lime_core", 4: "emerald"},
                {},
                yaw=-22.0, tilt=6.0, pitch=14.0,
                build_fn=_build_golden_scarab_drone,
            ),
        },
        {
            "id": "drone_horus_falcon_sun",
            "name": "Phi Cơ Chim Ưng Thái Dương Horus",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 81,
            "range": 29.0,
            "proj_speed": 41.0,
            "knockback": 6.4,
            "cooldown": 0.40,
            "mana_cost": 18,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "heavy",
            "desc": "81 Sát thương Phi Cơ Hộ Vệ (18 Pháp Lực) — Chim ưng máy đội vầng nhật luân sải cánh đồng vàng sà xuống tung đòn quang tuyến sắc lẹm tầm 29m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=20.0, tilt=-8.0, pitch=15.0,
                build_fn=_build_horus_falcon_drone,
            ),
        },
        {
            "id": "drone_canopic_guardian_pod",
            "name": "Phi Cơ Hộ Vệ Bình Canopic",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 86,
            "range": 30.0,
            "proj_speed": 42.0,
            "knockback": 6.8,
            "cooldown": 0.39,
            "mana_cost": 19,
            "glow": [0.22, 0.92, 0.98],
            "held_style": "heavy",
            "desc": "86 Sát thương Phi Cơ Hộ Vệ (19 Pháp Lực) — Bình Canopic sa thạch gắn vòng con quay và đôi pháo quang tự động xoay vòng bảo vệ chủ nhân xa 30m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "parchment", 2: "gold", 3: "cyan_core", 4: "chrono_teal"},
                {},
                yaw=-16.0, tilt=12.0, pitch=16.0,
                build_fn=_build_canopic_guardian_drone,
            ),
        },
        {
            "id": "drone_mirage_prism_swarmer",
            "name": "Phi Cơ Lăng Kính Ảo Ảnh",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 91,
            "range": 31.0,
            "proj_speed": 44.0,
            "knockback": 7.2,
            "cooldown": 0.38,
            "mana_cost": 20,
            "glow": [0.98, 0.40, 0.76],
            "held_style": "heavy",
            "desc": "91 Sát thương Phi Cơ Hộ Vệ (20 Pháp Lực) — Bốn cánh quạt thạch anh hồng đẩy tốc độ cực cao đánh chặn mục tiêu cơ động bằng tia ảo ảnh tầm 31m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "rose_gold", 2: "paladin_ivory", 3: "magenta_core", 4: "brass"},
                {"rotors": 4, "ring_r": 9.8, "drone_style": "interceptor", "relief": RELIEF_BROCADE},
                yaw=26.0, tilt=-14.0, pitch=14.0,
            ),
        },
        {
            "id": "drone_anubis_sand_seeker",
            "name": "Phi Cơ Truy Kích Bão Cát Anubis",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 96,
            "range": 32.0,
            "proj_speed": 46.0,
            "knockback": 7.6,
            "cooldown": 0.37,
            "mana_cost": 21,
            "glow": [0.72, 0.36, 1.0],
            "held_style": "heavy",
            "desc": "96 Sát thương Phi Cơ Hộ Vệ (21 Pháp Lực) — Thân giáp đầu sói Anubis mạ vàng ròng khóa mục tiêu bằng mắt thạch anh tím và nã tia truy sát xa 32m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "aether_violet", 2: "solar_gold", 3: "void_core", 4: "ivory_bone"},
                {},
                yaw=-28.0, tilt=15.0, pitch=16.0,
                build_fn=_build_anubis_seeker_drone,
            ),
        },
        {
            "id": "drone_amunra_solar_eye",
            "name": "Phi Cơ Thiên Nhãn Mặt Trời Amun-Ra",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 100,
            "range": 34.0,
            "proj_speed": 48.0,
            "knockback": 8.2,
            "cooldown": 0.36,
            "mana_cost": 23,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "heavy",
            "desc": "100 Sát thương Phi Cơ Hộ Vệ (23 Pháp Lực) — Biểu tượng Thiên Nhãn Amun-Ra bay lơ lửng tự động soi thấu chiến trường và phóng tia thái dương tầm 34m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "aether_cyan", 2: "solar_gold", 3: "gold_core", 4: "paladin_ivory"},
                {},
                yaw=14.0, tilt=-16.0, pitch=17.0,
                build_fn=_build_amunra_eye_drone,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA / SOLAR-ARC COILS (6) — 261.1..381.0 DPS (Cap <= 390)
        # ======================================================================
        {
            "id": "tesla_amber_sun_arc",
            "name": "Súng Hồ Quang Tụ Hổ Phách",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 60,
            "range": 27.0,
            "proj_speed": 35.0,
            "knockback": 6.4,
            "cooldown": 0.36,
            "mana_cost": 14,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.62, 0.18],
            "held_style": "raised",
            "desc": "60 Sát thương Hồ Quang (14 Pháp Lực · 2 Tia) — Hai bầu tụ nhựa hổ phách nạp ánh nắng phóng cặp tia sét nóng rực xuyên địch tầm 27m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "honey_amber", 2: "brass", 3: "flame_core", 4: "bronze"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_amber_sun_arc_gun,
            ),
        },
        {
            "id": "tesla_scarab_voltaic_coil",
            "name": "Cuộn Cao Thế Bọ Hung Sa Mạc",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 51,
            "range": 28.0,
            "proj_speed": 36.0,
            "knockback": 6.8,
            "cooldown": 0.36,
            "mana_cost": 15,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.38, 0.96, 0.48],
            "held_style": "raised",
            "desc": "51 Sát thương Hồ Quang (15 Pháp Lực · 3 Tia) — Ba vòng cảm ứng đồng vàng kẹp lõi bọ hung xả ba luồng sét lục bảo đâm xuyên hàng ngũ kẻ địch.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "jade", 2: "solar_gold", 3: "lime_core", 4: "bronze"},
                {"rings": 3, "relief": RELIEF_CHITIN},
                yaw=18.0, tilt=-42.0, pitch=15.0,
            ),
        },
        {
            "id": "tesla_lapis_obelisk_inductor",
            "name": "Máy Phóng Hồ Quang Cổ Tự Lưu Ly",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 55,
            "range": 29.0,
            "proj_speed": 37.0,
            "knockback": 7.2,
            "cooldown": 0.36,
            "mana_cost": 16,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.22, 0.92, 0.98],
            "held_style": "raised",
            "desc": "55 Sát thương Hồ Quang (16 Pháp Lực · 3 Tia) — Trụ cổ tự mini kẹp giữa hai ngàm rắn hổ mang phóng ba tia hồ quang lưu ly sắc lẹm tầm 29m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "starlight_blue", 2: "parchment", 3: "cyan_core", 4: "solar_gold"},
                {},
                yaw=-26.0, tilt=-32.0, pitch=14.0,
                build_fn=_build_lapis_obelisk_inductor,
            ),
        },
        {
            "id": "tesla_helios_twin_arc",
            "name": "Pháo Song Nòng Hồ Quang Nhật Quang",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 53,
            "range": 30.0,
            "proj_speed": 39.0,
            "knockback": 7.6,
            "cooldown": 0.36,
            "mana_cost": 18,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.84, 0.24],
            "held_style": "raised",
            "desc": "53 Sát thương Hồ Quang (18 Pháp Lực · 4 Tia) — Song nòng đồng vàng nối cầu cao thế xả bốn luồng sét thái dương chói lòa xé toạc giáp trùm!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "copper", 2: "solar_gold", 3: "gold_core", 4: "terracotta_brick"},
                {},
                yaw=22.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_helios_twin_arc_gun,
            ),
        },
        {
            "id": "tesla_mirage_sandstorm_emitter",
            "name": "Máy Phát Bão Sét Cát Vàng",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 57,
            "range": 31.0,
            "proj_speed": 41.0,
            "knockback": 8.0,
            "cooldown": 0.36,
            "mana_cost": 19,
            "proj_count": 4,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.98, 0.40, 0.76],
            "held_style": "raised",
            "desc": "57 Sát thương Hồ Quang (19 Pháp Lực · 4 Tia) — Tụ quang thạch anh ảo ảnh tạo lưới bốn tia sét hồng cát vàng giật lan khắp chiến trường.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "rose_gold", 2: "parchment", 3: "magenta_core", 4: "royal_velvet"},
                {"rings": 4, "relief": RELIEF_BROCADE},
                yaw=-12.0, tilt=-46.0, pitch=16.0,
            ),
        },
        {
            "id": "tesla_amunra_solar_dish_coil",
            "name": "Chảo Sấm Thái Dương Amun-Ra",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 57,
            "range": 33.0,
            "proj_speed": 44.0,
            "knockback": 8.8,
            "cooldown": 0.42,
            "mana_cost": 21,
            "proj_count": 5,
            "spread_deg": 18.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.34, 0.40],
            "held_style": "raised",
            "desc": "57 Sát thương Hồ Quang (21 Pháp Lực · 5 Tia) — Chảo gương bạch kim viền vàng ròng hội tụ lôi đình Amun-Ra xả năm tia sét hồng ngọc hủy diệt!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "crimson_core", 4: "blood_ruby"},
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_amunra_solar_dish_tesla,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — ALL 6 DISTINCT SILHOUETTES (259.4..381.5 DPS)
        # ======================================================================
        {
            "id": "wrench_sandstone_caliper",
            "name": "Cờ Lê Kẹp Đá Sa Thạch",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 83,
            "range": 4.1,
            "knockback": 9.0,
            "cooldown": 0.32,
            "mana_cost": 5,
            "glow": [1.0, 0.62, 0.18],
            "held_style": "tool",
            "desc": "83 Sát thương Kỹ Sư (5 Pháp Lực) — Ngàm kẹp đá sa thạch bọc đồng thau đánh văng địch và ép xung toàn bộ Tháp Pháo tăng tốc bắn vượt ngưỡng.",
            "sculpt": _sculpt(
                "wrench",
                {1: "parchment", 2: "brass", 3: "flame_core", 4: "terracotta_brick"},
                {},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_sandstone_caliper_wrench,
            ),
        },
        {
            "id": "wrench_solar_sundial_wheel",
            "name": "Cờ Lê Vô-Lăng Nhật Khuê",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 4.3,
            "knockback": 9.6,
            "cooldown": 0.31,
            "mana_cost": 6,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "tool",
            "desc": "88 Sát thương Kỹ Sư (6 Pháp Lực) — Tay quay sáu tia nhật khuê bằng vàng ròng căn chỉnh góc chiếu gương và khuếch đại công suất Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "solar_gold", 2: "starlight_blue", 3: "gold_core", 4: "bronze"},
                {},
                yaw=20.0, tilt=34.0, pitch=15.0,
                build_fn=_build_solar_sundial_wheel_wrench,
            ),
        },
        {
            "id": "wrench_scarab_mandible_ratchet",
            "name": "Cờ Lê Bánh Cóc Càng Bọ Hung",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 93,
            "range": 4.4,
            "knockback": 10.2,
            "cooldown": 0.30,
            "mana_cost": 7,
            "glow": [0.38, 0.96, 0.48],
            "held_style": "tool",
            "desc": "93 Sát thương Kỹ Sư (7 Pháp Lực) — Đôi càng bọ hung đồng vàng kẹp lăng kính lục bảo đập nát giáp địch và nạp xung dây chuyền cho Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "brass"},
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_scarab_mandible_ratchet,
            ),
        },
        {
            "id": "wrench_ankh_key_spanner",
            "name": "Cờ Lê Chìa Khóa Ankh Hoàng Kim",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 97,
            "range": 4.6,
            "knockback": 10.8,
            "cooldown": 0.29,
            "mana_cost": 8,
            "glow": [0.22, 0.92, 0.98],
            "held_style": "tool",
            "desc": "97 Sát thương Kỹ Sư (8 Pháp Lực) — Đầu khóa hình Ankh thiêng ôm tinh thể lưu ly giáng đòn chấn động và kích hoạt quá tải hỏa lực Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "chrono_teal", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=22.0, tilt=-34.0, pitch=15.0,
                build_fn=_build_ankh_key_wrench,
            ),
        },
        {
            "id": "wrench_obelisk_twin_socket",
            "name": "Cờ Lê Hai Đầu Khắc Cổ Tự",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 100,
            "range": 4.7,
            "knockback": 11.4,
            "cooldown": 0.28,
            "mana_cost": 8,
            "glow": [0.98, 0.40, 0.76],
            "held_style": "tool",
            "desc": "100 Sát thương Kỹ Sư (8 Pháp Lực) — Khóa hai đầu đồng hồng khắc ký tự kim tự tháp vung cực nhanh và đồng bộ gia tốc toàn bộ trận địa pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "rose_gold", 2: "paladin_ivory", 3: "magenta_core", 4: "terracotta_brick"},
                {"jaw_span": 7.4, "length": 30.2, "double_end": True, "relief": RELIEF_NEMES_STRIPES},
                yaw=-12.0, tilt=-46.0, pitch=17.0,
            ),
        },
        {
            "id": "wrench_amunra_tuning_scepter",
            "name": "Cờ Lê Âm Thoa Thái Dương Amun-Ra",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 103,
            "range": 4.9,
            "knockback": 12.2,
            "cooldown": 0.27,
            "mana_cost": 9,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "tool",
            "desc": "103 Sát thương Kỹ Sư (9 Pháp Lực) — Âm thoa vương trượng bạch kim ôm lõi mặt trời đập choáng trùm và cộng hưởng ép xung toàn bộ khí tài!",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "starlight_blue"},
                {},
                yaw=26.0, tilt=-28.0, pitch=16.0,
                build_fn=_build_amunra_tuning_scepter_wrench,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — 258.3..379.6 DPS (Cap <= 390)
        # ======================================================================
        {
            "id": "mine_sandstone_pressure_jar",
            "name": "Mìn Bình Canopic Áp Suất Cát",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 76,
            "range": 21.0,
            "proj_speed": 21.0,
            "knockback": 9.6,
            "cooldown": 0.48,
            "mana_cost": 13,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.62, 0.18],
            "held_style": "heavy",
            "desc": "76 Sát thương Mìn Nổ (13 Pháp Lực · 2 Quả) — Đôi bình Canopic nén khí nóng sa mạc kích nổ khi kẻ địch áp sát tạo sóng chấn động rực lửa.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "parchment", 2: "brass", 3: "flame_core", 4: "terracotta_brick"},
                {},
                yaw=24.0, tilt=-8.0, pitch=13.0,
                build_fn=_build_canopic_pressure_mine,
            ),
        },
        {
            "id": "mine_scarab_burrow_charge",
            "name": "Mìn Bọ Hung Ẩn Cát",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 82,
            "range": 22.0,
            "proj_speed": 22.0,
            "knockback": 10.2,
            "cooldown": 0.47,
            "mana_cost": 14,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [0.38, 0.96, 0.48],
            "held_style": "heavy",
            "desc": "82 Sát thương Mìn Nổ (14 Pháp Lực · 2 Quả) — Cặp bọ hung cơ khí sáu chân bám chặt xuống cát kích nổ lõi năng lượng lục bảo đánh bật quân địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "bronze"},
                {},
                yaw=-20.0, tilt=4.0, pitch=15.0,
                build_fn=_build_scarab_burrow_mine,
            ),
        },
        {
            "id": "mine_amber_solar_cluster",
            "name": "Mìn Chùm Mảnh Hổ Phách Nắng Gắt",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 79,
            "range": 23.0,
            "proj_speed": 22.5,
            "knockback": 10.8,
            "cooldown": 0.50,
            "mana_cost": 16,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.84, 0.24],
            "held_style": "heavy",
            "desc": "79 Sát thương Mìn Nổ (16 Pháp Lực · 3 Quả) — Bộ ba quả cầu sáu ngòi đồng vàng nhồi tinh thể hổ phách nổ dây chuyền quét sạch đám đông.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "honey_amber", 2: "solar_gold", 3: "gold_core", 4: "copper"},
                {"spikes": 6, "relief": RELIEF_VORONOI_BASALT},
                yaw=16.0, tilt=12.0, pitch=16.0,
            ),
        },
        {
            "id": "mine_mirage_prism_pod",
            "name": "Mìn Lăng Kính Ảo Ảnh Sa Mạc",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 86,
            "range": 23.5,
            "proj_speed": 23.0,
            "knockback": 11.4,
            "cooldown": 0.50,
            "mana_cost": 17,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.98, 0.40, 0.76],
            "held_style": "heavy",
            "desc": "86 Sát thương Mìn Nổ (17 Pháp Lực · 3 Quả) — Chùm ba khối thạch anh ảo ảnh lơ lửng giữa hai vòng gương kích nổ chùm tia khúc xạ thiêu rụi kẻ thù.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "rose_gold", 2: "solar_gold", 3: "magenta_core", 4: "paladin_ivory"},
                {},
                yaw=-28.0, tilt=10.0, pitch=18.0,
                build_fn=_build_mirage_prism_pod_mine,
            ),
        },
        {
            "id": "mine_anubis_curse_orb",
            "name": "Mìn Nguyền Sa Thạch Anubis",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 92,
            "range": 24.5,
            "proj_speed": 23.5,
            "knockback": 12.0,
            "cooldown": 0.50,
            "mana_cost": 19,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.72, 0.36, 1.0],
            "held_style": "heavy",
            "desc": "92 Sát thương Mìn Nổ (19 Pháp Lực · 3 Quả) — Ba quả cầu tám ngòi khảm thạch anh tím Anubis giải phóng vụ nổ cổ ngữ xuyên phá lớp giáp cứng.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "aether_violet", 2: "gold", 3: "void_core", 4: "chrono_navy"},
                {"spikes": 8, "relief": RELIEF_NEMES_STRIPES},
                yaw=-14.0, tilt=-14.0, pitch=17.0,
            ),
        },
        {
            "id": "mine_amunra_pyramid_detonator",
            "name": "Mìn Kim Tự Tháp Thái Dương Amun-Ra",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 96,
            "range": 25.5,
            "proj_speed": 24.5,
            "knockback": 13.0,
            "cooldown": 0.49,
            "mana_cost": 20,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.22, 0.92, 0.98],
            "held_style": "heavy",
            "desc": "96 Sát thương Mìn Nổ (20 Pháp Lực · 3 Quả) — Bộ ba kim tự tháp mini nạm vàng nén năng lượng lưu ly đánh sập mọi phòng tuyến kiên cố nhất!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=26.0, tilt=-6.0, pitch=18.0,
                build_fn=_build_amunra_pyramid_mine,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & PICKAXES (4) — power 255..295 | combat 225..270 DPS (< Melee min 285!)
        # ======================================================================
        {
            "id": "drill_sandstone_obelisk_auger",
            "name": "Mũi Khoan Xoắn Sa Thạch Cổ",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 255,
            "mine_dps": 420.0,
            "damage": 45,
            "range": 4.0,
            "knockback": 7.0,
            "cooldown": 0.20,
            "glow": [1.0, 0.62, 0.18],
            "held_style": "tool",
            "desc": "Sức đào 255 (Tốc phá đá 420 mỗi giây) — Mũi khoan năm rãnh đồng thau dẫn động bằng dây cót bọ hung khoét xuyên tầng sa thạch cổ đại.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "brass", 2: "parchment", 3: "flame_core", 4: "bronze"},
                {"flutes": 5, "relief": RELIEF_NEMES_STRIPES},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "pickaxe_scarab_gold_breaker",
            "name": "Cúp Đập Quặng Bọ Hung Hoàng Kim",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 268,
            "mine_dps": 460.0,
            "damage": 48,
            "range": 4.2,
            "knockback": 7.6,
            "cooldown": 0.20,
            "glow": [0.38, 0.96, 0.48],
            "held_style": "tool",
            "desc": "Sức đào 268 (Tốc phá đá 460 mỗi giây) — Lưỡi cúp đôi rèn từ đồng vàng nạm lục bảo bổ vỡ quặng thái dương và khối đá cổ ngữ nhẹ nhàng.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "solar_gold", 2: "emerald", 3: "lime_core", 4: "oak_wood"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0,
                build_fn=_build_scarab_gold_pickaxe,
            ),
        },
        {
            "id": "drill_helios_twin_sandbore",
            "name": "Máy Khoan Đôi Quang Nhiệt Cát Vàng",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 282,
            "mine_dps": 505.0,
            "damage": 51,
            "range": 4.3,
            "knockback": 8.0,
            "cooldown": 0.20,
            "glow": [0.22, 0.92, 0.98],
            "held_style": "tool",
            "desc": "Sức đào 282 (Tốc phá đá 505 mỗi giây) — Cặp mũi xoắn ngược chiều làm mát bằng lưu ly nghiền nát mọi mạch khoáng cứng rắn dưới lòng sa mạc!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_helios_twin_sandbore,
            ),
        },
        {
            "id": "drill_amunra_prism_laser",
            "name": "Mũi Cắt Quang Lăng Amun-Ra",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 295,
            "mine_dps": 550.0,
            "damage": 54,
            "range": 4.5,
            "knockback": 8.4,
            "cooldown": 0.20,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "tool",
            "desc": "Sức đào 295 (Tốc phá đá 550 mỗi giây) — Ba vòng gương vàng hội tụ mũi lăng kính thái dương xẻ ngọt mọi tầng đá kim tự tháp cổ xưa nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "terracotta_brick"},
                {},
                yaw=24.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_amunra_prism_drill,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE (4) — Khopesh, Obelisk Claymore, Horus Sunwing & Amun-Ra (293.5..377.8 DPS >= 285!)
        # ======================================================================
        {
            "id": "sword_pharaoh_khopesh_blade",
            "name": "Loan Đao Khopesh Vàng Sa Mạc",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 53,
            "range": 4.1,
            "proj_speed": 33.0,
            "knockback": 9.0,
            "cooldown": 0.31,
            "proj_count": 1,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.62, 0.18],
            "held_style": "tool",
            "desc": "53 Sát thương Cận Chiến — Lưỡi loan đao Khopesh cong sắc lẹm viền hổ phách chém chớp nhoáng và phóng luồng cát lửa ziczac xuyên địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "solar_gold", 2: "brass", 3: "flame_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=13.0, icon_fill=27.2,
                build_fn=_build_pharaoh_khopesh,
            ),
        },
        {
            "id": "sword_sandstone_obelisk_claymore",
            "name": "Trọng Kiếm Bia Đá Sa Thạch",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 49,
            "range": 4.4,
            "proj_speed": 31.0,
            "knockback": 11.2,
            "cooldown": 0.37,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": [0.22, 0.92, 0.98],
            "held_style": "tool",
            "desc": "49 Sát thương Cận Chiến (2 Sóng Cổ Tự) — Bản kiếm sa thạch nạm rãnh lưu ly bổ xuống quét đôi làn sóng ánh sáng xanh ngọc nghiền nát địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "parchment", 2: "solar_gold", 3: "cyan_core", 4: "terracotta_brick"},
                {},
                yaw=16.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_obelisk_claymore,
            ),
        },
        {
            "id": "sword_horus_sunwing_greatsword",
            "name": "Đại Kiếm Cánh Ưng Mặt Trời Horus",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 53,
            "range": 4.5,
            "proj_speed": 35.0,
            "knockback": 11.8,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": [0.38, 0.96, 0.48],
            "held_style": "tool",
            "desc": "53 Sát thương Cận Chiến (2 Tia Kiếm) — Chắn tay cánh chim ưng Horus mạ vàng kết hợp lưỡi ngọc lục bảo xả cặp kiếm khí xuyên giáp cực nhanh!",
            "sculpt": _sculpt(
                "sword",
                {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "paladin_ivory"},
                {},
                yaw=-12.0, tilt=-46.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_horus_sunwing_sword,
            ),
        },
        {
            "id": "sword_amunra_solar_zenith",
            "name": "Thần Kiếm Vầng Dương Amun-Ra",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 56,
            "range": 4.7,
            "proj_speed": 36.0,
            "knockback": 12.6,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": [1.0, 0.34, 0.40],
            "held_style": "tool",
            "desc": "56 Sát thương Cận Chiến (2 Sóng Thái Dương) — Trọng kiếm bạch kim ôm vầng nhật nguyệt đỏ rực phóng đôi sóng mặt trời chẻ đôi giáp trùm!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "solar_gold", 3: "crimson_core", 4: "blood_ruby"},
                {},
                yaw=24.0, tilt=-30.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_amunra_solar_greatsword,
            ),
        },

        # ======================================================================
        # 9. RANGER (4) — Sand-Viper Bow, Scarab Crossbow, Horus Bow & Helios Sun-Rifle (262.5..384.4 DPS)
        # ======================================================================
        {
            "id": "bow_sand_viper_compound",
            "name": "Cung Ròng Rọc Rắn Hổ Cát Vàng",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 54,
            "range": 27.0,
            "proj_speed": 36.0,
            "knockback": 6.6,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.17,
            "kin_mode": "straight",
            "glow": [1.0, 0.62, 0.18],
            "held_style": "raised",
            "desc": "54 Sát thương Xạ Thủ (2 Mũi Tên · +17% Chí mạng) — Ròng rọc đồng vàng kéo căng dây cung phóng đôi mũi tên lửa hổ phách xuyên địch tầm 27m.",
            "sculpt": _sculpt(
                "bow",
                {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0, icon_fill=26.8,
                build_fn=_build_sand_viper_compound_bow,
            ),
        },
        {
            "id": "crossbow_scarab_repeater",
            "name": "Nỏ Liên Thanh Bọ Hung Cơ Khí",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 58,
            "range": 28.0,
            "proj_speed": 39.0,
            "knockback": 7.2,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.20,
            "kin_mode": "accel_lance",
            "glow": [0.38, 0.96, 0.48],
            "held_style": "raised",
            "desc": "58 Sát thương Xạ Thủ (2 Tiễn · +20% Chí mạng) — Dây cót bọ hung nạp tiễn tự động xả liên thanh hai mũi tiễn lục bảo gia tốc cực mạnh.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "emerald", 2: "brass", 3: "lime_core", 4: "mahogany"},
                {"span": 12.6, "relief": RELIEF_CHITIN},
                yaw=18.0, tilt=-40.0, pitch=14.0,
            ),
        },
        {
            "id": "bow_horus_gold_recurve",
            "name": "Thần Cung Cánh Vàng Horus",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 48,
            "range": 30.0,
            "proj_speed": 42.0,
            "knockback": 7.4,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.23,
            "kin_mode": "sine_slither",
            "glow": [0.22, 0.92, 0.98],
            "held_style": "raised",
            "desc": "48 Sát thương Xạ Thủ (3 Tên · +23% Chí mạng) — Đôi cánh cung chạm lông chim ưng vàng bắn ba mũi tên lưu ly lượn sóng truy sát trùm tầm 30m.",
            "sculpt": _sculpt(
                "bow",
                {1: "solar_gold", 2: "starlight_blue", 3: "cyan_core", 4: "brass"},
                {},
                yaw=-14.0, tilt=-44.0, pitch=16.0, icon_fill=27.0,
                build_fn=_build_horus_winged_bow,
            ),
        },
        {
            "id": "rifle_helios_sun_hunter",
            "name": "Súng Săn Quang Kính Mặt Trời",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 53,
            "range": 33.0,
            "proj_speed": 47.0,
            "knockback": 8.0,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.27,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.84, 0.24],
            "held_style": "raised",
            "desc": "53 Sát thương Xạ Thủ (3 Phát · +27% Chí mạng) — Súng săn báng gỗ sa mạc gắn cánh gương mặt trời xả loạt ba tia quang tiễn xa 33m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "oak_wood"},
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_helios_sun_rifle,
            ),
        },

        # ======================================================================
        # 10. MAGE (3) — Pyramid Codex, Ankh Solar Staff & Amun-Ra Scepter (275.0..383.3 DPS)
        # ======================================================================
        {
            "id": "tome_pyramid_hieroglyph_codex",
            "name": "Cổ Thư Tượng Hình Kim Tự Tháp",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 56,
            "range": 26.0,
            "proj_speed": 31.0,
            "knockback": 6.8,
            "cooldown": 0.32,
            "mana_cost": 15,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": [0.22, 0.92, 0.98],
            "held_style": "heavy",
            "desc": "56 Sát thương Phép (15 Pháp Lực · 2 Cầu Truy Kích) — Phiến cổ thư lưu ly nạm lá vàng khắc mật chú mặt trời phóng đôi cầu quang năng săn đuổi địch.",
            "sculpt": _sculpt(
                "tome",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "parchment"},
                {"relief": RELIEF_NEMES_STRIPES},
                yaw=-20.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "staff_ankh_solar_prism",
            "name": "Trượng Chìa Khóa Ankh Nhật Quang",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 52,
            "range": 28.0,
            "proj_speed": 34.0,
            "knockback": 7.2,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.62, 0.18],
            "held_style": "raised",
            "desc": "52 Sát thương Phép (17 Pháp Lực · 3 Tia) — Đầu trượng Ankh hoàng kim kẹp lăng kính hổ phách phóng ba luồng sét mặt trời ziczac sắc lẹm tầm 28m.",
            "sculpt": _sculpt(
                "staff",
                {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "oak_wood"},
                {},
                yaw=18.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_ankh_solar_staff,
            ),
        },
        {
            "id": "staff_amunra_sun_scepter",
            "name": "Quyền Trượng Vầng Dương Amun-Ra",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 59,
            "range": 30.0,
            "proj_speed": 37.0,
            "knockback": 8.0,
            "cooldown": 0.36,
            "mana_cost": 20,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": [1.0, 0.84, 0.24],
            "held_style": "raised",
            "desc": "59 Sát thương Phép (20 Pháp Lực · 3 Tia) — Cặp sừng hoàng kim nâng vầng thái dương Amun-Ra xả ba luồng hào quang chói lòa xuyên giáp trùm!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "starlight_blue"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_amunra_sun_scepter,
            ),
        },

        # ======================================================================
        # 11. SUMMONER (3) — 2x Egyptian Whips + 1x Golden Scarab Swarm Staff (300.0..383.3 DPS)
        # ======================================================================
        {
            "id": "whip_cobra_gold_lash",
            "name": "Roi Hổ Mang Vàng Hoàng Gia",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 56,
            "range": 5.9,
            "proj_speed": 33.0,
            "knockback": 7.2,
            "cooldown": 0.32,
            "glow": [1.0, 0.62, 0.18],
            "held_style": "tool",
            "desc": "56 Sát thương Triệu Hồi — Quất dây vảy hổ mang vàng khắc Ấn Tập Trung tăng hai mươi phần trăm sát thương bầy triệu hồi trong năm giây.",
            "sculpt": _sculpt(
                "whip",
                {1: "solar_gold", 2: "terracotta_brick", 3: "flame_core", 4: "bronze"},
                {"relief": RELIEF_SCALES},
                yaw=-24.0, tilt=-28.0, pitch=14.0, icon_fill=26.4,
            ),
        },
        {
            "id": "whip_pharaoh_flail_scourge",
            "name": "Song Roi Vương Trượng Pha-ra-ông",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 67,
            "range": 6.3,
            "proj_speed": 36.0,
            "knockback": 8.0,
            "cooldown": 0.30,
            "glow": [0.22, 0.92, 0.98],
            "held_style": "tool",
            "desc": "67 Sát thương Triệu Hồi — Vương trượng Nekhakha song roi xâu hạt vàng và lưu ly quất rộng 6.3m, dẫn đường bầy bọ hung cùng Phi Cơ dồn hỏa lực!",
            "sculpt": _sculpt(
                "whip",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "paladin_ivory"},
                {},
                yaw=26.0, tilt=26.0, pitch=15.0, icon_fill=26.4,
                build_fn=_build_pharaoh_flail_whip,
            ),
        },
        {
            "id": "staff_golden_scarab_swarm",
            "name": "Gậy Triệu Hồi Bầy Bọ Hung Vàng",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 80,
            "range": 27.0,
            "proj_speed": 36.0,
            "knockback": 6.6,
            "cooldown": 0.21,
            "mana_cost": 17,
            "max_summons": 6,
            "glow": [0.38, 0.96, 0.48],
            "held_style": "raised",
            "desc": "80 Sát thương Triệu Hồi (17 Pháp Lực · Tối đa 6 Sinh Vật) — Triệu hồi bầy bọ hung hoàng kim cơ khí lao tới bám đuổi và xé nát mục tiêu!",
            "sculpt": _sculpt(
                "staff",
                {1: "emerald", 2: "solar_gold", 3: "lime_core", 4: "brass"},
                {},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.0,
                build_fn=_build_scarab_swarm_staff,
            ),
        },

        # ======================================================================
        # 12. ROGUE / ASSASSIN (3) — Sand-Asp Dagger, Solar-Disc Chakram & Horus Talon (281.5..375.0 DPS)
        # ======================================================================
        {
            "id": "dagger_sand_asp_fang",
            "name": "Đoản Kiếm Nanh Rắn Cát Sa Mạc",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 53,
            "range": 24.0,
            "proj_speed": 39.0,
            "knockback": 6.2,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.21,
            "kin_mode": "straight",
            "glow": [1.0, 0.62, 0.18],
            "held_style": "tool",
            "desc": "53 Sát thương Sát Thủ (2 Phi Đao · +21% Chí mạng) — Cặp đoản kiếm chắn rắn hổ mang nạm rãnh hổ phách phóng siêu tốc, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "ivory_bone", 2: "solar_gold", 3: "flame_core", 4: "terracotta_brick"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0, icon_fill=26.6,
                build_fn=_build_sand_asp_dagger,
            ),
        },
        {
            "id": "chakram_solar_disc_razor",
            "name": "Luân Đao Vầng Dương Sắc Bén",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 60,
            "range": 26.0,
            "proj_speed": 37.0,
            "knockback": 7.4,
            "cooldown": 0.28,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.25,
            "kin_mode": "boomerang",
            "glow": [1.0, 0.84, 0.24],
            "held_style": "heavy",
            "desc": "60 Sát thương Sát Thủ (2 Luân Đao · +25% Chí mạng) — Vành luân đao tám tia mặt trời vàng ròng xoay lượn quay về cắt xuyên hàng địch hai lượt.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "solar_gold", 2: "starlight_blue", 3: "gold_core", 4: "brass"},
                {},
                yaw=-16.0, tilt=8.0, pitch=16.0,
                build_fn=_build_solar_disc_chakram,
            ),
        },
        {
            "id": "dagger_horus_twin_talon",
            "name": "Song Trảo Vuốt Ưng Horus",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 57,
            "range": 27.0,
            "proj_speed": 43.0,
            "knockback": 7.0,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.29,
            "kin_mode": "zigzag_bolt",
            "glow": [0.22, 0.92, 0.98],
            "held_style": "tool",
            "desc": "57 Sát thương Sát Thủ (3 Phi Đao · +29% Chí mạng) — Chủy thủ ba ngạnh vuốt chim ưng bạch kim khảm lưu ly phóng ziczac đánh úp chí mạng!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_horus_talon_dagger,
            ),
        },

        # ======================================================================
        # 13. PALADIN (3) — Obelisk War-Maul, Horus Solar Lance & Amun-Ra Bastion Maul (276.3..380.6 DPS)
        # ======================================================================
        {
            "id": "hammer_obelisk_war_maul",
            "name": "Chiến Chùy Khối Đá Obelisk",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 59,
            "range": 21.0,
            "proj_speed": 30.0,
            "knockback": 12.2,
            "cooldown": 0.38,
            "mana_cost": 13,
            "glow": [1.0, 0.62, 0.18],
            "held_style": "tool",
            "desc": "59 Sát thương Thánh Kỵ Sĩ (13 Pháp Lực) — Đầu búa sa thạch nẹp đồng vàng giáng sấm mở Vòng Thánh Địa hồi sinh lực và phóng tia mặt trời.",
            "sculpt": _sculpt(
                "hammer",
                {1: "parchment", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
                {"head_w": 16.8, "relief": RELIEF_VORONOI_BASALT},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
            ),
        },
        {
            "id": "lance_horus_solar_spear",
            "name": "Chiến Thương Nhật Quang Horus",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 69,
            "range": 5.4,
            "proj_speed": 34.0,
            "knockback": 13.0,
            "cooldown": 0.37,
            "mana_cost": 15,
            "glow": [0.22, 0.92, 0.98],
            "held_style": "tool",
            "desc": "69 Sát thương Thánh Kỵ Sĩ (15 Pháp Lực) — Ngọn thương cánh ưng nạm lưu ly đâm xung kích hất văng quân địch và trải Thánh Địa thái dương hộ mệnh.",
            "sculpt": _sculpt(
                "lance",
                {1: "solar_gold", 2: "starlight_blue", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0, icon_fill=27.0,
                build_fn=_build_horus_solar_lance,
            ),
        },
        {
            "id": "hammer_amunra_bastion_maul",
            "name": "Thánh Chùy Kim Tự Tháp Amun-Ra",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 77,
            "range": 23.0,
            "proj_speed": 34.0,
            "knockback": 14.0,
            "cooldown": 0.36,
            "mana_cost": 17,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "tool",
            "desc": "77 Sát thương Thánh Kỵ Sĩ (17 Pháp Lực) — Đại chùy hai đầu kim tự tháp bạch kim giáng đòn phán quyết và triệu hồi Thánh Địa bất diệt!",
            "sculpt": _sculpt(
                "hammer",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "terracotta_brick"},
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_amunra_bastion_maul,
            ),
        },

        # ======================================================================
        # 14. BARD (2) — Egyptian Hathor Sistrum & Nile Golden Arched Harp (306.7..383.3 DPS)
        # ======================================================================
        {
            "id": "sistrum_hathor_chime",
            "name": "Đàn Lắc Sistrum Vàng Sa Mạc",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 59,
            "range": 25.0,
            "proj_speed": 30.0,
            "knockback": 6.6,
            "cooldown": 0.30,
            "mana_cost": 13,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": [0.22, 0.92, 0.98],
            "held_style": "heavy",
            "desc": "59 Sát thương Nhạc Sư (13 Pháp Lực · 2 Nốt) — Khung đàn lắc Sistrum hoàng kim rung ba thanh chuông lưu ly phóng sóng âm xuyên giáp và cổ vũ toàn đội.",
            "sculpt": _sculpt(
                "instrument",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "bronze"},
                {},
                yaw=-20.0, tilt=-12.0, pitch=14.0,
                build_fn=_build_egyptian_sistrum,
            ),
        },
        {
            "id": "harp_nile_sun_symphony",
            "name": "Đàn Hạc Hoàng Kim Sông Nile",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 59,
            "range": 27.0,
            "proj_speed": 33.0,
            "knockback": 7.4,
            "cooldown": 0.36,
            "mana_cost": 16,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "heavy",
            "desc": "59 Sát thương Nhạc Sư (16 Pháp Lực · 3 Nốt) — Đàn hạc dáng thuyền sông Nile nạm vàng ròng tấu khúc nhật ca tiếp sức đồng đội và phá giáp trùm!",
            "sculpt": _sculpt(
                "instrument",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "mahogany"},
                {},
                yaw=18.0, tilt=8.0, pitch=12.0,
                build_fn=_build_egyptian_arched_harp,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST (2) — Solar Naphtha Oil & Mirage Amber Alembic Flasks (309.7..379.4 DPS)
        # ======================================================================
        {
            "id": "flask_solar_naphtha_oil",
            "name": "Bình Dầu Lửa Thái Dương",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 61,
            "range": 23.0,
            "proj_speed": 26.0,
            "knockback": 7.8,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": [1.0, 0.62, 0.18],
            "held_style": "heavy",
            "desc": "61 Sát thương Giả Kim (2 Bình) — Bình lồng đồng thau chứa dầu lửa thái dương nảy bật hai lần làm bùng cháy và ăn mòn giáp kẻ địch diện rộng.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "honey_amber"},
                {"shape": "erlenmeyer"},
                yaw=-18.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "flask_mirage_amber_alembic",
            "name": "Bình Chưng Cất Ảo Ảnh Hổ Phách",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 63,
            "range": 24.0,
            "proj_speed": 27.5,
            "knockback": 8.6,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": [0.98, 0.40, 0.76],
            "held_style": "heavy",
            "desc": "63 Sát thương Giả Kim (3 Bình) — Bộ ba bình Canopic thạch anh ảo ảnh chứa dung dịch cô đặc nổ nảy dây chuyền làm tan rã đội hình trùm!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "rose_gold", 2: "solar_gold", 3: "magenta_core", 4: "paladin_ivory"},
                {},
                yaw=22.0, tilt=-8.0, pitch=16.0,
                build_fn=_build_canopic_mirage_flask,
            ),
        },

        # ======================================================================
        # 16. NECROMANCER / REAPER (2) — Mummy-Gold Scythe & Anubis Jackal Scythe (311.1..380.0 DPS, BRIGHT!)
        # ======================================================================
        {
            "id": "scythe_mummy_gold_reaper",
            "name": "Lưỡi Hái Xác Ướp Hoàng Kim",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 62,
            "range": 4.9,
            "proj_speed": 30.0,
            "knockback": 9.8,
            "cooldown": 0.36,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "tool",
            "desc": "62 Sát thương Tử Thần — Lưỡi liềm vàng ròng quấn dải lụa cổ quét tròn khắp xung quanh và phóng vầng trăng cát vàng xoay hồi về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "solar_gold", 2: "parchment", 3: "gold_core", 4: "bronze"},
                {},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.2,
                build_fn=_build_mummy_gold_scythe,
            ),
        },
        {
            "id": "scythe_anubis_jackal_crescent",
            "name": "Song Liêm Thần Sói Anubis",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 74,
            "range": 5.1,
            "proj_speed": 33.0,
            "knockback": 10.8,
            "cooldown": 0.35,
            "glow": [0.72, 0.36, 1.0],
            "held_style": "tool",
            "desc": "74 Sát thương Tử Thần — Đại liêm đôi thạch anh tím viền bạch kim gặt linh hồn lăng mộ và phóng đôi lưỡi hái Anubis hồi chuyển hủy diệt!",
            "sculpt": _sculpt(
                "scythe",
                {1: "aether_violet", 2: "solar_gold", 3: "void_core", 4: "paladin_ivory"},
                {},
                yaw=24.0, tilt=24.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_anubis_twin_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER (2) — Floating Solar-Sundial & Sand-Hourglass Orbs (303.2..379.4 DPS)
        # (ONLY Part A uses floating celestial orb weapons!)
        # ======================================================================
        {
            "id": "orb_solar_sundial_ring",
            "name": "Thiên Cầu Nhật Khuê Sa Mạc",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 62,
            "range": 26.0,
            "proj_speed": 32.0,
            "knockback": 7.4,
            "cooldown": 0.31,
            "mana_cost": 15,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": [0.22, 0.92, 0.98],
            "held_style": "heavy",
            "desc": "62 Sát thương Thời Không (15 Pháp Lực · 2 Tia Truy Kích) — Nhật khuê vàng và vòng lưu ly làm chậm địch diện rộng ba giây cùng hồi nhanh kỹ năng Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "brass"},
                {},
                yaw=-20.0, tilt=4.0, pitch=14.0,
                build_fn=_build_solar_sundial_orb,
            ),
        },
        {
            "id": "orb_amunra_sand_hourglass",
            "name": "Đồng Hồ Cát Vàng Amun-Ra",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 67,
            "range": 28.0,
            "proj_speed": 35.0,
            "knockback": 8.4,
            "cooldown": 0.34,
            "mana_cost": 18,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": [1.0, 0.84, 0.24],
            "held_style": "heavy",
            "desc": "67 Sát thương Thời Không (18 Pháp Lực · 3 Tia Truy Kích) — Đồng hồ cát thái dương đóng khung kim tự tháp vàng đóng băng thời gian và bắn ba tia truy sát trùm!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "terracotta_brick"},
                {},
                yaw=24.0, tilt=-10.0, pitch=18.0,
                build_fn=_build_sand_hourglass_orb,
            ),
        },
    ]

    # ==========================================================================
    # 70 UNIQUE CRAFTING RECIPES
    # Every recipe uses 4 ingredients: >=2 of the 8 B07_SHARED_MATS + distinct
    # verified weapon modifiers -> 70/70 unique (station, frozenset(ing.keys()))
    # and ZERO collisions with existing recipes or sibling Parts B & C!
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_solar_obelisk_pylon", {"mat_solar_brass_ingot": 7, "mat_sandstone_runestone": 5, "mat_helios_mirror_prism": 3, "mat_blueprint_turret": 1}),
        _rec("turret_scarab_mortar_sentry", {"mat_solar_brass_ingot": 8, "mat_scarab_clockwork_core": 4, "mat_amber_sun_capacitor": 4, "mat_forge_hydraulic_piston": 3}, "station_furnace"),
        _rec("turret_helios_mirror_beam", {"mat_solar_brass_ingot": 8, "mat_helios_mirror_prism": 5, "mat_mirage_quartz_lens": 4, "mat_prism_mirror": 3}),
        _rec("turret_sandstone_prism_gatling", {"mat_solar_brass_ingot": 9, "mat_sandstone_runestone": 5, "mat_scarab_clockwork_core": 4, "mat_flywheel_disc": 4}),
        _rec("turret_pharaoh_sundisc_cannon", {"mat_solar_brass_ingot": 10, "mat_pharaoh_gold_foil": 5, "mat_amber_sun_capacitor": 5, "mat_solar_crucible_core": 3}, "station_altar"),
        _rec("turret_ankh_arc_pylon", {"mat_sandstone_runestone": 6, "mat_obelisk_circuit_tablet": 5, "mat_pharaoh_gold_foil": 5, "mat_tesla_transformer": 3}, "station_altar"),
        _rec("turret_amunra_pyramid_sentinel", {"mat_solar_brass_ingot": 12, "mat_obelisk_circuit_tablet": 6, "mat_helios_mirror_prism": 6, "mat_blueprint_prism_beam": 1}, "station_altar"),

        # 2. Engineer Railguns (7)
        _rec("railgun_sandstone_obelisk_lance", {"mat_solar_brass_ingot": 7, "mat_sandstone_runestone": 4, "mat_amber_sun_capacitor": 3, "mat_blueprint_rail_cannon": 1}),
        _rec("railgun_scarab_solar_carbine", {"mat_solar_brass_ingot": 7, "mat_scarab_clockwork_core": 4, "mat_mirage_quartz_lens": 3, "mat_clockwork_escapement": 3}),
        _rec("railgun_helios_mirror_rifle", {"mat_solar_brass_ingot": 8, "mat_helios_mirror_prism": 5, "mat_amber_sun_capacitor": 4, "mat_laser_diode": 3}, "station_furnace"),
        _rec("railgun_mirage_quartz_sniper", {"mat_solar_brass_ingot": 9, "mat_mirage_quartz_lens": 5, "mat_obelisk_circuit_tablet": 4, "mat_fiber_waveguide": 3}, "station_furnace"),
        _rec("railgun_lapis_hieroglyph_gauss", {"mat_sandstone_runestone": 6, "mat_obelisk_circuit_tablet": 5, "mat_helios_mirror_prism": 4, "mat_superconductor_ring": 3}, "station_altar"),
        _rec("railgun_pharaoh_ankh_accelerator", {"mat_solar_brass_ingot": 10, "mat_pharaoh_gold_foil": 5, "mat_obelisk_circuit_tablet": 5, "mat_hv_capacitor": 4}, "station_altar"),
        _rec("railgun_amunra_obelisk_cannon", {"mat_solar_brass_ingot": 12, "mat_pharaoh_gold_foil": 6, "mat_helios_mirror_prism": 6, "mat_quantum_relay": 3}, "station_altar"),

        # 3. Engineer Drones (6)
        _rec("drone_golden_scarab_recon", {"mat_solar_brass_ingot": 6, "mat_scarab_clockwork_core": 4, "mat_pharaoh_gold_foil": 3, "mat_blueprint_automaton": 1}),
        _rec("drone_horus_falcon_sun", {"mat_solar_brass_ingot": 7, "mat_helios_mirror_prism": 4, "mat_pharaoh_gold_foil": 4, "mat_pyro_gyro_ring": 3}),
        _rec("drone_canopic_guardian_pod", {"mat_sandstone_runestone": 5, "mat_scarab_clockwork_core": 4, "mat_mirage_quartz_lens": 4, "mat_abyssal_gyroscope": 3}, "station_furnace"),
        _rec("drone_mirage_prism_swarmer", {"mat_helios_mirror_prism": 5, "mat_mirage_quartz_lens": 5, "mat_obelisk_circuit_tablet": 4, "mat_amber_gyro_compass": 3}, "station_altar"),
        _rec("drone_anubis_sand_seeker", {"mat_sandstone_runestone": 6, "mat_obelisk_circuit_tablet": 5, "mat_scarab_clockwork_core": 5, "mat_sonar_transducer": 3}, "station_altar"),
        _rec("drone_amunra_solar_eye", {"mat_pharaoh_gold_foil": 6, "mat_helios_mirror_prism": 6, "mat_obelisk_circuit_tablet": 6, "mat_living_amber_lens": 3}, "station_altar"),

        # 4. Engineer Tesla / Solar-Arc Coils (6)
        _rec("tesla_amber_sun_arc", {"mat_solar_brass_ingot": 6, "mat_amber_sun_capacitor": 4, "mat_mirage_quartz_lens": 3, "mat_blueprint_tesla_coil": 1}),
        _rec("tesla_scarab_voltaic_coil", {"mat_solar_brass_ingot": 7, "mat_scarab_clockwork_core": 4, "mat_amber_sun_capacitor": 4, "mat_dynamo_magnet": 3}),
        _rec("tesla_lapis_obelisk_inductor", {"mat_sandstone_runestone": 5, "mat_amber_sun_capacitor": 5, "mat_obelisk_circuit_tablet": 4, "mat_aether_coil_bus": 3}, "station_furnace"),
        _rec("tesla_helios_twin_arc", {"mat_solar_brass_ingot": 9, "mat_helios_mirror_prism": 5, "mat_amber_sun_capacitor": 5, "mat_plasma_condenser": 3}, "station_altar"),
        _rec("tesla_mirage_sandstorm_emitter", {"mat_mirage_quartz_lens": 6, "mat_amber_sun_capacitor": 5, "mat_obelisk_circuit_tablet": 5, "mat_cinder_filament_spool": 3}, "station_altar"),
        _rec("tesla_amunra_solar_dish_coil", {"mat_pharaoh_gold_foil": 6, "mat_helios_mirror_prism": 6, "mat_amber_sun_capacitor": 6, "mat_solar_ash_crystal": 4}, "station_altar"),

        # 5. Engineer Wrenches (6)
        _rec("wrench_sandstone_caliper", {"mat_solar_brass_ingot": 6, "mat_sandstone_runestone": 4, "mat_scarab_clockwork_core": 2, "mat_steam_piston": 3}),
        _rec("wrench_solar_sundial_wheel", {"mat_solar_brass_ingot": 7, "mat_pharaoh_gold_foil": 4, "mat_helios_mirror_prism": 3, "mat_flywheel_disc": 3}),
        _rec("wrench_scarab_mandible_ratchet", {"mat_solar_brass_ingot": 8, "mat_scarab_clockwork_core": 5, "mat_amber_sun_capacitor": 3, "mat_clockwork_escapement": 3}, "station_furnace"),
        _rec("wrench_ankh_key_spanner", {"mat_pharaoh_gold_foil": 5, "mat_sandstone_runestone": 5, "mat_obelisk_circuit_tablet": 4, "mat_aether_capacitor": 3}, "station_altar"),
        _rec("wrench_obelisk_twin_socket", {"mat_solar_brass_ingot": 9, "mat_sandstone_runestone": 6, "mat_obelisk_circuit_tablet": 5, "mat_forge_hydraulic_piston": 3}, "station_altar"),
        _rec("wrench_amunra_tuning_scepter", {"mat_pharaoh_gold_foil": 6, "mat_helios_mirror_prism": 5, "mat_obelisk_circuit_tablet": 6, "mat_superconductor_ring": 3}, "station_altar"),

        # 6. Engineer Mines (6)
        _rec("mine_sandstone_pressure_jar", {"mat_sandstone_runestone": 5, "mat_amber_sun_capacitor": 4, "mat_solar_brass_ingot": 5, "mat_sulfur_ash": 6}),
        _rec("mine_scarab_burrow_charge", {"mat_solar_brass_ingot": 6, "mat_scarab_clockwork_core": 4, "mat_sandstone_runestone": 4, "mat_magma_fuel_cell": 3}),
        _rec("mine_amber_solar_cluster", {"mat_solar_brass_ingot": 7, "mat_amber_sun_capacitor": 5, "mat_pharaoh_gold_foil": 4, "mat_pyro_heating_coil": 3}, "station_furnace"),
        _rec("mine_mirage_prism_pod", {"mat_mirage_quartz_lens": 5, "mat_helios_mirror_prism": 5, "mat_obelisk_circuit_tablet": 4, "mat_prism_mirror": 3}, "station_altar"),
        _rec("mine_anubis_curse_orb", {"mat_sandstone_runestone": 6, "mat_amber_sun_capacitor": 5, "mat_obelisk_circuit_tablet": 5, "mat_solar_ash_crystal": 3}, "station_altar"),
        _rec("mine_amunra_pyramid_detonator", {"mat_solar_brass_ingot": 10, "mat_pharaoh_gold_foil": 6, "mat_obelisk_circuit_tablet": 6, "mat_plasma_condenser": 3}, "station_altar"),

        # 7. Engineer Drills & Pickaxes (4)
        _rec("drill_sandstone_obelisk_auger", {"mat_solar_brass_ingot": 7, "mat_sandstone_runestone": 4, "mat_scarab_clockwork_core": 3, "mat_clockwork_spring": 4}),
        _rec("pickaxe_scarab_gold_breaker", {"mat_solar_brass_ingot": 8, "mat_scarab_clockwork_core": 4, "mat_pharaoh_gold_foil": 4, "mat_dynamo_magnet": 3}),
        _rec("drill_helios_twin_sandbore", {"mat_solar_brass_ingot": 9, "mat_helios_mirror_prism": 5, "mat_sandstone_runestone": 5, "mat_forge_hydraulic_piston": 3}, "station_furnace"),
        _rec("drill_amunra_prism_laser", {"mat_solar_brass_ingot": 11, "mat_helios_mirror_prism": 6, "mat_obelisk_circuit_tablet": 5, "mat_laser_diode": 4}, "station_altar"),

        # 8. Melee Wave (4)
        _rec("sword_pharaoh_khopesh_blade", {"mat_solar_brass_ingot": 7, "mat_pharaoh_gold_foil": 4, "mat_amber_sun_capacitor": 3, "mat_pyro_heating_coil": 2}),
        _rec("sword_sandstone_obelisk_claymore", {"mat_sandstone_runestone": 6, "mat_solar_brass_ingot": 8, "mat_helios_mirror_prism": 4, "mat_aether_coil_bus": 3}, "station_furnace"),
        _rec("sword_horus_sunwing_greatsword", {"mat_solar_brass_ingot": 9, "mat_pharaoh_gold_foil": 6, "mat_scarab_clockwork_core": 4, "mat_bio_catalyst_coil": 3}, "station_altar"),
        _rec("sword_amunra_solar_zenith", {"mat_solar_brass_ingot": 11, "mat_pharaoh_gold_foil": 6, "mat_helios_mirror_prism": 5, "mat_solar_crucible_core": 4}, "station_altar"),

        # 9. Ranger (4)
        _rec("bow_sand_viper_compound", {"mat_solar_brass_ingot": 6, "mat_amber_sun_capacitor": 4, "mat_mirage_quartz_lens": 3, "mat_clockwork_spring": 4}),
        _rec("crossbow_scarab_repeater", {"mat_solar_brass_ingot": 8, "mat_scarab_clockwork_core": 5, "mat_mirage_quartz_lens": 3, "mat_flywheel_disc": 3}, "station_furnace"),
        _rec("bow_horus_gold_recurve", {"mat_pharaoh_gold_foil": 5, "mat_helios_mirror_prism": 5, "mat_obelisk_circuit_tablet": 4, "mat_fiber_waveguide": 3}, "station_altar"),
        _rec("rifle_helios_sun_hunter", {"mat_solar_brass_ingot": 10, "mat_helios_mirror_prism": 6, "mat_mirage_quartz_lens": 5, "mat_living_amber_lens": 3}, "station_altar"),

        # 10. Mage (3)
        _rec("tome_pyramid_hieroglyph_codex", {"mat_sandstone_runestone": 5, "mat_obelisk_circuit_tablet": 4, "mat_mirage_quartz_lens": 3, "mat_prism_lens": 3}),
        _rec("staff_ankh_solar_prism", {"mat_pharaoh_gold_foil": 5, "mat_helios_mirror_prism": 5, "mat_amber_sun_capacitor": 4, "mat_cinder_filament_spool": 3}, "station_furnace"),
        _rec("staff_amunra_sun_scepter", {"mat_pharaoh_gold_foil": 6, "mat_helios_mirror_prism": 6, "mat_obelisk_circuit_tablet": 5, "mat_solar_crucible_core": 3}, "station_altar"),

        # 11. Summoner (3)
        _rec("whip_cobra_gold_lash", {"mat_solar_brass_ingot": 6, "mat_pharaoh_gold_foil": 4, "mat_amber_sun_capacitor": 3, "mat_copper_coil": 4}, "station_furnace"),
        _rec("whip_pharaoh_flail_scourge", {"mat_pharaoh_gold_foil": 6, "mat_sandstone_runestone": 5, "mat_obelisk_circuit_tablet": 5, "mat_aether_coil_bus": 3}, "station_altar"),
        _rec("staff_golden_scarab_swarm", {"mat_amber_sun_capacitor": 6, "mat_scarab_clockwork_core": 6, "mat_pharaoh_gold_foil": 5, "mat_bio_catalyst_coil": 3}, "station_altar"),

        # 12. Rogue / Assassin (3)
        _rec("dagger_sand_asp_fang", {"mat_solar_brass_ingot": 6, "mat_amber_sun_capacitor": 4, "mat_sandstone_runestone": 3, "mat_clockwork_escapement": 2}),
        _rec("chakram_solar_disc_razor", {"mat_solar_brass_ingot": 8, "mat_pharaoh_gold_foil": 5, "mat_helios_mirror_prism": 4, "mat_pyro_gyro_ring": 3}, "station_furnace"),
        _rec("dagger_horus_twin_talon", {"mat_pharaoh_gold_foil": 6, "mat_mirage_quartz_lens": 5, "mat_obelisk_circuit_tablet": 4, "mat_laser_diode": 3}, "station_altar"),

        # 13. Paladin (3)
        _rec("hammer_obelisk_war_maul", {"mat_sandstone_runestone": 6, "mat_solar_brass_ingot": 8, "mat_amber_sun_capacitor": 4, "mat_forge_hydraulic_piston": 3}),
        _rec("lance_horus_solar_spear", {"mat_solar_brass_ingot": 9, "mat_pharaoh_gold_foil": 5, "mat_helios_mirror_prism": 5, "mat_superconductor_ring": 3}, "station_furnace"),
        _rec("hammer_amunra_bastion_maul", {"mat_sandstone_runestone": 7, "mat_pharaoh_gold_foil": 6, "mat_obelisk_circuit_tablet": 5, "mat_solar_crucible_core": 4}, "station_altar"),

        # 14. Bard (2)
        _rec("sistrum_hathor_chime", {"mat_pharaoh_gold_foil": 5, "mat_helios_mirror_prism": 4, "mat_mirage_quartz_lens": 3, "mat_sonar_transducer": 3}, "station_furnace"),
        _rec("harp_nile_sun_symphony", {"mat_pharaoh_gold_foil": 6, "mat_helios_mirror_prism": 5, "mat_amber_sun_capacitor": 5, "mat_living_amber_lens": 3}, "station_altar"),

        # 15. Alchemist (2)
        _rec("flask_solar_naphtha_oil", {"mat_amber_sun_capacitor": 5, "mat_mirage_quartz_lens": 4, "mat_magma_fuel_cell": 4, "mat_alchemical_valve": 3}, "station_furnace"),
        _rec("flask_mirage_amber_alembic", {"mat_amber_sun_capacitor": 6, "mat_mirage_quartz_lens": 5, "mat_obelisk_circuit_tablet": 4, "mat_thermal_valve": 4}, "station_altar"),

        # 16. Necromancer / Reaper (2)
        _rec("scythe_mummy_gold_reaper", {"mat_solar_brass_ingot": 9, "mat_pharaoh_gold_foil": 5, "mat_sandstone_runestone": 5, "mat_solar_ash_crystal": 3}, "station_furnace"),
        _rec("scythe_anubis_jackal_crescent", {"mat_pharaoh_gold_foil": 6, "mat_sandstone_runestone": 6, "mat_obelisk_circuit_tablet": 5, "mat_quantum_relay": 3}, "station_altar"),

        # 17. Chronomancer (2)
        _rec("orb_solar_sundial_ring", {"mat_helios_mirror_prism": 5, "mat_mirage_quartz_lens": 4, "mat_pharaoh_gold_foil": 4, "mat_amber_gyro_compass": 3}, "station_furnace"),
        _rec("orb_amunra_sand_hourglass", {"mat_helios_mirror_prism": 6, "mat_mirage_quartz_lens": 6, "mat_obelisk_circuit_tablet": 5, "mat_abyssal_gyroscope": 3}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Kim Tự Tháp Thái Dương & Ảo Ảnh Cát Vàng",
        "boss_ids": ["boss_s20_solar_obelisk_amunra"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
