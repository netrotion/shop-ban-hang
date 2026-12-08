"""Batch 10 — Part A: Kỹ Sư Quang Phổ Tinh Vân, Nhạc Công & Pháp Sư Vũ Trụ — Weapons & Tools (70 Items + 70 Recipes).

Tier 8 Hardmode | Theme: Astral Nebula Optics, Star-Alloy Clockwork Synthesizers, Celestial Acoustic Resonators,
Prismatic Starlight Lenses, Violet-Gold & Indigo-Cyan Astral Filigree.

Breakdown (EXACTLY 70 unique items + 70 unique crafting recipes, 70/70 bespoke 3D sculptors):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Spectral Prism Beam, Nebula Sub-Woofer Sonic, Starlight Diode Gatling,
                             Harmonic Resonator Mortar, Astral Optics Flak, Constellation Pulse Tower,
                             Orpheus Symphony Grand Array | dmg 98..126)
      * engineer_drone   x6 (Prismatic Speaker-Pod, Starlight Prism Interceptor, Acoustic Chord Swarmer,
                             Nebula Observatory Recon, Celestial Bell-Chime, Symphony Satellite Laser | dmg 94..120)
      * engineer_railgun x7 (Spectral Prism Carbine, Stardust Synth Launcher, Astral Telescope Sniper,
                             Harmonic Organ Cannon, Constellation Diode Lance, Nebula Diffraction Gauss,
                             Orpheus Overture Cannon | 304.0..428.0 DPS <= 435)
      * engineer_tesla   x6 (Quartz Diode Emitter, Acoustic Bell Inductor, Nebula Capacitor Rack,
                             Harmonic Pipe Resonator, Starlight Parabolic Mirror, Orpheus Crescent Choir | 302.9..426.8 DPS <= 435)
      * engineer_wrench  x6 (Spectral Lens Spanner, Star-Alloy Hex Key, Harmonic Caliper Ratchet,
                             Astrolabe Gear Ratchet, Observatory Mallet Spanner, Orpheus Prism Calibrator | 303.1..429.6 DPS <= 435)
      * engineer_mine    x6 (Prism Refraction Pod, Nebula Sonar Buoy, Starlight Shrapnel Disc,
                             Quartz Diode Charge, Harmonic Tesseract Cube, Orpheus Supernova Core | 302.1..428.6 DPS <= 435)
      * pickaxe          x4 (Mining power 345, 358, 372, 385 | combat dmg 53..62, 265.0..310.0 DPS < Melee min 338.7!)
  - 28 Astral Optics & Celestial Symphony Multi-Class Weapons (All 10 other classes | 306.3..428.6 DPS <= 435):
      * melee_wave x4 (338.7..425.0 DPS >= 335) | ranger x4 | mage x3 | summoner (2x ribbon whip + 1x songbird staff) x3
      * rogue x3 | paladin x3 | bard x2 (Keytar Synth-Lute & Cosmic Electric Cello — NO lyre, NO baton!)
      * alchemist x2 | reaper x2 | chronomancer x2 (floating celestial constellation & armillary orbs)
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

# High-contrast Astral Nebula Optics & Symphony Selective HDR Emissives: (peak_rgb, mid_glow_rgb)
# STRICT ALBEDO-EMISSIVE HUE MATCH: every M3 palette MUST match its exact emissive & glow hue!
# NEVER place M3 on organic cloth, ribbons, feathers, parchment, or wood — strictly focal prisms, lenses, diodes, arcs & cores!
EMI_STARLIGHT_CYAN = ((222, 254, 255), (56, 224, 255))       # matches M3="cyan_core"
EMI_NEBULA_VIOLET = ((244, 222, 255), (178, 86, 255))        # matches M3="void_core"
EMI_HARMONIC_GOLD = ((255, 252, 206), (255, 204, 54))        # matches M3="gold_core"
EMI_COSMIC_MAGENTA = ((255, 226, 248), (248, 86, 188))       # matches M3="magenta_core"
EMI_SUPERNOVA_AMBER = ((255, 240, 196), (255, 140, 38))      # matches M3="flame_core"
EMI_SPECTRAL_EMERALD = ((226, 255, 200), (92, 244, 118))     # matches M3="lime_core"
EMI_REDSHIFT_RUBY = ((255, 224, 226), (255, 58, 78))         # matches M3="crimson_core"

# Canonical core-material -> emissive-pair map (guarantees 100% albedo-emissive harmony)
CORE_EMI_MAP: dict[str, tuple[tuple[int, int, int], tuple[int, int, int]]] = {
    "cyan_core": EMI_STARLIGHT_CYAN,
    "void_core": EMI_NEBULA_VIOLET,
    "gold_core": EMI_HARMONIC_GOLD,
    "magenta_core": EMI_COSMIC_MAGENTA,
    "flame_core": EMI_SUPERNOVA_AMBER,
    "lime_core": EMI_SPECTRAL_EMERALD,
    "crimson_core": EMI_REDSHIFT_RUBY,
}

# Canonical core-material -> matching HUD/VFX glow RGB
CORE_GLOW_MAP: dict[str, list[float]] = {
    "cyan_core": [0.28, 0.90, 1.0],
    "void_core": [0.72, 0.38, 1.0],
    "gold_core": [1.0, 0.84, 0.26],
    "magenta_core": [0.98, 0.38, 0.76],
    "flame_core": [1.0, 0.56, 0.18],
    "lime_core": [0.38, 0.96, 0.48],
    "crimson_core": [1.0, 0.28, 0.36],
}


# ==============================================================================
# BESPOKE 3D ASTRAL OPTICS & SYMPHONY SCULPT BUILDERS (ALL 70 ICONIC SILHOUETTES!)
# ==============================================================================

# --- 1. ENGINEER TURRET SCULPTORS (ALL 7 BESPOKE) ---

def _build_spectral_prism_beam_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Spectral Prism Beam Turret: stepped observatory base, tilted golden optical cradle & giant refracting prism emitter."""
    sc.add_beveled_box((-1.4, 4.0, 0.0), (14.4, 4.8, 12.6), 1.1, M4, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.76)
    sc.add_ring_torus((-1.4, 7.2, 0.0), 5.8, 1.25, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((-2.4, 12.6, 0.0), (9.0, 8.2, 8.6), 1.25, M1, 3, relief=RELIEF_BROCADE)
    # Glowing side spectrometer dials & rear crystal condenser
    for sz in (-4.6, 4.6):
        sc.sculpt_ellipsoid((-2.4, 12.6, sz), (2.4, 2.4, 1.5), M3, 4)
    sc.add_faceted_gem((-7.0, 13.0, 0.0), (2.5, 3.0, 2.8), M3, 5, n_sides=6)
    # Tilted golden refractive gimbal ring & giant forward triangular prism beam cannon (+X/+Y)
    rm = rot_y(90.0) @ rot_x(-20.0)
    sc.add_ring_torus((4.2, 16.0, 0.0), 5.6, 1.2, M2, 6, rot_mat=rm, n_seg=18, n_sides=8)
    for sz in (-3.6, 3.6):
        sc.sculpt_capsule((0.4, 14.2, sz), (8.8, 17.6, sz * 0.72), 1.25, 1.0, M2, 7)
    sc.add_crystal_prism((1.4, 14.8, 0.0), (0.94, 0.34, 0.0), 12.8, 3.6, M3, 8, n_sides=3, tip_frac=0.35)
    sc.add_faceted_gem((-2.6, 18.6, 0.0), (2.6, 2.6, 2.6), M3, 9, n_sides=8)


def _build_nebula_subwoofer_sentry_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Sub-Woofer Sonic Sentry: dark-steel tripod, deep golden-ringed parabolic speaker bell & violet sonic core."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.6, 1.8, math.sin(la) * 7.8), (-1.8, 9.6, 0.0), 1.65, 1.9, M4, 1)
    sc.sculpt_capsule((-1.8, 7.6, 0.0), (-1.8, 13.6, 0.0), 3.3, 3.0, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Deep acoustic enclosure cabinet + flared parabolic sub-woofer horn pointing +X
    sc.add_beveled_box((-4.4, 16.8, 0.0), (7.6, 9.0, 8.8), 1.3, M1, 3, relief=RELIEF_BROCADE)
    sc.sculpt_capsule((-1.0, 16.8, 0.0), (8.4, 17.4, 0.0), 3.6, 7.2, M1, 4, flat_caps=True)
    # Concentric gilded acoustic baffle rings + blazing violet resonance lip around flared speaker mouth
    rm = rot_y(90.0)
    sc.add_ring_torus((8.2, 17.4, 0.0), 7.4, 1.4, M2, 5, rot_mat=rm, n_seg=22, n_sides=8)
    sc.add_ring_torus((9.0, 17.4, 0.0), 6.2, 1.35, M3, 11, rot_mat=rm, n_seg=20, n_sides=6)
    sc.add_ring_torus((5.0, 17.2, 0.0), 5.6, 1.0, M2, 6, rot_mat=rm, n_seg=18, n_sides=6)
    # Blazing violet speaker diaphragm cone, side equalizer lenses (+/-Z), rear amp crystal & dorsal prism!
    sc.sculpt_ellipsoid((7.6, 17.4, 0.0), (3.6, 5.2, 5.2), M3, 7)
    sc.add_faceted_gem((9.8, 17.4, 0.0), (3.0, 3.6, 3.6), M3, 8, n_sides=8)
    for sz in (-4.6, 4.6):
        sc.sculpt_ellipsoid((-4.4, 16.8, sz), (2.4, 2.4, 1.5), M3, 12)
    sc.add_faceted_gem((-8.6, 16.8, 0.0), (2.6, 3.4, 3.4), M3, 9, n_sides=6)
    sc.add_beveled_box((-4.4, 23.4, 0.0), (5.4, 4.2, 2.0), 0.5, M2, 10, top_scale=0.52)
    sc.add_faceted_gem((-4.4, 26.2, 0.0), (2.6, 2.4, 2.6), M3, 13, n_sides=6)


def _build_starlight_diode_gatling_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Starlight Diode Gatling Turret: armored tripod, glowing diode drum, dorsal star-wheel sink & quad prism barrels."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.45
        sc.sculpt_capsule((math.cos(la) * 8.6, 1.8, math.sin(la) * 7.6), (-1.8, 9.0, 0.0), 1.65, 1.9, M4, 1)
    sc.add_beveled_box((-2.2, 14.4, 0.0), (9.6, 8.0, 8.2), 1.3, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Underslung glowing golden quartz-diode battery drum visible from all 4 views
    sc.sculpt_capsule((-2.2, 10.4, -4.6), (-2.2, 10.4, 4.6), 2.7, 2.7, M3, 3, flat_caps=True)
    # Dorsal star-wheel optical cooling halo (6 golden spokes around blazing central gem)
    sc.sculpt_capsule((-2.4, 18.2, 0.0), (-2.4, 23.8, 0.0), 1.65, 1.4, M2, 4)
    sc.add_ring_torus((-2.4, 24.4, 0.0), 5.2, 1.0, M2, 5, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for si in range(6):
        sa = si * math.tau / 6.0
        sc.sculpt_capsule((-2.4, 24.4, 0.0), (-2.4 + math.cos(sa) * 6.4, 24.4, math.sin(sa) * 6.4), 0.95, 0.7, M2, 6)
    sc.add_faceted_gem((-2.4, 25.0, 0.0), (2.5, 2.2, 2.5), M3, 7, n_sides=6)
    # Quad starlight prism-diode rotary barrels pointing +X with gilded clamp ring & glowing lenses
    for by, bz in [(-2.0, -2.0), (-2.0, 2.0), (2.0, -2.0), (2.0, 2.0)]:
        sc.sculpt_capsule((1.8, 15.0 + by, bz), (11.6, 15.8 + by, bz), 1.2, 1.15, M4, 8, flat_caps=True)
        sc.add_faceted_gem((12.2, 15.9 + by, bz), (1.5, 1.5, 1.5), M3, 9, n_sides=6)
    sc.add_ring_torus((7.8, 15.5, 0.0), 3.8, 1.0, M2, 10, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)


def _build_harmonic_resonator_mortar_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Harmonic Resonator Mortar: stepped dais, rear twin organ-pipe chambers, recoil pistons & flared bell mortar."""
    sc.add_beveled_box((-1.4, 4.2, 0.0), (14.8, 5.0, 12.6), 1.05, M4, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.80)
    sc.add_beveled_box((-2.4, 10.6, 0.0), (9.4, 7.6, 8.8), 1.25, M1, 2, relief=RELIEF_BROCADE)
    # Rear twin upright golden harmonic organ-pipe reservoirs with glowing magenta pulse collars
    for sz in (-2.6, 2.6):
        sc.sculpt_capsule((-6.8, 8.2, sz), (-6.8, 22.0 + (1.2 if sz > 0 else -1.2), sz), 2.1, 1.9, M2, 3, flat_caps=True)
        sc.add_ring_torus((-6.8, 15.4, sz), 2.4, 0.85, M3, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Twin side rose-gold acoustic damper pistons flanking mortar bell
    for sz in (-4.8, 4.8):
        sc.sculpt_capsule((-1.4, 10.4, sz), (5.6, 16.6, sz), 1.55, 1.3, M2, 5)
    # Upturned celestial-bell harmonic mortar pointing +X/+Y launching a glowing magenta resonance orb!
    sc.sculpt_capsule((-0.2, 13.4, 0.0), (9.4, 22.4, 0.0), 3.2, 4.8, M1, 6, flat_caps=True)
    sc.add_ring_torus((9.0, 22.0, 0.0), 4.9, 1.2, M2, 7, rot_mat=rot_y(90.0) @ rot_x(-42.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((10.4, 23.4, 0.0), (3.8, 3.8, 3.8), M3, 8, n_sides=8)
    sc.sculpt_ellipsoid((-2.4, 10.8, 4.6), (2.2, 2.2, 1.5), M3, 9)


def _build_astral_optics_flak_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Astral Optics Flak Cannon: equatorial ring plinth, curved star-shield, finder-scope & twin refractor flak barrels."""
    sc.add_beveled_box((-1.6, 4.2, 0.0), (14.4, 4.8, 12.6), 1.0, M4, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.78)
    sc.add_ring_torus((-1.6, 7.2, 0.0), 6.0, 1.3, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((-2.2, 12.4, 0.0), (9.4, 8.2, 8.8), 1.25, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Curved forward star-alloy optical blast shield plate
    sc.add_beveled_box((2.4, 14.8, 0.0), (2.4, 10.6, 10.8), 0.6, M2, 4, rot_mat=rot_z(-14.0), relief=RELIEF_FLUTED_ARMOR)
    # Side glowing calibration dials + dorsal optical finder-scope telescope with emerald eyepiece
    for sz in (-4.7, 4.7):
        sc.sculpt_ellipsoid((-2.2, 12.4, sz), (2.5, 2.5, 1.5), M3, 5)
    sc.sculpt_capsule((-5.8, 18.8, 0.0), (1.4, 22.8, 0.0), 1.5, 2.1, M2, 6, flat_caps=True)
    sc.add_faceted_gem((2.0, 23.2, 0.0), (2.4, 2.4, 2.4), M3, 7, n_sides=8)
    # Twin upturned stepped observatory-telescope flak barrels (+X/+Y) with blazing emerald lenses
    for bz in (-2.4, 2.4):
        sc.sculpt_capsule((1.8, 14.2, bz), (11.6, 20.8, bz), 1.75, 1.95, M1, 8, flat_caps=True)
        sc.add_ring_torus((7.8, 18.2, bz), 2.25, 0.65, M2, 9, rot_mat=rot_y(90.0) @ rot_x(-33.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((12.2, 21.2, bz), (1.9, 1.9, 1.9), M3, 10)


def _build_constellation_pulse_tower_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Constellation Pulse Tower: octagonal temple plinth, 4 meridian arches, 3 quartz rings & towering star-beacon."""
    sc.add_beveled_box((0.0, 4.2, 0.0), (14.4, 4.8, 12.6), 1.1, M4, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.76)
    sc.add_ring_torus((0.0, 10.0, 0.0), 6.2, 1.5, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)
    # 4 golden astronomical meridian buttresses arching up toward the quartz pulse column
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((math.cos(sa) * 5.8, 5.8, math.sin(sa) * 5.8), (math.cos(sa) * 2.6, 17.4, math.sin(sa) * 2.6), 1.35, 1.1, M2, 3)
    sc.sculpt_capsule((0.0, 6.2, 0.0), (0.0, 25.4, 0.0), 2.5, 1.3, M1, 4, relief=RELIEF_BROCADE)
    for ri in range(3):
        sc.add_ring_torus((0.0, 14.2 + ri * 3.6, 0.0), 5.4 - ri * 0.9, 1.0, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Blazing cyan constellation core + oversized apex star prism + flanking pulse needles
    sc.add_faceted_gem((0.0, 10.0, 0.0), (3.5, 3.7, 3.5), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (4.0, 4.2, 4.0), M3, 7, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 17.2, 0.0), (sx * 7.8, 22.8, 0.0), 1.05, 0.85, M2, 8)
        sc.add_crystal_prism((sx * 7.4, 22.2, 0.0), (sx * 0.45, 0.89, 0.0), 4.2, 1.65, M3, 9, n_sides=4)


def _build_orpheus_symphony_array_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Orpheus Symphony Grand Array: stepped star dais, sweeping gold symphony wings, prism orb & grand cannon."""
    sc.add_beveled_box((-1.4, 4.4, 0.0), (15.2, 5.4, 13.4), 1.1, M4, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.74)
    sc.add_beveled_box((-2.0, 11.2, 0.0), (10.4, 8.0, 9.4), 1.25, M1, 2, relief=RELIEF_BROCADE, top_scale=0.84)
    # Swept golden celestial symphony-wing baffles flaring off both flanks (+/-Z)
    for sz in (-1.0, 1.0):
        wpts = [(-2.6, 13.4, sz * 4.4), (-5.2, 20.6, sz * 8.6), (-3.0, 26.8, sz * 6.0)]
        sc.add_spline_tube(wpts, [2.5, 2.2, 1.0], [1.7, 1.45, 0.72], M2, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8)
    # Twin intersecting golden harmonic rings cradling dorsal blazing violet symphony crystal
    sc.add_ring_torus((-2.4, 22.0, 0.0), 5.0, 1.15, M2, 4, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-2.4, 22.0, 0.0), 5.0, 0.95, M4, 5, rot_mat=rot_x(45.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((-2.4, 22.0, 0.0), (3.8, 3.9, 3.8), M3, 6, n_sides=8)
    # Grand star-alloy optical symphony cannon barrel (+X) with twin golden focus rings & prism beam tip
    sc.sculpt_capsule((1.8, 13.0, 0.0), (11.0, 14.2, 0.0), 2.9, 2.4, M1, 7, flat_caps=True)
    for rx in (5.0, 8.6):
        sc.add_ring_torus((rx, 13.4 + (rx - 5.0) * 0.12, 0.0), 3.5, 0.95, M2, 8, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((10.0, 14.0, 0.0), (1.0, 0.11, 0.0), 5.8, 2.6, M3, 9, n_sides=6)


# --- 2. ENGINEER DRONE SCULPTORS (ALL 6 BESPOKE WITH LENSES / MINI-THRUSTERS / DISHES!) ---

def _build_prismatic_speaker_pod_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Prismatic Speaker-Pod Drone: spherical star-alloy acoustic pod, huge front speaker-lens dish & twin side thrusters."""
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (6.4, 6.2, 6.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Large forward glowing cyan acoustic speaker-lens dish (+Z) ringed in gold
    sc.add_ring_torus((0.0, 14.8, 5.4), 5.0, 1.35, M2, 2, n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 14.8, 5.6), (4.0, 4.0, 2.8), M3, 3, n_sides=8)
    # Rear exhaust thruster nozzle (-Z) + dorsal & ventral prism emitter domes (vivid from TOP & LOW!)
    sc.add_ring_torus((0.0, 14.8, -5.8), 3.2, 0.95, M4, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.8, -6.2), (2.6, 2.6, 2.0), M3, 5)
    sc.add_faceted_gem((0.0, 21.4, 0.0), (3.0, 2.6, 3.0), M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 8.2, 0.0), (3.0, 2.4, 3.0), M3, 7, n_sides=6)
    # Twin articulated side mini-thruster pods (+/-X) with glowing emitter cores
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.8, 14.8, 0.0), (sx * 9.8, 15.6, 0.0), 1.4, 1.2, M2, 8)
        sc.sculpt_capsule((sx * 10.2, 15.6, -3.4), (sx * 10.2, 15.6, 3.8), 2.3, 1.9, M4, 9, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 10.2, 15.6, 4.2), (1.75, 1.75, 1.5), M3, 10)
        sc.sculpt_ellipsoid((sx * 10.2, 15.6, -3.8), (1.85, 1.85, 1.5), M3, 11)


def _build_starlight_prism_interceptor_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Starlight Prism Interceptor Drone: delta-wing astral fuselage, prism cockpit, under-wing lenses & twin rear thrusters."""
    sc.sculpt_capsule((0.0, 14.6, -7.8), (0.0, 14.6, 7.6), 2.8, 3.4, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Glowing magenta faceted cockpit prism, nose laser emitter & ventral prism core
    sc.add_faceted_gem((0.0, 17.8, 1.6), (2.7, 2.4, 4.0), M3, 2, n_sides=6)
    sc.add_crystal_prism((0.0, 14.4, 6.8), (0.0, 0.0, 1.0), 4.6, 1.85, M3, 3, n_sides=4)
    sc.add_faceted_gem((0.0, 11.4, 0.8), (2.8, 2.2, 3.4), M3, 4, n_sides=6)
    # Swept forward-angled delta star-alloy wings + under-wing lens cannons + rear mini-thrusters
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.6, 15.2, 1.2), (sx * 8.6, 17.4, -1.6), (sx * 12.6, 15.0, -4.4)]
        sc.add_spline_tube(wpts, [2.8, 2.4, 1.15], [1.45, 1.25, 0.65], M2, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        # Under-wing optical lens cannon + rear thruster nozzle
        sc.sculpt_capsule((sx * 6.4, 12.4, -4.4), (sx * 6.4, 12.2, 5.0), 1.65, 1.35, M4, 6, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 6.4, 12.2, 5.6), (1.7, 1.7, 1.5), M3, 7)
        sc.sculpt_ellipsoid((sx * 6.4, 12.4, -4.8), (1.85, 1.85, 1.5), M3, 8)
    # Twin canted dorsal stabilizer fins
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 2.6, 18.6, -5.8), (1.6, 4.8, 4.2), 0.4, M2, 9, rot_mat=rot_z(-sx * 20.0), top_scale=0.52)


def _build_acoustic_chord_swarmer_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Acoustic Chord Swarmer Drone: octagonal synth hull, 4 radial acoustic horn-thrusters & underslung sonic blasters."""
    sc.add_beveled_box((0.0, 14.6, 0.0), (10.4, 7.6, 10.4), 2.0, M1, 1, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 14.6, 0.0), 6.2, 1.2, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing front harmonic eye lens & rear chord emitter
    sc.add_faceted_gem((0.0, 15.0, 5.6), (3.4, 3.4, 2.2), M3, 3, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 15.0, -5.6), (2.6, 2.6, 1.8), M3, 4)
    # 4 radial star-alloy acoustic horn-thruster pods angled outward
    for ri in range(4):
        ra = ri * math.tau / 4.0 + math.pi / 4.0
        rx, rz = math.cos(ra) * 10.2, math.sin(ra) * 10.2
        sc.sculpt_capsule((0.0, 16.0, 0.0), (rx, 17.8, rz), 1.2, 1.0, M2, 5)
        sc.add_ring_torus((rx, 18.6, rz), 2.8, 0.9, M4, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((rx, 18.6, rz), (1.7, 1.5, 1.7), M3, 7)
    # Dorsal quartz tuning spire + twin underslung sonic blasters
    sc.sculpt_capsule((0.0, 18.6, 0.0), (0.0, 25.4, 0.0), 1.4, 0.9, M2, 8)
    sc.add_crystal_prism((0.0, 24.4, 0.0), (0.0, 1.0, 0.0), 4.8, 1.9, M3, 9, n_sides=4)
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 9.6, -1.6), (sx, 9.2, 5.2), 1.45, 1.2, M4, 10, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 9.2, 5.8), (1.55, 1.55, 1.5), M3, 11)


def _build_nebula_observatory_recon_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Observatory Recon Drone: domed astral saucer, giant brass telescope lens (+Z), gyro-ring & twin rear thrusters."""
    # Domed observatory saucer fuselage + equatorial golden gyro-ring
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (8.6, 4.6, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 0.0), 9.4, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    # Large forward brass-rimmed astronomical telescope lens cannon jutting along +Z
    sc.sculpt_capsule((0.0, 14.6, 4.4), (0.0, 14.6, 10.6), 3.1, 3.8, M2, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 14.6, 10.4), 3.9, 0.9, M4, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 14.6, 10.8), (3.2, 3.2, 2.2), M3, 5, n_sides=8)
    # Top observatory zenith dome & bottom nadir scanner crystal (vivid from TOP & LOW!)
    sc.add_faceted_gem((0.0, 20.0, 0.0), (4.2, 3.2, 4.2), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 9.8, 0.0), (3.8, 2.6, 3.8), M3, 7, n_sides=8)
    # Twin rear ion mini-thruster pods flanking -Z
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 14.2, -4.4), (sx, 14.2, -9.8), 2.1, 1.7, M4, 8, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 14.2, -10.2), (1.8, 1.8, 1.6), M3, 9)


def _build_celestial_bell_chime_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Celestial Bell-Chime Drone: sculpted golden-ivory bell hull, glowing clapper emitter below, top dish & side laser pods."""
    # Sculpted flaring celestial chime-bell dome body
    sc.sculpt_capsule((0.0, 21.0, 0.0), (0.0, 10.6, 0.0), 4.0, 7.6, M1, 1, flat_caps=True, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 10.8, 0.0), 7.8, 1.4, M2, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    # Giant blazing cyan acoustic clapper-lens hanging under the bell mouth (shines from FRT, SIDE & LOW!)
    sc.add_faceted_gem((0.0, 8.2, 0.0), (4.2, 4.2, 4.2), M3, 3, n_sides=8)
    # Dorsal tilted parabolic uplink dish & blazing collector spire (shines from TOP!)
    sc.add_ring_torus((0.0, 23.2, 0.0), 4.8, 1.1, M2, 4, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 24.4, 0.0), (3.2, 3.0, 3.2), M3, 5, n_sides=8)
    # Twin curved wing-baffle reflectors + forward-pointing side laser pods (+/-X)
    for sx in (-1.0, 1.0):
        bpts = [(sx * 6.4, 18.2, 0.0), (sx * 10.6, 15.8, -0.6), (sx * 9.8, 11.4, -0.6)]
        sc.add_spline_tube(bpts, [2.0, 2.2, 1.2], [1.4, 1.5, 0.85], M2, 6, n_rings=10, n_sides=8)
        sc.sculpt_capsule((sx * 7.8, 14.6, -2.0), (sx * 7.8, 14.6, 6.2), 1.5, 1.25, M4, 7, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 7.8, 14.6, 6.8), (1.7, 1.7, 1.6), M3, 8)
    # Front resonant jewel emblem on bell chest
    sc.add_faceted_gem((0.0, 15.6, 5.8), (2.8, 3.2, 1.8), M3, 9, n_sides=6)


def _build_symphony_satellite_laser_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Symphony Satellite Laser Drone: hexagonal orbital core, twin solar-optical wing arrays, top dish & prism laser."""
    sc.add_beveled_box((0.0, 14.8, 0.0), (8.6, 8.6, 9.2), 1.6, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Twin extended golden-framed optical solar reflector wing arrays (+/-X)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.2, 14.8, 0.0), (sx * 6.8, 14.8, 0.0), 1.35, 1.35, M2, 2)
        sc.add_beveled_box((sx * 10.2, 14.8, 0.0), (6.4, 9.4, 1.8), 0.45, M4, 3, rot_mat=rot_x(18.0), relief=RELIEF_NEMES_STRIPES)
        sc.add_beveled_box((sx * 10.2, 14.8, 0.0), (6.8, 2.0, 2.3), 0.35, M2, 4, rot_mat=rot_x(18.0))
        # Glowing violet wingtip stabilizer emitters
        sc.sculpt_ellipsoid((sx * 13.6, 14.8, 0.0), (1.5, 1.8, 1.5), M3, 5)
    # Forward stepped starlight prism laser cannon (+Z) + rear thruster ring (-Z)
    sc.sculpt_capsule((0.0, 14.6, 4.2), (0.0, 14.6, 9.8), 2.4, 1.8, M2, 6, flat_caps=True)
    sc.add_crystal_prism((0.0, 14.6, 8.8), (0.0, 0.0, 1.0), 4.8, 2.1, M3, 7, n_sides=6)
    sc.add_ring_torus((0.0, 14.6, -5.2), 3.4, 1.05, M3, 8, n_seg=16, n_sides=6)
    # Dorsal tilted golden parabolic uplink dish + ventral scanner prism
    sc.add_ring_torus((0.0, 21.8, -0.4), 4.6, 1.05, M2, 9, rot_mat=rot_x(64.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (2.9, 2.8, 2.9), M3, 10, n_sides=8)
    sc.add_faceted_gem((0.0, 9.8, 0.0), (3.0, 2.2, 3.0), M3, 11, n_sides=6)


# --- 3. ENGINEER RAILGUN SCULPTORS (ALL 7 BESPOKE & CLEARLY DISTINCT!) ---

def _build_spectral_prism_carbine_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Spectral Prism Carbine: indigo stock, triangular crystal refractor receiver & flared spectral prism hood."""
    sc.add_beveled_box((-2.4, 4.2, 0.0), (5.6, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(13.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 3.8, 0.0), 1.8, 1.45, M4, 2)
    # Triangular optical prism chamber receiver exposing a glowing cyan refractor core
    sc.add_beveled_box((0.0, 12.8, 0.0), (9.4, 8.6, 4.8), 1.3, M1, 3, relief=RELIEF_FLUTED_ARMOR, top_scale=0.72)
    sc.add_faceted_gem((0.0, 12.8, 2.8), (3.0, 3.0, 1.9), M3, 4, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, -2.8), (2.8, 2.8, 1.7), M3, 4, n_sides=6)
    # Parallel golden rail rods + central glowing beam + wide flared triangular spectral lens hood at muzzle!
    for sx in (-2.7, 2.7):
        sc.sculpt_capsule((sx, 16.8, 0.0), (sx, 29.8, 0.0), 1.15, 1.05, M2, 5)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.2, 0.0), 1.85, 1.5, M3, 6)
    sc.sculpt_capsule((0.0, 28.8, 0.0), (0.0, 34.4, 0.0), 2.5, 4.8, M2, 7, flat_caps=True)
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 4.4, 2.6, M3, 8, n_sides=3)


def _build_stardust_synth_launcher_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stardust Synth Launcher: protruding clockwork keyboard rack on -X, pitch wheel & twin violet-magenta rails."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.6, 7.8, 3.3), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 13.0, 0.0), (8.2, 9.2, 4.6), 1.1, M1, 3, relief=RELIEF_BROCADE)
    # Protruding clockwork synthesizer keyboard panel & ivory key-bars mounted along -X flank!
    sc.add_beveled_box((-5.6, 15.8, 0.0), (4.4, 11.4, 3.8), 0.65, M2, 4)
    for ki in range(4):
        ky = 11.6 + ki * 2.6
        sc.add_beveled_box((-7.6, ky, 1.4), (1.8, 1.5, 1.5), 0.25, M4, 5)
    # Twin stepped star-alloy frequency acceleration rails + blazing magenta wave-prism tip
    for sx in (-3.1, 3.1):
        sc.add_beveled_box((sx, 23.6, 0.0), (2.0, 13.6, 2.5), 0.45, M2, 6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.0, 0.0), 1.85, 1.45, M3, 7)
    sc.add_faceted_gem((0.0, 13.0, 2.7), (2.7, 2.9, 1.8), M3, 8, n_sides=8)
    sc.add_crystal_prism((0.0, 29.6, 0.0), (0.0, 1.0, 0.0), 6.8, 2.8, M3, 9, n_sides=6)


def _build_astral_telescope_sniper_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Astral Telescope Sniper: extended stepped observatory telescope (+X), equatorial dial (-X) & precision rails."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.4, 8.0, 3.2), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-4.8, 8.6, 0.0), (-7.8, 4.0, 0.0), 1.75, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (7.0, 9.2, 4.2), 1.0, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Extended stepped golden astronomical refractor telescope mounted proudly along +X!
    sc.sculpt_capsule((5.4, 9.8, 0.0), (5.4, 24.0, 0.0), 1.55, 2.4, M2, 4, flat_caps=True)
    for sy in (13.6, 18.8):
        sc.add_ring_torus((5.4, sy, 0.0), 2.2, 0.55, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((5.4, 24.6, 0.0), (2.3, 1.5, 2.3), M3, 6)
    # Equatorial setting-circle ring protruding on -X flank
    sc.add_ring_torus((-5.2, 15.6, 0.0), 3.4, 0.9, M2, 7, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.2, 15.6, 0.0), (2.1, 2.1, 2.0), M3, 8)
    # Long precision twin-rail barrel with glowing golden star-beam channel
    for sx in (-2.3, 2.3):
        sc.add_beveled_box((sx, 25.4, 0.0), (1.55, 17.6, 2.2), 0.4, M2, 9)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 34.4, 0.0), 1.55, 1.15, M3, 10)
    sc.add_crystal_prism((0.0, 33.2, 0.0), (0.0, 1.0, 0.0), 4.4, 2.0, M3, 11, n_sides=6)


def _build_harmonic_organ_cannon_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Harmonic Organ Cannon: stepped cluster of 5 graduated acoustic organ pipes shrouding a blazing amber resonator."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.6, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.2, 0.0), (8.6, 7.8, 4.8), 1.1, M1, 3, relief=RELIEF_BROCADE)
    # 5 graduated golden acoustic organ-pipe shrouds stepping symmetrically along +/-X!
    for sx, top_y in [(-4.8, 25.4), (-2.4, 29.2), (0.0, 32.6), (2.4, 29.2), (4.8, 25.4)]:
        sc.sculpt_capsule((sx, 15.6, 0.0), (sx, top_y, 0.0), 1.45, 1.35, M2 if sx != 0.0 else M1, 4, flat_caps=True)
        sc.sculpt_ellipsoid((sx, top_y + 0.5, 0.0), (1.25, 1.25, 1.25), M3, 5)
    # Glowing supernova-amber acoustic chamber belt + apex resonance prism
    sc.add_ring_torus((0.0, 20.6, 0.0), 5.6, 1.2, M3, 6, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 24.4, 0.0), 4.2, 0.9, M2, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 4.6, 2.2, M3, 8, n_sides=6)


def _build_constellation_diode_lance_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Constellation Diode Lance: twin parallel glowing emerald quartz-diode tubes & tapered star-spire lance barrel."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.6, 7.8, 3.4), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 13.0, 0.0), (7.6, 9.6, 4.6), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Twin parallel glowing emerald quartz-diode condenser cylinders on +/-X of receiver
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 11.4, 0.0), (sx, 21.8, 0.0), 2.15, 2.15, M3, 4, flat_caps=True)
        for ry in (13.4, 19.6):
            sc.add_ring_torus((sx, ry, 0.0), 2.45, 0.58, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Tapered star-alloy lance barrel ringed by 3 focusing hoops + tall faceted emerald prism tip
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 31.8, 0.0), 2.6, 1.35, M2, 6, flat_caps=True)
    for ri in range(3):
        sc.add_ring_torus((0.0, 21.6 + ri * 3.8, 0.0), 3.6 - ri * 0.55, 0.72, M1, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 30.8, 0.0), (0.0, 1.0, 0.0), 6.2, 2.4, M3, 8, n_sides=4)


def _build_nebula_diffraction_gauss_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Diffraction Gauss Rifle: wide tilted holographic diffraction ring near muzzle with 4 prism mirror arms."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.6, 9.2, 4.8), 1.15, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.6, 2.9), (2.7, 2.9, 1.8), M3, 4, n_sides=8)
    for sx in (-2.8, 2.8):
        sc.add_beveled_box((sx, 23.4, 0.0), (1.9, 14.2, 2.4), 0.45, M2, 5)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 33.0, 0.0), 1.7, 1.3, M3, 6)
    # Wide tilted golden diffraction-grating ring + 4 angled corner mirror crystals!
    sc.add_ring_torus((0.0, 28.4, 0.0), 6.6, 1.3, M2, 7, rot_mat=rot_x(82.0), n_seg=20, n_sides=8)
    for vi in range(4):
        va = vi * math.tau / 4.0 + math.pi / 4.0
        mx, mz = math.cos(va) * 6.8, math.sin(va) * 6.8
        sc.add_beveled_box((mx, 28.8, mz), (2.8, 2.6, 2.0), 0.4, M1, 8, rot_mat=rot_y(-math.degrees(va)))
        sc.sculpt_ellipsoid((mx * 0.85, 29.4, mz * 0.85), (1.4, 1.4, 1.4), M3, 9)
    sc.add_faceted_gem((0.0, 33.4, 0.0), (2.8, 3.0, 2.8), M3, 10, n_sides=8)


def _build_orpheus_overture_cannon_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Orpheus Overture Cannon: sweeping golden harp-wing shrouds & blazing cyan celestial prism halo."""
    sc.add_beveled_box((-2.4, 4.4, 0.0), (6.2, 8.2, 3.6), 0.95, M4, 1, rot_mat=rot_z(13.0))
    sc.sculpt_capsule((-5.4, 8.8, 0.0), (-8.6, 4.0, 0.0), 1.9, 1.55, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (10.0, 9.6, 5.4), 1.25, M1, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.8, 3.2), (3.1, 3.3, 2.0), M3, 4, n_sides=8)
    # Sweeping curved golden celestial harp-wing recoil shrouds flaring off both flanks (+/-X)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.8, 15.2, 0.0), (sx * 9.4, 21.0, 0.0), (sx * 8.2, 28.4, 0.0)]
        sc.add_spline_tube(wpts, [2.6, 2.3, 1.1], [1.7, 1.5, 0.8], M2, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8)
        sc.sculpt_capsule((sx * 4.4, 18.6, 0.0), (sx * 8.4, 21.8, 0.0), 0.9, 0.8, M3, 6)
    # Grand star-alloy barrel + tilted glowing cyan prism halo at muzzle!
    sc.sculpt_capsule((0.0, 16.6, 0.0), (0.0, 29.8, 0.0), 2.75, 2.4, M1, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 16.8, 2.2), (0.0, 29.6, 2.2), 1.4, 1.2, M3, 8)
    sc.add_ring_torus((0.0, 31.2, 0.0), 5.6, 1.35, M3, 9, rot_mat=rot_x(28.0), n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 31.2, 0.0), 6.2, 1.0, M2, 10, rot_mat=rot_x(80.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 31.4, 0.0), (3.4, 3.6, 3.4), M3, 11, n_sides=8)


