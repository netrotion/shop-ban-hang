"""
Studio-Grade True 2D3D / HD-2D Item Sculpting & Multi-Angle PBR Rendering Engine.

Built directly on `tools/lib_boss_sculptor.py` (SculptBuffer, SculptScene, Phong-interpolated
lofted meshes, Catmull-Rom splines, 12 procedural 3D surface reliefs, and vectorized 6-tone
pixel-PBR shading + selective HDR emissives + 1px hue-shifted outlines).

Used by all 5 modular item-sculpting packs under `tools/item_sculpts/` and assembled by
`tools/bake_all_items_overhaul.py` into:
  - 121 crisp 32x32 inventory/hotbar/workshop icons (`assets/items/*.png`)
  - 48-slot Base 4-angle held atlas (`assets/items/held_items_2d3d_{albedo,normal,emissive}.png`, 384x1152)
  - 72-slot Extended 4-angle held atlas (`assets/items/held_items_ext_2d3d_{albedo,normal,emissive}.png`, 576x1152)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any, Callable

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
for _p in (str(TOOLS_DIR), str(SKILL_SCRIPTS)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from lib_pixel_pbr import rot_x, rot_y, rot_z, selective_outline_rgba
from lib_boss_sculptor import (
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_BARK,
    RELIEF_VORONOI_BASALT,
    RELIEF_CHITIN,
    RELIEF_FLUTED_ARMOR,
    RELIEF_WOOD_PLANKS,
    RELIEF_HARLEQUIN,
    RELIEF_NEMES_STRIPES,
    RELIEF_GEL_CAUSTIC,
    RELIEF_FEATHER_BARBS,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    SculptBuffer,
    SculptScene,
    _compute_smooth_vertex_normals,
    eval_catmull_rom,
    paint_glow_eye,
    project_to_px,
    shade_sculpt_buffer,
)

__all__ = [
    "ROOT",
    "rot_x",
    "rot_y",
    "rot_z",
    "selective_outline_rgba",
    "RELIEF_NONE",
    "RELIEF_SCALES",
    "RELIEF_BARK",
    "RELIEF_VORONOI_BASALT",
    "RELIEF_CHITIN",
    "RELIEF_FLUTED_ARMOR",
    "RELIEF_WOOD_PLANKS",
    "RELIEF_HARLEQUIN",
    "RELIEF_NEMES_STRIPES",
    "RELIEF_GEL_CAUSTIC",
    "RELIEF_FEATHER_BARBS",
    "RELIEF_BONE_VEIN",
    "RELIEF_BROCADE",
    "SculptBuffer",
    "ItemSculptBuilder",
    "build_item_palettes",
    "render_icon_32",
    "render_held_4bands_48",
    "render_item_assets",
    "validate_module_specs",
    "project_to_px",
    "paint_pixel_glint",
    "paint_pixel_line",
    "paint_glow_eye",
]


# ==============================================================================
# 74 CURATED 6-TONE HUE-SHIFTED HD-2D ITEM PALETTES
# Tone 0: deep cool shadow | Tone 1: shadow | Tone 2: base mid
# Tone 3: lit mid | Tone 4: warm bright highlight | Tone 5: specular peak
# ==============================================================================
def build_item_palettes() -> dict[str, list[tuple[int, int, int]]]:
    return {
        # --- Metals & Alloys ---
        "copper": [
            (62, 26, 26), (108, 48, 34), (166, 82, 46),
            (214, 122, 68), (246, 174, 108), (255, 224, 178),
        ],
        "verdigris": [
            (22, 44, 52), (38, 78, 82), (62, 126, 118),
            (98, 174, 156), (148, 214, 192), (206, 242, 226),
        ],
        "iron": [
            (36, 40, 56), (62, 70, 92), (104, 114, 138),
            (148, 160, 184), (198, 210, 232), (238, 246, 255),
        ],
        "dark_steel": [
            (22, 24, 38), (40, 44, 66), (68, 76, 104),
            (102, 112, 146), (146, 158, 194), (204, 216, 244),
        ],
        "silver": [
            (54, 60, 82), (88, 98, 124), (138, 150, 178),
            (188, 200, 226), (226, 234, 248), (252, 254, 255),
        ],
        "gold": [
            (78, 44, 18), (132, 78, 22), (188, 128, 32),
            (236, 182, 54), (255, 224, 108), (255, 248, 196),
        ],
        "solar_gold": [
            (94, 34, 16), (156, 68, 18), (218, 124, 28),
            (252, 186, 56), (255, 232, 118), (255, 252, 212),
        ],
        "brass": [
            (66, 44, 20), (112, 78, 32), (162, 120, 48),
            (208, 166, 78), (240, 208, 124), (255, 238, 188),
        ],
        "bronze": [
            (58, 32, 20), (98, 56, 30), (146, 88, 44),
            (192, 130, 68), (228, 176, 112), (252, 218, 172),
        ],
        "rose_gold": [
            (78, 36, 46), (132, 66, 72), (188, 108, 108),
            (232, 156, 148), (252, 202, 190), (255, 236, 228),
        ],
        # --- Dark / Abyssal / Void ---
        "obsidian": [
            (18, 14, 30), (34, 26, 52), (56, 44, 82),
            (84, 68, 118), (124, 104, 162), (176, 158, 212),
        ],
        "void_purple": [
            (28, 14, 52), (56, 26, 98), (94, 46, 156),
            (142, 78, 212), (192, 132, 248), (234, 204, 255),
        ],
        "abyssal_slate": [
            (20, 22, 34), (36, 40, 58), (58, 66, 90),
            (88, 98, 128), (128, 140, 172), (182, 194, 222),
        ],
        # --- Aether / Starlight / Arcane ---
        "aether_cyan": [
            (18, 52, 86), (28, 92, 142), (44, 148, 198),
            (82, 206, 240), (156, 242, 255), (228, 254, 255),
        ],
        "aether_violet": [
            (38, 22, 74), (72, 42, 132), (118, 72, 196),
            (166, 114, 238), (212, 168, 255), (244, 224, 255),
        ],
        "starlight_blue": [
            (22, 34, 78), (40, 64, 136), (66, 108, 196),
            (108, 162, 242), (168, 212, 255), (228, 244, 255),
        ],
        # --- Crimson / Blood / Ruby ---
        "crimson_metal": [
            (54, 14, 28), (98, 22, 40), (152, 36, 54),
            (204, 62, 74), (242, 114, 112), (255, 186, 178),
        ],
        "blood_ruby": [
            (62, 10, 24), (114, 18, 38), (176, 30, 54),
            (228, 58, 76), (255, 120, 128), (255, 204, 208),
        ],
        # --- Nature / Botanical / Sakura ---
        "emerald": [
            (16, 48, 38), (28, 86, 62), (44, 138, 88),
            (76, 192, 118), (138, 234, 162), (212, 254, 222),
        ],
        "jade": [
            (18, 52, 48), (34, 92, 82), (56, 146, 124),
            (94, 196, 166), (154, 234, 206), (216, 252, 238),
        ],
        "forest_leaf": [
            (24, 46, 26), (44, 82, 38), (74, 128, 52),
            (116, 176, 74), (168, 218, 114), (222, 246, 184),
        ],
        "sakura_pink": [
            (86, 32, 62), (144, 58, 98), (206, 104, 146),
            (242, 156, 190), (255, 206, 226), (255, 238, 246),
        ],
        # --- Woods, Stones & Masonry ---
        "oak_wood": [
            (46, 26, 18), (82, 48, 28), (124, 78, 44),
            (168, 114, 66), (208, 156, 102), (240, 202, 156),
        ],
        "mahogany": [
            (48, 18, 18), (84, 32, 26), (128, 52, 38),
            (172, 82, 56), (212, 126, 94), (242, 180, 152),
        ],
        "birch_wood": [
            (82, 66, 56), (126, 104, 86), (174, 150, 124),
            (214, 194, 168), (240, 226, 206), (254, 248, 238),
        ],
        "stone_grey": [
            (42, 44, 54), (70, 74, 88), (106, 112, 128),
            (146, 152, 168), (188, 194, 208), (226, 232, 242),
        ],
        "granite_slate": [
            (32, 36, 46), (54, 62, 76), (84, 94, 112),
            (122, 134, 154), (164, 176, 196), (210, 220, 236),
        ],
        "terracotta_brick": [
            (66, 26, 24), (112, 46, 36), (162, 74, 52),
            (204, 108, 76), (234, 154, 116), (252, 204, 176),
        ],
        # --- Leather, Cloth, Bone & Parchment ---
        "leather_warm": [
            (52, 26, 18), (92, 48, 28), (138, 78, 42),
            (182, 114, 64), (218, 158, 104), (244, 204, 162),
        ],
        "leather_dark": [
            (30, 20, 22), (54, 36, 34), (84, 58, 48),
            (118, 84, 68), (156, 118, 96), (198, 164, 140),
        ],
        "parchment": [
            (88, 66, 44), (138, 110, 76), (188, 160, 118),
            (226, 204, 164), (246, 234, 202), (255, 250, 234),
        ],
        "ivory_bone": [
            (76, 68, 66), (122, 112, 104), (172, 162, 148),
            (214, 206, 190), (242, 236, 222), (255, 252, 246),
        ],
        "skull_cream": [
            (68, 62, 66), (112, 104, 102), (162, 152, 142),
            (206, 198, 182), (236, 230, 214), (252, 248, 238),
        ],
        # --- Class Cloth & Armor Signatures ---
        "royal_velvet": [
            (46, 16, 44), (84, 26, 76), (134, 42, 112),
            (182, 72, 148), (222, 124, 188), (248, 186, 226),
        ],
        "rogue_indigo": [
            (20, 18, 44), (36, 34, 78), (58, 58, 122),
            (88, 92, 168), (132, 138, 212), (188, 194, 244),
        ],
        "paladin_ivory": [
            (72, 70, 84), (116, 116, 132), (168, 168, 184),
            (214, 214, 226), (242, 242, 248), (255, 255, 255),
        ],
        "bard_magenta": [
            (68, 18, 54), (118, 30, 88), (176, 52, 126),
            (224, 96, 166), (250, 158, 206), (255, 216, 238),
        ],
        "alchemist_olive": [
            (32, 38, 26), (56, 68, 42), (88, 104, 62),
            (126, 146, 88), (168, 188, 126), (214, 228, 178),
        ],
        "toxic_lime": [
            (24, 58, 22), (44, 108, 32), (82, 168, 44),
            (136, 222, 62), (194, 252, 114), (236, 255, 192),
        ],
        "acid_amber": [
            (74, 38, 14), (126, 72, 18), (184, 118, 26),
            (234, 172, 46), (255, 218, 102), (255, 246, 186),
        ],
        "reaper_cloak": [
            (18, 20, 32), (32, 38, 54), (52, 62, 84),
            (78, 92, 120), (114, 132, 164), (166, 186, 216),
        ],
        "soul_teal": [
            (16, 48, 56), (26, 88, 98), (42, 142, 152),
            (76, 198, 204), (146, 238, 240), (218, 254, 254),
        ],
        "chrono_navy": [
            (18, 26, 54), (30, 48, 96), (48, 78, 146),
            (76, 118, 196), (122, 168, 236), (186, 218, 252),
        ],
        "chrono_teal": [
            (18, 48, 68), (30, 88, 118), (48, 142, 176),
            (84, 198, 224), (152, 238, 248), (222, 252, 255),
        ],
        # --- Glass, Gel & Liquids ---
        "glass_ice": [
            (44, 68, 96), (78, 114, 148), (124, 166, 198),
            (176, 214, 236), (222, 242, 252), (250, 254, 255),
        ],
        "gel_blue": [
            (20, 48, 104), (34, 88, 172), (56, 142, 228),
            (102, 194, 252), (168, 232, 255), (232, 250, 255),
        ],
        "potion_crimson": [
            (66, 12, 28), (122, 20, 42), (188, 34, 58),
            (238, 66, 82), (255, 134, 142), (255, 212, 216),
        ],
        "potion_sapphire": [
            (18, 28, 86), (32, 54, 152), (52, 98, 218),
            (92, 156, 252), (158, 212, 255), (226, 246, 255),
        ],
        "honey_amber": [
            (78, 38, 14), (134, 72, 18), (194, 120, 26),
            (242, 176, 48), (255, 222, 108), (255, 248, 194),
        ],
        # --- Hero Charms & Mascot Palettes ---
        "chiikawa_white": [
            (98, 92, 112), (148, 142, 160), (200, 196, 208),
            (236, 234, 242), (250, 250, 254), (255, 255, 255),
        ],
        "chiikawa_pink": [
            (102, 42, 68), (158, 72, 106), (218, 118, 156),
            (248, 168, 198), (255, 212, 228), (255, 240, 246),
        ],
        "hachiware_blue": [
            (32, 58, 102), (56, 98, 158), (92, 148, 212),
            (142, 194, 244), (194, 228, 254), (236, 248, 255),
        ],
        "usagi_cream": [
            (104, 78, 42), (156, 124, 72), (212, 178, 114),
            (246, 218, 156), (255, 240, 198), (255, 252, 234),
        ],
        "purin_yellow": [
            (108, 74, 24), (166, 122, 38), (224, 178, 62),
            (252, 218, 102), (255, 240, 158), (255, 252, 218),
        ],
        "purin_beret_brown": [
            (46, 22, 16), (82, 42, 26), (124, 68, 40),
            (164, 98, 62), (202, 138, 98), (236, 188, 154),
        ],
        "unicorn_pastel": [
            (78, 56, 114), (128, 94, 174), (182, 142, 224),
            (226, 188, 248), (248, 224, 255), (255, 246, 255),
        ],
        "eggplant_purple": [
            (34, 14, 52), (62, 24, 94), (102, 42, 146),
            (146, 72, 194), (192, 124, 232), (234, 196, 250),
        ],
        "calyx_green": [
            (22, 52, 24), (42, 92, 38), (72, 144, 54),
            (116, 194, 82), (170, 232, 132), (222, 250, 196),
        ],
        "potato_gold": [
            (88, 60, 28), (138, 98, 48), (192, 146, 82),
            (232, 192, 126), (250, 226, 174), (255, 246, 218),
        ],
        "snack_pink": [
            (92, 24, 64), (148, 42, 102), (208, 72, 146),
            (244, 122, 186), (255, 180, 218), (255, 228, 244),
        ],
        "hamster_cream": [
            (132, 98, 72), (174, 138, 104), (212, 178, 138),
            (242, 214, 174), (255, 236, 206), (255, 248, 234),
        ],
        "hamster_coral": [
            (118, 36, 48), (168, 56, 70), (216, 86, 98),
            (248, 122, 132), (255, 162, 170), (255, 212, 216),
        ],
        "hamster_lime": [
            (72, 98, 44), (108, 142, 68), (148, 186, 102),
            (188, 222, 138), (218, 244, 174), (240, 254, 216),
        ],
        # --- Rainbow Lollipop Candy Palettes ---
        "lollipop_red": [
            (92, 16, 28), (152, 28, 42), (218, 48, 58),
            (248, 92, 94), (255, 156, 156), (255, 220, 220),
        ],
        "lollipop_orange": [
            (102, 38, 12), (164, 68, 18), (228, 114, 26),
            (252, 164, 56), (255, 212, 118), (255, 242, 192),
        ],
        "lollipop_yellow": [
            (108, 78, 14), (168, 128, 22), (228, 186, 36),
            (254, 226, 74), (255, 246, 142), (255, 254, 212),
        ],
        "lollipop_green": [
            (18, 66, 32), (32, 118, 52), (56, 178, 78),
            (102, 224, 112), (168, 248, 168), (226, 255, 224),
        ],
        "lollipop_sky": [
            (22, 58, 108), (38, 104, 178), (64, 162, 236),
            (116, 208, 254), (178, 236, 255), (232, 250, 255),
        ],
        "lollipop_stick_white": [
            (96, 100, 118), (144, 150, 170), (196, 202, 218),
            (234, 238, 246), (248, 250, 254), (255, 255, 255),
        ],
        # --- Selective HDR Emissive Core Ramps ---
        "flame_orange": [
            (118, 26, 16), (186, 56, 18), (238, 104, 24),
            (255, 164, 48), (255, 218, 112), (255, 248, 198),
        ],
        "flame_core": [
            (168, 54, 18), (224, 102, 24), (255, 158, 44),
            (255, 212, 98), (255, 244, 178), (255, 255, 240),
        ],
        "cyan_core": [
            (26, 98, 146), (48, 158, 212), (88, 214, 248),
            (154, 242, 255), (212, 252, 255), (246, 255, 255),
        ],
        "magenta_core": [
            (106, 24, 98), (168, 42, 154), (228, 78, 206),
            (252, 142, 236), (255, 202, 248), (255, 240, 254),
        ],
        "lime_core": [
            (44, 108, 26), (82, 172, 38), (138, 226, 58),
            (196, 252, 118), (232, 255, 182), (248, 255, 232),
        ],
        "gold_core": [
            (132, 76, 18), (196, 128, 26), (244, 184, 48),
            (255, 226, 104), (255, 246, 178), (255, 254, 234),
        ],
        "crimson_core": [
            (116, 16, 36), (182, 28, 52), (236, 54, 72),
            (255, 114, 118), (255, 182, 184), (255, 234, 236),
        ],
        "void_core": [
            (58, 22, 108), (106, 44, 176), (162, 82, 232),
            (212, 144, 255), (238, 204, 255), (252, 242, 255),
        ],
    }


# ==============================================================================
# AFFINE-CAPABLE HIGH-DETAIL 3D ITEM SCULPTOR (SUBCLASSING SculptScene)
# ==============================================================================
class ItemSculptBuilder(SculptScene):
    """
    Build an item's 3D sculptural geometry ONCE in canonical item space:
      - Upright tools/weapons/staves: grip at (0, 6.0, 0), height y in [0.5 .. 38.5],
        width x in [-17.5 .. +17.5], depth z in [-13.0 .. +13.0].
      - Cradled potions/ingots/ores/armors/accessories: base resting around y=1..2,
        center around (0, 10..12, 0), height y in [0.5 .. 25.5], x in [-15.5 .. +15.5].

    Then render with exact affine (rot, scale, offset) into ANY SculptBuffer
    (32x32 auto-framed icon OR 48x48 4-angle held atlas)!
    """

    def __init__(self) -> None:
        super().__init__()

    # ------------------------------------------------------------------
    # AFFINE TRANSFORM RENDERING & EXACT 3D BOUNDS
    # ------------------------------------------------------------------
    def bounds_3d(self) -> tuple[np.ndarray, np.ndarray]:
        """Fast tight 3D AABB (bmin, bmax) of all recorded primitives."""
        mins = []
        maxs = []
        for op in self._ops:
            kind = op[0]
            if kind == 2:
                v = op[1]
                mins.append(v.min(axis=0))
                maxs.append(v.max(axis=0))
            elif kind == 0:
                c = np.asarray(op[1], dtype=np.float32)
                r = np.asarray(op[2], dtype=np.float32)
                mins.append(c - r)
                maxs.append(c + r)
            else:
                p0 = np.asarray(op[1], dtype=np.float32)
                p1 = np.asarray(op[2], dtype=np.float32)
                r = max(float(op[3]), float(op[4]))
                mins.append(np.minimum(p0, p1) - r)
                maxs.append(np.maximum(p0, p1) + r)
        if not mins:
            z = np.zeros(3, dtype=np.float32)
            return z, z
        return np.min(np.stack(mins, axis=0), axis=0), np.max(np.stack(maxs, axis=0), axis=0)

    def render_transformed(
        self,
        buf: SculptBuffer,
        rot: np.ndarray | None = None,
        scale: float = 1.0,
        offset: tuple[float, float, float] | np.ndarray = (0.0, 0.0, 0.0),
        min_capsule_r: float = 0.0,
    ) -> None:
        """Render all sculpted ops into `buf` under affine p' = offset + scale * (R @ p)."""
        R = np.eye(3, dtype=np.float32) if rot is None else np.asarray(rot, dtype=np.float32)
        RT = R.T
        off = np.asarray(offset, dtype=np.float32)
        s = float(scale)
        inv_s = 1.0 / max(1e-4, s)

        for op in self._ops:
            kind = op[0]
            if kind == 2:
                # (2, v_arr, t_arr, vn_arr, mat_id, part_id, relief, uvw_arr, double_sided)
                v_t = off[None, :] + s * (op[1] @ RT)
                vn_t = op[3] @ RT
                buf.add_smooth_mesh(
                    v_t, op[2], vn_t, op[4], op[5],
                    relief=op[6], v_uvw=op[7], double_sided=op[8],
                )
            elif kind == 0:
                # (0, center, radii, mat_id, part_id, local_rot, clip_y_local, relief, uvw_scale, uvw_offset)
                c = off + s * (R @ np.asarray(op[1], dtype=np.float32))
                r = (
                    max(min_capsule_r, float(op[2][0]) * s),
                    max(min_capsule_r, float(op[2][1]) * s),
                    max(min_capsule_r, float(op[2][2]) * s),
                )
                lrot = R if op[5] is None else (R @ np.asarray(op[5], dtype=np.float32))
                clip_y = None if op[6] is None else (float(op[6][0]) * s, float(op[6][1]) * s)
                buf.sculpt_ellipsoid(
                    (float(c[0]), float(c[1]), float(c[2])),
                    r, op[3], op[4],
                    local_rot=lrot, clip_y_local=clip_y,
                    relief=op[7], uvw_scale=float(op[8]) * inv_s, uvw_offset=op[9],
                )
            else:
                # (1, p0, p1, r0, r1, mat_id, part_id, flat_caps, relief, uvw_offset)
                p0 = off + s * (R @ np.asarray(op[1], dtype=np.float32))
                p1 = off + s * (R @ np.asarray(op[2], dtype=np.float32))
                r0 = max(min_capsule_r, float(op[3]) * s)
                r1 = max(min_capsule_r, float(op[4]) * s)
                buf.sculpt_capsule(
                    (float(p0[0]), float(p0[1]), float(p0[2])),
                    (float(p1[0]), float(p1[1]), float(p1[2])),
                    r0, r1, op[5], op[6],
                    flat_caps=op[7], relief=op[8], uvw_offset=op[9],
                )

    # ------------------------------------------------------------------
    # DEDICATED HIGH-DETAIL 3D ITEM SCULPTING HELPERS
    # ------------------------------------------------------------------
    def _add_faceted_mesh(
        self,
        verts: np.ndarray,
        tris: np.ndarray,
        mat_id: int,
        part_id: int,
        relief: int = RELIEF_NONE,
        double_sided: bool = False,
        outward_center: np.ndarray | None = None,
    ) -> None:
        """Duplicate triangle vertices with crisp flat face normals (for crystals, gems, beveled ingots)."""
        if len(tris) == 0:
            return
        v_arr = np.asarray(verts, dtype=np.float32)
        t_arr = np.asarray(tris, dtype=np.int32).copy()
        v0 = v_arr[t_arr[:, 0]]
        v1 = v_arr[t_arr[:, 1]]
        v2 = v_arr[t_arr[:, 2]]
        fn = np.cross(v1 - v0, v2 - v0)
        if outward_center is not None:
            oc = np.asarray(outward_center, dtype=np.float32)
            fc = (v0 + v1 + v2) / 3.0 - oc[None, :]
            flip = np.sum(fn * fc, axis=-1) < 0.0
            if np.any(flip):
                tmp = t_arr[flip, 1].copy()
                t_arr[flip, 1] = t_arr[flip, 2]
                t_arr[flip, 2] = tmp
                fn[flip] = -fn[flip]
        flen = np.maximum(1e-6, np.linalg.norm(fn, axis=-1, keepdims=True))
        fn = (fn / flen).astype(np.float32)
        fv = v_arr[t_arr].reshape(-1, 3)
        vn = np.repeat(fn, 3, axis=0)
        ft = np.arange(len(fv), dtype=np.int32).reshape(-1, 3)
        self.add_smooth_mesh(fv, ft, vn, mat_id, part_id, relief=relief, v_uvw=fv, double_sided=double_sided)

    def add_beveled_box(
        self,
        center: tuple[float, float, float],
        size: tuple[float, float, float],
        bevel: float,
        mat_id: int,
        part_id: int,
        rot_mat: np.ndarray | None = None,
        relief: int = RELIEF_NONE,
        top_scale: float = 1.0,
    ) -> None:
        """Crisp 3D chamfered/beveled prism or trapezoidal block (never sharp 90-deg flat box)."""
        R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
        c = np.asarray(center, dtype=np.float32)
        hx, hy, hz = float(size[0]) * 0.5, float(size[1]) * 0.5, float(size[2]) * 0.5
        b = min(float(bevel), hx * 0.42, hy * 0.42, hz * 0.42)
        ts = float(top_scale)

        # 4 Y-layers: bottom cap, bottom body, top body, top cap
        layers = [
            (-hy, hx - b, hz - b),
            (-hy + b, hx, hz),
            (hy - b, hx * ts, hz * ts),
            (hy, max(0.15, hx * ts - b), max(0.15, hz * ts - b)),
        ]
        # 8-vertex octagonal ring per layer (chamfered XY/XZ vertical corners too!)
        ring_v = []
        for ly, lx, lz in layers:
            cb = min(b * 0.72, lx * 0.35, lz * 0.35)
            pts = [
                (lx - cb, ly, lz), (lx, ly, lz - cb),
                (lx, ly, -lz + cb), (lx - cb, ly, -lz),
                (-lx + cb, ly, -lz), (-lx, ly, -lz + cb),
                (-lx, ly, lz - cb), (-lx + cb, ly, lz),
            ]
            ring_v.extend(pts)
        # Bottom & top center vertices
        ring_v.append((0.0, -hy, 0.0))
        ring_v.append((0.0, hy, 0.0))
        verts = c[None, :] + (np.asarray(ring_v, dtype=np.float32) @ R.T)

        tris: list[tuple[int, int, int]] = []
        for li in range(3):
            r0, r1 = li * 8, (li + 1) * 8
            for k in range(8):
                kn = (k + 1) % 8
                tris.append((r0 + k, r0 + kn, r1 + kn))
                tris.append((r0 + k, r1 + kn, r1 + k))
        idx_bot, idx_top = 32, 33
        for k in range(8):
            kn = (k + 1) % 8
            tris.append((idx_bot, kn, k))
            tris.append((idx_top, 24 + k, 24 + kn))
        self._add_faceted_mesh(verts, np.asarray(tris, dtype=np.int32), mat_id, part_id, relief=relief, outward_center=c)

    def add_beveled_ingot(
        self,
        center: tuple[float, float, float],
        length: float,
        width: float,
        height: float,
        bevel: float,
        mat_body: int,
        mat_stamp: int,
        part_id: int,
        rot_mat: np.ndarray | None = None,
        relief: int = RELIEF_FLUTED_ARMOR,
    ) -> None:
        """True 3D trapezoidal smelted metal ingot with chamfered bevels & raised top bullion stamp."""
        R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
        c = np.asarray(center, dtype=np.float32)

        # Trapezoidal beveled bullion bar body
        self.add_beveled_box(
            center, (length, height, width), bevel, mat_body, part_id,
            rot_mat=R, relief=relief, top_scale=0.72,
        )
        # Raised stamped border lip + center bullion emblem on top plateau
        top_c = c + R @ np.array([0.0, height * 0.50, 0.0], dtype=np.float32)
        self.add_beveled_box(
            (float(top_c[0]), float(top_c[1]), float(top_c[2])),
            (length * 0.46, max(1.1, height * 0.18), width * 0.40),
            max(0.35, bevel * 0.45), mat_stamp, part_id + 1,
            rot_mat=R, relief=RELIEF_NONE, top_scale=0.82,
        )
        # Side ingot hallmark rivets / ridges
        for sx in (-1.0, 1.0):
            lug = c + R @ np.array([sx * length * 0.30, height * 0.48, 0.0], dtype=np.float32)
            self.sculpt_ellipsoid(
                (float(lug[0]), float(lug[1]), float(lug[2])),
                (max(0.9, length * 0.07), max(0.7, height * 0.12), max(1.0, width * 0.16)),
                mat_stamp, part_id + 2, local_rot=R,
            )

    def add_crystal_prism(
        self,
        base_pos: tuple[float, float, float],
        direction: tuple[float, float, float],
        length: float,
        radius: float,
        mat_id: int,
        part_id: int,
        n_sides: int = 6,
        tip_frac: float = 0.32,
        taper: float = 0.88,
    ) -> None:
        """Crisp faceted hexagonal/octagonal mineral crystal spire with sharp pyramidal termination."""
        b = np.asarray(base_pos, dtype=np.float32)
        d = np.asarray(direction, dtype=np.float32)
        d = d / max(1e-6, float(np.linalg.norm(d)))
        ref = np.array([1.0, 0.0, 0.0], dtype=np.float32) if abs(float(d[2])) > 0.9 else np.array([0.0, 0.0, 1.0], dtype=np.float32)
        u = np.cross(d, ref)
        u = u / max(1e-6, float(np.linalg.norm(u)))
        v = np.cross(d, u)

        body_len = float(length) * (1.0 - float(tip_frac))
        ang = np.linspace(0.0, math.tau, n_sides, endpoint=False, dtype=np.float32)
        verts = np.zeros((n_sides * 2 + 2, 3), dtype=np.float32)
        for i in range(n_sides):
            ca, sa = math.cos(float(ang[i])), math.sin(float(ang[i]))
            rad_dir = ca * u + sa * v
            verts[i] = b + rad_dir * float(radius)
            verts[n_sides + i] = b + d * body_len + rad_dir * (float(radius) * float(taper))
        idx_bot = n_sides * 2
        idx_tip = idx_bot + 1
        verts[idx_bot] = b - d * (float(radius) * 0.18)
        verts[idx_tip] = b + d * float(length)

        tris: list[tuple[int, int, int]] = []
        for i in range(n_sides):
            inext = (i + 1) % n_sides
            tris.append((i, inext, n_sides + inext))
            tris.append((i, n_sides + inext, n_sides + i))
            tris.append((n_sides + i, n_sides + inext, idx_tip))
            tris.append((idx_bot, inext, i))
        self._add_faceted_mesh(verts, np.asarray(tris, dtype=np.int32), mat_id, part_id, outward_center=b + d * (float(length) * 0.45))

    def add_crystal_cluster(
        self,
        center: tuple[float, float, float],
        spires: list[tuple[tuple[float, float, float], tuple[float, float, float], float, float]],
        mat_main: int,
        mat_core: int,
        part_base: int,
        rot_mat: np.ndarray | None = None,
    ) -> None:
        """
        Multi-spire faceted crystal cluster.
        Each spire tuple: (local_base_offset, local_dir, length, radius).
        """
        R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
        c = np.asarray(center, dtype=np.float32)
        for idx, (off, dvec, slen, srad) in enumerate(spires):
            p = c + R @ np.asarray(off, dtype=np.float32)
            dv = R @ np.asarray(dvec, dtype=np.float32)
            mat_use = mat_core if idx == 0 else mat_main
            self.add_crystal_prism(
                (float(p[0]), float(p[1]), float(p[2])),
                (float(dv[0]), float(dv[1]), float(dv[2])),
                slen, srad, mat_use, part_base + idx, n_sides=6,
            )

    def add_faceted_gem(
        self,
        center: tuple[float, float, float],
        radii: tuple[float, float, float],
        mat_gem: int,
        part_id: int,
        rot_mat: np.ndarray | None = None,
        n_sides: int = 8,
    ) -> None:
        """Brilliant-cut 3D faceted gemstone (table + crown facets + pointed pavilion)."""
        R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
        c = np.asarray(center, dtype=np.float32)
        rx, ry, rz = float(radii[0]), float(radii[1]), float(radii[2])
        ang = np.linspace(0.0, math.tau, n_sides, endpoint=False, dtype=np.float32)

        # Ring 0: girdle (y = +0.18*ry), Ring 1: table rim (y = +0.76*ry, 0.58*r), Ring 2: lower pavilion (y = -0.52*ry, 0.55*r)
        verts = np.zeros((n_sides * 3 + 2, 3), dtype=np.float32)
        for i in range(n_sides):
            ca, sa = math.cos(float(ang[i])), math.sin(float(ang[i]))
            verts[i] = (ca * rx, 0.18 * ry, sa * rz)
            verts[n_sides + i] = (ca * rx * 0.56, 0.80 * ry, sa * rz * 0.56)
            verts[n_sides * 2 + i] = (ca * rx * 0.55, -0.45 * ry, sa * rz * 0.55)
        idx_top = n_sides * 3
        idx_bot = idx_top + 1
        verts[idx_top] = (0.0, ry, 0.0)
        verts[idx_bot] = (0.0, -ry, 0.0)
        verts = c[None, :] + (verts @ R.T)

        tris: list[tuple[int, int, int]] = []
        for i in range(n_sides):
            inext = (i + 1) % n_sides
            # Crown facets (girdle -> table)
            tris.append((i, inext, n_sides + inext))
            tris.append((i, n_sides + inext, n_sides + i))
            # Table cap
            tris.append((n_sides + i, n_sides + inext, idx_top))
            # Upper pavilion (lower -> girdle)
            tris.append((n_sides * 2 + i, n_sides * 2 + inext, inext))
            tris.append((n_sides * 2 + i, inext, i))
            # Lower culet tip
            tris.append((idx_bot, n_sides * 2 + inext, n_sides * 2 + i))
        self._add_faceted_mesh(verts, np.asarray(tris, dtype=np.int32), mat_gem, part_id, outward_center=c)

    def add_ring_torus(
        self,
        center: tuple[float, float, float],
        major_r: float,
        minor_r: float,
        mat_id: int,
        part_id: int,
        rot_mat: np.ndarray | None = None,
        arc_rad: float = math.tau,
        start_rad: float = 0.0,
        n_seg: int = 24,
        n_sides: int = 10,
        relief: int = RELIEF_NONE,
    ) -> None:
        """Smooth 3D torus ring or curved arc lying in local XY plane (axis along local Z)."""
        R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
        c = np.asarray(center, dtype=np.float32)
        closed = abs(arc_rad - math.tau) < 1e-3
        n_pts = n_seg + 1
        pts = []
        for i in range(n_pts):
            a = start_rad + (i / float(n_seg)) * arc_rad
            p = c + R @ np.array([math.cos(a) * major_r, math.sin(a) * major_r, 0.0], dtype=np.float32)
            pts.append((float(p[0]), float(p[1]), float(p[2])))
        self.add_spline_tube(
            pts, minor_r, minor_r,
            mat_id=mat_id, part_id=part_id, relief=relief,
            n_rings=n_pts, n_sides=n_sides,
            cap_start=not closed, cap_end=not closed,
        )

    def add_potion_vessel(
        self,
        base_pos: tuple[float, float, float],
        height: float,
        body_rx: float,
        neck_rx: float,
        liquid_fill: float,
        mat_glass: int,
        mat_liquid: int,
        mat_cork: int,
        mat_rim: int,
        part_base: int,
        shape: str = "round",
    ) -> None:
        """
        Sculpted blown-glass apothecary flask with glowing inner liquid core,
        curved glass shoulders, metallic collar rim, and cork stopper.
        shape: 'round' | 'heart' | 'diamond' | 'gourd' | 'erlenmeyer'
        """
        bx, by, bz = float(base_pos[0]), float(base_pos[1]), float(base_pos[2])
        h = float(height)
        body_h = h * 0.68

        def _body_profile(vt: float, th: float, scale_r: float = 1.0) -> tuple[float, float]:
            if shape == "heart":
                # Twin upper lobes along X, tapered pointed bottom
                s_lobes = 1.0 + 0.24 * math.sin(vt * math.pi) * (math.cos(th) ** 2)
                dip = 1.0 - 0.18 * (vt ** 2) * (math.sin(th) ** 2)
                r_base = body_rx * (0.28 + 0.78 * math.sin((vt ** 0.78) * math.pi * 0.92))
                return r_base * s_lobes * scale_r, r_base * 0.72 * dip * scale_r
            if shape == "diamond":
                r_base = body_rx * (1.0 - abs(vt - 0.48) * 1.62)
                r_base = max(neck_rx * 0.75, r_base)
                facet = 1.0 + 0.12 * math.cos(th * 4.0)
                return r_base * facet * scale_r, r_base * 0.82 * facet * scale_r
            if shape == "erlenmeyer":
                r_base = body_rx * (1.02 - 0.72 * (vt ** 1.15))
                return max(neck_rx * 0.9, r_base) * scale_r, max(neck_rx * 0.85, r_base * 0.92) * scale_r
            if shape == "gourd":
                r_base = body_rx * (0.55 + 0.48 * math.sin(vt * math.pi) - 0.22 * math.sin(vt * math.tau))
                return max(neck_rx * 0.8, r_base) * scale_r, max(neck_rx * 0.8, r_base * 0.94) * scale_r
            # Classic round apothecary bulb
            r_base = body_rx * (0.38 + 0.65 * math.sin((vt ** 0.85) * math.pi * 0.94))
            return r_base * scale_r, r_base * 0.92 * scale_r

        # Liquid body (bottom 0..liquid_fill of vessel, proud enough to read vividly through glass shoulder)
        liq_h = max(2.0, body_h * float(liquid_fill))
        self.add_lofted_shell(
            [(bx, by + 0.4, bz), (bx, by + liq_h * 0.5, bz), (bx, by + liq_h, bz)],
            lambda vt, th: _body_profile(vt * float(liquid_fill), th, scale_r=1.0),
            mat_liquid, part_base, relief=RELIEF_GEL_CAUSTIC, n_rings=12, n_sides=18,
            cap_start=True, cap_end=True,
        )
        # Clear glass upper shoulder & neck above liquid meniscus
        self.add_lofted_shell(
            [
                (bx, by + liq_h - 0.4, bz),
                (bx, by + body_h, bz),
                (bx, by + h * 0.84, bz),
            ],
            lambda vt, th: (
                _body_profile(float(liquid_fill) + (1.0 - float(liquid_fill)) * min(1.0, vt * 1.45), th, 0.98)[0]
                if vt < 0.55
                else neck_rx * (1.05 - 0.12 * (vt - 0.55)),
                _body_profile(float(liquid_fill) + (1.0 - float(liquid_fill)) * min(1.0, vt * 1.45), th, 0.98)[1]
                if vt < 0.55
                else neck_rx * (1.00 - 0.12 * (vt - 0.55)),
            ),
            mat_glass, part_base + 1, relief=RELIEF_NONE, n_rings=10, n_sides=16,
            cap_start=False, cap_end=True,
        )
        # Flared glass/metallic neck collar lip
        self.add_ring_torus(
            (bx, by + h * 0.83, bz), neck_rx * 1.16, max(0.75, neck_rx * 0.28),
            mat_rim, part_base + 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=8,
        )
        # Base foot-ring rim for grounded silhouette
        self.add_ring_torus(
            (bx, by + 0.9, bz), body_rx * 0.56, max(0.65, body_rx * 0.10),
            mat_rim, part_base + 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=8,
        )
        # Tapered waxed cork stopper
        self.sculpt_capsule(
            (bx, by + h * 0.84, bz), (bx, by + h, bz),
            neck_rx * 0.72, neck_rx * 0.96, mat_cork, part_base + 3, flat_caps=True, relief=RELIEF_BARK,
        )

    def add_shield_crest(
        self,
        center: tuple[float, float, float],
        width: float,
        height: float,
        thickness: float,
        curve_depth: float,
        mat_face: int,
        mat_trim: int,
        mat_boss: int,
        part_base: int,
        shape: str = "heater",
        relief: int = RELIEF_FLUTED_ARMOR,
    ) -> None:
        """Cambered 3D curved heraldic shield with metallic border trim & central boss."""
        cx, cy, cz = float(center[0]), float(center[1]), float(center[2])
        hw, hh = float(width) * 0.5, float(height) * 0.5
        n_u, n_v = 11, 13
        verts = np.zeros((n_v * n_u, 3), dtype=np.float32)
        v_uvw = np.zeros_like(verts)

        def _half_w_at(v_norm: float) -> float:
            # v_norm = 0 at bottom point, 1 at top edge
            if shape == "buckler":
                return hw * math.sqrt(max(0.02, 1.0 - ((v_norm * 2.0 - 1.0) ** 2)))
            if shape == "kite":
                if v_norm < 0.65:
                    return hw * (0.12 + 0.88 * (v_norm / 0.65) ** 0.72)
                return hw * (1.0 - 0.16 * ((v_norm - 0.65) / 0.35) ** 2)
            if shape == "aegis":
                if v_norm < 0.30:
                    return hw * (0.22 + 0.74 * (v_norm / 0.30) ** 0.75)
                return hw * (0.96 + 0.10 * math.sin((v_norm - 0.30) * math.pi * 1.25))
            # Heater shield
            if v_norm < 0.52:
                return hw * (0.14 + 0.86 * (v_norm / 0.52) ** 0.65)
            return hw

        for iv in range(n_v):
            vn = iv / float(n_v - 1)
            y = cy - hh + vn * float(height)
            w_row = _half_w_at(vn)
            # Slight regal crown arch on top edge
            y_arch = (math.cos((vn - 1.0) * math.pi) * 0.0)
            for iu in range(n_u):
                un = (iu / float(n_u - 1)) * 2.0 - 1.0
                x = cx + un * w_row
                # Cambered bow forward along +Z
                z_bow = math.cos(un * math.pi * 0.48) * float(curve_depth)
                y_top_notch = (0.08 * hh * (1.0 - abs(un))) if (vn > 0.88 and shape in ("heater", "aegis")) else 0.0
                verts[iv * n_u + iu] = (x, y + y_top_notch + y_arch, cz + z_bow)
                v_uvw[iv * n_u + iu] = (un * hw, (vn - 0.5) * float(height), z_bow)

        # Build thick front & back shell via front surface + offset back surface
        front_tris = []
        for iv in range(n_v - 1):
            for iu in range(n_u - 1):
                a = iv * n_u + iu
                front_tris.append((a, a + 1, a + n_u + 1))
                front_tris.append((a, a + n_u + 1, a + n_u))
        t_arr = np.asarray(front_tris, dtype=np.int32)
        vn_f = _compute_smooth_vertex_normals(verts, t_arr)
        self.add_smooth_mesh(verts, t_arr, vn_f, mat_face, part_base, relief=relief, v_uvw=v_uvw, double_sided=True)

        # Thick metallic border rim around perimeter
        perim = []
        for iu in range(n_u):
            perim.append(tuple(verts[(n_v - 1) * n_u + iu]))
        for iv in range(n_v - 2, -1, -1):
            perim.append(tuple(verts[iv * n_u + (n_u - 1)]))
        for iu in range(n_u - 2, -1, -1):
            perim.append(tuple(verts[iu]))
        for iv in range(1, n_v):
            perim.append(tuple(verts[iv * n_u]))
        self.add_spline_tube(
            perim, max(0.75, thickness * 0.62), max(0.75, thickness * 0.72),
            mat_id=mat_trim, part_id=part_base + 1, n_rings=len(perim), n_sides=8,
            cap_start=False, cap_end=False,
        )
        # Raised central boss emblem
        self.sculpt_ellipsoid(
            (cx, cy + hh * 0.08, cz + float(curve_depth) + thickness * 0.45),
            (hw * 0.34, hh * 0.28, thickness * 0.95),
            mat_boss, part_base + 2,
        )

    def add_open_or_closed_tome(
        self,
        center: tuple[float, float, float],
        width: float,
        height: float,
        thickness: float,
        mat_cover: int,
        mat_pages: int,
        mat_trim: int,
        mat_sigil: int,
        part_base: int,
        open_angle_deg: float = 0.0,
        rot_mat: np.ndarray | None = None,
    ) -> None:
        """Leather-bound spell grimoire (closed or V-opened) with spine ribs, gilded clasps & pages."""
        R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
        c = np.asarray(center, dtype=np.float32)
        if abs(open_angle_deg) < 2.0:
            # Closed ornate tome
            self.add_beveled_box(
                center, (width, height, thickness), max(0.5, thickness * 0.18),
                mat_cover, part_base, rot_mat=R, relief=RELIEF_BROCADE,
            )
            # Layered parchment page block peeking from right/top/bottom
            pg_c = c + R @ np.array([width * 0.06, 0.0, 0.0], dtype=np.float32)
            self.add_beveled_box(
                (float(pg_c[0]), float(pg_c[1]), float(pg_c[2])),
                (width * 0.92, height * 0.90, thickness * 0.68), 0.35,
                mat_pages, part_base + 1, rot_mat=R, relief=RELIEF_WOOD_PLANKS,
            )
            # Spine ridge & raised spine bands
            sp_b = c + R @ np.array([-width * 0.48, -height * 0.46, 0.0], dtype=np.float32)
            sp_t = c + R @ np.array([-width * 0.48, height * 0.46, 0.0], dtype=np.float32)
            self.sculpt_capsule(
                (float(sp_b[0]), float(sp_b[1]), float(sp_b[2])),
                (float(sp_t[0]), float(sp_t[1]), float(sp_t[2])),
                thickness * 0.56, thickness * 0.56, mat_cover, part_base + 2,
            )
            for ry in (-0.32, 0.0, 0.32):
                rb = c + R @ np.array([-width * 0.48, ry * height, 0.0], dtype=np.float32)
                self.sculpt_ellipsoid(
                    (float(rb[0]), float(rb[1]), float(rb[2])),
                    (thickness * 0.65, height * 0.06, thickness * 0.65),
                    mat_trim, part_base + 3, local_rot=R,
                )
            # Gilded corner clasps & central glowing sigil
            for sx in (-1.0, 1.0):
                for sy in (-1.0, 1.0):
                    cp = c + R @ np.array([sx * width * 0.42, sy * height * 0.42, thickness * 0.46], dtype=np.float32)
                    self.sculpt_ellipsoid(
                        (float(cp[0]), float(cp[1]), float(cp[2])),
                        (width * 0.12, height * 0.10, thickness * 0.22),
                        mat_trim, part_base + 3, local_rot=R,
                    )
            sg = c + R @ np.array([width * 0.04, 0.0, thickness * 0.54], dtype=np.float32)
            self.add_faceted_gem(
                (float(sg[0]), float(sg[1]), float(sg[2])),
                (width * 0.20, height * 0.20, thickness * 0.32),
                mat_sigil, part_base + 4, rot_mat=R, n_sides=6,
            )
        else:
            # V-opened floating grimoire (two angled wing covers + arched page leaves)
            ang = float(open_angle_deg)
            hw = width * 0.52
            for side in (-1.0, 1.0):
                R_leaf = R @ rot_y(-side * ang)
                off_c = c + R_leaf @ np.array([side * hw * 0.52, 0.0, 0.0], dtype=np.float32)
                self.add_beveled_box(
                    (float(off_c[0]), float(off_c[1]), float(off_c[2])),
                    (hw, height, thickness * 0.36), 0.35,
                    mat_cover, part_base, rot_mat=R_leaf, relief=RELIEF_BARK,
                )
                off_p = c + R_leaf @ np.array([side * hw * 0.48, 0.0, thickness * 0.34], dtype=np.float32)
                self.add_beveled_box(
                    (float(off_p[0]), float(off_p[1]), float(off_p[2])),
                    (hw * 0.88, height * 0.88, thickness * 0.42), 0.30,
                    mat_pages, part_base + 1, rot_mat=R_leaf, relief=RELIEF_NONE,
                )
                # Gilded outer edge clasp
                cl = c + R_leaf @ np.array([side * hw * 0.94, 0.0, thickness * 0.06], dtype=np.float32)
                self.sculpt_ellipsoid(
                    (float(cl[0]), float(cl[1]), float(cl[2])),
                    (width * 0.08, height * 0.14, thickness * 0.32),
                    mat_trim, part_base + 2, local_rot=R_leaf,
                )
            # Central leather spine hinge
            sp_b = c + R @ np.array([0.0, -height * 0.48, -thickness * 0.25], dtype=np.float32)
            sp_t = c + R @ np.array([0.0, height * 0.48, -thickness * 0.25], dtype=np.float32)
            self.sculpt_capsule(
                (float(sp_b[0]), float(sp_b[1]), float(sp_b[2])),
                (float(sp_t[0]), float(sp_t[1]), float(sp_t[2])),
                thickness * 0.42, thickness * 0.42, mat_trim, part_base + 3,
            )

    def add_rainbow_swirl_disc(
        self,
        center: tuple[float, float, float],
        radius: float,
        thickness: float,
        mats_rainbow: list[int],
        part_id: int,
        rot_mat: np.ndarray | None = None,
        turns: float = 1.65,
    ) -> None:
        """
        True 3D plump cushion lollipop disc segmented into crisp Archimedean rainbow spiral bands
        so both 32x32 icon and 4-angle 48x48 held views show vibrant glossy spiral stripes!
        """
        R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
        c = np.asarray(center, dtype=np.float32)
        n_colors = max(1, len(mats_rainbow))
        n_r = 12
        n_th = 36
        rs = np.linspace(0.0, float(radius), n_r, dtype=np.float32)
        ths = np.linspace(0.0, math.tau, n_th, endpoint=False, dtype=np.float32)

        # Build front & back rounded pillow grid
        verts_f = np.zeros((n_r * n_th, 3), dtype=np.float32)
        verts_b = np.zeros((n_r * n_th, 3), dtype=np.float32)
        for ir in range(n_r):
            r = float(rs[ir])
            u = r / max(1e-4, float(radius))
            # Plump glossy candy cushion profile with soft spiral ridge relief
            z_bulge = float(thickness) * 0.5 * math.sqrt(max(0.02, 1.0 - (u ** 2.4)))
            for it in range(n_th):
                th = float(ths[it])
                spiral_wave = 0.08 * float(thickness) * math.sin(th * n_colors - u * turns * math.tau)
                zp = z_bulge + spiral_wave * (0.25 + 0.75 * u)
                idx = ir * n_th + it
                verts_f[idx] = (math.cos(th) * r, math.sin(th) * r, zp)
                verts_b[idx] = (math.cos(th) * r, math.sin(th) * r, -zp)

        all_v = np.vstack([verts_f, verts_b])
        all_v_w = c[None, :] + (all_v @ R.T)
        off_b = n_r * n_th

        # Bucket triangles by Archimedean spiral color index!
        tris_by_mat: dict[int, list[tuple[int, int, int]]] = {m: [] for m in mats_rainbow}
        for ir in range(n_r - 1):
            um = 0.5 * (float(rs[ir]) + float(rs[ir + 1])) / max(1e-4, float(radius))
            for it in range(n_th):
                itn = (it + 1) % n_th
                thm = float(ths[it]) + (math.pi / n_th)
                phase = (thm / math.tau - um * turns) % 1.0
                c_idx = int(phase * n_colors) % n_colors
                m_id = mats_rainbow[c_idx]
                a = ir * n_th + it
                b = ir * n_th + itn
                d = (ir + 1) * n_th + it
                e = (ir + 1) * n_th + itn
                # Front face (+Z)
                tris_by_mat[m_id].append((a, b, e))
                tris_by_mat[m_id].append((a, e, d))
                # Back face (-Z)
                tris_by_mat[m_id].append((off_b + a, off_b + e, off_b + b))
                tris_by_mat[m_id].append((off_b + a, off_b + d, off_b + e))
                # Outer rim stitch
                if ir == n_r - 2:
                    tris_by_mat[m_id].append((d, e, off_b + e))
                    tris_by_mat[m_id].append((d, off_b + e, off_b + d))

        all_tris = []
        for tlist in tris_by_mat.values():
            all_tris.extend(tlist)
        vn_all = _compute_smooth_vertex_normals(all_v_w, np.asarray(all_tris, dtype=np.int32))
        for m_id, tlist in tris_by_mat.items():
            if tlist:
                self.add_smooth_mesh(
                    all_v_w, np.asarray(tlist, dtype=np.int32), vn_all,
                    m_id, part_id, relief=RELIEF_NONE, v_uvw=all_v, double_sided=False,
                )

    def add_armor_cuirass(
        self,
        center: tuple[float, float, float],
        width: float,
        height: float,
        depth: float,
        mat_plate: int,
        mat_trim: int,
        mat_accent: int,
        part_base: int,
        relief: int = RELIEF_FLUTED_ARMOR,
        pauldron_scale: float = 1.0,
        waist_flare: float = 0.85,
    ) -> None:
        """
        Composable anatomical 3D sculpted armor breastplate + layered pauldrons + gorget + faulds.
        Replaces flat cylinder templates with true chest taper, ribcage camber & shoulder silhouette!
        """
        cx, cy, cz = float(center[0]), float(center[1]), float(center[2])
        hw, hh, hd = float(width) * 0.5, float(height) * 0.5, float(depth) * 0.5

        def _torso_r(vt: float, th: float) -> tuple[float, float]:
            # vt=0 waist/faulds hem, vt=0.35 narrow waist, vt=0.72 broad chest, vt=1.0 collar
            if vt < 0.35:
                u = vt / 0.35
                w_f = waist_flare * (1.06 - 0.24 * u)
                d_f = 0.78 - 0.08 * u
            elif vt < 0.78:
                u = (vt - 0.35) / 0.43
                w_f = 0.82 * waist_flare + (1.06 - 0.82 * waist_flare) * math.sin(u * math.pi * 0.5)
                d_f = 0.70 + 0.36 * math.sin(u * math.pi * 0.75)
            else:
                u = (vt - 0.78) / 0.22
                w_f = 1.06 - 0.48 * (u ** 1.4)
                d_f = 0.92 - 0.38 * (u ** 1.3)
            # Prominent front pectoral ridge at sin(th) > 0
            chest_bulge = 1.0 + 0.18 * max(0.0, math.sin(th)) * math.sin(vt * math.pi)
            return hw * w_f, hd * d_f * chest_bulge

        self.add_lofted_shell(
            [(cx, cy - hh, cz), (cx, cy, cz), (cx, cy + hh * 0.92, cz)],
            _torso_r, mat_plate, part_base, relief=relief, n_rings=14, n_sides=20,
            cap_start=True, cap_end=True,
        )
        # Sculpted collar gorget ring
        self.add_ring_torus(
            (cx, cy + hh * 0.84, cz), hw * 0.54, max(0.85, hd * 0.22),
            mat_trim, part_base + 1, rot_mat=rot_x(90.0), n_seg=20, n_sides=8,
        )
        # Sculpted waist belt + buckle clasp
        self.add_ring_torus(
            (cx, cy - hh * 0.36, cz), hw * 0.74 * waist_flare, max(0.95, hd * 0.22),
            mat_trim, part_base + 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=8,
        )
        self.add_beveled_box(
            (cx, cy - hh * 0.36, cz + hd * 0.80),
            (hw * 0.44, hh * 0.24, hd * 0.35), 0.35,
            mat_accent, part_base + 3,
        )
        # Paired curved multi-tier shoulder pauldrons
        if pauldron_scale > 0.05:
            ps = float(pauldron_scale)
            for side in (-1.0, 1.0):
                px = cx + side * hw * 0.96
                py = cy + hh * 0.62
                self.sculpt_ellipsoid(
                    (px, py, cz),
                    (hw * 0.46 * ps, hh * 0.34 * ps, hd * 0.88 * ps),
                    mat_plate, part_base + 4 + (0 if side < 0 else 1),
                    local_rot=rot_z(-side * 19.5), relief=relief,
                )
                # Pauldron trim ridge
                self.sculpt_capsule(
                    (px - side * hw * 0.28 * ps, py + hh * 0.22 * ps, cz + hd * 0.35),
                    (px + side * hw * 0.34 * ps, py - hh * 0.14 * ps, cz + hd * 0.35),
                    max(0.65, hd * 0.16), max(0.55, hd * 0.14),
                    mat_trim, part_base + 6,
                )

    def add_armor_greaves(
        self,
        center: tuple[float, float, float],
        width: float,
        height: float,
        depth: float,
        mat_plate: int,
        mat_trim: int,
        mat_boot: int,
        part_base: int,
        relief: int = RELIEF_FLUTED_ARMOR,
    ) -> None:
        """Paired articulated 3D armored shin-greaves, knee poleyns & sabaton boots in 3/4 stance."""
        cx, cy, cz = float(center[0]), float(center[1]), float(center[2])
        hw, hh, hd = float(width) * 0.5, float(height) * 0.5, float(depth) * 0.5
        leg_dx = hw * 0.52
        for idx, side in enumerate((-1.0, 1.0)):
            lx = cx + side * leg_dx
            lz = cz + (0.6 if side > 0 else -0.6)
            p_base = part_base + idx * 4
            # Upper cuisse / thigh cuff & tapered armored greave shin
            self.add_lofted_shell(
                [(lx, cy - hh * 0.72, lz), (lx, cy + hh * 0.08, lz), (lx, cy + hh * 0.92, lz)],
                lambda vt, th: (
                    hw * (0.28 + 0.16 * vt + 0.05 * math.sin(vt * math.pi)),
                    hd * (0.38 + 0.20 * vt),
                ),
                mat_plate, p_base, relief=relief, n_rings=10, n_sides=14,
                cap_start=True, cap_end=True,
            )
            # Articulated knee poleyn cap with trim wing
            self.sculpt_ellipsoid(
                (lx, cy + hh * 0.24, lz + hd * 0.36),
                (hw * 0.34, hh * 0.20, hd * 0.34),
                mat_trim, p_base + 1,
            )
            # Top thigh trim band
            self.add_ring_torus(
                (lx, cy + hh * 0.84, lz), hw * 0.42, max(0.65, hd * 0.14),
                mat_trim, p_base + 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=8,
            )
            # Sculpted armored sabaton boot toe jutting forward along +Z
            self.sculpt_capsule(
                (lx, cy - hh * 0.74, lz - hd * 0.12),
                (lx + side * hw * 0.08, cy - hh * 0.82, lz + hd * 0.92),
                hw * 0.34, hw * 0.24, mat_boot, p_base + 3,
            )


