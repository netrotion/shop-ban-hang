"""Batch 03 Part C: Kỹ Sư Đông Lạnh & Băng Vĩnh Cửu Bắc Cực —
Materials, Cryo-Tech Components, Consumables, Structures & S16/E9 Boss Relics.

EXACTLY 64 unique Pixel-PBR 2D3D items + 52 acyclic crafting recipes:
  - 28 Cryo-Tech Materials, Components & Blueprints:
      * 8 required shared Batch 03 materials (craftable strictly from gamedata_compiled.json)
      * 4 raw Boss-Drop materials from S16 Borealis & E9 Skadi (wired into optional non-blocking recipes)
      * 16 additional craftable Cryo/Boreal/Aurora materials (0 dead-end materials, incl. 3 distinct blueprints)
  - 16 Consumables, Cryo-Stimpacks & Boreal Elixirs:
      * 6 Heal / Mana / Dual HP+MP cryo tonics (heal 120..185, mana 110..165)
      * 10 Combat Stimpacks & Elixirs with 100% runtime buff parity (buff_duration 210..260s)
  - 10 Placeable Cryo-Tech Structures (torch_brazier, workbench, furnace, wall_pillar)
  - 10 Boss Summons & S16/E9 Relics:
      * 2 Boss Summon Idols (S16 Cự Long Băng Giá Borealis & E9 Nữ Thần Chiến Trận Băng Giá Skadi)
      * 8 Boss Drop Relics (4 S16 Borealis + 4 E9 Skadi, bespoke non-cloned silhouettes)
"""
from __future__ import annotations

import math
from typing import Any

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    rot_x,
    rot_y,
    rot_z,
)

# Material slot constants matching lib_expansion_archetypes
M1, M2, M3, M4 = 1, 2, 3, 4

# Selective HDR Emissive core color pairs: (bright_peak_rgb, mid_glow_rgb)
EMI_ICE_CYAN = ((188, 250, 255), (56, 204, 248))
EMI_GLACIER = ((206, 252, 255), (76, 218, 252))
EMI_AURORA_CYAN = ((172, 254, 242), (48, 224, 218))
EMI_AURORA_MINT = ((186, 255, 224), (58, 228, 174))
EMI_AURORA_LAVENDER = ((228, 186, 255), (156, 94, 244))
EMI_BLUE = ((168, 222, 255), (62, 146, 248))
EMI_GOLD = ((255, 244, 162), (234, 182, 46))
EMI_AMBER = ((255, 222, 114), (242, 134, 30))
EMI_CRIMSON = ((255, 142, 158), (232, 46, 74))
EMI_MAGENTA = ((255, 178, 244), (232, 66, 208))


# ==============================================================================
# BESPOKE 3D PIXEL-PBR SCULPTORS (ARCTIC CRYO-TECH & PERMAFROST BOREALIS)
# ==============================================================================

def _sculpt_cryo_coolant_valve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Brass-frost pressure valve with horizontal cryo-silver T-pipe, glowing sight glass & handwheel."""
    # Horizontal frosted silver T-junction pipe body with twin flared end flanges
    sc.sculpt_capsule((-8.8, 8.6, 0.0), (8.8, 8.6, 0.0), 3.4, 3.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.4, 8.4):
        sc.add_ring_torus((sx, 8.6, 0.0), 4.4, 1.15, M4, 2, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Central vertical valve bonnet & glowing liquid-nitrogen flow sight-glass
    sc.sculpt_capsule((0.0, 8.6, 0.0), (0.0, 16.4, 0.0), 3.6, 2.8, M1, 3, flat_caps=True)
    sc.add_faceted_gem((0.0, 8.6, 3.8), (2.7, 2.7, 1.7), M3, 4, n_sides=6)
    sc.add_ring_torus((0.0, 14.2, 0.0), 3.5, 0.9, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Valve stem & proud 4-spoke ornate brass cryo-handwheel crowning the top
    sc.sculpt_capsule((0.0, 16.0, 0.0), (0.0, 21.6, 0.0), 1.45, 1.45, M4, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 21.4, 0.0), 6.4, 1.25, M2, 7, rot_mat=rot_x(78.0), n_seg=20, n_sides=8)
    for si in range(2):
        ang = si * math.pi * 0.5
        dx, dz = math.cos(ang) * 6.0, math.sin(ang) * 6.0
        sc.sculpt_capsule((-dx, 21.4, -dz), (dx, 21.4, dz), 0.9, 0.9, M2, 8 + si)
    sc.sculpt_ellipsoid((0.0, 22.0, 0.0), (2.0, 1.6, 2.0), M3, 10)


def _sculpt_boreal_prism_lens(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Faceted hexagonal glacier crystal prism lens set in frost-silver & gold caliper bezel."""
    # Stepped optical mount shoe at bottom
    sc.add_beveled_box((0.0, 4.0, 0.0), (9.6, 3.0, 6.4), 0.7, M1, 1)
    # Heavy silver-gold double bezel rings framing the faceted glacial crystal lens
    sc.add_ring_torus((0.0, 14.4, 0.0), 8.2, 1.8, M1, 2, n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.4, 1.3), 6.8, 0.95, M2, 3, n_seg=6, n_sides=6)
    # Multi-faceted glowing glacial-cyan prism optic core
    sc.add_faceted_gem((0.0, 14.4, 0.6), (6.0, 6.0, 3.0), M3, 4, n_sides=6)
    # Precision gold micrometer calibration knobs on left/right/top
    for sx in (-9.6, 9.6):
        sc.sculpt_capsule((sx * 0.86, 14.4, 0.0), (sx, 14.4, 0.0), 1.5, 1.6, M2, 5, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 1.6, 1.3, M2, 6, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 25.0, 0.0), (1.8, 1.3, 1.8), M4, 7)


