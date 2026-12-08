"""Batch 12 Part C: Kỹ Sư Thánh Đường Quang Khiên & Thánh Kỵ Sĩ —
Materials, Radiant Cathedral & Aegis-Shield Tech Components, Consumables, Structures & Luxion Boss Relics.

EXACTLY 64 unique bespoke Pixel-PBR 2D3D items + 52 unique acyclic crafting recipes:
  - 28 Radiant Cathedral & Aegis-Shield Materials, Components & Blueprints:
      * 8 required shared Batch 12 materials (B12_SHARED_MATS — crafted strictly from 3 base-reachable pre-Batch-12 items!)
      * 4 raw Boss-Drop materials from Đại Thẩm Phán Ánh Sáng Luxion (exact loot IDs, wired into non-blocking recipes!)
      * 16 crafted advanced Radiant Cathedral & Aegis-Shield tech materials (incl. 3 distinct blueprints, 0 dead-ends!)
  - 16 Consumables, Aegis-Stimpacks & Sanctuary Elixirs (ALL 16 craftable, ZERO stemmed chalices!):
      * 2 Vitality vessels (+280, +350 Máu), 2 Mana vessels (+265, +330 Mana)
      * 2 Dual Vitality+Mana vessels (BOTH crimson + cyan glowing simultaneously in emissive!)
      * 10 Combat Stimpacks & Elixirs with 100% player_2d3d.gd runtime buff parity (buff_duration 305..360s)
  - 10 Placeable Radiant Cathedral & Aegis-Shield Structures (ALL 10 craftable, verified struct_ids)
  - 10 Boss Luxion Summons & Relics:
      * 2 Boss Luxion Summons (crafted strictly from pre-Batch-12 + B12_SHARED_MATS, ZERO boss-drop lock!)
      * 8 Uncraftable Bespoke Boss Luxion Relics (exact loot IDs, rich 360-deg multi-point focal EMI >= 20!)
"""
from __future__ import annotations

import math
from typing import Any

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NEMES_STRIPES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

# Material slot constants
M1, M2, M3, M4, M5 = 1, 2, 3, 4, 5

# Selective HDR Emissive core color pairs: (bright_peak_rgb, mid_glow_rgb)
# Strictly hue-harmonized with paired albedo core palettes and item glow RGB!
EMI_SOLAR_GOLD = ((255, 250, 192), (252, 204, 48))
EMI_RADIANT_AMBER = ((255, 228, 152), (252, 146, 36))
EMI_AEGIS_CYAN = ((192, 254, 255), (48, 226, 255))
EMI_CELESTINE_TEAL = ((188, 255, 248), (42, 232, 218))
EMI_SANCTUM_SAPPHIRE = ((188, 226, 255), (66, 152, 255))
EMI_SERAPH_EMERALD = ((194, 255, 218), (52, 238, 146))
EMI_OVERDRIVE_LIME = ((218, 255, 172), (116, 246, 62))
EMI_VITAL_CRIMSON = ((255, 154, 168), (240, 40, 70))
EMI_ROSE_PRISM = ((255, 190, 242), (244, 76, 200))
EMI_INQUISITOR_VIOLET = ((238, 194, 255), (178, 88, 254))


# ==============================================================================
# A. 28 BESPOKE 3D PIXEL-PBR MATERIAL SCULPTORS (RADIANT CATHEDRAL & AEGIS TECH)
# ==============================================================================

