"""Batch 10 Part B — Kỹ Sư Quang Phổ Tinh Vân, Nhạc Công & Pháp Sư Vũ Trụ:
Nebula Spectral Engineer Armors, Celestial Musician Regalia, Cosmic Archmage Vestments,
Astral Wings, Sonic Jetpacks & Starlight Equipment
(66 Unique Items · 66 Unique Recipes · 12 Complete 3-Piece Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 unique 4-ingredient crafting recipes using 8 Batch 10 materials + purely base-craftable non-boss items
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
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_HARLEQUIN,
    RELIEF_SCALES,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4, M5 = 1, 2, 3, 4, 5


# ==============================================================================
# ASTRAL CHESTPLATE & GREAVES ENHANCEMENT WRAPPERS
# Adds crisp lateral prism-diodes / star crystals (strictly M3 hardware, ZERO cloth!)
# so all 4 held bands (FRT/SIDE/TOP/LOW) maintain >= 20 selective HDR emissive pixels.
# ==============================================================================

def _make_astral_chest(params: dict[str, Any]) -> Callable[[ItemSculptBuilder, dict[str, int]], None]:
    p_copy = dict(params)
    cstyle = str(p_copy.get("chest_style", "plate"))

    def _build(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        sculpt_chestplate(sc, p_copy)
        # Lateral shoulder prism-diodes pushed outside pauldron shell (visible clearly on FRT/SIDE/TOP/LOW!)
        px_out = 15.0 if cstyle == "plate" else 14.4
        for sx in (-1.0, 1.0):
            sc.add_ring_torus(
                (sx * (px_out - 0.3), 18.6, 0.8), 2.5, 0.72, M2, 22,
                rot_mat=rot_y(sx * 90.0), n_seg=12, n_sides=6,
            )
            sc.add_faceted_gem((sx * (px_out + 0.5), 18.6, 0.8), (1.8, 2.4, 2.2), M3, 21, n_sides=6)
        # Proud front star-prism core so FRT/TOP/LOW glow richly without excess bloom
        if cstyle in ("plate", "cloak"):
            sc.add_faceted_gem((0.0, 15.4, 5.9), (2.9, 3.6, 2.1), M3, 23, n_sides=8)
        elif cstyle == "reactor":
            sc.add_faceted_gem((0.0, 14.5, 6.2), (3.2, 3.2, 2.2), M3, 23, n_sides=8)

    return _build


def _make_astral_greaves(params: dict[str, Any]) -> Callable[[ItemSculptBuilder, dict[str, int]], None]:
    p_copy = dict(params)
    gstyle = str(p_copy.get("greave_style", "default"))

    def _build(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        sculpt_greaves(sc, p_copy)
        # Lateral shin spectral crystal diodes + crisp front knee prism bezels (strictly M3 diodes!)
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
# 12 BESPOKE HIGH-CONTRAST ASTRAL / SPECTRAL / MAESTRO HELM SCULPTORS
# (ZERO GLOWING VELVET/RIBBONS/FEATHERS/WOOD IN M3 · 12 ICONIC SILHOUETTES)
# ==============================================================================

def _sculpt_nebula_spectrometer_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Spectrometer Engineer Dome Helm with triple-lens brow turret & twin dorsal prism antennas."""
    sc.sculpt_ellipsoid((0.0, 12.2, -0.2), (8.4, 8.0, 8.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 5.8, 2.2), (10.6, 3.8, 7.2), 0.85, M4, 2, top_scale=0.88)
    # Bolted silver spectral brow-rail housing 3 angled diffraction lenses (M3 lenses!)
    sc.add_beveled_box((0.0, 13.8, 6.8), (12.4, 4.8, 3.8), 0.75, M2, 3)
    for lx, lrad in ((-4.2, 2.15), (0.0, 2.55), (4.2, 2.15)):
        sc.add_ring_torus((lx, 13.8, 8.6), lrad, 0.75, M4, 4, n_seg=14, n_sides=6)
        sc.add_faceted_gem((lx, 13.8, 9.2), (lrad * 0.86, lrad * 0.86, 1.9), M3, 5, n_sides=8)
    # Twin stepped side wavelength calibration drums + glowing cyan side-readout diodes
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 7.8, 12.4, 0.2), (sx * 10.6, 12.4, 0.2), 2.8, 2.4, M2, 6, flat_caps=True)
        sc.add_faceted_gem((sx * 11.0, 12.4, 0.2), (1.7, 2.2, 2.2), M3, 7, n_sides=6)
        # Twin angled dorsal prism-antenna spires crowning the observatory helmet
        sc.sculpt_capsule((sx * 3.8, 18.6, -1.2), (sx * 6.8, 25.4, -1.6), 1.35, 0.95, M2, 8)
        sc.add_crystal_prism((sx * 6.8, 25.4, -1.6), (sx * 0.26, 0.96, -0.06), 4.2, 1.65, M3, 9, n_sides=6)
    sc.add_ring_torus((0.0, 17.6, -0.2), 7.8, 1.1, M2, 10, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)


def _sculpt_harmonic_headphone_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Acoustic Engineer Headphone-Crest Helm with oversized temple ear-cups & glowing equalizer bars."""
    sc.sculpt_ellipsoid((0.0, 11.8, 0.0), (8.0, 7.6, 8.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.0, 0.0), 7.4, 7.8, M4, 2, flat_caps=True)
    # Twin arched rose-gold studio headband bridges spanning dramatically over the helmet dome
    for bz in (-2.2, 2.2):
        band = [(-9.4, 12.6, bz), (-7.8, 19.8, bz), (0.0, 23.8, bz), (7.8, 19.8, bz), (9.4, 12.6, bz)]
        sc.add_spline_tube(band, [1.5, 1.75, 1.95, 1.75, 1.5], [1.15, 1.35, 1.5, 1.35, 1.15], M2, 3, n_rings=20, n_sides=8)
    # Oversized acoustic studio headphone ear-cups on left & right temples with vertical glowing M3 equalizer bars!
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 9.0, 12.4, 0.0), (3.0, 5.4, 5.2), M4, 4)
        sc.add_ring_torus((sx * 10.6, 12.4, 0.0), 4.4, 1.15, M2, 5, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
        for bi, (dz, bh) in enumerate([(-2.0, 2.8), (0.0, 4.4), (2.0, 3.2)]):
            sc.sculpt_capsule((sx * 11.4, 12.4 - bh * 0.5, dz), (sx * 11.4, 12.4 + bh * 0.5, dz), 0.95, 0.95, M3, 6 + bi)
    # Wide front acoustic waveform visor bar + top frequency diode crystal
    sc.add_beveled_box((0.0, 12.6, 6.8), (11.6, 4.4, 3.0), 0.75, M4, 9)
    sc.sculpt_capsule((-4.8, 12.6, 8.2), (4.8, 12.6, 8.2), 1.6, 1.6, M3, 10)
    sc.add_faceted_gem((0.0, 24.4, 0.0), (2.6, 2.4, 2.6), M3, 11, n_sides=8)


def _sculpt_observatory_lens_visor_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Starlight Observatory Dome Helm with slotted telescope crest & proud forward star-lens."""
    sc.sculpt_ellipsoid((0.0, 11.8, -0.4), (8.4, 7.8, 8.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 5.8, 2.6), (10.8, 4.2, 7.6), 0.9, M4, 2, top_scale=0.88)
    # Slotted gilded observatory dome arch crowning the skull + tilted refractor tube crest!
    sc.add_ring_torus((0.0, 16.8, -0.2), 8.5, 1.3, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        rib = [(sx * 3.8, 17.0, -5.2), (sx * 3.6, 23.6, -1.0), (sx * 3.8, 18.6, 5.6)]
        sc.add_spline_tube(rib, [1.6, 2.0, 1.6], [1.2, 1.5, 1.2], M2, 4, n_rings=16, n_sides=8)
        # Twin flanking temple star-prism beacon housings (visible from SIDE & TOP!)
        sc.add_beveled_box((sx * 8.8, 12.6, 0.8), (2.8, 4.6, 4.8), 0.6, M2, 5)
        sc.add_faceted_gem((sx * 10.2, 12.6, 1.2), (1.7, 2.3, 2.0), M3, 6, n_sides=6)
    # Extended forward golden telescope-lens barrel emerging through the dome slot!
    sc.sculpt_capsule((0.0, 19.6, -1.6), (0.0, 23.4, 7.4), 3.1, 3.6, M2, 7, flat_caps=True)
    sc.add_ring_torus((0.0, 23.4, 7.4), 3.8, 0.95, M4, 8, rot_mat=rot_x(-22.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 8.6), (3.0, 3.0, 2.2), M3, 9, n_sides=8)
    # Curved panoramic starlight-gold visor slit across the face
    sc.sculpt_capsule((-5.0, 12.2, 7.8), (5.0, 12.2, 7.8), 1.6, 1.6, M3, 10)


def _sculpt_constellation_knight_greathelm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Constellation Knight Greathelm with 5-point solar-star crown fin, heavy bevor & cruciform nova visor."""
    sc.sculpt_ellipsoid((0.0, 12.4, 0.0), (8.6, 8.4, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 6.2, 3.4), (11.6, 4.8, 7.8), 1.0, M4, 2, top_scale=0.84)
    # Sweeping gilded 5-point radial constellation star-crown crest spanning left-to-right!
    sc.add_ring_torus((0.0, 17.6, 0.4), 8.2, 1.35, M2, 3, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    for si, (ang_deg, slen) in enumerate([(-64.0, 7.2), (-32.0, 8.6), (0.0, 10.2), (32.0, 8.6), (64.0, 7.2)]):
        ar = math.radians(ang_deg)
        dx, dy = math.sin(ar), math.cos(ar)
        sc.add_crystal_prism((dx * 5.6, 17.8 + dy * 1.4, 1.2), (dx, dy, 0.08), slen, 1.85 if si == 2 else 1.45, M2, 4 + si, n_sides=4)
    # Central blazing nova star crystal + cruciform nova visor + temple star-vents (M3!)
    sc.add_faceted_gem((0.0, 19.6, 5.4), (2.9, 3.4, 2.1), M3, 9, n_sides=8)
    sc.sculpt_capsule((-5.2, 12.8, 8.0), (5.2, 12.8, 8.0), 1.55, 1.55, M3, 10)
    sc.sculpt_capsule((0.0, 8.6, 8.2), (0.0, 13.8, 8.2), 1.35, 1.35, M3, 11)
    for sx in (-1.0, 1.0):
        sc.add_faceted_gem((sx * 8.6, 12.4, 1.2), (1.7, 2.4, 2.0), M3, 12, n_sides=6)


def _sculpt_quasar_rangefinder_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Asymmetric Quasar Marksman Hooded Helm with extended prism rangefinder barrel & laser-sight fin."""
    # Non-emissive cosmic teal sniper hood & swept cowl (strictly M1/M4, ZERO M3 cloth!)
    sc.sculpt_ellipsoid((0.0, 12.2, -0.6), (8.2, 7.8, 8.6), M1, 1, relief=RELIEF_BROCADE)
    cowl = [(0.0, 16.4, -2.0), (0.0, 20.4, -6.2), (0.0, 22.8, -10.2)]
    sc.add_spline_tube(cowl, [5.4, 3.6, 1.3], [5.0, 3.2, 1.1], M1, 2, n_rings=14, n_sides=8, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 6.4, 2.4), (10.2, 4.4, 6.8), 0.9, M4, 3, top_scale=0.86)
    # Right-side extended silver telescopic prism rangefinder barrel jutting forward + glowing cyan lens!
    sc.sculpt_capsule((4.4, 13.6, 4.2), (4.4, 13.6, 10.8), 2.75, 3.1, M2, 4, flat_caps=True)
    sc.add_ring_torus((4.4, 13.6, 10.6), 3.3, 0.85, M4, 5, n_seg=16, n_sides=6)
    sc.add_faceted_gem((4.4, 13.6, 11.4), (2.6, 2.6, 2.1), M3, 6, n_sides=8)
    # Left cheek swept aerodynamic sighting fin + glowing optical side sensor & left eye slit
    fin = [(-7.4, 13.4, 1.6), (-10.8, 17.6, -1.6), (-9.6, 23.4, -3.4)]
    sc.add_spline_tube(fin, [1.85, 2.0, 0.95], [1.2, 1.3, 0.65], M2, 7, n_rings=12, n_sides=6)
    sc.add_faceted_gem((-9.4, 14.8, 0.8), (1.8, 2.4, 1.8), M3, 8, n_sides=6)
    sc.sculpt_capsule((-5.4, 13.4, 7.6), (-1.4, 13.4, 7.8), 1.45, 1.45, M3, 9)
    sc.add_faceted_gem((0.0, 18.2, 6.0), (2.0, 2.6, 1.7), M3, 10, n_sides=6)


def _sculpt_nebula_archmage_hood_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nebula Archmage Layered Velvet Hood (strictly M1/M4 non-emissive!) with 3 proud violet star crystals."""
    sc.sculpt_ellipsoid((0.0, 11.6, -0.4), (8.2, 7.8, 8.2), M1, 1, relief=RELIEF_BROCADE)
    hood_tip = [(0.0, 16.2, -1.2), (0.0, 21.6, -3.8), (0.0, 26.8, -6.8), (0.0, 27.6, -9.8)]
    sc.add_spline_tube(hood_tip, [6.2, 4.4, 2.3, 0.95], [5.8, 4.0, 2.1, 0.85], M1, 2, n_rings=16, n_sides=10, relief=RELIEF_BROCADE)
    # Crisp ivory hood lining trim framing face (high contrast against void_purple velvet, ZERO M3 cloth!)
    sc.add_ring_torus((0.0, 12.0, 4.6), 6.9, 1.6, M4, 3, rot_mat=rot_x(12.0), n_seg=18, n_sides=8)
    # Crescent gilded star-diadem clamping 3 faceted astral-violet nebula crystals (front + flanking temples!)
    diadem = [(-9.0, 14.6, 0.6), (-6.2, 18.2, 4.2), (0.0, 19.6, 6.2), (6.2, 18.2, 4.2), (9.0, 14.6, 0.6)]
    sc.add_spline_tube(diadem, [1.45, 1.75, 2.0, 1.75, 1.45], [1.15, 1.4, 1.6, 1.4, 1.15], M2, 4, n_rings=18, n_sides=8)
    sc.add_crystal_prism((0.0, 19.2, 6.0), (0.0, 0.94, 0.34), 7.6, 2.4, M3, 5, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 7.8, 15.6, 1.6), (sx * 0.45, 0.88, 0.14), 6.2, 1.9, M3, 6, n_sides=6)
        sc.sculpt_ellipsoid((sx * 2.9, 12.2, 7.6), (2.05, 1.4, 1.5), M3, 7)


def _sculpt_prismatic_crystal_tiara_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Star-Choir Prismatic Crystal Tiara Helm with radiating 5-crystal fan crown & ivory acoustic ear-wings."""
    sc.sculpt_ellipsoid((0.0, 11.4, 0.0), (8.0, 7.4, 8.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 7.8, 0.0), 7.2, 7.6, M4, 2, flat_caps=True)
    # Ornate rose-gold tiara ring + 5 radiating crystal prism spires (3 glowing M3 star crystals + 2 M2 spires!)
    sc.add_ring_torus((0.0, 16.4, 0.2), 8.2, 1.35, M2, 3, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    for idx, (ang_deg, slen, is_emi) in enumerate([
        (-56.0, 7.0, True),
        (-28.0, 8.4, False),
        (0.0, 10.6, True),
        (28.0, 8.4, False),
        (56.0, 7.0, True),
    ]):
        ar = math.radians(ang_deg)
        dx, dy = math.sin(ar), math.cos(ar)
        sc.add_crystal_prism(
            (dx * 6.2, 16.8 + dy * 1.2, 2.2),
            (dx * 0.72, dy, 0.16),
            slen, 2.35 if idx == 2 else 1.85,
            M3 if is_emi else M2, 4 + idx, n_sides=6,
        )
    # Non-emissive sculpted ivory-white acoustic temple ear-wings (strictly M4, ZERO M3 feathers!)
    for sx in (-1.0, 1.0):
        ear_w = [(sx * 7.4, 13.4, 0.4), (sx * 11.4, 17.8, -1.8), (sx * 11.8, 22.8, -3.6)]
        sc.add_spline_tube(ear_w, [2.0, 2.1, 0.9], [1.2, 1.25, 0.55], M4, 9, n_rings=12, n_sides=8, relief=RELIEF_FEATHER_BARBS)
    sc.sculpt_capsule((-4.6, 11.8, 7.6), (4.6, 11.8, 7.6), 1.45, 1.45, M3, 10)


def _sculpt_eclipse_crescent_cowl_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Eclipse Sonata Rogue Cowl with swept silver crescent cheek blades & blazing crimson eclipse slits."""
    # Sleek obsidian-indigo stealth dome + swept cowl tail (strictly M1/M4 non-emissive!)
    sc.sculpt_ellipsoid((0.0, 12.2, -0.6), (7.8, 7.6, 8.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 6.2, 2.4), (9.8, 4.2, 6.6), 0.85, M4, 2, top_scale=0.84)
    # Twin dramatic crescent silver eclipse-blades framing the cheeks and rising high behind the temples!
    for sx in (-1.0, 1.0):
        crescent = [
            (sx * 4.4, 6.6, 6.2),
            (sx * 8.6, 12.4, 2.4),
            (sx * 10.4, 19.6, -1.2),
            (sx * 6.8, 26.2, -2.6),
        ]
        sc.add_spline_tube(crescent, [1.5, 2.15, 2.1, 0.85], [1.1, 1.45, 1.35, 0.55], M2, 3, n_rings=16, n_sides=8)
        # Glowing crimson phase-crystal tips & glowing angled assassin eye-slits (M3!)
        sc.add_faceted_gem((sx * 6.8, 26.6, -2.6), (1.8, 2.2, 1.8), M3, 4, n_sides=6)
        sc.sculpt_capsule((sx * 1.4, 12.4, 7.9), (sx * 5.2, 13.6, 7.2), 1.4, 1.2, M3, 5)
    # Central vertical silver nasal bridge + crimson eclipse brow diamond
    sc.add_beveled_box((0.0, 14.8, 7.4), (2.2, 7.4, 2.2), 0.45, M2, 6)
    sc.add_faceted_gem((0.0, 18.6, 6.8), (2.5, 3.1, 1.9), M3, 7, n_sides=6)


def _sculpt_celestial_paladin_greathelm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ivory & Gold Celestial Aegis Greathelm with Gothic star-fin crest, gilded wings & golden T-visor."""
    sc.sculpt_ellipsoid((0.0, 12.8, -0.2), (8.6, 8.4, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 6.8, 3.6), (11.6, 5.0, 7.4), 1.0, M4, 2, top_scale=0.86)
    # Upright Gothic cathedral star-fin ridge running front-to-back across the crown
    sc.add_beveled_box((0.0, 22.0, 0.2), (3.2, 8.6, 11.0), 0.75, M2, 3, top_scale=0.72)
    sc.add_faceted_gem((0.0, 22.8, 4.8), (2.7, 3.1, 2.1), M3, 4, n_sides=8)
    # Twin swept gilded sunburst temple wings (100% solid gilded metal M2, ZERO M3 feathers!)
    for sx in (-1.0, 1.0):
        gwing = [(sx * 7.2, 14.6, 0.6), (sx * 11.4, 19.6, -1.0), (sx * 11.8, 25.4, -2.6)]
        sc.add_spline_tube(gwing, [2.1, 2.2, 0.95], [1.25, 1.35, 0.6], M2, 5, n_rings=14, n_sides=8)
        sc.add_faceted_gem((sx * 8.6, 13.0, 2.2), (1.8, 2.2, 1.8), M3, 6, n_sides=6)
    # Blazing celestial gold T-visor
    sc.sculpt_capsule((-5.2, 13.2, 8.0), (5.2, 13.2, 8.0), 1.55, 1.55, M3, 7)
    sc.sculpt_capsule((0.0, 8.8, 8.2), (0.0, 13.6, 8.2), 1.35, 1.35, M3, 8)


def _sculpt_conductor_bicorne_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Grand Astral Conductor's Upturned Bicorne Hat (strictly non-emissive velvet!) with star-crystal crest."""
    # Inner dark-velvet skullcap & ivory collar rim (100% non-emissive M5/M4!)
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.8, 7.6), M5, 1, relief=RELIEF_HARLEQUIN)
    sc.add_ring_torus((0.0, 15.0, 0.0), 8.2, 1.35, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Iconic sweeping wide left-to-right upturned Maestro Conductor's Bicorne Fan Brim (M1 velvet + M4 ivory trim!)
    bicorne_front = [
        (-13.4, 16.4, 1.2), (-8.6, 22.8, 2.4), (0.0, 25.6, 2.8),
        (8.6, 22.8, 2.4), (13.4, 16.4, 1.2),
    ]
    sc.add_spline_tube(bicorne_front, [2.1, 3.6, 4.2, 3.6, 2.1], [1.6, 2.2, 2.5, 2.2, 1.6], M1, 3, n_rings=22, n_sides=8, relief=RELIEF_BROCADE)
    bicorne_rim = [
        (-13.6, 17.0, 1.8), (-8.6, 24.4, 3.0), (0.0, 27.2, 3.4),
        (8.6, 24.4, 3.0), (13.6, 17.0, 1.8),
    ]
    sc.add_spline_tube(bicorne_rim, [1.1, 1.45, 1.55, 1.45, 1.1], [1.0, 1.25, 1.35, 1.25, 1.0], M4, 4, n_rings=20, n_sides=8)
    # Rear upturned bicorne crown shell
    sc.sculpt_ellipsoid((0.0, 19.6, -2.6), (9.4, 5.2, 4.0), M5, 5, relief=RELIEF_BROCADE)
    # Proud front 4-point star-crystal crest brooch + flanking side star-diodes + luminous visor strip (ONLY M3!)
    sc.add_ring_torus((0.0, 20.8, 4.6), 3.6, 0.95, M2, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 20.8, 5.4), (2.9, 3.4, 2.2), M3, 7, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_faceted_gem((sx * 9.8, 16.2, 1.8), (1.9, 2.2, 1.9), M3, 8, n_sides=6)
    sc.sculpt_capsule((-4.6, 11.2, 7.4), (4.6, 11.2, 7.4), 1.4, 1.4, M3, 9)


def _sculpt_comet_distiller_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stardust Alchemist Dome Helm with twin temple glass comet-condenser bulbs & hexagonal spectrometer eyes."""
    sc.sculpt_ellipsoid((0.0, 12.2, -0.2), (8.2, 7.8, 8.2), M1, 1, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, 5.8, 2.2), (10.2, 4.2, 7.0), 0.9, M4, 2, top_scale=0.86)
    # Overhead arched brass distillation manifold connecting twin luminous comet-lime glass condenser bulbs!
    manifold = [(-9.4, 15.8, 0.2), (-6.8, 22.8, 0.0), (0.0, 25.2, 0.0), (6.8, 22.8, 0.0), (9.4, 15.8, 0.2)]
    sc.add_spline_tube(manifold, [1.35, 1.5, 1.65, 1.5, 1.35], [1.35, 1.5, 1.65, 1.5, 1.35], M2, 3, n_rings=20, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 9.4, 9.2, 0.4), (sx * 9.4, 15.4, 0.4), 2.55, 2.45, M3, 4, flat_caps=True)
        for ry in (9.6, 15.0):
            sc.add_ring_torus((sx * 9.4, ry, 0.4), 2.85, 0.72, M2, 5, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
        # Hexagonal spectrometer ocular lenses on brow (M3!)
        sc.add_ring_torus((sx * 3.5, 13.0, 7.0), 2.75, 0.92, M2, 6, n_seg=6, n_sides=6)
        sc.add_faceted_gem((sx * 3.5, 13.0, 7.8), (2.2, 2.2, 1.75), M3, 7, n_sides=6)
    sc.add_faceted_gem((0.0, 25.4, 0.4), (2.2, 2.4, 2.2), M3, 8, n_sides=6)


def _sculpt_pulsar_astrolabe_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Astral Meridian Chronomancer Helm with bolted crescent zodiac halo arch & glowing pulsar brow dial."""
    sc.sculpt_ellipsoid((0.0, 11.6, 0.0), (8.2, 7.6, 8.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 8.0, 0.0), 7.6, 8.0, M4, 2, flat_caps=True)
    # Bolted rose-gold semicircular meridian arch anchored squarely to both temple mounts (NOT a floating gimbal orb!)
    arch = [(-9.4, 13.4, -1.6), (-8.8, 20.6, -1.6), (0.0, 26.2, -1.6), (8.8, 20.6, -1.6), (9.4, 13.4, -1.6)]
    sc.add_spline_tube(arch, [1.8, 2.0, 2.2, 2.0, 1.8], [1.4, 1.6, 1.8, 1.6, 1.4], M2, 3, n_rings=22, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 7.8, 13.0, -0.4), (sx * 10.4, 13.0, -1.6), 2.0, 1.8, M4, 4, flat_caps=True)
        sc.add_faceted_gem((sx * 10.6, 13.0, -1.6), (1.8, 2.2, 2.0), M3, 5, n_sides=6)
    # Crown pulsar star-crystal spire + glowing cyan brow chronometer bezel + arched visor!
    sc.add_crystal_prism((0.0, 26.0, -1.6), (0.0, 1.0, 0.0), 4.2, 1.85, M3, 6, n_sides=6)
    sc.add_ring_torus((0.0, 17.6, 5.4), 3.6, 0.95, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 17.6, 6.2), (2.7, 2.7, 1.9), M3, 8, n_sides=8)
    sc.sculpt_capsule((-4.8, 11.8, 7.8), (4.8, 11.8, 7.8), 1.5, 1.5, M3, 9)


