"""Batch 12 Part B — Kỹ Sư Thánh Đường Quang Khiên & Thánh Kỵ Sĩ:
Photonic Aegis Cathedral Engineer Armors, Luxion Grand Templar Paladin Regalia (Flagship),
Sanctuary Multi-Class Armor Sets, Tier-4 Seraphic/Aegis Wings & Radiant Jetpacks, and Cathedral Equipment
(66 Unique Items · 66 Unique Recipes · 12 Complete 3-Piece Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 unique 4-ingredient crafting recipes using 8 Batch 12 materials + 66 distinct base-reachable non-boss items
  - `armor_sets`: 12 registered 3-piece set bonuses for `data/armor_sets_registry.json`
"""
from __future__ import annotations

import math
from typing import Any, Callable

from lib_expansion_archetypes import sculpt_chestplate, sculpt_greaves
from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BROCADE,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_HARLEQUIN,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4, M5 = 1, 2, 3, 4, 5


# ==============================================================================
# CATHEDRAL-AEGIS CHESTPLATE & GREAVES ENHANCEMENT WRAPPERS
# Fixed shoulder prism-diode offset (`px_out = 15.0 if cstyle == "plate" else 14.4`,
# bezel at `px_out - 0.3`, diode at `px_out + 0.5`) so ALL 12 chestplates emit
# crisp shoulder + front-core EMI across FRT/SIDE/TOP/LOW (strictly M3 gems/diodes!).
# ==============================================================================