def _sculpt_sanctified_ivory_ingot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #1: Trapezoidal sanctified ivory-silver & gold bullion bar clasped in brass templar straps with radiant gold crest."""
    rm = rot_y(-18.0) @ rot_x(10.0)
    # Tapered paladin-ivory & silver alloy ingot (M1 paladin_ivory, M4 silver — ZERO emissive on ivory!)
    sc.add_beveled_ingot((0.0, 9.4, 0.0), 20.8, 11.4, 8.6, 1.8, M1, M4, part_id=1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Twin gilded gold templar reinforcement collars with corner dome studs
    for sx in (-6.4, 6.4):
        p = rm @ (sx, 0.2, 0.0)
        sc.add_beveled_box((float(p[0]), 9.4 + float(p[1]), float(p[2])), (2.8, 9.4, 11.6), 0.55, M2, 2, rot_mat=rm)
        for sz in (-3.6, 3.6):
            rv = rm @ (sx, 5.0, sz)
            sc.sculpt_ellipsoid((float(rv[0]), 9.4 + float(rv[1]), float(rv[2])), (1.2, 1.0, 1.2), M2, 3)
    # Protruding faceted solar-gold cathedral sun-seal gem & twin glowing end-plugs (360-deg visible!)
    top_c = rm @ (0.0, 5.0, 0.0)
    sc.add_ring_torus((float(top_c[0]), 9.8 + float(top_c[1]), float(top_c[2])), 4.5, 0.95, M2, 4, rot_mat=rm @ rot_x(90.0), n_seg=8, n_sides=6)
    sc.add_faceted_gem((float(top_c[0]), 11.6 + float(top_c[1]), float(top_c[2])), (4.4, 3.6, 3.8), M3, 5, rot_mat=rm, n_sides=8)
    for sx in (-9.8, 9.8):
        ep = rm @ (sx, 0.0, 0.0)
        sc.add_faceted_gem((float(ep[0]), 9.4 + float(ep[1]), float(ep[2])), (1.8, 2.4, 2.6), M3, 6, rot_mat=rm, n_sides=6)
    for sz in (-5.4, 5.4):
        sp = rm @ (0.0, 0.2, sz)
        sc.add_faceted_gem((float(sp[0]), 9.4 + float(sp[1]), float(sp[2])), (2.6, 2.0, 1.6), M3, 7, rot_mat=rm, n_sides=6)


def _sculpt_cathedral_prism_pane(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #2: Pointed gothic cathedral lancet stained-glass prism window locked in gilded bronze mullions with blazing cyan trefoil."""
    rm = rot_y(-16.0)
    # Wide stepped gilded bronze gothic window sill base
    sc.add_beveled_box((0.0, 3.6, 0.0), (15.6, 3.0, 5.4), 0.75, M2, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Left & right pointed gothic lancet arch frame sweeping up to sharp cathedral apex!
    for sx in (-1.0, 1.0):
        arch = [
            (sx * 6.8, 4.6, 0.0),
            (sx * 7.2, 11.4, 0.0),
            (sx * 5.8, 17.4, 0.0),
            (sx * 2.4, 21.6, 0.0),
            (0.0, 23.6, 0.0),
        ]
        pts = [tuple(float(v) for v in (rm @ (ax, ay - 12.6, az))) for (ax, ay, az) in arch]
        pts_w = [(px, 12.6 + py, pz) for (px, py, pz) in pts]
        sc.add_spline_tube(pts_w, [1.75, 1.65, 1.55, 1.45, 1.3], [1.65, 1.55, 1.45, 1.35, 1.2], M2, 2, n_rings=16, n_sides=8)
    # Frosted pale glass inner lancet pane (M4 glass_ice) framed by silver cross mullion
    sc.add_beveled_box((0.0, 11.4, 0.0), (11.2, 13.4, 2.6), 1.1, M4, 3, rot_mat=rm, top_scale=0.38, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 22.0, 0.0), 0.95, 0.85, M1, 4)
    p_l, p_r = rm @ (-6.0, 0.0, 0.0), rm @ (6.0, 0.0, 0.0)
    sc.sculpt_capsule((float(p_l[0]), 11.8 + float(p_l[1]), float(p_l[2])), (float(p_r[0]), 11.8 + float(p_r[1]), float(p_r[2])), 0.95, 0.95, M1, 5)
    # Blazing celestine-cyan stained-glass rose-prism diamond piercing front, back & lancet crown!
    sc.add_faceted_gem((0.0, 12.0, 0.0), (4.6, 5.4, 4.4), M3, 6, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((0.0, 18.8, 0.0), (2.6, 3.0, 3.2), M3, 7, rot_mat=rm, n_sides=6)
    sc.add_faceted_gem((0.0, 24.4, 0.0), (1.9, 2.2, 1.9), M3, 8, rot_mat=rm, n_sides=6)


def _sculpt_seraph_halo_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #3: Tilted winged copper-and-gold seraphic induction halo stator mounted on bronze cradle with glowing solar-amber coil."""
    rm = rot_y(18.0) @ rot_x(12.0)
    # Heavy sculpted bronze mounting pedestal
    sc.add_beveled_box((0.0, 3.4, 0.0), (14.4, 3.0, 9.2), 0.75, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Outer ribbed copper-gold stator halo ring
    sc.add_ring_torus((0.0, 13.4, 0.0), 8.2, 1.55, M4, 2, rot_mat=rm, n_seg=22, n_sides=8)
    # Twin proud blazing radiant-amber induction plasma rings wrapping front & rear rims (360-deg visible!)
    for sz in (-1.4, 1.4):
        off = rm @ (0.0, 0.0, sz)
        sc.add_ring_torus((float(off[0]), 13.4 + float(off[1]), float(off[2])), 7.0, 1.15, M3, 3, rot_mat=rm, n_seg=20, n_sides=6)
    # Sweeping sculpted gilded seraph-wing collector fins flaring left & right (+X/-X)
    for sx in (-1.0, 1.0):
        wing = [
            (sx * 7.8, 12.0, 0.0),
            (sx * 10.6, 15.6, 0.0),
            (sx * 11.2, 20.6, 0.0),
            (sx * 7.4, 21.8, 0.0),
        ]
        sc.add_spline_tube(wing, [1.8, 1.65, 1.3, 0.95], [1.4, 1.25, 1.0, 0.8], M2, 4, n_rings=12, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
        sc.add_faceted_gem((sx * 10.0, 14.0, 0.0), (1.9, 2.2, 2.2), M3, 5, n_sides=6)
    # Central gilded cross-spokes & dual glowing commutator axle crystals!
    for sa in (0.0, math.pi * 0.5):
        a0 = rm @ (math.cos(sa) * -7.2, math.sin(sa) * -7.2, 0.0)
        a1 = rm @ (math.cos(sa) * 7.2, math.sin(sa) * 7.2, 0.0)
        sc.sculpt_capsule((float(a0[0]), 13.4 + float(a0[1]), float(a0[2])), (float(a1[0]), 13.4 + float(a1[1]), float(a1[2])), 1.15, 1.15, M2, 6)
    sc.add_faceted_gem((0.0, 13.4, 3.8), (2.9, 2.9, 2.4), M3, 7, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((0.0, 13.4, -3.8), (2.9, 2.9, 2.4), M3, 8, rot_mat=rm, n_sides=8)


def _sculpt_templar_gold_rivets(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #4: Diagonal gilded steel plate strip studded with 3 hexagonal templar gold dome rivets & solar-gold center lock gem."""
    rm = rot_z(-28.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    # Heavy chamfered diagonal silver-steel templar fastener strap bar
    sc.add_beveled_box(_xf((0.0, 0.0, 0.0)), (7.2, 19.6, 3.6), 0.85, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # 3 proud oversized hexagonal golden rivet bolt-heads aligned along the bar!
    for ri, sy in enumerate((-6.4, 0.0, 6.4)):
        sc.sculpt_capsule(_xf((0.0, sy, -3.4)), _xf((0.0, sy, 3.4)), 2.35, 2.35, M2, 2 + ri, flat_caps=True)
        sc.add_ring_torus(_xf((0.0, sy, 2.4)), 2.7, 0.85, M4, 5 + ri, rot_mat=rm, n_seg=6, n_sides=6)
    # Two loose standalone stepped golden bolt-rivets angled on the lower-right side
    for bi, (rx, ry) in enumerate(((7.6, 5.8), (9.6, 11.2))):
        sc.sculpt_capsule((rx, ry - 2.4, 0.0), (rx, ry + 1.8, 0.0), 1.4, 1.4, M4, 8 + bi, flat_caps=True)
        sc.add_beveled_box((rx, ry + 2.5, 0.0), (4.2, 2.2, 4.2), 0.55, M2, 10 + bi)
    # Blazing solar-gold runic center rivet lock crystal front, back & sides (360-deg visible!)
    sc.add_faceted_gem(_xf((0.0, 0.0, 3.8)), (3.2, 3.2, 2.6), M3, 12, rot_mat=rm, n_sides=6)
    sc.add_faceted_gem(_xf((0.0, 0.0, -3.8)), (2.8, 2.8, 2.4), M3, 13, rot_mat=rm, n_sides=6)
    sc.add_ring_torus(_xf((0.0, 0.0, 0.0)), 4.6, 0.9, M3, 14, rot_mat=rm @ rot_x(72.0), n_seg=16, n_sides=6)


def _sculpt_aegis_field_capacitor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #5: Wide stepped silver-and-ivory shield capacitor casket (ZERO emi on ivory!) with ribbed copper horns & twin cyan domes."""
    # Wide stepped gilded bronze base & ivory-marble armored capacitor casket body (M4 paladin_ivory — ZERO emissive!)
    sc.add_beveled_box((0.0, 3.8, 0.0), (17.4, 3.2, 11.4), 0.85, M2, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 9.8, 0.0), (14.8, 9.0, 10.2), 1.35, M4, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 15.0, 0.0), (15.6, 2.4, 10.8), 0.65, M1, 3)
    # Horizontal ribbed bronze-gold high-voltage discharge terminals projecting far left & right (+X/-X)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.8, 9.8, 0.0), (sx * 11.4, 9.8, 0.0), 2.2, 1.8, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx * 9.6, 9.8, 0.0), 2.8, 0.78, M1, 5, rot_mat=rot_y(90.0), n_seg=12, n_sides=6)
        sc.add_faceted_gem((sx * 12.0, 9.8, 0.0), (1.9, 2.2, 2.2), M3, 6, n_sides=6)
    # Twin side-by-side blazing aegis-cyan photonic field domes crowning the silver lid!
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 15.8, 0.0), (sx, 18.0, 0.0), 2.8, 2.6, M2, 7, flat_caps=True)
        sc.add_faceted_gem((sx, 20.4, 0.0), (3.2, 3.6, 3.2), M3, 8, n_sides=8)
    # Central front & rear glowing aegis-cyan charge indicator window
    sc.add_faceted_gem((0.0, 9.8, 5.4), (3.2, 2.8, 1.9), M3, 9, n_sides=6)
    sc.add_faceted_gem((0.0, 9.8, -5.4), (3.0, 2.6, 1.9), M3, 10, n_sides=6)


def _sculpt_sacred_silk_banner(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #6: Draped royal crimson-velvet cathedral banner on gold finial pole (STRICTLY ZERO emi on silk!) with glowing sunburst brooch."""
    # Top forged gilded-gold banner crossbar pole with cathedral cross finials
    sc.sculpt_capsule((-9.8, 21.6, 0.0), (9.8, 21.6, 0.0), 1.35, 1.35, M2, 1, flat_caps=True)
    for sx in (-10.0, 10.0):
        sc.sculpt_ellipsoid((sx, 21.6, 0.0), (2.1, 2.1, 2.1), M2, 2)
    # Tapered royal crimson-velvet & navy silk heraldic banner (M1 royal_velvet, M4 chrono_navy — STRICTLY ZERO emissive!)
    sc.add_beveled_box((0.0, 14.0, 0.0), (14.4, 13.8, 3.2), 0.9, M1, 3, top_scale=1.12, relief=RELIEF_BROCADE)
    # Twin swallowtail heraldic silk pennants sweeping down-left and down-right
    for sx, y_end, mid, pid in ((-1.0, 3.4, M1, 4), (1.0, 5.0, M4, 5)):
        tail = [(sx * 4.4, 9.6, 0.2), (sx * 6.0, 6.2, 0.6), (sx * 3.8, y_end, 0.0)]
        sc.add_spline_tube(tail, [3.0, 2.5, 1.6], [1.4, 1.2, 0.9], mid, pid, relief=RELIEF_BROCADE, n_rings=12, n_sides=8)
    # Ornate golden sash belt & large 3D solar-gold cathedral sun-seal clasp (front, back & sides -> EMI on clasp ONLY!)
    sc.add_ring_torus((0.0, 14.0, 0.0), 7.6, 1.05, M2, 6, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 2.6), 4.2, 1.05, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 14.0, 3.2), (3.8, 4.2, 3.0), M3, 8, n_sides=8)
    sc.add_faceted_gem((0.0, 14.0, -2.8), (3.2, 3.6, 2.6), M3, 9, n_sides=8)
    for sx in (-7.8, 7.8):
        sc.add_faceted_gem((sx, 14.0, 0.0), (2.2, 2.8, 2.2), M3, 10, n_sides=6)


def _sculpt_radiant_marble_slab(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #7: Cleaved upright ivory-marble cathedral stele (STRICTLY ZERO emi on marble!) bound in bronze bands & sunlit crystal vein."""
    rm = rot_z(-8.0) @ rot_y(14.0)
    # Bold faceted upright cleaved ivory-marble monolith slab (M1 paladin_ivory, M4 stone_grey — ZERO emissive!)
    sc.add_beveled_box((0.0, 12.6, 0.0), (14.4, 19.6, 6.2), 1.5, M1, 1, rot_mat=rm, top_scale=0.72, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 4.2, 0.0), (16.2, 3.6, 7.4), 0.9, M4, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Twin gilded bronze architectural reinforcement C-bands biting upper & lower shoulders
    for sy in (7.4, 17.6):
        p = rm @ (0.0, sy - 12.6, 0.0)
        sc.add_beveled_box((float(p[0]), 12.6 + float(p[1]), float(p[2])), (14.8, 2.4, 7.2), 0.5, M2, 3, rot_mat=rm)
    # Incandescent radiant-amber sun-crystal conduit inlaid cleanly through front, apex & back (ZERO emi on marble!)
    vein = [(-2.4, 5.4, 3.4), (1.4, 10.6, 3.8), (-1.4, 15.8, 3.8), (1.0, 22.8, 1.6)]
    sc.add_spline_tube(vein, [1.25, 1.55, 1.55, 1.25], [1.1, 1.35, 1.35, 1.1], M3, 4, n_rings=16, n_sides=6)
    sc.add_crystal_prism((0.8, 20.6, 0.0), (0.12, 0.99, 0.0), 4.8, 2.6, M3, 5, n_sides=6, tip_frac=0.45)
    sc.add_faceted_gem((0.0, 12.8, -3.4), (2.8, 4.4, 1.9), M3, 6, rot_mat=rm, n_sides=6)


def _sculpt_solar_cathedral_lens(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #8: Circular multi-ringed gilded Fresnel cathedral dome optic with 8 radial sunburst studs, top bail & golden bullseye."""
    rm = rot_y(-16.0)
    # Top gilded suspension ring loop
    sc.add_ring_torus((0.0, 22.6, 0.0), 2.8, 0.9, M2, 1, rot_mat=rm, n_seg=14, n_sides=6)
    # Chunky circular gilded brass & dark-steel condenser housing with 8 radial solar bezel rivets
    sc.add_ring_torus((0.0, 12.2, 0.0), 8.2, 1.95, M1, 2, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.2, 0.0), 6.2, 1.05, M4, 3, rot_mat=rm, n_seg=20, n_sides=6)
    for ti in range(8):
        ta = ti * math.tau / 8.0
        v = rm @ (math.cos(ta) * 10.0, math.sin(ta) * 10.0, 0.0)
        sc.sculpt_ellipsoid((float(v[0]), 12.2 + float(v[1]), float(v[2])), (1.55, 1.55, 1.55), M2, 4 + ti)
    # Bulging stepped concentric solar-gold Fresnel bullseye optic protruding cleanly front & back!
    sc.sculpt_ellipsoid((0.0, 12.2, 0.0), (5.4, 5.4, 4.8), M3, 12, local_rot=rm, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 12.2, 3.0), 3.4, 0.72, M2, 13, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.2, 4.4), (2.5, 2.5, 2.0), M3, 14, rot_mat=rm, n_sides=8)


def _sculpt_luxion_radiant_crystal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Drop #1: Dramatic 4-spire blazing solar-gold judgment crystal crown erupting from ivory-marble & bronze claw plinth."""
    # Stepped carved ivory-marble base plinth (M4 paladin_ivory — ZERO emissive!) + golden collar
    sc.add_beveled_box((0.0, 4.6, 0.0), (15.6, 5.2, 11.8), 1.25, M4, 1, top_scale=0.82, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 7.0, 0.0), 6.8, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-4.6, 4.6):
        sc.sculpt_capsule((sx, 5.2, 4.4), (sx * 0.72, 10.6, 3.4), 1.35, 0.85, M1, 3)
    # 4 tall dramatic radiating solar-gold crystal spires fanning like a radiant cathedral burst!
    sc.add_crystal_prism((0.0, 6.6, 0.0), (0.04, 0.99, 0.02), 18.8, 3.8, M3, 4, n_sides=6, tip_frac=0.36)
    sc.add_crystal_prism((-4.8, 6.2, 0.6), (-0.42, 0.90, 0.08), 14.6, 2.9, M3, 5, n_sides=5, tip_frac=0.40)
    sc.add_crystal_prism((4.8, 6.2, -0.4), (0.44, 0.89, -0.06), 13.8, 2.8, M3, 6, n_sides=5, tip_frac=0.40)
    sc.add_crystal_prism((0.2, 6.4, -3.4), (0.0, 0.86, -0.50), 12.4, 2.5, M2, 7, n_sides=6, tip_frac=0.38)
    # Gilded halo ring locking central spire
    sc.add_ring_torus((0.2, 11.4, 0.0), 4.6, 0.88, M2, 8, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)


def _sculpt_seraph_gilded_feather(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Drop #2: Curved ivory-white seraph plume (STRICTLY ZERO emi on feather vane!) with glowing golden rune-clasp & gems."""
    # Curved diagonal gilded quill rachis running from lower-left (-6.6, 3.2) to upper-right (+7.6, 24.4)
    quill = [(-6.6, 3.0, 0.0), (-2.6, 8.8, 0.0), (1.8, 15.0, 0.2), (5.6, 20.6, 0.0), (8.2, 24.4, -0.4)]
    sc.add_spline_tube(quill, [1.3, 1.5, 1.3, 1.05, 0.72], [1.2, 1.4, 1.2, 0.95, 0.65], M2, 1, n_rings=18, n_sides=8)
    # Sculpted layered ivory-white feather vane lobes (M1 paladin_ivory, M4 chiikawa_white — STRICTLY ZERO emissive!)
    vane_specs = [
        ((-0.8, 12.2, 0.0), (4.8, 3.6, 1.7), -34.0, M1, 2),
        ((1.8, 15.8, 0.1), (5.4, 3.8, 1.7), -32.0, M4, 3),
        ((4.2, 19.2, 0.1), (4.8, 3.4, 1.5), -30.0, M1, 4),
        ((6.4, 22.0, -0.1), (3.8, 2.7, 1.3), -28.0, M4, 5),
        ((0.4, 11.0, 0.2), (3.8, 2.6, 1.5), -36.0, M4, 6),
    ]
    for pos, rad, rz_deg, mid, pid in vane_specs:
        sc.sculpt_ellipsoid(pos, rad, mid, pid, local_rot=rot_z(rz_deg), relief=RELIEF_FEATHER_BARBS)
    # Gilded chevron feather-tip inlay trim (non-emissive M2 gold)
    sc.sculpt_capsule((6.2, 21.8, 0.8), (8.8, 24.8, 0.2), 1.05, 0.55, M2, 7)
    # Ornate golden rune-clasp collar embracing the lower quill shaft + multi-angle radiant-amber focal gems (EMI ONLY on clasp/gems!)
    rm_c = rot_z(-34.0)
    sc.add_ring_torus((-3.2, 7.6, 0.0), 3.6, 1.25, M2, 8, rot_mat=rm_c @ rot_x(90.0), n_seg=16, n_sides=8)
    sc.add_ring_torus((-3.2, 7.6, 0.0), 4.0, 0.9, M3, 9, rot_mat=rm_c @ rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((-3.2, 7.6, 3.0), (2.9, 3.2, 2.4), M3, 10, rot_mat=rm_c, n_sides=8)
    sc.add_faceted_gem((-3.2, 7.6, -3.0), (2.7, 3.0, 2.2), M3, 11, rot_mat=rm_c, n_sides=8)
    sc.add_faceted_gem((-7.0, 2.8, 0.0), (2.2, 2.4, 2.2), M3, 12, n_sides=6)


def _sculpt_inquisitor_halo_shard(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Drop #3: Jagged golden crescent arc fractured from Luxion's halo with 5 sun-tines & blazing celestine-cyan plasma edge."""
    # Bold sweeping golden halo arc spanning ~215 degrees in XY plane (wholly distinct curved crescent silhouette!)
    arc_pts = []
    for k in range(19):
        t = k / 18.0
        ang = math.radians(-35.0 + t * 215.0)
        arc_pts.append((math.cos(ang) * 8.4, 12.2 + math.sin(ang) * 8.4, 0.0))
    sc.add_spline_tube(arc_pts, [1.4, 2.0, 2.2, 2.3, 2.1, 1.5], [1.3, 1.8, 2.0, 2.1, 1.9, 1.4], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=19, n_sides=8)
    # 5 radiating gilded inquisitor judgment sun-spikes projecting outward along the outer crescent rim!
    for si, deg in enumerate((5.0, 48.0, 90.0, 132.0, 172.0)):
        ra = math.radians(deg)
        bx, by = math.cos(ra) * 9.0, 12.2 + math.sin(ra) * 9.0
        slen = 5.2 if si == 2 else 3.8
        sc.add_crystal_prism((bx, by, 0.0), (math.cos(ra), math.sin(ra), 0.0), slen, 1.45, M2 if si % 2 == 0 else M4, 2 + si, n_sides=4, tip_frac=0.55)
    # Inner blazing celestine-cyan plasma fracture arc + glowing severed ends (visible across all 4 bands!)
    in_pts = []
    for k in range(15):
        t = k / 14.0
        ang = math.radians(-20.0 + t * 185.0)
        in_pts.append((math.cos(ang) * 6.4, 12.2 + math.sin(ang) * 6.4, 0.0))
    sc.add_spline_tube(in_pts, [1.1, 1.35, 1.45, 1.35, 1.1], [1.1, 1.35, 1.45, 1.35, 1.1], M3, 7, n_rings=15, n_sides=6)
    sc.add_faceted_gem((math.cos(math.radians(-35.0)) * 8.4, 12.2 + math.sin(math.radians(-35.0)) * 8.4, 0.0), (2.6, 2.6, 2.8), M3, 8, n_sides=6)
    sc.add_faceted_gem((math.cos(math.radians(180.0)) * 8.4, 12.2 + math.sin(math.radians(180.0)) * 8.4, 0.0), (2.6, 2.6, 2.8), M3, 9, n_sides=6)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (2.5, 2.8, 3.0), M3, 10, n_sides=8)


def _sculpt_sanctuary_light_essence(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Drop #4: Vertical teardrop/flame-shaped radiant celestine light-wisp rising from a Gothic gold filigree cradle with orbiting star-motes."""
    # Small Gothic pointed-arch gilded pedestal cradle at base (zero intersecting gimbal rings!)
    sc.add_beveled_box((0.0, 4.0, 0.0), (11.6, 3.0, 6.8), 0.75, M4, 1)
    for sx in (-1.0, 1.0):
        arch = [(sx * 5.2, 5.2, 0.0), (sx * 7.2, 9.4, 0.0), (sx * 4.4, 13.6, 0.0)]
        sc.add_spline_tube(arch, [1.5, 1.3, 0.85], [1.4, 1.2, 0.8], M1, 2, n_rings=10, n_sides=6)
    sc.add_ring_torus((0.0, 6.4, 0.0), 4.6, 0.9, M2, 3, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)
    # Tall sinuous teardrop/flame-shaped celestine-teal light-wisp soaring upward!
    wisp = [(0.0, 7.0, 0.0), (-1.4, 12.6, 0.4), (1.2, 18.2, -0.3), (-0.4, 24.4, 0.0)]
    sc.add_spline_tube(wisp, [4.6, 4.1, 2.5, 0.85], [4.2, 3.8, 2.3, 0.8], M3, 4, n_rings=18, n_sides=8)
    # 4 asymmetrical orbiting star-mote sparks flanking the rising flame!
    for mx, my, mz, mr in ((-7.2, 16.4, 1.4, 1.65), (7.6, 14.2, -1.0, 1.75), (-5.0, 22.0, -1.2, 1.45), (5.4, 20.6, 1.4, 1.55)):
        sc.add_faceted_gem((mx, my, mz), (mr, mr * 1.25, mr), M3, 5, n_sides=6)


def _sculpt_aegis_prism_relay(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #13: Wide horizontal bronze & silver 3-channel photonic relay switchboard with angled golden throw-lever & 3 cyan prism diodes."""
    rm = rot_y(-14.0)
    # Wide low horizontal stepped bronze & silver relay switchboard console (wholly distinct from vertical lancet arch!)
    sc.add_beveled_box((-1.0, 4.4, 0.0), (19.4, 3.8, 10.8), 0.9, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-1.4, 8.6, 0.0), (16.4, 4.8, 8.8), 0.85, M4, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # 3 staggered vertical brass relay sockets holding 3 blazing aegis-cyan photonic crystal diodes!
    for ri, (rx, rh) in enumerate(((-6.2, 3.0), (-1.4, 4.4), (3.4, 3.0))):
        p = rm @ (rx, 0.0, 0.0)
        sc.sculpt_capsule((float(p[0]), 10.6, float(p[2])), (float(p[0]), 12.6, float(p[2])), 2.1, 1.9, M2, 3 + ri, flat_caps=True)
        sc.add_faceted_gem((float(p[0]), 12.8 + rh * 0.65, float(p[2])), (2.2, rh * 0.85, 2.2), M3, 6 + ri, rot_mat=rm, n_sides=6)
    # Horizontal gilded bus-bar linking all 3 relay posts across front
    b0, b1 = rm @ (-7.0, 0.0, 4.4), rm @ (4.2, 0.0, 4.4)
    sc.sculpt_capsule((float(b0[0]), 8.8, float(b0[2])), (float(b1[0]), 8.8, float(b1[2])), 0.95, 0.95, M2, 9)
    # Bold angled golden mechanical knife-switch throw lever jutting up-right (+X)!
    lev = [(6.6, 7.6, 0.4), (9.6, 13.8, 0.6), (11.2, 18.8, 0.6)]
    sc.add_spline_tube(lev, [1.4, 1.25, 1.1], [1.25, 1.1, 0.95], M2, 10, n_rings=12, n_sides=6)
    sc.sculpt_ellipsoid((11.4, 19.4, 0.6), (2.2, 2.0, 2.2), M1, 11)
    sc.add_faceted_gem((11.4, 19.4, 0.6), (1.5, 1.5, 2.4), M3, 12, n_sides=6)


def _sculpt_sanctum_gear_escapement(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #14: Spoked 8-tooth gilded brass cathedral escapement wheel with curved silver anchor-pallet lever & glowing solar-gold hub."""
    rm = rot_y(-16.0)
    sc.add_ring_torus((-1.4, 11.8, 0.0), 7.6, 1.85, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    for ti in range(8):
        ta = ti * math.tau / 8.0
        v0 = rm @ (math.cos(ta) * 8.0, math.sin(ta) * 8.0, 0.0)
        v1 = rm @ (math.cos(ta + 0.16) * 10.4, math.sin(ta + 0.16) * 10.4, 0.0)
        sc.sculpt_capsule((-1.4 + float(v0[0]), 11.8 + float(v0[1]), float(v0[2])), (-1.4 + float(v1[0]), 11.8 + float(v1[1]), float(v1[2])), 1.55, 1.05, M4, 2 + ti, flat_caps=True)
    for sa in (0.0, math.pi * 0.5):
        a0 = rm @ (math.cos(sa) * -7.2, math.sin(sa) * -7.2, 0.0)
        a1 = rm @ (math.cos(sa) * 7.2, math.sin(sa) * 7.2, 0.0)
        sc.sculpt_capsule((-1.4 + float(a0[0]), 11.8 + float(a0[1]), float(a0[2])), (-1.4 + float(a1[0]), 11.8 + float(a1[1]), float(a1[2])), 1.35, 1.35, M1, 10)
    # Iconic arched silver clockwork anchor-pallet fork perched atop right shoulder (+X/+Y)!
    pallet = [(-6.2, 20.6, 0.6), (0.0, 23.4, 0.6), (7.6, 20.4, 0.6), (10.2, 13.6, 0.6)]
    sc.add_spline_tube(pallet, [1.3, 1.65, 1.55, 1.25], [1.15, 1.45, 1.35, 1.1], M2, 11, n_rings=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 23.4, 0.6), (2.2, 2.2, 2.2), M2, 12)
    # Blazing solar-gold drive hub gem visible from every angle!
    sc.add_faceted_gem((-1.4, 11.8, 0.0), (4.0, 4.0, 4.5), M3, 13, rot_mat=rm, n_sides=8)


def _sculpt_templar_hydraulic_strut(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #15: Diagonal polished silver & gold hydraulic ram driving ivory-steel templar piston shaft with glowing cyan pressure collar."""
    rm = rot_z(-32.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    sc.sculpt_capsule(_xf((0.0, -9.2, 0.0)), _xf((0.0, 1.2, 0.0)), 4.4, 4.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(_xf((0.0, -8.4, 0.0)), 5.0, 1.15, M2, 2, rot_mat=rm @ rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus(_xf((0.0, 1.2, 0.0)), 5.0, 1.15, M2, 3, rot_mat=rm @ rot_x(90.0), n_seg=16, n_sides=6)
    # Blazing aegis-cyan pneumatic pressure ring & sight gem (360-deg visible!)
    sc.add_ring_torus(_xf((0.0, -3.6, 0.0)), 5.1, 1.25, M3, 4, rot_mat=rm @ rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem(_xf((0.0, -3.6, 4.6)), (2.2, 3.0, 1.8), M3, 5, rot_mat=rm, n_sides=6)
    # Extending armored ivory-steel piston drive shaft ending in golden clevis eye!
    sc.sculpt_capsule(_xf((0.0, 1.4, 0.0)), _xf((0.0, 9.6, 0.0)), 2.5, 2.3, M4, 6, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(_xf((0.0, 11.4, 0.0)), 3.2, 1.15, M2, 7, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem(_xf((0.0, 11.4, 0.0)), (2.1, 2.1, 2.2), M3, 8, rot_mat=rm, n_sides=6)


def _sculpt_cathedral_conduit_manifold(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #16: S-curved gilded copper & brass photonic manifold pipe with bolted flanges, pressure gauge & radiant-amber flow rings."""
    s_pts = [(-8.6, 4.2, 0.0), (-8.6, 10.6, 0.0), (-2.0, 12.6, 0.0), (4.8, 14.6, 0.0), (8.4, 20.4, 0.0)]
    sc.add_spline_tube(s_pts, [3.2, 3.1, 3.0, 3.1, 3.2], [3.2, 3.1, 3.0, 3.1, 3.2], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=24, n_sides=10)
    sc.add_ring_torus((-8.6, 4.6, 0.0), 4.2, 1.2, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((8.4, 20.0, 0.0), 4.2, 1.2, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((-2.0, 15.2, 0.0), (-2.0, 19.6, 0.0), 1.25, 1.25, M4, 4)
    sc.add_ring_torus((-2.0, 21.4, 0.0), 3.1, 0.95, M4, 5, n_seg=16, n_sides=6)
    sc.add_faceted_gem((-2.0, 21.4, 0.0), (2.4, 2.4, 2.2), M3, 6, n_sides=8)
    sc.add_faceted_gem((8.4, 21.6, 0.0), (2.8, 2.2, 2.8), M3, 7, n_sides=8)
    sc.add_faceted_gem((-8.6, 3.0, 0.0), (2.8, 2.0, 2.8), M3, 8, n_sides=8)
    sc.add_ring_torus((-0.4, 13.0, 0.0), 3.7, 0.95, M3, 9, rot_mat=rot_y(72.0), n_seg=16, n_sides=6)


def _sculpt_seraph_mirror_shutter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #17: Square hinged silver-and-gold cathedral optical iris shutter box with 4 angled gilded doors framing a sapphire mirror."""
    rm = rot_y(-16.0)
    # Chunky square beveled silver optical shutter case with corner brass bosses
    sc.add_beveled_box((0.0, 12.2, 0.0), (15.6, 15.6, 5.2), 1.3, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-7.4, 7.4):
        for sy in (-7.4, 7.4):
            cp = rm @ (sx, sy, 0.0)
            sc.sculpt_ellipsoid((float(cp[0]), 12.2 + float(cp[1]), float(cp[2])), (2.2, 2.2, 2.6), M2, 2)
    # Twin hinged golden shutter wing-doors flared open to left & right (+X/-X)!
    for sx in (-1.0, 1.0):
        p = rm @ (sx * 9.8, 0.0, 1.8)
        sc.add_beveled_box((float(p[0]), 12.2 + float(p[1]), float(p[2])), (4.4, 12.4, 1.8), 0.45, M2, 3, rot_mat=rm @ rot_y(sx * 36.0))
    # Deep recessed diamond bronze aperture bezel & protruding blazing sapphire parabolic mirror lens front & back!
    sc.add_ring_torus((0.0, 12.2, 2.2), 5.8, 1.15, M4, 4, rot_mat=rm @ rot_z(45.0), n_seg=4, n_sides=6)
    sc.add_faceted_gem((0.0, 12.2, 2.6), (4.6, 4.6, 3.2), M3, 5, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((0.0, 12.2, -2.6), (3.8, 3.8, 2.6), M3, 6, rot_mat=rm, n_sides=8)


def _sculpt_radiant_pressure_valve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #18: T-junction silver-and-bronze cathedral manifold crowned by wide crimson 4-spoke handwheel & glowing amber relief bulb."""
    sc.sculpt_capsule((-8.8, 7.6, 0.0), (8.8, 7.6, 0.0), 3.1, 3.1, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.2, 8.2):
        sc.add_ring_torus((sx, 7.6, 0.0), 4.0, 1.15, M4, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 4.2, 0.0), (3.8, 3.6, 3.8), M3, 3, n_sides=8)
    sc.sculpt_capsule((0.0, 9.6, 0.0), (0.0, 18.6, 0.0), 2.3, 1.85, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 14.0, 0.0), 3.3, 0.95, M3, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    rm_w = rot_x(68.0)
    sc.add_ring_torus((0.0, 19.8, 0.0), 7.8, 1.45, M2, 6, rot_mat=rm_w, n_seg=20, n_sides=8)
    for sa in (0.0, math.pi * 0.5):
        p0 = rm_w @ (math.cos(sa) * -7.4, math.sin(sa) * -7.4, 0.0)
        p1 = rm_w @ (math.cos(sa) * 7.4, math.sin(sa) * 7.4, 0.0)
        sc.sculpt_capsule((float(p0[0]), 19.8 + float(p0[1]), float(p0[2])), (float(p1[0]), 19.8 + float(p1[1]), float(p1[2])), 1.05, 1.05, M2, 7)
    sc.add_faceted_gem((0.0, 21.4, 0.0), (2.4, 2.2, 2.4), M3, 8, n_sides=6)


def _sculpt_halo_vacuum_resonator(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #19: Tall blown-glass halo vacuum triode bulb atop hexagonal gilded socket with 4 brass pins & glowing lime-gold filament."""
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 9.4, 0.0), 5.6, 5.8, M4, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.4, 0.0), 6.2, 0.95, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for pi in range(4):
        pa = pi * math.pi * 0.5 + math.pi * 0.25
        px, pz = math.cos(pa) * 3.8, math.sin(pa) * 3.8
        sc.sculpt_capsule((px, 2.0, pz), (px, 5.6, pz), 1.05, 1.15, M2, 3 + pi, flat_caps=True)
    sc.sculpt_capsule((0.0, 9.6, 0.0), (0.0, 19.0, 0.0), 5.0, 4.8, M1, 7, flat_caps=False, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((0.0, 19.6, 0.0), (4.7, 3.6, 4.7), M1, 8, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((0.0, 22.8, 0.0), (0.0, 24.8, 0.0), 1.5, 1.2, M2, 9, flat_caps=True)
    for ry in (12.4, 15.6, 18.4):
        sc.add_ring_torus((0.0, ry, 0.0), 5.4, 0.85, M3, 10, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_crystal_prism((0.0, 10.6, 0.0), (0.0, 1.0, 0.0), 9.6, 2.6, M3, 11, n_sides=6, tip_frac=0.35)


def _sculpt_sanctuary_bellows_blower(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #20: Hinged birch-wood & warm-leather cathedral organ bellows (ZERO emi on wood/leather!) with gold nozzle & cyan jet."""
    sc.add_beveled_box((-2.2, 16.4, 0.0), (12.8, 2.2, 9.8), 0.5, M1, 1, rot_mat=rot_z(-16.0), relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((-2.2, 7.2, 0.0), (12.8, 2.2, 9.8), 0.5, M1, 2, rot_mat=rot_z(16.0), relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((-3.0, 11.8, 0.0), (10.6, 7.6, 8.6), 1.0, M4, 3, relief=RELIEF_NEMES_STRIPES)
    sc.sculpt_capsule((-7.8, 17.8, 0.0), (-11.6, 19.2, 0.0), 1.2, 1.05, M1, 4, flat_caps=True)
    sc.sculpt_capsule((-7.8, 5.8, 0.0), (-11.6, 4.4, 0.0), 1.2, 1.05, M1, 5, flat_caps=True)
    sc.sculpt_capsule((2.4, 11.8, 0.0), (7.6, 11.8, 0.0), 3.1, 2.0, M2, 6, flat_caps=True)
    sc.add_ring_torus((6.6, 11.8, 0.0), 3.0, 0.95, M3, 7, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((7.4, 11.8, 0.0), (1.0, 0.08, 0.0), 7.2, 3.8, M3, 8, n_sides=6, tip_frac=0.55)
    sc.add_faceted_gem((9.4, 11.8, 0.0), (3.4, 3.8, 3.8), M3, 9, n_sides=8)
    for sz in (-4.6, 4.6):
        sc.add_ring_torus((-2.8, 11.8, sz), 2.5, 0.78, M2, 10, n_seg=14, n_sides=6)
        sc.add_faceted_gem((-2.8, 11.8, sz * 1.12), (1.6, 1.6, 1.4), M3, 11, n_sides=6)


def _sculpt_crusade_circuit_wafer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #21: Tilted octagonal silver-and-cobalt optical logic wafer with 8 golden bus pins & raised glowing solar-gold cross processor."""
    rm = rot_x(24.0) @ rot_y(-16.0)
    sc.add_beveled_box((0.0, 12.4, 0.0), (14.4, 14.4, 4.2), 1.6, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 12.4, 2.1), (9.8, 9.8, 1.8), 0.65, M4, 2, rot_mat=rm)
    for s in (-1.0, 1.0):
        for off in (-3.6, 3.6):
            p0, p1 = rm @ (s * 7.0, off, 0.0), rm @ (s * 10.6, off, -0.6)
            sc.sculpt_capsule((float(p0[0]), 12.4 + float(p0[1]), float(p0[2])), (float(p1[0]), 12.4 + float(p1[1]), float(p1[2])), 1.05, 0.9, M2, 3, flat_caps=True)
            q0, q1 = rm @ (off, s * 7.0, 0.0), rm @ (off, s * 10.6, -0.6)
            sc.sculpt_capsule((float(q0[0]), 12.4 + float(q0[1]), float(q0[2])), (float(q1[0]), 12.4 + float(q1[1]), float(q1[2])), 1.05, 0.9, M2, 4, flat_caps=True)
    sc.add_faceted_gem((0.0, 12.4, 3.4), (4.0, 4.0, 2.4), M3, 5, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((0.0, 12.4, -2.6), (3.2, 3.2, 1.9), M3, 6, rot_mat=rm, n_sides=8)
    for sa in (0.0, math.pi * 0.5):
        t0 = rm @ (math.cos(sa) * -5.4, math.sin(sa) * -5.4, 2.8)
        t1 = rm @ (math.cos(sa) * 5.4, math.sin(sa) * 5.4, 2.8)
        sc.sculpt_capsule((float(t0[0]), 12.4 + float(t0[1]), float(t0[2])), (float(t1[0]), 12.4 + float(t1[1]), float(t1[2])), 0.78, 0.78, M3, 7)


def _sculpt_cathedral_plumb_regulator(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #22: Suspended gilded cathedral plumb-bob counterweight hanging from arched bronze trefoil bar with plunging emerald crystal."""
    bar = [(-8.6, 19.2, 0.0), (-4.2, 22.0, 0.0), (0.0, 22.8, 0.0), (4.2, 22.0, 0.0), (8.6, 19.2, 0.0)]
    sc.add_spline_tube(bar, [1.5, 1.75, 1.9, 1.75, 1.5], [1.35, 1.5, 1.65, 1.5, 1.35], M1, 1, n_rings=16, n_sides=8)
    for sx in (-8.6, 8.6):
        sc.sculpt_ellipsoid((sx, 19.0, 0.0), (2.0, 2.0, 2.0), M4, 2)
    sc.sculpt_capsule((0.0, 22.4, 0.0), (0.0, 14.4, 0.0), 1.25, 1.25, M2, 3)
    sc.add_ring_torus((0.0, 14.6, 0.0), 4.6, 1.25, M1, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 14.4, 0.0), (0.0, 9.2, 0.0), 4.6, 3.8, M4, 5, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 9.6, 0.0), (0.0, -1.0, 0.0), 7.8, 4.2, M3, 6, n_sides=6, tip_frac=0.65)
    sc.add_ring_torus((0.0, 11.4, 0.0), 4.8, 0.9, M3, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)


def _sculpt_aegis_shield_projector_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #23: Boxy armored silver & cobalt aegis field projector block with side heat-fins & twin blazing rose-prism arc horns."""
    rm = rot_y(16.0)
    sc.add_beveled_box((0.0, 10.6, 0.0), (13.6, 9.6, 9.4), 1.1, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 6.2, 0.0), 5.4, 5.8, M4, 2, flat_caps=True)
    # Flared bronze cooling intake scoop projecting left (-X)
    scoop = [(-6.2, 11.0, 0.0), (-9.8, 12.2, 0.0), (-11.0, 15.8, 0.0)]
    sc.add_spline_tube(scoop, [2.4, 2.8, 3.5], [2.2, 2.6, 3.2], M2, 3, n_rings=12, n_sides=8)
    # Twin upright golden projector horns crowning top with blazing rose-prism emitter domes!
    for sx in (-3.4, 3.4):
        sc.sculpt_capsule((sx, 14.8, 0.0), (sx, 20.4, 0.0), 2.4, 2.8, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx, 20.0, 0.0), 3.0, 0.85, M4, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 22.0, 0.0), (2.5, 2.9, 2.5), M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 10.6, 4.9), (3.2, 2.8, 1.9), M3, 7, n_sides=6)
    sc.add_faceted_gem((0.0, 10.6, -4.9), (2.8, 2.4, 1.8), M3, 8, n_sides=6)


def _sculpt_solar_retort_alembic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #24: Classic globular gilded-copper cathedral alembic on bronze tripod with tall arching swan-neck dripping glowing solar-gold elixir."""
    sc.add_ring_torus((-2.8, 4.2, 0.0), 6.2, 1.35, M4, 1, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-2.8, 10.2, 0.0), (6.8, 6.0, 6.6), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.8, 10.4, 0.0), 6.9, 1.25, M3, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    neck = [(-2.8, 15.6, 0.0), (-2.4, 22.8, 0.0), (3.6, 23.0, 0.0), (8.2, 16.6, 0.0), (9.4, 10.4, 0.0)]
    sc.add_spline_tube(neck, [2.5, 2.0, 1.6, 1.4, 1.3], [2.4, 1.9, 1.5, 1.3, 1.2], M2, 4, n_rings=22, n_sides=8)
    sc.add_faceted_gem((9.4, 7.6, 0.0), (2.5, 3.1, 2.5), M3, 5, n_sides=6)
    sc.sculpt_capsule((9.4, 2.4, 0.0), (9.4, 5.2, 0.0), 3.0, 3.6, M4, 6, flat_caps=True)


def _sculpt_seraph_dynamo_armature(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #25: Tall vertical laminated silver-and-copper photonic dynamo drum with curved gold brush arms & sapphire induction rings."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 5.0, 0.0), 5.6, 5.6, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 19.2, 0.0), 4.8, 4.8, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ci in range(4):
        ca = ci * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ca) * 5.0, math.sin(ca) * 5.0
        sc.sculpt_capsule((cx, 6.2, cz), (cx, 17.8, cz), 1.45, 1.45, M2, 3 + ci, flat_caps=True)
    for ry in (8.6, 15.2):
        sc.add_ring_torus((0.0, ry, 0.0), 6.2, 1.2, M3, 7, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        br = [(sx * 8.4, 14.0, 0.0), (sx * 8.0, 21.0, 0.0), (sx * 3.8, 22.0, 0.0)]
        sc.add_spline_tube(br, [1.3, 1.35, 1.15], [1.15, 1.2, 1.0], M4, 8, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 21.8, 0.0), (3.4, 3.6, 3.4), M3, 9, n_sides=8)


def _sculpt_blueprint_sanctum_kiln(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Wide mahogany drafting board with parchment & cobalt cyanotype (ZERO emi on wood/parchment!) showing solar forge."""
    rm = rot_x(18.0) @ rot_y(-12.0)
    sc.add_beveled_box((0.0, 12.2, -1.2), (20.4, 14.0, 2.2), 0.55, M4, 1, rot_mat=rm, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 12.4, 0.0), (18.0, 11.8, 1.3), 0.35, M1, 2, rot_mat=rm)
    sc.add_beveled_box((-0.6, 12.4, 0.7), (14.4, 9.2, 1.0), 0.25, M5, 3, rot_mat=rm)
    sc.add_beveled_box((0.0, 18.6, 1.4), (11.2, 2.2, 1.8), 0.35, M2, 4, rot_mat=rm)
    sc.add_beveled_box((8.6, 12.2, 1.4), (2.2, 13.8, 1.8), 0.35, M2, 5, rot_mat=rm)
    # Protruding 3D blazing radiant-amber cathedral forge schematic popping off board!
    sc.add_beveled_box((-2.0, 10.2, 2.2), (6.4, 4.4, 2.0), 0.45, M3, 6, rot_mat=rm)
    sc.sculpt_capsule((2.4, 10.0, 2.2), (2.4, 16.4, 2.2), 1.35, 1.15, M3, 7, flat_caps=True)
    sc.add_faceted_gem((2.4, 17.6, 2.4), (2.2, 2.5, 2.2), M3, 8, rot_mat=rm, n_sides=6)


def _sculpt_blueprint_aegis_bastion(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Diagonal warm-leather & gilded-gold hexagonal blueprint scroll canister (ZERO emi on leather!) with cyan shield seal."""
    sc.sculpt_capsule((-8.2, 12.6, 0.0), (8.2, 12.6, 0.0), 4.5, 4.5, M1, 1, flat_caps=True, relief=RELIEF_BROCADE)
    for sx in (-8.4, 8.4):
        sc.sculpt_capsule((sx - 1.5, 12.6, 0.0), (sx + 1.5, 12.6, 0.0), 5.4, 5.4, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 12.6, 0.0), 5.8, 0.95, M4, 3, rot_mat=rot_y(90.0), n_seg=6, n_sides=6)
    sc.add_ring_torus((0.0, 12.6, 0.0), 5.0, 1.15, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Raised blazing aegis-cyan templar shield-seal ring & twin opposing gems (360-deg visible!)
    sc.add_ring_torus((0.0, 12.6, 0.0), 5.5, 0.9, M3, 5, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, 5.2), (3.4, 3.6, 2.4), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 12.6, -5.0), (3.0, 3.2, 2.2), M3, 8, n_sides=8)
    sc.add_ring_torus((4.6, 18.2, 0.0), 2.3, 0.8, M2, 7, n_seg=14, n_sides=6)


def _sculpt_blueprint_high_sanctuary(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Open V-hinged sapphire-navy & gold architectural folio (ZERO emi on cover/pages!) projecting lofty golden cathedral spire."""
    rm_l = rot_y(24.0)
    rm_r = rot_y(-24.0)
    sc.add_beveled_box((-5.2, 9.8, 0.4), (9.8, 14.6, 2.8), 0.65, M1, 1, rot_mat=rm_l, relief=RELIEF_BROCADE)
    sc.add_beveled_box((5.2, 9.8, 0.4), (9.8, 14.6, 2.8), 0.65, M1, 2, rot_mat=rm_r, relief=RELIEF_BROCADE)
    # Open parchment architectural pages (M4 parchment — STRICTLY ZERO emissive!)
    sc.add_beveled_box((-4.8, 9.8, 1.6), (8.0, 12.6, 1.2), 0.3, M4, 3, rot_mat=rm_l)
    sc.add_beveled_box((4.8, 9.8, 1.6), (8.0, 12.6, 1.2), 0.3, M4, 4, rot_mat=rm_r)
    sc.sculpt_capsule((0.0, 2.8, -0.6), (0.0, 17.0, -0.6), 1.65, 1.65, M2, 5, flat_caps=True)
    for sx in (-9.0, 9.0):
        sc.add_beveled_box((sx, 16.2, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 6)
        sc.add_beveled_box((sx, 3.4, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 7)
    # Lofty floating holographic solar-gold cathedral rose-arch & soaring spire rising cleanly above open folio!
    arch = [(-4.8, 14.6, 4.2), (-4.2, 20.0, 4.2), (0.0, 23.2, 4.2), (4.2, 20.0, 4.2), (4.8, 14.6, 4.2)]
    sc.add_spline_tube(arch, [1.1, 1.15, 1.25, 1.15, 1.1], [1.0, 1.05, 1.1, 1.05, 1.0], M3, 8, n_rings=16, n_sides=6)
    sc.add_crystal_prism((0.0, 16.2, 4.2), (0.0, 1.0, 0.0), 9.0, 2.4, M3, 9, n_sides=6, tip_frac=0.40)


# ==============================================================================
# B. 16 BESPOKE 3D PIXEL-PBR CONSUMABLE SCULPTORS (CATHEDRAL & AEGIS ELIXIRS)
#    ZERO stemmed chalices! 16 wholly distinct vessel & stim-injector silhouettes!
# ==============================================================================

def _sculpt_sanctuary_vital_ampoule(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #1 (+280 Máu): Bulbous crimson sanctuary crystal bulb cradled by twin curved gilded seraph-ribs & oak cork."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 4.8, 0.0), 5.6, 4.8, M1, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.8, 0.0), (7.4, 6.6, 7.2), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-1.0, 1.0):
        rib = [(sx * 3.8, 4.8, 0.0), (sx * 8.6, 9.8, 0.0), (sx * 7.2, 15.8, 0.0), (sx * 2.8, 18.6, 0.0)]
        sc.add_spline_tube(rib, [1.35, 1.45, 1.3, 1.05], [1.15, 1.25, 1.1, 0.9], M1, 3, n_rings=14, n_sides=6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.7, 2.1, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.8, 0.0), 3.0, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.8, 0.0), 1.85, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_templar_vital_injector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #2 (+350 Máu): Gilded brass & ivory-steel templar auto-injector syringe with winged cross-guard & crimson vial barrel."""
    sc.add_beveled_box((0.0, 3.0, 0.0), (8.6, 2.4, 3.6), 0.6, M1, 1)
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 9.4, 0.0), 1.85, 2.0, M2, 2)
    for sx in (-1.0, 1.0):
        wing = [(0.0, 9.6, 0.0), (sx * 5.6, 9.8, 0.0), (sx * 7.8, 12.8, 0.0), (sx * 5.2, 14.0, 0.0)]
        sc.add_spline_tube(wing, [1.45, 1.35, 1.2, 0.95], [1.2, 1.15, 1.0, 0.8], M4, 3, n_rings=12, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.2, 0.0), 3.9, 3.7, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (13.0, 16.6):
        sc.add_ring_torus((0.0, ry, 0.0), 4.3, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 22.0, 0.0), 3.3, 1.45, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 1.05, 0.55, M2, 7)


def _sculpt_cathedral_mana_decanter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #1 (+265 Mana): Squat hexagonal bronze-footed sapphire cathedral crystal decanter with wide gold collar & oak cork."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (13.0, 2.8, 11.4), 0.75, M4, 1)
    sc.add_faceted_gem((0.0, 10.2, 0.0), (8.2, 6.2, 7.8), M3, 2, n_sides=6)
    sc.add_ring_torus((0.0, 14.2, 0.0), 7.2, 1.25, M1, 3, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.sculpt_capsule((0.0, 15.6, 0.0), (0.0, 21.2, 0.0), 2.8, 2.15, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.8, 0.0), 3.2, 0.9, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.8, 0.0), 1.9, 2.4, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_seraph_mana_phial(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #2 (+330 Mana): Slender triangular-prism celestine-cyan crystal phial caged in 3 silver spire rods & birch cork."""
    sc.add_crystal_prism((0.0, 6.8, 0.0), (0.0, -1.0, 0.0), 4.6, 4.0, M1, 1, n_sides=3)
    sc.add_crystal_prism((0.0, 6.8, 0.0), (0.0, 1.0, 0.0), 13.0, 7.6, M3, 2, n_sides=3, tip_frac=0.22, taper=0.58)
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.52
        rx0, rz0 = math.cos(sa) * 7.6, math.sin(sa) * 7.6
        rx1, rz1 = math.cos(sa) * 3.8, math.sin(sa) * 3.8
        sc.sculpt_capsule((rx0, 6.6, rz0), (rx1, 18.8, rz1), 0.95, 0.85, M1, 3 + si)
    sc.add_ring_torus((0.0, 7.4, 0.0), 7.2, 0.95, M4, 6, rot_mat=rot_x(90.0), n_seg=3, n_sides=6)
    sc.sculpt_capsule((0.0, 18.4, 0.0), (0.0, 21.8, 0.0), 2.5, 2.1, M4, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 8, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_dual_sanctum_twinflask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #1: Conjoined crimson (M2) + cyan (M3) crystal twin-flask under pointed gilded gothic cathedral arch handle!"""
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.8, 2.8, 7.6), 0.7, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((-4.6, 10.6, 0.4), (5.0, 6.4, 5.0), M2, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((4.6, 10.6, -0.4), (5.0, 6.4, 5.0), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-4.6, 4.6):
        sc.sculpt_capsule((sx, 16.0, 0.0), (sx, 20.2, 0.0), 2.1, 1.8, M1, 4, flat_caps=True)
        sc.add_ring_torus((sx, 19.8, 0.0), 2.4, 0.72, M1, 5, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_capsule((sx, 20.2, 0.0), (sx, 23.0, 0.0), 1.55, 1.95, M4, 6, flat_caps=True, relief=RELIEF_BARK)
    arch = [(-4.6, 17.6, 0.0), (-2.2, 22.8, 0.0), (0.0, 25.2, 0.0), (2.2, 22.8, 0.0), (4.6, 17.6, 0.0)]
    sc.add_spline_tube(arch, [1.15, 1.25, 1.4, 1.25, 1.15], [1.0, 1.1, 1.2, 1.1, 1.0], M1, 7, n_rings=16, n_sides=6)
    sc.add_ring_torus((0.0, 10.6, 0.0), 3.4, 1.05, M1, 8, n_seg=14, n_sides=6)


def _sculpt_dual_templar_reliquary_rack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #2: Low golden & silver cathedral tray rack lifting crimson (M4) & cyan (M3) octagonal decanters simultaneously!"""
    sc.add_beveled_box((0.0, 3.8, 0.0), (20.0, 3.2, 9.8), 0.9, M2, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 5.6, 0.0), 9.6, 1.1, M1, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 9.4, 5.8, 0.0), (sx * 12.2, 10.2, 0.0), (sx * 9.8, 13.6, 0.0)]
        sc.add_spline_tube(hdl, [1.3, 1.4, 1.15], [1.1, 1.2, 0.95], M5, 3, n_rings=10, n_sides=6)
    sc.add_faceted_gem((-4.8, 11.6, 0.2), (5.4, 6.2, 5.4), M4, 4, n_sides=8)
    sc.add_faceted_gem((4.8, 11.6, 0.2), (5.4, 6.2, 5.4), M3, 5, n_sides=8)
    for sx, mid, pid in ((-4.8, M4, 6), (4.8, M3, 7)):
        sc.sculpt_capsule((sx, 16.6, 0.2), (sx, 19.6, 0.2), 2.1, 1.75, M1, pid, flat_caps=True)
        sc.add_faceted_gem((sx, 21.8, 0.2), (2.5, 2.7, 2.5), mid, pid + 2, n_sides=6)
    sc.add_beveled_box((0.0, 7.2, 0.0), (1.6, 4.4, 4.8), 0.4, M1, 10)


def _sculpt_stim_aegis_overdrive(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #1 (engineer_overdrive): Notched gold-gear-collared radiant-lime overdrive stim-canister with dual silver micro-needles."""
    sc.add_beveled_box((0.0, 2.8, 0.0), (10.4, 2.8, 4.2), 0.65, M4, 1)
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 9.2, 0.0), 2.1, 2.1, M2, 2)
    sc.add_ring_torus((0.0, 9.4, 0.0), 5.8, 1.55, M4, 3, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.sculpt_capsule((math.cos(ta) * 5.2, 9.4, math.sin(ta) * 5.2), (math.cos(ta) * 8.2, 9.4, math.sin(ta) * 8.2), 1.25, 0.95, M1, 4, flat_caps=True)
    sc.sculpt_capsule((0.0, 10.2, 0.0), (0.0, 19.0, 0.0), 4.4, 4.2, M3, 5, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (12.8, 16.4):
        sc.add_ring_torus((0.0, ry, 0.0), 4.7, 0.95, M4, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 3.6, 1.8, M1, 7, flat_caps=True)
    for sx in (-1.1, 1.1):
        sc.sculpt_capsule((sx, 21.8, 0.0), (sx, 26.8, 0.0), 0.85, 0.45, M2, 8)


def _sculpt_elixir_luxion_solar_surge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #2 (solar_surge): Imperial ivory-and-gold twin-handled cathedral amphora belted with blazing solar-amber fire ring."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 5.8, 4.8, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.4, 7.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.6, 2.15, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 10.8, 7.0), (3.4, 4.0, 2.2), M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 6.8, 12.2, 0.0), (sx * 10.8, 17.0, 0.0), (sx * 8.2, 22.0, 0.0), (sx * 3.0, 19.8, 0.0)]
        sc.add_spline_tube(hdl, [1.45, 1.5, 1.25, 1.05], [1.2, 1.25, 1.05, 0.9], M2, 5, n_rings=14, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.2, 0.0), 2.7, 2.2, M1, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 2.8, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.4, 0.0), 1.85, 2.3, M4, 8, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_templar_titan_ward(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #3 (titan_ward): Armored square silver-and-gold templar hipflask with X-straps, offset spout & glowing seraph-emerald core."""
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


def _sculpt_elixir_seraph_starlight_focus(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #4 (starlight_focus): Tall obelisk-pyramid sapphire cathedral bottle in 4 gilded corner ribs & silver star stopper."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (15.8, 2.8, 12.6), 0.75, M1, 1)
    sc.add_beveled_box((0.0, 10.4, 0.0), (14.6, 12.4, 12.0), 1.15, M3, 2, top_scale=0.28, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-6.8, 6.8):
        for sz in (-5.4, 5.4):
            sc.sculpt_capsule((sx, 4.4, sz), (sx * 0.28, 16.4, sz * 0.28), 1.0, 0.75, M1, 3)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.5, 2.0, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.6, 0.0), 2.8, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.7, 3.1, 2.7), M4, 6, n_sides=8)


def _sculpt_stim_halo_hyper_haste(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #5 (hyper_haste): Swept twin-winged silver & gold seraph stim-dart with pull-ring & glowing celestine-teal core."""
    sc.add_ring_torus((0.0, 3.6, 0.0), 3.3, 1.1, M4, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 0.0), (0.0, 10.0, 0.0), 1.9, 2.1, M1, 2)
    sc.add_beveled_box((0.0, 10.2, 0.0), (10.2, 2.2, 4.2), 0.5, M4, 3)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.4, 0.0), 3.4, 3.2, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-1.0, 1.0):
        wing = [(sx * 4.4, 10.4, 0.0), (sx * 8.4, 15.8, 0.0), (sx * 5.8, 22.0, 0.0)]
        sc.add_spline_tube(wing, [1.5, 1.35, 0.9], [1.25, 1.1, 0.75], M2, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 22.2, 0.0), 2.9, 1.35, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.2, 0.0), (0.0, 26.2, 0.0), 1.0, 0.55, M1, 7)


def _sculpt_elixir_sanctuary_aether_flow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #6 (aether_flow): Pinched double-bulb copper-and-gold pilgrim sanctuary gourd belted with sling-loop & glowing aegis-cyan nectar."""
    sc.sculpt_ellipsoid((0.0, 7.2, 0.0), (7.6, 5.2, 7.4), M3, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 11.8, 0.0), 5.0, 1.35, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.2, 0.0), (5.4, 4.0, 5.4), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 18.6, 0.0), 3.6, 0.9, M4, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sling = [(-4.8, 11.8, 0.0), (-8.6, 13.6, 0.0), (-7.6, 17.6, 0.0), (-3.8, 18.4, 0.0)]
    sc.add_spline_tube(sling, [1.1, 1.15, 1.05, 0.95], [0.95, 1.0, 0.9, 0.85], M1, 5, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 2.4, 2.0, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_prism_instinct(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #7 (void_instinct): Conical Erlenmeyer cathedral laboratory flask hugged by twin curved rose-gold bands & rose-prism elixir."""
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 16.4, 0.0), 8.2, 2.6, M3, 1, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 4.2, 0.0), 8.2, 1.2, M1, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for sx in (-1.0, 1.0):
        rib = [(sx * 7.6, 4.6, 1.6), (sx * 6.8, 9.8, 2.8), (sx * 4.4, 15.2, 1.8)]
        sc.add_spline_tube(rib, [1.35, 1.25, 1.0], [1.15, 1.05, 0.85], M1, 3, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.4, 0.0), 2.6, 2.2, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.0, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 24.8, 0.0), 1.9, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_inquisitor_hunter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #8 (void_hunter): Diamond-faceted octahedral inquisitor-violet bottle in vertical notched gold ring atop dark-steel plinth."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.65, M4, 1)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (8.0, 7.6, 6.4), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.1, 1.15, M1, 3, rot_mat=rot_z(45.0), n_seg=8, n_sides=6)
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 21.6, 0.0), 2.5, 2.1, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.2, 0.0), 2.9, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.5, 2.4, 2.5), M4, 6, n_sides=6)


def _sculpt_elixir_cathedral_cryo_ward(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #9 (cryo_shield): Flat octagonal cobalt-and-silver crusade canteen with twin shoulder sling-rings & frosty aegis-cyan boss."""
    sc.add_faceted_gem((0.0, 11.2, 0.0), (8.6, 8.4, 4.8), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.2, 1.35, M2, 2, n_seg=8, n_sides=6)
    for sx in (-8.8, 8.8):
        sc.add_ring_torus((sx, 14.8, 0.0), 2.1, 0.75, M2, 3, n_seg=12, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 11.2, 4.4), (4.8, 5.4, 2.0), M4, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 11.2, 5.6), (3.8, 4.4, 2.4), M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 11.2, -5.0), (3.2, 3.6, 2.0), M3, 8, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.0, 0.0), 2.7, 2.2, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.85, 2.25, M5, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_crusade_fury(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #10 (fury): Pot-bellied riveted bronze-and-gold crusade battle-jug with bold C-handle, glowing solar-gold porthole & oak cork."""
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 5.2, 0.0), 6.6, 7.4, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((-1.2, 10.6, 0.0), (7.8, 6.4, 7.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    hdl = [(5.2, 16.4, 0.0), (10.4, 15.8, 0.0), (10.8, 9.8, 0.0), (5.8, 7.4, 0.0)]
    sc.add_spline_tube(hdl, [1.65, 1.75, 1.65, 1.5], [1.4, 1.5, 1.4, 1.3], M5, 3, n_rings=14, n_sides=8)
    sc.add_ring_torus((-1.2, 10.6, 6.6), 4.0, 1.0, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((-1.2, 10.6, 7.2), (3.4, 3.8, 2.2), M3, 5, n_sides=6)
    sc.add_faceted_gem((-1.2, 10.6, -6.8), (2.8, 3.2, 2.0), M3, 9, n_sides=6)
    sc.sculpt_capsule((-1.2, 16.4, 0.0), (-1.2, 21.4, 0.0), 3.0, 2.3, M5, 6, flat_caps=True)
    sc.add_ring_torus((-1.2, 21.0, 0.0), 3.0, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((-1.2, 21.6, 0.0), (-1.2, 24.6, 0.0), 1.9, 2.35, M4, 8, flat_caps=True, relief=RELIEF_BARK)


# ==============================================================================
# C. 10 BESPOKE 3D PIXEL-PBR RADIANT CATHEDRAL & AEGIS STRUCTURE SCULPTORS
# ==============================================================================

def _sculpt_cathedral_sanctum_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #1 (furnace): Stepped ivory-marble & bronze cathedral forge (ZERO emi on marble!) with golden dome, right spire-flue & ember hearth."""
    rm = rot_y(14.0)
    sc.add_beveled_box((-0.6, 4.2, 0.0), (20.6, 4.8, 12.8), 0.85, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-0.6, 9.0, 0.0), (16.4, 5.2, 10.8), 0.8, M4, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((-1.8, 13.8, 0.0), (6.4, 4.0, 5.4), M2, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-1.8, 13.6, 0.0), 6.6, 0.85, M4, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((5.8, 14.4, -0.8), (5.8, 24.2, -0.8), 2.7, 2.2, M2, 5, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((5.8, 25.0, -0.8), (2.5, 2.4, 2.5), M3, 6, n_sides=6)
    sc.add_beveled_box((-1.0, 7.6, 5.8), (8.4, 6.4, 2.4), 0.8, M2, 7, rot_mat=rm)
    sc.add_faceted_gem((-1.0, 7.6, 6.8), (4.0, 3.6, 2.4), M3, 8, n_sides=6)
    sc.add_faceted_gem((-8.6, 9.0, 0.0), (1.8, 2.6, 2.6), M3, 9, n_sides=6)


def _sculpt_templar_blueprint_desk(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #2 (workbench): Wide mahogany templar blueprint desk with parchment (ZERO emi!), golden compass caliper & cyan desk lamp."""
    rm = rot_y(14.0)
    for sx in (-7.4, 7.4):
        sc.add_beveled_box((sx, 6.8, 0.0), (3.2, 10.6, 9.8), 0.55, M5, 1, rot_mat=rm)
    sc.add_beveled_box((0.0, 4.4, 0.0), (15.4, 2.0, 7.4), 0.45, M5, 2, rot_mat=rm)
    sc.add_beveled_box((0.0, 12.6, 0.0), (20.4, 3.2, 12.2), 0.75, M1, 3, rot_mat=rm @ rot_x(10.0), relief=RELIEF_WOOD_PLANKS)
    # Left bay: Tilted parchment schematic sheet (M4 parchment — STRICTLY ZERO emissive!)
    sc.add_beveled_box((-3.8, 15.0, 0.8), (8.8, 1.4, 8.2), 0.3, M4, 4, rot_mat=rm @ rot_x(18.0))
    # Right bay: Upright gilded architectural compass ring atop table
    sc.add_ring_torus((5.6, 17.6, 0.8), 3.0, 0.85, M2, 5, n_seg=14, n_sides=6)
    sc.add_faceted_gem((5.6, 17.6, 0.8), (1.9, 1.9, 1.9), M3, 6, n_sides=6)
    # Arched gilded brass gooseneck cathedral desk lamp radiating glowing aegis-cyan light!
    arm = [(-7.4, 14.2, -3.2), (-6.8, 22.8, -2.4), (-1.4, 22.6, -0.4)]
    sc.add_spline_tube(arm, [1.25, 1.15, 1.0], [1.15, 1.05, 0.9], M2, 7, n_rings=12, n_sides=6)
    sc.add_faceted_gem((-1.0, 21.4, -0.2), (3.0, 2.6, 3.0), M3, 8, n_sides=8)


def _sculpt_aegis_shield_assembly_bench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #3 (workbench): Armored silver-and-cobalt aegis bench with photonic diagnostic scope, twin shield cells & overhead probe."""
    rm = rot_y(12.0)
    for sx in (-7.4, 6.6):
        sc.add_beveled_box((sx, 6.4, 0.0), (3.4, 9.6, 10.0), 0.55, M1, 1, rot_mat=rm)
    sc.add_beveled_box((-0.4, 4.2, 0.0), (14.6, 2.0, 8.8), 0.45, M4, 2, rot_mat=rm)
    sc.add_beveled_box((-0.4, 11.6, 0.0), (19.6, 3.0, 11.4), 0.75, M1, 3, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-4.4, 15.6, 0.6), (7.6, 5.4, 4.8), 0.6, M4, 4, rot_mat=rm)
    sc.add_beveled_box((-4.4, 15.8, 3.2), (5.8, 3.4, 1.2), 0.25, M3, 5, rot_mat=rm)
    for cx in (4.6, 7.6):
        sc.sculpt_capsule((cx, 13.0, 1.0), (cx, 17.8, 1.0), 1.65, 1.65, M3, 6, flat_caps=True)
        sc.add_ring_torus((cx, 15.6, 1.0), 1.9, 0.55, M2, 7, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    gantry = [(-7.8, 12.6, -2.8), (-7.8, 22.8, -2.8), (2.2, 22.8, -0.8)]
    sc.add_spline_tube(gantry, [1.5, 1.4, 1.25], [1.4, 1.3, 1.15], M2, 8, n_rings=14, n_sides=6)
    sc.add_faceted_gem((2.2, 19.6, -0.8), (2.6, 2.8, 2.6), M3, 9, n_sides=8)


def _sculpt_radiant_glass_smelter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #4 (furnace): Low wide beehive-domed gilded-copper cathedral glass smelter with twin canted flues & golden crucible."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (20.4, 3.4, 12.2), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((0.0, 10.2, 0.0), (8.2, 6.8, 7.0), M4, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.2, 0.0), 8.4, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 9.6, 6.2), (4.2, 4.0, 2.4), M3, 4)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 19.8, 0.0), 3.6, 4.2, M2, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (3.4, 2.8, 3.4), M3, 6, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 7.6, 5.6, 0.0), (sx * 11.2, 17.8, 0.0), 2.1, 2.6, M2, 7, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx * 11.0, 17.6, 0.0), 2.9, 0.78, M1, 8, rot_mat=rot_x(90.0) @ rot_z(sx * 16.0), n_seg=14, n_sides=6)


def _sculpt_high_sanctuary_altar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #5 (workbench): Four-pillared ivory-marble altar draped in royal velvet (ZERO emi on marble/velvet!) cradling golden radiance."""
    rm = rot_y(12.0)
    for sx in (-7.2, 7.2):
        for sz in (-4.0, 4.0):
            sc.add_beveled_box((sx, 6.2, sz), (3.4, 9.2, 3.2), 0.55, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 11.4, 0.0), (20.2, 3.4, 12.0), 0.8, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Royal crimson velvet altar cloth hanging front (M2 royal_velvet — STRICTLY ZERO emissive!)
    sc.add_beveled_box((0.0, 10.0, 5.6), (15.6, 4.4, 1.6), 0.45, M2, 3, rot_mat=rm, relief=RELIEF_BROCADE)
    # Twin upturned gilded seraphic altar wing-crests flanking floating blazing solar-gold radiance shard!
    for sx in (-1.0, 1.0):
        wing = [(sx * 7.8, 13.0, 0.0), (sx * 9.6, 17.8, 0.0), (sx * 6.4, 22.6, 0.0)]
        sc.add_spline_tube(wing, [1.6, 1.45, 0.95], [1.4, 1.25, 0.85], M4, 4, n_rings=12, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 18.8, 0.0), (4.6, 5.4, 4.0), M3, 5, n_sides=8)
    sc.add_ring_torus((0.0, 18.8, 0.0), 6.2, 0.85, M3, 6, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)


def _sculpt_seraphic_pillar_brazier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #6 (torch_brazier): Four-legged gilded bronze sanctuary brazier with spiked halo crown & triple radiant-amber sacred flame."""
    sc.add_beveled_box((0.0, 3.0, 0.0), (16.4, 2.8, 14.2), 0.75, M4, 1, relief=RELIEF_VORONOI_BASALT)
    for sx in (-1.0, 1.0):
        for sz in (-1.0, 1.0):
            sc.sculpt_capsule((sx * 6.2, 4.0, sz * 5.2), (sx * 4.4, 10.4, sz * 3.8), 1.55, 1.35, M1, 2)
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (8.4, 4.4, 7.8), M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)
    for si in range(6):
        sa = si * math.tau / 6.0
        sc.add_crystal_prism((math.cos(sa) * 8.6, 14.4, math.sin(sa) * 8.6), (math.cos(sa) * 0.45, 0.89, math.sin(sa) * 0.45), 3.6, 1.05, M2, 5 + si, n_sides=4)
    sc.add_crystal_prism((0.0, 13.8, 0.0), (0.0, 1.0, 0.0), 11.2, 4.2, M3, 11, n_sides=6, tip_frac=0.60)
    sc.add_crystal_prism((-3.6, 13.6, 0.6), (-0.32, 0.94, 0.05), 8.2, 2.6, M3, 12, n_sides=5, tip_frac=0.62)
    sc.add_crystal_prism((3.6, 13.6, -0.6), (0.32, 0.94, -0.05), 8.2, 2.6, M3, 13, n_sides=5, tip_frac=0.62)


def _sculpt_photonic_relay_spire(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #7 (torch_brazier): Tapered ivory-and-silver photonic relay obelisk with 3 golden halo coils & twin angled cyan mirrors."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.4, 3.6, 11.2), 0.85, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.8, 0.0), (10.4, 4.0, 8.0), 0.75, M2, 2, top_scale=0.78)
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 22.8, 0.0), 2.1, 1.25, M2, 3)
    for ry, rad in ((11.2, 4.2), (15.0, 3.5), (18.8, 2.8)):
        sc.add_ring_torus((0.0, ry, 0.0), rad, 0.82, M4, 4, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 0.0), (3.0, 3.6, 3.0), M3, 5, n_sides=8)
    sc.sculpt_capsule((-8.2, 15.0, 0.0), (8.2, 15.0, 0.0), 1.2, 1.2, M2, 6)
    for sx, ang in ((-1.0, 28.0), (1.0, -28.0)):
        sc.add_ring_torus((sx * 8.6, 16.4, 0.6), 4.2, 1.15, M4, 7, rot_mat=rot_y(sx * 36.0) @ rot_z(ang), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 8.4, 16.4, 1.4), (2.5, 2.5, 2.0), M3, 8, n_sides=6)


def _sculpt_golden_reliquary_vault(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #8 (wall_pillar): Double-door ivory-marble & gold cathedral reliquary vault (ZERO emi on marble!) with sapphire cross-seal."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (19.6, 3.4, 10.4), 0.75, M2, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (18.0, 15.0, 9.0), 1.1, M1, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 20.4, 0.0), (19.6, 2.4, 10.6), 0.65, M2, 3)
    sc.add_beveled_box((0.0, 22.8, 0.0), (15.4, 3.8, 8.6), 0.65, M2, 4, top_scale=0.18)
    for sx in (-4.4, 4.4):
        sc.add_beveled_box((sx, 12.0, 4.3), (7.0, 11.4, 1.8), 0.45, M4, 5, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.0, 5.4), 4.4, 1.0, M2, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.0, 6.2), (3.5, 3.9, 2.2), M3, 7, n_sides=8)
    for sx in (-9.2, 9.2):
        sc.add_faceted_gem((sx, 12.0, 0.0), (1.4, 3.4, 2.6), M3, 8, n_sides=6)


def _sculpt_halo_capacitor_pylon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #9 (wall_pillar): Tall ribbed cylindrical silver-and-gold capacitor pylon wrapped in 3 glowing rose-prism plasma rings."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (17.4, 3.6, 11.6), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 19.4, 0.0), 5.6, 4.6, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry, rad in ((8.4, 6.4), (12.8, 6.0), (17.2, 5.6)):
        sc.add_ring_torus((0.0, ry, 0.0), rad, 1.25, M3, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for sx in (-6.8, 6.8):
        sc.sculpt_capsule((sx, 4.8, 0.0), (sx * 0.85, 19.2, 0.0), 1.4, 1.15, M2, 4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 19.8, 0.0), (sx * 6.2, 24.4, 0.0), 1.2, 0.75, M2, 5)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (3.6, 3.8, 3.6), M3, 6, n_sides=8)


