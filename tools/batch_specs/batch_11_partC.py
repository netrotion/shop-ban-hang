"""Batch 11 Part C: Kỹ Sư Tử Linh Động Cơ Hồn & Địa Ngục U Minh —
Materials, Necro-Engine Tech Components, Consumables, Structures & Malphas Boss Relics.

EXACTLY 64 unique bespoke Pixel-PBR 2D3D items + 52 unique acyclic crafting recipes:
  - 28 Necro-Engine & Underworld Materials, Components & Blueprints:
      * 8 required shared Batch 11 materials (B11_SHARED_MATS — crafted strictly from 3 base-reachable pre-Batch-11 items!)
      * 4 raw Boss-Drop materials from Đại Tử Linh Pháp Vương Malphas (exact loot IDs, wired into non-blocking recipes!)
      * 16 crafted advanced Necro-Engine tech materials (incl. 3 distinct blueprints, 0 dead-ends!)
  - 16 Consumables, Necro-Stimpacks & Underworld Elixirs (ALL 16 craftable, ZERO stemmed chalices!):
      * 2 Vitality vessels (+260, +325 Máu), 2 Mana vessels (+245, +305 Mana)
      * 2 Dual Vitality+Mana vessels (BOTH crimson + cyan glowing simultaneously in emissive!)
      * 10 Combat Stimpacks & Elixirs with 100% player_2d3d.gd runtime buff parity (buff_duration 295..350s)
  - 10 Placeable Necro-Engine & Catacomb Structures (ALL 10 craftable, verified struct_ids)
  - 10 Boss Malphas Summons & Relics:
      * 2 Boss Malphas Summons (crafted strictly from pre-Batch-11 + B11_SHARED_MATS, ZERO boss-drop lock!)
      * 8 Uncraftable Bespoke Boss Malphas Relics (exact loot IDs, multi-point focal EMI, only 1 stemmed chalice in Batch 11!)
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
# Strictly hue-harmonized with paired albedo core palettes and item glow RGB!
EMI_SOUL_JADE = ((192, 255, 214), (48, 236, 142))
EMI_ECTO_TEAL = ((184, 255, 250), (38, 226, 220))
EMI_NECRO_LIME = ((216, 255, 168), (112, 244, 58))
EMI_SOUL_CYAN = ((188, 254, 255), (44, 222, 252))
EMI_LICH_VIOLET = ((236, 192, 255), (176, 86, 252))
EMI_HELLFIRE_EMBER = ((255, 224, 142), (250, 128, 32))
EMI_CRYPT_GOLD = ((255, 248, 182), (248, 198, 44))
EMI_VITAL_CRIMSON = ((255, 152, 166), (238, 38, 68))
EMI_ABYSS_SAPPHIRE = ((184, 224, 255), (62, 146, 255))
EMI_WRAITH_MAGENTA = ((255, 188, 240), (242, 74, 198))


# ==============================================================================
# A. 28 BESPOKE 3D PIXEL-PBR MATERIAL SCULPTORS (NECRO-ENGINE & UNDERWORLD)
# ==============================================================================

def _sculpt_soulsteel_bone_ingot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #1: Trapezoidal dark-steel & inlaid ivory-bone bullion ingot bound in verdigris clasps with raised soul-jade ridge."""
    rm = rot_y(-18.0) @ rot_x(10.0)
    sc.add_beveled_ingot((0.0, 9.6, 0.0), 20.6, 11.4, 8.4, 1.8, M1, M4, part_id=1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Twin verdigris shoulder straps with ivory-bone corner rivets (M4 bone — ZERO emissive!)
    for sx in (-6.2, 6.2):
        p = rm @ (sx, 0.2, 0.0)
        sc.add_beveled_box((float(p[0]), 9.6 + float(p[1]), float(p[2])), (2.7, 9.2, 11.4), 0.5, M2, 2, rot_mat=rm)
        for sz in (-3.6, 3.6):
            rv = rm @ (sx, 5.0, sz)
            sc.sculpt_ellipsoid((float(rv[0]), 9.6 + float(rv[1]), float(rv[2])), (1.15, 0.95, 1.15), M4, 3, relief=RELIEF_BONE_VEIN)
    # Protruding faceted soul-jade core prism & twin glowing end-plugs (visible across all 4 angles!)
    top_c = rm @ (0.0, 4.9, 0.0)
    sc.add_ring_torus((float(top_c[0]), 9.8 + float(top_c[1]), float(top_c[2])), 4.4, 0.95, M2, 4, rot_mat=rm @ rot_x(90.0), n_seg=6, n_sides=6)
    sc.add_faceted_gem((float(top_c[0]), 11.4 + float(top_c[1]), float(top_c[2])), (4.4, 3.4, 3.8), M3, 5, rot_mat=rm, n_sides=6)
    for sx in (-9.6, 9.6):
        ep = rm @ (sx, 0.0, 0.0)
        sc.add_faceted_gem((float(ep[0]), 9.6 + float(ep[1]), float(ep[2])), (1.6, 2.2, 2.4), M3, 6, rot_mat=rm, n_sides=6)


def _sculpt_phylactery_jade_glass(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #2: Hexagonal beveled ectoplasm-jade phylactery glass pane locked in clawed bronze-obsidian gothic bezel."""
    rm = rot_z(15.0) @ rot_y(-16.0)
    # Chunky hexagonal dark-obsidian outer housing & bronze inner bezel rim
    sc.add_ring_torus((0.0, 12.6, 0.0), 8.6, 1.95, M2, 1, rot_mat=rm, n_seg=6, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.6, 0.0), 7.1, 1.1, M1, 2, rot_mat=rm, n_seg=6, n_sides=6)
    # 6 radiating gothic bronze corner claw prongs embracing the hexagonal glass
    for ci in range(6):
        ca = ci * math.tau / 6.0
        p0 = rm @ (math.cos(ca) * 7.8, math.sin(ca) * 7.8, 0.0)
        p1 = rm @ (math.cos(ca) * 10.6, math.sin(ca) * 10.6, 0.0)
        sc.sculpt_capsule((float(p0[0]), 12.6 + float(p0[1]), float(p0[2])), (float(p1[0]), 12.6 + float(p1[1]), float(p1[2])), 1.35, 0.9, M1, 3 + ci, flat_caps=True)
    # Translucent frosted glass bevel ring & bulging faceted ectoplasm-teal core lens on both sides!
    sc.sculpt_ellipsoid((0.0, 12.6, 0.0), (6.4, 6.4, 2.8), M4, 9, local_rot=rm, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((0.0, 12.6, 0.0), (5.0, 5.2, 4.4), M3, 10, rot_mat=rm, n_sides=6)


def _sculpt_ectoplasm_turbine_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #3: Angled 4-blade brass necromantic turbine wheel ringed by coiled copper & proud glowing necro-lime plasma conduit."""
    rm = rot_y(20.0) @ rot_x(12.0)
    # Heavy abyssal-slate mounting foot & outer copper shroud stator ring
    sc.add_beveled_box((0.0, 3.6, 0.0), (14.8, 3.2, 9.6), 0.75, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.4, 0.0), 8.6, 1.55, M4, 2, rot_mat=rm, n_seg=20, n_sides=8)
    # Twin proud glowing necro-lime ectoplasmic induction plasma coils wrapping front & rear rims (360-deg visible!)
    for sz in (-1.35, 1.35):
        off = rm @ (0.0, 0.0, sz)
        sc.add_ring_torus((float(off[0]), 13.4 + float(off[1]), float(off[2])), 7.4, 1.15, M3, 3, rot_mat=rm, n_seg=20, n_sides=6)
    # 4 twisted angled brass turbine impeller blades radiating from central copper drive boss!
    for bi in range(4):
        ba = bi * math.pi * 0.5 + 0.35
        rm_b = rm @ rot_z(math.degrees(ba)) @ rot_y(32.0)
        vc = rm @ (math.cos(ba) * 4.4, math.sin(ba) * 4.4, 0.0)
        sc.add_beveled_box((float(vc[0]), 13.4 + float(vc[1]), float(vc[2])), (5.4, 2.8, 1.8), 0.4, M2, 4 + bi, rot_mat=rm_b)
    # Protruding twin side plasma collector lugs + dual glowing turbine axle jewels (strong SIDE EMI!)
    for sx in (-9.6, 9.6):
        lp = rm @ (sx, 0.0, 0.0)
        sc.add_faceted_gem((float(lp[0]), 13.4 + float(lp[1]), float(lp[2])), (1.8, 2.2, 2.2), M3, 11, rot_mat=rm, n_sides=6)
    sc.sculpt_capsule((0.0, 13.4, -3.6), (0.0, 13.4, 3.6), 2.5, 2.5, M2, 8, flat_caps=True)
    sc.add_faceted_gem((0.0, 13.4, 4.0), (2.8, 2.8, 2.4), M3, 9, rot_mat=rm, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, -4.0), (2.8, 2.8, 2.4), M3, 10, rot_mat=rm, n_sides=6)


def _sculpt_grave_chain_rivets(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #4: Three heavy interlocked forged iron tomb-chain links angled beside twin bronze rivets & hellfire shackle gem."""
    rm = rot_z(-24.0)
    # 3 bold interlocking forged iron chain links cascading diagonally (alternating 90 deg twist!)
    for li, (ly, twist) in enumerate(((-6.8, 0.0), (0.0, 78.0), (6.8, 0.0))):
        c = rm @ (0.0, ly, 0.0)
        sc.add_ring_torus(
            (float(c[0]), 12.8 + float(c[1]), float(c[2])),
            4.3, 1.35, M1 if li != 1 else M4, 1 + li,
            rot_mat=rm @ rot_y(twist), n_seg=16, n_sides=8, relief=RELIEF_FLUTED_ARMOR,
        )
    # Two chunky hexagonal bronze coffin-rivet studs flanking the lower-right side
    for ri, (rx, ry) in enumerate(((7.4, 6.4), (9.4, 11.4))):
        sc.sculpt_capsule((rx, ry - 2.2, 0.0), (rx, ry + 2.0, 0.0), 1.35, 1.35, M2, 4 + ri, flat_caps=True)
        sc.add_beveled_box((rx, ry + 2.6, 0.0), (4.0, 2.2, 4.0), 0.5, M2, 6 + ri)
    # Glowing hellfire-ember soul-shackle lock crystal clamped squarely at center link + top spark!
    sc.add_faceted_gem((0.0, 12.8, 0.0), (3.4, 3.6, 3.4), M3, 8, rot_mat=rm, n_sides=6)
    sc.add_ring_torus((0.0, 12.8, 0.0), 4.6, 0.85, M3, 9, rot_mat=rm @ rot_x(64.0), n_seg=14, n_sides=6)


def _sculpt_necro_capacitor_urn(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #5: Squat octagonal obsidian-and-bone funerary capacitor casket with horizontal copper coil-horns & twin violet domes."""
    # Wide stepped octagonal obsidian funerary casket body (wholly distinct from slender amphora!)
    sc.add_beveled_box((0.0, 4.0, 0.0), (17.2, 3.2, 11.4), 0.85, M2, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 10.0, 0.0), (14.8, 9.2, 10.2), 1.4, M1, 2, relief=RELIEF_VORONOI_BASALT)
    # Carved ivory skull-cream bone horizontal collar plate (M4 bone — ZERO emissive!)
    sc.add_beveled_box((0.0, 15.2, 0.0), (15.6, 2.4, 10.8), 0.65, M4, 3, relief=RELIEF_BONE_VEIN)
    # Straight horizontal copper high-voltage ribbed coil terminals projecting far left & right (+X/-X)!
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.8, 10.0, 0.0), (sx * 11.4, 10.0, 0.0), 2.2, 1.8, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx * 9.6, 10.0, 0.0), 2.8, 0.75, M2, 5, rot_mat=rot_y(90.0), n_seg=12, n_sides=6)
        sc.add_faceted_gem((sx * 12.0, 10.0, 0.0), (1.9, 2.2, 2.2), M3, 6, n_sides=6)
    # Twin side-by-side blazing lich-violet plasma capacitor domes crowning the bone lid!
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 16.0, 0.0), (sx, 18.2, 0.0), 2.8, 2.6, M2, 7, flat_caps=True)
        sc.add_faceted_gem((sx, 20.4, 0.0), (3.1, 3.4, 3.1), M3, 8, n_sides=8)
    # Central front & rear lich-violet charge window crystal
    sc.add_faceted_gem((0.0, 10.0, 5.4), (3.2, 2.8, 1.8), M3, 9, n_sides=6)
    sc.add_faceted_gem((0.0, 10.0, -5.4), (3.0, 2.6, 1.8), M3, 10, n_sides=6)


def _sculpt_wraith_shroud_cloth(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #6: Draped folded triangular funerary shroud banner hung from bronze rod (ZERO emi on cloth!) with glowing cyan relic clasp."""
    # Top forged bronze hanging shroud-rod with finial end-caps
    sc.sculpt_capsule((-9.6, 21.6, 0.0), (9.6, 21.6, 0.0), 1.35, 1.35, M2, 1, flat_caps=True)
    for sx in (-9.8, 9.8):
        sc.sculpt_ellipsoid((sx, 21.6, 0.0), (2.0, 2.0, 2.0), M2, 2)
    # Tapered layered hanging funeral shroud cloth banner (STRICTLY M1 reaper_cloak & M4 leather_dark — ZERO emissive!)
    sc.add_beveled_box((0.0, 14.0, 0.0), (14.4, 13.8, 3.2), 0.9, M1, 3, top_scale=1.12, relief=RELIEF_BROCADE)
    # Asymmetric swallowtail draped shroud tails sweeping down-left and down-right
    for sx, y_end, mid, pid in ((-1.0, 3.4, M1, 4), (1.0, 5.2, M4, 5)):
        tail = [(sx * 4.4, 9.6, 0.2), (sx * 6.0, 6.2, 0.6), (sx * 3.8, y_end, 0.0)]
        sc.add_spline_tube(tail, [3.0, 2.5, 1.6], [1.4, 1.2, 0.9], mid, pid, relief=RELIEF_BROCADE, n_rings=12, n_sides=8)
    # Ornate bronze sash belt & large 3D soul-cyan spirit-seal crystal clasp (front, back & both sides -> strong EMI on clasp ONLY!)
    sc.add_ring_torus((0.0, 14.0, 0.0), 7.6, 1.05, M2, 6, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 2.6), 4.2, 1.05, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 14.0, 3.2), (3.8, 4.2, 3.0), M3, 8, n_sides=8)
    sc.add_faceted_gem((0.0, 14.0, -2.8), (3.2, 3.6, 2.6), M3, 9, n_sides=8)
    for sx in (-7.8, 7.8):
        sc.add_faceted_gem((sx, 14.0, 0.0), (2.2, 2.8, 2.2), M3, 10, n_sides=6)


def _sculpt_underworld_obsidian_slab(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #7: Cleaved upright hexagonal volcanic underworld obsidian slab bound in dark-steel clamps split by blazing ember vein."""
    rm = rot_z(-8.0) @ rot_y(14.0)
    # Bold faceted upright cleaved basalt/obsidian monolith slab with tapered crown
    sc.add_beveled_box((0.0, 12.6, 0.0), (14.4, 19.6, 6.2), 1.5, M1, 1, rot_mat=rm, top_scale=0.72, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 4.2, 0.0), (16.2, 3.6, 7.4), 0.9, M4, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Twin notched dark-steel reinforcement C-clamps biting upper & lower shoulders
    for sy in (7.4, 17.6):
        p = rm @ (0.0, sy - 12.6, 0.0)
        sc.add_beveled_box((float(p[0]), 12.6 + float(p[1]), float(p[2])), (14.8, 2.4, 7.2), 0.5, M2, 3, rot_mat=rm)
    # Jagged blazing hellfire-ember magma rune-vein erupting cleanly through front, top & sides!
    vein = [(-2.6, 5.4, 3.4), (1.4, 10.6, 3.8), (-1.4, 15.8, 3.8), (1.0, 22.8, 1.6)]
    sc.add_spline_tube(vein, [1.25, 1.55, 1.55, 1.25], [1.1, 1.35, 1.35, 1.1], M3, 4, n_rings=16, n_sides=6)
    sc.add_crystal_prism((0.8, 20.6, 0.0), (0.12, 0.99, 0.0), 4.6, 2.6, M3, 5, n_sides=5, tip_frac=0.45)
    sc.add_faceted_gem((0.0, 12.8, -3.4), (2.8, 4.4, 1.8), M3, 6, rot_mat=rm, n_sides=6)


def _sculpt_soul_lantern_optic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #8: Circular multi-ringed Fresnel spirit-lantern condenser eye in toothed verdigris-brass shutter bezel with top bail."""
    rm = rot_y(-16.0)
    # Top hanging bronze suspension bail loop
    sc.add_ring_torus((0.0, 22.6, 0.0), 2.8, 0.9, M2, 1, rot_mat=rm, n_seg=14, n_sides=6)
    # Chunky circular verdigris & obsidian Fresnel condenser bezel with 8 radial brass teeth
    sc.add_ring_torus((0.0, 12.2, 0.0), 8.2, 1.95, M1, 2, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.2, 0.0), 6.2, 1.05, M4, 3, rot_mat=rm, n_seg=20, n_sides=6)
    for ti in range(8):
        ta = ti * math.tau / 8.0
        v = rm @ (math.cos(ta) * 10.0, math.sin(ta) * 10.0, 0.0)
        sc.sculpt_ellipsoid((float(v[0]), 12.2 + float(v[1]), float(v[2])), (1.55, 1.55, 1.55), M2, 4 + ti)
    # Bulging stepped concentric crypt-gold Fresnel bullseye optic protruding clean front & back!
    sc.sculpt_ellipsoid((0.0, 12.2, 0.0), (5.4, 5.4, 4.8), M3, 12, local_rot=rm, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 12.2, 3.0), 3.4, 0.72, M2, 13, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.2, 4.4), (2.4, 2.4, 1.9), M3, 14, rot_mat=rm, n_sides=8)


def _sculpt_malphas_soul_crystal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Drop #1: Dramatic 4-spire soul-jade crystal crown erupting from obsidian skull-plinth clamped in gold prongs."""
    # Jagged volcanic obsidian base plinth + carved ivory-bone skull-ridge trim (M4 bone — ZERO emissive!)
    sc.add_beveled_box((0.0, 4.6, 0.0), (15.6, 5.2, 11.8), 1.25, M1, 1, top_scale=0.82, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 7.0, 0.0), 6.8, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 5.4, 4.4), (sx * 0.7, 10.4, 3.4), 1.3, 0.85, M4, 3, relief=RELIEF_BONE_VEIN)
    # 4 tall dramatic radiating soul-jade crystal spires fanning like a lich crown!
    sc.add_crystal_prism((0.0, 6.6, 0.0), (0.04, 0.99, 0.02), 18.8, 3.8, M3, 4, n_sides=6, tip_frac=0.36)
    sc.add_crystal_prism((-4.8, 6.2, 0.6), (-0.42, 0.90, 0.08), 14.6, 2.9, M3, 5, n_sides=5, tip_frac=0.40)
    sc.add_crystal_prism((4.8, 6.2, -0.4), (0.44, 0.89, -0.06), 13.8, 2.8, M3, 6, n_sides=5, tip_frac=0.40)
    sc.add_crystal_prism((0.2, 6.4, -3.4), (0.0, 0.86, -0.50), 12.2, 2.5, M2, 7, n_sides=6, tip_frac=0.38)
    # Gilded collar ring locking central spire
    sc.add_ring_torus((0.2, 11.4, 0.0), 4.4, 0.85, M2, 8, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)


