"""Batch 07 Part C: Kỹ Sư Kim Tự Tháp Thái Dương & Ảo Ảnh Cát Vàng —
Materials, Desert Solar-Tech Components, Consumables, Structures & S20 Amun-Ra Boss Relics.

EXACTLY 64 unique bespoke Pixel-PBR 2D3D items + 52 unique acyclic crafting recipes:
  - 28 Solar Pyramid / Golden Mirage Materials, Components & Blueprints:
      * 8 required shared Batch 07 materials (B07_SHARED_MATS — craftable strictly from pre-Batch-07 gamedata!)
      * 4 raw Boss-Drop materials from S20 Cự Tháp Thái Dương Amun-Ra (wired into optional non-blocking recipes)
      * 16 crafted advanced Desert Solar-Tech materials (incl. 3 distinct blueprints, 0 dead-ends!)
  - 16 Consumables, Solar Stimpacks & Oasis/Mirage Elixirs (ALL 16 craftable):
      * 2 HP flasks/injectors, 2 MP decanters/ampoules, 2 Dual HP+MP vessels (BOTH crimson + cyan emissive!)
      * 10 Combat Stimpacks & Elixirs with 100% player_2d3d.gd runtime buff parity (buff_duration 255..310s)
  - 10 Placeable Solar Pyramid & Mirage Crafting/Tech Structures (ALL 10 craftable, valid struct_ids)
  - 10 Boss S20 Summons & Amun-Ra Relics:
      * 2 Boss S20 Summons (crafted strictly from pre-Batch-07 + B07_SHARED_MATS, ZERO boss-drop lock!)
      * 8 Uncraftable Bespoke Boss S20 Amun-Ra Relics (exact loot IDs!)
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
    RELIEF_NONE,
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
EMI_SOLAR_GOLD = ((255, 250, 186), (252, 196, 44))
EMI_SUN_AMBER = ((255, 232, 136), (248, 134, 28))
EMI_MIRAGE_TURQUOISE = ((184, 254, 252), (42, 224, 238))
EMI_OASIS_EMERALD = ((196, 255, 206), (52, 234, 138))
EMI_LAPIS_SAPPHIRE = ((176, 224, 255), (62, 146, 252))
EMI_CARNELIAN_CRIMSON = ((255, 152, 166), (238, 46, 74))
EMI_MIRAGE_VIOLET = ((232, 186, 255), (164, 82, 250))
EMI_SCARAB_MAGENTA = ((255, 180, 234), (238, 66, 190))


# ==============================================================================
# A. 28 BESPOKE 3D PIXEL-PBR MATERIAL SCULPTORS (SOLAR PYRAMID & GOLDEN MIRAGE)
#    Zero circular porthole discs, zero floating concentric gimbal orbs!
# ==============================================================================

def _sculpt_solar_brass_ingot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #1: Boldly angled trapezoidal beveled solar-brass ingot stamped with sun-ray core."""
    rm = rot_y(18.0) @ rot_x(8.0)
    sc.add_beveled_ingot((0.0, 9.6, 0.0), 21.0, 12.2, 8.8, 2.0, M1, M2, part_id=1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Twin forged bronze-gold end-clamps gripping the ingot shoulders
    for sx in (-6.8, 6.8):
        p = rm @ (sx, 0.4, 0.0)
        sc.add_beveled_box((float(p[0]), 9.8 + float(p[1]), float(p[2])), (2.8, 9.4, 11.4), 0.55, M4, 2, rot_mat=rm)
    # Raised golden sun-burst seal boss & blazing solar-gold core inset on top face!
    top_c = rm @ (0.0, 5.1, 0.0)
    sc.add_beveled_box((float(top_c[0]), 9.6 + float(top_c[1]), float(top_c[2])), (8.0, 1.8, 6.2), 0.45, M2, 3, rot_mat=rm)
    sc.add_faceted_gem((float(top_c[0]), 10.4 + float(top_c[1]), float(top_c[2])), (3.6, 2.2, 2.8), M3, 4, rot_mat=rm, n_sides=6)


def _sculpt_sandstone_runestone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #2: Tapered carved desert sandstone stele slab with bronze brackets & glowing turquoise ankh runes."""
    rm = rot_y(-14.0)
    # Tapered trapezoidal sandstone stele slab (top_scale < 1.0 -> unmistakable temple masonry!)
    sc.add_beveled_box((0.0, 12.4, 0.0), (16.2, 19.6, 5.2), 1.15, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT, top_scale=0.76)
    # Heavy terracotta-bronze base plinth & corner anchor brackets
    sc.add_beveled_box((0.0, 3.4, 0.0), (18.4, 3.2, 6.8), 0.65, M4, 2, rot_mat=rm)
    for sx in (-6.6, 6.6):
        sc.add_beveled_box((sx, 18.8, 0.2), (3.0, 3.0, 5.8), 0.45, M2, 3, rot_mat=rm)
    # Glowing turquoise Egyptian Ankh & chevron hieroglyph grooves carved boldly on front face!
    sc.add_ring_torus((0.0, 16.4, 2.8), 2.5, 0.78, M3, 4, rot_mat=rm, n_seg=14, n_sides=6)
    sc.sculpt_capsule((-3.8, 12.6, 2.8), (3.8, 12.6, 2.8), 0.85, 0.85, M3, 5)
    sc.sculpt_capsule((0.0, 6.6, 2.8), (0.0, 13.8, 2.8), 0.92, 0.92, M3, 6)
    for sy in (8.2, 10.4):
        sc.sculpt_capsule((-4.4, sy, 2.7), (-2.2, sy, 2.7), 0.65, 0.65, M3, 7)
        sc.sculpt_capsule((2.2, sy, 2.7), (4.4, sy, 2.7), 0.65, 0.65, M3, 8)


def _sculpt_helios_mirror_prism(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #3: Stepped triangular Fresnel optical prism mounted in an angled brass heliostat frame."""
    rm = rot_y(36.0) @ rot_x(-14.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.2 + float(v[1]), float(v[2]))

    # Wide forked brass heliostat base & upright twin pivot yokes
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.4, 3.0, 9.6), 0.7, M4, 1)
    for sx in (-7.2, 7.2):
        sc.sculpt_capsule((sx, 4.2, 0.0), (sx, 14.4, 0.0), 1.45, 1.35, M1, 2, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 1.16, 14.2, 0.0), (1.7, 2.2, 2.2), M2, 3)
    # Bold triangular brass prism-housing cradle & 3 stepped triangular Fresnel solar crystal tiers!
    sc.add_beveled_box(_xf((0.0, 0.6, -2.6)), (12.8, 13.0, 4.2), 1.0, M1, 4, rot_mat=rm, top_scale=0.35, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(_xf((0.0, 0.8, 0.4)), (10.4, 10.6, 3.2), 0.85, M2, 5, rot_mat=rm, top_scale=0.36)
    sc.add_beveled_box(_xf((0.0, 1.0, 3.0)), (7.8, 8.2, 3.2), 0.75, M3, 6, rot_mat=rm, top_scale=0.36)
    sc.add_crystal_prism(_xf((0.0, 1.2, 4.0)), tuple(float(x) for x in (rm @ (0.0, 0.15, 1.0))), 6.8, 2.6, M3, 7, n_sides=3, tip_frac=0.48)


def _sculpt_scarab_clockwork_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #4: Mechanical lapis-and-gold scarab beetle with split open wing-cases exposing turquoise core."""
    # Articulated royal lapis headplate + serrated golden clypeus horn & mandibles at top (+Y)
    sc.sculpt_ellipsoid((0.0, 20.6, 0.4), (4.4, 3.4, 3.4), M1, 1, relief=RELIEF_CHITIN)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 2.2, 22.8, 0.8), (sx * 0.25, 0.94, 0.15), 4.2, 1.15, M2, 2, n_sides=4)
    # Sculpted golden thoracic pronotum shield collar
    sc.add_beveled_box((0.0, 16.8, 0.2), (11.2, 4.8, 5.4), 1.2, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    # Exposed glowing turquoise clockwork crystal abdomen + bronze central gear spine!
    sc.sculpt_ellipsoid((0.0, 9.8, 0.4), (5.2, 6.8, 4.4), M3, 4, relief=RELIEF_GEL_CAUSTIC)
    sc.add_beveled_box((0.0, 10.6, 3.8), (2.2, 8.8, 2.0), 0.45, M4, 5)
    # Split hinged lapis-and-gold armored scarab elytra wing-covers swung outward ~26 deg!
    for sx in (-1.0, 1.0):
        rm_w = rot_z(sx * -26.0) @ rot_y(sx * 18.0)
        sc.sculpt_ellipsoid((sx * 6.4, 9.8, 0.6), (3.4, 7.2, 3.6), M1, 6, local_rot=rm_w, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_capsule((sx * 5.2, 15.2, 2.0), (sx * 7.8, 4.4, 1.6), 1.0, 0.85, M2, 7)
    # 6 articulated bronze mechanical beetle legs gripping outward
    for li, ly in enumerate((15.8, 11.4, 6.8)):
        for sx in (-1.0, 1.0):
            leg = [(sx * 5.4, ly, -0.4), (sx * 10.2, ly + (1.6 if li == 0 else -1.4), 0.2), (sx * 11.4, ly + (3.2 if li == 0 else -3.6), 0.6)]
            sc.add_spline_tube(leg, [1.15, 1.05, 0.7], [1.0, 0.9, 0.6], M4, 8 + li, n_rings=8, n_sides=6)


def _sculpt_amber_sun_capacitor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #5: Stepped brass-and-lapis solar capacitor bank with 3 horizontal ribbed amber plasma tubes."""
    # Heavy trapezoidal bronze-lapis bottom base + top crown busbar block
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.4, 3.4, 8.8), 0.75, M2, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 20.2, 0.0), (16.4, 3.0, 8.0), 0.7, M1, 2)
    # Twin vertical flanking brass busbar side stanchions
    for sx in (-7.6, 7.6):
        sc.add_beveled_box((sx, 12.0, 0.0), (3.2, 14.4, 7.2), 0.6, M1, 3, relief=RELIEF_FLUTED_ARMOR)
        # Protruding copper positive/negative terminal posts rising atop the capacitor bank!
        sc.sculpt_capsule((sx * 0.66, 21.4, 0.0), (sx * 0.66, 25.0, 0.0), 1.75, 1.45, M4, 4, flat_caps=True)
        sc.add_ring_torus((sx * 0.66, 23.4, 0.0), 2.1, 0.65, M1, 5, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    # 3 stacked horizontal glowing incandescent sun-amber glass capacitor tubes bridged across the frame!
    for ti, ty in enumerate((7.6, 12.0, 16.4)):
        sc.sculpt_capsule((-6.4, ty, 0.0), (6.4, ty, 0.0), 2.05, 2.05, M3, 6 + ti, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        for rx in (-3.2, 3.2):
            sc.add_ring_torus((rx, ty, 0.0), 2.35, 0.55, M4, 9, rot_mat=rot_y(90.0), n_seg=12, n_sides=6)


def _sculpt_obelisk_circuit_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #6: Tapered obelisk-headed lapis circuit board framed in gold rails with turquoise traces."""
    rm = rot_y(-16.0) @ rot_x(6.0)
    # Tapered rectangular lapis PCB body crowned by a pointed golden pyramidion top tab!
    sc.add_beveled_box((0.0, 10.6, 0.0), (16.6, 15.8, 3.4), 0.75, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 20.6, 0.0), (14.4, 5.2, 3.2), 0.55, M2, 2, rot_mat=rm, top_scale=0.18)
    # Gold side connector edge-pin rails
    for sx in (-8.4, 8.4):
        sc.add_beveled_box((sx, 10.6, 0.0), (1.8, 13.6, 4.0), 0.4, M2, 3, rot_mat=rm)
    # Central dark-obsidian scarab processor chip + crisp turquoise geometric circuit bus traces!
    sc.add_beveled_box((0.0, 11.2, 1.9), (6.6, 6.2, 2.0), 0.45, M4, 4, rot_mat=rm)
    sc.add_faceted_gem((0.0, 11.2, 3.1), (2.5, 2.8, 1.4), M3, 5, rot_mat=rm, n_sides=6)
    for tx in (-5.4, 5.4):
        sc.sculpt_capsule((tx, 4.6, 1.8), (tx, 16.6, 1.8), 0.75, 0.75, M3, 6)
    for ty in (6.4, 15.6):
        sc.sculpt_capsule((-5.6, ty, 1.8), (5.6, ty, 1.8), 0.72, 0.72, M3, 7)
    sc.add_faceted_gem((0.0, 20.2, 1.6), (2.0, 2.0, 1.2), M3, 8, rot_mat=rm, n_sides=4)


def _sculpt_pharaoh_gold_foil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #7: Broad hammered royal gold-leaf foil sheet unrolling from lapis embossing cylinder with sun seal."""
    rm = rot_y(-14.0) @ rot_x(10.0)
    # Horizontal royal lapis-and-terracotta embossing roller drum across the top
    sc.sculpt_capsule((-9.6, 19.6, -1.0), (9.6, 19.6, -1.0), 3.1, 3.1, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-9.8, 9.8):
        sc.sculpt_ellipsoid((sx, 19.6, -1.0), (2.1, 3.7, 3.7), M4, 2)
    # Broad waving 3-panel hammered royal solar-gold foil sheet cascading wide & proud downward!
    sc.add_beveled_box((0.0, 15.2, 0.2), (16.2, 6.2, 2.2), 0.5, M1, 3, rot_mat=rm @ rot_x(-14.0), relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.2, 10.2, 1.4), (16.8, 6.4, 2.2), 0.5, M1, 4, rot_mat=rm @ rot_x(16.0), relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.4, 5.2, 0.4), (17.2, 5.4, 2.0), 0.45, M1, 5, rot_mat=rm @ rot_x(-12.0), relief=RELIEF_BROCADE)
    # Rolled curling bottom gold foil lip & prominent glowing royal solar cartouche seal dead-center!
    sc.sculpt_capsule((-8.2, 3.4, 1.4), (8.6, 3.4, 1.4), 1.45, 1.45, M1, 6, flat_caps=True)
    sc.add_beveled_box((0.2, 10.8, 3.0), (7.6, 5.8, 1.8), 0.5, M2, 7, rot_mat=rm)
    sc.add_faceted_gem((0.2, 10.8, 4.1), (3.8, 3.2, 1.8), M3, 8, rot_mat=rm, n_sides=6)


