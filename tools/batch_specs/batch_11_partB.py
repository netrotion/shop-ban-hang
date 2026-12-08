"""Batch 11 Part B — Kỹ Sư Tử Linh Động Cơ Hồn & Địa Ngục U Minh:
Necro-Engine Soul-Turbine Engineer Armors, Underworld Lich Regalia, Catacomb Class Sets,
Ectoplasm Bone-Turbine Jetpacks, Malphas Sovereign Bone-Wings & Underworld Equipment
(66 Unique Items · 66 Unique Recipes · 12 Complete 3-Piece Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 unique 4-ingredient crafting recipes using 8 Batch 11 materials + purely base-craftable non-boss items
  - `armor_sets`: 12 registered 3-piece set bonuses for `data/armor_sets_registry.json`
"""
from __future__ import annotations

import math
from typing import Any, Callable

from lib_expansion_archetypes import sculpt_chestplate, sculpt_greaves
from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_FLUTED_ARMOR,
    RELIEF_HARLEQUIN,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4, M5 = 1, 2, 3, 4, 5


# ==============================================================================
# NECRO-ENGINE CHESTPLATE & GREAVES ENHANCEMENT WRAPPERS
# Fixed shoulder prism-diode offset (`px_out = 15.0 if cstyle == "plate" else 14.4`,
# bezel at `px_out - 0.3`, diode at `px_out + 0.5`) so ALL 12 chestplates emit
# crisp shoulder + core EMI across FRT/SIDE/TOP/LOW (strictly M3 gems/diodes, ZERO cloth/bone!).
# ==============================================================================

def _make_necro_chest(params: dict[str, Any]) -> Callable[[ItemSculptBuilder, dict[str, int]], None]:
    p_copy = dict(params)
    cstyle = str(p_copy.get("chest_style", "plate"))

    def _build(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        sculpt_chestplate(sc, p_copy)
        # Lateral shoulder soul-prism diodes pushed cleanly outside pauldron shell (FRT/SIDE/TOP/LOW!)
        px_out = 15.0 if cstyle == "plate" else 14.4
        for sx in (-1.0, 1.0):
            sc.add_ring_torus(
                (sx * (px_out - 0.3), 18.6, 0.8), 2.5, 0.72, M2, 22,
                rot_mat=rot_y(sx * 90.0), n_seg=12, n_sides=6,
            )
            sc.add_faceted_gem((sx * (px_out + 0.5), 18.6, 0.8), (1.8, 2.4, 2.2), M3, 21, n_sides=6)
        # Proud front phylactery soul-core gem so FRT/TOP/LOW glow richly without excess bloom
        if cstyle in ("plate", "cloak"):
            sc.add_faceted_gem((0.0, 15.4, 5.9), (2.9, 3.6, 2.1), M3, 23, n_sides=8)
        elif cstyle == "reactor":
            sc.add_faceted_gem((0.0, 14.5, 6.2), (3.2, 3.2, 2.2), M3, 23, n_sides=8)
        elif cstyle == "boiler":
            sc.add_faceted_gem((0.0, 14.0, 6.1), (3.0, 3.0, 2.0), M3, 23, n_sides=6)

    return _build


def _make_necro_greaves(params: dict[str, Any]) -> Callable[[ItemSculptBuilder, dict[str, int]], None]:
    p_copy = dict(params)
    gstyle = str(p_copy.get("greave_style", "default"))

    def _build(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        sculpt_greaves(sc, p_copy)
        # Lateral shin phylactery crystal diodes + front knee rune-gems (strictly M3 gems/diodes!)
        for sx in (-4.4, 4.4):
            sgn = 1.0 if sx > 0 else -1.0
            sc.add_faceted_gem((sx, 14.5, 4.9), (2.0, 2.3, 1.7), M3, 21, n_sides=6)
            if gstyle in ("default", "plate"):
                out_x = sx + sgn * 3.1
                sc.add_beveled_box((out_x, 10.8, 0.4), (1.8, 5.2, 2.6), 0.45, M2, 22)
                sc.add_faceted_gem((out_x + sgn * 0.7, 10.8, 0.6), (1.6, 2.7, 1.7), M3, 23, n_sides=6)
            elif gstyle == "stride":
                out_x = sx + sgn * 2.8
                sc.add_faceted_gem((out_x, 12.2, 1.4), (1.6, 2.2, 1.6), M3, 23, n_sides=6)

    return _build


# ==============================================================================
# 12 BESPOKE HIGH-CONTRAST NECRO-ENGINE & UNDERWORLD HELM SCULPTORS
# (ZERO GLOWING CLOTH / BONE / FEATHERS / PARCHMENT / WOOD IN M3 · 12 ICONIC SILHOUETTES)
# ==============================================================================

def _sculpt_soul_engine_skull_visor_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horned Skull-Visor Engineer Helm: riveted bone-steel faceplate, swept bone horns & glowing teal brow gauges."""
    sc.sculpt_ellipsoid((0.0, 12.2, -0.2), (8.4, 8.0, 8.4), M1, 1, relief=RELIEF_BONE_VEIN)
    # Sculpted non-emissive ivory-bone skull mandible respirator guard across lower face (M2 bone!)
    sc.add_beveled_box((0.0, 6.2, 4.2), (10.2, 4.8, 6.4), 0.85, M2, 2, top_scale=0.84, relief=RELIEF_BONE_VEIN)
    for gx in (-2.6, 0.0, 2.6):
        sc.sculpt_capsule((gx, 4.6, 7.6), (gx, 8.2, 7.6), 0.75, 0.75, M4, 3)
    # Sweeping curved NON-EMISSIVE bone-ivory engineer bull-horns rising boldly from temples (M2 bone!)
    for sx in (-1.0, 1.0):
        horn = [(sx * 7.2, 15.2, 0.2), (sx * 12.2, 18.8, 1.2), (sx * 11.4, 25.4, 2.6)]
        sc.add_spline_tube(horn, [2.4, 1.9, 0.85], [2.1, 1.65, 0.75], M2, 4, n_rings=16, n_sides=8, relief=RELIEF_BONE_VEIN)
        # Side soul-pressure turbine drums + glowing soul-teal side gauge diodes (M3 hardware!)
        sc.sculpt_capsule((sx * 7.8, 11.4, -0.4), (sx * 10.8, 11.4, -0.4), 2.7, 2.4, M4, 5, flat_caps=True)
        sc.add_faceted_gem((sx * 11.2, 11.4, -0.4), (1.75, 2.2, 2.2), M3, 6, n_sides=6)
    # Armored triple-gauge skull visor brow rail + twin glowing soul-teal ocular lenses & forehead pressure crystal
    sc.add_beveled_box((0.0, 13.8, 6.6), (12.0, 4.6, 3.6), 0.75, M4, 7)
    for lx in (-3.6, 3.6):
        sc.add_ring_torus((lx, 13.6, 8.4), 2.55, 0.78, M2, 8, n_seg=14, n_sides=6)
        sc.add_faceted_gem((lx, 13.6, 9.0), (2.1, 2.1, 1.85), M3, 9, n_sides=8)
    sc.add_faceted_gem((0.0, 18.8, 5.2), (2.3, 2.8, 2.0), M3, 10, n_sides=6)


def _sculpt_ectoplasm_autoclave_diver_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Phylactery Autoclave Diving-Cowl Helm: heavy bolted verdigris dome, circular caged emerald porthole & chimney."""
    sc.sculpt_ellipsoid((0.0, 12.4, 0.0), (8.6, 8.4, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Heavy bolted brass autoclave neck collar ring
    sc.add_ring_torus((0.0, 5.6, 0.0), 8.2, 1.75, M2, 2, rot_mat=rot_x(88.0), n_seg=18, n_sides=6)
    # Oversized protruding circular brass autoclave viewing porthole with cross-bars & glowing emerald glass (M3!)
    sc.add_ring_torus((0.0, 13.0, 7.2), 5.2, 1.45, M2, 3, n_seg=18, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 13.0, 7.6), (4.5, 4.5, 2.3), M3, 4)
    sc.sculpt_capsule((-4.4, 13.0, 9.4), (4.4, 13.0, 9.4), 0.68, 0.68, M4, 5)
    sc.sculpt_capsule((0.0, 8.6, 9.4), (0.0, 17.4, 9.4), 0.68, 0.68, M4, 6)
    # Twin side pressurized valve portholes (visible cleanly on SIDE!) + dorsal brass relief chimney with glowing vent gem
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 8.6, 13.0, 0.2), 3.3, 1.05, M2, 7, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 9.5, 13.0, 0.2), (1.9, 2.5, 2.5), M3, 8, n_sides=6)
    sc.sculpt_capsule((0.0, 19.6, -1.6), (0.0, 26.2, -1.6), 2.5, 2.1, M2, 9, flat_caps=True)
    sc.add_ring_torus((0.0, 25.4, -1.6), 2.6, 0.78, M4, 10, rot_mat=rot_x(88.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 26.8, -1.6), (2.2, 1.8, 2.2), M3, 11, n_sides=8)


def _sculpt_soulsteel_exoskeleton_mandible_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Soulsteel Exoskeleton Helm: armored bone-steel jaw mandibles, twin dorsal exhaust fins & violet visor."""
    sc.sculpt_ellipsoid((0.0, 12.2, -0.4), (8.4, 7.8, 8.4), M1, 1, relief=RELIEF_BONE_VEIN)
    # Heavy articulated lower bone-steel skull jawplate + twin curved cheek mandible pincers (M4 bone/M2 steel!)
    sc.add_beveled_box((0.0, 5.8, 3.0), (10.8, 4.4, 7.2), 0.9, M4, 2, top_scale=0.86, relief=RELIEF_BONE_VEIN)
    for sx in (-1.0, 1.0):
        mandible = [(sx * 7.4, 8.6, 2.2), (sx * 8.2, 6.4, 6.4), (sx * 4.2, 5.2, 9.2)]
        sc.add_spline_tube(mandible, [1.9, 1.65, 1.05], [1.6, 1.4, 0.85], M2, 3, n_rings=14, n_sides=6)
        # Swept silver dorsal exoskeleton turbine fins framing the crown (M2 steel!)
        fin = [(sx * 4.2, 17.8, -1.0), (sx * 7.8, 23.6, -2.4), (sx * 5.8, 27.2, -4.6)]
        sc.add_spline_tube(fin, [2.1, 2.0, 0.95], [1.3, 1.25, 0.65], M2, 4, n_rings=14, n_sides=6)
        # Side temple targeting diodes (M3!)
        sc.add_faceted_gem((sx * 9.2, 13.4, 0.6), (1.85, 2.4, 2.1), M3, 5, n_sides=6)
    # Recessed hexagonal obsidian sensor bezel + blazing violet targeting visor & crown phylactery spire (M3!)
    sc.add_beveled_box((0.0, 13.4, 6.6), (11.8, 4.4, 3.2), 0.75, M2, 6)
    sc.sculpt_capsule((-4.8, 13.4, 8.2), (4.8, 13.4, 8.2), 1.65, 1.65, M3, 7)
    sc.add_crystal_prism((0.0, 19.0, 3.6), (0.0, 0.94, 0.34), 7.2, 2.25, M3, 8, n_sides=6)


def _sculpt_hellbone_dreadnought_greathelm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bone-Mandible Dreadnought Greathelm: tusked bone jaw-bevor, jagged crimson crest & blazing hellfire T-visor."""
    sc.sculpt_ellipsoid((0.0, 12.6, 0.0), (8.6, 8.4, 8.6), M1, 1, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, 6.4, 3.4), (11.8, 4.8, 7.6), 0.95, M4, 2, top_scale=0.86)
    # Massive curved non-emissive ivory bone boar-tusks jutting upward from both jaw cheeks (M2 bone!)
    for sx in (-1.0, 1.0):
        tusk = [(sx * 5.8, 6.4, 5.6), (sx * 10.2, 10.6, 6.6), (sx * 11.4, 17.6, 4.2)]
        sc.add_spline_tube(tusk, [2.2, 1.9, 0.85], [2.0, 1.7, 0.72], M2, 3, n_rings=16, n_sides=8, relief=RELIEF_BONE_VEIN)
        # Temple hellfire heat-vent gems (M3!)
        sc.add_faceted_gem((sx * 8.8, 13.2, 0.4), (1.8, 2.4, 2.0), M3, 4, n_sides=6)
    # Jagged spiked dorsal bone-steel mohawk crest running front-to-back over crown
    for si, (cz, ch) in enumerate([(4.6, 7.8), (0.6, 9.2), (-3.4, 7.6)]):
        sc.add_crystal_prism((0.0, 18.8, cz), (0.0, 0.96, cz * 0.04), ch, 2.1, M2 if si == 1 else M1, 5 + si, n_sides=4)
    # Blazing hellfire-crimson T-visor + central brow soul-ruby (M3!)
    sc.sculpt_capsule((-5.2, 13.0, 8.0), (5.2, 13.0, 8.0), 1.6, 1.6, M3, 8)
    sc.sculpt_capsule((0.0, 8.4, 8.2), (0.0, 13.6, 8.2), 1.4, 1.4, M3, 9)
    sc.add_faceted_gem((0.0, 18.6, 6.2), (2.4, 3.0, 2.0), M3, 10, n_sides=8)


def _sculpt_soulhunter_gasmask_cowl_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grave-Warden Gasmask Hunter Hood: non-emissive shroud cowl, twin bronze filter canisters & glowing emerald eyes."""
    # Non-emissive draped grave-shroud cowl & swept hood tail (strictly M1/M4 — ZERO M3 cloth!)
    sc.sculpt_ellipsoid((0.0, 12.6, -0.8), (8.4, 8.0, 8.8), M1, 1, relief=RELIEF_BROCADE)
    tail = [(0.0, 17.0, -2.4), (0.0, 21.6, -6.6), (0.0, 23.8, -10.4)]
    sc.add_spline_tube(tail, [5.4, 3.5, 1.25], [4.8, 3.1, 1.1], M1, 2, n_rings=14, n_sides=8, relief=RELIEF_BROCADE)
    # Leather respirator snout + twin angled bronze grave-mist filter drums jutting from lower cheeks!
    sc.sculpt_capsule((0.0, 7.6, 5.4), (0.0, 6.2, 9.8), 3.3, 2.8, M4, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 6.2, 9.8), 2.9, 0.75, M2, 4, n_seg=14, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 7.2, 4.8), (sx * 8.6, 5.4, 7.2), 2.5, 2.6, M2, 5, flat_caps=True)
        sc.add_ring_torus((sx * 8.6, 5.4, 7.2), 2.75, 0.68, M4, 6, rot_mat=rot_y(sx * 58.0), n_seg=14, n_sides=6)
        # Oversized protruding emerald rangefinder gasmask goggles (M3 lenses!) + temple sensor diodes
        sc.add_ring_torus((sx * 3.6, 13.0, 7.2), 2.85, 0.92, M2, 7, n_seg=16, n_sides=6)
        sc.add_faceted_gem((sx * 3.6, 13.0, 8.0), (2.4, 2.4, 1.9), M3, 8, n_sides=8)
        sc.add_faceted_gem((sx * 8.8, 13.4, 0.8), (1.75, 2.2, 1.9), M3, 9, n_sides=6)
    sc.add_faceted_gem((0.0, 18.6, 5.8), (2.1, 2.6, 1.8), M3, 10, n_sides=6)


def _sculpt_malphas_phylactery_crown_hood(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Malphas Spectral Crown-Hood: non-emissive void hood crowned by 5-spire bone diadem & 3 violet soul-crystals."""
    # Draped non-emissive void-purple lich hood (STRICTLY M1/M4 — ZERO M3 cloth!)
    sc.sculpt_ellipsoid((0.0, 11.4, -0.4), (8.2, 7.6, 8.2), M1, 1, relief=RELIEF_BROCADE)
    hood_peak = [(0.0, 16.0, -1.2), (0.0, 21.8, -4.0), (0.0, 26.8, -7.4), (0.0, 27.0, -10.2)]
    sc.add_spline_tube(hood_peak, [6.2, 4.3, 2.3, 0.95], [5.6, 3.9, 2.0, 0.85], M1, 2, n_rings=16, n_sides=10, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 11.8, 4.8), 6.9, 1.5, M4, 3, rot_mat=rot_x(10.0), n_seg=18, n_sides=8)
    # Skeletal 5-spire non-emissive skull-cream crown diadem bolted cleanly around brow (M2 bone!)
    sc.add_ring_torus((0.0, 16.8, 0.4), 8.2, 1.35, M2, 4, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    for si, (ang_deg, slen) in enumerate([(-60.0, 6.8), (-30.0, 8.0), (0.0, 9.8), (30.0, 8.0), (60.0, 6.8)]):
        ar = math.radians(ang_deg)
        dx, dy = math.sin(ar), math.cos(ar)
        sc.add_crystal_prism((dx * 6.0, 17.2 + dy * 1.2, 1.8), (dx * 0.72, dy, 0.14), slen, 1.65, M2, 5 + si, n_sides=4)
    # Three proud glowing lich-violet phylactery soul-crystals (front + twin temples!) + glowing eyes (ONLY M3!)
    sc.add_crystal_prism((0.0, 18.8, 6.2), (0.0, 0.92, 0.38), 7.4, 2.45, M3, 10, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 7.8, 15.6, 1.4), (sx * 0.48, 0.86, 0.14), 5.8, 1.9, M3, 11, n_sides=6)
        sc.sculpt_ellipsoid((sx * 2.9, 12.2, 7.6), (2.1, 1.45, 1.5), M3, 12)


