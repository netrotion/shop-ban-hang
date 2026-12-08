"""Batch 06 Expansion Boss Baker (S19 Abyssal Kraken Charybdis).

Bakes:
  - assets/creatures/boss_s19_abyssal_kraken_charybdis_{albedo,normal,emissive}.png (12x24 of 112x112)
  - assets/vfx/boss_skills/vfx_boss_s19_maelstrom_harpoon_{albedo,normal,emissive}.png (6x8 of 48x48)
  - assets/vfx/boss_skills/sigil_s19.png (128x128, abyssal_kraken_sigil)
  - exports/turnaround_boss_batch_06.png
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
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_NONE,
    RELIEF_SCALES,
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

M7 = 7  # Gleaming dark obsidian kraken beak, recessed eye sockets & pressurized ink siphon vents
M8 = 8  # Deep bioluminescent sea-teal highlight ridge & fin accent blending into indigo mantle


def _anim_factors(col: int, phase: float) -> tuple[str, float, float, float]:
    """Return (mode, ang, act_u, recoil_u) for 12-col boss animation sheet."""
    ang = phase * math.tau
    if col < 4:
        return "idle", ang, 0.0, 0.0
    if col < 8:
        return "move", ang, 0.0, 0.0
    act_map = {8: 0.48, 9: 0.92, 10: 1.0, 11: 0.36}
    rec_map = {8: -0.65, 9: -0.95, 10: 1.0, 11: 0.30}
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
    """Verify the exact locked eff_scale used by bake_single_boss_trio and count any per-cell shrinks (must be 0!)."""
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
# BOSS S19: ABYSSAL KRAKEN CHARYBDIS ("Bạch Tuộc Vực Thẳm Charybdis")
# Colossal abyssal deep-sea Kraken clad in salvaged brass bathysphere armor
# plates & glowing bioluminescent teal-indigo mantle! Bulbous crowned
# squid-mantle dome topped with a spiked tarnished-brass Sunken Ship Crown and
# glowing bioluminescent cyan & coral-magenta stripes, massive fierce
# golden-magenta abyssal predator eyes recessed under armored brow ridges,
# gleaming obsidian-gold kraken beak, blazing central coral-magenta chest
# sonar-core, and 8 thick curling armored tentacles studded with glowing cyan
# sucker-nodes & golden anchor-barbs!
# ==============================================================================
S19_PALETTES = {
    M1: "chrono_navy",   # Rich deep abyssal indigo-blue mantle dome & thick dorsal tentacle hides (high contrast vs brass & cyan!)
    M2: "brass",         # Salvaged tarnished-brass bathysphere armor plates, porthole collar, brow ridges, ship crown & tentacle cuffs
    M3: "verdigris",     # Deep sea-teal cephalopod underbelly, lateral swimming fins & patina-weathered diving-bell collar
    M4: "solar_gold",    # Gleaming golden anchor-barbs, gilded crown spikes, beak trim, porthole bolts & predator eye bezels
    M5: "cyan_core",     # HDR Emissive #1: Abyssal electric cyan stripes, tentacle sucker-nodes, maelstrom orb, wave & siphon plumes
    M6: "magenta_core",  # HDR Emissive #2: Bioluminescent coral-magenta eyes, stripes, central chest sonar-core, beak maw & shock arc
    M7: "obsidian",      # Gleaming obsidian kraken beak jaws, recessed armored brow eye-sockets & pressurized ink siphon nozzles
    M8: "soul_teal",     # Bioluminescent deep-sea teal crown/fin crest transition plates enriching the teal-indigo kraken mantle
}
S19_EMISSIVES = {
    M5: ((56, 232, 255), (14, 178, 238)),   # Saturated abyssal electric cyan (NO white washout!)
    M6: ((255, 86, 172), (218, 28, 122)),   # Saturated bioluminescent coral-magenta (NO white washout!)
}


def _add_kraken_tentacle(
    sc: ItemSculptBuilder,
    pts: list[tuple[float, float, float]],
    radii: list[float],
    sucker_dir_hint: tuple[float, float, float],
    part_base: int,
    cuff_u: tuple[float, ...] = (0.24, 0.56),
    n_suckers: int = 5,
    add_anchor_tip: bool = True,
    sucker_scale: float = 1.0,
) -> tuple[float, float, float]:
    """Sculpt a thick curling armored kraken tentacle with brass bathysphere cuffs, glowing cyan suckers & golden anchor-barbs!"""
    # Primary thick muscular deep-indigo cephalopod tentacle shaft
    sc.add_spline_tube(
        pts, radii, [r * 0.90 for r in radii],
        mat_id=M1, part_id=part_base, relief=RELIEF_SCALES, n_rings=14, n_sides=10,
    )

    P, T, N, B, _ = eval_catmull_rom(pts, 18)
    s_hint = np.asarray(sucker_dir_hint, dtype=np.float32)
    s_hint = s_hint / max(1e-5, float(np.linalg.norm(s_hint)))

    def _r_at(u: float) -> float:
        idx_f = u * (len(radii) - 1)
        i0 = min(len(radii) - 2, max(0, int(idx_f)))
        frac = idx_f - i0
        return radii[i0] * (1.0 - frac) + radii[i0 + 1] * frac

    def _frame_at(u: float) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, float]:
        ki = min(len(P) - 1, max(0, int(round(u * (len(P) - 1)))))
        pk = P[ki]
        tk = T[ki]
        tk = tk / max(1e-5, float(np.linalg.norm(tk)))
        sv = s_hint - tk * float(np.dot(s_hint, tk))
        if float(np.linalg.norm(sv)) < 1e-4:
            sv = N[ki]
        else:
            sv = sv / float(np.linalg.norm(sv))
        side_v = np.cross(tk, sv)
        side_v = side_v / max(1e-5, float(np.linalg.norm(side_v)))
        return pk, tk, sv, side_v, _r_at(u)

    # Bioluminescent sea-teal underbelly strip along ventral inner face
    vent_pts = []
    vent_r = []
    for ki in range(0, len(P), 2):
        u = ki / float(len(P) - 1)
        pk, _, sv, _, rk = _frame_at(u)
        vp = pk + sv * (rk * 0.54)
        vent_pts.append((float(vp[0]), float(vp[1]), float(vp[2])))
        vent_r.append(max(0.42, rk * 0.64))
    sc.add_spline_tube(vent_pts, vent_r, None, mat_id=M3, part_id=part_base + 1, n_rings=10, n_sides=6)

    # Salvaged Tarnished-Brass Bathysphere Armor Cuff-Rings clamping around tentacle!
    for cu in cuff_u:
        pk, tk, sv, side_v, rk = _frame_at(cu)
        R_c = np.column_stack([side_v, sv, tk]).astype(np.float32)
        sc.add_ring_torus(
            tuple(pk), rk * 1.08, max(0.54, rk * 0.30), M2, part_base + 2,
            rot_mat=R_c, n_seg=14, n_sides=6, relief=RELIEF_FLUTED_ARMOR,
        )
        # Sharp golden anchor-barb spur jutting off outer dorsal cuff side!
        barb_p = pk - sv * (rk * 0.85)
        barb_d = (-sv * 0.76 + tk * 0.65)
        sc.add_crystal_prism(tuple(barb_p), tuple(barb_d), max(2.5, rk * 1.48), max(0.55, rk * 0.35), M4, part_base + 3, n_sides=4)

    # Bold Glowing Electric-Cyan Bioluminescent Sucker-Nodes studded along ventral tentacle curve!
    for si in range(n_suckers):
        su = 0.16 + 0.72 * (si / max(1.0, float(n_suckers - 1)))
        pk, _, sv, side_v, rk = _frame_at(su)
        lat = (0.30 if si % 2 == 0 else -0.30) * rk
        cup_p = pk + sv * (rk * 0.85) + side_v * lat
        glow_p = pk + sv * (rk * 1.12) + side_v * lat
        sr = max(0.70, rk * 0.46 * sucker_scale)
        sc.sculpt_ellipsoid(tuple(cup_p), (sr * 1.28, sr * 1.28, sr * 1.28), M7, part_base + 4)
        sc.sculpt_ellipsoid(tuple(glow_p), (sr * 0.98, sr * 0.98, sr * 0.98), M5, part_base + 5)

    # Dual-Pronged Golden Anchor-Barb Hook crowning the tentacle tip!
    tip_p, tip_t, tip_sv, tip_side, tip_r = _frame_at(0.96)
    if add_anchor_tip:
        sc.add_crystal_prism(tuple(tip_p), tuple(tip_t), 3.6, max(0.78, tip_r * 0.96), M4, part_base + 6, n_sides=5)
        for s_fl in (-1.0, 1.0):
            fl_d = tip_t * 0.30 + tip_side * (s_fl * 0.84) - tip_sv * 0.44
            sc.add_crystal_prism(tuple(tip_p - tip_t * 0.5), tuple(fl_d), 2.7, 0.58, M4, part_base + 6, n_sides=4)
        sc.sculpt_ellipsoid(tuple(tip_p - tip_t * 1.2 + tip_sv * 0.55), (0.82, 0.82, 0.82), M5, part_base + 5)

    return (float(tip_p[0]), float(tip_p[1]), float(tip_p[2]))


def _add_sunken_ship_crown(
    sc: ItemSculptBuilder,
    tp_fn: Callable[[float, float, float], tuple[float, float, float]],
    tv_fn: Callable[[tuple[float, float, float]], tuple[float, float, float]],
    R_t: np.ndarray,
    part_base: int,
    crown_y: float = 21.8,
    crown_z: float = -1.6,
    glow_boost: float = 1.0,
) -> None:
    """Sculpt Charybdis's spiked tarnished-brass Sunken Ship Crown crowning the bulbous tapered squid mantle!"""
    R_cr = R_t @ rot_x(-8.0)

    def cp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v_loc = rot_x(-8.0) @ np.array([x, y, z], dtype=np.float32)
        return tp_fn(float(v_loc[0]), crown_y + float(v_loc[1]), crown_z + float(v_loc[2]))

    def cv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v_loc = rot_x(-8.0) @ np.asarray(vec, dtype=np.float32)
        return tv_fn((float(v_loc[0]), float(v_loc[1]), float(v_loc[2])))

    # Sea-oxidized sunken hull collar + riveted tarnished-brass crown circlet snugly hugging the tapered mantle peak!
    sc.add_ring_torus(cp(0.0, 0.0, 0.0), 6.2, 1.32, M3, part_base, rot_mat=R_cr @ rot_x(90.0), n_seg=20, n_sides=8)
    sc.add_ring_torus(cp(0.0, 1.2, 0.0), 6.1, 1.25, M2, part_base + 1, rot_mat=R_cr @ rot_x(90.0), n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)

    # 7 Jagged Tarnished-Brass & Solar-Gold Ship-Crown Trident Spikes flaring dramatically outward-upward!
    for ki in range(7):
        ka = (ki / 7.0) * math.tau + math.pi * 0.5  # ki=0 dead-center front (+Z)!
        ca, sa = math.cos(ka), math.sin(ka)
        is_front = (ki == 0)
        is_side = (ki in (1, 6, 2, 5))
        sp_h = 6.0 if is_front else (4.9 if is_side else 4.0)
        sp_r = 1.32 if is_front else 1.05
        bx, bz = ca * 5.9, sa * 5.9
        dir_sp = (ca * 0.34, 0.92, sa * 0.34)
        sc.add_crystal_prism(
            cp(bx, 1.5, bz), cv(dir_sp), sp_h, sp_r,
            M4 if (ki % 2 == 0) else M2, part_base + 2, n_sides=5, tip_frac=0.44,
        )
        sc.sculpt_ellipsoid(cp(ca * 6.8, 1.1, sa * 6.8), (0.85, 0.85, 0.85), M4, part_base + 3, local_rot=R_cr)

    # Front Sunken Ship-Anchor Crest & Blazing Coral-Magenta Abyssal Pearl Gem framed by Electric-Cyan Prongs!
    sc.add_beveled_box(cp(0.0, 2.0, 6.4), (4.0, 3.4, 1.8), 0.5, M2, part_base + 4, rot_mat=R_cr, top_scale=0.84)
    sc.add_faceted_gem(
        cp(0.0, 2.2, 7.6), (1.75 * glow_boost, 2.20 * glow_boost, 1.15), M6, part_base + 5, rot_mat=R_cr, n_sides=6,
    )
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism(cp(sx * 2.3, 2.4, 6.8), cv((sx * 0.44, 0.86, 0.24)), 3.4 * glow_boost, 0.68, M5, part_base + 5, n_sides=5)


