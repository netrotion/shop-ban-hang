"""Batch 03 Part B — Kỹ Sư Đông Lạnh & Băng Vĩnh Cửu Bắc Cực:
Armors, Exoskeletons, Wings & Equipment (66 Unique Items · 66 Recipes · 12 Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 crafting recipes using only existing GameData items & Batch 03 Part C shared materials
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
# BESPOKE 3D PIXEL-PBR ACCESSORY SCULPTORS (ZERO MATERIAL / POTION CLONES)
# ==============================================================================

def _sculpt_cryo_belt_overclocker(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Belted glacier overclock turbine buckle with lateral strap loops & frost radiator fins."""
    # Winged hexagonal armored belt plate + lateral strap D-loops
    sc.add_beveled_box((0.0, 12.6, -1.6), (19.0, 8.6, 3.8), 1.0, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-10.0, 10.0):
        sc.add_ring_torus((sx, 12.6, -1.4), 3.1, 1.0, M2, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Crossed frosted cryo-turbine stabilizer rings cradling the permafrost core
    sc.add_ring_torus((0.0, 12.8, 1.2), 7.2, 1.4, M1, 3, rot_mat=rot_x(24.0) @ rot_y(20.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 12.8, 1.2), 5.8, 1.1, M2, 4, rot_mat=rot_x(-28.0) @ rot_y(-24.0), n_seg=18, n_sides=6)
    # Central faceted glowing permafrost core gem + twin upward glacier heat-sink crystal fins
    sc.add_faceted_gem((0.0, 12.8, 2.3), (4.1, 4.5, 3.1), M3, 5, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 4.4, 17.2, 0.2), (sx * 0.42, 0.90, 0.08), 6.6, 1.8, M1, 6, n_sides=6)
        sc.sculpt_ellipsoid((sx * 7.2, 23.0, 0.7), (1.5, 1.5, 1.5), M3, 7)


def _sculpt_boreal_relay_visor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Insulated arctic tactical cryo-visor & aurora relay monocle with crystal telemetry spire."""
    # Wrap-around frosted tactical brow band (wearable headpiece silhouette)
    brow_pts = [(-10.4, 12.0, -3.0), (-6.4, 18.6, 1.2), (0.8, 19.6, 2.4), (8.4, 17.2, 0.4), (10.4, 12.6, -3.2)]
    sc.add_spline_tube(brow_pts, [1.5, 1.9, 2.1, 1.8, 1.4], [1.3, 1.6, 1.8, 1.5, 1.2], M2, 1, n_rings=18, n_sides=8)
    # Oversized hexagonal aurora optical lens on -X side
    sc.add_ring_torus((-2.8, 12.8, 2.4), 6.5, 1.7, M1, 2, n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.8, 12.8, 3.6), 5.0, 0.85, M2, 3, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-2.8, 12.8, 3.0), (4.8, 4.8, 2.0), M3, 4)
    # Side cryo-telemetry uplink housing + faceted aurora crystal antenna on +X side
    sc.add_beveled_box((6.4, 12.4, 1.2), (6.0, 7.4, 5.0), 0.9, M4, 5)
    sc.sculpt_capsule((6.4, 13.6, 3.2), (6.4, 13.6, 5.8), 1.9, 1.6, M2, 6, flat_caps=True)
    sc.sculpt_ellipsoid((6.4, 13.6, 6.2), (1.6, 1.6, 1.1), M3, 7)
    sc.add_crystal_prism((8.0, 16.0, 0.2), (0.16, 0.98, 0.0), 8.2, 1.6, M3, 8, n_sides=6)


def _sculpt_cryo_coolant_harness(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin-cylinder cryogenic coolant hip-harness with arched manifold yoke & frost radiator bar."""
    # Arched upper intake manifold bridge + central belt-clasp ring
    arch = [(-5.8, 18.2, 0.0), (-3.5, 22.2, 0.0), (0.0, 23.0, 0.0), (3.5, 22.2, 0.0), (5.8, 18.2, 0.0)]
    sc.add_spline_tube(arch, [1.7, 1.8, 2.0, 1.8, 1.7], [1.5, 1.6, 1.8, 1.6, 1.5], M2, 1, n_rings=16, n_sides=8)
    sc.add_ring_torus((0.0, 24.4, 0.0), 2.3, 0.85, M1, 2, n_seg=14, n_sides=6)
    # Twin parallel frosted coolant cylinders wrapped in stepped silver fin rings
    for idx, sx in enumerate((-5.6, 5.6)):
        sc.sculpt_capsule((sx, 7.0, 0.0), (sx, 18.2, 0.0), 3.3, 3.3, M3, 3 + idx, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        for ry in (8.8, 12.6, 16.4):
            sc.add_ring_torus((sx, ry, 0.0), 3.9, 0.88, M2, 5, rot_mat=rot_x(84.0) @ rot_z(10.0 if sx < 0 else -10.0), n_seg=16, n_sides=6)
        sc.sculpt_capsule((sx, 5.0, 0.0), (sx, 7.2, 0.0), 3.7, 3.7, M1, 6, flat_caps=True)
    # Lower horizontal cryo-radiator collector bar + downward icicle discharge prism
    sc.add_beveled_box((0.0, 5.2, 0.0), (15.4, 3.8, 6.2), 0.8, M1, 7, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 4.8, 0.0), (0.0, -1.0, 0.0), 3.8, 2.2, M3, 8, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 1.8), (2.8, 3.8, 2.2), M3, 9, n_sides=6)


def _sculpt_permafrost_drill_glove(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Articulated armored permafrost mining gauntlet with wide wrist cuff & knuckle ice-drill."""
    # Wide chunky armored forearm cuff + flared cuff rim rings (unmistakably a wearable gauntlet!)
    sc.sculpt_capsule((-2.2, 4.2, 0.0), (-0.8, 12.6, 0.0), 5.6, 5.0, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.2, 5.2, 0.0), 5.9, 1.25, M2, 2, rot_mat=rot_x(86.0) @ rot_z(-8.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-1.0, 12.2, 0.0), 5.4, 1.15, M2, 3, rot_mat=rot_x(86.0) @ rot_z(-8.0), n_seg=18, n_sides=6)
    # Chunky clenched armored fist block + protruding armored thumb on -X side
    sc.add_beveled_box((0.4, 16.4, 0.4), (10.2, 6.8, 6.8), 1.2, M1, 4, rot_mat=rot_z(-8.0), relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-4.8, 14.2, 1.8), (-7.8, 18.4, 2.2), 2.3, 1.8, M2, 5)
    # Armored knuckle bar + twin glowing permafrost seismic bore prongs mounted on fist crest
    sc.add_beveled_box((1.2, 19.6, 0.6), (9.4, 2.6, 5.4), 0.6, M2, 6, rot_mat=rot_z(-8.0))
    sc.add_crystal_prism((1.4, 20.2, 0.6), (0.14, 0.98, 0.05), 6.2, 2.8, M3, 7, n_sides=6)
    sc.add_crystal_prism((4.8, 19.2, 0.6), (0.42, 0.90, 0.05), 4.6, 1.8, M3, 8, n_sides=4)
    # Back-of-gauntlet glowing cryo-capacitor jewel
    sc.add_faceted_gem((-1.2, 9.2, 4.8), (2.6, 3.2, 1.8), M3, 9, n_sides=6)


def _sculpt_frost_valve_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored cryogenic shoulder pauldron with dual frost relief valves & front pressure dial."""
    # Domed upper layered shoulder armor shell + heavy lower lames
    sc.sculpt_ellipsoid((0.0, 13.6, 0.0), (9.4, 7.2, 7.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 8.2, 0.0), 8.6, 1.55, M2, 2, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((0.0, 5.2, 0.6), (14.4, 4.4, 5.4), 0.9, M4, 3, relief=RELIEF_VORONOI_BASALT)
    # Twin angled cryogenic exhaust valve chimneys on top crest
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 3.8, 18.8, -1.2), (sx * 5.8, 24.0, -1.8), 1.8, 1.4, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx * 5.1, 22.2, -1.6), 2.1, 0.68, M1, 5, rot_mat=rot_x(84.0) @ rot_z(-sx * 20.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 6.0, 24.6, -1.8), (1.7, 1.5, 1.7), M3, 6)
    # Front armored frost pressure gauge dial + glowing crystal core
    sc.add_ring_torus((0.0, 13.6, 6.8), 4.2, 1.15, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.6, 7.6), (3.1, 3.1, 1.8), M3, 8, n_sides=8)


def _sculpt_glacier_crampon_spurs(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ice-climber armored heel crampon rig with servo-anchor frame & triple ice fangs."""
    # Curved heavy steel ankle/heel horseshoe clamp
    clamp_pts = [(-9.0, 19.5, -1.2), (-8.4, 12.6, 0.6), (0.0, 10.6, 1.6), (8.4, 12.6, 0.6), (9.0, 19.5, -1.2)]
    sc.add_spline_tube(clamp_pts, [2.1, 2.4, 2.7, 2.4, 2.1], [1.8, 2.0, 2.2, 2.0, 1.8], M1, 1, n_rings=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Upper locking cross-strap & twin buckle clasps
    sc.sculpt_capsule((-8.8, 18.8, -0.8), (8.8, 18.8, -0.8), 1.55, 1.55, M2, 2)
    for sx in (-8.8, 8.8):
        sc.add_beveled_box((sx, 19.0, -0.6), (3.4, 3.8, 3.4), 0.6, M4, 3)
    # Triple bold downward ice-climbing crampon crystal fangs
    sc.add_crystal_prism((-5.8, 10.4, 1.0), (-0.25, -0.96, 0.12), 7.8, 2.0, M2, 4, n_sides=4)
    sc.add_crystal_prism((5.8, 10.4, 1.0), (0.25, -0.96, 0.12), 7.8, 2.0, M2, 5, n_sides=4)
    sc.add_crystal_prism((0.0, 9.8, 1.4), (0.0, -0.98, 0.15), 8.8, 2.4, M3, 6, n_sides=6)
    # Center cryo-servo stabilizer gyro ring & glowing hub
    sc.add_ring_torus((0.0, 15.2, 1.4), 4.2, 1.05, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 15.2, 2.2), (2.8, 2.8, 1.9), M3, 8, n_sides=6)


def _sculpt_aurora_prism_mantle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wearable arctic cloak brooch with sweeping crescent silver collar & crystal icicle tassels."""
    # Sweeping winged crescent mantle clasp bar
    wing_pts = [(-10.4, 19.6, -1.4), (-6.2, 15.0, 0.8), (0.0, 13.8, 1.6), (6.2, 15.0, 0.8), (10.4, 19.6, -1.4)]
    sc.add_spline_tube(wing_pts, [1.5, 2.2, 2.7, 2.2, 1.5], [1.2, 1.7, 2.0, 1.7, 1.2], M1, 1, n_rings=18, n_sides=8, relief=RELIEF_BROCADE)
    # Upper double-arch crest frame
    sc.add_ring_torus((0.0, 15.0, 1.6), 5.6, 1.25, M2, 2, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 15.0, 2.8), (3.8, 4.4, 2.2), M3, 3, n_sides=8)
    # Triple hanging tapered aurora crystal icicle pendants below the brooch
    sc.add_crystal_prism((0.0, 10.6, 1.2), (0.0, -1.0, 0.0), 8.8, 2.3, M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 5.2, 13.6, 0.8), (sx * 0.14, -0.99, 0.0), 7.6, 1.75, M2, 5, n_sides=6)
        sc.sculpt_ellipsoid((sx * 10.6, 20.0, -1.4), (1.9, 1.9, 1.5), M2, 6)