# ==============================================================================
# PIXEL-ART POST-DETAIL HELPERS (GLINTS, STRINGS, RUNES)
# ==============================================================================
def paint_pixel_glint(
    albedo: np.ndarray,
    emissive: np.ndarray,
    px: int,
    py: int,
    rgb: tuple[int, int, int] = (255, 255, 255),
    emit: bool = False,
    cross: bool = False,
) -> None:
    """Paint crisp 1px specular jewel/glass glint (or tiny 3px star sparkle) inside alpha mask."""
    h, w = albedo.shape[:2]
    if 1 <= px < w - 1 and 1 <= py < h - 1:
        albedo[py, px] = (*rgb, 255)
        if emit:
            emissive[py, px] = (*rgb, 255)
        if cross:
            soft = (min(255, rgb[0] - 25), min(255, rgb[1] - 20), min(255, rgb[2] - 10))
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                xx, yy = px + dx, py + dy
                if 1 <= xx < w - 1 and 1 <= yy < h - 1 and albedo[yy, xx, 3] > 0:
                    albedo[yy, xx] = (*soft, 255)
                    if emit:
                        emissive[yy, xx] = (*soft, 255)


def paint_pixel_line(
    albedo: np.ndarray,
    emissive: np.ndarray,
    p0: tuple[int, int],
    p1: tuple[int, int],
    rgb: tuple[int, int, int],
    emit: bool = False,
) -> None:
    """Crisp 1px Bresenham line for bowstrings, harp strings, or chain links."""
    h, w = albedo.shape[:2]
    x0, y0 = int(p0[0]), int(p0[1])
    x1, y1 = int(p1[0]), int(p1[1])
    steps = max(1, max(abs(x1 - x0), abs(y1 - y0)))
    for i in range(steps + 1):
        t = i / float(steps)
        x = int(round(x0 + (x1 - x0) * t))
        y = int(round(y0 + (y1 - y0) * t))
        if 1 <= x < w - 1 and 1 <= y < h - 1:
            albedo[y, x] = (*rgb, 255)
            if emit:
                emissive[y, x] = (*rgb, 255)


