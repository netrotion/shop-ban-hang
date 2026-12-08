"""Batch 04 Part B — Kỹ Sư Dung Nham & Lò Rèn Địa Ngục:
Armors, Exoskeletons, Wings & Equipment (66 Unique Items · 66 Recipes · 12 Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 crafting recipes using only existing GameData items & Batch 04 Part C shared materials
  - `armor_sets`: 12 registered 3-piece set bonuses for `data/armor_sets_registry.json`
"""
from __future__ import annotations

import math
from typing import Any, Callable

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_HARLEQUIN,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4 = 1, 2, 3, 4


# ==============================================================================
# BESPOKE 3D PIXEL-PBR WEARABLE ACCESSORY SCULPTORS (ZERO MATERIAL/POTION CLONES)
# ==============================================================================

def _sculpt_magma_forge_seal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Octagonal volcanic furnace-seal war clasp with horned basalt wings & blazing magma heart."""
    # Upper suspension belt-bar + forged bronze mounting clasp
    sc.add_beveled_box((0.0, 21.8, -0.4), (11.6, 3.0, 3.8), 0.65, M2, 1)
    # Heavy octagonal basalt seal body with stepped copper outer rim
    sc.add_beveled_box((0.0, 12.2, -0.6), (13.4, 13.4, 4.2), 2.2, M4, 2, rot_mat=rot_z(45.0), relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 12.2, 0.8), 6.8, 1.45, M1, 3, n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Twin upward-flared anvil wing flanges on left & right flanks
    for sx in (-1.0, 1.0):
        wing = [(sx * 6.4, 11.8, -0.4), (sx * 10.8, 14.8, 0.2), (sx * 10.2, 20.0, 0.6)]
        sc.add_spline_tube(wing, [2.1, 2.3, 1.15], [1.6, 1.7, 0.9], M2, 4, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 10.2, 20.4, 0.6), (1.45, 1.45, 1.45), M3, 5)
    # Central blazing faceted molten magma core gem + lower drip fang
    sc.add_faceted_gem((0.0, 12.2, 2.6), (4.4, 4.8, 2.8), M3, 6, n_sides=6)
    sc.add_crystal_prism((0.0, 4.8, 0.4), (0.0, -1.0, 0.0), 3.4, 1.9, M2, 7, n_sides=4)


def _sculpt_foundry_thermal_visor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Riveted foundry welding visor & dual-lens thermal rangefinder with exhaust heat spire."""
    # Curved wrap-around armored forge-steel brow band (unmistakably wearable headgear)
    brow = [(-10.4, 12.4, -3.2), (-6.8, 18.8, 1.0), (0.0, 20.0, 2.4), (7.6, 18.0, 0.8), (10.4, 12.6, -3.0)]
    sc.add_spline_tube(brow, [1.6, 2.0, 2.2, 1.9, 1.5], [1.4, 1.7, 1.9, 1.6, 1.3], M1, 1, n_rings=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Primary oversized thermal optics housing on -X side
    sc.add_ring_torus((-3.4, 12.8, 2.6), 6.2, 1.75, M2, 2, n_seg=20, n_sides=8)
    sc.add_ring_torus((-3.4, 12.8, 3.8), 4.6, 0.85, M1, 3, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-3.4, 12.8, 3.1), (4.5, 4.5, 2.0), M3, 4)
    # Secondary stepped furnace telemetry eye + vertical vented copper exhaust spire on +X
    sc.add_beveled_box((5.8, 12.6, 1.2), (6.4, 7.6, 5.2), 0.95, M4, 5, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((5.8, 13.0, 4.0), 2.5, 0.85, M2, 6, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((5.8, 13.0, 4.4), (2.0, 2.0, 1.3), M3, 7)
    sc.sculpt_capsule((7.6, 16.4, -0.4), (8.4, 24.4, -0.6), 1.55, 1.15, M2, 8, flat_caps=True)
    sc.sculpt_ellipsoid((8.4, 24.8, -0.6), (1.7, 1.5, 1.7), M3, 9)


def _sculpt_pyro_overclock_belt(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored geothermal overclocking belt buckle with dual strap loops & twin exhaust flame vents."""
    # Heavy forged belt plate + lateral armored leather-strap D-loops
    sc.add_beveled_box((0.0, 12.0, -1.5), (18.6, 8.8, 4.0), 1.0, M4, 1, relief=RELIEF_VORONOI_BASALT)
    for sx in (-9.8, 9.8):
        sc.add_ring_torus((sx, 12.0, -1.2), 3.1, 1.05, M2, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Crossed inclined copper-gold thermal containment turbine rings
    sc.add_ring_torus((0.0, 12.4, 1.3), 7.0, 1.45, M1, 3, rot_mat=rot_x(26.0) @ rot_y(18.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 12.4, 1.3), 5.6, 1.15, M2, 4, rot_mat=rot_x(-28.0) @ rot_y(-22.0), n_seg=18, n_sides=6)
    # Blazing hexagonal geothermal rotor crystal + twin curved heat-vent exhaust stacks
    sc.add_faceted_gem((0.0, 12.4, 2.6), (4.1, 4.4, 3.0), M3, 5, n_sides=6)
    for sx in (-1.0, 1.0):
        vent = [(sx * 4.2, 16.6, -0.2), (sx * 6.8, 20.6, 0.2), (sx * 5.8, 24.2, 0.6)]
        sc.add_spline_tube(vent, [1.8, 1.5, 1.15], [1.6, 1.35, 1.0], M2, 6, n_rings=12, n_sides=8)
        sc.sculpt_ellipsoid((sx * 5.8, 24.6, 0.6), (1.6, 1.6, 1.6), M3, 7)


def _sculpt_thermal_manifold_harness(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hip-mounted twin pressurized magma-boiler drums with arched manifold yoke & pressure dial."""
    # Arched upper brass intake manifold bridge + belt-hook clasp loop
    arch = [(-5.8, 18.2, 0.0), (-3.4, 22.0, 0.0), (0.0, 22.8, 0.0), (3.4, 22.0, 0.0), (5.8, 18.2, 0.0)]
    sc.add_spline_tube(arch, [1.7, 1.85, 2.0, 1.85, 1.7], [1.5, 1.65, 1.8, 1.65, 1.5], M2, 1, n_rings=16, n_sides=8)
    sc.add_ring_torus((0.0, 24.4, 0.0), 2.3, 0.88, M1, 2, n_seg=14, n_sides=6)
    # Twin parallel armored copper-slag boiler drums banded in stepped heat-dissipation fins
    for idx, sx in enumerate((-5.6, 5.6)):
        sc.sculpt_capsule((sx, 7.2, 0.0), (sx, 18.2, 0.0), 3.4, 3.4, M1, 3 + idx, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (9.0, 12.8, 16.4):
            sc.add_ring_torus((sx, ry, 0.0), 4.0, 0.9, M2, 5, rot_mat=rot_x(84.0) @ rot_z(10.0 if sx < 0 else -10.0), n_seg=16, n_sides=6)
        sc.sculpt_capsule((sx, 5.2, 0.0), (sx, 7.4, 0.0), 3.8, 3.8, M4, 6, flat_caps=True)
    # Lower horizontal slag collector manifold bar + glowing central pressure gauge & discharge fang
    sc.add_beveled_box((0.0, 5.4, 0.0), (15.4, 3.8, 6.4), 0.85, M4, 7, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 12.8, 1.4), 3.6, 0.95, M2, 8, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 2.2), (2.9, 3.2, 2.0), M3, 9, n_sides=6)
    sc.add_crystal_prism((0.0, 4.6, 0.0), (0.0, -1.0, 0.0), 3.2, 2.0, M3, 10, n_sides=6)


def _sculpt_obsidian_forge_gauntlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Articulated volcanic blacksmith power-gauntlet with flared forearm cuff & magma-bore claws."""
    # Wide armored obsidian forearm cuff + twin copper retaining cuff rings
    sc.sculpt_capsule((-2.2, 4.2, 0.0), (-0.8, 12.6, 0.0), 5.6, 5.0, M1, 1, flat_caps=True, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((-2.2, 5.2, 0.0), 5.9, 1.25, M2, 2, rot_mat=rot_x(86.0) @ rot_z(-8.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-1.0, 12.2, 0.0), 5.4, 1.15, M2, 3, rot_mat=rot_x(86.0) @ rot_z(-8.0), n_seg=18, n_sides=6)
    # Heavy clenched armored fist block + armored thumb guard on -X side
    sc.add_beveled_box((0.4, 16.4, 0.4), (10.2, 6.8, 6.8), 1.2, M1, 4, rot_mat=rot_z(-8.0), relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-4.8, 14.2, 1.8), (-7.8, 18.4, 2.2), 2.35, 1.85, M2, 5)
    # Forged copper knuckle bar + twin incandescent magma-cutter bore teeth
    sc.add_beveled_box((1.2, 19.6, 0.6), (9.4, 2.6, 5.4), 0.6, M2, 6, rot_mat=rot_z(-8.0))
    sc.add_crystal_prism((0.8, 20.2, 0.6), (0.08, 0.99, 0.04), 6.2, 2.7, M3, 7, n_sides=6)
    sc.add_crystal_prism((4.6, 19.2, 0.6), (0.38, 0.92, 0.04), 4.8, 1.9, M3, 8, n_sides=4)
    # Glowing back-of-gauntlet thermal capacitor stone
    sc.add_faceted_gem((-1.2, 9.2, 4.8), (2.7, 3.3, 1.8), M3, 9, n_sides=6)


def _sculpt_slag_anchor_spurs(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Volcanic iron-climber heel-clamp stirrup with rear thermal booster ring & triple lava cleats."""
    # Curved forged horseshoe ankle/heel clamp
    clamp = [(-9.0, 19.4, -1.2), (-8.4, 12.6, 0.6), (0.0, 10.6, 1.6), (8.4, 12.6, 0.6), (9.0, 19.4, -1.2)]
    sc.add_spline_tube(clamp, [2.1, 2.45, 2.75, 2.45, 2.1], [1.8, 2.05, 2.25, 2.05, 1.8], M1, 1, n_rings=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Upper locking cross-bar strap & heavy side buckle blocks
    sc.sculpt_capsule((-8.8, 18.8, -0.8), (8.8, 18.8, -0.8), 1.55, 1.55, M2, 2)
    for sx in (-8.8, 8.8):
        sc.add_beveled_box((sx, 19.0, -0.6), (3.4, 3.8, 3.4), 0.6, M4, 3)
    # Triple bold downward obsidian-forged magma-anchoring cleats
    sc.add_crystal_prism((-5.8, 10.4, 1.0), (-0.25, -0.96, 0.12), 7.6, 2.05, M2, 4, n_sides=4)
    sc.add_crystal_prism((5.8, 10.4, 1.0), (0.25, -0.96, 0.12), 7.6, 2.05, M2, 5, n_sides=4)
    sc.add_crystal_prism((0.0, 9.8, 1.4), (0.0, -0.98, 0.15), 8.6, 2.45, M3, 6, n_sides=6)
    # Center geothermal thruster gyro-ring & blazing core
    sc.add_ring_torus((0.0, 15.2, 1.4), 4.2, 1.1, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 15.2, 2.3), (2.9, 2.9, 1.9), M3, 8, n_sides=6)


def _sculpt_magma_vent_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Domed layered volcanic shoulder pauldron with dual furnace exhaust stacks & magma core grate."""
    # Domed upper fluted volcanic steel shell + lower riveted apron lame
    sc.sculpt_ellipsoid((0.0, 13.6, 0.0), (9.4, 7.2, 7.6), M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 8.2, 0.0), 8.6, 1.55, M2, 2, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((0.0, 5.2, 0.6), (14.4, 4.4, 5.4), 0.9, M4, 3, relief=RELIEF_FLUTED_ARMOR)
    # Twin diagonal forged furnace exhaust chimneys on crest
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 3.8, 18.8, -1.2), (sx * 5.8, 24.0, -1.8), 1.85, 1.45, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx * 5.1, 22.2, -1.6), 2.15, 0.7, M1, 5, rot_mat=rot_x(84.0) @ rot_z(-sx * 20.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 6.0, 24.6, -1.8), (1.75, 1.55, 1.75), M3, 6)
    # Front armored pressure-grate collar + glowing molten core jewel
    sc.add_ring_torus((0.0, 13.6, 6.8), 4.2, 1.15, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.6, 7.6), (3.1, 3.1, 1.8), M3, 8, n_sides=8)


def _sculpt_cinder_siphon_bracer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy armored split-cuff thermal vambrace with lateral heat-sink blades & ruby siphon vein."""
    # Curved heavy forearm armor sleeve (tapered armored vambrace)
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 21.6, 0.0), 6.2, 5.0, M1, 1, flat_caps=True, relief=RELIEF_SCALES)
    # Three stepped gilded retaining bands around the vambrace cuff
    for ry, rr in ((6.2, 6.4), (13.0, 5.9), (19.8, 5.4)):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.1, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Twin swept dorsal radiator blade-fins flaring from left & right edges
    for sx in (-1.0, 1.0):
        fin = [(sx * 5.4, 7.0, -0.6), (sx * 9.8, 13.4, -0.2), (sx * 8.2, 21.2, 0.2)]
        sc.add_spline_tube(fin, [1.8, 2.2, 1.1], [1.3, 1.5, 0.8], M4, 3, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 8.4, 21.6, 0.2), (1.35, 1.35, 1.35), M3, 4)
    # Front armored siphon conduit housing + elongated incandescent crimson core gem
    sc.add_beveled_box((0.0, 13.0, 4.8), (4.8, 12.2, 2.6), 0.65, M2, 5)
    sc.add_faceted_gem((0.0, 13.0, 6.0), (2.7, 5.2, 1.9), M3, 6, n_sides=6)


