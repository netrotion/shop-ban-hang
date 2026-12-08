"""Batch 10 Part C: Kỹ Sư Quang Phổ Tinh Vân, Nhạc Công & Pháp Sư Vũ Trụ —
Materials, Spectral Optics & Acoustic Tech Components, Consumables, Structures & Orpheus Boss Relics.

EXACTLY 64 unique bespoke Pixel-PBR 2D3D items + 52 unique acyclic crafting recipes:
  - 28 Nebula Spectral Optics & Celestial Symphony Materials, Components & Blueprints:
      * 8 required shared Batch 10 materials (B10_SHARED_MATS — crafted strictly from 3 base-reachable pre-Batch-10 items!)
      * 4 raw Boss-Drop materials from Nhạc Trưởng Thiên Cầu Orpheus (wired into non-blocking recipes)
      * 16 crafted advanced Spectral Optics & Acoustic Tech materials (incl. 3 distinct blueprints, 0 dead-ends!)
  - 16 Consumables, Spectral Stimpacks & Celestial Elixirs (ALL 16 craftable):
      * 2 Vitality vessels (+240, +305 Máu), 2 Mana vessels (+225, +285 Mana)
      * 2 Dual Vitality+Mana vessels (BOTH crimson + cyan glowing simultaneously in emissive!)
      * 10 Combat Stimpacks & Elixirs with 100% player_2d3d.gd runtime buff parity (buff_duration 285..340s)
  - 10 Placeable Spectral Observatory & Conservatory Structures (ALL 10 craftable, valid struct_ids)
  - 10 Boss Orpheus Summons & Relics:
      * 2 Boss Orpheus Summons (crafted strictly from pre-Batch-10 + B10_SHARED_MATS, ZERO boss-drop lock!)
      * 8 Uncraftable Bespoke Boss Orpheus Relics (exact loot IDs!)
"""
from __future__ import annotations

import math
from typing import Any

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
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
EMI_NEBULA_VIOLET = ((236, 192, 255), (176, 86, 252))
EMI_ASTRAL_CYAN = ((188, 254, 255), (44, 222, 252))
EMI_SYMPHONY_GOLD = ((255, 250, 186), (252, 206, 48))
EMI_SPECTRAL_MAGENTA = ((255, 188, 240), (242, 74, 198))
EMI_STARLIGHT_SAPPHIRE = ((184, 224, 255), (62, 146, 255))
EMI_COSMIC_EMERALD = ((204, 255, 196), (58, 238, 148))
EMI_STELLAR_AMBER = ((255, 230, 148), (248, 148, 34))
EMI_VITAL_CRIMSON = ((255, 152, 166), (238, 38, 68))


# ==============================================================================
# A. 28 BESPOKE 3D PIXEL-PBR MATERIAL SCULPTORS (NEBULA OPTICS & SYMPHONY)
# ==============================================================================