# --- 4. ENGINEER TESLA / HARMONIC-ARC SCULPTORS (ALL 6 BESPOKE!) ---

def _build_quartz_diode_emitter_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Quartz Diode Arc Emitter: star-alloy transformer box, stepped quartz crystal spire & 3 tilted refractive rings."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.2, 9.8, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.8, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.4), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    sc.add_faceted_gem((0.0, 12.2, -3.4), (2.6, 2.6, 1.6), M3, 3, n_sides=8)
    # Central quartz-crystal diode column + 3 tilted golden focusing rings
    sc.add_crystal_prism((0.0, 15.6, 0.0), (0.0, 1.0, 0.0), 19.2, 2.5, M3, 4, n_sides=6, tip_frac=0.38)
    for ri in range(3):
        ry = 18.6 + ri * 4.0
        rr = 5.6 - ri * 1.0
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.0, M2 if ri % 2 == 0 else M1, 5, rot_mat=rot_x(78.0) @ rot_z(14.0 if ri % 2 == 0 else -14.0), n_seg=16, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 2.4, 24.4, 0.0), (sx * 5.8, 30.8, 0.0), 1.05, 0.75, M2, 6)
        sc.sculpt_ellipsoid((sx * 6.0, 31.2, 0.0), (1.5, 1.5, 1.5), M3, 7)


def _build_acoustic_bell_inductor_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Acoustic Bell Inductor: arched cross-yoke suspending 3 tiered flared celestial chime-bells with golden arc clappers."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.6, 7.6, 5.4), 1.2, M1, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.2, 3.2), (2.8, 2.9, 1.8), M3, 3, n_sides=6)
    # Central riser & arched bell-yoke supporting 3 flared golden chime bells
    sc.sculpt_capsule((0.0, 15.8, 0.0), (0.0, 26.8, 0.0), 1.85, 1.45, M2, 4)
    sc.sculpt_capsule((-7.2, 23.0, 0.0), (7.2, 23.0, 0.0), 1.3, 1.3, M2, 5)
    # Center tall upward bell + twin angled side bells, each housing a blazing golden plasma clapper!
    sc.sculpt_capsule((0.0, 26.0, 0.0), (0.0, 31.4, 0.0), 2.2, 3.9, M2, 6, flat_caps=True)
    sc.add_faceted_gem((0.0, 32.0, 0.0), (3.1, 3.3, 3.1), M3, 7, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.6, 22.8, 0.0), (sx * 8.4, 27.6, 0.0), 1.6, 3.0, M1, 8, flat_caps=True)
        sc.add_faceted_gem((sx * 8.8, 28.4, 0.0), (2.4, 2.4, 2.4), M3, 9, n_sides=6)


