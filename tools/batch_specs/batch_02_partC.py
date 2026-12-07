"""Batch 02 Part C: Điện Từ Tesla & Quang Học Lăng Kính —
Materials, Electro-Optic Tech Components, Consumables, Structures & S15/E8 Boss Relics.

EXACTLY 64 unique Pixel-PBR 2D3D items + 52 acyclic crafting recipes:
  - 28 Electro-Optic Materials, Components & Blueprints:
      * 8 required shared Batch 02 materials (craftable strictly from base gamedata_compiled.json)
      * 4 raw Boss-Drop materials from S15 Voltaris & E8 Neon-Mantis (wired into optional non-blocking recipes)
      * 16 additional craftable Tesla/Prism/Cyber materials (0 dead-end materials)
  - 16 Consumables, Electro-Stimpacks & Elixirs:
      * 6 Heal / Mana / Dual HP+MP plasma tonics & ampoules
      * 10 Combat Stimpacks & Elixirs covering all 9 valid buff_ids (buff_duration 180..240s)
  - 10 Placeable Electro-Optic Structures (torch_brazier, workbench, wall_pillar, furnace)
  - 10 Boss Summons & Relics:
      * 2 Boss Summon Idols (S15 Đại Pháp Sư Điện Từ Voltaris & E8 Bọ Ngựa Cơ Khí Neon-Mantis)
      * 8 Boss Drop Relics (4 S15 Voltaris + 4 E8 Neon-Mantis)
"""
from __future__ import annotations

import math
from typing import Any

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_CHITIN,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NONE,
    RELIEF_VORONOI_BASALT,
    rot_x,
    rot_y,
    rot_z,
)

# Material slot constants matching lib_expansion_archetypes
M1, M2, M3, M4 = 1, 2, 3, 4

# Selective HDR Emissive core color pairs: (bright_peak_rgb, mid_glow_rgb)
EMI_CYAN = ((176, 248, 255), (48, 198, 248))
EMI_GOLD = ((255, 244, 158), (232, 178, 42))
EMI_AMBER = ((255, 224, 112), (244, 134, 28))
EMI_FLAME = ((255, 212, 94), (238, 96, 26))
EMI_CRIMSON = ((255, 136, 152), (232, 42, 68))
EMI_LIME = ((192, 255, 128), (74, 224, 72))
EMI_MINT = ((168, 255, 214), (48, 218, 156))
EMI_VIOLET = ((222, 168, 255), (146, 72, 236))
EMI_BLUE = ((162, 218, 255), (58, 134, 248))
EMI_MAGENTA = ((255, 172, 242), (234, 58, 206))


# ==============================================================================
# BESPOKE 3D PIXEL-PBR SCULPTORS (TESLA ELECTRO-OPTICS & NEON CYBER-TECH)
# ==============================================================================

def _sculpt_voltaic_cell(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ribbed golden-cyan high-voltage Voltaic battery cylinder with brass terminals & plasma core."""
    # Heavy steel bottom cap & stepped insulator ring
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 6.2, 0.0), 6.0, 6.2, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 6.4, 0.0), 6.5, 1.15, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Recessed glowing cyan plasma charge core cylinder
    sc.sculpt_capsule((0.0, 6.8, 0.0), (0.0, 17.6, 0.0), 5.0, 5.0, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # 4 vertical golden protective conductor ribs around the core
    for ri in range(4):
        ra = ri * math.pi * 0.5 + math.pi * 0.25
        rx, rz = math.cos(ra) * 5.4, math.sin(ra) * 5.4
        sc.sculpt_capsule((rx, 6.4, rz), (rx, 18.0, rz), 1.05, 1.05, M1, 4 + ri)
    # Equatorial brass clamp band & positive stepped terminal crown
    sc.add_ring_torus((0.0, 12.2, 0.0), 5.9, 1.0, M4, 8, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 18.0, 0.0), 6.5, 1.15, M1, 9, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 18.4, 0.0), (0.0, 21.4, 0.0), 5.6, 4.8, M2, 10, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.4, 0.0), (0.0, 24.4, 0.0), 2.8, 2.6, M1, 11, flat_caps=True)
    sc.add_faceted_gem((0.0, 12.2, 5.8), (2.4, 3.2, 1.5), M3, 12, n_sides=6)


def _sculpt_prism_dust_shard(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Fluted silver optical crucible tray overflowing with glowing faceted prismatic crystal dust."""
    # Wide beveled silver apothecary crucible bowl
    sc.sculpt_capsule((0.0, 3.6, 0.0), (0.0, 8.6, 0.0), 5.8, 9.6, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 8.8, 0.0), 9.4, 1.4, M4, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Mound of sparkling violet-cyan refracting dust
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (8.2, 4.4, 8.2), M2, 3, relief=RELIEF_VORONOI_BASALT)
    # Cluster of faceted prismatic shards rising from the powder mound
    spires = [
        ((0.0, 14.8, 0.0), (3.4, 4.8, 3.4), M3),
        ((-4.2, 13.4, 2.2), (2.4, 3.2, 2.4), M3),
        ((4.4, 13.0, -1.6), (2.5, 3.4, 2.5), M2),
        ((1.2, 13.2, 4.0), (2.1, 2.8, 2.1), M3),
        ((-2.4, 12.8, -3.4), (2.2, 2.8, 2.2), M2),
    ]
    for idx, (pos, rad, mid) in enumerate(spires):
        sc.add_faceted_gem(pos, rad, mid, 4 + idx, n_sides=6)