def _sculpt_mirage_quartz_lens(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #8: Boldly 3/4 side-angled hexagonal brass surveyor refractor barrel with protruding violet quartz prism."""
    rm = rot_y(66.0) @ rot_x(-14.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    def _dir(dv: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ dv
        return (float(v[0]), float(v[1]), float(v[2]))

    # Elongated hexagonal lapis-brass optical surveyor barrel pointing boldly to +X/+Z!
    sc.add_beveled_box(_xf((0.0, 0.0, -5.8)), (8.0, 8.0, 11.4), 1.35, M4, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(_xf((0.0, 0.0, -12.0)), (5.8, 5.8, 2.8), 0.75, M2, 2, rot_mat=rm)
    # Stepped brass optical collars + top sighting carry rail + lower tripod mounting lug
    sc.add_ring_torus(_xf((0.0, 0.0, -0.4)), 5.3, 1.35, M1, 3, rot_mat=rm, n_seg=6, n_sides=8)
    sc.add_ring_torus(_xf((0.0, 0.0, -6.6)), 4.9, 1.15, M1, 4, rot_mat=rm, n_seg=6, n_sides=6)
    sc.sculpt_capsule(_xf((0.0, 5.8, -9.8)), _xf((0.0, 5.8, -1.2)), 1.05, 1.05, M2, 5)
    sc.sculpt_capsule(_xf((0.0, 4.0, -8.8)), _xf((0.0, 5.8, -8.8)), 0.9, 0.9, M1, 6)
    sc.sculpt_capsule(_xf((0.0, 4.0, -2.0)), _xf((0.0, 5.8, -2.0)), 0.9, 0.9, M1, 7)
    sc.add_beveled_box(_xf((0.0, -5.6, -4.4)), (4.4, 4.0, 5.2), 0.6, M1, 8, rot_mat=rm)
    # Protruding stepped violet-amethyst mirage quartz crystal refractor spire jutting boldly forward-right!
    sc.add_ring_torus(_xf((0.0, 0.0, 1.8)), 4.4, 1.1, M3, 9, rot_mat=rm, n_seg=6, n_sides=6)
    sc.add_crystal_prism(_xf((0.0, 0.0, 1.4)), _dir((0.0, 0.0, 1.0)), 10.6, 3.2, M3, 10, n_sides=6, tip_frac=0.46)


def _sculpt_amunra_sunstone_shard(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S20 Drop #1: Fractured terracotta-sandstone base erupting with blazing orange-gold sunstone spires."""
    # Fractured desert sandstone & dark obsidian bedrock base
    sc.add_beveled_box((0.0, 5.4, 0.0), (16.4, 6.2, 12.2), 1.35, M1, 1, relief=RELIEF_VORONOI_BASALT, top_scale=0.84)
    sc.sculpt_ellipsoid((-4.4, 7.0, 2.4), (4.6, 3.6, 4.2), M4, 2, relief=RELIEF_VORONOI_BASALT)
    # Dramatic twin-peaked blazing volcanic sun-amber crystal spires + flanking golden shards!
    sc.add_crystal_prism((-1.2, 6.8, 0.0), (-0.14, 0.98, 0.06), 17.6, 3.8, M3, 3, n_sides=6, tip_frac=0.38)
    sc.add_crystal_prism((3.6, 6.8, -0.6), (0.34, 0.93, -0.10), 14.4, 3.1, M3, 4, n_sides=6, tip_frac=0.40)
    sc.add_crystal_prism((-6.0, 6.6, 1.2), (-0.52, 0.84, 0.16), 11.4, 2.5, M2, 5, n_sides=5, tip_frac=0.38)
    sc.add_crystal_prism((6.6, 6.4, 1.4), (0.58, 0.80, 0.18), 9.6, 2.2, M2, 6, n_sides=5, tip_frac=0.40)
    # Glowing magma-gold fissure veins lacing the sandstone base
    sc.add_faceted_gem((0.2, 6.2, 5.6), (3.4, 2.2, 1.6), M3, 7, n_sides=6)


def _sculpt_pharaoh_scarab_shell(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S20 Drop #2: Curved segmented emerald-jade & solar-gold giant scarab carapace armor plate."""
    rm = rot_y(-12.0)
    # Broad curved royal emerald-jade chitin carapace shield plate
    sc.add_beveled_box((0.0, 12.6, 0.0), (15.4, 18.2, 5.0), 1.6, M1, 1, rot_mat=rm, relief=RELIEF_CHITIN, top_scale=0.82)
    # Raised golden dorsal keel rib + 3 transverse gilded armor segment chevrons!
    sc.sculpt_capsule((0.0, 4.2, 2.4), (0.0, 21.0, 2.2), 1.85, 1.55, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    for sy in (7.8, 12.8, 17.4):
        arch = [(-7.4, sy - 1.2, 1.2), (0.0, sy + 1.0, 3.0), (7.4, sy - 1.2, 1.2)]
        sc.add_spline_tube(arch, [1.25, 1.45, 1.25], [1.05, 1.2, 1.05], M2, 3, n_rings=12, n_sides=6)
    # 4 proud glowing turquoise jeweled pharaoh rivets framing the carapace + dark lapis lower border
    sc.add_beveled_box((0.0, 3.8, 0.4), (15.8, 2.8, 5.4), 0.65, M4, 4, rot_mat=rm)
    for sx in (-4.4, 4.4):
        for sy in (9.6, 15.6):
            sc.add_faceted_gem((sx, sy, 3.0), (2.0, 2.3, 1.5), M3, 5, n_sides=6)


def _sculpt_mirage_sand_glass(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S20 Drop #3: Lightning-fused desert fulgurite amethyst sand-glass branches erupting from golden dune."""
    # Sculpted wind-rippled golden sandstone dune mound at base
    sc.sculpt_ellipsoid((0.0, 5.2, 0.0), (9.4, 4.4, 7.6), M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 3.2, 0.0), (17.2, 2.6, 11.4), 0.75, M2, 2)
    # Forked jagged lightning-vitrified amethyst mirage-glass branches twisting skyward!
    main_b = [(0.0, 6.2, 0.0), (-2.4, 12.0, 0.8), (1.8, 18.0, 0.4), (-1.0, 24.0, 0.0)]
    left_b = [(-2.0, 11.4, 0.6), (-7.2, 16.4, 1.0), (-8.8, 21.6, 0.6)]
    right_b = [(1.4, 14.6, 0.4), (6.8, 18.8, -0.4), (8.6, 23.0, -0.6)]
    sc.add_spline_tube(main_b, [3.2, 2.7, 2.2, 1.2], [2.8, 2.3, 1.8, 1.0], M3, 3, n_rings=16, n_sides=6)
    sc.add_spline_tube(left_b, [2.3, 1.75, 0.9], [2.0, 1.5, 0.75], M4, 4, n_rings=12, n_sides=6)
    sc.add_spline_tube(right_b, [2.2, 1.7, 0.9], [1.9, 1.45, 0.75], M3, 5, n_rings=12, n_sides=6)
    # Gleaming golden fulgurite collar rings & faceted violet crystal buds at branch tips
    for px, py, pz in ((-1.0, 24.4, 0.0), (-8.8, 22.0, 0.6), (8.6, 23.4, -0.6)):
        sc.add_faceted_gem((px, py, pz), (2.2, 2.6, 2.0), M3, 6, n_sides=6)
    sc.add_ring_torus((0.0, 7.6, 0.0), 4.6, 1.0, M2, 7, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)


def _sculpt_obelisk_solar_filament(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S20 Drop #4: Braided incandescent golden solar plasma filament wound on dark-obsidian obelisk spool."""
    # Tapered hexagonal dark-obsidian spool flanges with crimson-ruby locking caps at top & bottom!
    sc.add_beveled_box((0.0, 4.4, 0.0), (14.4, 3.0, 11.4), 0.8, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 20.6, 0.0), (12.8, 3.0, 10.4), 0.8, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 23.6, 0.0), (8.2, 3.2, 7.2), 0.6, M4, 3, top_scale=0.35)
    # Central dark-basalt spindle shaft
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 19.6, 0.0), 3.6, 3.6, M1, 4, flat_caps=True)
    # Twin opposing blazing incandescent golden plasma filament coils spiraling tightly up the spool!
    for phase, pid in ((0.0, 5), (math.pi, 6)):
        pts = []
        ra, rb = [], []
        for k in range(22):
            t = k / 21.0
            ang = phase + t * math.tau * 2.25
            pts.append((math.cos(ang) * 5.8, 6.4 + t * 12.6, math.sin(ang) * 5.8))
            ra.append(1.45)
            rb.append(1.25)
        sc.add_spline_tube(pts, ra, rb, M3, pid, n_rings=24, n_sides=6)
    # Twin side brass guide tensioner arms flanking the spool
    for sx in (-7.6, 7.6):
        sc.sculpt_capsule((sx, 5.6, 0.0), (sx, 19.4, 0.0), 1.15, 1.15, M2, 7)


def _sculpt_heliostat_shutter_hatch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #13: Square bronze-sandstone solar collector hatch with twin louvered gold shutters swung WIDE OPEN outward!"""
    # Heavy chamfered bronze-and-sandstone square solar aperture wall frame
    sc.add_beveled_box((0.0, 12.4, -2.6), (14.4, 16.8, 3.4), 0.85, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 12.4, -0.8), (11.6, 13.6, 2.2), 0.5, M4, 2)
    # Blazing sun-amber optical collector matrix glowing vividly in the exposed open central window!
    sc.add_beveled_box((0.0, 12.4, 0.2), (9.4, 11.4, 2.4), 0.65, M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((0.0, 12.4, 1.8), (3.4, 4.2, 1.5), M3, 4, n_sides=6)
    # Twin vertical hinged gold-brass reflector shutter wings swung WIDE OPEN OUTWARD (+/-50 deg) to left & right!
    for sx in (-1.0, 1.0):
        hx = sx * 6.8
        sc.sculpt_capsule((hx, 4.6, -0.6), (hx, 20.2, -0.6), 1.3, 1.3, M2, 5, flat_caps=True)
        rm_d = rot_y(sx * -48.0)
        dv = rm_d @ (sx * 3.6, 0.0, 1.2)
        dc = (hx + float(dv[0]), 12.4 + float(dv[1]), -0.4 + float(dv[2]))
        sc.add_beveled_box(dc, (6.4, 14.8, 1.9), 0.45, M2, 6, rot_mat=rm_d, relief=RELIEF_NEMES_STRIPES)


def _sculpt_desert_flywheel_rotor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #14: Heavy U-bracket terracotta-brass bearing stand holding horizontal axle & spoked flywheel rotor."""
    # Heavy rectangular terracotta-sandstone mounting baseplate with corner bolts
    sc.add_beveled_box((0.0, 3.8, 0.0), (19.2, 3.6, 11.4), 0.75, M4, 1, relief=RELIEF_VORONOI_BASALT)
    for bx in (-7.4, 7.4):
        for bz in (-3.6, 3.6):
            sc.sculpt_ellipsoid((bx, 5.8, bz), (1.3, 1.0, 1.3), M2, 2)
    # Twin heavy U-bracket bearing pillars rising on left & right flanks
    for sx in (-7.6, 7.6):
        sc.add_beveled_box((sx, 10.6, 0.0), (3.4, 11.6, 6.2), 0.65, M4, 3)
        sc.add_beveled_box((sx, 15.8, 0.0), (4.2, 4.4, 5.4), 0.65, M2, 4)
    # Horizontal silver steel axle shaft running cleanly through both bearings
    sc.sculpt_capsule((-10.6, 15.6, 0.0), (10.6, 15.6, 0.0), 1.85, 1.85, M2, 5, flat_caps=True)
    # Heavy spoked brass inertia flywheel rotor spinning vertically around X-axle + glowing turquoise rim!
    sc.add_ring_torus((0.0, 15.6, 0.0), 6.6, 1.8, M1, 6, rot_mat=rot_y(90.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 15.6, 0.0), (2.4, 5.4, 5.4), M1, 7)
    sc.add_ring_torus((0.0, 15.6, 0.0), 8.3, 1.1, M3, 8, rot_mat=rot_y(90.0), n_seg=22, n_sides=6)
    sc.add_faceted_gem((0.0, 3.8, 5.9), (2.4, 1.6, 1.5), M3, 9, n_sides=6)


def _sculpt_sand_hydraulic_ram(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #15: Tilted desert-brass sand-hydraulic piston ram cylinder with ribbed terracotta cooling jacket."""
    rm = rot_z(28.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.4 + float(v[1]), float(v[2]))

    # Heavy flanged brass-and-terracotta hydraulic cylinder housing
    sc.sculpt_capsule(_xf((-9.8, 0.0, 0.0)), _xf((1.6, 0.0, 0.0)), 4.6, 4.6, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for rx in (-8.2, -4.2, -0.2):
        sc.add_ring_torus(_xf((rx, 0.0, 0.0)), 5.3, 1.15, M2, 2, rot_mat=rm @ rot_y(90.0), n_seg=16, n_sides=6)
    # Telescoping gleaming silver steel piston rod & heavy forked U-clevis eye at end (+X)
    sc.sculpt_capsule(_xf((1.4, 0.0, 0.0)), _xf((9.6, 0.0, 0.0)), 2.25, 2.25, M4, 3, flat_caps=True)
    sc.add_ring_torus(_xf((10.6, 0.0, 0.0)), 3.0, 1.15, M1, 4, rot_mat=rm, n_seg=14, n_sides=6)
    # Top glowing sun-amber pressure accumulator bulb & side intake manifold nub
    sc.sculpt_capsule(_xf((-4.2, 4.2, 0.0)), _xf((-4.2, 7.6, 0.0)), 2.4, 2.0, M2, 5, flat_caps=True)
    sc.add_faceted_gem(_xf((-4.2, 8.6, 0.0)), (2.8, 2.6, 2.6), M3, 6, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem(_xf((-4.2, 0.0, 4.9)), (2.4, 2.0, 1.4), M3, 7, rot_mat=rm, n_sides=6)


def _sculpt_scarab_gear_train(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #16: Interlocking asymmetrical dual solar-gold & lapis clockwork gears on trapezoidal bridge plate."""
    # Diagonal stepped bronze mounting bridge backing both gears
    sc.add_beveled_box((0.0, 12.6, -2.0), (18.6, 11.4, 2.8), 0.75, M4, 1, rot_mat=rot_z(-24.0), relief=RELIEF_FLUTED_ARMOR)
    # Large lower-left solar-gold 8-tooth primary gear
    c1 = (-3.6, 9.6, 0.6)
    sc.add_ring_torus(c1, 5.8, 1.65, M1, 2, n_seg=18, n_sides=8)
    for ti in range(8):
        ta = ti * math.tau / 8.0
        sc.sculpt_capsule((c1[0] + math.cos(ta) * 5.8, c1[1] + math.sin(ta) * 5.8, 0.6), (c1[0] + math.cos(ta) * 8.4, c1[1] + math.sin(ta) * 8.4, 0.6), 1.4, 1.15, M1, 3, flat_caps=True)
    sc.add_faceted_gem((c1[0], c1[1], 1.6), (3.0, 3.0, 1.8), M3, 4, n_sides=6)
    # Smaller upper-right royal-lapis 6-tooth meshing pinion gear!
    c2 = (5.4, 16.4, 1.2)
    sc.add_ring_torus(c2, 4.0, 1.4, M2, 5, n_seg=16, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0 + 0.28
        sc.sculpt_capsule((c2[0] + math.cos(ta) * 4.0, c2[1] + math.sin(ta) * 4.0, 1.2), (c2[0] + math.cos(ta) * 6.2, c2[1] + math.sin(ta) * 6.2, 1.2), 1.25, 1.0, M2, 6, flat_caps=True)
    sc.add_faceted_gem((c2[0], c2[1], 2.2), (2.2, 2.2, 1.6), M3, 7, n_sides=6)


def _sculpt_solar_mirror_vane(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #17: Swept 3-blade trapezoidal golden heliostat mirror-array vane on tilted bronze mast."""
    # Stepped bronze anchor base & angled central pivot mast
    sc.add_beveled_box((0.0, 3.0, 0.0), (13.4, 3.0, 8.8), 0.7, M2, 1)
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 15.0, 0.0), 2.4, 2.0, M2, 2, flat_caps=True)
    # 3 sweeping radial trapezoidal golden reflector mirror paddles with silver reflective faces & turquoise tips!
    for vi in range(3):
        va = vi * math.tau / 3.0 + math.pi * 0.5
        rm_v = rot_z(math.degrees(va) - 90.0) @ rot_y(24.0)
        cx, cy = math.cos(va) * 6.2, 14.4 + math.sin(va) * 6.2
        sc.add_beveled_box((cx, cy, 0.0), (6.4, 8.8, 2.0), 0.45, M1, 3 + vi, rot_mat=rm_v, top_scale=1.22, relief=RELIEF_FLUTED_ARMOR)
        sc.add_beveled_box((cx, cy, 1.0), (4.6, 6.8, 1.1), 0.3, M4, 6 + vi, rot_mat=rm_v, top_scale=1.18)
        tx, ty = math.cos(va) * 10.6, 14.4 + math.sin(va) * 10.6
        sc.add_faceted_gem((tx, ty, 0.8), (1.9, 1.9, 1.5), M3, 9, n_sides=4)
    # Central turquoise solar-tracker sensor hub
    sc.add_faceted_gem((0.0, 14.4, 2.4), (3.1, 3.1, 2.2), M3, 10, n_sides=6)


def _sculpt_pyramid_capstone_frame(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #18: Hollow skeletal 4-rib bronze-and-gold pyramidion truss frame cradling glowing amber crystal."""
    # Heavy beveled sandstone-bronze square pyramid base collar
    sc.add_beveled_box((0.0, 4.2, 0.0), (18.6, 3.6, 16.4), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.4, 0.0), (16.8, 2.0, 14.8), 0.5, M2, 2)
    # 4 bold sloping skeletal bronze-gold corner pyramid ribs converging crisply to the golden apex!
    apex = (0.0, 23.8, 0.0)
    for sx in (-7.4, 7.4):
        for sz in (-6.6, 6.6):
            sc.sculpt_capsule((sx, 6.4, sz), apex, 1.75, 1.15, M1, 3, flat_caps=True)
    # Mid-height horizontal bracing square truss bars
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 13.6, -4.0), (sx * 4.4, 13.6, 4.0), 1.05, 1.05, M2, 4)
        sc.sculpt_capsule((-4.4, 13.6, sx * 4.0), (4.4, 13.6, sx * 4.0), 1.05, 1.05, M2, 5)
    # Floating blazing sun-amber faceted pyramid core crystal suspended inside the open ribs + apex gem!
    sc.add_faceted_gem((0.0, 12.6, 0.0), (4.6, 5.4, 4.4), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 22.8, 0.0), (0.0, 1.0, 0.0), 3.4, 2.0, M2, 7, n_sides=4)


def _sculpt_oasis_condenser_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #19: Copper desert dew-harvester kettle with stepped radiator fins & emerald oasis droplet spout."""
    # Stepped copper-brass tripod ring stand
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 6.4, 2.2, math.sin(la) * 5.8), (-2.2 + math.cos(la) * 4.0, 8.2, math.sin(la) * 3.8), 1.25, 1.35, M4, 1)
    # Ribbed copper dew-boiler drum with stepped desert radiator cooling collars on left
    sc.sculpt_ellipsoid((-2.6, 10.6, 0.0), (5.8, 5.4, 5.6), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for ry in (8.6, 12.4):
        sc.add_ring_torus((-2.6, ry, 0.0), 6.2, 0.95, M4, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-2.6, 16.4, 0.0), (4.4, 3.6, 4.4), M2, 4)
    # High arching brass vapor bridge into spiral oasis dew coil + blazing emerald droplet!
    bridge = [(-2.6, 19.6, 0.0), (2.4, 22.8, 0.0), (7.4, 19.4, 0.0), (7.4, 13.0, 0.0)]
    sc.add_spline_tube(bridge, [1.8, 1.5, 1.35, 1.15], [1.65, 1.35, 1.25, 1.05], M4, 5, n_rings=14, n_sides=8)
    for ry in (16.0, 13.4):
        sc.add_ring_torus((7.4, ry, 0.0), 2.6, 0.8, M1, 6, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((7.4, 9.0, 0.0), (2.7, 3.5, 2.7), M3, 7, n_sides=6)
    sc.add_faceted_gem((-2.6, 10.6, 5.6), (2.4, 2.6, 1.5), M3, 8, n_sides=6)


def _sculpt_hieroglyph_punch_card(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #20: Angled notched brass-and-lapis mechanical automation punch-plate with glowing turquoise data bars."""
    rm = rot_z(-14.0) @ rot_y(-16.0)
    # Chamfered rectangular brass punch-card chassis with signature clipped top-right indexing corner!
    sc.add_beveled_box((0.0, 12.6, 0.0), (18.6, 14.0, 3.2), 0.75, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-0.6, 12.6, 0.8), (14.4, 10.2, 2.2), 0.45, M2, 2, rot_mat=rm)
    # Heavy golden alignment feed-rails along top & bottom edges with sprocket studs
    for sy in (-6.6, 6.6):
        p = rm @ (0.0, sy, 0.2)
        sc.add_beveled_box((float(p[0]), 12.6 + float(p[1]), float(p[2])), (19.0, 2.2, 3.8), 0.45, M4, 3, rot_mat=rm)
    # Crisp rows of luminous turquoise punched hieroglyph data slots across the lapis face!
    for row_y, bars in ((3.0, (-4.6, 0.6, 4.4)), (0.0, (-5.4, -1.2, 3.2)), (-3.0, (-3.6, 1.8, 5.0))):
        for bx in bars:
            p = rm @ (bx, row_y, 2.2)
            sc.add_beveled_box((float(p[0]), 12.6 + float(p[1]), float(p[2])), (2.8, 1.6, 1.4), 0.3, M3, 4, rot_mat=rm)


def _sculpt_solar_furnace_grate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #21: Heavy arched terracotta-bronze furnace hearth grate guarding roaring orange solar embers."""
    # Thick trapezoidal sandstone-terracotta outer arch hearth surround
    sc.add_beveled_box((0.0, 3.8, 0.0), (19.2, 3.6, 7.0), 0.75, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 12.6, -1.2), (17.2, 16.2, 4.6), 1.1, M1, 2, relief=RELIEF_VORONOI_BASALT, top_scale=0.86)
    # Roaring glowing sun-amber coal firebed blazing vividly inside the recessed hearth opening!
    sc.add_beveled_box((0.0, 12.0, 0.8), (12.6, 11.4, 2.8), 0.8, M3, 3, relief=RELIEF_GEL_CAUSTIC)
    # 5 chunky vertical dark-iron furnace grate bars + horizontal locking cross-beam with bronze rivets!
    for gx in (-5.2, -2.6, 0.0, 2.6, 5.2):
        sc.sculpt_capsule((gx, 5.6, 2.4), (gx, 18.0, 2.4), 0.95, 0.95, M4, 4, flat_caps=True)
    sc.add_beveled_box((0.0, 12.2, 2.8), (15.4, 2.2, 2.2), 0.45, M2, 5)
    for sx in (-7.2, 7.2):
        sc.add_beveled_box((sx, 12.2, 1.6), (2.6, 15.6, 4.8), 0.55, M2, 6)


def _sculpt_mirage_refractor_bar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #22: Diagonal optical bench rail carrying 3 aligned triangular violet-quartz refraction prisms."""
    rm = rot_z(32.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ pt
        return (float(v[0]), 12.2 + float(v[1]), float(v[2]))

    # Elongated machined golden-and-lapis optical bench carrier beam
    sc.add_beveled_box(_xf((0.0, -3.2, 0.0)), (22.4, 3.6, 6.2), 0.7, M4, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(_xf((0.0, -1.2, 0.0)), (21.6, 1.8, 5.0), 0.4, M1, 2, rot_mat=rm)
    # 3 distinct triangular glowing amethyst-quartz refraction prisms mounted along the optical bench!
    for pi, px in enumerate((-6.8, 0.0, 6.8)):
        h = 7.4 if pi == 1 else 5.8
        sc.add_beveled_box(_xf((px, 0.2, 0.0)), (3.8, 2.0, 5.4), 0.4, M2, 3 + pi, rot_mat=rm)
        sc.add_crystal_prism(_xf((px, 1.0, 0.0)), tuple(float(x) for x in (rm @ (0.0, 1.0, 0.0))), h, 2.4, M3, 6 + pi, n_sides=3, tip_frac=0.45)
    # Luminous violet laser alignment beam threading straight through all 3 prisms!
    sc.sculpt_capsule(_xf((-9.8, 3.8, 0.0)), _xf((9.8, 3.8, 0.0)), 0.85, 0.85, M3, 9)


def _sculpt_canopic_filter_sieve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #23: Square-rimmed stepped bronze desert spice-sieve tray with twin handles & emerald herbal crystals."""
    rm = rot_x(26.0) @ rot_y(-16.0)
    # Stepped square bronze sieve hopper box (top wider than base — unmistakable alchemy tray!)
    sc.add_beveled_box((0.0, 10.6, 0.0), (16.4, 7.2, 14.4), 0.9, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR, top_scale=1.16)
    # Thick golden lip rim + twin bold raised curved bronze side carrying handles!
    sc.add_beveled_box((0.0, 14.4, 0.0), (18.4, 2.2, 16.0), 0.55, M4, 2, rot_mat=rm)
    for sx in (-1.0, 1.0):
        hdl = [(sx * 8.6, 11.4, 0.0), (sx * 11.8, 14.6, 0.0), (sx * 9.2, 18.0, 0.0)]
        sc.add_spline_tube(hdl, [1.45, 1.5, 1.3], [1.25, 1.3, 1.1], M4, 3, n_rings=10, n_sides=6)
    # Jade herbal mesh bed studded with bright glowing emerald-lime essence resin crystals!
    sc.add_beveled_box((0.0, 14.8, 0.0), (14.4, 1.8, 12.2), 0.4, M2, 4, rot_mat=rm, relief=RELIEF_SCALES)
    for cx, cz, rad in ((-3.4, 1.8, 2.3), (3.4, -1.6, 2.2), (0.0, 0.4, 3.2), (-2.8, -2.6, 1.9), (3.0, 2.4, 1.9)):
        p = rm @ (cx, 5.2, cz)
        sc.add_faceted_gem((float(p[0]), 11.2 + float(p[1]), float(p[2])), (rad, rad * 1.25, rad), M3, 5, n_sides=6)


def _sculpt_sun_dial_escapement(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #24: Wide golden anchor-escapement pallet fork straddling a toothed brass ratchet wheel with swinging pendulum."""
    # Prominent sweeping wide golden anchor-escapement pallet bridge arched boldly across the top!
    fork = [(-10.2, 11.4, 0.6), (-6.2, 17.8, 0.6), (0.0, 20.2, 0.6), (6.2, 17.8, 0.6), (10.2, 11.4, 0.6)]
    sc.add_spline_tube(fork, [1.85, 2.2, 2.4, 2.2, 1.85], [1.5, 1.85, 2.0, 1.85, 1.5], M2, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=8)
    # Top brass mounting bracket & blazing magenta-scarab balance jewel crowning the escapement pivot!
    sc.sculpt_capsule((0.0, 20.0, 0.6), (0.0, 24.0, 0.6), 1.9, 1.5, M1, 2, flat_caps=True)
    sc.add_faceted_gem((0.0, 20.6, 2.5), (3.0, 3.3, 2.0), M3, 3, n_sides=8)
    # Offset toothed brass-and-obsidian solar escapement ratchet wheel meshing under the left-center pallet
    sc.add_ring_torus((-2.0, 10.6, -0.4), 5.2, 1.55, M1, 4, n_seg=18, n_sides=6)
    for ti in range(9):
        ta = ti * math.tau / 9.0
        sc.add_crystal_prism((-2.0 + math.cos(ta) * 5.2, 10.6 + math.sin(ta) * 5.2, -0.4), (math.cos(ta + 0.35), math.sin(ta + 0.35), 0.0), 3.0, 1.05, M2, 5, n_sides=4)
    sc.add_faceted_gem((-2.0, 10.6, 1.0), (2.4, 2.4, 1.8), M3, 6, n_sides=6)
    # Dramatic diagonal swinging pendulum arm & heavy obsidian-gold bob hanging down-right!
    sc.sculpt_capsule((0.0, 19.6, 0.8), (7.6, 4.4, 0.8), 1.15, 1.05, M4, 7)
    sc.add_faceted_gem((8.0, 3.8, 0.8), (3.2, 3.2, 2.2), M2, 8, n_sides=6)
    sc.add_faceted_gem((8.0, 3.8, 2.4), (1.8, 1.8, 1.3), M3, 9, n_sides=6)


def _sculpt_sandstone_conduit_block(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #25: Heavy interlocking T-junction sandstone masonry conduit block banded in gold with turquoise laser channel."""
    rm = rot_y(-18.0) @ rot_x(10.0)
    # Heavy horizontal sandstone masonry lintel + vertical T-stem block
    sc.add_beveled_box((0.0, 16.4, 0.0), (19.6, 8.4, 9.2), 1.1, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 7.6, 0.0), (10.4, 10.6, 9.0), 1.1, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Terracotta-gold reinforcing corner masonry bands wrapping all 3 conduit ports!
    for sx in (-8.4, 8.4):
        p = rm @ (sx, 0.0, 0.0)
        sc.add_beveled_box((float(p[0]), 16.4 + float(p[1]), float(p[2])), (2.8, 9.2, 10.0), 0.55, M2, 3, rot_mat=rm)
    sc.add_beveled_box((0.0, 3.8, 0.0), (11.4, 2.8, 9.8), 0.55, M4, 4, rot_mat=rm)
    # Recessed glowing turquoise optical energy conduit T-channel running brightly across front face!
    sc.sculpt_capsule((-9.2, 16.4, 4.6), (9.2, 16.4, 4.6), 1.45, 1.45, M3, 5)
    sc.sculpt_capsule((0.0, 4.4, 4.6), (0.0, 16.4, 4.6), 1.55, 1.55, M3, 6)
    sc.add_faceted_gem((0.0, 16.4, 5.2), (2.6, 2.6, 1.6), M3, 7, n_sides=6)


def _sculpt_blueprint_pyramid_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Unfurled golden papyrus scroll on lapis-gold rollers showing glowing stepped-pyramid diagram."""
    rm = rot_y(-12.0)
    sc.add_beveled_box((0.0, 12.8, 0.0), (16.8, 16.2, 2.4), 0.45, M1, 1, rot_mat=rm)
    # Twin royal lapis & gold horizontal scroll rollers at top & bottom
    for ry in (4.6, 21.0):
        sc.sculpt_capsule((-9.8, ry, 0.4), (9.8, ry, 0.4), 1.85, 1.85, M2, 2, flat_caps=True)
        for sx in (-10.2, 10.2):
            sc.sculpt_ellipsoid((sx, ry, 0.4), (1.75, 2.3, 2.3), M4, 3)
    # Glowing raised golden stepped-pyramid & radiant sun-disc architectural schematic on the papyrus!
    sc.add_beveled_box((0.0, 9.2, 1.6), (11.6, 2.6, 1.4), 0.35, M3, 4, rot_mat=rm)
    sc.add_beveled_box((0.0, 12.0, 1.6), (8.2, 2.4, 1.4), 0.35, M3, 5, rot_mat=rm)
    sc.add_beveled_box((0.0, 14.6, 1.6), (4.8, 2.4, 1.4), 0.35, M3, 6, rot_mat=rm, top_scale=0.35)
    sc.add_faceted_gem((0.0, 18.0, 1.8), (2.2, 2.2, 1.2), M3, 7, n_sides=8)


def _sculpt_blueprint_scarab_assembly(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Hexagonal faceted lapis-and-gold blueprint scroll tube sealed with turquoise scarab clasp."""
    sc.sculpt_capsule((-8.2, 12.8, 0.0), (8.2, 12.8, 0.0), 4.5, 4.5, M1, 1, flat_caps=True, relief=RELIEF_NEMES_STRIPES)
    for sx in (-8.4, 8.4):
        sc.sculpt_capsule((sx - 1.5, 12.8, 0.0), (sx + 1.5, 12.8, 0.0), 5.4, 5.4, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 12.8, 0.0), 5.8, 1.0, M4, 3, rot_mat=rot_y(90.0), n_seg=6, n_sides=6)
    sc.add_ring_torus((0.0, 12.8, 0.0), 4.9, 1.2, M2, 4, rot_mat=rot_y(90.0), n_seg=6, n_sides=6)
    # Winged turquoise scarab wax-seal medallion locked dead-center on the tube
    sc.add_faceted_gem((0.0, 12.8, 5.0), (3.4, 3.8, 2.2), M3, 5, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 2.6, 12.8, 4.8), (sx * 6.0, 14.4, 4.2), 1.1, 0.65, M2, 6)
    sc.add_ring_torus((-4.4, 18.4, 0.0), 2.3, 0.85, M2, 7, n_seg=14, n_sides=6)


def _sculpt_blueprint_mirage_array(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Folded twin-panel hinged sandstone-gold drafting slate projecting glowing violet mirage rays."""
    rm_l = rot_y(24.0)
    rm_r = rot_y(-24.0)
    # Twin angled hinged sandstone-and-brass drafting tablets joined by central obsidian spine hinge
    sc.add_beveled_box((-5.2, 11.4, 0.4), (9.8, 16.4, 2.8), 0.65, M1, 1, rot_mat=rm_l, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((5.2, 11.4, 0.4), (9.8, 16.4, 2.8), 0.65, M1, 2, rot_mat=rm_r, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_capsule((0.0, 3.8, -0.6), (0.0, 19.2, -0.6), 1.65, 1.65, M4, 3, flat_caps=True)
    # Gold corner brackets on both open leaves
    for sx in (-9.0, 9.0):
        sc.add_beveled_box((sx, 18.4, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 4)
        sc.add_beveled_box((sx, 4.4, 1.8), (2.4, 2.4, 3.0), 0.4, M2, 5)
    # Holographic glowing violet triangular mirage ray array projecting upward from the open slate!
    tri = [(-4.8, 10.6, 3.2), (0.0, 19.8, 3.6), (4.8, 10.6, 3.2), (-4.8, 10.6, 3.2)]
    sc.add_spline_tube(tri, [0.95, 1.05, 0.95, 0.95], [0.85, 0.95, 0.85, 0.85], M3, 6, n_rings=18, n_sides=6)
    sc.add_faceted_gem((0.0, 13.8, 3.8), (2.6, 3.0, 1.8), M3, 7, n_sides=6)


# ==============================================================================
# B. 16 BESPOKE 3D PIXEL-PBR CONSUMABLE SCULPTORS
#    Narrow-necked corked flasks, ribbed ampoules, twin-vial racks, wide squat
#    two-handled bowls, angled injectors — ZERO cylindrical domes or stemmed chalices!
# ==============================================================================

def _sculpt_carnelian_hp_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """HP #1: Ribbed pointed-teardrop carnelian-crimson glass amphora flask with narrow corked neck & straps."""
    # Pointed teardrop ribbed glass body resting in a small golden lotus base cup
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.4, 0.0), 4.6, 6.2, M1, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.8, 7.2), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    # 4 vertical raised golden glass-cage ribs hugging the crimson teardrop belly
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ra), math.sin(ra)
        rib = [(cx * 5.2, 5.2, cz * 5.2), (cx * 7.8, 10.8, cz * 7.8), (cx * 3.4, 17.2, cz * 3.4)]
        sc.add_spline_tube(rib, [1.05, 1.1, 0.85], [0.9, 0.95, 0.75], M1, 3, n_rings=10, n_sides=6)
    # Narrow slender glass bottle neck + flared golden pouring collar + waxed oak cork stopper!
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.7, 2.1, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.8, 0.0), 2.9, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.8, 0.0), 1.85, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_scarab_hp_injector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """HP #2: Winged golden scarab mechanical stim-injector with ribbed crimson ampoule & tapered needle."""
    # Ergonomic thumb-ring plunger & rod
    sc.add_ring_torus((0.0, 3.4, 0.0), 3.0, 1.05, M1, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.0, 0.0), (0.0, 9.4, 0.0), 1.9, 2.1, M4, 2)
    # Winged golden scarab finger-grip guard flange!
    sc.add_beveled_box((0.0, 9.6, 0.0), (13.2, 2.4, 4.6), 0.65, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Ribbed blazing crimson-ruby glass regenerator ampoule barrel
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.0, 0.0), 3.9, 3.7, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (12.8, 16.4):
        sc.add_ring_torus((0.0, ry, 0.0), 4.3, 0.8, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Tapered bronze nozzle shroud + needle tip
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 3.4, 1.5, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 1.05, 0.55, M4, 7)