# ==============================================================================
# 30 BESPOKE 3D NEBULA / MAESTRO / COSMIC ACCESSORY & WING SCULPTORS
# (ZERO FORBIDDEN SHAPES · ZERO GLOWING CLOTH/FEATHERS/RIBBONS/WOOD · MAX 1 RING!)
# ==============================================================================

def _sculpt_spectral_spectrometer_goggles(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Strapped Nebula Spectrometer Goggles with wide hex prism left ocular & triple-lens right turret."""
    strap = [(-11.0, 13.4, -2.4), (-6.8, 19.2, 0.8), (0.0, 20.2, 2.0), (6.8, 19.2, 0.8), (11.0, 13.4, -2.4)]
    sc.add_spline_tube(strap, [1.9, 2.35, 2.45, 2.35, 1.9], [1.5, 1.85, 1.95, 1.85, 1.5], M4, 1, n_rings=18, n_sides=8)
    sc.add_beveled_box((0.0, 17.8, 2.4), (9.8, 2.8, 3.2), 0.6, M2, 2)
    sc.add_beveled_box((0.0, 7.2, 1.4), (8.8, 2.6, 3.2), 0.6, M4, 3)
    # Left hexagonal diffraction-prism spectrometer ocular (M3 cyan prism lens!)
    sc.add_ring_torus((-4.8, 12.8, 2.8), 4.6, 1.4, M1, 4, n_seg=6, n_sides=6)
    sc.add_ring_torus((-4.8, 12.8, 4.2), 4.3, 0.9, M2, 5, n_seg=6, n_sides=6)
    sc.add_faceted_gem((-4.8, 12.8, 5.4), (3.7, 3.7, 2.5), M3, 6, n_sides=6)
    # Right stepped triple-lens revolving brass turret ocular + side calibration diode!
    sc.add_ring_torus((4.8, 12.8, 2.6), 4.4, 1.35, M1, 7, n_seg=18, n_sides=6)
    sc.add_ring_torus((4.8, 12.8, 4.8), 4.5, 1.15, M2, 8, n_seg=18, n_sides=6)
    sc.add_faceted_gem((4.8, 12.8, 6.2), (3.4, 3.4, 2.6), M3, 9, n_sides=8)
    sc.add_faceted_gem((9.4, 13.2, 3.0), (1.9, 2.4, 2.0), M3, 10, n_sides=6)
    sc.add_faceted_gem((-9.4, 13.2, 3.0), (1.9, 2.4, 2.0), M3, 11, n_sides=6)


def _sculpt_harmonic_equalizer_belt(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored Acoustic Engineer Belt with illuminated 5-bar stepped harmonic equalizer buckle & hip pods."""
    sc.add_beveled_box((0.0, 12.6, -1.2), (22.6, 7.4, 4.2), 0.9, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-11.0, 16.0, 0.8), (11.0, 16.0, 0.8), 1.05, 1.05, M2, 2)
    sc.sculpt_capsule((-11.0, 9.2, 0.8), (11.0, 9.2, 0.8), 1.05, 1.05, M2, 3)
    # Central oversized rose-gold equalizer frame housing 5 stepped glowing magenta frequency bars (M3!)
    sc.add_beveled_box((0.0, 13.2, 2.2), (10.6, 11.4, 3.8), 0.95, M2, 4)
    sc.add_beveled_box((0.0, 13.2, 3.4), (8.6, 9.2, 2.0), 0.55, M1, 5)
    for bi, (bx, bh) in enumerate([(-3.2, 3.6), (-1.6, 5.8), (0.0, 7.4), (1.6, 5.2), (3.2, 3.2)]):
        sc.add_beveled_box((bx, 9.6 + bh * 0.5, 4.8), (1.25, bh, 1.6), 0.28, M3, 6 + bi)
    # Twin lateral cylindrical hip capacitor pods with exposed glowing end-diodes (visible from SIDE!)
    for sx in (-8.8, 8.8):
        sc.sculpt_capsule((sx, 9.0, 1.4), (sx, 16.2, 1.4), 2.75, 2.75, M1, 11, flat_caps=True)
        sc.add_ring_torus((sx, 12.6, 1.4), 3.05, 0.82, M2, 12, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 17.0, 1.4), (2.1, 2.0, 2.1), M3, 13, n_sides=6)
        sc.add_faceted_gem((sx + (2.4 if sx > 0 else -2.4), 12.6, 1.8), (1.6, 2.2, 1.8), M3, 14, n_sides=6)


def _sculpt_nebula_relay_bandolier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Diagonal Armored Engineer Bandolier carrying 3 angled cylindrical spectral relay canisters & diode tips."""
    # Wide diagonal leather-and-silver shoulder strap running from upper-left to lower-right (non-emissive M4/M1!)
    strap = [(-10.4, 22.8, -0.4), (-4.2, 16.8, 0.6), (2.8, 10.6, 0.8), (9.8, 4.6, -0.2)]
    sc.add_spline_tube(strap, [2.6, 3.2, 3.2, 2.6], [1.6, 2.0, 2.0, 1.6], M4, 1, n_rings=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Brass edge-piping & top shoulder buckle ring
    sc.add_ring_torus((-10.2, 23.0, -0.2), 2.8, 0.95, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((9.6, 4.8, 0.2), (4.8, 4.4, 3.4), 0.75, M2, 3, rot_mat=rot_z(-42.0))
    # Three diagonal cylindrical signal-relay canisters strapped neatly across the chest with glowing cyan diodes (M3!)
    for idx, (cx, cy) in enumerate([(-4.6, 17.6), (0.4, 13.0), (5.4, 8.4)]):
        rm = rot_z(48.0)
        p0 = rm @ (-3.8, 0.0, 0.0)
        p1 = rm @ (3.8, 0.0, 0.0)
        sc.sculpt_capsule(
            (cx + float(p0[0]), cy + float(p0[1]), 2.6),
            (cx + float(p1[0]), cy + float(p1[1]), 2.6),
            2.15, 2.15, M1, 4 + idx, flat_caps=True,
        )
        sc.add_ring_torus((cx, cy, 2.6), 2.45, 0.72, M2, 7, rot_mat=rm @ rot_y(90.0), n_seg=14, n_sides=6)
        pt_hi = rm @ (4.6, 0.0, 0.0)
        sc.add_crystal_prism(
            (cx + float(pt_hi[0]) * 0.82, cy + float(pt_hi[1]) * 0.82, 2.6),
            (float(pt_hi[0]) / 4.6, float(pt_hi[1]) / 4.6, 0.15),
            3.8, 1.75, M3, 8 + idx, n_sides=6,
        )
    # Crossed secondary support belt strap for rich 3D volume
    sc.sculpt_capsule((-9.2, 8.4, -1.6), (8.6, 19.6, -1.6), 1.55, 1.55, M1, 11)


def _sculpt_prismatic_acoustic_glider_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Prismatic Acoustic Glider Wings: bold geometric metal baffle wings + cyan leading-edge prisms."""
    # Central dorsal spectral resonator hub (M4 chassis + M2 collar + M3 star crystal!)
    sc.add_beveled_box((0.0, 14.4, 0.0), (7.6, 12.6, 5.2), 1.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 15.0, 2.8), 3.4, 0.95, M2, 2, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 15.0, 3.8), (2.9, 3.6, 2.2), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Swept gold primary leading wing-spar + lower stabilizer strut spanning rich vertical height
        sc.sculpt_capsule((sx * 2.6, 18.0, 0.0), (sx * 14.4, 27.6, -0.8), 1.8, 1.2, M2, 4)
        sc.sculpt_capsule((sx * 2.6, 9.2, 0.0), (sx * 12.2, 12.4, -0.8), 1.55, 1.0, M2, 5)
        # Non-emissive full-chord metallic acoustic baffle airfoil panels (strictly M1/M5 — ZERO M3 cloth/feathers!)
        for pi, (px, py, pw, ph, ang, mat_p) in enumerate([
            (6.0, 16.4, 4.8, 12.2, 26.0, M1),
            (10.0, 18.8, 4.8, 13.0, 28.0, M5),
            (13.2, 16.2, 3.8, 10.6, 22.0, M1),
        ]):
            sc.add_beveled_box(
                (sx * px, py, -0.6), (pw, ph, 1.65), 0.38, mat_p, 6 + pi,
                rot_mat=rot_z(sx * ang), relief=RELIEF_FLUTED_ARMOR,
            )
        # Faceted glowing cyan diffraction prisms & wingtip sound-diodes mounted along the leading metal spar!
        sc.add_crystal_prism((sx * 7.6, 22.4, 0.4), (sx * 0.36, 0.92, 0.14), 5.2, 1.8, M3, 9, n_sides=6)
        sc.add_faceted_gem((sx * 14.2, 27.4, -0.6), (2.4, 2.4, 2.1), M3, 10, n_sides=6)
        sc.add_faceted_gem((sx * 12.0, 12.2, -0.4), (2.0, 2.0, 1.9), M3, 11, n_sides=6)


def _sculpt_nebula_synth_jetpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Nebula Synthesizer Jetpack: twin acoustic thruster tanks, dorsal equalizer & plasma cones."""
    # Central dorsal synthesizer mixer box with 3 glowing magenta equalizer bars (M3!)
    sc.add_beveled_box((0.0, 14.8, 0.0), (8.4, 11.8, 5.6), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    for bi, (bx, bh) in enumerate([(-2.2, 4.2), (0.0, 6.2), (2.2, 4.8)]):
        sc.add_beveled_box((bx, 14.8, 3.2), (1.35, bh, 1.5), 0.3, M3, 2 + bi)
    # Twin heavy vertical rose-gold & obsidian sonic thruster cylinders + swept metallic stabilizer winglets!
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.8, 8.8, -0.4), (sx * 6.8, 22.8, -0.4), 3.3, 3.05, M1, 5, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (11.6, 19.2):
            sc.add_ring_torus((sx * 6.8, ry, -0.4), 3.6, 0.9, M2, 6, rot_mat=rot_x(88.0), n_seg=16, n_sides=6)
        # Angled metal stabilizer fins flaring outward (strictly M2 metal!)
        sc.add_beveled_box((sx * 11.4, 18.4, -0.8), (5.8, 4.2, 1.6), 0.45, M2, 7, rot_mat=rot_z(sx * 28.0))
        # Glowing top resonator dome + blazing downward sonic plasma exhaust cones (M3!)
        sc.sculpt_ellipsoid((sx * 6.8, 23.6, -0.4), (2.2, 1.6, 2.2), M3, 8)
        sc.add_crystal_prism((sx * 6.8, 8.0, -0.4), (0.0, -1.0, 0.0), 7.2, 2.85, M3, 9, n_sides=6)


def _sculpt_constellation_pocket_astrolabe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flat Gilded Pocket-Astrolabe Disc with suspension throne, star-pointer rete & glowing sighting prisms."""
    # Solid engraved circular gilded mater disc (NOT a floating concentric gimbal orb!)
    sc.sculpt_ellipsoid((0.0, 12.2, -0.6), (9.2, 9.2, 3.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 12.2, 0.6), 9.2, 1.65, M2, 2, n_seg=22, n_sides=8)
    # Ornate triangular suspension throne & pocket bail loop crowning the top
    sc.add_beveled_box((0.0, 21.8, 0.0), (5.6, 3.2, 2.8), 0.65, M2, 3, top_scale=0.68)
    sc.add_ring_torus((0.0, 25.0, 0.0), 2.7, 0.95, M2, 4, n_seg=16, n_sides=6)
    # Diagonal alidade sighting ruler bar + inner crescent star-pointer rete on front face
    sc.sculpt_capsule((-7.8, 8.2, 2.4), (7.8, 16.2, 2.4), 1.15, 1.15, M4, 5)
    sc.add_ring_torus((0.0, 12.2, 1.8), 5.6, 0.95, M2, 6, n_seg=16, n_sides=6)
    # Central faceted starlight-gold sighting crystal + 4 cardinal rim sighting prisms (visible from SIDE/TOP/LOW!)
    sc.add_faceted_gem((0.0, 12.2, 3.4), (3.4, 3.4, 2.4), M3, 7, n_sides=8)
    for ang_deg in (0.0, 90.0, 180.0, 270.0):
        ar = math.radians(ang_deg)
        sc.add_faceted_gem((math.cos(ar) * 9.8, 12.2 + math.sin(ar) * 9.8, 0.8), (1.75, 1.75, 1.75), M3, 8, n_sides=6)


