"""Batch 08 Part C: Kỹ Sư Huyết Thiết Gothic & Đêm Đỏ Thẫm —
Materials, Gothic Blood-Iron Tech Components, Consumables, Structures & Nosferatu Boss Relics.

EXACTLY 64 unique bespoke Pixel-PBR 2D3D items + 52 unique acyclic crafting recipes:
  - 28 Gothic Blood-Iron & Crimson Night Materials, Components & Blueprints:
      * 8 required shared Batch 08 materials (B08_SHARED_MATS — craftable strictly from pre-Batch-08 gamedata!)
      * 4 raw Boss-Drop materials from Bá Tước Huyết Nguyệt Nosferatu (wired into optional non-blocking recipes)
      * 16 crafted advanced Gothic Blood-Iron Tech materials (incl. 3 distinct blueprints, 0 dead-ends!)
  - 16 Consumables, Blood-Iron Stimpacks & Nocturne Elixirs (ALL 16 craftable):
      * 2 Vitality vessels (+210, +270 Máu), 2 Mana vessels (+195, +250 Mana)
      * 2 Dual Vitality+Mana vessels (BOTH crimson + cyan glowing simultaneously in emissive!)
      * 10 Combat Stimpacks & Elixirs with 100% player_2d3d.gd runtime buff parity (buff_duration 265..320s)
  - 10 Placeable Gothic Cathedral & Blood-Iron Tech Structures (ALL 10 craftable, valid struct_ids)
  - 10 Boss Nosferatu Summons & Relics:
      * 2 Boss Nosferatu Summons (crafted strictly from pre-Batch-08 + B08_SHARED_MATS, ZERO boss-drop lock!)
      * 8 Uncraftable Bespoke Boss Nosferatu Relics (exact loot IDs!)
"""
from __future__ import annotations

import math
from typing import Any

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
EMI_BLOOD_CRIMSON = ((255, 148, 162), (238, 36, 66))
EMI_RUBY_SCARLET = ((255, 166, 178), (226, 42, 82))
EMI_NOCTURNE_CYAN = ((184, 254, 252), (42, 218, 240))
EMI_MOON_SAPPHIRE = ((180, 224, 255), (62, 144, 252))
EMI_VAMPIRE_VIOLET = ((232, 182, 255), (168, 72, 248))
EMI_ROSE_MAGENTA = ((255, 178, 234), (234, 62, 186))
EMI_CANDLE_GOLD = ((255, 244, 178), (250, 186, 44))
EMI_EMBER_AMBER = ((255, 224, 132), (246, 126, 30))
EMI_ALCHEMIC_EMERALD = ((218, 255, 168), (112, 240, 62))


# ==============================================================================
# A. 28 BESPOKE 3D PIXEL-PBR MATERIAL SCULPTORS (GOTHIC BLOOD-IRON & CRIMSON NIGHT)
# ==============================================================================