def _sculpt_lich_marrow_ash(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Drop #2: Scalloped dark-steel funerary dish overflowing with pale bone-ash mound (ZERO emi!) & twin violet wisps."""
    # Broad footed dark-steel & bronze funerary censer dish
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 4.8, 0.0), 6.2, 5.2, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 7.2, 0.0), (9.0, 3.8, 8.4), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.2, 0.0), 8.8, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    # Pale mounded lich marrow-ash heap (M4 skull_cream — STRICTLY ZERO emissive!)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.0, 3.6, 6.6), M4, 4, relief=RELIEF_BONE_VEIN)
    # Twin curling ascending lich-violet soul-wisp ribbons & hovering focal spark crystal!
    for phase, pid in ((0.0, 5), (math.pi, 6)):
        pts, ra, rb = [], [], []
        for k in range(18):
            t = k / 17.0
            ang = phase + t * math.tau * 1.4
            rad = 4.6 * (1.0 - t * 0.50)
            pts.append((math.cos(ang) * rad, 11.8 + t * 11.8, math.sin(ang) * rad))
            w = 1.65 - t * 0.65
            ra.append(w)
            rb.append(w * 0.85)
        sc.add_spline_tube(pts, ra, rb, M3, pid, n_rings=18, n_sides=6)
    sc.add_faceted_gem((0.0, 18.8, 0.0), (3.4, 4.0, 3.4), M3, 7, n_sides=8)


def _sculpt_spectral_ectoplasm_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Drop #3: Free-floating triple-axis verdigris & iron gyro containment cage suspending pulsing ectoplasm-teal core."""
    # Three intersecting tilted verdigris-iron & obsidian containment rings orbiting empty space!
    sc.add_ring_torus((0.0, 13.0, 0.0), 9.4, 1.3, M1, 1, rot_mat=rot_x(64.0) @ rot_z(24.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.6, 1.25, M2, 2, rot_mat=rot_x(-58.0) @ rot_z(-28.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 13.0, 0.0), 7.6, 1.1, M4, 3, rot_mat=rot_y(72.0), n_seg=20, n_sides=6)
    # 4 iron anchor nodes bolted along outer ring tips
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 9.2, 13.0 + sx * 2.8, 0.0), (1.8, 1.8, 1.8), M2, 4)
        sc.sculpt_ellipsoid((0.0, 13.0 + sx * 8.4, 0.0), (1.8, 1.8, 1.8), M1, 5)
    # Blazing pulsating faceted ectoplasm-teal spirit orb core + twin spiral plasma wisps!
    sc.add_faceted_gem((0.0, 13.0, 0.0), (5.2, 5.4, 5.2), M3, 6, n_sides=8)
    sc.add_ring_torus((0.0, 13.0, 0.0), 6.2, 0.78, M3, 7, rot_mat=rot_x(20.0) @ rot_y(30.0), n_seg=18, n_sides=6)