def build_s19_charybdis(sc: ItemSculptBuilder, col: int, phase: float) -> None:
    mode, ang, act_u, rec_u = _anim_factors(col, phase)
    is_move = mode == "move"
    is_act = mode == "act"

    bob = math.sin(ang) * (1.05 if mode == "idle" else 0.90)
    if is_act:
        bob = {8: -4.4, 9: -0.4, 10: -1.6, 11: -4.4}[col]

    pitch_deg = 0.0
    yaw_deg = 0.0
    if is_move:
        pitch_deg = 10.0
        yaw_deg = math.sin(ang) * 5.0
    elif is_act:
        if col == 8:
            pitch_deg = -6.0   # Tilts mantle slightly back coiling front tentacles up to charge maelstrom vortex orb!
            yaw_deg = 0.0
        elif col == 9:
            pitch_deg = -3.0   # Flares ALL 6 armored tentacles wide into abyssal starburst revealing blazing beak & sonar-core!
            yaw_deg = 0.0
        elif col == 10:
            pitch_deg = 13.0   # Aggressive forward whip-slam lunge unleashing horizontal hydro-maelstrom shock-crescent!
            yaw_deg = 8.0
        else:
            pitch_deg = 17.0   # Deep hunched pressurized ink-venting recoil with twin mantle siphon plumes!
            yaw_deg = -3.0

    R_t = rot_y(yaw_deg) @ rot_x(pitch_deg)
    core_y = 16.0 + bob * 0.68

    def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
        v = R_t @ np.array([x, y, z], dtype=np.float32)
        return (float(v[0]), float(core_y + v[1]), float(v[2]))

    def tv(vec: tuple[float, float, float]) -> tuple[float, float, float]:
        v = R_t @ np.asarray(vec, dtype=np.float32)
        return (float(v[0]), float(v[1]), float(v[2]))

    # ==========================================================================
    # 1. BULBOUS TAPERED BIOLUMINESCENT TEAL-INDIGO SQUID-MANTLE DOME & FINS
    # ==========================================================================
    # True bulbous cephalopod dome: narrower muscular neck (r=7.6) -> lush bulging cranium (r=12.6) -> tapered peak (r=5.2)!
    def _mantle_radii(vt: float) -> tuple[float, float]:
        bulge = math.sin(vt * math.pi * 0.94)
        rx = 7.6 + 5.2 * (bulge ** 0.82) - 2.6 * (vt ** 2.2)
        rz = 7.4 + 4.8 * (bulge ** 0.82) - 2.4 * (vt ** 2.2)
        return rx, rz

    mantle_pts = [
        tp(0.0, 2.2, -0.2),
        tp(0.0, 8.8, -0.1),
        tp(0.0, 15.2, -0.9),
        tp(0.0, 20.6, -1.8),
        tp(0.0, 23.6, -2.2),
    ]
    sc.add_lofted_shell(
        mantle_pts,
        lambda vt, th: (
            _mantle_radii(vt)[0] * (1.0 + 0.05 * math.cos(th * 4.0)),
            _mantle_radii(vt)[1] * (1.0 + 0.04 * math.sin(th * 2.0)),
        ),
        M1, 10, relief=RELIEF_GEL_CAUSTIC, n_rings=16, n_sides=20, rot_mat=R_t,
    )
    # Bioluminescent sea-teal lower cranium mantle blend band for authentic teal-indigo Kraken color harmony!
    sc.add_lofted_shell(
        [tp(0.0, 11.4, -0.4), tp(0.0, 16.0, -1.0), tp(0.0, 19.8, -1.7)],
        lambda vt, th: (
            (_mantle_radii(0.42 + vt * 0.42)[0] + 0.16) * (1.0 + 0.05 * math.cos(th * 4.0)),
            (_mantle_radii(0.42 + vt * 0.42)[1] + 0.16) * (1.0 + 0.04 * math.sin(th * 2.0)),
        ),
        M8, 10, relief=RELIEF_GEL_CAUSTIC, n_rings=8, n_sides=18, rot_mat=R_t,
    )

    # Swept Pointed Lateral Abyssal Kraken Swimming Ear-Fins flaring boldly off the bulbous dome!
    for sx in (-1.0, 1.0):
        fin_flare = 1.20 if col == 9 else (0.94 if col == 11 else 1.0 + 0.06 * math.sin(ang))
        fin_pts = [
            tp(sx * 9.8, 15.6, -1.4),
            tp(sx * 15.6 * fin_flare, 19.2, -2.6),
            tp(sx * 17.4 * fin_flare, 14.4, -4.0),
            tp(sx * 11.4, 10.6, -2.8),
        ]
        sc.add_spline_tube(fin_pts, [2.3, 2.7, 1.6, 1.2], [1.1, 1.3, 0.85, 0.65], mat_id=M3, part_id=11, n_rings=10, n_sides=8)
        sc.add_crystal_prism(tp(sx * 14.8 * fin_flare, 18.2, -2.8), tv((sx * 0.78, 0.54, -0.32)), 4.6, 1.25, M8, 11, n_sides=4)
        # Glowing electric-cyan bioluminescent trim lining outer ridge of each kraken swimming ear-fin!
        sc.add_spline_tube(
            [tp(sx * 11.0, 17.6, -1.8), tp(sx * 16.4 * fin_flare, 18.8, -2.8), tp(sx * 17.4 * fin_flare, 13.8, -4.0)],
            [0.82, 0.96, 0.48], None, mat_id=M5, part_id=12, n_rings=8, n_sides=6,
        )

    # 7 Glowing Bioluminescent Electric-Cyan & Coral-Magenta Mantle Stripes hugging the bulbous dome!
    stripe_specs = [
        (0.0, M6, 1.15),          # Bold center coral-magenta forehead-to-crown stripe
        (-0.48, M5, 1.02),        # Left front electric-cyan bioluminescent stripe
        (0.48, M5, 1.02),         # Right front electric-cyan bioluminescent stripe
        (-1.12, M6, 0.92),        # Left flank coral-magenta stripe
        (1.12, M6, 0.92),         # Right flank coral-magenta stripe
        (-2.22, M5, 0.95),        # Rear-left electric-cyan dorsal stripe
        (2.22, M5, 0.95),         # Rear-right electric-cyan dorsal stripe
    ]
    for s_ang, s_mat, s_rad in stripe_specs:
        sa, ca = math.sin(s_ang), math.cos(s_ang)
        sp_pts = []
        for vt in (0.16, 0.38, 0.62, 0.86):
            ry = 2.2 + vt * 21.0
            rz_off = -0.1 - vt * 2.0
            rx_m, rz_m = _mantle_radii(vt)
            sp_pts.append(tp(sa * (rx_m + 0.44), ry, rz_off + ca * (rz_m + 0.44)))
        sc.add_spline_tube(sp_pts, [s_rad * 0.85, s_rad, s_rad * 0.92, s_rad * 0.52], None, mat_id=s_mat, part_id=13, n_rings=9, n_sides=6)

    # Salvaged Tarnished-Brass Bathysphere Arched Hull Ribs (NOT a flat barrel band — follows organic squid dome!)
    for sx in (-1.0, 1.0):
        rib_pts = [
            tp(sx * 10.6, 5.4, 2.2),
            tp(sx * 12.8, 12.6, 0.8),
            tp(sx * 11.4, 18.6, -1.0),
            tp(sx * 6.4, 22.0, -1.8),
        ]
        sc.add_spline_tube(rib_pts, [1.35, 1.25, 1.12, 0.92], None, mat_id=M2, part_id=14, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=6)
        # Golden rivets studding the bathysphere mantle ribs
        for rp in (rib_pts[1], rib_pts[2]):
            sc.sculpt_ellipsoid(rp, (1.42, 1.42, 1.42), M4, 14)

    # Rear Brass Bathysphere Diving-Bell Porthole Hatch on Mantle Back (-Z) for awesome Side/Back views!
    sc.add_ring_torus(tp(0.0, 12.8, -11.6), 4.6, 1.15, M2, 15, rot_mat=R_t, n_seg=16, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid(tp(0.0, 12.8, -11.4), (3.6, 3.6, 1.4), M7, 15, local_rot=R_t)
    sc.sculpt_ellipsoid(tp(0.0, 12.8, -12.0), (2.5, 2.5, 1.1), M5, 15, local_rot=R_t)
    sc.sculpt_capsule(tp(-3.4, 12.8, -12.5), tp(3.4, 12.8, -12.5), 0.45, 0.45, M4, 15)
    sc.sculpt_capsule(tp(0.0, 9.4, -12.5), tp(0.0, 16.2, -12.5), 0.45, 0.45, M4, 15)

    # Twin Pressurized Tarnished-Brass Mantle Ink-Siphon Vents (upper-back flanks, venting cleanly up-outward on ATK:11!)
    for sx in (-1.0, 1.0):
        s_base = tp(sx * 8.2, 15.2, -6.4)
        s_mid = tp(sx * 11.4, 18.2, -6.0)
        s_tip = tp(sx * 12.4, 20.0, -4.6)
        sc.add_spline_tube([s_base, s_mid, s_tip], [2.10, 1.80, 1.60], None, mat_id=M2, part_id=16, n_rings=8, n_sides=8)
        sc.add_ring_torus(s_tip, 1.80, 0.55, M3, 16, rot_mat=R_t @ rot_z(-sx * 32.0) @ rot_x(70.0), n_seg=12, n_sides=6)
        sc.sculpt_ellipsoid(s_tip, (1.20, 1.20, 1.20), M7, 16, local_rot=R_t)
        if col == 11:
            # ATK:11 — Twin bioluminescent mantle siphon plumes shooting cleanly UP-OUTWARD above hunched mantle!
            p0 = s_tip
            p1 = tp(sx * 16.0, 24.4, -2.0)
            p2 = tp(sx * 19.6, 27.6, 0.8)
            sc.add_spline_tube([p0, p1, p2], [2.05, 2.95, 0.92], None, mat_id=M5, part_id=17, n_rings=10, n_sides=8)
            sc.add_spline_tube(
                [p0, tp(sx * 14.2, 22.0, 0.0), tp(sx * 18.4, 24.8, 2.8)],
                [1.42, 2.05, 0.66], None, mat_id=M6, part_id=17, n_rings=9, n_sides=6,
            )
            sc.add_spline_tube(
                [p0, tp(sx * 15.0, 23.0, -2.8), tp(sx * 18.0, 25.8, -1.2)],
                [1.12, 1.30, 0.46], None, mat_id=M7, part_id=17, n_rings=8, n_sides=6,
            )
            sc.add_crystal_prism(p1, tv((sx * 0.72, 0.66, 0.22)), 4.4, 1.05, M5, 17, n_sides=5)
            sc.add_crystal_prism(p1, tv((sx * 0.82, 0.46, 0.34)), 3.8, 0.85, M6, 17, n_sides=5)

    # SPIKED TARNISHED-BRASS SUNKEN SHIP CROWN topping the bulbous mantle apex!
    _add_sunken_ship_crown(
        sc, tp, tv, R_t, part_base=18,
        crown_y=21.8, crown_z=-1.8,
        glow_boost=1.22 if col in (8, 9) else 1.0,
    )

    # ==========================================================================
    # 2. SALVAGED BRASS BATHYSPHERE CHESTPLATE, PREDATOR EYES, BEAK & SONAR-CORE
    # ==========================================================================
    # Muscular lower cephalopod body / tentacle-skirt hub
    sc.add_lofted_shell(
        [tp(0.0, -7.6, 0.0), tp(0.0, -2.0, 0.4), tp(0.0, 4.0, 0.2)],
        lambda vt, th: (9.6 - 0.8 * vt, 9.0 - 0.6 * vt),
        M1, 25, relief=RELIEF_SCALES, n_rings=10, n_sides=16, rot_mat=R_t,
    )
    # Salvaged Tarnished-Brass Bathysphere Diving-Bell Shoulder Pauldrons & Lower Hull Collar (leaves face wide open!)
    sc.add_ring_torus(tp(0.0, -3.4, 0.2), 10.0, 1.38, M3, 26, rot_mat=R_t @ rot_x(90.0), n_seg=20, n_sides=6)
    for sx in (-1.0, 1.0):
        # Riveted Tarnished-Brass Bathysphere Flank Pauldron Plates framing face & tentacle roots!
        sc.add_beveled_box(
            tp(sx * 10.6, 2.8, 0.2), (6.0, 8.2, 8.8), 1.3, M2, 27,
            rot_mat=R_t @ rot_z(-sx * 18.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.80,
        )
        sc.sculpt_ellipsoid(tp(sx * 12.4, 5.2, 1.4), (1.40, 1.40, 1.40), M4, 27, local_rot=R_t)
        sc.sculpt_ellipsoid(tp(sx * 12.0, 1.4, 1.8), (1.25, 1.25, 1.25), M5, 27, local_rot=R_t)

    # HEAVY ARMORED BRASS BROW RIDGES + MASSIVE FIERCE GOLDEN-MAGENTA ABYSSAL PREDATOR EYES!
    sc.add_beveled_box(tp(0.0, 7.8, 8.2), (13.4, 4.6, 4.2), 0.7, M7, 28, rot_mat=R_t)
    for sx in (-1.0, 1.0):
        # Heavy slanting tarnished-brass armored brow ridge overhanging eye socket!
        sc.add_beveled_box(
            tp(sx * 4.5, 10.4, 9.4), (6.4, 2.3, 4.8), 0.68, M2, 29,
            rot_mat=R_t @ rot_z(-sx * 24.0) @ rot_y(sx * 16.0), relief=RELIEF_FLUTED_ARMOR, top_scale=0.86,
        )
        sc.sculpt_capsule(tp(sx * 1.2, 9.8, 11.8), tp(sx * 7.2, 12.0, 9.2), 0.72, 0.58, M4, 29)
        # Deep obsidian eye socket + gleaming golden predator bezel + MASSIVE CORAL-MAGENTA EYE!
        sc.sculpt_ellipsoid(tp(sx * 4.6, 7.8, 9.6), (3.45, 2.55, 2.25), M7, 30, local_rot=R_t @ rot_y(sx * 18.0))
        sc.add_ring_torus(
            tp(sx * 4.7, 7.8, 10.6), 2.55, 0.62, M4, 30,
            rot_mat=R_t @ rot_y(sx * 18.0) @ rot_z(-sx * 18.0), n_seg=16, n_sides=6,
        )
        sc.sculpt_ellipsoid(
            tp(sx * 4.7, 7.8, 11.0), (2.45, 1.85, 1.55), M6, 31,
            local_rot=R_t @ rot_y(sx * 18.0) @ rot_z(-sx * 18.0),
        )
        # Fierce glowing golden-amber predator slit pupil across blazing coral-magenta iris!
        sc.sculpt_ellipsoid(
            tp(sx * 4.8, 7.8, 12.35), (1.45, 0.48, 0.48), M4, 31,
            local_rot=R_t @ rot_y(sx * 18.0) @ rot_z(-sx * 18.0),
        )

    # GLEAMING OBSIDIAN-GOLD KRAKEN BEAK (opens wide on ATK:9 revealing blazing coral-magenta maw!)
    beak_open = 1.0 if col == 9 else (0.72 if col == 10 else (0.35 if col == 8 else 0.16 + 0.08 * max(0.0, math.sin(ang))))
    sc.sculpt_ellipsoid(tp(0.0, 2.0, 9.2), (4.8, 4.0 + beak_open * 1.5, 3.3), M7, 32, local_rot=R_t)
    if beak_open > 0.30:
        sc.sculpt_ellipsoid(
            tp(0.0, 2.0, 10.7), (2.95 * (0.7 + 0.5 * beak_open), 2.50 * (0.7 + 0.5 * beak_open), 2.3),
            M6, 32, local_rot=R_t,
        )
    # Upper Curved Gleaming Obsidian-Gold Kraken Raptor Beak!
    ub_lift = beak_open * 1.6
    ub_pts = [tp(0.0, 4.2 + ub_lift * 0.4, 9.6), tp(0.0, 3.8 + ub_lift, 12.8), tp(0.0, 1.2 + ub_lift * 0.8, 14.5)]
    sc.add_spline_tube(ub_pts, [2.95, 1.88, 0.45], [2.5, 1.55, 0.38], mat_id=M7, part_id=33, n_rings=8, n_sides=8)
    sc.add_spline_tube(
        [tp(0.0, 5.4 + ub_lift * 0.4, 10.0), tp(0.0, 4.6 + ub_lift, 13.1), tp(0.0, 1.4 + ub_lift * 0.8, 14.8)],
        [0.70, 0.58, 0.34], None, mat_id=M4, part_id=33, n_rings=7, n_sides=6,
    )
    # Lower Hooked Obsidian-Gold Beak Mandible!
    lb_drop = beak_open * 2.1
    lb_pts = [tp(0.0, 0.4 - lb_drop * 0.3, 9.6), tp(0.0, -0.2 - lb_drop, 12.4), tp(0.0, 1.5 - lb_drop * 0.8, 13.8)]
    sc.add_spline_tube(lb_pts, [2.40, 1.55, 0.40], [2.0, 1.25, 0.32], mat_id=M7, part_id=34, n_rings=7, n_sides=8)
    sc.sculpt_capsule(tp(0.0, -0.3 - lb_drop, 12.4), tp(0.0, 1.6 - lb_drop * 0.8, 14.0), 0.56, 0.28, M4, 34)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism(tp(sx * 2.6, 2.0, 10.6), tv((sx * 0.46, 0.10, 0.88)), 2.8, 0.70, M4, 34, n_sides=4)

    # CENTRAL BLAZING CORAL-MAGENTA CHEST SONAR-CORE IN RIVETED BRASS BATHYSPHERE PORTHOLE!
    sonar_boost = 1.42 if col == 9 else (1.16 if col in (8, 10) else 1.0 + 0.08 * math.sin(ang))
    sc.add_ring_torus(tp(0.0, -4.0, 9.2), 4.2, 1.12, M2, 35, rot_mat=R_t, n_seg=18, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    for bi in range(6):
        ba = bi * math.tau / 6.0
        sc.sculpt_ellipsoid(tp(math.cos(ba) * 4.4, -4.0 + math.sin(ba) * 4.4, 9.9), (0.62, 0.62, 0.58), M4, 35, local_rot=R_t)
    sc.sculpt_ellipsoid(tp(0.0, -4.0, 9.1), (3.5, 3.5, 1.5), M7, 35, local_rot=R_t)
    sc.add_faceted_gem(tp(0.0, -4.0, 10.3), (2.60 * sonar_boost, 2.60 * sonar_boost, 1.60), M6, 36, rot_mat=R_t, n_sides=8)
    sc.add_ring_torus(tp(0.0, -4.0, 10.5), 3.45 * sonar_boost, 0.62, M5, 36, rot_mat=R_t, n_seg=16, n_sides=6)

    # ==========================================================================
    # 3. EIGHT COLOSSAL CURLING ARMORED TENTACLES (6 FRONT/FLANK + 2 REAR)
    #    Studded with glowing electric-cyan sucker-nodes & golden anchor-barbs!
    # ==========================================================================
    sw = math.sin(ang) * (2.4 if is_move else 1.05)
    sw2 = math.cos(ang) * (2.0 if is_move else 0.85)

    for sx in (-1.0, 1.0):
        # --- PAIR 1: UPPER-FRONT BATTLE TENTACLES (Main Expressive Arms!) ---
        p1_id = 40 if sx < 0 else 48
        if col == 8:
            # ATK:8 — COILS FRONT TENTACLES HIGH UPWARD AROUND CROWNED MANTLE cradling maelstrom vortex orb cleanly ABOVE crown!
            t1_pts = [
                tp(sx * 9.0, 1.4, 4.4),
                tp(sx * 16.4, 9.2, 4.6),
                tp(sx * 18.0, 19.6, 3.0),
                tp(sx * 13.0, 29.2, 3.2),
                tp(sx * 7.8, 32.2, 3.4),
            ]
            t1_sd = tv((-sx * 0.82, -0.32, 0.48))
        elif col == 9:
            # ATK:9 — STARBURST FLARE (Upper Ray): sweeps HIGH & WIDE OUTWARD like a blooming abyssal starburst!
            t1_pts = [
                tp(sx * 9.2, 2.0, 4.0),
                tp(sx * 15.2, 8.6, 3.2),
                tp(sx * 19.6, 14.8, 2.0),
                tp(sx * 21.8, 19.2, 0.8),
                tp(sx * 20.0, 21.4, 2.2),
            ]
            t1_sd = tv((-sx * 0.28, -0.42, 0.86))
        elif col == 10:
            # ATK:10 — FORWARD TENTACLE WHIP-SLAM LUNGE driving the hydro-maelstrom shock-crescent!
            t1_pts = [
                tp(sx * 9.2, 1.8, 4.8),
                tp(sx * 15.2, 2.0, 10.2),
                tp(sx * 16.8, -1.8, 14.2),
                tp(sx * 11.4, -5.0, 15.6),
                tp(sx * 5.6, -5.8, 14.4),
            ]
            t1_sd = tv((-sx * 0.40, 0.45, 0.78))
        elif col == 11:
            # ATK:11 — HUNCHED PRESSURIZED RECOIL: battle tentacles coiled tight-low bracing against flanks!
            t1_pts = [
                tp(sx * 8.8, 1.0, 3.8),
                tp(sx * 14.2, -2.4, 3.4),
                tp(sx * 15.0, -7.8, 5.2),
                tp(sx * 10.8, -10.2, 7.2),
                tp(sx * 7.6, -7.2, 8.8),
            ]
            t1_sd = tv((-sx * 0.55, 0.38, 0.74))
        else:
            # Idle (0..3) & Move (4..7) — Colossal curling kraken battle-tentacle silhouettes!
            t1_pts = [
                tp(sx * 9.0, 1.6, 4.4),
                tp(sx * 16.0, 3.4 + sw * 0.35 * sx, 5.4),
                tp(sx * 19.8, 8.6 + sw * 0.50 * sx, 4.8 + sw2 * 0.35),
                tp(sx * 17.2, 14.0 + sw * 0.40 * sx, 4.4),
                tp(sx * 13.6, 12.2 + sw * 0.30 * sx, 6.8),
            ]
            t1_sd = tv((-sx * 0.55, -0.20, 0.80))
        _add_kraken_tentacle(sc, t1_pts, [3.65, 3.05, 2.38, 1.68, 0.84], t1_sd, p1_id, cuff_u=(0.22, 0.54), n_suckers=6, sucker_scale=1.10)

        # --- PAIR 2: MID-LATERAL ARMORED TENTACLES (Wide Dramatic Flank Sweep!) ---
        p2_id = 56 if sx < 0 else 64
        if col == 8:
            # ATK:8 — Coiled tightly inward like loaded deep-sea springs!
            t2_pts = [
                tp(sx * 9.2, -3.2, 0.8),
                tp(sx * 15.0, -6.0, 0.4),
                tp(sx * 17.2, -1.6, 1.6),
                tp(sx * 14.8, 3.2, 3.0),
                tp(sx * 11.8, 2.2, 5.0),
            ]
            t2_sd = tv((-sx * 0.50, 0.18, 0.84))
        elif col == 9:
            # ATK:9 — STARBURST FLARE (Middle Horizontal Ray): stretched wide outward revealing cyan suckers!
            t2_pts = [
                tp(sx * 9.4, -2.6, 0.8),
                tp(sx * 15.8, -1.6, 1.0),
                tp(sx * 21.0, 0.4, 1.4),
                tp(sx * 23.2, 3.0, 1.8),
                tp(sx * 21.4, 5.8, 2.8),
            ]
            t2_sd = tv((0.0, -0.28, 0.96))
        elif col == 10:
            # ATK:10 — Sweeps low-forward reinforcing the horizontal maelstrom shock-crescent!
            t2_pts = [
                tp(sx * 9.2, -3.2, 1.0),
                tp(sx * 15.8, -5.6, 3.0),
                tp(sx * 20.2, -6.8, 5.8),
                tp(sx * 18.8, -4.2, 9.2),
                tp(sx * 15.6, -1.6, 10.8),
            ]
            t2_sd = tv((-sx * 0.35, 0.42, 0.84))
        elif col == 11:
            # ATK:11 — Braced compactly low-outward absorbing siphon recoil!
            t2_pts = [
                tp(sx * 9.0, -3.2, 0.4),
                tp(sx * 15.0, -7.2, -0.8),
                tp(sx * 17.4, -10.4, 0.8),
                tp(sx * 14.6, -11.2, 3.8),
                tp(sx * 12.0, -8.8, 5.4),
            ]
            t2_sd = tv((-sx * 0.42, 0.46, 0.78))
        else:
            t2_pts = [
                tp(sx * 9.4, -3.0, 0.6),
                tp(sx * 16.0, -6.2 - sw2 * 0.35, 0.2),
                tp(sx * 20.6, -5.0 - sw2 * 0.45, 0.4 + sw * 0.35),
                tp(sx * 21.0, 0.4 - sw2 * 0.35, 1.8),
                tp(sx * 18.2, 2.8, 3.6),
            ]
            t2_sd = tv((-sx * 0.38, 0.22, 0.90))
        _add_kraken_tentacle(sc, t2_pts, [3.45, 2.85, 2.22, 1.56, 0.78], t2_sd, p2_id, cuff_u=(0.26, 0.60), n_suckers=5)

        # --- PAIR 3: FRONT-LOWER GROUND-CURLING TENTACLES (Completes 6-Ray Front Starburst!) ---
        p3_id = 72 if sx < 0 else 80
        if col == 9:
            # ATK:9 — STARBURST FLARE (Lower-Outward Ray): wide lower diagonal tentacles with blazing cyan suckers!
            t3_pts = [
                tp(sx * 6.2, -6.6, 4.0),
                tp(sx * 12.0, -11.0, 5.4),
                tp(sx * 17.8, -12.4, 5.8),
                tp(sx * 20.6, -10.0, 6.4),
                tp(sx * 19.2, -6.8, 7.6),
            ]
            t3_sd = tv((-sx * 0.18, 0.56, 0.80))
        elif col == 10:
            t3_pts = [
                tp(sx * 5.8, -7.0, 3.8),
                tp(sx * 11.0, -11.8, 4.8),
                tp(sx * 14.2, -12.8, 8.6),
                tp(sx * 11.2, -11.4, 11.6),
                tp(sx * 7.8, -9.6, 12.2),
            ]
            t3_sd = tv((-sx * 0.24, 0.72, 0.65))
        elif col == 11:
            t3_pts = [
                tp(sx * 5.8, -6.4, 3.6),
                tp(sx * 10.2, -10.6, 6.2),
                tp(sx * 12.0, -11.4, 9.6),
                tp(sx * 8.4, -9.6, 11.0),
                tp(sx * 5.4, -7.6, 10.0),
            ]
            t3_sd = tv((-sx * 0.30, 0.65, 0.70))
        else:
            t3_pts = [
                tp(sx * 6.0, -6.6, 4.2),
                tp(sx * 11.2, -11.8, 6.4 + sw * 0.35),
                tp(sx * 13.4, -13.2, 9.2 + sw * 0.45),
                tp(sx * 10.2, -12.2, 11.8),
                tp(sx * 6.6, -9.4 + sw2 * 0.4, 11.4),
            ]
            t3_sd = tv((-sx * 0.25, 0.66, 0.70))
        _add_kraken_tentacle(sc, t3_pts, [3.30, 2.70, 2.10, 1.48, 0.74], t3_sd, p3_id, cuff_u=(0.30,), n_suckers=5)

        # --- PAIR 4: REAR ABYSSAL STABILIZER TENTACLES (Colossal 360-degree Turnaround Silhouette!) ---
        p4_id = 88 if sx < 0 else 96
        r_spread = 1.18 if col == 9 else 1.0
        t4_pts = [
            tp(sx * 6.4, -5.6, -4.6),
            tp(sx * 11.4 * r_spread, -9.8, -9.4),
            tp(sx * 14.2 * r_spread, -12.0, -13.2 + sw * 0.35),
            tp(sx * 11.8 * r_spread, -7.2, -14.8),
            tp(sx * 8.6 * r_spread, -3.6 + sw2 * 0.4, -13.2),
        ]
        t4_sd = tv((-sx * 0.25, 0.48, -0.84))
        _add_kraken_tentacle(sc, t4_pts, [3.25, 2.65, 2.05, 1.42, 0.72], t4_sd, p4_id, cuff_u=(0.32,), n_suckers=4)

    # ==========================================================================
    # 4. SIGNATURE FRONT ATK:8..11 MAELSTROM VORTEX ORB, STARBURST SONAR & HYDRO-CRESCENT!
    # ==========================================================================
    if col == 8:
        # ATK:8 — Bright Swirling Cyan-Magenta Maelstrom Vortex Orb floating cleanly ABOVE the 7-spike golden Sunken Ship Crown!
        orb_c = tp(0.0, 33.4, 2.4)
        sc.sculpt_ellipsoid(orb_c, (2.65, 2.65, 2.65), M6, 104, local_rot=R_t)
        sc.add_ring_torus(orb_c, 4.5, 0.82, M5, 104, rot_mat=R_t @ rot_x(24.0) @ rot_z(16.0), n_seg=20, n_sides=6)
        sc.add_ring_torus(orb_c, 3.4, 0.64, M6, 104, rot_mat=R_t @ rot_x(-34.0) @ rot_y(28.0), n_seg=18, n_sides=6)
        for sx in (-1.0, 1.0):
            sc.sculpt_capsule(tp(sx * 7.6, 32.0, 3.2), orb_c, 0.82, 0.44, M5, 105)
            sc.add_crystal_prism(orb_c, tv((sx * 0.78, 0.54, 0.30)), 3.8, 0.68, M5, 105, n_sides=4)
    elif col == 9:
        # ATK:9 — Blazing Coral-Magenta & Electric-Cyan Sonar Pulse Rings radiating off wide-open chest sonar-core!
        sc.add_ring_torus(tp(0.0, -4.0, 11.4), 6.5, 0.80, M6, 106, rot_mat=R_t, n_seg=22, n_sides=6)
        sc.add_ring_torus(tp(0.0, -4.0, 12.2), 9.6, 0.64, M5, 106, rot_mat=R_t, n_seg=24, n_sides=6)
        for sx in (-1.0, 1.0):
            sc.add_crystal_prism(tp(sx * 4.0, -4.0, 11.0), tv((sx * 0.86, 0.24, 0.45)), 5.0, 0.74, M6, 107, n_sides=4)
    elif col == 10:
        # ATK:10 — Sweeping Horizontal Cyan-and-Magenta Hydro-Maelstrom Shock-Crescent CLEANLY CLEAR of body!
        wave_c = tp(0.0, -4.6, 4.4)
        R_wave = R_t @ rot_x(78.0) @ rot_y(-10.0)
        sc.add_ring_torus(
            wave_c, 19.6, 2.45, M5, 108,
            rot_mat=R_wave, arc_rad=math.pi * 0.88, start_rad=math.pi * 0.06, n_seg=26, n_sides=8,
        )
        sc.add_ring_torus(
            tp(0.0, -5.4, 2.8), 16.4, 1.75, M6, 109,
            rot_mat=R_wave, arc_rad=math.pi * 0.82, start_rad=math.pi * 0.09, n_seg=22, n_sides=6,
        )
        for sx in (-1.0, 1.0):
            wp0 = tp(sx * 15.4, -4.2, 14.0)
            wp1 = tp(sx * 21.2, -1.4, 9.0)
            wp2 = tp(sx * 19.8, -7.0, 7.4)
            sc.sculpt_capsule(wp0, wp1, 1.62, 0.42, M5, 110)
            sc.sculpt_capsule(wp0, wp2, 1.24, 0.36, M6, 110)


# ==============================================================================
# BESPOKE PROJECTILE: vfx_boss_s19_maelstrom_harpoon (6x8 of 48x48, 0 clips!)
# 3/4 profile swirling coral-gold abyssal trident-harpoon wreathed in glowing
# electric-cyan whirlpool rings!
# ==============================================================================
def build_proj_s19_maelstrom_harpoon(sc: ItemSculptBuilder, col: int) -> None:
    """3/4 profile swirling coral-gold abyssal trident-harpoon wreathed in glowing cyan whirlpool rings."""
    spin = col * 60.0
    R_pose = rot_z(-26.0) @ rot_y(56.0) @ rot_x(18.0)
    R_spin = R_pose @ rot_z(spin)

    def pp(x: float, y: float, z: float) -> tuple[float, float, float]:
        p = R_pose @ np.array([x, y, z], dtype=np.float32)
        return (float(p[0]), float(p[1]), float(p[2]))

    def pv(v: tuple[float, float, float]) -> tuple[float, float, float]:
        d = R_pose @ np.asarray(v, dtype=np.float32)
        return (float(d[0]), float(d[1]), float(d[2]))

    # Heavy tarnished-brass & obsidian abyssal harpoon shaft + diving-bell collars!
    sc.sculpt_capsule(pp(0.0, 0.0, -13.2), pp(0.0, 0.0, 3.6), 1.85, 2.05, M2, 1, flat_caps=True)
    sc.sculpt_capsule(pp(0.0, 0.0, -14.2), pp(0.0, 0.0, -10.4), 2.45, 1.95, M7, 1)
    for cz in (-8.2, -1.6, 3.2):
        sc.add_ring_torus(pp(0.0, 0.0, cz), 2.65, 0.72, M4, 2, rot_mat=R_pose, n_seg=14, n_sides=6)

    # Coral-Gold Abyssal Trident-Harpoon Crossbar & 3 Bold Unobstructed Barbed Prongs (splayed in local Y-Z plane so all 3 prongs read wide-open in 3/4 profile!)
    sc.add_beveled_box(pp(0.0, 0.0, 2.6), (2.8, 15.2, 2.8), 0.55, M2, 3, rot_mat=R_pose)
    # Central Blazing Coral-Magenta Harpoon Spearhead (protruding longest!)
    sc.add_crystal_prism(pp(0.0, 0.0, 2.8), pv((0.0, 0.0, 1.0)), 12.6, 2.35, M6, 4, n_sides=6, tip_frac=0.56)
    # Twin Wide-Splayed Solar-Gold Outer Trident Prongs with clear negative space on BOTH sides!
    for sy in (-1.0, 1.0):
        sc.sculpt_capsule(pp(0.0, sy * 6.8, 2.6), pp(0.0, sy * 7.4, 9.2), 1.45, 1.02, M4, 5)
        sc.add_crystal_prism(pp(0.0, sy * 7.3, 8.6), pv((0.0, -sy * 0.14, 0.99)), 5.0, 1.32, M4, 5, n_sides=4)
        # Coral-gold rearward harpoon barb spur flaring cleanly off each outer prong
        sc.add_crystal_prism(pp(0.0, sy * 7.2, 6.2), pv((0.0, sy * 0.65, -0.76)), 3.2, 0.78, M6, 5, n_sides=4)

    # Wreathed AFT in 2 Counter-Rotating Glowing Electric-Cyan Whirlpool Rings (leaving all 3 trident prongs 100% unobstructed!)
    sc.add_ring_torus(pp(0.0, 0.0, -3.2), 8.6, 1.08, M5, 6, rot_mat=R_spin @ rot_x(26.0), n_seg=20, n_sides=6)
    sc.add_ring_torus(
        pp(0.0, 0.0, -9.2), 6.2, 0.92, M5, 7,
        rot_mat=R_pose @ rot_z(-spin) @ rot_y(26.0), n_seg=18, n_sides=6,
    )
    for k in range(3):
        ka = math.radians(spin + k * 120.0)
        dp = pp(math.cos(ka) * 7.8, math.sin(ka) * 7.8, -4.6 - k * 2.2)
        sc.sculpt_ellipsoid(dp, (1.42, 1.42, 1.42), M6 if k == 0 else M5, 8)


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


def run_batch_06() -> None:
    t0 = time.perf_counter()
    print("[Batch 06] Baking S19 Abyssal Kraken Charybdis (12x24 of 112x112)...")
    s19_base_scale = 1.80
    s19_spec = {M2, M4, M7}
    s19_alb, s19_nrm, s19_emi = bake_single_boss_trio(
        "boss_s19_abyssal_kraken_charybdis",
        build_s19_charybdis,
        S19_PALETTES,
        S19_EMISSIVES,
        spec_mats=s19_spec,
        frame_px=112,
        base_scale=s19_base_scale,
    )
    c19, h19, m19, fc19 = _measure_sheet_metrics(s19_alb, 12, 24, 112)
    eff19, pop19 = _verify_zero_scale_pop(
        "boss_s19_abyssal_kraken_charybdis",
        build_s19_charybdis,
        S19_PALETTES,
        S19_EMISSIVES,
        s19_spec,
        112,
        s19_base_scale,
    )
    print(
        f"  -> S19 baked in {time.perf_counter() - t0:.2f}s "
        f"(clips={c19}, scale_pop_cells={pop19}, eff_scale={eff19:.3f}, "
        f"band0 H-fill={h19:.1f}%, max-span fill={m19:.1f}%, front W/H={fc19})"
    )
    assert c19 == 0, f"S19 clipped {c19} cells!"
    assert pop19 == 0, f"S19 had {pop19} scale-pop cells!"

    print("[Batch 06] Baking bespoke projectile (6x8 of 48x48) & bespoke sigil (128x128)...")
    p_s19 = bake_boss_projectile_trio(
        "vfx_boss_s19_maelstrom_harpoon",
        build_proj_s19_maelstrom_harpoon,
        S19_PALETTES,
        S19_EMISSIVES,
        spec_mats={M2, M4, M7},
    )
    cp19, _, _, _ = _measure_sheet_metrics(Image.open(p_s19).convert("RGBA"), 6, 8, 48)
    print(f"  -> Projectile verified: S19 clips={cp19}")
    assert cp19 == 0, f"Projectile border clip! S19={cp19}"

    sig_s19 = bake_boss_sigil_png(
        "sigil_s19.png",
        primary_rgb=(28, 214, 248),
        secondary_rgb=(246, 72, 152),
        n_points=8,
        gear_notches=12,
        sigil_style="abyssal_kraken_sigil",
    )
    csig, _, _, _ = _measure_sheet_metrics(Image.open(sig_s19).convert("RGBA"), 1, 1, 128)
    print(f"  -> Sigil verified: sigil_s19.png clips={csig}")
    assert csig == 0, f"Sigil clipped! csig={csig}"

    board_p = render_boss_batch_turnaround_board(
        6,
        [
            (
                "boss_s19_abyssal_kraken_charybdis",
                "S19 Bạch Tuộc Vực Thẳm Charybdis",
                112,
                s19_alb,
                s19_nrm,
                s19_emi,
                p_s19,
                sig_s19,
            ),
        ],
    )
    print(f"[Batch 06] Complete in {time.perf_counter() - t0:.2f}s! Turnaround QA board: {board_p}")


if __name__ == "__main__":
    run_batch_06()
