"""Batch 08 — Part A: Kỹ Sư Huyết Thiết Gothic & Đêm Đỏ Thẫm — Weapons & Tools (70 Items + 70 Recipes).

Tier 6 Hardmode | Theme: Gothic Blood-Iron Steampunk, Crimson Clockwork Organ-Pipes,
Silver-Staked Vampire Hunter Tech, Blood-Moon Stained Glass, Obsidian Gargoyles & Rose-Gold Filigree.

Breakdown (EXACTLY 70 unique items + 70 unique crafting recipes):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Blood-Iron Organ, Silver-Stake Repeater, Gargoyle Mortar, Crimson Prism Tower,
                             Belfry Tesla Pylon, Vampire Fang Flak, Nosferatu Bloodmoon Siege | dmg 86..112)
      * engineer_drone   x6 (Clockwork Vampire-Bat, Silver-Cross Hunter, Gothic Lantern Recon,
                             Gargoyle Stone-Imp, Crimson Rose-Blade Swarmer, Bloodmoon Eye | dmg 82..106)
      * engineer_railgun x7 (Blood-Iron Harquebus, Silver-Stake Driver, Organ-Pipe Accelerator,
                             Stained-Glass Sniper, Gargoyle Basalt Gauss, Rose-Gold Vampire Lance,
                             Nosferatu Bloodmoon Cannon | 274.5..398.0 DPS)
      * engineer_tesla   x6 (Crimson Organ Arc, Silver-Cross Inductor, Blood-Ruby Capacitor,
                             Gothic Belfry Coil, Vampire Fang Storm, Nosferatu Eclipse Dish | 272.2..392.9 DPS)
      * engineer_wrench  x6 (Blood-Iron Caliper, Clockwork Rose Wheel, Gargoyle Jaw Ratchet,
                             Cathedral Key Spanner, Rose-Gold Twin Socket, Nosferatu Organ Tuner | 275.0..396.3 DPS)
      * engineer_mine    x6 (Blood Chalice Charge, Silver-Stake Caltrop, Crimson Rose Cluster,
                             Stained-Glass Prism Pod, Gargoyle Basalt Orb, Nosferatu Coffin Bomb | 275.0..398.0 DPS)
      * pickaxe          x4 (Mining power 285, 298, 312, 325 | combat dmg 48..56, 240.0..280.0 DPS < Melee min 316.1!)
  - 28 Gothic Blood-Iron Multi-Class Weapons (All 10 other classes | 281.3..397.1 DPS):
      * melee_wave x4 (316.1..394.4 DPS >= 305) | ranger x4 | mage x3 | summoner (2x whip + 1x bee) x3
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

# High-contrast Gothic Blood-Iron Selective HDR Emissives: (peak_rgb, mid_glow_rgb)
# STRICT ALBEDO-EMISSIVE HUE MATCH: every M3 palette MUST match its exact emissive & glow hue!
EMI_BLOODMOON_RUBY = ((255, 224, 226), (255, 58, 78))       # matches M3="crimson_core"
EMI_STAINED_ROSE = ((255, 226, 248), (248, 86, 186))        # matches M3="magenta_core"
EMI_NOCTURNE_AMETHYST = ((244, 220, 255), (178, 84, 255))   # matches M3="void_core"
EMI_SILVER_MOON = ((222, 254, 255), (68, 226, 252))         # matches M3="cyan_core"
EMI_CANDLE_BRASS = ((255, 252, 208), (255, 206, 56))        # matches M3="gold_core"
EMI_CENSER_EMBER = ((255, 240, 198), (255, 138, 38))        # matches M3="flame_core"
EMI_SILVER_MIST = ((228, 255, 202), (98, 244, 122))         # matches M3="lime_core"

# Canonical core-material -> emissive-pair map (guarantees 100% albedo-emissive harmony)
CORE_EMI_MAP: dict[str, tuple[tuple[int, int, int], tuple[int, int, int]]] = {
    "crimson_core": EMI_BLOODMOON_RUBY,
    "magenta_core": EMI_STAINED_ROSE,
    "void_core": EMI_NOCTURNE_AMETHYST,
    "cyan_core": EMI_SILVER_MOON,
    "gold_core": EMI_CANDLE_BRASS,
    "flame_core": EMI_CENSER_EMBER,
    "lime_core": EMI_SILVER_MIST,
}

# Canonical core-material -> matching HUD/VFX glow RGB
CORE_GLOW_MAP: dict[str, list[float]] = {
    "crimson_core": [1.0, 0.28, 0.36],
    "magenta_core": [0.98, 0.38, 0.76],
    "void_core": [0.72, 0.36, 1.0],
    "cyan_core": [0.30, 0.90, 1.0],
    "gold_core": [1.0, 0.84, 0.26],
    "flame_core": [1.0, 0.56, 0.18],
    "lime_core": [0.40, 0.96, 0.50],
}


# ==============================================================================
# BESPOKE 3D GOTHIC BLOOD-IRON SCULPT BUILDERS (60 ICONIC SILHOUETTES!)
# ==============================================================================

# --- 1. ENGINEER TURRET SCULPTORS (ALL 7 BESPOKE) ---

def _build_blood_iron_organ_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Blood-Iron Organ Sentry: basalt cathedral plinth, 5 graduated crimson organ pipes & cannon."""
    sc.add_beveled_box((-1.6, 4.0, 0.0), (14.4, 4.8, 12.2), 1.0, M4, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.78)
    sc.add_beveled_box((-2.0, 10.6, 0.0), (10.2, 8.6, 8.8), 1.15, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # 5 towering graduated cathedral organ pipes arrayed across the dorsal crown
    for pi, (pz, ph) in enumerate([(-4.2, 22.8), (-2.1, 25.8), (0.0, 28.4), (2.1, 25.8), (4.2, 22.8)]):
        sc.sculpt_capsule((-3.4, 14.2, pz), (-3.4, ph, pz), 1.35, 1.25, M2 if pi % 2 == 0 else M1, 3, flat_caps=True)
        sc.sculpt_ellipsoid((-3.4, ph + 0.5, pz), (1.15, 1.2, 1.15), M3, 4)
    sc.add_ring_torus((-3.4, 19.6, 0.0), 4.8, 0.9, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Forward gothic acoustic blood-iron barrel (+X) with ruby lens core
    sc.sculpt_capsule((1.8, 11.4, 0.0), (11.6, 12.2, 0.0), 2.55, 2.25, M2, 6, flat_caps=True)
    sc.add_ring_torus((7.6, 11.9, 0.0), 3.1, 0.9, M4, 7, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((12.0, 12.2, 0.0), (2.5, 2.6, 2.6), M3, 8, n_sides=8)
    sc.add_faceted_gem((-2.0, 10.6, 4.7), (2.6, 2.8, 1.6), M3, 9, n_sides=6)


def _build_silver_stake_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Silver-Stake Repeater Turret: gothic tripod, drum magazine, twin silver-stake rails & cross-sight."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.48
        sc.sculpt_capsule((math.cos(la) * 8.6, 1.8, math.sin(la) * 7.6), (-1.4, 9.4, 0.0), 1.65, 1.9, M4, 1)
    sc.sculpt_capsule((-1.4, 7.6, 0.0), (-1.4, 13.6, 0.0), 3.6, 3.2, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-2.2, 16.8, 0.0), (9.4, 6.8, 7.6), 1.2, M1, 3, relief=RELIEF_BROCADE)
    # Silver cross-sight crest on top
    sc.sculpt_capsule((-2.2, 20.0, 0.0), (-2.2, 27.6, 0.0), 1.25, 1.05, M2, 4)
    sc.sculpt_capsule((-2.2, 24.4, -3.4), (-2.2, 24.4, 3.4), 1.1, 1.1, M2, 4)
    sc.add_faceted_gem((-2.2, 24.4, 0.0), (2.2, 2.4, 2.2), M3, 5, n_sides=6)
    # Side drum loader + twin stacked silver-stake launcher barrels (+X)
    sc.sculpt_capsule((-2.4, 16.4, -5.0), (-2.4, 16.4, 5.0), 2.8, 2.8, M4, 6, flat_caps=True)
    for by in (15.2, 18.6):
        sc.sculpt_capsule((1.4, by, 0.0), (10.6, by + 0.4, 0.0), 1.55, 1.35, M2, 7, flat_caps=True)
        sc.add_crystal_prism((9.8, by + 0.4, 0.0), (1.0, 0.04, 0.0), 4.4, 1.65, M3, 8, n_sides=4)
    sc.add_ring_torus((6.4, 17.0, 0.0), 3.4, 0.85, M1, 9, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)


def _build_gargoyle_mortar_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gargoyle Mortar Bastion: carved obsidian parapet, spread stone bat-wings & glowing ember mortar."""
    sc.add_beveled_box((-1.8, 4.2, 0.0), (14.6, 5.2, 12.4), 1.0, M4, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.80)
    sc.add_beveled_box((-2.2, 11.4, 0.0), (9.6, 9.2, 8.6), 1.35, M1, 2, relief=RELIEF_VORONOI_BASALT)
    # Spread sculpted gargoyle stone wings & horned brow flanking the turret
    for sz in (-1.0, 1.0):
        wpts = [(-3.6, 13.6, sz * 3.8), (-6.8, 19.6, sz * 8.4), (-5.2, 25.8, sz * 6.8)]
        sc.add_spline_tube(wpts, [2.3, 2.0, 0.95], [1.6, 1.4, 0.7], M1, 3, relief=RELIEF_CHITIN, n_rings=12, n_sides=8)
        sc.sculpt_ellipsoid((-1.2, 14.2, sz * 4.5), (1.7, 1.5, 1.4), M3, 4)
    sc.add_faceted_gem((-3.4, 17.8, 0.0), (3.0, 3.0, 3.0), M3, 5, n_sides=6)
    # Wide tilted wrought-iron siege mortar barrel pointing +X/+Y with glowing molten shell
    sc.sculpt_capsule((0.4, 14.8, 0.0), (10.4, 22.8, 0.0), 3.3, 4.4, M2, 6, flat_caps=True)
    sc.add_ring_torus((9.6, 22.2, 0.0), 4.5, 1.2, M4, 7, rot_mat=rot_y(90.0) @ rot_x(-34.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((10.8, 23.2, 0.0), (3.2, 3.3, 3.3), M3, 8)


def _build_crimson_prism_tower(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crimson Prism Beam Tower: fluted gothic pedestal supporting a rose-window stained-glass dish."""
    sc.add_beveled_box((-2.0, 4.2, 0.0), (13.6, 4.8, 11.6), 1.0, M4, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.74)
    sc.sculpt_capsule((-2.0, 6.4, 0.0), (-2.0, 15.8, 0.0), 3.2, 2.7, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Grand gothic circular stained-glass rose window angled toward +X
    rm = rot_y(76.0) @ rot_x(-10.0)
    sc.add_ring_torus((-0.8, 18.6, 0.0), 7.8, 1.55, M2, 3, rot_mat=rm, n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 18.6, 0.0), 4.9, 1.15, M1, 4, rot_mat=rm, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-2.2, 18.6, 0.0), (2.8, 6.4, 6.4), M4, 5)
    # 3 gothic rose-gold struts holding blazing blood-rose prism crystal ahead (+X)
    for ai in range(3):
        ang = ai * math.tau / 3.0 + 0.35
        sc.sculpt_capsule((-0.6, 18.6 + math.cos(ang) * 7.2, math.sin(ang) * 7.2), (7.6, 19.6, 0.0), 1.05, 0.8, M2, 6)
    sc.add_faceted_gem((7.6, 19.6, 0.0), (3.5, 3.7, 3.7), M3, 7, n_sides=8)
    sc.add_crystal_prism((9.4, 19.8, 0.0), (1.0, 0.08, 0.0), 4.8, 1.9, M3, 8, n_sides=6)


def _build_belfry_tesla_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Belfry Tesla Pylon: 4-buttress stone belfry arch, suspended sanctuary bell & spire coils."""
    sc.add_beveled_box((0.0, 4.0, 0.0), (14.4, 4.6, 12.6), 0.95, M4, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.78)
    # 4 gothic corner stone buttresses supporting pointed arch roof
    for sx in (-4.4, 4.4):
        for sz in (-3.6, 3.6):
            sc.sculpt_capsule((sx, 5.8, sz), (sx * 0.72, 17.6, sz * 0.72), 1.55, 1.25, M1, 2)
    # Suspended brass sanctuary bell inside the belfry + glowing clapper core
    sc.sculpt_capsule((0.0, 8.8, 0.0), (0.0, 15.6, 0.0), 3.6, 2.2, M2, 3, flat_caps=True)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (3.2, 3.4, 3.2), M3, 4, n_sides=8)
    # Tall gothic belfry tesla spire ringed by 3 voltage coils & blazing capstone orb
    sc.add_beveled_box((0.0, 17.8, 0.0), (9.8, 3.0, 8.6), 0.75, M2, 5, top_scale=0.62)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 28.4, 0.0), 2.1, 1.15, M1, 6)
    for ri in range(3):
        sc.add_ring_torus((0.0, 20.6 + ri * 2.8, 0.0), 5.0 - ri * 0.95, 0.95, M2, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 29.0, 0.0), (3.4, 3.6, 3.4), M3, 8, n_sides=8)


def _build_vampire_fang_flak_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vampire Fang Flak Battery: clawed tripod, twin fang blast shields & quad crimson flak barrels."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.50
        sc.sculpt_capsule((math.cos(la) * 8.8, 1.8, math.sin(la) * 7.8), (-1.4, 9.2, 0.0), 1.7, 1.95, M4, 1)
    sc.add_beveled_box((-2.2, 13.8, 0.0), (9.8, 8.4, 8.4), 1.35, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Twin curved silver-gold vampire fang shields rising from flanks
    for sz in (-1.0, 1.0):
        fpts = [(-2.6, 12.0, sz * 4.4), (-1.2, 19.6, sz * 6.8), (2.2, 24.8, sz * 4.2)]
        sc.add_spline_tube(fpts, [2.0, 1.8, 0.85], [1.5, 1.35, 0.65], M2, 3, n_rings=12, n_sides=8)
    sc.add_faceted_gem((-3.4, 19.6, 0.0), (3.4, 3.2, 3.2), M3, 4, n_sides=8)
    # Elevated quad flak cannon barrel array (+X/+Y) with glowing ruby muzzles
    for by, bz in [(-1.8, -1.8), (-1.8, 1.8), (1.8, -1.8), (1.8, 1.8)]:
        sc.sculpt_capsule((1.2, 14.8 + by, bz), (11.2, 18.6 + by, bz), 1.25, 1.15, M4, 5, flat_caps=True)
        sc.sculpt_ellipsoid((11.6, 18.8 + by, bz), (1.35, 1.45, 1.45), M3, 6)
    sc.add_ring_torus((7.0, 17.0, 0.0), 3.8, 1.0, M2, 7, rot_mat=rot_y(90.0) @ rot_x(-20.0), n_seg=16, n_sides=6)


def _build_nosferatu_siege_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Nosferatu Bloodmoon Siege Cannon: stepped gothic fortress plinth, spread bat-wings & bloodmoon halo."""
    sc.add_beveled_box((-1.2, 4.4, 0.0), (15.2, 5.6, 13.6), 1.1, M4, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.72)
    sc.add_beveled_box((-1.6, 10.6, 0.0), (10.6, 7.6, 9.6), 1.2, M1, 2, relief=RELIEF_BROCADE, top_scale=0.82)
    # Spread dramatic rose-gold bat wings + eclipsing dorsal bloodmoon halo
    for sz in (-1.0, 1.0):
        wpts = [(-3.0, 13.4, sz * 4.2), (-5.0, 20.6, sz * 8.6), (-3.8, 26.8, sz * 5.8)]
        sc.add_spline_tube(wpts, [2.4, 2.1, 0.95], [1.65, 1.4, 0.7], M2, 3, relief=RELIEF_CHITIN, n_rings=14, n_sides=8)
    sc.add_ring_torus((-2.6, 21.8, 0.0), 4.8, 1.15, M2, 4, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-2.6, 21.8, 0.0), (3.6, 3.8, 3.8), M3, 5)
    # Heavy siege cannon barrel (+X) with crimson ruby spire muzzle
    sc.sculpt_capsule((2.0, 12.6, 0.0), (11.4, 13.8, 0.0), 2.75, 2.35, M2, 6, flat_caps=True)
    sc.add_ring_torus((7.8, 13.3, 0.0), 3.3, 0.95, M1, 7, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((10.6, 13.7, 0.0), (1.0, 0.10, 0.0), 5.0, 2.3, M3, 8, n_sides=4)


# --- 2. ENGINEER DRONE SCULPTORS (ALL 6 BESPOKE!) ---

def _build_clockwork_vampire_bat_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Clockwork Vampire-Bat Drone: riveted bat hull, broad scalloped bat wings, twin under-wing micro-cannons & top rotor bar."""
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (5.4, 6.8, 4.8), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Glowing crimson dual vampire optics + chest ruby capacitor
    for sx in (-2.0, 2.0):
        sc.sculpt_ellipsoid((sx, 16.4, 4.4), (1.35, 1.15, 1.15), M3, 2)
        sc.add_crystal_prism((sx * 1.15, 18.8, 0.0), (sx * 0.25, 0.96, 0.0), 5.0, 1.45, M2, 3, n_sides=4)
    sc.add_faceted_gem((0.0, 12.6, 4.6), (2.7, 3.0, 1.8), M3, 4, n_sides=6)
    # Broad scalloped clockwork bat wings (upper + lower struts with gear-joint hubs)
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 3.8, 16.0, 0.0), (sx * 9.8, 20.6, -0.6), (sx * 13.0, 16.4, -1.2)]
        sc.add_spline_tube(w_hi, [2.3, 2.0, 0.95], [1.4, 1.2, 0.6], M2, 5, relief=RELIEF_CHITIN, n_rings=12, n_sides=8)
        w_lo = [(sx * 3.8, 12.6, 0.0), (sx * 9.6, 13.0, -0.8), (sx * 11.8, 9.2, -1.2)]
        sc.add_spline_tube(w_lo, [1.9, 1.6, 0.85], [1.2, 1.0, 0.55], M1, 6, n_rings=10, n_sides=8)
        # Visible twin under-wing micro-cannons with glowing muzzle tips!
        sc.sculpt_capsule((sx * 6.4, 11.4, -0.4), (sx * 6.4, 9.4, 5.2), 1.45, 1.15, M4, 7, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 6.4, 9.3, 5.8), (1.45, 1.45, 1.35), M3, 8)
    # Visible spinning top mechanical rotor mast + crossbar + glowing rotor hub!
    sc.sculpt_capsule((0.0, 20.4, 0.0), (0.0, 25.0, 0.0), 1.3, 1.1, M4, 9)
    sc.sculpt_capsule((-10.2, 25.2, 0.0), (10.2, 25.2, 0.0), 1.2, 1.2, M2, 10, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 25.2, 0.0), (2.4, 2.0, 2.4), M3, 11)


def _build_silver_cross_hunter_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Silver-Cross Hunter Drone: radiant Gothic Maltese-silver cross hull, gyro ring & twin stake pods."""
    # Bold vertical & horizontal Maltese cross arms
    sc.add_beveled_box((0.0, 15.0, 0.0), (5.2, 20.4, 4.4), 0.9, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 15.6, 0.0), (19.6, 5.2, 4.4), 0.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 15.2, 0.0), 9.0, 1.35, M2, 3, rot_mat=rot_x(48.0) @ rot_y(16.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.0, 15.6, 2.8), (3.8, 3.8, 2.6), M3, 4, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 8.0, 12.2, 0.2), (sx * 8.0, 11.4, 5.6), 1.45, 1.1, M4, 5)
        sc.add_crystal_prism((sx * 8.0, 11.3, 5.2), (0.0, -0.05, 1.0), 3.8, 1.35, M3, 6, n_sides=4)
    sc.add_crystal_prism((0.0, 24.4, 0.0), (0.0, 1.0, 0.0), 4.6, 1.85, M3, 7, n_sides=4)