def _build_nebula_capacitor_rack_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Capacitor Rack: gothic-astral lantern cradle framing twin tall glowing violet Leyden tubes & apex arch."""
    sc.sculpt_capsule((-2.6, 2.2, 0.0), (-0.8, 9.4, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 10.6, 0.0), (13.6, 3.6, 5.4), 0.85, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 24.2, 0.0), (13.2, 2.6, 4.8), 0.7, M2, 3)
    # Twin upright glowing violet stardust-capacitor cylinders banded in gold filigree
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 12.2, 0.0), (sx, 23.0, 0.0), 2.85, 2.85, M3, 4, flat_caps=True)
        for ry in (14.4, 17.8, 21.0):
            sc.add_ring_torus((sx, ry, 0.0), 3.15, 0.62, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx, 26.0, 0.0), (1.9, 1.8, 1.9), M2, 6)
        apts = [(sx, 26.2, 0.0), (sx * 0.62, 30.6, 0.0), (0.0, 31.4, 0.0)]
        sc.add_spline_tube(apts, [1.25, 1.15, 1.0], [1.1, 1.0, 0.9], M2, 7, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 12.2, 0.0), (0.0, 29.8, 0.0), 1.45, 1.25, M4, 8)
    sc.add_faceted_gem((0.0, 31.8, 0.0), (3.5, 3.8, 3.5), M3, 9, n_sides=8)


def _build_harmonic_pipe_resonator_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Harmonic Pipe Resonator: twin parallel acoustic resonator towers bridged by crackling magenta wave arcs."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (11.6, 7.2, 5.4), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.4, 3.3), (2.9, 3.0, 1.8), M3, 3, n_sides=8)
    # Twin parallel golden-banded acoustic pipe towers
    for sx in (-4.2, 4.2):
        sc.sculpt_capsule((sx, 15.8, 0.0), (sx, 29.8, 0.0), 1.85, 1.45, M2, 4, flat_caps=True)
        for ry in (18.8, 22.8, 26.8):
            sc.add_ring_torus((sx, ry, 0.0), 2.65, 0.72, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 31.0, 0.0), (2.4, 2.6, 2.4), M3, 6, n_sides=6)
    # Twin crackling horizontal magenta harmonic plasma waves leaping across the towers!
    for ay in (20.8, 27.2):
        zpts = [(-3.8, ay, 0.4), (-1.2, ay + 1.6, 0.4), (1.4, ay - 1.4, 0.4), (3.8, ay, 0.4)]
        sc.add_spline_tube(zpts, [1.3, 1.4, 1.4, 1.3], [1.0, 1.05, 1.05, 1.0], M3, 7, n_rings=10, n_sides=6)


def _build_starlight_parabolic_mirror_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Starlight Parabolic Mirror Gun: deep silver-indigo observatory mirror dish with tripod focal-prism emitter."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.4, 7.6, 5.4), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.3), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    # Wide tilted concave astronomical parabolic dish + 3 tripod focal rods holding blazing emerald prism!
    sc.add_ring_torus((0.0, 20.0, 0.0), 7.8, 1.65, M2, 4, rot_mat=rot_x(72.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 23.6, 0.0), 5.6, 1.15, M3, 5, rot_mat=rot_x(72.0), n_seg=18, n_sides=6)
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(sa) * 7.0, 19.6, math.sin(sa) * 4.4), (0.0, 29.2, 0.0), 1.15, 0.85, M2, 6)
    sc.add_faceted_gem((0.0, 29.6, 0.0), (4.4, 4.8, 4.4), M3, 7, n_sides=8)


def _build_orpheus_crescent_choir_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Orpheus Crescent Choir Arc: circular astral-ring generator + twin sweeping golden crescent choir horns."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    # Circular star-chart resonator housing with glowing cyan core on both faces
    sc.add_ring_torus((0.0, 13.8, 0.0), 5.6, 1.65, M2, 2, n_seg=20, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (4.6, 4.6, 3.0), M3, 3)
    # Twin dramatic sweeping golden astral crescent choir arcs embracing a hovering prism gem
    for sx in (-1.0, 1.0):
        fpts = [(sx * 3.6, 17.6, 0.0), (sx * 8.8, 23.6, 0.0), (sx * 7.8, 30.2, 0.0), (sx * 3.6, 34.0, 0.0)]
        sc.add_spline_tube(fpts, [2.35, 2.15, 1.55, 0.85], [1.65, 1.45, 1.1, 0.55], M2, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=8)
        sc.add_faceted_gem((sx * 3.8, 33.8, 0.0), (1.9, 1.9, 1.9), M3, 5, n_sides=6)
    z1 = [(-6.6, 24.4, 0.5), (-2.0, 26.4, 0.5), (2.2, 23.0, 0.5), (6.6, 24.8, 0.5)]
    sc.add_spline_tube(z1, [1.25, 1.35, 1.35, 1.25], [1.0, 1.05, 1.05, 1.0], M3, 6, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 26.8, 0.0), (3.4, 3.8, 3.4), M3, 7, n_sides=8)


# --- 5. ENGINEER WRENCH SCULPTORS (ALL 6 DISTINCT — STRICTLY NO TUNING-FORK WRENCH!) ---

def _build_spectral_lens_spanner_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Spectral Lens Spanner: curved S-neck star-alloy shaft, stylus pommel, crescent jaw & glowing jeweler's lens lug."""
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 11.4, 0.0), 2.25, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 4.4, 0.0), (0.0, -1.0, 0.0), 4.0, 2.2, M2, 2, n_sides=6)
    spts = [(0.0, 10.6, 0.0), (-2.2, 16.4, 0.0), (1.4, 22.6, 0.0)]
    sc.add_spline_tube(spts, [2.4, 2.5, 2.6], [1.85, 1.9, 2.0], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    # Glowing side jeweler's magnifying lens lug protruding off -X
    sc.add_ring_torus((-5.0, 16.4, 0.0), 3.1, 0.95, M2, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.0, 16.4, 0.0), (2.4, 2.4, 2.2), M3, 5)
    # Bold crescent open spanner jaw gripping a glowing cyan optical nut crystal
    sc.add_ring_torus((1.6, 27.6, 0.0), 6.2, 1.9, M2, 6, arc_rad=math.pi * 1.48, start_rad=0.65, n_seg=18, n_sides=8)
    sc.add_faceted_gem((1.6, 27.6, 0.0), (3.2, 3.2, 3.3), M3, 7, n_sides=6)


def _build_star_alloy_hex_key_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Star-Alloy Hex Socket Wrench: fluted shaft topped by a 6-pointed star-lugged hex socket & blazing golden prism."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.6, 0.0), 2.35, 2.2, M4, 1)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.2, 2.8), M2, 2)
    sc.add_beveled_box((0.0, 15.2, 0.0), (4.6, 12.6, 3.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sz in (-1.9, 1.9):
        sc.sculpt_capsule((0.0, 10.8, sz), (0.0, 19.6, sz), 1.0, 1.0, M3, 4)
    # Hexagonal star-alloy socket ring with 6 crisp golden star-point lugs radiating outward!
    sc.add_ring_torus((0.0, 25.4, 0.0), 5.6, 1.75, M2, 5, n_seg=18, n_sides=8)
    for bi in range(6):
        ba = bi * math.tau / 6.0
        sc.add_crystal_prism((math.cos(ba) * 5.2, 25.4 + math.sin(ba) * 5.2, 0.0), (math.cos(ba), math.sin(ba), 0.0), 4.8, 1.75, M1 if bi % 2 == 0 else M2, 6 + bi, n_sides=4)
    sc.add_faceted_gem((0.0, 25.4, 0.0), (4.0, 4.0, 3.8), M3, 12, n_sides=8)


def _build_harmonic_caliper_ratchet_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Harmonic Caliper Ratchet: graduated ruler beam, circular magenta frequency dial (-X) & vernier clamp jaws (+X)."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.4, 0.0), 2.35, 2.2, M4, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 3.1, 1.0, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 16.4, 0.0), (4.8, 15.8, 3.8), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Protruding circular rose-gold frequency dial on -X flank with blazing magenta core
    sc.add_ring_torus((-5.0, 16.4, 0.0), 3.8, 1.15, M2, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.0, 16.4, 0.0), (3.1, 3.1, 2.6), M3, 5)
    # Upper fixed caliper jaw + lower sliding vernier jaw projecting to +X
    sc.add_beveled_box((3.2, 27.0, 0.0), (11.0, 4.2, 4.0), 0.75, M2, 6)
    sc.add_beveled_box((7.2, 24.0, 0.0), (3.2, 4.8, 3.8), 0.65, M2, 7)
    sc.add_beveled_box((2.6, 19.6, 0.0), (9.4, 3.4, 3.8), 0.7, M1, 8)
    sc.add_faceted_gem((0.0, 27.0, 0.0), (2.9, 2.9, 3.4), M3, 9, n_sides=6)


def _build_astrolabe_gear_ratchet_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Astrolabe Gear Ratchet: enclosed circular planetary-gear wheel head, glowing violet halo & 4 star-tooth lugs."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.6, 0.0), 2.4, 2.2, M4, 1)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.3, 2.8), M2, 2)
    sc.add_beveled_box((0.0, 14.8, 0.0), (5.0, 11.4, 3.8), 0.9, M1, 3, relief=RELIEF_BROCADE)
    for sz in (-2.0, 2.0):
        sc.sculpt_capsule((0.0, 11.0, sz), (0.0, 18.8, sz), 1.05, 1.05, M3, 4)
    # Enclosed circular gilded astrolabe planetary-gear ratchet wheel + blazing violet rim & core!
    sc.sculpt_ellipsoid((0.0, 25.4, 0.0), (6.6, 6.6, 3.8), M2, 5, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 25.4, 0.0), 7.2, 1.45, M3, 6, n_seg=20, n_sides=8)
    for fi in range(4):
        fa = fi * math.tau / 4.0 + math.pi / 4.0
        sc.add_beveled_box((math.cos(fa) * 8.6, 25.4 + math.sin(fa) * 8.6, 0.0), (3.4, 2.2, 3.4), 0.45, M4, 7, rot_mat=rot_z(math.degrees(fa)))
    sc.add_faceted_gem((0.0, 25.4, 0.0), (4.4, 4.4, 5.2), M3, 8, n_sides=8)


def _build_observatory_mallet_spanner_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Observatory Mallet-Spanner: asymmetrical T-head tool — hexagonal alignment mallet (-X) & twin open jaws (+X)."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 22.8, 0.0), 2.2, 2.35, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.4, 0.0), 3.2, 1.05, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 25.2, 0.0), (8.2, 7.2, 5.2), 1.15, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Weighted hexagonal prism-alignment mallet head projecting to -X
    sc.sculpt_capsule((-3.6, 25.2, 0.0), (-9.8, 25.2, 0.0), 3.1, 3.8, M2, 4, flat_caps=True)
    # Heavy open twin-prong spanner jaws projecting to +X
    sc.add_beveled_box((6.2, 28.0, 0.0), (7.6, 2.8, 4.2), 0.6, M2, 5, rot_mat=rot_z(10.0))
    sc.add_beveled_box((6.2, 22.4, 0.0), (7.6, 2.8, 4.2), 0.6, M2, 6, rot_mat=rot_z(-10.0))
    sc.add_faceted_gem((0.0, 25.2, 0.0), (3.4, 3.6, 4.8), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 28.6, 0.0), (0.0, 1.0, 0.0), 4.6, 2.1, M3, 8, n_sides=4)


def _build_orpheus_prism_calibrator_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Orpheus Prism Calibrator Wrench: sweeping astronomical sextant-arc clamp & blazing cyan star-prism (NOT a tuning fork!)."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.35, 2.2, M4, 1)
    sc.add_faceted_gem((0.0, 2.2, 0.0), (2.9, 2.7, 2.8), M3, 2, n_sides=6)
    sc.add_beveled_box((0.0, 14.8, 0.0), (5.0, 11.2, 3.8), 0.9, M1, 3, relief=RELIEF_BROCADE)
    # Wide sweeping golden astronomical sextant quadrant arc spanning across the wrench head!
    sc.add_ring_torus((0.0, 21.0, 0.0), 10.2, 1.65, M2, 4, arc_rad=math.pi * 0.78, start_rad=math.pi * 0.11, n_seg=18, n_sides=8)
    # Diagonal radial sextant index arms connecting collar to the graduated arc
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 20.6, 0.0), (sx * 8.6, 26.8, 0.0), 1.4, 1.2, M2, 5)
    # Central vernier clamp ring + glowing cyan faceted calibration crystal crowning the sextant head
    sc.add_ring_torus((0.0, 26.0, 0.0), 4.6, 1.15, M1, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 26.0, 0.0), (3.8, 3.8, 4.4), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 30.8, 0.0), (0.0, 1.0, 0.0), 4.8, 2.0, M3, 8, n_sides=4)


# --- 6. ENGINEER MINE SCULPTORS (ALL 6 BESPOKE, per_band_emi >= 45 — NO METRONOMES, NO GRAMOPHONES, NO MASKS!) ---

def _build_prism_refraction_pod_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Prism Refraction Pod Mine: tri-footed optical drum, thick blazing cyan equatorial prism belt & top/bottom lenses."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.4, 2.4, math.sin(la) * 8.4), (math.cos(la) * 4.6, 8.0, math.sin(la) * 4.6), 1.85, 2.05, M4, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (14.4, 10.4, 14.4), 2.3, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 8.2, 0.0), 7.8, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 15.8, 0.0), 7.8, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Thick glowing cyan equatorial refraction belt + 4 collimator lens shutters
    sc.add_ring_torus((0.0, 12.0, 0.0), 8.2, 1.9, M3, 5, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    for si in range(4):
        ang = si * math.tau / 4.0 + math.pi / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_beveled_box((dx * 8.8, 12.0, dz * 8.8), (3.4, 3.2, 3.4), 0.55, M2, 6, rot_mat=rot_y(-math.degrees(ang)))
        sc.sculpt_ellipsoid((dx * 10.6, 12.0, dz * 10.6), (1.85, 1.85, 1.85), M3, 7)
    sc.add_faceted_gem((0.0, 19.6, 0.0), (5.0, 3.8, 5.0), M3, 8, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 6.0, 0.0), (4.6, 2.2, 4.6), M3, 9)


def _build_nebula_sonar_buoy_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Sonar Buoy Mine: faceted octahedral buoy, thick magenta resonance belt, 4 acoustic ports & twin polar gems."""
    sc.add_faceted_gem((0.0, 14.0, 0.0), (8.4, 8.8, 8.4), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 1.95, M3, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    for si in range(4):
        ang = si * math.tau / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_beveled_box((dx * 9.8, 14.0, dz * 9.8), (3.8, 3.8, 3.8), 0.65, M2, 3)
        sc.sculpt_ellipsoid((dx * 11.4, 14.0, dz * 11.4), (1.85, 1.85, 1.85), M3, 4)
    sc.add_ring_torus((0.0, 20.4, 0.0), 4.2, 1.05, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (4.5, 3.9, 4.5), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 5.2, 0.0), (4.3, 3.5, 4.3), M3, 7, n_sides=8)


def _build_starlight_shrapnel_disc_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Starlight Shrapnel Disc Mine: hexagonal diffraction disc, dual golden plasma rings, 6 star-prism fins & central core."""
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 2.2, M1, 1, rot_mat=rot_x(90.0), n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 16.4, 0.0), 7.6, 1.7, M3, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 11.6, 0.0), 7.6, 1.7, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for bi in range(6):
        ba = bi * math.tau / 6.0 + 0.25
        dx, dz = math.cos(ba), math.sin(ba)
        sc.add_beveled_box((dx * 9.8, 14.0, dz * 9.8), (4.2, 2.8, 1.8), 0.4, M2, 4 + bi, rot_mat=rot_y(-math.degrees(ba)) @ rot_x(26.0))
    sc.add_faceted_gem((0.0, 14.0, 0.0), (5.4, 7.0, 5.4), M3, 10, n_sides=8)


def _build_quartz_diode_charge_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Quartz Diode Charge Mine: tilted horizontal exposed violet quartz-diode cylinder in golden cage & polar gems."""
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
    sc.add_faceted_gem((0.0, 23.2, 0.0), (2.9, 2.7, 2.9), M3, 7, n_sides=6)


def _build_harmonic_tesseract_cube_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Harmonic Tesseract Cube Mine: tilted chamfered star-alloy cube with 6 blazing emerald faces & twin gyro-hoops."""
    rm = rot_y(24.0) @ rot_x(18.0) @ rot_z(12.0)
    sc.add_beveled_box((0.0, 14.0, 0.0), (13.6, 13.6, 13.6), 2.2, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    for axis in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        av = rm @ (axis[0] * 6.8, axis[1] * 6.8, axis[2] * 6.8)
        sc.add_faceted_gem((float(av[0]), 14.0 + float(av[1]), float(av[2])), (4.3, 4.3, 4.3), M3, 2, rot_mat=rm, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 0.0), 10.2, 1.25, M2, 3, rot_mat=rot_x(62.0) @ rot_y(20.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 0.0), 10.0, 1.1, M4, 4, rot_mat=rot_x(-36.0) @ rot_y(-28.0), n_seg=20, n_sides=6)


def _build_orpheus_supernova_core_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Orpheus Supernova Core Mine: armored tri-wing sphere with blazing cyan equator, fin strips & polar domes."""
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.6, 7.6, 7.6), M1, 1, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.2, 2.0, M3, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 16.8, 0.0), 7.2, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.2, 0.0), 7.2, 1.0, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for fi in range(3):
        fa = fi * math.tau / 3.0 + 0.40
        dx, dz = math.cos(fa), math.sin(fa)
        sc.add_beveled_box((dx * 9.0, 14.0, dz * 9.0), (5.0, 9.6, 2.0), 0.5, M2, 5 + fi, rot_mat=rot_y(-math.degrees(fa)), top_scale=0.62)
        sc.sculpt_capsule((dx * 10.6, 10.4, dz * 10.6), (dx * 10.2, 17.6, dz * 10.2), 1.2, 1.05, M3, 8)
    sc.add_faceted_gem((0.0, 21.8, 0.0), (4.7, 3.9, 4.7), M3, 9, n_sides=8)
    sc.add_faceted_gem((0.0, 6.2, 0.0), (4.5, 3.7, 4.5), M3, 10, n_sides=8)


# --- 7. ENGINEER DRILL & PICKAXE SCULPTORS (ALL 4 BESPOKE!) ---

def _build_spectral_quartz_auger_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Spectral Quartz Auger Drill: star-alloy rotary motor housing, 3 tilted prism fins & spiral cyan quartz auger cone."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 11.0, 0.0), 2.5, 3.3, M4, 1)
    sc.add_beveled_box((0.0, 13.0, 0.0), (9.4, 7.8, 7.2), 1.4, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # 3 prominent angled star-alloy cooling fins around motor collar
    for vi in range(3):
        va = vi * math.tau / 3.0 + 0.35
        sc.add_beveled_box((math.cos(va) * 6.4, 15.8, math.sin(va) * 6.4), (4.4, 2.4, 1.6), 0.4, M2, 3, rot_mat=rot_y(-math.degrees(va)) @ rot_x(24.0))
    sc.add_faceted_gem((0.0, 13.0, 4.0), (2.8, 2.8, 1.9), M3, 4, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, -4.0), (2.5, 2.5, 1.7), M3, 4, n_sides=6)
    # Tapered golden rotary auger cone + glowing cyan helical quartz cutting spirals
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 33.8, 0.0), 4.2, 0.75, M2, 5, flat_caps=False)
    for fi in range(5):
        t = (fi + 0.45) / 5.0
        y = 17.6 + t * 14.0
        rad = 4.2 * (1.0 - t * 0.72)
        sc.add_ring_torus((0.0, y, 0.0), rad, 0.95, M3 if fi % 2 == 0 else M1, 6, rot_mat=rot_x(76.0) @ rot_z(20.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 4.4, 1.65, M3, 7, n_sides=4)


def _build_star_alloy_breaker_pickaxe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Star-Alloy Breaker Pickaxe: fluted indigo shaft, star-ring pommel & sweeping twin crescent star-alloy flukes."""
    sc.sculpt_capsule((0.0, 3.6, 0.0), (0.0, 30.2, 0.0), 1.9, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.4, 1.15, M2, 2, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 26.8, 0.0), (5.2, 4.6, 4.2), M2, 3, relief=RELIEF_BROCADE)
    pts = [(-13.4, 21.4, 0.0), (-6.8, 27.6, 0.0), (0.0, 29.2, 0.0), (6.8, 27.6, 0.0), (13.4, 21.4, 0.0)]
    sc.add_spline_tube(pts, [1.4, 3.1, 3.6, 3.1, 1.4], [1.1, 2.1, 2.5, 2.1, 1.1], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=10)
    sc.add_faceted_gem((0.0, 27.0, 0.0), (3.4, 3.6, 4.6), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 29.8, 0.0), (0.0, 1.0, 0.0), 5.4, 2.4, M3, 6, n_sides=4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 27.6, 2.1), (sx * 10.6, 23.8, 1.6), 1.25, 0.95, M3, 7)
        sc.sculpt_capsule((sx * 4.4, 27.6, -2.1), (sx * 10.6, 23.8, -1.6), 1.25, 0.95, M3, 7)
        sc.add_crystal_prism((sx * 11.4, 23.0, 0.0), (sx * 0.78, -0.62, 0.0), 4.2, 1.65, M3, 8, n_sides=4)


def _build_harmonic_twin_resonator_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Harmonic Twin-Resonator Drill: wide dual-chamber acoustic housing & twin counter-rotating helical star-cones."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.8, 8.0, 6.6), 1.4, M1, 2, relief=RELIEF_BROCADE)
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


def _build_nebula_prism_cutter_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Prism Cutter Drill: observatory gimbal housing, 3 tilted golden focusing rings & towering violet prism bit."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 11.0, 0.0), 2.5, 3.3, M4, 1)
    sc.add_beveled_box((0.0, 13.0, 0.0), (10.6, 8.2, 6.8), 1.4, M1, 2, relief=RELIEF_FLUTED_ARMOR, top_scale=0.82)
    sc.add_faceted_gem((0.0, 13.0, 3.8), (3.0, 3.0, 1.9), M3, 3, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 17.6, 4.3, M3, 4, n_sides=6, tip_frac=0.60)
    for ri in range(3):
        ry = 18.8 + ri * 4.4
        rr = 5.6 - ri * 1.15
        sc.add_ring_torus((0.0, ry, 0.0), rr, 0.98, M2 if ri % 2 == 0 else M1, 5 + ri, rot_mat=rot_x(78.0) @ rot_z(16.0 if ri % 2 == 0 else -16.0), n_seg=16, n_sides=6)


# --- 8. MELEE SCULPTORS (ALL 4 BESPOKE STAR-ALLOY & NEBULA BLADES!) ---

