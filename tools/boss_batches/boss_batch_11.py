"""Batch 11 Expansion Boss Baker (S22 Necro-Lich Sovereign Malphas).

Bakes:
  - assets/creatures/boss_s22_necro_lich_malphas_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_s22_spectral_soul_scythe_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_s22.png (128x128, necro_rune_sigil)
  - exports/turnaround_boss_batch_11.png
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
    RELIEF_BONE_VEIN,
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
from lib_boss_sculptor import eval_catmull_rom

M7 = 7  # Deep obsidian-void recesses (hollow skull eye sockets, nasal cavity, hood interior, hollow ribcage vault, grimoire cover)
M8 = 8  # Deep underworld violet-plum brocade inner cloak lining & tattered necromancer stole (NON-emissive!)


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    act_map = {8: 0.55, 9: 0.96, 10: 1.0, 11: 0.46}
    rec_map = {8: -0.58, 9: -0.90, 10: 1.0, 11: 0.40}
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
# BOSS S22: NECRO-LICH SOVEREIGN MALPHAS ("Đại Tử Linh Pháp Vương Malphas")
# Terrifying sovereign Necro-Engine Arch-Lich levitating above a swirling
# spectral emerald-and-violet soul-vortex bound by heavy iron grave-chains;
# carved bleached ivory skull visage framed inside a deep tattered obsidian-
# and-slate hooded mantle, crowned with a towering 7-Horned Soulsteel &
# Bone-Spire Lich Crown with blazing emerald-cyan eye sockets; open skeletal
# bronze-bound ribcage housing a spinning Glowing Emerald Soul-Engine
# Phylactery Reactor; twin sweeping Mechanical Bone-Rib & Spectral-Lantern
# Arch-Wings (curved bone ribs & bronze exhaust pipes cradling glowing
# soul-flame pods — NEVER glowing cloth!); wielding a monumental Twin-Crescent
# Spectral Soul-Scythe in his right hand and a floating Runic Hexagram
# Grimoire & Soul-Orb on his left!
# ==============================================================================
S22_PALETTES = {
    M1: "reaper_cloak",  # Deep tattered obsidian-and-slate hooded mantle, ragged cloak tails & sleeves (NON-emissive!)
    M2: "ivory_bone",    # Bleached carved ivory skull, jaw, teeth, open ribcage, wing bone-ribs & crown bone-spires (NON-emissive!)
    M3: "bronze",        # Weathered grave-bronze ribcage engine clamps, exhaust pipes, lantern cages & trim (NON-emissive!)
    M4: "dark_steel",    # Forged Soulsteel & heavy iron grave-chains, 7-horned Lich Crown steel horns & scythe shaft (NON-emissive!)
    M5: "emerald",       # HDR Emissive #1: Saturated spectral emerald (eyes, phylactery heart, lantern flames, scythe edge, pillars)
    M6: "void_core",     # HDR Emissive #2: Saturated underworld violet (hexagram grimoire runes, soul-orb, outer vortex & trails)
    M7: "obsidian",      # Deep obsidian void recesses (hollow skull eye sockets, nose cleft, hollow ribcage vault, grimoire cover)
    M8: "aether_violet", # Deep underworld purple-violet tattered hood & mantle inner lining (NON-emissive!)
}
S22_EMISSIVES = {
    M5: ((36, 246, 162), (12, 162, 108)),   # Crisp saturated spectral emerald-cyan (ZERO white washout!)
    M6: ((184, 76, 255), (116, 28, 206)),   # Crisp saturated underworld violet (ZERO white washout!)
}


def _add_soul_wisp_orb(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    scale: float,
    core_mat: int,
    part_id: int,
    with_ring: bool = False,
) -> None:
    """Sculpt a haunting spectral soul-flame wisp orb with curled flame tail & optional runic halo."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def wp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R @ (np.array([x, y, z], dtype=np.float32) * scale)
        return (float(p[0]), float(p[1]), float(p[2]))

    sc.add_faceted_gem(wp(0.0, 0.0, 0.0), (1.12 * scale, 1.32 * scale, 1.05 * scale), core_mat, part_id, rot_mat=R, n_sides=6)
    sc.add_spline_tube(
        [wp(0.0, 0.7, 0.0), wp(0.55, 2.2, -0.2), wp(-0.25, 3.6, 0.1)],
        [0.64 * scale, 0.42 * scale, 0.14 * scale], None,
        mat_id=core_mat, part_id=part_id, n_rings=6, n_sides=5,
    )
    if with_ring:
        ring_m = M6 if core_mat == M5 else M5
        sc.add_ring_torus(
            wp(0.0, 0.0, 0.0), 1.95 * scale, 0.25 * scale,
            ring_m, part_id, rot_mat=R @ rot_x(58.0), n_seg=14, n_sides=5,
        )


def _add_grave_chain_ring(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    radius: float,
    rot_mat: np.ndarray,
    n_links: int,
    part_id: int,
    link_scale: float = 1.0,
) -> None:
    """Sculpt a chunky interlocking heavy iron grave-chain loop from alternating 3D steel links."""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)
    for li in range(n_links):
        a = (li / float(n_links)) * math.tau
        local_p = np.array([math.cos(a) * radius, 0.0, math.sin(a) * radius], dtype=np.float32)
        p = c + R @ local_p
        # Alternate flat and upright iron links along the chain tangent
        tang_deg = -math.degrees(a)
        twist = 90.0 if (li % 2 == 0) else 12.0
        L_rot = R @ rot_y(tang_deg) @ rot_x(twist)
        sc.add_ring_torus(
            (float(p[0]), float(p[1]), float(p[2])),
            0.86 * link_scale, 0.35 * link_scale,
            M4 if (li % 4 != 0) else M3,
            part_id,
            rot_mat=L_rot,
            n_seg=8, n_sides=4,
        )