def _sculpt_ossuary_antler_diadem_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ossuary Necrolord Bone-Antler Helm: branching non-emissive bone antlers, iron circlet & glowing soul-teal gem."""
    sc.sculpt_ellipsoid((0.0, 11.6, 0.0), (8.0, 7.6, 8.0), M1, 1, relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 7.8, 0.0), 7.2, 7.6, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 16.4, 0.2), 8.2, 1.35, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Branching NON-EMISSIVE ivory bone antlers sweeping dramatically outward & upward (STRICTLY M2 bone!)
    for sx in (-1.0, 1.0):
        main_ant = [(sx * 6.4, 16.8, 0.2), (sx * 11.4, 21.0, -0.8), (sx * 13.0, 27.6, -1.6)]
        sc.add_spline_tube(main_ant, [2.0, 1.65, 0.8], [1.8, 1.45, 0.7], M2, 4, n_rings=14, n_sides=8, relief=RELIEF_BONE_VEIN)
        tine_in = [(sx * 9.6, 19.6, -0.4), (sx * 7.8, 25.0, 1.4)]
        sc.add_spline_tube(tine_in, [1.45, 0.72], [1.3, 0.65], M2, 5, n_rings=10, n_sides=6)
        tine_out = [(sx * 11.8, 23.0, -1.0), (sx * 14.6, 24.4, 1.2)]
        sc.add_spline_tube(tine_out, [1.3, 0.65], [1.15, 0.6], M2, 6, n_rings=8, n_sides=6)
        # Side temple soul-lantern crystals (M3 gems!)
        sc.add_faceted_gem((sx * 8.6, 12.6, 1.2), (1.85, 2.5, 2.0), M3, 7, n_sides=6)
    # Tall diamond-faceted soul-teal phylactery gem nested squarely at the forehead + luminous teal brow slit
    sc.add_crystal_prism((0.0, 17.6, 5.2), (0.0, 0.94, 0.34), 8.4, 2.5, M3, 8, n_sides=6)
    sc.sculpt_capsule((-4.8, 12.0, 7.6), (4.8, 12.0, 7.6), 1.5, 1.5, M3, 9)


def _sculpt_styx_phantom_mask_cowl(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Styx Phantom Assassin Mask-Cowl: stealth hood, swept silver scythe-fins & glowing styx-cyan assassin eye-slits."""
    sc.sculpt_ellipsoid((0.0, 12.2, -0.6), (7.8, 7.6, 8.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Angular metallic half-skull ninja faceguard covering lower jaw
    sc.add_beveled_box((0.0, 6.8, 3.6), (10.4, 5.2, 6.8), 0.85, M4, 2, top_scale=0.82)
    sc.add_beveled_box((0.0, 14.6, 7.4), (2.2, 7.0, 2.0), 0.45, M2, 3)
    # Swept twin silver rear scythe-blade fins rising sharply behind temples (M2 silver!)
    for sx in (-1.0, 1.0):
        scythe = [(sx * 6.8, 11.4, 1.2), (sx * 11.2, 17.4, -1.6), (sx * 9.8, 25.8, -3.4), (sx * 5.6, 27.6, -2.0)]
        sc.add_spline_tube(scythe, [1.8, 2.1, 1.6, 0.75], [1.2, 1.35, 1.0, 0.5], M2, 4, n_rings=16, n_sides=6)
        sc.add_faceted_gem((sx * 10.6, 17.6, -1.0), (1.8, 2.3, 1.9), M3, 5, n_sides=6)
        # Angled glowing styx-cyan assassin eye-slits (M3!)
        sc.sculpt_capsule((sx * 1.4, 12.6, 7.9), (sx * 5.4, 13.8, 7.1), 1.45, 1.25, M3, 6)
    sc.add_faceted_gem((0.0, 18.8, 6.6), (2.5, 3.1, 2.0), M3, 7, n_sides=6)


def _sculpt_underworld_aegis_cathedral_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sanctified Underworld Paladin Greathelm: Gothic tomb-cathedral arch crest, gilded steel wings & gold cruciform visor."""
    sc.sculpt_ellipsoid((0.0, 12.6, -0.2), (8.6, 8.4, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 6.4, 3.6), (11.8, 5.0, 7.6), 1.0, M4, 2, top_scale=0.86)
    # Gothic pointed cathedral crest fin running front-to-back + semicircular tomb halo behind crown (M2 gold!)
    sc.add_beveled_box((0.0, 21.8, 0.4), (3.2, 8.4, 11.2), 0.75, M2, 3, top_scale=0.68)
    halo = [(-8.8, 15.6, -2.6), (-7.0, 22.8, -2.6), (0.0, 26.8, -2.6), (7.0, 22.8, -2.6), (8.8, 15.6, -2.6)]
    sc.add_spline_tube(halo, [1.5, 1.7, 1.9, 1.7, 1.5], [1.2, 1.35, 1.5, 1.35, 1.2], M2, 4, n_rings=18, n_sides=8)
    # Blazing sanctum-gold crown crystal, cruciform visor & flanking temple shield-diodes (ONLY M3!)
    sc.add_faceted_gem((0.0, 22.6, 5.0), (2.8, 3.2, 2.2), M3, 5, n_sides=8)
    sc.sculpt_capsule((-5.2, 13.0, 8.0), (5.2, 13.0, 8.0), 1.55, 1.55, M3, 6)
    sc.sculpt_capsule((0.0, 8.6, 8.2), (0.0, 13.8, 8.2), 1.35, 1.35, M3, 7)
    for sx in (-1.0, 1.0):
        sc.add_faceted_gem((sx * 9.0, 13.4, 1.2), (1.85, 2.4, 2.0), M3, 8, n_sides=6)


def _sculpt_requiem_wraith_opera_hood(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wraith Opera-Hood: non-emissive royal-velvet opera hood, asymmetric ivory masquerade half-mask & magenta gems."""
    # Deep draped non-emissive velvet opera hood & pleated mantle rim (STRICTLY M1/M5 — ZERO M3 cloth!)
    sc.sculpt_ellipsoid((0.0, 12.0, -0.6), (8.4, 8.0, 8.6), M1, 1, relief=RELIEF_HARLEQUIN)
    flange = [(-11.4, 14.2, -0.4), (-9.6, 21.8, -0.2), (0.0, 25.4, 0.2), (9.6, 21.8, -0.2), (11.4, 14.2, -0.4)]
    sc.add_spline_tube(flange, [2.2, 3.0, 3.4, 3.0, 2.2], [1.6, 2.0, 2.2, 2.0, 1.6], M5, 2, n_rings=22, n_sides=8, relief=RELIEF_BROCADE)
    # Asymmetric carved ivory-bone opera half-mask on right face + rose-gold lyre-scroll trim (M4 bone/M2 gold!)
    sc.sculpt_ellipsoid((2.8, 12.4, 6.0), (5.0, 5.6, 3.2), M4, 3)
    sc.add_ring_torus((0.0, 16.8, 0.8), 8.2, 1.15, M2, 4, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    # Three upright brass-and-bone miniature acoustic pipe spires on left temple
    for pi, (py, ph) in enumerate([(18.8, 4.6), (20.2, 6.2), (19.0, 4.2)]):
        sc.sculpt_capsule((-6.2 + pi * 1.4, 16.4, 1.6), (-6.2 + pi * 1.4, py + ph * 0.5, 1.6), 0.9, 0.9, M2, 5 + pi, flat_caps=True)
    # Proud glowing requiem-magenta brow brooch crystal, twin opera-eye gems & lateral jewel pins (ONLY M3!)
    sc.add_faceted_gem((0.0, 20.6, 5.2), (2.9, 3.4, 2.2), M3, 8, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 3.0, 12.6, 8.2), (1.95, 1.4, 1.5), M3, 9)
        sc.add_faceted_gem((sx * 9.8, 14.8, 1.0), (1.85, 2.2, 1.9), M3, 10, n_sides=6)


def _sculpt_embalmer_plague_beak_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Embalmer Alchemist-Reaper Beaked Mask Helm: riveted plague-doctor beak, glowing lime lenses & temple vials."""
    sc.sculpt_ellipsoid((0.0, 12.4, -0.8), (8.2, 7.8, 8.2), M1, 1, relief=RELIEF_BONE_VEIN)
    # Wide turned-down dark leather embalmer hat-brim ring (non-emissive M4 leather!)
    sc.add_ring_torus((0.0, 17.6, -0.6), 9.6, 1.75, M4, 2, rot_mat=rot_x(84.0), n_seg=20, n_sides=8)
    # Iconic elongated curved brass-riveted plague-doctor beak jutting forward & slightly downward (M2 brass!)
    beak = [(0.0, 11.4, 5.4), (0.0, 9.6, 9.8), (0.0, 6.4, 13.0)]
    sc.add_spline_tube(beak, [3.6, 2.4, 0.9], [3.2, 2.1, 0.8], M2, 3, n_rings=14, n_sides=6)
    # Twin temple glass ectoplasm-lime distillation vials + glowing circular alchemist spectacle eyes (M3!)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 9.0, 8.8, -0.2), (sx * 9.0, 15.2, -0.2), 2.45, 2.45, M3, 4, flat_caps=True)
        for ry in (9.2, 14.8):
            sc.add_ring_torus((sx * 9.0, ry, -0.2), 2.75, 0.72, M2, 5, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx * 3.6, 13.6, 6.8), 2.65, 0.88, M2, 6, n_seg=16, n_sides=6)
        sc.add_faceted_gem((sx * 3.6, 13.6, 7.6), (2.2, 2.2, 1.8), M3, 7, n_sides=8)
    sc.add_faceted_gem((0.0, 21.0, 1.4), (2.3, 2.6, 2.1), M3, 8, n_sides=6)


def _sculpt_chronocrypt_tomb_dial_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Chronocrypt Warden Sun-Arch Helm: bolted bronze tomb-arch, carved bone cheekplates & glowing cyan brow dial."""
    sc.sculpt_ellipsoid((0.0, 11.8, 0.0), (8.2, 7.6, 8.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Carved ivory-bone tomb-pillar cheekguards framing jaw (non-emissive M4 bone!)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 5.6, 7.4, 4.4), (3.4, 6.6, 4.2), 0.65, M4, 2)
    # Bolted semicircular bronze crypt-meridian arch anchored firmly to temple pistons (NOT a floating gimbal orb!)
    arch = [(-9.6, 13.2, -1.4), (-8.8, 20.8, -1.4), (0.0, 26.2, -1.4), (8.8, 20.8, -1.4), (9.6, 13.2, -1.4)]
    sc.add_spline_tube(arch, [1.85, 2.05, 2.25, 2.05, 1.85], [1.45, 1.65, 1.8, 1.65, 1.45], M2, 3, n_rings=22, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 7.8, 13.0, -0.4), (sx * 10.6, 13.0, -1.4), 2.1, 1.85, M2, 4, flat_caps=True)
        sc.add_faceted_gem((sx * 10.8, 13.0, -1.4), (1.85, 2.25, 2.0), M3, 5, n_sides=6)
    # Crown obelisk crystal spire + glowing styx-cyan brow sundial gem & curved visor bar (ONLY M3!)
    sc.add_crystal_prism((0.0, 26.0, -1.4), (0.0, 1.0, 0.0), 4.6, 1.95, M3, 6, n_sides=6)
    sc.add_ring_torus((0.0, 17.6, 5.4), 3.6, 0.95, M2, 7, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 17.6, 6.2), (2.75, 2.75, 1.95), M3, 8, n_sides=6)
    sc.sculpt_capsule((-4.8, 12.0, 7.8), (4.8, 12.0, 7.8), 1.5, 1.5, M3, 9)


# ==============================================================================
# 30 BESPOKE 3D NECRO-ENGINE & UNDERWORLD ACCESSORY & WING SCULPTORS
# (ZERO FORBIDDEN SHAPES · ZERO GLOWING CLOTH/BONE/FEATHERS/PARCHMENT/WOOD · MAX 1 RING!)
# ==============================================================================

def _sculpt_ectoplasm_optic_goggles(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy Riveted Ectoplasm Engineer Goggles with twin asymmetric bone-brass lens barrels & glowing teal optics."""
    strap = [(-11.2, 13.4, -2.4), (-6.8, 19.4, 0.8), (0.0, 20.4, 2.0), (6.8, 19.4, 0.8), (11.2, 13.4, -2.4)]
    sc.add_spline_tube(strap, [1.95, 2.35, 2.45, 2.35, 1.95], [1.55, 1.85, 1.95, 1.85, 1.55], M4, 1, n_rings=18, n_sides=8)
    sc.add_beveled_box((0.0, 17.8, 2.4), (10.0, 2.8, 3.2), 0.6, M2, 2)
    sc.add_beveled_box((0.0, 7.2, 1.4), (8.8, 2.6, 3.2), 0.6, M4, 3)
    # Left large octagonal phylactery lens barrel (M3 soul-teal optic!)
    sc.add_ring_torus((-4.8, 12.8, 2.8), 4.7, 1.45, M1, 4, n_seg=8, n_sides=6)
    sc.add_ring_torus((-4.8, 12.8, 4.4), 4.4, 0.95, M2, 5, n_seg=8, n_sides=6)
    sc.add_faceted_gem((-4.8, 12.8, 5.5), (3.8, 3.8, 2.5), M3, 6, n_sides=8)
    # Right extended telescopic soul-scanner turret ocular + twin lateral calibration diodes
    sc.sculpt_capsule((4.8, 12.8, 1.6), (4.8, 12.8, 6.2), 4.3, 4.5, M1, 7, flat_caps=True)
    sc.add_ring_torus((4.8, 12.8, 6.0), 4.7, 1.05, M2, 8, n_seg=18, n_sides=6)
    sc.add_faceted_gem((4.8, 12.8, 7.0), (3.5, 3.5, 2.4), M3, 9, n_sides=8)
    for sx in (-9.6, 9.6):
        sc.add_faceted_gem((sx, 13.0, 2.8), (1.95, 2.4, 2.0), M3, 10, n_sides=6)


def _sculpt_soul_pressure_gauge_belt(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored Necro-Engine Utility Belt with oversized circular soul-pressure dial buckle & twin ectoplasm capsules."""
    sc.add_beveled_box((0.0, 12.6, -1.2), (22.8, 7.6, 4.2), 0.9, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((-11.0, 16.0, 0.8), (11.0, 16.0, 0.8), 1.05, 1.05, M2, 2)
    sc.sculpt_capsule((-11.0, 9.2, 0.8), (11.0, 9.2, 0.8), 1.05, 1.05, M2, 3)
    # Central oversized brass circular pressure-gauge buckle with glowing emerald dial face & metallic needle!
    sc.add_ring_torus((0.0, 13.2, 2.4), 5.8, 1.6, M2, 4, n_seg=18, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 13.2, 3.2), (4.6, 4.6, 2.2), M3, 5)
    sc.sculpt_capsule((0.0, 13.2, 5.2), (2.8, 15.8, 5.2), 0.72, 0.52, M4, 6)
    sc.sculpt_ellipsoid((0.0, 13.2, 5.4), (1.2, 1.2, 0.9), M1, 7)
    # Twin hip ectoplasm-fuel cylinders clamped in brass brackets with exposed glowing emerald tops/sides!
    for sx in (-8.8, 8.8):
        sc.sculpt_capsule((sx, 8.8, 1.4), (sx, 16.4, 1.4), 2.75, 2.75, M1, 8, flat_caps=True)
        sc.add_ring_torus((sx, 12.6, 1.4), 3.05, 0.82, M2, 9, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 17.2, 1.4), (2.15, 2.0, 2.15), M3, 10, n_sides=6)
        sc.add_faceted_gem((sx + (2.5 if sx > 0 else -2.5), 12.6, 1.8), (1.65, 2.3, 1.85), M3, 11, n_sides=6)