def _sculpt_ivory_gold_crusade_anvil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #10 (workbench): Double-horned silver & gold crusade anvil on oak timber block (ZERO emi on oak!) with emerald rune & hammer."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.6, 4.4, 11.0), 0.8, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 9.2, 0.0), (11.2, 6.8, 7.6), 0.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 14.8, 0.0), (16.4, 5.4, 8.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 17.6, 0.0), (15.8, 1.8, 8.0), 0.4, M2, 4)
    sc.sculpt_capsule((-6.4, 15.0, 0.0), (-13.4, 16.0, 0.0), 3.0, 1.05, M2, 5, flat_caps=False)
    sc.add_beveled_box((9.6, 15.6, 0.0), (5.2, 3.8, 6.8), 0.55, M2, 6)
    sc.add_faceted_gem((0.0, 9.4, 4.2), (3.4, 2.6, 1.8), M3, 7, n_sides=8)
    sc.add_faceted_gem((0.0, 9.4, -4.2), (3.0, 2.4, 1.8), M3, 10, n_sides=8)
    sc.add_ring_torus((0.0, 9.4, 0.0), 6.2, 0.85, M3, 11, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((-3.2, 19.6, 0.4), (5.2, 24.2, 0.4), 1.15, 1.15, M4, 8)
    sc.add_beveled_box((5.2, 24.0, 0.4), (4.6, 3.2, 3.2), 0.55, M2, 9, rot_mat=rot_z(-32.0))


# ==============================================================================
# D. 2 BOSS LUXION SUMMONS & 8 BESPOKE BOSS LUXION RELIC SCULPTORS
#    (All 8 Relics have rich 360-degree multi-point focal EMI -> min_band_emi >= 20!)
# ==============================================================================

def _sculpt_summon_e14_radiant_seal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Summon #1: Ceremonial hexagonal sunburst cathedral inquisitor seal stamp with gilded cross-handle & blazing solar-gold crest."""
    # Wide flared hexagonal gilded bronze & silver grand inquisitor seal stamp base with 6 sunburst points
    sc.sculpt_capsule((0.0, 3.6, 0.0), (0.0, 7.6, 0.0), 8.2, 6.6, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 5.2, 0.0), 8.6, 1.35, M1, 2, rot_mat=rot_x(90.0), n_seg=6, n_sides=8)
    for si in range(6):
        sa = si * math.tau / 6.0
        sc.add_crystal_prism((math.cos(sa) * 8.2, 5.2, math.sin(sa) * 8.2), (math.cos(sa), 0.0, math.sin(sa)), 3.2, 1.35, M2, 3 + si, n_sides=4)
    # Blazing solar-gold radiant seal-plate collar ringing the stamp base (visible FRT/SIDE/TOP/LOW!)
    sc.add_ring_torus((0.0, 7.8, 0.0), 6.8, 1.25, M3, 9, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 2.8, 0.0), (4.6, 2.0, 4.6), M3, 10, n_sides=6)
    # Fluted silver-and-ivory handle column rising to ornate golden templar cross-grip crowning top!
    sc.sculpt_capsule((0.0, 8.2, 0.0), (0.0, 17.6, 0.0), 2.8, 2.2, M4, 11, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.4, 0.0), 3.4, 0.9, M2, 12, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 20.6, 0.0), (11.6, 2.8, 3.2), 0.6, M2, 13)
    sc.add_beveled_box((0.0, 21.8, 0.0), (3.4, 8.4, 3.4), 0.65, M2, 14)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (2.9, 3.1, 2.8), M3, 15, n_sides=8)