def _build_gothic_lantern_recon_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Lantern Recon Drone: hexagonal wrought-iron lantern cage, stained-glass core & top vane rotor."""
    sc.add_beveled_box((0.0, 6.2, 0.0), (9.2, 3.4, 9.2), 0.8, M4, 1, top_scale=1.18)
    sc.add_beveled_box((0.0, 20.6, 0.0), (11.2, 3.8, 11.2), 0.85, M2, 2, top_scale=0.55)
    # 4 wrought-iron corner lantern bars framing a large glowing cathedral candle-prism core
    for sx in (-4.0, 4.0):
        for sz in (-4.0, 4.0):
            sc.sculpt_capsule((sx, 7.6, sz), (sx * 1.1, 19.4, sz * 1.1), 1.15, 1.15, M1, 3)
    sc.add_faceted_gem((0.0, 13.6, 0.0), (4.6, 6.2, 4.6), M3, 4, n_sides=6)
    sc.add_ring_torus((0.0, 13.6, 0.0), 8.8, 1.15, M2, 5, rot_mat=rot_x(64.0) @ rot_z(-14.0), n_seg=18, n_sides=6)
    # Top spire & spinning recon rotor bar
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.8, 0.0), 1.4, 0.95, M4, 6)
    sc.sculpt_capsule((-9.6, 26.4, 0.0), (9.6, 26.4, 0.0), 1.1, 1.1, M2, 7, flat_caps=True)
    sc.add_crystal_prism((0.0, 4.8, 0.0), (0.0, -1.0, 0.0), 4.0, 2.0, M3, 8, n_sides=4)


def _build_gargoyle_imp_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gargoyle Stone-Imp Drone: horned obsidian imp bust, stone wings, gyro ring & twin plasma eyes."""
    sc.add_beveled_box((0.0, 14.0, 0.0), (9.2, 9.4, 8.2), 1.65, M1, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.82)
    for sx in (-2.5, 2.5):
        sc.sculpt_ellipsoid((sx, 15.2, 4.3), (1.8, 1.35, 1.35), M3, 2)
    sc.add_faceted_gem((0.0, 11.4, 4.4), (2.3, 2.4, 1.6), M3, 3, n_sides=6)
    # Curved obsidian gargoyle horns + broad stone bat-wings
    for sx in (-1.0, 1.0):
        hpts = [(sx * 2.8, 18.4, 0.0), (sx * 5.6, 23.4, -0.6), (sx * 3.8, 27.6, 0.4)]
        sc.add_spline_tube(hpts, [1.8, 1.45, 0.8], [1.5, 1.2, 0.7], M2, 4, n_rings=10, n_sides=8)
        wpts = [(sx * 4.4, 15.6, -0.6), (sx * 10.8, 20.0, -1.4), (sx * 12.6, 12.6, -1.8)]
        sc.add_spline_tube(wpts, [2.3, 2.0, 0.95], [1.4, 1.2, 0.6], M4, 5, relief=RELIEF_CHITIN, n_rings=12, n_sides=8)
    sc.add_ring_torus((0.0, 13.8, 0.0), 9.4, 1.15, M2, 6, rot_mat=rot_x(72.0) @ rot_y(16.0), n_seg=20, n_sides=6)
    sc.add_crystal_prism((0.0, 9.2, 0.0), (0.0, -1.0, 0.0), 5.6, 2.3, M3, 7, n_sides=4)


def _build_crimson_rose_swarmer_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crimson Rose-Blade Swarmer: layered metallic rose-blossom hull surrounded by 6 angled razor petals."""
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (6.0, 6.0, 4.6), M1, 1, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 14.8, 0.0), 6.8, 1.35, M2, 2, n_seg=18, n_sides=8)
    sc.add_faceted_gem((0.0, 14.8, 3.6), (3.8, 3.8, 2.8), M3, 3, n_sides=8)
    # 6 dramatic angled crimson rose-blade rotor petals radiating outward
    for pi in range(6):
        pa = pi * math.tau / 6.0 + 0.25
        px, py = math.cos(pa) * 7.0, 14.8 + math.sin(pa) * 7.0
        sc.add_crystal_prism((px, py, 0.0), (math.cos(pa + 0.30), math.sin(pa + 0.30), 0.12 if pi % 2 == 0 else -0.12), 6.4, 2.25, M1 if pi % 2 == 0 else M2, 4 + pi, n_sides=4)
        sc.sculpt_ellipsoid((math.cos(pa) * 10.0, 14.8 + math.sin(pa) * 10.0, 0.0), (1.35, 1.35, 1.35), M3, 10)


def _build_bloodmoon_eye_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bloodmoon Eye Drone: pointed Gothic arch eyelids framing eclipsing crimson iris, bat ears & pendulum."""
    upper = [(-11.4, 15.8, 0.0), (-5.8, 22.8, 0.0), (0.0, 25.0, 0.0), (5.8, 22.8, 0.0), (11.4, 15.8, 0.0)]
    lower = [(-11.0, 15.4, 0.0), (-5.4, 10.2, 0.0), (0.0, 8.8, 0.0), (5.4, 10.2, 0.0), (11.0, 15.4, 0.0)]
    sc.add_spline_tube(upper, [1.55, 2.25, 2.5, 2.25, 1.55], [1.3, 1.75, 1.9, 1.75, 1.3], M2, 1, relief=RELIEF_BROCADE, n_rings=18, n_sides=8)
    sc.add_spline_tube(lower, [1.45, 1.95, 2.1, 1.95, 1.45], [1.2, 1.55, 1.65, 1.55, 1.2], M1, 2, n_rings=16, n_sides=8)
    # Twin gothic bat-ear antenna finials + dangling blood-iron pendulum spire
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 6.4, 21.8, 0.0), (sx * 0.42, 0.90, 0.0), 5.6, 1.65, M2, 3, n_sides=4)
    sc.sculpt_capsule((0.0, 9.0, 0.0), (0.0, 3.6, 0.0), 1.55, 1.1, M4, 4)
    sc.add_faceted_gem((0.0, 3.6, 0.0), (2.2, 2.4, 2.2), M3, 5, n_sides=6)
    # Giant radiant eclipsing bloodmoon eye core + outer astrolabe ring
    sc.add_ring_torus((0.0, 16.8, 0.0), 6.0, 1.25, M4, 6, rot_mat=rot_x(24.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 16.8, 0.0), (4.8, 4.8, 4.4), M3, 7, n_sides=8)


# --- 3. ENGINEER RAILGUN SCULPTORS (5 BESPOKE + 2 ARCHETYPES) ---

def _build_blood_iron_harquebus(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blood-Iron Gothic Harquebus: carved mahogany stock, fluted blood-iron receiver & flared trumpet muzzle."""
    sc.add_beveled_box((-2.4, 4.4, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(13.0), relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_capsule((-5.4, 8.8, 0.0), (-8.4, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (8.6, 9.4, 4.8), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 2.9), (2.8, 3.0, 1.8), M3, 4, n_sides=6)
    # Fluted gothic barrel with glowing ember rails & flared bell-trumpet brass muzzle
    for sx in (-2.6, 2.6):
        sc.add_beveled_box((sx, 23.2, 0.0), (2.0, 13.6, 2.5), 0.5, M2, 5)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.8, 0.0), 1.75, 1.4, M3, 6)
    sc.sculpt_capsule((0.0, 29.8, 0.0), (0.0, 34.4, 0.0), 2.4, 4.1, M2, 7, flat_caps=True)
    sc.add_faceted_gem((0.0, 34.6, 0.0), (2.6, 2.2, 2.6), M3, 8, n_sides=8)


def _build_silver_stake_driver(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Silver-Stake Electromagnetic Driver: circular silver drum magazine, twin rails & protruding stake lance."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 7.8, 3.3), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.4, 9.0, 4.8), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Protruding circular silver-stake revolving drum on -X
    sc.sculpt_ellipsoid((-5.0, 14.8, 0.0), (3.4, 3.8, 3.2), M2, 4)
    sc.add_faceted_gem((-5.0, 14.8, 2.8), (2.0, 2.2, 1.5), M3, 5, n_sides=6)
    for sx in (-3.0, 3.0):
        sc.add_beveled_box((sx, 23.8, 0.0), (2.0, 14.4, 2.5), 0.5, M2, 6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 31.4, 0.0), 1.75, 1.35, M3, 7)
    sc.add_crystal_prism((0.0, 30.4, 0.0), (0.0, 1.0, 0.0), 6.4, 2.7, M3, 8, n_sides=4)


def _build_organ_pipe_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Organ-Pipe Accelerator Rifle: triple graduated brass organ-pipe barrels & gothic arch bridge clamps."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.8, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (9.0, 9.2, 4.8), 1.15, M1, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.6, 3.0), (2.7, 2.9, 1.8), M3, 4, n_sides=8)
    # 3 graduated brass cathedral organ-pipe barrels along +Y
    for bx, btop in [(-3.2, 30.6), (0.0, 35.4), (3.2, 32.8)]:
        sc.sculpt_capsule((bx, 16.4, 0.0), (bx, btop, 0.0), 1.55, 1.45, M2, 5, flat_caps=True)
        sc.sculpt_ellipsoid((bx, btop + 0.5, 0.0), (1.45, 1.55, 1.45), M3, 6)
    for cy in (20.2, 26.2):
        sc.add_beveled_box((0.0, cy, 0.0), (9.2, 2.0, 3.8), 0.5, M1, 7)


def _build_rosegold_vampire_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Rose-Gold Vampire Lance Railgun: sleek elongated needle-lance twin-prong shroud & forward silver bayonet."""
    sc.add_beveled_box((-2.0, 4.4, 0.0), (5.2, 8.0, 3.2), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-4.8, 8.6, 0.0), (-7.8, 4.2, 0.0), 1.7, 1.4, M4, 2)
    # Sleek aristocratic narrow receiver with compact jewelled dorsal sight (+X)
    sc.add_beveled_box((0.0, 12.6, 0.0), (6.8, 9.6, 4.2), 1.0, M1, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.6, 2.6), (2.4, 2.8, 1.6), M3, 4, n_sides=8)
    sc.sculpt_capsule((4.6, 10.6, 0.0), (4.6, 17.8, 0.0), 1.4, 1.55, M2, 5)
    sc.sculpt_ellipsoid((4.6, 18.2, 0.0), (1.55, 1.2, 1.55), M3, 6)
    # Elongated sleek needle-lance twin-prong shrouds + 3 thin precision focusing rings
    for sx in (-2.2, 2.2):
        sc.add_beveled_box((sx, 25.0, 0.0), (1.45, 16.4, 2.1), 0.4, M2, 7, top_scale=0.58)
    for ry in (19.6, 24.4, 29.2):
        sc.add_ring_torus((0.0, ry, 0.0), 3.3, 0.65, M2, 8, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 16.6, 0.0), (0.0, 33.8, 0.0), 1.5, 1.05, M3, 9)
    sc.add_crystal_prism((0.0, 32.2, 0.0), (0.0, 1.0, 0.0), 5.6, 1.85, M3, 10, n_sides=4)
    # Forward swept silver-ivory hunter bayonet mounted beneath upper barrel (-X)
    bay = [(-2.6, 20.4, 0.0), (-5.4, 25.6, 0.0), (-4.4, 33.4, 0.0), (-1.4, 36.2, 0.0)]
    sc.add_spline_tube(bay, [1.5, 2.1, 1.6, 0.65], [1.0, 1.2, 0.95, 0.45], M1, 11, n_rings=14, n_sides=8)


def _build_nosferatu_rail_cannon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Nosferatu Bloodmoon Siege Cannon: wide jagged bat-wing shrouds & glowing crescent muzzle ring."""
    sc.add_beveled_box((-2.4, 4.4, 0.0), (6.2, 8.2, 3.6), 0.95, M4, 1, rot_mat=rot_z(13.0))
    sc.sculpt_capsule((-5.4, 8.8, 0.0), (-8.6, 4.0, 0.0), 1.9, 1.55, M4, 2)
    # Massive hulking blood-iron siege cannon receiver
    sc.add_beveled_box((0.0, 12.8, 0.0), (10.2, 9.6, 5.4), 1.25, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 3.2), (3.1, 3.3, 2.0), M3, 4, n_sides=8)
    # Wide jagged flared bat-wing siege shields with pointed outer wing-claws (+/-X)
    for sx in (-1.0, 1.0):
        w_out = [(sx * 3.8, 15.2, 0.0), (sx * 9.4, 20.6, 0.0), (sx * 8.6, 27.6, 0.0)]
        sc.add_spline_tube(w_out, [2.6, 2.4, 1.15], [1.7, 1.55, 0.8], M2, 5, relief=RELIEF_CHITIN, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 9.0, 20.4, 0.0), (sx * 0.85, -0.52, 0.0), 4.6, 1.65, M4, 6, n_sides=4)
        sc.add_crystal_prism((sx * 8.4, 27.0, 0.0), (sx * 0.45, 0.89, 0.0), 4.4, 1.55, M2, 7, n_sides=4)
    # Heavy twin-jacketed siege barrel + glowing crimson crescent-moon muzzle ring!
    sc.sculpt_capsule((0.0, 16.6, 0.0), (0.0, 29.8, 0.0), 2.8, 2.5, M1, 8, flat_caps=True)
    sc.sculpt_capsule((0.0, 16.8, 2.2), (0.0, 29.4, 2.2), 1.35, 1.15, M3, 9)
    sc.add_ring_torus((0.0, 31.2, 0.0), 5.6, 1.35, M3, 10, rot_mat=rot_x(26.0), n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 31.2, 0.0), 6.2, 1.0, M2, 11, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 31.4, 0.0), (3.4, 3.6, 3.4), M3, 12, n_sides=8)


# --- 4. ENGINEER TESLA / BLOOD-ARC SCULPTORS (ALL 6 BESPOKE!) ---

def _build_crimson_organ_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crimson Organ-Pipe Arc Gun: riveted blood-iron generator & triple ruby-crowned organ electrodes."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.2, 9.8, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (10.2, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.4, 3.4), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    for px, ptop in [(-3.6, 26.8), (0.0, 31.6), (3.6, 26.8)]:
        sc.sculpt_capsule((px, 16.0, 0.0), (px, ptop, 0.0), 1.65, 1.4, M2, 4, flat_caps=True)
        sc.add_ring_torus((px, ptop - 3.6, 0.0), 2.35, 0.72, M1, 5, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_ellipsoid((px, ptop + 0.6, 0.0), (1.75, 1.85, 1.75), M3, 6)
    sc.sculpt_capsule((-3.6, 25.0, 0.0), (3.6, 25.0, 0.0), 1.15, 1.15, M3, 7)


def _build_silver_cross_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Silver-Cross Gothic Arc Inductor: holy-silver crossbar spire, transformer rings & twin arc prongs."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (9.4, 7.8, 5.6), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.4, 3.3), (2.8, 3.0, 1.8), M3, 3, n_sides=6)
    sc.sculpt_capsule((0.0, 15.8, 0.0), (0.0, 29.8, 0.0), 2.1, 1.35, M2, 4)
    sc.add_beveled_box((0.0, 24.4, 0.0), (12.6, 2.6, 3.0), 0.65, M2, 5)
    for sx in (-5.8, 5.8):
        sc.add_crystal_prism((sx, 24.8, 0.0), (sx * 0.08, 1.0, 0.0), 5.6, 1.65, M3, 6, n_sides=4)
    for ri in range(2):
        sc.add_ring_torus((0.0, 18.2 + ri * 3.0, 0.0), 4.6 - ri * 0.7, 0.9, M1, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 28.6, 0.0), (0.0, 1.0, 0.0), 6.2, 2.4, M3, 8, n_sides=4)


def _build_blood_ruby_leyden_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blood-Ruby Leyden-Jar Capacitor Pack: ornate brass frame cradling twin upright glowing ruby Leyden jars."""
    sc.sculpt_capsule((-2.6, 2.2, 0.0), (-0.8, 9.4, 0.0), 2.1, 2.3, M4, 1)
    # Wide ornate Victorian-Gothic brass cradle crossbar
    sc.add_beveled_box((0.0, 10.6, 0.0), (13.6, 3.6, 5.4), 0.85, M2, 2, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 24.4, 0.0), (13.2, 2.6, 4.8), 0.7, M2, 3)
    # Twin upright glowing ruby Leyden-jar capacitor cylinders wrapped in collector bands
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 12.4, 0.0), (sx, 23.0, 0.0), 2.85, 2.85, M3, 4, flat_caps=True)
        for ry in (14.4, 17.8, 21.2):
            sc.add_ring_torus((sx, ry, 0.0), 3.15, 0.62, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx, 26.2, 0.0), (1.9, 1.8, 1.9), M2, 6)
        # Curved brass collector arch feeding central discharge orb
        apts = [(sx, 26.4, 0.0), (sx * 0.62, 30.6, 0.0), (0.0, 31.4, 0.0)]
        sc.add_spline_tube(apts, [1.25, 1.15, 1.0], [1.1, 1.0, 0.9], M2, 7, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 12.2, 0.0), (0.0, 29.8, 0.0), 1.45, 1.25, M4, 8)
    sc.add_faceted_gem((0.0, 31.8, 0.0), (3.4, 3.8, 3.4), M3, 9, n_sides=8)


def _build_gothic_belfry_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Belfry Twin-Bell Arc Gun: twin bronze sanctuary-bell emitters linked by golden plasma bridges."""
    sc.sculpt_capsule((-2.8, 2.4, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.sculpt_capsule((0.0, 9.0, 0.0), (0.0, 17.4, 0.0), 5.2, 4.8, M1, 2, flat_caps=True, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 13.2, 4.9), (3.1, 3.3, 2.0), M3, 3, n_sides=8)
    for sx in (-3.8, 3.8):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 28.8, 0.0), 1.9, 2.75, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx, 28.4, 0.0), 2.9, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx, 28.8, 0.0), (0.0, 1.0, 0.0), 5.4, 2.0, M3, 6, n_sides=6)
    sc.sculpt_capsule((-3.2, 22.8, 0.0), (3.2, 22.8, 0.0), 1.3, 1.3, M3, 7)
    sc.sculpt_capsule((-3.2, 28.6, 0.0), (3.2, 28.6, 0.0), 1.2, 1.2, M3, 8)


def _build_vampire_fang_storm_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vampire-Fang Arc Fork Projector: curved twin silver vampire-fang prongs crackling with zigzag arcs."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.6, 0.0), (9.4, 7.6, 5.4), 1.25, M1, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.6, 3.3), (3.0, 3.2, 2.0), M3, 3, n_sides=8)
    # Curved twin outward-and-inward silver vampire-fang arc fork prongs
    for sx in (-1.0, 1.0):
        fpts = [(sx * 3.0, 16.0, 0.0), (sx * 8.2, 22.4, 0.0), (sx * 7.4, 29.2, 0.0), (sx * 3.6, 33.8, 0.0)]
        sc.add_spline_tube(fpts, [2.45, 2.25, 1.65, 0.75], [1.75, 1.55, 1.15, 0.55], M2, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=8)
        sc.sculpt_ellipsoid((sx * 3.8, 33.6, 0.0), (1.65, 1.65, 1.65), M3, 5)
    # Crackling zigzag lightning arcs jumping between the twin vampire fangs!
    z1 = [(-6.4, 21.8, 0.4), (-2.0, 23.6, 0.4), (2.2, 20.8, 0.4), (6.4, 22.4, 0.4)]
    z2 = [(-6.8, 27.6, 0.4), (-2.2, 25.8, 0.4), (2.0, 29.0, 0.4), (6.8, 27.4, 0.4)]
    sc.add_spline_tube(z1, [1.25, 1.35, 1.35, 1.25], [1.0, 1.05, 1.05, 1.0], M3, 6, n_rings=12, n_sides=6)
    sc.add_spline_tube(z2, [1.2, 1.3, 1.3, 1.2], [0.95, 1.0, 1.0, 0.95], M3, 7, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 25.0, 0.0), (2.8, 3.0, 2.6), M3, 8, n_sides=6)


def _build_nosferatu_eclipse_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nosferatu Eclipse Dish Coil: gothic rose-window parabolic dish, bat-ear spires & blazing bloodmoon core."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (9.6, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.0, 3.4), (3.0, 3.0, 1.8), M3, 3, n_sides=8)
    sc.add_ring_torus((0.0, 19.4, 0.0), 7.2, 1.4, M2, 4, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 24.0, 0.0), 5.2, 1.1, M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0), n_seg=16, n_sides=6)
    for sx in (-6.2, 0.0, 6.2):
        sc.add_crystal_prism((sx * 0.85, 17.6, 0.0), (sx * 0.08, 0.98, 0.0), 8.2 if sx == 0 else 6.8, 1.95, M2 if sx != 0 else M3, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 28.6, 0.0), (4.6, 4.7, 4.6), M3, 7, n_sides=8)


# --- 5. ENGINEER WRENCH SCULPTORS (5 BESPOKE + 1 ARCHETYPE = ALL 6 DISTINCT!) ---

def _build_blood_iron_caliper_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blood-Iron Gothic Caliper Wrench: riveted iron beam, spiked rose-gold clamp jaws & ruby conduit."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.6, 0.0), 2.4, 2.2, M4, 1)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.9, 2.2, 2.6), M2, 2)
    sc.add_beveled_box((0.0, 16.0, 0.0), (5.0, 15.0, 3.8), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 10.2, 2.0), (0.0, 21.8, 2.0), 1.1, 1.1, M3, 4)
    sc.add_beveled_box((2.4, 26.8, 0.0), (10.8, 4.2, 4.0), 0.8, M2, 5)
    sc.add_beveled_box((6.4, 23.8, 0.0), (3.4, 4.8, 3.8), 0.65, M2, 6)
    sc.add_beveled_box((2.2, 19.6, 0.0), (9.2, 3.4, 3.8), 0.7, M1, 7)
    sc.add_faceted_gem((0.0, 26.8, 2.6), (2.8, 2.8, 1.9), M3, 8, n_sides=6)


def _build_clockwork_rose_wheel_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Clockwork Rose-Window Valve-Wheel Wrench: T-bar brass grip & 6-spoke rose-window valve wheel."""
    sc.sculpt_capsule((-7.2, 4.4, 0.0), (7.2, 4.4, 0.0), 1.85, 1.85, M4, 1, flat_caps=True)
    for sx in (-7.4, 7.4):
        sc.sculpt_ellipsoid((sx, 4.4, 0.0), (1.75, 2.35, 2.35), M2, 2)
    sc.add_beveled_box((0.0, 13.6, 0.0), (4.2, 14.8, 3.6), 0.8, M1, 3, relief=RELIEF_BROCADE)
    sc.sculpt_capsule((0.0, 7.6, 1.9), (0.0, 19.2, 1.9), 1.05, 1.05, M3, 4)
    sc.add_ring_torus((0.0, 24.8, 0.0), 7.2, 1.65, M2, 5, n_seg=20, n_sides=8)
    for si in range(6):
        sa = si * math.tau / 6.0
        sc.sculpt_capsule((0.0, 24.8, 0.0), (math.cos(sa) * 7.0, 24.8 + math.sin(sa) * 7.0, 0.0), 1.1, 0.95, M1, 6)
    sc.add_faceted_gem((0.0, 24.8, 0.0), (3.8, 3.8, 3.5), M3, 7, n_sides=8)