def _add_spectral_lantern_pod(
    sc: ItemSculptBuilder,
    hang_pt: tuple[float, float, float],
    rot_mat: np.ndarray,
    scale: float,
    flame_mat: int,
    part_id: int,
    boost: float = 0.0,
) -> None:
    """Sculpt a grave-bronze spectral-lantern cage cradling a glowing emerald/violet soul-flame pod!"""
    h = np.asarray(hang_pt, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def lp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = h + R @ (np.array([x, y, z], dtype=np.float32) * scale)
        return (float(p[0]), float(p[1]), float(p[2]))

    # Bronze shackle link, lantern dome roof & spiked iron base cap
    sc.sculpt_capsule(lp(0.0, 0.3, 0.0), lp(0.0, -0.9, 0.0), 0.34 * scale, 0.38 * scale, M4, part_id)
    sc.add_ring_torus(lp(0.0, -1.1, 0.0), 1.38 * scale, 0.38 * scale, M3, part_id, rot_mat=R @ rot_x(90.0), n_seg=10, n_sides=5)
    sc.add_ring_torus(lp(0.0, -4.4, 0.0), 1.24 * scale, 0.36 * scale, M3, part_id, rot_mat=R @ rot_x(90.0), n_seg=10, n_sides=5)
    sc.sculpt_capsule(lp(0.0, -4.5, 0.0), lp(0.0, -5.8, 0.0), 0.64 * scale, 0.18 * scale, M4, part_id)
    # 3 vertical bronze cage bars framing the glowing soul-flame pod!
    for bi in range(3):
        ba = bi * (math.tau / 3.0) + 0.35
        bx, bz = math.cos(ba) * 1.36, math.sin(ba) * 1.36
        sc.sculpt_capsule(lp(bx, -1.1, bz), lp(bx * 0.90, -4.4, bz * 0.90), 0.22 * scale, 0.22 * scale, M3, part_id)
    # Blazing glowing Soul-Flame Pod cradled strictly INSIDE the bronze cage (bold & readable!)
    fs = (1.16 + boost * 0.30) * scale
    sc.add_faceted_gem(lp(0.0, -2.70, 0.0), (1.18 * fs, 1.65 * fs, 1.18 * fs), flame_mat, part_id + 1, rot_mat=R, n_sides=6)


def _add_bone_rib_lantern_wing(
    sc: ItemSculptBuilder,
    root: tuple[float, float, float],
    rot_mat: np.ndarray,
    side: float,
    part_base: int,
    spread: float = 1.0,
    lift_y: float = 0.0,
    z_sweep: float = 1.0,
    flame_boost: float = 0.0,
    sky_furnace: bool = False,
) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    """Sculpt a Mechanical Bone-Rib & Spectral-Lantern Arch-Wing (curved bone ribs + bronze exhaust pipes + glowing soul-flame pods — ZERO glowing cloth!)."""
    r0 = np.asarray(root, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def wp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = r0 + R @ np.array([side * x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def wv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([side * vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    sp = float(spread)
    zs = float(z_sweep)

    # 1. Primary Sweeping Mechanical Ivory Bone-Spine Upper Arch (Compact, towering & high-contrast silhouette!)
    arch_ctrl = [
        wp(0.0, 0.0, 0.0),
        wp(3.1 * sp, 6.6 + lift_y * 2.5, -2.8 * zs),
        wp(7.4 * sp, 13.8 + lift_y * 4.4, -4.8 * zs),
        wp(11.6 * sp, 10.8 + lift_y * 3.6, -6.6 * zs),
        wp(13.6 * sp, 4.8 + lift_y * 2.4, -8.0 * zs),
    ]
    sc.add_spline_tube(
        arch_ctrl, [1.50, 1.36, 1.22, 0.96, 0.60], None,
        mat_id=M2, part_id=part_base, relief=RELIEF_BONE_VEIN, n_rings=12, n_sides=7,
    )

    # 2. Twin Parallel Grave-Bronze Necro-Engine Exhaust Pipes & Soulsteel Rib-Clamps hugging the Bone Arch!
    pipe_ctrl = [
        wp(0.6, -1.2, -0.8),
        wp(3.6 * sp, 4.8 + lift_y * 2.0, -3.2 * zs),
        wp(7.4 * sp, 11.4 + lift_y * 3.8, -5.2 * zs),
        wp(10.8 * sp, 9.0 + lift_y * 3.2, -6.6 * zs),
    ]
    sc.add_spline_tube(
        pipe_ctrl, [0.88, 0.78, 0.72, 0.56], None,
        mat_id=M3, part_id=part_base + 1, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=6,
    )
    # Bronze clamping collars & shoulder boiler hinge
    for cl_p in (arch_ctrl[1], arch_ctrl[2], arch_ctrl[3]):
        sc.add_ring_torus(cl_p, 1.48, 0.44, M3, part_base + 2, rot_mat=R @ rot_y(side * 24.0), n_seg=10, n_sides=5)

    p_apex = arch_ctrl[2]
    p_outer = arch_ctrl[-1]

    # Top Wing Apex Soul-Furnace Exhaust Nozzle + Twin Curved Soulsteel Horn-Spurs!
    fin_dir = wv(0.12 if sky_furnace else 0.24, 0.96, -0.18)
    sc.sculpt_capsule(
        p_apex,
        (p_apex[0] + fin_dir[0] * 3.2, p_apex[1] + fin_dir[1] * 3.2, p_apex[2] + fin_dir[2] * 3.2),
        1.10, 0.84, M3, part_base + 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR,
    )
    sc.add_ring_torus(
        (p_apex[0] + fin_dir[0] * 3.0, p_apex[1] + fin_dir[1] * 3.0, p_apex[2] + fin_dir[2] * 3.0),
        1.15, 0.34, M4, part_base + 3, rot_mat=R @ rot_x(90.0), n_seg=10, n_sides=5,
    )
    # Glowing emerald soul-flame vent licking out of the wing furnace chimney!
    plume_len = 4.6 if sky_furnace else (3.2 + flame_boost * 1.4)
    sc.add_crystal_prism(
        (p_apex[0] + fin_dir[0] * 2.8, p_apex[1] + fin_dir[1] * 2.8, p_apex[2] + fin_dir[2] * 2.8),
        fin_dir, plume_len, 0.86 + flame_boost * 0.22, M5, part_base + 4, n_sides=5, tip_frac=0.72,
    )
    # Outer razor bone-scythe tip extending off arch_ctrl[-1]
    sc.add_crystal_prism(p_outer, wv(0.58, -0.72, -0.36), 4.8, 0.76, M4, part_base + 3, n_sides=4, tip_frac=0.80)

    # 3. FOUR SWEEPING CURVED MECHANICAL BONE-RIB PINIONS fanning cleanly with crisp negative space!
    P_arch, _, _, _, _ = eval_catmull_rom(arch_ctrl, 16)
    rib_specs = [
        # (arch_idx, mid_offset, tip_offset, r_root, r_tip)
        (4,  (1.8 * sp, -6.2, -1.6 * zs), (0.8 * sp, -14.0, -3.0 * zs), 0.88, 0.28),
        (7,  (2.5 * sp, -8.4, -2.0 * zs), (1.9 * sp, -17.4, -4.2 * zs), 0.96, 0.30),
        (10, (3.0 * sp, -7.8, -2.2 * zs), (3.1 * sp, -16.4, -4.8 * zs), 0.92, 0.28),
        (13, (2.6 * sp, -6.4, -2.0 * zs), (2.9 * sp, -13.6, -4.4 * zs), 0.80, 0.24),
    ]
    rib_mids: list[tuple[float, float, float]] = []
    for ri, (a_idx, m_off, t_off, r0_r, r1_r) in enumerate(rib_specs):
        rp0 = np.asarray(P_arch[a_idx], dtype=np.float32)
        rpm = rp0 + R @ np.array([side * m_off[0], m_off[1], m_off[2]], dtype=np.float32)
        rpt = rp0 + R @ np.array([side * t_off[0], t_off[1], t_off[2]], dtype=np.float32)
        rib_mids.append((float(rpm[0]), float(rpm[1]), float(rpm[2])))
        sc.add_spline_tube(
            [tuple(rp0), tuple(rpm), tuple(rpt)],
            [r0_r, r0_r * 0.72, r1_r], None,
            mat_id=M2, part_id=part_base + 5 + (ri % 3), relief=RELIEF_BONE_VEIN, n_rings=8, n_sides=6,
        )
        # Small dark steel ferrule tip at each bone-rib point
        sc.add_crystal_prism(tuple(rpt), wv(0.16, -0.95, -0.26), 2.3, 0.36, M4, part_base + 8, n_sides=4, tip_frac=0.78)

    # Mechanical Bronze Cross-Strut Linkage Bar bridging the 4 Bone Ribs cleanly (pure mechanical necro-engine craft!)
    sc.add_spline_tube(
        rib_mids, [0.54, 0.58, 0.56, 0.44], None,
        mat_id=M3, part_id=part_base + 9, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=5,
    )

    # 4. THREE PROMINENT CRADLED SPECTRAL-LANTERN SOUL-FLAME PODS hanging in open front-facing wing bays!
    lantern_anchors = [
        (P_arch[5],  1.16, M5),
        (P_arch[9],  1.24, M6 if side > 0 else M5),
        (P_arch[12], 1.12, M5 if side > 0 else M6),
    ]
    for li, (la_pt, l_sc, l_mat) in enumerate(lantern_anchors):
        # Project slightly forward & beneath the bone-arch so each blazing soul-lantern pod shines clearly in front & 3/4 views!
        drop = np.asarray(la_pt, dtype=np.float32) + R @ np.array([side * 0.7, -1.6, 1.4], dtype=np.float32)
        _add_spectral_lantern_pod(
            sc, (float(drop[0]), float(drop[1]), float(drop[2])),
            R, scale=l_sc, flame_mat=l_mat, part_id=part_base + 10 + (li % 2), boost=flame_boost,
        )

    return p_apex, p_outer


def _add_twin_crescent_soul_scythe(
    sc: ItemSculptBuilder,
    grip_pos: tuple[float, float, float],
    rot_mat: np.ndarray,
    shaft_len: float,
    part_base: int,
    glow_boost: float = 0.0,
) -> tuple[float, float, float]:
    """Sculpt Malphas's monumental Twin-Crescent Spectral Soul-Scythe (heavy soulsteel shaft, skull-socket guard, dual emerald-violet energy crescents!)."""
    g = np.asarray(grip_pos, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def sp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = g + R @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def sv(vx: float, vy: float, vz: float) -> tuple[float, float, float]:
        v = R @ np.array([vx, vy, vz], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    p_butt = sp(0.0, -5.8, 0.0)
    p_head = sp(0.0, shaft_len, 0.0)

    # Heavy Forged Soulsteel Polearm Shaft + Grave-Bronze Binding Collars + Spiked Bone Pommel!
    sc.sculpt_capsule(p_butt, p_head, 0.68, 0.76, M4, part_base, relief=RELIEF_FLUTED_ARMOR)
    for ry_f in (-4.8, -1.0, 2.6, shaft_len - 1.6):
        sc.add_ring_torus(sp(0.0, ry_f, 0.0), 1.02, 0.34, M3, part_base, rot_mat=R @ rot_x(90.0), n_seg=12, n_sides=5)
    sc.add_crystal_prism(p_butt, sv(0.0, -1.0, 0.0), 3.4, 0.72, M2, part_base, n_sides=4, tip_frac=0.76)
    sc.add_faceted_gem(sp(0.0, -5.2, 0.0), (0.85, 0.95, 0.85), M6, part_base + 1, rot_mat=R, n_sides=6)

    # Ornate Bronze-Bound Ivory Skull-Socket Scythe Head Collar + Top Bone Finial Spire!
    sc.add_beveled_box(p_head, (2.6, 2.8, 2.2), 0.48, M3, part_base + 2, rot_mat=R, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid(sp(0.0, shaft_len + 0.2, 0.9), (1.35, 1.50, 1.25), M2, part_base + 2, local_rot=R, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem(sp(0.0, shaft_len + 0.3, 1.9), (0.82, 0.96, 0.65), M5, part_base + 3, rot_mat=R, n_sides=6)
    sc.add_crystal_prism(sp(0.0, shaft_len + 1.4, 0.0), sv(0.0, 1.0, 0.0), 4.2, 0.82, M2, part_base + 2, n_sides=4, tip_frac=0.78)

    # PRIMARY GREAT-SCYTHE CRESCENT BLADE (Sweeping bold arch to -X with Bone-Steel Spine + Blazing Spectral Emerald Edge M5!)
    e_s = 1.0 + glow_boost * 0.22
    spine_main = [
        sp(-0.6, shaft_len + 0.8, 0.0),
        sp(-4.8, shaft_len + 2.2, 0.2),
        sp(-9.4, shaft_len + 0.2, 0.4),
        sp(-11.8, shaft_len - 4.4, 0.3),
    ]
    sc.add_spline_tube(
        spine_main, [1.05, 0.96, 0.78, 0.36], [0.68, 0.60, 0.48, 0.24],
        mat_id=M4, part_id=part_base + 4, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=6,
    )
    # Bleached ivory bone-ridge crest running along the scythe back
    sc.add_spline_tube(
        [sp(-0.8, shaft_len + 1.5, 0.0), sp(-5.2, shaft_len + 2.9, 0.1), sp(-9.4, shaft_len + 1.0, 0.3)],
        [0.54, 0.50, 0.32], None, mat_id=M2, part_id=part_base + 4, relief=RELIEF_BONE_VEIN, n_rings=8, n_sides=5,
    )
    # Razor Blazing Spectral Emerald Cutting Crescent Edge (M5)
    edge_main = [
        sp(-1.2, shaft_len - 0.6, 0.0),
        sp(-4.6, shaft_len + 0.6, 0.2),
        sp(-8.6, shaft_len - 1.4, 0.4),
        sp(-12.2, shaft_len - 6.0, 0.3),
    ]
    sc.add_spline_tube(
        edge_main, [0.76 * e_s, 1.12 * e_s, 0.96 * e_s, 0.24], [0.36, 0.44, 0.38, 0.18],
        mat_id=M5, part_id=part_base + 5, n_rings=14, n_sides=5,
    )

    # SECONDARY COUNTER-CRESCENT BLADE (Sweeping opposite to +X with Dark Steel Spine + Blazing Underworld-Violet Edge M6!)
    spine_sub = [
        sp(0.6, shaft_len + 0.2, 0.0),
        sp(3.6, shaft_len + 1.2, -0.2),
        sp(6.6, shaft_len - 0.6, -0.3),
        sp(7.8, shaft_len - 3.6, -0.2),
    ]
    sc.add_spline_tube(
        spine_sub, [0.84, 0.76, 0.58, 0.28], [0.54, 0.48, 0.38, 0.20],
        mat_id=M4, part_id=part_base + 6, n_rings=10, n_sides=6,
    )
    edge_sub = [
        sp(1.0, shaft_len - 0.8, 0.0),
        sp(3.6, shaft_len + 0.0, -0.2),
        sp(6.2, shaft_len - 1.8, -0.3),
        sp(8.2, shaft_len - 4.8, -0.2),
    ]
    sc.add_spline_tube(
        edge_sub, [0.58 * e_s, 0.88 * e_s, 0.72 * e_s, 0.20], [0.30, 0.36, 0.30, 0.16],
        mat_id=M6, part_id=part_base + 7, n_rings=12, n_sides=5,
    )

    return sp(-6.8, shaft_len + 1.0, 0.3)


def _add_hexagram_grimoire_and_orb(
    sc: ItemSculptBuilder,
    center: tuple[float, float, float],
    rot_mat: np.ndarray,
    part_base: int,
    spin_deg: float = 0.0,
    glow_boost: float = 0.0,
) -> tuple[float, float, float]:
    """Sculpt Malphas's floating open Runic Hexagram Grimoire & levitating Emerald-Violet Soul-Orb!"""
    c = np.asarray(center, dtype=np.float32)
    R = np.asarray(rot_mat, dtype=np.float32)

    def gp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = c + R @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    # Heavy Open Obsidian-Leather Grimoire Covers with Grave-Bronze Clasps & Bleached Ivory Open Pages!
    sc.sculpt_capsule(gp(0.0, -2.6, -0.4), gp(0.0, 2.2, -0.4), 0.78, 0.78, M3, part_base)
    for sx in (-1.0, 1.0):
        wing_rot = R @ rot_y(-sx * 28.0)
        # Dark obsidian leather book cover
        sc.add_beveled_box(gp(sx * 2.1, -0.2, -0.1), (3.8, 4.8, 0.72), 0.24, M7, part_base, rot_mat=wing_rot)
        # Bronze edge corner trim
        sc.add_beveled_box(gp(sx * 3.7, -0.2, -0.05), (0.65, 5.0, 0.86), 0.18, M3, part_base + 1, rot_mat=wing_rot)
        # Open bleached ivory runic grimoire pages
        sc.add_beveled_box(gp(sx * 1.9, -0.2, 0.45), (3.3, 4.3, 0.48), 0.16, M2, part_base + 2, rot_mat=wing_rot)
        # Glowing violet rune lines inscribed directly across the open pages!
        for ry_l in (-1.2, 0.0, 1.2):
            sc.sculpt_capsule(
                gp(sx * 0.7, ry_l, 0.78), gp(sx * 2.9, ry_l, 1.15),
                0.20, 0.20, M6, part_base + 3,
            )

    # Floating Glowing Runic Hexagram Star & Levitating Spectral Soul-Orb hovering right above the open Grimoire!
    orb_s = 1.0 + glow_boost * 0.38
    orb_c = gp(0.0, 3.6, 1.4)
    R_hex = R @ rot_y(spin_deg * 0.6)
    # Crisp 3D glowing Underworld-Violet Hexagram (two inverted triangles!) behind the Soul-Orb
    hex_r = 2.65 * orb_s
    for tri_sign in (1.0, -1.0):
        tri_pts = []
        for ti in range(3):
            a = math.radians(spin_deg * 0.5) + ti * (math.tau / 3.0) + (math.pi * 0.5 if tri_sign > 0 else -math.pi * 0.5)
            p_t = np.asarray(orb_c, dtype=np.float32) + R @ np.array([math.cos(a) * hex_r, math.sin(a) * hex_r, -0.4], dtype=np.float32)
            tri_pts.append((float(p_t[0]), float(p_t[1]), float(p_t[2])))
        for ti in range(3):
            sc.sculpt_capsule(tri_pts[ti], tri_pts[(ti + 1) % 3], 0.26, 0.26, M6, part_base + 4)

    # Blazing Faceted Spectral Emerald Soul-Orb + Tilted Violet Orbital Ring
    sc.add_faceted_gem(orb_c, (1.36 * orb_s, 1.36 * orb_s, 1.36 * orb_s), M5, part_base + 5, rot_mat=R_hex, n_sides=8)
    sc.add_ring_torus(orb_c, 2.35 * orb_s, 0.28, M6, part_base + 5, rot_mat=R @ rot_x(62.0) @ rot_y(spin_deg), n_seg=14, n_sides=5)
    return orb_c


def _add_malphas_skull_hood_7horn_crown(
    sc: ItemSculptBuilder,
    tp: Callable[[float, float, float], tuple[float, float, float]],
    tv: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    R_t: np.ndarray,
    col: int,
    ang: float,
    part_base: int,
) -> None:
    """Sculpt Malphas's carved bleached ivory skull visage, deep tattered obsidian-slate hood, blazing emerald eyes & towering 7-Horned Soulsteel & Bone-Spire Lich Crown!"""
    head_y = 11.8
    head_z = 1.25
    R_h = R_t

    # 1. DEEP TATTERED OBSIDIAN-SLATE HOODED MANTLE & GOTHIC POINTED COWL
    # Tapered pointed cowl arches behind the skull while dipping low behind crown so ALL 7 HORNS stand 100% unobstructed!
    h_flare = 1.05 if col == 11 else (1.02 if col in (8, 9) else 1.0)
    hood_top_out = [
        tp(-6.6 * h_flare, head_y + 2.6, head_z + 1.0),
        tp(-4.6 * h_flare, head_y + 4.8, head_z - 2.2),
        tp(0.0,            head_y + 5.8, head_z - 4.0),
        tp(4.6 * h_flare,  head_y + 4.8, head_z - 2.2),
        tp(6.6 * h_flare,  head_y + 2.6, head_z + 1.0),
    ]
    hood_bot_out = [
        tp(-6.0, head_y - 5.4, head_z + 0.6),
        tp(-4.4, head_y - 5.8, head_z - 3.4),
        tp(0.0,  head_y - 6.0, head_z - 4.8),
        tp(4.4,  head_y - 5.8, head_z - 3.4),
        tp(6.0,  head_y - 5.4, head_z + 0.6),
    ]
    sc.add_billowing_cloth(
        hood_top_out, hood_bot_out,
        mat_id=M1, part_id=part_base, relief=RELIEF_BROCADE,
        belly=2.4, belly_dir=tv((0.0, 0.18, -1.0)),
        pleat_amp=0.45, pleat_freq=3, tatter_amp=0.14, seed=41, n_u=14, n_v=10,
    )
    # Deep underworld-violet brocade inner hood lining (M8) + deep obsidian shadow recess behind the skull (M7)!
    hood_top_in = [
        tp(-5.9 * h_flare, head_y + 2.3, head_z + 1.3),
        tp(-4.0 * h_flare, head_y + 4.3, head_z - 1.6),
        tp(0.0,            head_y + 5.1, head_z - 3.2),
        tp(4.0 * h_flare,  head_y + 4.3, head_z - 1.6),
        tp(5.9 * h_flare,  head_y + 2.3, head_z + 1.3),
    ]
    hood_bot_in = [
        tp(-5.2, head_y - 5.0, head_z + 1.0),
        tp(-3.8, head_y - 5.4, head_z - 2.6),
        tp(0.0,  head_y - 5.6, head_z - 3.8),
        tp(3.8,  head_y - 5.4, head_z - 2.6),
        tp(5.2,  head_y - 5.0, head_z + 1.0),
    ]
    sc.add_billowing_cloth(
        hood_top_in, hood_bot_in,
        mat_id=M8, part_id=part_base + 1, relief=RELIEF_BROCADE,
        belly=1.8, belly_dir=tv((0.0, 0.14, -1.0)),
        pleat_amp=0.30, pleat_freq=3, tatter_amp=0.10, seed=43, n_u=12, n_v=8,
    )
    # Dramatic Pointed Gothic Arch-Lich Cowl Tail tapering behind cranium (epic Y2/Y4 silhouette!)
    sc.add_spline_tube(
        [tp(0.0, head_y + 5.6, head_z - 3.4), tp(0.0, head_y + 6.4, head_z - 6.0), tp(0.0, head_y + 3.0, head_z - 8.6)],
        [2.6, 1.8, 0.45], None, mat_id=M1, part_id=part_base, relief=RELIEF_BROCADE, n_rings=8, n_sides=7,
    )
    # Weathered Bronze Hood-Rim Trim & Deep Obsidian Shadow Backing behind skull
    sc.add_spline_tube(
        hood_top_out, [0.46, 0.56, 0.48, 0.56, 0.46], None,
        mat_id=M3, part_id=part_base + 2, n_rings=14, n_sides=6,
    )
    sc.sculpt_ellipsoid(tp(0.0, head_y + 0.4, head_z - 1.2), (4.6, 4.9, 3.6), M7, part_base + 3, local_rot=R_h)

    # 2. ARTICULATED SKELETAL CERVICAL SPINE + CARVED BLEACHED IVORY SKULL VISAGE!
    sc.sculpt_capsule(tp(0.0, head_y - 5.4, head_z - 0.3), tp(0.0, head_y - 2.2, head_z - 0.1), 1.48, 1.28, M2, part_base + 4, relief=RELIEF_BONE_VEIN)
    for vy in (-4.4, -3.3):
        sc.add_ring_torus(tp(0.0, head_y + vy, head_z - 0.2), 1.58, 0.38, M2, part_base + 4, rot_mat=R_h @ rot_x(90.0), n_seg=10, n_sides=5)

    # Cranial Dome & Prominent Carved Brow / Zygomatic Cheekbones (Bleached Ivory M2!)
    sc.sculpt_ellipsoid(
        tp(0.0, head_y + 1.35, head_z + 0.25), (3.55, 3.65, 3.85),
        M2, part_base + 5, local_rot=R_h, relief=RELIEF_BONE_VEIN,
    )
    # Sculpted Fierce Angular Brow Ridge
    sc.add_beveled_box(
        tp(0.0, head_y + 2.15, head_z + 3.25), (5.8, 1.35, 1.95), 0.36,
        M2, part_base + 5, rot_mat=R_h @ rot_x(-8.0), relief=RELIEF_BONE_VEIN,
    )
    # Sharp Flared Skeletal Cheekbones & Hollow Temple Indentations
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(
            tp(sx * 2.55, head_y - 0.05, head_z + 2.55), (1.42, 1.25, 1.65),
            M2, part_base + 5, local_rot=R_h @ rot_y(sx * 18.0), relief=RELIEF_BONE_VEIN,
        )
        # Deep Hollow Obsidian Eye Socket Recess (M7) so Blazing Emerald-Cyan Eyes POP!
        sc.sculpt_ellipsoid(
            tp(sx * 1.45, head_y + 0.92, head_z + 3.45), (1.38, 1.10, 0.95),
            M7, part_base + 6, local_rot=R_h @ rot_z(-sx * 16.0),
        )
        # Blazing Spectral Emerald-Cyan Lich Eyes (HDR Emissive M5 — sharp, piercing & unmistakable!)
        eye_s = 1.18 if col in (8, 9, 10, 11) else (1.0 + 0.08 * math.sin(ang))
        sc.sculpt_ellipsoid(
            tp(sx * 1.46, head_y + 0.95, head_z + 4.18), (0.98 * eye_s, 0.58 * eye_s, 0.60),
            M5, part_base + 7, local_rot=R_h @ rot_z(-sx * 18.0) @ rot_y(sx * 12.0),
        )
        # Subtle blazing emerald soul-fire eyebrow flame lick trailing slightly off the outer socket!
        sc.add_crystal_prism(
            tp(sx * 2.25, head_y + 1.18, head_z + 4.02),
            tv((sx * 0.72, 0.64, -0.26)),
            2.15 * eye_s, 0.36, M5, part_base + 7, n_sides=4, tip_frac=0.78,
        )

    # Dark Obsidian Inverted-Triangle Nasal Cavity (Classic Skull Landmark!)
    sc.add_crystal_prism(
        tp(0.0, head_y - 0.62, head_z + 3.95), tv((0.0, 0.96, 0.24)),
        1.48, 0.68, M7, part_base + 6, n_sides=3, tip_frac=0.82,
    )

    # Upper Maxilla + Articulated Open Skeletal Mandible & Carved Ivory Teeth!
    jaw_drop = 0.85 if col in (8, 9, 10, 11) else (0.28 + 0.16 * math.sin(ang))
    sc.add_beveled_box(
        tp(0.0, head_y - 1.12, head_z + 3.10), (3.9, 1.35, 2.25), 0.32,
        M2, part_base + 8, rot_mat=R_h, relief=RELIEF_BONE_VEIN,
    )
    # Dark obsidian oral cavity between upper & lower jaws (faint emerald incantation glow inside mouth during attacks!)
    sc.sculpt_ellipsoid(
        tp(0.0, head_y - 1.95 - jaw_drop * 0.45, head_z + 2.85), (1.95, 1.05 + jaw_drop * 0.4, 1.45),
        M5 if col in (9, 11) else M7, part_base + 6, local_rot=R_h,
    )
    # Lower Skeletal Mandible & Chin
    sc.add_beveled_box(
        tp(0.0, head_y - 2.68 - jaw_drop, head_z + 2.75), (3.4, 1.28, 2.35), 0.34,
        M2, part_base + 8, rot_mat=R_h @ rot_x(jaw_drop * 12.0), relief=RELIEF_BONE_VEIN, top_scale=0.86,
    )
    # Crisp Sculpted Upper & Lower Skeletal Teeth Row (4 teeth upper, 3 teeth lower!)
    for tx in (-1.15, -0.38, 0.38, 1.15):
        sc.sculpt_capsule(
            tp(tx, head_y - 1.42, head_z + 4.10), tp(tx, head_y - 2.02, head_z + 4.02),
            0.30, 0.22, M2, part_base + 8,
        )
    for tx in (-0.80, 0.0, 0.80):
        sc.sculpt_capsule(
            tp(tx, head_y - 2.42 - jaw_drop, head_z + 3.85), tp(tx, head_y - 1.92 - jaw_drop, head_z + 3.92),
            0.28, 0.20, M2, part_base + 8,
        )

    # 3. TOWERING 7-HORNED SOULSTEEL & BONE-SPIRE LICH CROWN (ICONIC UNMISTAKABLE SOVEREIGN SILHOUETTE!)
    crown_y = head_y + 3.55
    crown_z = head_z + 0.35
    # Heavy Forged Soulsteel Diadem Circlet + Grave-Bronze Rivets + Blazing Brow Phylactery Shard
    sc.add_ring_torus(
        tp(0.0, crown_y, crown_z), 3.78, 0.72,
        M4, part_base + 9, rot_mat=R_h @ rot_x(84.0), n_seg=18, n_sides=6,
    )
    sc.add_ring_torus(
        tp(0.0, crown_y - 0.35, crown_z + 0.1), 3.92, 0.36,
        M3, part_base + 9, rot_mat=R_h @ rot_x(84.0), n_seg=18, n_sides=5,
    )
    brow_s = 1.24 if col in (8, 9, 11) else (1.12 if col == 10 else 1.0 + 0.06 * math.sin(ang))
    sc.add_faceted_gem(
        tp(0.0, crown_y + 0.35, crown_z + 3.95), (1.08 * brow_s, 1.45 * brow_s, 0.86),
        M6, part_base + 10, rot_mat=R_h, n_sides=6,
    )

    # HORN #4 (CENTER SOVEREIGN BONE-SPIRE & EMERALD CROWN-SHARD — TALLEST!)
    sc.add_spline_tube(
        [
            tp(0.0, crown_y + 0.2, crown_z + 3.45),
            tp(0.0, crown_y + 4.4, crown_z + 3.30),
            tp(0.0, crown_y + 7.8, crown_z + 2.65),
        ],
        [1.10, 0.78, 0.22], None, mat_id=M2, part_id=part_base + 11, relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=6,
    )
    sc.add_ring_torus(tp(0.0, crown_y + 2.6, crown_z + 3.35), 1.15, 0.32, M3, part_base + 9, rot_mat=R_h @ rot_x(90.0), n_seg=10, n_sides=5)
    sc.add_faceted_gem(
        tp(0.0, crown_y + 4.9, crown_z + 3.65), (0.96 * brow_s, 1.55 * brow_s, 0.78),
        M5, part_base + 10, rot_mat=R_h, n_sides=6,
    )

    # SYMMETRIC PAIRS FOR THE REMAINING 6 HORNS (#1/#7, #2/#6, #3/#5 = 7 TOTAL HORNS!)
    for sx in (-1.0, 1.0):
        # HORNS #3 & #5: Tall Sweeping Inner Soulsteel Lich Horns (M4) flanking center spire!
        sc.add_spline_tube(
            [
                tp(sx * 1.95, crown_y + 0.1, crown_z + 2.85),
                tp(sx * 3.15, crown_y + 3.8, crown_z + 2.40),
                tp(sx * 2.55, crown_y + 6.9, crown_z + 1.65),
            ],
            [0.92, 0.66, 0.18], None, mat_id=M4, part_id=part_base + 12, relief=RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=6,
        )
        # HORNS #2 & #6: Flaring Mid Carved Ivory Bone-Spires (M2)!
        sc.add_spline_tube(
            [
                tp(sx * 3.35, crown_y + 0.0, crown_z + 1.25),
                tp(sx * 5.25, crown_y + 2.9, crown_z + 0.65),
                tp(sx * 5.75, crown_y + 5.7, crown_z - 0.15),
            ],
            [0.86, 0.60, 0.16], None, mat_id=M2, part_id=part_base + 13, relief=RELIEF_BONE_VEIN, n_rings=9, n_sides=6,
        )
        # HORNS #1 & #7: Sweeping Outer Soulsteel Temple Ram-Horns (M4)!
        sc.add_spline_tube(
            [
                tp(sx * 3.65, crown_y - 0.2, crown_z - 1.05),
                tp(sx * 6.25, crown_y + 1.2, crown_z - 1.55),
                tp(sx * 7.25, crown_y + 3.6, crown_z - 0.85),
            ],
            [0.82, 0.58, 0.16], None, mat_id=M4, part_id=part_base + 14, relief=RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=6,
        )
        # Bronze base sockets anchoring the outer bone & steel crown horns
        sc.add_ring_torus(
            tp(sx * 3.35, crown_y + 0.3, crown_z + 1.20), 0.96, 0.28,
            M3, part_base + 9, rot_mat=R_h @ rot_z(-sx * 32.0) @ rot_x(90.0), n_seg=10, n_sides=5,
        )


def build_s22_malphas(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (0.78 if mode == "idle" else 0.62)
    if is_act:
        bob = {8: -0.45, 9: 0.0, 10: -0.75, 11: -1.05}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 10.5
        yaw_deg = math.sin(ang) * 4.0
    elif is_act:
        if col == 8:
            pitch_deg = -3.0   # Lifts Soul-Scythe & Open Hexagram Grimoire flanking shoulders gathering emerald-violet soul-fire orbs!
            yaw_deg = 0.0
        elif col == 9:
            pitch_deg = -2.5   # Colossal Bone-Rib Wing Flare + Chest Soul-Engine Phylactery Supernova Hexagram Burst!
            yaw_deg = 0.0
        elif col == 10:
            pitch_deg = 9.5    # Forward cleave unleashing sweeping twin-arc emerald-violet death-crescent!
            yaw_deg = 6.5
        else:
            pitch_deg = -4.5   # Coils Mechanical Bone-Rib Wings skyward firing twin vertical emerald soul-furnace pillars!
            yaw_deg = 0.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    # Towering sovereign Arch-Lich stature: bound soul-vortex down to y ~ +0.8, 7-horned crown / furnace pillars up to y ~ +43!
    core_y = 18.8 + bob * 0.55

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(core_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # ==========================================================================
    # 1. SWIRLING SPECTRAL EMERALD-VIOLET SOUL-VORTEX BOUND BY HEAVY IRON GRAVE-CHAINS
    #    & TATTERED OBSIDIAN-SLATE ARCH-LICH MANTLE TAILS!
    # ==========================================================================
    swirl_ph = ang + (col * 0.52 if is_act else 0.0)
    cloak_pull = 5.2 if is_move else (4.2 if col == 10 else (1.4 if col == 11 else 2.5))
    cloak_lift = 3.0 if col == 11 else 0.0

    # Heavy Forged Soulsteel & Grave-Bronze Waist Cincture + Glowing Emerald Skull-Buckle!
    sc.add_beveled_box(tp(0.0, -4.4, 0.1), (8.2, 2.8, 6.2), 0.66, M4, 10, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(tp(0.0, -4.4, 0.1), 4.35, 0.64, M3, 10, rot_mat=R_t @ rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid(tp(0.0, -4.3, 3.65), (1.35, 1.55, 0.95), M2, 11, local_rot=R_t)
    sc.add_faceted_gem(tp(0.0, -4.3, 4.35), (0.90, 1.08, 0.58), M5, 11, rot_mat=R_t, n_sides=6)

    # Tattered Lower Shroud Column hovering inside the Soul-Vortex + Skeletal Lumbar Spine Core
    lower_pts, lower_rx, lower_rz = [], [], []
    for li in range(7):
        u = li / 6.0
        ly = -5.2 - u * 11.8
        lx = math.sin(swirl_ph + u * 2.7) * (1.20 * u)
        lz = -0.5 - u * (3.0 + cloak_pull * 0.30)
        lower_pts.append(tp(lx, ly, lz))
        lower_rx.append(3.9 * (1.0 - u * 0.78))
        lower_rz.append(3.2 * (1.0 - u * 0.78))
    sc.add_spline_tube(lower_pts, lower_rx, lower_rz, mat_id=M1, part_id=12, relief=RELIEF_BROCADE, n_rings=14, n_sides=10)
    # Front tattered underworld-violet necro-stole strip hanging down between the iron chains
    stole_top = [tp(-1.9, -4.8, 3.1), tp(0.0, -4.8, 3.6), tp(1.9, -4.8, 3.1)]
    stole_bot = [tp(-2.4, -14.2, 1.8 - cloak_pull * 0.2), tp(0.0, -15.4, 2.2 - cloak_pull * 0.2), tp(2.4, -14.2, 1.8 - cloak_pull * 0.2)]
    sc.add_billowing_cloth(
        stole_top, stole_bot, mat_id=M8, part_id=12, relief=RELIEF_BROCADE,
        belly=1.1, belly_dir=tv((0.0, -0.1, 1.0)), pleat_amp=0.35, pleat_freq=2,
        tatter_amp=0.22, seed=55, n_u=8, n_v=8, trim_mat=M3,
    )

    # Sweeping Tattered Obsidian-Slate Outer Cloak Tails & Deep Violet Lining (HUGE Side & Back profile!)
    for sx in (-1.0, 1.0):
        tc_top = [
            tp(sx * 0.7, -3.6, -3.2),
            tp(sx * 3.9, -3.6, -2.5),
            tp(sx * 6.5, -3.8, -0.3),
        ]
        tc_bot = [
            tp(sx * 1.4, -16.8 + cloak_lift, -10.0 - cloak_pull),
            tp(sx * 6.2, -17.2 + cloak_lift, -8.6 - cloak_pull * 0.85),
            tp(sx * 8.6, -15.0 + cloak_lift, -4.2 - cloak_pull * 0.55),
        ]
        sc.add_billowing_cloth(
            tc_top, tc_bot, mat_id=M1, part_id=13 + (0 if sx < 0 else 1),
            relief=RELIEF_BROCADE, belly=2.7, belly_dir=tv((sx * 0.22, -0.10, -0.96)),
            pleat_amp=0.72, pleat_freq=3, tatter_amp=0.24, seed=61 if sx < 0 else 67,
            n_u=12, n_v=10, trim_mat=M4,
        )
        tc_top_in = [
            tp(sx * 0.9, -3.8, -2.3),
            tp(sx * 3.6, -3.8, -1.7),
            tp(sx * 5.9, -4.0, 0.3),
        ]
        tc_bot_in = [
            tp(sx * 1.5, -16.0 + cloak_lift, -8.6 - cloak_pull * 0.9),
            tp(sx * 5.6, -16.2 + cloak_lift, -7.2 - cloak_pull * 0.78),
            tp(sx * 7.8, -14.2 + cloak_lift, -3.2 - cloak_pull * 0.50),
        ]
        sc.add_billowing_cloth(
            tc_top_in, tc_bot_in, mat_id=M8, part_id=15 + (0 if sx < 0 else 1),
            relief=RELIEF_BROCADE, belly=2.0, belly_dir=tv((sx * 0.20, -0.10, -0.96)),
            pleat_amp=0.45, pleat_freq=3, tatter_amp=0.18, seed=61 if sx < 0 else 67,
            n_u=10, n_v=8,
        )

    # HEAVY INTERLOCKING IRON GRAVE-CHAINS BINDING THE SOUL-VORTEX!
    _add_grave_chain_ring(sc, tp(0.0, -11.4, -0.8), 7.6, R_t @ rot_x(14.0) @ rot_z(9.0), n_links=16, part_id=17, link_scale=1.02)
    _add_grave_chain_ring(sc, tp(0.0, -15.2, -1.2), 6.2, R_t @ rot_x(-16.0) @ rot_z(-10.0), n_links=14, part_id=17, link_scale=0.92)
    # Twin Vertical Dangling Heavy Iron Shackle-Chains flanking hips down to the vortex rings!
    for sx in (-1.0, 1.0):
        for ci in range(5):
            cy_c = -6.0 - ci * 1.55
            cx_c = sx * (5.2 + ci * 0.42)
            cz_c = 1.4 - ci * 0.35
            sc.add_ring_torus(
                tp(cx_c, cy_c, cz_c), 0.80, 0.30,
                M4 if ci % 2 == 0 else M3, 18,
                rot_mat=R_t @ rot_y(90.0 if ci % 2 == 0 else 0.0), n_seg=10, n_sides=5,
            )

    # TWIN SWIRLING SPECTRAL EMERALD (M5) & UNDERWORLD-VIOLET (M6) SOUL-VORTEX HELICES + ORBITING SOUL WISPS!
    for hi, h_mat in enumerate((M5, M6)):
        h_pts = []
        for si in range(12):
            u = si / 11.0
            a = swirl_ph + hi * math.pi + u * math.tau * 1.45
            rr = 7.4 * (1.0 - u * 0.44) + 0.55
            ry = -9.6 - u * 8.0
            h_pts.append(tp(math.cos(a) * rr, ry, math.sin(a) * rr - 0.9))
        sc.add_spline_tube(h_pts, [0.46, 0.62, 0.58, 0.44, 0.24], None, mat_id=h_mat, part_id=19 + hi, n_rings=16, n_sides=5)
    # 4 Haunting Orbiting Spectral Soul-Wisp Orbs swirling inside the grave-chained vortex!
    for wi in range(4):
        wa = swirl_ph + wi * (math.tau / 4.0) + 0.40
        wr = 7.2
        wy = -13.4 + math.sin(wa * 2.0) * 1.1
        _add_soul_wisp_orb(
            sc, tp(math.cos(wa) * wr, wy, math.sin(wa) * wr - 0.8),
            R_t @ rot_y(-math.degrees(wa) * 0.25), scale=0.78,
            core_mat=M5 if wi % 2 == 0 else M6, part_id=21 + wi,
        )

    # ==========================================================================
    # 2. OPEN SKELETAL BRONZE-BOUND RIBCAGE HOUSING SPINNING GLOWING EMERALD
    #    SOUL-ENGINE PHYLACTERY REACTOR + BACK EXHAUST MANIFOLD!
    # ==========================================================================
    # Hollow Deep-Obsidian Inner Ribcage Cavity (M7) + Rear Bleached Ivory Vertebral Spine Column (M2)
    def _vault_prof(vt: float, th: float) -> tuple[float, float]:
        rx = 3.7 + 2.3 * math.sin(vt * math.pi * 0.82)
        rz = 2.6 + 1.5 * math.sin(vt * math.pi * 0.80)
        return (rx, rz)

    sc.add_lofted_shell(
        [tp(0.0, -4.6, -0.8), tp(0.0, 1.8, -0.5), tp(0.0, 8.2, -0.2)],
        _vault_prof, M7, 25, n_rings=10, n_sides=14, rot_mat=R_t,
    )
    # Tattered Obsidian-Slate Mantle Sides framing the Open Bronze-Bound Ribcage!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 4.85, 2.0, -0.4), (3.8, 11.4, 7.8), 0.86,
            M1, 26, rot_mat=R_t @ rot_z(sx * 8.0), relief=RELIEF_BROCADE, top_scale=1.18,
        )

    # OPEN ANATOMICAL CARVED IVORY RIBCAGE ARCHES (4 bold pairs curving out around the glowing phylactery!)
    for ri, (ry, rx_w, rz_f, r_rad) in enumerate([
        (6.0, 5.2, 4.3, 0.78),
        (3.8, 5.5, 4.8, 0.82),
        (1.6, 5.1, 4.6, 0.78),
        (-0.6, 4.4, 3.9, 0.72),
    ]):
        for sx in (-1.0, 1.0):
            rib_pts = [
                tp(sx * 0.9, ry, -3.4),
                tp(sx * rx_w, ry - 0.3, -0.4),
                tp(sx * (rx_w * 0.88), ry - 0.8, rz_f * 0.78),
                tp(sx * 2.7, ry - 0.9, rz_f),  # Purposefully parted open around the central Phylactery Reactor!
            ]
            sc.add_spline_tube(
                rib_pts, [r_rad * 0.86, r_rad, r_rad * 0.94, r_rad * 0.76], None,
                mat_id=M2, part_id=27 + (ri % 2), relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=6,
            )
            # Weathered Bronze Rib-Engine Clamping Rivets gripping each open rib tip!
            sc.sculpt_ellipsoid(tp(sx * 2.8, ry - 0.9, rz_f), (0.62, 0.68, 0.62), M3, 29, local_rot=R_t)
    # Bleached Ivory Clavicle Collarbone Arches + Bronze Sternum Harness
    for sx in (-1.0, 1.0):
        sc.add_spline_tube(
            [tp(0.0, 7.6, 3.0), tp(sx * 3.8, 8.2, 2.2), tp(sx * 7.0, 7.2, 0.4)],
            [0.86, 0.92, 0.82], None, mat_id=M2, part_id=27, relief=RELIEF_BONE_VEIN, n_rings=8, n_sides=6,
        )

    # Heavy Spiked Forged Soulsteel & Grave-Bronze Arch-Lich Shoulder Pauldrons!
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(
            tp(sx * 7.6, 6.4, 0.1), (5.2, 3.2, 7.2), 0.78,
            M4, 30, rot_mat=R_t @ rot_z(sx * 18.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.82,
        )
        sc.add_ring_torus(tp(sx * 7.6, 6.0, 0.1), 3.1, 0.50, M3, 30, rot_mat=R_t @ rot_z(sx * 18.0) @ rot_x(90.0), n_seg=14, n_sides=5)
        # Twin curved ivory bone-fang shoulder spikes per pauldron!
        sc.add_crystal_prism(tp(sx * 7.8, 7.8, 0.8), tv((sx * 0.56, 0.80, 0.20)), 4.0, 0.86, M2, 31, n_sides=4, tip_frac=0.78)
        sc.add_crystal_prism(tp(sx * 8.6, 6.6, -1.2), tv((sx * 0.78, 0.54, -0.32)), 3.4, 0.74, M4, 31, n_sides=4, tip_frac=0.78)

    # SPINNING GLOWING EMERALD SOUL-ENGINE PHYLACTERY REACTOR (Proud center chest landmark, z = +4.6..+6.8!)
    pz = 4.95
    # Heavy Bronze & Soulsteel Phylactery Boiler Cage Frame gripping the core inside the open ribcage!
    sc.add_ring_torus(tp(0.0, 2.2, pz - 0.1), 3.15, 0.56, M3, 32, rot_mat=R_t, n_seg=16, n_sides=6)
    for ci_a in (0, 90, 180, 270):
        ra = math.radians(ci_a + 45.0)
        sc.sculpt_capsule(
            tp(math.cos(ra) * 2.1, 2.2 + math.sin(ra) * 2.1, pz + 0.1),
            tp(math.cos(ra) * 3.7, 2.2 + math.sin(ra) * 3.7, pz - 0.2),
            0.46, 0.54, M3, 32,
        )
    # Spinning Faceted Spectral Emerald Phylactery Reactor Core + Counter-Spinning Underworld-Violet Gyro-Rings!
    phy_spin = math.degrees(ang) + col * 42.0
    phy_s = 1.42 if col == 9 else (1.18 if col in (8, 10, 11) else 1.0 + 0.08 * math.sin(ang))
    sc.add_faceted_gem(
        tp(0.0, 2.2, pz + 0.65),
        (1.88 * phy_s, 2.42 * phy_s, 1.52),
        M5, 33, rot_mat=R_t @ rot_y(phy_spin), n_sides=8,
    )
    sc.add_ring_torus(
        tp(0.0, 2.2, pz + 0.55), 2.48 * min(1.18, phy_s), 0.36,
        M6, 33, rot_mat=R_t @ rot_x(54.0) @ rot_y(phy_spin * 0.9), n_seg=16, n_sides=5,
    )
    sc.add_ring_torus(
        tp(0.0, 2.2, pz + 0.55), 2.18 * min(1.15, phy_s), 0.30,
        M3, 32, rot_mat=R_t @ rot_x(-48.0) @ rot_z(phy_spin * 1.1), n_seg=16, n_sides=5,
    )

    # EPIC BACK NECRO-ENGINE EXHAUST MANIFOLD & REAR PHYLACTERY SPINE (-Z, commanding Y4 Back & TOP+28 views!)
    sc.add_beveled_box(tp(0.0, 2.4, -4.6), (7.6, 9.8, 3.2), 0.72, M4, 34, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(tp(0.0, 2.6, -6.2), 3.1, 0.58, M3, 35, rot_mat=R_t, n_seg=16, n_sides=6)
    sc.add_faceted_gem(tp(0.0, 2.6, -6.5), (1.65, 2.00, 1.12), M5, 35, rot_mat=R_t @ rot_y(phy_spin), n_sides=6)
    # Articulated ivory back spine ridges & Twin Grave-Bronze Necro-Engine Exhaust Chimneys!
    for by_s in (-2.0, -0.2, 5.4, 7.0):
        sc.add_crystal_prism(tp(0.0, by_s, -6.1), tv((0.0, 0.25, -0.96)), 2.5, 0.65, M2, 34, n_sides=4, tip_frac=0.76)
    for sx in (-1.0, 1.0):
        sc.add_spline_tube(
            [tp(sx * 2.2, 2.8, -6.0), tp(sx * 3.6, 6.4, -7.0), tp(sx * 3.4, 10.2, -7.2)],
            [0.92, 0.84, 0.70], None, mat_id=M3, part_id=35, relief=RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=7,
        )
        sc.add_ring_torus(tp(sx * 3.4, 10.1, -7.2), 0.88, 0.28, M4, 35, rot_mat=R_t @ rot_x(90.0), n_seg=10, n_sides=5)
        sc.add_crystal_prism(
            tp(sx * 3.4, 10.3, -7.2), tv((sx * 0.08, 0.96, -0.24)),
            4.0 if col == 11 else (2.6 if col == 9 else 1.7), 0.56, M5, 35, n_sides=4, tip_frac=0.75,
        )

    # ==========================================================================
    # 3. CARVED BLEACHED IVORY SKULL VISAGE, TATTERED OBSIDIAN-SLATE HOOD
    #    & TOWERING 7-HORNED SOULSTEEL & BONE-SPIRE LICH CROWN
    # ==========================================================================
    _add_malphas_skull_hood_7horn_crown(sc, tp, tv, R_t, col, ang, part_base=36)

    # ==========================================================================
    # 4. TWIN SWEEPING MECHANICAL BONE-RIB & SPECTRAL-LANTERN ARCH-WINGS!
    # ==========================================================================
    wing_flap = math.sin(ang) * (6.5 if mode == "idle" else 10.5)
    wing_apexes: dict[float, tuple[float, float, float]] = {}

    for sx in (-1.0, 1.0):
        w_pid = 52 if sx < 0 else 66
        w_root = tp(sx * 4.4, 5.8, -3.0)
        sky_fur = False
        if col == 8:
            # ATK:8 — Sweeps Mechanical Bone-Rib Wings wide open framing the raised Soul-Scythe & Hexagram Grimoire!
            w_rot = R_t @ rot_y(-sx * 22.0) @ rot_z(-sx * 4.0) @ rot_x(-4.0)
            w_spread, w_lift, w_zs, w_boost = 0.98, 0.14, 1.02, 0.78
        elif col == 9:
            # ATK:9 — COLOSSAL SOVEREIGN BONE-RIB WING FLARE!
            w_rot = R_t @ rot_y(-sx * 12.0) @ rot_z(-sx * 16.0) @ rot_x(-2.0)
            w_spread, w_lift, w_zs, w_boost = 1.05, 0.24, 0.92, 1.0
        elif col == 10:
            # ATK:10 — Wings swept sharply back during forward twin-arc death-crescent scythe cleave!
            w_rot = R_t @ rot_y(-sx * 36.0) @ rot_z(sx * 6.0) @ rot_x(-10.0)
            w_spread, w_lift, w_zs, w_boost = 0.92, 0.04, 1.16, 0.85
        elif col == 11:
            # ATK:11 — Coils Mechanical Bone-Rib Wings steeply SKYWARD firing twin vertical emerald soul-furnace pillars!
            w_rot = R_t @ rot_y(-sx * 18.0) @ rot_z(-sx * 38.0) @ rot_x(6.0)
            w_spread, w_lift, w_zs, w_boost = 0.80, 0.40, 0.84, 1.0
            sky_fur = True
        elif is_move:
            w_rot = R_t @ rot_y(-sx * (34.0 + wing_flap * 0.45)) @ rot_z(sx * (wing_flap * 0.40)) @ rot_x(-8.0)
            w_spread, w_lift, w_zs, w_boost = 0.92, 0.06, 1.18, 0.35
        else:
            w_rot = R_t @ rot_y(-sx * (24.0 + wing_flap * 0.50)) @ rot_z(sx * (wing_flap * 0.35)) @ rot_x(-4.0)
            w_spread, w_lift, w_zs, w_boost = 0.96, 0.10, 1.12, 0.22

        wapex, _ = _add_bone_rib_lantern_wing(
            sc, w_root, w_rot, side=sx, part_base=w_pid,
            spread=w_spread, lift_y=w_lift, z_sweep=w_zs,
            flame_boost=w_boost, sky_furnace=sky_fur,
        )
        wing_apexes[sx] = wapex

    # ==========================================================================
    # 5. EXPRESSIVE ARMS + TWIN-CRESCENT SPECTRAL SOUL-SCYTHE (RIGHT, sx=-1)
    #    + FLOATING RUNIC HEXAGRAM GRIMOIRE & SOUL-ORB (LEFT, sx=+1)!
    # ==========================================================================
    sw_x = math.sin(ang) * 1.2
    sw_y = math.cos(ang) * 1.0

    # --- RIGHT ARM (Character's Right = sx=-1.0, viewer's left): Monumental Twin-Crescent Spectral Soul-Scythe ---
    r_sh = tp(-7.6, 5.2, 0.4)
    if col == 8:
        # ATK:8 — Raises Twin-Crescent Soul-Scythe HIGH flanking right shoulder (skull & 7-horn crown 100% clear!)
        r_el = tp(-11.0, 5.0, 2.2)
        r_ha = tp(-12.0, 8.8, 4.4)
        scy_rot = R_t @ rot_z(16.0) @ rot_x(8.0)
        scy_len = 10.0
        scy_glow = 0.88
    elif col == 9:
        # ATK:9 — Sweeps scythe arm wide outward-downward completing imperial X-flare cleanly within 1.88x frame!
        r_el = tp(-10.8, 1.0, 1.8)
        r_ha = tp(-13.2, -4.4, 3.8)
        scy_rot = R_t @ rot_z(136.0) @ rot_x(18.0)
        scy_len = 10.4
        scy_glow = 1.0
    elif col == 10:
        # ATK:10 — Cleaves Twin-Crescent Soul-Scythe DIAGONALLY FORWARD unleashing sweeping twin-arc death-crescent!
        r_el = tp(-9.2, 1.6, 4.8)
        r_ha = tp(-3.2, -1.8, 9.2)
        scy_rot = R_t @ rot_z(-64.0) @ rot_x(40.0)
        scy_len = 11.4
        scy_glow = 1.0
    elif col == 11:
        # ATK:11 — Elevates scythe hand cleanly flanking shoulder fueling the twin skyward emerald soul-furnace pillars!
        r_el = tp(-10.6, 4.4, 2.0)
        r_ha = tp(-11.8, 8.4, 3.4)
        scy_rot = R_t @ rot_z(12.0) @ rot_x(4.0)
        scy_len = 9.8
        scy_glow = 1.0
    elif is_move:
        r_el = tp(-9.6, 1.6 + sw_y * 0.4, 0.8)
        r_ha = tp(-10.6, -0.6 + sw_y * 0.5, 5.6)
        scy_rot = R_t @ rot_z(20.0) @ rot_x(38.0)
        scy_len = 10.6
        scy_glow = 0.35
    else:
        r_el = tp(-9.6, 2.2 + sw_y * 0.4, 1.8)
        r_ha = tp(-11.2 + sw_x * 0.6, 3.6 + sw_y * 0.7, 6.0)
        scy_rot = R_t @ rot_z(22.0 + sw_x * 6.0) @ rot_x(16.0)
        scy_len = 10.8
        scy_glow = 0.25

    sc.sculpt_capsule(r_sh, r_el, 1.64, 1.40, M1, 80, relief=RELIEF_BROCADE)
    sc.sculpt_capsule(r_el, r_ha, 1.46, 1.24, M1, 81, relief=RELIEF_BROCADE)
    sc.add_ring_torus(r_ha, 1.38, 0.38, M3, 81, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=5)
    # Articulated Skeletal Bleached Ivory Lich Hand gripping the Soul-Scythe!
    sc.sculpt_ellipsoid(r_ha, (1.30, 1.26, 1.30), M2, 82, local_rot=R_t, relief=RELIEF_BONE_VEIN)
    scy_blade_pt = _add_twin_crescent_soul_scythe(sc, r_ha, scy_rot, shaft_len=scy_len, part_base=83, glow_boost=scy_glow)

    # --- LEFT ARM (Character's Left = sx=+1.0, viewer's right): Floating Runic Hexagram Grimoire & Soul-Orb ---
    l_sh = tp(7.8, 5.2, 0.4)
    if col == 8:
        # ATK:8 — Elevates Open Hexagram Grimoire & Soul-Orb HIGH flanking left shoulder!
        l_el = tp(11.6, 5.4, 2.2)
        l_ha = tp(13.0, 10.0, 4.4)
        grim_c = tp(13.8, 13.8, 5.2)
        grim_rot = R_t @ rot_y(-16.0) @ rot_z(-8.0)
        grim_glow = 0.92
    elif col == 9:
        # ATK:9 — Sweeps Grimoire arm wide outward-downward completing imperial X-flare!
        l_el = tp(11.6, 1.0, 1.6)
        l_ha = tp(14.6, -4.6, 3.6)
        grim_c = tp(15.6, -0.6, 4.8)
        grim_rot = R_t @ rot_y(-16.0) @ rot_z(-14.0)
        grim_glow = 1.0
    elif col == 10:
        # ATK:10 — Holds Floating Grimoire braced outward empowering the forward death-crescent cleave!
        l_el = tp(10.8, 2.2, 2.2)
        l_ha = tp(12.8, 4.6, 5.2)
        grim_c = tp(14.0, 8.2, 6.4)
        grim_rot = R_t @ rot_y(-20.0) @ rot_z(-10.0)
        grim_glow = 0.85
    elif col == 11:
        # ATK:11 — Elevates Grimoire hand flanking left shoulder unleashing twin skyward soul-furnace pillars!
        l_el = tp(11.0, 4.8, 2.0)
        l_ha = tp(12.4, 9.8, 3.4)
        grim_c = tp(13.2, 13.4, 4.4)
        grim_rot = R_t @ rot_y(-14.0)
        grim_glow = 1.0
    elif is_move:
        l_el = tp(10.0, 1.4 - sw_y * 0.4, 0.8)
        l_ha = tp(11.0, -0.8 - sw_y * 0.5, 5.2)
        grim_c = tp(12.2, 2.8 - sw_y * 0.6, 6.4)
        grim_rot = R_t @ rot_y(-20.0) @ rot_x(8.0)
        grim_glow = 0.35
    else:
        l_el = tp(10.0, 2.0 - sw_y * 0.4, 1.8)
        l_ha = tp(11.0 - sw_x * 0.5, 2.4 - sw_y * 0.5, 5.2)
        grim_c = tp(12.0 - sw_x * 0.5, 6.2 + sw_y * 0.6, 6.2)
        grim_rot = R_t @ rot_y(-22.0) @ rot_z(-6.0)
        grim_glow = 0.25

    sc.sculpt_capsule(l_sh, l_el, 1.64, 1.40, M1, 91, relief=RELIEF_BROCADE)
    sc.sculpt_capsule(l_el, l_ha, 1.46, 1.24, M1, 92, relief=RELIEF_BROCADE)
    sc.add_ring_torus(l_ha, 1.38, 0.38, M3, 92, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=5)
    sc.sculpt_ellipsoid(l_ha, (1.30, 1.26, 1.30), M2, 93, local_rot=R_t, relief=RELIEF_BONE_VEIN)
    grim_orb = _add_hexagram_grimoire_and_orb(
        sc, grim_c, grim_rot, part_base=94,
        spin_deg=math.degrees(ang) + col * 38.0, glow_boost=grim_glow,
    )

    # ==========================================================================
    # 6. SIGNATURE ATK:8..11 DRAMATIC NECRO-ENGINE UNLEASH EFFECTS!
    #    (Carved Ivory Skull Visage & 7-Horned Lich Crown 100% UNOBSTRUCTED!)
    # ==========================================================================
    if col == 8:
        # ATK:8 — Gathers twin Emerald-Violet Soul-Fire Orbs flanking raised Soul-Scythe & Open Hexagram Grimoire!
        wisp_specs = [
            (tp(-15.0, 15.2, 5.8), 1.12, M5),
            (tp(-10.4, 16.8, 5.4), 0.94, M6),
            (tp(15.0,  15.6, 5.8), 1.12, M6),
            (tp(10.4,  17.0, 5.2), 0.94, M5),
        ]
        for wi, (wp_c, w_sc, w_mat) in enumerate(wisp_specs):
            _add_soul_wisp_orb(sc, wp_c, R_t, scale=w_sc, core_mat=w_mat, part_id=100 + wi, with_ring=True)
        # Siphoning spectral soul-fire filaments streaming from Scythe & Grimoire down into chest Phylactery!
        for src_p, arc_m, sx_a in ((scy_blade_pt, M5, -1.0), (grim_orb, M6, 1.0)):
            mid_p = tp(sx_a * 8.0, 8.0, 6.8)
            dst_p = tp(sx_a * 2.1, 2.6, 6.6)
            sc.add_spline_tube([src_p, mid_p, dst_p], [0.46, 0.56, 0.38], None, mat_id=arc_m, part_id=104, n_rings=10, n_sides=5)
    elif col == 9:
        # ATK:9 — CHEST SOUL-ENGINE PHYLACTERY SUPERNOVA HEXAGRAM BURST!
        # Centered strictly at chest ribcage y=2.0 (keeps skull jaw & 7-horned crown 100% unobstructed!)
        hx_c = tp(0.0, 2.0, 7.6)
        sc.add_ring_torus(hx_c, 6.6, 0.70, M5, 106, rot_mat=R_t, n_seg=22, n_sides=6)
        sc.add_ring_torus(tp(0.0, 2.0, 8.2), 8.6, 0.52, M6, 107, rot_mat=R_t, n_seg=20, n_sides=6)
        # Giant Crisp 3D Glowing Supernova Hexagram (Inverted Emerald & Violet Equilateral Triangles!)
        for tri_i, (t_off, t_mat, t_r) in enumerate([(math.pi / 6.0, M5, 7.4), (-math.pi / 6.0, M6, 7.4)]):
            t_pts = []
            for vi in range(3):
                va = t_off + vi * (math.tau / 3.0)
                # Slightly compress upper vertex height so top triangle tip stays cleanly below jaw!
                vy_off = math.sin(va) * t_r
                if vy_off > 4.6:
                    vy_off = 5.4
                t_pts.append(tp(math.cos(va) * t_r, 2.0 + vy_off, 7.9 + tri_i * 0.25))
            for vi in range(3):
                sc.sculpt_capsule(t_pts[vi], t_pts[(vi + 1) % 3], 0.56, 0.56, t_mat, 108 + tri_i)
        # 6 Radial Necro-Supernova Prisms firing off the hexagram vertices (top rays compact to never touch skull!)
        for ri in range(6):
            ra = ri * (math.tau / 6.0)
            ca, sa = math.cos(ra), math.sin(ra)
            ray_len = 2.6 if sa > 0.6 else 4.2
            sc.add_crystal_prism(
                tp(ca * 6.4, 2.0 + sa * 5.6, 8.0),
                tv((ca * 0.90, sa * 0.84, 0.40)),
                ray_len, 0.66, M5 if ri % 2 == 0 else M6, 110, n_sides=4,
            )
    elif col == 10:
        # ATK:10 — SWEEPING TWIN-ARC EMERALD & UNDERWORLD-VIOLET DEATH-CRESCENT cleanly below skull visage!
        for ci, (roll_z, y_off, z_off, mat_main, mat_trail) in enumerate([
            (26.0, -2.4, 8.4, M5, M6),
            (-22.0, -3.4, 7.2, M6, M5),
        ]):
            R_c = R_t @ rot_z(roll_z)

            def cp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_c @ np.array([x, y, z], dtype=np.float32)
                return tp(float(v[0]), y_off + float(v[1]), z_off + float(v[2]))

            cres_pts = [
                cp(-14.2, 4.0, -2.0),
                cp(-7.6, 0.5, 4.0),
                cp(0.0, -1.1, 6.5),
                cp(7.6, 0.5, 4.0),
                cp(14.2, 4.0, -2.0),
            ]
            sc.add_spline_tube(
                cres_pts, [0.36, 1.42, 1.96, 1.42, 0.36], [0.32, 0.88, 1.20, 0.88, 0.32],
                mat_id=mat_main, part_id=112 + ci, n_rings=16, n_sides=6,
            )
            trail_pts = [
                cp(-11.4, 2.2, -2.8),
                cp(-5.6, -0.9, 2.0),
                cp(0.0, -2.3, 4.0),
                cp(5.6, -0.9, 2.0),
                cp(11.4, 2.2, -2.8),
            ]
            sc.add_spline_tube(
                trail_pts, [0.26, 0.88, 1.18, 0.88, 0.26], None,
                mat_id=mat_trail, part_id=114 + ci, n_rings=14, n_sides=5,
            )
    elif col == 11:
        # ATK:11 — TWIN TOWERING VERTICAL EMERALD SOUL-FURNACE PILLARS blasting skyward from coiled Mechanical Bone-Rib Wings!
        for sx in (-1.0, 1.0):
            beam_base = tp(sx * 9.2, 10.6, 1.0)
            beam_dir = tv((sx * 0.04, 0.99, 0.04))
            # Towering Blazing Spectral Emerald Furnace Pillar + Inner Violet Necro-Core Spire!
            sc.add_crystal_prism(beam_base, beam_dir, 14.8, 2.15, M5, 116 + (0 if sx < 0 else 1), n_sides=6, tip_frac=0.34)
            sc.add_crystal_prism(
                (beam_base[0], beam_base[1] + 0.8, beam_base[2] + 0.6),
                beam_dir, 13.0, 1.02, M6, 118, n_sides=6, tip_frac=0.42,
            )
            # Three Concentric Violet-and-Emerald Soul-Furnace Shock Rings climbing each vertical pillar!
            for rb_d, rb_r, rb_m in ((2.6, 3.15, M6), (6.6, 2.55, M5), (10.6, 1.90, M6)):
                sc.add_ring_torus(
                    (beam_base[0] + beam_dir[0] * rb_d, beam_base[1] + beam_dir[1] * rb_d, beam_base[2] + beam_dir[2] * rb_d),
                    rb_r, 0.50, rb_m, 119, rot_mat=R_t @ rot_x(90.0), n_seg=14, n_sides=5,
                )


# ==============================================================================
# BESPOKE PROJECTILE: vfx_boss_s22_spectral_soul_scythe (6x8 of 48x48, 0 clips!)
# Broadside spinning bone-and-obsidian Twin-Blade Spectral Soul-Scythe trailing
# glowing emerald-violet soul-fire rings, unmistakable silhouette at 48x48!
# ==============================================================================
def build_proj_s22_spectral_soul_scythe(sc: ItemSculptBuilder, col: int) -> None:
    """Broadside spinning bone-and-obsidian Twin-Blade Spectral Soul-Scythe trailing glowing emerald-violet soul-fire rings."""
    spin = col * 60.0
    pulse = math.sin((col / 6.0) * math.tau)
    # Broadside spinning Twin-Scythe angled cleanly so both curved blades read unmistakably at 48x48!
    R_pose = rot_y(14.0) @ rot_x(-14.0) @ rot_z(spin + 28.0)

    def pp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = R_pose @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    # 1. Central Forged Bone-and-Obsidian Scythe Cross-Shaft + Bronze Skull-Phylactery Hub!
    sc.sculpt_capsule(pp(-10.4, 0.0, 0.0), pp(10.4, 0.0, 0.0), 1.38, 1.38, M4, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus(pp(0.0, 0.0, 0.0), 3.4, 1.05, M3, 2, rot_mat=R_pose, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid(pp(0.0, 0.0, 0.0), (2.4, 2.6, 2.2), M2, 2, local_rot=R_pose, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem(
        pp(0.0, 0.0, 0.0),
        (1.85 + pulse * 0.20, 1.85 + pulse * 0.20, 2.85),
        M5, 3, rot_mat=R_pose, n_sides=6,
    )

    # 2. TWIN OPPOSING HOOKED BONE-AND-OBSIDIAN SCYTHE CRESCENTS (Unmistakable S-Scythe Silhouette at 48x48!)
    for bi, sgn in enumerate((1.0, -1.0)):
        # Heavy bronze blade socket collar at each end of the central shaft
        sc.add_ring_torus(pp(sgn * 9.2, 0.0, 0.0), 2.1, 0.72, M3, 4 + bi, rot_mat=R_pose @ rot_y(90.0), n_seg=10, n_sides=5)
        # Curved Obsidian-Steel Scythe Spine hooking dramatically backward into a razor reaper crescent!
        spine_pts = [
            pp(sgn * 10.2, sgn * 0.6, 0.0),
            pp(sgn * 12.8, sgn * 8.2, 0.25 * sgn),
            pp(sgn * 4.4,  sgn * 13.8, 0.20 * sgn),
            pp(sgn * -6.4, sgn * 11.4, -0.20 * sgn),
        ]
        sc.add_spline_tube(
            spine_pts, [1.55, 1.88, 1.54, 0.56], [1.05, 1.15, 0.92, 0.34],
            mat_id=M7, part_id=6 + bi, n_rings=14, n_sides=6,
        )
        # Carved Bleached Ivory Bone Dorsal Ridge along outer scythe back!
        bone_pts = [
            pp(sgn * 11.2, sgn * 1.4, 0.0),
            pp(sgn * 13.8, sgn * 9.2, 0.25 * sgn),
            pp(sgn * 4.8,  sgn * 14.8, 0.20 * sgn),
        ]
        sc.add_spline_tube(
            bone_pts, [1.05, 1.24, 0.72], None,
            mat_id=M2, part_id=8 + bi, relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=5,
        )
        # Razor Blazing Spectral Emerald (M5) & Underworld-Violet (M6) Cutting Energy Edge inside each scythe hook!
        edge_pts = [
            pp(sgn * 8.4,  sgn * 1.6, 0.0),
            pp(sgn * 10.4, sgn * 7.2, 0.20 * sgn),
            pp(sgn * 3.6,  sgn * 11.6, 0.15 * sgn),
            pp(sgn * -8.4, sgn * 9.8, -0.20 * sgn),
        ]
        sc.add_spline_tube(
            edge_pts, [0.95, 1.65, 1.45, 0.36], [0.50, 0.68, 0.58, 0.24],
            mat_id=M5 if bi == 0 else M6, part_id=10 + bi, n_rings=14, n_sides=5,
        )

    # 3. SLEEK TRAILING GLOWING EMERALD-VIOLET SOUL-FIRE RINGS (Accents spin WITHOUT hiding the Twin-Scythe silhouette!)
    sc.add_ring_torus(
        pp(0.0, 0.0, 0.0), 8.2 + pulse * 0.4, 0.68,
        M6, 12, rot_mat=R_pose @ rot_x(22.0), n_seg=18, n_sides=5,
    )
    sc.add_ring_torus(
        pp(0.0, 0.0, 0.0), 5.6 - pulse * 0.3, 0.58,
        M5, 13, rot_mat=R_pose @ rot_y(-28.0), n_seg=16, n_sides=5,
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


def run_batch_11() -> None:
    t0 = time.perf_counter()
    print("[Batch 11] Baking S22 Necro-Lich Sovereign Malphas (12x24 of 112x112)...")
    s22_base_scale = 1.82
    s22_spec = {M2, M3, M4, M7}
    s22_alb, s22_nrm, s22_emi = bake_single_boss_trio(
        "boss_s22_necro_lich_malphas",
        build_s22_malphas,
        S22_PALETTES,
        S22_EMISSIVES,
        spec_mats=s22_spec,
        frame_px=112,
        base_scale=s22_base_scale,
    )
    c22, h22, m22, fc22 = _measure_sheet_metrics(s22_alb, 12, 24, 112)
    eff22, pop22 = _verify_zero_scale_pop(
        "boss_s22_necro_lich_malphas",
        build_s22_malphas,
        S22_PALETTES,
        S22_EMISSIVES,
        s22_spec,
        112,
        s22_base_scale,
    )
    print(
        f"  -> S22 baked in {time.perf_counter() - t0:.2f}s "
        f"(clips={c22}, scale_pop_cells={pop22}, eff_scale={eff22:.3f}, "
        f"band0 H-fill={h22:.1f}%, max-span fill={m22:.1f}%, front W/H={fc22})"
    )
    assert c22 == 0, f"S22 clipped {c22} cells!"
    assert pop22 == 0, f"S22 had {pop22} scale-pop cells!"

    print("[Batch 11] Baking bespoke projectile (6x8 of 48x48) & bespoke sigil (128x128)...")
    p_s22 = bake_boss_projectile_trio(
        "vfx_boss_s22_spectral_soul_scythe",
        build_proj_s22_spectral_soul_scythe,
        S22_PALETTES,
        S22_EMISSIVES,
        spec_mats={M2, M3, M4, M7},
    )
    cp22, _, _, _ = _measure_sheet_metrics(Image.open(p_s22).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectile verified: S22 clips={cp22}")
    assert cp22 == 0, f"Projectile border clip! S22={cp22}"

    sig_s22 = bake_boss_sigil_png(
        "sigil_s22.png",
        primary_rgb=(36, 246, 162),
        secondary_rgb=(184, 76, 255),
        n_points=6,
        gear_notches=12,
        sigil_style="necro_rune_sigil",
    )
    csig, _, _, _ = _measure_sheet_metrics(Image.open(sig_s22).convert("RGBA"), 1, 1, 128)
    print(f"  -> Sigil verified: sigil_s22.png clips={csig}")
    assert csig == 0, f"Sigil clipped! csig={csig}"

    board_p = render_boss_batch_turnaround_board(
        11,
        [
            (
                "boss_s22_necro_lich_malphas",
                "S22 Đại Tử Linh Pháp Vương Malphas",
                112,
                s22_alb,
                s22_nrm,
                s22_emi,
                p_s22,
                sig_s22,
            ),
        ],
    )
    print(f"[Batch 11] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_11()