def _sculpt_prism_array_gauntlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Articulated Armored Spectral-Engineer Gauntlet with splayed fingers & triple forearm prism-emitter rail."""
    sc.sculpt_capsule((-0.8, 3.8, 0.0), (-0.4, 11.4, 0.0), 5.6, 4.8, M4, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-0.7, 5.4, 0.0), 5.9, 1.2, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-0.4, 11.2, 0.0), 5.2, 1.05, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((0.2, 15.2, 0.4), (10.6, 6.4, 5.6), 1.25, M1, 4, rot_mat=rot_z(-4.0), relief=RELIEF_FLUTED_ARMOR)
    thumb = [(-4.4, 13.8, 1.2), (-8.6, 16.6, 2.0), (-9.0, 20.8, 2.2)]
    sc.add_spline_tube(thumb, [2.1, 1.9, 1.25], [1.75, 1.6, 1.05], M2, 5, n_rings=10, n_sides=8)
    for fi, (fx, fh) in enumerate([(-3.2, 24.6), (-0.8, 26.0), (1.8, 25.4), (4.2, 23.4)]):
        finger = [(fx, 17.8, 0.6), (fx + 0.3, (17.8 + fh) * 0.52, 1.8), (fx + 0.4, fh, 0.6)]
        sc.add_spline_tube(finger, [1.55, 1.4, 1.05], [1.4, 1.25, 0.95], M1 if fi % 2 == 0 else M2, 6 + fi, n_rings=10, n_sides=8)
    # Triple glowing cyan prism-emitter array running along the outer forearm + glowing knuckle diode bar!
    for py in (6.4, 9.2, 12.0):
        sc.add_crystal_prism((4.6, py, 2.6), (0.65, 0.25, 0.72), 4.0, 1.55, M3, 10, n_sides=6)
    sc.sculpt_capsule((-3.8, 17.2, 3.4), (4.2, 17.2, 3.4), 1.35, 1.35, M3, 11)
    sc.add_faceted_gem((-0.6, 8.6, 5.0), (2.5, 2.8, 1.9), M3, 12, n_sides=6)


def _sculpt_star_stride_boots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall Cosmic Indigo & Gold Star-Stride Greave Boot with swept heel fin & glowing sole thruster crystals."""
    sc.add_beveled_box((4.0, 4.0, 0.0), (13.8, 2.8, 7.2), 0.7, M4, 1)
    sc.sculpt_ellipsoid((5.6, 6.8, 0.0), (6.8, 3.4, 4.4), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((1.8, 6.8, 0.0), (2.0, 21.2, 0.0), 3.8, 4.3, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry in (10.6, 15.6, 20.2):
        sc.add_ring_torus((2.0, ry, 0.0), 4.6, 1.05, M2, 4, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Swept gilded star-winglet heel stabilizers (strictly M2 metal!)
    for fi, (y0, x1, y1, mat_w) in enumerate([(16.6, -10.0, 24.4, M2), (12.4, -10.6, 16.8, M1)]):
        wing = [(-1.4, y0, 0.0), (-5.8, (y0 + y1) * 0.5 + 1.0, 0.0), (x1, y1, 0.0)]
        sc.add_spline_tube(wing, [2.0, 1.85, 0.85], [1.15, 1.0, 0.55], mat_w, 5 + fi, n_rings=12, n_sides=8)
    # Glowing starlight-gold heel thruster cone, ankle star-crystal & glowing sole trim!
    sc.sculpt_capsule((-2.2, 8.2, 0.0), (-6.8, 7.4, 0.0), 2.3, 2.6, M2, 7, flat_caps=True)
    sc.add_crystal_prism((-6.8, 7.4, 0.0), (-0.95, -0.32, 0.0), 5.6, 2.15, M3, 8, n_sides=6)
    sc.add_faceted_gem((2.4, 15.6, 4.4), (2.2, 2.6, 1.8), M3, 9, n_sides=8)
    sc.add_faceted_gem((6.0, 13.4, 0.0), (1.9, 2.4, 2.2), M3, 10, n_sides=6)


def _sculpt_angled_prism_plate_shield(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Asymmetric 3/4 Angled Prism-Plate Buckler studded with 3 stepped glowing cyan quartz prism blades."""
    rm = rot_y(26.0) @ rot_x(-6.0)
    sc.add_faceted_gem((-2.6, 13.4, 0.0), (9.8, 12.2, 3.6), M1, 1, rot_mat=rm, n_sides=6)
    sc.add_ring_torus((-2.0, 13.4, 0.8), 9.2, 1.8, M2, 2, rot_mat=rm, n_seg=6, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    # Upper & lower beveled silver shield-ram flanges
    sc.add_crystal_prism((-2.2, 22.4, 0.4), (0.10, 0.98, 0.14), 4.6, 2.3, M2, 3, n_sides=4)
    sc.add_crystal_prism((-2.2, 4.4, 0.4), (0.10, -0.98, 0.14), 4.6, 2.3, M2, 4, n_sides=4)
    # Three stepped angled diffraction prism blades jutting cleanly across the shield face (M3 cyan prisms!)
    sdir = rm @ (0.0, 0.0, 1.0)
    for pi, (py, plen, prad) in enumerate([(18.4, 7.6, 2.2), (13.4, 10.6, 2.85), (8.4, 7.6, 2.2)]):
        pt = rm @ (0.0, py - 13.4, 2.2)
        sc.add_crystal_prism(
            (-1.2 + float(pt[0]), 13.4 + float(pt[1]), float(pt[2])),
            (float(sdir[0]), float(sdir[1]), float(sdir[2])),
            plen, prad, M3, 5 + pi, n_sides=6, tip_frac=0.58,
        )
    sc.add_ring_torus((-0.2, 13.4, 2.0), 4.2, 1.2, M4, 8, rot_mat=rm, n_seg=6, n_sides=6)


def _sculpt_observatory_bulwark_dome(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Slotted Observatory-Dome Tower Shield framed by twin brass meridian rails & blazing gold aperture bar."""
    sc.add_beveled_box((0.0, 13.2, 0.0), (16.2, 20.8, 4.8), 1.6, M1, 1, top_scale=0.84, relief=RELIEF_FLUTED_ARMOR)
    # Curved dome-shutter crown cap & heavy bolted base keel
    sc.sculpt_ellipsoid((0.0, 22.8, 0.4), (7.6, 3.4, 3.2), M2, 2)
    sc.add_beveled_box((0.0, 3.4, 0.6), (16.6, 2.8, 4.4), 0.75, M4, 3)
    # Twin vertical brass observatory-shutter rails framing a vertical glowing starlight-gold aperture!
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 5.2, 2.8), (sx, 21.2, 2.8), 1.55, 1.55, M2, 4)
        sc.add_faceted_gem((sx * 1.65, 13.2, 1.6), (1.8, 2.6, 1.8), M3, 5, n_sides=6)
    sc.sculpt_capsule((0.0, 6.2, 3.2), (0.0, 20.4, 3.2), 2.15, 2.15, M3, 6)
    sc.add_ring_torus((0.0, 13.2, 3.2), 4.6, 1.15, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.2, 4.4), (3.2, 3.6, 2.2), M3, 8, n_sides=8)


def _sculpt_acoustic_resonator_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Layered Cosmic Steel Shoulder Pauldron crowned by an upright acoustic transmitter fin & 3 cyan diodes."""
    rm = rot_z(-24.0)
    sc.sculpt_ellipsoid((-1.8, 17.0, -0.2), (8.8, 5.2, 7.6), M1, 1, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-7.6, 20.4, 0.2), (3.4, 6.2, 7.2), 0.75, M2, 2, rot_mat=rot_z(18.0))
    sc.sculpt_ellipsoid((1.8, 11.8, 0.4), (8.2, 4.0, 6.8), M4, 3, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((1.8, 11.0, 0.6), 7.8, 1.15, M2, 4, rot_mat=rm @ rot_x(84.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((4.6, 6.6, 1.0), (6.6, 3.4, 5.6), M1, 5, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((4.6, 5.8, 1.0), 6.2, 1.0, M2, 6, rot_mat=rm @ rot_x(84.0), n_seg=16, n_sides=6)
    # Upright curved harmonic transmitter fin studded with 3 stepped glowing spectral-cyan acoustic diodes!
    fin = [(1.2, 19.2, 0.0), (4.6, 23.6, 0.0), (3.4, 27.6, 0.0)]
    sc.add_spline_tube(fin, [1.85, 1.7, 1.1], [1.4, 1.3, 0.85], M2, 7, n_rings=12, n_sides=8)
    for dx, dy in ((3.0, 21.4), (4.6, 24.2), (3.4, 27.8)):
        sc.add_faceted_gem((dx, dy, 0.6), (1.85, 1.85, 1.85), M3, 8, n_sides=6)
    sc.add_ring_torus((0.8, 13.2, 6.0), 3.8, 1.05, M2, 9, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.8, 13.2, 7.0), (3.0, 3.0, 2.2), M3, 10, n_sides=8)


def _sculpt_waveform_amp_bracer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cylindrical Rose-Gold Forearm Acoustic Amplifier Cuff with wrap-around magenta waveform bars & dials."""
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 21.4, 0.0), 6.0, 5.1, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry, rr in ((6.0, 6.3), (19.6, 5.4)):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.2, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Twin wrap-around illuminated magenta waveform equalizer rings (visible cleanly from ALL 4 angles!)
    sc.add_ring_torus((0.0, 10.6, 0.0), 6.0, 0.95, M3, 3, rot_mat=rot_x(82.0) @ rot_z(12.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 15.6, 0.0), 5.6, 0.95, M3, 4, rot_mat=rot_x(82.0) @ rot_z(-12.0), n_seg=18, n_sides=6)
    # Side rotary tuning dials + proud front acoustic crystal diode core
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.6, 13.0, 0.0), (sx * 8.4, 13.0, 0.0), 2.1, 1.9, M2, 5, flat_caps=True)
        sc.add_faceted_gem((sx * 8.8, 13.0, 0.0), (1.6, 1.8, 1.8), M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 6.0), (3.1, 4.6, 2.2), M3, 7, n_sides=6)


def _sculpt_spectral_battery_pack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hexagonal Obsidian & Brass Spectral Power-Cell Pack housing 3 vertical glowing violet plasma rods."""
    sc.add_beveled_box((0.0, 4.8, 0.0), (17.2, 4.0, 6.8), 0.95, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 21.8, 0.0), (16.4, 3.8, 6.4), 0.9, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Heavy rear spine housing + brass top carry-arch
    sc.add_beveled_box((0.0, 13.4, -2.0), (14.4, 14.6, 3.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    arch = [(-5.4, 23.6, 0.0), (-2.6, 26.6, 0.0), (2.6, 26.6, 0.0), (5.4, 23.6, 0.0)]
    sc.add_spline_tube(arch, [1.35] * 4, [1.35] * 4, M2, 4, n_rings=14, n_sides=8)
    # Three vertical exposed quartz plasma battery rods glowing astral-violet (visible from FRT/SIDE/TOP/LOW!)
    for idx, (rx, rz) in enumerate([(-5.8, 1.0), (0.0, 2.2), (5.8, 1.0)]):
        sc.sculpt_capsule((rx, 6.6, rz), (rx, 20.2, rz), 2.35, 2.35, M3, 5 + idx, flat_caps=True)
        for hy in (9.6, 13.4, 17.2):
            sc.add_ring_torus((rx, hy, rz), 2.65, 0.58, M2, 8, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)


def _sculpt_quasar_calibration_caliper(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Precision Straight-Beam Astronomical Vernier Slide Caliper clamping a glowing cyan prism between jaws."""
    # Bold horizontal graduated brass vernier beam + top micrometer rail (unmistakable engineer slide caliper!)
    sc.add_beveled_box((0.0, 19.6, 0.0), (22.4, 4.4, 3.6), 0.75, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-10.4, 21.8, 0.0), (10.4, 21.8, 0.0), 1.05, 1.05, M2, 2)
    # Fixed left vertical measuring jaw + upper inside-measurement horn
    sc.add_beveled_box((-8.6, 11.4, 0.0), (3.8, 14.6, 3.8), 0.75, M2, 3)
    sc.add_crystal_prism((-8.6, 4.6, 0.0), (0.38, -0.92, 0.0), 3.6, 1.65, M2, 4, n_sides=4)
    sc.add_crystal_prism((-8.6, 21.6, 0.0), (0.25, 0.96, 0.0), 4.6, 1.55, M2, 5, n_sides=4)
    # Sliding right vernier carriage box + parallel sliding vertical jaw + locking thumbscrew!
    sc.add_beveled_box((3.2, 19.6, 0.4), (6.6, 6.2, 4.8), 0.85, M4, 6)
    sc.add_beveled_box((2.2, 11.4, 0.0), (3.8, 14.6, 3.8), 0.75, M2, 7)
    sc.add_crystal_prism((2.2, 4.6, 0.0), (-0.38, -0.92, 0.0), 3.6, 1.65, M2, 8, n_sides=4)
    sc.add_crystal_prism((2.2, 22.0, 0.0), (-0.25, 0.96, 0.0), 4.6, 1.55, M2, 9, n_sides=4)
    sc.sculpt_capsule((6.4, 15.8, 0.4), (9.8, 15.8, 0.4), 1.55, 1.75, M2, 10, flat_caps=True)
    # Faceted glowing spectral-cyan diffraction prism clamped squarely between the twin jaws + vernier readout diode!
    sc.add_faceted_gem((-3.2, 10.6, 0.4), (4.2, 5.4, 3.8), M3, 11, n_sides=6)
    sc.add_faceted_gem((3.2, 19.6, 3.0), (2.2, 2.2, 1.8), M3, 12, n_sides=8)


def _sculpt_starlight_anchor_greaves(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy Dark-Steel Observatory Deck Boot with spiked gravity-anchor claws & blazing nova heel thrusters."""
    sc.sculpt_capsule((0.8, 6.8, 0.0), (0.4, 21.6, 0.0), 4.3, 4.6, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((4.8, 6.6, 0.0), (7.6, 3.9, 4.9), M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((4.4, 3.6, 0.0), (14.6, 3.0, 8.6), 0.7, M4, 3)
    # Spiked triangular gravity-anchor deck claws gripping the sole
    for cx in (-1.2, 3.4, 8.2):
        sc.add_crystal_prism((cx, 2.8, 0.0), (0.0, -1.0, 0.0), 2.5, 1.4, M2, 4, n_sides=4)
    sc.add_ring_torus((0.4, 20.4, 0.0), 5.2, 1.35, M2, 5, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Glowing nova-orange gravity-lock strip along outer sole + rear thruster cylinder + shin prism!
    sc.sculpt_capsule((-1.8, 4.5, 4.4), (10.4, 4.5, 4.4), 1.15, 1.15, M3, 6)
    sc.sculpt_capsule((-5.0, 8.8, 0.0), (-5.0, 18.8, 0.0), 2.45, 2.25, M2, 7, flat_caps=True)
    sc.add_faceted_gem((-5.0, 13.8, 2.4), (2.1, 3.0, 2.0), M3, 8, n_sides=6)
    sc.add_faceted_gem((4.2, 15.2, 2.8), (1.9, 2.4, 1.8), M3, 9, n_sides=6)


def _sculpt_constellation_gauntlet_crest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy Spiked Star-Vanguard Knuckle-Duster Vambrace Shield with 4 star-fang spikes & blazing nova core."""
    # Curved heavy armored fist-shield plate
    sc.add_beveled_box((0.0, 12.6, 0.0), (14.4, 11.4, 6.2), 1.4, M1, 1, top_scale=0.90, relief=RELIEF_FLUTED_ARMOR)
    # Flared dark-steel forearm vambrace cuff below
    sc.sculpt_capsule((0.0, 3.8, 0.0), (0.0, 8.2, 0.0), 5.8, 5.2, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 6.2, 0.0), 6.0, 1.25, M2, 3, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Four dramatic angular solar-gold star-fang knuckle spikes rising boldly across the top edge!
    for ki, (kx, klen) in enumerate([(-5.4, 7.6), (-1.8, 9.2), (1.8, 9.2), (5.4, 7.6)]):
        sc.add_crystal_prism((kx, 17.6, 0.6), (kx * 0.04, 0.98, 0.12), klen, 2.15, M2, 4 + ki, n_sides=4)
    # Blazing oversized faceted nova-orange star crystal recessed into the armored fist plate + side diodes!
    sc.add_ring_torus((0.0, 12.8, 3.4), 4.6, 1.15, M2, 8, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 4.4), (3.8, 4.2, 2.6), M3, 9, n_sides=8)
    for sx in (-7.4, 7.4):
        sc.add_faceted_gem((sx, 12.8, 0.6), (1.8, 2.4, 2.0), M3, 10, n_sides=6)