def _build_gargoyle_jaw_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gargoyle Jaw Ratchet Wrench: basalt-plated shaft & curved obsidian gargoyle horn-pincers."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.4, 2.25, M4, 1)
    sc.add_ring_torus((0.0, 2.4, 0.0), 3.3, 1.05, M2, 2, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 16.0, 0.0), (4.6, 7.2, 3.8), M1, 3, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((0.0, 16.0, 3.4), (2.4, 2.8, 1.6), M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        jpts = [(sx * 3.0, 20.6, 0.0), (sx * 7.4, 26.4, 0.0), (sx * 3.0, 33.0, 0.0)]
        sc.add_spline_tube(jpts, [2.3, 2.0, 1.0], [1.7, 1.5, 0.75], M2, 5, relief=RELIEF_CHITIN, n_rings=14, n_sides=8)
        sc.sculpt_capsule((sx * 6.8, 26.4, 0.0), (sx * 3.8, 26.4, 0.0), 1.0, 0.75, M1, 6)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 9.2, 2.7, M3, 7, n_sides=6)


def _build_cathedral_key_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Skeleton-Key Spanner: Gothic quatrefoil clover bow head, carved toothed key-bit jaw & moonlit core."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 19.2, 0.0), 2.2, 2.0, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Ornate toothed gothic skeleton-key bit projecting along +X on lower shaft (acting as spanner jaw!)
    sc.add_beveled_box((4.4, 7.4, 0.0), (6.4, 6.2, 3.0), 0.65, M2, 2)
    sc.add_beveled_box((5.6, 4.4, 0.0), (3.8, 2.4, 2.8), 0.5, M4, 3)
    sc.add_beveled_box((5.6, 10.4, 0.0), (3.8, 2.4, 2.8), 0.5, M4, 3)
    sc.sculpt_capsule((0.0, 11.4, 1.9), (0.0, 19.6, 1.9), 1.05, 1.05, M3, 4)
    # Quatrefoil gothic clover key-bow head encircling blazing cyan crystal
    for qa in range(4):
        ang = qa * math.tau / 4.0 + math.pi / 4.0
        sc.add_ring_torus((math.cos(ang) * 4.4, 26.2 + math.sin(ang) * 4.4, 0.0), 3.4, 1.25, M2, 5, n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 26.2, 0.0), 6.2, 1.35, M1, 6, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 26.2, 0.0), (3.6, 3.8, 3.4), M3, 7, n_sides=8)


def _build_nosferatu_organ_tuner_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nosferatu Organ-Reed Tuning Wrench: bat-winged crossguard, twin crimson tuning prongs & ruby core."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.4, 0.0), 2.35, 2.2, M4, 1)
    sc.add_faceted_gem((0.0, 2.2, 0.0), (2.8, 2.6, 2.6), M3, 2, n_sides=6)
    sc.add_beveled_box((0.0, 14.2, 0.0), (5.0, 11.4, 3.6), 0.9, M1, 3, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 19.8, 0.0), (12.8, 3.4, 3.8), 0.75, M2, 4)
    for sx in (-5.0, 5.0):
        sc.add_beveled_box((sx, 26.8, 0.0), (2.4, 11.8, 3.0), 0.6, M2, 5)
        sc.add_crystal_prism((sx, 32.0, 0.0), (sx * 0.14, 0.98, 0.0), 4.2, 1.55, M1, 6, n_sides=4)
    sc.add_ring_torus((0.0, 26.8, 0.0), 3.8, 0.95, M1, 7, rot_mat=rot_y(24.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 9.6, 2.75, M3, 8, n_sides=6)


# --- 6. ENGINEER MINE SCULPTORS (ALL 6 BESPOKE!) ---

def _build_blood_chalice_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Squat 3-Legged Pressurized Gothic Blood-Cauldron Mine: low octagonal canister, blast horns & crimson bands."""
    # Three flared wrought-iron tripod feet supporting a squat cauldron canister (NO goblet stem!)
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.6, 2.6, math.sin(la) * 8.6), (math.cos(la) * 4.8, 8.2, math.sin(la) * 4.8), 1.85, 2.1, M4, 1)
    # Low squat octagonal blood-iron pressure drum + bolted brass retaining bands
    sc.add_beveled_box((0.0, 11.8, 0.0), (14.4, 10.6, 14.4), 2.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 8.2, 0.0), 7.8, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 15.8, 0.0), 7.8, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Bold glowing crimson equatorial pressure-viewport band + side blast horns
    sc.add_ring_torus((0.0, 12.0, 0.0), 7.9, 1.45, M3, 5, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for si in range(4):
        ang = si * math.tau / 4.0 + math.pi / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.sculpt_capsule((dx * 6.8, 12.0, dz * 6.8), (dx * 11.4, 13.8, dz * 11.4), 1.9, 1.15, M2, 6, flat_caps=True)
        sc.sculpt_ellipsoid((dx * 11.8, 14.0, dz * 11.8), (1.45, 1.45, 1.45), M3, 7)
    # Squat domed pressure hatch + central glowing crimson trigger valve
    sc.sculpt_ellipsoid((0.0, 17.6, 0.0), (6.0, 2.8, 6.0), M4, 8)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (3.8, 3.0, 3.8), M3, 9, n_sides=8)


def _build_silver_stake_caltrop_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Silver-Stake Caltrop Mine: heavy octagonal blood-iron hub bristling with 6 faceted silver stakes."""
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (8.2, 6.2, 8.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.6, 0.0), 8.6, 1.45, M4, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for si in range(6):
        ang = si * math.tau / 6.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.6, 12.6, dz * 6.6), (dx * 0.92, -0.38 if si % 2 == 0 else 0.38, dz * 0.92), 6.8, 2.0, M2, 3, n_sides=4)
    sc.add_faceted_gem((0.0, 19.6, 0.0), (4.6, 4.0, 4.6), M3, 4, n_sides=8)


def _build_crimson_rose_cluster_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blooming Stained-Glass Rose Cluster Mine: thorny iron sepal cup, double layered rose petals & glowing core."""
    sc.sculpt_ellipsoid((0.0, 8.0, 0.0), (7.2, 4.2, 7.2), M4, 1, relief=RELIEF_BROCADE)
    for ci in range(4):
        ca = ci * math.tau / 4.0 + 0.40
        dx, dz = math.cos(ca), math.sin(ca)
        sc.add_crystal_prism((dx * 5.6, 7.4, dz * 5.6), (dx * 0.92, -0.38, dz * 0.92), 5.2, 1.65, M4, 2, n_sides=4)
    # Outer ring of 6 flaring sculpted rose-gold & crimson stained-glass petals
    for pi in range(6):
        pa = pi * math.tau / 6.0
        dx, dz = math.cos(pa), math.sin(pa)
        ppts = [(dx * 3.4, 9.6, dz * 3.4), (dx * 8.4, 13.8, dz * 8.4), (dx * 10.6, 19.2, dz * 10.6)]
        sc.add_spline_tube(ppts, [2.6, 3.1, 1.2], [1.6, 1.9, 0.8], M1 if pi % 2 == 0 else M2, 3 + pi, relief=RELIEF_BROCADE, n_rings=10, n_sides=8)
    # Inner cupped ring of 6 glowing magenta stained-glass petals framing blazing rose heart
    for pi in range(6):
        pa = pi * math.tau / 6.0 + math.pi / 6.0
        dx, dz = math.cos(pa), math.sin(pa)
        sc.add_crystal_prism((dx * 3.6, 12.2, dz * 3.6), (dx * 0.55, 0.84, dz * 0.55), 7.6, 2.4, M3 if pi % 2 == 0 else M2, 9, n_sides=4)
    sc.add_faceted_gem((0.0, 15.8, 0.0), (5.0, 5.4, 5.0), M3, 10, n_sides=8)


def _build_stained_glass_prism_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stained-Glass Prism-Pod Mine: suspended golden octahedron inside intersecting gothic gimbal arches."""
    sc.add_faceted_gem((0.0, 14.4, 0.0), (6.6, 8.8, 6.6), M3, 1, n_sides=8)
    sc.add_ring_torus((0.0, 14.4, 0.0), 9.2, 1.45, M2, 2, rot_mat=rot_x(58.0) @ rot_y(18.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.4, 0.0), 7.2, 1.15, M1, 3, rot_mat=rot_x(-42.0) @ rot_y(-24.0), n_seg=18, n_sides=6)
    for si in range(4):
        ang = si * math.tau / 4.0 + 0.50
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.4, 14.4, dz * 6.4), (dx * 0.85, 0.50 if si % 2 == 0 else -0.50, dz * 0.85), 6.2, 1.9, M2, 4, n_sides=4)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 5.2, 2.2, M1, 5, n_sides=4)


def _build_gargoyle_basalt_orb_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Carved Basalt Gargoyle-Head Orb Mine: horned stone gargoyle head, bold glowing violet eyes & equatorial rune ring."""
    # Carved basalt gargoyle orb skull + heavy brow ridge + angular stone bat-ears
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (7.6, 7.6, 7.6), M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 16.4, 4.6), (9.4, 2.8, 4.4), 0.85, M4, 2, relief=RELIEF_VORONOI_BASALT)
    # Twin curved silver-edged gargoyle horns + protruding side bat-ears
    for sx in (-1.0, 1.0):
        hpts = [(sx * 3.4, 19.0, 0.0), (sx * 6.8, 23.8, -0.6), (sx * 4.4, 27.6, 0.6)]
        sc.add_spline_tube(hpts, [2.1, 1.7, 0.85], [1.7, 1.4, 0.7], M2, 3, n_rings=12, n_sides=8)
        sc.add_crystal_prism((sx * 6.4, 15.2, 0.0), (sx * 0.92, 0.38, 0.0), 5.4, 2.1, M4, 4, n_sides=4)
    # Bold blazing violet eyes (front) + glowing third-eye crest + glowing maw vent + equatorial rune ring!
    for sx in (-2.8, 2.8):
        sc.sculpt_ellipsoid((sx, 14.8, 6.8), (2.05, 1.55, 1.55), M3, 5)
        sc.sculpt_ellipsoid((sx, 14.8, -6.8), (1.8, 1.4, 1.4), M3, 5)
    sc.add_faceted_gem((0.0, 18.8, 6.0), (2.2, 2.4, 1.8), M3, 6, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 10.2, 6.8), (3.2, 1.65, 1.55), M3, 7)
    # Prominent luminous violet equatorial rune ring wrapped around the basalt orb (vivid 4-angle EMI!)
    sc.add_ring_torus((0.0, 12.6, 0.0), 8.2, 1.35, M3, 8, rot_mat=rot_x(86.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.0, 1.05, M2, 9, rot_mat=rot_x(86.0), n_seg=20, n_sides=6)


def _build_nosferatu_coffin_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horizontal Chained Gothic Reliquary Casket Bomb: angled iron casket, rose-gold chains, side blast vents & coiled top fuse."""
    rm = rot_z(14.0) @ rot_y(-12.0)
    # Wide horizontal Gothic iron reliquary casket + beveled stepped lid (NO upright coffin silhouette!)
    sc.add_beveled_box((0.0, 9.6, 0.0), (17.8, 7.6, 9.4), 1.2, M4, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-0.6, 13.8, 0.0), (16.4, 3.2, 8.6), 0.9, M1, 2, rot_mat=rm, relief=RELIEF_BROCADE, top_scale=0.80)
    # Heavy rose-gold binding chain straps wrapping vertically around the horizontal casket
    for bx in (-4.8, 4.8):
        sc.add_ring_torus((bx, 10.6 + bx * 0.24, 0.0), 5.6, 1.25, M2, 3, rot_mat=rm @ rot_y(90.0), n_seg=18, n_sides=6)
    # Glowing crimson side blast vents (front, back & both horizontal ends!)
    sc.add_beveled_box((0.0, 9.8, 4.8), (11.2, 2.8, 1.6), 0.45, M3, 4, rot_mat=rm)
    sc.add_beveled_box((0.0, 9.8, -4.8), (11.2, 2.8, 1.6), 0.45, M3, 4, rot_mat=rm)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 9.0, 9.6 + sx * 2.2, 0.0), (2.2, 2.8, 3.0), M3, 5)
    # Exposed coiled brass top fuse rising dynamically above the casket lid + blazing ruby detonator spark!
    fpts = [(-1.0, 15.2, 0.0), (-3.8, 18.8, 1.6), (1.8, 21.4, -1.6), (-1.4, 24.4, 1.0), (3.4, 25.8, 0.0)]
    sc.add_spline_tube(fpts, [1.3, 1.2, 1.15, 1.1, 1.0], [1.15, 1.05, 1.0, 0.95, 0.9], M2, 6, n_rings=18, n_sides=6)
    sc.add_faceted_gem((4.2, 26.2, 0.0), (3.1, 3.2, 3.1), M3, 7, n_sides=8)


# --- 7. ENGINEER DRILL & PICKAXE SCULPTORS (3 BESPOKE + 1 ARCHETYPE) ---

def _build_silver_fang_pickaxe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Silver-Fang Gothic Pickaxe: mahogany-iron shaft, bat-crest collar & curved silver-fang pick blades."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 30.2, 0.0), 1.9, 2.15, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (2.9, 2.3, 2.6), M2, 2)
    sc.sculpt_ellipsoid((0.0, 27.0, 0.0), (5.0, 4.6, 4.0), M2, 3, relief=RELIEF_FLUTED_ARMOR)
    pts = [(-13.4, 21.4, 0.0), (-6.8, 27.8, 0.0), (0.0, 29.4, 0.0), (6.8, 27.8, 0.0), (13.4, 21.4, 0.0)]
    sc.add_spline_tube(pts, [1.25, 3.0, 3.6, 3.0, 1.25], [1.0, 2.1, 2.5, 2.1, 1.0], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=10)
    sc.add_faceted_gem((0.0, 27.2, 0.0), (3.3, 3.6, 4.5), M3, 5, n_sides=6)
    sc.add_crystal_prism((0.0, 30.0, 0.0), (0.0, 1.0, 0.0), 5.4, 2.35, M3, 6, n_sides=4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 27.8, 2.15), (sx * 10.8, 24.0, 1.55), 1.25, 0.95, M3, 7)
        sc.sculpt_capsule((sx * 4.4, 27.8, -2.15), (sx * 10.8, 24.0, -1.55), 1.25, 0.95, M3, 7)
        sc.add_crystal_prism((sx * 11.4, 23.2, 0.0), (sx * 0.78, -0.62, 0.0), 4.0, 1.5, M3, 8, n_sides=4)


def _build_gargoyle_twin_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gargoyle Twin-Auger Crusher: obsidian gargoyle-head motor housing & twin counter-rotating horned cones."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.6, 8.0, 6.4), 1.4, M1, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((0.0, 12.8, 3.6), (3.1, 3.1, 1.9), M3, 3, n_sides=8)
    for sx in (-3.3, 3.3):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 32.8, 0.0), 2.85, 0.65, M2, 4, flat_caps=False)
        for fi in range(4):
            t = (fi + 0.4) / 4.0
            y = 17.6 + t * 12.4
            rad = 2.95 * (1.0 - t * 0.68)
            sc.add_ring_torus((sx, y, 0.0), rad, 0.85, M3 if fi % 2 == 0 else M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0 if sx > 0 else -18.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 8.4, 2.0, M3, 6, n_sides=4)


def _build_bloodmoon_prism_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bloodmoon Prism Laser-Cutter: rose-gold cathedral flange housing, 3 focus rings & giant ruby prism bit."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 11.2, 0.0), 2.5, 3.3, M4, 1)
    sc.add_beveled_box((0.0, 13.0, 0.0), (10.6, 8.2, 6.8), 1.4, M1, 2, relief=RELIEF_BROCADE, top_scale=0.82)
    sc.add_faceted_gem((0.0, 13.0, 3.8), (3.0, 3.0, 1.9), M3, 3, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 17.4, 4.3, M3, 4, n_sides=6, tip_frac=0.62)
    for ri in range(3):
        ry = 18.8 + ri * 4.4
        rr = 5.5 - ri * 1.15
        sc.add_ring_torus((0.0, ry, 0.0), rr, 0.95, M2 if ri % 2 == 0 else M1, 5 + ri, rot_mat=rot_x(78.0) @ rot_z(16.0 if ri % 2 == 0 else -16.0), n_seg=16, n_sides=6)


# --- 8. MELEE SCULPTORS (ALL 4 BESPOKE GOTHIC BLADES!) ---

def _build_silver_stake_rapier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Silver-Stake Rapier: wide rose-gold swept basket-hilt guard, twin quillons & silver fuller blade."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.8, 2.0, M4, 1)
    sc.add_faceted_gem((0.0, 1.6, 0.0), (2.9, 2.7, 2.7), M2, 2, n_sides=8)
    # Ornate wide Gothic swept-cup basket guard + knuckle bow (ensures rich iconic silhouette >= 200px!)
    sc.add_ring_torus((0.0, 10.6, 0.0), 5.6, 1.4, M2, 3, rot_mat=rot_x(64.0), n_seg=18, n_sides=8)
    bow = [(0.0, 2.0, 0.0), (6.4, 5.2, 0.0), (7.6, 9.8, 0.0), (3.6, 11.4, 0.0)]
    sc.add_spline_tube(bow, [1.5, 1.75, 1.75, 1.5], [1.3, 1.45, 1.45, 1.3], M2, 4, n_rings=14, n_sides=8)
    for sx in (-1.0, 1.0):
        qpts = [(sx * 2.2, 10.6, 0.0), (sx * 8.6, 11.8, 0.0), (sx * 10.2, 15.2, 0.0)]
        sc.add_spline_tube(qpts, [1.9, 1.65, 0.95], [1.4, 1.2, 0.7], M2, 5, relief=RELIEF_BROCADE, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 11.0, 2.8), (2.9, 3.1, 2.0), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 10.8, 0.0), (0.0, 36.2, 0.0), 4.8, 1.85, M1, M3, M2, part_id=7, guard_span=1.5)