def _sculpt_lapis_mp_decanter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """MP #1: Wide-shouldered hexagonal faceted Egyptian lapis-sapphire glass decanter with long slender neck."""
    # Stepped golden octagonal foot ring
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.6, M1, 1)
    # Broad hexagonal faceted sapphire liquid body with royal lapis shoulder collar!
    sc.add_faceted_gem((0.0, 10.0, 0.0), (8.2, 6.2, 7.6), M3, 2, n_sides=6)
    sc.add_ring_torus((0.0, 13.8, 0.0), 6.2, 1.2, M4, 3, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    # Tall slender narrow Egyptian decanter neck + flared pouring lip + conical cork stopper!
    sc.sculpt_capsule((0.0, 14.6, 0.0), (0.0, 21.4, 0.0), 2.8, 2.1, M1, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.2, 0.0), 3.2, 0.9, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 24.8, 0.0), 1.9, 2.4, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_oasis_mp_ampoule(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """MP #2: Ribbed hourglass turquoise glass ampoule in 3-strut brass surveyor cage with corked spout."""
    # Pointed brass plumb-bob lower cap
    sc.add_crystal_prism((0.0, 6.4, 0.0), (0.0, -1.0, 0.0), 4.4, 3.2, M1, 1, n_sides=6)
    # Twin bulbous hourglass glowing turquoise mana glass bulbs!
    sc.sculpt_ellipsoid((0.0, 9.0, 0.0), (5.6, 4.0, 5.6), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 12.6, 0.0), 4.2, 1.0, M1, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.8, 0.0), (5.2, 3.8, 5.2), M3, 4, relief=RELIEF_GEL_CAUSTIC)
    # 3 slim outer brass cage rails spanning top-to-bottom collar
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.52
        rx, rz = math.cos(sa) * 6.0, math.sin(sa) * 6.0
        sc.sculpt_capsule((rx, 6.6, rz), (rx, 18.8, rz), 0.95, 0.95, M1, 5 + si)
    # Narrow glass neck + cork stopper!
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 22.0, 0.0), 2.4, 2.0, M4, 8, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 9, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_dual_obelisk_vials(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual HP+MP #1: Stepped gold rack holding V-tilted narrow-necked crimson HP & cyan MP glass ampoules!"""
    # Wide stepped golden sandstone twin-vial rack base
    sc.add_beveled_box((0.0, 3.6, 0.0), (17.2, 3.2, 7.2), 0.7, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 12.0, 0.0), (12.4, 2.2, 5.6), 0.5, M1, 2)
    # Left V-tilted glowing CRIMSON HP ampoule (M2) + Right V-tilted glowing CYAN MP ampoule (M3)!
    for sx, mid, pid in ((-1.0, M2, 3), (1.0, M3, 4)):
        rm_v = rot_z(sx * -16.0)
        v_bot = (sx * 2.8, 5.2, 0.0)
        v_top = (sx * 6.8, 19.0, 0.0)
        sc.sculpt_capsule(v_bot, v_top, 3.4, 3.1, mid, pid, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        # Narrow neck collar + oak cork stopper on each tilted vial!
        neck_top = (sx * 7.6, 21.8, 0.0)
        cork_top = (sx * 8.2, 24.2, 0.0)
        sc.sculpt_capsule(v_top, neck_top, 2.1, 1.8, M1, pid + 2, flat_caps=True)
        sc.add_ring_torus(neck_top, 2.35, 0.65, M1, pid + 4, rot_mat=rm_v @ rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_capsule(neck_top, cork_top, 1.6, 2.0, M4, pid + 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_dual_pharaoh_bowl(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual HP+MP #2: Wide squat two-handled golden-lapis Pharaoh offering bowl glowing crimson + cyan!"""
    # Low squat royal ring-foot base (broad & low — NEVER tall stemmed chalice!)
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.0, 0.0), 7.8, 6.6, M1, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 5.0, 0.0), 7.4, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Wide squat fluted golden royal basin rimmed in lapis lazuli
    sc.sculpt_ellipsoid((0.0, 9.8, 0.0), (9.6, 4.8, 7.6), M1, 3, relief=RELIEF_NEMES_STRIPES)
    sc.add_ring_torus((0.0, 12.4, 0.0), 9.6, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    # Twin dramatic sweeping golden lotus-scroll ear-handles arcing outward left & right!
    for sx in (-1.0, 1.0):
        hdl = [(sx * 8.2, 8.0, 0.0), (sx * 12.2, 12.2, 0.0), (sx * 11.0, 17.4, 0.0), (sx * 7.8, 15.6, 0.0)]
        sc.add_spline_tube(hdl, [1.55, 1.75, 1.4, 1.2], [1.3, 1.45, 1.15, 1.0], M1, 5, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 11.2, 17.4, 0.0), (1.75, 1.75, 1.75), M5, 6)
    # Brimming dual glowing nectar pools: left CRIMSON HP (M4) + right CYAN MP (M3)!
    sc.sculpt_ellipsoid((-3.5, 13.8, 0.4), (4.6, 3.0, 5.2), M4, 7, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((3.5, 13.8, 0.4), (4.6, 3.0, 5.2), M3, 8, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((-3.6, 17.2, 0.4), (2.7, 3.2, 2.7), M4, 9, n_sides=8)
    sc.add_faceted_gem((3.6, 17.2, 0.4), (2.7, 3.2, 2.7), M3, 10, n_sides=8)
    # Central inlaid golden lotus divider ridge separating the crimson & cyan pools
    sc.add_beveled_box((0.0, 14.8, 0.0), (1.9, 4.8, 5.8), 0.45, M1, 11)


def _sculpt_stim_solar_overdrive(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #1 (engineer_overdrive): Mechanical brass-lapis solar gear-collar stim-injector with clear T-plunger & needle."""
    # Bold royal-lapis T-bar plunger thumb-plate & chrome plunger shaft
    sc.add_beveled_box((0.0, 2.8, 0.0), (9.8, 2.5, 3.8), 0.6, M4, 1)
    sc.sculpt_capsule((0.0, 4.0, 0.0), (0.0, 9.2, 0.0), 1.9, 1.9, M4, 2)
    # Chunky 6-tooth dark-lapis & bronze sun-gear finger collar around lower barrel waist!
    sc.add_ring_torus((0.0, 9.4, 0.0), 5.4, 1.35, M4, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.sculpt_capsule((math.cos(ta) * 5.0, 9.4, math.sin(ta) * 5.0), (math.cos(ta) * 7.4, 9.4, math.sin(ta) * 7.4), 1.15, 0.9, M1, 4, flat_caps=True)
    # Blazing golden solar-plasma ampoule barrel caged by dark-lapis & brass ribbed rings!
    sc.sculpt_capsule((0.0, 10.2, 0.0), (0.0, 18.8, 0.0), 3.7, 3.5, M3, 5, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (12.8, 16.4):
        sc.add_ring_torus((0.0, ry, 0.0), 4.1, 0.85, M4, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Tapered lapis-brass nozzle cone & crisp extended steel-brass injector needle!
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 3.3, 1.45, M4, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 27.0, 0.0), 1.05, 0.55, M1, 8)


def _sculpt_elixir_amunra_surge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #2 (solar_surge): Squat pear-shaped terracotta-gold amphora with twin high ear-handles & cork."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 5.8, 4.8, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.4, 7.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Blazing sun-orange glass liquid band & solar window glowing across amphora belly!
    sc.add_ring_torus((0.0, 10.6, 0.0), 7.4, 1.75, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    sc.add_faceted_gem((0.0, 10.8, 6.8), (3.0, 3.4, 1.9), M3, 4, n_sides=6)
    # Twin tall curving golden amphora handles arching up to the narrow neck!
    for sx in (-1.0, 1.0):
        hdl = [(sx * 6.8, 12.2, 0.0), (sx * 10.4, 16.4, 0.0), (sx * 8.2, 20.8, 0.0), (sx * 2.8, 19.6, 0.0)]
        sc.add_spline_tube(hdl, [1.45, 1.5, 1.25, 1.05], [1.2, 1.25, 1.05, 0.9], M2, 5, n_rings=12, n_sides=6)
    # Narrow amphora neck + cork stopper
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.2, 0.0), 2.7, 2.2, M1, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 2.8, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.4, 0.0), 1.85, 2.3, M4, 8, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_obelisk_ward(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #3 (titan_ward): Flat rectangular beveled sandstone-bronze hipflask with cross-straps & corked neck."""
    # Flat armored rectangular sandstone hipflask shell
    sc.add_beveled_box((0.0, 10.4, 0.0), (14.6, 13.6, 6.6), 1.7, M1, 1, relief=RELIEF_VORONOI_BASALT)
    # Prominent glowing turquoise glass liquid belly peeking boldly front & back!
    sc.add_beveled_box((0.0, 10.4, 0.0), (11.2, 10.2, 8.4), 1.35, M3, 2, relief=RELIEF_GEL_CAUSTIC)
    # Diagonal crossed bronze strapping & golden central shield medallion
    sc.sculpt_capsule((-6.8, 4.8, 4.0), (6.8, 16.0, 4.0), 1.25, 1.25, M2, 3)
    sc.sculpt_capsule((6.8, 4.8, 4.0), (-6.8, 16.0, 4.0), 1.25, 1.25, M2, 4)
    sc.add_ring_torus((0.0, 10.4, 4.4), 2.9, 0.9, M4, 5, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 3.6, 0.0), (15.0, 2.4, 7.4), 0.7, M2, 6)
    sc.add_beveled_box((0.0, 17.0, 0.0), (12.4, 2.2, 7.0), 0.65, M4, 7)
    # Unmistakable narrow potion neck + flanged lip + oak cork stopper!
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 21.8, 0.0), 2.5, 2.1, M3, 8, flat_caps=True)
    sc.add_ring_torus((0.0, 21.4, 0.0), 2.8, 0.85, M4, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M5, 10, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_mirage_focus(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #4 (starlight_focus): Triangular pyramid-bodied violet-quartz decanter with narrow glass neck & stopper."""
    # Wide triangular-pyramidal golden cradle feet
    sc.add_beveled_box((0.0, 3.4, 0.0), (16.4, 2.8, 12.8), 0.75, M1, 1)
    # Bold pyramid-shaped glowing violet-amethyst crystal decanter vessel!
    sc.add_beveled_box((0.0, 10.4, 0.0), (15.2, 12.4, 12.4), 1.15, M3, 2, top_scale=0.28, relief=RELIEF_GEL_CAUSTIC)
    # Crisp golden corner edge trims hugging the 4 pyramid slopes
    for sx in (-7.2, 7.2):
        for sz in (-5.6, 5.6):
            sc.sculpt_capsule((sx, 4.4, sz), (sx * 0.30, 16.4, sz * 0.30), 1.0, 0.75, M1, 3)
    # Narrow slender collared decanter neck + pointed lapis-glass stopper!
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.2, 0.0), 2.5, 2.0, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 20.6, 0.0), 2.8, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.6, 3.0, 2.6), M4, 6, n_sides=6)


def _sculpt_stim_scarab_haste(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #5 (hyper_haste): Winged-rail emerald-oasis stim-syringe with ring plunger & silver needle."""
    sc.add_ring_torus((0.0, 3.6, 0.0), 3.3, 1.1, M4, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 0.0), (0.0, 10.0, 0.0), 1.9, 2.1, M1, 2)
    sc.add_beveled_box((0.0, 10.2, 0.0), (10.2, 2.2, 4.2), 0.5, M4, 3)
    # Glowing emerald-lime oasis ampoule barrel
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.4, 0.0), 3.4, 3.2, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # Twin swept emerald-jade insectoid stabilizer wings curving boldly outward beside the ampoule!
    for sx in (-1.0, 1.0):
        wing = [(sx * 4.4, 10.4, 0.0), (sx * 7.8, 15.6, 0.0), (sx * 5.6, 21.6, 0.0)]
        sc.add_spline_tube(wing, [1.5, 1.35, 0.9], [1.25, 1.1, 0.75], M2, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 22.2, 0.0), 2.9, 1.35, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.2, 0.0), (0.0, 26.2, 0.0), 1.0, 0.55, M1, 7)