# ==============================================================================
# DUAL RENDERER: NATIVE 32x32 AUTO-FITTED ICON + 48x48 x 4-BAND HELD ATLAS
# ==============================================================================
def _resolve_spec_materials(
    spec: dict[str, Any],
    palettes: dict[str, list[tuple[int, int, int]]],
) -> tuple[dict[int, list[tuple[int, int, int]]], dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]], set[int], dict[int, int]]:
    ramps: dict[int, list[tuple[int, int, int]]] = {}
    for mat_id, pname in spec["mats"].items():
        if pname not in palettes:
            raise KeyError(f"Item '{spec['item_id']}' references unknown palette '{pname}'")
        ramps[int(mat_id)] = palettes[pname]
    emissive = {int(k): v for k, v in spec.get("emissive", {}).items()}
    spec_mats = {int(k) for k in spec.get("spec_mats", set())}
    pattern_swaps = {int(k): int(v) for k, v in spec.get("pattern_swaps", {}).items()}
    return ramps, emissive, spec_mats, pattern_swaps


def _build_item_scene(spec: dict[str, Any]) -> ItemSculptBuilder:
    sc = ItemSculptBuilder()
    # Provide convenience name->mat_id lookup alongside numeric IDs
    mat_lookup: dict[str, int] = {}
    for mid, pname in spec["mats"].items():
        if pname not in mat_lookup:
            mat_lookup[pname] = int(mid)
    spec["build_fn"](sc, mat_lookup)
    return sc


