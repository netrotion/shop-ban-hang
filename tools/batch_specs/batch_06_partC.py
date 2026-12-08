"""Batch 06 Part C: Kỹ Sư Tàu Lặn Thẳm Sâu & Đại Dương Vực Đen —
Materials, Tech Components, Consumables, Structures & S19 Charybdis Boss Relics.

EXACTLY 64 unique Pixel-PBR 2D3D items + 52 acyclic crafting recipes:
  - 28 Deep-Sea Bathysphere / Abyssal Materials, Components & Blueprints:
      * 8 required shared Batch 06 materials (craftable strictly from gamedata_compiled.json)
      * 4 raw Boss-Drop materials from S19 Bạch Tuộc Vực Thẳm Charybdis (wired into optional non-blocking recipes)
      * 16 additional craftable Deep-Sea materials (0 dead-end materials, incl. 3 distinct blueprints)
  - 16 Consumables, Pressure Stimpacks & Abyssal Elixirs:
      * 6 Heal / Mana / Dual HP+MP sea-tonics (heal 180..240, mana 165..215)
      * 10 Combat Stimpacks & Elixirs with 100% player_2d3d.gd runtime buff parity (buff_duration 240..300s)
  - 10 Placeable Deep-Sea Structures (torch_brazier, workbench, furnace, wall_pillar; all 4 station_styles + 6 bespoke)
  - 10 Boss Summons & S19 Charybdis Boss Relics:
      * 2 Boss Summon Idols (craftable strictly from gamedata_compiled.json leaves)
      * 8 Bespoke S19 Charybdis Drop Relics (distinct non-cloned silhouettes in cyan + coral + brass + pearl)
"""
from __future__ import annotations

import math
from typing import Any

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

# Material slot constants matching lib_expansion_archetypes
M1, M2, M3, M4, M5 = 1, 2, 3, 4, 5

# Selective HDR Emissive core color pairs: (bright_peak_rgb, mid_glow_rgb)
EMI_ABYSSAL_CYAN = ((188, 254, 255), (44, 214, 248))
EMI_SONAR_CYAN = ((168, 246, 255), (38, 188, 252))
EMI_PEARL_CYAN = ((220, 254, 255), (92, 224, 246))
EMI_FLOODLIGHT_CYAN = ((204, 254, 255), (68, 218, 252))
EMI_CORAL_MAGENTA = ((255, 178, 236), (238, 62, 188))
EMI_CORAL_CRIMSON = ((255, 152, 174), (236, 48, 86))
EMI_KELP_BIOLUM = ((192, 255, 198), (58, 232, 132))
EMI_ABYSS_VIOLET = ((228, 184, 255), (156, 84, 248))
EMI_WARM_FLOOD = ((255, 246, 174), (248, 186, 42))
EMI_HYDRO_FLAME = ((255, 224, 134), (250, 122, 30))
EMI_CRIMSON = ((255, 148, 160), (234, 48, 74))
EMI_SAPPHIRE = ((172, 226, 255), (62, 150, 248))


# ==============================================================================
# BESPOKE 3D PIXEL-PBR SCULPTORS (DEEP-SEA BATHYSPHERE & S19 CHARYBDIS)
# ==============================================================================

def _sculpt_hydro_turbine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #4: Multi-blade brass-cyan naval underwater propeller turbine inside flared Kort shroud."""
    rm = rot_x(20.0)
    # Flared riveted teal-bronze hydrodynamic Kort nozzle shroud ring
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.8, 2.0, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.0, -1.5), 8.4, 1.15, M4, 2, rot_mat=rm, n_seg=20, n_sides=6)
    # 5 broad skewed brass hydro-propeller blades sweeping cleanly from central hub to nozzle rim!
    for bi in range(5):
        ba = bi * math.tau / 5.0
        ca, sa = math.cos(ba), math.sin(ba)
        ca2, sa2 = math.cos(ba + 0.36), math.sin(ba + 0.36)
        pts = [
            (ca * 2.2, 13.0 + sa * 2.2, 0.6),
            (ca2 * 5.6, 13.0 + sa2 * 5.6, 0.0),
            (ca * 8.2, 13.0 + sa * 8.2, -0.8),
        ]
        sc.add_spline_tube(pts, [1.55, 2.35, 1.35], [0.95, 1.15, 0.72], M2, 3 + bi, n_rings=10, n_sides=6)
    # Four external mounting stabilizer fins on nozzle rim
    for fi in range(4):
        fa = fi * math.pi * 0.5 + math.pi * 0.25
        sc.sculpt_capsule(
            (math.cos(fa) * 8.6, 13.0 + math.sin(fa) * 8.6, 0.0),
            (math.cos(fa) * 10.8, 13.0 + math.sin(fa) * 10.8, 0.0),
            1.25, 0.85, M4, 8, flat_caps=True,
        )
    # Bullet nose cone hub & glowing cyan cavitation core crystal
    sc.sculpt_ellipsoid((0.0, 13.0, 0.8), (3.4, 3.4, 3.8), M2, 9)
    sc.add_faceted_gem((0.0, 13.0, 3.6), (2.4, 2.4, 1.9), M3, 10, n_sides=6)


def _sculpt_deepsea_lens(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Shared #6: Stepped Fresnel prism crystal assembly inside a boldly angled faceted searchlight barrel."""
    # Bold 3/4 side-angled optical projector barrel pointing toward +X/+Y/+Z (breaks ALL circular disc/dish look!)
    rm = rot_y(52.0) @ rot_x(-18.0)

    def _xf(pt: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ (pt[0], pt[1], pt[2])
        return (float(v[0]), 12.6 + float(v[1]), float(v[2]))

    def _dir(dv: tuple[float, float, float]) -> tuple[float, float, float]:
        v = rm @ (dv[0], dv[1], dv[2])
        return (float(v[0]), float(v[1]), float(v[2]))

    # Elongated faceted hexagonal steel-navy optical projector barrel housing + rear silver end-cap
    sc.add_beveled_box(_xf((0.0, 0.0, -5.8)), (8.6, 8.6, 10.2), 1.4, M4, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(_xf((0.0, 0.0, -11.2)), (6.6, 6.6, 3.0), 0.85, M2, 2, rot_mat=rm)
    # Heavy bolted brass optical shroud collar & top carrying handle rail along the barrel spine!
    sc.add_ring_torus(_xf((0.0, 0.0, -0.4)), 5.8, 1.5, M1, 3, rot_mat=rm, n_seg=6, n_sides=8)
    sc.add_ring_torus(_xf((0.0, 0.0, -6.2)), 5.4, 1.15, M1, 4, rot_mat=rm, n_seg=6, n_sides=6)
    sc.sculpt_capsule(_xf((0.0, 6.2, -9.0)), _xf((0.0, 6.2, -0.8)), 1.05, 1.05, M2, 5)
    sc.sculpt_capsule(_xf((0.0, 4.2, -8.4)), _xf((0.0, 6.2, -8.4)), 0.95, 0.95, M1, 6)
    sc.sculpt_capsule(_xf((0.0, 4.2, -1.4)), _xf((0.0, 6.2, -1.4)), 0.95, 0.95, M1, 7)
    # Prominent stepped 3-tier concentric Fresnel prism crystal assembly projecting boldly forward!
    sc.add_ring_torus(_xf((0.0, 0.0, 1.6)), 5.0, 1.25, M3, 8, rot_mat=rm, n_seg=6, n_sides=6)
    sc.add_ring_torus(_xf((0.0, 0.0, 4.0)), 3.5, 1.2, M3, 9, rot_mat=rm, n_seg=6, n_sides=6)
    sc.add_crystal_prism(_xf((0.0, 0.0, 1.4)), _dir((0.0, 0.0, 1.0)), 9.0, 3.1, M3, 10, n_sides=6, tip_frac=0.46)


def _sculpt_kraken_ink_sac(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S19 Drop #1: Pulsing violet-navy kraken ink bladder cinched in brass bands with bioluminescent nodes."""
    # Bottom dripping glowing cyan-abyssal ink drop + luminous nozzle ring
    sc.add_faceted_gem((0.0, 3.2, 0.0), (2.6, 3.2, 2.6), M3, 1, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.6, 0.0), 1.9, 3.3, M4, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 6.6, 0.0), 2.7, 0.9, M3, 10, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Plump organic bi-lobed kraken ink-gland sac with caustic sheen
    sc.sculpt_ellipsoid((0.0, 13.2, 0.0), (6.8, 7.0, 6.2), M1, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((-3.6, 12.2, 1.0), (3.8, 4.6, 3.8), M4, 4, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((3.6, 14.0, -0.6), (3.6, 4.4, 3.6), M4, 5, relief=RELIEF_GEL_CAUSTIC)
    # Riveted brass nautical containment collar & tilted diagonal harness strap
    sc.add_ring_torus((0.0, 13.2, 0.0), 7.5, 1.25, M2, 6, rot_mat=rot_x(62.0) @ rot_z(24.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 19.6, 0.0), 4.0, 1.15, M2, 7, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.6, 0.0), (0.0, 23.6, 0.0), 2.7, 1.9, M2, 8, flat_caps=True)
    # Prominent outward-offset luminous cyan bioluminescent ink-pore nodes dotting the pulsing sac!
    for ox, oy, oz in ((0.0, 14.2, 6.8), (-5.2, 15.8, 4.2), (5.2, 11.4, 4.4)):
        sc.add_faceted_gem((ox, oy, oz), (2.3, 2.5, 1.9), M3, 9, n_sides=6)


def _sculpt_abyssal_pearl_ore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S19 Drop #2: Bright pearl-silver & cyan glowing giant clam-ore cracked open to expose pearls."""
    # Fluted iridescent pearl-silver & sea-teal mineralized clam-ore lower shell cradle (bright, never mud!)
    sc.sculpt_ellipsoid((0.0, 7.6, 0.0), (9.0, 5.2, 7.8), M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 8.8, 0.6), (7.8, 3.6, 6.8), M1, 2, relief=RELIEF_VORONOI_BASALT)
    # Cracked upper fluted pearl-silver bivalve ore shell hinged open at 36 deg!
    rm_up = rot_x(-40.0)
    sc.sculpt_ellipsoid((0.0, 16.4, -3.4), (8.4, 4.4, 7.0), M1, 3, local_rot=rm_up, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 15.6, -2.8), 7.8, 1.1, M2, 4, rot_mat=rm_up @ rot_x(90.0), n_seg=18, n_sides=6)
    # Radiant glowing giant abyssal cyan-pearl cluster nestled proudly inside the cracked ore!
    sc.sculpt_ellipsoid((0.0, 12.2, 1.2), (4.8, 4.8, 4.8), M3, 5)
    sc.add_faceted_gem((-4.2, 10.6, 3.6), (2.5, 2.5, 2.5), M2, 6, n_sides=8)
    sc.add_faceted_gem((4.4, 10.8, 3.2), (2.3, 2.3, 2.3), M3, 7, n_sides=8)
    # Bright crystalline silver-cyan ore spires erupting from upper shell ridge
    sc.add_crystal_prism((-3.6, 17.6, -4.4), (-0.30, 0.92, -0.22), 7.2, 2.2, M3, 8, n_sides=6)
    sc.add_crystal_prism((3.8, 17.2, -4.0), (0.34, 0.90, -0.20), 6.4, 2.0, M2, 9, n_sides=6)


def _sculpt_charybdis_tentacle_plate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S19 Drop #3: Curved armored kraken tentacle chitin-plate studded with glowing coral suction rings."""
    # Thick curved deep-sea navy-teal armored kraken chitin slab
    sc.add_beveled_box((0.0, 12.6, 0.0), (14.6, 17.8, 4.6), 1.3, M1, 1, rot_mat=rot_y(-12.0), relief=RELIEF_CHITIN)
    # Riveted antique-brass flanking armor ribs bracing both outer edges
    for sx in (-1.0, 1.0):
        rib = [(sx * 6.4, 4.2, 0.8), (sx * 8.2, 12.6, 1.2), (sx * 6.2, 21.0, 0.6)]
        sc.add_spline_tube(rib, [1.75, 1.85, 1.45], [1.4, 1.5, 1.15], M2, 2, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=6)
    # Two bold columns of 3 raised bioluminescent coral-magenta kraken suction-cup rings!
    for sx in (-3.2, 3.2):
        for sy in (7.4, 12.6, 17.8):
            sc.add_ring_torus((sx, sy, 2.6), 2.35, 0.8, M4, 4, n_seg=14, n_sides=6)
            sc.add_faceted_gem((sx, sy, 3.0), (1.45, 1.45, 1.1), M3, 5, n_sides=6)
    # Top serrated brass crest clasp
    sc.add_beveled_box((0.0, 21.2, 0.4), (9.8, 2.6, 5.2), 0.65, M2, 6)


def _sculpt_bioluminescent_kelp_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """S19 Drop #4: Spiraling emerald-jade deep-sea kelp fronds with glowing gas bladders cradling a core."""
    # Weighted aged-brass sea-anchor root collar at base
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.4, 0.0), 5.6, 6.4, M2, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 5.4, 0.0), 6.8, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # 4 undulating spiraling deep-sea kelp fronds rising & curling around the luminous heart!
    for ki in range(4):
        ka = ki * math.pi * 0.5 + 0.35
        cx, cz = math.cos(ka), math.sin(ka)
        cx2, cz2 = math.cos(ka + 0.55), math.sin(ka + 0.55)
        frond = [
            (cx * 5.4, 5.6, cz * 5.4),
            (cx2 * 8.4, 12.0, cz2 * 8.4),
            (cx * 6.4, 18.8, cz * 6.4),
            (cx2 * 3.8, 24.0, cz2 * 3.8),
        ]
        sc.add_spline_tube(frond, [1.85, 2.1, 1.45, 0.85], [1.15, 1.2, 0.85, 0.6], M1 if ki % 2 == 0 else M4, 3 + ki, relief=RELIEF_SCALES, n_rings=14, n_sides=6)
        # Glowing kelp float-bladder pearl sprouting on each frond shoulder
        sc.sculpt_ellipsoid((cx2 * 8.4, 13.6 + (ki % 2) * 3.0, cz2 * 8.4), (2.2, 2.2, 2.2), M3, 7 + ki)
    # Radiant central bioluminescent kelp heart-gem floating inside the frond spiral
    sc.add_faceted_gem((0.0, 14.0, 0.0), (4.6, 5.8, 4.6), M3, 11, n_sides=8)


def _sculpt_ballast_valve(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #13: Cross-flanged brass maritime ballast T-manifold with coral ship-wheel valve & cyan gauge."""
    # Horizontal heavy bolted brass-bronze ballast water pipe
    sc.sculpt_capsule((-8.8, 7.8, 0.0), (8.8, 7.8, 0.0), 3.4, 3.4, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.4, 8.4):
        sc.add_ring_torus((sx, 7.8, 0.0), 4.6, 1.2, M1, 2, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Vertical bonnet tower + glowing cyan depth-gauge dial on front
    sc.sculpt_capsule((0.0, 7.8, 0.0), (0.0, 16.0, 0.0), 3.6, 2.8, M1, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 7.8, 3.3), 3.1, 0.8, M1, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 7.8, 3.9), (2.5, 2.5, 1.5), M3, 5, n_sides=8)
    # Tall valve stem & iconic 4-spoke coral-red submarine wheel with outer hand-knobs!
    sc.sculpt_capsule((0.0, 15.6, 0.0), (0.0, 21.2, 0.0), 1.5, 1.45, M2, 6, flat_caps=True)
    rm_w = rot_x(62.0)
    sc.add_ring_torus((0.0, 21.2, 0.0), 7.0, 1.4, M4, 7, rot_mat=rm_w, n_seg=20, n_sides=8)
    for si in range(4):
        ang = si * math.pi * 0.5
        p1 = rm_w @ (math.cos(ang) * 8.6, math.sin(ang) * 8.6, 0.0)
        sc.sculpt_capsule((0.0, 21.2, 0.0), (float(p1[0]), 21.2 + float(p1[1]), float(p1[2])), 0.95, 0.85, M1, 8 + si)
    sc.add_faceted_gem((0.0, 22.0, 0.0), (2.1, 1.9, 2.1), M3, 12, n_sides=6)