def _sculpt_elixir_oasis_aether(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #6 (aether_flow): Double-bulb Egyptian calabash gourd flask cinched in brass rope & cork stopper."""
    # Lower bulbous turquoise oasis glass chamber + cinched golden rope waist collar + upper bulb!
    sc.sculpt_ellipsoid((0.0, 7.2, 0.0), (7.6, 5.2, 7.4), M3, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 11.8, 0.0), 5.0, 1.35, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.2, 0.0), (5.4, 4.0, 5.4), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    # Ornamental brass shoulder ring + side oasis gourd sling loop!
    sc.add_ring_torus((0.0, 18.6, 0.0), 3.6, 0.9, M4, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sling = [(4.8, 11.8, 0.0), (8.6, 13.6, 0.0), (7.6, 17.6, 0.0), (3.8, 18.4, 0.0)]
    sc.add_spline_tube(sling, [1.1, 1.15, 1.05, 0.95], [0.95, 1.0, 0.9, 0.85], M1, 5, n_rings=10, n_sides=6)
    # Narrow gourd pouring spout + oak cork stopper!
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 2.4, 2.0, M1, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.85, 2.3, M2, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_sphinx_instinct(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #7 (void_instinct): Wide conical Erlenmeyer alchemical flask wrapped in twin bronze ribbons & cork."""
    # Wide flat-bottomed conical Erlenmeyer flask glowing magenta-scarab!
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 16.4, 0.0), 8.2, 2.6, M3, 1, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 4.2, 0.0), 8.2, 1.2, M1, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Twin undulating bronze viper-ribbons spiraling cleanly around the conical glass flask!
    for sx in (-1.0, 1.0):
        rib = [(sx * 7.6, 4.6, 1.6), (sx * 6.8, 9.8, 2.8), (sx * 4.4, 15.2, 1.8)]
        sc.add_spline_tube(rib, [1.35, 1.25, 1.0], [1.15, 1.05, 0.85], M1, 3, n_rings=12, n_sides=6)
    # Slender narrow glass bottle neck + flanged pouring lip + waxed oak cork stopper!
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 21.4, 0.0), 2.6, 2.2, M4, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.0, 0.0), 3.0, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 24.8, 0.0), 1.9, 2.35, M2, 6, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_dusk_hunter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #8 (void_hunter): Faceted diamond-cut octahedron violet dusk flask in low bronze cradle & cork."""
    # Low 4-claw bronze cradle pedestal
    sc.add_beveled_box((0.0, 3.2, 0.0), (11.6, 2.6, 10.4), 0.65, M4, 1)
    # Crisp 8-sided diamond-cut glowing dusk-violet glass elixir body!
    sc.add_faceted_gem((0.0, 11.4, 0.0), (8.0, 7.6, 6.4), M3, 2, n_sides=8)
    # Diagonal angled bronze-gold meridian frame band hugging the diamond facet edges
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.1, 1.15, M1, 3, rot_mat=rot_z(45.0), n_seg=8, n_sides=6)
    # Narrow golden collared neck + dark-obsidian faceted stopper!
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 21.6, 0.0), 2.5, 2.1, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 21.2, 0.0), 2.9, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.5, 2.4, 2.5), M4, 6, n_sides=6)