def _build_star_alloy_prism_saber(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Star-Alloy Prism Saber: golden astral knuckle-bow D-guard, star pommel & sweeping curved prismatic saber blade."""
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


def _build_nebula_harmonic_greatsword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Harmonic Greatsword: twin circular golden acoustic resonator rings in crossguard & fluted astral broadsword."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.8, 1.95, M4, 1)
    sc.add_ring_torus((0.0, 2.0, 0.0), 3.1, 1.05, M2, 2, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 10.6, 0.0), (15.2, 4.0, 4.4), 0.9, M2, 3, relief=RELIEF_BROCADE)
    for sx in (-6.6, 6.6):
        sc.add_ring_torus((sx, 11.4, 0.0), 3.4, 1.05, M1, 4, n_seg=16, n_sides=6)
        sc.add_faceted_gem((sx, 11.4, 0.0), (2.4, 2.4, 2.8), M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 10.8, 0.0), (2.9, 3.2, 3.3), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 10.8, 0.0), (0.0, 36.4, 0.0), 5.9, 1.95, M1, M3, M2, part_id=7, guard_span=1.65)
    for si in range(3):
        sy = 16.4 + si * 5.2
        sc.add_crystal_prism((0.0, sy, 1.65), (0.0, 0.94, 0.34), 3.8, 1.55, M3, 8 + si, n_sides=4)


def _build_constellation_star_glaive(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Constellation Star Halberd: tall fluted shaft, crescent star-axe blade (+X), comet counter-fin (-X) & prism pike."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 28.0, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.2, 0.0), 2.9, 1.0, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 25.0, 0.0), (6.4, 6.8, 4.4), 1.0, M2, 3, relief=RELIEF_BROCADE)
    apts = [(2.6, 29.6, 0.0), (8.4, 27.6, 0.0), (10.6, 22.8, 0.0), (7.6, 17.8, 0.0), (2.4, 19.6, 0.0)]
    sc.add_spline_tube(apts, [2.6, 3.8, 4.2, 3.4, 2.4], [1.45, 1.85, 1.95, 1.65, 1.35], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=8)
    epts = [(8.4, 27.8, 0.0), (11.2, 22.8, 0.0), (8.0, 17.6, 0.0)]
    sc.add_spline_tube(epts, [1.55, 1.85, 1.45], [1.1, 1.25, 1.0], M3, 5, n_rings=12, n_sides=6)
    fpts = [(-2.4, 26.2, 0.0), (-7.8, 25.4, 0.0), (-10.2, 21.8, 0.0)]
    sc.add_spline_tube(fpts, [2.2, 1.9, 0.95], [1.5, 1.3, 0.68], M2, 6, n_rings=10, n_sides=8)
    sc.add_faceted_gem((0.0, 25.0, 0.0), (3.1, 3.3, 3.6), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 27.6, 0.0), (0.0, 1.0, 0.0), 9.4, 2.7, M3, 8, n_sides=4)


def _build_orpheus_astral_finale_sword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Orpheus Astral Finale Sword: soaring golden celestial harp-wing guard, astral ring & blazing magenta spine."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.4, 0.0), 1.8, 1.95, M4, 1)
    sc.add_faceted_gem((0.0, 1.6, 0.0), (2.9, 2.7, 2.8), M3, 2, n_sides=8)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.4, 9.8, 0.0), (sx * 8.4, 11.6, 0.0), (sx * 10.6, 18.2, 0.0)]
        sc.add_spline_tube(wpts, [2.45, 2.05, 0.95], [1.7, 1.45, 0.72], M2, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 4.8, 1.25, M2, 4, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (3.2, 3.4, 3.4), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 10.4, 0.0), (0.0, 36.8, 0.0), 6.1, 2.0, M1, M3, M2, part_id=6, guard_span=1.7)


# --- 9. RANGER SCULPTORS (ALL 4 BESPOKE PRISM LONGBOW, HARMONIC ARBALEST, STARLIGHT SNIPER & COMPOUND!) ---

def _build_spectral_prism_longbow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Spectral Prism Longbow: recurved indigo-gold limbs, faceted crystal limb tips, optical riser & starlight arrow."""
    pts = [(-3.4, 2.8, 0.0), (7.8, 10.4, 0.0), (10.8, 18.5, 0.0), (7.8, 26.6, 0.0), (-3.4, 34.2, 0.0)]
    sc.add_spline_tube(pts, [2.4, 3.4, 3.9, 3.4, 2.4], [1.85, 2.5, 2.9, 2.5, 1.85], M1, 1, relief=RELIEF_BROCADE, n_rings=22, n_sides=10)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((6.6, 18.5 + sy * 10.2, 0.0), (0.84, sy * 0.54, 0.0), 5.8, 2.1, M2, 2, n_sides=4)
        sc.add_crystal_prism((2.4, 18.5 + sy * 13.2, 0.0), (0.55, sy * 0.83, 0.0), 4.6, 1.75, M4, 3, n_sides=4)
    sc.add_ring_torus((10.4, 18.5, 0.0), 4.4, 1.3, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((10.4, 18.5, 0.0), (2.8, 2.9, 2.9), M3, 5, n_sides=8)
    sc.sculpt_capsule((-2.8, 3.6, 0.0), (-2.8, 33.4, 0.0), 1.2, 1.2, M3, 6)
    sc.sculpt_capsule((-3.6, 18.5, 0.6), (14.4, 18.5, 0.6), 1.5, 1.5, M2, 7)
    sc.add_crystal_prism((12.0, 18.5, 0.6), (1.0, 0.0, 0.0), 6.2, 2.8, M3, 8, n_sides=4)


def _build_harmonic_chord_arbalest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Harmonic Chord Arbalest: fluted indigo stock, twin stacked golden harp-prods, clockwork reel & glowing star-quarrel."""
    sc.add_beveled_box((0.0, 14.2, 0.0), (5.0, 24.4, 3.8), 0.9, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    for py, span, m_id in [(21.0, 11.4, M1), (26.4, 13.0, M2)]:
        bpts = [(-span, py - 5.2, 0.0), (-span * 0.52, py - 0.8, 0.0), (0.0, py + 1.4, 0.0), (span * 0.52, py - 0.8, 0.0), (span, py - 5.2, 0.0)]
        sc.add_spline_tube(bpts, [1.5, 2.25, 2.6, 2.25, 1.5], [1.2, 1.7, 1.95, 1.7, 1.2], m_id, 2, n_rings=18, n_sides=8)
        sc.sculpt_capsule((-span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.95, 0.95, M3, 3)
        sc.sculpt_capsule((span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.95, 0.95, M3, 3)
    sc.sculpt_capsule((4.2, 10.6, -2.4), (4.2, 10.6, 2.4), 3.3, 3.3, M2, 4, flat_caps=True)
    sc.sculpt_capsule((0.0, 13.6, 1.8), (0.0, 30.8, 1.8), 1.4, 1.3, M2, 5)
    sc.add_crystal_prism((0.0, 29.4, 1.8), (0.0, 1.0, 0.0), 6.8, 2.7, M3, 6, n_sides=4)


def _build_starlight_lens_sniper(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Starlight Lens Sniper Rifle: sleek angled stock, chromatic lens chamber (-X), observatory scope (+X) & prism muzzle."""
    pts_st = [(-5.4, 2.2, 0.0), (-3.8, 7.6, 0.0), (-0.8, 12.6, 0.0)]
    sc.add_spline_tube(pts_st, [2.6, 2.2, 2.5], [1.8, 1.6, 1.8], M4, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (6.8, 9.8, 4.4), 1.0, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Circular glowing chromatic lens drum on -X + extended silver observatory scope on +X
    sc.add_ring_torus((-4.6, 15.6, 0.0), 3.1, 0.95, M2, 3, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((-4.6, 15.6, 0.0), (2.4, 2.4, 2.2), M3, 4)
    sc.sculpt_capsule((4.8, 11.4, 0.0), (4.8, 22.0, 0.0), 1.55, 1.95, M2, 5, flat_caps=True)
    sc.sculpt_ellipsoid((4.8, 22.6, 0.0), (1.95, 1.4, 1.95), M3, 6)
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 33.4, 0.0), 1.95, 1.5, M1, 7, flat_caps=True)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 2.8, 27.0, 0.0), (2.2, 7.0, 2.0), 0.4, M2, 8)
    sc.add_ring_torus((0.0, 32.8, 0.0), 3.2, 0.9, M2, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 32.4, 0.0), (0.0, 1.0, 0.0), 4.6, 2.1, M3, 10, n_sides=4)


def _build_orpheus_constellation_compound_bow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Orpheus Constellation Compound Bow: machined star-alloy riser, twin astrolabe pulley cams & void star-bolt."""
    pts = [(-3.0, 3.6, 0.0), (7.8, 10.6, 0.0), (10.8, 18.5, 0.0), (7.8, 26.4, 0.0), (-3.0, 33.4, 0.0)]
    sc.add_spline_tube(pts, [2.6, 3.6, 4.2, 3.6, 2.6], [1.95, 2.6, 3.0, 2.6, 1.95], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=10)
    for cy in (4.2, 32.8):
        sc.add_ring_torus((-2.8, cy, 0.0), 3.6, 1.25, M2, 2, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((-2.8, cy, 0.0), (2.2, 2.2, 2.2), M3, 3)
    sc.add_beveled_box((10.8, 18.5, 0.0), (5.4, 10.6, 4.4), 0.9, M2, 4)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((7.0, 18.5 + sy * 9.8, 0.0), (0.82, sy * 0.57, 0.0), 5.6, 2.1, M2, 5, n_sides=4)
    sc.add_faceted_gem((12.0, 18.5, 0.0), (2.8, 3.4, 3.0), M3, 6, n_sides=8)
    sc.sculpt_capsule((-3.0, 4.4, 0.0), (-3.0, 32.6, 0.0), 1.15, 1.15, M3, 7)
    sc.sculpt_capsule((-3.8, 18.5, 0.6), (14.4, 18.5, 0.6), 1.5, 1.5, M2, 8)
    sc.add_crystal_prism((11.8, 18.5, 0.6), (1.0, 0.0, 0.0), 6.4, 2.8, M3, 9, n_sides=4)


# --- 10. MAGE SCULPTORS (ALL 3 BESPOKE NEBULA-SCORE TOME & PRISM-CRYSTAL STAVES — NO M3 ON PARCHMENT!) ---

def _build_nebula_symphony_score_tome(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Symphony Score Tome: royal-indigo & gold clasped orchestral score grimoire with 8-point star emblem & cyan gem."""
    # M1=cover (royal_velvet/chrono_navy), M4=parchment pages (NON-emissive!), M2=gold clasps, M3=focal prism gem only!
    sc.add_open_or_closed_tome((0.0, 14.0, 0.0), 17.8, 22.4, 6.2, M1, M4, M2, M3, part_base=1, open_angle_deg=0.0)
    sc.add_ring_torus((0.0, 15.0, 3.8), 5.2, 1.1, M2, 6, n_seg=18, n_sides=6)
    for ci in range(4):
        ca = ci * math.tau / 4.0 + math.pi / 4.0
        sc.add_crystal_prism((math.cos(ca) * 4.4, 15.0 + math.sin(ca) * 4.4, 3.8), (math.cos(ca), math.sin(ca), 0.0), 4.2, 1.3, M2, 7, n_sides=4)
    sc.add_faceted_gem((0.0, 15.0, 4.4), (3.8, 3.8, 2.4), M3, 8, n_sides=8)
    sc.add_faceted_gem((0.0, 15.0, -3.8), (3.2, 3.2, 1.8), M3, 9, n_sides=8)


def _build_prismatic_lens_crozier_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Prismatic Lens Crozier Staff: fluted star-alloy staff topped by twin tilted optical rings & towering golden prism."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 23.0, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.6, 0.0), 3.4, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Twin intersecting tilted golden optical collimator rings framing a central golden prism spire
    sc.add_ring_torus((0.0, 28.2, 0.0), 6.8, 1.25, M2, 3, rot_mat=rot_x(38.0) @ rot_y(20.0), n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 28.2, 0.0), 6.2, 1.05, M1, 4, rot_mat=rot_x(-34.0) @ rot_y(-24.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.8, 28.2, 0.0), (sx * 9.8, 28.2, 0.0), 1.2, 1.0, M2, 5)
        sc.add_faceted_gem((sx * 10.2, 28.2, 0.0), (2.2, 2.2, 2.2), M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 28.2, 0.0), (4.4, 4.8, 4.4), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 32.6, 0.0), (0.0, 1.0, 0.0), 5.0, 1.95, M3, 8, n_sides=4)


def _build_orpheus_celestial_scepter_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Orpheus Celestial Scepter: towering ivory-gold wizard staff, soaring nebula arches & violet octahedron."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.8, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 21.4, 0.0), 3.6, 1.1, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-1.0, 1.0):
        apts = [(sx * 1.4, 22.4, 0.0), (sx * 8.4, 26.8, 0.0), (sx * 6.8, 34.4, 0.0)]
        sc.add_spline_tube(apts, [2.3, 1.95, 1.0], [1.7, 1.5, 0.8], M2, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 29.0, 0.0), 6.2, 1.25, M1, 4, rot_mat=rot_x(32.0) @ rot_y(24.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 29.0, 0.0), (4.6, 5.0, 4.6), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 33.6, 0.0), (0.0, 1.0, 0.0), 4.8, 1.95, M3, 6, n_sides=4)


# --- 11. SUMMONER SCULPTORS (2x STARLIGHT-RIBBON WHIPS + 1x ASTRAL-SONGBIRD STAFF — ZERO M3 ON RIBBONS/FEATHERS!) ---

def _build_nebula_ribbon_lash_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Ribbon Lash Whip: gilded scroll hilt, non-emissive velvet ribbon spline studded with glowing prism star-nodes."""
    sc.sculpt_capsule((-5.0, 2.2, 0.0), (-3.8, 14.0, 0.0), 2.1, 2.3, M4, 1, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-5.2, 2.0, 0.0), (2.6, 2.4, 2.6), M3, 2, n_sides=6)
    sc.add_ring_torus((-3.6, 14.8, 0.0), 3.6, 1.2, M2, 3, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    # Flowing S-curved nebula velvet ribbon (STRICTLY M1 non-emissive cloth!) with gilded edge charm rings
    pts = [(-3.4, 16.0, 0.0), (-4.6, 25.4, 0.0), (2.8, 32.0, 0.0), (10.4, 27.6, 0.0), (11.8, 17.6, 0.0), (7.0, 10.6, 0.0)]
    sc.add_spline_tube(pts, [2.4, 2.25, 2.05, 1.8, 1.45, 1.0], [1.65, 1.55, 1.4, 1.25, 1.05, 0.8], M1, 4, relief=RELIEF_BROCADE, n_rings=26, n_sides=8)
    # Blazing faceted magenta star-prism brooch crystals clasped along the velvet ribbon + crystal lash tip!
    for bpt in [(-4.4, 24.6, 0.0), (2.8, 31.8, 0.0), (10.4, 27.4, 0.0), (11.6, 18.0, 0.0)]:
        sc.add_faceted_gem(bpt, (2.3, 2.3, 2.4), M3, 5, n_sides=6)
    sc.add_crystal_prism((7.0, 10.6, 0.0), (-0.55, -0.83, 0.0), 5.6, 2.2, M3, 6, n_sides=4)


def _build_constellation_chord_twin_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Constellation Chord Twin Whip: harp-arch guard splitting into twin non-emissive starlight ribbons with cyan prism tips."""
    sc.sculpt_capsule((-5.0, 2.0, 0.0), (-3.6, 14.0, 0.0), 2.05, 2.25, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-3.4, 15.0, 0.0), (7.4, 3.8, 4.2), 0.75, M2, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-3.4, 15.0, 0.0), (2.7, 2.8, 3.2), M3, 3, n_sides=6)
    # Upper braided star-silk ribbon (M1 non-emissive!) with glowing cyan constellation gem nodes
    pts_hi = [(-3.2, 16.6, 0.0), (-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0), (12.2, 18.6, 0.0)]
    sc.add_spline_tube(pts_hi, [2.2, 2.0, 1.8, 1.55, 1.0], [1.65, 1.5, 1.35, 1.15, 0.8], M1, 4, relief=RELIEF_BROCADE, n_rings=22, n_sides=8)
    for bpt in [(-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0)]:
        sc.add_faceted_gem(bpt, (2.2, 2.2, 2.3), M3, 5, n_sides=6)
    sc.add_crystal_prism((12.2, 18.6, 0.0), (0.35, -0.94, 0.0), 5.4, 2.1, M3, 6, n_sides=4)
    # Lower gilded chord ribbon (M2 non-emissive!) terminating in a faceted cyan star-spike
    pts_lo = [(-1.8, 15.6, 0.6), (4.2, 20.8, 0.6), (8.8, 15.2, 0.6), (10.2, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.8, 1.6, 1.4, 0.95], [1.4, 1.3, 1.15, 0.8], M2, 7, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.2, 8.2, 0.6), (0.45, -0.89, 0.0), 5.0, 1.95, M3, 8, n_sides=4)


def _build_astral_songbird_summon_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Astral Songbird Summoning Staff: gilded shaft crowned by a mechanical gold-ivory songbird & glowing harmonic heart."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.0, 0.0), 2.1, 2.35, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.4, 3.0), M2, 2)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.7, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Sculpted celestial songbird metallic breast & crested head (M1/M2 non-emissive wings & feathers!)
    sc.sculpt_ellipsoid((0.0, 25.8, 0.0), (4.8, 5.2, 4.2), M1, 4, relief=RELIEF_BROCADE)
    sc.sculpt_ellipsoid((0.0, 31.2, 1.0), (2.6, 2.6, 2.8), M2, 5)
    sc.add_crystal_prism((0.0, 31.2, 3.2), (0.0, -0.10, 1.0), 3.2, 1.2, M2, 6, n_sides=4)
    # Layered gilded songbird wings spreading symmetrically (+/-X, strictly M2 & M1 — NO M3 on feathers!)
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 3.4, 27.0, 0.0), (sx * 10.6, 32.2, -0.5), (sx * 12.2, 26.8, -0.8)]
        sc.add_spline_tube(w_hi, [2.6, 2.3, 1.05], [1.6, 1.35, 0.72], M2, 7, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w_lo = [(sx * 3.2, 24.4, 0.0), (sx * 8.6, 22.6, -0.4), (sx * 9.8, 19.4, -0.6)]
        sc.add_spline_tube(w_lo, [1.8, 1.5, 0.85], [1.2, 1.0, 0.55], M1, 8, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=8)
    # Focal blazing golden star-heart crystal in chest & floating crown harmonic gem above head!
    sc.add_faceted_gem((0.0, 25.8, 0.0), (3.1, 3.5, 4.6), M3, 9, n_sides=8)
    sc.add_faceted_gem((0.0, 35.6, 0.0), (3.4, 3.4, 3.4), M3, 10, n_sides=8)


# --- 12. ROGUE SCULPTORS (ALL 3 BESPOKE PRISM STILETTO, CONSTELLATION CHAKRAM & ECLIPSE KATAR!) ---

def _build_spectral_prism_stiletto_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Spectral Prism Stiletto: star-ring pommel, swept silver-gold prism guard-fins & crystal-seamed diamond dagger."""
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.0, 1.0, M2, 1, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 3.2, 0.0), (2.5, 2.5, 2.6), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 12.4, 0.0), 1.75, 1.9, M4, 3)
    for sx in (-1.0, 1.0):
        gpts = [(sx * 1.2, 12.4, 0.0), (sx * 6.8, 14.6, 0.0), (sx * 8.4, 18.6, 0.0)]
        sc.add_spline_tube(gpts, [2.2, 1.95, 1.0], [1.5, 1.3, 0.72], M2, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        sc.add_crystal_prism((sx * 4.8, 13.0, 0.0), (sx * 0.88, 0.48, 0.0), 4.6, 1.45, M1, 5, n_sides=4)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.9, 3.2, 3.3), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 32.4, 0.0), 5.6, 1.9, M1, M3, M2, part_id=7, guard_span=1.45)
    for sz in (-1.45, 1.45):
        sc.sculpt_capsule((0.0, 14.8, sz), (0.0, 28.2, sz), 1.5, 0.95, M3, 8)
    sc.add_crystal_prism((0.0, 27.4, 0.0), (0.0, 1.0, 0.0), 5.8, 2.3, M3, 9, n_sides=4)


def _build_constellation_star_disc_chakram(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Constellation Star-Disc Chakram: engraved astrolabe throwing ring, inner glowing halo & 5 swept crescent star-blades."""
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.2, 2.35, M1, 1, n_seg=22, n_sides=8, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 14.2, 0.0), 5.6, 1.4, M3, 2, n_seg=20, n_sides=6)
    for bi in range(5):
        ba = bi * math.tau / 5.0 + 0.25
        bpts = [
            (math.cos(ba) * 7.8, 14.2 + math.sin(ba) * 7.8, 0.0),
            (math.cos(ba + 0.42) * 11.4, 14.2 + math.sin(ba + 0.42) * 11.4, 0.0),
            (math.cos(ba + 0.85) * 12.2, 14.2 + math.sin(ba + 0.85) * 12.2, 0.0),
        ]
        sc.add_spline_tube(bpts, [2.2, 2.0, 0.9], [1.35, 1.2, 0.58], M2, 3 + bi, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8)
        sc.add_crystal_prism(
            (math.cos(ba + 0.64) * 11.0, 14.2 + math.sin(ba + 0.64) * 11.0, 0.0),
            (math.cos(ba + 1.15), math.sin(ba + 1.15), 0.0),
            3.6, 1.4, M3, 8 + bi, n_sides=4,
        )