def _sculpt_blood_iron_ingot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #1: Heavy angled gothic blood-iron ingot clamped with spiked silver bands & glowing ruby cross seal."""
    rm = rot_y(20.0) @ rot_x(8.0)
    sc.add_beveled_ingot((0.0, 9.6, 0.0), 21.4, 12.0, 8.8, 2.0, M1, M2, part_id=1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Twin gothic iron-silver clamping bands with pointed dorsal ridges gripping the shoulders
    for sx in (-6.8, 6.8):
        p = rm @ (sx, 0.3, 0.0)
        sc.add_beveled_box((float(p[0]), 9.8 + float(p[1]), float(p[2])), (2.8, 9.6, 11.4), 0.55, M4, 2, rot_mat=rm)
        sp = rm @ (sx, 5.4, 0.0)
        sc.add_crystal_prism((float(sp[0]), 9.6 + float(sp[1]), float(sp[2])), tuple(float(x) for x in (rm @ (0.0, 1.0, 0.0))), 3.0, 1.25, M2, 3, n_sides=4)
    # Recessed gothic quatrefoil ruby-blood seal inlaid boldly on top!
    top_c = rm @ (0.0, 5.0, 0.0)
    sc.add_beveled_box((float(top_c[0]), 9.6 + float(top_c[1]), float(top_c[2])), (8.2, 1.8, 6.4), 0.45, M2, 4, rot_mat=rm)
    sc.add_faceted_gem((float(top_c[0]), 10.5 + float(top_c[1]), float(top_c[2])), (3.8, 2.4, 2.8), M3, 5, rot_mat=rm, n_sides=4)


def _sculpt_crimson_stained_glass(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #2: Stepped triple-lancet gothic cathedral triptych stained-glass window in leaded silver & ruby."""
    rm = rot_y(-12.0)
    # Wide heavy gothic stone window sill across all 3 lancets
    sc.add_beveled_box((0.0, 3.0, 0.0), (20.4, 2.8, 4.8), 0.6, M4, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Tall central pointed gothic lancet arch rising proudly to y=24.6!
    sc.add_beveled_box((0.0, 12.0, -0.4), (8.4, 15.6, 3.2), 0.65, M1, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 21.8, -0.4), (7.8, 5.2, 3.2), 0.55, M1, 3, rot_mat=rm, top_scale=0.16)
    sc.add_beveled_box((0.0, 12.2, 0.7), (5.8, 13.6, 2.0), 0.45, M3, 4, rot_mat=rm, relief=RELIEF_GEL_CAUSTIC)
    sc.add_beveled_box((0.0, 20.8, 0.7), (5.2, 4.2, 2.0), 0.35, M3, 5, rot_mat=rm, top_scale=0.18)
    # Twin lower pointed gothic side-lancet wings creating an unmistakable cathedral triptych silhouette!
    for sx in (-6.8, 6.8):
        sc.add_beveled_box((sx, 9.2, -0.4), (5.6, 10.2, 3.0), 0.55, M1, 6, rot_mat=rm)
        sc.add_beveled_box((sx, 15.8, -0.4), (5.2, 4.0, 3.0), 0.45, M1, 7, rot_mat=rm, top_scale=0.18)
        sc.add_beveled_box((sx, 9.6, 0.7), (3.4, 8.6, 1.9), 0.35, M3, 8, rot_mat=rm, relief=RELIEF_GEL_CAUSTIC)
    # Crisp leaded silver gothic tracery mullions & central rosette ring
    sc.sculpt_capsule((0.0, 4.4, 1.9), (0.0, 22.8, 1.9), 0.72, 0.65, M2, 9)
    sc.sculpt_capsule((-8.8, 10.6, 1.9), (8.8, 10.6, 1.9), 0.72, 0.72, M2, 10)
    sc.add_ring_torus((0.0, 17.6, 2.0), 2.3, 0.62, M2, 11, rot_mat=rm, n_seg=14, n_sides=6)


def _sculpt_silver_stake_alloy(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #3: Diagonal bundled trio of faceted silver vampire stakes strapped by dark-iron bands & blessed cross collar."""
    rm = rot_z(-36.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.8 + float(v[1]), float(v[2]))

    def _dir(dv: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ dv
        return (float(v[0]), float(v[1]), float(v[2]))

    # 3 bundled faceted sharpened silver-alloy vampire stakes with jagged bevel tips!
    for si, (sx, sz, h) in enumerate(((-2.8, -0.8, 19.6), (0.0, 1.4, 22.4), (2.8, -0.8, 19.6))):
        sc.add_crystal_prism(_xf((sx, -10.2, sz)), _dir((0.0, 1.0, 0.0)), h, 2.15, M1, 1 + si, n_sides=6, tip_frac=0.34)
        sc.add_beveled_box(_xf((sx, -10.6, sz)), (3.2, 2.4, 3.2), 0.45, M4, 4 + si, rot_mat=rm)
    # Twin forged dark blood-iron lashing collars cinching the 3 stakes tightly together
    for ry in (-4.4, 2.6):
        sc.add_beveled_box(_xf((0.0, ry, 0.0)), (10.2, 2.4, 6.4), 0.55, M2, 7, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Glowing blessed moon-cyan cross-rune emblem riveted to the upper binding strap!
    sc.sculpt_capsule(_xf((-2.8, 2.6, 3.4)), _xf((2.8, 2.6, 3.4)), 0.78, 0.78, M3, 8)
    sc.sculpt_capsule(_xf((0.0, -0.6, 3.4)), _xf((0.0, 5.8, 3.4)), 0.78, 0.78, M3, 9)


def _sculpt_gothic_organ_pipe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #4: Horizontal leather-strapped bundle of 4 loose staggered brass-iron organ pipes with ruby mouth-vents."""
    rm = rot_z(-14.0) @ rot_y(-12.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.2 + float(v[1]), float(v[2]))

    def _dir(dv: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ dv
        return (float(v[0]), float(v[1]), float(v[2]))

    # 4 staggered detached loose gothic organ flue pipes (conical intake feet at -X, open ringed bells at +X!)
    pipes = [
        # (x0, x1, py, pz, rad, body_mat, trim_mat)
        (-7.6, 10.6, 2.2, -1.8, 2.2, M1, M2),   # Rear bass blood-iron pipe (longest)
        (-7.0, 9.2, 3.0, 1.8, 1.95, M2, M1),    # Upper-front gleaming brass pipe
        (-6.2, 6.8, -0.4, 2.5, 1.9, M1, M2),    # Mid-front blood-iron pipe
        (-5.2, 4.6, -3.2, 0.2, 1.8, M2, M1),    # Lower-front short brass pipe
    ]
    for pi, (x0, x1, py, pz, rad, bm, tm) in enumerate(pipes):
        # Main cylindrical flue pipe barrel
        sc.sculpt_capsule(_xf((x0, py, pz)), _xf((x1, py, pz)), rad, rad * 1.05, bm, 1 + pi, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        # Signature tapered conical organ-pipe wind-foot pointing left (-X)!
        sc.add_crystal_prism(_xf((x0 + 0.4, py, pz)), _dir((-1.0, 0.0, 0.0)), 4.4, rad * 1.02, tm, 5 + pi, n_sides=8, tip_frac=0.82)
        # Flared open brass/iron crown rim ring at right bell end (+X)
        sc.add_ring_torus(_xf((x1 - 0.3, py, pz)), rad * 1.12, 0.62, tm, 9 + pi, rot_mat=rm @ rot_y(90.0), n_seg=14, n_sides=6)
        # Glowing crimson-ruby acoustic labium mouth-vent near the wind-foot collar!
        vx = x0 + 2.4 + pi * 0.45
        sc.add_faceted_gem(_xf((vx, py + 0.35, pz + rad + 0.35)), (1.9, 1.15, 1.15), M3, 13 + pi, rot_mat=rm, n_sides=4)
    # Also place a vivid upper glowing ruby mouth-vent on the top bass pipe so TOP/SIDE bands glow strongly
    sc.add_faceted_gem(_xf((-4.0, 4.7, -1.6)), (2.1, 1.25, 1.35), M3, 17, rot_mat=rm, n_sides=4)
    # Twin heavy dark-leather carrying straps with brass buckles cinching the loose 4-pipe bundle!
    for si, sx in enumerate((-2.4, 2.8)):
        sc.add_beveled_box(_xf((sx, 0.1, 0.4)), (2.2, 10.6, 8.2), 0.55, M4, 18 + si, rot_mat=rm, relief=RELIEF_BARK)
        sc.add_beveled_box(_xf((sx, 5.4, 0.8)), (2.8, 1.6, 3.8), 0.35, M2, 20 + si, rot_mat=rm)
        # Short hanging leather strap tab below the bundle
        sc.sculpt_capsule(_xf((sx, -5.0, 1.0)), _xf((sx + 1.0, -7.2, 1.4)), 0.85, 0.65, M4, 22 + si)


def _sculpt_vampire_ruby_capacitor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #5: Wide V-splayed twin-cylinder gothic blood-ruby capacitor bank with spiked terminals & crimson arc."""
    # Wide stepped obsidian-iron gothic capacitor manifold base
    sc.add_beveled_box((0.0, 4.0, 0.0), (20.4, 4.0, 9.2), 0.85, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 7.6, 0.0), (11.6, 4.2, 7.6), 0.75, M1, 2)
    # Twin bold V-splayed outward-angled blazing ruby-blood plasma capacitor cylinders!
    for sx, pid in ((-1.0, 3), (1.0, 4)):
        rm_c = rot_z(sx * -18.0)
        p0 = (sx * 3.8, 7.2, 0.0)
        p1 = (sx * 8.0, 18.6, 0.0)
        sc.sculpt_capsule(p0, p1, 2.8, 2.6, M3, pid, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        for t in (0.28, 0.72):
            rx = p0[0] + (p1[0] - p0[0]) * t
            ry = p0[1] + (p1[1] - p0[1]) * t
            sc.add_ring_torus((rx, ry, 0.0), 3.3, 0.82, M1, pid + 2, rot_mat=rm_c @ rot_x(90.0), n_seg=14, n_sides=6)
        # Silver insulator cap & pointed discharge needle atop each splayed ruby drum!
        sc.add_ring_torus(p1, 3.0, 0.9, M2, pid + 4, rot_mat=rm_c @ rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx * 8.4, 19.6, 0.0), (sx * 0.28, 0.96, 0.0), 4.8, 1.5, M2, pid + 6, n_sides=6)
    # Jagged glowing crimson lightning discharge arc crackling boldly between the twin splayed terminals!
    arc = [(-8.6, 21.8, 0.0), (-3.0, 19.2, 0.8), (0.0, 22.8, 0.4), (3.0, 19.2, -0.4), (8.6, 21.8, 0.0)]
    sc.add_spline_tube(arc, [0.95, 1.15, 1.35, 1.15, 0.95], [0.85, 1.0, 1.2, 1.0, 0.85], M3, 11, n_rings=16, n_sides=6)
    sc.add_faceted_gem((0.0, 7.6, 4.2), (2.6, 2.2, 1.5), M3, 12, n_sides=6)


def _sculpt_gargoyle_basalt_plate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #6: Heavy chiseled dark basalt gothic gargoyle sentinel armor plate with twin stone horns & glowing eyes."""
    rm = rot_y(-12.0)
    # Heavy chamfered basalt masonry armor plate narrowing slightly at bottom jaw
    sc.add_beveled_box((0.0, 11.4, 0.0), (16.4, 15.8, 5.2), 1.35, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT, top_scale=1.08)
    # Heavy forged blood-iron lower jaw chin-guard & bolted brow ridge
    sc.add_beveled_box((0.0, 4.0, 0.8), (11.6, 3.4, 5.6), 0.75, M4, 2, rot_mat=rm)
    sc.add_beveled_box((0.0, 15.8, 1.8), (15.2, 3.0, 4.4), 0.65, M2, 3, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Iconic twin sweeping gothic gargoyle basalt horns curving boldly upward from top corners!
    for sx in (-1.0, 1.0):
        horn = [(sx * 6.4, 17.6, 0.0), (sx * 9.8, 21.6, 0.4), (sx * 8.4, 25.0, 1.0)]
        sc.add_spline_tube(horn, [2.3, 1.7, 0.75], [2.0, 1.5, 0.65], M1, 4, relief=RELIEF_VORONOI_BASALT, n_rings=12, n_sides=6)
        # Glowing ferocious ember-crimson gargoyle sentinel eyes recessed beneath brow!
        sc.add_faceted_gem((sx * 3.8, 12.6, 3.1), (2.2, 1.5, 1.4), M3, 5, n_sides=4)
    # Chiseled vertical nasal ridge & fangs
    sc.sculpt_capsule((0.0, 9.0, 2.8), (0.0, 14.4, 3.0), 1.35, 1.15, M2, 6)
    for sx in (-2.6, 2.6):
        sc.add_crystal_prism((sx, 7.6, 3.0), (0.0, -1.0, 0.2), 3.0, 0.95, M2, 7, n_sides=4)


def _sculpt_nocturne_velvet_weave(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #7: Draped royal crimson-velvet gothic cloth bolt cascading from mahogany-silver spindle with rose brooch."""
    rm = rot_y(-14.0) @ rot_x(8.0)
    # Horizontal mahogany & silver gothic textile roller rod across top
    sc.sculpt_capsule((-9.6, 19.8, -1.0), (9.6, 19.8, -1.0), 2.8, 2.8, M4, 1, flat_caps=True, relief=RELIEF_WOOD_PLANKS)
    for sx in (-9.8, 9.8):
        sc.add_faceted_gem((sx, 19.8, -1.0), (2.4, 3.4, 3.4), M2, 2, n_sides=6)
    # Lush cascading 3-fold crimson-velvet gothic brocade drapery!
    sc.add_beveled_box((0.0, 15.2, 0.2), (16.0, 6.2, 2.4), 0.6, M1, 3, rot_mat=rm @ rot_x(-14.0), relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.2, 10.0, 1.4), (16.6, 6.6, 2.4), 0.6, M1, 4, rot_mat=rm @ rot_x(16.0), relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.4, 5.2, 0.4), (15.4, 5.2, 2.2), 0.55, M1, 5, rot_mat=rm @ rot_x(-10.0), relief=RELIEF_BROCADE, top_scale=1.08)
    # Silver gothic scalloped hem tassels & luminous rose-magenta brooch pinned dead-center!
    for tx in (-5.6, 0.4, 6.4):
        sc.add_crystal_prism((tx, 3.8, 1.2), (0.0, -1.0, 0.1), 2.6, 1.25, M2, 6, n_sides=4)
    sc.add_ring_torus((0.2, 11.0, 3.2), 3.6, 0.95, M2, 7, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.2, 11.0, 3.9), (2.8, 3.2, 1.8), M3, 8, rot_mat=rm, n_sides=8)


def _sculpt_bloodmoon_lens_prism(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #8: 3/4 angled octagonal dark-steel gothic astronomical refractor barrel with protruding bloodmoon prism."""
    rm = rot_y(64.0) @ rot_x(-14.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    def _dir(dv: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ dv
        return (float(v[0]), float(v[1]), float(v[2]))

    # Elongated octagonal dark-steel gothic ocular barrel angled cleanly to +X/+Z
    sc.add_beveled_box(_xf((0.0, 0.0, -5.8)), (8.0, 8.0, 11.4), 1.4, M4, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(_xf((0.0, 0.0, -12.0)), (5.6, 5.6, 2.8), 0.75, M2, 2, rot_mat=rm)
    # Serrated silver gothic focusing rings + arched iron sighting bridge + ventral cradle block
    sc.add_ring_torus(_xf((0.0, 0.0, -0.4)), 5.3, 1.35, M1, 3, rot_mat=rm, n_seg=8, n_sides=6)
    sc.add_ring_torus(_xf((0.0, 0.0, -6.6)), 4.9, 1.15, M2, 4, rot_mat=rm, n_seg=8, n_sides=6)
    sc.sculpt_capsule(_xf((0.0, 5.8, -9.8)), _xf((0.0, 5.8, -1.2)), 1.05, 1.05, M2, 5)
    sc.sculpt_capsule(_xf((0.0, 4.0, -8.8)), _xf((0.0, 5.8, -8.8)), 0.9, 0.9, M1, 6)
    sc.sculpt_capsule(_xf((0.0, 4.0, -2.0)), _xf((0.0, 5.8, -2.0)), 0.9, 0.9, M1, 7)
    sc.add_beveled_box(_xf((0.0, -5.6, -4.4)), (4.4, 4.0, 5.2), 0.6, M1, 8, rot_mat=rm)
    # Protruding faceted blood-crimson moon crystal refractor spire jutting forward!
    sc.add_ring_torus(_xf((0.0, 0.0, 1.8)), 4.4, 1.1, M3, 9, rot_mat=rm, n_seg=8, n_sides=6)
    sc.add_crystal_prism(_xf((0.0, 0.0, 1.4)), _dir((0.0, 0.0, 1.0)), 10.8, 3.3, M3, 10, n_sides=6, tip_frac=0.46)


def _sculpt_nosferatu_blood_crystal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Drop #1: Fractured jagged obsidian bedrock erupting with 4 blazing faceted blood-crimson vampire spires."""
    sc.add_beveled_box((0.0, 5.2, 0.0), (16.4, 6.0, 12.2), 1.35, M1, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.84)
    sc.sculpt_ellipsoid((-4.2, 6.8, 2.2), (4.6, 3.5, 4.2), M4, 2, relief=RELIEF_VORONOI_BASALT)
    # Dramatic asymmetric cluster of blazing blood-crimson vampire crystal spires!
    sc.add_crystal_prism((-1.2, 6.4, 0.0), (-0.12, 0.99, 0.06), 18.0, 3.8, M3, 3, n_sides=6, tip_frac=0.36)
    sc.add_crystal_prism((3.8, 6.4, -0.6), (0.34, 0.93, -0.10), 14.6, 3.1, M3, 4, n_sides=6, tip_frac=0.38)
    sc.add_crystal_prism((-6.0, 6.2, 1.2), (-0.52, 0.84, 0.16), 11.4, 2.5, M2, 5, n_sides=5, tip_frac=0.38)
    sc.add_crystal_prism((6.6, 6.0, 1.4), (0.58, 0.80, 0.18), 9.4, 2.2, M2, 6, n_sides=5, tip_frac=0.40)
    sc.add_faceted_gem((0.4, 5.8, 5.6), (3.4, 2.2, 1.6), M3, 7, n_sides=6)


def _sculpt_vampire_bat_membrane(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Drop #2: Sweeping wide arched Gothic vampire bat-wing fan with hooked wrist claw, ivory ribs & scalloped sails."""
    # Bold sweeping high-arched ivory-silver bat-wing leading arm (shoulder -> high arched wrist -> wingtip!)
    lead = [(-10.8, 5.8, 0.2), (-6.8, 14.2, 0.6), (-1.4, 20.4, 0.8), (5.6, 20.6, 0.2), (11.4, 17.8, -0.4)]
    sc.add_spline_tube(lead, [2.0, 1.85, 1.75, 1.35, 0.75], [1.75, 1.6, 1.5, 1.15, 0.65], M2, 1, relief=RELIEF_BONE_VEIN, n_rings=18, n_sides=8)
    # Sharp hooked ivory-silver wing-thumb talon rising proudly at the wrist peak!
    claw = [(-1.4, 20.4, 0.8), (-2.6, 24.4, 1.2), (0.4, 25.0, 1.4)]
    sc.add_spline_tube(claw, [1.25, 0.95, 0.45], [1.1, 0.85, 0.4], M4, 2, n_rings=10, n_sides=6)
    # 4 radiating tapered bat-wing finger ribs fanning wide across the arched wing!
    tips = [(10.8, 12.2, -0.4), (7.6, 6.4, 0.0), (1.4, 4.4, 0.4), (-4.6, 4.8, 0.6)]
    for fi, (ex, ey, ez) in enumerate(tips):
        mid = ((-1.4 + ex) * 0.52, (20.0 + ey) * 0.54 + 0.8, (0.8 + ez) * 0.5)
        sc.add_spline_tube([(-1.4, 20.0, 0.8), mid, (ex, ey, ez)], [1.2, 0.95, 0.52], [1.05, 0.82, 0.45], M2, 3 + fi, n_rings=12, n_sides=6)
    # 4 sculpted crimson-velvet scalloped wing-web panels stretched cleanly between consecutive ribs!
    web_specs = [
        ((5.0, 15.8, -0.3), (7.4, 4.2, 1.7), -20.0),
        ((3.4, 12.6, -0.2), (6.6, 6.2, 1.7), -42.0),
        ((-0.4, 11.4, 0.0), (5.8, 7.0, 1.7), -18.0),
        ((-5.2, 10.6, 0.2), (6.4, 6.4, 1.7), 16.0),
    ]
    for wi, (wc, ws, wz) in enumerate(web_specs):
        sc.sculpt_ellipsoid(wc, (ws[0] * 0.65, ws[1] * 0.65, ws[2]), M1, 7 + wi, local_rot=rot_z(wz), relief=RELIEF_CHITIN)
    # Luminous arcane vampire-violet veins pulsing along the membrane webs & wrist gem!
    for vx, vy in ((7.2, 14.2), (4.6, 9.6), (-0.4, 8.8), (-5.2, 9.8)):
        sc.sculpt_capsule((-1.4, 18.6, 1.5), (vx, vy, 1.2), 0.72, 0.48, M3, 11)
    sc.add_faceted_gem((-1.4, 19.6, 2.0), (2.2, 2.4, 1.5), M3, 12, n_sides=6)


def _sculpt_gothic_silver_filigree(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Drop #3: Open-work gothic trefoil silver filigree scrollwork plaque with pointed thorn-arches & sapphire gem."""
    # Interlocking gothic trefoil three-lobe wrought-silver filigree tracery arches!
    for ai, (cx, cy, rad) in enumerate(((0.0, 17.6, 5.0), (-5.2, 9.4, 5.0), (5.2, 9.4, 5.0))):
        sc.add_ring_torus((cx, cy, 0.0), rad, 1.55, M1, 1 + ai, n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Outer pointed gothic thorn finials accentuating the silver filigree silhouette
    for px, py, dx, dy in ((0.0, 22.0, 0.0, 1.0), (-9.4, 7.2, -0.85, -0.52), (9.4, 7.2, 0.85, -0.52), (0.0, 5.8, 0.0, -1.0)):
        sc.add_crystal_prism((px, py, 0.0), (dx, dy, 0.0), 4.2, 1.35, M2, 4, n_sides=4)
    # Central dark-steel gothic rosette bezel cradling a glowing moonlight-sapphire core gem!
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.2, 8.2, 3.4), 0.85, M4, 5, rot_mat=rot_z(45.0))
    sc.add_faceted_gem((0.0, 12.6, 2.0), (3.4, 3.8, 2.2), M3, 6, n_sides=8)


def _sculpt_crimson_nocturne_essence(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Drop #4: Twin swirling helical rose-magenta nocturne wisp ribbons rising from dark gothic iron censer ring."""
    # Sculpted dark gothic iron censer collar base with 4 downward claw feet
    sc.add_ring_torus((0.0, 5.4, 0.0), 6.2, 1.6, M1, 1, rot_mat=rot_x(84.0), n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    for fi in range(4):
        fa = fi * math.pi * 0.5 + math.pi * 0.25
        sc.add_crystal_prism((math.cos(fa) * 6.0, 5.4, math.sin(fa) * 6.0), (math.cos(fa) * 0.3, -0.95, math.sin(fa) * 0.3), 3.6, 1.25, M2, 2, n_sides=4)
    # Twin dramatic swirling helical rose-magenta & violet nocturne soul ribbons soaring skyward!
    for phase, mid, pid in ((0.0, M3, 3), (math.pi, M4, 4)):
        pts, ra, rb = [], [], []
        for k in range(20):
            t = k / 19.0
            ang = phase + t * math.tau * 1.65
            rad = (5.4 * (1.0 - t * 0.55)) + math.sin(t * math.pi) * 2.2
            pts.append((math.cos(ang) * rad, 6.0 + t * 17.4, math.sin(ang) * rad))
            w = 2.2 * (1.0 - t * 0.58)
            ra.append(w)
            rb.append(w * 0.85)
        sc.add_spline_tube(pts, ra, rb, mid, pid, n_rings=22, n_sides=8)
    # Blazing crimson-magenta essence heart levitating at vortex center
    sc.add_faceted_gem((0.0, 14.4, 0.0), (4.2, 5.2, 4.0), M3, 5, n_sides=8)


def _sculpt_blood_iron_gearwheel(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #13: Meshing spiked blood-iron gothic spur gear & silver cathedral pinion mounted on angled iron bridge."""
    sc.add_beveled_box((0.0, 12.6, -2.0), (18.8, 11.2, 2.8), 0.75, M4, 1, rot_mat=rot_z(-26.0), relief=RELIEF_FLUTED_ARMOR)
    # Large lower-left 8-spike gothic blood-iron gear
    c1 = (-3.8, 9.6, 0.6)
    sc.add_ring_torus(c1, 5.6, 1.65, M1, 2, n_seg=18, n_sides=8)
    for ti in range(8):
        ta = ti * math.tau / 8.0
        sc.add_crystal_prism((c1[0] + math.cos(ta) * 5.6, c1[1] + math.sin(ta) * 5.6, 0.6), (math.cos(ta), math.sin(ta), 0.0), 3.4, 1.35, M1, 3, n_sides=4)
    sc.add_faceted_gem((c1[0], c1[1], 1.6), (3.0, 3.0, 1.8), M3, 4, n_sides=6)
    # Smaller upper-right silver 6-tooth gothic clock pinion!
    c2 = (5.4, 16.4, 1.2)
    sc.add_ring_torus(c2, 3.9, 1.4, M2, 5, n_seg=16, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0 + 0.30
        sc.sculpt_capsule((c2[0] + math.cos(ta) * 3.9, c2[1] + math.sin(ta) * 3.9, 1.2), (c2[0] + math.cos(ta) * 6.2, c2[1] + math.sin(ta) * 6.2, 1.2), 1.2, 0.95, M2, 6, flat_caps=True)
    sc.add_faceted_gem((c2[0], c2[1], 2.2), (2.2, 2.2, 1.6), M3, 7, n_sides=6)


def _sculpt_cathedral_bellows_unit(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #14: Accordion-pleated crimson-velvet & mahogany gothic forge bellows with tapered brass blast nozzle."""
    rm = rot_z(-18.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    # Twin broad gothic mahogany paddle boards hinged at +X nozzle and splayed wide open at -X!
    sc.add_beveled_box(_xf((-2.4, 4.4, 0.0)), (13.4, 2.4, 10.6), 0.6, M1, 1, rot_mat=rm @ rot_z(-16.0), relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box(_xf((-2.4, -4.4, 0.0)), (13.4, 2.4, 10.6), 0.6, M1, 2, rot_mat=rm @ rot_z(16.0), relief=RELIEF_WOOD_PLANKS)
    # Accordion-pleated crimson-velvet gothic bellows chamber between the wooden paddles!
    for py, sz in ((-2.4, 9.0), (0.0, 10.2), (2.4, 9.0)):
        sc.add_beveled_box(_xf((-2.6, py, 0.0)), (10.6, 2.2, sz), 0.6, M4, 3, rot_mat=rm, relief=RELIEF_BROCADE)
    # Twin curved wooden grip handles extending to the left (-X)!
    sc.sculpt_capsule(_xf((-8.2, 6.2, 0.0)), _xf((-13.4, 8.0, 0.0)), 1.35, 1.2, M2, 4)
    sc.sculpt_capsule(_xf((-8.2, -6.2, 0.0)), _xf((-13.4, -8.0, 0.0)), 1.35, 1.2, M2, 5)
    # Tapered forged brass blast nozzle pointing to the right (+X) with roaring ember exhaust!
    sc.sculpt_capsule(_xf((4.2, 0.0, 0.0)), _xf((11.6, 0.0, 0.0)), 3.2, 1.5, M2, 6, flat_caps=True)
    sc.add_ring_torus(_xf((5.2, 0.0, 0.0)), 3.4, 0.9, M2, 7, rot_mat=rm @ rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem(_xf((12.2, 0.0, 0.0)), (2.4, 2.4, 2.4), M3, 8, n_sides=6)
    sc.add_faceted_gem(_xf((-2.2, 0.0, 5.6)), (2.4, 2.0, 1.4), M3, 9, n_sides=6)


def _sculpt_crimson_pneumatic_valve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #15: Heavy T-pipe blood-iron pressure manifold crowned with tilted 4-spoke red handwheel & amber pressure gauge."""
    # Heavy horizontal flanged blood-iron gothic steam-blood pipe manifold
    sc.sculpt_capsule((-9.6, 8.2, 0.0), (9.6, 8.2, 0.0), 3.4, 3.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.8, 8.8):
        sc.add_ring_torus((sx, 8.2, 0.0), 4.4, 1.25, M2, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Vertical T-riser valve stem & tilted 4-spoke blood-crimson iron handwheel!
    sc.sculpt_capsule((0.0, 9.6, 0.0), (0.0, 18.8, 0.0), 2.3, 1.7, M2, 3, flat_caps=True)
    rm_w = rot_x(64.0)
    sc.add_ring_torus((0.0, 19.6, 0.0), 6.8, 1.45, M4, 4, rot_mat=rm_w, n_seg=18, n_sides=6)
    for si in range(4):
        sa = si * math.pi * 0.5 + 0.4
        p_end = rm_w @ (math.cos(sa) * 6.4, math.sin(sa) * 6.4, 0.0)
        sc.sculpt_capsule((0.0, 19.6, 0.0), (float(p_end[0]), 19.6 + float(p_end[1]), float(p_end[2])), 0.95, 0.95, M2, 5)
    # Front-mounted glowing ember-amber pneumatic pressure gauge dial!
    sc.add_ring_torus((0.0, 8.2, 4.0), 3.6, 1.05, M2, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 8.2, 4.6), (3.0, 3.0, 1.5), M3, 7, n_sides=8)


def _sculpt_silver_wire_spool(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #16: Horizontal flanged gothic dark-steel cable reel on low cradle stand with uncoiling glowing silver-cyan wire."""
    # Low sturdy gothic iron A-frame reel cradle feet
    sc.add_beveled_box((-1.6, 3.6, 0.0), (16.4, 3.0, 10.6), 0.7, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.4, 5.2):
        sc.add_beveled_box((sx, 10.8, 0.0), (2.8, 12.4, 11.8), 0.75, M1, 2, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx, 11.8, 0.0), 5.6, 1.15, M2, 3, rot_mat=rot_y(90.0), n_seg=8, n_sides=6)
    # Horizontal central spool axle shaft protruding cleanly on left (-X)
    sc.sculpt_capsule((-11.2, 11.8, 0.0), (7.6, 11.8, 0.0), 2.2, 2.2, M4, 4, flat_caps=True)
    # Dense horizontal braided silver & glowing moon-cyan conductive coils wound along X-axis!
    for phase, mid, pid in ((0.0, M2, 5), (math.pi, M3, 6)):
        pts, ra, rb = [], [], []
        for k in range(22):
            t = k / 21.0
            ang = phase + t * math.tau * 2.5
            pts.append((-6.8 + t * 10.4, 11.8 + math.cos(ang) * 4.6, math.sin(ang) * 4.6))
            ra.append(1.35)
            rb.append(1.15)
        sc.add_spline_tube(pts, ra, rb, mid, pid, n_rings=24, n_sides=6)
    # Loose glowing cyan wire tail unspooling dramatically forward-right (+X) to break symmetry!
    tail = [(3.4, 16.4, 0.6), (8.2, 17.6, 1.4), (11.2, 13.4, 2.0), (9.4, 8.6, 2.2)]
    sc.add_spline_tube(tail, [1.15, 1.05, 0.95, 0.85], [1.0, 0.9, 0.85, 0.75], M3, 7, n_rings=14, n_sides=6)
    sc.add_faceted_gem((9.4, 8.2, 2.2), (1.9, 1.9, 1.9), M3, 8, n_sides=6)


def _sculpt_gothic_clockwork_escapement(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #17: Pointed gothic arch iron anchor fork straddling a toothed silver ratchet wheel with blood-ruby pendulum."""
    # Pointed gothic arch anchor pallet fork arching boldly overhead!
    fork = [(-10.0, 11.6, 0.6), (-5.8, 17.8, 0.6), (0.0, 21.4, 0.6), (5.8, 17.8, 0.6), (10.0, 11.6, 0.6)]
    sc.add_spline_tube(fork, [1.8, 2.2, 2.4, 2.2, 1.8], [1.45, 1.85, 2.0, 1.85, 1.45], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=8)
    sc.add_crystal_prism((0.0, 21.2, 0.6), (0.0, 1.0, 0.0), 3.8, 1.4, M2, 2, n_sides=4)
    sc.add_faceted_gem((0.0, 20.2, 2.4), (2.9, 3.2, 1.9), M3, 3, n_sides=8)
    # Offset toothed silver gothic cathedral clock ratchet wheel
    sc.add_ring_torus((-2.2, 10.6, -0.4), 5.2, 1.5, M2, 4, n_seg=18, n_sides=6)
    for ti in range(9):
        ta = ti * math.tau / 9.0
        sc.add_crystal_prism((-2.2 + math.cos(ta) * 5.2, 10.6 + math.sin(ta) * 5.2, -0.4), (math.cos(ta + 0.35), math.sin(ta + 0.35), 0.0), 3.0, 1.05, M1, 5, n_sides=4)
    sc.add_faceted_gem((-2.2, 10.6, 1.0), (2.4, 2.4, 1.8), M3, 6, n_sides=6)
    # Diagonal swinging iron pendulum rod & heavy blood-ruby gothic bob hanging down-right!
    sc.sculpt_capsule((0.0, 19.6, 0.8), (7.6, 4.4, 0.8), 1.15, 1.05, M4, 7)
    sc.add_faceted_gem((8.0, 3.8, 0.8), (3.2, 3.4, 2.2), M1, 8, n_sides=6)
    sc.add_faceted_gem((8.0, 3.8, 2.4), (1.9, 2.0, 1.4), M3, 9, n_sides=6)


def _sculpt_vampire_coil_inductor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #18: Tilted obsidian transformer bobbin wrapped in 4 rose-gold copper coils with magenta lightning forks."""
    rm = rot_z(28.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    # Elongated octagonal obsidian inductor core rod
    sc.sculpt_capsule(_xf((-9.8, 0.0, 0.0)), _xf((9.4, 0.0, 0.0)), 3.2, 3.2, M4, 1, flat_caps=True, relief=RELIEF_VORONOI_BASALT)
    # 4 thick gleaming rose-gold copper induction winding collars!
    for rx in (-6.6, -2.2, 2.2, 6.6):
        sc.add_ring_torus(_xf((rx, 0.0, 0.0)), 4.6, 1.45, M1, 2, rot_mat=rm @ rot_y(90.0), n_seg=16, n_sides=8)
    # End silver insulator caps + twin arcing rose-magenta discharge prongs at +X!
    sc.add_beveled_box(_xf((-10.2, 0.0, 0.0)), (2.6, 8.6, 8.6), 0.65, M2, 3, rot_mat=rm)
    sc.add_beveled_box(_xf((9.6, 0.0, 0.0)), (2.6, 8.6, 8.6), 0.65, M2, 4, rot_mat=rm)
    for sy in (-3.2, 3.2):
        sc.sculpt_capsule(_xf((10.4, sy, 0.0)), _xf((13.4, sy * 0.72, 0.0)), 1.05, 0.7, M2, 5)
    sc.add_faceted_gem(_xf((12.4, 0.0, 0.0)), (2.6, 3.2, 2.6), M3, 6, rot_mat=rm, n_sides=8)
    sc.sculpt_capsule(_xf((-6.6, 5.2, 0.0)), _xf((6.6, 5.2, 0.0)), 0.95, 0.95, M3, 7)


def _sculpt_basalt_arch_keystone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #19: Heavy wedge-shaped dark basalt gothic arch keystone banded with silver straps & glowing crimson crest."""
    rm = rot_y(-16.0) @ rot_x(8.0)
    # Unmistakable inverted-trapezoid architectural keystone wedge (wider at top than base!)
    sc.add_beveled_box((0.0, 12.6, 0.0), (13.4, 16.4, 9.6), 1.35, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT, top_scale=1.32)
    # Bold stepped gothic cornice cap along the wide top edge
    sc.add_beveled_box((0.0, 21.4, 0.0), (19.6, 2.8, 11.4), 0.65, M4, 2, rot_mat=rm)
    # Twin forged silver vertical reinforcement iron-straps bolted front-to-back
    for sx in (-4.4, 4.4):
        sc.add_beveled_box((sx, 12.4, 0.0), (2.0, 16.8, 10.6), 0.45, M2, 3, rot_mat=rm)
    # Recessed glowing crimson gothic blood-rune crest inlaid dead-center on keystone face!
    sc.add_beveled_box((0.0, 12.8, 4.8), (6.4, 8.6, 2.0), 0.55, M4, 4, rot_mat=rm)
    sc.add_faceted_gem((0.0, 12.8, 5.8), (2.8, 4.0, 1.8), M3, 5, rot_mat=rm, n_sides=6)


def _sculpt_nocturne_acoustic_reed(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #20: Stepped brass & blood-iron gothic tuning-fork resonator bar holding 3 silver organ reeds & violet crystal."""
    rm = rot_z(30.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.4 + float(v[1]), float(v[2]))

    # Elongated machined blood-iron & brass acoustic soundboard carrier bar
    sc.add_beveled_box(_xf((0.0, -3.4, 0.0)), (22.0, 3.8, 6.2), 0.75, M4, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(_xf((0.0, -1.2, 0.0)), (21.0, 1.8, 4.8), 0.4, M1, 2, rot_mat=rm)
    # 3 graduated vibrating silver gothic reed blades rising cleanly along the soundboard!
    for ri, (rx, rh) in enumerate(((-6.8, 6.8), (0.0, 9.6), (6.8, 6.8))):
        sc.add_beveled_box(_xf((rx, 0.2, 0.0)), (3.6, 2.2, 5.2), 0.45, M1, 3 + ri, rot_mat=rm)
        sc.add_beveled_box(_xf((rx, 1.2 + rh * 0.45, 0.0)), (2.4, rh, 1.8), 0.35, M2, 6 + ri, rot_mat=rm, top_scale=0.55)
        sc.add_faceted_gem(_xf((rx, 1.6 + rh, 0.0)), (1.9, 2.2, 1.9), M3, 9 + ri, rot_mat=rm, n_sides=6)
    # Luminous violet acoustic resonance wave linking all 3 reeds!
    sc.sculpt_capsule(_xf((-9.2, 5.2, 0.0)), _xf((9.2, 5.2, 0.0)), 0.88, 0.88, M3, 12)


def _sculpt_blood_distiller_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #21: Tripod-mounted gothic copper-and-iron retort boiler with high spiral condenser dripping emerald drop."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 6.4, 2.2, math.sin(la) * 5.8), (-2.4 + math.cos(la) * 4.0, 8.2, math.sin(la) * 3.8), 1.25, 1.35, M4, 1)
    # Ribbed blood-copper retort kettle on left with gothic cooling bands
    sc.sculpt_ellipsoid((-2.6, 10.6, 0.0), (5.8, 5.4, 5.6), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for ry in (8.6, 12.4):
        sc.add_ring_torus((-2.6, ry, 0.0), 6.2, 0.95, M4, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-2.6, 16.4, 0.0), (4.3, 3.5, 4.3), M2, 4)
    # High arching silver vapor gooseneck curving right into spiral coil + luminous emerald essence drop!
    bridge = [(-2.6, 19.6, 0.0), (2.4, 22.8, 0.0), (7.4, 19.4, 0.0), (7.4, 13.0, 0.0)]
    sc.add_spline_tube(bridge, [1.8, 1.5, 1.35, 1.15], [1.65, 1.35, 1.25, 1.05], M2, 5, n_rings=14, n_sides=8)
    for ry in (16.0, 13.4):
        sc.add_ring_torus((7.4, ry, 0.0), 2.6, 0.8, M1, 6, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((7.4, 9.0, 0.0), (2.7, 3.6, 2.7), M3, 7, n_sides=6)
    sc.add_faceted_gem((-2.6, 10.6, 5.6), (2.4, 2.6, 1.5), M3, 8, n_sides=6)


def _sculpt_gothic_rivet_cassette(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #22: Open angled partitioned gothic steel mechanic cassette displaying rows of silver-tipped crimson rivets."""
    rm = rot_x(28.0) @ rot_y(-16.0)
    # Partitioned dark-steel gothic mechanic box with angled open lid behind
    sc.add_beveled_box((0.0, 9.4, 0.0), (17.6, 6.2, 12.6), 0.8, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 17.6, -5.6), (17.6, 9.6, 2.2), 0.55, M4, 2, rot_mat=rot_x(-22.0) @ rot_y(-16.0), relief=RELIEF_FLUTED_ARMOR)
    # 2 neat rows of protruding gleaming silver-and-crimson gothic rivets & glowing cyan calibration bar!
    for rx in (-5.4, -1.8, 1.8, 5.4):
        for rz in (-2.6, 2.6):
            p = rm @ (rx, 4.0, rz)
            sc.sculpt_capsule((float(p[0]), 9.4 + float(p[1]), float(p[2])), (float(p[0]), 12.4 + float(p[1]), float(p[2])), 1.25, 1.45, M2, 3, flat_caps=True)
    # Luminous crimson-scarlet locking clasp latch bar along front lip
    sc.add_beveled_box((0.0, 9.8, 6.4), (11.2, 2.2, 1.6), 0.4, M3, 4, rot_mat=rm)
    sc.add_faceted_gem((0.0, 18.2, -3.6), (3.4, 2.6, 1.6), M3, 5, n_sides=6)


def _sculpt_cathedral_furnace_grate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #23: Wide low arched gothic iron hearth grate with side scroll brackets & 5 bars guarding roaring amber coals."""
    # Wide heavy gothic basalt hearth sill & squat broad arched firebox surround (distinct wide silhouette!)
    sc.add_beveled_box((0.0, 3.6, 0.0), (21.2, 3.4, 7.0), 0.75, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 10.2, -1.0), (19.6, 10.6, 4.4), 1.0, M1, 2, relief=RELIEF_VORONOI_BASALT, top_scale=0.88)
    sc.add_ring_torus((0.0, 11.4, -0.4), 7.8, 1.75, M4, 3, arc_rad=math.pi, start_rad=0.0, n_seg=18, n_sides=8)
    # Roaring glowing ember-amber forge firebed blazing vividly across the wide hearth!
    sc.add_beveled_box((0.0, 9.8, 0.8), (14.4, 8.6, 2.6), 0.75, M3, 4, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((0.0, 12.8, 0.8), (6.0, 3.8, 2.2), M3, 5)
    # 5 vertical dark-steel gothic grate bars + horizontal riveted crossbar + side scroll handles!
    for gx in (-5.6, -2.8, 0.0, 2.8, 5.6):
        top_g = 16.6 if abs(gx) < 3.5 else 14.4
        sc.sculpt_capsule((gx, 5.2, 2.4), (gx, top_g, 2.4), 0.92, 0.92, M4, 6, flat_caps=True)
    sc.add_beveled_box((0.0, 9.8, 2.8), (17.2, 2.0, 2.0), 0.45, M2, 7)
    for sx in (-1.0, 1.0):
        scrl = [(sx * 9.6, 5.8, 0.4), (sx * 11.8, 9.8, 0.4), (sx * 9.2, 13.8, 0.4)]
        sc.add_spline_tube(scrl, [1.2, 1.25, 1.05], [1.05, 1.1, 0.95], M2, 8, n_rings=10, n_sides=6)


def _sculpt_crimson_optical_shutter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #24: Pointed gothic iron aperture frame with twin hinged stained-glass shutter doors swung WIDE OPEN outward."""
    # Pointed gothic dark-iron optical wall aperture housing
    sc.add_beveled_box((0.0, 11.6, -2.6), (14.2, 15.2, 3.4), 0.85, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 20.6, -2.6), (12.8, 4.6, 3.2), 0.65, M1, 2, top_scale=0.22)
    sc.add_beveled_box((0.0, 12.0, -0.8), (11.4, 13.0, 2.2), 0.5, M4, 3)
    # Blazing bloodmoon ruby optical aperture core glowing dead-center!
    sc.add_beveled_box((0.0, 12.0, 0.2), (9.2, 11.0, 2.4), 0.65, M3, 4, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((0.0, 12.0, 1.8), (3.4, 4.0, 1.6), M3, 5, n_sides=8)
    # Twin vertical hinged blood-iron & silver shutter wings swung WIDE OPEN outward (+/-48 deg)!
    for sx in (-1.0, 1.0):
        hx = sx * 6.8
        sc.sculpt_capsule((hx, 4.6, -0.6), (hx, 19.6, -0.6), 1.25, 1.25, M2, 6, flat_caps=True)
        rm_d = rot_y(sx * -48.0)
        dv = rm_d @ (sx * 3.6, 0.0, 1.2)
        dc = (hx + float(dv[0]), 12.0 + float(dv[1]), -0.4 + float(dv[2]))
        sc.add_beveled_box(dc, (6.4, 14.4, 1.9), 0.45, M2, 7, rot_mat=rm_d, relief=RELIEF_BROCADE)


def _sculpt_velvet_filter_press(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #25: Square-rimmed gothic brass & velvet alchemy filter press tray with twin arched handles & violet resin."""
    rm = rot_x(26.0) @ rot_y(-16.0)
    sc.add_beveled_box((0.0, 10.6, 0.0), (16.2, 7.0, 14.2), 0.9, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR, top_scale=1.16)
    sc.add_beveled_box((0.0, 14.2, 0.0), (18.2, 2.2, 15.8), 0.55, M4, 2, rot_mat=rm)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 8.6, 11.4, 0.0), (sx * 11.8, 14.6, 0.0), (sx * 9.2, 18.0, 0.0)]
        sc.add_spline_tube(hdl, [1.45, 1.5, 1.3], [1.25, 1.3, 1.1], M4, 3, n_rings=10, n_sides=6)
    # Crimson velvet filter cloth bed studded with luminous distilled vampire-violet resin crystals!
    sc.add_beveled_box((0.0, 14.6, 0.0), (14.2, 1.8, 12.0), 0.4, M2, 4, rot_mat=rm, relief=RELIEF_BROCADE)
    for cx, cz, rad in ((-3.4, 1.8, 2.3), (3.4, -1.6, 2.2), (0.0, 0.4, 3.2), (-2.8, -2.6, 1.9), (3.0, 2.4, 1.9)):
        p = rm @ (cx, 5.2, cz)
        sc.add_faceted_gem((float(p[0]), 11.2 + float(p[1]), float(p[2])), (rad, rad * 1.25, rad), M3, 5, n_sides=6)


def _sculpt_blueprint_cathedral_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Unfurled parchment gothic architectural scroll on dark-iron rollers showing crimson cathedral arch."""
    rm = rot_y(-12.0)
    sc.add_beveled_box((0.0, 12.8, 0.0), (16.8, 16.2, 2.4), 0.45, M1, 1, rot_mat=rm)
    for ry in (4.6, 21.0):
        sc.sculpt_capsule((-9.8, ry, 0.4), (9.8, ry, 0.4), 1.85, 1.85, M2, 2, flat_caps=True)
        for sx in (-10.2, 10.2):
            sc.add_faceted_gem((sx, ry, 0.4), (1.85, 2.4, 2.4), M4, 3, n_sides=6)
    # Glowing raised crimson gothic cathedral twin-spire & arch forge schematic!
    for sx in (-4.4, 4.4):
        sc.add_beveled_box((sx, 12.6, 1.6), (2.2, 8.8, 1.4), 0.3, M3, 4, rot_mat=rm)
        sc.add_crystal_prism((sx, 16.8, 1.6), (0.0, 1.0, 0.0), 3.0, 1.2, M3, 5, n_sides=4)
    sc.add_beveled_box((0.0, 9.0, 1.6), (11.2, 2.2, 1.4), 0.3, M3, 6, rot_mat=rm)
    sc.add_faceted_gem((0.0, 14.2, 1.8), (2.4, 3.0, 1.3), M3, 7, n_sides=6)


def _sculpt_blueprint_gothic_bench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Octagonal obsidian & silver gothic scroll tube cinched in blood-iron rings with winged bat seal."""
    sc.sculpt_capsule((-8.2, 12.8, 0.0), (8.2, 12.8, 0.0), 4.5, 4.5, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.4, 8.4):
        sc.sculpt_capsule((sx - 1.5, 12.8, 0.0), (sx + 1.5, 12.8, 0.0), 5.4, 5.4, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 12.8, 0.0), 5.8, 1.0, M4, 3, rot_mat=rot_y(90.0), n_seg=8, n_sides=6)
    sc.add_ring_torus((0.0, 12.8, 0.0), 4.9, 1.2, M2, 4, rot_mat=rot_y(90.0), n_seg=8, n_sides=6)
    # Winged crimson bat wax-seal clasp locked dead-center!
    sc.add_faceted_gem((0.0, 12.8, 5.0), (3.4, 3.8, 2.2), M3, 5, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 2.6, 12.8, 4.8), (sx * 6.2, 15.0, 4.0), 1.2, 0.65, M4, 6)
    sc.add_ring_torus((-4.4, 18.4, 0.0), 2.3, 0.85, M2, 7, n_seg=14, n_sides=6)


def _sculpt_blueprint_nocturne_altar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Open V-hinged crimson-velvet & silver gothic portfolio folio projecting a glowing cyan rose diagram."""
    rm_l = rot_y(24.0)
    rm_r = rot_y(-24.0)
    sc.add_beveled_box((-5.2, 11.4, 0.4), (9.8, 16.4, 2.8), 0.65, M1, 1, rot_mat=rm_l, relief=RELIEF_BROCADE)
    sc.add_beveled_box((5.2, 11.4, 0.4), (9.8, 16.4, 2.8), 0.65, M1, 2, rot_mat=rm_r, relief=RELIEF_BROCADE)
    sc.sculpt_capsule((0.0, 3.8, -0.6), (0.0, 19.2, -0.6), 1.65, 1.65, M4, 3, flat_caps=True)
    for sx in (-9.0, 9.0):
        sc.add_beveled_box((sx, 18.4, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 4)
        sc.add_beveled_box((sx, 4.4, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 5)
    # Holographic glowing moon-cyan gothic rose-arch blueprint diagram hovering above the folio!
    sc.add_ring_torus((0.0, 13.8, 3.6), 4.6, 0.95, M3, 6, n_seg=16, n_sides=6)
    sc.sculpt_capsule((-4.4, 13.8, 3.6), (4.4, 13.8, 3.6), 0.72, 0.72, M3, 7)
    sc.sculpt_capsule((0.0, 9.4, 3.6), (0.0, 18.2, 3.6), 0.72, 0.72, M3, 8)
    sc.add_faceted_gem((0.0, 13.8, 4.0), (2.3, 2.3, 1.6), M3, 9, n_sides=8)


# ==============================================================================
# B. 16 BESPOKE 3D PIXEL-PBR CONSUMABLE SCULPTORS
#    Stoppered flasks, ribbed ampoules, syringe injectors, twin-vial racks,
#    squat wide two-handled bowls, flat canteens — ZERO stemmed chalices!
# ==============================================================================

def _sculpt_bloodmoon_vitality_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #1: Ribbed teardrop blood-crimson glass potion flask caged in 4 dark gothic iron ribs & oak cork."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.4, 0.0), 4.6, 6.2, M1, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.8, 7.2), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ra), math.sin(ra)
        rib = [(cx * 5.2, 5.2, cz * 5.2), (cx * 7.8, 10.8, cz * 7.8), (cx * 3.4, 17.2, cz * 3.4)]
        sc.add_spline_tube(rib, [1.05, 1.1, 0.85], [0.9, 0.95, 0.75], M1, 3, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.7, 2.1, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.8, 0.0), 2.9, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.8, 0.0), 1.85, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_nosferatu_blood_injector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #2: Bat-winged gothic dark-steel stim-injector syringe with thumb-ring plunger, ruby barrel & silver needle."""
    sc.add_ring_torus((0.0, 3.4, 0.0), 3.0, 1.05, M2, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.0, 0.0), (0.0, 9.4, 0.0), 1.9, 2.1, M4, 2)
    # Curved bat-wing gothic finger-grip guard flange!
    for sx in (-1.0, 1.0):
        wing = [(0.0, 9.4, 0.0), (sx * 4.8, 10.6, 0.0), (sx * 7.8, 8.8, 0.0)]
        sc.add_spline_tube(wing, [1.45, 1.35, 0.85], [1.25, 1.15, 0.75], M1, 3, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.0, 0.0), 3.9, 3.7, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (12.8, 16.4):
        sc.add_ring_torus((0.0, ry, 0.0), 4.3, 0.8, M1, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 3.4, 1.5, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 1.05, 0.55, M4, 7)


def _sculpt_moonlight_mana_decanter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #1: Wide-shouldered hexagonal faceted moonlight-sapphire gothic decanter with tall slender silver neck & cork."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.6, M1, 1)
    sc.add_faceted_gem((0.0, 10.0, 0.0), (8.2, 6.2, 7.6), M3, 2, n_sides=6)
    sc.add_ring_torus((0.0, 13.8, 0.0), 6.2, 1.2, M4, 3, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.sculpt_capsule((0.0, 14.6, 0.0), (0.0, 21.4, 0.0), 2.8, 2.1, M1, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.2, 0.0), 3.2, 0.9, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 24.8, 0.0), 1.9, 2.4, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_nocturne_mana_ampoule(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #2: Hourglass twin-bulb glowing cyan glass ampoule locked inside a 3-strut silver lancet cage & cork."""
    sc.add_crystal_prism((0.0, 6.4, 0.0), (0.0, -1.0, 0.0), 4.4, 3.2, M1, 1, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 9.0, 0.0), (5.6, 4.0, 5.6), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 12.6, 0.0), 4.2, 1.0, M1, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.8, 0.0), (5.2, 3.8, 5.2), M3, 4, relief=RELIEF_GEL_CAUSTIC)
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.52
        rx, rz = math.cos(sa) * 6.0, math.sin(sa) * 6.0
        sc.sculpt_capsule((rx, 6.6, rz), (rx, 18.8, rz), 0.95, 0.95, M1, 5 + si)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 2.4, 2.0, M4, 8, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 9, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_dual_cathedral_vials(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #1: Stepped gothic blood-iron rack holding V-tilted crimson & cyan corked glass ampoules!"""
    sc.add_beveled_box((0.0, 3.6, 0.0), (17.4, 3.2, 7.2), 0.7, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 12.0, 0.0), (12.4, 2.2, 5.6), 0.5, M1, 2)
    for sx, mid, pid in ((-1.0, M2, 3), (1.0, M3, 4)):
        rm_v = rot_z(sx * -16.0)
        v_bot = (sx * 2.8, 5.2, 0.0)
        v_top = (sx * 6.8, 19.0, 0.0)
        sc.sculpt_capsule(v_bot, v_top, 3.4, 3.1, mid, pid, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        neck_top = (sx * 7.6, 21.8, 0.0)
        cork_top = (sx * 8.2, 24.2, 0.0)
        sc.sculpt_capsule(v_top, neck_top, 2.1, 1.8, M1, pid + 2, flat_caps=True)
        sc.add_ring_torus(neck_top, 2.35, 0.65, M1, pid + 4, rot_mat=rm_v @ rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_capsule(neck_top, cork_top, 1.6, 2.0, M4, pid + 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_dual_crimson_basins(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #2: Low squat wide two-handled silver-obsidian gothic bowl brimming crimson + cyan!"""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.0, 0.0), 7.8, 6.6, M2, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 5.0, 0.0), 7.4, 1.15, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 9.8, 0.0), (9.6, 4.8, 7.6), M2, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.4, 0.0), 9.6, 1.35, M1, 4, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 8.2, 8.0, 0.0), (sx * 12.2, 12.2, 0.0), (sx * 11.0, 17.4, 0.0), (sx * 7.8, 15.6, 0.0)]
        sc.add_spline_tube(hdl, [1.55, 1.75, 1.4, 1.2], [1.3, 1.45, 1.15, 1.0], M1, 5, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 11.2, 17.4, 0.0), (1.75, 1.75, 1.75), M5, 6)
    # Brimming dual glowing nectar pools: left CRIMSON (M4) + right CYAN (M3)!
    sc.sculpt_ellipsoid((-3.5, 13.8, 0.4), (4.6, 3.0, 5.2), M4, 7, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((3.5, 13.8, 0.4), (4.6, 3.0, 5.2), M3, 8, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((-3.6, 17.2, 0.4), (2.7, 3.2, 2.7), M4, 9, n_sides=8)
    sc.add_faceted_gem((3.6, 17.2, 0.4), (2.7, 3.2, 2.7), M3, 10, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (1.9, 4.8, 5.8), 0.45, M1, 11)


def _sculpt_stim_bloodiron_overdrive(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #1 (engineer_overdrive): Blood-iron gear-collar stim-syringe with T-plunger, amber-gold plasma & silver needle."""
    sc.add_beveled_box((0.0, 2.8, 0.0), (9.8, 2.5, 3.8), 0.6, M4, 1)
    sc.sculpt_capsule((0.0, 4.0, 0.0), (0.0, 9.2, 0.0), 1.9, 1.9, M4, 2)
    sc.add_ring_torus((0.0, 9.4, 0.0), 5.4, 1.35, M1, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.sculpt_capsule((math.cos(ta) * 5.0, 9.4, math.sin(ta) * 5.0), (math.cos(ta) * 7.4, 9.4, math.sin(ta) * 7.4), 1.15, 0.9, M2, 4, flat_caps=True)
    sc.sculpt_capsule((0.0, 10.2, 0.0), (0.0, 18.8, 0.0), 3.7, 3.5, M3, 5, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (12.8, 16.4):
        sc.add_ring_torus((0.0, ry, 0.0), 4.1, 0.85, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 3.3, 1.45, M1, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 27.0, 0.0), 1.05, 0.55, M2, 8)


def _sculpt_elixir_nosferatu_surge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #2 (solar_surge): Squat pear-shaped gothic dark-iron amphora with twin bat-curved handles, scarlet belt & cork."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 5.8, 4.8, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.4, 7.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.4, 1.75, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 10.8, 6.8), (3.0, 3.6, 2.0), M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 6.8, 12.2, 0.0), (sx * 10.6, 16.6, 0.0), (sx * 8.4, 21.0, 0.0), (sx * 2.8, 19.6, 0.0)]
        sc.add_spline_tube(hdl, [1.45, 1.5, 1.25, 1.05], [1.2, 1.25, 1.05, 0.9], M2, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.2, 0.0), 2.7, 2.2, M1, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 2.8, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.4, 0.0), 1.85, 2.3, M4, 8, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_gargoyle_ward(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #3 (titan_ward): Wide squat horizontal armored basalt-and-silver hipflask with off-center corked spout."""
    # Wide horizontal armored basalt gothic hipflask shell (distinct squat proportion!)
    sc.add_beveled_box((0.0, 9.2, 0.0), (17.6, 10.8, 6.4), 1.5, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 9.2, 0.0), (13.4, 7.6, 8.0), 1.2, M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((-7.8, 4.8, 3.8), (7.8, 13.6, 3.8), 1.2, 1.2, M2, 3)
    sc.sculpt_capsule((7.8, 4.8, 3.8), (-7.8, 13.6, 3.8), 1.2, 1.2, M2, 4)
    sc.add_ring_torus((0.0, 9.2, 4.2), 2.8, 0.88, M4, 5, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 3.6, 0.0), (18.2, 2.2, 7.2), 0.65, M2, 6)
    sc.add_beveled_box((0.0, 14.8, 0.0), (17.4, 2.2, 7.0), 0.65, M4, 7)
    # Off-center right-shoulder narrow drinking spout + silver hinged cap ring + oak cork!
    sc.sculpt_capsule((4.2, 15.6, 0.0), (4.2, 19.8, 0.0), 2.4, 2.0, M3, 8, flat_caps=True)
    sc.add_ring_torus((4.2, 19.4, 0.0), 2.7, 0.8, M4, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((4.2, 19.8, 0.0), (4.2, 22.8, 0.0), 1.8, 2.2, M5, 10, flat_caps=True, relief=RELIEF_BARK)
    # Left shoulder carrying loop lug balancing the asymmetric hipflask silhouette!
    sc.add_ring_torus((-6.4, 16.8, 0.0), 2.2, 0.75, M2, 11, n_seg=12, n_sides=6)


def _sculpt_elixir_bloodmoon_focus(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #4 (starlight_focus): Steeple-pyramid glowing violet gothic decanter in silver cradle with faceted stopper."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (16.2, 2.8, 12.6), 0.75, M1, 1)
    sc.add_beveled_box((0.0, 10.4, 0.0), (15.0, 12.4, 12.2), 1.15, M3, 2, top_scale=0.26, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-7.0, 7.0):
        for sz in (-5.6, 5.6):
            sc.sculpt_capsule((sx, 4.4, sz), (sx * 0.28, 16.4, sz * 0.28), 1.0, 0.75, M1, 3)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.5, 2.0, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.6, 0.0), 2.8, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.6, 3.0, 2.6), M4, 6, n_sides=6)


def _sculpt_stim_batwing_haste(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #5 (hyper_haste): Winged-rail emerald-alchemic batwing stim-syringe with ring plunger & silver needle."""
    sc.add_ring_torus((0.0, 3.6, 0.0), 3.3, 1.1, M4, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 0.0), (0.0, 10.0, 0.0), 1.9, 2.1, M1, 2)
    sc.add_beveled_box((0.0, 10.2, 0.0), (10.2, 2.2, 4.2), 0.5, M4, 3)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.4, 0.0), 3.4, 3.2, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-1.0, 1.0):
        wing = [(sx * 4.4, 10.4, 0.0), (sx * 8.2, 15.8, 0.0), (sx * 5.8, 21.8, 0.0)]
        sc.add_spline_tube(wing, [1.5, 1.35, 0.9], [1.25, 1.1, 0.75], M2, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 22.2, 0.0), 2.9, 1.35, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.2, 0.0), (0.0, 26.2, 0.0), 1.0, 0.55, M1, 7)


def _sculpt_elixir_organ_aether(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #6 (aether_flow): Double-bulb gothic calabash gourd flask cinched in rose-gold collar with side loop & cork."""
    sc.sculpt_ellipsoid((0.0, 7.2, 0.0), (7.6, 5.2, 7.4), M3, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 11.8, 0.0), 5.0, 1.35, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.2, 0.0), (5.4, 4.0, 5.4), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 18.6, 0.0), 3.6, 0.9, M4, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sling = [(4.8, 11.8, 0.0), (8.6, 13.6, 0.0), (7.6, 17.6, 0.0), (3.8, 18.4, 0.0)]
    sc.add_spline_tube(sling, [1.1, 1.15, 1.05, 0.95], [0.95, 1.0, 0.9, 0.85], M1, 5, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 2.4, 2.0, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_nocturne_instinct(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #7 (void_instinct): Wide conical Erlenmeyer gothic flask wrapped in twin silver filigree ribbons & cork."""
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 16.4, 0.0), 8.2, 2.6, M3, 1, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 4.2, 0.0), 8.2, 1.2, M1, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for sx in (-1.0, 1.0):
        rib = [(sx * 7.6, 4.6, 1.6), (sx * 6.8, 9.8, 2.8), (sx * 4.4, 15.2, 1.8)]
        sc.add_spline_tube(rib, [1.35, 1.25, 1.0], [1.15, 1.05, 0.85], M1, 3, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.4, 0.0), 2.6, 2.2, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.0, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 24.8, 0.0), 1.9, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_vampire_hunter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #8 (void_hunter): Faceted diamond-cut octahedron violet hunter flask in 4-claw silver cradle & stopper."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.65, M4, 1)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (8.0, 7.6, 6.4), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.1, 1.15, M1, 3, rot_mat=rot_z(45.0), n_seg=8, n_sides=6)
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 21.6, 0.0), 2.5, 2.1, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.2, 0.0), 2.9, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.5, 2.4, 2.5), M4, 6, n_sides=6)


def _sculpt_elixir_silver_cryo_shield(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #9 (cryo_shield): Flat octagonal stitched leather & silver gothic canteen with icy-cyan shield boss & cork."""
    sc.add_faceted_gem((0.0, 11.2, 0.0), (8.6, 8.4, 4.8), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.2, 1.35, M2, 2, n_seg=8, n_sides=6)
    for sx in (-8.8, 8.8):
        sc.add_ring_torus((sx, 14.8, 0.0), 2.1, 0.75, M2, 3, n_seg=12, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 11.2, 4.4), (4.6, 5.2, 2.0), M4, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 11.2, 5.4), (3.1, 3.8, 1.8), M3, 5, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.0, 0.0), 2.7, 2.2, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.85, 2.25, M5, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_crimson_fury(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #10 (fury): Squat blood-iron & bronze gothic battle-jug with bold single arched handle, ruby gem & cork."""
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
# C. 10 BESPOKE 3D PIXEL-PBR GOTHIC STRUCTURE SCULPTORS
#    Wide horizontal two-bay desks, arched forges with off-center spires,
#    legged altars, double-door vaults, twin-dish spires, horned anvils!
# ==============================================================================

def _sculpt_bloodiron_cathedral_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #1 (furnace): Broad stepped gothic basalt hearth with roaring crimson firebox, right spire chimney & bellows."""
    rm = rot_y(14.0)
    sc.add_beveled_box((-0.6, 4.2, 0.0), (21.2, 4.8, 13.4), 0.85, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-0.6, 9.0, 0.0), (17.0, 5.2, 11.2), 0.8, M4, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-0.6, 13.4, 0.0), (12.8, 4.0, 9.0), 0.7, M1, 3, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Tall off-center pointed gothic cathedral smokestack spire on right (+X)!
    sc.add_beveled_box((5.4, 19.6, -1.0), (5.6, 10.2, 5.4), 0.65, M2, 4, rot_mat=rm, top_scale=0.62)
    sc.add_crystal_prism((5.4, 24.4, -1.0), (0.0, 1.0, 0.0), 3.6, 2.4, M3, 5, n_sides=4)
    # Left-side blood-iron forge crucible shelf breaking symmetry
    sc.add_beveled_box((-8.8, 11.2, 0.8), (5.4, 4.2, 7.6), 0.6, M2, 6, rot_mat=rm)
    # Roaring crimson-amber arched hearth mouth dead-center!
    sc.add_beveled_box((-1.0, 7.4, 6.2), (8.4, 6.8, 2.4), 0.8, M2, 7, rot_mat=rm)
    sc.sculpt_ellipsoid((-1.0, 7.4, 6.8), (3.6, 3.2, 2.2), M3, 8)


def _sculpt_gothic_drafting_desk(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #2 (workbench): Wide horizontal two-bay mahogany-and-iron drafting desk with blueprint, organ model & lamp."""
    rm = rot_y(14.0)
    for sx in (-7.4, 7.4):
        sc.add_beveled_box((sx, 6.8, 0.0), (3.2, 10.6, 9.8), 0.55, M5, 1, rot_mat=rm)
    sc.add_beveled_box((0.0, 4.4, 0.0), (15.4, 2.0, 7.4), 0.45, M5, 2, rot_mat=rm)
    sc.add_beveled_box((0.0, 12.6, 0.0), (20.6, 3.2, 12.4), 0.75, M1, 3, rot_mat=rm @ rot_x(10.0), relief=RELIEF_WOOD_PLANKS)
    # Left bay: Unrolled parchment schematic; Right bay: Miniature 3-pipe gothic organ model!
    sc.add_beveled_box((-3.8, 14.8, 0.8), (8.8, 1.4, 8.2), 0.3, M4, 4, rot_mat=rm @ rot_x(10.0))
    for ox, oh in ((3.4, 4.6), (5.2, 6.2), (7.0, 4.4)):
        sc.sculpt_capsule((ox, 14.2, 0.8), (ox, 14.2 + oh, 0.8), 0.95, 0.95, M2, 5, flat_caps=True)
    # Arched silver gothic drafting lamp shining bright nocturne-cyan light over desk!
    arm = [(-7.4, 14.2, -3.2), (-6.8, 22.6, -2.4), (-1.4, 22.6, -0.4)]
    sc.add_spline_tube(arm, [1.25, 1.15, 1.0], [1.15, 1.05, 0.9], M2, 6, n_rings=12, n_sides=6)
    sc.add_faceted_gem((-1.0, 21.4, -0.2), (2.7, 2.2, 2.7), M3, 7, n_sides=8)


def _sculpt_silver_stake_bench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #3 (workbench): Wide armored blood-iron worktable with clamped silver stake vise, ruby cells & gantry hoist."""
    rm = rot_y(12.0)
    for sx in (-7.4, 6.6):
        sc.add_beveled_box((sx, 6.4, 0.0), (3.4, 9.6, 10.0), 0.55, M1, 1, rot_mat=rm)
    sc.add_beveled_box((-0.4, 4.2, 0.0), (14.6, 2.0, 8.8), 0.45, M4, 2, rot_mat=rm)
    sc.add_beveled_box((-0.4, 11.6, 0.0), (19.8, 3.0, 11.6), 0.75, M1, 3, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Left bay: Clamped silver vampire stake in iron vise; Right bay: Twin glowing ruby power cells!
    sc.add_beveled_box((-4.6, 14.4, 1.8), (5.4, 3.0, 4.4), 0.5, M4, 4, rot_mat=rm)
    sc.add_crystal_prism((-7.4, 16.2, 1.8), (1.0, 0.08, 0.0), 7.6, 1.35, M2, 5, n_sides=6)
    for cx in (4.8, 7.6):
        sc.sculpt_capsule((cx, 13.0, 1.0), (cx, 17.8, 1.0), 1.65, 1.65, M3, 6, flat_caps=True)
        sc.add_ring_torus((cx, 15.6, 1.0), 1.9, 0.55, M4, 7, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    gantry = [(-7.8, 12.6, -2.8), (-7.8, 22.8, -2.8), (1.8, 22.8, -0.8)]
    sc.add_spline_tube(gantry, [1.55, 1.45, 1.3], [1.45, 1.35, 1.2], M2, 8, n_rings=14, n_sides=6)
    sc.sculpt_capsule((1.8, 18.8, -0.8), (1.8, 22.8, -0.8), 0.8, 0.8, M4, 9)
    sc.add_faceted_gem((1.8, 17.8, -0.8), (2.3, 2.4, 2.3), M3, 10, n_sides=8)


def _sculpt_organ_pipe_smelter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #4 (furnace): Heavy basalt smelting crucible flanked by twin angled gothic organ-pipe exhaust chimneys."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (19.6, 3.6, 12.2), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 10.6, 0.0), (10.6, 11.4, 9.4), 1.0, M4, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 10.6, 4.6), (3.8, 4.2, 2.0), M3, 3)
    sc.sculpt_capsule((0.0, 16.0, 0.0), (0.0, 22.4, 0.0), 3.6, 4.4, M4, 4, flat_caps=True)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (3.4, 2.8, 3.4), M3, 5, n_sides=8)
    # Twin tall gothic bronze-bloodiron organ-pipe exhaust chimneys flaring symmetrically outward!
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.8, 6.2, 0.0), (sx * 9.6, 22.8, 0.0), 2.4, 2.1, M2, 6, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx * 9.4, 21.8, 0.0), 2.7, 0.75, M1, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_capsule((sx * 6.8, 14.4, 1.6), (sx * 2.2, 18.6, 1.6), 0.95, 0.75, M3, 8)


def _sculpt_crimson_relic_altar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #5 (workbench): Four-legged basalt & crimson-velvet gothic altar table with levitating violet rune diamond."""
    rm = rot_y(12.0)
    for sx in (-7.2, 7.2):
        for sz in (-4.0, 4.0):
            sc.add_beveled_box((sx, 6.2, sz), (3.6, 9.2, 3.4), 0.55, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 11.4, 0.0), (20.4, 3.4, 12.2), 0.8, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Draped scarlet-velvet altar cloth apron across front!
    sc.add_beveled_box((0.0, 10.0, 5.6), (15.8, 4.4, 1.6), 0.45, M2, 3, rot_mat=rm, relief=RELIEF_BROCADE)
    # Twin corner pointed silver gothic spire finials framing a floating glowing violet rune tablet!
    for sx in (-7.6, 7.6):
        sc.add_crystal_prism((sx, 12.8, 0.0), (0.0, 1.0, 0.0), 7.6, 1.9, M4, 4, n_sides=4)
    sc.add_beveled_box((0.0, 18.6, 0.0), (7.4, 7.6, 2.8), 0.7, M3, 5, rot_mat=rot_z(45.0))
    sc.add_ring_torus((0.0, 18.6, 0.0), 5.6, 0.85, M4, 6, rot_mat=rot_x(78.0), n_seg=18, n_sides=6)


def _sculpt_gargoyle_brazier_beacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #6 (torch_brazier): Stepped gothic basalt pedestal with 4 pointed arch columns & suspended scarlet flame crystal."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (17.6, 3.2, 15.2), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.2, 0.0), (14.2, 3.0, 12.2), 0.7, M4, 2)
    for sx in (-5.0, 5.0):
        for sz in (-4.4, 4.4):
            sc.sculpt_capsule((sx, 7.6, sz), (sx, 19.6, sz), 1.55, 1.35, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
            sc.add_ring_torus((sx, 19.0, sz), 1.9, 0.6, M2, 4, rot_mat=rot_x(90.0), n_seg=10, n_sides=6)
    sc.add_beveled_box((0.0, 21.0, 0.0), (15.6, 2.8, 13.6), 0.7, M2, 5, top_scale=1.10)
    sc.add_beveled_box((0.0, 23.6, 0.0), (10.4, 3.2, 9.0), 0.55, M4, 6, top_scale=0.22)
    sc.add_faceted_gem((0.0, 13.6, 0.0), (4.2, 5.8, 4.2), M3, 7, n_sides=8)


def _sculpt_bloodmoon_signal_spire(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #7 (torch_brazier): Twin-dish gothic bloodmoon relay spire with central mast & twin crimson stained dishes."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.4, 3.6, 11.2), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.8, 0.0), (10.4, 4.0, 8.0), 0.75, M1, 2, top_scale=0.80)
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 22.8, 0.0), 2.1, 1.25, M1, 3)
    sc.add_ring_torus((0.0, 15.2, 0.0), 3.6, 0.9, M2, 4, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 0.0), (2.8, 3.4, 2.8), M3, 5, n_sides=8)
    sc.sculpt_capsule((-8.2, 15.2, 0.0), (8.2, 15.2, 0.0), 1.2, 1.2, M2, 6)
    for sx, ang in ((-1.0, 28.0), (1.0, -28.0)):
        sc.add_ring_torus((sx * 8.6, 16.4, 0.6), 4.2, 1.15, M2, 7, rot_mat=rot_y(sx * 36.0) @ rot_z(ang), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 8.4, 16.4, 1.4), (2.4, 2.4, 1.9), M3, 8, n_sides=6)


def _sculpt_velvet_reliquary_vault(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #8 (wall_pillar): Wide armored obsidian & crimson-velvet gothic storage vault with double iron doors."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (20.0, 3.4, 10.6), 0.75, M2, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (18.6, 15.8, 9.2), 1.1, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 21.2, 0.0), (20.4, 3.2, 11.2), 0.75, M2, 3, top_scale=1.08)
    for sx in (-4.4, 4.4):
        sc.add_beveled_box((sx, 12.4, 4.4), (7.2, 12.2, 1.8), 0.45, M4, 4, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 12.4, 5.4), (15.4, 2.6, 1.8), 0.45, M2, 5)
    sc.add_faceted_gem((0.0, 12.4, 6.4), (3.2, 3.8, 1.8), M3, 6, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 5.4), (0.0, 18.2, 5.4), 1.0, 1.0, M3, 7)


def _sculpt_vampire_capacitor_pylon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #9 (wall_pillar): Wide battered gothic basalt pylon tower with silver discharge fins & ruby plasma channel."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (18.4, 3.8, 11.6), 0.8, M4, 1)
    sc.add_beveled_box((0.0, 13.8, 0.0), (14.4, 17.4, 9.4), 1.0, M1, 2, top_scale=0.72, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 23.0, 0.0), (12.6, 2.8, 9.2), 0.65, M2, 3, top_scale=1.10)
    for sx in (-1.0, 1.0):
        for sy in (9.6, 16.4):
            sc.add_beveled_box((sx * 8.6, sy, 0.0), (4.6, 3.2, 5.8), 0.55, M2, 4)
    sc.sculpt_capsule((0.0, 6.6, 4.8), (0.0, 21.0, 4.8), 1.85, 1.65, M3, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 25.0, 0.0), (3.0, 2.6, 3.0), M3, 6, n_sides=6)


def _sculpt_gothic_bell_anvil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #10 (workbench): Heavy double-horned gothic blood-iron anvil on basalt base with crimson rune & silver hammer."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.8, 4.4, 11.2), 0.8, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 9.2, 0.0), (11.2, 6.8, 7.6), 0.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 14.8, 0.0), (16.4, 5.4, 8.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 17.6, 0.0), (15.8, 1.8, 8.0), 0.4, M2, 4)
    sc.sculpt_capsule((-6.4, 15.0, 0.0), (-13.6, 16.0, 0.0), 3.0, 1.05, M2, 5, flat_caps=False)
    sc.add_beveled_box((9.6, 15.6, 0.0), (5.2, 3.8, 6.8), 0.55, M2, 6)
    sc.add_faceted_gem((0.0, 9.4, 4.2), (3.2, 2.2, 1.5), M3, 7, n_sides=6)
    sc.sculpt_capsule((-3.2, 19.6, 0.4), (5.4, 24.4, 0.4), 1.15, 1.15, M4, 8)
    sc.add_beveled_box((5.2, 24.0, 0.4), (3.8, 5.4, 3.6), 0.6, M2, 9, rot_mat=rot_z(-32.0))


# ==============================================================================
# D. 2 BOSS NOSFERATU SUMMONS & 8 BESPOKE BOSS NOSFERATU RELIC SCULPTORS
# ==============================================================================

def _sculpt_summon_e12_crimson_goblet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Summon #1: THE ONLY stemmed chalice in Batch 08! Tall regal gothic chalice with long slender stem & blazing crimson orb."""
    # Stepped octagonal gothic chalice foot (crisp beveled pedestal, never bloated capsule!)
    sc.add_beveled_box((0.0, 2.6, 0.0), (11.6, 2.2, 11.6), 0.65, M1, 1, top_scale=0.68, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.4, 0.0), 5.6, 0.95, M2, 2, rot_mat=rot_x(90.0), n_seg=8, n_sides=6)
    # Long unmistakable slender knotted silver gothic chalice stem with spiked blood-ruby knop!
    sc.sculpt_capsule((0.0, 3.8, 0.0), (0.0, 13.4, 0.0), 1.45, 1.45, M2, 3, flat_caps=True)
    sc.add_faceted_gem((0.0, 8.6, 0.0), (3.1, 2.2, 3.1), M1, 4, n_sides=6)
    sc.add_ring_torus((0.0, 12.6, 0.0), 2.8, 0.78, M2, 5, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    # Flared deep royal gothic goblet cup (crisp flat-top inverted frustum so interior crimson orb pops cleanly!)
    sc.add_beveled_box((0.0, 16.4, 0.0), (8.2, 6.2, 8.2), 1.0, M1, 6, top_scale=1.68, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 19.6, 0.0), 7.2, 1.15, M2, 7, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)
    # Twin dramatic bat-wing gothic goblet ear-handles framing the upper cup!
    for sx in (-1.0, 1.0):
        wing = [(sx * 5.8, 15.8, 0.0), (sx * 10.2, 19.6, 0.0), (sx * 8.4, 23.4, 0.0)]
        sc.add_spline_tube(wing, [1.25, 1.2, 0.72], [1.05, 1.0, 0.62], M4, 8, n_rings=10, n_sides=6)
    # Brimming blazing scarlet blood-moon liquid crown + levitating faceted blood-diamond + front cup jewel (M3)!
    sc.sculpt_ellipsoid((0.0, 20.6, 0.0), (5.8, 2.4, 5.8), M3, 9, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((0.0, 23.8, 0.0), (3.6, 3.8, 3.6), M3, 10, n_sides=8)
    sc.add_faceted_gem((0.0, 16.4, 5.8), (2.2, 2.6, 1.5), M3, 11, n_sides=6)


def _sculpt_summon_e12_vampire_casket_key(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Summon #2: Iconic giant ornate gothic skeleton key with trefoil bat-winged bow, fluted shaft & triple bit teeth."""
    # Ornate gothic trefoil bat-winged skeleton key bow ring at top (+Y)!
    sc.add_ring_torus((0.0, 19.6, 0.0), 5.6, 1.6, M1, 1, n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-1.0, 1.0):
        wing = [(sx * 4.8, 19.4, 0.0), (sx * 9.8, 22.8, 0.0), (sx * 10.4, 17.8, 0.0)]
        sc.add_spline_tube(wing, [1.55, 1.45, 0.9], [1.25, 1.2, 0.75], M4, 2, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 19.6, 0.6), (3.4, 3.8, 2.4), M3, 3, n_sides=8)
    # Long fluted silver-iron gothic skeleton key shaft descending vertically!
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 14.6, 0.0), 1.75, 1.95, M2, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.6, 0.0), 2.8, 0.95, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 2.4, 0.0), (2.4, 2.0, 2.4), M1, 6, n_sides=6)
    # Bold notched triple-bit gothic coffin-lock key teeth projecting boldly to +X!
    sc.add_beveled_box((4.8, 6.4, 0.0), (8.0, 2.0, 2.6), 0.4, M1, 7)
    for bx, bh in ((3.2, 4.6), (6.0, 5.4), (8.4, 4.2)):
        sc.add_beveled_box((bx, 4.4, 0.0), (1.9, bh, 2.4), 0.35, M2, 8)
    sc.add_faceted_gem((6.0, 6.4, 1.6), (1.7, 1.7, 1.2), M3, 9, n_sides=4)


def _sculpt_relic_nosferatu_blood_crown(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Relic #1: Grand 5-spire jagged gothic blood-iron & silver vampire crown with crimson velvet inner cap & ruby."""
    rm = rot_x(16.0)
    sc.add_ring_torus((0.0, 7.2, 0.0), 8.2, 2.1, M1, 1, rot_mat=rm @ rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.2, 0.0), 7.8, 1.15, M2, 2, rot_mat=rm @ rot_x(90.0), n_seg=20, n_sides=6)
    # Plush crimson-velvet domed sovereign cap nestled inside the iron crown circlet
    sc.sculpt_ellipsoid((0.0, 11.4, -0.4), (6.8, 4.8, 6.4), M4, 3, relief=RELIEF_BROCADE)
    # 5 towering jagged gothic cathedral-lancet crown spikes (tallest center spire + flanking pairs!)
    spires = [
        (0.0, 6.8, 15.6, 2.2),
        (-5.2, 4.8, 11.8, 1.8),
        (5.2, 4.8, 11.8, 1.8),
        (-7.8, -0.8, 9.8, 1.65),
        (7.8, -0.8, 9.8, 1.65),
    ]
    for si, (sx, sz, sh, sr) in enumerate(spires):
        sc.add_crystal_prism((sx, 8.6, sz), (sx * 0.02, 0.99, sz * 0.02), sh, sr, M2 if si == 0 else M1, 4 + si, n_sides=4, tip_frac=0.45)
    # Blazing sovereign scarlet blood-diamond centered at crown brow!
    sc.add_faceted_gem((0.0, 14.8, 6.4), (3.4, 4.4, 2.4), M3, 9, n_sides=6)
    for sx in (-4.8, 4.8):
        sc.add_faceted_gem((sx, 11.6, 5.6), (1.8, 2.2, 1.5), M3, 10, n_sides=6)


def _sculpt_relic_crimson_organ_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Relic #2: Majestic 5-pipe fanned cathedral pipe-organ shrine on winged curved crimson soundbox & glowing heart."""
    # Curved baroque crimson-iron soundbox base with twin sweeping silver gothic scroll wings!
    sc.add_beveled_box((0.0, 5.2, 0.0), (16.4, 5.6, 8.4), 1.0, M1, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=1.12)
    for sx in (-1.0, 1.0):
        wing = [(sx * 7.6, 6.4, 0.0), (sx * 11.4, 11.2, 0.0), (sx * 9.8, 16.6, 0.0)]
        sc.add_spline_tube(wing, [1.65, 1.5, 0.95], [1.35, 1.25, 0.8], M2, 2, n_rings=12, n_sides=6)
    # Symmetrical 5-pipe fanned cathedral organ rank towering majestically behind the crimson heart!
    for pi, (px, top_y, rad) in enumerate(((-6.8, 17.6, 1.65), (-3.4, 21.4, 1.85), (0.0, 24.8, 2.15), (3.4, 21.4, 1.85), (6.8, 17.6, 1.65))):
        sc.sculpt_capsule((px, 7.6, -1.6), (px, top_y, -1.6), rad, rad, M2 if pi % 2 == 0 else M4, 3 + pi, flat_caps=True)
        sc.add_ring_torus((px, top_y - 0.5, -1.6), rad * 1.15, 0.6, M1, 8, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    # Blazing pulsing crimson resonance heart-core framed in silver gothic arch on front!
    sc.add_ring_torus((0.0, 13.4, 2.4), 4.8, 1.1, M1, 9, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 2.8), (3.8, 4.6, 2.8), M3, 10, n_sides=8)


def _sculpt_relic_vampire_fang_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Relic #3: Heroic 3/4 tilted heavy gothic silver signet ring crowned by twin ivory vampire fangs gripping ruby."""
    rm = rot_x(24.0) @ rot_y(-18.0)
    # Heavy carved gothic blood-iron & silver signet ring shank tilted proudly
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.6, 2.35, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.6, 0.0), 8.2, 1.0, M2, 2, rot_mat=rm, n_seg=20, n_sides=6)
    # Raised ornate octagonal gothic signet bezel shoulder atop the ring!
    sc.add_beveled_box((0.0, 17.6, 2.0), (10.2, 5.4, 7.2), 1.0, M4, 3, rot_mat=rm)
    # Twin curved gleaming white-ivory vampire fangs arching upward around a blazing crimson signet ruby!
    for sx in (-1.0, 1.0):
        fang = [(sx * 4.2, 18.2, 2.8), (sx * 5.0, 22.0, 3.6), (sx * 2.4, 24.8, 4.2)]
        sc.add_spline_tube(fang, [1.55, 1.2, 0.45], [1.35, 1.05, 0.4], M2, 4, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 19.6, 3.4), (3.8, 4.0, 3.0), M3, 5, n_sides=8)