def _sculpt_elixir_scarab_ironskin(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #9 (ironskin): Flat octagonal desert leather-gold canteen with emerald scarab boss & cork spout."""
    # Flat octagonal desert wanderer canteen body wrapped in stitched leather & gilded rim
    sc.add_faceted_gem((0.0, 11.2, 0.0), (8.6, 8.4, 4.8), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.2, 1.35, M2, 2, n_seg=8, n_sides=6)
    # Twin side shoulder-strap brass loop lugs
    for sx in (-8.8, 8.8):
        sc.add_ring_torus((sx, 14.8, 0.0), 2.1, 0.75, M2, 3, n_seg=12, n_sides=6)
    # Proud embossed emerald-jade scarab carapace armor boss glowing bright lime-oasis on front!
    sc.sculpt_ellipsoid((0.0, 11.2, 4.4), (4.6, 5.2, 2.0), M4, 4, relief=RELIEF_CHITIN)
    sc.add_faceted_gem((0.0, 11.2, 5.4), (3.1, 3.8, 1.8), M3, 5, n_sides=6)
    # Narrow canteen drinking spout + waxed oak cork stopper!
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.0, 0.0), 2.7, 2.2, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.85, 2.25, M5, 7, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_elixir_sunburn_fury(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat #10 (fury): Squat copper-obsidian desert battle-jug with bold single arched handle, crimson core & cork."""
    # Wide squat heavy copper-and-obsidian battle jug belly
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 5.2, 0.0), 6.6, 7.4, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((-1.2, 10.6, 0.0), (7.8, 6.4, 7.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Bold single heavy arched copper pouring handle sweeping far out to the right (+X)!
    hdl = [(5.2, 16.4, 0.0), (10.4, 15.8, 0.0), (10.8, 9.8, 0.0), (5.8, 7.4, 0.0)]
    sc.add_spline_tube(hdl, [1.65, 1.75, 1.65, 1.5], [1.4, 1.5, 1.4, 1.3], M5, 3, n_rings=14, n_sides=8)
    # Blazing recessed crimson-ruby sunburn rage gem framed in obsidian collar on front jug belly
    sc.add_ring_torus((-1.2, 10.6, 6.6), 4.0, 1.0, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((-1.2, 10.6, 7.2), (3.3, 3.7, 2.0), M3, 5, n_sides=6)
    # Narrow off-center jug pouring neck + oak cork stopper!
    sc.sculpt_capsule((-1.2, 16.4, 0.0), (-1.2, 21.4, 0.0), 3.0, 2.3, M5, 6, flat_caps=True)
    sc.add_ring_torus((-1.2, 21.0, 0.0), 3.0, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((-1.2, 21.6, 0.0), (-1.2, 24.6, 0.0), 1.9, 2.35, M4, 8, flat_caps=True, relief=RELIEF_BARK)


# ==============================================================================
# C. 10 BESPOKE 3D PIXEL-PBR STRUCTURE SCULPTORS
#    Wide horizontal two-bay worktables, stepped pyramidal forges with chimneys,
#    legged altars, wide pylons with base pedestals — ZERO bottle-shaped domes!
# ==============================================================================

def _sculpt_solar_obelisk_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #1 (furnace): Broad stepped 3-tier sandstone ziggurat forge with off-center obelisk chimney & side bellows."""
    rm = rot_y(14.0)
    # Wide monumental 3-tier stepped rectangular ziggurat/pyramid masonry forge base!
    sc.add_beveled_box((-0.6, 4.2, 0.0), (21.4, 4.8, 13.6), 0.85, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-0.6, 9.0, 0.0), (17.2, 5.2, 11.4), 0.8, M4, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-0.6, 13.4, 0.0), (13.0, 4.0, 9.2), 0.7, M1, 3, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Bold OFF-CENTER tall tapered obelisk exhaust smokestack rising on the right flank (+X)!
    sc.add_beveled_box((5.2, 19.8, -1.0), (5.8, 10.6, 5.6), 0.65, M2, 4, rot_mat=rm, top_scale=0.68)
    sc.add_beveled_box((5.2, 25.4, -1.0), (4.6, 2.2, 4.6), 0.4, M3, 5, rot_mat=rm)
    # Left-side bronze forge bellows / crucible anvil shelf breaking all bottle symmetry!
    sc.add_beveled_box((-8.8, 11.2, 0.8), (5.4, 4.2, 7.6), 0.6, M2, 6, rot_mat=rm)
    # Wide roaring fiery arched hearth opening gleaming bright orange-amber dead-center!
    sc.add_beveled_box((-1.0, 7.4, 6.2), (8.4, 6.8, 2.4), 0.8, M2, 7, rot_mat=rm)
    sc.sculpt_ellipsoid((-1.0, 7.4, 6.8), (3.6, 3.2, 2.2), M3, 8)


def _sculpt_pyramid_drafting_table(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #2 (workbench): Wide horizontal two-bay architect drafting table on 4 splayed bronze legs."""
    rm = rot_y(14.0)
    # 4 splayed sturdy bronze drafting table legs + lower stretcher rail
    for sx in (-7.4, 7.4):
        sc.add_beveled_box((sx, 6.8, 0.0), (3.2, 10.6, 9.8), 0.55, M5, 1, rot_mat=rm)
    sc.add_beveled_box((0.0, 4.4, 0.0), (15.4, 2.0, 7.4), 0.45, M5, 2, rot_mat=rm)
    # Wide tilted horizontal sandstone-and-brass architectural tabletop!
    sc.add_beveled_box((0.0, 12.6, 0.0), (20.6, 3.2, 12.4), 0.75, M1, 3, rot_mat=rm @ rot_x(10.0), relief=RELIEF_FLUTED_ARMOR)
    # Left bay: Unrolled papyrus parchment blueprint sheet; Right bay: Miniature golden pyramid model!
    sc.add_beveled_box((-3.8, 14.8, 0.8), (8.8, 1.4, 8.2), 0.3, M4, 4, rot_mat=rm @ rot_x(10.0))
    sc.add_beveled_box((5.0, 16.0, 1.0), (5.6, 4.4, 5.4), 0.55, M2, 5, rot_mat=rm, top_scale=0.18)
    # Angled brass architect lamp arm projecting a glowing turquoise surveyor light over the blueprint!
    arm = [(-7.4, 14.2, -3.2), (-6.8, 22.6, -2.4), (-1.4, 22.6, -0.4)]
    sc.add_spline_tube(arm, [1.25, 1.15, 1.0], [1.15, 1.05, 0.9], M2, 6, n_rings=12, n_sides=6)
    sc.add_faceted_gem((-1.0, 21.4, -0.2), (2.7, 2.2, 2.7), M3, 7, n_sides=8)


def _sculpt_scarab_assembly_bench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #3 (workbench): Wide two-bay bronze worktable with vise, scarab bay, capacitors & overhead gantry."""
    rm = rot_y(12.0)
    for sx in (-7.4, 6.6):
        sc.add_beveled_box((sx, 6.4, 0.0), (3.4, 9.6, 10.0), 0.55, M1, 1, rot_mat=rm)
    sc.add_beveled_box((-0.4, 4.2, 0.0), (14.6, 2.0, 8.8), 0.45, M4, 2, rot_mat=rm)
    # Wide armored two-bay bronze worktable deck
    sc.add_beveled_box((-0.4, 11.6, 0.0), (19.8, 3.0, 11.6), 0.75, M1, 3, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Left bay: Clamped golden mechanical scarab chassis in bronze vise; Right bay: Twin glowing amber power cells!
    sc.add_beveled_box((-4.6, 14.4, 1.8), (5.4, 3.0, 4.4), 0.5, M2, 4, rot_mat=rm)
    sc.add_faceted_gem((-4.6, 16.4, 2.0), (2.3, 2.3, 2.1), M3, 5, n_sides=6)
    for cx in (4.8, 7.6):
        sc.sculpt_capsule((cx, 13.0, 1.0), (cx, 17.8, 1.0), 1.65, 1.65, M3, 6, flat_caps=True)
        sc.add_ring_torus((cx, 15.6, 1.0), 1.9, 0.55, M4, 7, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    # Overhanging L-shaped gilded gantry hoist crane arching over the bench!
    gantry = [(-7.8, 12.6, -2.8), (-7.8, 22.8, -2.8), (1.8, 22.8, -0.8)]
    sc.add_spline_tube(gantry, [1.55, 1.45, 1.3], [1.45, 1.35, 1.2], M2, 8, n_rings=14, n_sides=6)
    sc.sculpt_capsule((1.8, 18.8, -0.8), (1.8, 22.8, -0.8), 0.8, 0.8, M4, 9)
    sc.add_faceted_gem((1.8, 17.8, -0.8), (2.3, 2.4, 2.3), M3, 10, n_sides=8)


def _sculpt_helios_furnace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #4 (furnace): Masonry crucible hearth flanked by twin angled golden solar-mirror concentrator wings."""
    # Wide heavy terracotta-stone furnace platform
    sc.add_beveled_box((0.0, 3.6, 0.0), (19.6, 3.6, 12.4), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    # Central iron-and-terracotta smelting crucible chamber with glowing solar magma bowl
    sc.add_beveled_box((0.0, 10.6, 0.0), (10.6, 11.4, 9.6), 1.0, M4, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 10.6, 4.6), (3.8, 4.2, 2.0), M3, 3)
    # Upper chimney crucible pouring golden heat glow
    sc.sculpt_capsule((0.0, 16.0, 0.0), (0.0, 22.6, 0.0), 3.6, 4.4, M4, 4, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.0, 0.0), (3.4, 2.8, 3.4), M3, 5, n_sides=8)
    # Twin bold angled golden solar-mirror concentrator reflector wings focusing sunlight inward!
    for sx in (-1.0, 1.0):
        rm_m = rot_z(sx * 28.0) @ rot_y(sx * -22.0)
        sc.add_beveled_box((sx * 8.4, 14.4, 0.4), (3.2, 13.4, 9.4), 0.55, M2, 6, rot_mat=rm_m, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_capsule((sx * 6.8, 14.4, 1.4), (sx * 2.2, 18.6, 1.4), 0.95, 0.75, M3, 7)


def _sculpt_sandstone_altar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #5 (workbench): Wide four-legged carved sandstone temple altar table with floating violet tablet."""
    rm = rot_y(12.0)
    # 4 sturdy stepped sandstone temple altar legs & carved winged lapis apron beam!
    for sx in (-7.2, 7.2):
        for sz in (-4.0, 4.0):
            sc.add_beveled_box((sx, 6.2, sz), (3.6, 9.2, 3.4), 0.55, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Wide ceremonial carved sandstone altar slab bordered in lapis & gold frieze
    sc.add_beveled_box((0.0, 11.4, 0.0), (20.4, 3.4, 12.2), 0.8, M1, 2, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 10.6, 5.6), (16.4, 2.6, 1.6), 0.4, M2, 3, rot_mat=rm)
    # Twin miniature corner golden obelisk finials framing a levitating glowing violet mirage crystal tablet!
    for sx in (-7.6, 7.6):
        sc.add_beveled_box((sx, 16.0, 0.0), (3.2, 6.8, 3.2), 0.45, M4, 4, rot_mat=rm, top_scale=0.35)
    sc.add_beveled_box((0.0, 18.6, 0.0), (7.4, 7.6, 2.8), 0.7, M3, 5, rot_mat=rot_z(45.0))
    sc.add_ring_torus((0.0, 18.6, 0.0), 5.6, 0.85, M4, 6, rot_mat=rot_x(78.0), n_seg=18, n_sides=6)


def _sculpt_mirage_beacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #6 (torch_brazier): Wide stepped sandstone pedestal & open 4-column Egyptian pavilion tower."""
    # Wide 2-tier stepped sandstone temple base pedestal
    sc.add_beveled_box((0.0, 3.2, 0.0), (17.6, 3.2, 15.2), 0.8, M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.2, 0.0), (14.2, 3.0, 12.2), 0.7, M4, 2)
    # 4 corner fluted Egyptian lotus columns supporting a flared golden cavetto cornice roof!
    for sx in (-5.0, 5.0):
        for sz in (-4.4, 4.4):
            sc.sculpt_capsule((sx, 7.6, sz), (sx, 19.6, sz), 1.55, 1.35, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
            sc.add_ring_torus((sx, 19.0, sz), 1.9, 0.6, M2, 4, rot_mat=rot_x(90.0), n_seg=10, n_sides=6)
    sc.add_beveled_box((0.0, 21.0, 0.0), (15.6, 2.8, 13.6), 0.7, M2, 5, top_scale=1.12)
    sc.add_beveled_box((0.0, 23.6, 0.0), (10.6, 3.0, 9.2), 0.55, M4, 6, top_scale=0.35)
    # Blazing suspended elongated turquoise mirage beacon crystal inside the open columned pavilion!
    sc.add_faceted_gem((0.0, 13.6, 0.0), (4.2, 5.8, 4.2), M3, 7, n_sides=8)


def _sculpt_sundial_relay(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #7 (torch_brazier): Twin-dish solar mirror relay pylon with central spire & opposite receiver dishes."""
    # Stepped octagonal-feel terracotta & bronze relay base pedestal
    sc.add_beveled_box((0.0, 3.2, 0.0), (16.4, 3.6, 11.2), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.8, 0.0), (10.4, 4.0, 8.0), 0.75, M1, 2, top_scale=0.82)
    # Central vertical bronze relay mast + glowing turquoise transmitter spire
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 22.8, 0.0), 2.1, 1.25, M1, 3)
    sc.add_ring_torus((0.0, 15.2, 0.0), 3.6, 0.9, M2, 4, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 0.0), (2.8, 3.2, 2.8), M3, 5, n_sides=8)
    # Twin opposite angled parabolic solar-mirror receiver dishes on horizontal crossbar arms!
    sc.sculpt_capsule((-8.2, 15.2, 0.0), (8.2, 15.2, 0.0), 1.2, 1.2, M2, 6)
    for sx, ang in ((-1.0, 28.0), (1.0, -28.0)):
        sc.add_ring_torus((sx * 8.6, 16.4, 0.6), 4.2, 1.15, M2, 7, rot_mat=rot_y(sx * 36.0) @ rot_z(ang), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 8.4, 16.4, 1.4), (2.4, 2.4, 1.9), M3, 8, n_sides=6)


def _sculpt_canopic_storage_vault(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #8 (wall_pillar): Wide armored lapis-gold temple storage vault with double doors & scarab lock."""
    # Heavy wide stepped temple vault plinth + twin armored vault buttresses
    sc.add_beveled_box((0.0, 3.2, 0.0), (20.0, 3.4, 10.6), 0.75, M2, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (18.6, 15.8, 9.2), 1.1, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Flared Egyptian cavetto cornice roof overhang
    sc.add_beveled_box((0.0, 21.2, 0.0), (20.4, 3.2, 11.2), 0.75, M2, 3, top_scale=1.08)
    # Twin recessed emerald-jade armored vault doors + heavy horizontal golden scarab seal bar!
    for sx in (-4.4, 4.4):
        sc.add_beveled_box((sx, 12.4, 4.4), (7.2, 12.2, 1.8), 0.45, M4, 4, relief=RELIEF_NEMES_STRIPES)
    sc.add_beveled_box((0.0, 12.4, 5.4), (15.4, 2.6, 1.8), 0.45, M2, 5)
    sc.add_faceted_gem((0.0, 12.4, 6.4), (3.2, 3.8, 1.8), M3, 6, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 5.4), (0.0, 18.2, 5.4), 1.0, 1.0, M3, 7)


def _sculpt_solar_battery_pylon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #9 (wall_pillar): Wide trapezoidal temple pylon tower with collector wings & blazing amber conduit."""
    # Wide trapezoidal Egyptian temple pylon pedestal + battered pylon body!
    sc.add_beveled_box((0.0, 3.6, 0.0), (18.4, 3.8, 11.6), 0.8, M4, 1)
    sc.add_beveled_box((0.0, 13.8, 0.0), (14.4, 17.4, 9.4), 1.0, M1, 2, top_scale=0.72, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 23.0, 0.0), (12.6, 2.8, 9.2), 0.65, M2, 3, top_scale=1.10)
    # Twin protruding brass solar-collector side fins jutting left & right!
    for sx in (-1.0, 1.0):
        for sy in (9.6, 16.4):
            sc.add_beveled_box((sx * 8.6, sy, 0.0), (4.6, 3.2, 5.8), 0.55, M2, 4)
    # Vertical recessed blazing sun-amber capacitor energy slit running full height on front!
    sc.sculpt_capsule((0.0, 6.6, 4.8), (0.0, 21.0, 4.8), 1.85, 1.65, M3, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 25.0, 0.0), (3.0, 2.4, 3.0), M3, 6, n_sides=6)


def _sculpt_pharaoh_anvil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #10 (workbench): Heavy double-horned golden-iron royal anvil bolted atop sandstone base with hammer."""
    # Heavy wide stepped sandstone forging plinth
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.8, 4.4, 11.2), 0.8, M4, 1, relief=RELIEF_VORONOI_BASALT)
    # Sculpted dark-steel anvil waist & broad flat golden-rimmed forging face!
    sc.add_beveled_box((0.0, 9.2, 0.0), (11.2, 6.8, 7.6), 0.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 14.8, 0.0), (16.4, 5.4, 8.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 17.6, 0.0), (15.8, 1.8, 8.0), 0.4, M2, 4)
    # Sweeping tapered conical horn jutting boldly to left (-X) + squared heel block to right (+X)!
    sc.sculpt_capsule((-6.4, 15.0, 0.0), (-13.6, 16.0, 0.0), 3.0, 1.05, M2, 5, flat_caps=False)
    sc.add_beveled_box((9.6, 15.6, 0.0), (5.2, 3.8, 6.8), 0.55, M2, 6)
    # Glowing inlaid solar-gold hieroglyph rune strip on anvil waist + golden hammer resting angled atop!
    sc.add_faceted_gem((0.0, 9.4, 4.2), (3.2, 2.2, 1.5), M3, 7, n_sides=6)
    sc.sculpt_capsule((-3.2, 19.6, 0.4), (5.4, 24.4, 0.4), 1.15, 1.15, M4, 8)
    sc.add_beveled_box((5.2, 24.0, 0.4), (3.8, 5.4, 3.6), 0.6, M2, 9, rot_mat=rot_z(-32.0))


# ==============================================================================
# D. 2 BOSS S20 SUMMONS & 8 BESPOKE BOSS S20 AMUN-RA RELIC SCULPTORS
# ==============================================================================

def _sculpt_summon_s20_solar_ankh(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Summon #1: Iconic hammered solar-gold & lapis Royal Ankh Cross with blazing sun-amber loop core."""
    # Tapered royal Egyptian Ankh vertical pillar inlaid with lapis stripes
    sc.add_beveled_box((0.0, 7.6, 0.0), (4.6, 11.4, 3.8), 0.75, M1, 1, relief=RELIEF_NEMES_STRIPES, top_scale=0.78)
    sc.add_beveled_box((0.0, 2.4, 0.0), (6.4, 2.2, 4.6), 0.5, M4, 2)
    # Wide flared winged golden crossbar with lapis border caps
    sc.add_beveled_box((0.0, 13.8, 0.0), (17.6, 3.6, 3.8), 0.75, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.4, 8.4):
        sc.add_beveled_box((sx, 13.8, 0.0), (2.4, 4.4, 4.4), 0.5, M2, 4)
    # Iconic upper elliptical teardrop Ankh loop framing a blazing sun-amber solar disc crystal!
    loop = [
        (0.0, 14.8, 0.0),
        (-4.8, 17.6, 0.0),
        (-5.6, 21.8, 0.0),
        (0.0, 25.0, 0.0),
        (5.6, 21.8, 0.0),
        (4.8, 17.6, 0.0),
        (0.0, 14.8, 0.0),
    ]
    sc.add_spline_tube(loop, [1.8, 1.85, 1.9, 2.0, 1.9, 1.85, 1.8], [1.6, 1.65, 1.7, 1.8, 1.7, 1.65, 1.6], M1, 5, n_rings=24, n_sides=8)
    sc.add_faceted_gem((0.0, 20.0, 0.0), (3.8, 4.4, 2.8), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 13.8, 2.2), (2.4, 2.4, 1.5), M3, 7, n_sides=6)


def _sculpt_summon_s20_pharaoh_scarab(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Summon #2: Heroic Winged Golden Pharaoh Khepri Scarab carrying a blazing turquoise mirage orb."""
    # Sculpted golden-and-jade scarab body at center
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (4.6, 6.2, 4.2), M1, 1, relief=RELIEF_CHITIN)
    sc.sculpt_ellipsoid((0.0, 10.0, 2.2), (3.4, 4.4, 2.4), M4, 2, relief=RELIEF_FLUTED_ARMOR)
    # Curved golden front mandibles cradling a blazing turquoise-cyan Sun-Mirage Orb overhead!
    for sx in (-1.0, 1.0):
        claw = [(sx * 2.8, 15.4, 0.4), (sx * 5.2, 18.6, 0.6), (sx * 3.4, 21.8, 0.6)]
        sc.add_spline_tube(claw, [1.25, 1.15, 0.85], [1.1, 1.0, 0.75], M1, 3, n_rings=10, n_sides=6)
    sc.add_faceted_gem((0.0, 20.6, 0.6), (4.2, 4.2, 3.8), M3, 4, n_sides=8)
    # Broad heroic outstretched 3-tier golden-and-lapis Egyptian falcon wings sweeping high left & right!
    for sx in (-1.0, 1.0):
        for wi, (y0, x1, y1, mid) in enumerate((
            (13.6, 13.2, 19.6, M1),
            (11.0, 12.6, 14.4, M2),
            (8.4, 10.4, 9.6, M1),
        )):
            w_pts = [(sx * 3.6, y0, -0.4), (sx * (x1 * 0.58), (y0 + y1) * 0.5 + 1.2, -0.6), (sx * x1, y1, -0.8)]
            sc.add_spline_tube(w_pts, [2.1, 1.9, 0.9], [1.4, 1.2, 0.65], mid, 5 + wi, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
    # Small lower golden Khepri rear crescent tail
    sc.add_ring_torus((0.0, 4.2, 0.0), 3.4, 0.95, M2, 8, rot_mat=rot_x(76.0), n_seg=14, n_sides=6)


def _sculpt_relic_amunra_sun_crown(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Relic #1: Grand Double-Plume Amun-Ra Pharaoh Crown with sun-disc gem & twin uraeus cobras."""
    rm = rot_x(16.0)
    # Flared royal golden-and-lapis circlet diadem band
    sc.add_ring_torus((0.0, 6.6, 0.0), 8.2, 2.2, M1, 1, rot_mat=rm @ rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_NEMES_STRIPES)
    sc.add_ring_torus((0.0, 8.8, 0.0), 8.0, 1.2, M2, 2, rot_mat=rm @ rot_x(90.0), n_seg=20, n_sides=6)
    # Iconic twin towering striped Amun-Ra vertical solar plumes!
    for sx in (-3.2, 3.2):
        sc.add_beveled_box((sx, 17.6, -0.6), (4.6, 15.2, 2.8), 1.1, M1, 3, relief=RELIEF_FEATHER_BARBS, top_scale=0.82)
        sc.add_beveled_box((sx, 17.6, 0.6), (2.4, 12.6, 1.8), 0.5, M4, 4, relief=RELIEF_NEMES_STRIPES)
    # Blazing sun-amber solar disc hovering proudly in front of the twin plumes!
    sc.sculpt_ellipsoid((0.0, 15.6, 2.6), (4.6, 4.6, 2.6), M3, 5)
    sc.add_ring_torus((0.0, 15.6, 2.4), 4.8, 0.95, M1, 6, n_seg=18, n_sides=6)
    # Twin flaring golden uraeus cobras guarding left & right of the circlet
    for sx in (-1.0, 1.0):
        cobra = [(sx * 6.8, 8.2, 4.2), (sx * 8.6, 12.6, 4.6), (sx * 6.8, 15.6, 5.4)]
        sc.add_spline_tube(cobra, [1.4, 1.65, 1.0], [1.2, 1.35, 0.85], M2, 7, n_rings=10, n_sides=6)


def _sculpt_relic_obelisk_capstone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Relic #2: Monumental solid-gold & dark-obsidian stepped Pyramidion Capstone on sandstone plinth."""
    # Carved sandstone temple plinth ring at base
    sc.add_beveled_box((0.0, 3.4, 0.0), (18.4, 3.4, 15.8), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    # Dark obsidian lower pyramidion step + blazing solid solar-gold upper pyramid capstone!
    sc.add_beveled_box((0.0, 8.0, 0.0), (16.4, 6.2, 14.2), 0.9, M2, 2, top_scale=0.72, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 16.4, 0.0), (12.0, 11.4, 10.6), 0.85, M1, 3, top_scale=0.14, relief=RELIEF_NEMES_STRIPES)
    # Glowing solar-gold energy collar & crystal sun-apex blazing at the pyramidion tip!
    sc.add_beveled_box((0.0, 11.0, 0.0), (13.4, 1.8, 11.8), 0.45, M3, 4)
    sc.add_faceted_gem((0.0, 16.2, 5.0), (2.8, 3.4, 1.8), M3, 5, n_sides=4)
    sc.add_crystal_prism((0.0, 21.4, 0.0), (0.0, 1.0, 0.0), 4.4, 2.2, M3, 6, n_sides=4)


def _sculpt_relic_scarab_royal_seal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Relic #3: Vertical oval cartouche-shaped royal pharaoh signet seal plaque in gold, carnelian & turquoise."""
    # Horizontal royal knotted-rope base bar closing the bottom of the Egyptian Cartouche!
    sc.add_beveled_box((0.0, 3.6, 0.0), (15.4, 3.0, 5.0), 0.7, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Elongated vertical oval hammered-gold Cartouche rope ring enclosing a carnelian-crimson tablet!
    ring = [
        (0.0, 5.0, 0.0), (-6.8, 8.2, 0.0), (-7.2, 14.6, 0.0), (-5.4, 21.0, 0.0),
        (0.0, 23.6, 0.0), (5.4, 21.0, 0.0), (7.2, 14.6, 0.0), (6.8, 8.2, 0.0), (0.0, 5.0, 0.0),
    ]
    sc.add_spline_tube(ring, [1.85] * 9, [1.65] * 9, M1, 2, relief=RELIEF_SCALES, n_rings=28, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 14.2, -0.4), (6.2, 8.6, 2.6), M2, 3, relief=RELIEF_BROCADE)
    # Embossed glowing turquoise royal scarab emblem & lapis hieroglyph bars inside the cartouche!
    sc.add_faceted_gem((0.0, 16.4, 2.2), (3.6, 4.4, 2.0), M3, 4, n_sides=6)
    sc.add_beveled_box((0.0, 9.6, 2.0), (7.2, 2.2, 1.6), 0.4, M4, 5)
    sc.add_faceted_gem((0.0, 9.6, 3.0), (2.4, 1.4, 1.2), M3, 6, n_sides=4)


def _sculpt_relic_eye_of_ra_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Relic #4: Carved lapis-and-gold architectural relief stele of the iconic Egyptian Wedjat Eye of Ra."""
    rm = rot_y(-12.0)
    # Heavy chamfered horizontal sandstone-lapis relief stele plaque
    sc.add_beveled_box((0.0, 12.6, -1.6), (19.6, 15.8, 3.8), 1.0, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 3.6, -1.2), (17.6, 2.8, 5.2), 0.6, M4, 2, rot_mat=rm)
    # Sweeping golden upper eyebrow arch!
    brow = [(-8.2, 17.0, 1.4), (-2.4, 20.0, 1.8), (4.0, 19.6, 1.8), (8.6, 17.6, 1.4)]
    sc.add_spline_tube(brow, [1.2, 1.55, 1.5, 1.15], [1.0, 1.3, 1.25, 0.95], M2, 3, n_rings=14, n_sides=6)
    # Iconic almond-shaped golden Eye of Ra outline + blazing sun-amber solar iris crystal!
    upper = [(-7.4, 13.6, 1.6), (-1.4, 16.8, 2.0), (4.6, 15.6, 2.0), (8.2, 13.8, 1.6)]
    lower = [(-7.4, 13.6, 1.6), (-1.4, 10.6, 2.0), (4.6, 11.4, 2.0), (8.2, 13.8, 1.6)]
    sc.add_spline_tube(upper, [1.0, 1.35, 1.3, 1.0], [0.9, 1.2, 1.15, 0.9], M2, 4, n_rings=12, n_sides=6)
    sc.add_spline_tube(lower, [1.0, 1.25, 1.2, 1.0], [0.9, 1.1, 1.05, 0.9], M2, 5, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.4, 13.8, 2.4), (3.4, 3.2, 2.0), M3, 6, n_sides=8)
    # Signature Egyptian Wedjat vertical tear-drop falcon cheek mark & curling spiral beneath!
    sc.sculpt_capsule((0.2, 10.8, 1.8), (0.2, 5.8, 1.8), 1.15, 0.85, M2, 7)
    spiral = [(2.6, 10.6, 1.8), (6.2, 8.2, 1.8), (7.6, 5.8, 1.8), (4.8, 5.4, 1.8)]
    sc.add_spline_tube(spiral, [1.05, 1.0, 0.9, 0.8], [0.9, 0.85, 0.75, 0.7], M2, 8, n_rings=10, n_sides=6)