def _build_nebula_eclipse_katar_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Eclipse Katar: curving violet-gold moon prongs flanking a blazing void-prism triple-blade punch-dagger."""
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


# --- 13. PALADIN SCULPTORS (ALL 3 BESPOKE COSMIC BELL-HAMMERS & CONSTELLATION LANCE!) ---

def _build_celestial_bell_maul_hammer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Celestial Bell Maul: fluted shaft, twin flared golden sanctuary-bell striking heads & glowing harmonic chime core."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 25.0, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.6, 0.0), 3.1, 1.05, M2, 2, n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 20.0, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 26.4, 0.0), (11.6, 10.0, 8.4), 1.5, M1, 4, relief=RELIEF_BROCADE)
    # Twin outward-flared celestial chime bells on +/-X with glowing resonant clapper rings!
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.8, 26.4, 0.0), (sx * 10.8, 26.4, 0.0), 3.2, 4.6, M2, 5, flat_caps=True)
        sc.add_ring_torus((sx * 10.4, 26.4, 0.0), 4.6, 0.95, M1, 6, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((sx * 11.2, 26.4, 0.0), (2.2, 2.8, 2.8), M3, 7)
    sc.add_faceted_gem((0.0, 26.4, 0.0), (3.8, 4.1, 5.0), M3, 8, n_sides=8)
    sc.add_crystal_prism((0.0, 30.8, 0.0), (0.0, 1.0, 0.0), 6.2, 2.8, M3, 9, n_sides=4)


def _build_constellation_star_joust_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Constellation Star-Joust Lance: conical gilded vamplate, soaring paladin star-wings & towering cyan prism lance."""
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 19.6, 0.0), 1.75, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 1.6, 0.0), (2.7, 2.2, 2.7), M2, 2)
    sc.add_beveled_box((0.0, 14.8, 0.0), (9.0, 5.8, 9.0), 1.1, M2, 3, top_scale=0.50)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.8, 20.0, 0.0), (sx * 8.2, 23.0, 0.0), (sx * 10.0, 28.0, 0.0)]
        sc.add_spline_tube(wpts, [2.25, 1.9, 0.95], [1.55, 1.3, 0.7], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (3.0, 3.2, 3.2), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 15.2, 3.25, M3, 6, n_sides=6)


