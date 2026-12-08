"""Multi-Core 24-View Multi-Pitch (12x24) Expansion Boss, Bespoke Projectile & Arena Sigil Baker.

Built directly on `tools/lib_boss_sculptor.py` & `lib_pixel_pbr.py` (`CHARACTER_PITCH_BANDS`:
+8.5 deg Level, +28.0 deg High-Angle, -16.0 deg Low-Angle x 8 Yaw = 24 views x 12 animation cols:
  Cols 0..3: Idle breathing / hovering / rotating mechanisms
  Cols 4..7: Move / charge / aerial pursuit
  Cols 8..11: Telegraph windup -> Ultimate skill unleash + recoil glow
).

Produces per boss:
  - `assets/creatures/<boss_id>_{albedo,normal,emissive}.png` (12x24 of 96x96 or 112x112, 0 clipped cells!)
  - `assets/vfx/boss_skills/vfx_<boss_id>_proj_{albedo,normal,emissive}.png` (6x8 of 48x48)
  - `assets/vfx/boss_skills/sigil_<code_lower>.png` (128x128 crisp glowing pixel magic circle)
  - Composite turnaround & action inspection board `exports/turnaround_boss_batch_XX.png`
"""
from __future__ import annotations

import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Callable

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
for _p in (str(TOOLS_DIR), str(SKILL_SCRIPTS)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from lib_pixel_pbr import CHARACTER_PITCH_BANDS, TURNAROUND_DIRS, rot_x, rot_y, rot_z
from lib_boss_sculptor import (
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_HARLEQUIN,
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    SculptBuffer,
    shade_sculpt_buffer,
)
from lib_item_sculptor import ItemSculptBuilder, build_item_palettes

ASSETS = ROOT / "assets"
EXPORTS = ROOT / "exports"

M1, M2, M3, M4, M5, M6 = 1, 2, 3, 4, 5, 6

# Band foot-row safety offsets for 96x96 and 112x112 boss cells
FOOT_FRAC_BY_BAND = (0.16, 0.21, 0.14)


def _cell_border_clipped(img: Image.Image) -> bool:
    a = np.asarray(img)[..., 3] > 0
    return bool(np.any(a[0, :]) or np.any(a[-1, :]) or np.any(a[:, 0]) or np.any(a[:, -1]))


def bake_single_boss_trio(
    boss_id: str,
    build_frame_fn: Callable[[ItemSculptBuilder, int, float], None],
    mat_palette_keys: dict[int, str],
    emissive_map: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    spec_mats: set[int] | None = None,
    frame_px: int = 96,
    base_scale: float = 1.0,
) -> tuple[Image.Image, Image.Image, Image.Image]:
    """Bake a full 12x24 Multi-Pitch boss texture trio with automatic zero-clip safety."""
    pals = build_item_palettes()
    ramps = {mid: pals[pk] for mid, pk in mat_palette_keys.items()}
    s_mats = set(spec_mats or {M1, M2})

    cols, rows = 12, 24
    alb_sheet = Image.new("RGBA", (cols * frame_px, rows * frame_px), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (cols * frame_px, rows * frame_px), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (cols * frame_px, rows * frame_px), (0, 0, 0, 0))

    # Pre-build the 12 animation column 3D scenes once (huge speedup: 12 builds vs 288!)
    col_scenes: list[ItemSculptBuilder] = []
    for c in range(cols):
        sc = ItemSculptBuilder()
        phase = (c % 4) / 4.0
        build_frame_fn(sc, c, phase)
        col_scenes.append(sc)

    # Determine safe global uniform scale so zero frames clip across all 24 views
    eff_scale = float(base_scale)
    for _try in range(5):
        clipped_probe = False
        for band_i, (_, _, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS):
            foot = frame_px * FOOT_FRAC_BY_BAND[band_i]
            for dir_i in (0, 2, 4, 6):
                yaw_deg = float(TURNAROUND_DIRS[dir_i][2])
                for c_probe in (0, 6, 8, 9, 10):
                    buf = SculptBuffer(frame_px, frame_px, pitch_deg=pitch_deg, foot_row_from_bottom=foot)
                    buf.set_camera_yaw(yaw_deg)
                    col_scenes[c_probe].render_transformed(buf, scale=eff_scale, min_capsule_r=0.0)
                    alb, _, _ = shade_sculpt_buffer(buf, ramps, emissive_mats=emissive_map, spec_mat_ids=s_mats)
                    if _cell_border_clipped(alb):
                        clipped_probe = True
                        break
                if clipped_probe:
                    break
            if clipped_probe:
                break
        if not clipped_probe:
            break
        eff_scale *= 0.88

    # Render all 24 rows x 12 cols with per-cell fallback shrink if any extreme frame touches border
    clip_cnt = 0
    for band_i, (_, _, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS):
        foot = frame_px * FOOT_FRAC_BY_BAND[band_i]
        for dir_i in range(8):
            row_i = band_i * 8 + dir_i
            yaw_deg = float(TURNAROUND_DIRS[dir_i][2])
            for c in range(cols):
                sc_c = col_scenes[c]
                cur_s = eff_scale
                alb = nrm = emi = None
                for _t2 in range(4):
                    buf = SculptBuffer(frame_px, frame_px, pitch_deg=pitch_deg, foot_row_from_bottom=foot)
                    buf.set_camera_yaw(yaw_deg)
                    sc_c.render_transformed(buf, scale=cur_s, min_capsule_r=0.0)
                    alb, nrm, emi = shade_sculpt_buffer(buf, ramps, emissive_mats=emissive_map, spec_mat_ids=s_mats)
                    if not _cell_border_clipped(alb):
                        break
                    cur_s *= 0.90
                assert alb is not None and nrm is not None and emi is not None
                if _cell_border_clipped(alb):
                    clip_cnt += 1
                alb_sheet.paste(alb, (c * frame_px, row_i * frame_px))
                nrm_sheet.paste(nrm, (c * frame_px, row_i * frame_px))
                emi_sheet.paste(emi, (c * frame_px, row_i * frame_px))

    assert clip_cnt == 0, f"Boss '{boss_id}' had {clip_cnt} clipped cells!"
    out_dir = ASSETS / "creatures"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_sheet.save(out_dir / f"{boss_id}_albedo.png")
    nrm_sheet.save(out_dir / f"{boss_id}_normal.png")
    emi_sheet.save(out_dir / f"{boss_id}_emissive.png")
    return alb_sheet, nrm_sheet, emi_sheet


def bake_boss_projectile_trio(
    proj_prefix: str,
    build_proj_fn: Callable[[ItemSculptBuilder, int], None],
    mat_palette_keys: dict[int, str],
    emissive_map: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    spec_mats: set[int] | None = None,
) -> Path:
    """Bake 6x8 (48x48) 8-dir x 6-frame animated Boss Pixel-PBR projectile trio."""
    pals = build_item_palettes()
    ramps = {mid: pals[pk] for mid, pk in mat_palette_keys.items()}
    s_mats = set(spec_mats or {M1, M2})
    fw = 48
    alb_s = Image.new("RGBA", (6 * fw, 8 * fw), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (6 * fw, 8 * fw), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (6 * fw, 8 * fw), (0, 0, 0, 0))

    col_scenes = []
    for c in range(6):
        sc = ItemSculptBuilder()
        build_proj_fn(sc, c)
        col_scenes.append(sc)

    for r in range(8):
        yaw_deg = float(TURNAROUND_DIRS[r][2])
        for c in range(6):
            cur_s = 1.0
            alb = nrm = emi = None
            for _t in range(4):
                buf = SculptBuffer(fw, fw, pitch_deg=12.0, foot_row_from_bottom=23.5)
                buf.set_camera_yaw(yaw_deg)
                col_scenes[c].render_transformed(buf, scale=cur_s, min_capsule_r=0.0)
                alb, nrm, emi = shade_sculpt_buffer(buf, ramps, emissive_mats=emissive_map, spec_mat_ids=s_mats)
                if not _cell_border_clipped(alb):
                    break
                cur_s *= 0.88
            assert alb is not None and nrm is not None and emi is not None
            alb_s.paste(alb, (c * fw, r * fw))
            nrm_s.paste(nrm, (c * fw, r * fw))
            emi_s.paste(emi, (c * fw, r * fw))

    out_dir = ASSETS / "vfx" / "boss_skills"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_s.save(out_dir / f"{proj_prefix}_albedo.png")
    nrm_s.save(out_dir / f"{proj_prefix}_normal.png")
    emi_s.save(out_dir / f"{proj_prefix}_emissive.png")
    return out_dir / f"{proj_prefix}_albedo.png"


def _load_boss_ui_font(size: int) -> ImageFont.ImageFont:
    for fp in (
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/tahoma.ttf",
    ):
        if Path(fp).exists():
            try:
                return ImageFont.truetype(fp, size)
            except Exception:
                pass
    return ImageFont.load_default()


def bake_boss_sigil_png(
    sigil_filename: str,
    primary_rgb: tuple[int, int, int],
    secondary_rgb: tuple[int, int, int],
    n_points: int = 8,
    gear_notches: int = 12,
    sigil_style: str = "star_gear",
) -> Path:
    """Bake a crisp 128x128 Pixel-Art Boss Arena Sigil strictly within r<=54.0 (>=9px transparent margin, 0 edge clips!)."""
    sz = 128
    cx = cy = 63.5
    yy, xx = np.mgrid[0:sz, 0:sz].astype(np.float32)
    dx, dy = xx - cx, yy - cy
    rr = np.hypot(dx, dy)
    ang = np.arctan2(dy, dx)

    img = np.zeros((sz, sz, 4), dtype=np.uint8)
    # Keep outermost tooth + halo strictly <= 54.0 so [0..9] and [118..127] are 100% transparent without hard shaving!
    tooth = np.where(np.cos(ang * gear_notches) > 0.25, 3.2, 0.0)
    m_outer = (rr >= 45.0) & (rr <= 49.0 + tooth)
    m_mid = (rr >= 32.0) & (rr <= 35.2)
    m_inner = (rr >= 13.5) & (rr <= 16.5)

    # Distinct motif layers by sigil_style
    m_motif = np.zeros((sz, sz), dtype=bool)
    if sigil_style == "clockwork_gear":
        # 12 Roman tick marks + bold clock hands (hour hand at -60 deg, minute hand at +35 deg) + inner escapement ring
        m_ticks = (np.abs(np.sin(ang * 6.0)) <= 0.055) & (rr >= 36.5) & (rr <= 44.5)
        a_hr = -math.pi / 3.0
        a_mn = 0.62
        proj_hr = dx * math.cos(a_hr) + dy * math.sin(a_hr)
        perp_hr = np.abs(-dx * math.sin(a_hr) + dy * math.cos(a_hr))
        proj_mn = dx * math.cos(a_mn) + dy * math.sin(a_mn)
        perp_mn = np.abs(-dx * math.sin(a_mn) + dy * math.cos(a_mn))
        m_hand_hr = (proj_hr >= -5.0) & (proj_hr <= 26.0) & (perp_hr <= 2.3)
        m_hand_mn = (proj_mn >= -6.0) & (proj_mn <= 39.0) & (perp_mn <= 1.7)
        m_inner_cog = (rr >= 22.0) & (rr <= 24.5 + np.where(np.cos(ang * 8.0) > 0.2, 2.2, 0.0))
        m_motif = m_ticks | m_hand_hr | m_hand_mn | m_inner_cog
    elif sigil_style == "railway_star":
        # Twin parallel horizontal railway tracks + wooden cross-ties + bold 8-point fiery blast star!
        m_rails = ((np.abs(np.abs(dy) - 11.5) <= 1.8) & (np.abs(dx) <= 43.0))
        m_ties = ((np.abs(dy) <= 16.5) & (((np.round(dx + 64) % 9) <= 2)) & (np.abs(dx) <= 41.0))
        r_burst = 26.0 + 18.0 * np.power(np.maximum(0.0, np.cos(ang * 4.0)), 4.0)
        m_burst = (np.abs(rr - r_burst) <= 2.1) & (rr >= 16.0) & (rr <= 45.0)
        m_motif = m_rails | m_ties | m_burst
    elif sigil_style == "tesla_coil":
        # Faraday cage octagonal inner ring + 6 jagged high-voltage lightning bolts radiating outward!
        r_cage = 26.0 + 3.0 * np.cos(ang * 6.0)
        m_cage = (np.abs(rr - r_cage) <= 2.0) & (rr >= 20.0) & (rr <= 32.0)
        zigzag = np.sin(rr * 0.55) * 0.14
        m_bolts = (np.abs(np.sin((ang + zigzag) * 3.0)) <= 0.065) & (rr >= 14.0) & (rr <= 45.0)
        m_nodes = np.zeros((sz, sz), dtype=bool)
        for ni in range(6):
            na = ni * math.tau / 6.0
            nx, ny = math.cos(na) * 38.0, math.sin(na) * 38.0
            m_nodes |= ((dx - nx) ** 2 + (dy - ny) ** 2 <= 16.0)
        m_motif = m_cage | m_bolts | m_nodes
    elif sigil_style == "mantis_prism":
        # Crossed neon cyber-scythe X-blades + sharp hexagonal prism lattice!
        m_x1 = (np.abs(dx - dy) <= 2.4) & (rr >= 10.0) & (rr <= 44.0)
        m_x2 = (np.abs(dx + dy) <= 2.4) & (rr >= 10.0) & (rr <= 44.0)
        a_hex = ((ang + math.pi) % (math.tau / 6.0)) - (math.pi / 6.0)
        r_hex = 38.0 * math.cos(math.pi / 6.0) / np.maximum(0.35, np.cos(a_hex))
        m_hex = (np.abs(rr - r_hex) <= 2.1) & (rr <= 44.0)
        m_motif = m_x1 | m_x2 | m_hex
    elif sigil_style == "frost_snowflake":
        # 6-point crystalline dendritic snowflake arms + barbed side branches + hexagonal crystal heart!
        m_arms = (np.abs(np.sin(ang * 3.0)) <= 0.055) & (rr >= 10.0) & (rr <= 46.5)
        m_barbs = np.zeros((sz, sz), dtype=bool)
        for bi in range(6):
            ba = bi * math.tau / 6.0
            ca, sa = math.cos(ba), math.sin(ba)
            px = dx * ca + dy * sa
            py = np.abs(-dx * sa + dy * ca)
            m_barbs |= ((px >= 18.0) & (px <= 42.0) & (np.abs(py - (px - 18.0) * 0.72) <= 1.8) & (py <= 13.0))
            m_barbs |= ((px >= 28.0) & (px <= 44.0) & (np.abs(py - (px - 28.0) * 0.75) <= 1.6) & (py <= 9.5))
        a_hex6 = ((ang + math.pi) % (math.tau / 6.0)) - (math.pi / 6.0)
        r_hex6 = 25.0 * math.cos(math.pi / 6.0) / np.maximum(0.35, np.cos(a_hex6))
        m_hex6 = (np.abs(rr - r_hex6) <= 1.9) & (rr <= 29.0)
        m_motif = m_arms | m_barbs | m_hex6
    elif sigil_style == "valkyrie_aegis_rune":
        # Hexagonal Nordic Valkyrie shield lattice + vertical winged spear cross + diamond boss runes!
        a_hex = ((ang + math.pi) % (math.tau / 6.0)) - (math.pi / 6.0)
        r_hex = 41.0 * math.cos(math.pi / 6.0) / np.maximum(0.35, np.cos(a_hex))
        m_hex = (np.abs(rr - r_hex) <= 2.3) & (rr <= 45.0)
        m_spear = ((np.abs(dx) <= 2.2) & (np.abs(dy) <= 44.0)) | ((np.abs(dy + 12.0) <= 2.1) & (np.abs(dx) <= 32.0))
        # Twin stylized wing chevrons flanking the spear
        m_wings = (np.abs(dx) >= 12.0) & (np.abs(dx) <= 36.0) & (np.abs(dy - (np.abs(dx) * 0.45 - 10.0)) <= 2.2)
        m_motif = m_hex | m_spear | m_wings
    elif sigil_style == "magma_hydra_sigil":
        # Triple serpentine hydra-fang triquetra + cracked volcanic caldera ring!
        m_tri = (np.abs(np.sin(ang * 1.5)) <= 0.085) & (rr >= 12.0) & (rr <= 45.5)
        r_fissure = 28.0 + 9.0 * np.sin(ang * 3.0) + 4.5 * np.cos(ang * 6.0)
        m_fissure = (np.abs(rr - r_fissure) <= 2.3) & (rr >= 15.0) & (rr <= 45.0)
        m_fangs = (rr >= 36.0) & (rr <= 43.0 + np.where(np.cos(ang * 9.0) > 0.4, 3.8, 0.0)) & (np.abs(np.cos(ang * 9.0)) > 0.35)
        m_motif = m_tri | m_fissure | m_fangs
    elif sigil_style == "phoenix_sun_sigil":
        # 12-ray sweeping flame-feather solar corona + twin soaring phoenix wing arcs!
        r_flame = 25.0 + 18.0 * np.power(np.maximum(0.0, np.cos(ang * 6.0 + np.sin(rr * 0.14) * 0.35)), 2.5)
        m_flame = (np.abs(rr - r_flame) <= 2.2) & (rr >= 14.0) & (rr <= 45.5)
        m_wings = (np.abs(dx) >= 10.0) & (np.abs(dx) <= 40.0) & (np.abs(dy + np.abs(dx) * 0.42 - 8.0) <= 2.3)
        m_wings2 = (np.abs(dx) >= 14.0) & (np.abs(dx) <= 36.0) & (np.abs(dy + np.abs(dx) * 0.25 + 2.0) <= 2.0)
        m_motif = m_flame | m_wings | m_wings2
    elif sigil_style == "bio_plague_sigil":
        # Classic 3-lobe alchemical biohazard trefoil + toxic alembic drop ring!
        m_lobes = np.zeros((sz, sz), dtype=bool)
        for li in range(3):
            la = li * math.tau / 3.0 - math.pi * 0.5
            lx, ly = math.cos(la) * 21.0, math.sin(la) * 21.0
            lr = np.hypot(dx - lx, dy - ly)
            m_lobes |= ((lr >= 11.5) & (lr <= 16.5))
        m_cut = (rr <= 10.5)
        m_trefoil = m_lobes & (~m_cut)
        m_tri = (np.abs(np.sin((ang + math.pi * 0.5) * 1.5)) <= 0.06) & (rr >= 24.0) & (rr <= 45.0)
        m_motif = m_trefoil | m_tri
    elif sigil_style == "worldtree_root_sigil":
        # Stylized Worldtree trunk + branching canopy arcs + 8 emerald leaf petals!
        m_trunk = (np.abs(dx) <= 3.0) & (dy >= -18.0) & (dy <= 34.0)
        m_branch = ((dy <= 4.0) & (dy >= -36.0) & (np.abs(np.abs(dx) - (4.0 - dy) * 0.72) <= 2.2) & (rr <= 43.0))
        m_roots = ((dy >= 16.0) & (dy <= 40.0) & (np.abs(np.abs(dx) - (dy - 16.0) * 1.15) <= 2.2) & (rr <= 44.0))
        r_leaf = 26.0 + 16.0 * np.power(np.maximum(0.0, np.cos(ang * 4.0)), 2.2)
        m_leaf = (np.abs(rr - r_leaf) <= 2.0) & (rr >= 18.0) & (rr <= 44.0)
        m_motif = m_trunk | m_branch | m_roots | m_leaf
    elif sigil_style == "abyssal_kraken_sigil":
        # 8 curling spiral kraken tentacle arms radiating around a glowing deep-sea anchor-trident compass!
        spiral_ang = ang - rr * 0.065
        m_tent = (np.abs(np.sin(spiral_ang * 4.0)) <= 0.14) & (rr >= 16.0) & (rr <= 45.0)
        m_trident = ((np.abs(dx) <= 2.2) & (np.abs(dy) <= 40.0)) | ((np.abs(dy + 12.0) <= 2.2) & (np.abs(dx) <= 18.0)) | ((np.abs(np.abs(dx) - 18.0) <= 2.1) & (dy >= -32.0) & (dy <= -10.0))
        m_motif = m_tent | m_trident
    elif sigil_style == "solar_obelisk_sigil":
        # Pharaoh pyramid triangle + Egyptian Eye-of-Ra almond & 12 razor solar rays!
        m_pyr_l = (dy >= -34.0) & (dy <= 28.0) & (np.abs(np.abs(dx) - (dy + 34.0) * 0.58) <= 2.3)
        m_pyr_b = (np.abs(dy - 28.0) <= 2.3) & (np.abs(dx) <= 36.0)
        m_eye = (np.abs((dy + 2.0) ** 2 * 2.4 + dx ** 2 - 220.0) <= 42.0) & (np.abs(dx) <= 18.0)
        r_sun = 28.0 + 16.5 * np.power(np.maximum(0.0, np.cos(ang * 6.0)), 3.0)
        m_sun = (np.abs(rr - r_sun) <= 2.0) & (rr >= 24.0) & (rr <= 45.5)
        m_motif = m_pyr_l | m_pyr_b | m_eye | m_sun
    elif sigil_style == "crimson_bat_sigil":
        # Gothic blood-moon crescent + twin scalloped vampire bat wings + central fanged cross!
        m_moon = (rr >= 26.0) & (rr <= 42.0) & (np.hypot(dx - 8.0, dy + 6.0) >= 31.0)
        m_wing_top = (np.abs(dx) >= 8.0) & (np.abs(dx) <= 41.0) & (np.abs(dy + 14.0 - np.abs(dx) * 0.38 - np.sin(np.abs(dx) * 0.25) * 4.5) <= 2.4)
        m_wing_bot = (np.abs(dx) >= 10.0) & (np.abs(dx) <= 39.0) & (np.abs(dy - 8.0 + np.abs(dx) * 0.16 + np.abs(np.sin(np.abs(dx) * 0.35)) * 5.0) <= 2.2)
        m_cross = ((np.abs(dx) <= 2.2) & (np.abs(dy) <= 36.0)) | ((np.abs(dy + 10.0) <= 2.2) & (np.abs(dx) <= 22.0))
        m_motif = m_moon | m_wing_top | m_wing_bot | m_cross
    elif sigil_style == "storm_compass_sigil":
        # 8-point nautical skyship compass rose + counter-swirling tempest cyclone arcs!
        r_comp = 18.0 + 26.0 * np.power(np.maximum(0.0, np.cos(ang * 4.0)), 4.0)
        r_sub = 16.0 + 18.0 * np.power(np.maximum(0.0, np.cos((ang + math.pi * 0.25) * 4.0)), 4.0)
        m_comp = ((np.abs(rr - r_comp) <= 2.1) | (np.abs(rr - r_sub) <= 1.8)) & (rr >= 13.0) & (rr <= 45.5)
        swirl = ang + rr * 0.085
        m_swirl = (np.abs(np.sin(swirl * 2.0)) <= 0.09) & (rr >= 22.0) & (rr <= 44.0)
        m_motif = m_comp | m_swirl
    elif sigil_style == "astral_lyre_sigil":
        # Celestial golden lyre (curved outer horns, crossbar, 5 strings) + orbital star notes!
        m_horns = (dy >= -32.0) & (dy <= 26.0) & (np.abs(np.abs(dx) - (16.0 + 9.0 * np.sin((dy + 20.0) * 0.09))) <= 2.4)
        m_bars = ((np.abs(dy + 26.0) <= 2.3) & (np.abs(dx) <= 26.0)) | ((np.abs(dy - 24.0) <= 2.5) & (np.abs(dx) <= 20.0))
        m_strings = (dy >= -26.0) & (dy <= 24.0) & (np.abs(dx) <= 13.0) & ((np.round(np.abs(dx)) % 6) <= 1)
        m_orbs = np.zeros((sz, sz), dtype=bool)
        for ni in range(8):
            na = ni * math.tau / 8.0
            nx, ny = math.cos(na) * 39.0, math.sin(na) * 39.0
            m_orbs |= ((dx - nx) ** 2 + (dy - ny) ** 2 <= 12.0)
        m_motif = m_horns | m_bars | m_strings | m_orbs
    elif sigil_style == "necro_rune_sigil":
        # Dual inverted necromancer hexagram + twin crossed soul-scythe arcs & 6 phylactery nodes!
        a_t1 = ((ang + math.pi * 0.5) % (math.tau / 3.0)) - (math.pi / 3.0)
        a_t2 = ((ang - math.pi * 0.5) % (math.tau / 3.0)) - (math.pi / 3.0)
        r_t1 = 41.0 * math.cos(math.pi / 3.0) / np.maximum(0.28, np.cos(a_t1))
        r_t2 = 41.0 * math.cos(math.pi / 3.0) / np.maximum(0.28, np.cos(a_t2))
        m_hex_star = ((np.abs(rr - r_t1) <= 2.0) | (np.abs(rr - r_t2) <= 2.0)) & (rr <= 44.5)
        m_scythes = (np.abs(np.abs(dx) - np.abs(dy)) <= 2.0) & (rr >= 10.0) & (rr <= 34.0)
        m_nodes = np.zeros((sz, sz), dtype=bool)
        for ni in range(6):
            na = ni * math.tau / 6.0 + math.pi / 6.0
            nx, ny = math.cos(na) * 39.0, math.sin(na) * 39.0
            m_nodes |= ((dx - nx) ** 2 + (dy - ny) ** 2 <= 13.0)
        m_motif = m_hex_star | m_scythes | m_nodes
    elif sigil_style == "radiant_cross_sigil":
        # Flared Templar Maltese cross + twin seraphic wing arcs + 8 cathedral sunburst rays!
        m_v = (np.abs(dx) <= (2.4 + np.abs(dy) * 0.22)) & (np.abs(dx) >= (np.abs(dy) * 0.22 - 0.8)) & (np.abs(dy) >= 10.0) & (np.abs(dy) <= 42.0)
        m_h = (np.abs(dy) <= (2.4 + np.abs(dx) * 0.22)) & (np.abs(dy) >= (np.abs(dx) * 0.22 - 0.8)) & (np.abs(dx) >= 10.0) & (np.abs(dx) <= 42.0)
        m_core_x = ((np.abs(dx) <= 2.5) & (np.abs(dy) <= 42.0)) | ((np.abs(dy) <= 2.5) & (np.abs(dx) <= 42.0))
        m_diag = (np.abs(np.abs(dx) - np.abs(dy)) <= 1.8) & (rr >= 16.0) & (rr <= 44.0)
        m_motif = m_v | m_h | m_core_x | m_diag
    elif sigil_style == "quantum_hourglass_sigil":
        # Precision chrono-hourglass cone + 3 tilted quantum orbital ellipses!
        m_hg_diag = (np.abs(dy) <= 34.0) & (np.abs(np.abs(dx) - np.abs(dy) * 0.72) <= 2.2)
        m_hg_caps = (np.abs(np.abs(dy) - 34.0) <= 2.3) & (np.abs(dx) <= 26.0)
        m_orbits = np.zeros((sz, sz), dtype=bool)
        for oa in (0.0, math.pi / 3.0, -math.pi / 3.0):
            ca, sa = math.cos(oa), math.sin(oa)
            ex = dx * ca + dy * sa
            ey = -dx * sa + dy * ca
            el = np.hypot(ex / 42.0, ey / 16.5)
            m_orbits |= (np.abs(el - 1.0) <= 0.085) & (rr <= 44.5)
        m_motif = m_hg_diag | m_hg_caps | m_orbits
    elif sigil_style == "void_vortex_sigil":
        # Black-hole accretion spiral arms + cosmic devourer Ouroboros jaws!
        sp1 = ang + np.log1p(rr * 0.28) * 2.2
        m_sp = (np.abs(np.sin(sp1 * 3.0)) <= 0.14) & (rr >= 14.0) & (rr <= 45.0)
        m_jaws = (rr >= 35.0) & (rr <= 42.5 + np.where(np.cos(ang * 12.0) > 0.25, 3.8, 0.0)) & (np.cos(ang * 12.0) > 0.15)
        m_lens = (np.abs(rr - 24.0) <= 2.2) & (np.abs(np.cos(ang * 2.0)) >= 0.35)
        m_motif = m_sp | m_jaws | m_lens
    elif sigil_style == "omega_architect_sigil":
        # Monumental Omega archway + sacred geometric octagon-star lattice + 12 cosmic gear spokes!
        m_om_arc = (rr >= 24.0) & (rr <= 29.0) & (dy <= 18.0)
        m_om_feet = (np.abs(dy - 21.0) <= 2.6) & (np.abs(dx) >= 13.0) & (np.abs(dx) <= 34.0)
        m_om_legs = (dy >= 14.0) & (dy <= 23.0) & (np.abs(np.abs(dx) - 16.0) <= 2.4)
        a_oct = ((ang + math.pi) % (math.tau / 8.0)) - (math.pi / 8.0)
        r_oct = 41.5 * math.cos(math.pi / 8.0) / np.maximum(0.35, np.cos(a_oct))
        m_oct = (np.abs(rr - r_oct) <= 2.0) & (rr <= 45.0)
        m_spokes = (np.abs(np.sin(ang * 6.0)) <= 0.055) & (rr >= 30.0) & (rr <= 45.5)
        m_motif = m_om_arc | m_om_feet | m_om_legs | m_oct | m_spokes
    else:
        eff_pts = max(4, min(8, n_points))
        a_mod = ((ang + math.pi) % (math.tau / eff_pts)) - (math.pi / eff_pts)
        r_star = 42.5 * math.cos(math.pi / eff_pts) / np.maximum(0.32, np.cos(a_mod))
        m_star = (np.abs(rr - r_star) <= 1.9) & (rr <= 46.5) & (rr >= 16.0)
        m_spoke = (np.abs(np.sin(ang * (eff_pts * 0.5))) <= 0.065) & (rr >= 16.0) & (rr <= 45.5)
        m_motif = m_star | m_spoke

    p_hi = tuple(min(255, int(c * 1.22 + 20)) for c in primary_rgb)
    s_hi = tuple(min(255, int(c * 1.18 + 18)) for c in secondary_rgb)
    ink = (18, 12, 28, 232)

    # Dark crisp halo strictly <= 54.0 radius (zero edge clips!)
    m_halo = ((rr >= 43.4) & (rr <= 50.6 + tooth)) | ((rr >= 30.6) & (rr <= 36.6)) | ((rr >= 12.0) & (rr <= 18.0))
    img[m_halo] = ink
    img[m_outer] = (*primary_rgb, 245)
    img[m_motif] = (*s_hi, 238)
    img[m_mid] = (*p_hi, 248)
    img[m_inner] = (*s_hi, 255)
    img[rr <= 6.8] = (*p_hi, 255)
    # Guarantee clean 6px safety border (already empty because rr<=53.8!)
    img[:6, :] = 0
    img[-6:, :] = 0
    img[:, :6] = 0
    img[:, -6:] = 0

    out_p = ASSETS / "vfx" / "boss_skills" / sigil_filename
    out_p.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(img, "RGBA").save(out_p)
    return out_p


def render_boss_batch_turnaround_board(
    batch_num: int,
    boss_entries: list[tuple[str, str, int, Image.Image, Image.Image, Image.Image, Path, Path]],
) -> Path:
    """Render composite visual QA board showing 8 Yaw x 3 Pitch + Attack Cols + Normal/Emissive + Proj/Sigil."""
    EXPORTS.mkdir(parents=True, exist_ok=True)
    bw = 1640
    row_h = 460
    bh = 56 + len(boss_entries) * row_h
    board = Image.new("RGBA", (bw, bh), (20, 22, 36, 255))
    dr = ImageDraw.Draw(board)
    font_hdr = _load_boss_ui_font(15)
    font_sub = _load_boss_ui_font(13)
    dr.rectangle((0, 0, bw, 44), fill=(12, 14, 24, 255))
    dr.text(
        (20, 12),
        f"AETHERFALL 3D2D — LÔ {batch_num:02d} BOSS MỚI 24 GÓC ĐA NGHIÊNG (8 YAW × 3 PITCH + ĐÒN ĐÁNH + NRM/EMI + ĐẠN + PHÁP TRẬN)",
        fill=(255, 226, 142, 255),
        font=font_hdr,
    )

    for bi, (bid, bname, fw, alb_s, nrm_s, emi_s, proj_p, sigil_p) in enumerate(boss_entries):
        y0 = 54 + bi * row_h
        dr.rectangle((14, y0, bw - 14, y0 + row_h - 10), fill=(28, 32, 48, 255), outline=(84, 96, 132, 255))
        dr.text((26, y0 + 6), f"[{bid}] {bname} (12×24 ô {fw}×{fw}, 0 ô chạm mép)", fill=(156, 236, 255, 255), font=font_sub)
        disp = 116
        # Row 1: 8 Yaw views (Band 0 Level +8.5 deg, Col 0) + 4 Attack/Ultimate Cols (8..11 Front)
        for d in range(8):
            x = 26 + d * (disp + 8)
            y = y0 + 32
            dr.rectangle((x, y, x + disp + 2, y + disp + 2), fill=(40, 44, 66, 255), outline=(74, 84, 114, 255))
            crop = alb_s.crop((0, d * fw, fw, (d + 1) * fw)).resize((disp, disp), Image.Resampling.NEAREST)
            board.alpha_composite(crop, (x + 1, y + 1))
            dr.text((x + 4, y + disp + 4), f"Y{d}:L0", fill=(196, 210, 236, 255))
        for k, ac in enumerate((8, 9, 10, 11)):
            x = 26 + (8 + k) * (disp + 8)
            y = y0 + 32
            dr.rectangle((x, y, x + disp + 2, y + disp + 2), fill=(48, 36, 56, 255), outline=(146, 92, 128, 255))
            crop = alb_s.crop((ac * fw, 0, (ac + 1) * fw, fw)).resize((disp, disp), Image.Resampling.NEAREST)
            board.alpha_composite(crop, (x + 1, y + 1))
            dr.text((x + 4, y + disp + 4), f"ATK:{ac}", fill=(255, 186, 212, 255))

        # Row 2: Top Pitch Band 1 (+28 deg, 4 dirs), Low Pitch Band 2 (-16 deg, 4 dirs), Normal, Emissive, Proj, Sigil
        y2 = y0 + 186
        samples2: list[tuple[str, Image.Image]] = []
        for d_p in (0, 1, 2, 4):
            samples2.append((f"TOP+28:Y{d_p}", alb_s.crop((0, (8 + d_p) * fw, fw, (9 + d_p) * fw))))
        for d_p in (0, 1, 2, 4):
            samples2.append((f"LOW-16:Y{d_p}", alb_s.crop((0, (16 + d_p) * fw, fw, (17 + d_p) * fw))))
        samples2.append(("3D NRM", nrm_s.crop((0, 0, fw, fw))))
        samples2.append(("HDR EMI", emi_s.crop((10 * fw, 0, 11 * fw, fw))))
        if proj_p.exists():
            p_im = Image.open(proj_p).convert("RGBA")
            samples2.append(("PROJ 48px", p_im.crop((0, 0, 48, 48))))
        if sigil_p.exists():
            samples2.append(("SIGIL 128px", Image.open(sigil_p).convert("RGBA")))

        for si, (lbl, im_c) in enumerate(samples2[:12]):
            x = 26 + si * (disp + 8)
            dr.rectangle((x, y2, x + disp + 2, y2 + disp + 2), fill=(36, 40, 58, 255), outline=(82, 92, 124, 255))
            board.alpha_composite(im_c.resize((disp, disp), Image.Resampling.NEAREST), (x + 1, y2 + 1))
            dr.text((x + 4, y2 + disp + 4), lbl, fill=(214, 224, 246, 255))

    out_p = EXPORTS / f"turnaround_boss_batch_{batch_num:02d}.png"
    board.save(out_p)
    return out_p
