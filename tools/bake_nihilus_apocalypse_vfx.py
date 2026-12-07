#!/usr/bin/env python3
"""
Dedicated True 2D3D Pixel-PBR Apocalypse Cinematic VFX Baker for Final Boss:
  Đấng Hư Vô Nihilus (`boss_x0_nihilus_abyssal_apocalypse`)

Bakes 3 synchronized Albedo + 3D Normal + Selective HDR Emissive texture trios
into `assets/vfx/boss_skills/` with strict FILTER_NEAREST pixel craft and >= 5px margins:
  1. vfx_nihilus_cataclysm_nova_{albedo,normal,emissive}.png (8x3 of 160x160 = 1280x480)
       - Row 0 (cols 0..7): Abyssal Rift Portal & Black-Hole Singularity Horizon
       - Row 1 (cols 0..7): Core Rupture & 12-Spear Piercing God-Ray Crown
       - Row 2 (cols 0..7): Colossal Multi-Wave Apocalypse Hypernova Detonation
  2. vfx_nihilus_apocalypse_pillar_{albedo,normal,emissive}.png (128x256 seamless vertical scroll)
       - 3-Plane Heaven-to-Earth / Earth-to-Heaven Eclipse Judgement Sky-Pillar
  3. vfx_nihilus_debris_feathers_{albedo,normal,emissive}.png (8x2 of 64x64 = 512x128)
       - Row 0 (cols 0..7): Tumbling Dark-Seraph & Crimson-Ember Wing Feathers
       - Row 1 (cols 0..7): Shattered X-Ray Bone Shards, Gilded Cathedral Ribs & Broken Chains
"""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = Path(__file__).resolve().parent
SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
for p in (str(SKILL_SCRIPTS), str(TOOLS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

import bake_final_boss_nihilus as nb
import lib_boss_sculptor as sc
from lib_pixel_pbr import rot_x, rot_y, rot_z

VFX_DIR = ROOT / "assets" / "vfx" / "boss_skills"


def _save_trio(prefix: str, alb: Image.Image, nrm: Image.Image, emi: Image.Image) -> None:
    VFX_DIR.mkdir(parents=True, exist_ok=True)
    alb.save(VFX_DIR / f"{prefix}_albedo.png")
    nrm.save(VFX_DIR / f"{prefix}_normal.png")
    emi.save(VFX_DIR / f"{prefix}_emissive.png")


def _paint_pixel_dot(
    albedo: np.ndarray,
    emissive: np.ndarray,
    x: int,
    y: int,
    sz: int,
    col_rgba: tuple[int, int, int, int],
    margin: int = 6,
) -> None:
    h_i, w_i = albedo.shape[:2]
    if margin <= x < w_i - margin - sz and margin <= y < h_i - margin - sz:
        albedo[y : y + sz, x : x + sz] = col_rgba
        emissive[y : y + sz, x : x + sz] = col_rgba


def bake_cataclysm_nova_sheet(
    ramps: dict,
    emi_mats: dict,
    spec_mats: set[int],
) -> tuple[Image.Image, Image.Image, Image.Image]:
    """Bake 8x3 of 160x160 = 1280x480 Cataclysm Portal / God-Ray Crown / Hypernova sheet."""
    fw = fh = 160
    cols, rows = 8, 3
    alb_s = Image.new("RGBA", (fw * cols, fh * rows), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * cols, fh * rows), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * cols, fh * rows), (0, 0, 0, 0))

    for row in range(rows):
        for col in range(cols):
            ph = (col / float(cols)) * math.tau
            t = col / float(cols - 1)
            pulse = math.sin(ph)
            buf = sc.SculptBuffer(fw, fh, pitch_deg=10.0, foot_row_from_bottom=79.5)
            buf.set_camera_yaw(0.0)

            if row == 0:
                # ROW 0: ABYSSAL RIFT PORTAL & BLACK-HOLE SINGULARITY HORIZON
                R_out = rot_x(26.0) @ rot_y(12.0) @ rot_z(math.degrees(ph))
                R_mid = rot_x(-22.0) @ rot_y(-16.0) @ rot_z(math.degrees(-ph * 1.5))
                R_in = rot_x(44.0) @ rot_y(8.0) @ rot_z(math.degrees(ph * 2.0))

                # Outer gilded Gothic toothed astronomical eclipse ring
                buf.add_toothed_gear_ring(
                    (0.0, 0.0, -2.0), 50.0, 56.5, 3.0, 16, 0, nb.M_GOLD, 10, rot_mat=R_out, phase_rad=ph
                )
                # 12 Jagged obsidian-gold cathedral rift fangs pointing inward around the maw
                for fi in range(12):
                    fa = fi * math.tau / 12.0 + ph * 0.25
                    r_base = 57.5 if fi % 2 == 0 else 53.5
                    r_tip = 37.5 if fi % 2 == 0 else 41.5
                    buf.add_ornate_blade(
                        (math.cos(fa) * r_base, math.sin(fa) * r_base, -1.0),
                        (math.cos(fa) * r_tip, math.sin(fa) * r_tip, 2.5),
                        3.6 if fi % 2 == 0 else 2.7,
                        1.8,
                        nb.M_OBSIDIAN,
                        nb.M_EMI_CRIMSON if fi % 2 == 0 else nb.M_EMI_VIOLET,
                        nb.M_GOLD,
                        20 + fi,
                        side_hint=(0.0, 0.0, 1.0),
                        guard_span=0.0,
                    )
                # Swirling twin crimson & violet accretion plasma rings
                nb._add_ring_tube(buf, (0.0, 0.0, 0.0), 44.5, 3.1, 2.2, nb.M_EMI_CRIMSON, 40, rot_mat=R_out, segs=30)
                nb._add_ring_tube(
                    buf, (0.0, 0.0, 1.0), 38.5, 2.5, 1.8, nb.M_EMI_VIOLET, 41, rot_mat=R_mid, segs=28, arc_start=ph, arc_span=5.2
                )
                nb._add_ring_tube(
                    buf, (0.0, 0.0, 2.0), 32.0, 1.9, 1.4, nb.M_GOLD, 42, rot_mat=R_in, segs=24, arc_start=-ph, arc_span=4.8
                )
                # Crimson photon corona rimming deep hollow-void event horizon sphere
                buf.sculpt_ellipsoid((0.0, 0.0, 0.0), (28.5 + pulse * 1.4, 30.0 + pulse * 1.2, 22.0), nb.M_EMI_CRIMSON, 45)
                buf.sculpt_ellipsoid((0.0, 0.0, 9.0), (22.5, 24.5, 15.0), nb.M_HOLLOW_VOID, 46)
                # Vertical white-hot dimensional slit eye pulsing at center
                buf.sculpt_ellipsoid(
                    (0.0, 0.0, 21.0),
                    (3.4 + 1.1 * abs(pulse), 15.5 + 1.8 * pulse, 3.0),
                    nb.M_EMI_WHITEHOT,
                    48,
                    local_rot=rot_z(math.sin(ph) * 8.0),
                )

                def _portal_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    cx, cy, _ = sc.project_to_px(rb, (0.0, 0.0, 10.0))
                    # Inward spiral accretion sparks
                    for si in range(28):
                        frac = ((si / 28.0) + (_ph / math.tau)) % 1.0
                        rad_s = 64.0 * (1.0 - frac) + 18.0 * frac
                        ang_s = si * 1.18 + frac * 4.4
                        sx = int(round(cx + math.cos(ang_s) * rad_s))
                        sy = int(round(cy + math.sin(ang_s) * rad_s * 0.90))
                        c_sp = (
                            (255, 232, 146, 255)
                            if si % 3 == 0
                            else ((255, 68, 138, 255) if si % 3 == 1 else (218, 92, 255, 255))
                        )
                        _paint_pixel_dot(albedo, emissive, sx, sy, 2 if frac < 0.7 else 3, c_sp, margin=7)

                post_fn = _portal_post

            elif row == 1:
                # ROW 1: CORE RUPTURE & 12-SPEAR PIERCING GOD-RAY CROWN
                rot_base = ph * 0.5
                # 12 Asymmetric Gothic-Seraph piercing light-spears radiating outward (r <= 68!)
                for ri in range(12):
                    ang = ri * math.tau / 12.0 + rot_base
                    is_major = (ri % 3 == 0)
                    is_mid = (ri % 3 == 1)
                    r_len = (66.5 if is_major else (55.0 if is_mid else 44.0)) + 2.5 * math.sin(ph + ri * 1.1)
                    r_len = min(68.0, r_len)
                    w_ray = 5.4 if is_major else (3.6 if is_mid else 2.5)
                    core_m = nb.M_EMI_WHITEHOT if is_major else (nb.M_EMI_CRIMSON if is_mid else nb.M_EMI_VIOLET)
                    edge_m = nb.M_GOLD if is_major else (nb.M_EMI_WHITEHOT if is_mid else nb.M_EMI_CRIMSON)
                    buf.add_ornate_blade(
                        (math.cos(ang) * 7.0, math.sin(ang) * 7.0, 2.0),
                        (math.cos(ang) * r_len, math.sin(ang) * r_len, 4.0),
                        w_ray,
                        1.5,
                        core_m,
                        edge_m,
                        nb.M_GOLD,
                        60 + ri,
                        side_hint=(0.0, 0.0, 1.0),
                        guard_span=0.0,
                    )
                # Fractured gilded-crimson cathedral halo around ruptured heart
                R_halo = rot_x(20.0) @ rot_z(math.degrees(-ph))
                buf.add_toothed_gear_ring(
                    (0.0, 0.0, 0.0), 27.0, 32.5, 2.4, 12, 0, nb.M_GOLD, 80, rot_mat=R_halo, phase_rad=-ph
                )
                nb._add_ring_tube(
                    buf, (0.0, 0.0, 1.0), 36.5 + pulse * 1.5, 2.2, 1.6, nb.M_EMI_CRIMSON, 81, rot_mat=rot_x(-26.0) @ rot_z(math.degrees(ph)), segs=26
                )
                # Blinding white-hot ruptured core with crimson outer flare
                buf.sculpt_ellipsoid((0.0, 0.0, 2.0), (19.5 + pulse * 1.2, 19.5 + pulse * 1.2, 14.0), nb.M_EMI_CRIMSON, 84)
                buf.sculpt_ellipsoid((0.0, 0.0, 8.0), (13.0 + pulse * 0.8, 13.0 + pulse * 0.8, 10.0), nb.M_EMI_WHITEHOT, 85)

                def _godray_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ph=ph) -> None:
                    nb._paint_pixel_crack_sparks(
                        albedo,
                        emissive,
                        rb,
                        (0.0, 0.0, 6.0),
                        (255, 214, 118),
                        (255, 248, 232),
                        rays=12,
                        radius_px=62,
                        phase=_ph,
                        thickness=2,
                    )

                post_fn = _godray_post

            else:
                # ROW 2: COLOSSAL MULTI-WAVE APOCALYPSE HYPERNOVA DETONATION (cols 0..7)
                # Progressive 8-frame explosion staying cleanly within r <= 68px!
                if col <= 1:
                    # Ignition flash: blazing compressed star-core + emerging 16 spears
                    core_r = 28.0 + col * 8.0
                    buf.sculpt_ellipsoid((0.0, 0.0, 4.0), (core_r + 6.0, core_r + 6.0, 20.0), nb.M_EMI_CRIMSON, 100)
                    buf.sculpt_ellipsoid((0.0, 0.0, 12.0), (core_r, core_r, 16.0), nb.M_EMI_WHITEHOT, 101)
                    nb._add_ring_tube(
                        buf, (0.0, 0.0, 3.0), 30.0 + col * 10.0, 4.2, 3.0, nb.M_GOLD, 102, rot_mat=rot_x(24.0), segs=28
                    )
                    for si in range(16):
                        sa = si * math.tau / 16.0 + col * 0.14
                        r_out = min(65.0, 42.0 + col * 14.0 + (6.0 if si % 2 == 0 else 0.0))
                        buf.add_ornate_blade(
                            (math.cos(sa) * 14.0, math.sin(sa) * 14.0, 4.0),
                            (math.cos(sa) * r_out, math.sin(sa) * r_out, 5.0),
                            4.8 if si % 2 == 0 else 3.2,
                            1.6,
                            nb.M_EMI_WHITEHOT if si % 2 == 0 else nb.M_EMI_CRIMSON,
                            nb.M_GOLD,
                            nb.M_GOLD,
                            110 + si,
                            side_hint=(0.0, 0.0, 1.0),
                            guard_span=0.0,
                        )
                elif col <= 5:
                    # Massive multi-ring expansion + 16 radial fracture blades & billowing plasma lobes
                    u_m = (col - 1) / 4.0
                    outer_r = 36.0 + u_m * 27.0
                    inner_r = 22.0 + u_m * 26.0
                    if col <= 3:
                        c_rad = max(8.0, 24.0 * (1.0 - u_m * 0.65))
                        buf.sculpt_ellipsoid(
                            (0.0, 0.0, 6.0),
                            (c_rad, c_rad, c_rad * 0.75),
                            nb.M_EMI_WHITEHOT if col == 2 else nb.M_EMI_CRIMSON,
                            130,
                        )
                    # Outer crimson-gold tilted shock corona
                    nb._add_ring_tube(
                        buf,
                        (0.0, 0.0, 0.0),
                        min(64.0, outer_r),
                        max(1.8, 5.2 - u_m * 2.5),
                        max(1.4, 3.8 - u_m * 1.8),
                        nb.M_EMI_CRIMSON if col <= 4 else nb.M_EMI_VIOLET,
                        131,
                        rot_mat=rot_x(24.0) @ rot_z(col * 16.0),
                        segs=32,
                    )
                    # Counter-tilted golden-violet inner plasma ring
                    nb._add_ring_tube(
                        buf,
                        (0.0, 0.0, 2.0),
                        min(56.0, inner_r),
                        max(1.5, 4.0 - u_m * 1.9),
                        max(1.1, 2.8 - u_m * 1.3),
                        nb.M_GOLD if col <= 3 else nb.M_EMI_VIOLET,
                        132,
                        rot_mat=rot_x(-30.0) @ rot_y(16.0) @ rot_z(-col * 20.0),
                        segs=28,
                    )
                    # 16 Radial exploding obsidian-gold-plasma fracture blades
                    for si in range(16):
                        sa = si * math.tau / 16.0 + 0.12 * col
                        r_in = 14.0 + u_m * 26.0
                        r_out = min(67.5, 34.0 + u_m * 33.5)
                        if r_out - r_in < 5.0:
                            r_in = r_out - 5.0
                        m_body = nb.M_EMI_CRIMSON if si % 3 == 0 else (nb.M_GOLD if si % 3 == 1 else nb.M_OBSIDIAN)
                        m_edge = nb.M_EMI_WHITEHOT if col <= 3 else nb.M_EMI_VIOLET
                        buf.add_ornate_blade(
                            (math.cos(sa) * r_in, math.sin(sa) * r_in, 2.0),
                            (math.cos(sa) * r_out, math.sin(sa) * r_out, 3.0),
                            max(1.8, 4.8 - u_m * 2.2),
                            1.5,
                            m_body,
                            m_edge,
                            nb.M_GOLD,
                            140 + si,
                            side_hint=(0.0, 0.0, 1.0),
                            guard_span=0.0,
                        )
                    # 8 Billowing plasma fire-clouds on the expanding shock rim
                    for ci in range(8):
                        ca = ci * math.tau / 8.0 + 0.38
                        cr = min(56.0, inner_r + 6.0)
                        cb_sz = max(5.5, 13.5 - u_m * 6.5)
                        buf.sculpt_ellipsoid(
                            (math.cos(ca) * cr, math.sin(ca) * cr, 1.5),
                            (cb_sz, cb_sz * 0.85, cb_sz * 0.7),
                            nb.M_EMI_CRIMSON if ci % 2 == 0 else nb.M_EMI_VIOLET,
                            165 + ci,
                        )
                else:
                    # cols 6..7: Hollowing stardust shock crown + dissolving ember arcs
                    u_e = (col - 6) / 1.0
                    ring_r = 61.0 + u_e * 5.0
                    nb._add_ring_tube(
                        buf,
                        (0.0, 0.0, 0.0),
                        ring_r,
                        2.1 - u_e * 0.6,
                        1.5 - u_e * 0.4,
                        nb.M_EMI_VIOLET,
                        180,
                        rot_mat=rot_x(20.0),
                        segs=30,
                        arc_start=ph,
                        arc_span=5.2,
                    )
                    for si in range(12):
                        sa = si * math.tau / 12.0 + 0.25 * col
                        sr = min(65.5, 53.0 + u_e * 9.0)
                        sz_s = 4.2 - u_e * 1.4
                        buf.sculpt_ellipsoid(
                            (math.cos(sa) * sr, math.sin(sa) * sr, 1.0),
                            (sz_s, sz_s * 0.85, sz_s * 0.7),
                            nb.M_GOLD if si % 2 == 0 else nb.M_EMI_CRIMSON,
                            185 + si,
                        )

                def _hyper_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _t=t, _ph=ph, _col=col) -> None:
                    r_pk = int(round(32 + _t * 32))
                    nb._paint_pixel_crack_sparks(
                        albedo,
                        emissive,
                        rb,
                        (0.0, 0.0, 6.0),
                        (255, 76, 142) if _col < 5 else (216, 86, 255),
                        (255, 246, 214),
                        rays=14 if _col <= 4 else 10,
                        radius_px=min(66, r_pk),
                        phase=_ph,
                        thickness=2 if _col <= 4 else 1,
                    )
                    cx, cy, _ = sc.project_to_px(rb, (0.0, 0.0, 4.0))
                    # Scattered golden-white starlight embers around outer blast wave
                    for ki in range(22):
                        ka = ki * 1.618 * math.tau + _ph
                        kr = min(68.0, 26.0 + _t * 40.0 + (ki % 5) * 3.0)
                        kx = int(round(cx + math.cos(ka) * kr))
                        ky = int(round(cy + math.sin(ka) * kr))
                        kc = (255, 240, 170, 255) if ki % 2 == 0 else (255, 112, 168, 255)
                        _paint_pixel_dot(albedo, emissive, kx, ky, 2, kc, margin=7)

                post_fn = _hyper_post

            a, n, e = sc.shade_sculpt_buffer(
                buf,
                ramps,
                emissive_mats=emi_mats,
                spec_mat_ids=spec_mats,
                outline_ink=nb.OUTLINE_INK,
                post_paint_fn=post_fn,
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return alb_s, nrm_s, emi_s


def bake_apocalypse_pillar_trio(ramps: dict) -> tuple[Image.Image, Image.Image, Image.Image]:
    """Bake 128x256 vertically seamless pixel-PBR sky-piercing apocalypse pillar trio."""
    W, H = 128, 256
    ys = np.arange(H, dtype=np.float32)[:, None]
    xs = np.arange(W, dtype=np.float32)[None, :]
    ys_q = (np.arange(H, dtype=np.int32) // 2 * 2)[:, None].astype(np.float32)
    xs_q = (np.arange(W, dtype=np.int32) // 2 * 2)[None, :].astype(np.float32)

    theta = (ys / float(H)) * math.tau
    theta_q = (ys_q / float(H)) * math.tau
    cx = 63.5
    dx = xs - cx
    dx_q = xs_q - cx
    adx = np.abs(dx)
    adx_q = np.abs(dx_q)

    albedo = np.zeros((H, W, 4), dtype=np.uint8)
    emissive = np.zeros((H, W, 4), dtype=np.uint8)

    r_obs = np.asarray(ramps[nb.M_OBSIDIAN], dtype=np.uint8)
    r_ves = np.asarray(ramps[nb.M_VESTMENT], dtype=np.uint8)
    r_crim = np.asarray(ramps[nb.M_CRIMSON], dtype=np.uint8)
    r_ecrim = np.asarray(ramps[nb.M_EMI_CRIMSON], dtype=np.uint8)
    r_evio = np.asarray(ramps[nb.M_EMI_VIOLET], dtype=np.uint8)
    r_gold = np.asarray(ramps[nb.M_GOLD], dtype=np.uint8)
    r_wht = np.asarray(ramps[nb.M_EMI_WHITEHOT], dtype=np.uint8)

    # Outer dark Gothic aura sheath strictly within x in [16..111] (>= 14px margin!)
    sheath_r = 38.0 + 3.2 * np.sin(2.0 * theta_q) + 1.8 * np.cos(6.0 * theta_q)
    in_sheath = (adx_q <= sheath_r) & (xs >= 16) & (xs <= 111)
    sh_sv = np.clip(0.55 + 0.28 * np.sin(3.0 * theta_q + dx_q * 0.14) - (adx / 46.0) * 0.35, 0.0, 0.99)
    sh_b = np.clip(np.floor(sh_sv * 4.5).astype(np.int32), 0, 4)
    use_v = (adx_q > 30.0)
    albedo[in_sheath & (~use_v), :3] = r_obs[sh_b[in_sheath & (~use_v)]]
    albedo[in_sheath & use_v, :3] = r_ves[sh_b[in_sheath & use_v]]
    albedo[in_sheath, 3] = 255

    # Main blazing crimson-gold plasma pillar column
    col_r = 28.0 + 2.2 * np.cos(3.0 * theta_q) + 1.2 * np.sin(5.0 * theta_q)
    in_col = (adx_q <= col_r) & (xs >= 16) & (xs <= 111)
    cyl = np.sqrt(np.maximum(0.06, 1.0 - (dx / 30.0) ** 2))
    chev = 0.22 * np.cos(6.0 * theta_q - adx_q * 0.22)
    c_band = np.clip(np.floor(np.clip(cyl * 0.72 + chev + 0.14, 0.0, 0.99) * 5.6).astype(np.int32), 0, 5)
    albedo[in_col, :3] = r_crim[c_band[in_col]]
    albedo[in_col, 3] = 255
    em_c = in_col & (c_band >= 3)
    emissive[em_c, :3] = r_crim[c_band[em_c]]
    emissive[em_c, 3] = 255

    # Twin Braided Gold & Violet Cathedral Energy Helices wrapping seamlessly
    h_gold_x = 22.0 * np.sin(2.0 * theta_q)
    h_vio_x = 22.0 * np.sin(2.0 * theta_q + math.pi)
    m_gold = in_sheath & (np.abs(dx - h_gold_x) <= 3.8)
    m_vio = in_sheath & (np.abs(dx - h_vio_x) <= 3.4)
    albedo[m_vio, :3] = np.where((np.abs(dx - h_vio_x) <= 1.5)[m_vio, None], r_evio[4], r_evio[2])
    emissive[m_vio, :3] = albedo[m_vio, :3]
    emissive[m_vio, 3] = 255
    albedo[m_gold, :3] = np.where((np.abs(dx - h_gold_x) <= 1.7)[m_gold, None], r_gold[5], r_gold[3])
    emissive[m_gold, :3] = albedo[m_gold, :3]
    emissive[m_gold, 3] = 255

    # Radiant white-gold core + periodic ascending diamond Gothic rune glyphs (64px period -> 4 glyphs)
    core_r = 12.0 + 1.8 * np.sin(4.0 * theta_q)
    hot_r = 6.2 + 1.2 * np.cos(8.0 * theta_q)
    in_cr = (adx <= core_r)
    in_ht = (adx <= hot_r)
    albedo[in_cr, :3] = r_ecrim[4]
    emissive[in_cr, :3] = r_ecrim[4]
    albedo[in_cr, 3] = 255
    emissive[in_cr, 3] = 255

    albedo[in_ht, :3] = r_wht[2]
    emissive[in_ht, :3] = r_wht[2]
    albedo[in_ht, 3] = 255
    emissive[in_ht, 3] = 255

    # Ascending diamond runes every 64px
    y_mod = (ys % 64.0) - 32.0
    diamond_d = np.abs(dx) * 0.72 + np.abs(y_mod) * 0.56
    rune_ring = (diamond_d >= 9.0) & (diamond_d <= 12.2) & (adx <= 18.0)
    rune_core = diamond_d <= 4.6
    albedo[rune_ring, :3] = r_gold[5]
    emissive[rune_ring, :3] = r_gold[5]
    albedo[rune_ring, 3] = 255
    emissive[rune_ring, 3] = 255
    albedo[rune_core, :3] = (255, 252, 232)
    emissive[rune_core, :3] = (255, 252, 232)

    # Periodic outer pixel sparks inside [16..111]
    for si in range(28):
        sy = int((si * 9 + (si % 3) * 5) % H)
        sx = int(round(cx + (1 if si % 2 == 0 else -1) * (31 + (si * 7) % 12)))
        if 16 <= sx <= 110:
            col_sp = (255, 232, 146, 255) if si % 2 == 0 else (255, 92, 152, 255)
            albedo[sy : min(H, sy + 2), sx : sx + 2] = col_sp
            emissive[sy : min(H, sy + 2), sx : sx + 2] = col_sp

    # 1px Dark Selective Outline on horizontal outer boundary
    alpha_mask = albedo[:, :, 3] > 0
    padded = np.pad(alpha_mask, ((1, 1), (1, 1)), mode="wrap")
    dil = (
        padded[:-2, 1:-1]
        | padded[2:, 1:-1]
        | padded[1:-1, :-2]
        | padded[1:-1, 2:]
    )
    outline_m = dil & (~alpha_mask) & (xs >= 14) & (xs <= 113)
    albedo[outline_m, :3] = nb.OUTLINE_INK
    albedo[outline_m, 3] = 255

    # True 3D Cylindrical + Helical Normal Map
    nx = np.clip(dx / 38.0, -0.92, 0.92)
    ny = 0.22 * np.cos(2.0 * theta) * (m_gold.astype(np.float32) - m_vio.astype(np.float32))
    nz = np.sqrt(np.maximum(0.08, 1.0 - np.clip(nx * nx + ny * ny, 0.0, 0.92)))
    nrm = np.zeros((H, W, 4), dtype=np.uint8)
    nrm[:, :, 0] = np.clip((nx * 0.5 + 0.5) * 255.0, 0, 255).astype(np.uint8)
    nrm[:, :, 1] = np.clip((ny * 0.5 + 0.5) * 255.0, 0, 255).astype(np.uint8)
    nrm[:, :, 2] = np.clip((nz * 0.5 + 0.5) * 255.0, 0, 255).astype(np.uint8)
    nrm[:, :, 3] = albedo[:, :, 3]

    return (
        Image.fromarray(albedo, "RGBA"),
        Image.fromarray(nrm, "RGBA"),
        Image.fromarray(emissive, "RGBA"),
    )


def bake_debris_feathers_sheet(
    ramps: dict,
    emi_mats: dict,
    spec_mats: set[int],
) -> tuple[Image.Image, Image.Image, Image.Image]:
    """Bake 8x2 of 64x64 = 512x128 Seraph Feathers (Row 0) & X-Ray Bone/Gold Rib Shards (Row 1)."""
    fw = fh = 64
    cols, rows = 8, 2
    alb_s = Image.new("RGBA", (fw * cols, fh * rows), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * cols, fh * rows), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * cols, fh * rows), (0, 0, 0, 0))

    for row in range(rows):
        for col in range(cols):
            ang_deg = col * 45.0
            ph = (col / float(cols)) * math.tau
            buf = sc.SculptBuffer(fw, fh, pitch_deg=10.0, foot_row_from_bottom=31.5)
            buf.set_camera_yaw(0.0)
            R = rot_z(ang_deg) @ rot_x(26.0 * math.sin(ph)) @ rot_y(28.0 * math.cos(ph))

            if row == 0:
                # Row 0: Tumbling Dark-Seraph & Crimson-Ember Wing Feather (radius <= 22px!)
                p0 = tuple((R @ np.array([-17.0, -3.0, 0.0])).tolist())
                p1 = tuple((R @ np.array([17.5, 4.0, 1.5])).tolist())
                side_h = tuple((R @ np.array([0.0, 0.0, 1.0])).tolist())
                m_body = nb.M_SERAPH_FEATHER if col % 2 == 0 else nb.M_DARK_FEATHER
                m_tip = nb.M_EMI_CRIMSON if col % 3 != 0 else nb.M_GOLD
                buf.add_ornate_blade(
                    p0, p1, 6.2, 1.8, m_body, m_tip, nb.M_GOLD, 200 + col, side_hint=side_h, guard_span=0.0
                )
                # Glowing quill spine & ember tip
                q_mid = tuple((R @ np.array([11.0, 2.5, 2.0])).tolist())
                buf.sculpt_ellipsoid(q_mid, (4.8, 2.6, 2.0), m_tip, 210 + col)
            else:
                # Row 1: Shattered X-Ray Bone Shards, Gilded Cathedral Ribs & Broken Rune Chains
                kind = col % 4
                if kind == 0:
                    # X-Ray Skeletal Finger/Forearm Bone Shard with glowing purple fracture
                    pa = tuple((R @ np.array([-16.0, -2.5, 0.0])).tolist())
                    pb = tuple((R @ np.array([16.0, 2.5, 0.0])).tolist())
                    buf.sculpt_capsule(pa, pb, 4.4, 3.2, nb.M_SKEL_BONE, 220 + col)
                    buf.sculpt_ellipsoid(pa, (5.5, 5.2, 4.2), nb.M_SKEL_BONE, 221 + col)
                    buf.sculpt_ellipsoid(pb, (3.8, 3.6, 3.2), nb.M_EMI_VIOLET, 222 + col)
                elif kind == 1:
                    # Curved Gilded Obsidian Cathedral Rib Fragment
                    pa = tuple((R @ np.array([-15.0, -8.0, 0.0])).tolist())
                    pm = tuple((R @ np.array([0.0, 9.0, 1.0])).tolist())
                    pb = tuple((R @ np.array([15.5, -5.0, 0.0])).tolist())
                    buf.sculpt_capsule(pa, pm, 3.8, 4.4, nb.M_OBSIDIAN, 230 + col)
                    buf.sculpt_capsule(pm, pb, 4.4, 3.0, nb.M_GOLD, 231 + col)
                    buf.sculpt_ellipsoid(pm, (4.2, 4.2, 3.4), nb.M_EMI_CRIMSON, 232 + col)
                elif kind == 2:
                    # Broken Glowing Rune Chain Link
                    nb._add_ring_tube(
                        buf, (0.0, 0.0, 0.0), 13.5, 3.4, 2.8, nb.M_GOLD, 240 + col, rot_mat=R, segs=18, arc_start=0.4, arc_span=4.8
                    )
                    sp_tip = tuple((R @ np.array([12.5, 4.5, 1.0])).tolist())
                    buf.sculpt_ellipsoid(sp_tip, (3.8, 3.8, 3.2), nb.M_EMI_CRIMSON, 241 + col)
                else:
                    # Shattered Abyssal Crown Crystal Shard
                    pa = tuple((R @ np.array([-14.0, -6.0, 0.0])).tolist())
                    pb = tuple((R @ np.array([16.5, 7.0, 1.0])).tolist())
                    side_h = tuple((R @ np.array([0.0, 0.0, 1.0])).tolist())
                    buf.add_ornate_blade(
                        pa, pb, 6.0, 2.2, nb.M_OBSIDIAN, nb.M_EMI_CRIMSON, nb.M_GOLD, 250 + col, side_hint=side_h, guard_span=0.0
                    )

            a, n, e = sc.shade_sculpt_buffer(
                buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats, outline_ink=nb.OUTLINE_INK
            )
            alb_s.paste(a, (col * fw, row * fh))
            nrm_s.paste(n, (col * fw, row * fh))
            emi_s.paste(e, (col * fw, row * fh))

    return alb_s, nrm_s, emi_s


def main() -> int:
    t0 = time.perf_counter()
    ramps, emi_mats, spec_mats = nb.build_nihilus_materials()

    print("[ApocalypseVFX] Baking vfx_nihilus_cataclysm_nova (8x3 of 160x160)...")
    c_alb, c_nrm, c_emi = bake_cataclysm_nova_sheet(ramps, emi_mats, spec_mats)
    _save_trio("vfx_nihilus_cataclysm_nova", c_alb, c_nrm, c_emi)
    c_bad, c_rep = nb._verify_margins_strict("vfx_nihilus_cataclysm_nova", c_alb, 160, 160, min_margin=5)
    print(f"  {c_rep}")

    print("[ApocalypseVFX] Baking vfx_nihilus_apocalypse_pillar (128x256 seamless vertical)...")
    p_alb, p_nrm, p_emi = bake_apocalypse_pillar_trio(ramps)
    _save_trio("vfx_nihilus_apocalypse_pillar", p_alb, p_nrm, p_emi)
    p_arr = np.asarray(p_alb, dtype=np.uint8)
    left_clear = int(p_arr[:, :12, 3].max()) == 0
    right_clear = int(p_arr[:, -12:, 3].max()) == 0
    print(f"  vfx_nihilus_apocalypse_pillar: {p_alb.size} left_margin_12px_clear={left_clear} right_margin_12px_clear={right_clear}")

    print("[ApocalypseVFX] Baking vfx_nihilus_debris_feathers (8x2 of 64x64)...")
    d_alb, d_nrm, d_emi = bake_debris_feathers_sheet(ramps, emi_mats, spec_mats)
    _save_trio("vfx_nihilus_debris_feathers", d_alb, d_nrm, d_emi)
    d_bad, d_rep = nb._verify_margins_strict("vfx_nihilus_debris_feathers", d_alb, 64, 64, min_margin=5)
    print(f"  {d_rep}")

    dt = time.perf_counter() - t0
    print(f"[ApocalypseVFX] Done in {dt:.2f}s (margin_violations={c_bad + d_bad})")
    if c_bad > 0 or d_bad > 0 or (not left_clear) or (not right_clear):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