def _sculpt_necro_capacitor_bandolier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Diagonal Armored Grave-Chain Bandolier carrying 3 angled cylindrical soul-capacitor urns & glowing violet caps."""
    strap = [(-10.4, 22.8, -0.4), (-4.2, 16.8, 0.6), (2.8, 10.6, 0.8), (9.8, 4.6, -0.2)]
    sc.add_spline_tube(strap, [2.7, 3.3, 3.3, 2.7], [1.65, 2.05, 2.05, 1.65], M4, 1, n_rings=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((-10.2, 23.0, -0.2), 2.9, 0.95, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((9.6, 4.8, 0.2), (5.0, 4.6, 3.4), 0.75, M2, 3, rot_mat=rot_z(-42.0))
    # Glowing violet relay indicator gem on lower hip clasp (clearly visible on SIDE & FRT!)
    sc.add_faceted_gem((10.4, 5.2, 1.8), (2.1, 2.3, 2.1), M3, 12, n_sides=6)
    for idx, (cx, cy) in enumerate([(-4.6, 17.6), (0.4, 13.0), (5.4, 8.4)]):
        rm = rot_z(48.0)
        p0 = rm @ (-3.8, 0.0, 0.0)
        p1 = rm @ (3.8, 0.0, 0.0)
        sc.sculpt_capsule(
            (cx + float(p0[0]), cy + float(p0[1]), 2.6),
            (cx + float(p1[0]), cy + float(p1[1]), 2.6),
            2.2, 2.2, M1, 4 + idx, flat_caps=True,
        )
        sc.add_ring_torus((cx, cy, 2.6), 2.5, 0.74, M2, 7, rot_mat=rm @ rot_y(90.0), n_seg=14, n_sides=6)
        pt_hi = rm @ (4.6, 0.0, 0.0)
        sc.add_crystal_prism(
            (cx + float(pt_hi[0]) * 0.80, cy + float(pt_hi[1]) * 0.80, 2.8),
            (float(pt_hi[0]) / 4.6, float(pt_hi[1]) / 4.6, 0.22),
            4.3, 2.0, M3, 8 + idx, n_sides=6,
        )
    sc.sculpt_capsule((-9.2, 8.4, -1.6), (8.6, 19.6, -1.6), 1.6, 1.6, M2, 11)


def _sculpt_ectoplasm_bone_turbine_jetpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Ectoplasm Bone-Turbine Jetpack: twin ribbed bone-steel thruster cylinders, dorsal soul-gauge & teal plumes."""
    # Central dorsal soul-furnace gearbox + glowing soul-teal pressure dial (ONLY gauge & exhaust plumes in M3!)
    sc.add_beveled_box((0.0, 14.8, 0.0), (8.4, 12.0, 5.8), 1.2, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((0.0, 15.2, 3.0), 3.3, 0.9, M2, 2, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 15.2, 3.8), (2.7, 3.1, 2.1), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Twin vertical pressurized soul-steel turbine cylinders banded with NON-EMISSIVE ivory bone ribs (M1/M2!)
        sc.sculpt_capsule((sx * 6.8, 8.8, -0.4), (sx * 6.8, 22.8, -0.4), 3.35, 3.1, M1, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (11.4, 15.6, 19.8):
            sc.add_ring_torus((sx * 6.8, ry, -0.4), 3.65, 0.92, M2, 5, rot_mat=rot_x(88.0), n_seg=14, n_sides=6)
        # Swept curved bone-blade dorsal stabilizer fins (STRICTLY M2 non-emissive bone!)
        fin = [(sx * 9.2, 17.8, -0.4), (sx * 13.8, 22.4, -1.2), (sx * 14.2, 26.8, -1.8)]
        sc.add_spline_tube(fin, [2.1, 1.85, 0.9], [1.3, 1.15, 0.6], M2, 6, n_rings=12, n_sides=6)
        # Glowing top ectoplasm intake dome + blazing downward soul-teal jet exhaust cones (M3!)
        sc.sculpt_ellipsoid((sx * 6.8, 23.6, -0.4), (2.25, 1.65, 2.25), M3, 7)
        sc.add_crystal_prism((sx * 6.8, 8.0, -0.4), (0.0, -1.0, 0.0), 7.4, 2.9, M3, 8, n_sides=6)


def _sculpt_wraith_rib_glider_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Spectral Wraith-Rib Glider Wings: curved non-emissive bone-rib spars, dark shroud vanes & emerald crystal nodes."""
    # Central dorsal vertebral spine hub + glowing emerald phylactery heart (ZERO glowing bone/shroud in M3!)
    sc.add_beveled_box((0.0, 14.2, 0.0), (7.6, 12.8, 5.4), 1.2, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.6, 0.95, M2, 2, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.9), (3.0, 3.8, 2.3), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Sweeping NON-EMISSIVE bone-ivory upper glider spar + lower curved rib-strut (strictly M2 bone!)
        spar_hi = [(sx * 2.6, 17.6, 0.0), (sx * 9.0, 25.8, -0.5), (sx * 14.6, 28.0, -1.0)]
        sc.add_spline_tube(spar_hi, [2.4, 2.1, 1.15], [1.65, 1.45, 0.82], M2, 4, n_rings=16, n_sides=8, relief=RELIEF_BONE_VEIN)
        spar_lo = [(sx * 2.6, 9.2, 0.0), (sx * 8.4, 8.6, -0.6), (sx * 13.0, 13.6, -1.0)]
        sc.add_spline_tube(spar_lo, [1.85, 1.65, 0.95], [1.3, 1.15, 0.65], M2, 5, n_rings=14, n_sides=6)
        # Three full NON-EMISSIVE dark-shroud & verdigris glider airfoil panels (STRICTLY M1/M5 — ZERO M3 cloth!)
        for pi, (px, py, pw, ph, ang, mat_p) in enumerate([
            (6.2, 16.4, 4.8, 12.2, 26.0, M1),
            (10.2, 18.8, 4.8, 13.0, 28.0, M5),
            (13.2, 16.2, 3.8, 10.6, 22.0, M1),
        ]):
            sc.add_beveled_box(
                (sx * px, py, -0.7), (pw, ph, 1.65), 0.38, mat_p, 6 + pi,
                rot_mat=rot_z(sx * ang), relief=RELIEF_BROCADE,
            )
        # Glowing emerald phylactery gem-nodes socketed along the leading metal-bone spar (ONLY gems in M3!)
        sc.add_crystal_prism((sx * 7.6, 23.0, 0.4), (sx * 0.36, 0.92, 0.14), 5.0, 1.8, M3, 9, n_sides=6)
        sc.add_faceted_gem((sx * 14.4, 27.6, -0.6), (2.35, 2.35, 2.1), M3, 10, n_sides=6)
        sc.add_faceted_gem((sx * 12.6, 13.4, -0.4), (2.0, 2.0, 1.9), M3, 11, n_sides=6)


def _sculpt_soul_compass_pocket_watch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hinged Brass & Obsidian Soul-Compass Pocket Watch with open crown lid, glowing teal dial & 4 rim jewels."""
    # Heavy solid circular pocket-watch casing (NOT a floating gimbal orb!)
    sc.sculpt_ellipsoid((0.0, 11.4, -0.8), (9.0, 9.0, 3.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 11.4, 0.8), 9.0, 1.7, M2, 2, n_seg=22, n_sides=8)
    # Hinged open upper brass watch-lid angled backward + pocket bail ring at crown
    sc.sculpt_ellipsoid((0.0, 22.2, -3.2), (6.4, 4.4, 2.0), M2, 3, local_rot=rot_x(-38.0))
    sc.add_ring_torus((0.0, 25.8, -1.6), 2.5, 0.9, M2, 4, n_seg=14, n_sides=6)
    # Glowing recessed soul-teal compass dial face + dark-steel needle pointer + 4 cardinal rim sighting gems (M3!)
    sc.sculpt_ellipsoid((0.0, 11.4, 2.2), (6.4, 6.4, 1.8), M3, 5)
    sc.sculpt_capsule((-4.2, 8.6, 4.0), (4.2, 14.2, 4.0), 0.85, 0.65, M4, 6)
    sc.sculpt_ellipsoid((0.0, 11.4, 4.2), (1.5, 1.5, 1.1), M2, 7)
    for ang_deg in (0.0, 90.0, 180.0, 270.0):
        ar = math.radians(ang_deg)
        sc.add_faceted_gem((math.cos(ar) * 9.8, 11.4 + math.sin(ar) * 9.8, 1.0), (1.75, 1.75, 1.75), M3, 8, n_sides=6)


def _sculpt_skeletal_steel_gauntlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Articulated Skeletal Soulsteel Gauntlet with bone-ribbed fingers, clawed thumb & emerald forearm core."""
    sc.sculpt_capsule((-0.8, 3.8, 0.0), (-0.4, 11.4, 0.0), 5.6, 4.8, M4, 1, flat_caps=True, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((-0.7, 5.4, 0.0), 5.9, 1.25, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-0.4, 11.2, 0.0), 5.2, 1.05, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((0.2, 15.2, 0.4), (10.6, 6.4, 5.6), 1.25, M1, 4, rot_mat=rot_z(-4.0), relief=RELIEF_BONE_VEIN)
    thumb = [(-4.4, 13.8, 1.2), (-8.6, 16.6, 2.0), (-9.0, 21.0, 2.2)]
    sc.add_spline_tube(thumb, [2.1, 1.9, 1.2], [1.75, 1.6, 1.0], M2, 5, n_rings=10, n_sides=8)
    for fi, (fx, fh) in enumerate([(-3.2, 24.6), (-0.8, 26.2), (1.8, 25.6), (4.2, 23.4)]):
        finger = [(fx, 17.8, 0.6), (fx + 0.3, (17.8 + fh) * 0.52, 1.8), (fx + 0.4, fh, 0.6)]
        sc.add_spline_tube(finger, [1.55, 1.4, 1.0], [1.4, 1.25, 0.9], M2 if fi % 2 == 0 else M1, 6 + fi, n_rings=10, n_sides=8)
    # Three glowing emerald phylactery conduit crystals along outer forearm + knuckle rune-gem bar (M3!)
    for py in (6.4, 9.2, 12.0):
        sc.add_crystal_prism((4.6, py, 2.6), (0.65, 0.25, 0.72), 4.0, 1.55, M3, 10, n_sides=6)
    sc.sculpt_capsule((-3.8, 17.2, 3.4), (4.2, 17.2, 3.4), 1.35, 1.35, M3, 11)
    sc.add_faceted_gem((-0.6, 8.6, 5.0), (2.5, 2.8, 1.9), M3, 12, n_sides=6)


def _sculpt_spectral_spur_boots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall Soulsteel Greave Boot with non-emissive bone-wing heel spur & glowing soul-teal thruster exhaust."""
    sc.add_beveled_box((4.0, 4.0, 0.0), (13.8, 2.8, 7.2), 0.7, M4, 1)
    sc.sculpt_ellipsoid((5.6, 6.8, 0.0), (6.8, 3.4, 4.4), M1, 2, relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((1.8, 6.8, 0.0), (2.0, 21.4, 0.0), 3.8, 4.3, M1, 3, flat_caps=True, relief=RELIEF_BONE_VEIN)
    for ry in (10.6, 15.6, 20.4):
        sc.add_ring_torus((2.0, ry, 0.0), 4.6, 1.05, M2, 4, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Swept curved bone-steel heel fins (strictly M2/M1 non-emissive!)
    for fi, (y0, x1, y1, mat_w) in enumerate([(16.6, -10.2, 24.4, M2), (12.4, -10.8, 16.8, M1)]):
        wing = [(-1.4, y0, 0.0), (-5.8, (y0 + y1) * 0.5 + 1.0, 0.0), (x1, y1, 0.0)]
        sc.add_spline_tube(wing, [2.0, 1.85, 0.85], [1.15, 1.0, 0.55], mat_w, 5 + fi, n_rings=12, n_sides=8)
    # Glowing soul-teal heel nozzle exhaust cone, ankle phylactery gem & shin crystal (ONLY M3!)
    sc.sculpt_capsule((-2.2, 8.2, 0.0), (-6.8, 7.4, 0.0), 2.3, 2.6, M2, 7, flat_caps=True)
    sc.add_crystal_prism((-6.8, 7.4, 0.0), (-0.95, -0.32, 0.0), 5.6, 2.2, M3, 8, n_sides=6)
    sc.add_faceted_gem((2.4, 15.6, 4.4), (2.2, 2.6, 1.8), M3, 9, n_sides=8)
    sc.add_faceted_gem((6.0, 13.4, 0.0), (1.9, 2.4, 2.2), M3, 10, n_sides=6)


def _sculpt_bone_rib_tower_shield(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled 3/4 Bone-Rib Tower Shield: obsidian slab braced by 3 curved non-emissive bone ribs & glowing violet core."""
    rm = rot_y(24.0) @ rot_x(-6.0)
    sc.add_beveled_box((-1.6, 13.4, 0.0), (14.4, 21.6, 4.2), 1.4, M1, 1, rot_mat=rm, top_scale=0.88, relief=RELIEF_BONE_VEIN)
    # Three bold curved NON-EMISSIVE ivory-bone ribcage braces wrapping horizontally across shield face (M2 bone!)
    for ri, ry in enumerate((7.2, 13.4, 19.6)):
        pL = rm @ (-7.6, ry - 13.4, 1.2)
        pM = rm @ (0.0, ry - 13.4, 3.6)
        pR = rm @ (7.6, ry - 13.4, 1.2)
        rib = [
            (-1.6 + float(pL[0]), 13.4 + float(pL[1]), float(pL[2])),
            (-1.6 + float(pM[0]), 13.4 + float(pM[1]), float(pM[2])),
            (-1.6 + float(pR[0]), 13.4 + float(pR[1]), float(pR[2])),
        ]
        sc.add_spline_tube(rib, [1.55, 1.95, 1.55], [1.3, 1.65, 1.3], M2, 2 + ri, n_rings=14, n_sides=8, relief=RELIEF_BONE_VEIN)
    # Proud central faceted lich-violet phylactery shield-core + upper/lower spine crystal runes (ONLY M3!)
    sdir = rm @ (0.0, 0.0, 1.0)
    for py, plen, prad in ((18.2, 5.4, 2.0), (13.4, 8.2, 3.0), (8.6, 5.4, 2.0)):
        pt = rm @ (0.0, py - 13.4, 2.4)
        sc.add_crystal_prism(
            (-1.4 + float(pt[0]), 13.4 + float(pt[1]), float(pt[2])),
            (float(sdir[0]), float(sdir[1]), float(sdir[2])),
            plen, prad, M3, 6, n_sides=6, tip_frac=0.58,
        )
    sc.add_ring_torus((-0.2, 13.4, 2.4), 4.2, 1.1, M4, 7, rot_mat=rm, n_seg=6, n_sides=6)


def _sculpt_underworld_obsidian_bulwark(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Underworld Obsidian Tomb-Gate Bulwark with twin bronze arch pillars & blazing ember furnace slit."""
    sc.add_beveled_box((0.0, 13.2, 0.0), (16.2, 21.0, 4.8), 1.6, M1, 1, top_scale=0.84, relief=RELIEF_BONE_VEIN)
    sc.sculpt_ellipsoid((0.0, 22.8, 0.4), (7.6, 3.4, 3.2), M2, 2)
    sc.add_beveled_box((0.0, 3.4, 0.6), (16.6, 2.8, 4.4), 0.75, M4, 3)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 5.2, 2.8), (sx, 21.2, 2.8), 1.6, 1.6, M2, 4)
        sc.add_faceted_gem((sx * 1.65, 13.2, 1.6), (1.85, 2.6, 1.85), M3, 5, n_sides=6)
    sc.sculpt_capsule((0.0, 6.2, 3.2), (0.0, 20.4, 3.2), 2.15, 2.15, M3, 6)
    sc.add_ring_torus((0.0, 13.2, 3.2), 4.6, 1.15, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.2, 4.4), (3.3, 3.7, 2.3), M3, 8, n_sides=8)


def _sculpt_grave_rivet_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Layered Grave-Chain Riveted Shoulder Pauldron crowned by a curved iron chain-ridge & 3 soul-teal diodes."""
    rm = rot_z(-24.0)
    sc.sculpt_ellipsoid((-1.8, 17.0, -0.2), (8.8, 5.2, 7.6), M1, 1, local_rot=rm, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((-7.6, 20.4, 0.2), (3.4, 6.4, 7.2), 0.75, M2, 2, rot_mat=rot_z(18.0))
    sc.sculpt_ellipsoid((1.8, 11.8, 0.4), (8.2, 4.0, 6.8), M4, 3, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((1.8, 11.0, 0.6), 7.8, 1.15, M2, 4, rot_mat=rm @ rot_x(84.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((4.6, 6.6, 1.0), (6.6, 3.4, 5.6), M1, 5, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((4.6, 5.8, 1.0), 6.2, 1.0, M2, 6, rot_mat=rm @ rot_x(84.0), n_seg=16, n_sides=6)
    fin = [(1.2, 19.2, 0.0), (4.6, 23.6, 0.0), (3.4, 27.6, 0.0)]
    sc.add_spline_tube(fin, [1.85, 1.7, 1.1], [1.4, 1.3, 0.85], M2, 7, n_rings=12, n_sides=8)
    for dx, dy in ((3.0, 21.4), (4.6, 24.2), (3.4, 27.8)):
        sc.add_faceted_gem((dx, dy, 0.6), (1.85, 1.85, 1.85), M3, 8, n_sides=6)
    sc.add_ring_torus((0.8, 13.2, 6.0), 3.8, 1.05, M2, 9, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.8, 13.2, 7.0), (3.1, 3.1, 2.2), M3, 10, n_sides=8)


def _sculpt_ectoplasm_manifold_bracer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cylindrical Verdigris & Brass Forearm Ectoplasm Conduit Bracer with glowing emerald ring-tubes & pressure knobs."""
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 21.4, 0.0), 6.0, 5.1, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry, rr in ((6.0, 6.3), (19.6, 5.4)):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.2, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 10.6, 0.0), 6.0, 0.95, M3, 3, rot_mat=rot_x(82.0) @ rot_z(12.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 15.6, 0.0), 5.6, 0.95, M3, 4, rot_mat=rot_x(82.0) @ rot_z(-12.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.6, 13.0, 0.0), (sx * 8.4, 13.0, 0.0), 2.1, 1.9, M2, 5, flat_caps=True)
        sc.add_faceted_gem((sx * 8.8, 13.0, 0.0), (1.65, 1.85, 1.85), M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 6.0), (3.1, 4.6, 2.2), M3, 7, n_sides=6)


def _sculpt_necro_cell_backpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Obsidian & Brass Necro-Capacitor Power Pack housing 3 vertical glowing lich-violet phylactery cells."""
    sc.add_beveled_box((0.0, 4.8, 0.0), (17.2, 4.0, 6.8), 0.95, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, 21.8, 0.0), (16.4, 3.8, 6.4), 0.9, M2, 2, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, 13.4, -2.0), (14.4, 14.6, 3.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    arch = [(-5.4, 23.6, 0.0), (-2.6, 26.6, 0.0), (2.6, 26.6, 0.0), (5.4, 23.6, 0.0)]
    sc.add_spline_tube(arch, [1.35] * 4, [1.35] * 4, M2, 4, n_rings=14, n_sides=8)
    for idx, (rx, rz) in enumerate([(-5.8, 1.0), (0.0, 2.2), (5.8, 1.0)]):
        sc.sculpt_capsule((rx, 6.6, rz), (rx, 20.2, rz), 2.35, 2.35, M3, 5 + idx, flat_caps=True)
        for hy in (9.6, 13.4, 17.2):
            sc.add_ring_torus((rx, hy, rz), 2.65, 0.58, M2, 8, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)


def _sculpt_soulsteel_torque_wrench_badge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crossed Soulsteel Engineer Caliper-Jaw Clasp gripping a blazing faceted soul-teal condenser prism."""
    # Bold horizontal graduated soulsteel beam + parallel twin jaw arms clamping a faceted emerald-teal gem
    sc.add_beveled_box((0.0, 19.6, 0.0), (22.4, 4.4, 3.6), 0.75, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-10.4, 21.8, 0.0), (10.4, 21.8, 0.0), 1.05, 1.05, M2, 2)
    sc.add_beveled_box((-8.6, 11.4, 0.0), (3.8, 14.6, 3.8), 0.75, M2, 3)
    sc.add_crystal_prism((-8.6, 4.6, 0.0), (0.38, -0.92, 0.0), 3.6, 1.65, M2, 4, n_sides=4)
    sc.add_crystal_prism((-8.6, 21.6, 0.0), (0.25, 0.96, 0.0), 4.6, 1.55, M2, 5, n_sides=4)
    sc.add_beveled_box((3.2, 19.6, 0.4), (6.6, 6.2, 4.8), 0.85, M4, 6)
    sc.add_beveled_box((2.2, 11.4, 0.0), (3.8, 14.6, 3.8), 0.75, M2, 7)
    sc.add_crystal_prism((2.2, 4.6, 0.0), (-0.38, -0.92, 0.0), 3.6, 1.65, M2, 8, n_sides=4)
    sc.add_crystal_prism((2.2, 22.0, 0.0), (-0.25, 0.96, 0.0), 4.6, 1.55, M2, 9, n_sides=4)
    sc.sculpt_capsule((6.4, 15.8, 0.4), (9.8, 15.8, 0.4), 1.55, 1.75, M2, 10, flat_caps=True)
    sc.add_faceted_gem((-3.2, 10.6, 0.4), (4.2, 5.4, 3.8), M3, 11, n_sides=6)
    sc.add_faceted_gem((3.2, 19.6, 3.0), (2.2, 2.2, 1.8), M3, 12, n_sides=8)


def _sculpt_catacomb_cleat_boots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy Catacomb Iron-Cleat Deck Boot with jagged floor-anchor spikes & glowing ember heel turbine."""
    sc.sculpt_capsule((0.8, 6.8, 0.0), (0.4, 21.6, 0.0), 4.3, 4.6, M1, 1, flat_caps=True, relief=RELIEF_BONE_VEIN)
    sc.sculpt_ellipsoid((4.8, 6.6, 0.0), (7.6, 3.9, 4.9), M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((4.4, 3.6, 0.0), (14.6, 3.0, 8.6), 0.7, M4, 3)
    for cx in (-1.2, 3.4, 8.2):
        sc.add_crystal_prism((cx, 2.8, 0.0), (0.0, -1.0, 0.0), 2.5, 1.4, M2, 4, n_sides=4)
    sc.add_ring_torus((0.4, 20.4, 0.0), 5.2, 1.35, M2, 5, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((-1.8, 4.5, 4.4), (10.4, 4.5, 4.4), 1.15, 1.15, M3, 6)
    sc.sculpt_capsule((-5.0, 8.8, 0.0), (-5.0, 18.8, 0.0), 2.45, 2.25, M2, 7, flat_caps=True)
    sc.add_faceted_gem((-5.0, 13.8, 2.4), (2.1, 3.0, 2.0), M3, 8, n_sides=6)
    sc.add_faceted_gem((4.2, 15.2, 2.8), (1.9, 2.4, 1.8), M3, 9, n_sides=6)


def _sculpt_hellbone_spiked_vambrace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy Spiked Hellbone Knuckle-Duster Vambrace with 4 bone-ivory fang spikes & blazing crimson core."""
    sc.add_beveled_box((0.0, 12.6, 0.0), (14.4, 11.4, 6.2), 1.4, M1, 1, top_scale=0.90, relief=RELIEF_BONE_VEIN)
    sc.sculpt_capsule((0.0, 3.8, 0.0), (0.0, 8.2, 0.0), 5.8, 5.2, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 6.2, 0.0), 6.0, 1.25, M2, 3, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    for ki, (kx, klen) in enumerate([(-5.4, 7.6), (-1.8, 9.2), (1.8, 9.2), (5.4, 7.6)]):
        sc.add_crystal_prism((kx, 17.6, 0.6), (kx * 0.04, 0.98, 0.12), klen, 2.15, M2, 4 + ki, n_sides=4)
    sc.add_ring_torus((0.0, 12.8, 3.4), 4.6, 1.15, M2, 8, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 4.4), (3.8, 4.2, 2.6), M3, 9, n_sides=8)
    for sx in (-7.4, 7.4):
        sc.add_faceted_gem((sx, 12.8, 0.6), (1.85, 2.4, 2.0), M3, 10, n_sides=6)