def _has_border_touch(img: Image.Image) -> bool:
    a = np.asarray(img)[..., 3] > 0
    return bool(np.any(a[0, :]) or np.any(a[-1, :]) or np.any(a[:, 0]) or np.any(a[:, -1]))


def render_icon_32(
    spec: dict[str, Any],
    palettes: dict[str, list[tuple[int, int, int]]],
    scene: ItemSculptBuilder | None = None,
) -> Image.Image:
    """
    Render a crisp native 32x32 Pixel-PBR inventory icon directly on a 32x32 SculptBuffer:
      1. Auto-measures exact projected silhouette on a 96x96 dry-run buffer with icon tilt/yaw/pitch.
      2. Computes exact uniform scale & 2D center shift so body spans `icon_fill` (~26 px)
         and sits dead-center inside [1..30] x [1..30] with crisp 1px dark selective outline.
      3. Retries with gentle 0.92 shrink if any outline pixel touches border 0 or 31.
    """
    sc = _build_item_scene(spec) if scene is None else scene
    ramps, emissive, spec_mats, pattern_swaps = _resolve_spec_materials(spec, palettes)

    tilt_deg = float(spec.get("icon_tilt_deg", -40.0 if spec["style"] in ("tool", "raised") else 0.0))
    yaw_deg = float(spec.get("icon_yaw_deg", -18.0))
    pitch_deg = float(spec.get("icon_pitch_deg", 12.0))
    icon_fill = float(spec.get("icon_fill", 26.0))
    outline_ink = spec.get("outline_ink", (16, 11, 24))
    post_icon_fn = spec.get("post_icon_fn", None)

    bmin, bmax = sc.bounds_3d()
    mid3 = 0.5 * (bmin + bmax)
    R_icon = rot_z(tilt_deg)
    if "icon_extra_rot" in spec and spec["icon_extra_rot"] is not None:
        R_icon = R_icon @ np.asarray(spec["icon_extra_rot"], dtype=np.float32)

    # Dry-run projection on 96x96 centered at (47.5, 47.5)
    dry_w = 96
    dry_buf = SculptBuffer(dry_w, dry_w, pitch_deg=pitch_deg, foot_row_from_bottom=(dry_w - 1) * 0.5)
    dry_buf.set_camera_yaw(yaw_deg)
    off_center = -(R_icon @ mid3)
    sc.render_transformed(dry_buf, rot=R_icon, scale=1.0, offset=off_center, min_capsule_r=0.0)

    ys, xs = np.nonzero(dry_buf.mat > 0)
    if len(xs) == 0:
        raise RuntimeError(f"Item '{spec['item_id']}' produced empty geometry on icon dry-run!")

    x0, x1 = float(xs.min()), float(xs.max())
    y0, y1 = float(ys.min()), float(ys.max())
    span = max(1.0, max(x1 - x0 + 1.0, y1 - y0 + 1.0))
    cx_dry = 0.5 * (x0 + x1) - dry_buf.cx_col
    # In screen coords, +Y_down = dry_w - 1 - foot - cam_y => cam_y_center = (dry_w - 1 - foot) - cy_px
    cy_dry_up = (dry_w - 1.0 - dry_buf.foot_row_from_bottom) - 0.5 * (y0 + y1)

    s_fit = min(2.2, icon_fill / span)

    final_alb = None
    for _attempt in range(5):
        buf = SculptBuffer(32, 32, pitch_deg=pitch_deg, foot_row_from_bottom=15.5)
        buf.set_camera_yaw(yaw_deg)
        # Shift camera pixel center so projected silhouette center lands dead-on (15.5, 15.5)
        buf.cx_col = 15.5 - cx_dry * s_fit
        buf.foot_row_from_bottom = 15.5 + cy_dry_up * s_fit
        # Recompute pixel grids matching shifted cx_col & foot_row_from_bottom!
        xs_g = np.arange(32, dtype=np.float32) - buf.cx_col
        ys_g = (31.0 - buf.foot_row_from_bottom) - np.arange(32, dtype=np.float32)
        buf.gx, buf.gy = np.meshgrid(xs_g, ys_g)

        sc.render_transformed(buf, rot=R_icon, scale=s_fit, offset=off_center * s_fit, min_capsule_r=0.38)
        alb, _, _ = shade_sculpt_buffer(
            buf, ramps,
            emissive_mats=emissive,
            spec_mat_ids=spec_mats,
            outline_ink=outline_ink,
            pattern_swaps=pattern_swaps,
            post_paint_fn=post_icon_fn,
        )
        final_alb = alb
        if not _has_border_touch(alb):
            break
        s_fit *= 0.91

    assert final_alb is not None
    return final_alb