def _sculpt_sonar_transducer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #15: Parabolic brass-and-teal sonar dish on yoke bracket projecting glowing cyan emitter cone."""
    # Weighted naval deck mount pedestal & U-shaped swivel gimbal yoke
    sc.add_beveled_box((0.0, 3.2, 0.0), (13.4, 3.0, 9.6), 0.75, M1, 1)
    for sx in (-1.0, 1.0):
        arm = [(sx * 4.8, 4.6, 0.0), (sx * 8.6, 9.6, 0.0), (sx * 8.2, 15.2, 0.0)]
        sc.add_spline_tube(arm, [1.5, 1.45, 1.25], [1.3, 1.25, 1.1], M1, 2, n_rings=10, n_sides=6)
    # Tilted parabolic sonar dish housing facing forward-up (+Y/+Z)
    rm_d = rot_x(-28.0)
    sc.sculpt_ellipsoid((0.0, 14.6, -1.6), (8.2, 8.2, 3.6), M2, 3, local_rot=rm_d, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 15.4, 0.4), 8.2, 1.4, M1, 4, rot_mat=rm_d, n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 15.8, 1.4), 5.0, 0.9, M4, 5, rot_mat=rm_d, n_seg=18, n_sides=6)
    # Forward protruding tripod feed-horn & blazing faceted cyan sonar crystal emitter!
    sc.add_crystal_prism((0.0, 15.0, 1.0), (0.0, 0.44, 0.90), 8.2, 2.6, M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 18.8, 7.2), (2.4, 2.4, 2.2), M3, 7, n_sides=8)


def _sculpt_abyssal_porthole(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #16: Square riveted bronze hull plate with hinged circular porthole hatch swung open ~38 deg!"""
    # Square riveted bronze hull mounting plate with 4 proud corner brass bolts
    sc.add_beveled_box((-1.6, 12.8, -2.4), (16.4, 16.4, 3.2), 0.9, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    for bx in (-7.6, 4.4):
        for by in (6.8, 18.8):
            sc.sculpt_ellipsoid((bx, by, -0.5), (1.35, 1.35, 1.15), M2, 2)
    # Fixed recessed porthole throat rim + glowing warm-gold cabin aperture gleaming brightly inside the open hole!
    sc.add_ring_torus((-1.6, 12.8, -0.4), 5.8, 1.25, M2, 3, n_seg=20, n_sides=6)
    sc.sculpt_ellipsoid((-1.2, 12.8, -0.2), (5.2, 5.2, 1.8), M3, 4)
    # Heavy vertical brass hinge barrel bolted along left edge of opening (-7.8)
    sc.sculpt_capsule((-7.8, 7.6, 0.2), (-7.8, 18.0, 0.2), 1.65, 1.65, M2, 5, flat_caps=True)
    # Circular porthole hatch door + ice-blue glass pane + dog-clamp swung WIDE OPEN ~52 deg outward around left hinge!
    rm_open = rot_y(-52.0)
    hinge_x, hinge_z = -7.6, 0.4
    door_local = (6.4, 0.0, 0.4)
    dv = rm_open @ door_local
    dc = (hinge_x + float(dv[0]), 12.8 + float(dv[1]), hinge_z + float(dv[2]))
    sc.add_ring_torus(dc, 6.2, 1.5, M2, 6, rot_mat=rm_open, n_seg=20, n_sides=8)
    sc.sculpt_ellipsoid(dc, (5.2, 5.2, 1.3), M4, 7, local_rot=rm_open)
    # Crossbar & protruding latch handle on the swung-open door edge
    v_h0 = rm_open @ (1.4, 0.0, 1.6)
    v_h1 = rm_open @ (11.4, 0.0, 1.6)
    sc.sculpt_capsule(
        (hinge_x + float(v_h0[0]), 12.8, hinge_z + float(v_h0[2])),
        (hinge_x + float(v_h1[0]), 12.8, hinge_z + float(v_h1[2])),
        0.75, 0.75, M1, 8,
    )
    v_dog = rm_open @ (13.4, 0.0, 1.2)
    sc.sculpt_ellipsoid((hinge_x + float(v_dog[0]), 12.8, hinge_z + float(v_dog[2])), (1.4, 2.2, 1.4), M2, 9)


def _sculpt_coral_filter_mesh(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #17: Scalloped octagonal verdigris-brass desalination strainer with glowing coral cells."""
    # Octagonal sea-patina verdigris outer housing + gleaming brass retainer ring
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.8, 2.0, M1, 1, n_seg=8, n_sides=8, relief=RELIEF_CHITIN)
    sc.add_ring_torus((0.0, 13.0, 1.3), 7.5, 1.05, M2, 2, n_seg=8, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 13.0, -0.6), (7.2, 7.2, 1.8), M4, 3, relief=RELIEF_SCALES)
    # 4 diagonal coral-branch ribs + 5 glowing magenta-pink mineral filter nodules
    for di in range(4):
        da = di * math.pi * 0.5 + math.pi * 0.25
        sc.sculpt_capsule((0.0, 13.0, 1.2), (math.cos(da) * 6.8, 13.0 + math.sin(da) * 6.8, 1.2), 0.95, 0.8, M2, 4)
        sc.add_faceted_gem((math.cos(da) * 4.4, 13.0 + math.sin(da) * 4.4, 1.8), (1.85, 1.85, 1.4), M3, 5 + di, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 2.0), (2.6, 2.6, 1.6), M3, 9, n_sides=8)


