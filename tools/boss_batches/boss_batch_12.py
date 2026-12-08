"""Batch 12 Expansion Boss Baker (E14 Grand Inquisitor Luxion).

Bakes:
  - assets/creatures/boss_e14_grand_inquisitor_luxion_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_e14_radiant_judgement_cross_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_e14.png (128x128, radiant_cross_sigil)
  - exports/turnaround_boss_batch_12.png
"""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path
from typing import Callable

import numpy as np
from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parent.parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import lib_expansion_boss_builder as _eb
if not hasattr(_eb, "ImageFont"):
    _eb.ImageFont = ImageFont
from lib_expansion_boss_builder import (
    CHARACTER_PITCH_BANDS,
    FOOT_FRAC_BY_BAND,
    M1,
    M2,
    M3,
    M4,
    M5,
    M6,
    RELIEF_BROCADE,
    RELIEF_FLUTED_ARMOR,
    RELIEF_NONE,
    TURNAROUND_DIRS,
    ItemSculptBuilder,
    SculptBuffer,
    _cell_border_clipped,
    bake_boss_projectile_trio,
    bake_boss_sigil_png,
    bake_single_boss_trio,
    build_item_palettes,
    render_boss_batch_turnaround_board,
    rot_x,
    rot_y,
    rot_z,
    shade_sculpt_buffer,
)

M7 = 7  # Deep obsidian-indigo visor recess & rose-window stained-glass backing (NON-emissive!)
M8 = 8  # Warm gilded cathedral bronze armor clasps, wing hinge pistons & shaft collars (NON-emissive!)


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    act_map = {8: 0.56, 9: 0.98, 10: 1.0, 11: 0.48}
    rec_map = {8: -0.56, 9: -0.88, 10: 1.0, 11: 0.42}
    return "act", ang, act_map[col], rec_map[col]


def _verify_zero_scale_pop(
    boss_id: str,
    build_frame_fn: Callable[[ItemSculptBuilder, int, float], None],
    mat_palette_keys: dict[int, str],
    emissive_map: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    spec_mats: set[int],
    frame_px: int,
    base_scale: float,
) -> tuple[float, int]:
    """Verify exact locked eff_scale used by bake_single_boss_trio and count any per-cell shrinks (must be 0!)."""
    pals = build_item_palettes()
    ramps = {mid: pals[pk] for mid, pk in mat_palette_keys.items()}
    col_scenes: list[ItemSculptBuilder] = []
    for c in range(12):
        sc = ItemSculptBuilder()
        build_frame_fn(sc, c, (c % 4) / 4.0)
        col_scenes.append(sc)

    eff_scale = float(base_scale)
    for _ in range(5):
        clipped = False
        for band_i, (_, _, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS):
            foot = frame_px * FOOT_FRAC_BY_BAND[band_i]
            for dir_i in (0, 2, 4, 6):
                yaw_deg = float(TURNAROUND_DIRS[dir_i][2])
                for c_probe in (0, 6, 8, 9, 10):
                    buf = SculptBuffer(frame_px, frame_px, pitch_deg=pitch_deg, foot_row_from_bottom=foot)
                    buf.set_camera_yaw(yaw_deg)
                    col_scenes[c_probe].render_transformed(buf, scale=eff_scale, min_capsule_r=0.0)
                    alb, _, _ = shade_sculpt_buffer(buf, ramps, emissive_mats=emissive_map, spec_mat_ids=spec_mats)
                    if _cell_border_clipped(alb):
                        clipped = True
                        break
                if clipped:
                    break
            if clipped:
                break
        if not clipped:
            break
        eff_scale *= 0.88

    shrink_cells = 0
    for band_i, (_, _, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS):
        foot = frame_px * FOOT_FRAC_BY_BAND[band_i]
        for dir_i in range(8):
            yaw_deg = float(TURNAROUND_DIRS[dir_i][2])
            for c in range(12):
                buf = SculptBuffer(frame_px, frame_px, pitch_deg=pitch_deg, foot_row_from_bottom=foot)
                buf.set_camera_yaw(yaw_deg)
                col_scenes[c].render_transformed(buf, scale=eff_scale, min_capsule_r=0.0)
                alb, _, _ = shade_sculpt_buffer(buf, ramps, emissive_mats=emissive_map, spec_mat_ids=spec_mats)
                if _cell_border_clipped(alb):
                    shrink_cells += 1
                    print(f"    [WARN] {boss_id} scale-pop cell: band={band_i}, dir={dir_i}, col={c}")
    return eff_scale, shrink_cells


# ==============================================================================
# BOSS E14: GRAND INQUISITOR LUXION ("Đại Thẩm Phán Ánh Sáng Luxion")
# Radiant armored Archangel Grand Inquisitor in towering ivory-marble & solar-
# gold Templar cathedral plate armor levitating above a spinning golden
# Maltese-cross halo ring; austere gilded winged Templar Greathelm with blazing
# sapphire-cyan visor eyes framed behind an elevated Spoked Golden Solar-Halo
# Sunburst Crown; armored chest bearing a glowing Sapphire-Gold Cathedral
# Rose-Window Aegis Core; Six Layered Articulated Ivory-Gold Seraphic Mechanical
# Shield-Wings (tiered golden blade-feathers alternating with luminous sapphire
# photonic prism bars — NEVER glowing cloth/plain ivory!); wielding a towering
# Radiant Judgement Lance-Halberd in his right hand and a Holographic Sapphire-
# Gold Templar Aegis Greatshield on his left!
# ==============================================================================
E14_PALETTES = {
    M1: "paladin_ivory",  # Ivory-marble Templar cathedral plate armor, greathelm, wing shield-frames, tassets & greaves (NON-emissive!)
    M2: "gold",           # Brushed cathedral gold: winged greathelm faceguard, Spoked Solar-Halo Crown, blade-feathers, trims (NON-emissive!)
    M3: "chrono_navy",    # Deep royal sapphire-indigo Templar surcoat, liturgical tabard & under-armor cloaks (NON-emissive!)
    M4: "silver",         # Honed cathedral silver-steel joints, halberd shaft, greave articulations & feather spines (NON-emissive!)
    M5: "solar_gold",     # HDR Emissive #1: Saturated solar amber-gold (halo rays, rose-window gold core, lance blade, shield cross, pillars)
    M6: "cyan_core",      # HDR Emissive #2: Saturated radiant sapphire-cyan (visor eyes, photonic wing prism bars, shield lattice, arcs)
    M7: "obsidian",       # Deep obsidian-indigo visor recess & cathedral rose-window cavity backing (NON-emissive!)
    M8: "bronze",         # Warm antique cathedral bronze armor rivets, wing hinge pistons, cincture clasps & shaft rings (NON-emissive!)
}
E14_EMISSIVES = {
    M5: ((255, 206, 56), (218, 128, 16)),   # Crisp selective solar amber-gold (ZERO white washout!)
    M6: ((56, 204, 255), (18, 118, 232)),   # Crisp selective radiant sapphire-cyan (ZERO white washout!)
}


def _add_judgement_sphere(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    scale: float,
    core_mat: int,
    part_id: int,
    ring_mat: int | None = None,
) -> None:
    """Sculpt a radiant cathedral judgement sphere with cross-faceted photonic core & twin gyro halo rings."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)
    rm = ring_mat if ring_mat is not None else (M6 if core_mat == M5 else M5)
    sc.add_faceted_gem(
        (float(c[0]), float(c[1]), float(c[2])),
        (1.25 * scale, 1.42 * scale, 1.25 * scale),
        core_mat, part_id, rot_mat=R, n_sides=8,
    )
    sc.add_ring_torus(
        (float(c[0]), float(c[1]), float(c[2])),
        2.10 * scale, 0.28 * scale,
        rm, part_id, rot_mat=R @ rot_x(62.0), n_seg=14, n_sides=5,
    )
    sc.add_ring_torus(
        (float(c[0]), float(c[1]), float(c[2])),
        1.75 * scale, 0.24 * scale,
        core_mat, part_id, rot_mat=R @ rot_y(54.0) @ rot_x(-44.0), n_seg=12, n_sides=5,
    )


def _add_maltese_halo_ring(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    spin_deg: float,
    radius: float,
    part_base: int,
    boost: float = 0.0,
) -> None:
    """Sculpt Luxion's spinning golden Maltese-cross levitation halo ring with 4 flared cardinal arms & photonic runes!"""
    c = np.asarray(center, dtype=np.float32)
    R_spin = np.asarray(rot_mat, dtype=np.float32) @ rot_y(spin_deg)

    def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R_spin @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    # Primary Forged Brushed-Gold Halo Ring (M2) + Inner Ivory Cathedral Track (M1) + Selective Solar/Sapphire Photonic Rings!
    sc.add_ring_torus(hp(0.0, 0.0, 0.0), radius, 0.68, M2, part_base, rot_mat=R_spin @ rot_x(90.0), n_seg=24, n_sides=6)
    sc.add_ring_torus(hp(0.0, 0.0, 0.0), radius * 0.78, 0.44, M1, part_base, rot_mat=R_spin @ rot_x(90.0), n_seg=20, n_sides=5)
    sc.add_ring_torus(hp(0.0, 0.28, 0.0), radius * 0.89, 0.28 + boost * 0.08, M6, part_base + 1, rot_mat=R_spin @ rot_x(90.0), n_seg=22, n_sides=5)
    sc.add_ring_torus(hp(0.0, -0.30, 0.0), radius * 0.64, 0.24 + boost * 0.06, M5, part_base + 1, rot_mat=R_spin @ rot_x(90.0), n_seg=18, n_sides=5)

    # 4 Flared Golden Maltese-Cross Cardinal Arms projecting boldly around the spinning halo!
    for ki in range(4):
        ang_d = ki * 90.0
        R_arm = R_spin @ rot_y(ang_d)
        # Flared trapezoidal gold arm bracket (tapered inward toward ring, flared outward!)
        arm_c = c + R_arm @ np.array([radius + 1.45, 0.0, 0.0], dtype=np.float32)
        sc.add_beveled_box(
            (float(arm_c[0]), float(arm_c[1]), float(arm_c[2])),
            (3.1, 0.88, 2.75), 0.22,
            M2, part_base + 2, rot_mat=R_arm, relief=RELIEF_FLUTED_ARMOR,
        )
        # Sculpted ivory-marble recessed Maltese chevron inlay on the golden arm
        inlay_c = c + R_arm @ np.array([radius + 1.35, 0.36, 0.0], dtype=np.float32)
        sc.add_beveled_box(
            (float(inlay_c[0]), float(inlay_c[1]), float(inlay_c[2])),
            (2.1, 0.44, 1.75), 0.14,
            M1, part_base + 2, rot_mat=R_arm,
        )
        # Twin flared forked Maltese outer horn-prongs + central blazing solar-gold prism jewel!
        for sz in (-0.95, 0.95):
            p_base = c + R_arm @ np.array([radius + 2.4, 0.0, sz], dtype=np.float32)
            v_dir = R_arm @ np.array([0.88, 0.06, sz * 0.45], dtype=np.float32)
            sc.add_crystal_prism(
                (float(p_base[0]), float(p_base[1]), float(p_base[2])),
                (float(v_dir[0]), float(v_dir[1]), float(v_dir[2])),
                1.95, 0.48, M2, part_base + 2, n_sides=4, tip_frac=0.76,
            )
        gem_c = c + R_arm @ np.array([radius + 1.8, 0.42, 0.0], dtype=np.float32)
        sc.add_faceted_gem(
            (float(gem_c[0]), float(gem_c[1]), float(gem_c[2])),
            (0.90 + boost * 0.16, 0.68, 0.90 + boost * 0.16),
            M5 if ki % 2 == 0 else M6, part_base + 3, rot_mat=R_arm, n_sides=6,
        )

    # 4 Diagonal Sapphire-Gold Photonic Compass Nodes between the Maltese arms!
    for di in range(4):
        ang_d = di * 90.0 + 45.0
        R_d = R_spin @ rot_y(ang_d)
        nd_c = c + R_d @ np.array([radius + 0.55, 0.18, 0.0], dtype=np.float32)
        sc.add_faceted_gem(
            (float(nd_c[0]), float(nd_c[1]), float(nd_c[2])),
            (0.76, 0.88, 0.76), M6 if di % 2 == 0 else M5, part_base + 3, rot_mat=R_d, n_sides=6,
        )