def render_held_4bands_48(
    spec: dict[str, Any],
    palettes: dict[str, list[tuple[int, int, int]]],
    scene: ItemSculptBuilder | None = None,
) -> list[tuple[Image.Image, Image.Image, Image.Image]]:
    """
    Render the 4 camera angle bands (48x48 each, Albedo + 3D Normal + HDR Emissive) matching
    `HeldItem2D3D.update_third_person`:
      - Band 0: Front / 3/4 Level (+8.5 deg, yaw0=-16 deg) [also used by DroppedItem!]
      - Band 1: Side / Turned Profile (+8.5 deg, yaw1=+64 deg)
      - Band 2: High-Angle Top-Tilt (+28.0 deg, yaw2=-18 deg)
      - Band 3: Low-Angle Bottom-Tilt (-16.0 deg, yaw3=-18 deg)

    Preserves exact grip pivot `(24, 36)` for upright 'tool'/'raised' items and open-palm cradle
    for 'carry'/'heavy' items, with automatic grip-locked shrink ONLY if an extreme tip touches
    border 0 or 47.
    """
    sc = _build_item_scene(spec) if scene is None else scene
    ramps, emissive, spec_mats, pattern_swaps = _resolve_spec_materials(spec, palettes)

    style = spec["style"]
    is_upright = style in ("tool", "raised")
    foot_row = float(spec.get("held_foot_row", 5.5 if is_upright else 11.5))
    pivot = np.array([0.0, 6.0 if is_upright else 10.0, 0.0], dtype=np.float32)

    default_yaws = (-16.0, 64.0, -18.0, -18.0)
    yaws = tuple(float(y) for y in spec.get("held_yaws", default_yaws))
    pitches = (8.5, 8.5, 28.0, -16.0)
    held_scale = float(spec.get("held_scale", 1.0))
    held_rot = spec.get("held_rot", None)
    R_h = np.eye(3, dtype=np.float32) if held_rot is None else np.asarray(held_rot, dtype=np.float32)
    outline_ink = spec.get("outline_ink", (16, 11, 24))
    post_held_fn = spec.get("post_held_fn", None)

    scale_try = held_scale
    bands_out: list[tuple[Image.Image, Image.Image, Image.Image]] = []
    for _attempt in range(6):
        bands_out = []
        clipped = False
        # Scale strictly around grip pivot so pixel (24, 36) stays locked in the character's hand!
        off = pivot - scale_try * (R_h @ pivot)
        for bi in range(4):
            buf = SculptBuffer(48, 48, pitch_deg=pitches[bi], foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaws[bi])
            sc.render_transformed(buf, rot=R_h, scale=scale_try, offset=off, min_capsule_r=0.0)
            p_fn = None if post_held_fn is None else (lambda a, e, b, _bi=bi: post_held_fn(a, e, b, _bi))
            alb, nrm, emi = shade_sculpt_buffer(
                buf, ramps,
                emissive_mats=emissive,
                spec_mat_ids=spec_mats,
                outline_ink=outline_ink,
                pattern_swaps=pattern_swaps,
                post_paint_fn=p_fn,
            )
            if _has_border_touch(alb):
                clipped = True
            bands_out.append((alb, nrm, emi))
        if not clipped:
            break
        scale_try *= 0.91

    return bands_out