def _make_cathedral_chest(params: dict[str, Any]) -> Callable[[ItemSculptBuilder, dict[str, int]], None]:
    p_copy = dict(params)
    cstyle = str(p_copy.get("chest_style", "plate"))

    def _build(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        sculpt_chestplate(sc, p_copy)
        # Fixed lateral shoulder prism-diode offset pushed cleanly outside pauldron shell (FRT/SIDE/TOP/LOW!)
        px_out = 15.0 if cstyle == "plate" else 14.4
        for sx in (-1.0, 1.0):
            sc.add_ring_torus(
                (sx * (px_out - 0.3), 18.6, 0.8), 2.5, 0.72, M2, 22,
                rot_mat=rot_y(sx * 90.0), n_seg=12, n_sides=6,
            )
            sc.add_faceted_gem((sx * (px_out + 0.5), 18.6, 0.8), (1.85, 2.45, 2.25), M3, 21, n_sides=6)
        # Proud front cathedral prism core gem so FRT/TOP/LOW emit crisp selective glow
        if cstyle in ("plate", "cloak"):
            sc.add_faceted_gem((0.0, 15.4, 5.9), (2.9, 3.6, 2.1), M3, 23, n_sides=8)
        elif cstyle == "reactor":
            sc.add_faceted_gem((0.0, 14.5, 6.2), (3.2, 3.2, 2.2), M3, 23, n_sides=8)
        elif cstyle == "boiler":
            sc.add_faceted_gem((0.0, 14.0, 6.1), (3.0, 3.0, 2.0), M3, 23, n_sides=6)

    return _build


def _make_cathedral_greaves(params: dict[str, Any]) -> Callable[[ItemSculptBuilder, dict[str, int]], None]:
    p_copy = dict(params)
    gstyle = str(p_copy.get("greave_style", "default"))

    def _build(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        sculpt_greaves(sc, p_copy)
        # Front knee cathedral prism gems + lateral shin photonic diodes (strictly M3 crystals/diodes!)
        for sx in (-4.4, 4.4):
            sgn = 1.0 if sx > 0 else -1.0
            sc.add_faceted_gem((sx, 14.5, 4.9), (2.0, 2.35, 1.75), M3, 21, n_sides=6)
            if gstyle in ("default", "plate"):
                out_x = sx + sgn * 3.1
                sc.add_beveled_box((out_x, 10.8, 0.4), (1.8, 5.2, 2.6), 0.45, M2, 22)
                sc.add_faceted_gem((out_x + sgn * 0.7, 10.8, 0.6), (1.65, 2.75, 1.75), M3, 23, n_sides=6)
            elif gstyle == "stride":
                out_x = sx + sgn * 2.8
                sc.add_faceted_gem((out_x, 12.2, 1.4), (1.65, 2.25, 1.65), M3, 23, n_sides=6)

    return _build


# ==============================================================================
# 12 BESPOKE RADIANT CATHEDRAL & TEMPLAR HELM SCULPTORS
# (ZERO GLOWING SILK / BANNERS / FEATHERS / PARCHMENT / WOOD IN M3 · 12 ICONIC SILHOUETTES)
# ==============================================================================

def _sculpt_cathedral_dome_engineer_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Dome-Engineer Helm: riveted ivory dome, gilded cross-rib arch, twin temple pressure gauges & cyan visor."""
    sc.sculpt_ellipsoid((0.0, 12.4, -0.2), (8.6, 8.2, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Bolted lower ivory-steel chin respirator collar with vertical vents
    sc.add_beveled_box((0.0, 6.0, 3.8), (10.6, 4.8, 6.8), 0.85, M4, 2, top_scale=0.86)
    for gx in (-2.6, 0.0, 2.6):
        sc.sculpt_capsule((gx, 4.4, 7.4), (gx, 8.0, 7.4), 0.72, 0.72, M2, 3)
    # Orthogonal gilded cathedral dome cross-ribs arching cleanly over the cupola to apex finial!
    arch_fb = [(0.0, 15.8, -7.8), (0.0, 21.4, -3.6), (0.0, 23.0, 0.0), (0.0, 21.4, 3.6), (0.0, 16.4, 7.4)]
    sc.add_spline_tube(arch_fb, [1.4, 1.6, 1.8, 1.6, 1.4], [1.2, 1.35, 1.5, 1.35, 1.2], M2, 4, n_rings=18, n_sides=8)
    arch_lr = [(-8.4, 14.8, 0.0), (-5.8, 20.8, 0.0), (0.0, 23.0, 0.0), (5.8, 20.8, 0.0), (8.4, 14.8, 0.0)]
    sc.add_spline_tube(arch_lr, [1.35, 1.55, 1.75, 1.55, 1.35], [1.15, 1.3, 1.45, 1.3, 1.15], M2, 5, n_rings=18, n_sides=8)
    # Apex cupola photonic prism spire (M3!)
    sc.add_ring_torus((0.0, 23.2, 0.0), 2.7, 0.75, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 23.0, 0.0), (0.0, 1.0, 0.0), 4.8, 2.0, M3, 7, n_sides=6)
    # Twin golden side pressure-gauge drums with glowing cyan optical crystals (crisp on SIDE!)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 7.8, 12.2, 0.0), (sx * 10.6, 12.2, 0.0), 2.9, 2.7, M2, 8, flat_caps=True)
        sc.add_ring_torus((sx * 10.4, 12.2, 0.0), 3.0, 0.72, M4, 9, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 11.2, 12.2, 0.0), (1.85, 2.4, 2.4), M3, 10, n_sides=8)
    # Wide armored photonic brow visor bezel + luminous cyan targeting slit & forehead gem (M3!)
    sc.add_beveled_box((0.0, 13.4, 6.8), (12.2, 4.4, 3.2), 0.7, M2, 11)
    sc.sculpt_capsule((-5.0, 13.4, 8.4), (5.0, 13.4, 8.4), 1.6, 1.6, M3, 12)
    sc.add_faceted_gem((0.0, 18.2, 6.0), (2.2, 2.8, 1.9), M3, 13, n_sides=6)


def _sculpt_seraph_halo_engineer_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Photonic Visor-Halo Engineer Helm: brushed silver dome, swept metallic gold cheek-wings & radiant halo coil vents."""
    sc.sculpt_ellipsoid((0.0, 12.2, -0.2), (8.2, 8.0, 8.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 6.0, 3.2), (10.2, 4.6, 6.8), 0.85, M4, 2, top_scale=0.84)
    # Twin sculpted NON-EMISSIVE solar-gold metal cheek-wings sweeping sharply upward-back (M2 metal — ZERO M3 wings!)
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 7.4, 13.4, 1.4), (sx * 12.2, 18.2, -1.6), (sx * 11.8, 25.4, -3.6)]
        sc.add_spline_tube(w_hi, [2.2, 2.1, 0.9], [1.35, 1.25, 0.6], M2, 3, n_rings=16, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
        w_lo = [(sx * 7.2, 10.6, 1.6), (sx * 11.4, 13.4, -1.2), (sx * 12.8, 18.0, -3.2)]
        sc.add_spline_tube(w_lo, [1.8, 1.65, 0.8], [1.15, 1.05, 0.55], M2, 4, n_rings=14, n_sides=6)
        # Twin dorsal tilted halo-coil condenser vents with glowing gold-core nozzles (M3!)
        sc.sculpt_capsule((sx * 3.8, 18.2, -2.2), (sx * 5.0, 24.4, -3.8), 2.0, 1.8, M4, 5, flat_caps=True)
        sc.add_ring_torus((sx * 4.8, 23.6, -3.6), 2.2, 0.65, M2, 6, rot_mat=rot_x(74.0), n_seg=12, n_sides=6)
        sc.add_faceted_gem((sx * 5.2, 25.0, -4.0), (1.8, 1.9, 1.8), M3, 7, n_sides=6)
        # Side temple halo relay diodes (crisp SIDE EMI!)
        sc.add_faceted_gem((sx * 9.2, 12.8, 1.6), (1.9, 2.35, 2.0), M3, 8, n_sides=6)
    # Wraparound recessed gold-bezel photonic ocular visor + brow diamond halo lens (M3!)
    sc.add_beveled_box((0.0, 13.2, 6.6), (11.8, 4.6, 3.2), 0.75, M4, 9)
    sc.sculpt_capsule((-4.8, 13.2, 8.2), (4.8, 13.2, 8.2), 1.75, 1.75, M3, 10)
    sc.add_faceted_gem((0.0, 18.6, 5.4), (2.5, 3.0, 2.0), M3, 11, n_sides=8)


def _sculpt_judgment_prism_engineer_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stained-Glass Prism-Array Engineer Helm: octagonal gold crown, triple sapphire ocular lenses & dorsal prism fin."""
    sc.sculpt_ellipsoid((0.0, 12.0, -0.4), (8.2, 7.8, 8.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 5.8, 3.2), (10.8, 4.6, 7.2), 0.85, M4, 2, top_scale=0.86)
    # Crenellated octagonal gold cathedral turret-crown ring around upper brow
    sc.add_ring_torus((0.0, 17.6, 0.0), 8.2, 1.55, M2, 3, rot_mat=rot_x(86.0), n_seg=8, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0 + math.pi / 6.0
        sc.add_beveled_box((math.cos(ta) * 7.8, 20.2, math.sin(ta) * 7.8), (2.4, 3.2, 2.2), 0.4, M2, 4)
    # Dorsal swept ivory-gold prism cooling fin rising from back crown (non-emissive M4/M2!)
    sc.add_beveled_box((0.0, 21.4, -3.6), (3.0, 8.6, 7.8), 0.65, M4, 5, top_scale=0.70)
    # Iconic TRIPLE-OCULAR sapphire prism targeting array on face (center hex + twin angled side optics in M3!)
    sc.add_ring_torus((0.0, 13.8, 7.8), 3.1, 0.9, M2, 6, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 13.8, 8.6), (2.55, 2.55, 2.1), M3, 7, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 4.8, 12.2, 6.6), 2.15, 0.72, M2, 8, rot_mat=rot_y(sx * 28.0), n_seg=12, n_sides=6)
        sc.add_faceted_gem((sx * 5.2, 12.2, 7.2), (1.75, 1.75, 1.75), M3, 9, n_sides=6)
        # Side sapphire sensor prisms (crisp SIDE EMI!)
        sc.add_faceted_gem((sx * 9.0, 13.6, 0.4), (1.9, 2.6, 2.1), M3, 10, n_sides=6)
    sc.add_crystal_prism((0.0, 21.0, 2.4), (0.0, 0.95, 0.30), 6.2, 2.15, M3, 11, n_sides=6)


def _sculpt_luxion_winged_crusader_greathelm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """FLAGSHIP Paladin Winged Crusader Greathelm: flat-top barrel ivory helm, bold gold angel wings & Maltese cross visor."""
    # Classic cylindrical-chamfered Crusader flat-top greathelm (M1 ivory + M4 dark gorget!)
    sc.sculpt_capsule((0.0, 6.2, 0.0), (0.0, 19.6, 0.0), 8.2, 8.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 6.8, 0.0), 7.6, 8.0, M4, 2, flat_caps=True)
    # Heavy gilded brow crown-band & vertical central nasal plate (M2 gold!)
    sc.add_ring_torus((0.0, 19.0, 0.0), 8.6, 1.45, M2, 3, rot_mat=rot_x(88.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 7.2, 0.0), 8.4, 1.25, M2, 4, rot_mat=rot_x(88.0), n_seg=18, n_sides=6)
    # Iconic sweeping NON-EMISSIVE forged-gold Crusader temple angel-wings (3 tiered sculpted metal feathers each side!)
    for sx in (-1.0, 1.0):
        w_top = [(sx * 7.8, 16.4, -0.4), (sx * 12.6, 21.8, -1.6), (sx * 13.8, 27.6, -2.6)]
        sc.add_spline_tube(w_top, [2.35, 2.2, 0.95], [1.45, 1.35, 0.65], M2, 5, n_rings=16, n_sides=8, relief=RELIEF_FEATHER_BARBS)
        w_mid = [(sx * 7.8, 13.8, -0.6), (sx * 12.4, 17.6, -1.8), (sx * 13.6, 22.0, -2.8)]
        sc.add_spline_tube(w_mid, [2.05, 1.85, 0.85], [1.3, 1.15, 0.6], M2, 6, n_rings=14, n_sides=8, relief=RELIEF_FEATHER_BARBS)
        w_bot = [(sx * 7.8, 11.4, -0.6), (sx * 11.4, 13.2, -1.6), (sx * 12.0, 16.2, -2.4)]
        sc.add_spline_tube(w_bot, [1.75, 1.5, 0.75], [1.15, 1.0, 0.55], M2, 7, n_rings=12, n_sides=6)
        # Side temple radiant solar-gold relay crystals (crisp EMI on SIDE!)
        sc.add_faceted_gem((sx * 9.0, 13.8, 2.2), (1.9, 2.4, 2.1), M3, 8, n_sides=6)
    # Blazing Maltese-Cross Photonic Visor + radiant crown cross jewel (strictly M3!)
    sc.sculpt_capsule((-5.4, 14.0, 8.2), (5.4, 14.0, 8.2), 1.65, 1.65, M3, 9)
    sc.sculpt_capsule((0.0, 8.4, 8.4), (0.0, 18.0, 8.4), 1.5, 1.5, M3, 10)
    sc.add_faceted_gem((0.0, 14.0, 9.0), (2.4, 2.4, 1.85), M3, 11, n_sides=8)
    sc.add_faceted_gem((0.0, 21.8, 4.4), (2.6, 3.0, 2.1), M3, 12, n_sides=8)


def _sculpt_inquisitor_plumed_sallet_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Inquisitor Plumed Sallet Helm: fluted crimson sallet, sweeping rear neck-tail, sculpted crest plume & ruby T-visor."""
    sc.sculpt_ellipsoid((0.0, 13.0, -0.4), (8.4, 8.0, 8.8), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Sweeping articulated Gothic lobster-tail rear brim + heavy gilded chin bevor
    tail = [(0.0, 10.6, -4.4), (0.0, 7.6, -8.8), (0.0, 5.2, -11.4)]
    sc.add_spline_tube(tail, [6.2, 5.0, 2.4], [2.4, 2.0, 1.1], M1, 2, n_rings=14, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 6.4, 3.8), (11.2, 5.0, 7.2), 0.95, M4, 3, top_scale=0.86)
    sc.add_ring_torus((0.0, 10.0, 1.2), 8.6, 1.2, M2, 4, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    # Sweeping NON-EMISSIVE crimson-and-gold sculpted crest plume arching front-to-back over crown (ZERO M3 plume!)
    sc.add_beveled_box((0.0, 20.6, 1.4), (2.6, 4.2, 7.6), 0.55, M2, 5)
    plume = [(0.0, 22.8, 4.8), (0.0, 26.8, 0.2), (0.0, 25.0, -5.8), (0.0, 18.8, -10.2)]
    sc.add_spline_tube(plume, [2.2, 3.0, 2.6, 1.2], [2.0, 2.6, 2.2, 1.0], M1, 6, n_rings=18, n_sides=8, relief=RELIEF_FEATHER_BARBS)
    # Blazing ruby T-slit visor, forehead ruby shield-gem & lateral temple ruby vents (ONLY M3!)
    sc.sculpt_capsule((-5.2, 13.2, 8.2), (5.2, 13.2, 8.2), 1.6, 1.6, M3, 7)
    sc.sculpt_capsule((0.0, 8.6, 8.4), (0.0, 13.8, 8.4), 1.4, 1.4, M3, 8)
    sc.add_faceted_gem((0.0, 18.8, 6.4), (2.5, 3.0, 2.0), M3, 9, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_faceted_gem((sx * 9.0, 13.2, 0.8), (1.85, 2.4, 2.0), M3, 10, n_sides=6)


def _sculpt_photonic_visor_arbalest_hood(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Photonic Visor Arbalest Hood: non-emissive starlight cowl, gilded Gothic arch trim & asymmetric sniper prism monocle."""
    # Draped NON-EMISSIVE starlight-blue cloth hood & pointed back cowl tail (STRICTLY M1/M4 — ZERO M3 cloth!)
    sc.sculpt_ellipsoid((0.0, 12.2, -0.6), (8.4, 8.0, 8.8), M1, 1, relief=RELIEF_BROCADE)
    tail = [(0.0, 17.0, -2.0), (0.0, 22.0, -6.2), (0.0, 24.4, -10.4)]
    sc.add_spline_tube(tail, [5.6, 3.6, 1.25], [5.0, 3.2, 1.1], M1, 2, n_rings=16, n_sides=8, relief=RELIEF_BROCADE)
    # Warm-leather lower face cowl + pointed gilded Gothic hood arch framing face
    sc.add_beveled_box((0.0, 6.4, 3.8), (10.0, 4.6, 6.4), 0.85, M4, 3, top_scale=0.84)
    goth_arch = [(-7.2, 9.6, 5.2), (-6.6, 16.4, 5.8), (0.0, 21.8, 6.2), (6.6, 16.4, 5.8), (7.2, 9.6, 5.2)]
    sc.add_spline_tube(goth_arch, [1.45, 1.6, 1.85, 1.6, 1.45], [1.25, 1.4, 1.6, 1.4, 1.25], M2, 4, n_rings=20, n_sides=6)
    # Asymmetric right-eye protruding gold telescopic arbalest rangefinder barrel + glowing cyan sniper optics (M3!)
    sc.sculpt_capsule((3.4, 13.2, 5.2), (3.4, 13.2, 9.8), 2.55, 2.75, M2, 5, flat_caps=True)
    sc.add_ring_torus((3.4, 13.2, 9.6), 2.85, 0.72, M4, 6, n_seg=14, n_sides=6)
    sc.add_faceted_gem((3.4, 13.2, 10.4), (2.25, 2.25, 1.85), M3, 7, n_sides=8)
    # Left glowing cyan visor slit, Gothic apex targeting prism & bilateral temple diodes (ONLY M3!)
    sc.sculpt_capsule((-5.0, 13.2, 7.6), (-1.2, 13.2, 8.2), 1.55, 1.55, M3, 8)
    sc.add_faceted_gem((0.0, 20.0, 6.8), (2.2, 2.7, 1.9), M3, 9, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_faceted_gem((sx * 8.8, 13.2, 0.6), (1.85, 2.3, 1.95), M3, 10, n_sides=6)


def _sculpt_stainedglass_cathedral_mitre(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stained-Glass Cathedral Mitre: tall peaked ivory-gold bishop mitre inset with faceted violet lancet window gems."""
    # Base velvet-lined ivory skullcap + non-emissive royal-velvet side lappet drapes (ZERO M3 cloth!)
    sc.sculpt_ellipsoid((0.0, 11.4, -0.4), (8.0, 7.4, 8.2), M4, 1, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 15.6, 0.2), 8.2, 1.5, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Tall iconic twin-peaked ecclesiastical cathedral mitre front & back shields (M1 ivory!)
    sc.add_beveled_box((0.0, 21.2, 2.8), (11.6, 11.6, 3.6), 0.9, M1, 3, top_scale=0.34, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 20.6, -2.6), (11.0, 10.4, 3.2), 0.85, M1, 4, top_scale=0.36, relief=RELIEF_FLUTED_ARMOR)
    # Gilded Gothic lancet arch framing the front mitre crest
    mitre_arch = [(-5.4, 15.8, 4.6), (-4.0, 22.0, 4.4), (0.0, 27.6, 4.0), (4.0, 22.0, 4.4), (5.4, 15.8, 4.6)]
    sc.add_spline_tube(mitre_arch, [1.25, 1.35, 1.55, 1.35, 1.25], [1.1, 1.2, 1.35, 1.2, 1.1], M2, 5, n_rings=18, n_sides=6)
    # Non-emissive royal-velvet embroidered temple lappets hanging beside cheeks (M4 cloth!)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 7.8, 8.6, 0.4), (2.4, 8.8, 4.0), 0.45, M4, 6, relief=RELIEF_BROCADE)
        # Side temple stained-glass sapphire-violet window jewels (crisp EMI on SIDE!)
        sc.add_faceted_gem((sx * 9.0, 14.8, 0.4), (1.9, 2.6, 2.1), M3, 7, n_sides=6)
        # Luminous archon eyes under brow
        sc.sculpt_ellipsoid((sx * 2.9, 11.8, 7.6), (2.05, 1.4, 1.5), M3, 8)
    # Three tall faceted glowing violet stained-glass lancet prism crystals mounted proudly on front mitre!
    sc.add_crystal_prism((0.0, 17.8, 5.2), (0.0, 0.96, 0.24), 8.2, 2.4, M3, 9, n_sides=6)
    for sx in (-3.2, 3.2):
        sc.add_faceted_gem((sx, 19.6, 5.0), (1.65, 2.35, 1.75), M3, 10, n_sides=6)


def _sculpt_seraph_halo_diadem_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraphic Halo Diadem Helm: silver battle-circlet, gilded sun-ray halo arch, steel wing-blades & teal spire prism."""
    sc.sculpt_ellipsoid((0.0, 11.8, 0.0), (8.0, 7.6, 8.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 7.8, 0.0), 7.2, 7.6, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 16.4, 0.2), 8.2, 1.4, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Semicircular forged NON-EMISSIVE gold sun-ray diadem arch rising behind crown with 5 rays (M2 metal!)
    halo_arc = [(-9.4, 16.0, -2.0), (-7.2, 23.0, -2.0), (0.0, 26.8, -2.0), (7.2, 23.0, -2.0), (9.4, 16.0, -2.0)]
    sc.add_spline_tube(halo_arc, [1.55, 1.75, 1.95, 1.75, 1.55], [1.25, 1.4, 1.55, 1.4, 1.25], M2, 4, n_rings=20, n_sides=8)
    for ri, ang_deg in enumerate((-62.0, -32.0, 0.0, 32.0, 62.0)):
        ar = math.radians(ang_deg)
        dx, dy = math.sin(ar), math.cos(ar)
        sc.add_crystal_prism((dx * 7.4, 18.8 + dy * 6.8, -2.0), (dx * 0.85, dy * 0.85, 0.0), 4.6 if ri == 2 else 3.8, 1.35, M2, 5 + ri, n_sides=4)
    # Twin sleek non-emissive silver temple wing-blades + glowing teal temple beacons
    for sx in (-1.0, 1.0):
        blade = [(sx * 7.2, 12.0, 2.2), (sx * 11.4, 15.8, -0.8), (sx * 12.4, 21.0, -2.2)]
        sc.add_spline_tube(blade, [1.85, 1.65, 0.75], [1.2, 1.05, 0.5], M1, 10, n_rings=12, n_sides=6)
        sc.add_faceted_gem((sx * 9.0, 12.6, 1.6), (1.9, 2.45, 2.0), M3, 11, n_sides=6)
    # Tall diamond-faceted halo-teal summoning crystal spire at brow + luminous teal visor bar (ONLY M3!)
    sc.add_crystal_prism((0.0, 17.2, 5.4), (0.0, 0.94, 0.34), 8.6, 2.5, M3, 12, n_sides=6)
    sc.sculpt_capsule((-4.8, 12.0, 7.6), (4.8, 12.0, 7.6), 1.55, 1.55, M3, 13)


def _sculpt_veiled_templar_rogue_cowl(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Veiled Templar Assassin Cowl: stealth indigo hood, obsidian jaw mask, silver cheek-blade fins & sapphire eye-slits."""
    sc.sculpt_ellipsoid((0.0, 12.2, -0.6), (7.8, 7.6, 8.4), M1, 1, relief=RELIEF_BROCADE)
    # Angular obsidian half-mask covering lower jaw + crisp vertical silver nasal blade
    sc.add_beveled_box((0.0, 6.8, 3.6), (10.4, 5.2, 6.8), 0.85, M4, 2, top_scale=0.82)
    sc.add_beveled_box((0.0, 14.6, 7.4), (2.2, 7.2, 2.0), 0.45, M2, 3)
    # Pointed swept non-emissive indigo stealth hood crest (M1 cloth!)
    cowl_tip = [(0.0, 17.8, -1.6), (0.0, 23.0, -5.0), (0.0, 25.4, -8.8)]
    sc.add_spline_tube(cowl_tip, [4.6, 2.8, 1.05], [4.2, 2.5, 0.95], M1, 4, n_rings=14, n_sides=8, relief=RELIEF_BROCADE)
    # Twin sharp curved silver inquisitor cheek-blades sweeping backward behind temples (M2 silver!)
    for sx in (-1.0, 1.0):
        fin = [(sx * 6.8, 11.4, 1.2), (sx * 11.4, 17.4, -1.6), (sx * 10.0, 25.8, -3.4), (sx * 5.8, 27.6, -2.0)]
        sc.add_spline_tube(fin, [1.8, 2.1, 1.6, 0.75], [1.2, 1.35, 1.0, 0.5], M2, 5, n_rings=16, n_sides=6)
        sc.add_faceted_gem((sx * 10.6, 17.6, -1.0), (1.85, 2.35, 1.95), M3, 6, n_sides=6)
        # Angled glowing sapphire assassin eye-slits (M3!)
        sc.sculpt_capsule((sx * 1.4, 12.6, 7.9), (sx * 5.4, 13.8, 7.1), 1.45, 1.25, M3, 7)
    sc.add_faceted_gem((0.0, 18.8, 6.6), (2.5, 3.1, 2.0), M3, 8, n_sides=6)


def _sculpt_cathedral_choir_hood_circlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Choir Circlet-Hood: non-emissive royal-velvet hood, pleated ivory collar, rose-gold laurel & rose-quartz gem."""
    # Draped NON-EMISSIVE royal-velvet choir hood & pleated ivory mantle flange (STRICTLY M1/M4 — ZERO M3 cloth!)
    sc.sculpt_ellipsoid((0.0, 12.0, -0.6), (8.4, 8.0, 8.6), M1, 1, relief=RELIEF_HARLEQUIN)
    flange = [(-11.4, 14.2, -0.4), (-9.6, 21.8, -0.2), (0.0, 25.4, 0.2), (9.6, 21.8, -0.2), (11.4, 14.2, -0.4)]
    sc.add_spline_tube(flange, [2.2, 3.0, 3.4, 3.0, 2.2], [1.6, 2.0, 2.2, 2.0, 1.6], M4, 2, n_rings=22, n_sides=8, relief=RELIEF_BROCADE)
    # Rose-gold cathedral choir circlet & 3 miniature graduated brass choir tuning pipes on left temple (M2 metal!)
    sc.add_ring_torus((0.0, 16.8, 0.8), 8.2, 1.2, M2, 3, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    for pi, (py, ph) in enumerate([(18.8, 4.6), (20.4, 6.4), (19.0, 4.2)]):
        sc.sculpt_capsule((-6.2 + pi * 1.4, 16.4, 1.6), (-6.2 + pi * 1.4, py + ph * 0.5, 1.6), 0.9, 0.9, M2, 4 + pi, flat_caps=True)
    # Right sculpted ivory choir half-visor mask (non-emissive M4!)
    sc.sculpt_ellipsoid((2.8, 12.4, 6.0), (5.0, 5.4, 3.1), M4, 7)
    # Blazing choir-rose faceted brow crystal, luminous opera eyes & flanking temple quartz pins (ONLY M3!)
    sc.add_faceted_gem((0.0, 20.6, 5.2), (2.9, 3.4, 2.2), M3, 8, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 3.0, 12.6, 8.2), (1.95, 1.4, 1.5), M3, 9)
        sc.add_faceted_gem((sx * 9.8, 14.8, 1.0), (1.85, 2.25, 1.95), M3, 10, n_sides=6)


def _sculpt_sanctum_apothecary_visor_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sanctified Apothecary Visor Cowl: fluted olive dome, wide leather brim, cross-grille mask & twin temple lime vials."""
    sc.sculpt_ellipsoid((0.0, 12.4, -0.6), (8.2, 7.8, 8.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Wide turned-down NON-EMISSIVE warm-leather apothecary hat brim (M4 leather!)
    sc.add_ring_torus((0.0, 17.6, -0.4), 9.6, 1.75, M4, 2, rot_mat=rot_x(84.0), n_seg=20, n_sides=8)
    # Brass-riveted cathedral cross filtration snout protruding forward (M2 brass!)
    sc.sculpt_capsule((0.0, 8.4, 5.2), (0.0, 7.2, 10.6), 3.4, 2.9, M2, 3, flat_caps=True)
    sc.add_ring_torus((0.0, 7.2, 10.6), 3.0, 0.78, M4, 4, n_seg=14, n_sides=6)
    sc.sculpt_capsule((-2.4, 7.2, 11.4), (2.4, 7.2, 11.4), 0.6, 0.6, M2, 5)
    sc.sculpt_capsule((0.0, 4.8, 11.4), (0.0, 9.6, 11.4), 0.6, 0.6, M2, 6)
    # Twin temple cylindrical glowing blessed-lime filtration flasks + circular brass spectacle lenses (M3!)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 9.0, 8.8, -0.2), (sx * 9.0, 15.2, -0.2), 2.45, 2.45, M3, 7, flat_caps=True)
        for ry in (9.2, 14.8):
            sc.add_ring_torus((sx * 9.0, ry, -0.2), 2.75, 0.72, M2, 8, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx * 3.6, 13.6, 6.8), 2.65, 0.88, M2, 9, n_seg=16, n_sides=6)
        sc.add_faceted_gem((sx * 3.6, 13.6, 7.6), (2.25, 2.25, 1.8), M3, 10, n_sides=8)
    sc.add_faceted_gem((0.0, 21.0, 1.6), (2.35, 2.65, 2.1), M3, 11, n_sides=6)


def _sculpt_meridian_arch_chrono_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Meridian-Arch Chrono Helm: navy sentinel dome, ivory cheekplates, bolted solar-gold arch & amber sundial."""
    sc.sculpt_ellipsoid((0.0, 11.8, 0.0), (8.2, 7.6, 8.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Carved NON-EMISSIVE ivory-marble cathedral cheek-pillars framing jaw (M4!)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 5.6, 7.4, 4.4), (3.4, 6.6, 4.2), 0.65, M4, 2)
    # Bolted semicircular solar-gold meridian sun-arch anchored solidly to temple pistons (NOT a floating gimbal orb!)
    arch = [(-9.6, 13.2, -1.4), (-8.8, 20.8, -1.4), (0.0, 26.2, -1.4), (8.8, 20.8, -1.4), (9.6, 13.2, -1.4)]
    sc.add_spline_tube(arch, [1.85, 2.05, 2.25, 2.05, 1.85], [1.45, 1.65, 1.8, 1.65, 1.45], M2, 3, n_rings=22, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 7.8, 13.0, -0.4), (sx * 10.6, 13.0, -1.4), 2.1, 1.85, M2, 4, flat_caps=True)
        sc.add_faceted_gem((sx * 10.8, 13.0, -1.4), (1.85, 2.25, 2.0), M3, 5, n_sides=6)
    # Crown meridian prism spire + glowing amber brow sundial gem & luminous visor bar (ONLY M3!)
    sc.add_crystal_prism((0.0, 26.0, -1.4), (0.0, 1.0, 0.0), 4.6, 1.95, M3, 6, n_sides=6)
    sc.add_ring_torus((0.0, 17.6, 5.4), 3.6, 0.95, M2, 7, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 17.6, 6.2), (2.75, 2.75, 1.95), M3, 8, n_sides=6)
    sc.sculpt_capsule((-4.8, 12.0, 7.8), (4.8, 12.0, 7.8), 1.5, 1.5, M3, 9)


# ==============================================================================
# 30 BESPOKE 3D CATHEDRAL-AEGIS & SANCTUARY ACCESSORY & WING SCULPTORS
# (ZERO FORBIDDEN SHAPES · ZERO GLOWING SILK/BANNERS/FEATHERS/PARCHMENT/WOOD · MAX 1 RING!)
# ==============================================================================

def _sculpt_solar_prism_goggles(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Solar-Prism Engineer Goggles: riveted ivory-gold strap, octagonal solar ocular & extended sapphire prism barrel."""
    strap = [(-11.2, 13.4, -2.4), (-6.8, 19.4, 0.8), (0.0, 20.4, 2.0), (6.8, 19.4, 0.8), (11.2, 13.4, -2.4)]
    sc.add_spline_tube(strap, [1.95, 2.35, 2.45, 2.35, 1.95], [1.55, 1.85, 1.95, 1.85, 1.55], M4, 1, n_rings=18, n_sides=8)
    sc.add_beveled_box((0.0, 17.8, 2.4), (10.0, 2.8, 3.2), 0.6, M2, 2)
    sc.add_beveled_box((0.0, 7.2, 1.4), (8.8, 2.6, 3.2), 0.6, M4, 3)
    # Left large octagonal solar-prism lens housing (M3!)
    sc.add_ring_torus((-4.8, 12.8, 2.8), 4.7, 1.45, M1, 4, n_seg=8, n_sides=6)
    sc.add_ring_torus((-4.8, 12.8, 4.4), 4.4, 0.95, M2, 5, n_seg=8, n_sides=6)
    sc.add_faceted_gem((-4.8, 12.8, 5.5), (3.8, 3.8, 2.5), M3, 6, n_sides=8)
    # Right extended telescopic photonic turret ocular + bilateral calibration prism diodes (crisp EMI on SIDE!)
    sc.sculpt_capsule((4.8, 12.8, 1.6), (4.8, 12.8, 6.2), 4.3, 4.5, M1, 7, flat_caps=True)
    sc.add_ring_torus((4.8, 12.8, 6.0), 4.7, 1.05, M2, 8, n_seg=18, n_sides=6)
    sc.add_faceted_gem((4.8, 12.8, 7.0), (3.5, 3.5, 2.4), M3, 9, n_sides=8)
    for sx in (-9.6, 9.6):
        sc.add_faceted_gem((sx, 13.0, 2.8), (1.95, 2.4, 2.0), M3, 10, n_sides=6)


def _sculpt_aegis_projector_belt(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aegis Projector Belt: ivory-gold armored utility belt with circular Maltese-cross shield dial & twin hip capacitors."""
    sc.add_beveled_box((0.0, 12.6, -1.2), (22.8, 7.6, 4.2), 0.9, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-11.0, 16.0, 0.8), (11.0, 16.0, 0.8), 1.05, 1.05, M2, 2)
    sc.sculpt_capsule((-11.0, 9.2, 0.8), (11.0, 9.2, 0.8), 1.05, 1.05, M2, 3)
    # Central oversized golden circular aegis-emitter buckle with glowing cyan shield dial & gold cross-reticle!
    sc.add_ring_torus((0.0, 13.2, 2.4), 5.8, 1.6, M2, 4, n_seg=18, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 13.2, 3.2), (4.6, 4.6, 2.2), M3, 5)
    sc.sculpt_capsule((-3.4, 13.2, 5.2), (3.4, 13.2, 5.2), 0.72, 0.72, M2, 6)
    sc.sculpt_capsule((0.0, 9.8, 5.2), (0.0, 16.6, 5.2), 0.72, 0.72, M2, 7)
    # Twin hip photonic shield-capacitor drums clamped in gold brackets with exposed glowing tops/sides!
    for sx in (-8.8, 8.8):
        sc.sculpt_capsule((sx, 8.8, 1.4), (sx, 16.4, 1.4), 2.75, 2.75, M4, 8, flat_caps=True)
        sc.add_ring_torus((sx, 12.6, 1.4), 3.05, 0.82, M2, 9, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 17.2, 1.4), (2.15, 2.0, 2.15), M3, 10, n_sides=6)
        sc.add_faceted_gem((sx + (2.5 if sx > 0 else -2.5), 12.6, 1.8), (1.65, 2.3, 1.85), M3, 11, n_sides=6)


def _sculpt_halo_coil_bandolier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Halo-Coil Bandolier: diagonal warm-leather & gold sash carrying 3 angled cylindrical halo-coil battery drums."""
    strap = [(-10.4, 22.8, -0.4), (-4.2, 16.8, 0.6), (2.8, 10.6, 0.8), (9.8, 4.6, -0.2)]
    sc.add_spline_tube(strap, [2.7, 3.3, 3.3, 2.7], [1.65, 2.05, 2.05, 1.65], M4, 1, n_rings=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-10.2, 23.0, -0.2), 2.9, 0.95, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((9.6, 4.8, 0.2), (5.0, 4.6, 3.4), 0.75, M2, 3, rot_mat=rot_z(-42.0))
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


def _sculpt_photonic_halo_jetpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Photonic Halo-Turbine Jetpack: twin ivory-gold vertical turbine barrels, dorsal halo condenser & cyan jets."""
    # Central dorsal cathedral reactor housing + glowing cyan pressure dial (ONLY gauge, intake & exhaust cones in M3!)
    sc.add_beveled_box((0.0, 14.8, 0.0), (8.4, 12.0, 5.8), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 15.2, 3.0), 3.4, 0.9, M2, 2, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 15.2, 3.8), (2.75, 3.15, 2.15), M3, 3, n_sides=8)
    # Signature arched non-emissive gilded dorsal halo-stabilizer ring crowning the jetpack!
    sc.add_ring_torus((0.0, 22.8, -0.6), 5.4, 1.05, M2, 9, rot_mat=rot_x(18.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.8, 8.8, -0.4), (sx * 6.8, 22.8, -0.4), 3.35, 3.1, M1, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (11.4, 15.6, 19.8):
            sc.add_ring_torus((sx * 6.8, ry, -0.4), 3.65, 0.92, M2, 5, rot_mat=rot_x(88.0), n_seg=14, n_sides=6)
        # Swept gold metallic stabilizer winglets (NON-EMISSIVE M2 metal!)
        fin = [(sx * 9.2, 17.8, -0.4), (sx * 13.8, 22.4, -1.2), (sx * 14.2, 26.8, -1.8)]
        sc.add_spline_tube(fin, [2.1, 1.85, 0.9], [1.3, 1.15, 0.6], M2, 6, n_rings=12, n_sides=6)
        # Glowing top photonic intake cap + blazing downward cyan thruster exhaust cones (M3!)
        sc.sculpt_ellipsoid((sx * 6.8, 23.6, -0.4), (2.25, 1.65, 2.25), M3, 7)
        sc.add_crystal_prism((sx * 6.8, 8.0, -0.4), (0.0, -1.0, 0.0), 7.4, 2.9, M3, 8, n_sides=6)


def _sculpt_stained_glass_seraph_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Stained-Glass Seraph Glider Wings: gilded Gothic arch spars, non-emissive indigo/silver panes & sapphire prisms."""
    # Central dorsal cathedral spine harness + glowing sapphire prism heart (ZERO glowing feathers/silk in M3!)
    sc.add_beveled_box((0.0, 14.2, 0.0), (7.6, 12.8, 5.4), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.6, 0.95, M2, 2, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.9), (3.0, 3.8, 2.3), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Sweeping NON-EMISSIVE gold Gothic upper wing-arch spar + lower strut (M2 gold!)
        spar_hi = [(sx * 2.6, 17.6, 0.0), (sx * 9.0, 25.8, -0.5), (sx * 14.6, 28.0, -1.0)]
        sc.add_spline_tube(spar_hi, [2.4, 2.1, 1.15], [1.65, 1.45, 0.82], M2, 4, n_rings=16, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
        spar_lo = [(sx * 2.6, 9.2, 0.0), (sx * 8.4, 8.6, -0.6), (sx * 13.0, 13.6, -1.0)]
        sc.add_spline_tube(spar_lo, [1.85, 1.65, 0.95], [1.3, 1.15, 0.65], M2, 5, n_rings=14, n_sides=6)
        # Three full NON-EMISSIVE Gothic cathedral leadwork glider plates (M1 navy / M5 silver — ZERO M3 cloth/feathers!)
        for pi, (px, py, pw, ph, ang, mat_p) in enumerate([
            (6.2, 16.4, 4.8, 12.2, 26.0, M1),
            (10.2, 18.8, 4.8, 13.0, 28.0, M5),
            (13.2, 16.2, 3.8, 10.6, 22.0, M1),
        ]):
            sc.add_beveled_box(
                (sx * px, py, -0.7), (pw, ph, 1.65), 0.38, mat_p, 6 + pi,
                rot_mat=rot_z(sx * ang), relief=RELIEF_HARLEQUIN,
            )
        # Socketed glowing sapphire stained-glass lancet prism crystals along the gilded wing spars (ONLY prisms in M3!)
        sc.add_crystal_prism((sx * 7.6, 23.0, 0.4), (sx * 0.36, 0.92, 0.14), 5.0, 1.85, M3, 9, n_sides=6)
        sc.add_faceted_gem((sx * 14.4, 27.6, -0.6), (2.35, 2.35, 2.1), M3, 10, n_sides=6)
        sc.add_faceted_gem((sx * 12.6, 13.4, -0.4), (2.05, 2.05, 1.9), M3, 11, n_sides=6)


def _sculpt_cathedral_pocket_compass(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Pocket-Compass: hinged ivory-gold circular watch casing, open lid, glowing sapphire rose dial & pointer."""
    # Solid hinged circular cathedral pocket-compass (NOT a floating gimbal orb!)
    sc.sculpt_ellipsoid((0.0, 11.4, -0.8), (9.0, 9.0, 3.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 11.4, 0.8), 9.0, 1.7, M2, 2, n_seg=22, n_sides=8)
    # Hinged open upper gold cathedral lid angled backward + crown pocket bail loop
    sc.sculpt_ellipsoid((0.0, 22.2, -3.2), (6.4, 4.4, 2.0), M2, 3, local_rot=rot_x(-38.0))
    sc.add_ring_torus((0.0, 25.8, -1.6), 2.5, 0.9, M2, 4, n_seg=14, n_sides=6)
    # Glowing recessed sapphire compass face + gold pointer needle + 4 cardinal sighting jewels (M3!)
    sc.sculpt_ellipsoid((0.0, 11.4, 2.2), (6.4, 6.4, 1.8), M3, 5)
    sc.sculpt_capsule((-4.2, 8.6, 4.0), (4.2, 14.2, 4.0), 0.85, 0.65, M4, 6)
    sc.sculpt_ellipsoid((0.0, 11.4, 4.2), (1.5, 1.5, 1.1), M2, 7)
    for ang_deg in (0.0, 90.0, 180.0, 270.0):
        ar = math.radians(ang_deg)
        sc.add_faceted_gem((math.cos(ar) * 9.8, 11.4 + math.sin(ar) * 9.8, 1.0), (1.75, 1.75, 1.75), M3, 8, n_sides=6)


def _sculpt_ivory_knight_gauntlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ivory-Gold Knight Gauntlet: articulated ivory plate hand, gilded finger-scales & 3 cyan forearm crystal conduits."""
    sc.sculpt_capsule((-0.8, 3.8, 0.0), (-0.4, 11.4, 0.0), 5.6, 4.8, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-0.7, 5.4, 0.0), 5.9, 1.25, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-0.4, 11.2, 0.0), 5.2, 1.05, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((0.2, 15.2, 0.4), (10.6, 6.4, 5.6), 1.25, M1, 4, rot_mat=rot_z(-4.0), relief=RELIEF_FLUTED_ARMOR)
    thumb = [(-4.4, 13.8, 1.2), (-8.6, 16.6, 2.0), (-9.0, 21.0, 2.2)]
    sc.add_spline_tube(thumb, [2.1, 1.9, 1.2], [1.75, 1.6, 1.0], M2, 5, n_rings=10, n_sides=8)
    for fi, (fx, fh) in enumerate([(-3.2, 24.6), (-0.8, 26.2), (1.8, 25.6), (4.2, 23.4)]):
        finger = [(fx, 17.8, 0.6), (fx + 0.3, (17.8 + fh) * 0.52, 1.8), (fx + 0.4, fh, 0.6)]
        sc.add_spline_tube(finger, [1.55, 1.4, 1.0], [1.4, 1.25, 0.9], M2 if fi % 2 == 0 else M1, 6 + fi, n_rings=10, n_sides=8)
    # Three glowing cyan photonic conduit crystals along outer forearm + knuckle bar & wrist core (M3!)
    for py in (6.4, 9.2, 12.0):
        sc.add_crystal_prism((4.6, py, 2.6), (0.65, 0.25, 0.72), 4.0, 1.55, M3, 10, n_sides=6)
    sc.sculpt_capsule((-3.8, 17.2, 3.4), (4.2, 17.2, 3.4), 1.35, 1.35, M3, 11)
    sc.add_faceted_gem((-0.6, 8.6, 5.0), (2.5, 2.8, 1.9), M3, 12, n_sides=6)


def _sculpt_seraph_greave_spurs(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gilded Greave-Spurs Boot: tall ivory-gold sabaton greave with swept non-emissive gold wing-fins & solar heel jet."""
    sc.add_beveled_box((4.0, 4.0, 0.0), (13.8, 2.8, 7.2), 0.7, M4, 1)
    sc.sculpt_ellipsoid((5.6, 6.8, 0.0), (6.8, 3.4, 4.4), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((1.8, 6.8, 0.0), (2.0, 21.4, 0.0), 3.8, 4.3, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry in (10.6, 15.6, 20.4):
        sc.add_ring_torus((2.0, ry, 0.0), 4.6, 1.05, M2, 4, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Swept NON-EMISSIVE forged-gold seraph heel-wing blades (STRICTLY M2/M1 metal — ZERO glowing feathers!)
    for fi, (y0, x1, y1, mat_w) in enumerate([(16.6, -10.2, 24.4, M2), (12.4, -10.8, 16.8, M1)]):
        wing = [(-1.4, y0, 0.0), (-5.8, (y0 + y1) * 0.5 + 1.0, 0.0), (x1, y1, 0.0)]
        sc.add_spline_tube(wing, [2.0, 1.85, 0.85], [1.15, 1.0, 0.55], mat_w, 5 + fi, n_rings=12, n_sides=8)
    # Glowing solar-gold heel thruster exhaust cone + ankle & shin photonic gems (ONLY M3!)
    sc.sculpt_capsule((-2.2, 8.2, 0.0), (-6.8, 7.4, 0.0), 2.3, 2.6, M2, 7, flat_caps=True)
    sc.add_crystal_prism((-6.8, 7.4, 0.0), (-0.95, -0.32, 0.0), 5.6, 2.2, M3, 8, n_sides=6)
    sc.add_faceted_gem((2.4, 15.6, 4.4), (2.2, 2.6, 1.8), M3, 9, n_sides=8)
    sc.add_faceted_gem((6.0, 13.4, 0.0), (1.9, 2.4, 2.2), M3, 10, n_sides=6)


def _sculpt_maltese_kite_aegis(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled 3/4 Maltese-Cross Kite Shield: ivory kite body embossed with flared gold Maltese cross & sapphire core."""
    rm = rot_y(24.0) @ rot_x(-6.0)
    sc.add_beveled_box((-1.6, 13.4, 0.0), (14.6, 21.8, 4.2), 1.4, M1, 1, rot_mat=rm, top_scale=0.88, relief=RELIEF_FLUTED_ARMOR)
    # Flared Maltese-Cross golden relief arms bolted across the angled shield face (M2 gold!)
    for (ax, ay, aw, ah) in [
        (0.0, 5.2, 4.2, 5.6),
        (0.0, -5.2, 4.2, 5.6),
        (-4.4, 0.0, 5.2, 4.0),
        (4.4, 0.0, 5.2, 4.0),
    ]:
        pc = rm @ (ax, ay, 2.4)
        sc.add_beveled_box(
            (-1.6 + float(pc[0]), 13.4 + float(pc[1]), float(pc[2])),
            (aw, ah, 1.8), 0.45, M2, 2, rot_mat=rm,
        )
    # Proud central faceted sapphire aegis shield-core + upper/lower cross crystal nodes (ONLY M3!)
    sdir = rm @ (0.0, 0.0, 1.0)
    for py, plen, prad in ((18.6, 5.4, 2.0), (13.4, 8.2, 3.0), (8.2, 5.4, 2.0)):
        pt = rm @ (0.0, py - 13.4, 2.6)
        sc.add_crystal_prism(
            (-1.4 + float(pt[0]), 13.4 + float(pt[1]), float(pt[2])),
            (float(sdir[0]), float(sdir[1]), float(sdir[2])),
            plen, prad, M3, 6, n_sides=6, tip_frac=0.58,
        )
    sc.add_ring_torus((-0.2, 13.4, 2.6), 4.2, 1.1, M4, 7, rot_mat=rm, n_seg=8, n_sides=6)


def _sculpt_prism_barrier_tower_shield(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Arch Barrier Bulwark: marble-and-ivory vaulted tower shield with gold pilasters & cyan barrier slit."""
    sc.add_beveled_box((0.0, 13.2, 0.0), (16.2, 21.0, 4.8), 1.6, M1, 1, top_scale=0.84, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 22.8, 0.4), (7.6, 3.4, 3.2), M2, 2)
    sc.add_beveled_box((0.0, 3.4, 0.6), (16.6, 2.8, 4.4), 0.75, M4, 3)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 5.2, 2.8), (sx, 21.2, 2.8), 1.6, 1.6, M2, 4)
        sc.add_faceted_gem((sx * 1.65, 13.2, 1.6), (1.85, 2.6, 1.85), M3, 5, n_sides=6)
    sc.sculpt_capsule((0.0, 6.2, 3.2), (0.0, 20.4, 3.2), 2.15, 2.15, M3, 6)
    sc.add_ring_torus((0.0, 13.2, 3.2), 4.6, 1.15, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.2, 4.4), (3.3, 3.7, 2.3), M3, 8, n_sides=8)


def _sculpt_templar_rivet_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Templar Layered Shoulder Pauldron: 3 cascading ivory-gold lames, fluted gold crest fin & 3 solar-gold diodes."""
    rm = rot_z(-24.0)
    sc.sculpt_ellipsoid((-1.8, 17.0, -0.2), (8.8, 5.2, 7.6), M1, 1, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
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


def _sculpt_aegis_cuff_bracer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Open-C Ivory-Gold Wrist Bracer with crisp visible top cuff gap, gilded trim rails & glowing cyan arc crystals."""
    # Bold open C-shaped forearm cuff wrapping from left upper jaw (-7.4, 18.8) down around bottom to right jaw (+7.4, 18.8)
    # Leaves a crystal-clear ~10-unit open cuff gap at the top!
    cuff = [
        (-7.4, 18.8, 2.0), (-9.6, 12.8, 0.4), (-6.8, 6.6, -1.2),
        (0.0, 4.6, -1.8), (6.8, 6.6, -1.2), (9.6, 12.8, 0.4), (7.4, 18.8, 2.0),
    ]
    sc.add_spline_tube(cuff, [2.4, 3.0, 3.4, 3.6, 3.4, 3.0, 2.4], [3.6, 4.3, 4.8, 5.0, 4.8, 4.3, 3.6], M1, 1, n_rings=26, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Raised golden cathedral edge-piping along both open-C mouth rims (front & back!)
    for dz in (-3.2, 3.2):
        rim = [(p[0], p[1], p[2] + dz) for p in cuff]
        sc.add_spline_tube(rim, [1.1] * 7, [1.1] * 7, M2, 2, n_rings=22, n_sides=6)
    # Ornate gold terminal cuff end-caps framing the open top gap + proud lateral & terminal cyan prisms!
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 7.4, 19.2, 2.0), (2.7, 2.3, 4.0), M2, 3)
        sc.add_faceted_gem((sx * 7.5, 19.4, 5.2), (1.85, 1.85, 1.85), M3, 8, n_sides=6)
        # Glowing cyan cuff emitter prisms pushed cleanly proud on left & right lateral faces (crisp SIDE/FRT/TOP/LOW EMI!)
        sc.add_faceted_gem((sx * 11.4, 12.6, 0.8), (2.5, 3.6, 3.0), M3, 4, n_sides=6)
    # Central lower-front glowing cyan aegis projector gem framed in dark-steel bezel
    sc.add_ring_torus((0.0, 5.6, 2.8), 3.4, 0.9, M4, 5, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 5.6, 4.0), (3.1, 3.1, 2.5), M3, 6, n_sides=8)
    # Outer rear cuff photonic diode for TOP/LOW/BACK parity
    sc.add_faceted_gem((0.0, 5.0, -5.8), (2.6, 2.6, 2.2), M3, 7, n_sides=6)


def _sculpt_halo_capacitor_pack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Triple-Cell Halo Capacitor Rack: ivory-gold dorsal frame housing 3 glowing vertical sapphire-cyan power cylinders."""
    sc.add_beveled_box((0.0, 4.8, 0.0), (17.2, 4.0, 6.8), 0.95, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 21.8, 0.0), (16.4, 3.8, 6.4), 0.9, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 13.4, -2.0), (14.4, 14.6, 3.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    arch = [(-5.4, 23.6, 0.0), (-2.6, 26.6, 0.0), (2.6, 26.6, 0.0), (5.4, 23.6, 0.0)]
    sc.add_spline_tube(arch, [1.35] * 4, [1.35] * 4, M2, 4, n_rings=14, n_sides=8)
    for idx, (rx, rz) in enumerate([(-5.8, 1.0), (0.0, 2.2), (5.8, 1.0)]):
        sc.sculpt_capsule((rx, 6.6, rz), (rx, 20.2, rz), 2.35, 2.35, M3, 5 + idx, flat_caps=True)
        for hy in (9.6, 13.4, 17.2):
            sc.add_ring_torus((rx, hy, rz), 2.65, 0.58, M2, 8, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)


def _sculpt_cathedral_caliper_emblem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Precision Caliper-Clamp: graduated silver-gold vernier beam & twin parallel jaws holding a solar crystal."""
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


def _sculpt_sanctuary_anchor_boots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sanctuary Cleated Masonry Boots: armored cathedral-builder boot with sole anchor spikes & amber heel piston."""
    sc.sculpt_capsule((0.8, 6.8, 0.0), (0.4, 21.6, 0.0), 4.3, 4.6, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((4.8, 6.6, 0.0), (7.6, 3.9, 4.9), M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((4.4, 3.6, 0.0), (14.6, 3.0, 8.6), 0.7, M4, 3)
    for cx in (-1.2, 3.4, 8.2):
        sc.add_crystal_prism((cx, 2.8, 0.0), (0.0, -1.0, 0.0), 2.5, 1.4, M2, 4, n_sides=4)
    sc.add_ring_torus((0.4, 20.4, 0.0), 5.2, 1.35, M2, 5, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((-1.8, 4.5, 4.4), (10.4, 4.5, 4.4), 1.15, 1.15, M3, 6)
    sc.sculpt_capsule((-5.0, 8.8, 0.0), (-5.0, 18.8, 0.0), 2.45, 2.25, M2, 7, flat_caps=True)
    sc.add_faceted_gem((-5.0, 13.8, 2.4), (2.1, 3.0, 2.0), M3, 8, n_sides=6)
    sc.add_faceted_gem((4.2, 15.2, 2.8), (1.9, 2.4, 1.8), M3, 9, n_sides=6)


def _sculpt_crusader_flanged_vambrace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crusader Flanged Knuckle Vambrace: crimson-steel forearm plate, 4 golden lance-spikes & blazing ruby heart."""
    sc.add_beveled_box((0.0, 12.6, 0.0), (14.4, 11.4, 6.2), 1.4, M1, 1, top_scale=0.90, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 3.8, 0.0), (0.0, 8.2, 0.0), 5.8, 5.2, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 6.2, 0.0), 6.0, 1.25, M2, 3, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    for ki, (kx, klen) in enumerate([(-5.4, 7.6), (-1.8, 9.2), (1.8, 9.2), (5.4, 7.6)]):
        sc.add_crystal_prism((kx, 17.6, 0.6), (kx * 0.04, 0.98, 0.12), klen, 2.15, M2, 4 + ki, n_sides=4)
    sc.add_ring_torus((0.0, 12.8, 3.4), 4.6, 1.15, M2, 8, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 4.4), (3.8, 4.2, 2.6), M3, 9, n_sides=8)
    for sx in (-7.4, 7.4):
        sc.add_faceted_gem((sx, 12.8, 0.6), (1.85, 2.4, 2.0), M3, 10, n_sides=6)


def _sculpt_seraph_prism_quiver(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Seraph Prism Arrow Quiver: angled ivory-blue gilded quiver packed with 4 bright cyan crystal-tipped solar arrows."""
    rm = rot_z(-18.0)
    p_bot = rm @ (0.0, -9.2, 0.0)
    p_top = rm @ (0.0, 6.4, 0.0)
    sc.sculpt_capsule(
        (float(p_bot[0]), 12.4 + float(p_bot[1]), 0.0),
        (float(p_top[0]), 12.4 + float(p_top[1]), 0.0),
        4.4, 5.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR,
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
        # Non-emissive ivory fletching vanes (M5 — ZERO glowing feathers!)
        pf = rm @ (ax * 1.15, 5.2 + alen * 0.35, az)
        sc.sculpt_ellipsoid((float(pf[0]), 12.4 + float(pf[1]), float(pf[2])), (1.6, 2.2, 1.1), M5, 8)
        # Glowing cyan photonic arrowheads (M3 crystal!)
        sc.add_crystal_prism(
            (float(p1[0]), 12.4 + float(p1[1]), float(p1[2])),
            (float(d[0]), float(d[1]), float(d[2])),
            4.8, 1.95, M3, 9 + ai, n_sides=4,
        )


def _sculpt_rosette_stained_medallion(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cathedral Rose-Window Star Medallion: 8-ray gilded architectural rosette framing a glowing amethyst-violet prism."""
    sc.sculpt_ellipsoid((0.0, 14.0, -0.8), (7.8, 7.8, 2.9), M4, 1)
    sc.add_ring_torus((0.0, 14.0, 0.4), 7.8, 1.55, M2, 2, n_seg=8, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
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


def _sculpt_sacred_mantle_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sacred Mantle Clasp: non-emissive starlight-silk collar fastened by twin gilded clasp rings, gold chain & teal jewel."""
    # Draped NON-EMISSIVE silk mantle collar & ivory piping (STRICTLY M1/M5 — ZERO M3 silk!)
    cape = [(-10.6, 20.4, -1.0), (-9.6, 11.4, -0.2), (0.0, 4.6, 1.0), (9.6, 11.4, -0.2), (10.6, 20.4, -1.0)]
    sc.add_spline_tube(cape, [2.2, 3.1, 3.5, 3.1, 2.2], [1.6, 2.2, 2.5, 2.2, 1.6], M1, 1, n_rings=22, n_sides=8, relief=RELIEF_BROCADE)
    trim = [(-8.0, 22.0, -0.6), (-5.8, 15.2, 0.6), (0.0, 12.2, 1.4), (5.8, 15.2, 0.6), (8.0, 22.0, -0.6)]
    sc.add_spline_tube(trim, [1.6, 2.0, 2.2, 2.0, 1.6], [1.2, 1.5, 1.65, 1.5, 1.2], M5, 2, n_rings=18, n_sides=8)
    # Heavy forged gold chain catenary linking twin gilded clasp rings
    chain = [(-6.2, 16.4, 2.6), (-2.8, 12.6, 3.2), (0.0, 11.8, 3.4), (2.8, 12.6, 3.2), (6.2, 16.4, 2.6)]
    sc.add_spline_tube(chain, [1.2] * 5, [1.1] * 5, M2, 3, n_rings=16, n_sides=6)
    for sx in (-6.2, 6.2):
        sc.add_ring_torus((sx, 16.8, 2.4), 3.1, 0.95, M2, 4, n_seg=6, n_sides=6)
        sc.add_faceted_gem((sx, 16.8, 3.4), (2.3, 2.5, 2.0), M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 11.8, 4.2), (3.1, 3.9, 2.4), M3, 6, n_sides=8)


def _sculpt_inquisitor_cross_pin(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Inquisitor Four-Blade Cross Pin: 4 swept curved silver dagger-blades swirling around a blazing sapphire jewel."""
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


def _sculpt_luxion_bulwark_crest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Luxion Grand Templar Heater Shield: cambered ivory-gold Paladin shield embossed with a raised solar cross & gold core."""
    sc.add_shield_crest((0.0, 13.6, 0.0), 17.8, 22.8, 3.4, 3.0, M1, M2, M3, part_base=1, shape="kite", relief=RELIEF_FLUTED_ARMOR)
    # Raised solar-gold Templar cathedral cross ribs spanning the shield face
    sc.sculpt_capsule((0.0, 5.2, 3.2), (0.0, 22.4, 3.2), 1.45, 1.45, M2, 8)
    sc.sculpt_capsule((-7.2, 16.0, 3.2), (7.2, 16.0, 3.2), 1.45, 1.45, M2, 9)
    sc.add_ring_torus((0.0, 16.0, 3.6), 4.2, 0.95, M4, 10, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 16.0, 4.6), (3.4, 4.0, 2.5), M3, 11, n_sides=8)
    for sx in (-6.8, 6.8):
        sc.add_faceted_gem((sx, 18.6, 2.4), (1.75, 2.15, 1.85), M3, 12, n_sides=6)


def _sculpt_choir_lyre_brooch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """U-Frame Cathedral Lyre Brooch: sculpted rose-gold twin lyre arms arching from a velvet soundbox & 4 rose-quartz strings."""
    # Solid lower velvet-and-ivory soundbox pedestal (NOT a bell, distinct from open-C wrist cuff!)
    sc.add_beveled_box((0.0, 6.2, 0.0), (12.8, 5.4, 4.8), 1.0, M1, 1, relief=RELIEF_HARLEQUIN)
    sc.add_beveled_box((0.0, 3.2, 0.0), (14.4, 2.4, 5.6), 0.65, M4, 2)
    # Iconic S-curved rose-gold twin lyre arms sweeping high into scrolled finials + horizontal crossbar
    for sx in (-1.0, 1.0):
        arm = [(sx * 5.2, 8.2, 0.0), (sx * 10.0, 14.8, 0.0), (sx * 8.6, 22.8, 0.0), (sx * 5.6, 25.8, 0.0)]
        sc.add_spline_tube(arm, [2.1, 2.0, 1.75, 1.35], [1.65, 1.55, 1.35, 1.05], M2, 3, n_rings=18, n_sides=8)
        sc.add_faceted_gem((sx * 9.8, 15.2, 1.0), (1.8, 2.2, 1.9), M3, 4, n_sides=6)
    sc.sculpt_capsule((-8.8, 22.6, 0.0), (8.8, 22.6, 0.0), 1.55, 1.55, M2, 5, flat_caps=True)
    # Four luminous vertical choir-rose crystal resonance strings spanning soundbox to crossbar (M3!)
    for idx, sx in enumerate((-4.2, -1.4, 1.4, 4.2)):
        sc.sculpt_capsule((sx, 8.8, 0.4), (sx, 22.2, 0.4), 0.95, 0.95, M3, 6 + idx)
    # Central soundbox rose-quartz resonance gem (crisp FRT/TOP/LOW!)
    sc.add_faceted_gem((0.0, 6.6, 3.2), (3.1, 2.8, 2.2), M3, 10, n_sides=8)


def _sculpt_sanctum_elixir_holster(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sanctuary Alchemist Vial Belt-Rack: curved warm-leather & brass waist holster holding 4 faceted glowing lime vials."""
    rack = [(-10.4, 14.6, -1.2), (-6.2, 9.8, 1.2), (0.0, 8.2, 2.2), (6.2, 9.8, 1.2), (10.4, 14.6, -1.2)]
    sc.add_spline_tube(rack, [2.4, 3.2, 3.6, 3.2, 2.4], [2.2, 2.8, 3.2, 2.8, 2.2], M4, 1, n_rings=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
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


def _sculpt_luxion_templar_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """THE ONLY RING (MAX 1 CAP): Heavy Ivory-Gold Templar Wing-Claw Signet clutching a radiant amethyst-violet prism."""
    rm = rot_x(26.0) @ rot_y(16.0)
    sc.add_ring_torus((0.0, 10.2, 0.0), 7.6, 2.45, M2, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.2, 0.0), 6.0, 1.2, M4, 2, rot_mat=rm, n_seg=18, n_sides=6)
    sc.add_beveled_box((0.0, 18.0, 2.2), (8.6, 5.4, 5.2), 1.0, M1, 3)
    for sx in (-1.0, 1.0):
        claw = [(sx * 3.8, 17.8, 2.4), (sx * 8.2, 21.8, 2.8), (sx * 5.0, 26.2, 3.2)]
        sc.add_spline_tube(claw, [1.65, 1.5, 0.8], [1.25, 1.15, 0.62], M2, 4, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 20.6, 3.4), (4.6, 5.2, 3.8), M3, 5, n_sides=8)


def _sculpt_meridian_sundial_brooch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Octagonal Cathedral Sundial Brooch: flat octagonal stone-gold sundial slab, angled gnomon fin & 6 amber hour gems."""
    # Solid octagonal architectural cathedral sundial slab (NO floating concentric gimbal orbs!)
    sc.add_faceted_gem((0.0, 13.0, -0.6), (10.2, 10.2, 3.4), M1, 1, n_sides=8)
    sc.add_ring_torus((0.0, 13.0, 0.8), 9.6, 1.75, M2, 2, n_seg=8, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    gnomon = [(0.0, 6.8, 2.4), (0.0, 13.6, 6.2), (0.0, 21.0, 2.4)]
    sc.add_spline_tube(gnomon, [1.7, 2.2, 1.3], [1.2, 1.5, 0.9], M2, 3, n_rings=16, n_sides=6)
    sc.add_beveled_box((0.0, 23.8, 0.0), (5.2, 2.8, 2.8), 0.6, M4, 4)
    sc.add_faceted_gem((0.0, 13.0, 3.4), (3.4, 3.4, 2.4), M3, 5, n_sides=6)
    for hi in range(6):
        ha = hi * math.tau / 6.0 + math.pi / 6.0
        sc.add_faceted_gem((math.cos(ha) * 7.8, 13.0 + math.sin(ha) * 7.8, 2.2), (1.7, 1.7, 1.7), M3, 6 + hi, n_sides=6)


def _sculpt_gilded_rowel_spurs(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gilded Knight Heel-Yoke Rowel Spurs: curved gold-ivory heel yoke, 6-point star rowel & twin solar-amber boost cones."""
    yoke = [(8.6, 17.6, -2.6), (1.4, 17.0, -3.2), (-5.2, 14.2, 0.0), (1.4, 11.4, 3.2), (8.6, 10.8, 2.6)]
    sc.add_spline_tube(yoke, [2.0, 2.2, 2.8, 2.2, 2.0], [1.65, 1.85, 2.3, 1.85, 1.65], M1, 1, n_rings=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    strap = [(7.8, 17.6, -2.4), (5.8, 23.6, 0.0), (7.8, 10.8, 2.4)]
    sc.add_spline_tube(strap, [1.6, 2.1, 1.6], [1.25, 1.55, 1.25], M4, 2, n_rings=14, n_sides=8)
    sc.sculpt_capsule((-5.4, 14.2, 0.0), (-9.6, 14.2, 0.0), 2.1, 1.75, M2, 3, flat_caps=True)
    sc.add_ring_torus((-10.0, 14.2, 0.0), 4.0, 1.15, M2, 4, n_seg=14, n_sides=6)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.add_crystal_prism(
            (-10.0 + math.cos(ta) * 3.6, 14.2 + math.sin(ta) * 3.6, 0.0),
            (math.cos(ta), math.sin(ta), 0.0),
            3.8, 1.25, M1 if ti % 2 == 0 else M2, 5, n_sides=4,
        )
    sc.add_faceted_gem((-10.0, 14.2, 0.0), (2.9, 2.9, 2.9), M3, 6, n_sides=8)
    for sz in (-2.2, 2.2):
        sc.add_crystal_prism((-5.2, 10.6, sz), (-0.70, -0.71, 0.0), 7.6, 2.15, M3, 7, n_sides=6)


def _sculpt_sanctuary_round_targe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sanctuary 12-Facet Round Targe: riveted silver-gold circular buckler bossed with glowing emerald prism-rivets."""
    sc.add_ring_torus((0.0, 13.4, 0.0), 9.6, 2.35, M2, 1, n_seg=12, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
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


def _sculpt_aegis_mana_siphon_drum(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horizontal Dual-Valve Photonic Siphon Cartridge housing a glowing sapphire-blue pressurized mana core."""
    sc.sculpt_capsule((-8.8, 13.2, 0.0), (-5.8, 13.2, 0.0), 5.0, 5.4, M2, 1, flat_caps=True)
    sc.sculpt_capsule((5.8, 13.2, 0.0), (8.8, 13.2, 0.0), 5.4, 5.0, M2, 2, flat_caps=True)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 8.6, 13.2, 0.0), (sx * 11.2, 13.2, 0.0), 1.9, 1.9, M4, 3, flat_caps=True)
        sc.add_ring_torus((sx * 11.0, 13.2, 0.0), 3.6, 0.85, M2, 4, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx * 11.9, 13.2, 0.0), (2.4, 3.2, 3.2), M3, 10, n_sides=8)
    sc.sculpt_capsule((-6.0, 13.2, 0.0), (6.0, 13.2, 0.0), 4.6, 4.6, M3, 5, flat_caps=True)
    for rx in (-3.2, 0.0, 3.2):
        sc.add_ring_torus((rx, 13.2, 0.0), 5.0, 0.82, M1, 6, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.sculpt_capsule((-7.4, 19.6, 0.0), (7.4, 19.6, 0.0), 1.45, 1.45, M2, 7)
    sc.add_beveled_box((0.0, 7.2, 0.0), (14.4, 2.8, 6.2), 0.65, M4, 8)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (2.6, 2.6, 2.6), M3, 9, n_sides=8)


def _sculpt_templar_aegis_thruster_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Templar Aegis Thruster Wings: armored ivory-gold shield-vane wing rack with 6 angled solar-amber thruster jets."""
    sc.add_beveled_box((0.0, 14.2, 0.0), (8.2, 12.6, 5.6), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.7, 1.0, M2, 2, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.9), (3.1, 3.8, 2.4), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        arm = [(sx * 3.0, 17.6, 0.0), (sx * 9.0, 24.4, -0.5), (sx * 14.4, 27.6, -1.0)]
        sc.add_spline_tube(arm, [2.45, 2.15, 1.25], [1.7, 1.5, 0.9], M1, 4, n_rings=16, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
        for bi, (bx, by, blen, br) in enumerate([
            (6.4, 20.2, 6.4, 2.2),
            (10.2, 22.8, 7.0, 2.1),
            (13.4, 25.0, 6.2, 1.9),
        ]):
            sc.sculpt_capsule((sx * bx, by, -0.6), (sx * (bx + 2.4), by - blen, -0.8), br, br * 1.15, M2, 5 + bi, flat_caps=True)
            sc.add_ring_torus(
                (sx * (bx + 2.2), by - blen + 0.6, -0.8), br * 1.25, 0.65, M4, 8,
                rot_mat=rot_z(sx * 22.0) @ rot_x(86.0), n_seg=12, n_sides=6,
            )
            # Blazing solar-amber thruster exhaust cone shooting cleanly from each nozzle (M3!)
            sc.add_crystal_prism(
                (sx * (bx + 2.4), by - blen - 0.2, -0.8),
                (sx * 0.34, -0.94, 0.0),
                6.2, br * 1.02, M3, 9 + bi, n_sides=6,
            )
        sc.add_beveled_box((sx * 7.8, 12.6, -1.0), (7.6, 5.2, 1.8), 0.45, M1, 12, rot_mat=rot_z(sx * -18.0))


def _sculpt_luxion_archangel_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 FLAGSHIP Luxion Grand Archangel Wings: 5-tier forged ivory-gold plated pinions + socketed solar-gold crystals."""
    # Dorsal sculpted ivory-gold reliquary spine harness (STRICTLY M1/M2/M4/M5 non-emissive plated pinions — ZERO M3 feathers!)
    sc.add_beveled_box((0.0, 14.0, 0.0), (7.6, 13.0, 5.4), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.8, 1.05, M2, 2, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.9), (3.2, 4.2, 2.5), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Towering forged-gold archangel wing-arm arch (M2 gold!)
        arm = [(sx * 2.6, 17.4, 0.0), (sx * 8.6, 25.6, -0.4), (sx * 14.6, 28.4, -1.0)]
        sc.add_spline_tube(arm, [2.5, 2.15, 1.25], [1.75, 1.5, 0.88], M2, 4, n_rings=16, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
        # Five soaring articulated NON-EMISSIVE ivory & silver-gold metallic wing pinions (M1/M2/M5 — ZERO M3 feathers!)
        for fi, (fy0, fx1, fy1, frad, mat_f) in enumerate([
            (18.2, 14.8, 25.0, 2.65, M1),
            (15.2, 14.2, 19.2, 2.55, M2),
            (12.2, 12.8, 13.4, 2.35, M1),
            (9.4, 10.8, 8.2, 2.10, M5),
            (7.0, 8.4, 3.8, 1.85, M2),
        ]):
            pts = [(sx * 2.8, fy0, 0.0), (sx * (fx1 * 0.62), (fy0 + fy1) * 0.5 + 1.8, -0.6), (sx * fx1, fy1, -1.1)]
            sc.add_spline_tube(pts, [frad, frad * 1.06, 0.92], [1.45, 1.25, 0.62], mat_f, 5 + fi, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        # Socketed glowing solar-gold photonic prism crystals locked into the metallic wing joints (ONLY crystals in M3!)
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
    """Return Batch 12 Part B: 66 items, 66 unique recipes, 12 complete 3-piece armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Giáp: 35..48 · Giảm ST <= 0.21)
    # Tổng Giáp (tổng 3 mảnh + thưởng trọn bộ):
    #   Caster / Bard / Alchemist-Reaper (35..38):
    #     cathedral_hymn_bard (35), stainedglass_archon_mage (36),
    #     sanctum_apoth_alchemist (38)
    #   Engineer / Ranger / Rogue / Summoner / Chrono (39..42):
    #     sanctuary_arbalest_ranger (39), seraph_choir_summoner (39),
    #     engineer_aegis_cathedral (40, DR 0.07), templar_veiled_rogue (40),
    #     engineer_seraph_halo (41, DR 0.08), sundial_sentinel_chrono (41),
    #     engineer_judgment_prism (42, DR 0.09)
    #   Melee / Flagship Paladin Tank Cap (44..48, max DR 0.20 <= 0.21):
    #     crusader_bastion_melee (45, DR 0.09),
    #     luxion_aegis_paladin (48, DR 0.10 + 0.10 = 0.20)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_aegis_cathedral": {
            "title": "TRỌN BỘ KỸ SƯ QUANG KHIÊN THÁNH ĐƯỜNG",
            "desc": "+30% Sát thương · +1 Ô Tháp Pháo · +20% Tốc đánh · +9.5 Mana/giây · +7 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.30,
            "turret_slots": 1,
            "haste_bonus": 0.20,
            "mp_regen": 9.5,
            "defense": 7,
            "dmg_reduction": 0.07,
        },
        "engineer_seraph_halo": {
            "title": "TRỌN BỘ KỸ SƯ HÀO QUANG THIÊN SỨ",
            "desc": "+32% Sát thương · +2 Ô Tháp Pháo · +20% Chí mạng · +20% Tốc đánh · +7 Giáp & Giảm 8% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.32,
            "turret_slots": 2,
            "crit_bonus": 0.20,
            "haste_bonus": 0.20,
            "defense": 7,
            "dmg_reduction": 0.08,
        },
        "engineer_judgment_prism": {
            "title": "TRỌN BỘ KỸ SƯ LĂNG KÍNH PHÁN XÉT",
            "desc": "+35% Sát thương · +2 Ô Tháp Pháo · +23% Tốc đánh · +20% Chí mạng · +11.0 Mana/giây · +8 Giáp & Giảm 9% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.35,
            "turret_slots": 2,
            "haste_bonus": 0.23,
            "crit_bonus": 0.20,
            "mp_regen": 11.0,
            "defense": 8,
            "dmg_reduction": 0.09,
        },
        "luxion_aegis_paladin": {
            "title": "TRỌN BỘ THÁNH KỴ SĨ QUANG KHIÊN LUXION",
            "desc": "+8 Giáp · Giảm 10% Sát thương nhận · +7.2 Máu/giây · Phản đòn 76% & +24% Sát thương!",
            "class_id": "paladin",
            "defense": 8,
            "dmg_reduction": 0.10,
            "hp_regen": 7.2,
            "thorns_pct": 0.76,
            "dmg_bonus": 0.24,
        },
        "crusader_bastion_melee": {
            "title": "TRỌN BỘ CHIẾN BINH PHÁO ĐÀI THÁNH ĐƯỜNG",
            "desc": "+32% Sát thương Cận Chiến · Hút 5 Máu · +21% Tốc đánh · +8 Giáp & Giảm 9% Sát thương nhận!",
            "class_id": "melee",
            "dmg_bonus": 0.32,
            "lifesteal": 5,
            "haste_bonus": 0.21,
            "defense": 8,
            "dmg_reduction": 0.09,
        },
        "sanctuary_arbalest_ranger": {
            "title": "TRỌN BỘ XẠ THỦ NỎ QUANG THÁNH ĐƯỜNG",
            "desc": "+31% Sát thương Tầm Xa · +24% Chí mạng · +22% Tốc chạy · +19% Tốc đánh & +7 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.31,
            "crit_bonus": 0.24,
            "move_bonus": 0.22,
            "haste_bonus": 0.19,
            "defense": 7,
        },
        "stainedglass_archon_mage": {
            "title": "TRỌN BỘ PHÁP SƯ KÍNH MÀU THÁNH ĐƯỜNG",
            "desc": "+34% Sát thương Phép · +19.0 Mana/giây Hồi Mana · -27% Hao Mana · +20% Tốc đánh & +7 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.34,
            "mp_regen": 19.0,
            "mana_discount": 0.27,
            "haste_bonus": 0.20,
            "defense": 7,
        },
        "seraph_choir_summoner": {
            "title": "TRỌN BỘ TRIỆU HỒI SƯ THIÊN SỨ QUANG ĐÀN",
            "desc": "+33% Sát thương Triệu Hồi · +2 Ô Linh Thú · +16.5 Mana/giây Hồi Mana · +19% Tốc chạy & +7 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.33,
            "summon_slots": 2,
            "mp_regen": 16.5,
            "move_bonus": 0.19,
            "defense": 7,
        },
        "templar_veiled_rogue": {
            "title": "TRỌN BỘ SÁT THỦ ẨN ẢNH THÁNH ĐƯỜNG",
            "desc": "+32% Sát thương Ám Sát · +24% Chí mạng · +25% Tốc chạy · -30% Hồi lướt & +7 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.32,
            "crit_bonus": 0.24,
            "move_bonus": 0.25,
            "dash_cdr": 0.30,
            "defense": 7,
        },
        "cathedral_hymn_bard": {
            "title": "TRỌN BỘ NHẠC SƯ THÁNH CA QUANG ÂM",
            "desc": "+29% Sát thương · +24% Tốc đánh · +23% Tốc chạy · +6.6 Máu/giây · +11.5 Mana/giây & +7 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.29,
            "haste_bonus": 0.24,
            "move_bonus": 0.23,
            "hp_regen": 6.6,
            "mp_regen": 11.5,
            "defense": 7,
        },
        "sanctum_apoth_alchemist": {
            "title": "TRỌN BỘ GIẢ KIM SƯ LINH DƯỢC THÁNH ĐƯỜNG",
            "desc": "+31% Sát thương · +48% Hiệu lực Bình Thuốc · Hút 5 Máu · +6.0 Máu/giây & +7 Giáp!",
            "class_id": "alchemist",
            "dmg_bonus": 0.31,
            "potion_boost": 0.48,
            "lifesteal": 5,
            "hp_regen": 6.0,
            "defense": 7,
        },
        "sundial_sentinel_chrono": {
            "title": "TRỌN BỘ THỜI KHÔNG SƯ NHẬT QUANG THÁNH ĐƯỜNG",
            "desc": "+32% Sát thương · +25% Tốc đánh · -25% Hao Mana · -28% Hồi lướt · +13.0 Mana/giây & +7 Giáp!",
            "class_id": "chronomancer",
            "dmg_bonus": 0.32,
            "haste_bonus": 0.25,
            "mana_discount": 0.25,
            "dash_cdr": 0.28,
            "mp_regen": 13.0,
            "defense": 7,
        },
    }

    # Hue-locked selective HDR emissive presets (strictly ONLY on photonic crystals,
    # stained-glass lenses, halo coils, gauges, optical visors & thruster exhausts in M3!
    # ZERO glowing organic silk, banners, feathers, parchment, marble, or wood!)
    # 100% RGB hue parity between M3 albedo palette, emissive tuple, and item glow list:
    #   cyan_core       <-> EMI_AEGIS_CYAN     <-> [0.36, 0.94, 1.0]
    #   gold_core       <-> EMI_SOLAR_GOLD     <-> [1.0, 0.86, 0.34]
    #   potion_sapphire <-> EMI_SAPPHIRE_PRISM <-> [0.34, 0.68, 1.0]
    #   flame_core      <-> EMI_SERAPH_AMBER   <-> [1.0, 0.62, 0.24]
    #   crimson_core    <-> EMI_CRUSADER_RUBY  <-> [1.0, 0.38, 0.46]
    #   emerald         <-> EMI_SANCTUM_EMERALD<-> [0.30, 0.96, 0.58]
    #   void_core       <-> EMI_ARCHON_VIOLET  <-> [0.74, 0.46, 1.0]
    #   magenta_core    <-> EMI_CHOIR_ROSE     <-> [1.0, 0.48, 0.88]
    #   lime_core       <-> EMI_ELIXIR_LIME    <-> [0.56, 1.0, 0.42]
    #   soul_teal       <-> EMI_HALO_TEAL      <-> [0.28, 0.94, 0.92]
    EMI_AEGIS_CYAN = {3: ((188, 250, 255), (52, 214, 250))}
    EMI_SOLAR_GOLD = {3: ((255, 246, 174), (248, 186, 48))}
    EMI_SAPPHIRE_PRISM = {3: ((164, 218, 255), (52, 118, 248))}
    EMI_SERAPH_AMBER = {3: ((255, 218, 126), (250, 128, 34))}
    EMI_CRUSADER_RUBY = {3: ((255, 166, 176), (238, 52, 76))}
    EMI_SANCTUM_EMERALD = {3: ((170, 255, 200), (48, 224, 128))}
    EMI_ARCHON_VIOLET = {3: ((220, 176, 255), (156, 80, 244))}
    EMI_CHOIR_ROSE = {3: ((255, 178, 242), (230, 74, 206))}
    EMI_ELIXIR_LIME = {3: ((202, 255, 148), (90, 234, 62))}
    EMI_HALO_TEAL = {3: ((170, 254, 250), (44, 218, 214))}

    GLOW_CYAN = [0.36, 0.94, 1.0]
    GLOW_GOLD = [1.0, 0.86, 0.34]
    GLOW_SAPPHIRE = [0.34, 0.68, 1.0]
    GLOW_AMBER = [1.0, 0.62, 0.24]
    GLOW_RUBY = [1.0, 0.38, 0.46]
    GLOW_EMERALD = [0.30, 0.96, 0.58]
    GLOW_VIOLET = [0.74, 0.46, 1.0]
    GLOW_ROSE = [1.0, 0.48, 0.88]
    GLOW_LIME = [0.56, 1.0, 0.42]
    GLOW_TEAL = [0.28, 0.94, 0.92]

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_aegis_cathedral (Engineer — 40 Giáp total, DR 0.07)
        # Disjoint Engineer Combo #1: boiler + plate
        # ======================================================================
        _armor_item(
            "helm_engineer_aegis_cathedral",
            "Mũ Vòm Thánh Đường Quang Khiên",
            "+52 Máu, +46 Mana, +10 Giáp, +13% Tốc đánh · Mũ vòm bạch ngọc nẹp vòm vàng chữ thập, gắn đôi đồng hồ đo áp lực quang khiên hai bên thái dương cùng khe kính lam sáng rực (Trọn bộ: +30% Sát thương, +1 Ô Tháp Pháo & Giảm 7% Sát thương nhận).",
            "head", "engineer_aegis_cathedral",
            {"bonus_hp": 52, "bonus_mana": 46, "defense": 10, "haste_bonus": 0.13},
            GLOW_CYAN,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "iron"},
            EMI_AEGIS_CYAN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_cathedral_dome_engineer_helm,
        ),
        _armor_item(
            "chest_engineer_aegis_cathedral",
            "Giáp Lò Quang Khiên Thánh Đường",
            "+76 Máu, +58 Mana, +14 Giáp, +17% Sát thương · Thân giáp bạch ngọc đúc ống xả quang áp sau vai kết nối lõi tụ lam bảo vệ kỹ sư và khuếch đại hỏa lực tháp pháo (Trọn bộ: +30% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_aegis_cathedral",
            {"bonus_hp": 76, "bonus_mana": 58, "defense": 14, "dmg_bonus": 0.17},
            GLOW_CYAN,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "iron"},
            EMI_AEGIS_CYAN, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_make_cathedral_chest({"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_engineer_aegis_cathedral",
            "Ủng Tấm Quang Khiên Thánh Đường",
            "+46 Máu, +40 Mana, +9 Giáp, +20% Tốc chạy, +10% Tốc đánh · Ủng giáp tấm bạch ngọc nạm tinh thể quang khiên hai bên ống chân giúp kỹ sư trụ vững trước mưa đạn công thành (Trọn bộ: +1 Ô Tháp Pháo & +9.5 Mana/giây).",
            "legs", "engineer_aegis_cathedral",
            {"bonus_hp": 46, "bonus_mana": 40, "defense": 9, "move_bonus": 0.20, "haste_bonus": 0.10},
            GLOW_CYAN,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "iron"},
            EMI_AEGIS_CYAN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_make_cathedral_greaves({"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 02: engineer_seraph_halo (Engineer — 41 Giáp total, DR 0.08)
        # Disjoint Engineer Combo #2: reactor + stride
        # ======================================================================
        _armor_item(
            "helm_engineer_seraph_halo",
            "Mũ Quang Ảnh Hào Quang Thiên Sứ",
            "+56 Máu, +50 Mana, +11 Giáp, +13% Chí mạng, +12% Tốc đánh · Mũ bạc rèn đôi cánh má vàng mặt trời vuốt ngược, lắp hai ống tụ hào quang sau đỉnh và tấm kính ngắm ánh kim chuẩn xác (Trọn bộ: +32% Sát thương, +2 Ô Tháp Pháo & Giảm 8% Sát thương nhận).",
            "head", "engineer_seraph_halo",
            {"bonus_hp": 56, "bonus_mana": 50, "defense": 11, "crit_bonus": 0.13, "haste_bonus": 0.12},
            GLOW_GOLD,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_seraph_halo_engineer_helm,
        ),
        _armor_item(
            "chest_engineer_seraph_halo",
            "Giáp Lõi Hào Quang Thiên Sứ",
            "+80 Máu, +62 Mana, +14 Giáp, +18% Sát thương, +11% Chí mạng · Thân giáp bạc đánh bóng nẹp viền vàng ròng bọc lò cộng hưởng hào quang tiếp sức toàn bộ dàn tháp pháo thánh đường (Trọn bộ: +32% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_seraph_halo",
            {"bonus_hp": 80, "bonus_mana": 62, "defense": 14, "dmg_bonus": 0.18, "crit_bonus": 0.11},
            GLOW_GOLD,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_make_cathedral_chest({"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_engineer_seraph_halo",
            "Ủng Lướt Hào Quang Thiên Sứ",
            "+50 Máu, +9 Giáp, +21% Tốc chạy, +11% Chí mạng · Ủng bạc cơ động gắn cánh lướt quang tử phía cổ chân cho phép kỹ sư xoay trở linh hoạt khắp chiến trường (Trọn bộ: +32% Sát thương & +20% Tốc đánh).",
            "legs", "engineer_seraph_halo",
            {"bonus_hp": 50, "defense": 9, "move_bonus": 0.21, "crit_bonus": 0.11},
            GLOW_GOLD,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_make_cathedral_greaves({"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 03: engineer_judgment_prism (Flagship Engineer — 42 Giáp, DR 0.09)
        # Disjoint Engineer Combo #3: cloak + servo
        # ======================================================================
        _armor_item(
            "helm_engineer_judgment_prism",
            "Mũ Ba Tròng Lăng Kính Phán Xét",
            "+60 Máu, +58 Mana, +11 Giáp, +15% Chí mạng, +14% Tốc đánh · Mũ thép xanh đêm đội vương miện pháo đài vàng bát giác cùng cụm ba thấu kính lam ngọc đo đạc quỹ đạo phán xét (Trọn bộ: +35% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_judgment_prism",
            {"bonus_hp": 60, "bonus_mana": 58, "defense": 11, "crit_bonus": 0.15, "haste_bonus": 0.14},
            GLOW_SAPPHIRE,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "gold", 3: "potion_sapphire", 4: "paladin_ivory"},
            EMI_SAPPHIRE_PRISM, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_judgment_prism_engineer_helm,
        ),
        _armor_item(
            "chest_engineer_judgment_prism",
            "Áo Giáp Lăng Kính Phán Xét",
            "+84 Máu, +70 Mana, +14 Giáp, +19% Sát thương, +13% Tốc đánh · Áo giáp cổ đứng khảm viên ngọc lam lớn dẫn truyền xung đồng bộ tới toàn đội hình tháp pháo thánh đường (Trọn bộ: +35% Sát thương & Giảm 9% Sát thương nhận).",
            "body", "engineer_judgment_prism",
            {"bonus_hp": 84, "bonus_mana": 70, "defense": 14, "dmg_bonus": 0.19, "haste_bonus": 0.13},
            GLOW_SAPPHIRE,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "gold", 3: "potion_sapphire", 4: "paladin_ivory"},
            EMI_SAPPHIRE_PRISM, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=13.0,
            build_fn=_make_cathedral_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_engineer_judgment_prism",
            "Ủng Trợ Lực Lăng Kính Phán Xét",
            "+52 Máu, +48 Mana, +9 Giáp, +21% Tốc chạy, +12% Tốc đánh · Ủng trang bị thanh trợ lực cơ khí mạ vàng ổn định tư thế khi điều phối hỏa lực lăng kính cường độ cao (Trọn bộ: +35% Sát thương & +11.0 Mana/giây).",
            "legs", "engineer_judgment_prism",
            {"bonus_hp": 52, "bonus_mana": 48, "defense": 9, "move_bonus": 0.21, "haste_bonus": 0.12},
            GLOW_SAPPHIRE,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "gold", 3: "potion_sapphire", 4: "paladin_ivory"},
            EMI_SAPPHIRE_PRISM, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
            build_fn=_make_cathedral_greaves({"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 04: luxion_aegis_paladin (FLAGSHIP Paladin — 48 Giáp, 0.20 DR)
        # ======================================================================
        _armor_item(
            "helm_luxion_aegis_paladin",
            "Đại Mũ Thánh Kỵ Sĩ Cánh Vàng Luxion",
            "+78 Máu, +14 Giáp, +5.0 Máu/giây · Đại mũ trụ bằng bạch ngọc rèn đôi cánh vàng thiên sứ hai bên thái dương cùng khe nhìn thập tự phát quang vinh danh Thánh Kỵ Sĩ Luxion (Trọn bộ: +8 Giáp, Giảm 10% Sát thương nhận & Phản đòn 76%).",
            "head", "luxion_aegis_paladin",
            {"bonus_hp": 78, "defense": 14, "hp_regen": 5.0},
            GLOW_GOLD,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
            build_fn=_sculpt_luxion_winged_crusader_greathelm,
        ),
        _armor_item(
            "chest_luxion_aegis_paladin",
            "Đại Giáp Quang Khiên Thánh Kỵ Sĩ Luxion",
            "+106 Máu, +17 Giáp, Phản đòn 40%, Giảm 10% Sát thương nhận · Đại giáp tấm bạch ngọc nẹp vàng thái dương siêu dày hóa thành thành lũy ánh sáng bất khả xâm phạm của Thánh Kỵ Sĩ (Trọn bộ: +8 Giáp & +7.2 Máu/giây).",
            "body", "luxion_aegis_paladin",
            {"bonus_hp": 106, "defense": 17, "thorns_pct": 0.40, "dmg_reduction": 0.10},
            GLOW_GOLD,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
            build_fn=_make_cathedral_chest({"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_luxion_aegis_paladin",
            "Ủng Đại Giáp Thánh Kỵ Sĩ Luxion",
            "+68 Máu, +9 Giáp, +18% Tốc chạy, Phản đòn 34% · Ủng tấm bạch ngọc đúc viền vàng khắc ngọc mặt trời nâng bước Thánh Kỵ Sĩ xông pha giữa vòng vây hắc ám (Trọn bộ: +8 Giáp & Phản đòn 76%).",
            "legs", "luxion_aegis_paladin",
            {"bonus_hp": 68, "defense": 9, "move_bonus": 0.18, "thorns_pct": 0.34},
            GLOW_GOLD,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_make_cathedral_greaves({"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 05: crusader_bastion_melee (Melee — 45 Giáp total, DR 0.09)
        # ======================================================================
        _armor_item(
            "helm_crusader_bastion_melee",
            "Mũ Thẩm Phán Mào Đỏ Thánh Đường",
            "+68 Máu, +13 Giáp, +14% Sát thương, Hút 3 Máu · Mũ chiến thép đỏ đuôi gáy dài gắn mào chùm chạm khắc chạy dọc đỉnh đầu và khe nhìn chữ thập rực ánh hồng ngọc (Trọn bộ: +32% Sát thương Cận Chiến, Hút 5 Máu & Giảm 9% Sát thương nhận).",
            "head", "crusader_bastion_melee",
            {"bonus_hp": 68, "defense": 13, "dmg_bonus": 0.14, "lifesteal": 3},
            GLOW_RUBY,
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "crimson_metal", 2: "gold", 3: "crimson_core", 4: "dark_steel"},
            EMI_CRUSADER_RUBY, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_inquisitor_plumed_sallet_helm,
        ),
        _armor_item(
            "chest_crusader_bastion_melee",
            "Trọng Giáp Pháo Đài Thánh Đường",
            "+92 Máu, +15 Giáp, +18% Sát thương, +13% Tốc đánh · Trọng giáp thép đỏ rèn gân nổi viền vàng bảo hộ chiến binh càn quét mọi phòng tuyến trước cổng thánh đường (Trọn bộ: +32% Sát thương & Hút 5 Máu).",
            "body", "crusader_bastion_melee",
            {"bonus_hp": 92, "defense": 15, "dmg_bonus": 0.18, "haste_bonus": 0.13},
            GLOW_RUBY,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "crimson_metal", 2: "gold", 3: "crimson_core", 4: "dark_steel"},
            EMI_CRUSADER_RUBY, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_make_cathedral_chest({"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_crusader_bastion_melee",
            "Ủng Trọng Giáp Pháo Đài Thánh Đường",
            "+58 Máu, +9 Giáp, +18% Tốc chạy, +12% Tốc đánh · Ủng tấm rèn dày khảm hồng ngọc phán xét giúp chiến binh xung phong phá tan đội hình kẻ địch (Trọn bộ: +32% Sát thương & +21% Tốc đánh).",
            "legs", "crusader_bastion_melee",
            {"bonus_hp": 58, "defense": 9, "move_bonus": 0.18, "haste_bonus": 0.12},
            GLOW_RUBY,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "crimson_metal", 2: "gold", 3: "crimson_core", 4: "dark_steel"},
            EMI_CRUSADER_RUBY, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
            build_fn=_make_cathedral_greaves({"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 06: sanctuary_arbalest_ranger (Ranger — 39 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_sanctuary_arbalest_ranger",
            "Mũ Trùm Ống Ngắm Nỏ Quang Thánh Đường",
            "+48 Máu, +10 Giáp, +17% Chí mạng, +14% Tốc chạy · Mũ trùm vải xanh thiên thanh nẹp vòm vàng gô-tích lắp ống ngắm quang học lệch phải phóng tia lam đo cự ly siêu chuẩn (Trọn bộ: +31% Sát thương Tầm Xa & +24% Chí mạng).",
            "head", "sanctuary_arbalest_ranger",
            {"bonus_hp": 48, "defense": 10, "crit_bonus": 0.17, "move_bonus": 0.14},
            GLOW_CYAN,
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "leather_warm"},
            EMI_AEGIS_CYAN, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_photonic_visor_arbalest_hood,
        ),
        _armor_item(
            "chest_sanctuary_arbalest_ranger",
            "Áo Choàng Xạ Thủ Nỏ Quang Thánh Đường",
            "+64 Máu, +13 Giáp, +18% Sát thương, +13% Chí mạng · Áo choàng xanh thẫm cổ đứng viền vàng gọn nhẹ hỗ trợ xạ thủ bắn liên thanh trên hành lang tháp chuông (Trọn bộ: +31% Sát thương & +22% Tốc chạy).",
            "body", "sanctuary_arbalest_ranger",
            {"bonus_hp": 64, "defense": 13, "dmg_bonus": 0.18, "crit_bonus": 0.13},
            GLOW_CYAN,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "leather_warm"},
            EMI_AEGIS_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_make_cathedral_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE}),
        ),
        _armor_item(
            "greaves_sanctuary_arbalest_ranger",
            "Ủng Lướt Quang Nỏ Thủ Thánh Đường",
            "+44 Máu, +9 Giáp, +23% Tốc chạy, +11% Chí mạng · Ủng da ấm nẹp vây vàng giúp xạ thủ dịch chuyển nhanh chóng giữ khoảng cách an toàn khi ngắm bắn (Trọn bộ: +31% Sát thương & +24% Chí mạng).",
            "legs", "sanctuary_arbalest_ranger",
            {"bonus_hp": 44, "defense": 9, "move_bonus": 0.23, "crit_bonus": 0.11},
            GLOW_CYAN,
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "leather_warm"},
            EMI_AEGIS_CYAN, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
            build_fn=_make_cathedral_greaves({"greave_style": "stride", "relief": RELIEF_BROCADE}),
        ),

        # ======================================================================
        # SET 07: stainedglass_archon_mage (Mage — 36 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_stainedglass_archon_mage",
            "Mũ Giáo Chủ Kính Màu Thánh Đường",
            "+46 Máu, +98 Mana, +9 Giáp, -17% Hao Mana · Mũ giáo chủ bạch ngọc hai đỉnh nẹp vòm vàng gô-tích khảm ba lăng kính thạch anh tím rực rỡ dẫn truyền pháp lực thánh đường (Trọn bộ: +34% Sát thương Phép & +19.0 Mana/giây).",
            "head", "stainedglass_archon_mage",
            {"bonus_hp": 46, "bonus_mana": 98, "defense": 9, "mana_discount": 0.17},
            GLOW_VIOLET,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "void_core", 4: "royal_velvet"},
            EMI_ARCHON_VIOLET, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_stainedglass_cathedral_mitre,
        ),
        _armor_item(
            "chest_stainedglass_archon_mage",
            "Pháp Bào Kính Màu Đại Tư Tế",
            "+64 Máu, +122 Mana, +12 Giáp, +19% Sát thương, +10.5 Mana/giây · Pháp bào bạch ngọc lót nhung tía đính lõi thạch anh tím khơi thông nguồn linh lực sáng rực (Trọn bộ: +34% Sát thương & -27% Hao Mana).",
            "body", "stainedglass_archon_mage",
            {"bonus_hp": 64, "bonus_mana": 122, "defense": 12, "dmg_bonus": 0.19, "mp_regen": 10.5},
            GLOW_VIOLET,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "paladin_ivory", 2: "gold", 3: "void_core", 4: "royal_velvet"},
            EMI_ARCHON_VIOLET, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
            build_fn=_make_cathedral_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE}),
        ),
        _armor_item(
            "greaves_stainedglass_archon_mage",
            "Giáp Chân Kính Màu Pháp Sư Thánh Đường",
            "+44 Máu, +84 Mana, +8 Giáp, +20% Tốc chạy, -14% Hao Mana · Giáp chân bạch ngọc nạm viền vàng thạch anh tím nâng bước đại pháp sư dọc đại sảnh thánh đường (Trọn bộ: +34% Sát thương & +19.0 Mana/giây).",
            "legs", "stainedglass_archon_mage",
            {"bonus_hp": 44, "bonus_mana": 84, "defense": 8, "move_bonus": 0.20, "mana_discount": 0.14},
            GLOW_VIOLET,
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "paladin_ivory", 2: "gold", 3: "void_core", 4: "royal_velvet"},
            EMI_ARCHON_VIOLET, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_make_cathedral_greaves({"greave_style": "default", "relief": RELIEF_BROCADE}),
        ),

        # ======================================================================
        # SET 08: seraph_choir_summoner (Summoner — 39 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_seraph_choir_summoner",
            "Vương Miện Hào Quang Thiên Sứ Triệu Hồi",
            "+50 Máu, +82 Mana, +10 Giáp, +1 Ô Linh Thú, +17% Sát thương · Vương miện bạc dựng vòm hào quang năm tia vàng sau gáy cùng chóp tinh thể ngọc bích triệu gọi binh đoàn thiên sứ (Trọn bộ: +33% Sát thương & +2 Ô Linh Thú).",
            "head", "seraph_choir_summoner",
            {"bonus_hp": 50, "bonus_mana": 82, "defense": 10, "summon_slots": 1, "dmg_bonus": 0.17},
            GLOW_TEAL,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "gold", 3: "soul_teal", 4: "starlight_blue"},
            EMI_HALO_TEAL, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_seraph_halo_diadem_helm,
        ),
        _armor_item(
            "chest_seraph_choir_summoner",
            "Chiến Giáp Quang Đàn Thiên Sứ",
            "+66 Máu, +102 Mana, +13 Giáp, +2 Ô Linh Thú, +19% Sát thương · Chiến giáp bạc gắn lõi cộng hưởng ngọc bích kết nối mạch ánh sáng tới toàn thể linh thú hộ vệ (Trọn bộ: +2 Ô Linh Thú & +16.5 Mana/giây).",
            "body", "seraph_choir_summoner",
            {"bonus_hp": 66, "bonus_mana": 102, "defense": 13, "summon_slots": 2, "dmg_bonus": 0.19},
            GLOW_TEAL,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "gold", 3: "soul_teal", 4: "starlight_blue"},
            EMI_HALO_TEAL, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
            build_fn=_make_cathedral_chest({"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_seraph_choir_summoner",
            "Giáp Chân Quang Đàn Triệu Hồi Sư",
            "+44 Máu, +72 Mana, +9 Giáp, +1 Ô Linh Thú, +20% Tốc chạy · Giáp chân bạc lắp khớp dẫn nhịp vàng đồng bộ bước tiến cùng đội hình thiên sứ (Trọn bộ: +33% Sát thương & +2 Ô Linh Thú).",
            "legs", "seraph_choir_summoner",
            {"bonus_hp": 44, "bonus_mana": 72, "defense": 9, "summon_slots": 1, "move_bonus": 0.20},
            GLOW_TEAL,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "gold", 3: "soul_teal", 4: "starlight_blue"},
            EMI_HALO_TEAL, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
            build_fn=_make_cathedral_greaves({"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 09: templar_veiled_rogue (Rogue — 40 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_templar_veiled_rogue",
            "Mũ Trùm Ẩn Ảnh Kiểm Giáo Thánh Đường",
            "+46 Máu, +10 Giáp, +17% Chí mạng, -21% Hồi lướt · Mũ trùm chàm đêm ghép mặt nạ nửa hàm hắc diện, đôi vây lưỡi bạc sau thái dương và cặp mắt lam ngọc sắc bén (Trọn bộ: +32% Sát thương Ám Sát & -30% Hồi lướt).",
            "head", "templar_veiled_rogue",
            {"bonus_hp": 46, "defense": 10, "crit_bonus": 0.17, "dash_cdr": 0.21},
            GLOW_SAPPHIRE,
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "rogue_indigo", 2: "silver", 3: "potion_sapphire", 4: "obsidian"},
            EMI_SAPPHIRE_PRISM, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_veiled_templar_rogue_cowl,
        ),
        _armor_item(
            "chest_templar_veiled_rogue",
            "Giáp Ảnh Đêm Kiểm Giáo Thánh Đường",
            "+60 Máu, +14 Giáp, +18% Sát thương, +14% Chí mạng · Giáp ôm gọn sắc chàm nẹp sống bạc giúp sát thủ ẩn mình giữa cột đá thánh đường rồi tung đòn kết liễu (Trọn bộ: +32% Sát thương & +25% Tốc chạy).",
            "body", "templar_veiled_rogue",
            {"bonus_hp": 60, "defense": 14, "dmg_bonus": 0.18, "crit_bonus": 0.14},
            GLOW_SAPPHIRE,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "potion_sapphire", 4: "obsidian"},
            EMI_SAPPHIRE_PRISM, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_make_cathedral_chest({"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_templar_veiled_rogue",
            "Ủng Vô Ảnh Kiểm Giáo Thánh Đường",
            "+42 Máu, +9 Giáp, +25% Tốc chạy, -23% Hồi lướt · Ủng siêu nhẹ nạm tinh thạch lam giúp sát thủ lướt êm không một tiếng động trên nền cẩm thạch (Trọn bộ: +32% Sát thương & -30% Hồi lướt).",
            "legs", "templar_veiled_rogue",
            {"bonus_hp": 42, "defense": 9, "move_bonus": 0.25, "dash_cdr": 0.23},
            GLOW_SAPPHIRE,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "potion_sapphire", 4: "obsidian"},
            EMI_SAPPHIRE_PRISM, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
            build_fn=_make_cathedral_greaves({"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 10: cathedral_hymn_bard (Bard — 35 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_cathedral_hymn_bard",
            "Mũ Trùm Hợp Xướng Thánh Ca Quang Âm",
            "+44 Máu, +66 Mana, +9 Giáp, +16% Tốc đánh · Mũ trùm nhung tía cổ xếp nếp bạch ngọc, đội vòng nguyệt quế vàng hồng kèm ba ống sáo thánh ca và viên thạch anh hồng rực rỡ (Trọn bộ: +29% Sát thương, +24% Tốc đánh & +23% Tốc chạy).",
            "head", "cathedral_hymn_bard",
            {"bonus_hp": 44, "bonus_mana": 66, "defense": 9, "haste_bonus": 0.16},
            GLOW_ROSE,
            "helm", {"helm_style": "hood", "relief": RELIEF_HARLEQUIN},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_CHOIR_ROSE, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_cathedral_choir_hood_circlet,
        ),
        _armor_item(
            "chest_cathedral_hymn_bard",
            "Lễ Phục Hợp Xướng Thánh Ca Quang Âm",
            "+58 Máu, +90 Mana, +11 Giáp, +17% Sát thương, +14% Tốc đánh · Lễ phục nhung tía viền vàng hồng vang ngân khúc thánh ca khích lệ sĩ khí toàn đội (Trọn bộ: +6.6 Máu/giây & +11.5 Mana/giây).",
            "body", "cathedral_hymn_bard",
            {"bonus_hp": 58, "bonus_mana": 90, "defense": 11, "dmg_bonus": 0.17, "haste_bonus": 0.14},
            GLOW_ROSE,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_CHOIR_ROSE, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
            build_fn=_make_cathedral_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN}),
        ),
        _armor_item(
            "greaves_cathedral_hymn_bard",
            "Ủng Vũ Khúc Thánh Ca Quang Âm",
            "+42 Máu, +64 Mana, +8 Giáp, +22% Tốc chạy, +13% Tốc đánh · Ủng lễ phục lướt nhẹ nhịp nhàng theo từng âm giai vang vọng khắp mái vòm thánh đường (Trọn bộ: +29% Sát thương & +24% Tốc đánh).",
            "legs", "cathedral_hymn_bard",
            {"bonus_hp": 42, "bonus_mana": 64, "defense": 8, "move_bonus": 0.22, "haste_bonus": 0.13},
            GLOW_ROSE,
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_CHOIR_ROSE, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
            build_fn=_make_cathedral_greaves({"greave_style": "stride", "relief": RELIEF_HARLEQUIN}),
        ),

        # ======================================================================
        # SET 11: sanctum_apoth_alchemist (Alchemist / Reaper — 38 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_sanctum_apoth_alchemist",
            "Mũ Kính Lọc Linh Dược Thánh Đường",
            "+50 Máu, +56 Mana, +10 Giáp, +26% Hiệu lực Bình Thuốc · Mũ da vành rộng gắn mặt nạ thập tự đồng thau, đôi ống lọc linh dược xanh lá hai bên thái dương và cặp kính sáng lục (Trọn bộ: +31% Sát thương, +48% Hiệu lực Bình Thuốc & Hút 5 Máu).",
            "head", "sanctum_apoth_alchemist",
            {"bonus_hp": 50, "bonus_mana": 56, "defense": 10, "potion_boost": 0.26},
            GLOW_LIME,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_warm"},
            EMI_ELIXIR_LIME, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_sanctum_apothecary_visor_helm,
        ),
        _armor_item(
            "chest_sanctum_apoth_alchemist",
            "Giáp Lò Chưng Linh Dược Thánh Đường",
            "+68 Máu, +72 Mana, +13 Giáp, +18% Sát thương, +4.4 Máu/giây · Giáp giả kim tích hợp nồi chưng linh dịch thanh khiết hồi phục bền bỉ cho cả giả kim sư lẫn tử thần thánh đường (Trọn bộ: +31% Sát thương & +48% Hiệu lực Bình Thuốc).",
            "body", "sanctum_apoth_alchemist",
            {"bonus_hp": 68, "bonus_mana": 72, "defense": 13, "dmg_bonus": 0.18, "hp_regen": 4.4},
            GLOW_LIME,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_warm"},
            EMI_ELIXIR_LIME, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_make_cathedral_chest({"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_sanctum_apoth_alchemist",
            "Ủng Thanh Lọc Linh Dược Thánh Đường",
            "+46 Máu, +52 Mana, +8 Giáp, +20% Tốc chạy, Hút 3 Máu · Ủng bọc đồng thau dẫn truyền linh dịch hồi sinh khí sau mỗi đòn công kích chính xác (Trọn bộ: +48% Hiệu lực Bình Thuốc & +6.0 Máu/giây).",
            "legs", "sanctum_apoth_alchemist",
            {"bonus_hp": 46, "bonus_mana": 52, "defense": 8, "move_bonus": 0.20, "lifesteal": 3},
            GLOW_LIME,
            "greaves", {"greave_style": "default", "relief": RELIEF_FLUTED_ARMOR},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_warm"},
            EMI_ELIXIR_LIME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_make_cathedral_greaves({"greave_style": "default", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 12: sundial_sentinel_chrono (Chronomancer — 41 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_sundial_sentinel_chrono",
            "Mũ Vòm Kinh Tuyến Nhật Quang Thánh Đường",
            "+52 Máu, +88 Mana, +11 Giáp, +16% Tốc đánh, -16% Hao Mana · Mũ xanh đêm ghép má cẩm thạch trắng, vòm kinh tuyến vàng sau gáy và mặt nhật quỹ tỏa ánh hổ phách rực sáng (Trọn bộ: +32% Sát thương & +25% Tốc đánh).",
            "head", "sundial_sentinel_chrono",
            {"bonus_hp": 52, "bonus_mana": 88, "defense": 11, "haste_bonus": 0.16, "mana_discount": 0.16},
            GLOW_AMBER,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "solar_gold", 3: "flame_core", 4: "paladin_ivory"},
            EMI_SERAPH_AMBER, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_meridian_arch_chrono_helm,
        ),
        _armor_item(
            "chest_sundial_sentinel_chrono",
            "Chiến Giáp Nhật Quang Thánh Đường",
            "+70 Máu, +110 Mana, +14 Giáp, +19% Sát thương, +10.0 Mana/giây · Chiến giáp khảm lõi nhật quỹ vàng điều phối nhịp thời gian giúp tung liên hoàn kỹ năng (Trọn bộ: +32% Sát thương & -28% Hồi lướt).",
            "body", "sundial_sentinel_chrono",
            {"bonus_hp": 70, "bonus_mana": 110, "defense": 14, "dmg_bonus": 0.19, "mp_regen": 10.0},
            GLOW_AMBER,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "solar_gold", 3: "flame_core", 4: "paladin_ivory"},
            EMI_SERAPH_AMBER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_make_cathedral_chest({"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_sundial_sentinel_chrono",
            "Giáp Chân Nhịp Nhật Quang Thánh Đường",
            "+48 Máu, +72 Mana, +9 Giáp, +21% Tốc chạy, -20% Hồi lướt · Giáp chân gắn khớp đẩy vàng thái dương rút ngắn rõ rệt thời gian chờ giữa mỗi cú lướt xuyên thời không (Trọn bộ: +25% Tốc đánh & -25% Hao Mana).",
            "legs", "sundial_sentinel_chrono",
            {"bonus_hp": 48, "bonus_mana": 72, "defense": 9, "move_bonus": 0.21, "dash_cdr": 0.20},
            GLOW_AMBER,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "solar_gold", 3: "flame_core", 4: "paladin_ivory"},
            EMI_SERAPH_AMBER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_make_cathedral_greaves({"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # 15 CATHEDRAL-AEGIS ENGINEER ACCESSORIES & TIER-4 WINGS (#37 .. #51)
        # Strict turret_slots cap: EXACTLY 3 accessories (+1 each):
        #   acc_solar_prism_goggles (+1), acc_aegis_projector_belt (+1),
        #   acc_halo_coil_bandolier (+1).
        # Tier-4 Seraphic/Aegis Wings & Jetpacks (2 of 4 total wings here):
        #   acc_photonic_halo_jetpack (Bậc 4),
        #   acc_stained_glass_seraph_wings (Bậc 4).
        # ======================================================================
        _acc_item(
            "acc_solar_prism_goggles",
            "Kính Lăng Kính Mặt Trời Kỹ Sư",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +21% Sát thương & +19% Chí mạng với cặp kính lăng kính bát giác kết hợp ống ngắm quang học khóa chuẩn điểm yếu mục tiêu!",
            {"turret_slots": 1, "dmg_bonus": 0.21, "crit_bonus": 0.19},
            GLOW_GOLD,
            "emblem_ring", {"form": "monocle"},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_solar_prism_goggles,
        ),
        _acc_item(
            "acc_aegis_projector_belt",
            "Thắt Lưng Chiếu Quang Khiên Thánh Đường",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +23% Tốc đánh & +20% Sát thương từ khóa tròn chữ thập chiếu quang khiên liên kết đôi bình tụ lam tăng tốc nhịp bắn tháp pháo!",
            {"turret_slots": 1, "haste_bonus": 0.23, "dmg_bonus": 0.20},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "iron"},
            EMI_AEGIS_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_aegis_projector_belt,
        ),
        _acc_item(
            "acc_halo_coil_bandolier",
            "Dây Đeo Chéo Cuộn Hào Quang Kỹ Sư",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +23% Sát thương & +18% Tốc chạy với dây đeo da ấm gắn ba trụ cuộn hào quang lam ngọc cấp nguồn liên tục cho dàn tháp pháo!",
            {"turret_slots": 1, "dmg_bonus": 0.23, "move_bonus": 0.18},
            GLOW_SAPPHIRE,
            "emblem_ring", {"form": "medallion"},
            {1: "silver", 2: "gold", 3: "potion_sapphire", 4: "leather_warm"},
            EMI_SAPPHIRE_PRISM, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_halo_coil_bandolier,
        ),
        _acc_item(
            "acc_photonic_halo_jetpack",
            "Động Cơ Phản Lực Hào Quang Quang Tử",
            "Phụ kiện Bay Tối Thượng (Bậc 4 Thánh Đường): Bộ phản lực đôi bạch ngọc bọc vòng hào quang vàng ròng và luồng đẩy quang tử xanh lam mãnh liệt, Nhảy Đôi, +45% Tốc chạy, +20% Tốc đánh & +11 Giáp!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.45, "haste_bonus": 0.20, "defense": 11},
            GLOW_CYAN,
            "wings", {"jetpack": True, "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            EMI_AEGIS_CYAN, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_photonic_halo_jetpack,
        ),
        _acc_item(
            "acc_stained_glass_seraph_wings",
            "Đôi Cánh Thiên Sứ Kính Màu Thánh Đường",
            "Phụ kiện Bay Tối Thượng (Bậc 4 Thánh Đường): Đôi cánh lượn khung vòm vàng gô-tích ghép tấm kính màu xanh đêm viền bạc đính cụm tinh thể lam ngọc rực sáng, Nhảy Đôi, +46% Tốc chạy, +21% Sát thương & +19% Chí mạng!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.46, "dmg_bonus": 0.21, "crit_bonus": 0.19},
            GLOW_SAPPHIRE,
            "wings", {"jetpack": False, "relief": RELIEF_HARLEQUIN},
            {1: "chrono_navy", 2: "gold", 3: "potion_sapphire", 4: "paladin_ivory", 5: "silver"},
            EMI_SAPPHIRE_PRISM, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_stained_glass_seraph_wings,
        ),
        _acc_item(
            "acc_cathedral_pocket_compass",
            "La Bàn Bỏ Túi Thánh Đường Quang Minh",
            "Phụ kiện Kỹ Sư: +25% Chí mạng, +20% Sát thương & +15% Tốc đánh từ chiếc la bàn bỏ túi nắp vàng bật mở lộ mặt tinh thể lam ngọc dẫn hướng chuẩn xác!",
            {"crit_bonus": 0.25, "dmg_bonus": 0.20, "haste_bonus": 0.15},
            GLOW_SAPPHIRE,
            "emblem_ring", {"form": "watch"},
            {1: "paladin_ivory", 2: "gold", 3: "potion_sapphire", 4: "chrono_navy"},
            EMI_SAPPHIRE_PRISM, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_cathedral_pocket_compass,
        ),
        _acc_item(
            "acc_ivory_knight_gauntlet",
            "Găng Tay Kỵ Sĩ Bạch Ngọc Mạ Vàng",
            "Phụ kiện Kỹ Sư: +58% Sức đào khoáng sản, +21% Tốc đánh, +16% Tốc chạy & +14% Chí mạng với găng giáp bạch ngọc nạm ba mũi lăng kính lam khoan phá mọi tầng đá!",
            {"mine_bonus": 0.58, "haste_bonus": 0.21, "move_bonus": 0.16, "crit_bonus": 0.14},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "iron"},
            EMI_AEGIS_CYAN, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_ivory_knight_gauntlet,
        ),
        _acc_item(
            "acc_seraph_greave_spurs",
            "Ủng Cựa Vàng Cánh Thiên Sứ",
            "Phụ kiện Kỹ Sư: +34% Tốc chạy, Mở khóa Nhảy Đôi nhờ ống đẩy ánh dương sau gót kết hợp đôi cánh vàng cắt gió, -28% Hồi lướt & +11 Giáp!",
            {"move_bonus": 0.34, "double_jump": 1, "dash_cdr": 0.28, "defense": 11},
            GLOW_GOLD,
            "emblem_ring", {"form": "boot"},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_seraph_greave_spurs,
        ),
        _acc_item(
            "acc_maltese_kite_aegis",
            "Khiên Diều Thập Tự Quang Khiên",
            "Phụ kiện Kỹ Sư: +15 Giáp, -30% Hồi lướt, Giảm 6% Sát thương nhận & húc văng kẻ địch bằng mặt khiên thập tự vàng nạm lõi lam ngọc gây 80 Sát thương xung kích!",
            {"defense": 15, "dash_bash": 80, "dash_cdr": 0.30, "dmg_reduction": 0.06},
            GLOW_SAPPHIRE,
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "potion_sapphire", 4: "chrono_navy"},
            EMI_SAPPHIRE_PRISM, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_maltese_kite_aegis,
        ),
        _acc_item(
            "acc_prism_barrier_tower_shield",
            "Đại Khiên Vòm Lăng Kính Thánh Đường",
            "Phụ kiện Phòng Thủ Kỹ Sư: +17 Giáp, +96 Máu, Giảm 8% Sát thương nhận & Phản đòn 46% từ bức tường vòm bạch ngọc nẹp trụ vàng tỏa khe quang khiên xanh lam!",
            {"defense": 17, "bonus_hp": 96, "dmg_reduction": 0.08, "thorns_pct": 0.46},
            GLOW_CYAN,
            "shield_acc", {"shape": "aegis", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "granite_slate"},
            EMI_AEGIS_CYAN, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_prism_barrier_tower_shield,
        ),
        _acc_item(
            "acc_templar_rivet_pauldron",
            "Giáp Vai Đinh Tán Thánh Kỵ Sĩ",
            "Phụ kiện Kỹ Sư: +15 Giáp, +100 Máu, hồi +5.2 Máu/giây & Giảm 6% Sát thương nhận với ba tầng giáp vai bạch ngọc nẹp vàng đính chuỗi ngọc mặt trời hộ thể!",
            {"defense": 15, "bonus_hp": 100, "hp_regen": 5.2, "dmg_reduction": 0.06},
            GLOW_GOLD,
            "shield_acc", {"shape": "heater"},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "iron"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_templar_rivet_pauldron,
        ),
        _acc_item(
            "acc_aegis_cuff_bracer",
            "Vòng Cổ Tay Chữ C Quang Khiên",
            "Phụ kiện Kỹ Sư: +22% Sát thương, Hút 4 Máu, +19% Tốc đánh & hồi +3.8 Máu/giây với vòng cổ tay bạch ngọc hở miệng chữ C nẹp vàng gắn cụm tinh thể quang khiên xanh lam!",
            {"dmg_bonus": 0.22, "lifesteal": 4, "haste_bonus": 0.19, "hp_regen": 3.8},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            EMI_AEGIS_CYAN, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_aegis_cuff_bracer,
        ),
        _acc_item(
            "acc_halo_capacitor_pack",
            "Bộ Tụ Quang Hào Quang Ba Trụ",
            "Phụ kiện Kỹ Sư: +105 Mana tối đa, +12.5 Mana/giây Hồi Mana, -26% Hao Mana & +15% Tốc đánh từ khung nguồn bạch ngọc ôm ba ống tụ điện lam ngọc rực rỡ!",
            {"bonus_mana": 105, "mp_regen": 12.5, "mana_discount": 0.26, "haste_bonus": 0.15},
            GLOW_SAPPHIRE,
            "emblem_ring", {"form": "medallion"},
            {1: "silver", 2: "gold", 3: "potion_sapphire", 4: "chrono_navy"},
            EMI_SAPPHIRE_PRISM, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_halo_capacitor_pack,
        ),
        _acc_item(
            "acc_cathedral_caliper_emblem",
            "Thước Kẹp Đo Quang Thánh Đường",
            "Phụ kiện Kỹ Sư: +22% Chí mạng, +46% Sức đào khoáng sản, +20% Sát thương & +10 Giáp từ đôi hàm kẹp bạc mạ vàng ôm trọn viên tinh thể ánh dương chuẩn xác!",
            {"crit_bonus": 0.22, "mine_bonus": 0.46, "dmg_bonus": 0.20, "defense": 10},
            GLOW_GOLD,
            "emblem_ring", {"form": "medallion"},
            {1: "silver", 2: "gold", 3: "gold_core", 4: "iron"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_cathedral_caliper_emblem,
        ),
        _acc_item(
            "acc_sanctuary_anchor_boots",
            "Ủng Móng Sắt Công Trình Thánh Đường",
            "Phụ kiện Kỹ Sư: +31% Tốc chạy, -27% Hồi lướt, +44% Sức đào khoáng sản & +12 Giáp với đế đinh neo cẩm thạch cùng trụ đẩy hổ phách phía sau gót!",
            {"move_bonus": 0.31, "dash_cdr": 0.27, "mine_bonus": 0.44, "defense": 12},
            GLOW_AMBER,
            "emblem_ring", {"form": "boot"},
            {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            EMI_SERAPH_AMBER, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_sanctuary_anchor_boots,
        ),

        # ======================================================================
        # 15 MULTI-CLASS SANCTUARY ACCESSORIES & TIER-4 FLAGSHIP WINGS (#52 .. #66)
        # Covers ALL 10 non-Engineer classes (melee, ranger, mage, summoner,
        # rogue, paladin, bard, alchemist, reaper, chronomancer)
        # + 3 Universal Mobility / Bulwark / Auto-Mana + 2x Tier-4 Flagship Wings!
        # ======================================================================
        _acc_item(
            "acc_crusader_flanged_vambrace",
            "Hộ Uyển Ngạnh Vàng Thập Tự Quân",
            "Phụ kiện Chiến Binh: +25% Sát thương, Hút 5 Máu cận chiến, +18% Tốc đánh & +12 Giáp với hộ uyển thép đỏ dựng bốn mũi ngạnh vàng ôm viên hồng ngọc phán xét!",
            {"dmg_bonus": 0.25, "lifesteal": 5, "haste_bonus": 0.18, "defense": 12},
            GLOW_RUBY,
            "emblem_ring", {"form": "medallion"},
            {1: "crimson_metal", 2: "gold", 3: "crimson_core", 4: "dark_steel"},
            EMI_CRUSADER_RUBY, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_crusader_flanged_vambrace,
        ),
        _acc_item(
            "acc_seraph_prism_quiver",
            "Ống Tên Lăng Kính Thiên Sứ",
            "Phụ kiện Xạ Thủ: +26% Chí mạng, +22% Sát thương tầm xa & +18% Tốc chạy chứa bốn mũi tên pha lê quang tử xanh lam xuyên phá mọi phòng tuyến!",
            {"crit_bonus": 0.26, "dmg_bonus": 0.22, "move_bonus": 0.18},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "leather_warm", 5: "paladin_ivory"},
            EMI_AEGIS_CYAN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_seraph_prism_quiver,
        ),
        _acc_item(
            "acc_rosette_stained_medallion",
            "Huy Chương Hoa Hồng Kính Màu",
            "Phụ kiện Pháp Sư: +105 Mana tối đa, -27% Hao Mana, +12.5 Mana/giây Hồi Mana & +20% Sát thương phép với tám cánh vàng gô-tích ôm khối thạch anh tím rực rỡ!",
            {"bonus_mana": 105, "mana_discount": 0.27, "mp_regen": 12.5, "dmg_bonus": 0.20},
            GLOW_VIOLET,
            "emblem_ring", {"form": "medallion"},
            {1: "paladin_ivory", 2: "gold", 3: "void_core", 4: "royal_velvet"},
            EMI_ARCHON_VIOLET, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_rosette_stained_medallion,
        ),
        _acc_item(
            "acc_sacred_mantle_clasp",
            "Khóa Áo Choàng Thánh Đàn Thiên Sứ",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +24% Sát thương triệu hồi & +10.5 Mana/giây Hồi Mana với cổ áo lụa xanh thiên thanh cài dây xích vàng nối đôi ngọc bích!",
            {"summon_slots": 2, "dmg_bonus": 0.24, "mp_regen": 10.5},
            GLOW_TEAL,
            "emblem_ring", {"form": "medallion"},
            {1: "starlight_blue", 2: "gold", 3: "soul_teal", 4: "silver", 5: "paladin_ivory"},
            EMI_HALO_TEAL, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_sacred_mantle_clasp,
        ),
        _acc_item(
            "acc_inquisitor_cross_pin",
            "Huy Hiệu Tứ Kiếm Kiểm Giáo Sư",
            "Phụ kiện Sát Thủ: +24% Chí mạng, -34% Hồi lướt & +24% Tốc chạy với bốn lưỡi đoản kiếm bạc uốn xoáy quanh viên lam ngọc sắc lạnh!",
            {"crit_bonus": 0.24, "dash_cdr": 0.34, "move_bonus": 0.24},
            GLOW_SAPPHIRE,
            "emblem_ring", {"form": "medallion"},
            {1: "rogue_indigo", 2: "silver", 3: "potion_sapphire", 4: "obsidian"},
            EMI_SAPPHIRE_PRISM, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_inquisitor_cross_pin,
        ),
        _acc_item(
            "acc_luxion_bulwark_crest",
            "Đại Khiên Huy Hiệu Thánh Kỵ Sĩ Luxion",
            "Phụ kiện Thánh Kỵ Sĩ: +17 Giáp, +96 Máu, Phản đòn 56% & Giảm 8% Sát thương nhận dưới dấu thập vàng thái dương che chở Thánh Kỵ Sĩ nơi tuyến đầu thánh chiến!",
            {"defense": 17, "bonus_hp": 96, "thorns_pct": 0.56, "dmg_reduction": 0.08},
            GLOW_GOLD,
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_luxion_bulwark_crest,
        ),
        _acc_item(
            "acc_choir_lyre_brooch",
            "Trâm Đàn Lyre Hợp Xướng Thánh Đường",
            "Phụ kiện Nhạc Sư: +25% Tốc đánh, +22% Sát thương, +21% Tốc chạy & hồi +4.4 Máu/giây với khung đàn vàng hồng căng bốn dây pha lê hồng cộng hưởng thánh ca!",
            {"haste_bonus": 0.25, "dmg_bonus": 0.22, "move_bonus": 0.21, "hp_regen": 4.4},
            GLOW_ROSE,
            "emblem_ring", {"form": "medallion"},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_CHOIR_ROSE, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_choir_lyre_brooch,
        ),
        _acc_item(
            "acc_sanctum_elixir_holster",
            "Giá Đeo Lọ Linh Dược Thánh Đường",
            "Phụ kiện Giả Kim Sư: +56% Hiệu lực Bình Thuốc, hồi +5.8 Máu/giây, +21% Sát thương & +16% Tốc đánh với giá da đeo hông kẹp bốn lọ tinh chất thanh tẩy xanh lục!",
            {"potion_boost": 0.56, "hp_regen": 5.8, "dmg_bonus": 0.21, "haste_bonus": 0.16},
            GLOW_LIME,
            "emblem_ring", {"form": "medallion"},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_warm"},
            EMI_ELIXIR_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_sanctum_elixir_holster,
        ),
        _acc_item(
            "acc_luxion_templar_signet",
            "Nhẫn Ấn Phán Xét Thánh Kỵ Sĩ",
            "Phụ kiện Tử Thần: +25% Sát thương, +21% Chí mạng, Hút 5 Máu & +17% Tốc đánh với chiếc nhẫn ấn vàng bạch ngọc dựng đôi móng cánh ôm viên thạch anh tím phán quyết!",
            {"dmg_bonus": 0.25, "crit_bonus": 0.21, "lifesteal": 5, "haste_bonus": 0.17},
            GLOW_VIOLET,
            "emblem_ring", {"form": "ring"},
            {1: "paladin_ivory", 2: "gold", 3: "void_core", 4: "dark_steel"},
            EMI_ARCHON_VIOLET, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_luxion_templar_signet,
        ),
        _acc_item(
            "acc_meridian_sundial_brooch",
            "Trâm Nhật Quỹ Bát Giác Thánh Đường",
            "Phụ kiện Thời Không: +24% Tốc đánh, -24% Hao Mana, -31% Hồi lướt & +90 Mana tối đa với mặt nhật quỹ bát giác dựng kim vàng cùng sáu tinh thể hổ phách!",
            {"haste_bonus": 0.24, "mana_discount": 0.24, "dash_cdr": 0.31, "bonus_mana": 90},
            GLOW_AMBER,
            "emblem_ring", {"form": "medallion"},
            {1: "chrono_navy", 2: "solar_gold", 3: "flame_core", 4: "paladin_ivory"},
            EMI_SERAPH_AMBER, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_meridian_sundial_brooch,
        ),
        _acc_item(
            "acc_gilded_rowel_spurs",
            "Đôi Cựa Sao Vàng Kỵ Sĩ Thánh Đường",
            "Phụ kiện Cơ Động: +31% Tốc chạy, -32% Hồi lướt, +11 Giáp & húc văng kẻ địch bằng bánh sao sáu cánh phóng luồng đẩy hổ phách gây 70 Sát thương xung kích!",
            {"move_bonus": 0.31, "dash_cdr": 0.32, "dash_bash": 70, "defense": 11},
            GLOW_AMBER,
            "emblem_ring", {"form": "boot"},
            {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "leather_warm"},
            EMI_SERAPH_AMBER, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_gilded_rowel_spurs,
        ),
        _acc_item(
            "acc_sanctuary_round_targe",
            "Khiên Tròn Mười Hai Cạnh Thánh Đường",
            "Phụ kiện Hộ Vệ: +16 Giáp, +86 Máu, Phản đòn 50% & hồi +4.8 Máu/giây từ tấm khiên bạc viền vàng đinh tán nạm cụm ngọc lục bảo giữa tâm!",
            {"defense": 16, "bonus_hp": 86, "thorns_pct": 0.50, "hp_regen": 4.8},
            GLOW_EMERALD,
            "shield_acc", {"shape": "heater", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "gold", 3: "emerald", 4: "iron"},
            EMI_SANCTUM_EMERALD, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_sanctuary_round_targe,
        ),
        _acc_item(
            "acc_aegis_mana_siphon_drum",
            "Ống Nén Quang Lực Hai Van Thánh Đường",
            "Phụ kiện Pháp Lực: +105 Mana tối đa, -26% Hao Mana, +11.0 Mana/giây Hồi Mana & Tự động uống Bình Mana từ bình nén ngang hai van vàng chứa linh dịch lam ngọc!",
            {"bonus_mana": 105, "auto_mana": 1, "mana_discount": 0.26, "mp_regen": 11.0},
            GLOW_SAPPHIRE,
            "emblem_ring", {"form": "medallion"},
            {1: "paladin_ivory", 2: "brass", 3: "potion_sapphire", 4: "chrono_navy"},
            EMI_SAPPHIRE_PRISM, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_aegis_mana_siphon_drum,
        ),
        _acc_item(
            "acc_templar_aegis_thruster_wings",
            "Đôi Cánh Phản Lực Quang Khiên Thánh Kỵ Sĩ",
            "Phụ kiện Bay Tối Thượng (Bậc 4 Thánh Đường): Đôi cánh khung giáp bạch ngọc lắp sáu ống đẩy đồng vàng phụt luồng phản lực thái dương rực sáng, Nhảy Đôi, +46% Tốc chạy, +21% Tốc đánh, +21% Sát thương & -28% Hồi lướt!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.46, "haste_bonus": 0.21, "dmg_bonus": 0.21, "dash_cdr": 0.28},
            GLOW_AMBER,
            "wings", {"jetpack": False, "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "dark_steel"},
            EMI_SERAPH_AMBER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_templar_aegis_thruster_wings,
        ),
        _acc_item(
            "acc_luxion_archangel_wings",
            "Đôi Cánh Đại Thiên Sứ Quang Minh Luxion",
            "Phụ kiện Bay Tối Thượng (Bậc 4 Thánh Đường): Đôi cánh đại thiên sứ năm tầng phiến giáp bạch ngọc và vàng ròng vươn cao nạm các tinh thể ánh dương rực rỡ nơi khớp cánh, Nhảy Đôi, +48% Tốc chạy, +23% Sát thương, +21% Chí mạng & -29% Hồi lướt!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.48, "dmg_bonus": 0.23, "crit_bonus": 0.21, "dash_cdr": 0.29},
            GLOW_GOLD,
            "wings", {"jetpack": False, "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "dark_steel", 5: "silver"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_luxion_archangel_wings,
        ),
    ]

    # ==========================================================================
    # 66 UNIQUE 4-INGREDIENT CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS)
    # 66/66 unique (station, frozenset(ing.keys())) signatures · ZERO collisions
    # Ingredients STRICTLY: 3 of the 8 Batch 12 shared materials + 66 DISTINCT,
    # slot-specific purely 7-leaf base-reachable non-boss-locked materials
    # verified transitively in `data/gamedata_compiled.json`!
    # Batch 12 shared materials:
    #   mat_sanctified_ivory_ingot, mat_cathedral_prism_pane,
    #   mat_seraph_halo_coil, mat_templar_gold_rivets,
    #   mat_aegis_field_capacitor, mat_sacred_silk_banner,
    #   mat_radiant_marble_slab, mat_solar_cathedral_lens
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_aegis_cathedral
        _recipe("helm_engineer_aegis_cathedral", "station_furnace", {"mat_sanctified_ivory_ingot": 4, "mat_solar_cathedral_lens": 3, "mat_cathedral_prism_pane": 3, "mat_prism_lens": 2}),
        _recipe("chest_engineer_aegis_cathedral", "station_furnace", {"mat_sanctified_ivory_ingot": 6, "mat_aegis_field_capacitor": 4, "mat_templar_gold_rivets": 3, "mat_boiler_plate": 3}),
        _recipe("greaves_engineer_aegis_cathedral", "station_furnace", {"mat_sanctified_ivory_ingot": 5, "mat_seraph_halo_coil": 3, "mat_templar_gold_rivets": 3, "mat_aether_ballast_valve": 2}),

        # Set 02: engineer_seraph_halo
        _recipe("helm_engineer_seraph_halo", "station_workbench", {"mat_seraph_halo_coil": 4, "mat_cathedral_prism_pane": 3, "mat_solar_cathedral_lens": 3, "mat_boreal_lens": 2}),
        _recipe("chest_engineer_seraph_halo", "station_workbench", {"mat_seraph_halo_coil": 6, "mat_sanctified_ivory_ingot": 5, "mat_aegis_field_capacitor": 4, "mat_pressure_hull_plate": 3}),
        _recipe("greaves_engineer_seraph_halo", "station_workbench", {"mat_seraph_halo_coil": 4, "mat_templar_gold_rivets": 4, "mat_sacred_silk_banner": 3, "mat_frost_piston": 3}),

        # Set 03: engineer_judgment_prism
        _recipe("helm_engineer_judgment_prism", "station_altar", {"mat_sanctified_ivory_ingot": 5, "mat_solar_cathedral_lens": 4, "mat_radiant_marble_slab": 3, "mat_deepsea_lens": 2}),
        _recipe("chest_engineer_judgment_prism", "station_altar", {"mat_sanctified_ivory_ingot": 6, "mat_radiant_marble_slab": 5, "mat_aegis_field_capacitor": 4, "mat_faraday_mesh": 3}),
        _recipe("greaves_engineer_judgment_prism", "station_altar", {"mat_sanctified_ivory_ingot": 5, "mat_seraph_halo_coil": 4, "mat_templar_gold_rivets": 3, "mat_servo_motor": 3}),

        # Set 04: luxion_aegis_paladin (FLAGSHIP)
        _recipe("helm_luxion_aegis_paladin", "station_altar", {"mat_sanctified_ivory_ingot": 6, "mat_radiant_marble_slab": 4, "mat_cathedral_prism_pane": 4, "mat_horizon_glass_optic": 2}),
        _recipe("chest_luxion_aegis_paladin", "station_altar", {"mat_sanctified_ivory_ingot": 7, "mat_radiant_marble_slab": 5, "mat_templar_gold_rivets": 5, "mat_storm_rivet_plate": 4}),
        _recipe("greaves_luxion_aegis_paladin", "station_altar", {"mat_sanctified_ivory_ingot": 5, "mat_templar_gold_rivets": 4, "mat_seraph_halo_coil": 4, "mat_hydro_piston": 3}),

        # Set 05: crusader_bastion_melee
        _recipe("helm_crusader_bastion_melee", "station_furnace", {"mat_sanctified_ivory_ingot": 5, "mat_radiant_marble_slab": 4, "mat_templar_gold_rivets": 3, "mat_nebula_spectro_lens": 2}),
        _recipe("chest_crusader_bastion_melee", "station_furnace", {"mat_sanctified_ivory_ingot": 7, "mat_radiant_marble_slab": 5, "mat_templar_gold_rivets": 4, "mat_glacial_plate": 4}),
        _recipe("greaves_crusader_bastion_melee", "station_furnace", {"mat_sanctified_ivory_ingot": 5, "mat_radiant_marble_slab": 4, "mat_seraph_halo_coil": 3, "mat_clockwork_spring": 3}),

        # Set 06: sanctuary_arbalest_ranger
        _recipe("helm_sanctuary_arbalest_ranger", "station_workbench", {"mat_sacred_silk_banner": 4, "mat_solar_cathedral_lens": 3, "mat_cathedral_prism_pane": 3, "mat_abyssal_porthole": 2}),
        _recipe("chest_sanctuary_arbalest_ranger", "station_workbench", {"mat_sacred_silk_banner": 5, "mat_sanctified_ivory_ingot": 5, "mat_templar_gold_rivets": 3, "mat_bulkhead_rib_frame": 3}),
        _recipe("greaves_sanctuary_arbalest_ranger", "station_workbench", {"mat_sacred_silk_banner": 4, "mat_templar_gold_rivets": 3, "mat_seraph_halo_coil": 3, "mat_superconductor_ring": 2}),

        # Set 07: stainedglass_archon_mage
        _recipe("helm_stainedglass_archon_mage", "station_altar", {"mat_sacred_silk_banner": 4, "mat_cathedral_prism_pane": 4, "mat_aegis_field_capacitor": 3, "mat_cosmic_prism_crystal": 2}),
        _recipe("chest_stainedglass_archon_mage", "station_altar", {"mat_sacred_silk_banner": 6, "mat_cathedral_prism_pane": 4, "mat_aegis_field_capacitor": 4, "mat_nebula_velvet_ribbon": 4}),
        _recipe("greaves_stainedglass_archon_mage", "station_altar", {"mat_sacred_silk_banner": 4, "mat_cathedral_prism_pane": 3, "mat_solar_cathedral_lens": 3, "mat_nautilus_servo": 2}),

        # Set 08: seraph_choir_summoner
        _recipe("helm_seraph_choir_summoner", "station_altar", {"mat_sanctified_ivory_ingot": 4, "mat_cathedral_prism_pane": 4, "mat_aegis_field_capacitor": 3, "mat_boreal_prism_core": 2}),
        _recipe("chest_seraph_choir_summoner", "station_altar", {"mat_sanctified_ivory_ingot": 6, "mat_aegis_field_capacitor": 4, "mat_sacred_silk_banner": 4, "mat_aether_capacitor": 3}),
        _recipe("greaves_seraph_choir_summoner", "station_altar", {"mat_sanctified_ivory_ingot": 4, "mat_cathedral_prism_pane": 4, "mat_sacred_silk_banner": 3, "mat_flywheel_disc": 3}),

        # Set 09: templar_veiled_rogue
        _recipe("helm_templar_veiled_rogue", "station_workbench", {"mat_sacred_silk_banner": 4, "mat_solar_cathedral_lens": 3, "mat_radiant_marble_slab": 3, "mat_spectral_quartz_diode": 2}),
        _recipe("chest_templar_veiled_rogue", "station_workbench", {"mat_sacred_silk_banner": 5, "mat_radiant_marble_slab": 4, "mat_templar_gold_rivets": 4, "mat_glacial_bulkhead": 2}),
        _recipe("greaves_templar_veiled_rogue", "station_workbench", {"mat_sacred_silk_banner": 4, "mat_radiant_marble_slab": 3, "mat_seraph_halo_coil": 3, "mat_ballast_valve": 3}),

        # Set 10: cathedral_hymn_bard
        _recipe("helm_cathedral_hymn_bard", "station_workbench", {"mat_sacred_silk_banner": 4, "mat_cathedral_prism_pane": 4, "mat_solar_cathedral_lens": 3, "mat_cyber_sensor": 2}),
        _recipe("chest_cathedral_hymn_bard", "station_workbench", {"mat_sacred_silk_banner": 5, "mat_seraph_halo_coil": 4, "mat_aegis_field_capacitor": 3, "mat_aurora_fiber": 4}),
        _recipe("greaves_cathedral_hymn_bard", "station_workbench", {"mat_sacred_silk_banner": 4, "mat_templar_gold_rivets": 3, "mat_cathedral_prism_pane": 3, "mat_coolant_valve": 2}),

        # Set 11: sanctum_apoth_alchemist
        _recipe("helm_sanctum_apoth_alchemist", "station_workbench", {"mat_aegis_field_capacitor": 4, "mat_solar_cathedral_lens": 3, "mat_cathedral_prism_pane": 3, "mat_pressure_regulator": 2}),
        _recipe("chest_sanctum_apoth_alchemist", "station_workbench", {"mat_aegis_field_capacitor": 5, "mat_sacred_silk_banner": 4, "mat_seraph_halo_coil": 4, "mat_cryo_condenser": 2}),
        _recipe("greaves_sanctum_apoth_alchemist", "station_workbench", {"mat_aegis_field_capacitor": 4, "mat_cathedral_prism_pane": 4, "mat_templar_gold_rivets": 3, "mat_alchemical_valve": 2}),

        # Set 12: sundial_sentinel_chrono
        _recipe("helm_sundial_sentinel_chrono", "station_altar", {"mat_solar_cathedral_lens": 4, "mat_radiant_marble_slab": 4, "mat_aegis_field_capacitor": 3, "mat_sky_sextant_arc": 2}),
        _recipe("chest_sundial_sentinel_chrono", "station_altar", {"mat_solar_cathedral_lens": 5, "mat_radiant_marble_slab": 5, "mat_cathedral_prism_pane": 4, "mat_aether_coil_bus": 2}),
        _recipe("greaves_sundial_sentinel_chrono", "station_altar", {"mat_solar_cathedral_lens": 4, "mat_radiant_marble_slab": 4, "mat_seraph_halo_coil": 3, "mat_cryo_coil": 2}),

        # 15 Cathedral-Aegis Engineer Accessories + Tier-4 Wings
        _recipe("acc_solar_prism_goggles", "station_workbench", {"mat_sanctified_ivory_ingot": 4, "mat_solar_cathedral_lens": 4, "mat_cathedral_prism_pane": 3, "mat_cyber_circuit": 2}),
        _recipe("acc_aegis_projector_belt", "station_altar", {"mat_seraph_halo_coil": 5, "mat_sanctified_ivory_ingot": 4, "mat_templar_gold_rivets": 4, "mat_pressure_gauge": 3}),
        _recipe("acc_halo_coil_bandolier", "station_furnace", {"mat_aegis_field_capacitor": 5, "mat_templar_gold_rivets": 5, "mat_sanctified_ivory_ingot": 3, "mat_brass_gear": 4}),
        _recipe("acc_photonic_halo_jetpack", "station_altar", {"mat_seraph_halo_coil": 7, "mat_sanctified_ivory_ingot": 6, "mat_aegis_field_capacitor": 5, "mat_turbine_blade": 4}),
        _recipe("acc_stained_glass_seraph_wings", "station_altar", {"mat_sacred_silk_banner": 6, "mat_sanctified_ivory_ingot": 6, "mat_cathedral_prism_pane": 5, "mat_zephyr_rudder_fin": 3}),
        _recipe("acc_cathedral_pocket_compass", "station_workbench", {"mat_solar_cathedral_lens": 4, "mat_sanctified_ivory_ingot": 4, "mat_cathedral_prism_pane": 3, "mat_polar_stabilizer": 3}),
        _recipe("acc_ivory_knight_gauntlet", "station_furnace", {"mat_sanctified_ivory_ingot": 5, "mat_templar_gold_rivets": 4, "mat_cathedral_prism_pane": 3, "mat_skyship_brass_ingot": 4}),
        _recipe("acc_seraph_greave_spurs", "station_workbench", {"mat_seraph_halo_coil": 5, "mat_sanctified_ivory_ingot": 4, "mat_sacred_silk_banner": 4, "mat_copper_piping": 4}),
        _recipe("acc_maltese_kite_aegis", "station_furnace", {"mat_radiant_marble_slab": 5, "mat_sanctified_ivory_ingot": 5, "mat_templar_gold_rivets": 4, "mat_abyssal_ingot": 4}),
        _recipe("acc_prism_barrier_tower_shield", "station_altar", {"mat_radiant_marble_slab": 7, "mat_sanctified_ivory_ingot": 5, "mat_templar_gold_rivets": 4, "mat_cryo_ingot": 4}),
        _recipe("acc_templar_rivet_pauldron", "station_workbench", {"mat_templar_gold_rivets": 5, "mat_sanctified_ivory_ingot": 5, "mat_solar_cathedral_lens": 3, "mat_arc_coil": 3}),
        _recipe("acc_aegis_cuff_bracer", "station_furnace", {"mat_seraph_halo_coil": 5, "mat_cathedral_prism_pane": 4, "mat_templar_gold_rivets": 3, "mat_hv_capacitor": 3}),
        _recipe("acc_halo_capacitor_pack", "station_furnace", {"mat_aegis_field_capacitor": 5, "mat_radiant_marble_slab": 4, "mat_cathedral_prism_pane": 4, "mat_astral_capacitor_bank": 3}),
        _recipe("acc_cathedral_caliper_emblem", "station_workbench", {"mat_sanctified_ivory_ingot": 4, "mat_templar_gold_rivets": 4, "mat_solar_cathedral_lens": 3, "mat_solder_bar": 3}),
        _recipe("acc_sanctuary_anchor_boots", "station_furnace", {"mat_radiant_marble_slab": 5, "mat_templar_gold_rivets": 4, "mat_seraph_halo_coil": 4, "item_bar_iron": 6}),

        # 15 Multi-Class Sanctuary Accessories + Tier-4 Flagship Wings
        _recipe("acc_crusader_flanged_vambrace", "station_furnace", {"mat_sanctified_ivory_ingot": 5, "mat_radiant_marble_slab": 5, "mat_templar_gold_rivets": 3, "mat_tesla_ingot": 4}),
        _recipe("acc_seraph_prism_quiver", "station_workbench", {"mat_sacred_silk_banner": 5, "mat_cathedral_prism_pane": 4, "mat_sanctified_ivory_ingot": 4, "mat_neon_filament": 3}),
        _recipe("acc_rosette_stained_medallion", "station_altar", {"mat_cathedral_prism_pane": 5, "mat_aegis_field_capacitor": 4, "mat_sacred_silk_banner": 4, "item_crystal_aether": 5}),
        _recipe("acc_sacred_mantle_clasp", "station_altar", {"mat_sacred_silk_banner": 5, "mat_templar_gold_rivets": 4, "mat_solar_cathedral_lens": 4, "mat_storm_cloud_silk": 3}),
        _recipe("acc_inquisitor_cross_pin", "station_workbench", {"mat_radiant_marble_slab": 4, "mat_solar_cathedral_lens": 4, "mat_templar_gold_rivets": 4, "mat_dynamo_magnet": 3}),
        _recipe("acc_luxion_bulwark_crest", "station_altar", {"mat_sanctified_ivory_ingot": 6, "mat_radiant_marble_slab": 5, "mat_cathedral_prism_pane": 4, "mat_mag_core": 3}),
        _recipe("acc_choir_lyre_brooch", "station_workbench", {"mat_sacred_silk_banner": 4, "mat_seraph_halo_coil": 4, "mat_cathedral_prism_pane": 4, "mat_astral_lyre_string": 3}),
        _recipe("acc_sanctum_elixir_holster", "station_workbench", {"mat_aegis_field_capacitor": 4, "mat_cathedral_prism_pane": 4, "mat_sacred_silk_banner": 4, "mat_electrolyte_salt": 3}),
        _recipe("acc_luxion_templar_signet", "station_altar", {"mat_radiant_marble_slab": 5, "mat_cathedral_prism_pane": 5, "mat_aegis_field_capacitor": 4, "mat_silver_stake_alloy": 3}),
        _recipe("acc_meridian_sundial_brooch", "station_altar", {"mat_solar_cathedral_lens": 5, "mat_radiant_marble_slab": 4, "mat_seraph_halo_coil": 4, "mat_sky_barometer_coil": 3}),
        _recipe("acc_gilded_rowel_spurs", "station_furnace", {"mat_sanctified_ivory_ingot": 5, "mat_templar_gold_rivets": 4, "mat_seraph_halo_coil": 4, "mat_lightning_arrestor_rod": 3}),
        _recipe("acc_sanctuary_round_targe", "station_furnace", {"mat_radiant_marble_slab": 5, "mat_templar_gold_rivets": 5, "mat_cathedral_prism_pane": 4, "mat_gargoyle_basalt_plate": 3}),
        _recipe("acc_aegis_mana_siphon_drum", "station_altar", {"mat_cathedral_prism_pane": 5, "mat_aegis_field_capacitor": 5, "mat_seraph_halo_coil": 4, "mat_frost_capacitor": 3}),
        _recipe("acc_templar_aegis_thruster_wings", "station_altar", {"mat_radiant_marble_slab": 7, "mat_seraph_halo_coil": 6, "mat_templar_gold_rivets": 5, "mat_steam_valve": 4}),
        _recipe("acc_luxion_archangel_wings", "station_altar", {"mat_sanctified_ivory_ingot": 7, "mat_cathedral_prism_pane": 6, "mat_aegis_field_capacitor": 6, "mat_zephyr_wind_turbine": 4}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