def _sculpt_underworld_rune_shard(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Drop #4: Diagonal jagged dagger-shaped obsidian rune-stele bound in copper wire split by blazing crypt-gold rune."""
    rm = rot_z(-28.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    # Tapered razor-edged obsidian monolith shard running diagonally bottom-left to top-right
    sc.add_crystal_prism(_xf((0.0, -9.8, 0.0)), (0.47, 0.88, 0.0), 21.4, 5.2, M1, 1, n_sides=5, tip_frac=0.42, taper=0.82)
    sc.add_beveled_box(_xf((0.0, -7.2, 0.0)), (7.4, 4.4, 6.0), 0.9, M4, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Hammered copper binding bands cinching the shard waist
    for sy in (-4.4, 2.2):
        sc.add_ring_torus(_xf((0.0, sy, 0.0)), 5.0 - max(0.0, sy) * 0.2, 0.95, M2, 3, rot_mat=rm @ rot_x(90.0), n_seg=14, n_sides=6)
    # Protruding incandescent crypt-gold branching underworld rune sigil piercing BOTH faces & apex!
    sc.sculpt_capsule(_xf((0.0, -5.8, 0.0)), _xf((0.0, 6.8, 0.0)), 1.65, 1.35, M3, 4)
    sc.sculpt_capsule(_xf((-3.6, 1.4, 2.8)), _xf((3.6, -1.6, 2.8)), 1.25, 1.25, M3, 5)
    sc.sculpt_capsule(_xf((-3.2, -1.6, -2.8)), _xf((3.2, 1.4, -2.8)), 1.25, 1.25, M3, 6)
    sc.add_faceted_gem(_xf((0.0, 0.2, 3.6)), (2.6, 3.0, 2.0), M3, 7, rot_mat=rm, n_sides=6)
    sc.add_faceted_gem(_xf((0.0, 0.2, -3.6)), (2.4, 2.8, 1.9), M3, 8, rot_mat=rm, n_sides=6)


def _sculpt_soul_gear_ratchet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #13: Spoked 8-tooth abyssal-steel escapement ratchet gear with side brass pawl lever & glowing necro-lime hub."""
    rm = rot_y(-16.0)
    # Heavy spoked 8-tooth abyssal-slate ratchet wheel
    sc.add_ring_torus((-1.6, 12.6, 0.0), 7.8, 1.9, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    for ti in range(8):
        ta = ti * math.tau / 8.0
        v0 = rm @ (math.cos(ta) * 8.2, math.sin(ta) * 8.2, 0.0)
        v1 = rm @ (math.cos(ta + 0.16) * 10.6, math.sin(ta + 0.16) * 10.6, 0.0)
        sc.sculpt_capsule((-1.6 + float(v0[0]), 12.6 + float(v0[1]), float(v0[2])), (-1.6 + float(v1[0]), 12.6 + float(v1[1]), float(v1[2])), 1.55, 1.05, M4, 2 + ti, flat_caps=True)
    # 4 crossing interior spokes
    for sa in (0.0, math.pi * 0.5):
        a0 = rm @ (math.cos(sa) * -7.4, math.sin(sa) * -7.4, 0.0)
        a1 = rm @ (math.cos(sa) * 7.4, math.sin(sa) * 7.4, 0.0)
        sc.sculpt_capsule((-1.6 + float(a0[0]), 12.6 + float(a0[1]), float(a0[2])), (-1.6 + float(a1[0]), 12.6 + float(a1[1]), float(a1[2])), 1.35, 1.35, M1, 10)
    # Distinct curved brass mechanical pawl arrestor lever engaging the right teeth (+X)!
    pawl = [(10.2, 4.4, 0.6), (9.6, 13.6, 0.6), (6.0, 17.4, 0.6)]
    sc.add_spline_tube(pawl, [1.65, 1.45, 1.15], [1.4, 1.25, 1.0], M2, 11, n_rings=14, n_sides=6)
    sc.sculpt_ellipsoid((10.2, 4.4, 0.6), (2.2, 2.2, 2.2), M2, 12)
    # Protruding glowing necro-lime power drive hub visible from every angle!
    sc.add_faceted_gem((-1.6, 12.6, 0.0), (4.0, 4.0, 4.4), M3, 13, rot_mat=rm, n_sides=8)


def _sculpt_ectoplasm_condenser_pipe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #14: S-curved copper & verdigris necro-steam manifold pipe with bolted flanges, pressure dial & soul-cyan flow core."""
    # Bold S-curved industrial manifold pipe sweeping from lower-left up-and-right!
    s_pts = [(-8.6, 4.2, 0.0), (-8.6, 10.6, 0.0), (-2.0, 12.6, 0.0), (4.8, 14.6, 0.0), (8.4, 20.4, 0.0)]
    sc.add_spline_tube(s_pts, [3.2, 3.1, 3.0, 3.1, 3.2], [3.2, 3.1, 3.0, 3.1, 3.2], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=24, n_sides=10)
    # Verdigris bolted end-flanges at bottom-left & top-right ports
    sc.add_ring_torus((-8.6, 4.6, 0.0), 4.2, 1.2, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((8.4, 20.0, 0.0), 4.2, 1.2, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Elevated dark-steel dial gauge mounted mid-pipe (-X/+Y shoulder)
    sc.sculpt_capsule((-2.0, 15.2, 0.0), (-2.0, 19.6, 0.0), 1.25, 1.25, M4, 4)
    sc.add_ring_torus((-2.0, 21.4, 0.0), 3.1, 0.95, M4, 5, n_seg=16, n_sides=6)
    sc.add_faceted_gem((-2.0, 21.4, 0.0), (2.4, 2.4, 2.2), M3, 6, n_sides=8)
    # Glowing soul-cyan ectoplasm condensate bursting at both pipe ports & central sight ring!
    sc.add_faceted_gem((8.4, 21.6, 0.0), (2.8, 2.2, 2.8), M3, 7, n_sides=8)
    sc.add_faceted_gem((-8.6, 3.0, 0.0), (2.8, 2.0, 2.8), M3, 8, n_sides=8)
    sc.add_ring_torus((-0.4, 13.0, 0.0), 3.7, 0.95, M3, 9, rot_mat=rot_y(72.0), n_seg=16, n_sides=6)


def _sculpt_bone_piston_rod(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #15: Diagonal dark-steel hydraulic cylinder driving carved ivory-bone piston ram (ZERO emi!) with jade pressure collar."""
    rm = rot_z(-32.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    # Heavy lower dark-steel hydraulic cylinder barrel with brass end-cap & clevis eye
    sc.sculpt_capsule(_xf((0.0, -9.2, 0.0)), _xf((0.0, 1.2, 0.0)), 4.4, 4.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(_xf((0.0, -8.4, 0.0)), 5.0, 1.15, M2, 2, rot_mat=rm @ rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus(_xf((0.0, 1.2, 0.0)), 5.0, 1.15, M2, 3, rot_mat=rm @ rot_x(90.0), n_seg=16, n_sides=6)
    # Glowing soul-jade pneumatic pressure collar & twin side indicator tubes (360 deg visible!)
    sc.add_ring_torus(_xf((0.0, -3.6, 0.0)), 5.1, 1.2, M3, 4, rot_mat=rm @ rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem(_xf((0.0, -3.6, 4.6)), (2.2, 3.0, 1.8), M3, 5, rot_mat=rm, n_sides=6)
    # Extending carved ivory-bone piston drive shaft (M4 bone — ZERO emissive!) ending in brass clevis yoke!
    sc.sculpt_capsule(_xf((0.0, 1.4, 0.0)), _xf((0.0, 9.6, 0.0)), 2.5, 2.3, M4, 6, flat_caps=True, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus(_xf((0.0, 11.4, 0.0)), 3.2, 1.15, M2, 7, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem(_xf((0.0, 11.4, 0.0)), (2.0, 2.0, 2.2), M3, 8, rot_mat=rm, n_sides=6)


def _sculpt_phylactery_relay_valve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #16: Classic T-junction iron steam manifold crowned by crimson 4-spoke handwheel valve & glowing hellfire pressure bulb."""
    # Horizontal iron T-pipe base bar with bronze bolted end-flanges
    sc.sculpt_capsule((-8.8, 7.6, 0.0), (8.8, 7.6, 0.0), 3.1, 3.1, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.2, 8.2):
        sc.add_ring_torus((sx, 7.6, 0.0), 4.0, 1.15, M4, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Lower glowing hellfire-ember pressure relief glass bulb suspended below the T-body!
    sc.add_faceted_gem((0.0, 4.2, 0.0), (3.8, 3.6, 3.8), M3, 3, n_sides=8)
    # Vertical iron valve bonnet stem rising to iconic wide crimson-metal 4-spoke handwheel!
    sc.sculpt_capsule((0.0, 9.6, 0.0), (0.0, 18.6, 0.0), 2.3, 1.85, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 14.0, 0.0), 3.3, 0.95, M3, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    rm_w = rot_x(68.0)
    sc.add_ring_torus((0.0, 19.8, 0.0), 7.8, 1.45, M2, 6, rot_mat=rm_w, n_seg=20, n_sides=8)
    for sa in (0.0, math.pi * 0.5):
        p0 = rm_w @ (math.cos(sa) * -7.4, math.sin(sa) * -7.4, 0.0)
        p1 = rm_w @ (math.cos(sa) * 7.4, math.sin(sa) * 7.4, 0.0)
        sc.sculpt_capsule((float(p0[0]), 19.8 + float(p0[1]), float(p0[2])), (float(p1[0]), 19.8 + float(p1[1]), float(p1[2])), 1.05, 1.05, M2, 7)
    sc.add_faceted_gem((0.0, 21.4, 0.0), (2.4, 2.2, 2.4), M3, 8, n_sides=6)


def _sculpt_necro_diode_tube(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #17: Tall blown-glass necromantic vacuum triode bulb atop octagonal obsidian socket with 4 brass pins & violet filament."""
    # Octagonal obsidian socket base + 4 bold protruding brass electronic pins underneath
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 9.4, 0.0), 5.6, 5.8, M4, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.4, 0.0), 6.2, 0.95, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for pi in range(4):
        pa = pi * math.pi * 0.5 + math.pi * 0.25
        px, pz = math.cos(pa) * 3.8, math.sin(pa) * 3.8
        sc.sculpt_capsule((px, 2.0, pz), (px, 5.6, pz), 1.05, 1.15, M2, 3 + pi, flat_caps=True)
    # Clean cylindrical blown-glass vacuum triode dome with top brass cap & evac tip
    sc.sculpt_capsule((0.0, 9.6, 0.0), (0.0, 19.0, 0.0), 5.0, 4.8, M1, 7, flat_caps=False, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((0.0, 19.6, 0.0), (4.7, 3.6, 4.7), M1, 8, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((0.0, 22.8, 0.0), (0.0, 24.8, 0.0), 1.5, 1.2, M2, 9, flat_caps=True)
    # Blazing lich-violet triode plasma filament rings & vertical spiral glowing around glass!
    for ry in (12.4, 15.6, 18.4):
        sc.add_ring_torus((0.0, ry, 0.0), 5.4, 0.85, M3, 10, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_crystal_prism((0.0, 10.6, 0.0), (0.0, 1.0, 0.0), 9.6, 2.6, M3, 11, n_sides=6, tip_frac=0.35)


def _sculpt_wraith_bellows_duct(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #18: Hinged wooden & leather crypt blacksmith bellows (ZERO emi on wood/leather!) with bronze nozzle & teal flame jet."""
    rm = rot_z(14.0)
    # Upper & lower angled mahogany paddle boards (M1 mahogany — ZERO emissive!)
    sc.add_beveled_box((-2.2, 16.4, 0.0), (12.8, 2.2, 9.8), 0.5, M1, 1, rot_mat=rot_z(-16.0), relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((-2.2, 7.2, 0.0), (12.8, 2.2, 9.8), 0.5, M1, 2, rot_mat=rot_z(16.0), relief=RELIEF_WOOD_PLANKS)
    # Pleated dark-leather accordion bellows chamber wedged between boards (M4 leather — ZERO emissive!)
    sc.add_beveled_box((-3.0, 11.8, 0.0), (10.6, 7.6, 8.6), 1.0, M4, 3, relief=RELIEF_NEMES_STRIPES)
    # Twin projecting mahogany grip handles extending left (-X)
    sc.sculpt_capsule((-7.8, 17.8, 0.0), (-11.6, 19.2, 0.0), 1.2, 1.05, M1, 4, flat_caps=True)
    sc.sculpt_capsule((-7.8, 5.8, 0.0), (-11.6, 4.4, 0.0), 1.2, 1.05, M1, 5, flat_caps=True)
    # Tapered flanged bronze blast-nozzle extending right (+X) spewing broad blazing ectoplasm-teal spirit flame jet!
    sc.sculpt_capsule((2.4, 11.8, 0.0), (7.6, 11.8, 0.0), 3.1, 2.0, M2, 6, flat_caps=True)
    sc.add_ring_torus((6.6, 11.8, 0.0), 3.0, 0.95, M3, 7, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((7.4, 11.8, 0.0), (1.0, 0.08, 0.0), 7.2, 3.8, M3, 8, n_sides=6, tip_frac=0.55)
    sc.add_faceted_gem((9.4, 11.8, 0.0), (3.4, 3.8, 3.8), M3, 9, n_sides=8)
    # Brass air-intake rosette on both side faces with compact glowing teal pilot bead (NEVER on wood/leather!)
    for sz in (-4.6, 4.6):
        sc.add_ring_torus((-2.8, 11.8, sz), 2.5, 0.78, M2, 10, n_seg=14, n_sides=6)
        sc.add_faceted_gem((-2.8, 11.8, sz * 1.12), (1.6, 1.6, 1.4), M3, 11, n_sides=6)


def _sculpt_ossuary_circuit_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #19: Octagonal obsidian & dark-steel runic circuit wafer with 8 copper bus pins & raised crypt-gold logic core."""
    rm = rot_x(24.0) @ rot_y(-16.0)
    # Heavy chamfered octagonal obsidian logic wafer package
    sc.add_beveled_box((0.0, 12.4, 0.0), (14.4, 14.4, 4.2), 1.6, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 12.4, 2.1), (9.8, 9.8, 1.8), 0.65, M4, 2, rot_mat=rm)
    # 8 copper gull-wing circuit pins radiating out all 4 sides
    for s in (-1.0, 1.0):
        for off in (-3.6, 3.6):
            p0, p1 = rm @ (s * 7.0, off, 0.0), rm @ (s * 10.6, off, -0.6)
            sc.sculpt_capsule((float(p0[0]), 12.4 + float(p0[1]), float(p0[2])), (float(p1[0]), 12.4 + float(p1[1]), float(p1[2])), 1.05, 0.9, M2, 3, flat_caps=True)
            q0, q1 = rm @ (off, s * 7.0, 0.0), rm @ (off, s * 10.6, -0.6)
            sc.sculpt_capsule((float(q0[0]), 12.4 + float(q0[1]), float(q0[2])), (float(q1[0]), 12.4 + float(q1[1]), float(q1[2])), 1.05, 0.9, M2, 4, flat_caps=True)
    # Raised 3D crypt-gold central rune processor crystal + cross circuit traces (front & back!)
    sc.add_faceted_gem((0.0, 12.4, 3.4), (4.0, 4.0, 2.4), M3, 5, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((0.0, 12.4, -2.6), (3.2, 3.2, 1.8), M3, 6, rot_mat=rm, n_sides=8)
    for sa in (0.0, math.pi * 0.5):
        t0 = rm @ (math.cos(sa) * -5.4, math.sin(sa) * -5.4, 2.8)
        t1 = rm @ (math.cos(sa) * 5.4, math.sin(sa) * 5.4, 2.8)
        sc.sculpt_capsule((float(t0[0]), 12.4 + float(t0[1]), float(t0[2])), (float(t1[0]), 12.4 + float(t1[1]), float(t1[2])), 0.78, 0.78, M3, 7)


def _sculpt_grave_pendulum_weight(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #20: Suspended vertical iron plumb-bob counterweight hanging from arched bronze crossbar with plunging soul-jade tip."""
    # Wide arched graveyard bronze suspension crossbar at top (distinct T-arch silhouette!)
    bar = [(-8.6, 19.2, 0.0), (-4.2, 22.0, 0.0), (0.0, 22.8, 0.0), (4.2, 22.0, 0.0), (8.6, 19.2, 0.0)]
    sc.add_spline_tube(bar, [1.5, 1.75, 1.9, 1.75, 1.5], [1.35, 1.5, 1.65, 1.5, 1.35], M1, 1, n_rings=16, n_sides=8)
    for sx in (-8.6, 8.6):
        sc.sculpt_ellipsoid((sx, 19.0, 0.0), (2.0, 2.0, 2.0), M4, 2)
    # Slender hanging iron drop-rod descending cleanly to heavy faceted plumb-bob weight!
    sc.sculpt_capsule((0.0, 22.4, 0.0), (0.0, 14.4, 0.0), 1.25, 1.25, M2, 3)
    sc.add_ring_torus((0.0, 14.6, 0.0), 4.6, 1.25, M1, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 14.4, 0.0), (0.0, 9.2, 0.0), 4.6, 3.8, M4, 5, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Bold plunging faceted soul-jade crystal plummet cone pointing straight down!
    sc.add_crystal_prism((0.0, 9.6, 0.0), (0.0, -1.0, 0.0), 7.8, 4.2, M3, 6, n_sides=6, tip_frac=0.65)
    sc.add_ring_torus((0.0, 11.4, 0.0), 4.8, 0.9, M3, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)


def _sculpt_hellfire_carburetor_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #21: Boxy dark-steel & bronze necromantic fuel-injector carburetor block with side intake scoop & twin ember venturis."""
    rm = rot_y(16.0)
    # Heavy bolted boxy dark-steel carburetor manifold housing + lower copper float bowl
    sc.add_beveled_box((0.0, 10.6, 0.0), (13.6, 9.6, 9.4), 1.1, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 6.2, 0.0), 5.2, 5.8, M4, 2, flat_caps=True)
    # Curved flared bronze air-intake scoop jutting out left side (-X)!
    scoop = [(-6.2, 11.0, 0.0), (-9.8, 12.2, 0.0), (-11.0, 15.8, 0.0)]
    sc.add_spline_tube(scoop, [2.4, 2.8, 3.5], [2.2, 2.6, 3.2], M2, 3, n_rings=12, n_sides=8)
    # Twin upright bronze venturi injector stacks crowning top with roaring hellfire-ember nozzles!
    for sx in (-3.4, 3.4):
        sc.sculpt_capsule((sx, 14.8, 0.0), (sx, 20.4, 0.0), 2.4, 2.8, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx, 20.0, 0.0), 3.0, 0.85, M4, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 22.0, 0.0), (2.4, 2.8, 2.4), M3, 6, n_sides=6)
    # Central glowing hellfire-ember fuel-mixture sight window front & back
    sc.add_faceted_gem((0.0, 10.6, 4.8), (3.0, 2.6, 1.8), M3, 7, n_sides=6)


def _sculpt_spirit_filter_cartridge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #22: Horizontal ribbed verdigris-steel industrial soul-scrubber canister with top carry-bar & wraith-magenta filter core."""
    rm = rot_y(-16.0)
    # Horizontal ribbed industrial canister drum flanked by bolted silver end-caps!
    p0, p1 = rm @ (-7.6, 0.0, 0.0), rm @ (7.6, 0.0, 0.0)
    sc.sculpt_capsule((float(p0[0]), 10.8 + float(p0[1]), float(p0[2])), (float(p1[0]), 10.8 + float(p1[1]), float(p1[2])), 5.4, 5.4, M3, 1, flat_caps=True, relief=RELIEF_NEMES_STRIPES)
    for sx in (-7.8, 7.8):
        ep = rm @ (sx, 0.0, 0.0)
        sc.add_ring_torus((float(ep[0]), 10.8 + float(ep[1]), float(ep[2])), 6.2, 1.6, M2, 2, rot_mat=rm @ rot_y(90.0), n_seg=18, n_sides=8)
    # 3 protective verdigris-steel slotted cage rings wrapping the glowing magenta filter barrel
    for rx in (-3.6, 0.0, 3.6):
        rp = rm @ (rx, 0.0, 0.0)
        sc.add_ring_torus((float(rp[0]), 10.8 + float(rp[1]), float(rp[2])), 6.0, 1.0, M1, 3, rot_mat=rm @ rot_y(90.0), n_seg=18, n_sides=6)
    # Low dark-steel saddle cradle feet + raised top tubular carry-handle arch!
    sc.add_beveled_box((0.0, 4.4, 0.0), (14.4, 2.8, 8.8), 0.7, M4, 4, rot_mat=rm)
    hdl = [(-5.4, 15.8, 0.0), (-5.4, 20.6, 0.0), (5.4, 20.6, 0.0), (5.4, 15.8, 0.0)]
    sc.add_spline_tube(hdl, [1.2, 1.25, 1.25, 1.2], [1.1, 1.15, 1.15, 1.1], M2, 5, n_rings=14, n_sides=6)


def _sculpt_soul_distiller_alembic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #23: Classic globular copper alchemical retort with tall arching swan-neck pipe dripping glowing necro-lime elixir."""
    # Broad obsidian furnace tripod ring holding the globular copper distillation bulb (left-center)
    sc.add_ring_torus((-2.8, 4.2, 0.0), 6.2, 1.35, M4, 1, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-2.8, 10.2, 0.0), (6.8, 6.0, 6.6), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Glowing necro-lime boiling soul-distillate sight ring & top dome peeking from bulb!
    sc.add_ring_torus((-2.8, 10.4, 0.0), 6.9, 1.25, M3, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Classic sweeping high arched copper swan-neck vapor condensation tube arching far right (+X)!
    neck = [(-2.8, 15.6, 0.0), (-2.4, 22.8, 0.0), (3.6, 23.0, 0.0), (8.2, 16.6, 0.0), (9.4, 10.4, 0.0)]
    sc.add_spline_tube(neck, [2.5, 2.0, 1.6, 1.4, 1.3], [2.4, 1.9, 1.5, 1.3, 1.2], M2, 4, n_rings=22, n_sides=8)
    # Hanging incandescent necro-lime condensate droplet + miniature collection cup beneath spout!
    sc.add_faceted_gem((9.4, 7.6, 0.0), (2.4, 3.0, 2.4), M3, 5, n_sides=6)
    sc.sculpt_capsule((9.4, 2.4, 0.0), (9.4, 5.2, 0.0), 3.0, 3.6, M4, 6, flat_caps=True)


def _sculpt_crypt_dynamo_rotor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #24: Tall vertical laminated iron-and-copper dynamo armature drum with top curved brass brushes & sapphire field rings."""
    # Stepped brass axle base & vertical slotted laminated iron electromagnetic rotor stack
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 5.0, 0.0), 5.6, 5.6, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 19.2, 0.0), 4.8, 4.8, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # 4 vertical copper armature winding bars wrapped cleanly around the rotor drum
    for ci in range(4):
        ca = ci * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ca) * 5.0, math.sin(ca) * 5.0
        sc.sculpt_capsule((cx, 6.2, cz), (cx, 17.8, cz), 1.45, 1.45, M2, 3 + ci, flat_caps=True)
    # 2 blazing abyss-sapphire magnetic induction rings + crowning commutator jewel!
    for ry in (8.6, 15.2):
        sc.add_ring_torus((0.0, ry, 0.0), 6.2, 1.2, M3, 7, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Twin curved brass commutator pickup brush arms sweeping down onto upper hub!
    for sx in (-1.0, 1.0):
        br = [(sx * 8.4, 14.0, 0.0), (sx * 8.0, 21.0, 0.0), (sx * 3.8, 22.0, 0.0)]
        sc.add_spline_tube(br, [1.3, 1.35, 1.15], [1.15, 1.2, 1.0], M4, 8, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 21.8, 0.0), (3.4, 3.6, 3.4), M3, 9, n_sides=8)


def _sculpt_underworld_chain_pulley(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #25: Heavy double-cheeked bronze & iron crane hoist pulley block with big forged top hook & glowing soul-cyan sheave."""
    # Iconic large curved forged iron crane lifting hook crowning the top!
    hook = [(0.0, 16.2, 0.0), (0.0, 19.4, 0.0), (-3.8, 22.0, 0.0), (-2.6, 25.0, 0.0), (2.4, 24.4, 0.0), (3.8, 21.6, 0.0)]
    sc.add_spline_tube(hook, [1.7, 1.6, 1.55, 1.45, 1.3, 0.95], [1.5, 1.4, 1.35, 1.25, 1.1, 0.8], M1, 1, n_rings=18, n_sides=8)
    # Twin heavy teardrop bronze pulley cheek-plates embracing a recessed grooved iron sheave wheel
    for sz in (-3.2, 3.2):
        sc.add_beveled_box((0.0, 10.6, sz), (11.6, 12.8, 2.2), 1.4, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Deep glowing soul-cyan energy-traction sheave ring & central axle gem (visible FRT/SIDE/TOP/LOW!)
    sc.add_ring_torus((0.0, 10.0, 0.0), 6.2, 1.75, M3, 3, n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 10.0, 0.0), 4.6, 1.2, M4, 4, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 10.0, 4.2), (2.6, 2.6, 1.8), M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 10.0, -4.2), (2.6, 2.6, 1.8), M3, 6, n_sides=6)
    # Bottom anchor shackle loop
    sc.add_ring_torus((0.0, 2.8, 0.0), 2.4, 0.85, M1, 7, n_seg=14, n_sides=6)


def _sculpt_blueprint_soul_crematorium(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Wide mahogany drafting board with ivory parchment rim & slate cyanotype (ZERO emi on wood/parchment!) showing ember kiln."""
    rm = rot_x(18.0) @ rot_y(-12.0)
    sc.add_beveled_box((0.0, 12.2, -1.2), (20.4, 14.0, 2.2), 0.55, M4, 1, rot_mat=rm, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 12.4, 0.0), (18.0, 11.8, 1.3), 0.35, M1, 2, rot_mat=rm)
    sc.add_beveled_box((-0.6, 12.4, 0.7), (14.4, 9.2, 1.0), 0.25, M5, 3, rot_mat=rm)
    # Brass top drafting clamp rail & right T-square ruler
    sc.add_beveled_box((0.0, 18.6, 1.4), (11.2, 2.2, 1.8), 0.35, M2, 4, rot_mat=rm)
    sc.add_beveled_box((8.6, 12.2, 1.4), (2.2, 13.8, 1.8), 0.35, M2, 5, rot_mat=rm)
    # Protruding 3D glowing hellfire-ember crematorium chimney & furnace schematic popping off board!
    sc.add_beveled_box((-2.0, 10.2, 2.2), (6.4, 4.4, 2.0), 0.45, M3, 6, rot_mat=rm)
    sc.sculpt_capsule((2.4, 10.0, 2.2), (2.4, 16.4, 2.2), 1.35, 1.15, M3, 7, flat_caps=True)
    sc.add_faceted_gem((2.4, 17.6, 2.4), (2.1, 2.4, 2.1), M3, 8, rot_mat=rm, n_sides=6)


def _sculpt_blueprint_necro_engine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Diagonal dark-leather & bronze hexagonal scroll tube (ZERO emi on leather!) sealed with glowing soul-jade cog."""
    # Hexagonal dark-leather scroll canister body (M1 leather_dark — ZERO emissive!)
    sc.sculpt_capsule((-8.2, 12.6, 0.0), (8.2, 12.6, 0.0), 4.5, 4.5, M1, 1, flat_caps=True, relief=RELIEF_BROCADE)
    for sx in (-8.4, 8.4):
        sc.sculpt_capsule((sx - 1.5, 12.6, 0.0), (sx + 1.5, 12.6, 0.0), 5.4, 5.4, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 12.6, 0.0), 5.8, 0.95, M4, 3, rot_mat=rot_y(90.0), n_seg=6, n_sides=6)
    sc.add_ring_torus((0.0, 12.6, 0.0), 5.0, 1.15, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Raised glowing soul-jade necromantic gear-seal ring & twin opposing gems (360 deg visible!)
    sc.add_ring_torus((0.0, 12.6, 0.0), 5.5, 0.85, M3, 5, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, 5.2), (3.4, 3.6, 2.4), M3, 6, n_sides=8)
    sc.add_ring_torus((4.6, 18.2, 0.0), 2.3, 0.8, M2, 7, n_seg=14, n_sides=6)


def _sculpt_blueprint_ossuary_sanctum(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Open V-hinged obsidian & parchment architectural folio (ZERO emi on pages!) projecting holographic violet crypt spire."""
    rm_l = rot_y(24.0)
    rm_r = rot_y(-24.0)
    sc.add_beveled_box((-5.2, 11.0, 0.4), (9.8, 16.2, 2.8), 0.65, M1, 1, rot_mat=rm_l, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((5.2, 11.0, 0.4), (9.8, 16.2, 2.8), 0.65, M1, 2, rot_mat=rm_r, relief=RELIEF_VORONOI_BASALT)
    # Open parchment architectural pages (M4 parchment — STRICTLY ZERO emissive!)
    sc.add_beveled_box((-4.8, 11.0, 1.6), (8.2, 14.2, 1.2), 0.3, M4, 3, rot_mat=rm_l)
    sc.add_beveled_box((4.8, 11.0, 1.6), (8.2, 14.2, 1.2), 0.3, M4, 4, rot_mat=rm_r)
    sc.sculpt_capsule((0.0, 3.4, -0.6), (0.0, 18.8, -0.6), 1.65, 1.65, M2, 5, flat_caps=True)
    for sx in (-9.0, 9.0):
        sc.add_beveled_box((sx, 18.0, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 6)
        sc.add_beveled_box((sx, 4.0, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 7)
    # Floating holographic lich-violet gothic crypt arch & obelisk spire hovering cleanly above open folio!
    arch = [(-4.2, 13.4, 4.4), (-3.8, 18.8, 4.4), (0.0, 21.8, 4.4), (3.8, 18.8, 4.4), (4.2, 13.4, 4.4)]
    sc.add_spline_tube(arch, [1.0, 1.05, 1.15, 1.05, 1.0], [0.9, 0.95, 1.0, 0.95, 0.9], M3, 8, n_rings=16, n_sides=6)
    sc.add_crystal_prism((0.0, 15.0, 4.4), (0.0, 1.0, 0.0), 7.8, 2.2, M3, 9, n_sides=6, tip_frac=0.40)


# ==============================================================================
# B. 16 BESPOKE 3D PIXEL-PBR CONSUMABLE SCULPTORS (NECRO-ENGINE & UNDERWORLD)
#    ZERO stemmed chalices! 16 wholly distinct vessel & stim-injector silhouettes!
# ==============================================================================

def _sculpt_soul_marrow_vital_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #1 (+260 Máu): Ribbed dark-steel-caged bulbous crimson glass blood-bulb with twin curved rib brackets & oak cork."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 4.8, 0.0), 5.6, 4.8, M1, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.8, 0.0), (7.4, 6.6, 7.2), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    # Twin curved gothic iron rib-cage brackets embracing left & right sides of the glowing crimson heart-bulb!
    for sx in (-1.0, 1.0):
        rib = [(sx * 3.8, 4.8, 0.0), (sx * 8.6, 9.8, 0.0), (sx * 7.2, 15.8, 0.0), (sx * 2.8, 18.6, 0.0)]
        sc.add_spline_tube(rib, [1.35, 1.45, 1.3, 1.05], [1.15, 1.25, 1.1, 0.9], M1, 3, n_rings=14, n_sides=6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.7, 2.1, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.8, 0.0), 3.0, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.8, 0.0), 1.85, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_necro_vital_injector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vitality #2 (+325 Máu): Brass & carved-bone medical auto-injector syringe (ZERO emi on bone!) with winged guard & crimson barrel."""
    sc.add_beveled_box((0.0, 3.0, 0.0), (8.6, 2.4, 3.6), 0.6, M1, 1)
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 9.4, 0.0), 1.85, 2.0, M2, 2)
    # Flared carved-bone gothic knuckle-guard wings (M4 bone — ZERO emissive!)
    for sx in (-1.0, 1.0):
        wing = [(0.0, 9.6, 0.0), (sx * 5.6, 9.8, 0.0), (sx * 7.8, 12.8, 0.0), (sx * 5.2, 14.0, 0.0)]
        sc.add_spline_tube(wing, [1.45, 1.35, 1.2, 0.95], [1.2, 1.15, 1.0, 0.8], M4, 3, n_rings=12, n_sides=6, relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.2, 0.0), 3.9, 3.7, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (13.0, 16.6):
        sc.add_ring_torus((0.0, ry, 0.0), 4.3, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 22.0, 0.0), 3.3, 1.45, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 1.05, 0.55, M2, 7)


def _sculpt_ectoplasm_mana_phial(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #1 (+245 Mana): Squat hexagonal obsidian-footed sapphire crystal lantern-bottle with wide brass shoulder ring & cork."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (13.0, 2.8, 11.4), 0.75, M4, 1)
    sc.add_faceted_gem((0.0, 10.2, 0.0), (8.2, 6.2, 7.8), M3, 2, n_sides=6)
    sc.add_ring_torus((0.0, 14.2, 0.0), 7.2, 1.25, M1, 3, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.sculpt_capsule((0.0, 15.6, 0.0), (0.0, 21.2, 0.0), 2.8, 2.15, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.8, 0.0), 3.2, 0.9, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.8, 0.0), 1.9, 2.4, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_phylactery_mana_ampoule(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana #2 (+305 Mana): Slender triangular-pyramid cyan crystal ampoule caged by 3 vertical verdigris rods & stepped spire cork."""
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


def _sculpt_dual_soul_twinflask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #1: Conjoined crimson (M2) + cyan (M3) crystal twin-flask under pointed wrought-iron gothic arch handle!"""
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.8, 2.8, 7.6), 0.7, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Left glowing crimson bulb (M2) & right glowing cyan bulb (M3) glowing simultaneously!
    sc.sculpt_ellipsoid((-4.6, 10.6, 0.4), (5.0, 6.4, 5.0), M2, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((4.6, 10.6, -0.4), (5.0, 6.4, 5.0), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-4.6, 4.6):
        sc.sculpt_capsule((sx, 16.0, 0.0), (sx, 20.2, 0.0), 2.1, 1.8, M1, 4, flat_caps=True)
        sc.add_ring_torus((sx, 19.8, 0.0), 2.4, 0.72, M1, 5, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_capsule((sx, 20.2, 0.0), (sx, 23.0, 0.0), 1.55, 1.95, M4, 6, flat_caps=True, relief=RELIEF_BARK)
    # Pointed wrought-iron gothic bridge arch uniting both necks cleanly overhead!
    arch = [(-4.6, 17.6, 0.0), (-2.2, 22.8, 0.0), (0.0, 25.2, 0.0), (2.2, 22.8, 0.0), (4.6, 17.6, 0.0)]
    sc.add_spline_tube(arch, [1.15, 1.25, 1.4, 1.25, 1.15], [1.0, 1.1, 1.2, 1.1, 1.0], M1, 7, n_rings=16, n_sides=6)
    sc.add_ring_torus((0.0, 10.6, 0.0), 3.4, 1.05, M1, 8, n_seg=14, n_sides=6)


def _sculpt_dual_phylactery_rack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Vitality+Mana #2: Low bronze & obsidian laboratory carrier rack holding bold crimson (M4) & cyan (M3) hexagonal decanters!"""
    sc.add_beveled_box((0.0, 3.8, 0.0), (20.0, 3.2, 9.8), 0.9, M2, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 5.6, 0.0), 9.6, 1.1, M1, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 9.4, 5.8, 0.0), (sx * 12.2, 10.2, 0.0), (sx * 9.8, 13.6, 0.0)]
        sc.add_spline_tube(hdl, [1.3, 1.4, 1.15], [1.1, 1.2, 0.95], M5, 3, n_rings=10, n_sides=6)
    # Left glowing crimson faceted decanter (M4) + right glowing cyan faceted decanter (M3) — bold & unobstructed!
    sc.add_faceted_gem((-4.8, 11.6, 0.2), (5.4, 6.2, 5.4), M4, 4, n_sides=8)
    sc.add_faceted_gem((4.8, 11.6, 0.2), (5.4, 6.2, 5.4), M3, 5, n_sides=8)
    for sx, mid, pid in ((-4.8, M4, 6), (4.8, M3, 7)):
        sc.sculpt_capsule((sx, 16.6, 0.2), (sx, 19.6, 0.2), 2.1, 1.75, M1, pid, flat_caps=True)
        sc.add_faceted_gem((sx, 21.8, 0.2), (2.5, 2.7, 2.5), mid, pid + 2, n_sides=6)
    sc.add_beveled_box((0.0, 7.2, 0.0), (1.6, 4.4, 4.8), 0.4, M1, 10)


def _sculpt_stim_necro_overdrive(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #1 (engineer_overdrive): Notched brass-gear-collared necro-lime stim-canister with rotary T-cap & dual silver needle tips."""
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


def _sculpt_elixir_malphas_hellfire(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #2 (solar_surge): Imperial black-obsidian & bronze twin-handled underworld amphora with blazing hellfire magma belt."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 5.8, 4.8, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.4, 7.2), M1, 2, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.6, 2.15, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 10.8, 7.0), (3.4, 4.0, 2.2), M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 6.8, 12.2, 0.0), (sx * 10.8, 17.0, 0.0), (sx * 8.2, 22.0, 0.0), (sx * 3.0, 19.8, 0.0)]
        sc.add_spline_tube(hdl, [1.45, 1.5, 1.25, 1.05], [1.2, 1.25, 1.05, 0.9], M2, 5, n_rings=14, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.2, 0.0), 2.7, 2.2, M1, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 2.8, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.4, 0.0), 1.85, 2.3, M4, 8, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_ossuary_bastion(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #3 (titan_ward): Armored square dark-steel & bronze tomb-hipflask with X-straps, offset spout & glowing soul-jade core."""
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


def _sculpt_elixir_lich_starlight_focus(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #4 (starlight_focus): Tall obelisk-pyramid sapphire crystal spirit bottle in 4 bronze corner ribs & obsidian star stopper."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (15.8, 2.8, 12.6), 0.75, M1, 1)
    sc.add_beveled_box((0.0, 10.4, 0.0), (14.6, 12.4, 12.0), 1.15, M3, 2, top_scale=0.28, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-6.8, 6.8):
        for sz in (-5.4, 5.4):
            sc.sculpt_capsule((sx, 4.4, sz), (sx * 0.28, 16.4, sz * 0.28), 1.0, 0.75, M1, 3)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.5, 2.0, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.6, 0.0), 2.8, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.7, 3.1, 2.7), M4, 6, n_sides=8)


def _sculpt_stim_wraith_hyper_haste(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #5 (hyper_haste): Swept twin-finned silver & verdigris wraith stim-dart with pull-ring & glowing ectoplasm-teal core."""
    sc.add_ring_torus((0.0, 3.6, 0.0), 3.3, 1.1, M4, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 0.0), (0.0, 10.0, 0.0), 1.9, 2.1, M1, 2)
    sc.add_beveled_box((0.0, 10.2, 0.0), (10.2, 2.2, 4.2), 0.5, M4, 3)
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.4, 0.0), 3.4, 3.2, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-1.0, 1.0):
        wing = [(sx * 4.4, 10.4, 0.0), (sx * 8.4, 15.8, 0.0), (sx * 5.8, 22.0, 0.0)]
        sc.add_spline_tube(wing, [1.5, 1.35, 0.9], [1.25, 1.1, 0.75], M2, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 22.2, 0.0), 2.9, 1.35, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.2, 0.0), (0.0, 26.2, 0.0), 1.0, 0.55, M1, 7)


def _sculpt_elixir_ectoplasm_flow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #6 (aether_flow): Pinched double-bulb copper-and-iron soul gourd bottle belted with carry-loop & glowing soul-cyan brew."""
    sc.sculpt_ellipsoid((0.0, 7.2, 0.0), (7.6, 5.2, 7.4), M3, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 11.8, 0.0), 5.0, 1.35, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.2, 0.0), (5.4, 4.0, 5.4), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 18.6, 0.0), 3.6, 0.9, M4, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sling = [(-4.8, 11.8, 0.0), (-8.6, 13.6, 0.0), (-7.6, 17.6, 0.0), (-3.8, 18.4, 0.0)]
    sc.add_spline_tube(sling, [1.1, 1.15, 1.05, 0.95], [0.95, 1.0, 0.9, 0.85], M1, 5, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 2.4, 2.0, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_banshee_instinct(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #7 (void_instinct): Conical Erlenmeyer necromantic laboratory flask hugged by twin curved iron bands & wraith-magenta brew."""
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 16.4, 0.0), 8.2, 2.6, M3, 1, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 4.2, 0.0), 8.2, 1.2, M1, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    for sx in (-1.0, 1.0):
        rib = [(sx * 7.6, 4.6, 1.6), (sx * 6.8, 9.8, 2.8), (sx * 4.4, 15.2, 1.8)]
        sc.add_spline_tube(rib, [1.35, 1.25, 1.0], [1.15, 1.05, 0.85], M1, 3, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.4, 0.0), 2.6, 2.2, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.0, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 24.8, 0.0), 1.9, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_reaper_hunter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #8 (void_hunter): Diamond-faceted octahedral lich-violet hunter bottle in vertical notched bronze ring atop dark-steel base."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.65, M4, 1)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (8.0, 7.6, 6.4), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.1, 1.15, M1, 3, rot_mat=rot_z(45.0), n_seg=8, n_sides=6)
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 21.6, 0.0), 2.5, 2.1, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.2, 0.0), 2.9, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.5, 2.4, 2.5), M4, 6, n_sides=6)


def _sculpt_elixir_crypt_frost_ward(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #9 (cryo_shield): Flat octagonal dark-slate & iron crypt canteen with twin sling-rings & frosty soul-cyan boss."""
    sc.add_faceted_gem((0.0, 11.2, 0.0), (8.6, 8.4, 4.8), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.2, 1.35, M2, 2, n_seg=8, n_sides=6)
    for sx in (-8.8, 8.8):
        sc.add_ring_torus((sx, 14.8, 0.0), 2.1, 0.75, M2, 3, n_seg=12, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 11.2, 4.4), (4.8, 5.4, 2.0), M4, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 11.2, 5.6), (3.8, 4.4, 2.4), M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 11.2, -5.0), (3.2, 3.6, 2.0), M3, 8, n_sides=6)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.0, 0.0), 2.7, 2.2, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.85, 2.25, M5, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_underworld_fury(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #10 (fury): Pot-bellied riveted copper underworld battle-jug with single bold C-handle, glowing crypt-gold porthole & cork."""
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
# C. 10 BESPOKE 3D PIXEL-PBR NECRO-ENGINE & UNDERWORLD STRUCTURE SCULPTORS
# ==============================================================================

def _sculpt_soul_crematorium_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #1 (furnace): Stepped obsidian crematorium forge with domed iron hood, tall right flue & grated hellfire mouth."""
    rm = rot_y(14.0)
    sc.add_beveled_box((-0.6, 4.2, 0.0), (20.6, 4.8, 12.8), 0.85, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-0.6, 9.0, 0.0), (16.4, 5.2, 10.8), 0.8, M4, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((-1.8, 13.8, 0.0), (6.4, 4.0, 5.4), M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-1.8, 13.6, 0.0), 6.6, 0.85, M2, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((5.8, 14.4, -0.8), (5.8, 24.2, -0.8), 2.7, 2.2, M2, 5, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((5.8, 25.0, -0.8), (2.5, 2.4, 2.5), M3, 6, n_sides=6)
    # Roaring grated hellfire-ember furnace hearth mouth protruding front & side vents!
    sc.add_beveled_box((-1.0, 7.6, 5.8), (8.4, 6.4, 2.4), 0.8, M2, 7, rot_mat=rm)
    sc.add_faceted_gem((-1.0, 7.6, 6.8), (4.0, 3.6, 2.4), M3, 8, n_sides=6)
    sc.add_faceted_gem((-8.6, 9.0, 0.0), (1.8, 2.6, 2.6), M3, 9, n_sides=6)


def _sculpt_necro_drafting_table(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #2 (workbench): Wide mahogany engineer drafting table with slanted parchment (ZERO emi!), brass gear-caliper & jade lamp."""
    rm = rot_y(14.0)
    for sx in (-7.4, 7.4):
        sc.add_beveled_box((sx, 6.8, 0.0), (3.2, 10.6, 9.8), 0.55, M5, 1, rot_mat=rm)
    sc.add_beveled_box((0.0, 4.4, 0.0), (15.4, 2.0, 7.4), 0.45, M5, 2, rot_mat=rm)
    sc.add_beveled_box((0.0, 12.6, 0.0), (20.4, 3.2, 12.2), 0.75, M1, 3, rot_mat=rm @ rot_x(10.0), relief=RELIEF_WOOD_PLANKS)
    # Left bay: Tilted parchment necro-engine blueprint sheet (M4 parchment — STRICTLY ZERO emissive!)
    sc.add_beveled_box((-3.8, 15.0, 0.8), (8.8, 1.4, 8.2), 0.3, M4, 4, rot_mat=rm @ rot_x(18.0))
    # Right bay: Upright brass engineering gear-caliper gauge atop the table!
    sc.add_ring_torus((5.6, 17.6, 0.8), 3.0, 0.85, M2, 5, n_seg=14, n_sides=6)
    sc.add_faceted_gem((5.6, 17.6, 0.8), (1.9, 1.9, 1.9), M3, 6, n_sides=6)
    # Arched brass gooseneck crypt desk lamp radiating glowing soul-jade light!
    arm = [(-7.4, 14.2, -3.2), (-6.8, 22.8, -2.4), (-1.4, 22.6, -0.4)]
    sc.add_spline_tube(arm, [1.25, 1.15, 1.0], [1.15, 1.05, 0.9], M2, 7, n_rings=12, n_sides=6)
    sc.add_faceted_gem((-1.0, 21.4, -0.2), (3.0, 2.6, 3.0), M3, 8, n_sides=8)


def _sculpt_phylactery_assembly_bench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #3 (workbench): Armored abyssal-slate phylactery bench with teal oscilloscope, twin soul-cells & overhead crane probe."""
    rm = rot_y(12.0)
    for sx in (-7.4, 6.6):
        sc.add_beveled_box((sx, 6.4, 0.0), (3.4, 9.6, 10.0), 0.55, M1, 1, rot_mat=rm)
    sc.add_beveled_box((-0.4, 4.2, 0.0), (14.6, 2.0, 8.8), 0.45, M4, 2, rot_mat=rm)
    sc.add_beveled_box((-0.4, 11.6, 0.0), (19.6, 3.0, 11.4), 0.75, M1, 3, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Left bay: Necro-soul oscilloscope diagnostic unit
    sc.add_beveled_box((-4.4, 15.6, 0.6), (7.6, 5.4, 4.8), 0.6, M4, 4, rot_mat=rm)
    sc.add_beveled_box((-4.4, 15.8, 3.2), (5.8, 3.4, 1.2), 0.25, M3, 5, rot_mat=rm)
    # Right bay: Twin vertical glowing ectoplasm-teal phylactery test cells
    for cx in (4.6, 7.6):
        sc.sculpt_capsule((cx, 13.0, 1.0), (cx, 17.8, 1.0), 1.65, 1.65, M3, 6, flat_caps=True)
        sc.add_ring_torus((cx, 15.6, 1.0), 1.9, 0.55, M2, 7, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    gantry = [(-7.8, 12.6, -2.8), (-7.8, 22.8, -2.8), (2.2, 22.8, -0.8)]
    sc.add_spline_tube(gantry, [1.5, 1.4, 1.25], [1.4, 1.3, 1.15], M2, 8, n_rings=14, n_sides=6)
    sc.add_faceted_gem((2.2, 19.6, -0.8), (2.6, 2.8, 2.6), M3, 9, n_sides=8)


def _sculpt_ectoplasm_boiler_kiln(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #4 (furnace): Low wide pressurized beehive-domed copper boiler kiln with outward-canted pipes & necro-lime window."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (20.4, 3.4, 12.2), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((0.0, 10.2, 0.0), (8.2, 6.8, 7.0), M4, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.2, 0.0), 8.4, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 9.6, 6.2), (4.2, 4.0, 2.4), M3, 4)
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 19.8, 0.0), 3.6, 4.2, M2, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (3.4, 2.8, 3.4), M3, 6, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 7.6, 5.6, 0.0), (sx * 11.2, 17.8, 0.0), 2.1, 2.6, M2, 7, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx * 11.0, 17.6, 0.0), 2.9, 0.78, M1, 8, rot_mat=rot_x(90.0) @ rot_z(sx * 16.0), n_seg=14, n_sides=6)


def _sculpt_underworld_bone_altar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #5 (workbench): Four-pillared stone bone-altar with shroud drape & carved bone horns (ZERO emi!) cradling violet shard."""
    rm = rot_y(12.0)
    for sx in (-7.2, 7.2):
        for sz in (-4.0, 4.0):
            sc.add_beveled_box((sx, 6.2, sz), (3.4, 9.2, 3.2), 0.55, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 11.4, 0.0), (20.2, 3.4, 12.0), 0.8, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Dark funerary shroud drape hanging front (M2 reaper_cloak — ZERO emissive!)
    sc.add_beveled_box((0.0, 10.0, 5.6), (15.6, 4.4, 1.6), 0.45, M2, 3, rot_mat=rm, relief=RELIEF_BROCADE)
    # Twin upturned carved ivory-bone altar horns (M4 ivory_bone — ZERO emissive!) flanking floating lich-violet soul shard!
    for sx in (-1.0, 1.0):
        horn = [(sx * 7.8, 13.0, 0.0), (sx * 9.6, 17.8, 0.0), (sx * 6.4, 22.6, 0.0)]
        sc.add_spline_tube(horn, [1.6, 1.45, 0.95], [1.4, 1.25, 0.85], M4, 4, n_rings=12, n_sides=6, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem((0.0, 18.8, 0.0), (4.6, 5.4, 4.0), M3, 5, n_sides=8)
    sc.add_ring_torus((0.0, 18.8, 0.0), 6.2, 0.85, M3, 6, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)


def _sculpt_spectral_crypt_brazier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #6 (torch_brazier): Four-legged gothic iron crypt cauldron brazier with spiked bronze rim & triple cyan ghost-flame."""
    # Stepped carved stone plinth + 4 splayed forged iron cauldron claw-legs!
    sc.add_beveled_box((0.0, 3.0, 0.0), (16.4, 2.8, 14.2), 0.75, M4, 1, relief=RELIEF_VORONOI_BASALT)
    for sx in (-1.0, 1.0):
        for sz in (-1.0, 1.0):
            sc.sculpt_capsule((sx * 6.2, 4.0, sz * 5.2), (sx * 4.4, 10.4, sz * 3.8), 1.55, 1.35, M1, 2)
    # Deep scalloped iron fire-basin crowned by spiked bronze collar ring!
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (8.4, 4.4, 7.8), M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)
    for si in range(6):
        sa = si * math.tau / 6.0
        sc.add_crystal_prism((math.cos(sa) * 8.6, 14.4, math.sin(sa) * 8.6), (math.cos(sa) * 0.45, 0.89, math.sin(sa) * 0.45), 3.6, 1.05, M2, 5 + si, n_sides=4)
    # Roaring triple-tongue blazing soul-cyan ghost fire erupting high from the basin!
    sc.add_crystal_prism((0.0, 13.8, 0.0), (0.0, 1.0, 0.0), 11.2, 4.2, M3, 11, n_sides=6, tip_frac=0.60)
    sc.add_crystal_prism((-3.6, 13.6, 0.6), (-0.32, 0.94, 0.05), 8.2, 2.6, M3, 12, n_sides=5, tip_frac=0.62)
    sc.add_crystal_prism((3.6, 13.6, -0.6), (0.32, 0.94, -0.05), 8.2, 2.6, M3, 13, n_sides=5, tip_frac=0.62)


def _sculpt_soul_relay_pylon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #7 (torch_brazier): Tapered obsidian-verdigris Tesla relay obelisk with 3 copper coils & twin wing soul-jade dishes."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.4, 3.6, 11.2), 0.85, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.8, 0.0), (10.4, 4.0, 8.0), 0.75, M2, 2, top_scale=0.78)
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 22.8, 0.0), 2.1, 1.25, M1, 3)
    for ry, rad in ((11.2, 4.2), (15.0, 3.5), (18.8, 2.8)):
        sc.add_ring_torus((0.0, ry, 0.0), rad, 0.82, M4, 4, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 0.0), (3.0, 3.6, 3.0), M3, 5, n_sides=8)
    sc.sculpt_capsule((-8.2, 15.0, 0.0), (8.2, 15.0, 0.0), 1.2, 1.2, M2, 6)
    for sx, ang in ((-1.0, 28.0), (1.0, -28.0)):
        sc.add_ring_torus((sx * 8.6, 16.4, 0.6), 4.2, 1.15, M2, 7, rot_mat=rot_y(sx * 36.0) @ rot_z(ang), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 8.4, 16.4, 1.4), (2.5, 2.5, 2.0), M3, 8, n_sides=6)