def _sculpt_relic_bloodmoon_stained_rose(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Relic #4: Circular 8-spoke cathedral rose-window medallion framed in gothic iron wheel with scarlet petals."""
    # Outer heavy wrought-iron gothic rose-window tracery rim + inner silver mullion ring!
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.8, 1.8, M1, 1, n_seg=24, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.0, 0.0), 5.6, 0.95, M2, 2, n_seg=20, n_sides=6)
    # 8 radial silver mullions + 8 glowing blood-crimson stained rose petals between spokes!
    for si in range(8):
        sa = si * math.tau / 8.0
        ca, sa_s = math.cos(sa), math.sin(sa)
        sc.sculpt_capsule((0.0, 13.0, 0.0), (ca * 8.6, 13.0 + sa_s * 8.6, 0.0), 0.95, 0.85, M2, 3)
        pa = sa + math.tau / 16.0
        sc.add_faceted_gem((math.cos(pa) * 6.4, 13.0 + math.sin(pa) * 6.4, 0.0), (1.9, 1.9, 1.5), M3, 4, n_sides=6)
        # Outer subtle gothic trefoil crockets on the 4 cardinal axes
        if si % 2 == 0:
            sc.add_crystal_prism((ca * 9.6, 13.0 + sa_s * 9.6, 0.0), (ca, sa_s, 0.0), 3.0, 1.2, M4, 5, n_sides=4)
    # Central blazing crimson bloodmoon rosette core
    sc.add_faceted_gem((0.0, 13.0, 0.6), (3.2, 3.2, 2.2), M3, 6, n_sides=8)