def _sculpt_hydra_fang_warbadge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horned magma-hydra war-emblem with crossed forged battle-cleavers & blazing dragon-heart gem."""
    # Twin crossed battle-cleaver hafts in X silhouette behind central scaled boss
    sc.sculpt_capsule((-8.0, 4.2, -1.0), (7.8, 20.6, -1.0), 1.55, 1.55, M4, 1)
    sc.sculpt_capsule((8.0, 4.2, -1.0), (-7.8, 20.6, -1.0), 1.55, 1.55, M4, 2)
    # Twin broad hooked volcanic cleaver blades + gilded pommels
    for sx in (-1.0, 1.0):
        blade = [
            (sx * 4.6, 21.4, -0.6),
            (sx * 10.4, 19.6, -0.4),
            (sx * 11.2, 14.6, -0.4),
            (sx * 6.8, 12.4, -0.6),
        ]
        sc.add_spline_tube(blade, [2.1, 3.0, 2.8, 1.8], [1.3, 1.45, 1.35, 1.0], M1, 3, relief=RELIEF_SCALES, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 8.2, 4.0, -1.0), (2.1, 2.1, 1.9), M2, 4)
    # Scaled volcanic hydra war-boss shield + solar-gold collar ring
    sc.sculpt_ellipsoid((0.0, 12.4, 0.4), (5.8, 5.8, 2.8), M4, 5, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 12.4, 1.2), 5.6, 1.25, M2, 6, n_seg=18, n_sides=6)
    # Twin fierce curved dragon horns sweeping high above the boss
    for sx in (-1.0, 1.0):
        horn = [(sx * 3.8, 16.4, 1.2), (sx * 7.8, 20.8, 1.6), (sx * 6.2, 24.8, 1.8)]
        sc.add_spline_tube(horn, [2.05, 1.55, 0.72], [1.8, 1.35, 0.65], M2, 7, n_rings=12, n_sides=8)
    # Blazing faceted dragon-heart magma core gem
    sc.add_faceted_gem((0.0, 12.4, 2.9), (3.9, 4.3, 2.4), M3, 8, n_sides=6)


def _sculpt_ember_hive_brooch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wearable gilded phoenix-moth mantle brooch framing a hexagonal ember-hive gem & flame tassels."""
    # Sweeping winged crescent cloak-clasp bar arching upward at both scrolled tips
    wings = [(-10.4, 19.6, -1.4), (-6.2, 15.0, 0.8), (0.0, 13.8, 1.6), (6.2, 15.0, 0.8), (10.4, 19.6, -1.4)]
    sc.add_spline_tube(wings, [1.55, 2.25, 2.75, 2.25, 1.55], [1.25, 1.75, 2.05, 1.75, 1.25], M1, 1, n_rings=18, n_sides=8, relief=RELIEF_CHITIN)
    # Central hexagonal golden brood-cell frame & glowing amber core gem
    sc.add_ring_torus((0.0, 15.0, 1.6), 5.6, 1.3, M2, 2, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 15.0, 2.8), (3.9, 4.4, 2.3), M3, 3, n_sides=6)
    # Triple hanging tapered molten-amber crystal ember tassels below the brooch
    sc.add_crystal_prism((0.0, 10.4, 1.2), (0.0, -1.0, 0.0), 8.4, 2.3, M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 5.2, 13.4, 0.8), (sx * 0.14, -0.99, 0.0), 7.2, 1.75, M2, 5, n_sides=6)
        sc.sculpt_ellipsoid((sx * 10.6, 20.0, -1.4), (1.95, 1.95, 1.55), M2, 6)


def _sculpt_volcanic_choir_torc(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bardic sweeping rose-gold volcanic collar torc with scrolled lyre finials & triple flame bells."""
    # Sweeping crescent collar torc arching gracefully upward
    torc = [(-9.4, 20.0, -1.0), (-7.2, 13.8, 0.6), (0.0, 11.4, 1.6), (7.2, 13.8, 0.6), (9.4, 20.0, -1.0)]
    sc.add_spline_tube(torc, [1.5, 2.15, 2.55, 2.15, 1.5], [1.3, 1.85, 2.15, 1.85, 1.3], M1, 1, n_rings=20, n_sides=8, relief=RELIEF_HARLEQUIN)
    # Twin ornate upper treble-lyre scroll finials
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 9.4, 21.0, -1.0), 2.25, 0.88, M2, 2, n_seg=14, n_sides=6)
    # Central blazing volcanic choir ruby gem on torc crest
    sc.add_faceted_gem((0.0, 12.8, 3.2), (3.4, 3.8, 2.2), M3, 3, n_sides=8)
    # Triple hanging flaring golden chime bells with glowing ember clappers
    for idx, (bx, by, blen) in enumerate([(-5.2, 11.8, 5.4), (0.0, 9.8, 6.4), (5.2, 11.8, 5.4)]):
        sc.sculpt_capsule((bx, by, 0.8), (bx, by - blen, 0.8), 1.45, 2.4, M2, 4 + idx, flat_caps=True)
        sc.sculpt_ellipsoid((bx, by - blen - 1.1, 0.8), (1.7, 1.7, 1.7), M3, 7 + idx)


def _sculpt_hellfire_alembic_belt(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wearable alchemist thermal-distiller belt harness with clasp, caged furnace orb & twin coils."""
    # Upper riveted belt-buckle clasp loop + reinforced saddle yoke
    sc.add_ring_torus((0.0, 22.6, 0.0), 3.3, 1.1, M2, 1, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 19.4, 0.0), (8.2, 3.0, 5.4), 0.65, M1, 2)
    # Central caged incandescent brimstone catalyst sphere bound in crossed copper straps
    sc.sculpt_ellipsoid((0.0, 11.8, 0.0), (6.6, 6.6, 6.6), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 11.8, 0.0), 7.2, 1.35, M1, 4, rot_mat=rot_x(82.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 11.8, 0.0), 7.0, 1.2, M2, 5, rot_mat=rot_y(26.0), n_seg=20, n_sides=6)
    # Twin angled lateral distillation copper condenser coils & ember exhaust vents
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.4, 10.6, 0.0), (sx * 11.0, 14.4, 0.0), 2.2, 1.6, M1, 6, flat_caps=True)
        sc.add_ring_torus((sx * 9.2, 12.9, 0.0), 2.3, 0.72, M2, 7, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx * 10.8, 14.2, 0.0), (sx * 0.78, 0.62, 0.0), 3.4, 1.5, M3, 8, n_sides=6)
    # Armored bottom thermal regulator foot
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 5.8, 0.0), 3.2, 4.2, M4, 9, flat_caps=True)


def _sculpt_cinder_skull_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Reaper obsidian-and-bone signet crest flanked by twin curved ash-scythe blades & crimson gem."""
    # Heavy slanted obsidian signet ring band + bone-armored bezel crest
    rm = rot_x(24.0) @ rot_y(14.0)
    sc.add_ring_torus((0.0, 10.4, -0.4), 7.0, 2.25, M4, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    # Twin sweeping curved bone-silver miniature scythe-wing crescents framing upper bezel
    for sx in (-1.0, 1.0):
        scythe = [(sx * 4.2, 15.8, 0.8), (sx * 9.8, 19.6, 1.2), (sx * 10.6, 13.8, 0.6), (sx * 7.8, 9.4, 0.4)]
        sc.add_spline_tube(scythe, [1.8, 2.1, 1.5, 0.75], [1.3, 1.4, 1.0, 0.6], M2, 2, n_rings=14, n_sides=8)
    # Sculpted armored death-mask crest bezel + glowing twin eye slits + central crimson soul stone
    sc.add_beveled_box((0.0, 17.6, 1.8), (7.4, 6.2, 4.6), 1.2, M1, 3, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem((0.0, 18.2, 3.8), (3.8, 4.4, 2.6), M3, 4, n_sides=6)
    sc.add_crystal_prism((0.0, 21.4, 1.8), (0.0, 1.0, 0.0), 3.8, 1.8, M2, 5, n_sides=4)


def _sculpt_magma_hourglass_pendant(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Chronomancer wearable molten-gold hourglass pendant inside a tilted brass astronomical gimbal."""
    # Upper suspension chain bail ring
    sc.add_ring_torus((0.0, 24.0, 0.0), 2.4, 0.88, M2, 1, n_seg=14, n_sides=6)
    # Tilted astronomical brass-gold gimbal halo ring framing the entire hourglass
    sc.add_ring_torus((0.0, 13.0, 0.0), 9.6, 1.35, M2, 2, rot_mat=rot_x(24.0) @ rot_y(18.0), n_seg=22, n_sides=6)
    # Upper & lower octagonal armored end-caps joined by twin slender side pillars
    sc.add_beveled_box((0.0, 20.2, 0.0), (10.4, 2.6, 6.8), 0.65, M1, 3)
    sc.add_beveled_box((0.0, 5.8, 0.0), (10.4, 2.6, 6.8), 0.65, M1, 4)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 6.8, 0.0), (sx, 19.2, 0.0), 1.05, 1.05, M4, 5)
    # Upper & lower glowing molten-magma sand crystal cones meeting at pinched gold waist
    sc.add_crystal_prism((0.0, 19.2, 0.0), (0.0, -1.0, 0.0), 6.2, 3.8, M3, 6, n_sides=6)
    sc.add_crystal_prism((0.0, 6.8, 0.0), (0.0, 1.0, 0.0), 6.2, 3.8, M3, 7, n_sides=6)
    sc.add_ring_torus((0.0, 13.0, 0.0), 2.4, 0.85, M2, 8, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)