def _sculpt_ossuary_reliquary_vault(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #8 (wall_pillar): Double-door obsidian & bronze catacomb reliquary vault with pointed gothic gable & gold seal."""
    sc.add_beveled_box((0.0, 3.2, 0.0), (19.6, 3.4, 10.4), 0.75, M2, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (18.0, 15.0, 9.0), 1.1, M1, 2, relief=RELIEF_VORONOI_BASALT)
    # Sharp pointed gothic pediment gable roof crowning the reliquary vault!
    sc.add_beveled_box((0.0, 20.4, 0.0), (19.6, 2.4, 10.6), 0.65, M2, 3)
    sc.add_beveled_box((0.0, 22.8, 0.0), (15.4, 3.8, 8.6), 0.65, M2, 4, top_scale=0.18)
    for sx in (-4.4, 4.4):
        sc.add_beveled_box((sx, 12.0, 4.3), (7.0, 11.4, 1.8), 0.45, M4, 5, relief=RELIEF_FLUTED_ARMOR)
    # Prominent glowing crypt-gold lock seal front & side key-runes (visible across all 4 angles!)
    sc.add_ring_torus((0.0, 12.0, 5.4), 4.4, 1.0, M2, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.0, 6.2), (3.5, 3.9, 2.2), M3, 7, n_sides=8)
    for sx in (-9.2, 9.2):
        sc.add_faceted_gem((sx, 12.0, 0.0), (1.4, 3.4, 2.6), M3, 8, n_sides=6)