def _sculpt_relic_gothic_bat_candelabra(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Relic #5: Sweeping 3-branch wrought blood-iron candelabra with bat-wing brace & 3 candle-gold flames."""
    # Tripod-flared gothic iron candelabra base & fluted central column
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 4.6, 0.0), 6.8, 2.8, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 16.8, 0.0), 1.85, 1.55, M1, 2, flat_caps=True)
    # Sweeping gothic iron bat-wing scroll branches curving out left & right to hold outer candles!
    for sx in (-1.0, 1.0):
        arm = [(0.0, 11.2, 0.0), (sx * 5.2, 10.0, 0.0), (sx * 8.6, 13.6, 0.0), (sx * 8.2, 16.6, 0.0)]
        sc.add_spline_tube(arm, [1.45, 1.35, 1.25, 1.15], [1.25, 1.15, 1.05, 1.0], M2, 3, n_rings=14, n_sides=6)
        sc.add_ring_torus((sx * 8.2, 16.6, 0.0), 2.4, 0.75, M1, 4, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    sc.add_ring_torus((0.0, 17.6, 0.0), 2.6, 0.8, M1, 5, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    # 3 ivory wax tapers topped with blazing warm candle-gold teardrop flames!
    for cx, cy, ch in ((-8.2, 16.8, 4.0), (0.0, 17.8, 4.8), (8.2, 16.8, 4.0)):
        sc.sculpt_capsule((cx, cy, 0.0), (cx, cy + ch, 0.0), 1.35, 1.2, M4, 6, flat_caps=True)
        sc.add_crystal_prism((cx, cy + ch + 0.2, 0.0), (0.0, 1.0, 0.0), 3.4, 1.35, M3, 7, n_sides=6, tip_frac=0.55)


def _sculpt_relic_obsidian_coffin_crest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Relic #6: Iconic 6-sided tapered gothic obsidian coffin crest rimmed in silver with blazing crimson cross."""
    rm = rot_y(-12.0)
    # Unmistakable 6-sided vampire coffin silhouette: narrow base -> wide shoulders at y=16 -> narrow head at y=22!
    sc.add_beveled_box((0.0, 10.0, 0.0), (10.4, 13.0, 5.0), 1.0, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT, top_scale=1.45)
    sc.add_beveled_box((0.0, 19.6, 0.0), (15.0, 6.8, 5.0), 1.0, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT, top_scale=0.56)
    # Heavy hammered silver coffin iron-bands & skull-stud corners!
    for ry, rw in ((5.8, 11.2), (16.2, 15.8)):
        sc.add_beveled_box((0.0, ry, 0.2), (rw, 2.0, 5.6), 0.45, M2, 3, rot_mat=rm)
    # Tall bold glowing scarlet gothic cross emblazoned proudly across the coffin lid!
    sc.sculpt_capsule((0.0, 6.6, 2.8), (0.0, 20.6, 2.8), 1.35, 1.25, M3, 4, flat_caps=True)
    sc.sculpt_capsule((-5.0, 15.6, 2.8), (5.0, 15.6, 2.8), 1.3, 1.3, M3, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 15.6, 3.4), (2.4, 2.4, 1.6), M3, 6, n_sides=4)
    # Silver hanging ring at top head
    sc.add_ring_torus((0.0, 23.6, 0.0), 2.2, 0.75, M4, 7, n_seg=12, n_sides=6)


def _sculpt_relic_scarlet_velvet_medallion(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Relic #7: Pleated crimson-velvet gothic ribbon medal suspended from silver bar clasp framing octagonal rose seal."""
    # Ornate silver gothic horizontal suspension clasp bar at top (+Y)
    sc.add_beveled_box((0.0, 22.0, 0.0), (14.4, 2.8, 3.8), 0.6, M2, 1, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-7.2, 7.2):
        sc.add_faceted_gem((sx, 22.0, 0.0), (2.0, 2.2, 2.2), M4, 2, n_sides=6)
    # Pleated crimson-velvet gothic military ribbon drape hanging down to the medallion!
    sc.add_beveled_box((0.0, 17.6, -0.4), (10.6, 7.2, 2.6), 0.55, M1, 3, relief=RELIEF_NEMES_STRIPES, top_scale=1.12)
    # Hanging octagonal rose-gold & blood-iron vampire sovereign medallion with blazing magenta-scarlet core!
    sc.add_faceted_gem((0.0, 9.6, 0.2), (7.6, 7.6, 3.4), M4, 4, n_sides=8)
    sc.add_ring_torus((0.0, 9.6, 1.4), 7.2, 1.25, M2, 5, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 9.6, 2.6), (4.2, 4.6, 2.2), M3, 6, n_sides=8)
    # Pointed drop pendant jewel dangling at the bottom tip
    sc.add_crystal_prism((0.0, 2.6, 0.2), (0.0, -1.0, 0.0), 2.4, 1.5, M2, 7, n_sides=4)


def _sculpt_relic_nosferatu_blood_mirror(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Relic #8: Tall ornate gothic oval hand-mirror with twisted silver grip, bat-scroll brackets & violet-red glass."""
    # Twisted gothic silver-iron hand-mirror grip handle + pommel gem at bottom (-Y)
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 10.0, 0.0), 1.85, 2.2, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 2.2, 0.0), (2.6, 2.2, 2.6), M2, 2, n_sides=6)
    # Tall ornate oval gothic silver mirror frame & pointed gothic cathedral crest finial atop!
    oval = [
        (0.0, 9.6, 0.0), (-5.8, 12.4, 0.0), (-6.8, 16.6, 0.0), (-4.8, 21.2, 0.0),
        (0.0, 23.6, 0.0), (4.8, 21.2, 0.0), (6.8, 16.6, 0.0), (5.8, 12.4, 0.0), (0.0, 9.6, 0.0),
    ]
    sc.add_spline_tube(oval, [1.75] * 9, [1.55] * 9, M2, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=26, n_sides=8)
    sc.add_crystal_prism((0.0, 23.2, 0.0), (0.0, 1.0, 0.0), 3.4, 1.6, M1, 4, n_sides=4)
    # Twin curling dark-iron bat-scroll cheek ornaments flanking the oval mirror frame!
    for sx in (-1.0, 1.0):
        scrl = [(sx * 6.6, 13.6, 0.0), (sx * 9.8, 16.4, 0.0), (sx * 7.8, 19.6, 0.0)]
        sc.add_spline_tube(scrl, [1.25, 1.15, 0.85], [1.1, 1.0, 0.75], M4, 5, n_rings=10, n_sides=6)
    # Mesmerizing glowing vampire-violet & scarlet enchanted mirror glass surface!
    sc.sculpt_ellipsoid((0.0, 16.6, 0.2), (5.4, 6.2, 1.9), M3, 6, relief=RELIEF_GEL_CAUSTIC)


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
# 64 UNIQUE BATCH 08 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 GOTHIC BLOOD-IRON & CRIMSON NIGHT MATERIALS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 08 MATERIALS (B08_SHARED_MATS — strictly pre-B08!)
    # --------------------------------------------------------------------------
    {
        "id": "mat_blood_iron_ingot",
        "name": "Thỏi Huyết Thiết Gothic",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Thỏi hợp kim sắt đen luyện cùng quặng huyết tinh kẹp đai bạc gai dập ấn hồng ngọc — Vật liệu cốt lõi rèn vũ khí, bánh răng và lò thánh đường Gothic.",
        "sculpt": _fn_sculpt(
            _sculpt_blood_iron_ingot, {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_crimson_stained_glass",
        "name": "Kính Màu Huyết Nguyệt",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.98, 0.30, 0.48],
        "desc": "Ô kính vòm nhọn Gothic ghép mảnh hồng ngọc đỏ thẫm nẹp thanh chì bạc phát sáng ánh trăng máu dùng lắp cửa chớp quang học, ống chưng cất và chén triệu hồi.",
        "sculpt": _fn_sculpt(
            _sculpt_crimson_stained_glass, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "granite_slate"},
            emissive={3: EMI_RUBY_SCARLET}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_silver_stake_alloy",
        "name": "Hợp Kim Bạc Diệt Ma Cà Rồng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Bó ba cọc bạc rèn vát cạnh thắt đai huyết thiết khắc thánh tự lam ngọc chuyên dùng rèn bánh răng, cuộn dây bạc, bàn lắp ráp cọc và chìa khóa quan tài.",
        "sculpt": _fn_sculpt(
            _sculpt_silver_stake_alloy, {1: "silver", 2: "crimson_metal", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_NOCTURNE_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_gothic_organ_pipe",
        "name": "Ống Đàn Phong Cầm Huyết Sắt",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Bó bốn ống đàn phong cầm rời bằng đồng thau và huyết thiết thắt đôi dây da tối màu lộ khe cộng hưởng hồng ngọc đỏ rực dùng chế ống thổi gió, lưỡi gà cộng hưởng và lò nung phong cầm.",
        "sculpt": _fn_sculpt(
            _sculpt_gothic_organ_pipe, {1: "crimson_metal", 2: "brass", 3: "crimson_core", 4: "leather_dark"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_vampire_ruby_capacitor",
        "name": "Tụ Điện Hồng Ngọc Huyết Lệ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.30, 0.48],
        "desc": "Khối tụ điện lồng thép đen chứa đôi trụ hồng ngọc huyết lệ phóng tia lửa đỏ thẫm cung cấp điện áp cao cho cuộn cảm ứng, bộ hồi chuyển và Chén Thánh Huyết Nguyệt.",
        "sculpt": _fn_sculpt(
            _sculpt_vampire_ruby_capacitor, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "obsidian"},
            emissive={3: EMI_RUBY_SCARLET}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_gargoyle_basalt_plate",
        "name": "Phiến Đá Quỷ Thú Hộ Vệ",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.58, 0.22],
        "desc": "Tấm giáp đá bazan đen tạc đôi sừng quỷ thú nạm gọng sắt với cặp mắt hổ phách rực lửa dùng dựng đá đỉnh vòm, vỉ lò thánh đường, đài lửa và chìa khóa quan tài.",
        "sculpt": _fn_sculpt(
            _sculpt_gargoyle_basalt_plate, {1: "granite_slate", 2: "silver", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_EMBER_AMBER}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_nocturne_velvet_weave",
        "name": "Vải Nhung Dạ Khúc Đỏ Thẫm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.42, 0.84],
        "desc": "Sấp vải nhung đỏ thẫm thêu gấm quý tộc quấn trục gỗ gụ cài ghim hoa hồng phát quang dùng may ống thổi gió, khay lọc giả kim và tủ kho thánh tích.",
        "sculpt": _fn_sculpt(
            _sculpt_nocturne_velvet_weave, {1: "royal_velvet", 2: "silver", 3: "magenta_core", 4: "mahogany"},
            emissive={3: EMI_ROSE_MAGENTA}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_bloodmoon_lens_prism",
        "name": "Thấu Kính Lăng Kính Huyết Nguyệt",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Ống lăng kính bát giác thép đen viền bạc gắn chóp pha lê trăng máu khúc xạ ánh đêm dùng chế cửa chớp quang học, bình ma năng và chìa khóa triệu hồi.",
        "sculpt": _fn_sculpt(
            _sculpt_bloodmoon_lens_prism, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "obsidian"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-18.0, pitch=14.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS NOSFERATU DROP MATERIALS (optional non-blocking recipes!)
    {
        "id": "mat_nosferatu_blood_crystal",
        "name": "Huyết Tinh Bá Tước Nosferatu",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Cụm tinh thể huyết tinh sắc nhọn đâm xuyên nền đá hắc diện rơi từ Bá Tước Huyết Nguyệt Nosferatu — Tinh luyện Lò Nung Phong Cầm và Bình Bùng Nổ Huyết Bá Tước.",
        "sculpt": _fn_sculpt(
            _sculpt_nosferatu_blood_crystal, {1: "obsidian", 2: "crimson_metal", 3: "crimson_core", 4: "granite_slate"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_vampire_bat_membrane",
        "name": "Màng Cánh Dơi Quỷ Nosferatu",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.46, 1.0],
        "desc": "Tấm màng cánh dơi da đỏ thẫm căng trên khớp xương bạc sắc nhọn tỏa mạch tím ma quái rơi từ Bá Tước Huyết Nguyệt Nosferatu — Chế Ống Tiêm Cánh Dơi và Tủ Kho Nhung Đỏ.",
        "sculpt": _fn_sculpt(
            _sculpt_vampire_bat_membrane, {1: "royal_velvet", 2: "ivory_bone", 3: "void_core", 4: "silver"},
            emissive={3: EMI_VAMPIRE_VIOLET}, yaw=18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_gothic_silver_filigree",
        "name": "Hoa Văn Bạc Gothic Cổ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.50, 0.78, 1.0],
        "desc": "Lưới hoa văn ba lá chạm bạc tinh xảo khảm lam ngọc ánh trăng rơi từ Bá Tước Huyết Nguyệt Nosferatu — Dùng chế Trụ Tụ Điện Huyết Lệ và Bình Thợ Săn Ma Cà Rồng.",
        "sculpt": _fn_sculpt(
            _sculpt_gothic_silver_filigree, {1: "silver", 2: "rose_gold", 3: "potion_sapphire", 4: "dark_steel"},
            emissive={3: EMI_MOON_SAPPHIRE}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_crimson_nocturne_essence",
        "name": "Tinh Hoa Dạ Khúc Đỏ Thẫm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.42, 0.84],
        "desc": "Dải tinh hoa dạ khúc đỏ-tím xoắn ốc bay lên từ vòng lư hương sắt đen rơi từ Bá Tước Huyết Nguyệt Nosferatu — Dùng dựng Bàn Thờ Thánh Tích và Bình Tụ Quang Trăng Máu.",
        "sculpt": _fn_sculpt(
            _sculpt_crimson_nocturne_essence, {1: "dark_steel", 2: "silver", 3: "magenta_core", 4: "void_purple"},
            emissive={3: EMI_ROSE_MAGENTA}, yaw=20.0, pitch=16.0,
        ),
    },

    #    #13..#28 = 16 CRAFTED ADVANCED GOTHIC BLOOD-IRON TECH MATERIALS (0 dead-ends, incl. 3 blueprints!)
    {
        "id": "mat_blood_iron_gearwheel",
        "name": "Bánh Răng Huyết Thiết Gothic",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Cặp bánh răng huyết thiết răng nhọn ăn khớp nhông bạc trên cầu thép chéo truyền động cho Bộ Hồi Chuyển, Ống Đồ Án Huyết Thiết và Ống Tiêm Ép Xung.",
        "sculpt": _fn_sculpt(
            _sculpt_blood_iron_gearwheel, {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cathedral_bellows_unit",
        "name": "Ống Thổi Gió Đại Thánh Đường",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.58, 0.22],
        "desc": "Ống thổi gió xếp nếp nhung đỏ kẹp ván gỗ gụ gắn vòi đồng thau phun tia lửa cam thổi bùng nhiệt lượng cho Lò Rèn Thánh Đường và Bình Cuồng Nộ Đêm Đỏ Thẫm.",
        "sculpt": _fn_sculpt(
            _sculpt_cathedral_bellows_unit, {1: "mahogany", 2: "brass", 3: "flame_core", 4: "royal_velvet"},
            emissive={3: EMI_EMBER_AMBER}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_crimson_pneumatic_valve",
        "name": "Van Áp Suất Huyết Khí",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.58, 0.22],
        "desc": "Cụm ống chữ T huyết thiết gắn vô lăng bốn nan đỏ và đồng hồ áp kế cam điều tiết luồng khí nén cho Hộp Đinh Tán, Bàn Lắp Ráp Cọc Bạc và các ống tiêm chiến đấu.",
        "sculpt": _fn_sculpt(
            _sculpt_crimson_pneumatic_valve, {1: "dark_steel", 2: "silver", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_EMBER_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_silver_wire_spool",
        "name": "Cuộn Dây Bạc Dẫn Huyết Điện",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Cuộn dây bạc xoắn kép phát quang lam quấn trên trục thép bát giác truyền xung điện ổn định cho Bộ Hồi Chuyển, Đe Rèn Chuông, Ống Tiêm Cánh Dơi và Bình Khiên Băng Bạc.",
        "sculpt": _fn_sculpt(
            _sculpt_silver_wire_spool, {1: "dark_steel", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            emissive={3: EMI_NOCTURNE_CYAN}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_gothic_clockwork_escapement",
        "name": "Bộ Hồi Chuyển Tháp Chuông Đêm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.30, 0.48],
        "desc": "Càng vòm nhọn huyết thiết gài bánh cóc bạc cùng quả lắc hồng ngọc giữ nhịp chuông đêm chính xác cho Tháp Tín Hiệu Huyết Nguyệt, Ống Tiêm Cánh Dơi và Huyết Thanh Dạ Khúc.",
        "sculpt": _fn_sculpt(
            _sculpt_gothic_clockwork_escapement, {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "obsidian"},
            emissive={3: EMI_RUBY_SCARLET}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_vampire_coil_inductor",
        "name": "Cuộn Cảm Ứng Ma Cà Rồng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.42, 0.84],
        "desc": "Lõi biến áp hắc diện quấn bốn vòng đồng hồng gắn càng phóng điện đỏ tím khuếch đại dòng năng lượng cho Trụ Tụ Điện Huyết Lệ và Ống Tiêm Ép Xung Huyết Thiết.",
        "sculpt": _fn_sculpt(
            _sculpt_vampire_coil_inductor, {1: "rose_gold", 2: "silver", 3: "magenta_core", 4: "obsidian"},
            emissive={3: EMI_ROSE_MAGENTA}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_basalt_arch_keystone",
        "name": "Đá Đỉnh Vòm Quỷ Thú Basalt",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Khối đá đỉnh vòm hình thang ngược bằng bazan đen nẹp đai bạc khắc huy hiệu huyết ấn kiên cố dùng dựng Bàn Thờ Thánh Tích, Bản Vẽ Lò Thánh Đường và Bình Hộ Thuẫn.",
        "sculpt": _fn_sculpt(
            _sculpt_basalt_arch_keystone, {1: "granite_slate", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_nocturne_acoustic_reed",
        "name": "Lưỡi Gà Cộng Hưởng Phong Cầm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.46, 1.0],
        "desc": "Thanh cộng hưởng sắt đỏ lắp ba lưỡi gà bạc xếp bậc rung sóng âm ánh tím dùng chế Sổ Sơ Đồ Đêm Đỏ Thẫm, Lò Nung Ống Phong Cầm và Bình Bầu Dòng Chảy.",
        "sculpt": _fn_sculpt(
            _sculpt_nocturne_acoustic_reed, {1: "crimson_metal", 2: "silver", 3: "void_core", 4: "dark_steel"},
            emissive={3: EMI_VAMPIRE_VIOLET}, yaw=18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_blood_distiller_coil",
        "name": "Ống Chưng Cất Huyết Tương",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.98, 0.34],
        "desc": "Nồi chưng cất đồng đỏ ba chân gắn vòi xoắn bạc chắt lọc từng giọt tinh chất xanh ngọc làm nền chế Khay Lọc Nhung Đỏ, bình sinh lực, bình ma năng và bát song dược.",
        "sculpt": _fn_sculpt(
            _sculpt_blood_distiller_coil, {1: "copper", 2: "silver", 3: "lime_core", 4: "dark_steel"},
            emissive={3: EMI_ALCHEMIC_EMERALD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_gothic_rivet_cassette",
        "name": "Hộp Đinh Tán Huyết Thiết",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.30, 0.48],
        "desc": "Hộp cơ khí thép đen mở nắp xếp ngay ngắn hàng đinh tán mũi bạc và chốt khóa đỏ thẫm dùng chế tạo Ống Đựng Đồ Án Huyết Thiết và Bàn Thiết Kế Kỹ Sư Gothic.",
        "sculpt": _fn_sculpt(
            _sculpt_gothic_rivet_cassette, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "crimson_metal"},
            emissive={3: EMI_RUBY_SCARLET}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cathedral_furnace_grate",
        "name": "Vỉ Lửa Thánh Đường Huyết Thiết",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.58, 0.22],
        "desc": "Cửa vỉ vòm nhọn năm thanh giáo thép đen chắn lò than rực lửa cam chuyên dùng dựng Lò Rèn Thánh Đường, Cuộn Bản Vẽ Lò và Bình Cuồng Nộ Đêm Đỏ Thẫm.",
        "sculpt": _fn_sculpt(
            _sculpt_cathedral_furnace_grate, {1: "granite_slate", 2: "silver", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_EMBER_AMBER}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_crimson_optical_shutter",
        "name": "Cửa Chớp Quang Học Huyết Nguyệt",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Khung cửa chớp vòm nhọn thép đen mở rộng đôi cánh gấm bạc để lộ lõi thấu kính trăng máu rực rỡ dùng lắp Tháp Tín Hiệu, Sổ Sơ Đồ Đêm Đỏ Thẫm và Bình Tụ Quang.",
        "sculpt": _fn_sculpt(
            _sculpt_crimson_optical_shutter, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "crimson_metal"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_velvet_filter_press",
        "name": "Khay Lọc Nhung Giả Kim Đỏ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.46, 1.0],
        "desc": "Khay ép lọc vuông viền đồng thau hai quai lót nhung đỏ ủ tinh thể nhựa tím dùng tinh chế Ống Tinh Chất Dạ Khúc Lam, Bình Bầu Phong Cầm và Tủ Kho Nhung Đỏ.",
        "sculpt": _fn_sculpt(
            _sculpt_velvet_filter_press, {1: "brass", 2: "royal_velvet", 3: "void_core", 4: "silver"},
            emissive={3: EMI_VAMPIRE_VIOLET}, yaw=-16.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_blueprint_cathedral_forge",
        "name": "Cuộn Bản Vẽ Lò Thánh Đường",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Cuộn giấy da cổ căng trên đôi trục bạc vẽ nổi sơ đồ tháp chuông vòm nhọn phát sáng đỏ thẫm hướng dẫn xây dựng Lò Rèn Thánh Đường và Bàn Thiết Kế Kỹ Sư Gothic.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_cathedral_forge, {1: "parchment", 2: "silver", 3: "crimson_core", 4: "crimson_metal"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_blueprint_gothic_bench",
        "name": "Ống Đựng Đồ Án Huyết Thiết",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.30, 0.48],
        "desc": "Ống bát giác hắc diện bịt nắp bạc đóng triện cánh dơi hồng ngọc lưu giữ bản vẽ chế tác Bàn Lắp Ráp Cọc Bạc và Đe Rèn Chuông Thánh Đường.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_gothic_bench, {1: "obsidian", 2: "silver", 3: "crimson_core", 4: "crimson_metal"},
            emissive={3: EMI_RUBY_SCARLET}, yaw=20.0, pitch=14.0, tilt=-32.0,
        ),
    },
    {
        "id": "mat_blueprint_nocturne_altar",
        "name": "Sổ Khóa Sơ Đồ Đêm Đỏ Thẫm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Cặp bìa nhung đỏ nạm góc bạc mở góc chữ V phóng chiếu sơ đồ hoa hồng ánh trăng lam hướng dẫn dựng Bàn Thờ Thánh Tích và Đài Lửa Quỷ Thú Hộ Vệ.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_nocturne_altar, {1: "royal_velvet", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_NOCTURNE_CYAN}, yaw=-16.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, BLOOD-IRON STIMPACKS & NOCTURNE ELIXIRS (kind: "consumable")
    #    #29..#34 = 2 Vitality (+210/+270 Máu) + 2 Mana (+195/+250 Mana) + 2 Dual vessels
    #    #35..#44 = 10 Combat Stimpacks/Elixirs (100% player_2d3d.gd parity, 265..320s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_bloodmoon_vitality_flask",
        "name": "Bình Sinh Lực Huyết Nguyệt",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 210,
        "glow": [1.0, 0.26, 0.40],
        "desc": "Hồi ngay 210 Máu — Bình giọt lệ cổ hẹp nút bần bọc nan sắt đen chứa tinh dịch huyết nguyệt khôi phục sinh lực tức thì giữa đêm đỏ thẫm.",
        "sculpt": _fn_sculpt(
            _sculpt_bloodmoon_vitality_flask, {1: "dark_steel", 2: "oak_wood", 3: "potion_crimson", 4: "glass_ice"},
            emissive={3: EMI_BLOOD_CRIMSON}, spec_mats={1, 4}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_nosferatu_blood_injector",
        "name": "Ống Tiêm Huyết Tương Gothic",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 270,
        "glow": [0.98, 0.30, 0.48],
        "desc": "Hồi ngay 270 Máu — Ống tiêm cơ khí tay cầm cánh dơi thép đen gắn kim bạc bơm huyết tương tinh lọc tái tạo sinh lực mạnh mẽ giữa chiến trận.",
        "sculpt": _fn_sculpt(
            _sculpt_nosferatu_blood_injector, {1: "dark_steel", 2: "crimson_metal", 3: "crimson_core", 4: "silver"},
            emissive={3: EMI_RUBY_SCARLET}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_moonlight_mana_decanter",
        "name": "Bình Ma Năng Nguyệt Bạc",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 195,
        "glow": [0.50, 0.78, 1.0],
        "desc": "Hồi ngay 195 Mana — Bình lục giác cổ dài viền bạc nút bần chứa dịch ánh trăng cô đặc nạp đầy ma năng cho kỹ sư và pháp sư.",
        "sculpt": _fn_sculpt(
            _sculpt_moonlight_mana_decanter, {1: "silver", 2: "oak_wood", 3: "potion_sapphire", 4: "chrono_navy"},
            emissive={3: EMI_MOON_SAPPHIRE}, spec_mats={1, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_nocturne_mana_ampoule",
        "name": "Ống Tinh Chất Dạ Khúc Lam",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 250,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Hồi ngay 250 Mana — Ống thủy tinh đồng hồ cát bọc lồng bạc cổ nút bần chứa tinh chất dạ khúc thanh khiết tiếp sức thi triển kỹ năng liên tục.",
        "sculpt": _fn_sculpt(
            _sculpt_nocturne_mana_ampoule, {1: "silver", 2: "oak_wood", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_NOCTURNE_CYAN}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_cathedral_vials",
        "name": "Giá Kép Song Dược Thánh Đường",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 215,
        "mana": 200,
        "glow": [0.72, 0.58, 0.96],
        "desc": "Hồi ngay 215 Máu và 200 Mana — Giá sắt Gothic đỡ đôi ống thủy tinh cổ hẹp nút bần chứa song dược huyết đỏ tái sinh và lam ngọc hồi ma năng.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_cathedral_vials, {1: "dark_steel", 2: "crimson_core", 3: "cyan_core", 4: "oak_wood"},
            emissive={2: EMI_BLOOD_CRIMSON, 3: EMI_NOCTURNE_CYAN}, spec_mats={1}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_crimson_basins",
        "name": "Bát Song Dược Huyết Nguyệt",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 275,
        "mana": 255,
        "glow": [0.76, 0.56, 0.96],
        "desc": "Hồi ngay 275 Máu và 255 Mana — Bát thấp rộng hai quai bạc viền hắc diện chia đôi hồ song mật huyết đỏ và nguyệt lam hồi phục toàn diện.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_crimson_basins, {1: "silver", 2: "obsidian", 3: "cyan_core", 4: "crimson_core", 5: "rose_gold"},
            emissive={3: EMI_NOCTURNE_CYAN, 4: EMI_BLOOD_CRIMSON}, spec_mats={1, 2}, yaw=18.0, pitch=18.0,
        ),
    },
    {
        "id": "cons_stim_bloodiron_overdrive",
        "name": "Ống Tiêm Ép Xung Huyết Thiết",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 285.0,
        "mana": 80,
        "glow": [1.0, 0.82, 0.28],
        "desc": "Hồi 80 Mana và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Ô Tháp pháo trong 285 giây) thúc đẩy giàn pháo huyết thiết đạt cực hạn!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_bloodiron_overdrive, {1: "crimson_metal", 2: "silver", 3: "gold_core", 4: "dark_steel"},
            emissive={3: EMI_CANDLE_GOLD}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_nosferatu_surge",
        "name": "Bình Bùng Nổ Huyết Bá Tước",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 320.0,
        "heal": 105,
        "glow": [1.0, 0.26, 0.40],
        "desc": "Hồi 105 Máu và kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 Máu/giây trong 320 giây) — Tinh luyện từ Huyết Tinh Bá Tước Huyết Nguyệt Nosferatu!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_nosferatu_surge, {1: "obsidian", 2: "silver", 3: "crimson_core", 4: "oak_wood"},
            emissive={3: EMI_BLOOD_CRIMSON}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_gargoyle_ward",
        "name": "Bình Hộ Thuẫn Quỷ Thú Đá",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 300.0,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 300 giây) từ bình dẹt đá bazan đai bạc cổ nút bần kiên cố!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_gargoyle_ward, {1: "granite_slate", 2: "silver", 3: "cyan_core", 4: "crimson_metal", 5: "oak_wood"},
            emissive={3: EMI_NOCTURNE_CYAN}, spec_mats={2, 4}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_bloodmoon_focus",
        "name": "Bình Tụ Quang Trăng Máu",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 315.0,
        "glow": [0.80, 0.46, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 Mana/giây và giảm 16% tiêu hao Mana trong 315 giây) — Chưng cất từ Tinh Hoa Dạ Khúc của Bá Tước Huyết Nguyệt Nosferatu!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_bloodmoon_focus, {1: "silver", 2: "glass_ice", 3: "void_core", 4: "obsidian"},
            emissive={3: EMI_VAMPIRE_VIOLET}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_batwing_haste",
        "name": "Ống Tiêm Siêu Tốc Cánh Dơi",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 275.0,
        "glow": [0.46, 0.98, 0.34],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 275 giây) — Tinh chế từ Màng Cánh Dơi Quỷ của Bá Tước Huyết Nguyệt Nosferatu thúc đẩy phản xạ chớp nhoáng!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_batwing_haste, {1: "silver", 2: "royal_velvet", 3: "lime_core", 4: "dark_steel"},
            emissive={3: EMI_ALCHEMIC_EMERALD}, yaw=-22.0, pitch=14.0, tilt=-38.0,
        ),
    },
    {
        "id": "cons_elixir_organ_aether",
        "name": "Bình Bầu Dòng Chảy Phong Cầm",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 295.0,
        "mana": 90,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Hồi 90 Mana và kích hoạt Dòng Chảy Aether (+8 Mana/giây và giảm 20% tiêu hao Mana trong 295 giây) hòa điệu ma lực ngân vang từ đại phong cầm Gothic!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_organ_aether, {1: "rose_gold", 2: "oak_wood", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_NOCTURNE_CYAN}, spec_mats={1}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_nocturne_instinct",
        "name": "Huyết Thanh Bản Năng Dạ Khúc",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 280.0,
        "glow": [0.98, 0.42, 0.84],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 280 giây) đánh thức giác quan săn đêm sắc bén dưới màn sương đỏ thẫm!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_nocturne_instinct, {1: "silver", 2: "oak_wood", 3: "magenta_core", 4: "glass_ice"},
            emissive={3: EMI_ROSE_MAGENTA}, spec_mats={1, 4}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_vampire_hunter",
        "name": "Bình Thợ Săn Ma Cà Rồng",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 310.0,
        "glow": [0.80, 0.46, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Không (+30% Sát thương và +18% Chí mạng trong 310 giây) — Tinh luyện từ Hoa Văn Bạc Gothic của Bá Tước Huyết Nguyệt Nosferatu!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_vampire_hunter, {1: "silver", 2: "rose_gold", 3: "void_core", 4: "obsidian"},
            emissive={3: EMI_VAMPIRE_VIOLET}, spec_mats={1, 2}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_silver_cryo_shield",
        "name": "Bình Khiên Băng Bạc Thánh Đường",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "cryo_shield",
        "buff_duration": 290.0,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Kích hoạt Khiên Băng Giá (+12 Giáp và +50% Phản sát thương trong 290 giây) bao phủ lớp băng bạc lạnh thấu xương phản đòn mọi kẻ thù áp sát!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_silver_cryo_shield, {1: "leather_dark", 2: "silver", 3: "cyan_core", 4: "dark_steel", 5: "oak_wood"},
            emissive={3: EMI_NOCTURNE_CYAN}, spec_mats={2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_crimson_fury",
        "name": "Bình Cuồng Nộ Đêm Đỏ Thẫm",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 265.0,
        "glow": [1.0, 0.26, 0.40],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 265 giây) khơi dậy ngọn lửa huyết chiến dữ dội trong bầu rượu sắt đen một quai!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_crimson_fury, {1: "crimson_metal", 2: "obsidian", 3: "crimson_core", 4: "oak_wood", 5: "bronze"},
            emissive={3: EMI_BLOOD_CRIMSON}, spec_mats={1, 5}, yaw=18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE GOTHIC BLOOD-IRON & CRIMSON NIGHT STRUCTURES (kind: "structure")
    #    Uses verified struct_ids: furnace, workbench, torch_brazier, wall_pillar
    # --------------------------------------------------------------------------
    {
        "id": "struct_bloodiron_cathedral_forge",
        "name": "Lò Rèn Thánh Đường Huyết Thiết 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.58, 0.22],
        "desc": "Chuột phải đặt lò rèn thánh đường bazan gắn ống khói chóp nhọn lệch cánh và miệng lò lửa cam đỏ — Hoạt động như Lò Nung rèn huyết thiết Gothic.",
        "sculpt": _fn_sculpt(
            _sculpt_bloodiron_cathedral_forge, {1: "granite_slate", 2: "crimson_metal", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_EMBER_AMBER}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_gothic_drafting_desk",
        "name": "Bàn Thiết Kế Kỹ Sư Gothic 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải đặt bàn thiết kế gỗ gụ hai khoang trải cuộn bản vẽ, mô hình ống phong cầm và đèn bạc ánh lam — Hoạt động như Bàn Chế Tạo khí tài Gothic.",
        "sculpt": _fn_sculpt(
            _sculpt_gothic_drafting_desk, {1: "mahogany", 2: "silver", 3: "cyan_core", 4: "parchment", 5: "dark_steel"},
            emissive={3: EMI_NOCTURNE_CYAN}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_silver_stake_bench",
        "name": "Bàn Lắp Ráp Cọc Bạc Gothic 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Chuột phải đặt bàn lắp ráp huyết thiết có ê-tô kẹp cọc bạc, đôi tụ hồng ngọc và cần cẩu giàn — Hoạt động như Bàn Chế Tạo vũ khí săn đêm.",
        "sculpt": _fn_sculpt(
            _sculpt_silver_stake_bench, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "crimson_metal"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_organ_pipe_smelter",
        "name": "Lò Nung Ống Phong Cầm 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.58, 0.22],
        "desc": "Chuột phải đặt lò nung kẹp đôi ống phong cầm khói cao rèn từ Huyết Tinh Bá Tước Huyết Nguyệt Nosferatu — Hoạt động như Lò Nung siêu nhiệt.",
        "sculpt": _fn_sculpt(
            _sculpt_organ_pipe_smelter, {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "crimson_metal"},
            emissive={3: EMI_EMBER_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_crimson_relic_altar",
        "name": "Bàn Thờ Thánh Tích Huyết Nguyệt 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.80, 0.46, 1.0],
        "desc": "Chuột phải đặt bàn thờ bốn chân bazan phủ nhung đỏ nâng phiến cổ tự tím từ Tinh Hoa Dạ Khúc Nosferatu — Hoạt động như Bàn Chế Tạo thánh tích.",
        "sculpt": _fn_sculpt(
            _sculpt_crimson_relic_altar, {1: "granite_slate", 2: "royal_velvet", 3: "void_core", 4: "silver"},
            emissive={3: EMI_VAMPIRE_VIOLET}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_gargoyle_brazier_beacon",
        "name": "Đài Lửa Quỷ Thú Hộ Vệ 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Chuột phải đặt đình bốn cột vòm nhọn bazan trên bệ bậc thang thắp sáng tinh thể huyết lửa đỏ rực soi sáng quảng trường đêm.",
        "sculpt": _fn_sculpt(
            _sculpt_gargoyle_brazier_beacon, {1: "granite_slate", 2: "crimson_metal", 3: "crimson_core", 4: "obsidian"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_bloodmoon_signal_spire",
        "name": "Tháp Tín Hiệu Huyết Nguyệt 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.98, 0.30, 0.48],
        "desc": "Chuột phải đặt tháp tiếp sóng Gothic gắn đôi chảo kính màu huyết nguyệt đối xứng và mũi thu phát hồng ngọc dẫn tín hiệu quanh pháo đài.",
        "sculpt": _fn_sculpt(
            _sculpt_bloodmoon_signal_spire, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "granite_slate"},
            emissive={3: EMI_RUBY_SCARLET}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_velvet_reliquary_vault",
        "name": "Tủ Kho Thánh Tích Nhung Đỏ 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải dựng kho niêm phong hai cánh nhung đỏ bọc màng cánh dơi Nosferatu gài thanh khóa bạc bảo vệ bức tường thánh đường căn cứ.",
        "sculpt": _fn_sculpt(
            _sculpt_velvet_reliquary_vault, {1: "obsidian", 2: "silver", 3: "cyan_core", 4: "royal_velvet"},
            emissive={3: EMI_NOCTURNE_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_vampire_capacitor_pylon",
        "name": "Trụ Tụ Điện Huyết Lệ 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.98, 0.42, 0.84],
        "desc": "Chuột phải dựng trụ bazan hình thang gắn cánh phóng điện bạc chạm Hoa Văn Bạc Nosferatu dẫn dòng huyết điện đỏ tím rực rỡ.",
        "sculpt": _fn_sculpt(
            _sculpt_vampire_capacitor_pylon, {1: "granite_slate", 2: "silver", 3: "magenta_core", 4: "obsidian"},
            emissive={3: EMI_ROSE_MAGENTA}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_gothic_bell_anvil",
        "name": "Đe Rèn Chuông Thánh Đường 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Chuột phải đặt đe rèn huyết thiết hai sừng bọc mặt bạc kèm búa thợ rèn trên bệ bazan — Hoạt động như Bàn Chế Tạo rèn giáp và khí cụ Gothic.",
        "sculpt": _fn_sculpt(
            _sculpt_gothic_bell_anvil, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "granite_slate"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 2 BOSS NOSFERATU SUMMONS & 8 UNCRAFTABLE BOSS NOSFERATU RELICS
    #    #55..#56 = Craftable STRICTLY from pre-B08 + B08_SHARED_MATS (0 boss-drop lock!)
    #    #57..#64 = 8 Bespoke Boss Nosferatu Loot Relics (exact loot IDs!)
    # --------------------------------------------------------------------------
    {
        "id": "summon_e12_crimson_goblet",
        "name": "Chén Thánh Huyết Nguyệt Nosferatu",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e12_crimson_count_nosferatu",
        "held_style": "raised",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Chuột phải nâng cao Chén Thánh chân cao bằng huyết thiết và bạc đầy ắp huyết nguyệt đỏ rực để triệu hồi Bá Tước Huyết Nguyệt Nosferatu!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_e12_crimson_goblet, {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "obsidian"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "summon_e12_vampire_casket_key",
        "name": "Chìa Khóa Quan Tài Bá Tước",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e12_crimson_count_nosferatu",
        "held_style": "raised",
        "glow": [0.80, 0.46, 1.0],
        "desc": "Chuột phải xoay Chìa Khóa Quan Tài cánh dơi khảm ngọc tím mở phong ấn hầm mộ Gothic, triệu hồi Bá Tước Huyết Nguyệt Nosferatu!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_e12_vampire_casket_key, {1: "crimson_metal", 2: "silver", 3: "void_core", 4: "dark_steel"},
            emissive={3: EMI_VAMPIRE_VIOLET}, yaw=16.0, pitch=12.0, tilt=-28.0,
        ),
    },
    {
        "id": "relic_e12_nosferatu_blood_crown",
        "name": "Vương Miện Huyết Thống Nosferatu",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Chiến lợi phẩm Bá Tước Huyết Nguyệt Nosferatu — Vương miện năm mũi giáo huyết thiết và bạc lót mũ nhung đỏ nạm viên kim cương máu uy nghiêm.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_nosferatu_blood_crown, {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "royal_velvet"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e12_crimson_organ_core",
        "name": "Lõi Đại Phong Cầm Đỏ Thẫm",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.98, 0.30, 0.48],
        "desc": "Thánh tích Bá Tước Huyết Nguyệt Nosferatu — Cụm năm ống đại phong cầm xếp cánh đặt trên hòm cộng hưởng có cánh bạc ôm trái tim hồng ngọc rung ngân.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_crimson_organ_core, {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "brass"},
            emissive={3: EMI_RUBY_SCARLET}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e12_vampire_fang_signet",
        "name": "Nhẫn Ấn Nanh Bạc Nosferatu",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Chiến lợi phẩm Bá Tước Huyết Nguyệt Nosferatu — Chiếc nhẫn ấn huyết thiết dày bản vươn đôi nanh ngà bạc kẹp chặt viên hồng ngọc trăng máu chói lọi.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_vampire_fang_signet, {1: "crimson_metal", 2: "ivory_bone", 3: "crimson_core", 4: "dark_steel"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e12_bloodmoon_stained_rose",
        "name": "Hoa Hồng Kính Màu Huyết Nguyệt",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.30, 0.48],
        "desc": "Thánh tích Bá Tước Huyết Nguyệt Nosferatu — Cửa sổ hoa hồng tám nan bạc lồng trong bánh xe sắt Gothic ghép tám cánh kính hồng ngọc rực sáng.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_bloodmoon_stained_rose, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "crimson_metal"},
            emissive={3: EMI_RUBY_SCARLET}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e12_gothic_bat_candelabra",
        "name": "Chân Nến Cánh Dơi Thánh Đường",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.82, 0.28],
        "desc": "Chiến lợi phẩm Bá Tước Huyết Nguyệt Nosferatu — Chân nến ba nhánh sắt rèn uốn dáng cánh dơi nâng ba cây nến ngà bừng sáng ngọn lửa vàng ấm.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_gothic_bat_candelabra, {1: "dark_steel", 2: "crimson_metal", 3: "gold_core", 4: "ivory_bone"},
            emissive={3: EMI_CANDLE_GOLD}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e12_obsidian_coffin_crest",
        "name": "Huy Hiệu Quan Tài Hắc Diện Thạch",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.26, 0.40],
        "desc": "Thánh tích Bá Tước Huyết Nguyệt Nosferatu — Khiên huy hiệu lục giác dáng quan tài đá hắc diện nẹp đai bạc khắc nổi thập tự huyết tinh rực cháy.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_obsidian_coffin_crest, {1: "obsidian", 2: "silver", 3: "crimson_core", 4: "crimson_metal"},
            emissive={3: EMI_BLOOD_CRIMSON}, yaw=18.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e12_scarlet_velvet_medallion",
        "name": "Huân Chương Nhung Đỏ Bá Tước",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.42, 0.84],
        "desc": "Chiến lợi phẩm Bá Tước Huyết Nguyệt Nosferatu — Dải ruy-băng nhung đỏ xếp nếp treo trên thanh cài bạc nâng mề đay bát giác đồng hồng tỏa hào quang đỏ tím.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_scarlet_velvet_medallion, {1: "royal_velvet", 2: "silver", 3: "magenta_core", 4: "rose_gold"},
            emissive={3: EMI_ROSE_MAGENTA}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e12_nosferatu_blood_mirror",
        "name": "Gương Huyết Ảnh Nosferatu",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.46, 1.0],
        "desc": "Thánh tích Bá Tước Huyết Nguyệt Nosferatu — Gương cầm tay bầu dục khung bạc chạm hoa văn cánh dơi chứa mặt gương tím huyền phản chiếu màn đêm vĩnh hằng.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_nosferatu_blood_mirror, {1: "dark_steel", 2: "silver", 3: "void_core", 4: "crimson_metal"},
            emissive={3: EMI_VAMPIRE_VIOLET}, yaw=18.0, pitch=14.0,
        ),
    },
]


# ==============================================================================
# 52 UNIQUE ACYCLIC CRAFTING RECIPES
# - All 8 B08_SHARED_MATS craft strictly from pre-Batch-08 items in gamedata_compiled.json!
# - Both Boss Nosferatu Summons craft strictly from pre-Batch-08 + B08_SHARED_MATS (0 boss-drop lock!)
# - All 28 mat_* items (incl. 4 raw Nosferatu drops) are consumed in >=1 recipe (mat_dead_ends == 0)!
# - All 52 (station, frozenset(ing.keys())) signatures are 100% unique!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 08 Materials (01..08) ---
    # Strictly rooted in existing non-boss-locked pre-Batch-08 gamedata_compiled.json items!
    {
        "result": "mat_blood_iron_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_ore_crimson": 2, "item_bar_iron": 2, "mat_brass_ingot": 1},
    },
    {
        "result": "mat_crimson_stained_glass",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_ore_crimson": 2, "item_lens": 1, "item_stone": 3},
    },
    {
        "result": "mat_silver_stake_alloy",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_iron": 2, "item_bar_aether": 1, "item_wood": 4},
    },
    {
        "result": "mat_gothic_organ_pipe",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_bar_copper": 2, "item_bar_iron": 2, "mat_copper_piping": 1},
    },
    {
        "result": "mat_vampire_ruby_capacitor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "item_ore_crimson": 2, "item_gel": 3},
    },
    {
        "result": "mat_gargoyle_basalt_plate",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_stone": 4, "item_brick": 2, "mat_boiler_plate": 1},
    },
    {
        "result": "mat_nocturne_velvet_weave",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "item_essence_nature": 2, "item_soul_ectoplasm": 1},
    },
    {
        "result": "mat_bloodmoon_lens_prism",
        "count": 2,
        "station": "station_altar",
        "ing": {"item_lens": 1, "item_crystal_aether": 3, "item_ore_crimson": 2},
    },

    # --- Tier 2a: 10 Primary Crafted Advanced Gothic Tech Materials (09..18) ---
    {
        "result": "mat_blood_iron_gearwheel",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_blood_iron_ingot": 2, "mat_silver_stake_alloy": 1, "item_gear_chrono": 1},
    },
    {
        "result": "mat_cathedral_bellows_unit",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_nocturne_velvet_weave": 2, "mat_gothic_organ_pipe": 1, "item_wood": 3},
    },
    {
        "result": "mat_crimson_pneumatic_valve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_blood_iron_ingot": 1, "mat_gothic_organ_pipe": 1, "mat_steam_piston": 1},
    },
    {
        "result": "mat_silver_wire_spool",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_silver_stake_alloy": 1, "mat_vampire_ruby_capacitor": 1, "mat_copper_coil": 1},
    },
    {
        "result": "mat_vampire_coil_inductor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_vampire_ruby_capacitor": 1, "mat_blood_iron_ingot": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_basalt_arch_keystone",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_gargoyle_basalt_plate": 2, "mat_blood_iron_ingot": 1, "item_stone": 3},
    },
    {
        "result": "mat_nocturne_acoustic_reed",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_gothic_organ_pipe": 2, "mat_silver_stake_alloy": 1, "mat_bloodmoon_lens_prism": 1},
    },
    {
        "result": "mat_blood_distiller_coil",
        "count": 3,
        "station": "station_workbench",
        "ing": {"mat_crimson_stained_glass": 1, "mat_vampire_ruby_capacitor": 1, "item_essence_nature": 2},
    },
    {
        "result": "mat_cathedral_furnace_grate",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_blood_iron_ingot": 2, "mat_gargoyle_basalt_plate": 1, "item_bar_iron": 3},
    },
    {
        "result": "mat_crimson_optical_shutter",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_crimson_stained_glass": 1, "mat_bloodmoon_lens_prism": 1, "mat_blood_iron_ingot": 1},
    },

    # --- Tier 2b: 6 Secondary Crafted Advanced Materials & Blueprints (19..24) ---
    {
        "result": "mat_gothic_clockwork_escapement",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_blood_iron_gearwheel": 1, "mat_silver_wire_spool": 1, "mat_vampire_ruby_capacitor": 1},
    },
    {
        "result": "mat_gothic_rivet_cassette",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_blood_iron_ingot": 2, "mat_silver_stake_alloy": 1, "mat_crimson_pneumatic_valve": 1},
    },
    {
        "result": "mat_velvet_filter_press",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_blood_distiller_coil": 1, "mat_nocturne_velvet_weave": 1, "item_gel": 3},
    },
    {
        "result": "mat_blueprint_cathedral_forge",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_basalt_arch_keystone": 1, "mat_cathedral_furnace_grate": 1},
    },
    {
        "result": "mat_blueprint_gothic_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_blood_iron_gearwheel": 1, "mat_gothic_rivet_cassette": 1},
    },
    {
        "result": "mat_blueprint_nocturne_altar",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_crimson_optical_shutter": 1, "mat_nocturne_acoustic_reed": 1},
    },

    # --- Tier 3: 16 Consumables, Blood-Iron Stimpacks & Nocturne Elixirs (25..40) ---
    {
        "result": "cons_bloodmoon_vitality_flask",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_blood_distiller_coil": 1, "mat_vampire_ruby_capacitor": 1, "item_gel": 3},
    },
    {
        "result": "cons_nosferatu_blood_injector",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_bloodmoon_vitality_flask": 1, "mat_crimson_pneumatic_valve": 1, "mat_silver_stake_alloy": 1},
    },
    {
        "result": "cons_moonlight_mana_decanter",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_blood_distiller_coil": 1, "mat_bloodmoon_lens_prism": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_nocturne_mana_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_moonlight_mana_decanter": 1, "mat_velvet_filter_press": 1, "mat_crimson_stained_glass": 1},
    },
    {
        "result": "cons_dual_cathedral_vials",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_bloodmoon_vitality_flask": 1, "mat_crimson_stained_glass": 1, "mat_bloodmoon_lens_prism": 1},
    },
    {
        "result": "cons_dual_crimson_basins",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_blood_distiller_coil": 2, "mat_nocturne_velvet_weave": 1, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_bloodiron_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_blood_iron_gearwheel": 1, "mat_crimson_pneumatic_valve": 1, "mat_vampire_coil_inductor": 1},
    },
    {
        "result": "cons_elixir_nosferatu_surge",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_nosferatu_blood_crystal": 2, "mat_vampire_ruby_capacitor": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_gargoyle_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_basalt_arch_keystone": 1, "mat_gargoyle_basalt_plate": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_bloodmoon_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_crimson_nocturne_essence": 2, "mat_crimson_optical_shutter": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_batwing_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_vampire_bat_membrane": 2, "mat_gothic_clockwork_escapement": 1, "mat_silver_wire_spool": 1},
    },
    {
        "result": "cons_elixir_organ_aether",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_velvet_filter_press": 1, "mat_nocturne_acoustic_reed": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_nocturne_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_gothic_clockwork_escapement": 1, "mat_bloodmoon_lens_prism": 1, "item_lens": 1},
    },
    {
        "result": "cons_elixir_vampire_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_gothic_silver_filigree": 2, "mat_silver_stake_alloy": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_silver_cryo_shield",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_silver_wire_spool": 1, "mat_gargoyle_basalt_plate": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_crimson_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_cathedral_furnace_grate": 1, "mat_cathedral_bellows_unit": 1, "item_ore_crimson": 3},
    },

    # --- Tier 4: 10 Placeable Gothic Blood-Iron & Crimson Night Structures (41..50) ---
    {
        "result": "struct_bloodiron_cathedral_forge",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_cathedral_furnace_grate": 1, "mat_cathedral_bellows_unit": 1, "mat_blueprint_cathedral_forge": 1},
    },
    {
        "result": "struct_gothic_drafting_desk",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_gothic_rivet_cassette": 1, "mat_blood_iron_ingot": 2, "mat_blueprint_cathedral_forge": 1},
    },
    {
        "result": "struct_silver_stake_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_silver_stake_alloy": 2, "mat_crimson_pneumatic_valve": 1, "mat_blueprint_gothic_bench": 1},
    },
    {
        "result": "struct_organ_pipe_smelter",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_nosferatu_blood_crystal": 2, "mat_gothic_organ_pipe": 2, "mat_nocturne_acoustic_reed": 1},
    },
    {
        "result": "struct_crimson_relic_altar",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_basalt_arch_keystone": 2, "mat_crimson_nocturne_essence": 2, "mat_blueprint_nocturne_altar": 1},
    },
    {
        "result": "struct_gargoyle_brazier_beacon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_gargoyle_basalt_plate": 2, "mat_blueprint_nocturne_altar": 1},
    },
    {
        "result": "struct_bloodmoon_signal_spire",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_gothic_clockwork_escapement": 1, "mat_crimson_optical_shutter": 1},
    },
    {
        "result": "struct_velvet_reliquary_vault",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_velvet_filter_press": 1, "mat_vampire_bat_membrane": 2, "mat_nocturne_velvet_weave": 2},
    },
    {
        "result": "struct_vampire_capacitor_pylon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_gothic_silver_filigree": 2, "mat_vampire_coil_inductor": 1},
    },
    {
        "result": "struct_gothic_bell_anvil",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_blood_iron_ingot": 2, "mat_silver_wire_spool": 1, "mat_blueprint_gothic_bench": 1},
    },

    # --- Tier 5: 2 Boss Nosferatu Summon Idols (51..52, strictly pre-B08 + B08_SHARED_MATS, ZERO boss-drop lock!) ---
    {
        "result": "summon_e12_crimson_goblet",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_blood_iron_ingot": 2,
            "mat_crimson_stained_glass": 2,
            "mat_vampire_ruby_capacitor": 1,
            "item_soul_ectoplasm": 3,
        },
    },
    {
        "result": "summon_e12_vampire_casket_key",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_silver_stake_alloy": 2,
            "mat_gargoyle_basalt_plate": 2,
            "mat_bloodmoon_lens_prism": 1,
            "item_gear_chrono": 2,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 08 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