def _sculpt_nebula_star_ingot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #1: Trapezoidal obsidian-and-rose-gold nebula star-alloy bullion bar clasped by gold bands & violet star prism."""
    rm = rot_y(-18.0) @ rot_x(10.0)
    sc.add_beveled_ingot((0.0, 9.8, 0.0), 20.6, 11.8, 8.6, 1.9, M1, M4, part_id=1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Twin notched gilded-gold celestial collar straps clamping both shoulders of the bullion bar
    for sx in (-6.2, 6.2):
        p = rm @ (sx, 0.3, 0.0)
        sc.add_beveled_box((float(p[0]), 9.8 + float(p[1]), float(p[2])), (2.7, 9.4, 11.6), 0.5, M2, 2, rot_mat=rm)
        for sz in (-3.6, 3.6):
            rv = rm @ (sx, 5.1, sz)
            sc.sculpt_ellipsoid((float(rv[0]), 9.8 + float(rv[1]), float(rv[2])), (1.15, 0.9, 1.15), M4, 3)
    # Recessed rose-gold bezel plateau inlaid with blazing 6-sided nebula-violet star prism!
    top_c = rm @ (0.0, 4.9, 0.0)
    sc.add_ring_torus((float(top_c[0]), 10.0 + float(top_c[1]), float(top_c[2])), 4.6, 1.0, M2, 4, rot_mat=rm @ rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((float(top_c[0]), 11.2 + float(top_c[1]), float(top_c[2])), (4.3, 3.1, 3.7), M3, 5, rot_mat=rm, n_sides=6)


def _sculpt_astral_lyre_string(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #2: Ornate circular mahogany-and-gold harp-string bobbin spool wound with glowing starlight strings & treble tuning pin."""
    rm = rot_y(16.0) @ rot_x(12.0)
    # Front & rear turned mahogany spool flanges (ZERO emissive on wood!) rimmed in gold
    for sz in (-3.2, 3.2):
        p = rm @ (0.0, 0.0, sz)
        sc.add_ring_torus((float(p[0]), 11.6 + float(p[1]), float(p[2])), 7.8, 1.65, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_WOOD_PLANKS)
        sc.add_ring_torus((float(p[0]), 11.6 + float(p[1]), float(p[2])), 4.4, 1.15, M2, 2, rot_mat=rm, n_seg=18, n_sides=6)
    # Central ivory spindle arbor & 3 gleaming wound coils of golden starlight lyre string!
    sc.sculpt_capsule((0.0, 11.6, -4.6), (0.0, 11.6, 4.6), 2.3, 2.3, M4, 3, flat_caps=True)
    for sz in (-1.6, 0.0, 1.6):
        p = rm @ (0.0, 0.0, sz)
        sc.add_ring_torus((float(p[0]), 11.6 + float(p[1]), float(p[2])), 5.8, 1.15, M3, 4, rot_mat=rm, n_seg=22, n_sides=6)
    # Graceful unspooling golden starlight string tail curving up-right to a gilded tuning pin!
    tail = [(4.8, 15.8, 0.6), (8.8, 19.6, 1.2), (7.6, 23.8, 0.8), (11.0, 22.8, 0.4)]
    sc.add_spline_tube(tail, [1.05, 1.0, 0.9, 0.75], [0.95, 0.9, 0.8, 0.65], M3, 5, n_rings=16, n_sides=6)
    sc.add_faceted_gem((10.8, 22.6, 0.4), (2.2, 2.6, 2.2), M2, 6, n_sides=6)


def _sculpt_cosmic_prism_crystal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #3: Tilted bold triangular equilateral cosmic dispersive prism locked in dark-steel tilt-cradle splitting cyan light."""
    # Sculpted dark-steel & silver laboratory optical goniometer cradle base
    sc.add_beveled_box((0.0, 3.6, 0.0), (16.4, 3.4, 11.2), 0.8, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-5.8, 5.8):
        sc.sculpt_capsule((sx, 4.8, 0.0), (sx * 0.72, 10.6, 0.0), 1.45, 1.15, M2, 2, flat_caps=True)
    # Iconic thick triangular optical prism (n_sides=3!) tilted diagonally across the cradle!
    rm_p = rot_z(-18.0) @ rot_y(16.0)
    sc.add_crystal_prism((0.0, 6.2, 0.0), (0.24, 0.97, 0.04), 18.2, 6.8, M3, 3, n_sides=3, tip_frac=0.22, taper=0.92)
    # Precision silver & indigo corner optical retaining clamps embracing the prism waist
    sc.add_ring_torus((1.6, 12.6, 0.2), 6.2, 1.05, M2, 4, rot_mat=rm_p @ rot_x(86.0), n_seg=3, n_sides=6)
    sc.add_ring_torus((0.8, 9.2, 0.1), 6.6, 0.85, M4, 5, rot_mat=rm_p @ rot_x(86.0), n_seg=3, n_sides=6)
    # Refracted luminous astral-cyan light rays emerging cleanly out left & right prism faces!
    sc.sculpt_capsule((-9.6, 11.2, 1.4), (-2.8, 13.6, 1.0), 1.05, 1.05, M3, 6)
    sc.sculpt_capsule((4.2, 14.4, 1.0), (10.6, 17.6, 1.2), 1.05, 0.85, M3, 7)
    sc.sculpt_capsule((4.2, 13.2, 1.0), (10.8, 12.0, 1.2), 0.95, 0.75, M3, 8)


def _sculpt_harmonic_tuning_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #4: Horizontal twin-flanged rose-gold copper solenoid inductor topped with a miniature U-fork pulsing magenta."""
    # Heavy rose-gold mounting foot & horizontal flanged copper electromagnetic induction coil
    sc.add_beveled_box((0.0, 3.8, 0.0), (17.2, 3.0, 9.2), 0.7, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-7.8, 9.2, 0.0), (7.8, 9.2, 0.0), 4.6, 4.6, M1, 2, flat_caps=True, relief=RELIEF_NEMES_STRIPES)
    for rx in (-7.2, 7.2):
        sc.add_ring_torus((rx, 9.2, 0.0), 5.6, 1.35, M4, 3, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    for rx in (-3.6, 0.0, 3.6):
        sc.add_ring_torus((rx, 9.2, 0.0), 5.1, 0.85, M1, 4, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    # Miniature silver harmonic tuning-fork coupler rising squarely atop the solenoid!
    sc.sculpt_capsule((0.0, 13.8, 0.0), (0.0, 17.4, 0.0), 1.65, 1.5, M2, 5, flat_caps=True)
    fork = [(-4.8, 24.0, 0.0), (-4.6, 18.2, 0.0), (0.0, 16.8, 0.0), (4.6, 18.2, 0.0), (4.8, 24.0, 0.0)]
    sc.add_spline_tube(fork, [1.3, 1.35, 1.55, 1.35, 1.3], [1.15, 1.2, 1.35, 1.2, 1.15], M2, 6, n_rings=18, n_sides=8)
    # Compact glowing spectral-magenta harmonic resonance bead hovering cleanly between the prongs!
    sc.add_faceted_gem((0.0, 21.4, 0.0), (3.1, 3.1, 2.8), M3, 7, n_sides=8)
    sc.sculpt_capsule((-3.6, 21.4, 0.0), (3.6, 21.4, 0.0), 0.78, 0.78, M3, 8)


def _sculpt_celestial_sheet_parchment(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #5: Diagonal gracefully curled cream parchment sheet-music folio (ZERO emissive on parchment!) with gold treble jewel."""
    rm = rot_z(-10.0) @ rot_y(-12.0)
    # Rolled mahogany-and-gold parchment scroll lips top & bottom + broad cream music manuscript body (M1 ONLY — zero emissive!)
    sc.add_beveled_box((0.0, 12.6, 0.0), (15.4, 17.8, 2.0), 0.5, M1, 1, rot_mat=rm, relief=RELIEF_BROCADE)
    sc.sculpt_capsule((-8.2, 21.6, 0.8), (6.6, 20.0, 0.8), 1.8, 1.8, M1, 2, flat_caps=True)
    sc.sculpt_capsule((-6.6, 4.6, 1.0), (8.4, 3.2, 1.0), 1.85, 1.85, M1, 3, flat_caps=True)
    # 3 crisp embossed golden musical staff lines across the parchment sheet
    for sy in (9.2, 13.0, 16.8):
        sc.sculpt_capsule((-5.8, sy + 0.6, 1.4), (5.8, sy - 0.6, 1.4), 0.65, 0.65, M2, 4)
    # Mahogany & gold wax-signet pin at upper-left corner
    sc.sculpt_ellipsoid((-5.4, 19.2, 2.0), (2.4, 2.4, 1.4), M4, 5)
    sc.add_ring_torus((-5.4, 19.2, 2.2), 2.5, 0.65, M2, 6, rot_mat=rm, n_seg=14, n_sides=6)
    # Single compact glowing symphony-gold musical clef jewel embossed cleanly at lower-right!
    clef = [(1.4, 8.0, 2.0), (3.8, 11.4, 2.2), (1.0, 14.8, 2.2), (3.6, 17.6, 2.0)]
    sc.add_spline_tube(clef, [0.9, 1.15, 1.15, 0.85], [0.75, 0.95, 0.95, 0.72], M3, 7, n_rings=14, n_sides=6)
    sc.add_faceted_gem((2.2, 11.4, 2.6), (2.6, 2.8, 1.6), M3, 8, n_sides=6)


def _sculpt_stardust_resonator_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #6: Levitating starlight-sapphire crystal orb cradled by 2 silver acoustic arcs atop an obsidian magnetic cup."""
    # Squat sculpted obsidian & gold magnetic levitation cup pedestal
    sc.add_beveled_box((0.0, 3.6, 0.0), (14.4, 3.4, 12.6), 0.85, M1, 1, top_scale=0.76, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 5.6, 0.0), 5.6, 1.15, M4, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Twin opposing sculpted crescent silver acoustic collector brackets arching around the levitating orb!
    for sx in (-1.0, 1.0):
        arc = [(sx * 5.2, 6.2, 0.0), (sx * 9.8, 13.6, 0.0), (sx * 6.8, 21.6, 0.0)]
        sc.add_spline_tube(arc, [1.55, 1.75, 1.15], [1.35, 1.5, 0.95], M2, 3, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 6.8, 22.0, 0.0), (1.65, 1.65, 1.65), M4, 4)
    # Tilted slender golden orbital harmonic ring & blazing faceted starlight-sapphire core orb!
    sc.add_ring_torus((0.0, 14.4, 0.0), 7.6, 0.95, M4, 5, rot_mat=rot_x(62.0) @ rot_z(22.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.0, 14.4, 0.0), (5.4, 5.8, 5.4), M3, 6, n_sides=8)


def _sculpt_nebula_velvet_ribbon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #7: Flowing S-draped royal-velvet conductor's ribbon bow (ZERO emissive on velvet!) with gilded magenta star-clasp."""
    # Twin broad organic royal-velvet ribbon bow loops + trailing pleated tails (STRICTLY M1 & M4 cloth, ZERO emissive!)
    for sx in (-1.0, 1.0):
        loop = [
            (sx * 1.4, 13.8, 0.6),
            (sx * 6.4, 19.6, 0.4),
            (sx * 10.6, 15.8, -0.2),
            (sx * 7.8, 11.4, 0.2),
            (sx * 1.8, 12.8, 0.6),
        ]
        sc.add_spline_tube(loop, [1.8, 2.9, 3.1, 2.6, 1.8], [1.15, 1.45, 1.5, 1.35, 1.1], M1, 1, relief=RELIEF_BROCADE, n_rings=18, n_sides=8)
        tail = [
            (sx * 1.6, 12.2, 0.2),
            (sx * 5.2, 7.6, 0.6),
            (sx * 8.4, 3.6, 0.2),
        ]
        sc.add_spline_tube(tail, [2.1, 2.5, 2.8], [1.1, 1.2, 1.1], M4, 2, relief=RELIEF_BROCADE, n_rings=12, n_sides=8)
    # Ornate gilded gold central star-clasp ring & single compact glowing spectral-magenta brooch jewel!
    sc.add_ring_torus((0.0, 13.4, 2.2), 3.6, 1.0, M2, 3, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 3.0), (2.7, 3.1, 1.9), M3, 4, n_sides=8)


def _sculpt_spectral_quartz_diode(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #8: Clean vertical blown-glass electronic diode bulb housing glowing emerald quartz coil atop dark-steel socket & 4 gold pins."""
    # Cylindrical dark-steel octal electronic socket base with 4 crisp protruding gold contact pins underneath!
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 9.6, 0.0), 5.6, 5.8, M4, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.6, 0.0), 6.2, 0.95, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for pi in range(4):
        pa = pi * math.pi * 0.5 + math.pi * 0.25
        px, pz = math.cos(pa) * 3.8, math.sin(pa) * 3.8
        sc.sculpt_capsule((px, 2.0, pz), (px, 5.8, pz), 1.05, 1.15, M2, 3 + pi, flat_caps=True)
    # Clean vertical blown-glass vacuum diode dome (M1 glass_ice!) with top glass evac-pip
    sc.sculpt_capsule((0.0, 9.8, 0.0), (0.0, 18.8, 0.0), 5.2, 5.0, M1, 7, flat_caps=False, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((0.0, 19.6, 0.0), (4.8, 3.8, 4.8), M1, 8, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((0.0, 22.8, 0.0), (0.0, 24.8, 0.0), 1.4, 0.8, M1, 9)
    # Internal gold twin-post anode frame & blazing cosmic-emerald quartz filament diode core glowing visibly!
    for sx in (-2.6, 2.6):
        sc.sculpt_capsule((sx, 10.2, 3.8), (sx, 18.8, 3.8), 0.75, 0.75, M2, 10)
    sc.add_crystal_prism((0.0, 11.0, 4.2), (0.0, 1.0, 0.0), 8.2, 2.5, M3, 11, n_sides=6, tip_frac=0.35)
    sc.add_ring_torus((0.0, 14.8, 0.0), 5.6, 0.82, M3, 12, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)


def _sculpt_orpheus_astral_chord(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Drop #1: Winged golden treble-clef crest threaded by 3 parallel diagonal glowing nebula-violet harmonic wave bars."""
    # Three bold parallel diagonal glowing nebula-violet musical chord bars sweeping across!
    for ci, dy in enumerate((-3.6, 0.0, 3.6)):
        wave = [(-9.4, 8.6 + dy, -0.4), (-3.2, 11.4 + dy, 0.4), (3.2, 11.0 + dy, 0.4), (9.4, 14.0 + dy, -0.4)]
        sc.add_spline_tube(wave, [1.05, 1.2, 1.2, 0.95], [0.9, 1.0, 1.0, 0.85], M3, 1 + ci, n_rings=14, n_sides=6)
    # Heroic central sculpted solar-gold treble-clef S-crest with silver wing-filigree!
    clef = [(-1.8, 3.4, 1.2), (2.4, 5.2, 1.4), (0.8, 12.6, 1.6), (-3.6, 16.4, 1.4), (1.4, 23.6, 1.0), (4.6, 19.6, 1.2), (-2.8, 10.2, 1.8), (3.8, 10.6, 1.8)]
    sc.add_spline_tube(clef, [1.3, 1.55, 1.65, 1.55, 1.45, 1.35, 1.45, 1.2], [1.15, 1.35, 1.45, 1.35, 1.25, 1.15, 1.25, 1.05], M1, 4, n_rings=24, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 6.8, 17.6, -1.2), (6.4, 3.0, 1.8), 0.5, M2, 5, rot_mat=rot_z(sx * 22.0))
    sc.add_faceted_gem((0.6, 12.0, 2.8), (2.8, 3.2, 1.8), M3, 6, n_sides=8)


def _sculpt_nebula_prism_shard(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Drop #2: Asymmetric 3-blade radiating astral-cyan star-prism shard fan erupting from cleaved obsidian meteorite."""
    sc.add_beveled_box((-0.6, 5.0, 0.0), (15.2, 5.6, 11.4), 1.3, M1, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.80)
    sc.sculpt_ellipsoid((4.2, 6.2, 1.6), (4.4, 3.2, 3.8), M4, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 6.8, 0.0), 6.2, 1.05, M2, 3, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    # 3 broad jagged bladed astral-cyan prism crystal shards fanning dramatically skyward!
    sc.add_crystal_prism((0.0, 6.4, 0.0), (0.08, 0.99, 0.04), 18.4, 3.8, M3, 4, n_sides=5, tip_frac=0.38)
    sc.add_crystal_prism((-4.4, 6.0, 0.6), (-0.48, 0.87, 0.12), 14.8, 3.0, M3, 5, n_sides=4, tip_frac=0.42)
    sc.add_crystal_prism((4.8, 6.0, -0.4), (0.52, 0.85, -0.08), 13.4, 2.8, M2, 6, n_sides=5, tip_frac=0.40)
    sc.add_faceted_gem((-0.4, 6.2, 5.2), (3.0, 2.4, 1.8), M3, 7, n_sides=6)


def _sculpt_celestial_symphony_dust(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Drop #3: Scalloped crescent silver mortar bowl brimming with a swirling spectral-magenta stardust plume."""
    # Broad footed silver-and-gold celestial apothecary offering bowl
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 5.2, 0.0), 6.4, 5.4, M4, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 7.6, 0.0), (8.8, 4.0, 8.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.6, 0.0), 8.6, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    # Mounded shimmering stardust heap + twin spiraling rising spectral-magenta harmonic dust ribbons!
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (6.8, 3.2, 6.4), M3, 4, relief=RELIEF_GEL_CAUSTIC)
    for phase, pid in ((0.0, 5), (math.pi, 6)):
        pts, ra, rb = [], [], []
        for k in range(18):
            t = k / 17.0
            ang = phase + t * math.tau * 1.5
            rad = 4.6 * (1.0 - t * 0.55)
            pts.append((math.cos(ang) * rad, 11.2 + t * 12.4, math.sin(ang) * rad))
            w = 1.55 - t * 0.65
            ra.append(w)
            rb.append(w * 0.85)
        sc.add_spline_tube(pts, ra, rb, M3, pid, n_rings=18, n_sides=6)
    sc.add_faceted_gem((0.0, 19.6, 0.0), (3.2, 3.8, 3.2), M3, 7, n_sides=8)


def _sculpt_harmonic_star_filament(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Drop #4: Braided double-helix ribbon of incandescent symphony-gold starlight filament between indigo-gold end caps."""
    rm = rot_z(-24.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    # Twin faceted indigo-and-gold terminal end-cap sockets top & bottom
    for sy in (-9.6, 9.6):
        sc.sculpt_ellipsoid(_xf((0.0, sy, 0.0)), (3.8, 2.2, 3.8), M1, 1, local_rot=rm)
        sc.add_ring_torus(_xf((0.0, sy * 0.82, 0.0)), 4.0, 0.95, M2, 2, rot_mat=rm @ rot_x(90.0), n_seg=14, n_sides=6)
    # Braided glowing symphony-gold & silver DNA-like double-helix starlight filaments!
    for phase, mid, pid in ((0.0, M3, 3), (math.pi, M4, 4)):
        pts = []
        for k in range(20):
            t = k / 19.0
            y = -8.6 + t * 17.2
            ang = phase + t * math.tau * 1.8
            pts.append(_xf((math.cos(ang) * 4.2, y, math.sin(ang) * 4.2)))
        sc.add_spline_tube(pts, [1.45] * 20, [1.25] * 20, mid, pid, n_rings=22, n_sides=8)
    # Central luminous star-node bead pulsing along the braided axis!
    sc.add_faceted_gem(_xf((0.0, 0.0, 0.0)), (3.2, 3.2, 3.2), M3, 5, rot_mat=rm, n_sides=8)


def _sculpt_diffraction_grating_disc(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #13: Circular toothed anodized indigo-steel diffraction optical grating wheel with grooved silver face & cyan center."""
    rm = rot_y(-16.0) @ rot_x(10.0)
    sc.add_ring_torus((0.0, 12.6, 0.0), 8.6, 2.0, M1, 1, rot_mat=rm, n_seg=24, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 12.6, 0.0), (7.6, 7.6, 2.6), M2, 2, local_rot=rm, relief=RELIEF_NEMES_STRIPES)
    # 8 peripheral golden micro-indexing micrometer lugs around the wheel perimeter!
    for ti in range(8):
        ta = ti * math.tau / 8.0
        v = rm @ (math.cos(ta) * 10.4, math.sin(ta) * 10.4, 0.0)
        sc.sculpt_ellipsoid((float(v[0]), 12.6 + float(v[1]), float(v[2])), (1.6, 1.6, 1.6), M4, 3 + ti)
    # Concentric silver diffraction ring & blazing astral-cyan optical aperture jewel!
    sc.add_ring_torus((0.0, 12.6, 2.2), 4.6, 0.85, M4, 11, rot_mat=rm, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, 2.8), (3.4, 3.4, 2.2), M3, 12, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((0.0, 12.6, -2.6), (2.6, 2.6, 1.8), M3, 13, rot_mat=rm, n_sides=8)


def _sculpt_celestial_metronome_pendulum(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #14: Tall inverted-T brass & mahogany mechanical pendulum arm with sliding rose-gold counterweight & glowing gold bob."""
    rm = rot_z(-14.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    # Wide mahogany-and-brass upper pivot fulcrum crossbar (distinct T-head top!)
    sc.add_beveled_box(_xf((0.0, 8.6, 0.0)), (13.4, 3.0, 4.2), 0.65, M4, 1, rot_mat=rm, relief=RELIEF_WOOD_PLANKS)
    for sx in (-6.0, 6.0):
        sc.sculpt_ellipsoid(_xf((sx, 8.6, 0.0)), (1.9, 1.9, 1.9), M1, 2)
    # Graduated vertical brass pendulum rod descending from fulcrum to weighted bottom bob
    sc.sculpt_capsule(_xf((0.0, 9.6, 0.0)), _xf((0.0, -9.2, 0.0)), 1.45, 1.65, M1, 3, flat_caps=True)
    # Iconic sliding trapezoidal rose-gold tempo counterweight block mid-shaft!
    sc.add_beveled_box(_xf((0.0, 1.4, 0.0)), (7.6, 5.2, 4.4), 0.75, M2, 4, rot_mat=rm, top_scale=0.66, relief=RELIEF_FLUTED_ARMOR)
    # Heavy faceted glowing symphony-gold bottom pendulum star-bob!
    sc.add_ring_torus(_xf((0.0, -7.2, 0.0)), 4.6, 1.15, M1, 5, rot_mat=rm, n_seg=18, n_sides=6)
    sc.add_faceted_gem(_xf((0.0, -7.2, 0.8)), (3.6, 3.8, 2.8), M3, 6, rot_mat=rm, n_sides=8)


def _sculpt_nebula_spectro_lens(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #15: Wide circular double-convex optical spectroscope condenser lens in stepped gold bezel with short offset obsidian lug."""
    rm = rot_y(16.0)
    # Heavy circular stepped gold & silver condenser bezel housing (flat disc lens, ZERO spyglass tube!)
    sc.add_ring_torus((1.6, 14.0, 0.0), 8.2, 1.95, M1, 1, rot_mat=rm, n_seg=24, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((1.6, 14.0, 1.4), 6.8, 0.95, M4, 2, rot_mat=rm, n_seg=20, n_sides=6)
    # Blazing double-convex faceted nebula-violet spectroscope condenser crystal filling the bezel!
    sc.sculpt_ellipsoid((1.6, 14.0, 0.4), (6.4, 6.4, 3.2), M3, 3, local_rot=rm, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((1.6, 14.0, 2.6), (3.8, 3.8, 2.0), M3, 4, rot_mat=rm, n_sides=8)
    # Short angled obsidian-and-gold bench mounting handle-lug extending down-left (-X/-Y)
    sc.sculpt_capsule((-3.8, 8.2, 0.0), (-9.2, 3.4, 0.0), 2.1, 1.85, M2, 5, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-8.6, 3.8, 0.0), 2.4, 0.8, M1, 6, rot_mat=rot_z(45.0) @ rot_x(90.0), n_seg=12, n_sides=6)


def _sculpt_acoustic_brass_reed(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #16: Row of 5 graduated stepped organ-reed harmonic brass tongues bolted on an oak soundboard with glowing amber bridge."""
    rm = rot_y(-14.0)
    # Horizontal bolted oak-and-steel acoustic reed-block soundboard base (ZERO emissive on wood!)
    sc.add_beveled_box((0.0, 5.2, 0.0), (19.6, 4.8, 8.2), 0.75, M2, 1, rot_mat=rm, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 7.6, 0.0), (18.4, 1.8, 6.8), 0.45, M4, 2, rot_mat=rm)
    # 5 bold graduated stepped brass acoustic organ-reed plates rising like panpipe tongues!
    heights = (8.4, 11.4, 14.4, 11.8, 9.0)
    for ri, rh in enumerate(heights):
        rx = -7.2 + ri * 3.6
        sc.add_beveled_box((rx, 8.2 + rh * 0.5, 0.0), (2.7, rh, 2.8), 0.45, M1, 3 + ri, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_ellipsoid((rx, 8.4 + rh, 0.4), (1.3, 1.1, 1.3), M3, 8 + ri)
    # Glowing stellar-amber harmonic acoustic excitation bar bridging across mid-reeds!
    sc.sculpt_capsule((-8.2, 11.4, 2.2), (8.2, 11.4, 2.2), 1.15, 1.15, M3, 13)


def _sculpt_photon_waveguide_tube(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #17: Distinct 90-degree L-elbowed curved silver fiber-optic waveguide conduit with gold flanges & sapphire light core."""
    # Bold sweeping 90-degree curved L-elbow waveguide tube running from bottom-left up then sharply right (+X)!
    elbow = [(-7.4, 3.6, 0.0), (-7.4, 11.8, 0.0), (-4.2, 17.6, 0.0), (2.0, 19.6, 0.0), (9.4, 19.6, 0.0)]
    sc.add_spline_tube(elbow, [3.5, 3.4, 3.4, 3.4, 3.5], [3.5, 3.4, 3.4, 3.4, 3.5], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=10)
    # Heavy bolted golden coupling flanges at both open ends + indigo reinforcement collar at elbow bend!
    sc.add_ring_torus((-7.4, 4.4, 0.0), 4.4, 1.25, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((8.8, 19.6, 0.0), 4.4, 1.25, M2, 3, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((-4.2, 17.4, 0.0), 4.3, 1.15, M4, 4, rot_mat=rot_z(-45.0) @ rot_x(90.0), n_seg=16, n_sides=6)
    # Luminous starlight-sapphire photon wave beam emerging cleanly at both ports & cutaway elbow window!
    sc.add_faceted_gem((10.6, 19.6, 0.0), (2.4, 3.0, 3.0), M3, 5, n_sides=8)
    sc.add_faceted_gem((-7.4, 2.4, 0.0), (3.0, 2.2, 3.0), M3, 6, n_sides=8)
    cut = [(-6.6, 10.6, 3.2), (-3.8, 16.4, 3.2), (1.8, 18.6, 3.2)]
    sc.add_spline_tube(cut, [1.25, 1.35, 1.25], [1.05, 1.15, 1.05], M3, 7, n_rings=12, n_sides=6)


def _sculpt_astral_capacitor_bank(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #18: Horizontal triple-cell modular rack of 3 obsidian-and-brass Leyden capacitor jars bridged by copper bars & emerald domes."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (20.6, 3.4, 9.6), 0.75, M2, 1, relief=RELIEF_FLUTED_ARMOR)
    # 3 distinct vertical miniature obsidian Leyden capacitor cells lined up in parallel!
    for ci, sx in enumerate((-6.4, 0.0, 6.4)):
        sc.sculpt_capsule((sx, 5.4, 0.0), (sx, 16.6, 0.0), 2.75, 2.75, M1, 2 + ci, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (8.2, 13.6):
            sc.add_ring_torus((sx, ry, 0.0), 3.15, 0.72, M2, 5 + ci, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        # Blazing cosmic-emerald plasma charge dome atop each cell!
        sc.add_faceted_gem((sx, 18.6, 0.0), (2.6, 3.2, 2.6), M3, 8 + ci, n_sides=6)
    # Twin parallel copper high-current busbars linking all 3 cells across the front & top!
    sc.sculpt_capsule((-7.8, 11.0, 3.2), (7.8, 11.0, 3.2), 1.0, 1.0, M4, 11)
    sc.sculpt_capsule((-6.4, 21.8, 0.0), (6.4, 21.8, 0.0), 0.95, 0.95, M4, 12)


def _sculpt_symphony_peg_bridge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #19: Sculpted baroque arched mahogany-and-gold violin/harp bridge arch with 4 ivory pegs & magenta resonance beads."""
    # Ornate arched baroque instrument bridge body (M1 mahogany, ZERO emissive on wood!)
    arch = [(-9.4, 5.0, 0.0), (-6.8, 12.8, 0.0), (0.0, 15.6, 0.0), (6.8, 12.8, 0.0), (9.4, 5.0, 0.0)]
    sc.add_spline_tube(arch, [2.4, 3.0, 3.3, 3.0, 2.4], [1.9, 2.2, 2.4, 2.2, 1.9], M1, 1, relief=RELIEF_WOOD_PLANKS, n_rings=20, n_sides=8)
    # Twin carved golden bridge feet & central ornate cross-strut
    for sx in (-9.2, 9.2):
        sc.add_beveled_box((sx, 3.8, 0.0), (4.2, 2.6, 4.6), 0.5, M2, 2)
    sc.add_beveled_box((0.0, 8.8, 0.0), (13.6, 2.4, 3.2), 0.5, M2, 3)
    # 4 upright turned ivory violin tuning pegs crowning the arch topped by glowing spectral-magenta resonance beads!
    for pi, (px, py) in enumerate(((-5.4, 13.6), (-1.8, 15.8), (1.8, 15.8), (5.4, 13.6))):
        sc.sculpt_capsule((px, py, 0.0), (px, py + 6.4, 0.0), 1.1, 0.9, M4, 4 + pi, flat_caps=True)
        sc.add_faceted_gem((px, py + 7.2, 0.0), (1.85, 2.0, 1.85), M3, 8 + pi, n_sides=6)
    sc.add_faceted_gem((0.0, 8.8, 2.2), (2.4, 2.4, 1.5), M3, 12, n_sides=6)


def _sculpt_constellation_aperture_iris(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #20: Hexagonal mechanical observatory iris shutter with 6 overlapping slanted dark-steel & brass blades & golden star core."""
    rm = rot_y(14.0)
    # Heavy chamfered hexagonal dark-steel camera/telescope aperture outer frame
    sc.add_ring_torus((0.0, 12.6, 0.0), 9.4, 2.1, M1, 1, rot_mat=rm, n_seg=6, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.6, 1.4), 8.2, 0.9, M4, 2, rot_mat=rm, n_seg=6, n_sides=6)
    # 6 angled overlapping brass mechanical iris diaphragm shutter blades spiralling inward!
    for bi in range(6):
        ba = bi * math.tau / 6.0 + 0.35
        rm_b = rm @ rot_z(math.degrees(ba) + 28.0)
        v = rm @ (math.cos(ba) * 5.6, math.sin(ba) * 5.6, 0.4)
        sc.add_beveled_box((float(v[0]), 12.6 + float(v[1]), float(v[2])), (5.6, 2.9, 1.8), 0.4, M2 if bi % 2 == 0 else M4, 3 + bi, rot_mat=rm_b)
    # Blazing symphony-gold starlight aperture iris core gleaming dead-center!
    sc.add_faceted_gem((0.0, 12.6, 1.8), (3.8, 3.8, 2.4), M3, 9, rot_mat=rm, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, -1.8), (3.0, 3.0, 1.8), M3, 10, rot_mat=rm, n_sides=6)


def _sculpt_starlight_synthesizer_chip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #21: Chamfered square indigo ceramic micro-synthesizer wafer with 8 golden gull-wing legs & cyan waveform crystal."""
    rm = rot_x(24.0) @ rot_y(-16.0)
    # Square chamfered midnight-indigo ceramic integrated micro-chip wafer package
    sc.add_beveled_box((0.0, 12.4, 0.0), (14.4, 14.4, 4.2), 1.1, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 12.4, 2.2), (9.6, 9.6, 1.8), 0.55, M4, 2, rot_mat=rm)
    # 8 bold golden gull-wing IC contact pins sticking cleanly out all 4 sides!
    for s in (-1.0, 1.0):
        for off in (-3.6, 3.6):
            px0, px1 = rm @ (s * 7.0, off, 0.0), rm @ (s * 10.6, off, -0.8)
            sc.sculpt_capsule((float(px0[0]), 12.4 + float(px0[1]), float(px0[2])), (float(px1[0]), 12.4 + float(px1[1]), float(px1[2])), 1.05, 0.9, M2, 3, flat_caps=True)
            py0, py1 = rm @ (off, s * 7.0, 0.0), rm @ (off, s * 10.6, -0.8)
            sc.sculpt_capsule((float(py0[0]), 12.4 + float(py0[1]), float(py0[2])), (float(py1[0]), 12.4 + float(py1[1]), float(py1[2])), 1.05, 0.9, M2, 4, flat_caps=True)
    # Etched glowing astral-cyan sine-wave synthesizer crystal core centered atop wafer!
    sc.add_faceted_gem((0.0, 12.4, 3.6), (3.8, 3.8, 1.8), M3, 5, rot_mat=rm, n_sides=8)


def _sculpt_harmonic_baffle_plate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #22: Diamond-lozenge acoustic reflector panel tiled with stepped indigo acoustic wedges, brass corner studs & violet node."""
    rm = rot_z(45.0) @ rot_y(-14.0)
    # Crisp 45-degree rotated diamond-lozenge acoustic diffuser plate
    sc.add_beveled_box((0.0, 12.6, 0.0), (14.8, 14.8, 3.6), 0.95, M1, 1, rot_mat=rm, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 12.6, 1.4), 7.8, 1.0, M2, 2, rot_mat=rm, n_seg=4, n_sides=6)
    # 4 raised silver pyramidal acoustic diffuser baffles seated cleanly inside quadrants
    for sx in (-3.4, 3.4):
        for sy in (-3.4, 3.4):
            v = rm @ (sx, sy, 2.2)
            sc.add_beveled_box((float(v[0]), 12.6 + float(v[1]), float(v[2])), (4.0, 4.0, 2.2), 0.4, M4, 3, rot_mat=rm, top_scale=0.38)
    # Central glowing nebula-violet standing-wave acoustic node crystal!
    sc.add_faceted_gem((0.0, 12.6, 3.4), (3.4, 3.4, 2.2), M3, 4, rot_mat=rm, n_sides=8)


def _sculpt_nebula_distillation_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #23: Vertical helical corkscrew condenser spiral between chunky rose-gold manifolds pulsing cosmic-emerald condensate."""
    # Bottom & top chunky flanged rose-gold & obsidian distillation manifold caps
    sc.sculpt_capsule((0.0, 2.8, 0.0), (0.0, 5.8, 0.0), 6.2, 5.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 20.0, 0.0), (0.0, 22.8, 0.0), 5.4, 6.0, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Twin vertical obsidian tie-rod guard struts left & right
    for sx in (-6.0, 6.0):
        sc.sculpt_capsule((sx, 4.8, 0.0), (sx, 20.8, 0.0), 1.05, 1.05, M4, 3)
    # Iconic thick helical corkscrew silver-and-emerald distillation spiral winding cleanly up center!
    pts = []
    for k in range(28):
        t = k / 27.0
        ang = t * math.tau * 2.5
        pts.append((math.cos(ang) * 4.2, 6.2 + t * 13.4, math.sin(ang) * 4.2))
    sc.add_spline_tube(pts, [1.55] * 28, [1.4] * 28, M3, 4, n_rings=30, n_sides=8)
    # Side silver condensate inlet/outlet nipples & glowing emerald core spine
    sc.sculpt_capsule((5.2, 18.8, 0.0), (9.4, 18.8, 0.0), 1.25, 1.15, M2, 5, flat_caps=True)
    sc.sculpt_capsule((-5.2, 6.8, 0.0), (-9.4, 6.8, 0.0), 1.25, 1.15, M2, 6, flat_caps=True)
    sc.add_faceted_gem((0.0, 12.8, 0.0), (2.6, 5.6, 2.6), M3, 7, n_sides=6)


def _sculpt_celestial_gyro_gimbal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #24: Wide diagonal twin-knobs astronomical armillary gimbal with crossed golden meridian hoops, brass verniers & sapphire star."""
    # Distinct wide low twin-footed dark-obsidian caliper saddle base with horizontal brass stabilizer bar
    for sx in (-7.2, 7.2):
        sc.add_beveled_box((sx, 3.4, 0.0), (4.6, 3.4, 7.6), 0.65, M2, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-7.2, 4.4, 0.0), (7.2, 4.4, 0.0), 1.65, 1.65, M1, 2)
    # Tall swept C-bracket meridian cradle sweeping around left side (-X) to top polar axis!
    cradle = [(0.0, 4.6, 0.0), (-9.4, 8.2, 0.0), (-10.4, 15.2, 0.0), (-5.8, 22.0, 0.0), (0.0, 23.6, 0.0)]
    sc.add_spline_tube(cradle, [1.5, 1.65, 1.7, 1.5, 1.35], [1.3, 1.4, 1.45, 1.3, 1.15], M1, 3, n_rings=18, n_sides=8)
    # Tilted silver equatorial vernier ring & diagonal spinning brass counterweight axis!
    sc.add_ring_torus((0.8, 14.4, 0.0), 7.4, 1.15, M4, 4, rot_mat=rot_x(64.0) @ rot_z(-28.0), n_seg=20, n_sides=6)
    sc.sculpt_capsule((-3.6, 10.6, 0.0), (8.4, 20.6, 0.0), 1.1, 1.1, M1, 5)
    sc.sculpt_ellipsoid((8.8, 21.0, 0.0), (2.2, 2.2, 2.2), M1, 6)
    # Glowing starlight-sapphire polar gyroscope crystal centered cleanly inside the armillary!
    sc.add_faceted_gem((0.8, 14.4, 0.0), (3.8, 4.2, 3.8), M3, 7, n_sides=8)
    sc.add_faceted_gem((8.8, 21.0, 1.6), (1.35, 1.35, 1.35), M3, 8, n_sides=6)


def _sculpt_spectral_fiber_spool(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #25: Heavy industrial side-angled dark-steel cable reel drum wound thick with glowing spectral-magenta optical fiber & jack."""
    rm = rot_y(36.0)
    # Chunky twin flanged dark-steel & brass reel side-cheeks
    for sx in (-5.6, 5.6):
        v = rm @ (sx, 0.0, 0.0)
        sc.add_ring_torus((float(v[0]), 11.4 + float(v[1]), float(v[2])), 7.4, 1.85, M1, 1, rot_mat=rm @ rot_y(90.0), n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_ellipsoid((float(v[0]), 11.4 + float(v[1]), float(v[2])), (2.2, 3.4, 3.4), M4, 2, local_rot=rm)
    # Thick coiled glowing spectral-magenta fiber-optic cable barrel spanning between the flanges!
    p0, p1 = rm @ (-4.8, 0.0, 0.0), rm @ (4.8, 0.0, 0.0)
    sc.sculpt_capsule((float(p0[0]), 11.4 + float(p0[1]), float(p0[2])), (float(p1[0]), 11.4 + float(p1[1]), float(p1[2])), 5.8, 5.8, M3, 3, flat_caps=True, relief=RELIEF_NEMES_STRIPES)
    # Sweeping loose fiber-optic cable lead looping out front-right to a silver optical connector jack!
    lead = [(3.4, 6.0, 4.4), (8.2, 4.4, 3.6), (10.6, 8.8, 1.6)]
    sc.add_spline_tube(lead, [1.25, 1.2, 1.15], [1.15, 1.1, 1.05], M3, 4, n_rings=12, n_sides=6)
    sc.sculpt_capsule((10.6, 8.8, 1.6), (11.6, 12.6, 1.2), 1.85, 1.4, M2, 5, flat_caps=True)


def _sculpt_blueprint_prism_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Wide mahogany drafting slate with ivory parchment border & indigo cyanotype sheet (ZERO emissive on wood/parchment!) showing cyan prism forge."""
    rm = rot_x(18.0) @ rot_y(-12.0)
    sc.add_beveled_box((0.0, 12.2, -1.2), (20.4, 14.0, 2.2), 0.55, M4, 1, rot_mat=rm, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 12.4, 0.0), (18.0, 11.8, 1.3), 0.35, M1, 2, rot_mat=rm)
    # Rich dark-navy cyanotype astral blueprint field inset cleanly inside the ivory sheet border!
    sc.add_beveled_box((-0.6, 12.4, 0.7), (14.4, 9.2, 1.0), 0.25, M5, 8, rot_mat=rm)
    # Golden top drafting-clip rail & right L-square gauge
    sc.add_beveled_box((0.0, 18.6, 1.4), (11.2, 2.2, 1.8), 0.35, M2, 3, rot_mat=rm)
    sc.add_beveled_box((8.6, 12.2, 1.4), (2.2, 13.8, 1.8), 0.35, M2, 4, rot_mat=rm)
    # Raised glowing astral-cyan optical prism-furnace schematic diagram popping sharply against the navy cyanotype!
    sc.add_crystal_prism((-1.4, 8.6, 1.8), (0.0, 1.0, 0.0), 7.8, 3.2, M3, 5, n_sides=3, tip_frac=0.30)
    sc.sculpt_capsule((-6.4, 11.4, 1.8), (4.6, 11.4, 1.8), 0.95, 0.95, M3, 6)
    sc.add_faceted_gem((4.2, 14.4, 2.0), (2.2, 2.2, 1.4), M3, 7, rot_mat=rm, n_sides=6)


def _sculpt_blueprint_symphony_console(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Diagonal royal-velvet orchestral scroll case (ZERO emissive on velvet!) capped in gold with glowing gold lyre seal."""
    sc.sculpt_capsule((-8.2, 12.6, 0.0), (8.2, 12.6, 0.0), 4.5, 4.5, M1, 1, flat_caps=True, relief=RELIEF_BROCADE)
    for sx in (-8.4, 8.4):
        sc.sculpt_capsule((sx - 1.5, 12.6, 0.0), (sx + 1.5, 12.6, 0.0), 5.4, 5.4, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 12.6, 0.0), 5.8, 0.95, M4, 3, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((0.0, 12.6, 0.0), 4.9, 1.15, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Radiant glowing symphony-gold lyre-star emblem wax seal locked front-center!
    sc.add_faceted_gem((0.0, 12.6, 5.0), (3.4, 3.8, 2.2), M3, 5, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 2.4, 10.6, 4.8), (sx * 4.8, 15.8, 4.4), 1.05, 0.75, M2, 6)
    sc.add_ring_torus((4.6, 18.2, 0.0), 2.3, 0.8, M2, 7, n_seg=14, n_sides=6)


def _sculpt_blueprint_astral_observatory(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Open V-hinged obsidian star-atlas folio with gold clasps projecting a floating nebula-violet observatory dome."""
    rm_l = rot_y(24.0)
    rm_r = rot_y(-24.0)
    sc.add_beveled_box((-5.2, 11.2, 0.4), (9.8, 16.4, 2.8), 0.65, M1, 1, rot_mat=rm_l, relief=RELIEF_BROCADE)
    sc.add_beveled_box((5.2, 11.2, 0.4), (9.8, 16.4, 2.8), 0.65, M1, 2, rot_mat=rm_r, relief=RELIEF_BROCADE)
    sc.add_beveled_box((-4.8, 11.2, 1.6), (8.2, 14.4, 1.2), 0.3, M4, 3, rot_mat=rm_l)
    sc.add_beveled_box((4.8, 11.2, 1.6), (8.2, 14.4, 1.2), 0.3, M4, 4, rot_mat=rm_r)
    sc.sculpt_capsule((0.0, 3.6, -0.6), (0.0, 19.0, -0.6), 1.65, 1.65, M2, 5, flat_caps=True)
    for sx in (-9.0, 9.0):
        sc.add_beveled_box((sx, 18.2, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 6)
        sc.add_beveled_box((sx, 4.2, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 7)
    # Floating holographic nebula-violet observatory dome & celestial meridian arc hovering cleanly above pages!
    sc.sculpt_ellipsoid((0.0, 15.2, 4.2), (3.8, 3.2, 2.8), M3, 8)
    sc.add_ring_torus((0.0, 15.2, 4.2), 5.6, 0.78, M3, 9, rot_mat=rot_x(68.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 19.4, 4.4), (2.1, 2.5, 1.8), M3, 10, n_sides=6)


# ==============================================================================
# B. 16 BESPOKE 3D PIXEL-PBR CONSUMABLE SCULPTORS (NEBULA & CELESTIAL SYMPHONY)
#    ZERO chalices! 16 wholly distinct vessel & injector silhouettes!
# ==============================================================================

def _sculpt_nebula_vital_decanter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #1 (+240 Máu): Faceted teardrop ruby carafe cradled inside a sweeping crescent gold harp-scroll frame & cork."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 4.8, 0.0), 5.6, 4.8, M1, 1, flat_caps=True)
    # Sweeping crescent gold harp-cradle embracing the left & bottom curve of the ruby teardrop!
    cradle = [(0.0, 4.6, 0.0), (-8.8, 8.6, 0.0), (-8.4, 16.4, 0.0), (-2.6, 20.6, 0.0)]
    sc.add_spline_tube(cradle, [1.5, 1.6, 1.4, 1.1], [1.25, 1.35, 1.15, 0.95], M1, 2, n_rings=16, n_sides=8)
    sc.add_faceted_gem((0.6, 10.6, 0.0), (7.2, 6.8, 6.8), M3, 3, n_sides=8)
    sc.sculpt_capsule((0.6, 16.4, 0.0), (0.6, 21.2, 0.0), 2.7, 2.1, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.6, 20.8, 0.0), 2.9, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.6, 21.4, 0.0), (0.6, 24.8, 0.0), 1.85, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_symphony_vital_ampoule(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #2 (+305 Máu): Violin-scroll-guarded gilded medical stim-syringe with ring plunger, crimson barrel & silver needle."""
    sc.add_ring_torus((0.0, 3.4, 0.0), 3.1, 1.05, M1, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.0, 0.0), (0.0, 9.6, 0.0), 1.85, 2.05, M2, 2)
    # Baroque curled double-scroll finger guard wings!
    for sx in (-1.0, 1.0):
        scr = [(0.0, 9.6, 0.0), (sx * 5.2, 9.6, 0.0), (sx * 7.6, 12.2, 0.0), (sx * 5.4, 13.6, 0.0)]
        sc.add_spline_tube(scr, [1.4, 1.3, 1.15, 0.9], [1.2, 1.1, 0.95, 0.8], M4, 3, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.2, 0.0), 3.9, 3.7, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (13.0, 16.6):
        sc.add_ring_torus((0.0, ry, 0.0), 4.3, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 22.0, 0.0), 3.3, 1.45, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 1.05, 0.55, M2, 7)


def _sculpt_astral_mana_flagon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #1 (+225 Mana): Squat octagonal star-cut sapphire flagon encircled by a tilted golden astrolabe ring & cork."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (12.2, 2.6, 10.8), 0.65, M1, 1)
    sc.add_faceted_gem((0.0, 10.2, 0.0), (8.0, 6.2, 7.6), M3, 2, n_sides=8)
    # Tilted golden celestial astrolabe belt orbiting the flagon body!
    sc.add_ring_torus((0.0, 10.4, 0.0), 8.6, 1.15, M1, 3, rot_mat=rot_x(66.0) @ rot_z(24.0), n_seg=20, n_sides=6)
    sc.sculpt_capsule((0.0, 15.6, 0.0), (0.0, 21.2, 0.0), 2.8, 2.15, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.2, 0.9, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.8, 0.0), 1.9, 2.4, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_prism_mana_vial(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #2 (+285 Mana): Wide-shouldered triangular prism crystal mana vial caged by 3 angled silver tuning struts & plumb tip."""
    sc.add_crystal_prism((0.0, 6.8, 0.0), (0.0, -1.0, 0.0), 4.8, 4.0, M1, 1, n_sides=3)
    # Dramatic flared triangular prism crystal glass reservoir glowing bright astral-cyan!
    sc.add_crystal_prism((0.0, 6.8, 0.0), (0.0, 1.0, 0.0), 13.0, 7.6, M3, 2, n_sides=3, tip_frac=0.22, taper=0.58)
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.52
        rx0, rz0 = math.cos(sa) * 7.6, math.sin(sa) * 7.6
        rx1, rz1 = math.cos(sa) * 3.8, math.sin(sa) * 3.8
        sc.sculpt_capsule((rx0, 6.6, rz0), (rx1, 18.8, rz1), 0.95, 0.85, M1, 3 + si)
    sc.add_ring_torus((0.0, 7.4, 0.0), 7.2, 0.95, M4, 6, rot_mat=rot_x(90.0), n_seg=3, n_sides=6)
    sc.sculpt_capsule((0.0, 18.4, 0.0), (0.0, 21.8, 0.0), 2.5, 2.1, M4, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 8, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_dual_harmonic_twinflask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #1: Intertwined double-chambered crimson (M2) + cyan (M3) crystal twin-flask bridged by arched gold clef handle!"""
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.8, 2.8, 7.6), 0.7, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Left glowing crimson bulb (M2) & right glowing cyan bulb (M3) leaning gracefully inward!
    sc.sculpt_ellipsoid((-4.6, 10.6, 0.4), (5.0, 6.4, 5.0), M2, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((4.6, 10.6, -0.4), (5.0, 6.4, 5.0), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    # Twin gold necks + oak corks
    for sx in (-4.6, 4.6):
        sc.sculpt_capsule((sx, 16.0, 0.0), (sx, 20.2, 0.0), 2.1, 1.8, M1, 4, flat_caps=True)
        sc.add_ring_torus((sx, 19.8, 0.0), 2.4, 0.72, M1, 5, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_capsule((sx, 20.2, 0.0), (sx, 23.0, 0.0), 1.55, 1.95, M4, 6, flat_caps=True, relief=RELIEF_BARK)
    # High sweeping golden bridge arch uniting both twin chambers dead-center!
    arch = [(-4.6, 17.6, 0.0), (0.0, 24.6, 0.0), (4.6, 17.6, 0.0)]
    sc.add_spline_tube(arch, [1.15, 1.35, 1.15], [1.0, 1.15, 1.0], M1, 7, n_rings=14, n_sides=6)
    sc.add_ring_torus((0.0, 10.6, 0.0), 3.4, 1.05, M1, 8, n_seg=14, n_sides=6)


def _sculpt_dual_nebula_carafe_set(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #2: Low sculpted dark-steel & gold observatory tray cradling crimson (M4) & cyan (M3) faceted carafe domes!"""
    # Wide crescent-rimmed dark-steel & gold observatory tray with twin loop carry handles
    sc.add_beveled_box((0.0, 4.2, 0.0), (19.6, 3.4, 9.8), 0.9, M2, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 6.2, 0.0), 9.6, 1.2, M5, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=6)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 9.2, 6.2, 0.0), (sx * 12.0, 10.4, 0.0), (sx * 9.4, 13.8, 0.0)]
        sc.add_spline_tube(hdl, [1.35, 1.45, 1.2], [1.15, 1.25, 1.0], M1, 3, n_rings=10, n_sides=6)
    # Left glowing crimson faceted carafe (M4) + right glowing cyan faceted carafe (M3) with crystal stoppers!
    sc.add_faceted_gem((-4.6, 11.4, 0.2), (4.8, 5.2, 4.8), M4, 4, n_sides=8)
    sc.add_faceted_gem((4.6, 11.4, 0.2), (4.8, 5.2, 4.8), M3, 5, n_sides=8)
    for sx, mid, pid in ((-4.6, M4, 6), (4.6, M3, 7)):
        sc.sculpt_capsule((sx, 16.0, 0.2), (sx, 19.6, 0.2), 2.1, 1.7, M1, pid, flat_caps=True)
        sc.add_faceted_gem((sx, 21.4, 0.2), (2.2, 2.4, 2.2), mid, pid + 2, n_sides=6)
    sc.add_beveled_box((0.0, 11.2, 0.0), (1.8, 9.4, 5.6), 0.45, M5, 10)


def _sculpt_stim_spectral_overdrive(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #1 (engineer_overdrive): Rotary-dial dark-obsidian & brass prism stim-injector with T-plunger, gold plasma & silver emitter."""
    sc.add_beveled_box((0.0, 2.8, 0.0), (10.4, 2.8, 4.2), 0.65, M4, 1)
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 9.2, 0.0), 2.1, 2.1, M2, 2)
    # Bold notched dark-obsidian & brass spectral emitter guard wheel
    sc.add_ring_torus((0.0, 9.4, 0.0), 5.8, 1.55, M4, 3, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.sculpt_capsule((math.cos(ta) * 5.2, 9.4, math.sin(ta) * 5.2), (math.cos(ta) * 8.2, 9.4, math.sin(ta) * 8.2), 1.25, 0.95, M1, 4, flat_caps=True)
    sc.sculpt_capsule((0.0, 10.2, 0.0), (0.0, 19.0, 0.0), 4.4, 4.2, M3, 5, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (12.8, 16.4):
        sc.add_ring_torus((0.0, ry, 0.0), 4.7, 0.95, M4, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 3.6, 1.65, M1, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 27.0, 0.0), 1.15, 0.65, M2, 8)


def _sculpt_elixir_orpheus_crescendo(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #2 (solar_surge): Imperial obsidian-and-gold amphora vessel with twin tall lyre-horn handles & blazing amber belt."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 5.8, 4.8, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.4, 7.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.6, 2.15, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 10.8, 7.0), (3.4, 4.0, 2.2), M3, 4, n_sides=6)
    # Twin tall classical golden lyre-horn scroll handles rising gracefully beside the neck!
    for sx in (-1.0, 1.0):
        hdl = [(sx * 6.8, 12.2, 0.0), (sx * 10.8, 17.0, 0.0), (sx * 8.2, 22.0, 0.0), (sx * 3.0, 19.8, 0.0)]
        sc.add_spline_tube(hdl, [1.45, 1.5, 1.25, 1.05], [1.2, 1.25, 1.05, 0.9], M2, 5, n_rings=14, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.2, 0.0), 2.7, 2.2, M1, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 2.8, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.4, 0.0), 1.85, 2.3, M4, 8, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_prism_bastion(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #3 (titan_ward): Chunky armored dark-steel & gold prism hipflask with X-straps, offset spout & glowing cyan sight."""
    sc.add_beveled_box((0.0, 9.2, 0.0), (17.6, 10.8, 6.4), 1.5, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 9.2, 0.0), (13.4, 7.6, 8.0), 1.2, M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((-7.8, 4.8, 3.8), (7.8, 13.6, 3.8), 1.2, 1.2, M2, 3)
    sc.sculpt_capsule((7.8, 4.8, 3.8), (-7.8, 13.6, 3.8), 1.2, 1.2, M2, 4)
    sc.add_ring_torus((0.0, 9.2, 4.2), 2.8, 0.88, M4, 5, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 3.6, 0.0), (18.2, 2.2, 7.2), 0.65, M2, 6)
    sc.add_beveled_box((0.0, 14.8, 0.0), (17.4, 2.2, 7.0), 0.65, M4, 7)
    sc.sculpt_capsule((-4.4, 15.6, 0.0), (-4.4, 19.8, 0.0), 2.4, 2.0, M3, 8, flat_caps=True)
    sc.add_ring_torus((-4.4, 19.4, 0.0), 2.7, 0.8, M4, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((-4.4, 19.8, 0.0), (-4.4, 22.8, 0.0), 1.8, 2.2, M5, 10, flat_caps=True, relief=RELIEF_BARK)
    sc.add_ring_torus((6.4, 16.8, 0.0), 2.2, 0.75, M2, 11, n_seg=12, n_sides=6)


def _sculpt_elixir_constellation_focus(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #4 (starlight_focus): Tall obelisk-pyramid starlight-sapphire crystal bottle in 4 gold corner ribs & star stopper."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (15.8, 2.8, 12.6), 0.75, M1, 1)
    sc.add_beveled_box((0.0, 10.4, 0.0), (14.6, 12.4, 12.0), 1.15, M3, 2, top_scale=0.28, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-6.8, 6.8):
        for sz in (-5.4, 5.4):
            sc.sculpt_capsule((sx, 4.4, sz), (sx * 0.28, 16.4, sz * 0.28), 1.0, 0.75, M1, 3)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.5, 2.0, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.6, 0.0), 2.8, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.7, 3.1, 2.7), M4, 6, n_sides=8)


def _sculpt_stim_allegro_haste(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #5 (hyper_haste): Swept twin-finned silver-and-emerald sonic tempo stim-dart with pull-ring & fine silver needle."""
    sc.add_ring_torus((0.0, 3.6, 0.0), 3.3, 1.1, M4, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 0.0), (0.0, 10.0, 0.0), 1.9, 2.1, M1, 2)
    sc.add_beveled_box((0.0, 10.2, 0.0), (10.2, 2.2, 4.2), 0.5, M4, 3)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.4, 0.0), 3.4, 3.2, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-1.0, 1.0):
        wing = [(sx * 4.4, 10.4, 0.0), (sx * 8.4, 15.8, 0.0), (sx * 5.8, 22.0, 0.0)]
        sc.add_spline_tube(wing, [1.5, 1.35, 0.9], [1.25, 1.1, 0.75], M2, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 22.2, 0.0), 2.9, 1.35, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.2, 0.0), (0.0, 26.2, 0.0), 1.0, 0.55, M1, 7)


def _sculpt_elixir_nebula_aether(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #6 (aether_flow): Pinched twin-bulb acoustic gourd bottle cinched in rose-gold tuning ring with side loop & cork."""
    sc.sculpt_ellipsoid((0.0, 7.2, 0.0), (7.6, 5.2, 7.4), M3, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 11.8, 0.0), 5.0, 1.35, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.2, 0.0), (5.4, 4.0, 5.4), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 18.6, 0.0), 3.6, 0.9, M4, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sling = [(-4.8, 11.8, 0.0), (-8.6, 13.6, 0.0), (-7.6, 17.6, 0.0), (-3.8, 18.4, 0.0)]
    sc.add_spline_tube(sling, [1.1, 1.15, 1.05, 0.95], [0.95, 1.0, 0.9, 0.85], M1, 5, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 2.4, 2.0, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_harmonic_instinct(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #7 (void_instinct): Wide conical Erlenmeyer spectral-glass laboratory flask spiraled by twin silver bands & magenta brew."""
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 16.4, 0.0), 8.2, 2.6, M3, 1, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 4.2, 0.0), 8.2, 1.2, M1, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for sx in (-1.0, 1.0):
        rib = [(sx * 7.6, 4.6, 1.6), (sx * 6.8, 9.8, 2.8), (sx * 4.4, 15.2, 1.8)]
        sc.add_spline_tube(rib, [1.35, 1.25, 1.0], [1.15, 1.05, 0.85], M1, 3, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.4, 0.0), 2.6, 2.2, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.0, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 24.8, 0.0), 1.9, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_astral_hunter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #8 (void_hunter): Diamond-faceted octahedral nebula-violet hunter flask in gold bezel ring atop stepped base."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.65, M4, 1)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (8.0, 7.6, 6.4), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.1, 1.15, M1, 3, rot_mat=rot_z(45.0), n_seg=8, n_sides=6)
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 21.6, 0.0), 2.5, 2.1, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.2, 0.0), 2.9, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.5, 2.4, 2.5), M4, 6, n_sides=6)


def _sculpt_elixir_quasar_frost_shield(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #9 (cryo_shield): Flat circular indigo-velvet celestial canteen with twin gold strap rings & frosty astral-cyan boss."""
    sc.add_faceted_gem((0.0, 11.2, 0.0), (8.6, 8.4, 4.8), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.2, 1.35, M2, 2, n_seg=8, n_sides=6)
    for sx in (-8.8, 8.8):
        sc.add_ring_torus((sx, 14.8, 0.0), 2.1, 0.75, M2, 3, n_seg=12, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 11.2, 4.4), (4.8, 5.4, 2.0), M4, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 11.2, 5.6), (3.8, 4.4, 2.2), M3, 5, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.0, 0.0), 2.7, 2.2, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.85, 2.25, M5, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_fortissimo_fury(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #10 (fury): Pot-bellied bronze acoustic battle-jug with single bold C-handle, glowing amber sound-window & cork."""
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
# C. 10 BESPOKE 3D PIXEL-PBR NEBULA & CONSERVATORY STRUCTURE SCULPTORS
# ==============================================================================

def _sculpt_spectral_prism_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #1 (furnace): Stepped obsidian-and-gold spectral prism forge with optical dome hood, right chimney & violet hearth."""
    rm = rot_y(14.0)
    sc.add_beveled_box((-0.6, 4.2, 0.0), (21.0, 4.8, 13.2), 0.85, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-0.6, 9.0, 0.0), (16.8, 5.2, 11.0), 0.8, M4, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Optical parabolic focusing dome hood atop left-center bay
    sc.sculpt_ellipsoid((-1.8, 13.8, 0.0), (6.4, 4.0, 5.4), M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-1.8, 13.6, 0.0), 6.6, 0.85, M2, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Tall fluted golden crystal exhaust chimney rising off-center right (+X)
    sc.sculpt_capsule((5.8, 14.4, -0.8), (5.8, 24.4, -0.8), 2.7, 2.2, M2, 5, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((5.8, 25.0, -0.8), (2.3, 2.2, 2.3), M3, 6, n_sides=6)
    # Roaring glowing nebula-violet prism hearth mouth centered in front!
    sc.add_beveled_box((-1.0, 7.6, 6.0), (8.4, 6.6, 2.4), 0.8, M2, 7, rot_mat=rm)
    sc.add_faceted_gem((-1.0, 7.6, 6.8), (3.8, 3.4, 2.2), M3, 8, n_sides=6)


def _sculpt_celestial_acoustic_desk(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #2 (workbench): Wide mahogany composer's drafting desk with tilted parchment score, brass mini-harp & cyan lamp."""
    rm = rot_y(14.0)
    for sx in (-7.4, 7.4):
        sc.add_beveled_box((sx, 6.8, 0.0), (3.2, 10.6, 9.8), 0.55, M5, 1, rot_mat=rm)
    sc.add_beveled_box((0.0, 4.4, 0.0), (15.4, 2.0, 7.4), 0.45, M5, 2, rot_mat=rm)
    sc.add_beveled_box((0.0, 12.6, 0.0), (20.6, 3.2, 12.4), 0.75, M1, 3, rot_mat=rm @ rot_x(10.0), relief=RELIEF_WOOD_PLANKS)
    # Left bay: Tilted cream symphony manuscript score (M4 parchment — ZERO emissive!)
    sc.add_beveled_box((-3.8, 15.0, 0.8), (8.8, 1.4, 8.2), 0.3, M4, 4, rot_mat=rm @ rot_x(18.0))
    # Right bay: Miniature gilded tuning harp sitting cleanly atop the composer desk!
    harp = [(3.4, 14.0, 0.8), (3.4, 20.6, 0.8), (7.6, 19.6, 0.8), (7.0, 14.0, 0.8)]
    sc.add_spline_tube(harp, [1.0, 1.0, 0.9, 1.0], [0.85, 0.85, 0.75, 0.85], M2, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((5.4, 14.6, 0.8), (5.4, 19.8, 0.8), 0.65, 0.65, M3, 6)
    # Arched gilded conservatory desk lamp illuminating the score with astral-cyan starlight!
    arm = [(-7.4, 14.2, -3.2), (-6.8, 22.8, -2.4), (-1.4, 22.6, -0.4)]
    sc.add_spline_tube(arm, [1.25, 1.15, 1.0], [1.15, 1.05, 0.9], M2, 7, n_rings=12, n_sides=6)
    sc.add_faceted_gem((-1.0, 21.4, -0.2), (2.7, 2.2, 2.7), M3, 8, n_sides=8)


def _sculpt_synthesizer_assembly_bench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #3 (workbench): Armored indigo-steel synthesizer bench with oscilloscope screen, twin gold coils & probe gantry."""
    rm = rot_y(12.0)
    for sx in (-7.4, 6.6):
        sc.add_beveled_box((sx, 6.4, 0.0), (3.4, 9.6, 10.0), 0.55, M1, 1, rot_mat=rm)
    sc.add_beveled_box((-0.4, 4.2, 0.0), (14.6, 2.0, 8.8), 0.45, M4, 2, rot_mat=rm)
    sc.add_beveled_box((-0.4, 11.6, 0.0), (19.8, 3.0, 11.6), 0.75, M1, 3, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Left bay: Tilted synthesizer oscilloscope readout box + keyboard deck
    sc.add_beveled_box((-4.4, 15.6, 0.6), (7.6, 5.4, 4.8), 0.6, M4, 4, rot_mat=rm)
    sc.add_beveled_box((-4.4, 15.8, 3.2), (5.8, 3.4, 1.2), 0.25, M3, 5, rot_mat=rm)
    # Right bay: Twin glowing symphony-gold spectral frequency capacitor tubes
    for cx in (4.6, 7.6):
        sc.sculpt_capsule((cx, 13.0, 1.0), (cx, 17.8, 1.0), 1.65, 1.65, M3, 6, flat_caps=True)
        sc.add_ring_torus((cx, 15.6, 1.0), 1.9, 0.55, M2, 7, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    gantry = [(-7.8, 12.6, -2.8), (-7.8, 22.8, -2.8), (2.2, 22.8, -0.8)]
    sc.add_spline_tube(gantry, [1.5, 1.4, 1.25], [1.4, 1.3, 1.15], M2, 8, n_rings=14, n_sides=6)
    sc.add_faceted_gem((2.2, 19.6, -0.8), (2.4, 2.6, 2.4), M3, 9, n_sides=8)


def _sculpt_starlight_glass_kiln(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #4 (furnace): Beehive-domed brick-and-gold glassblowing kiln flanked by twin flared brass optical vents & amber mouth."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (19.6, 3.6, 12.2), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    # Iconic beehive-domed glass kiln chamber
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (7.2, 8.2, 6.4), M4, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 11.4, 0.0), 7.3, 0.95, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 10.6, 5.6), (3.8, 4.2, 2.2), M3, 4)
    sc.sculpt_capsule((0.0, 18.6, 0.0), (0.0, 22.8, 0.0), 3.4, 4.0, M2, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.2, 0.0), (3.2, 2.6, 3.2), M3, 6, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 7.2, 5.8, 0.0), (sx * 9.8, 21.8, 0.0), 2.1, 2.6, M2, 7, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx * 9.6, 21.4, 0.0), 2.9, 0.78, M1, 8, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _sculpt_symphony_astral_altar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #5 (workbench): Four-pillared ivory-marble & indigo-draped music altar with twin golden harp-horns & magenta clef gem."""
    rm = rot_y(12.0)
    for sx in (-7.2, 7.2):
        for sz in (-4.0, 4.0):
            sc.add_beveled_box((sx, 6.2, sz), (3.4, 9.2, 3.2), 0.55, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 11.4, 0.0), (20.4, 3.4, 12.2), 0.8, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 10.0, 5.6), (15.8, 4.4, 1.6), 0.45, M2, 3, rot_mat=rm, relief=RELIEF_BROCADE)
    # Twin gracefully curved S-shaped golden harp-horns arching over a hovering spectral-magenta clef crystal!
    for sx in (-1.0, 1.0):
        horn = [(sx * 7.8, 13.0, 0.0), (sx * 9.4, 17.8, 0.0), (sx * 6.4, 22.4, 0.0)]
        sc.add_spline_tube(horn, [1.55, 1.4, 0.95], [1.35, 1.2, 0.85], M4, 4, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 18.8, 0.0), (4.6, 5.4, 3.6), M3, 5, n_sides=8)
    sc.add_ring_torus((0.0, 18.8, 0.0), 6.0, 0.85, M4, 6, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)


def _sculpt_nebula_conservatory_lamp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #6 (torch_brazier): Ornate 4-pillar wrought-gold conservatory lantern pavilion with fluted dome spire & gold star core."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (17.4, 3.2, 15.0), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.2, 0.0), (14.0, 3.0, 12.0), 0.7, M4, 2)
    for sx in (-5.0, 5.0):
        for sz in (-4.4, 4.4):
            sc.sculpt_capsule((sx, 7.6, sz), (sx, 19.6, sz), 1.5, 1.3, M2, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Fluted scalloped conservatory cupola dome & slender golden finial spire!
    sc.sculpt_ellipsoid((0.0, 20.8, 0.0), (7.6, 3.2, 6.8), M4, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 22.8, 0.0), (0.0, 1.0, 0.0), 3.2, 1.6, M2, 5, n_sides=6)
    # Suspended glowing symphony-gold star lantern jewel centered inside the open gazebo!
    sc.add_faceted_gem((0.0, 13.6, 0.0), (4.6, 5.8, 4.6), M3, 6, n_sides=8)


def _sculpt_harmonic_relay_spire(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #7 (torch_brazier): Tapered obsidian-and-silver acoustic relay spire with 3 resonator rings & twin tuning-fork dishes."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.4, 3.6, 11.2), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.8, 0.0), (10.4, 4.0, 8.0), 0.75, M1, 2, top_scale=0.78)
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 22.8, 0.0), 2.1, 1.25, M1, 3)
    for ry, rad in ((11.2, 4.2), (15.0, 3.5), (18.8, 2.8)):
        sc.add_ring_torus((0.0, ry, 0.0), rad, 0.82, M2, 4, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 0.0), (2.9, 3.5, 2.9), M3, 5, n_sides=8)
    sc.sculpt_capsule((-8.2, 15.0, 0.0), (8.2, 15.0, 0.0), 1.2, 1.2, M2, 6)
    for sx, ang in ((-1.0, 28.0), (1.0, -28.0)):
        sc.add_ring_torus((sx * 8.6, 16.4, 0.6), 4.2, 1.15, M2, 7, rot_mat=rot_y(sx * 36.0) @ rot_z(ang), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 8.4, 16.4, 1.4), (2.4, 2.4, 1.9), M3, 8, n_sides=6)


