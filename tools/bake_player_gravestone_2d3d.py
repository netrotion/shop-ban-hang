"""
True 2D3D / HD-2D Multi-Pitch (8 Yaw x 3 Pitch = 24 Views) x 4-Frame Animated
Player Memorial Gravestone Baker for Godot 4.4+ Forward+ (32 texels/m).

Outputs synchronized Pixel-PBR texture trio (256x1536 = 4 cols x 24 rows of 64x64):
  - assets/vfx/prop_player_gravestone_albedo.png
  - assets/vfx/prop_player_gravestone_normal.png
  - assets/vfx/prop_player_gravestone_emissive.png
  - exports/turnaround_player_gravestone_2d3d.png (Visual QA turnaround board)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
LIB_DIR = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
sys.path.insert(0, str(LIB_DIR))

from lib_pixel_pbr import (  # noqa: E402
    CHARACTER_PITCH_BANDS,
    TURNAROUND_DIRS,
    OrthoPixelBuffer,
    make_6tone_ramp,
    rot_x,
    rot_y,
    rot_z,
    shade_ortho_buffer,
)

ASSETS_VFX = ROOT / "assets" / "vfx"
EXPORTS = ROOT / "exports"

# Material IDs
MAT_GRANITE = 1       # Weathered cool silver-blue granite headstone
MAT_DARK_STONE = 2    # Deep stepped slate plinth & rear carvings
MAT_BASALT = 3        # Recessed dark epitaph plaque
MAT_GOLD_CROSS = 4    # Embossed golden-bronze relief cross & sword guard
MAT_MOSS = 5          # Lush creeping emerald moss & meadow turf
MAT_SOIL = 6          # Fresh dark earthy burial mound
MAT_STEEL = 7         # Fallen adventurer's planted tribute blade
MAT_LEATHER = 8       # Sword grip wrap
MAT_WAX = 9           # Warm ivory memorial candle
MAT_FLOWER_GOLD = 10  # Tiny warm marigold memorial blossoms
MAT_FLOWER_ROSE = 11  # Tiny soft rose memorial blossoms
MAT_FLAME_EMI = 12    # Flickering candle flame (emissive, tintable)
MAT_WISP_EMI = 13     # Drifting soul-wisps (emissive, tintable)
MAT_GEM_EMI = 14      # Glowing soul-gem in center of cross (emissive, tintable)

RAMPS: dict[int, list[tuple[int, int, int]]] = {
    MAT_GRANITE: make_6tone_ramp("#383d54", "#555d78", "#7983a3", "#a2adc9", "#cad4eb", "#eef4ff"),
    MAT_DARK_STONE: make_6tone_ramp("#1f2233", "#31364d", "#474f6b", "#626c8c", "#838fb0", "#a6b3d4"),
    MAT_BASALT: make_6tone_ramp("#141624", "#1e2236", "#2c314a", "#3d4463", "#525b80", "#6a759e"),
    MAT_GOLD_CROSS: make_6tone_ramp("#5c3812", "#945e1c", "#cf8e2d", "#f5c24c", "#ffea8f", "#fffbe0"),
    MAT_MOSS: make_6tone_ramp("#183828", "#265c3b", "#3c854c", "#5eb35e", "#8ee072", "#c8ff9e"),
    MAT_SOIL: make_6tone_ramp("#261714", "#40261d", "#5e3928", "#7d4f38", "#9c684b", "#b88263"),
    MAT_STEEL: make_6tone_ramp("#303a52", "#4e5d7d", "#788cb3", "#a8bde0", "#d9e7ff", "#ffffff"),
    MAT_LEATHER: make_6tone_ramp("#2e1612", "#4f251b", "#753927", "#9c5138", "#bf6e4e", "#d98d6c"),
    MAT_WAX: make_6tone_ramp("#7a685c", "#a8937e", "#d4bfa3", "#ede0c7", "#faf2e1", "#ffffff"),
    MAT_FLOWER_GOLD: make_6tone_ramp("#7a4a12", "#bd7a1c", "#f0b02e", "#ffd759", "#fff199", "#ffffff"),
    MAT_FLOWER_ROSE: make_6tone_ramp("#6b2238", "#a83856", "#de597a", "#ff87a3", "#ffbdd0", "#ffe8f0"),
    MAT_FLAME_EMI: make_6tone_ramp("#d9d0b8", "#f0e8d0", "#faf5e6", "#ffffff", "#ffffff", "#ffffff"),
    MAT_WISP_EMI: make_6tone_ramp("#d4dce8", "#e6eef8", "#f4f8ff", "#ffffff", "#ffffff", "#ffffff"),
    MAT_GEM_EMI: make_6tone_ramp("#dce4f0", "#eef4ff", "#fafdff", "#ffffff", "#ffffff", "#ffffff"),
}

# Neutral warm-white/bright-white emissive cores so char_2d3d_pbr.gdshader `emissive_tint`
# can cleanly color each player's candle flame, soul-wisps, and cross gem by their hero accent!
EMISSIVE_MATS: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]] = {
    MAT_FLAME_EMI: ((255, 255, 245), (255, 232, 185)),
    MAT_WISP_EMI: ((255, 255, 255), (228, 244, 255)),
    MAT_GEM_EMI: ((255, 255, 250), (235, 246, 255)),
}

PITCH_FOOT_ROWS: dict[str, float] = {
    "level": 9.0,
    "top_tilt": 11.5,
    "low_tilt": 7.5,
}


def build_gravestone_cell(yaw_deg: float, pitch_deg: float, foot_row: float, frame_idx: int) -> tuple[Image.Image, Image.Image, Image.Image]:
    """Sculpt one 64x64 cell of the True 2D3D Player Memorial Gravestone."""
    buf = OrthoPixelBuffer(64, 64, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
    buf.set_camera_angles(yaw_deg, pitch_deg)
    phase = float(frame_idx) * (math.tau / 4.0)

    # ------------------------------------------------------------------
    # 1. Fresh Burial Earth Mound + Sculpted Mossy Turf & Wildflowers
    # ------------------------------------------------------------------
    buf.add_ellipsoid((0.0, 1.5, 2.0), (13.8, 3.6, 8.6), MAT_SOIL, 10, clip_y_local=(-1.5, 4.0))
    buf.add_ellipsoid((-3.5, 1.8, 4.2), (7.6, 2.8, 5.2), MAT_SOIL, 11, clip_y_local=(-1.2, 3.2))
    buf.add_ellipsoid((3.8, 1.6, 4.0), (7.2, 2.5, 4.9), MAT_SOIL, 12, clip_y_local=(-1.2, 3.0))

    # Flanking emerald mossy meadow sod clumps
    turf_clumps = [
        ((-11.8, 1.7, 2.6), (4.6, 2.3, 4.0), 14),
        ((11.6, 1.6, 2.2), (4.5, 2.2, 3.8), 15),
        ((-9.2, 1.5, -4.6), (4.8, 2.1, 3.8), 16),
        ((9.5, 1.5, -4.4), (4.6, 2.1, 3.6), 17),
        ((-4.2, 1.4, 7.6), (4.4, 1.8, 2.9), 18),
        ((4.5, 1.4, 7.2), (4.0, 1.7, 2.8), 19),
    ]
    for ctr, rad, pid in turf_clumps:
        buf.add_ellipsoid(ctr, rad, MAT_MOSS, pid, clip_y_local=(-1.0, 2.8))

    # Scattered chiseled river pebbles around base
    pebbles = [
        ((-7.6, 1.4, 7.2), (2.0, 1.2, 1.6), 20),
        ((8.4, 1.3, 6.4), (1.8, 1.1, 1.5), 21),
        ((-14.2, 1.2, -1.2), (1.7, 1.0, 1.5), 22),
        ((13.8, 1.2, -2.0), (1.6, 1.0, 1.4), 23),
    ]
    for ctr, rad, pid in pebbles:
        buf.add_ellipsoid(ctr, rad, MAT_DARK_STONE, pid)

    # Tiny memorial wildflowers tucked into the mossy base
    flowers = [
        ((-9.4, 3.2, 5.2), 1.15, MAT_FLOWER_GOLD, 24),
        ((-11.2, 3.0, 3.8), 1.05, MAT_FLOWER_ROSE, 25),
        ((6.4, 2.9, 6.8), 1.10, MAT_FLOWER_ROSE, 26),
        ((8.2, 2.8, 5.4), 1.00, MAT_FLOWER_GOLD, 27),
        ((-6.8, 2.7, -5.6), 1.05, MAT_FLOWER_GOLD, 28),
    ]
    for ctr, r_fl, m_fl, pid in flowers:
        buf.add_ellipsoid(ctr, (r_fl, r_fl * 0.85, r_fl), m_fl, pid)

    # ------------------------------------------------------------------
    # 2. Stepped Chiseled Slate Plinth (2 Tiers)
    # ------------------------------------------------------------------
    buf.add_obb((0.0, 3.2, -0.4), (12.8, 1.8, 5.4), MAT_DARK_STONE, 30)
    buf.add_obb((0.0, 5.7, -0.4), (10.6, 1.2, 4.4), MAT_DARK_STONE, 31)
    # Rounded plinth corner bevel pills for crisp 3D normal catches
    for sx in (-12.5, 12.5):
        buf.add_tapered_capsule((sx, 1.6, -4.8), (sx, 4.6, -4.8), 1.0, 0.9, MAT_DARK_STONE, 32)
        buf.add_tapered_capsule((sx, 1.6, 4.0), (sx, 4.6, 4.0), 1.0, 0.9, MAT_DARK_STONE, 33)

    # ------------------------------------------------------------------
    # 3. Weathered Gothic Arched Granite Headstone + Pilasters + Crown
    # ------------------------------------------------------------------
    # Main vertical granite body
    buf.add_obb((0.0, 17.5, -0.5), (8.8, 10.8, 3.1), MAT_GRANITE, 40)
    # Beveled stone side pilasters (softens 90-deg edges and sculpts 3D normals!)
    for sx, pid in ((-8.7, 41), (8.7, 42)):
        buf.add_tapered_capsule((sx, 7.2, -0.5), (sx, 27.6, -0.5), 1.9, 1.75, MAT_GRANITE, pid)
    # Carved stone side shoulders (Gothic stepped flare)
    buf.add_obb((0.0, 26.8, -0.5), (9.8, 1.4, 3.35), MAT_GRANITE, 43)
    # Smooth Gothic arched crown dome
    buf.add_ellipsoid((0.0, 27.6, -0.5), (9.2, 7.4, 3.35), MAT_GRANITE, 44, clip_y_local=(-0.6, 8.0))
    # Subtle stepped apex keystone & crowning stone cross finial (up to y = 39.2)
    buf.add_obb((0.0, 34.4, -0.5), (2.6, 1.4, 1.8), MAT_DARK_STONE, 45)
    buf.add_obb((0.0, 37.2, -0.5), (1.15, 2.35, 1.05), MAT_GRANITE, 46)
    buf.add_obb((0.0, 37.7, -0.5), (2.75, 0.95, 1.05), MAT_GRANITE, 47)

    # Recessed dark basalt epitaph plaque (front) & carved rear tablet (back)
    buf.add_obb((0.0, 17.6, 2.45), (6.4, 8.6, 0.45), MAT_BASALT, 50)
    buf.add_obb((0.0, 17.6, -3.45), (6.0, 8.0, 0.40), MAT_DARK_STONE, 51)

    # Embossed Golden-Bronze Gothic/Celtic Relief Cross on front face
    buf.add_obb((0.0, 24.4, 3.05), (1.15, 4.3, 0.65), MAT_GOLD_CROSS, 52)
    buf.add_obb((0.0, 25.8, 3.05), (3.45, 1.05, 0.65), MAT_GOLD_CROSS, 53)
    # Glowing center soul-gem set into cross intersection
    buf.add_ellipsoid((0.0, 25.8, 3.65), (1.05, 1.05, 0.75), MAT_GEM_EMI, 54)

    # Carved rear stone cross relief (visible when player orbits camera behind the gravestone!)
    buf.add_obb((0.0, 21.8, -3.85), (1.05, 4.6, 0.45), MAT_GRANITE, 55)
    buf.add_obb((0.0, 23.2, -3.85), (3.1, 0.95, 0.45), MAT_GRANITE, 56)

    # Creeping asymmetric emerald moss over upper-left Gothic arch & right plinth corner
    moss_patches = [
        ((-6.8, 30.8, 0.8), (3.6, 2.3, 2.8), 60),
        ((-8.6, 28.2, 0.4), (2.6, 2.6, 2.6), 61),
        ((-4.2, 33.0, -0.2), (3.0, 1.8, 2.5), 62),
        ((-8.2, 24.8, 1.6), (1.8, 2.4, 1.8), 63),
        ((7.8, 7.6, 2.4), (2.8, 1.7, 2.2), 64),
        ((6.4, 29.8, -2.2), (2.8, 2.0, 2.0), 65),
    ]
    for ctr, rad, pid in moss_patches:
        buf.add_ellipsoid(ctr, rad, MAT_MOSS, pid)

    # ------------------------------------------------------------------
    # 4. Fallen Adventurer's Planted Broken Tribute Sword (Left Mound)
    # ------------------------------------------------------------------
    # Angled diagonally into the mossy turf on left side (x ~ -12..-15)
    sw_rot = rot_z(18.0) @ rot_y(-22.0)
    # Blade emerging from turf up to guard
    buf.add_chiseled_blade(
        (-11.4, 2.6, 2.4),
        (-13.6, 12.0, 2.8),
        half_w=1.25,
        half_t=0.55,
        mat_id=MAT_STEEL,
        part_id=70,
        side_hint=(1.0, 0.0, 0.35),
        mid_t=0.55,
        flare_mid=1.05,
    )
    # Golden-bronze crossguard
    buf.add_obb((-13.7, 12.2, 2.85), (3.1, 0.85, 0.95), MAT_GOLD_CROSS, 71, local_rot=sw_rot)
    # Wrapped leather grip
    buf.add_tapered_capsule((-13.8, 12.6, 2.85), (-14.9, 16.5, 3.05), 0.78, 0.72, MAT_LEATHER, 72)
    # Golden pommel sphere
    buf.add_ellipsoid((-15.1, 17.1, 3.1), (1.25, 1.25, 1.15), MAT_GOLD_CROSS, 73)

    # ------------------------------------------------------------------
    # 5. Memorial Wax Candle + 4-Frame Animated Flickering Flame & Wisps
    # ------------------------------------------------------------------
    cx, cz = 9.4, 3.2
    buf.add_tapered_capsule((cx, 4.6, cz), (cx, 10.0, cz), 1.65, 1.48, MAT_WAX, 80, flat_caps=True)
    # Melted wax drip collar
    buf.add_ellipsoid((cx, 9.7, cz), (1.85, 0.95, 1.85), MAT_WAX, 81)

    # 4-frame animated flickering flame (sways subtly left/right and stretches vertically)
    fl_sway = math.sin(phase) * 0.55
    fl_h = 2.55 + 0.42 * math.cos(phase * 2.0)
    fl_w = 1.28 - 0.14 * math.cos(phase * 2.0)
    buf.add_ellipsoid((cx + fl_sway * 0.45, 11.4 + fl_h * 0.35, cz), (fl_w, fl_h, fl_w), MAT_FLAME_EMI, 82)
    buf.add_ellipsoid((cx + fl_sway, 12.9 + fl_h * 0.65, cz), (fl_w * 0.58, fl_h * 0.65, fl_w * 0.58), MAT_FLAME_EMI, 83)

    # 2 gently drifting glowing pixel soul-wisps orbiting high beside the Gothic arch
    w1_ang = phase + 0.55
    w1_x = 12.6 + math.cos(w1_ang) * 1.4
    w1_y = 24.5 + math.sin(w1_ang) * 2.6
    w1_z = 2.6 + math.sin(w1_ang) * 1.4
    buf.add_ellipsoid((w1_x, w1_y, w1_z), (1.35, 1.55, 1.35), MAT_WISP_EMI, 84)
    buf.add_ellipsoid((w1_x - 0.3, w1_y - 1.5, w1_z), (0.72, 0.95, 0.72), MAT_WISP_EMI, 85)

    w2_ang = phase + 3.45
    w2_x = -11.4 + math.cos(w2_ang) * 1.3
    w2_y = 32.0 + math.sin(w2_ang) * 2.2
    w2_z = -1.2 + math.cos(w2_ang) * 1.6
    buf.add_ellipsoid((w2_x, w2_y, w2_z), (1.15, 1.30, 1.15), MAT_WISP_EMI, 86)

    # ------------------------------------------------------------------
    # 6. Post-Paint Pixel Epitaph Runes & Weathered Granite Grain
    # ------------------------------------------------------------------
    def _post_paint(albedo: np.ndarray, emissive: np.ndarray, b: OrthoPixelBuffer) -> None:
        h, w, _ = albedo.shape
        # Subtle deterministic pixel stone weathering dither on granite & plinth
        yy, xx = np.mgrid[0:h, 0:w]
        hash_p = ((xx * 37 + yy * 91 + 17) ^ (xx * 13 - yy * 29)) & 31
        stone_m = (b.mat == MAT_GRANITE) | (b.mat == MAT_DARK_STONE)
        dark_speck = stone_m & (hash_p == 3)
        lit_speck = (b.mat == MAT_GRANITE) & (hash_p == 19)
        if np.any(dark_speck):
            albedo[dark_speck, :3] = np.clip(albedo[dark_speck, :3].astype(np.int32) - 18, 12, 255).astype(np.uint8)
        if np.any(lit_speck):
            albedo[lit_speck, :3] = np.clip(albedo[lit_speck, :3].astype(np.int32) + 14, 12, 255).astype(np.uint8)

        # Crisp etched epitaph horizontal rune lines on front basalt plaque when visible
        if abs(yaw_deg) <= 60.0:
            bas_m = b.mat == MAT_BASALT
            if np.any(bas_m):
                ys_b, xs_b = np.where(bas_m)
                x_min, x_max = int(xs_b.min()), int(xs_b.max())
                y_min, y_max = int(ys_b.min()), int(ys_b.max())
                # Draw 3 tidy carved pixel inscription lines in the lower half of the basalt plaque
                if x_max - x_min >= 5 and y_max - y_min >= 8:
                    line_ys = [
                        y_max - 6,
                        y_max - 4,
                        y_max - 2,
                    ]
                    for li, ly in enumerate(line_ys):
                        if 1 <= ly < h - 1:
                            pad_x = 2 if li != 1 else 1
                            for lx in range(x_min + pad_x, x_max - pad_x + 1):
                                if bas_m[ly, lx] and ((lx + li) % 3 != 0):
                                    albedo[ly, lx, :3] = np.array([154, 166, 198], dtype=np.uint8)

    return shade_ortho_buffer(
        buf,
        RAMPS,
        emissive_mats=EMISSIVE_MATS,
        spec_mat_ids={MAT_GOLD_CROSS, MAT_STEEL},
        outline_ink=(18, 14, 24),
        post_paint_fn=_post_paint,
    )


def bake_all() -> None:
    ASSETS_VFX.mkdir(parents=True, exist_ok=True)
    EXPORTS.mkdir(parents=True, exist_ok=True)

    cell_w, cell_h = 64, 64
    hframes = 4
    vframes = 24  # 3 Pitch Bands x 8 Turnaround Yaws

    alb_sheet = Image.new("RGBA", (cell_w * hframes, cell_h * vframes), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (cell_w * hframes, cell_h * vframes), (128, 128, 255, 255))
    emi_sheet = Image.new("RGBA", (cell_w * hframes, cell_h * vframes), (0, 0, 0, 0))

    clipped_cells: list[str] = []
    min_margin = 999

    for band_idx, (band_key, _band_label, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS):
        foot_row = PITCH_FOOT_ROWS[band_key]
        for dir_idx, (dir_key, _dir_lbl, yaw_deg) in enumerate(TURNAROUND_DIRS):
            row = band_idx * 8 + dir_idx
            for col in range(hframes):
                alb, nrm, emi = build_gravestone_cell(yaw_deg, pitch_deg, foot_row, col)
                alb_sheet.paste(alb, (col * cell_w, row * cell_h))
                nrm_sheet.paste(nrm, (col * cell_w, row * cell_h))
                emi_sheet.paste(emi, (col * cell_w, row * cell_h))

                # Border clipping audit (>= 2px transparent safety margin on all 4 edges)
                arr = np.asarray(alb)
                opa = arr[..., 3] > 20
                if np.any(opa):
                    ys, xs = np.where(opa)
                    m_top = int(ys.min())
                    m_bot = int((cell_h - 1) - ys.max())
                    m_lft = int(xs.min())
                    m_rgt = int((cell_w - 1) - xs.max())
                    cell_m = min(m_top, m_bot, m_lft, m_rgt)
                    min_margin = min(min_margin, cell_m)
                    if cell_m < 2:
                        clipped_cells.append(f"r{row}c{col}({band_key}/{dir_key}:t={m_top},b={m_bot},l={m_lft},r={m_rgt})")

    out_alb = ASSETS_VFX / "prop_player_gravestone_albedo.png"
    out_nrm = ASSETS_VFX / "prop_player_gravestone_normal.png"
    out_emi = ASSETS_VFX / "prop_player_gravestone_emissive.png"
    alb_sheet.save(out_alb)
    nrm_sheet.save(out_nrm)
    emi_sheet.save(out_emi)

    # Also bake an enlarged 3x visual turnaround board (Band 0: all 8 directions + 4 animation frames of FRONT)
    scale = 3
    board_w = 8 * cell_w * scale + 32
    board_h = 3 * cell_h * scale + 64
    board = Image.new("RGBA", (board_w, board_h), (24, 26, 40, 255))
    draw = ImageDraw.Draw(board)
    for b_i, (_bk, blbl, _pdeg) in enumerate(CHARACTER_PITCH_BANDS):
        y_off = 20 + b_i * (cell_h * scale + 14)
        for d_i in range(8):
            r = b_i * 8 + d_i
            cell = alb_sheet.crop((0, r * cell_h, cell_w, (r + 1) * cell_h))
            cell_up = cell.resize((cell_w * scale, cell_h * scale), Image.Resampling.NEAREST)
            board.paste(cell_up, (16 + d_i * cell_w * scale, y_off), cell_up)
        draw.text((16, y_off - 14), f"Band {b_i}: {blbl}", fill=(220, 232, 255, 255))
    board.save(EXPORTS / "turnaround_player_gravestone_2d3d.png")

    print(
        f"[Gravestone2D3D] Baked {alb_sheet.size[0]}x{alb_sheet.size[1]} ({hframes}x{vframes} of {cell_w}x{cell_h}) "
        f"-> min_edge_margin={min_margin}px, clipped={len(clipped_cells)}/96"
    )
    if clipped_cells:
        print("[Gravestone2D3D] WARNING clipped cells:", ", ".join(clipped_cells[:12]))
        sys.exit(1)


if __name__ == "__main__":
    bake_all()