def _sculpt_relic_solar_chariot_wheel(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Relic #5: Ornate 6-spoke bronze-and-gold royal war-chariot wheel with scythe flanges & turquoise hub."""
    # Heavy royal chariot felloe wheel rim with bold projecting scythe-flanges!
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.2, 1.75, M1, 1, n_seg=24, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.0, 0.0), 6.8, 0.95, M2, 2, n_seg=20, n_sides=6)
    # 6 crisp golden-bronze radial chariot spokes + 6 curved war-scythe sun-blades sweeping off the rim!
    for si in range(6):
        sa = si * math.tau / 6.0
        ca, sa_s = math.cos(sa), math.sin(sa)
        sc.sculpt_capsule((0.0, 13.0, 0.0), (ca * 8.0, 13.0 + sa_s * 8.0, 0.0), 1.15, 0.95, M2, 3)
        # Curved sweeping golden war-chariot scythe fin on outer tire!
        blade = [
            (ca * 8.8, 13.0 + sa_s * 8.8, 0.0),
            (math.cos(sa + 0.24) * 11.4, 13.0 + math.sin(sa + 0.24) * 11.4, 0.0),
        ]
        sc.sculpt_capsule(blade[0], blade[1], 1.5, 0.65, M1 if si % 2 == 0 else M4, 4, flat_caps=False)
    # Deep crimson-gold royal axle boss & blazing turquoise hub gem
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (3.8, 3.8, 4.2), M4, 5)
    sc.add_faceted_gem((0.0, 13.0, 3.2), (2.7, 2.7, 2.0), M3, 6, n_sides=6)