def _sculpt_constellation_archive_vault(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #8 (wall_pillar): Double-door mahogany-and-gold conservatory score archive vault with arched pediment & sapphire seal."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (20.0, 3.4, 10.6), 0.75, M2, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (18.4, 15.4, 9.2), 1.1, M1, 2, relief=RELIEF_WOOD_PLANKS)
    # Classical arched golden conservatory pediment crowning the cabinet!
    sc.add_beveled_box((0.0, 20.6, 0.0), (20.2, 2.8, 11.0), 0.7, M2, 3)
    sc.sculpt_ellipsoid((0.0, 22.4, 0.0), (8.2, 2.8, 4.8), M2, 4)
    for sx in (-4.4, 4.4):
        sc.add_beveled_box((sx, 12.2, 4.4), (7.2, 11.8, 1.8), 0.45, M4, 5, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 12.2, 5.6), 4.4, 1.0, M2, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.2, 6.4), (3.4, 3.8, 1.9), M3, 7, n_sides=8)


def _sculpt_resonance_battery_tower(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #9 (wall_pillar): Cylindrical tiered dark-steel & rose-gold cosmic capacitor monolith ringed with glowing emerald coils."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (17.6, 3.6, 11.8), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    # Tall ribbed cylindrical cosmic battery tower column
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 19.6, 0.0), 5.6, 4.6, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # 3 bold glowing cosmic-emerald harmonic induction plasma rings wrapping the tower!
    for ry, rad in ((8.4, 6.4), (12.8, 6.0), (17.2, 5.6)):
        sc.add_ring_torus((0.0, ry, 0.0), rad, 1.25, M3, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Twin vertical rose-gold conductor buttresses flanking left & right + crowning emitter orb!
    for sx in (-6.8, 6.8):
        sc.sculpt_capsule((sx, 4.8, 0.0), (sx * 0.85, 19.2, 0.0), 1.4, 1.15, M2, 4)
    sc.add_ring_torus((0.0, 20.6, 0.0), 5.2, 1.05, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 23.2, 0.0), (3.6, 3.6, 3.6), M3, 6, n_sides=8)