def _build_blood_iron_claymore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blood-Iron Cathedral Claymore: pointed-arch gothic crossguard, rose pommel & triple ruby fuller runes."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.75, 1.9, M4, 1)
    sc.add_ring_torus((0.0, 2.0, 0.0), 3.0, 1.0, M2, 2, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 10.4, 0.0), (14.2, 3.8, 4.2), 0.9, M2, 3, relief=RELIEF_BROCADE, top_scale=0.72)
    sc.add_faceted_gem((0.0, 10.6, 2.6), (2.9, 3.2, 1.9), M3, 4, n_sides=8)
    sc.add_ornate_blade((0.0, 10.8, 0.0), (0.0, 36.4, 0.0), 5.8, 1.95, M1, M3, M2, part_id=5, guard_span=1.7)
    for si in range(3):
        sy = 16.4 + si * 5.2
        sc.add_crystal_prism((0.0, sy, 1.7), (0.0, 0.94, 0.34), 3.8, 1.6, M3, 6 + si, n_sides=4)


def _build_gargoyle_obsidian_greatsword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gargoyle Obsidian Greatsword: sweeping horned gargoyle-wing crossguard & serrated silver-edged blade."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.75, 1.9, M4, 1)
    sc.add_crystal_prism((0.0, 2.6, 0.0), (0.0, -1.0, 0.0), 3.4, 2.3, M2, 2, n_sides=4)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.4, 10.0, 0.0), (sx * 8.0, 12.6, 0.0), (sx * 10.6, 18.4, 0.0)]
        sc.add_spline_tube(wpts, [2.4, 2.1, 0.95], [1.65, 1.4, 0.7], M2, 3, relief=RELIEF_CHITIN, n_rings=14, n_sides=8)
        sc.sculpt_capsule((sx * 5.6, 11.4, 0.0), (sx * 8.6, 8.6, 0.0), 1.3, 0.75, M2, 4)
    sc.add_faceted_gem((0.0, 10.6, 2.4), (2.9, 3.2, 2.0), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 10.2, 0.0), (0.0, 36.6, 0.0), 5.9, 1.95, M1, M3, M2, part_id=6, guard_span=1.65)


def _build_nosferatu_crimson_greatsword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Nosferatu Crimson Greatsword: bat-wing rose-gold guard, eclipsing bloodmoon ring & ruby spine."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.4, 0.0), 1.75, 1.9, M4, 1)
    sc.add_faceted_gem((0.0, 1.6, 0.0), (2.8, 2.7, 2.7), M3, 2, n_sides=8)
    for sx in (-1.0, 1.0):
        hpts = [(sx * 1.4, 9.8, 0.0), (sx * 7.8, 11.2, 0.0), (sx * 10.2, 17.4, 0.0)]
        sc.add_spline_tube(hpts, [2.35, 1.95, 0.95], [1.65, 1.4, 0.7], M2, 3, relief=RELIEF_BROCADE, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 4.7, 1.2, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 2.4), (3.1, 3.3, 2.1), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 10.4, 0.0), (0.0, 36.8, 0.0), 6.0, 1.95, M1, M3, M2, part_id=6, guard_span=1.7)


# --- 9. RANGER SCULPTORS (3 BESPOKE + 1 CROSSBOW ARCHETYPE) ---

def _build_crimson_rose_longbow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crimson Rose Gothic Longbow: arched thorn-crested limbs, rose-window grip medallion & nocked ruby arrow."""
    pts = [(-3.4, 2.8, 0.0), (7.8, 10.4, 0.0), (10.8, 18.5, 0.0), (7.8, 26.6, 0.0), (-3.4, 34.2, 0.0)]
    sc.add_spline_tube(pts, [2.4, 3.4, 3.9, 3.4, 2.4], [1.85, 2.5, 2.9, 2.5, 1.85], M1, 1, relief=RELIEF_BROCADE, n_rings=22, n_sides=10)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((6.8, 18.5 + sy * 10.0, 0.0), (0.85, sy * 0.52, 0.0), 5.6, 2.05, M2, 2, n_sides=4)
        sc.add_crystal_prism((2.6, 18.5 + sy * 13.0, 0.0), (0.55, sy * 0.82, 0.0), 4.6, 1.75, M2, 3, n_sides=4)
    sc.add_ring_torus((10.4, 18.5, 0.0), 4.4, 1.3, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((10.4, 18.5, 1.8), (2.7, 2.9, 1.9), M3, 5, n_sides=8)
    sc.sculpt_capsule((-2.8, 3.6, 0.0), (-2.8, 33.4, 0.0), 1.2, 1.2, M3, 6)
    sc.sculpt_capsule((-3.6, 18.5, 0.6), (14.4, 18.5, 0.6), 1.5, 1.5, M2, 7)
    sc.add_crystal_prism((12.0, 18.5, 0.6), (1.0, 0.0, 0.0), 6.2, 2.8, M3, 8, n_sides=4)


def _build_belfry_twin_arbalest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Belfry Twin-Prod Arbalest: carved mahogany tiller, stacked twin brass prods & clockwork wheel."""
    sc.add_beveled_box((0.0, 14.2, 0.0), (5.0, 24.4, 3.8), 0.9, M4, 1, relief=RELIEF_WOOD_PLANKS)
    # Twin stacked arched crossbow prods at y=21.2 and y=26.6
    for py, span, m_id in [(21.0, 11.4, M1), (26.4, 13.0, M2)]:
        bpts = [(-span, py - 5.2, 0.0), (-span * 0.52, py - 0.8, 0.0), (0.0, py + 1.4, 0.0), (span * 0.52, py - 0.8, 0.0), (span, py - 5.2, 0.0)]
        sc.add_spline_tube(bpts, [1.5, 2.25, 2.6, 2.25, 1.5], [1.2, 1.7, 1.95, 1.7, 1.2], m_id, 2, n_rings=18, n_sides=8)
        sc.sculpt_capsule((-span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.9, 0.9, M3, 3)
        sc.sculpt_capsule((span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.9, 0.9, M3, 3)
    # Clockwork winding gear wheel on side + glowing golden bolt locked on rail
    sc.add_ring_torus((4.0, 10.6, 0.0), 3.4, 1.0, M2, 4, n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 13.6, 1.8), (0.0, 31.0, 1.8), 1.35, 1.25, M2, 5)
    sc.add_crystal_prism((0.0, 29.8, 1.8), (0.0, 1.0, 0.0), 6.2, 2.5, M3, 6, n_sides=4)


def _build_vampire_hunter_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vampire-Hunter Crimson Carbine: carved mahogany stock, bat-wing brass shrouds, cross-bayonet & ruby scope."""
    pts_st = [(-5.4, 2.2, 0.0), (-3.8, 7.6, 0.0), (-0.8, 12.6, 0.0)]
    sc.add_spline_tube(pts_st, [2.6, 2.2, 2.5], [1.8, 1.6, 1.8], M4, 1, relief=RELIEF_WOOD_PLANKS, n_rings=12, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (6.8, 9.8, 4.4), 1.0, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.8, 18.0, 0.0), (sx * 8.2, 22.4, 0.0), (sx * 8.8, 27.6, 0.0)]
        sc.add_spline_tube(wpts, [1.95, 1.65, 0.9], [1.35, 1.15, 0.65], M2, 3, relief=RELIEF_CHITIN, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 8.0, 26.2, 0.0), (0.0, 17.6, 0.8), 0.9, 0.9, M3, 4)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 34.0, 0.0), 1.9, 1.4, M1, 5, flat_caps=True)
    sc.add_crystal_prism((0.0, 33.0, 0.0), (0.0, 1.0, 0.0), 5.2, 2.1, M3, 6, n_sides=4)
    sc.sculpt_capsule((4.8, 11.4, 0.0), (4.8, 21.0, 0.0), 1.6, 1.8, M2, 7)
    sc.sculpt_ellipsoid((4.8, 21.6, 0.0), (1.9, 1.4, 1.9), M3, 8)


# --- 10. MAGE SCULPTORS (ALL 3 BESPOKE!) ---

def _build_blood_rose_grimoire(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blood-Rose Gothic Grimoire: heavy velvet-iron cathedral tome, rose-gold clasps & blazing rose-window jewel."""
    sc.add_open_or_closed_tome((0.0, 14.0, 0.0), 17.6, 22.4, 6.2, M1, M4, M2, M3, part_base=1, open_angle_deg=0.0)
    # Ornate Gothic silver-cross cover straps & corner boss clasps
    sc.add_beveled_box((0.0, 14.0, 3.6), (2.4, 18.8, 1.4), 0.35, M2, 6)
    sc.add_beveled_box((0.0, 15.6, 3.6), (13.4, 2.4, 1.4), 0.35, M2, 6)
    sc.add_ring_torus((0.0, 15.6, 4.0), 4.6, 1.05, M2, 7, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 15.6, 4.4), (3.4, 3.6, 2.2), M3, 8, n_sides=8)


def _build_gothic_lantern_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Cathedral Lantern-Censer Staff: tall wrought-iron crook suspending a glowing hexagonal lantern."""
    sc.sculpt_capsule((-2.4, 1.6, 0.0), (-2.4, 24.4, 0.0), 1.8, 2.0, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.4, 21.0, 0.0), 3.1, 0.95, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Sweeping iron shepherd's crook arch arching over to +X to hang the lantern
    crook = [(-2.4, 23.6, 0.0), (-2.6, 30.8, 0.0), (1.8, 35.6, 0.0), (7.0, 33.4, 0.0), (6.4, 29.0, 0.0)]
    sc.add_spline_tube(crook, [2.05, 1.95, 1.85, 1.6, 1.2], [1.65, 1.55, 1.45, 1.3, 1.0], M1, 3, relief=RELIEF_BROCADE, n_rings=18, n_sides=8)
    # Suspended hexagonal Gothic cathedral lantern with glowing censer ember core
    sc.add_beveled_box((6.2, 27.6, 0.0), (7.6, 2.6, 7.6), 0.6, M2, 4, top_scale=0.55)
    sc.add_beveled_box((6.2, 18.6, 0.0), (6.4, 2.2, 6.4), 0.55, M2, 5)
    for dx in (-2.8, 2.8):
        for dz in (-2.8, 2.8):
            sc.sculpt_capsule((6.2 + dx, 19.6, dz), (6.2 + dx, 26.6, dz), 0.85, 0.85, M1, 6)
    sc.add_faceted_gem((6.2, 23.2, 0.0), (3.4, 4.4, 3.4), M3, 7, n_sides=6)
    sc.add_crystal_prism((6.2, 17.8, 0.0), (0.0, -1.0, 0.0), 3.6, 1.5, M2, 8, n_sides=4)


def _build_bloodmoon_cathedral_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bloodmoon Cathedral-Spire Scepter: fluted silver-obsidian shaft, pointed rose-arch & levitating bloodmoon."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.8, 0.0), 1.8, 2.1, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.2, 0.0), 3.5, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Sweeping gothic pointed cathedral-arch arms embracing blazing bloodmoon orb
    for sx in (-1.0, 1.0):
        apts = [(sx * 1.4, 22.4, 0.0), (sx * 8.0, 26.8, 0.0), (sx * 6.6, 34.4, 0.0)]
        sc.add_spline_tube(apts, [2.2, 1.9, 1.0], [1.7, 1.5, 0.8], M2, 3, relief=RELIEF_BROCADE, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 29.2, 0.0), 6.0, 1.2, M1, 4, rot_mat=rot_x(30.0) @ rot_y(24.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 29.2, 0.0), (4.5, 4.5, 4.5), M3, 5)
    sc.add_crystal_prism((0.0, 33.4, 0.0), (0.0, 1.0, 0.0), 4.6, 1.8, M3, 6, n_sides=4)


# --- 11. SUMMONER SCULPTORS (2 BESPOKE + 1 WHIP ARCHETYPE) ---

def _build_nosferatu_chain_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nosferatu Dual-Thorn Chain Scourge: rose-gold vampire hilt splitting into dual barbed ruby chains."""
    sc.sculpt_capsule((-5.0, 2.0, 0.0), (-3.6, 14.0, 0.0), 2.05, 2.25, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-3.4, 15.0, 0.0), (7.0, 3.8, 4.0), 0.75, M2, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-3.4, 15.0, 2.6), (2.6, 2.7, 1.8), M3, 3, n_sides=6)
    pts_hi = [(-3.2, 16.6, 0.0), (-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0), (12.2, 18.6, 0.0)]
    sc.add_spline_tube(pts_hi, [2.2, 2.0, 1.8, 1.55, 1.0], [1.75, 1.6, 1.45, 1.25, 0.85], M1, 4, n_rings=22, n_sides=8)
    for bpt in [(-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0)]:
        sc.sculpt_ellipsoid(bpt, (2.35, 2.35, 2.35), M2, 5)
    sc.add_crystal_prism((12.2, 18.6, 0.0), (0.35, -0.94, 0.0), 5.2, 2.0, M3, 6, n_sides=4)
    pts_lo = [(-1.8, 15.6, 0.6), (4.2, 20.8, 0.6), (8.8, 15.2, 0.6), (10.2, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.8, 1.6, 1.4, 0.95], [1.4, 1.3, 1.15, 0.8], M2, 7, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.2, 8.2, 0.6), (0.45, -0.89, 0.0), 4.8, 1.85, M3, 8, n_sides=4)


def _build_vampire_bat_swarm_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vampire Bat-Swarm Summoning Staff: velvet-iron staff crowned by spread-winged vampire bat & amethyst orb."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.8, 0.0), 2.15, 2.4, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.4, 3.0), M2, 7)
    sc.add_ring_torus((0.0, 21.6, 0.0), 3.7, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 26.2, 0.0), (5.4, 5.4, 4.4), M1, 3, relief=RELIEF_CHITIN)
    sc.add_faceted_gem((0.0, 26.2, 4.0), (2.9, 3.3, 1.9), M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.6, 26.8, 0.0), (sx * 10.6, 31.6, -0.4), (sx * 12.2, 25.8, -0.8)]
        sc.add_spline_tube(wpts, [2.7, 2.35, 1.1], [1.65, 1.4, 0.75], M2, 5, relief=RELIEF_CHITIN, n_rings=12, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 33.4, 0.0), (4.0, 4.0, 4.0), M3, 6)


# --- 12. ROGUE SCULPTORS (ALL 3 BESPOKE!) ---

def _build_silver_fang_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Silver-Fang Stiletto Dagger: iron ring pommel, flared bat-wing guard & moonlit cyan silver-stake blade."""
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.0, 1.0, M2, 1, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 3.2, 0.0), (2.5, 2.5, 2.6), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 12.4, 0.0), 1.7, 1.85, M4, 3)
    for sx in (-1.0, 1.0):
        gpts = [(sx * 1.2, 12.6, 0.0), (sx * 6.2, 14.6, 0.0), (sx * 7.8, 18.0, 0.0)]
        sc.add_spline_tube(gpts, [2.1, 1.85, 0.95], [1.5, 1.3, 0.7], M2, 4, relief=RELIEF_BROCADE, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.9, 3.2, 3.3), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 32.4, 0.0), 5.6, 1.9, M1, M3, M2, part_id=6, guard_span=1.45)
    for sz in (-1.45, 1.45):
        sc.sculpt_capsule((0.0, 14.8, sz), (0.0, 28.2, sz), 1.5, 0.95, M3, 7)
    sc.add_crystal_prism((0.0, 27.4, 0.0), (0.0, 1.0, 0.0), 5.8, 2.25, M3, 8, n_sides=4)


def _build_crimson_rose_chakram(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crimson Rose-Saw Chakram: gothic rose-gold saw ring, inner stained-glass halo & 8 swept thorn blades."""
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.2, 2.35, M1, 1, n_seg=22, n_sides=8, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 14.2, 0.0), 5.4, 1.25, M2, 2, n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 14.2, 0.0), 6.8, 1.0, M3, 3, n_seg=20, n_sides=6)
    for bi in range(8):
        ba = bi * math.tau / 8.0
        sc.add_crystal_prism(
            (math.cos(ba) * 8.4, 14.2 + math.sin(ba) * 8.4, 0.0),
            (math.cos(ba + 0.28), math.sin(ba + 0.28), 0.0),
            5.0 if bi % 2 == 0 else 4.0,
            1.8 if bi % 2 == 0 else 1.45,
            M3 if bi % 2 == 0 else M2,
            4 + bi,
            n_sides=4,
        )


def _build_nosferatu_claw_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nosferatu Bat-Claw Sai Dagger: curved rose-gold bat-fang side prongs & blazing crimson spear center."""
    sc.add_ring_torus((0.0, 3.0, 0.0), 2.9, 1.05, M2, 1, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 3.0, 0.0), (2.45, 2.45, 2.55), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 12.6, 0.0), 1.7, 1.85, M4, 3)
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 12.8, 0.0), (sx * 7.0, 15.8, 0.0), (sx * 6.0, 24.6, 0.0)]
        sc.add_spline_tube(pts, [2.1, 1.8, 0.9], [1.5, 1.3, 0.68], M2, 4, relief=RELIEF_CHITIN, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 6.0, 23.6, 0.0), (sx * -0.10, 1.0, 0.0), 5.0, 1.7, M3, 5, n_sides=4)
    sc.add_ornate_blade((0.0, 12.6, 0.0), (0.0, 33.4, 0.0), 5.3, 1.9, M1, M3, M2, part_id=6, guard_span=1.4)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.8, 3.1, 3.25), M3, 7, n_sides=8)
    for sz in (-1.45, 1.45):
        sc.sculpt_capsule((0.0, 15.2, sz), (0.0, 28.6, sz), 1.45, 0.9, M3, 8)
    sc.add_crystal_prism((0.0, 28.0, 0.0), (0.0, 1.0, 0.0), 5.6, 2.1, M3, 9, n_sides=4)


# --- 13. PALADIN SCULPTORS (ALL 3 BESPOKE!) ---

def _build_cathedral_silver_maul(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Silver Gothic Warhammer: gabled chapel-roof silver head, cross-boss & stained-glass panes."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 25.0, 0.0), 1.8, 2.1, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.8, 2.3, 2.7), M2, 2)
    sc.add_ring_torus((0.0, 20.0, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 26.4, 0.0), (16.4, 9.8, 8.2), 1.5, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 7.8, 26.4, 0.0), (2.8, 10.6, 8.8), 0.7, M2, 5)
    sc.add_faceted_gem((0.0, 26.4, 4.6), (3.5, 4.0, 2.1), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 30.8, 0.0), (0.0, 1.0, 0.0), 6.0, 2.8, M3, 7, n_sides=4)


def _build_silver_stake_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Silver-Stake Gothic Jousting Lance: fluted cathedral vamplate cone, winged cross-guard & golden-lit stake."""
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 19.6, 0.0), 1.75, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 1.6, 0.0), (2.7, 2.2, 2.7), M2, 2)
    sc.add_beveled_box((0.0, 14.8, 0.0), (8.8, 5.8, 8.8), 1.1, M2, 3, top_scale=0.52)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.8, 20.0, 0.0), (sx * 8.0, 23.0, 0.0), (sx * 9.8, 28.0, 0.0)]
        sc.add_spline_tube(wpts, [2.2, 1.85, 0.95], [1.55, 1.3, 0.7], M1, 4, relief=RELIEF_BROCADE, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 20.6, 2.6), (2.9, 3.1, 2.0), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 15.2, 3.2, M3, 6, n_sides=4)


def _build_crimson_sanctuary_bell_maul(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crimson Sanctuary Bell-Maul: colossal double-bell gothic head, ruby reliquary heart & cathedral spire."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 25.0, 0.0), 1.85, 2.15, M4, 1)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.8, 2.3, 2.7), M2, 2)
    sc.add_ring_torus((0.0, 20.4, 0.0), 3.7, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 26.8, 0.0), (12.0, 10.6, 8.8), 1.6, M1, 4, relief=RELIEF_BROCADE)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.2, 26.8, 0.0), (sx * 11.0, 26.8, 0.0), 3.4, 4.6, M2, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 26.8, 4.9), (3.7, 4.2, 2.2), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 6.2, 2.9, M3, 7, n_sides=4)


# --- 14. BARD SCULPTORS (ALL 2 BESPOKE GOTHIC INSTRUMENTS!) ---