def _add_seraphic_mechanical_shield_wing(
    sc: ItemSculptBuilder,
    root: tuple[float, float, float],
    rot_mat: np.ndarray,
    side: float,
    tier: int,
    part_base: int,
    length_scale: float = 1.0,
    z_sweep: float = 1.0,
    energy_boost: float = 0.0,
) -> tuple[float, float, float]:
    """Sculpt ONE articulated Ivory-Gold Seraphic Mechanical Shield-Wing (tier 0=upper, 1=mid, 2=lower).

    Built strictly from sculpted ivory-marble armor shield-plates (M1), brushed-gold leading spars &
    tiered golden blade-feathers (M2/M4) alternating with razor luminous sapphire photonic prism bars
    (M6) & selective solar-gold pinion nodes (M5) — ZERO glowing cloth or plain ivory blobs!
    """
    r0 = np.asarray(root, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def wp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = r0 + R @ np.array([side * x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def wv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([side * vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    ls = float(length_scale)
    zs = float(z_sweep)

    # Tier-specific wing geometry proportions (6 distinct layered seraphic mechanical shield-wings!)
    # Swept cleanly aft (-Z) so even pure Side Profile (Y2/Y6) boasts an unforgettable 3-tier Archangel silhouette!
    if tier == 0:
        # UPPER SERAPHIC ARCH-WING: Towering cathedral sweep rising high beside the Solar-Halo Crown!
        spar_ctrl = [
            wp(0.0, 0.0, 0.0),
            wp(4.4 * ls, 4.8 * ls, -2.4 * zs),
            wp(9.6 * ls, 8.6 * ls, -4.8 * zs),
            wp(13.6 * ls, 10.0 * ls, -6.8 * zs),
        ]
        n_feathers = 4
        f_len_base = 6.3 * ls
        f_drop = (-0.32, -0.88, -0.34)
        shield_w = (4.6 * ls, 2.35, 1.38)
    elif tier == 1:
        # MID GRAND SERAPHIC SHIELD-WING: Broad majestic horizontal-swept armored pinion!
        spar_ctrl = [
            wp(0.0, 0.0, 0.0),
            wp(4.8 * ls, 1.8 * ls, -2.2 * zs),
            wp(10.2 * ls, 2.5 * ls, -4.4 * zs),
            wp(14.4 * ls, 1.1 * ls, -6.2 * zs),
        ]
        n_feathers = 4
        f_len_base = 6.6 * ls
        f_drop = (-0.26, -0.90, -0.34)
        shield_w = (5.0 * ls, 2.45, 1.42)
    else:
        # LOWER DESCENDING SERAPHIC GUARD-WING: Crisp lower sweeping chevron blade-pinion!
        spar_ctrl = [
            wp(0.0, 0.0, 0.0),
            wp(3.8 * ls, -1.4 * ls, -2.0 * zs),
            wp(8.0 * ls, -4.2 * ls, -3.9 * zs),
            wp(11.4 * ls, -7.2 * ls, -5.6 * zs),
        ]
        n_feathers = 3
        f_len_base = 5.4 * ls
        f_drop = (-0.18, -0.92, -0.34)
        shield_w = (4.0 * ls, 2.05, 1.28)

    # 1. Articulated Cathedral Bronze Hinge Piston + Sculpted Brushed-Gold Leading Wing Spar (M2)!
    sc.sculpt_ellipsoid(spar_ctrl[0], (1.42, 1.42, 1.42), M8, part_base, local_rot=R)
    sc.add_spline_tube(
        spar_ctrl, [1.18, 1.08, 0.94, 0.56], [0.90, 0.82, 0.72, 0.42],
        mat_id=M2, part_id=part_base, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=6,
    )

    # 2. Sculpted Ivory-Marble Mechanical Cathedral Shield-Plate (M1) bolted along the inner-mid wing spar!
    p_mid1 = np.asarray(spar_ctrl[1], dtype=np.float32)
    p_mid2 = np.asarray(spar_ctrl[2], dtype=np.float32)
    plate_c = (p_mid1 * 0.58 + p_mid2 * 0.42) + R @ np.array([0.0, -0.5, 0.45], dtype=np.float32)
    tilt_z = {0: 26.0, 1: 8.0, 2: -24.0}[tier]
    R_plate = R @ rot_z(side * tilt_z) @ rot_y(-side * 12.0)
    sc.add_beveled_box(
        (float(plate_c[0]), float(plate_c[1]), float(plate_c[2])),
        shield_w, 0.34,
        M1, part_base + 1, rot_mat=R_plate, relief=RELIEF_FLUTED_ARMOR,
    )
    # Brushed-gold gothic ridge & glowing solar-gold jewel node centered on the armored shield-plate!
    sc.add_beveled_box(
        (float(plate_c[0]), float(plate_c[1]), float(plate_c[2])),
        (shield_w[0] * 0.78, 0.56, shield_w[2] + 0.34), 0.14,
        M2, part_base + 1, rot_mat=R_plate,
    )
    gem_off = plate_c + R_plate @ np.array([0.0, 0.0, 0.76], dtype=np.float32)
    sc.add_faceted_gem(
        (float(gem_off[0]), float(gem_off[1]), float(gem_off[2])),
        (0.86 + energy_boost * 0.16, 0.86 + energy_boost * 0.16, 0.58),
        M5, part_base + 2, rot_mat=R_plate, n_sides=6,
    )

    # 3. Outer Razor Golden-Tipped Pinion Spear extending cleanly past spar_ctrl[-1]!
    tip_pt = spar_ctrl[-1]
    tip_v = np.asarray(spar_ctrl[-1], dtype=np.float32) - np.asarray(spar_ctrl[-2], dtype=np.float32)
    tnorm = float(np.linalg.norm(tip_v)) + 1e-6
    tip_dir = (float(tip_v[0] / tnorm), float(tip_v[1] / tnorm), float(tip_v[2] / tnorm))
    sc.add_crystal_prism(tip_pt, tip_dir, 3.8 * ls, 0.72, M2, part_base + 2, n_sides=4, tip_frac=0.76)
    sc.add_crystal_prism(
        (tip_pt[0] + tip_dir[0] * 1.4, tip_pt[1] + tip_dir[1] * 1.4, tip_pt[2] + tip_dir[2] * 1.4),
        tip_dir, 2.8 * ls, 0.44 + energy_boost * 0.10, M5, part_base + 2, n_sides=4, tip_frac=0.78,
    )

    # 4. TIERED GOLDEN BLADE-FEATHERS (M2/M4) ALTERNATING WITH LUMINOUS SAPPHIRE PHOTONIC PRISM BARS (M6)!
    # Sample cleanly along the spar from u=0.26 to u=0.92 so every feather & photonic prism bar has crisp silhouette spacing!
    p0 = np.asarray(spar_ctrl[0], dtype=np.float32)
    p1 = np.asarray(spar_ctrl[1], dtype=np.float32)
    p2 = np.asarray(spar_ctrl[2], dtype=np.float32)
    p3 = np.asarray(spar_ctrl[3], dtype=np.float32)

    def _eval_spar(u: float) -> np.ndarray:
        t = u * 3.0
        if t <= 1.0:
            return p0 * (1.0 - t) + p1 * t
        if t <= 2.0:
            s = t - 1.0
            return p1 * (1.0 - s) + p2 * s
        s = t - 2.0
        return p2 * (1.0 - s) + p3 * s

    for fi in range(n_feathers):
        u_gold = 0.30 + fi * (0.62 / max(1, n_feathers - 1))
        anc_g = _eval_spar(u_gold)
        f_scale = 0.82 + 0.32 * math.sin((fi / max(1, n_feathers - 1)) * math.pi * 0.85 + 0.25)
        f_len = f_len_base * f_scale
        f_dir = wv(f_drop[0] + fi * 0.08, f_drop[1] + fi * 0.05, f_drop[2])
        # Sculpted Metallic Golden Blade-Feather (M2) with Honed Silver-Steel Spine (M4) & Bronze Collar (M8)
        sc.sculpt_ellipsoid((float(anc_g[0]), float(anc_g[1]), float(anc_g[2])), (0.64, 0.64, 0.64), M8, part_base + 3, local_rot=R)
        sc.add_crystal_prism(
            (float(anc_g[0]), float(anc_g[1]), float(anc_g[2])),
            f_dir, f_len, 0.78, M2, part_base + 3 + (fi % 2), n_sides=4, tip_frac=0.72,
        )
        # Silver inner blade keel for razor cathedral armor contrast
        sc.add_crystal_prism(
            (float(anc_g[0] + f_dir[0] * 0.6), float(anc_g[1] + f_dir[1] * 0.6), float(anc_g[2] + f_dir[2] * 0.6)),
            f_dir, f_len * 0.74, 0.42, M4, part_base + 3, n_sides=4, tip_frac=0.78,
        )

        # ALTERNATING LUMINOUS SAPPHIRE PHOTONIC PRISM BAR (M6) nestled crisply between adjacent golden blade-feathers!
        if fi < n_feathers - 1:
            u_prism = u_gold + (0.31 / max(1, n_feathers - 1))
            anc_p = _eval_spar(u_prism) + R @ np.array([0.0, -0.35, 0.32], dtype=np.float32)
            p_len = f_len * (0.96 + energy_boost * 0.14)
            p_dir = wv(f_drop[0] + (fi + 0.5) * 0.08, f_drop[1] + (fi + 0.5) * 0.05, f_drop[2] + 0.04)
            # Crisp hexagonal photonic prism bar in blazing radiant sapphire-cyan (M6)!
            sc.add_crystal_prism(
                (float(anc_p[0]), float(anc_p[1]), float(anc_p[2])),
                p_dir, p_len, 0.58 + energy_boost * 0.08, M6, part_base + 5, n_sides=6, tip_frac=0.68,
            )
            # Tiny golden emitter ferrule socket anchoring each photonic bar cleanly into the wing spar
            sc.add_ring_torus(
                (float(anc_p[0]), float(anc_p[1]), float(anc_p[2])),
                0.76, 0.24, M2, part_base + 3, rot_mat=R @ rot_x(90.0), n_seg=8, n_sides=4,
            )

    return tip_pt


def _add_radiant_judgement_lance_halberd(
    sc: ItemSculptBuilder,
    grip_pos: tuple[float, float, float],
    rot_mat: np.ndarray,
    shaft_len: float,
    part_base: int,
    glow_boost: float = 0.0,
) -> tuple[float, float, float]:
    """Sculpt Luxion's towering Radiant Judgement Lance-Halberd (fluted silver-gold polearm, Maltese cathedral guard, halberd wing-blades & solar lance tip!)."""
    g = np.asarray(grip_pos, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def lp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = g + R @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def lv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    p_butt = lp(0.0, -5.8, 0.0)
    p_head = lp(0.0, shaft_len, 0.0)

    # 1. Honed Cathedral Silver-Steel Shaft + Brushed-Gold & Bronze Binding Rings + Golden Finial Pommel!
    sc.sculpt_capsule(p_butt, p_head, 0.62, 0.72, M4, part_base, relief=RELIEF_FLUTED_ARMOR)
    for ry_f in (-4.8, -1.2, 2.4, shaft_len - 1.8):
        sc.add_ring_torus(lp(0.0, ry_f, 0.0), 0.96, 0.30, M2, part_base, rot_mat=R @ rot_x(90.0), n_seg=12, n_sides=5)
    sc.add_crystal_prism(p_butt, lv(0.0, -1.0, 0.0), 3.2, 0.70, M2, part_base, n_sides=4, tip_frac=0.76)
    sc.add_faceted_gem(lp(0.0, -5.2, 0.0), (0.82, 0.94, 0.82), M6, part_base + 1, rot_mat=R, n_sides=6)

    # 2. Ornate Golden Cathedral Maltese Crossguard Lantern Housing + Blazing Sapphire Prism Heart!
    sc.add_beveled_box(p_head, (3.2, 2.6, 2.2), 0.42, M2, part_base + 2, rot_mat=R, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(p_head, 2.15, 0.40, M2, part_base + 2, rot_mat=R, n_seg=14, n_sides=5)
    sc.add_faceted_gem(
        lp(0.0, shaft_len, 0.0),
        (1.25 + glow_boost * 0.22, 1.55 + glow_boost * 0.22, 1.45),
        M6, part_base + 3, rot_mat=R, n_sides=6,
    )

    # 3. Sweeping Asymmetric Templar Halberd Axe-Wing & Counter-Beak flanking the Lance Head!
    # Main Cathedral Halberd Crescent Blade (-X): Ivory-Gold Armored Cheek + Blazing Sapphire Photonic Cutting Edge (M6)!
    sc.add_beveled_box(
        lp(-2.8, shaft_len + 1.8, 0.0), (3.8, 5.2, 0.85), 0.24,
        M1, part_base + 4, rot_mat=R @ rot_z(10.0), relief=RELIEF_FLUTED_ARMOR,
    )
    sc.add_spline_tube(
        [
            lp(-1.4, shaft_len + 4.8, 0.0),
            lp(-4.6, shaft_len + 3.4, 0.0),
            lp(-5.2, shaft_len + 0.6, 0.0),
            lp(-3.2, shaft_len - 1.8, 0.0),
        ],
        [0.48, 0.86 + glow_boost * 0.16, 0.82 + glow_boost * 0.16, 0.36],
        [0.32, 0.44, 0.42, 0.24],
        mat_id=M6, part_id=part_base + 5, n_rings=12, n_sides=5,
    )
    # Counter Templar Fluke Spike (+X): Brushed-Gold Curved Cathedral Fluke with Solar-Gold Tip!
    sc.add_crystal_prism(lp(1.3, shaft_len + 1.1, 0.0), lv(0.92, 0.36, 0.0), 3.8, 0.80, M2, part_base + 4, n_sides=4, tip_frac=0.76)
    sc.add_crystal_prism(lp(1.3, shaft_len - 0.5, 0.0), lv(0.86, -0.48, 0.0), 2.8, 0.60, M5, part_base + 5, n_sides=4, tip_frac=0.78)

    # 4. Towering Radiant Solar-Gold Judgement Spearhead Blade (M5) with Ivory-Gold Fullered Ridge!
    s_len = 8.4 + glow_boost * 1.1
    sc.add_crystal_prism(lp(0.0, shaft_len + 1.2, 0.0), lv(0.0, 1.0, 0.0), s_len, 1.38 + glow_boost * 0.16, M5, part_base + 6, n_sides=4, tip_frac=0.74)
    sc.add_crystal_prism(lp(0.0, shaft_len + 1.0, 0.0), lv(0.0, 1.0, 0.0), s_len * 0.52, 0.84, M2, part_base + 4, n_sides=4, tip_frac=0.65)
    # Glowing solar-gold photonic rings spiraling near the lance tip
    sc.add_ring_torus(lp(0.0, shaft_len + 3.2, 0.0), 1.55, 0.24, M5, part_base + 6, rot_mat=R @ rot_x(90.0), n_seg=12, n_sides=5)
    return lp(0.0, shaft_len + s_len * 0.72, 0.0)


def _add_holographic_aegis_greatshield(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    part_base: int,
    glow_boost: float = 0.0,
) -> tuple[float, float, float]:
    """Sculpt Luxion's Holographic Sapphire-Gold Templar Aegis Greatshield (ivory-gold cathedral frame, glowing sapphire photonic field & solar Maltese cross!)."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def sp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def sv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # 1. Sculpted Ivory-Marble & Brushed-Gold Cathedral Greatshield Frame (Crisp Gothic Heater Silhouette!)
    # Upper armored ivory cathedral shield arch & lower tapered gothic point
    sc.add_beveled_box(sp(0.0, 1.4, -0.35), (6.4, 5.2, 1.05), 0.36, M1, part_base, rot_mat=R, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box(sp(0.0, -2.5, -0.35), (4.6, 3.8, 0.98), 0.34, M1, part_base, rot_mat=R, relief=RELIEF_FLUTED_ARMOR, top_scale=1.32)
    sc.add_crystal_prism(sp(0.0, -4.0, -0.35), sv(0.0, -1.0, 0.0), 3.0, 1.55, M2, part_base + 1, n_sides=4, tip_frac=0.76)

    # Heavy Brushed-Gold Cathedral Perimeter Rim Pillars & Top Crowned Arch!
    rim_pts_l = [sp(0.0, 4.4, 0.05), sp(-3.5, 3.8, 0.05), sp(-3.3, -0.6, 0.05), sp(-2.2, -4.1, 0.05), sp(0.0, -6.4, 0.05)]
    rim_pts_r = [sp(0.0, 4.4, 0.05), sp(3.5, 3.8, 0.05), sp(3.3, -0.6, 0.05), sp(2.2, -4.1, 0.05), sp(0.0, -6.4, 0.05)]
    for rp in (rim_pts_l, rim_pts_r):
        sc.add_spline_tube(rp, [0.64, 0.68, 0.64, 0.56, 0.50], None, mat_id=M2, part_id=part_base + 1, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=6)
    # Twin Golden Seraphic Corner Finials crowning the top shoulders of the shield
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism(sp(sx * 3.4, 3.9, 0.1), sv(sx * 0.45, 0.88, 0.12), 2.4, 0.56, M2, part_base + 1, n_sides=4, tip_frac=0.76)

    # 2. Recessed Deep Obsidian-Indigo Backing + Holographic Radiant Sapphire-Cyan Photonic Field Grid (M6)!
    sc.add_beveled_box(sp(0.0, 0.2, 0.18), (5.0, 6.8, 0.42), 0.16, M7, part_base + 2, rot_mat=R)
    # Glowing Holographic Sapphire Perimeter Frame & Diagonal Photonic Projection Ribs (M6)
    holo_l = [sp(0.0, 3.4, 0.52), sp(-2.55, 2.9, 0.52), sp(-2.35, -0.6, 0.52), sp(-1.45, -3.2, 0.52), sp(0.0, -4.9, 0.52)]
    holo_r = [sp(0.0, 3.4, 0.52), sp(2.55, 2.9, 0.52), sp(2.35, -0.6, 0.52), sp(1.45, -3.2, 0.52), sp(0.0, -4.9, 0.52)]
    hr_w = 0.34 + glow_boost * 0.10
    for hp in (holo_l, holo_r):
        sc.add_spline_tube(hp, [hr_w] * 5, None, mat_id=M6, part_id=part_base + 3, n_rings=10, n_sides=5)
    # Expanding Floating Holographic Sapphire Outer Aegis Halo Ring hovering slightly in front of shield face!
    sc.add_ring_torus(
        sp(0.0, 0.4, 0.85), 3.35 + glow_boost * 0.45, 0.28 + glow_boost * 0.08,
        M6, part_base + 3, rot_mat=R, n_seg=18, n_sides=5,
    )

    # 3. Proud Glowing Solar-Gold Templar Maltese Cross Emblem (M5) embossed cleanly at center of the Holographic Aegis!
    # Vertical & horizontal flared solar-gold cross bars + central blazing sapphire jewel boss!
    sc.sculpt_capsule(sp(0.0, -3.6, 0.72), sp(0.0, 3.2, 0.72), 0.58, 0.58, M5, part_base + 4)
    sc.sculpt_capsule(sp(-2.3, 0.6, 0.72), sp(2.3, 0.6, 0.72), 0.56, 0.56, M5, part_base + 4)
    # Flared Maltese Cross tips on all 4 cardinal arms of the shield emblem
    for fx, fy in ((0.0, 3.0), (0.0, -3.3), (-2.15, 0.6), (2.15, 0.6)):
        sc.add_faceted_gem(sp(fx, fy, 0.78), (0.74, 0.74, 0.46), M5, part_base + 4, rot_mat=R, n_sides=4)
    sc.add_faceted_gem(
        sp(0.0, 0.6, 1.05),
        (1.08 + glow_boost * 0.20, 1.24 + glow_boost * 0.20, 0.74),
        M6, part_base + 5, rot_mat=R, n_sides=6,
    )
    return sp(0.0, 0.6, 1.25)


def _add_luxion_greathelm_and_solar_halo_crown(
    sc: ItemSculptBuilder,
    tp: Callable[[float, float, float], tuple[float, float, float]],
    tv: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    R_t: np.ndarray,
    col: int,
    ang: float,
    part_base: int,
) -> None:
    """Sculpt Luxion's austere gilded winged Templar Greathelm with blazing sapphire visor eyes & elevated Spoked Golden Solar-Halo Sunburst Crown!"""
    head_y = 11.4
    head_z = 1.05
    R_h = R_t

    # 1. ARMORED GORGET COLLAR & ROYAL SAPPHIRE-INDIGO CATHEDRAL MANTLE NECKPIECE
    sc.sculpt_capsule(tp(0.0, head_y - 4.4, head_z - 0.1), tp(0.0, head_y - 1.8, head_z), 2.35, 2.05, M3, part_base, relief=RELIEF_BROCADE)
    sc.add_ring_torus(tp(0.0, head_y - 3.0, head_z + 0.1), 2.85, 0.62, M2, part_base, rot_mat=R_h @ rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_beveled_box(tp(0.0, head_y - 3.3, head_z + 2.3), (4.6, 1.8, 1.6), 0.36, M1, part_base, rot_mat=R_h, relief=RELIEF_FLUTED_ARMOR)

    # 2. AUSTERE IVORY-MARBLE & GILDED WINGED TEMPLAR GREATHELM!
    # Tall sculpted cathedral ivory-marble helm barrel & domed gothic crown
    sc.add_beveled_box(
        tp(0.0, head_y + 0.2, head_z + 0.1), (5.5, 6.2, 5.8), 1.05,
        M1, part_base + 1, rot_mat=R_h, relief=RELIEF_FLUTED_ARMOR, top_scale=0.84,
    )
    sc.sculpt_ellipsoid(
        tp(0.0, head_y + 2.5, head_z - 0.1), (2.75, 2.55, 2.95),
        M1, part_base + 1, local_rot=R_h, relief=RELIEF_FLUTED_ARMOR,
    )
    # Sculpted Gilded Crest Fin running front-to-back over the Greathelm crown (M2)
    sc.add_spline_tube(
        [
            tp(0.0, head_y + 3.4, head_z + 2.5),
            tp(0.0, head_y + 5.1, head_z + 0.4),
            tp(0.0, head_y + 4.4, head_z - 2.3),
            tp(0.0, head_y + 1.2, head_z - 3.2),
        ],
        [0.48, 0.78, 0.70, 0.46], None,
        mat_id=M2, part_id=part_base + 2, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=5,
    )
    # Prominent Gilded Templar Cruciform Faceplate Frame & Brow Diadem (M2)
    sc.add_beveled_box(
        tp(0.0, head_y + 1.85, head_z + 2.95), (5.6, 1.05, 1.25), 0.24,
        M2, part_base + 2, rot_mat=R_h, relief=RELIEF_FLUTED_ARMOR,
    )
    # Vertical Gilded Nasal / Cross-Bridge bisecting the visor slit
    sc.add_beveled_box(
        tp(0.0, head_y - 0.15, head_z + 3.15), (0.95, 5.4, 1.05), 0.20,
        M2, part_base + 2, rot_mat=R_h,
    )
    # Lower Gilded Chin & Cheek Breathing Grates (austere Templar greathelm jaw!)
    sc.add_beveled_box(
        tp(0.0, head_y - 1.95, head_z + 2.55), (4.6, 2.0, 1.75), 0.36,
        M1, part_base + 1, rot_mat=R_h, relief=RELIEF_FLUTED_ARMOR, top_scale=0.86,
    )
    sc.add_beveled_box(
        tp(0.0, head_y - 2.55, head_z + 2.85), (3.8, 0.65, 1.25), 0.18,
        M2, part_base + 2, rot_mat=R_h,
    )

    # DEEP OBSIDIAN-INDIGO VISOR SLIT RECESS (M7) + BLAZING SAPPHIRE-CYAN VISOR EYES (M6)!
    sc.add_beveled_box(
        tp(0.0, head_y + 0.45, head_z + 2.68), (5.05, 1.72, 1.15), 0.16,
        M7, part_base + 3, rot_mat=R_h,
    )
    eye_s = 1.22 if col in (8, 9, 10, 11) else (1.06 + 0.06 * math.sin(ang))
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(
            tp(sx * 1.50, head_y + 0.50, head_z + 3.28),
            (1.04 * eye_s, 0.52 * eye_s, 0.54),
            M6, part_base + 4, local_rot=R_h @ rot_z(-sx * 12.0) @ rot_y(sx * 12.0),
        )
        # Subtle radiant sapphire visor glint extending outward along the temple slit
        sc.add_crystal_prism(
            tp(sx * 2.22, head_y + 0.56, head_z + 3.06),
            tv((sx * 0.88, 0.24, -0.40)),
            1.55 * eye_s, 0.30, M6, part_base + 4, n_sides=4, tip_frac=0.78,
        )

    # Blazing Brow Solar-Gold Jewel embedded at the center of the Templar Greathelm forehead cross!
    brow_s = 1.22 if col in (8, 9, 11) else 1.04
    sc.add_faceted_gem(
        tp(0.0, head_y + 1.90, head_z + 3.60),
        (0.76 * brow_s, 1.06 * brow_s, 0.62),
        M5, part_base + 5, rot_mat=R_h, n_sides=6,
    )

    # TWIN SWEEPING GILDED HELM-WINGS FLANKING THE TEMPLES OF THE GREATHELM!
    for sx in (-1.0, 1.0):
        # Gold winged brow boss anchor at temple
        sc.sculpt_ellipsoid(tp(sx * 2.95, head_y + 1.5, head_z + 0.6), (0.88, 1.05, 0.92), M2, part_base + 6, local_rot=R_h)
        # 3 crisp sweeping tiered gilded helm-wing blades rising cleanly off each temple!
        for wi, (wy_o, wz_o, w_len, w_dir) in enumerate([
            (2.2, 0.4,  4.8, (0.64, 0.72, -0.26)),
            (1.3, -0.3, 4.2, (0.76, 0.56, -0.32)),
            (0.4, -0.9, 3.4, (0.82, 0.34, -0.46)),
        ]):
            sc.add_crystal_prism(
                tp(sx * 2.9, head_y + wy_o, head_z + wz_o),
                tv((sx * w_dir[0], w_dir[1], w_dir[2])),
                w_len, 0.58 - wi * 0.06,
                M2 if wi != 1 else M1, part_base + 6, n_sides=4, tip_frac=0.78,
            )

    # 3. ELEVATED SPOKED GOLDEN SOLAR-HALO SUNBURST CROWN (Iconic floating Archangel Halo behind & above the Greathelm!)
    halo_y = head_y + 3.45
    halo_z = head_z - 2.65
    halo_spin = math.degrees(ang) * 0.35 + (col * 16.0 if col >= 8 else 0.0)
    halo_r = 5.45
    halo_boost = 1.18 if col in (8, 9, 11) else (1.08 if col == 10 else 1.0)

    # Double Concentric Brushed-Gold Cathedral Halo Rings (M2) + Inner Blazing Solar-Gold Photonic Ring (M5)!
    sc.add_ring_torus(tp(0.0, halo_y, halo_z), halo_r, 0.58, M2, part_base + 7, rot_mat=R_h, n_seg=22, n_sides=6)
    sc.add_ring_torus(tp(0.0, halo_y, halo_z + 0.16), halo_r * 0.78, 0.34 * halo_boost, M5, part_base + 8, rot_mat=R_h, n_seg=20, n_sides=5)
    sc.add_ring_torus(tp(0.0, halo_y, halo_z - 0.14), halo_r * 0.62, 0.28, M2, part_base + 7, rot_mat=R_h, n_seg=16, n_sides=5)

    # 12 RADIATING SPOKED SOLAR-HALO SUNBURST RAYS (alternating long solar-gold cathedral spires & sapphire-tipped spokes!)
    # Upper & side sunburst spokes tower proudly; lower spokes stay compact so they never clash with shoulders!
    for si in range(12):
        sa = math.radians(si * 30.0 + 90.0)  # si=0 points straight UP (+Y) for supreme vertical cathedral symmetry!
        ca, s_y = math.cos(sa), math.sin(sa)
        # Inner gold spoke connecting inner ring to outer halo ring
        p_in = tp(ca * (halo_r * 0.58), halo_y + s_y * (halo_r * 0.58), halo_z)
        p_out = tp(ca * halo_r, halo_y + s_y * halo_r, halo_z)
        sc.sculpt_capsule(p_in, p_out, 0.28, 0.32, M2, part_base + 7)

        # Outer sunburst spike radiating beyond the halo ring (skip bottom-most 3 rays that sit behind torso!)
        if s_y > -0.45:
            is_major = (si % 2 == 0)
            # Crown top ray (si==0) is extra regal; keep strictly within y <= +41.5 to preserve zero clip!
            sp_len = (4.2 if si == 0 else (3.5 if is_major else 2.4)) * (1.0 + (halo_boost - 1.0) * 0.4)
            sp_w = 0.66 if is_major else 0.44
            sc.add_crystal_prism(
                p_out, tv((ca, s_y, 0.0)),
                sp_len, sp_w,
                M5 if is_major else M6, part_base + 8, n_sides=4, tip_frac=0.76,
            )
            if is_major:
                # Brushed-gold chevron cuff seating each major sunburst spoke onto the outer halo ring
                sc.sculpt_ellipsoid(p_out, (0.64, 0.64, 0.54), M2, part_base + 7, local_rot=R_h)


def build_e14_luxion(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (0.72 if mode == "idle" else 0.56)
    if is_act:
        bob = {8: -0.35, 9: 0.0, 10: -0.68, 11: -0.95}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 10.5
        yaw_deg = math.sin(ang) * 3.8
    elif is_act:
        if col == 8:
            pitch_deg = -2.5   # Lifts Judgement Lance & Aegis Shield wide flanking shoulders gathering twin judgement spheres!
            yaw_deg = 0.0
        elif col == 9:
            pitch_deg = -2.0   # Flares ALL 6 Seraphic Shield-Wings into angelic starburst + chest Rose-Window Aegis supernova!
            yaw_deg = 0.0
        elif col == 10:
            pitch_deg = 9.5    # Lunges forward unleashing sweeping twin-arc golden-sapphire cross-slash crescent!
            yaw_deg = 6.5
        else:
            pitch_deg = -4.0   # Sweeps upper shield-wings skyward firing dual vertical cathedral sunburst pillars!
            yaw_deg = 0.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    # Towering Archangel Grand Inquisitor stature: Maltese halo ring at y ~ +1.0, Solar-Halo Crown / Sunburst Pillars up to y ~ +40.6!
    core_y = 17.9 + bob * 0.52

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(core_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # ==========================================================================
    # 1. SPINNING GOLDEN MALTESE-CROSS HALO RING + FLOATING ARMORED GREAVES
    #    & ROYAL SAPPHIRE-INDIGO TEMPLAR TABARD / TASSETS!
    # ==========================================================================
    halo_spin_deg = math.degrees(ang) + (col * 28.0 if is_act else 0.0)
    cloak_pull = 4.6 if is_move else (3.8 if col == 10 else (1.5 if col == 11 else 2.2))

    # Spinning Golden Maltese-Cross Levitation Halo Ring beneath hovering armored sabatons!
    _add_maltese_halo_ring(
        sc, tp(0.0, -15.4, -0.4),
        R_t @ rot_x(10.0) @ rot_z(math.sin(ang) * 4.0),
        spin_deg=halo_spin_deg, radius=7.0, part_base=10,
        boost=0.85 if is_act else 0.25,
    )

    # Heavy Ivory-Gold Templar Waist Cincture + Glowing Solar-Gold Maltese Belt Buckle!
    sc.add_beveled_box(tp(0.0, -4.0, 0.1), (8.6, 2.7, 6.2), 0.62, M1, 14, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(tp(0.0, -4.0, 0.1), 4.5, 0.54, M2, 14, rot_mat=R_t @ rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_beveled_box(tp(0.0, -4.0, 3.45), (2.4, 2.4, 0.95), 0.24, M2, 15, rot_mat=R_t)
    sc.add_faceted_gem(tp(0.0, -4.0, 4.05), (0.86, 0.86, 0.52), M5, 15, rot_mat=R_t, n_sides=4)

    # Articulated Floating Ivory-Gold Cathedral Plate Greaves & Armored Sabatons hovering solemnly above the halo!
    for sx in (-1.0, 1.0):
        leg_sw = (0.75 * sx) * (1.2 if is_move else 0.45) * math.sin(ang)
        hip = tp(sx * 2.2, -5.0, 0.1)
        knee = tp(sx * 2.5, -9.2, 0.7 + leg_sw * 0.4 - (1.2 if is_move else 0.0))
        ankle = tp(sx * 2.1, -13.1, -0.2 + leg_sw * 0.6 - (2.4 if is_move else 0.0))
        foot_tip = tp(sx * 2.1, -14.1, 1.6 + leg_sw * 0.5 - (2.2 if is_move else 0.0))
        sc.sculpt_capsule(hip, knee, 1.72, 1.46, M1, 16, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_ellipsoid(knee, (1.58, 1.68, 1.72), M2, 16, local_rot=R_t, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_capsule(knee, ankle, 1.44, 1.15, M1, 17, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_capsule(ankle, foot_tip, 1.12, 0.72, M4, 17, relief=RELIEF_FLUTED_ARMOR)
        sc.add_ring_torus(ankle, 1.24, 0.30, M2, 17, rot_mat=R_t @ rot_x(90.0), n_seg=10, n_sides=5)
        # Flared Ivory-Gold Cathedral Hip Tasset Armor Plates flanking thighs!
        sc.add_beveled_box(
            tp(sx * 4.5, -6.9, 0.2), (2.4, 5.4, 5.2), 0.46,
            M1, 18, rot_mat=R_t @ rot_z(-sx * 16.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.80,
        )
        sc.add_beveled_box(
            tp(sx * 4.7, -9.2, 0.2), (2.55, 0.72, 5.4), 0.18,
            M2, 18, rot_mat=R_t @ rot_z(-sx * 16.0),
        )

    # Regal Royal Sapphire-Indigo Templar Liturgical Tabard (Front & Rear, NON-emissive M3 with brushed-gold trim M2!)
    tab_top = [tp(-2.1, -4.4, 3.2), tp(0.0, -4.4, 3.6), tp(2.1, -4.4, 3.2)]
    tab_bot = [tp(-2.5, -13.2, 2.0 - cloak_pull * 0.22), tp(0.0, -14.2, 2.3 - cloak_pull * 0.22), tp(2.5, -13.2, 2.0 - cloak_pull * 0.22)]
    sc.add_billowing_cloth(
        tab_top, tab_bot, mat_id=M3, part_id=19, relief=RELIEF_BROCADE,
        belly=0.85, belly_dir=tv((0.0, -0.05, 1.0)), pleat_amp=0.22, pleat_freq=2,
        tatter_amp=0.0, seed=14, n_u=8, n_v=8, trim_mat=M2,
    )
    # Brushed-gold Maltese Cross embroidered directly on the front royal sapphire tabard (NON-emissive M2!)
    sc.sculpt_capsule(tp(0.0, -7.2, 3.45 - cloak_pull * 0.08), tp(0.0, -11.4, 2.95 - cloak_pull * 0.14), 0.34, 0.34, M2, 19)
    sc.sculpt_capsule(tp(-1.4, -9.2, 3.20 - cloak_pull * 0.10), tp(1.4, -9.2, 3.20 - cloak_pull * 0.10), 0.32, 0.32, M2, 19)

    # Flowing Split Royal Sapphire-Indigo Cathedral Rear War-Mantle (M3 with Gold Hem M2 — NON-emissive!)
    for sx in (-1.0, 1.0):
        rc_top = [tp(sx * 0.6, -3.4, -3.1), tp(sx * 3.6, -3.4, -2.5), tp(sx * 5.8, -3.8, -0.8)]
        rc_bot = [
            tp(sx * 1.2, -14.2, -7.6 - cloak_pull * 0.85),
            tp(sx * 5.2, -14.4, -6.6 - cloak_pull * 0.72),
            tp(sx * 7.2, -13.0, -3.4 - cloak_pull * 0.46),
        ]
        sc.add_billowing_cloth(
            rc_top, rc_bot, mat_id=M3, part_id=20 + (0 if sx < 0 else 1),
            relief=RELIEF_BROCADE, belly=2.0, belly_dir=tv((sx * 0.18, -0.10, -0.96)),
            pleat_amp=0.42, pleat_freq=3, tatter_amp=0.0, seed=24 if sx < 0 else 28,
            n_u=10, n_v=8, trim_mat=M2,
        )

    # ==========================================================================
    # 2. TOWERING IVORY-MARBLE & SOLAR-GOLD TEMPLAR CATHEDRAL PLATE TORSO
    #    + GLOWING SAPPHIRE-GOLD CATHEDRAL ROSE-WINDOW AEGIS CORE!
    # ==========================================================================
    # Royal Sapphire-Indigo Armored Surcoat Core + Sculpted Fluted Ivory-Marble Cathedral Breastplate!
    sc.add_beveled_box(tp(0.0, 2.2, -0.2), (9.6, 11.2, 6.8), 1.05, M3, 22, rot_mat=R_t, relief=RELIEF_BROCADE, top_scale=1.14)
    sc.add_beveled_box(
        tp(0.0, 2.8, 1.25), (9.8, 10.2, 5.4), 1.05,
        M1, 23, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR, top_scale=1.18,
    )
    # Brushed-gold Cathedral Rib Arches & Clavicle Harness framing the Ivory Breastplate!
    for sx in (-1.0, 1.0):
        sc.add_spline_tube(
            [tp(0.0, 7.6, 3.7), tp(sx * 4.2, 7.8, 2.8), tp(sx * 7.6, 6.6, 0.8)],
            [0.72, 0.78, 0.74], None, mat_id=M2, part_id=24, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=6,
        )
        sc.add_spline_tube(
            [tp(sx * 4.6, 5.4, 3.0), tp(sx * 4.2, 1.8, 3.5), tp(sx * 3.0, -2.2, 3.2)],
            [0.52, 0.56, 0.48], None, mat_id=M2, part_id=24, n_rings=8, n_sides=5,
        )

    # Monumental Tiered Ivory-Marble & Solar-Gold Cathedral Arch-Pauldrons!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 7.8, 6.3, 0.1), (5.6, 3.6, 7.2), 0.82,
            M1, 25, rot_mat=R_t @ rot_z(sx * 20.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.80,
        )
        # Golden cathedral arch rim & rising sunburst shoulder crest
        sc.add_ring_torus(
            tp(sx * 7.8, 5.8, 0.1), 3.25, 0.52,
            M2, 25, rot_mat=R_t @ rot_z(sx * 20.0) @ rot_x(90.0), n_seg=14, n_sides=5,
        )
        sc.add_crystal_prism(tp(sx * 8.2, 7.8, 0.4), tv((sx * 0.58, 0.80, 0.14)), 3.6, 0.78, M2, 26, n_sides=4, tip_frac=0.76)
        sc.add_faceted_gem(tp(sx * 8.5, 6.1, 2.8), (0.76, 0.92, 0.58), M6, 26, rot_mat=R_t, n_sides=6)

    # GLOWING SAPPHIRE-GOLD CATHEDRAL ROSE-WINDOW AEGIS CORE (Proud center chest landmark, z = +4.4..+5.8!)
    rz_c = 4.35
    rose_spin = math.degrees(ang) * 0.6 + col * 24.0
    rose_s = 1.32 if col == 9 else (1.14 if col in (8, 10, 11) else 1.0 + 0.06 * math.sin(ang))
    # Deep Obsidian Recessed Backing inside the Cathedral Rose-Window Frame (M7) so sapphire & gold stained glass glows!
    sc.sculpt_ellipsoid(tp(0.0, 2.5, rz_c - 0.1), (3.1, 3.1, 1.15), M7, 27, local_rot=R_t)
    # Ornate Brushed-Gold Gothic Rose-Window Outer Tracery Bezel (M2) + 8 Radial Golden Stained-Glass Mullions!
    sc.add_ring_torus(tp(0.0, 2.5, rz_c + 0.15), 3.18, 0.54, M2, 28, rot_mat=R_t, n_seg=18, n_sides=6)
    sc.add_ring_torus(tp(0.0, 2.5, rz_c + 0.35), 2.30 * min(1.12, rose_s), 0.32, M5, 29, rot_mat=R_t, n_seg=16, n_sides=5)
    for mi in range(8):
        ma = math.radians(mi * 45.0)
        sc.sculpt_capsule(
            tp(math.cos(ma) * 1.15, 2.5 + math.sin(ma) * 1.15, rz_c + 0.38),
            tp(math.cos(ma) * 3.15, 2.5 + math.sin(ma) * 3.15, rz_c + 0.22),
            0.22, 0.28, M2, 28,
        )
        # Alternating blazing Sapphire-Cyan (M6) & Solar-Gold (M5) cathedral rose-window petals!
        pa = math.radians(mi * 45.0 + 22.5)
        sc.add_faceted_gem(
            tp(math.cos(pa) * 2.15, 2.5 + math.sin(pa) * 2.15, rz_c + 0.42),
            (0.68, 0.68, 0.46), M6 if mi % 2 == 0 else M5, 29, rot_mat=R_t, n_sides=4,
        )
    # Central Faceted Radiant Sapphire-Cyan Aegis Heart Gem (M6) framed by a spinning Solar-Gold Cross!
    sc.add_faceted_gem(
        tp(0.0, 2.5, rz_c + 0.72),
        (1.48 * rose_s, 1.72 * rose_s, 1.08),
        M6, 30, rot_mat=R_t @ rot_z(rose_spin * 0.5), n_sides=8,
    )
    sc.add_ring_torus(
        tp(0.0, 2.5, rz_c + 0.62), 1.92 * min(1.15, rose_s), 0.26,
        M5, 30, rot_mat=R_t @ rot_x(52.0) @ rot_y(rose_spin), n_seg=14, n_sides=5,
    )

    # EPIC CATHEDRAL BACK BUTTRESSES & REAR ROSE-WINDOW RELIQUARY (-Z, commanding Y4 Back & TOP+28 views!)
    sc.add_beveled_box(tp(0.0, 2.6, -4.4), (8.2, 10.0, 3.2), 0.72, M1, 31, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(tp(0.0, 2.8, -5.9), 3.05, 0.52, M2, 32, rot_mat=R_t, n_seg=16, n_sides=6)
    sc.add_faceted_gem(tp(0.0, 2.8, -6.2), (1.58, 1.86, 0.96), M6, 32, rot_mat=R_t, n_sides=6)
    # Sculpted Golden Cathedral Wing-Mount Buttress Spine Arches + Rear Radiant Thruster Vents!
    for by_s in (-1.6, 5.8, 7.6):
        sc.add_crystal_prism(tp(0.0, by_s, -5.9), tv((0.0, 0.22, -0.97)), 2.2, 0.62, M2, 31, n_sides=4, tip_frac=0.76)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 3.6, 3.4, -5.2), (2.2, 8.6, 2.4), 0.42,
            M2, 32, rot_mat=R_t @ rot_z(-sx * 8.0), relief=RELIEF_FLUTED_ARMOR,
        )

    # ==========================================================================
    # 3. GILDED WINGED TEMPLAR GREATHELM, BLAZING SAPPHIRE VISOR EYES
    #    & ELEVATED SPOKED GOLDEN SOLAR-HALO SUNBURST CROWN
    # ==========================================================================
    _add_luxion_greathelm_and_solar_halo_crown(sc, tp, tv, R_t, col, ang, part_base=34)

    # ==========================================================================
    # 4. SIX LAYERED ARTICULATED IVORY-GOLD SERAPHIC MECHANICAL SHIELD-WINGS!
    #    (3 distinct pairs: Upper Arch, Mid Grand, Lower Guard — tiered golden
    #     blade-feathers alternating with luminous sapphire photonic prism bars!)
    # ==========================================================================
    wing_flap = math.sin(ang) * (5.5 if mode == "idle" else 9.0)
    upper_wing_tips: dict[float, tuple[float, float, float]] = {}

    # Tier root anchors on the rear cathedral buttresses (clean vertical spacing for 6 readable wings!)
    tier_roots = [
        (4.5, 6.8, -3.4),   # Tier 0: Upper Seraphic Arch-Wing
        (4.8, 3.6, -3.8),   # Tier 1: Mid Grand Seraphic Shield-Wing
        (4.2, 0.4, -3.6),   # Tier 2: Lower Descending Seraphic Guard-Wing
    ]
    for sx in (-1.0, 1.0):
        for tier in range(3):
            w_pid = (46 if sx < 0 else 66) + tier * 6
            rx0, ry0, rz0 = tier_roots[tier]
            w_root = tp(sx * rx0, ry0, rz0)
            phase_off = math.sin(ang - tier * 0.72) * (5.0 if mode == "idle" else 7.5)

            if col == 8:
                # ATK:8 — Seraphic Shield-Wings braced wide & proud framing the raised Lance & Aegis Shield!
                yaw_w = {0: 20.0, 1: 24.0, 2: 28.0}[tier]
                roll_w = {0: 4.0, 1: 0.0, 2: -4.0}[tier]
                w_rot = R_t @ rot_y(-sx * yaw_w) @ rot_z(-sx * roll_w) @ rot_x(-4.0)
                w_ls, w_zs, w_eb = 0.94, 1.02, 0.80
            elif col == 9:
                # ATK:9 — FULL 6-WING SERAPHIC ANGELIC STARBURST FLARE!
                yaw_w = {0: 12.0, 1: 14.0, 2: 18.0}[tier]
                roll_w = {0: 14.0, 1: 4.0, 2: -10.0}[tier]
                w_rot = R_t @ rot_y(-sx * yaw_w) @ rot_z(-sx * roll_w) @ rot_x(-2.0)
                w_ls, w_zs, w_eb = 0.95, 0.88, 1.0
            elif col == 10:
                # ATK:10 — Wings swept sharply back for maximum kinetic forward lunge!
                yaw_w = {0: 36.0, 1: 40.0, 2: 44.0}[tier]
                roll_w = {0: -4.0, 1: -6.0, 2: -8.0}[tier]
                w_rot = R_t @ rot_y(-sx * yaw_w) @ rot_z(sx * roll_w) @ rot_x(-8.0)
                w_ls, w_zs, w_eb = 0.90, 1.14, 0.86
            elif col == 11:
                # ATK:11 — Upper shield-wings sweep steeply SKYWARD firing dual vertical cathedral sunburst pillars!
                if tier == 0:
                    w_rot = R_t @ rot_y(-sx * 16.0) @ rot_z(-sx * 32.0) @ rot_x(4.0)
                    w_ls, w_zs, w_eb = 0.88, 0.86, 1.0
                elif tier == 1:
                    w_rot = R_t @ rot_y(-sx * 22.0) @ rot_z(-sx * 16.0) @ rot_x(2.0)
                    w_ls, w_zs, w_eb = 0.90, 0.94, 0.95
                else:
                    w_rot = R_t @ rot_y(-sx * 26.0) @ rot_z(sx * 4.0) @ rot_x(-2.0)
                    w_ls, w_zs, w_eb = 0.88, 1.02, 0.85
            elif is_move:
                yaw_w = {0: 34.0, 1: 38.0, 2: 42.0}[tier] + phase_off * 0.45
                w_rot = R_t @ rot_y(-sx * yaw_w) @ rot_z(sx * (phase_off * 0.35)) @ rot_x(-8.0)
                w_ls, w_zs, w_eb = 0.90, 1.15, 0.36
            else:
                yaw_w = {0: 22.0, 1: 26.0, 2: 30.0}[tier] + phase_off * 0.48
                w_rot = R_t @ rot_y(-sx * yaw_w) @ rot_z(sx * (phase_off * 0.32)) @ rot_x(-4.0)
                w_ls, w_zs, w_eb = 0.93, 1.08, 0.24

            wtip = _add_seraphic_mechanical_shield_wing(
                sc, w_root, w_rot, side=sx, tier=tier, part_base=w_pid,
                length_scale=w_ls, z_sweep=w_zs, energy_boost=w_eb,
            )
            if tier == 0:
                upper_wing_tips[sx] = wtip

    # ==========================================================================
    # 5. ARTICULATED ARMORED ARMS + TOWERING RADIANT JUDGEMENT LANCE-HALBERD (RIGHT, sx=-1)
    #    + HOLOGRAPHIC SAPPHIRE-GOLD TEMPLAR AEGIS GREATSHIELD (LEFT, sx=+1)!
    # ==========================================================================
    sw_x = math.sin(ang) * 1.1
    sw_y = math.cos(ang) * 0.9

    # --- RIGHT ARM (Character's Right = sx=-1.0, viewer's left): Radiant Judgement Lance-Halberd ---
    r_sh = tp(-7.6, 5.2, 0.4)
    if col == 8:
        # ATK:8 — Lifts Judgement Lance-Halberd wide flanking right shoulder (Greathelm & Halo Crown 100% clear!)
        r_el = tp(-10.8, 4.6, 2.2)
        r_ha = tp(-12.2, 7.4, 4.4)
        lance_rot = R_t @ rot_z(24.0) @ rot_x(10.0)
        lance_len = 7.2
        lance_glow = 0.90
    elif col == 9:
        # ATK:9 — Sweeps Judgement Lance wide outward-downward completing angelic sunburst stance!
        r_el = tp(-10.4, 1.4, 1.8)
        r_ha = tp(-12.6, -3.6, 3.6)
        lance_rot = R_t @ rot_z(142.0) @ rot_x(18.0)
        lance_len = 7.2
        lance_glow = 1.0
    elif col == 10:
        # ATK:10 — Lunges & sweeps Judgement Lance DIAGONALLY FORWARD unleashing twin-arc cross-slash crescent!
        r_el = tp(-9.0, 1.6, 5.0)
        r_ha = tp(-3.2, -1.6, 9.2)
        lance_rot = R_t @ rot_z(-62.0) @ rot_x(42.0)
        lance_len = 8.4
        lance_glow = 1.0
    elif col == 11:
        # ATK:11 — Elevates Judgement Lance firmly flanking right shoulder channeling dual cathedral sunburst pillars!
        r_el = tp(-10.4, 4.2, 2.0)
        r_ha = tp(-11.8, 6.8, 3.4)
        lance_rot = R_t @ rot_z(20.0) @ rot_x(8.0)
        lance_len = 7.0
        lance_glow = 1.0
    elif is_move:
        r_el = tp(-9.6, 1.8 + sw_y * 0.4, 0.8)
        r_ha = tp(-10.8, -0.4 + sw_y * 0.4, 5.6)
        lance_rot = R_t @ rot_z(18.0) @ rot_x(42.0)
        lance_len = 8.8
        lance_glow = 0.36
    else:
        r_el = tp(-9.6, 2.2 + sw_y * 0.4, 1.8)
        r_ha = tp(-11.2 + sw_x * 0.5, 3.4 + sw_y * 0.6, 5.8)
        lance_rot = R_t @ rot_z(16.0 + sw_x * 5.0) @ rot_x(16.0)
        lance_len = 8.8
        lance_glow = 0.25

    sc.sculpt_capsule(r_sh, r_el, 1.60, 1.38, M1, 86, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid(r_el, (1.52, 1.52, 1.52), M2, 86, local_rot=R_t)
    sc.sculpt_capsule(r_el, r_ha, 1.44, 1.24, M1, 87, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(r_ha, 1.36, 0.34, M2, 87, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=5)
    sc.sculpt_ellipsoid(r_ha, (1.30, 1.26, 1.30), M4, 88, local_rot=R_t)
    lance_tip_pt = _add_radiant_judgement_lance_halberd(sc, r_ha, lance_rot, shaft_len=lance_len, part_base=89, glow_boost=lance_glow)

    # --- LEFT ARM (Character's Left = sx=+1.0, viewer's right): Holographic Sapphire-Gold Templar Aegis Greatshield ---
    l_sh = tp(7.8, 5.2, 0.4)
    if col == 8:
        # ATK:8 — Raises Aegis Greatshield wide flanking left shoulder gathering twin judgement spheres!
        l_el = tp(11.4, 5.2, 2.2)
        l_ha = tp(13.0, 8.8, 4.4)
        sh_c = tp(14.0, 9.6, 5.6)
        sh_rot = R_t @ rot_y(-22.0) @ rot_z(-10.0)
        sh_glow = 0.92
    elif col == 9:
        # ATK:9 — Flings Aegis Greatshield wide outward-downward opening full Rose-Window Aegis supernova!
        l_el = tp(11.4, 1.4, 1.8)
        l_ha = tp(14.2, -3.8, 3.8)
        sh_c = tp(15.2, -3.4, 5.2)
        sh_rot = R_t @ rot_y(-24.0) @ rot_z(-16.0)
        sh_glow = 1.0
    elif col == 10:
        # ATK:10 — Braces Aegis Greatshield proudly outward while cleaving with the Judgement Lance!
        l_el = tp(10.8, 2.4, 2.4)
        l_ha = tp(12.6, 3.8, 5.2)
        sh_c = tp(13.8, 4.2, 6.4)
        sh_rot = R_t @ rot_y(-28.0) @ rot_z(-8.0)
        sh_glow = 0.86
    elif col == 11:
        # ATK:11 — Lifts Aegis Greatshield cleanly flanking left shoulder channeling dual sunburst pillars!
        l_el = tp(10.8, 4.6, 2.0)
        l_ha = tp(12.4, 8.4, 3.4)
        sh_c = tp(13.4, 9.0, 4.6)
        sh_rot = R_t @ rot_y(-18.0) @ rot_z(-6.0)
        sh_glow = 1.0
    elif is_move:
        l_el = tp(9.8, 1.8 - sw_y * 0.4, 1.4)
        l_ha = tp(10.4, 0.8 - sw_y * 0.4, 5.4)
        sh_c = tp(10.8, 1.0 - sw_y * 0.4, 7.0)
        sh_rot = R_t @ rot_y(-16.0) @ rot_x(10.0)
        sh_glow = 0.40
    else:
        l_el = tp(10.0, 2.2 - sw_y * 0.4, 1.8)
        l_ha = tp(11.0 - sw_x * 0.4, 2.4 - sw_y * 0.5, 5.2)
        sh_c = tp(12.0 - sw_x * 0.4, 2.6 - sw_y * 0.5, 6.4)
        sh_rot = R_t @ rot_y(-26.0) @ rot_z(-4.0)
        sh_glow = 0.28

    sc.sculpt_capsule(l_sh, l_el, 1.60, 1.38, M1, 96, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid(l_el, (1.52, 1.52, 1.52), M2, 96, local_rot=R_t)
    sc.sculpt_capsule(l_el, l_ha, 1.44, 1.24, M1, 97, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(l_ha, 1.36, 0.34, M2, 97, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=5)
    sc.sculpt_ellipsoid(l_ha, (1.30, 1.26, 1.30), M4, 98, local_rot=R_t)
    shield_boss_pt = _add_holographic_aegis_greatshield(sc, sh_c, sh_rot, part_base=99, glow_boost=sh_glow)

    # ==========================================================================
    # 6. SIGNATURE ATK:8..11 DRAMATIC CATHEDRAL INQUISITOR UNLEASH EFFECTS!
    #    (Winged Templar Greathelm & Spoked Solar-Halo Crown 100% UNOBSTRUCTED!)
    # ==========================================================================
    if col == 8:
        # ATK:8 — Gathers TWIN GOLDEN-SAPPHIRE JUDGEMENT SPHERES flanking raised Lance & Aegis Shield!
        sph_specs = [
            (tp(-14.2, 16.0, 5.6), 1.32, M5, M6),
            (tp(14.2,  16.0, 5.6), 1.32, M6, M5),
            (tp(-10.0, 13.6, 5.8), 0.86, M6, M5),
            (tp(10.0,  13.6, 5.8), 0.86, M5, M6),
        ]
        for wi, (sp_c, sp_sc, c_m, r_m) in enumerate(sph_specs):
            _add_judgement_sphere(sc, sp_c, R_t, scale=sp_sc, core_mat=c_m, part_id=106 + wi, ring_mat=r_m)
        # Luminous photonic conduits channeling from raised Lance & Shield down into chest Rose-Window Aegis Core!
        for src_p, arc_m, sx_a in ((lance_tip_pt, M5, -1.0), (shield_boss_pt, M6, 1.0)):
            mid_p = tp(sx_a * 8.4, 7.6, 6.6)
            dst_p = tp(sx_a * 2.2, 2.8, 6.2)
            sc.add_spline_tube([src_p, mid_p, dst_p], [0.46, 0.58, 0.38], None, mat_id=arc_m, part_id=110, n_rings=10, n_sides=5)
    elif col == 9:
        # ATK:9 — CHEST ROSE-WINDOW AEGIS SUPERNOVA (blazing cathedral rose mandala strictly centered at chest y=2.2, keeping Greathelm & Halo Crown 100% clear!)
        rw_c = tp(0.0, 2.2, 7.4)
        sc.add_ring_torus(rw_c, 6.4, 0.68, M5, 111, rot_mat=R_t, n_seg=22, n_sides=6)
        sc.add_ring_torus(tp(0.0, 2.2, 8.0), 8.2, 0.52, M6, 112, rot_mat=R_t, n_seg=22, n_sides=6)
        # Radiant 4-Point Solar-Gold Maltese Cross + 4 Diagonal Sapphire Sunburst Spokes bursting from the chest Rose-Window!
        for ri in range(8):
            ra = ri * (math.tau / 8.0)
            ca, sa = math.cos(ra), math.sin(ra)
            is_card = (ri % 2 == 0)
            # Keep upward spike (sa > 0.6) strictly below helm chin so Greathelm stays 100% unobstructed!
            ray_len = 2.4 if sa > 0.6 else (4.4 if is_card else 3.6)
            r_start = 4.5 if sa > 0.6 else 5.6
            sc.add_crystal_prism(
                tp(ca * r_start, 2.2 + sa * r_start, 7.8),
                tv((ca * 0.92, sa * 0.86, 0.36)),
                ray_len, 0.74 if is_card else 0.54,
                M5 if is_card else M6, 113, n_sides=4, tip_frac=0.76,
            )
            # Glowing stained-glass diamond petals nestled inside the rose supernova ring!
            pa = ra + math.pi / 8.0
            pca, psa = math.cos(pa), math.sin(pa)
            if psa < 0.72:
                sc.add_faceted_gem(
                    tp(pca * 4.4, 2.2 + psa * 4.4, 7.6),
                    (0.76, 0.76, 0.48), M6 if ri % 2 == 0 else M5, 113, rot_mat=R_t, n_sides=4,
                )
    elif col == 10:
        # ATK:10 — SWEEPING TWIN-ARC GOLDEN-SAPPHIRE CROSS-SLASH CRESCENT cleanly below Greathelm!
        for ci, (roll_z, y_off, z_off, mat_main, mat_trail) in enumerate([
            (28.0, -2.0, 8.2, M5, M6),
            (-26.0, -3.0, 7.0, M6, M5),
        ]):
            R_c = R_t @ rot_z(roll_z)

            def cp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_c @ np.array([x, y, z], dtype=np.float32)
                return tp(float(v[0]), y_off + float(v[1]), z_off + float(v[2]))

            cres_pts = [
                cp(-13.8, 3.8, -1.8),
                cp(-7.4, 0.4, 3.8),
                cp(0.0, -1.0, 6.2),
                cp(7.4, 0.4, 3.8),
                cp(13.8, 3.8, -1.8),
            ]
            sc.add_spline_tube(
                cres_pts, [0.34, 1.38, 1.92, 1.38, 0.34], [0.30, 0.84, 1.16, 0.84, 0.30],
                mat_id=mat_main, part_id=114 + ci, n_rings=16, n_sides=6,
            )
            trail_pts = [
                cp(-11.0, 2.0, -2.6),
                cp(-5.4, -0.8, 1.8),
                cp(0.0, -2.2, 3.8),
                cp(5.4, -0.8, 1.8),
                cp(11.0, 2.0, -2.6),
            ]
            sc.add_spline_tube(
                trail_pts, [0.24, 0.84, 1.14, 0.84, 0.24], None,
                mat_id=mat_trail, part_id=116 + ci, n_rings=14, n_sides=5,
            )
    elif col == 11:
        # ATK:11 — DUAL VERTICAL CATHEDRAL SUNBURST PILLARS firing skyward from raised upper Seraphic Shield-Wings!
        for sx in (-1.0, 1.0):
            beam_base = tp(sx * 9.8, 9.4, 0.8)
            beam_dir = tv((sx * 0.04, 0.99, 0.04))
            # Towering Blazing Solar-Gold Cathedral Sunburst Pillar (M5) + Inner Radiant Sapphire Photonic Core (M6)!
            sc.add_crystal_prism(beam_base, beam_dir, 14.2, 2.15, M5, 118 + (0 if sx < 0 else 1), n_sides=6, tip_frac=0.34)
            sc.add_crystal_prism(
                (beam_base[0], beam_base[1] + 0.8, beam_base[2] + 0.55),
                beam_dir, 12.6, 1.08, M6, 120, n_sides=6, tip_frac=0.42,
            )
            # Three Concentric Sapphire & Solar-Gold Cathedral Halo Shock Rings ascending each sunburst pillar!
            for rb_d, rb_r, rb_m in ((2.4, 3.20, M6), (6.2, 2.58, M5), (10.0, 1.94, M6)):
                sc.add_ring_torus(
                    (beam_base[0] + beam_dir[0] * rb_d, beam_base[1] + beam_dir[1] * rb_d, beam_base[2] + beam_dir[2] * rb_d),
                    rb_r, 0.48, rb_m, 121, rot_mat=R_t @ rot_x(90.0), n_seg=14, n_sides=5,
                )


# ==============================================================================
# BESPOKE PROJECTILE: vfx_boss_e14_radiant_judgement_cross (6x8 of 48x48, 0 clips!)
# Broadside flared golden-and-ivory Maltese Templar Judgement Lance-Cross ringed
# by animated radiant sapphire photonic halos — unmistakable silhouette at 48x48!
# ==============================================================================
def build_proj_e14_radiant_judgement_cross(sc: ItemSculptBuilder, col: int) -> None:
    """Broadside flared golden-and-ivory Maltese Templar Judgement Lance-Cross ringed by animated sapphire photonic halos."""
    spin = col * 60.0
    pulse = math.sin((col / 6.0) * math.tau)
    # Crisp upright-diagonal broadside presentation so the 4 flared Maltese Lance-Cross arms read unmistakably at 48x48!
    R_pose = rot_y(12.0) @ rot_x(-10.0) @ rot_z(spin * 0.25 + 8.0)

    def pp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = R_pose @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    # 1. Central Cathedral Rose-Window Boss Hub (Deep Obsidian Back + Brushed Gold Bezel + Blazing Sapphire Core!)
    sc.sculpt_ellipsoid(pp(0.0, 0.0, 0.0), (4.2, 4.2, 2.1), M7, 1, local_rot=R_pose)
    sc.add_ring_torus(pp(0.0, 0.0, 0.0), 4.2, 1.15, M2, 1, rot_mat=R_pose, n_seg=16, n_sides=6)
    sc.add_faceted_gem(
        pp(0.0, 0.0, 0.0),
        (2.8 + pulse * 0.25, 2.8 + pulse * 0.25, 3.4),
        M6, 2, rot_mat=R_pose, n_sides=8,
    )

    # 2. FOUR BOLD FLARED GOLDEN-AND-IVORY MALTESE TEMPLAR JUDGEMENT LANCE-CROSS ARMS!
    # Generous length (16..18.5) with crisp open negative space between the 4 flared Maltese arms!
    arm_specs = [
        (0.0,   1.0,  18.2, 1.00),  # Top Judgement Lance Spire (tallest!)
        (0.0,  -1.0,  16.8, 0.96),  # Bottom Cathedral Spire
        (1.0,   0.0,  15.6, 0.94),  # Right Flared Maltese Arm
        (-1.0,  0.0,  15.6, 0.94),  # Left Flared Maltese Arm
    ]
    for ai, (dx, dy, a_len, a_sc) in enumerate(arm_specs):
        ang_d = math.degrees(math.atan2(dy, dx)) - 90.0
        R_arm = R_pose @ rot_z(ang_d)
        # Flared Ivory-Marble Maltese Arm Plate (narrow neck near hub -> broad flared outer crown!)
        mid_p = R_arm @ np.array([0.0, a_len * 0.50, 0.0], dtype=np.float32)
        sc.add_beveled_box(
            (float(mid_p[0]), float(mid_p[1]), float(mid_p[2])),
            (4.8 * a_sc, a_len * 0.56, 2.0), 0.36,
            M1, 3 + ai, rot_mat=R_arm, relief=RELIEF_FLUTED_ARMOR, top_scale=1.52,
        )
        # Twin Bold Brushed-Gold Flared Maltese Outer Edge Guards creating the iconic forked swallowtail silhouette!
        for sx in (-1.0, 1.0):
            p_b = R_arm @ np.array([sx * 1.15 * a_sc, 3.0, 0.0], dtype=np.float32)
            p_t = R_arm @ np.array([sx * 4.25 * a_sc, a_len * 0.86, 0.0], dtype=np.float32)
            sc.sculpt_capsule(
                (float(p_b[0]), float(p_b[1]), float(p_b[2])),
                (float(p_t[0]), float(p_t[1]), float(p_t[2])),
                0.86, 1.15, M2, 7 + ai, relief=RELIEF_FLUTED_ARMOR,
            )
        # Blazing Solar-Gold Judgement Spearhead Spire shooting cleanly past the flared Maltese arm (M5)!
        p_s0 = R_arm @ np.array([0.0, 3.4, 0.0], dtype=np.float32)
        v_s = R_arm @ np.array([0.0, 1.0, 0.0], dtype=np.float32)
        sc.add_crystal_prism(
            (float(p_s0[0]), float(p_s0[1]), float(p_s0[2])),
            (float(v_s[0]), float(v_s[1]), float(v_s[2])),
            a_len * 0.94 + pulse * 0.45, 1.72 * a_sc, M5, 11 + ai, n_sides=4, tip_frac=0.72,
        )

    # 3. ANIMATED RADIANT SAPPHIRE PHOTONIC HALOS RINGING THE MALTESE CROSS (Sleek open radius preserving cross silhouette!)
    sc.add_ring_torus(
        pp(0.0, 0.0, 0.0), 10.6 + pulse * 0.55, 0.78,
        M6, 15, rot_mat=R_pose @ rot_x(26.0) @ rot_y(spin * 0.5), n_seg=20, n_sides=5,
    )
    sc.add_ring_torus(
        pp(0.0, 0.0, 0.0), 7.6 - pulse * 0.35, 0.62,
        M6, 16, rot_mat=R_pose @ rot_y(-30.0) @ rot_x(-22.0), n_seg=18, n_sides=5,
    )


def _measure_sheet_metrics(sheet: Image.Image, cols: int, rows: int, fw: int) -> tuple[int, float, float, dict[int, tuple[float, float]]]:
    """Return (clipped_cells, avg_band0_h_fill_pct, avg_band0_max_fill_pct, front_col_fills)."""
    arr = np.asarray(sheet)[..., 3] > 0
    clips = 0
    h_fills = []
    max_fills = []
    front_cols: dict[int, tuple[float, float]] = {}
    for r in range(rows):
        for c in range(cols):
            cell = arr[r * fw : (r + 1) * fw, c * fw : (c + 1) * fw]
            if np.any(cell[0, :]) or np.any(cell[-1, :]) or np.any(cell[:, 0]) or np.any(cell[:, -1]):
                clips += 1
            if r < 8:
                ys, xs = np.nonzero(cell)
                if len(ys) > 0:
                    hf = (float(ys.max() - ys.min() + 1) / float(fw)) * 100.0
                    wf = (float(xs.max() - xs.min() + 1) / float(fw)) * 100.0
                    h_fills.append(hf)
                    max_fills.append(max(hf, wf))
                    if r == 0 and c in (0, 8, 9, 10, 11):
                        front_cols[c] = (round(wf, 1), round(hf, 1))
    return clips, float(np.mean(h_fills)), float(np.mean(max_fills)), front_cols


def run_batch_12() -> None:
    t0 = time.perf_counter()
    print("[Batch 12] Baking E14 Grand Inquisitor Luxion (12x24 of 112x112)...")
    e14_base_scale = 1.94
    e14_spec = {M1, M2, M4, M8}
    e14_alb, e14_nrm, e14_emi = bake_single_boss_trio(
        "boss_e14_grand_inquisitor_luxion",
        build_e14_luxion,
        E14_PALETTES,
        E14_EMISSIVES,
        spec_mats=e14_spec,
        frame_px=112,
        base_scale=e14_base_scale,
    )
    c14, h14, m14, fc14 = _measure_sheet_metrics(e14_alb, 12, 24, 112)
    eff14, pop14 = _verify_zero_scale_pop(
        "boss_e14_grand_inquisitor_luxion",
        build_e14_luxion,
        E14_PALETTES,
        E14_EMISSIVES,
        e14_spec,
        112,
        e14_base_scale,
    )
    print(
        f"  -> E14 baked in {time.perf_counter() - t0:.2f}s "
        f"(clips={c14}, scale_pop_cells={pop14}, eff_scale={eff14:.3f}, "
        f"band0 H-fill={h14:.1f}%, max-span fill={m14:.1f}%, front W/H={fc14})"
    )
    assert c14 == 0, f"E14 clipped {c14} cells!"
    assert pop14 == 0, f"E14 had {pop14} scale-pop cells!"

    print("[Batch 12] Baking bespoke projectile (6x8 of 48x48) & bespoke sigil (128x128)...")
    p_e14 = bake_boss_projectile_trio(
        "vfx_boss_e14_radiant_judgement_cross",
        build_proj_e14_radiant_judgement_cross,
        E14_PALETTES,
        E14_EMISSIVES,
        spec_mats={M1, M2, M4, M8},
    )
    cp14, _, _, _ = _measure_sheet_metrics(Image.open(p_e14).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectile verified: E14 clips={cp14}")
    assert cp14 == 0, f"Projectile border clip! E14={cp14}"

    sig_e14 = bake_boss_sigil_png(
        "sigil_e14.png",
        primary_rgb=(255, 206, 56),
        secondary_rgb=(56, 204, 255),
        n_points=8,
        gear_notches=12,
        sigil_style="radiant_cross_sigil",
    )
    csig, _, _, _ = _measure_sheet_metrics(Image.open(sig_e14).convert("RGBA"), 1, 1, 128)
    print(f"  -> Sigil verified: sigil_e14.png clips={csig}")
    assert csig == 0, f"Sigil clipped! csig={csig}"

    board_p = render_boss_batch_turnaround_board(
        12,
        [
            (
                "boss_e14_grand_inquisitor_luxion",
                "E14 Đại Thẩm Phán Ánh Sáng Luxion",
                112,
                e14_alb,
                e14_nrm,
                e14_emi,
                p_e14,
                sig_e14,
            ),
        ],
    )
    print(f"[Batch 12] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_12()