def _sculpt_furnace_mana_crucible(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Belted obsidian-gold mana-siphon crucible lantern housing a double-pointed crimson prism."""
    # Upper belt-hook clasp + stepped armored obsidian crown manifold
    sc.add_ring_torus((0.0, 23.6, 0.0), 2.8, 0.95, M2, 1, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 19.6, 0.0), (9.6, 3.4, 6.2), 0.8, M1, 2, relief=RELIEF_VORONOI_BASALT)
    # Central double-ended luminous volcanic-ruby mana crystal spire + collar ring
    sc.add_crystal_prism((0.0, 12.6, 0.0), (0.0, 1.0, 0.0), 7.4, 4.1, M3, 3, n_sides=6)
    sc.add_crystal_prism((0.0, 12.6, 0.0), (0.0, -1.0, 0.0), 7.4, 4.1, M3, 4, n_sides=6)
    sc.add_ring_torus((0.0, 12.6, 0.0), 4.9, 1.05, M2, 5, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Twin curved horned bronze heat-collector ribs cradling the crucible
    for sx in (-1.0, 1.0):
        rib = [(sx * 4.4, 19.0, 0.0), (sx * 8.8, 15.2, 1.4), (sx * 8.6, 9.8, -1.4), (sx * 4.4, 5.6, 0.0)]
        sc.add_spline_tube(rib, [1.5, 1.75, 1.75, 1.5], [1.3, 1.5, 1.5, 1.3], M2, 6, n_rings=16, n_sides=8)
        sc.sculpt_ellipsoid((sx * 9.0, 12.6, 0.0), (1.9, 1.9, 1.9), M3, 7)
    # Armored crucible base foot
    sc.add_beveled_box((0.0, 4.8, 0.0), (11.2, 3.6, 6.6), 0.8, M4, 8, relief=RELIEF_FLUTED_ARMOR)


def _sculpt_hawkeye_sniper_scope(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Asymmetrical telescopic hawk-wing brass rifle scope with flared sun-hood & emerald lens."""
    # Rear narrow ocular eyepiece cup (-X, -Z) + knurled brass focus collar
    sc.sculpt_capsule((-10.2, 10.4, -2.4), (-6.4, 11.4, -1.4), 2.3, 2.55, M4, 1, flat_caps=True)
    sc.add_ring_torus((-6.4, 11.4, -1.4), 2.85, 0.8, M2, 2, rot_mat=rot_y(74.0) @ rot_x(-12.0), n_seg=14, n_sides=6)
    # Main stepped telescopic spyglass barrel angling forward-right toward the camera (+X, +Z)
    sc.sculpt_capsule((-6.2, 11.5, -1.3), (3.0, 14.0, 1.3), 2.75, 3.6, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Flared brass objective sun-hood bell opening 3/4 toward viewer (+X, +Z)
    sc.sculpt_capsule((2.2, 13.8, 1.1), (8.2, 15.5, 2.9), 3.65, 5.15, M2, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((8.2, 15.5, 2.9), 5.25, 1.05, M2, 5, rot_mat=rot_y(66.0) @ rot_x(-14.0), n_seg=18, n_sides=6)
    # Large gleaming faceted emerald sniper optic lens glowing unmistakably inside the objective hood!
    sc.sculpt_ellipsoid((9.2, 15.7, 4.0), (3.8, 4.4, 3.8), M3, 6)
    # Top elevation adjustment turret dial + underside twin dovetail rail mounting clamps
    sc.sculpt_capsule((-1.4, 15.0, 0.0), (-1.8, 18.8, 0.0), 1.9, 1.75, M2, 7, flat_caps=True)
    sc.sculpt_ellipsoid((-1.9, 19.2, 0.0), (1.7, 1.1, 1.7), M3, 8)
    for mx, my, mz in ((-4.2, 8.6, -0.8), (1.6, 10.0, 0.8)):
        sc.add_beveled_box((mx, my, mz), (2.6, 3.8, 4.0), 0.55, M4, 9)
    # Swept hawk-wing feather crest fins arching rearward-upward along the upper barrel spine
    for fi, (x0, y0, z0, x1, y1, z1, r0) in enumerate([
        (2.8, 17.2, 0.4, -6.2, 24.4, -1.6, 2.05),
        (5.0, 18.2, 1.0, -0.8, 23.8, -0.6, 1.7),
    ]):
        pts = [(x0, y0, z0), ((x0 + x1) * 0.5 + 0.8, (y0 + y1) * 0.5 + 1.8, (z0 + z1) * 0.5), (x1, y1, z1)]
        sc.add_spline_tube(pts, [r0, r0 * 0.95, 0.65], [1.2, 1.0, 0.5], M2 if fi == 0 else M1, 10 + fi, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)


def _sculpt_hellfire_crown_ring(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horned crimson demon-crown signet ring with wide golden band & blazing ruby flame spire."""
    # Wide angled heavy golden ring hoop + tapered crimson shoulder armor flanks
    rm = rot_x(28.0) @ rot_y(-18.0)
    sc.add_ring_torus((0.0, 9.8, -0.4), 7.4, 2.35, M2, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 6.4, 14.0, 0.8), (3.4, 4.8, 4.4), 0.75, M1, 2, rot_mat=rot_z(-sx * 24.0))
    # Sculpted crimson crown bezel base sitting proudly atop the ring crest
    sc.add_beveled_box((0.0, 17.2, 2.0), (8.2, 4.6, 5.0), 1.0, M1, 3, relief=RELIEF_SCALES)
    # Twin fierce curved golden demon-crown horns sweeping high outward around the central gem
    for sx in (-1.0, 1.0):
        horn = [(sx * 3.4, 18.4, 2.0), (sx * 7.6, 22.6, 2.2), (sx * 6.2, 26.2, 2.4)]
        sc.add_spline_tube(horn, [1.85, 1.35, 0.65], [1.65, 1.2, 0.6], M2, 4, n_rings=12, n_sides=8)
    # Tall blazing faceted hellfire-ruby flame spire gem crowned at center
    sc.add_crystal_prism((0.0, 18.2, 2.8), (0.0, 0.96, 0.25), 8.0, 3.6, M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 17.6, 4.2), (3.4, 3.6, 2.2), M3, 6, n_sides=8)


def _sculpt_hellfire_rocket_boot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored molten-crimson rocket boot with twin blazing rear thruster nozzles & flame plumes."""
    # Chunky armored greave shaft + reinforced vulcanized foot & toe-cap
    sc.sculpt_capsule((1.2, 6.2, 0.0), (0.4, 21.6, 0.0), 4.0, 4.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((4.6, 5.8, 0.0), (7.6, 3.8, 4.6), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((4.6, 3.6, 0.0), (13.6, 2.4, 7.6), 0.65, M4, 3)
    # Solar-gold cuff collar, shin plate & armored toe guard
    sc.add_ring_torus((0.4, 20.6, 0.0), 4.7, 1.2, M2, 4, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    sc.add_beveled_box((4.0, 13.4, 0.0), (2.4, 9.2, 5.2), 0.6, M2, 5)
    # Twin bold rear rocket-thruster nozzle pods mounted along back calf & heel (-X)
    for ti, (bx, by, bz) in enumerate([(-4.6, 16.4, 1.8), (-5.4, 10.6, -1.8)]):
        sc.sculpt_capsule((bx + 2.6, by + 1.8, bz), (bx - 2.2, by - 2.0, bz), 2.1, 2.55, M4, 6 + ti, flat_caps=True)
        sc.add_ring_torus((bx - 1.6, by - 1.5, bz), 2.65, 0.78, M2, 8 + ti, rot_mat=rot_y(90.0) @ rot_x(38.0), n_seg=14, n_sides=6)
        # Blazing incandescent afterburner exhaust flame cones shooting downward-backward!
        sc.add_crystal_prism((bx - 2.0, by - 1.8, bz), (-0.76, -0.65, 0.0), 6.2, 2.35, M3, 10 + ti, n_sides=6)


def _sculpt_reaper_cinder_hood(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """High-contrast Reaper cowl hood with bright bone-silver upper crest piping & glowing eyes."""
    # Main hooded dome & pointed cowl silhouette (M1 lifted ash-stone grey)
    sc.sculpt_ellipsoid((0.0, 13.5, 0.0), (8.6, 8.8, 8.6), M1, 1, relief=RELIEF_BONE_VEIN)
    sc.add_crystal_prism((0.0, 18.6, -2.2), (0.0, 0.82, -0.55), 10.8, 5.0, M1, 2, n_sides=6)
    # Luminous ivory-bone neck mantle collar & bold sculpted front face-hood opening rim
    sc.sculpt_capsule((0.0, 5.8, 0.0), (0.0, 8.8, 0.0), 7.5, 8.2, M2, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 13.6, 6.0), 6.0, 1.55, M2, 4, n_seg=18, n_sides=6)
    # Bold bright bone-silver arched crown ridge piping over the ENTIRE upper hood contour!
    crest = [(0.0, 18.8, 5.4), (0.0, 22.8, 1.6), (0.0, 25.4, -3.2), (0.0, 27.0, -7.2)]
    sc.add_spline_tube(crest, [1.6, 1.9, 1.7, 1.05], [1.4, 1.7, 1.5, 0.9], M2, 5, n_rings=14, n_sides=8)
    for sx in (-1.0, 1.0):
        rib = [(sx * 6.4, 11.4, 4.2), (sx * 8.4, 15.8, 0.6), (sx * 5.2, 21.8, -3.6)]
        sc.add_spline_tube(rib, [1.3, 1.5, 1.1], [1.1, 1.3, 0.9], M2, 6, n_rings=12, n_sides=6)
    # Fierce recessed glowing soul-ember eyes inside the shadowed cowl
    sc.sculpt_ellipsoid((0.0, 13.4, 6.2), (4.6, 4.4, 1.8), M4, 7)
    for ex in (-2.5, 2.5):
        sc.sculpt_ellipsoid((ex, 13.8, 8.0), (1.65, 1.2, 1.3), M3, 8)


# ==============================================================================
# DECLARATIVE ITEM & RECIPE BUILDERS
# ==============================================================================

def _armor_item(
    item_id: str,
    name: str,
    desc: str,
    slot: str,
    armor_set: str,
    stats: dict[str, Any],
    glow: list[float],
    archetype: str,
    params: dict[str, Any],
    mats: dict[int, str],
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    *,
    held_style: str = "carry",
    icon_yaw_deg: float = -18.0,
    icon_pitch_deg: float = 12.0,
    icon_tilt_deg: float = 0.0,
    icon_fill: float = 25.5,
    spec_mats: set[int] | None = None,
    build_fn: Callable[[ItemSculptBuilder, dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    sculpt: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": emissive,
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": icon_yaw_deg,
        "icon_pitch_deg": icon_pitch_deg,
        "icon_tilt_deg": icon_tilt_deg,
        "icon_fill": icon_fill,
    }
    if build_fn is not None:
        sculpt["build_fn"] = build_fn
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "armor",
        "slot": slot,
        "armor_set": armor_set,
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": sculpt,
    }
    it.update(stats)
    return it


def _acc_item(
    item_id: str,
    name: str,
    desc: str,
    stats: dict[str, Any],
    glow: list[float],
    archetype: str,
    params: dict[str, Any],
    mats: dict[int, str],
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    *,
    held_style: str = "carry",
    icon_yaw_deg: float = -18.0,
    icon_pitch_deg: float = 12.0,
    icon_tilt_deg: float = 0.0,
    icon_fill: float = 25.5,
    spec_mats: set[int] | None = None,
    build_fn: Callable[[ItemSculptBuilder, dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    sculpt: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": emissive,
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": icon_yaw_deg,
        "icon_pitch_deg": icon_pitch_deg,
        "icon_tilt_deg": icon_tilt_deg,
        "icon_fill": icon_fill,
    }
    if build_fn is not None:
        sculpt["build_fn"] = build_fn
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "accessory",
        "slot": "accessory",
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": sculpt,
    }
    it.update(stats)
    return it


def _recipe(result: str, station: str, ing: dict[str, int], count: int = 1) -> dict[str, Any]:
    return {
        "result": result,
        "count": count,
        "station": station,
        "ing": ing,
    }


def get_pack() -> dict[str, Any]:
    """Return Batch 04 Part B: 66 items, 66 recipes, 12 armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Tier 3-4 DEF 24..36)
    # DEF Totals (sum of 3 pieces + set bonus):
    #   Caster / Rogue / Bard (24..28):
    #     volcanic_choir_bard (24), hellfire_pyromancer (25), ashblade_rogue (26)
    #   Engineer / Melee / Ranger / Summoner / Reaper (27..33):
    #     engineer_magma (27), cinder_sharpshooter (27), ember_swarm_summoner (28),
    #     engineer_foundry (29), cinder_reaper (29), engineer_pyro_exo (31),
    #     hydra_magma_warrior (32), engineer_cinder_mech (33)
    #   Tank Phoenix Paladin Cap (36 DEF, total dmg_reduction 0.14 <= 0.14):
    #     solenne_phoenix_paladin (36)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_magma": {
            "title": "TRỌN BỘ KỸ SƯ DUNG NHAM",
            "desc": "+20% Sát thương · +1 Ô Tháp Pháo · +13% Tốc đánh · +5.5 MP/s & +5 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.20,
            "turret_slots": 1,
            "haste_bonus": 0.13,
            "mp_regen": 5.5,
            "defense": 5,
        },
        "engineer_foundry": {
            "title": "TRỌN BỘ KỸ SƯ LÒ RÈN NHIỆT HẠCH",
            "desc": "+22% Sát thương · +1 Ô Tháp Pháo · +12% Chí mạng · +13% Tốc đánh & +6 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.22,
            "turret_slots": 1,
            "crit_bonus": 0.12,
            "haste_bonus": 0.13,
            "defense": 6,
        },
        "engineer_pyro_exo": {
            "title": "TRỌN BỘ KHUNG XƯƠNG HỎA LỰC ĐỊA NHIỆT",
            "desc": "+24% Sát thương · +2 Ô Tháp Pháo · +15% Tốc đánh · +7.0 MP/s · +6 Giáp & Giảm 5% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.24,
            "turret_slots": 2,
            "haste_bonus": 0.15,
            "mp_regen": 7.0,
            "defense": 6,
            "dmg_reduction": 0.05,
        },
        "engineer_cinder_mech": {
            "title": "TRỌN BỘ GIÁP CƠ KHÍ PHƯỢNG HOÀNG TRO TÀN",
            "desc": "+26% Sát thương · +2 Ô Tháp Pháo · +16% Tốc đánh · +12% Chí mạng · +7 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.26,
            "turret_slots": 2,
            "haste_bonus": 0.16,
            "crit_bonus": 0.12,
            "defense": 7,
            "dmg_reduction": 0.07,
        },
        "hydra_magma_warrior": {
            "title": "TRỌN BỘ CHIẾN BINH MÃNG XÀ DUNG NHAM",
            "desc": "+21% Sát thương Cận Chiến · +3 HP Hút máu · +13% Tốc đánh & +6 Giáp!",
            "class_id": "melee",
            "dmg_bonus": 0.21,
            "lifesteal": 3,
            "haste_bonus": 0.13,
            "defense": 6,
        },
        "cinder_sharpshooter": {
            "title": "TRỌN BỘ XẠ THỦ HỎA TIỄN TRO TÀN",
            "desc": "+22% Sát thương Tầm Xa · +16% Chí mạng · +15% Tốc chạy · +11% Tốc đánh & +5 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.22,
            "crit_bonus": 0.16,
            "move_bonus": 0.15,
            "haste_bonus": 0.11,
            "defense": 5,
        },
        "hellfire_pyromancer": {
            "title": "TRỌN BỘ ĐẠI HỎA PHÁP SƯ ĐỊA NGỤC",
            "desc": "+25% Sát thương Phép · +13.0 MP/s Hồi Mana · -19% Hao Mana · +12% Tốc đánh & +5 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.25,
            "mp_regen": 13.0,
            "mana_discount": 0.19,
            "haste_bonus": 0.12,
            "defense": 5,
        },
        "ember_swarm_summoner": {
            "title": "TRỌN BỘ TRIỆU HỒI BẦY HỎA TRÙNG TRO TÀN",
            "desc": "+24% Sát thương Triệu Hồi · +2 Ô Linh Thú · +11.0 MP/s Hồi Mana · +11% Tốc chạy & +5 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.24,
            "summon_slots": 2,
            "mp_regen": 11.0,
            "move_bonus": 0.11,
            "defense": 5,
        },
        "ashblade_rogue": {
            "title": "TRỌN BỘ SÁT THỦ LƯỠI TRO TÀN",
            "desc": "+23% Sát thương Ám Sát · +16% Chí mạng · +17% Tốc chạy · -20% Hồi lướt & +5 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.23,
            "crit_bonus": 0.16,
            "move_bonus": 0.17,
            "dash_cdr": 0.20,
            "defense": 5,
        },
        "solenne_phoenix_paladin": {
            "title": "TRỌN BỘ THÁNH KỴ PHƯỢNG HOÀNG SOLENNE",
            "desc": "+7 Giáp · Giảm 9% Sát thương nhận · +4.0 HP/s · Phản đòn 45% & +15% Sát thương!",
            "class_id": "paladin",
            "defense": 7,
            "dmg_reduction": 0.09,
            "hp_regen": 4.0,
            "thorns_pct": 0.45,
            "dmg_bonus": 0.15,
        },
        "volcanic_choir_bard": {
            "title": "TRỌN BỘ NHẠC SƯ HỢP XƯỚNG NÚI LỬA",
            "desc": "+20% Sát thương · +16% Tốc đánh · +16% Tốc chạy · +4.2 HP/s · +7.5 MP/s & +5 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.20,
            "haste_bonus": 0.16,
            "move_bonus": 0.16,
            "hp_regen": 4.2,
            "mp_regen": 7.5,
            "defense": 5,
        },
        "cinder_reaper": {
            "title": "TRỌN BỘ TỬ THẦN LÒ HỎA TRO TÀN",
            "desc": "+24% Sát thương · +14% Chí mạng · +3 HP Hút máu · +12% Tốc đánh & +6 Giáp!",
            "class_id": "reaper",
            "dmg_bonus": 0.24,
            "crit_bonus": 0.14,
            "lifesteal": 3,
            "haste_bonus": 0.12,
            "defense": 6,
        },
    }

    # Selective HDR emissive presets (applied ONLY on focal molten/phoenix cores M3)
    EMI_MAGMA_ORANGE = {3: ((255, 206, 98), (242, 96, 22))}
    EMI_MOLTEN_AMBER = {3: ((255, 232, 118), (238, 152, 30))}
    EMI_PYRO_SCARLET = {3: ((255, 162, 92), (236, 62, 24))}
    EMI_PHOENIX_GOLD = {3: ((255, 248, 168), (248, 186, 46))}
    EMI_EMBER_COPPER = {3: ((255, 192, 104), (228, 108, 32))}
    EMI_HELLFIRE_CRIMSON = {3: ((255, 128, 134), (232, 38, 62))}
    EMI_ROSE_EMBER = {3: ((255, 186, 162), (236, 98, 108))}
    EMI_SOUL_CINDER = {3: ((255, 146, 128), (222, 48, 52))}
    EMI_BRIMSTONE_LIME = {3: ((228, 255, 126), (168, 222, 36))}
    EMI_HAWKEYE_EMERALD = {3: ((178, 255, 152), (56, 228, 72))}

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_magma (Tier 3-4 Magma Engineer — 27 DEF total)
        # Distinct Engineer Combo #1: goggles + reactor + servo
        # ======================================================================
        _armor_item(
            "helm_engineer_magma",
            "Mũ Kính Kỹ Sư Dung Nham",
            "+30 HP, +22 MP, +7 Giáp, +6% Tốc đánh · Mũ kính chịu nhiệt lọc khói lưu huỳnh giữa biển dung nham (Trọn bộ: +20% Sát thương, +1 Ô Tháp Pháo & +13% Tốc đánh).",
            "head", "engineer_magma",
            {"bonus_hp": 30, "bonus_mana": 22, "defense": 7, "haste_bonus": 0.06},
            [1.0, 0.56, 0.18],
            "helm", {"helm_style": "goggles", "relief": RELIEF_VORONOI_BASALT},
            {1: "bronze", 2: "terracotta_brick", 3: "flame_core", 4: "obsidian"},
            EMI_MAGMA_ORANGE, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_engineer_magma",
            "Giáp Lõi Lò Kỹ Sư Dung Nham",
            "+46 HP, +32 MP, +9 Giáp, +9% Sát thương · Khung giáp tích hợp lò chuyển hóa nhiệt dung nham áp suất cao (Trọn bộ: +20% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_magma",
            {"bonus_hp": 46, "bonus_mana": 32, "defense": 9, "dmg_bonus": 0.09},
            [1.0, 0.56, 0.18],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_VORONOI_BASALT},
            {1: "bronze", 2: "terracotta_brick", 3: "flame_core", 4: "obsidian"},
            EMI_MAGMA_ORANGE, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_magma",
            "Giáp Chân Trợ Lực Dung Nham",
            "+26 HP, +6 Giáp, +12% Tốc chạy, +5% Tốc đánh · Giáp chân thủy lực cách nhiệt bước đi vững vàng trên nền đá nóng chảy (Trọn bộ: +20% Sát thương & +5.5 MP/s).",
            "legs", "engineer_magma",
            {"bonus_hp": 26, "defense": 6, "move_bonus": 0.12, "haste_bonus": 0.05},
            [1.0, 0.56, 0.18],
            "greaves", {"greave_style": "servo", "relief": RELIEF_VORONOI_BASALT},
            {1: "bronze", 2: "terracotta_brick", 3: "flame_core", 4: "obsidian"},
            EMI_MAGMA_ORANGE, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 02: engineer_foundry (Tier 3-4 Foundry Engineer — 29 DEF total)
        # Distinct Engineer Combo #2: knight + boiler + plate
        # ======================================================================
        _armor_item(
            "helm_engineer_foundry",
            "Mũ Kỵ Sĩ Lò Rèn Nhiệt Hạch",
            "+34 HP, +26 MP, +7 Giáp, +8% Chí mạng · Mũ thép đen rèn búa viền đồng đỏ tích hợp khe ngắm nhiệt độ cao (Trọn bộ: +22% Sát thương, +1 Ô Tháp Pháo & +12% Chí mạng).",
            "head", "engineer_foundry",
            {"bonus_hp": 34, "bonus_mana": 26, "defense": 7, "crit_bonus": 0.08},
            [1.0, 0.78, 0.24],
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "dark_steel", 2: "copper", 3: "gold_core", 4: "granite_slate"},
            EMI_MOLTEN_AMBER, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "chest_engineer_foundry",
            "Lò Giáp Nhiệt Hạch Lò Rèn",
            "+50 HP, +38 MP, +10 Giáp, +10% Sát thương, +5% Chí mạng · Lò giáp thép đúc hai ống xả khí cháy nhiệt hạch cực đại (Trọn bộ: +22% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_foundry",
            {"bonus_hp": 50, "bonus_mana": 38, "defense": 10, "dmg_bonus": 0.10, "crit_bonus": 0.05},
            [1.0, 0.78, 0.24],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "dark_steel", 2: "copper", 3: "gold_core", 4: "granite_slate"},
            EMI_MOLTEN_AMBER, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_foundry",
            "Ủng Giáp Thép Lò Rèn Nhiệt Hạch",
            "+28 HP, +6 Giáp, +12% Tốc chạy, +5% Chí mạng · Ủng giáp tấm thép đen tán đinh đồng đứng vững giữa lò rèn địa ngục (Trọn bộ: +22% Sát thương & +13% Tốc đánh).",
            "legs", "engineer_foundry",
            {"bonus_hp": 28, "defense": 6, "move_bonus": 0.12, "crit_bonus": 0.05},
            [1.0, 0.78, 0.24],
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "dark_steel", 2: "copper", 3: "gold_core", 4: "granite_slate"},
            EMI_MOLTEN_AMBER, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 03: engineer_pyro_exo (Tier 4 Geothermal Exo — 31 DEF total)
        # Distinct Engineer Combo #3: horned + plate + stride
        # ======================================================================
        _armor_item(
            "helm_engineer_pyro_exo",
            "Mũ Sừng Khung Xương Địa Nhiệt",
            "+36 HP, +32 MP, +8 Giáp, +8% Tốc đánh, -7% Hao Mana · Mũ sừng thép đỏ viền đồng thau xả áp nhiệt động học (Trọn bộ: +24% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_pyro_exo",
            {"bonus_hp": 36, "bonus_mana": 32, "defense": 8, "haste_bonus": 0.08, "mana_discount": 0.07},
            [1.0, 0.42, 0.16],
            "helm", {"helm_style": "horned", "relief": RELIEF_CHITIN},
            {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "abyssal_slate"},
            EMI_PYRO_SCARLET, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_engineer_pyro_exo",
            "Khung Xương Giáp Tấm Địa Nhiệt",
            "+54 HP, +42 MP, +10 Giáp, +11% Sát thương, +6% Tốc đánh · Ngoại khung giáp tấm hợp kim đỏ dẫn dòng hỏa lực địa nhiệt (Trọn bộ: +24% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_pyro_exo",
            {"bonus_hp": 54, "bonus_mana": 42, "defense": 10, "dmg_bonus": 0.11, "haste_bonus": 0.06},
            [1.0, 0.42, 0.16],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_CHITIN},
            {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "abyssal_slate"},
            EMI_PYRO_SCARLET, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_pyro_exo",
            "Ủng Lướt Khung Xương Địa Nhiệt",
            "+30 HP, +7 Giáp, +15% Tốc chạy, +6% Tốc đánh · Ủng gắn cánh tản nhiệt phản lực lướt nhanh qua dòng nham thạch (Trọn bộ: +24% Sát thương & Giảm 5% Sát thương nhận).",
            "legs", "engineer_pyro_exo",
            {"bonus_hp": 30, "defense": 7, "move_bonus": 0.15, "haste_bonus": 0.06},
            [1.0, 0.42, 0.16],
            "greaves", {"greave_style": "stride", "relief": RELIEF_CHITIN},
            {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "abyssal_slate"},
            EMI_PYRO_SCARLET, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 04: engineer_cinder_mech (Tier 4 Flagship Phoenix Mech — 33 DEF)
        # Distinct Engineer Combo #4: crown + cloak + default
        # ======================================================================
        _armor_item(
            "helm_engineer_cinder_mech",
            "Vương Miện Cơ Khí Phượng Hoàng Tro",
            "+40 HP, +38 MP, +8 Giáp, +9% Chí mạng, +6% Tốc đánh · Vương miện vàng mặt trời khảm hồng ngọc điều khiển hệ thống hỏa pháo đỉnh cao (Trọn bộ: +26% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_cinder_mech",
            {"bonus_hp": 40, "bonus_mana": 38, "defense": 8, "crit_bonus": 0.09, "haste_bonus": 0.06},
            [1.0, 0.86, 0.34],
            "helm", {"helm_style": "crown", "relief": RELIEF_SCALES},
            {1: "solar_gold", 2: "blood_ruby", 3: "gold_core", 4: "obsidian"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=26.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_engineer_cinder_mech",
            "Áo Choàng Cơ Khí Phượng Hoàng Tro",
            "+58 HP, +48 MP, +11 Giáp, +12% Sát thương, +6% Chí mạng · Chiến giáp cơ khí cổ cao mạ vàng ròng cháy rực uy nghi phượng hoàng tái sinh (Trọn bộ: +26% Sát thương & Giảm 7% Sát thương nhận).",
            "body", "engineer_cinder_mech",
            {"bonus_hp": 58, "bonus_mana": 48, "defense": 11, "dmg_bonus": 0.12, "crit_bonus": 0.06},
            [1.0, 0.86, 0.34],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_SCALES},
            {1: "solar_gold", 2: "blood_ruby", 3: "gold_core", 4: "obsidian"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_cinder_mech",
            "Giáp Chân Cơ Khí Phượng Hoàng Tro",
            "+34 HP, +7 Giáp, +15% Tốc chạy, +6% Tốc đánh · Giáp chân cơ khí khắc vảy phượng hoàng vàng rực đạp tan tro tàn chiến địa (Trọn bộ: +26% Sát thương & +16% Tốc đánh).",
            "legs", "engineer_cinder_mech",
            {"bonus_hp": 34, "defense": 7, "move_bonus": 0.15, "haste_bonus": 0.06},
            [1.0, 0.86, 0.34],
            "greaves", {"greave_style": "default", "relief": RELIEF_SCALES},
            {1: "solar_gold", 2: "blood_ruby", 3: "gold_core", 4: "obsidian"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 05: hydra_magma_warrior (Tier 4 Melee — 32 DEF total)
        # ======================================================================
        _armor_item(
            "helm_hydra_magma_warrior",
            "Mũ Sừng Chiến Long Dung Nham",
            "+40 HP, +8 Giáp, +8% Sát thương, +5% Tốc đánh · Mũ sừng vảy rồng dung nham rực lửa bùng cháy ý chí chiến binh (Trọn bộ: +21% Sát thương Cận Chiến & +3 HP Hút máu).",
            "head", "hydra_magma_warrior",
            {"bonus_hp": 40, "defense": 8, "dmg_bonus": 0.08, "haste_bonus": 0.05},
            [1.0, 0.46, 0.14],
            "helm", {"helm_style": "horned", "relief": RELIEF_SCALES},
            {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "mahogany"},
            EMI_MAGMA_ORANGE, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_hydra_magma_warrior",
            "Chiến Giáp Vảy Mãng Xà Dung Nham",
            "+58 HP, +11 Giáp, +10% Sát thương, +2 HP Hút máu · Đại giáp vảy mãng xà nung chảy đốt thiêu mọi kẻ địch áp sát (Trọn bộ: +21% Sát thương & +3 HP Hút máu).",
            "body", "hydra_magma_warrior",
            {"bonus_hp": 58, "defense": 11, "dmg_bonus": 0.10, "lifesteal": 2},
            [1.0, 0.46, 0.14],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_SCALES},
            {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "mahogany"},
            EMI_MAGMA_ORANGE, held_style="heavy", icon_yaw_deg=-14.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_hydra_magma_warrior",
            "Ủng Giáp Chiến Long Dung Nham",
            "+32 HP, +7 Giáp, +12% Tốc chạy, +6% Sát thương · Ủng giáp nặng bọc vảy dung nham xung phong phá vỡ đội hình địch (Trọn bộ: +21% Sát thương & +13% Tốc đánh).",
            "legs", "hydra_magma_warrior",
            {"bonus_hp": 32, "defense": 7, "move_bonus": 0.12, "dmg_bonus": 0.06},
            [1.0, 0.46, 0.14],
            "greaves", {"greave_style": "plate", "relief": RELIEF_SCALES},
            {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "mahogany"},
            EMI_MAGMA_ORANGE, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 06: cinder_sharpshooter (Tier 3-4 Ranger — 27 DEF total)
        # ======================================================================
        _armor_item(
            "helm_cinder_sharpshooter",
            "Mũ Trùm Xạ Thủ Tro Tàn",
            "+28 HP, +7 Giáp, +10% Chí mạng, +6% Sát thương · Mũ trùm da chống cháy giúp xạ thủ ngắm bắn chuẩn xác xuyên màn tro bụi (Trọn bộ: +22% Sát thương Tầm Xa & +16% Chí mạng).",
            "head", "cinder_sharpshooter",
            {"bonus_hp": 28, "defense": 7, "crit_bonus": 0.10, "dmg_bonus": 0.06},
            [1.0, 0.62, 0.22],
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "leather_dark", 2: "copper", 3: "flame_core", 4: "granite_slate"},
            EMI_EMBER_COPPER, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "chest_cinder_sharpshooter",
            "Áo Choàng Xạ Thủ Tro Tàn",
            "+42 HP, +9 Giáp, +10% Sát thương, +8% Chí mạng · Áo choàng da nẹp đồng chống tia lửa bảo vệ xạ thủ trên sườn núi lửa (Trọn bộ: +22% Sát thương & +15% Tốc chạy).",
            "body", "cinder_sharpshooter",
            {"bonus_hp": 42, "defense": 9, "dmg_bonus": 0.10, "crit_bonus": 0.08},
            [1.0, 0.62, 0.22],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "leather_dark", 2: "copper", 3: "flame_core", 4: "granite_slate"},
            EMI_EMBER_COPPER, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_cinder_sharpshooter",
            "Ủng Lướt Xạ Thủ Tro Tàn",
            "+26 HP, +6 Giáp, +16% Tốc chạy, +6% Chí mạng · Ủng cánh đồng nhẹ nhàng di chuyển giữ cự ly bắn tỉa hoàn hảo (Trọn bộ: +22% Sát thương & +16% Chí mạng).",
            "legs", "cinder_sharpshooter",
            {"bonus_hp": 26, "defense": 6, "move_bonus": 0.16, "crit_bonus": 0.06},
            [1.0, 0.62, 0.22],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "leather_dark", 2: "copper", 3: "flame_core", 4: "granite_slate"},
            EMI_EMBER_COPPER, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 07: hellfire_pyromancer (Tier 3-4 Mage — 25 DEF total)
        # ======================================================================
        _armor_item(
            "helm_hellfire_pyromancer",
            "Vương Miện Đại Hỏa Pháp Sư",
            "+28 HP, +60 MP, +6 Giáp, -10% Hao Mana · Vương miện hồng ngọc địa ngục khuếch đại hỏa cầu lên mức hủy diệt (Trọn bộ: +25% Sát thương Phép & +13.0 MP/s).",
            "head", "hellfire_pyromancer",
            {"bonus_hp": 28, "bonus_mana": 60, "defense": 6, "mana_discount": 0.10},
            [1.0, 0.26, 0.28],
            "helm", {"helm_style": "crown", "relief": RELIEF_BROCADE},
            {1: "blood_ruby", 2: "gold", 3: "crimson_core", 4: "obsidian"},
            EMI_HELLFIRE_CRIMSON, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "chest_hellfire_pyromancer",
            "Pháp Bào Địa Ngục Hỏa Viêm",
            "+42 HP, +80 MP, +9 Giáp, +12% Sát thương, +6.5 MP/s · Pháp bào thêu chỉ vàng ròng dẫn truyền luồng địa hỏa vô tận (Trọn bộ: +25% Sát thương & -19% Hao Mana).",
            "body", "hellfire_pyromancer",
            {"bonus_hp": 42, "bonus_mana": 80, "defense": 9, "dmg_bonus": 0.12, "mp_regen": 6.5},
            [1.0, 0.26, 0.28],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "blood_ruby", 2: "gold", 3: "crimson_core", 4: "obsidian"},
            EMI_HELLFIRE_CRIMSON, held_style="heavy", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_hellfire_pyromancer",
            "Giáp Chân Đại Hỏa Pháp Sư",
            "+26 HP, +50 MP, +5 Giáp, +13% Tốc chạy, -8% Hao Mana · Giáp chân khắc cổ ngữ hỏa ngục duy trì dòng ma pháp không ngừng nghỉ (Trọn bộ: +25% Sát thương & +13.0 MP/s).",
            "legs", "hellfire_pyromancer",
            {"bonus_hp": 26, "bonus_mana": 50, "defense": 5, "move_bonus": 0.13, "mana_discount": 0.08},
            [1.0, 0.26, 0.28],
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "blood_ruby", 2: "gold", 3: "crimson_core", 4: "obsidian"},
            EMI_HELLFIRE_CRIMSON, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 08: ember_swarm_summoner (Tier 3-4 Summoner — 28 DEF total)
        # ======================================================================
        _armor_item(
            "helm_ember_swarm_summoner",
            "Mũ Sừng Triệu Hồi Bầy Hỏa Trùng",
            "+28 HP, +48 MP, +7 Giáp, +1 Ô Linh Thú, +9% Sát thương · Mũ sừng hổ phách phát tín hiệu dẫn đàn linh thú lửa (Trọn bộ: +24% Sát thương & +2 Ô Linh Thú).",
            "head", "ember_swarm_summoner",
            {"bonus_hp": 28, "bonus_mana": 48, "defense": 7, "summon_slots": 1, "dmg_bonus": 0.09},
            [1.0, 0.72, 0.20],
            "helm", {"helm_style": "horned", "relief": RELIEF_CHITIN},
            {1: "honey_amber", 2: "mahogany", 3: "flame_core", 4: "obsidian"},
            EMI_MOLTEN_AMBER, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_ember_swarm_summoner",
            "Giáp Tổ Lửa Bầy Hỏa Trùng",
            "+44 HP, +64 MP, +10 Giáp, +2 Ô Linh Thú, +12% Sát thương · Thân giáp tổ ong hổ phách nuôi dưỡng linh thú rực lửa (Trọn bộ: +2 Ô Linh Thú & +11.0 MP/s).",
            "body", "ember_swarm_summoner",
            {"bonus_hp": 44, "bonus_mana": 64, "defense": 10, "summon_slots": 2, "dmg_bonus": 0.12},
            [1.0, 0.72, 0.20],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_CHITIN},
            {1: "honey_amber", 2: "mahogany", 3: "flame_core", 4: "obsidian"},
            EMI_MOLTEN_AMBER, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_ember_swarm_summoner",
            "Giáp Chân Chỉ Huy Bầy Hỏa Trùng",
            "+26 HP, +42 MP, +6 Giáp, +1 Ô Linh Thú, +13% Tốc chạy · Giáp chân trợ lực đồng bộ bước tiến của cả bầy hỏa trùng (Trọn bộ: +24% Sát thương & +2 Ô Linh Thú).",
            "legs", "ember_swarm_summoner",
            {"bonus_hp": 26, "bonus_mana": 42, "defense": 6, "summon_slots": 1, "move_bonus": 0.13},
            [1.0, 0.72, 0.20],
            "greaves", {"greave_style": "servo", "relief": RELIEF_CHITIN},
            {1: "honey_amber", 2: "mahogany", 3: "flame_core", 4: "obsidian"},
            EMI_MOLTEN_AMBER, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 09: ashblade_rogue (Tier 3-4 Rogue — 26 DEF total)
        # ======================================================================
        _armor_item(
            "helm_ashblade_rogue",
            "Mũ Trùm Sát Thủ Lưỡi Tro",
            "+26 HP, +6 Giáp, +10% Chí mạng, -13% Hồi lướt · Mũ trùm thép xám tro viền đỏ thẫm ẩn thân tung đòn chí mạng (Trọn bộ: +23% Sát thương Ám Sát & +16% Chí mạng).",
            "head", "ashblade_rogue",
            {"bonus_hp": 26, "defense": 6, "crit_bonus": 0.10, "dash_cdr": 0.13},
            [1.0, 0.30, 0.36],
            "helm", {"helm_style": "hood", "relief": RELIEF_BONE_VEIN},
            {1: "iron", 2: "crimson_metal", 3: "crimson_core", 4: "granite_slate"},
            EMI_HELLFIRE_CRIMSON, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_ashblade_rogue",
            "Giáp Ám Sát Lưỡi Tro Tàn",
            "+38 HP, +9 Giáp, +10% Sát thương, +9% Chí mạng · Chiến giáp hắc thạch gọn nhẹ rạch gió không tiếng động (Trọn bộ: +23% Sát thương & +17% Tốc chạy).",
            "body", "ashblade_rogue",
            {"bonus_hp": 38, "defense": 9, "dmg_bonus": 0.10, "crit_bonus": 0.09},
            [1.0, 0.30, 0.36],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_BONE_VEIN},
            {1: "obsidian", 2: "crimson_metal", 3: "crimson_core", 4: "abyssal_slate"},
            EMI_HELLFIRE_CRIMSON, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_ashblade_rogue",
            "Ủng Lướt Bóng Lưỡi Tro",
            "+24 HP, +6 Giáp, +18% Tốc chạy, -15% Hồi lướt · Ủng cánh tro đỏ biến mất trong chớp mắt giữa làn khói nóng (Trọn bộ: +23% Sát thương & -20% Hồi lướt).",
            "legs", "ashblade_rogue",
            {"bonus_hp": 24, "defense": 6, "move_bonus": 0.18, "dash_cdr": 0.15},
            [1.0, 0.30, 0.36],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BONE_VEIN},
            {1: "obsidian", 2: "crimson_metal", 3: "crimson_core", 4: "abyssal_slate"},
            EMI_HELLFIRE_CRIMSON, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 10: solenne_phoenix_paladin (Tier 4 Tank Cap — 36 DEF, 0.14 DR)
        # ======================================================================
        _armor_item(
            "helm_solenne_phoenix_paladin",
            "Mũ Chiến Giáp Phượng Hoàng Solenne",
            "+44 HP, +9 Giáp, +2.4 HP/s · Mũ giáp thánh ngà trắng khảm vàng mặt trời biểu tượng bất tử của Thánh Kỵ Solenne (Trọn bộ: +7 Giáp, Giảm 9% Sát thương nhận & Phản đòn 45%).",
            "head", "solenne_phoenix_paladin",
            {"bonus_hp": 44, "defense": 9, "hp_regen": 2.4},
            [1.0, 0.90, 0.44],
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "chest_solenne_phoenix_paladin",
            "Đại Giáp Phượng Hoàng Solenne",
            "+66 HP, +12 Giáp, Phản đòn 22%, Giảm 5% Sát thương nhận · Đại giáp tấm bạch ngà khảm vàng phượng hoàng bất khuất trước biển lửa (Trọn bộ: +7 Giáp & +4.0 HP/s).",
            "body", "solenne_phoenix_paladin",
            {"bonus_hp": 66, "defense": 12, "thorns_pct": 0.22, "dmg_reduction": 0.05},
            [1.0, 0.90, 0.44],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_solenne_phoenix_paladin",
            "Ủng Giáp Phượng Hoàng Solenne",
            "+42 HP, +8 Giáp, +10% Tốc chạy, Phản đòn 16% · Ủng giáp pháo đài bạch kim viền vàng đứng vững trước mọi đợt xung kích (Trọn bộ: +7 Giáp & Phản đòn 45%).",
            "legs", "solenne_phoenix_paladin",
            {"bonus_hp": 42, "defense": 8, "move_bonus": 0.10, "thorns_pct": 0.16},
            [1.0, 0.90, 0.44],
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 11: volcanic_choir_bard (Tier 3-4 Bard — 24 DEF total)
        # ======================================================================
        _armor_item(
            "helm_volcanic_choir_bard",
            "Vương Miện Hợp Xướng Núi Lửa",
            "+26 HP, +38 MP, +6 Giáp, +8% Tốc đánh · Vương miện vàng hồng ngân vang tráng ca lửa cháy cổ vũ toàn đội (Trọn bộ: +20% Sát thương, +16% Tốc đánh & +16% Tốc chạy).",
            "head", "volcanic_choir_bard",
            {"bonus_hp": 26, "bonus_mana": 38, "defense": 6, "haste_bonus": 0.08},
            [1.0, 0.64, 0.56],
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "rose_gold", 2: "royal_velvet", 3: "gold_core", 4: "mahogany"},
            EMI_ROSE_EMBER, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=16.0,
        ),
        _armor_item(
            "chest_volcanic_choir_bard",
            "Lễ Phục Hợp Xướng Núi Lửa",
            "+36 HP, +54 MP, +8 Giáp, +9% Sát thương, +9% Tốc đánh · Lễ phục nhung tía viền vàng hồng vang vọng hợp âm rực lửa (Trọn bộ: +4.2 HP/s & +7.5 MP/s).",
            "body", "volcanic_choir_bard",
            {"bonus_hp": 36, "bonus_mana": 54, "defense": 8, "dmg_bonus": 0.09, "haste_bonus": 0.09},
            [1.0, 0.64, 0.56],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "rose_gold", 2: "royal_velvet", 3: "gold_core", 4: "mahogany"},
            EMI_ROSE_EMBER, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_volcanic_choir_bard",
            "Ủng Vũ Điệu Hợp Xướng Núi Lửa",
            "+24 HP, +34 MP, +5 Giáp, +15% Tốc chạy, +7% Tốc đánh · Ủng vũ điệu lướt nhẹ rải hoa lửa theo từng nhịp điệu rực cháy (Trọn bộ: +20% Sát thương & +16% Tốc đánh).",
            "legs", "volcanic_choir_bard",
            {"bonus_hp": 24, "bonus_mana": 34, "defense": 5, "move_bonus": 0.15, "haste_bonus": 0.07},
            [1.0, 0.64, 0.56],
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "rose_gold", 2: "royal_velvet", 3: "gold_core", 4: "mahogany"},
            EMI_ROSE_EMBER, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # SET 12: cinder_reaper (Tier 3-4 Reaper — 29 DEF total)
        # ======================================================================
        _armor_item(
            "helm_cinder_reaper",
            "Mũ Trùm Tử Thần Tro Tàn",
            "+32 HP, +7 Giáp, +8% Chí mạng, +7% Sát thương · Mũ trùm xương ngà viền cốt trắng ám khói địa ngục gieo rắc kinh hoàng (Trọn bộ: +24% Sát thương, +14% Chí mạng & +3 HP Hút máu).",
            "head", "cinder_reaper",
            {"bonus_hp": 32, "defense": 7, "crit_bonus": 0.08, "dmg_bonus": 0.07},
            [1.0, 0.28, 0.24],
            "helm", {"helm_style": "hood", "relief": RELIEF_BONE_VEIN},
            {1: "stone_grey", 2: "ivory_bone", 3: "crimson_core", 4: "obsidian"},
            EMI_SOUL_CINDER, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_reaper_cinder_hood,
        ),
        _armor_item(
            "chest_cinder_reaper",
            "Áo Giáp Lò Hồn Tro Tàn",
            "+48 HP, +10 Giáp, +10% Sát thương, +2 HP Hút máu · Giáp lò thiêu xương trắng hút cạn sinh lực kẻ địch thành ngọn lửa đỏ (Trọn bộ: +24% Sát thương & +3 HP Hút máu).",
            "body", "cinder_reaper",
            {"bonus_hp": 48, "defense": 10, "dmg_bonus": 0.10, "lifesteal": 2},
            [1.0, 0.28, 0.24],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN},
            {1: "reaper_cloak", 2: "ivory_bone", 3: "crimson_core", 4: "obsidian"},
            EMI_SOUL_CINDER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_cinder_reaper",
            "Giáp Chân Tử Thần Tro Tàn",
            "+28 HP, +6 Giáp, +14% Tốc chạy, +6% Tốc đánh · Giáp chân tử thần nạm cốt trắng lướt nhẹ qua biển lửa thiêu đốt (Trọn bộ: +24% Sát thương & +12% Tốc đánh).",
            "legs", "cinder_reaper",
            {"bonus_hp": 28, "defense": 6, "move_bonus": 0.14, "haste_bonus": 0.06},
            [1.0, 0.28, 0.24],
            "greaves", {"greave_style": "default", "relief": RELIEF_BONE_VEIN},
            {1: "reaper_cloak", 2: "ivory_bone", 3: "crimson_core", 4: "obsidian"},
            EMI_SOUL_CINDER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # 15 ENGINEER THERMAL-TECH ACCESSORIES & JETPACKS (#37 .. #51)
        # Strict turret_slots budget: AT MOST 3 accessories (+1 each):
        #   acc_magma_core_emblem (+1), acc_foundry_optic_visor (+1),
        #   acc_pyro_overclock_belt (+1).
        # Thermal Jetpacks (2): acc_magma_thruster_jetpack (T2),
        #   acc_cinder_phoenix_jetpack (T2).
        # ======================================================================
        _acc_item(
            "acc_magma_core_emblem",
            "Ấn Lõi Dung Nham",
            "Phụ kiện Kỹ Sư (Biểu tượng): +1 Ô Tháp Pháo, +17% Sát thương & +9% Tốc đánh nhờ ấn lõi dung nham áp suất cao!",
            {"turret_slots": 1, "dmg_bonus": 0.17, "haste_bonus": 0.09},
            [1.0, 0.56, 0.18],
            "emblem_ring", {"form": "medallion"},
            {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "obsidian"},
            EMI_MAGMA_ORANGE, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_magma_forge_seal,
        ),
        _acc_item(
            "acc_foundry_optic_visor",
            "Kính Nhiệt Lò Rèn",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +13% Sát thương & +11% Chí mạng nhờ kính hàn tầm nhiệt lò rèn địa ngục!",
            {"turret_slots": 1, "dmg_bonus": 0.13, "crit_bonus": 0.11},
            [1.0, 0.78, 0.24],
            "emblem_ring", {"form": "monocle"},
            {1: "dark_steel", 2: "copper", 3: "gold_core", 4: "obsidian"},
            EMI_MOLTEN_AMBER, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_foundry_thermal_visor,
        ),
        _acc_item(
            "acc_pyro_overclock_belt",
            "Đai Ép Xung Địa Nhiệt",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +15% Tốc đánh & +12% Sát thương khi tua-bin địa nhiệt kích xung cực đại!",
            {"turret_slots": 1, "haste_bonus": 0.15, "dmg_bonus": 0.12},
            [1.0, 0.42, 0.16],
            "emblem_ring", {"form": "medallion"},
            {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "abyssal_slate"},
            EMI_PYRO_SCARLET, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_pyro_overclock_belt,
        ),
        _acc_item(
            "acc_magma_thruster_jetpack",
            "Ba Lô Phản Lực Dung Nham",
            "Phụ kiện Bay Kỹ Sư (Bậc 2): Động cơ phản lực dung nham công suất lớn, Nhảy Đôi, +25% Tốc chạy, +10% Tốc đánh & +5 Giáp!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.25, "haste_bonus": 0.10, "defense": 5},
            [1.0, 0.54, 0.18],
            "wings", {"jetpack": True, "relief": RELIEF_VORONOI_BASALT},
            {1: "dark_steel", 2: "copper", 3: "flame_core", 4: "obsidian"},
            EMI_MAGMA_ORANGE, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_cinder_phoenix_jetpack",
            "Động Cơ Phản Lực Phượng Hoàng Tro",
            "Phụ kiện Bay Kỹ Sư (Bậc 2 Tế Đàn Cổ): Động cơ phản lực phượng hoàng vàng đỏ siêu tốc, Nhảy Đôi, +29% Tốc chạy, +12% Tốc đánh & +12% Sát thương!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.29, "haste_bonus": 0.12, "dmg_bonus": 0.12},
            [1.0, 0.86, 0.34],
            "wings", {"jetpack": True, "relief": RELIEF_FLUTED_ARMOR},
            {1: "solar_gold", 2: "crimson_metal", 3: "gold_core", 4: "obsidian"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_furnace_rangefinder_monocle",
            "Kính Đo Nhiệt Lò Nung",
            "Phụ kiện Kỹ Sư: +17% Chí mạng, +12% Sát thương & +7% Tốc đánh khóa chuẩn điểm yếu xuyên màn lửa!",
            {"crit_bonus": 0.17, "dmg_bonus": 0.12, "haste_bonus": 0.07},
            [1.0, 0.62, 0.22],
            "emblem_ring", {"form": "monocle"},
            {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "obsidian"},
            EMI_EMBER_COPPER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_thermal_manifold_harness",
            "Bộ Áp Nhiệt Hạch Đeo Hông",
            "Phụ kiện Kỹ Sư: +65 MP tối đa, +8.5 MP/s Hồi Mana, -18% Hao Mana & +8% Tốc đánh tái nạp năng lượng từ khí nóng!",
            {"bonus_mana": 65, "mp_regen": 8.5, "mana_discount": 0.18, "haste_bonus": 0.08},
            [1.0, 0.78, 0.24],
            "emblem_ring", {"form": "medallion"},
            {1: "copper", 2: "brass", 3: "gold_core", 4: "dark_steel"},
            EMI_MOLTEN_AMBER, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_thermal_manifold_harness,
        ),
        _acc_item(
            "acc_obsidian_bore_gauntlet",
            "Găng Khoan Hắc Diện Thạch",
            "Phụ kiện Kỹ Sư: +40% Sức đào khoáng sản, +13% Tốc đánh, +10% Tốc chạy & +7% Chí mạng xé toạc vỉa đá núi lửa!",
            {"mine_bonus": 0.40, "haste_bonus": 0.13, "move_bonus": 0.10, "crit_bonus": 0.07},
            [1.0, 0.48, 0.16],
            "emblem_ring", {"form": "medallion"},
            {1: "obsidian", 2: "copper", 3: "flame_core", 4: "dark_steel"},
            EMI_MAGMA_ORANGE, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_obsidian_forge_gauntlet,
        ),
        _acc_item(
            "acc_slag_anchor_spurs",
            "Bộ Móc Đạp Dung Nham Trợ Lực",
            "Phụ kiện Kỹ Sư: +22% Tốc chạy, -19% Hồi lướt, +28% Sức đào khoáng sản & +5 Giáp bám chắc sườn đá bazan!",
            {"move_bonus": 0.22, "dash_cdr": 0.19, "mine_bonus": 0.28, "defense": 5},
            [1.0, 0.56, 0.20],
            "emblem_ring", {"form": "boot"},
            {1: "granite_slate", 2: "bronze", 3: "flame_core", 4: "obsidian"},
            EMI_PYRO_SCARLET, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_slag_anchor_spurs,
        ),
        _acc_item(
            "acc_hellfire_rocket_boots",
            "Ủng Tên Lửa Lò Rèn Địa Ngục",
            "Phụ kiện Kỹ Sư: +25% Tốc chạy, Mở khóa Nhảy Đôi bằng đôi ống đẩy tên lửa, -20% Hồi lướt & +4 Giáp!",
            {"move_bonus": 0.25, "double_jump": 1, "dash_cdr": 0.20, "defense": 4},
            [1.0, 0.40, 0.18],
            "emblem_ring", {"form": "boot"},
            {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "obsidian"},
            EMI_PYRO_SCARLET, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_hellfire_rocket_boot,
        ),
        _acc_item(
            "acc_obsidian_ram_buckler",
            "Khiên Húc Hắc Diện Thạch",
            "Phụ kiện Kỹ Sư: +7 Giáp, -22% Hồi lướt, Giảm 5% Sát thương nhận & húc văng kẻ địch gây 46 Sát thương!",
            {"defense": 7, "dash_bash": 46, "dash_cdr": 0.22, "dmg_reduction": 0.05},
            [1.0, 0.52, 0.18],
            "shield_acc", {"shape": "buckler", "relief": RELIEF_VORONOI_BASALT},
            {1: "obsidian", 2: "copper", 3: "flame_core", 4: "dark_steel"},
            EMI_MAGMA_ORANGE, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_foundry_bulwark_aegis",
            "Đại Khiên Thành Lũy Lò Rèn",
            "Phụ kiện Phòng Thủ Kỹ Sư: +9 Giáp, +55 HP, Giảm 8% Sát thương nhận & Phản đòn 28% mảnh thép rực cháy!",
            {"defense": 9, "bonus_hp": 55, "dmg_reduction": 0.08, "thorns_pct": 0.28},
            [1.0, 0.82, 0.28],
            "shield_acc", {"shape": "aegis", "relief": RELIEF_FLUTED_ARMOR},
            {1: "dark_steel", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_magma_vent_pauldron",
            "Giáp Vai Xả Nhiệt Dung Nham",
            "Phụ kiện Kỹ Sư: +7 Giáp, +60 HP, hồi +3.4 HP/s & Giảm 6% Sát thương nhận nhờ cặp ống xả nhiệt giảm chấn!",
            {"defense": 7, "bonus_hp": 60, "hp_regen": 3.4, "dmg_reduction": 0.06},
            [1.0, 0.56, 0.18],
            "shield_acc", {"shape": "heater"},
            {1: "terracotta_brick", 2: "bronze", 3: "flame_core", 4: "obsidian"},
            EMI_MAGMA_ORANGE, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_magma_vent_pauldron,
        ),
        _acc_item(
            "acc_cinder_siphon_bracer",
            "Vòng Tay Hút Nhiệt Tro Tàn",
            "Phụ kiện Kỹ Sư: +14% Sát thương, +3 HP Hút máu, +11% Tốc đánh & hồi +2.2 HP/s hấp thụ nhiệt năng đối thủ!",
            {"dmg_bonus": 0.14, "lifesteal": 3, "haste_bonus": 0.11, "hp_regen": 2.2},
            [1.0, 0.30, 0.36],
            "emblem_ring", {"form": "medallion"},
            {1: "blood_ruby", 2: "solar_gold", 3: "crimson_core", 4: "obsidian"},
            EMI_HELLFIRE_CRIMSON, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_cinder_siphon_bracer,
        ),
        _acc_item(
            "acc_pyro_regulator_ring",
            "Nhẫn Điều Áp Địa Nhiệt",
            "Phụ kiện Kỹ Sư: +15% Tốc đánh, +7.0 MP/s Hồi Mana, hồi +2.5 HP/s & -13% Hao Mana ổn định lò nhiệt cá nhân!",
            {"haste_bonus": 0.15, "mp_regen": 7.0, "hp_regen": 2.5, "mana_discount": 0.13},
            [1.0, 0.68, 0.22],
            "emblem_ring", {"form": "ring"},
            {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "obsidian"},
            EMI_MOLTEN_AMBER, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=16.0, icon_tilt_deg=-16.0,
        ),

        # ======================================================================
        # 15 MULTI-CLASS MAGMA / HELLFIRE / PHOENIX ACCESSORIES & WINGS (#52..#66)
        # Covers ALL 10 non-Engineer classes (incl. alchemist & chronomancer)
        # + 3 Molten Utility/Ward/Auto-Mana + 2x Soaring Molten/Phoenix Wings (T2)
        # ======================================================================
        _acc_item(
            "acc_hydra_magma_crest",
            "Huy Hiệu Chiến Long Dung Nham",
            "Phụ kiện Chiến Binh: +17% Sát thương, +3 HP Hút máu cận chiến, +10% Tốc đánh & +5 Giáp rực lửa chiến thần!",
            {"dmg_bonus": 0.17, "lifesteal": 3, "haste_bonus": 0.10, "defense": 5},
            [1.0, 0.44, 0.16],
            "emblem_ring", {"form": "medallion"},
            {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "mahogany"},
            EMI_MAGMA_ORANGE, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_hydra_fang_warbadge,
        ),
        _acc_item(
            "acc_cinder_hawkeye_monocle",
            "Ống Ngắm Ưng Lửa Tro Tàn",
            "Phụ kiện Xạ Thủ: +18% Chí mạng, +14% Sát thương tầm xa & +10% Tốc chạy ngắm chuẩn xuyên màn khói núi lửa!",
            {"crit_bonus": 0.18, "dmg_bonus": 0.14, "move_bonus": 0.10},
            [0.44, 1.0, 0.48],
            "emblem_ring", {"form": "monocle"},
            {1: "mahogany", 2: "solar_gold", 3: "lime_core", 4: "dark_steel"},
            EMI_HAWKEYE_EMERALD, held_style="carry", icon_yaw_deg=-36.0, icon_pitch_deg=11.0, icon_tilt_deg=10.0,
            build_fn=_sculpt_hawkeye_sniper_scope,
        ),
        _acc_item(
            "acc_hellfire_pyro_ring",
            "Nhẫn Đại Hỏa Ngục Viêm",
            "Phụ kiện Pháp Sư: +65 MP tối đa, -19% Hao Mana, +8.5 MP/s Hồi Mana & +12% Sát thương phép địa hỏa!",
            {"bonus_mana": 65, "mana_discount": 0.19, "mp_regen": 8.5, "dmg_bonus": 0.12},
            [1.0, 0.26, 0.28],
            "emblem_ring", {"form": "ring"},
            {1: "blood_ruby", 2: "solar_gold", 3: "crimson_core", 4: "obsidian"},
            EMI_HELLFIRE_CRIMSON, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=12.0, icon_tilt_deg=10.0,
            build_fn=_sculpt_hellfire_crown_ring,
        ),
        _acc_item(
            "acc_ember_hive_brooch",
            "Trâm Cài Tổ Bầy Hỏa Trùng",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +16% Sát thương triệu hồi & +6.5 MP/s Hồi Mana dẫn dắt bầy linh thú lửa!",
            {"summon_slots": 2, "dmg_bonus": 0.16, "mp_regen": 6.5},
            [1.0, 0.72, 0.20],
            "emblem_ring", {"form": "medallion"},
            {1: "honey_amber", 2: "solar_gold", 3: "flame_core", 4: "mahogany"},
            EMI_MOLTEN_AMBER, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_ember_hive_brooch,
        ),
        _acc_item(
            "acc_ashblade_shadow_watch",
            "Đồng Hồ Ảnh Tro Ám Sát",
            "Phụ kiện Sát Thủ: +16% Chí mạng, -26% Hồi lướt [Shift] & +16% Tốc chạy đoạt mạng trong màn tro bụi!",
            {"crit_bonus": 0.16, "dash_cdr": 0.26, "move_bonus": 0.16},
            [1.0, 0.30, 0.36],
            "emblem_ring", {"form": "watch"},
            {1: "obsidian", 2: "crimson_metal", 3: "crimson_core", 4: "abyssal_slate"},
            EMI_HELLFIRE_CRIMSON, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_solenne_phoenix_kite",
            "Khiên Thánh Phượng Hoàng Solenne",
            "Phụ kiện Thánh Kỵ Sĩ: +9 Giáp, +55 HP, Phản đòn 36% & Giảm 8% Sát thương nhận dưới ánh quang phượng hoàng!",
            {"defense": 9, "bonus_hp": 55, "thorns_pct": 0.36, "dmg_reduction": 0.08},
            [1.0, 0.90, 0.44],
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_volcanic_choir_torc",
            "Vòng Chuông Hợp Xướng Núi Lửa",
            "Phụ kiện Nhạc Sư: +17% Tốc đánh, +14% Sát thương, +13% Tốc chạy & hồi +2.8 HP/s theo tiếng chuông lửa thiêng!",
            {"haste_bonus": 0.17, "dmg_bonus": 0.14, "move_bonus": 0.13, "hp_regen": 2.8},
            [1.0, 0.64, 0.56],
            "emblem_ring", {"form": "medallion"},
            {1: "rose_gold", 2: "royal_velvet", 3: "gold_core", 4: "mahogany"},
            EMI_ROSE_EMBER, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_volcanic_choir_torc,
        ),
        _acc_item(
            "acc_hellfire_alembic_belt",
            "Đai Chưng Cất Nhiệt Hạch",
            "Phụ kiện Giả Kim Sư: +38% Hiệu lực Bình Thuốc, hồi +3.8 HP/s, +13% Sát thương & +8% Tốc đánh từ bầu chưng lưu huỳnh!",
            {"potion_boost": 0.38, "hp_regen": 3.8, "dmg_bonus": 0.13, "haste_bonus": 0.08},
            [0.86, 1.0, 0.34],
            "emblem_ring", {"form": "medallion"},
            {1: "copper", 2: "brass", 3: "lime_core", 4: "obsidian"},
            EMI_BRIMSTONE_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_hellfire_alembic_belt,
        ),
        _acc_item(
            "acc_cinder_reaper_signet",
            "Nhẫn Đoạt Hồn Tro Tàn",
            "Phụ kiện Tử Thần: +17% Sát thương, +13% Chí mạng, +3 HP Hút máu & +9% Tốc đánh thiêu rụi linh hồn kẻ thù!",
            {"dmg_bonus": 0.17, "crit_bonus": 0.13, "lifesteal": 3, "haste_bonus": 0.09},
            [1.0, 0.28, 0.24],
            "emblem_ring", {"form": "ring"},
            {1: "reaper_cloak", 2: "ivory_bone", 3: "crimson_core", 4: "obsidian"},
            EMI_SOUL_CINDER, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_cinder_skull_signet,
        ),
        _acc_item(
            "acc_magma_hourglass_pendant",
            "Mặt Dây Đồng Hồ Cát Dung Nham",
            "Phụ kiện Thời Không: +16% Tốc đánh, -16% Hao Mana, -23% Hồi lướt & +50 MP tối đa điều khiển dòng chảy nham thạch!",
            {"haste_bonus": 0.16, "mana_discount": 0.16, "dash_cdr": 0.23, "bonus_mana": 50},
            [1.0, 0.80, 0.26],
            "emblem_ring", {"form": "watch"},
            {1: "bronze", 2: "solar_gold", 3: "gold_core", 4: "obsidian"},
            EMI_MOLTEN_AMBER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_magma_hourglass_pendant,
        ),
        _acc_item(
            "acc_volcanic_stride_boots",
            "Ủng Bứt Tốc Mạch Dung Nham",
            "Phụ kiện Cơ Động: +23% Tốc chạy, -24% Hồi lướt, +5 Giáp & húc văng kẻ địch gây 38 Sát thương nổ nhiệt!",
            {"move_bonus": 0.23, "dash_cdr": 0.24, "dash_bash": 38, "defense": 5},
            [1.0, 0.62, 0.20],
            "emblem_ring", {"form": "boot"},
            {1: "terracotta_brick", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            EMI_MOLTEN_AMBER, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_obsidian_mirror_heater",
            "Khiên Hắc Thạch Phản Hỏa",
            "Phụ kiện Hộ Vệ: +8 Giáp, +45 HP, Phản đòn 32% & hồi +3.0 HP/s nhờ mặt gương hắc diện thạch tôi lửa!",
            {"defense": 8, "bonus_hp": 45, "thorns_pct": 0.32, "hp_regen": 3.0},
            [1.0, 0.44, 0.18],
            "shield_acc", {"shape": "heater", "relief": RELIEF_SCALES},
            {1: "obsidian", 2: "bronze", 3: "flame_core", 4: "crimson_metal"},
            EMI_PYRO_SCARLET, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_furnace_mana_crucible",
            "Lò Hút Ma Lực Địa Ngục",
            "Phụ kiện Pháp Lực: +65 MP tối đa, -18% Hao Mana, +7.0 MP/s Hồi Mana & Tự động uống Bình Mana khi cạn MP!",
            {"bonus_mana": 65, "auto_mana": 1, "mana_discount": 0.18, "mp_regen": 7.0},
            [1.0, 0.30, 0.38],
            "emblem_ring", {"form": "medallion"},
            {1: "obsidian", 2: "solar_gold", 3: "crimson_core", 4: "dark_steel"},
            EMI_HELLFIRE_CRIMSON, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_furnace_mana_crucible,
        ),
        _acc_item(
            "acc_molten_ember_wings",
            "Đôi Cánh Dung Nham Rực Cháy",
            "Phụ kiện Bay Đa Hệ (Bậc 2): Đôi cánh lông lửa dung nham vươn cao, Nhảy Đôi, +26% Tốc chạy, +12% Chí mạng & -16% Hồi lướt!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.26, "crit_bonus": 0.12, "dash_cdr": 0.16},
            [1.0, 0.48, 0.16],
            "wings", {"jetpack": False},
            {1: "flame_orange", 2: "bronze", 3: "flame_core", 4: "obsidian"},
            EMI_MAGMA_ORANGE, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_solenne_phoenix_wings",
            "Đôi Cánh Phượng Hoàng Solenne",
            "Phụ kiện Bay Đa Hệ (Bậc 2 Tế Đàn Cổ): Đôi cánh phượng hoàng bạch ngà mạ vàng rực rỡ, Nhảy Đôi, +30% Tốc chạy, +13% Sát thương, +12% Chí mạng & -19% Hồi lướt!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.30, "dmg_bonus": 0.13, "crit_bonus": 0.12, "dash_cdr": 0.19},
            [1.0, 0.90, 0.44],
            "wings", {"jetpack": False},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
            EMI_PHOENIX_GOLD, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
        ),
    ]

    # ==========================================================================
    # 66 CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS)
    # Allowed ingredients ONLY: existing GameData items + 8 Batch 04 Part C materials
    #   (mat_magma_ingot, mat_cinder_core, mat_thermal_valve,
    #    mat_obsidian_plate, mat_pyro_capacitor, mat_furnace_lens,
    #    mat_hellfire_servo, mat_volcanic_circuit)
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_magma
        _recipe("helm_engineer_magma", "station_workbench", {"mat_magma_ingot": 4, "mat_thermal_valve": 2, "mat_furnace_lens": 2}),
        _recipe("chest_engineer_magma", "station_furnace", {"mat_magma_ingot": 6, "mat_thermal_valve": 3, "mat_pyro_capacitor": 2}),
        _recipe("greaves_engineer_magma", "station_workbench", {"mat_magma_ingot": 5, "mat_hellfire_servo": 2, "mat_thermal_valve": 1}),

        # Set 02: engineer_foundry
        _recipe("helm_engineer_foundry", "station_furnace", {"mat_cinder_core": 4, "mat_magma_ingot": 4, "mat_obsidian_plate": 2}),
        _recipe("chest_engineer_foundry", "station_furnace", {"mat_cinder_core": 6, "mat_obsidian_plate": 4, "mat_thermal_valve": 3}),
        _recipe("greaves_engineer_foundry", "station_furnace", {"mat_cinder_core": 5, "mat_obsidian_plate": 3, "mat_hellfire_servo": 2}),

        # Set 03: engineer_pyro_exo
        _recipe("helm_engineer_pyro_exo", "station_altar", {"mat_furnace_lens": 4, "mat_volcanic_circuit": 2, "mat_pyro_capacitor": 2}),
        _recipe("chest_engineer_pyro_exo", "station_altar", {"mat_obsidian_plate": 5, "mat_volcanic_circuit": 3, "mat_cinder_core": 4}),
        _recipe("greaves_engineer_pyro_exo", "station_altar", {"mat_obsidian_plate": 4, "mat_volcanic_circuit": 2, "mat_hellfire_servo": 3}),

        # Set 04: engineer_cinder_mech
        _recipe("helm_engineer_cinder_mech", "station_altar", {"mat_volcanic_circuit": 3, "mat_obsidian_plate": 4, "mat_furnace_lens": 3}),
        _recipe("chest_engineer_cinder_mech", "station_altar", {"mat_volcanic_circuit": 5, "mat_obsidian_plate": 6, "mat_pyro_capacitor": 4}),
        _recipe("greaves_engineer_cinder_mech", "station_altar", {"mat_volcanic_circuit": 4, "mat_obsidian_plate": 4, "mat_hellfire_servo": 4}),

        # Set 05: hydra_magma_warrior
        _recipe("helm_hydra_magma_warrior", "station_furnace", {"mat_magma_ingot": 5, "mat_obsidian_plate": 3, "item_bar_iron": 6}),
        _recipe("chest_hydra_magma_warrior", "station_furnace", {"mat_magma_ingot": 7, "mat_obsidian_plate": 5, "mat_cinder_core": 3}),
        _recipe("greaves_hydra_magma_warrior", "station_furnace", {"mat_magma_ingot": 6, "mat_obsidian_plate": 3, "mat_hellfire_servo": 2}),

        # Set 06: cinder_sharpshooter
        _recipe("helm_cinder_sharpshooter", "station_workbench", {"mat_furnace_lens": 4, "mat_magma_ingot": 4, "item_bar_copper": 4}),
        _recipe("chest_cinder_sharpshooter", "station_workbench", {"mat_furnace_lens": 5, "mat_magma_ingot": 6, "mat_cinder_core": 2}),
        _recipe("greaves_cinder_sharpshooter", "station_workbench", {"mat_furnace_lens": 4, "mat_magma_ingot": 5, "mat_hellfire_servo": 2}),

        # Set 07: hellfire_pyromancer
        _recipe("helm_hellfire_pyromancer", "station_altar", {"mat_cinder_core": 4, "mat_furnace_lens": 3, "item_bar_aether": 4}),
        _recipe("chest_hellfire_pyromancer", "station_altar", {"mat_cinder_core": 6, "mat_volcanic_circuit": 3, "item_bar_aether": 5}),
        _recipe("greaves_hellfire_pyromancer", "station_altar", {"mat_cinder_core": 4, "mat_pyro_capacitor": 3, "item_bar_aether": 4}),

        # Set 08: ember_swarm_summoner
        _recipe("helm_ember_swarm_summoner", "station_altar", {"mat_cinder_core": 4, "mat_volcanic_circuit": 2, "item_crystal_aether": 4}),
        _recipe("chest_ember_swarm_summoner", "station_altar", {"mat_cinder_core": 5, "mat_volcanic_circuit": 4, "mat_pyro_capacitor": 3}),
        _recipe("greaves_ember_swarm_summoner", "station_altar", {"mat_cinder_core": 4, "mat_hellfire_servo": 3, "mat_magma_ingot": 4}),

        # Set 09: ashblade_rogue
        _recipe("helm_ashblade_rogue", "station_workbench", {"mat_cinder_core": 4, "mat_furnace_lens": 2, "mat_obsidian_plate": 3}),
        _recipe("chest_ashblade_rogue", "station_altar", {"mat_cinder_core": 6, "mat_obsidian_plate": 4, "mat_volcanic_circuit": 2}),
        _recipe("greaves_ashblade_rogue", "station_workbench", {"mat_cinder_core": 5, "mat_hellfire_servo": 2, "mat_obsidian_plate": 3}),

        # Set 10: solenne_phoenix_paladin
        _recipe("helm_solenne_phoenix_paladin", "station_altar", {"mat_obsidian_plate": 5, "mat_cinder_core": 4, "item_shard_solar": 3}),
        _recipe("chest_solenne_phoenix_paladin", "station_altar", {"mat_obsidian_plate": 7, "mat_cinder_core": 5, "item_shard_solar": 4}),
        _recipe("greaves_solenne_phoenix_paladin", "station_altar", {"mat_obsidian_plate": 5, "mat_magma_ingot": 6, "item_shard_solar": 3}),

        # Set 11: volcanic_choir_bard
        _recipe("helm_volcanic_choir_bard", "station_workbench", {"mat_cinder_core": 3, "mat_furnace_lens": 3, "mat_thermal_valve": 2}),
        _recipe("chest_volcanic_choir_bard", "station_workbench", {"mat_cinder_core": 5, "mat_furnace_lens": 4, "mat_pyro_capacitor": 2}),
        _recipe("greaves_volcanic_choir_bard", "station_workbench", {"mat_cinder_core": 4, "mat_hellfire_servo": 2, "mat_magma_ingot": 4}),

        # Set 12: cinder_reaper
        _recipe("helm_cinder_reaper", "station_altar", {"mat_cinder_core": 4, "mat_obsidian_plate": 3, "item_soul_ectoplasm": 5}),
        _recipe("chest_cinder_reaper", "station_altar", {"mat_cinder_core": 6, "mat_obsidian_plate": 4, "item_soul_ectoplasm": 7}),
        _recipe("greaves_cinder_reaper", "station_furnace", {"mat_cinder_core": 4, "mat_obsidian_plate": 3, "item_soul_ectoplasm": 5}),

        # 15 Engineer Thermal-Tech Accessories & Jetpacks
        _recipe("acc_magma_core_emblem", "station_workbench", {"mat_magma_ingot": 5, "mat_cinder_core": 4, "mat_pyro_capacitor": 2}),
        _recipe("acc_foundry_optic_visor", "station_altar", {"mat_furnace_lens": 4, "mat_volcanic_circuit": 3, "mat_magma_ingot": 4}),
        _recipe("acc_pyro_overclock_belt", "station_altar", {"mat_obsidian_plate": 4, "mat_pyro_capacitor": 4, "mat_volcanic_circuit": 2}),
        _recipe("acc_magma_thruster_jetpack", "station_furnace", {"mat_magma_ingot": 6, "mat_thermal_valve": 4, "mat_pyro_capacitor": 3}),
        _recipe("acc_cinder_phoenix_jetpack", "station_altar", {"mat_volcanic_circuit": 4, "mat_furnace_lens": 4, "mat_pyro_capacitor": 4, "item_shard_solar": 3}),
        _recipe("acc_furnace_rangefinder_monocle", "station_workbench", {"mat_furnace_lens": 4, "mat_cinder_core": 3, "mat_magma_ingot": 3}),
        _recipe("acc_thermal_manifold_harness", "station_furnace", {"mat_thermal_valve": 4, "mat_pyro_capacitor": 3, "item_crystal_aether": 3}),
        _recipe("acc_obsidian_bore_gauntlet", "station_furnace", {"mat_obsidian_plate": 4, "mat_hellfire_servo": 3, "mat_cinder_core": 3}),
        _recipe("acc_slag_anchor_spurs", "station_workbench", {"mat_obsidian_plate": 4, "mat_hellfire_servo": 3, "mat_magma_ingot": 4}),
        _recipe("acc_hellfire_rocket_boots", "station_furnace", {"mat_magma_ingot": 5, "mat_hellfire_servo": 3, "mat_thermal_valve": 2}),
        _recipe("acc_obsidian_ram_buckler", "station_workbench", {"mat_obsidian_plate": 4, "mat_cinder_core": 4, "mat_magma_ingot": 4}),
        _recipe("acc_foundry_bulwark_aegis", "station_altar", {"mat_obsidian_plate": 6, "mat_cinder_core": 4, "mat_boiler_plate": 3}),
        _recipe("acc_magma_vent_pauldron", "station_furnace", {"mat_obsidian_plate": 5, "mat_thermal_valve": 4, "item_bar_copper": 5}),
        _recipe("acc_cinder_siphon_bracer", "station_altar", {"mat_cinder_core": 4, "mat_volcanic_circuit": 3, "mat_pyro_capacitor": 3}),
        _recipe("acc_pyro_regulator_ring", "station_workbench", {"mat_thermal_valve": 3, "mat_pyro_capacitor": 3, "item_crystal_aether": 3}),

        # 15 Multi-Class Magma / Hellfire / Phoenix Accessories & Wings
        _recipe("acc_hydra_magma_crest", "station_furnace", {"mat_magma_ingot": 5, "mat_obsidian_plate": 3, "mat_cinder_core": 2, "item_bar_iron": 4}),
        _recipe("acc_cinder_hawkeye_monocle", "station_workbench", {"mat_furnace_lens": 4, "mat_hellfire_servo": 2, "mat_cinder_core": 3, "item_lens": 2}),
        _recipe("acc_hellfire_pyro_ring", "station_altar", {"mat_volcanic_circuit": 3, "mat_cinder_core": 4, "item_bar_aether": 4}),
        _recipe("acc_ember_hive_brooch", "station_altar", {"mat_cinder_core": 4, "mat_volcanic_circuit": 3, "item_crystal_aether": 4}),
        _recipe("acc_ashblade_shadow_watch", "station_workbench", {"mat_obsidian_plate": 4, "mat_furnace_lens": 2, "item_gear_chrono": 1}),
        _recipe("acc_solenne_phoenix_kite", "station_altar", {"mat_obsidian_plate": 6, "mat_cinder_core": 4, "item_shard_solar": 3}),
        _recipe("acc_volcanic_choir_torc", "station_workbench", {"mat_cinder_core": 4, "mat_furnace_lens": 3, "mat_thermal_valve": 2}),
        _recipe("acc_hellfire_alembic_belt", "station_workbench", {"mat_thermal_valve": 4, "mat_cinder_core": 3, "mat_sulfur_ash": 5}),
        _recipe("acc_cinder_reaper_signet", "station_altar", {"mat_cinder_core": 4, "mat_volcanic_circuit": 2, "item_soul_ectoplasm": 6}),
        _recipe("acc_magma_hourglass_pendant", "station_altar", {"mat_furnace_lens": 3, "mat_volcanic_circuit": 3, "item_gear_chrono": 2}),
        _recipe("acc_volcanic_stride_boots", "station_furnace", {"mat_magma_ingot": 5, "mat_hellfire_servo": 3, "mat_pyro_capacitor": 2}),
        _recipe("acc_obsidian_mirror_heater", "station_furnace", {"mat_obsidian_plate": 5, "mat_furnace_lens": 3, "mat_cinder_core": 3}),
        _recipe("acc_furnace_mana_crucible", "station_altar", {"mat_pyro_capacitor": 4, "mat_cinder_core": 4, "item_crystal_aether": 4}),
        _recipe("acc_molten_ember_wings", "station_furnace", {"mat_cinder_core": 5, "mat_magma_ingot": 5, "mat_pyro_capacitor": 3}),
        _recipe("acc_solenne_phoenix_wings", "station_altar", {"mat_obsidian_plate": 5, "mat_volcanic_circuit": 4, "mat_furnace_lens": 4, "item_shard_solar": 4}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