def render_item_assets(
    spec: dict[str, Any],
    palettes: dict[str, list[tuple[int, int, int]]] | None = None,
) -> tuple[Image.Image | None, list[tuple[Image.Image, Image.Image, Image.Image]] | None]:
    """Build scene once and render (icon_32 | None, held_4bands_48 | None)."""
    p = build_item_palettes() if palettes is None else palettes
    sc = _build_item_scene(spec)
    icon_img = render_icon_32(spec, p, scene=sc) if spec.get("icon_file") else None
    atlas_s = str(spec.get("atlas", "") or "")
    held_bands = (
        render_held_4bands_48(spec, p, scene=sc)
        if (atlas_s in ("base", "ext") or atlas_s.startswith("batch_"))
        else None
    )
    return icon_img, held_bands


def validate_module_specs(specs: list[dict[str, Any]], label: str = "module") -> None:
    """
    Standalone validation check runnable by every subagent before completing:
      - Verifies all palette keys exist
      - Verifies 0 duplicate IDs or (atlas, slot) collisions
      - Renders every icon (32x32) and 4-band held cell (48x48) and asserts 0 border clips
        and healthy non-empty pixel density.
    """
    p = build_item_palettes()
    seen_ids: set[str] = set()
    seen_slots: set[tuple[str, int]] = set()
    icon_count = 0
    held_count = 0

    for spec in specs:
        iid = spec["item_id"]
        assert iid not in seen_ids, f"Duplicate item_id '{iid}'"
        seen_ids.add(iid)
        atlas = spec.get("atlas")
        slot = spec.get("slot")
        if atlas is not None:
            assert atlas in ("base", "ext") or str(atlas).startswith("batch_"), f"Invalid atlas '{atlas}' on '{iid}'"
            assert isinstance(slot, int), f"Missing int slot on '{iid}'"
            key = (atlas, slot)
            assert key not in seen_slots, f"Duplicate slot {key} on '{iid}'"
            seen_slots.add(key)

        icon_img, held_bands = render_item_assets(spec, p)
        if icon_img is not None:
            assert icon_img.size == (32, 32), f"{iid}: bad icon size {icon_img.size}"
            alpha = np.asarray(icon_img)[..., 3] > 0
            px_cnt = int(np.sum(alpha))
            assert px_cnt >= 140, f"{iid}: icon too sparse ({px_cnt} px < 140)"
            assert not _has_border_touch(icon_img), f"{iid}: icon touches 32x32 border!"
            icon_count += 1
        if held_bands is not None:
            assert len(held_bands) == 4
            for bi, (alb, nrm, emi) in enumerate(held_bands):
                assert alb.size == (48, 48) and nrm.size == (48, 48) and emi.size == (48, 48)
                px_cnt = int(np.sum(np.asarray(alb)[..., 3] > 0))
                assert px_cnt >= 95, f"{iid} band {bi}: held cell too sparse ({px_cnt} px < 95)"
                assert not _has_border_touch(alb), f"{iid} band {bi}: held cell touches 48x48 border!"
            held_count += 1

    print(
        f"[OK:{label}] Verified {len(specs)} specs "
        f"({icon_count} crisp 32x32 icons, {held_count} x 4-band 48x48 held items, 0 clips)!"
    )