def _sculpt_star_alloy_tuning_anvil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #10 (workbench): Double-horned indigo-steel & gold acoustic tuning anvil on mahogany pedestal with gold wave & mallet."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.8, 4.4, 11.2), 0.8, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 9.2, 0.0), (11.2, 6.8, 7.6), 0.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 14.8, 0.0), (16.4, 5.4, 8.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 17.6, 0.0), (15.8, 1.8, 8.0), 0.4, M2, 4)
    sc.sculpt_capsule((-6.4, 15.0, 0.0), (-13.6, 16.0, 0.0), 3.0, 1.05, M2, 5, flat_caps=False)
    sc.add_beveled_box((9.6, 15.6, 0.0), (5.2, 3.8, 6.8), 0.55, M2, 6)
    sc.add_faceted_gem((0.0, 9.4, 4.2), (3.4, 2.4, 1.6), M3, 7, n_sides=8)
    # Resting orchestral tuning mallet angled atop the anvil table!
    sc.sculpt_capsule((-3.2, 19.6, 0.4), (5.4, 24.4, 0.4), 1.15, 1.15, M4, 8)
    sc.sculpt_ellipsoid((5.4, 24.2, 0.4), (2.4, 3.0, 2.4), M2, 9, local_rot=rot_z(-32.0))