def _build_pipe_organ_lute(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Baroque Pipe-Organ Lute: pear-shaped gothic mahogany body, rose-window soundhole & side brass organ pipes."""
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 9.2, 4.6), M1, 1, relief=RELIEF_WOOD_PLANKS)
    sc.add_ring_torus((0.0, 11.0, 4.2), 3.6, 1.0, M2, 2, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 11.0, 4.6), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    # Long fretted gothic lute neck + scrolled headstock
    sc.add_beveled_box((0.0, 25.0, 0.0), (3.4, 15.6, 2.4), 0.55, M4, 4)
    sc.add_ring_torus((0.0, 33.4, 0.0), 2.8, 0.95, M2, 5, n_seg=14, n_sides=6)
    # Miniature graduated brass organ-pipes mounted symmetrically on shoulders
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.2, 16.2, 0.0), (sx * 5.2, 26.2, 0.0), 1.35, 1.2, M2, 6, flat_caps=True)
        sc.sculpt_capsule((sx * 7.4, 14.2, 0.0), (sx * 7.4, 22.4, 0.0), 1.15, 1.05, M2, 6, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 5.2, 26.6, 0.0), (1.25, 1.25, 1.25), M3, 7)
    for sx in (-1.0, 0.0, 1.0):
        sc.sculpt_capsule((sx * 0.95, 6.2, 4.8 if sx == 0 else 4.5), (sx * 0.85, 31.8, 1.5), 0.55, 0.55, M3, 8)


def _build_crimson_nocturne_violin(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crimson Nocturne Vampire Violin: hourglass crimson body, scrolled rose-gold pegbox & diagonal glowing bow."""
    # Classic hourglass violin silhouette (lower bout + upper bout + waist bridge)
    sc.sculpt_ellipsoid((0.0, 8.6, 0.0), (7.6, 6.4, 3.6), M1, 1, relief=RELIEF_BROCADE)
    sc.sculpt_ellipsoid((0.0, 17.6, 0.0), (6.0, 5.2, 3.4), M1, 2, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 13.0, 0.0), (8.6, 4.8, 3.2), 0.9, M1, 3)
    # Glowing ruby f-holes & central bridge gem
    for sx in (-3.2, 3.2):
        sc.sculpt_capsule((sx, 10.6, 3.4), (sx * 0.82, 15.8, 3.4), 0.95, 0.85, M3, 4)
    sc.add_faceted_gem((0.0, 13.2, 3.8), (2.4, 2.6, 1.6), M3, 5, n_sides=6)
    # Tall gothic fingerboard & scrolled pegbox
    sc.add_beveled_box((0.0, 26.2, 0.0), (3.0, 14.4, 2.4), 0.5, M4, 6)
    sc.add_ring_torus((0.0, 33.8, 0.0), 2.5, 0.95, M2, 7, n_seg=14, n_sides=6)
    # Dramatic diagonal rose-gold & luminous crimson violin bow crossing the violin!
    sc.sculpt_capsule((-10.8, 7.6, 4.2), (10.8, 22.8, 4.2), 1.05, 0.85, M2, 8)
    sc.sculpt_capsule((-10.2, 8.6, 4.4), (10.2, 23.6, 4.4), 0.72, 0.72, M3, 9)


# --- 15. ALCHEMIST SCULPTORS (ALL 2 BESPOKE GOTHIC VESSELS!) ---