def _sculpt_pressure_regulator(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #18: Twin-stage diving-helmet breathing regulator with dual dial gauges & curved hose loop."""
    # Central machined brass manifold block
    sc.add_beveled_box((0.0, 15.8, 0.0), (9.6, 5.4, 5.6), 0.85, M1, 1)
    # Twin side-by-side circular silver-rimmed depth & air pressure gauges crowning the manifold!
    for sx, rad in ((-4.8, 4.0), (4.8, 3.4)):
        sc.add_ring_torus((sx, 19.6, 0.4), rad, 1.05, M2, 2, n_seg=18, n_sides=6)
        sc.sculpt_ellipsoid((sx, 19.6, 0.0), (rad * 0.85, rad * 0.85, 1.8), M4, 3)
        sc.add_faceted_gem((sx, 19.6, 1.5), (rad * 0.55, rad * 0.55, 1.1), M3, 4, n_sides=6)
    # Bold looping corrugated deep-navy diving air hose arcing gracefully underneath!
    hose = [(-4.2, 13.2, 0.0), (-7.8, 8.2, 0.0), (0.0, 3.6, 0.0), (7.8, 8.2, 0.0), (4.2, 13.2, 0.0)]
    sc.add_spline_tube(hose, [2.1, 2.2, 2.3, 2.2, 2.1], [1.9, 2.0, 2.1, 2.0, 1.9], M4, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=8)
    for tx in (-7.4, 0.0, 7.4):
        ty = 8.2 if tx != 0.0 else 3.6
        sc.add_ring_torus((tx, ty, 0.0), 2.5, 0.7, M1, 6, rot_mat=rot_x(90.0) if tx != 0.0 else rot_y(90.0), n_seg=12, n_sides=6)


def _sculpt_trench_cable_reel(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #20: Upright maritime deck capstan winch drum wound with steel-teal tether & glowing fiber line."""
    # Heavy bolted top & bottom brass-iron winch drum flanges (wide & flat so it clearly reads as a winch reel!)
    for sy in (4.6, 19.8):
        sc.sculpt_ellipsoid((0.0, sy, 0.0), (8.8, 1.8, 8.8), M1, 1, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus((0.0, sy, 0.0), 8.6, 1.35, M2, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # 4 stacked glowing cyan & teal armored deep-sea cable windings around the recessed drum core
    for wi in range(4):
        wy = 7.8 + wi * 3.0
        sc.add_ring_torus((0.0, wy, 0.0), 5.8, 1.5, M3 if wi % 2 == 1 else M4, 3 + wi, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    # Bold brass manual winch hand-crank arm protruding cleanly to +X with handle grip!
    sc.sculpt_capsule((0.0, 21.8, 0.0), (9.4, 21.8, 0.0), 1.55, 1.45, M2, 8)
    sc.sculpt_capsule((9.4, 21.8, 0.0), (9.4, 15.8, 0.0), 1.55, 1.45, M1, 9)
    sc.sculpt_ellipsoid((9.4, 15.4, 0.0), (1.9, 1.9, 1.9), M2, 10)


def _sculpt_bathysphere_manifold(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #21: Triangular 3-nozzle copper-brass pressure distribution chamber with upper glowing dome."""
    # Flanged hexagonal copper-brass base plate
    sc.sculpt_capsule((0.0, 2.8, 0.0), (0.0, 5.6, 0.0), 8.4, 8.6, M1, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 5.6, 0.0), 8.6, 1.15, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Central pressurized teal-copper dome reservoir + glowing cyan pressure core dome on top!
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 16.4, 0.0), 5.8, 5.2, M4, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 16.0, 0.0), 5.6, 1.15, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 17.8, 0.0), (4.6, 4.8, 4.6), M3, 5)
    # 3 bold flared brass pressure outlet nozzles jutting radially at 120 deg intervals!
    for ni in range(3):
        na = ni * math.tau / 3.0 + 0.52
        cx, cz = math.cos(na), math.sin(na)
        sc.sculpt_capsule((cx * 4.8, 10.6, cz * 4.8), (cx * 9.8, 12.2, cz * 9.8), 2.25, 1.85, M1, 6 + ni, flat_caps=True)
        sc.add_ring_torus((cx * 9.6, 12.1, cz * 9.6), 2.35, 0.75, M2, 9, rot_mat=rot_y(-math.degrees(na) + 90.0), n_seg=14, n_sides=6)


def _sculpt_seawater_alembic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #23: Stout copper-and-glass marine desalination kettle with spiral condenser & cyan droplet."""
    # Riveted copper tripod collar ring
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 6.8, 2.2, math.sin(la) * 6.2), (math.cos(la) * 4.8, 8.4, math.sin(la) * 4.4), 1.25, 1.35, M4, 1)
    # Squat copper boiling drum + translucent glass condenser hood
    sc.sculpt_ellipsoid((-2.4, 10.4, 0.0), (6.0, 5.2, 5.8), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.4, 13.8, 0.0), 5.6, 1.1, M4, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-2.4, 16.4, 0.0), (4.6, 3.8, 4.6), M2, 4)
    # Arched brass steam bridge feeding a coiled vertical condenser tube + glowing cyan distillate drop!
    bridge = [(-2.4, 19.6, 0.0), (2.2, 22.8, 0.0), (7.2, 19.6, 0.0), (7.4, 13.0, 0.0)]
    sc.add_spline_tube(bridge, [1.8, 1.5, 1.35, 1.15], [1.65, 1.4, 1.25, 1.05], M4, 5, n_rings=14, n_sides=8)
    for ry in (15.6, 13.2):
        sc.add_ring_torus((7.4, ry, 0.0), 2.5, 0.8, M1, 6, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((7.4, 9.2, 0.0), (2.6, 3.4, 2.6), M3, 7, n_sides=6)
    sc.add_faceted_gem((-2.4, 10.4, 5.6), (2.3, 2.5, 1.5), M3, 8, n_sides=6)


def _sculpt_abyssal_gyroscope(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #24: Industrial brass flywheel rotor inside a heavy U-bracket stand with horizontal axle & baseplate."""
    # Heavy bolted steel rectangular baseplate with 4 silver hex anchor bolts
    sc.add_beveled_box((0.0, 3.8, 0.0), (19.0, 3.4, 11.2), 0.75, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    for bx in (-7.4, 7.4):
        for bz in (-3.6, 3.6):
            sc.sculpt_ellipsoid((bx, 5.8, bz), (1.25, 1.0, 1.25), M2, 2)
    # Heavy twin mechanical U-bracket bearing stanchions rising at left & right flanks
    for sx in (-7.4, 7.4):
        sc.add_beveled_box((sx, 10.6, 0.0), (3.4, 11.4, 6.2), 0.65, M4, 3)
        sc.add_beveled_box((sx, 15.8, 0.0), (4.0, 4.4, 5.4), 0.65, M2, 4)
    # Thick horizontal machined steel axle shaft piercing cleanly through both U-bracket bearings!
    sc.sculpt_capsule((-10.4, 15.6, 0.0), (10.4, 15.6, 0.0), 1.85, 1.85, M2, 5, flat_caps=True)
    for sx in (-10.4, 10.4):
        sc.sculpt_ellipsoid((sx, 15.6, 0.0), (1.4, 2.3, 2.3), M1, 6)
    # Heavy solid industrial brass flywheel inertia rotor disc rotating vertically around X-axle!
    sc.add_ring_torus((0.0, 15.6, 0.0), 6.6, 1.75, M1, 7, rot_mat=rot_y(90.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 15.6, 0.0), (2.2, 5.6, 5.6), M1, 8, relief=RELIEF_FLUTED_ARMOR)
    # Proud glowing coral-magenta magnetic tachometer band & dual hub sensor crystals + baseplate status gem!
    sc.add_ring_torus((0.0, 15.6, 0.0), 8.2, 1.15, M3, 9, rot_mat=rot_y(90.0), n_seg=22, n_sides=6)
    for sx in (-2.6, 2.6):
        sc.add_faceted_gem((sx, 15.6, 0.0), (1.6, 2.8, 2.8), M3, 10, n_sides=6)
    sc.add_faceted_gem((0.0, 3.8, 5.8), (2.2, 1.5, 1.4), M3, 11, n_sides=6)


def _sculpt_bulkhead_rib_frame(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mat #25: Arched riveted navy-iron submarine bulkhead portal frame with brass hatch wheel & cyan seal."""
    # Heavy trapezoidal ship-deck sill base
    sc.add_beveled_box((0.0, 3.6, 0.0), (18.6, 3.4, 6.0), 0.75, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Rounded stadium submarine watertight bulkhead arch frame
    arch_l = [(-7.4, 4.8, 0.0), (-7.8, 15.8, 0.0), (-4.6, 22.0, 0.0), (0.0, 23.6, 0.0)]
    arch_r = [(7.4, 4.8, 0.0), (7.8, 15.8, 0.0), (4.6, 22.0, 0.0), (0.0, 23.6, 0.0)]
    sc.add_spline_tube(arch_l, [2.4, 2.2, 2.0, 1.9], [2.2, 2.0, 1.8, 1.7], M1, 2, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8)
    sc.add_spline_tube(arch_r, [2.4, 2.2, 2.0, 1.9], [2.2, 2.0, 1.8, 1.7], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8)
    # Inner glowing cyan airtight pressure seal gasket + brass spoked hatch-wheel lock dead-center!
    sc.add_ring_torus((0.0, 14.0, 0.0), 5.6, 1.0, M3, 4, n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 1.6), 4.0, 1.05, M2, 5, n_seg=16, n_sides=6)
    for si in range(4):
        sa = si * math.pi * 0.5
        sc.sculpt_capsule((0.0, 14.0, 1.6), (math.cos(sa) * 3.8, 14.0 + math.sin(sa) * 3.8, 1.6), 0.7, 0.7, M2, 6)
    sc.sculpt_ellipsoid((0.0, 14.0, 2.2), (1.7, 1.7, 1.4), M4, 7)


def _sculpt_nautical_chart_map(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #1: Unfurled aged-parchment nautical sea chart on brass rollers with glowing compass-rose."""
    rm = rot_y(-12.0)
    sc.add_beveled_box((0.0, 13.0, 0.0), (16.4, 16.4, 2.4), 0.5, M1, 1, rot_mat=rm)
    # Twin horizontal wooden-brass nautical chart rollers at top & bottom
    for ry in (4.6, 21.4):
        sc.sculpt_capsule((-9.6, ry, 0.4), (9.6, ry, 0.4), 1.85, 1.85, M2, 2, flat_caps=True)
        for sx in (-10.0, 10.0):
            sc.sculpt_ellipsoid((sx, ry, 0.4), (1.7, 2.2, 2.2), M4, 3)
    # Glowing cyan 4-point nautical compass rose & trench route drawn cleanly on map face!
    sc.add_ring_torus((0.0, 13.0, 1.7), 5.2, 0.85, M3, 4, rot_mat=rm, n_seg=20, n_sides=6)
    for ci in range(4):
        ca = ci * math.pi * 0.5
        sc.add_crystal_prism((0.0, 13.0, 1.8), (math.cos(ca), math.sin(ca), 0.0), 5.6, 1.25, M3, 5 + ci, n_sides=4)
    sc.add_faceted_gem((0.0, 13.0, 2.2), (2.2, 2.2, 1.3), M2, 9, n_sides=8)


def _sculpt_diving_scroll_tube(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #2: Watertight sea-teal blueprint diving tube sealed with bolted brass caps & coral seal."""
    sc.sculpt_capsule((-8.0, 13.0, 0.0), (8.0, 13.0, 0.0), 4.4, 4.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-8.2, 8.2):
        sc.sculpt_capsule((sx - 1.5, 13.0, 0.0), (sx + 1.5, 13.0, 0.0), 5.3, 5.3, M2, 2, flat_caps=True)
        sc.add_ring_torus((sx, 13.0, 0.0), 5.6, 1.0, M4, 3, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_ring_torus((0.0, 13.0, 0.0), 4.8, 1.15, M2, 4, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 4.9), (3.4, 3.8, 2.2), M3, 5, n_sides=8)
    # Top brass dive-carabiner suspension loop
    sc.add_ring_torus((-4.2, 18.4, 0.0), 2.2, 0.8, M2, 6, n_seg=14, n_sides=6)


def _sculpt_sonar_holo_slate(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Blueprint #3: Rugged waterproof navy-and-brass sonar display slate projecting concentric holo-rings."""
    rm = rot_y(-16.0) @ rot_x(8.0)
    sc.add_beveled_box((0.0, 11.8, 0.0), (16.4, 17.0, 3.8), 1.0, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 11.8, 1.6), (12.8, 13.2, 1.5), 0.45, M4, 2, rot_mat=rm)
    for sx in (-8.6, 8.6):
        sc.sculpt_capsule((sx, 6.4, 0.2), (sx, 17.2, 0.2), 1.5, 1.5, M2, 3, flat_caps=True)
    # Floating concentric holographic cyan sonar radar rings & sweeping ping needle above screen!
    sc.add_ring_torus((0.0, 12.2, 3.4), 5.0, 0.85, M3, 4, rot_mat=rm, n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 12.2, 4.0), 2.6, 0.75, M3, 5, rot_mat=rm, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 12.2, 4.4), (3.8, 15.6, 4.4), 0.85, 0.65, M2, 6)
    # Top waterproof sonar antenna nub glowing cyan
    sc.sculpt_capsule((5.4, 19.6, 0.0), (5.4, 23.6, 0.0), 1.2, 0.9, M2, 7)
    sc.add_faceted_gem((5.4, 24.4, 0.0), (1.8, 1.8, 1.8), M3, 8, n_sides=6)


# --- Consumables & Stimpacks Bespoke Sculptors (ALL unique silhouettes!) ---

def _sculpt_diving_pressure_syringe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Syringe #1: Heavy nautical brass-teal pressure auto-injector with side pressure dial & needle."""
    sc.add_beveled_box((0.0, 2.8, 0.0), (9.4, 2.4, 3.4), 0.6, M2, 1)
    sc.sculpt_capsule((0.0, 3.8, 0.0), (0.0, 8.2, 0.0), 2.1, 2.1, M4, 2)
    sc.add_beveled_box((0.0, 8.4, 0.0), (11.6, 2.4, 4.6), 0.55, M1, 3)
    sc.sculpt_capsule((0.0, 9.0, 0.0), (0.0, 18.6, 0.0), 3.8, 3.7, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-3.9, 3.9):
        sc.sculpt_capsule((sx, 9.0, 0.0), (sx, 18.6, 0.0), 1.15, 1.15, M1, 5)
    # Side circular brass diving pressure gauge dial (signature maritime detail!)
    sc.add_ring_torus((6.4, 13.8, 0.0), 2.5, 0.85, M2, 6, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((6.4, 13.8, 0.0), (1.8, 1.8, 1.5), M4, 7)
    sc.sculpt_capsule((0.0, 18.6, 0.0), (0.0, 21.6, 0.0), 3.4, 1.55, M2, 8, flat_caps=True)
    sc.sculpt_capsule((0.0, 21.6, 0.0), (0.0, 26.0, 0.0), 1.05, 0.55, M4, 9)


def _sculpt_turbine_overdrive_syringe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Syringe #2: Mechanical hydro-turbine stim-injector with flared brass fin-collar & armored needle."""
    # Chunky bolted cross-pommel plunger knob
    sc.sculpt_ellipsoid((0.0, 3.2, 0.0), (4.0, 2.4, 3.6), M2, 1)
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 9.0, 0.0), 2.2, 2.2, M4, 2)
    # Wide 4-fin mini-turbine collar around lower injector waist!
    sc.add_ring_torus((0.0, 9.4, 0.0), 5.6, 1.35, M1, 3, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-6.2, 6.2):
        sc.sculpt_capsule((sx * 0.75, 8.6, 0.0), (sx, 11.4, 0.0), 1.35, 1.0, M2, 4)
    # Faceted glowing golden hydro-overdrive plasma chamber inside ribbed rings
    sc.sculpt_capsule((0.0, 10.2, 0.0), (0.0, 19.2, 0.0), 4.0, 3.8, M3, 5, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for ry in (12.6, 16.4):
        sc.add_ring_torus((0.0, ry, 0.0), 4.4, 0.95, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 22.0, 0.0), 3.6, 1.6, M4, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 1.1, 0.55, M2, 8)


def _sculpt_sonar_fork_syringe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Syringe #3: Acoustic sonar stim-syringe with twin curved tuning-fork wings & ring plunger."""
    # Looped ergonomic ring plunger
    sc.add_ring_torus((0.0, 3.6, 0.0), 3.4, 1.1, M4, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 6.6, 0.0), (0.0, 10.0, 0.0), 1.9, 2.1, M2, 2)
    # Central glowing bioluminescent kelp-lime sonar vial barrel
    sc.sculpt_capsule((0.0, 10.2, 0.0), (0.0, 19.4, 0.0), 3.3, 3.1, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.add_beveled_box((0.0, 10.2, 0.0), (9.6, 2.2, 4.2), 0.5, M2, 4)
    # Twin curved acoustic tuning-fork stabilizer prongs sweeping gracefully beside the ampoule!
    for sx in (-1.0, 1.0):
        fork = [(sx * 4.4, 10.4, 0.0), (sx * 6.8, 15.6, 0.0), (sx * 4.8, 21.6, 0.0)]
        sc.add_spline_tube(fork, [1.35, 1.2, 0.85], [1.2, 1.05, 0.75], M1, 5, n_rings=12, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 22.2, 0.0), 2.9, 1.35, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 22.2, 0.0), (0.0, 26.2, 0.0), 1.0, 0.55, M1, 7)


def _sculpt_nautilus_shell_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana Flask #1: Spiral fluted pearl-silver nautilus shell bottle cradling sapphire acoustic nectar."""
    # Broad pearlescent shell spiral coil curving gracefully around a glowing sapphire chamber!
    s_pts = []
    r_a, r_b = [], []
    for k in range(22):
        t = k / 21.0
        ang = -0.5 + t * math.tau * 1.18
        rr = 2.2 + t * 5.6
        s_pts.append((math.cos(ang) * rr, 11.4 + math.sin(ang) * rr, 0.0))
        rad = 1.4 + t * 3.0
        r_a.append(rad)
        r_b.append(rad * 0.85)
    sc.add_spline_tube(s_pts, r_a, r_b, M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=24, n_sides=10)
    # Glowing sapphire mana orb nested at the heart of the nautilus spiral
    sc.sculpt_ellipsoid((0.2, 11.4, 1.8), (4.6, 4.6, 3.6), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.2, 11.4, 2.2), 4.8, 0.9, M2, 3, n_seg=18, n_sides=6)
    # Brass neck collar & corked pouring spout rising at top-right of shell mouth
    sc.sculpt_capsule((3.4, 17.4, 0.0), (4.6, 21.8, 0.0), 2.8, 2.2, M4, 4, flat_caps=True)
    sc.add_ring_torus((4.4, 21.4, 0.0), 2.9, 0.9, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((4.8, 23.2, 0.0), (2.2, 1.8, 2.2), M2, 6)


def _sculpt_scuba_oxygen_canister(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mana Flask #2: Pressurized steel-teal diving mana cylinder with brass regulator valve & cyan window."""
    # Heavy rubber-silver tank boot base + cylindrical diving pressure tank
    sc.sculpt_capsule((0.0, 2.6, 0.0), (0.0, 5.4, 0.0), 6.2, 6.4, M4, 1, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 17.6, 0.0), 6.2, 6.2, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 17.6, 0.0), (6.2, 3.0, 6.2), M1, 3)
    # Twin heavy brass strap bands + bright front vertical cyan fluid level sight-tube!
    for ry in (7.8, 15.2):
        sc.add_ring_torus((0.0, ry, 0.0), 6.5, 1.1, M2, 4, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.sculpt_capsule((0.0, 8.2, 5.6), (0.0, 15.4, 5.6), 2.1, 2.1, M3, 5, relief=RELIEF_GEL_CAUSTIC)
    # Brass K-valve top neck + side handwheel knob
    sc.sculpt_capsule((0.0, 20.0, 0.0), (0.0, 23.8, 0.0), 2.4, 2.0, M2, 6, flat_caps=True)
    sc.sculpt_capsule((2.0, 22.6, 0.0), (5.8, 22.6, 0.0), 1.35, 1.2, M2, 7, flat_caps=True)
    sc.add_ring_torus((6.2, 22.6, 0.0), 2.2, 0.75, M4, 8, rot_mat=rot_y(90.0), n_seg=12, n_sides=6)


def _sculpt_twin_porthole_ampoules(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Tonic #1: Parallel crimson HP & cyan MP ampoules locked in a riveted brass bridge rack."""
    # Heavy bolted brass bottom cradle & upper yoke bridge (upright H-rack, distinct from X-vials!)
    sc.add_beveled_box((0.0, 4.0, 0.0), (15.8, 3.0, 6.6), 0.7, M1, 1)
    sc.add_beveled_box((0.0, 19.6, 0.0), (15.2, 2.8, 6.4), 0.65, M1, 2)
    # Left glowing crimson HP tube + Right glowing cyan MP tube standing upright in parallel!
    sc.sculpt_capsule((-4.4, 5.4, 0.0), (-4.4, 18.6, 0.0), 3.3, 3.3, M2, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((4.4, 5.4, 0.0), (4.4, 18.6, 0.0), 3.3, 3.3, M3, 4, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    for sx in (-4.4, 4.4):
        sc.add_ring_torus((sx, 12.0, 0.0), 3.7, 0.85, M1, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Central arched crossover pressure pipe & shared top brass drinking valve
    sc.sculpt_capsule((0.0, 20.6, 0.0), (0.0, 24.4, 0.0), 2.3, 1.9, M4, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 23.6, 0.0), 2.7, 0.85, M1, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _sculpt_clam_pearl_goblet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dual Tonic #2: Wide squat two-handled golden royal clam-bowl glowing with dual crimson + cyan nectar!"""
    # Low squat royal golden ring-foot base (broad & low, totally distinct from tall goblet!)
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.2, 0.0), 7.6, 6.4, M1, 1, flat_caps=True)
    sc.add_ring_torus((0.0, 5.2, 0.0), 7.2, 1.15, M1, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Wide squat scalloped golden-and-pearl giant clam-bowl basin!
    sc.sculpt_ellipsoid((0.0, 10.0, 0.0), (9.4, 4.8, 7.6), M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.6, 0.0), 9.4, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    # Twin dramatic sweeping golden royal loop-handles / pouring spouts curving boldly out left & right!
    for sx in (-1.0, 1.0):
        hdl = [(sx * 8.2, 8.2, 0.0), (sx * 11.8, 12.4, 0.0), (sx * 10.6, 17.6, 0.0), (sx * 7.6, 15.8, 0.0)]
        sc.add_spline_tube(hdl, [1.55, 1.7, 1.4, 1.2], [1.3, 1.4, 1.15, 1.0], M1, 5, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 10.8, 17.6, 0.0), (1.7, 1.7, 1.7), M5, 6)
    # Brimming dual glowing nectar pools: left glowing CRIMSON HP (M4) + right glowing CYAN MP (M3)!
    sc.sculpt_ellipsoid((-3.4, 14.0, 0.4), (4.6, 3.0, 5.2), M4, 7, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((3.4, 14.0, 0.4), (4.6, 3.0, 5.2), M3, 8, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((-3.6, 17.4, 0.4), (2.7, 3.2, 2.7), M4, 9, n_sides=8)
    sc.add_faceted_gem((3.6, 17.4, 0.4), (2.7, 3.2, 2.7), M3, 10, n_sides=8)
    # Central arched pearl-gold clam crest divider between the twin glowing nectar pools
    sc.sculpt_capsule((0.0, 12.6, -5.8), (0.0, 12.6, 5.8), 1.15, 1.15, M2, 11)
    sc.add_beveled_box((0.0, 15.6, 0.0), (1.8, 4.6, 2.6), 0.4, M1, 12)


def _sculpt_diving_bell_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat Elixir #2: Armored pressure hipflask / faceted ribbed glass bottle with corked neck & brass straps."""
    # Flat curved rectangular armored pressure hipflask body in verdigris & glowing ribbed cyan glass!
    sc.add_beveled_box((0.0, 10.4, 0.0), (14.4, 13.6, 6.8), 1.8, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Prominent glowing cyan faceted glass liquid belly visible across the front & back armor cutouts!
    sc.add_beveled_box((0.0, 10.4, 0.0), (11.4, 10.6, 8.6), 1.4, M3, 2, relief=RELIEF_GEL_CAUSTIC)
    # Bold diagonal crossed antique-brass armored pressure strapping + central silver ward medallion!
    sc.sculpt_capsule((-6.8, 4.6, 4.0), (6.8, 16.2, 4.0), 1.25, 1.25, M4, 3)
    sc.sculpt_capsule((6.8, 4.6, 4.0), (-6.8, 16.2, 4.0), 1.25, 1.25, M4, 4)
    sc.add_ring_torus((0.0, 10.4, 4.4), 2.8, 0.9, M2, 5, n_seg=16, n_sides=6)
    # Silver reinforced hipflask base boot & shoulder collar
    sc.add_beveled_box((0.0, 3.6, 0.0), (14.8, 2.4, 7.6), 0.7, M2, 6)
    sc.add_beveled_box((0.0, 17.0, 0.0), (12.4, 2.2, 7.0), 0.65, M2, 7)
    # Unmistakable narrow consumable potion neck + flared silver lip + waxed oak cork stopper!
    sc.sculpt_capsule((0.0, 17.8, 0.0), (0.0, 21.8, 0.0), 2.5, 2.2, M3, 8, flat_caps=True)
    sc.add_ring_torus((0.0, 21.4, 0.0), 2.8, 0.9, M2, 9, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 21.8, 0.0), (0.0, 24.8, 0.0), 1.9, 2.35, M5, 10, flat_caps=True, relief=RELIEF_BARK)


def _sculpt_sea_urchin_flacon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat Elixir #3: Ornate pearl-silver & gold flacon ringed with 6 pearl prongs cradling starlight orb."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 5.6, 4.6, M4, 1, flat_caps=True)
    # Glowing faceted abyssal-violet starlight pearl orb at heart
    sc.add_faceted_gem((0.0, 12.6, 0.0), (6.0, 6.0, 6.0), M3, 2, n_sides=8)
    # 6 arched pearl-silver & gold sea-urchin crown ribs embracing the radiant sphere
    for ui in range(6):
        ua = ui * math.tau / 6.0
        cx, cz = math.cos(ua), math.sin(ua)
        rib = [(cx * 4.4, 4.8, cz * 4.4), (cx * 8.4, 12.2, cz * 8.4), (cx * 4.6, 19.0, cz * 4.6)]
        sc.add_spline_tube(rib, [1.4, 1.55, 1.05], [1.15, 1.25, 0.85], M1 if ui % 2 == 0 else M2, 3 + ui, n_rings=10, n_sides=6)
        sc.sculpt_ellipsoid((cx * 9.0, 12.2, cz * 9.0), (1.4, 1.4, 1.4), M2, 9)
    sc.sculpt_capsule((0.0, 18.4, 0.0), (0.0, 21.6, 0.0), 2.4, 2.0, M2, 10, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.6, 0.0), (3.0, 2.8, 3.0), M1, 11, n_sides=8)


def _sculpt_kelp_lantern_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat Elixir #5: Bulbous jade-and-gold sea-kelp amphora embraced by twin sea-frond handles."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 4.8, 0.0), 5.6, 4.4, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (7.4, 6.8, 7.2), M1, 2, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 15.2, 0.0), 6.8, 1.25, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Overflowing blazing golden-amber sea-surge crystal dome + front medallion
    sc.sculpt_ellipsoid((0.0, 17.6, 0.0), (5.2, 4.0, 5.2), M3, 4)
    sc.add_crystal_prism((0.0, 18.0, 0.0), (0.0, 1.0, 0.0), 7.2, 2.6, M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 7.0), (2.8, 3.4, 1.7), M3, 6, n_sides=6)
    # Twin undulating sea-kelp frond ear handles curling boldly to left & right!
    for sx in (-1.0, 1.0):
        fr = [(sx * 6.4, 7.4, 0.0), (sx * 10.8, 12.6, 0.0), (sx * 8.4, 19.6, 0.0), (sx * 5.2, 22.0, 0.0)]
        sc.add_spline_tube(fr, [1.6, 1.75, 1.25, 0.85], [1.2, 1.25, 0.9, 0.65], M4, 7, n_rings=12, n_sides=6)


def _sculpt_barnacle_armor_canteen(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat Elixir #9: Flat octagonal navy-silver naval canteen ringed with 6 ice-blue pressure fins."""
    sc.add_faceted_gem((0.0, 11.6, 0.0), (8.6, 8.6, 5.0), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 11.6, 0.0), 8.2, 1.4, M2, 2, n_seg=8, n_sides=6)
    # 6 crisp protruding cyan abyssal frost-crystal fins around outer canteen edge!
    for fi in range(6):
        fa = fi * math.tau / 6.0 + 0.52
        sc.add_crystal_prism((math.cos(fa) * 7.6, 11.6 + math.sin(fa) * 7.6, 0.0), (math.cos(fa), math.sin(fa), 0.0), 4.2, 1.55, M3, 3 + fi, n_sides=4)
    # Embossed frosted shield crystal boss on front
    sc.add_faceted_gem((0.0, 11.6, 5.2), (3.4, 3.8, 2.0), M3, 9, n_sides=6)
    sc.sculpt_capsule((0.0, 19.4, 0.0), (0.0, 23.0, 0.0), 2.9, 2.4, M2, 10, flat_caps=True)
    sc.add_ring_torus((0.0, 22.6, 0.0), 3.0, 0.85, M4, 11, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)


def _sculpt_tentacle_wrapped_jug(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Combat Elixir #10: Stout abyssal battle jug gripped by two curling coral kraken tentacles & rage gem."""
    sc.sculpt_capsule((0.0, 2.4, 0.0), (0.0, 5.0, 0.0), 6.0, 6.8, M2, 1, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (7.8, 7.2, 7.4), M1, 2, relief=RELIEF_CHITIN)
    # Two bold curling coral-magenta kraken tentacles wrapping around the jug flanks & rising above!
    for sx in (-1.0, 1.0):
        ten = [(sx * 6.4, 6.2, 1.6), (sx * 10.6, 11.8, 0.8), (sx * 9.8, 18.8, -0.4), (sx * 6.4, 23.0, 0.6)]
        sc.add_spline_tube(ten, [2.1, 1.9, 1.35, 0.75], [1.85, 1.65, 1.15, 0.65], M4, 3, relief=RELIEF_SCALES, n_rings=14, n_sides=8)
    # Glowing crimson-coral rage gem locked inside a brass ring on jug belly
    sc.add_ring_torus((0.0, 11.4, 6.6), 4.0, 1.0, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 7.2), (3.2, 3.8, 2.0), M3, 5, n_sides=6)
    sc.sculpt_capsule((0.0, 17.6, 0.0), (0.0, 21.8, 0.0), 3.6, 3.0, M2, 6, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 22.8, 0.0), (2.7, 2.1, 2.7), M3, 7)


# --- Structures Bespoke Sculptors (6 bespoke + 4 station_styles = 10 unique structures!) ---

def _sculpt_bathysphere_floodlight(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #1: Heavy nautical brass-teal tripod floodlight drum projecting warm golden searchlight!"""
    # Stable 3-legged weighted nautical tripod stand
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.2, 2.0, math.sin(la) * 7.2), (0.0, 11.2, 0.0), 1.55, 1.75, M4, 1)
    sc.sculpt_capsule((0.0, 9.6, 0.0), (0.0, 14.4, 0.0), 3.2, 2.6, M1, 2, flat_caps=True)
    # Swiveling yoke cradle + domed teal searchlight rear drum (flattened ellipsoid so front stays open for golden lens!)
    for sx in (-7.0, 7.0):
        sc.sculpt_capsule((sx * 0.55, 13.4, 0.0), (sx, 19.2, 0.0), 1.35, 1.35, M1, 3)
    sc.sculpt_ellipsoid((0.0, 19.2, -3.0), (6.6, 6.6, 4.4), M2, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 19.2, 1.2), 6.8, 1.55, M1, 5, n_seg=20, n_sides=8)
    # Blazing warm golden floodlight convex lens dome gleaming boldly out the front!
    sc.sculpt_ellipsoid((0.0, 19.2, 2.4), (5.6, 5.6, 3.2), M3, 6)
    sc.add_faceted_gem((0.0, 19.2, 4.2), (4.4, 4.4, 2.2), M3, 7, n_sides=8)