# ==============================================================================
# D. 2 BOSS ORPHEUS SUMMONS & 8 BESPOKE BOSS ORPHEUS RELIC SCULPTORS
# ==============================================================================

def _sculpt_summon_e13_celestial_baton(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Summon #1: Dramatic diagonal ebony-and-gold maestro conductor's baton with rose-gold pommel, star rings & blazing tip."""
    # Bold pear-shaped sculpted rose-gold & obsidian conductor's grip pommel (lower-left)
    sc.sculpt_ellipsoid((0.0, 4.6, 0.0), (3.4, 4.4, 3.4), M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 8.6, 0.0), 3.4, 1.0, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Tapered obsidian-and-gold conducting wand shaft rising up to star-crown finial
    sc.sculpt_capsule((0.0, 8.8, 0.0), (0.0, 25.0, 0.0), 2.0, 1.15, M1, 3, flat_caps=True)
    # Twin intersecting tilted golden harmonic orbital star-rings circling the upper shaft!
    sc.add_ring_torus((0.0, 18.6, 0.0), 6.6, 1.1, M2, 4, rot_mat=rot_x(56.0) @ rot_z(24.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 18.6, 0.0), 5.8, 0.95, M3, 5, rot_mat=rot_x(-56.0) @ rot_z(-24.0), n_seg=20, n_sides=6)
    # Blazing symphony-gold starburst conductor's beacon crystal crowning the baton tip!
    sc.add_faceted_gem((0.0, 26.6, 0.0), (4.4, 4.6, 4.4), M3, 6, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 2.4, 26.6, 0.0), (sx * 0.92, 0.38, 0.0), 4.8, 1.5, M3, 7, n_sides=4)


def _sculpt_summon_e13_astral_metronome(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Summon #2: Classic pyramidal stepped mahogany-and-brass concert metronome box with oscillating pendulum & violet star weight."""
    # Wide stepped gold-trimmed mahogany base plinth (ZERO emissive on wood!)
    sc.add_beveled_box((0.0, 3.4, 0.0), (17.2, 3.2, 11.4), 0.75, M2, 1)
    # Iconic tapering truncated-pyramid concert metronome mahogany cabinet body!
    sc.add_beveled_box((0.0, 13.0, -0.8), (15.2, 17.0, 9.6), 1.05, M1, 2, top_scale=0.42, relief=RELIEF_WOOD_PLANKS)
    # Recessed silver tempo scale plate on the front face + brass crown cap!
    sc.add_beveled_box((0.0, 13.0, 3.6), (8.4, 13.6, 1.4), 0.35, M4, 3, top_scale=0.50)
    sc.add_beveled_box((0.0, 22.0, -0.8), (7.6, 2.2, 5.6), 0.5, M2, 4)
    # Tilted oscillating silver pendulum wand swinging cleanly right-ward (+X) with blazing nebula-violet star weight!
    sc.sculpt_capsule((0.0, 6.2, 4.6), (7.4, 21.8, 4.6), 1.15, 0.95, M2, 5)
    sc.add_faceted_gem((5.2, 17.2, 5.2), (3.4, 3.8, 2.4), M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 7.0, 4.8), (2.4, 2.4, 1.8), M3, 7, n_sides=8)