def _build_crimson_blood_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crimson Blood-Vial Grenade: diamond gothic glass flask, bat-rib iron straps & blazing crimson fuse."""
    sc.add_potion_vessel((0.0, 2.2, 0.0), 22.8, 8.6, 2.9, 0.76, M4, M3, M2, M1, part_base=1, shape="diamond")
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.6, 1.4, M2, 6, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.8, 0.0), 8.2, 1.15, M1, 7, rot_mat=rot_y(26.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        hpts = [(sx * 3.0, 18.8, 0.0), (sx * 6.0, 16.6, 0.0), (sx * 5.8, 12.6, 0.0)]
        sc.add_spline_tube(hpts, [1.15, 1.05, 1.05], [1.0, 0.95, 0.95], M2, 8, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 23.6, 0.0), (5.8, 28.4, 0.0), 1.15, 0.95, M2, 9)
    sc.add_faceted_gem((6.6, 29.0, 0.0), (2.9, 2.9, 2.9), M3, 10, n_sides=6)


def _build_silver_mist_censer_bomb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Silver-Mist Gothic Thurible Censer Bomb: pierced silver dome, triple chains & glowing emerald-silver mist."""
    sc.sculpt_ellipsoid((0.0, 9.2, 0.0), (7.4, 5.8, 7.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.4, 0.0), 7.8, 1.35, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing emerald-silver alchemical mist vent belt + glowing upper censer chamber
    sc.sculpt_ellipsoid((0.0, 12.2, 0.0), (7.5, 2.5, 7.5), M3, 3)
    sc.add_faceted_gem((0.0, 16.0, 0.0), (5.0, 4.4, 5.0), M3, 7, n_sides=8)
    # Pointed pierced gothic spire lid & 3 suspension chains leading to top handle ring
    sc.add_crystal_prism((0.0, 18.8, 0.0), (0.0, 1.0, 0.0), 4.8, 3.2, M2, 4, n_sides=6)
    for ci in range(3):
        ca = ci * math.tau / 3.0 + 0.35
        sc.sculpt_capsule((math.cos(ca) * 7.2, 11.2, math.sin(ca) * 7.2), (0.0, 25.4, 0.0), 1.05, 0.95, M4, 5)
    sc.add_ring_torus((0.0, 26.8, 0.0), 3.2, 1.1, M2, 6, n_seg=14, n_sides=6)


# --- 16. REAPER / NECROMANCER SCULPTORS (ALL 2 BESPOKE GOTHIC SCYTHES!) ---

def _build_crimson_moon_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crimson Moon Gothic Scythe: silver-ribbed shaft, velvet sash banner & blazing ruby bloodmoon crescent."""
    sc.sculpt_capsule((-4.6, 2.4, 0.0), (-2.0, 31.0, 0.0), 2.3, 2.6, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-4.8, 2.6, 0.0), 3.2, 1.15, M2, 2, n_seg=14, n_sides=6)
    for wy in (11.6, 18.0, 24.0):
        sc.add_ring_torus((-3.6 + (wy - 11.6) * 0.09, wy, 0.0), 3.1, 1.05, M2, 3, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sash = [(-2.6, 23.6, 0.0), (1.6, 19.8, 0.0), (4.2, 14.2, 0.0)]
    sc.add_spline_tube(sash, [2.1, 1.85, 0.95], [1.25, 1.15, 0.65], M2, 9, relief=RELIEF_BROCADE, n_rings=12, n_sides=8)
    sc.add_beveled_box((-2.2, 29.0, 0.0), (7.6, 6.6, 4.8), 1.1, M2, 4, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-2.2, 29.0, 3.0), (3.2, 3.4, 2.1), M3, 5, n_sides=8)
    pts = [(-2.4, 31.0, 0.0), (5.4, 34.6, 0.0), (12.8, 29.0, 0.0), (14.8, 17.6, 0.0)]
    sc.add_spline_tube(pts, [5.2, 6.4, 4.8, 1.25], [2.2, 2.1, 1.65, 0.7], M1, 6, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=10)
    epts = [(0.6, 28.2, 0.7), (6.6, 30.6, 0.7), (11.8, 26.0, 0.7), (14.0, 17.8, 0.7)]
    sc.add_spline_tube(epts, [2.2, 2.5, 2.0, 0.85], [1.25, 1.25, 1.0, 0.52], M3, 7, n_rings=16, n_sides=8)
    sc.add_crystal_prism((-5.2, 30.2, 0.0), (-0.86, 0.50, 0.0), 6.2, 2.2, M3, 8, n_sides=4)


def _build_nosferatu_twin_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nosferatu Twin-Fang Gothic Scythe: fluted silver-obsidian shaft, bat-wing socket & twin amethyst blades."""
    sc.sculpt_capsule((-4.8, 1.8, 0.0), (-1.8, 31.2, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((-5.0, 2.0, 0.0), (2.7, 2.5, 2.5), M2, 2)
    sc.add_beveled_box((-2.2, 27.6, 0.0), (6.6, 6.2, 4.4), 1.0, M2, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-2.2, 27.6, 2.8), (3.2, 3.4, 2.1), M3, 4, n_sides=8)
    sc.add_crystal_prism((-5.0, 29.2, 0.0), (-0.75, 0.66, 0.0), 6.4, 2.1, M3, 5, n_sides=4)
    pts_hi = [(-2.0, 30.8, 0.0), (5.4, 34.0, 0.0), (12.2, 28.6, 0.0), (14.4, 19.4, 0.0)]
    sc.add_spline_tube(pts_hi, [4.4, 5.6, 4.0, 1.05], [1.9, 1.8, 1.4, 0.62], M1, 6, relief=RELIEF_CHITIN, n_rings=20, n_sides=10)
    ehi = [(0.6, 28.6, 0.6), (6.5, 30.6, 0.6), (11.4, 26.2, 0.6), (13.6, 19.6, 0.6)]
    sc.add_spline_tube(ehi, [1.95, 2.25, 1.75, 0.8], [1.15, 1.15, 0.92, 0.5], M3, 7, n_rings=14, n_sides=8)
    pts_lo = [(-2.6, 22.8, 0.0), (3.8, 21.4, 0.0), (8.6, 16.0, 0.0), (9.8, 10.2, 0.0)]
    sc.add_spline_tube(pts_lo, [3.0, 3.6, 2.6, 0.95], [1.5, 1.45, 1.15, 0.55], M2, 8, n_rings=16, n_sides=8)
    elo = [(0.2, 20.4, 0.6), (5.0, 19.0, 0.6), (8.8, 14.6, 0.6)]
    sc.add_spline_tube(elo, [1.45, 1.55, 0.9], [0.95, 0.95, 0.55], M3, 9, n_rings=10, n_sides=6)


# --- 17. CHRONOMANCER SCULPTORS (ALL 2 BESPOKE FLOATING CELESTIAL ORBS!) ---
# (ONLY Part A uses floating celestial orb weapons!)

def _build_bloodmoon_eclipse_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bloodmoon Eclipse Astrolabe Orb: eclipsing obsidian-crimson moon, rose-gold gimbals & cathedral spires."""
    sc.add_faceted_gem((0.0, 14.6, 0.0), (5.2, 5.2, 5.2), M3, 1, n_sides=8)
    # Dark eclipsing crescent shadow disc offset slightly across the blazing crimson orb
    sc.sculpt_ellipsoid((-1.2, 14.8, 2.6), (3.4, 3.6, 2.2), M4, 2)
    sc.add_ring_torus((0.0, 14.6, 0.0), 8.6, 1.55, M2, 3, rot_mat=rot_x(54.0) @ rot_y(16.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 14.6, 0.0), 10.6, 1.25, M1, 4, rot_mat=rot_x(-30.0) @ rot_y(-22.0), n_seg=22, n_sides=6)
    for ci in range(4):
        ca = ci * math.tau / 4.0 + 0.30
        sc.add_crystal_prism((math.cos(ca) * 9.8, 14.6 + math.sin(ca) * 8.4, 0.0), (math.cos(ca), math.sin(ca), 0.0), 4.0, 1.45, M3 if ci % 2 == 0 else M2, 5 + ci, n_sides=4)


def _build_gothic_clocktower_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Clocktower Pendulum Orb: ornate 12-tooth clockface ring, golden clock hands, spire & swinging pendulum."""
    sc.add_ring_torus((0.0, 16.4, 0.0), 8.8, 1.75, M2, 1, n_seg=24, n_sides=8, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 16.4, 0.0), 6.2, 1.1, M1, 2, rot_mat=rot_x(26.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.0, 16.4, 0.0), (4.6, 4.6, 4.2), M3, 3, n_sides=8)
    # 8 radial clockface hour teeth around outer ring
    for ti in range(8):
        ta = ti * math.tau / 8.0
        sc.sculpt_capsule((math.cos(ta) * 8.8, 16.4 + math.sin(ta) * 8.8, 0.0), (math.cos(ta) * 11.2, 16.4 + math.sin(ta) * 11.2, 0.0), 1.25, 0.95, M2 if ti % 2 == 0 else M1, 4)
    # Ornate Gothic clock hands pointing to midnight-bloodmoon hour
    sc.sculpt_capsule((0.0, 16.4, 3.2), (0.0, 23.4, 3.2), 1.05, 0.75, M2, 5)
    sc.sculpt_capsule((0.0, 16.4, 3.2), (4.8, 19.6, 3.2), 1.0, 0.7, M2, 5)
    # Cathedral spire finial above + hanging crescent brass pendulum below
    sc.add_crystal_prism((0.0, 25.0, 0.0), (0.0, 1.0, 0.0), 5.2, 2.0, M3, 6, n_sides=4)
    sc.sculpt_capsule((0.0, 7.8, 0.0), (0.0, 3.6, 0.0), 1.25, 1.0, M4, 7)
    sc.sculpt_ellipsoid((0.0, 3.4, 0.0), (3.8, 2.4, 2.2), M3, 8)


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
        # 1. ENGINEER TURRETS (7) — Gothic Blood-Iron Sentries (dmg 86..112)
        # ======================================================================
        {
            "id": "turret_blood_iron_organ_sentry",
            "name": "Pháo Đài Ống Đàn Huyết Thiết",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 86,
            "range": 30.0,
            "proj_speed": 40.0,
            "knockback": 7.0,
            "cooldown": 0.46,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "86 Sát thương Tháp Pháo (18 Pháp Lực) — Năm ống đàn nhà thờ bằng huyết thiết cộng hưởng dây cót tự động nã đạn hồng ngọc xuyên đội hình địch xa 30m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "crimson_metal", 2: "rose_gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-24.0, tilt=4.0, pitch=14.0,
                build_fn=_build_blood_iron_organ_turret,
            ),
        },
        {
            "id": "turret_silver_stake_repeater",
            "name": "Tháp Liên Thanh Cọc Bạc Diệt Ma",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 90,
            "range": 31.0,
            "proj_speed": 43.0,
            "knockback": 7.4,
            "cooldown": 0.45,
            "mana_cost": 19,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "90 Sát thương Tháp Pháo (19 Pháp Lực) — Hộp tiếp đạn tròn gắn song ray phóng liên thanh cọc bạc ánh trăng xuyên giáp lũ sinh vật bóng đêm tầm 31m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "dark_steel", 2: "silver", 3: "cyan_core", 4: "mahogany"},
                {},
                yaw=22.0, tilt=5.0, pitch=15.0,
                build_fn=_build_silver_stake_turret,
            ),
        },
        {
            "id": "turret_gargoyle_mortar_bastion",
            "name": "Pháo Cối Tượng Quỷ Hắc Diện Thạch",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 95,
            "range": 32.0,
            "proj_speed": 36.0,
            "knockback": 10.0,
            "cooldown": 0.44,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "95 Sát thương Tháp Pháo (20 Pháp Lực) — Tượng quỷ đá cánh dơi đặt trên tường thành nã cầu lửa huyết thiết nổ tung đám đông kẻ thù xa 32m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "abyssal_slate", 2: "bronze", 3: "flame_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=-4.0, pitch=16.0,
                build_fn=_build_gargoyle_mortar_turret,
            ),
        },
        {
            "id": "turret_crimson_prism_tower",
            "name": "Tháp Quang Kính Màu Đêm Đỏ",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 99,
            "range": 33.0,
            "proj_speed": 45.0,
            "knockback": 7.8,
            "cooldown": 0.43,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "heavy",
            "desc": "99 Sát thương Tháp Pháo (21 Pháp Lực) — Khung cửa sổ hoa hồng chạm vàng hồng hội tụ ánh trăng máu qua lăng kính bắn tia xuyên phá tầm 33m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "silver"},
                {},
                yaw=18.0, tilt=-6.0, pitch=15.0,
                build_fn=_build_crimson_prism_tower,
            ),
        },
        {
            "id": "turret_belfry_tesla_pylon",
            "name": "Trụ Sấm Gác Chuông Thánh Đường",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 103,
            "range": 34.0,
            "proj_speed": 46.0,
            "knockback": 8.4,
            "cooldown": 0.42,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "103 Sát thương Tháp Pháo (22 Pháp Lực) — Gác chuông bốn trụ đá treo đại hồng chung dẫn sét tím từ đỉnh tháp giáng xuống mọi mục tiêu xa 34m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "obsidian", 2: "brass", 3: "void_core", 4: "stone_grey"},
                {},
                yaw=-26.0, tilt=6.0, pitch=14.0,
                build_fn=_build_belfry_tesla_turret,
            ),
        },
        {
            "id": "turret_vampire_fang_flak",
            "name": "Pháo Phòng Không Nanh Dơi Huyết Ngọc",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 108,
            "range": 34.5,
            "proj_speed": 48.0,
            "knockback": 9.0,
            "cooldown": 0.41,
            "mana_cost": 23,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "108 Sát thương Tháp Pháo (23 Pháp Lực) — Đôi khiên nanh bạc ôm bốn nòng phòng không xả mưa đạn hồng ngọc băm nát kẻ địch trên không lẫn mặt đất.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "blood_ruby", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
                {},
                yaw=20.0, tilt=7.0, pitch=16.0,
                build_fn=_build_vampire_fang_flak_turret,
            ),
        },
        {
            "id": "turret_nosferatu_bloodmoon_cannon",
            "name": "Đại Pháo Công Thành Huyết Nguyệt Nosferatu",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 112,
            "range": 36.0,
            "proj_speed": 50.0,
            "knockback": 9.8,
            "cooldown": 0.40,
            "mana_cost": 24,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "112 Sát thương Tháp Pháo (24 Pháp Lực) — Đôi cánh dơi vàng hồng nâng vầng huyết nguyệt nạp năng lượng cho trọng pháo công thành hủy diệt tầm 36m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "crimson_metal", 2: "gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-28.0, tilt=-5.0, pitch=17.0,
                build_fn=_build_nosferatu_siege_turret,
            ),
        },

        # ======================================================================
        # 2. ENGINEER DRONES (6) — Gothic Clockwork Drones (dmg 82..106)
        # ======================================================================
        {
            "id": "drone_clockwork_vampire_bat",
            "name": "Phi Cơ Dơi Máy Dây Cót Đêm Đỏ",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 82,
            "range": 29.0,
            "proj_speed": 40.0,
            "knockback": 6.2,
            "cooldown": 0.40,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "82 Sát thương Phi Cơ Hộ Vệ (18 Pháp Lực) — Dơi cơ khí cánh huyết thiết gắn cánh quạt đỉnh và cặp súng tiểu liên dưới cánh tự động săn mồi tầm 29m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "crimson_metal", 2: "rose_gold", 3: "crimson_core", 4: "dark_steel"},
                {},
                yaw=-22.0, tilt=6.0, pitch=14.0,
                build_fn=_build_clockwork_vampire_bat_drone,
            ),
        },
        {
            "id": "drone_silver_cross_hunter",
            "name": "Phi Cơ Thợ Săn Thập Tự Bạc",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 87,
            "range": 30.0,
            "proj_speed": 42.0,
            "knockback": 6.6,
            "cooldown": 0.39,
            "mana_cost": 19,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "87 Sát thương Phi Cơ Hộ Vệ (19 Pháp Lực) — Khung thập tự bạc gắn vòng con quay và đôi ống phóng mũi bạc ánh trăng thanh tẩy kẻ thù tầm 30m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "silver", 2: "rose_gold", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=20.0, tilt=-8.0, pitch=15.0,
                build_fn=_build_silver_cross_hunter_drone,
            ),
        },
        {
            "id": "drone_gothic_lantern_recon",
            "name": "Phi Cơ Đèn Lồng Trinh Sát Thánh Đường",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 91,
            "range": 31.0,
            "proj_speed": 43.0,
            "knockback": 7.0,
            "cooldown": 0.38,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "91 Sát thương Phi Cơ Hộ Vệ (20 Pháp Lực) — Lồng đèn sắt rèn sáu cạnh treo lăng kính nến vàng bay tuần tra soi sáng đêm đen và bắn tia dẫn đường xa 31m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "iron", 2: "brass", 3: "gold_core", 4: "obsidian"},
                {},
                yaw=-16.0, tilt=12.0, pitch=16.0,
                build_fn=_build_gothic_lantern_recon_drone,
            ),
        },
        {
            "id": "drone_gargoyle_stone_imp",
            "name": "Phi Cơ Tiểu Quỷ Đá Gargoyle",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 96,
            "range": 32.0,
            "proj_speed": 45.0,
            "knockback": 7.4,
            "cooldown": 0.37,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "96 Sát thương Phi Cơ Hộ Vệ (21 Pháp Lực) — Tiểu quỷ hắc diện thạch có sừng và cánh đá bay lượn quanh chủ nhân phóng luồng tia thạch anh tím tầm 32m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "abyssal_slate", 2: "silver", 3: "void_core", 4: "obsidian"},
                {},
                yaw=26.0, tilt=-12.0, pitch=15.0,
                build_fn=_build_gargoyle_imp_drone,
            ),
        },
        {
            "id": "drone_crimson_rose_swarmer",
            "name": "Phi Cơ Cánh Hoa Hồng Lưỡi Dao",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 101,
            "range": 33.0,
            "proj_speed": 47.0,
            "knockback": 7.8,
            "cooldown": 0.36,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "heavy",
            "desc": "101 Sát thương Phi Cơ Hộ Vệ (22 Pháp Lực) — Sáu cánh hoa hồng sắc lẹm bằng vàng hồng xoay tít như cưa đĩa liên tục tung tia quang kính tầm 33m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "bard_magenta", 2: "rose_gold", 3: "magenta_core", 4: "royal_velvet"},
                {},
                yaw=-28.0, tilt=14.0, pitch=16.0,
                build_fn=_build_crimson_rose_swarmer_drone,
            ),
        },
        {
            "id": "drone_bloodmoon_nosferatu_eye",
            "name": "Phi Cơ Thiên Nhãn Trăng Máu Nosferatu",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 106,
            "range": 35.0,
            "proj_speed": 49.0,
            "knockback": 8.4,
            "cooldown": 0.35,
            "mana_cost": 24,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "106 Sát thương Phi Cơ Hộ Vệ (24 Pháp Lực) — Con mắt nhật thực trăng máu viền vòm nhọn Gothic tự động khóa điểm yếu trùm và phóng chùm tia đỏ thẫm xa 35m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "crimson_metal", 2: "rose_gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=14.0, tilt=-16.0, pitch=17.0,
                build_fn=_build_bloodmoon_eye_drone,
            ),
        },

        # ======================================================================
        # 3. ENGINEER RAILGUNS (7) — 274.5..398.0 DPS (Cap <= 405)
        # ======================================================================
        {
            "id": "railgun_blood_iron_harquebus",
            "name": "Súng Hỏa Mai Huyết Thiết Cổ Điển",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 74,
            "range": 30.0,
            "beam_range": 30.0,
            "proj_speed": 45.0,
            "knockback": 9.0,
            "cooldown": 0.51,
            "mana_cost": 16,
            "crit_bonus": 0.18,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "74 Sát thương Quang Điện (16 Pháp Lực · +18% Chí mạng) — Báng gỗ gụ nối nòng loa đồng thau bắn luồng đạn huyết thiết rực lửa xuyên hàng địch xa 30m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "mahogany"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_blood_iron_harquebus,
            ),
        },
        {
            "id": "railgun_silver_stake_driver",
            "name": "Súng Bắn Cọc Bạc Điện Từ",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 79,
            "range": 31.0,
            "beam_range": 31.0,
            "proj_speed": 47.0,
            "knockback": 9.6,
            "cooldown": 0.50,
            "mana_cost": 17,
            "crit_bonus": 0.20,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "79 Sát thương Quang Điện (17 Pháp Lực · +20% Chí mạng) — Ổ đạn tròn nạp liên tiếp mũi cọc bạc tinh luyện phóng siêu thanh đâm xuyên giáp dày xa 31m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "dark_steel", 2: "silver", 3: "cyan_core", 4: "mahogany"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_silver_stake_driver,
            ),
        },
        {
            "id": "railgun_organ_pipe_accelerator",
            "name": "Súng Gia Tốc Ống Đàn Thánh Đường",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 84,
            "range": 32.0,
            "beam_range": 32.0,
            "proj_speed": 49.0,
            "knockback": 10.2,
            "cooldown": 0.50,
            "mana_cost": 18,
            "crit_bonus": 0.22,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "84 Sát thương Quang Điện (18 Pháp Lực · +22% Chí mạng) — Ba nòng ống đàn đồng vàng cộng hưởng âm vang thánh đường đẩy tia xung kích xuyên thẳng 32m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "blood_ruby", 2: "gold", 3: "gold_core", 4: "obsidian"},
                {},
                yaw=-14.0, tilt=-46.0, pitch=15.0,
                build_fn=_build_organ_pipe_railgun,
            ),
        },
        {
            "id": "railgun_stained_glass_sniper",
            "name": "Súng Bắn Tỉa Kính Màu Huyết Hồng",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 90,
            "range": 34.0,
            "beam_range": 34.0,
            "proj_speed": 52.0,
            "knockback": 11.0,
            "cooldown": 0.50,
            "mana_cost": 19,
            "crit_bonus": 0.24,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "raised",
            "desc": "90 Sát thương Quang Điện (19 Pháp Lực · +24% Chí mạng) — Kính ngắm màu huyết hồng nhìn thấu màn đêm và bắn tỉa chuẩn xác điểm yếu kẻ địch xa 34m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "rose_gold", 2: "royal_velvet", 3: "magenta_core", 4: "obsidian"},
                {"coils": 4, "length": 28.2, "gun_style": "sniper", "relief": RELIEF_BROCADE},
                yaw=24.0, tilt=-34.0, pitch=16.0,
            ),
        },
        {
            "id": "railgun_gargoyle_basalt_gauss",
            "name": "Pháo Điện Từ Quỷ Đá Hắc Diện Thạch",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 95,
            "range": 35.0,
            "beam_range": 35.0,
            "proj_speed": 54.0,
            "knockback": 11.6,
            "cooldown": 0.50,
            "mana_cost": 20,
            "crit_bonus": 0.26,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "95 Sát thương Quang Điện (20 Pháp Lực · +26% Chí mạng) — Thân súng ốp phiến đá quỷ Gargoyle gia tốc tia năng lượng tím cắt ngọt lớp giáp kiên cố xa 35m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "obsidian", 2: "silver", 3: "void_core", 4: "abyssal_slate"},
                {"coils": 4, "length": 27.2, "gun_style": "gauss", "relief": RELIEF_VORONOI_BASALT},
                yaw=-28.0, tilt=-38.0, pitch=15.0,
            ),
        },
        {
            "id": "railgun_rosegold_vampire_lance",
            "name": "Thương Pháo Vàng Hồng Săn Ma Đêm",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 100,
            "range": 36.0,
            "beam_range": 36.0,
            "proj_speed": 57.0,
            "knockback": 12.4,
            "cooldown": 0.50,
            "mana_cost": 22,
            "crit_bonus": 0.28,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "raised",
            "desc": "100 Sát thương Quang Điện (22 Pháp Lực · +28% Chí mạng) — Cặp cánh chạm vàng hồng hội tụ lõi hoa hồng kính màu phóng mũi thương quang học xa 36m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "rose_gold", 3: "magenta_core", 4: "royal_velvet"},
                {},
                yaw=12.0, tilt=-48.0, pitch=17.0,
                build_fn=_build_rosegold_vampire_railgun,
            ),
        },
        {
            "id": "railgun_nosferatu_bloodmoon_cannon",
            "name": "Đại Pháo Điện Từ Huyết Nguyệt Nosferatu",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 105,
            "range": 38.0,
            "beam_range": 38.0,
            "proj_speed": 61.0,
            "knockback": 13.4,
            "cooldown": 0.50,
            "mana_cost": 24,
            "crit_bonus": 0.31,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "105 Sát thương Quang Điện (24 Pháp Lực · +31% Chí mạng) — Đỉnh cao công nghệ huyết thiết với đôi cánh dơi vàng hồng phóng chùm tia trăng máu xuyên suốt 38m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "crimson_metal", 2: "gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_nosferatu_rail_cannon,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA / BLOOD-ARC COILS (6) — 272.2..392.9 DPS (Cap <= 405)
        # ======================================================================
        {
            "id": "tesla_crimson_organ_arc",
            "name": "Súng Hồ Quang Ống Đàn Đỏ Thẫm",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 63,
            "range": 28.0,
            "proj_speed": 36.0,
            "knockback": 6.6,
            "cooldown": 0.36,
            "mana_cost": 15,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Hồ Quang (15 Pháp Lực · 2 Tia) — Ba ống đàn huyết thiết nạp điện hồng ngọc phóng đôi luồng sét đỏ rực ziczac xuyên địch tầm 28m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "crimson_metal", 2: "brass", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_crimson_organ_tesla,
            ),
        },
        {
            "id": "tesla_silver_cross_inductor",
            "name": "Máy Phóng Sét Thập Tự Bạc",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 53,
            "range": 29.0,
            "proj_speed": 37.0,
            "knockback": 7.0,
            "cooldown": 0.36,
            "mana_cost": 16,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "53 Sát thương Hồ Quang (16 Pháp Lực · 3 Tia) — Thanh thập tự bạc gắn cuộn biến thế xả ba tia sét ánh trăng xé toạc lớp hộ giáp bóng đêm tầm 29m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "dark_steel", 2: "silver", 3: "cyan_core", 4: "mahogany"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_silver_cross_tesla,
            ),
        },
        {
            "id": "tesla_blood_ruby_capacitor",
            "name": "Cuộn Cao Thế Hồng Ngọc Ma Cà Rồng",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 58,
            "range": 30.0,
            "proj_speed": 38.0,
            "knockback": 7.4,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "58 Sát thương Hồ Quang (17 Pháp Lực · 3 Tia) — Ba vòng cảm ứng vàng hồng bọc tụ hồng ngọc phóng ba luồng sét huyết quang đốt cháy kẻ địch tầm 30m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "blood_ruby", 2: "rose_gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_blood_ruby_leyden_tesla,
            ),
        },
        {
            "id": "tesla_gothic_belfry_coil",
            "name": "Pháo Song Trụ Chuông Điện Gothic",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 57,
            "range": 31.0,
            "proj_speed": 40.0,
            "knockback": 7.8,
            "cooldown": 0.36,
            "mana_cost": 19,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "57 Sát thương Hồ Quang (19 Pháp Lực · 4 Tia) — Cặp chuông đồng thau rung cộng hưởng cao thế giật tung bốn luồng sét vàng rực xuyên suốt đội hình trùm!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "royal_velvet", 2: "gold", 3: "gold_core", 4: "bronze"},
                {},
                yaw=22.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_gothic_belfry_tesla,
            ),
        },
        {
            "id": "tesla_vampire_fang_storm",
            "name": "Máy Tạo Bão Huyết Lôi Nanh Dơi",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 61,
            "range": 32.0,
            "proj_speed": 42.0,
            "knockback": 8.2,
            "cooldown": 0.36,
            "mana_cost": 20,
            "proj_count": 4,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "61 Sát thương Hồ Quang (20 Pháp Lực · 4 Tia) — Bốn vòng cao thế bạc ôm lõi thạch anh tím tạo lưới bốn tia bão sét giật lan khắp chiến trường đêm đỏ.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "void_purple", 2: "silver", 3: "void_core", 4: "obsidian"},
                {},
                yaw=-14.0, tilt=-44.0, pitch=16.0,
                build_fn=_build_vampire_fang_storm_tesla,
            ),
        },
        {
            "id": "tesla_nosferatu_eclipse_dish",
            "name": "Chảo Lôi Đình Nhật Thực Nosferatu",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 59,
            "range": 34.0,
            "proj_speed": 45.0,
            "knockback": 9.0,
            "cooldown": 0.42,
            "mana_cost": 22,
            "proj_count": 5,
            "spread_deg": 18.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "59 Sát thương Hồ Quang (22 Pháp Lực · 5 Tia) — Chảo gương hoa hồng vàng ròng hội tụ thiên lôi trăng máu xả năm tia sét hồng ngọc chấn động chiến trường!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "rose_gold", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_nosferatu_eclipse_tesla,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — ALL 6 DISTINCT SILHOUETTES (275.0..396.3 DPS)
        # ======================================================================
        {
            "id": "wrench_blood_iron_caliper",
            "name": "Cờ Lê Ngàm Huyết Thiết Thợ Rèn",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 4.2,
            "knockback": 9.2,
            "cooldown": 0.32,
            "mana_cost": 5,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "88 Sát thương Kỹ Sư (5 Pháp Lực) — Ngàm kẹp huyết thiết đinh tán đánh bật kẻ địch và kích hoạt ép xung toàn bộ Tháp Pháo tăng tốc bắn vượt ngưỡng.",
            "sculpt": _sculpt(
                "wrench",
                {1: "crimson_metal", 2: "rose_gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_blood_iron_caliper_wrench,
            ),
        },
        {
            "id": "wrench_clockwork_rose_wheel",
            "name": "Cờ Lê Vô-Lăng Hoa Hồng Dây Cót",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 93,
            "range": 4.3,
            "knockback": 9.8,
            "cooldown": 0.31,
            "mana_cost": 6,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "tool",
            "desc": "93 Sát thương Kỹ Sư (6 Pháp Lực) — Tay quay hình cửa sổ hoa hồng sáu nan chỉnh áp suất ống đàn và đẩy công suất hỏa lực Tháp Pháo lên cực đại.",
            "sculpt": _sculpt(
                "wrench",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "bronze"},
                {},
                yaw=20.0, tilt=34.0, pitch=15.0,
                build_fn=_build_clockwork_rose_wheel_wrench,
            ),
        },
        {
            "id": "wrench_gargoyle_jaw_ratchet",
            "name": "Cờ Lê Bánh Cóc Hàm Quỷ Gargoyle",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 98,
            "range": 4.5,
            "knockback": 10.4,
            "cooldown": 0.30,
            "mana_cost": 7,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "98 Sát thương Kỹ Sư (7 Pháp Lực) — Đôi sừng quỷ hắc diện thạch kẹp lăng kính tím đập vỡ giáp địch và truyền xung lực gia tốc cho Tháp Pháo xung quanh.",
            "sculpt": _sculpt(
                "wrench",
                {1: "obsidian", 2: "silver", 3: "void_core", 4: "abyssal_slate"},
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_gargoyle_jaw_wrench,
            ),
        },
        {
            "id": "wrench_cathedral_key_spanner",
            "name": "Cờ Lê Chìa Khóa Đại Thánh Đường",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 102,
            "range": 4.6,
            "knockback": 11.0,
            "cooldown": 0.29,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "102 Sát thương Kỹ Sư (8 Pháp Lực) — Chìa khóa bạc hình cỏ bốn lá đại thánh đường giáng đòn chấn động và mở khóa chế độ bắn quá tải cho trận địa pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "dark_steel", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=22.0, tilt=-34.0, pitch=15.0,
                build_fn=_build_cathedral_key_wrench,
            ),
        },
        {
            "id": "wrench_rosegold_twin_socket",
            "name": "Cờ Lê Hai Đầu Chạm Vàng Hồng",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 105,
            "range": 4.8,
            "knockback": 11.6,
            "cooldown": 0.28,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "105 Sát thương Kỹ Sư (8 Pháp Lực) — Khóa hai đầu chạm hoa văn vàng hồng vung chớp nhoáng, đồng bộ nhịp dây cót cho mọi khí tài phòng thủ.",
            "sculpt": _sculpt(
                "wrench",
                {1: "rose_gold", 2: "paladin_ivory", 3: "gold_core", 4: "mahogany"},
                {"jaw_span": 7.4, "length": 30.0, "double_end": True, "relief": RELIEF_BROCADE},
                yaw=-12.0, tilt=-46.0, pitch=17.0,
            ),
        },
        {
            "id": "wrench_nosferatu_organ_tuner",
            "name": "Cờ Lê Chỉnh Ống Đàn Bá Tước Nosferatu",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 107,
            "range": 5.0,
            "knockback": 12.4,
            "cooldown": 0.27,
            "mana_cost": 9,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "107 Sát thương Kỹ Sư (9 Pháp Lực) — Âm thoa chỉnh đàn ống huyết thiết ôm tinh thể trăng máu đập choáng trùm và khuếch đại toàn bộ Tháp Pháo!",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "crimson_metal", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=26.0, tilt=-28.0, pitch=16.0,
                build_fn=_build_nosferatu_organ_tuner_wrench,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — 275.0..398.0 DPS (Cap <= 405)
        # ======================================================================
        {
            "id": "mine_blood_chalice_charge",
            "name": "Mìn Chén Huyết Áp Suất Cao",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 80,
            "range": 22.0,
            "proj_speed": 21.5,
            "knockback": 9.8,
            "cooldown": 0.48,
            "mana_cost": 14,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "80 Sát thương Mìn Nổ (14 Pháp Lực · 2 Quả) — Đôi chén huyết thiết khóa áp suất kích nổ khi địch tiến gần, giải phóng sóng xung kích hồng ngọc rực cháy.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "crimson_metal", 2: "brass", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=24.0, tilt=-8.0, pitch=13.0,
                build_fn=_build_blood_chalice_mine,
            ),
        },
        {
            "id": "mine_silver_stake_caltrop",
            "name": "Mìn Bẫy Đinh Chông Cọc Bạc",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 85,
            "range": 22.5,
            "proj_speed": 22.5,
            "knockback": 10.4,
            "cooldown": 0.46,
            "mana_cost": 15,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "85 Sát thương Mìn Nổ (15 Pháp Lực · 2 Quả) — Cặp quả mìn gắn sáu mũi cọc bạc tinh luyện bung tỏa mảnh bạc ánh trăng xuyên nát đội hình địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "dark_steel", 2: "silver", 3: "cyan_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=4.0, pitch=15.0,
                build_fn=_build_silver_stake_caltrop_mine,
            ),
        },
        {
            "id": "mine_crimson_rose_cluster",
            "name": "Mìn Chùm Hoa Hồng Kính Đỏ",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 84,
            "range": 23.5,
            "proj_speed": 23.0,
            "knockback": 11.0,
            "cooldown": 0.50,
            "mana_cost": 16,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "heavy",
            "desc": "84 Sát thương Mìn Nổ (16 Pháp Lực · 3 Quả) — Bộ ba quả mìn vàng hồng nhồi mảnh kính màu đỏ thẫm nổ dây chuyền quét sạch bầy quái vây quanh.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "rose_gold", 2: "crimson_metal", 3: "magenta_core", 4: "obsidian"},
                {},
                yaw=18.0, tilt=10.0, pitch=18.0,
                build_fn=_build_crimson_rose_cluster_mine,
            ),
        },
        {
            "id": "mine_stained_glass_prism_pod",
            "name": "Mìn Lăng Kính Nhà Thờ Đêm Đỏ",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 90,
            "range": 24.0,
            "proj_speed": 23.5,
            "knockback": 11.6,
            "cooldown": 0.50,
            "mana_cost": 18,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "90 Sát thương Mìn Nổ (18 Pháp Lực · 3 Quả) — Chùm ba khối lăng kính thánh đường treo giữa vòng vòm vàng hồng kích nổ tia sáng thiêu rụi kẻ thù.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "royal_velvet", 2: "gold", 3: "gold_core", 4: "paladin_ivory"},
                {},
                yaw=-28.0, tilt=10.0, pitch=18.0,
                build_fn=_build_stained_glass_prism_mine,
            ),
        },
        {
            "id": "mine_gargoyle_basalt_orb",
            "name": "Mìn Cầu Đá Quỷ Gargoyle",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 96,
            "range": 25.0,
            "proj_speed": 24.0,
            "knockback": 12.2,
            "cooldown": 0.50,
            "mana_cost": 19,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "96 Sát thương Mìn Nổ (19 Pháp Lực · 3 Quả) — Ba quả cầu tám ngạnh chạm hắc diện thạch tích tụ năng lượng tím phá tan hàng giáp kiên cố nhất.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "obsidian", 2: "silver", 3: "void_core", 4: "abyssal_slate"},
                {},
                yaw=-16.0, tilt=-10.0, pitch=16.0,
                build_fn=_build_gargoyle_basalt_orb_mine,
            ),
        },
        {
            "id": "mine_nosferatu_coffin_bomb",
            "name": "Mìn Quan Tài Huyết Ngọc Nosferatu",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 100,
            "range": 26.0,
            "proj_speed": 25.0,
            "knockback": 13.2,
            "cooldown": 0.49,
            "mana_cost": 21,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "100 Sát thương Mìn Nổ (21 Pháp Lực · 3 Quả) — Bộ ba tiểu quan tài sắt khóa thập tự vàng hồng kích nổ lõi huyết ngọc nghiền nát đội hình trùm!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "crimson_metal", 2: "rose_gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=26.0, tilt=-6.0, pitch=18.0,
                build_fn=_build_nosferatu_coffin_mine,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & PICKAXES (4) — power 285, 298, 312, 325 | 240..280 DPS (< Melee min 305!)
        # ======================================================================
        {
            "id": "drill_blood_iron_spire_auger",
            "name": "Mũi Khoan Xoắn Tháp Huyết Thiết",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 285,
            "mine_dps": 585.0,
            "damage": 48,
            "range": 4.1,
            "knockback": 7.2,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "Sức đào 285 (Tốc phá đá 585 mỗi giây) — Mũi khoan năm rãnh rèn từ huyết thiết chạy động cơ dây cót xuyên ngọt tầng đá bazan và quặng cổ đại.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "obsidian"},
                {"flutes": 5, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "pickaxe_silver_fang_breaker",
            "name": "Cúp Đập Quặng Nanh Bạc Gothic",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 298,
            "mine_dps": 625.0,
            "damage": 51,
            "range": 4.2,
            "knockback": 7.8,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "Sức đào 298 (Tốc phá đá 625 mỗi giây) — Đôi lưỡi cúp hình nanh bạc tinh luyện khảm mạch ánh trăng bổ vỡ mạch quặng huyết tinh và đá hắc diện.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "silver", 2: "rose_gold", 3: "cyan_core", 4: "mahogany"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0,
                build_fn=_build_silver_fang_pickaxe,
            ),
        },
        {
            "id": "drill_gargoyle_twin_crusher",
            "name": "Máy Khoan Đôi Quỷ Đá Hắc Diện Thạch",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 312,
            "mine_dps": 670.0,
            "damage": 54,
            "range": 4.4,
            "knockback": 8.2,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "Sức đào 312 (Tốc phá đá 670 mỗi giây) — Cặp mũi khoan sừng quỷ xoay ngược chiều gắn thân hắc diện thạch nghiền vụn mọi khối khoáng chất rắn chắc!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "obsidian", 2: "silver", 3: "void_core", 4: "abyssal_slate"},
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_gargoyle_twin_drill,
            ),
        },
        {
            "id": "drill_bloodmoon_prism_cutter",
            "name": "Mũi Cắt Lăng Kính Trăng Máu",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 325,
            "mine_dps": 720.0,
            "damage": 56,
            "range": 4.6,
            "knockback": 8.6,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "tool",
            "desc": "Sức đào 325 (Tốc phá đá 720 mỗi giây) — Ba vòng vàng hồng hội tụ mũi lăng kính trăng máu cắt xuyên mọi vách đá pháo đài cổ xưa nhất trong chớp mắt!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "rose_gold", 3: "magenta_core", 4: "royal_velvet"},
                {},
                yaw=24.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_bloodmoon_prism_drill,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE (4) — Gothic Blood-Iron Blades (316.1..394.4 DPS >= 305!)
        # ======================================================================
        {
            "id": "sword_silver_stake_rapier",
            "name": "Kiếm Liễu Cọc Bạc Thợ Săn Đêm",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 57,
            "range": 4.2,
            "proj_speed": 35.0,
            "knockback": 9.0,
            "cooldown": 0.31,
            "proj_count": 1,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "57 Sát thương Cận Chiến — Chuôi giỏ vàng hồng bảo vệ đôi tay cùng lưỡi kiếm bạc sắc mảnh đâm chớp nhoáng, phóng tia ánh trăng ziczac xuyên tim kẻ địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "silver", 2: "rose_gold", 3: "cyan_core", 4: "royal_velvet"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=13.0, icon_fill=27.0,
                build_fn=_build_silver_stake_rapier,
            ),
        },
        {
            "id": "sword_blood_iron_claymore",
            "name": "Trọng Kiếm Huyết Thiết Thánh Đường",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 52,
            "range": 4.5,
            "proj_speed": 32.0,
            "knockback": 11.4,
            "cooldown": 0.37,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "52 Sát thương Cận Chiến (2 Sóng Kiếm) — Bản trọng kiếm huyết thiết khảm ba viên hồng ngọc dọc sống lưỡi bổ xuống quét đôi làn sóng đỏ thẫm nghiền nát địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=16.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_blood_iron_claymore,
            ),
        },
        {
            "id": "sword_gargoyle_obsidian_greatsword",
            "name": "Đại Kiếm Quỷ Đá Hắc Diện Thạch",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 55,
            "range": 4.6,
            "proj_speed": 36.0,
            "knockback": 12.0,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "55 Sát thương Cận Chiến (2 Tia Kiếm) — Chắn tay cánh quỷ đá ôm lưỡi hắc diện thạch viền bạc xả cặp kiếm khí tím gia tốc chém thủng giáp dày!",
            "sculpt": _sculpt(
                "sword",
                {1: "obsidian", 2: "silver", 3: "void_core", 4: "abyssal_slate"},
                {},
                yaw=-12.0, tilt=-46.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_gargoyle_obsidian_greatsword,
            ),
        },
        {
            "id": "sword_nosferatu_crimson_edge",
            "name": "Thần Kiếm Cánh Dơi Bá Tước Nosferatu",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 58,
            "range": 4.8,
            "proj_speed": 37.0,
            "knockback": 12.8,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "58 Sát thương Cận Chiến (2 Sóng Huyết Nguyệt) — Đại kiếm bạch kim và hồng ngọc viền cánh dơi vàng hồng phóng đôi sóng trăng máu chẻ đôi giáp trùm!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "rose_gold", 3: "crimson_core", 4: "blood_ruby"},
                {},
                yaw=24.0, tilt=-30.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_nosferatu_crimson_greatsword,
            ),
        },

        # ======================================================================
        # 9. RANGER (4) — Silver-Stake Crossbows, Crimson Longbow & Hunter Rifle (281.3..393.8 DPS)
        # ======================================================================
        {
            "id": "crossbow_silver_stake_hunter",
            "name": "Nỏ Cọc Bạc Thợ Săn Ma Cà Rồng",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 58,
            "range": 28.0,
            "proj_speed": 38.0,
            "knockback": 6.8,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.18,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "58 Sát thương Xạ Thủ (2 Tiễn · +18% Chí mạng) — Cánh nỏ thép bạc nạp đôi mũi cọc bạc tinh luyện bắn thẳng xuyên thủng mục tiêu trong màn đêm tầm 28m.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "silver", 2: "mahogany", 3: "cyan_core", 4: "dark_steel"},
                {"span": 13.0, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-38.0, pitch=13.0,
            ),
        },
        {
            "id": "bow_crimson_rose_longbow",
            "name": "Trường Cung Hoa Hồng Huyết Ngọc",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 61,
            "range": 29.5,
            "proj_speed": 41.0,
            "knockback": 7.4,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.21,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "raised",
            "desc": "61 Sát thương Xạ Thủ (2 Mũi Tên · +21% Chí mạng) — Thân trường cung uốn gai hoa hồng vàng hồng giương dây phóng cặp tên kính màu gia tốc cực mạnh.",
            "sculpt": _sculpt(
                "bow",
                {1: "crimson_metal", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0, icon_fill=27.0,
                build_fn=_build_crimson_rose_longbow,
            ),
        },
        {
            "id": "crossbow_belfry_twin_arbalest",
            "name": "Song Nỏ Liên Hoàn Gác Chuông Đêm",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 49,
            "range": 31.0,
            "proj_speed": 43.0,
            "knockback": 7.6,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.24,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "49 Sát thương Xạ Thủ (3 Tiễn · +24% Chí mạng) — Hai tầng cánh nỏ đồng vàng lên dây bằng bánh xe cót xả loạt ba mũi tiễn lượn sóng săn đuổi trùm tầm 31m.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "brass", 2: "gold", 3: "gold_core", 4: "mahogany"},
                {},
                yaw=-16.0, tilt=-44.0, pitch=15.0, icon_fill=26.6,
                build_fn=_build_belfry_twin_arbalest,
            ),
        },
        {
            "id": "rifle_vampire_hunter_carbine",
            "name": "Súng Săn Ma Cà Rồng Báng Gỗ Đỏ",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 54,
            "range": 34.0,
            "proj_speed": 48.0,
            "knockback": 8.2,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.28,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "54 Sát thương Xạ Thủ (3 Phát · +28% Chí mạng) — Súng săn báng gỗ gụ ốp cánh dơi bạc cùng ống ngắm hồng ngọc nã loạt ba viên đạn bạc xuyên giáp xa 34m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "silver", 2: "rose_gold", 3: "crimson_core", 4: "mahogany"},
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_vampire_hunter_rifle,
            ),
        },

        # ======================================================================
        # 10. MAGE (3) — Blood-Rose Tome & Gothic Lantern/Cathedral Staves (287.5..391.7 DPS)
        # ======================================================================
        {
            "id": "tome_blood_rose_grimoire",
            "name": "Ma Đạo Thư Hoa Hồng Huyết Ngọc",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 59,
            "range": 27.0,
            "proj_speed": 32.0,
            "knockback": 7.0,
            "cooldown": 0.32,
            "mana_cost": 16,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "heavy",
            "desc": "59 Sát thương Phép (16 Pháp Lực · 2 Cầu Truy Kích) — Cuốn ma đạo thư bọc nhung đêm khảm cửa sổ hoa hồng phóng đôi cầu kính màu săn đuổi mục tiêu.",
            "sculpt": _sculpt(
                "tome",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "parchment"},
                {},
                yaw=-20.0, tilt=6.0, pitch=14.0,
                build_fn=_build_blood_rose_grimoire,
            ),
        },
        {
            "id": "staff_gothic_lantern_censer",
            "name": "Trượng Đèn Lồng Thánh Đường Đêm Đỏ",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 54,
            "range": 29.0,
            "proj_speed": 35.0,
            "knockback": 7.4,
            "cooldown": 0.36,
            "mana_cost": 18,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "54 Sát thương Phép (18 Pháp Lực · 3 Tia) — Đầu gậy uốn móc treo lồng đèn sắt rèn cháy rực phóng ba tia lửa lư hương ziczac sắc lẹm tầm 29m.",
            "sculpt": _sculpt(
                "staff",
                {1: "iron", 2: "brass", 3: "flame_core", 4: "mahogany"},
                {},
                yaw=18.0, tilt=-32.0, pitch=14.0, icon_fill=26.8,
                build_fn=_build_gothic_lantern_staff,
            ),
        },
        {
            "id": "staff_bloodmoon_cathedral_spire",
            "name": "Quyền Trượng Tháp Kính Trăng Máu",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 60,
            "range": 31.0,
            "proj_speed": 38.0,
            "knockback": 8.2,
            "cooldown": 0.36,
            "mana_cost": 21,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "raised",
            "desc": "60 Sát thương Phép (21 Pháp Lực · 3 Tia) — Vòm thánh đường vàng hồng nâng khối huyết nguyệt xả ba luồng hào quang đỏ thẫm xé nát giáp trùm!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "rose_gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_bloodmoon_cathedral_staff,
            ),
        },

        # ======================================================================
        # 11. SUMMONER (3) — 2x Crimson Chain-Whips + 1x Bat-Swarm Staff (315.6..396.7 DPS)
        # ======================================================================
        {
            "id": "whip_crimson_barbed_chain",
            "name": "Roi Xích Gai Huyết Thiết",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 59,
            "range": 6.0,
            "proj_speed": 34.0,
            "knockback": 7.4,
            "cooldown": 0.32,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "59 Sát thương Triệu Hồi — Quất dây xích gai huyết thiết khắc Ấn Tập Trung tăng hai mươi phần trăm sát thương toàn bộ bầy triệu hồi trong năm giây.",
            "sculpt": _sculpt(
                "whip",
                {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
                {"relief": RELIEF_FLUTED_ARMOR},
                yaw=-24.0, tilt=-28.0, pitch=14.0, icon_fill=26.4,
            ),
        },
        {
            "id": "whip_nosferatu_thorn_scourge",
            "name": "Song Roi Xích Hồng Kính Nosferatu",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 69,
            "range": 6.4,
            "proj_speed": 37.0,
            "knockback": 8.2,
            "cooldown": 0.30,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "tool",
            "desc": "69 Sát thương Triệu Hồi — Chuôi chén vàng hồng tách đôi dây xích gai kính màu quất rộng 6.4m, dẫn dắt bầy dơi cùng Phi Cơ tập kích dồn dập!",
            "sculpt": _sculpt(
                "whip",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
                {},
                yaw=26.0, tilt=26.0, pitch=15.0, icon_fill=26.4,
                build_fn=_build_nosferatu_chain_whip,
            ),
        },
        {
            "id": "staff_vampire_bat_swarm",
            "name": "Gậy Triệu Hồi Bầy Dơi Huyết Ngọc",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 83,
            "range": 28.0,
            "proj_speed": 37.0,
            "knockback": 6.8,
            "cooldown": 0.21,
            "mana_cost": 18,
            "max_summons": 6,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "83 Sát thương Triệu Hồi (18 Pháp Lực · Tối đa 6 Sinh Vật) — Triệu hồi bầy dơi ma cà rồng cơ khí lao tới bám đuổi và xé nát kẻ thù trong màn đêm!",
            "sculpt": _sculpt(
                "staff",
                {1: "obsidian", 2: "rose_gold", 3: "void_core", 4: "royal_velvet"},
                {},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.0,
                build_fn=_build_vampire_bat_swarm_staff,
            ),
        },

        # ======================================================================
        # 12. ROGUE / ASSASSIN (3) — Silver-Fang Dagger, Rose Chakram & Bat Claws (296.3..396.4 DPS)
        # ======================================================================
        {
            "id": "dagger_silver_fang_stiletto",
            "name": "Đoản Kiếm Nanh Bạc Xuyên Tim",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 56,
            "range": 25.0,
            "proj_speed": 40.0,
            "knockback": 6.4,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.22,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "56 Sát thương Sát Thủ (2 Phi Đao · +22% Chí mạng) — Cặp đoản kiếm nanh bạc ánh trăng phóng cực nhanh, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "silver", 2: "rose_gold", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0, icon_fill=26.6,
                build_fn=_build_silver_fang_dagger,
            ),
        },
        {
            "id": "chakram_crimson_rose_saw",
            "name": "Luân Đao Cánh Hoa Hồng Răng Cưa",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 63,
            "range": 27.0,
            "proj_speed": 38.0,
            "knockback": 7.6,
            "cooldown": 0.26,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.26,
            "kin_mode": "boomerang",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "heavy",
            "desc": "63 Sát thương Sát Thủ (2 Luân Đao · +26% Chí mạng) — Vành luân đao tám gai hoa hồng vàng hồng xoay lượn quay về tay cắt xuyên hàng địch hai lượt.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "rose_gold", 2: "royal_velvet", 3: "magenta_core", 4: "crimson_metal"},
                {},
                yaw=-16.0, tilt=8.0, pitch=16.0,
                build_fn=_build_crimson_rose_chakram,
            ),
        },
        {
            "id": "dagger_nosferatu_bat_claws",
            "name": "Song Trảo Dơi Đêm Bá Tước",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 60,
            "range": 28.0,
            "proj_speed": 44.0,
            "knockback": 7.2,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.30,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "60 Sát thương Sát Thủ (3 Phi Đao · +30% Chí mạng) — Bộ trảo ba ngạnh nanh dơi vàng hồng khảm hồng ngọc phóng ziczac đánh úp chí mạng!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "crimson_metal", 2: "gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_nosferatu_claw_dagger,
            ),
        },

        # ======================================================================
        # 13. PALADIN (3) — Cathedral Silver Maul, Silver-Stake Lance & Sanctuary Bell-Maul (289.5..394.4 DPS)
        # ======================================================================
        {
            "id": "hammer_cathedral_silver_maul",
            "name": "Chiến Chùy Bạc Thánh Đường Gothic",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 62,
            "range": 22.0,
            "proj_speed": 31.0,
            "knockback": 12.6,
            "cooldown": 0.38,
            "mana_cost": 14,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "62 Sát thương Thánh Kỵ Sĩ (14 Pháp Lực) — Đầu búa bạc mái vòm thánh đường giáng sấm mở Vòng Thánh Địa hồi sinh lực và phóng tia ánh trăng.",
            "sculpt": _sculpt(
                "hammer",
                {1: "silver", 2: "rose_gold", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_cathedral_silver_maul,
            ),
        },
        {
            "id": "lance_silver_stake_joust",
            "name": "Thánh Thương Cọc Bạc Diệt Ma",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 72,
            "range": 5.5,
            "proj_speed": 35.0,
            "knockback": 13.4,
            "cooldown": 0.37,
            "mana_cost": 16,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "72 Sát thương Thánh Kỵ Sĩ (16 Pháp Lực) — Ngọn thương cọc bạc bọc chắn tay hình phễu đâm xung kích đẩy lùi địch và trải Thánh Địa hộ mệnh.",
            "sculpt": _sculpt(
                "lance",
                {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "mahogany"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0, icon_fill=27.0,
                build_fn=_build_silver_stake_lance,
            ),
        },
        {
            "id": "hammer_crimson_sanctuary_bell",
            "name": "Đại Chùy Chuông Thánh Huyết Hồng",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 80,
            "range": 24.0,
            "proj_speed": 35.0,
            "knockback": 14.4,
            "cooldown": 0.36,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "80 Sát thương Thánh Kỵ Sĩ (18 Pháp Lực) — Đại chùy hai đầu chuông thánh bạch kim khảm hồng ngọc giáng đòn phán quyết và mở Thánh Địa bất diệt!",
            "sculpt": _sculpt(
                "hammer",
                {1: "paladin_ivory", 2: "rose_gold", 3: "crimson_core", 4: "crimson_metal"},
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_crimson_sanctuary_bell_maul,
            ),
        },

        # ======================================================================
        # 14. BARD (2) — Pipe-Organ Lute & Crimson Nocturne Violin (320.0..391.7 DPS)
        # ======================================================================
        {
            "id": "lute_pipe_organ_baroque",
            "name": "Đàn Tỳ Bà Ống Khí Đêm Thánh Đường",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 62,
            "range": 26.0,
            "proj_speed": 31.0,
            "knockback": 6.8,
            "cooldown": 0.30,
            "mana_cost": 14,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "62 Sát thương Nhạc Sư (14 Pháp Lực · 2 Nốt) — Đàn tỳ bà gỗ gụ gắn bốn ống khí đồng vàng tấu khúc thánh ca phóng sóng âm xuyên giáp và cổ vũ toàn đội.",
            "sculpt": _sculpt(
                "instrument",
                {1: "mahogany", 2: "gold", 3: "gold_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=-12.0, pitch=14.0,
                build_fn=_build_pipe_organ_lute,
            ),
        },
        {
            "id": "violin_crimson_nocturne",
            "name": "Đàn Vĩ Cầm Dạ Khúc Đỏ Thẫm",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 60,
            "range": 28.0,
            "proj_speed": 34.0,
            "knockback": 7.6,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "60 Sát thương Nhạc Sư (17 Pháp Lực · 3 Nốt) — Vĩ cầm sơn đỏ huyết kéo vĩ vàng hồng vang khúc dạ hành tiếp sức đồng đội và phá vỡ giáp trùm!",
            "sculpt": _sculpt(
                "instrument",
                {1: "crimson_metal", 2: "rose_gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=18.0, tilt=8.0, pitch=12.0,
                build_fn=_build_crimson_nocturne_violin,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST (2) — Crimson Blood-Flask & Silver-Mist Censer Bomb (316.1..397.1 DPS)
        # ======================================================================
        {
            "id": "flask_crimson_blood_vial",
            "name": "Bình Huyết Tương Ma Cà Rồng",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 63,
            "range": 24.0,
            "proj_speed": 27.0,
            "knockback": 8.0,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "63 Sát thương Giả Kim (2 Bình) — Bình kính hình thoi bọc đai sắt Gothic chứa huyết tương sôi nảy bật hai lần làm ăn mòn và thiêu rụi đội hình địch.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "crimson_metal", 2: "rose_gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-18.0, tilt=6.0, pitch=14.0,
                build_fn=_build_crimson_blood_flask,
            ),
        },
        {
            "id": "bomb_silver_mist_censer",
            "name": "Lư Hương Bom Sương Bạc Diệt Ma",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 66,
            "range": 25.0,
            "proj_speed": 28.5,
            "knockback": 8.8,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "66 Sát thương Giả Kim (3 Bình) — Bộ ba lư hương bạc treo xích tỏa màn sương thảo dược bạc phát nổ dây chuyền làm tan rã giáp trùm đêm đỏ!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "silver", 2: "brass", 3: "lime_core", 4: "dark_steel"},
                {},
                yaw=22.0, tilt=-8.0, pitch=16.0,
                build_fn=_build_silver_mist_censer_bomb,
            ),
        },

        # ======================================================================
        # 16. REAPER / NECROMANCER (2) — Nosferatu Crescent Scythes (325.0..397.1 DPS)
        # ======================================================================
        {
            "id": "scythe_crimson_moon_reaper",
            "name": "Lưỡi Hái Trăng Máu Đêm Đỏ",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 65,
            "range": 5.0,
            "proj_speed": 31.0,
            "knockback": 10.0,
            "cooldown": 0.36,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "tool",
            "desc": "65 Sát thương Tử Thần — Lưỡi liềm huyết thiết quấn dải nhung đỏ quét tròn khắp xung quanh và phóng vầng trăng máu xoay hồi về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.2,
                build_fn=_build_crimson_moon_scythe,
            ),
        },
        {
            "id": "scythe_nosferatu_twin_fang",
            "name": "Song Liêm Nanh Dơi Nosferatu",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 77,
            "range": 5.2,
            "proj_speed": 34.0,
            "knockback": 11.2,
            "cooldown": 0.35,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "77 Sát thương Tử Thần — Đại liêm đôi cánh dơi viền bạc khảm thạch anh tím gặt linh hồn màn đêm và phóng cặp lưỡi hái Nosferatu hồi chuyển hủy diệt!",
            "sculpt": _sculpt(
                "scythe",
                {1: "void_purple", 2: "rose_gold", 3: "void_core", 4: "paladin_ivory"},
                {},
                yaw=24.0, tilt=24.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_nosferatu_twin_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER (2) — Floating Bloodmoon-Eclipse & Gothic-Clocktower Orbs (316.1..397.1 DPS)
        # (ONLY Part A uses floating celestial orb weapons!)
        # ======================================================================
        {
            "id": "orb_bloodmoon_eclipse_astrolabe",
            "name": "Thiên Cầu Nhật Thực Trăng Máu",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 65,
            "range": 27.0,
            "proj_speed": 33.0,
            "knockback": 7.6,
            "cooldown": 0.31,
            "mana_cost": 16,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": CORE_GLOW_MAP["crimson_core"],
            "held_style": "heavy",
            "desc": "65 Sát thương Thời Không (16 Pháp Lực · 2 Tia Truy Kích) — Nhật thực trăng máu xoay trong vòng vàng hồng làm chậm địch diện rộng ba giây cùng hồi nhanh kỹ năng Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "crimson_metal", 2: "rose_gold", 3: "crimson_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=4.0, pitch=14.0,
                build_fn=_build_bloodmoon_eclipse_orb,
            ),
        },
        {
            "id": "orb_gothic_clocktower_pendulum",
            "name": "Quả Cầu Đồng Hồ Tháp Chuông Đêm",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 70,
            "range": 29.0,
            "proj_speed": 36.0,
            "knockback": 8.6,
            "cooldown": 0.34,
            "mana_cost": 19,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "70 Sát thương Thời Không (19 Pháp Lực · 3 Tia Truy Kích) — Mặt đồng hồ tháp chuông mười hai răng treo quả lắc đóng băng thời gian và bắn ba tia tím truy sát trùm!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "silver", 2: "gold", 3: "void_core", 4: "obsidian"},
                {},
                yaw=24.0, tilt=-10.0, pitch=17.0,
                build_fn=_build_gothic_clocktower_orb,
            ),
        },
    ]

    # ==========================================================================
    # 70 UNIQUE CRAFTING RECIPES
    # Every recipe uses 4 ingredients: 3 of the 8 B08_SHARED_MATS + 1 distinct
    # purely base-reachable non-boss-locked modifier from gamedata_compiled.json!
    # Guarantees 70/70 unique (station, frozenset(ing.keys())) and ZERO collisions
    # against all 1,411 existing recipes!
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_blood_iron_organ_sentry", {"mat_blood_iron_ingot": 7, "mat_gothic_organ_pipe": 5, "mat_vampire_ruby_capacitor": 3, "mat_blueprint_turret": 1}),
        _rec("turret_silver_stake_repeater", {"mat_blood_iron_ingot": 8, "mat_silver_stake_alloy": 5, "mat_gothic_organ_pipe": 4, "mat_flywheel_disc": 3}),
        _rec("turret_gargoyle_mortar_bastion", {"mat_blood_iron_ingot": 8, "mat_gargoyle_basalt_plate": 5, "mat_vampire_ruby_capacitor": 4, "mat_forge_hydraulic_piston": 3}, "station_furnace"),
        _rec("turret_crimson_prism_tower", {"mat_crimson_stained_glass": 6, "mat_bloodmoon_lens_prism": 5, "mat_blood_iron_ingot": 8, "mat_prism_mirror": 3}),
        _rec("turret_belfry_tesla_pylon", {"mat_gargoyle_basalt_plate": 6, "mat_gothic_organ_pipe": 5, "mat_vampire_ruby_capacitor": 5, "mat_tesla_transformer": 3}, "station_altar"),
        _rec("turret_vampire_fang_flak", {"mat_blood_iron_ingot": 10, "mat_silver_stake_alloy": 6, "mat_vampire_ruby_capacitor": 5, "mat_solar_crucible_core": 3}, "station_altar"),
        _rec("turret_nosferatu_bloodmoon_cannon", {"mat_blood_iron_ingot": 12, "mat_crimson_stained_glass": 6, "mat_bloodmoon_lens_prism": 6, "mat_blueprint_prism_beam": 1}, "station_altar"),

        # 2. Engineer Drones (6)
        _rec("drone_clockwork_vampire_bat", {"mat_blood_iron_ingot": 6, "mat_nocturne_velvet_weave": 4, "mat_vampire_ruby_capacitor": 3, "mat_blueprint_automaton": 1}),
        _rec("drone_silver_cross_hunter", {"mat_silver_stake_alloy": 6, "mat_blood_iron_ingot": 6, "mat_bloodmoon_lens_prism": 4, "mat_pyro_gyro_ring": 3}),
        _rec("drone_gothic_lantern_recon", {"mat_crimson_stained_glass": 5, "mat_gothic_organ_pipe": 4, "mat_bloodmoon_lens_prism": 4, "mat_abyssal_gyroscope": 3}, "station_furnace"),
        _rec("drone_gargoyle_stone_imp", {"mat_gargoyle_basalt_plate": 6, "mat_nocturne_velvet_weave": 4, "mat_vampire_ruby_capacitor": 4, "mat_amber_gyro_compass": 3}, "station_altar"),
        _rec("drone_crimson_rose_swarmer", {"mat_crimson_stained_glass": 6, "mat_nocturne_velvet_weave": 5, "mat_bloodmoon_lens_prism": 5, "mat_sonar_transducer": 3}, "station_altar"),
        _rec("drone_bloodmoon_nosferatu_eye", {"mat_bloodmoon_lens_prism": 6, "mat_vampire_ruby_capacitor": 6, "mat_crimson_stained_glass": 6, "mat_living_amber_lens": 3}, "station_altar"),

        # 3. Engineer Railguns (7)
        _rec("railgun_blood_iron_harquebus", {"mat_blood_iron_ingot": 7, "mat_gothic_organ_pipe": 4, "mat_nocturne_velvet_weave": 3, "mat_blueprint_rail_cannon": 1}),
        _rec("railgun_silver_stake_driver", {"mat_blood_iron_ingot": 7, "mat_silver_stake_alloy": 5, "mat_vampire_ruby_capacitor": 3, "mat_clockwork_escapement": 3}),
        _rec("railgun_organ_pipe_accelerator", {"mat_blood_iron_ingot": 8, "mat_gothic_organ_pipe": 5, "mat_bloodmoon_lens_prism": 4, "mat_laser_diode": 3}, "station_furnace"),
        _rec("railgun_stained_glass_sniper", {"mat_crimson_stained_glass": 6, "mat_bloodmoon_lens_prism": 5, "mat_nocturne_velvet_weave": 4, "mat_fiber_waveguide": 3}, "station_furnace"),
        _rec("railgun_gargoyle_basalt_gauss", {"mat_gargoyle_basalt_plate": 6, "mat_blood_iron_ingot": 9, "mat_vampire_ruby_capacitor": 5, "mat_superconductor_ring": 3}, "station_altar"),
        _rec("railgun_rosegold_vampire_lance", {"mat_silver_stake_alloy": 6, "mat_crimson_stained_glass": 5, "mat_bloodmoon_lens_prism": 5, "mat_hv_capacitor": 4}, "station_altar"),
        _rec("railgun_nosferatu_bloodmoon_cannon", {"mat_blood_iron_ingot": 12, "mat_vampire_ruby_capacitor": 6, "mat_bloodmoon_lens_prism": 6, "mat_quantum_relay": 3}, "station_altar"),

        # 4. Engineer Tesla / Blood-Arc Coils (6)
        _rec("tesla_crimson_organ_arc", {"mat_blood_iron_ingot": 6, "mat_gothic_organ_pipe": 4, "mat_vampire_ruby_capacitor": 4, "mat_blueprint_tesla_coil": 1}),
        _rec("tesla_silver_cross_inductor", {"mat_silver_stake_alloy": 6, "mat_blood_iron_ingot": 6, "mat_vampire_ruby_capacitor": 4, "mat_dynamo_magnet": 3}),
        _rec("tesla_blood_ruby_capacitor", {"mat_blood_iron_ingot": 7, "mat_crimson_stained_glass": 5, "mat_vampire_ruby_capacitor": 5, "mat_aether_coil_bus": 3}, "station_furnace"),
        _rec("tesla_gothic_belfry_coil", {"mat_gothic_organ_pipe": 6, "mat_gargoyle_basalt_plate": 5, "mat_vampire_ruby_capacitor": 5, "mat_plasma_condenser": 3}, "station_altar"),
        _rec("tesla_vampire_fang_storm", {"mat_silver_stake_alloy": 6, "mat_nocturne_velvet_weave": 5, "mat_vampire_ruby_capacitor": 5, "mat_cinder_filament_spool": 3}, "station_altar"),
        _rec("tesla_nosferatu_eclipse_dish", {"mat_crimson_stained_glass": 6, "mat_bloodmoon_lens_prism": 6, "mat_vampire_ruby_capacitor": 6, "mat_arc_coil": 4}, "station_altar"),

        # 5. Engineer Wrenches (6)
        _rec("wrench_blood_iron_caliper", {"mat_blood_iron_ingot": 6, "mat_gargoyle_basalt_plate": 4, "mat_vampire_ruby_capacitor": 2, "mat_steam_piston": 3}),
        _rec("wrench_clockwork_rose_wheel", {"mat_blood_iron_ingot": 7, "mat_crimson_stained_glass": 4, "mat_gothic_organ_pipe": 3, "mat_flywheel_disc": 3}),
        _rec("wrench_gargoyle_jaw_ratchet", {"mat_gargoyle_basalt_plate": 6, "mat_blood_iron_ingot": 7, "mat_silver_stake_alloy": 3, "mat_clockwork_escapement": 3}, "station_furnace"),
        _rec("wrench_cathedral_key_spanner", {"mat_silver_stake_alloy": 6, "mat_gothic_organ_pipe": 5, "mat_bloodmoon_lens_prism": 4, "mat_aether_capacitor": 3}, "station_altar"),
        _rec("wrench_rosegold_twin_socket", {"mat_blood_iron_ingot": 9, "mat_crimson_stained_glass": 5, "mat_nocturne_velvet_weave": 5, "mat_forge_hydraulic_piston": 3}, "station_altar"),
        _rec("wrench_nosferatu_organ_tuner", {"mat_gothic_organ_pipe": 6, "mat_vampire_ruby_capacitor": 6, "mat_bloodmoon_lens_prism": 5, "mat_superconductor_ring": 3}, "station_altar"),

        # 6. Engineer Mines (6)
        _rec("mine_blood_chalice_charge", {"mat_blood_iron_ingot": 6, "mat_vampire_ruby_capacitor": 4, "mat_crimson_stained_glass": 3, "mat_steam_core": 3}),
        _rec("mine_silver_stake_caltrop", {"mat_silver_stake_alloy": 6, "mat_blood_iron_ingot": 6, "mat_gargoyle_basalt_plate": 4, "mat_magma_fuel_cell": 3}),
        _rec("mine_crimson_rose_cluster", {"mat_crimson_stained_glass": 5, "mat_nocturne_velvet_weave": 4, "mat_vampire_ruby_capacitor": 4, "mat_pyro_heating_coil": 3}, "station_furnace"),
        _rec("mine_stained_glass_prism_pod", {"mat_crimson_stained_glass": 6, "mat_bloodmoon_lens_prism": 5, "mat_gothic_organ_pipe": 4, "mat_prism_mirror": 3}, "station_altar"),
        _rec("mine_gargoyle_basalt_orb", {"mat_gargoyle_basalt_plate": 6, "mat_vampire_ruby_capacitor": 5, "mat_blood_iron_ingot": 7, "mat_obsidian_plate": 4}, "station_altar"),
        _rec("mine_nosferatu_coffin_bomb", {"mat_blood_iron_ingot": 10, "mat_nocturne_velvet_weave": 6, "mat_vampire_ruby_capacitor": 6, "mat_plasma_condenser": 3}, "station_altar"),

        # 7. Engineer Drills & Pickaxes (4)
        _rec("drill_blood_iron_spire_auger", {"mat_blood_iron_ingot": 7, "mat_gargoyle_basalt_plate": 4, "mat_gothic_organ_pipe": 3, "mat_clockwork_spring": 4}),
        _rec("pickaxe_silver_fang_breaker", {"mat_silver_stake_alloy": 7, "mat_blood_iron_ingot": 7, "mat_nocturne_velvet_weave": 3, "mat_dynamo_magnet": 3}),
        _rec("drill_gargoyle_twin_crusher", {"mat_gargoyle_basalt_plate": 6, "mat_blood_iron_ingot": 9, "mat_vampire_ruby_capacitor": 4, "mat_hydro_piston": 3}, "station_furnace"),
        _rec("drill_bloodmoon_prism_cutter", {"mat_blood_iron_ingot": 11, "mat_crimson_stained_glass": 6, "mat_bloodmoon_lens_prism": 6, "mat_laser_diode": 4}, "station_altar"),

        # 8. Melee Wave (4)
        _rec("sword_silver_stake_rapier", {"mat_silver_stake_alloy": 7, "mat_nocturne_velvet_weave": 4, "mat_blood_iron_ingot": 5, "mat_pyro_heating_coil": 2}),
        _rec("sword_blood_iron_claymore", {"mat_blood_iron_ingot": 9, "mat_crimson_stained_glass": 5, "mat_gargoyle_basalt_plate": 4, "mat_aether_coil_bus": 3}, "station_furnace"),
        _rec("sword_gargoyle_obsidian_greatsword", {"mat_gargoyle_basalt_plate": 7, "mat_silver_stake_alloy": 6, "mat_vampire_ruby_capacitor": 4, "mat_bio_catalyst_coil": 3}, "station_altar"),
        _rec("sword_nosferatu_crimson_edge", {"mat_blood_iron_ingot": 11, "mat_crimson_stained_glass": 6, "mat_bloodmoon_lens_prism": 5, "mat_solar_crucible_core": 4}, "station_altar"),

        # 9. Ranger (4)
        _rec("crossbow_silver_stake_hunter", {"mat_silver_stake_alloy": 6, "mat_blood_iron_ingot": 6, "mat_nocturne_velvet_weave": 3, "mat_clockwork_spring": 4}),
        _rec("bow_crimson_rose_longbow", {"mat_crimson_stained_glass": 5, "mat_nocturne_velvet_weave": 5, "mat_vampire_ruby_capacitor": 4, "mat_flywheel_disc": 3}, "station_furnace"),
        _rec("crossbow_belfry_twin_arbalest", {"mat_gothic_organ_pipe": 5, "mat_silver_stake_alloy": 6, "mat_bloodmoon_lens_prism": 4, "mat_fiber_waveguide": 3}, "station_altar"),
        _rec("rifle_vampire_hunter_carbine", {"mat_blood_iron_ingot": 10, "mat_silver_stake_alloy": 6, "mat_bloodmoon_lens_prism": 5, "mat_living_amber_lens": 3}, "station_altar"),

        # 10. Mage (3)
        _rec("tome_blood_rose_grimoire", {"mat_nocturne_velvet_weave": 6, "mat_crimson_stained_glass": 5, "mat_bloodmoon_lens_prism": 3, "mat_prism_lens": 3}),
        _rec("staff_gothic_lantern_censer", {"mat_blood_iron_ingot": 7, "mat_crimson_stained_glass": 5, "mat_vampire_ruby_capacitor": 4, "mat_cinder_filament_spool": 3}, "station_furnace"),
        _rec("staff_bloodmoon_cathedral_spire", {"mat_crimson_stained_glass": 6, "mat_bloodmoon_lens_prism": 6, "mat_gothic_organ_pipe": 5, "mat_solar_crucible_core": 3}, "station_altar"),

        # 11. Summoner (3)
        _rec("whip_crimson_barbed_chain", {"mat_blood_iron_ingot": 6, "mat_silver_stake_alloy": 4, "mat_nocturne_velvet_weave": 4, "mat_copper_coil": 4}, "station_furnace"),
        _rec("whip_nosferatu_thorn_scourge", {"mat_crimson_stained_glass": 6, "mat_nocturne_velvet_weave": 5, "mat_vampire_ruby_capacitor": 5, "mat_aether_coil_bus": 3}, "station_altar"),
        _rec("staff_vampire_bat_swarm", {"mat_gargoyle_basalt_plate": 6, "mat_nocturne_velvet_weave": 6, "mat_vampire_ruby_capacitor": 5, "mat_bio_catalyst_coil": 3}, "station_altar"),

        # 12. Rogue / Assassin (3)
        _rec("dagger_silver_fang_stiletto", {"mat_silver_stake_alloy": 6, "mat_blood_iron_ingot": 5, "mat_vampire_ruby_capacitor": 3, "mat_chitin_leaf_spring": 2}),
        _rec("chakram_crimson_rose_saw", {"mat_crimson_stained_glass": 5, "mat_blood_iron_ingot": 7, "mat_bloodmoon_lens_prism": 4, "mat_pyro_gyro_ring": 3}, "station_furnace"),
        _rec("dagger_nosferatu_bat_claws", {"mat_blood_iron_ingot": 8, "mat_nocturne_velvet_weave": 5, "mat_vampire_ruby_capacitor": 5, "mat_laser_diode": 3}, "station_altar"),

        # 13. Paladin (3)
        _rec("hammer_cathedral_silver_maul", {"mat_silver_stake_alloy": 7, "mat_gargoyle_basalt_plate": 6, "mat_blood_iron_ingot": 6, "mat_forge_hydraulic_piston": 3}),
        _rec("lance_silver_stake_joust", {"mat_silver_stake_alloy": 8, "mat_gothic_organ_pipe": 5, "mat_bloodmoon_lens_prism": 5, "mat_superconductor_ring": 3}, "station_furnace"),
        _rec("hammer_crimson_sanctuary_bell", {"mat_gothic_organ_pipe": 7, "mat_crimson_stained_glass": 6, "mat_vampire_ruby_capacitor": 5, "mat_solar_crucible_core": 4}, "station_altar"),

        # 14. Bard (2)
        _rec("lute_pipe_organ_baroque", {"mat_gothic_organ_pipe": 6, "mat_nocturne_velvet_weave": 4, "mat_bloodmoon_lens_prism": 3, "mat_sonar_transducer": 3}, "station_furnace"),
        _rec("violin_crimson_nocturne", {"mat_gothic_organ_pipe": 6, "mat_crimson_stained_glass": 5, "mat_nocturne_velvet_weave": 5, "mat_living_amber_lens": 3}, "station_altar"),

        # 15. Alchemist (2)
        _rec("flask_crimson_blood_vial", {"mat_crimson_stained_glass": 5, "mat_vampire_ruby_capacitor": 4, "mat_blood_iron_ingot": 5, "mat_alchemical_valve": 3}, "station_furnace"),
        _rec("bomb_silver_mist_censer", {"mat_silver_stake_alloy": 6, "mat_gothic_organ_pipe": 5, "mat_nocturne_velvet_weave": 4, "mat_thermal_valve": 4}, "station_altar"),

        # 16. Necromancer / Reaper (2)
        _rec("scythe_crimson_moon_reaper", {"mat_blood_iron_ingot": 9, "mat_crimson_stained_glass": 5, "mat_nocturne_velvet_weave": 5, "mat_cinder_core": 3}, "station_furnace"),
        _rec("scythe_nosferatu_twin_fang", {"mat_gargoyle_basalt_plate": 6, "mat_silver_stake_alloy": 6, "mat_vampire_ruby_capacitor": 5, "mat_quantum_relay": 3}, "station_altar"),

        # 17. Chronomancer (2)
        _rec("orb_bloodmoon_eclipse_astrolabe", {"mat_bloodmoon_lens_prism": 6, "mat_crimson_stained_glass": 5, "mat_vampire_ruby_capacitor": 4, "mat_amber_gyro_compass": 3}, "station_furnace"),
        _rec("orb_gothic_clocktower_pendulum", {"mat_bloodmoon_lens_prism": 6, "mat_gothic_organ_pipe": 6, "mat_gargoyle_basalt_plate": 5, "mat_abyssal_gyroscope": 3}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Huyết Thiết Gothic & Đêm Đỏ Thẫm",
        "boss_ids": ["boss_e12_crimson_count_nosferatu"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
