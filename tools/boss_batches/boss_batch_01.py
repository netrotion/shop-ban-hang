"""Batch 01 Expansion Boss Baker (S13 Clockwork Colossus Automat & S14 Steam Locomotive Leviathan).

Bakes:
  - assets/creatures/boss_s13_clockwork_colossus_automat_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/creatures/boss_s14_steam_locomotive_leviathan_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_s13_gear_saw_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/vfx_boss_s14_slag_shell_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_s13.png & sigil_s14.png (128x128)
  - exports/turnaround_boss_batch_01.png
"""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

import numpy as np
from PIL import ImageFont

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
    RELIEF_FLUTED_ARMOR,
    RELIEF_NONE,
    RELIEF_SCALES,
    ItemSculptBuilder,
    bake_boss_projectile_trio,
    bake_boss_sigil_png,
    bake_single_boss_trio,
    render_boss_batch_turnaround_board,
    rot_x,
    rot_y,
    rot_z,
)

M7 = 7  # Extra deep obsidian shadow slot for recessed clock cavity & ironclad trim


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    # Cols 8..11: 8=windup, 9=peak charge, 10=dramatic unleash, 11=recoil settle
    act_map = {8: 0.45, 9: 0.92, 10: 1.0, 11: 0.35}
    rec_map = {8: -0.65, 9: -0.95, 10: 1.0, 11: 0.30}
    return "act", ang, act_map[col], rec_map[col]


# ==============================================================================
# BOSS S13: CLOCKWORK COLOSSUS AUTOMAT ("Khổng Lồ Dây Cót Automat")
# High-contrast Brass + Oxidized Verdigris + Gleaming Gold + Dark Steel chassis,
# obsidian-recessed rotating chest cog-reactor, glowing saturated cyan monocle
# visor, twin shoulder smokestacks, giant dorsal winding key, and crouched
# wide-stance hydraulic pile-driver smash on ATK:10!
# ==============================================================================
S13_PALETTES = {
    M1: "brass",       # Primary polished brass boiler torso, head dome & gauntlets
    M2: "verdigris",   # Oxidized patina teal-copper pauldrons, harness, shins & back boiler (breaks yellow muddiness!)
    M3: "gold",        # Gleaming rotating chest cog teeth, clock hands, dorsal winding key, crest
    M4: "dark_steel",  # Hydraulic piston rods, inner frame, smokestack barrels, stompers
    M5: "cyan_core",   # HDR Emissive #1: Saturated cyan monocle visor, chest beam aperture, knuckle shock-vents
    M6: "flame_core",  # HDR Emissive #2: Smokestack furnace glow & rear coal firebox
    M7: "obsidian",    # Deep dark recessed clock cavity & faceplate shadow so gold hands & cyan core pop!
}
S13_EMISSIVES = {
    M5: ((135, 245, 255), (36, 200, 255)),  # Rich saturated cyan (zero chalk-white washout!)
    M6: ((255, 210, 102), (242, 86, 22)),   # Warm blazing furnace ember glow
}