def _sculpt_coral_beacon_lantern(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #2: Tiered bronze-verdigris reef pedestal sprouting branching pink coral cradling beacon orb."""
    sc.add_beveled_box((0.0, 3.4, 0.0), (14.4, 3.4, 12.6), 0.85, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_capsule((0.0, 4.8, 0.0), (0.0, 12.6, 0.0), 4.4, 3.4, M2, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.6, 0.0), 5.6, 1.25, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # 4 branching vibrant coral-pink antlers rising gracefully around the glowing magenta pearl orb!
    for ci in range(4):
        ca = ci * math.pi * 0.5 + math.pi * 0.25
        cx, cz = math.cos(ca), math.sin(ca)
        branch = [(cx * 4.4, 12.6, cz * 4.4), (cx * 8.4, 17.6, cz * 8.4), (cx * 7.2, 23.6, cz * 7.2)]
        sc.add_spline_tube(branch, [1.8, 1.55, 0.95], [1.55, 1.35, 0.85], M1, 4 + ci, relief=RELIEF_SCALES, n_rings=12, n_sides=6)
        sc.sculpt_capsule((cx * 7.4, 16.6, cz * 7.4), (cx * 10.2, 20.4, cz * 10.2), 1.15, 0.65, M1, 8)
    sc.add_faceted_gem((0.0, 19.0, 0.0), (4.6, 5.2, 4.6), M3, 9, n_sides=8)


def _sculpt_kelp_abyssal_lamp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #3: Diving-bell bronze nautical ship lantern draped with jade kelp fronds & aqua-green crystal."""
    # Bottom weighted bronze ballast cone + heavy octagonal lantern deck ring
    sc.add_crystal_prism((0.0, 6.2, 0.0), (0.0, -1.0, 0.0), 4.0, 3.0, M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 6.8, 0.0), 7.2, 1.45, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing aqua-green bioluminescent kelp lantern crystal core
    sc.sculpt_capsule((0.0, 7.6, 0.0), (0.0, 17.6, 0.0), 4.8, 4.6, M3, 3, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
    # 4 bronze protective storm-cage bars + draped emerald-jade sea-kelp ribbons!
    for bi in range(4):
        ba = bi * math.pi * 0.5 + math.pi * 0.25
        rx, rz = math.cos(ba) * 6.4, math.sin(ba) * 6.4
        sc.sculpt_capsule((rx, 7.0, rz), (rx, 18.2, rz), 1.05, 1.05, M1, 4 + bi)
    for sx in (-1.0, 1.0):
        kelp = [(sx * 6.6, 17.8, 1.4), (sx * 9.0, 13.4, 2.2), (sx * 7.6, 8.2, 1.2)]
        sc.add_spline_tube(kelp, [1.5, 1.7, 0.9], [1.0, 1.1, 0.65], M2, 8, n_rings=10, n_sides=6)
    # Domed verdigris storm-hood & top ship hanging ring
    sc.sculpt_ellipsoid((0.0, 19.2, 0.0), (7.6, 3.4, 7.6), M4, 9)
    sc.add_ring_torus((0.0, 23.6, 0.0), 2.5, 0.85, M1, 10, n_seg=14, n_sides=6)


def _sculpt_diving_bell_workshop(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #5: Wide horizontal two-bay diving-bell worktable with gantry crane, vise & twin side tanks."""
    rm = rot_y(12.0)
    # Sturdy bronze trestle legs & lower tool shelf forming an unmistakable wide workbench frame!
    for sx in (-7.4, 6.4):
        sc.add_beveled_box((sx, 6.6, 0.0), (3.4, 9.4, 10.0), 0.55, M4, 1, rot_mat=rm)
    sc.add_beveled_box((-0.5, 4.4, 0.0), (14.4, 2.0, 8.8), 0.45, M4, 2, rot_mat=rm)
    # Wide horizontal sea-teal armored two-bay tabletop rimmed in brass!
    sc.add_beveled_box((-0.5, 11.8, 0.0), (19.6, 3.0, 11.6), 0.75, M1, 3, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # Bay 1 (left): Heavy bolted brass bench vise clamping a glowing cyan bathysphere core + sonar blueprint pad!
    sc.add_beveled_box((-4.8, 14.6, 2.4), (5.0, 3.2, 3.8), 0.5, M2, 4, rot_mat=rm)
    sc.add_faceted_gem((-4.8, 16.4, 2.6), (2.2, 2.2, 2.0), M3, 5, n_sides=6)
    sc.add_beveled_box((1.6, 13.8, 1.4), (5.8, 1.4, 5.2), 0.35, M3, 6, rot_mat=rm)
    # Bay 2 (right flank): Twin vertical strapped brass-and-teal pressurized diving tanks with glowing gauges!
    for tz in (-2.4, 2.6):
        sc.sculpt_capsule((9.0, 4.0, tz), (9.0, 16.4, tz), 2.35, 2.35, M1, 7, flat_caps=True)
        sc.add_ring_torus((9.0, 10.6, tz), 2.6, 0.7, M2, 8, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((9.0, 17.4, tz), (1.7, 1.4, 1.7), M2, 9)
    # Overhanging L-shaped riveted brass gantry crane arm rising from rear left & suspending glowing work-hoist!
    gantry = [(-7.8, 12.6, -2.8), (-7.8, 22.8, -2.8), (1.4, 22.8, -0.8)]
    sc.add_spline_tube(gantry, [1.55, 1.45, 1.3], [1.45, 1.35, 1.2], M2, 10, n_rings=14, n_sides=6)
    sc.sculpt_capsule((1.4, 18.8, -0.8), (1.4, 22.8, -0.8), 0.8, 0.8, M4, 11)
    sc.add_faceted_gem((1.4, 17.8, -0.8), (2.2, 2.4, 2.2), M3, 12, n_sides=8)


def _sculpt_hydrothermal_forge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #7: Pressurized spherical bronze hydrothermal submarine boiler forge with twin chimneys."""
    # Heavy bolted deep-navy ballast deck pedestal
    sc.add_beveled_box((0.0, 3.4, 0.0), (18.8, 3.4, 12.4), 0.8, M4, 1)
    # Massive spherical bronze pressure-forge drum ringed in antique brass bands
    sc.sculpt_ellipsoid((0.0, 12.2, 0.0), (8.2, 7.6, 7.8), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.2, 0.0), 8.4, 1.25, M2, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # Roaring fiery hydrothermal vent furnace grate glowing bright orange on front belly!
    sc.add_ring_torus((0.0, 11.4, 7.0), 4.6, 1.15, M2, 4, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 11.4, 7.4), (3.8, 3.8, 2.2), M3, 5)
    # Twin symmetrical angled brass hydrothermal steam-vent chimneys rising like deep-sea vents!
    for sx in (-1.0, 1.0):
        stack = [(sx * 5.2, 17.0, -1.0), (sx * 7.0, 21.8, -1.0), (sx * 6.4, 25.0, -1.0)]
        sc.add_spline_tube(stack, [2.1, 1.85, 1.65], [2.0, 1.75, 1.55], M4, 6, n_rings=10, n_sides=8)
        sc.add_ring_torus((sx * 6.4, 24.4, -1.0), 2.1, 0.75, M2, 7, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_ellipsoid((sx * 6.4, 25.4, -1.0), (1.3, 1.1, 1.3), M3, 8)


def _sculpt_porthole_bulkhead_wall(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Structure #10: Wide riveted deep-sea watertight bulkhead door wall with glowing amber porthole & wheel."""
    # Heavy bolted steel-navy watertight deck threshold + bulkhead wall slab
    sc.add_beveled_box((0.0, 3.4, 0.0), (19.6, 3.4, 8.8), 0.75, M4, 1)
    sc.add_beveled_box((0.0, 13.6, 0.0), (18.2, 17.6, 6.2), 1.1, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Twin heavy riveted brass corner bulkhead buttresses
    for sx in (-8.4, 8.4):
        sc.add_beveled_box((sx, 13.6, 0.4), (3.0, 18.0, 7.2), 0.65, M2, 3)
    # Upper circular porthole window glowing warm amber-gold cabin light!
    sc.add_ring_torus((0.0, 17.2, 3.4), 4.0, 1.0, M2, 4, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 17.2, 3.8), (3.0, 3.0, 1.6), M3, 5, n_sides=8)
    # Lower 4-spoke brass watertight hatch locking wheel mounted on door panel!
    sc.add_ring_torus((0.0, 9.2, 3.6), 3.4, 0.95, M2, 6, n_seg=16, n_sides=6)
    for si in range(4):
        sa = si * math.pi * 0.5
        sc.sculpt_capsule((0.0, 9.2, 3.6), (math.cos(sa) * 3.3, 9.2 + math.sin(sa) * 3.3, 3.6), 0.65, 0.65, M4, 7)


# --- Boss Summons & 8 S19 Charybdis Bespoke Relics (ALL unique silhouettes!) ---

def _sculpt_charybdis_diving_bell_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Summon #1: Cast brass & verdigris diving bell gripped by coral kraken tentacles & cyan clapper."""
    # Crown shackle ring & heavy nautical mounting yoke
    sc.add_ring_torus((0.0, 23.6, 0.0), 2.7, 0.95, M1, 1, n_seg=16, n_sides=6)
    sc.sculpt_capsule((0.0, 19.6, 0.0), (0.0, 21.8, 0.0), 3.6, 2.2, M1, 2, flat_caps=True)
    # Iconic flared cast-brass & verdigris maritime bell body!
    sc.sculpt_capsule((0.0, 13.6, 0.0), (0.0, 19.6, 0.0), 6.2, 4.8, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 6.8, 0.0), (0.0, 13.8, 0.0), 8.6, 6.2, M2, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 6.8, 0.0), 8.8, 1.45, M1, 5, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    # Twin coral-magenta kraken tentacles wrapping aggressively around the diving bell waist!
    for sx in (-1.0, 1.0):
        ten = [(sx * 6.0, 16.4, 2.4), (sx * 9.8, 12.2, 1.4), (sx * 9.2, 6.8, -0.8), (sx * 6.8, 3.2, 1.0)]
        sc.add_spline_tube(ten, [1.8, 1.75, 1.35, 0.8], [1.6, 1.55, 1.2, 0.7], M4, 6, relief=RELIEF_SCALES, n_rings=14, n_sides=8)
    # Blazing bioluminescent cyan acoustic bell-clapper crystal suspended below the open skirt!
    sc.add_faceted_gem((0.0, 4.4, 0.0), (3.4, 3.8, 3.4), M3, 7, n_sides=8)
    sc.add_faceted_gem((0.0, 13.6, 6.4), (2.6, 3.2, 1.7), M3, 8, n_sides=6)


def _sculpt_maelstrom_conch_idol(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Summon #2: Sweeping spiral pearl-silver & coral giant conch horn erupting with cyan maelstrom."""
    # Grand diagonal spiral giant sea-conch shell tapering from pointed spire (-X,-Y) to wide flared lip (+X,+Y)!
    conch = [(-9.4, 4.2, -1.2), (-5.2, 7.6, -0.4), (0.4, 12.2, 0.2), (6.0, 16.4, 0.6)]
    sc.add_spline_tube(conch, [1.2, 3.2, 5.8, 7.0], [1.1, 3.0, 5.2, 6.0], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=10)
    # Aged-brass decorative war-horn collars & coral reef spire-spikes crowning the shell ridges!
    for cx, cy, rad in ((-5.2, 7.6, 3.6), (0.2, 12.0, 6.0)):
        sc.add_ring_torus((cx, cy, 0.0), rad, 1.05, M2, 2, rot_mat=rot_z(40.0) @ rot_y(90.0), n_seg=18, n_sides=6)
    for sx, sy in ((-4.0, 11.4), (-0.8, 16.2), (3.2, 19.6)):
        sc.add_crystal_prism((sx, sy, 0.0), (-0.35, 0.92, 0.12), 4.6, 1.55, M4, 3, n_sides=5)
    # Flared coral-pink inner shell lip & swirling blazing cyan maelstrom crystal surging out the mouth!
    sc.add_ring_torus((6.6, 16.8, 0.8), 6.2, 1.45, M4, 4, rot_mat=rot_z(38.0) @ rot_y(72.0), n_seg=18, n_sides=8)
    sc.add_faceted_gem((7.4, 17.4, 2.2), (4.4, 4.6, 3.6), M3, 5, n_sides=8)
    sc.add_ring_torus((7.8, 17.8, 3.0), 4.8, 0.85, M3, 6, rot_mat=rot_y(-30.0) @ rot_x(20.0), n_seg=16, n_sides=6)


def _sculpt_charybdis_crown(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Relic #1: Regal Brass & Pearl Abyssal Sea-Crown with 5 sweeping coral tentacle prongs."""
    rm = rot_x(18.0)
    # Heavy royal aged-brass & pearl-silver circlet band
    sc.add_ring_torus((0.0, 7.6, 0.0), 8.2, 2.05, M1, 1, rot_mat=rm @ rot_x(90.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.6, 0.0), 8.0, 1.15, M2, 2, rot_mat=rm @ rot_x(90.0), n_seg=20, n_sides=6)
    # 5 sweeping upward curling coral-magenta tentacle crown prongs around the circlet!
    for pi in range(5):
        pa = -math.pi * 0.42 + pi * (math.pi * 0.84 / 4.0)
        is_center = (pi == 2)
        h_top = 23.6 if is_center else (20.2 if pi in (1, 3) else 17.2)
        cx, cz = math.sin(pa), math.cos(pa)
        prong = [
            (cx * 7.8, 9.4, cz * 7.4),
            (cx * 9.2, (9.4 + h_top) * 0.54, cz * 8.4),
            (cx * (6.2 if not is_center else 0.0), h_top, cz * 6.8),
        ]
        sc.add_spline_tube(prong, [1.85, 1.55, 0.85], [1.5, 1.25, 0.75], M4 if pi % 2 == 1 else M1, 3 + pi, n_rings=12, n_sides=6)
        sc.sculpt_ellipsoid((prong[-1][0], prong[-1][1] + 0.8, prong[-1][2]), (1.6, 1.6, 1.6), M2, 8)
    # Giant faceted bioluminescent cyan tidal sapphire dominating the crown front!
    sc.add_faceted_gem((0.0, 14.6, 7.2), (3.8, 5.2, 2.4), M3, 9, n_sides=8)
    for sx in (-5.6, 5.6):
        sc.add_faceted_gem((sx, 12.2, 5.6), (2.2, 2.8, 1.7), M3, 10, n_sides=6)


def _sculpt_abyssal_eye_relic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Relic #2: Giant glowing cyan Kraken Optical Eye in coral-brass eyelid socket & 4 trailing cilia."""
    # Massive sculpted glowing bioluminescent cyan kraken eyeball sphere!
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (7.0, 7.0, 6.8), M3, 1)
    # Sharp dark-navy vertical abyssal slit pupil etched prominently on the front cornea!
    sc.add_beveled_box((0.0, 14.8, 6.4), (2.2, 9.6, 2.0), 0.45, M4, 2)
    # Sculpted coral-magenta upper & lower organic eyelid arches + brass arcane collar rim
    upper = [(-9.4, 14.8, 1.2), (-5.4, 21.8, 2.6), (0.0, 23.4, 3.0), (5.4, 21.8, 2.6), (9.4, 14.8, 1.2)]
    lower = [(-9.4, 14.8, 1.2), (-5.4, 8.0, 2.4), (0.0, 6.6, 2.8), (5.4, 8.0, 2.4), (9.4, 14.8, 1.2)]
    sc.add_spline_tube(upper, [1.5, 2.2, 2.5, 2.2, 1.5], [1.4, 2.0, 2.2, 2.0, 1.4], M1, 3, relief=RELIEF_SCALES, n_rings=16, n_sides=8)
    sc.add_spline_tube(lower, [1.4, 1.9, 2.1, 1.9, 1.4], [1.3, 1.7, 1.9, 1.7, 1.3], M1, 4, relief=RELIEF_SCALES, n_rings=16, n_sides=8)
    sc.add_ring_torus((0.0, 14.8, -0.8), 8.2, 1.35, M2, 5, n_seg=20, n_sides=6)
    # 4 delicate undulating brass-and-coral optic cilia tendrils trailing cleanly below!
    for ci, sx in enumerate((-4.6, -1.6, 1.6, 4.6)):
        cil = [(sx, 7.2, 0.6), (sx * 1.15, 4.2, 0.0), (sx * 0.85, 1.8, -0.4)]
        sc.add_spline_tube(cil, [1.3, 1.1, 0.7], [1.15, 0.95, 0.6], M2 if ci % 2 == 0 else M1, 6 + ci, n_rings=8, n_sides=6)


def _sculpt_kraken_beak_relic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Relic #3: Interlocking curved serrated giant kraken parrot-beak mounted on brass trophy collar."""
    # Riveted brass-and-navy nautical trophy mounting cuff at left (-X)
    sc.sculpt_capsule((-8.2, 12.6, 0.0), (-4.4, 12.6, 0.0), 6.2, 6.8, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-6.4, 12.6, 0.0), 7.0, 1.25, M4, 2, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    # Bold massive hooked pearl-ivory UPPER kraken beak curving powerfully rightward & downward!
    upper_beak = [(-4.8, 15.6, 0.0), (1.2, 19.8, 0.0), (7.6, 16.4, 0.0), (10.6, 9.8, 0.0)]
    sc.add_spline_tube(upper_beak, [4.2, 4.0, 2.7, 0.8], [3.6, 3.2, 2.0, 0.65], M1, 3, relief=RELIEF_CHITIN, n_rings=18, n_sides=8)
    # Curved sharp LOWER kraken mandible snapping upward toward upper beak tip!
    lower_beak = [(-4.8, 9.0, 0.0), (1.0, 5.4, 0.0), (6.4, 6.8, 0.0), (8.6, 10.0, 0.0)]
    sc.add_spline_tube(lower_beak, [3.2, 2.8, 1.9, 0.75], [2.8, 2.4, 1.6, 0.6], M4, 4, relief=RELIEF_CHITIN, n_rings=16, n_sides=8)
    # Glowing coral-magenta bioluminescent nerve crystal locked in the jaw hinge!
    sc.add_faceted_gem((-2.8, 13.0, 4.8), (2.8, 3.4, 1.8), M3, 5, n_sides=6)
    sc.sculpt_capsule((-1.4, 16.4, 2.6), (5.8, 15.8, 1.8), 1.05, 0.65, M3, 6)


def _sculpt_nautilus_open_codex(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Relic #4: OPEN spread brass-teal nautical codex with floating 3D glowing cyan nautilus hologram!"""
    rm_l = rot_z(24.0) @ rot_x(20.0)
    rm_r = rot_z(-24.0) @ rot_x(20.0)
    # Open left & right sea-teal covers bound in brass corner clasps (OPEN V-book, NOT closed clone!)
    sc.add_beveled_box((-5.6, 8.2, 0.0), (11.2, 2.2, 13.2), 0.45, M1, 1, rot_mat=rm_l, relief=RELIEF_BROCADE)
    sc.add_beveled_box((5.6, 8.2, 0.0), (11.2, 2.2, 13.2), 0.45, M1, 2, rot_mat=rm_r, relief=RELIEF_BROCADE)
    # Crisp pearl-silver parchment open pages fanned above the teal covers
    sc.add_beveled_box((-5.0, 9.8, 0.2), (9.8, 2.0, 11.6), 0.35, M4, 3, rot_mat=rm_l)
    sc.add_beveled_box((5.0, 9.8, 0.2), (9.8, 2.0, 11.6), 0.35, M4, 4, rot_mat=rm_r)
    # Heavy brass central spine bar
    sc.sculpt_capsule((0.0, 6.0, -6.2), (0.0, 6.0, 6.2), 2.1, 2.1, M2, 5, flat_caps=True)
    # Floating 3D glowing cyan golden-ratio spiral nautilus shell hologram hovering above the open pages!
    holo_pts = []
    h_ra, h_rb = [], []
    for k in range(20):
        t = k / 19.0
        ang = t * math.tau * 1.35
        rr = 1.2 + t * 4.4
        holo_pts.append((math.cos(ang) * rr, 18.4 + math.sin(ang) * rr, 0.8))
        rad = 0.7 + t * 1.15
        h_ra.append(rad)
        h_rb.append(rad * 0.85)
    sc.add_spline_tube(holo_pts, h_ra, h_rb, M3, 6, n_rings=22, n_sides=8)
    sc.add_faceted_gem((0.0, 18.4, 1.2), (2.2, 2.2, 1.8), M3, 7, n_sides=8)


def _sculpt_sonar_heart_relic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Relic #5: Pulsing bi-lobed coral-magenta Kraken Sonar Heart inside crossed brass acoustic gimbals."""
    # Pointed faceted organic bi-lobed coral-magenta heart crystal!
    sc.add_crystal_prism((0.0, 10.6, 0.0), (0.0, -1.0, 0.0), 7.6, 4.8, M3, 1, n_sides=8, tip_frac=0.62)
    sc.sculpt_ellipsoid((-2.8, 14.6, 0.0), (4.4, 4.8, 4.6), M3, 2, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_ellipsoid((2.8, 14.2, 0.0), (4.2, 4.6, 4.4), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    # Twin upward curving pearl-silver aortic sonar conduit tubes crowning the heart
    for sx in (-1.0, 1.0):
        art = [(sx * 2.2, 17.8, 0.0), (sx * 4.4, 21.8, 0.0), (sx * 2.4, 24.4, 0.0)]
        sc.add_spline_tube(art, [1.65, 1.45, 1.2], [1.5, 1.3, 1.1], M2, 4, n_rings=10, n_sides=6)
    # Twin tilted crossed aged-brass & teal acoustic resonance gimbal rings orbiting the beating heart!
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.8, 1.35, M1, 5, rot_mat=rot_x(52.0) @ rot_z(26.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 13.0, 0.0), 8.4, 1.2, M4, 6, rot_mat=rot_x(52.0) @ rot_z(-28.0), n_seg=22, n_sides=6)


def _sculpt_coral_trident_crest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Relic #6: Heraldic 3-pronged Pearl-Silver, Brass & Vibrant Coral-Pink Trident Crest."""
    # Ornate lower brass pommel grip & heraldic cross-guard collar
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.2, 2.6, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 9.6, 0.0), 4.4, 1.2, M2, 2, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Bold enlarged sweeping coral-pink reef scroll crossbar & curling branch arms!
    bar = [(-9.4, 14.8, 0.0), (-6.0, 10.4, 0.0), (0.0, 10.0, 0.0), (6.0, 10.4, 0.0), (9.4, 14.8, 0.0)]
    sc.add_spline_tube(bar, [2.1, 2.6, 2.8, 2.6, 2.1], [1.7, 2.1, 2.3, 2.1, 1.7], M4, 3, relief=RELIEF_SCALES, n_rings=18, n_sides=8)
    for sx in (-1.0, 1.0):
        curl = [(sx * 6.8, 10.2, 0.4), (sx * 10.4, 9.6, 0.6), (sx * 10.6, 13.6, 0.4)]
        sc.add_spline_tube(curl, [1.7, 1.5, 1.05], [1.4, 1.25, 0.9], M4, 9, n_rings=10, n_sides=6)
    # Tall central silver-cyan spearhead tine + twin curved CORAL-PINK (M4) outer trident prongs!
    sc.sculpt_capsule((0.0, 10.4, 0.0), (0.0, 19.6, 0.0), 2.2, 1.65, M1, 4)
    sc.add_crystal_prism((0.0, 18.0, 0.0), (0.0, 1.0, 0.0), 8.2, 2.5, M3, 5, n_sides=4)
    for sx in (-1.0, 1.0):
        tine = [(sx * 8.2, 13.8, 0.0), (sx * 9.4, 19.0, 0.0), (sx * 6.4, 24.0, 0.0)]
        sc.add_spline_tube(tine, [2.15, 1.95, 1.15], [1.75, 1.55, 0.95], M4, 6, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
        sc.add_crystal_prism((sx * 6.8, 22.0, 0.0), (-sx * 0.25, 0.96, 0.0), 4.4, 1.5, M3, 7, n_sides=4)
    sc.add_faceted_gem((0.0, 10.6, 2.5), (2.8, 3.1, 1.8), M3, 8, n_sides=6)


def _sculpt_trench_anchor_seal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Relic #7: Monumental Admiralty Ship Anchor in brass-silver with wide flukes & trench crystal."""
    # Top admiralty anchor shackle ring
    sc.add_ring_torus((0.0, 23.0, 0.0), 3.0, 1.05, M1, 1, n_seg=18, n_sides=8)
    # Thick vertical hexagonal anchor shank
    sc.add_beveled_box((0.0, 12.6, 0.0), (3.8, 16.8, 3.4), 0.7, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Heavy horizontal silver-brass anchor cross-stock beam with capped ends
    sc.sculpt_capsule((-7.8, 18.4, 0.0), (7.8, 18.4, 0.0), 1.85, 1.85, M2, 3, flat_caps=True)
    for sx in (-8.0, 8.0):
        sc.sculpt_ellipsoid((sx, 18.4, 0.0), (2.2, 2.2, 2.2), M1, 4)
    # Wide heroic curving double anchor arms & sharp barbed triangular flukes!
    arms = [(-9.4, 11.4, 0.0), (-6.8, 5.8, 0.0), (0.0, 3.8, 0.0), (6.8, 5.8, 0.0), (9.4, 11.4, 0.0)]
    sc.add_spline_tube(arms, [1.8, 2.4, 2.8, 2.4, 1.8], [1.5, 2.0, 2.4, 2.0, 1.5], M1, 5, n_rings=20, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 8.4, 9.6, 0.0), (sx * 0.42, 0.90, 0.0), 5.6, 2.6, M2, 6, n_sides=4)
    # Coral-rimmed glowing cyan Trench Seal medallion bolted to the anchor heart!
    sc.add_ring_torus((0.0, 11.4, 2.0), 3.6, 0.95, M4, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 2.8), (2.8, 3.2, 1.8), M3, 8, n_sides=8)


def _sculpt_maelstrom_pearl_relic(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Boss S19 Relic #8: Giant iridescent abyssal pearl orbited by twin spiral coral & cyan vortex waves."""
    # Sculpted brass whirlpool vortex pedestal ring
    sc.add_ring_torus((0.0, 4.4, 0.0), 6.8, 1.55, M2, 1, rot_mat=rot_x(90.0), n_seg=20, n_sides=8)
    # Giant luminous pearl-silver abyssal pearl centerpiece!
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (6.8, 6.8, 6.8), M1, 2)
    sc.add_faceted_gem((0.0, 13.8, 5.6), (3.4, 3.4, 2.0), M3, 3, n_sides=8)
    # Twin dramatic opposing helical vortex currents (coral-magenta & glowing cyan) spiraling upward!
    for phase, mid, pid in ((0.0, M4, 4), (math.pi, M3, 5)):
        v_pts = []
        r_a, r_b = [], []
        for k in range(22):
            t = k / 21.0
            ang = phase + t * math.tau * 1.15
            rad = 9.2 - abs(t - 0.5) * 3.0
            v_pts.append((math.cos(ang) * rad, 5.0 + t * 17.6, math.sin(ang) * rad))
            th = 1.65 - abs(t - 0.5) * 0.9
            r_a.append(th)
            r_b.append(th * 0.8)
        sc.add_spline_tube(v_pts, r_a, r_b, mid, pid, n_rings=24, n_sides=8)
    # Small brass orbital crown finial gleaming above the pearl
    sc.add_ring_torus((0.0, 22.4, 0.0), 4.0, 0.95, M2, 6, rot_mat=rot_x(82.0), n_seg=16, n_sides=6)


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
# 64 UNIQUE BATCH 06 PART C ITEMS
# ==============================================================================

ITEMS: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # A. 28 DEEP-SEA MATERIALS, COMPONENTS & BLUEPRINTS (kind: "material")
    #    #01..#08 = REQUIRED SHARED BATCH 06 MATERIALS (strictly from base gamedata!)
    # --------------------------------------------------------------------------
    {
        "id": "mat_abyssal_ingot",
        "name": "Thỏi Hợp Kim Vực Thẳm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Thỏi hợp kim xanh biển pha đồng thau rèn chịu áp suất đáy đại dương — Vật liệu cốt lõi chế tạo vũ khí tàu lặn, giáp áp suất và khoang ngầm.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "silver"},
            params={"form": "ingot"}, emissive={3: EMI_ABYSSAL_CYAN}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_pressure_hull_plate",
        "name": "Tấm Giáp Vỏ Chịu Áp",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.32, 0.92, 0.98],
        "desc": "Tấm giáp vỏ chuông lặn xanh ngọc tán đinh đồng thau chịu được nghiền nát ngàn thước sâu, dùng ghép khung sườn, van khoang chìm và cửa sổ tròn.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "soul_teal", 2: "brass", 3: "cyan_core", 4: "bronze"},
            params={"comp": "plate", "relief": RELIEF_FLUTED_ARMOR}, emissive={3: EMI_ABYSSAL_CYAN}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_sonar_crystal",
        "name": "Tinh Thể Định Vị Sóng Âm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.90, 1.0],
        "desc": "Cụm tinh thể cộng hưởng xanh lam pha ánh san hô tím khuếch đại xung sóng âm xuyên qua bóng tối đáy vực dùng chế đầu dò và bình mana.",
        "sculpt": _arch_sculpt(
            "ingot_ore", {1: "bard_magenta", 2: "silver", 3: "cyan_core", 4: "chrono_teal"},
            params={"form": "crystal"}, emissive={3: EMI_SONAR_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_hydro_turbine",
        "name": "Tua-Bin Chân Vịt Thủy Lực",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Cụm tua-bin năm cánh chân vịt đồng thau bọc ống dẫn dòng xanh ngọc tạo lực đẩy mạnh mẽ cho cuộn cáp neo, lò rèn thủy nhiệt và ống tiêm ép xung.",
        "sculpt": _fn_sculpt(
            _sculpt_hydro_turbine, {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "bronze"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_coral_capacitor",
        "name": "Tụ Điện San Hô Phát Quang",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.86],
        "desc": "Buồng tích điện sinh học chứa lõi san hô hồng phát quang đặt trong khung đồng thau cấp năng lượng cho lưới lọc, đèn san hô và khối chia áp.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "hamster_coral", 2: "brass", 3: "magenta_core", 4: "chrono_teal"},
            params={"comp": "reactor"}, emissive={3: EMI_CORAL_MAGENTA}, yaw=-22.0, pitch=15.0,
        ),
    },
    {
        "id": "mat_deepsea_lens",
        "name": "Thấu Kính Đèn Pha Vực Thẳm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.46, 0.96, 1.0],
        "desc": "Cụm lăng kính Fresnel phân tầng lắp trong ống đèn pha nghiêng đa diện dùng hội tụ chùm sáng xuyên vực cho đầu dò sóng âm, cửa sổ tàu lặn và đèn pha.",
        "sculpt": _fn_sculpt(
            _sculpt_deepsea_lens, {1: "brass", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_FLOODLIGHT_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_nautilus_servo",
        "name": "Bộ Truyền Động Ốc Anh Vũ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 0.96],
        "desc": "Cơ cấu truyền động thủy lực đồng xanh mô phỏng khớp vỏ ốc anh vũ vận hành mượt mà trong áp suất lớn cho xi-lanh, bánh răng và ống tiêm sóng âm.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "verdigris", 2: "brass", 3: "cyan_core", 4: "bronze"},
            params={"comp": "servo"}, emissive={3: EMI_ABYSSAL_CYAN}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_bathysphere_circuit",
        "name": "Vi Mạch Tàu Lặn Cấp VI",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.96, 0.44, 0.88],
        "desc": "Bo mạch kín nước Cấp VI nền hợp kim xanh biển khắc mạch phát quang hồng san hô điều phối con quay hải trình, bảng sóng âm và máy chế tạo.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "chrono_teal", 2: "brass", 3: "magenta_core", 4: "chrono_navy"},
            params={"comp": "circuit"}, emissive={3: EMI_CORAL_MAGENTA}, yaw=-24.0, pitch=16.0,
        ),
    },

    #    #09..#12 = 4 RAW BOSS-DROP MATERIALS (S19 Charybdis — optional non-blocking recipes!)
    {
        "id": "mat_kraken_ink_sac",
        "name": "Túi Mực Thẳm Sâu Charybdis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.44, 0.86, 1.0],
        "desc": "Túi mực tím thẫm lấm tấm đốm phát quang lam đai đồng rớt từ Bạch Tuộc Vực Thẳm Charybdis (S19) — Chế bình thợ săn vực đen và vách ngăn tàu lặn.",
        "sculpt": _fn_sculpt(
            _sculpt_kraken_ink_sac, {1: "void_purple", 2: "brass", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_abyssal_pearl_ore",
        "name": "Quặng Ngọc Trai Vực Đen",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 0.98, 1.0],
        "desc": "Khối quặng vỏ trai ánh bạc ngọc trai rực sáng lõi lam ngọc rớt từ Bạch Tuộc Vực Thẳm Charybdis (S19) — Luyện lò áp suất và tinh dầu tụ quang.",
        "sculpt": _fn_sculpt(
            _sculpt_abyssal_pearl_ore, {1: "silver", 2: "paladin_ivory", 3: "cyan_core", 4: "soul_teal"},
            emissive={3: EMI_PEARL_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_charybdis_tentacle_plate",
        "name": "Phiến Giáp Xúc Tu Charybdis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.42, 0.84],
        "desc": "Phiến vỏ giáp xanh thẫm nổi giác hút san hô phát sáng rớt từ Bạch Tuộc Vực Thẳm Charybdis (S19) — Gia cố vách ngăn tàu lặn và bình cuồng nộ.",
        "sculpt": _fn_sculpt(
            _sculpt_charybdis_tentacle_plate, {1: "chrono_navy", 2: "brass", 3: "magenta_core", 4: "soul_teal"},
            emissive={3: EMI_CORAL_MAGENTA}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_bioluminescent_kelp_core",
        "name": "Lõi Tảo Bẹ Phát Quang Vực Đen",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.42, 1.0, 0.64],
        "desc": "Lõi tảo bẹ xoắn ngọc bích kết bóng khí phát sáng rớt từ Bạch Tuộc Vực Thẳm Charybdis (S19) — Chế đèn lồng tảo bẹ và chén tinh hoa bùng nổ.",
        "sculpt": _fn_sculpt(
            _sculpt_bioluminescent_kelp_core, {1: "jade", 2: "brass", 3: "lime_core", 4: "verdigris"},
            emissive={3: EMI_KELP_BIOLUM}, yaw=20.0, pitch=14.0,
        ),
    },

    #    #13..#28 = 16 ADDITIONAL CRAFTABLE DEEP-SEA MATERIALS (0 dead-ends, incl. 3 blueprints!)
    {
        "id": "mat_ballast_valve",
        "name": "Van Cân Bằng Khoang Chìm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Van đồng thau gắn vô-lăng san hô bốn chấu điều tiết dòng nước cân bằng khoang chìm cho bộ điều áp, khối chia áp, lò thủy nhiệt và hải đồ.",
        "sculpt": _fn_sculpt(
            _sculpt_ballast_valve, {1: "brass", 2: "bronze", 3: "cyan_core", 4: "hamster_coral"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_hydro_piston",
        "name": "Xi-Lanh Thủy Lực Chịu Áp",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Xi-lanh thủy lực xanh biển bọc bạc-đồng tạo lực nén ổn định cho bộ điều áp khí thở, ống tiêm tái tạo áp suất và ống tiêm ép xung thủy lực.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "silver"},
            params={"comp": "piston"}, emissive={3: EMI_ABYSSAL_CYAN}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_sonar_transducer",
        "name": "Đầu Dò Phát Sóng Siêu Âm",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.90, 1.0],
        "desc": "Chảo thu phát đồng thau gắn lõi tinh thể sóng âm dùng dò địa hình đáy biển và chế tạo con quay hải trình, trụ sóng âm, bảng sóng âm cùng ốc biển.",
        "sculpt": _fn_sculpt(
            _sculpt_sonar_transducer, {1: "brass", 2: "chrono_teal", 3: "cyan_core", 4: "bard_magenta"},
            emissive={3: EMI_SONAR_CYAN}, yaw=-20.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_abyssal_porthole",
        "name": "Cửa Sổ Tròn Tàu Lặn",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.84, 0.34],
        "desc": "Cánh cửa sổ tròn đồng thau có bản lề mở hé gắn trên tấm vỏ thép tán đinh chịu áp lực cực đại dùng lắp bình chiết muối, khung sườn, đèn pha và vách ngăn.",
        "sculpt": _fn_sculpt(
            _sculpt_abyssal_porthole, {1: "bronze", 2: "brass", 3: "gold_core", 4: "glass_ice"},
            emissive={3: EMI_WARM_FLOOD}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_coral_filter_mesh",
        "name": "Lưới Lọc San Hô Khử Muối",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.86],
        "desc": "Khung lọc bát giác đồng xanh đan màng khoáng san hô hồng giúp khử mặn nước biển phục vụ bình chiết muối, đèn san hô, bình nén mana và hải lưu.",
        "sculpt": _fn_sculpt(
            _sculpt_coral_filter_mesh, {1: "verdigris", 2: "brass", 3: "magenta_core", 4: "hamster_coral"},
            emissive={3: EMI_CORAL_MAGENTA}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_pressure_regulator",
        "name": "Bộ Điều Áp Khí Thở Sâu",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Cụm hai đồng hồ đo áp bằng bạc-đồng nối ống thở gợn sóng cân bằng khí áp cho khối chia áp, buồng lắp ráp tàu lặn, bình nén mana và hải lưu.",
        "sculpt": _fn_sculpt(
            _sculpt_pressure_regulator, {1: "brass", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_nautilus_cogwheel",
        "name": "Bánh Răng Xoắn Ốc Anh Vũ",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.86],
        "desc": "Bánh răng chín chấu đồng thau bọc bạc ngọc ăn khớp tuyệt đối cho lò xo trục chân vịt, con quay hải trình, bàn thiết kế tàu lặn và ống tiêm ép xung.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "brass", 2: "silver", 3: "magenta_core", 4: "chrono_teal"},
            params={"comp": "gear", "teeth": 9}, emissive={3: EMI_CORAL_MAGENTA}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_trench_cable_reel",
        "name": "Cuộn Cáp Thép Neo Vực Đen",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Trục tời thẳng đứng quấn cáp thép pha sợi quang phát sáng chịu kéo hàng tấn dùng neo đèn lồng tảo bẹ, hải đồ và Chuông Lặn Triệu Hồi Charybdis.",
        "sculpt": _fn_sculpt(
            _sculpt_trench_cable_reel, {1: "iron", 2: "brass", 3: "cyan_core", 4: "chrono_teal"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=20.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_bathysphere_manifold",
        "name": "Khối Chia Áp Buồng Lặn",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.96, 1.0],
        "desc": "Khối chia áp ba ngõ đồng đỏ gắn vòm kính quang học phân phối áp suất cho buồng lắp ráp, ống tiêm tái tạo, bình thợ săn và Chuông Lặn Charybdis.",
        "sculpt": _fn_sculpt(
            _sculpt_bathysphere_manifold, {1: "copper", 2: "brass", 3: "cyan_core", 4: "chrono_teal"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_hydro_mainspring",
        "name": "Lò Xo Trục Chân Vịt Thẳm Sâu",
        "kind": "material",
        "held_style": "carry",
        "glow": [1.0, 0.84, 0.32],
        "desc": "Cuộn lò xo xoắn hợp kim xanh biển viền vàng chống ăn mòn nước mặn dùng lắp ống đồ án xưởng tàu lặn, ống tiêm sóng âm và bình khiên băng.",
        "sculpt": _arch_sculpt(
            "gear_component", {1: "chrono_teal", 2: "gold", 3: "gold_core", 4: "bronze"},
            params={"comp": "spring"}, emissive={3: EMI_WARM_FLOOD}, yaw=24.0, pitch=15.0,
        ),
    },
    {
        "id": "mat_seawater_alembic",
        "name": "Bình Chiết Muối Đáy Biển",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Nồi chưng cất đồng đỏ kèm ống xoắn làm lạnh lọc tinh chất khoáng đáy biển làm nền pha chế bình sinh lực san hô, bình mana sóng âm và chén ngọc trai.",
        "sculpt": _fn_sculpt(
            _sculpt_seawater_alembic, {1: "copper", 2: "glass_ice", 3: "cyan_core", 4: "brass"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },
    {
        "id": "mat_abyssal_gyroscope",
        "name": "Con Quay Hồi Chuyển Hải Trình",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.86],
        "desc": "Bánh đà đồng thau gắn trục ngang trên giá chữ U thép đúc giữ cân bằng ổn định trong dòng xoáy vực sâu dùng lắp máy chế tạo Cấp VI, huyết thanh san hô và Ốc Biển Xoáy Nước Charybdis.",
        "sculpt": _fn_sculpt(
            _sculpt_abyssal_gyroscope, {1: "brass", 2: "silver", 3: "magenta_core", 4: "chrono_navy"},
            emissive={3: EMI_CORAL_MAGENTA}, yaw=-28.0, pitch=16.0,
        ),
    },
    {
        "id": "mat_bulkhead_rib_frame",
        "name": "Khung Sườn Vòm Khoang Ngầm",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Khung cửa vòm tàu lặn thép hải quân gắn vô-lăng khóa kín nước dùng dựng trụ sóng âm, vách ngăn tàu lặn, bình hộ thuẫn và bình khiên băng.",
        "sculpt": _fn_sculpt(
            _sculpt_bulkhead_rib_frame, {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "verdigris"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_blueprint_charybdis_bell",
        "name": "Hải Đồ Chuông Lặn Charybdis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Hải đồ giấy da trải rộng trên cặp trục đồng thau khắc hoa gió phát sáng chỉ dẫn tọa độ chế tác Chuông Lặn Triệu Hồi Charybdis.",
        "sculpt": _fn_sculpt(
            _sculpt_nautical_chart_map, {1: "parchment", 2: "brass", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "mat_blueprint_bathysphere_dock",
        "name": "Ống Đồ Án Xưởng Tàu Lặn",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.86],
        "desc": "Ống kín nước màu xanh biển bịt nắp đồng thau niêm phong dấu san hô chứa bản vẽ bàn thiết kế, buồng lắp ráp, lò thủy nhiệt và lò nung ngọc trai.",
        "sculpt": _fn_sculpt(
            _sculpt_diving_scroll_tube, {1: "chrono_teal", 2: "brass", 3: "magenta_core", 4: "bronze"},
            emissive={3: EMI_CORAL_MAGENTA}, yaw=20.0, pitch=16.0, tilt=-32.0,
        ),
    },
    {
        "id": "mat_blueprint_maelstrom_conch",
        "name": "Bảng Sóng Âm Xoáy Nước",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.92, 1.0],
        "desc": "Bảng điện tử kín nước chiếu toàn ảnh vòng sóng siêu âm hướng dẫn chế tạo Ốc Biển Xoáy Nước Charybdis và Máy Chế Tạo Tàu Lặn Cấp VI.",
        "sculpt": _fn_sculpt(
            _sculpt_sonar_holo_slate, {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "bard_magenta"},
            emissive={3: EMI_SONAR_CYAN}, yaw=-18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # B. 16 CONSUMABLES, PRESSURE STIMPACKS & ABYSSAL ELIXIRS (kind: "consumable")
    #    #29..#34 = 6 Heal / Mana / Dual Sea-Tonics (heal 180..240, mana 165..215)
    #    #35..#44 = 10 Combat Stimpacks & Elixirs (100% player_2d3d.gd parity, 240..300s)
    # --------------------------------------------------------------------------
    {
        "id": "cons_coral_heal_tonic",
        "name": "Bình Sinh Lực San Hô Đỏ",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 185,
        "glow": [1.0, 0.30, 0.42],
        "desc": "Hồi ngay 185 HP — Bình thủy tinh hình tim chứa tinh chất san hô đỏ chưng cất giúp khôi phục sinh lực tức thời giữa đáy biển.",
        "sculpt": _arch_sculpt(
            "potion", {1: "brass", 2: "oak_wood", 3: "potion_crimson", 4: "glass_ice"},
            params={"shape": "heart"}, emissive={3: EMI_CRIMSON}, yaw=-20.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_hydro_regen_syringe",
        "name": "Ống Tiêm Tái Tạo Áp Suất",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 235,
        "glow": [1.0, 0.34, 0.38],
        "desc": "Hồi ngay 235 HP — Ống tiêm tàu lặn gắn đồng hồ áp suất bơm thẳng huyết thanh san hô tái tạo tế bào cấp tốc dưới áp lực cực đại.",
        "sculpt": _fn_sculpt(
            _sculpt_diving_pressure_syringe, {1: "chrono_teal", 2: "brass", 3: "crimson_core", 4: "silver"},
            emissive={3: EMI_CRIMSON}, yaw=-16.0, pitch=12.0, tilt=-36.0,
        ),
    },
    {
        "id": "cons_abyssal_mana_flask",
        "name": "Bình Mana Sóng Âm Lam",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 170,
        "glow": [0.34, 0.72, 1.0],
        "desc": "Hồi ngay 170 MP — Bình vỏ ốc anh vũ ánh ngọc chứa dịch sóng âm lam thanh khiết phục hồi nguồn ma năng lập tức.",
        "sculpt": _fn_sculpt(
            _sculpt_nautilus_shell_flask, {1: "paladin_ivory", 2: "brass", 3: "potion_sapphire", 4: "chrono_teal"},
            emissive={3: EMI_SAPPHIRE}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_pressure_mana_canister",
        "name": "Bình Nén Mana Khoang Ngầm",
        "kind": "consumable",
        "held_style": "carry",
        "mana": 215,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Hồi ngay 215 MP — Bình dưỡng khí nén đầy tinh chất ma năng vực sâu gắn van đồng giúp thi triển kỹ năng liên hoàn không ngừng nghỉ.",
        "sculpt": _fn_sculpt(
            _sculpt_scuba_oxygen_canister, {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "silver"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_dual_bathysphere_vials",
        "name": "Ống Kép Song Dược Vực Thẳm",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 190,
        "mana": 175,
        "glow": [0.66, 0.64, 1.0],
        "desc": "Hồi ngay 190 HP & 175 MP — Cặp ống áp suất song song khóa khung đồng thau hòa quyện huyết thanh đỏ và tinh dịch sóng âm lam.",
        "sculpt": _fn_sculpt(
            _sculpt_twin_porthole_ampoules, {1: "brass", 2: "potion_crimson", 3: "cyan_core", 4: "chrono_navy"},
            emissive={2: EMI_CRIMSON, 3: EMI_ABYSSAL_CYAN}, spec_mats={1}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "cons_dual_pearl_chalice",
        "name": "Chén Ngọc Trai Vực Đen Song Năng",
        "kind": "consumable",
        "held_style": "carry",
        "heal": 240,
        "mana": 215,
        "glow": [0.76, 0.64, 0.96],
        "desc": "Hồi ngay 240 HP & 215 MP — Chén vỏ trai hoàng kim hai quai rộng đầy ắp song mật đỏ-lam ngọc trai phục hồi đỉnh cao cả sinh lực lẫn ma năng.",
        "sculpt": _fn_sculpt(
            _sculpt_clam_pearl_goblet, {1: "gold", 2: "paladin_ivory", 3: "cyan_core", 4: "crimson_core", 5: "hamster_coral"},
            emissive={3: EMI_PEARL_CYAN, 4: EMI_CRIMSON}, spec_mats={1, 2}, yaw=18.0, pitch=18.0,
        ),
    },
    {
        "id": "cons_stim_hydro_overdrive",
        "name": "Ống Tiêm Ép Xung Thủy Lực",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "engineer_overdrive",
        "buff_duration": 270.0,
        "mana": 65,
        "glow": [1.0, 0.84, 0.30],
        "desc": "Hồi 65 MP và kích hoạt Ép Xung Kỹ Sư (+22% Sát thương, +18% Tốc đánh và +1 Ô Tháp Pháo trong 270 giây) đẩy tua-bin thủy lực vượt ngưỡng công suất!",
        "sculpt": _fn_sculpt(
            _sculpt_turbine_overdrive_syringe, {1: "brass", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            emissive={3: EMI_WARM_FLOOD}, yaw=18.0, pitch=12.0, tilt=34.0,
        ),
    },
    {
        "id": "cons_elixir_pressure_ward",
        "name": "Bình Hộ Thuẫn Áp Suất Vực Sâu",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "titan_ward",
        "buff_duration": 290.0,
        "glow": [0.34, 0.94, 1.0],
        "desc": "Kích hoạt Hộ Thuẫn Khổng Lồ (+14 Giáp và giảm 12% sát thương nhận trong 290 giây) từ bình dược tề bọc giáp đai đồng kiên cố!",
        "sculpt": _fn_sculpt(
            _sculpt_diving_bell_flask, {1: "verdigris", 2: "silver", 3: "cyan_core", 4: "brass", 5: "oak_wood"},
            emissive={3: EMI_ABYSSAL_CYAN}, spec_mats={1, 2, 4}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_pearl_focus",
        "name": "Tinh Dầu Tụ Quang Ngọc Trai",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "starlight_focus",
        "buff_duration": 300.0,
        "glow": [0.80, 0.56, 1.0],
        "desc": "Kích hoạt Tập Trung Ánh Sao (+16% Chí mạng, +14 MP/s và giảm 16% tiêu hao MP trong 300 giây) — Tinh luyện từ Quặng Ngọc Trai Vực Đen Charybdis S19!",
        "sculpt": _fn_sculpt(
            _sculpt_sea_urchin_flacon, {1: "silver", 2: "gold", 3: "void_core", 4: "chrono_teal"},
            emissive={3: EMI_ABYSS_VIOLET}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_stim_sonar_haste",
        "name": "Ống Tiêm Siêu Tốc Sóng Âm",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "hyper_haste",
        "buff_duration": 260.0,
        "glow": [0.42, 1.0, 0.64],
        "desc": "Kích hoạt Siêu Tốc Cơ Khí (+22% Tốc chạy và +20% Tốc đánh trong 260 giây) truyền xung sóng âm siêu tần kích hoạt phản xạ thần tốc dưới đáy sâu!",
        "sculpt": _fn_sculpt(
            _sculpt_sonar_fork_syringe, {1: "silver", 2: "chrono_teal", 3: "lime_core", 4: "brass"},
            emissive={3: EMI_KELP_BIOLUM}, yaw=-22.0, pitch=14.0, tilt=-40.0,
        ),
    },
    {
        "id": "cons_elixir_kelp_surge",
        "name": "Chén Tinh Hoa Tảo Bẹ Vực Đen",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "solar_surge",
        "buff_duration": 300.0,
        "heal": 90,
        "glow": [1.0, 0.82, 0.30],
        "desc": "Hồi 90 HP và kích hoạt Bùng Nổ Thái Dương (+28% Sát thương, +5 Hút máu và +6 HP/s trong 300 giây) — Chưng cất từ Lõi Tảo Bẹ Phát Quang Charybdis S19!",
        "sculpt": _fn_sculpt(
            _sculpt_kelp_lantern_flask, {1: "jade", 2: "gold", 3: "gold_core", 4: "verdigris"},
            emissive={3: EMI_WARM_FLOOD}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_tide_aether_flow",
        "name": "Bình Bầu Hải Lưu Dòng Chảy",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "aether_flow",
        "buff_duration": 280.0,
        "mana": 80,
        "glow": [0.34, 0.96, 1.0],
        "desc": "Hồi 80 MP và kích hoạt Dòng Chảy Aether (+8 MP/s và giảm 20% tiêu hao MP trong 280 giây) hòa nhịp ma lực vào dòng hải lưu sâu thẳm!",
        "sculpt": _arch_sculpt(
            "potion", {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "glass_ice"},
            params={"shape": "gourd"}, emissive={3: EMI_ABYSSAL_CYAN}, yaw=-24.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_coral_instinct",
        "name": "Huyết Thanh Bản Năng San Hô",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_instinct",
        "buff_duration": 265.0,
        "glow": [0.98, 0.44, 0.86],
        "desc": "Kích hoạt Bản Năng Hư Không (+20% Chí mạng và +15% Tốc chạy trong 265 giây) đánh thức giác quan săn mồi sắc bén giữa rạn san hô vực tối!",
        "sculpt": _arch_sculpt(
            "potion", {1: "brass", 2: "hamster_coral", 3: "magenta_core", 4: "glass_ice"},
            params={"shape": "erlenmeyer"}, emissive={3: EMI_CORAL_MAGENTA}, yaw=22.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_kraken_hunter",
        "name": "Bình Kim Cương Thợ Săn Vực Đen",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "void_hunter",
        "buff_duration": 295.0,
        "glow": [0.76, 0.44, 1.0],
        "desc": "Kích hoạt Thợ Săn Hư Không (+30% Sát thương và +18% Chí mạng trong 295 giây) — Tinh chế từ Túi Mực Thẳm Sâu Charybdis S19!",
        "sculpt": _arch_sculpt(
            "potion", {1: "silver", 2: "brass", 3: "void_core", 4: "glass_ice"},
            params={"shape": "diamond"}, emissive={3: EMI_ABYSS_VIOLET}, yaw=-24.0, pitch=16.0,
        ),
    },
    {
        "id": "cons_elixir_trench_cryo_shield",
        "name": "Bình Khiên Băng Hào Đáy Biển",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "cryo_shield",
        "buff_duration": 270.0,
        "glow": [0.46, 0.96, 1.0],
        "desc": "Kích hoạt Khiên Băng Giá (+12 Giáp và +50% Phản sát thương trong 270 giây) kết tinh lớp vỏ băng áp suất cực hàn phản đòn sắc lạnh!",
        "sculpt": _fn_sculpt(
            _sculpt_barnacle_armor_canteen, {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "glass_ice"},
            emissive={3: EMI_PEARL_CYAN}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "cons_elixir_tentacle_fury",
        "name": "Bình Cuồng Nộ Xúc Tu Charybdis",
        "kind": "consumable",
        "held_style": "carry",
        "buff_id": "fury",
        "buff_duration": 245.0,
        "glow": [1.0, 0.34, 0.54],
        "desc": "Kích hoạt Cuồng Nộ (+25% Sát thương và +12% Chí mạng trong 245 giây) — Chiết xuất từ Phiến Giáp Xúc Tu Charybdis S19!",
        "sculpt": _fn_sculpt(
            _sculpt_tentacle_wrapped_jug, {1: "chrono_navy", 2: "brass", 3: "crimson_core", 4: "bard_magenta"},
            emissive={3: EMI_CORAL_CRIMSON}, yaw=18.0, pitch=14.0,
        ),
    },

    # --------------------------------------------------------------------------
    # C. 10 PLACEABLE DEEP-SEA STRUCTURES (kind: "structure")
    #    Uses all 4 struct_ids + all 4 station_styles + 6 bespoke glowing sculpts!
    # --------------------------------------------------------------------------
    {
        "id": "struct_bathysphere_floodlight",
        "name": "Đèn Pha Tàu Lặn Ánh Vàng 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [1.0, 0.84, 0.30],
        "desc": "Chuột phải đặt đèn pha ba chân đồng thau-xanh biển chiếu chùm sáng vàng ấm xua tan bóng tối vực sâu và bến tàu ngầm.",
        "sculpt": _fn_sculpt(
            _sculpt_bathysphere_floodlight, {1: "brass", 2: "chrono_teal", 3: "gold_core", 4: "bronze"},
            emissive={3: EMI_WARM_FLOOD}, yaw=-20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_coral_beacon_lantern",
        "name": "Trụ Đèn San Hô Hồng Phát Quang 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "heavy",
        "glow": [1.0, 0.42, 0.84],
        "desc": "Chuột phải đặt trụ đèn nhánh san hô hồng ôm tinh cầu phát quang rực rỡ dẫn đường cho tàu lặn qua các rạn đá vực đen.",
        "sculpt": _fn_sculpt(
            _sculpt_coral_beacon_lantern, {1: "hamster_coral", 2: "brass", 3: "magenta_core", 4: "verdigris"},
            emissive={3: EMI_CORAL_MAGENTA}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_kelp_abyssal_lamp",
        "name": "Đèn Lồng Tảo Bẹ Xanh Ngọc 3D",
        "kind": "structure",
        "struct_id": "torch_brazier",
        "held_style": "carry",
        "glow": [0.42, 1.0, 0.64],
        "desc": "Chuột phải đặt đèn lồng đồng cổ quấn dải tảo bẹ chế tác từ Lõi Tảo Bẹ Charybdis S19 tỏa ánh sáng xanh ngọc dịu mát.",
        "sculpt": _fn_sculpt(
            _sculpt_kelp_abyssal_lamp, {1: "bronze", 2: "jade", 3: "lime_core", 4: "verdigris"},
            emissive={3: EMI_KELP_BIOLUM}, yaw=20.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_submarine_drafting_bench",
        "name": "Bàn Thiết Kế Tàu Lặn Đồng Thau 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải đặt bàn vẽ kỹ thuật xanh biển chân đồng gắn đèn bàn lam — Hoạt động như Bàn Chế Tạo lắp ráp khí tài tàu lặn.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "bronze"},
            params={"station_style": "bench"}, emissive={3: EMI_ABYSSAL_CYAN}, yaw=-20.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_diving_bell_workshop",
        "name": "Buồng Lắp Ráp Tàu Lặn Lam Ngọc 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.32, 0.96, 1.0],
        "desc": "Chuột phải đặt bàn lắp ráp hai khoang có cần cẩu, ê-tô và bình áp suất đôi — Hoạt động như Bàn Chế Tạo chuyên rèn giáp và bộ điều áp.",
        "sculpt": _fn_sculpt(
            _sculpt_diving_bell_workshop, {1: "soul_teal", 2: "brass", 3: "cyan_core", 4: "bronze"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-18.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_bathysphere_fabricator",
        "name": "Máy Chế Tạo Tàu Lặn Cấp VI 3D",
        "kind": "structure",
        "struct_id": "workbench",
        "held_style": "heavy",
        "glow": [0.98, 0.44, 0.88],
        "desc": "Chuột phải đặt máy gia công khảm Vi Mạch Tàu Lặn Cấp VI tỏa lõi hồng san hô — Bàn Chế Tạo tự động tối tân của xưởng vực sâu.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "chrono_navy", 2: "brass", 3: "magenta_core", 4: "chrono_teal"},
            params={"station_style": "fabricator"}, emissive={3: EMI_CORAL_MAGENTA}, yaw=22.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_hydrothermal_forge",
        "name": "Lò Rèn Thủy Nhiệt Đáy Biển 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [1.0, 0.62, 0.24],
        "desc": "Chuột phải đặt lò cầu áp suất đồng đỏ hai ống xả hơi rực lửa cam — Hoạt động như Lò Nung khai thác nguồn thủy nhiệt đáy biển.",
        "sculpt": _fn_sculpt(
            _sculpt_hydrothermal_forge, {1: "bronze", 2: "brass", 3: "flame_core", 4: "chrono_navy"},
            emissive={3: EMI_HYDRO_FLAME}, yaw=-18.0, pitch=12.0,
        ),
    },
    {
        "id": "struct_pearl_pressure_smelter",
        "name": "Lò Nung Áp Suất Ngọc Trai Lam 3D",
        "kind": "structure",
        "struct_id": "furnace",
        "held_style": "heavy",
        "glow": [0.42, 0.96, 1.0],
        "desc": "Chuột phải đặt lò vòm xanh biển đúc từ Quặng Ngọc Trai Vực Đen S19 rực ngọn lửa lam — Hoạt động như Lò Nung tinh luyện hợp kim.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "soul_teal", 2: "brass", 3: "cyan_core", 4: "silver"},
            params={"station_style": "smelter"}, emissive={3: EMI_PEARL_CYAN}, yaw=20.0, pitch=14.0,
        ),
    },
    {
        "id": "struct_abyssal_sonar_pillar",
        "name": "Trụ Khoang Sóng Âm Xanh Lam 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [0.34, 0.94, 1.0],
        "desc": "Chuột phải dựng cột khoang tàu lặn xanh biển viền đồng thau phát mạch sóng âm xanh lam bảo vệ căn cứ đáy đại dương.",
        "sculpt": _arch_sculpt(
            "station_block", {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "chrono_navy"},
            params={"station_style": "pillar"}, emissive={3: EMI_SONAR_CYAN}, yaw=-22.0, pitch=16.0,
        ),
    },
    {
        "id": "struct_porthole_bulkhead_wall",
        "name": "Vách Ngăn Cửa Sổ Tàu Lặn 3D",
        "kind": "structure",
        "struct_id": "wall_pillar",
        "held_style": "heavy",
        "glow": [1.0, 0.82, 0.32],
        "desc": "Chuột phải dựng vách thép tàu ngầm gia cố từ giáp Charybdis S19 gắn vô-lăng khóa kín nước và ô cửa sổ tròn ánh vàng ấm áp.",
        "sculpt": _fn_sculpt(
            _sculpt_porthole_bulkhead_wall, {1: "chrono_navy", 2: "brass", 3: "gold_core", 4: "verdigris"},
            emissive={3: EMI_WARM_FLOOD}, yaw=16.0, pitch=12.0,
        ),
    },

    # --------------------------------------------------------------------------
    # D. 10 BOSS SUMMONS & S19 CHARYBDIS BOSS RELICS
    #    #55..#56 = 2 Boss Summon Idols (strictly craftable from gamedata leaves!)
    #    #57..#64 = 8 Bespoke S19 Charybdis Drop Relics (cyan + coral + brass + pearl)
    # --------------------------------------------------------------------------
    {
        "id": "summon_s19_charybdis_bell",
        "name": "Chuông Lặn Triệu Hồi Charybdis",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s19_abyssal_kraken_charybdis",
        "held_style": "raised",
        "glow": [0.34, 0.96, 1.0],
        "desc": "Chuột phải rung vang hồi chuông lặn đồng cổ quấn xúc tu san hô xuống đáy vực tối để triệu hồi Boss S19: Bạch Tuộc Vực Thẳm Charybdis!",
        "sculpt": _fn_sculpt(
            _sculpt_charybdis_diving_bell_idol, {1: "brass", 2: "verdigris", 3: "cyan_core", 4: "bard_magenta"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "summon_s19_maelstrom_conch",
        "name": "Ốc Biển Xoáy Nước Charybdis",
        "kind": "summon_boss",
        "summon_boss_id": "boss_s19_abyssal_kraken_charybdis",
        "held_style": "raised",
        "glow": [0.42, 0.94, 1.0],
        "desc": "Chuột phải thổi vang tiếng tù và ốc biển xoáy nước đánh thức cơn cuồng nộ đáy sâu, triệu hồi Boss S19: Bạch Tuộc Vực Thẳm Charybdis!",
        "sculpt": _fn_sculpt(
            _sculpt_maelstrom_conch_idol, {1: "paladin_ivory", 2: "brass", 3: "cyan_core", 4: "hamster_coral"},
            emissive={3: EMI_SONAR_CYAN}, yaw=16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s19_charybdis_crown",
        "name": "Vương Miện Bạch Tuộc Charybdis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.96, 1.0],
        "desc": "Chiến lợi phẩm Boss S19 Bạch Tuộc Vực Thẳm Charybdis — Vương miện đồng cổ khảm ngọc trai uốn năm nhánh xúc tu san hô nạm bảo ngọc lam.",
        "sculpt": _fn_sculpt(
            _sculpt_charybdis_crown, {1: "brass", 2: "paladin_ivory", 3: "cyan_core", 4: "bard_magenta"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-16.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s19_abyssal_eye",
        "name": "Nhãn Cầu Vực Thẳm Charybdis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.38, 0.92, 1.0],
        "desc": "Thánh tích Boss S19 Bạch Tuộc Vực Thẳm Charybdis — Nhãn cầu khổng lồ đồng tử dọc sáng rực ánh lam vực sâu nằm trong hốc mi san hô đồng cổ.",
        "sculpt": _fn_sculpt(
            _sculpt_abyssal_eye_relic, {1: "bard_magenta", 2: "brass", 3: "cyan_core", 4: "chrono_navy"},
            emissive={3: EMI_SONAR_CYAN}, yaw=18.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s19_kraken_beak",
        "name": "Mỏ Đá Bạch Tuộc Charybdis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.86],
        "desc": "Chiến lợi phẩm Boss S19 Bạch Tuộc Vực Thẳm Charybdis — Cặp mỏ khoằm ngà trai sắc lẹm gắn đế đồng cổ tỏa mạch sáng hồng san hô kỳ bí.",
        "sculpt": _fn_sculpt(
            _sculpt_kraken_beak_relic, {1: "paladin_ivory", 2: "brass", 3: "magenta_core", 4: "chrono_navy"},
            emissive={3: EMI_CORAL_MAGENTA}, yaw=-22.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s19_nautilus_codex",
        "name": "Cổ Thư Ốc Anh Vũ Charybdis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.36, 0.96, 1.0],
        "desc": "Thánh tích Boss S19 Bạch Tuộc Vực Thẳm Charybdis — Quyển cổ thư biển sâu mở rộng trang ngọc trai phóng lên hình chiếu xoắn ốc anh vũ lam ngọc.",
        "sculpt": _fn_sculpt(
            _sculpt_nautilus_open_codex, {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "paladin_ivory"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=-14.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s19_sonar_heart",
        "name": "Trái Tim Sóng Âm Charybdis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.98, 0.44, 0.86],
        "desc": "Thánh tích Boss S19 Bạch Tuộc Vực Thẳm Charybdis — Trái tim san hô tím hồng đập vang nhịp sóng âm bên trong cặp vòng cộng hưởng đồng cổ.",
        "sculpt": _fn_sculpt(
            _sculpt_sonar_heart_relic, {1: "brass", 2: "paladin_ivory", 3: "magenta_core", 4: "chrono_teal"},
            emissive={3: EMI_CORAL_MAGENTA}, yaw=18.0, pitch=14.0,
        ),
    },
    {
        "id": "relic_s19_coral_trident_crest",
        "name": "Huy Hiệu Đinh Ba San Hô Charybdis",
        "kind": "material",
        "held_style": "raised",
        "glow": [0.54, 0.98, 1.0],
        "desc": "Chiến lợi phẩm Boss S19 Bạch Tuộc Vực Thẳm Charybdis — Huy hiệu mũi đinh ba bạc trai viền cành san hô hồng rực ba mũi tinh thể lam.",
        "sculpt": _fn_sculpt(
            _sculpt_coral_trident_crest, {1: "silver", 2: "brass", 3: "cyan_core", 4: "hamster_coral"},
            emissive={3: EMI_PEARL_CYAN}, yaw=-16.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s19_trench_anchor_seal",
        "name": "Ấn Mỏ Neo Hào Sâu Charybdis",
        "kind": "material",
        "held_style": "heavy",
        "glow": [0.36, 0.94, 1.0],
        "desc": "Chiến lợi phẩm Boss S19 Bạch Tuộc Vực Thẳm Charybdis — Mỏ neo đồng thau bọc bạc chạm ấn ký hào biển sâu nạm tinh thể lam ngọc viền san hô.",
        "sculpt": _fn_sculpt(
            _sculpt_trench_anchor_seal, {1: "brass", 2: "silver", 3: "cyan_core", 4: "bard_magenta"},
            emissive={3: EMI_ABYSSAL_CYAN}, yaw=16.0, pitch=12.0,
        ),
    },
    {
        "id": "relic_s19_maelstrom_pearl",
        "name": "Minh Châu Xoáy Nước Charybdis",
        "kind": "material",
        "held_style": "carry",
        "glow": [0.56, 0.98, 1.0],
        "desc": "Thánh tích Boss S19 Bạch Tuộc Vực Thẳm Charybdis — Viên minh châu ngọc trai khổng lồ vây quanh bởi song lưu xoáy nước lam ngọc và san hô tím.",
        "sculpt": _fn_sculpt(
            _sculpt_maelstrom_pearl_relic, {1: "paladin_ivory", 2: "brass", 3: "cyan_core", 4: "bard_magenta"},
            emissive={3: EMI_PEARL_CYAN}, yaw=-20.0, pitch=14.0,
        ),
    },
]


# ==============================================================================
# 52 ACYCLIC CRAFTING RECIPES
# - All 8 shared materials & both Boss Summons resolve strictly to gamedata_compiled.json!
# - All 28 mat_* items (incl. 4 raw S19 Charybdis drops) are used in >=1 recipe (0 dead-ends)!
# ==============================================================================

RECIPES: list[dict[str, Any]] = [
    # --- Tier 1: The 8 Required Shared Batch 06 Materials (01..08) ---
    # Strictly rooted in existing gamedata_compiled.json leaves (zero Batch 06 deps, zero boss drops)!
    {
        "result": "mat_abyssal_ingot",
        "count": 2,
        "station": "station_furnace",
        "ing": {"item_bar_iron": 2, "item_bar_copper": 2, "item_crystal_aether": 2},
    },
    {
        "result": "mat_pressure_hull_plate",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_boiler_plate": 1, "item_bar_iron": 2, "item_bar_copper": 2},
    },
    {
        "result": "mat_sonar_crystal",
        "count": 2,
        "station": "station_altar",
        "ing": {"item_crystal_aether": 3, "item_gel": 3, "item_soul_ectoplasm": 1},
    },
    {
        "result": "mat_hydro_turbine",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_turbine_blade": 1, "item_bar_copper": 3, "item_gear_chrono": 1},
    },
    {
        "result": "mat_coral_capacitor",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_aether_capacitor": 1, "item_gel": 4, "item_essence_nature": 2},
    },
    {
        "result": "mat_deepsea_lens",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_lens": 1, "item_bar_copper": 2, "item_crystal_aether": 2},
    },
    {
        "result": "mat_nautilus_servo",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_servo_motor": 1, "item_bar_copper": 2, "item_gel": 3},
    },
    {
        "result": "mat_bathysphere_circuit",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_druid_circuit": 1, "item_crystal_aether": 3, "item_bar_aether": 1},
    },

    # --- Tier 2: 16 Additional Craftable Deep-Sea Materials (09..24) ---
    {
        "result": "mat_ballast_valve",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_pressure_hull_plate": 1, "mat_abyssal_ingot": 1, "mat_steam_valve": 1},
    },
    {
        "result": "mat_hydro_piston",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_nautilus_servo": 1, "mat_pressure_hull_plate": 1, "item_bar_iron": 2},
    },
    {
        "result": "mat_sonar_transducer",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sonar_crystal": 1, "mat_deepsea_lens": 1, "mat_abyssal_ingot": 1},
    },
    {
        "result": "mat_abyssal_porthole",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_deepsea_lens": 1, "mat_pressure_hull_plate": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_coral_filter_mesh",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_coral_capacitor": 1, "mat_abyssal_ingot": 1, "item_essence_nature": 2},
    },
    {
        "result": "mat_pressure_regulator",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_ballast_valve": 1, "mat_hydro_piston": 1, "item_gel": 3},
    },
    {
        "result": "mat_nautilus_cogwheel",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_abyssal_ingot": 1, "mat_nautilus_servo": 1, "item_gear_chrono": 1},
    },
    {
        "result": "mat_trench_cable_reel",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_abyssal_ingot": 2, "mat_hydro_turbine": 1, "item_bar_iron": 3},
    },
    {
        "result": "mat_bathysphere_manifold",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_ballast_valve": 1, "mat_pressure_regulator": 1, "mat_coral_capacitor": 1},
    },
    {
        "result": "mat_hydro_mainspring",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_abyssal_ingot": 1, "mat_nautilus_cogwheel": 1, "item_bar_copper": 2},
    },
    {
        "result": "mat_seawater_alembic",
        "count": 3,
        "station": "station_workbench",
        "ing": {"mat_coral_filter_mesh": 1, "mat_abyssal_porthole": 1, "item_gel": 3},
    },
    {
        "result": "mat_abyssal_gyroscope",
        "count": 1,
        "station": "station_altar",
        "ing": {"mat_bathysphere_circuit": 1, "mat_sonar_transducer": 1, "mat_nautilus_cogwheel": 1},
    },
    {
        "result": "mat_bulkhead_rib_frame",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_pressure_hull_plate": 2, "mat_abyssal_porthole": 1, "item_bar_iron": 4},
    },
    {
        "result": "mat_blueprint_charybdis_bell",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_ballast_valve": 1, "mat_sonar_crystal": 1, "mat_trench_cable_reel": 1},
    },
    {
        "result": "mat_blueprint_bathysphere_dock",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_hydro_mainspring": 1, "mat_abyssal_porthole": 1},
    },
    {
        "result": "mat_blueprint_maelstrom_conch",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_wood": 4, "mat_sonar_transducer": 1, "mat_bathysphere_circuit": 1},
    },

    # --- Tier 3: 16 Consumables, Pressure Stimpacks & Abyssal Elixirs (25..40) ---
    {
        "result": "cons_coral_heal_tonic",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_seawater_alembic": 1, "mat_coral_capacitor": 1, "item_gel": 3},
    },
    {
        "result": "cons_hydro_regen_syringe",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_coral_heal_tonic": 1, "mat_bathysphere_manifold": 1, "mat_hydro_piston": 1},
    },
    {
        "result": "cons_abyssal_mana_flask",
        "count": 2,
        "station": "station_anywhere",
        "ing": {"mat_seawater_alembic": 1, "mat_sonar_crystal": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_pressure_mana_canister",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_abyssal_mana_flask": 1, "mat_pressure_regulator": 1, "mat_coral_filter_mesh": 1},
    },
    {
        "result": "cons_dual_bathysphere_vials",
        "count": 2,
        "station": "station_workbench",
        "ing": {"cons_coral_heal_tonic": 1, "mat_abyssal_porthole": 1, "mat_sonar_crystal": 1},
    },
    {
        "result": "cons_dual_pearl_chalice",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_seawater_alembic": 2, "mat_deepsea_lens": 1, "item_bar_aether": 1},
    },
    {
        "result": "cons_stim_hydro_overdrive",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_hydro_turbine": 1, "mat_hydro_piston": 1, "mat_nautilus_cogwheel": 1},
    },
    {
        "result": "cons_elixir_pressure_ward",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_pressure_hull_plate": 2, "mat_bulkhead_rib_frame": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_pearl_focus",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_abyssal_pearl_ore": 2, "mat_deepsea_lens": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_stim_sonar_haste",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_sonar_transducer": 1, "mat_nautilus_servo": 1, "mat_hydro_mainspring": 1},
    },
    {
        "result": "cons_elixir_kelp_surge",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_bioluminescent_kelp_core": 2, "mat_coral_filter_mesh": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_tide_aether_flow",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_coral_filter_mesh": 1, "mat_pressure_regulator": 1, "item_crystal_aether": 2},
    },
    {
        "result": "cons_elixir_coral_instinct",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_abyssal_gyroscope": 1, "mat_coral_capacitor": 1, "item_lens": 1},
    },
    {
        "result": "cons_elixir_kraken_hunter",
        "count": 2,
        "station": "station_altar",
        "ing": {"mat_kraken_ink_sac": 2, "mat_bathysphere_manifold": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_trench_cryo_shield",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_bulkhead_rib_frame": 1, "mat_hydro_mainspring": 1, "item_gel": 3},
    },
    {
        "result": "cons_elixir_tentacle_fury",
        "count": 2,
        "station": "station_furnace",
        "ing": {"mat_charybdis_tentacle_plate": 2, "mat_ballast_valve": 1, "item_gel": 3},
    },

    # --- Tier 4: 10 Placeable Deep-Sea Structures (41..50) ---
    {
        "result": "struct_bathysphere_floodlight",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_deepsea_lens": 1, "mat_abyssal_porthole": 1, "item_torch": 1},
    },
    {
        "result": "struct_coral_beacon_lantern",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_coral_capacitor": 1, "mat_coral_filter_mesh": 1, "item_torch": 1},
    },
    {
        "result": "struct_kelp_abyssal_lamp",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_bioluminescent_kelp_core": 2, "mat_trench_cable_reel": 1, "item_torch": 1},
    },
    {
        "result": "struct_submarine_drafting_bench",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_nautilus_cogwheel": 1, "mat_abyssal_ingot": 2, "mat_blueprint_bathysphere_dock": 1},
    },
    {
        "result": "struct_diving_bell_workshop",
        "count": 1,
        "station": "station_workbench",
        "ing": {"item_workbench": 1, "mat_bathysphere_manifold": 1, "mat_pressure_regulator": 1, "mat_blueprint_bathysphere_dock": 1},
    },
    {
        "result": "struct_bathysphere_fabricator",
        "count": 1,
        "station": "station_workbench",
        "ing": {"mat_bathysphere_circuit": 2, "mat_abyssal_gyroscope": 1, "mat_blueprint_maelstrom_conch": 1},
    },
    {
        "result": "struct_hydrothermal_forge",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_ballast_valve": 2, "mat_hydro_turbine": 1, "mat_blueprint_bathysphere_dock": 1},
    },
    {
        "result": "struct_pearl_pressure_smelter",
        "count": 1,
        "station": "station_furnace",
        "ing": {"item_furnace": 1, "mat_abyssal_pearl_ore": 2, "mat_abyssal_ingot": 2, "mat_blueprint_bathysphere_dock": 1},
    },
    {
        "result": "struct_abyssal_sonar_pillar",
        "count": 2,
        "station": "station_workbench",
        "ing": {"item_brick": 2, "mat_bulkhead_rib_frame": 1, "mat_sonar_transducer": 1},
    },
    {
        "result": "struct_porthole_bulkhead_wall",
        "count": 2,
        "station": "station_workbench",
        "ing": {"mat_bulkhead_rib_frame": 1, "mat_charybdis_tentacle_plate": 2, "mat_kraken_ink_sac": 1, "mat_abyssal_porthole": 1},
    },

    # --- Tier 5: 2 Boss Summon Idols (51..52, strictly craftable from gamedata_compiled.json leaves!) ---
    {
        "result": "summon_s19_charybdis_bell",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_bathysphere_manifold": 1,
            "mat_trench_cable_reel": 2,
            "mat_blueprint_charybdis_bell": 1,
            "mat_abyssal_ingot": 2,
        },
    },
    {
        "result": "summon_s19_maelstrom_conch",
        "count": 1,
        "station": "station_altar",
        "ing": {
            "mat_sonar_transducer": 2,
            "mat_abyssal_gyroscope": 1,
            "mat_hydro_turbine": 1,
            "mat_blueprint_maelstrom_conch": 1,
        },
    },
]


def get_pack() -> dict[str, Any]:
    """Return Batch 06 Part C pack (64 items, 52 recipes, 0 armor sets)."""
    return {
        "items": ITEMS,
        "recipes": RECIPES,
        "armor_sets": {},
    }