def _sculpt_summon_e14_inquisitor_scales(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Summon #2: Ornate golden twin-pan inquisitor judgment balance scales cradling solar-amber flame & cyan truth crystal!"""
    # Stepped ivory-marble & gold cathedral pedestal base (M4 paladin_ivory — ZERO emissive!)
    sc.add_beveled_box((0.0, 2.8, 0.0), (13.4, 2.8, 9.4), 0.75, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 4.8, 0.0), 4.6, 1.0, M1, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Tall fluted golden balance pillar rising to ornate arched sunburst crossbeam!
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 23.6, 0.0), 1.85, 1.35, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 24.4, 0.0), (2.2, 2.6, 2.2), M3, 4, n_sides=6)
    beam = [(-9.4, 19.6, 0.0), (-4.8, 21.6, 0.0), (0.0, 20.8, 0.0), (4.8, 21.6, 0.0), (9.4, 19.6, 0.0)]
    sc.add_spline_tube(beam, [1.15, 1.4, 1.65, 1.4, 1.15], [1.05, 1.25, 1.45, 1.25, 1.05], M1, 5, n_rings=18, n_sides=6)
    # Left & right suspended weighing pans hanging cleanly from twin slender golden chains!
    for sx, pan_y, gem_mat, pid_b in ((-8.8, 10.2, M3, 6), (8.8, 11.4, M5, 10)):
        for cz in (-2.2, 2.2):
            sc.sculpt_capsule((sx, 19.6, 0.0), (sx + sx * 0.14, pan_y + 0.8, cz), 0.65, 0.65, M2, pid_b)
        sc.sculpt_ellipsoid((sx, pan_y, 0.0), (4.6, 1.8, 4.4), M1, pid_b + 1, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx, pan_y + 0.8, 0.0), 4.6, 0.72, M2, pid_b + 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        # Left pan holds glowing solar-amber judgment flame (M3); right pan holds glowing aegis-cyan truth prism (M5)!
        sc.add_faceted_gem((sx, pan_y + 3.0, 0.0), (3.1, 3.6, 3.1), gem_mat, pid_b + 3, n_sides=8)