def _sculpt_plasma_gel_cell(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bubbling neon-magenta plasma gel containment sphere locked in cyber-obsidian arc clamps."""
    # Heavy circular dark containment cradle base
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 6.0, 0.0), 7.2, 6.2, M1, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 6.0, 0.0), 6.8, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Central glowing caustic plasma gel orb + bubbling droplets
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (7.2, 7.2, 7.2), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    for bx, by, bz, br in [(-3.4, 17.6, 3.6, 2.0), (4.0, 15.2, 4.2, 1.8), (0.6, 19.6, 1.4, 2.1)]:
        sc.sculpt_ellipsoid((bx, by, bz), (br, br, br), M3, 4)
    # 3 curved cyber-obsidian claw brackets gripping the gel orb
    for ci in range(3):
        ca = ci * math.tau / 3.0 + 0.4
        cx, cz = math.cos(ca), math.sin(ca)
        pts = [
            (cx * 6.4, 6.0, cz * 6.4),
            (cx * 9.0, 13.2, cz * 9.0),
            (cx * 5.8, 20.4, cz * 5.8),
        ]
        sc.add_spline_tube(pts, [1.4, 1.25, 0.95], [1.2, 1.1, 0.85], M1, 5 + ci, n_rings=12, n_sides=6)
    sc.add_ring_torus((0.0, 21.0, 0.0), 4.6, 1.0, M2, 8, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)


def _sculpt_capacitor_bank(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin high-voltage electrolyte capacitors mounted on a steel busbar with copper spark bridge."""
    # Stepped beveled steel busbar chassis
    sc.add_beveled_box((0.0, 4.4, 0.0), (18.4, 4.2, 9.6), 0.8, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    # Twin tall cylindrical capacitor drums
    for idx, sx in enumerate((-5.0, 5.0)):
        sc.sculpt_capsule((sx, 6.2, 0.0), (sx, 19.2, 0.0), 4.2, 4.1, M1, 2 + idx, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (9.2, 16.0):
            sc.add_ring_torus((sx, ry, 0.0), 4.5, 0.95, M2, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        sc.sculpt_capsule((sx, 19.4, 0.0), (sx, 22.0, 0.0), 2.1, 1.8, M2, 5, flat_caps=True)
    # Arched glowing electric plasma bridge connecting the twin top terminals
    arc_pts = [(-5.0, 21.6, 0.0), (-2.2, 24.4, 0.8), (2.2, 22.4, -0.6), (5.0, 21.6, 0.0)]
    sc.add_spline_tube(arc_pts, [1.1, 1.35, 1.35, 1.1], [1.0, 1.2, 1.2, 1.0], M3, 6, n_rings=14, n_sides=8)
    sc.add_faceted_gem((0.0, 13.2, 4.4), (2.5, 3.0, 1.6), M3, 7, n_sides=6)


def _sculpt_fiber_waveguide(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flanged silver optical fiber-optic waveguide drum spooled with luminous cyan photonic strands."""
    # Twin side reel flanges
    for idx, sx in enumerate((-7.4, 7.4)):
        sc.sculpt_capsule((sx - 0.9, 13.0, 0.0), (sx + 0.9, 13.0, 0.0), 8.2, 8.2, M1, 1 + idx, flat_caps=True)
        sc.add_ring_torus((sx, 13.0, 0.0), 8.2, 1.2, M4, 3, rot_mat=rot_y(90.0), n_seg=20, n_sides=6)
    # Wound translucent/glowing waveguide coil rings across the spool axle
    for ci in range(5):
        cx = -5.2 + ci * 2.6
        mat_id = M3 if ci % 2 == 1 else M2
        sc.add_ring_torus((cx, 13.0, 0.0), 6.4, 1.45, mat_id, 4 + ci, rot_mat=rot_y(90.0), n_seg=18, n_sides=8)
    # Trailing optical fiber plug lead looping from bottom
    lead = [(0.0, 6.2, 4.0), (4.2, 4.2, 6.0), (8.6, 6.8, 5.2)]
    sc.add_spline_tube(lead, [1.15, 1.05, 1.1], [1.1, 1.0, 1.0], M3, 9, n_rings=10, n_sides=6)
    sc.add_faceted_gem((9.2, 7.2, 5.2), (1.8, 1.8, 1.8), M1, 10, n_sides=6)


def _sculpt_neon_tube_array(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Trio of parallel glowing neon plasma discharge tubes clamped in obsidian electrode brackets."""
    # Bottom & top beveled obsidian electrode manifolds
    sc.add_beveled_box((0.0, 4.8, 0.0), (16.8, 4.0, 7.4), 0.8, M1, 1)
    sc.add_beveled_box((0.0, 21.4, 0.0), (16.8, 4.0, 7.4), 0.8, M1, 2)
    # 3 glowing neon plasma glass tubes with stepped brass collars
    for ti, tx in enumerate((-5.4, 0.0, 5.4)):
        sc.sculpt_capsule((tx, 6.4, 0.0), (tx, 19.8, 0.0), 2.1, 2.1, M3, 3 + ti, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        for ry in (7.4, 18.8):
            sc.add_ring_torus((tx, ry, 0.0), 2.55, 0.8, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Mid stabilizer brace bar across rear/front
    sc.add_beveled_box((0.0, 13.1, -1.6), (15.6, 2.2, 3.2), 0.5, M4, 7)
    for sx in (-6.8, 6.8):
        sc.sculpt_capsule((sx, 23.2, 0.0), (sx, 25.0, 0.0), 1.1, 0.9, M2, 8, flat_caps=True)


def _sculpt_laser_diode(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Precision finned heatsink laser emitter diode with rear gold pins & glowing crimson aperture."""
    # Twin rear gold contact pins
    for px in (-2.4, 2.4):
        sc.sculpt_capsule((px, 2.2, 0.0), (px, 6.4, 0.0), 1.0, 0.95, M2, 1, flat_caps=True)
    # Heavy machined dark-steel diode body
    sc.sculpt_capsule((0.0, 6.0, 0.0), (0.0, 19.2, 0.0), 5.0, 4.8, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # 3 wide machined heatsink cooling fins
    for fi, fy in enumerate((8.8, 12.6, 16.4)):
        sc.add_ring_torus((0.0, fy, 0.0), 6.2, 1.15, M4 if fi != 1 else M2, 3 + fi, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Tapered collimating lens shroud & glowing focused laser crystal tip
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 22.8, 0.0), 4.6, 3.2, M2, 6, flat_caps=True)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 6.2, 2.5, M3, 7, n_sides=6)
    sc.add_ring_torus((0.0, 22.6, 0.0), 3.4, 0.85, M4, 8, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)


def _sculpt_superconductor_ring(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cryogenic superconducting dark-steel toroid with 4 braided copper clamps & Meissner flux gem."""
    rm = rot_x(26.0) @ rot_y(16.0)
    # Heavy main superconducting ring
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.2, 2.35, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Inner glowing cyan quantum flux band
    sc.add_ring_torus((0.0, 13.0, 0.0), 6.1, 0.95, M3, 2, rot_mat=rm, n_seg=20, n_sides=6)
    # 4 heavy copper cryo-coil clamp collars distributed around ring
    for ci in range(4):
        ca = ci * math.pi * 0.5 + 0.35
        pt = rm @ (math.cos(ca) * 8.2, math.sin(ca) * 8.2, 0.0)
        sc.sculpt_ellipsoid((float(pt[0]), 13.0 + float(pt[1]), float(pt[2])), (2.7, 2.7, 2.9), M2, 3 + ci)
    # Levitating faceted Meissner crystal suspended dead-center
    sc.add_faceted_gem((0.0, 13.0, 0.4), (3.6, 4.2, 3.4), M3, 7, n_sides=8)


def _sculpt_transformer_block(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy stepped E-core high-voltage Tesla step-up transformer with twin bobbins & spark horns."""
    # Laminated steel E-core housing
    sc.add_beveled_box((0.0, 10.6, 0.0), (17.2, 13.6, 9.8), 1.1, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    # Twin proud copper primary/secondary winding bobbins on front & sides
    for idx, sx in enumerate((-4.4, 4.4)):
        sc.sculpt_capsule((sx, 5.4, 2.6), (sx, 15.8, 2.6), 3.3, 3.3, M2, 2 + idx, flat_caps=True)
        for ry in (7.8, 10.6, 13.4):
            sc.add_ring_torus((sx, ry, 2.6), 3.6, 0.75, M1, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Twin stepped porcelain-bronze high-voltage insulator bushings rising from top
    for sx in (-5.0, 5.0):
        sc.sculpt_capsule((sx, 17.0, 0.0), (sx, 22.8, 0.0), 2.1, 1.5, M1, 5, flat_caps=True)
        for ry in (18.8, 21.0):
            sc.add_ring_torus((sx, ry, 0.0), 2.5, 0.75, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx, 23.4, 0.0), (2.0, 2.0, 2.0), M3, 7)
    # Central glowing golden arc core between terminals
    sc.sculpt_capsule((-4.2, 23.4, 0.0), (4.2, 23.4, 0.0), 1.0, 1.0, M3, 8)


def _sculpt_prism_crystal_lens(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hexagonal beveled optical reflector mirror cradled in dual gold-silver gimbal trunnions."""
    # Lower precision tripod mounting stem
    sc.add_beveled_box((0.0, 3.6, 0.0), (11.2, 3.0, 7.6), 0.7, M4, 1)
    for sx in (-6.8, 6.8):
        pts = [(sx * 0.55, 4.6, 0.0), (sx * 1.05, 10.8, 0.0), (sx * 1.0, 15.4, 0.0)]
        sc.add_spline_tube(pts, [1.4, 1.3, 1.2], [1.3, 1.2, 1.1], M2, 2, n_rings=10, n_sides=6)
    # Octagonal/hexagonal framed optical mirror platter tilted slightly forward
    rm = rot_x(-12.0)
    sc.add_ring_torus((0.0, 15.6, 0.0), 7.6, 1.65, M1, 3, rot_mat=rm, n_seg=6, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.6, -0.4), (6.4, 6.4, 2.4), M4, 4, local_rot=rm)
    sc.add_faceted_gem((0.0, 15.6, 1.4), (5.4, 5.4, 2.2), M3, 5, n_sides=6)
    # Top calibration sight finial
    sc.sculpt_ellipsoid((0.0, 23.8, -0.8), (1.8, 1.8, 1.8), M1, 6)


def _sculpt_cyber_injector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sleek cyber-optic auto-injector stimpack with finger flanges, armored barrel & neon serum spine."""
    # Ergonomic T-plunger & twin cyber finger grips
    sc.add_beveled_box((0.0, 3.4, 0.0), (9.8, 2.4, 3.4), 0.6, M4, 1)
    sc.sculpt_capsule((0.0, 4.0, 0.0), (0.0, 8.8, 0.0), 2.1, 2.2, M2, 2)
    # Armored hexagonal injector chassis with wide twin side rails
    sc.add_beveled_box((0.0, 13.6, -0.8), (8.6, 10.4, 4.6), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Proud glowing neon serum ampoule tube along front spine (+Z)
    sc.sculpt_capsule((0.0, 9.2, 2.0), (0.0, 18.2, 2.0), 2.75, 2.75, M3, 4, relief=RELIEF_GEL_CAUSTIC)
    for ry in (10.6, 16.8):
        sc.add_ring_torus((0.0, ry, 0.6), 4.6, 0.95, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Tapered injector collar & micro-needle emitter tip
    sc.sculpt_capsule((0.0, 18.8, 0.0), (0.0, 22.0, 0.0), 3.4, 1.6, M4, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 1.0, 0.45, M2, 7)


def _sculpt_electrolyte_pod(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hexagonal armored cyber-electrolyte canister with top pull-ring & glowing vertical energy bands."""
    # Tapered hexagonal body
    sc.sculpt_capsule((0.0, 3.0, 0.0), (0.0, 5.6, 0.0), 6.2, 6.8, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 18.0, 0.0), 6.8, 6.4, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Twin glowing diagnostic electrolyte windows on front-left & front-right
    for sx in (-2.9, 2.9):
        sc.sculpt_capsule((sx, 7.6, 5.2), (sx, 16.2, 5.2), 1.55, 1.55, M3, 3, relief=RELIEF_GEL_CAUSTIC)
    # Heavy shoulder collar & twin side bumper bars
    sc.add_ring_torus((0.0, 17.8, 0.0), 6.8, 1.25, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 6.2, 0.0), 6.9, 1.1, M2, 5, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Stepped valve turret & pull-pin ring on top
    sc.sculpt_capsule((0.0, 18.4, 0.0), (0.0, 21.8, 0.0), 4.2, 3.2, M4, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 23.2, 0.0), 2.8, 0.85, M2, 7, n_seg=14, n_sides=6)


def _sculpt_plasma_ampoule_dual(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin-chamber parallel HP+MP plasma ampoule joined by armored silver bridge & glowing caps."""
    # Lower manifold connector bridge
    sc.add_beveled_box((0.0, 4.4, 0.0), (14.4, 3.6, 6.4), 0.8, M4, 1)
    # Left chamber (M2 secondary liquid - e.g. ruby HP or cyan) & Right chamber (M3 emissive plasma)
    sc.sculpt_capsule((-4.2, 6.0, 0.0), (-4.2, 18.8, 0.0), 3.3, 3.2, M2, 2, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((4.2, 6.0, 0.0), (4.2, 18.8, 0.0), 3.3, 3.2, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # Mid metallic reinforcement bands around both tubes
    for sx in (-4.2, 4.2):
        sc.add_ring_torus((sx, 12.4, 0.0), 3.7, 0.9, M1, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Upper twin-port mixing cap & central drinking nozzle
    sc.add_beveled_box((0.0, 19.6, 0.0), (14.0, 3.4, 6.2), 0.8, M1, 5)
    sc.sculpt_capsule((0.0, 21.0, 0.0), (0.0, 24.4, 0.0), 2.6, 2.0, M4, 6, flat_caps=True)
    sc.add_faceted_gem((0.0, 12.4, 2.8), (2.2, 2.8, 1.6), M3, 7, n_sides=6)


def _sculpt_prism_flask_tall(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Faceted hexagonal optical crystal elixir carafe with stepped silver collar & beveled stopper."""
    # Flared octagonal crystal plinth
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.2, 0.0), 5.6, 6.2, M1, 1, flat_caps=True)
    # Faceted glowing diamond-prism vessel core
    sc.add_faceted_gem((0.0, 11.4, 0.0), (7.0, 7.6, 7.0), M3, 2, n_sides=6)
    # Protective metallic lattice cage ribs flanking the crystal
    for ri in range(3):
        ra = ri * math.tau / 3.0 + 0.5
        rx, rz = math.cos(ra) * 6.8, math.sin(ra) * 6.8
        pts = [(rx * 0.82, 4.8, rz * 0.82), (rx * 1.06, 11.4, rz * 1.06), (rx * 0.56, 18.0, rz * 0.56)]
        sc.add_spline_tube(pts, [1.0, 1.05, 0.9], [0.95, 1.0, 0.85], M2, 3 + ri, n_rings=10, n_sides=6)
    # Slender neck & faceted gem stopper
    sc.add_ring_torus((0.0, 18.2, 0.0), 3.8, 1.0, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 18.6, 0.0), (0.0, 21.8, 0.0), 2.6, 2.4, M4, 7, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.6, 0.0), (2.8, 2.6, 2.8), M2, 8, n_sides=6)


def _sculpt_tesla_street_pylon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall silver-cobalt Tesla arc lighting tower with 3 ascending copper rings & plasma crown."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (13.6, 3.4, 13.6), 0.8, M4, 1)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 19.6, 0.0), 3.0, 1.7, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for ri, (ry, rr) in enumerate([(8.4, 6.2), (12.0, 5.1), (15.6, 4.0)]):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.05, M2 if ri % 2 == 0 else M1, 3 + ri, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Twin sweeping arc prongs cradling top electric sphere
    for sx in (-1.0, 1.0):
        pts = [(sx * 3.6, 16.0, 0.0), (sx * 5.8, 20.6, 0.0), (sx * 3.8, 24.4, 0.0)]
        sc.add_spline_tube(pts, [1.1, 1.0, 0.8], [1.0, 0.9, 0.75], M2, 6, n_rings=10, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (3.8, 4.0, 3.8), M3, 7, n_sides=8)


def _sculpt_prism_beacon_lantern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Suspended octagonal optical prism beacon with 4 tilted gold mirror petals & glowing crystal."""
    sc.add_beveled_box((0.0, 3.6, 0.0), (12.2, 3.0, 12.2), 0.7, M4, 1)
    # Central faceted beacon crystal
    sc.add_faceted_gem((0.0, 13.0, 0.0), (4.8, 6.8, 4.8), M3, 2, n_sides=6)
    # 4 outward-tilted prismatic reflector mirror fins
    for fi in range(4):
        fa = fi * math.pi * 0.5 + math.pi * 0.25
        fx, fz = math.cos(fa) * 6.8, math.sin(fa) * 6.8
        rm = rot_y(-math.degrees(fa)) @ rot_z(-16.0)
        sc.add_beveled_box((fx, 13.2, fz), (1.8, 10.6, 4.2), 0.45, M1 if fi % 2 == 0 else M2, 3 + fi, rot_mat=rm)
    # Crown reflector ring & finial
    sc.add_ring_torus((0.0, 20.2, 0.0), 5.6, 1.15, M1, 7, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 23.0, 0.0), (2.4, 2.8, 2.4), M2, 8, n_sides=6)


def _sculpt_neon_street_lamp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sleek twin-arch cyberpunk neon plaza lamp with cantilevered glowing magenta discharge bars."""
    sc.add_beveled_box((-2.4, 3.6, 0.0), (9.8, 3.2, 9.8), 0.7, M1, 1)
    sc.sculpt_capsule((-2.4, 5.0, 0.0), (-2.4, 22.4, 0.0), 2.2, 1.6, M4, 2, relief=RELIEF_FLUTED_ARMOR)
    # Angled futuristic cantilever hood arm reaching +X
    arm = [(-2.4, 21.6, 0.0), (1.0, 24.4, 0.0), (7.6, 22.8, 0.0)]
    sc.add_spline_tube(arm, [1.5, 1.4, 1.2], [1.4, 1.3, 1.1], M2, 3, n_rings=12, n_sides=6)
    # Sleek beveled lamp visor housing + glowing dual neon plasma bars
    sc.add_beveled_box((5.2, 21.4, 0.0), (9.6, 2.4, 5.8), 0.5, M1, 4, rot_mat=rot_z(-12.0))
    sc.sculpt_capsule((1.6, 19.6, 0.0), (8.8, 18.2, 0.0), 1.85, 1.65, M3, 5)
    # Vertical neon accent strip down the column shaft
    sc.sculpt_capsule((-2.4, 7.6, 2.1), (-2.4, 18.4, 2.1), 0.95, 0.95, M3, 6)
    sc.add_ring_torus((-2.4, 12.6, 0.0), 2.8, 0.85, M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _sculpt_laser_bench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Precision optical laser calibration workbench with emitter turret, prism target & beam."""
    rm = rot_y(14.0)
    # Sturdy dual-pedestal dark steel laboratory table
    for sx in (-6.8, 6.8):
        sc.add_beveled_box((sx, 6.8, 0.0), (3.8, 10.6, 9.4), 0.7, M4, 1, rot_mat=rm)
    sc.add_beveled_box((0.0, 12.8, 0.0), (19.6, 3.2, 11.8), 0.7, M1, 2, rot_mat=rm)
    # Left optical laser turret housing
    sc.add_beveled_box((-6.4, 16.8, 0.0), (5.2, 5.2, 5.2), 0.7, M2, 3)
    sc.sculpt_capsule((-4.2, 17.4, 0.0), (-1.4, 17.4, 0.0), 1.6, 1.2, M4, 4, flat_caps=True)
    # Right triangular/faceted prism target & mirror mount
    sc.add_faceted_gem((6.2, 17.4, 0.0), (3.2, 4.0, 3.2), M2, 5, n_sides=6)
    # Bright glowing horizontal laser beam linking emitter to prism + deflected upward beam!
    sc.sculpt_capsule((-1.6, 17.4, 0.0), (5.2, 17.4, 0.0), 1.05, 1.05, M3, 6)
    sc.sculpt_capsule((6.2, 17.8, 0.0), (8.6, 23.4, 0.0), 0.95, 0.75, M3, 7)


def _sculpt_induction_furnace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Domed silver-gold electro-induction furnace ringed by glowing solar-amber heating coils."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (16.2, 3.4, 14.2), 0.8, M4, 1)
    # Central cylindrical crucible core
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 17.8, 0.0), 6.4, 6.0, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # 3 proud glowing induction heating rings wrapping the crucible
    for ri, ry in enumerate((8.2, 12.2, 16.2)):
        sc.add_ring_torus((0.0, ry, 0.0), 7.2, 1.15, M2 if ri != 1 else M3, 3 + ri, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing molten crucible heart peeking through front aperture & domed exhaust cap
    sc.sculpt_ellipsoid((0.0, 12.2, 5.6), (3.6, 4.4, 2.2), M3, 6)
    sc.sculpt_ellipsoid((0.0, 18.2, 0.0), (6.0, 3.6, 6.0), M2, 7)
    sc.sculpt_capsule((0.0, 20.6, 0.0), (0.0, 24.4, 0.0), 2.4, 1.8, M4, 8, flat_caps=True)


def _sculpt_arc_barrier_wall(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Electrified cyber-optic defensive barrier with twin armored pylons & glowing plasma lattice."""
    sc.add_beveled_box((0.0, 3.8, 0.0), (18.6, 3.6, 8.8), 0.8, M4, 1)
    # Twin flanking armored cyber pylons
    for idx, sx in enumerate((-7.2, 7.2)):
        sc.add_beveled_box((sx, 12.8, 0.0), (4.2, 16.4, 6.8), 0.7, M1, 2 + idx, relief=RELIEF_FLUTED_ARMOR)
        sc.add_faceted_gem((sx, 22.0, 0.0), (2.2, 2.6, 2.2), M2, 4, n_sides=6)
    # 3 glowing horizontal cyber-plasma energy forcefield rails spanning the gap
    for ry in (8.6, 13.0, 17.4):
        sc.sculpt_capsule((-5.2, ry, 0.0), (5.2, ry, 0.0), 1.35, 1.35, M3, 5)
    # Central floating diamond lock sigil
    sc.add_faceted_gem((0.0, 13.0, 1.4), (3.2, 4.2, 1.8), M2, 6, n_sides=4)


def _sculpt_voltaris_beacon_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Monumental Boss S15 Summon: Lightning Rod Beacon of Archon Voltaris."""
    # Stepped obsidian & gold lightning altar base
    sc.add_beveled_box((0.0, 3.6, 0.0), (13.4, 3.8, 10.6), 0.9, M4, 1)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 22.6, 0.0), 2.5, 1.4, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # 3 stepped cobalt-gold Tesla coil rings ascending the spire
    for ri, (ry, rr) in enumerate([(9.4, 6.0), (13.4, 5.0), (17.2, 4.0)]):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.05, M2 if ri % 2 == 0 else M1, 3 + ri, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Twin curved royal golden arc-horns reaching skyward
    for sx in (-1.0, 1.0):
        pts = [(sx * 4.4, 14.4, 0.0), (sx * 8.2, 21.8, 0.0), (sx * 5.2, 29.4, 0.0)]
        sc.add_spline_tube(pts, [1.5, 1.35, 0.85], [1.3, 1.15, 0.75], M1, 6, n_rings=12, n_sides=8)
    # Blazing levitating cyan storm crystal crowning the beacon
    sc.add_faceted_gem((0.0, 27.6, 0.0), (4.4, 5.6, 4.2), M3, 7, n_sides=8)
    sc.add_ring_torus((0.0, 27.6, 0.0), 5.6, 0.85, M2, 8, rot_mat=rot_x(30.0) @ rot_y(20.0), n_seg=18, n_sides=6)


def _sculpt_mantis_emitter_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Monumental Boss E8 Summon: Cyber-Mantis Neon Hologram Signal Emitter."""
    # Sleek tripod obsidian transmitter base
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 7.8, 2.2, math.sin(la) * 6.8), (0.0, 9.0, 0.0), 1.5, 1.7, M4, 1)
    # Armored diamond cyber-mantis transmitter chassis
    sc.add_beveled_box((0.0, 12.6, 0.0), (10.4, 8.6, 7.6), 1.3, M1, 2, relief=RELIEF_CHITIN)
    # Glowing neon-magenta compound eye emitter core on front (+Z)
    sc.add_faceted_gem((0.0, 13.0, 4.4), (3.8, 3.6, 2.2), M3, 3, n_sides=6)
    # Twin swept mantis-blade holographic antennae flaring upward & outward
    for sx in (-1.0, 1.0):
        pts = [(sx * 3.4, 16.4, 0.0), (sx * 8.8, 22.8, 0.0), (sx * 6.2, 30.2, 0.0)]
        sc.add_spline_tube(pts, [1.8, 1.45, 0.75], [1.3, 1.1, 0.65], M2, 4, n_rings=14, n_sides=8)
    # Floating holographic magenta signal halo between antennae
    sc.add_ring_torus((0.0, 24.4, 0.0), 5.4, 1.05, M3, 5, rot_mat=rot_x(58.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 24.4, 0.0), (2.4, 3.0, 2.4), M3, 6, n_sides=6)


def _sculpt_voltaris_crown_relic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S15 Relic: Royal Electric Gold-Cobalt Storm Circlet with 5 lightning spires."""
    # Heavy sculpted golden circlet band
    sc.add_ring_torus((0.0, 8.4, 0.0), 8.2, 2.2, M1, 1, rot_mat=rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 11.2, 0.0), 8.4, 1.25, M4, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=6)
    # 5 jagged ascending golden-cyan lightning crown tines
    for ti in range(5):
        ang = (ti - 2) * 0.56
        tx, tz = math.sin(ang) * 8.0, math.cos(ang) * 8.0
        h = 11.6 if ti == 2 else (8.6 if abs(ti - 2) == 1 else 6.4)
        sc.add_crystal_prism((tx, 11.2, tz), (math.sin(ang) * 0.22, 1.0, math.cos(ang) * 0.16), h, 1.95 if ti == 2 else 1.55, M1 if ti != 2 else M2, 3 + ti, n_sides=4)
    # Blazing central electric cyan storm diamond mounted at crown brow
    sc.add_faceted_gem((0.0, 14.8, 8.4), (3.8, 4.8, 2.6), M3, 8, n_sides=6)
    for sx in (-4.4, 4.4):
        sc.add_faceted_gem((sx, 11.6, 6.8), (1.9, 2.3, 1.6), M3, 9, n_sides=6)


def _sculpt_mantis_blade_shard(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E8 Relic: Curved serrated cyber-mantis raptorial scythe fragment with neon laser edge."""
    # Hinged cyber-chitin joint knuckle at base
    sc.sculpt_ellipsoid((-3.4, 5.4, 0.0), (4.2, 3.6, 3.4), M4, 1)
    sc.add_ring_torus((-3.4, 5.4, 0.0), 4.2, 1.0, M2, 2, n_seg=16, n_sides=6)
    # Sweeping thick curved obsidian raptorial blade
    pts = [(-3.2, 6.8, 0.0), (-4.2, 15.6, 0.0), (1.8, 22.8, 0.0), (9.4, 24.4, 0.0)]
    sc.add_spline_tube(pts, [3.6, 4.4, 3.4, 0.9], [1.7, 1.6, 1.3, 0.55], M1, 3, relief=RELIEF_CHITIN, n_rings=18, n_sides=10)
    # Serrated glowing neon-magenta laser cutting edge along inner concave curve
    edge_pts = [(-0.4, 8.4, 0.6), (-0.8, 15.0, 0.6), (3.6, 20.0, 0.6), (9.0, 23.4, 0.6)]
    sc.add_spline_tube(edge_pts, [1.4, 1.75, 1.5, 0.65], [1.0, 1.1, 0.9, 0.45], M3, 4, n_rings=14, n_sides=8)
    # 3 cyber-mint serration teeth jutting along inner edge
    for tx, ty in [(0.4, 11.2), (1.0, 15.4), (4.6, 19.4)]:
        sc.add_crystal_prism((tx, ty, 0.2), (0.85, -0.52, 0.0), 4.0, 1.3, M2, 5, n_sides=4)


def _sculpt_cyber_carapace_relic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss E8 Relic: Segmented beveled obsidian-mint cyber-chitin carapace armor shell."""
    # Layered overlapping arched chitin plates
    sc.add_beveled_box((0.0, 16.4, -0.4), (16.4, 8.6, 4.8), 1.1, M1, 1, relief=RELIEF_CHITIN)
    sc.add_beveled_box((0.0, 10.2, 0.4), (14.4, 7.2, 4.4), 1.0, M1, 2, relief=RELIEF_CHITIN)
    sc.add_beveled_box((0.0, 5.2, 0.8), (10.8, 5.0, 3.8), 0.8, M4, 3)
    # Twin sweeping emerald cyber-trim shoulder flanges
    for sx in (-1.0, 1.0):
        pts = [(sx * 6.8, 19.6, 0.4), (sx * 10.2, 16.8, 1.0), (sx * 8.4, 10.0, 1.2)]
        sc.add_spline_tube(pts, [1.5, 1.35, 1.1], [1.3, 1.2, 1.0], M2, 4, n_rings=10, n_sides=6)
    # Glowing neon-magenta V-chevron energy veins across carapace spine
    for sy in (15.4, 10.2):
        sc.sculpt_capsule((-4.8, sy + 1.8, 2.9), (0.0, sy - 0.8, 3.2), 1.0, 1.0, M3, 5)
        sc.sculpt_capsule((4.8, sy + 1.8, 2.9), (0.0, sy - 0.8, 3.2), 1.0, 1.0, M3, 6)
    sc.add_faceted_gem((0.0, 16.8, 3.2), (2.8, 3.2, 1.6), M3, 7, n_sides=6)


def _sculpt_fulgurite_cluster(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bright crystalline branching lightning-glass fulgurite cluster on silver-cyan mineral base."""
    # Bright silver-cyan vitrified quartz mineral plinth (no muddy dark pebble!)
    sc.sculpt_ellipsoid((0.0, 6.2, 0.0), (8.6, 4.6, 7.6), M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((-5.0, 7.8, 2.8), (3.4, 3.8, 3.0), M4, 2, n_sides=6)
    sc.add_faceted_gem((5.2, 7.6, -1.8), (3.2, 3.6, 3.0), M4, 3, n_sides=6)
    # 5 jagged branching lightning-glass fulgurite tubes & crystal spires
    main_branch = [(0.0, 6.5, 0.0), (-1.4, 13.4, 0.4), (1.8, 18.8, 0.2), (-0.6, 25.0, 0.0)]
    sc.add_spline_tube(main_branch, [2.8, 2.2, 1.7, 0.75], [2.4, 2.0, 1.5, 0.7], M3, 4, n_rings=16, n_sides=6)
    left_branch = [(-1.4, 11.4, 0.4), (-6.2, 16.2, 1.4), (-8.4, 21.8, 1.0)]
    sc.add_spline_tube(left_branch, [2.0, 1.5, 0.7], [1.8, 1.4, 0.65], M3, 5, n_rings=12, n_sides=6)
    right_branch = [(1.2, 10.6, -0.4), (6.0, 15.6, -1.2), (8.2, 21.2, -0.8)]
    sc.add_spline_tube(right_branch, [2.0, 1.5, 0.7], [1.8, 1.4, 0.65], M4, 6, n_rings=12, n_sides=6)
    # Golden fused fulgurite collar nodes & blazing prism tip crystals
    for gx, gy, gz, gr in [(0.0, 9.8, 2.8, 2.2), (-4.2, 14.8, 2.0, 1.8), (4.6, 14.2, 1.2, 1.8)]:
        sc.add_faceted_gem((gx, gy, gz), (gr, gr * 1.1, gr), M2, 7, n_sides=6)
    sc.add_crystal_prism((0.0, 19.6, 0.8), (0.08, 1.0, 0.05), 6.4, 2.1, M3, 8, n_sides=6)


def _sculpt_blueprint_unfurled_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Unfurled upright engineer's Tesla schematic pinned between horizontal brass scroll rollers."""
    rm = rot_y(-12.0)
    # Unfurled crisp cobalt-blue drafting sheet
    sc.add_beveled_box((0.0, 13.0, 0.0), (16.2, 16.8, 2.4), 0.55, M1, 1, rot_mat=rm)
    # Top & bottom horizontal brass scroll roller rods with decorative finials
    for ry in (4.4, 21.6):
        sc.sculpt_capsule((-9.6, ry, 0.4), (9.6, ry, 0.4), 1.85, 1.85, M2, 2, flat_caps=True)
        for sx in (-10.0, 10.0):
            sc.sculpt_ellipsoid((sx, ry, 0.4), (1.7, 2.2, 2.2), M4, 3)
    # Embossed glowing cyan Tesla schematic diagram (coil rings + central lightning spire)
    sc.sculpt_capsule((0.0, 8.0, 1.8), (0.0, 18.2, 1.8), 1.15, 0.9, M3, 4)
    for cy, cw in [(10.2, 4.4), (13.0, 3.6), (15.8, 2.8)]:
        sc.sculpt_capsule((-cw, cy, 1.8), (cw, cy, 1.8), 0.8, 0.8, M3, 5)
    sc.add_faceted_gem((0.0, 18.6, 2.0), (2.2, 2.2, 1.3), M3, 6, n_sides=6)


def _sculpt_blueprint_brass_tube(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Rolled optical blueprint scroll tube with flared ornate gold caps, strap ring & prism seal."""
    # Thick rolled violet-parchment blueprint cylinder along X
    sc.sculpt_capsule((-8.2, 13.0, 0.0), (8.2, 13.0, 0.0), 4.3, 4.3, M1, 1, flat_caps=True)
    # Flared ornate golden end-caps & silver trim collars
    for sx in (-8.4, 8.4):
        sc.sculpt_capsule((sx - 1.4, 13.0, 0.0), (sx + 1.4, 13.0, 0.0), 5.2, 5.2, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 13.0, 0.0), 5.5, 0.95, M4, 3, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Center binding ribbon strap & protruding faceted glowing prism crystal seal
    sc.add_ring_torus((0.0, 13.0, 0.0), 4.7, 1.1, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 4.8), (3.4, 3.8, 2.2), M3, 5, n_sides=6)
    # Small top carry bail ring
    sc.add_ring_torus((-4.6, 18.2, 0.0), 2.1, 0.7, M4, 6, n_seg=14, n_sides=6)


def _sculpt_blueprint_holo_slate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pearl-silver cyber holographic blueprint datapad with midnight-violet trim & floating holo."""
    rm = rot_y(-16.0) @ rot_x(8.0)
    # Beveled pearl-silver cyber tablet body
    sc.add_beveled_box((0.0, 12.2, 0.0), (16.8, 17.8, 3.6), 0.95, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Recessed midnight-violet screen bezel
    sc.add_beveled_box((0.0, 12.2, 1.4), (13.4, 14.2, 1.6), 0.45, M2, 2, rot_mat=rm)
    # Side bumper grips
    for sx in (-8.6, 8.6):
        sc.sculpt_capsule((sx, 7.6, 0.2), (sx, 16.8, 0.2), 1.35, 1.35, M4, 3, flat_caps=True)
    # Proud glowing neon-magenta Mantis chevron holo-schematic floating in front of display!
    sc.sculpt_capsule((-4.4, 14.8, 3.4), (0.0, 9.6, 3.8), 1.15, 1.15, M3, 4)
    sc.sculpt_capsule((4.4, 14.8, 3.4), (0.0, 9.6, 3.8), 1.15, 1.15, M3, 5)
    sc.add_ring_torus((0.0, 14.2, 3.6), 4.2, 0.85, M3, 6, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 21.8, 0.8), (2.4, 2.2, 1.8), M3, 7, n_sides=6)


def _sculpt_leyden_storm_jar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S15 Relic: Lightning-ringed golden Leyden storm-jar capacitor with blazing corona."""
    # Stepped golden-cobalt insulated pedestal base
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 6.0, 0.0), 7.2, 6.8, M4, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 6.0, 0.0), 7.2, 1.25, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Lower metallic collector foil jacket + upper glowing cyan Leyden glass storm chamber
    sc.sculpt_capsule((0.0, 6.2, 0.0), (0.0, 11.4, 0.0), 6.2, 6.2, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 11.4, 0.0), (0.0, 17.8, 0.0), 5.6, 5.2, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # Flared brass jar neck collar & vertical central discharge rod + blazing corona orb
    sc.add_ring_torus((0.0, 17.8, 0.0), 5.8, 1.2, M1, 5, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 18.0, 0.0), (0.0, 22.8, 0.0), 1.65, 1.45, M1, 6)
    sc.add_faceted_gem((0.0, 24.4, 0.0), (3.4, 3.6, 3.4), M3, 7, n_sides=8)
    # Twin tilted lightning-capture orbit rings + side copper discharge horns
    sc.add_ring_torus((0.0, 14.6, 0.0), 8.2, 1.05, M2, 8, rot_mat=rot_x(58.0) @ rot_z(24.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.6, 0.0), 8.2, 1.05, M1, 9, rot_mat=rot_x(58.0) @ rot_z(-24.0), n_seg=20, n_sides=6)
    for sx in (-1.0, 1.0):
        pts = [(sx * 6.0, 17.6, 0.0), (sx * 8.4, 21.4, 0.0), (sx * 6.2, 24.8, 0.0)]
        sc.add_spline_tube(pts, [1.1, 1.0, 0.75], [1.0, 0.9, 0.7], M1, 10, n_rings=10, n_sides=6)


def _sculpt_faraday_arc_tablet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S15 Relic: Copper-bound gilded Faraday lightning tablet with twin corner Tesla coils."""
    rm = rot_y(-14.0)
    # Heavy beveled cobalt-gold arcane Faraday slab
    sc.add_beveled_box((0.0, 12.0, 0.0), (16.4, 17.6, 4.6), 1.0, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Gilded top & bottom copper-gold binding frame bars
    sc.add_beveled_box((0.0, 20.6, 0.0), (18.2, 2.8, 5.4), 0.6, M2, 2, rot_mat=rm)
    sc.add_beveled_box((0.0, 3.6, 0.0), (18.2, 2.8, 5.4), 0.6, M2, 3, rot_mat=rm)
    # Twin corner mini Tesla coil spires rising from top corners
    for sx in (-6.8, 6.8):
        sc.sculpt_capsule((sx, 21.6, 0.0), (sx, 26.2, 0.0), 1.45, 1.15, M4, 4, flat_caps=True)
        sc.add_ring_torus((sx, 24.0, 0.0), 2.3, 0.7, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx, 26.6, 0.0), (1.7, 1.7, 1.7), M3, 6)
    # Sculpted copper-gold binding chains draped diagonally across lower slab
    for cy in (6.8, 9.0):
        sc.sculpt_capsule((-7.8, cy, 2.8), (7.8, cy + 1.4, 2.8), 0.85, 0.85, M4, 7)
    # Blazing proud cyan lightning-bolt rune carved down the center of the tablet!
    bolt = [(1.8, 18.8, 3.2), (-2.6, 13.4, 3.4), (2.2, 12.6, 3.4), (-1.8, 7.2, 3.2)]
    sc.add_spline_tube(bolt, [1.35, 1.65, 1.65, 1.05], [1.1, 1.2, 1.2, 0.9], M3, 8, n_rings=16, n_sides=8)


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
# 64 UNIQUE BATCH 02 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 ELECTRO-OPTIC MATERIALS, COMPONENTS & BLUEPRINTS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 02 MATERIALS (craftable from base gamedata)
    # --------------------------------------------------------------------------
    {
        "id": "mat_tesla_ingot",
        "name": "Thỏi Hợp Kim Tesla",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.92, 1.0],
        "desc": "Thỏi hợp kim bạc-lam dẫn điện siêu hạng — Nền tảng rèn vũ khí điện từ, giáp quang học và cuộn cao thế.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "chrono_navy"},
            params={"form": "ingot"}, emissive={3: EMI_CYAN}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_prism_lens",
        "name": "Thấu Kính Lăng Kính Quang Học",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.94, 1.0],
        "desc": "Thấu kính đa diện mài chuẩn quang học hội tụ chùm tia năng lượng thành luồng laser xuyên thấu.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "starlight_blue"},
            params={"form": "gem"}, emissive={3: EMI_CYAN}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_arc_coil",
        "name": "Cuộn Dây Hồ Quang Cao Thế",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.92, 1.0],
        "desc": "Cuộn dây đồng-bạc tích phóng hồ quang hàng vạn vôn cung cấp nguồn xung cho tháp Tesla và súng sét.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "copper", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            params={"comp": "reactor"}, emissive={3: EMI_CYAN}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_voltaic_cell",
        "name": "Pin Năng Lượng Voltaic",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.84, 0.36],
        "desc": "Ống pin điện hóa vỏ hoàng kim nạp lõi hồ quang lam cấp điện liên tục cho thiết bị và thuốc kích xung.",
        "sculpt": _fn_sculpt(
            _sculpt_voltaic_cell, {1: "gold", 2: "dark_steel", 3: "cyan_core", 4: "brass"},
            emissive={3: EMI_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_neon_filament",
        "name": "Sợi Đốt Neon Quang Điện",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.36, 0.86],
        "desc": "Sợi xoắn ốc nạp khí neon rực tím hồng phát bức xạ tần số cao cho vũ khí và ống phóng điện Cyber.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "snack_pink", 2: "silver", 3: "magenta_core", 4: "obsidian"},
            params={"comp": "spring"}, emissive={3: EMI_MAGENTA}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_mag_core",
        "name": "Lõi Nam Châm Siêu Dẫn",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.86, 1.0],
        "desc": "Lõi từ trường hồi chuyển không điện trở tạo lực đẩy gia tốc cực đại cho pháo ray và khiên từ.",
        "sculpt": _arch_sculpt(
            "chrono_orb", {1: "dark_steel", 2: "starlight_blue", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_CYAN}, yaw=18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_optic_crystal",
        "name": "Tinh Thể Quang Phổ Hội Tụ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 0.96, 1.0],
        "desc": "Cụm tinh thể tán sắc ánh sáng thất sắc thành tia quang năng tinh khiết cường hóa pháp trượng và lăng kính.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "aether_violet", 2: "aether_cyan", 3: "cyan_core", 4: "glass_ice"},
            params={"form": "crystal"}, emissive={3: EMI_CYAN}, yaw=20.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_cyber_circuit",
        "name": "Vi Mạch Điện Quang Cấp II",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 1.0, 0.56],
        "desc": "Bo mạch xử lý quang học phủ lục bảo đồng bộ hệ thống ngắm bắn tự động cho drone và công trình Cyber.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "emerald", 2: "silver", 3: "lime_core", 4: "obsidian"},
            params={"comp": "circuit"}, emissive={3: EMI_LIME}, yaw=-24.0, pitch=16.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS-DROP MATERIALS (S15 Voltaris & E8 Neon-Mantis)
    {
        "id": "mat_fulgurite_ore",
        "name": "Quặng Sét Kết Tinh Fulgurite",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 0.92, 1.0],
        "desc": "Quặng sét hóa thạch rớt từ Đại Pháp Sư Điện Từ Voltaris (S15) — Cụm pha lê thủy tinh sét lấp lánh cho lò hồ quang và dược tề cao thế.",
        "sculpt": _fn_sculpt(
            _sculpt_fulgurite_cluster, {1: "silver", 2: "solar_gold", 3: "cyan_core", 4: "aether_cyan"},
            emissive={3: EMI_CYAN}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_prism_dust",
        "name": "Bụi Lăng Kính Khúc Xạ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.84, 0.58, 1.0],
        "desc": "Bụi pha lê quang phổ rớt từ Đại Pháp Sư Điện Từ Voltaris (S15) — Dùng chế tạo tinh dầu tụ quang và bàn lăng kính.",
        "sculpt": _fn_sculpt(
            _sculpt_prism_dust_shard, {1: "silver", 2: "aether_violet", 3: "cyan_core", 4: "starlight_blue"},
            emissive={3: EMI_VIOLET}, yaw=18.0, pitch=20.0,
        ),
    },
    {
        "id": "mat_cyber_alloy_scrap",
        "name": "Mảnh Hợp Kim Cơ Khí Neon",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 1.0, 0.68],
        "desc": "Mảnh giáp hợp kim bạc-tím siêu bền rớt từ Bọ Ngựa Cơ Khí Neon-Mantis (E8) — Rèn vách chắn hồ quang và ống tiêm thiết giáp.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "silver", 2: "aether_violet", 3: "lime_core", 4: "void_purple"},
            params={"comp": "plate"}, emissive={3: EMI_LIME}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_neon_plasma_gel",
        "name": "Gel Huyết Tương Neon Sôi",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.36, 0.84],
        "desc": "Khối gel huyết tương tím hồng rực sáng rớt từ Bọ Ngựa Cơ Khí Neon-Mantis (E8) — Tinh luyện huyết thanh hư không và máy toàn ảnh.",
        "sculpt": _fn_sculpt(
            _sculpt_plasma_gel_cell, {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "void_purple"},
            emissive={3: EMI_MAGENTA}, yaw=22.0, pitch=14.0,
        ),
    },

    #    #13..#28 = 16 ADDITIONAL CRAFTABLE TESLA/PRISM/CYBER MATERIALS
    {
        "id": "mat_hv_capacitor",
        "name": "Tụ Điện Cao Thế Đôi",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.90, 1.0],
        "desc": "Cặp trụ tụ điện đấu song song trên thanh đồng dẫn, tích trữ xung phóng tức thời cho máy biến áp và bình mana cao thế.",
        "sculpt": _fn_sculpt(
            _sculpt_capacitor_bank, {1: "chrono_navy", 2: "copper", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_fiber_waveguide",
        "name": "Cuộn Cáp Quang Dẫn Sóng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Cuộn sợi quang học truyền dẫn chùm tia cường độ cao không suy hao cho diode laser và đèn lăng kính.",
        "sculpt": _fn_sculpt(
            _sculpt_fiber_waveguide, {1: "silver", 2: "chrono_teal", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_CYAN}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_neon_tube",
        "name": "Ống Phóng Điện Khí Neon",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.34, 0.86],
        "desc": "Cụm ba ống thủy tinh nạp khí neon phát sáng rực rỡ dùng cho cảm biến Cyber, đèn đường và ống kép huyết tương.",
        "sculpt": _fn_sculpt(
            _sculpt_neon_tube_array, {1: "iron", 2: "gold", 3: "magenta_core", 4: "silver"},
            emissive={3: EMI_MAGENTA}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_laser_diode",
        "name": "Diode Phát Tia Laser Hội Tụ",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.28, 0.38],
        "desc": "Đầu phát bán dẫn gắn cánh tản nhiệt phát chùm tia hồng ngọc siêu sắc cho bàn hiệu chuẩn và bộ phát Neon-Mantis.",
        "sculpt": _fn_sculpt(
            _sculpt_laser_diode, {1: "dark_steel", 2: "gold", 3: "crimson_core", 4: "silver"},
            emissive={3: EMI_CRIMSON}, yaw=-22.0, pitch=14.0, tilt=-22.0,
        ),
    },
    {
        "id": "mat_superconductor_ring",
        "name": "Vòng Siêu Dẫn Hàn Băng",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.32, 0.94, 1.0],
        "desc": "Vòng thép siêu dẫn bọc ngàm đồng giữ dòng điện luân chuyển vĩnh viễn cho rơ-le lượng tử và cột thu lôi Voltaris.",
        "sculpt": _fn_sculpt(
            _sculpt_superconductor_ring, {1: "dark_steel", 2: "copper", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_CYAN}, yaw=18.0, pitch=18.0,
        ),
    },
    {
        "id": "mat_tesla_transformer",
        "name": "Biến Áp Tăng Thế Tesla",
        "kind": "material",
        "held_style": "heavy",
        "glow": [1.0, 0.84, 0.34],
        "desc": "Khối biến áp lõi thép hai cuộn dây đồng nâng điện áp lên ngưỡng lôi đình để vận hành lò hồ quang và cột triệu hồi Voltaris.",
        "sculpt": _fn_sculpt(
            _sculpt_transformer_block, {1: "bronze", 2: "copper", 3: "gold_core", 4: "obsidian"},
            emissive={3: EMI_GOLD}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_prism_mirror",
        "name": "Gương Phản Xạ Đa Diện",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.76, 0.52, 1.0],
        "desc": "Gương lục giác mạ vàng xoay trên trục cân bằng phản xạ tia quang năng sang thấu kính toàn ảnh và đài quan sát.",
        "sculpt": _fn_sculpt(
            _sculpt_prism_crystal_lens, {1: "gold", 2: "silver", 3: "void_core", 4: "chrono_navy"},
            emissive={3: EMI_VIOLET}, yaw=24.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_cyber_sensor",
        "name": "Cảm Biến Quang Điện Cyber",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 1.0, 0.56],
        "desc": "Khối mắt quang điện quét hồng ngoại tốc độ cao dùng cho ống tiêm ép xung và tín hiệu triệu hồi Neon-Mantis.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "silver", 2: "void_purple", 3: "lime_core", 4: "iron"},
            params={"comp": "servo"}, emissive={3: EMI_LIME}, yaw=-22.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_electrolyte_salt",
        "name": "Tinh Thể Muối Điện Phân",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.80, 0.32],
        "desc": "Cụm muối khoáng vàng óng hòa tan nhanh tạo dung dịch dẫn điện sinh học cho mọi loại thuốc hồi phục điện quang.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "gold", 2: "acid_amber", 3: "gold_core", 4: "ivory_bone"},
            params={"form": "crystal"}, emissive={3: EMI_AMBER}, yaw=-26.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_plasma_condenser",
        "name": "Bộ Ngưng Tụ Huyết Tương",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.36, 0.86],
        "desc": "Buồng nén từ tính ổn định huyết tương năng lượng cao cho ống tiêm phục hồi cấp cao và máy chế tạo toàn ảnh.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "dark_steel", 2: "bard_magenta", 3: "magenta_core", 4: "silver"},
            params={"comp": "reactor"}, emissive={3: EMI_MAGENTA}, yaw=24.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_faraday_mesh",
        "name": "Tấm Lưới Chắn Faraday",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.38, 0.90, 1.0],
        "desc": "Tấm hợp kim bạc-đồng đan ô chống sốc điện áp cực cao, dùng dựng trụ tường Faraday và dược tề hộ thuẫn.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "silver", 2: "copper", 3: "cyan_core", 4: "chrono_navy"},
            params={"comp": "plate"}, emissive={3: EMI_CYAN}, yaw=26.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_quantum_relay",
        "name": "Rơ-Le Chuyển Mạch Lượng Tử",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.94, 1.0],
        "desc": "Bánh răng chuyển mạch 10 cực đồng bộ vi giây giúp ống tiêm gia tốc và bàn laser hoạt động không độ trễ.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "obsidian"},
            params={"comp": "gear", "teeth": 10}, emissive={3: EMI_CYAN}, yaw=-24.0, pitch=18.0,
        ),
    },
    {
        "id": "mat_holo_projector",
        "name": "Thấu Kính Chiếu Toàn Ảnh",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.38, 0.88],
        "desc": "Quả cầu thấu kính xoay đa trục tái tạo hình chiếu 3D lập thể cho đèn lăng kính, máy chế tạo và máy phát Neon-Mantis.",
        "sculpt": _arch_sculpt(
            "chrono_orb", {1: "silver", 2: "bard_magenta", 3: "magenta_core", 4: "obsidian"},
            emissive={3: EMI_MAGENTA}, yaw=-24.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_blueprint_tesla_coil",
        "name": "Sơ Đồ Tháp Thu Lôi Tesla",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.92, 1.0],
        "desc": "Bảng bản vẽ kỹ thuật căng trục đồng ghi chi tiết cách quấn cuộn hồ quang cho tháp đèn và cột triệu hồi Voltaris.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_unfurled_tablet, {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=12.0, tilt=0.0,
        ),
    },
    {
        "id": "mat_blueprint_prism_beam",
        "name": "Đồ Án Quang Học Lăng Kính",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.76, 0.56, 1.0],
        "desc": "Cuộn ống đồ án quang học bịt nắp hoàng kim tính góc khúc xạ hoàn hảo để lắp ráp bàn laser và đài lăng kính.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_brass_tube, {1: "aether_violet", 2: "gold", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_VIOLET}, yaw=20.0, pitch=16.0, tilt=-32.0,
        ),
    },
    {
        "id": "mat_blueprint_cyber_mantis",
        "name": "Sơ Đồ Sinh Cơ Neon-Mantis",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.36, 0.86],
        "desc": "Bảng dữ liệu toàn ảnh bạc-tím giải mã tần số cộng hưởng sinh cơ của Bọ Ngựa Cơ Khí Neon-Mantis và vách chắn Cyber.",
        "sculpt": _fn_sculpt(
            _sculpt_blueprint_holo_slate, {1: "silver", 2: "void_purple", 3: "magenta_core", 4: "aether_violet"},
            emissive={3: EMI_MAGENTA}, yaw=-18.0, pitch=14.0, tilt=0.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, ELECTRO-STIMPACKS & ELIXIRS (kind: "consumable")
    #    #29..#34 = 6 Heal / Mana / Dual HP+MP Plasma Tonics
    #    #35..#44 = 10 Combat Stimpacks & Elixirs (buff_duration 180..240s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_voltaic_heal_tonic",
        "name": "Bình Huyết Thanh Điện Giải",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 105,
        "glow": [1.0, 0.32, 0.44],
        "desc": "Hồi ngay 105 HP — Huyết thanh điện giải kích thích tái tạo tế bào tức thì trên chiến trường cao thế.",
        "sculpt": _arch_sculpt(
            "potion", {1: "silver", 2: "gold", 3: "potion_crimson", 4: "glass_ice"},
            params={"shape": "round"}, emissive={3: EMI_CRIMSON}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "cons_plasma_med_injector",
        "name": "Ống Tiêm Huyết Tương Quang Điện",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 165,
        "glow": [1.0, 0.28, 0.52],
        "desc": "Hồi ngay 165 HP — Ống tiêm tự động công nghệ Cyber bơm huyết tương đậm đặc cứu nguy trong khoảnh khắc.",
        "sculpt": _fn_sculpt(
            _sculpt_cyber_injector, {1: "silver", 2: "crimson_metal", 3: "crimson_core", 4: "dark_steel"},
            emissive={3: EMI_CRIMSON}, yaw=-14.0, pitch=10.0, tilt=-34.0,
        ),
    },
    {
        "id": "cons_electrolyte_mana_flask",
        "name": "Bình Nạp Mana Điện Quang",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 95,
        "glow": [0.34, 0.86, 1.0],
        "desc": "Hồi ngay 95 MP — Bình pha lê lục giác chứa dung dịch điện phân bổ sung dòng chảy ma năng tức thời.",
        "sculpt": _fn_sculpt(
            _sculpt_prism_flask_tall, {1: "silver", 2: "chrono_navy", 3: "potion_sapphire", 4: "glass_ice"},
            emissive={3: EMI_BLUE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_tesla_mana_cell",
        "name": "Bình Nén Mana Cao Thế Tesla",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 150,
        "glow": [0.28, 0.94, 1.0],
        "desc": "Hồi ngay 150 MP — Hộp năng lượng bọc giáp nạp đầy mạch tụ điện cho chuỗi kỹ năng xả liên thanh.",
        "sculpt": _fn_sculpt(
            _sculpt_electrolyte_pod, {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "dark_steel"},
            emissive={3: EMI_CYAN}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_neon_ampoule",
        "name": "Ống Kép Huyết Tương Neon",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 110,
        "mana": 105,
        "glow": [1.0, 0.42, 0.88],
        "desc": "Hồi ngay 110 HP & 105 MP — Ống nạp kép hòa trộn huyết thanh đỏ và dung dịch quang lam cân bằng hoàn hảo.",
        "sculpt": _fn_sculpt(
            _sculpt_plasma_ampoule_dual, {1: "silver", 2: "potion_crimson", 3: "cyan_core", 4: "obsidian"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "cons_dual_prism_elixir",
        "name": "Chén Thánh Lăng Kính Song Năng",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 155,
        "mana": 140,
        "glow": [0.82, 0.54, 1.0],
        "desc": "Hồi ngay 155 HP & 140 MP — Tinh dược trái tim khúc xạ quang phổ hồi phục song toàn cả sinh lực lẫn ma năng.",
        "sculpt": _arch_sculpt(
            "potion", {1: "gold", 2: "aether_violet", 3: "magenta_core", 4: "glass_ice"},
            params={"shape": "heart"}, emissive={3: EMI_MAGENTA}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_stim_cyber_overclock",
        "name": "Ống Tiêm Ép Xung Cyber",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 210.0,
        "mana": 45,
        "glow": [1.0, 0.72, 0.24],
        "desc": "Hồi 45 MP và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Ô Tháp Pháo tối đa trong 210 giây)!",
        "sculpt": _fn_sculpt(
            _sculpt_cyber_injector, {1: "chrono_navy", 2: "gold", 3: "gold_core", 4: "iron"},
            emissive={3: EMI_GOLD}, yaw=18.0, pitch=12.0, tilt=32.0,
        ),
    },
    {
        "id": "cons_elixir_storm_overdrive",
        "name": "Dược Tề Lôi Đình Quá Tải",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 240.0,
        "heal": 65,
        "glow": [0.38, 0.94, 1.0],
        "desc": "Hồi 65 HP và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Tháp Pháo trong 240 giây) — Tinh luyện từ Fulgurite S15!",
        "sculpt": _fn_sculpt(
            _sculpt_electrolyte_pod, {1: "solar_gold", 2: "chrono_navy", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_CYAN}, yaw=24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_faraday_ward",
        "name": "Thuốc Khiên Từ Trường Faraday",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 200.0,
        "glow": [0.56, 0.86, 1.0],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 200 giây) bằng màng chắn từ trường Faraday!",
        "sculpt": _arch_sculpt(
            "potion", {1: "silver", 2: "copper", 3: "starlight_blue", 4: "glass_ice"},
            params={"shape": "gourd"}, emissive={3: EMI_BLUE}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_prism_focus",
        "name": "Tinh Dầu Khúc Xạ Tinh Tú",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 210.0,
        "glow": [0.78, 0.56, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 MP/s và giảm 16% tiêu hao MP trong 210 giây) — Pha từ Bụi Lăng Kính S15!",
        "sculpt": _fn_sculpt(
            _sculpt_prism_flask_tall, {1: "gold", 2: "aether_violet", 3: "void_core", 4: "glass_ice"},
            emissive={3: EMI_VIOLET}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_quantum_haste",
        "name": "Ống Tiêm Gia Tốc Lượng Tử",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 210.0,
        "glow": [0.42, 1.0, 0.62],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 210 giây) nhờ xung kích chuyển mạch lượng tử!",
        "sculpt": _fn_sculpt(
            _sculpt_cyber_injector, {1: "jade", 2: "silver", 3: "lime_core", 4: "chrono_navy"},
            emissive={3: EMI_LIME}, yaw=-22.0, pitch=14.0, tilt=-40.0,
        ),
    },
    {
        "id": "cons_elixir_voltaic_surge",
        "name": "Tinh Chất Thái Dương Cao Thế",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 220.0,
        "glow": [1.0, 0.72, 0.24],
        "desc": "Kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 HP/s trong 220 giây) bừng cháy năng lượng quang nhiệt!",
        "sculpt": _arch_sculpt(
            "potion", {1: "solar_gold", 2: "copper", 3: "flame_core", 4: "glass_ice"},
            params={"shape": "diamond"}, emissive={3: EMI_FLAME}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_aether_prism",
        "name": "Dược Tề Dòng Chảy Quang Aether",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 220.0,
        "mana": 55,
        "glow": [0.32, 0.96, 1.0],
        "desc": "Hồi 55 MP và kích hoạt Dòng Chảy Aether (+8 MP/s và giảm 20% tiêu hao MP trong 220 giây) khi tung chiêu liên tục!",
        "sculpt": _fn_sculpt(
            _sculpt_plasma_ampoule_dual, {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_CYAN}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_neon_void",
        "name": "Huyết Thanh Bản Năng Neon",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 240.0,
        "glow": [0.92, 0.36, 1.0],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 240 giây) — Chiết xuất từ Gel Neon E8!",
        "sculpt": _arch_sculpt(
            "potion", {1: "void_purple", 2: "silver", 3: "magenta_core", 4: "glass_ice"},
            params={"shape": "erlenmeyer"}, emissive={3: EMI_MAGENTA}, yaw=-24.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_laser_fury",
        "name": "Bình Nén Cuồng Nộ Laser",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 200.0,
        "glow": [1.0, 0.28, 0.38],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 200 giây) cường hóa mọi đòn laser và hồ quang!",
        "sculpt": _fn_sculpt(
            _sculpt_electrolyte_pod, {1: "iron", 2: "crimson_metal", 3: "crimson_core", 4: "chrono_navy"},
            emissive={3: EMI_CRIMSON}, yaw=-26.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_mantis_reflex",
        "name": "Ống Tiêm Thiết Giáp Cyber-Mantis",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "ironskin",
        "buff_duration": 240.0,
        "heal": 60,
        "glow": [0.44, 1.0, 0.58],
        "desc": "Hồi 60 HP và kích hoạt Thiết Giáp (+10 Giáp và +4 HP/s trong 240 giây) — Tổng hợp từ hợp kim Neon-Mantis E8!",
        "sculpt": _fn_sculpt(
            _sculpt_cyber_injector, {1: "silver", 2: "emerald", 3: "lime_core", 4: "void_purple"},
            emissive={3: EMI_LIME}, yaw=24.0, pitch=14.0, tilt=-38.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE ELECTRO-OPTIC STRUCTURES (kind: "structure")
    # --------------------------------------------------------------------------
    {
        "id": "struct_tesla_pylon_tower",
        "name": "Tháp Đèn Hồ Quang Tesla 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải đặt tháp thu lôi phát sáng hồ quang lam chiếu rọi toàn bộ đấu trường và căn cứ kỹ sư.",
        "sculpt": _fn_sculpt(
            _sculpt_tesla_street_pylon, {1: "silver", 2: "copper", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_CYAN}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_prism_beacon_lantern",
        "name": "Đèn Lăng Kính Hội Tụ 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "carry",
        "glow": [0.46, 0.96, 1.0],
        "desc": "Chuột phải đặt đèn lồng 4 cánh gương vàng khuếch đại ánh sáng pha lê soi rõ mọi ngóc ngách hầm sâu.",
        "sculpt": _fn_sculpt(
            _sculpt_prism_beacon_lantern, {1: "gold", 2: "aether_cyan", 3: "cyan_core", 4: "obsidian"},
            emissive={3: EMI_CYAN}, yaw=20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_neon_arc_lamp",
        "name": "Trụ Đèn Neon Quảng Trường 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "carry",
        "glow": [1.0, 0.34, 0.86],
        "desc": "Chuột phải đặt trụ đèn đường Cyber tỏa ánh hồng neon rực rỡ thắp sáng đại lộ và xưởng quang điện.",
        "sculpt": _fn_sculpt(
            _sculpt_neon_street_lamp, {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "iron"},
            emissive={3: EMI_MAGENTA}, yaw=-20.0, pitch=10.0,
        ),
    },
    {
        "id": "struct_laser_calibration_bench",
        "name": "Bàn Hiệu Chuẩn Laser Quang Học 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.32, 0.42],
        "desc": "Chuột phải đặt bàn căn chỉnh tia laser chính xác — Hoạt động như Bàn Chế Tạo lắp ráp vũ khí quang điện.",
        "sculpt": _fn_sculpt(
            _sculpt_laser_bench, {1: "dark_steel", 2: "silver", 3: "crimson_core", 4: "chrono_navy"},
            emissive={3: EMI_CRIMSON}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_prism_observatory_bench",
        "name": "Bàn Chế Tác Lăng Kính Tinh Quang 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.44, 0.90, 1.0],
        "desc": "Chuột phải đặt bàn quang học khảm Bụi Lăng Kính S15 — Trạm chế tạo thấu kính, gương đa diện và bản vẽ.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "aether_violet"},
            params={"station_style": "bench"}, emissive={3: EMI_CYAN}, yaw=-22.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_tesla_arc_smelter",
        "name": "Lò Hồ Quang Điện Từ Tesla 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Chuột phải đặt lò hồ quang cường hóa bằng Fulgurite S15 — Nung chảy kim loại bằng luồng sét siêu nhiệt.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "iron", 2: "copper", 3: "cyan_core", 4: "silver"},
            params={"station_style": "smelter"}, emissive={3: EMI_CYAN}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_prism_induction_furnace",
        "name": "Lò Cảm Ứng Quang Nhiệt 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.72, 0.24],
        "desc": "Chuột phải đặt lò cảm ứng vòm bạc-vàng luyện Thỏi Hợp Kim Tesla và tinh thể siêu dẫn với hiệu suất tối đa.",
        "sculpt": _fn_sculpt(
            _sculpt_induction_furnace, {1: "silver", 2: "solar_gold", 3: "flame_core", 4: "obsidian"},
            emissive={3: EMI_AMBER}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_faraday_shield_pillar",
        "name": "Trụ Tường Chắn Faraday 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.38, 0.92, 1.0],
        "desc": "Chuột phải dựng cột tường bọc lưới đồng-bạc triệt tiêu xung sét bảo vệ đội hình tháp pháo tuyến sau.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "silver", 2: "copper", 3: "cyan_core", 4: "chrono_navy"},
            params={"station_style": "pillar"}, emissive={3: EMI_CYAN}, yaw=-24.0, pitch=18.0,
        ),
    },
    {
        "id": "struct_cyber_arc_barrier",
        "name": "Vách Chắn Hồ Quang Cyber 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [1.0, 0.34, 0.86],
        "desc": "Chuột phải dựng vách phòng ngự hợp kim Neon-Mantis E8 giăng ba tầng trường lực plasma hồng chắn đạn.",
        "sculpt": _fn_sculpt(
            _sculpt_arc_barrier_wall, {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "chrono_navy"},
            emissive={3: EMI_MAGENTA}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_neon_holo_fabricator",
        "name": "Máy Chế Tạo Toàn Ảnh Cyber 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [1.0, 0.36, 0.88],
        "desc": "Chuột phải đặt máy in toàn ảnh vận hành bằng Gel Neon E8 — Bàn chế tạo tối tân của đại sư Điện Quang.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "chrono_navy", 2: "silver", 3: "magenta_core", 4: "aether_violet"},
            params={"station_style": "fabricator"}, emissive={3: EMI_MAGENTA}, yaw=18.0, pitch=18.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 10 BOSS SUMMONS & S15/E8 BOSS RELICS
    #    #55..#56 = 2 Boss Summon Idols (craftable strictly from base gamedata)
    #    #57..#64 = 8 Boss Drop Relics (4 S15 Voltaris + 4 E8 Neon-Mantis)
    # --------------------------------------------------------------------------
    {
        "id": "summon_s15_voltaris_beacon",
        "name": "Cột Thu Lôi Triệu Hồi Voltaris",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s15_tesla_archon_voltaris",
        "held_style": "raised",
        "glow": [0.38, 0.94, 1.0],
        "desc": "Chuột phải kích hoạt cột thu lôi cao thế triệu hồi Boss S15: Đại Pháp Sư Điện Từ Voltaris!",
        "sculpt": _fn_sculpt(
            _sculpt_voltaris_beacon_idol, {1: "gold", 2: "chrono_navy", 3: "cyan_core", 4: "obsidian"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=10.0, tilt=-32.0,
        ),
    },
    {
        "id": "summon_e8_mantis_emitter",
        "name": "Bộ Phát Tín Hiệu Neon-Mantis",
        "kind": "summon_boss",
        "summon_boss_id": "boss_e8_neon_cyber_mantis",
        "held_style": "raised",
        "glow": [1.0, 0.34, 0.86],
        "desc": "Chuột phải phát xung toàn ảnh triệu hồi Boss Sự Kiện E8: Bọ Ngựa Cơ Khí Neon-Mantis!",
        "sculpt": _fn_sculpt(
            _sculpt_mantis_emitter_idol, {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "void_purple"},
            emissive={3: EMI_MAGENTA}, yaw=18.0, pitch=12.0, tilt=-28.0,
        ),
    },
    {
        "id": "relic_s15_voltaris_crown",
        "name": "Vương Miện Sấm Sét Voltaris",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 0.94, 1.0],
        "desc": "Thánh tích Boss S15 Đại Pháp Sư Điện Từ Voltaris — Vương miện hoàng kim 5 đỉnh lôi đình tỏa ánh hồ quang bất tận.",
        "sculpt": _fn_sculpt(
            _sculpt_voltaris_crown_relic, {1: "solar_gold", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s15_arc_dynamo",
        "name": "Máy Phát Hồ Quang Voltaris",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Chiến lợi phẩm Boss S15 Đại Pháp Sư Điện Từ Voltaris — Đài phát xung điện từ hoàng kim quay vĩnh cửu giữa tầng mây bão.",
        "sculpt": _arch_sculpt(
            "boss_relic", {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "obsidian"},
            emissive={3: EMI_CYAN}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s15_storm_capacitor",
        "name": "Tụ Điện Bão Tố Voltaris",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.92, 1.0],
        "desc": "Chiến lợi phẩm Boss S15 Đại Pháp Sư Điện Từ Voltaris — Bình tụ điện Leyden hoàng kim giam giữ cơn giông sét trong lõi hồ quang lam.",
        "sculpt": _fn_sculpt(
            _sculpt_leyden_storm_jar, {1: "gold", 2: "aether_cyan", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s15_tesla_codex",
        "name": "Mật Điển Điện Từ Voltaris",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.40, 0.92, 1.0],
        "desc": "Thánh thư rớt từ Đại Pháp Sư Điện Từ Voltaris (S15) — Bảng mật điển Faraday bọc đồng gắn đôi cuộn thu lôi khắc ấn tia sét thượng cổ.",
        "sculpt": _fn_sculpt(
            _sculpt_faraday_arc_tablet, {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "copper"},
            emissive={3: EMI_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e8_mantis_blade_shard",
        "name": "Mảnh Lưỡi Hái Neon-Mantis",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.34, 0.86],
        "desc": "Chiến lợi phẩm Boss E8 Bọ Ngựa Cơ Khí Neon-Mantis — Mảnh lưỡi liềm hợp kim bạc ngọc trai và tím đêm viền lưỡi laser tím hồng sắc lẹm.",
        "sculpt": _fn_sculpt(
            _sculpt_mantis_blade_shard, {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "void_purple"},
            emissive={3: EMI_MAGENTA}, yaw=-16.0, pitch=10.0, tilt=-28.0,
        ),
    },
    {
        "id": "relic_e8_neon_compound_eye",
        "name": "Mắt Kép Quang Học Neon-Mantis",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.38, 0.88],
        "desc": "Thánh tích Boss E8 Bọ Ngựa Cơ Khí Neon-Mantis — Đơn tròng mắt kép bạc-tím phát ánh hồng quang khóa mục tiêu trong chớp mắt.",
        "sculpt": _arch_sculpt(
            "emblem_ring", {1: "silver", 2: "void_purple", 3: "magenta_core", 4: "aether_cyan"},
            params={"form": "monocle"}, emissive={3: EMI_MAGENTA}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_e8_cyber_carapace",
        "name": "Giáp Vỏ Sinh Cơ Neon-Mantis",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.38, 0.94, 1.0],
        "desc": "Chiến lợi phẩm Boss E8 Bọ Ngựa Cơ Khí Neon-Mantis — Tấm vỏ giáp bạc ngọc trai khảm mạch điện lam trên nền tím đêm chịu lực cực đại.",
        "sculpt": _fn_sculpt(
            _sculpt_cyber_carapace_relic, {1: "silver", 2: "void_purple", 3: "cyan_core", 4: "aether_violet"},
            emissive={3: EMI_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_e8_prism_protocol",
        "name": "Giao Thức Lăng Kính Neon-Mantis",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.38, 0.88],
        "desc": "Thánh tích Boss E8 Bọ Ngựa Cơ Khí Neon-Mantis — Sổ tay mật mã quang học bìa tím đêm nạm bạc điều khiển đàn lưỡi kiếm ảnh ảo.",
        "sculpt": _arch_sculpt(
            "tome", {1: "void_purple", 2: "silver", 3: "magenta_core", 4: "aether_violet"},
            emissive={3: EMI_MAGENTA}, yaw=16.0, pitch=14.0,
        ),
    },
]


# ==============================================================================
# 52 ACYCLIC CRAFTING RECIPES
# - All 8 shared materials & both Boss Summons resolve strictly to gamedata_compiled.json!
# - All 28 mat_* items (incl. 4 raw S15/E8 drops) are used in >=1 recipe (0 dead-ends)!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 02 Materials (01..08) ---
    # Strictly rooted in base gamedata_compiled.json + Batch 01 shared mats!
    {
        "result": "mat_tesla_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_iron": 2, "item_bar_aether": 1, "item_bar_copper": 1},
    },
    {
        "result": "mat_prism_lens",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_lens": 1, "item_crystal_aether": 2, "item_gel": 2},
    },
    {
        "result": "mat_arc_coil",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_copper_coil": 2, "item_bar_aether": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_voltaic_cell",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_brass_ingot": 2, "item_crystal_aether": 2, "item_gel": 3},
    },
    {
        "result": "mat_neon_filament",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_clockwork_spring": 1, "item_crystal_aether": 2, "item_gel": 2},
    },
    {
        "result": "mat_mag_core",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "item_bar_iron": 3, "item_crystal_aether": 2},
    },
    {
        "result": "mat_optic_crystal",
        "count": 2,
        "station": "station_altar",
        "ing": {"item_crystal_aether": 3, "item_shard_solar": 1, "item_gel": 2},
    },
    {
        "result": "mat_cyber_circuit",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "mat_brass_gear": 2, "item_bar_copper": 2},
    },

    # --- Tier 2: 16 Additional Craftable Tesla/Prism/Cyber Materials (09..24) ---
    {
        "result": "mat_hv_capacitor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_arc_coil": 1, "mat_voltaic_cell": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_fiber_waveguide",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_prism_lens": 1, "mat_optic_crystal": 1, "item_bar_copper": 1},
    },
    {
        "result": "mat_neon_tube",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_neon_filament": 1, "item_lens": 1, "item_gel": 2},
    },
    {
        "result": "mat_laser_diode",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_prism_lens": 1, "mat_fiber_waveguide": 1, "mat_voltaic_cell": 1},
    },
    {
        "result": "mat_superconductor_ring",
        "count": 1,
        "station": "station_furnace",
        "ing": {"mat_tesla_ingot": 2, "mat_mag_core": 1},
    },
    {
        "result": "mat_tesla_transformer",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_arc_coil": 2, "mat_hv_capacitor": 1, "mat_tesla_ingot": 1},
    },
    {
        "result": "mat_prism_mirror",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_prism_lens": 1, "mat_tesla_ingot": 1, "item_shard_solar": 1},
    },
    {
        "result": "mat_cyber_sensor",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_cyber_circuit": 1, "mat_neon_tube": 1, "mat_prism_lens": 1},
    },
    {
        "result": "mat_electrolyte_salt",
        "count": 3,
        "station": "station_furnace",
        "ing": {"item_gel": 3, "item_ore_copper": 2, "item_crystal_aether": 1},
    },
    {
        "result": "mat_plasma_condenser",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_voltaic_cell": 1, "mat_neon_filament": 1, "mat_optic_crystal": 1},
    },
    {
        "result": "mat_faraday_mesh",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_tesla_ingot": 1, "mat_boiler_plate": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_quantum_relay",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_superconductor_ring": 1, "mat_cyber_circuit": 1, "item_gear_chrono": 1},
    },
    {
        "result": "mat_holo_projector",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_prism_mirror": 1, "mat_cyber_circuit": 1, "mat_optic_crystal": 1},
    },
    {
        "result": "mat_blueprint_tesla_coil",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_arc_coil": 1, "mat_tesla_ingot": 1},
    },
    {
        "result": "mat_blueprint_prism_beam",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_fiber_waveguide": 1, "mat_prism_lens": 1},
    },
    {
        "result": "mat_blueprint_cyber_mantis",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_cyber_sensor": 1, "mat_neon_filament": 1},
    },

    # --- Tier 3: 16 Consumables, Electro-Stimpacks & Elixirs (25..40) ---
    {
        "result": "cons_voltaic_heal_tonic",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_electrolyte_salt": 1, "item_gel": 3, "mat_voltaic_cell": 1},
    },
    {
        "result": "cons_plasma_med_injector",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_voltaic_heal_tonic": 1, "mat_plasma_condenser": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_electrolyte_mana_flask",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_electrolyte_salt": 1, "item_crystal_aether": 2, "mat_arc_coil": 1},
    },
    {
        "result": "cons_tesla_mana_cell",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_electrolyte_mana_flask": 1, "mat_hv_capacitor": 1, "mat_voltaic_cell": 1},
    },
    {
        "result": "cons_dual_neon_ampoule",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_voltaic_heal_tonic": 1, "mat_neon_tube": 1, "mat_optic_crystal": 1},
    },
    {
        "result": "cons_dual_prism_elixir",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_electrolyte_salt": 2, "mat_plasma_condenser": 1, "mat_prism_lens": 1, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_cyber_overclock",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cyber_sensor": 1, "mat_voltaic_cell": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_storm_overdrive",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_fulgurite_ore": 2, "mat_arc_coil": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_faraday_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_faraday_mesh": 1, "mat_mag_core": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_prism_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_prism_dust": 2, "mat_prism_lens": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_quantum_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_quantum_relay": 1, "mat_neon_filament": 1, "item_gel": 2},
    },
    {
        "result": "cons_elixir_voltaic_surge",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_tesla_transformer": 1, "item_shard_solar": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_aether_prism",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_prism_mirror": 1, "mat_optic_crystal": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_neon_void",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_neon_plasma_gel": 2, "mat_cyber_circuit": 1, "item_lens": 1},
    },
    {
        "result": "cons_elixir_laser_fury",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_laser_diode": 1, "mat_voltaic_cell": 1, "item_gel": 3},
    },
    {
        "result": "cons_stim_mantis_reflex",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_cyber_alloy_scrap": 2, "mat_tesla_ingot": 1, "item_gel": 3},
    },

    # --- Tier 4: 10 Placeable Electro-Optic Structures (41..50) ---
    {
        "result": "struct_tesla_pylon_tower",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_superconductor_ring": 1, "mat_blueprint_tesla_coil": 1, "item_torch": 1},
    },
    {
        "result": "struct_prism_beacon_lantern",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_fiber_waveguide": 1, "mat_holo_projector": 1, "item_crystal_aether": 2},
    },
    {
        "result": "struct_neon_arc_lamp",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_neon_tube": 2, "mat_tesla_ingot": 1, "item_torch": 1},
    },
    {
        "result": "struct_laser_calibration_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_laser_diode": 1, "mat_quantum_relay": 1, "mat_blueprint_prism_beam": 1},
    },
    {
        "result": "struct_prism_observatory_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_prism_mirror": 2, "mat_prism_dust": 2, "mat_blueprint_prism_beam": 1},
    },
    {
        "result": "struct_tesla_arc_smelter",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_tesla_transformer": 1, "mat_fulgurite_ore": 2},
    },
    {
        "result": "struct_prism_induction_furnace",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_arc_coil": 2, "mat_mag_core": 1, "mat_tesla_ingot": 2},
    },
    {
        "result": "struct_faraday_shield_pillar",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_faraday_mesh": 2, "mat_tesla_ingot": 1},
    },
    {
        "result": "struct_cyber_arc_barrier",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_faraday_mesh": 1, "mat_cyber_alloy_scrap": 2, "mat_blueprint_cyber_mantis": 1},
    },
    {
        "result": "struct_neon_holo_fabricator",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_holo_projector": 1, "mat_plasma_condenser": 1, "mat_neon_plasma_gel": 2},
    },

    # --- Tier 5: 2 Boss Summon Idols (51..52, strictly craftable from base gamedata!) ---
    {
        "result": "summon_s15_voltaris_beacon",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_tesla_transformer": 1,
            "mat_superconductor_ring": 1,
            "mat_hv_capacitor": 2,
            "mat_blueprint_tesla_coil": 1,
        },
    },
    {
        "result": "summon_e8_mantis_emitter",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_cyber_sensor": 1,
            "mat_laser_diode": 1,
            "mat_holo_projector": 1,
            "mat_blueprint_cyber_mantis": 1,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 02 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
