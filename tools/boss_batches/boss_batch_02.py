"""Batch 02 Expansion Boss Baker (S15 Tesla Archon Voltaris & E8 Neon Cyber Mantis).

Bakes:
  - assets/creatures/boss_s15_tesla_archon_voltaris_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/creatures/boss_e8_neon_cyber_mantis_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_s15_tesla_orb_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/vfx_boss_e8_neon_scythe_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_s15.png & sigil_e8.png (128x128)
  - exports/turnaround_boss_batch_02.png
"""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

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
    M1,
    M2,
    M3,
    M4,
    M5,
    M6,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FLUTED_ARMOR,
    RELIEF_NONE,
    ItemSculptBuilder,
    bake_boss_projectile_trio,
    bake_boss_sigil_png,
    bake_single_boss_trio,
    render_boss_batch_turnaround_board,
    rot_x,
    rot_y,
    rot_z,
)

M7 = 7  # Deep obsidian shadow slot for recessed visor/reactor cavities & high-contrast joints


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    # Cols 8..11: 8=windup, 9=peak charge, 10=dramatic unleash, 11=recoil settle
    act_map = {8: 0.48, 9: 0.92, 10: 1.0, 11: 0.36}
    rec_map = {8: -0.65, 9: -0.95, 10: 1.0, 11: 0.30}
    return "act", ang, act_map[col], rec_map[col]


def _add_jagged_arc(
    sc: ItemSculptBuilder,
    p0: tuple[float, float, float],
    p1: tuple[float, float, float],
    r_core: float,
    mat_id: int,
    part_id: int,
    jags: int = 4,
    amp: float = 2.2,
    phase: float = 0.0,
) -> None:
    """Sculpt a crackling jagged 3D lightning bolt arc between p0 and p1."""
    a = np.asarray(p0, dtype=np.float32)
    b = np.asarray(p1, dtype=np.float32)
    d = b - a
    dlen = float(np.linalg.norm(d))
    if dlen < 0.8:
        return
    dn = d / dlen
    ref = np.array([0.0, 1.0, 0.0], dtype=np.float32) if abs(float(dn[1])) < 0.85 else np.array([1.0, 0.0, 0.0], dtype=np.float32)
    u = np.cross(dn, ref)
    u = u / max(1e-5, float(np.linalg.norm(u)))
    v = np.cross(dn, u)

    pts: list[tuple[float, float, float]] = [p0]
    for i in range(1, jags):
        t = i / float(jags)
        env = math.sin(t * math.pi)
        s1 = math.sin(i * 2.7 + phase) * amp * env
        s2 = math.cos(i * 3.5 - phase) * amp * 0.65 * env
        p = a + d * t + u * s1 + v * s2
        pts.append((float(p[0]), float(p[1]), float(p[2])))
    pts.append(p1)
    for k in range(len(pts) - 1):
        sc.sculpt_capsule(pts[k], pts[k + 1], r_core, r_core * 0.92, mat_id, part_id)


# ==============================================================================
# BOSS S15: TESLA ARCHON VOLTARIS ("Đại Pháp Sư Điện Từ Voltaris")
# Floating storm-tech archon clad in deep cobalt/indigo robes & silver-brass
# Faraday cage pauldrons, crowned by a multi-ring copper Tesla spire halo,
# orbiting twin floating capacitor pylons on left/right flanks, and a blazing
# electric cyan-and-gold arc reactor chest core!
# ==============================================================================
S15_PALETTES = {
    M1: "rogue_indigo",  # Deep cobalt/indigo archon storm-robes, hooded cowl & sleeves
    M2: "silver",        # Gleaming silver Faraday cage ribs, gauntlet armor, faceplate mask & pylon housings
    M3: "copper",        # Copper Tesla coil windings, crown spire rod, forearm induction coils & nodes
    M4: "brass",         # Brass Faraday pauldron frames, reactor bezel, tabard trim & halo mount rings
    M5: "cyan_core",     # HDR Emissive #1: Saturated electric cyan arc reactor, eyes, pylon cores & plasma surge
    M6: "gold_core",     # HDR Emissive #2: Saturated arc gold high-voltage corona rings, crown spark & lightning forks
    M7: "obsidian",      # Deep recessed shadow inside cowl hood & chest reactor cavity for crisp contrast
}
S15_EMISSIVES = {
    M5: ((115, 240, 255), (28, 195, 255)),  # Saturated electric cyan (zero white washout!)
    M6: ((255, 224, 108), (240, 160, 24)),  # Saturated arc gold
}