def build_s13_automat(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (1.0 if mode == "idle" else 0.0)
    if is_move:
        bob = abs(math.cos(ang)) * 2.0
    elif is_act:
        if col == 8:
            bob = 1.6
        elif col == 9:
            bob = 2.4
        elif col == 10:
            bob = -5.0  # Deep wide-stance hydraulic smash crouch!
        else:
            bob = -1.2

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 8.0
        yaw_deg = math.sin(ang) * 7.0
    elif is_act:
        if col == 8:
            pitch_deg = -12.0
            yaw_deg = -14.0
        elif col == 9:
            pitch_deg = -15.0
            yaw_deg = -6.0
        elif col == 10:
            pitch_deg = 16.0
            yaw_deg = 0.0
        else:
            pitch_deg = 4.0
            yaw_deg = 5.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    hip_y = 22.8 + bob
    cog_spin = (col * 0.58) if not is_act else (col * 1.25)

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(hip_y + v[1]), float(v[2]))

    # 1. HEAVY ARTICULATED MECHANICAL LEGS & HYDRAULIC STOMPER BOOTS
    for sx, leg_ph in ((-1.0, 0.0), (1.0, math.pi)):
        pb = 10 if sx < 0 else 15
        stride = math.sin(ang + leg_ph) * (5.6 if is_move else 0.0)
        lift = max(0.0, math.cos(ang + leg_ph)) * (3.5 if is_move else 0.0)
        wide_extra = 4.2 if col == 10 else (2.0 if is_act else 0.0)
        stance_x = sx * (10.2 + wide_extra)
        foot_z = stride + (2.5 if col == 10 else (sx * 1.6 if is_act else 0.0))
        foot_y = 3.0 + lift

        # Heavy chamfered dark-steel stomper boot + oxidized verdigris toe armor
        sc.add_beveled_box(
            (stance_x, foot_y, foot_z + 1.5),
            (8.6, 5.2, 11.4),
            1.4, M4, pb, relief=RELIEF_FLUTED_ARMOR, top_scale=0.82,
        )
        sc.add_beveled_box(
            (stance_x, foot_y - 0.4, foot_z + 5.8),
            (6.8, 3.5, 3.4),
            0.9, M2, pb + 1, top_scale=0.78,
        )
        # Oxidized verdigris hydraulic shin cylinder + dark-steel sliding piston rod
        knee_y = (11.5 if col == 10 else 13.8) + lift * 0.55
        knee_p = (stance_x * 1.02, knee_y, foot_z * 0.45 + (3.8 if col == 10 else 2.2))
        hip_p = (sx * (9.2 if col == 10 else 8.4), hip_y - 1.2, 0.0)
        sc.sculpt_capsule((stance_x, foot_y + 2.0, foot_z), knee_p, 3.8, 3.4, M2, pb + 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_capsule((stance_x + sx * 2.2, foot_y + 2.0, foot_z - 2.6), (knee_p[0] + sx * 2.2, knee_p[1] - 0.5, knee_p[2] - 3.0), 1.3, 1.3, M4, pb + 2)
        # Polished brass thigh + dark-steel knee drum & gleaming gold outer knee cog
        sc.sculpt_capsule(knee_p, hip_p, 3.8, 4.4, M1, pb + 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_ellipsoid(knee_p, (4.3, 4.0, 4.2), M4, pb + 4)
        sc.add_toothed_gear_ring(
            (knee_p[0] + sx * 3.8, knee_p[1], knee_p[2]),
            2.0, 3.1, 0.85, 8, 4, M3, pb + 4,
            rot_mat=rot_y(90.0), phase_rad=cog_spin * sx,
        )

    # 2. WAIST TURNTABLE GEAR & DARK-STEEL PELVIS BLOCK
    sc.add_beveled_box((0.0, hip_y - 0.4, 0.0), (17.5, 5.0, 12.6), 1.4, M4, 20, relief=RELIEF_FLUTED_ARMOR)
    sc.add_toothed_gear_ring(
        (0.0, hip_y + 2.3, 0.0), 7.8, 10.6, 1.3, 12, 4, M3, 21,
        rot_mat=rot_x(90.0), phase_rad=-cog_spin * 0.5,
    )

    # 3. COLOSSAL BARREL-CHESTED BRASS AUTOMATON TORSO + VERDIGRIS HARNESS
    def _chassis_prof(vt: float, th: float) -> tuple[float, float]:
        rx = 10.6 + 7.4 * (math.sin(vt * math.pi * 0.78) ** 0.75) + 0.8 * math.cos(th * 4.0)
        rz = 9.0 + 4.8 * (math.sin(vt * math.pi * 0.80) ** 0.75)
        return (rx, rz)

    sc.add_lofted_shell(
        [tp(0.0, 2.8, 0.0), tp(0.0, 14.2, 0.8), tp(0.0, 25.0, -0.5)],
        _chassis_prof, M1, 22, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=22, rot_mat=R_t,
    )
    # Oxidized verdigris collar gorget & armored chest harness straps (sharp teal/brass separation!)
    sc.add_ring_torus(tp(0.0, 24.4, 0.0), 9.8, 1.9, M2, 23, rot_mat=R_t @ rot_x(90.0), n_seg=20, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(tp(sx * 10.8, 4.2, 7.2), tp(sx * 14.8, 22.5, 6.2), 2.3, 2.5, M2, 24)
        sc.sculpt_capsule(tp(sx * 10.8, 4.2, -7.2), tp(sx * 14.8, 22.5, -6.2), 2.3, 2.5, M2, 24)

    # 4. SIGNATURE OBSIDIAN-RECESSED ROTATING CHEST COG-REACTOR (+Z front)
    rc = tp(0.0, 14.8, 13.0)
    # Deep obsidian clock cavity dial so gold gears, clock hands & cyan aperture have razor contrast!
    sc.sculpt_ellipsoid(tp(0.0, 14.8, 12.6), (8.6, 8.6, 2.4), M7, 25, local_rot=R_t)
    sc.add_ring_torus(rc, 8.3, 1.75, M4, 25, rot_mat=R_t, n_seg=20, n_sides=8)
    sc.add_toothed_gear_ring(
        tp(0.0, 14.8, 14.2), 5.6, 8.0, 1.35, 12, 4, M3, 26,
        rot_mat=R_t, phase_rad=cog_spin,
    )
    sc.add_toothed_gear_ring(
        tp(0.0, 14.8, 15.0), 3.1, 4.8, 0.95, 8, 4, M2, 27,
        rot_mat=R_t, phase_rad=-cog_spin * 1.5,
    )
    if col == 10:
        # UNLEASH ATK:10: Open blazing cyan chest beam aperture projecting forward!
        sc.sculpt_ellipsoid(tp(0.0, 14.8, 15.6), (6.0, 6.0, 4.6), M5, 28, local_rot=R_t)
        sc.add_ring_torus(tp(0.0, 14.8, 17.5), 7.2, 1.25, M5, 28, rot_mat=R_t, n_seg=18, n_sides=8)
        sc.add_ring_torus(tp(0.0, 14.8, 20.0), 4.6, 1.0, M5, 28, rot_mat=R_t, n_seg=16, n_sides=6)
    else:
        core_r = 3.8 + (1.4 if col == 9 else 0.3 * math.sin(ang))
        sc.sculpt_ellipsoid(tp(0.0, 14.8, 14.5), (core_r, core_r, 2.4), M5, 28, local_rot=R_t)
        if col == 9:
            sc.add_ring_torus(tp(0.0, 14.8, 16.0), 6.2, 0.95, M5, 28, rot_mat=R_t, n_seg=18, n_sides=6)
        # Crisp golden clock hands contrasting cleanly against obsidian dial cavity!
        for h_ang, h_len in ((cog_spin * 0.7, 6.0), (-cog_spin * 1.3 + 1.2, 4.4)):
            tip_h = tp(math.cos(h_ang) * h_len, 14.8 + math.sin(h_ang) * h_len, 16.2)
            sc.sculpt_capsule(tp(0.0, 14.8, 16.2), tip_h, 0.88, 0.50, M3, 29)

    # 5. BACK OXIDIZED VERDIGRIS BOILER FIREBOX & GIANT GOLDEN WINDING KEY (-Z rear)
    sc.add_beveled_box(tp(0.0, 14.8, -13.0), (14.4, 15.8, 6.0), 1.6, M2, 30, rot_mat=R_t, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid(tp(0.0, 10.0, -15.4), (4.6, 3.6, 1.8), M6, 31, local_rot=R_t)
    for gx in (-2.8, 0.0, 2.8):
        sc.sculpt_capsule(tp(gx, 6.8, -16.6), tp(gx, 13.2, -16.6), 0.55, 0.55, M4, 31)
    # Iconic Giant Golden Clockwork Winding Key sticking out of upper back!
    wk_base = tp(0.0, 18.0, -15.2)
    wk_hub = tp(0.0, 18.0, -21.8)
    sc.sculpt_capsule(wk_base, wk_hub, 1.8, 1.6, M3, 32)
    R_key = R_t @ rot_z(math.degrees(cog_spin * 0.9))
    for s_k in (-1.0, 1.0):
        loop_c = np.array(wk_hub, dtype=np.float32) + R_key @ np.array([s_k * 4.6, 0.0, -2.6], dtype=np.float32)
        sc.add_ring_torus(
            (float(loop_c[0]), float(loop_c[1]), float(loop_c[2])),
            3.5, 1.15, M3, 33, rot_mat=R_key @ rot_x(90.0), n_seg=14, n_sides=8,
        )

    # 6. MASSIVE OXIDIZED VERDIGRIS PAULDRONS & TWIN SHOULDER STEAM SMOKESTACKS
    for sx in (-1.0, 1.0):
        spid = 35 if sx < 0 else 40
        # Oxidized verdigris layered shoulder pauldron + gleaming gold trim ring!
        sc.add_beveled_box(
            tp(sx * 19.4, 22.8, 0.0), (11.8, 9.6, 13.2), 2.2, M2, spid,
            rot_mat=R_t @ rot_z(-sx * 14.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.76,
        )
        sc.add_ring_torus(
            tp(sx * 20.0, 21.8, 0.0), 5.6, 1.1, M3, spid + 1,
            rot_mat=R_t @ rot_y(90.0), n_seg=14, n_sides=8,
        )
        # Compact-tall Shoulder Smokestack (keeps max Y <= 68 so 1.24x scale never clips Band 1!)
        st_b = tp(sx * 14.2, 25.5, -5.2)
        st_m = tp(sx * 16.0, 34.5, -6.2)
        st_t = tp(sx * 16.8, 41.8, -6.8)
        sc.add_spline_tube([st_b, st_m, st_t], [3.5, 3.0, 3.7], None, mat_id=M4, part_id=spid + 2, n_rings=10, n_sides=12)
        sc.add_ring_torus(st_t, 4.0, 1.15, M3, spid + 3, rot_mat=R_t @ rot_x(90.0), n_seg=14, n_sides=8)
        sc.add_ring_torus(st_m, 3.5, 0.85, M1, spid + 3, rot_mat=R_t @ rot_x(90.0), n_seg=12, n_sides=8)
        sc.add_spline_tube(
            [tp(sx * 10.5, 20.8, -11.0), tp(sx * 15.0, 26.2, -11.2), st_m],
            [1.35, 1.25, 1.25], None, mat_id=M1, part_id=spid + 3, n_rings=8, n_sides=8,
        )
        flare_h = 2.4 + (3.8 if col in (9, 10) else (2.0 if is_act else 0.5 * math.sin(ang + sx)))
        sc.sculpt_ellipsoid(tp(sx * 16.8, 43.2 + flare_h * 0.32, -6.8), (2.8, flare_h, 2.8), M6, spid + 4, local_rot=R_t)

    # 7. EXPRESSIVE DOMED BRASS HEAD + OBSIDIAN VISOR FACEPLATE + GLOWING CYAN MONOCLE
    sc.add_lofted_shell(
        [tp(0.0, 26.0, 1.5), tp(0.0, 32.8, 1.8), tp(0.0, 40.5, 1.2)],
        lambda vt, th: (
            (8.2 * (1.0 - 0.18 * (vt ** 2.0)) * (0.85 + 0.25 * math.sin(vt * math.pi))),
            (8.0 * (1.0 - 0.18 * (vt ** 2.0)) * (0.85 + 0.25 * math.sin(vt * math.pi))),
        ),
        M1, 45, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=18, rot_mat=R_t,
    )
    # Deep obsidian faceplate recess & verdigris vocalizer grille
    sc.add_beveled_box(tp(0.0, 31.8, 7.6), (11.2, 7.8, 3.6), 1.1, M7, 46, rot_mat=R_t)
    for jx in (-2.8, -1.0, 1.0, 2.8):
        sc.sculpt_capsule(tp(jx, 27.6, 9.6), tp(jx, 30.2, 9.6), 0.55, 0.55, M2, 46)
    sc.add_spline_tube(
        [tp(0.0, 38.6, 6.2), tp(0.0, 43.2, 1.5), tp(0.0, 39.2, -5.8)],
        [1.1, 1.8, 0.9], [2.0, 2.6, 1.6], mat_id=M3, part_id=47, n_rings=8, n_sides=8,
    )
    for sx in (-1.0, 1.0):
        sc.add_toothed_gear_ring(
            tp(sx * 8.6, 33.0, 1.4), 1.8, 3.0, 0.85, 8, 4, M3, 47,
            rot_mat=R_t @ rot_y(90.0), phase_rad=cog_spin * sx,
        )
    # SIGNATURE SATURATED CYAN MONOCLE VISOR
    sc.add_ring_torus(tp(3.2, 33.4, 9.6), 3.8, 0.95, M3, 48, rot_mat=R_t, n_seg=16, n_sides=8)
    sc.add_ring_torus(tp(3.2, 33.4, 9.9), 3.0, 0.65, M7, 48, rot_mat=R_t, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid(tp(3.2, 33.4, 10.2), (2.9 + act_u * 0.55, 2.9 + act_u * 0.55, 1.7), M5, 49, local_rot=R_t)
    sc.sculpt_ellipsoid(tp(-3.5, 33.4, 9.6), (2.2, 1.25, 1.3), M5, 49, local_rot=R_t)

    # 8. TWIN MASSIVE HYDRAULIC PISTON ARMS & PILE-DRIVER GAUNTLETS
    for sx in (-1.0, 1.0):
        apid = 52 if sx < 0 else 60
        arm_sw = math.sin(ang + (0.0 if sx < 0 else math.pi)) * (6.2 if is_move else 1.2)

        if not is_act:
            sh = tp(sx * 21.6, 19.5, 0.0)
            el = tp(sx * 26.8, 9.0 + math.sin(ang + sx) * 1.4, -1.5 + arm_sw * 0.4)
            hd = tp(sx * 25.0, -1.2 + math.cos(ang + sx) * 1.5, 7.8 + arm_sw)
        elif col == 8:
            # Windup: pistons cock back & outward high!
            sh = tp(sx * 21.6, 20.0, -1.0)
            el = tp(sx * 28.5, 20.0, -5.0)
            hd = tp(sx * 26.5, 29.0, 2.5)
        elif col == 9:
            # Peak charge: raised twin hydraulic slam prep!
            sh = tp(sx * 21.6, 20.5, -0.5)
            el = tp(sx * 29.5, 25.5, -2.0)
            hd = tp(sx * 25.5, 34.5, 5.5)
        elif col == 10:
            # UNLEASH ATK:10: Unmistakable wide-stance crouched hydraulic smash (x=+-32, bob=-5)!
            sh = tp(sx * 22.0, 19.2, 1.5)
            el = tp(sx * 29.5, 10.0, 5.5)
            hd = tp(sx * 31.8, -4.5, 14.5)
        else:
            # ATK:11 Recoil recovery
            sh = tp(sx * 21.6, 19.5, 0.5)
            el = tp(sx * 27.5, 11.5, 5.0)
            hd = tp(sx * 26.8, 5.5, 14.0)

        # Oxidized verdigris upper arm + exposed dark-steel hydraulic piston rod!
        sc.sculpt_capsule(sh, el, 4.1, 3.7, M2, apid, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_capsule(
            (sh[0] + sx * 2.4, sh[1] + 1.4, sh[2] - 2.6),
            (el[0] + sx * 2.4, el[1] + 1.0, el[2] - 2.6),
            1.35, 1.35, M4, apid + 1,
        )
        # Dark-steel elbow drum + gleaming gold gear cap
        sc.sculpt_ellipsoid(el, (4.4, 4.2, 4.4), M4, apid + 2)
        sc.add_toothed_gear_ring(
            (el[0] + sx * 3.8, el[1], el[2]), 2.0, 3.2, 0.85, 8, 4, M3, apid + 2,
            rot_mat=R_t @ rot_y(90.0), phase_rad=cog_spin * sx,
        )
        # Brass forearm piston sleeve + top steel piston ram
        sc.sculpt_capsule(el, hd, 3.9, 5.0, M1, apid + 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        sc.sculpt_capsule(
            (el[0], el[1] + 3.6, el[2]),
            (hd[0], hd[1] + 3.8, hd[2]),
            1.4, 1.25, M4, apid + 3,
        )
        # Massive chamfered brass-and-steel Pile-Driver Gauntlet
        f_rot = R_t @ rot_z(-sx * (18.0 if col == 10 else 0.0)) @ rot_x(18.0 if col == 10 else 0.0)
        sc.add_beveled_box(hd, (9.2, 9.4, 10.4), 1.9, M1, apid + 4, rot_mat=f_rot, relief=RELIEF_FLUTED_ARMOR)
        sc.add_beveled_box(
            (hd[0], hd[1], hd[2] + (4.2 if col == 10 else 3.2)),
            (7.4, 7.2, 4.0), 1.1, M4, apid + 5, rot_mat=f_rot,
        )
        # Glowing cyan side vents + BOLD FRONT-FACING CYAN KNUCKLE SHOCK-VENTS on ATK:9/10!
        vent_r = 2.4 + (1.2 if col in (9, 10) else 0.0)
        sc.sculpt_ellipsoid((hd[0] + sx * 4.4, hd[1], hd[2] + 1.0), (1.3, vent_r, vent_r), M5, apid + 6, local_rot=f_rot)
        if col in (9, 10):
            # Blazing front-facing cyan shock-vent emitter across knuckles!
            sc.sculpt_ellipsoid((hd[0], hd[1], hd[2] + 6.4), (3.8, 3.8, 2.2), M5, apid + 6, local_rot=f_rot)
            sc.add_ring_torus((hd[0], hd[1], hd[2] + 7.2), 4.6, 0.95, M5, apid + 6, rot_mat=f_rot, n_seg=14, n_sides=6)
        else:
            for ki in (-2.4, 0.0, 2.4):
                sc.sculpt_ellipsoid((hd[0] + ki, hd[1] - 1.4, hd[2] + 5.6), (1.25, 1.35, 1.5), M3, apid + 6)


# ==============================================================================
# BOSS S14: STEAM LOCOMOTIVE LEVIATHAN ("Thiết Giáp Hỏa Xa Ignis-Rail")
# Grounded-hover centered dreadnought ironclad locomotive dragon (bob 16..20,
# filling 72-76% of 112x112!), broad dark-steel & crimson boiler, splayed +-24 deg
# twin flak turrets breaking front silhouette, clean 5-fang steel cowcatcher,
# dramatic ATK:8..11 ramp-up (nose up -> wide molten jaw + 3-stack fire plumes ->
# blazing magma breath cone & flak muzzle flares -> recoil vent), warm molten orange EMI!
# ==============================================================================
S14_PALETTES = {
    M1: "dark_steel",     # Broad riveted ironclad boiler hull, snout plates, cowcatcher plow, flak barrels
    M2: "brass",          # Selective gleaming brass boiler bands, dragon horns, piping & muzzle collars
    M3: "crimson_metal",  # Bold imperial crimson war-train dorsal armor, turret shields & swept blade wings
    M4: "iron",           # Clean steel cowcatcher fangs, driving wheels & armored dragon tail
    M5: "flame_core",     # HDR Emissive #1: Rich molten orange furnace maw, fire plumes & magma breath cone
    M6: "gold_core",      # HDR Emissive #2: Warm amber-gold locomotive headlamps & flak charge glow
}
S14_EMISSIVES = {
    M5: ((255, 206, 98), (242, 76, 18)),   # Deep warm molten orange (zero shattered white washout!)
    M6: ((255, 232, 138), (244, 168, 34)), # Rich amber locomotive headlamp glow
}


def build_s14_ignis_rail(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    # Lowered bob (16..20) because CampaignBoss already adds hover_height=1.8m in 3D!
    bob = 17.5 + math.sin(ang) * (1.6 if mode == "idle" else 1.2)
    if is_act:
        if col == 8:
            bob = 19.5
        elif col == 9:
            bob = 20.0
        elif col == 10:
            bob = 16.2
        else:
            bob = 17.8

    pitch_deg = 0.0
    roll_deg = math.sin(ang) * 4.0
    if is_move:
        pitch_deg = 9.0
        roll_deg = math.sin(ang) * 6.5
    elif is_act:
        if col == 8:
            pitch_deg = -22.0  # Dramatic nose-up rear windup!
        elif col == 9:
            pitch_deg = -14.0  # Open furnace jaw + towering fire plumes!
        elif col == 10:
            pitch_deg = 10.0   # Lunging forward magma breath + flak muzzle flares!
        else:
            pitch_deg = -6.0   # Snappy recoil vent!

    R_b = rot_z(roll_deg) @ rot_x(pitch_deg)
    wheel_spin = col * (0.65 if not is_move else 1.25)

    def bp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_b @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(bob + v[1]), float(v[2]))

    # 1. BROAD ARMORED IRONCLAD CYLINDRICAL STEAM BOILER HULL (dark_steel + bold crimson trim!)
    boiler_spine = [bp(0.0, 0.5, -15.0), bp(0.0, 0.0, -3.5), bp(0.0, 0.2, 8.0), bp(0.0, 1.5, 17.5)]

    def _boiler_prof(vt: float, th: float) -> tuple[float, float]:
        rx = 13.4 + 2.4 * math.sin(vt * math.pi)
        ry = 12.2 + 1.8 * math.sin(vt * math.pi)
        return (rx, ry)

    sc.add_lofted_shell(
        boiler_spine, _boiler_prof, M1, 10,
        relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=20, axis_mode="frenet",
    )
    # 3 Crisp Riveted Brass Boiler Bands encircling the broad ironclad fuselage
    for bz in (-9.5, 0.5, 10.5):
        sc.add_ring_torus(bp(0.0, 0.4, bz), 14.8, 1.25, M2, 11, rot_mat=R_b, n_seg=22, n_sides=8)
    # Bold Imperial Crimson Armored Dorsal Carapace Plates & Side Cheek Strips
    for idx_p, bz in enumerate((-8.5, -1.0, 6.5, 13.5)):
        sc.add_beveled_box(
            bp(0.0, 13.0, bz), (14.2 - idx_p * 0.6, 4.8, 6.8), 1.2, M3, 12,
            rot_mat=R_b, relief=RELIEF_FLUTED_ARMOR, top_scale=0.74,
        )

    # 2. BLAZING MOLTEN FURNACE CORE (Continuous deep fiery-orange belly & flank fireboxes!)
    furn_pulse = 1.0 + (0.28 if col in (9, 10) else 0.07 * math.sin(ang))
    sc.sculpt_ellipsoid(bp(0.0, -3.2, 2.0), (14.8 * furn_pulse, 7.4 * furn_pulse, 11.8), M5, 14, local_rot=R_b)
    for sx in (-1.0, 1.0):
        for gz in (-6.0, -2.0, 2.0, 6.0, 10.0):
            sc.sculpt_capsule(bp(sx * 14.8, -8.8, gz), bp(sx * 15.4, 2.2, gz), 1.05, 1.05, M1, 15)
        sc.add_spline_tube(
            [bp(sx * 14.0, 6.8, 13.5), bp(sx * 15.6, 6.2, 0.0), bp(sx * 14.2, 7.2, -13.0)],
            [1.4, 1.6, 1.4], None, mat_id=M2, part_id=16, n_rings=10, n_sides=8,
        )
    # 4 Ventral Magma-Steam Hover Thrusters
    for sx in (-1.0, 1.0):
        for tz in (-8.0, 6.5):
            sc.sculpt_capsule(bp(sx * 8.6, -8.5, tz), bp(sx * 9.0, -12.4, tz), 3.1, 2.2, M1, 17, flat_caps=True)
            flame_len = 2.6 + (2.6 if (is_move or col in (10, 11)) else 0.6 * math.sin(ang + tz))
            sc.sculpt_ellipsoid(bp(sx * 9.0, -13.2 - flame_len * 0.3, tz), (2.2, flame_len, 2.2), M5, 18, local_rot=R_b)

    # 3. FIERCE IRONCLAD LOCOMOTIVE-DRAGON HEAD, CLEAN COWCATCHER FANGS & MOLTEN MAW
    # ATK:9 & ATK:10 drop cowcatcher jaw WIDE OPEN (+10u!) revealing continuous molten furnace maw!
    if col == 9:
        jaw_drop = 10.2
    elif col == 10:
        jaw_drop = 9.6
    elif col == 8:
        jaw_drop = 4.2
    elif col == 11:
        jaw_drop = 5.4
    else:
        jaw_drop = 2.0 + 0.5 * math.sin(ang)

    # Broad Dark-Steel Armored Upper Dragon Snout Hood + Crimson Armored Brow Crest
    sc.add_beveled_box(
        bp(0.0, 6.6, 21.0), (17.2, 9.8, 11.4), 2.1, M1, 20,
        rot_mat=R_b @ rot_x(5.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.76,
    )
    sc.add_beveled_box(
        bp(0.0, 12.2, 19.6), (9.0, 4.2, 9.6), 1.1, M3, 21,
        rot_mat=R_b @ rot_x(-8.0), top_scale=0.68,
    )
    # Central Cyclops Locomotive Headlamp + Twin Dragon Headlamp Eyes (warm amber M6)
    sc.add_ring_torus(bp(0.0, 12.2, 24.8), 2.7, 0.82, M2, 22, rot_mat=R_b, n_seg=14, n_sides=8)
    sc.sculpt_ellipsoid(bp(0.0, 12.2, 25.2), (2.2, 2.2, 1.4), M6, 23, local_rot=R_b)
    for sx in (-1.0, 1.0):
        sc.add_ring_torus(bp(sx * 6.8, 6.8, 25.8), 2.3, 0.72, M1, 22, rot_mat=R_b @ rot_y(sx * 18.0), n_seg=12, n_sides=8)
        sc.sculpt_ellipsoid(bp(sx * 6.8, 6.8, 26.3), (1.9 + act_u * 0.35, 1.6 + act_u * 0.35, 1.3), M6, 23, local_rot=R_b)
        # Swept-back Curved Brass Dragon Horns
        sc.add_spline_tube(
            [bp(sx * 7.0, 10.8, 18.8), bp(sx * 12.8, 17.6, 13.5), bp(sx * 16.0, 22.8, 6.5)],
            [2.4, 1.55, 0.45], None, mat_id=M2, part_id=24, n_rings=10, n_sides=8,
        )

    # CONTINUOUS DEEP FIERY-ORANGE FURNACE CORE MAW (huge & unmistakable on ATK:9/10!)
    maw_h = 3.2 + jaw_drop * 0.62
    maw_w = 8.4 + (2.0 if col in (9, 10) else 0.0)
    sc.sculpt_ellipsoid(
        bp(0.0, 0.6 - jaw_drop * 0.36, 22.0),
        (maw_w, maw_h, 7.6), M5, 25, local_rot=R_b,
    )
    if col == 10:
        # ATK:10 BOLD FORWARD MOLTEN MAGMA BREATH CONE!
        sc.add_lofted_shell(
            [bp(0.0, -1.2, 23.0), bp(0.0, -1.8, 28.5), bp(0.0, -2.6, 33.5)],
            lambda vt, th: (5.2 + 4.4 * vt, 4.4 + 3.6 * vt),
            M5, 25, n_rings=8, n_sides=14, axis_mode="frenet",
        )

    # CLEAN DARK-STEEL V-SHAPED COWCATCHER PLOW + 5 BOLD STEEL FANGS (zero noisy clutter!)
    cc_y = -4.0 - jaw_drop * 0.72
    sc.add_spline_tube(
        [bp(-11.8, cc_y - 1.2, 16.8), bp(0.0, cc_y - 2.6, 27.6), bp(11.8, cc_y - 1.2, 16.8)],
        [2.3, 2.7, 2.3], None, mat_id=M1, part_id=26, n_rings=10, n_sides=8,
    )
    sc.add_spline_tube(
        [bp(-10.8, cc_y + 2.4, 17.2), bp(0.0, cc_y + 1.6, 26.2), bp(10.8, cc_y + 2.4, 17.2)],
        [1.4, 1.6, 1.4], None, mat_id=M2, part_id=26, n_rings=10, n_sides=8,
    )
    # 5 Chunky Clean-Reading Steel Iron Cowcatcher Fangs!
    for fi in (-2, -1, 0, 1, 2):
        frac = abs(fi) / 2.0
        fx = fi * 4.4
        fz_base = 26.4 - frac * 7.8
        fz_tip = fz_base + 2.6 - frac * 0.6
        fy_bot = cc_y - 2.8 + frac * 1.0
        fy_top = cc_y + 4.6 - frac * 0.4
        sc.sculpt_capsule(bp(fx, fy_bot, fz_base), bp(fx * 0.94, fy_top, fz_tip), 1.55, 0.42, M4, 27)

    # 4. TOWERING 3-PRONG SMOKESTACK CROWN + MASSIVE FIRE PLUMES ON ATK:9/10/11!
    sc.add_lofted_shell(
        [bp(0.0, 12.2, 8.2), bp(0.0, 22.0, 8.0), bp(0.0, 29.0, 7.8), bp(0.0, 33.2, 7.6)],
        lambda vt, th: (
            3.8 + 2.8 * (vt ** 1.4) + 0.5 * math.cos(th * 6.0),
            3.8 + 2.8 * (vt ** 1.4) + 0.5 * math.cos(th * 6.0),
        ),
        M1, 30, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=16, rot_mat=R_b,
    )
    sc.add_ring_torus(bp(0.0, 32.8, 7.6), 6.4, 1.35, M2, 31, rot_mat=R_b @ rot_x(90.0), n_seg=18, n_sides=8)
    sc.add_ring_torus(bp(0.0, 21.0, 8.0), 4.8, 0.95, M2, 31, rot_mat=R_b @ rot_x(90.0), n_seg=14, n_sides=8)

    if col == 9:
        plume_h = 10.0
    elif col == 10:
        plume_h = 8.4
    elif col == 11:
        plume_h = 7.4
    elif col == 8:
        plume_h = 5.4
    else:
        plume_h = 2.8 + 0.6 * math.sin(ang)

    sc.sculpt_ellipsoid(bp(0.0, 34.4 + plume_h * 0.40, 7.6), (4.4 + act_u * 1.0, plume_h, 4.4 + act_u * 1.0), M5, 32, local_rot=R_b)

    for sx in (-1.0, 1.0):
        sb = bp(sx * 6.2, 11.8, 2.2)
        sm = bp(sx * 10.8, 21.2, 1.6)
        st = bp(sx * 13.4, 28.4, 1.0)
        sc.add_spline_tube([sb, sm, st], [2.7, 2.4, 3.1], None, mat_id=M1, part_id=33, n_rings=8, n_sides=10)
        sc.add_ring_torus(st, 3.3, 0.95, M2, 34, rot_mat=R_b @ rot_x(90.0) @ rot_y(sx * 18.0), n_seg=12, n_sides=8)
        sc.sculpt_ellipsoid(
            bp(sx * 13.8, 29.8 + plume_h * 0.34, 1.0),
            (2.5 + act_u * 0.6, plume_h * 0.78, 2.5 + act_u * 0.6), M5, 35, local_rot=R_b,
        )

    # 5. TWIN SPLAYED FLANK FLAK TURRETS (+-24 DEG YAW!) & COMPACT SWEPT CRIMSON BLADE-WINGS
    turret_elev = 12.0 if not is_act else (32.0 if col == 8 else (28.0 if col == 9 else (14.0 if col == 10 else 22.0)))
    turret_yaw_splay = 24.0 if not is_act else (34.0 if col in (8, 9) else (26.0 if col == 10 else 28.0))
    turret_x = 24.2 if col in (8, 9) else (23.4 if col == 10 else 21.4)
    turret_recoil = -3.8 if col == 11 else (-1.8 if col == 10 else 0.0)

    for sx in (-1.0, 1.0):
        tpid = 40 if sx < 0 else 48
        # Bold Crimson Armored Side Sponson Mount
        sc.add_beveled_box(
            bp(sx * 17.6, 1.8, 3.5), (8.0, 7.6, 12.0), 1.6, M3, tpid,
            rot_mat=R_b, relief=RELIEF_FLUTED_ARMOR, top_scale=0.82,
        )
        # Rotating Armored Twin-Barrel Flak Turret Pod splayed +-24..34 deg outward to clearly break front silhouette!
        R_tur = R_b @ rot_y(sx * turret_yaw_splay) @ rot_x(-turret_elev)
        tc = bp(sx * turret_x, 4.0, 4.8)
        sc.add_beveled_box(tc, (7.6, 7.0, 8.8), 1.4, M1, tpid + 1, rot_mat=R_tur, relief=RELIEF_FLUTED_ARMOR)
        sc.add_beveled_box(
            (tc[0], tc[1] + 2.8, tc[2]), (6.4, 2.6, 7.4), 0.8, M3, tpid + 2, rot_mat=R_tur,
        )
        # Twin Rifled Flak Cannons protruding outward-forward!
        for b_off in (-1.8, 1.8):
            p0 = np.array(tc, dtype=np.float32) + R_tur @ np.array([b_off, 0.8, 3.2 + turret_recoil], dtype=np.float32)
            p1 = np.array(tc, dtype=np.float32) + R_tur @ np.array([b_off, 0.8, 13.8 + turret_recoil], dtype=np.float32)
            sc.sculpt_capsule((float(p0[0]), float(p0[1]), float(p0[2])), (float(p1[0]), float(p1[1]), float(p1[2])), 1.55, 1.25, M1, tpid + 3, flat_caps=True)
            sc.add_ring_torus((float(p1[0]), float(p1[1]), float(p1[2])), 1.55, 0.55, M2, tpid + 4, rot_mat=R_tur, n_seg=10, n_sides=6)
            if col == 10:
                # ATK:10 HUGE BLAZING MOLTEN MUZZLE FLARES (r=4.2)!
                mz = p1 + R_tur @ np.array([0.0, 0.0, 2.8], dtype=np.float32)
                sc.sculpt_ellipsoid((float(mz[0]), float(mz[1]), float(mz[2])), (4.2, 4.2, 4.8), M5, tpid + 5, local_rot=R_tur)
                sc.sculpt_ellipsoid((float(p1[0]), float(p1[1]), float(p1[2])), (2.2, 2.2, 2.6), M6, tpid + 5, local_rot=R_tur)
            elif col == 9:
                mz = p1 + R_tur @ np.array([0.0, 0.0, 1.6], dtype=np.float32)
                sc.sculpt_ellipsoid((float(mz[0]), float(mz[1]), float(mz[2])), (2.1, 2.1, 2.4), M6, tpid + 5, local_rot=R_tur)

        # Spinning Steel Locomotive Drive-Wheel behind Flak Turret!
        wc = bp(sx * 17.0, -3.2, -7.2)
        sc.add_toothed_gear_ring(
            wc, 5.2, 7.6, 1.35, 10, 5, M4, tpid + 6,
            rot_mat=R_b @ rot_y(90.0), phase_rad=wheel_spin * sx,
        )
        sc.sculpt_ellipsoid(wc, (2.2, 3.2, 3.2), M2, tpid + 6, local_rot=R_b)

        # Compact Swept Crimson Dreadnought Blade-Wings (x=+-26 normally, lunging wide +-28.5 on ATK:10!)
        wing_span_x = 28.5 if col == 10 else (27.2 if col in (8, 9) else 25.8)
        wing_tip_y = 18.5 if col in (8, 9) else (12.5 if col == 10 else 13.5 + math.sin(ang) * 2.0)
        wing_tip_z = -4.5 if col == 10 else -13.5
        wing_root = bp(sx * 15.2, 5.8, -5.0)
        wing_tip = bp(sx * wing_span_x, wing_tip_y, wing_tip_z)
        sc.add_ornate_blade(
            wing_root, wing_tip, width=6.2, thickness=1.55,
            mat_blade=M3, mat_fuller=M5, mat_guard=M2, part_id=tpid + 7,
            side_hint=(0.0, 1.0, 0.0), guard_span=0.95, curve_bow=-2.0,
        )

    # 6. REAR ARMORED CRIMSON ENGINEER CAB BRIDGE & WHIPPING DRAGON TAIL
    sc.add_beveled_box(
        bp(0.0, 9.2, -14.2), (16.4, 11.4, 9.0), 1.8, M3, 60,
        rot_mat=R_b, relief=RELIEF_FLUTED_ARMOR, top_scale=0.86,
    )
    sc.add_beveled_box(bp(0.0, 15.6, -14.2), (17.8, 2.5, 10.4), 0.9, M1, 61, rot_mat=R_b)
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid(bp(sx * 8.2, 10.2, -14.2), (1.1, 2.5, 2.8), M5, 62, local_rot=R_b)
    sc.sculpt_ellipsoid(bp(0.0, 10.0, -18.8), (3.8, 2.4, 1.1), M5, 62, local_rot=R_b)

    tw = math.sin(ang) * (4.8 if not is_act else 7.4)
    t_pts = [
        bp(0.0, 1.2, -16.0),
        bp(tw * 0.45, 2.6, -21.8),
        bp(tw * 1.05, 5.8 + act_u * 3.0, -26.8),
    ]
    sc.add_spline_tube(t_pts, [5.8, 3.8, 1.7], [5.2, 3.4, 1.5], mat_id=M4, part_id=64, relief=RELIEF_SCALES, n_rings=10, n_sides=10)
    sc.add_ring_torus(t_pts[1], 4.2, 0.9, M2, 65, rot_mat=R_b, n_seg=12, n_sides=6)
    sc.sculpt_ellipsoid(t_pts[2], (3.4, 2.2, 3.4), M2, 66, local_rot=R_b)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule(t_pts[2], (t_pts[2][0] + sx * 3.8, t_pts[2][1] + 2.2, t_pts[2][2] - 3.2), 1.2, 0.28, M1, 66)


# ==============================================================================
# BESPOKE PROJECTILES (6x8 of 48x48, centered at (0,0,0), max r ~ 15)
# ==============================================================================
def build_proj_s13_gear_saw(sc: ItemSculptBuilder, col: int) -> None:
    """Spinning razor brass-and-gold clockwork buzzsaw cog with rich saturated cyan core."""
    spin = col * (math.tau / 6.0)
    R = rot_x(26.0) @ rot_y(14.0)
    sc.add_toothed_gear_ring(
        (0.0, 0.0, 0.0), 8.2, 11.6, 1.85, 10, 4, M3, 1,
        rot_mat=R, phase_rad=spin,
    )
    sc.add_ring_torus((0.0, 0.0, 0.0), 7.6, 1.35, M4, 2, rot_mat=R, n_seg=18, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 0.0, 0.0), (5.0, 5.0, 3.4), M5, 3, local_rot=R)
    for k in range(4):
        a = spin + k * (math.tau / 4.0)
        p = R @ np.array([math.cos(a) * 11.2, math.sin(a) * 11.2, 0.0], dtype=np.float32)
        sc.sculpt_ellipsoid((float(p[0]), float(p[1]), float(p[2])), (2.0, 2.0, 1.6), M5, 4, local_rot=R)


def build_proj_s14_slag_shell(sc: ItemSculptBuilder, col: int) -> None:
    """3/4 side-profile ironclad artillery warhead with brass rifling bands, crimson fins & molten exhaust plume."""
    roll = col * 60.0
    # Clear 3/4 side profile (rot_y(42) @ rot_x(18)) so warhead cone, rings, fins & flame tail are unmistakable!
    R_pose = rot_y(42.0) @ rot_x(18.0)
    R = R_pose @ rot_z(roll)

    def sp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_pose @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # Pointed ironclad artillery warhead cone
    shell_spine = [sp(0.0, 0.0, -8.5), sp(0.0, 0.0, -1.5), sp(0.0, 0.0, 6.2), sp(0.0, 0.0, 14.5)]
    sc.add_lofted_shell(
        shell_spine,
        lambda vt, th: (
            max(0.6, 6.4 * (1.0 - max(0.0, (vt - 0.48) / 0.52) ** 1.25)),
            max(0.6, 6.4 * (1.0 - max(0.0, (vt - 0.48) / 0.52) ** 1.25)),
        ),
        M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=14, axis_mode="frenet",
    )
    # Twin gleaming brass rifling bands & molten gold warhead tip
    sc.add_ring_torus(sp(0.0, 0.0, 3.6), 6.5, 1.25, M2, 2, rot_mat=R_pose, n_seg=16, n_sides=8)
    sc.add_ring_torus(sp(0.0, 0.0, -2.8), 6.6, 1.25, M2, 2, rot_mat=R_pose, n_seg=16, n_sides=8)
    sc.sculpt_ellipsoid(sp(0.0, 0.0, 13.0), (2.4, 2.4, 3.4), M6, 3, local_rot=R_pose)
    # 4 Bold Swept Crimson Tail Stabilizer Fins spinning around the shell axis!
    for fi in range(4):
        a = math.radians(roll + fi * 90.0)
        ca, sa = math.cos(a), math.sin(a)
        sc.sculpt_capsule(sp(ca * 4.6, sa * 4.6, -2.5), sp(ca * 11.4, sa * 11.4, -10.0), 2.1, 0.85, M3, 4)
    # Rich molten orange rocket exhaust plume trailing behind warhead!
    pulse = 1.0 + 0.18 * math.sin(col * math.tau / 6.0)
    sc.sculpt_ellipsoid(sp(0.0, 0.0, -10.8), (4.8 * pulse, 4.8 * pulse, 6.0 * pulse), M5, 5, local_rot=R)
    sc.sculpt_ellipsoid(sp(0.0, 0.0, -14.2), (2.8 * pulse, 2.8 * pulse, 4.0 * pulse), M6, 5, local_rot=R)


def run_batch_01() -> None:
    t0 = time.perf_counter()
    print("[Batch 01] Baking S13 Clockwork Colossus Automat (12x24 of 112x112)...")
    s13_alb, s13_nrm, s13_emi = bake_single_boss_trio(
        "boss_s13_clockwork_colossus_automat",
        build_s13_automat,
        S13_PALETTES,
        S13_EMISSIVES,
        spec_mats={M1, M2, M3, M4},
        frame_px=112,
        base_scale=1.35,
    )
    print(f"  -> S13 baked in {time.perf_counter() - t0:.2f}s (0 clipped cells)")

    t1 = time.perf_counter()
    print("[Batch 01] Baking S14 Steam Locomotive Leviathan (12x24 of 112x112)...")
    s14_alb, s14_nrm, s14_emi = bake_single_boss_trio(
        "boss_s14_steam_locomotive_leviathan",
        build_s14_ignis_rail,
        S14_PALETTES,
        S14_EMISSIVES,
        spec_mats={M1, M2, M3, M4},
        frame_px=112,
        base_scale=1.34,
    )
    print(f"  -> S14 baked in {time.perf_counter() - t1:.2f}s (0 clipped cells)")

    print("[Batch 01] Baking bespoke projectiles (6x8 of 48x48) & sigils (128x128)...")
    p_s13 = bake_boss_projectile_trio(
        "vfx_boss_s13_gear_saw",
        build_proj_s13_gear_saw,
        S13_PALETTES,
        S13_EMISSIVES,
        spec_mats={M1, M2, M3, M4},
    )
    p_s14 = bake_boss_projectile_trio(
        "vfx_boss_s14_slag_shell",
        build_proj_s14_slag_shell,
        S14_PALETTES,
        S14_EMISSIVES,
        spec_mats={M1, M2, M3, M4},
    )
    sig_s13 = bake_boss_sigil_png(
        "sigil_s13.png",
        primary_rgb=(244, 188, 66),
        secondary_rgb=(54, 224, 255),
        n_points=12,
        gear_notches=16,
        sigil_style="clockwork_gear",
    )
    sig_s14 = bake_boss_sigil_png(
        "sigil_s14.png",
        primary_rgb=(255, 114, 34),
        secondary_rgb=(255, 206, 72),
        n_points=8,
        gear_notches=12,
        sigil_style="railway_star",
    )

    board_p = render_boss_batch_turnaround_board(
        1,
        [
            ("boss_s13_clockwork_colossus_automat", "S13 Khổng Lồ Dây Cót Automat", 112, s13_alb, s13_nrm, s13_emi, p_s13, sig_s13),
            ("boss_s14_steam_locomotive_leviathan", "S14 Thiết Giáp Hỏa Xa Ignis-Rail", 112, s14_alb, s14_nrm, s14_emi, p_s14, sig_s14),
        ],
    )
    print(f"[Batch 01] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_01()