def _build_orpheus_chime_judgement_hammer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Orpheus Chime Judgement Maul: asymmetric cathedral lyre-halo warhammer with oversized +X bell & swept -X star-beak."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 25.4, 0.0), 1.85, 2.1, M4, 1, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 1.8, 0.0), (3.0, 2.6, 2.9), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 19.8, 0.0), 3.6, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Compact central socket block
    sc.add_beveled_box((0.0, 25.4, 0.0), (8.2, 8.6, 7.6), 1.3, M1, 4, relief=RELIEF_BROCADE)
    # Asymmetric +X oversized flared cathedral-bell strike face with glowing violet resonance rim
    sc.sculpt_capsule((3.4, 25.4, 0.0), (11.6, 25.4, 0.0), 3.6, 5.8, M2, 5, flat_caps=True)
    sc.add_ring_torus((10.6, 25.4, 0.0), 5.6, 1.15, M1, 6, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((7.4, 25.4, 0.0), 4.6, 0.9, M3, 7, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Asymmetric -X sharp swept star-beak counterweight spike!
    beak = [(-3.4, 26.2, 0.0), (-8.6, 25.0, 0.0), (-12.4, 21.8, 0.0)]
    sc.add_spline_tube(beak, [2.7, 2.0, 0.75], [2.4, 1.8, 0.75], M2, 8, n_rings=12, n_sides=6)
    # Arched golden lyre-halo ring crowning the head & cradling floating violet judgement prism!
    sc.add_ring_torus((0.0, 31.8, 0.0), 5.4, 1.05, M2, 9, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 31.8, 0.0), (3.4, 4.0, 3.2), M3, 10, n_sides=8)


# --- 14. BARD SCULPTORS (CELESTIAL KEYTAR SYNTH-LUTE & COSMIC ELECTRIC CELLO — NO GREEK LYRE, NO BATON!) ---

def _build_astral_keytar_synth_lute(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Celestial Keytar Synth-Lute: angled star-alloy synth chassis, ivory piano keyboard, extended fretboard & glowing prism core."""
    rm = rot_z(-24.0)
    # Angular faceted star-alloy synthesizer body slanted boldly for iconic keytar silhouette!
    sc.add_beveled_box((-2.2, 12.8, 0.0), (14.4, 9.6, 4.4), 0.95, M1, 1, rot_mat=rm, relief=RELIEF_BROCADE)
    # Crisp ivory piano keyboard strip along the lower-front edge of the keytar!
    sc.add_beveled_box((-3.8, 9.2, 2.2), (12.6, 2.8, 2.2), 0.35, M4, 2, rot_mat=rm)
    for ki in range(5):
        kx = -8.4 + ki * 2.2
        sc.add_beveled_box((kx, 9.6 - ki * 0.98, 3.1), (0.9, 1.5, 1.0), 0.15, M1, 3, rot_mat=rm)
    # Extended gilded keytar control-neck & tuning-peg headstock jutting upper-right (+X/+Y)!
    sc.sculpt_capsule((3.4, 15.2, 0.0), (12.0, 24.4, 0.0), 1.65, 1.35, M2, 4, flat_caps=True)
    sc.add_beveled_box((12.4, 25.0, 0.0), (3.4, 4.2, 2.6), 0.45, M1, 5, rot_mat=rot_z(-42.0))
    # Glowing magenta frequency equalizer crystal bar + central sound-prism gem on BOTH front & rear + side diode strip!
    for sz in (-2.5, 2.5):
        sc.add_beveled_box((-1.6, 14.8, sz), (10.6, 2.2, 1.5), 0.35, M3, 6, rot_mat=rm)
    sc.add_faceted_gem((-2.8, 13.8, 0.0), (3.5, 3.5, 4.0), M3, 7, n_sides=8)
    # Lower golden tailpiece fin + glowing synth-amp rim crystal & pitch-bend crystal toggle on neck (shines in SIDE view!)
    sc.add_crystal_prism((-8.8, 12.4, 0.0), (-0.88, -0.47, 0.0), 4.6, 1.9, M2, 8, n_sides=4)
    sc.add_faceted_gem((-7.6, 16.4, 0.0), (2.4, 2.4, 2.6), M3, 10, n_sides=6)
    sc.sculpt_ellipsoid((9.0, 21.2, 1.4), (1.75, 1.75, 1.75), M3, 9)
    sc.sculpt_ellipsoid((12.8, 25.4, 0.0), (1.85, 1.85, 1.85), M3, 11)


def _build_cosmic_nebula_electric_cello(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cosmic Electric Cello: sculpted futuristic open-frame figure-8 cello ribs, scroll neck, cyan resonance core & starlight bow."""
    # Metallic endpin peg & central spine beam rising through the open-frame electric cello body
    sc.sculpt_capsule((0.0, 1.4, 0.0), (0.0, 32.8, 0.0), 1.1, 1.6, M4, 1)
    # Sculpted curved figure-8 electric cello upper & lower bout golden frame ribs (+/-X)!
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
        sc.add_spline_tube(cpts, [1.5, 1.85, 1.75, 1.4, 1.65, 1.55, 1.35], [1.4, 1.65, 1.55, 1.25, 1.45, 1.35, 1.2], M2, 2, relief=RELIEF_FLUTED_ARMOR, n_rings=24, n_sides=8)
    # Sleek indigo-violet sculpted core bridge body & carved scroll headstock with tuning pegs
    sc.add_beveled_box((0.0, 13.6, 0.0), (7.6, 11.4, 3.8), 1.0, M1, 3, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 33.4, 0.0), 2.2, 0.9, M2, 4, n_seg=14, n_sides=6)
    for sx in (-2.6, 2.6):
        sc.sculpt_capsule((sx, 29.8, 0.0), (sx * 1.55, 29.8, 0.0), 0.7, 0.7, M2, 5)
    # Blazing cyan crystal acoustic resonance core suspended in the open cello bout (front, back & side!)
    sc.add_faceted_gem((0.0, 13.6, 0.0), (4.0, 4.6, 4.4), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (2.7, 2.9, 3.0), M3, 7, n_sides=6)
    for sx in (-7.6, 7.6):
        sc.sculpt_ellipsoid((sx, 11.4, 0.0), (1.75, 1.75, 1.75), M3, 10)
    # Diagonal starlight cello bow sweeping cleanly across the electric strings!
    sc.sculpt_capsule((-9.8, 12.0, 2.4), (10.4, 20.6, 2.4), 0.85, 0.75, M2, 8)
    sc.sculpt_capsule((-9.4, 11.2, 2.2), (10.0, 19.8, 2.2), 0.85, 0.85, M3, 9)


# --- 15. ALCHEMIST SCULPTORS (NEBULA-INK PRISM FLASK & HARMONIC CHIME-BOMB!) ---

def _build_nebula_ink_prism_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula-Ink Prism Flask: diamond blown-glass flask filled with glowing violet star-ink, astrolabe hoops & crystal stopper."""
    sc.add_potion_vessel((0.0, 2.2, 0.0), 22.8, 8.6, 2.9, 0.78, M4, M3, M2, M1, part_base=1, shape="diamond")
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.8, 1.35, M2, 6, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.6, 0.0), 8.4, 1.15, M1, 7, rot_mat=rot_y(28.0), n_seg=18, n_sides=6)
    # Raised faceted star-prism crystal stopper on bottle neck
    sc.add_faceted_gem((0.0, 25.4, 0.0), (3.2, 3.4, 3.2), M3, 8, n_sides=8)
    sc.add_ring_torus((0.0, 22.6, 0.0), 3.6, 0.9, M2, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _build_harmonic_chime_grenade_bomb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Harmonic Chime-Bomb: round glass sphere brimming with liquid starlight-gold, 4 gilded chime-arches & blazing spark-gem."""
    sc.add_potion_vessel((0.0, 2.2, 0.0), 22.2, 8.6, 2.9, 0.80, M4, M3, M2, M1, part_base=1, shape="round")
    sc.add_ring_torus((0.0, 10.8, 0.0), 8.8, 1.35, M2, 6, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        rpts = [(sx * 3.0, 18.8, 0.0), (sx * 6.8, 15.8, 0.0), (sx * 6.6, 11.4, 0.0)]
        sc.add_spline_tube(rpts, [1.25, 1.15, 1.15], [1.05, 0.95, 0.95], M2, 7, n_rings=10, n_sides=6)
        sc.sculpt_ellipsoid((sx * 9.6, 10.8, 0.0), (1.7, 1.7, 1.7), M1, 8)
    fpts = [(0.0, 23.2, 0.0), (2.4, 26.8, 0.0), (6.4, 28.4, 0.0)]
    sc.add_spline_tube(fpts, [1.25, 1.1, 0.95], [1.1, 1.0, 0.85], M2, 9, n_rings=10, n_sides=6)
    sc.add_faceted_gem((7.2, 29.0, 0.0), (3.2, 3.2, 3.2), M3, 10, n_sides=8)


# --- 16. REAPER SCULPTORS (ALL 2 BESPOKE ECLIPSE-CRESCENT ASTRAL SCYTHES!) ---

def _build_eclipse_crescent_astral_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Eclipse-Crescent Astral Scythe: fluted obsidian-indigo shaft, ringed eclipse collar & sweeping silver-violet crescent blade."""
    sc.sculpt_capsule((-4.6, 2.4, 0.0), (-2.0, 31.0, 0.0), 2.3, 2.6, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-4.8, 2.6, 0.0), 3.2, 1.15, M2, 2, n_seg=14, n_sides=6)
    for wy in (11.6, 18.0, 24.0):
        sc.add_ring_torus((-3.6 + (wy - 11.6) * 0.09, wy, 0.0), 3.1, 1.05, M2, 3, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sash = [(-2.6, 23.6, 0.0), (1.8, 19.8, 0.0), (4.4, 14.4, 0.0)]
    sc.add_spline_tube(sash, [2.1, 1.85, 0.95], [1.25, 1.15, 0.65], M2, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    sc.add_ring_torus((-2.2, 29.0, 0.0), 4.6, 1.15, M2, 5, n_seg=18, n_sides=6)
    sc.add_faceted_gem((-2.2, 29.0, 0.0), (3.3, 3.5, 3.6), M3, 6, n_sides=8)
    pts = [(-2.4, 31.0, 0.0), (5.4, 34.6, 0.0), (12.8, 29.0, 0.0), (14.8, 17.6, 0.0)]
    sc.add_spline_tube(pts, [5.2, 6.4, 4.8, 1.25], [2.2, 2.1, 1.65, 0.7], M1, 7, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=10)
    epts = [(0.6, 28.2, 0.7), (6.6, 30.6, 0.7), (11.8, 26.0, 0.7), (14.0, 17.8, 0.7)]
    sc.add_spline_tube(epts, [2.2, 2.5, 2.0, 0.85], [1.25, 1.25, 1.0, 0.52], M3, 8, n_rings=16, n_sides=8)
    sc.add_crystal_prism((-5.2, 30.2, 0.0), (-0.86, 0.50, 0.0), 6.2, 2.2, M3, 9, n_sides=4)


def _build_nebula_dual_eclipse_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Dual-Eclipse Scythe: twin-tiered eclipsed star-crescent blades lined with blazing cyan supernova seams."""
    sc.sculpt_capsule((-4.8, 1.8, 0.0), (-1.8, 31.2, 0.0), 1.9, 2.2, M4, 1, relief=RELIEF_BROCADE)
    sc.sculpt_ellipsoid((-5.0, 2.0, 0.0), (2.8, 2.5, 2.6), M2, 2)
    sc.add_beveled_box((-2.2, 27.6, 0.0), (6.8, 6.2, 4.6), 1.0, M2, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-2.2, 27.6, 0.0), (3.2, 3.4, 3.6), M3, 4, n_sides=8)
    sc.add_crystal_prism((-5.0, 29.2, 0.0), (-0.75, 0.66, 0.0), 6.4, 2.15, M3, 5, n_sides=4)
    pts_hi = [(-2.0, 30.8, 0.0), (5.4, 34.0, 0.0), (12.2, 28.6, 0.0), (14.4, 19.4, 0.0)]
    sc.add_spline_tube(pts_hi, [4.5, 5.7, 4.1, 1.1], [1.95, 1.85, 1.45, 0.65], M1, 6, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=10)
    ehi = [(0.6, 28.6, 0.6), (6.5, 30.6, 0.6), (11.4, 26.2, 0.6), (13.6, 19.6, 0.6)]
    sc.add_spline_tube(ehi, [2.0, 2.3, 1.8, 0.85], [1.15, 1.15, 0.92, 0.5], M3, 7, n_rings=14, n_sides=8)
    pts_lo = [(-2.6, 22.8, 0.0), (3.8, 21.4, 0.0), (8.6, 16.0, 0.0), (9.8, 10.2, 0.0)]
    sc.add_spline_tube(pts_lo, [3.0, 3.6, 2.6, 0.95], [1.5, 1.45, 1.15, 0.55], M2, 8, n_rings=16, n_sides=8)
    elo = [(0.2, 20.4, 0.6), (5.0, 19.0, 0.6), (8.8, 14.6, 0.6)]
    sc.add_spline_tube(elo, [1.5, 1.6, 0.95], [0.95, 0.95, 0.55], M3, 9, n_rings=10, n_sides=6)


# --- 17. CHRONOMANCER SCULPTORS (ALL 2 BESPOKE FLOATING CELESTIAL ORBS — ONLY PART A USES FLOATING ORB WEAPONS!) ---

def _build_constellation_celestial_sphere_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Constellation Celestial-Sphere Orb: blazing golden star-globe orbited by twin meridian hoops & 4 cardinal star spires."""
    sc.add_faceted_gem((0.0, 15.2, 0.0), (5.2, 5.2, 5.2), M3, 1, n_sides=8)
    sc.add_ring_torus((0.0, 15.2, 0.0), 8.6, 1.55, M2, 2, rot_mat=rot_x(52.0) @ rot_y(16.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 15.2, 0.0), 10.4, 1.25, M1, 3, rot_mat=rot_x(-34.0) @ rot_y(-20.0), n_seg=22, n_sides=6)
    for ci, (dx, dy) in enumerate([(0.0, 1.0), (0.0, -1.0), (1.0, 0.0), (-1.0, 0.0)]):
        sc.add_crystal_prism((dx * 8.6, 15.2 + dy * 8.6, 0.0), (dx, dy, 0.0), 4.6 if ci < 2 else 4.0, 1.65, M2 if ci % 2 == 0 else M3, 4 + ci, n_sides=4)
    # 4 orbiting constellation star-node diamonds spaced around the equatorial plane
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.add_faceted_gem((math.cos(sa) * 9.8, 15.2 + math.sin(sa) * 9.8, 1.6), (1.9, 1.9, 1.9), M3, 8 + si, n_sides=6)


def _build_nebula_armillary_chronos_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Armillary Chronos Orb: triple nested golden armillary rings, 4 spiral nebula arms & blazing cyan singularity."""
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
        sc.add_spline_tube(apts, [1.85, 1.65, 0.85], [1.3, 1.15, 0.65], M2 if si % 2 == 0 else M1, 5 + si, n_rings=10, n_sides=6)
        sc.sculpt_ellipsoid((math.cos(sa + 1.05) * 10.8, 15.6 + math.sin(sa + 1.05) * 10.8, 0.0), (1.65, 1.65, 1.65), M3, 9)
    sc.add_crystal_prism((0.0, 23.8, 0.0), (0.0, 1.0, 0.0), 4.8, 1.85, M3, 10, n_sides=4)
    sc.sculpt_capsule((0.0, 6.8, 0.0), (0.0, 3.0, 0.0), 1.3, 0.9, M4, 11)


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
        # 1. ENGINEER TURRETS (7) — Astral Optics & Symphony Sentries (dmg 98..126)
        # ======================================================================
        {
            "id": "turret_spectral_prism_beam",
            "name": "Tháp Quang Phổ Lăng Kính Tinh Vân",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 98,
            "range": 32.0,
            "proj_speed": 42.0,
            "knockback": 7.6,
            "cooldown": 0.45,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "98 Sát thương Tháp Pháo (18 Pháp Lực) — Bệ quan trắc tám cạnh nâng lăng kính tam giác khúc xạ chùm tia ánh sao lam tự động xuyên thủng địch từ xa 32m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "obsidian"},
                {},
                yaw=-24.0, tilt=4.0, pitch=14.0,
                build_fn=_build_spectral_prism_beam_turret,
            ),
        },
        {
            "id": "turret_nebula_subwoofer_sentry",
            "name": "Tháp Loa Trầm Cộng Hưởng Tinh Vân",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 103,
            "range": 33.0,
            "proj_speed": 44.0,
            "knockback": 8.4,
            "cooldown": 0.44,
            "mana_cost": 19,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "103 Sát thương Tháp Pháo (19 Pháp Lực) — Họng loa trầm viền vàng gắn màng cộng hưởng tinh vân dội sóng âm tím rung chuyển chiến trường xa 33m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "void_purple", 2: "solar_gold", 3: "void_core", 4: "dark_steel"},
                {},
                yaw=22.0, tilt=5.0, pitch=15.0,
                build_fn=_build_nebula_subwoofer_sentry_turret,
            ),
        },
        {
            "id": "turret_starlight_diode_gatling",
            "name": "Pháo Liên Thanh Quang Điện Ánh Sao",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 107,
            "range": 34.0,
            "proj_speed": 46.0,
            "knockback": 8.8,
            "cooldown": 0.43,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "107 Sát thương Tháp Pháo (20 Pháp Lực) — Cụm bốn nòng đi-ốt thạch anh quay làm mát bằng bánh sao vàng xả mưa đạn ánh sao dày đặc tầm 34m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "starlight_blue", 2: "gold", 3: "gold_core", 4: "rogue_indigo"},
                {},
                yaw=-20.0, tilt=-4.0, pitch=16.0,
                build_fn=_build_starlight_diode_gatling_turret,
            ),
        },
        {
            "id": "turret_harmonic_resonator_mortar",
            "name": "Pháo Cối Hòa Âm Tinh Cầu",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 112,
            "range": 35.0,
            "proj_speed": 40.0,
            "knockback": 10.2,
            "cooldown": 0.42,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "heavy",
            "desc": "112 Sát thương Tháp Pháo (21 Pháp Lực) — Khẩu cối loa chuông ngân gắn cặp ống đàn hòa âm nã đạn cầu sóng hồng nổ vang dội đội hình địch xa 35m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
                {},
                yaw=18.0, tilt=-6.0, pitch=15.0,
                build_fn=_build_harmonic_resonator_mortar_turret,
            ),
        },
        {
            "id": "turret_astral_optics_flak",
            "name": "Pháo Phòng Không Kính Thiên Văn",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 116,
            "range": 36.0,
            "proj_speed": 48.0,
            "knockback": 9.2,
            "cooldown": 0.41,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "116 Sát thương Tháp Pháo (22 Pháp Lực) — Đôi nòng kính thiên văn khúc xạ bọc khiên sao cùng ống ngắm định vị bắn đạn lục quang đánh chặn xa 36m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "rogue_indigo", 2: "silver", 3: "lime_core", 4: "dark_steel"},
                {},
                yaw=-26.0, tilt=6.0, pitch=14.0,
                build_fn=_build_astral_optics_flak_turret,
            ),
        },
        {
            "id": "turret_constellation_pulse_tower",
            "name": "Tháp Xung Chòm Sao Thạch Anh",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 121,
            "range": 37.0,
            "proj_speed": 50.0,
            "knockback": 9.4,
            "cooldown": 0.40,
            "mana_cost": 23,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "121 Sát thương Tháp Pháo (23 Pháp Lực) — Bốn cung kinh tuyến vàng nâng trụ thạch anh ba vòng hội tụ phóng xung sao xanh chuẩn xác tầm 37m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "aether_violet", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=20.0, tilt=7.0, pitch=16.0,
                build_fn=_build_constellation_pulse_tower_turret,
            ),
        },
        {
            "id": "turret_orpheus_symphony_array",
            "name": "Đại Trận Giao Hưởng Tinh Vân Orpheus",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 126,
            "range": 38.5,
            "proj_speed": 54.0,
            "knockback": 11.4,
            "cooldown": 0.39,
            "mana_cost": 25,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "126 Sát thương Tháp Pháo (25 Pháp Lực) — Tuyệt tác pháo trận mang đôi cánh hòa âm vàng ròng cùng cầu lăng kính tím nghiền nát trùm từ xa 38.5m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "chrono_navy", 2: "solar_gold", 3: "void_core", 4: "paladin_ivory"},
                {},
                yaw=-28.0, tilt=-5.0, pitch=17.0,
                build_fn=_build_orpheus_symphony_array_turret,
            ),
        },

        # ======================================================================
        # 2. ENGINEER DRONES (6) — Astral Optics & Acoustic Drones (dmg 94..120)
        # ======================================================================
        {
            "id": "drone_prismatic_speaker_pod",
            "name": "Phi Cơ Loa Lăng Kính Tinh Vân",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 94,
            "range": 31.0,
            "proj_speed": 42.0,
            "knockback": 6.8,
            "cooldown": 0.39,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "94 Sát thương Phi Cơ Hộ Vệ (18 Pháp Lực) — Khối cầu loa quang phổ lắp đôi động cơ đẩy hai bên phóng sóng âm lăng kính xanh hộ tống xa 31m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "silver"},
                {},
                yaw=-22.0, tilt=6.0, pitch=14.0,
                build_fn=_build_prismatic_speaker_pod_drone,
            ),
        },
        {
            "id": "drone_starlight_prism_interceptor",
            "name": "Phi Cơ Đánh Chặn Quang Tinh",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 99,
            "range": 32.0,
            "proj_speed": 44.0,
            "knockback": 7.2,
            "cooldown": 0.38,
            "mana_cost": 19,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "heavy",
            "desc": "99 Sát thương Phi Cơ Hộ Vệ (19 Pháp Lực) — Tiêm kích cánh tam giác hợp kim sao trang bị buồng lái lăng kính hồng cùng đôi pháo thấu kính dưới cánh tầm 32m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "void_purple", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
                {},
                yaw=20.0, tilt=-8.0, pitch=15.0,
                build_fn=_build_starlight_prism_interceptor_drone,
            ),
        },
        {
            "id": "drone_acoustic_chord_swarmer",
            "name": "Phi Cơ Hợp Âm Cộng Hưởng",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 104,
            "range": 33.0,
            "proj_speed": 46.0,
            "knockback": 7.6,
            "cooldown": 0.37,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "104 Sát thương Phi Cơ Hộ Vệ (20 Pháp Lực) — Bốn ống đẩy loa kèn xoay giữ thăng bằng cho lõi tổng hợp tám cạnh xả loạt tia hợp âm vàng rực xa 33m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
                {},
                yaw=-16.0, tilt=12.0, pitch=16.0,
                build_fn=_build_acoustic_chord_swarmer_drone,
            ),
        },
        {
            "id": "drone_nebula_observatory_recon",
            "name": "Phi Cơ Trinh Sát Đài Thiên Văn",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 109,
            "range": 34.0,
            "proj_speed": 47.0,
            "knockback": 8.0,
            "cooldown": 0.36,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "109 Sát thương Phi Cơ Hộ Vệ (21 Pháp Lực) — Đĩa bay đài thiên văn lắp thấu kính viễn vọng cỡ lớn cùng cặp đẩy ion sau đuôi khóa bắn tia lục quang xa 34m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "rogue_indigo", 2: "silver", 3: "lime_core", 4: "chrono_navy"},
                {},
                yaw=26.0, tilt=-12.0, pitch=15.0,
                build_fn=_build_nebula_observatory_recon_drone,
            ),
        },
        {
            "id": "drone_celestial_bell_chime",
            "name": "Phi Cơ Chuông Ngân Ngân Hà",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 114,
            "range": 35.0,
            "proj_speed": 49.0,
            "knockback": 8.4,
            "cooldown": 0.35,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "114 Sát thương Phi Cơ Hộ Vệ (22 Pháp Lực) — Thân chuông bạch kim lơ lửng mang chảo thu sóng đỉnh đầu và chày lăng kính lam dội hồi âm phá giáp xa 35m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "aether_violet"},
                {},
                yaw=-28.0, tilt=14.0, pitch=16.0,
                build_fn=_build_celestial_bell_chime_drone,
            ),
        },
        {
            "id": "drone_symphony_satellite_laser",
            "name": "Vệ Tinh Quang Phổ Giao Hưởng Orpheus",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 120,
            "range": 37.0,
            "proj_speed": 52.0,
            "knockback": 9.2,
            "cooldown": 0.34,
            "mana_cost": 24,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "120 Sát thương Phi Cơ Hộ Vệ (24 Pháp Lực) — Vệ tinh quỹ đạo giương đôi cánh gương quang học vàng ròng nạp năng lượng bắn chùm tia tím xuyên trùm xa 37m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "chrono_navy", 2: "solar_gold", 3: "void_core", 4: "starlight_blue"},
                {},
                yaw=14.0, tilt=-16.0, pitch=17.0,
                build_fn=_build_symphony_satellite_laser_drone,
            ),
        },

        # ======================================================================
        # 3. ENGINEER RAILGUNS (7) — 304.0..428.0 DPS (Strict Cap <= 435)
        # ======================================================================
        {
            "id": "railgun_spectral_prism_carbine",
            "name": "Súng Quang Phổ Lăng Kính Khúc Xạ",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 80,
            "range": 32.0,
            "beam_range": 32.0,
            "proj_speed": 47.0,
            "knockback": 9.6,
            "cooldown": 0.50,
            "mana_cost": 16,
            "crit_bonus": 0.20,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "80 Sát thương Quang Điện (16 Pháp Lực · +20% Chí mạng) — Buồng lăng kính tam giác dẫn luồng ánh sao qua loa khúc xạ vàng xuyên thủng đội hình địch xa 32m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "obsidian"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_spectral_prism_carbine_railgun,
            ),
        },
        {
            "id": "railgun_stardust_synth_launcher",
            "name": "Pháo Tổng Hợp Phím Đàn Bụi Sao",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 85,
            "range": 33.0,
            "beam_range": 33.0,
            "proj_speed": 49.0,
            "knockback": 10.2,
            "cooldown": 0.50,
            "mana_cost": 17,
            "crit_bonus": 0.22,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "raised",
            "desc": "85 Sát thương Quang Điện (17 Pháp Lực · +22% Chí mạng) — Bảng phím cơ khí bên hông điều biến tần số đẩy luồng xung hồng tinh vân xuyên giáp dày xa 33m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "void_purple", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_stardust_synth_launcher_railgun,
            ),
        },
        {
            "id": "railgun_astral_telescope_sniper",
            "name": "Súng Bắn Tỉa Kính Thiên Văn Tinh Vân",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 90,
            "range": 35.0,
            "beam_range": 35.0,
            "proj_speed": 52.0,
            "knockback": 10.8,
            "cooldown": 0.50,
            "mana_cost": 18,
            "crit_bonus": 0.24,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "90 Sát thương Quang Điện (18 Pháp Lực · +24% Chí mạng) — Ống kính thiên văn khúc xạ nhiều tầng cùng đĩa chia độ xích đạo khóa chuẩn điểm yếu kẻ địch xa 35m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
                {},
                yaw=-14.0, tilt=-46.0, pitch=15.0,
                build_fn=_build_astral_telescope_sniper_railgun,
            ),
        },
        {
            "id": "railgun_harmonic_organ_cannon",
            "name": "Pháo Ống Đàn Hòa Âm Quang Học",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 96,
            "range": 36.0,
            "beam_range": 36.0,
            "proj_speed": 54.0,
            "knockback": 11.4,
            "cooldown": 0.50,
            "mana_cost": 19,
            "crit_bonus": 0.26,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "96 Sát thương Quang Điện (19 Pháp Lực · +26% Chí mạng) — Năm ống phong cầm hợp kim sao xếp bậc cộng hưởng nén tia siêu tân tinh cam phóng thẳng 36m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "royal_velvet", 2: "gold", 3: "flame_core", 4: "obsidian"},
                {},
                yaw=24.0, tilt=-34.0, pitch=16.0,
                build_fn=_build_harmonic_organ_cannon_railgun,
            ),
        },
        {
            "id": "railgun_constellation_diode_lance",
            "name": "Thương Pháo Đi-Ốt Thạch Anh Chòm Sao",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 102,
            "range": 37.0,
            "beam_range": 37.0,
            "proj_speed": 56.0,
            "knockback": 12.0,
            "cooldown": 0.50,
            "mana_cost": 21,
            "crit_bonus": 0.28,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "raised",
            "desc": "102 Sát thương Quang Điện (21 Pháp Lực · +28% Chí mạng) — Đôi trụ đi-ốt thạch anh song song nạp đầy quang năng bắn mũi thương lục bảo xuyên phá tầm 37m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "rogue_indigo", 2: "silver", 3: "lime_core", 4: "dark_steel"},
                {},
                yaw=-28.0, tilt=-38.0, pitch=15.0,
                build_fn=_build_constellation_diode_lance_railgun,
            ),
        },
        {
            "id": "railgun_nebula_diffraction_gauss",
            "name": "Pháo Điện Từ Nhiễu Xạ Tinh Vân",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 108,
            "range": 38.0,
            "beam_range": 38.0,
            "proj_speed": 59.0,
            "knockback": 12.8,
            "cooldown": 0.50,
            "mana_cost": 22,
            "crit_bonus": 0.30,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "108 Sát thương Quang Điện (22 Pháp Lực · +30% Chí mạng) — Vòng cách tử nhiễu xạ gắn bốn gương lăng kính hội tụ tia năng lượng tím cắt xuyên mọi giáp trụ xa 38m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "aether_violet", 2: "gold", 3: "void_core", 4: "obsidian"},
                {},
                yaw=14.0, tilt=-44.0, pitch=15.0,
                build_fn=_build_nebula_diffraction_gauss_railgun,
            ),
        },
        {
            "id": "railgun_orpheus_overture_cannon",
            "name": "Đại Pháo Khúc Dạo Đầu Orpheus",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 113,
            "range": 40.0,
            "beam_range": 40.0,
            "proj_speed": 62.0,
            "knockback": 13.8,
            "cooldown": 0.50,
            "mana_cost": 24,
            "crit_bonus": 0.33,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "113 Sát thương Quang Điện (24 Pháp Lực · +33% Chí mạng) — Đỉnh cao khí tài quang học mang đôi cánh vàng thiên hà phóng chùm hào quang tinh vân dài suốt 40m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "paladin_ivory"},
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_orpheus_overture_cannon_railgun,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA / HARMONIC-ARC COILS (6) — 302.9..426.8 DPS (Cap <= 435)
        # ======================================================================
        {
            "id": "tesla_quartz_diode_emitter",
            "name": "Súng Phóng Xung Đi-Ốt Thạch Anh",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 68,
            "range": 30.0,
            "proj_speed": 38.0,
            "knockback": 7.0,
            "cooldown": 0.35,
            "mana_cost": 15,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "68 Sát thương Hồ Quang (15 Pháp Lực · 2 Tia) — Trụ tinh thể thạch anh bao quanh bởi ba vòng khúc xạ vàng phóng đôi tia xung sao xanh ziczac xa 30m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_quartz_diode_emitter_tesla,
            ),
        },
        {
            "id": "tesla_acoustic_bell_inductor",
            "name": "Máy Cảm Ứng Chuông Ngân Vũ Trụ",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 58,
            "range": 31.0,
            "proj_speed": 39.0,
            "knockback": 7.4,
            "cooldown": 0.36,
            "mana_cost": 16,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "58 Sát thương Hồ Quang (16 Pháp Lực · 3 Tia) — Bộ ba chuông ngân bằng vàng ròng rung chày năng lượng phát tán ba luồng hồ quang hòa âm tầm 31m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "void_purple", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_acoustic_bell_inductor_tesla,
            ),
        },
        {
            "id": "tesla_nebula_capacitor_rack",
            "name": "Cuộn Tụ Tinh Vân Cao Thế Đôi",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 63,
            "range": 32.0,
            "proj_speed": 40.0,
            "knockback": 7.8,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Hồ Quang (17 Pháp Lực · 3 Tia) — Cặp ống tụ bụi sao tím đặt trong khung đèn tinh vân phóng ba dòng điện tử tím xuyên địch xa 32m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "aether_violet", 2: "gold", 3: "void_core", 4: "chrono_navy"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_nebula_capacitor_rack_tesla,
            ),
        },
        {
            "id": "tesla_harmonic_pipe_resonator",
            "name": "Pháo Hồ Quang Ống Cộng Hưởng Kép",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 62,
            "range": 33.0,
            "proj_speed": 42.0,
            "knockback": 8.2,
            "cooldown": 0.36,
            "mana_cost": 19,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "raised",
            "desc": "62 Sát thương Hồ Quang (19 Pháp Lực · 4 Tia) — Hai tháp ống hòa âm song song bắn cầu sóng điện hồng phóng bốn tia giao thoa cắt nát đội hình trùm!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
                {},
                yaw=22.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_harmonic_pipe_resonator_tesla,
            ),
        },
        {
            "id": "tesla_starlight_parabolic_mirror",
            "name": "Chảo Gương Hội Tụ Ánh Sao",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 66,
            "range": 34.0,
            "proj_speed": 44.0,
            "knockback": 8.6,
            "cooldown": 0.36,
            "mana_cost": 20,
            "proj_count": 4,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "raised",
            "desc": "66 Sát thương Hồ Quang (20 Pháp Lực · 4 Tia) — Chảo gương cầu lõm đài thiên văn hội tụ ánh sao lên lõi lăng kính xả bốn tia lục quang chói lòa xa 34m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "rogue_indigo", 2: "silver", 3: "lime_core", 4: "dark_steel"},
                {},
                yaw=-14.0, tilt=-44.0, pitch=16.0,
                build_fn=_build_starlight_parabolic_mirror_tesla,
            ),
        },
        {
            "id": "tesla_orpheus_crescent_choir",
            "name": "Vòng Cung Hợp Xướng Tinh Vân Orpheus",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 63,
            "range": 36.0,
            "proj_speed": 47.0,
            "knockback": 9.4,
            "cooldown": 0.41,
            "mana_cost": 22,
            "proj_count": 5,
            "spread_deg": 18.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Hồ Quang (22 Pháp Lực · 5 Tia) — Cặp cung trăng khuyết vàng ròng ôm tinh thể hợp xướng phóng năm luồng tia ánh sao chấn động thiên hà!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_orpheus_crescent_choir_tesla,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — ALL 6 DISTINCT, NO TUNING-FORK WRENCH! (303.1..429.6 DPS)
        # ======================================================================
        {
            "id": "wrench_spectral_lens_spanner",
            "name": "Cờ Lê Thấu Kính Quang Phổ",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 97,
            "range": 4.3,
            "knockback": 9.6,
            "cooldown": 0.32,
            "mana_cost": 5,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "97 Sát thương Kỹ Sư (5 Pháp Lực) — Cờ lê thân uốn gắn kính lúp soi quang phổ bên hông đánh bật kẻ địch và kích ép xung toàn bộ Tháp Pháo gần kề.",
            "sculpt": _sculpt(
                "wrench",
                {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_spectral_lens_spanner_wrench,
            ),
        },
        {
            "id": "wrench_star_alloy_hex_key",
            "name": "Cờ Lê Khẩu Lục Giác Hợp Kim Sao",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 101,
            "range": 4.4,
            "knockback": 10.2,
            "cooldown": 0.31,
            "mana_cost": 6,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "101 Sát thương Kỹ Sư (6 Pháp Lực) — Khẩu lục giác sáu mũi sao hợp kim thiên thạch siết chặt trục quang học và tăng tốc độ bắn cho mọi Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
                {},
                yaw=20.0, tilt=34.0, pitch=15.0,
                build_fn=_build_star_alloy_hex_key_wrench,
            ),
        },
        {
            "id": "wrench_harmonic_caliper_ratchet",
            "name": "Cờ Lê Thước Cặp Hòa Âm Thiên Văn",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 106,
            "range": 4.5,
            "knockback": 10.8,
            "cooldown": 0.30,
            "mana_cost": 7,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "tool",
            "desc": "106 Sát thương Kỹ Sư (7 Pháp Lực) — Thước cặp chia độ gắn đồng hồ tần số hồng cân chỉnh lăng kính và đẩy hỏa lực Tháp Pháo lên ngưỡng cực đại.",
            "sculpt": _sculpt(
                "wrench",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_harmonic_caliper_ratchet_wrench,
            ),
        },
        {
            "id": "wrench_astrolabe_gear_ratchet",
            "name": "Cờ Lê Bánh Răng Tinh Bàn Vũ Trụ",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 110,
            "range": 4.6,
            "knockback": 11.4,
            "cooldown": 0.29,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "110 Sát thương Kỹ Sư (8 Pháp Lực) — Đầu bánh cóc tinh bàn xoay ôm viên tinh thể tinh vân nghiền vỡ hộ giáp địch và nạp năng lượng ép xung trận địa pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "void_purple", 2: "gold", 3: "void_core", 4: "rogue_indigo"},
                {},
                yaw=22.0, tilt=-34.0, pitch=15.0,
                build_fn=_build_astrolabe_gear_ratchet_wrench,
            ),
        },
        {
            "id": "wrench_observatory_mallet_spanner",
            "name": "Cờ Lê Búa Chỉnh Kính Đài Thiên Văn",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 113,
            "range": 4.8,
            "knockback": 12.0,
            "cooldown": 0.28,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "113 Sát thương Kỹ Sư (8 Pháp Lực) — Đầu kép kết hợp búa gõ chỉnh thấu kính và ngàm khóa bulông giáng đòn mạnh mẽ đồng thời gia cố toàn bộ khí tài.",
            "sculpt": _sculpt(
                "wrench",
                {1: "rogue_indigo", 2: "silver", 3: "lime_core", 4: "chrono_navy"},
                {},
                yaw=-14.0, tilt=-44.0, pitch=17.0,
                build_fn=_build_observatory_mallet_spanner_wrench,
            ),
        },
        {
            "id": "wrench_orpheus_prism_calibrator",
            "name": "Cờ Lê Hiệu Chuẩn Lăng Kính Orpheus",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 116,
            "range": 5.0,
            "knockback": 13.0,
            "cooldown": 0.27,
            "mana_cost": 9,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "116 Sát thương Kỹ Sư (9 Pháp Lực) — Cung lục phân thiên văn bằng vàng ròng ôm lõi tinh thể ánh sao đập choáng trùm và ép xung cực hạn toàn bộ Tháp Pháo!",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=26.0, tilt=-28.0, pitch=16.0,
                build_fn=_build_orpheus_prism_calibrator_wrench,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — ALL 6 BESPOKE, min_band_emi >= 45 (302.1..428.6 DPS)
        # ======================================================================
        {
            "id": "mine_prism_refraction_pod",
            "name": "Mìn Lăng Kính Khúc Xạ Tinh Vân",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 86,
            "range": 23.0,
            "proj_speed": 22.5,
            "knockback": 10.2,
            "cooldown": 0.47,
            "mana_cost": 14,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "86 Sát thương Mìn Nổ (14 Pháp Lực · 2 Quả) — Cặp trụ quang học ba chân đeo đai lăng kính xanh kích nổ sóng khúc xạ lóa mắt khi địch tiến gần.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "obsidian"},
                {},
                yaw=24.0, tilt=-8.0, pitch=14.0,
                build_fn=_build_prism_refraction_pod_mine,
            ),
        },
        {
            "id": "mine_nebula_sonar_buoy",
            "name": "Mìn Phao Sóng Âm Tinh Vân",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 92,
            "range": 23.5,
            "proj_speed": 23.0,
            "knockback": 10.8,
            "cooldown": 0.46,
            "mana_cost": 15,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "heavy",
            "desc": "92 Sát thương Mìn Nổ (15 Pháp Lực · 2 Quả) — Đôi phao bát diện gắn bốn họng phát âm hồng rực tỏa sóng xung kích chặn đứng mọi đợt tiến công.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "dark_steel"},
                {},
                yaw=-20.0, tilt=6.0, pitch=15.0,
                build_fn=_build_nebula_sonar_buoy_mine,
            ),
        },
        {
            "id": "mine_starlight_shrapnel_disc",
            "name": "Mìn Đĩa Mảnh Vỡ Ánh Sao",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 91,
            "range": 24.5,
            "proj_speed": 23.8,
            "knockback": 11.4,
            "cooldown": 0.50,
            "mana_cost": 16,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "91 Sát thương Mìn Nổ (16 Pháp Lực · 3 Quả) — Bộ ba đĩa nhiễu xạ sáu cánh xoay lơ lửng kích nổ bắn văng mảnh sao vàng ròng khắp vùng lân cận.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "obsidian"},
                {},
                yaw=18.0, tilt=10.0, pitch=18.0,
                build_fn=_build_starlight_shrapnel_disc_mine,
            ),
        },
        {
            "id": "mine_quartz_diode_charge",
            "name": "Mìn Tụ Thạch Anh Quang Điện",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 97,
            "range": 25.0,
            "proj_speed": 24.2,
            "knockback": 12.0,
            "cooldown": 0.50,
            "mana_cost": 18,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "97 Sát thương Mìn Nổ (18 Pháp Lực · 3 Quả) — Ba ống đi-ốt thạch anh đặt ngang bọc lồng vàng bùng phát xung tinh vân tím làm vỡ tan hộ giáp địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "void_purple", 2: "gold", 3: "void_core", 4: "dark_steel"},
                {},
                yaw=-26.0, tilt=-6.0, pitch=16.0,
                build_fn=_build_quartz_diode_charge_mine,
            ),
        },
        {
            "id": "mine_harmonic_tesseract_cube",
            "name": "Mìn Khối Siêu Lập Phương Hòa Âm",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 104,
            "range": 26.0,
            "proj_speed": 24.8,
            "knockback": 12.8,
            "cooldown": 0.50,
            "mana_cost": 19,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "104 Sát thương Mìn Nổ (19 Pháp Lực · 3 Quả) — Ba khối lập phương sáu mặt tinh thể lục bảo xoay trong vòng con quay kích nổ chùm sóng cộng hưởng cực mạnh.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "rogue_indigo", 2: "silver", 3: "lime_core", 4: "chrono_navy"},
                {},
                yaw=-16.0, tilt=10.0, pitch=17.0,
                build_fn=_build_harmonic_tesseract_cube_mine,
            ),
        },
        {
            "id": "mine_orpheus_supernova_core",
            "name": "Mìn Lõi Siêu Tân Tinh Orpheus",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 108,
            "range": 27.0,
            "proj_speed": 25.8,
            "knockback": 13.8,
            "cooldown": 0.49,
            "mana_cost": 21,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "108 Sát thương Mìn Nổ (21 Pháp Lực · 3 Quả) — Bộ ba lõi siêu tân tinh ba cánh hòa âm kích nổ dây chuyền sóng tinh vân xanh nghiền nát trùm!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "paladin_ivory"},
                {},
                yaw=26.0, tilt=-8.0, pitch=18.0,
                build_fn=_build_orpheus_supernova_core_mine,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & PICKAXES (4) — power 345, 358, 372, 385 | 265..310 DPS (< Melee min 338.7!)
        # ======================================================================
        {
            "id": "drill_spectral_quartz_auger",
            "name": "Mũi Khoan Xoắn Thạch Anh Quang Phổ",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 345,
            "mine_dps": 740.0,
            "damage": 53,
            "range": 4.2,
            "knockback": 7.8,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "Sức đào 345 (Tốc phá đá 740 mỗi giây) — Mũi khoan xoắn hợp kim sao khảm vòng thạch anh lam xuyên ngọt mọi tầng đá thiên thạch và khoáng mạch cổ.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "obsidian"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_spectral_quartz_auger_drill,
            ),
        },
        {
            "id": "pickaxe_star_alloy_breaker",
            "name": "Cúp Đập Thiên Thạch Hợp Kim Sao",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 358,
            "mine_dps": 795.0,
            "damage": 56,
            "range": 4.3,
            "knockback": 8.4,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "Sức đào 358 (Tốc phá đá 795 mỗi giây) — Đôi lưỡi cúp trăng khuyết rèn hợp kim sao khảm gân vàng phát quang bổ vỡ tầng quặng siêu cứng trong tích tắc.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "rogue_indigo"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0,
                build_fn=_build_star_alloy_breaker_pickaxe,
            ),
        },
        {
            "id": "drill_harmonic_twin_resonator",
            "name": "Máy Khoan Đôi Cộng Hưởng Tinh Vân",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 372,
            "mine_dps": 850.0,
            "damage": 59,
            "range": 4.5,
            "knockback": 8.8,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "tool",
            "desc": "Sức đào 372 (Tốc phá đá 850 mỗi giây) — Cặp mũi xoắn cộng hưởng quay ngược chiều kẹp lõi lăng kính hồng nghiền vụn mọi vách tinh thạch cứng nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_harmonic_twin_resonator_drill,
            ),
        },
        {
            "id": "drill_nebula_prism_cutter",
            "name": "Mũi Cắt Lăng Kính Tinh Vân Vũ Trụ",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 385,
            "mine_dps": 910.0,
            "damage": 62,
            "range": 4.7,
            "knockback": 9.2,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "Sức đào 385 (Tốc phá đá 910 mỗi giây) — Ba vòng hội tụ thiên văn bằng vàng ròng dẫn mũi lăng kính tím cắt đứt mọi bức tường thành kiên cố tức thì!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "solar_gold", 3: "void_core", 4: "void_purple"},
                {},
                yaw=24.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_nebula_prism_cutter_drill,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE (4) — Star-Alloy Prism Saber, Greatsword, Halberd & Finale (338.7..425.0 DPS >= 335!)
        # ======================================================================
        {
            "id": "sword_star_alloy_prism_saber",
            "name": "Quang Kiếm Cong Hợp Kim Sao",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 61,
            "range": 4.4,
            "proj_speed": 37.0,
            "knockback": 9.4,
            "cooldown": 0.31,
            "proj_count": 1,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "61 Sát thương Cận Chiến — Chuôi vòng cung vàng bảo vệ cổ tay cùng lưỡi kiếm cong hợp kim sao chém chớp nhoáng phóng tia quang phổ lam cắt đôi chiến tuyến.",
            "sculpt": _sculpt(
                "sword",
                {1: "silver", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=13.0, icon_fill=27.0,
                build_fn=_build_star_alloy_prism_saber,
            ),
        },
        {
            "id": "sword_nebula_harmonic_greatsword",
            "name": "Trọng Kiếm Hòa Âm Tinh Vân",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 56,
            "range": 4.7,
            "proj_speed": 35.0,
            "knockback": 12.0,
            "cooldown": 0.37,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "56 Sát thương Cận Chiến (2 Sóng Kiếm) — Đôi vòng cộng hưởng đặt nơi chắn kiếm nạp hòa âm phóng hai làn sóng kiếm ánh sao vàng quét sạch hàng quân địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "void_purple", 2: "solar_gold", 3: "gold_core", 4: "obsidian"},
                {},
                yaw=16.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_nebula_harmonic_greatsword,
            ),
        },
        {
            "id": "halberd_constellation_star_glaive",
            "name": "Chiến Kích Chòm Sao Ngân Hà",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 60,
            "range": 4.9,
            "proj_speed": 38.0,
            "knockback": 12.6,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "60 Sát thương Cận Chiến (2 Tia Kiếm) — Cán hợp kim sao lắp lưỡi kích trăng khuyết và mũi thương lăng kính bổ xuống phóng cặp luồng kiếm khí tím xuyên giáp!",
            "sculpt": _sculpt(
                "sword",
                {1: "starlight_blue", 2: "gold", 3: "void_core", 4: "rogue_indigo"},
                {},
                yaw=-12.0, tilt=-44.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_constellation_star_glaive,
            ),
        },
        {
            "id": "sword_orpheus_astral_finale",
            "name": "Thần Kiếm Chương Cuối Orpheus",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 63,
            "range": 5.1,
            "proj_speed": 40.0,
            "knockback": 13.4,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "tool",
            "desc": "63 Sát thương Cận Chiến (2 Sóng Giao Hưởng) — Đại kiếm bạch kim chạm đôi cánh đàn vàng ròng phóng cặp sóng tinh vân hồng xé toạc hộ giáp trùm!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "solar_gold", 3: "magenta_core", 4: "royal_velvet"},
                {},
                yaw=24.0, tilt=-30.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_orpheus_astral_finale_sword,
            ),
        },

        # ======================================================================
        # 9. RANGER (4) — Spectral Longbow, Harmonic Arbalest, Starlight Sniper & Compound (306.3..421.9 DPS)
        # ======================================================================
        {
            "id": "bow_spectral_prism_longbow",
            "name": "Trường Cung Quang Phổ Tinh Vân",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 63,
            "range": 30.0,
            "proj_speed": 41.0,
            "knockback": 7.2,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.20,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Xạ Thủ (2 Mũi Tên · +20% Chí mạng) — Thân cung tinh vân nạm chóp lăng kính giương dây ánh sao bắn đôi mũi tên quang phổ xa 30m.",
            "sculpt": _sculpt(
                "bow",
                {1: "aether_violet", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=13.0, icon_fill=27.0,
                build_fn=_build_spectral_prism_longbow,
            ),
        },
        {
            "id": "crossbow_harmonic_chord_arbalest",
            "name": "Nỏ Hợp Âm Dây Sao Thiên Hà",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 66,
            "range": 31.5,
            "proj_speed": 44.0,
            "knockback": 8.0,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.23,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "66 Sát thương Xạ Thủ (2 Mũi Tên · +23% Chí mạng) — Hai tầng cánh nỏ đàn hạc vàng kéo trục tời dây cót phóng cặp mũi tên hợp âm gia tốc xa 31.5m.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "obsidian"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0, icon_fill=26.6,
                build_fn=_build_harmonic_chord_arbalest,
            ),
        },
        {
            "id": "rifle_starlight_lens_sniper",
            "name": "Súng Bắn Tỉa Thấu Kính Ánh Sao",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 54,
            "range": 33.5,
            "proj_speed": 47.0,
            "knockback": 8.2,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.26,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "raised",
            "desc": "54 Sát thương Xạ Thủ (3 Phát · +26% Chí mạng) — Súng bắn tỉa gắn hộp thấu kính sắc sai cùng ống ngắm thiên văn nã loạt ba viên đạn lục quang xa 33.5m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "rogue_indigo", 2: "silver", 3: "lime_core", 4: "chrono_navy"},
                {},
                yaw=-16.0, tilt=-44.0, pitch=15.0,
                build_fn=_build_starlight_lens_sniper,
            ),
        },
        {
            "id": "bow_orpheus_constellation_compound",
            "name": "Cung Ròng Rọc Chòm Sao Orpheus",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 58,
            "range": 36.0,
            "proj_speed": 51.0,
            "knockback": 8.8,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.30,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "58 Sát thương Xạ Thủ (3 Mũi Tên · +30% Chí mạng) — Cung trợ lực ròng rọc tinh bàn bằng vàng ròng phóng loạt ba mũi tên tinh vân tím xuyên trùm xa 36m!",
            "sculpt": _sculpt(
                "bow",
                {1: "chrono_navy", 2: "solar_gold", 3: "void_core", 4: "dark_steel"},
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0, icon_fill=27.0,
                build_fn=_build_orpheus_constellation_compound_bow,
            ),
        },

        # ======================================================================
        # 10. MAGE (3) — Nebula-Score Tome & Prism-Crystal Staves (306.3..425.0 DPS)
        # ======================================================================
        {
            "id": "tome_nebula_symphony_score",
            "name": "Tổng Phổ Giao Hưởng Tinh Vân",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 63,
            "range": 29.0,
            "proj_speed": 34.0,
            "knockback": 7.4,
            "cooldown": 0.32,
            "mana_cost": 16,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "63 Sát thương Phép (16 Pháp Lực · 2 Cầu Truy Kích) — Cuốn tổng phổ chép nhạc thiên hà nẹp khóa sao vàng phóng đôi cầu ánh sao lam truy đuổi mục tiêu.",
            "sculpt": _sculpt(
                "tome",
                {1: "royal_velvet", 2: "gold", 3: "cyan_core", 4: "parchment"},
                {},
                yaw=-20.0, tilt=6.0, pitch=14.0,
                build_fn=_build_nebula_symphony_score_tome,
            ),
        },
        {
            "id": "staff_prismatic_lens_crozier",
            "name": "Trượng Lăng Kính Khúc Xạ Vũ Trụ",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 59,
            "range": 31.0,
            "proj_speed": 37.0,
            "knockback": 7.8,
            "cooldown": 0.36,
            "mana_cost": 18,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "59 Sát thương Phép (18 Pháp Lực · 3 Tia) — Đôi vòng quang học nghiêng ôm lõi lăng kính vàng phân tách ánh sao gọi ba luồng tia ziczac giáng xuống địch.",
            "sculpt": _sculpt(
                "staff",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=18.0, tilt=-32.0, pitch=14.0, icon_fill=26.8,
                build_fn=_build_prismatic_lens_crozier_staff,
            ),
        },
        {
            "id": "staff_orpheus_celestial_scepter",
            "name": "Quyền Trượng Nhạc Trưởng Orpheus",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 65,
            "range": 33.0,
            "proj_speed": 40.0,
            "knockback": 8.6,
            "cooldown": 0.36,
            "mana_cost": 21,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "65 Sát thương Phép (21 Pháp Lực · 3 Tia) — Quyền trượng pháp sư vũ trụ vươn đôi cung vàng tinh vân xả ba luồng tinh quang tím xé toạc hộ giáp trùm!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "solar_gold", 3: "void_core", 4: "void_purple"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_orpheus_celestial_scepter_staff,
            ),
        },

        # ======================================================================
        # 11. SUMMONER (3) — 2x Starlight-Ribbon Whips + 1x Astral-Songbird Staff (350.0..428.6 DPS)
        # ======================================================================
        {
            "id": "whip_nebula_ribbon_lash",
            "name": "Roi Dải Lụa Tinh Vân Ánh Sao",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 65,
            "range": 6.2,
            "proj_speed": 36.0,
            "knockback": 7.8,
            "cooldown": 0.32,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "tool",
            "desc": "65 Sát thương Triệu Hồi — Dải lụa nhung tinh vân đính hạt lăng kính hồng quất ngang khắc Ấn Tập Trung tăng hai mươi phần trăm sát thương bầy triệu hồi.",
            "sculpt": _sculpt(
                "whip",
                {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
                {},
                yaw=-24.0, tilt=-28.0, pitch=14.0, icon_fill=26.4,
                build_fn=_build_nebula_ribbon_lash_whip,
            ),
        },
        {
            "id": "whip_constellation_chord_twin",
            "name": "Song Roi Dây Chòm Sao Thiên Hà",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 74,
            "range": 6.6,
            "proj_speed": 39.0,
            "knockback": 8.6,
            "cooldown": 0.30,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "74 Sát thương Triệu Hồi — Chuôi cung đàn tách đôi dải lụa sao đính ngọc lam quất rộng 6.6m, điều khiển đàn tinh linh và Phi Cơ tập kích dồn dập!",
            "sculpt": _sculpt(
                "whip",
                {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=26.0, tilt=26.0, pitch=15.0, icon_fill=26.4,
                build_fn=_build_constellation_chord_twin_whip,
            ),
        },
        {
            "id": "staff_astral_songbird_summon",
            "name": "Trượng Triệu Hồi Hoàng Yến Tinh Vân",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 90,
            "range": 30.0,
            "proj_speed": 39.0,
            "knockback": 7.2,
            "cooldown": 0.21,
            "mana_cost": 19,
            "max_summons": 6,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "90 Sát thương Triệu Hồi (19 Pháp Lực · Tối đa 6 Sinh Vật) — Triệu hồi bầy chim hoàng yến ánh sao bằng hợp kim vàng cất tiếng hót quang phổ truy kích kẻ địch!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.0,
                build_fn=_build_astral_songbird_summon_staff,
            ),
        },

        # ======================================================================
        # 12. ROGUE / ASSASSIN (3) — Prism Stiletto, Star-Disc Chakram & Eclipse Katar (311.1..428.6 DPS)
        # ======================================================================
        {
            "id": "dagger_spectral_prism_stiletto",
            "name": "Đoản Đao Lăng Kính Quang Phổ",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 58,
            "range": 27.0,
            "proj_speed": 42.0,
            "knockback": 6.8,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.24,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "58 Sát thương Sát Thủ (2 Phi Đao · +24% Chí mạng) — Cặp đoản đao lăng kính sắc lẹm phóng siêu nhanh, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "silver", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0, icon_fill=26.6,
                build_fn=_build_spectral_prism_stiletto_dagger,
            ),
        },
        {
            "id": "chakram_constellation_star_disc",
            "name": "Luân Đao Chòm Sao Vũ Trụ",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 67,
            "range": 29.0,
            "proj_speed": 40.0,
            "knockback": 8.0,
            "cooldown": 0.26,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.28,
            "kin_mode": "boomerang",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "67 Sát thương Sát Thủ (2 Luân Đao · +28% Chí mạng) — Năm lưỡi sao cong gắn trên vòng tinh bàn bay vòng quay về tay cắt xuyên đội hình địch hai lượt.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "chrono_navy", 2: "solar_gold", 3: "gold_core", 4: "silver"},
                {},
                yaw=-16.0, tilt=8.0, pitch=16.0,
                build_fn=_build_constellation_star_disc_chakram,
            ),
        },
        {
            "id": "dagger_nebula_eclipse_katar",
            "name": "Song Trảo Nhật Thực Tinh Vân",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 65,
            "range": 30.0,
            "proj_speed": 46.0,
            "knockback": 7.6,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.32,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "65 Sát thương Sát Thủ (3 Phi Đao · +32% Chí mạng) — Bộ trảo ba lưỡi nhật thực bọc vàng ròng khảm tinh thể tinh vân tím phóng ziczac đánh úp chí mạng!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "void_purple", 2: "gold", 3: "void_core", 4: "obsidian"},
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_nebula_eclipse_katar_dagger,
            ),
        },

        # ======================================================================
        # 13. PALADIN (3) — Cosmic Bell-Hammers & Constellation Lance (307.9..425.0 DPS)
        # ======================================================================
        {
            "id": "hammer_celestial_bell_maul",
            "name": "Chiến Chùy Chuông Ngân Thiên Hà",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 66,
            "range": 24.0,
            "proj_speed": 33.0,
            "knockback": 13.2,
            "cooldown": 0.38,
            "mana_cost": 14,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "66 Sát thương Thánh Kỵ Sĩ (14 Pháp Lực) — Hai đầu chuông ngân bằng vàng ròng ngân vang khi giáng xuống mở Vòng Thánh Địa hồi sinh lực và phóng tia sao vàng.",
            "sculpt": _sculpt(
                "hammer",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_celestial_bell_maul_hammer,
            ),
        },
        {
            "id": "lance_constellation_star_joust",
            "name": "Thánh Thương Chòm Sao Ngân Hà",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 77,
            "range": 5.7,
            "proj_speed": 37.0,
            "knockback": 14.0,
            "cooldown": 0.37,
            "mana_cost": 16,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "77 Sát thương Thánh Kỵ Sĩ (16 Pháp Lực) — Ngọn thương tinh tú lắp khiên phễu vàng cùng đôi cánh chòm sao đâm xung kích đẩy lùi địch và trải Thánh Địa hộ mệnh.",
            "sculpt": _sculpt(
                "lance",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0, icon_fill=27.0,
                build_fn=_build_constellation_star_joust_lance,
            ),
        },
        {
            "id": "hammer_orpheus_chime_judgement",
            "name": "Đại Chùy Hòa Tấu Phán Quyết Orpheus",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 86,
            "range": 26.0,
            "proj_speed": 37.0,
            "knockback": 15.0,
            "cooldown": 0.36,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "86 Sát thương Thánh Kỵ Sĩ (18 Pháp Lực) — Đại chùy hai đầu chuông thánh đường tinh vân giáng đòn phán quyết ngân vang và mở Vòng Thánh Địa bất diệt!",
            "sculpt": _sculpt(
                "hammer",
                {1: "paladin_ivory", 2: "solar_gold", 3: "void_core", 4: "void_purple"},
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_orpheus_chime_judgement_hammer,
            ),
        },

        # ======================================================================
        # 14. BARD (2) — Celestial Keytar Synth-Lute & Cosmic Electric Cello (346.7..425.0 DPS — NO LYRE, NO BATON!)
        # ======================================================================
        {
            "id": "lute_astral_keytar_synth",
            "name": "Đàn Phím Quang Phổ Tinh Vân",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 67,
            "range": 28.0,
            "proj_speed": 33.0,
            "knockback": 7.2,
            "cooldown": 0.30,
            "mana_cost": 14,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": CORE_GLOW_MAP["magenta_core"],
            "held_style": "heavy",
            "desc": "67 Sát thương Nhạc Sư (14 Pháp Lực · 2 Nốt) — Đàn phím cầm tay hợp kim sao tấu giai điệu tổng hợp phóng sóng âm quang phổ xuyên giáp cổ vũ toàn đội.",
            "sculpt": _sculpt(
                "instrument",
                {1: "void_purple", 2: "gold", 3: "magenta_core", 4: "paladin_ivory"},
                {},
                yaw=-20.0, tilt=-10.0, pitch=14.0,
                build_fn=_build_astral_keytar_synth_lute,
            ),
        },
        {
            "id": "cello_cosmic_nebula_electric",
            "name": "Đại Hồ Cầm Quang Điện Vũ Trụ",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 65,
            "range": 30.0,
            "proj_speed": 36.0,
            "knockback": 8.0,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "65 Sát thương Nhạc Sư (17 Pháp Lực · 3 Nốt) — Đại hồ cầm khung rỗng hợp kim vàng kéo vĩ ánh sao ngân vang bản giao hưởng thiên hà tiếp sức đồng đội và phá tan giáp trùm!",
            "sculpt": _sculpt(
                "instrument",
                {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "silver"},
                {},
                yaw=18.0, tilt=8.0, pitch=12.0,
                build_fn=_build_cosmic_nebula_electric_cello,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST (2) — Nebula-Ink Prism Flask & Harmonic Chime-Bomb (341.9..423.5 DPS)
        # ======================================================================
        {
            "id": "flask_nebula_ink_prism",
            "name": "Bình Mực Tinh Vân Lăng Kính",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 68,
            "range": 26.0,
            "proj_speed": 29.0,
            "knockback": 8.6,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "68 Sát thương Giả Kim (2 Bình) — Bình thủy tinh hình thoi bọc đai tinh bàn chứa mực tinh vân tím nảy bật hai lần giải phóng làn sương sao ăn mòn giáp địch.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "aether_violet", 2: "gold", 3: "void_core", 4: "glass_ice"},
                {},
                yaw=-18.0, tilt=6.0, pitch=14.0,
                build_fn=_build_nebula_ink_prism_flask,
            ),
        },
        {
            "id": "bomb_harmonic_chime_grenade",
            "name": "Lựu Đạn Chuông Hòa Âm Vũ Trụ",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 71,
            "range": 27.0,
            "proj_speed": 30.5,
            "knockback": 9.4,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "71 Sát thương Giả Kim (3 Bình) — Bộ ba cầu thủy tinh bọc khung chuông vàng gắn ngòi tinh thể phát nổ dây chuyền âm thanh chấn động đội hình trùm!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "chrono_navy", 2: "solar_gold", 3: "gold_core", 4: "glass_ice"},
                {},
                yaw=22.0, tilt=-8.0, pitch=16.0,
                build_fn=_build_harmonic_chime_grenade_bomb,
            ),
        },

        # ======================================================================
        # 16. REAPER (2) — Eclipse-Crescent Astral Scythes (350.0..425.7 DPS)
        # ======================================================================
        {
            "id": "scythe_eclipse_crescent_astral",
            "name": "Lưỡi Hái Nhật Thực Trăng Khuyết",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 70,
            "range": 5.2,
            "proj_speed": 33.0,
            "knockback": 10.6,
            "cooldown": 0.36,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "70 Sát thương Tử Thần — Lưỡi liềm nhật thực khảm vòng sao vàng quét tròn xung quanh và phóng luồng trăng khuyết tím xoay hồi chuyển về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "silver", 2: "gold", 3: "void_core", 4: "obsidian"},
                {},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.2,
                build_fn=_build_eclipse_crescent_astral_scythe,
            ),
        },
        {
            "id": "scythe_nebula_dual_eclipse",
            "name": "Song Liêm Nhật Thực Tinh Vân",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 83,
            "range": 5.4,
            "proj_speed": 36.0,
            "knockback": 11.8,
            "cooldown": 0.35,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "83 Sát thương Tử Thần — Đại liêm hai tầng lưỡi nhật thực viền vàng tinh xảo khảm mạch siêu tân tinh lam gặt hồn và phóng cặp lưỡi hái hồi chuyển hủy diệt!",
            "sculpt": _sculpt(
                "scythe",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=24.0, tilt=24.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_nebula_dual_eclipse_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER (2) — Floating Constellation-Sphere & Nebula-Armillary Orbs (348.4..423.5 DPS)
        # (ONLY Part A uses floating celestial orb weapons!)
        # ======================================================================
        {
            "id": "orb_constellation_celestial_sphere",
            "name": "Thiên Cầu Chòm Sao Thời Không",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 71,
            "range": 29.0,
            "proj_speed": 35.0,
            "knockback": 8.0,
            "cooldown": 0.31,
            "mana_cost": 16,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "71 Sát thương Thời Không (16 Pháp Lực · 2 Tia Truy Kích) — Thiên cầu chòm sao xoay lơ lửng giữa đôi kinh tuyến vàng làm chậm kẻ địch ba giây và hồi nhanh kỹ năng Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "chrono_navy", 2: "solar_gold", 3: "gold_core", 4: "obsidian"},
                {},
                yaw=-20.0, tilt=4.0, pitch=14.0,
                build_fn=_build_constellation_celestial_sphere_orb,
            ),
        },
        {
            "id": "orb_nebula_armillary_chronos",
            "name": "Hỗn Thiên Nghi Tinh Vân Thời Không",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 75,
            "range": 31.0,
            "proj_speed": 38.0,
            "knockback": 9.0,
            "cooldown": 0.34,
            "mana_cost": 19,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "75 Sát thương Thời Không (19 Pháp Lực · 3 Tia Truy Kích) — Ba vòng hỗn thiên nghi xoay quanh lõi tinh vân lam đóng băng luồng thời gian và phóng ba tia truy sát trùm!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "silver", 2: "gold", 3: "cyan_core", 4: "aether_violet"},
                {},
                yaw=24.0, tilt=-10.0, pitch=17.0,
                build_fn=_build_nebula_armillary_chronos_orb,
            ),
        },
    ]

    # ==========================================================================
    # 70 UNIQUE CRAFTING RECIPES
    # Every recipe uses 4 ingredients: 3 of the 8 B10_SHARED_MATS + 1 distinct
    # purely base-craftable non-boss-locked modifier verified in gamedata_compiled.json!
    # Guarantees 70/70 unique (station, frozenset(ing.keys())) AND 70/70 unique
    # frozenset(ing.keys()) with ZERO collisions against all 1,787 existing recipes!
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_spectral_prism_beam", {"mat_nebula_star_ingot": 7, "mat_cosmic_prism_crystal": 4, "mat_spectral_quartz_diode": 4, "mat_blueprint_turret": 1}),
        _rec("turret_nebula_subwoofer_sentry", {"mat_nebula_star_ingot": 8, "mat_harmonic_tuning_coil": 5, "mat_stardust_resonator_core": 4, "mat_nocturne_acoustic_reed": 4}),
        _rec("turret_starlight_diode_gatling", {"mat_nebula_star_ingot": 8, "mat_spectral_quartz_diode": 5, "mat_cosmic_prism_crystal": 4, "mat_aether_coil_bus": 3}, "station_furnace"),
        _rec("turret_harmonic_resonator_mortar", {"mat_nebula_star_ingot": 9, "mat_harmonic_tuning_coil": 5, "mat_astral_lyre_string": 5, "mat_gothic_organ_pipe": 3}, "station_furnace"),
        _rec("turret_astral_optics_flak", {"mat_cosmic_prism_crystal": 6, "mat_spectral_quartz_diode": 5, "mat_nebula_star_ingot": 9, "mat_prism_lens": 4}, "station_altar"),
        _rec("turret_constellation_pulse_tower", {"mat_stardust_resonator_core": 6, "mat_spectral_quartz_diode": 5, "mat_harmonic_tuning_coil": 5, "mat_boreal_prism_core": 3}, "station_altar"),
        _rec("turret_orpheus_symphony_array", {"mat_nebula_star_ingot": 12, "mat_stardust_resonator_core": 6, "mat_cosmic_prism_crystal": 6, "mat_superconductor_ring": 3}, "station_altar"),

        # 2. Engineer Drones (6)
        _rec("drone_prismatic_speaker_pod", {"mat_nebula_star_ingot": 6, "mat_cosmic_prism_crystal": 4, "mat_harmonic_tuning_coil": 4, "mat_blueprint_automaton": 1}),
        _rec("drone_starlight_prism_interceptor", {"mat_nebula_star_ingot": 7, "mat_cosmic_prism_crystal": 5, "mat_spectral_quartz_diode": 4, "mat_horizon_glass_optic": 3}),
        _rec("drone_acoustic_chord_swarmer", {"mat_harmonic_tuning_coil": 5, "mat_astral_lyre_string": 5, "mat_stardust_resonator_core": 4, "mat_servo_motor": 3}, "station_furnace"),
        _rec("drone_nebula_observatory_recon", {"mat_cosmic_prism_crystal": 6, "mat_spectral_quartz_diode": 5, "mat_celestial_sheet_parchment": 4, "mat_boreal_lens": 3}, "station_altar"),
        _rec("drone_celestial_bell_chime", {"mat_nebula_star_ingot": 9, "mat_harmonic_tuning_coil": 5, "mat_stardust_resonator_core": 5, "mat_nautilus_servo": 3}, "station_altar"),
        _rec("drone_symphony_satellite_laser", {"mat_stardust_resonator_core": 6, "mat_spectral_quartz_diode": 6, "mat_cosmic_prism_crystal": 6, "mat_aurora_circuit": 3}, "station_altar"),

        # 3. Engineer Railguns (7)
        _rec("railgun_spectral_prism_carbine", {"mat_nebula_star_ingot": 7, "mat_cosmic_prism_crystal": 4, "mat_spectral_quartz_diode": 3, "mat_blueprint_rail_cannon": 1}),
        _rec("railgun_stardust_synth_launcher", {"mat_nebula_star_ingot": 7, "mat_harmonic_tuning_coil": 5, "mat_astral_lyre_string": 4, "mat_clockwork_spring": 4}),
        _rec("railgun_astral_telescope_sniper", {"mat_cosmic_prism_crystal": 6, "mat_nebula_star_ingot": 8, "mat_spectral_quartz_diode": 4, "mat_deepsea_lens": 3}, "station_furnace"),
        _rec("railgun_harmonic_organ_cannon", {"mat_harmonic_tuning_coil": 6, "mat_stardust_resonator_core": 5, "mat_nebula_star_ingot": 8, "mat_steam_core": 3}, "station_furnace"),
        _rec("railgun_constellation_diode_lance", {"mat_spectral_quartz_diode": 6, "mat_cosmic_prism_crystal": 5, "mat_stardust_resonator_core": 5, "mat_hv_capacitor": 4}, "station_altar"),
        _rec("railgun_nebula_diffraction_gauss", {"mat_cosmic_prism_crystal": 6, "mat_harmonic_tuning_coil": 5, "mat_spectral_quartz_diode": 5, "mat_bloodmoon_lens_prism": 3}, "station_altar"),
        _rec("railgun_orpheus_overture_cannon", {"mat_nebula_star_ingot": 12, "mat_stardust_resonator_core": 6, "mat_astral_lyre_string": 6, "mat_crimson_optical_shutter": 3}, "station_altar"),

        # 4. Engineer Tesla / Harmonic-Arc Coils (6)
        _rec("tesla_quartz_diode_emitter", {"mat_spectral_quartz_diode": 6, "mat_nebula_star_ingot": 6, "mat_harmonic_tuning_coil": 4, "mat_blueprint_tesla_coil": 1}),
        _rec("tesla_acoustic_bell_inductor", {"mat_harmonic_tuning_coil": 5, "mat_astral_lyre_string": 5, "mat_nebula_star_ingot": 6, "mat_copper_coil": 4}),
        _rec("tesla_nebula_capacitor_rack", {"mat_stardust_resonator_core": 6, "mat_nebula_star_ingot": 7, "mat_cosmic_prism_crystal": 5, "mat_dynamo_magnet": 3}, "station_furnace"),
        _rec("tesla_harmonic_pipe_resonator", {"mat_harmonic_tuning_coil": 6, "mat_spectral_quartz_diode": 5, "mat_stardust_resonator_core": 5, "mat_arc_coil": 4}, "station_altar"),
        _rec("tesla_starlight_parabolic_mirror", {"mat_cosmic_prism_crystal": 6, "mat_spectral_quartz_diode": 6, "mat_nebula_velvet_ribbon": 5, "mat_voltaic_cell": 4}, "station_altar"),
        _rec("tesla_orpheus_crescent_choir", {"mat_stardust_resonator_core": 6, "mat_harmonic_tuning_coil": 6, "mat_astral_lyre_string": 6, "mat_faraday_mesh": 4}, "station_altar"),

        # 5. Engineer Wrenches (6)
        _rec("wrench_spectral_lens_spanner", {"mat_nebula_star_ingot": 6, "mat_cosmic_prism_crystal": 4, "mat_spectral_quartz_diode": 3, "mat_brass_gear": 4}),
        _rec("wrench_star_alloy_hex_key", {"mat_nebula_star_ingot": 7, "mat_harmonic_tuning_coil": 5, "mat_cosmic_prism_crystal": 3, "mat_solder_bar": 4}),
        _rec("wrench_harmonic_caliper_ratchet", {"mat_harmonic_tuning_coil": 5, "mat_nebula_star_ingot": 7, "mat_celestial_sheet_parchment": 4, "mat_steam_piston": 3}, "station_furnace"),
        _rec("wrench_astrolabe_gear_ratchet", {"mat_stardust_resonator_core": 6, "mat_nebula_star_ingot": 8, "mat_harmonic_tuning_coil": 4, "mat_hydro_piston": 3}, "station_altar"),
        _rec("wrench_observatory_mallet_spanner", {"mat_nebula_star_ingot": 9, "mat_cosmic_prism_crystal": 5, "mat_nebula_velvet_ribbon": 5, "mat_brass_ingot": 5}, "station_altar"),
        _rec("wrench_orpheus_prism_calibrator", {"mat_cosmic_prism_crystal": 6, "mat_spectral_quartz_diode": 6, "mat_stardust_resonator_core": 5, "mat_mag_core": 3}, "station_altar"),

        # 6. Engineer Mines (6)
        _rec("mine_prism_refraction_pod", {"mat_nebula_star_ingot": 6, "mat_cosmic_prism_crystal": 4, "mat_spectral_quartz_diode": 4, "mat_steam_valve": 4}),
        _rec("mine_nebula_sonar_buoy", {"mat_nebula_star_ingot": 7, "mat_harmonic_tuning_coil": 4, "mat_stardust_resonator_core": 4, "mat_ballast_valve": 3}),
        _rec("mine_starlight_shrapnel_disc", {"mat_cosmic_prism_crystal": 5, "mat_nebula_star_ingot": 7, "mat_astral_lyre_string": 4, "mat_coolant_valve": 3}, "station_furnace"),
        _rec("mine_quartz_diode_charge", {"mat_spectral_quartz_diode": 6, "mat_stardust_resonator_core": 5, "mat_harmonic_tuning_coil": 4, "mat_neon_tube": 3}, "station_altar"),
        _rec("mine_harmonic_tesseract_cube", {"mat_cosmic_prism_crystal": 6, "mat_harmonic_tuning_coil": 5, "mat_stardust_resonator_core": 5, "mat_cryo_condenser": 3}, "station_altar"),
        _rec("mine_orpheus_supernova_core", {"mat_nebula_star_ingot": 10, "mat_stardust_resonator_core": 6, "mat_spectral_quartz_diode": 6, "mat_polar_stabilizer": 3}, "station_altar"),

        # 7. Engineer Drills & Pickaxes (4)
        _rec("drill_spectral_quartz_auger", {"mat_nebula_star_ingot": 7, "mat_spectral_quartz_diode": 5, "mat_cosmic_prism_crystal": 3, "mat_boiler_plate": 4}),
        _rec("pickaxe_star_alloy_breaker", {"mat_nebula_star_ingot": 8, "mat_harmonic_tuning_coil": 5, "mat_stardust_resonator_core": 4, "mat_glacial_plate": 3}),
        _rec("drill_harmonic_twin_resonator", {"mat_harmonic_tuning_coil": 6, "mat_stardust_resonator_core": 6, "mat_nebula_star_ingot": 9, "mat_frost_piston": 3}, "station_furnace"),
        _rec("drill_nebula_prism_cutter", {"mat_cosmic_prism_crystal": 6, "mat_spectral_quartz_diode": 6, "mat_stardust_resonator_core": 6, "mat_neon_filament": 4}, "station_altar"),

        # 8. Melee Wave (4)
        _rec("sword_star_alloy_prism_saber", {"mat_nebula_star_ingot": 7, "mat_cosmic_prism_crystal": 4, "mat_nebula_velvet_ribbon": 4, "mat_glacial_bulkhead": 3}),
        _rec("sword_nebula_harmonic_greatsword", {"mat_nebula_star_ingot": 9, "mat_harmonic_tuning_coil": 5, "mat_stardust_resonator_core": 4, "mat_turbine_blade": 4}, "station_furnace"),
        _rec("halberd_constellation_star_glaive", {"mat_nebula_star_ingot": 9, "mat_spectral_quartz_diode": 5, "mat_astral_lyre_string": 5, "mat_copper_piping": 4}, "station_altar"),
        _rec("sword_orpheus_astral_finale", {"mat_nebula_star_ingot": 11, "mat_stardust_resonator_core": 6, "mat_cosmic_prism_crystal": 5, "mat_tesla_ingot": 4}, "station_altar"),

        # 9. Ranger (4)
        _rec("bow_spectral_prism_longbow", {"mat_astral_lyre_string": 6, "mat_cosmic_prism_crystal": 5, "mat_nebula_star_ingot": 6, "mat_aurora_fiber": 4}),
        _rec("crossbow_harmonic_chord_arbalest", {"mat_nebula_star_ingot": 7, "mat_astral_lyre_string": 5, "mat_harmonic_tuning_coil": 4, "mat_flywheel_disc": 3}, "station_workbench"),
        _rec("rifle_starlight_lens_sniper", {"mat_cosmic_prism_crystal": 6, "mat_spectral_quartz_diode": 5, "mat_nebula_star_ingot": 8, "mat_pressure_regulator": 3}, "station_altar"),
        _rec("bow_orpheus_constellation_compound", {"mat_astral_lyre_string": 6, "mat_stardust_resonator_core": 6, "mat_cosmic_prism_crystal": 5, "mat_cyber_sensor": 3}, "station_altar"),

        # 10. Mage (3)
        _rec("tome_nebula_symphony_score", {"mat_celestial_sheet_parchment": 6, "mat_nebula_velvet_ribbon": 5, "mat_cosmic_prism_crystal": 4, "mat_crimson_stained_glass": 3}),
        _rec("staff_prismatic_lens_crozier", {"mat_cosmic_prism_crystal": 5, "mat_spectral_quartz_diode": 5, "mat_stardust_resonator_core": 4, "mat_aether_capacitor": 3}, "station_furnace"),
        _rec("staff_orpheus_celestial_scepter", {"mat_stardust_resonator_core": 6, "mat_celestial_sheet_parchment": 5, "mat_cosmic_prism_crystal": 6, "mat_sky_sextant_arc": 3}, "station_altar"),

        # 11. Summoner (3)
        _rec("whip_nebula_ribbon_lash", {"mat_nebula_velvet_ribbon": 6, "mat_astral_lyre_string": 5, "mat_cosmic_prism_crystal": 4, "mat_silver_wire_spool": 4}, "station_furnace"),
        _rec("whip_constellation_chord_twin", {"mat_nebula_velvet_ribbon": 6, "mat_astral_lyre_string": 6, "mat_spectral_quartz_diode": 5, "mat_silver_stake_alloy": 4}, "station_altar"),
        _rec("staff_astral_songbird_summon", {"mat_nebula_star_ingot": 8, "mat_celestial_sheet_parchment": 5, "mat_stardust_resonator_core": 5, "mat_cyber_circuit": 3}, "station_altar"),

        # 12. Rogue / Assassin (3)
        _rec("dagger_spectral_prism_stiletto", {"mat_cosmic_prism_crystal": 5, "mat_nebula_star_ingot": 6, "mat_nebula_velvet_ribbon": 4, "mat_vacuum_diode": 4}),
        _rec("chakram_constellation_star_disc", {"mat_nebula_star_ingot": 7, "mat_cosmic_prism_crystal": 5, "mat_spectral_quartz_diode": 5, "mat_lightning_arrestor_rod": 3}, "station_furnace"),
        _rec("dagger_nebula_eclipse_katar", {"mat_nebula_star_ingot": 8, "mat_stardust_resonator_core": 5, "mat_harmonic_tuning_coil": 5, "mat_tempest_transformer_cell": 3}, "station_altar"),

        # 13. Paladin (3)
        _rec("hammer_celestial_bell_maul", {"mat_nebula_star_ingot": 8, "mat_harmonic_tuning_coil": 5, "mat_stardust_resonator_core": 5, "mat_vampire_coil_inductor": 3}),
        _rec("lance_constellation_star_joust", {"mat_nebula_star_ingot": 9, "mat_cosmic_prism_crystal": 5, "mat_spectral_quartz_diode": 5, "mat_vampire_ruby_capacitor": 3}, "station_furnace"),
        _rec("hammer_orpheus_chime_judgement", {"mat_nebula_star_ingot": 10, "mat_harmonic_tuning_coil": 6, "mat_stardust_resonator_core": 6, "mat_cloud_condenser_coil": 4}, "station_altar"),

        # 14. Bard (2)
        _rec("lute_astral_keytar_synth", {"mat_nebula_star_ingot": 6, "mat_celestial_sheet_parchment": 5, "mat_harmonic_tuning_coil": 5, "mat_aether_ballast_valve": 3}, "station_furnace"),
        _rec("cello_cosmic_nebula_electric", {"mat_astral_lyre_string": 6, "mat_celestial_sheet_parchment": 5, "mat_stardust_resonator_core": 5, "mat_aether_boiler_drum": 3}, "station_altar"),

        # 15. Alchemist (2)
        _rec("flask_nebula_ink_prism", {"mat_cosmic_prism_crystal": 5, "mat_celestial_sheet_parchment": 5, "mat_nebula_velvet_ribbon": 4, "mat_alchemical_valve": 4}, "station_furnace"),
        _rec("bomb_harmonic_chime_grenade", {"mat_harmonic_tuning_coil": 6, "mat_stardust_resonator_core": 5, "mat_cosmic_prism_crystal": 5, "mat_liquid_nitrogen_canister": 3}, "station_altar"),

        # 16. Reaper (2)
        _rec("scythe_eclipse_crescent_astral", {"mat_nebula_star_ingot": 9, "mat_nebula_velvet_ribbon": 5, "mat_stardust_resonator_core": 5, "mat_cryo_coil": 3}, "station_furnace"),
        _rec("scythe_nebula_dual_eclipse", {"mat_nebula_star_ingot": 10, "mat_spectral_quartz_diode": 6, "mat_cosmic_prism_crystal": 5, "mat_cryo_radiator": 3}, "station_altar"),

        # 17. Chronomancer (2)
        _rec("orb_constellation_celestial_sphere", {"mat_cosmic_prism_crystal": 6, "mat_stardust_resonator_core": 5, "mat_celestial_sheet_parchment": 5, "mat_pressure_gauge": 4}, "station_furnace"),
        _rec("orb_nebula_armillary_chronos", {"mat_stardust_resonator_core": 6, "mat_cosmic_prism_crystal": 6, "mat_spectral_quartz_diode": 5, "mat_frost_capacitor": 4}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Quang Phổ Tinh Vân, Nhạc Công & Pháp Sư Vũ Trụ",
        "boss_ids": ["boss_e13_celestial_maestro_orpheus"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