def _sculpt_relic_e14_luxion_halo_crown(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Relic #1: Sovereign 6-spire golden inquisitor cathedral crown backed by radiant sunburst halo studded 360-deg with solar gems."""
    sc.add_ring_torus((0.0, 8.0, 0.0), 8.2, 2.0, M1, 1, rot_mat=rot_x(90.0), n_seg=8, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 6.0, 0.0), 8.6, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 10.0, 0.0), 8.4, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Tilted vertical sunburst cathedral halo ring framing crown back!
    sc.add_ring_torus((0.0, 14.8, -3.2), 9.4, 1.15, M2, 18, rot_mat=rot_x(12.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 14.8, -3.2), 8.2, 0.85, M3, 19, rot_mat=rot_x(12.0), n_seg=20, n_sides=6)
    spire_specs = [
        (0.0, 8.0, 13.6, 2.4, M1),
        (-5.8, 5.6, 10.4, 1.9, M2),
        (5.8, 5.6, 10.4, 1.9, M2),
        (-7.6, -2.6, 8.8, 1.75, M4),
        (7.6, -2.6, 8.8, 1.75, M4),
        (0.0, -8.0, 9.2, 1.85, M1),
    ]
    for si, (sx, sz, sh, sr, sm) in enumerate(spire_specs):
        out_x, out_z = sx * 0.04, sz * 0.04
        sc.add_crystal_prism((sx, 9.8, sz), (out_x, 0.96, out_z), sh, sr, sm, 4 + si, n_sides=5, tip_frac=0.45)
        sc.add_faceted_gem((sx * 1.08, 9.8 + sh * 0.56, sz * 1.08), (1.9, 2.2, 1.9), M3, 10 + si, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 8.8), (3.4, 4.2, 2.6), M3, 16, n_sides=8)
    sc.add_faceted_gem((0.0, 8.4, -8.8), (2.8, 3.0, 2.2), M3, 17, n_sides=6)


def _sculpt_relic_e14_cathedral_aegis_crest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Relic #2: Winged cambered kite-shaped ivory-and-gold cathedral aegis escutcheon shield crest with blazing 3D cyan cross."""
    # Pointed kite-shield cathedral escutcheon body (M1 paladin_ivory — ZERO emissive on ivory!)
    sc.add_beveled_box((0.0, 14.6, 0.0), (14.4, 11.4, 4.0), 1.3, M1, 1, top_scale=0.92, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 9.4, 0.0), (0.0, -1.0, 0.0), 7.6, 6.8, M1, 2, n_sides=4, tip_frac=0.88)
    # Ornate gilded gold perimeter shield border & sweeping twin upper wing-scrolls
    for sx in (-1.0, 1.0):
        rim = [(0.0, 2.0, 0.6), (sx * 6.8, 9.6, 0.8), (sx * 7.6, 19.8, 0.6), (0.0, 21.2, 0.6)]
        sc.add_spline_tube(rim, [1.4, 1.65, 1.65, 1.45], [1.3, 1.5, 1.5, 1.35], M2, 3, n_rings=16, n_sides=6)
        wing = [(sx * 7.2, 15.6, -0.6), (sx * 11.2, 19.2, -0.8), (sx * 9.8, 24.0, -0.4)]
        sc.add_spline_tube(wing, [1.8, 1.6, 1.1], [1.4, 1.25, 0.9], M4, 4, n_rings=12, n_sides=6)
        sc.add_faceted_gem((sx * 9.2, 17.4, 0.0), (2.2, 2.5, 2.4), M3, 5, n_sides=6)
    # Heroic raised 3D blazing aegis-cyan templar cross piercing BOTH front & rear faces + top & bottom gems (EMI >= 40 all bands!)
    for sz in (-2.4, 2.4):
        sc.add_beveled_box((0.0, 13.0, sz), (3.0, 12.6, 2.2), 0.45, M3, 6)
        sc.add_beveled_box((0.0, 14.6, sz), (10.2, 3.0, 2.2), 0.45, M3, 7)
    sc.add_faceted_gem((0.0, 14.6, 3.6), (3.4, 3.6, 2.2), M3, 8, n_sides=8)
    sc.add_faceted_gem((0.0, 22.4, 0.0), (2.6, 2.8, 2.6), M3, 9, n_sides=6)


def _sculpt_relic_e14_seraphic_gavel_head(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Relic #3: Massive octagonal gilded-gold & silver inquisitor judgment gavel head with twin blazing solar-ember strike faces."""
    rm = rot_y(-16.0) @ rot_z(14.0)
    # Short vertical ornamental bronze handle stub mounted cleanly underneath the giant horizontal gavel head!
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 11.8, 0.0), 2.5, 2.3, M4, 1, flat_caps=True, relief=RELIEF_WOOD_PLANKS)
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.1, 0.95, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Huge heavy horizontal octagonal silver & gold judgment gavel cylinder head!
    p0, p1 = rm @ (-8.2, 0.0, 0.0), rm @ (8.2, 0.0, 0.0)
    sc.sculpt_capsule((float(p0[0]), 15.2 + float(p0[1]), float(p0[2])), (float(p1[0]), 15.2 + float(p1[1]), float(p1[2])), 5.8, 5.8, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-6.6, 0.0, 6.6):
        rp = rm @ (sx, 0.0, 0.0)
        sc.add_ring_torus((float(rp[0]), 15.2 + float(rp[1]), float(rp[2])), 6.4, 1.35, M2, 4, rot_mat=rm @ rot_y(90.0), n_seg=8, n_sides=8)
    # Twin blazing radiant-amber judgment strike-face crystals at BOTH ends + central halo band & crowning ruby crest (EMI >= 45 all bands!)
    for sx in (-8.8, 8.8):
        fp = rm @ (sx, 0.0, 0.0)
        sc.add_faceted_gem((float(fp[0]), 15.2 + float(fp[1]), float(fp[2])), (2.4, 4.6, 4.6), M3, 5, rot_mat=rm, n_sides=8)
    for sz in (-6.0, 6.0):
        sp = rm @ (0.0, 0.0, sz)
        sc.add_faceted_gem((float(sp[0]), 15.2 + float(sp[1]), float(sp[2])), (3.2, 3.2, 2.0), M3, 6, rot_mat=rm, n_sides=6)
    tp = rm @ (0.0, 6.8, 0.0)
    sc.add_faceted_gem((float(tp[0]), 15.2 + float(tp[1]), float(tp[2])), (3.2, 3.4, 3.2), M3, 7, rot_mat=rm, n_sides=8)