def build_s15_voltaris(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    # Grounded hover-centered vertical layout (y in ~[4..64], ~60u tall -> ~76% fill at 112px!)
    bob = math.sin(ang) * (1.6 if mode == "idle" else 1.2)
    if is_act:
        if col == 8:
            bob = 1.0
        elif col == 9:
            bob = 1.2
        elif col == 10:
            bob = -2.2  # Aggressive forward lunge dip!
        else:
            bob = 0.6

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 13.0
        yaw_deg = math.sin(ang) * 5.0
    elif is_act:
        if col == 8:
            pitch_deg = -7.0   # Leaning back raising overhead lightning crown
        elif col == 9:
            pitch_deg = -5.0   # Wide-open capacitor overload charge
        elif col == 10:
            pitch_deg = 15.0   # Lunging forward thrusting twin palms out!
        else:
            pitch_deg = -4.0   # Static discharge recoil

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    waist_y = 26.5 + bob
    halo_spin = col * (0.42 if not is_act else 0.92)

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(waist_y + v[1]), float(v[2]))

    # 1. FLOWING DEEP COBALT/INDIGO ARCHON STORM-ROBES & LEVITATION RING (y = 5 .. 27)
    trail_z = -5.5 if is_move else (-2.5 if col == 10 else -0.8 * math.sin(ang))
    robe_spine = [
        (0.0, 6.0 + bob * 0.5, trail_z),
        (0.0, 15.8 + bob * 0.8, trail_z * 0.45),
        tp(0.0, 0.5, 0.0),
    ]

    def _robe_prof(vt: float, th: float) -> tuple[float, float]:
        # Flowing scalloped bell-tapered robes with deep pleated storm folds
        flare = 1.0 - 0.36 * (vt ** 1.15)
        pleat = 1.0 + 0.12 * math.cos(th * 6.0 + vt * 1.5) * (1.0 - vt * 0.5)
        rx = (13.4 * flare + 1.2 * math.sin(vt * math.pi)) * pleat
        rz = (11.2 * flare + 1.0 * math.sin(vt * math.pi)) * pleat
        return (rx, rz)

    sc.add_lofted_shell(
        robe_spine, _robe_prof, M1, 10,
        relief=RELIEF_BROCADE, n_rings=14, n_sides=22, rot_mat=rot_x(pitch_deg * 0.45),
    )
    # Ornate Front & Rear Gilded Brass-Trimmed Stole Tabards
    for sz in (1.0, -1.0):
        sc.add_beveled_box(
            (0.0, 16.0 + bob * 0.75, sz * 8.6 + trail_z * 0.35),
            (6.2, 16.5, 2.2), 0.7, M4, 11,
            rot_mat=rot_x(pitch_deg * 0.45 + sz * 7.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.82,
        )
        sc.add_beveled_box(
            (0.0, 15.6 + bob * 0.75, sz * 9.5 + trail_z * 0.35),
            (3.4, 13.8, 1.1), 0.35, M2, 12,
            rot_mat=rot_x(pitch_deg * 0.45 + sz * 7.0),
        )
        # Electric cyan conduit rune running down front tabard
        if sz > 0:
            sc.sculpt_capsule(
                (0.0, 10.2 + bob * 0.65, 9.8 + trail_z * 0.4),
                (0.0, 21.8 + bob * 0.85, 8.8 + trail_z * 0.2),
                0.78, 0.78, M5, 13,
            )
    # Floating Electric Cyan Levitation Dynamo Ring beneath the robe hem!
    sc.add_ring_torus(
        (0.0, 5.2 + bob * 0.4, trail_z * 0.8), 8.2 + (1.4 if col in (9, 10) else 0.4 * math.sin(ang)),
        0.92, M5, 14, rot_mat=rot_x(90.0), n_seg=20, n_sides=8,
    )
    sc.add_ring_torus(
        (0.0, 7.6 + bob * 0.5, trail_z * 0.7), 11.2, 1.05, M4, 15,
        rot_mat=rot_x(90.0), n_seg=20, n_sides=8,
    )

    # 2. SCULPTED WAIST FARADAY BELT & ARMORED ARCHON UPPER TORSO (y = 26 .. 44)
    sc.add_ring_torus(tp(0.0, 0.2, 0.0), 9.4, 1.75, M4, 18, rot_mat=R_t @ rot_x(90.0), n_seg=20, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box(tp(sx * 9.6, 0.2, 2.2), (3.4, 4.4, 4.2), 0.7, M3, 19, rot_mat=R_t)
        sc.sculpt_ellipsoid(tp(sx * 10.6, 0.2, 2.8), (1.1, 1.6, 1.5), M6, 19, local_rot=R_t)

    def _torso_prof(vt: float, th: float) -> tuple[float, float]:
        rx = 8.4 + 5.6 * (math.sin(vt * math.pi * 0.75) ** 0.8)
        rz = 7.4 + 3.4 * (math.sin(vt * math.pi * 0.75) ** 0.8)
        return (rx, rz)

    sc.add_lofted_shell(
        [tp(0.0, 0.6, 0.0), tp(0.0, 9.2, 0.4), tp(0.0, 17.8, -0.2)],
        _torso_prof, M1, 20, relief=RELIEF_BROCADE, n_rings=12, n_sides=20, rot_mat=R_t,
    )
    # Silver & Brass Armored Chest Mantle Harness + Gorget Collar
    sc.add_ring_torus(tp(0.0, 17.0, 0.2), 8.2, 1.65, M2, 21, rot_mat=R_t @ rot_x(90.0), n_seg=20, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(tp(sx * 7.8, 2.2, 7.6), tp(sx * 12.2, 16.0, 5.2), 1.85, 2.2, M2, 22)
        sc.sculpt_capsule(tp(sx * 7.8, 2.2, -7.2), tp(sx * 12.2, 16.0, -5.2), 1.75, 2.0, M4, 22)

    # 3. BLAZING ELECTRIC CYAN-AND-GOLD ARC REACTOR CHEST CORE (+Z front!)
    core_c = tp(0.0, 9.6, 10.2)
    sc.sculpt_ellipsoid(tp(0.0, 9.6, 9.6), (6.4, 6.6, 2.4), M7, 24, local_rot=R_t)
    sc.add_ring_torus(core_c, 6.2, 1.25, M4, 24, rot_mat=R_t, n_seg=18, n_sides=8)
    sc.add_ring_torus(tp(0.0, 9.6, 11.0), 4.7, 0.85, M2, 25, rot_mat=R_t, n_seg=16, n_sides=8)
    # 4 Radial Copper Induction Prongs clutching the reactor core
    for pi in range(4):
        pa = math.radians(45.0 + pi * 90.0)
        sc.sculpt_capsule(
            tp(math.cos(pa) * 6.5, 9.6 + math.sin(pa) * 6.5, 10.6),
            tp(math.cos(pa) * 3.6, 9.6 + math.sin(pa) * 3.6, 12.2),
            1.05, 0.55, M3, 25,
        )
    core_r = 3.4 + (1.4 if col in (9, 10) else 0.3 * math.sin(ang))
    sc.sculpt_ellipsoid(tp(0.0, 9.6, 11.4), (core_r, core_r, 2.6), M5, 26, local_rot=R_t)
    sc.add_ring_torus(
        tp(0.0, 9.6, 12.2), core_r * 1.18, 0.78, M6, 27,
        rot_mat=R_t @ rot_z(math.degrees(halo_spin)) @ rot_x(26.0), n_seg=16, n_sides=6,
    )

    # Back Dorsal Twin Copper Tesla Coils & Silver Cooling Fins (-Z rear)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(tp(sx * 5.4, 3.0, -9.8), tp(sx * 6.2, 15.8, -10.2), 2.5, 2.2, M3, 28, flat_caps=True)
        for ry in (5.0, 8.6, 12.2):
            sc.add_ring_torus(tp(sx * 5.8, ry, -10.0), 3.1, 0.72, M2, 29, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=6)
        sc.sculpt_ellipsoid(tp(sx * 6.2, 17.4, -10.2), (2.2, 2.2, 2.2), M6, 30, local_rot=R_t)
    _add_jagged_arc(sc, tp(-6.2, 17.4, -10.2), tp(6.2, 17.4, -10.2), 0.75, M5, 30, jags=3, amp=1.4, phase=ang)

    # 4. SILVER-BRASS FARADAY CAGE PAULDRONS (Iconic silhouette breaker!)
    for sx in (-1.0, 1.0):
        pid = 32 if sx < 0 else 38
        pc = tp(sx * 15.0, 15.8, 0.0)
        R_p = R_t @ rot_z(-sx * 20.0)
        # Inner glowing copper coil & cyan capacitor sphere inside the cage
        sc.sculpt_ellipsoid(pc, (4.8, 4.4, 5.0), M3, pid, local_rot=R_p)
        sc.sculpt_ellipsoid(tp(sx * 16.0, 16.4, 0.8), (3.1, 3.1, 3.1), M5, pid + 1, local_rot=R_p)
        # Layered Brass Base Ring + 3 Curved Silver Faraday Cage Rib Arches!
        sc.add_ring_torus(tp(sx * 14.5, 13.6, 0.0), 6.2, 1.15, M4, pid + 2, rot_mat=R_p @ rot_x(90.0), n_seg=16, n_sides=8)
        for ang_rib in (-42.0, 0.0, 42.0):
            sc.add_ring_torus(
                pc, 6.0, 0.95, M2, pid + 3,
                rot_mat=R_p @ rot_y(ang_rib), arc_rad=math.pi * 1.15, start_rad=-0.1, n_seg=12, n_sides=6,
            )
        # Crown Brass Lightning Finial Node atop each pauldron
        sc.sculpt_capsule(tp(sx * 16.2, 20.2, 0.0), tp(sx * 17.8, 24.4, -0.8), 1.3, 0.45, M4, pid + 4)
        sc.sculpt_ellipsoid(tp(sx * 18.0, 25.0, -0.8), (1.7, 1.7, 1.7), M6, pid + 4, local_rot=R_t)

    # 5. HOODED ARCHON HEAD, OBSIDIAN COWL & MULTI-RING COPPER TESLA SPIRE HALO
    # Deep indigo hooded cowl shell
    sc.add_lofted_shell(
        [tp(0.0, 17.8, 0.2), tp(0.0, 23.2, 0.8), tp(0.0, 29.8, -0.8)],
        lambda vt, th: (
            (7.4 * (1.0 - 0.35 * (vt ** 1.8)) * (0.88 + 0.22 * math.sin(vt * math.pi))),
            (7.8 * (1.0 - 0.30 * (vt ** 1.8)) * (0.88 + 0.22 * math.sin(vt * math.pi))),
        ),
        M1, 44, relief=RELIEF_BROCADE, n_rings=10, n_sides=18, rot_mat=R_t,
    )
    # Recessed Obsidian Faceplate & Silver Archon Brow-Mask (bold readable visor eyes!)
    sc.add_beveled_box(tp(0.0, 23.0, 5.6), (9.2, 8.2, 4.0), 1.2, M7, 45, rot_mat=R_t)
    sc.add_beveled_box(tp(0.0, 26.8, 7.2), (10.0, 2.8, 2.4), 0.7, M2, 46, rot_mat=R_t @ rot_x(8.0), top_scale=0.82)
    sc.add_beveled_box(tp(0.0, 19.4, 7.0), (6.8, 2.6, 2.2), 0.6, M2, 46, rot_mat=R_t, top_scale=0.72)
    # Blazing Angled Electric Cyan Visor Eyes + Arc Gold Forehead Conduit Diamond
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(
            tp(sx * 2.8, 23.6, 8.2), (2.4, 1.45, 1.4), M5, 47,
            local_rot=R_t @ rot_z(-sx * 18.0),
        )
    sc.add_faceted_gem(tp(0.0, 27.2, 8.8), (1.5, 1.9, 1.2), M6, 47, rot_mat=R_t, n_sides=6)

    # Multi-Ring Copper Tesla Spire Crown (max y <= 63 so 0 top clips across all 3 pitch bands!)
    sc.sculpt_capsule(tp(0.0, 28.4, 0.2), tp(0.0, 36.2, 0.0), 2.1, 0.95, M3, 48)
    for ry, rr in ((30.4, 4.4), (32.8, 3.4), (35.0, 2.4)):
        sc.add_ring_torus(tp(0.0, ry, 0.0), rr, 0.78, M3, 48, rot_mat=R_t @ rot_x(90.0), n_seg=16, n_sides=8)
    sc.sculpt_ellipsoid(tp(0.0, 37.2, 0.0), (2.2 + act_u * 0.6, 2.2 + act_u * 0.6, 2.2 + act_u * 0.6), M6, 49, local_rot=R_t)

    # Majestic Double-Ring Faraday Tesla Halo behind head (-Z = -5.0)
    halo_c = tp(0.0, 24.8, -5.2)
    sc.add_ring_torus(halo_c, 12.2, 1.05, M4, 50, rot_mat=R_t, n_seg=24, n_sides=8)
    sc.add_ring_torus(halo_c, 9.2, 0.78, M3, 50, rot_mat=R_t, n_seg=20, n_sides=6)
    for hi in range(6):
        ha = halo_spin * 0.6 + hi * (math.tau / 6.0)
        h_in = tp(math.cos(ha) * 8.8, 24.8 + math.sin(ha) * 8.8, -5.2)
        h_out = tp(math.cos(ha) * 14.0, 24.8 + math.sin(ha) * 14.0, -5.2)
        sc.sculpt_capsule(h_in, h_out, 1.05, 0.55, M2, 51)
        sc.sculpt_ellipsoid(h_out, (1.35, 1.35, 1.35), M5 if hi % 2 == 0 else M6, 51, local_rot=R_t)

    # 6. ARTICULATED COPPER-COIL GAUNTLET ARMS & DRAMATIC ATK:8..11 CHOREOGRAPHY
    palm_positions: list[tuple[float, float, float]] = []
    for sx in (-1.0, 1.0):
        apid = 54 if sx < 0 else 62
        sw = math.sin(ang + (0.0 if sx < 0 else math.pi)) * 2.0

        if mode == "idle":
            sh = tp(sx * 14.8, 13.5, 0.4)
            el = tp(sx * 19.6, 5.2 + sw * 0.5, -1.0)
            hd = tp(sx * 16.5, 4.8 + math.cos(ang + sx) * 1.4, 10.2)
        elif is_move:
            sh = tp(sx * 14.8, 13.5, 0.0)
            el = tp(sx * 20.5, 7.2, -6.5)
            hd = tp(sx * 22.8, 4.0 + sw, -12.0)
        elif col == 8:
            # ATK:8 — Lifts BOTH gauntlet coils high overhead forming a crackling overhead lightning crown!
            sh = tp(sx * 14.8, 15.2, 1.0)
            el = tp(sx * 19.8, 22.8, 2.5)
            hd = tp(sx * 12.2, 31.0, 5.2)
        elif col == 9:
            # ATK:9 — Flings gauntlet coils wide-forward charging blazing cyan/gold arc orbs (zero scale pop!)
            sh = tp(sx * 15.0, 14.2, 0.8)
            el = tp(sx * 19.8, 13.5, 4.2)
            hd = tp(sx * 20.6, 14.8, 9.6)
        elif col == 10:
            # ATK:10 — Lunges forward thrusting twin palms out with massive wide glowing electric plasma surge!
            sh = tp(sx * 14.8, 13.5, 2.2)
            el = tp(sx * 18.0, 9.2, 8.8)
            hd = tp(sx * 13.5, 9.0, 17.5)
        else:
            # ATK:11 — Static discharge recoil
            sh = tp(sx * 14.8, 14.0, 0.5)
            el = tp(sx * 21.2, 10.5, -2.2)
            hd = tp(sx * 21.6, 13.0, 4.5)

        palm_positions.append(hd)
        # Indigo draped upper sleeve + silver elbow cuff
        sc.sculpt_capsule(sh, el, 3.4, 3.0, M1, apid, relief=RELIEF_BROCADE)
        sc.sculpt_ellipsoid(el, (3.4, 3.3, 3.4), M2, apid + 1)
        # Copper Tesla-wound forearm induction coil + twin silver Faraday rings
        sc.sculpt_capsule(el, hd, 2.8, 3.2, M3, apid + 2, flat_caps=True)
        mid_fa = (0.5 * (el[0] + hd[0]), 0.5 * (el[1] + hd[1]), 0.5 * (el[2] + hd[2]))
        sc.add_ring_torus(mid_fa, 3.5, 0.72, M2, apid + 3, rot_mat=R_t @ rot_y(sx * 35.0), n_seg=12, n_sides=6)
        # Silver-brass Storm Gauntlet & Glowing Palm Emitter
        sc.add_beveled_box(hd, (5.2, 5.2, 5.6), 1.1, M2, apid + 4, rot_mat=R_t)
        orb_r = 2.1 if not is_act else (2.9 if col == 8 else (3.6 if col == 9 else (4.2 if col == 10 else 2.2)))
        sc.sculpt_ellipsoid((hd[0], hd[1], hd[2] + 2.2), (orb_r, orb_r, orb_r), M5, apid + 5, local_rot=R_t)
        if col in (8, 9, 10):
            sc.add_ring_torus(
                (hd[0], hd[1], hd[2] + 2.5), orb_r * 1.18, 0.72, M6, apid + 5,
                rot_mat=R_t @ rot_z(sx * 32.0), n_seg=14, n_sides=6,
            )

    # 7. ORBITING TWIN FLOATING CAPACITOR PYLONS ON LEFT/RIGHT FLANKS!
    pylon_centers: list[tuple[float, float, float]] = []
    for sx in (-1.0, 1.0):
        py_id = 70 if sx < 0 else 76
        py_bob = math.sin(ang + (0.0 if sx < 0 else math.pi)) * 2.4
        if col == 9:
            # ATK:9 flares outer capacitor pylons to x = +-25 (compact high-voltage spread, zero scale pop!)
            px, py, pz = sx * 25.0, waist_y + 12.2, 5.5
        elif col == 10:
            # ATK:10 sweeps pylons forward-flank firing concentrated arc discharge!
            px, py, pz = sx * 24.5, waist_y + 9.0, 12.0
        elif col == 8:
            px, py, pz = sx * 24.5, waist_y + 15.5, 1.8
        elif col == 11:
            px, py, pz = sx * 24.8, waist_y + 11.5, -2.0
        else:
            px = sx * (23.2 + math.cos(ang) * 1.0)
            py = waist_y + 10.5 + py_bob
            pz = (-3.5 if is_move else 1.5) + math.sin(ang + sx) * 2.0

        pylon_centers.append((px, py, pz))
        R_py = rot_z(-sx * (14.0 if col == 9 else (6.0 if col == 10 else 8.0)))

        # Silver top/bottom beveled Faraday caps + central blazing electric cyan plasma tube!
        sc.sculpt_capsule((px, py - 6.8, pz), (px, py + 6.8, pz), 2.5, 2.5, M5, py_id, flat_caps=True)
        sc.add_beveled_box((px, py + 7.2, pz), (6.4, 3.2, 6.4), 0.9, M2, py_id + 1, rot_mat=R_py, top_scale=0.72)
        sc.add_beveled_box((px, py - 7.2, pz), (6.4, 3.2, 6.4), 0.9, M2, py_id + 1, rot_mat=R_py, top_scale=1.25)
        # 3 Copper Coil Rings + Center Orbiting Arc Gold Ring
        for dy in (-3.8, 0.0, 3.8):
            sc.add_ring_torus((px, py + dy, pz), 3.6, 0.72, M3, py_id + 2, rot_mat=R_py @ rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus(
            (px, py, pz), 4.6 + (1.0 if col in (9, 10) else 0.0), 0.68, M6, py_id + 3,
            rot_mat=R_py @ rot_x(68.0) @ rot_y(math.degrees(halo_spin * sx)), n_seg=16, n_sides=6,
        )
        # Upper & lower copper lightning discharge needles
        sc.sculpt_capsule((px, py + 8.6, pz), (px, py + 12.6, pz), 1.05, 0.28, M3, py_id + 4)
        sc.sculpt_capsule((px, py - 8.6, pz), (px, py - 12.2, pz), 1.05, 0.28, M3, py_id + 4)
        if col == 9:
            # Blazing charged cyan & gold arc orbs at pylon crests (compact radius so zero scale pop!)
            sc.sculpt_ellipsoid((px, py + 12.6, pz), (3.2, 3.2, 3.2), M5, py_id + 5)
            sc.add_ring_torus((px, py + 12.6, pz), 4.0, 0.78, M6, py_id + 5, rot_mat=rot_z(sx * 25.0), n_seg=14, n_sides=6)
        elif col == 10:
            sc.sculpt_ellipsoid((px, py, pz + 3.2), (3.6, 3.6, 4.4), M6, py_id + 5)

    # 8. SIGNATURE DRAMATIC FRONT ATK:8..11 ELECTRIC ARCS & PLASMA SURGE!
    if col == 8:
        # ATK:8 — Crackling Overhead Lightning Crown bridging left gauntlet -> Tesla spire -> right gauntlet!
        spire_top = tp(0.0, 37.5, 0.5)
        _add_jagged_arc(sc, palm_positions[0], spire_top, 1.35, M5, 82, jags=4, amp=2.4, phase=0.8)
        _add_jagged_arc(sc, spire_top, palm_positions[1], 1.35, M5, 82, jags=4, amp=2.4, phase=2.4)
        _add_jagged_arc(sc, palm_positions[0], palm_positions[1], 1.05, M6, 83, jags=5, amp=3.0, phase=1.5)
        sc.add_ring_torus(tp(0.0, 35.8, 2.5), 11.2, 0.95, M6, 83, rot_mat=R_t @ rot_x(82.0), n_seg=20, n_sides=6)
    elif col == 9:
        # ATK:9 — Blazing high-voltage arcs bridging outstretched gauntlets <-> wide flared capacitor pylons!
        _add_jagged_arc(sc, palm_positions[0], pylon_centers[0], 1.25, M6, 82, jags=3, amp=2.0, phase=1.1)
        _add_jagged_arc(sc, palm_positions[1], pylon_centers[1], 1.25, M6, 82, jags=3, amp=2.0, phase=3.2)
        _add_jagged_arc(sc, tp(0.0, 9.6, 12.0), palm_positions[0], 0.95, M5, 83, jags=3, amp=1.8, phase=0.5)
        _add_jagged_arc(sc, tp(0.0, 9.6, 12.0), palm_positions[1], 0.95, M5, 83, jags=3, amp=1.8, phase=2.1)
    elif col == 10:
        # ATK:10 — MASSIVE WIDE CRACKLING ELECTRIC PLASMA SURGE unleashed from twin forward palms!
        surge_c = tp(0.0, 9.2, 20.5)
        sc.sculpt_ellipsoid(surge_c, (8.2, 5.2, 4.8), M5, 84, local_rot=R_t)
        sc.add_ring_torus(tp(0.0, 9.2, 21.8), 15.2, 1.45, M5, 85, rot_mat=R_t @ rot_x(18.0), n_seg=22, n_sides=8)
        sc.add_ring_torus(tp(0.0, 9.2, 22.8), 11.4, 1.15, M6, 85, rot_mat=R_t @ rot_x(-20.0) @ rot_z(24.0), n_seg=20, n_sides=6)
        # Wide crackling twin-palm cyan & gold lightning surge forks bursting outward!
        _add_jagged_arc(sc, palm_positions[0], palm_positions[1], 1.65, M5, 86, jags=5, amp=2.8, phase=0.9)
        _add_jagged_arc(sc, pylon_centers[0], surge_c, 1.45, M5, 86, jags=4, amp=2.6, phase=0.4)
        _add_jagged_arc(sc, pylon_centers[1], surge_c, 1.45, M5, 86, jags=4, amp=2.6, phase=2.9)
        _add_jagged_arc(sc, tp(-24.5, 14.5, 18.5), surge_c, 1.20, M6, 86, jags=4, amp=2.2, phase=1.7)
        _add_jagged_arc(sc, tp(24.5, 14.5, 18.5), surge_c, 1.20, M6, 86, jags=4, amp=2.2, phase=4.1)
        _add_jagged_arc(sc, tp(-23.5, 3.5, 19.0), surge_c, 1.10, M5, 86, jags=3, amp=2.0, phase=3.1)
        _add_jagged_arc(sc, tp(23.5, 3.5, 19.0), surge_c, 1.10, M5, 86, jags=3, amp=2.0, phase=5.2)
    elif col == 11:
        # ATK:11 — Residual static discharge sparks across pylons & gauntlets
        _add_jagged_arc(sc, palm_positions[0], pylon_centers[0], 0.85, M5, 82, jags=3, amp=1.6, phase=2.0)
        _add_jagged_arc(sc, palm_positions[1], pylon_centers[1], 0.85, M5, 82, jags=3, amp=1.6, phase=4.4)


# ==============================================================================
# BOSS E8: NEON CYBER MANTIS ("Bọ Ngựa Cơ Khí Neon-Mantis")
# Sleek razor-angular cyberpunk bio-mechanical praying mantis in high-contrast
# pearl-silver & midnight-violet segmented carapace, oversized neon-magenta &
# mint-cyan glowing plasma scythe forelimbs folded/slashing in front, faceted
# glowing triangular compound eyes + swept cyber antennae, translucent prism
# blade-wings fanned back, and articulated rear raptor legs!
# ==============================================================================
E8_PALETTES = {
    M1: "silver",        # High-contrast pearl-silver segmented outer cyber carapace & blade spines
    M2: "void_purple",   # Midnight-violet inner armored carapace, abdomen segments, wing ribs & raptor shins
    M3: "obsidian",      # Deep dark carbon-obsidian rotary actuators, visor frame & mechanical under-chassis
    M4: "chrono_teal",   # Translucent prism cyber blade-wing membranes & holographic armor panels
    M5: "magenta_core",  # HDR Emissive #1: Blazing neon-magenta plasma scythe blades, compound eyes & slash arcs
    M6: "jade",          # HDR Emissive #2: Blazing cyber mint-cyan reactor core, scythe fuller, wing edges & antennae tips
}
E8_EMISSIVES = {
    M5: ((255, 96, 224), (218, 28, 178)),   # Saturated neon magenta (zero white washout!)
    M6: ((86, 255, 220), (20, 206, 176)),   # Saturated cyber mint-cyan
}


def _add_plasma_scythe(
    sc: ItemSculptBuilder,
    wrist: tuple[float, float, float],
    elbow_dir: tuple[float, float, float],
    blade_fwd: tuple[float, float, float],
    blade_plane_up: tuple[float, float, float],
    length: float,
    width: float,
    part_base: int,
    flare_mult: float = 1.0,
) -> None:
    """Sculpt an oversized curved cyberpunk mantis plasma scythe blade (silver spine + magenta edge + mint fuller)."""
    w0 = np.asarray(wrist, dtype=np.float32)
    fd = np.asarray(blade_fwd, dtype=np.float32)
    fd = fd / max(1e-5, float(np.linalg.norm(fd)))
    up = np.asarray(blade_plane_up, dtype=np.float32)
    up = up - float(np.dot(up, fd)) * fd
    ulen = float(np.linalg.norm(up))
    if ulen < 1e-4:
        up = np.array([0.0, 1.0, 0.0], dtype=np.float32)
    else:
        up = up / ulen

    # Curved raptorial mantis scythe spine (sweeps out, arcs sharply inward-downward to razor tip!)
    p_mid1 = w0 + fd * (length * 0.42) + up * (length * 0.22)
    p_mid2 = w0 + fd * (length * 0.80) + up * (length * 0.08)
    p_tip = w0 + fd * (length * 1.02) - up * (length * 0.24)

    # Outer pearl-silver mechanical spine ridge + obsidian wrist hinge
    sc.sculpt_ellipsoid(tuple(w0), (2.5, 2.5, 2.5), M3, part_base)
    sc.add_spline_tube(
        [tuple(w0), tuple(p_mid1), tuple(p_mid2), tuple(p_tip)],
        [2.2, 2.0, 1.35, 0.45], [1.4, 1.3, 0.9, 0.35],
        mat_id=M1, part_id=part_base + 1, relief=RELIEF_FLUTED_ARMOR, n_rings=11, n_sides=8,
    )
    # Blazing cyber mint-cyan inner fuller energy conduit hugging the spine
    f_mid1 = p_mid1 - up * (width * 0.36 * flare_mult)
    f_mid2 = p_mid2 - up * (width * 0.34 * flare_mult)
    f_tip = p_tip - up * (width * 0.14)
    sc.add_spline_tube(
        [tuple(w0 - up * 1.1), tuple(f_mid1), tuple(f_mid2), tuple(f_tip)],
        [1.15 * flare_mult, 1.35 * flare_mult, 1.05 * flare_mult, 0.35], [0.85, 0.95, 0.72, 0.25],
        mat_id=M6, part_id=part_base + 2, n_rings=10, n_sides=8,
    )
    # Oversized blazing NEON-MAGENTA serrated plasma cutting blade sweeping underneath!
    e_base = w0 + fd * (length * 0.10) - up * (width * 0.85 * flare_mult)
    e_mid1 = p_mid1 - up * (width * 1.05 * flare_mult)
    e_mid2 = p_mid2 - up * (width * 0.86 * flare_mult)
    sc.add_spline_tube(
        [tuple(e_base), tuple(e_mid1), tuple(e_mid2), tuple(p_tip)],
        [1.65 * flare_mult, 2.35 * flare_mult, 1.85 * flare_mult, 0.55], [0.95, 1.15, 0.92, 0.32],
        mat_id=M5, part_id=part_base + 3, n_rings=12, n_sides=8,
    )
    # 3 Razor plasma serration teeth along inner cutting edge!
    for ti, frac in enumerate((0.28, 0.52, 0.74)):
        t_root = w0 * (1.0 - frac) + p_mid2 * frac - up * (width * 0.72 * flare_mult)
        t_tip = t_root - up * (width * 0.65 * flare_mult) + fd * (length * 0.06)
        sc.sculpt_capsule(tuple(t_root), tuple(t_tip), 1.1 * flare_mult, 0.28, M5, part_base + 3)


def build_e8_neon_mantis(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (1.4 if mode == "idle" else 1.8)
    if is_act:
        if col == 8:
            bob = 1.6   # Aggressive predatory crouch rearing X-guard!
        elif col == 9:
            bob = 1.8   # Flared scythes & prism wings (locked consistent scale!)
        elif col == 10:
            bob = -3.4  # Crouching supersonic cross-slash lunge!
        else:
            bob = 0.8   # Predatory hover recovery

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 16.0
        yaw_deg = math.sin(ang) * 6.0
    elif is_act:
        if col == 8:
            pitch_deg = -6.0   # Balanced alert rear-up so X-guard crosses crisply over shoulders!
        elif col == 9:
            pitch_deg = -6.0
        elif col == 10:
            pitch_deg = 18.0   # Deep supersonic lunge!
        else:
            pitch_deg = -4.0
            yaw_deg = 8.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    pelvis_y = 24.4 + bob

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(pelvis_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        """Rotate a local-space direction vector by torso rotation R_t."""
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # 1. ARTICULATED BIO-MECHANICAL PREDATORY RAPTOR LEGS (Aggressive crouched stance — NOT symmetrical () stilts!)
    leg_configs = [
        # (side, is_front, z_hip, z_knee, z_foot, x_hip, x_knee, x_foot, y_knee_base, ph_off, part_base)
        (-1.0, True,  -1.2,  4.8,  8.8,  -7.6, -13.8, -16.2, 14.5, 0.0,     10),
        ( 1.0, True,  -1.2,  4.8,  8.8,   7.6,  13.8,  16.2, 14.5, math.pi, 14),
        (-1.0, False, -7.2, -11.5, -13.5, -6.8, -15.8, -19.2, 22.0, math.pi, 18),
        ( 1.0, False, -7.2, -11.5, -13.5,  6.8,  15.8,  19.2, 22.0, 0.0,     22),
    ]
    for sx, is_front, zh, zk, zf, xh, xk, xf, yk_base, lph, lpid in leg_configs:
        stride = math.sin(ang + lph) * (5.2 if is_move else 0.8)
        lift = max(0.0, math.cos(ang + lph)) * (3.6 if is_move else 0.0)
        crouch_dy = (-2.6 if is_front else 1.8) if col == 8 else ((-3.2 if is_front else -2.2) if col == 10 else 0.0)
        wide = 2.2 if col == 10 else (1.5 if col == 8 else (1.2 if col == 9 else 0.0))
        # Asymmetric slight predatory stagger on ATK:8 & idle so legs feel alive, coiled & lethal!
        stagger_z = (sx * 1.8) if col in (8, 11) else 0.0
        hip_p = tp(xh, -0.8, zh)
        knee_p = (
            xk + sx * wide * 0.8,
            yk_base + crouch_dy + lift * 0.5 + bob * 0.35,
            zk + stride * 0.45 + stagger_z - (2.4 if col == 10 else 0.0),
        )
        foot_p = (
            xf + sx * wide * 1.05,
            3.2 + lift + (1.8 if (col == 10 and not is_front) else 0.0),
            zf + stride + stagger_z * 1.2 - (3.2 if col == 10 else 0.0),
        )
        # Pearl-silver upper armored femur + obsidian rotary knee + midnight-violet razor tibia + claw tip
        sc.sculpt_capsule(hip_p, knee_p, 2.7, 2.2, M1, lpid, relief=RELIEF_CHITIN)
        sc.sculpt_ellipsoid(knee_p, (2.7, 2.7, 2.7), M3, lpid + 1)
        sc.sculpt_ellipsoid((knee_p[0] + sx * 1.8, knee_p[1], knee_p[2]), (1.1, 1.4, 1.4), M6, lpid + 1)
        sc.sculpt_capsule(knee_p, foot_p, 2.1, 0.78, M2, lpid + 2, relief=RELIEF_CHITIN)
        # Sharp splayed outward cyber talon claw
        sc.sculpt_capsule(foot_p, (foot_p[0] + sx * 2.4, foot_p[1] - 0.7, foot_p[2] + (3.2 if is_front else 2.0)), 1.0, 0.28, M1, lpid + 3)

    # 2. SEGMENTED SWEPT-UP MANTIS ABDOMEN & PLASMA TAIL STINGER (-Z rear!)
    abd_lift = 3.2 if col in (8, 9) else (-1.8 if col == 10 else math.sin(ang) * 1.4)
    abd_pts = [
        tp(0.0, -0.4, -3.5),
        tp(0.0, 1.6 + abd_lift * 0.4, -10.8),
        tp(0.0, 6.8 + abd_lift * 0.8, -17.2),
        tp(0.0, 11.6 + abd_lift, -21.6),
    ]
    sc.add_lofted_shell(
        abd_pts,
        lambda vt, th: (
            max(1.2, (6.0 + 3.4 * math.sin(vt * math.pi * 0.85)) * (1.0 - 0.62 * (vt ** 1.6))),
            max(1.2, (5.0 + 2.6 * math.sin(vt * math.pi * 0.85)) * (1.0 - 0.58 * (vt ** 1.6))),
        ),
        M2, 26, relief=RELIEF_CHITIN, n_rings=12, n_sides=16, axis_mode="frenet",
    )
    # Overlapping Pearl-Silver Armored Dorsal Carapace Plates & Cyber-Mint Flank Vent Strips
    for si, (frac_z, frac_y, pw) in enumerate(((-7.4, 2.8, 8.6), (-12.0, 5.4, 9.2), (-16.2, 9.0, 7.6), (-19.8, 12.2, 5.2))):
        sc.add_beveled_box(
            tp(0.0, frac_y + abd_lift * (0.25 * (si + 1)), frac_z),
            (pw, 3.2, 4.6), 0.8, M1, 27 + si,
            rot_mat=R_t @ rot_x(-24.0 - si * 4.0), relief=RELIEF_CHITIN, top_scale=0.72,
        )
        for sx in (-1.0, 1.0):
            sc.sculpt_ellipsoid(
                tp(sx * (pw * 0.52), frac_y - 1.3 + abd_lift * (0.25 * (si + 1)), frac_z),
                (1.15, 1.05, 1.8), M6, 27 + si, local_rot=R_t,
            )
    # Forked Neon-Magenta Tail Fin Stingers (kept inside z>=-24.5 for full scale!)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(
            abd_pts[3],
            tp(sx * 4.0, 14.8 + abd_lift, -24.5),
            1.35, 0.30, M5, 31,
        )

    # 3. RAZOR-ANGULAR UPRIGHT PROTHORAX (Mantis Torso, y = 22 .. 46)
    sc.add_beveled_box(tp(0.0, 0.2, 0.0), (12.4, 5.8, 10.6), 1.4, M3, 33, rot_mat=R_t)
    sc.add_lofted_shell(
        [tp(0.0, 1.8, 0.2), tp(0.0, 11.8, 1.4), tp(0.0, 21.8, 2.2)],
        lambda vt, th: (
            (5.4 + 4.8 * (vt ** 0.78) + 0.8 * math.cos(th * 4.0)),
            (5.2 + 3.6 * math.sin(vt * math.pi * 0.82)),
        ),
        M2, 34, relief=RELIEF_CHITIN, n_rings=12, n_sides=18, rot_mat=R_t,
    )
    # Sleek Pearl-Silver Angular Chest Plates & Swept Shoulder Armor Fins
    sc.add_beveled_box(
        tp(0.0, 15.8, 5.6), (13.4, 11.8, 5.4), 1.6, M1, 35,
        rot_mat=R_t @ rot_x(-10.0), relief=RELIEF_FLUTED_ARMOR, top_scale=1.12,
    )
    # Recessed Obsidian Chest Reactor Cage + Blazing Mint-Cyan Core & Magenta Chevrons!
    sc.add_beveled_box(tp(0.0, 14.2, 8.2), (6.6, 8.2, 2.2), 0.7, M3, 36, rot_mat=R_t)
    sc.add_faceted_gem(tp(0.0, 14.4, 9.6), (2.8 + act_u * 0.6, 3.8 + act_u * 0.7, 1.8), M6, 36, rot_mat=R_t, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(tp(sx * 4.2, 18.8, 8.6), tp(sx * 6.8, 14.2, 8.4), 0.95, 0.65, M5, 37)
        # Razor Pearl-Silver Swept Shoulder Pauldron Blades!
        sc.add_beveled_box(
            tp(sx * 11.8, 21.0, 1.4), (8.2, 5.6, 8.8), 1.3, M1, 38,
            rot_mat=R_t @ rot_z(-sx * 28.0) @ rot_x(-12.0), relief=RELIEF_CHITIN, top_scale=0.62,
        )
        sc.sculpt_capsule(tp(sx * 12.6, 22.8, 1.0), tp(sx * 17.5, 27.5, -2.5), 1.45, 0.35, M6, 39)

    # 4. TRIANGULAR CYBER-MANTIS HEAD, FACETED COMPOUND EYES & SWEPT ANTENNAE
    head_c = tp(0.0, 26.8, 4.4)
    R_hd = R_t @ rot_x(8.0 if col == 10 else (-6.0 if col == 8 else 2.0))
    # Inverted triangular mantis cranium (broad faceted brow tapering to cyber mandibles)
    sc.add_beveled_box(
        head_c, (12.6, 8.2, 8.6), 1.5, M1, 42,
        rot_mat=R_hd, relief=RELIEF_CHITIN, top_scale=1.35,
    )
    sc.add_beveled_box(
        tp(0.0, 24.4, 7.6), (6.8, 5.2, 4.2), 0.9, M2, 43,
        rot_mat=R_hd, top_scale=1.22,
    )
    # Dark obsidian visor recess + central mint-cyan forehead optic + cyber mandible pincers
    sc.add_beveled_box(tp(0.0, 27.6, 8.6), (12.4, 4.4, 2.4), 0.6, M3, 44, rot_mat=R_hd)
    sc.add_faceted_gem(tp(0.0, 30.0, 9.0), (2.0, 2.4, 1.5), M6, 45, rot_mat=R_hd, n_sides=6)
    for sx in (-1.0, 1.0):
        # ICONIC FACETED TRIANGULAR NEON-MAGENTA COMPOUND EYES (bold & unmistakable!)
        eye_p = tp(sx * 6.4, 28.2, 8.2)
        sc.add_faceted_gem(
            eye_p, (3.8 + act_u * 0.45, 3.4 + act_u * 0.4, 3.1), M5, 46,
            rot_mat=R_hd @ rot_y(sx * 24.0) @ rot_z(-sx * 20.0), n_sides=6,
        )
        # Sharp articulated cyber mandible pincers below chin
        sc.sculpt_capsule(tp(sx * 2.2, 22.8, 8.6), tp(sx * 0.8, 19.6, 10.6), 1.15, 0.38, M1, 47)
        # Swept Razor Cyber Antennae arching back-upward (max y <= 63!)
        ant_sway = math.sin(ang + sx) * 1.8
        a0 = tp(sx * 3.0, 31.2, 5.2)
        a1 = tp(sx * 11.2, 37.8 + ant_sway * 0.5, 1.2)
        a2 = tp(sx * 18.0, 36.2 + ant_sway, -8.0)
        sc.add_spline_tube([a0, a1, a2], [1.3, 0.86, 0.34], None, mat_id=M2, part_id=48, n_rings=8, n_sides=6)
        sc.sculpt_capsule(a1, a2, 0.68, 0.38, M6, 49)

    # 5. TRANSLUCENT PRISM BLADE-WINGS FANNED BACK (Upper + Lower Cyber Mantis Wings!)
    wing_spread = 1.06 if col == 9 else (1.04 if col == 8 else (0.94 if col == 10 else 1.0 + 0.05 * math.sin(ang)))
    wing_z_flap = 2.8 if col == 9 else (-3.2 if col == 10 else math.sin(ang * 2.0) * 1.6)
    for sx in (-1.0, 1.0):
        wpid = 52 if sx < 0 else 58
        # Upper Prism Blade-Wing (high angular sweep!)
        w_root_u = tp(sx * 6.2, 18.2, -3.5)
        w_tip_u = tp(sx * (24.5 * wing_spread), 29.8 + (2.5 if col == 9 else 0.0), -12.5 + wing_z_flap)
        sc.add_veined_insect_wing(w_root_u, w_tip_u, 9.4, sx, M4, M2, wpid, arch_z=1.8)
        # Razor glowing mint-cyan leading-edge plasma spar on upper wing!
        sc.add_spline_tube(
            [w_root_u, tp(sx * (16.0 * wing_spread), 26.5, -8.0 + wing_z_flap * 0.5), w_tip_u],
            [1.2, 1.0, 0.40], None, mat_id=M6, part_id=wpid + 2, n_rings=7, n_sides=6,
        )
        # Lower Prism Blade-Wing (fanned lower-outward with neon-magenta trim edge!)
        w_root_l = tp(sx * 5.4, 13.5, -4.5)
        w_tip_l = tp(sx * (21.5 * wing_spread), 12.2 + (2.0 if col == 9 else 0.0), -14.2 + wing_z_flap)
        sc.add_veined_insect_wing(w_root_l, w_tip_l, 7.8, sx, M4, M2, wpid + 3, arch_z=1.2)
        sc.add_spline_tube(
            [w_root_l, tp(sx * (14.0 * wing_spread), 13.8, -9.8 + wing_z_flap * 0.5), w_tip_l],
            [1.0, 0.82, 0.34], None, mat_id=M5, part_id=wpid + 5, n_rings=6, n_sides=6,
        )

    # 6. OVERSIZED NEON-MAGENTA & MINT-CYAN PLASMA SCYTHE FORELIMBS + DRAMATIC ATK:8..11!
    for sx in (-1.0, 1.0):
        spid = 64 if sx < 0 else 72
        sh = tp(sx * 10.6, 18.8, 3.6)

        if mode == "idle":
            # Classic predatory folded mantis raptorial guard in front!
            sw = math.sin(ang + sx) * 1.4
            el = tp(sx * 17.2, 23.0 + sw, 9.5)
            wr = tp(sx * 12.4, 15.2 + sw, 14.5)
            b_fwd = (sx * 0.42, -0.78, 0.45)
            b_up = (sx * 0.75, 0.45, 0.35)
            b_len, b_w, f_m = 21.0, 4.0, 1.0
        elif is_move:
            # Aerodynamic predator skim — scythes angled outward-back ready to cleave!
            sw = math.sin(ang + (0.0 if sx < 0 else math.pi)) * 2.2
            el = tp(sx * 19.5, 19.5 + sw, 6.0)
            wr = tp(sx * 22.8, 12.2 + sw, 11.0)
            b_fwd = (sx * 0.55, -0.62, 0.56)
            b_up = (sx * 0.65, 0.65, 0.25)
            b_len, b_w, f_m = 21.5, 4.0, 1.0
        elif col == 8:
            # ATK:8 — Coiled predatory X-guard! Wrists wide (x=+-15, y=+13.5) crossing neon-magenta plasma blades
            # crisply in front/above shoulders (-up points UP & FORWARD so magenta cutting edge leads cleanly!)
            el = tp(sx * 18.8, 16.0, 9.2)
            wr = tp(sx * 15.0, 13.5, 16.0)
            b_fwd = (-sx * 0.78, 0.58, 0.24)
            b_up = (-sx * 0.36, -0.78, -0.50)
            b_len, b_w, f_m = 23.5, 4.5, 1.18
        elif col == 9:
            # ATK:9 — Flings BOTH neon scythe arms wide-forward (wr_x=+-20, forward Z sweep -> zero scale pop!)
            el = tp(sx * 17.6, 21.8, 6.2)
            wr = tp(sx * 20.0, 19.0, 10.6)
            b_fwd = (sx * 0.42, -0.50, 0.76)
            b_up = (sx * 0.65, 0.72, 0.22)
            b_len, b_w, f_m = 19.5, 4.5, 1.22
        elif col == 10:
            # ATK:10 — Crouching supersonic cross-slash lunge!
            el = tp(sx * 17.6, 14.8, 9.8)
            wr = tp(sx * 14.0, 10.2, 16.6)
            b_fwd = (-sx * 0.65, -0.35, 0.66)
            b_up = (sx * 0.25, 0.90, 0.30)
            b_len, b_w, f_m = 21.0, 4.6, 1.25
        else:
            # ATK:11 — Predatory asymmetric hover recovery (left high, right swept low-out!)
            if sx < 0:
                el = tp(-18.0, 22.2, 7.2)
                wr = tp(-15.2, 21.0, 13.5)
                b_fwd = (-0.52, 0.42, 0.74)
                b_up = (-0.55, 0.78, -0.15)
            else:
                el = tp(18.8, 16.5, 6.8)
                wr = tp(18.0, 9.6, 13.0)
                b_fwd = (0.52, -0.60, 0.60)
                b_up = (0.55, 0.75, 0.25)
            b_len, b_w, f_m = 20.5, 4.1, 1.05

        # Armored coxa/femur upper raptorial arm (silver + midnight-violet + obsidian joint)
        sc.sculpt_capsule(sh, el, 2.8, 2.3, M1, spid, relief=RELIEF_CHITIN)
        sc.sculpt_ellipsoid(el, (2.9, 2.9, 2.9), M3, spid + 1)
        sc.sculpt_ellipsoid((el[0] + sx * 2.0, el[1], el[2]), (1.1, 1.3, 1.3), M5, spid + 1)
        sc.sculpt_capsule(el, wr, 2.4, 2.7, M2, spid + 2, relief=RELIEF_CHITIN)
        # Rotate blade local vectors by torso matrix R_t so blades track torso pitch/yaw cleanly!
        _add_plasma_scythe(sc, wr, (0.0, 1.0, 0.0), tv(b_fwd), tv(b_up), b_len, b_w, spid + 3, flare_mult=f_m)

    # 7. SIGNATURE ATK:8..10 NEON PLASMA SLASH ARCS!
    if col == 8:
        # Bright mint-cyan X-guard clash flare right where the crossed plasma scythes intersect above chest!
        sc.sculpt_ellipsoid(tp(0.0, 23.0, 19.6), (3.8, 3.8, 2.6), M6, 82, local_rot=R_t)
        sc.add_ring_torus(tp(0.0, 23.0, 20.0), 5.6, 0.85, M5, 82, rot_mat=R_t, n_seg=16, n_sides=6)
    elif col == 10:
        # ATK:10 — TWIN HUGE MAGENTA & MINT-CYAN CRESCENT ENERGY ARCS!
        slash_c = tp(0.0, 12.2, 15.5)
        sc.add_ring_torus(
            slash_c, 20.0, 2.25, M5, 84,
            rot_mat=R_t @ rot_x(52.0) @ rot_y(16.0), arc_rad=math.pi * 0.92, start_rad=-0.22, n_seg=18, n_sides=8,
        )
        sc.add_ring_torus(
            slash_c, 16.8, 1.55, M6, 85,
            rot_mat=R_t @ rot_x(52.0) @ rot_y(16.0), arc_rad=math.pi * 0.86, start_rad=-0.18, n_seg=16, n_sides=8,
        )
        sc.add_ring_torus(
            slash_c, 19.2, 2.05, M5, 86,
            rot_mat=R_t @ rot_x(56.0) @ rot_y(-18.0), arc_rad=math.pi * 0.92, start_rad=math.pi * 0.08, n_seg=18, n_sides=8,
        )
        sc.add_ring_torus(
            slash_c, 16.0, 1.45, M6, 87,
            rot_mat=R_t @ rot_x(56.0) @ rot_y(-18.0), arc_rad=math.pi * 0.86, start_rad=math.pi * 0.12, n_seg=16, n_sides=8,
        )


# ==============================================================================
# BESPOKE PROJECTILES (6x8 of 48x48, centered at (0,0,0), max r ~ 14.5)
# ==============================================================================
def build_proj_s15_tesla_orb(sc: ItemSculptBuilder, col: int) -> None:
    """Crackling silver-ringed plasma sphere with orbiting copper lightning forks in 3/4 view."""
    spin = col * 60.0
    R_pose = rot_x(24.0) @ rot_y(18.0)
    R1 = R_pose @ rot_z(spin)
    R2 = R_pose @ rot_y(55.0) @ rot_x(-spin)

    # Central blazing electric cyan plasma sphere + inner gold arc corona
    pulse = 1.0 + 0.10 * math.sin(col * math.tau / 6.0)
    sc.sculpt_ellipsoid((0.0, 0.0, 0.0), (6.4 * pulse, 6.4 * pulse, 6.4 * pulse), M5, 1)
    sc.add_ring_torus((0.0, 0.0, 0.0), 7.4, 0.95, M6, 2, rot_mat=R1 @ rot_x(45.0), n_seg=16, n_sides=6)

    # Twin counter-rotating tilted silver Faraday gyroscope rings!
    sc.add_ring_torus((0.0, 0.0, 0.0), 10.6, 1.25, M2, 3, rot_mat=R1, n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 0.0, 0.0), 10.2, 1.05, M4, 4, rot_mat=R2, n_seg=18, n_sides=6)

    # 4 Orbiting Copper Lightning Fork Prongs with crackling gold tips!
    for k in range(4):
        a = math.radians(spin + k * 90.0)
        p0 = R_pose @ np.array([math.cos(a) * 9.8, math.sin(a) * 9.8, 0.0], dtype=np.float32)
        p1 = R_pose @ np.array([math.cos(a + 0.18) * 13.8, math.sin(a + 0.18) * 13.8, 1.6], dtype=np.float32)
        sc.sculpt_capsule((float(p0[0]), float(p0[1]), float(p0[2])), (float(p1[0]), float(p1[1]), float(p1[2])), 1.25, 0.45, M3, 5)
        sc.sculpt_ellipsoid((float(p1[0]), float(p1[1]), float(p1[2])), (1.6, 1.6, 1.6), M6 if k % 2 == 0 else M5, 6)


def build_proj_e8_neon_scythe(sc: ItemSculptBuilder, col: int) -> None:
    """Angled 3/4 spinning neon-magenta & mint-cyan cyber plasma crescent blade."""
    spin = col * 60.0
    R_pose = rot_x(28.0) @ rot_y(18.0) @ rot_z(spin)

    # Central dark-obsidian & pearl-silver cyber spinner hub
    sc.sculpt_ellipsoid((0.0, 0.0, 0.0), (5.0, 5.0, 3.2), M3, 1, local_rot=R_pose)
    sc.add_ring_torus((0.0, 0.0, 0.0), 6.0, 1.15, M1, 2, rot_mat=R_pose, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 0.0, 0.0), (3.2, 3.2, 3.6), M6, 3, rot_mat=R_pose, n_sides=6)

    # Twin opposing razor Neon-Magenta & Cyber Mint-Cyan spinning plasma scythe crescent blades!
    for side_ang in (0.0, math.pi):
        sc.add_ring_torus(
            (0.0, 0.0, 0.0), 13.4, 2.25, M5, 4,
            rot_mat=R_pose, arc_rad=math.pi * 0.74, start_rad=side_ang - 0.12, n_seg=16, n_sides=8,
        )
        sc.add_ring_torus(
            (0.0, 0.0, 0.0), 10.6, 1.35, M6, 5,
            rot_mat=R_pose, arc_rad=math.pi * 0.66, start_rad=side_ang - 0.04, n_seg=14, n_sides=6,
        )
        # Pearl-silver cyber blade claw strut anchoring crescent to hub
        p0 = R_pose @ np.array([math.cos(side_ang) * 5.2, math.sin(side_ang) * 5.2, 0.0], dtype=np.float32)
        p1 = R_pose @ np.array([math.cos(side_ang + 0.16) * 13.4, math.sin(side_ang + 0.16) * 13.4, 0.0], dtype=np.float32)
        sc.sculpt_capsule((float(p0[0]), float(p0[1]), float(p0[2])), (float(p1[0]), float(p1[1]), float(p1[2])), 1.65, 1.05, M1, 6)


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


def run_batch_02() -> None:
    t0 = time.perf_counter()
    print("[Batch 02] Baking S15 Tesla Archon Voltaris (12x24 of 112x112)...")
    s15_alb, s15_nrm, s15_emi = bake_single_boss_trio(
        "boss_s15_tesla_archon_voltaris",
        build_s15_voltaris,
        S15_PALETTES,
        S15_EMISSIVES,
        spec_mats={M2, M3, M4},
        frame_px=112,
        base_scale=1.36,
    )
    c15, h15, m15, fc15 = _measure_sheet_metrics(s15_alb, 12, 24, 112)
    print(f"  -> S15 baked in {time.perf_counter() - t0:.2f}s (clips={c15}, band0 height fill={h15:.1f}%, max-span fill={m15:.1f}%, front W/H={fc15})")
    assert c15 == 0, f"S15 clipped {c15} cells!"

    t1 = time.perf_counter()
    print("[Batch 02] Baking E8 Neon Cyber Mantis (12x24 of 112x112)...")
    e8_alb, e8_nrm, e8_emi = bake_single_boss_trio(
        "boss_e8_neon_cyber_mantis",
        build_e8_neon_mantis,
        E8_PALETTES,
        E8_EMISSIVES,
        spec_mats={M1, M2, M4},
        frame_px=112,
        base_scale=1.33,
    )
    c8, h8, m8, fc8 = _measure_sheet_metrics(e8_alb, 12, 24, 112)
    print(f"  -> E8 baked in {time.perf_counter() - t1:.2f}s (clips={c8}, band0 height fill={h8:.1f}%, max-span fill={m8:.1f}%, front W/H={fc8})")
    assert c8 == 0, f"E8 clipped {c8} cells!"

    print("[Batch 02] Baking bespoke projectiles (6x8 of 48x48) & bespoke sigils (128x128)...")
    p_s15 = bake_boss_projectile_trio(
        "vfx_boss_s15_tesla_orb",
        build_proj_s15_tesla_orb,
        S15_PALETTES,
        S15_EMISSIVES,
        spec_mats={M2, M3, M4},
    )
    p_e8 = bake_boss_projectile_trio(
        "vfx_boss_e8_neon_scythe",
        build_proj_e8_neon_scythe,
        E8_PALETTES,
        E8_EMISSIVES,
        spec_mats={M1, M2, M4},
    )
    cp15, _, _, _ = _measure_sheet_metrics(Image.open(p_s15).convert("RGBA"), 6, 8, 48)
    cp8, _, _, _ = _measure_sheet_metrics(Image.open(p_e8).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectiles verified: S15 clips={cp15}, E8 clips={cp8}")
    assert cp15 == 0 and cp8 == 0, f"Projectile border clip! S15={cp15}, E8={cp8}"

    sig_s15 = bake_boss_sigil_png(
        "sigil_s15.png",
        primary_rgb=(56, 232, 255),
        secondary_rgb=(255, 228, 92),
        n_points=6,
        gear_notches=12,
        sigil_style="tesla_coil",
    )
    sig_e8 = bake_boss_sigil_png(
        "sigil_e8.png",
        primary_rgb=(255, 56, 216),
        secondary_rgb=(56, 255, 216),
        n_points=8,
        gear_notches=8,
        sigil_style="mantis_prism",
    )

    board_p = render_boss_batch_turnaround_board(
        2,
        [
            ("boss_s15_tesla_archon_voltaris", "S15 Đại Pháp Sư Điện Từ Voltaris", 112, s15_alb, s15_nrm, s15_emi, p_s15, sig_s15),
            ("boss_e8_neon_cyber_mantis", "E8 Bọ Ngựa Cơ Khí Neon-Mantis", 112, e8_alb, e8_nrm, e8_emi, p_e8, sig_e8),
        ],
    )
    print(f"[Batch 02] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_02()