def _sculpt_wraith_fang_quiver(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled Wraith-Hunter Bone-Rib Quiver packed with 4 spectral-emerald crystal-tipped arrows (non-emissive fletching)."""
    rm = rot_z(-18.0)
    p_bot = rm @ (0.0, -9.2, 0.0)
    p_top = rm @ (0.0, 6.4, 0.0)
    sc.sculpt_capsule(
        (float(p_bot[0]), 12.4 + float(p_bot[1]), 0.0),
        (float(p_top[0]), 12.4 + float(p_top[1]), 0.0),
        4.4, 5.4, M1, 1, flat_caps=True, relief=RELIEF_BONE_VEIN,
    )
    for ry, rr in ((-7.2, 4.7), (-1.2, 5.1), (5.6, 5.7)):
        pr = rm @ (0.0, ry, 0.0)
        sc.add_ring_torus((float(pr[0]), 12.4 + float(pr[1]), 0.0), rr, 1.05, M2, 2, rot_mat=rm @ rot_x(86.0), n_seg=16, n_sides=6)
    strap = [(1.2, 18.2, -1.0), (8.6, 15.6, -1.6), (9.4, 8.2, -1.2), (1.6, 4.8, -0.8)]
    sc.add_spline_tube(strap, [1.5, 1.75, 1.75, 1.5], [1.1, 1.3, 1.3, 1.1], M4, 3, n_rings=16, n_sides=8)
    for ai, (ax, alen, az) in enumerate([(-3.2, 8.8, 0.8), (-1.0, 10.6, -0.8), (1.2, 10.2, 1.2), (3.4, 8.4, -0.4)]):
        p0 = rm @ (ax, 5.2, az)
        p1 = rm @ (ax * 1.45, 5.2 + alen, az)
        d = rm @ (ax * 0.045, 0.99, 0.0)
        sc.sculpt_capsule(
            (float(p0[0]), 12.4 + float(p0[1]), float(p0[2])),
            (float(p1[0]), 12.4 + float(p1[1]), float(p1[2])),
            0.95, 0.95, M2, 4 + ai,
        )
        pf = rm @ (ax * 1.15, 5.2 + alen * 0.35, az)
        sc.sculpt_ellipsoid((float(pf[0]), 12.4 + float(pf[1]), float(pf[2])), (1.6, 2.2, 1.1), M5, 8)
        sc.add_crystal_prism(
            (float(p1[0]), 12.4 + float(p1[1]), float(p1[2])),
            (float(d[0]), float(d[1]), float(d[2])),
            4.8, 1.95, M3, 9 + ai, n_sides=4,
        )


def _sculpt_phylactery_star_medallion(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Octagonal Obsidian & Bone-Spike Phylactery Chest Medallion cradling a radiant lich-violet soul jewel."""
    sc.sculpt_ellipsoid((0.0, 14.0, -0.8), (7.8, 7.8, 2.9), M4, 1)
    sc.add_ring_torus((0.0, 14.0, 0.4), 7.8, 1.55, M2, 2, n_seg=8, n_sides=8, relief=RELIEF_BONE_VEIN)
    for ri in range(8):
        ang = ri * math.tau / 8.0
        is_card = (ri % 2 == 0)
        rlen = 7.4 if is_card else 5.2
        rwid = 2.05 if is_card else 1.55
        sc.add_crystal_prism(
            (math.cos(ang) * 6.4, 14.0 + math.sin(ang) * 6.4, 0.0),
            (math.cos(ang), math.sin(ang), 0.05),
            rlen, rwid, M2 if is_card else M1, 3 + ri, n_sides=4,
        )
        if is_card:
            sc.add_faceted_gem((math.cos(ang) * 8.2, 14.0 + math.sin(ang) * 8.2, 1.4), (1.75, 1.75, 1.75), M3, 11, n_sides=6)
    sc.add_faceted_gem((0.0, 14.0, 2.4), (5.0, 5.4, 3.8), M3, 12, n_sides=8)


def _sculpt_grave_chain_cloak_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Draped Non-Emissive Wraith Shroud Collar pinned by twin chained bone-iron brooches & soul-teal gems."""
    # Draped non-emissive dark-shroud collar & bone piping (STRICTLY M1/M5 — ZERO M3 cloth!)
    cape = [(-10.6, 20.4, -1.0), (-9.6, 11.4, -0.2), (0.0, 4.6, 1.0), (9.6, 11.4, -0.2), (10.6, 20.4, -1.0)]
    sc.add_spline_tube(cape, [2.2, 3.1, 3.5, 3.1, 2.2], [1.6, 2.2, 2.5, 2.2, 1.6], M1, 1, n_rings=22, n_sides=8, relief=RELIEF_BROCADE)
    trim = [(-8.0, 22.0, -0.6), (-5.8, 15.2, 0.6), (0.0, 12.2, 1.4), (5.8, 15.2, 0.6), (8.0, 22.0, -0.6)]
    sc.add_spline_tube(trim, [1.6, 2.0, 2.2, 2.0, 1.6], [1.2, 1.5, 1.65, 1.5, 1.2], M5, 2, n_rings=18, n_sides=8)
    # Heavy forged grave-chain catenary linking twin bone-steel clasp sockets
    chain = [(-6.2, 16.4, 2.6), (-2.8, 12.6, 3.2), (0.0, 11.8, 3.4), (2.8, 12.6, 3.2), (6.2, 16.4, 2.6)]
    sc.add_spline_tube(chain, [1.2] * 5, [1.1] * 5, M2, 3, n_rings=16, n_sides=6)
    for sx in (-6.2, 6.2):
        sc.add_ring_torus((sx, 16.8, 2.4), 3.1, 0.95, M2, 4, n_seg=6, n_sides=6)
        sc.add_faceted_gem((sx, 16.8, 3.4), (2.3, 2.5, 2.0), M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 11.8, 4.2), (3.1, 3.9, 2.4), M3, 6, n_sides=8)


def _sculpt_styx_crescent_glaive_pin(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Swept 4-Blade Silver & Obsidian Styx Scythe-Star Pin framing a blazing styx-cyan jewel."""
    sc.add_ring_torus((0.0, 13.8, 0.0), 5.6, 1.65, M4, 1, n_seg=16, n_sides=8)
    for bi in range(4):
        ba = bi * math.tau / 4.0 + 0.35
        b1 = ba + 0.42
        pts = [
            (math.cos(ba) * 4.2, 13.8 + math.sin(ba) * 4.2, 0.4),
            (math.cos(ba + 0.16) * 9.2, 13.8 + math.sin(ba + 0.16) * 9.2, 0.2),
            (math.cos(b1) * 13.0, 13.8 + math.sin(b1) * 13.0, 0.0),
        ]
        sc.add_spline_tube(pts, [2.4, 2.2, 0.85], [1.4, 1.25, 0.55], M2, 2 + bi, n_rings=14, n_sides=8)
        oa = ba + math.pi / 4.0
        sc.add_crystal_prism(
            (math.cos(oa) * 5.2, 13.8 + math.sin(oa) * 5.2, -0.4),
            (math.cos(oa), math.sin(oa), 0.0),
            6.2, 1.85, M1, 6 + bi, n_sides=4,
        )
        sc.add_faceted_gem((math.cos(ba + 0.16) * 8.8, 13.8 + math.sin(ba + 0.16) * 8.8, 1.0), (1.65, 1.65, 1.65), M3, 10, n_sides=6)
    sc.add_faceted_gem((0.0, 13.8, 1.2), (4.4, 4.4, 3.6), M3, 11, n_sides=8)


def _sculpt_sanctified_tomb_kite_shield(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall Pointed Sanctified Ivory & Gold Paladin Kite Shield embossed with a Gothic cross & glowing gold core."""
    sc.add_shield_crest((0.0, 13.6, 0.0), 17.8, 22.8, 3.4, 3.0, M1, M2, M3, part_base=1, shape="kite", relief=RELIEF_FLUTED_ARMOR)
    # Raised golden Gothic cathedral cross ribs spanning the shield face
    sc.sculpt_capsule((0.0, 5.2, 3.2), (0.0, 22.4, 3.2), 1.45, 1.45, M2, 8)
    sc.sculpt_capsule((-7.2, 16.0, 3.2), (7.2, 16.0, 3.2), 1.45, 1.45, M2, 9)
    sc.add_ring_torus((0.0, 16.0, 3.6), 4.2, 0.95, M4, 10, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 16.0, 4.6), (3.4, 4.0, 2.5), M3, 11, n_sides=8)
    for sx in (-6.8, 6.8):
        sc.add_faceted_gem((sx, 18.6, 2.4), (1.75, 2.15, 1.85), M3, 12, n_sides=6)


def _sculpt_requiem_bone_cuff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Open C-Shaped Rose-Gold & Velvet Requiem Wrist Cuff socketed with 4 ascending magenta chime-crystals."""
    cuff = [
        (-8.8, 17.6, 2.2), (-9.4, 11.2, 0.2), (-4.2, 5.6, -1.8),
        (4.2, 5.6, -1.8), (9.4, 11.2, 0.2), (8.8, 17.6, 2.2),
    ]
    sc.add_spline_tube(cuff, [2.2, 2.7, 3.0, 3.0, 2.7, 2.2], [2.5, 3.1, 3.5, 3.5, 3.1, 2.5], M2, 1, n_rings=24, n_sides=8, relief=RELIEF_HARLEQUIN)
    bridge = [(-8.6, 17.2, 2.2), (-4.2, 14.0, 2.6), (0.0, 13.2, 2.8), (4.2, 14.0, 2.6), (8.6, 17.2, 2.2)]
    sc.add_spline_tube(bridge, [1.55, 1.8, 1.9, 1.8, 1.55], [1.4, 1.6, 1.7, 1.6, 1.4], M1, 2, n_rings=20, n_sides=8)
    for idx, (px, py, pz, plen) in enumerate([
        (-6.2, 15.2, 2.4, 6.2),
        (-2.2, 13.4, 2.8, 8.2),
        (2.2, 13.4, 2.8, 9.0),
        (6.2, 15.2, 2.4, 7.0),
    ]):
        sc.add_ring_torus((px, py + 0.8, pz), 2.1, 0.68, M2, 3, rot_mat=rot_x(86.0), n_seg=12, n_sides=6)
        sc.add_crystal_prism((px, py, pz), (px * 0.02, 0.98, 0.14), plen, 2.0, M3, 4 + idx, n_sides=6)
    sc.add_faceted_gem((0.0, 6.4, 1.6), (2.9, 3.1, 2.3), M3, 8, n_sides=8)


def _sculpt_embalmer_vial_holster(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Curved Olive-Leather & Brass Embalmer Waist-Holster holding 4 diamond-faceted glowing ectoplasm-lime vials."""
    rack = [(-10.4, 14.6, -1.2), (-6.2, 9.8, 1.2), (0.0, 8.2, 2.2), (6.2, 9.8, 1.2), (10.4, 14.6, -1.2)]
    sc.add_spline_tube(rack, [2.4, 3.2, 3.6, 3.2, 2.4], [2.2, 2.8, 3.2, 2.8, 2.2], M4, 1, n_rings=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    rim = [(-10.6, 16.6, -1.0), (-6.2, 12.2, 1.4), (0.0, 10.8, 2.4), (6.2, 12.2, 1.4), (10.6, 16.6, -1.0)]
    sc.add_spline_tube(rim, [1.2, 1.45, 1.55, 1.45, 1.2], [1.1, 1.3, 1.4, 1.3, 1.1], M2, 2, n_rings=18, n_sides=8)
    for idx, (vx, vy, vz, vh) in enumerate([
        (-7.4, 14.2, 0.6, 7.6),
        (-2.6, 11.4, 2.4, 9.4),
        (2.6, 11.4, 2.4, 9.4),
        (7.4, 14.2, 0.6, 7.6),
    ]):
        sc.add_faceted_gem((vx, vy + vh * 0.45, vz), (2.45, vh * 0.56, 2.45), M3, 3 + idx, n_sides=6)
        sc.add_ring_torus((vx, vy + vh * 0.85, vz), 2.1, 0.65, M2, 7, rot_mat=rot_x(86.0), n_seg=12, n_sides=6)
        sc.sculpt_capsule((vx, vy + vh * 0.86, vz), (vx, vy + vh * 1.12, vz), 1.3, 1.55, M1, 8, flat_caps=True)


def _sculpt_malphas_skull_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """THE ONLY RING (MAX 1 CAP): Carved Obsidian & Bone-Claw Sovereign Signet Ring clutching a violet phylactery gem."""
    rm = rot_x(26.0) @ rot_y(16.0)
    sc.add_ring_torus((0.0, 10.2, 0.0), 7.6, 2.45, M2, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((0.0, 10.2, 0.0), 6.0, 1.2, M4, 2, rot_mat=rm, n_seg=18, n_sides=6)
    sc.add_beveled_box((0.0, 18.0, 2.2), (8.6, 5.4, 5.2), 1.0, M1, 3)
    for sx in (-1.0, 1.0):
        claw = [(sx * 3.8, 17.8, 2.4), (sx * 8.2, 21.8, 2.8), (sx * 5.0, 26.2, 3.2)]
        sc.add_spline_tube(claw, [1.65, 1.5, 0.8], [1.25, 1.15, 0.62], M2, 4, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 20.6, 3.4), (4.6, 5.2, 3.8), M3, 5, n_sides=8)


def _sculpt_chronocrypt_sundial_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flat Octagonal Chronocrypt Tomb-Dial Crest with bold angled bronze gnomon fin & glowing cyan rune markers."""
    # Solid octagonal stone-and-bronze crypt sundial slab (NO hourglass, NO floating concentric gimbal orbs!)
    sc.add_faceted_gem((0.0, 13.0, -0.6), (10.2, 10.2, 3.4), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 13.0, 0.8), 9.6, 1.75, M2, 2, n_seg=8, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Sculpted triangular angled bronze gnomon blade rising proudly off the sundial face!
    gnomon = [(0.0, 6.8, 2.4), (0.0, 13.6, 6.2), (0.0, 21.0, 2.4)]
    sc.add_spline_tube(gnomon, [1.7, 2.2, 1.3], [1.2, 1.5, 0.9], M2, 3, n_rings=16, n_sides=6)
    sc.add_beveled_box((0.0, 23.8, 0.0), (5.2, 2.8, 2.8), 0.6, M4, 4)
    # Six glowing styx-cyan hexagonal hour-rune crystals embedded cleanly around the dial rim + central pulse core!
    sc.add_faceted_gem((0.0, 13.0, 3.4), (3.4, 3.4, 2.4), M3, 5, n_sides=6)
    for hi in range(6):
        ha = hi * math.tau / 6.0 + math.pi / 6.0
        sc.add_faceted_gem((math.cos(ha) * 7.8, 13.0 + math.sin(ha) * 7.8, 2.2), (1.7, 1.7, 1.7), M3, 6 + hi, n_sides=6)


def _sculpt_hellfire_heel_spurs(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled Bone-Steel Heel-Yoke Boot Spur fitted with a 5-tooth iron rowel & twin blazing hellfire thrusters."""
    yoke = [(8.6, 17.6, -2.6), (1.4, 17.0, -3.2), (-5.2, 14.2, 0.0), (1.4, 11.4, 3.2), (8.6, 10.8, 2.6)]
    sc.add_spline_tube(yoke, [2.0, 2.2, 2.8, 2.2, 2.0], [1.65, 1.85, 2.3, 1.85, 1.65], M1, 1, n_rings=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    strap = [(7.8, 17.6, -2.4), (5.8, 23.6, 0.0), (7.8, 10.8, 2.4)]
    sc.add_spline_tube(strap, [1.6, 2.1, 1.6], [1.25, 1.55, 1.25], M4, 2, n_rings=14, n_sides=8)
    sc.sculpt_capsule((-5.4, 14.2, 0.0), (-9.6, 14.2, 0.0), 2.1, 1.75, M2, 3, flat_caps=True)
    sc.add_ring_torus((-10.0, 14.2, 0.0), 4.0, 1.15, M2, 4, n_seg=14, n_sides=6)
    for ti in range(5):
        ta = ti * math.tau / 5.0
        sc.add_crystal_prism(
            (-10.0 + math.cos(ta) * 3.6, 14.2 + math.sin(ta) * 3.6, 0.0),
            (math.cos(ta), math.sin(ta), 0.0),
            3.8, 1.3, M1 if ti % 2 == 0 else M2, 5, n_sides=4,
        )
    sc.add_faceted_gem((-10.0, 14.2, 0.0), (2.9, 2.9, 2.9), M3, 6, n_sides=8)
    for sz in (-2.2, 2.2):
        sc.add_crystal_prism((-5.2, 10.6, sz), (-0.70, -0.71, 0.0), 7.6, 2.15, M3, 7, n_sides=6)


def _sculpt_catacomb_round_buckler(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Thick 12-Faceted Catacomb Iron & Bronze Buckler studded with grave-rivet bosses & glowing emerald heart."""
    sc.add_ring_torus((0.0, 13.4, 0.0), 9.6, 2.35, M2, 1, n_seg=12, n_sides=8, relief=RELIEF_BONE_VEIN)
    sc.sculpt_ellipsoid((0.0, 13.4, -0.4), (8.8, 8.8, 3.8), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for ri in range(6):
        ra = ri * math.tau / 6.0
        sc.sculpt_ellipsoid((math.cos(ra) * 9.4, 13.4 + math.sin(ra) * 9.4, 1.9), (1.75, 1.75, 1.55), M4, 3)
        if ri % 2 == 0:
            sc.add_faceted_gem((math.cos(ra) * 9.6, 13.4 + math.sin(ra) * 9.6, 2.6), (1.5, 1.5, 1.5), M3, 4, n_sides=6)
    sc.add_ring_torus((0.0, 13.4, 2.8), 5.2, 1.15, M2, 5, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 3.8), (4.4, 4.4, 2.9), M3, 6, n_sides=8)
    sc.sculpt_capsule((-5.2, 8.6, 3.6), (5.2, 18.2, 3.6), 0.85, 0.85, M4, 7)
    sc.sculpt_capsule((-5.2, 18.2, 3.6), (5.2, 8.6, 3.6), 0.85, 0.85, M4, 8)


def _sculpt_phylactery_siphon_vial(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horizontal Twin-Valve Brass Phylactery Siphon Cartridge housing a glowing emerald-jade soul-mana core."""
    # Distinct horizontal pressurized cartridge chassis with twin end-caps & ribbed cage (NO chalice, NO lantern!)
    sc.sculpt_capsule((-8.8, 13.2, 0.0), (-5.8, 13.2, 0.0), 5.0, 5.4, M2, 1, flat_caps=True)
    sc.sculpt_capsule((5.8, 13.2, 0.0), (8.8, 13.2, 0.0), 5.4, 5.0, M2, 2, flat_caps=True)
    # Bolted twin side valve-wheels with glowing emerald end-gauge lenses (crisp EMI from SIDE!)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 8.6, 13.2, 0.0), (sx * 11.2, 13.2, 0.0), 1.9, 1.9, M4, 3, flat_caps=True)
        sc.add_ring_torus((sx * 11.0, 13.2, 0.0), 3.6, 0.85, M2, 4, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 11.9, 13.2, 0.0), (2.4, 3.2, 3.2), M3, 10, n_sides=8)
    # Exposed glowing emerald-jade pressurized phylactery glass drum at center (visible from FRT/SIDE/TOP/LOW!)
    sc.sculpt_capsule((-6.0, 13.2, 0.0), (6.0, 13.2, 0.0), 4.6, 4.6, M3, 5, flat_caps=True)
    for rx in (-3.2, 0.0, 3.2):
        sc.add_ring_torus((rx, 13.2, 0.0), 5.0, 0.82, M1, 6, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Upper brass pressure manifold bridge & bottom mounting skid-rail
    sc.sculpt_capsule((-7.4, 19.6, 0.0), (7.4, 19.6, 0.0), 1.45, 1.45, M2, 7)
    sc.add_beveled_box((0.0, 7.2, 0.0), (14.4, 2.8, 6.2), 0.65, M4, 8)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (2.6, 2.6, 2.6), M3, 9, n_sides=8)


def _sculpt_soul_furnace_exhaust_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Soul-Furnace Exhaust Thruster Wings: forged iron furnace-pipe wing-rack & blazing ember jet plumes."""
    # Central dorsal hell-furnace firebox with glowing grate heart (ONLY core & jet plumes in M3!)
    sc.add_beveled_box((0.0, 14.2, 0.0), (8.2, 12.6, 5.6), 1.2, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.7, 1.0, M2, 2, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.9), (3.1, 3.8, 2.4), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Swept armored obsidian-steel primary furnace-wing manifold + 3 stepped angled exhaust thruster barrels!
        arm = [(sx * 3.0, 17.6, 0.0), (sx * 9.0, 24.4, -0.5), (sx * 14.4, 27.6, -1.0)]
        sc.add_spline_tube(arm, [2.45, 2.15, 1.25], [1.7, 1.5, 0.9], M1, 4, n_rings=16, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
        for bi, (bx, by, blen, br) in enumerate([
            (6.4, 20.2, 6.4, 2.2),
            (10.2, 22.8, 7.0, 2.1),
            (13.4, 25.0, 6.2, 1.9),
        ]):
            # Non-emissive bronze exhaust barrel tilted outward-downward
            sc.sculpt_capsule((sx * bx, by, -0.6), (sx * (bx + 2.4), by - blen, -0.8), br, br * 1.15, M2, 5 + bi, flat_caps=True)
            sc.add_ring_torus(
                (sx * (bx + 2.2), by - blen + 0.6, -0.8), br * 1.25, 0.65, M4, 8,
                rot_mat=rot_z(sx * 22.0) @ rot_x(86.0), n_seg=12, n_sides=6,
            )
            # Blazing underworld-ember thruster flame exhaust cone shooting from each nozzle (M3!)
            sc.add_crystal_prism(
                (sx * (bx + 2.4), by - blen - 0.2, -0.8),
                (sx * 0.34, -0.94, 0.0),
                6.2, br * 1.02, M3, 9 + bi, n_sides=6,
            )
        # Solid non-emissive dark-iron lower heat-shield baffle plate
        sc.add_beveled_box((sx * 7.8, 12.6, -1.0), (7.6, 5.2, 1.8), 0.45, M1, 12, rot_mat=rot_z(sx * -18.0))


def _sculpt_malphas_lich_sovereign_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Malphas Lich Sovereign Bone-Wings: grand non-emissive articulated bone pinions + violet phylactery nodes."""
    # Dorsal carved bone-and-obsidian phylactery spine core (STRICTLY M1/M2/M4/M5 bone & cloth — ZERO M3 bone/cloth!)
    sc.add_beveled_box((0.0, 14.0, 0.0), (7.6, 13.0, 5.4), 1.2, M4, 1, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.8, 1.05, M2, 2, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.9), (3.2, 4.2, 2.5), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Towering articulated NON-EMISSIVE bone-ivory skeletal wing-arm arch (M2 bone!)
        arm = [(sx * 2.6, 17.4, 0.0), (sx * 8.6, 25.6, -0.4), (sx * 14.6, 28.4, -1.0)]
        sc.add_spline_tube(arm, [2.5, 2.15, 1.25], [1.75, 1.5, 0.88], M2, 4, n_rings=16, n_sides=8, relief=RELIEF_BONE_VEIN)
        # Five soaring articulated NON-EMISSIVE skeletal bone-finger pinions + dark-obsidian membrane ribs (M2/M1/M5!)
        for fi, (fy0, fx1, fy1, frad, mat_f) in enumerate([
            (18.2, 14.8, 25.0, 2.65, M2),
            (15.2, 14.2, 19.2, 2.55, M1),
            (12.2, 12.8, 13.4, 2.35, M2),
            (9.4, 10.8, 8.2, 2.10, M5),
            (7.0, 8.4, 3.8, 1.85, M1),
        ]):
            pts = [(sx * 2.8, fy0, 0.0), (sx * (fx1 * 0.62), (fy0 + fy1) * 0.5 + 1.8, -0.6), (sx * fx1, fy1, -1.1)]
            sc.add_spline_tube(pts, [frad, frad * 1.06, 0.92], [1.45, 1.25, 0.62], mat_f, 5 + fi, relief=RELIEF_BONE_VEIN, n_rings=12, n_sides=8)
        # Socketed glowing lich-violet phylactery soul-crystals locked inside bone joints (ONLY crystals in M3!)
        sc.add_crystal_prism((sx * 6.4, 22.8, 0.4), (sx * 0.28, 0.95, 0.14), 5.0, 1.75, M3, 10, n_sides=6)
        sc.add_faceted_gem((sx * 11.4, 27.2, -0.4), (2.3, 2.3, 2.05), M3, 11, n_sides=8)
        sc.add_faceted_gem((sx * 5.6, 11.2, 1.4), (1.95, 2.4, 1.95), M3, 12, n_sides=6)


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
    """Return Batch 11 Part B: 66 items, 66 unique recipes, 12 complete 3-piece armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Giáp: 33..46 · Giảm ST <= 0.20)
    # Tổng Giáp (tổng 3 mảnh + thưởng trọn bộ):
    #   Caster / Bard / Alchemist-Reaper (33..36):
    #     requiem_wraith_bard (33), malphas_phylactery_mage (34),
    #     embalmer_reaper_alchemist (36)
    #   Engineer / Ranger / Rogue / Summoner / Chrono (37..40):
    #     soulhunter_wraith_ranger (37), ossuary_necrolord_summoner (37),
    #     engineer_soul_engine (38, DR 0.06), styx_phantom_rogue (38),
    #     engineer_ectoplasm_autoclave (39, DR 0.07), chronocrypt_warden_chrono (39),
    #     engineer_soulsteel_exoskeleton (40, DR 0.08)
    #   Melee / Paladin Tank Cap (44..46, max DR 0.19 <= 0.20):
    #     hellbone_dreadnought_melee (44, DR 0.08),
    #     underworld_aegis_paladin (46, DR 0.09 + 0.10 = 0.19)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_soul_engine": {
            "title": "TRỌN BỘ KỸ SƯ ĐỘNG CƠ HỒN U MINH",
            "desc": "+29% Sát thương · +1 Ô Tháp Pháo · +19% Tốc đánh · +9.0 Mana/giây · +7 Giáp & Giảm 6% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.29,
            "turret_slots": 1,
            "haste_bonus": 0.19,
            "mp_regen": 9.0,
            "defense": 7,
            "dmg_reduction": 0.06,
        },
        "engineer_ectoplasm_autoclave": {
            "title": "TRỌN BỘ KỸ SƯ LÒ HẤP NGOẠI CHẤT",
            "desc": "+31% Sát thương · +2 Ô Tháp Pháo · +19% Chí mạng · +19% Tốc đánh · +7 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.31,
            "turret_slots": 2,
            "crit_bonus": 0.19,
            "haste_bonus": 0.19,
            "defense": 7,
            "dmg_reduction": 0.07,
        },
        "engineer_soulsteel_exoskeleton": {
            "title": "TRỌN BỘ KỸ SƯ KHUNG XƯƠNG THÉP HỒN",
            "desc": "+34% Sát thương · +2 Ô Tháp Pháo · +22% Tốc đánh · +19% Chí mạng · +10.5 Mana/giây · +8 Giáp & Giảm 8% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.34,
            "turret_slots": 2,
            "haste_bonus": 0.22,
            "crit_bonus": 0.19,
            "mp_regen": 10.5,
            "defense": 8,
            "dmg_reduction": 0.08,
        },
        "hellbone_dreadnought_melee": {
            "title": "TRỌN BỘ CHIẾN GIÁP CỐT KHÔI ĐỊA NGỤC",
            "desc": "+30% Sát thương Cận Chiến · Hút 5 Máu · +20% Tốc đánh · +7 Giáp & Giảm 8% Sát thương nhận!",
            "class_id": "melee",
            "dmg_bonus": 0.30,
            "lifesteal": 5,
            "haste_bonus": 0.20,
            "defense": 7,
            "dmg_reduction": 0.08,
        },
        "soulhunter_wraith_ranger": {
            "title": "TRỌN BỘ XẠ THỦ THỢ SĂN U HỒN",
            "desc": "+30% Sát thương Tầm Xa · +23% Chí mạng · +21% Tốc chạy · +18% Tốc đánh & +7 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.30,
            "crit_bonus": 0.23,
            "move_bonus": 0.21,
            "haste_bonus": 0.18,
            "defense": 7,
        },
        "malphas_phylactery_mage": {
            "title": "TRỌN BỘ ĐẠI TỬ LINH HỘP HỒN U MINH",
            "desc": "+33% Sát thương Phép · +18.0 Mana/giây Hồi Mana · -26% Hao Mana · +19% Tốc đánh & +6 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.33,
            "mp_regen": 18.0,
            "mana_discount": 0.26,
            "haste_bonus": 0.19,
            "defense": 6,
        },
        "ossuary_necrolord_summoner": {
            "title": "TRỌN BỘ TRIỆU HỒI SƯ CHÚA TỂ HẦM MỘ",
            "desc": "+32% Sát thương Triệu Hồi · +2 Ô Linh Thú · +16.0 Mana/giây Hồi Mana · +18% Tốc chạy & +7 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.32,
            "summon_slots": 2,
            "mp_regen": 16.0,
            "move_bonus": 0.18,
            "defense": 7,
        },
        "styx_phantom_rogue": {
            "title": "TRỌN BỘ SÁT THỦ U ẢNH SÔNG QUÊN",
            "desc": "+31% Sát thương Ám Sát · +23% Chí mạng · +24% Tốc chạy · -29% Hồi lướt & +7 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.31,
            "crit_bonus": 0.23,
            "move_bonus": 0.24,
            "dash_cdr": 0.29,
            "defense": 7,
        },
        "underworld_aegis_paladin": {
            "title": "TRỌN BỘ THÁNH KỴ SĨ TRẤN NGỤC U MINH",
            "desc": "+8 Giáp · Giảm 10% Sát thương nhận · +6.6 Máu/giây · Phản đòn 70% & +22% Sát thương!",
            "class_id": "paladin",
            "defense": 8,
            "dmg_reduction": 0.10,
            "hp_regen": 6.6,
            "thorns_pct": 0.70,
            "dmg_bonus": 0.22,
        },
        "requiem_wraith_bard": {
            "title": "TRỌN BỘ NHẠC SƯ KHÚC CẦU HỒN U MINH",
            "desc": "+28% Sát thương · +23% Tốc đánh · +22% Tốc chạy · +6.2 Máu/giây · +11.0 Mana/giây & +6 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.28,
            "haste_bonus": 0.23,
            "move_bonus": 0.22,
            "hp_regen": 6.2,
            "mp_regen": 11.0,
            "defense": 6,
        },
        "embalmer_reaper_alchemist": {
            "title": "TRỌN BỘ GIẢ KIM SƯ ƯỚP XÁC TỬ THẦN",
            "desc": "+30% Sát thương · +46% Hiệu lực Bình Thuốc · Hút 5 Máu · +5.6 Máu/giây & +7 Giáp!",
            "class_id": "alchemist",
            "dmg_bonus": 0.30,
            "potion_boost": 0.46,
            "lifesteal": 5,
            "hp_regen": 5.6,
            "defense": 7,
        },
        "chronocrypt_warden_chrono": {
            "title": "TRỌN BỘ THỜI KHÔNG SƯ MỘ U MINH",
            "desc": "+31% Sát thương · +24% Tốc đánh · -24% Hao Mana · -27% Hồi lướt · +12.5 Mana/giây & +7 Giáp!",
            "class_id": "chronomancer",
            "dmg_bonus": 0.31,
            "haste_bonus": 0.24,
            "mana_discount": 0.24,
            "dash_cdr": 0.27,
            "mp_regen": 12.5,
            "defense": 7,
        },
    }

    # Hue-locked selective HDR emissive presets (strictly ONLY on soul-gems, gauges,
    # thruster exhausts, lenses, visor slits & rune-diodes in M3! ZERO cloth/bone/wood!)
    # 100% RGB hue parity between M3 albedo palette, emissive tuple, and item glow list:
    #   soul_teal    <-> EMI_SOUL_TEAL          <-> [0.28, 0.94, 0.92]
    #   emerald      <-> EMI_PHYLACTERY_EMERALD <-> [0.30, 0.96, 0.58]
    #   void_core    <-> EMI_LICH_VIOLET        <-> [0.74, 0.46, 1.0]
    #   crimson_core <-> EMI_HELL_CRIMSON       <-> [1.0, 0.38, 0.44]
    #   lime_core    <-> EMI_ECTO_LIME          <-> [0.56, 1.0, 0.42]
    #   flame_core   <-> EMI_FURNACE_EMBER      <-> [1.0, 0.58, 0.24]
    #   gold_core    <-> EMI_SANCTUM_GOLD       <-> [1.0, 0.85, 0.34]
    #   magenta_core <-> EMI_REQUIEM_MAGENTA    <-> [1.0, 0.48, 0.88]
    #   cyan_core    <-> EMI_STYX_CYAN          <-> [0.38, 0.94, 1.0]
    EMI_SOUL_TEAL = {3: ((168, 254, 250), (44, 218, 214))}
    EMI_PHYLACTERY_EMERALD = {3: ((168, 255, 198), (48, 224, 128))}
    EMI_LICH_VIOLET = {3: ((218, 174, 255), (154, 78, 244))}
    EMI_HELL_CRIMSON = {3: ((255, 162, 170), (238, 52, 74))}
    EMI_ECTO_LIME = {3: ((200, 255, 146), (88, 234, 62))}
    EMI_FURNACE_EMBER = {3: ((255, 214, 122), (248, 118, 32))}
    EMI_SANCTUM_GOLD = {3: ((255, 244, 168), (246, 182, 46))}
    EMI_REQUIEM_MAGENTA = {3: ((255, 174, 240), (228, 70, 204))}
    EMI_STYX_CYAN = {3: ((184, 250, 255), (52, 214, 250))}

    GLOW_TEAL = [0.28, 0.94, 0.92]
    GLOW_EMERALD = [0.30, 0.96, 0.58]
    GLOW_VIOLET = [0.74, 0.46, 1.0]
    GLOW_CRIMSON = [1.0, 0.38, 0.44]
    GLOW_LIME = [0.56, 1.0, 0.42]
    GLOW_EMBER = [1.0, 0.58, 0.24]
    GLOW_GOLD = [1.0, 0.85, 0.34]
    GLOW_MAGENTA = [1.0, 0.48, 0.88]
    GLOW_CYAN = [0.38, 0.94, 1.0]

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_soul_engine (Engineer — 38 Giáp total, DR 0.06)
        # Disjoint Engineer Combo #1: boiler + plate
        # ======================================================================
        _armor_item(
            "helm_engineer_soul_engine",
            "Mũ Sọ Giác Động Cơ Hồn U Minh",
            "+48 Máu, +42 Mana, +10 Giáp, +12% Tốc đánh · Mũ thép u minh gắn cặp sừng xương cổ uốn ngược, hàm thép thở khí và đôi thấu kính hồn sáng xanh ngọc (Trọn bộ: +29% Sát thương, +1 Ô Tháp Pháo & Giảm 6% Sát thương nhận).",
            "head", "engineer_soul_engine",
            {"bonus_hp": 48, "bonus_mana": 42, "defense": 10, "haste_bonus": 0.12},
            GLOW_TEAL,
            "helm", {"helm_style": "goggles", "relief": RELIEF_BONE_VEIN},
            {1: "abyssal_slate", 2: "ivory_bone", 3: "soul_teal", 4: "dark_steel"},
            EMI_SOUL_TEAL, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_soul_engine_skull_visor_helm,
        ),
        _armor_item(
            "chest_engineer_soul_engine",
            "Giáp Lò Đốt Động Cơ Hồn U Minh",
            "+70 Máu, +54 Mana, +13 Giáp, +16% Sát thương · Thân giáp thép xương dựng đôi ống xả hơi linh hồn sau vai cùng lõi tụ ngọc bích tiếp năng lượng dồi dào cho tháp pháo (Trọn bộ: +29% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_soul_engine",
            {"bonus_hp": 70, "bonus_mana": 54, "defense": 13, "dmg_bonus": 0.16},
            GLOW_TEAL,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN},
            {1: "abyssal_slate", 2: "ivory_bone", 3: "soul_teal", 4: "dark_steel"},
            EMI_SOUL_TEAL, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_make_necro_chest({"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN}),
        ),
        _armor_item(
            "greaves_engineer_soul_engine",
            "Ủng Tấm Động Cơ Hồn U Minh",
            "+42 Máu, +36 Mana, +8 Giáp, +19% Tốc chạy, +9% Tốc đánh · Ủng tấm rèn cốt thép nạm ngọc dẫn hồn hai bên ống chân giữ vững bước kỹ sư giữa địa ngục u minh (Trọn bộ: +1 Ô Tháp Pháo & +9.0 Mana/giây).",
            "legs", "engineer_soul_engine",
            {"bonus_hp": 42, "bonus_mana": 36, "defense": 8, "move_bonus": 0.19, "haste_bonus": 0.09},
            GLOW_TEAL,
            "greaves", {"greave_style": "plate", "relief": RELIEF_BONE_VEIN},
            {1: "abyssal_slate", 2: "ivory_bone", 3: "soul_teal", 4: "dark_steel"},
            EMI_SOUL_TEAL, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_make_necro_greaves({"greave_style": "plate", "relief": RELIEF_BONE_VEIN}),
        ),

        # ======================================================================
        # SET 02: engineer_ectoplasm_autoclave (Engineer — 39 Giáp total, DR 0.07)
        # Disjoint Engineer Combo #2: reactor + stride
        # ======================================================================
        _armor_item(
            "helm_engineer_ectoplasm_autoclave",
            "Mũ Nồi Hấp Ngoại Chất Tử Linh",
            "+52 Máu, +46 Mana, +10 Giáp, +12% Chí mạng, +11% Tốc đánh · Mũ vòm đồng xanh đúc kín kiểu buồng áp suất gắn cửa kính tròn song sắt tỏa ánh ngọc lục bảo và ống xả đỉnh đầu (Trọn bộ: +31% Sát thương, +2 Ô Tháp Pháo & Giảm 7% Sát thương nhận).",
            "head", "engineer_ectoplasm_autoclave",
            {"bonus_hp": 52, "bonus_mana": 46, "defense": 10, "crit_bonus": 0.12, "haste_bonus": 0.11},
            GLOW_EMERALD,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "verdigris", 2: "brass", 3: "emerald", 4: "abyssal_slate"},
            EMI_PHYLACTERY_EMERALD, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_ectoplasm_autoclave_diver_helm,
        ),
        _armor_item(
            "chest_engineer_ectoplasm_autoclave",
            "Giáp Lõi Lò Hấp Ngoại Chất",
            "+74 Máu, +58 Mana, +13 Giáp, +17% Sát thương, +10% Chí mạng · Thân giáp đồng rỉ phong hóa nẹp van đồng thau bọc lõi hấp ngoại chất khuếch đại công suất dàn tháp pháo (Trọn bộ: +31% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_ectoplasm_autoclave",
            {"bonus_hp": 74, "bonus_mana": 58, "defense": 13, "dmg_bonus": 0.17, "crit_bonus": 0.10},
            GLOW_EMERALD,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "verdigris", 2: "brass", 3: "emerald", 4: "abyssal_slate"},
            EMI_PHYLACTERY_EMERALD, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_make_necro_chest({"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_engineer_ectoplasm_autoclave",
            "Ủng Lướt Khí Lò Hấp Ngoại Chất",
            "+46 Máu, +9 Giáp, +20% Tốc chạy, +10% Chí mạng · Ủng đồng nhẹ gắn cánh đẩy hơi ngoại chất sau cổ chân giúp kỹ sư di chuyển linh hoạt qua màn sương âm phủ (Trọn bộ: +31% Sát thương & +19% Tốc đánh).",
            "legs", "engineer_ectoplasm_autoclave",
            {"bonus_hp": 46, "defense": 9, "move_bonus": 0.20, "crit_bonus": 0.10},
            GLOW_EMERALD,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "verdigris", 2: "brass", 3: "emerald", 4: "abyssal_slate"},
            EMI_PHYLACTERY_EMERALD, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_make_necro_greaves({"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 03: engineer_soulsteel_exoskeleton (Flagship Engineer — 40 Giáp, DR 0.08)
        # Disjoint Engineer Combo #3: cloak + servo
        # ======================================================================
        _armor_item(
            "helm_engineer_soulsteel_exoskeleton",
            "Mũ Hàm Thép Khung Xương Hồn",
            "+56 Máu, +54 Mana, +10 Giáp, +14% Chí mạng, +13% Tốc đánh · Mũ hắc diện ghép hàm kìm thép xương, đôi vây tản hồn bạc và khe ngắm tinh thể tím khóa chuẩn mọi mục tiêu (Trọn bộ: +34% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_soulsteel_exoskeleton",
            {"bonus_hp": 56, "bonus_mana": 54, "defense": 10, "crit_bonus": 0.14, "haste_bonus": 0.13},
            GLOW_VIOLET,
            "helm", {"helm_style": "crown", "relief": RELIEF_BONE_VEIN},
            {1: "obsidian", 2: "silver", 3: "void_core", 4: "skull_cream"},
            EMI_LICH_VIOLET, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_soulsteel_exoskeleton_mandible_helm,
        ),
        _armor_item(
            "chest_engineer_soulsteel_exoskeleton",
            "Áo Giáp Khung Xương Thép Hồn",
            "+78 Máu, +66 Mana, +13 Giáp, +18% Sát thương, +12% Tốc đánh · Áo giáp cổ dựng hắc diện nẹp gân thép bạc dẫn truyền xung lệnh đồng bộ cho toàn bộ đội hình tháp pháo tử linh (Trọn bộ: +34% Sát thương & Giảm 8% Sát thương nhận).",
            "body", "engineer_soulsteel_exoskeleton",
            {"bonus_hp": 78, "bonus_mana": 66, "defense": 13, "dmg_bonus": 0.18, "haste_bonus": 0.12},
            GLOW_VIOLET,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BONE_VEIN},
            {1: "obsidian", 2: "silver", 3: "void_core", 4: "skull_cream"},
            EMI_LICH_VIOLET, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=13.0,
            build_fn=_make_necro_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_BONE_VEIN}),
        ),
        _armor_item(
            "greaves_engineer_soulsteel_exoskeleton",
            "Ủng Trợ Lực Khung Xương Thép Hồn",
            "+48 Máu, +44 Mana, +9 Giáp, +20% Tốc chạy, +11% Tốc đánh · Ủng gắn thanh trợ lực khớp xương bạc dẫn truyền lực bước vững chắc giữa địa chấn hầm mộ (Trọn bộ: +34% Sát thương & +10.5 Mana/giây).",
            "legs", "engineer_soulsteel_exoskeleton",
            {"bonus_hp": 48, "bonus_mana": 44, "defense": 9, "move_bonus": 0.20, "haste_bonus": 0.11},
            GLOW_VIOLET,
            "greaves", {"greave_style": "servo", "relief": RELIEF_BONE_VEIN},
            {1: "obsidian", 2: "silver", 3: "void_core", 4: "skull_cream"},
            EMI_LICH_VIOLET, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
            build_fn=_make_necro_greaves({"greave_style": "servo", "relief": RELIEF_BONE_VEIN}),
        ),

        # ======================================================================
        # SET 04: hellbone_dreadnought_melee (Melee — 44 Giáp total, DR 0.08)
        # ======================================================================
        _armor_item(
            "helm_hellbone_dreadnought_melee",
            "Đại Mũ Nanh Xương Địa Ngục",
            "+62 Máu, +12 Giáp, +13% Sát thương, Hút 3 Máu · Đại mũ thép đỏ thẫm dựng cặp nanh xương khổng lồ hai bên hàm và khe nhìn chữ thập rực lửa địa ngục (Trọn bộ: +30% Sát thương Cận Chiến, Hút 5 Máu & Giảm 8% Sát thương nhận).",
            "head", "hellbone_dreadnought_melee",
            {"bonus_hp": 62, "defense": 12, "dmg_bonus": 0.13, "lifesteal": 3},
            GLOW_CRIMSON,
            "helm", {"helm_style": "crown", "relief": RELIEF_BONE_VEIN},
            {1: "crimson_metal", 2: "ivory_bone", 3: "crimson_core", 4: "obsidian"},
            EMI_HELL_CRIMSON, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_hellbone_dreadnought_greathelm,
        ),
        _armor_item(
            "chest_hellbone_dreadnought_melee",
            "Trọng Giáp Cốt Khôi Địa Ngục",
            "+86 Máu, +15 Giáp, +17% Sát thương, +12% Tốc đánh · Trọng giáp thép huyết nẹp sườn xương cổ chịu đựng mọi đòn nghiền nát nơi tiền tuyến địa ngục (Trọn bộ: +30% Sát thương & Hút 5 Máu).",
            "body", "hellbone_dreadnought_melee",
            {"bonus_hp": 86, "defense": 15, "dmg_bonus": 0.17, "haste_bonus": 0.12},
            GLOW_CRIMSON,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_BONE_VEIN},
            {1: "crimson_metal", 2: "ivory_bone", 3: "crimson_core", 4: "obsidian"},
            EMI_HELL_CRIMSON, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_make_necro_chest({"reactor": False, "chest_style": "plate", "relief": RELIEF_BONE_VEIN}),
        ),
        _armor_item(
            "greaves_hellbone_dreadnought_melee",
            "Ủng Trọng Giáp Cốt Khôi Địa Ngục",
            "+54 Máu, +10 Giáp, +17% Tốc chạy, +11% Tốc đánh · Ủng tấm rèn dày nạm ngọc huyết tinh giúp chiến binh dặm bước càn quét đội hình địch (Trọn bộ: +30% Sát thương & +20% Tốc đánh).",
            "legs", "hellbone_dreadnought_melee",
            {"bonus_hp": 54, "defense": 10, "move_bonus": 0.17, "haste_bonus": 0.11},
            GLOW_CRIMSON,
            "greaves", {"greave_style": "plate", "relief": RELIEF_BONE_VEIN},
            {1: "crimson_metal", 2: "ivory_bone", 3: "crimson_core", 4: "obsidian"},
            EMI_HELL_CRIMSON, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
            build_fn=_make_necro_greaves({"greave_style": "plate", "relief": RELIEF_BONE_VEIN}),
        ),

        # ======================================================================
        # SET 05: soulhunter_wraith_ranger (Ranger — 37 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_soulhunter_wraith_ranger",
            "Mũ Trùm Mặt Nạ Khí Canh Mộ",
            "+44 Máu, +9 Giáp, +16% Chí mạng, +13% Tốc chạy · Mũ trùm vải tối gắn đôi bầu lọc khí đồng điếu hai bên má cùng cặp tròng kính lục bảo nhìn xuyên sương mù u minh (Trọn bộ: +30% Sát thương Tầm Xa & +23% Chí mạng).",
            "head", "soulhunter_wraith_ranger",
            {"bonus_hp": 44, "defense": 9, "crit_bonus": 0.16, "move_bonus": 0.13},
            GLOW_EMERALD,
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "reaper_cloak", 2: "bronze", 3: "emerald", 4: "leather_dark"},
            EMI_PHYLACTERY_EMERALD, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_soulhunter_gasmask_cowl_helm,
        ),
        _armor_item(
            "chest_soulhunter_wraith_ranger",
            "Áo Choàng Thợ Săn U Hồn",
            "+60 Máu, +13 Giáp, +17% Sát thương, +12% Chí mạng · Áo choàng vải sẫm cổ cao nẹp đồng cổ gọn nhẹ hỗ trợ xạ thủ giữ vững tầm bắn giữa bóng tối hầm mộ (Trọn bộ: +30% Sát thương & +21% Tốc chạy).",
            "body", "soulhunter_wraith_ranger",
            {"bonus_hp": 60, "defense": 13, "dmg_bonus": 0.17, "crit_bonus": 0.12},
            GLOW_EMERALD,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "reaper_cloak", 2: "bronze", 3: "emerald", 4: "leather_dark"},
            EMI_PHYLACTERY_EMERALD, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_make_necro_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE}),
        ),
        _armor_item(
            "greaves_soulhunter_wraith_ranger",
            "Ủng Lướt Bóng Thợ Săn U Hồn",
            "+40 Máu, +8 Giáp, +22% Tốc chạy, +10% Chí mạng · Ủng da tối gắn cánh lướt đồng cổ giúp xạ thủ chuyển vị trí trong chớp mắt tránh né đòn phản công (Trọn bộ: +30% Sát thương & +23% Chí mạng).",
            "legs", "soulhunter_wraith_ranger",
            {"bonus_hp": 40, "defense": 8, "move_bonus": 0.22, "crit_bonus": 0.10},
            GLOW_EMERALD,
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "reaper_cloak", 2: "bronze", 3: "emerald", 4: "leather_dark"},
            EMI_PHYLACTERY_EMERALD, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
            build_fn=_make_necro_greaves({"greave_style": "stride", "relief": RELIEF_BROCADE}),
        ),

        # ======================================================================
        # SET 06: malphas_phylactery_mage (Mage — 34 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_malphas_phylactery_mage",
            "Mũ Trùm Vương Miện Hộp Hồn",
            "+44 Máu, +92 Mana, +9 Giáp, -16% Hao Mana · Mũ trùm vải tím u minh cài vương miện xương năm chóp giữ ba tinh thể hộp hồn phát sáng tím rực rỡ (Trọn bộ: +33% Sát thương Phép & +18.0 Mana/giây).",
            "head", "malphas_phylactery_mage",
            {"bonus_hp": 44, "bonus_mana": 92, "defense": 9, "mana_discount": 0.16},
            GLOW_VIOLET,
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "void_purple", 2: "skull_cream", 3: "void_core", 4: "obsidian"},
            EMI_LICH_VIOLET, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_malphas_phylactery_crown_hood,
        ),
        _armor_item(
            "chest_malphas_phylactery_mage",
            "Pháp Bào Hộp Hồn Đại Tử Linh",
            "+60 Máu, +114 Mana, +11 Giáp, +18% Sát thương, +10.0 Mana/giây · Pháp bào tím thẫm dệt chỉ cổ nạm ngọc hộp hồn khơi thông dòng pháp lực âm phủ bất tận (Trọn bộ: +33% Sát thương & -26% Hao Mana).",
            "body", "malphas_phylactery_mage",
            {"bonus_hp": 60, "bonus_mana": 114, "defense": 11, "dmg_bonus": 0.18, "mp_regen": 10.0},
            GLOW_VIOLET,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "void_purple", 2: "skull_cream", 3: "void_core", 4: "obsidian"},
            EMI_LICH_VIOLET, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
            build_fn=_make_necro_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE}),
        ),
        _armor_item(
            "greaves_malphas_phylactery_mage",
            "Giáp Chân Bước Âm Phủ Pháp Sư",
            "+40 Máu, +78 Mana, +8 Giáp, +19% Tốc chạy, -13% Hao Mana · Giáp chân viền xương ngà khảm tinh thể tím giúp đại pháp sư lướt êm qua địa đạo u minh (Trọn bộ: +33% Sát thương & +18.0 Mana/giây).",
            "legs", "malphas_phylactery_mage",
            {"bonus_hp": 40, "bonus_mana": 78, "defense": 8, "move_bonus": 0.19, "mana_discount": 0.13},
            GLOW_VIOLET,
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "void_purple", 2: "skull_cream", 3: "void_core", 4: "obsidian"},
            EMI_LICH_VIOLET, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_make_necro_greaves({"greave_style": "default", "relief": RELIEF_BROCADE}),
        ),

        # ======================================================================
        # SET 07: ossuary_necrolord_summoner (Summoner — 37 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_ossuary_necrolord_summoner",
            "Mũ Gạc Xương Chúa Tể Hầm Mộ",
            "+46 Máu, +76 Mana, +9 Giáp, +1 Ô Linh Thú, +16% Sát thương · Mũ vương miện thép mộ vươn cặp gạc xương ngà phân nhánh nâng cao tinh thể dẫn hồn xanh ngọc triệu hồi đạo quân linh thú (Trọn bộ: +32% Sát thương & +2 Ô Linh Thú).",
            "head", "ossuary_necrolord_summoner",
            {"bonus_hp": 46, "bonus_mana": 76, "defense": 9, "summon_slots": 1, "dmg_bonus": 0.16},
            GLOW_TEAL,
            "helm", {"helm_style": "crown", "relief": RELIEF_BONE_VEIN},
            {1: "abyssal_slate", 2: "ivory_bone", 3: "soul_teal", 4: "reaper_cloak"},
            EMI_SOUL_TEAL, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_ossuary_antler_diadem_helm,
        ),
        _armor_item(
            "chest_ossuary_necrolord_summoner",
            "Chiến Giáp Triệu Hồn Hầm Mộ",
            "+62 Máu, +96 Mana, +13 Giáp, +2 Ô Linh Thú, +18% Sát thương · Chiến giáp cốt thép gắn lõi điều khiển linh hồn kết nối chặt chẽ binh đoàn âm giới (Trọn bộ: +2 Ô Linh Thú & +16.0 Mana/giây).",
            "body", "ossuary_necrolord_summoner",
            {"bonus_hp": 62, "bonus_mana": 96, "defense": 13, "summon_slots": 2, "dmg_bonus": 0.18},
            GLOW_TEAL,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_BONE_VEIN},
            {1: "abyssal_slate", 2: "ivory_bone", 3: "soul_teal", 4: "reaper_cloak"},
            EMI_SOUL_TEAL, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
            build_fn=_make_necro_chest({"reactor": True, "chest_style": "reactor", "relief": RELIEF_BONE_VEIN}),
        ),
        _armor_item(
            "greaves_ossuary_necrolord_summoner",
            "Giáp Chân Điệu Hồn Hầm Mộ",
            "+40 Máu, +68 Mana, +8 Giáp, +1 Ô Linh Thú, +19% Tốc chạy · Giáp chân gắn khớp trợ lực cốt thép dẫn nhịp bước đồng đều cùng bầy linh thú (Trọn bộ: +32% Sát thương & +2 Ô Linh Thú).",
            "legs", "ossuary_necrolord_summoner",
            {"bonus_hp": 40, "bonus_mana": 68, "defense": 8, "summon_slots": 1, "move_bonus": 0.19},
            GLOW_TEAL,
            "greaves", {"greave_style": "servo", "relief": RELIEF_BONE_VEIN},
            {1: "abyssal_slate", 2: "ivory_bone", 3: "soul_teal", 4: "reaper_cloak"},
            EMI_SOUL_TEAL, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
            build_fn=_make_necro_greaves({"greave_style": "servo", "relief": RELIEF_BONE_VEIN}),
        ),

        # ======================================================================
        # SET 08: styx_phantom_rogue (Rogue — 38 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_styx_phantom_rogue",
            "Mũ Mặt Nạ Sông Quên U Ảnh",
            "+42 Máu, +10 Giáp, +16% Chí mạng, -20% Hồi lướt · Mũ trùm chàm đêm ghép mặt nạ nửa sọ hắc diện, đôi vây lưỡi hái bạc sau thái dương và ánh mắt xanh lạnh lùng (Trọn bộ: +31% Sát thương Ám Sát & -29% Hồi lướt).",
            "head", "styx_phantom_rogue",
            {"bonus_hp": 42, "defense": 10, "crit_bonus": 0.16, "dash_cdr": 0.20},
            GLOW_CYAN,
            "helm", {"helm_style": "hood", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            EMI_STYX_CYAN, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_styx_phantom_mask_cowl,
        ),
        _armor_item(
            "chest_styx_phantom_rogue",
            "Giáp Ảnh Ma Sông Quên",
            "+56 Máu, +13 Giáp, +17% Sát thương, +13% Chí mạng · Giáp nhẹ phủ sắc đêm nẹp sống bạc uốn gọn giúp sát thủ áp sát tung đòn chí mạng trong bóng tối (Trọn bộ: +31% Sát thương & +24% Tốc chạy).",
            "body", "styx_phantom_rogue",
            {"bonus_hp": 56, "defense": 13, "dmg_bonus": 0.17, "crit_bonus": 0.13},
            GLOW_CYAN,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            EMI_STYX_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_make_necro_chest({"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_styx_phantom_rogue",
            "Ủng Vô Ảnh Sông Quên U Minh",
            "+38 Máu, +8 Giáp, +24% Tốc chạy, -22% Hồi lướt · Ủng mỏng nhẹ nạm tinh thạch lam giúp sát thủ lướt xuyên dòng sông quên không để lại dấu vết (Trọn bộ: +31% Sát thương & -29% Hồi lướt).",
            "legs", "styx_phantom_rogue",
            {"bonus_hp": 38, "defense": 8, "move_bonus": 0.24, "dash_cdr": 0.22},
            GLOW_CYAN,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            EMI_STYX_CYAN, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
            build_fn=_make_necro_greaves({"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 09: underworld_aegis_paladin (Paladin Tank Cap — 46 Giáp, 0.19 DR)
        # ======================================================================
        _armor_item(
            "helm_underworld_aegis_paladin",
            "Đại Mũ Thánh Kỵ Sĩ Trấn Ngục",
            "+72 Máu, +13 Giáp, +4.6 Máu/giây · Đại mũ bạch ngọc dựng mào thánh đường vàng ròng cùng vầng hào quang kim loại bảo hộ Thánh Kỵ Sĩ trấn giữ cửa ngục (Trọn bộ: +8 Giáp, Giảm 10% Sát thương nhận & Phản đòn 70%).",
            "head", "underworld_aegis_paladin",
            {"bonus_hp": 72, "defense": 13, "hp_regen": 4.6},
            GLOW_GOLD,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "abyssal_slate"},
            EMI_SANCTUM_GOLD, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
            build_fn=_sculpt_underworld_aegis_cathedral_helm,
        ),
        _armor_item(
            "chest_underworld_aegis_paladin",
            "Đại Giáp Tấm Thánh Kỵ Sĩ Trấn Ngục",
            "+98 Máu, +16 Giáp, Phản đòn 36%, Giảm 9% Sát thương nhận · Đại giáp tấm bạch ngọc nẹp vàng cổ rèn siêu dày tạo thành lũy sắt bất diệt cho Thánh Kỵ Sĩ (Trọn bộ: +8 Giáp & +6.6 Máu/giây).",
            "body", "underworld_aegis_paladin",
            {"bonus_hp": 98, "defense": 16, "thorns_pct": 0.36, "dmg_reduction": 0.09},
            GLOW_GOLD,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "abyssal_slate"},
            EMI_SANCTUM_GOLD, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
            build_fn=_make_necro_chest({"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_underworld_aegis_paladin",
            "Ủng Đại Giáp Thánh Kỵ Sĩ Trấn Ngục",
            "+64 Máu, +9 Giáp, +17% Tốc chạy, Phản đòn 30% · Ủng tấm bạch ngọc nạm ngọc thánh quang giữ vững bước chân Thánh Kỵ Sĩ trước bầy quái thú âm giới (Trọn bộ: +8 Giáp & Phản đòn 70%).",
            "legs", "underworld_aegis_paladin",
            {"bonus_hp": 64, "defense": 9, "move_bonus": 0.17, "thorns_pct": 0.30},
            GLOW_GOLD,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "abyssal_slate"},
            EMI_SANCTUM_GOLD, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_make_necro_greaves({"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 10: requiem_wraith_bard (Bard — 33 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_requiem_wraith_bard",
            "Mũ Trùm Nhạc Kịch Hồn Ca U Minh",
            "+40 Máu, +62 Mana, +8 Giáp, +15% Tốc đánh · Mũ trùm nhung tía ghép nửa mặt nạ xương ngà, dãy ống sáo đồng hồng và trâm đá tím hồng dẫn nhịp bản cầu hồn (Trọn bộ: +28% Sát thương, +23% Tốc đánh & +22% Tốc chạy).",
            "head", "requiem_wraith_bard",
            {"bonus_hp": 40, "bonus_mana": 62, "defense": 8, "haste_bonus": 0.15},
            GLOW_MAGENTA,
            "helm", {"helm_style": "hood", "relief": RELIEF_HARLEQUIN},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "ivory_bone", 5: "obsidian"},
            EMI_REQUIEM_MAGENTA, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_requiem_wraith_opera_hood,
        ),
        _armor_item(
            "chest_requiem_wraith_bard",
            "Lễ Phục Khúc Cầu Hồn U Minh",
            "+54 Máu, +84 Mana, +11 Giáp, +16% Sát thương, +13% Tốc đánh · Lễ phục nhung tía cổ cao nẹp vàng hồng vang vọng giai điệu cầu hồn tiếp sức toàn đội (Trọn bộ: +6.2 Máu/giây & +11.0 Mana/giây).",
            "body", "requiem_wraith_bard",
            {"bonus_hp": 54, "bonus_mana": 84, "defense": 11, "dmg_bonus": 0.16, "haste_bonus": 0.13},
            GLOW_MAGENTA,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "ivory_bone"},
            EMI_REQUIEM_MAGENTA, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
            build_fn=_make_necro_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN}),
        ),
        _armor_item(
            "greaves_requiem_wraith_bard",
            "Ủng Vũ Khúc Cầu Hồn U Minh",
            "+38 Máu, +60 Mana, +8 Giáp, +21% Tốc chạy, +12% Tốc đánh · Ủng lễ phục lướt êm theo từng tiết tấu âm trầm giữa đại sảnh u minh (Trọn bộ: +28% Sát thương & +23% Tốc đánh).",
            "legs", "requiem_wraith_bard",
            {"bonus_hp": 38, "bonus_mana": 60, "defense": 8, "move_bonus": 0.21, "haste_bonus": 0.12},
            GLOW_MAGENTA,
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "ivory_bone"},
            EMI_REQUIEM_MAGENTA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
            build_fn=_make_necro_greaves({"greave_style": "stride", "relief": RELIEF_HARLEQUIN}),
        ),

        # ======================================================================
        # SET 11: embalmer_reaper_alchemist (Alchemist / Reaper — 36 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_embalmer_reaper_alchemist",
            "Mũ Mỏ Quạ Ướp Xác Giả Kim",
            "+46 Máu, +52 Mana, +9 Giáp, +24% Hiệu lực Bình Thuốc · Mũ da vành rộng gắn mặt nạ mỏ quạ đồng thau, đôi bình thủy tinh ngoại chất xanh lá hai bên thái dương và cặp kính sáng lục (Trọn bộ: +30% Sát thương, +46% Hiệu lực Bình Thuốc & Hút 5 Máu).",
            "head", "embalmer_reaper_alchemist",
            {"bonus_hp": 46, "bonus_mana": 52, "defense": 9, "potion_boost": 0.24},
            GLOW_LIME,
            "helm", {"helm_style": "goggles", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_ECTO_LIME, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_embalmer_plague_beak_helm,
        ),
        _armor_item(
            "chest_embalmer_reaper_alchemist",
            "Giáp Lò Ướp Ngoại Chất Tử Linh",
            "+64 Máu, +68 Mana, +12 Giáp, +17% Sát thương, +4.0 Máu/giây · Giáp giả kim tích hợp lò chưng cất ngoại chất chiết lọc tinh hoa hồi phục sinh lực trong trận chiến (Trọn bộ: +30% Sát thương & +46% Hiệu lực Bình Thuốc).",
            "body", "embalmer_reaper_alchemist",
            {"bonus_hp": 64, "bonus_mana": 68, "defense": 12, "dmg_bonus": 0.17, "hp_regen": 4.0},
            GLOW_LIME,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_ECTO_LIME, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_make_necro_chest({"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN}),
        ),
        _armor_item(
            "greaves_embalmer_reaper_alchemist",
            "Ủng Thu Hồn Ướp Xác Giả Kim",
            "+42 Máu, +48 Mana, +8 Giáp, +19% Tốc chạy, Hút 3 Máu · Ủng bọc đồng thau dẫn truyền dịch ngoại chất thu hồi sinh khí sau mỗi đòn công kích (Trọn bộ: +46% Hiệu lực Bình Thuốc & +5.6 Máu/giây).",
            "legs", "embalmer_reaper_alchemist",
            {"bonus_hp": 42, "bonus_mana": 48, "defense": 8, "move_bonus": 0.19, "lifesteal": 3},
            GLOW_LIME,
            "greaves", {"greave_style": "default", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_ECTO_LIME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_make_necro_greaves({"greave_style": "default", "relief": RELIEF_BONE_VEIN}),
        ),

        # ======================================================================
        # SET 12: chronocrypt_warden_chrono (Chronomancer — 39 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_chronocrypt_warden_chrono",
            "Mũ Vòm Nhật Quỹ Mộ Thời Không",
            "+48 Máu, +82 Mana, +10 Giáp, +15% Tốc đánh, -15% Hao Mana · Mũ xanh đêm ghép má xương chạm khắc, vòm đồng cổ sau gáy và mặt nhật quỹ tỏa ánh lam sông quên (Trọn bộ: +31% Sát thương & +24% Tốc đánh).",
            "head", "chronocrypt_warden_chrono",
            {"bonus_hp": 48, "bonus_mana": 82, "defense": 10, "haste_bonus": 0.15, "mana_discount": 0.15},
            GLOW_CYAN,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "bronze", 3: "cyan_core", 4: "ivory_bone"},
            EMI_STYX_CYAN, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_chronocrypt_tomb_dial_helm,
        ),
        _armor_item(
            "chest_chronocrypt_warden_chrono",
            "Chiến Giáp Mộ Thời Không U Minh",
            "+66 Máu, +104 Mana, +13 Giáp, +18% Sát thương, +9.5 Mana/giây · Chiến giáp khảm lõi nhật quỹ u minh điều tiết nhịp chảy thời gian giúp tung chiêu liên tiếp (Trọn bộ: +31% Sát thương & -27% Hồi lướt).",
            "body", "chronocrypt_warden_chrono",
            {"bonus_hp": 66, "bonus_mana": 104, "defense": 13, "dmg_bonus": 0.18, "mp_regen": 9.5},
            GLOW_CYAN,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "bronze", 3: "cyan_core", 4: "ivory_bone"},
            EMI_STYX_CYAN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_make_necro_chest({"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_chronocrypt_warden_chrono",
            "Giáp Chân Nhịp Mộ Thời Không",
            "+44 Máu, +68 Mana, +9 Giáp, +20% Tốc chạy, -19% Hồi lướt · Giáp chân cơ khí nẹp thanh đồng cổ rút ngắn đáng kể độ trễ giữa mỗi cú lướt xuyên thời không (Trọn bộ: +24% Tốc đánh & -24% Hao Mana).",
            "legs", "chronocrypt_warden_chrono",
            {"bonus_hp": 44, "bonus_mana": 68, "defense": 9, "move_bonus": 0.20, "dash_cdr": 0.19},
            GLOW_CYAN,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "bronze", 3: "cyan_core", 4: "ivory_bone"},
            EMI_STYX_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_make_necro_greaves({"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # 15 ENGINEER NECRO-ENGINE ACCESSORIES & TIER-4 WINGS (#37 .. #51)
        # Strict turret_slots cap: EXACTLY 3 accessories (+1 each):
        #   acc_ectoplasm_optic_goggles (+1), acc_soul_pressure_gauge_belt (+1),
        #   acc_necro_capacitor_bandolier (+1).
        # Tier-4 Spectral/Necro-Engine Wings & Jetpacks (2 of 4 total wings here):
        #   acc_ectoplasm_bone_turbine_jetpack (Bậc 4),
        #   acc_wraith_rib_glider_wings (Bậc 4).
        # ======================================================================
        _acc_item(
            "acc_ectoplasm_optic_goggles",
            "Kính Quang Học Ngoại Chất Tử Linh",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +20% Sát thương & +18% Chí mạng với tròng kính bát giác kết hợp ống ngắm dò linh hồn định vị chính xác tử huyệt mục tiêu!",
            {"turret_slots": 1, "dmg_bonus": 0.20, "crit_bonus": 0.18},
            GLOW_TEAL,
            "emblem_ring", {"form": "monocle"},
            {1: "abyssal_slate", 2: "ivory_bone", 3: "soul_teal", 4: "dark_steel"},
            EMI_SOUL_TEAL, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_ectoplasm_optic_goggles,
        ),
        _acc_item(
            "acc_soul_pressure_gauge_belt",
            "Thắt Lưng Đồng Hồ Áp Suất Linh Hồn",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +22% Tốc đánh & +19% Sát thương từ khóa đồng hồ áp suất ngọc lục bảo kết nối đôi bình chứa ngoại chất tăng tốc nhịp bắn!",
            {"turret_slots": 1, "haste_bonus": 0.22, "dmg_bonus": 0.19},
            GLOW_EMERALD,
            "emblem_ring", {"form": "medallion"},
            {1: "verdigris", 2: "brass", 3: "emerald", 4: "abyssal_slate"},
            EMI_PHYLACTERY_EMERALD, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_soul_pressure_gauge_belt,
        ),
        _acc_item(
            "acc_necro_capacitor_bandolier",
            "Dây Đeo Chéo Tụ Hồn Động Cơ U Minh",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +22% Sát thương & +17% Tốc chạy với dây đeo chéo gắn ba bình tụ hồn tinh thể tím duy trì mạch cấp nguồn liên tục tới dàn tháp pháo!",
            {"turret_slots": 1, "dmg_bonus": 0.22, "move_bonus": 0.17},
            GLOW_VIOLET,
            "emblem_ring", {"form": "medallion"},
            {1: "obsidian", 2: "silver", 3: "void_core", 4: "leather_dark"},
            EMI_LICH_VIOLET, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_necro_capacitor_bandolier,
        ),
        _acc_item(
            "acc_ectoplasm_bone_turbine_jetpack",
            "Động Cơ Phản Lực Tuốc-Bin Xương Ngoại Chất",
            "Phụ kiện Bay Tối Thượng (Bậc 4 U Minh): Bộ động cơ phản lực đôi bọc gân xương thép gắn đồng hồ đo hồn và luồng đẩy ngoại chất xanh ngọc bùng nổ, Nhảy Đôi, +44% Tốc chạy, +19% Tốc đánh & +10 Giáp!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.44, "haste_bonus": 0.19, "defense": 10},
            GLOW_TEAL,
            "wings", {"jetpack": True, "relief": RELIEF_BONE_VEIN},
            {1: "abyssal_slate", 2: "ivory_bone", 3: "soul_teal", 4: "dark_steel"},
            EMI_SOUL_TEAL, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_ectoplasm_bone_turbine_jetpack,
        ),
        _acc_item(
            "acc_wraith_rib_glider_wings",
            "Đôi Cánh Lượn Khung Sườn U Hồn",
            "Phụ kiện Bay Tối Thượng (Bậc 4 U Minh): Đôi cánh lượn ghép từ khung sườn xương ngà uốn cong căng lớp vải liệm tối màu đính cụm tinh thể lục bảo dọc sống cánh, Nhảy Đôi, +45% Tốc chạy, +20% Sát thương & +18% Chí mạng!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.45, "dmg_bonus": 0.20, "crit_bonus": 0.18},
            GLOW_EMERALD,
            "wings", {"jetpack": False, "relief": RELIEF_BONE_VEIN},
            {1: "reaper_cloak", 2: "ivory_bone", 3: "emerald", 4: "abyssal_slate", 5: "verdigris"},
            EMI_PHYLACTERY_EMERALD, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_wraith_rib_glider_wings,
        ),
        _acc_item(
            "acc_soul_compass_pocket_watch",
            "Đồng Hồ La Bàn Dẫn Hồn Bỏ Túi",
            "Phụ kiện Kỹ Sư: +24% Chí mạng, +19% Sát thương & +14% Tốc đánh từ chiếc đồng hồ bỏ túi nắp đồng bật mở lộ mặt la bàn linh hồn sáng xanh ngọc!",
            {"crit_bonus": 0.24, "dmg_bonus": 0.19, "haste_bonus": 0.14},
            GLOW_TEAL,
            "emblem_ring", {"form": "watch"},
            {1: "abyssal_slate", 2: "brass", 3: "soul_teal", 4: "obsidian"},
            EMI_SOUL_TEAL, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_soul_compass_pocket_watch,
        ),
        _acc_item(
            "acc_skeletal_steel_gauntlet",
            "Găng Tay Khung Xương Thép Hồn",
            "Phụ kiện Kỹ Sư: +56% Sức đào khoáng sản, +20% Tốc đánh, +15% Tốc chạy & +13% Chí mạng với ngón khớp xương thép nạm ba mũi tinh thể lục bảo khoan thủng mọi vách đá hầm mộ!",
            {"mine_bonus": 0.56, "haste_bonus": 0.20, "move_bonus": 0.15, "crit_bonus": 0.13},
            GLOW_EMERALD,
            "emblem_ring", {"form": "medallion"},
            {1: "dark_steel", 2: "ivory_bone", 3: "emerald", 4: "obsidian"},
            EMI_PHYLACTERY_EMERALD, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_skeletal_steel_gauntlet,
        ),
        _acc_item(
            "acc_spectral_spur_boots",
            "Ủng Cựa Đẩy U Hồn Thép Xương",
            "Phụ kiện Kỹ Sư: +33% Tốc chạy, Mở khóa Nhảy Đôi nhờ ống đẩy hồn xanh ngọc sau gót cùng cặp cánh xương cắt gió, -27% Hồi lướt & +10 Giáp!",
            {"move_bonus": 0.33, "double_jump": 1, "dash_cdr": 0.27, "defense": 10},
            GLOW_TEAL,
            "emblem_ring", {"form": "boot"},
            {1: "abyssal_slate", 2: "ivory_bone", 3: "soul_teal", 4: "dark_steel"},
            EMI_SOUL_TEAL, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_spectral_spur_boots,
        ),
        _acc_item(
            "acc_bone_rib_tower_shield",
            "Đại Khiên Sườn Xương Hắc Diện",
            "Phụ kiện Kỹ Sư: +14 Giáp, -29% Hồi lướt, Giảm 6% Sát thương nhận & húc văng kẻ địch bằng tấm khiên nẹp ba sườn xương uốn cong gây 76 Sát thương xung kích!",
            {"defense": 14, "dash_bash": 76, "dash_cdr": 0.29, "dmg_reduction": 0.06},
            GLOW_VIOLET,
            "shield_acc", {"shape": "buckler", "relief": RELIEF_BONE_VEIN},
            {1: "obsidian", 2: "ivory_bone", 3: "void_core", 4: "dark_steel"},
            EMI_LICH_VIOLET, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_bone_rib_tower_shield,
        ),
        _acc_item(
            "acc_underworld_obsidian_bulwark",
            "Đại Khiên Cổng Mộ Hắc Diện Thạch",
            "Phụ kiện Phòng Thủ Kỹ Sư: +16 Giáp, +90 Máu, Giảm 8% Sát thương nhận & Phản đòn 44% từ cánh cổng mộ hắc diện nẹp trụ đồng rực sáng khe lửa địa ngục!",
            {"defense": 16, "bonus_hp": 90, "dmg_reduction": 0.08, "thorns_pct": 0.44},
            GLOW_EMBER,
            "shield_acc", {"shape": "aegis", "relief": RELIEF_BONE_VEIN},
            {1: "obsidian", 2: "bronze", 3: "flame_core", 4: "abyssal_slate"},
            EMI_FURNACE_EMBER, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_underworld_obsidian_bulwark,
        ),
        _acc_item(
            "acc_grave_rivet_pauldron",
            "Giáp Vai Đinh Tán Xiềng Mộ",
            "Phụ kiện Kỹ Sư: +14 Giáp, +95 Máu, hồi +5.0 Máu/giây & Giảm 6% Sát thương nhận với tầng giáp vai nạm đinh tán dựng vây ba viên ngọc dẫn hồn hộ thể!",
            {"defense": 14, "bonus_hp": 95, "hp_regen": 5.0, "dmg_reduction": 0.06},
            GLOW_TEAL,
            "shield_acc", {"shape": "heater"},
            {1: "abyssal_slate", 2: "silver", 3: "soul_teal", 4: "dark_steel"},
            EMI_SOUL_TEAL, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_grave_rivet_pauldron,
        ),
        _acc_item(
            "acc_ectoplasm_manifold_bracer",
            "Vòng Tay Ống Dẫn Ngoại Chất",
            "Phụ kiện Kỹ Sư: +21% Sát thương, Hút 4 Máu, +18% Tốc đánh & hồi +3.6 Máu/giây với đôi vòng ống dẫn ngoại chất sáng ngọc lục bảo quấn quanh cổ tay đồng cổ!",
            {"dmg_bonus": 0.21, "lifesteal": 4, "haste_bonus": 0.18, "hp_regen": 3.6},
            GLOW_EMERALD,
            "emblem_ring", {"form": "medallion"},
            {1: "verdigris", 2: "brass", 3: "emerald", 4: "obsidian"},
            EMI_PHYLACTERY_EMERALD, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_ectoplasm_manifold_bracer,
        ),
        _acc_item(
            "acc_necro_cell_backpack",
            "Bình Tích Điện Tụ Hồn Hắc Diện",
            "Phụ kiện Kỹ Sư: +100 Mana tối đa, +12.0 Mana/giây Hồi Mana, -25% Hao Mana & +14% Tốc đánh từ giá nguồn hắc diện chứa ba ống tinh thể hộp hồn sáng tím!",
            {"bonus_mana": 100, "mp_regen": 12.0, "mana_discount": 0.25, "haste_bonus": 0.14},
            GLOW_VIOLET,
            "emblem_ring", {"form": "medallion"},
            {1: "obsidian", 2: "brass", 3: "void_core", 4: "abyssal_slate"},
            EMI_LICH_VIOLET, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_necro_cell_backpack,
        ),
        _acc_item(
            "acc_soulsteel_torque_wrench_badge",
            "Thước Kẹp Lực Thép Hồn Tử Linh",
            "Phụ kiện Kỹ Sư: +21% Chí mạng, +44% Sức đào khoáng sản, +19% Sát thương & +9 Giáp từ đôi hàm kẹp thép hồn giữ chặt viên tinh thể xanh ngọc chuẩn xác!",
            {"crit_bonus": 0.21, "mine_bonus": 0.44, "dmg_bonus": 0.19, "defense": 9},
            GLOW_TEAL,
            "emblem_ring", {"form": "medallion"},
            {1: "dark_steel", 2: "silver", 3: "soul_teal", 4: "obsidian"},
            EMI_SOUL_TEAL, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_soulsteel_torque_wrench_badge,
        ),
        _acc_item(
            "acc_catacomb_cleat_boots",
            "Ủng Đinh Sắt Hầm Mộ Địa Ngục",
            "Phụ kiện Kỹ Sư: +30% Tốc chạy, -26% Hồi lướt, +42% Sức đào khoáng sản & +11 Giáp với đế móng sắt bám đá cùng trụ đẩy lửa lò sau gót!",
            {"move_bonus": 0.30, "dash_cdr": 0.26, "mine_bonus": 0.42, "defense": 11},
            GLOW_EMBER,
            "emblem_ring", {"form": "boot"},
            {1: "abyssal_slate", 2: "bronze", 3: "flame_core", 4: "dark_steel"},
            EMI_FURNACE_EMBER, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_catacomb_cleat_boots,
        ),

        # ======================================================================
        # 15 MULTI-CLASS UNDERWORLD ACCESSORIES & TIER-4 WINGS (#52 .. #66)
        # Covers ALL 10 non-Engineer classes (melee, ranger, mage, summoner,
        # rogue, paladin, bard, alchemist, reaper, chronomancer)
        # + 3 Universal Mobility / Bulwark / Auto-Mana + 2x Tier-4 Flagship Wings!
        # ======================================================================
        _acc_item(
            "acc_hellbone_spiked_vambrace",
            "Hộ Uyển Nanh Xương Địa Ngục",
            "Phụ kiện Chiến Binh: +24% Sát thương, Hút 5 Máu cận chiến, +17% Tốc đánh & +11 Giáp với hộ uyển thép huyết dựng bốn mũi nanh xương ôm viên huyết ngọc địa ngục!",
            {"dmg_bonus": 0.24, "lifesteal": 5, "haste_bonus": 0.17, "defense": 11},
            GLOW_CRIMSON,
            "emblem_ring", {"form": "medallion"},
            {1: "crimson_metal", 2: "ivory_bone", 3: "crimson_core", 4: "obsidian"},
            EMI_HELL_CRIMSON, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_hellbone_spiked_vambrace,
        ),
        _acc_item(
            "acc_wraith_fang_quiver",
            "Ống Tên Nanh Xương U Hồn",
            "Phụ kiện Xạ Thủ: +25% Chí mạng, +21% Sát thương tầm xa & +17% Tốc chạy chứa bốn mũi tên pha lê lục bảo xé gió săn lùng linh hồn lạc lối!",
            {"crit_bonus": 0.25, "dmg_bonus": 0.21, "move_bonus": 0.17},
            GLOW_EMERALD,
            "emblem_ring", {"form": "medallion"},
            {1: "reaper_cloak", 2: "bronze", 3: "emerald", 4: "leather_dark", 5: "ivory_bone"},
            EMI_PHYLACTERY_EMERALD, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_wraith_fang_quiver,
        ),
        _acc_item(
            "acc_phylactery_star_medallion",
            "Huy Chương Bát Giác Hộp Hồn",
            "Phụ kiện Pháp Sư: +100 Mana tối đa, -26% Hao Mana, +12.0 Mana/giây Hồi Mana & +19% Sát thương phép với tám mũi chông xương ôm trọn khối ngọc hộp hồn tím!",
            {"bonus_mana": 100, "mana_discount": 0.26, "mp_regen": 12.0, "dmg_bonus": 0.19},
            GLOW_VIOLET,
            "emblem_ring", {"form": "medallion"},
            {1: "void_purple", 2: "skull_cream", 3: "void_core", 4: "obsidian"},
            EMI_LICH_VIOLET, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_phylactery_star_medallion,
        ),
        _acc_item(
            "acc_grave_chain_cloak_clasp",
            "Khóa Áo Choàng Xiềng Mộ U Minh",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +23% Sát thương triệu hồi & +10.0 Mana/giây Hồi Mana với cổ áo vải tối cài xích sắt mộ nối đôi viên ngọc dẫn hồn!",
            {"summon_slots": 2, "dmg_bonus": 0.23, "mp_regen": 10.0},
            GLOW_TEAL,
            "emblem_ring", {"form": "medallion"},
            {1: "reaper_cloak", 2: "silver", 3: "soul_teal", 4: "abyssal_slate", 5: "ivory_bone"},
            EMI_SOUL_TEAL, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_grave_chain_cloak_clasp,
        ),
        _acc_item(
            "acc_styx_crescent_glaive_pin",
            "Huy Hiệu Tứ Liêm Sông Quên",
            "Phụ kiện Sát Thủ: +23% Chí mạng, -33% Hồi lướt & +23% Tốc chạy với bốn lưỡi liêm bạc uốn xoáy quanh viên tinh thể sông quên xanh lam!",
            {"crit_bonus": 0.23, "dash_cdr": 0.33, "move_bonus": 0.23},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "rogue_indigo", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            EMI_STYX_CYAN, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_styx_crescent_glaive_pin,
        ),
        _acc_item(
            "acc_sanctified_tomb_kite_shield",
            "Khiên Thánh Trấn Ngục U Minh",
            "Phụ kiện Thánh Kỵ Sĩ: +16 Giáp, +90 Máu, Phản đòn 52% & Giảm 8% Sát thương nhận dưới dấu thập vàng ròng hộ mệnh bảo vệ Thánh Kỵ Sĩ nơi cửa địa ngục!",
            {"defense": 16, "bonus_hp": 90, "thorns_pct": 0.52, "dmg_reduction": 0.08},
            GLOW_GOLD,
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "abyssal_slate"},
            EMI_SANCTUM_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_sanctified_tomb_kite_shield,
        ),
        _acc_item(
            "acc_requiem_bone_cuff",
            "Vòng Cổ Tay Khúc Cầu Hồn",
            "Phụ kiện Nhạc Sư: +24% Tốc đánh, +21% Sát thương, +20% Tốc chạy & hồi +4.2 Máu/giây với vòng cổ tay vàng hồng đính bốn mũi pha lê âm hưởng tím hồng!",
            {"haste_bonus": 0.24, "dmg_bonus": 0.21, "move_bonus": 0.20, "hp_regen": 4.2},
            GLOW_MAGENTA,
            "emblem_ring", {"form": "medallion"},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "ivory_bone"},
            EMI_REQUIEM_MAGENTA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_requiem_bone_cuff,
        ),
        _acc_item(
            "acc_embalmer_vial_holster",
            "Giá Đeo Lọ Ngoại Chất Ướp Xác",
            "Phụ kiện Giả Kim Sư: +54% Hiệu lực Bình Thuốc, hồi +5.5 Máu/giây, +20% Sát thương & +15% Tốc đánh với giá da đeo hông kẹp bốn lọ tinh chất lục quang!",
            {"potion_boost": 0.54, "hp_regen": 5.5, "dmg_bonus": 0.20, "haste_bonus": 0.15},
            GLOW_LIME,
            "emblem_ring", {"form": "medallion"},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_ECTO_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_embalmer_vial_holster,
        ),
        _acc_item(
            "acc_malphas_skull_signet",
            "Nhẫn Ấn Hộp Hồn Bệ Hạ Tử Linh",
            "Phụ kiện Tử Thần: +24% Sát thương, +20% Chí mạng, Hút 5 Máu & +16% Tốc đánh với chiếc nhẫn ấn hắc diện dựng đôi vuốt xương ôm chặt viên ngọc hộp hồn tím!",
            {"dmg_bonus": 0.24, "crit_bonus": 0.20, "lifesteal": 5, "haste_bonus": 0.16},
            GLOW_VIOLET,
            "emblem_ring", {"form": "ring"},
            {1: "obsidian", 2: "ivory_bone", 3: "void_core", 4: "abyssal_slate"},
            EMI_LICH_VIOLET, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_malphas_skull_signet,
        ),
        _acc_item(
            "acc_chronocrypt_sundial_clasp",
            "Mặt Nhật Quỹ Bát Giác Mộ Thời Không",
            "Phụ kiện Thời Không: +23% Tốc đánh, -23% Hao Mana, -30% Hồi lướt & +85 Mana tối đa với đĩa nhật quỹ bát giác dựng kim đồng cùng sáu dấu ấn sáng lam!",
            {"haste_bonus": 0.23, "mana_discount": 0.23, "dash_cdr": 0.30, "bonus_mana": 85},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "chrono_navy", 2: "bronze", 3: "cyan_core", 4: "ivory_bone"},
            EMI_STYX_CYAN, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_chronocrypt_sundial_clasp,
        ),
        _acc_item(
            "acc_hellfire_heel_spurs",
            "Đôi Cựa Bánh Răng Lửa Địa Ngục",
            "Phụ kiện Cơ Động: +30% Tốc chạy, -31% Hồi lướt, +10 Giáp & húc văng kẻ địch bằng bánh răng năm chấu phóng tia lửa địa ngục gây 66 Sát thương xung kích!",
            {"move_bonus": 0.30, "dash_cdr": 0.31, "dash_bash": 66, "defense": 10},
            GLOW_CRIMSON,
            "emblem_ring", {"form": "boot"},
            {1: "crimson_metal", 2: "ivory_bone", 3: "crimson_core", 4: "obsidian"},
            EMI_HELL_CRIMSON, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_hellfire_heel_spurs,
        ),
        _acc_item(
            "acc_catacomb_round_buckler",
            "Khiên Tròn Đinh Tán Hầm Mộ",
            "Phụ kiện Hộ Vệ: +15 Giáp, +80 Máu, Phản đòn 48% & hồi +4.6 Máu/giây từ tấm khiên mười hai cạnh viền đồng cổ nạm ngọc lục bảo giữa tâm!",
            {"defense": 15, "bonus_hp": 80, "thorns_pct": 0.48, "hp_regen": 4.6},
            GLOW_EMERALD,
            "shield_acc", {"shape": "heater", "relief": RELIEF_BONE_VEIN},
            {1: "abyssal_slate", 2: "copper", 3: "emerald", 4: "dark_steel"},
            EMI_PHYLACTERY_EMERALD, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_catacomb_round_buckler,
        ),
        _acc_item(
            "acc_phylactery_siphon_vial",
            "Ống Nén Hút Pháp Lực Hộp Hồn",
            "Phụ kiện Pháp Lực: +100 Mana tối đa, -25% Hao Mana, +10.5 Mana/giây Hồi Mana & Tự động uống Bình Mana từ bình nén ngang hai van đồng chứa linh dịch lục bảo!",
            {"bonus_mana": 100, "auto_mana": 1, "mana_discount": 0.25, "mp_regen": 10.5},
            GLOW_EMERALD,
            "emblem_ring", {"form": "medallion"},
            {1: "verdigris", 2: "brass", 3: "emerald", 4: "abyssal_slate"},
            EMI_PHYLACTERY_EMERALD, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_phylactery_siphon_vial,
        ),
        _acc_item(
            "acc_soul_furnace_exhaust_wings",
            "Đôi Cánh Ống Xả Lò Đốt Linh Hồn",
            "Phụ kiện Bay Tối Thượng (Bậc 4 Địa Ngục): Đôi cánh khung thép đen lắp sáu ống xả lò rèn đồng cổ phụt luồng lửa hỏa ngục hừng hực, Nhảy Đôi, +45% Tốc chạy, +20% Tốc đánh, +20% Sát thương & -27% Hồi lướt!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.45, "haste_bonus": 0.20, "dmg_bonus": 0.20, "dash_cdr": 0.27},
            GLOW_EMBER,
            "wings", {"jetpack": False, "relief": RELIEF_BONE_VEIN},
            {1: "abyssal_slate", 2: "bronze", 3: "flame_core", 4: "obsidian"},
            EMI_FURNACE_EMBER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_soul_furnace_exhaust_wings,
        ),
        _acc_item(
            "acc_malphas_lich_sovereign_wings",
            "Đôi Cánh Xương Bệ Hạ Tử Linh U Minh",
            "Phụ kiện Bay Tối Thượng (Bậc 4 U Minh): Đôi cánh xương khổng lồ ghép năm tầng đốt cốt ngà vươn cao nạm các nút tinh thể hộp hồn tím rực sáng giữa bóng đêm, Nhảy Đôi, +46% Tốc chạy, +22% Sát thương, +20% Chí mạng & -28% Hồi lướt!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.46, "dmg_bonus": 0.22, "crit_bonus": 0.20, "dash_cdr": 0.28},
            GLOW_VIOLET,
            "wings", {"jetpack": False, "relief": RELIEF_BONE_VEIN},
            {1: "obsidian", 2: "ivory_bone", 3: "void_core", 4: "dark_steel", 5: "void_purple"},
            EMI_LICH_VIOLET, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_malphas_lich_sovereign_wings,
        ),
    ]

    # ==========================================================================
    # 66 UNIQUE 4-INGREDIENT CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS)
    # 66/66 unique (station, frozenset(ing.keys())) signatures · ZERO collisions
    # Ingredients STRICTLY: 3 of the 8 Batch 11 shared materials + 1 DISTINCT,
    # slot-specific purely 7-leaf base-reachable non-boss-locked material
    # verified transitively in `data/gamedata_compiled.json`!
    # Batch 11 shared materials:
    #   mat_soulsteel_bone_ingot, mat_phylactery_jade_glass,
    #   mat_ectoplasm_turbine_coil, mat_grave_chain_rivets,
    #   mat_necro_capacitor_urn, mat_wraith_shroud_cloth,
    #   mat_underworld_obsidian_slab, mat_soul_lantern_optic
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_soul_engine
        _recipe("helm_engineer_soul_engine", "station_furnace", {"mat_soulsteel_bone_ingot": 4, "mat_soul_lantern_optic": 3, "mat_phylactery_jade_glass": 3, "mat_prism_lens": 2}),
        _recipe("chest_engineer_soul_engine", "station_furnace", {"mat_soulsteel_bone_ingot": 6, "mat_necro_capacitor_urn": 4, "mat_grave_chain_rivets": 3, "mat_boiler_plate": 3}),
        _recipe("greaves_engineer_soul_engine", "station_furnace", {"mat_soulsteel_bone_ingot": 5, "mat_ectoplasm_turbine_coil": 3, "mat_grave_chain_rivets": 3, "mat_steam_piston": 2}),

        # Set 02: engineer_ectoplasm_autoclave
        _recipe("helm_engineer_ectoplasm_autoclave", "station_workbench", {"mat_ectoplasm_turbine_coil": 4, "mat_phylactery_jade_glass": 3, "mat_soul_lantern_optic": 3, "mat_boreal_lens": 2}),
        _recipe("chest_engineer_ectoplasm_autoclave", "station_workbench", {"mat_ectoplasm_turbine_coil": 6, "mat_soulsteel_bone_ingot": 5, "mat_necro_capacitor_urn": 4, "mat_pressure_hull_plate": 3}),
        _recipe("greaves_engineer_ectoplasm_autoclave", "station_workbench", {"mat_ectoplasm_turbine_coil": 4, "mat_grave_chain_rivets": 4, "mat_wraith_shroud_cloth": 3, "mat_frost_piston": 3}),

        # Set 03: engineer_soulsteel_exoskeleton
        _recipe("helm_engineer_soulsteel_exoskeleton", "station_altar", {"mat_soulsteel_bone_ingot": 5, "mat_soul_lantern_optic": 4, "mat_underworld_obsidian_slab": 3, "mat_deepsea_lens": 2}),
        _recipe("chest_engineer_soulsteel_exoskeleton", "station_altar", {"mat_soulsteel_bone_ingot": 6, "mat_underworld_obsidian_slab": 5, "mat_necro_capacitor_urn": 4, "mat_faraday_mesh": 3}),
        _recipe("greaves_engineer_soulsteel_exoskeleton", "station_altar", {"mat_soulsteel_bone_ingot": 5, "mat_ectoplasm_turbine_coil": 4, "mat_grave_chain_rivets": 3, "mat_servo_motor": 3}),

        # Set 04: hellbone_dreadnought_melee
        _recipe("helm_hellbone_dreadnought_melee", "station_furnace", {"mat_soulsteel_bone_ingot": 5, "mat_underworld_obsidian_slab": 4, "mat_grave_chain_rivets": 3, "mat_horizon_glass_optic": 2}),
        _recipe("chest_hellbone_dreadnought_melee", "station_furnace", {"mat_soulsteel_bone_ingot": 7, "mat_underworld_obsidian_slab": 5, "mat_grave_chain_rivets": 4, "mat_glacial_plate": 4}),
        _recipe("greaves_hellbone_dreadnought_melee", "station_furnace", {"mat_soulsteel_bone_ingot": 5, "mat_underworld_obsidian_slab": 4, "mat_ectoplasm_turbine_coil": 3, "mat_hydro_piston": 2}),

        # Set 05: soulhunter_wraith_ranger
        _recipe("helm_soulhunter_wraith_ranger", "station_workbench", {"mat_wraith_shroud_cloth": 4, "mat_soul_lantern_optic": 3, "mat_phylactery_jade_glass": 3, "mat_abyssal_porthole": 2}),
        _recipe("chest_soulhunter_wraith_ranger", "station_workbench", {"mat_wraith_shroud_cloth": 5, "mat_soulsteel_bone_ingot": 5, "mat_grave_chain_rivets": 3, "mat_bulkhead_rib_frame": 3}),
        _recipe("greaves_soulhunter_wraith_ranger", "station_workbench", {"mat_wraith_shroud_cloth": 4, "mat_grave_chain_rivets": 3, "mat_ectoplasm_turbine_coil": 3, "mat_clockwork_spring": 3}),

        # Set 06: malphas_phylactery_mage
        _recipe("helm_malphas_phylactery_mage", "station_altar", {"mat_wraith_shroud_cloth": 4, "mat_phylactery_jade_glass": 4, "mat_necro_capacitor_urn": 3, "mat_cyber_sensor": 2}),
        _recipe("chest_malphas_phylactery_mage", "station_altar", {"mat_wraith_shroud_cloth": 6, "mat_phylactery_jade_glass": 4, "mat_necro_capacitor_urn": 4, "item_bar_aether": 5}),
        _recipe("greaves_malphas_phylactery_mage", "station_altar", {"mat_wraith_shroud_cloth": 4, "mat_phylactery_jade_glass": 3, "mat_soul_lantern_optic": 3, "mat_superconductor_ring": 2}),

        # Set 07: ossuary_necrolord_summoner
        _recipe("helm_ossuary_necrolord_summoner", "station_altar", {"mat_soulsteel_bone_ingot": 4, "mat_phylactery_jade_glass": 4, "mat_necro_capacitor_urn": 3, "mat_vacuum_diode": 2}),
        _recipe("chest_ossuary_necrolord_summoner", "station_altar", {"mat_soulsteel_bone_ingot": 6, "mat_necro_capacitor_urn": 4, "mat_wraith_shroud_cloth": 4, "mat_aether_capacitor": 3}),
        _recipe("greaves_ossuary_necrolord_summoner", "station_altar", {"mat_soulsteel_bone_ingot": 4, "mat_phylactery_jade_glass": 4, "mat_wraith_shroud_cloth": 3, "mat_nautilus_servo": 2}),

        # Set 08: styx_phantom_rogue
        _recipe("helm_styx_phantom_rogue", "station_workbench", {"mat_wraith_shroud_cloth": 4, "mat_soul_lantern_optic": 3, "mat_underworld_obsidian_slab": 3, "mat_neon_tube": 2}),
        _recipe("chest_styx_phantom_rogue", "station_workbench", {"mat_wraith_shroud_cloth": 5, "mat_underworld_obsidian_slab": 4, "mat_grave_chain_rivets": 4, "mat_glacial_bulkhead": 2}),
        _recipe("greaves_styx_phantom_rogue", "station_workbench", {"mat_wraith_shroud_cloth": 4, "mat_underworld_obsidian_slab": 3, "mat_ectoplasm_turbine_coil": 3, "mat_flywheel_disc": 3}),

        # Set 09: underworld_aegis_paladin
        _recipe("helm_underworld_aegis_paladin", "station_altar", {"mat_soulsteel_bone_ingot": 5, "mat_underworld_obsidian_slab": 4, "mat_phylactery_jade_glass": 4, "mat_aurora_circuit": 2}),
        _recipe("chest_underworld_aegis_paladin", "station_altar", {"mat_soulsteel_bone_ingot": 7, "mat_underworld_obsidian_slab": 5, "mat_grave_chain_rivets": 5, "mat_steam_core": 3}),
        _recipe("greaves_underworld_aegis_paladin", "station_altar", {"mat_soulsteel_bone_ingot": 5, "mat_grave_chain_rivets": 4, "mat_ectoplasm_turbine_coil": 4, "mat_ballast_valve": 3}),

        # Set 10: requiem_wraith_bard
        _recipe("helm_requiem_wraith_bard", "station_workbench", {"mat_wraith_shroud_cloth": 4, "mat_phylactery_jade_glass": 4, "mat_soul_lantern_optic": 3, "mat_boreal_prism_core": 2}),
        _recipe("chest_requiem_wraith_bard", "station_workbench", {"mat_wraith_shroud_cloth": 5, "mat_ectoplasm_turbine_coil": 4, "mat_necro_capacitor_urn": 3, "mat_aurora_fiber": 4}),
        _recipe("greaves_requiem_wraith_bard", "station_workbench", {"mat_wraith_shroud_cloth": 4, "mat_grave_chain_rivets": 3, "mat_phylactery_jade_glass": 3, "mat_coolant_valve": 2}),

        # Set 11: embalmer_reaper_alchemist
        _recipe("helm_embalmer_reaper_alchemist", "station_workbench", {"mat_necro_capacitor_urn": 4, "mat_soul_lantern_optic": 3, "mat_phylactery_jade_glass": 3, "mat_pressure_regulator": 2}),
        _recipe("chest_embalmer_reaper_alchemist", "station_workbench", {"mat_necro_capacitor_urn": 5, "mat_wraith_shroud_cloth": 4, "mat_ectoplasm_turbine_coil": 4, "mat_cryo_condenser": 2}),
        _recipe("greaves_embalmer_reaper_alchemist", "station_workbench", {"mat_necro_capacitor_urn": 4, "mat_phylactery_jade_glass": 4, "mat_grave_chain_rivets": 3, "mat_alchemical_valve": 2}),

        # Set 12: chronocrypt_warden_chrono
        _recipe("helm_chronocrypt_warden_chrono", "station_altar", {"mat_soul_lantern_optic": 4, "mat_underworld_obsidian_slab": 4, "mat_necro_capacitor_urn": 3, "mat_polar_stabilizer": 2}),
        _recipe("chest_chronocrypt_warden_chrono", "station_altar", {"mat_soul_lantern_optic": 5, "mat_underworld_obsidian_slab": 5, "mat_phylactery_jade_glass": 4, "mat_aether_coil_bus": 2}),
        _recipe("greaves_chronocrypt_warden_chrono", "station_altar", {"mat_soul_lantern_optic": 4, "mat_underworld_obsidian_slab": 4, "mat_ectoplasm_turbine_coil": 3, "mat_cryo_coil": 2}),

        # 15 Engineer Necro-Engine Accessories + Tier-4 Wings
        _recipe("acc_ectoplasm_optic_goggles", "station_workbench", {"mat_soulsteel_bone_ingot": 4, "mat_soul_lantern_optic": 4, "mat_phylactery_jade_glass": 3, "mat_cyber_circuit": 2}),
        _recipe("acc_soul_pressure_gauge_belt", "station_altar", {"mat_ectoplasm_turbine_coil": 5, "mat_soulsteel_bone_ingot": 4, "mat_grave_chain_rivets": 4, "mat_pressure_gauge": 3}),
        _recipe("acc_necro_capacitor_bandolier", "station_furnace", {"mat_necro_capacitor_urn": 5, "mat_grave_chain_rivets": 5, "mat_soulsteel_bone_ingot": 3, "mat_brass_gear": 4}),
        _recipe("acc_ectoplasm_bone_turbine_jetpack", "station_altar", {"mat_ectoplasm_turbine_coil": 7, "mat_soulsteel_bone_ingot": 6, "mat_necro_capacitor_urn": 5, "mat_turbine_blade": 4}),
        _recipe("acc_wraith_rib_glider_wings", "station_altar", {"mat_wraith_shroud_cloth": 6, "mat_soulsteel_bone_ingot": 6, "mat_phylactery_jade_glass": 5, "mat_zephyr_rudder_fin": 3}),
        _recipe("acc_soul_compass_pocket_watch", "station_workbench", {"mat_soul_lantern_optic": 4, "mat_soulsteel_bone_ingot": 4, "mat_phylactery_jade_glass": 3, "mat_sky_sextant_arc": 3}),
        _recipe("acc_skeletal_steel_gauntlet", "station_furnace", {"mat_soulsteel_bone_ingot": 5, "mat_grave_chain_rivets": 4, "mat_phylactery_jade_glass": 3, "item_bar_copper": 6}),
        _recipe("acc_spectral_spur_boots", "station_workbench", {"mat_ectoplasm_turbine_coil": 5, "mat_soulsteel_bone_ingot": 4, "mat_wraith_shroud_cloth": 4, "mat_copper_piping": 4}),
        _recipe("acc_bone_rib_tower_shield", "station_furnace", {"mat_underworld_obsidian_slab": 5, "mat_soulsteel_bone_ingot": 5, "mat_grave_chain_rivets": 4, "mat_abyssal_ingot": 4}),
        _recipe("acc_underworld_obsidian_bulwark", "station_altar", {"mat_underworld_obsidian_slab": 7, "mat_soulsteel_bone_ingot": 5, "mat_grave_chain_rivets": 4, "mat_cryo_ingot": 4}),
        _recipe("acc_grave_rivet_pauldron", "station_workbench", {"mat_grave_chain_rivets": 5, "mat_soulsteel_bone_ingot": 5, "mat_soul_lantern_optic": 3, "mat_arc_coil": 3}),
        _recipe("acc_ectoplasm_manifold_bracer", "station_furnace", {"mat_ectoplasm_turbine_coil": 5, "mat_phylactery_jade_glass": 4, "mat_grave_chain_rivets": 3, "mat_hv_capacitor": 3}),
        _recipe("acc_necro_cell_backpack", "station_furnace", {"mat_necro_capacitor_urn": 5, "mat_underworld_obsidian_slab": 4, "mat_phylactery_jade_glass": 4, "mat_liquid_nitrogen_canister": 3}),
        _recipe("acc_soulsteel_torque_wrench_badge", "station_workbench", {"mat_soulsteel_bone_ingot": 4, "mat_grave_chain_rivets": 4, "mat_soul_lantern_optic": 3, "mat_solder_bar": 3}),
        _recipe("acc_catacomb_cleat_boots", "station_furnace", {"mat_underworld_obsidian_slab": 5, "mat_grave_chain_rivets": 4, "mat_ectoplasm_turbine_coil": 4, "item_bar_iron": 6}),

        # 15 Multi-Class Underworld Accessories + Tier-4 Flagship Wings
        _recipe("acc_hellbone_spiked_vambrace", "station_furnace", {"mat_soulsteel_bone_ingot": 5, "mat_underworld_obsidian_slab": 5, "mat_grave_chain_rivets": 3, "mat_tesla_ingot": 4}),
        _recipe("acc_wraith_fang_quiver", "station_workbench", {"mat_wraith_shroud_cloth": 5, "mat_phylactery_jade_glass": 4, "mat_soulsteel_bone_ingot": 4, "mat_neon_filament": 3}),
        _recipe("acc_phylactery_star_medallion", "station_altar", {"mat_phylactery_jade_glass": 5, "mat_necro_capacitor_urn": 4, "mat_wraith_shroud_cloth": 4, "item_crystal_aether": 5}),
        _recipe("acc_grave_chain_cloak_clasp", "station_altar", {"mat_wraith_shroud_cloth": 5, "mat_grave_chain_rivets": 4, "mat_soul_lantern_optic": 4, "mat_voltaic_cell": 3}),
        _recipe("acc_styx_crescent_glaive_pin", "station_workbench", {"mat_underworld_obsidian_slab": 4, "mat_soul_lantern_optic": 4, "mat_grave_chain_rivets": 4, "mat_dynamo_magnet": 3}),
        _recipe("acc_sanctified_tomb_kite_shield", "station_altar", {"mat_soulsteel_bone_ingot": 6, "mat_underworld_obsidian_slab": 5, "mat_phylactery_jade_glass": 4, "mat_mag_core": 3}),
        _recipe("acc_requiem_bone_cuff", "station_workbench", {"mat_wraith_shroud_cloth": 4, "mat_ectoplasm_turbine_coil": 4, "mat_phylactery_jade_glass": 4, "mat_gothic_organ_pipe": 3}),
        _recipe("acc_embalmer_vial_holster", "station_workbench", {"mat_necro_capacitor_urn": 4, "mat_phylactery_jade_glass": 4, "mat_wraith_shroud_cloth": 4, "mat_electrolyte_salt": 3}),
        _recipe("acc_malphas_skull_signet", "station_altar", {"mat_underworld_obsidian_slab": 5, "mat_phylactery_jade_glass": 5, "mat_necro_capacitor_urn": 4, "mat_silver_stake_alloy": 3}),
        _recipe("acc_chronocrypt_sundial_clasp", "station_altar", {"mat_soul_lantern_optic": 5, "mat_underworld_obsidian_slab": 4, "mat_ectoplasm_turbine_coil": 4, "mat_sky_barometer_coil": 3}),
        _recipe("acc_hellfire_heel_spurs", "station_furnace", {"mat_soulsteel_bone_ingot": 5, "mat_grave_chain_rivets": 4, "mat_ectoplasm_turbine_coil": 4, "mat_storm_rivet_plate": 3}),
        _recipe("acc_catacomb_round_buckler", "station_furnace", {"mat_underworld_obsidian_slab": 5, "mat_grave_chain_rivets": 5, "mat_phylactery_jade_glass": 4, "mat_gargoyle_basalt_plate": 3}),
        _recipe("acc_phylactery_siphon_vial", "station_altar", {"mat_phylactery_jade_glass": 5, "mat_necro_capacitor_urn": 5, "mat_ectoplasm_turbine_coil": 4, "mat_frost_capacitor": 3}),
        _recipe("acc_soul_furnace_exhaust_wings", "station_altar", {"mat_underworld_obsidian_slab": 7, "mat_ectoplasm_turbine_coil": 6, "mat_grave_chain_rivets": 5, "mat_steam_valve": 4}),
        _recipe("acc_malphas_lich_sovereign_wings", "station_altar", {"mat_soulsteel_bone_ingot": 7, "mat_phylactery_jade_glass": 6, "mat_necro_capacitor_urn": 6, "mat_zephyr_wind_turbine": 4}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