def _sculpt_necro_condenser_tower(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #9 (wall_pillar): Tall ribbed cylindrical dark-steel & copper condenser tower wrapped in 3 magenta plasma rings."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (17.4, 3.6, 11.6), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 19.4, 0.0), 5.6, 4.6, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry, rad in ((8.4, 6.4), (12.8, 6.0), (17.2, 5.6)):
        sc.add_ring_torus((0.0, ry, 0.0), rad, 1.25, M3, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for sx in (-6.8, 6.8):
        sc.sculpt_capsule((sx, 4.8, 0.0), (sx * 0.85, 19.2, 0.0), 1.4, 1.15, M2, 4)
    # Twin crowning copper lightning collector horns flanking central glowing wraith-magenta orb!
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 19.8, 0.0), (sx * 6.2, 24.4, 0.0), 1.2, 0.75, M2, 5)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (3.6, 3.8, 3.6), M3, 6, n_sides=8)


def _sculpt_soulsteel_grave_anvil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #10 (workbench): Double-horned iron & bronze grave-anvil on oak stump (ZERO emi!) with jade rune & forging hammer."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.6, 4.4, 11.0), 0.8, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.add_beveled_box((0.0, 9.2, 0.0), (11.2, 6.8, 7.6), 0.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 14.8, 0.0), (16.4, 5.4, 8.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 17.6, 0.0), (15.8, 1.8, 8.0), 0.4, M2, 4)
    sc.sculpt_capsule((-6.4, 15.0, 0.0), (-13.4, 16.0, 0.0), 3.0, 1.05, M2, 5, flat_caps=False)
    sc.add_beveled_box((9.6, 15.6, 0.0), (5.2, 3.8, 6.8), 0.55, M2, 6)
    # Glowing soul-jade forge-rune belt inlay wrapping waist + glowing front & back crystals!
    sc.add_faceted_gem((0.0, 9.4, 4.2), (3.4, 2.6, 1.8), M3, 7, n_sides=8)
    sc.add_faceted_gem((0.0, 9.4, -4.2), (3.0, 2.4, 1.8), M3, 10, n_sides=8)
    sc.add_ring_torus((0.0, 9.4, 0.0), 6.2, 0.85, M3, 11, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Resting heavy blacksmith forging hammer angled atop the anvil table!
    sc.sculpt_capsule((-3.2, 19.6, 0.4), (5.2, 24.2, 0.4), 1.15, 1.15, M4, 8)
    sc.add_beveled_box((5.2, 24.0, 0.4), (4.6, 3.2, 3.2), 0.55, M2, 9, rot_mat=rot_z(-32.0))


# ==============================================================================
# D. 2 BOSS MALPHAS SUMMONS & 8 BESPOKE BOSS MALPHAS RELIC SCULPTORS
#    (All 8 Relics have rich 360-degree multi-point focal EMI -> min_band_emi >= 20!)
# ==============================================================================

def _sculpt_summon_s22_phylactery_key(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Summon #1: Oversized gothic skeleton-key with diamond openwork bow, soul-jade core gem & 3 toothed ward-bits."""
    # Ornate diamond gothic skeleton-key bow handle at bottom-end enclosing a blazing soul-jade phylactery gem!
    sc.add_ring_torus((0.0, 6.8, 0.0), 5.6, 1.4, M2, 1, rot_mat=rot_z(45.0), n_seg=4, n_sides=8)
    sc.add_ring_torus((0.0, 6.8, 0.0), 4.0, 0.9, M4, 2, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 6.8, 0.0), (3.4, 3.6, 3.4), M3, 3, n_sides=8)
    # Fluted obsidian-and-gold key barrel shaft rising upward
    sc.sculpt_capsule((0.0, 12.0, 0.0), (0.0, 26.2, 0.0), 1.85, 1.65, M1, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry in (14.4, 25.4):
        sc.add_ring_torus((0.0, ry, 0.0), 2.4, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # 3 crisp staggered horizontal toothed key ward-bits jutting right (+X) tipped with glowing soul-jade runes!
    for bi, (by, blen) in enumerate(((18.8, 6.2), (21.6, 4.6), (24.4, 6.8))):
        sc.add_beveled_box((blen * 0.5, by, 0.0), (blen, 2.0, 2.2), 0.35, M2 if bi != 1 else M4, 6 + bi)
        sc.add_faceted_gem((blen + 0.6, by, 0.0), (1.35, 1.5, 1.4), M3, 9 + bi, n_sides=6)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (2.2, 2.4, 2.2), M3, 12, n_sides=6)


def _sculpt_summon_s22_soul_censer_bell(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Summon #2: Compact tilted ritual hand-bell (ZERO twin with tall belfry gate!) with oak spire grip & violet clapper."""
    # Turned oak-wood hand-bell spire grip at top (M4 oak_wood — ZERO emissive!)
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 25.4, 0.0), 1.9, 1.45, M4, 1, flat_caps=True, relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_ellipsoid((0.0, 25.6, 0.0), (2.2, 2.0, 2.2), M1, 2)
    sc.add_ring_torus((0.0, 17.8, 0.0), 3.0, 0.95, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Flared scalloped antique brass & verdigris ritual hand-bell body!
    sc.sculpt_ellipsoid((0.0, 14.4, 0.0), (5.2, 3.8, 5.2), M1, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 14.6, 0.0), 7.6, 4.6, M1, 5, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 7.4, 0.0), 8.2, 1.4, M2, 6, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    # Glowing lich-violet censer vent ring around mid-bell + big swinging glowing clapper orb peeking underneath!
    sc.add_ring_torus((0.0, 11.4, 0.0), 6.6, 1.05, M3, 7, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 7.8, 0.0), (1.8, 4.2, 0.0), 0.9, 0.9, M2, 8)
    sc.add_faceted_gem((2.2, 3.6, 0.0), (3.2, 3.2, 3.2), M3, 9, n_sides=8)


def _sculpt_relic_s22_malphas_lich_crown(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Relic #1: Jagged 5-spire horned obsidian & gold sovereign lich crown with 360-deg multi-point soul-jade gems."""
    # Heavy faceted octagonal obsidian & gold imperial lich crown circlet band
    sc.add_ring_torus((0.0, 8.2, 0.0), 8.2, 2.0, M1, 1, rot_mat=rot_x(90.0), n_seg=8, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 6.2, 0.0), 8.6, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 10.2, 0.0), 8.4, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # 5 towering dramatic gothic crown spires rising all around the circlet (tallest front-center!)
    spire_specs = [
        (0.0, 8.0, 13.8, 2.4, M2),
        (-5.8, 5.6, 10.4, 1.9, M1),
        (5.8, 5.6, 10.4, 1.9, M1),
        (-7.6, -2.6, 8.8, 1.75, M4),
        (7.6, -2.6, 8.8, 1.75, M4),
        (0.0, -8.0, 9.2, 1.85, M2),
    ]
    for si, (sx, sz, sh, sr, sm) in enumerate(spire_specs):
        out_x, out_z = sx * 0.04, sz * 0.04
        sc.add_crystal_prism((sx, 10.0, sz), (out_x, 0.96, out_z), sh, sr, sm, 4 + si, n_sides=5, tip_frac=0.45)
        # Crown spire focal soul-jade jewels distributed 360 degrees -> guaranteed rich multi-point EMI in all 4 bands!
        sc.add_faceted_gem((sx * 1.08, 10.0 + sh * 0.56, sz * 1.08), (1.9, 2.2, 1.9), M3, 10 + si, n_sides=6)
    # Heroic blazing faceted central soul-jade diadem crest gem front & back!
    sc.add_faceted_gem((0.0, 13.6, 8.8), (3.4, 4.2, 2.6), M3, 16, n_sides=8)
    sc.add_faceted_gem((0.0, 8.6, -8.8), (2.8, 3.0, 2.2), M3, 17, n_sides=6)


def _sculpt_relic_s22_soul_engine_phylactery(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Relic #2: Upright hexagonal gothic iron-and-gold phylactery reliquary cage on claw pedestal with wide brass gears & teal soul."""
    # Wide stepped hexagonal claw-footed dark-steel & gold reliquary base pedestal
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.4, 3.2, 14.0), 0.9, M1, 1, top_scale=0.82, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 5.8, 0.0), 6.8, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    # 6 tall gothic vertical dark-steel & gold reliquary cage pillars supporting a pointed finial dome!
    for ci in range(6):
        ca = ci * math.tau / 6.0
        px, pz = math.cos(ca) * 6.4, math.sin(ca) * 6.4
        sc.sculpt_capsule((px, 5.8, pz), (px, 19.2, pz), 1.05, 0.95, M1 if ci % 2 == 0 else M2, 3 + ci, flat_caps=True)
        sc.add_faceted_gem((px * 1.06, 19.8, pz * 1.06), (1.35, 1.5, 1.35), M3, 9 + ci, n_sides=6)
    sc.add_ring_torus((0.0, 19.4, 0.0), 6.6, 1.15, M2, 15, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.add_crystal_prism((0.0, 19.6, 0.0), (0.0, 1.0, 0.0), 5.8, 3.2, M2, 16, n_sides=6, tip_frac=0.55)
    # Twin intersecting wide brass engine gear-rings orbiting the phylactery cage + huge trapped ectoplasm-teal soul prism!
    sc.add_ring_torus((0.0, 12.6, 0.0), 9.6, 1.25, M4, 17, rot_mat=rot_x(66.0) @ rot_z(-24.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 12.6, 0.0), 9.0, 1.05, M2, 19, rot_mat=rot_x(-62.0) @ rot_z(24.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, 0.0), (5.0, 6.2, 5.0), M3, 18, n_sides=8)


def _sculpt_relic_s22_underworld_ferry_lantern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Relic #3: Tall wrought-iron shepherd's crook hook-arm suspending hexagonal pagoda ferryman's cage-lantern & cyan flame."""
    # Curved wrought-iron ferryman's crook suspension arm arching from bottom-left up and over the lantern!
    crook = [(-8.2, 2.6, 0.0), (-8.6, 14.6, 0.0), (-6.8, 22.8, 0.0), (-1.2, 24.4, 0.0), (2.2, 22.4, 0.0)]
    sc.add_spline_tube(crook, [1.55, 1.45, 1.35, 1.25, 1.05], [1.4, 1.3, 1.2, 1.1, 0.95], M1, 1, n_rings=20, n_sides=8)
    sc.add_beveled_box((-8.2, 2.8, 0.0), (6.4, 2.4, 6.4), 0.5, M4, 2)
    # Hanging pagoda-hooded hexagonal verdigris-iron ferry lantern (shifted +X = 2.2)
    lx = 2.2
    sc.add_ring_torus((lx, 21.0, 0.0), 1.8, 0.65, M2, 3, n_seg=12, n_sides=6)
    sc.add_beveled_box((lx, 18.2, 0.0), (11.6, 3.2, 10.4), 0.85, M2, 4, top_scale=0.36, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((lx, 6.6, 0.0), (9.8, 2.6, 9.0), 0.7, M1, 5)
    for ci in range(4):
        ca = ci * math.pi * 0.5 + math.pi * 0.25
        cx, cz = lx + math.cos(ca) * 4.4, math.sin(ca) * 4.4
        sc.sculpt_capsule((cx, 7.6, cz), (cx, 16.8, cz), 0.85, 0.85, M1, 6 + ci, flat_caps=True)
    # Huge blazing 3D soul-cyan ferryman ghost-flame core inside cage + glowing under-beacon gem!
    sc.add_faceted_gem((lx, 12.2, 0.0), (4.2, 5.2, 4.2), M3, 10, n_sides=8)
    sc.add_faceted_gem((lx, 4.4, 0.0), (2.2, 2.4, 2.2), M3, 11, n_sides=6)


def _sculpt_relic_s22_necro_grimoire_codex(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Relic #4: Diagonal tilted CLOSED iron-bound dark-leather grimoire codex (ZERO emi on leather/pages!) with violet lock."""
    rm = rot_z(-16.0) @ rot_y(-28.0) @ rot_x(16.0)
    # Thick diagonal heavy obsidian-plated locked necromantic codex with recessed pale parchment page-block!
    sc.add_beveled_box((0.0, 12.6, 0.0), (14.6, 19.4, 7.0), 0.95, M1, 1, rot_mat=rm, relief=RELIEF_BROCADE)
    # Visible pale parchment page block edge on right (+X) and top (+Y) (M5 parchment — STRICTLY ZERO emissive!)
    p_pg = rm @ (5.8, 0.0, 0.0)
    sc.add_beveled_box((float(p_pg[0]), 12.6 + float(p_pg[1]), float(p_pg[2])), (4.4, 17.6, 5.4), 0.35, M5, 10, rot_mat=rm)
    # Ribbed dark-leather spine along left edge (M4 leather_dark — ZERO emissive!)
    p_sp0, p_sp1 = rm @ (-7.2, -9.2, 0.0), rm @ (-7.2, 9.2, 0.0)
    sc.sculpt_capsule((float(p_sp0[0]), 12.6 + float(p_sp0[1]), float(p_sp0[2])), (float(p_sp1[0]), 12.6 + float(p_sp1[1]), float(p_sp1[2])), 3.8, 3.8, M4, 2, flat_caps=True)
    for sy in (-5.6, 0.0, 5.6):
        rp = rm @ (-7.2, sy, 0.0)
        sc.add_ring_torus((float(rp[0]), 12.6 + float(rp[1]), float(rp[2])), 4.0, 0.85, M2, 3, rot_mat=rm @ rot_x(90.0), n_seg=14, n_sides=6)
    # Four heavy gilded gold corner guards + thick right-edge locking clasp strap!
    for sx in (-5.6, 5.6):
        for sy in (-8.2, 8.2):
            cp = rm @ (sx, sy, 0.0)
            sc.add_beveled_box((float(cp[0]), 12.6 + float(cp[1]), float(cp[2])), (3.6, 3.6, 7.6), 0.45, M2, 4, rot_mat=rm)
    # Protruding multi-point glowing lich-violet grimoire seal front, back & page-edge clasp!
    c_f = rm @ (0.4, 0.4, 4.0)
    sc.add_ring_torus((float(c_f[0]), 12.6 + float(c_f[1]), float(c_f[2])), 4.4, 0.95, M2, 5, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((float(c_f[0]), 12.6 + float(c_f[1]), float(c_f[2]) + 0.6), (3.5, 4.1, 2.7), M3, 6, rot_mat=rm, n_sides=8)
    c_b = rm @ (0.4, 0.4, -4.0)
    sc.add_faceted_gem((float(c_b[0]), 12.6 + float(c_b[1]), float(c_b[2]) - 0.5), (3.0, 3.6, 2.3), M3, 7, rot_mat=rm, n_sides=8)
    c_e = rm @ (8.2, 0.0, 0.0)
    sc.add_faceted_gem((float(c_e[0]), 12.6 + float(c_e[1]), float(c_e[2])), (2.4, 3.6, 2.8), M3, 8, rot_mat=rm, n_sides=6)
    c_t = rm @ (0.4, 10.2, 0.0)
    sc.add_faceted_gem((float(c_t[0]), 12.6 + float(c_t[1]), float(c_t[2])), (2.8, 2.0, 2.8), M3, 9, rot_mat=rm, n_sides=6)


def _sculpt_relic_s22_bone_hourglass_seal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Relic #5: Classic twin-bulb alchemical hourglass in 4 ivory-bone columns (ZERO emi!) with proud glowing gold soul-sand."""
    # Broad hexagonal sculpted bronze top & bottom end-cap plates
    sc.add_beveled_box((0.0, 3.2, 0.0), (15.6, 3.0, 13.8), 0.9, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 22.4, 0.0), (15.6, 3.0, 13.8), 0.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # 4 slender carved ivory-bone vertical frame columns (M4 ivory_bone — STRICTLY ZERO emissive!)
    for ci in range(4):
        ca = ci * math.pi * 0.5 + math.pi * 0.25
        px, pz = math.cos(ca) * 6.8, math.sin(ca) * 6.8
        sc.sculpt_capsule((px, 4.4, pz), (px, 21.2, pz), 1.15, 1.15, M4, 3 + ci, flat_caps=True, relief=RELIEF_BONE_VEIN)
    # Clear blown-glass hourglass shoulder collars top & bottom (recessed so inner gold sand shines cleanly 360 deg!)
    sc.add_ring_torus((0.0, 20.2, 0.0), 4.6, 1.05, M2, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((0.0, 5.4, 0.0), 4.6, 1.05, M2, 8, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((0.0, 12.8, 0.0), 3.0, 0.95, M1, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Proud blazing crypt-gold soul-sand twin faceted bulbs + glowing sand stream (un-occluded in ALL 4 angles -> EMI >= 55!)
    sc.add_crystal_prism((0.0, 19.8, 0.0), (0.0, -1.0, 0.0), 6.8, 4.9, M3, 10, n_sides=8, tip_frac=0.68)
    sc.add_crystal_prism((0.0, 5.4, 0.0), (0.0, 1.0, 0.0), 6.8, 5.1, M3, 11, n_sides=8, tip_frac=0.68)
    sc.sculpt_capsule((0.0, 10.6, 0.0), (0.0, 15.0, 0.0), 1.35, 1.35, M3, 12)
    sc.add_faceted_gem((0.0, 24.4, 0.0), (2.4, 2.0, 2.4), M3, 13, n_sides=6)


def _sculpt_relic_s22_wraith_chain_medallion(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Relic #6: Scalloped circular obsidian-silver underworld medallion hung from V-chain with proud 8-point magenta star."""
    # Draped heavy silver V-chain necklace loop rising cleanly above the medallion!
    chain = [(-3.4, 15.8, 0.0), (-6.8, 21.6, 0.0), (0.0, 24.4, 0.0), (6.8, 21.6, 0.0), (3.4, 15.8, 0.0)]
    sc.add_spline_tube(chain, [1.15, 1.25, 1.3, 1.25, 1.15], [1.0, 1.1, 1.15, 1.1, 1.0], M2, 1, n_rings=18, n_sides=6)
    # Heavy circular scalloped obsidian & silver medallion disc with 8 radiating silver crest points!
    sc.add_ring_torus((0.0, 10.2, 0.0), 7.4, 1.75, M1, 2, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 10.2, 0.0), (6.4, 6.4, 2.6), M4, 3, relief=RELIEF_VORONOI_BASALT)
    for pi in range(8):
        pa = pi * math.tau / 8.0
        sc.add_crystal_prism((math.cos(pa) * 7.6, 10.2 + math.sin(pa) * 7.6, 0.0), (math.cos(pa), math.sin(pa), 0.0), 2.8, 1.25, M2, 4 + pi, n_sides=4)
    # Prominent double-sided 3D wraith-magenta banshee star-crystal + glowing rune rim + 4 cardinal spark gems (EMI >= 35 all bands!)
    sc.add_faceted_gem((0.0, 10.2, 0.0), (5.0, 5.2, 5.6), M3, 12, n_sides=8)
    sc.add_ring_torus((0.0, 10.2, 0.0), 6.2, 0.85, M3, 14, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    for ca in (0.0, math.pi * 0.5, math.pi, math.pi * 1.5):
        sc.add_faceted_gem((math.cos(ca) * 7.6, 10.2 + math.sin(ca) * 7.6, 0.0), (2.1, 2.1, 2.4), M3, 13, n_sides=6)


def _sculpt_relic_s22_spectral_skull_chalice(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Relic #7: THE ONLY STEMMED CHALICE IN BATCH 11! Flared gold foot, slender bone stem (ZERO emi!), dark cup & lime fire."""
    # Wide flared ceremonial bronze/gold chalice foot + slender sculpted ivory-bone stem (M4 bone — ZERO emissive!)
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 6.6, 3.0, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.6, 0.0), 6.8, 0.95, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 12.0, 0.0), 1.9, 1.75, M4, 3, flat_caps=True, relief=RELIEF_BONE_VEIN)
    sc.sculpt_ellipsoid((0.0, 8.6, 0.0), (3.1, 1.9, 3.1), M2, 4)
    # Deep ornate dark-steel & gold ceremonial goblet cup with twin sculpted skull-bosses front & back
    sc.sculpt_capsule((0.0, 11.8, 0.0), (0.0, 18.2, 0.0), 4.0, 7.6, M1, 5, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 18.2, 0.0), 7.8, 1.25, M2, 6, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    for sz in (-6.0, 6.0):
        sc.sculpt_ellipsoid((0.0, 15.0, sz), (2.5, 2.6, 1.6), M4, 7, relief=RELIEF_BONE_VEIN)
    # Glowing necro-lime soul-rune ring encircling lower goblet belly & 4 side gems (guarantees rich LOW/SIDE EMI!)
    sc.add_ring_torus((0.0, 12.6, 0.0), 5.0, 1.05, M3, 11, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    for ca in (0.0, math.pi * 0.5, math.pi, math.pi * 1.5):
        sc.add_faceted_gem((math.cos(ca) * 6.8, 15.4, math.sin(ca) * 6.8), (1.75, 1.95, 1.75), M3, 12, n_sides=6)
    # Overflowing blazing necro-lime soul-elixir dome & tall twisting spectral wisps rising cleanly above rim!
    sc.sculpt_ellipsoid((0.0, 19.2, 0.0), (6.5, 3.5, 6.5), M3, 8, relief=RELIEF_GEL_CAUSTIC)
    sc.add_crystal_prism((0.0, 19.6, 0.0), (0.0, 1.0, 0.0), 6.8, 3.5, M3, 9, n_sides=6, tip_frac=0.58)
    for sx in (-1.0, 1.0):
        wisp = [(sx * 3.8, 19.4, 0.0), (sx * 5.6, 22.8, sx * 1.2), (sx * 2.2, 25.4, 0.0)]
        sc.add_spline_tube(wisp, [1.35, 1.15, 0.8], [1.15, 1.0, 0.7], M3, 10, n_rings=10, n_sides=6)


def _sculpt_relic_s22_graveyard_bell_totem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss Malphas Relic #8: Tall monumental twin-column granite belfry gate with steep spire roof, hung bell & twin ember braziers."""
    # Wide stepped granite-and-obsidian graveyard gate plinth! (100% distinct from tilted hand-bell & wide boiler!)
    sc.add_beveled_box((0.0, 2.8, 0.0), (19.2, 2.8, 9.6), 0.75, M1, 1, relief=RELIEF_VORONOI_BASALT)
    # Twin tall slender granite archway columns framing wide open gothic gate space left & right
    for sx in (-7.4, 7.4):
        sc.add_beveled_box((sx, 11.0, 0.0), (3.4, 14.4, 4.8), 0.55, M1, 2, relief=RELIEF_VORONOI_BASALT)
        sc.add_beveled_box((sx, 18.6, 0.0), (4.4, 1.6, 5.4), 0.4, M4, 3)
        sc.add_faceted_gem((sx, 20.6, 0.0), (2.2, 2.6, 2.2), M3, 4, n_sides=6)
    # Arched gothic crossbeam lintel + steep towering bronze spire roof gable & cross-finial crowning top!
    sc.add_beveled_box((0.0, 18.2, 0.0), (18.0, 2.2, 6.0), 0.5, M4, 5)
    sc.add_beveled_box((0.0, 22.4, 0.0), (11.6, 6.4, 6.4), 0.6, M2, 6, top_scale=0.10, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-2.4, 24.4, 0.0), (2.4, 24.4, 0.0), 0.85, 0.85, M2, 11)
    # Heavy suspended bronze cemetery bell hanging centered inside the open stone archway with glowing ember clapper!
    sc.sculpt_capsule((0.0, 9.4, 0.0), (0.0, 15.8, 0.0), 4.6, 2.6, M2, 7, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.2, 0.0), 5.0, 0.95, M4, 8, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 7.6, 0.0), (2.8, 3.0, 2.8), M3, 9, n_sides=8)
    sc.add_ring_torus((0.0, 12.6, 0.0), 4.2, 0.78, M3, 10, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)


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
# 64 UNIQUE BATCH 11 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 NECRO-ENGINE & UNDERWORLD MATERIALS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 11 MATERIALS (B11_SHARED_MATS — strictly pre-B11!)
    # --------------------------------------------------------------------------
    {
        "id": "mat_soulsteel_bone_ingot",
        "name": "Thỏi Thép Hồn Cốt U Minh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Thỏi thép đen luyện cùng cốt trắng kẹp đai đồng gỉ nạm tinh thể hồn ngọc lục bảo — Hợp kim nền tảng rèn bánh răng khóa hồn, pít-tông hồn cốt và Chìa Hộp Hồn Triệu Hồi Malphas.",
        "sculpt": _fn_sculpt(
            _sculpt_soulsteel_bone_ingot, {1: "dark_steel", 2: "verdigris", 3: "emerald", 4: "ivory_bone"},
            emissive={3: EMI_SOUL_JADE}, spec_mats={1, 2}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_phylactery_jade_glass",
        "name": "Kính Hộp Hồn Ngọc Lục Bảo",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.26, 0.94, 0.90],
        "desc": "Tấm kính lục giác đóng khung đồng cổ hắc diện sáu vuốt giam giữ lõi quang phổ ngoại chất xanh ngọc dùng chế bóng đèn triode, bình chưng cất và Chìa Hộp Hồn Triệu Hồi Malphas.",
        "sculpt": _fn_sculpt(
            _sculpt_phylactery_jade_glass, {1: "bronze", 2: "obsidian", 3: "soul_teal", 4: "glass_ice"},
            emissive={3: EMI_ECTO_TEAL}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_ectoplasm_turbine_coil",
        "name": "Cuộn Tua-Bin Ngoại Chất Linh Hồn",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 0.98, 0.30],
        "desc": "Bánh công tác đồng thau bốn cánh bọc vành đồng đỏ dẫn vòng ngoại chất xanh dạ quang tạo lực đẩy cho động cơ hồn, ống ngưng tụ và Chuông Dẫn Hồn Thức Tỉnh Pháp Vương.",
        "sculpt": _fn_sculpt(
            _sculpt_ectoplasm_turbine_coil, {1: "abyssal_slate", 2: "brass", 3: "lime_core", 4: "copper"},
            emissive={3: EMI_NECRO_LIME}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_grave_chain_rivets",
        "name": "Xích Đinh Tán Hầm Mộ Cổ",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Ba mắt xích sắt rèn liền kèm đôi đinh tán đồng khóa chặt viên tinh hỏa địa ngục dùng ghép pít-tông hồn cốt, ròng rọc xích hầm mộ và Chìa Hộp Hồn Triệu Hồi Malphas.",
        "sculpt": _fn_sculpt(
            _sculpt_grave_chain_rivets, {1: "iron", 2: "bronze", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_HELLFIRE_EMBER}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_necro_capacitor_urn",
        "name": "Tụ Điện Bình Cốt U Linh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.78, 0.46, 1.0],
        "desc": "Hộp tụ hắc diện nắp xương trắng vươn đôi cực đồng đỏ ngang hông đội hai vòm điện tử linh tím rực dùng chế bóng đèn triode, phiến mạch cổ ngữ và Chuông Dẫn Hồn Thức Tỉnh Pháp Vương.",
        "sculpt": _fn_sculpt(
            _sculpt_necro_capacitor_urn, {1: "obsidian", 2: "copper", 3: "void_core", 4: "skull_cream"},
            emissive={3: EMI_LICH_VIOLET}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_wraith_shroud_cloth",
        "name": "Vải Khăn Liệm Oán Linh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.30, 0.92, 1.0],
        "desc": "Tấm vải liệm xám tối treo thanh đồng uốn đuôi nạm ngọc dẫn hồn xanh lam giúp cách nhiệt, lọc khí cho ống bễ thổi, lõi lọc linh hồn và Chuông Dẫn Hồn Thức Tỉnh Pháp Vương.",
        "sculpt": _fn_sculpt(
            _sculpt_wraith_shroud_cloth, {1: "reaper_cloak", 2: "bronze", 3: "cyan_core", 4: "leather_dark"},
            emissive={3: EMI_SOUL_CYAN}, spec_mats={2}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_underworld_obsidian_slab",
        "name": "Phiến Hắc Diện Địa Ngục",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Phiến đá hắc diện núi lửa nẹp thép đen nứt mạch nham thạch địa ngục rực cháy làm nền rèn phiến mạch hầm cốt, bộ chế hòa khí lửa và Chuông Dẫn Hồn Thức Tỉnh Pháp Vương.",
        "sculpt": _fn_sculpt(
            _sculpt_underworld_obsidian_slab, {1: "obsidian", 2: "dark_steel", 3: "flame_orange", 4: "granite_slate"},
            emissive={3: EMI_HELLFIRE_EMBER}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_soul_lantern_optic",
        "name": "Thấu Kính Đèn Dẫn Hồn U Minh",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.84, 0.28],
        "desc": "Thấu kính đa vòng đóng viền đồng gỉ tám chấu có quai treo gom luồng ánh vàng u minh soi tỏ lối đi cho van hộp hồn, quả dọi hầm mộ và Chìa Hộp Hồn Triệu Hồi Malphas.",
        "sculpt": _fn_sculpt(
            _sculpt_soul_lantern_optic, {1: "verdigris", 2: "brass", 3: "gold_core", 4: "obsidian"},
            emissive={3: EMI_CRYPT_GOLD}, yaw=18.0, pitch=14.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS MALPHAS DROP MATERIALS (exact loot IDs!)
    {
        "id": "mat_malphas_soul_crystal",
        "name": "Tinh Thể Hồn Vương Malphas",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Cụm bốn mũi pha lê hồn ngọc lục bảo mọc từ bệ hắc diện viền xương vàng rơi từ Đại Tử Linh Pháp Vương Malphas — Dùng dựng Tế Đàn Hồn Cốt Địa Ngục và chế Bình Bùng Nổ Địa Ngục Malphas.",
        "sculpt": _fn_sculpt(
            _sculpt_malphas_soul_crystal, {1: "obsidian", 2: "gold", 3: "emerald", 4: "ivory_bone"},
            emissive={3: EMI_SOUL_JADE}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_lich_marrow_ash",
        "name": "Tro Tủy Pháp Vương U Minh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.78, 0.46, 1.0],
        "desc": "Chén thép đen viền đồng đầy tro tủy trắng bốc đôi dải hồn tím cuộn xoáy rơi từ Đại Tử Linh Pháp Vương Malphas — Dùng dựng Kho Hộp Cốt Địa Ngục và chưng cất Bình Tụ Hồn Pháp Vương.",
        "sculpt": _fn_sculpt(
            _sculpt_lich_marrow_ash, {1: "dark_steel", 2: "bronze", 3: "void_core", 4: "skull_cream"},
            emissive={3: EMI_LICH_VIOLET}, spec_mats={1, 2}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_spectral_ectoplasm_core",
        "name": "Lõi Ngoại Chất U Linh Malphas",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.26, 0.94, 0.90],
        "desc": "Ba vòng giam hãm đồng gỉ và sắt xoay lồng quanh cầu ngoại chất xanh ngọc rơi từ Đại Tử Linh Pháp Vương Malphas — Dùng dựng Lò Hơi Ngoại Chất U Minh và chế Ống Tiêm Oán Linh Siêu Tốc.",
        "sculpt": _fn_sculpt(
            _sculpt_spectral_ectoplasm_core, {1: "verdigris", 2: "iron", 3: "soul_teal", 4: "obsidian"},
            emissive={3: EMI_ECTO_TEAL}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_underworld_rune_shard",
        "name": "Mảnh Cổ Ngữ Địa Ngục Malphas",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.84, 0.28],
        "desc": "Mảnh bia hắc diện sắc nhọn quấn dây đồng nứt sáng cổ ngữ vàng rực rơi từ Đại Tử Linh Pháp Vương Malphas — Dùng dựng Trụ Ngưng Tụ Động Cơ Hồn và chế Bình Bầu Dòng Chảy Ngoại Chất.",
        "sculpt": _fn_sculpt(
            _sculpt_underworld_rune_shard, {1: "obsidian", 2: "copper", 3: "gold_core", 4: "granite_slate"},
            emissive={3: EMI_CRYPT_GOLD}, yaw=18.0, pitch=14.0,
        ),
    },

    #    #13..#28 = 16 CRAFTED ADVANCED NECRO-ENGINE TECH MATERIALS (0 dead-ends, incl. 3 blueprints!)
    {
        "id": "mat_soul_gear_ratchet",
        "name": "Bánh Răng Khóa Hồn U Minh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 0.98, 0.30],
        "desc": "Bánh răng thép thẫm tám răng gắn cần cóc đồng thau giữ nhịp một chiều quanh trục xanh dạ quang dùng chế rô-to hầm mộ, ống đồ án động cơ tử linh và ống tiêm sinh huyết.",
        "sculpt": _fn_sculpt(
            _sculpt_soul_gear_ratchet, {1: "abyssal_slate", 2: "brass", 3: "lime_core", 4: "iron"},
            emissive={3: EMI_NECRO_LIME}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_ectoplasm_condenser_pipe",
        "name": "Ống Ngưng Tụ Ngoại Chất",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.30, 0.92, 1.0],
        "desc": "Đoạn ống đồng uốn cong chữ S gắn mặt bích đồng gỉ và đồng hồ áp suất dẫn dòng ngoại chất xanh lam ổn định cho bình chưng cất, bản vẽ lò hỏa táng và Lò Hỏa Táng Luyện Hồn.",
        "sculpt": _fn_sculpt(
            _sculpt_ectoplasm_condenser_pipe, {1: "copper", 2: "verdigris", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_SOUL_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_bone_piston_rod",
        "name": "Pít-Tông Hồn Cốt Thủy Lực",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Xi-lanh thép đen bọc đai áp suất hồn ngọc đẩy trục pít-tông xương trắng lắp khớp đồng thau tạo lực nén cực đại cho ròng rọc xích, ống đồ án động cơ và Đe Rèn Thép Hồn Cốt.",
        "sculpt": _fn_sculpt(
            _sculpt_bone_piston_rod, {1: "dark_steel", 2: "brass", 3: "emerald", 4: "ivory_bone"},
            emissive={3: EMI_SOUL_JADE}, spec_mats={1, 2}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_phylactery_relay_valve",
        "name": "Van Xả Hộp Hồn Áp Suất",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Cụm ống chữ T bằng sắt gắn tay vặn bốn chấu đỏ sẫm và bầu xả áp lửa địa ngục điều tiết luồng khí nóng cho bản vẽ lò hỏa táng, Lò Hơi Ngoại Chất và Bình Cuồng Nộ Lửa Địa Ngục.",
        "sculpt": _fn_sculpt(
            _sculpt_phylactery_relay_valve, {1: "iron", 2: "crimson_metal", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_HELLFIRE_EMBER}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_necro_diode_tube",
        "name": "Bóng Đèn Triode Tử Linh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.78, 0.46, 1.0],
        "desc": "Bóng đèn chân không thủy tinh trên đế hắc diện bốn chấu đồng thau phát tia sợi đốt tử linh tím rực dùng chế rô-to máy phát, Bàn Lắp Ráp Hộp Hồn và Ống Tiêm Ép Xung Động Cơ Hồn.",
        "sculpt": _fn_sculpt(
            _sculpt_necro_diode_tube, {1: "glass_ice", 2: "brass", 3: "void_core", 4: "obsidian"},
            emissive={3: EMI_LICH_VIOLET}, spec_mats={1, 2}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_wraith_bellows_duct",
        "name": "Ống Bễ Thổi Khí Oán Linh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.26, 0.94, 0.90],
        "desc": "Bễ thổi gỗ gụ bọc da sẫm nối đầu phun đồng thổi luồng khí ngoại chất xanh ngọc rực lửa dùng chế bộ chế hòa khí lửa địa ngục, Lò Hỏa Táng Luyện Hồn và Bình Khiên Sương Hầm Mộ.",
        "sculpt": _fn_sculpt(
            _sculpt_wraith_bellows_duct, {1: "mahogany", 2: "bronze", 3: "soul_teal", 4: "leather_dark"},
            emissive={3: EMI_ECTO_TEAL}, spec_mats={2}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_ossuary_circuit_tablet",
        "name": "Phiến Mạch Cổ Ngữ Hầm Cốt",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.84, 0.28],
        "desc": "Phiến mạch bát giác hắc diện tám chân đồng khắc nổi đường dẫn cổ ngữ ánh vàng điều khiển chính xác sổ đồ án thánh điện, Bàn Lắp Ráp Hộp Hồn và Ống Tiêm Ép Xung Động Cơ Hồn.",
        "sculpt": _fn_sculpt(
            _sculpt_ossuary_circuit_tablet, {1: "obsidian", 2: "copper", 3: "gold_core", 4: "dark_steel"},
            emissive={3: EMI_CRYPT_GOLD}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_grave_pendulum_weight",
        "name": "Quả Dọi Hồn Hầm Mộ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Quả dọi sắt bọc vòng đồng treo dưới xà vòm hầm mộ kết mũi pha lê hồn ngọc cân bằng lực cho ròng rọc xích địa ngục, Ống Tiêm Oán Linh Siêu Tốc và Bình Săn Hồn Tử Thần.",
        "sculpt": _fn_sculpt(
            _sculpt_grave_pendulum_weight, {1: "bronze", 2: "iron", 3: "emerald", 4: "abyssal_slate"},
            emissive={3: EMI_SOUL_JADE}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_hellfire_carburetor_core",
        "name": "Bộ Chế Hòa Khí Lửa Địa Ngục",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Khối hòa khí thép đen gắn họng hút đồng và đôi vòi phun lửa địa ngục rực cháy trộn nhiên liệu cao áp cho Đài Lửa Hầm Mộ U Linh và Bình Cuồng Nộ Lửa Địa Ngục.",
        "sculpt": _fn_sculpt(
            _sculpt_hellfire_carburetor_core, {1: "dark_steel", 2: "bronze", 3: "flame_core", 4: "copper"},
            emissive={3: EMI_HELLFIRE_EMBER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_spirit_filter_cartridge",
        "name": "Lõi Lọc Linh Hồn Đóng Hộp",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.42, 0.82],
        "desc": "Ống lọc công nghiệp viền đồng gỉ có tay xách bạc chứa lõi thanh lọc oán linh ánh hồng tím dùng chế Kho Hộp Cốt Địa Ngục, Bình Hộ Thuẫn Xương Thép và Huyết Thanh Cảm Giác Oán Linh.",
        "sculpt": _fn_sculpt(
            _sculpt_spirit_filter_cartridge, {1: "verdigris", 2: "silver", 3: "magenta_core", 4: "dark_steel"},
            emissive={3: EMI_WRAITH_MAGENTA}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_soul_distiller_alembic",
        "name": "Bình Chưng Cất Cổ Ngỗng Hồn",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 0.98, 0.30],
        "desc": "Bầu chưng cất đồng đỏ đặt trên kiềng hắc diện vươn ống cổ ngỗng nhỏ từng giọt tinh chất ngoại chất xanh dạ quang để điều chế mọi bình sinh lực, ma năng và giá đôi pháp vương.",
        "sculpt": _fn_sculpt(
            _sculpt_soul_distiller_alembic, {1: "copper", 2: "iron", 3: "lime_core", 4: "obsidian"},
            emissive={3: EMI_NECRO_LIME}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_crypt_dynamo_rotor",
        "name": "Rô-To Máy Phát Điện Hầm Mộ",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.42, 0.74, 1.0],
        "desc": "Lõi rô-to sắt đồng thẳng đứng gắn đôi chổi than đồng thau quấn vòng từ trường xanh lam cấp điện tử linh cho sổ đồ án thánh điện, Tháp Tiếp Dẫn Linh Hồn và Trụ Ngưng Tụ Động Cơ Hồn.",
        "sculpt": _fn_sculpt(
            _sculpt_crypt_dynamo_rotor, {1: "iron", 2: "copper", 3: "potion_sapphire", 4: "brass"},
            emissive={3: EMI_ABYSS_SAPPHIRE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_underworld_chain_pulley",
        "name": "Ròng Rọc Xích Hầm Địa Ngục",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.30, 0.92, 1.0],
        "desc": "Cụm ròng rọc hai má đồng lắp móc cẩu sắt rèn và rãnh puly dẫn năng lượng xanh lam hỗ trợ nâng hạ tại Bàn Thiết Kế Động Cơ Hồn, Bình Đôi Song Dược và Ống Ma Năng Hộp Hồn.",
        "sculpt": _fn_sculpt(
            _sculpt_underworld_chain_pulley, {1: "iron", 2: "bronze", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_SOUL_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blueprint_soul_crematorium",
        "name": "Bản Vẽ Lò Hỏa Táng Luyện Hồn",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Bảng vẽ gỗ gụ kẹp thước chữ T đồng giữ tờ đồ án hiện nổi kết cấu ống khói và buồng đốt lửa địa ngục hướng dẫn dựng Lò Hỏa Táng Luyện Hồn và Lò Hơi Ngoại Chất U Minh.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_soul_crematorium, {1: "parchment", 2: "brass", 3: "flame_core", 4: "mahogany", 5: "abyssal_slate"},
            emissive={3: EMI_HELLFIRE_EMBER}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blueprint_necro_engine",
        "name": "Ống Đồ Án Động Cơ Tử Linh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Ống đựng bản vẽ bọc da sẫm bịt nắp đồng đóng dấu bánh răng hồn ngọc lưu giữ thiết kế Bàn Thiết Kế Động Cơ Hồn, Bàn Lắp Ráp Hộp Hồn và Đe Rèn Thép Hồn Cốt.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_necro_engine, {1: "leather_dark", 2: "bronze", 3: "emerald", 4: "iron"},
            emissive={3: EMI_SOUL_JADE}, spec_mats={2, 4}, yaw=20.0, pitch=14.0, tilt=-32.0,
        ),
    },
    {
        "id": "mat_blueprint_ossuary_sanctum",
        "name": "Sổ Đồ Án Thánh Điện Hầm Cốt",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.78, 0.46, 1.0],
        "desc": "Cuốn sổ kiến trúc hắc diện bọc góc đồng mở rộng trang giấy da chiếu nổi cổng vòm hầm cốt tím rực hướng dẫn dựng Tế Đàn Hồn Cốt, Đài Lửa Hầm Mộ và Tháp Tiếp Dẫn Linh Hồn.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_ossuary_sanctum, {1: "obsidian", 2: "bronze", 3: "void_core", 4: "parchment"},
            emissive={3: EMI_LICH_VIOLET}, spec_mats={2}, yaw=-16.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, NECRO-STIMPACKS & UNDERWORLD ELIXIRS (kind: "consumable")
    #    #29..#34 = 2 Vitality (+260/+325 Máu) + 2 Mana (+245/+305 Mana) + 2 Dual vessels
    #    #35..#44 = 10 Combat Stimpacks/Elixirs (100% player_2d3d.gd parity, 295..350s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_soul_marrow_vital_flask",
        "name": "Bình Huyết Tủy Hồn Đỏ",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 260,
        "glow": [1.0, 0.28, 0.42],
        "desc": "Hồi ngay 260 Máu — Bình thủy tinh tròn bọc đôi nẹp sườn thép đen chứa dịch huyết tủy đỏ rực nút gỗ sồi hồi phục sinh lực tức thì giữa địa ngục u minh.",
        "sculpt": _fn_sculpt(
            _sculpt_soul_marrow_vital_flask, {1: "dark_steel", 2: "oak_wood", 3: "potion_crimson", 4: "glass_ice"},
            emissive={3: EMI_VITAL_CRIMSON}, spec_mats={1, 4}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_necro_vital_injector",
        "name": "Ống Tiêm Sinh Huyết Tử Linh",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 325,
        "glow": [1.0, 0.28, 0.42],
        "desc": "Hồi ngay 325 Máu — Ống tiêm cơ khí đồng thau gắn vành bảo vệ chạm xương trắng và mũi kim bạc truyền thẳng huyết thanh đỏ đậm tái tạo sinh mệnh chớp nhoáng.",
        "sculpt": _fn_sculpt(
            _sculpt_necro_vital_injector, {1: "brass", 2: "silver", 3: "crimson_core", 4: "ivory_bone"},
            emissive={3: EMI_VITAL_CRIMSON}, spec_mats={1, 2}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_ectoplasm_mana_phial",
        "name": "Bình Ma Năng Ngoại Chất Lam",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 245,
        "glow": [0.42, 0.74, 1.0],
        "desc": "Hồi ngay 245 Mana — Bình pha lê lục giác đặt trên đế hắc diện viền vai đồng thau chứa dung dịch ngoại chất xanh lam nạp đầy ma năng cho kỹ sư tử linh.",
        "sculpt": _fn_sculpt(
            _sculpt_ectoplasm_mana_phial, {1: "brass", 2: "oak_wood", 3: "potion_sapphire", 4: "obsidian"},
            emissive={3: EMI_ABYSS_SAPPHIRE}, spec_mats={1, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_phylactery_mana_ampoule",
        "name": "Ống Ma Năng Hộp Hồn U Minh",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 305,
        "glow": [0.30, 0.92, 1.0],
        "desc": "Hồi ngay 305 Mana — Ống lăng trụ tam giác kẹp ba thanh đồng gỉ cổ bạc cô đặc luồng linh lực xanh lam tinh khiết bổ sung nguồn phép dồi dào.",
        "sculpt": _fn_sculpt(
            _sculpt_phylactery_mana_ampoule, {1: "verdigris", 2: "oak_wood", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_SOUL_CYAN}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_soul_twinflask",
        "name": "Bình Đôi Song Dược U Minh",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 265,
        "mana": 250,
        "glow": [0.76, 0.56, 0.96],
        "desc": "Hồi ngay 265 Máu và 250 Mana — Đôi bầu pha lê nối liền dưới vòm tay cầm sắt rèn phát sáng song song huyết thanh đỏ thắm và linh dịch xanh lam.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_soul_twinflask, {1: "iron", 2: "crimson_core", 3: "cyan_core", 4: "oak_wood"},
            emissive={2: EMI_VITAL_CRIMSON, 3: EMI_SOUL_CYAN}, spec_mats={1}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_phylactery_rack",
        "name": "Giá Đôi Song Dược Pháp Vương",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 330,
        "mana": 310,
        "glow": [0.78, 0.54, 0.96],
        "desc": "Hồi ngay 330 Máu và 310 Mana — Giá xách đồng hắc diện hai quai bạc nâng cặp bình lục giác đỏ rực và lam sáng khôi phục toàn diện sinh lực lẫn ma năng.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_phylactery_rack, {1: "bronze", 2: "obsidian", 3: "cyan_core", 4: "crimson_core", 5: "silver"},
            emissive={3: EMI_SOUL_CYAN, 4: EMI_VITAL_CRIMSON}, spec_mats={1, 5}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_stim_necro_overdrive",
        "name": "Ống Tiêm Ép Xung Động Cơ Hồn",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 315.0,
        "mana": 100,
        "glow": [0.56, 0.98, 0.30],
        "desc": "Hồi 100 Mana và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Tháp pháo trong 315 giây) đẩy tua-bin ngoại chất và dàn pháo tử linh lên công suất tối đa!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_necro_overdrive, {1: "brass", 2: "silver", 3: "lime_core", 4: "obsidian"},
            emissive={3: EMI_NECRO_LIME}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_malphas_hellfire",
        "name": "Bình Bùng Nổ Địa Ngục Malphas",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 350.0,
        "heal": 135,
        "glow": [1.0, 0.58, 0.20],
        "desc": "Hồi 135 Máu và kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 Máu/giây trong 350 giây) — Tinh luyện từ Tinh Thể Hồn Vương của Đại Tử Linh Pháp Vương Malphas!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_malphas_hellfire, {1: "obsidian", 2: "bronze", 3: "flame_core", 4: "oak_wood"},
            emissive={3: EMI_HELLFIRE_EMBER}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_ossuary_bastion",
        "name": "Bình Hộ Thuẫn Xương Thép",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 330.0,
        "glow": [0.28, 0.96, 0.58],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 330 giây) từ bình thép đen nẹp đai đồng chéo kết giáp hộ thể hồn ngọc vững chắc!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_ossuary_bastion, {1: "dark_steel", 2: "bronze", 3: "emerald", 4: "abyssal_slate", 5: "oak_wood"},
            emissive={3: EMI_SOUL_JADE}, spec_mats={1, 2}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_lich_starlight_focus",
        "name": "Bình Tụ Hồn Pháp Vương",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 345.0,
        "glow": [0.42, 0.74, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 Mana/giây và giảm 16% tiêu hao Mana trong 345 giây) — Chưng cất từ Tro Tủy Pháp Vương của Đại Tử Linh Pháp Vương Malphas!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_lich_starlight_focus, {1: "bronze", 2: "glass_ice", 3: "potion_sapphire", 4: "obsidian"},
            emissive={3: EMI_ABYSS_SAPPHIRE}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_wraith_hyper_haste",
        "name": "Ống Tiêm Oán Linh Siêu Tốc",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 305.0,
        "glow": [0.26, 0.94, 0.90],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 305 giây) — Tinh chế từ Lõi Ngoại Chất U Linh của Đại Tử Linh Pháp Vương Malphas tăng tốc thần tốc!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_wraith_hyper_haste, {1: "silver", 2: "verdigris", 3: "soul_teal", 4: "brass"},
            emissive={3: EMI_ECTO_TEAL}, yaw=-22.0, pitch=14.0, tilt=-38.0,
        ),
    },
    {
        "id": "cons_elixir_ectoplasm_flow",
        "name": "Bình Bầu Dòng Chảy Ngoại Chất",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 325.0,
        "mana": 110,
        "glow": [0.30, 0.92, 1.0],
        "desc": "Hồi 110 Mana và kích hoạt Dòng Chảy Aether (+8 Mana/giây và giảm 20% tiêu hao Mana trong 325 giây) — Điều chế từ Mảnh Cổ Ngữ Địa Ngục của Đại Tử Linh Pháp Vương Malphas!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_ectoplasm_flow, {1: "copper", 2: "oak_wood", 3: "cyan_core", 4: "iron"},
            emissive={3: EMI_SOUL_CYAN}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_banshee_instinct",
        "name": "Huyết Thanh Cảm Giác Oán Linh",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 310.0,
        "glow": [0.98, 0.42, 0.82],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 310 giây) mài sắc giác quan oán linh phát hiện mọi sơ hở giữa màn sương địa ngục!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_banshee_instinct, {1: "iron", 2: "oak_wood", 3: "magenta_core", 4: "glass_ice"},
            emissive={3: EMI_WRAITH_MAGENTA}, spec_mats={1, 4}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_reaper_hunter",
        "name": "Bình Săn Hồn Tử Thần",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 340.0,
        "glow": [0.78, 0.46, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Không (+30% Sát thương và +18% Chí mạng trong 340 giây) kết tinh ma lực tím tử linh sắc lẹm săn diệt những linh thể cường đại!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_reaper_hunter, {1: "bronze", 2: "silver", 3: "void_core", 4: "dark_steel"},
            emissive={3: EMI_LICH_VIOLET}, spec_mats={1, 2}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_crypt_frost_ward",
        "name": "Bình Khiên Sương Hầm Mộ",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "cryo_shield",
        "buff_duration": 320.0,
        "glow": [0.30, 0.92, 1.0],
        "desc": "Kích hoạt Khiên Băng Giá (+12 Giáp và +50% Phản sát thương trong 320 giây) bao phủ lớp băng khí hầm mộ xanh lạnh phản ngược đòn đánh kẻ thù!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_crypt_frost_ward, {1: "abyssal_slate", 2: "iron", 3: "cyan_core", 4: "silver", 5: "oak_wood"},
            emissive={3: EMI_SOUL_CYAN}, spec_mats={2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_underworld_fury",
        "name": "Bình Cuồng Nộ Lửa Địa Ngục",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 295.0,
        "glow": [1.0, 0.84, 0.28],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 295 giây) khuấy động hỏa khí u minh ánh vàng rực trong vò đồng kích phát sức mạnh cuồng bạo!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_underworld_fury, {1: "copper", 2: "obsidian", 3: "gold_core", 4: "oak_wood", 5: "brass"},
            emissive={3: EMI_CRYPT_GOLD}, spec_mats={1, 5}, yaw=18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE NECRO-ENGINE & UNDERWORLD STRUCTURES (kind: "structure")
    #    Uses verified struct_ids: furnace, workbench, torch_brazier, wall_pillar
    # --------------------------------------------------------------------------
    {
        "id": "struct_soul_crematorium_forge",
        "name": "Lò Hỏa Táng Luyện Hồn 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Chuột phải đặt lò hỏa táng hắc diện mái vòm sắt ống khói cao rực lửa địa ngục — Hoạt động như Lò Nung tinh luyện hợp kim thép hồn cốt.",
        "sculpt": _fn_sculpt(
            _sculpt_soul_crematorium_forge, {1: "obsidian", 2: "iron", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_HELLFIRE_EMBER}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_necro_drafting_table",
        "name": "Bàn Thiết Kế Động Cơ Hồn 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Chuột phải đặt bàn thiết kế gỗ gụ chân sắt trải bản vẽ giấy da kèm thước bánh răng đồng và đèn cổ ngỗng hồn ngọc — Hoạt động như Bàn Chế Tạo cơ khí tử linh.",
        "sculpt": _fn_sculpt(
            _sculpt_necro_drafting_table, {1: "mahogany", 2: "brass", 3: "emerald", 4: "parchment", 5: "dark_steel"},
            emissive={3: EMI_SOUL_JADE}, spec_mats={2, 5}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_phylactery_assembly_bench",
        "name": "Bàn Lắp Ráp Hộp Hồn 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.26, 0.94, 0.90],
        "desc": "Chuột phải đặt bàn lắp ráp thép thẫm viền đồng tích hợp màn đo ngoại chất, đôi ống tụ hồn và cần trục — Hoạt động như Bàn Chế Tạo khí tài động cơ hồn.",
        "sculpt": _fn_sculpt(
            _sculpt_phylactery_assembly_bench, {1: "abyssal_slate", 2: "bronze", 3: "soul_teal", 4: "dark_steel"},
            emissive={3: EMI_ECTO_TEAL}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_ectoplasm_boiler_kiln",
        "name": "Lò Hơi Ngoại Chất U Minh 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [0.56, 0.98, 0.30],
        "desc": "Chuột phải đặt lò hơi vòm tròn đồng gỉ gắn đôi ống xả cao rèn từ Lõi Ngoại Chất U Linh của Đại Tử Linh Pháp Vương Malphas — Hoạt động như Lò Nung cao áp.",
        "sculpt": _fn_sculpt(
            _sculpt_ectoplasm_boiler_kiln, {1: "granite_slate", 2: "copper", 3: "lime_core", 4: "verdigris"},
            emissive={3: EMI_NECRO_LIME}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_underworld_bone_altar",
        "name": "Tế Đàn Hồn Cốt Địa Ngục 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.78, 0.46, 1.0],
        "desc": "Chuột phải đặt tế đàn bốn cột đá phủ khăn liệm nâng đôi sừng xương cùng tinh thể tím từ Tinh Thể Hồn Vương Malphas — Hoạt động như Bàn Chế Tạo tử linh cổ.",
        "sculpt": _fn_sculpt(
            _sculpt_underworld_bone_altar, {1: "granite_slate", 2: "reaper_cloak", 3: "void_core", 4: "ivory_bone"},
            emissive={3: EMI_LICH_VIOLET}, spec_mats={1}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_spectral_crypt_brazier",
        "name": "Đài Lửa Hầm Mộ U Linh 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.30, 0.92, 1.0],
        "desc": "Chuột phải đặt vạc lửa bốn chân thép đen viền gai đồng thắp ba ngọn ma hỏa xanh lam rực rỡ xua tan bóng tối hầm mộ.",
        "sculpt": _fn_sculpt(
            _sculpt_spectral_crypt_brazier, {1: "dark_steel", 2: "bronze", 3: "cyan_core", 4: "stone_grey"},
            emissive={3: EMI_SOUL_CYAN}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_soul_relay_pylon",
        "name": "Tháp Tiếp Dẫn Linh Hồn 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Chuột phải đặt tháp hắc diện đồng gỉ quấn ba cuộn cảm đồng đỏ vươn đôi đĩa thu phát ánh hồn ngọc lục bảo dẫn truyền năng lượng toàn căn cứ.",
        "sculpt": _fn_sculpt(
            _sculpt_soul_relay_pylon, {1: "obsidian", 2: "verdigris", 3: "emerald", 4: "copper"},
            emissive={3: EMI_SOUL_JADE}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_ossuary_reliquary_vault",
        "name": "Kho Hộp Cốt Địa Ngục 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [1.0, 0.84, 0.28],
        "desc": "Chuột phải dựng kho hộp cốt hai cánh hắc diện mái nhọn đồng gia cố từ Tro Tủy Pháp Vương của Đại Tử Linh Pháp Vương Malphas khóa chặt bằng ấn vàng u minh.",
        "sculpt": _fn_sculpt(
            _sculpt_ossuary_reliquary_vault, {1: "obsidian", 2: "bronze", 3: "gold_core", 4: "iron"},
            emissive={3: EMI_CRYPT_GOLD}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_necro_condenser_tower",
        "name": "Trụ Ngưng Tụ Động Cơ Hồn 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.98, 0.42, 0.82],
        "desc": "Chuột phải dựng trụ ngưng tụ hình trụ thép đen viền đồng đỏ quấn ba vòng oán linh hồng tím rèn từ Mảnh Cổ Ngữ Địa Ngục Malphas cung cấp điện năng mạnh mẽ.",
        "sculpt": _fn_sculpt(
            _sculpt_necro_condenser_tower, {1: "dark_steel", 2: "copper", 3: "magenta_core", 4: "obsidian"},
            emissive={3: EMI_WRAITH_MAGENTA}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_soulsteel_grave_anvil",
        "name": "Đe Rèn Thép Hồn Cốt 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Chuột phải đặt đe sắt hai sừng mặt đồng đặt trên gốc sồi khắc cổ ngữ hồn ngọc kèm búa rèn nặng — Hoạt động như Bàn Chế Tạo giáp trụ và vũ khí tử linh.",
        "sculpt": _fn_sculpt(
            _sculpt_soulsteel_grave_anvil, {1: "iron", 2: "bronze", 3: "emerald", 4: "oak_wood"},
            emissive={3: EMI_SOUL_JADE}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 2 BOSS MALPHAS SUMMONS & 8 UNCRAFTABLE BOSS MALPHAS RELICS
    #    #55..#56 = Craftable STRICTLY from pre-B11 + B11_SHARED_MATS (0 boss-drop lock!)
    #    #57..#64 = 8 Bespoke Boss Malphas Loot Relics (exact loot IDs, multi-point EMI!)
    # --------------------------------------------------------------------------
    {
        "id": "summon_s22_phylactery_key",
        "name": "Chìa Hộp Hồn Triệu Hồi Malphas",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s22_necro_lich_malphas",
        "held_style": "raised",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Chuột phải giơ cao chiếc Chìa Hộp Hồn hắc diện nạm vàng ôm viên hồn ngọc lục bảo ba răng khóa rực sáng mở phong ấn triệu hồi Đại Tử Linh Pháp Vương Malphas!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_s22_phylactery_key, {1: "obsidian", 2: "gold", 3: "emerald", 4: "verdigris"},
            emissive={3: EMI_SOUL_JADE}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "summon_s22_soul_censer_bell",
        "name": "Chuông Dẫn Hồn Thức Tỉnh Pháp Vương",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s22_necro_lich_malphas",
        "held_style": "raised",
        "glow": [0.78, 0.46, 1.0],
        "desc": "Chuột phải rung vang chiếc Chuông Dẫn Hồn cầm tay cán gỗ sồi thân đồng cổ gỉ lắc quả chuông tử linh tím rực đánh thức Đại Tử Linh Pháp Vương Malphas!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_s22_soul_censer_bell, {1: "brass", 2: "verdigris", 3: "void_core", 4: "oak_wood"},
            emissive={3: EMI_LICH_VIOLET}, spec_mats={1, 2}, yaw=18.0, pitch=12.0, tilt=28.0,
        ),
    },
    {
        "id": "relic_s22_malphas_lich_crown",
        "name": "Vương Miện Tử Linh Pháp Vương Malphas",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.28, 0.96, 0.58],
        "desc": "Chiến lợi phẩm Đại Tử Linh Pháp Vương Malphas — Vương miện hắc diện viền vàng sáu mũi nhọn nạm chùm tinh thể hồn ngọc lục bảo biểu trưng quyền uy chúa tể địa ngục.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_s22_malphas_lich_crown, {1: "obsidian", 2: "gold", 3: "emerald", 4: "ivory_bone"},
            emissive={3: EMI_SOUL_JADE}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s22_soul_engine_phylactery",
        "name": "Hộp Hồn Động Cơ Của Malphas",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.26, 0.94, 0.90],
        "desc": "Thánh tích Đại Tử Linh Pháp Vương Malphas — Lồng hộp hồn lục giác thép đen mạ vàng gắn vòng bánh răng đồng thau giam giữ lõi linh hồn ngoại chất xanh ngọc bất diệt.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_s22_soul_engine_phylactery, {1: "dark_steel", 2: "gold", 3: "soul_teal", 4: "brass"},
            emissive={3: EMI_ECTO_TEAL}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s22_underworld_ferry_lantern",
        "name": "Đèn Lồng Đưa Đò Địa Ngục",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.30, 0.92, 1.0],
        "desc": "Chiến lợi phẩm Đại Tử Linh Pháp Vương Malphas — Đèn lồng lục giác mái tháp đồng gỉ treo trên gậy móc sắt thắp ngọn ma hỏa xanh lam dẫn lối qua sông địa ngục.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_s22_underworld_ferry_lantern, {1: "iron", 2: "verdigris", 3: "cyan_core", 4: "obsidian"},
            emissive={3: EMI_SOUL_CYAN}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s22_necro_grimoire_codex",
        "name": "Cấm Thư Tử Linh Địa Ngục",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.78, 0.46, 1.0],
        "desc": "Thánh tích Đại Tử Linh Pháp Vương Malphas — Cuốn cấm thư dày đóng bìa hắc diện gáy da sẫm bọc góc vàng khóa ấn tử linh tím rực chứa bí thuật động cơ hồn cổ xưa.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_s22_necro_grimoire_codex, {1: "obsidian", 2: "gold", 3: "void_core", 4: "leather_dark", 5: "parchment"},
            emissive={3: EMI_LICH_VIOLET}, spec_mats={1, 2}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s22_bone_hourglass_seal",
        "name": "Đồng Hồ Cát Hồn Cốt Malphas",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.84, 0.28],
        "desc": "Chiến lợi phẩm Đại Tử Linh Pháp Vương Malphas — Đồng hồ cát bốn trụ xương trắng đặt giữa hai đĩa đồng cổ chứa dòng cát linh hồn ánh vàng rực chảy ngược thời gian.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_s22_bone_hourglass_seal, {1: "bronze", 2: "glass_ice", 3: "gold_core", 4: "ivory_bone"},
            emissive={3: EMI_CRYPT_GOLD}, spec_mats={1, 2}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s22_wraith_chain_medallion",
        "name": "Huy Hiệu Xích Oán Linh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.42, 0.82],
        "desc": "Thánh tích Đại Tử Linh Pháp Vương Malphas — Mặt dây chuyền hắc diện viền tám gai bạc treo dây xích chữ V nạm ngôi sao oán linh hồng tím tỏa hào quang mê hoặc.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_s22_wraith_chain_medallion, {1: "obsidian", 2: "silver", 3: "magenta_core", 4: "dark_steel"},
            emissive={3: EMI_WRAITH_MAGENTA}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s22_spectral_skull_chalice",
        "name": "Chén Thánh Sọ Hồn U Minh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 0.98, 0.30],
        "desc": "Chiến lợi phẩm Đại Tử Linh Pháp Vương Malphas — Chiếc chén thánh chân vàng thân khắc xương trắng nâng bát thép đen tràn đầy ngọn linh dịch ngoại chất xanh dạ quang.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_s22_spectral_skull_chalice, {1: "dark_steel", 2: "gold", 3: "lime_core", 4: "ivory_bone"},
            emissive={3: EMI_NECRO_LIME}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s22_graveyard_bell_totem",
        "name": "Tháp Chuông Cổng Nghĩa Địa Cổ",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.58, 0.20],
        "desc": "Thánh tích Đại Tử Linh Pháp Vương Malphas — Cổng vòm tháp chuông hai trụ đá hoa cương mái nhọn đồng treo đại hồng chung rực lửa địa ngục cùng đôi đài lửa hai bên.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_s22_graveyard_bell_totem, {1: "granite_slate", 2: "bronze", 3: "flame_core", 4: "obsidian"},
            emissive={3: EMI_HELLFIRE_EMBER}, yaw=18.0, pitch=12.0,
        ),
    },
]


# ==============================================================================
# 52 UNIQUE ACYCLIC CRAFTING RECIPES
# - All 8 B11_SHARED_MATS craft strictly from 3 purely base-reachable non-boss-locked pre-B11 items!
# - Both Boss Malphas Summons craft strictly from pre-B11 + B11_SHARED_MATS (0 boss-drop lock!)
# - All 28 mat_* items (incl. 4 raw Malphas drops) are consumed in >=1 recipe (mat_dead_ends == 0)!
# - All 52 (station, frozenset(ing.keys())) signatures are 100% unique & 0 collision vs gamedata_compiled.json!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 11 Materials (01..08) ---
    # Strictly rooted in 3 purely base-reachable non-boss-locked pre-Batch-11 gamedata_compiled.json items!
    {
        "result": "mat_soulsteel_bone_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_iron": 2, "item_lens": 2, "mat_blood_iron_ingot": 1},
    },
    {
        "result": "mat_phylactery_jade_glass",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_prism_lens": 1, "item_crystal_aether": 2, "mat_bloodmoon_lens_prism": 1},
    },
    {
        "result": "mat_ectoplasm_turbine_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_turbine_blade": 1, "mat_copper_coil": 2, "item_lens": 2},
    },
    {
        "result": "mat_grave_chain_rivets",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_gothic_rivet_cassette": 1, "item_bar_iron": 2, "item_stone": 4},
    },
    {
        "result": "mat_necro_capacitor_urn",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_vampire_ruby_capacitor": 1, "item_stone": 4, "item_lens": 2},
    },
    {
        "result": "mat_wraith_shroud_cloth",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_storm_cloud_silk": 2, "item_lens": 2, "item_gel": 3},
    },
    {
        "result": "mat_underworld_obsidian_slab",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_gargoyle_basalt_plate": 1, "item_stone": 5, "item_ore_crimson": 2},
    },
    {
        "result": "mat_soul_lantern_optic",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_abyssal_porthole": 1, "item_crystal_aether": 2, "item_bar_copper": 2},
    },

    # --- Tier 2a: 10 Primary Crafted Advanced Necro-Engine Materials (09..18) ---
    {
        "result": "mat_soul_gear_ratchet",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_soulsteel_bone_ingot": 1, "mat_ectoplasm_turbine_coil": 1, "mat_brass_gear": 1},
    },
    {
        "result": "mat_ectoplasm_condenser_pipe",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_ectoplasm_turbine_coil": 1, "mat_phylactery_jade_glass": 1, "mat_copper_piping": 1},
    },
    {
        "result": "mat_bone_piston_rod",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_soulsteel_bone_ingot": 1, "mat_grave_chain_rivets": 1, "mat_steam_piston": 1},
    },
    {
        "result": "mat_phylactery_relay_valve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_phylactery_jade_glass": 1, "mat_soul_lantern_optic": 1, "mat_steam_valve": 1},
    },
    {
        "result": "mat_necro_diode_tube",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_phylactery_jade_glass": 1, "mat_necro_capacitor_urn": 1, "mat_vacuum_diode": 1},
    },
    {
        "result": "mat_wraith_bellows_duct",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_wraith_shroud_cloth": 2, "mat_grave_chain_rivets": 1, "item_wood": 3},
    },
    {
        "result": "mat_ossuary_circuit_tablet",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_underworld_obsidian_slab": 1, "mat_necro_capacitor_urn": 1, "mat_solder_bar": 1},
    },
    {
        "result": "mat_grave_pendulum_weight",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_soul_lantern_optic": 1, "mat_grave_chain_rivets": 1, "mat_clockwork_spring": 1},
    },
    {
        "result": "mat_spirit_filter_cartridge",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_wraith_shroud_cloth": 1, "mat_phylactery_jade_glass": 1, "mat_faraday_mesh": 1},
    },
    {
        "result": "mat_soul_distiller_alembic",
        "count": 3,
        "station": "station_workbench",
        "ing": {"mat_phylactery_jade_glass": 1, "mat_ectoplasm_turbine_coil": 1, "item_gel": 3},
    },

    # --- Tier 2b: 6 Secondary Crafted Advanced Materials & Blueprints (19..24) ---
    {
        "result": "mat_hellfire_carburetor_core",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_wraith_bellows_duct": 1, "mat_underworld_obsidian_slab": 1, "mat_steam_core": 1},
    },
    {
        "result": "mat_crypt_dynamo_rotor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_soul_gear_ratchet": 1, "mat_necro_diode_tube": 1, "mat_dynamo_magnet": 1},
    },
    {
        "result": "mat_underworld_chain_pulley",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_bone_piston_rod": 1, "mat_grave_pendulum_weight": 1, "mat_flywheel_disc": 1},
    },
    {
        "result": "mat_blueprint_soul_crematorium",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_ectoplasm_condenser_pipe": 1, "mat_phylactery_relay_valve": 1, "mat_underworld_obsidian_slab": 2},
    },
    {
        "result": "mat_blueprint_necro_engine",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_soul_gear_ratchet": 1, "mat_bone_piston_rod": 1, "mat_wraith_shroud_cloth": 2},
    },
    {
        "result": "mat_blueprint_ossuary_sanctum",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_ossuary_circuit_tablet": 1, "mat_crypt_dynamo_rotor": 1, "mat_soul_lantern_optic": 2},
    },

    # --- Tier 3: 16 Consumables, Necro-Stimpacks & Underworld Elixirs (25..40) ---
    {
        "result": "cons_soul_marrow_vital_flask",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_soul_distiller_alembic": 1, "mat_soulsteel_bone_ingot": 1, "item_gel": 3},
    },
    {
        "result": "cons_necro_vital_injector",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_soul_marrow_vital_flask": 1, "mat_soul_gear_ratchet": 1, "mat_grave_chain_rivets": 1},
    },
    {
        "result": "cons_ectoplasm_mana_phial",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_soul_distiller_alembic": 1, "mat_necro_capacitor_urn": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_phylactery_mana_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_ectoplasm_mana_phial": 1, "mat_underworld_chain_pulley": 1, "mat_phylactery_jade_glass": 1},
    },
    {
        "result": "cons_dual_soul_twinflask",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_soul_marrow_vital_flask": 1, "mat_underworld_chain_pulley": 1, "mat_necro_capacitor_urn": 1},
    },
    {
        "result": "cons_dual_phylactery_rack",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_soul_distiller_alembic": 2, "mat_wraith_shroud_cloth": 1, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_necro_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_necro_diode_tube": 1, "mat_ossuary_circuit_tablet": 1, "mat_ectoplasm_turbine_coil": 1},
    },
    {
        "result": "cons_elixir_malphas_hellfire",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_malphas_soul_crystal": 2, "mat_underworld_obsidian_slab": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_ossuary_bastion",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_spirit_filter_cartridge": 1, "mat_soulsteel_bone_ingot": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_lich_starlight_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_lich_marrow_ash": 2, "mat_ectoplasm_condenser_pipe": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_wraith_hyper_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_spectral_ectoplasm_core": 2, "mat_grave_pendulum_weight": 1, "mat_ectoplasm_turbine_coil": 1},
    },
    {
        "result": "cons_elixir_ectoplasm_flow",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_underworld_rune_shard": 2, "mat_soul_distiller_alembic": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_banshee_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_spirit_filter_cartridge": 1, "mat_soul_lantern_optic": 1, "item_lens": 2},
    },
    {
        "result": "cons_elixir_reaper_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_grave_pendulum_weight": 1, "mat_soulsteel_bone_ingot": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_crypt_frost_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_wraith_bellows_duct": 1, "mat_wraith_shroud_cloth": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_underworld_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_hellfire_carburetor_core": 1, "mat_phylactery_relay_valve": 1, "item_ore_crimson": 2},
    },

    # --- Tier 4: 10 Placeable Necro-Engine & Underworld Structures (41..50) ---
    {
        "result": "struct_soul_crematorium_forge",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_ectoplasm_condenser_pipe": 1, "mat_wraith_bellows_duct": 1, "mat_blueprint_soul_crematorium": 1},
    },
    {
        "result": "struct_necro_drafting_table",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_underworld_chain_pulley": 1, "mat_wraith_shroud_cloth": 2, "mat_blueprint_necro_engine": 1},
    },
    {
        "result": "struct_phylactery_assembly_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_necro_diode_tube": 2, "mat_ossuary_circuit_tablet": 1, "mat_blueprint_necro_engine": 1},
    },
    {
        "result": "struct_ectoplasm_boiler_kiln",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_spectral_ectoplasm_core": 2, "mat_phylactery_relay_valve": 1, "mat_blueprint_soul_crematorium": 1},
    },
    {
        "result": "struct_underworld_bone_altar",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_malphas_soul_crystal": 2, "mat_underworld_obsidian_slab": 2, "mat_blueprint_ossuary_sanctum": 1},
    },
    {
        "result": "struct_spectral_crypt_brazier",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_hellfire_carburetor_core": 1, "mat_soul_lantern_optic": 1, "mat_blueprint_ossuary_sanctum": 1},
    },
    {
        "result": "struct_soul_relay_pylon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_crypt_dynamo_rotor": 1, "mat_necro_capacitor_urn": 1, "mat_blueprint_ossuary_sanctum": 1},
    },
    {
        "result": "struct_ossuary_reliquary_vault",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_lich_marrow_ash": 2, "mat_spirit_filter_cartridge": 2, "mat_underworld_obsidian_slab": 2},
    },
    {
        "result": "struct_necro_condenser_tower",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_underworld_rune_shard": 2, "mat_crypt_dynamo_rotor": 2},
    },
    {
        "result": "struct_soulsteel_grave_anvil",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_soulsteel_bone_ingot": 2, "mat_bone_piston_rod": 1, "mat_blueprint_necro_engine": 1},
    },

    # --- Tier 5: 2 Boss Malphas Summon Items (51..52, strictly pre-B11 + B11_SHARED_MATS, ZERO boss-drop lock!) ---
    {
        "result": "summon_s22_phylactery_key",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_soulsteel_bone_ingot": 2,
            "mat_phylactery_jade_glass": 2,
            "mat_grave_chain_rivets": 1,
            "mat_soul_lantern_optic": 1,
        },
    },
    {
        "result": "summon_s22_soul_censer_bell",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_ectoplasm_turbine_coil": 2,
            "mat_necro_capacitor_urn": 2,
            "mat_wraith_shroud_cloth": 1,
            "mat_underworld_obsidian_slab": 2,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 11 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