def _sculpt_relic_mirage_sphinx_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Relic #6: Recumbent golden-sandstone Sphinx idol in 3/4 side profile on stone plinth with Nemes headdress."""
    # Beveled desert sandstone temple statue plinth
    sc.add_beveled_box((0.0, 3.2, 0.0), (20.4, 3.2, 10.6), 0.75, M1, 1, relief=RELIEF_VORONOI_BASALT)
    # Outstretched front lion paws reaching proudly to +X!
    for sz in (-2.6, 2.6):
        sc.sculpt_capsule((1.6, 5.6, sz), (8.8, 5.4, sz), 1.8, 1.55, M1, 2, flat_caps=True)
        sc.sculpt_ellipsoid((9.2, 5.2, sz), (1.9, 1.3, 1.7), M2, 3)
    # Recumbent sandstone lion body & arched haunches resting at -X
    sc.sculpt_ellipsoid((-3.8, 8.6, 0.0), (6.4, 4.4, 4.4), M1, 4, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((1.2, 9.6, 0.0), (4.2, 4.8, 4.2), M1, 5)
    # Regal golden-and-lapis Nemes pharaoh striped headdress flaring around the sculpted face!
    sc.add_beveled_box((2.4, 16.4, 0.0), (8.2, 9.2, 7.6), 1.3, M2, 6, relief=RELIEF_NEMES_STRIPES, top_scale=0.82)
    sc.sculpt_ellipsoid((4.8, 16.8, 0.0), (3.8, 4.0, 3.4), M1, 7)
    # Royal lapis pharaoh beard & blazing violet-mirage forehead uraeus gem + glowing eyes!
    sc.sculpt_capsule((6.8, 13.6, 0.0), (7.6, 10.2, 0.0), 1.15, 0.85, M4, 8)
    sc.add_faceted_gem((7.4, 19.6, 0.0), (2.2, 2.6, 2.2), M3, 9, n_sides=6)
    for sz in (-1.5, 1.5):
        sc.add_faceted_gem((7.8, 17.2, sz), (1.3, 1.2, 1.2), M3, 10, n_sides=6)


def _sculpt_relic_desert_sundial_disc(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Relic #7: Stepped bronze-lapis astronomical shadow-clock plinth with bold sweeping triangular gold gnomon."""
    rm = rot_x(24.0) @ rot_y(-14.0)
    # Stepped rectangular-octagonal bronze & royal-lapis astronomical dial plinth (NEVER a flat disc!)
    sc.add_beveled_box((0.0, 4.8, 0.0), (19.6, 4.2, 13.4), 0.9, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 8.0, -0.4), (15.8, 3.2, 10.6), 0.75, M2, 2, rot_mat=rm)
    # Carved golden semicircular hour-marker arc framing the rear rim
    sc.add_ring_torus((0.0, 9.8, -0.4), 7.8, 1.35, M4, 3, rot_mat=rm @ rot_x(90.0), arc_rad=math.pi, start_rad=0.0, n_seg=16, n_sides=6)
    # Broad swept right-triangular golden gnomon fin oriented proudly in the X-Y plane (unmistakable sundial blade!)
    sc.add_beveled_box((-0.8, 15.6, 0.4), (11.2, 12.2, 2.8), 0.55, M4, 4, rot_mat=rot_z(16.0), top_scale=0.14, relief=RELIEF_NEMES_STRIPES)
    sc.sculpt_capsule((5.6, 10.2, 0.6), (-3.8, 22.8, 0.6), 1.45, 0.95, M1, 5)
    # Blazing solar-gold meridian crystal beam & glowing hour markers gleaming across the stepped dial!
    sc.sculpt_capsule((-2.4, 10.6, 1.0), (6.4, 9.8, 4.6), 1.15, 0.95, M3, 6)
    sc.add_faceted_gem((-3.8, 23.2, 0.6), (2.6, 2.8, 2.4), M3, 7, n_sides=6)
    for sx in (-6.0, 6.0):
        sc.add_faceted_gem((sx, 10.6, 3.4), (1.8, 1.6, 1.8), M3, 8, n_sides=4)


def _sculpt_relic_pharaoh_canopic_urn(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S20 Relic #8: Chunky tapered alabaster-and-gold ritual Canopic Urn crowned by tall-eared Anubis jackal lid."""
    # Chunky tapered royal alabaster-ivory Egyptian canopic jar body banded with wide lapis & gold collars!
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 14.4, 0.0), 5.6, 7.6, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry, rrad, mid in ((4.2, 6.1, M2), (10.0, 7.2, M4), (14.4, 7.8, M2)):
        sc.add_ring_torus((0.0, ry, 0.0), rrad, 1.15, mid, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing turquoise ritual cartouche seal inset on front of the canopic urn
    sc.add_faceted_gem((0.0, 9.0, 6.9), (3.0, 4.0, 1.9), M3, 3, n_sides=6)
    # Sculpted dark-obsidian & gold Anubis jackal-head lid with elongated snout & twin tall pointed upright ears!
    sc.sculpt_ellipsoid((0.0, 17.8, -0.4), (4.8, 4.0, 4.8), M5, 4)
    sc.sculpt_capsule((0.0, 17.4, 1.8), (0.0, 16.4, 7.8), 2.5, 1.5, M5, 5, flat_caps=True)
    for sx in (-2.8, 2.8):
        # Tall iconic upright jackal ears rising crisply above the jackal head!
        sc.add_crystal_prism((sx, 19.6, -1.2), (sx * 0.08, 0.99, -0.06), 7.2, 1.85, M5, 6, n_sides=4, tip_frac=0.50)
        sc.add_crystal_prism((sx, 20.0, -0.4), (sx * 0.08, 0.99, -0.06), 5.2, 1.15, M2, 7, n_sides=4, tip_frac=0.50)
        # Blazing glowing turquoise jackal eyes!
        sc.add_faceted_gem((sx * 0.95, 18.6, 3.6), (1.45, 1.25, 1.25), M3, 8, n_sides=6)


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
# 64 UNIQUE BATCH 07 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 SOLAR PYRAMID & GOLDEN MIRAGE MATERIALS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 07 MATERIALS (B07_SHARED_MATS — strictly pre-B07!)
    # --------------------------------------------------------------------------
    {
        "id": "mat_solar_brass_ingot",
        "name": "Thỏi Đồng Thái Dương",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Thỏi hợp kim đồng thau tinh luyện cùng tinh thể thái dương rực sáng ánh vàng sa mạc — Vật liệu nền tảng rèn vũ khí kim tự tháp, bánh đà và lò nung.",
        "sculpt": _fn_sculpt(
            _sculpt_solar_brass_ingot, {1: "solar_gold", 2: "brass", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_sandstone_runestone",
        "name": "Đá Khắc Cổ Ngữ Sa Mạc",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Phiến sa thạch vàng vát cạnh nạm đai đồng chạm khắc cổ ngữ Ankh phát sáng ngọc lam dùng ghép khối dẫn quang, khung đỉnh tháp và cửa chớp gương.",
        "sculpt": _fn_sculpt(
            _sculpt_sandstone_runestone, {1: "potato_gold", 2: "bronze", 3: "cyan_core", 4: "terracotta_brick"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_helios_mirror_prism",
        "name": "Lăng Kính Gương Thái Dương",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Cụm lăng kính Fresnel tam giác phân tầng đặt trong khung gương đồng nghiêng hội tụ tia nắng gay gắt cho cánh phản quang, thanh khúc xạ và Thập Tự Ankh.",
        "sculpt": _fn_sculpt(
            _sculpt_helios_mirror_prism, {1: "brass", 2: "silver", 3: "gold_core", 4: "chrono_navy"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_scarab_clockwork_core",
        "name": "Lõi Bọ Hung Cơ Khí",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Cơ cấu bọ hung vàng-lam mở cánh giáp để lộ trục bánh răng đồng và lõi tinh thể ngọc lam điều khiển cụm bánh răng kép, bánh đà và Bọ Hung Vàng Triệu Hồi.",
        "sculpt": _fn_sculpt(
            _sculpt_scarab_clockwork_core, {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "bronze"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_amber_sun_capacitor",
        "name": "Tụ Điện Hổ Phách Mặt Trời",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Khối tụ điện khung đồng xanh gồm ba ống thủy tinh hổ phách xếp song song tích trữ nhiệt năng thái dương cho ống ngưng tụ, bộ hồi chuyển và trụ tích điện.",
        "sculpt": _fn_sculpt(
            _sculpt_amber_sun_capacitor, {1: "brass", 2: "chrono_navy", 3: "flame_core", 4: "copper"},
            emissive={3: EMI_SUN_AMBER}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_obelisk_circuit_tablet",
        "name": "Phiến Mạch Tháp Cổ Tự",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Bo mạch đá lam đỉnh tháp viền vàng ròng khắc đường mạch cổ tự phát quang ngọc lam chuyên điều phối thẻ đục lỗ, khối dẫn quang và sơ đồ trận ảo ảnh.",
        "sculpt": _fn_sculpt(
            _sculpt_obelisk_circuit_tablet, {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "obsidian"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_pharaoh_gold_foil",
        "name": "Lá Vàng Vương Triều Pharaoh",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Những lớp lá vàng ròng dát mỏng dập ấn vương triều Pharaoh uốn lượn sáng chói dùng dát cánh gương, khung đỉnh tháp, đe rèn hoàng kim và Thập Tự Ankh.",
        "sculpt": _fn_sculpt(
            _sculpt_pharaoh_gold_foil, {1: "solar_gold", 2: "chrono_navy", 3: "gold_core", 4: "terracotta_brick"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_mirage_quartz_lens",
        "name": "Thấu Kính Thạch Anh Ảo Ảnh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.50, 1.0],
        "desc": "Ống lăng kính lục giác đồng thau gắn chóp thạch anh tím khúc xạ ánh sáng sa mạc dùng chế thanh khúc xạ ảo ảnh, ống ngưng tụ ốc đảo và bình ma năng.",
        "sculpt": _fn_sculpt(
            _sculpt_mirage_quartz_lens, {1: "brass", 2: "silver", 3: "void_core", 4: "chrono_navy"},
            emissive={3: EMI_MIRAGE_VIOLET}, yaw=-18.0, pitch=14.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS S20 DROP MATERIALS (Amun-Ra — optional non-blocking recipes!)
    {
        "id": "mat_amunra_sunstone_shard",
        "name": "Mảnh Thái Dương Thạch Amun-Ra",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Cụm tinh thể thái dương thạch cam rực nứt vỡ từ nền sa thạch rớt từ Cự Tháp Thái Dương Amun-Ra (S20) — Tinh luyện Lò Nung Helios và Bình Bùng Nổ Amun-Ra.",
        "sculpt": _fn_sculpt(
            _sculpt_amunra_sunstone_shard, {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "obsidian"},
            emissive={3: EMI_SUN_AMBER}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_pharaoh_scarab_shell",
        "name": "Vỏ Giáp Bọ Hung Amun-Ra",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Phiến mai giáp bọ hung ngọc bích nẹp gân vàng đính đinh ngọc lam rớt từ Cự Tháp Thái Dương Amun-Ra (S20) — Chế Tủ Kho Canopic và Bình Thiết Giáp Mai Bọ Hung.",
        "sculpt": _fn_sculpt(
            _sculpt_pharaoh_scarab_shell, {1: "jade", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_mirage_sand_glass",
        "name": "Thủy Tinh Cát Ảo Ảnh Amun-Ra",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.50, 1.0],
        "desc": "Nhánh thủy tinh cát sét đánh kết tinh ánh tím ảo ảnh rớt từ Cự Tháp Thái Dương Amun-Ra (S20) — Chế Bàn Thờ Sa Thạch và Bình Lăng Kính Tụ Quang Ảo Ảnh.",
        "sculpt": _fn_sculpt(
            _sculpt_mirage_sand_glass, {1: "potato_gold", 2: "gold", 3: "void_core", 4: "aether_violet"},
            emissive={3: EMI_MIRAGE_VIOLET}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_obelisk_solar_filament",
        "name": "Sợi Quang Tháp Thái Dương Amun-Ra",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Cuộn sợi quang thái dương vàng rực quấn trên ống đá hắc diện nắp hồng ngọc rớt từ Amun-Ra (S20) — Lắp Trụ Tích Điện Thái Dương và Bình Thợ Săn Hoàng Hôn.",
        "sculpt": _fn_sculpt(
            _sculpt_obelisk_solar_filament, {1: "obsidian", 2: "brass", 3: "gold_core", 4: "crimson_metal"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=20.0, pitch=16.0,
        ),
    },

    #    #13..#28 = 16 CRAFTED ADVANCED DESERT SOLAR-TECH MATERIALS (0 dead-ends, incl. 3 blueprints!)
    {
        "id": "mat_heliostat_shutter_hatch",
        "name": "Cửa Chớp Gương Heliostat",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Khung cửa chớp vuông bằng đồng cổ mở rộng đôi cánh lá vàng để lộ buồng thu nhiệt cam rực dùng lắp Lò Nung Helios, Trạm Đồng Hồ Mặt Trời và bình thợ săn.",
        "sculpt": _fn_sculpt(
            _sculpt_heliostat_shutter_hatch, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "potato_gold"},
            emissive={3: EMI_SUN_AMBER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_desert_flywheel_rotor",
        "name": "Bánh Đà Cân Bằng Cát Vàng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Bánh đà đồng thau quay quanh trục thép ngang đặt trên giá đỡ chữ U sa thạch dùng tích trữ động năng cho Bàn Lắp Ráp Bọ Hung và Ống Tiêm Ép Xung Thái Dương.",
        "sculpt": _fn_sculpt(
            _sculpt_desert_flywheel_rotor, {1: "brass", 2: "silver", 3: "cyan_core", 4: "terracotta_brick"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=-26.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_sand_hydraulic_ram",
        "name": "Xi-Lanh Cát Áp Suất Cao",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Xi-lanh nén áp lực cát vàng bọc gân tản nhiệt đất nung có đầu khớp chốt bạc dùng tạo lực đẩy cho Bàn Lắp Ráp Bọ Hung, ống tiêm tái tạo và ống tiêm ép xung.",
        "sculpt": _fn_sculpt(
            _sculpt_sand_hydraulic_ram, {1: "brass", 2: "terracotta_brick", 3: "flame_core", 4: "silver"},
            emissive={3: EMI_SUN_AMBER}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_scarab_gear_train",
        "name": "Cụm Bánh Răng Bọ Hung Kép",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Cặp bánh răng vàng-lam ăn khớp lệch tâm trên bản đỡ đồng thau truyền mô-men chính xác cho Bộ Hồi Chuyển Đồng Hồ Mặt Trời, đồ án bọ hung và ống tiêm ép xung.",
        "sculpt": _fn_sculpt(
            _sculpt_scarab_gear_train, {1: "solar_gold", 2: "chrono_navy", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_solar_mirror_vane",
        "name": "Cánh Phản Quang Thái Dương",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Cụm ba cánh gương hình thang viền vàng gắn trụ xoay đồng cổ điều hướng chùm nắng sa mạc cho Bộ Hồi Chuyển, Lò Nung Helios và Ống Tiêm Siêu Tốc Bọ Hung.",
        "sculpt": _fn_sculpt(
            _sculpt_solar_mirror_vane, {1: "gold", 2: "bronze", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_pyramid_capstone_frame",
        "name": "Khung Đỉnh Tháp Đúc Đồng",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Bộ khung sườn chóp tứ diện đúc đồng vàng ôm gọn tinh thể thái dương ở tâm dùng dựng Lò Rèn Cự Tháp, cuộn bản vẽ lò và Bình Hộ Thuẫn Cự Tháp.",
        "sculpt": _fn_sculpt(
            _sculpt_pyramid_capstone_frame, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "potato_gold"},
            emissive={3: EMI_SUN_AMBER}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_oasis_condenser_coil",
        "name": "Ống Ngưng Tụ Sương Ốc Đảo",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.40, 1.0, 0.62],
        "desc": "Nồi chưng cất đồng đỏ gắn vòi xoắn chắt lọc giọt sương ngọc bích giữa sa mạc làm nền pha chế lưới lọc Canopic, bình sinh lực, bình ma năng và bát song dược.",
        "sculpt": _fn_sculpt(
            _sculpt_oasis_condenser_coil, {1: "copper", 2: "glass_ice", 3: "lime_core", 4: "brass"},
            emissive={3: EMI_OASIS_EMERALD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_hieroglyph_punch_card",
        "name": "Thẻ Đục Lỗ Cổ Tự Kim Loại",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Tấm thẻ đục lỗ đồng thau nẹp rãnh vàng lưu trữ lệnh vận hành cổ tự phát sáng ngọc lam dùng chế tạo Ống Đồ Án Bọ Hung và Bàn Thiết Kế Kim Tự Tháp.",
        "sculpt": _fn_sculpt(
            _sculpt_hieroglyph_punch_card, {1: "brass", 2: "chrono_navy", 3: "cyan_core", 4: "gold"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_solar_furnace_grate",
        "name": "Vỉ Lửa Lò Nung Thái Dương",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Cửa vỉ sắt năm thanh đúc khung đất nung-đồng thau chắn ngọn lửa thái dương hừng hực dùng chế Lò Rèn Cự Tháp, cuộn bản vẽ lò và Bình Cuồng Nộ Bão Cát Lửa.",
        "sculpt": _fn_sculpt(
            _sculpt_solar_furnace_grate, {1: "terracotta_brick", 2: "bronze", 3: "flame_core", 4: "dark_steel"},
            emissive={3: EMI_SUN_AMBER}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_mirage_refractor_bar",
        "name": "Thanh Khúc Xạ Lăng Kính Ảo Ảnh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.50, 1.0],
        "desc": "Thanh quang học vàng-lam gắn ba lăng kính thạch anh tím thẳng hàng bẻ cong tia sáng cho sơ đồ trận ảo ảnh, Tháp Đèn Hiệu, Bình Tụ Quang và Huyết Thanh Nhân Sư.",
        "sculpt": _fn_sculpt(
            _sculpt_mirage_refractor_bar, {1: "gold", 2: "silver", 3: "void_core", 4: "chrono_navy"},
            emissive={3: EMI_MIRAGE_VIOLET}, yaw=18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_canopic_filter_sieve",
        "name": "Lưới Lọc Thảo Dược Bình Canopic",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.40, 1.0, 0.62],
        "desc": "Khay rây thảo dược hình vuông viền đồng hai quai nạm tinh thể nhựa xanh ốc đảo dùng tinh lọc Ống Ma Lực Ốc Đảo, Bình Bầu Dòng Chảy và Tủ Kho Canopic.",
        "sculpt": _fn_sculpt(
            _sculpt_canopic_filter_sieve, {1: "bronze", 2: "jade", 3: "lime_core", 4: "solar_gold"},
            emissive={3: EMI_OASIS_EMERALD}, yaw=-16.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_sun_dial_escapement",
        "name": "Bộ Hồi Chuyển Đồng Hồ Mặt Trời",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.86],
        "desc": "Càng hồi chuyển đồng hình trăng khuyết gài bánh cóc hắc diện nạm hồng ngọc giữ nhịp thời gian chính xác cho Trạm Đồng Hồ Mặt Trời, Ống Tiêm Siêu Tốc và Huyết Thanh Nhân Sư.",
        "sculpt": _fn_sculpt(
            _sculpt_sun_dial_escapement, {1: "brass", 2: "gold", 3: "magenta_core", 4: "obsidian"},
            emissive={3: EMI_SCARAB_MAGENTA}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_sandstone_conduit_block",
        "name": "Khối Ống Dẫn Quang Sa Thạch",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Khối đá sa thạch chữ T viền vàng khoét rãnh dẫn quang ngọc lam chuyên dùng dựng Bàn Thờ Sa Thạch, Tủ Kho Canopic, Giá Kép Song Dược và Bình Hộ Thuẫn.",
        "sculpt": _fn_sculpt(
            _sculpt_sandstone_conduit_block, {1: "potato_gold", 2: "gold", 3: "cyan_core", 4: "terracotta_brick"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blueprint_pyramid_forge",
        "name": "Cuộn Papyrus Bản Vẽ Lò Kim Tự Tháp",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Cuộn giấy cói papyrus căng trên cặp trục lam-vàng vẽ nổi sơ đồ kim tự tháp phát quang hướng dẫn xây dựng Lò Rèn Cự Tháp và Bàn Thiết Kế Kim Tự Tháp.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_pyramid_forge, {1: "parchment", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_blueprint_scarab_assembly",
        "name": "Ống Đựng Đồ Án Bọ Hung Cơ Khí",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Ống lục giác màu lam vương triều bịt nắp vàng niêm phong ấn bọ hung ngọc lam chứa hồ sơ kỹ thuật lắp dựng Bàn Lắp Ráp Bọ Hung và Đe Rèn Hoàng Kim Pharaoh.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_scarab_assembly, {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "bronze"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=20.0, pitch=14.0, tilt=-32.0,
        ),
    },
    {
        "id": "mat_blueprint_mirage_array",
        "name": "Phiến Đá Sơ Đồ Trận Ảo Ảnh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.50, 1.0],
        "desc": "Cặp phiến sa thạch gập bản lề hắc diện phóng hình chiếu tam giác quang phổ tím hướng dẫn dựng Bàn Thờ Sa Thạch và Tháp Đèn Hiệu Ảo Ảnh Cát Vàng.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_mirage_array, {1: "potato_gold", 2: "brass", 3: "void_core", 4: "obsidian"},
            emissive={3: EMI_MIRAGE_VIOLET}, yaw=-16.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, SOLAR STIMPACKS & DESERT ELIXIRS (kind: "consumable")
    #    #29..#34 = 2 HP + 2 MP + 2 Dual HP+MP vessels (dual crimson+cyan EMI!)
    #    #35..#44 = 10 Combat Stimpacks/Elixirs (100% player_2d3d.gd parity, 255..310s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_carnelian_hp_flask",
        "name": "Bình Sinh Lực Hồng Ngọc Sa Mạc",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 195,
        "glow": [1.0, 0.32, 0.44],
        "desc": "Hồi ngay 195 Máu — Bình giọt lệ cổ hẹp nút bần bọc nan đồng chứa tinh dịch hồng ngọc sa mạc khôi phục sinh lực nhanh chóng.",
        "sculpt": _fn_sculpt(
            _sculpt_carnelian_hp_flask, {1: "brass", 2: "oak_wood", 3: "potion_crimson", 4: "glass_ice"},
            emissive={3: EMI_CARNELIAN_CRIMSON}, spec_mats={1, 4}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_scarab_hp_injector",
        "name": "Ống Tiêm Tái Tạo Bọ Hung Đỏ",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 250,
        "glow": [1.0, 0.32, 0.44],
        "desc": "Hồi ngay 250 Máu — Ống tiêm cơ khí cánh bọ hung vàng ròng bơm trực tiếp huyết thanh tái tạo tế bào cấp tốc giữa chiến trường cát bỏng.",
        "sculpt": _fn_sculpt(
            _sculpt_scarab_hp_injector, {1: "solar_gold", 2: "bronze", 3: "crimson_core", 4: "silver"},
            emissive={3: EMI_CARNELIAN_CRIMSON}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_lapis_mp_decanter",
        "name": "Bình Ma Năng Lam Ngọc Lapis",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 180,
        "glow": [0.36, 0.72, 1.0],
        "desc": "Hồi ngay 180 Mana — Bình lục giác cổ dài nút bần chứa dịch lam ngọc Lapis cô đặc nạp đầy ma năng tức thì cho kỹ sư và pháp sư.",
        "sculpt": _fn_sculpt(
            _sculpt_lapis_mp_decanter, {1: "gold", 2: "oak_wood", 3: "potion_sapphire", 4: "chrono_navy"},
            emissive={3: EMI_LAPIS_SAPPHIRE}, spec_mats={1, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_oasis_mp_ampoule",
        "name": "Ống Tinh Chất Ma Lực Ốc Đảo",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 230,
        "glow": [0.34, 0.96, 1.0],
        "desc": "Hồi ngay 230 Mana — Ống thủy tinh đồng hồ cát bọc lồng đồng cổ nút bần chứa tinh chất ốc đảo thanh khiết tiếp sức thi triển kỹ năng liên hồi.",
        "sculpt": _fn_sculpt(
            _sculpt_oasis_mp_ampoule, {1: "brass", 2: "oak_wood", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, spec_mats={1, 4}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_obelisk_vials",
        "name": "Giá Kép Song Dược Cự Tháp",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 200,
        "mana": 185,
        "glow": [0.68, 0.64, 1.0],
        "desc": "Hồi ngay 200 Máu & 185 Mana — Giá vàng đặt đôi ống thủy tinh cổ hẹp nút bần hòa quyện song dược đỏ tái sinh và lam ngọc hồi ma năng.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_obelisk_vials, {1: "solar_gold", 2: "crimson_core", 3: "cyan_core", 4: "oak_wood"},
            emissive={2: EMI_CARNELIAN_CRIMSON, 3: EMI_MIRAGE_TURQUOISE}, spec_mats={1}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_pharaoh_bowl",
        "name": "Bát Song Dược Hoàng Kim Pharaoh",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 255,
        "mana": 230,
        "glow": [0.76, 0.64, 0.96],
        "desc": "Hồi ngay 255 Máu & 230 Mana — Bát hoàng kim thấp rộng hai quai hoa sen viền lam ngọc đầy ắp song mật đỏ-lam hồi phục đỉnh cao cả máu lẫn mana.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_pharaoh_bowl, {1: "solar_gold", 2: "chrono_navy", 3: "cyan_core", 4: "crimson_core", 5: "ivory_bone"},
            emissive={3: EMI_MIRAGE_TURQUOISE, 4: EMI_CARNELIAN_CRIMSON}, spec_mats={1, 2}, yaw=18.0, pitch=18.0,
        ),
    },
    {
        "id": "cons_stim_solar_overdrive",
        "name": "Ống Tiêm Ép Xung Thái Dương",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 275.0,
        "mana": 70,
        "glow": [1.0, 0.86, 0.30],
        "desc": "Hồi 70 Mana và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Ô Tháp pháo trong 275 giây) đẩy giàn pháo thái dương vượt ngưỡng công suất!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_solar_overdrive, {1: "brass", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_amunra_surge",
        "name": "Bình Cổ Hẹp Bùng Nổ Amun-Ra",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 310.0,
        "heal": 95,
        "glow": [1.0, 0.64, 0.24],
        "desc": "Hồi 95 Máu và kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 Máu/giây trong 310 giây) — Tinh luyện từ Mảnh Thái Dương Thạch Cự Tháp Amun-Ra!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_amunra_surge, {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "oak_wood"},
            emissive={3: EMI_SUN_AMBER}, spec_mats={2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_obelisk_ward",
        "name": "Bình Hộ Thuẫn Cự Tháp Sa Thạch",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 295.0,
        "glow": [0.34, 0.96, 1.0],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 295 giây) từ bình dẹt sa thạch đai đồng cổ nút bần kiên cố!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_obelisk_ward, {1: "potato_gold", 2: "bronze", 3: "cyan_core", 4: "solar_gold", 5: "oak_wood"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, spec_mats={2, 4}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_mirage_focus",
        "name": "Bình Lăng Kính Tụ Quang Ảo Ảnh",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 305.0,
        "glow": [0.80, 0.50, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 Mana/giây và giảm 16% tiêu hao Mana trong 305 giây) — Chưng cất từ Thủy Tinh Cát Ảo Ảnh Cự Tháp Amun-Ra!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_mirage_focus, {1: "gold", 2: "glass_ice", 3: "void_core", 4: "chrono_navy"},
            emissive={3: EMI_MIRAGE_VIOLET}, spec_mats={1, 2}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_scarab_haste",
        "name": "Ống Tiêm Siêu Tốc Bọ Hung",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 265.0,
        "glow": [0.40, 1.0, 0.62],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 265 giây) bơm dầu tinh luyện ốc đảo thúc đẩy phản xạ cơ khí thần tốc!",
        "sculpt": _fn_sculpt(
            _sculpt_stim_scarab_haste, {1: "silver", 2: "jade", 3: "lime_core", 4: "brass"},
            emissive={3: EMI_OASIS_EMERALD}, yaw=-22.0, pitch=14.0, tilt=-38.0,
        ),
    },
    {
        "id": "cons_elixir_oasis_aether",
        "name": "Bình Bầu Dòng Chảy Ốc Đảo",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 285.0,
        "mana": 85,
        "glow": [0.34, 0.96, 1.0],
        "desc": "Hồi 85 Mana và kích hoạt Dòng Chảy Aether (+8 Mana/giây và giảm 20% tiêu hao Mana trong 285 giây) dẫn dòng ma lực thanh mát từ mạch ngầm ốc đảo!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_oasis_aether, {1: "brass", 2: "oak_wood", 3: "cyan_core", 4: "chrono_teal"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, spec_mats={1}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_sphinx_instinct",
        "name": "Huyết Thanh Bản Năng Nhân Sư",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 270.0,
        "glow": [0.98, 0.44, 0.86],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 270 giây) đánh thức nhãn lực sắc bén của tượng Nhân Sư xuyên màn bão cát!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_sphinx_instinct, {1: "bronze", 2: "oak_wood", 3: "magenta_core", 4: "glass_ice"},
            emissive={3: EMI_SCARAB_MAGENTA}, spec_mats={1, 4}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_dusk_hunter",
        "name": "Bình Kim Cương Thợ Săn Hoàng Hôn",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 300.0,
        "glow": [0.80, 0.50, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Không (+30% Sát thương và +18% Chí mạng trong 300 giây) — Tinh chế từ Sợi Quang Tháp Thái Dương Amun-Ra S20!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_dusk_hunter, {1: "bronze", 2: "gold", 3: "void_core", 4: "obsidian"},
            emissive={3: EMI_MIRAGE_VIOLET}, spec_mats={1, 2}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_scarab_ironskin",
        "name": "Bình Thiết Giáp Mai Bọ Hung",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "ironskin",
        "buff_duration": 280.0,
        "glow": [0.40, 1.0, 0.62],
        "desc": "Kích hoạt Thiết Giáp (+10 Giáp và +4 Máu/giây trong 280 giây) — Rèn luyện từ Vỏ Giáp Bọ Hung Cự Tháp Amun-Ra phủ lớp giáp ngọc cứng rắn bền bỉ!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_scarab_ironskin, {1: "leather_warm", 2: "solar_gold", 3: "lime_core", 4: "jade", 5: "oak_wood"},
            emissive={3: EMI_OASIS_EMERALD}, spec_mats={2, 4}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_sunburn_fury",
        "name": "Bình Cuồng Nộ Bão Cát Lửa",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 255.0,
        "glow": [1.0, 0.32, 0.44],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 255 giây) thổi bùng khí thế rực cháy của cơn bão cát thái dương!",
        "sculpt": _fn_sculpt(
            _sculpt_elixir_sunburn_fury, {1: "copper", 2: "obsidian", 3: "crimson_core", 4: "oak_wood", 5: "brass"},
            emissive={3: EMI_CARNELIAN_CRIMSON}, spec_mats={1, 5}, yaw=18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE SOLAR PYRAMID & MIRAGE TECH STRUCTURES (kind: "structure")
    #    Uses verified struct_ids: furnace, workbench, torch_brazier, wall_pillar
    # --------------------------------------------------------------------------
    {
        "id": "struct_solar_obelisk_forge",
        "name": "Lò Rèn Cự Tháp Thái Dương 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Chuột phải đặt lò rèn kim tự tháp ba tầng sa thạch gắn ống khói tháp cổ rực lửa cam — Hoạt động như Lò Nung tinh luyện hợp kim thái dương.",
        "sculpt": _fn_sculpt(
            _sculpt_solar_obelisk_forge, {1: "potato_gold", 2: "bronze", 3: "flame_core", 4: "terracotta_brick"},
            emissive={3: EMI_SUN_AMBER}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_pyramid_drafting_table",
        "name": "Bàn Thiết Kế Kim Tự Tháp 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Chuột phải đặt bàn vẽ hai khoang trải cuộn papyrus, mô hình kim tự tháp vàng và đèn ngọc lam — Hoạt động như Bàn Chế Tạo khí tài sa mạc.",
        "sculpt": _fn_sculpt(
            _sculpt_pyramid_drafting_table, {1: "potato_gold", 2: "brass", 3: "cyan_core", 4: "parchment", 5: "bronze"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_scarab_assembly_bench",
        "name": "Bàn Lắp Ráp Bọ Hung Cơ Khí 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Chuột phải đặt bàn lắp ráp cơ khí hai khoang có ê-tô kẹp bọ hung, tụ hổ phách và cần cẩu giàn — Hoạt động như Bàn Chế Tạo tự động hóa.",
        "sculpt": _fn_sculpt(
            _sculpt_scarab_assembly_bench, {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "chrono_navy"},
            emissive={3: EMI_SUN_AMBER}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_helios_furnace",
        "name": "Lò Nung Gương Hội Tụ Helios 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải đặt lò nung kẹp đôi cánh gương vàng hội tụ ánh nắng từ Thái Dương Thạch Amun-Ra S20 — Hoạt động như Lò Nung siêu nhiệt.",
        "sculpt": _fn_sculpt(
            _sculpt_helios_furnace, {1: "terracotta_brick", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_sandstone_altar",
        "name": "Bàn Thờ Sa Thạch Khắc Cổ Tự 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.80, 0.50, 1.0],
        "desc": "Chuột phải đặt bàn thờ bốn chân sa thạch viền lam ngọc nâng phiến tinh thể ảo ảnh từ Amun-Ra S20 — Hoạt động như Bàn Chế Tạo cổ tự.",
        "sculpt": _fn_sculpt(
            _sculpt_sandstone_altar, {1: "potato_gold", 2: "chrono_navy", 3: "void_core", 4: "solar_gold"},
            emissive={3: EMI_MIRAGE_VIOLET}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_mirage_beacon",
        "name": "Tháp Đèn Hiệu Ảo Ảnh Cát Vàng 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Chuột phải đặt đình bốn cột hoa sen trên bệ sa thạch bậc thang thắp sáng lăng kính ngọc lam soi đường giữa bão cát đêm.",
        "sculpt": _fn_sculpt(
            _sculpt_mirage_beacon, {1: "potato_gold", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_sundial_relay",
        "name": "Trạm Tiếp Sóng Đồng Hồ Mặt Trời 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Chuột phải đặt trạm tiếp sóng tháp trụ gắn đôi chảo gương thái dương đối xứng và ăng-ten ngọc lam phát sáng dẫn tín hiệu quanh căn cứ.",
        "sculpt": _fn_sculpt(
            _sculpt_sundial_relay, {1: "bronze", 2: "solar_gold", 3: "cyan_core", 4: "terracotta_brick"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_canopic_storage_vault",
        "name": "Tủ Kho Canopic Niêm Phong 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Chuột phải dựng kho niêm phong hai cánh giáp ngọc bích rèn từ Vỏ Bọ Hung Amun-Ra S20 gài thanh khóa vàng bảo vệ tường thành căn cứ.",
        "sculpt": _fn_sculpt(
            _sculpt_canopic_storage_vault, {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "jade"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_solar_battery_pylon",
        "name": "Trụ Tích Điện Thái Dương 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Chuột phải dựng trụ đền hình thang gắn cánh thu quang đồng thau nạp Sợi Quang Amun-Ra S20 dẫn mạch năng lượng cam rực rỡ.",
        "sculpt": _fn_sculpt(
            _sculpt_solar_battery_pylon, {1: "terracotta_brick", 2: "brass", 3: "flame_core", 4: "obsidian"},
            emissive={3: EMI_SUN_AMBER}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_pharaoh_anvil",
        "name": "Đe Rèn Hoàng Kim Pharaoh 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Chuột phải đặt đe rèn thép đen bọc mặt vàng ròng kèm búa cổ trên bệ sa thạch — Hoạt động như Bàn Chế Tạo rèn giáp và vũ khí vương triều.",
        "sculpt": _fn_sculpt(
            _sculpt_pharaoh_anvil, {1: "dark_steel", 2: "solar_gold", 3: "gold_core", 4: "potato_gold"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 2 BOSS S20 SUMMONS & 8 UNCRAFTABLE BOSS S20 AMUN-RA RELICS
    #    #55..#56 = Craftable STRICTLY from pre-B07 + B07_SHARED_MATS (0 boss-drop lock!)
    #    #57..#64 = 8 Bespoke Boss S20 Amun-Ra Loot Relics (exact loot IDs!)
    # --------------------------------------------------------------------------
    {
        "id": "summon_s20_solar_ankh",
        "name": "Thập Tự Ankh Triệu Hồi Amun-Ra",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s20_solar_obelisk_amunra",
        "held_style": "raised",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Chuột phải giơ cao Thập Tự Ankh vàng ròng khảm lam ngọc bừng sáng mặt trời để triệu hồi Boss S20: Cự Tháp Thái Dương Amun-Ra!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_s20_solar_ankh, {1: "solar_gold", 2: "chrono_navy", 3: "flame_core", 4: "bronze"},
            emissive={3: EMI_SUN_AMBER}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "summon_s20_pharaoh_scarab",
        "name": "Bọ Hung Vàng Thức Tỉnh Cự Tháp",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s20_solar_obelisk_amunra",
        "held_style": "raised",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Chuột phải phóng thích Bọ Hung Vàng sải cánh ưng ôm cầu ảo ảnh ngọc lam đánh thức cự tháp cổ, triệu hồi Boss S20: Cự Tháp Thái Dương Amun-Ra!",
        "sculpt": _fn_sculpt(
            _sculpt_summon_s20_pharaoh_scarab, {1: "solar_gold", 2: "chrono_navy", 3: "cyan_core", 4: "jade"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s20_amunra_sun_crown",
        "name": "Vương Miện Thái Dương Amun-Ra",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Chiến lợi phẩm Boss S20 Cự Tháp Thái Dương Amun-Ra — Vương miện song vũ cao vút viền lam ngọc kẹp đôi rắn thần hộ vệ đĩa mặt trời rực cháy.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_amunra_sun_crown, {1: "solar_gold", 2: "chrono_navy", 3: "flame_core", 4: "ivory_bone"},
            emissive={3: EMI_SUN_AMBER}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s20_obelisk_capstone",
        "name": "Đỉnh Tháp Hoàng Kim Amun-Ra",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Thánh tích Boss S20 Cự Tháp Thái Dương Amun-Ra — Chóp kim tự tháp đúc vàng ròng đặt trên tầng đá hắc diện tỏa hào quang thái dương chói lọi.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_obelisk_capstone, {1: "solar_gold", 2: "obsidian", 3: "gold_core", 4: "potato_gold"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s20_scarab_royal_seal",
        "name": "Ấn Tín Bọ Hung Hoàng Gia Amun-Ra",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Chiến lợi phẩm Boss S20 Cự Tháp Thái Dương Amun-Ra — Ấn tín khung dây hoàng kim nền hồng ngọc chạm nổi biểu tượng bọ hung phát sáng ngọc lam.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_scarab_royal_seal, {1: "solar_gold", 2: "crimson_metal", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s20_eye_of_ra_tablet",
        "name": "Phiến Đá Con Mắt Thần Ra",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.64, 0.24],
        "desc": "Thánh tích Boss S20 Cự Tháp Thái Dương Amun-Ra — Bia đá lam ngọc đắp nổi Con Mắt Thần Ra viền vàng ròng với đồng tử lửa thái dương rực sáng.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_eye_of_ra_tablet, {1: "chrono_navy", 2: "solar_gold", 3: "flame_core", 4: "potato_gold"},
            emissive={3: EMI_SUN_AMBER}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s20_solar_chariot_wheel",
        "name": "Bánh Xe Chiến Xa Thái Dương",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Chiến lợi phẩm Boss S20 Cự Tháp Thái Dương Amun-Ra — Bánh xe chiến xa sáu nan đồng vàng gắn lưỡi liềm mặt trời và trục tâm nạm bảo ngọc lam.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_solar_chariot_wheel, {1: "gold", 2: "bronze", 3: "cyan_core", 4: "crimson_metal"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s20_mirage_sphinx_idol",
        "name": "Tượng Nhân Sư Ảo Ảnh Amun-Ra",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.80, 0.50, 1.0],
        "desc": "Thánh tích Boss S20 Cự Tháp Thái Dương Amun-Ra — Tượng Nhân Sư sa thạch đội khăn sọc vàng-lam nằm uy nghi trên bệ đá rực ánh mắt tím ảo ảnh.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_mirage_sphinx_idol, {1: "potato_gold", 2: "solar_gold", 3: "void_core", 4: "chrono_navy"},
            emissive={3: EMI_MIRAGE_VIOLET}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s20_desert_sundial_disc",
        "name": "Đĩa Nhật Khuê Sa Mạc Cổ",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.86, 0.30],
        "desc": "Thánh tích Boss S20 Cự Tháp Thái Dương Amun-Ra — Đế nhật khuê bậc thang đồng-lam dựng cánh kim vàng chiếu vệt sáng kinh tuyến chỉ giờ sa mạc.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_desert_sundial_disc, {1: "bronze", 2: "chrono_navy", 3: "gold_core", 4: "solar_gold"},
            emissive={3: EMI_SOLAR_GOLD}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s20_pharaoh_canopic_urn",
        "name": "Bình Canopic Vương Triều Amun-Ra",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Chiến lợi phẩm Boss S20 Cự Tháp Thái Dương Amun-Ra — Bình nghi lễ thạch cao trắng viền vàng-lam đậy nắp đầu thần chó rừng Anubis đôi mắt ngọc lam.",
        "sculpt": _fn_sculpt(
            _sculpt_relic_pharaoh_canopic_urn, {1: "ivory_bone", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy", 5: "obsidian"},
            emissive={3: EMI_MIRAGE_TURQUOISE}, spec_mats={1, 2, 5}, yaw=-18.0, pitch=14.0,
        ),
    },
]


# ==============================================================================
# 52 UNIQUE ACYCLIC CRAFTING RECIPES
# - All 8 B07_SHARED_MATS craft strictly from pre-Batch-07 items in gamedata_compiled.json!
# - Both Boss S20 Summons craft strictly from pre-Batch-07 + B07_SHARED_MATS (0 boss-drop lock!)
# - All 28 mat_* items (incl. 4 raw S20 drops) are consumed in >=1 recipe (mat_dead_ends == 0)!
# - All 52 (station, frozenset(ing.keys())) signatures are 100% unique!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 07 Materials (01..08) ---
    # Strictly rooted in existing pre-Batch-07 gamedata_compiled.json items!
    {
        "result": "mat_solar_brass_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_copper": 2, "item_shard_solar": 2, "mat_brass_ingot": 1},
    },
    {
        "result": "mat_sandstone_runestone",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_stone": 4, "item_brick": 2, "item_shard_solar": 1},
    },
    {
        "result": "mat_helios_mirror_prism",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_lens": 1, "item_shard_solar": 2, "item_bar_copper": 2},
    },
    {
        "result": "mat_scarab_clockwork_core",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_gear_chrono": 1, "mat_servo_motor": 1, "item_shard_solar": 2},
    },
    {
        "result": "mat_amber_sun_capacitor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "item_shard_solar": 2, "item_gel": 3},
    },
    {
        "result": "mat_obelisk_circuit_tablet",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_bathysphere_circuit": 1, "item_stone": 3, "item_shard_solar": 2},
    },
    {
        "result": "mat_pharaoh_gold_foil",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_brass_ingot": 2, "item_bar_aether": 1, "item_shard_solar": 1},
    },
    {
        "result": "mat_mirage_quartz_lens",
        "count": 2,
        "station": "station_altar",
        "ing": {"item_lens": 1, "item_crystal_aether": 3, "item_soul_ectoplasm": 1},
    },

    # --- Tier 2a: 10 Primary Crafted Advanced Desert Tech Materials (09..18) ---
    {
        "result": "mat_heliostat_shutter_hatch",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_helios_mirror_prism": 1, "mat_solar_brass_ingot": 1, "mat_sandstone_runestone": 1},
    },
    {
        "result": "mat_desert_flywheel_rotor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_solar_brass_ingot": 2, "mat_scarab_clockwork_core": 1, "item_bar_iron": 2},
    },
    {
        "result": "mat_sand_hydraulic_ram",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_solar_brass_ingot": 1, "mat_sandstone_runestone": 1, "mat_steam_piston": 1},
    },
    {
        "result": "mat_scarab_gear_train",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_scarab_clockwork_core": 1, "mat_pharaoh_gold_foil": 1, "item_gear_chrono": 1},
    },
    {
        "result": "mat_solar_mirror_vane",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_helios_mirror_prism": 1, "mat_pharaoh_gold_foil": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_pyramid_capstone_frame",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sandstone_runestone": 2, "mat_pharaoh_gold_foil": 1, "mat_solar_brass_ingot": 1},
    },
    {
        "result": "mat_oasis_condenser_coil",
        "count": 3,
        "station": "station_workbench",
        "ing": {"mat_mirage_quartz_lens": 1, "mat_amber_sun_capacitor": 1, "item_essence_nature": 2},
    },
    {
        "result": "mat_hieroglyph_punch_card",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_obelisk_circuit_tablet": 1, "mat_pharaoh_gold_foil": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_solar_furnace_grate",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_solar_brass_ingot": 2, "mat_sandstone_runestone": 1, "item_bar_iron": 3},
    },
    {
        "result": "mat_mirage_refractor_bar",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_mirage_quartz_lens": 1, "mat_helios_mirror_prism": 1, "mat_pharaoh_gold_foil": 1},
    },

    # --- Tier 2b: 6 Secondary Crafted Advanced Materials & Blueprints (19..24) ---
    {
        "result": "mat_canopic_filter_sieve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_oasis_condenser_coil": 1, "mat_sandstone_runestone": 1, "item_gel": 3},
    },
    {
        "result": "mat_sun_dial_escapement",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_scarab_gear_train": 1, "mat_solar_mirror_vane": 1, "mat_amber_sun_capacitor": 1},
    },
    {
        "result": "mat_sandstone_conduit_block",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sandstone_runestone": 2, "mat_obelisk_circuit_tablet": 1, "mat_solar_brass_ingot": 1},
    },
    {
        "result": "mat_blueprint_pyramid_forge",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_pyramid_capstone_frame": 1, "mat_solar_furnace_grate": 1},
    },
    {
        "result": "mat_blueprint_scarab_assembly",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_scarab_gear_train": 1, "mat_hieroglyph_punch_card": 1},
    },
    {
        "result": "mat_blueprint_mirage_array",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_mirage_refractor_bar": 1, "mat_obelisk_circuit_tablet": 1},
    },

    # --- Tier 3: 16 Consumables, Solar Stimpacks & Desert Elixirs (25..40) ---
    {
        "result": "cons_carnelian_hp_flask",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_oasis_condenser_coil": 1, "mat_amber_sun_capacitor": 1, "item_gel": 3},
    },
    {
        "result": "cons_scarab_hp_injector",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_carnelian_hp_flask": 1, "mat_sand_hydraulic_ram": 1, "mat_scarab_clockwork_core": 1},
    },
    {
        "result": "cons_lapis_mp_decanter",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_oasis_condenser_coil": 1, "mat_mirage_quartz_lens": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_oasis_mp_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_lapis_mp_decanter": 1, "mat_canopic_filter_sieve": 1, "mat_helios_mirror_prism": 1},
    },
    {
        "result": "cons_dual_obelisk_vials",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_carnelian_hp_flask": 1, "mat_sandstone_conduit_block": 1, "mat_mirage_quartz_lens": 1},
    },
    {
        "result": "cons_dual_pharaoh_bowl",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_oasis_condenser_coil": 2, "mat_pharaoh_gold_foil": 1, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_solar_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_desert_flywheel_rotor": 1, "mat_sand_hydraulic_ram": 1, "mat_scarab_gear_train": 1},
    },
    {
        "result": "cons_elixir_amunra_surge",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_amunra_sunstone_shard": 2, "mat_amber_sun_capacitor": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_obelisk_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_pyramid_capstone_frame": 1, "mat_sandstone_conduit_block": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_mirage_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_mirage_sand_glass": 2, "mat_mirage_refractor_bar": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_scarab_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_scarab_clockwork_core": 1, "mat_sun_dial_escapement": 1, "mat_solar_mirror_vane": 1},
    },
    {
        "result": "cons_elixir_oasis_aether",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_canopic_filter_sieve": 1, "mat_oasis_condenser_coil": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_sphinx_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_sun_dial_escapement": 1, "mat_mirage_refractor_bar": 1, "item_lens": 1},
    },
    {
        "result": "cons_elixir_dusk_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_obelisk_solar_filament": 2, "mat_heliostat_shutter_hatch": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_scarab_ironskin",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_pharaoh_scarab_shell": 2, "mat_sandstone_runestone": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_sunburn_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_solar_furnace_grate": 1, "mat_amber_sun_capacitor": 1, "item_core_crimson": 1},
    },

    # --- Tier 4: 10 Placeable Solar Pyramid & Mirage Tech Structures (41..50) ---
    {
        "result": "struct_solar_obelisk_forge",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_solar_furnace_grate": 1, "mat_pyramid_capstone_frame": 1, "mat_blueprint_pyramid_forge": 1},
    },
    {
        "result": "struct_pyramid_drafting_table",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_hieroglyph_punch_card": 1, "mat_solar_brass_ingot": 2, "mat_blueprint_pyramid_forge": 1},
    },
    {
        "result": "struct_scarab_assembly_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_desert_flywheel_rotor": 1, "mat_sand_hydraulic_ram": 1, "mat_blueprint_scarab_assembly": 1},
    },
    {
        "result": "struct_helios_furnace",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_amunra_sunstone_shard": 2, "mat_heliostat_shutter_hatch": 1, "mat_solar_mirror_vane": 1},
    },
    {
        "result": "struct_sandstone_altar",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_sandstone_conduit_block": 2, "mat_mirage_sand_glass": 2, "mat_blueprint_mirage_array": 1},
    },
    {
        "result": "struct_mirage_beacon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_mirage_refractor_bar": 1, "mat_blueprint_mirage_array": 1},
    },
    {
        "result": "struct_sundial_relay",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_torch": 1, "mat_sun_dial_escapement": 1, "mat_heliostat_shutter_hatch": 1},
    },
    {
        "result": "struct_canopic_storage_vault",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sandstone_conduit_block": 1, "mat_pharaoh_scarab_shell": 2, "mat_canopic_filter_sieve": 1},
    },
    {
        "result": "struct_solar_battery_pylon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_obelisk_solar_filament": 2, "mat_amber_sun_capacitor": 1},
    },
    {
        "result": "struct_pharaoh_anvil",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_solar_brass_ingot": 2, "mat_pharaoh_gold_foil": 2, "mat_blueprint_scarab_assembly": 1},
    },

    # --- Tier 5: 2 Boss S20 Summon Idols (51..52, strictly pre-B07 + B07_SHARED_MATS, ZERO boss-drop lock!) ---
    {
        "result": "summon_s20_solar_ankh",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_solar_brass_ingot": 2,
            "mat_pharaoh_gold_foil": 2,
            "mat_helios_mirror_prism": 1,
            "item_shard_solar": 3,
        },
    },
    {
        "result": "summon_s20_pharaoh_scarab",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_scarab_clockwork_core": 2,
            "mat_sandstone_runestone": 2,
            "mat_amber_sun_capacitor": 1,
            "item_gear_chrono": 2,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 07 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