def _sculpt_cryo_flask_bandolier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wearable alchemist cryo-distiller belt harness with top clasp, caged core & twin frost nozzles."""
    # Heavy top belt-clasp buckle loop + reinforced mounting yoke
    sc.add_ring_torus((0.0, 22.6, 0.0), 3.3, 1.1, M2, 1, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 19.4, 0.0), (8.0, 3.0, 5.4), 0.65, M1, 2)
    # Central pressurized luminous cryo-catalyst chamber inside crossed brass-frost bands
    sc.sculpt_ellipsoid((0.0, 11.8, 0.0), (6.6, 6.6, 6.6), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 11.8, 0.0), 7.2, 1.35, M1, 4, rot_mat=rot_x(82.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 11.8, 0.0), 7.0, 1.2, M2, 5, rot_mat=rot_y(26.0), n_seg=20, n_sides=6)
    # Twin angled lateral cryo-vial condensers & frost nozzles (unmistakably wearable gear!)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.4, 10.6, 0.0), (sx * 11.2, 14.4, 0.0), 2.2, 1.6, M1, 6, flat_caps=True)
        sc.add_ring_torus((sx * 9.4, 13.0, 0.0), 2.3, 0.72, M2, 7, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx * 11.0, 14.2, 0.0), (sx * 0.78, 0.62, 0.0), 3.4, 1.5, M3, 8, n_sides=6)
    # Armored bottom regulator cap
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 5.8, 0.0), 3.2, 4.2, M4, 9, flat_caps=True)


def _sculpt_glacial_siphon_pack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Belted hexagonal permafrost mana-siphon core flanked by twin helical frost-silver arches."""
    # Upper belt-hook clasp + octagonal armored crown manifold
    sc.add_ring_torus((0.0, 23.6, 0.0), 2.8, 0.95, M2, 1, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 19.6, 0.0), (9.4, 3.4, 6.2), 0.8, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Central double-ended luminous sapphire permafrost crystal spire
    sc.add_crystal_prism((0.0, 12.6, 0.0), (0.0, 1.0, 0.0), 7.4, 4.1, M3, 3, n_sides=6)
    sc.add_crystal_prism((0.0, 12.6, 0.0), (0.0, -1.0, 0.0), 7.6, 4.1, M3, 4, n_sides=6)
    sc.add_ring_torus((0.0, 12.6, 0.0), 4.9, 1.05, M2, 5, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Twin sweeping external helical collector ribs flanking the crystal chamber
    for sx in (-1.0, 1.0):
        rib = [(sx * 4.4, 19.0, 0.0), (sx * 8.8, 15.2, 1.4), (sx * 8.6, 9.8, -1.4), (sx * 4.4, 5.6, 0.0)]
        sc.add_spline_tube(rib, [1.5, 1.7, 1.7, 1.5], [1.3, 1.5, 1.5, 1.3], M2, 6, n_rings=16, n_sides=8)
        sc.sculpt_ellipsoid((sx * 9.0, 12.6, 0.0), (1.9, 1.9, 1.9), M3, 7)
    # Armored collector foot base
    sc.add_beveled_box((0.0, 4.8, 0.0), (11.2, 3.6, 6.6), 0.8, M4, 8, relief=RELIEF_FLUTED_ARMOR)


def _sculpt_frost_carol_diadem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bardic sweeping silver-ice collar torc with triple hanging resonant crystal frost bells."""
    # Sweeping crescent silver collar torc arching upward at both scrolled tips
    torc_pts = [(-9.4, 20.0, -1.0), (-7.2, 13.8, 0.6), (0.0, 11.4, 1.6), (7.2, 13.8, 0.6), (9.4, 20.0, -1.0)]
    sc.add_spline_tube(torc_pts, [1.5, 2.1, 2.5, 2.1, 1.5], [1.3, 1.8, 2.1, 1.8, 1.3], M1, 1, n_rings=20, n_sides=8, relief=RELIEF_HARLEQUIN)
    # Twin ornate upper treble-scroll finials
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 9.4, 21.0, -1.0), 2.2, 0.85, M2, 2, n_seg=14, n_sides=6)
    # Central radiant aurora harmonic jewel mounted on torc apex
    sc.add_faceted_gem((0.0, 12.8, 3.2), (3.4, 3.8, 2.2), M3, 3, n_sides=8)
    # Triple hanging harmonic frost-chime bells with glowing crystal clappers
    for idx, (bx, by, blen) in enumerate([(-5.2, 11.8, 5.4), (0.0, 9.8, 6.4), (5.2, 11.8, 5.4)]):
        sc.sculpt_capsule((bx, by, 0.8), (bx, by - blen, 0.8), 1.45, 2.35, M2, 4 + idx, flat_caps=True)
        sc.sculpt_ellipsoid((bx, by - blen - 1.1, 0.8), (1.7, 1.7, 1.7), M3, 7 + idx)


def _sculpt_frost_berserker_axe_badge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horned crossed-axe frost-berserker war-badge with twin steel blades & blazing crimson heart."""
    # Twin crossed battle-axe hafts in X silhouette behind the central boss
    sc.sculpt_capsule((-8.0, 4.2, -1.0), (7.8, 20.6, -1.0), 1.5, 1.5, M4, 1)
    sc.sculpt_capsule((8.0, 4.2, -1.0), (-7.8, 20.6, -1.0), 1.5, 1.5, M4, 2)
    # Twin broad sweeping crescent silver axe blades + pommel caps
    for sx in (-1.0, 1.0):
        blade_pts = [
            (sx * 4.8, 21.4, -0.6),
            (sx * 10.4, 19.8, -0.4),
            (sx * 11.2, 14.8, -0.4),
            (sx * 6.8, 12.6, -0.6),
        ]
        sc.add_spline_tube(
            blade_pts, [2.1, 3.0, 2.8, 1.8], [1.3, 1.45, 1.35, 1.0],
            M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8,
        )
        sc.sculpt_ellipsoid((sx * 8.2, 4.0, -1.0), (2.1, 2.1, 1.9), M2, 4)
    # Heavy central armored berserker war-boss shield + golden ring collar
    sc.sculpt_ellipsoid((0.0, 12.4, 0.4), (5.8, 5.8, 2.8), M4, 5, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 12.4, 1.2), 5.6, 1.25, M2, 6, n_seg=18, n_sides=6)
    # Twin fierce curved berserker horns sweeping upward from the central boss
    for sx in (-1.0, 1.0):
        horn_pts = [(sx * 3.8, 16.4, 1.2), (sx * 7.6, 20.8, 1.6), (sx * 6.2, 24.8, 1.8)]
        sc.add_spline_tube(horn_pts, [2.0, 1.55, 0.72], [1.8, 1.35, 0.65], M2, 7, n_rings=12, n_sides=8)
    # Blazing faceted crimson war-rage core gem
    sc.add_faceted_gem((0.0, 12.4, 2.9), (3.8, 4.2, 2.4), M3, 8, n_sides=6)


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
) -> dict[str, Any]:
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "armor",
        "slot": slot,
        "armor_set": armor_set,
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": {
            "archetype": archetype,
            "params": params,
            "mats": mats,
            "emissive": emissive,
            "spec_mats": spec_mats if spec_mats is not None else {1, 2},
            "icon_yaw_deg": icon_yaw_deg,
            "icon_pitch_deg": icon_pitch_deg,
            "icon_tilt_deg": icon_tilt_deg,
            "icon_fill": icon_fill,
        },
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
    """Return Batch 03 Part B: 66 items, 66 recipes, 12 armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Tier 3 DEF 22..34)
    # DEF Totals (sum of 3 pieces + set bonus):
    #   Caster / Rogue / Bard / Alchemist (22..25):
    #     frost_carol_bard (22), icicle_assassin (23),
    #     aurora_archmage (24), cryo_alchemist (25)
    #   Engineer / Melee / Ranger / Summoner (25..30):
    #     engineer_cryo (25), blizzard_ranger (25), rime_swarm_summoner (26),
    #     engineer_permafrost (27), engineer_boreal (28),
    #     frost_berserker (29), engineer_glacier_exo (30)
    #   Tank Valkyrie Cap (34):
    #     skadi_valkyrie_paladin (34 DEF, total dmg_reduction 0.13 <= 0.13)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_cryo": {
            "title": "TRỌN BỘ KỸ SƯ ĐÔNG LẠNH",
            "desc": "+18% Sát thương · +1 Ô Tháp Pháo · +12% Tốc đánh · +5.0 MP/s & +5 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.18,
            "turret_slots": 1,
            "haste_bonus": 0.12,
            "mp_regen": 5.0,
            "defense": 5,
        },
        "engineer_permafrost": {
            "title": "TRỌN BỘ KỸ SƯ BĂNG VĨNH CỬU",
            "desc": "+20% Sát thương · +1 Ô Tháp Pháo · +11% Chí mạng · +12% Tốc đánh & +5 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.20,
            "turret_slots": 1,
            "crit_bonus": 0.11,
            "haste_bonus": 0.12,
            "defense": 5,
        },
        "engineer_boreal": {
            "title": "TRỌN BỘ KỸ SƯ CỰC QUANG BẮC CỰC",
            "desc": "+22% Sát thương · +2 Ô Tháp Pháo · +14% Tốc đánh · +6.5 MP/s & +5 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.22,
            "turret_slots": 2,
            "haste_bonus": 0.14,
            "mp_regen": 6.5,
            "defense": 5,
        },
        "engineer_glacier_exo": {
            "title": "TRỌN BỘ KHUNG XƯƠNG BĂNG GIÁP ĐỈNH CAO",
            "desc": "+25% Sát thương · +2 Ô Tháp Pháo · +15% Tốc đánh · +11% Chí mạng · +6 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.25,
            "turret_slots": 2,
            "haste_bonus": 0.15,
            "crit_bonus": 0.11,
            "defense": 6,
            "dmg_reduction": 0.07,
        },
        "frost_berserker": {
            "title": "TRỌN BỘ CUỒNG CHIẾN SĨ HÀN BĂNG",
            "desc": "+19% Sát thương Cận Chiến · +3 HP Hút máu · +12% Tốc đánh & +6 Giáp!",
            "class_id": "melee",
            "dmg_bonus": 0.19,
            "lifesteal": 3,
            "haste_bonus": 0.12,
            "defense": 6,
        },
        "blizzard_ranger": {
            "title": "TRỌN BỘ XẠ THỦ BÃO TUYẾT BẮC CỰC",
            "desc": "+20% Sát thương Tầm Xa · +15% Chí mạng · +14% Tốc chạy · +10% Tốc đánh & +5 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.20,
            "crit_bonus": 0.15,
            "move_bonus": 0.14,
            "haste_bonus": 0.10,
            "defense": 5,
        },
        "aurora_archmage": {
            "title": "TRỌN BỘ ĐẠI PHÁP SƯ CỰC QUANG",
            "desc": "+23% Sát thương Phép · +12.0 MP/s Hồi Mana · -18% Hao Mana · +11% Tốc đánh & +5 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.23,
            "mp_regen": 12.0,
            "mana_discount": 0.18,
            "haste_bonus": 0.11,
            "defense": 5,
        },
        "rime_swarm_summoner": {
            "title": "TRỌN BỘ TRIỆU HỒI BẦY SƯƠNG GIÁ",
            "desc": "+23% Sát thương Triệu Hồi · +2 Ô Linh Thú · +10.0 MP/s Hồi Mana · +10% Tốc chạy & +5 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.23,
            "summon_slots": 2,
            "mp_regen": 10.0,
            "move_bonus": 0.10,
            "defense": 5,
        },
        "icicle_assassin": {
            "title": "TRỌN BỘ SÁT THỦ MŨI BĂNG",
            "desc": "+21% Sát thương Ám Sát · +15% Chí mạng · +16% Tốc chạy · -18% Hồi lướt & +4 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.21,
            "crit_bonus": 0.15,
            "move_bonus": 0.16,
            "dash_cdr": 0.18,
            "defense": 4,
        },
        "skadi_valkyrie_paladin": {
            "title": "TRỌN BỘ NỮ THẦN CHIẾN GIÁP SKADI",
            "desc": "+6 Giáp · Giảm 8% Sát thương nhận · +3.5 HP/s · Phản đòn 42% & +14% Sát thương!",
            "class_id": "paladin",
            "defense": 6,
            "dmg_reduction": 0.08,
            "hp_regen": 3.5,
            "thorns_pct": 0.42,
            "dmg_bonus": 0.14,
        },
        "frost_carol_bard": {
            "title": "TRỌN BỘ NHẠC SƯ KHÚC CA BĂNG GIÁ",
            "desc": "+18% Sát thương · +15% Tốc đánh · +15% Tốc chạy · +4.0 HP/s · +7.0 MP/s & +4 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.18,
            "haste_bonus": 0.15,
            "move_bonus": 0.15,
            "hp_regen": 4.0,
            "mp_regen": 7.0,
            "defense": 4,
        },
        "cryo_alchemist": {
            "title": "TRỌN BỘ GIẢ KIM SƯ ĐÔNG LẠNH",
            "desc": "+20% Sát thương · +36% Hiệu lực Bình Thuốc · +4.0 HP/s · +10% Tốc đánh & +5 Giáp!",
            "class_id": "alchemist",
            "dmg_bonus": 0.20,
            "potion_boost": 0.36,
            "hp_regen": 4.0,
            "haste_bonus": 0.10,
            "defense": 5,
        },
    }

    # Selective HDR emissive presets (applied ONLY on focal ice/aurora cores M3)
    EMI_ICE_CYAN = {3: ((178, 250, 255), (54, 202, 248))}
    EMI_FROST_BLUE = {3: ((156, 226, 255), (48, 148, 250))}
    EMI_AURORA_MINT = {3: ((174, 255, 198), (58, 224, 138))}
    EMI_AURORA_VIOLET = {3: ((226, 162, 255), (154, 76, 240))}
    EMI_AURORA_PINK = {3: ((255, 158, 244), (212, 66, 196))}
    EMI_FROST_GOLD = {3: ((255, 242, 152), (240, 178, 48))}
    EMI_TEAL_FROST = {3: ((146, 248, 252), (46, 192, 224))}
    EMI_CRYO_EMERALD = {3: ((188, 255, 142), (76, 222, 64))}
    EMI_FROST_CRIMSON = {3: ((255, 134, 146), (226, 48, 78))}

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_cryo (Tier 3 Cryo Engineer — 25 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_cryo",
            "Mũ Kính Kỹ Sư Đông Lạnh",
            "+28 HP, +20 MP, +6 Giáp, +6% Tốc đánh · Mũ kính chống đóng băng lọc sương giá cực độ (Trọn bộ: +18% Sát thương, +1 Ô Tháp Pháo & +12% Tốc đánh).",
            "head", "engineer_cryo",
            {"bonus_hp": 28, "bonus_mana": 20, "defense": 6, "haste_bonus": 0.06},
            [0.42, 0.96, 1.0],
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_ICE_CYAN, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_engineer_cryo",
            "Giáp Lõi Lạnh Kỹ Sư Đông Lạnh",
            "+42 HP, +30 MP, +9 Giáp, +8% Sát thương · Khung giáp tích hợp lò trao đổi nhiệt siêu lạnh (Trọn bộ: +18% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_cryo",
            {"bonus_hp": 42, "bonus_mana": 30, "defense": 9, "dmg_bonus": 0.08},
            [0.42, 0.96, 1.0],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "starlight_blue"},
            EMI_ICE_CYAN, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_cryo",
            "Giáp Chân Trợ Lực Đông Lạnh",
            "+24 HP, +5 Giáp, +11% Tốc chạy, +5% Tốc đánh · Giáp chân thủy lực giữ nhiệt hoạt động bền bỉ giữa bão tuyết (Trọn bộ: +18% Sát thương & +5.0 MP/s).",
            "legs", "engineer_cryo",
            {"bonus_hp": 24, "defense": 5, "move_bonus": 0.11, "haste_bonus": 0.05},
            [0.42, 0.96, 1.0],
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_ICE_CYAN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 02: engineer_permafrost (Tier 3 Permafrost Engineer — 27 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_permafrost",
            "Mũ Kỵ Sĩ Băng Vĩnh Cửu",
            "+32 HP, +25 MP, +7 Giáp, +7% Chí mạng · Mũ giáp tinh thể băng vĩnh cửu khảm kính ngắm lạnh sâu (Trọn bộ: +20% Sát thương, +1 Ô Tháp Pháo & +11% Chí mạng).",
            "head", "engineer_permafrost",
            {"bonus_hp": 32, "bonus_mana": 25, "defense": 7, "crit_bonus": 0.07},
            [0.36, 0.86, 1.0],
            "helm", {"helm_style": "knight", "relief": RELIEF_VORONOI_BASALT},
            {1: "aether_cyan", 2: "paladin_ivory", 3: "cyan_core", 4: "starlight_blue"},
            EMI_FROST_BLUE, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "chest_engineer_permafrost",
            "Lò Giáp Tản Nhiệt Băng Vĩnh Cửu",
            "+46 HP, +35 MP, +9 Giáp, +9% Sát thương, +5% Chí mạng · Lò giáp ống xả khí nitơ lỏng siêu áp (Trọn bộ: +20% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_permafrost",
            {"bonus_hp": 46, "bonus_mana": 35, "defense": 9, "dmg_bonus": 0.09, "crit_bonus": 0.05},
            [0.36, 0.86, 1.0],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_VORONOI_BASALT},
            {1: "aether_cyan", 2: "paladin_ivory", 3: "cyan_core", 4: "chrono_navy"},
            EMI_FROST_BLUE, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_permafrost",
            "Ủng Giáp Băng Vĩnh Cửu",
            "+26 HP, +6 Giáp, +12% Tốc chạy, +5% Chí mạng · Ủng giáp tấm lạnh cứng bám chặt mặt băng dày (Trọn bộ: +20% Sát thương & +12% Tốc đánh).",
            "legs", "engineer_permafrost",
            {"bonus_hp": 26, "defense": 6, "move_bonus": 0.12, "crit_bonus": 0.05},
            [0.36, 0.86, 1.0],
            "greaves", {"greave_style": "plate", "relief": RELIEF_VORONOI_BASALT},
            {1: "aether_cyan", 2: "paladin_ivory", 3: "cyan_core", 4: "starlight_blue"},
            EMI_FROST_BLUE, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 03: engineer_boreal (Tier 3 Boreal Aurora Engineer — 28 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_boreal",
            "Vương Miện Cực Quang Bắc Cực",
            "+34 HP, +30 MP, +7 Giáp, +7% Tốc đánh, -7% Hao Mana · Vương miện tinh thể thu ánh cực quang vận hành tháp pháo (Trọn bộ: +22% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_boreal",
            {"bonus_hp": 34, "bonus_mana": 30, "defense": 7, "haste_bonus": 0.07, "mana_discount": 0.07},
            [0.44, 1.0, 0.72],
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "chrono_teal", 2: "gold", 3: "lime_core", 4: "aether_violet"},
            EMI_AURORA_MINT, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_engineer_boreal",
            "Áo Choàng Cực Quang Bắc Cực",
            "+48 HP, +40 MP, +10 Giáp, +10% Sát thương, +6% Tốc đánh · Áo giáp choàng phản chiếu dải lụa cực quang (Trọn bộ: +22% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_boreal",
            {"bonus_hp": 48, "bonus_mana": 40, "defense": 10, "dmg_bonus": 0.10, "haste_bonus": 0.06},
            [0.44, 1.0, 0.72],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "chrono_teal", 2: "gold", 3: "lime_core", 4: "aether_violet"},
            EMI_AURORA_MINT, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_boreal",
            "Ủng Lướt Cực Quang Bắc Cực",
            "+26 HP, +6 Giáp, +14% Tốc chạy, +5% Tốc đánh · Ủng cánh quang phổ trượt mượt trên luồng khí lạnh (Trọn bộ: +22% Sát thương & +6.5 MP/s).",
            "legs", "engineer_boreal",
            {"bonus_hp": 26, "defense": 6, "move_bonus": 0.14, "haste_bonus": 0.05},
            [0.44, 1.0, 0.72],
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "chrono_teal", 2: "gold", 3: "lime_core", 4: "aether_violet"},
            EMI_AURORA_MINT, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 04: engineer_glacier_exo (Tier 3 Flagship Exoskeleton — 30 DEF)
        # ======================================================================
        _armor_item(
            "helm_engineer_glacier_exo",
            "Mũ Sừng Khung Xương Băng Giáp",
            "+38 HP, +35 MP, +7 Giáp, +8% Chí mạng, +6% Tốc đánh · Mũ sừng hợp kim ti-tan hải quân khảm lõi cực quang đỉnh cao (Trọn bộ: +25% Sát thương, +2 Ô Tháp Pháo & Giảm 7% Sát thương nhận).",
            "head", "engineer_glacier_exo",
            {"bonus_hp": 38, "bonus_mana": 35, "defense": 7, "crit_bonus": 0.08, "haste_bonus": 0.06},
            [1.0, 0.42, 0.92],
            "helm", {"helm_style": "horned", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "solar_gold", 3: "magenta_core", 4: "silver"},
            EMI_AURORA_PINK, held_style="heavy", icon_yaw_deg=26.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_engineer_glacier_exo",
            "Khung Xương Lõi Băng Giáp Đỉnh Cao",
            "+54 HP, +45 MP, +10 Giáp, +11% Sát thương, +6% Chí mạng · Ngoại khung lò phản ứng hợp kim ti-tan viền vàng khảm lõi cực quang (Trọn bộ: +25% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_glacier_exo",
            {"bonus_hp": 54, "bonus_mana": 45, "defense": 10, "dmg_bonus": 0.11, "crit_bonus": 0.06},
            [1.0, 0.42, 0.92],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "solar_gold", 3: "magenta_core", 4: "silver"},
            EMI_AURORA_PINK, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_glacier_exo",
            "Chân Khung Xương Băng Giáp Đỉnh Cao",
            "+32 HP, +7 Giáp, +15% Tốc chạy, +6% Tốc đánh · Giáp chân tấm hợp kim ti-tan viền vàng bứt tốc vượt bão tuyết (Trọn bộ: +25% Sát thương & +15% Tốc đánh).",
            "legs", "engineer_glacier_exo",
            {"bonus_hp": 32, "defense": 7, "move_bonus": 0.15, "haste_bonus": 0.06},
            [1.0, 0.42, 0.92],
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "solar_gold", 3: "magenta_core", 4: "silver"},
            EMI_AURORA_PINK, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 05: frost_berserker (Tier 3 Melee — 29 DEF total)
        # ======================================================================
        _armor_item(
            "helm_frost_berserker",
            "Mũ Sừng Cuồng Chiến Hàn Băng",
            "+36 HP, +7 Giáp, +7% Sát thương, +5% Tốc đánh · Mũ sừng thép băng rèn cho chiến binh cuồng nộ Bắc Cực (Trọn bộ: +19% Sát thương Cận Chiến & +3 HP Hút máu).",
            "head", "frost_berserker",
            {"bonus_hp": 36, "defense": 7, "dmg_bonus": 0.07, "haste_bonus": 0.05},
            [0.42, 0.94, 1.0],
            "helm", {"helm_style": "horned", "relief": RELIEF_SCALES},
            {1: "hachiware_blue", 2: "silver", 3: "cyan_core", 4: "iron"},
            EMI_ICE_CYAN, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_frost_berserker",
            "Chiến Giáp Cuồng Chiến Hàn Băng",
            "+52 HP, +10 Giáp, +9% Sát thương, +2 HP Hút máu · Chiến giáp vảy băng dày đập tan phòng tuyến đối phương (Trọn bộ: +19% Sát thương & +3 HP Hút máu).",
            "body", "frost_berserker",
            {"bonus_hp": 52, "defense": 10, "dmg_bonus": 0.09, "lifesteal": 2},
            [0.42, 0.94, 1.0],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_SCALES},
            {1: "hachiware_blue", 2: "silver", 3: "cyan_core", 4: "iron"},
            EMI_ICE_CYAN, held_style="heavy", icon_yaw_deg=-14.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_frost_berserker",
            "Ủng Giáp Cuồng Chiến Hàn Băng",
            "+28 HP, +6 Giáp, +12% Tốc chạy, +5% Sát thương · Ủng giáp nặng bọc tinh thể băng lao vào giữa trận tuyến (Trọn bộ: +19% Sát thương & +12% Tốc đánh).",
            "legs", "frost_berserker",
            {"bonus_hp": 28, "defense": 6, "move_bonus": 0.12, "dmg_bonus": 0.05},
            [0.42, 0.94, 1.0],
            "greaves", {"greave_style": "plate", "relief": RELIEF_SCALES},
            {1: "hachiware_blue", 2: "silver", 3: "cyan_core", 4: "iron"},
            EMI_ICE_CYAN, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 06: blizzard_ranger (Tier 3 Ranger — 25 DEF total)
        # ======================================================================
        _armor_item(
            "helm_blizzard_ranger",
            "Mũ Trùm Thợ Săn Bão Tuyết",
            "+26 HP, +6 Giáp, +9% Chí mạng, +6% Sát thương · Mũ trùm chống bão tuyết khóa mục tiêu xuyên màn sương trắng (Trọn bộ: +20% Sát thương Tầm Xa & +15% Chí mạng).",
            "head", "blizzard_ranger",
            {"bonus_hp": 26, "defense": 6, "crit_bonus": 0.09, "dmg_bonus": 0.06},
            [0.40, 0.96, 0.96],
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "soul_teal", 2: "paladin_ivory", 3: "cyan_core", 4: "starlight_blue"},
            EMI_TEAL_FROST, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "chest_blizzard_ranger",
            "Áo Choàng Xạ Thủ Bão Tuyết",
            "+38 HP, +9 Giáp, +9% Sát thương, +7% Chí mạng · Áo choàng ngụy trang tuyết trắng giữ nhịp thở bắn tỉa ổn định (Trọn bộ: +20% Sát thương & +14% Tốc chạy).",
            "body", "blizzard_ranger",
            {"bonus_hp": 38, "defense": 9, "dmg_bonus": 0.09, "crit_bonus": 0.07},
            [0.40, 0.96, 0.96],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "soul_teal", 2: "paladin_ivory", 3: "cyan_core", 4: "starlight_blue"},
            EMI_TEAL_FROST, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_blizzard_ranger",
            "Ủng Trượt Tuyết Xạ Thủ Bắc Cực",
            "+24 HP, +5 Giáp, +16% Tốc chạy, +6% Chí mạng · Ủng cánh lướt tuyết cơ động giữ khoảng cách an toàn (Trọn bộ: +20% Sát thương & +15% Chí mạng).",
            "legs", "blizzard_ranger",
            {"bonus_hp": 24, "defense": 5, "move_bonus": 0.16, "crit_bonus": 0.06},
            [0.40, 0.96, 0.96],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "soul_teal", 2: "paladin_ivory", 3: "cyan_core", 4: "chrono_navy"},
            EMI_TEAL_FROST, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 07: aurora_archmage (Tier 3 Mage — 24 DEF total)
        # ======================================================================
        _armor_item(
            "helm_aurora_archmage",
            "Vương Miện Đại Pháp Sư Cực Quang",
            "+26 HP, +55 MP, +6 Giáp, -9% Hao Mana · Vương miện tinh thể cực quang khuếch đại sóng ma lực băng giá (Trọn bộ: +23% Sát thương Phép & +12.0 MP/s).",
            "head", "aurora_archmage",
            {"bonus_hp": 26, "bonus_mana": 55, "defense": 6, "mana_discount": 0.09},
            [0.94, 0.50, 1.0],
            "helm", {"helm_style": "crown", "relief": RELIEF_BROCADE},
            {1: "aether_violet", 2: "glass_ice", 3: "magenta_core", 4: "chrono_navy"},
            EMI_AURORA_PINK, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "chest_aurora_archmage",
            "Pháp Bào Cực Quang Bắc Cực",
            "+40 HP, +75 MP, +8 Giáp, +11% Sát thương, +6.0 MP/s · Pháp bào thêu chỉ tinh quang lưu chuyển dòng ma pháp vô tận (Trọn bộ: +23% Sát thương & -18% Hao Mana).",
            "body", "aurora_archmage",
            {"bonus_hp": 40, "bonus_mana": 75, "defense": 8, "dmg_bonus": 0.11, "mp_regen": 6.0},
            [0.94, 0.50, 1.0],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "aether_violet", 2: "glass_ice", 3: "magenta_core", 4: "starlight_blue"},
            EMI_AURORA_PINK, held_style="heavy", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_aurora_archmage",
            "Giáp Chân Đại Pháp Sư Cực Quang",
            "+24 HP, +45 MP, +5 Giáp, +13% Tốc chạy, -7% Hao Mana · Giáp chân thêu cổ ngữ băng dẫn năng lượng cực quang (Trọn bộ: +23% Sát thương & +12.0 MP/s).",
            "legs", "aurora_archmage",
            {"bonus_hp": 24, "bonus_mana": 45, "defense": 5, "move_bonus": 0.13, "mana_discount": 0.07},
            [0.94, 0.50, 1.0],
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "aether_violet", 2: "glass_ice", 3: "magenta_core", 4: "chrono_navy"},
            EMI_AURORA_PINK, held_style="carry", icon_yaw_deg=-12.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 08: rime_swarm_summoner (Tier 3 Summoner — 26 DEF total)
        # ======================================================================
        _armor_item(
            "helm_rime_swarm_summoner",
            "Mũ Sừng Triệu Hồi Bầy Sương Giá",
            "+26 HP, +45 MP, +6 Giáp, +1 Ô Linh Thú, +8% Sát thương · Mũ sừng tinh thể ngọc lục cộng hưởng cùng bầy linh thú băng (Trọn bộ: +23% Sát thương & +2 Ô Linh Thú).",
            "head", "rime_swarm_summoner",
            {"bonus_hp": 26, "bonus_mana": 45, "defense": 6, "summon_slots": 1, "dmg_bonus": 0.08},
            [0.46, 1.0, 0.68],
            "helm", {"helm_style": "horned", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "glass_ice", 3: "lime_core", 4: "chrono_teal"},
            EMI_AURORA_MINT, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_rime_swarm_summoner",
            "Giáp Lõi Bầy Sương Giá",
            "+40 HP, +60 MP, +9 Giáp, +2 Ô Linh Thú, +11% Sát thương · Thân giáp tổ tinh thể sương giá nuôi dưỡng bầy linh thú (Trọn bộ: +2 Ô Linh Thú & +10.0 MP/s).",
            "body", "rime_swarm_summoner",
            {"bonus_hp": 40, "bonus_mana": 60, "defense": 9, "summon_slots": 2, "dmg_bonus": 0.11},
            [0.46, 1.0, 0.68],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "glass_ice", 3: "lime_core", 4: "chrono_teal"},
            EMI_AURORA_MINT, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_rime_swarm_summoner",
            "Giáp Chân Chỉ Huy Bầy Sương Giá",
            "+24 HP, +40 MP, +6 Giáp, +1 Ô Linh Thú, +12% Tốc chạy · Giáp chân trợ lực đồng bộ bước tiến của cả bầy linh thú băng (Trọn bộ: +23% Sát thương & +2 Ô Linh Thú).",
            "legs", "rime_swarm_summoner",
            {"bonus_hp": 24, "bonus_mana": 40, "defense": 6, "summon_slots": 1, "move_bonus": 0.12},
            [0.46, 1.0, 0.68],
            "greaves", {"greave_style": "servo", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "silver", 3: "lime_core", 4: "chrono_teal"},
            EMI_AURORA_MINT, held_style="carry", icon_yaw_deg=14.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 09: icicle_assassin (Tier 3 Rogue — 23 DEF total)
        # ======================================================================
        _armor_item(
            "helm_icicle_assassin",
            "Mũ Trùm Sát Thủ Mũi Băng",
            "+24 HP, +6 Giáp, +9% Chí mạng, -12% Hồi lướt · Mũ trùm ẩn mình giữa màn tuyết lạnh tung đòn kết liễu chớp nhoáng (Trọn bộ: +21% Sát thương Ám Sát & +15% Chí mạng).",
            "head", "icicle_assassin",
            {"bonus_hp": 24, "defense": 6, "crit_bonus": 0.09, "dash_cdr": 0.12},
            [0.44, 0.84, 1.0],
            "helm", {"helm_style": "hood", "relief": RELIEF_BONE_VEIN},
            {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "rogue_indigo"},
            EMI_FROST_BLUE, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_icicle_assassin",
            "Giáp Sát Thủ Mũi Băng",
            "+36 HP, +8 Giáp, +9% Sát thương, +8% Chí mạng · Chiến giáp tinh gọn đính mảnh băng sắc lạnh cắt gió không tiếng động (Trọn bộ: +21% Sát thương & +16% Tốc chạy).",
            "body", "icicle_assassin",
            {"bonus_hp": 36, "defense": 8, "dmg_bonus": 0.09, "crit_bonus": 0.08},
            [0.44, 0.84, 1.0],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_BONE_VEIN},
            {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "rogue_indigo"},
            EMI_FROST_BLUE, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_icicle_assassin",
            "Ủng Lướt Bóng Mũi Băng",
            "+22 HP, +5 Giáp, +17% Tốc chạy, -14% Hồi lướt · Ủng cánh băng không để lại dấu chân trên nền tuyết trắng (Trọn bộ: +21% Sát thương & -18% Hồi lướt).",
            "legs", "icicle_assassin",
            {"bonus_hp": 22, "defense": 5, "move_bonus": 0.17, "dash_cdr": 0.14},
            [0.44, 0.84, 1.0],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BONE_VEIN},
            {1: "starlight_blue", 2: "glass_ice", 3: "cyan_core", 4: "rogue_indigo"},
            EMI_FROST_BLUE, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 10: skadi_valkyrie_paladin (Tier 3 Tank Cap — 34 DEF, 0.13 DR)
        # ======================================================================
        _armor_item(
            "helm_skadi_valkyrie_paladin",
            "Mũ Cánh Chiến Giáp Skadi",
            "+40 HP, +9 Giáp, +2.0 HP/s · Mũ sừng vàng bạch kim biểu tượng nữ thần băng giá Skadi (Trọn bộ: +6 Giáp, Giảm 8% Sát thương nhận & Phản đòn 42%).",
            "head", "skadi_valkyrie_paladin",
            {"bonus_hp": 40, "defense": 9, "hp_regen": 2.0},
            [1.0, 0.92, 0.54],
            "helm", {"helm_style": "horned", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "glass_ice"},
            EMI_FROST_GOLD, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "chest_skadi_valkyrie_paladin",
            "Đại Giáp Nữ Thần Skadi",
            "+60 HP, +11 Giáp, Phản đòn 20%, Giảm 5% Sát thương nhận · Đại giáp tấm bạch kim khảm vàng ròng bất khuất trước bão tuyết (Trọn bộ: +6 Giáp & +3.5 HP/s).",
            "body", "skadi_valkyrie_paladin",
            {"bonus_hp": 60, "defense": 11, "thorns_pct": 0.20, "dmg_reduction": 0.05},
            [1.0, 0.92, 0.54],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "glass_ice"},
            EMI_FROST_GOLD, held_style="heavy", icon_yaw_deg=-14.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_skadi_valkyrie_paladin",
            "Ủng Giáp Nữ Thần Skadi",
            "+38 HP, +8 Giáp, +9% Tốc chạy, Phản đòn 14% · Ủng giáp pháo đài vàng trắng vững như núi băng vĩnh cửu (Trọn bộ: +6 Giáp & Phản đòn 42%).",
            "legs", "skadi_valkyrie_paladin",
            {"bonus_hp": 38, "defense": 8, "move_bonus": 0.09, "thorns_pct": 0.14},
            [1.0, 0.92, 0.54],
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "silver"},
            EMI_FROST_GOLD, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 11: frost_carol_bard (Tier 3 Bard — 22 DEF total)
        # ======================================================================
        _armor_item(
            "helm_frost_carol_bard",
            "Vương Miện Khúc Ca Băng Giá",
            "+24 HP, +35 MP, +5 Giáp, +7% Tốc đánh · Vương miện ngân vang giai điệu chuông băng mùa đông (Trọn bộ: +18% Sát thương, +15% Tốc đánh & +15% Tốc chạy).",
            "head", "frost_carol_bard",
            {"bonus_hp": 24, "bonus_mana": 35, "defense": 5, "haste_bonus": 0.07},
            [0.98, 0.62, 0.96],
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "unicorn_pastel", 2: "silver", 3: "magenta_core", 4: "aether_violet"},
            EMI_AURORA_PINK, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=16.0,
        ),
        _armor_item(
            "chest_frost_carol_bard",
            "Lễ Phục Khúc Ca Băng Giá",
            "+34 HP, +50 MP, +8 Giáp, +8% Sát thương, +8% Tốc đánh · Lễ phục tuyết tím ngân vang hợp âm tiếp sức đồng đội (Trọn bộ: +4.0 HP/s & +7.0 MP/s).",
            "body", "frost_carol_bard",
            {"bonus_hp": 34, "bonus_mana": 50, "defense": 8, "dmg_bonus": 0.08, "haste_bonus": 0.08},
            [0.98, 0.62, 0.96],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "unicorn_pastel", 2: "silver", 3: "magenta_core", 4: "aether_violet"},
            EMI_AURORA_PINK, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_frost_carol_bard",
            "Ủng Vũ Điệu Khúc Ca Băng Giá",
            "+22 HP, +30 MP, +5 Giáp, +14% Tốc chạy, +6% Tốc đánh · Ủng vũ điệu lướt nhẹ để lại bông tuyết phát sáng (Trọn bộ: +18% Sát thương & +15% Tốc đánh).",
            "legs", "frost_carol_bard",
            {"bonus_hp": 22, "bonus_mana": 30, "defense": 5, "move_bonus": 0.14, "haste_bonus": 0.06},
            [0.98, 0.62, 0.96],
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "unicorn_pastel", 2: "glass_ice", 3: "magenta_core", 4: "aether_violet"},
            EMI_AURORA_PINK, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # SET 12: cryo_alchemist (Tier 3 Alchemist — 25 DEF total)
        # ======================================================================
        _armor_item(
            "helm_cryo_alchemist",
            "Mũ Kính Giả Kim Sư Đông Lạnh",
            "+28 HP, +30 MP, +6 Giáp, +12% Hiệu lực Bình Thuốc · Mũ kính lọc hơi độc kết băng cho nhà giả kim Bắc Cực (Trọn bộ: +20% Sát thương & +36% Hiệu lực Bình Thuốc).",
            "head", "cryo_alchemist",
            {"bonus_hp": 28, "bonus_mana": 30, "defense": 6, "potion_boost": 0.12},
            [0.54, 1.0, 0.60],
            "helm", {"helm_style": "goggles", "relief": RELIEF_SCALES},
            {1: "verdigris", 2: "brass", 3: "lime_core", 4: "glass_ice"},
            EMI_CRYO_EMERALD, held_style="carry", icon_yaw_deg=-14.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_cryo_alchemist",
            "Áo Giáp Chưng Cất Đông Lạnh",
            "+42 HP, +40 MP, +9 Giáp, +8% Sát thương, +2.0 HP/s · Thân giáp đôi ống ngưng tụ dược chất ở nhiệt độ âm sâu (Trọn bộ: +36% Hiệu lực Bình Thuốc & +4.0 HP/s).",
            "body", "cryo_alchemist",
            {"bonus_hp": 42, "bonus_mana": 40, "defense": 9, "dmg_bonus": 0.08, "hp_regen": 2.0},
            [0.54, 1.0, 0.60],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_SCALES},
            {1: "verdigris", 2: "brass", 3: "lime_core", 4: "glass_ice"},
            EMI_CRYO_EMERALD, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_cryo_alchemist",
            "Giáp Chân Giả Kim Đông Lạnh",
            "+24 HP, +5 Giáp, +12% Tốc chạy, +10% Hiệu lực Bình Thuốc · Giáp chân cách nhiệt chống ăn mòn từ mọi dung dịch đông lạnh (Trọn bộ: +20% Sát thương & +10% Tốc đánh).",
            "legs", "cryo_alchemist",
            {"bonus_hp": 24, "defense": 5, "move_bonus": 0.12, "potion_boost": 0.10},
            [0.54, 1.0, 0.60],
            "greaves", {"greave_style": "default", "relief": RELIEF_SCALES},
            {1: "verdigris", 2: "brass", 3: "lime_core", 4: "glass_ice"},
            EMI_CRYO_EMERALD, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # 15 ENGINEER CRYO-TECH ACCESSORIES & JETPACKS (#37 .. #51)
        # Strict turret_slots budget: AT MOST 3 accessories (+1 each):
        #   acc_cryo_core_emblem (+1), acc_boreal_relay_visor (+1),
        #   acc_glacier_overclock_belt (+1).
        # Jetpacks (2): acc_cryo_thruster_jetpack (T1), acc_boreal_aurora_jetpack (T2).
        # ======================================================================
        _acc_item(
            "acc_cryo_core_emblem",
            "Ấn Lõi Đông Lạnh",
            "Phụ kiện Kỹ Sư (Biểu tượng): +1 Ô Tháp Pháo, +16% Sát thương & +8% Tốc đánh nhờ lõi đông lạnh siêu dẫn!",
            {"turret_slots": 1, "dmg_bonus": 0.16, "haste_bonus": 0.08},
            [0.42, 0.96, 1.0],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_FLUTED_ARMOR},
            {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_ICE_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_boreal_relay_visor",
            "Kính Tiếp Sóng Cực Quang",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +12% Sát thương & +10% Chí mạng nhờ kính định vị cực quang Bắc Cực!",
            {"turret_slots": 1, "dmg_bonus": 0.12, "crit_bonus": 0.10},
            [0.44, 1.0, 0.72],
            "emblem_ring", {"form": "monocle"},
            {1: "chrono_teal", 2: "gold", 3: "lime_core", 4: "aether_violet"},
            EMI_AURORA_MINT, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_boreal_relay_visor,
        ),
        _acc_item(
            "acc_glacier_overclock_belt",
            "Đai Ép Xung Băng Giáp",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +14% Tốc đánh & +11% Sát thương khi tua-bin lạnh ép xung cực đại!",
            {"turret_slots": 1, "haste_bonus": 0.14, "dmg_bonus": 0.11},
            [0.74, 0.56, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "silver", 2: "aether_cyan", 3: "void_core", 4: "chrono_navy"},
            EMI_AURORA_VIOLET, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_cryo_belt_overclocker,
        ),
        _acc_item(
            "acc_cryo_thruster_jetpack",
            "Ba Lô Phản Lực Đông Lạnh",
            "Phụ kiện Bay Kỹ Sư (Bậc 1): Động cơ khí lạnh bay lượn êm ái, Nhảy Đôi, +20% Tốc chạy, +8% Tốc đánh & +4 Giáp!",
            {"wing_tier": 1, "double_jump": 1, "move_bonus": 0.20, "haste_bonus": 0.08, "defense": 4},
            [0.42, 0.96, 1.0],
            "wings", {"jetpack": True},
            {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_ICE_CYAN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_boreal_aurora_jetpack",
            "Động Cơ Phản Lực Cực Quang",
            "Phụ kiện Bay Kỹ Sư (Bậc 2 Tế Đàn Cổ): Động cơ phản lực cực quang siêu tốc, Nhảy Đôi, +27% Tốc chạy, +11% Tốc đánh & +11% Sát thương!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.27, "haste_bonus": 0.11, "dmg_bonus": 0.11},
            [0.52, 1.0, 0.78],
            "wings", {"jetpack": True},
            {1: "aether_violet", 2: "gold", 3: "lime_core", 4: "chrono_teal"},
            EMI_AURORA_MINT, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_boreal_optics_monocle",
            "Kính Đơn Cực Quang Bắc Cực",
            "Phụ kiện Kỹ Sư: +16% Chí mạng, +11% Sát thương & +6% Tốc đánh xuyên qua bão tuyết dày đặc!",
            {"crit_bonus": 0.16, "dmg_bonus": 0.11, "haste_bonus": 0.06},
            [0.42, 0.94, 1.0],
            "emblem_ring", {"form": "monocle"},
            {1: "silver", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_ICE_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_cryo_coolant_harness",
            "Bộ Nạp Dung Dịch Làm Mát Đeo Hông",
            "Phụ kiện Kỹ Sư: +60 MP tối đa, +8.0 MP/s Hồi Mana, -17% Hao Mana & +7% Tốc đánh giữ mạch không quá nhiệt!",
            {"bonus_mana": 60, "mp_regen": 8.0, "mana_discount": 0.17, "haste_bonus": 0.07},
            [0.36, 0.90, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_FROST_BLUE, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_cryo_coolant_harness,
        ),
        _acc_item(
            "acc_permafrost_bore_bracer",
            "Găng Khoan Băng Vĩnh Cửu",
            "Phụ kiện Kỹ Sư: +36% Sức đào khoáng sản, +12% Tốc đánh, +10% Tốc chạy & +6% Chí mạng phá tan tầng băng cứng!",
            {"mine_bonus": 0.36, "haste_bonus": 0.12, "move_bonus": 0.10, "crit_bonus": 0.06},
            [0.54, 1.0, 0.62],
            "emblem_ring", {"form": "medallion"},
            {1: "verdigris", 2: "solar_gold", 3: "lime_core", 4: "iron"},
            EMI_CRYO_EMERALD, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_permafrost_drill_glove,
        ),
        _acc_item(
            "acc_glacier_crampon_rig",
            "Bộ Móc Leo Băng Trợ Lực",
            "Phụ kiện Kỹ Sư: +21% Tốc chạy, -18% Hồi lướt, +26% Sức đào khoáng sản & +4 Giáp bám chặt vách băng!",
            {"move_bonus": 0.21, "dash_cdr": 0.18, "mine_bonus": 0.26, "defense": 4},
            [0.44, 0.92, 1.0],
            "emblem_ring", {"form": "boot"},
            {1: "iron", 2: "aether_cyan", 3: "cyan_core", 4: "dark_steel"},
            EMI_ICE_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_glacier_crampon_spurs,
        ),
        _acc_item(
            "acc_cryo_skate_boots",
            "Ủng Trượt Băng Phản Lực",
            "Phụ kiện Kỹ Sư: +23% Tốc chạy, Mở khóa Nhảy Đôi trên đệm khí lạnh, -18% Hồi lướt & +3 Giáp!",
            {"move_bonus": 0.23, "double_jump": 1, "dash_cdr": 0.18, "defense": 3},
            [0.44, 0.96, 1.0],
            "emblem_ring", {"form": "boot"},
            {1: "hachiware_blue", 2: "paladin_ivory", 3: "cyan_core", 4: "chrono_navy"},
            EMI_ICE_CYAN, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_permafrost_buckler",
            "Khiên Xung Kích Băng Vĩnh Cửu",
            "Phụ kiện Kỹ Sư: +6 Giáp, -22% Hồi lướt, Giảm 4% Sát thương nhận & húc văng kẻ địch gây 40 Sát thương!",
            {"defense": 6, "dash_bash": 40, "dash_cdr": 0.22, "dmg_reduction": 0.04},
            [0.74, 0.56, 1.0],
            "shield_acc", {"shape": "buckler", "relief": RELIEF_VORONOI_BASALT},
            {1: "glass_ice", 2: "silver", 3: "void_core", 4: "starlight_blue"},
            EMI_AURORA_VIOLET, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_glacier_bulwark_aegis",
            "Đại Khiên Băng Sơn Bảo Hộ",
            "Phụ kiện Phòng Thủ Kỹ Sư: +8 Giáp, +50 HP, Giảm 7% Sát thương nhận & Phản đòn 26% mảnh băng sắc nhọn!",
            {"defense": 8, "bonus_hp": 50, "dmg_reduction": 0.07, "thorns_pct": 0.26},
            [0.42, 0.94, 1.0],
            "shield_acc", {"shape": "aegis", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "aether_cyan", 3: "cyan_core", 4: "iron"},
            EMI_ICE_CYAN, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_cryo_pressure_pauldron",
            "Giáp Vai Van Áp Đông Lạnh",
            "Phụ kiện Kỹ Sư: +6 Giáp, +55 HP, hồi +3.0 HP/s & Giảm 5% Sát thương nhận nhờ van xả băng bảo hộ!",
            {"defense": 6, "bonus_hp": 55, "hp_regen": 3.0, "dmg_reduction": 0.05},
            [0.42, 0.92, 1.0],
            "shield_acc", {"shape": "heater"},
            {1: "bronze", 2: "glass_ice", 3: "cyan_core", 4: "chrono_navy"},
            EMI_TEAL_FROST, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_frost_valve_pauldron,
        ),
        _acc_item(
            "acc_aurora_prism_brooch",
            "Trâm Cài Lăng Kính Cực Quang",
            "Phụ kiện Kỹ Sư: +14% Chí mạng, +16% Tốc đánh & -12% Hao Mana bằng cộng hưởng ánh cực quang!",
            {"crit_bonus": 0.14, "haste_bonus": 0.16, "mana_discount": 0.12},
            [0.98, 0.56, 0.96],
            "emblem_ring", {"form": "medallion"},
            {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "glass_ice"},
            EMI_AURORA_PINK, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_aurora_prism_mantle,
        ),
        _acc_item(
            "acc_cryo_thermostat_ring",
            "Nhẫn Điều Nhiệt Băng Giá",
            "Phụ kiện Kỹ Sư: +14% Tốc đánh, +6.5 MP/s Hồi Mana, hồi +2.2 HP/s & -12% Hao Mana cân bằng thân nhiệt!",
            {"haste_bonus": 0.14, "mp_regen": 6.5, "hp_regen": 2.2, "mana_discount": 0.12},
            [0.46, 1.0, 0.70],
            "emblem_ring", {"form": "ring"},
            {1: "aether_cyan", 2: "gold", 3: "lime_core", 4: "chrono_navy"},
            EMI_AURORA_MINT, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=16.0, icon_tilt_deg=-16.0,
        ),

        # ======================================================================
        # 15 MULTI-CLASS CRYO / BOREAL / VALKYRIE ACCESSORIES & WINGS (#52 .. #66)
        # Covers all 10 non-Engineer classes (incl. reaper & chronomancer)
        # + 3 Arctic Utility/Ward/Auto-Mana + 2x Upward-Swept Pinion Wings
        # ======================================================================
        _acc_item(
            "acc_frost_berserker_emblem",
            "Huy Hiệu Cuồng Chiến Hàn Băng",
            "Phụ kiện Chiến Binh: +16% Sát thương, +2 HP Hút máu cận chiến, +9% Tốc đánh & +4 Giáp!",
            {"dmg_bonus": 0.16, "lifesteal": 2, "haste_bonus": 0.09, "defense": 4},
            [1.0, 0.34, 0.38],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_SCALES},
            {1: "silver", 2: "solar_gold", 3: "crimson_core", 4: "iron"},
            EMI_FROST_CRIMSON, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_frost_berserker_axe_badge,
        ),
        _acc_item(
            "acc_blizzard_sniper_monocle",
            "Ống Ngắm Bão Tuyết Bắc Cực",
            "Phụ kiện Xạ Thủ: +17% Chí mạng, +13% Sát thương tầm xa & +9% Tốc chạy ngắm chuẩn giữa gió tuyết!",
            {"crit_bonus": 0.17, "dmg_bonus": 0.13, "move_bonus": 0.09},
            [0.46, 1.0, 0.72],
            "emblem_ring", {"form": "monocle"},
            {1: "soul_teal", 2: "paladin_ivory", 3: "lime_core", 4: "chrono_navy"},
            EMI_AURORA_MINT, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_aurora_archmage_ring",
            "Nhẫn Ma Pháp Cực Quang",
            "Phụ kiện Pháp Sư: +60 MP tối đa, -18% Hao Mana, +8.0 MP/s Hồi Mana & +11% Sát thương phép!",
            {"bonus_mana": 60, "mana_discount": 0.18, "mp_regen": 8.0, "dmg_bonus": 0.11},
            [0.94, 0.50, 1.0],
            "emblem_ring", {"form": "ring"},
            {1: "aether_violet", 2: "glass_ice", 3: "magenta_core", 4: "starlight_blue"},
            EMI_AURORA_PINK, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=12.0, icon_tilt_deg=18.0,
        ),
        _acc_item(
            "acc_rime_swarm_medallion",
            "Ấn Hiệu Triệu Bầy Sương Giá",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +15% Sát thương triệu hồi & +6.0 MP/s Hồi Mana!",
            {"summon_slots": 2, "dmg_bonus": 0.15, "mp_regen": 6.0},
            [0.46, 1.0, 0.68],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "glass_ice", 3: "lime_core", 4: "chrono_teal"},
            EMI_AURORA_MINT, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=15.0,
        ),
        _acc_item(
            "acc_icicle_assassin_watch",
            "Đồng Hồ Mũi Băng Tàng Hình",
            "Phụ kiện Sát Thủ: +15% Chí mạng, -25% Hồi lướt [Shift] & +15% Tốc chạy lạnh lùng đoạt mạng!",
            {"crit_bonus": 0.15, "dash_cdr": 0.25, "move_bonus": 0.15},
            [0.44, 0.84, 1.0],
            "emblem_ring", {"form": "watch"},
            {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "rogue_indigo"},
            EMI_FROST_BLUE, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_skadi_valkyrie_kite",
            "Khiên Nữ Thần Chiến Giáp Skadi",
            "Phụ kiện Thánh Kỵ Sĩ: +8 Giáp, +50 HP, Phản đòn 34% & Giảm 7% Sát thương nhận!",
            {"defense": 8, "bonus_hp": 50, "thorns_pct": 0.34, "dmg_reduction": 0.07},
            [1.0, 0.92, 0.54],
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "glass_ice"},
            EMI_FROST_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_frost_carol_chime",
            "Vòng Chuông Khúc Ca Băng Giá",
            "Phụ kiện Nhạc Sư: +16% Tốc đánh, +13% Sát thương, +12% Tốc chạy & hồi +2.5 HP/s theo tiếng chuông băng!",
            {"haste_bonus": 0.16, "dmg_bonus": 0.13, "move_bonus": 0.12, "hp_regen": 2.5},
            [0.98, 0.62, 0.96],
            "emblem_ring", {"form": "medallion"},
            {1: "unicorn_pastel", 2: "silver", 3: "magenta_core", 4: "aether_violet"},
            EMI_AURORA_PINK, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_frost_carol_diadem,
        ),
        _acc_item(
            "acc_cryo_alchemist_bandolier",
            "Đai Bình Ngưng Đông Lạnh",
            "Phụ kiện Giả Kim Sư: +35% Hiệu lực Bình Thuốc, hồi +3.5 HP/s, +12% Sát thương & +7% Tốc đánh!",
            {"potion_boost": 0.35, "hp_regen": 3.5, "dmg_bonus": 0.12, "haste_bonus": 0.07},
            [0.54, 1.0, 0.60],
            "emblem_ring", {"form": "medallion"},
            {1: "verdigris", 2: "brass", 3: "lime_core", 4: "glass_ice"},
            EMI_CRYO_EMERALD, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_cryo_flask_bandolier,
        ),
        _acc_item(
            "acc_frostbite_reaper_ring",
            "Nhẫn Đoạt Hồn Băng Huyết",
            "Phụ kiện Tử Thần: +16% Sát thương, +12% Chí mạng, +3 HP Hút máu & +8% Tốc đánh đóng băng linh hồn!",
            {"dmg_bonus": 0.16, "crit_bonus": 0.12, "lifesteal": 3, "haste_bonus": 0.08},
            [1.0, 0.38, 0.50],
            "emblem_ring", {"form": "ring"},
            {1: "blood_ruby", 2: "glass_ice", 3: "crimson_core", 4: "chrono_navy"},
            EMI_FROST_CRIMSON, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=18.0, icon_tilt_deg=-24.0,
        ),
        _acc_item(
            "acc_glacial_chrono_watch",
            "Đồng Hồ Băng Đọng Thời Gian",
            "Phụ kiện Thời Không: +15% Tốc đánh, -15% Hao Mana, -22% Hồi lướt & +45 MP tối đa ngưng đọng khoảnh khắc!",
            {"haste_bonus": 0.15, "mana_discount": 0.15, "dash_cdr": 0.22, "bonus_mana": 45},
            [0.42, 0.96, 1.0],
            "emblem_ring", {"form": "watch"},
            {1: "chrono_teal", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            EMI_TEAL_FROST, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_boreal_gale_boots",
            "Ủng Gió Lốc Bắc Cực",
            "Phụ kiện Cơ Động: +21% Tốc chạy, -23% Hồi lướt, +4 Giáp & húc văng kẻ địch gây 34 Sát thương!",
            {"move_bonus": 0.21, "dash_cdr": 0.23, "dash_bash": 34, "defense": 4},
            [1.0, 0.90, 0.44],
            "emblem_ring", {"form": "boot"},
            {1: "aether_cyan", 2: "gold", 3: "gold_core", 4: "starlight_blue"},
            EMI_FROST_GOLD, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_rime_mirror_heater",
            "Khiên Gương Băng Phản Xạ",
            "Phụ kiện Hộ Vệ: +7 Giáp, +40 HP, Phản đòn 30% & hồi +2.8 HP/s nhờ mặt gương băng vĩnh cửu!",
            {"defense": 7, "bonus_hp": 40, "thorns_pct": 0.30, "hp_regen": 2.8},
            [0.44, 0.92, 1.0],
            "shield_acc", {"shape": "heater", "relief": RELIEF_HARLEQUIN},
            {1: "glass_ice", 2: "aether_violet", 3: "cyan_core", 4: "silver"},
            EMI_ICE_CYAN, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_permafrost_mana_siphon",
            "Bộ Hút Ma Lực Băng Vĩnh Cửu",
            "Phụ kiện Pháp Lực: +60 MP tối đa, -17% Hao Mana, +6.5 MP/s Hồi Mana & Tự động uống Bình Mana khi cạn MP!",
            {"bonus_mana": 60, "auto_mana": 1, "mana_discount": 0.17, "mp_regen": 6.5},
            [0.36, 0.84, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "potion_sapphire", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_FROST_BLUE, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_glacial_siphon_pack,
        ),
        _acc_item(
            "acc_boreal_aurora_wings",
            "Đôi Cánh Cực Quang Bắc Cực",
            "Phụ kiện Bay Đa Hệ (Bậc 1): Đôi cánh lông băng ánh cực quang vươn cao, Nhảy Đôi, +22% Tốc chạy, +11% Chí mạng & -14% Hồi lướt!",
            {"wing_tier": 1, "double_jump": 1, "move_bonus": 0.22, "crit_bonus": 0.11, "dash_cdr": 0.14},
            [0.46, 1.0, 0.78],
            "wings", {"jetpack": False},
            {1: "glass_ice", 2: "aether_cyan", 3: "lime_core", 4: "starlight_blue"},
            EMI_AURORA_MINT, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_skadi_valkyrie_wings",
            "Đôi Cánh Nữ Thần Skadi",
            "Phụ kiện Bay Đa Hệ (Bậc 2 Tế Đàn Cổ): Đôi cánh chiến thần vàng bạch kim uy nghi, Nhảy Đôi, +28% Tốc chạy, +12% Sát thương, +11% Chí mạng & -18% Hồi lướt!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.28, "dmg_bonus": 0.12, "crit_bonus": 0.11, "dash_cdr": 0.18},
            [1.0, 0.92, 0.54],
            "wings", {"jetpack": False},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "glass_ice"},
            EMI_FROST_GOLD, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
        ),
    ]

    # ==========================================================================
    # 66 CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS)
    # Allowed ingredients ONLY: existing GameData items + 8 Batch 03 Part C materials
    #   (mat_cryo_ingot, mat_permafrost_crystal, mat_coolant_valve,
    #    mat_frost_capacitor, mat_glacial_plate, mat_boreal_lens,
    #    mat_cryo_servo, mat_aurora_circuit)
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_cryo
        _recipe("helm_engineer_cryo", "station_workbench", {"mat_cryo_ingot": 4, "mat_coolant_valve": 2, "item_lens": 2}),
        _recipe("chest_engineer_cryo", "station_furnace", {"mat_cryo_ingot": 6, "mat_coolant_valve": 3, "mat_frost_capacitor": 2}),
        _recipe("greaves_engineer_cryo", "station_workbench", {"mat_cryo_ingot": 5, "mat_cryo_servo": 2, "mat_coolant_valve": 1}),

        # Set 02: engineer_permafrost
        _recipe("helm_engineer_permafrost", "station_furnace", {"mat_permafrost_crystal": 4, "mat_cryo_ingot": 4, "mat_glacial_plate": 2}),
        _recipe("chest_engineer_permafrost", "station_furnace", {"mat_permafrost_crystal": 6, "mat_glacial_plate": 4, "mat_coolant_valve": 3}),
        _recipe("greaves_engineer_permafrost", "station_furnace", {"mat_permafrost_crystal": 5, "mat_glacial_plate": 3, "mat_cryo_servo": 2}),

        # Set 03: engineer_boreal
        _recipe("helm_engineer_boreal", "station_altar", {"mat_boreal_lens": 4, "mat_aurora_circuit": 2, "mat_frost_capacitor": 2}),
        _recipe("chest_engineer_boreal", "station_altar", {"mat_boreal_lens": 5, "mat_aurora_circuit": 3, "mat_permafrost_crystal": 4}),
        _recipe("greaves_engineer_boreal", "station_altar", {"mat_boreal_lens": 4, "mat_aurora_circuit": 2, "mat_cryo_servo": 3}),

        # Set 04: engineer_glacier_exo
        _recipe("helm_engineer_glacier_exo", "station_altar", {"mat_aurora_circuit": 3, "mat_glacial_plate": 4, "mat_boreal_lens": 3}),
        _recipe("chest_engineer_glacier_exo", "station_altar", {"mat_aurora_circuit": 5, "mat_glacial_plate": 6, "mat_frost_capacitor": 4}),
        _recipe("greaves_engineer_glacier_exo", "station_altar", {"mat_aurora_circuit": 4, "mat_glacial_plate": 4, "mat_cryo_servo": 4}),

        # Set 05: frost_berserker
        _recipe("helm_frost_berserker", "station_furnace", {"mat_cryo_ingot": 5, "mat_glacial_plate": 3, "item_bar_iron": 5}),
        _recipe("chest_frost_berserker", "station_furnace", {"mat_cryo_ingot": 7, "mat_glacial_plate": 5, "mat_permafrost_crystal": 3}),
        _recipe("greaves_frost_berserker", "station_furnace", {"mat_cryo_ingot": 6, "mat_glacial_plate": 3, "mat_cryo_servo": 2}),

        # Set 06: blizzard_ranger
        _recipe("helm_blizzard_ranger", "station_workbench", {"mat_boreal_lens": 4, "mat_cryo_ingot": 4, "item_bar_iron": 3}),
        _recipe("chest_blizzard_ranger", "station_workbench", {"mat_boreal_lens": 5, "mat_cryo_ingot": 6, "mat_permafrost_crystal": 2}),
        _recipe("greaves_blizzard_ranger", "station_workbench", {"mat_boreal_lens": 4, "mat_cryo_ingot": 5, "mat_cryo_servo": 2}),

        # Set 07: aurora_archmage
        _recipe("helm_aurora_archmage", "station_altar", {"mat_permafrost_crystal": 4, "mat_boreal_lens": 3, "item_bar_aether": 3}),
        _recipe("chest_aurora_archmage", "station_altar", {"mat_permafrost_crystal": 6, "mat_aurora_circuit": 3, "item_bar_aether": 5}),
        _recipe("greaves_aurora_archmage", "station_altar", {"mat_permafrost_crystal": 4, "mat_frost_capacitor": 3, "item_bar_aether": 4}),

        # Set 08: rime_swarm_summoner
        _recipe("helm_rime_swarm_summoner", "station_altar", {"mat_permafrost_crystal": 4, "mat_aurora_circuit": 2, "item_crystal_aether": 3}),
        _recipe("chest_rime_swarm_summoner", "station_altar", {"mat_permafrost_crystal": 5, "mat_aurora_circuit": 4, "mat_frost_capacitor": 3}),
        _recipe("greaves_rime_swarm_summoner", "station_altar", {"mat_permafrost_crystal": 4, "mat_cryo_servo": 3, "mat_cryo_ingot": 4}),

        # Set 09: icicle_assassin
        _recipe("helm_icicle_assassin", "station_workbench", {"mat_permafrost_crystal": 4, "mat_boreal_lens": 2, "mat_cryo_ingot": 4}),
        _recipe("chest_icicle_assassin", "station_altar", {"mat_permafrost_crystal": 6, "mat_boreal_lens": 3, "mat_aurora_circuit": 2}),
        _recipe("greaves_icicle_assassin", "station_workbench", {"mat_permafrost_crystal": 5, "mat_cryo_servo": 2, "mat_cryo_ingot": 4}),

        # Set 10: skadi_valkyrie_paladin
        _recipe("helm_skadi_valkyrie_paladin", "station_altar", {"mat_glacial_plate": 5, "mat_permafrost_crystal": 4, "item_bar_aether": 4}),
        _recipe("chest_skadi_valkyrie_paladin", "station_altar", {"mat_glacial_plate": 7, "mat_permafrost_crystal": 5, "item_shard_solar": 3}),
        _recipe("greaves_skadi_valkyrie_paladin", "station_altar", {"mat_glacial_plate": 5, "mat_cryo_ingot": 6, "item_bar_aether": 4}),

        # Set 11: frost_carol_bard
        _recipe("helm_frost_carol_bard", "station_workbench", {"mat_permafrost_crystal": 3, "mat_boreal_lens": 3, "mat_coolant_valve": 2}),
        _recipe("chest_frost_carol_bard", "station_workbench", {"mat_permafrost_crystal": 5, "mat_boreal_lens": 4, "mat_frost_capacitor": 2}),
        _recipe("greaves_frost_carol_bard", "station_workbench", {"mat_permafrost_crystal": 4, "mat_cryo_servo": 2, "mat_cryo_ingot": 4}),

        # Set 12: cryo_alchemist
        _recipe("helm_cryo_alchemist", "station_workbench", {"mat_coolant_valve": 4, "mat_cryo_ingot": 4, "item_gel": 6}),
        _recipe("chest_cryo_alchemist", "station_furnace", {"mat_coolant_valve": 5, "mat_cryo_ingot": 6, "mat_frost_capacitor": 3}),
        _recipe("greaves_cryo_alchemist", "station_workbench", {"mat_coolant_valve": 4, "mat_glacial_plate": 3, "item_gel": 6}),

        # 15 Engineer Cryo-Tech Accessories & Jetpacks
        _recipe("acc_cryo_core_emblem", "station_workbench", {"mat_cryo_ingot": 5, "mat_permafrost_crystal": 4, "mat_frost_capacitor": 2}),
        _recipe("acc_boreal_relay_visor", "station_altar", {"mat_boreal_lens": 4, "mat_aurora_circuit": 3, "mat_cryo_ingot": 4}),
        _recipe("acc_glacier_overclock_belt", "station_altar", {"mat_glacial_plate": 4, "mat_frost_capacitor": 4, "mat_aurora_circuit": 2}),
        _recipe("acc_cryo_thruster_jetpack", "station_furnace", {"mat_cryo_ingot": 6, "mat_coolant_valve": 4, "mat_frost_capacitor": 3}),
        _recipe("acc_boreal_aurora_jetpack", "station_altar", {"mat_aurora_circuit": 4, "mat_boreal_lens": 4, "mat_frost_capacitor": 4, "item_bar_aether": 5}),
        _recipe("acc_boreal_optics_monocle", "station_workbench", {"mat_boreal_lens": 4, "mat_permafrost_crystal": 3, "mat_cryo_ingot": 3}),
        _recipe("acc_cryo_coolant_harness", "station_furnace", {"mat_coolant_valve": 4, "mat_frost_capacitor": 3, "item_crystal_aether": 3}),
        _recipe("acc_permafrost_bore_bracer", "station_furnace", {"mat_permafrost_crystal": 4, "mat_cryo_servo": 3, "mat_glacial_plate": 3}),
        _recipe("acc_glacier_crampon_rig", "station_workbench", {"mat_glacial_plate": 4, "mat_cryo_servo": 3, "mat_cryo_ingot": 4}),
        _recipe("acc_cryo_skate_boots", "station_furnace", {"mat_cryo_ingot": 5, "mat_cryo_servo": 3, "mat_coolant_valve": 2}),
        _recipe("acc_permafrost_buckler", "station_workbench", {"mat_glacial_plate": 4, "mat_permafrost_crystal": 4, "mat_cryo_ingot": 4}),
        _recipe("acc_glacier_bulwark_aegis", "station_altar", {"mat_glacial_plate": 6, "mat_permafrost_crystal": 4, "mat_boiler_plate": 3}),
        _recipe("acc_cryo_pressure_pauldron", "station_furnace", {"mat_glacial_plate": 5, "mat_coolant_valve": 4, "item_bar_copper": 4}),
        _recipe("acc_aurora_prism_brooch", "station_altar", {"mat_boreal_lens": 4, "mat_aurora_circuit": 3, "mat_permafrost_crystal": 3}),
        _recipe("acc_cryo_thermostat_ring", "station_workbench", {"mat_coolant_valve": 3, "mat_frost_capacitor": 3, "item_crystal_aether": 3}),

        # 15 Multi-Class Cryo / Boreal / Valkyrie Accessories & Wings
        _recipe("acc_frost_berserker_emblem", "station_furnace", {"mat_cryo_ingot": 5, "mat_glacial_plate": 3, "item_bar_iron": 5}),
        _recipe("acc_blizzard_sniper_monocle", "station_workbench", {"mat_boreal_lens": 4, "mat_permafrost_crystal": 3, "mat_cryo_ingot": 3}),
        _recipe("acc_aurora_archmage_ring", "station_altar", {"mat_aurora_circuit": 3, "mat_permafrost_crystal": 4, "item_bar_aether": 4}),
        _recipe("acc_rime_swarm_medallion", "station_altar", {"mat_permafrost_crystal": 4, "mat_aurora_circuit": 3, "item_crystal_aether": 4}),
        _recipe("acc_icicle_assassin_watch", "station_workbench", {"mat_permafrost_crystal": 4, "mat_boreal_lens": 2, "item_gear_chrono": 1}),
        _recipe("acc_skadi_valkyrie_kite", "station_altar", {"mat_glacial_plate": 6, "mat_permafrost_crystal": 4, "item_shard_solar": 2}),
        _recipe("acc_frost_carol_chime", "station_workbench", {"mat_permafrost_crystal": 4, "mat_boreal_lens": 3, "mat_coolant_valve": 2}),
        _recipe("acc_cryo_alchemist_bandolier", "station_workbench", {"mat_coolant_valve": 4, "mat_permafrost_crystal": 3, "item_gel": 6}),
        _recipe("acc_frostbite_reaper_ring", "station_altar", {"mat_permafrost_crystal": 4, "mat_aurora_circuit": 2, "item_soul_ectoplasm": 5}),
        _recipe("acc_glacial_chrono_watch", "station_altar", {"mat_boreal_lens": 3, "mat_aurora_circuit": 3, "item_gear_chrono": 2}),
        _recipe("acc_boreal_gale_boots", "station_furnace", {"mat_cryo_ingot": 5, "mat_cryo_servo": 3, "mat_frost_capacitor": 2}),
        _recipe("acc_rime_mirror_heater", "station_furnace", {"mat_glacial_plate": 5, "mat_boreal_lens": 3, "mat_permafrost_crystal": 3}),
        _recipe("acc_permafrost_mana_siphon", "station_altar", {"mat_frost_capacitor": 4, "mat_permafrost_crystal": 4, "item_crystal_aether": 4}),
        _recipe("acc_boreal_aurora_wings", "station_workbench", {"mat_boreal_lens": 5, "mat_permafrost_crystal": 5, "item_bar_aether": 3}),
        _recipe("acc_skadi_valkyrie_wings", "station_altar", {"mat_glacial_plate": 5, "mat_aurora_circuit": 4, "mat_boreal_lens": 4, "item_shard_solar": 3}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