def _sculpt_relic_e13_orpheus_laurel_crown(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Relic #1: Open Greek golden laurel wreath diadem of curved sculpted golden leaves cradling a blazing solar star gem."""
    # Bold open horseshoe circular gilded-gold wreath branch!
    sc.add_ring_torus((0.0, 12.6, 0.0), 8.2, 1.35, M2, 1, arc_rad=math.radians(280.0), start_rad=math.radians(-50.0), n_seg=24, n_sides=8)
    # 10 layered sculpted golden & ivory laurel leaves fanning gracefully along both arched branches!
    for side in (-1.0, 1.0):
        for li in range(5):
            ang = math.radians(-30.0 + li * 38.0) if side > 0 else math.radians(210.0 - li * 38.0)
            lx = math.cos(ang) * 8.6
            ly = 12.6 + math.sin(ang) * 8.6
            tilt_deg = math.degrees(ang) + (32.0 if side > 0 else -32.0)
            sc.sculpt_ellipsoid((lx, ly, 0.4), (3.4, 1.65, 1.35), M1 if li % 2 == 0 else M4, 2 + li, local_rot=rot_z(tilt_deg))
    # Radiant symphony-gold sovereign star gem at apex + 4 symmetrical star-berry crystal buds + base clasp gem!
    sc.add_ring_torus((0.0, 21.0, 0.6), 3.6, 0.85, M2, 12, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 21.0, 1.6), (3.4, 3.8, 2.4), M3, 13, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_faceted_gem((sx * 8.2, 13.0, 1.5), (1.6, 1.6, 1.5), M3, 15, n_sides=6)
        sc.add_faceted_gem((sx * 6.4, 17.8, 1.5), (1.55, 1.55, 1.5), M3, 16, n_sides=6)
    sc.add_beveled_box((0.0, 4.8, 0.0), (7.6, 2.8, 3.2), 0.6, M4, 14)
    sc.add_faceted_gem((0.0, 4.8, 2.0), (1.9, 1.9, 1.5), M3, 17, n_sides=8)


def _sculpt_relic_e13_golden_astral_lyre(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Relic #2: Iconic symmetrical S-curved twin-horned classical golden lyre on indigo soundbox with 5 astral-cyan strings."""
    # Rounded indigo-and-gold classical tortoiseshell acoustic soundbox base
    sc.sculpt_ellipsoid((0.0, 6.2, 0.0), (7.8, 4.4, 4.6), M4, 1, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 6.6, 0.0), 7.6, 1.15, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Twin dramatic symmetrical S-curved gilded lyre arms sweeping outward & curving inward at the top!
    for sx in (-1.0, 1.0):
        arm = [(sx * 6.0, 7.6, 0.0), (sx * 10.2, 13.8, 0.0), (sx * 8.6, 20.6, 0.0), (sx * 5.6, 23.6, 0.0)]
        sc.add_spline_tube(arm, [1.85, 1.75, 1.55, 1.25], [1.55, 1.45, 1.3, 1.05], M1, 3, n_rings=16, n_sides=8)
        sc.sculpt_ellipsoid((sx * 5.6, 23.8, 0.0), (1.85, 1.85, 1.85), M2, 4)
    # Ornate horizontal golden tuning crossbar bridging the twin arms (y=21.2)
    sc.sculpt_capsule((-8.2, 21.2, 0.0), (8.2, 21.2, 0.0), 1.45, 1.45, M2, 5, flat_caps=True)
    # 5 shimmering vertical glowing astral-cyan starlight harp strings + centerpiece star gem!
    for sx in (-4.4, -2.2, 0.0, 2.2, 4.4):
        sc.sculpt_capsule((sx, 9.2, 0.0), (sx, 21.0, 0.0), 0.72, 0.72, M3, 6)
    sc.add_faceted_gem((0.0, 6.4, 4.4), (2.8, 2.8, 1.8), M3, 7, n_sides=8)


def _sculpt_relic_e13_nebula_gramophone_horn(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Relic #3: Square mahogany turntable plinth with obsidian vinyl star-disc & huge flared brass gramophone horn + magenta orb."""
    rm = rot_y(16.0)
    # Square mahogany antique gramophone player box plinth (ZERO emissive on wood!) + black obsidian record platter
    sc.add_beveled_box((-2.4, 5.2, 0.0), (14.6, 5.6, 12.0), 0.8, M4, 1, rot_mat=rm, relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_capsule((-2.4, 8.2, 0.0), (-2.4, 9.4, 0.0), 5.6, 5.6, M2, 2, flat_caps=True)
    # Sweeping curved antique brass acoustic gramophone horn blossoming huge toward upper-right (+X/+Y)!
    horn = [(-6.4, 8.8, -0.4), (-7.0, 14.4, -0.2), (-2.4, 17.6, 0.0), (4.6, 18.4, 0.4)]
    sc.add_spline_tube(horn, [1.5, 2.1, 3.6, 6.2], [1.4, 2.0, 3.4, 5.8], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=10)
    sc.add_ring_torus((5.0, 18.4, 0.4), 6.4, 1.2, M1, 4, rot_mat=rot_y(82.0) @ rot_x(-8.0), n_seg=18, n_sides=6)
    # Blazing spectral-magenta sonic resonance orb projecting cleanly out of the flared gramophone horn bell!
    sc.add_faceted_gem((6.6, 18.4, 0.6), (3.8, 4.2, 3.8), M3, 5, n_sides=8)
    sc.add_faceted_gem((-2.4, 9.6, 0.0), (2.2, 1.4, 2.2), M3, 6, n_sides=6)


def _sculpt_relic_e13_starlight_tuning_fork(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Relic #4: Sculptural oversized U-shaped silver-and-gold concert tuning fork on obsidian resonance box with sapphire wave."""
    # Faceted dark-obsidian & gold acoustic resonance box pedestal
    sc.add_beveled_box((0.0, 4.0, 0.0), (16.4, 4.6, 9.8), 0.9, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 6.4, 0.0), 3.4, 0.95, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Heavy vertical tuning fork stem rising to massive crisp U-shaped silver resonator tines!
    sc.sculpt_capsule((0.0, 6.4, 0.0), (0.0, 11.4, 0.0), 2.0, 1.85, M2, 3, flat_caps=True)
    tines = [(-6.2, 24.4, 0.0), (-6.2, 13.8, 0.0), (0.0, 11.2, 0.0), (6.2, 13.8, 0.0), (6.2, 24.4, 0.0)]
    sc.add_spline_tube(tines, [2.0, 2.15, 2.3, 2.15, 2.0], [1.75, 1.85, 2.0, 1.85, 1.75], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=8)
    for sx in (-6.2, 6.2):
        sc.sculpt_ellipsoid((sx, 24.6, 0.0), (2.2, 1.6, 2.0), M2, 5)
    # Crackling glowing starlight-sapphire standing-wave acoustic arc spanning between the twin tines!
    wave = [(-4.8, 19.6, 0.0), (-2.2, 22.0, 0.6), (0.0, 17.6, 0.0), (2.2, 22.0, -0.6), (4.8, 19.6, 0.0)]
    sc.add_spline_tube(wave, [1.05, 1.25, 1.35, 1.25, 1.05], [0.9, 1.1, 1.2, 1.1, 0.9], M3, 6, n_rings=18, n_sides=6)
    sc.add_faceted_gem((0.0, 19.6, 0.6), (3.0, 3.2, 2.6), M3, 7, n_sides=8)


def _sculpt_relic_e13_celestial_orrery_stand(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Relic #5: Brass clockwork gear-pedestal supporting a blazing stellar-amber sun & 3 cantilevered orbiting planets."""
    # Stepped brass-and-obsidian planetary gear drum base
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 5.8, 0.0), 7.6, 6.8, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 5.8, 0.0), 7.6, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Central vertical brass drive column holding the blazing faceted stellar-amber sun globe!
    sc.sculpt_capsule((0.0, 5.8, 0.0), (0.0, 15.6, 0.0), 1.85, 1.55, M1, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 16.8, 0.0), 6.8, 0.85, M1, 15, rot_mat=rot_x(72.0) @ rot_z(-16.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.0, 17.4, 0.0), (4.8, 4.8, 4.8), M3, 4, n_sides=8)
    # 3 staggered cantilevered horizontal brass planetary arms at distinct heights holding 3 orbiting worlds!
    planets = [
        (-8.6, 11.4, 2.4, 2.7, M4),
        (9.0, 14.6, -1.8, 3.0, M2),
        (-6.2, 22.4, -2.6, 2.4, M3),
    ]
    for pi, (px, py, pz, pr, pm) in enumerate(planets):
        sc.sculpt_capsule((0.0, py - 2.6, 0.0), (px, py - 2.6, pz), 1.0, 1.0, M1, 5 + pi)
        sc.sculpt_capsule((px, py - 2.6, pz), (px, py, pz), 0.9, 0.9, M1, 8 + pi)
        sc.sculpt_ellipsoid((px, py + 0.8, pz), (pr, pr, pr), pm, 11 + pi)
    sc.add_ring_torus((9.0, 15.4, -1.8), 4.4, 0.68, M1, 14, rot_mat=rot_x(68.0) @ rot_z(18.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((-8.6, 12.2, 4.6), (1.45, 1.45, 1.45), M3, 16, n_sides=6)


def _sculpt_relic_e13_symphony_score_lectern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Relic #6: Tall tripod golden orchestra conductor's music stand supporting open parchment score (ZERO emissive on parchment!) & violet aura."""
    # Ornate 3-leg curved golden tripod base & fluted central lectern pedestal column
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 7.6, 2.2, math.sin(la) * 6.8), (0.0, 6.2, 0.0), 1.35, 1.55, M1, 1)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 14.8, 0.0), 1.75, 1.55, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Tilted angled gold music desk tray + open cream parchment orchestral score (M4 parchment — ZERO emissive!)
    rm_d = rot_x(-26.0)
    sc.add_beveled_box((0.0, 16.6, -0.4), (17.8, 10.6, 2.0), 0.55, M2, 3, rot_mat=rm_d, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 17.2, 0.8), (15.4, 8.8, 1.4), 0.35, M4, 4, rot_mat=rm_d)
    sc.add_beveled_box((0.0, 12.6, 2.4), (17.6, 1.6, 2.4), 0.35, M1, 5, rot_mat=rm_d)
    # Floating glowing nebula-violet holographic conductor's star-clef hovering cleanly above the open score!
    sc.add_faceted_gem((0.0, 22.8, 2.2), (3.4, 3.8, 2.4), M3, 6, n_sides=8)
    sc.add_ring_torus((0.0, 22.8, 2.2), 5.0, 0.72, M3, 7, rot_mat=rot_x(68.0), n_seg=16, n_sides=6)


def _sculpt_relic_e13_prism_bell_chime(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Relic #7: Arched crescent silver suspension chime-bar hanging 5 graduated glowing cosmic-emerald & gold tubular prism bells."""
    # Top brass hanging suspension eye-ring + broad gracefully arched silver crescent chime-bar (y=19.4)
    sc.add_ring_torus((0.0, 23.6, 0.0), 2.4, 0.85, M2, 1, n_seg=14, n_sides=6)
    bar = [(-10.0, 17.8, 0.0), (-5.2, 20.8, 0.0), (0.0, 21.6, 0.0), (5.2, 20.8, 0.0), (10.0, 17.8, 0.0)]
    sc.add_spline_tube(bar, [1.55, 1.75, 1.9, 1.75, 1.55], [1.35, 1.55, 1.65, 1.55, 1.35], M1, 2, n_rings=18, n_sides=8)
    # 5 graduated shimmering vertical hanging tubular prism wind-chime bells (longest dead-center)!
    chimes = [(-7.4, 8.6, M2), (-3.8, 12.2, M3), (0.0, 15.6, M3), (3.8, 12.2, M3), (7.4, 8.6, M2)]
    for ci, (cx, clen, cmid) in enumerate(chimes):
        top_y = 19.6 - abs(cx) * 0.16
        bot_y = top_y - clen
        sc.sculpt_capsule((cx, bot_y, 0.0), (cx, top_y, 0.0), 1.55, 1.35, cmid, 3 + ci, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((cx, bot_y + 0.6, 0.0), 1.8, 0.55, M4, 8 + ci, rot_mat=rot_x(90.0), n_seg=10, n_sides=6)


def _sculpt_relic_e13_maestro_constellation_mask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E13 Relic #8: Sculpted Venetian-style midnight-indigo & gold masquerade half-mask with asymmetric sun-plume & magenta eyes."""
    # Contoured convex theatrical masquerade mask faceplate curving around cheeks & nose bridge
    sc.sculpt_ellipsoid((0.0, 11.4, 0.8), (9.4, 6.2, 4.0), M1, 1, relief=RELIEF_BROCADE)
    sc.sculpt_ellipsoid((0.0, 7.0, 1.6), (4.4, 3.6, 3.0), M1, 2)
    # Ornate gilded golden filigree brow-arch & nose-ridge crest
    brow = [(-9.4, 12.8, 2.2), (-4.6, 16.4, 4.0), (0.0, 14.8, 4.6), (4.6, 16.4, 4.0), (9.4, 12.8, 2.2)]
    sc.add_spline_tube(brow, [1.25, 1.45, 1.55, 1.45, 1.25], [1.05, 1.2, 1.3, 1.2, 1.05], M2, 3, n_rings=18, n_sides=6)
    sc.sculpt_capsule((0.0, 8.4, 4.4), (0.0, 15.0, 4.6), 1.05, 1.05, M2, 4)
    # Dramatic asymmetric fan of 3 sculpted metallic golden sun-rays sweeping off right temple (+X/+Y)!
    for ri, (dx, dy, rl) in enumerate(((0.35, 0.94, 9.6), (0.68, 0.73, 8.8), (0.90, 0.44, 7.6))):
        sc.add_crystal_prism((5.8, 15.2, 1.6), (dx, dy, -0.05), rl, 1.45, M2 if ri != 1 else M4, 5 + ri, n_sides=4, tip_frac=0.55)
    # Glowing spectral-magenta constellation eye-slits & forehead star diamond!
    for sx in (-4.0, 4.0):
        sc.sculpt_ellipsoid((sx, 12.0, 4.2), (2.7, 1.45, 1.35), M3, 8, local_rot=rot_z(sx * -4.0))
    sc.add_faceted_gem((0.0, 15.8, 4.8), (2.0, 2.4, 1.5), M3, 9, n_sides=6)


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
# 64 UNIQUE BATCH 10 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 NEBULA SPECTRAL OPTICS & SYMPHONY MATERIALS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 10 MATERIALS (B10_SHARED_MATS — strictly pre-B10!)
    # --------------------------------------------------------------------------
    {
        "id": "mat_nebula_star_ingot",
        "name": "Thỏi Tinh Vân Quang Phổ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.48, 1.0],
        "desc": "Thỏi hợp kim tinh vân hắc diện ánh vàng hồng kẹp đai vàng khảm lõi lăng kính tím rực — Vật liệu cốt lõi chế đĩa nhiễu xạ, màn trập chòm sao và Đũa Chỉ Huy Orpheus.",
        "sculpt": _fn_sculpt(
            _sculpt_nebula_star_ingot, {1: "obsidian", 2: "gold", 3: "void_core", 4: "rose_gold"},
            emissive={3: EMI_NEBULA_VIOLET}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_astral_lyre_string",
        "name": "Dây Đàn Hạc Tinh Tú Ánh Sao",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Ống cuộn gỗ gụ viền vàng quấn dây đàn hạc tinh tú tỏa ánh sao vàng rực cùng chốt lên dây dùng chế ngựa đàn giao hưởng, lưỡi gà cộng hưởng và Đũa Chỉ Huy Orpheus.",
        "sculpt": _fn_sculpt(
            _sculpt_astral_lyre_string, {1: "mahogany", 2: "gold", 3: "gold_core", 4: "ivory_bone"},
            emissive={3: EMI_SYMPHONY_GOLD}, spec_mats={2}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cosmic_prism_crystal",
        "name": "Pha Lê Lăng Kính Vũ Trụ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Khối lăng kính tam giác tán sắc quang phổ đặt nghiêng trên giá thép bạc phóng tia sáng lam rực dùng chế thấu kính tinh vân, ống dẫn sóng quang tử và Máy Đánh Nhịp Thức Tỉnh.",
        "sculpt": _fn_sculpt(
            _sculpt_cosmic_prism_crystal, {1: "dark_steel", 2: "silver", 3: "cyan_core", 4: "rogue_indigo"},
            emissive={3: EMI_ASTRAL_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_harmonic_tuning_coil",
        "name": "Cuộn Cảm Âm Thoa Cộng Hưởng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.84],
        "desc": "Cuộn dây đồng đỏ bọc bích vàng hồng đội âm thoa bạc phát xung cộng hưởng hồng tím làm nền chế con lắc thiên cầu, tụ điện song trụ và Đũa Chỉ Huy Orpheus.",
        "sculpt": _fn_sculpt(
            _sculpt_harmonic_tuning_coil, {1: "copper", 2: "silver", 3: "magenta_core", 4: "rose_gold"},
            emissive={3: EMI_SPECTRAL_MAGENTA}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_celestial_sheet_parchment",
        "name": "Bản Nhạc Tinh Cầu Khắc Vàng",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Trang giấy da chép khuông nhạc khắc vàng niêm phong ấn gỗ gụ nạm khóa nhạc ánh sao dùng chế ngựa đàn, tấm tiêu âm, bản vẽ lò quang phổ và Máy Đánh Nhịp Thức Tỉnh.",
        "sculpt": _fn_sculpt(
            _sculpt_celestial_sheet_parchment, {1: "parchment", 2: "gold", 3: "gold_core", 4: "mahogany"},
            emissive={3: EMI_SYMPHONY_GOLD}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_stardust_resonator_core",
        "name": "Lõi Cộng Hưởng Bụi Sao",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Viên tinh thể bụi sao xanh lam lơ lửng giữa đôi cung cộng hưởng bạc trên đế từ hắc diện cung cấp tần số chuẩn cho khung con quay, vi mạch ánh sao và Đũa Chỉ Huy Orpheus.",
        "sculpt": _fn_sculpt(
            _sculpt_stardust_resonator_core, {1: "obsidian", 2: "silver", 3: "potion_sapphire", 4: "gold"},
            emissive={3: EMI_STARLIGHT_SAPPHIRE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_nebula_velvet_ribbon",
        "name": "Dải Lụa Tinh Vân Tím Biếc",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.84],
        "desc": "Dải nơ nhung tím biếc thắt uyển chuyển cài trâm sao vàng nạm ngọc hồng tím dùng chế ống đồ án giao hưởng, tấm tiêu âm, bình khiên sương và Máy Đánh Nhịp Thức Tỉnh.",
        "sculpt": _fn_sculpt(
            _sculpt_nebula_velvet_ribbon, {1: "royal_velvet", 2: "gold", 3: "magenta_core", 4: "eggplant_purple"},
            emissive={3: EMI_SPECTRAL_MAGENTA}, spec_mats={2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_spectral_quartz_diode",
        "name": "Đi-ốt Thạch Anh Quang Phổ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.96, 0.62],
        "desc": "Bóng đi-ốt thủy tinh thạch anh trong suốt chứa sợi đốt ngọc lục bảo trên chân đế thép bốn chấu vàng dùng chế vi mạch ánh sao, tụ điện, ống chưng cất và Máy Đánh Nhịp Thức Tỉnh.",
        "sculpt": _fn_sculpt(
            _sculpt_spectral_quartz_diode, {1: "glass_ice", 2: "gold", 3: "emerald", 4: "dark_steel"},
            emissive={3: EMI_COSMIC_EMERALD}, spec_mats={1, 2}, yaw=16.0, pitch=14.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS ORPHEUS DROP MATERIALS (exact loot IDs!)
    {
        "id": "mat_orpheus_astral_chord",
        "name": "Hợp Âm Tinh Tú Của Orpheus",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.48, 1.0],
        "desc": "Khóa nhạc vàng có cánh bạc kết ba dải sóng âm tím rực rơi từ Nhạc Trưởng Thiên Cầu Orpheus — Dùng dựng Đài Giao Hưởng Thiên Cầu và điều chế Bình Tụ Quang Chòm Sao.",
        "sculpt": _fn_sculpt(
            _sculpt_orpheus_astral_chord, {1: "solar_gold", 2: "silver", 3: "void_core", 4: "rogue_indigo"},
            emissive={3: EMI_NEBULA_VIOLET}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_nebula_prism_shard",
        "name": "Mảnh Lăng Kính Tinh Vân Orpheus",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Cụm ba lưỡi tinh thể lăng kính lam rực vỡ ra từ khối thiên thạch hắc diện của Nhạc Trưởng Thiên Cầu Orpheus — Dùng dựng Lò Nung Pha Lê Ánh Sao và Bình Bầu Dòng Chảy Tinh Vân.",
        "sculpt": _fn_sculpt(
            _sculpt_nebula_prism_shard, {1: "obsidian", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_ASTRAL_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_celestial_symphony_dust",
        "name": "Bụi Giao Hưởng Thiên Cầu",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.84],
        "desc": "Chén bạc viền vàng đầy ắp làn bụi sao hồng tím cuộn xoáy rơi từ Nhạc Trưởng Thiên Cầu Orpheus — Dùng chế Tủ Lưu Trữ Khúc Nhạc Sao và Ống Tiêm Nhịp Nhanh Tinh Vân.",
        "sculpt": _fn_sculpt(
            _sculpt_celestial_symphony_dust, {1: "silver", 2: "gold", 3: "magenta_core", 4: "obsidian"},
            emissive={3: EMI_SPECTRAL_MAGENTA}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_harmonic_star_filament",
        "name": "Sợi Quang Tơ Sao Cộng Hưởng",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuỗi tơ ánh sao vàng bạc xoắn kép giữa hai đầu kẹp chàm vàng rơi từ Nhạc Trưởng Thiên Cầu Orpheus — Dùng dựng Trụ Tích Năng Cộng Hưởng và Bình Cao Trào Nhạc Trưởng Orpheus.",
        "sculpt": _fn_sculpt(
            _sculpt_harmonic_star_filament, {1: "rogue_indigo", 2: "gold", 3: "gold_core", 4: "silver"},
            emissive={3: EMI_SYMPHONY_GOLD}, yaw=18.0, pitch=14.0,
        ),
    },

    #    #13..#28 = 16 CRAFTED ADVANCED ASTRAL OPTICS & ACOUSTIC TECH MATERIALS (0 dead-ends, incl. 3 blueprints!)
    {
        "id": "mat_diffraction_grating_disc",
        "name": "Đĩa Nhiễu Xạ Quang Phổ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Đĩa khắc rãnh bạc viền thép chàm tám chấu vàng tách chùm sáng tinh vân qua tâm quang học lam dùng chế khẩu độ màn trập, bản vẽ lò quang phổ và ống tiêm sinh lực.",
        "sculpt": _fn_sculpt(
            _sculpt_diffraction_grating_disc, {1: "rogue_indigo", 2: "silver", 3: "cyan_core", 4: "gold"},
            emissive={3: EMI_ASTRAL_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_celestial_metronome_pendulum",
        "name": "Con Lắc Nhịp Điệu Thiên Cầu",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Thanh con lắc đồng thau treo xà gỗ gụ mang quả đối trọng trượt vàng hồng và quả lắc sao vàng giữ nhịp chuẩn xác cho khung con quay thiên thể và ống tiêm nhịp nhanh.",
        "sculpt": _fn_sculpt(
            _sculpt_celestial_metronome_pendulum, {1: "brass", 2: "rose_gold", 3: "gold_core", 4: "mahogany"},
            emissive={3: EMI_SYMPHONY_GOLD}, spec_mats={1, 2}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_nebula_spectro_lens",
        "name": "Thấu Kính Quang Phổ Tinh Vân",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.48, 1.0],
        "desc": "Thấu kính hội tụ hai mặt lồi tím tinh vân đóng viền vàng tay nắm hắc diện giúp hội tụ ánh sao cho khẩu độ màn trập, đèn nhạc viện và huyết thanh cảm âm.",
        "sculpt": _fn_sculpt(
            _sculpt_nebula_spectro_lens, {1: "gold", 2: "obsidian", 3: "void_core", 4: "silver"},
            emissive={3: EMI_NEBULA_VIOLET}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_acoustic_brass_reed",
        "name": "Lưỡi Gà Cộng Hưởng Đồng Thau",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Dàn năm lưỡi gà đồng thau cao thấp bắt vít trên bệ gỗ sồi gắn thanh kích âm hổ phách tạo thanh sắc trầm bổng cho ống đồ án giao hưởng, đe chỉnh âm và bình cuồng nộ.",
        "sculpt": _fn_sculpt(
            _sculpt_acoustic_brass_reed, {1: "brass", 2: "oak_wood", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_STELLAR_AMBER}, spec_mats={1, 4}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_photon_waveguide_tube",
        "name": "Ống Dẫn Sóng Quang Tử",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Ống dẫn sóng khuỷu vuông bằng bạc bích vàng dẫn truyền chùm quang tử xanh lam không suy hao cho cuộn cáp quang phổ, lò quang phổ tinh vân và bình tụ quang chòm sao.",
        "sculpt": _fn_sculpt(
            _sculpt_photon_waveguide_tube, {1: "silver", 2: "gold", 3: "potion_sapphire", 4: "chrono_navy"},
            emissive={3: EMI_STARLIGHT_SAPPHIRE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_astral_capacitor_bank",
        "name": "Tụ Điện Tinh Tú Song Trụ",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.32, 0.96, 0.62],
        "desc": "Cụm ba bình tụ hắc diện bọc đai đồng thau nối thanh đồng đỏ tích trữ năng lượng ngọc lục bảo cho tháp tiếp sóng cộng hưởng, trụ tích năng và ống tiêm ép xung.",
        "sculpt": _fn_sculpt(
            _sculpt_astral_capacitor_bank, {1: "obsidian", 2: "brass", 3: "emerald", 4: "copper"},
            emissive={3: EMI_COSMIC_EMERALD}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_symphony_peg_bridge",
        "name": "Ngựa Đàn Chỉnh Âm Giao Hưởng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.84],
        "desc": "Vòm ngựa đàn gỗ gụ chạm vàng gắn bốn khóa ngà nạm ngọc cộng hưởng hồng tím căng dây hoàn hảo cho ống đồ án giao hưởng, bàn soạn nhạc và bình đôi hòa âm.",
        "sculpt": _fn_sculpt(
            _sculpt_symphony_peg_bridge, {1: "mahogany", 2: "gold", 3: "magenta_core", 4: "ivory_bone"},
            emissive={3: EMI_SPECTRAL_MAGENTA}, spec_mats={2}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_constellation_aperture_iris",
        "name": "Khẩu Độ Màn Trập Chòm Sao",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Khung lục giác thép đen xếp sáu lá màn trập đồng thau đóng mở nhịp nhàng quanh nhân sao vàng dùng chế sổ đồ án đài thiên văn, đèn nhạc viện và ống ma năng lăng kính.",
        "sculpt": _fn_sculpt(
            _sculpt_constellation_aperture_iris, {1: "dark_steel", 2: "brass", 3: "gold_core", 4: "silver"},
            emissive={3: EMI_SYMPHONY_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_starlight_synthesizer_chip",
        "name": "Vi Mạch Tổng Hợp Ánh Sao",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Phiến vi mạch gốm lam tám chân vàng khắc tinh thể sóng quang phổ xanh lam điều phối hòa âm cho bàn lắp ráp bộ tổng hợp, tháp tiếp sóng và ống tiêm ép xung.",
        "sculpt": _fn_sculpt(
            _sculpt_starlight_synthesizer_chip, {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_ASTRAL_CYAN}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_harmonic_baffle_plate",
        "name": "Tấm Tiêu Âm Tinh Thể",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.80, 0.48, 1.0],
        "desc": "Tấm phản xạ hình thoi xanh chàm gắn bốn chóp tiêu âm bạc quanh viên tinh thể cộng hưởng tím dùng dựng đài giao hưởng, tủ lưu trữ khúc nhạc và bình hộ thuẫn lăng kính.",
        "sculpt": _fn_sculpt(
            _sculpt_harmonic_baffle_plate, {1: "rogue_indigo", 2: "brass", 3: "void_core", 4: "silver"},
            emissive={3: EMI_NEBULA_VIOLET}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_nebula_distillation_coil",
        "name": "Ống Xoắn Chưng Cất Tinh Vân",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.96, 0.62],
        "desc": "Ống xoắn chưng cất hình trôn ốc xanh ngọc kẹp giữa đôi cổ góp vàng hồng và trụ hắc diện chiết xuất tinh chất cho các bình sinh lực, ma năng và khay đôi tinh vân.",
        "sculpt": _fn_sculpt(
            _sculpt_nebula_distillation_coil, {1: "rose_gold", 2: "silver", 3: "emerald", 4: "obsidian"},
            emissive={3: EMI_COSMIC_EMERALD}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_celestial_gyro_gimbal",
        "name": "Khung Con Quay Thiên Thể",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Đôi vòng kinh tuyến vàng bạc xoay lồng nhau trên bệ hắc diện ôm quả cầu xanh lam và vệ tinh bạc giúp định vị cho sổ đồ án đài thiên văn và bình thợ săn ngân hà.",
        "sculpt": _fn_sculpt(
            _sculpt_celestial_gyro_gimbal, {1: "gold", 2: "obsidian", 3: "potion_sapphire", 4: "silver"},
            emissive={3: EMI_STARLIGHT_SAPPHIRE}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_spectral_fiber_spool",
        "name": "Cuộn Cáp Quang Phổ Tinh Vân",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.98, 0.44, 0.84],
        "desc": "Trống cuộn thép đen quấn chặt bó cáp quang phổ hồng tím nối đầu cắm bạc truyền tín hiệu siêu tốc cho bàn lắp ráp bộ tổng hợp, tháp tiếp sóng và bình khiên sương.",
        "sculpt": _fn_sculpt(
            _sculpt_spectral_fiber_spool, {1: "dark_steel", 2: "silver", 3: "magenta_core", 4: "brass"},
            emissive={3: EMI_SPECTRAL_MAGENTA}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blueprint_prism_forge",
        "name": "Bản Vẽ Lò Quang Phổ Tinh Vân",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Bảng vẽ gỗ gụ kẹp thanh vàng giữ tờ đồ án trắng hiện nổi sơ đồ lò lăng kính ánh lam hướng dẫn chế tác Lò Quang Phổ Tinh Vân và Lò Nung Pha Lê Ánh Sao.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_prism_forge, {1: "parchment", 2: "gold", 3: "cyan_core", 4: "mahogany", 5: "chrono_navy"},
            emissive={3: EMI_ASTRAL_CYAN}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blueprint_symphony_console",
        "name": "Ống Đồ Án Bàn Tổng Hợp Giao Hưởng",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Ống đựng bản vẽ bọc nhung tím bịt đầu vàng đóng triện đàn hạc sáng vàng lưu giữ thiết kế Bàn Soạn Nhạc Thiên Văn, Bàn Lắp Ráp Bộ Tổng Hợp và Đe Chỉnh Âm Hợp Kim Sao.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_symphony_console, {1: "royal_velvet", 2: "gold", 3: "gold_core", 4: "obsidian"},
            emissive={3: EMI_SYMPHONY_GOLD}, spec_mats={2}, yaw=20.0, pitch=14.0, tilt=-32.0,
        ),
    },
    {
        "id": "mat_blueprint_astral_observatory",
        "name": "Sổ Đồ Án Đài Thiên Văn Cộng Hưởng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.48, 1.0],
        "desc": "Cuốn sổ đồ án hắc diện bọc góc vàng mở cánh chiếu nổi mô hình mái vòm thiên văn tím rực hướng dẫn dựng Đài Giao Hưởng Thiên Cầu và Đèn Nhạc Viện Tinh Vân.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_astral_observatory, {1: "obsidian", 2: "gold", 3: "void_core", 4: "chrono_navy"},
            emissive={3: EMI_NEBULA_VIOLET}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, SPECTRAL STIMPACKS & CELESTIAL ELIXIRS (kind: "consumable")
    #    #29..#34 = 2 Vitality (+240/+305 Máu) + 2 Mana (+225/+285 Mana) + 2 Dual vessels
    #    #35..#44 = 10 Combat Stimpacks/Elixirs (100% player_2d3d.gd parity, 285..340s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_nebula_vital_decanter",
        "name": "Bình Sinh Lực Tinh Vân Đỏ",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 240,
        "glow": [1.0, 0.28, 0.42],
        "desc": "Hồi ngay 240 Máu — Bình giọt lệ đỏ thắm đặt trong khung vòm đàn hạc vàng nút bần gỗ sồi hồi phục sinh lực tức thì cho kỹ sư và nhạc công vũ trụ.",
        "sculpt": _fn_sculpt(
            _sculpt_nebula_vital_decanter, {1: "gold", 2: "oak_wood", 3: "potion_crimson", 4: "glass_ice"},
            emissive={3: EMI_VITAL_CRIMSON}, spec_mats={1, 4}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_symphony_vital_ampoule",
        "name": "Ống Tiêm Sinh Lực Giao Hưởng",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 305,
        "glow": [1.0, 0.28, 0.42],
        "desc": "Hồi ngay 305 Máu — Ống tiêm tự động vành cuốn đàn vĩ cầm bằng vàng hồng gắn kim bạc truyền thẳng huyết thanh tinh vân đỏ rực vực dậy sinh mệnh.",
        "sculpt": _fn_sculpt(
            _sculpt_symphony_vital_ampoule, {1: "gold", 2: "silver", 3: "crimson_core", 4: "rose_gold"},
            emissive={3: EMI_VITAL_CRIMSON}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_astral_mana_flagon",
        "name": "Bình Ma Năng Tinh Tú Lam",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 225,
        "glow": [0.46, 0.78, 1.0],
        "desc": "Hồi ngay 225 Mana — Bình bát giác cắt mặt ngọc bích xanh lam quấn vòng thiên văn vàng rót nguồn ma năng dồi dào cho mọi khúc nhạc phép thuật.",
        "sculpt": _fn_sculpt(
            _sculpt_astral_mana_flagon, {1: "gold", 2: "oak_wood", 3: "potion_sapphire", 4: "chrono_navy"},
            emissive={3: EMI_STARLIGHT_SAPPHIRE}, spec_mats={1, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_prism_mana_vial",
        "name": "Ống Ma Năng Lăng Kính Quang Phổ",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 285,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Hồi ngay 285 Mana — Ống lăng kính tam giác bọc ba thanh chỉnh âm bạc mũi nhọn chứa dòng quang năng xanh lam tinh khiết nạp đầy nguồn phép.",
        "sculpt": _fn_sculpt(
            _sculpt_prism_mana_vial, {1: "silver", 2: "oak_wood", 3: "cyan_core", 4: "rogue_indigo"},
            emissive={3: EMI_ASTRAL_CYAN}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_harmonic_twinflask",
        "name": "Bình Đôi Song Dược Hòa Âm",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 245,
        "mana": 230,
        "glow": [0.76, 0.56, 0.96],
        "desc": "Hồi ngay 245 Máu và 230 Mana — Đôi bầu pha lê song hành nối tay cầm vòng vàng chứa đồng thời sinh lực đỏ rực và ma năng xanh lam hòa quyện.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_harmonic_twinflask, {1: "gold", 2: "crimson_core", 3: "cyan_core", 4: "oak_wood"},
            emissive={2: EMI_VITAL_CRIMSON, 3: EMI_ASTRAL_CYAN}, spec_mats={1}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_nebula_carafe_set",
        "name": "Khay Đôi Song Dược Tinh Vân",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 310,
        "mana": 290,
        "glow": [0.78, 0.54, 0.96],
        "desc": "Hồi ngay 310 Máu và 290 Mana — Khay thép đêm hai quai bạc viền vàng nâng đôi bình cắt mặt đỏ thắm và lam sáng phục hồi toàn diện tức thì.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_nebula_carafe_set, {1: "silver", 2: "obsidian", 3: "cyan_core", 4: "crimson_core", 5: "gold"},
            emissive={3: EMI_ASTRAL_CYAN, 4: EMI_VITAL_CRIMSON}, spec_mats={1, 5}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_stim_spectral_overdrive",
        "name": "Ống Tiêm Ép Xung Quang Phổ",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 305.0,
        "mana": 95,
        "glow": [1.0, 0.86, 0.30],
        "desc": "Hồi 95 Mana và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Tháp pháo trong 305 giây) đẩy mạch quang phổ và dàn pháo tự động tới cực hạn!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_spectral_overdrive, {1: "brass", 2: "silver", 3: "gold_core", 4: "obsidian"},
            emissive={3: EMI_SYMPHONY_GOLD}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_orpheus_crescendo",
        "name": "Bình Cao Trào Nhạc Trưởng Orpheus",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 340.0,
        "heal": 125,
        "glow": [1.0, 0.68, 0.24],
        "desc": "Hồi 125 Máu và kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 Máu/giây trong 340 giây) — Tinh luyện từ Sợi Quang Tơ Sao Cộng Hưởng của Nhạc Trưởng Thiên Cầu Orpheus!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_orpheus_crescendo, {1: "obsidian", 2: "gold", 3: "flame_core", 4: "oak_wood"},
            emissive={3: EMI_STELLAR_AMBER}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_prism_bastion",
        "name": "Bình Hộ Thuẫn Lăng Kính",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 320.0,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 320 giây) từ bình thép chàm nẹp chéo vàng kết màn chắn lăng kính vững chắc!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_prism_bastion, {1: "dark_steel", 2: "gold", 3: "cyan_core", 4: "rogue_indigo", 5: "oak_wood"},
            emissive={3: EMI_ASTRAL_CYAN}, spec_mats={1, 2}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_constellation_focus",
        "name": "Bình Tụ Quang Chòm Sao",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 335.0,
        "glow": [0.46, 0.78, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 Mana/giây và giảm 16% tiêu hao Mana trong 335 giây) — Chưng cất từ Hợp Âm Tinh Tú Của Nhạc Trưởng Thiên Cầu Orpheus!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_constellation_focus, {1: "gold", 2: "glass_ice", 3: "potion_sapphire", 4: "rogue_indigo"},
            emissive={3: EMI_STARLIGHT_SAPPHIRE}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_allegro_haste",
        "name": "Ống Tiêm Nhịp Nhanh Tinh Vân",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 295.0,
        "glow": [0.32, 0.96, 0.62],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 295 giây) — Tinh chế từ Bụi Giao Hưởng Thiên Cầu của Nhạc Trưởng Thiên Cầu Orpheus khuấy động tiết tấu thần tốc!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_allegro_haste, {1: "silver", 2: "jade", 3: "emerald", 4: "gold"},
            emissive={3: EMI_COSMIC_EMERALD}, yaw=-22.0, pitch=14.0, tilt=-38.0,
        ),
    },
    {
        "id": "cons_elixir_nebula_aether",
        "name": "Bình Bầu Dòng Chảy Tinh Vân",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 315.0,
        "mana": 105,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Hồi 105 Mana và kích hoạt Dòng Chảy Aether (+8 Mana/giây và giảm 20% tiêu hao Mana trong 315 giây) — Điều chế từ Mảnh Lăng Kính Tinh Vân của Nhạc Trưởng Thiên Cầu Orpheus!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_nebula_aether, {1: "rose_gold", 2: "oak_wood", 3: "cyan_core", 4: "gold"},
            emissive={3: EMI_ASTRAL_CYAN}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_harmonic_instinct",
        "name": "Huyết Thanh Cảm Âm Tinh Tú",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 300.0,
        "glow": [0.98, 0.44, 0.84],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 300 giây) đánh thức cảm âm tinh nhạy xuyên suốt không gian tinh vân!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_harmonic_instinct, {1: "silver", 2: "oak_wood", 3: "magenta_core", 4: "glass_ice"},
            emissive={3: EMI_SPECTRAL_MAGENTA}, spec_mats={1, 4}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_astral_hunter",
        "name": "Bình Thợ Săn Ngân Hà",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 330.0,
        "glow": [0.80, 0.48, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Không (+30% Sát thương và +18% Chí mạng trong 330 giây) kết tinh tinh chất ngân hà tím sắc bén săn hạ những thực thể cổ xưa!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_astral_hunter, {1: "gold", 2: "silver", 3: "void_core", 4: "obsidian"},
            emissive={3: EMI_NEBULA_VIOLET}, spec_mats={1, 2}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_quasar_frost_shield",
        "name": "Bình Khiên Sương Tinh Cầu",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "cryo_shield",
        "buff_duration": 310.0,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Kích hoạt Khiên Băng Giá (+12 Giáp và +50% Phản sát thương trong 310 giây) kết tinh lớp sương lạnh vũ trụ phản ngược đòn đánh kẻ thù!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_quasar_frost_shield, {1: "rogue_indigo", 2: "gold", 3: "cyan_core", 4: "silver", 5: "oak_wood"},
            emissive={3: EMI_ASTRAL_CYAN}, spec_mats={2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_fortissimo_fury",
        "name": "Bình Cuồng Nộ Cộng Hưởng",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 285.0,
        "glow": [1.0, 0.68, 0.24],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 285 giây) bùng nổ trường âm rực lửa khuếch đại sức công phá mãnh liệt!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_fortissimo_fury, {1: "bronze", 2: "obsidian", 3: "flame_core", 4: "oak_wood", 5: "gold"},
            emissive={3: EMI_STELLAR_AMBER}, spec_mats={1, 5}, yaw=18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE SPECTRAL & CONSERVATORY STRUCTURES (kind: "structure")
    #    Uses verified struct_ids: furnace, workbench, torch_brazier, wall_pillar
    # --------------------------------------------------------------------------
    {
        "id": "struct_spectral_prism_forge",
        "name": "Lò Quang Phổ Tinh Vân 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [0.80, 0.48, 1.0],
        "desc": "Chuột phải đặt lò luyện quang phổ mái vòm hội tụ gắn ống khói vàng và miệng lò lăng kính tím — Hoạt động như Lò Nung tinh luyện hợp kim sao.",
        "sculpt": _fn_sculpt(
            _sculpt_spectral_prism_forge, {1: "obsidian", 2: "gold", 3: "void_core", 4: "dark_steel"},
            emissive={3: EMI_NEBULA_VIOLET}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_celestial_acoustic_desk",
        "name": "Bàn Soạn Nhạc Thiên Văn 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải đặt bàn soạn nhạc gỗ gụ trải tổng phổ trắng, đàn hạc nhỏ bằng vàng và đèn vòm ánh sao lam — Hoạt động như Bàn Chế Tạo nhạc cụ và khí tài quang học.",
        "sculpt": _fn_sculpt(
            _sculpt_celestial_acoustic_desk, {1: "mahogany", 2: "gold", 3: "cyan_core", 4: "parchment", 5: "obsidian"},
            emissive={3: EMI_ASTRAL_CYAN}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_synthesizer_assembly_bench",
        "name": "Bàn Lắp Ráp Bộ Tổng Hợp 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải đặt bàn lắp ráp thép chàm tích hợp màn hình đo sóng, đôi ống tụ ánh sao và cần đo quang phổ — Hoạt động như Bàn Chế Tạo linh kiện cộng hưởng.",
        "sculpt": _fn_sculpt(
            _sculpt_synthesizer_assembly_bench, {1: "rogue_indigo", 2: "gold", 3: "gold_core", 4: "dark_steel"},
            emissive={3: EMI_SYMPHONY_GOLD}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_starlight_glass_kiln",
        "name": "Lò Nung Pha Lê Ánh Sao 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Chuột phải đặt lò vòm tổ ong gắn đôi ống hút nhiệt vàng rèn từ Mảnh Lăng Kính Tinh Vân Orpheus — Hoạt động như Lò Nung thổi pha lê quang học.",
        "sculpt": _fn_sculpt(
            _sculpt_starlight_glass_kiln, {1: "granite_slate", 2: "gold", 3: "flame_core", 4: "terracotta_brick"},
            emissive={3: EMI_STELLAR_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_symphony_astral_altar",
        "name": "Đài Giao Hưởng Thiên Cầu 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.98, 0.44, 0.84],
        "desc": "Chuột phải đặt đài bốn cột cẩm thạch phủ khăn chàm đội đôi sừng hạc vàng nâng tinh thể giao hưởng từ Hợp Âm Tinh Tú Orpheus — Hoạt động như Bàn Chế Tạo nhạc pháp cổ.",
        "sculpt": _fn_sculpt(
            _sculpt_symphony_astral_altar, {1: "paladin_ivory", 2: "rogue_indigo", 3: "magenta_core", 4: "gold"},
            emissive={3: EMI_SPECTRAL_MAGENTA}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_nebula_conservatory_lamp",
        "name": "Đèn Nhạc Viện Tinh Vân 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải đặt đài đèn nhạc viện bốn cột vàng mái vòm chóp nhọn thắp sáng viên sao vàng rực chiếu rọi cả thánh đường vũ trụ.",
        "sculpt": _fn_sculpt(
            _sculpt_nebula_conservatory_lamp, {1: "stone_grey", 2: "gold", 3: "gold_core", 4: "obsidian"},
            emissive={3: EMI_SYMPHONY_GOLD}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_harmonic_relay_spire",
        "name": "Tháp Tiếp Sóng Cộng Hưởng 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải đặt tháp tiếp sóng hắc diện bọc ba vòng cộng hưởng bạc và đôi đĩa thu phát đối xứng tỏa ánh sao lam định vị giữa tinh vân.",
        "sculpt": _fn_sculpt(
            _sculpt_harmonic_relay_spire, {1: "obsidian", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_ASTRAL_CYAN}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_constellation_archive_vault",
        "name": "Tủ Lưu Trữ Khúc Nhạc Sao 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Chuột phải dựng tủ kho hai cánh gỗ gụ mái vòm vàng gia cố bằng Bụi Giao Hưởng Thiên Cầu Orpheus khóa ấn tinh tú xanh lam vững chãi.",
        "sculpt": _fn_sculpt(
            _sculpt_constellation_archive_vault, {1: "mahogany", 2: "gold", 3: "potion_sapphire", 4: "rogue_indigo"},
            emissive={3: EMI_STARLIGHT_SAPPHIRE}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_resonance_battery_tower",
        "name": "Trụ Tích Năng Cộng Hưởng 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.32, 0.96, 0.62],
        "desc": "Chuột phải dựng trụ tụ điện hình trụ thép đen viền vàng hồng quấn ba vòng ngọc lục bảo tinh chế từ Sợi Quang Tơ Sao Orpheus cấp năng lượng cho căn cứ.",
        "sculpt": _fn_sculpt(
            _sculpt_resonance_battery_tower, {1: "dark_steel", 2: "rose_gold", 3: "emerald", 4: "obsidian"},
            emissive={3: EMI_COSMIC_EMERALD}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_star_alloy_tuning_anvil",
        "name": "Đe Chỉnh Âm Hợp Kim Sao 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải đặt đe rèn thép chàm hai sừng mặt vàng kèm dùi chỉnh âm đặt trên bệ gỗ gụ — Hoạt động như Bàn Chế Tạo giáp và nhạc khí hợp kim sao.",
        "sculpt": _fn_sculpt(
            _sculpt_star_alloy_tuning_anvil, {1: "rogue_indigo", 2: "gold", 3: "gold_core", 4: "mahogany"},
            emissive={3: EMI_SYMPHONY_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 2 BOSS ORPHEUS SUMMONS & 8 UNCRAFTABLE BOSS ORPHEUS RELICS
    #    #55..#56 = Craftable STRICTLY from pre-B10 + B10_SHARED_MATS (0 boss-drop lock!)
    #    #57..#64 = 8 Bespoke Boss Orpheus Loot Relics (exact loot IDs!)
    # --------------------------------------------------------------------------
    {
        "id": "summon_e13_celestial_baton",
        "name": "Đũa Chỉ Huy Thiên Cầu Triệu Hồi Orpheus",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e13_celestial_maestro_orpheus",
        "held_style": "raised",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải vung cao Đũa Chỉ Huy hắc diện bọc chuôi vàng hồng quấn đôi vòng quỹ đạo phát tia sao vàng chói lọi triệu hồi Nhạc Trưởng Thiên Cầu Orpheus!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_e13_celestial_baton, {1: "obsidian", 2: "gold", 3: "gold_core", 4: "rose_gold"},
            emissive={3: EMI_SYMPHONY_GOLD}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "summon_e13_astral_metronome",
        "name": "Máy Đánh Nhịp Tinh Vân Thức Tỉnh",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e13_celestial_maestro_orpheus",
        "held_style": "raised",
        "glow": [0.80, 0.48, 1.0],
        "desc": "Chuột phải gõ vang Máy Đánh Nhịp hình tháp gỗ gụ nẹp đồng thau đẩy con lắc sao tím dao động đánh thức Nhạc Trưởng Thiên Cầu Orpheus!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_e13_astral_metronome, {1: "mahogany", 2: "gold", 3: "void_core", 4: "silver"},
            emissive={3: EMI_NEBULA_VIOLET}, spec_mats={2, 4}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e13_orpheus_laurel_crown",
        "name": "Vương Miện Nguyệt Quế Nhạc Trưởng Orpheus",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chiến lợi phẩm Nhạc Trưởng Thiên Cầu Orpheus — Vòng nguyệt quế lá vàng xếp lớp ôm trọn viên tinh thể thái dương rực sáng biểu trưng cho bậc thầy giao hưởng vũ trụ.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e13_orpheus_laurel_crown, {1: "solar_gold", 2: "gold", 3: "gold_core", 4: "paladin_ivory"},
            emissive={3: EMI_SYMPHONY_GOLD}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e13_golden_astral_lyre",
        "name": "Đàn Hạc Tinh Tú Vàng Orpheus",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Thánh tích Nhạc Trưởng Thiên Cầu Orpheus — Cây đàn hạc cổ điển hai sừng uốn vàng rực trên hộp âm chàm căng năm dây ánh sao lam ngân vang bất tận.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e13_golden_astral_lyre, {1: "solar_gold", 2: "gold", 3: "cyan_core", 4: "rogue_indigo"},
            emissive={3: EMI_ASTRAL_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e13_nebula_gramophone_horn",
        "name": "Loa Kèn Đĩa Hát Tinh Vân",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.98, 0.44, 0.84],
        "desc": "Chiến lợi phẩm Nhạc Trưởng Thiên Cầu Orpheus — Chiếc máy hát đế gỗ gụ đặt đĩa hắc diện vươn loa kèn đồng cổ loe rộng ngân vang quả cầu sóng âm hồng tím.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e13_nebula_gramophone_horn, {1: "brass", 2: "obsidian", 3: "magenta_core", 4: "mahogany"},
            emissive={3: EMI_SPECTRAL_MAGENTA}, spec_mats={1}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e13_starlight_tuning_fork",
        "name": "Âm Thoa Ánh Sao Thiên Cầu",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.78, 1.0],
        "desc": "Thánh tích Nhạc Trưởng Thiên Cầu Orpheus — Âm thoa bạc khổng lồ dựng trên hộp cộng hưởng hắc diện phóng dải sóng dừng xanh lam chấn động không gian.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e13_starlight_tuning_fork, {1: "silver", 2: "gold", 3: "potion_sapphire", 4: "obsidian"},
            emissive={3: EMI_STARLIGHT_SAPPHIRE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e13_celestial_orrery_stand",
        "name": "Mô Hình Thiên Cầu Quỹ Đạo Orpheus",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.68, 0.24],
        "desc": "Chiến lợi phẩm Nhạc Trưởng Thiên Cầu Orpheus — Cỗ máy thiên cầu bánh răng đồng quay ba cánh tay hành tinh quanh mặt trời hổ phách rực lửa theo nhịp giao hưởng.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e13_celestial_orrery_stand, {1: "brass", 2: "silver", 3: "flame_core", 4: "chrono_navy"},
            emissive={3: EMI_STELLAR_AMBER}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e13_symphony_score_lectern",
        "name": "Giá Nhạc Giao Hưởng Thiên Cầu",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.80, 0.48, 1.0],
        "desc": "Thánh tích Nhạc Trưởng Thiên Cầu Orpheus — Giá nhạc ba chân vàng óng nâng bản tổng phổ giấy da mở rộng tỏa ánh khóa nhạc tinh vân tím rực phía trên.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e13_symphony_score_lectern, {1: "gold", 2: "rose_gold", 3: "void_core", 4: "parchment"},
            emissive={3: EMI_NEBULA_VIOLET}, spec_mats={1, 2}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e13_prism_bell_chime",
        "name": "Chuông Chùm Lăng Kính Vũ Trụ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.96, 0.62],
        "desc": "Chiến lợi phẩm Nhạc Trưởng Thiên Cầu Orpheus — Thanh treo bạc hình trăng khuyết rủ năm ống chuông lăng kính ngọc lục bảo và vàng ngân lên âm sắc tinh tú.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e13_prism_bell_chime, {1: "silver", 2: "gold", 3: "emerald", 4: "obsidian"},
            emissive={3: EMI_COSMIC_EMERALD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e13_maestro_constellation_mask",
        "name": "Mặt Nạ Chòm Sao Nhạc Trưởng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.84],
        "desc": "Thánh tích Nhạc Trưởng Thiên Cầu Orpheus — Mặt nạ vũ hội xanh chàm chạm đường chỉ vàng vươn chùm tia mặt trời lệch cánh cùng đôi mắt chòm sao hồng tím huyền bí.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e13_maestro_constellation_mask, {1: "rogue_indigo", 2: "gold", 3: "magenta_core", 4: "silver"},
            emissive={3: EMI_SPECTRAL_MAGENTA}, yaw=18.0, pitch=14.0,
        ),
    },
]


# ==============================================================================
# 52 UNIQUE ACYCLIC CRAFTING RECIPES
# - All 8 B10_SHARED_MATS craft strictly from 3 purely base-reachable non-boss-locked pre-B10 items!
# - Both Boss Orpheus Summons craft strictly from pre-B10 + B10_SHARED_MATS (0 boss-drop lock!)
# - All 28 mat_* items (incl. 4 raw Orpheus drops) are consumed in >=1 recipe (mat_dead_ends == 0)!
# - All 52 (station, frozenset(ing.keys())) signatures are 100% unique & 0 collision vs gamedata_compiled.json!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 10 Materials (01..08) ---
    # Strictly rooted in 3 purely base-reachable non-boss-locked pre-Batch-10 gamedata_compiled.json items!
    {
        "result": "mat_nebula_star_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_aether": 2, "mat_tesla_ingot": 1, "item_ore_crimson": 2},
    },
    {
        "result": "mat_astral_lyre_string",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aurora_fiber": 2, "item_bar_copper": 2, "item_crystal_aether": 1},
    },
    {
        "result": "mat_cosmic_prism_crystal",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_boreal_prism_core": 1, "item_crystal_aether": 2, "item_lens": 1},
    },
    {
        "result": "mat_harmonic_tuning_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_copper_coil": 2, "mat_clockwork_spring": 1, "item_bar_aether": 1},
    },
    {
        "result": "mat_celestial_sheet_parchment",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_solder_bar": 1, "item_crystal_aether": 1},
    },
    {
        "result": "mat_stardust_resonator_core",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_aether_capacitor": 1, "mat_dynamo_magnet": 1, "item_crystal_aether": 2},
    },
    {
        "result": "mat_nebula_velvet_ribbon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aurora_fiber": 2, "item_gel": 3, "item_lens": 1},
    },
    {
        "result": "mat_spectral_quartz_diode",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_vacuum_diode": 1, "mat_prism_lens": 1, "item_bar_copper": 2},
    },

    # --- Tier 2a: 10 Primary Crafted Advanced Astral Optics & Acoustic Materials (09..18) ---
    {
        "result": "mat_diffraction_grating_disc",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_nebula_star_ingot": 1, "mat_cosmic_prism_crystal": 1, "mat_brass_gear": 1},
    },
    {
        "result": "mat_celestial_metronome_pendulum",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_harmonic_tuning_coil": 1, "mat_nebula_star_ingot": 1, "mat_clockwork_spring": 1},
    },
    {
        "result": "mat_nebula_spectro_lens",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_cosmic_prism_crystal": 1, "mat_spectral_quartz_diode": 1, "mat_boreal_lens": 1},
    },
    {
        "result": "mat_acoustic_brass_reed",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_astral_lyre_string": 2, "mat_brass_ingot": 1, "item_wood": 3},
    },
    {
        "result": "mat_photon_waveguide_tube",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_cosmic_prism_crystal": 1, "mat_nebula_star_ingot": 1, "mat_copper_piping": 1},
    },
    {
        "result": "mat_astral_capacitor_bank",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_harmonic_tuning_coil": 1, "mat_spectral_quartz_diode": 1, "mat_aether_capacitor": 1},
    },
    {
        "result": "mat_symphony_peg_bridge",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_astral_lyre_string": 1, "mat_celestial_sheet_parchment": 1, "item_wood": 3},
    },
    {
        "result": "mat_starlight_synthesizer_chip",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_spectral_quartz_diode": 2, "mat_stardust_resonator_core": 1, "mat_solder_bar": 1},
    },
    {
        "result": "mat_harmonic_baffle_plate",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_nebula_velvet_ribbon": 2, "mat_celestial_sheet_parchment": 1, "mat_nebula_star_ingot": 1},
    },
    {
        "result": "mat_nebula_distillation_coil",
        "count": 3,
        "station": "station_workbench",
        "ing": {"mat_spectral_quartz_diode": 1, "mat_cosmic_prism_crystal": 1, "item_gel": 3},
    },

    # --- Tier 2b: 6 Secondary Crafted Advanced Materials & Blueprints (19..24) ---
    {
        "result": "mat_constellation_aperture_iris",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_diffraction_grating_disc": 1, "mat_nebula_spectro_lens": 1, "mat_nebula_star_ingot": 1},
    },
    {
        "result": "mat_celestial_gyro_gimbal",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_celestial_metronome_pendulum": 1, "mat_stardust_resonator_core": 1, "mat_flywheel_disc": 1},
    },
    {
        "result": "mat_spectral_fiber_spool",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_photon_waveguide_tube": 1, "mat_astral_lyre_string": 1, "mat_nebula_velvet_ribbon": 1},
    },
    {
        "result": "mat_blueprint_prism_forge",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_celestial_sheet_parchment": 2, "mat_diffraction_grating_disc": 1, "mat_photon_waveguide_tube": 1},
    },
    {
        "result": "mat_blueprint_symphony_console",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_nebula_velvet_ribbon": 2, "mat_acoustic_brass_reed": 1, "mat_symphony_peg_bridge": 1},
    },
    {
        "result": "mat_blueprint_astral_observatory",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_celestial_sheet_parchment": 2, "mat_constellation_aperture_iris": 1, "mat_celestial_gyro_gimbal": 1},
    },

    # --- Tier 3: 16 Consumables, Spectral Stimpacks & Celestial Elixirs (25..40) ---
    {
        "result": "cons_nebula_vital_decanter",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_nebula_distillation_coil": 1, "mat_astral_lyre_string": 1, "item_gel": 3},
    },
    {
        "result": "cons_symphony_vital_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_nebula_vital_decanter": 1, "mat_diffraction_grating_disc": 1, "mat_harmonic_tuning_coil": 1},
    },
    {
        "result": "cons_astral_mana_flagon",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_nebula_distillation_coil": 1, "mat_stardust_resonator_core": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_prism_mana_vial",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_astral_mana_flagon": 1, "mat_constellation_aperture_iris": 1, "mat_cosmic_prism_crystal": 1},
    },
    {
        "result": "cons_dual_harmonic_twinflask",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_nebula_vital_decanter": 1, "mat_symphony_peg_bridge": 1, "mat_stardust_resonator_core": 1},
    },
    {
        "result": "cons_dual_nebula_carafe_set",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_nebula_distillation_coil": 2, "mat_nebula_velvet_ribbon": 1, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_spectral_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_astral_capacitor_bank": 1, "mat_starlight_synthesizer_chip": 1, "mat_spectral_quartz_diode": 1},
    },
    {
        "result": "cons_elixir_orpheus_crescendo",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_harmonic_star_filament": 2, "mat_astral_lyre_string": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_prism_bastion",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_harmonic_baffle_plate": 1, "mat_nebula_star_ingot": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_constellation_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_orpheus_astral_chord": 2, "mat_photon_waveguide_tube": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_allegro_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_celestial_symphony_dust": 2, "mat_celestial_metronome_pendulum": 1, "mat_harmonic_tuning_coil": 1},
    },
    {
        "result": "cons_elixir_nebula_aether",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_nebula_prism_shard": 2, "mat_nebula_distillation_coil": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_harmonic_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_nebula_spectro_lens": 1, "mat_cosmic_prism_crystal": 1, "item_lens": 1},
    },
    {
        "result": "cons_elixir_astral_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_celestial_gyro_gimbal": 1, "mat_nebula_star_ingot": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_quasar_frost_shield",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_spectral_fiber_spool": 1, "mat_nebula_velvet_ribbon": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_fortissimo_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_acoustic_brass_reed": 1, "mat_harmonic_tuning_coil": 1, "item_ore_copper": 3},
    },

    # --- Tier 4: 10 Placeable Spectral & Conservatory Structures (41..50) ---
    {
        "result": "struct_spectral_prism_forge",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_photon_waveguide_tube": 1, "mat_nebula_star_ingot": 2, "mat_blueprint_prism_forge": 1},
    },
    {
        "result": "struct_celestial_acoustic_desk",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_symphony_peg_bridge": 1, "mat_celestial_sheet_parchment": 2, "mat_blueprint_symphony_console": 1},
    },
    {
        "result": "struct_synthesizer_assembly_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_starlight_synthesizer_chip": 2, "mat_spectral_fiber_spool": 1, "mat_blueprint_symphony_console": 1},
    },
    {
        "result": "struct_starlight_glass_kiln",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_nebula_prism_shard": 2, "mat_cosmic_prism_crystal": 2, "mat_blueprint_prism_forge": 1},
    },
    {
        "result": "struct_symphony_astral_altar",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_harmonic_baffle_plate": 2, "mat_orpheus_astral_chord": 2, "mat_blueprint_astral_observatory": 1},
    },
    {
        "result": "struct_nebula_conservatory_lamp",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_nebula_spectro_lens": 1, "mat_constellation_aperture_iris": 1, "mat_blueprint_astral_observatory": 1},
    },
    {
        "result": "struct_harmonic_relay_spire",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_astral_capacitor_bank": 1, "mat_spectral_fiber_spool": 1, "mat_starlight_synthesizer_chip": 1},
    },
    {
        "result": "struct_constellation_archive_vault",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_celestial_symphony_dust": 2, "mat_harmonic_baffle_plate": 2, "mat_celestial_sheet_parchment": 2},
    },
    {
        "result": "struct_resonance_battery_tower",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_harmonic_star_filament": 2, "mat_astral_capacitor_bank": 2},
    },
    {
        "result": "struct_star_alloy_tuning_anvil",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_nebula_star_ingot": 2, "mat_acoustic_brass_reed": 1, "mat_blueprint_symphony_console": 1},
    },

    # --- Tier 5: 2 Boss Orpheus Summon Items (51..52, strictly pre-B10 + B10_SHARED_MATS, ZERO boss-drop lock!) ---
    {
        "result": "summon_e13_celestial_baton",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_nebula_star_ingot": 2,
            "mat_astral_lyre_string": 2,
            "mat_harmonic_tuning_coil": 1,
            "mat_stardust_resonator_core": 1,
        },
    },
    {
        "result": "summon_e13_astral_metronome",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_cosmic_prism_crystal": 2,
            "mat_celestial_sheet_parchment": 2,
            "mat_nebula_velvet_ribbon": 1,
            "mat_spectral_quartz_diode": 2,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 10 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