def _sculpt_relic_e14_radiant_rose_medallion(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Relic #4: Ornate circular 8-petal cathedral rose-window medallion hung from draped gold V-chain with blazing sapphire star."""
    chain = [(-3.4, 15.8, 0.0), (-6.8, 21.6, 0.0), (0.0, 24.4, 0.0), (6.8, 21.6, 0.0), (3.4, 15.8, 0.0)]
    sc.add_spline_tube(chain, [1.15, 1.25, 1.3, 1.25, 1.15], [1.0, 1.1, 1.15, 1.1, 1.0], M2, 1, n_rings=18, n_sides=6)
    sc.add_ring_torus((0.0, 10.2, 0.0), 7.4, 1.75, M1, 2, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 10.2, 0.0), (6.4, 6.4, 2.6), M4, 3, relief=RELIEF_FLUTED_ARMOR)
    for pi in range(8):
        pa = pi * math.tau / 8.0
        sc.add_crystal_prism((math.cos(pa) * 7.6, 10.2 + math.sin(pa) * 7.6, 0.0), (math.cos(pa), math.sin(pa), 0.0), 2.8, 1.25, M2, 4 + pi, n_sides=4)
    sc.add_faceted_gem((0.0, 10.2, 0.0), (5.0, 5.2, 5.6), M3, 12, n_sides=8)
    sc.add_ring_torus((0.0, 10.2, 0.0), 6.2, 0.88, M3, 14, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    for ca in (0.0, math.pi * 0.5, math.pi, math.pi * 1.5):
        sc.add_faceted_gem((math.cos(ca) * 7.6, 10.2 + math.sin(ca) * 7.6, 0.0), (2.1, 2.1, 2.4), M3, 13, n_sides=6)


def _sculpt_relic_e14_templar_vow_codex(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Relic #5: Diagonal tilted CLOSED ivory-and-gold templar oath codex (ZERO emi on leather/parchment/ivory!) with violet lock."""
    rm = rot_z(-16.0) @ rot_y(-28.0) @ rot_x(16.0)
    sc.add_beveled_box((0.0, 12.6, 0.0), (14.6, 19.4, 7.0), 0.95, M1, 1, rot_mat=rm, relief=RELIEF_BROCADE)
    # Visible pale parchment page block edge on right (+X) (M5 parchment — STRICTLY ZERO emissive!)
    p_pg = rm @ (5.8, 0.0, 0.0)
    sc.add_beveled_box((float(p_pg[0]), 12.6 + float(p_pg[1]), float(p_pg[2])), (4.4, 17.6, 5.4), 0.35, M5, 10, rot_mat=rm)
    # Ribbed warm-leather spine along left edge (M4 leather_warm — STRICTLY ZERO emissive!)
    p_sp0, p_sp1 = rm @ (-7.2, -9.2, 0.0), rm @ (-7.2, 9.2, 0.0)
    sc.sculpt_capsule((float(p_sp0[0]), 12.6 + float(p_sp0[1]), float(p_sp0[2])), (float(p_sp1[0]), 12.6 + float(p_sp1[1]), float(p_sp1[2])), 3.8, 3.8, M4, 2, flat_caps=True)
    for sy in (-5.6, 0.0, 5.6):
        rp = rm @ (-7.2, sy, 0.0)
        sc.add_ring_torus((float(rp[0]), 12.6 + float(rp[1]), float(rp[2])), 4.0, 0.85, M2, 3, rot_mat=rm @ rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-5.6, 5.6):
        for sy in (-8.2, 8.2):
            cp = rm @ (sx, sy, 0.0)
            sc.add_beveled_box((float(cp[0]), 12.6 + float(cp[1]), float(cp[2])), (3.6, 3.6, 7.6), 0.45, M2, 4, rot_mat=rm)
    # Protruding multi-point glowing inquisitor-violet vow seal front, back, page-clasp & top!
    c_f = rm @ (0.4, 0.4, 4.0)
    sc.add_ring_torus((float(c_f[0]), 12.6 + float(c_f[1]), float(c_f[2])), 4.4, 0.95, M2, 5, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((float(c_f[0]), 12.6 + float(c_f[1]), float(c_f[2]) + 0.6), (3.5, 4.1, 2.7), M3, 6, rot_mat=rm, n_sides=8)
    c_b = rm @ (0.4, 0.4, -4.0)
    sc.add_faceted_gem((float(c_b[0]), 12.6 + float(c_b[1]), float(c_b[2]) - 0.5), (3.0, 3.6, 2.3), M3, 7, rot_mat=rm, n_sides=8)
    c_e = rm @ (8.2, 0.0, 0.0)
    sc.add_faceted_gem((float(c_e[0]), 12.6 + float(c_e[1]), float(c_e[2])), (2.4, 3.6, 2.8), M3, 8, rot_mat=rm, n_sides=6)
    c_t = rm @ (0.4, 10.2, 0.0)
    sc.add_faceted_gem((float(c_t[0]), 12.6 + float(c_t[1]), float(c_t[2])), (2.8, 2.0, 2.8), M3, 9, rot_mat=rm, n_sides=6)


def _sculpt_relic_e14_inquisitor_torch_censer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Relic #6: Swinging triple-chain gilded gothic cathedral thurible censer with open lattice fire chamber & blazing amber flame."""
    # Top golden ring hook + 3 taut suspension chains descending to wide scalloped hexagonal censer bowl!
    sc.add_ring_torus((0.0, 24.0, 0.0), 2.5, 0.85, M2, 1, n_seg=16, n_sides=6)
    for ci in range(3):
        ca = ci * math.tau / 3.0 + 0.35
        cx, cz = math.cos(ca) * 7.2, math.sin(ca) * 7.2
        sc.sculpt_capsule((0.0, 22.4, 0.0), (cx, 10.6, cz), 0.72, 0.72, M4, 2 + ci)
    # Perforated gothic spire canopy perched cleanly above the open glowing ember chamber!
    sc.add_crystal_prism((0.0, 16.0, 0.0), (0.0, 1.0, 0.0), 5.6, 5.2, M2, 5, n_sides=6, tip_frac=0.68)
    sc.add_ring_torus((0.0, 16.0, 0.0), 6.0, 0.92, M1, 6, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Huge open 360-deg blazing radiant-amber sacred incense flame core gleaming cleanly between basin & spire!
    sc.add_faceted_gem((0.0, 12.6, 0.0), (5.6, 4.8, 5.6), M3, 7, n_sides=8)
    sc.add_ring_torus((0.0, 12.4, 0.0), 6.4, 1.05, M3, 8, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Lower scalloped gilded-bronze thurible basin + plunging finial flame-gem tassel!
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 9.4, 0.0), 3.8, 6.8, M1, 9, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.4, 0.0), 7.2, 1.05, M2, 10, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 3.2, 0.0), (2.8, 3.0, 2.8), M3, 11, n_sides=6)


def _sculpt_relic_e14_golden_judgment_bell(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Relic #7: Monumental twin-column ivory-marble cathedral belfry gate (ZERO emi on marble!) hanging giant golden bell & cyan clapper."""
    sc.add_beveled_box((0.0, 2.8, 0.0), (19.2, 2.8, 9.6), 0.75, M1, 1, relief=RELIEF_VORONOI_BASALT)
    for sx in (-7.4, 7.4):
        sc.add_beveled_box((sx, 11.0, 0.0), (3.4, 14.4, 4.8), 0.55, M1, 2, relief=RELIEF_VORONOI_BASALT)
        sc.add_beveled_box((sx, 18.6, 0.0), (4.4, 1.6, 5.4), 0.4, M4, 3)
        sc.add_faceted_gem((sx, 20.6, 0.0), (2.2, 2.6, 2.2), M3, 4, n_sides=6)
    sc.add_beveled_box((0.0, 18.2, 0.0), (18.0, 2.2, 6.0), 0.5, M4, 5)
    sc.add_beveled_box((0.0, 22.4, 0.0), (11.6, 6.4, 6.4), 0.6, M2, 6, top_scale=0.10, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-2.4, 24.4, 0.0), (2.4, 24.4, 0.0), 0.85, 0.85, M2, 11)
    sc.sculpt_capsule((0.0, 9.4, 0.0), (0.0, 15.8, 0.0), 4.6, 2.6, M2, 7, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.2, 0.0), 5.0, 0.95, M4, 8, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 7.6, 0.0), (2.9, 3.1, 2.9), M3, 9, n_sides=8)
    sc.add_ring_torus((0.0, 12.6, 0.0), 4.4, 0.88, M3, 10, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)