def _sculpt_wyvern_frost_scale(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S16 Drop: Overlapping serrated ice-silver wyvern frost scale with aurora-indigo spine & cyan vein."""
    # Outer broad diamond wyvern scale plate
    sc.add_beveled_box((0.0, 14.2, -0.4), (15.2, 13.4, 3.6), 1.2, M1, 1, rot_mat=rot_z(45.0), relief=RELIEF_SCALES)
    # Lower overlapping frost-rimmed dragon ridge plates
    sc.add_beveled_box((0.0, 8.8, 0.6), (11.6, 8.2, 3.4), 1.0, M2, 2, relief=RELIEF_SCALES)
    # Twin arched ice-horn edge ridges flanking the scale
    for sx in (-1.0, 1.0):
        pts = [(sx * 2.2, 4.2, 0.8), (sx * 7.8, 11.4, 0.4), (sx * 5.4, 20.6, 0.0)]
        sc.add_spline_tube(pts, [1.5, 1.75, 0.9], [1.2, 1.3, 0.7], M4, 3, n_rings=12, n_sides=6)
    # Central dorsal frost spine & glowing glacial-cyan crystalline frost vein
    sc.add_crystal_prism((0.0, 14.2, 1.2), (0.0, 1.0, 0.0), 10.2, 2.5, M1, 4, n_sides=6)
    sc.sculpt_capsule((0.0, 6.2, 2.6), (0.0, 19.6, 2.4), 1.35, 0.95, M3, 5)
    sc.add_faceted_gem((0.0, 13.2, 3.0), (2.8, 3.6, 1.8), M3, 6, n_sides=6)


def _sculpt_glacier_ore_chunk(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S16 Drop: Bright frost-silver & snow-quartz glacier ore chunk bursting with luminous cyan crystal veins."""
    # Bright frost-silver glacial rock matrix (NEVER dark obsidian pebble!)
    sc.sculpt_ellipsoid((0.0, 9.6, 0.0), (8.6, 6.6, 7.6), M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((-4.2, 7.8, 2.6), (4.6, 4.2, 4.4), M4, 2, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((4.6, 8.0, -1.8), (4.4, 4.0, 4.2), M4, 3, relief=RELIEF_VORONOI_BASALT)
    # Bursting bright glacier-cyan and aurora-indigo crystalline ore veins jutting upward & outward
    veins = [
        ((0.0, 10.6, 0.4), (0.06, 1.0, 0.05), 13.8, 3.2, M3),
        ((-4.6, 10.0, 1.6), (-0.42, 0.90, 0.14), 10.6, 2.5, M3),
        ((4.8, 10.2, -0.8), (0.44, 0.88, -0.10), 10.2, 2.4, M2),
        ((1.2, 9.4, 4.2), (0.14, 0.78, 0.60), 8.2, 2.2, M3),
        ((-2.2, 9.8, -3.6), (-0.22, 0.84, -0.48), 8.4, 2.1, M2),
    ]
    for idx, (bp, bd, ln, rd, mid) in enumerate(veins):
        sc.add_crystal_prism(bp, bd, ln, rd, mid, 4 + idx, n_sides=6)
    sc.add_faceted_gem((0.2, 11.4, 5.2), (2.6, 2.8, 2.0), M3, 9, n_sides=6)


def _sculpt_valkyrie_rime_feather(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """E9 Drop: Sculpted frost-gold & pearl-silver War-Maiden rime-feather plume with glowing aurora barbs."""
    # Curved golden quill rachis spine running diagonally upward
    rachis = [(-4.8, 3.4, 0.0), (-1.4, 10.4, 0.4), (2.4, 17.6, 0.2), (5.8, 24.8, 0.0)]
    sc.add_spline_tube(rachis, [1.45, 1.3, 1.05, 0.65], [1.3, 1.15, 0.95, 0.6], M2, 1, n_rings=16, n_sides=8)
    # Ornate frost-gold quill collar clasp near base
    sc.add_ring_torus((-3.6, 6.2, 0.2), 2.5, 0.9, M2, 2, rot_mat=rot_z(-28.0) @ rot_x(90.0), n_seg=14, n_sides=6)
    # Lush sculpted pearl-silver & aurora-lavender overlapping feather vane barbs
    barbs = [
        ((-1.8, 8.6, 0.2), (-8.4, 14.4, -0.4), 2.3, M1),
        ((-0.2, 12.2, 0.2), (-7.2, 19.2, -0.4), 2.4, M4),
        ((1.6, 15.8, 0.2), (-4.4, 23.2, -0.2), 2.2, M1),
        ((-0.8, 9.2, 0.2), (6.4, 11.6, -0.4), 2.3, M1),
        ((0.8, 12.8, 0.2), (8.4, 16.4, -0.4), 2.4, M4),
        ((2.6, 16.8, 0.2), (8.6, 21.4, -0.2), 2.1, M1),
    ]
    for idx, (p0, p1, rad, mid) in enumerate(barbs):
        mx = (p0[0] + p1[0]) * 0.5
        my = (p0[1] + p1[1]) * 0.5 + 1.0
        sc.add_spline_tube([p0, (mx, my, 0.0), p1], [rad * 0.85, rad, rad * 0.35], [1.1, 1.0, 0.45], mid, 3 + idx, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=8)
    # Glowing aurora-cyan frosted star crystal at the plume tip & mid vane
    sc.add_crystal_prism((4.2, 21.4, 0.4), (0.42, 0.90, 0.0), 6.2, 2.1, M3, 9, n_sides=6)
    sc.add_faceted_gem((0.6, 14.0, 1.4), (2.2, 3.0, 1.4), M3, 10, n_sides=6)


def _sculpt_aurora_ice_shard(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """E9 Drop: Frost-gold framed twin-spire aurora-lavender & ice-cyan glacial crystal shard."""
    # Ornate frost-gold calyx cradle gripping the shard base
    sc.sculpt_capsule((0.0, 2.8, 0.0), (0.0, 6.4, 0.0), 4.6, 6.0, M2, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 6.4, 0.0), 6.2, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Tall faceted aurora-lavender primary crystal spire + flanking ice-cyan twin crystal
    sc.add_crystal_prism((-1.2, 6.0, 0.0), (-0.12, 0.99, 0.0), 19.6, 4.2, M4, 3, n_sides=6)
    sc.add_crystal_prism((3.6, 6.0, 0.8), (0.28, 0.95, 0.12), 15.2, 3.1, M3, 4, n_sides=6)
    sc.add_crystal_prism((-4.8, 6.0, -0.8), (-0.36, 0.92, -0.10), 11.4, 2.4, M1, 5, n_sides=6)
    # Tilted frost-gold aurora halo ring orbiting the twin spires
    sc.add_ring_torus((0.2, 14.4, 0.0), 7.4, 0.95, M2, 6, rot_mat=rot_x(62.0) @ rot_z(-18.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.4, 14.2, 3.8), (2.6, 3.4, 1.8), M3, 7, n_sides=8)


def _sculpt_nitrogen_canister(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pressurized frost-silver liquid nitrogen Dewar cylinder with twin cryo-gauges & brass valve."""
    # Stepped protective rubber-steel foot ring
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.4, 0.0), 6.4, 6.4, M4, 1, flat_caps=True)
    # Tall frosted silver pressurized tank body
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 17.8, 0.0), 6.2, 6.0, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Two heavy brass containment bands & frost sight-strip down front
    for ry in (8.2, 15.2):
        sc.add_ring_torus((0.0, ry, 0.0), 6.6, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 7.6, 5.4), (0.0, 15.8, 5.4), 1.9, 1.9, M3, 4, relief=RELIEF_GEL_CAUSTIC)
    # Domed cryo-neck, side brass pressure dial & top relief cap
    sc.sculpt_ellipsoid((0.0, 18.2, 0.0), (5.8, 3.2, 5.8), M1, 5)
    sc.sculpt_capsule((0.0, 20.6, 0.0), (0.0, 24.4, 0.0), 2.4, 2.0, M2, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 23.6, 0.0), 3.6, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_capsule((4.2, 19.6, 0.0), (7.6, 21.4, 0.0), 1.2, 1.2, M4, 8)
    sc.sculpt_ellipsoid((8.0, 21.6, 0.0), (1.8, 1.8, 1.8), M3, 9)


def _sculpt_cryo_cooling_coil(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stacked helical cryogenic copper-silver heat-exchanger coil wrapped around glowing coolant core."""
    # Bottom and top beveled silver cryo-manifold plates
    sc.add_beveled_box((0.0, 4.0, 0.0), (14.4, 3.2, 10.6), 0.7, M1, 1)
    sc.add_beveled_box((0.0, 22.0, 0.0), (14.4, 3.2, 10.6), 0.7, M1, 2)
    # Central glowing liquid-nitrogen core glass column
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 20.4, 0.0), 3.4, 3.4, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # 4 helical stacked cooling coil turns wrapping tightly around the glowing core
    for ci in range(4):
        cy = 7.4 + ci * 3.8
        sc.add_ring_torus((0.0, cy, 0.0), 5.6, 1.35, M2 if ci % 2 == 0 else M4, 4 + ci, rot_mat=rot_x(82.0), n_seg=20, n_sides=8)
    # Twin side structural tie-rods
    for sx in (-6.6, 6.6):
        sc.sculpt_capsule((sx, 5.2, 0.0), (sx, 20.8, 0.0), 1.05, 1.05, M1, 8)
    sc.add_faceted_gem((0.0, 13.0, 5.8), (2.2, 2.8, 1.4), M3, 9, n_sides=6)


def _sculpt_boreal_prism_cage(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Faceted hexagonal aurora crystal-prism cluster locked in a brass & silver containment cage."""
    # Stepped hexagonal silver & brass containment plinth base
    sc.add_ring_torus((0.0, 4.4, 0.0), 7.6, 1.5, M1, 1, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 4.8, 0.0), 6.2, 7.2, M4, 2, flat_caps=True)
    # Upper hexagonal brass containment collar & finial node
    sc.add_ring_torus((0.0, 20.6, 0.0), 6.8, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.sculpt_capsule((0.0, 21.0, 0.0), (0.0, 23.6, 0.0), 2.8, 2.0, M1, 4, flat_caps=True)
    # 3 proud vertical stepped silver-brass cage bars enclosing the crystal cluster
    for ci in range(3):
        ca = ci * math.tau / 3.0 + 0.52
        rx, rz = math.cos(ca) * 7.2, math.sin(ca) * 7.2
        pts = [(rx * 0.96, 4.6, rz * 0.96), (rx * 1.12, 12.6, rz * 1.12), (rx * 0.90, 20.6, rz * 0.90)]
        sc.add_spline_tube(pts, [1.25, 1.15, 1.15], [1.15, 1.05, 1.05], M1 if ci % 2 == 0 else M4, 5 + ci, n_rings=10, n_sides=6)
    # Glowing hexagonal crystal-prism cluster bursting inside the containment cage!
    sc.add_crystal_prism((0.0, 4.8, 0.0), (0.0, 1.0, 0.0), 19.2, 3.9, M3, 8, n_sides=6)
    sc.add_crystal_prism((-3.2, 5.2, 1.2), (-0.28, 0.95, 0.10), 13.6, 2.6, M3, 9, n_sides=6)
    sc.add_crystal_prism((3.4, 5.2, -0.8), (0.30, 0.94, -0.08), 12.8, 2.5, M2, 10, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 3.6), (2.8, 3.4, 2.0), M3, 11, n_sides=6)


def _sculpt_shield_crested_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stout faceted hexagonal sapphire-blue flask belted in gold with an embossed cyan shield-rune crest."""
    # Compact beveled golden foot plinth (leaves wide sapphire-blue hex body prominent!)
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.4, 0.0), 5.6, 6.2, M2, 1, flat_caps=True)
    # Broad stout faceted hexagonal deep sapphire-blue flask body with sharp angular corners
    sc.add_faceted_gem((0.0, 11.4, 0.0), (9.2, 8.2, 8.2), M1, 2, n_sides=6)
    sc.add_beveled_box((0.0, 11.4, 0.0), (14.4, 10.4, 9.6), 1.4, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Sleek golden equatorial waist band & narrow gold shoulder collar
    sc.add_ring_torus((0.0, 7.6, 0.0), 7.8, 0.9, M2, 4, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    sc.add_ring_torus((0.0, 15.8, 0.0), 6.4, 0.95, M2, 5, rot_mat=rot_x(90.0), n_seg=6, n_sides=6)
    # Embossed golden-rimmed mini-shield crest plaque on front (+Z) with glowing cyan frost rune!
    sc.add_beveled_box((0.0, 11.6, 5.2), (6.0, 6.8, 1.8), 0.65, M2, 6)
    sc.add_faceted_gem((0.0, 11.8, 6.6), (2.7, 3.4, 1.6), M3, 7, n_sides=6)
    sc.sculpt_capsule((0.0, 8.6, 6.4), (0.0, 14.8, 6.4), 0.75, 0.75, M3, 8)
    # Flared frost-glass neck & golden hexagonal crown stopper
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 21.4, 0.0), 3.3, 2.6, M4, 9, flat_caps=True)
    sc.add_ring_torus((0.0, 20.4, 0.0), 3.2, 0.85, M2, 10, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (3.1, 2.5, 3.1), M2, 11, n_sides=6)


def _sculpt_cryo_turbine_wheel(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """6-blade swept frost-silver cryogenic impeller turbine inside armored glacial shroud ring."""
    rm = rot_x(18.0)
    # Outer armored cryo-shroud ring with frosted mount lugs
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.6, 1.95, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    for li in range(4):
        la = li * math.pi * 0.5 + math.pi * 0.25
        sc.sculpt_ellipsoid((math.cos(la) * 9.8, 13.0 + math.sin(la) * 9.4, 0.0), (1.8, 1.8, 2.0), M4, 2)
    # 6 swept curved impeller fan blades radiating from central cryo-hub
    for bi in range(6):
        ba = bi * math.tau / 6.0
        ca, sa = math.cos(ba), math.sin(ba)
        ca2, sa2 = math.cos(ba + 0.36), math.sin(ba + 0.36)
        pts = [
            (ca * 2.6, 13.0 + sa * 2.6, 0.4),
            (ca2 * 5.6, 13.0 + sa2 * 5.6, 0.0),
            (ca * 8.0, 13.0 + sa * 8.0, -0.4),
        ]
        sc.add_spline_tube(pts, [1.5, 1.75, 1.15], [0.95, 1.05, 0.75], M2 if bi % 2 == 0 else M1, 3 + bi, n_rings=8, n_sides=6)
    # Heavy cryo-bearing central boss & glowing glacial-cyan core gem
    sc.sculpt_ellipsoid((0.0, 13.0, 0.4), (3.4, 3.4, 2.8), M4, 9)
    sc.add_faceted_gem((0.0, 13.0, 2.4), (2.4, 2.4, 1.6), M3, 10, n_sides=6)


def _sculpt_cryo_radiator_fin(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Finned frost-silver cryogenic heat-exchanger radiator block with glowing cyan coolant tubes."""
    # Left & right vertical header tanks
    for idx, sx in enumerate((-7.4, 7.4)):
        sc.sculpt_capsule((sx, 4.4, 0.0), (sx, 21.6, 0.0), 2.8, 2.8, M1, 1 + idx, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((sx, 6.2, 0.0), 3.1, 0.8, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx, 19.8, 0.0), 3.1, 0.8, M2, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # 5 vertical thin metallic radiator cooling fins stacked horizontally across the core
    for fi, fx in enumerate((-4.4, -2.2, 0.0, 2.2, 4.4)):
        sc.add_beveled_box((fx, 13.0, 0.0), (1.3, 14.4, 6.2), 0.3, M4 if fi % 2 == 0 else M1, 5 + fi)
    # 3 proud glowing horizontal liquid-nitrogen coolant pipes threading through all fins!
    for ry in (7.8, 13.0, 18.2):
        sc.sculpt_capsule((-6.2, ry, 2.2), (6.2, ry, 2.2), 1.35, 1.35, M3, 10)
        sc.sculpt_capsule((-6.2, ry, -2.2), (6.2, ry, -2.2), 1.15, 1.15, M3, 11)


def _sculpt_frost_salt_bowl(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Fluted glacial-blue & silver apothecary dish overflowing with tall sparkling cryo-salt crystal spires."""
    # Wide flared glacial-steel pedestal crucible bowl with bright silver rim
    sc.sculpt_capsule((0.0, 2.8, 0.0), (0.0, 5.2, 0.0), 5.2, 4.4, M1, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 10.6, 0.0), 5.8, 10.0, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.8, 0.0), 9.8, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Sparkling frosty salt mound + tall protruding crystalline salt prisms rising sharply out of bowl!
    sc.sculpt_ellipsoid((0.0, 11.8, 0.0), (7.6, 3.2, 7.6), M4, 4, relief=RELIEF_VORONOI_BASALT)
    spires = [
        ((0.0, 12.2, 0.0), (0.04, 1.0, 0.04), 10.8, 3.0, M3),
        ((-4.2, 11.8, 1.4), (-0.36, 0.92, 0.14), 8.6, 2.3, M3),
        ((4.4, 11.8, -1.0), (0.38, 0.92, -0.10), 8.2, 2.2, M4),
        ((1.2, 11.6, 3.4), (0.14, 0.86, 0.48), 7.4, 2.0, M3),
        ((-2.2, 11.6, -2.8), (-0.22, 0.88, -0.40), 7.2, 2.0, M2),
    ]
    for idx, (bp, bd, ln, rd, mid) in enumerate(spires):
        sc.add_crystal_prism(bp, bd, ln, rd, mid, 5 + idx, n_sides=6)


def _sculpt_aurora_fiber_spool(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pearl-silver flanged spool wound with shimmering aurora-lavender & cyan photonic threads."""
    # Twin ornate pearl-silver & gold end flanges
    for idx, sx in enumerate((-7.2, 7.2)):
        sc.sculpt_capsule((sx - 0.9, 13.0, 0.0), (sx + 0.9, 13.0, 0.0), 8.2, 8.2, M1, 1 + idx, flat_caps=True)
        sc.add_ring_torus((sx, 13.0, 0.0), 8.2, 1.15, M2, 3, rot_mat=rot_y(90.0), n_seg=20, n_sides=6)
    # Alternating glowing aurora-cyan and aurora-lavender wound fiber coils
    for ci in range(5):
        cx = -5.0 + ci * 2.5
        mid = M3 if ci % 2 == 0 else M4
        sc.add_ring_torus((cx, 13.0, 0.0), 6.2, 1.45, mid, 4 + ci, rot_mat=rot_y(90.0), n_seg=18, n_sides=8)
    # Flowing aurora thread lead curving outward with crystal ferrule tip
    lead = [(0.0, 6.4, 4.0), (4.4, 4.4, 5.8), (8.6, 7.4, 5.0)]
    sc.add_spline_tube(lead, [1.15, 1.05, 1.0], [1.1, 1.0, 0.95], M3, 9, n_rings=10, n_sides=6)
    sc.add_faceted_gem((9.2, 7.8, 5.0), (1.8, 1.8, 1.8), M2, 10, n_sides=6)


def _sculpt_cryo_condenser_chamber(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin vertical glass-ice frost condensation chambers bridged by silver manifold & cryo core."""
    # Heavy frost-silver base manifold
    sc.add_beveled_box((0.0, 4.2, 0.0), (17.8, 3.8, 9.2), 0.85, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Twin tall frosted glass condensation chambers
    for idx, sx in enumerate((-4.8, 4.8)):
        sc.sculpt_capsule((sx, 6.0, 0.0), (sx, 18.8, 0.0), 4.0, 3.8, M3 if idx == 0 else M4, 2 + idx, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        for ry in (8.6, 16.0):
            sc.add_ring_torus((sx, ry, 0.0), 4.4, 0.95, M2, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((sx, 19.6, 0.0), (3.4, 2.2, 3.4), M1, 5)
    # Arched silver condenser crossover pipe bridging both domes
    bridge = [(-4.8, 20.8, 0.0), (-2.0, 24.4, 0.0), (2.0, 24.4, 0.0), (4.8, 20.8, 0.0)]
    sc.add_spline_tube(bridge, [1.35, 1.45, 1.45, 1.35], [1.3, 1.4, 1.4, 1.3], M1, 6, n_rings=12, n_sides=8)
    # Central glowing frost-crystal regulator dial
    sc.add_faceted_gem((0.0, 12.6, 4.2), (2.8, 3.4, 1.8), M3, 7, n_sides=6)


def _sculpt_polar_stabilizer_ring(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gyroscopic pearl-silver & frost-gold polar stabilizer ring with 4 frost clamps & levitating crystal."""
    rm = rot_x(24.0) @ rot_y(16.0)
    # Primary pearl-silver gyroscope toroid
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.4, 2.15, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Secondary inner frost-gold compass ring
    sc.add_ring_torus((0.0, 13.0, 0.0), 6.2, 0.95, M2, 2, rot_mat=rot_x(-30.0) @ rot_y(-18.0), n_seg=20, n_sides=6)
    # 4 cardinal frost-gold magnetic caliper clamps
    for ci in range(4):
        ca = ci * math.pi * 0.5
        pt = rm @ (math.cos(ca) * 8.4, math.sin(ca) * 8.4, 0.0)
        sc.add_faceted_gem((float(pt[0]), 13.0 + float(pt[1]), float(pt[2])), (2.4, 2.4, 2.4), M2 if ci % 2 == 0 else M4, 3 + ci, n_sides=6)
    # Levitating glowing glacier-cyan polar octahedron suspended at the center
    sc.add_faceted_gem((0.0, 13.0, 0.4), (3.8, 4.6, 3.6), M3, 7, n_sides=8)


def _sculpt_glacial_bulkhead_frame(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Reinforced ice-silver structural bulkhead panel with X-cross ribs, corner bolts & glowing cryo-seal."""
    # Thick beveled glacier-steel structural wall frame
    sc.add_beveled_box((0.0, 13.0, 0.0), (18.2, 16.4, 4.6), 1.0, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Raised outer perimeter flange & recessed blue glacial inner armor plate
    sc.add_beveled_box((0.0, 13.0, 1.4), (13.2, 11.4, 2.2), 0.5, M4, 2)
    # Heavy diagonal X-cross reinforcement braces
    sc.sculpt_capsule((-6.4, 7.8, 2.5), (6.4, 18.2, 2.5), 1.25, 1.25, M2, 3)
    sc.sculpt_capsule((-6.4, 18.2, 2.5), (6.4, 7.8, 2.5), 1.25, 1.25, M2, 4)
    # 4 corner frost-bolt bosses
    for bx in (-7.2, 7.2):
        for by in (6.8, 19.2):
            sc.sculpt_ellipsoid((bx, by, 2.4), (1.6, 1.6, 1.2), M2, 5)
    # Central glowing cyan cryo-lock crystal emblem
    sc.add_faceted_gem((0.0, 13.0, 3.2), (3.0, 3.0, 1.6), M3, 6, n_sides=6)


def _sculpt_cryo_unfurled_blueprint(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Unfurled upright glacier-blue schematic tablet pinned on silver scroll rollers."""
    rm = rot_y(-12.0)
    # Unfurled deep glacial-blue drafting parchment sheet
    sc.add_beveled_box((0.0, 13.0, 0.0), (16.4, 16.8, 2.4), 0.55, M1, 1, rot_mat=rm)
    # Top & bottom horizontal frost-silver scroll roller rods with brass finials
    for ry in (4.4, 21.6):
        sc.sculpt_capsule((-9.6, ry, 0.4), (9.6, ry, 0.4), 1.85, 1.85, M2, 2, flat_caps=True)
        for sx in (-10.0, 10.0):
            sc.sculpt_ellipsoid((sx, ry, 0.4), (1.7, 2.2, 2.2), M4, 3)
    # Embossed glowing cyan Borealis warhorn & snowflake technical diagram on sheet face
    horn = [(-4.4, 8.6, 1.8), (0.2, 10.6, 1.8), (3.6, 14.8, 1.8), (1.8, 18.4, 1.8)]
    sc.add_spline_tube(horn, [0.95, 1.25, 1.55, 1.9], [0.85, 1.0, 1.15, 1.25], M3, 4, n_rings=12, n_sides=6)
    sc.add_faceted_gem((-3.0, 16.6, 1.9), (2.2, 2.2, 1.1), M3, 5, n_sides=6)


def _sculpt_cryo_brass_blueprint_tube(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Rolled Arctic blueprint canister tube with ornate brass end-caps & crystal seal."""
    # Thick rolled icy-cyan parchment scroll cylinder
    sc.sculpt_capsule((-8.2, 13.0, 0.0), (8.2, 13.0, 0.0), 4.3, 4.3, M1, 1, flat_caps=True)
    # Ornate flared brass end caps & frost-silver rim bands
    for sx in (-8.4, 8.4):
        sc.sculpt_capsule((sx - 1.4, 13.0, 0.0), (sx + 1.4, 13.0, 0.0), 5.2, 5.2, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 13.0, 0.0), 5.5, 0.95, M4, 3, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Center leather-brass clamp strap & glowing glacier wax-crystal seal
    sc.add_ring_torus((0.0, 13.0, 0.0), 4.7, 1.1, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 4.8), (3.4, 3.8, 2.2), M3, 5, n_sides=6)
    # Brass carry ring at top
    sc.add_ring_torus((-4.6, 18.2, 0.0), 2.1, 0.7, M2, 6, n_seg=14, n_sides=6)


def _sculpt_aurora_holo_blueprint_slate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Pearl-silver & frost-gold Aurora Holo-Slate displaying floating War-Maiden spear sigil."""
    rm = rot_y(-16.0) @ rot_x(8.0)
    # Beveled pearl-silver datapad frame
    sc.add_beveled_box((0.0, 12.4, 0.0), (16.8, 17.8, 3.6), 0.95, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Recessed aurora-indigo display glass bezel
    sc.add_beveled_box((0.0, 12.4, 1.4), (13.2, 14.0, 1.6), 0.45, M4, 2, rot_mat=rm)
    # Twin frost-gold side grip bumpers
    for sx in (-8.6, 8.6):
        sc.sculpt_capsule((sx, 7.6, 0.2), (sx, 17.2, 0.2), 1.35, 1.35, M2, 3, flat_caps=True)
    # Floating glowing aurora-lavender War-Maiden spearhead & twin wing arcs over display
    sc.sculpt_capsule((0.0, 7.4, 3.6), (0.0, 18.0, 3.6), 1.05, 0.85, M3, 4)
    sc.sculpt_capsule((-4.2, 12.6, 3.6), (0.0, 16.4, 3.8), 1.0, 0.9, M3, 5)
    sc.sculpt_capsule((4.2, 12.6, 3.6), (0.0, 16.4, 3.8), 1.0, 0.9, M3, 6)
    sc.add_ring_torus((0.0, 13.0, 3.5), 4.6, 0.75, M3, 7, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 21.8, 0.8), (2.4, 2.2, 1.8), M2, 8, n_sides=6)


def _sculpt_cryo_syringe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Arctic Cryo-Tech Auto-Injector Syringe with finger flange, frosted glass serum barrel & needle."""
    # Ergonomic thumb plunger T-bar & piston rod
    sc.add_beveled_box((0.0, 3.2, 0.0), (9.4, 2.3, 3.2), 0.55, M2, 1)
    sc.sculpt_capsule((0.0, 4.0, 0.0), (0.0, 8.4, 0.0), 1.9, 2.0, M4, 2)
    # Wide finger-grip flange ring at barrel base
    sc.add_beveled_box((0.0, 8.6, 0.0), (11.2, 2.2, 4.4), 0.5, M1, 3)
    # Frosted cryo-silver armored barrel shroud with proud glowing liquid chamber
    sc.sculpt_capsule((0.0, 9.2, 0.0), (0.0, 18.8, 0.0), 3.6, 3.5, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 9.2, 0.0), (sx, 18.8, 0.0), 1.05, 1.05, M1, 5)
    for ry in (11.8, 15.8):
        sc.add_ring_torus((0.0, ry, 0.0), 4.1, 0.85, M2, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Tapered metallic nozzle collar & sharp frost micro-needle
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 21.8, 0.0), 3.2, 1.4, M1, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 26.2, 0.0), 0.95, 0.45, M2, 8)


def _sculpt_glacier_decanter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Faceted hexagonal Arctic crystal potion decanter with frosted silver snow-collar & gem stopper."""
    # Stepped hexagonal crystal base plinth
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.2, 0.0), 5.6, 6.2, M1, 1, flat_caps=True)
    # Faceted glowing glacier-potion vessel core
    sc.add_faceted_gem((0.0, 11.4, 0.0), (7.0, 7.4, 7.0), M3, 2, n_sides=6)
    # 3 graceful frosted silver filigree ribs cradling the decanter body
    for ri in range(3):
        ra = ri * math.tau / 3.0 + 0.52
        rx, rz = math.cos(ra) * 6.8, math.sin(ra) * 6.8
        pts = [(rx * 0.82, 4.8, rz * 0.82), (rx * 1.05, 11.4, rz * 1.05), (rx * 0.56, 17.8, rz * 0.56)]
        sc.add_spline_tube(pts, [1.0, 1.05, 0.9], [0.95, 1.0, 0.85], M2, 3 + ri, n_rings=10, n_sides=6)
    # Flared snow-crown collar, neck & faceted ice stopper
    sc.add_ring_torus((0.0, 18.0, 0.0), 3.9, 1.05, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 18.4, 0.0), (0.0, 21.6, 0.0), 2.5, 2.3, M4, 7, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.4, 0.0), (2.8, 2.7, 2.8), M2, 8, n_sides=6)


def _sculpt_cryo_dewar_canister(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Insulated cylindrical cryo-thermos flask with frosted vent ribs, twin fluid windows & bail handle."""
    sc.sculpt_capsule((0.0, 2.8, 0.0), (0.0, 5.4, 0.0), 6.2, 6.8, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 17.8, 0.0), 6.8, 6.4, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Twin vertical glowing cryo-elixir level gauges on front
    for sx in (-2.9, 2.9):
        sc.sculpt_capsule((sx, 7.6, 5.2), (sx, 16.0, 5.2), 1.55, 1.55, M3, 3, relief=RELIEF_GEL_CAUSTIC)
    # Frosted rim rings & insulated screw-top cap with carry bail
    sc.add_ring_torus((0.0, 17.6, 0.0), 6.8, 1.25, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 6.2, 0.0), 6.9, 1.1, M2, 5, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 18.2, 0.0), (0.0, 21.6, 0.0), 4.2, 3.4, M4, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 23.0, 0.0), 2.9, 0.85, M2, 7, n_seg=14, n_sides=6)


def _sculpt_dual_cryo_vial(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin-chamber cryo-ampoule pairing ruby & glacial-cyan liquids inside frosted silver manifold."""
    # Lower insulated manifold bridge
    sc.add_beveled_box((0.0, 4.4, 0.0), (14.4, 3.6, 6.4), 0.8, M4, 1)
    # Left secondary liquid tube (M2) & Right glowing cryo-liquid tube (M3)
    sc.sculpt_capsule((-4.2, 6.0, 0.0), (-4.2, 18.8, 0.0), 3.3, 3.2, M2, 2, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((4.2, 6.0, 0.0), (4.2, 18.8, 0.0), 3.3, 3.2, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-4.2, 4.2):
        sc.add_ring_torus((sx, 12.4, 0.0), 3.7, 0.9, M1, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Upper mixing cap, nozzle spout & center snowflake crystal crest
    sc.add_beveled_box((0.0, 19.6, 0.0), (14.0, 3.4, 6.2), 0.8, M1, 5)
    sc.sculpt_capsule((0.0, 21.0, 0.0), (0.0, 24.4, 0.0), 2.6, 2.0, M4, 6, flat_caps=True)
    sc.add_faceted_gem((0.0, 12.4, 2.8), (2.4, 3.0, 1.6), M3, 7, n_sides=6)


def _sculpt_frost_brazier_lantern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Placeable Arctic frost-flame brazier on 3 arched ice-silver legs cradling a faceted cryo-crystal."""
    # 3 sweeping frost-silver tripod legs meeting at a collared pedestal
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 7.8, 2.2, math.sin(la) * 6.8), (0.0, 9.6, 0.0), 1.65, 1.85, M1, 1)
    # Flared ice-silver & glacier-blue brazier bowl with glowing frost-flame spire inside
    sc.sculpt_capsule((0.0, 8.8, 0.0), (0.0, 14.2, 0.0), 4.6, 8.2, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.4, 0.0), 8.2, 1.25, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_crystal_prism((0.0, 13.4, 0.0), (0.0, 1.0, 0.0), 11.4, 4.2, M3, 4, n_sides=6)
    for sx in (-3.2, 3.2):
        sc.add_crystal_prism((sx, 13.6, 0.4), (sx * 0.14, 0.96, 0.05), 7.6, 2.2, M3, 5, n_sides=6)
    # Floating cryogenic focus ring orbiting the frost flame
    sc.add_ring_torus((0.0, 19.6, 0.0), 6.2, 0.95, M4, 6, rot_mat=rot_x(78.0), n_seg=18, n_sides=6)


def _sculpt_boreal_ice_lantern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ornate hanging hexagonal frost-gold & glacial-blue lantern with wide pagoda eaves & glowing crystal."""
    # Tapered bottom icicle drop finial & stepped octagonal lantern saucer base
    sc.add_crystal_prism((0.0, 6.0, 0.0), (0.0, -1.0, 0.0), 4.2, 2.0, M4, 1, n_sides=6)
    sc.add_beveled_box((0.0, 6.4, 0.0), (13.6, 2.4, 13.6), 0.55, M1, 2)
    # Open luminous faceted boreal crystal lantern core shining clearly inside 4 wide corner mullions
    sc.add_faceted_gem((0.0, 12.8, 0.0), (4.6, 5.4, 4.6), M3, 3, n_sides=6)
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        rx, rz = math.cos(ra) * 6.8, math.sin(ra) * 6.8
        sc.sculpt_capsule((rx, 7.2, rz), (rx, 17.8, rz), 0.95, 0.95, M2, 4 + ri)
    # Wide flared pagoda lantern roof eave with decorative spire & top hanging ring
    sc.add_beveled_box((0.0, 18.0, 0.0), (16.4, 2.2, 16.4), 0.55, M1, 8)
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.0, 0.0), 6.8, 2.4, M4, 9, flat_caps=True)
    sc.add_ring_torus((0.0, 23.8, 0.0), 2.4, 0.85, M1, 10, n_seg=14, n_sides=6)


def _sculpt_aurora_wing_beacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall pearl-silver & frost-gold Skadi War-Maiden winged beacon pillar with aurora star orb."""
    # Stepped pearl-silver pedestal & fluted golden-trimmed beacon column
    sc.add_beveled_box((0.0, 3.6, 0.0), (12.8, 3.4, 12.8), 0.8, M1, 1)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 18.4, 0.0), 2.8, 1.8, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 11.4, 0.0), 3.6, 0.95, M2, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Twin heroic upward-swept frosted War-Maiden beacon wings cradling top aurora crystal
    for sx in (-1.0, 1.0):
        pts = [(sx * 2.2, 15.6, 0.0), (sx * 7.4, 20.0, 0.0), (sx * 8.6, 25.0, 0.0)]
        sc.add_spline_tube(pts, [1.8, 1.65, 0.85], [1.2, 1.05, 0.6], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        pts2 = [(sx * 2.0, 13.4, -0.4), (sx * 6.4, 16.4, -0.4), (sx * 7.2, 20.6, -0.4)]
        sc.add_spline_tube(pts2, [1.4, 1.3, 0.7], [1.0, 0.9, 0.55], M4, 5, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=6)
    # Floating luminous aurora-lavender star gem crowning the beacon
    sc.add_faceted_gem((0.0, 21.8, 0.0), (3.8, 4.4, 3.8), M3, 6, n_sides=8)


def _sculpt_aurora_cryo_workbench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bright silver & frost-gold Aurora Cryo-Optics Workbench with twin crystal emitter arch."""
    rm = rot_y(14.0)
    # Sturdy dual-pillar frosted silver legs & wide glacier-white tabletop
    for sx in (-6.8, 6.8):
        sc.add_beveled_box((sx, 6.6, 0.0), (3.8, 10.4, 9.6), 0.7, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 12.6, 0.0), (19.6, 3.4, 12.2), 0.75, M1, 2, rot_mat=rm)
    sc.add_beveled_box((0.0, 14.4, 0.0), (16.4, 1.2, 9.2), 0.35, M4, 3, rot_mat=rm)
    # Twin graceful golden analyzer arch arms overarching a floating aurora crystal holo-core
    for sx in (-1.0, 1.0):
        arch = [(sx * 7.4, 14.6, 0.0), (sx * 8.0, 20.2, 0.0), (sx * 3.8, 24.0, 0.0)]
        sc.add_spline_tube(arch, [1.35, 1.25, 0.95], [1.25, 1.15, 0.85], M2, 4, n_rings=10, n_sides=6)
    sc.add_faceted_gem((0.0, 19.6, 0.0), (3.6, 4.2, 3.2), M3, 5, n_sides=8)
    sc.add_ring_torus((0.0, 19.6, 0.0), 5.0, 0.8, M2, 6, rot_mat=rot_x(62.0), n_seg=18, n_sides=6)


def _sculpt_liquid_nitrogen_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bright ice-silver Liquid-Nitrogen Cryo-Forge Dome with twin side Dewar tanks & frost hearth."""
    # Heavy frost-silver stepped base slab
    sc.add_beveled_box((0.0, 3.6, 0.0), (18.4, 3.4, 13.4), 0.8, M1, 1)
    # Central insulated cryo-chamber dome with blazing liquid-nitrogen hearth window
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 16.4, 0.0), 6.2, 5.8, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 16.8, 0.0), (5.8, 3.4, 5.8), M2, 3)
    sc.sculpt_ellipsoid((0.0, 10.6, 5.4), (3.8, 4.4, 2.2), M3, 4)
    sc.add_ring_torus((0.0, 10.6, 5.2), 4.4, 0.95, M2, 5, n_seg=16, n_sides=6)
    # Twin pressurized side nitrogen tanks flanking the dome
    for idx, sx in enumerate((-7.2, 7.2)):
        sc.sculpt_capsule((sx, 5.2, 0.0), (sx, 16.2, 0.0), 2.5, 2.4, M4, 6 + idx, flat_caps=True)
        sc.add_ring_torus((sx, 11.2, 0.0), 2.8, 0.75, M2, 8, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Top frost-vapor exhaust stack
    sc.sculpt_capsule((0.0, 19.6, 0.0), (0.0, 24.4, 0.0), 2.3, 1.9, M1, 9, flat_caps=True)
    sc.add_ring_torus((0.0, 23.6, 0.0), 2.6, 0.75, M3, 10, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _sculpt_glacial_barrier_wall(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bright ice-silver & glacier-blue Borealis Frost Barrier Wall with icicle crenellations & forcefield."""
    # Wide fortified frost-silver plinth base
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.8, 3.6, 8.8), 0.8, M1, 1)
    # Twin flanking armored glacier buttresses topped with sharp ice spires
    for idx, sx in enumerate((-7.2, 7.2)):
        sc.add_beveled_box((sx, 12.6, 0.0), (4.4, 15.6, 6.8), 0.75, M1, 2 + idx, relief=RELIEF_FLUTED_ARMOR)
        sc.add_crystal_prism((sx, 19.8, 0.0), (0.0, 1.0, 0.0), 5.6, 2.1, M4, 4 + idx, n_sides=6)
    # Triple glowing cyan cryo-barrier energy beams spanning between buttresses
    for ry in (8.6, 12.8, 17.0):
        sc.sculpt_capsule((-5.2, ry, 0.0), (5.2, ry, 0.0), 1.35, 1.35, M3, 6)
    # Central frosted aurora-indigo dragon shield emblem
    sc.add_faceted_gem((0.0, 12.8, 1.4), (3.4, 4.4, 1.8), M2, 7, n_sides=6)


def _sculpt_borealis_warhorn_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S16 Summon: Sweeping Ice-Silver & Aurora-Indigo Frost-Wyvern Warhorn Borealis."""
    # Bold sweeping C-curved wyvern warhorn body widening from mouthpiece to bell!
    horn_pts = [
        (-7.6, 16.4, 0.0),
        (-5.8, 9.2, 0.0),
        (-0.4, 5.6, 0.0),
        (5.6, 8.8, 0.0),
        (8.0, 16.8, 0.0),
        (5.8, 23.4, 0.0),
    ]
    sc.add_spline_tube(
        horn_pts,
        [1.55, 2.2, 3.0, 3.9, 4.8, 5.4],
        [1.55, 2.1, 2.8, 3.6, 4.4, 4.8],
        M1, 1, relief=RELIEF_SCALES, n_rings=22, n_sides=12,
    )
    # Stepped aurora-indigo frost bands clasping the warhorn curve
    sc.add_ring_torus((-6.6, 12.8, 0.0), 2.5, 0.9, M2, 2, rot_mat=rot_z(24.0) @ rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((2.8, 6.8, 0.0), 3.9, 1.05, M2, 3, rot_mat=rot_z(-56.0) @ rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((6.6, 20.6, 0.0), 5.3, 1.25, M2, 4, rot_mat=rot_z(24.0) @ rot_x(90.0), n_seg=18, n_sides=6)
    # Jagged glacier-ice crest fins along outer belly & glowing cryo soundwave crystal at bell mouth!
    sc.add_crystal_prism((1.2, 4.6, 0.0), (0.3, -0.95, 0.0), 4.6, 1.6, M4, 5, n_sides=4)
    sc.add_crystal_prism((8.6, 12.8, 0.0), (0.94, -0.34, 0.0), 5.0, 1.7, M4, 6, n_sides=4)
    sc.add_faceted_gem((4.6, 23.8, 1.2), (3.6, 3.6, 3.2), M3, 7, n_sides=8)
    # Mouthpiece ferrule
    sc.sculpt_ellipsoid((-8.2, 18.0, 0.0), (2.2, 1.8, 2.2), M2, 8)


def _sculpt_skadi_spearhead_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E9 Summon: Majestic Frost-Gold & Pearl-Silver Winged War-Maiden Spearhead of Skadi."""
    # Ornate frost-gold socket ferrule at bottom
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 8.4, 0.0), 2.5, 3.2, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 8.4, 0.0), 3.6, 1.0, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Sleek upward-swept frost-gold & aurora-lavender War-Maiden crossguard winglets framing the blade
    for sx in (-1.0, 1.0):
        wing_u = [(sx * 2.4, 9.0, 0.0), (sx * 7.2, 11.8, 0.0), (sx * 8.0, 16.4, 0.0)]
        sc.add_spline_tube(wing_u, [1.7, 1.5, 0.75], [1.2, 1.0, 0.55], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        wing_l = [(sx * 2.2, 8.0, -0.2), (sx * 6.0, 9.4, -0.2), (sx * 6.8, 12.6, -0.2)]
        sc.add_spline_tube(wing_l, [1.35, 1.2, 0.65], [1.0, 0.9, 0.5], M4, 4, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=6)
    # Tall, broad, unmistakable chiseled pearl-silver War-Maiden leaf spearhead rising to razor apex!
    sc.add_chiseled_blade((0.0, 8.4, 0.0), (0.0, 28.6, 0.0), 5.2, 2.2, M1, 5, side_hint=(1.0, 0.0, 0.0), mid_t=0.38, flare_mid=1.24)
    # Glowing glacial-cyan central rune fuller spine & radiant War-Maiden crystal gem
    sc.sculpt_capsule((0.0, 10.8, 1.7), (0.0, 24.4, 1.1), 1.35, 0.6, M3, 6)
    sc.add_faceted_gem((0.0, 12.0, 2.4), (3.0, 3.8, 1.8), M3, 7, n_sides=6)


def _sculpt_borealis_fang_relic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S16 Relic: Sweeping Curved Ice-Silver Frost-Wyvern Fang with Aurora-Indigo Root Collar."""
    # Ornate aurora-indigo frost-steel trophy root socket & mount ring
    sc.sculpt_ellipsoid((-4.2, 5.4, 0.0), (4.6, 4.0, 4.0), M2, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-3.6, 7.6, 0.0), 4.5, 1.15, M4, 2, rot_mat=rot_z(-16.0) @ rot_x(90.0), n_seg=18, n_sides=6)
    # Bold sweeping ice-silver dragon fang curving cleanly upward & rightward to needle point
    fang_pts = [(-3.6, 7.2, 0.0), (-2.8, 14.2, 0.0), (1.0, 20.4, 0.0), (7.6, 24.4, 0.0)]
    sc.add_spline_tube(fang_pts, [4.0, 3.5, 2.4, 0.65], [3.4, 2.8, 1.9, 0.55], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=10)
    # Glowing glacial-cyan frost-breath energy channel carved along outer spine
    rune_pts = [(-2.0, 9.6, 2.4), (-1.0, 14.8, 2.2), (2.2, 19.6, 1.6), (6.2, 23.0, 0.8)]
    sc.add_spline_tube(rune_pts, [1.2, 1.3, 1.0, 0.45], [0.95, 1.0, 0.8, 0.4], M3, 4, n_rings=14, n_sides=8)
    # Twin small frost icicle barbs jutting near the root collar
    sc.add_crystal_prism((-6.2, 9.6, 0.4), (-0.75, 0.66, 0.0), 4.8, 1.45, M4, 5, n_sides=4)
    sc.add_faceted_gem((-3.6, 6.2, 3.6), (2.2, 2.6, 1.6), M3, 6, n_sides=6)


def _sculpt_borealis_cryo_heart(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S16 Relic: Faceted Glacial-Cyan Wyvern Heart locked in Ice-Silver Rib Talons & Indigo Halo."""
    # Compact aurora-indigo pedestal calyx
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 5.6, 0.0), 5.2, 6.4, M4, 1, flat_caps=True)
    # Multi-faceted glowing glacial-cyan dragon heart core (heart-tapered silhouette!)
    sc.add_faceted_gem((0.0, 14.2, 0.0), (5.8, 7.6, 5.4), M3, 2, n_sides=8)
    # 4 arched ice-silver dragon rib talons clasping around the pulsing cryo heart
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ra), math.sin(ra)
        pts = [
            (cx * 5.2, 5.6, cz * 5.2),
            (cx * 8.6, 13.6, cz * 8.6),
            (cx * 4.8, 21.6, cz * 4.8),
        ]
        sc.add_spline_tube(pts, [1.55, 1.45, 0.85], [1.3, 1.2, 0.75], M1, 3 + ri, n_rings=12, n_sides=6)
    # Twin crossed tilted aurora-indigo frost orbital bands
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.8, 1.0, M2, 7, rot_mat=rot_x(46.0) @ rot_z(24.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.8, 1.0, M2, 8, rot_mat=rot_x(46.0) @ rot_z(-24.0), n_seg=20, n_sides=6)


def _sculpt_borealis_frost_crown(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S16 Relic: Regal Ice-Silver Frost-Wyvern Crown with 5 serrated glacier-crystal horn spires."""
    # Sculpted ice-silver wyvern circlet with aurora-indigo brow band
    sc.add_ring_torus((0.0, 8.2, 0.0), 8.2, 2.2, M1, 1, rot_mat=rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 11.0, 0.0), 8.4, 1.25, M4, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=6)
    # 5 towering serrated frost-crystal wyvern horn tines
    for ti in range(5):
        ang = (ti - 2) * 0.56
        tx, tz = math.sin(ang) * 8.0, math.cos(ang) * 8.0
        h = 12.0 if ti == 2 else (8.8 if abs(ti - 2) == 1 else 6.6)
        sc.add_crystal_prism(
            (tx, 11.0, tz),
            (math.sin(ang) * 0.24, 1.0, math.cos(ang) * 0.16),
            h, 2.0 if ti == 2 else 1.55,
            M2 if ti != 2 else M1, 3 + ti, n_sides=4,
        )
    # Blazing glacial-cyan centerpiece frost diamond + twin side gems
    sc.add_faceted_gem((0.0, 14.8, 8.4), (3.8, 4.8, 2.6), M3, 8, n_sides=6)
    for sx in (-4.6, 4.6):
        sc.add_faceted_gem((sx, 11.4, 6.8), (1.9, 2.3, 1.6), M3, 9, n_sides=6)


def _sculpt_borealis_glacial_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S16 Relic: Ancient Glacial Monolith Rune Tablet crowned by icicles & 6-point frost star."""
    rm = rot_y(-14.0)
    # Thick beveled translucent glacier-ice stone monolith slab
    sc.add_beveled_box((0.0, 12.2, 0.0), (16.0, 17.4, 4.6), 1.1, M1, 1, rot_mat=rm, relief=RELIEF_VORONOI_BASALT)
    # Aurora-indigo frost-steel corner binding brackets top & bottom
    sc.add_beveled_box((0.0, 20.6, 0.0), (17.8, 2.6, 5.4), 0.6, M2, 2, rot_mat=rm)
    sc.add_beveled_box((0.0, 3.8, 0.0), (17.8, 2.6, 5.4), 0.6, M2, 3, rot_mat=rm)
    # Twin sharp icicle crystals sprouting from upper tablet corners
    for sx in (-5.8, 5.8):
        sc.add_crystal_prism((sx, 21.4, 0.0), (sx * 0.03, 1.0, 0.0), 5.4, 1.9, M4, 4, n_sides=6)
    # Proud glowing 6-ray glacial snowflake rune carved on the front face!
    for ri in range(3):
        ra = ri * math.pi / 3.0
        dx, dy = math.cos(ra) * 5.6, math.sin(ra) * 5.6
        sc.sculpt_capsule((-dx, 12.4 - dy, 3.0), (dx, 12.4 + dy, 3.0), 1.0, 1.0, M3, 5 + ri)
    sc.add_faceted_gem((0.0, 12.4, 3.2), (2.6, 2.6, 1.6), M3, 8, n_sides=6)


def _sculpt_skadi_winged_diadem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E9 Relic: Frost-Gold & Pearl-Silver Winged War-Maiden Diadem of Skadi with Aurora Gem."""
    # Sweeping arched golden brow tiara band curving cleanly across front
    brow = [(-7.4, 8.2, -1.6), (-4.6, 9.8, 3.2), (0.0, 12.2, 5.0), (4.6, 9.8, 3.2), (7.4, 8.2, -1.6)]
    sc.add_spline_tube(brow, [1.8, 2.1, 2.5, 2.1, 1.8], [1.4, 1.6, 1.8, 1.6, 1.4], M1, 1, n_rings=18, n_sides=8)
    # Twin soaring pearl-silver & aurora-lavender War-Maiden brow wings flaring dramatically up & out
    for sx in (-1.0, 1.0):
        w_top = [(sx * 5.2, 10.6, 1.8), (sx * 9.8, 16.4, 0.4), (sx * 10.6, 23.8, -1.0)]
        sc.add_spline_tube(w_top, [2.2, 2.1, 0.9], [1.3, 1.15, 0.6], M2, 2, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        w_mid = [(sx * 5.6, 9.6, 1.4), (sx * 9.6, 13.6, 0.0), (sx * 10.2, 18.8, -1.2)]
        sc.add_spline_tube(w_mid, [1.8, 1.65, 0.75], [1.1, 1.0, 0.55], M4, 3, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=6)
        w_low = [(sx * 5.8, 8.4, 0.8), (sx * 8.8, 10.8, -0.4), (sx * 9.0, 14.0, -1.2)]
        sc.add_spline_tube(w_low, [1.5, 1.35, 0.65], [1.0, 0.9, 0.5], M1, 4, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=6)
    # Tall frost-gold centerpiece peak & blazing aurora-lavender teardrop crystal
    sc.add_crystal_prism((0.0, 12.4, 4.6), (0.0, 1.0, 0.05), 8.8, 2.2, M1, 5, n_sides=4)
    sc.add_faceted_gem((0.0, 13.8, 5.8), (3.4, 4.4, 2.2), M3, 6, n_sides=8)


def _sculpt_skadi_valkyrie_aegis(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E9 Relic: Hexagonal Winged Nordic Rune Shield matching Skadi — lavender face, gold rim wings & cyan cross."""
    # Solid flat-topped hexagonal royal-lavender Nordic shield core (unmistakably hexagonal, zero kite taper!)
    sc.sculpt_ellipsoid((0.0, 12.8, 0.0), (8.8, 8.6, 2.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 0.2), (8.6, 8.8, 2.8), M1, 2, n_sides=6)
    # Soft aurora-lavender inner beveled centerpiece plate
    sc.sculpt_ellipsoid((0.0, 12.8, 1.4), (5.6, 5.6, 1.8), M4, 3)
    # Gleaming raised golden hexagonal rim frame locking around the entire perimeter
    sc.add_ring_torus((0.0, 12.8, 0.6), 9.0, 1.65, M2, 4, n_seg=6, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Twin heroic gleaming golden rim wings sweeping proudly upward & outward from upper hex corners!
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 6.4, 17.6, 0.4), (sx * 11.2, 21.6, 0.0), (sx * 10.6, 26.6, -0.4)]
        sc.add_spline_tube(w_hi, [2.1, 1.9, 0.85], [1.3, 1.15, 0.6], M2, 5, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w_lo = [(sx * 7.8, 14.6, 0.2), (sx * 11.6, 17.4, -0.2), (sx * 11.4, 21.0, -0.6)]
        sc.add_spline_tube(w_lo, [1.65, 1.5, 0.7], [1.1, 1.0, 0.55], M2, 6, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=6)
    # Bright glowing ice-cyan Nordic runic cross & diagonal rune forks across the royal-lavender face!
    sc.sculpt_capsule((0.0, 5.4, 2.9), (0.0, 20.2, 2.9), 1.35, 1.35, M3, 7)
    sc.sculpt_capsule((-6.8, 12.8, 2.9), (6.8, 12.8, 2.9), 1.35, 1.35, M3, 8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 16.0, 3.0), (sx * 3.2, 18.8, 2.9), 0.9, 0.75, M3, 9)
    sc.add_faceted_gem((0.0, 12.8, 3.6), (3.4, 3.8, 2.0), M3, 10, n_sides=6)


def _sculpt_skadi_aurora_pinion(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E9 Relic: Lush Overlapping Celestial Fan of Pearl-Silver & Aurora War-Maiden Wing Pinions."""
    # Ornate frost-gold clasp cuff binding the overlapping celestial feathers
    sc.sculpt_capsule((-3.0, 3.2, 0.0), (-1.2, 8.2, 0.0), 3.0, 3.8, M2, 1, flat_caps=True)
    sc.add_ring_torus((-2.0, 7.6, 0.0), 4.0, 1.15, M2, 2, rot_mat=rot_z(-22.0) @ rot_x(90.0), n_seg=16, n_sides=6)
    # Three lush, broad, overlapping curved celestial wing plumes forming a cohesive sweeping crest!
    plumes = [
        ([(-2.2, 7.4, 0.4), (-4.2, 15.6, 0.6), (-3.8, 24.0, 0.4)], 4.0, M1),
        ([(-1.2, 7.8, 0.0), (1.0, 16.4, 0.2), (2.8, 25.4, 0.0)], 4.4, M4),
        ([(-0.2, 7.4, -0.4), (5.0, 13.8, -0.4), (8.2, 20.4, -0.6)], 3.8, M1),
    ]
    for idx, (pts, w, mid) in enumerate(plumes):
        sc.add_spline_tube(pts, [w * 0.72, w, w * 0.42], [1.4, 1.3, 0.65], mid, 3 + idx, relief=RELIEF_FEATHER_BARBS, n_rings=16, n_sides=10)
    # Glowing ice-cyan luminous crystal highlights along the plume crests & clasp brooch
    for gx, gy in [(-3.6, 22.8), (2.6, 24.2), (7.6, 19.6)]:
        sc.add_faceted_gem((gx, gy, 0.8), (2.2, 2.8, 1.6), M3, 6, n_sides=6)
    sc.add_faceted_gem((-1.8, 6.6, 3.2), (2.4, 2.8, 1.7), M3, 7, n_sides=6)


def _sculpt_skadi_rune_seal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E9 Relic: Octagonal Frost-Gold Nordic Rune Seal Medallion with Pearl Ring & Ribbons."""
    # Twin trailing ceremonial frost-gold ribbon tails beneath the seal
    for sx in (-1.0, 1.0):
        rib = [(sx * 2.6, 7.8, -0.4), (sx * 4.4, 4.6, -0.4), (sx * 5.6, 2.2, -0.4)]
        sc.add_spline_tube(rib, [1.5, 1.4, 1.1], [0.9, 0.85, 0.7], M4, 1, n_rings=8, n_sides=6)
    # Outer ornate frost-gold octagonal seal frame & inner pearl-silver rune ring
    sc.add_ring_torus((0.0, 14.6, 0.0), 8.6, 1.85, M1, 2, n_seg=8, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.6, 0.8), 6.4, 1.1, M2, 3, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.6, -0.4), (6.4, 6.4, 2.2), M2, 4)
    # 4 cardinal golden diamond finials around outer perimeter
    for ci in range(4):
        ca = ci * math.pi * 0.5
        sc.add_faceted_gem((math.cos(ca) * 9.6, 14.6 + math.sin(ca) * 9.6, 0.0), (1.9, 1.9, 1.6), M1, 5 + ci, n_sides=4)
    # Blazing aurora-lavender Nordic rune crystal & vertical spear-rune bar on front
    sc.add_faceted_gem((0.0, 14.6, 2.6), (3.8, 4.6, 2.2), M3, 9, n_sides=8)
    sc.sculpt_capsule((0.0, 9.6, 2.8), (0.0, 19.6, 2.8), 0.85, 0.85, M3, 10)


# ==============================================================================
# HELPER CONSTRUCTORS FOR CLEAN DECLARATIVE SPECS
# ==============================================================================

def _arch_sculpt(
    archetype: str,
    mats: dict[int, str],
    *,
    params: dict[str, Any] | None = None,
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]] | None = None,
    yaw: float = -18.0,
    pitch: float = 12.0,
    tilt: float = 0.0,
    spec_mats: set[int] | None = None,
    icon_fill: float = 26.0,
    held_scale: float = 1.0,
) -> dict[str, Any]:
    return {
        "archetype": archetype,
        "params": params or {},
        "mats": mats,
        "emissive": emissive or {},
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": yaw,
        "icon_pitch_deg": pitch,
        "icon_tilt_deg": tilt,
        "icon_fill": icon_fill,
        "held_scale": held_scale,
    }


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
# 64 UNIQUE BATCH 03 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 CRYO-TECH MATERIALS, COMPONENTS & BLUEPRINTS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 03 MATERIALS (craftable from base gamedata)
    # --------------------------------------------------------------------------
    {
        "id": "mat_cryo_ingot",
        "name": "Thỏi Hợp Kim Hàn Băng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.94, 1.0],
        "desc": "Thỏi hợp kim bạc tuyết pha băng lam siêu bền — Vật liệu nền tảng rèn vũ khí đông lạnh, giáp băng và tháp pháo Bắc Cực.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "starlight_blue"},
            params={"form": "ingot"}, emissive={3: EMI_ICE_CYAN}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_permafrost_crystal",
        "name": "Tinh Thể Băng Vĩnh Cửu",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.54, 0.96, 1.0],
        "desc": "Cụm tinh thể băng xanh không bao giờ tan chảy, tỏa hàn khí tinh khiết cung cấp năng lượng cho lõi và pháp cụ băng giá.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "glass_ice", 2: "lollipop_sky", 3: "cyan_core", 4: "silver"},
            params={"form": "crystal"}, emissive={3: EMI_GLACIER}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_coolant_valve",
        "name": "Van Điều Áp Dung Dịch Lạnh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 0.92, 1.0],
        "desc": "Van đồng-bạc có bánh lái điều chỉnh áp suất nitơ lỏng giúp vận hành lò luyện lạnh, xi-lanh và bình nén khí.",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_coolant_valve, {1: "silver", 2: "brass", 3: "cyan_core", 4: "chrono_teal"},
            emissive={3: EMI_ICE_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_frost_capacitor",
        "name": "Tụ Điện Nitơ Lỏng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.94, 1.0],
        "desc": "Lõi tụ điện làm mát bằng nitơ lỏng đạt ngưỡng siêu dẫn tuyệt đối, tích trữ xung lực lớn cho pháo băng và buồng ngưng tụ.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            params={"comp": "reactor"}, emissive={3: EMI_GLACIER}, yaw=-22.0, pitch=15.0,
        ),
    },
    {
        "id": "mat_glacial_plate",
        "name": "Tấm Giáp Thép Băng Tán Đinh",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.48, 0.92, 1.0],
        "desc": "Tấm thép bạc tôi trong băng tuyết được tán đinh kiên cố — Chống ăn mòn nhiệt lạnh cho giáp nặng và vách phòng ngự.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "silver", 2: "hachiware_blue", 3: "cyan_core", 4: "starlight_blue"},
            params={"comp": "plate"}, emissive={3: EMI_ICE_CYAN}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_boreal_lens",
        "name": "Thấu Kính Lăng Trụ Bắc Cực",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.44, 0.98, 0.96],
        "desc": "Thấu kính băng đa diện bọc vành bạc-vàng hội tụ tia cực quang thành luồng năng lượng đóng băng chuẩn xác.",
        "sculpt": _fn_sculpt(
            _sculpt_boreal_prism_lens, {1: "silver", 2: "gold", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_AURORA_CYAN}, yaw=-16.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_cryo_servo",
        "name": "Bộ Truyền Động Thủy Lực Băng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.94, 1.0],
        "desc": "Cơ cấu truyền động thủy lực không đóng băng ở nhiệt độ âm sâu, vận hành tua-bin, tháp pháo và giáp cơ khí Bắc Cực.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            params={"comp": "servo"}, emissive={3: EMI_ICE_CYAN}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_aurora_circuit",
        "name": "Vi Mạch Cực Quang Cấp III",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 0.98, 0.82],
        "desc": "Bo mạch siêu dẫn Cấp III khắc mạch băng lam và tím cực quang điều phối hệ thống tự động cho drone, máy lắp ráp và ổn áp.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "aether_violet"},
            params={"comp": "circuit"}, emissive={3: EMI_AURORA_MINT}, yaw=-24.0, pitch=16.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS-DROP MATERIALS (S16 Borealis & E9 Skadi — wired into optional recipes!)
    {
        "id": "mat_wyvern_frost_scale",
        "name": "Vảy Băng Cự Long Borealis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.44, 0.92, 1.0],
        "desc": "Vảy rồng bạc băng cứng như kim cương rớt từ Cự Long Băng Giá Borealis (S16) — Rèn vách chắn băng và dược tề hộ thuẫn.",
        "sculpt": _fn_sculpt(
            _sculpt_wyvern_frost_scale, {1: "silver", 2: "starlight_blue", 3: "cyan_core", 4: "aether_cyan"},
            emissive={3: EMI_GLACIER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_glacier_ore",
        "name": "Quặng Băng Hà Kết Tinh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.54, 0.96, 1.0],
        "desc": "Khối quặng băng bạc lấp lánh rớt từ Cự Long Băng Giá Borealis (S16) — Đúc lò tôi băng hà và tinh luyện khiên băng phản chấn.",
        "sculpt": _fn_sculpt(
            _sculpt_glacier_ore_chunk, {1: "silver", 2: "starlight_blue", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_GLACIER}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_valkyrie_rime_feather",
        "name": "Lông Vũ Sương Giá Chiến Thần",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.76, 0.88, 1.0],
        "desc": "Lông vũ ánh vàng sương và bạc ngọc trai rớt từ Nữ Thần Chiến Trận Băng Giá Skadi (E9) — Chế hải đăng cực quang và ống tiêm siêu tốc.",
        "sculpt": _fn_sculpt(
            _sculpt_valkyrie_rime_feather, {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "unicorn_pastel"},
            emissive={3: EMI_AURORA_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_aurora_ice_shard",
        "name": "Mảnh Băng Cực Quang Skadi",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.64, 1.0],
        "desc": "Mảnh pha lê băng oải hương viền vàng rớt từ Nữ Thần Chiến Trận Băng Giá Skadi (E9) — Chế bàn quang phổ và tinh dầu tập trung.",
        "sculpt": _fn_sculpt(
            _sculpt_aurora_ice_shard, {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "unicorn_pastel"},
            emissive={3: EMI_AURORA_LAVENDER}, yaw=18.0, pitch=14.0,
        ),
    },

    #    #13..#28 = 16 ADDITIONAL CRAFTABLE CRYO/BOREAL/AURORA MATERIALS (0 dead-ends!)
    {
        "id": "mat_liquid_nitrogen_canister",
        "name": "Bình Nitơ Lỏng Nén Áp",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 0.94, 1.0],
        "desc": "Bình giữ nhiệt vỏ bạc chứa nitơ lỏng áp suất cao cấp nguồn làm lạnh sâu cho két tản nhiệt, lò lạnh và huyết thanh.",
        "sculpt": _fn_sculpt(
            _sculpt_nitrogen_canister, {1: "silver", 2: "brass", 3: "cyan_core", 4: "hachiware_blue"},
            emissive={3: EMI_GLACIER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cryo_coil",
        "name": "Cuộn Làm Lạnh Siêu Dẫn",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.40, 0.94, 1.0],
        "desc": "Cuộn ống xoắn đồng-bạc tuần hoàn khí lạnh siêu dẫn cho buồng ngưng tụ, đài đèn sương giá và tù và triệu hồi Borealis.",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_cooling_coil, {1: "silver", 2: "copper", 3: "cyan_core", 4: "aether_cyan"},
            emissive={3: EMI_ICE_CYAN}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_frost_piston",
        "name": "Xi-Lanh Đẩy Khí Lạnh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.92, 1.0],
        "desc": "Xi-lanh hợp kim băng tạo lực đẩy mạnh mẽ bằng áp suất giãn nở khí lạnh cho tua-bin và ống tiêm quá tải kỹ sư.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "glass_ice"},
            params={"comp": "piston"}, emissive={3: EMI_ICE_CYAN}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_boreal_prism_core",
        "name": "Lõi Quang Phổ Bắc Cực",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.44, 0.98, 0.80],
        "desc": "Cụm tinh thể lục giác khóa trong lồng bạc-vàng tỏa sáng cực quang cung cấp quang năng cho đèn lồng, dược tề và mũi thương Skadi.",
        "sculpt": _fn_sculpt(
            _sculpt_boreal_prism_cage, {1: "silver", 2: "gold", 3: "jade", 4: "brass"},
            emissive={3: EMI_AURORA_MINT}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cryo_turbine",
        "name": "Cánh Quạt Tua-Bin Đông Lạnh",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.44, 0.94, 1.0],
        "desc": "Cánh quạt sáu lá thép bạc quay siêu tốc hút hàn khí để vận hành bàn kỹ sư hàn băng và tinh chất nhật quang Bắc Cực.",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_turbine_wheel, {1: "silver", 2: "lollipop_sky", 3: "cyan_core", 4: "starlight_blue"},
            emissive={3: EMI_ICE_CYAN}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_cryo_radiator",
        "name": "Két Tản Nhiệt Băng Giá",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 0.94, 1.0],
        "desc": "Khối lá tản nhiệt bạc dẫn ống nitơ lạnh giúp cân bằng nhiệt độ trong lò luyện nitơ lỏng và bình nạp mana băng tuyết.",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_radiator_fin, {1: "silver", 2: "brass", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_GLACIER}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_frost_salt_crystal",
        "name": "Tinh Thể Muối Băng Y Học",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 0.96, 1.0],
        "desc": "Chén bạc đầy muối khoáng kết tinh lạnh tan tức thời tạo nền dung môi tinh khiết cho mọi loại bình thuốc hồi phục hàn băng.",
        "sculpt": _fn_sculpt(
            _sculpt_frost_salt_bowl, {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_ICE_CYAN}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_aurora_fiber",
        "name": "Cuộn Sợi Dẫn Cực Quang",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.74, 0.72, 1.0],
        "desc": "Cuộn sợi quang phổ quấn trên trục bạc-vàng truyền tải ánh sáng cực quang cho bảng toàn ảnh, hải đăng và mũi thương Skadi.",
        "sculpt": _fn_sculpt(
            _sculpt_aurora_fiber_spool, {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "unicorn_pastel"},
            emissive={3: EMI_AURORA_CYAN}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_cryo_condenser",
        "name": "Buồng Ngưng Tụ Băng Tuyết",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.44, 0.96, 1.0],
        "desc": "Cặp buồng ngưng tụ hóa lỏng hàn khí áp suất cao phục vụ ống tiêm huyết tương, bình mana nén và tù và Borealis.",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_condenser_chamber, {1: "silver", 2: "brass", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_GLACIER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_permafrost_gear",
        "name": "Bánh Răng Băng Vĩnh Cửu",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.48, 0.94, 1.0],
        "desc": "Bánh răng tám chấu chế từ băng tinh và bạc tuyết quay mượt không ma sát cho bàn kỹ sư, bản vẽ và ống tiêm quá tải.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            params={"comp": "gear", "teeth": 8}, emissive={3: EMI_ICE_CYAN}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_polar_stabilizer",
        "name": "Vòng Ổn Định Từ Cực Bắc",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.48, 0.96, 1.0],
        "desc": "Vòng hồi chuyển bạc-vàng khóa cân bằng trường cực Bắc dùng chế tạo thuốc thợ săn, huyết thanh đêm cực và mũi thương Skadi.",
        "sculpt": _fn_sculpt(
            _sculpt_polar_stabilizer_ring, {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "aether_cyan"},
            emissive={3: EMI_AURORA_CYAN}, yaw=18.0, pitch=18.0,
        ),
    },
    {
        "id": "mat_glacial_bulkhead",
        "name": "Khung Vách Gia Cường Băng Hà",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.46, 0.92, 1.0],
        "desc": "Tấm vách gia cường hình chữ X chịu chấn động cực đại dùng dựng trụ tường băng, vách Borealis và bình khiên băng phản chấn.",
        "sculpt": _fn_sculpt(
            _sculpt_glacial_bulkhead_frame, {1: "silver", 2: "gold", 3: "cyan_core", 4: "hachiware_blue"},
            emissive={3: EMI_ICE_CYAN}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_cryo_spring",
        "name": "Lò Xo Hợp Kim Hàn Băng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.94, 1.0],
        "desc": "Cuộn lò xo băng đàn hồi bền bỉ không giòn gãy dưới băng giá, dùng lắp cuộn đồ án lò lạnh và dược tề cuồng nộ băng.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "lollipop_sky", 2: "silver", 3: "cyan_core", 4: "starlight_blue"},
            params={"comp": "spring"}, emissive={3: EMI_GLACIER}, yaw=24.0, pitch=15.0,
        ),
    },
    {
        "id": "mat_blueprint_borealis_horn",
        "name": "Bản Vẽ Tù Và Băng Long",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.44, 0.94, 1.0],
        "desc": "Bản vẽ kỹ thuật trải rộng trên trục bạc ghi rõ âm học triệu hồi Tù Và Băng Long Borealis và cấu trúc bàn kỹ sư hàn băng.",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_unfurled_blueprint, {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "brass"},
            emissive={3: EMI_ICE_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_blueprint_cryo_forge",
        "name": "Cuộn Đồ Án Lò Nitơ Lỏng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.48, 0.94, 1.0],
        "desc": "Cuộn ống đồ án bịt nắp đồng hoàng kim niêm phong thiết kế áp suất cho Lò Luyện Nitơ Lỏng và Lò Tôi Băng Hà.",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_brass_blueprint_tube, {1: "hachiware_blue", 2: "gold", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_GLACIER}, yaw=20.0, pitch=16.0, tilt=-30.0,
        ),
    },
    {
        "id": "mat_blueprint_skadi_aurora",
        "name": "Bảng Toàn Ảnh Cực Quang Skadi",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.64, 1.0],
        "desc": "Bảng dữ liệu toàn ảnh bạc-vàng tái hiện cổ ngữ triệu hồi Mũi Thương Skadi và kết cấu Bàn Quang Phổ Cực Quang.",
        "sculpt": _fn_sculpt(
            _sculpt_aurora_holo_blueprint_slate, {1: "paladin_ivory", 2: "gold", 3: "void_core", 4: "starlight_blue"},
            emissive={3: EMI_AURORA_LAVENDER}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, CRYO-STIMPACKS & BOREAL ELIXIRS (kind: "consumable")
    #    #29..#34 = 6 Heal / Mana / Dual HP+MP Cryo Tonics (heal 120..185, mana 110..165)
    #    #35..#44 = 10 Combat Stimpacks & Elixirs (100% runtime buff parity, 210..260s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_cryo_heal_tonic",
        "name": "Bình Huyết Thanh Đông Lạnh",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 125,
        "glow": [1.0, 0.34, 0.46],
        "desc": "Hồi ngay 125 HP — Huyết thanh làm lạnh sâu giúp cầm máu tức thì và phục hồi thể lực giữa bão tuyết Bắc Cực.",
        "sculpt": _arch_sculpt(
            "potion", {1: "silver", 2: "gold", 3: "potion_crimson", 4: "glass_ice"},
            params={"shape": "round"}, emissive={3: EMI_CRIMSON}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_cryo_med_syringe",
        "name": "Ống Tiêm Huyết Tương Hàn Băng",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 180,
        "glow": [1.0, 0.30, 0.48],
        "desc": "Hồi ngay 180 HP — Ống tiêm áp suất nitơ lỏng bơm huyết tương phục hồi đậm đặc cứu nguy trong tích tắc.",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_syringe, {1: "silver", 2: "crimson_metal", 3: "crimson_core", 4: "glass_ice"},
            emissive={3: EMI_CRIMSON}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_cryo_mana_flask",
        "name": "Bình Nạp Mana Băng Tuyết",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 115,
        "glow": [0.38, 0.88, 1.0],
        "desc": "Hồi ngay 115 MP — Bình pha lê băng lục giác chứa dung dịch muối lạnh bổ sung dòng chảy ma năng tức thời.",
        "sculpt": _fn_sculpt(
            _sculpt_glacier_decanter, {1: "silver", 2: "hachiware_blue", 3: "potion_sapphire", 4: "glass_ice"},
            emissive={3: EMI_BLUE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_cryo_mana_cell",
        "name": "Bình Nén Mana Nitơ Lỏng",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 165,
        "glow": [0.36, 0.94, 1.0],
        "desc": "Hồi ngay 165 MP — Bình áp suất nitơ lỏng vỏ bạc nạp đầy ma năng cho chuỗi kỹ năng liên hoàn không đứt quãng.",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_dewar_canister, {1: "glass_ice", 2: "gold", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_GLACIER}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_frost_ampoule",
        "name": "Ống Kép Hồi Phục Hàn Băng",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 130,
        "mana": 120,
        "glow": [0.68, 0.72, 1.0],
        "desc": "Hồi ngay 130 HP & 120 MP — Ống nạp song buồng hòa quyện huyết thanh hồng ngọc và tinh chất băng lam tinh khiết.",
        "sculpt": _fn_sculpt(
            _sculpt_dual_cryo_vial, {1: "silver", 2: "potion_crimson", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_ICE_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "cons_dual_aurora_elixir",
        "name": "Chén Thánh Cực Quang Song Năng",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 175,
        "mana": 155,
        "glow": [0.80, 0.62, 1.0],
        "desc": "Hồi ngay 175 HP & 155 MP — Tinh dược trái tim cực quang phục hồi song toàn cả sinh lực lẫn ma năng đỉnh cao.",
        "sculpt": _arch_sculpt(
            "potion", {1: "gold", 2: "unicorn_pastel", 3: "void_core", 4: "glass_ice"},
            params={"shape": "heart"}, emissive={3: EMI_AURORA_LAVENDER}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_glacier_shield",
        "name": "Bình Khiên Băng Phản Chấn",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "cryo_shield",
        "buff_duration": 250.0,
        "heal": 65,
        "glow": [0.44, 0.96, 1.0],
        "desc": "Hồi 65 HP và kích hoạt Khiên Băng Giá (+12 Giáp và +50% Phản sát thương trong 250 giây) — Tinh luyện từ Quặng Băng Hà S16!",
        "sculpt": _fn_sculpt(
            _sculpt_shield_crested_flask, {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_GLACIER}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_frost_overdrive",
        "name": "Ống Tiêm Quá Tải Hàn Băng",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 230.0,
        "mana": 50,
        "glow": [1.0, 0.84, 0.36],
        "desc": "Hồi 50 MP và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Ô Tháp Pháo trong 230 giây) nhờ làm mát siêu dẫn!",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_syringe, {1: "gold", 2: "silver", 3: "gold_core", 4: "chrono_navy"},
            emissive={3: EMI_GOLD}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_borealis_ward",
        "name": "Dược Tề Hộ Thuẫn Băng Long",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 250.0,
        "glow": [0.46, 0.86, 1.0],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 250 giây) — Pha chế từ Vảy Băng Borealis S16!",
        "sculpt": _arch_sculpt(
            "potion", {1: "silver", 2: "starlight_blue", 3: "aether_cyan", 4: "glass_ice"},
            params={"shape": "gourd"}, emissive={3: EMI_BLUE}, yaw=-24.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_skadi_focus",
        "name": "Tinh Dầu Tập Trung Cực Quang",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 260.0,
        "glow": [0.82, 0.62, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 MP/s và giảm 16% tiêu hao MP trong 260 giây) — Chiết xuất từ Mảnh Băng Skadi E9!",
        "sculpt": _fn_sculpt(
            _sculpt_glacier_decanter, {1: "gold", 2: "unicorn_pastel", 3: "void_core", 4: "glass_ice"},
            emissive={3: EMI_AURORA_LAVENDER}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_stim_valkyrie_haste",
        "name": "Ống Tiêm Siêu Tốc Chiến Thần",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 260.0,
        "glow": [0.48, 1.0, 0.78],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 260 giây) — Tinh luyện từ Lông Vũ Sương Giá E9!",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_syringe, {1: "paladin_ivory", 2: "gold", 3: "lime_core", 4: "aether_cyan"},
            emissive={3: EMI_AURORA_MINT}, yaw=-22.0, pitch=14.0, tilt=-40.0,
        ),
    },
    {
        "id": "cons_elixir_polar_surge",
        "name": "Tinh Chất Nhật Quang Bắc Cực",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 230.0,
        "glow": [1.0, 0.76, 0.28],
        "desc": "Kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 HP/s trong 230 giây) nhờ phản ứng nhiệt hạch băng hỏa!",
        "sculpt": _arch_sculpt(
            "potion", {1: "solar_gold", 2: "silver", 3: "flame_core", 4: "glass_ice"},
            params={"shape": "diamond"}, emissive={3: EMI_AMBER}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_aurora_flow",
        "name": "Dược Tề Dòng Chảy Cực Quang",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 240.0,
        "mana": 60,
        "glow": [0.38, 0.98, 0.96],
        "desc": "Hồi 60 MP và kích hoạt Dòng Chảy Aether (+8 MP/s và giảm 20% tiêu hao MP trong 240 giây) giúp xả kỹ năng không nghỉ!",
        "sculpt": _fn_sculpt(
            _sculpt_dual_cryo_vial, {1: "silver", 2: "chrono_teal", 3: "cyan_core", 4: "starlight_blue"},
            emissive={3: EMI_AURORA_CYAN}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_polar_instinct",
        "name": "Huyết Thanh Bản Năng Đêm Cực",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 240.0,
        "glow": [0.94, 0.42, 1.0],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 240 giây) tăng cường phản xạ chuẩn xác trong bão đêm!",
        "sculpt": _arch_sculpt(
            "potion", {1: "aether_violet", 2: "silver", 3: "magenta_core", 4: "glass_ice"},
            params={"shape": "erlenmeyer"}, emissive={3: EMI_MAGENTA}, yaw=-24.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_aurora_hunter",
        "name": "Bình Nén Thợ Săn Băng Nguyên",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 240.0,
        "glow": [0.80, 0.56, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Vô (+30% Sát thương và +18% Chí mạng trong 240 giây) cho những phát bắn xuyên băng chí tử!",
        "sculpt": _fn_sculpt(
            _sculpt_cryo_dewar_canister, {1: "aether_violet", 2: "gold", 3: "void_core", 4: "silver"},
            emissive={3: EMI_AURORA_LAVENDER}, yaw=-26.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_frost_fury",
        "name": "Bình Dược Tề Cuồng Nộ Băng",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 210.0,
        "glow": [1.0, 0.34, 0.46],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 210 giây) thổi bùng uy lực mọi đòn đánh đông lạnh!",
        "sculpt": _fn_sculpt(
            _sculpt_glacier_decanter, {1: "silver", 2: "crimson_metal", 3: "crimson_core", 4: "glass_ice"},
            emissive={3: EMI_CRIMSON}, yaw=-24.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE CRYO-TECH STRUCTURES (kind: "structure")
    #    Uses all 4 struct_ids + all 4 station_styles + 6 bespoke Arctic sculpts
    #    Bright ice-silver / frost-blue / pearl-gold primaries (ZERO dark obsidian!)
    # --------------------------------------------------------------------------
    {
        "id": "struct_cryo_brazier_lantern",
        "name": "Đài Đèn Sương Giá Nitơ 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.46, 0.96, 1.0],
        "desc": "Chuột phải đặt đài đèn ba chân bạc băng tỏa ánh lửa lạnh lam chiếu sáng căn cứ và đấu trường tuyết.",
        "sculpt": _fn_sculpt(
            _sculpt_frost_brazier_lantern, {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_GLACIER}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_boreal_starlight_lantern",
        "name": "Đèn Lồng Tinh Tú Bắc Cực 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "carry",
        "glow": [0.44, 0.98, 0.96],
        "desc": "Chuột phải đặt đèn lồng lục giác viền vàng-bạc hội tụ ánh sáng pha lê băng soi rọi hầm mỏ Bắc Cực.",
        "sculpt": _fn_sculpt(
            _sculpt_boreal_ice_lantern, {1: "gold", 2: "silver", 3: "cyan_core", 4: "hachiware_blue"},
            emissive={3: EMI_AURORA_CYAN}, yaw=20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_skadi_aurora_beacon",
        "name": "Trụ Hải Đăng Cực Quang Skadi 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.80, 0.64, 1.0],
        "desc": "Chuột phải đặt trụ hải đăng có cánh chế tác từ Lông Vũ Skadi E9 tỏa vầng sáng cực quang oải hương rực rỡ.",
        "sculpt": _fn_sculpt(
            _sculpt_aurora_wing_beacon, {1: "paladin_ivory", 2: "gold", 3: "void_core", 4: "unicorn_pastel"},
            emissive={3: EMI_AURORA_LAVENDER}, yaw=-20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_cryo_drafting_bench",
        "name": "Bàn Chế Tác Kỹ Sư Hàn Băng 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.46, 0.94, 1.0],
        "desc": "Chuột phải đặt bàn thiết kế bọc thép bạc băng — Hoạt động như Bàn Chế Tạo lắp ráp trang bị và tháp pháo đông lạnh.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "starlight_blue"},
            params={"station_style": "bench"}, emissive={3: EMI_ICE_CYAN}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_aurora_holo_workbench",
        "name": "Bàn Quang Phổ Cực Quang Skadi 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.82, 0.62, 1.0],
        "desc": "Chuột phải đặt bàn nghiên cứu khảm Mảnh Băng Skadi E9 — Trạm chế tạo thấu kính, vi mạch cực quang và toàn ảnh.",
        "sculpt": _fn_sculpt(
            _sculpt_aurora_cryo_workbench, {1: "silver", 2: "gold", 3: "void_core", 4: "aether_violet"},
            emissive={3: EMI_AURORA_LAVENDER}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_cryo_assembly_fabricator",
        "name": "Máy Lắp Ráp Siêu Lạnh 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.42, 0.98, 0.84],
        "desc": "Chuột phải đặt máy chế tạo tự động làm mát siêu dẫn — Bàn Chế Tạo tối tân của đại sư Kỹ Sư Đông Lạnh.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "chrono_teal"},
            params={"station_style": "fabricator"}, emissive={3: EMI_AURORA_MINT}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_nitrogen_cryo_furnace",
        "name": "Lò Luyện Nitơ Lỏng 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [0.46, 0.96, 1.0],
        "desc": "Chuột phải đặt lò luyện vòm bạc gắn đôi bình nitơ áp suất — Tôi luyện Thỏi Hợp Kim Hàn Băng và vòng ổn định.",
        "sculpt": _fn_sculpt(
            _sculpt_liquid_nitrogen_forge, {1: "silver", 2: "hachiware_blue", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_GLACIER}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_glacier_cryo_forge",
        "name": "Lò Tôi Băng Hà Borealis 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [0.48, 0.94, 1.0],
        "desc": "Chuột phải đặt lò tôi cường hóa từ Quặng Băng Hà S16 — Hoạt động như Lò Nung chuyên luyện kim loại Bắc Cực.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "silver", 2: "lollipop_sky", 3: "cyan_core", 4: "starlight_blue"},
            params={"station_style": "smelter"}, emissive={3: EMI_ICE_CYAN}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_permafrost_shield_pillar",
        "name": "Trụ Tường Băng Vĩnh Cửu 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.46, 0.94, 1.0],
        "desc": "Chuột phải dựng cột tường băng thép kiên cố che chắn cho tuyến tháp pháo và xưởng chế tạo kỹ sư.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "hachiware_blue"},
            params={"station_style": "pillar"}, emissive={3: EMI_ICE_CYAN}, yaw=-22.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_borealis_frost_barrier",
        "name": "Vách Chắn Băng Long Borealis 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.44, 0.96, 1.0],
        "desc": "Chuột phải dựng vách phòng ngự đúc từ Vảy Băng Borealis S16 giăng ba tầng trường lực hàn băng chắn đạn.",
        "sculpt": _fn_sculpt(
            _sculpt_glacial_barrier_wall, {1: "silver", 2: "starlight_blue", 3: "cyan_core", 4: "aether_cyan"},
            emissive={3: EMI_GLACIER}, yaw=16.0, pitch=12.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 10 BOSS SUMMONS & S16/E9 BOSS RELICS
    #    #55..#56 = 2 Boss Summon Idols (craftable strictly from gamedata leaves!)
    #    #57..#60 = 4 S16 Borealis Relics (ice-silver + glacial cyan + aurora indigo)
    #    #61..#64 = 4 E9 Skadi Relics (frost-gold + pearl-silver + aurora lavender + ice-cyan)
    # --------------------------------------------------------------------------
    {
        "id": "summon_s16_borealis_horn",
        "name": "Tù Và Băng Long Borealis",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s16_frost_wyvern_borealis",
        "held_style": "raised",
        "glow": [0.44, 0.96, 1.0],
        "desc": "Chuột phải thổi hồi còi băng giá chấn động bầu trời Bắc Cực để triệu hồi Boss S16: Cự Long Băng Giá Borealis!",
        "sculpt": _fn_sculpt(
            _sculpt_borealis_warhorn_idol, {1: "silver", 2: "starlight_blue", 3: "cyan_core", 4: "aether_cyan"},
            emissive={3: EMI_GLACIER}, yaw=-16.0, pitch=12.0, tilt=-22.0,
        ),
    },
    {
        "id": "summon_e9_skadi_spearhead",
        "name": "Mũi Thương Triệu Hồi Skadi",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e9_glacial_valkyrie_skadi",
        "held_style": "raised",
        "glow": [0.56, 0.96, 1.0],
        "desc": "Chuột phải giương cao mũi thương băng cực quang để triệu hồi Boss Sự Kiện E9: Nữ Thần Chiến Trận Băng Giá Skadi!",
        "sculpt": _fn_sculpt(
            _sculpt_skadi_spearhead_idol, {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "unicorn_pastel"},
            emissive={3: EMI_AURORA_CYAN}, yaw=16.0, pitch=12.0, tilt=-30.0,
        ),
    },
    {
        "id": "relic_s16_borealis_fang",
        "name": "Nanh Băng Cự Long Borealis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.96, 1.0],
        "desc": "Chiến lợi phẩm Boss S16 Cự Long Băng Giá Borealis — Chiếc nanh rồng cong bằng bạc băng khảm vòng cực quang chàm tỏa hàn khí buốt giá.",
        "sculpt": _fn_sculpt(
            _sculpt_borealis_fang_relic, {1: "silver", 2: "starlight_blue", 3: "cyan_core", 4: "aether_cyan"},
            emissive={3: EMI_GLACIER}, yaw=-16.0, pitch=10.0, tilt=-26.0,
        ),
    },
    {
        "id": "relic_s16_cryo_heart",
        "name": "Trái Tim Hàn Băng Borealis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 0.96, 1.0],
        "desc": "Thánh tích Boss S16 Cự Long Băng Giá Borealis — Lõi tim băng tinh đập nhịp trường tồn trong lồng xương bạc và vòng cực quang chàm.",
        "sculpt": _fn_sculpt(
            _sculpt_borealis_cryo_heart, {1: "silver", 2: "starlight_blue", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_ICE_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s16_frost_crown",
        "name": "Vương Miện Băng Tuyết Borealis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.48, 0.96, 1.0],
        "desc": "Thánh tích Boss S16 Cự Long Băng Giá Borealis — Vương miện rồng năm đỉnh băng nhọn bằng bạc tuyết nạm tinh thể cực quang xanh chàm.",
        "sculpt": _fn_sculpt(
            _sculpt_borealis_frost_crown, {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "starlight_blue"},
            emissive={3: EMI_GLACIER}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s16_glacial_tablet",
        "name": "Bia Cổ Ngữ Băng Hà Borealis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.44, 0.94, 1.0],
        "desc": "Thánh tích Boss S16 Cự Long Băng Giá Borealis — Tấm bia băng vĩnh cửu bọc viền chàm cực quang khắc ấn tinh đồ bão tuyết thượng cổ.",
        "sculpt": _fn_sculpt(
            _sculpt_borealis_glacial_tablet, {1: "glass_ice", 2: "starlight_blue", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_ICE_CYAN}, yaw=-14.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e9_skadi_diadem",
        "name": "Vương Miện Cánh Băng Skadi",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.64, 1.0],
        "desc": "Thánh tích Boss E9 Nữ Thần Chiến Trận Băng Giá Skadi — Mão chiến thần bằng vàng sương và bạc ngọc trai đính cánh cực quang oải hương.",
        "sculpt": _fn_sculpt(
            _sculpt_skadi_winged_diadem, {1: "gold", 2: "paladin_ivory", 3: "void_core", 4: "unicorn_pastel"},
            emissive={3: EMI_AURORA_LAVENDER}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e9_valkyrie_aegis",
        "name": "Thuẫn Thánh Chiến Băng Skadi",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.58, 0.94, 1.0],
        "desc": "Chiến lợi phẩm Boss E9 Nữ Thần Chiến Trận Băng Giá Skadi — Tấm khiên lục giác tím cực quang viền cánh vàng rực rỡ khắc thánh tự băng lam.",
        "sculpt": _fn_sculpt(
            _sculpt_skadi_valkyrie_aegis, {1: "aether_violet", 2: "gold", 3: "cyan_core", 4: "unicorn_pastel"},
            emissive={3: EMI_AURORA_CYAN}, yaw=-14.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e9_aurora_pinion",
        "name": "Lông Cánh Cực Quang Skadi",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.52, 0.96, 1.0],
        "desc": "Chiến lợi phẩm Boss E9 Nữ Thần Chiến Trận Băng Giá Skadi — Bó ba lông cánh thiên thần bọc vàng sương rạng ngời sắc oải hương và băng lam.",
        "sculpt": _fn_sculpt(
            _sculpt_skadi_aurora_pinion, {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "aether_violet"},
            emissive={3: EMI_AURORA_CYAN}, yaw=-18.0, pitch=10.0, tilt=-22.0,
        ),
    },
    {
        "id": "relic_e9_frost_rune_seal",
        "name": "Ấn Cổ Ngữ Sương Giá Skadi",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.80, 0.64, 1.0],
        "desc": "Thánh tích Boss E9 Nữ Thần Chiến Trận Băng Giá Skadi — Huy hiệu ấn chương vàng sương lồng vòng bạc ngọc trai phong ấn cổ ngữ Bắc Âu.",
        "sculpt": _fn_sculpt(
            _sculpt_skadi_rune_seal, {1: "gold", 2: "paladin_ivory", 3: "void_core", 4: "aether_cyan"},
            emissive={3: EMI_AURORA_LAVENDER}, yaw=20.0, pitch=16.0,
        ),
    },
]


# ==============================================================================
# 52 ACYCLIC CRAFTING RECIPES
# - All 8 shared materials & both Boss Summons resolve strictly to gamedata_compiled.json!
# - All 28 mat_* items (incl. 4 raw S16/E9 drops) are used in >=1 recipe (0 dead-ends)!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 03 Materials (01..08) ---
    # Strictly rooted in existing gamedata_compiled.json leaves (zero Batch 03 deps, zero boss drops)!
    {
        "result": "mat_cryo_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_iron": 2, "item_bar_aether": 1, "item_crystal_aether": 1},
    },
    {
        "result": "mat_permafrost_crystal",
        "count": 2,
        "station": "station_altar",
        "ing": {"item_crystal_aether": 3, "item_gel": 2, "item_stone": 2},
    },
    {
        "result": "mat_coolant_valve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_steam_valve": 1, "item_bar_copper": 2, "item_crystal_aether": 1},
    },
    {
        "result": "mat_frost_capacitor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "item_crystal_aether": 2, "item_gel": 2},
    },
    {
        "result": "mat_glacial_plate",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_boiler_plate": 1, "item_bar_iron": 2, "item_crystal_aether": 1},
    },
    {
        "result": "mat_boreal_lens",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_prism_lens": 1, "item_crystal_aether": 2, "item_lens": 1},
    },
    {
        "result": "mat_cryo_servo",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_servo_motor": 1, "item_bar_aether": 1, "item_gear_chrono": 1},
    },
    {
        "result": "mat_aurora_circuit",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cyber_circuit": 1, "item_bar_aether": 1, "item_crystal_aether": 2},
    },

    # --- Tier 2: 16 Additional Craftable Cryo/Boreal/Aurora Materials (09..24) ---
    {
        "result": "mat_liquid_nitrogen_canister",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cryo_ingot": 1, "mat_coolant_valve": 1, "item_gel": 2},
    },
    {
        "result": "mat_cryo_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cryo_ingot": 1, "mat_frost_capacitor": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_frost_piston",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_coolant_valve": 1, "mat_glacial_plate": 1, "item_bar_iron": 2},
    },
    {
        "result": "mat_boreal_prism_core",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_permafrost_crystal": 2, "mat_boreal_lens": 1, "item_crystal_aether": 2},
    },
    {
        "result": "mat_cryo_turbine",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_cryo_servo": 1, "mat_frost_piston": 1, "mat_cryo_ingot": 1},
    },
    {
        "result": "mat_cryo_radiator",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_liquid_nitrogen_canister": 1, "mat_glacial_plate": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_frost_salt_crystal",
        "count": 3,
        "station": "station_furnace",
        "ing": {"mat_permafrost_crystal": 1, "item_gel": 3, "item_crystal_aether": 1},
    },
    {
        "result": "mat_aurora_fiber",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_boreal_lens": 1, "mat_aurora_circuit": 1, "item_gel": 2},
    },
    {
        "result": "mat_cryo_condenser",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_cryo_coil": 1, "mat_frost_capacitor": 1, "mat_permafrost_crystal": 1},
    },
    {
        "result": "mat_permafrost_gear",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cryo_ingot": 1, "mat_permafrost_crystal": 1, "item_gear_chrono": 1},
    },
    {
        "result": "mat_polar_stabilizer",
        "count": 1,
        "station": "station_furnace",
        "ing": {"mat_cryo_ingot": 2, "mat_aurora_circuit": 1, "item_bar_aether": 1},
    },
    {
        "result": "mat_glacial_bulkhead",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_glacial_plate": 2, "mat_cryo_ingot": 1, "item_brick": 1},
    },
    {
        "result": "mat_cryo_spring",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cryo_ingot": 1, "mat_cryo_servo": 1, "item_bar_iron": 1},
    },
    {
        "result": "mat_blueprint_borealis_horn",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_permafrost_gear": 1, "mat_cryo_ingot": 1},
    },
    {
        "result": "mat_blueprint_cryo_forge",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_cryo_spring": 1, "mat_coolant_valve": 1},
    },
    {
        "result": "mat_blueprint_skadi_aurora",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_aurora_fiber": 1, "mat_aurora_circuit": 1},
    },

    # --- Tier 3: 16 Consumables, Cryo-Stimpacks & Boreal Elixirs (25..40) ---
    {
        "result": "cons_cryo_heal_tonic",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_frost_salt_crystal": 1, "mat_liquid_nitrogen_canister": 1, "item_gel": 3},
    },
    {
        "result": "cons_cryo_med_syringe",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_cryo_heal_tonic": 1, "mat_cryo_condenser": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_cryo_mana_flask",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_frost_salt_crystal": 1, "mat_cryo_radiator": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_cryo_mana_cell",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_cryo_mana_flask": 1, "mat_cryo_condenser": 1, "mat_frost_capacitor": 1},
    },
    {
        "result": "cons_dual_frost_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_cryo_heal_tonic": 1, "mat_frost_salt_crystal": 2, "mat_permafrost_crystal": 1},
    },
    {
        "result": "cons_dual_aurora_elixir",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_boreal_prism_core": 1, "mat_frost_salt_crystal": 2, "item_bar_aether": 1},
    },
    {
        "result": "cons_elixir_glacier_shield",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_glacier_ore": 2, "mat_glacial_bulkhead": 1, "item_gel": 3},
    },
    {
        "result": "cons_stim_frost_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_frost_piston": 1, "mat_permafrost_gear": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_borealis_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_wyvern_frost_scale": 2, "mat_glacial_plate": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_skadi_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_aurora_ice_shard": 2, "mat_boreal_lens": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_valkyrie_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_valkyrie_rime_feather": 2, "mat_cryo_servo": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_polar_surge",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_cryo_turbine": 1, "item_shard_solar": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_aurora_flow",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aurora_fiber": 1, "mat_permafrost_crystal": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_polar_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_polar_stabilizer": 1, "mat_aurora_circuit": 1, "item_lens": 1},
    },
    {
        "result": "cons_elixir_aurora_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_polar_stabilizer": 1, "mat_boreal_prism_core": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_frost_fury",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cryo_spring": 1, "mat_frost_capacitor": 1, "item_gel": 3},
    },

    # --- Tier 4: 10 Placeable Cryo-Tech Structures (41..50) ---
    {
        "result": "struct_cryo_brazier_lantern",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cryo_coil": 1, "mat_cryo_ingot": 1, "item_torch": 1},
    },
    {
        "result": "struct_boreal_starlight_lantern",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_boreal_prism_core": 1, "mat_boreal_lens": 1, "item_torch": 1},
    },
    {
        "result": "struct_skadi_aurora_beacon",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_valkyrie_rime_feather": 2, "mat_aurora_fiber": 1, "item_torch": 1},
    },
    {
        "result": "struct_cryo_drafting_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_cryo_turbine": 1, "mat_permafrost_gear": 1, "mat_blueprint_borealis_horn": 1},
    },
    {
        "result": "struct_aurora_holo_workbench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_aurora_ice_shard": 2, "mat_aurora_circuit": 1, "mat_blueprint_skadi_aurora": 1},
    },
    {
        "result": "struct_cryo_assembly_fabricator",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_cryo_servo": 2, "mat_aurora_circuit": 1, "mat_frost_capacitor": 1},
    },
    {
        "result": "struct_nitrogen_cryo_furnace",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_liquid_nitrogen_canister": 2, "mat_cryo_radiator": 1, "mat_blueprint_cryo_forge": 1},
    },
    {
        "result": "struct_glacier_cryo_forge",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_glacier_ore": 2, "mat_cryo_ingot": 2, "mat_blueprint_cryo_forge": 1},
    },
    {
        "result": "struct_permafrost_shield_pillar",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_glacial_bulkhead": 2, "mat_cryo_ingot": 1},
    },
    {
        "result": "struct_borealis_frost_barrier",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_glacial_bulkhead": 1, "mat_wyvern_frost_scale": 2, "mat_permafrost_crystal": 1},
    },

    # --- Tier 5: 2 Boss Summon Idols (51..52, strictly craftable from gamedata_compiled.json leaves!) ---
    {
        "result": "summon_s16_borealis_horn",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_cryo_condenser": 1,
            "mat_cryo_coil": 2,
            "mat_blueprint_borealis_horn": 1,
            "mat_cryo_ingot": 2,
        },
    },
    {
        "result": "summon_e9_skadi_spearhead",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_boreal_prism_core": 1,
            "mat_polar_stabilizer": 1,
            "mat_aurora_fiber": 2,
            "mat_blueprint_skadi_aurora": 1,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 03 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