if __name__ == "__main__":
    p = build_item_palettes()
    print(f"[lib_item_sculptor] Loaded {len(p)} 6-tone hue-shifted palettes.")

    # Quick smoke test exercising ingot, crystal, potion, ornate blade, shield, tome, armor & lollipop
    def _smoke_blade(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        sc.add_ornate_blade((0.0, 9.0, 0.0), (0.0, 36.0, 0.0), 3.6, 1.5, 1, 3, 2, part_id=1, guard_span=2.1)

    def _smoke_ingot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        sc.add_beveled_ingot((0.0, 8.0, 0.0), 20.0, 12.0, 9.0, 2.0, 1, 2, part_id=1, rot_mat=rot_y(15.0))

    def _smoke_lollipop(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
        sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 19.0, 0.0), 1.0, 1.0, 7, 1)
        sc.add_rainbow_swirl_disc((0.0, 27.0, 0.0), 10.5, 3.8, [1, 2, 3, 4, 5, 6], part_id=2)

    smoke_specs = [
        {
            "item_id": "_smoke_blade", "icon_file": "_smoke_blade.png", "atlas": "base", "slot": 0,
            "style": "tool", "build_fn": _smoke_blade,
            "mats": {1: "silver", 2: "gold", 3: "cyan_core"},
            "emissive": {3: ((185, 250, 255), (65, 200, 245))},
            "spec_mats": {1, 2}, "icon_tilt_deg": -42.0,
        },
        {
            "item_id": "_smoke_ingot", "icon_file": "_smoke_ingot.png", "atlas": "base", "slot": 1,
            "style": "carry", "build_fn": _smoke_ingot,
            "mats": {1: "copper", 2: "gold"}, "spec_mats": {1, 2}, "icon_tilt_deg": 0.0,
        },
        {
            "item_id": "_smoke_lollipop", "icon_file": "_smoke_lollipop.png", "atlas": "ext", "slot": 0,
            "style": "tool", "build_fn": _smoke_lollipop,
            "mats": {
                1: "lollipop_red", 2: "lollipop_orange", 3: "lollipop_yellow",
                4: "lollipop_green", 5: "lollipop_sky", 6: "void_purple", 7: "lollipop_stick_white",
            },
            "spec_mats": {1, 2, 3, 4, 5, 6}, "icon_tilt_deg": -38.0,
        },
    ]
    validate_module_specs(smoke_specs, label="smoke_test")