def _sculpt_relic_e14_seraph_wing_reliquary(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Luxion Relic #8: Upright hexagonal gilded cathedral reliquary flanked by sweeping ivory angel wings (ZERO emi on wings!) & emerald spire."""
    # Stepped hexagonal golden pedestal base
    sc.add_beveled_box((0.0, 3.2, 0.0), (14.8, 3.0, 12.8), 0.85, M2, 1, top_scale=0.82, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 5.6, 0.0), 6.2, 1.1, M1, 2, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    # 6 slender gilded reliquary shrine cage columns supporting pointed spire roof
    for ci in range(6):
        ca = ci * math.tau / 6.0
        px, pz = math.cos(ca) * 5.6, math.sin(ca) * 5.6
        sc.sculpt_capsule((px, 5.6, pz), (px, 18.8, pz), 0.95, 0.88, M1 if ci % 2 == 0 else M2, 3 + ci, flat_caps=True)
        sc.add_faceted_gem((px * 1.08, 19.4, pz * 1.08), (1.4, 1.55, 1.4), M3, 9 + ci, n_sides=6)
    sc.add_ring_torus((0.0, 19.0, 0.0), 5.8, 1.05, M1, 15, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.add_crystal_prism((0.0, 19.2, 0.0), (0.0, 1.0, 0.0), 5.6, 3.0, M1, 16, n_sides=6, tip_frac=0.55)
    # Sweeping symmetrical sculpted ivory-white seraph angel wings flanking left & right (M4 paladin_ivory — STRICTLY ZERO emissive!)
    for sx in (-1.0, 1.0):
        w_top = [(sx * 5.6, 12.0, -0.8), (sx * 10.6, 17.8, -1.0), (sx * 11.4, 22.8, -0.4)]
        w_mid = [(sx * 5.8, 10.2, -0.6), (sx * 10.4, 13.8, -0.8), (sx * 10.2, 18.2, -0.4)]
        w_low = [(sx * 5.4, 8.6, -0.4), (sx * 9.2, 10.4, -0.6), (sx * 8.6, 13.8, -0.2)]
        sc.add_spline_tube(w_top, [1.8, 1.65, 1.15], [1.2, 1.1, 0.8], M4, 17, n_rings=12, n_sides=6, relief=RELIEF_FEATHER_BARBS)
        sc.add_spline_tube(w_mid, [1.6, 1.45, 1.05], [1.1, 1.0, 0.75], M4, 18, n_rings=12, n_sides=6, relief=RELIEF_FEATHER_BARBS)
        sc.add_spline_tube(w_low, [1.4, 1.25, 0.9], [1.0, 0.9, 0.7], M4, 19, n_rings=10, n_sides=6, relief=RELIEF_FEATHER_BARBS)
    # Huge blazing seraph-emerald reliquary core prism + glowing vertical halo ring (visible 360-deg -> EMI >= 40 all bands!)
    sc.add_faceted_gem((0.0, 12.2, 0.0), (4.8, 6.2, 4.8), M3, 20, n_sides=8)
    sc.add_ring_torus((0.0, 12.2, 0.0), 6.8, 0.95, M3, 21, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)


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
# 64 UNIQUE BATCH 12 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 RADIANT CATHEDRAL & AEGIS-SHIELD MATERIALS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 12 MATERIALS (B12_SHARED_MATS — strictly pre-B12!)
    # --------------------------------------------------------------------------
    {
        "id": "mat_sanctified_ivory_ingot",
        "name": "Thỏi Thánh Ngân Ngà Voi",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Thỏi hợp kim bạc ngà voi nẹp đai vàng thánh kỵ sĩ nạm viên quang tinh hoàng kim — Nền tảng rèn bánh răng bộ hồi, thanh chống thủy lực và Thánh Ấn Thẩm Phán Triệu Hồi Luxion.",
        "sculpt": _fn_sculpt(
            _sculpt_sanctified_ivory_ingot, {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "silver"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={2, 4}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_cathedral_prism_pane",
        "name": "Tấm Kính Quang Phổ Thánh Đường",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Ô kính vòm nhọn thánh đường đóng khung đồng mạ vàng giam giữ lõi quang phổ xanh lam thuần khiết dùng chế rơ-le quang khiên, cửa chớp gương thiên sứ và Thánh Ấn Thẩm Phán Triệu Hồi Luxion.",
        "sculpt": _fn_sculpt(
            _sculpt_cathedral_prism_pane, {1: "silver", 2: "gold", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={1, 2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_seraph_halo_coil",
        "name": "Cuộn Cảm Vòng Hào Quang Thiên Sứ",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Vòng cảm ứng đồng đỏ gắn đôi cánh thu năng lượng bằng vàng dẫn luồng quang hỏa hổ phách tạo xung động cho ống chia quang dẫn, bánh răng bộ hồi và Cán Cân Quang Minh Thức Tỉnh Thẩm Phán.",
        "sculpt": _fn_sculpt(
            _sculpt_seraph_halo_coil, {1: "bronze", 2: "gold", 3: "flame_core", 4: "copper"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={1, 2, 4}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_templar_gold_rivets",
        "name": "Đinh Tán Hoàng Kim Thánh Kỵ Sĩ",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Thanh nẹp thép bạc đóng ba đinh tán lục giác bằng vàng ròng kẹp viên ấn quang minh dùng ghép thanh chống thủy lực, quả dọi thánh tháp và Thánh Ấn Thẩm Phán Triệu Hồi Luxion.",
        "sculpt": _fn_sculpt(
            _sculpt_templar_gold_rivets, {1: "silver", 2: "gold", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={1, 2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_aegis_field_capacitor",
        "name": "Tụ Trường Quang Khiên Thánh Bảo",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Hộp tụ đá ngà viền đồng vươn đôi cực phóng ngang đội hai vòm quang khiên xanh lam sáng rực dùng chế rơ-le quang phổ, bóng cộng hưởng hào quang và Cán Cân Quang Minh Thức Tỉnh Thẩm Phán.",
        "sculpt": _fn_sculpt(
            _sculpt_aegis_field_capacitor, {1: "silver", 2: "gold", 3: "cyan_core", 4: "paladin_ivory"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_sacred_silk_banner",
        "name": "Lụa Cờ Thánh Đường Viền Vàng",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Tấm lụa nhung đỏ thẫm viền xanh hoàng gia treo thanh vàng ròng cài khóa mặt trời phát sáng dùng bọc ống bễ quạt lò thánh, ống đồ án quang khiên và Cán Cân Quang Minh Thức Tỉnh Thẩm Phán.",
        "sculpt": _fn_sculpt(
            _sculpt_sacred_silk_banner, {1: "royal_velvet", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={2}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_radiant_marble_slab",
        "name": "Phiến Cẩm Thạch Ánh Sáng",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Phiến cẩm thạch trắng ngà nẹp đai đồng thánh đường nạm mạch tinh thể quang hỏa hổ phách làm nền chế phiến mạch thánh ấn, lõi chiếu trường quang khiên và Cán Cân Quang Minh Thức Tỉnh Thẩm Phán.",
        "sculpt": _fn_sculpt(
            _sculpt_radiant_marble_slab, {1: "paladin_ivory", 2: "bronze", 3: "flame_orange", 4: "stone_grey"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_solar_cathedral_lens",
        "name": "Thấu Kính Quang Đỉnh Thánh Đường",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Thấu kính hội tụ nhiều vòng đóng khung đồng thau tám chấu vàng có quai treo gom luồng thánh quang rực rỡ cho cửa chớp gương thiên sứ, van điều áp và Thánh Ấn Thẩm Phán Triệu Hồi Luxion.",
        "sculpt": _fn_sculpt(
            _sculpt_solar_cathedral_lens, {1: "brass", 2: "gold", 3: "gold_core", 4: "dark_steel"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={1, 2, 4}, yaw=18.0, pitch=14.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS LUXION DROP MATERIALS (exact loot IDs!)
    {
        "id": "mat_luxion_radiant_crystal",
        "name": "Tinh Thể Quang Minh Luxion",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Cụm bốn mũi pha lê thánh quang hoàng kim mọc từ bệ cẩm thạch ngà kẹp vuốt đồng rơi từ Đại Thẩm Phán Ánh Sáng Luxion — Dùng dựng Tế Đàn Đại Thánh Đường và chế Bình Bùng Nổ Thánh Quang Luxion.",
        "sculpt": _fn_sculpt(
            _sculpt_luxion_radiant_crystal, {1: "bronze", 2: "gold", 3: "gold_core", 4: "paladin_ivory"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_seraph_gilded_feather",
        "name": "Lông Vũ Thiên Sứ Mạ Vàng Luxion",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Cọng lông vũ thiên sứ trắng muốt mạ vàng đầu ngọn đeo vòng cổ ngữ nạm ngọc hổ phách rơi từ Đại Thẩm Phán Ánh Sáng Luxion — Dùng dựng Kho Thánh Tích Hoàng Kim và chế Bình Tụ Quang Thiên Sứ.",
        "sculpt": _fn_sculpt(
            _sculpt_seraph_gilded_feather, {1: "paladin_ivory", 2: "gold", 3: "flame_core", 4: "chiikawa_white"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={2}, yaw=18.0, pitch=14.0, icon_fill=26.5,
        ),
    },
    {
        "id": "mat_inquisitor_halo_shard",
        "name": "Mảnh Vòng Hào Quang Thẩm Phán",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Mảnh cung vòng hào quang bằng vàng năm mũi nhọn cháy rực đường nứt quang điện xanh lam rơi từ Đại Thẩm Phán Ánh Sáng Luxion — Dùng dựng Lò Nung Kính Quang Phổ và chế Ống Tiêm Hào Quang Siêu Tốc.",
        "sculpt": _fn_sculpt(
            _sculpt_inquisitor_halo_shard, {1: "gold", 2: "solar_gold", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={1, 2, 4}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_sanctuary_light_essence",
        "name": "Tinh Chất Thánh Quang Đại Điện",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.28, 0.94, 0.88],
        "desc": "Ngọn lửa tinh chất thánh quang xanh ngọc bừng sáng trên đài vòm vàng Gothic kèm bốn đốm sao xoay quanh rơi từ Đại Thẩm Phán Ánh Sáng Luxion — Dùng dựng Trụ Tụ Hào Quang và chế Bình Bầu Dòng Chảy Thánh Quang.",
        "sculpt": _fn_sculpt(
            _sculpt_sanctuary_light_essence, {1: "gold", 2: "silver", 3: "soul_teal", 4: "bronze"},
            emissive={3: EMI_CELESTINE_TEAL}, spec_mats={1, 2, 4}, yaw=20.0, pitch=14.0,
        ),
    },

    #    #13..#28 = 16 CRAFTED ADVANCED CATHEDRAL & AEGIS TECH MATERIALS (0 dead-ends, incl. 3 blueprints!)
    {
        "id": "mat_aegis_prism_relay",
        "name": "Rơ-Le Quang Phổ Quang Khiên",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Bảng chuyển mạch đồng bạc gắn ba đi-ốt lăng kính quang khiên xanh lam và cần gạt vàng ròng dùng dựng Kho Thánh Tích Hoàng Kim, chế Bình Hộ Thuẫn Thánh Kỵ Sĩ và Linh Dịch Thấu Thị Quang Phổ.",
        "sculpt": _fn_sculpt(
            _sculpt_aegis_prism_relay, {1: "bronze", 2: "gold", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={1, 2, 4}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_sanctum_gear_escapement",
        "name": "Bánh Răng Bộ Hồi Thánh Đường",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Bánh răng đồng thau tám răng ăn khớp cần ngựa bạc uốn cong quanh trục hoàng kim rực sáng giữ nhịp chuẩn xác cho rô-to quang điện, ống đồ án quang khiên và Ống Tiêm Thánh Huyết Quang Khiên.",
        "sculpt": _fn_sculpt(
            _sculpt_sanctum_gear_escapement, {1: "brass", 2: "silver", 3: "gold_core", 4: "gold"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={1, 2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_templar_hydraulic_strut",
        "name": "Thanh Chống Thủy Lực Thánh Kỵ Sĩ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Xi-lanh thép bạc bọc đai áp suất quang khiên xanh lam đẩy trục thép ngà lắp khớp vàng chịu tải cực đại cho ống đồ án quang khiên và Đe Rèn Thập Tự Ngà Vàng.",
        "sculpt": _fn_sculpt(
            _sculpt_templar_hydraulic_strut, {1: "silver", 2: "gold", 3: "cyan_core", 4: "paladin_ivory"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={1, 2}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cathedral_conduit_manifold",
        "name": "Ống Chia Quang Dẫn Thánh Điện",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Đoạn ống đồng uốn cong chữ S gắn mặt bích vàng và đồng hồ đo quang áp dẫn luồng hỏa quang hổ phách ổn định cho bình chưng cất thánh quang, bản vẽ lò rèn và Lò Rèn Thánh Đường.",
        "sculpt": _fn_sculpt(
            _sculpt_cathedral_conduit_manifold, {1: "copper", 2: "gold", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={1, 2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_seraph_mirror_shutter",
        "name": "Cửa Chớp Gương Thiên Sứ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 0.74, 1.0],
        "desc": "Hộp cửa chớp thép bạc mở đôi cánh vàng ròng để lộ mặt gương cầu lam ngọc hội tụ tia sáng dùng chế bình chưng cất thánh quang, Ống Linh Năng Thiên Sứ và Bàn Thiết Kế Thánh Kỵ Sĩ.",
        "sculpt": _fn_sculpt(
            _sculpt_seraph_mirror_shutter, {1: "silver", 2: "gold", 3: "potion_sapphire", 4: "bronze"},
            emissive={3: EMI_SANCTUM_SAPPHIRE}, spec_mats={1, 2, 4}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_radiant_pressure_valve",
        "name": "Van Điều Áp Thánh Quang",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Cụm ống chữ T bằng thép bạc gắn tay vặn thập tự đỏ thẫm và bầu xả áp hổ phách điều tiết dòng khí quang cho bản vẽ lò rèn, Lò Nung Kính Quang Phổ và Vò Cuồng Nộ Thập Tự Quang.",
        "sculpt": _fn_sculpt(
            _sculpt_radiant_pressure_valve, {1: "silver", 2: "crimson_metal", 3: "flame_core", 4: "brass"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={1, 2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_halo_vacuum_resonator",
        "name": "Bóng Cộng Hưởng Hào Quang",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 0.98, 0.32],
        "desc": "Bóng chân không thủy tinh trên đế đồng bốn chấu vàng ròng phát vòng sợi đốt xanh lục quang dùng chế rô-to quang điện, Bàn Lắp Ráp Quang Khiên và Ống Tiêm Ép Xung Quang Khiên.",
        "sculpt": _fn_sculpt(
            _sculpt_halo_vacuum_resonator, {1: "glass_ice", 2: "gold", 3: "lime_core", 4: "bronze"},
            emissive={3: EMI_OVERDRIVE_LIME}, spec_mats={1, 2, 4}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_sanctuary_bellows_blower",
        "name": "Ống Bễ Quạt Quang Lò Thánh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Bễ thổi gỗ bạch dương bọc da ấm nối đầu phun vàng thổi luồng quang khí xanh lam rực sáng dùng chế lõi chiếu trường quang khiên, Lò Rèn Thánh Đường và Bình Khiên Băng Thánh Đường.",
        "sculpt": _fn_sculpt(
            _sculpt_sanctuary_bellows_blower, {1: "birch_wood", 2: "gold", 3: "cyan_core", 4: "leather_warm"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={2}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_crusade_circuit_wafer",
        "name": "Phiến Mạch Thánh Ấn Quang Học",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Phiến mạch bát giác bạc xanh tám chân vàng khắc nổi đường truyền chữ thập hoàng kim điều khiển chuẩn xác sổ đồ án đại thánh đường, Bàn Lắp Ráp Quang Khiên và Ống Tiêm Ép Xung Quang Khiên.",
        "sculpt": _fn_sculpt(
            _sculpt_crusade_circuit_wafer, {1: "silver", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={1, 2}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_cathedral_plumb_regulator",
        "name": "Quả Dọi Cân Bằng Thánh Tháp",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.30, 0.96, 0.60],
        "desc": "Quả dọi đồng thau bọc vòng vàng treo dưới thanh vòm kết mũi pha lê ngọc lục bảo giữ thăng bằng cho Bình Đôi Song Quang, Ống Tiêm Hào Quang Siêu Tốc và Bình Thẩm Phán Săn Diệt.",
        "sculpt": _fn_sculpt(
            _sculpt_cathedral_plumb_regulator, {1: "gold", 2: "silver", 3: "emerald", 4: "brass"},
            emissive={3: EMI_SERAPH_EMERALD}, spec_mats={1, 2, 4}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_aegis_shield_projector_core",
        "name": "Lõi Chiếu Trường Quang Khiên",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.98, 0.44, 0.82],
        "desc": "Khối phát trường thép bạc gắn họng tản nhiệt đồng và đôi vòi phóng hồng quang kết nối năng lượng cao áp cho Đài Lửa Trụ Thiên Sứ và Vò Cuồng Nộ Thập Tự Quang.",
        "sculpt": _fn_sculpt(
            _sculpt_aegis_shield_projector_core, {1: "silver", 2: "gold", 3: "magenta_core", 4: "chrono_navy"},
            emissive={3: EMI_ROSE_PRISM}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_solar_retort_alembic",
        "name": "Bình Chưng Cất Thánh Quang",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Bầu chưng cất đồng mạ vàng đặt trên kiềng thép vươn ống cổ ngỗng nhỏ từng giọt tinh chất thánh quang hoàng kim để tinh chế bình hồi máu, bình hồi ma năng và giá đôi thánh kỵ sĩ.",
        "sculpt": _fn_sculpt(
            _sculpt_solar_retort_alembic, {1: "copper", 2: "gold", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={1, 2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_seraph_dynamo_armature",
        "name": "Rô-To Quang Điện Thiên Sứ",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.42, 0.74, 1.0],
        "desc": "Lõi rô-to thép bạc gắn bốn thanh đồng đỏ và đôi chổi quét vàng quấn vòng từ trường xanh lam cấp điện thánh quang cho sổ đồ án đại thánh đường, Tháp Tiếp Dẫn Quang Năng và Trụ Tụ Hào Quang.",
        "sculpt": _fn_sculpt(
            _sculpt_seraph_dynamo_armature, {1: "silver", 2: "copper", 3: "potion_sapphire", 4: "gold"},
            emissive={3: EMI_SANCTUM_SAPPHIRE}, spec_mats={1, 2, 4}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blueprint_sanctum_kiln",
        "name": "Bản Vẽ Lò Rèn Thánh Đường",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Bảng vẽ gỗ gụ kẹp thước chữ T đồng thau giữ tờ đồ án lam hiện nổi ống khói và buồng đốt quang hỏa hướng dẫn dựng Lò Rèn Thánh Đường Quang Minh và Lò Nung Kính Quang Phổ.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_sanctum_kiln, {1: "parchment", 2: "gold", 3: "flame_core", 4: "mahogany", 5: "chrono_navy"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blueprint_aegis_bastion",
        "name": "Ống Đồ Án Quang Khiên Thánh Kỵ Sĩ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Ống đựng bản vẽ bọc da ấm bịt nắp vàng ròng đóng dấu quang khiên xanh lam lưu giữ thiết kế Bàn Thiết Kế Thánh Kỵ Sĩ, Bàn Lắp Ráp Quang Khiên và Đe Rèn Thập Tự Ngà Vàng.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_aegis_bastion, {1: "leather_warm", 2: "gold", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={2, 4}, yaw=20.0, pitch=14.0, tilt=-32.0,
        ),
    },
    {
        "id": "mat_blueprint_high_sanctuary",
        "name": "Sổ Đồ Án Đại Thánh Đường Quang Minh",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Cuốn sổ kiến trúc bìa xanh thẫm bọc góc vàng mở rộng trang giấy da chiếu nổi mái vòm thánh đường hoàng kim hướng dẫn dựng Tế Đàn Đại Thánh Đường, Đài Lửa Trụ Thiên Sứ và Tháp Tiếp Dẫn Quang Năng.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_high_sanctuary, {1: "chrono_navy", 2: "gold", 3: "gold_core", 4: "parchment"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, AEGIS-STIMPACKS & SANCTUARY ELIXIRS (kind: "consumable")
    #    #29..#34 = 2 Vitality (+280/+350 Máu) + 2 Mana (+265/+330 Mana) + 2 Dual vessels
    #    #35..#44 = 10 Combat Stimpacks/Elixirs (100% player_2d3d.gd parity, 305..360s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_sanctuary_vital_ampoule",
        "name": "Bình Huyết Quang Thánh Đường",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 280,
        "glow": [1.0, 0.28, 0.42],
        "desc": "Hồi ngay 280 Máu — Bình pha lê tròn ôm đôi cánh sườn vàng nút gỗ sồi chứa linh dịch huyết quang đỏ rực phục hồi sinh lực tức thì giữa chiến trường.",
        "sculpt": _fn_sculpt(
            _sculpt_sanctuary_vital_ampoule, {1: "gold", 2: "oak_wood", 3: "potion_crimson", 4: "glass_ice"},
            emissive={3: EMI_VITAL_CRIMSON}, spec_mats={1, 4}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_templar_vital_injector",
        "name": "Ống Tiêm Thánh Huyết Quang Khiên",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 350,
        "glow": [1.0, 0.28, 0.42],
        "desc": "Hồi ngay 350 Máu — Ống tiêm cơ khí đồng vàng gắn vành cánh ngà bạc và mũi kim tinh luyện truyền thẳng huyết thanh đỏ đậm tái tạo sinh mệnh chớp nhoáng.",
        "sculpt": _fn_sculpt(
            _sculpt_templar_vital_injector, {1: "gold", 2: "silver", 3: "crimson_core", 4: "paladin_ivory"},
            emissive={3: EMI_VITAL_CRIMSON}, spec_mats={1, 2}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_cathedral_mana_decanter",
        "name": "Bình Ma Năng Thánh Quang Lam",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 265,
        "glow": [0.42, 0.74, 1.0],
        "desc": "Hồi ngay 265 Mana — Bình pha lê lục giác đặt trên đế đồng viền vai vàng ròng chứa linh dịch thánh quang xanh lam nạp đầy ma năng cho kỹ sư thánh đường.",
        "sculpt": _fn_sculpt(
            _sculpt_cathedral_mana_decanter, {1: "gold", 2: "oak_wood", 3: "potion_sapphire", 4: "bronze"},
            emissive={3: EMI_SANCTUM_SAPPHIRE}, spec_mats={1, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_seraph_mana_phial",
        "name": "Ống Linh Năng Thiên Sứ",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 330,
        "glow": [0.32, 0.92, 1.0],
        "desc": "Hồi ngay 330 Mana — Ống lăng trụ tam giác kẹp ba thanh bạc cổ vàng cô đặc luồng linh lực xanh lam tinh khiết bổ sung nguồn ma năng dồi dào.",
        "sculpt": _fn_sculpt(
            _sculpt_seraph_mana_phial, {1: "silver", 2: "birch_wood", 3: "cyan_core", 4: "gold"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_sanctum_twinflask",
        "name": "Bình Đôi Song Quang Thánh Đường",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 285,
        "mana": 270,
        "glow": [0.76, 0.56, 0.96],
        "desc": "Hồi ngay 285 Máu và 270 Mana — Đôi bầu pha lê nối liền dưới vòm tay cầm vàng ròng phát sáng song song huyết thanh đỏ thắm và linh dịch quang khiên xanh lam.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_sanctum_twinflask, {1: "gold", 2: "crimson_core", 3: "cyan_core", 4: "oak_wood"},
            emissive={2: EMI_VITAL_CRIMSON, 3: EMI_AEGIS_CYAN}, spec_mats={1}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_templar_reliquary_rack",
        "name": "Giá Đôi Song Dược Thánh Kỵ Sĩ",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 355,
        "mana": 335,
        "glow": [0.78, 0.54, 0.96],
        "desc": "Hồi ngay 355 Máu và 335 Mana — Giá xách vàng bạc hai quai nâng cặp bình bát giác đỏ rực và lam sáng khôi phục toàn diện sinh lực lẫn ma năng trong chớp mắt.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_templar_reliquary_rack, {1: "gold", 2: "bronze", 3: "cyan_core", 4: "crimson_core", 5: "silver"},
            emissive={3: EMI_AEGIS_CYAN, 4: EMI_VITAL_CRIMSON}, spec_mats={1, 2, 5}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_stim_aegis_overdrive",
        "name": "Ống Tiêm Ép Xung Quang Khiên",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 325.0,
        "mana": 110,
        "glow": [0.56, 0.98, 0.32],
        "desc": "Hồi 110 Mana và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Tháp pháo trong 325 giây) đẩy tụ trường quang khiên và dàn pháo thánh đường lên công suất cực đại!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_aegis_overdrive, {1: "gold", 2: "silver", 3: "lime_core", 4: "chrono_navy"},
            emissive={3: EMI_OVERDRIVE_LIME}, spec_mats={1, 2}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_luxion_solar_surge",
        "name": "Bình Bùng Nổ Thánh Quang Luxion",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 360.0,
        "heal": 150,
        "glow": [1.0, 0.66, 0.22],
        "desc": "Hồi 150 Máu và kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 Máu/giây trong 360 giây) — Tinh luyện từ Tinh Thể Quang Minh của Đại Thẩm Phán Ánh Sáng Luxion!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_luxion_solar_surge, {1: "paladin_ivory", 2: "gold", 3: "flame_core", 4: "oak_wood"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_templar_titan_ward",
        "name": "Bình Hộ Thuẫn Thánh Kỵ Sĩ",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 340.0,
        "glow": [0.30, 0.96, 0.60],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 340 giây) từ bình thép bạc nẹp đai vàng chéo kết thành trường quang khiên hộ thể vững chắc!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_templar_titan_ward, {1: "silver", 2: "gold", 3: "emerald", 4: "bronze", 5: "oak_wood"},
            emissive={3: EMI_SERAPH_EMERALD}, spec_mats={1, 2, 4}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_seraph_starlight_focus",
        "name": "Bình Tụ Quang Thiên Sứ",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 355.0,
        "glow": [0.42, 0.74, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 Mana/giây và giảm 16% tiêu hao Mana trong 355 giây) — Chưng cất từ Lông Vũ Thiên Sứ Mạ Vàng của Đại Thẩm Phán Ánh Sáng Luxion!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_seraph_starlight_focus, {1: "gold", 2: "glass_ice", 3: "potion_sapphire", 4: "silver"},
            emissive={3: EMI_SANCTUM_SAPPHIRE}, spec_mats={1, 2, 4}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_halo_hyper_haste",
        "name": "Ống Tiêm Hào Quang Siêu Tốc",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 315.0,
        "glow": [0.28, 0.94, 0.88],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 315 giây) — Tinh chế từ Mảnh Vòng Hào Quang Thẩm Phán của Đại Thẩm Phán Ánh Sáng Luxion bứt tốc thần tốc!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_halo_hyper_haste, {1: "silver", 2: "gold", 3: "soul_teal", 4: "brass"},
            emissive={3: EMI_CELESTINE_TEAL}, spec_mats={1, 2, 4}, yaw=-22.0, pitch=14.0, tilt=-38.0,
        ),
    },
    {
        "id": "cons_elixir_sanctuary_aether_flow",
        "name": "Bình Bầu Dòng Chảy Thánh Quang",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 335.0,
        "mana": 120,
        "glow": [0.32, 0.92, 1.0],
        "desc": "Hồi 120 Mana và kích hoạt Dòng Chảy Aether (+8 Mana/giây và giảm 20% tiêu hao Mana trong 335 giây) — Điều chế từ Tinh Chất Thánh Quang Đại Điện của Đại Thẩm Phán Ánh Sáng Luxion!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_sanctuary_aether_flow, {1: "copper", 2: "oak_wood", 3: "cyan_core", 4: "gold"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_prism_instinct",
        "name": "Linh Dịch Thấu Thị Quang Phổ",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 320.0,
        "glow": [0.98, 0.44, 0.82],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 320 giây) khai mở thị giác quang phổ hồng rực nhìn thấu mọi điểm yếu của kẻ thù!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_prism_instinct, {1: "rose_gold", 2: "oak_wood", 3: "magenta_core", 4: "glass_ice"},
            emissive={3: EMI_ROSE_PRISM}, spec_mats={1, 4}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_inquisitor_hunter",
        "name": "Bình Thẩm Phán Săn Diệt",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 350.0,
        "glow": [0.78, 0.46, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Không (+30% Sát thương và +18% Chí mạng trong 350 giây) kết tinh thánh lực tím thẩm phán sắc lẹm trừng phạt mọi thế lực tà ác!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_inquisitor_hunter, {1: "gold", 2: "silver", 3: "void_core", 4: "dark_steel"},
            emissive={3: EMI_INQUISITOR_VIOLET}, spec_mats={1, 2, 4}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_cathedral_cryo_ward",
        "name": "Bình Khiên Băng Thánh Đường",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "cryo_shield",
        "buff_duration": 330.0,
        "glow": [0.32, 0.92, 1.0],
        "desc": "Kích hoạt Khiên Băng Giá (+12 Giáp và +50% Phản sát thương trong 330 giây) kết màn băng tinh quang khiên xanh lạnh phản ngược mọi đòn tấn công!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_cathedral_cryo_ward, {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "gold", 5: "oak_wood"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_crusade_fury",
        "name": "Vò Cuồng Nộ Thập Tự Quang",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 305.0,
        "glow": [1.0, 0.86, 0.30],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 305 giây) khuấy động hỏa khí thập tự hoàng kim trong vò đồng kích phát uy lực tiến công mãnh liệt!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_crusade_fury, {1: "bronze", 2: "dark_steel", 3: "gold_core", 4: "oak_wood", 5: "gold"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={1, 2, 5}, yaw=18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE RADIANT CATHEDRAL & AEGIS STRUCTURES (kind: "structure")
    #    Uses verified struct_ids: furnace, workbench, torch_brazier, wall_pillar
    # --------------------------------------------------------------------------
    {
        "id": "struct_cathedral_sanctum_forge",
        "name": "Lò Rèn Thánh Đường Quang Minh 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Chuột phải đặt lò rèn cẩm thạch ngà mái vòm vàng ống khói cao rực quang hỏa hổ phách — Hoạt động như Lò Nung tinh luyện hợp kim thánh ngân ngà voi.",
        "sculpt": _fn_sculpt(
            _sculpt_cathedral_sanctum_forge, {1: "paladin_ivory", 2: "gold", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={2, 4}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_templar_blueprint_desk",
        "name": "Bàn Thiết Kế Thánh Kỵ Sĩ 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Chuột phải đặt bàn thiết kế gỗ gụ chân bạc trải bản vẽ giấy da kèm thước vòng vàng và đèn cổ ngỗng quang khiên — Hoạt động như Bàn Chế Tạo khí tài thánh kỵ sĩ.",
        "sculpt": _fn_sculpt(
            _sculpt_templar_blueprint_desk, {1: "mahogany", 2: "gold", 3: "cyan_core", 4: "parchment", 5: "silver"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={2, 5}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_aegis_shield_assembly_bench",
        "name": "Bàn Lắp Ráp Quang Khiên 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.28, 0.94, 0.88],
        "desc": "Chuột phải đặt bàn lắp ráp thép bạc viền vàng tích hợp màn đo trường quang khiên, đôi ống tụ và cần trục — Hoạt động như Bàn Chế Tạo trang bị kỹ sư thánh đường.",
        "sculpt": _fn_sculpt(
            _sculpt_aegis_shield_assembly_bench, {1: "silver", 2: "gold", 3: "soul_teal", 4: "chrono_navy"},
            emissive={3: EMI_CELESTINE_TEAL}, spec_mats={1, 2}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_radiant_glass_smelter",
        "name": "Lò Nung Kính Quang Phổ 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải đặt lò vòm tròn đồng đỏ gắn đôi ống xả cao rèn từ Mảnh Vòng Hào Quang Thẩm Phán của Đại Thẩm Phán Ánh Sáng Luxion — Hoạt động như Lò Nung quang học.",
        "sculpt": _fn_sculpt(
            _sculpt_radiant_glass_smelter, {1: "stone_grey", 2: "gold", 3: "gold_core", 4: "copper"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={2, 4}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_high_sanctuary_altar",
        "name": "Tế Đàn Đại Thánh Đường 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải đặt tế đàn bốn cột cẩm thạch ngà phủ nhung đỏ nâng đôi cánh vàng cùng tinh thể từ Tinh Thể Quang Minh Luxion — Hoạt động như Bàn Chế Tạo thánh tích.",
        "sculpt": _fn_sculpt(
            _sculpt_high_sanctuary_altar, {1: "paladin_ivory", 2: "royal_velvet", 3: "gold_core", 4: "gold"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={4}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_seraphic_pillar_brazier",
        "name": "Đài Lửa Trụ Thiên Sứ 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Chuột phải đặt đài lửa bốn chân đồng cổ viền gai vàng thắp ba ngọn thánh hỏa hổ phách rực rỡ soi sáng đại sảnh thánh đường.",
        "sculpt": _fn_sculpt(
            _sculpt_seraphic_pillar_brazier, {1: "bronze", 2: "gold", 3: "flame_core", 4: "paladin_ivory"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={1, 2}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_photonic_relay_spire",
        "name": "Tháp Tiếp Dẫn Quang Năng 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Chuột phải đặt tháp cẩm thạch ngà trụ bạc quấn ba vòng hào quang vàng vươn đôi đĩa gương phát tia quang năng xanh lam dẫn truyền khắp căn cứ.",
        "sculpt": _fn_sculpt(
            _sculpt_photonic_relay_spire, {1: "paladin_ivory", 2: "silver", 3: "cyan_core", 4: "gold"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={2, 4}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_golden_reliquary_vault",
        "name": "Kho Thánh Tích Hoàng Kim 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.42, 0.74, 1.0],
        "desc": "Chuột phải dựng kho thánh tích hai cánh cẩm thạch mái nhọn vàng gia cố từ Lông Vũ Thiên Sứ Mạ Vàng của Đại Thẩm Phán Ánh Sáng Luxion khóa bằng ấn lam quang.",
        "sculpt": _fn_sculpt(
            _sculpt_golden_reliquary_vault, {1: "paladin_ivory", 2: "gold", 3: "potion_sapphire", 4: "silver"},
            emissive={3: EMI_SANCTUM_SAPPHIRE}, spec_mats={2, 4}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_halo_capacitor_pylon",
        "name": "Trụ Tụ Hào Quang Thánh Điện 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.98, 0.44, 0.82],
        "desc": "Chuột phải dựng trụ tụ hình trụ thép bạc viền vàng quấn ba vòng quang phổ hồng rèn từ Tinh Chất Thánh Quang Đại Điện Luxion cấp năng lượng dồi dào.",
        "sculpt": _fn_sculpt(
            _sculpt_halo_capacitor_pylon, {1: "silver", 2: "gold", 3: "magenta_core", 4: "bronze"},
            emissive={3: EMI_ROSE_PRISM}, spec_mats={1, 2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_ivory_gold_crusade_anvil",
        "name": "Đe Rèn Thập Tự Ngà Vàng 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.30, 0.96, 0.60],
        "desc": "Chuột phải đặt đe bạc hai sừng mặt vàng đặt trên gốc sồi khắc cổ ngữ lục bảo kèm búa rèn nặng — Hoạt động như Bàn Chế Tạo giáp trụ và vũ khí thánh kỵ sĩ.",
        "sculpt": _fn_sculpt(
            _sculpt_ivory_gold_crusade_anvil, {1: "silver", 2: "gold", 3: "emerald", 4: "oak_wood"},
            emissive={3: EMI_SERAPH_EMERALD}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 2 BOSS LUXION SUMMONS & 8 UNCRAFTABLE BOSS LUXION RELICS
    #    #55..#56 = Craftable STRICTLY from pre-B12 + B12_SHARED_MATS (0 boss-drop lock!)
    #    #57..#64 = 8 Bespoke Boss Luxion Loot Relics (exact loot IDs, multi-point EMI >= 20!)
    # --------------------------------------------------------------------------
    {
        "id": "summon_e14_radiant_seal",
        "name": "Thánh Ấn Thẩm Phán Triệu Hồi Luxion",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e14_grand_inquisitor_luxion",
        "held_style": "raised",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải giơ cao chiếc Thánh Ấn lục giác sáu tia mặt trời cán thập tự vàng rực sáng phá vỡ phong ấn thánh đường triệu hồi Đại Thẩm Phán Ánh Sáng Luxion!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_e14_radiant_seal, {1: "silver", 2: "gold", 3: "gold_core", 4: "paladin_ivory"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0, tilt=-28.0,
        ),
    },
    {
        "id": "summon_e14_inquisitor_scales",
        "name": "Cán Cân Quang Minh Thức Tỉnh Thẩm Phán",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e14_grand_inquisitor_luxion",
        "held_style": "raised",
        "glow": [1.0, 0.78, 0.42],
        "desc": "Chuột phải nâng cao Cán Cân Quang Minh hai đĩa vàng ròng trên bệ cẩm thạch ngà đong đầy ngọn lửa thẩm phán và tinh thể chân lý đánh thức Đại Thẩm Phán Ánh Sáng Luxion!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_e14_inquisitor_scales, {1: "gold", 2: "silver", 3: "flame_core", 4: "paladin_ivory", 5: "cyan_core"},
            emissive={3: EMI_RADIANT_AMBER, 5: EMI_AEGIS_CYAN}, spec_mats={1, 2}, yaw=18.0, pitch=12.0, tilt=0.0,
        ),
    },
    {
        "id": "relic_e14_luxion_halo_crown",
        "name": "Vương Miện Hào Quang Đại Thẩm Phán",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chiến lợi phẩm Đại Thẩm Phán Ánh Sáng Luxion — Vương miện sáu đỉnh hoàng kim gắn vòng hào quang rực nắng nạm chùm bảo thạch thánh quang biểu trưng tối thượng của đại điện.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e14_luxion_halo_crown, {1: "gold", 2: "solar_gold", 3: "gold_core", 4: "silver"},
            emissive={3: EMI_SOLAR_GOLD}, spec_mats={1, 2, 4}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e14_cathedral_aegis_crest",
        "name": "Huy Hiệu Quang Khiên Thánh Đường",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Thánh tích Đại Thẩm Phán Ánh Sáng Luxion — Tấm huy hiệu hình khiên ngà viền vàng có đôi cánh nâng chữ thập quang khiên xanh lam rực sáng khắp bốn hướng.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e14_cathedral_aegis_crest, {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e14_seraphic_gavel_head",
        "name": "Đầu Búa Phán Quyết Thiên Sứ",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Chiến lợi phẩm Đại Thẩm Phán Ánh Sáng Luxion — Đầu búa phán quyết bát giác bằng bạc và vàng ròng gắn đôi mặt đóng ấn quang hỏa hổ phách từng tuyên án khắp đại thánh đường.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e14_seraphic_gavel_head, {1: "silver", 2: "gold", 3: "flame_core", 4: "mahogany"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e14_radiant_rose_medallion",
        "name": "Huy Chương Cửa Sổ Hoa Hồng Quang Minh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 0.74, 1.0],
        "desc": "Thánh tích Đại Thẩm Phán Ánh Sáng Luxion — Mặt dây chuyền cửa sổ hoa hồng tám cánh bạc viền vàng treo dây xích chữ V nạm ngôi sao lam quang lấp lánh.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e14_radiant_rose_medallion, {1: "silver", 2: "gold", 3: "potion_sapphire", 4: "bronze"},
            emissive={3: EMI_SANCTUM_SAPPHIRE}, spec_mats={1, 2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e14_templar_vow_codex",
        "name": "Thánh Thư Lời Thề Thánh Kỵ Sĩ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.78, 0.46, 1.0],
        "desc": "Chiến lợi phẩm Đại Thẩm Phán Ánh Sáng Luxion — Cuốn thánh thư dày đóng bìa ngà gáy da ấm bọc bốn góc vàng khóa ấn tím thẩm phán lưu giữ lời thề cổ xưa của đoàn thánh kỵ sĩ.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e14_templar_vow_codex, {1: "paladin_ivory", 2: "gold", 3: "void_core", 4: "leather_warm", 5: "parchment"},
            emissive={3: EMI_INQUISITOR_VIOLET}, spec_mats={2}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e14_inquisitor_torch_censer",
        "name": "Lư Hương Đuốc Lửa Thẩm Phán",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.66, 0.22],
        "desc": "Thánh tích Đại Thẩm Phán Ánh Sáng Luxion — Lư hương lục giác chóp nhọn mạ vàng treo ba dây xích bạc giữ ngọn thánh hỏa hổ phách cháy mãi không tắt trong đại điện.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e14_inquisitor_torch_censer, {1: "bronze", 2: "gold", 3: "flame_core", 4: "silver"},
            emissive={3: EMI_RADIANT_AMBER}, spec_mats={1, 2, 4}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e14_golden_judgment_bell",
        "name": "Đại Hồng Chung Phán Quyết Hoàng Kim",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Chiến lợi phẩm Đại Thẩm Phán Ánh Sáng Luxion — Cổng vòm tháp chuông hai trụ cẩm thạch ngà mái nhọn vàng treo quả đại hồng chung ngân vang tiếng chuông quang khiên xanh lam.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e14_golden_judgment_bell, {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "bronze"},
            emissive={3: EMI_AEGIS_CYAN}, spec_mats={2, 4}, yaw=18.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e14_seraph_wing_reliquary",
        "name": "Hộp Thánh Tích Đôi Cánh Thiên Sứ",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.30, 0.96, 0.60],
        "desc": "Thánh tích Đại Thẩm Phán Ánh Sáng Luxion — Hộp thánh tích lục giác mạ vàng chóp nhọn có đôi cánh thiên sứ trắng muốt ôm lấy lõi pha lê ngọc lục bảo tỏa sáng bất diệt.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_e14_seraph_wing_reliquary, {1: "gold", 2: "bronze", 3: "emerald", 4: "paladin_ivory"},
            emissive={3: EMI_SERAPH_EMERALD}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
]


# ==============================================================================
# 52 UNIQUE ACYCLIC CRAFTING RECIPES
# - All 8 B12_SHARED_MATS craft strictly from 3 purely base-reachable non-boss-locked pre-B12 items!
# - Both Boss Luxion Summons craft strictly from pre-B12 + B12_SHARED_MATS (0 boss-drop lock!)
# - All 28 mat_* items (incl. 4 raw Luxion drops) are consumed in >=2 recipes (mat_dead_ends == 0)!
# - All 52 (station, frozenset(ing.keys())) signatures are 100% unique & 0 collision vs gamedata_compiled.json!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 12 Materials (01..08) ---
    # Strictly rooted in 3 purely base-reachable non-boss-locked pre-Batch-12 gamedata_compiled.json items!
    {
        "result": "mat_sanctified_ivory_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_skyship_brass_ingot": 1, "item_bar_aether": 1, "item_bar_iron": 2},
    },
    {
        "result": "mat_cathedral_prism_pane",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_prism_lens": 1, "mat_cosmic_prism_crystal": 1, "item_crystal_aether": 2},
    },
    {
        "result": "mat_seraph_halo_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_harmonic_tuning_coil": 1, "mat_copper_coil": 2, "item_bar_aether": 1},
    },
    {
        "result": "mat_templar_gold_rivets",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_storm_rivet_plate": 1, "mat_brass_ingot": 2, "item_bar_copper": 2},
    },
    {
        "result": "mat_aegis_field_capacitor",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_astral_capacitor_bank": 1, "mat_aether_capacitor": 1, "item_bar_iron": 2},
    },
    {
        "result": "mat_sacred_silk_banner",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_storm_cloud_silk": 2, "mat_brass_ingot": 1, "item_wood": 3},
    },
    {
        "result": "mat_radiant_marble_slab",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_gargoyle_basalt_plate": 1, "item_brick": 2, "item_crystal_aether": 2},
    },
    {
        "result": "mat_solar_cathedral_lens",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_horizon_glass_optic": 1, "mat_brass_ingot": 1, "item_crystal_aether": 2},
    },

    # --- Tier 2a: 10 Primary Crafted Advanced Cathedral & Aegis Tech Materials (09..18) ---
    {
        "result": "mat_aegis_prism_relay",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cathedral_prism_pane": 1, "mat_aegis_field_capacitor": 1, "mat_faraday_mesh": 1},
    },
    {
        "result": "mat_sanctum_gear_escapement",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sanctified_ivory_ingot": 1, "mat_seraph_halo_coil": 1, "mat_brass_gear": 1},
    },
    {
        "result": "mat_templar_hydraulic_strut",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sanctified_ivory_ingot": 1, "mat_templar_gold_rivets": 1, "mat_steam_piston": 1},
    },
    {
        "result": "mat_cathedral_conduit_manifold",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_seraph_halo_coil": 1, "mat_cathedral_prism_pane": 1, "mat_copper_piping": 1},
    },
    {
        "result": "mat_seraph_mirror_shutter",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_solar_cathedral_lens": 1, "mat_cathedral_prism_pane": 1, "mat_brass_ingot": 1},
    },
    {
        "result": "mat_radiant_pressure_valve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cathedral_prism_pane": 1, "mat_solar_cathedral_lens": 1, "mat_steam_valve": 1},
    },
    {
        "result": "mat_halo_vacuum_resonator",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cathedral_prism_pane": 1, "mat_aegis_field_capacitor": 1, "mat_vacuum_diode": 1},
    },
    {
        "result": "mat_sanctuary_bellows_blower",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sacred_silk_banner": 2, "mat_templar_gold_rivets": 1, "item_wood": 3},
    },
    {
        "result": "mat_crusade_circuit_wafer",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_radiant_marble_slab": 1, "mat_aegis_field_capacitor": 1, "mat_solder_bar": 1},
    },
    {
        "result": "mat_cathedral_plumb_regulator",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_solar_cathedral_lens": 1, "mat_templar_gold_rivets": 1, "mat_clockwork_spring": 1},
    },

    # --- Tier 2b: 6 Secondary Crafted Advanced Materials & 3 Distinct Blueprints (19..24) ---
    {
        "result": "mat_aegis_shield_projector_core",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_sanctuary_bellows_blower": 1, "mat_radiant_marble_slab": 1, "mat_steam_core": 1},
    },
    {
        "result": "mat_solar_retort_alembic",
        "count": 3,
        "station": "station_workbench",
        "ing": {"mat_cathedral_conduit_manifold": 1, "mat_seraph_mirror_shutter": 1, "item_gel": 3},
    },
    {
        "result": "mat_seraph_dynamo_armature",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sanctum_gear_escapement": 1, "mat_halo_vacuum_resonator": 1, "mat_dynamo_magnet": 1},
    },
    {
        "result": "mat_blueprint_sanctum_kiln",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_cathedral_conduit_manifold": 1, "mat_radiant_pressure_valve": 1, "mat_radiant_marble_slab": 2},
    },
    {
        "result": "mat_blueprint_aegis_bastion",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_sanctum_gear_escapement": 1, "mat_templar_hydraulic_strut": 1, "mat_sacred_silk_banner": 2},
    },
    {
        "result": "mat_blueprint_high_sanctuary",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_crusade_circuit_wafer": 1, "mat_seraph_dynamo_armature": 1, "mat_solar_cathedral_lens": 2},
    },

    # --- Tier 3: 16 Consumables, Aegis-Stimpacks & Sanctuary Elixirs (25..40) ---
    {
        "result": "cons_sanctuary_vital_ampoule",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_solar_retort_alembic": 1, "mat_sanctified_ivory_ingot": 1, "item_gel": 3},
    },
    {
        "result": "cons_templar_vital_injector",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_sanctuary_vital_ampoule": 1, "mat_sanctum_gear_escapement": 1, "mat_templar_gold_rivets": 1},
    },
    {
        "result": "cons_cathedral_mana_decanter",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_solar_retort_alembic": 1, "mat_aegis_field_capacitor": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_seraph_mana_phial",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_cathedral_mana_decanter": 1, "mat_seraph_mirror_shutter": 1, "mat_cathedral_prism_pane": 1},
    },
    {
        "result": "cons_dual_sanctum_twinflask",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_sanctuary_vital_ampoule": 1, "mat_cathedral_plumb_regulator": 1, "mat_aegis_field_capacitor": 1},
    },
    {
        "result": "cons_dual_templar_reliquary_rack",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_solar_retort_alembic": 2, "mat_sacred_silk_banner": 1, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_aegis_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_halo_vacuum_resonator": 1, "mat_crusade_circuit_wafer": 1, "mat_seraph_halo_coil": 1},
    },
    {
        "result": "cons_elixir_luxion_solar_surge",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_luxion_radiant_crystal": 2, "mat_radiant_marble_slab": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_templar_titan_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aegis_prism_relay": 1, "mat_sanctified_ivory_ingot": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_seraph_starlight_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_seraph_gilded_feather": 2, "mat_cathedral_conduit_manifold": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_halo_hyper_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_inquisitor_halo_shard": 2, "mat_cathedral_plumb_regulator": 1, "mat_seraph_halo_coil": 1},
    },
    {
        "result": "cons_elixir_sanctuary_aether_flow",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_sanctuary_light_essence": 2, "mat_solar_retort_alembic": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_prism_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_aegis_prism_relay": 1, "mat_solar_cathedral_lens": 1, "item_lens": 2},
    },
    {
        "result": "cons_elixir_inquisitor_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_cathedral_plumb_regulator": 1, "mat_sanctified_ivory_ingot": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_cathedral_cryo_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sanctuary_bellows_blower": 1, "mat_sacred_silk_banner": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_crusade_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_aegis_shield_projector_core": 1, "mat_radiant_pressure_valve": 1, "item_ore_crimson": 2},
    },

    # --- Tier 4: 10 Placeable Radiant Cathedral & Aegis Structures (41..50) ---
    {
        "result": "struct_cathedral_sanctum_forge",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_cathedral_conduit_manifold": 1, "mat_sanctuary_bellows_blower": 1, "mat_blueprint_sanctum_kiln": 1},
    },
    {
        "result": "struct_templar_blueprint_desk",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_seraph_mirror_shutter": 1, "mat_sacred_silk_banner": 2, "mat_blueprint_aegis_bastion": 1},
    },
    {
        "result": "struct_aegis_shield_assembly_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_halo_vacuum_resonator": 2, "mat_crusade_circuit_wafer": 1, "mat_blueprint_aegis_bastion": 1},
    },
    {
        "result": "struct_radiant_glass_smelter",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_inquisitor_halo_shard": 2, "mat_radiant_pressure_valve": 1, "mat_blueprint_sanctum_kiln": 1},
    },
    {
        "result": "struct_high_sanctuary_altar",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_luxion_radiant_crystal": 2, "mat_radiant_marble_slab": 2, "mat_blueprint_high_sanctuary": 1},
    },
    {
        "result": "struct_seraphic_pillar_brazier",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_aegis_shield_projector_core": 1, "mat_solar_cathedral_lens": 1, "mat_blueprint_high_sanctuary": 1},
    },
    {
        "result": "struct_photonic_relay_spire",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_seraph_dynamo_armature": 1, "mat_aegis_field_capacitor": 1, "mat_blueprint_high_sanctuary": 1},
    },
    {
        "result": "struct_golden_reliquary_vault",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_seraph_gilded_feather": 2, "mat_aegis_prism_relay": 2, "mat_radiant_marble_slab": 2},
    },
    {
        "result": "struct_halo_capacitor_pylon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_sanctuary_light_essence": 2, "mat_seraph_dynamo_armature": 2},
    },
    {
        "result": "struct_ivory_gold_crusade_anvil",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_sanctified_ivory_ingot": 2, "mat_templar_hydraulic_strut": 1, "mat_blueprint_aegis_bastion": 1},
    },

    # --- Tier 5: 2 Boss Luxion Summon Items (51..52, strictly pre-B12 + B12_SHARED_MATS, ZERO boss-drop lock!) ---
    {
        "result": "summon_e14_radiant_seal",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_sanctified_ivory_ingot": 2,
            "mat_cathedral_prism_pane": 2,
            "mat_templar_gold_rivets": 1,
            "mat_solar_cathedral_lens": 1,
        },
    },
    {
        "result": "summon_e14_inquisitor_scales",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_seraph_halo_coil": 2,
            "mat_aegis_field_capacitor": 2,
            "mat_sacred_silk_banner": 1,
            "mat_radiant_marble_slab": 2,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 12 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