def _sculpt_quasar_prism_quiver(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled Cosmic Ranger Quiver packed with 4 crystalline star-arrows & non-emissive fletching fins."""
    rm = rot_z(-18.0)
    # Angled non-emissive leather-and-teal cylindrical quiver tube (strictly M1/M4, ZERO M3 cloth/leather!)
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
    # Diagonal shoulder carry strap arching cleanly to the right (M4 non-emissive!)
    strap = [(1.2, 18.2, -1.0), (8.6, 15.6, -1.6), (9.4, 8.2, -1.2), (1.6, 4.8, -0.8)]
    sc.add_spline_tube(strap, [1.5, 1.75, 1.75, 1.5], [1.1, 1.3, 1.3, 1.1], M4, 3, n_rings=16, n_sides=8)
    # Four fanned protruding star-arrows with silver shafts, non-emissive fletchings (M5) & glowing cyan crystal heads (M3!)
    for ai, (ax, alen, az) in enumerate([(-3.2, 8.8, 0.8), (-1.0, 10.6, -0.8), (1.2, 10.2, 1.2), (3.4, 8.4, -0.4)]):
        p0 = rm @ (ax, 5.2, az)
        p1 = rm @ (ax * 1.45, 5.2 + alen, az)
        d = rm @ (ax * 0.045, 0.99, 0.0)
        sc.sculpt_capsule(
            (float(p0[0]), 12.4 + float(p0[1]), float(p0[2])),
            (float(p1[0]), 12.4 + float(p1[1]), float(p1[2])),
            0.95, 0.95, M2, 4 + ai,
        )
        # Non-emissive ivory fletching collars (strictly M5!) + blazing faceted cyan prism arrowheads (M3!)
        pf = rm @ (ax * 1.15, 5.2 + alen * 0.35, az)
        sc.sculpt_ellipsoid((float(pf[0]), 12.4 + float(pf[1]), float(pf[2])), (1.6, 2.2, 1.1), M5, 8)
        sc.add_crystal_prism(
            (float(p1[0]), 12.4 + float(p1[1]), float(p1[2])),
            (float(d[0]), float(d[1]), float(d[2])),
            4.8, 1.95, M3, 9 + ai, n_sides=4,
        )


def _sculpt_nebula_star_brooch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ornate 8-Point Starburst Gold & Ivory Mage Chest Brooch framing a radiant violet nebula crystal."""
    sc.sculpt_ellipsoid((0.0, 14.0, -0.8), (7.6, 7.6, 2.8), M4, 1)
    sc.add_ring_torus((0.0, 14.0, 0.4), 7.6, 1.55, M2, 2, n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Eight alternating tall & medium gilded starburst rays radiating outward!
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
            sc.add_faceted_gem((math.cos(ang) * 8.2, 14.0 + math.sin(ang) * 8.2, 1.4), (1.7, 1.7, 1.7), M3, 11, n_sides=6)
    # Oversized proud central faceted astral-violet nebula star crystal (M3!)
    sc.add_faceted_gem((0.0, 14.0, 2.4), (5.0, 5.4, 3.8), M3, 12, n_sides=8)


def _sculpt_nebula_velvet_cape_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Draped Non-Emissive Nebula Velvet Mantle Collar pinned by twin chained crescent gold star-clasps."""
    # Draped high-collar non-emissive void-purple velvet cape & ivory lining (STRICTLY M1/M5, ZERO M3 cloth!)
    cape = [(-10.6, 20.4, -1.0), (-9.6, 11.4, -0.2), (0.0, 4.6, 1.0), (9.6, 11.4, -0.2), (10.6, 20.4, -1.0)]
    sc.add_spline_tube(cape, [2.2, 3.1, 3.5, 3.1, 2.2], [1.6, 2.2, 2.5, 2.2, 1.6], M1, 1, n_rings=22, n_sides=8, relief=RELIEF_BROCADE)
    trim = [(-8.0, 22.0, -0.6), (-5.8, 15.2, 0.6), (0.0, 12.2, 1.4), (5.8, 15.2, 0.6), (8.0, 22.0, -0.6)]
    sc.add_spline_tube(trim, [1.6, 2.0, 2.2, 2.0, 1.6], [1.2, 1.5, 1.65, 1.5, 1.2], M5, 2, n_rings=18, n_sides=8)
    # Twin gilded crescent clasp brooches linked by a draped gold double-chain across the chest
    chain = [(-6.2, 16.4, 2.6), (-2.8, 12.6, 3.2), (0.0, 11.8, 3.4), (2.8, 12.6, 3.2), (6.2, 16.4, 2.6)]
    sc.add_spline_tube(chain, [1.1] * 5, [1.0] * 5, M2, 3, n_rings=16, n_sides=6)
    for sx in (-6.2, 6.2):
        sc.add_ring_torus((sx, 16.8, 2.4), 3.1, 0.95, M2, 4, n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 16.8, 3.4), (2.3, 2.5, 2.0), M3, 5, n_sides=6)
    # Central dangling starlight-gold summoning prism crystal (ONLY crystals on M3!)
    sc.add_faceted_gem((0.0, 11.8, 4.2), (3.1, 3.9, 2.4), M3, 6, n_sides=8)


def _sculpt_eclipse_twin_shuriken_pin(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Layered Double 4-Blade Swept Silver & Obsidian Eclipse Throwing-Star Pin with crimson crystal core."""
    sc.add_ring_torus((0.0, 13.8, 0.0), 5.6, 1.65, M4, 1, n_seg=16, n_sides=8)
    # Four bold curved razor silver blades sweeping clockwise like a pinwheel eclipse star!
    for bi in range(4):
        ba = bi * math.tau / 4.0 + 0.35
        b1 = ba + 0.42
        pts = [
            (math.cos(ba) * 4.2, 13.8 + math.sin(ba) * 4.2, 0.4),
            (math.cos(ba + 0.16) * 9.2, 13.8 + math.sin(ba + 0.16) * 9.2, 0.2),
            (math.cos(b1) * 13.0, 13.8 + math.sin(b1) * 13.0, 0.0),
        ]
        sc.add_spline_tube(pts, [2.4, 2.2, 0.85], [1.4, 1.25, 0.55], M2, 2 + bi, n_rings=14, n_sides=8)
        # Secondary dark obsidian counter-prongs between blades + micro crimson edge-diodes!
        oa = ba + math.pi / 4.0
        sc.add_crystal_prism(
            (math.cos(oa) * 5.2, 13.8 + math.sin(oa) * 5.2, -0.4),
            (math.cos(oa), math.sin(oa), 0.0),
            6.2, 1.85, M1, 6 + bi, n_sides=4,
        )
        sc.add_faceted_gem((math.cos(ba + 0.16) * 8.8, 13.8 + math.sin(ba + 0.16) * 8.8, 1.0), (1.6, 1.6, 1.6), M3, 10, n_sides=6)
    # Radiant central crimson eclipse crystal jewel protruding cleanly on both front & back!
    sc.add_faceted_gem((0.0, 13.8, 1.2), (4.4, 4.4, 3.6), M3, 11, n_sides=8)


def _sculpt_celestial_star_kite_shield(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall Pointed Ivory & Gold Celestial Kite Shield embossed with an 8-ray sunburst & central star crystal."""
    sc.add_shield_crest((0.0, 13.6, 0.0), 17.8, 22.8, 3.4, 3.0, M1, M2, M3, part_base=1, shape="kite", relief=RELIEF_FLUTED_ARMOR)
    # Raised golden 8-ray celestial sunburst spokes framing a towering central starlight crystal!
    for ri in range(8):
        ang = ri * math.tau / 8.0
        rlen = 7.4 if ri % 2 == 0 else 5.0
        sc.sculpt_capsule(
            (math.cos(ang) * 2.2, 15.2 + math.sin(ang) * 2.2, 3.2),
            (math.cos(ang) * rlen, 15.2 + math.sin(ang) * rlen, 2.8),
            1.15 if ri % 2 == 0 else 0.85, 0.72, M2, 8,
        )
    sc.add_ring_torus((0.0, 15.2, 3.6), 4.2, 0.95, M4, 9, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 15.2, 4.6), (3.4, 4.0, 2.5), M3, 10, n_sides=8)
    for sx in (-6.6, 6.6):
        sc.add_faceted_gem((sx, 18.2, 2.4), (1.7, 2.1, 1.8), M3, 11, n_sides=6)


def _sculpt_harmonic_chord_wristlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sculpted Open-Cuff Rose-Gold Acoustic Wristlet with solidly socketed ascending magenta chime prisms."""
    # Wide open C-shaped rose-gold & magenta-enamel harmonic wrist cuff angled 3/4 (NO Greek lyre, NO baton!)
    cuff = [
        (-8.8, 17.6, 2.2), (-9.4, 11.2, 0.2), (-4.2, 5.6, -1.8),
        (4.2, 5.6, -1.8), (9.4, 11.2, 0.2), (8.8, 17.6, 2.2),
    ]
    sc.add_spline_tube(cuff, [2.2, 2.7, 3.0, 3.0, 2.7, 2.2], [2.5, 3.1, 3.5, 3.5, 3.1, 2.5], M2, 1, n_rings=24, n_sides=8, relief=RELIEF_HARLEQUIN)
    # Solid curved upper harmonic bridge arch spanning the cuff rim so every chime prism sits firmly socketed!
    bridge = [(-8.6, 17.2, 2.2), (-4.2, 14.0, 2.6), (0.0, 13.2, 2.8), (4.2, 14.0, 2.6), (8.6, 17.2, 2.2)]
    sc.add_spline_tube(bridge, [1.55, 1.8, 1.9, 1.8, 1.55], [1.4, 1.6, 1.7, 1.6, 1.4], M1, 2, n_rings=20, n_sides=8)
    # Four solidly socketed ascending glowing magenta harmonic chime-prisms with brass collar sockets (M3 crystals!)
    for idx, (px, py, pz, plen) in enumerate([
        (-6.2, 15.2, 2.4, 6.2),
        (-2.2, 13.4, 2.8, 8.2),
        (2.2, 13.4, 2.8, 9.0),
        (6.2, 15.2, 2.4, 7.0),
    ]):
        sc.add_ring_torus((px, py + 0.8, pz), 2.1, 0.68, M2, 3, rot_mat=rot_x(86.0), n_seg=12, n_sides=6)
        sc.add_crystal_prism((px, py, pz), (px * 0.02, 0.98, 0.14), plen, 2.0, M3, 4 + idx, n_sides=6)
    sc.add_faceted_gem((0.0, 6.4, 1.6), (2.9, 3.1, 2.3), M3, 8, n_sides=8)


def _sculpt_stardust_alembic_bandolier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Curved Jade & Brass Apothecary Waist-Holster Rack holding 4 diamond-faceted glowing comet-lime ampoules."""
    # Curved semicircular dark-slate & jade armored waist holster rack (strictly M4/M1 non-emissive!)
    rack = [(-10.4, 14.6, -1.2), (-6.2, 9.8, 1.2), (0.0, 8.2, 2.2), (6.2, 9.8, 1.2), (10.4, 14.6, -1.2)]
    sc.add_spline_tube(rack, [2.4, 3.2, 3.6, 3.2, 2.4], [2.2, 2.8, 3.2, 2.8, 2.2], M4, 1, n_rings=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    rim = [(-10.6, 16.6, -1.0), (-6.2, 12.2, 1.4), (0.0, 10.8, 2.4), (6.2, 12.2, 1.4), (10.6, 16.6, -1.0)]
    sc.add_spline_tube(rim, [1.2, 1.45, 1.55, 1.45, 1.2], [1.1, 1.3, 1.4, 1.3, 1.1], M2, 2, n_rings=18, n_sides=8)
    # Four upright diamond-faceted glowing comet-lime star-elixir ampoules clamped neatly in brass collars!
    for idx, (vx, vy, vz, vh) in enumerate([
        (-7.4, 14.2, 0.6, 7.6),
        (-2.6, 11.4, 2.4, 9.4),
        (2.6, 11.4, 2.4, 9.4),
        (7.4, 14.2, 0.6, 7.6),
    ]):
        sc.add_faceted_gem((vx, vy + vh * 0.45, vz), (2.45, vh * 0.56, 2.45), M3, 3 + idx, n_sides=6)
        sc.add_ring_torus((vx, vy + vh * 0.85, vz), 2.1, 0.65, M2, 7, rot_mat=rot_x(86.0), n_seg=12, n_sides=6)
        sc.sculpt_capsule((vx, vy + vh * 0.86, vz), (vx, vy + vh * 1.12, vz), 1.3, 1.55, M1, 8, flat_caps=True)


def _sculpt_eclipse_reaper_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """THE ONLY RING (MAX 1 CAP): Heavy Obsidian & Silver Reaper Signet with crescent prongs & crimson gem."""
    rm = rot_x(26.0) @ rot_y(16.0)
    sc.add_ring_torus((0.0, 10.2, 0.0), 7.6, 2.45, M2, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.2, 0.0), 6.0, 1.2, M4, 2, rot_mat=rm, n_seg=18, n_sides=6)
    sc.add_beveled_box((0.0, 18.0, 2.2), (8.6, 5.4, 5.2), 1.0, M1, 3)
    for sx in (-1.0, 1.0):
        prong = [(sx * 3.8, 17.8, 2.4), (sx * 8.2, 21.8, 2.8), (sx * 5.0, 26.2, 3.2)]
        sc.add_spline_tube(prong, [1.6, 1.5, 0.8], [1.25, 1.15, 0.62], M2, 4, n_rings=12, n_sides=6)
    # Oversized faceted glowing quasar-crimson soul crystal crowning the signet
    sc.add_faceted_gem((0.0, 20.6, 3.4), (4.6, 5.2, 3.8), M3, 5, n_sides=8)


def _sculpt_pulsar_hourglass_pendant(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Upright Twin-Pillar Gilded Hourglass Pendant enclosing twin glowing cyan pulsar crystal bulbs."""
    # Top bail ring + sculpted hexagonal gilded end-caps (NO floating concentric gimbal orbs!)
    sc.add_ring_torus((0.0, 26.2, 0.0), 2.5, 0.88, M2, 1, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 23.2, 0.0), (14.4, 2.8, 8.8), 0.7, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 3.8, 0.0), (14.4, 2.8, 8.8), 0.7, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    # Four slim navy-and-gold frame pillars connecting top & bottom caps
    for px, pz in ((-5.6, 2.4), (5.6, 2.4), (-5.6, -2.4), (5.6, -2.4)):
        sc.sculpt_capsule((px, 4.8, pz), (px, 22.2, pz), 1.05, 1.05, M1, 4)
    # Twin conical glowing spectral-cyan pulsar sand chambers pinched cleanly at a golden waist ring (M3!)
    sc.sculpt_capsule((0.0, 14.2, 0.0), (0.0, 21.4, 0.0), 1.65, 5.1, M3, 5, flat_caps=True)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 12.8, 0.0), 5.1, 1.65, M3, 6, flat_caps=True)
    sc.add_ring_torus((0.0, 13.5, 0.0), 3.1, 1.05, M2, 7, rot_mat=rot_x(88.0), n_seg=16, n_sides=6)


def _sculpt_nova_propulsion_spurs(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled Silver Heel-Yoke Boot Spur fitted with a 5-point nova star-rowel & twin flame-orange thrusters."""
    yoke = [(8.6, 17.6, -2.6), (1.4, 17.0, -3.2), (-5.2, 14.2, 0.0), (1.4, 11.4, 3.2), (8.6, 10.8, 2.6)]
    sc.add_spline_tube(yoke, [2.0, 2.2, 2.8, 2.2, 2.0], [1.65, 1.85, 2.3, 1.85, 1.65], M1, 1, n_rings=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    strap = [(7.8, 17.6, -2.4), (5.8, 23.6, 0.0), (7.8, 10.8, 2.4)]
    sc.add_spline_tube(strap, [1.6, 2.1, 1.6], [1.25, 1.55, 1.25], M4, 2, n_rings=14, n_sides=8)
    # Rear gilded star-rowel wheel + twin angled blazing nova-flame thruster exhaust cones (M3!)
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


def _sculpt_starplate_buckler_core(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Thick 12-Faceted Circular Star-Forge Buckler with constellation rim bosses & violet nebula core."""
    sc.add_ring_torus((0.0, 13.4, 0.0), 9.6, 2.35, M2, 1, n_seg=12, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 13.4, -0.4), (8.8, 8.8, 3.8), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for ri in range(6):
        ra = ri * math.tau / 6.0
        sc.sculpt_ellipsoid((math.cos(ra) * 9.4, 13.4 + math.sin(ra) * 9.4, 1.9), (1.75, 1.75, 1.55), M4, 3)
        if ri % 2 == 0:
            sc.add_faceted_gem((math.cos(ra) * 9.6, 13.4 + math.sin(ra) * 9.6, 2.6), (1.45, 1.45, 1.45), M3, 4, n_sides=6)
    # Curved X-bracing guard ribs cradling a recessed oversized faceted violet nebula crystal (M3!)
    sc.add_ring_torus((0.0, 13.4, 2.8), 5.2, 1.15, M2, 5, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 3.8), (4.4, 4.4, 2.9), M3, 6, n_sides=8)
    sc.sculpt_capsule((-5.2, 8.6, 3.6), (5.2, 18.2, 3.6), 0.82, 0.82, M4, 7)
    sc.sculpt_capsule((-5.2, 18.2, 3.6), (5.2, 8.6, 3.6), 0.82, 0.82, M4, 8)


def _sculpt_astral_siphon_ampoule(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Upright Double-Helical Gilded Siphon Cage holding a tall hexagonal spectral-cyan star-mana ampoule."""
    # Top siphon bail & brass valve cap + bottom pointed star-drop finial
    sc.add_ring_torus((0.0, 26.0, 0.0), 2.5, 0.88, M2, 1, n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 20.6, 0.0), (0.0, 23.8, 0.0), 3.8, 2.6, M2, 2, flat_caps=True)
    sc.add_crystal_prism((0.0, 5.4, 0.0), (0.0, -1.0, 0.0), 4.2, 2.8, M2, 3, n_sides=6)
    # Tall glowing hexagonal spectral-cyan mana ampoule crystal at center (visible from ALL 4 angles!)
    sc.sculpt_capsule((0.0, 6.0, 0.0), (0.0, 20.4, 0.0), 4.6, 4.6, M3, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 13.2, 0.0), 5.4, 1.05, M1, 5, rot_mat=rot_x(86.0), n_seg=6, n_sides=6)
    # Twin helical gilded spiral containment ribs coiling gracefully around the ampoule!
    for phase in (0.0, math.pi):
        h_pts = []
        for k in range(12):
            t = k / 11.0
            ang = phase + t * math.pi * 1.4
            h_pts.append((math.cos(ang) * 5.8, 6.2 + t * 14.2, math.sin(ang) * 5.8))
        sc.add_spline_tube(h_pts, [1.25] * 12, [1.15] * 12, M2, 6, n_rings=20, n_sides=8)


def _sculpt_starlight_symphony_seraph_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Starlight Symphony Seraph Wings: grand non-emissive ivory/gold pinions + glowing star-prism spars."""
    # Ornate dorsal star-sanctum harness + blazing central starlight-gold crystal core (ONLY prisms/diodes in M3!)
    sc.add_beveled_box((0.0, 14.0, 0.0), (7.6, 12.6, 5.4), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.7, 1.0, M2, 2, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.9), (3.1, 4.0, 2.4), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Soaring gilded upper seraph wing-arch spar studded with proud glowing star-crystal nodes (M3!)
        spar = [(sx * 2.6, 17.0, 0.0), (sx * 8.6, 25.4, -0.5), (sx * 14.4, 28.4, -1.0)]
        sc.add_spline_tube(spar, [2.5, 2.2, 1.25], [1.7, 1.5, 0.88], M2, 4, n_rings=16, n_sides=8)
        sc.add_crystal_prism((sx * 6.2, 22.4, 0.2), (sx * 0.28, 0.95, 0.14), 4.8, 1.65, M3, 5, n_sides=6)
        sc.add_faceted_gem((sx * 11.2, 27.0, -0.4), (2.25, 2.25, 2.0), M3, 6, n_sides=8)
        # Five full sweeping NON-EMISSIVE ivory & starlight-blue seraph feather tiers (strictly M5/M1/M2 — ZERO M3 feathers!)
        for fi, (fy0, fx1, fy1, frad, mat_f) in enumerate([
            (18.2, 14.8, 25.0, 2.75, M5),
            (15.2, 14.2, 19.2, 2.60, M1),
            (12.2, 12.8, 13.4, 2.40, M5),
            (9.4, 10.8, 8.2, 2.15, M1),
            (7.0, 8.4, 3.8, 1.85, M2),
        ]):
            pts = [(sx * 2.8, fy0, 0.0), (sx * (fx1 * 0.62), (fy0 + fy1) * 0.5 + 1.8, -0.6), (sx * fx1, fy1, -1.1)]
            sc.add_spline_tube(pts, [frad, frad * 1.08, 0.92], [1.45, 1.25, 0.62], mat_f, 7 + fi, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        # Lower crystalline harmonic chime-node mounted on the metal dorsal collar (M3 crystal!)
        sc.add_faceted_gem((sx * 5.2, 11.0, 1.4), (1.9, 2.3, 1.9), M3, 12, n_sides=6)


def _sculpt_orpheus_aurora_constellation_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-4 Orpheus Constellation Aurora Wings: grand non-emissive cosmic wing-plates traced with cyan star-nodes."""
    sc.add_beveled_box((0.0, 14.0, 0.0), (7.6, 12.6, 5.4), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.8, 1.0, M2, 2, n_seg=6, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.9), (3.2, 4.2, 2.5), M3, 3, n_sides=8)
    for sx in (-1.0, 1.0):
        # Sweeping silver-gold constellation structural wing arches (strictly M2 metal!)
        upper = [(sx * 2.6, 17.2, 0.0), (sx * 8.8, 25.2, -0.4), (sx * 14.6, 27.6, -0.8)]
        sc.add_spline_tube(upper, [2.35, 2.05, 1.2], [1.6, 1.4, 0.85], M2, 4, n_rings=16, n_sides=8)
        lower = [(sx * 2.6, 9.0, 0.0), (sx * 8.8, 6.2, -0.4), (sx * 13.2, 12.4, -0.8)]
        sc.add_spline_tube(lower, [1.95, 1.75, 1.05], [1.35, 1.2, 0.72], M2, 5, n_rings=14, n_sides=8)
        # Four full non-emissive cosmic navy & void-purple constellation wing-plates (strictly M1/M5 — ZERO M3 cloth/webs!)
        for fi, (fy0, fx1, fy1, frad, mat_w) in enumerate([
            (17.8, 14.4, 24.0, 2.65, M1),
            (14.8, 14.0, 18.6, 2.55, M5),
            (11.6, 12.6, 12.8, 2.35, M1),
            (8.6, 10.0, 6.6, 2.05, M5),
        ]):
            pts = [(sx * 2.8, fy0, 0.0), (sx * (fx1 * 0.60), (fy0 + fy1) * 0.5 + 1.6, -0.6), (sx * fx1, fy1, -1.0)]
            sc.add_spline_tube(pts, [frad, frad * 1.06, 0.92], [1.45, 1.25, 0.62], mat_w, 6 + fi, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        # Constellation glowing spectral-cyan star-prism nodes & crystalline light-bar rail along the metal frame (M3!)
        sc.add_faceted_gem((sx * 8.4, 25.0, 0.4), (2.35, 2.35, 2.1), M3, 10, n_sides=8)
        sc.add_faceted_gem((sx * 14.4, 27.4, -0.4), (2.15, 2.15, 2.0), M3, 11, n_sides=6)
        sc.add_faceted_gem((sx * 10.6, 11.4, 0.4), (2.05, 2.05, 1.9), M3, 12, n_sides=8)
        sc.sculpt_capsule((sx * 8.4, 24.8, 0.5), (sx * 10.6, 11.6, 0.5), 0.82, 0.82, M3, 13)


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
    """Return Batch 10 Part B: 66 items, 66 unique recipes, 12 complete 3-piece armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Giáp: 32..44 · DR <= 0.19)
    # Tổng Giáp (tổng 3 mảnh + thưởng trọn bộ):
    #   Caster / Bard / Alchemist (32..35):
    #     orpheus_symphony_bard (32), nebula_archmage_mage (33),
    #     stardust_alchemist_reaper (35)
    #   Engineer / Ranger / Rogue / Summoner / Chrono (36..39):
    #     engineer_nebula_spectrum (36), quasar_marksman_ranger (36),
    #     constellation_choir_summoner (36), eclipse_sonata_rogue (37),
    #     engineer_harmonic_wave (38, DR 0.06), astral_meridian_chrono (38),
    #     engineer_starlight_observatory (39, DR 0.08)
    #   Melee / Paladin Tank Cap (42..44, max DR 0.19):
    #     constellation_vanguard_melee (42, DR 0.07),
    #     celestial_aegis_paladin (44, DR 0.09 + 0.10 = 0.19)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_nebula_spectrum": {
            "title": "TRỌN BỘ KỸ SƯ QUANG PHỔ TINH VÂN",
            "desc": "+28% Sát thương · +1 Ô Tháp Pháo · +18% Tốc đánh · +8.5 Mana/giây & +7 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.28,
            "turret_slots": 1,
            "haste_bonus": 0.18,
            "mp_regen": 8.5,
            "defense": 7,
        },
        "engineer_harmonic_wave": {
            "title": "TRỌN BỘ KỸ SƯ CỘNG HƯỞNG ÂM SÓNG",
            "desc": "+30% Sát thương · +2 Ô Tháp Pháo · +18% Chí mạng · +18% Tốc đánh · +8 Giáp & Giảm 6% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.30,
            "turret_slots": 2,
            "crit_bonus": 0.18,
            "haste_bonus": 0.18,
            "defense": 8,
            "dmg_reduction": 0.06,
        },
        "engineer_starlight_observatory": {
            "title": "TRỌN BỘ KỸ SƯ ĐÀI THIÊN VĂN ÁNH SAO",
            "desc": "+33% Sát thương · +2 Ô Tháp Pháo · +21% Tốc đánh · +18% Chí mạng · +10.0 Mana/giây · +8 Giáp & Giảm 8% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.33,
            "turret_slots": 2,
            "haste_bonus": 0.21,
            "crit_bonus": 0.18,
            "mp_regen": 10.0,
            "defense": 8,
            "dmg_reduction": 0.08,
        },
        "constellation_vanguard_melee": {
            "title": "TRỌN BỘ CHIẾN GIÁP CHÒM SAO TIÊN PHONG",
            "desc": "+29% Sát thương Cận Chiến · Hút 4 Máu · +19% Tốc đánh · +7 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "melee",
            "dmg_bonus": 0.29,
            "lifesteal": 4,
            "haste_bonus": 0.19,
            "defense": 7,
            "dmg_reduction": 0.07,
        },
        "quasar_marksman_ranger": {
            "title": "TRỌN BỘ XẠ THỦ CHUẨN TINH QUANG PHỔ",
            "desc": "+29% Sát thương Tầm Xa · +22% Chí mạng · +20% Tốc chạy · +17% Tốc đánh & +7 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.29,
            "crit_bonus": 0.22,
            "move_bonus": 0.20,
            "haste_bonus": 0.17,
            "defense": 7,
        },
        "nebula_archmage_mage": {
            "title": "TRỌN BỘ ĐẠI PHÁP SƯ TINH VÂN VŨ TRỤ",
            "desc": "+32% Sát thương Phép · +17.0 Mana/giây Hồi Mana · -25% Hao Mana · +18% Tốc đánh & +6 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.32,
            "mp_regen": 17.0,
            "mana_discount": 0.25,
            "haste_bonus": 0.18,
            "defense": 6,
        },
        "constellation_choir_summoner": {
            "title": "TRỌN BỘ TRIỆU HỒI SƯ HỢP XƯỚNG NGÂN HÀ",
            "desc": "+31% Sát thương Triệu Hồi · +2 Ô Linh Thú · +15.0 Mana/giây Hồi Mana · +17% Tốc chạy & +7 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.31,
            "summon_slots": 2,
            "mp_regen": 15.0,
            "move_bonus": 0.17,
            "defense": 7,
        },
        "eclipse_sonata_rogue": {
            "title": "TRỌN BỘ SÁT THỦ DẠ KHÚC NHẬT THỰC",
            "desc": "+30% Sát thương Ám Sát · +22% Chí mạng · +23% Tốc chạy · -28% Hồi lướt & +7 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.30,
            "crit_bonus": 0.22,
            "move_bonus": 0.23,
            "dash_cdr": 0.28,
            "defense": 7,
        },
        "celestial_aegis_paladin": {
            "title": "TRỌN BỘ THÁNH KỴ SĨ KHIÊN SAO THIÊN HÀ",
            "desc": "+8 Giáp · Giảm 10% Sát thương nhận · +6.2 Máu/giây · Phản đòn 66% & +21% Sát thương!",
            "class_id": "paladin",
            "defense": 8,
            "dmg_reduction": 0.10,
            "hp_regen": 6.2,
            "thorns_pct": 0.66,
            "dmg_bonus": 0.21,
        },
        "orpheus_symphony_bard": {
            "title": "TRỌN BỘ NHẠC SƯ GIAO HƯỞNG THIÊN CẦM",
            "desc": "+27% Sát thương · +22% Tốc đánh · +21% Tốc chạy · +5.8 Máu/giây · +10.5 Mana/giây & +6 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.27,
            "haste_bonus": 0.22,
            "move_bonus": 0.21,
            "hp_regen": 5.8,
            "mp_regen": 10.5,
            "defense": 6,
        },
        "stardust_alchemist_reaper": {
            "title": "TRỌN BỘ GIẢ KIM SƯ BỤI SAO VŨ TRỤ",
            "desc": "+29% Sát thương · +44% Hiệu lực Bình Thuốc · Hút 4 Máu · +5.2 Máu/giây & +7 Giáp!",
            "class_id": "alchemist",
            "dmg_bonus": 0.29,
            "potion_boost": 0.44,
            "lifesteal": 4,
            "hp_regen": 5.2,
            "defense": 7,
        },
        "astral_meridian_chrono": {
            "title": "TRỌN BỘ THỜI KHÔNG SƯ KINH TUYẾN NGÂN HÀ",
            "desc": "+30% Sát thương · +23% Tốc đánh · -23% Hao Mana · -26% Hồi lướt · +12.0 Mana/giây & +7 Giáp!",
            "class_id": "chronomancer",
            "dmg_bonus": 0.30,
            "haste_bonus": 0.23,
            "mana_discount": 0.23,
            "dash_cdr": 0.26,
            "mp_regen": 12.0,
            "defense": 7,
        },
    }

    # Hue-locked selective HDR emissive presets (strictly ONLY on diodes, prisms, lenses,
    # glowing equalizer bars, star crystals & thruster exhausts in M3!)
    # 100% RGB hue parity between M3 albedo palette, emissive tuple, and item glow list:
    #   cyan_core    <-> EMI_SPECTRAL_CYAN   <-> [0.40, 0.94, 1.0]
    #   magenta_core <-> EMI_NEBULA_MAGENTA  <-> [1.0, 0.50, 0.90]
    #   gold_core    <-> EMI_STARLIGHT_GOLD  <-> [1.0, 0.86, 0.36]
    #   void_core    <-> EMI_ASTRAL_VIOLET   <-> [0.76, 0.50, 1.0]
    #   lime_core    <-> EMI_COMET_LIME      <-> [0.56, 1.0, 0.42]
    #   crimson_core <-> EMI_QUASAR_CRIMSON  <-> [1.0, 0.42, 0.48]
    #   flame_core   <-> EMI_NOVA_FLAME      <-> [1.0, 0.62, 0.26]
    EMI_SPECTRAL_CYAN = {3: ((186, 250, 255), (54, 214, 250))}
    EMI_NEBULA_MAGENTA = {3: ((255, 178, 242), (228, 74, 206))}
    EMI_STARLIGHT_GOLD = {3: ((255, 244, 172), (246, 184, 48))}
    EMI_ASTRAL_VIOLET = {3: ((218, 176, 255), (152, 82, 242))}
    EMI_COMET_LIME = {3: ((200, 255, 146), (88, 234, 62))}
    EMI_QUASAR_CRIMSON = {3: ((255, 168, 174), (236, 56, 78))}
    EMI_NOVA_FLAME = {3: ((255, 218, 128), (248, 124, 36))}

    GLOW_CYAN = [0.40, 0.94, 1.0]
    GLOW_MAGENTA = [1.0, 0.50, 0.90]
    GLOW_GOLD = [1.0, 0.86, 0.36]
    GLOW_VIOLET = [0.76, 0.50, 1.0]
    GLOW_LIME = [0.56, 1.0, 0.42]
    GLOW_CRIMSON = [1.0, 0.42, 0.48]
    GLOW_NOVA = [1.0, 0.62, 0.26]

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_nebula_spectrum (Engineer — 36 Giáp total)
        # Disjoint Engineer Combo #1: boiler + plate
        # ======================================================================
        _armor_item(
            "helm_engineer_nebula_spectrum",
            "Mũ Quang Phổ Kế Tinh Vân Lam",
            "+46 Máu, +38 Mana, +9 Giáp, +11% Tốc đánh · Mũ vòm thép ngân hà lắp cụm ba thấu kính nhiễu xạ sáng lam và cặp ăng-ten lăng kính đo quang phổ tinh vân (Trọn bộ: +28% Sát thương, +1 Ô Tháp Pháo & +18% Tốc đánh).",
            "head", "engineer_nebula_spectrum",
            {"bonus_hp": 46, "bonus_mana": 38, "defense": 9, "haste_bonus": 0.11},
            GLOW_CYAN,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_SPECTRAL_CYAN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_nebula_spectrometer_helm,
        ),
        _armor_item(
            "chest_engineer_nebula_spectrum",
            "Giáp Buồng Quang Phổ Tinh Vân",
            "+66 Máu, +50 Mana, +12 Giáp, +15% Sát thương · Thân giáp thép ngân hà gắn đôi ống khuếch đại ánh sao sau vai và lõi đi-ốt thạch anh cấp năng lượng cho tháp pháo (Trọn bộ: +28% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_nebula_spectrum",
            {"bonus_hp": 66, "bonus_mana": 50, "defense": 12, "dmg_bonus": 0.15},
            GLOW_CYAN,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_SPECTRAL_CYAN, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_make_astral_chest({"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_engineer_nebula_spectrum",
            "Ủng Tấm Quang Phổ Tinh Vân",
            "+40 Máu, +34 Mana, +8 Giáp, +18% Tốc chạy, +8% Tốc đánh · Ủng giáp bạc nạm đi-ốt thạch anh bên cổ chân giữ vững bước tiến kỹ sư giữa cơn bão bụi sao (Trọn bộ: +1 Ô Tháp Pháo & +8.5 Mana/giây).",
            "legs", "engineer_nebula_spectrum",
            {"bonus_hp": 40, "bonus_mana": 34, "defense": 8, "move_bonus": 0.18, "haste_bonus": 0.08},
            GLOW_CYAN,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_make_astral_greaves({"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 02: engineer_harmonic_wave (Engineer — 38 Giáp total, DR 0.06)
        # Disjoint Engineer Combo #2: reactor + stride
        # ======================================================================
        _armor_item(
            "helm_engineer_harmonic_wave",
            "Mũ Tai Nghe Cộng Hưởng Âm Sóng",
            "+48 Máu, +44 Mana, +10 Giáp, +11% Chí mạng, +10% Tốc đánh · Mũ kỹ sư âm học bọc vàng hồng lắp đôi chụp tai lớn hiển thị vạch sóng cân bằng sáng tím hồng (Trọn bộ: +30% Sát thương, +2 Ô Tháp Pháo & Giảm 6% Sát thương nhận).",
            "head", "engineer_harmonic_wave",
            {"bonus_hp": 48, "bonus_mana": 44, "defense": 10, "crit_bonus": 0.11, "haste_bonus": 0.10},
            GLOW_MAGENTA,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "abyssal_slate"},
            EMI_NEBULA_MAGENTA, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_harmonic_headphone_helm,
        ),
        _armor_item(
            "chest_engineer_harmonic_wave",
            "Giáp Lõi Cộng Hưởng Âm Sóng",
            "+70 Máu, +54 Mana, +12 Giáp, +16% Sát thương, +9% Chí mạng · Thân giáp phủ sắc tinh vân viền vàng hồng đặt lõi cộng hưởng đồng bộ nhịp bắn cho toàn bộ tháp pháo (Trọn bộ: +30% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_harmonic_wave",
            {"bonus_hp": 70, "bonus_mana": 54, "defense": 12, "dmg_bonus": 0.16, "crit_bonus": 0.09},
            GLOW_MAGENTA,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "abyssal_slate"},
            EMI_NEBULA_MAGENTA, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_make_astral_chest({"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_engineer_harmonic_wave",
            "Ủng Lướt Sóng Cộng Hưởng Tinh Vân",
            "+42 Máu, +8 Giáp, +19% Tốc chạy, +9% Chí mạng · Ủng nhẹ viền vàng hồng gắn vây khuếch âm giúp kỹ sư lướt nhanh theo nhịp sóng cộng hưởng (Trọn bộ: +30% Sát thương & +18% Tốc đánh).",
            "legs", "engineer_harmonic_wave",
            {"bonus_hp": 42, "defense": 8, "move_bonus": 0.19, "crit_bonus": 0.09},
            GLOW_MAGENTA,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "abyssal_slate"},
            EMI_NEBULA_MAGENTA, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_make_astral_greaves({"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 03: engineer_starlight_observatory (Flagship Engineer — 39 Giáp, DR 0.08)
        # Disjoint Engineer Combo #3: cloak + servo
        # ======================================================================
        _armor_item(
            "helm_engineer_starlight_observatory",
            "Mũ Đài Thiên Văn Thấu Kính Ánh Sao",
            "+54 Máu, +52 Mana, +10 Giáp, +13% Chí mạng, +12% Tốc đánh · Mũ chỉ huy đài thiên văn xẻ rãnh vòm vàng nâng ống kính viễn vọng ánh sao khóa chuẩn quỹ đạo hỏa lực (Trọn bộ: +33% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_starlight_observatory",
            {"bonus_hp": 54, "bonus_mana": 52, "defense": 10, "crit_bonus": 0.13, "haste_bonus": 0.12},
            GLOW_GOLD,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_STARLIGHT_GOLD, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_observatory_lens_visor_helm,
        ),
        _armor_item(
            "chest_engineer_starlight_observatory",
            "Áo Choàng Khung Sao Đài Thiên Văn",
            "+74 Máu, +62 Mana, +13 Giáp, +17% Sát thương, +11% Tốc đánh · Áo giáp cổ cao xanh ánh sao nạm khung thiên văn vàng ròng chỉ huy đồng loạt dàn tháp pháo tinh cầu (Trọn bộ: +33% Sát thương & Giảm 8% Sát thương nhận).",
            "body", "engineer_starlight_observatory",
            {"bonus_hp": 74, "bonus_mana": 62, "defense": 13, "dmg_bonus": 0.17, "haste_bonus": 0.11},
            GLOW_GOLD,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_STARLIGHT_GOLD, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=13.0,
            build_fn=_make_astral_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_engineer_starlight_observatory",
            "Ủng Trợ Lực Quỹ Đạo Đài Thiên Văn",
            "+46 Máu, +40 Mana, +8 Giáp, +19% Tốc chạy, +10% Tốc đánh · Ủng gắn thanh trợ lực vàng dẫn truyền ánh sao giữ thăng bằng chuẩn xác trong từng bước di chuyển (Trọn bộ: +33% Sát thương & +10.0 Mana/giây).",
            "legs", "engineer_starlight_observatory",
            {"bonus_hp": 46, "bonus_mana": 40, "defense": 8, "move_bonus": 0.19, "haste_bonus": 0.10},
            GLOW_GOLD,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_STARLIGHT_GOLD, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
            build_fn=_make_astral_greaves({"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 04: constellation_vanguard_melee (Melee — 42 Giáp total, DR 0.07)
        # ======================================================================
        _armor_item(
            "helm_constellation_vanguard_melee",
            "Đại Mũ Kỵ Sĩ Chòm Sao Tiên Phong",
            "+58 Máu, +11 Giáp, +12% Sát thương, Hút 2 Máu · Đại mũ thép tinh tú dựng vương miện năm tia sao vàng thái dương rực sáng khe nhìn chữ thập lửa tân tinh (Trọn bộ: +29% Sát thương Cận Chiến, Hút 4 Máu & Giảm 7% Sát thương nhận).",
            "head", "constellation_vanguard_melee",
            {"bonus_hp": 58, "defense": 11, "dmg_bonus": 0.12, "lifesteal": 2},
            GLOW_NOVA,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "abyssal_slate", 2: "solar_gold", 3: "flame_core", 4: "chrono_navy"},
            EMI_NOVA_FLAME, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_constellation_knight_greathelm,
        ),
        _armor_item(
            "chest_constellation_vanguard_melee",
            "Trọng Giáp Chòm Sao Tiên Phong",
            "+82 Máu, +15 Giáp, +16% Sát thương, +11% Tốc đánh · Trọng giáp thép đen rèn từ tinh thạch viền vàng thái dương chống chịu sức công phá kinh thiên nơi tiền tuyến (Trọn bộ: +29% Sát thương & Hút 4 Máu).",
            "body", "constellation_vanguard_melee",
            {"bonus_hp": 82, "defense": 15, "dmg_bonus": 0.16, "haste_bonus": 0.11},
            GLOW_NOVA,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "abyssal_slate", 2: "solar_gold", 3: "flame_core", 4: "chrono_navy"},
            EMI_NOVA_FLAME, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_make_astral_chest({"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_constellation_vanguard_melee",
            "Ủng Trọng Giáp Chòm Sao Tiên Phong",
            "+50 Máu, +9 Giáp, +16% Tốc chạy, +10% Tốc đánh · Ủng tấm rèn dày nạm đi-ốt lửa tân tinh dặm bước xung phong xé toạc đội hình kẻ địch (Trọn bộ: +29% Sát thương & +19% Tốc đánh).",
            "legs", "constellation_vanguard_melee",
            {"bonus_hp": 50, "defense": 9, "move_bonus": 0.16, "haste_bonus": 0.10},
            GLOW_NOVA,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "abyssal_slate", 2: "solar_gold", 3: "flame_core", 4: "chrono_navy"},
            EMI_NOVA_FLAME, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
            build_fn=_make_astral_greaves({"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 05: quasar_marksman_ranger (Ranger — 36 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_quasar_marksman_ranger",
            "Mũ Trùm Ống Ngắm Chuẩn Tinh",
            "+42 Máu, +9 Giáp, +15% Chí mạng, +12% Tốc chạy · Mũ trùm xanh tinh hà gắn ống đo cự ly lăng kính bên mắt phải giúp xạ thủ bắn xuyên màn tinh vân không lệch một ly (Trọn bộ: +29% Sát thương Tầm Xa & +22% Chí mạng).",
            "head", "quasar_marksman_ranger",
            {"bonus_hp": 42, "defense": 9, "crit_bonus": 0.15, "move_bonus": 0.12},
            GLOW_CYAN,
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_quasar_rangefinder_helm,
        ),
        _armor_item(
            "chest_quasar_marksman_ranger",
            "Áo Choàng Xạ Thủ Chuẩn Tinh",
            "+56 Máu, +12 Giáp, +16% Sát thương, +11% Chí mạng · Áo choàng lụa tinh hà viền bạc nhẹ gọn bảo vệ xạ thủ và tăng độ chuẩn xác ở cự ly xa nhất (Trọn bộ: +29% Sát thương & +20% Tốc chạy).",
            "body", "quasar_marksman_ranger",
            {"bonus_hp": 56, "defense": 12, "dmg_bonus": 0.16, "crit_bonus": 0.11},
            GLOW_CYAN,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_make_astral_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE}),
        ),
        _armor_item(
            "greaves_quasar_marksman_ranger",
            "Ủng Lướt Quang Phổ Chuẩn Tinh",
            "+38 Máu, +8 Giáp, +21% Tốc chạy, +9% Chí mạng · Ủng da phủ sắc tinh hà gắn vây định hướng giúp xạ thủ đổi góc bắn chớp nhoáng giữa không trung (Trọn bộ: +29% Sát thương & +22% Chí mạng).",
            "legs", "quasar_marksman_ranger",
            {"bonus_hp": 38, "defense": 8, "move_bonus": 0.21, "crit_bonus": 0.09},
            GLOW_CYAN,
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
            build_fn=_make_astral_greaves({"greave_style": "stride", "relief": RELIEF_BROCADE}),
        ),

        # ======================================================================
        # SET 06: nebula_archmage_mage (Mage — 33 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_nebula_archmage_mage",
            "Mũ Trùm Đại Pháp Sư Tinh Vân",
            "+42 Máu, +88 Mana, +8 Giáp, -15% Hao Mana · Mũ trùm nhung tím tinh vân viền lụa trắng ngà cài vương miện trăng khuyết vàng nạm ba tinh thể tinh vân tỏa sáng huyền bí (Trọn bộ: +32% Sát thương Phép & +17.0 Mana/giây).",
            "head", "nebula_archmage_mage",
            {"bonus_hp": 42, "bonus_mana": 88, "defense": 8, "mana_discount": 0.15},
            GLOW_VIOLET,
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "void_purple", 2: "gold", 3: "void_core", 4: "paladin_ivory"},
            EMI_ASTRAL_VIOLET, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nebula_archmage_hood_helm,
        ),
        _armor_item(
            "chest_nebula_archmage_mage",
            "Pháp Bào Tinh Vân Đại Pháp Sư",
            "+56 Máu, +108 Mana, +11 Giáp, +17% Sát thương, +9.5 Mana/giây · Pháp bào nhung vũ trụ thêu chòm sao vàng dẫn dắt dòng pháp lực tinh vân cuồn cuộn bất tận (Trọn bộ: +32% Sát thương & -25% Hao Mana).",
            "body", "nebula_archmage_mage",
            {"bonus_hp": 56, "bonus_mana": 108, "defense": 11, "dmg_bonus": 0.17, "mp_regen": 9.5},
            GLOW_VIOLET,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "void_purple", 2: "gold", 3: "void_core", 4: "paladin_ivory"},
            EMI_ASTRAL_VIOLET, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
            build_fn=_make_astral_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE}),
        ),
        _armor_item(
            "greaves_nebula_archmage_mage",
            "Giáp Chân Bước Tinh Vân Pháp Sư",
            "+38 Máu, +74 Mana, +8 Giáp, +18% Tốc chạy, -12% Hao Mana · Giáp chân thêu chỉ vàng khảm tinh thạch tím nhẹ nhàng nâng bước đại pháp sư vượt qua biển sao (Trọn bộ: +32% Sát thương & +17.0 Mana/giây).",
            "legs", "nebula_archmage_mage",
            {"bonus_hp": 38, "bonus_mana": 74, "defense": 8, "move_bonus": 0.18, "mana_discount": 0.12},
            GLOW_VIOLET,
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "void_purple", 2: "gold", 3: "void_core", 4: "paladin_ivory"},
            EMI_ASTRAL_VIOLET, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_make_astral_greaves({"greave_style": "default", "relief": RELIEF_BROCADE}),
        ),

        # ======================================================================
        # SET 07: constellation_choir_summoner (Summoner — 36 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_constellation_choir_summoner",
            "Vương Miện Lăng Kính Hợp Xướng Ngân Hà",
            "+42 Máu, +72 Mana, +9 Giáp, +1 Ô Linh Thú, +15% Sát thương · Mũ vương miện vàng hồng xòe năm mũi tinh thể ánh sao kết hợp đôi cánh tai ngà trắng triệu gọi linh thú ngân hà (Trọn bộ: +31% Sát thương & +2 Ô Linh Thú).",
            "head", "constellation_choir_summoner",
            {"bonus_hp": 42, "bonus_mana": 72, "defense": 9, "summon_slots": 1, "dmg_bonus": 0.15},
            GLOW_GOLD,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "hachiware_blue", 2: "rose_gold", 3: "gold_core", 4: "paladin_ivory"},
            EMI_STARLIGHT_GOLD, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_prismatic_crystal_tiara_helm,
        ),
        _armor_item(
            "chest_constellation_choir_summoner",
            "Chiến Giáp Hợp Xướng Ngân Hà",
            "+58 Máu, +90 Mana, +12 Giáp, +2 Ô Linh Thú, +17% Sát thương · Chiến giáp lam ngọc khảm lõi sao vàng khuếch đại hòa âm triệu hồi giữa tinh không (Trọn bộ: +2 Ô Linh Thú & +15.0 Mana/giây).",
            "body", "constellation_choir_summoner",
            {"bonus_hp": 58, "bonus_mana": 90, "defense": 12, "summon_slots": 2, "dmg_bonus": 0.17},
            GLOW_GOLD,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "hachiware_blue", 2: "rose_gold", 3: "gold_core", 4: "paladin_ivory"},
            EMI_STARLIGHT_GOLD, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
            build_fn=_make_astral_chest({"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_constellation_choir_summoner",
            "Giáp Chân Nhịp Sao Hợp Xướng",
            "+38 Máu, +64 Mana, +8 Giáp, +1 Ô Linh Thú, +18% Tốc chạy · Giáp chân gắn khớp trợ lực vàng hồng đồng bộ tốc độ với binh đoàn tinh linh vũ trụ (Trọn bộ: +31% Sát thương & +2 Ô Linh Thú).",
            "legs", "constellation_choir_summoner",
            {"bonus_hp": 38, "bonus_mana": 64, "defense": 8, "summon_slots": 1, "move_bonus": 0.18},
            GLOW_GOLD,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "hachiware_blue", 2: "rose_gold", 3: "gold_core", 4: "paladin_ivory"},
            EMI_STARLIGHT_GOLD, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
            build_fn=_make_astral_greaves({"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 08: eclipse_sonata_rogue (Rogue — 37 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_eclipse_sonata_rogue",
            "Mũ Khuyết Bạc Dạ Khúc Nhật Thực",
            "+40 Máu, +9 Giáp, +15% Chí mạng, -19% Hồi lướt · Mũ trùm chàm đêm ôm cặp lưỡi trăng khuyết bạc hai bên má và ánh mắt cảm biến đỏ thẫm lặng lẽ tiếp cận con mồi (Trọn bộ: +30% Sát thương Ám Sát & -28% Hồi lướt).",
            "head", "eclipse_sonata_rogue",
            {"bonus_hp": 40, "defense": 9, "crit_bonus": 0.15, "dash_cdr": 0.19},
            GLOW_CRIMSON,
            "helm", {"helm_style": "hood", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "crimson_core", 4: "obsidian"},
            EMI_QUASAR_CRIMSON, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_eclipse_crescent_cowl_helm,
        ),
        _armor_item(
            "chest_eclipse_sonata_rogue",
            "Giáp Ảnh Đêm Dạ Khúc Nhật Thực",
            "+52 Máu, +12 Giáp, +16% Sát thương, +12% Chí mạng · Giáp ôm sát dệt lụa tối màu nẹp sống bạc sắc gọn tăng tốc độ xoay chuyển trong khoảnh khắc nhật thực (Trọn bộ: +30% Sát thương & +23% Tốc chạy).",
            "body", "eclipse_sonata_rogue",
            {"bonus_hp": 52, "defense": 12, "dmg_bonus": 0.16, "crit_bonus": 0.12},
            GLOW_CRIMSON,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "crimson_core", 4: "obsidian"},
            EMI_QUASAR_CRIMSON, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_make_astral_chest({"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_eclipse_sonata_rogue",
            "Ủng Vô Thanh Dạ Khúc Nhật Thực",
            "+36 Máu, +9 Giáp, +23% Tốc chạy, -21% Hồi lướt · Ủng mảnh nhẹ khảm tinh thạch đỏ chuẩn tinh giúp sát thủ lướt xuyên bóng tối tung đòn kết liễu (Trọn bộ: +30% Sát thương & -28% Hồi lướt).",
            "legs", "eclipse_sonata_rogue",
            {"bonus_hp": 36, "defense": 9, "move_bonus": 0.23, "dash_cdr": 0.21},
            GLOW_CRIMSON,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "rogue_indigo", 2: "silver", 3: "crimson_core", 4: "obsidian"},
            EMI_QUASAR_CRIMSON, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
            build_fn=_make_astral_greaves({"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 09: celestial_aegis_paladin (Paladin Tank Cap — 44 Giáp, 0.19 DR)
        # ======================================================================
        _armor_item(
            "helm_celestial_aegis_paladin",
            "Đại Mũ Thánh Kỵ Sĩ Khiên Sao",
            "+68 Máu, +12 Giáp, +4.2 Máu/giây · Đại mũ bạch ngọc viền vàng ròng dựng mào thánh đường và đôi cánh kim loại bảo hộ Thánh Kỵ Sĩ nơi tuyến đầu (Trọn bộ: +8 Giáp, Giảm 10% Sát thương nhận & Phản đòn 66%).",
            "head", "celestial_aegis_paladin",
            {"bonus_hp": 68, "defense": 12, "hp_regen": 4.2},
            GLOW_GOLD,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "starlight_blue"},
            EMI_STARLIGHT_GOLD, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
            build_fn=_sculpt_celestial_paladin_greathelm,
        ),
        _armor_item(
            "chest_celestial_aegis_paladin",
            "Đại Giáp Tấm Thánh Kỵ Sĩ Thiên Hà",
            "+94 Máu, +15 Giáp, Phản đòn 34%, Giảm 9% Sát thương nhận · Đại giáp bạch ngọc viền vàng ánh sao rèn dày kiên cố làm bức tường thành bất khả xâm phạm của Thánh Kỵ Sĩ (Trọn bộ: +8 Giáp & +6.2 Máu/giây).",
            "body", "celestial_aegis_paladin",
            {"bonus_hp": 94, "defense": 15, "thorns_pct": 0.34, "dmg_reduction": 0.09},
            GLOW_GOLD,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "starlight_blue"},
            EMI_STARLIGHT_GOLD, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
            build_fn=_make_astral_chest({"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_celestial_aegis_paladin",
            "Ủng Đại Giáp Thánh Kỵ Sĩ Thiên Hà",
            "+60 Máu, +9 Giáp, +16% Tốc chạy, Phản đòn 28% · Ủng giáp tấm bạch ngọc khảm sao vàng giữ vững lập trường Thánh Kỵ Sĩ phản ngược mọi cuồng kích (Trọn bộ: +8 Giáp & Phản đòn 66%).",
            "legs", "celestial_aegis_paladin",
            {"bonus_hp": 60, "defense": 9, "move_bonus": 0.16, "thorns_pct": 0.28},
            GLOW_GOLD,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "starlight_blue"},
            EMI_STARLIGHT_GOLD, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_make_astral_greaves({"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # SET 10: orpheus_symphony_bard (Bard — 32 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_orpheus_symphony_bard",
            "Mũ Hai Vành Nhạc Trưởng Thiên Cầm",
            "+38 Máu, +58 Mana, +8 Giáp, +14% Tốc đánh · Mũ hai vành nhung đỏ tía viền trắng ngà đính huy hiệu tinh thể sao tỏa sáng dẫn nhịp đại giao hưởng giữa ngân hà (Trọn bộ: +27% Sát thương, +22% Tốc đánh & +21% Tốc chạy).",
            "head", "orpheus_symphony_bard",
            {"bonus_hp": 38, "bonus_mana": 58, "defense": 8, "haste_bonus": 0.14},
            GLOW_MAGENTA,
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "gold", 3: "magenta_core", 4: "paladin_ivory", 5: "royal_velvet"},
            EMI_NEBULA_MAGENTA, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_conductor_bicorne_helm,
        ),
        _armor_item(
            "chest_orpheus_symphony_bard",
            "Lễ Phục Nhạc Trưởng Giao Hưởng",
            "+50 Máu, +80 Mana, +10 Giáp, +15% Sát thương, +12% Tốc đánh · Lễ phục nhung tinh vân nẹp chỉ vàng vang vọng âm hưởng cổ vũ toàn đội trên chiến trường vũ trụ (Trọn bộ: +5.8 Máu/giây & +10.5 Mana/giây).",
            "body", "orpheus_symphony_bard",
            {"bonus_hp": 50, "bonus_mana": 80, "defense": 10, "dmg_bonus": 0.15, "haste_bonus": 0.12},
            GLOW_MAGENTA,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_NEBULA_MAGENTA, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
            build_fn=_make_astral_chest({"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN}),
        ),
        _armor_item(
            "greaves_orpheus_symphony_bard",
            "Ủng Vũ Khúc Nhạc Trưởng Thiên Cầm",
            "+36 Máu, +56 Mana, +8 Giáp, +20% Tốc chạy, +11% Tốc đánh · Ủng lễ phục thanh thoát lướt theo từng nhịp phách ngân vang giữa biển sao (Trọn bộ: +27% Sát thương & +22% Tốc đánh).",
            "legs", "orpheus_symphony_bard",
            {"bonus_hp": 36, "bonus_mana": 56, "defense": 8, "move_bonus": 0.20, "haste_bonus": 0.11},
            GLOW_MAGENTA,
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_NEBULA_MAGENTA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
            build_fn=_make_astral_greaves({"greave_style": "stride", "relief": RELIEF_HARLEQUIN}),
        ),

        # ======================================================================
        # SET 11: stardust_alchemist_reaper (Alchemist / Reaper — 35 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_stardust_alchemist_reaper",
            "Mũ Chưng Cất Bụi Sao Giả Kim",
            "+44 Máu, +48 Mana, +9 Giáp, +22% Hiệu lực Bình Thuốc · Mũ vòm ngọc bích nối đôi bầu thủy tinh chứa tinh chất sao chổi xanh lục hai bên thái dương và cặp kính lục giác (Trọn bộ: +29% Sát thương, +44% Hiệu lực Bình Thuốc & Hút 4 Máu).",
            "head", "stardust_alchemist_reaper",
            {"bonus_hp": 44, "bonus_mana": 48, "defense": 9, "potion_boost": 0.22},
            GLOW_LIME,
            "helm", {"helm_style": "goggles", "relief": RELIEF_BONE_VEIN},
            {1: "jade", 2: "brass", 3: "lime_core", 4: "abyssal_slate"},
            EMI_COMET_LIME, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_comet_distiller_helm,
        ),
        _armor_item(
            "chest_stardust_alchemist_reaper",
            "Giáp Lò Bụi Sao Giả Kim Vũ Trụ",
            "+60 Máu, +64 Mana, +11 Giáp, +16% Sát thương, +3.6 Máu/giây · Giáp giả kim tích hợp lò ngưng tụ bụi sao chổi chiết xuất dược chất hồi sinh và thu hoạch sinh khí (Trọn bộ: +29% Sát thương & +44% Hiệu lực Bình Thuốc).",
            "body", "stardust_alchemist_reaper",
            {"bonus_hp": 60, "bonus_mana": 64, "defense": 11, "dmg_bonus": 0.16, "hp_regen": 3.6},
            GLOW_LIME,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN},
            {1: "jade", 2: "brass", 3: "lime_core", 4: "abyssal_slate"},
            EMI_COMET_LIME, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_make_astral_chest({"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN}),
        ),
        _armor_item(
            "greaves_stardust_alchemist_reaper",
            "Ủng Tụ Khí Bụi Sao Vũ Trụ",
            "+40 Máu, +44 Mana, +8 Giáp, +18% Tốc chạy, Hút 2 Máu · Ủng bọc đồng ngọc bích dẫn truyền tinh chất bụi sao bồi bổ sinh lực sau mỗi đòn đánh (Trọn bộ: +44% Hiệu lực Bình Thuốc & +5.2 Máu/giây).",
            "legs", "stardust_alchemist_reaper",
            {"bonus_hp": 40, "bonus_mana": 44, "defense": 8, "move_bonus": 0.18, "lifesteal": 2},
            GLOW_LIME,
            "greaves", {"greave_style": "default", "relief": RELIEF_BONE_VEIN},
            {1: "jade", 2: "brass", 3: "lime_core", 4: "abyssal_slate"},
            EMI_COMET_LIME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_make_astral_greaves({"greave_style": "default", "relief": RELIEF_BONE_VEIN}),
        ),

        # ======================================================================
        # SET 12: astral_meridian_chrono (Chronomancer — 38 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_astral_meridian_chrono",
            "Mũ Vòm Kinh Tuyến Xung Tinh",
            "+46 Máu, +78 Mana, +10 Giáp, +14% Tốc đánh, -14% Hao Mana · Mũ thời không xanh đêm đóng vòm hoàng đạo vàng hồng sau gáy và mặt đồng hồ xung tinh tỏa ánh lam (Trọn bộ: +30% Sát thương & +23% Tốc đánh).",
            "head", "astral_meridian_chrono",
            {"bonus_hp": 46, "bonus_mana": 78, "defense": 10, "haste_bonus": 0.14, "mana_discount": 0.14},
            GLOW_CYAN,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "rose_gold", 3: "cyan_core", 4: "silver"},
            EMI_SPECTRAL_CYAN, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_pulsar_astrolabe_helm,
        ),
        _armor_item(
            "chest_astral_meridian_chrono",
            "Chiến Giáp Kinh Tuyến Ngân Hà",
            "+62 Máu, +98 Mana, +13 Giáp, +17% Sát thương, +9.0 Mana/giây · Chiến giáp khảm lõi xung tinh điều chỉnh nhịp thời gian giúp thi triển kỹ năng liên hoàn không ngừng nghỉ (Trọn bộ: +30% Sát thương & -26% Hồi lướt).",
            "body", "astral_meridian_chrono",
            {"bonus_hp": 62, "bonus_mana": 98, "defense": 13, "dmg_bonus": 0.17, "mp_regen": 9.0},
            GLOW_CYAN,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "rose_gold", 3: "cyan_core", 4: "silver"},
            EMI_SPECTRAL_CYAN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_make_astral_chest({"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR}),
        ),
        _armor_item(
            "greaves_astral_meridian_chrono",
            "Giáp Chân Nhịp Xung Tinh Ngân Hà",
            "+42 Máu, +64 Mana, +8 Giáp, +19% Tốc chạy, -18% Hồi lướt · Giáp chân cơ khí khắc kinh tuyến vàng hồng rút ngắn độ trễ giữa mỗi cú lướt xuyên không gian (Trọn bộ: +23% Tốc đánh & -23% Hao Mana).",
            "legs", "astral_meridian_chrono",
            {"bonus_hp": 42, "bonus_mana": 64, "defense": 8, "move_bonus": 0.19, "dash_cdr": 0.18},
            GLOW_CYAN,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "rose_gold", 3: "cyan_core", 4: "silver"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_make_astral_greaves({"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR}),
        ),

        # ======================================================================
        # 15 ENGINEER SPECTRAL / ACOUSTIC ACCESSORIES & TIER-3 WINGS (#37 .. #51)
        # Strict turret_slots cap: EXACTLY 3 accessories (+1 each):
        #   acc_spectral_spectrometer_goggles (+1), acc_harmonic_equalizer_belt (+1),
        #   acc_nebula_relay_bandolier (+1).
        # Tier-3 Astral Wings / Jetpack (2 of 4 total wings in Part B):
        #   acc_prismatic_acoustic_glider_wings (Bậc 3),
        #   acc_nebula_synth_jetpack (Bậc 3).
        # ======================================================================
        _acc_item(
            "acc_spectral_spectrometer_goggles",
            "Kính Quang Phổ Tinh Vân Đa Lăng Kính",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +19% Sát thương & +17% Chí mạng với tròng lăng kính lục giác kết hợp tháp ba thấu kính quay phân tích chính xác điểm yếu kẻ địch!",
            {"turret_slots": 1, "dmg_bonus": 0.19, "crit_bonus": 0.17},
            GLOW_CYAN,
            "emblem_ring", {"form": "monocle"},
            {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_spectral_spectrometer_goggles,
        ),
        _acc_item(
            "acc_harmonic_equalizer_belt",
            "Thắt Lưng Cân Bằng Sóng Âm Tinh Vân",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +21% Tốc đánh & +18% Sát thương từ mặt khóa năm vạch cân bằng tần số sáng tím hồng kết nối đôi tụ điện hông khuếch đại tốc độ bắn!",
            {"turret_slots": 1, "haste_bonus": 0.21, "dmg_bonus": 0.18},
            GLOW_MAGENTA,
            "emblem_ring", {"form": "medallion"},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "abyssal_slate"},
            EMI_NEBULA_MAGENTA, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_harmonic_equalizer_belt,
        ),
        _acc_item(
            "acc_nebula_relay_bandolier",
            "Dây Đeo Chéo Trạm Tiếp Sóng Tinh Vân",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +21% Sát thương & +16% Tốc chạy với dây đeo chéo gắn ba ống tiếp sóng tinh thể thạch anh duy trì kết nối không gián đoạn tới dàn tháp pháo!",
            {"turret_slots": 1, "dmg_bonus": 0.21, "move_bonus": 0.16},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "leather_dark"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_nebula_relay_bandolier,
        ),
        _acc_item(
            "acc_prismatic_acoustic_glider_wings",
            "Đôi Cánh Lượn Quang Phổ Cộng Hưởng",
            "Phụ kiện Bay Tinh Vân (Bậc 3 Tế Đàn Cổ): Đôi cánh lượn hợp kim ngân hà xếp lá phản âm gắn dãy lăng kính thạch anh sáng lam dọc sống cánh, Nhảy Đôi, +37% Tốc chạy, +17% Tốc đánh & +9 Giáp!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.37, "haste_bonus": 0.17, "defense": 9},
            GLOW_CYAN,
            "wings", {"jetpack": False, "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "dark_steel", 5: "silver"},
            EMI_SPECTRAL_CYAN, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_prismatic_acoustic_glider_wings,
        ),
        _acc_item(
            "acc_nebula_synth_jetpack",
            "Động Cơ Phản Lực Giao Hưởng Tinh Vân",
            "Phụ kiện Bay Tinh Vân (Bậc 3 Tế Đàn Cổ): Bộ động cơ phản lực đôi nẹp vàng hồng tích hợp bảng cân bằng sóng âm và luồng đẩy hồng ngoại mạnh mẽ, Nhảy Đôi, +38% Tốc chạy, +18% Sát thương & +16% Chí mạng!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.38, "dmg_bonus": 0.18, "crit_bonus": 0.16},
            GLOW_MAGENTA,
            "wings", {"jetpack": True, "relief": RELIEF_FLUTED_ARMOR},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
            EMI_NEBULA_MAGENTA, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nebula_synth_jetpack,
        ),
        _acc_item(
            "acc_constellation_pocket_astrolabe",
            "Tinh Bàn Bỏ Túi Chòm Sao Cổ",
            "Phụ kiện Kỹ Sư: +23% Chí mạng, +18% Sát thương & +13% Tốc đánh từ chiếc đĩa tinh bàn vàng khắc lưới chòm sao kèm thanh ngắm và bốn viên ngọc chỉ phương rực sáng!",
            {"crit_bonus": 0.23, "dmg_bonus": 0.18, "haste_bonus": 0.13},
            GLOW_GOLD,
            "emblem_ring", {"form": "watch"},
            {1: "chrono_navy", 2: "gold", 3: "gold_core", 4: "dark_steel"},
            EMI_STARLIGHT_GOLD, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_constellation_pocket_astrolabe,
        ),
        _acc_item(
            "acc_prism_array_gauntlet",
            "Găng Tay Quang Phổ Lăng Kính Tinh Vân",
            "Phụ kiện Kỹ Sư: +54% Sức đào khoáng sản, +19% Tốc đánh, +14% Tốc chạy & +12% Chí mạng tích hợp dãy ba mũi lăng kính hội tụ dọc cẳng tay cắt ngọt mọi tầng đá tinh thể!",
            {"mine_bonus": 0.54, "haste_bonus": 0.19, "move_bonus": 0.14, "crit_bonus": 0.12},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "obsidian"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_prism_array_gauntlet,
        ),
        _acc_item(
            "acc_star_stride_boots",
            "Ủng Bước Sao Quang Phổ Ngân Hà",
            "Phụ kiện Kỹ Sư: +32% Tốc chạy, Mở khóa Nhảy Đôi nhờ cụm đẩy ánh sao sau gót và đôi vây vàng cắt gió, -26% Hồi lướt & +9 Giáp!",
            {"move_bonus": 0.32, "double_jump": 1, "dash_cdr": 0.26, "defense": 9},
            GLOW_GOLD,
            "emblem_ring", {"form": "boot"},
            {1: "chrono_navy", 2: "gold", 3: "gold_core", 4: "abyssal_slate"},
            EMI_STARLIGHT_GOLD, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_star_stride_boots,
        ),
        _acc_item(
            "acc_angled_prism_plate_shield",
            "Khiên Tấm Lăng Kính Khúc Xạ Góc",
            "Phụ kiện Kỹ Sư: +13 Giáp, -28% Hồi lướt, Giảm 6% Sát thương nhận & húc văng kẻ địch bằng ba lưỡi lăng kính thạch anh nghiêng góc gây 72 Sát thương xung kích!",
            {"defense": 13, "dash_bash": 72, "dash_cdr": 0.28, "dmg_reduction": 0.06},
            GLOW_CYAN,
            "shield_acc", {"shape": "buckler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_SPECTRAL_CYAN, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_angled_prism_plate_shield,
        ),
        _acc_item(
            "acc_observatory_bulwark_dome",
            "Đại Khiên Vòm Đài Thiên Văn",
            "Phụ kiện Phòng Thủ Kỹ Sư: +15 Giáp, +85 Máu, Giảm 8% Sát thương nhận & Phản đòn 42% từ tấm cửa vòm đài thiên văn nẹp ray vàng bừng sáng khe ánh sao!",
            {"defense": 15, "bonus_hp": 85, "dmg_reduction": 0.08, "thorns_pct": 0.42},
            GLOW_GOLD,
            "shield_acc", {"shape": "aegis", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_STARLIGHT_GOLD, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_observatory_bulwark_dome,
        ),
        _acc_item(
            "acc_acoustic_resonator_pauldron",
            "Giáp Vai Cộng Hưởng Sóng Ngân Hà",
            "Phụ kiện Kỹ Sư: +13 Giáp, +90 Máu, hồi +4.8 Máu/giây & Giảm 6% Sát thương nhận với tầng giáp vai thép sao dựng vây phát sóng ba đi-ốt bảo hộ!",
            {"defense": 13, "bonus_hp": 90, "hp_regen": 4.8, "dmg_reduction": 0.06},
            GLOW_CYAN,
            "shield_acc", {"shape": "heater"},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_SPECTRAL_CYAN, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_acoustic_resonator_pauldron,
        ),
        _acc_item(
            "acc_waveform_amp_bracer",
            "Vòng Tay Khuếch Đại Tần Số Tinh Vân",
            "Phụ kiện Kỹ Sư: +20% Sát thương, Hút 3 Máu, +17% Tốc đánh & hồi +3.4 Máu/giây với đôi vòng sóng cộng hưởng hồng sáng rực xoay quanh cổ tay bọc vàng hồng!",
            {"dmg_bonus": 0.20, "lifesteal": 3, "haste_bonus": 0.17, "hp_regen": 3.4},
            GLOW_MAGENTA,
            "emblem_ring", {"form": "medallion"},
            {1: "royal_velvet", 2: "rose_gold", 3: "magenta_core", 4: "obsidian"},
            EMI_NEBULA_MAGENTA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_waveform_amp_bracer,
        ),
        _acc_item(
            "acc_spectral_battery_pack",
            "Bình Tích Điện Quang Phổ Tinh Vân",
            "Phụ kiện Kỹ Sư: +95 Mana tối đa, +11.5 Mana/giây Hồi Mana, -24% Hao Mana & +13% Tốc đánh từ hộp nguồn hắc diện chứa ba ống năng lượng tinh vân sáng tím!",
            {"bonus_mana": 95, "mp_regen": 11.5, "mana_discount": 0.24, "haste_bonus": 0.13},
            GLOW_VIOLET,
            "emblem_ring", {"form": "medallion"},
            {1: "abyssal_slate", 2: "brass", 3: "void_core", 4: "obsidian"},
            EMI_ASTRAL_VIOLET, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_spectral_battery_pack,
        ),
        _acc_item(
            "acc_quasar_calibration_caliper",
            "Thước Kẹp Đo Quang Phổ Chuẩn Tinh",
            "Phụ kiện Kỹ Sư: +20% Chí mạng, +42% Sức đào khoáng sản, +18% Sát thương & +8 Giáp từ đôi càng đo đồng thau kẹp chặt viên tinh thể chuẩn tinh hiệu chỉnh từng đường cắt!",
            {"crit_bonus": 0.20, "mine_bonus": 0.42, "dmg_bonus": 0.18, "defense": 8},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "brass", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_quasar_calibration_caliper,
        ),
        _acc_item(
            "acc_starlight_anchor_greaves",
            "Ủng Neo Trọng Lực Đài Thiên Văn",
            "Phụ kiện Kỹ Sư: +29% Tốc chạy, -25% Hồi lướt, +40% Sức đào khoáng sản & +10 Giáp với đế móng neo tam giác và trụ đẩy nhiệt tân tinh bám chắc mọi địa hình!",
            {"move_bonus": 0.29, "dash_cdr": 0.25, "mine_bonus": 0.40, "defense": 10},
            GLOW_NOVA,
            "emblem_ring", {"form": "boot"},
            {1: "abyssal_slate", 2: "solar_gold", 3: "flame_core", 4: "dark_steel"},
            EMI_NOVA_FLAME, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_starlight_anchor_greaves,
        ),

        # ======================================================================
        # 15 MULTI-CLASS ASTRAL & MAESTRO ACCESSORIES & TIER-4 WINGS (#52 .. #66)
        # Covers ALL 10 non-Engineer classes (melee, ranger, mage, summoner,
        # rogue, paladin, bard, alchemist, reaper, chronomancer)
        # + 3 Universal Mobility / Bulwark / Auto-Mana + 2x Tier-4 Astral Wings!
        # ======================================================================
        _acc_item(
            "acc_constellation_gauntlet_crest",
            "Hộ Uyển Móng Sao Tiên Phong",
            "Phụ kiện Chiến Binh: +23% Sát thương, Hút 4 Máu cận chiến, +16% Tốc đánh & +10 Giáp với hộ uyển thép dựng bốn mũi nanh sao vàng ròng ôm lõi lửa tân tinh!",
            {"dmg_bonus": 0.23, "lifesteal": 4, "haste_bonus": 0.16, "defense": 10},
            GLOW_NOVA,
            "emblem_ring", {"form": "medallion"},
            {1: "abyssal_slate", 2: "solar_gold", 3: "flame_core", 4: "chrono_navy"},
            EMI_NOVA_FLAME, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_constellation_gauntlet_crest,
        ),
        _acc_item(
            "acc_quasar_prism_quiver",
            "Ống Tên Lăng Kính Chuẩn Tinh",
            "Phụ kiện Xạ Thủ: +24% Chí mạng, +20% Sát thương tầm xa & +16% Tốc chạy chứa bốn mũi tên pha lê lăng kính phát sáng dẫn chuẩn đường bay xuyên thiên hà!",
            {"crit_bonus": 0.24, "dmg_bonus": 0.20, "move_bonus": 0.16},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "obsidian", 5: "paladin_ivory"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_quasar_prism_quiver,
        ),
        _acc_item(
            "acc_nebula_star_brooch",
            "Trâm Cài Tinh Thạch Tinh Vân",
            "Phụ kiện Pháp Sư: +95 Mana tối đa, -25% Hao Mana, +11.5 Mana/giây Hồi Mana & +18% Sát thương phép với tám tia sao vàng ôm trọn khối tinh thạch tím rực rỡ!",
            {"bonus_mana": 95, "mana_discount": 0.25, "mp_regen": 11.5, "dmg_bonus": 0.18},
            GLOW_VIOLET,
            "emblem_ring", {"form": "medallion"},
            {1: "void_purple", 2: "gold", 3: "void_core", 4: "paladin_ivory"},
            EMI_ASTRAL_VIOLET, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nebula_star_brooch,
        ),
        _acc_item(
            "acc_nebula_velvet_cape_clasp",
            "Khóa Áo Choàng Nhung Tinh Vân",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +22% Sát thương triệu hồi & +9.5 Mana/giây Hồi Mana với cổ áo nhung tinh vân cài đôi khóa trăng vàng nạm ngọc ánh sao!",
            {"summon_slots": 2, "dmg_bonus": 0.22, "mp_regen": 9.5},
            GLOW_GOLD,
            "emblem_ring", {"form": "medallion"},
            {1: "void_purple", 2: "gold", 3: "gold_core", 4: "chrono_navy", 5: "paladin_ivory"},
            EMI_STARLIGHT_GOLD, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nebula_velvet_cape_clasp,
        ),
        _acc_item(
            "acc_eclipse_twin_shuriken_pin",
            "Huy Hiệu Song Tiêu Nhật Thực",
            "Phụ kiện Sát Thủ: +22% Chí mạng, -32% Hồi lướt & +22% Tốc chạy với hai lớp lưỡi tiêu bạc uốn khuyết xoay quanh tinh thể nhật thực đỏ rực!",
            {"crit_bonus": 0.22, "dash_cdr": 0.32, "move_bonus": 0.22},
            GLOW_CRIMSON,
            "emblem_ring", {"form": "medallion"},
            {1: "rogue_indigo", 2: "silver", 3: "crimson_core", 4: "obsidian"},
            EMI_QUASAR_CRIMSON, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_eclipse_twin_shuriken_pin,
        ),
        _acc_item(
            "acc_celestial_star_kite_shield",
            "Khiên Thánh Chòm Sao Thiên Hà",
            "Phụ kiện Thánh Kỵ Sĩ: +15 Giáp, +85 Máu, Phản đòn 50% & Giảm 8% Sát thương nhận dưới tám tia sao vàng hộ mệnh che chở Thánh Kỵ Sĩ!",
            {"defense": 15, "bonus_hp": 85, "thorns_pct": 0.50, "dmg_reduction": 0.08},
            GLOW_GOLD,
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "starlight_blue"},
            EMI_STARLIGHT_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_celestial_star_kite_shield,
        ),
        _acc_item(
            "acc_harmonic_chord_wristlet",
            "Vòng Cổ Tay Khúc Họa Âm Ngân Hà",
            "Phụ kiện Nhạc Sư: +23% Tốc đánh, +20% Sát thương, +19% Tốc chạy & hồi +4.0 Máu/giây với vòng cổ tay vàng hồng uốn sóng khảm bốn tinh thể nốt nhạc phát sáng!",
            {"haste_bonus": 0.23, "dmg_bonus": 0.20, "move_bonus": 0.19, "hp_regen": 4.0},
            GLOW_MAGENTA,
            "emblem_ring", {"form": "medallion"},
            {1: "bard_magenta", 2: "rose_gold", 3: "magenta_core", 4: "paladin_ivory"},
            EMI_NEBULA_MAGENTA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_harmonic_chord_wristlet,
        ),
        _acc_item(
            "acc_stardust_alembic_bandolier",
            "Túi Chưng Cất Bụi Sao Giả Kim",
            "Phụ kiện Giả Kim Sư: +52% Hiệu lực Bình Thuốc, hồi +5.2 Máu/giây, +19% Sát thương & +14% Tốc đánh với giá đeo hông kẹp bốn ống tinh chất sao chổi lục bảo!",
            {"potion_boost": 0.52, "hp_regen": 5.2, "dmg_bonus": 0.19, "haste_bonus": 0.14},
            GLOW_LIME,
            "emblem_ring", {"form": "medallion"},
            {1: "jade", 2: "brass", 3: "lime_core", 4: "abyssal_slate"},
            EMI_COMET_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_stardust_alembic_bandolier,
        ),
        _acc_item(
            "acc_eclipse_reaper_signet",
            "Nhẫn Ấn Nhật Thực Tử Thần",
            "Phụ kiện Tử Thần: +23% Sát thương, +19% Chí mạng, Hút 4 Máu & +15% Tốc đánh với chiếc nhẫn ấn bạc hắc diện dựng đôi vuốt trăng khuyết ôm viên hồng ngọc nhật thực!",
            {"dmg_bonus": 0.23, "crit_bonus": 0.19, "lifesteal": 4, "haste_bonus": 0.15},
            GLOW_CRIMSON,
            "emblem_ring", {"form": "ring"},
            {1: "obsidian", 2: "silver", 3: "crimson_core", 4: "abyssal_slate"},
            EMI_QUASAR_CRIMSON, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_eclipse_reaper_signet,
        ),
        _acc_item(
            "acc_pulsar_hourglass_pendant",
            "Mặt Dây Đồng Hồ Cát Xung Tinh",
            "Phụ kiện Thời Không: +22% Tốc đánh, -22% Hao Mana, -29% Hồi lướt & +80 Mana tối đa với khung vàng bốn trụ ôm đôi bầu cát ánh sao xoay chuyển dòng thời gian!",
            {"haste_bonus": 0.22, "mana_discount": 0.22, "dash_cdr": 0.29, "bonus_mana": 80},
            GLOW_CYAN,
            "emblem_ring", {"form": "watch"},
            {1: "chrono_navy", 2: "gold", 3: "cyan_core", 4: "silver"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_pulsar_hourglass_pendant,
        ),
        _acc_item(
            "acc_nova_propulsion_spurs",
            "Đôi Cựa Phản Lực Tân Tinh",
            "Phụ kiện Cơ Động: +29% Tốc chạy, -30% Hồi lướt, +9 Giáp & húc văng kẻ địch bằng bánh sao năm cánh phóng tia lửa tân tinh gây 62 Sát thương xung kích!",
            {"move_bonus": 0.29, "dash_cdr": 0.30, "dash_bash": 62, "defense": 9},
            GLOW_NOVA,
            "emblem_ring", {"form": "boot"},
            {1: "silver", 2: "solar_gold", 3: "flame_core", 4: "obsidian"},
            EMI_NOVA_FLAME, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nova_propulsion_spurs,
        ),
        _acc_item(
            "acc_starplate_buckler_core",
            "Khiên Tròn Hộ Thân Lõi Tinh Vân",
            "Phụ kiện Hộ Vệ: +14 Giáp, +75 Máu, Phản đòn 46% & hồi +4.4 Máu/giây từ tấm khiên mười hai cạnh nạm đinh đồng ôm trọn tinh thể tím tinh vân!",
            {"defense": 14, "bonus_hp": 75, "thorns_pct": 0.46, "hp_regen": 4.4},
            GLOW_VIOLET,
            "shield_acc", {"shape": "heater", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "copper", 3: "void_core", 4: "dark_steel"},
            EMI_ASTRAL_VIOLET, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_starplate_buckler_core,
        ),
        _acc_item(
            "acc_astral_siphon_ampoule",
            "Ống Hấp Thụ Pháp Lực Ánh Sao",
            "Phụ kiện Pháp Lực: +95 Mana tối đa, -24% Hao Mana, +10.0 Mana/giây Hồi Mana & Tự động uống Bình Mana từ lồng xoắn kép vàng chứa ống tinh thể ánh sao!",
            {"bonus_mana": 95, "auto_mana": 1, "mana_discount": 0.24, "mp_regen": 10.0},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SPECTRAL_CYAN, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_astral_siphon_ampoule,
        ),
        _acc_item(
            "acc_starlight_symphony_seraph_wings",
            "Đôi Cánh Thiên Sứ Giao Hưởng Ánh Sao",
            "Phụ kiện Bay Tối Thượng (Bậc 4 Vũ Trụ): Đôi cánh thiên sứ xếp bốn tầng lông vũ trắng ngà viền khung vàng ròng đính tinh thể sao phát sáng dọc sống cánh, Nhảy Đôi, +44% Tốc chạy, +19% Tốc đánh, +19% Sát thương & -26% Hồi lướt!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.44, "haste_bonus": 0.19, "dmg_bonus": 0.19, "dash_cdr": 0.26},
            GLOW_GOLD,
            "wings", {"jetpack": False, "relief": RELIEF_FEATHER_BARBS},
            {1: "starlight_blue", 2: "gold", 3: "gold_core", 4: "chrono_navy", 5: "paladin_ivory"},
            EMI_STARLIGHT_GOLD, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_starlight_symphony_seraph_wings,
        ),
        _acc_item(
            "acc_orpheus_aurora_constellation_wings",
            "Đôi Cánh Cực Quang Chòm Sao Thiên Cầm",
            "Phụ kiện Bay Tối Thượng (Bậc 4 Thiên Hà): Đôi cánh tinh không xanh thẫm căng trên vòm kim loại vàng bạc kết nối các nút sao quang phổ sáng lam rực rỡ, Nhảy Đôi, +45% Tốc chạy, +21% Sát thương, +19% Chí mạng & -27% Hồi lướt!",
            {"wing_tier": 4, "double_jump": 1, "move_bonus": 0.45, "dmg_bonus": 0.21, "crit_bonus": 0.19, "dash_cdr": 0.27},
            GLOW_CYAN,
            "wings", {"jetpack": False, "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "dark_steel", 5: "void_purple"},
            EMI_SPECTRAL_CYAN, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_orpheus_aurora_constellation_wings,
        ),
    ]

    # ==========================================================================
    # 66 UNIQUE 4-INGREDIENT CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS)
    # 66/66 unique (station, frozenset(ing.keys())) signatures · ZERO collisions
    # Ingredients STRICTLY: 3 of the 8 Batch 10 shared materials + 1 distinct,
    # slot-specific purely base-craftable non-boss-locked material verified in
    # `data/gamedata_compiled.json`!
    # Batch 10 materials:
    #   mat_nebula_star_ingot, mat_astral_lyre_string, mat_cosmic_prism_crystal,
    #   mat_harmonic_tuning_coil, mat_celestial_sheet_parchment,
    #   mat_stardust_resonator_core, mat_nebula_velvet_ribbon,
    #   mat_spectral_quartz_diode
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_nebula_spectrum
        _recipe("helm_engineer_nebula_spectrum", "station_furnace", {"mat_nebula_star_ingot": 4, "mat_spectral_quartz_diode": 3, "mat_cosmic_prism_crystal": 3, "mat_prism_lens": 2}),
        _recipe("chest_engineer_nebula_spectrum", "station_furnace", {"mat_nebula_star_ingot": 6, "mat_stardust_resonator_core": 4, "mat_spectral_quartz_diode": 3, "mat_boiler_plate": 3}),
        _recipe("greaves_engineer_nebula_spectrum", "station_furnace", {"mat_nebula_star_ingot": 5, "mat_stardust_resonator_core": 3, "mat_harmonic_tuning_coil": 3, "mat_steam_piston": 2}),

        # Set 02: engineer_harmonic_wave
        _recipe("helm_engineer_harmonic_wave", "station_workbench", {"mat_harmonic_tuning_coil": 4, "mat_spectral_quartz_diode": 3, "mat_astral_lyre_string": 3, "mat_boreal_lens": 2}),
        _recipe("chest_engineer_harmonic_wave", "station_workbench", {"mat_harmonic_tuning_coil": 6, "mat_nebula_star_ingot": 5, "mat_stardust_resonator_core": 4, "mat_pressure_hull_plate": 3}),
        _recipe("greaves_engineer_harmonic_wave", "station_workbench", {"mat_harmonic_tuning_coil": 4, "mat_nebula_velvet_ribbon": 4, "mat_astral_lyre_string": 3, "mat_frost_piston": 3}),

        # Set 03: engineer_starlight_observatory
        _recipe("helm_engineer_starlight_observatory", "station_altar", {"mat_cosmic_prism_crystal": 5, "mat_spectral_quartz_diode": 4, "mat_stardust_resonator_core": 3, "mat_deepsea_lens": 2}),
        _recipe("chest_engineer_starlight_observatory", "station_altar", {"mat_nebula_star_ingot": 6, "mat_cosmic_prism_crystal": 5, "mat_stardust_resonator_core": 4, "mat_faraday_mesh": 3}),
        _recipe("greaves_engineer_starlight_observatory", "station_altar", {"mat_nebula_star_ingot": 5, "mat_spectral_quartz_diode": 4, "mat_harmonic_tuning_coil": 3, "mat_servo_motor": 3}),

        # Set 04: constellation_vanguard_melee
        _recipe("helm_constellation_vanguard_melee", "station_furnace", {"mat_nebula_star_ingot": 5, "mat_cosmic_prism_crystal": 4, "mat_stardust_resonator_core": 3, "mat_horizon_glass_optic": 2}),
        _recipe("chest_constellation_vanguard_melee", "station_furnace", {"mat_nebula_star_ingot": 7, "mat_cosmic_prism_crystal": 5, "mat_harmonic_tuning_coil": 4, "mat_glacial_plate": 4}),
        _recipe("greaves_constellation_vanguard_melee", "station_furnace", {"mat_nebula_star_ingot": 5, "mat_cosmic_prism_crystal": 4, "mat_spectral_quartz_diode": 3, "mat_hydro_piston": 2}),

        # Set 05: quasar_marksman_ranger
        _recipe("helm_quasar_marksman_ranger", "station_workbench", {"mat_nebula_velvet_ribbon": 4, "mat_spectral_quartz_diode": 3, "mat_nebula_star_ingot": 4, "mat_abyssal_porthole": 2}),
        _recipe("chest_quasar_marksman_ranger", "station_workbench", {"mat_nebula_velvet_ribbon": 5, "mat_nebula_star_ingot": 5, "mat_cosmic_prism_crystal": 3, "mat_bulkhead_rib_frame": 3}),
        _recipe("greaves_quasar_marksman_ranger", "station_workbench", {"mat_nebula_velvet_ribbon": 4, "mat_spectral_quartz_diode": 3, "mat_harmonic_tuning_coil": 3, "mat_clockwork_spring": 3}),

        # Set 06: nebula_archmage_mage
        _recipe("helm_nebula_archmage_mage", "station_altar", {"mat_nebula_velvet_ribbon": 4, "mat_celestial_sheet_parchment": 4, "mat_cosmic_prism_crystal": 3, "mat_cyber_sensor": 2}),
        _recipe("chest_nebula_archmage_mage", "station_altar", {"mat_nebula_velvet_ribbon": 6, "mat_celestial_sheet_parchment": 4, "mat_stardust_resonator_core": 4, "item_bar_aether": 5}),
        _recipe("greaves_nebula_archmage_mage", "station_altar", {"mat_nebula_velvet_ribbon": 4, "mat_celestial_sheet_parchment": 3, "mat_spectral_quartz_diode": 3, "mat_superconductor_ring": 2}),

        # Set 07: constellation_choir_summoner
        _recipe("helm_constellation_choir_summoner", "station_altar", {"mat_astral_lyre_string": 4, "mat_cosmic_prism_crystal": 4, "mat_celestial_sheet_parchment": 3, "mat_vacuum_diode": 2}),
        _recipe("chest_constellation_choir_summoner", "station_altar", {"mat_astral_lyre_string": 6, "mat_stardust_resonator_core": 4, "mat_nebula_velvet_ribbon": 4, "mat_aether_capacitor": 3}),
        _recipe("greaves_constellation_choir_summoner", "station_altar", {"mat_astral_lyre_string": 4, "mat_cosmic_prism_crystal": 4, "mat_nebula_velvet_ribbon": 3, "mat_nautilus_servo": 2}),

        # Set 08: eclipse_sonata_rogue
        _recipe("helm_eclipse_sonata_rogue", "station_workbench", {"mat_nebula_velvet_ribbon": 4, "mat_astral_lyre_string": 3, "mat_spectral_quartz_diode": 3, "mat_neon_tube": 2}),
        _recipe("chest_eclipse_sonata_rogue", "station_workbench", {"mat_nebula_velvet_ribbon": 5, "mat_nebula_star_ingot": 4, "mat_astral_lyre_string": 4, "mat_glacial_bulkhead": 2}),
        _recipe("greaves_eclipse_sonata_rogue", "station_workbench", {"mat_nebula_velvet_ribbon": 4, "mat_astral_lyre_string": 3, "mat_harmonic_tuning_coil": 3, "mat_flywheel_disc": 3}),

        # Set 09: celestial_aegis_paladin
        _recipe("helm_celestial_aegis_paladin", "station_altar", {"mat_nebula_star_ingot": 5, "mat_cosmic_prism_crystal": 4, "mat_celestial_sheet_parchment": 4, "mat_aurora_circuit": 2}),
        _recipe("chest_celestial_aegis_paladin", "station_altar", {"mat_nebula_star_ingot": 7, "mat_cosmic_prism_crystal": 5, "mat_stardust_resonator_core": 5, "mat_steam_core": 3}),
        _recipe("greaves_celestial_aegis_paladin", "station_altar", {"mat_nebula_star_ingot": 5, "mat_harmonic_tuning_coil": 4, "mat_celestial_sheet_parchment": 4, "mat_ballast_valve": 3}),

        # Set 10: orpheus_symphony_bard
        _recipe("helm_orpheus_symphony_bard", "station_workbench", {"mat_nebula_velvet_ribbon": 4, "mat_astral_lyre_string": 4, "mat_celestial_sheet_parchment": 3, "mat_boreal_prism_core": 2}),
        _recipe("chest_orpheus_symphony_bard", "station_workbench", {"mat_nebula_velvet_ribbon": 5, "mat_astral_lyre_string": 4, "mat_harmonic_tuning_coil": 3, "mat_aurora_fiber": 4}),
        _recipe("greaves_orpheus_symphony_bard", "station_workbench", {"mat_nebula_velvet_ribbon": 4, "mat_celestial_sheet_parchment": 3, "mat_harmonic_tuning_coil": 3, "mat_coolant_valve": 2}),

        # Set 11: stardust_alchemist_reaper
        _recipe("helm_stardust_alchemist_reaper", "station_workbench", {"mat_stardust_resonator_core": 4, "mat_spectral_quartz_diode": 3, "mat_cosmic_prism_crystal": 3, "mat_pressure_regulator": 2}),
        _recipe("chest_stardust_alchemist_reaper", "station_workbench", {"mat_stardust_resonator_core": 5, "mat_nebula_velvet_ribbon": 4, "mat_harmonic_tuning_coil": 4, "mat_cryo_condenser": 2}),
        _recipe("greaves_stardust_alchemist_reaper", "station_workbench", {"mat_stardust_resonator_core": 4, "mat_cosmic_prism_crystal": 4, "mat_nebula_velvet_ribbon": 3, "mat_alchemical_valve": 2}),

        # Set 12: astral_meridian_chrono
        _recipe("helm_astral_meridian_chrono", "station_altar", {"mat_spectral_quartz_diode": 4, "mat_celestial_sheet_parchment": 4, "mat_stardust_resonator_core": 3, "mat_polar_stabilizer": 2}),
        _recipe("chest_astral_meridian_chrono", "station_altar", {"mat_spectral_quartz_diode": 5, "mat_celestial_sheet_parchment": 5, "mat_cosmic_prism_crystal": 4, "mat_aether_coil_bus": 2}),
        _recipe("greaves_astral_meridian_chrono", "station_altar", {"mat_spectral_quartz_diode": 4, "mat_celestial_sheet_parchment": 4, "mat_harmonic_tuning_coil": 3, "mat_cryo_coil": 2}),

        # 15 Engineer Spectral / Acoustic Accessories + Tier-3 Wings
        _recipe("acc_spectral_spectrometer_goggles", "station_workbench", {"mat_nebula_star_ingot": 4, "mat_spectral_quartz_diode": 4, "mat_cosmic_prism_crystal": 3, "mat_cyber_circuit": 2}),
        _recipe("acc_harmonic_equalizer_belt", "station_altar", {"mat_harmonic_tuning_coil": 5, "mat_nebula_star_ingot": 4, "mat_spectral_quartz_diode": 4, "mat_pressure_gauge": 3}),
        _recipe("acc_nebula_relay_bandolier", "station_furnace", {"mat_nebula_star_ingot": 5, "mat_spectral_quartz_diode": 5, "mat_stardust_resonator_core": 3, "mat_brass_gear": 4}),
        _recipe("acc_prismatic_acoustic_glider_wings", "station_altar", {"mat_cosmic_prism_crystal": 6, "mat_nebula_star_ingot": 5, "mat_harmonic_tuning_coil": 5, "mat_turbine_blade": 4}),
        _recipe("acc_nebula_synth_jetpack", "station_altar", {"mat_stardust_resonator_core": 7, "mat_harmonic_tuning_coil": 5, "mat_spectral_quartz_diode": 4, "mat_steam_valve": 3}),
        _recipe("acc_constellation_pocket_astrolabe", "station_workbench", {"mat_celestial_sheet_parchment": 4, "mat_nebula_star_ingot": 4, "mat_cosmic_prism_crystal": 3, "mat_sky_sextant_arc": 3}),
        _recipe("acc_prism_array_gauntlet", "station_furnace", {"mat_nebula_star_ingot": 5, "mat_cosmic_prism_crystal": 4, "mat_spectral_quartz_diode": 3, "item_bar_copper": 6}),
        _recipe("acc_star_stride_boots", "station_workbench", {"mat_stardust_resonator_core": 5, "mat_nebula_star_ingot": 4, "mat_nebula_velvet_ribbon": 4, "mat_copper_piping": 4}),
        _recipe("acc_angled_prism_plate_shield", "station_furnace", {"mat_nebula_star_ingot": 5, "mat_cosmic_prism_crystal": 4, "mat_spectral_quartz_diode": 4, "mat_abyssal_ingot": 4}),
        _recipe("acc_observatory_bulwark_dome", "station_altar", {"mat_nebula_star_ingot": 7, "mat_spectral_quartz_diode": 4, "mat_cosmic_prism_crystal": 5, "mat_cryo_ingot": 4}),
        _recipe("acc_acoustic_resonator_pauldron", "station_workbench", {"mat_harmonic_tuning_coil": 5, "mat_nebula_star_ingot": 5, "mat_spectral_quartz_diode": 3, "mat_arc_coil": 3}),
        _recipe("acc_waveform_amp_bracer", "station_furnace", {"mat_harmonic_tuning_coil": 5, "mat_astral_lyre_string": 4, "mat_spectral_quartz_diode": 3, "mat_hv_capacitor": 3}),
        _recipe("acc_spectral_battery_pack", "station_furnace", {"mat_stardust_resonator_core": 5, "mat_spectral_quartz_diode": 4, "mat_nebula_star_ingot": 4, "mat_liquid_nitrogen_canister": 3}),
        _recipe("acc_quasar_calibration_caliper", "station_workbench", {"mat_cosmic_prism_crystal": 4, "mat_nebula_star_ingot": 4, "mat_spectral_quartz_diode": 3, "mat_solder_bar": 3}),
        _recipe("acc_starlight_anchor_greaves", "station_furnace", {"mat_nebula_star_ingot": 5, "mat_stardust_resonator_core": 4, "mat_harmonic_tuning_coil": 4, "item_bar_iron": 6}),

        # 15 Multi-Class Astral & Maestro Accessories + Tier-4 Wings
        _recipe("acc_constellation_gauntlet_crest", "station_furnace", {"mat_cosmic_prism_crystal": 5, "mat_nebula_star_ingot": 5, "mat_stardust_resonator_core": 3, "mat_tesla_ingot": 4}),
        _recipe("acc_quasar_prism_quiver", "station_workbench", {"mat_cosmic_prism_crystal": 5, "mat_astral_lyre_string": 4, "mat_nebula_star_ingot": 4, "mat_neon_filament": 3}),
        _recipe("acc_nebula_star_brooch", "station_altar", {"mat_cosmic_prism_crystal": 5, "mat_celestial_sheet_parchment": 4, "mat_nebula_velvet_ribbon": 4, "item_crystal_aether": 5}),
        _recipe("acc_nebula_velvet_cape_clasp", "station_altar", {"mat_nebula_velvet_ribbon": 5, "mat_astral_lyre_string": 4, "mat_cosmic_prism_crystal": 4, "mat_voltaic_cell": 3}),
        _recipe("acc_eclipse_twin_shuriken_pin", "station_workbench", {"mat_nebula_star_ingot": 4, "mat_astral_lyre_string": 4, "mat_spectral_quartz_diode": 4, "mat_dynamo_magnet": 3}),
        _recipe("acc_celestial_star_kite_shield", "station_altar", {"mat_nebula_star_ingot": 6, "mat_cosmic_prism_crystal": 5, "mat_nebula_velvet_ribbon": 4, "mat_mag_core": 3}),
        _recipe("acc_harmonic_chord_wristlet", "station_workbench", {"mat_astral_lyre_string": 4, "mat_harmonic_tuning_coil": 4, "mat_nebula_velvet_ribbon": 4, "mat_gothic_organ_pipe": 3}),
        _recipe("acc_stardust_alembic_bandolier", "station_workbench", {"mat_stardust_resonator_core": 4, "mat_nebula_velvet_ribbon": 4, "mat_cosmic_prism_crystal": 4, "mat_electrolyte_salt": 3}),
        _recipe("acc_eclipse_reaper_signet", "station_altar", {"mat_nebula_star_ingot": 5, "mat_cosmic_prism_crystal": 4, "mat_stardust_resonator_core": 4, "mat_frost_salt_crystal": 3}),
        _recipe("acc_pulsar_hourglass_pendant", "station_altar", {"mat_spectral_quartz_diode": 4, "mat_celestial_sheet_parchment": 5, "mat_nebula_star_ingot": 4, "mat_cryo_radiator": 2}),
        _recipe("acc_nova_propulsion_spurs", "station_furnace", {"mat_stardust_resonator_core": 5, "mat_harmonic_tuning_coil": 4, "mat_cosmic_prism_crystal": 4, "mat_frost_capacitor": 3}),
        _recipe("acc_starplate_buckler_core", "station_furnace", {"mat_nebula_star_ingot": 6, "mat_stardust_resonator_core": 4, "mat_cosmic_prism_crystal": 4, "mat_storm_rivet_plate": 3}),
        _recipe("acc_astral_siphon_ampoule", "station_altar", {"mat_spectral_quartz_diode": 5, "mat_celestial_sheet_parchment": 4, "mat_stardust_resonator_core": 4, "mat_permafrost_crystal": 3}),
        _recipe("acc_starlight_symphony_seraph_wings", "station_altar", {"mat_nebula_velvet_ribbon": 7, "mat_astral_lyre_string": 6, "mat_cosmic_prism_crystal": 5, "mat_blueprint_skadi_aurora": 2}),
        _recipe("acc_orpheus_aurora_constellation_wings", "station_altar", {"mat_cosmic_prism_crystal": 7, "mat_celestial_sheet_parchment": 6, "mat_stardust_resonator_core": 6, "mat_blueprint_cyber_mantis": 2}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
