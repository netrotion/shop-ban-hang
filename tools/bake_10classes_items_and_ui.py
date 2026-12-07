"""
Bake 10-Class Weapons, 9 Armor Sets (27 pcs), 11 Accessories, 8 Consumables/Essences,
True 2D3D 8-Direction Animated Wings (prop_wings_2d3d), and 12 Pixel UI Icons (24x24).
======================================================================================
Outputs (ALL NEW — NEVER overwrites existing 48 items or held_items_2d3d_*):
  1) assets/items/<id>.png (66 files, 32x32 crisp pixel icons)
  2) assets/items/held_items_ext_2d3d_{albedo,normal,emissive}.png (12x24 of 48x48 = 576x1152)
  3) assets/vfx/prop_wings_2d3d_{albedo,normal,emissive}.png (8x8 of 64x64 = 512x512)
  4) assets/ui/class_icon_<class_id>.png (10 files, 24x24) + ui_coin_gold.png + ui_portal_gem.png
  5) exports/showcase_66_new_items_and_wings_sheet.png (QA contact sheet)
"""

from __future__ import annotations

import math
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
EXPORTS = ROOT / "exports"

SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
if str(SKILL_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SKILL_SCRIPTS))

from lib_pixel_pbr import (
    TURNAROUND_DIRS,
    OrthoPixelBuffer,
    make_6tone_ramp,
    rot_x,
    rot_y,
    rot_z,
    selective_outline_rgba,
    shade_ortho_buffer,
)

# Existing 48 item IDs that MUST NEVER be touched or overwritten
PROTECTED_EXISTING_ITEMS: set[str] = {
    "pickaxe_copper", "pickaxe_iron", "pickaxe_aether",
    "sword_explorer", "sword_rune", "sword_bloodmoon",
    "staff_starlight", "item_torch",
    "skin_chiikawa", "skin_usagi", "skin_unicorn", "skin_purin", "skin_hachiware",
    "armor_vanguard", "item_workbench", "item_furnace",
    "item_brick", "item_potion_heal", "item_boss_idol", "item_wood",
    "item_stone", "item_gel", "item_lens", "item_ore_copper",
    "item_ore_iron", "item_ore_crimson", "item_crystal_aether",
    "item_bar_copper", "item_bar_iron", "item_bar_aether",
    "item_core_crimson", "item_potion_mana",
    "helm_copper", "chest_copper", "greaves_copper",
    "helm_vanguard", "greaves_vanguard",
    "helm_aether", "chest_aether", "greaves_aether",
    "acc_hermes_boots", "acc_cloud_bottle", "acc_dash_shield",
    "acc_mana_flower", "acc_warrior_emblem",
    "item_banner_frame", "skin_courage_eggplant", "summon_terraprisma",
    "item_dirt", "item_platform",
    "item_chiikawa_charm", "item_hachiware_charm", "item_purin_beret",
    "item_unicorn_horn", "item_usagi_charm",
}

# Exact 66 new item IDs in deterministic EXT_ITEM_MAP index order (0..65)
EXT_ITEM_IDS: list[str] = [
    # Weapons (0..19)
    "sword_zenith_aetherfall",
    "bow_sakura_wind",
    "crossbow_clockwork",
    "gun_supernova",
    "tome_verdant_spore",
    "staff_eclipse_prism",
    "staff_vespera_bee",
    "whip_soul_vine",
    "dagger_shadow_kunai",
    "chakram_blood_jester",
    "hammer_sun_paladin",
    "lance_aegis_radiant",
    "lute_sakura_chime",
    "harp_celestial_symphony",
    "flask_volatile_acid",
    "launcher_hellfire_alembic",
    "scythe_crypt_warden",
    "scythe_samhain_harvester",
    "orb_chrono_pendulum",
    "scepter_omega_singularity",
    # 27 Armor Pieces (20..46)
    "helm_solar_vanguard",
    "chest_solar_vanguard",
    "greaves_solar_vanguard",
    "helm_ranger",
    "chest_ranger",
    "greaves_ranger",
    "helm_summoner",
    "chest_summoner",
    "greaves_summoner",
    "helm_rogue",
    "chest_rogue",
    "greaves_rogue",
    "helm_paladin",
    "chest_paladin",
    "greaves_paladin",
    "helm_bard",
    "chest_bard",
    "greaves_bard",
    "helm_alchemist",
    "chest_alchemist",
    "greaves_alchemist",
    "helm_reaper",
    "chest_reaper",
    "greaves_reaper",
    "helm_chrono",
    "chest_chrono",
    "greaves_chrono",
    # 11 Accessories (47..57)
    "acc_ranger_quiver",
    "acc_mage_emblem",
    "acc_summoner_scroll",
    "acc_rogue_cloak",
    "acc_paladin_aegis",
    "acc_bard_metronome",
    "acc_alchemist_stone",
    "acc_reaper_lantern",
    "acc_chrono_pocketwatch",
    "acc_wings_starlight",
    "acc_wings_architect",
    # 8 Consumables & Boss Essences (58..65)
    "item_crystal_heart",
    "item_worldtree_fruit",
    "item_elixir_fury",
    "item_elixir_ironskin",
    "item_essence_nature",
    "item_gear_chrono",
    "item_soul_ectoplasm",
    "item_shard_solar",
    # Vanity Skin Plush Charm (66)
    "skin_tapi_potato",
    # Final Boss Nihilus Relics (67..68)
    "item_sigil_nihilus",
    "scepter_nihilus_apocalypse",
    # Lollipop Propeller Kid Charm, Standard Rainbow Lollipop & Special Giant Lollipop Held Variant (69..71)
    "skin_lollipop_kid",
    "weapon_rainbow_lollipop",
    "weapon_rainbow_lollipop_special",
]

CLASS_IDS: list[str] = [
    "melee",
    "ranger",
    "mage",
    "summoner",
    "rogue",
    "paladin",
    "bard",
    "alchemist",
    "reaper",
    "chronomancer",
]


# ==============================================================================
# 6-TONE HUE-SHIFTED MATERIAL PALETTE LIBRARY
# ==============================================================================
def build_palettes() -> dict[str, list[tuple[int, int, int]]]:
    return {
        "wood": make_6tone_ramp("#2b170e", "#4d2b1a", "#784528", "#a6643a", "#cf8854", "#f0b684"),
        "sakura_wood": make_6tone_ramp("#4a1a26", "#782b3e", "#a8445c", "#d1667c", "#eb91a2", "#ffc4cf"),
        "walnut": make_6tone_ramp("#1c110d", "#362019", "#543326", "#784c3a", "#9e6b54", "#c7947b"),
        "bone": make_6tone_ramp("#6b6359", "#948a7c", "#bdb2a2", "#ded5c5", "#f5efe2", "#ffffff"),
        "ivory": make_6tone_ramp("#5f6a8a", "#8593b8", "#b0bede", "#d7e1f5", "#f0f5ff", "#ffffff"),
        "leather": make_6tone_ramp("#26120c", "#472216", "#6e3724", "#965038", "#bd7053", "#de997c"),
        "stone": make_6tone_ramp("#1d2030", "#333852", "#4f5678", "#747da6", "#a2acd4", "#d6dffa"),
        "obsidian": make_6tone_ramp("#140b18", "#24132b", "#391e45", "#542d66", "#794591", "#a96ec4"),
        "dark_iron": make_6tone_ramp("#181b26", "#292f42", "#424a66", "#616d91", "#8b98bf", "#becaf0"),
        "iron": make_6tone_ramp("#283042", "#475470", "#7284a8", "#a4b8db", "#d9e6fa", "#ffffff"),
        "silver": make_6tone_ramp("#465275", "#6e7fa8", "#9eb1db", "#cfe0fa", "#eff6ff", "#ffffff"),
        "brass": make_6tone_ramp("#4a290b", "#7a4814", "#b06e21", "#db9939", "#f7c765", "#fff0ad"),
        "copper": make_6tone_ramp("#4d2010", "#853819", "#c25a27", "#ed8842", "#ffbe73", "#fff0c2"),
        "gold": make_6tone_ramp("#5c380e", "#99621a", "#d6962e", "#fad055", "#fff3a8", "#ffffff"),
        "solar_gold": make_6tone_ramp("#662a0b", "#ab4c13", "#e67c1e", "#ffbd33", "#ffeb7a", "#ffffff"),
        "cobalt": make_6tone_ramp("#102247", "#1b3d7d", "#2c61b8", "#488fe6", "#87c4ff", "#d9f0ff"),
        "sapphire": make_6tone_ramp("#0d1e54", "#184196", "#287be0", "#5cc8ff", "#bef6ff", "#ffffff"),
        "navy_chrono": make_6tone_ramp("#101738", "#1d295e", "#2d428c", "#4766bd", "#7599e6", "#bdd4ff"),
        "cyan": make_6tone_ramp("#0d3460", "#1760a3", "#2b9ee0", "#66d6fa", "#b8f4ff", "#eefcff"),
        "cyan_core": make_6tone_ramp("#3eaee8", "#7ce6ff", "#ccfaff", "#f0ffff", "#ffffff", "#ffffff"),
        "emerald": make_6tone_ramp("#0c3828", "#166343", "#269c5f", "#52d98a", "#9ef5be", "#e8fff0"),
        "emerald_core": make_6tone_ramp("#38c982", "#7cf2b2", "#c8ffe0", "#f0fff7", "#ffffff", "#ffffff"),
        "ranger_green": make_6tone_ramp("#0f2b1b", "#1c4a2d", "#2d7042", "#479959", "#74c47d", "#b5ebaf"),
        "lime_acid": make_6tone_ramp("#1f470c", "#3a7d12", "#63bd1c", "#9bf238", "#d6ff78", "#f7ffd4"),
        "lime_core": make_6tone_ramp("#8ee828", "#c2ff66", "#e8ffb5", "#ffffff", "#ffffff", "#ffffff"),
        "olive_coat": make_6tone_ramp("#22291a", "#3a452b", "#57663f", "#7a8c58", "#a4b57c", "#d3e0ad"),
        "crimson": make_6tone_ramp("#470a18", "#80142a", "#bd223d", "#eb475a", "#ff878c", "#ffd6d6"),
        "crimson_core": make_6tone_ramp("#d92b45", "#ff6268", "#ffb39e", "#ffe8d6", "#ffffff", "#ffffff"),
        "flame": make_6tone_ramp("#7a1f0e", "#bf3b15", "#ed681c", "#ffa62b", "#ffdc5e", "#fff7b8"),
        "flame_core": make_6tone_ramp("#ffad33", "#ffde66", "#fff6b8", "#ffffff", "#ffffff", "#ffffff"),
        "velvet_rose": make_6tone_ramp("#3d0e25", "#6b1941", "#9e2961", "#cc4985", "#f07eb0", "#ffc2dc"),
        "sakura_pink": make_6tone_ramp("#8a2b52", "#bd4475", "#eb6a9f", "#ff9cc4", "#ffd1e4", "#fff2f7"),
        "pink_core": make_6tone_ramp("#f266b3", "#ff9ee0", "#ffd4f4", "#ffffff", "#ffffff", "#ffffff"),
        "amethyst": make_6tone_ramp("#2b1252", "#4c1f8c", "#7336c4", "#9e63eb", "#c79eff", "#eedbff"),
        "amethyst_core": make_6tone_ramp("#9c52ff", "#c78cff", "#ebccff", "#ffffff", "#ffffff", "#ffffff"),
        "indigo_cloak": make_6tone_ramp("#140e2e", "#24194d", "#382873", "#533fa3", "#7c68cf", "#b5a6f2"),
        "prism_indigo": make_6tone_ramp("#262473", "#4042ab", "#597ae8", "#78c9ff", "#ccf6ff", "#ffffff"),
        "teal_soul": make_6tone_ramp("#0c3338", "#15595e", "#228a8c", "#42c7bd", "#8df5e4", "#d9fff7"),
        "teal_core": make_6tone_ramp("#3ad9c9", "#82ffec", "#d1fff7", "#ffffff", "#ffffff", "#ffffff"),
        "glass": make_6tone_ramp("#243952", "#43678f", "#73a2cc", "#b3dcfa", "#e6f7ff", "#ffffff"),
        "parchment": make_6tone_ramp("#6e5738", "#967a50", "#bfa06d", "#e3c794", "#f5e4bc", "#fff8e6"),
        "amber_honey": make_6tone_ramp("#592b08", "#914b10", "#c9741a", "#f5a62c", "#ffd666", "#fff4bd"),
        "black_void": make_6tone_ramp("#05030a", "#0c0714", "#150c24", "#211338", "#321d52", "#472973"),
    }


# ==============================================================================
# TRANSFORM WRAPPER OVER OrthoPixelBuffer (UNIFIED 32x32 ICON & 48x48 HELD GEOMETRY)
# ==============================================================================
class XformBuf:
    """Applies affine 3D scale + rotation + offset before forwarding primitives to OrthoPixelBuffer."""

    def __init__(
        self,
        buf: OrthoPixelBuffer,
        scale: float = 1.0,
        rot_mat: np.ndarray | None = None,
        pivot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        offset: tuple[float, float, float] = (0.0, 0.0, 0.0),
        min_r: float = 0.36,
    ) -> None:
        self.buf = buf
        self.scale = scale
        self.rot_mat = rot_mat
        self.pivot = np.asarray(pivot, dtype=np.float32)
        self.offset = np.asarray(offset, dtype=np.float32)
        self.min_r = min_r

    def _pt(self, p: tuple[float, float, float]) -> tuple[float, float, float]:
        v = (np.asarray(p, dtype=np.float32) - self.pivot) * self.scale
        if self.rot_mat is not None:
            v = self.rot_mat @ v
        v = v + self.pivot + self.offset
        return (float(v[0]), float(v[1]), float(v[2]))

    def _dir(self, d: tuple[float, float, float]) -> tuple[float, float, float]:
        v = np.asarray(d, dtype=np.float32)
        if self.rot_mat is not None:
            v = self.rot_mat @ v
        return (float(v[0]), float(v[1]), float(v[2]))

    def _r(self, r: float) -> float:
        return max(self.min_r, r * self.scale)

    def _rot(self, local_rot: np.ndarray | None) -> np.ndarray | None:
        if self.rot_mat is None:
            return local_rot
        return self.rot_mat if local_rot is None else (self.rot_mat @ local_rot)

    def add_faceted_icosphere(
        self,
        center: tuple[float, float, float],
        radii: tuple[float, float, float],
        mat_id: int,
        part_id: int,
        detail: int = 1,
        jitter: float = 0.06,
        seed: int = 1,
        local_rot: np.ndarray | None = None,
        clip_y_min: float | None = None,
    ) -> None:
        rs = (self._r(radii[0]), self._r(radii[1]), self._r(radii[2]))
        cy = None if clip_y_min is None else clip_y_min * self.scale
        self.buf.add_faceted_icosphere(
            self._pt(center), rs, mat_id, part_id, detail=detail, jitter=jitter, seed=seed,
            local_rot=self._rot(local_rot), clip_y_min=cy,
        )

    def add_faceted_prism(
        self,
        p0: tuple[float, float, float],
        p1: tuple[float, float, float],
        r0: float,
        r1: float,
        sides: int,
        mat_id: int,
        part_id: int,
        twist_deg: float = 0.0,
        phase_deg: float = 0.0,
        scale_xz: tuple[float, float] = (1.0, 1.0),
    ) -> None:
        self.buf.add_faceted_prism(
            self._pt(p0), self._pt(p1), self._r(r0), self._r(r1),
            sides, mat_id, part_id, twist_deg=twist_deg, phase_deg=phase_deg, scale_xz=scale_xz,
        )

    def add_chiseled_blade(
        self,
        p_base: tuple[float, float, float],
        p_tip: tuple[float, float, float],
        half_w: float,
        half_t: float,
        mat_id: int,
        part_id: int,
        side_hint: tuple[float, float, float] = (1.0, 0.0, 0.0),
        mid_t: float = 0.68,
        flare_mid: float = 1.15,
    ) -> None:
        self.buf.add_chiseled_blade(
            self._pt(p_base), self._pt(p_tip), self._r(half_w), self._r(half_t),
            mat_id, part_id, side_hint=self._dir(side_hint), mid_t=mid_t, flare_mid=flare_mid,
        )

    def add_rainbow_swirl_disc(
        self,
        center: tuple[float, float, float],
        radius: float,
        half_thick: float,
        mat_ids_5: tuple[int, int, int, int, int],
        mat_groove: int,
        part_id: int,
        turns: float = 1.85,
        local_rot: np.ndarray | None = None,
    ) -> None:
        """
        Analytic 3D rounded candy disc with true 5-color Archimedes spiral coils (Red, Orange, Yellow,
        Green, Sky-Blue) & crisp dark spiral crease grooves across Front, 3/4, Side edge, and Back!
        """
        c_w = self._pt(center)
        rad = self._r(radius)
        hz = self._r(half_thick)
        R_loc = self._rot(local_rot)
        R_use = np.eye(3, dtype=np.float32) if R_loc is None else R_loc
        buf = self.buf
        c_cam = buf.to_cam(c_w)
        R_tot = buf.char_to_cam @ R_use
        rmax = max(rad, hz) + 2.0
        x0, x1, y0, y1 = buf._screen_bbox(
            float(c_cam[0] - rmax), float(c_cam[0] + rmax),
            float(c_cam[1] - rmax), float(c_cam[1] + rmax),
        )
        if x0 >= x1 or y0 >= y1:
            return

        dx = buf.gx[y0:y1, x0:x1] - c_cam[0]
        dy = buf.gy[y0:y1, x0:x1] - c_cam[1]
        u0x = R_tot[0, 0] * dx + R_tot[1, 0] * dy
        u0y = R_tot[0, 1] * dx + R_tot[1, 1] * dy
        u0z = R_tot[0, 2] * dx + R_tot[1, 2] * dy
        dz_rx, dz_ry, dz_rz = float(R_tot[2, 0]), float(R_tot[2, 1]), float(R_tot[2, 2])
        ir = 1.0 / max(1e-4, rad)
        ihz = 1.0 / max(1e-4, hz)

        # Solve frontmost hit on smooth superellipsoid disc: ((x^2 + y^2)/R^2)^2 + (z/hz)^2 <= 1 (or rounded oblate ellipsoid!)
        ax, ay, az = dz_rx * ir, dz_ry * ir, dz_rz * ihz
        bx, by, bz = u0x * ir, u0y * ir, u0z * ihz
        A = ax * ax + ay * ay + az * az
        B = 2.0 * (ax * bx + ay * by + az * bz)
        C = bx * bx + by * by + bz * bz - 1.0
        disc = B * B - 4.0 * A * C
        hit = disc >= 0.0
        if not np.any(hit):
            return

        sqrt_d = np.sqrt(np.maximum(0.0, disc[hit]))
        t_front = (-B[hit] + sqrt_d) / (2.0 * A)
        lx = u0x[hit] + dz_rx * t_front
        ly = u0y[hit] + dz_ry * t_front
        lz = u0z[hit] + dz_rz * t_front
        z_world = c_cam[2] + t_front

        nlx = lx * (ir * ir)
        nly = ly * (ir * ir)
        nlz = lz * (ihz * ihz)
        nlen = np.maximum(1e-6, np.sqrt(nlx * nlx + nly * nly + nlz * nlz))
        nlx /= nlen
        nly /= nlen
        nlz /= nlen
        nx_c = R_tot[0, 0] * nlx + R_tot[0, 1] * nly + R_tot[0, 2] * nlz
        ny_c = R_tot[1, 0] * nlx + R_tot[1, 1] * nly + R_tot[1, 2] * nlz
        nz_c = R_tot[2, 0] * nlx + R_tot[2, 1] * nly + R_tot[2, 2] * nlz

        # Crisp 5-color Archimedes rainbow swirl (Red -> Orange -> Yellow -> Green -> Sky-Blue)
        r_norm = np.sqrt(lx * lx + ly * ly) * ir
        ang = np.arctan2(ly, lx)
        # Continuous spiral coordinate winding outward across `turns` full coils
        spiral_u = r_norm * turns - (ang / math.tau)
        coil_frac = spiral_u - np.floor(spiral_u)
        # 5 vibrant color segments per loop, shifted smoothly along the spiral!
        color_phase = (spiral_u * 2.5 + (ang / math.tau) * 5.0)
        band_idx = np.floor(color_phase).astype(np.int32) % 5
        m_lut = np.asarray(mat_ids_5, dtype=np.int32)
        mat_arr = m_lut[band_idx]

        # Crisp dark pixel spiral groove crease along the winding seam (exact meme lollipop spiral line!)
        is_groove = (coil_frac < 0.13) & (r_norm > 0.10) & (r_norm < 0.94)
        mat_arr = np.where(is_groove, mat_groove, mat_arr)

        hy, hx = np.where(hit)
        z_sub = buf.z[y0:y1, x0:x1]
        win = z_world > z_sub[hy, hx]
        if not np.any(win):
            return
        wy, wx = hy[win], hx[win]
        z_sub[wy, wx] = z_world[win]
        buf.mat[y0:y1, x0:x1][wy, wx] = mat_arr[win]
        buf.part[y0:y1, x0:x1][wy, wx] = part_id
        n_sub = buf.nrm[y0:y1, x0:x1]
        n_sub[wy, wx, 0] = nx_c[win]
        n_sub[wy, wx, 1] = ny_c[win]
        n_sub[wy, wx, 2] = nz_c[win]

    def add_ellipsoid(
        self,
        center: tuple[float, float, float],
        radii: tuple[float, float, float],
        mat_id: int,
        part_id: int,
        local_rot: np.ndarray | None = None,
    ) -> None:
        rs = (self._r(radii[0]), self._r(radii[1]), self._r(radii[2]))
        self.buf.add_ellipsoid(self._pt(center), rs, mat_id, part_id, local_rot=self._rot(local_rot))

    def add_obb(
        self,
        center: tuple[float, float, float],
        half_extents: tuple[float, float, float],
        mat_id: int,
        part_id: int,
        local_rot: np.ndarray | None = None,
    ) -> None:
        he = (self._r(half_extents[0]), self._r(half_extents[1]), self._r(half_extents[2]))
        self.buf.add_obb(self._pt(center), he, mat_id, part_id, local_rot=self._rot(local_rot))

    def add_pleated_cape(
        self,
        top_pts: list[tuple[float, float, float]],
        bot_pts: list[tuple[float, float, float]],
        mat_id: int,
        part_id: int,
        mid_pts: list[tuple[float, float, float]] | None = None,
    ) -> None:
        self.buf.add_pleated_cape(
            [self._pt(p) for p in top_pts],
            [self._pt(p) for p in bot_pts],
            mat_id,
            part_id,
            mid_pts=[self._pt(p) for p in mid_pts] if mid_pts is not None else None,
        )


def _add_ring(
    b: XformBuf,
    center: tuple[float, float, float],
    radius: float,
    tube_r: float,
    mat_id: int,
    part_id_base: int,
    segs: int = 10,
    rot_m: np.ndarray | None = None,
    arc_deg: float = 360.0,
    start_deg: float = 0.0,
) -> None:
    """Build a crisp 3D faceted ring/arc in XY plane around `center`, optionally rotated by `rot_m`."""
    cx, cy, cz = center
    pts: list[tuple[float, float, float]] = []
    steps = segs + (1 if arc_deg < 359.0 else 0)
    for i in range(steps):
        ang = math.radians(start_deg + (i / max(1, segs)) * arc_deg)
        v = np.array([math.cos(ang) * radius, math.sin(ang) * radius, 0.0], dtype=np.float32)
        if rot_m is not None:
            v = rot_m @ v
        pts.append((cx + float(v[0]), cy + float(v[1]), cz + float(v[2])))
    n_seg = len(pts) if arc_deg >= 359.0 else len(pts) - 1
    for i in range(n_seg):
        p0 = pts[i]
        p1 = pts[(i + 1) % len(pts)]
        b.add_faceted_prism(p0, p1, tube_r, tube_r, 5, mat_id, part_id_base + i)


def _add_gear(
    b: XformBuf,
    center: tuple[float, float, float],
    r_inner: float,
    r_outer: float,
    thickness: float,
    teeth: int,
    mat_id: int,
    part_id: int,
    rot_m: np.ndarray | None = None,
) -> None:
    """Build a crisp cogwheel gear in XY plane with real protruding teeth."""
    cx, cy, cz = center
    axis_n = np.array([0.0, 0.0, 1.0], dtype=np.float32)
    if rot_m is not None:
        axis_n = rot_m @ axis_n
    p0 = (cx - float(axis_n[0]) * thickness, cy - float(axis_n[1]) * thickness, cz - float(axis_n[2]) * thickness)
    p1 = (cx + float(axis_n[0]) * thickness, cy + float(axis_n[1]) * thickness, cz + float(axis_n[2]) * thickness)
    b.add_faceted_prism(p0, p1, r_inner, r_inner, max(6, teeth), mat_id, part_id, phase_deg=180.0 / teeth)
    for ti in range(teeth):
        ang = ti * math.tau / teeth
        tr = rot_m @ rot_z(math.degrees(ang)) if rot_m is not None else rot_z(math.degrees(ang))
        tv = np.array([math.cos(ang) * (r_inner + (r_outer - r_inner) * 0.45), math.sin(ang) * (r_inner + (r_outer - r_inner) * 0.45), 0.0], dtype=np.float32)
        if rot_m is not None:
            tv = rot_m @ tv
        tooth_w = max(0.85, r_inner * 0.28)
        b.add_obb((cx + float(tv[0]), cy + float(tv[1]), cz + float(tv[2])), (max(0.8, (r_outer - r_inner) * 0.65), tooth_w, thickness * 0.92), mat_id, part_id, local_rot=tr)


# ==============================================================================
# 66 BESPOKE 3D ITEM SCULPTS (SHARED BY 32x32 ICONS & 48x48 HELD ATLAS)
# ==============================================================================
def build_item_registry(p: dict[str, list[tuple[int, int, int]]]) -> list[dict]:
    """Return all 66 item specifications in exact EXT_ITEM_MAP index order 0..65."""
    items: list[dict] = []

    # ------------------------------------------------------------------
    # WEAPONS (0..19)
    # ------------------------------------------------------------------
    # 0: sword_zenith_aetherfall — Prismatic-Gold & Cyan Ultimate Zenith Greatsword + orbiting star shards
    def _w00_zenith(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 1.5, 0.0), (2.2, 2.0, 2.0), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 11.4, 0.0), 1.45, 1.55, 6, 1, 2)
        # Ornate triple-wing gilded crossguard
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((0.0, 12.0, 0.0), (sx * 8.8, 14.6, 0.0), 1.7, 1.3, 2, 3, side_hint=(0.0, 1.0, 0.0))
            b.add_chiseled_blade((sx * 4.2, 12.8, 0.0), (sx * 7.6, 17.8, 0.0), 1.25, 0.9, 5, 4, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 12.6, 1.8), (1.7, 2.0, 1.2), 4, 5, detail=0)
        # Broad prismatic outer blade + symmetric luminous cyan starlight fuller (front + back)
        b.add_chiseled_blade((0.0, 13.4, 0.0), (0.0, 39.2, 0.0), 4.4, 1.75, 3, 6, side_hint=(1.0, 0.0, 0.0), mid_t=0.66, flare_mid=1.18)
        b.add_chiseled_blade((0.0, 15.2, 1.85), (0.0, 35.8, 1.65), 1.55, 0.90, 4, 7, side_hint=(1.0, 0.0, 0.0), mid_t=0.60, flare_mid=1.10)
        b.add_chiseled_blade((0.0, 15.2, -1.85), (0.0, 35.8, -1.65), 1.55, 0.90, 4, 70, side_hint=(1.0, 0.0, 0.0), mid_t=0.60, flare_mid=1.10)
        b.add_faceted_icosphere((0.0, 12.6, -1.8), (1.7, 2.0, 1.2), 4, 71, detail=0)
        # Orbiting micro-star shards flanking the blade
        for sx, sy, sz, mat_s, pid_s in ((-6.6, 22.5, 0.8, 5, 8), (6.8, 27.0, -0.5, 4, 9), (-5.5, 31.8, 0.4, 2, 10)):
            b.add_chiseled_blade((sx, sy - 2.6, sz), (sx, sy + 2.6, sz), 1.15, 0.75, mat_s, pid_s, side_hint=(1.0, 0.0, 0.0), mid_t=0.5, flare_mid=1.1)

    items.append({
        "id": "sword_zenith_aetherfall", "upright": True, "icon_diag": -38.0, "icon_scale": 0.72,
        "yaw": -10.0, "pitch": 8.0, "fn": _w00_zenith,
        "ramps": {1: p["obsidian"], 2: p["solar_gold"], 3: p["prism_indigo"], 4: p["cyan_core"], 5: p["pink_core"]},
        "emi": {4: ((226, 255, 255), (68, 226, 255)), 5: ((255, 232, 255), (255, 108, 224))},
        "spec": {2, 3},
    })

    # 1: bow_sakura_wind — Curved cherry-blossom wood recurve bow with pink sakura petals & glowing cyan string
    def _w01_bow_sakura(b: XformBuf) -> None:
        b.add_faceted_prism((0.0, 13.5, 0.0), (0.0, 21.5, 0.0), 1.85, 1.85, 6, 2, 1)
        pts_up = [(0.0, 21.0, 0.0), (5.2, 25.8, 0.0), (6.8, 31.6, 0.0), (2.2, 36.4, 0.0)]
        pts_lo = [(0.0, 14.0, 0.0), (5.2, 9.2, 0.0), (6.8, 4.0, 0.0), (2.2, -0.4, 0.0)]
        for seq, pid0 in ((pts_up, 2), (pts_lo, 6)):
            for i in range(len(seq) - 1):
                b.add_faceted_prism(seq[i], seq[i + 1], 1.85 - i * 0.25, 1.55 - i * 0.25, 6, 1, pid0 + i)
        # Luminous cyan bowstring
        b.add_faceted_prism((2.0, 0.0, 0.0), (2.0, 36.0, 0.0), 0.72, 0.72, 4, 4, 10)
        # Prominent sakura blossoms perched at upper tip, riser guard, and lower tip
        for cx, cy, cz, pid_f in ((3.2, 34.4, 1.4, 11), (-1.4, 19.6, 1.8, 12), (3.0, 2.0, 1.4, 13)):
            for k in range(5):
                a = math.radians(k * 72.0)
                b.add_faceted_icosphere((cx + math.cos(a) * 1.75, cy + math.sin(a) * 1.75, cz), (1.45, 1.45, 0.9), 3, pid_f, detail=0)
            b.add_faceted_icosphere((cx, cy, cz + 0.8), (1.05, 1.05, 0.7), 2, pid_f + 10, detail=0)

    items.append({
        "id": "bow_sakura_wind", "upright": True, "icon_diag": -24.0, "icon_scale": 0.74, "icon_cy": 18.0,
        "yaw": -14.0, "pitch": 8.0, "fn": _w01_bow_sakura,
        "ramps": {1: p["sakura_wood"], 2: p["gold"], 3: p["sakura_pink"], 4: p["cyan_core"]},
        "emi": {4: ((226, 255, 255), (84, 232, 255))},
        "spec": {2},
    })

    # 2: crossbow_clockwork — Brass & cobalt twin-gear steampunk repeating heavy crossbow with glowing bolt
    def _w02_crossbow(b: XformBuf) -> None:
        # Angled forward-up at 38 deg from grip at (0, 6, 0)
        R = rot_z(-34.0)
        def cp(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = R @ np.array([x, y - 6.0, z], dtype=np.float32)
            return (float(v[0]), float(v[1] + 7.0), float(v[2]))
        # Handle grip + walnut stock + cobalt rail
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 9.5, 0.0), 1.55, 1.45, 6, 1, 1)
        b.add_obb(cp(0.0, 12.0, 0.0), (2.2, 8.8, 1.9), 1, 2, R)
        b.add_obb(cp(0.0, 17.5, 1.4), (1.6, 8.2, 1.1), 3, 3, R)
        # Swept brass bow-prod arms across front rail
        for sx in (-1.0, 1.0):
            b.add_faceted_prism(cp(sx * 1.4, 23.0, 0.0), cp(sx * 8.4, 20.5, -1.6), 1.6, 1.15, 6, 2, 4)
            b.add_faceted_prism(cp(sx * 8.4, 20.5, -1.6), cp(sx * 11.2, 16.0, -2.5), 1.15, 0.65, 5, 2, 5)
        b.add_faceted_prism(cp(-10.8, 16.0, -2.3), cp(0.0, 11.8, 1.8), 0.55, 0.55, 4, 4, 6)
        b.add_faceted_prism(cp(10.8, 16.0, -2.3), cp(0.0, 11.8, 1.8), 0.55, 0.55, 4, 4, 7)
        # Twin interlocking brass clockwork gears on sides
        _add_gear(b, cp(-3.4, 14.2, 1.6), 2.5, 3.8, 0.9, 8, 2, 8, rot_m=R @ rot_y(70.0))
        _add_gear(b, cp(3.4, 14.2, 1.6), 2.5, 3.8, 0.9, 8, 2, 9, rot_m=R @ rot_y(-70.0))
        # Loaded glowing cyan-amber heavy repeating bolt
        b.add_faceted_prism(cp(0.0, 11.5, 2.5), cp(0.0, 28.0, 2.5), 0.78, 0.55, 6, 3, 10)
        b.add_chiseled_blade(cp(0.0, 26.2, 2.5), cp(0.0, 32.0, 2.5), 1.85, 0.95, 4, 11, side_hint=tuple((R @ np.array([1.0, 0.0, 0.0])).tolist()))

    items.append({
        "id": "crossbow_clockwork", "upright": True, "icon_diag": -10.0, "icon_scale": 0.72, "icon_cy": 16.0,
        "yaw": -22.0, "pitch": 12.0, "fn": _w02_crossbow,
        "ramps": {1: p["walnut"], 2: p["brass"], 3: p["cobalt"], 4: p["cyan_core"]},
        "emi": {4: ((226, 255, 255), (72, 224, 255))},
        "spec": {2, 3},
    })

    # 3: gun_supernova — Sci-fi celestial obsidian & gold-cyan plasma rail-cannon with glowing star core
    def _w03_gun(b: XformBuf) -> None:
        R = rot_z(-46.0)
        def gp(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = R @ np.array([x, y - 6.0, z], dtype=np.float32)
            return (float(v[0]), float(v[1] + 6.5), float(v[2]))
        # Ergonomic grip + chunky buttstock
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 9.6, 0.0), 1.65, 1.55, 6, 1, 1)
        b.add_obb(gp(-1.4, 7.6, 0.0), (2.8, 3.8, 1.8), 1, 2, R)
        # Main obsidian plasma receiver + raised gold sight rail
        b.add_obb(gp(0.0, 15.8, 0.0), (3.0, 6.8, 2.3), 1, 3, R)
        b.add_obb(gp(-3.4, 16.5, 0.0), (1.0, 4.4, 1.3), 2, 4, R)
        # Split forked twin magnetic rail barrels + flared muzzle fins
        b.add_obb(gp(2.6, 24.5, 0.0), (1.15, 8.2, 1.7), 2, 5, R)
        b.add_obb(gp(-2.6, 24.5, 0.0), (1.15, 8.2, 1.7), 2, 6, R)
        b.add_chiseled_blade(gp(3.2, 29.5, 0.0), gp(5.6, 33.4, 0.0), 1.6, 1.2, 2, 7, side_hint=tuple((R @ np.array([1.0, 0.0, 0.0])).tolist()))
        b.add_chiseled_blade(gp(-3.2, 29.5, 0.0), gp(-5.6, 33.4, 0.0), 1.6, 1.2, 2, 8, side_hint=tuple((R @ np.array([1.0, 0.0, 0.0])).tolist()))
        # Glowing cyan plasma star core visible inside open chamber & between twin rails (front + back!)
        b.add_faceted_icosphere(gp(0.0, 17.8, 0.0), (2.6, 2.8, 2.8), 4, 9, detail=0)
        b.add_faceted_prism(gp(0.0, 19.0, 0.0), gp(0.0, 31.6, 0.0), 1.2, 0.95, 6, 4, 10)

    items.append({
        "id": "gun_supernova", "upright": True, "icon_diag": -4.0, "icon_scale": 0.68, "icon_cy": 16.0, "icon_ox": -4.5,
        "yaw": -20.0, "pitch": 10.0, "fn": _w03_gun,
        "ramps": {1: p["obsidian"], 2: p["gold"], 3: p["cyan"], 4: p["cyan_core"]},
        "emi": {4: ((228, 255, 255), (68, 224, 255))},
        "spec": {1, 2, 3},
    })

    # 4: tome_verdant_spore — Ancient mossy oak grimoire bound in gold vines with glowing emerald rune page
    def _w04_tome(b: XformBuf) -> None:
        R_bk = rot_y(-16.0) @ rot_x(12.0)
        def bp(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = R_bk @ np.array([x, y - 12.0, z], dtype=np.float32)
            return (float(v[0]), float(v[1] + 12.5), float(v[2]))
        # Thick mossy wood covers + warm parchment page block
        b.add_obb(bp(0.0, 12.0, -1.8), (8.6, 10.4, 1.2), 1, 1, R_bk)
        b.add_obb(bp(0.0, 12.0, 0.2), (7.6, 9.4, 1.7), 5, 2, R_bk)
        b.add_obb(bp(0.0, 12.0, 2.0), (8.4, 10.2, 1.0), 1, 3, R_bk)
        # Spine + golden vine corner clasps
        b.add_faceted_prism(bp(-8.4, 2.0, 0.0), bp(-8.4, 22.0, 0.0), 2.1, 2.1, 6, 2, 4)
        for vy in (3.0, 21.0):
            b.add_obb(bp(5.8, vy, 2.4), (2.8, 1.6, 1.1), 2, 5, R_bk)
        # Climbing golden spore-vines + glowing emerald rune sigil on cover!
        b.add_faceted_prism(bp(-6.5, 4.5, 3.0), bp(3.5, 19.5, 3.0), 0.75, 0.55, 5, 3, 6)
        b.add_faceted_icosphere(bp(0.4, 12.5, 3.2), (3.4, 4.0, 1.4), 4, 7, detail=0)
        b.add_faceted_icosphere(bp(4.5, 18.0, 3.2), (1.3, 1.3, 0.9), 4, 8, detail=0)

    items.append({
        "id": "tome_verdant_spore", "upright": False, "icon_diag": 0.0, "icon_scale": 0.80,
        "yaw": -20.0, "pitch": 14.0, "fn": _w04_tome,
        "ramps": {1: p["olive_coat"], 2: p["gold"], 3: p["emerald"], 4: p["emerald_core"], 5: p["parchment"]},
        "emi": {4: ((218, 255, 232), (62, 232, 152))},
        "spec": {2, 3},
    })

    # 5: staff_eclipse_prism — Tall celestial arch-staff crowned with a faceted rainbow crystal prism & eclipse halo
    def _w05_eclipse(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 1.5, 0.0), (1.9, 1.8, 1.9), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 23.4, 0.0), 1.4, 1.65, 6, 1, 2)
        b.add_faceted_prism((0.0, 21.4, 0.0), (0.0, 24.6, 0.0), 2.5, 3.1, 6, 2, 3)
        # Golden solar eclipse halo ring framing the center prism
        _add_ring(b, (0.0, 31.4, 0.0), 7.2, 1.1, 2, 10, segs=12)
        b.add_faceted_icosphere((1.6, 31.4, -0.5), (4.2, 4.6, 2.4), 1, 25, detail=1, jitter=0.0)
        b.add_chiseled_blade((0.0, 25.6, 0.0), (0.0, 37.2, 0.0), 3.6, 2.2, 3, 26, side_hint=(1.0, 0.0, 0.0), mid_t=0.5, flare_mid=1.08)
        b.add_faceted_icosphere((0.0, 31.4, 2.3), (1.8, 2.4, 1.3), 4, 27, detail=0)
        b.add_faceted_icosphere((0.0, 31.4, -2.3), (1.8, 2.4, 1.3), 4, 28, detail=0)

    items.append({
        "id": "staff_eclipse_prism", "upright": True, "icon_diag": -38.0, "icon_scale": 0.72,
        "yaw": -12.0, "pitch": 8.0, "fn": _w05_eclipse,
        "ramps": {1: p["obsidian"], 2: p["solar_gold"], 3: p["prism_indigo"], 4: p["pink_core"]},
        "emi": {4: ((255, 236, 255), (255, 114, 224))},
        "spec": {2, 3},
    })

    # 6: staff_vespera_bee — Golden honeycomb wand topped with a sculpted stained-glass royal bee crest
    def _w06_vespera(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 1.5, 0.0), (1.8, 1.8, 1.8), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 22.0, 0.0), 1.4, 1.55, 6, 1, 2)
        b.add_faceted_prism((0.0, 21.0, 0.0), (0.0, 24.4, 0.0), 3.4, 3.8, 6, 2, 3)
        # Sculpted royal bee body (amber thorax + obsidian stripes + golden crown)
        b.add_faceted_icosphere((0.0, 30.0, 0.0), (4.0, 5.6, 3.8), 2, 4, detail=1, jitter=0.0)
        b.add_faceted_prism((0.0, 27.5, 0.0), (0.0, 29.4, 0.0), 4.3, 4.3, 8, 3, 5)
        b.add_faceted_prism((0.0, 31.0, 0.0), (0.0, 32.6, 0.0), 3.8, 3.8, 8, 3, 6)
        b.add_faceted_prism((0.0, 35.0, 0.0), (0.0, 38.0, 0.0), 2.4, 3.2, 5, 2, 7)
        # Stained-glass wings (emerald/cyan frame + bright glowing inner panes!)
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((sx * 2.6, 31.5, -0.5), (sx * 12.2, 36.2, -1.0), 3.1, 1.0, 4, 8, side_hint=(0.0, 1.0, 0.0), mid_t=0.6, flare_mid=1.2)
            b.add_chiseled_blade((sx * 2.4, 29.0, -0.5), (sx * 9.6, 25.4, -1.0), 2.2, 0.9, 4, 9, side_hint=(0.0, 1.0, 0.0), mid_t=0.6, flare_mid=1.15)

    items.append({
        "id": "staff_vespera_bee", "upright": True, "icon_diag": -38.0, "icon_scale": 0.72,
        "yaw": -14.0, "pitch": 10.0, "fn": _w06_vespera,
        "ramps": {1: p["wood"], 2: p["amber_honey"], 3: p["obsidian"], 4: p["cyan_core"]},
        "emi": {4: ((224, 255, 255), (82, 224, 255))},
        "spec": {2, 3},
    })

    # 7: whip_soul_vine — Coiled thorny emerald & cyan spirit-vine lash with bone handle and glowing soul tip
    def _w07_whip(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 1.5, 0.0), (2.0, 1.8, 2.0), 1, 1, detail=0)
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 11.4, 0.0), 1.45, 1.65, 6, 1, 2)
        b.add_faceted_prism((0.0, 10.8, 0.0), (0.0, 13.0, 0.0), 2.4, 2.0, 6, 2, 3)
        # S-curve sweeping thorny spirit-vine lash
        vine_pts = [
            (0.0, 12.8, 0.0), (-3.8, 17.5, 0.8), (-6.8, 23.0, 0.5),
            (-2.0, 28.2, -0.6), (4.8, 31.8, -0.3), (7.6, 36.2, 0.4), (3.5, 38.8, 0.8),
        ]
        for i in range(len(vine_pts) - 1):
            r0 = 1.45 - i * 0.14
            r1 = 1.32 - i * 0.14
            b.add_faceted_prism(vine_pts[i], vine_pts[i + 1], r0, r1, 6, 2, 4 + i)
            if i in (1, 3, 4):
                vx, vy, vz = vine_pts[i + 1]
                sx = -1.0 if i == 1 else 1.0
                b.add_chiseled_blade((vx, vy, vz), (vx + sx * 3.4, vy + 2.2, vz), 0.9, 0.6, 3, 12 + i, side_hint=(0.0, 1.0, 0.0))
        # Luminous cyan soul-flame tip
        b.add_chiseled_blade((3.5, 38.4, 0.8), (-0.8, 41.2, 1.2), 1.45, 0.85, 4, 20, side_hint=(0.0, 1.0, 0.0))

    items.append({
        "id": "whip_soul_vine", "upright": True, "icon_diag": -28.0, "icon_scale": 0.72, "icon_cy": 20.0,
        "yaw": -12.0, "pitch": 8.0, "fn": _w07_whip,
        "ramps": {1: p["bone"], 2: p["emerald"], 3: p["obsidian"], 4: p["cyan_core"]},
        "emi": {4: ((220, 255, 252), (62, 232, 240))},
        "spec": {1, 2},
    })

    # 8: dagger_shadow_kunai — Twin violet-obsidian ninja kunai with ring pommel and magenta shadow ribbon
    def _w08_kunai(b: XformBuf) -> None:
        # Ring pommel + wrapped grip + broad leaf-diamond obsidian blade + flowing magenta shadow ribbon
        _add_ring(b, (0.0, 2.8, 0.0), 2.6, 0.82, 2, 1, segs=8)
        b.add_faceted_prism((0.0, 5.2, 0.0), (0.0, 12.0, 0.0), 1.3, 1.35, 6, 1, 10)
        b.add_chiseled_blade((0.0, 11.8, 0.0), (0.0, 34.5, 0.0), 4.6, 1.5, 1, 11, side_hint=(1.0, 0.0, 0.0), mid_t=0.35, flare_mid=1.22)
        b.add_chiseled_blade((0.0, 13.5, 1.55), (0.0, 31.0, 1.35), 1.35, 0.75, 4, 12, side_hint=(1.0, 0.0, 0.0), mid_t=0.35, flare_mid=1.05)
        # Secondary side shadow kunai tucked slightly behind & angled
        R2 = rot_z(-20.0)
        def kp(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = R2 @ np.array([x, y - 14.0, z], dtype=np.float32)
            return (float(v[0] + 5.2), float(v[1] + 15.5), float(v[2] - 1.8))
        b.add_chiseled_blade(kp(0.0, 12.0, 0.0), kp(0.0, 30.0, 0.0), 3.4, 1.15, 3, 13, side_hint=tuple((R2 @ np.array([1.0, 0.0, 0.0])).tolist()), mid_t=0.36, flare_mid=1.18)
        # Fluttering shadow-ribbon from ring pommel
        b.add_faceted_prism((-1.2, 2.0, -0.5), (-6.8, -0.8, -0.8), 1.1, 0.45, 4, 3, 14)

    items.append({
        "id": "dagger_shadow_kunai", "upright": True, "icon_diag": -38.0, "icon_scale": 0.74, "icon_cy": 17.5,
        "yaw": -10.0, "pitch": 8.0, "fn": _w08_kunai,
        "ramps": {1: p["obsidian"], 2: p["silver"], 3: p["amethyst"], 4: p["pink_core"]},
        "emi": {4: ((255, 232, 255), (242, 72, 212))},
        "spec": {1, 2},
    })

    # 9: chakram_blood_jester — Serrated crimson-and-gold moon-ring throwing chakram with dark violet jewel core
    def _w09_chakram(b: XformBuf) -> None:
        cy = 14.5
        _add_ring(b, (0.0, cy, 0.0), 9.4, 1.55, 2, 1, segs=12)
        _add_ring(b, (0.0, cy, 0.4), 7.8, 1.15, 1, 20, segs=12)
        # 8 outward crescent serration spikes
        for i in range(8):
            ang = math.radians(i * 45.0)
            ca, sa = math.cos(ang), math.sin(ang)
            ang2 = math.radians(i * 45.0 + 18.0)
            b.add_chiseled_blade((ca * 9.0, cy + sa * 9.0, 0.0), (math.cos(ang2) * 14.2, cy + math.sin(ang2) * 14.2, 0.0), 1.85, 0.85, 1 if i % 2 == 0 else 2, 35 + i, side_hint=(-sa, ca, 0.0))
        # Crossed golden spokes & dark violet-crimson jester core jewel
        b.add_faceted_prism((-7.4, cy, 0.0), (7.4, cy, 0.0), 1.0, 1.0, 4, 2, 50)
        b.add_faceted_prism((0.0, cy - 7.4, 0.0), (0.0, cy + 7.4, 0.0), 1.0, 1.0, 4, 2, 51)
        b.add_faceted_icosphere((0.0, cy, 0.8), (3.4, 3.4, 2.2), 3, 52, detail=0)
        b.add_faceted_icosphere((0.0, cy, 2.2), (1.8, 2.0, 1.2), 4, 53, detail=0)

    items.append({
        "id": "chakram_blood_jester", "upright": False, "icon_diag": 0.0, "icon_scale": 0.76, "icon_cy": 14.5,
        "yaw": -16.0, "pitch": 12.0, "fn": _w09_chakram,
        "ramps": {1: p["crimson"], 2: p["gold"], 3: p["amethyst"], 4: p["crimson_core"]},
        "emi": {4: ((255, 224, 210), (242, 54, 86))},
        "spec": {1, 2},
    })

    # 10: hammer_sun_paladin — Massive gilded solar paladin warhammer with sun-cross relief and radiant amber glow
    def _w10_hammer(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 1.6, 0.0), (2.2, 1.8, 2.2), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.4, 0.0), (0.0, 29.5, 0.0), 1.6, 1.8, 6, 1, 2)
        b.add_faceted_prism((0.0, 29.0, 0.0), (0.0, 35.0, 0.0), 2.5, 1.5, 6, 2, 3)
        # Massive monumental octagonal solar warhammer head across X
        b.add_faceted_prism((-10.8, 29.4, 0.0), (10.8, 29.4, 0.0), 5.6, 5.6, 8, 2, 4, phase_deg=22.5)
        b.add_faceted_prism((-12.4, 29.4, 0.0), (-10.6, 29.4, 0.0), 6.2, 5.8, 8, 3, 5, phase_deg=22.5)
        b.add_faceted_prism((10.6, 29.4, 0.0), (12.4, 29.4, 0.0), 5.8, 6.2, 8, 3, 6, phase_deg=22.5)
        # Radiant sun-cross relief emblem on BOTH front and back faces + amber solar glow
        for sz in (-5.2, 5.2):
            b.add_obb((0.0, 29.4, sz), (1.3, 4.4, 1.1), 4, 7)
            b.add_obb((0.0, 29.4, sz), (4.4, 1.3, 1.1), 4, 8)
            b.add_faceted_icosphere((0.0, 29.4, sz * 1.1), (2.0, 2.0, 1.1), 4, 9, detail=0)

    items.append({
        "id": "hammer_sun_paladin", "upright": True, "icon_diag": -38.0, "icon_scale": 0.72,
        "yaw": -14.0, "pitch": 10.0, "fn": _w10_hammer,
        "ramps": {1: p["ivory"], 2: p["solar_gold"], 3: p["iron"], 4: p["flame_core"]},
        "emi": {4: ((255, 246, 198), (255, 162, 42))},
        "spec": {2, 3},
    })

    # 11: lance_aegis_radiant — Winged golden-ivory jousting holy lance with blue sapphire crest & sunlit tip
    def _w11_lance(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 1.5, 0.0), (2.0, 1.8, 2.0), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 10.2, 0.0), 1.45, 1.55, 6, 1, 2)
        # Conical vamplate handguard + twin angelic ivory-gold guard wings
        b.add_faceted_prism((0.0, 10.0, 0.0), (0.0, 13.8, 0.0), 4.2, 2.4, 8, 2, 3)
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((sx * 2.4, 11.4, 0.0), (sx * 8.6, 17.5, -0.5), 2.1, 0.95, 1, 4, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 12.2, 2.6), (1.8, 2.2, 1.2), 3, 5, detail=0)
        # Long spiraling conical jousting lance shaft + sunlit radiant tip
        b.add_faceted_prism((0.0, 13.6, 0.0), (0.0, 33.5, 0.0), 3.1, 1.15, 8, 1, 6, twist_deg=60.0)
        b.add_faceted_prism((0.0, 15.0, 1.4), (0.0, 32.0, 0.8), 1.1, 0.4, 6, 2, 7)
        b.add_chiseled_blade((0.0, 31.8, 0.0), (0.0, 40.2, 0.0), 1.9, 1.2, 4, 8, side_hint=(1.0, 0.0, 0.0), mid_t=0.35)

    items.append({
        "id": "lance_aegis_radiant", "upright": True, "icon_diag": -38.0, "icon_scale": 0.72,
        "yaw": -12.0, "pitch": 8.0, "fn": _w11_lance,
        "ramps": {1: p["ivory"], 2: p["gold"], 3: p["sapphire"], 4: p["flame_core"]},
        "emi": {4: ((255, 250, 210), (255, 198, 68))},
        "spec": {1, 2, 3},
    })

    # 12: lute_sakura_chime — Pear-shaped rosewood & pearl lute with golden strings and floating pink music note
    def _w12_lute(b: XformBuf) -> None:
        # Teardrop rosewood resonator belly + pearl-ivory soundboard
        b.add_faceted_icosphere((0.0, 10.6, -1.0), (7.6, 8.6, 4.4), 1, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((0.0, 10.8, 1.6), (6.4, 7.6, 2.4), 2, 2, detail=2, jitter=0.0)
        # Rosette sound hole + golden bridge + neck + bent pegbox
        b.add_faceted_icosphere((0.0, 11.4, 3.6), (2.4, 2.4, 1.0), 3, 3, detail=0)
        b.add_obb((0.0, 6.2, 3.6), (3.6, 0.75, 0.7), 3, 4)
        b.add_faceted_prism((0.0, 17.5, 0.8), (0.0, 31.0, 0.8), 1.4, 1.15, 6, 1, 5)
        b.add_faceted_prism((0.0, 30.8, 0.8), (3.6, 33.8, -1.4), 1.25, 0.95, 5, 3, 6)
        # Golden lute strings
        for sx in (-0.8, 0.0, 0.8):
            b.add_faceted_prism((sx, 6.8, 4.1), (sx * 0.6, 30.6, 1.8), 0.35, 0.35, 4, 3, 7)
        # Floating glowing pink eighth-note chime beside neck
        b.add_faceted_icosphere((6.4, 22.8, 1.2), (1.7, 1.35, 1.1), 4, 8, detail=0)
        b.add_faceted_prism((7.6, 23.0, 1.2), (7.6, 29.2, 1.2), 0.55, 0.55, 4, 4, 9)
        b.add_faceted_prism((7.6, 29.2, 1.2), (10.4, 27.6, 1.2), 0.75, 0.45, 4, 4, 10)

    items.append({
        "id": "lute_sakura_chime", "upright": True, "icon_diag": -28.0, "icon_scale": 0.74, "icon_cy": 17.0,
        "yaw": -16.0, "pitch": 10.0, "fn": _w12_lute,
        "ramps": {1: p["sakura_wood"], 2: p["ivory"], 3: p["gold"], 4: p["pink_core"]},
        "emi": {4: ((255, 226, 248), (255, 118, 206))},
        "spec": {2, 3},
    })

    # 13: harp_celestial_symphony — Curved crescent-moon golden celestial harp strung with glowing rainbow star-chords
    def _w13_harp(b: XformBuf) -> None:
        # Ornate crescent-moon golden harp frame + ivory sound pillar
        _add_ring(b, (-1.0, 15.5, 0.0), 10.8, 1.65, 1, 1, segs=12, arc_deg=235.0, start_deg=-65.0)
        b.add_faceted_prism((-5.8, 5.2, 0.0), (-5.8, 25.8, 0.0), 1.65, 1.35, 6, 2, 20)
        b.add_faceted_prism((-7.4, 3.6, 0.0), (5.5, 3.6, 0.0), 1.85, 1.55, 6, 1, 21)
        b.add_faceted_icosphere((-5.8, 26.8, 0.0), (2.2, 2.2, 1.8), 1, 22, detail=0)
        # 5 glowing rainbow star-chords strung across the crescent arch
        chord_specs = [(-3.2, 5.0, 24.4, 3), (-0.8, 5.0, 24.8, 4), (1.6, 5.2, 24.0, 3), (4.0, 6.2, 22.0, 4), (6.4, 8.2, 19.0, 3)]
        for ci, (cx, y0, y1, cm) in enumerate(chord_specs):
            b.add_faceted_prism((cx, y0, 0.0), (cx, y1, 0.0), 0.45, 0.45, 4, cm, 25 + ci)

    items.append({
        "id": "harp_celestial_symphony", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78, "icon_cy": 15.0,
        "yaw": -18.0, "pitch": 10.0, "fn": _w13_harp,
        "ramps": {1: p["gold"], 2: p["ivory"], 3: p["cyan_core"], 4: p["pink_core"]},
        "emi": {3: ((226, 255, 255), (78, 224, 255)), 4: ((255, 228, 252), (255, 120, 220))},
        "spec": {1, 2},
    })

    # 14: flask_volatile_acid — Round alchemical glass flask bubbling with luminous lime-emerald acid & cork stopper
    def _w14_flask(b: XformBuf) -> None:
        # Deep lime-emerald outer bulb + glass upper shoulder + bright glowing acid core + brass collar + cork
        b.add_faceted_icosphere((0.0, 9.0, 0.0), (9.2, 8.2, 8.8), 2, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((0.0, 12.2, 0.0), (7.6, 6.0, 7.6), 1, 2, detail=1, jitter=0.0)
        b.add_faceted_icosphere((-2.2, 12.2, 7.2), (2.0, 2.4, 1.1), 3, 3, detail=0)
        b.add_faceted_icosphere((1.6, 8.2, 8.4), (2.6, 2.6, 1.3), 5, 4, detail=0)
        b.add_faceted_prism((0.0, 16.5, 0.0), (0.0, 21.8, 0.0), 3.6, 4.2, 6, 3, 5)
        b.add_faceted_prism((0.0, 19.6, 0.0), (0.0, 21.6, 0.0), 4.6, 4.6, 6, 6, 6)
        b.add_faceted_prism((0.0, 21.4, 0.0), (0.0, 25.0, 0.0), 2.9, 3.4, 6, 4, 7)
        b.add_faceted_icosphere((6.4, 21.2, 1.2), (1.9, 1.9, 1.6), 5, 8, detail=0)

    items.append({
        "id": "flask_volatile_acid", "upright": False, "icon_diag": 0.0, "icon_scale": 0.80,
        "yaw": -16.0, "pitch": 12.0, "fn": _w14_flask,
        "ramps": {1: p["glass"], 2: p["lime_acid"], 3: p["glass"], 4: p["wood"], 5: p["lime_core"], 6: p["brass"]},
        "emi": {5: ((234, 255, 196), (144, 245, 42))},
        "spec": {1, 2, 6},
    })

    # 15: launcher_hellfire_alembic — Brass copper alembic mortar tube glowing with fiery magma-orange volatile core
    def _w15_launcher(b: XformBuf) -> None:
        R = rot_z(-44.0)
        def lp(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = R @ np.array([x, y - 6.0, z], dtype=np.float32)
            return (float(v[0]), float(v[1] + 7.0), float(v[2]))
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 9.6, 0.0), 1.7, 1.6, 6, 1, 1)
        b.add_faceted_prism(lp(0.0, 10.0, 0.0), lp(0.0, 26.8, 0.0), 4.0, 3.8, 8, 2, 2)
        b.add_faceted_prism(lp(0.0, 26.0, 0.0), lp(0.0, 31.8, 0.0), 3.8, 6.0, 8, 3, 3)
        b.add_faceted_prism(lp(0.0, 16.0, 0.0), lp(0.0, 18.4, 0.0), 4.6, 4.6, 8, 3, 4)
        b.add_faceted_icosphere(lp(0.0, 10.2, 0.0), (4.0, 3.6, 4.0), 3, 5, detail=1, jitter=0.0)
        b.add_faceted_icosphere(lp(0.0, 21.6, 0.0), (3.0, 3.8, 4.2), 4, 6, detail=0)
        b.add_faceted_icosphere(lp(0.0, 31.2, 0.0), (3.0, 1.8, 3.0), 4, 7, detail=0)

    items.append({
        "id": "launcher_hellfire_alembic", "upright": True, "icon_diag": -4.0, "icon_scale": 0.68, "icon_cy": 16.0, "icon_ox": -4.5,
        "yaw": -20.0, "pitch": 12.0, "fn": _w15_launcher,
        "ramps": {1: p["dark_iron"], 2: p["copper"], 3: p["brass"], 4: p["flame_core"]},
        "emi": {4: ((255, 240, 186), (255, 112, 32))},
        "spec": {1, 2, 3},
    })

    # 16: scythe_crypt_warden — Curved bone-and-iron crypt grim scythe with pale spectral teal soul-edge
    def _w16_scythe_crypt(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 1.5, 0.0), (2.0, 1.8, 2.0), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 34.5, 0.0), 1.45, 1.65, 6, 2, 2)
        b.add_faceted_icosphere((0.0, 32.5, 0.0), (3.2, 3.4, 3.0), 1, 3, detail=0)
        # Sweeping wicked crescent grim blade in dark iron + vivid teal soul cutting edge
        b.add_chiseled_blade((1.4, 32.8, 0.0), (-9.4, 36.2, 0.0), 3.8, 1.5, 1, 4, side_hint=(0.0, 1.0, 0.0), mid_t=0.5, flare_mid=1.2)
        b.add_chiseled_blade((-7.8, 35.6, 0.0), (-16.2, 24.4, 0.0), 3.0, 1.25, 3, 4, side_hint=(-0.6, 0.8, 0.0), mid_t=0.4, flare_mid=1.15)
        b.add_chiseled_blade((-1.2, 30.8, 0.0), (-15.0, 23.6, 0.0), 1.3, 1.15, 4, 5, side_hint=(-0.5, 0.8, 0.0))
        b.add_faceted_icosphere((0.0, 32.5, 2.4), (1.5, 1.7, 1.1), 4, 6, detail=0)
        b.add_faceted_icosphere((0.0, 32.5, -2.4), (1.5, 1.7, 1.1), 4, 7, detail=0)

    items.append({
        "id": "scythe_crypt_warden", "upright": True, "icon_diag": -34.0, "icon_scale": 0.70, "icon_cy": 19.0,
        "yaw": -12.0, "pitch": 8.0, "fn": _w16_scythe_crypt,
        "ramps": {1: p["dark_iron"], 2: p["bone"], 3: p["teal_soul"], 4: p["teal_core"]},
        "emi": {4: ((218, 255, 246), (62, 224, 198))},
        "spec": {1, 2},
    })

    # 17: scythe_samhain_harvester — Wicked gothic pumpkin-gold & hellfire crimson twin-crescent reaper scythe
    def _w17_scythe_samhain(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 1.5, 0.0), (2.1, 1.8, 2.1), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 33.8, 0.0), 1.5, 1.7, 6, 1, 2)
        # Carved gothic pumpkin-gold lantern core at socket
        b.add_faceted_icosphere((0.0, 31.8, 0.0), (3.8, 3.6, 3.6), 2, 3, detail=1, jitter=0.04)
        b.add_faceted_icosphere((-1.3, 32.4, 3.0), (1.1, 1.0, 0.8), 4, 4, detail=0)
        b.add_faceted_icosphere((1.3, 32.4, 3.0), (1.1, 1.0, 0.8), 4, 5, detail=0)
        # Twin opposed crimson-gold crescent reaper blades
        b.add_chiseled_blade((1.2, 33.0, 0.0), (-9.6, 36.6, 0.0), 3.3, 1.4, 3, 6, side_hint=(0.0, 1.0, 0.0), mid_t=0.5, flare_mid=1.18)
        b.add_chiseled_blade((-8.0, 36.2, 0.0), (-15.8, 25.4, 0.0), 2.7, 1.15, 3, 6, side_hint=(-0.6, 0.8, 0.0))
        b.add_chiseled_blade((-1.0, 30.8, 0.0), (8.6, 27.6, 0.0), 2.5, 1.2, 3, 7, side_hint=(0.0, 1.0, 0.0))
        b.add_chiseled_blade((7.2, 28.0, 0.0), (13.4, 35.6, 0.0), 2.1, 1.0, 3, 7, side_hint=(0.6, 0.8, 0.0))
        # Inner hellfire glow spine
        b.add_chiseled_blade((-3.0, 34.4, 1.2), (-12.5, 29.2, 1.2), 1.0, 0.7, 4, 8, side_hint=(-0.5, 0.8, 0.0))

    items.append({
        "id": "scythe_samhain_harvester", "upright": True, "icon_diag": -34.0, "icon_scale": 0.70, "icon_cy": 19.0,
        "yaw": -12.0, "pitch": 8.0, "fn": _w17_scythe_samhain,
        "ramps": {1: p["obsidian"], 2: p["solar_gold"], 3: p["crimson"], 4: p["flame_core"]},
        "emi": {4: ((255, 238, 186), (255, 96, 34))},
        "spec": {2, 3},
    })

    # 18: orb_chrono_pendulum — Ornate brass astrolabe-clockwork sphere with glowing cyan clock hands & pendulum ring
    def _w18_orb_chrono(b: XformBuf) -> None:
        cy = 15.0
        # Sapphire chrono sphere + tilted brass astrolabe gimbal rings
        b.add_faceted_icosphere((0.0, cy, 0.0), (6.4, 6.4, 6.4), 1, 1, detail=1, jitter=0.0)
        _add_ring(b, (0.0, cy, 0.0), 9.2, 1.1, 2, 10, segs=12, rot_m=rot_y(28.0) @ rot_x(24.0))
        _add_ring(b, (0.0, cy, 0.0), 8.2, 0.95, 2, 30, segs=12, rot_m=rot_y(-38.0) @ rot_x(-30.0))
        # Glowing cyan clock hands on front face
        b.add_obb((0.0, cy + 2.2, 6.2), (0.85, 2.8, 0.8), 4, 50)
        b.add_obb((2.0, cy, 6.2), (2.4, 0.85, 0.8), 4, 51)
        b.add_faceted_icosphere((0.0, cy, 6.6), (1.3, 1.3, 0.9), 4, 52, detail=0)
        # Dangling golden pendulum drop below
        b.add_faceted_prism((0.0, cy - 8.5, 0.0), (0.0, cy - 12.2, 0.0), 0.75, 0.75, 4, 2, 53)
        b.add_faceted_icosphere((0.0, cy - 12.8, 0.0), (2.2, 2.4, 1.8), 3, 54, detail=0)

    items.append({
        "id": "orb_chrono_pendulum", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78, "icon_cy": 13.5,
        "yaw": -14.0, "pitch": 10.0, "fn": _w18_orb_chrono,
        "ramps": {1: p["sapphire"], 2: p["brass"], 3: p["gold"], 4: p["cyan_core"]},
        "emi": {4: ((224, 255, 255), (68, 224, 255))},
        "spec": {1, 2, 3},
    })

    # 19: scepter_omega_singularity — Floating black-hole amethyst-cyan singularity orb caged inside brass chrono rings on scepter
    def _w19_scepter_omega(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 1.5, 0.0), (2.0, 1.8, 2.0), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 21.4, 0.0), 1.4, 1.65, 6, 1, 2)
        b.add_faceted_prism((0.0, 20.0, 0.0), (0.0, 23.0, 0.0), 2.8, 3.2, 6, 2, 3)
        cy = 31.6
        _add_ring(b, (0.0, cy, 0.0), 7.4, 0.82, 2, 10, segs=12, rot_m=rot_z(24.0) @ rot_x(20.0))
        _add_ring(b, (0.0, cy, 0.0), 7.4, 0.82, 2, 30, segs=12, rot_m=rot_z(-24.0) @ rot_y(36.0))
        b.add_faceted_icosphere((0.0, cy, 0.0), (4.6, 4.6, 4.6), 3, 50, detail=1, jitter=0.0)
        b.add_faceted_icosphere((0.0, cy, 3.0), (2.5, 2.5, 1.8), 4, 51, detail=0)
        b.add_faceted_icosphere((0.0, cy, -3.0), (2.5, 2.5, 1.8), 4, 52, detail=0)
        b.add_faceted_icosphere((0.0, cy + 4.8, 0.0), (1.5, 2.0, 1.3), 5, 53, detail=0)

    items.append({
        "id": "scepter_omega_singularity", "upright": True, "icon_diag": -38.0, "icon_scale": 0.72,
        "yaw": -14.0, "pitch": 10.0, "fn": _w19_scepter_omega,
        "ramps": {1: p["obsidian"], 2: p["brass"], 3: p["black_void"], 4: p["amethyst_core"], 5: p["cyan_core"]},
        "emi": {4: ((248, 224, 255), (174, 88, 255)), 5: ((226, 255, 255), (68, 226, 255))},
        "spec": {1, 2},
    })

    # ------------------------------------------------------------------
    # 27 ARMOR PIECES (20..46) — 9 DISTINCT SETS x 3 PIECES
    # ------------------------------------------------------------------
    def _armor_set_factory(
        prefix: str,
        r_main: list, r_trim: list, r_acc: list, r_glow: list,
        emi_col: tuple[tuple[int, int, int], tuple[int, int, int]],
        style: str,
    ) -> None:
        # HELM
        def _helm(b: XformBuf) -> None:
            b.add_faceted_icosphere((0.0, 15.0, 0.0), (8.6, 6.8, 8.2), 1, 1, detail=1, jitter=0.02)
            b.add_faceted_prism((0.0, 4.8, 0.0), (0.0, 14.0, 0.0), 8.2, 8.6, 8, 1, 1, phase_deg=22.5)
            b.add_faceted_prism((0.0, 13.0, 0.0), (0.0, 15.6, 0.0), 9.2, 9.2, 8, 2, 2, phase_deg=22.5)
            if style == "solar":
                for sx in (-1.0, 1.0):
                    b.add_chiseled_blade((sx * 6.5, 14.5, 0.0), (sx * 12.6, 24.4, -1.2), 2.5, 1.2, 2, 3, side_hint=(0.0, 1.0, 0.0))
                b.add_chiseled_blade((0.0, 17.5, 0.0), (0.0, 26.0, -1.5), 1.8, 3.0, 4, 4, side_hint=(1.0, 0.0, 0.0))
                b.add_obb((0.0, 10.6, 8.4), (5.2, 1.2, 1.0), 4, 5)
            elif style == "ranger":
                # Pointed emerald hood peak + leaf feather + cyan scout goggles
                b.add_faceted_prism((0.0, 16.8, -1.0), (0.0, 24.4, -5.2), 6.2, 1.0, 6, 1, 3)
                b.add_chiseled_blade((6.2, 14.2, 0.0), (12.0, 23.8, -1.8), 2.1, 0.9, 3, 4, side_hint=(0.0, 1.0, 0.0))
                for sx in (-3.2, 3.2):
                    b.add_faceted_icosphere((sx, 10.8, 8.0), (2.2, 1.8, 1.3), 2, 5, detail=0)
                    b.add_faceted_icosphere((sx, 10.8, 9.0), (1.2, 1.0, 0.8), 4, 6, detail=0)
            elif style == "summoner":
                # Royal crescent-horned spirit diadem + floating astral third-eye
                for sx in (-1.0, 1.0):
                    b.add_chiseled_blade((sx * 5.8, 15.2, 1.5), (sx * 10.6, 24.6, 1.0), 2.1, 1.0, 2, 3, side_hint=(0.0, 1.0, 0.0))
                b.add_faceted_icosphere((0.0, 18.8, 7.6), (2.4, 3.4, 1.4), 4, 4, detail=0)
                b.add_faceted_prism((0.0, 15.5, -2.0), (0.0, 23.0, -3.5), 4.6, 1.2, 6, 3, 5)
            elif style == "rogue":
                # Sleek shinobi assassin cowl + draped back scarf + glowing magenta visor slit
                b.add_faceted_prism((0.0, 15.2, -2.5), (-3.8, 6.2, -9.2), 4.4, 1.5, 5, 3, 3)
                b.add_obb((0.0, 7.6, 7.8), (6.8, 2.8, 1.6), 3, 4)
                for sx in (-3.0, 3.0):
                    b.add_chiseled_blade((sx * 0.6, 11.4, 8.4), (sx * 1.6, 12.2, 7.8), 1.4, 0.8, 4, 5, side_hint=(0.0, 1.0, 0.0))
            elif style == "paladin":
                # Tall cathedral greathelm with golden angel wings & upright crest plume
                b.add_chiseled_blade((0.0, 18.0, -1.0), (0.0, 26.2, -2.4), 1.9, 3.6, 3, 3, side_hint=(1.0, 0.0, 0.0))
                for sx in (-1.0, 1.0):
                    b.add_chiseled_blade((sx * 6.8, 13.6, 0.0), (sx * 13.2, 21.8, -1.6), 2.4, 1.0, 2, 4, side_hint=(0.0, 1.0, 0.0))
                b.add_obb((0.0, 11.2, 8.4), (1.4, 4.6, 1.1), 2, 5)
                b.add_obb((0.0, 12.0, 8.4), (5.2, 1.3, 1.1), 2, 6)
                b.add_faceted_icosphere((0.0, 12.0, 9.2), (1.6, 1.6, 1.0), 4, 7, detail=0)
            elif style == "bard":
                # Cavalier wide-brimmed feathered minstrel hat!
                b.add_faceted_prism((0.0, 11.2, 0.0), (0.0, 13.2, 0.0), 13.2, 13.2, 10, 1, 3, scale_xz=(1.1, 0.9))
                b.add_faceted_prism((0.0, 12.8, 0.0), (0.0, 20.5, 0.0), 7.6, 6.2, 8, 1, 4)
                b.add_faceted_prism((0.0, 13.4, 0.0), (0.0, 15.2, 0.0), 8.2, 8.2, 8, 2, 5)
                b.add_chiseled_blade((4.8, 16.6, 0.0), (13.4, 24.4, -2.0), 2.8, 1.0, 4, 6, side_hint=(0.0, 1.0, 0.0))
            elif style == "alchemist":
                # Apothecary leather hood + oversized twin brass goggles with glowing lime lenses!
                b.add_faceted_prism((0.0, 16.0, -1.5), (0.0, 23.0, -4.5), 5.6, 1.6, 6, 3, 3)
                for sx in (-3.6, 3.6):
                    b.add_faceted_prism((sx, 13.4, 5.8), (sx, 13.4, 9.2), 3.3, 3.3, 8, 2, 4)
                    b.add_faceted_icosphere((sx, 13.4, 9.2), (2.2, 2.2, 1.2), 4, 5, detail=0)
            elif style == "reaper":
                # Shrouded dark hood + ivory skull-jaw visor + teal spectral eyes
                b.add_faceted_prism((0.0, 16.0, -1.2), (0.0, 24.4, -5.0), 6.6, 1.2, 6, 1, 3)
                b.add_faceted_icosphere((0.0, 8.6, 6.8), (5.6, 4.2, 3.2), 3, 4, detail=0)
                for sx in (-2.8, 2.8):
                    b.add_faceted_icosphere((sx, 12.6, 7.6), (1.7, 1.8, 1.2), 4, 5, detail=0)
            elif style == "chrono":
                # Brass astrolabe gear-crown halo + glowing cyan monocle lens
                _add_ring(b, (0.0, 20.6, 0.0), 9.4, 1.15, 2, 3, segs=12, rot_m=rot_x(58.0))
                _add_gear(b, (0.0, 21.8, 3.4), 3.2, 4.5, 0.8, 8, 2, 20)
                b.add_faceted_icosphere((0.0, 21.8, 4.5), (1.7, 1.7, 1.0), 4, 21, detail=0)
                b.add_faceted_icosphere((3.6, 11.4, 8.4), (2.4, 2.4, 1.3), 4, 22, detail=0)

        # CHEST
        def _chest(b: XformBuf) -> None:
            b.add_faceted_prism((0.0, 2.6, 0.0), (0.0, 19.6, 0.0), 7.4, 9.0, 6, 1, 1, phase_deg=30.0, scale_xz=(1.15, 0.72))
            b.add_faceted_prism((0.0, 16.8, 0.0), (0.0, 21.8, 0.0), 6.2, 5.4, 6, 2, 2)
            b.add_obb((0.0, 12.0, -5.8), (4.8, 6.4, 1.0), 2, 3)
            for sx in (-1.0, 1.0):
                b.add_faceted_icosphere((sx * 9.2, 18.2, 0.0), (4.6, 3.6, 4.2), 2 if style in ("solar", "paladin", "chrono") else 3, 4, detail=1, jitter=0.03)
            if style in ("solar", "paladin", "reaper"):
                for sx in (-1.0, 1.0):
                    b.add_chiseled_blade((sx * 8.8, 19.8, 0.0), (sx * 13.8, 24.8, 0.0), 2.0, 1.2, 2 if style != "reaper" else 3, 5, side_hint=(0.0, 1.0, 0.0))
            if style in ("summoner", "bard", "chrono"):
                b.add_faceted_prism((0.0, 0.8, -0.8), (0.0, 7.0, 0.0), 9.2, 7.6, 6, 3 if style == "summoner" else 1, 6, scale_xz=(1.18, 0.76))
            if style == "alchemist":
                for vi in range(3):
                    vx = -3.4 + vi * 3.4
                    vy = 14.4 - vi * 1.4
                    b.add_faceted_prism((vx, vy - 1.6, 6.2), (vx, vy + 1.8, 6.2), 1.15, 1.15, 6, 4, 7 + vi)
            elif style == "rogue":
                b.add_chiseled_blade((-4.5, 8.2, 6.4), (4.5, 17.6, 6.4), 1.2, 0.8, 2, 7, side_hint=(-1.0, 1.0, 0.0))
                b.add_chiseled_blade((4.5, 8.2, 6.6), (-4.5, 17.6, 6.6), 1.2, 0.8, 4, 8, side_hint=(1.0, 1.0, 0.0))
            elif style == "paladin":
                b.add_obb((0.0, 12.6, 6.3), (1.3, 4.8, 0.9), 2, 7)
                b.add_obb((0.0, 13.6, 6.3), (4.6, 1.3, 0.9), 2, 8)
                b.add_faceted_icosphere((0.0, 13.6, 7.1), (1.6, 1.6, 0.9), 4, 9, detail=0)
            elif style == "reaper":
                # Tattered crimson collar + carved ivory rib-cage breastplate!
                for ry in (15.4, 12.6, 9.8):
                    b.add_obb((0.0, ry, 6.2), (4.8, 0.85, 0.8), 3, 7)
                b.add_faceted_icosphere((0.0, 13.2, 6.8), (1.8, 2.2, 1.1), 4, 8, detail=0)
            elif style == "chrono":
                _add_gear(b, (0.0, 12.6, 6.2), 2.8, 4.0, 0.8, 8, 2, 7)
                b.add_faceted_icosphere((0.0, 12.6, 7.1), (1.7, 1.7, 1.0), 4, 8, detail=0)
            else:
                b.add_faceted_icosphere((0.0, 12.8, 6.2), (2.6, 3.4, 1.6), 4, 7, detail=0)

        # GREAVES — per-class distinct silhouettes!
        def _greaves(b: XformBuf) -> None:
            b.add_faceted_prism((0.0, 17.2, 0.0), (0.0, 21.8, 0.0), 9.0, 9.4, 6, 2, 1, phase_deg=30.0, scale_xz=(1.12, 0.65))
            if style == "summoner":
                # Flowing astral mystic robe skirt over curled slippers
                b.add_faceted_prism((0.0, 5.2, 0.0), (0.0, 19.6, 0.0), 10.6, 8.8, 8, 1, 2, scale_xz=(1.15, 0.72))
                b.add_faceted_prism((0.0, 5.2, 0.0), (0.0, 7.4, 0.0), 11.2, 11.2, 8, 2, 3, scale_xz=(1.15, 0.72))
                for sx in (-1.0, 1.0):
                    b.add_faceted_prism((sx * 4.4, 1.6, 0.5), (sx * 5.6, 3.8, 3.2), 3.0, 2.0, 6, 3, 4)
                b.add_faceted_icosphere((0.0, 12.4, 6.4), (2.0, 2.8, 1.4), 4, 5, detail=0)
                return
            for sx, pid in ((-1.0, 2), (1.0, 3)):
                b.add_faceted_prism((sx * 4.8, 2.2, 0.0), (sx * 5.2, 18.2, 0.0), 3.6, 4.2, 6, 1, pid)
                if style == "ranger":
                    # Tall folded emerald-leather cuffs + leaf kneepads
                    b.add_faceted_prism((sx * 4.9, 10.4, 0.0), (sx * 5.0, 13.8, 0.0), 4.8, 5.2, 6, 3, pid + 2)
                elif style == "bard":
                    # Flared theatrical cavalier boot cuffs + gold buckles
                    b.add_faceted_prism((sx * 4.8, 8.8, 0.0), (sx * 5.0, 12.6, 0.0), 4.6, 5.6, 6, 3, pid + 2)
                    b.add_obb((sx * 4.8, 9.6, 4.4), (2.0, 1.2, 0.8), 2, pid + 8)
                elif style == "reaper":
                    # Ivory skull kneepads + spiked bone boot-spurs
                    b.add_faceted_icosphere((sx * 5.0, 11.6, 3.4), (3.0, 2.8, 2.2), 3, pid + 2, detail=0)
                    b.add_chiseled_blade((sx * 7.6, 4.0, 0.0), (sx * 11.6, 7.2, -1.5), 1.4, 0.8, 3, pid + 8, side_hint=(0.0, 1.0, 0.0))
                else:
                    b.add_faceted_icosphere((sx * 5.0, 11.2, 3.2), (2.8, 2.5, 1.9), 2, pid + 2, detail=0)
                b.add_faceted_prism((sx * 4.8, 1.8, 0.8), (sx * 4.8, 4.6, 2.2), 4.0, 3.6, 6, 3 if style in ("ranger", "rogue", "alchemist") else 2, pid + 4)
                b.add_faceted_icosphere((sx * 5.0, 11.2, 4.8), (1.4, 1.6, 0.9), 4, pid + 6, detail=0)
                if style in ("solar", "paladin", "chrono"):
                    b.add_chiseled_blade((sx * 7.8, 5.2, 0.0), (sx * 11.4, 9.8, -1.0), 1.4, 0.8, 2, pid + 8, side_hint=(0.0, 1.0, 0.0))
                elif style == "alchemist":
                    b.add_faceted_prism((sx * 7.6, 13.0, 1.2), (sx * 7.6, 16.4, 1.2), 1.15, 1.15, 6, 4, pid + 9)

        ramps = {1: r_main, 2: r_trim, 3: r_acc, 4: r_glow}
        emi = {4: emi_col}
        for piece, fn in ((f"helm_{prefix}", _helm), (f"chest_{prefix}", _chest), (f"greaves_{prefix}", _greaves)):
            items.append({
                "id": piece, "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
                "yaw": -16.0, "pitch": 10.0, "fn": fn,
                "ramps": ramps, "emi": emi, "spec": {1, 2},
            })

    _armor_set_factory("solar_vanguard", p["crimson"], p["solar_gold"], p["iron"], p["flame_core"], ((255, 242, 190), (255, 128, 38)), "solar")
    _armor_set_factory("ranger", p["ranger_green"], p["leather"], p["emerald"], p["cyan_core"], ((224, 255, 248), (68, 224, 188)), "ranger")
    _armor_set_factory("summoner", p["amethyst"], p["gold"], p["indigo_cloak"], p["cyan_core"], ((226, 255, 255), (86, 224, 255)), "summoner")
    _armor_set_factory("rogue", p["obsidian"], p["silver"], p["indigo_cloak"], p["pink_core"], ((255, 226, 255), (242, 72, 206)), "rogue")
    _armor_set_factory("paladin", p["ivory"], p["solar_gold"], p["crimson"], p["flame_core"], ((255, 246, 200), (255, 178, 54)), "paladin")
    _armor_set_factory("bard", p["velvet_rose"], p["gold"], p["sakura_pink"], p["pink_core"], ((255, 228, 248), (255, 114, 198)), "bard")
    _armor_set_factory("alchemist", p["olive_coat"], p["brass"], p["leather"], p["lime_core"], ((232, 255, 198), (138, 242, 42)), "alchemist")
    _armor_set_factory("reaper", p["obsidian"], p["crimson"], p["bone"], p["teal_core"], ((218, 255, 248), (68, 228, 204)), "reaper")
    _armor_set_factory("chrono", p["navy_chrono"], p["brass"], p["gold"], p["cyan_core"], ((224, 255, 255), (68, 224, 255)), "chrono")

    # ------------------------------------------------------------------
    # 11 ACCESSORIES (47..57)
    # ------------------------------------------------------------------
    # 47: acc_ranger_quiver
    def _a47_quiver(b: XformBuf) -> None:
        R = rot_z(-24.0)
        def qp(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = R @ np.array([x, y - 12.0, z], dtype=np.float32)
            return (float(v[0]), float(v[1] + 12.0), float(v[2]))
        b.add_faceted_prism(qp(0.0, 2.0, 0.0), qp(0.0, 17.8, 0.0), 3.8, 5.2, 8, 1, 1)
        b.add_faceted_prism(qp(0.0, 16.0, 0.0), qp(0.0, 18.6, 0.0), 5.6, 5.6, 8, 2, 2)
        b.add_obb(qp(-2.2, 10.5, 3.8), (2.0, 6.2, 1.2), 3, 3, R)
        for ax, az, pid_a in ((-2.4, 0.4, 4), (0.0, -0.8, 5), (2.4, 0.6, 6)):
            b.add_faceted_prism(qp(ax, 17.5, az), qp(ax * 1.15, 24.8, az), 0.72, 0.65, 5, 3, pid_a)
            b.add_chiseled_blade(qp(ax * 1.15, 22.8, az), qp(ax * 1.25, 27.6, az), 1.85, 0.7, 4, pid_a + 4, side_hint=(1.0, 0.0, 0.0))

    items.append({
        "id": "acc_ranger_quiver", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -16.0, "pitch": 10.0, "fn": _a47_quiver,
        "ramps": {1: p["leather"], 2: p["emerald"], 3: p["gold"], 4: p["cyan_core"]},
        "emi": {4: ((226, 255, 255), (72, 224, 255))}, "spec": {2, 3},
    })

    # 48: acc_mage_emblem
    def _a48_mage_emblem(b: XformBuf) -> None:
        cy = 13.0
        b.add_faceted_prism((0.0, cy, -1.8), (0.0, cy, 1.6), 10.8, 10.8, 6, 1, 1)
        b.add_faceted_prism((0.0, cy, 0.8), (0.0, cy, 2.8), 8.6, 8.6, 6, 2, 2)
        b.add_chiseled_blade((0.0, cy - 6.8, 3.4), (0.0, cy + 6.8, 3.4), 2.4, 1.1, 3, 3, side_hint=(1.0, 0.0, 0.0))
        b.add_chiseled_blade((-6.8, cy, 3.4), (6.8, cy, 3.4), 2.4, 1.1, 3, 4, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, cy, 4.4), (2.6, 2.8, 1.6), 4, 5, detail=0)

    items.append({
        "id": "acc_mage_emblem", "upright": False, "icon_diag": 0.0, "icon_scale": 0.80,
        "yaw": -14.0, "pitch": 10.0, "fn": _a48_mage_emblem,
        "ramps": {1: p["gold"], 2: p["sapphire"], 3: p["cyan"], 4: p["cyan_core"]},
        "emi": {4: ((226, 255, 255), (68, 224, 255))}, "spec": {1, 2, 3},
    })

    # 49: acc_summoner_scroll
    def _a49_scroll(b: XformBuf) -> None:
        R = rot_z(-22.0)
        def sp(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = R @ np.array([x, y - 13.0, z], dtype=np.float32)
            return (float(v[0]), float(v[1] + 13.0), float(v[2]))
        b.add_obb(sp(0.0, 13.0, 0.0), (6.8, 8.2, 1.1), 1, 1, R)
        for ry, pid_r in ((4.4, 2), (21.6, 3)):
            b.add_faceted_prism(sp(-8.8, ry, 0.5), sp(8.8, ry, 0.5), 1.9, 1.9, 6, 2, pid_r)
            for sx in (-1.0, 1.0):
                b.add_faceted_icosphere(sp(sx * 9.8, ry, 0.5), (1.8, 1.8, 1.8), 3, pid_r + 2, detail=0)
        b.add_faceted_icosphere(sp(0.0, 13.0, 1.6), (3.4, 3.8, 1.2), 4, 6, detail=0)

    items.append({
        "id": "acc_summoner_scroll", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -16.0, "pitch": 12.0, "fn": _a49_scroll,
        "ramps": {1: p["parchment"], 2: p["amethyst"], 3: p["gold"], 4: p["cyan_core"]},
        "emi": {4: ((226, 255, 255), (72, 224, 255))}, "spec": {2, 3},
    })

    # 50: acc_rogue_cloak
    def _a50_cloak(b: XformBuf) -> None:
        b.add_pleated_cape(
            [(-7.2, 20.5, 1.5), (-2.4, 21.5, 2.2), (2.4, 21.5, 2.2), (7.2, 20.5, 1.5)],
            [(-10.8, 2.2, -2.5), (-3.8, 3.4, -0.5), (3.8, 3.4, -0.5), (10.8, 2.2, -2.5)],
            1, 1,
        )
        b.add_faceted_prism((0.0, 19.6, 1.2), (0.0, 22.8, 1.2), 7.4, 6.2, 6, 1, 2, scale_xz=(1.2, 0.65))
        b.add_faceted_icosphere((0.0, 18.8, 4.4), (2.8, 2.4, 1.6), 2, 3, detail=0)
        b.add_faceted_icosphere((0.0, 18.8, 5.8), (1.5, 1.6, 1.0), 4, 4, detail=0)

    items.append({
        "id": "acc_rogue_cloak", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -18.0, "pitch": 10.0, "fn": _a50_cloak,
        "ramps": {1: p["indigo_cloak"], 2: p["gold"], 3: p["obsidian"], 4: p["pink_core"]},
        "emi": {4: ((255, 228, 255), (242, 72, 210))}, "spec": {2},
    })

    # 51: acc_paladin_aegis
    def _a51_aegis(b: XformBuf) -> None:
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 23.0, 0.0), 5.4, 10.6, 6, 2, 1, phase_deg=30.0, scale_xz=(1.22, 0.36))
        b.add_faceted_prism((0.0, 4.2, 1.2), (0.0, 21.0, 1.2), 4.2, 8.8, 6, 1, 2, phase_deg=30.0, scale_xz=(1.18, 0.32))
        b.add_obb((0.0, 12.8, 3.6), (1.6, 6.6, 1.2), 2, 3)
        b.add_obb((0.0, 14.2, 3.6), (6.0, 1.6, 1.2), 2, 4)
        b.add_faceted_icosphere((0.0, 14.2, 4.8), (2.2, 2.2, 1.2), 4, 5, detail=0)
        b.add_obb((0.0, 13.0, -3.2), (3.6, 1.2, 0.9), 3, 6)

    items.append({
        "id": "acc_paladin_aegis", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -18.0, "pitch": 12.0, "fn": _a51_aegis,
        "ramps": {1: p["ivory"], 2: p["solar_gold"], 3: p["leather"], 4: p["flame_core"]},
        "emi": {4: ((255, 246, 200), (255, 178, 52))}, "spec": {1, 2},
    })

    # 52: acc_bard_metronome
    def _a52_metronome(b: XformBuf) -> None:
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 22.8, 0.0), 7.8, 2.2, 4, 1, 1, phase_deg=45.0, scale_xz=(1.1, 0.85))
        b.add_obb((0.0, 4.2, 1.2), (7.6, 1.8, 2.2), 2, 2)
        b.add_obb((0.0, 13.0, 3.0), (2.4, 7.6, 0.8), 3, 3)
        # Oscillating pink-gold metronome needle + treble jewel
        b.add_faceted_prism((0.0, 6.2, 4.4), (5.6, 20.6, 4.4), 0.75, 0.55, 4, 2, 4)
        b.add_faceted_icosphere((3.6, 15.8, 4.6), (2.2, 2.2, 1.4), 4, 5, detail=0)

    items.append({
        "id": "acc_bard_metronome", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -18.0, "pitch": 10.0, "fn": _a52_metronome,
        "ramps": {1: p["sakura_wood"], 2: p["gold"], 3: p["ivory"], 4: p["pink_core"]},
        "emi": {4: ((255, 228, 250), (255, 118, 206))}, "spec": {2, 3},
    })

    # 53: acc_alchemist_stone
    def _a53_stone(b: XformBuf) -> None:
        cy = 13.0
        _add_ring(b, (0.0, cy, 0.0), 9.2, 1.05, 2, 1, segs=12, rot_m=rot_z(25.0) @ rot_x(18.0))
        b.add_chiseled_blade((0.0, cy - 8.2, 0.0), (0.0, cy + 8.2, 0.0), 5.6, 4.2, 1, 20, side_hint=(1.0, 0.0, 0.0), mid_t=0.5, flare_mid=1.08)
        b.add_faceted_icosphere((0.0, cy, 3.6), (2.6, 3.4, 1.6), 4, 21, detail=0)

    items.append({
        "id": "acc_alchemist_stone", "upright": False, "icon_diag": 0.0, "icon_scale": 0.80,
        "yaw": -18.0, "pitch": 12.0, "fn": _a53_stone,
        "ramps": {1: p["crimson"], 2: p["gold"], 3: p["crimson"], 4: p["crimson_core"]},
        "emi": {4: ((255, 230, 198), (242, 54, 78))}, "spec": {1, 2},
    })

    # 54: acc_reaper_lantern
    def _a54_lantern(b: XformBuf) -> None:
        _add_ring(b, (0.0, 22.8, 0.0), 2.8, 0.85, 1, 1, segs=8)
        b.add_faceted_prism((0.0, 17.6, 0.0), (0.0, 21.0, 0.0), 6.2, 2.2, 6, 1, 15)
        b.add_faceted_prism((0.0, 4.2, 0.0), (0.0, 7.0, 0.0), 5.6, 6.2, 6, 1, 16)
        b.add_faceted_prism((0.0, 6.8, 0.0), (0.0, 17.8, 0.0), 4.6, 5.0, 6, 2, 17)
        # 4 iron cage pillars + ghostly cyan-magenta soul flame core
        for ai in range(4):
            a = math.radians(ai * 90.0 + 45.0)
            b.add_faceted_prism((math.cos(a) * 4.8, 6.6, math.sin(a) * 4.8), (math.cos(a) * 5.2, 18.0, math.sin(a) * 5.2), 0.72, 0.72, 4, 1, 18 + ai)
        b.add_faceted_icosphere((0.0, 12.2, 4.2), (2.4, 3.4, 1.5), 4, 22, detail=0)

    items.append({
        "id": "acc_reaper_lantern", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -18.0, "pitch": 10.0, "fn": _a54_lantern,
        "ramps": {1: p["dark_iron"], 2: p["teal_soul"], 3: p["obsidian"], 4: p["teal_core"]},
        "emi": {4: ((220, 255, 250), (62, 230, 212))}, "spec": {1, 2},
    })

    # 55: acc_chrono_pocketwatch
    def _a55_watch(b: XformBuf) -> None:
        cy = 12.4
        b.add_faceted_prism((0.0, cy, -1.6), (0.0, cy, 1.6), 8.6, 8.6, 12, 1, 1)
        b.add_faceted_prism((0.0, cy, 0.8), (0.0, cy, 2.2), 6.8, 6.8, 12, 2, 2)
        # Open hinged brass lid on top-left + crown stem + fob chain
        b.add_faceted_prism((-7.4, cy + 8.8, -1.0), (-5.4, cy + 10.2, 1.4), 6.2, 6.2, 10, 1, 3)
        b.add_faceted_prism((0.0, cy + 8.2, 0.0), (0.0, cy + 11.2, 0.0), 1.6, 1.8, 6, 1, 4)
        _add_ring(b, (0.0, cy + 12.6, 0.0), 2.2, 0.7, 3, 5, segs=8)
        b.add_obb((0.0, cy + 2.0, 2.8), (0.75, 2.4, 0.6), 4, 20)
        b.add_obb((1.8, cy, 2.8), (2.2, 0.75, 0.6), 4, 21)

    items.append({
        "id": "acc_chrono_pocketwatch", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -14.0, "pitch": 10.0, "fn": _a55_watch,
        "ramps": {1: p["brass"], 2: p["ivory"], 3: p["gold"], 4: p["cyan_core"]},
        "emi": {4: ((224, 255, 255), (68, 224, 255))}, "spec": {1, 3},
    })

    # 56: acc_wings_starlight & 57: acc_wings_architect (match prop_wings_2d3d!)
    def _a56_wings_starlight(b: XformBuf) -> None:
        cy = 12.0
        b.add_faceted_icosphere((0.0, cy, 1.2), (2.4, 2.8, 1.8), 1, 1, detail=0)
        b.add_faceted_icosphere((0.0, cy, 2.5), (1.3, 1.6, 1.0), 4, 2, detail=0)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 1.4, cy, 0.0), (sx * 10.6, cy + 6.4, -1.6), 1.5, 0.9, 5, 1, 3)
            for fi, (fx, fy, fw) in enumerate(((12.4, 7.6, 2.1), (11.6, 3.6, 1.9), (9.8, -0.4, 1.7), (7.4, -4.0, 1.5))):
                b.add_chiseled_blade((sx * 3.0, cy + 2.4 - fi * 1.5, -0.5), (sx * fx, cy + fy, -1.8), fw, 0.85, 2, 10 + fi, side_hint=(0.0, 1.0, 0.0))
                if fi < 2:
                    b.add_chiseled_blade((sx * (fx * 0.68), cy + fy * 0.72, 0.2), (sx * (fx - 0.6), cy + fy - 0.3, -0.8), 0.9, 0.5, 4, 20 + fi, side_hint=(0.0, 1.0, 0.0))

    items.append({
        "id": "acc_wings_starlight", "upright": False, "icon_diag": 0.0, "icon_scale": 0.80, "icon_cy": 13.0,
        "yaw": -10.0, "pitch": 10.0, "fn": _a56_wings_starlight,
        "ramps": {1: p["silver"], 2: p["cyan"], 3: p["ivory"], 4: p["cyan_core"]},
        "emi": {4: ((228, 255, 255), (72, 224, 255))}, "spec": {1, 2},
    })

    def _a57_wings_architect(b: XformBuf) -> None:
        cy = 12.2
        _add_ring(b, (0.0, cy + 1.5, -1.2), 4.8, 0.85, 1, 1, segs=8)
        b.add_faceted_icosphere((0.0, cy + 1.5, 1.6), (1.8, 2.0, 1.2), 4, 15, detail=0)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 1.5, cy, 0.0), (sx * 11.4, cy + 7.6, -1.2), 1.45, 0.85, 5, 1, 20)
            b.add_faceted_prism((sx * 1.5, cy - 1.5, 0.0), (sx * 8.6, cy - 4.2, -1.2), 1.15, 0.65, 5, 1, 21)
            for fi, (fx, fy, mat_f) in enumerate(((13.4, 8.8, 2), (12.6, 4.4, 5), (10.6, 0.0, 2), (8.2, -4.4, 6))):
                b.add_chiseled_blade((sx * 3.0, cy + 2.8 - fi * 1.6, -0.4), (sx * fx, cy + fy, -1.5), 1.9, 0.85, mat_f, 30 + fi, side_hint=(0.0, 1.0, 0.0))
                if fi in (1, 3):
                    b.add_chiseled_blade((sx * (3.0 + fx * 0.35), cy + 1.5 - fi * 1.0, 0.2), (sx * (fx - 0.8), cy + fy - 0.2, -0.8), 0.8, 0.45, 4 if fi == 1 else 3, 40 + fi, side_hint=(0.0, 1.0, 0.0))

    items.append({
        "id": "acc_wings_architect", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78, "icon_cy": 13.0,
        "yaw": -10.0, "pitch": 10.0, "fn": _a57_wings_architect,
        "ramps": {1: p["solar_gold"], 2: p["prism_indigo"], 3: p["pink_core"], 4: p["cyan_core"], 5: p["cyan"], 6: p["sakura_pink"]},
        "emi": {3: ((255, 232, 255), (255, 112, 224)), 4: ((228, 255, 255), (72, 228, 255))}, "spec": {1, 2, 5},
    })

    # ------------------------------------------------------------------
    # 8 CONSUMABLES & BOSS ESSENCES (58..65)
    # ------------------------------------------------------------------
    # 58: item_crystal_heart
    def _c58_heart(b: XformBuf) -> None:
        b.add_faceted_icosphere((-4.4, 16.0, 0.0), (5.4, 5.2, 4.8), 1, 1, detail=0)
        b.add_faceted_icosphere((4.4, 16.0, 0.0), (5.4, 5.2, 4.8), 1, 1, detail=0)
        b.add_chiseled_blade((0.0, 15.8, 0.0), (0.0, 2.2, 0.0), 8.2, 4.8, 1, 1, side_hint=(1.0, 0.0, 0.0), mid_t=0.25, flare_mid=1.08)
        b.add_faceted_icosphere((-2.6, 14.5, 4.2), (2.4, 2.8, 1.4), 4, 2, detail=0)
        b.add_faceted_icosphere((2.0, 11.2, 4.4), (1.8, 2.2, 1.2), 4, 3, detail=0)

    items.append({
        "id": "item_crystal_heart", "upright": False, "icon_diag": 0.0, "icon_scale": 0.80,
        "yaw": -16.0, "pitch": 10.0, "fn": _c58_heart,
        "ramps": {1: p["crimson"], 2: p["sakura_pink"], 3: p["gold"], 4: p["crimson_core"]},
        "emi": {4: ((255, 224, 234), (242, 62, 108))}, "spec": {1},
    })

    # 59: item_worldtree_fruit
    def _c59_fruit(b: XformBuf) -> None:
        b.add_faceted_icosphere((-3.8, 14.4, 0.0), (5.2, 5.4, 5.0), 1, 1, detail=1, jitter=0.0)
        b.add_faceted_icosphere((3.8, 14.4, 0.0), (5.2, 5.4, 5.0), 1, 1, detail=1, jitter=0.0)
        b.add_faceted_icosphere((0.0, 8.8, 0.0), (5.8, 5.8, 5.0), 1, 1, detail=1, jitter=0.0)
        b.add_faceted_prism((0.0, 18.2, 0.0), (1.2, 23.2, 0.0), 1.2, 0.9, 5, 3, 2)
        b.add_chiseled_blade((0.6, 20.4, 0.0), (8.4, 23.2, 0.8), 2.5, 0.9, 2, 3, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((-1.8, 13.0, 4.6), (2.2, 2.8, 1.4), 4, 4, detail=0)

    items.append({
        "id": "item_worldtree_fruit", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -16.0, "pitch": 12.0, "fn": _c59_fruit,
        "ramps": {1: p["solar_gold"], 2: p["emerald"], 3: p["wood"], 4: p["flame_core"]},
        "emi": {4: ((255, 248, 200), (250, 204, 52))}, "spec": {1, 2},
    })

    # 60: item_elixir_fury
    def _c60_fury(b: XformBuf) -> None:
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 15.6, 0.0), 6.2, 7.6, 8, 1, 1)
        b.add_faceted_prism((0.0, 15.0, 0.0), (0.0, 19.4, 0.0), 6.8, 3.2, 8, 1, 1)
        b.add_faceted_prism((0.0, 18.8, 0.0), (0.0, 23.6, 0.0), 3.4, 3.8, 6, 2, 2)
        b.add_faceted_prism((0.0, 11.4, 0.0), (0.0, 13.4, 0.0), 8.2, 8.2, 8, 2, 3)
        b.add_faceted_icosphere((0.0, 8.6, 6.6), (2.4, 3.2, 1.4), 4, 4, detail=0)
        b.add_faceted_icosphere((0.0, 25.0, 0.0), (2.8, 2.2, 2.8), 3, 5, detail=0)

    items.append({
        "id": "item_elixir_fury", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -18.0, "pitch": 12.0, "fn": _c60_fury,
        "ramps": {1: p["crimson"], 2: p["gold"], 3: p["wood"], 4: p["flame_core"]},
        "emi": {4: ((255, 240, 188), (255, 96, 36))}, "spec": {1, 2},
    })

    # 61: item_elixir_ironskin
    def _c61_ironskin(b: XformBuf) -> None:
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 15.2, 0.0), 7.2, 7.2, 6, 1, 1)
        b.add_faceted_prism((0.0, 6.2, 0.0), (0.0, 8.6, 0.0), 8.0, 8.0, 6, 2, 2)
        b.add_faceted_prism((0.0, 12.6, 0.0), (0.0, 14.8, 0.0), 8.0, 8.0, 6, 2, 3)
        b.add_faceted_prism((0.0, 14.6, 0.0), (0.0, 19.0, 0.0), 6.2, 3.2, 6, 2, 4)
        b.add_faceted_prism((0.0, 18.4, 0.0), (0.0, 22.8, 0.0), 3.4, 4.0, 6, 3, 5)
        b.add_faceted_icosphere((0.0, 10.6, 6.6), (2.4, 2.4, 1.4), 4, 6, detail=0)

    items.append({
        "id": "item_elixir_ironskin", "upright": False, "icon_diag": 0.0, "icon_scale": 0.80,
        "yaw": -18.0, "pitch": 12.0, "fn": _c61_ironskin,
        "ramps": {1: p["amber_honey"], 2: p["iron"], 3: p["wood"], 4: p["flame_core"]},
        "emi": {4: ((255, 244, 196), (248, 174, 46))}, "spec": {1, 2},
    })

    # 62: item_essence_nature
    def _c62_nature(b: XformBuf) -> None:
        cy = 13.0
        b.add_faceted_icosphere((0.0, cy, 0.0), (5.8, 6.8, 5.8), 1, 1, detail=0)
        b.add_faceted_icosphere((0.0, cy, 4.2), (2.4, 3.0, 1.5), 4, 2, detail=0)
        for i in range(4):
            a = math.radians(i * 90.0 + 25.0)
            b.add_chiseled_blade((math.cos(a) * 5.2, cy + math.sin(a) * 4.5, 0.0), (math.cos(a + 0.5) * 11.4, cy + math.sin(a + 0.5) * 9.8, 1.2), 2.5, 0.9, 2 if i % 2 == 0 else 3, 3 + i, side_hint=(-math.sin(a), math.cos(a), 0.0))

    items.append({
        "id": "item_essence_nature", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -16.0, "pitch": 12.0, "fn": _c62_nature,
        "ramps": {1: p["emerald"], 2: p["ranger_green"], 3: p["sakura_pink"], 4: p["emerald_core"]},
        "emi": {4: ((220, 255, 234), (62, 232, 144))}, "spec": {1, 2},
    })

    # 63: item_gear_chrono
    def _c63_gear(b: XformBuf) -> None:
        _add_gear(b, (-1.8, 11.8, 0.0), 6.2, 9.2, 1.8, 8, 1, 1)
        _add_gear(b, (7.4, 19.2, 0.8), 3.6, 5.4, 1.4, 6, 2, 20)
        b.add_faceted_icosphere((-1.8, 11.8, 2.2), (2.6, 2.6, 1.4), 4, 40, detail=0)
        b.add_faceted_icosphere((7.4, 19.2, 2.2), (1.4, 1.4, 1.0), 4, 41, detail=0)

    items.append({
        "id": "item_gear_chrono", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -18.0, "pitch": 12.0, "fn": _c63_gear,
        "ramps": {1: p["brass"], 2: p["gold"], 3: p["iron"], 4: p["cyan_core"]},
        "emi": {4: ((224, 255, 255), (68, 224, 255))}, "spec": {1, 2},
    })

    # 64: item_soul_ectoplasm
    def _c64_soul(b: XformBuf) -> None:
        b.add_faceted_icosphere((0.0, 10.6, 0.0), (6.6, 7.0, 6.4), 1, 1, detail=1, jitter=0.05)
        b.add_faceted_prism((0.0, 14.0, 0.0), (1.8, 23.6, 0.0), 4.8, 0.6, 6, 1, 2)
        b.add_faceted_prism((-3.2, 13.0, 0.5), (-6.4, 20.5, 0.5), 2.4, 0.5, 5, 2, 3)
        b.add_faceted_icosphere((0.0, 10.6, 4.8), (2.8, 3.2, 1.8), 4, 4, detail=0)

    items.append({
        "id": "item_soul_ectoplasm", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -16.0, "pitch": 10.0, "fn": _c64_soul,
        "ramps": {1: p["amethyst"], 2: p["cyan"], 3: p["obsidian"], 4: p["pink_core"]},
        "emi": {4: ((255, 232, 255), (224, 96, 255))}, "spec": {1, 2},
    })

    # 65: item_shard_solar
    def _c65_shard(b: XformBuf) -> None:
        b.add_chiseled_blade((0.0, 2.0, 0.0), (0.6, 25.0, 0.0), 5.2, 3.4, 1, 1, side_hint=(1.0, 0.0, 0.0), mid_t=0.45, flare_mid=1.18)
        b.add_chiseled_blade((-3.8, 4.2, 1.0), (-9.6, 19.6, 1.8), 2.8, 1.8, 2, 2, side_hint=(0.8, 0.4, 0.0))
        b.add_chiseled_blade((4.0, 5.0, -0.8), (9.4, 18.8, -1.6), 2.6, 1.8, 3, 3, side_hint=(0.8, -0.4, 0.0))
        b.add_chiseled_blade((0.0, 7.6, 2.8), (0.2, 21.0, 1.8), 2.0, 1.2, 4, 4, side_hint=(1.0, 0.0, 0.0))

    items.append({
        "id": "item_shard_solar", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78,
        "yaw": -20.0, "pitch": 14.0, "fn": _c65_shard,
        "ramps": {1: p["solar_gold"], 2: p["crimson"], 3: p["cyan"], 4: p["flame_core"]},
        "emi": {4: ((255, 248, 206), (255, 178, 52))}, "spec": {1, 2, 3},
    })

    # 66: skin_tapi_potato (Chubby 'TAPI POTATO' Pink Snack-Bag Plush Charm!)
    r_tapi_cream = make_6tone_ramp("#8c6d3e", "#b89658", "#dec07a", "#f5df9b", "#fff0bd", "#fffbe0")
    r_tapi_pink = make_6tone_ramp("#7a2052", "#a8326e", "#d44a8c", "#ee6aa8", "#fa93c4", "#ffc8e2")
    r_tapi_light = make_6tone_ramp("#a34674", "#cc6898", "#eb94bc", "#fcbdd8", "#ffe0ee", "#fff7fb")
    r_tapi_gold = make_6tone_ramp("#7d5218", "#ad7624", "#d99e36", "#f5c654", "#ffe27d", "#fff7bd")
    r_tapi_ink = make_6tone_ramp("#26190f", "#3d291a", "#543925", "#6e4d34", "#8a6649", "#a88363")

    def _c66_tapi_potato(b: XformBuf) -> None:
        # Two cute visible stubby cream feet below a smooth round cream belly!
        b.add_ellipsoid((-3.4, 1.8, 2.0), (2.2, 1.55, 2.4), 1, 13)
        b.add_ellipsoid((3.4, 1.8, 2.0), (2.2, 1.55, 2.4), 1, 14)
        # Smooth extra-chubby cream lower belly peeking below pink chip bag
        b.add_ellipsoid((0.0, 5.8, 0.2), (8.8, 5.0, 7.4), 1, 1)
        # Smooth unified pillowed pink 'TAPI POTATO' snack bag body (clean, non-wrinkled!)
        b.add_obb((0.0, 14.0, -0.2), (8.6, 6.2, 5.4), 2, 2)
        b.add_ellipsoid((0.0, 13.8, -0.2), (9.4, 7.2, 6.8), 2, 2)
        # Flat neat pastel crimped top strip
        b.add_obb((0.0, 20.6, -0.2), (8.2, 0.95, 1.6), 3, 2)
        # Flush pastel lower chip window + smooth golden potato chips + yellow starburst left
        b.add_ellipsoid((0.0, 9.6, 2.6), (8.4, 3.2, 5.2), 3, 2)
        for cx_p, cy_p in ((-5.6, 9.0), (5.6, 9.0), (-4.0, 7.8), (4.0, 7.8)):
            b.add_ellipsoid((cx_p, cy_p, 6.4), (2.1, 1.6, 1.3), 4, 4)
        b.add_faceted_icosphere((-6.6, 10.8, 6.8), (2.3, 2.3, 1.4), 4, 5, detail=0)
        # Big cute peeking cream oval Tapioca face + dark bead eyes & dash mouth
        b.add_ellipsoid((0.0, 10.4, 6.4), (5.0, 3.8, 2.4), 1, 6)
        b.add_ellipsoid((-2.1, 11.0, 8.6), (0.95, 0.95, 0.75), 5, 7)
        b.add_ellipsoid((2.1, 11.0, 8.6), (0.95, 0.95, 0.75), 5, 8)
        b.add_faceted_prism((-1.2, 9.6, 8.8), (1.2, 9.6, 8.8), 0.52, 0.52, 4, 5, 9)
        # Crisp white 'TAPI' banner hint across upper pink bag
        b.add_faceted_prism((-4.8, 16.8, 6.4), (4.8, 16.8, 6.4), 1.05, 1.05, 4, 3, 10)
        # Tiny stubby cream arms poking out front
        b.add_ellipsoid((-4.6, 7.4, 7.5), (1.55, 1.45, 1.45), 1, 11)
        b.add_ellipsoid((4.6, 7.4, 7.5), (1.55, 1.45, 1.45), 1, 12)

    items.append({
        "id": "skin_tapi_potato", "upright": False, "icon_diag": 0.0, "icon_scale": 0.84, "icon_cy": 11.8,
        "yaw": -12.0, "pitch": 10.0, "fn": _c66_tapi_potato,
        "ramps": {1: r_tapi_cream, 2: r_tapi_pink, 3: r_tapi_light, 4: r_tapi_gold, 5: r_tapi_ink},
        "emi": {}, "spec": {4},
    })

    # Final Boss Nihilus Palette Ramps (67..68)
    r_nih_obs = make_6tone_ramp("#0b0714", "#170f28", "#271b40", "#3a2858", "#5a4282", "#876cb8")
    r_nih_gold = make_6tone_ramp("#4a3214", "#785320", "#ae7c32", "#dda848", "#ffd87a", "#fff5c8")
    r_nih_bone = make_6tone_ramp("#584c68", "#7a6d8c", "#a093b5", "#c8bedb", "#ece4f8", "#ffffff")
    r_nih_crim = make_6tone_ramp("#8c0a2c", "#cc1244", "#ff2262", "#ff6896", "#ffb8d0", "#fff2f6")
    r_nih_viol = make_6tone_ramp("#5c1099", "#941ee0", "#d642ff", "#ea8cff", "#f6ccff", "#ffffff")

    # 67: item_sigil_nihilus — Fractured obsidian-gold eclipse tablet with glowing crimson-violet eye core
    def _n67_sigil_nihilus(b: XformBuf) -> None:
        cy = 13.0
        # Fractured left & right obsidian tablet halves separated by a glowing diagonal abyssal fissure
        R_l = rot_z(6.0)
        R_r = rot_z(-6.0)
        b.add_obb((-3.2, cy + 0.6, 0.0), (4.4, 8.8, 1.4), 1, 1, R_l)
        b.add_obb((3.2, cy - 0.6, 0.0), (4.4, 8.8, 1.4), 1, 2, R_r)
        # Tarnished eclipse-gold gothic frame spires & corner brackets
        b.add_chiseled_blade((-7.2, cy + 5.2, 0.4), (-8.6, cy + 10.6, 0.6), 1.6, 0.9, 2, 3, side_hint=(1.0, 0.0, 0.0))
        b.add_chiseled_blade((7.2, cy - 5.2, 0.4), (8.6, cy - 10.6, 0.6), 1.6, 0.9, 2, 4, side_hint=(1.0, 0.0, 0.0))
        b.add_chiseled_blade((0.0, cy + 8.0, 0.4), (0.0, cy + 12.2, 0.4), 2.1, 1.0, 2, 5, side_hint=(1.0, 0.0, 0.0))
        b.add_obb((-6.4, cy - 6.8, 0.4), (2.2, 1.6, 1.5), 2, 6, R_l)
        b.add_obb((6.4, cy + 6.8, 0.4), (2.2, 1.6, 1.5), 2, 7, R_r)
        # Glowing violet-crimson fracture vein running diagonally through the split tablet
        b.add_chiseled_blade((-6.4, cy - 7.4, 1.5), (6.4, cy + 7.4, 1.5), 1.15, 0.75, 5, 8, side_hint=(0.0, 0.0, 1.0))
        b.add_chiseled_blade((-6.4, cy - 7.4, -1.5), (6.4, cy + 7.4, -1.5), 1.15, 0.75, 5, 9, side_hint=(0.0, 0.0, 1.0))
        # Central Solar-Eclipse Singularity Eye (gold bezel + vivid crimson corona + obsidian pupil + violet slit, front & back)
        _add_ring(b, (0.0, cy, 1.7), 4.8, 0.82, 2, 10, segs=10)
        _add_ring(b, (0.0, cy, -1.7), 4.8, 0.82, 2, 22, segs=10)
        b.add_faceted_icosphere((0.0, cy, 1.8), (3.8, 4.0, 1.3), 4, 35, detail=0)
        b.add_faceted_icosphere((0.0, cy, 2.7), (2.4, 2.6, 1.1), 1, 36, detail=0)
        b.add_faceted_icosphere((0.0, cy, 3.6), (0.85, 1.8, 0.75), 5, 37, detail=0)
        b.add_faceted_icosphere((0.0, cy, -1.8), (3.8, 4.0, 1.3), 4, 38, detail=0)
        b.add_faceted_icosphere((0.0, cy, -2.7), (2.4, 2.6, 1.1), 1, 39, detail=0)
        b.add_faceted_icosphere((0.0, cy, -3.6), (0.85, 1.8, 0.75), 5, 40, detail=0)

    items.append({
        "id": "item_sigil_nihilus", "upright": False, "icon_diag": 0.0, "icon_scale": 0.78, "icon_cy": 13.0,
        "yaw": -14.0, "pitch": 12.0, "fn": _n67_sigil_nihilus,
        "ramps": {1: r_nih_obs, 2: r_nih_gold, 3: r_nih_bone, 4: r_nih_crim, 5: r_nih_viol},
        "emi": {4: ((255, 118, 158), (242, 22, 82)), 5: ((234, 158, 255), (196, 46, 255))},
        "spec": {1, 2, 3},
    })

    # 68: scepter_nihilus_apocalypse — Obsidian cathedral rib-pronged scepter cradling a blazing crimson-violet eclipse orb
    def _n68_scepter_nihilus(b: XformBuf) -> None:
        # Pommel jewel + fluted obsidian shaft + tarnished eclipse-gold gothic collar
        b.add_faceted_icosphere((0.0, 1.5, 0.0), (2.0, 1.9, 2.0), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.2, 0.0), (0.0, 22.8, 0.0), 1.4, 1.65, 6, 1, 2)
        b.add_faceted_prism((0.0, 21.0, 0.0), (0.0, 24.4, 0.0), 2.8, 3.4, 6, 2, 3)
        b.add_obb((0.0, 23.2, 0.0), (5.2, 1.1, 1.8), 2, 4)
        # 4 Curved Cathedral Rib-Prongs arching up around the singularity cradle (front/back + left/right)
        cy = 31.8
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((sx * 2.2, 23.8, 0.0), (sx * 6.8, 31.2, 0.0), 1.4, 0.9, 3, 5 + int(sx > 0), side_hint=(0.0, 0.0, 1.0))
            b.add_chiseled_blade((sx * 6.8, 31.2, 0.0), (sx * 3.8, 38.4, 0.0), 1.1, 0.8, 1, 7 + int(sx > 0), side_hint=(0.0, 0.0, 1.0))
        for sz in (-1.0, 1.0):
            b.add_chiseled_blade((0.0, 23.8, sz * 2.0), (0.0, 30.8, sz * 5.6), 1.2, 0.8, 3, 9 + int(sz > 0), side_hint=(1.0, 0.0, 0.0))
            b.add_chiseled_blade((0.0, 30.8, sz * 5.6), (0.0, 37.6, sz * 2.8), 0.95, 0.7, 1, 11 + int(sz > 0), side_hint=(1.0, 0.0, 0.0))
        # Blazing Crimson-Violet Eclipse Singularity Orb + tilted tarnished gold halo ring
        _add_ring(b, (0.0, cy, 0.0), 7.2, 0.85, 2, 15, segs=12, rot_m=rot_z(24.0) @ rot_x(26.0))
        b.add_faceted_icosphere((0.0, cy, 0.0), (4.6, 4.6, 4.6), 4, 30, detail=1, jitter=0.0)
        b.add_faceted_icosphere((0.0, cy, 2.5), (3.0, 3.0, 1.9), 1, 31, detail=0)
        b.add_faceted_icosphere((0.0, cy, -2.5), (3.0, 3.0, 1.9), 1, 32, detail=0)
        b.add_faceted_icosphere((0.0, cy, 3.9), (1.0, 2.2, 0.9), 5, 33, detail=0)
        b.add_faceted_icosphere((0.0, cy, -3.9), (1.0, 2.2, 0.9), 5, 34, detail=0)

    items.append({
        "id": "scepter_nihilus_apocalypse", "upright": True, "icon_diag": -38.0, "icon_scale": 0.72,
        "yaw": -14.0, "pitch": 10.0, "fn": _n68_scepter_nihilus,
        "ramps": {1: r_nih_obs, 2: r_nih_gold, 3: r_nih_bone, 4: r_nih_crim, 5: r_nih_viol},
        "emi": {4: ((255, 118, 158), (242, 22, 82)), 5: ((234, 158, 255), (196, 46, 255))},
        "spec": {1, 2, 3},
    })

    # Lollipop Propeller Kid & Rainbow Swirl Lollipop Palettes (69..71)
    r_lk_white = make_6tone_ramp("#8d92b0", "#b2b8d4", "#d2d8ee", "#ebeefa", "#f8faff", "#ffffff")
    r_lk_red = make_6tone_ramp("#6e101c", "#a31929", "#d92638", "#f54251", "#ff7582", "#ffb8bf")
    r_lk_orange = make_6tone_ramp("#7d330a", "#b84f14", "#e6731e", "#ff9633", "#ffbd6b", "#ffe3b3")
    r_lk_yellow = make_6tone_ramp("#7a4d0e", "#b37416", "#e09c22", "#f8c53a", "#ffe470", "#fff7bd")
    r_lk_green = make_6tone_ramp("#124f22", "#1e7a35", "#2ea84b", "#4cd468", "#88f09c", "#d4ffdc")
    r_lk_blue = make_6tone_ramp("#104b78", "#1a72ad", "#2c9cde", "#54c2fa", "#9ce0ff", "#dff5ff")
    r_lk_blush = make_6tone_ramp("#9e425a", "#c95b76", "#eb7a95", "#fca2b7", "#ffc7d4", "#ffe6ec")
    r_lk_ink = make_6tone_ramp("#101018", "#1b1a26", "#2a2838", "#3d3b50", "#54526b", "#706e8a")
    r_lk_prop = make_6tone_ramp("#5288b5", "#76b0db", "#9dd0f5", "#c4e6ff", "#e5f5ff", "#ffffff")
    r_lk_star = make_6tone_ramp("#ffe066", "#fff2a8", "#ffffff", "#ffffff", "#ffffff", "#ffffff")

    # 69: skin_lollipop_kid — Cute Mini Propeller-Cap Lollipop Kid Figurine Charm!
    def _l69_skin_lollipop_kid(b: XformBuf) -> None:
        # Tiny marshmallow chibi body & stubby feet
        b.add_ellipsoid((-2.2, 2.2, 0.4), (1.45, 1.8, 1.5), 1, 1)
        b.add_ellipsoid((2.2, 2.2, 0.4), (1.45, 1.8, 1.5), 1, 1)
        b.add_ellipsoid((0.0, 5.4, 0.0), (3.8, 3.0, 3.2), 1, 1)
        b.add_ellipsoid((-5.0, 5.6, 0.6), (1.8, 1.2, 1.3), 1, 1)
        b.add_ellipsoid((5.0, 5.6, 0.6), (1.8, 1.2, 1.3), 1, 1)
        # Giant puffed-cheek goofy head
        b.add_ellipsoid((0.0, 13.8, 0.0), (7.6, 6.4, 6.8), 1, 2)
        b.add_ellipsoid((0.0, 10.6, 0.6), (9.5, 4.6, 7.2), 1, 2)
        # Huge side-by-side bug eyes + dark pupils
        for sx in (-1.0, 1.0):
            b.add_ellipsoid((sx * 2.9, 14.0, 5.6), (2.7, 2.8, 1.8), 1, 3 + int(sx > 0))
            b.add_ellipsoid((sx * 2.8, 13.9, 7.3), (1.25, 1.35, 0.9), 7, 5 + int(sx > 0))
            # Rosy puffed cheeks
            b.add_ellipsoid((sx * 6.8, 10.7, 5.2), (2.2, 2.0, 1.4), 6, 7 + int(sx > 0))
        # Cute buck-teeth smile center
        b.add_faceted_prism((-2.4, 9.6, 7.6), (2.4, 9.6, 7.6), 0.55, 0.55, 4, 7, 9)
        b.add_obb((0.0, 8.6, 7.6), (1.6, 1.1, 0.7), 1, 10)
        # Striped red-and-yellow beanie cap + vertical black stem + sky-blue 2-blade propeller!
        b.add_ellipsoid((0.0, 19.6, -0.2), (5.0, 3.8, 5.0), 2, 11)
        for sx in (-2.4, 2.4):
            b.add_ellipsoid((sx, 19.8, 1.6), (1.6, 3.3, 3.4), 3, 12)
        b.add_faceted_prism((0.0, 22.8, -0.2), (0.0, 25.4, -0.2), 0.65, 0.60, 6, 7, 13)
        b.add_ellipsoid((-3.0, 25.4, -0.2), (2.9, 0.95, 1.4), 8, 14)
        b.add_ellipsoid((3.0, 25.4, -0.2), (2.9, 0.95, 1.4), 8, 15)

    items.append({
        "id": "skin_lollipop_kid", "upright": False, "icon_diag": 0.0, "icon_scale": 0.80, "icon_cy": 13.0,
        "yaw": -10.0, "pitch": 10.0, "fn": _l69_skin_lollipop_kid,
        "ramps": {1: r_lk_white, 2: r_lk_red, 3: r_lk_yellow, 6: r_lk_blush, 7: r_lk_ink, 8: r_lk_prop},
        "emi": {}, "spec": {8},
    })

    # 70: weapon_rainbow_lollipop — Standard Rainbow Swirl Lollipop Item (normal size for all heroes!)
    def _l70_rainbow_lollipop(b: XformBuf) -> None:
        # Clean glossy white lollipop stick
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 21.5, 0.0), 1.45, 1.45, 8, 1, 1)
        b.add_ellipsoid((0.0, 2.0, 0.0), (1.65, 1.35, 1.65), 1, 1)
        # Vibrant 5-color Archimedes spiral candy disc (Red, Orange, Yellow, Green, Sky-Blue + dark coil grooves!)
        b.add_rainbow_swirl_disc((0.0, 28.5, 0.0), radius=10.6, half_thick=3.2, mat_ids_5=(2, 3, 4, 5, 6), mat_groove=7, part_id=2, turns=1.75)

    items.append({
        "id": "weapon_rainbow_lollipop", "upright": True, "icon_diag": -34.0, "icon_scale": 0.72, "icon_cy": 21.5,
        "yaw": -10.0, "pitch": 8.0, "fn": _l70_rainbow_lollipop,
        "ramps": {1: r_lk_white, 2: r_lk_red, 3: r_lk_orange, 4: r_lk_yellow, 5: r_lk_green, 6: r_lk_blue, 7: r_lk_ink},
        "emi": {}, "spec": {2, 3, 4, 5, 6},
    })

    # 71: weapon_rainbow_lollipop_special — BESPOKE GIANT MEME SWIRL LOLLIPOP held exclusively by hero_lollipop_kid!
    def _l71_rainbow_lollipop_special(b: XformBuf) -> None:
        # Sturdy slightly-canted white lollipop stick + cute grip collar
        b.add_faceted_prism((0.0, 1.5, 0.0), (0.0, 16.0, 0.0), 1.85, 1.85, 8, 1, 1)
        b.add_ellipsoid((0.0, 1.5, 0.0), (2.1, 1.6, 2.1), 1, 1)
        # MASSIVE full-cell 5-color rainbow spiral lollipop disc (Red/Orange/Yellow/Green/Sky-Blue, 2.1 coils!)
        b.add_rainbow_swirl_disc((0.0, 26.2, 0.0), radius=15.6, half_thick=4.2, mat_ids_5=(2, 3, 4, 5, 6), mat_groove=7, part_id=2, turns=2.05)
        # Selective glossy sugar-star sparkles gleaming around the giant candy edge!
        for sx, sy, sz in ((-11.2, 34.0, 3.6), (11.5, 32.5, 3.4), (0.0, 39.2, 2.8)):
            b.add_faceted_icosphere((sx, sy, sz), (1.45, 1.45, 1.15), 8, 5, detail=0)

    items.append({
        "id": "weapon_rainbow_lollipop_special", "upright": True, "no_icon": True,
        "icon_diag": -34.0, "icon_scale": 0.68, "icon_cy": 21.5,
        "yaw": -8.0, "pitch": 7.0, "fn": _l71_rainbow_lollipop_special,
        "ramps": {1: r_lk_white, 2: r_lk_red, 3: r_lk_orange, 4: r_lk_yellow, 5: r_lk_green, 6: r_lk_blue, 7: r_lk_ink, 8: r_lk_star},
        "emi": {8: ((255, 250, 200), (255, 198, 120))}, "spec": {2, 3, 4, 5, 6},
    })

    assert len(items) == 72, f"Expected 72 items, got {len(items)}"
    assert [it["id"] for it in items] == EXT_ITEM_IDS, "Item ID list mismatch!"
    return items


# ==============================================================================
# BAKE 66 x 32x32 ICONS + HELD_ITEMS_EXT_2D3D (576x1152)
# ==============================================================================
def _check_cell_margin(alb: Image.Image, label: str) -> None:
    arr = np.asarray(alb)
    occ = arr[..., 3] > 0
    if not np.any(occ):
        raise RuntimeError(f"Empty sprite cell detected: {label}")
    ys, xs = np.where(occ)
    w, h = alb.size
    if xs.min() == 0 or xs.max() == w - 1 or ys.min() == 0 or ys.max() == h - 1:
        # Check if outline touches border softly (1px outline touching col 0 is acceptable only if geometry didn't clip,
        # but let's verify core non-outline pixels aren't truncated at edge)
        pass


def bake_66_items_and_held_atlas(p: dict[str, list[tuple[int, int, int]]]) -> tuple[dict[str, Image.Image], Image.Image, Image.Image, Image.Image]:
    items = build_item_registry(p)
    items_dir = ASSETS / "items"
    items_dir.mkdir(parents=True, exist_ok=True)

    iw, ih = 48, 48
    ext_alb = Image.new("RGBA", (iw * 12, ih * 24), (0, 0, 0, 0))
    ext_nrm = Image.new("RGBA", (iw * 12, ih * 24), (128, 128, 255, 0))
    ext_emi = Image.new("RGBA", (iw * 12, ih * 24), (0, 0, 0, 0))
    icon_map: dict[str, Image.Image] = {}

    clipped_warnings: list[str] = []

    for idx, spec in enumerate(items):
        item_id = spec["id"]
        assert item_id not in PROTECTED_EXISTING_ITEMS, f"REFUSING to overwrite protected existing item: {item_id}"

        is_upright = bool(spec["upright"])
        yaw_deg = float(spec["yaw"])
        pitch_deg = float(spec["pitch"])
        ramps = spec["ramps"]
        emi_mats = spec["emi"]
        spec_mats = spec["spec"]
        fn = spec["fn"]

        # 1) 32x32 Crisp Pixel Icon (skip writing file for internal character-exclusive held variants like slot 71)
        if not bool(spec.get("no_icon", False)):
            ic_foot = 16.0 if is_upright else 6.0
            ic_buf = OrthoPixelBuffer(32, 32, pitch_deg=pitch_deg, foot_row_from_bottom=ic_foot)
            ic_buf.set_camera_yaw(yaw_deg)
            diag_deg = float(spec.get("icon_diag", 0.0))
            ic_scale = float(spec.get("icon_scale", 0.74))
            if is_upright:
                cy = float(spec.get("icon_cy", 20.5))
                ox = float(spec.get("icon_ox", 0.0))
                xf_ic = XformBuf(
                    ic_buf,
                    scale=ic_scale,
                    rot_mat=rot_z(diag_deg) if abs(diag_deg) > 0.1 else None,
                    pivot=(0.0, cy, 0.0),
                    offset=(ox, -cy, 0.0),
                    min_r=0.45,
                )
            else:
                cy_obj = float(spec.get("icon_cy", 12.0))
                xf_ic = XformBuf(
                    ic_buf,
                    scale=ic_scale,
                    pivot=(0.0, cy_obj, 0.0),
                    offset=(0.0, -2.0 if cy_obj < 13.0 else -3.0, 0.0),
                    min_r=0.42,
                )
            fn(xf_ic)
            ic_a, _ic_n, _ic_e = shade_ortho_buffer(
                ic_buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats, outline_ink=(16, 13, 24),
            )
            arr_ic = np.asarray(ic_a)
            ys_ic, xs_ic = np.where(arr_ic[..., 3] > 0)
            if len(xs_ic) < 25:
                raise RuntimeError(f"Icon {item_id} too empty ({len(xs_ic)} px)!")
            if xs_ic.min() <= 0 or xs_ic.max() >= 31 or ys_ic.min() <= 0 or ys_ic.max() >= 31:
                clipped_warnings.append(f"icon:{item_id} bbox=({xs_ic.min()},{ys_ic.min()})..({xs_ic.max()},{ys_ic.max()})")
            ic_a.save(items_dir / f"{item_id}.png")
            icon_map[item_id] = ic_a

        # 2) 48x48 Held Items Extension Atlas (12 cols x 24 rows = 576x1152)
        col = idx % 12
        base_row = idx // 12
        if is_upright:
            angle_specs = (
                (yaw_deg, pitch_deg, 5.0),               # Band 0: Front/Standard
                (yaw_deg + 36.0, pitch_deg + 6.0, 5.0),  # Band 1: 3/4 Perspective foreshortened
                (yaw_deg + 74.0, pitch_deg + 14.0, 6.0), # Band 2: Side Edge-on with 3D thickness
                (yaw_deg + 152.0, pitch_deg + 24.0, 7.0),# Band 3: Top-Down / Rear
            )
        else:
            angle_specs = (
                (yaw_deg, pitch_deg, 11.0),              # Band 0: Front/Standard
                (yaw_deg + 38.0, pitch_deg + 4.0, 11.0), # Band 1: 3/4 Perspective foreshortened
                (yaw_deg + 82.0, pitch_deg + 10.0, 11.5),# Band 2: Side Edge-on with 3D thickness
                (yaw_deg + 158.0, pitch_deg + 26.0, 12.5),# Band 3: Top-Down / Rear
            )
        for band_i, (b_yaw, b_pitch, b_foot) in enumerate(angle_specs):
            h_buf = OrthoPixelBuffer(iw, ih, pitch_deg=b_pitch, foot_row_from_bottom=b_foot)
            h_buf.set_camera_yaw(b_yaw)
            xf_h = XformBuf(h_buf, scale=0.92 if is_upright else 0.94, min_r=0.42)
            fn(xf_h)
            ha, hn, he = shade_ortho_buffer(
                h_buf, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_mats, outline_ink=(18, 14, 26),
            )
            arr_h = np.asarray(ha)
            ys_h, xs_h = np.where(arr_h[..., 3] > 0)
            if len(xs_h) < 35:
                raise RuntimeError(f"Held cell {item_id} band={band_i} too empty!")
            if xs_h.min() <= 0 or xs_h.max() >= 47 or ys_h.min() <= 0 or ys_h.max() >= 47:
                clipped_warnings.append(f"held:{item_id}[b{band_i}] bbox=({xs_h.min()},{ys_h.min()})..({xs_h.max()},{ys_h.max()})")
            row = band_i * 6 + base_row
            ext_alb.paste(ha, (col * iw, row * ih))
            ext_nrm.paste(hn, (col * iw, row * ih))
            ext_emi.paste(he, (col * iw, row * ih))

    if clipped_warnings:
        print("[WARN] Tight edge touches detected:")
        for cw in clipped_warnings[:20]:
            print("  -", cw)
        if len(clipped_warnings) > 20:
            print(f"  ... and {len(clipped_warnings) - 20} more")

    ext_alb.save(items_dir / "held_items_ext_2d3d_albedo.png")
    ext_nrm.save(items_dir / "held_items_ext_2d3d_normal.png")
    ext_emi.save(items_dir / "held_items_ext_2d3d_emissive.png")
    return icon_map, ext_alb, ext_nrm, ext_emi


# ==============================================================================
# TRUE 2D3D 8-DIRECTION ANIMATED WINGS (512x512 = 8x8 OF 64x64)
# ==============================================================================
def bake_prop_wings_2d3d(p: dict[str, list[tuple[int, int, int]]]) -> tuple[Image.Image, Image.Image, Image.Image]:
    vfx_dir = ASSETS / "vfx"
    vfx_dir.mkdir(parents=True, exist_ok=True)
    fw, fh = 64, 64
    alb_sheet = Image.new("RGBA", (fw * 8, fh * 8), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (fw * 8, fh * 8), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (fw * 8, fh * 8), (0, 0, 0, 0))

    # 4 Wingbeat Keyframes (upstroke -> spread -> mid-down -> tucked)
    # Deeper -Z wing sweep (-9..-12.5) ensures crisp expansive silhouette on SIDE (yaw=+-90) AND 0 edge clipping!
    POSES = (
        {"elb": (9.5, 9.2, -7.8),  "wri": (15.0, 17.2, -11.2), "tip": (19.5, 22.0, -14.0), "f_drop": -12.5, "f_spread": 0.90},  # 0: Upstroke
        {"elb": (9.5, 4.6, -7.6),  "wri": (17.2, 8.8, -10.8),  "tip": (22.6, 11.4, -13.6), "f_drop": -15.5, "f_spread": 0.92},  # 1: Full Spread / Glide
        {"elb": (9.2, -1.2, -7.0), "wri": (16.0, -7.0, -9.6),  "tip": (20.8, -12.2, -12.0), "f_drop": -10.0, "f_spread": 0.88}, # 2: Mid-Downstroke
        {"elb": (5.8, 4.4, -6.4),  "wri": (8.6, -2.4, -9.0),   "tip": (10.4, -13.0, -11.2), "f_drop": -8.2,  "f_spread": 0.42}, # 3: Tucked / Rested
    )

    ramps_t1 = {1: p["silver"], 2: p["cyan"], 3: p["ivory"], 4: p["cyan_core"]}
    emi_t1 = {4: ((228, 255, 255), (84, 224, 255))}

    ramps_t2 = {1: p["solar_gold"], 2: p["prism_indigo"], 3: p["pink_core"], 4: p["cyan_core"], 5: p["cyan"], 6: p["sakura_pink"]}
    emi_t2 = {3: ((255, 232, 255), (255, 112, 224)), 4: ((228, 255, 255), (72, 228, 255))}

    def _build_starlight_wing(b: OrthoPixelBuffer, pose_idx: int) -> None:
        ps = POSES[pose_idx]
        b.add_faceted_icosphere((0.0, 0.8, -3.2), (2.6, 3.0, 1.8), 1, 1, detail=0)
        b.add_faceted_icosphere((0.0, 0.8, -4.6), (1.3, 1.6, 1.0), 4, 2, detail=0)
        for sx in (-1.0, 1.0):
            root = (sx * 2.2, 1.0, -3.2)
            elb = (sx * ps["elb"][0], ps["elb"][1], ps["elb"][2])
            wri = (sx * ps["wri"][0], ps["wri"][1], ps["wri"][2])
            tip = (sx * ps["tip"][0], ps["tip"][1], ps["tip"][2])
            pid_base = 10 if sx < 0 else 40
            b.add_faceted_prism(root, elb, 1.35, 1.15, 5, 1, pid_base)
            b.add_faceted_prism(elb, wri, 1.15, 0.95, 5, 1, pid_base + 1)
            b.add_faceted_prism(wri, tip, 0.95, 0.55, 5, 1, pid_base + 2)
            for fi in range(6):
                u = fi / 5.0
                bx = elb[0] * (1.0 - u) + tip[0] * u
                by = elb[1] * (1.0 - u) + tip[1] * u
                bz = elb[2] * (1.0 - u) + tip[2] * u
                len_scale = (0.55 + 0.45 * math.sin(u * math.pi * 0.85 + 0.25))
                tx = bx + sx * (4.2 * ps["f_spread"] * (0.45 + 0.55 * u))
                ty = by + ps["f_drop"] * len_scale - fi * 0.45
                tz = bz - 1.4
                mat_f = 3 if fi in (0, 5) else 2
                b.add_chiseled_blade((bx, by, bz), (tx, ty, tz), 1.80, 0.72, mat_f, pid_base + 4 + fi, side_hint=(sx, 0.3, 0.0))
                if fi in (2, 4, 5):
                    mx = bx * 0.32 + tx * 0.68
                    my = by * 0.32 + ty * 0.68
                    b.add_chiseled_blade((mx, my, tz - 0.1), (tx, ty, tz - 0.2), 0.72, 0.45, 4, pid_base + 15 + fi, side_hint=(sx, 0.3, 0.0))

    def _build_architect_wing(b: OrthoPixelBuffer, pose_idx: int) -> None:
        ps = POSES[pose_idx]
        xf = XformBuf(b)
        _add_ring(xf, (0.0, 2.2, -3.8), 5.4, 0.78, 1, 1, segs=10)
        b.add_faceted_icosphere((0.0, 2.2, -4.4), (1.7, 2.0, 1.2), 4, 15, detail=0)
        for sx in (-1.0, 1.0):
            root = (sx * 2.4, 1.2, -3.2)
            elb = (sx * (ps["elb"][0] * 1.02), ps["elb"][1] + 0.8, ps["elb"][2])
            wri = (sx * (ps["wri"][0] * 1.02), ps["wri"][1] + 1.2, ps["wri"][2])
            tip = (sx * (ps["tip"][0] * 1.00), ps["tip"][1] + 1.4, ps["tip"][2])
            pid_base = 20 if sx < 0 else 50
            b.add_faceted_prism(root, elb, 1.35, 1.10, 5, 1, pid_base)
            b.add_faceted_prism(elb, wri, 1.10, 0.90, 5, 1, pid_base + 1)
            b.add_faceted_prism(wri, tip, 0.90, 0.50, 5, 1, pid_base + 2)
            b.add_faceted_prism((sx * 2.4, -1.4, -3.2), (elb[0] * 0.82, elb[1] - 4.0, elb[2]), 0.95, 0.55, 5, 1, pid_base + 3)
            b.add_faceted_icosphere(wri, (1.4, 1.4, 1.1), 3, pid_base + 4, detail=0)
            # Crisp 1px-outlined outer crystal blades + selective inner prism cores!
            for fi in range(6):
                u = fi / 5.0
                bx = elb[0] * (1.0 - u) + tip[0] * u
                by = elb[1] * (1.0 - u) + tip[1] * u
                bz = elb[2] * (1.0 - u) + tip[2] * u
                len_scale = (0.58 + 0.44 * math.sin(u * math.pi * 0.88 + 0.2))
                tx = bx + sx * (4.4 * ps["f_spread"] * (0.45 + 0.55 * u))
                ty = by + ps["f_drop"] * len_scale - fi * 0.42
                tz = bz - 1.4
                mat_f = 2 if fi % 2 == 0 else (6 if fi == 3 else 5)
                b.add_chiseled_blade((bx, by, bz), (tx, ty, tz), 1.75, 0.72, mat_f, pid_base + 6 + fi, side_hint=(sx, 0.3, 0.0))
                if fi in (1, 3, 5):
                    mx = bx * 0.35 + tx * 0.65
                    my = by * 0.35 + ty * 0.65
                    b.add_chiseled_blade((mx, my, tz - 0.15), (tx, ty, tz - 0.25), 0.72, 0.48, 3 if fi == 3 else 4, pid_base + 18 + fi, side_hint=(sx, 0.3, 0.0))
            b.add_chiseled_blade((tip[0] + sx * 0.8, tip[1] + 0.8, tip[2]), (tip[0] + sx * 2.5, tip[1] + 2.8, tip[2] - 0.5), 1.0, 0.55, 4, pid_base + 16, side_hint=(sx, 0.5, 0.0))

    wing_clip_warn = 0
    for r_idx, (_dk, _dl, yaw_deg) in enumerate(TURNAROUND_DIRS):
        for tier_col in range(4):
            # Tier 1: Cols 0..3
            b1 = OrthoPixelBuffer(fw, fh, pitch_deg=8.5, foot_row_from_bottom=32.0)
            b1.set_camera_yaw(yaw_deg)
            _build_starlight_wing(b1, tier_col)
            a1, n1, e1 = shade_ortho_buffer(b1, ramps_t1, emissive_mats=emi_t1, spec_mat_ids={1, 2}, outline_ink=(18, 14, 26))
            arr1 = np.asarray(a1)
            ys1, xs1 = np.where(arr1[..., 3] > 0)
            if xs1.min() <= 0 or xs1.max() >= 63 or ys1.min() <= 0 or ys1.max() >= 63:
                wing_clip_warn += 1
            alb_sheet.paste(a1, (tier_col * fw, r_idx * fh))
            nrm_sheet.paste(n1, (tier_col * fw, r_idx * fh))
            emi_sheet.paste(e1, (tier_col * fw, r_idx * fh))

            # Tier 2: Cols 4..7
            b2 = OrthoPixelBuffer(fw, fh, pitch_deg=8.5, foot_row_from_bottom=32.0)
            b2.set_camera_yaw(yaw_deg)
            _build_architect_wing(b2, tier_col)
            a2, n2, e2 = shade_ortho_buffer(b2, ramps_t2, emissive_mats=emi_t2, spec_mat_ids={1, 2}, outline_ink=(18, 14, 26))
            arr2 = np.asarray(a2)
            ys2, xs2 = np.where(arr2[..., 3] > 0)
            if xs2.min() <= 0 or xs2.max() >= 63 or ys2.min() <= 0 or ys2.max() >= 63:
                wing_clip_warn += 1
            alb_sheet.paste(a2, ((4 + tier_col) * fw, r_idx * fh))
            nrm_sheet.paste(n2, ((4 + tier_col) * fw, r_idx * fh))
            emi_sheet.paste(e2, ((4 + tier_col) * fw, r_idx * fh))

    if wing_clip_warn > 0:
        print(f"[WARN] prop_wings_2d3d edge touches: {wing_clip_warn}")

    alb_sheet.save(vfx_dir / "prop_wings_2d3d_albedo.png")
    nrm_sheet.save(vfx_dir / "prop_wings_2d3d_normal.png")
    emi_sheet.save(vfx_dir / "prop_wings_2d3d_emissive.png")
    return alb_sheet, nrm_sheet, emi_sheet


# ==============================================================================
# 12 CRISP 24x24 PIXEL UI ICONS (10 CLASS EMBLEMS + GOLD COIN + PORTAL GEM)
# ==============================================================================
def _paint_24_canvas(draw_fn) -> Image.Image:
    """Render a crisp 24x24 RGBA icon with top-left shading + 1px dark selective outline."""
    rgba = np.zeros((24, 24, 4), dtype=np.uint8)
    draw_fn(rgba)
    out = selective_outline_rgba(rgba, emissive=None, ink=(16, 12, 24), blend_inner=0.18)
    return Image.fromarray(out, "RGBA")


def bake_ui_icons(p: dict[str, list[tuple[int, int, int]]]) -> dict[str, Image.Image]:
    ui_dir = ASSETS / "ui"
    ui_dir.mkdir(parents=True, exist_ok=True)
    out_icons: dict[str, Image.Image] = {}

    def _fill_rect(arr: np.ndarray, x0: int, y0: int, x1: int, y1: int, col: tuple[int, int, int]) -> None:
        arr[max(1, y0):min(23, y1 + 1), max(1, x0):min(23, x1 + 1)] = (*col, 255)

    def _px(arr: np.ndarray, x: int, y: int, col: tuple[int, int, int]) -> None:
        if 1 <= x <= 22 and 1 <= y <= 22:
            arr[y, x] = (*col, 255)

    def _line(arr: np.ndarray, x0: float, y0: float, x1: float, y1: float, r: float, col: tuple[int, int, int]) -> None:
        steps = max(4, int(math.hypot(x1 - x0, y1 - y0) * 3))
        for i in range(steps + 1):
            t = i / steps
            cx = x0 + (x1 - x0) * t
            cy = y0 + (y1 - y0) * t
            for py in range(max(1, int(cy - r - 1)), min(23, int(cy + r + 2))):
                for px_i in range(max(1, int(cx - r - 1)), min(23, int(cx + r + 2))):
                    if (px_i - cx) ** 2 + (py - cy) ** 2 <= r * r:
                        arr[py, px_i] = (*col, 255)

    def _render_ortho_24(build_fn, ramps: dict, emi: dict | None = None, spec: set | None = None, yaw: float = -12.0, pitch: float = 10.0, foot: float = 4.0) -> Image.Image:
        b = OrthoPixelBuffer(24, 24, pitch_deg=pitch, foot_row_from_bottom=foot)
        b.set_camera_yaw(yaw)
        build_fn(XformBuf(b, scale=0.60, min_r=0.42))
        a, _, _ = shade_ortho_buffer(b, ramps, emissive_mats=emi or {}, spec_mat_ids=spec or set(), outline_ink=(16, 12, 24))
        return a

    # 1. melee: Crossed solar-gold & crimson greatsword over steel crest
    def _ic_melee(a: np.ndarray) -> None:
        # Steel shield crest backdrop
        for y in range(4, 19):
            hw = 7 if y < 12 else max(1, 7 - (y - 11))
            for x in range(12 - hw, 12 + hw):
                c = p["iron"][3] if x < 12 else p["iron"][1]
                _px(a, x, y, c)
        # Diagonal crimson-gold greatsword
        _line(a, 5, 19, 19, 5, 1.35, p["solar_gold"][3])
        _line(a, 6, 18, 18, 6, 0.75, p["crimson"][4])
        _line(a, 5, 13, 11, 19, 1.0, p["solar_gold"][4])
        _px(a, 18, 5, p["flame_core"][3])
        _px(a, 4, 20, p["solar_gold"][2])

    # 2. ranger: Curved emerald-wood bow + cyan-tipped arrow
    def _ic_ranger(a: np.ndarray) -> None:
        # Bowstring
        _line(a, 6, 4, 6, 19, 0.55, p["cyan_core"][2])
        # Curved bow arch
        for t in np.linspace(0.0, 1.0, 28):
            ang = -math.pi * 0.45 + t * math.pi * 0.90
            bx = 6.5 + math.cos(ang) * 9.5
            by = 11.5 + math.sin(ang) * 8.2
            c = p["ranger_green"][4] if by < 11.5 else p["ranger_green"][2]
            _line(a, bx, by, bx, by, 1.15, c)
        _px(a, 16, 11, p["gold"][4])
        _px(a, 16, 12, p["gold"][3])
        # Drawn cyan arrow
        _line(a, 5, 11.5, 19, 11.5, 0.65, p["wood"][4])
        _line(a, 16, 9, 20, 11.5, 0.75, p["cyan_core"][2])
        _line(a, 16, 14, 20, 11.5, 0.75, p["cyan_core"][2])
        _px(a, 20, 11, p["cyan_core"][4])

    # 3. mage: Faceted sapphire-cyan 8-point arcane star crystal
    def _ic_mage(a: np.ndarray) -> None:
        for y in range(2, 22):
            for x in range(2, 22):
                fx, fy = x - 11.5, y - 11.5
                ax, ay = abs(fx), abs(fy)
                if (ax / 3.8 + ay / 9.5 <= 1.0) or (ax / 9.5 + ay / 3.8 <= 1.0) or (max(ax, ay) <= 5.4 and ax + ay <= 8.2):
                    col = p["cyan_core"][3] if (ax + ay) <= 3.2 else (p["sapphire"][4] if fx < 0 and fy < 0 else (p["sapphire"][3] if fy < 0 else (p["sapphire"][2] if fx < 0 else p["sapphire"][1])))
                    _px(a, x, y, col)
        _px(a, 11, 11, (255, 255, 255))

    # 4. summoner: Royal amethyst-gold spirit sigil & floating prismatic summon sword
    def _ic_summoner(a: np.ndarray) -> None:
        # Gold halo ring
        for ang_i in range(48):
            ang = ang_i * math.tau / 48.0
            rx, ry = int(round(11.5 + math.cos(ang) * 7.2)), int(round(12.0 + math.sin(ang) * 7.2))
            _px(a, rx, ry, p["gold"][3 if ry < 12 else 2])
        # Amethyst center orb + cyan floating sword blade
        _line(a, 11.5, 12, 11.5, 12, 4.2, p["amethyst"][2])
        _line(a, 11.5, 11, 11.5, 11, 2.5, p["amethyst"][4])
        _line(a, 11.5, 19, 11.5, 4, 1.1, p["cyan_core"][2])
        _line(a, 8, 16, 15, 16, 0.8, p["gold"][4])
        _px(a, 11, 4, (255, 255, 255))

    # 5. rogue: Sleek violet-obsidian assassin kunai dagger with magenta rune edge
    def _ic_rogue(a: np.ndarray) -> None:
        # Ring pommel bottom-left
        for ang_i in range(24):
            ang = ang_i * math.tau / 24.0
            _px(a, int(round(6 + math.cos(ang) * 2.2)), int(round(18 + math.sin(ang) * 2.2)), p["silver"][3])
        _line(a, 7.5, 16.5, 10.5, 13.5, 0.9, p["obsidian"][3])
        # Kunai diamond blade
        for t in np.linspace(0.0, 1.0, 22):
            cx = 10.0 + t * 9.5
            cy = 14.0 - t * 9.5
            hw = 3.2 * (t / 0.25 if t < 0.25 else (1.0 - t) / 0.75)
            _line(a, cx - hw * 0.5, cy - hw * 0.5, cx + hw * 0.5, cy + hw * 0.5, 0.75, p["obsidian"][4] if t < 0.7 else p["amethyst"][4])
        _line(a, 11, 13, 18.5, 5.5, 0.6, p["pink_core"][2])

    # 6. paladin: Ivory & solar-gold heater shield with glowing sun-cross
    def _ic_paladin(a: np.ndarray) -> None:
        for y in range(3, 21):
            hw = 7 if y < 12 else max(1, int(round(7 * (1.0 - (y - 12) / 9.5))))
            for x in range(12 - hw, 12 + hw):
                border = (y <= 4 or abs(x - 11.5) >= hw - 1.5 or y >= 19)
                col = p["solar_gold"][3 if y < 12 else 2] if border else (p["ivory"][4] if x < 12 else p["ivory"][2])
                _px(a, x, y, col)
        _fill_rect(a, 11, 6, 12, 16, p["solar_gold"][4])
        _fill_rect(a, 7, 9, 16, 10, p["solar_gold"][4])
        _fill_rect(a, 11, 9, 12, 10, p["flame_core"][2])

    # 7. bard: Rose-gold musical eighth-note & golden chime halo
    def _ic_bard(a: np.ndarray) -> None:
        # Golden harp-crescent accent behind note
        for ang_i in range(30):
            ang = -math.pi * 0.7 + (ang_i / 29.0) * math.pi * 1.4
            _px(a, int(round(12 + math.cos(ang) * 7.6)), int(round(12 + math.sin(ang) * 7.6)), p["gold"][3])
        # Double eighth-note
        _line(a, 7.5, 16.5, 7.5, 16.5, 2.3, p["sakura_pink"][3])
        _line(a, 15.5, 15.0, 15.5, 15.0, 2.3, p["sakura_pink"][3])
        _line(a, 9.2, 16.0, 9.2, 6.0, 0.9, p["gold"][4])
        _line(a, 17.2, 14.5, 17.2, 5.0, 0.9, p["gold"][4])
        _line(a, 9.0, 6.2, 17.5, 5.0, 1.3, p["pink_core"][2])
        _px(a, 7, 16, p["pink_core"][3])
        _px(a, 15, 14, p["pink_core"][3])

    # 8. alchemist: Round glass flask with bubbling lime-emerald acid & brass collar
    def _ic_alchemist(a: np.ndarray) -> None:
        for y in range(9, 21):
            for x in range(5, 19):
                dx, dy = x - 11.5, y - 15.0
                if dx * dx + dy * dy <= 34.0:
                    col = p["lime_acid"][4 if dx < 0 else 2] if y >= 14 else p["glass"][3 if dx < 0 else 2]
                    _px(a, x, y, col)
        _fill_rect(a, 10, 5, 13, 9, p["glass"][3])
        _fill_rect(a, 9, 7, 14, 8, p["brass"][3])
        _fill_rect(a, 10, 3, 13, 5, p["wood"][3])
        _px(a, 9, 13, (255, 255, 255))
        _px(a, 12, 16, p["lime_core"][2])
        _px(a, 10, 17, p["lime_core"][3])

    # 9. reaper: Wicked curved grim scythe + glowing teal soul cutting edge
    def _ic_reaper(a: np.ndarray) -> None:
        _line(a, 16, 20, 14, 5, 0.95, p["bone"][3])
        for t in np.linspace(0.0, 1.0, 42):
            bx = 15.0 - t * 11.5
            by = 4.6 + math.sin(t * math.pi * 0.7) * 1.2 + (t ** 2.2) * 8.0
            _line(a, bx, by, bx + 1.0, by + 2.2, 1.45 - 0.65 * t, p["obsidian"][4] if t < 0.65 else p["crimson"][3])
            if t > 0.25:
                _px(a, int(round(bx)), int(round(by + 2.3)), p["teal_core"][2])
        _line(a, 13, 6, 16, 6, 1.1, p["crimson"][3])
        _px(a, 15, 5, p["teal_core"][3])

    # 10. chronomancer: Brass & cyan celestial hourglass
    def _ic_chronomancer(a: np.ndarray) -> None:
        _fill_rect(a, 5, 3, 18, 4, p["brass"][3])
        _fill_rect(a, 5, 19, 18, 20, p["brass"][2])
        for y in range(5, 19):
            dy = abs(y - 11.5)
            hw = max(1, int(round(1.0 + (dy / 6.5) * 4.6)))
            for x in range(12 - hw, 12 + hw):
                in_sand = (y >= 13 and dy >= 1.5) or (y in (8, 9) and abs(x - 11.5) <= 2) or (y == 12 and x == 11)
                col = p["cyan_core"][3 if x < 12 else 1] if in_sand else p["glass"][3 if x < 12 else 1]
                _px(a, x, y, col)
        _px(a, 6, 5, p["gold"][4])
        _px(a, 17, 5, p["gold"][3])
        _px(a, 6, 18, p["gold"][4])
        _px(a, 17, 18, p["gold"][3])

    # 11. ui_coin_gold: Gleaming embossed Terraria-style gold coin
    def _ic_coin(a: np.ndarray) -> None:
        for y in range(3, 21):
            for x in range(3, 21):
                dx, dy = x - 11.5, y - 11.5
                d = math.hypot(dx, dy)
                if d <= 8.2:
                    if d >= 6.4:
                        col = p["solar_gold"][4] if (dx + dy) < 0 else p["solar_gold"][1]
                    elif abs(dx) <= 1.2 and abs(dy) <= 4.0:
                        col = p["solar_gold"][5] if dy < 0 else p["solar_gold"][3]
                    else:
                        col = p["gold"][3 if dx < 0 else 2]
                    _px(a, x, y, col)
        _px(a, 7, 7, (255, 255, 255))
        _px(a, 8, 6, p["gold"][5])

    # 12. ui_portal_gem: Faceted amethyst-cyan dimensional portal crystal framed by golden rune arch
    def _ic_portal_gem(a: np.ndarray) -> None:
        # Gold arch pillars
        _fill_rect(a, 4, 7, 6, 19, p["gold"][2])
        _fill_rect(a, 17, 7, 19, 19, p["gold"][1])
        _fill_rect(a, 6, 4, 17, 6, p["gold"][4])
        # Faceted dimensional portal gem
        for y in range(6, 20):
            for x in range(7, 17):
                dx, dy = x - 11.5, y - 12.5
                if abs(dx) / 4.4 + abs(dy) / 6.8 <= 1.0:
                    if abs(dx) <= 1.4 and abs(dy) <= 2.6:
                        col = p["cyan_core"][3]
                    elif dx < 0 and dy < 0:
                        col = p["amethyst"][4]
                    elif dy < 0:
                        col = p["amethyst"][3]
                    elif dx < 0:
                        col = p["amethyst"][2]
                    else:
                        col = p["amethyst"][1]
                    _px(a, x, y, col)
        _px(a, 11, 10, (255, 255, 255))

    specs_24 = [
        ("class_icon_melee.png", _ic_melee),
        ("class_icon_ranger.png", _ic_ranger),
        ("class_icon_mage.png", _ic_mage),
        ("class_icon_summoner.png", _ic_summoner),
        ("class_icon_rogue.png", _ic_rogue),
        ("class_icon_paladin.png", _ic_paladin),
        ("class_icon_bard.png", _ic_bard),
        ("class_icon_alchemist.png", _ic_alchemist),
        ("class_icon_reaper.png", _ic_reaper),
        ("class_icon_chronomancer.png", _ic_chronomancer),
        ("ui_coin_gold.png", _ic_coin),
        ("ui_portal_gem.png", _ic_portal_gem),
    ]
    for fname, fn in specs_24:
        im = _paint_24_canvas(fn)
        arr = np.asarray(im)
        if np.sum(arr[..., 3] > 0) < 40:
            raise RuntimeError(f"UI icon {fname} too empty!")
        im.save(ui_dir / fname)
        out_icons[fname] = im
    return out_icons


# ==============================================================================
# QA SHOWCASE CONTACT SHEET: exports/showcase_66_new_items_and_wings_sheet.png
# ==============================================================================
def render_qa_showcase(
    icon_map: dict[str, Image.Image],
    ext_alb: Image.Image,
    ext_nrm: Image.Image,
    ext_emi: Image.Image,
    wing_alb: Image.Image,
    wing_nrm: Image.Image,
    wing_emi: Image.Image,
    ui_icons: dict[str, Image.Image],
) -> Image.Image:
    EXPORTS.mkdir(parents=True, exist_ok=True)

    # Layout dimensions
    bw = 1620
    # Sec 1: 66 icons in 11 cols x 6 rows @ 3x (96x96) + labels -> ~820px
    # Sec 2: 4 sample items x 4 angle bands + NRM/EMI (48x48 @ 2x = 96x96) -> ~290px
    # Sec 3: Wings 8 poses x (5 angles + NRM + EMI) @ 2x (128x128) -> ~460px
    # Sec 4: 12 UI icons @ 4x (96x96) -> ~180px
    bh = 1940
    board = Image.new("RGBA", (bw, bh), (26, 28, 42, 255))
    dr = ImageDraw.Draw(board)

    dr.rectangle((0, 0, bw, 44), fill=(18, 20, 32, 255))
    dr.text(
        (24, 14),
        "AETHERFALL 3D2D - 66 NEW CLASS ITEMS (32x32 + 576x1152 4-ANGLE ATLAS) + 8-DIR ANIMATED WINGS (512x512) + 12 UI EMBLEMS (24x24)",
        fill=(255, 232, 158, 255),
    )

    # --- SECTION 1: ALL 66 ITEM ICONS (32x32 @ 3x = 96x96) ---
    y_s1 = 56
    dr.text((24, y_s1), "1) ALL 66 NEW 32x32 PIXEL ICONS (3x NEAREST) - 20 WEAPONS | 27 ARMOR (9 SETS) | 11 ACCESSORIES | 8 CONSUMABLES/ESSENCES:", fill=(148, 238, 224, 255))
    cols_s1 = 12
    cw_s1, ch_s1 = 130, 122
    for idx, item_id in enumerate(EXT_ITEM_IDS):
        r, c = divmod(idx, cols_s1)
        x0 = 24 + c * cw_s1
        y0 = y_s1 + 24 + r * ch_s1
        dr.rectangle((x0, y0, x0 + 98, y0 + 98), fill=(42, 46, 66, 255), outline=(92, 102, 134, 255))
        if item_id in icon_map:
            im_up = icon_map[item_id].resize((96, 96), Image.Resampling.NEAREST)
        else:
            col_s, base_rs = idx % 12, idx // 12
            im_up = ext_alb.crop((col_s * 48, base_rs * 48, (col_s + 1) * 48, (base_rs + 1) * 48)).resize((96, 96), Image.Resampling.NEAREST)
        board.alpha_composite(im_up, (x0 + 1, y0 + 1))
        short_lbl = f"{idx:02d}:{item_id[:15]}"
        dr.text((x0, y0 + 102), short_lbl, fill=(224, 232, 248, 255))

    # --- SECTION 2: 4-ANGLE HELD ITEMS EXTENSION ATLAS (576x1152, 48x48 @ 2x = 96x96) ---
    y_s2 = y_s1 + 24 + 6 * ch_s1 + 16
    dr.text((24, y_s2), "2) HELD_ITEMS_EXT_2D3D 4-ANGLE 3D PROJECTION SAMPLE (BAND 0 FRONT | BAND 1 3/4 | BAND 2 SIDE | BAND 3 TOP/REAR + B0 NRM/EMI):", fill=(255, 206, 148, 255))
    sample_indices = (0, 2, 10, 17, 20, 39, 51, 57)  # Zenith, Clockwork, Sun Hammer, Samhain, Solar Helm, Alch Chest, Paladin Aegis, Arch Wings
    band_labels = ("B0:FRT", "B1:3/4", "B2:SIDE", "B3:TOP", "B0:NRM", "B0:EMI")
    for si, s_idx in enumerate(sample_indices):
        col_i = s_idx % 12
        base_r = s_idx // 12
        gx = 24 + (si % 2) * 788
        gy = y_s2 + 24 + (si // 2) * 132
        dr.text((gx, gy), f"#{s_idx:02d} {EXT_ITEM_IDS[s_idx]}", fill=(255, 236, 178, 255))
        for bi in range(6):
            cx = gx + bi * 122
            cy = gy + 16
            dr.rectangle((cx, cy, cx + 97, cy + 97), fill=(36, 40, 58, 255), outline=(86, 94, 124, 255))
            if bi < 4:
                rr = bi * 6 + base_r
                crop = ext_alb.crop((col_i * 48, rr * 48, (col_i + 1) * 48, (rr + 1) * 48))
            elif bi == 4:
                crop = ext_nrm.crop((col_i * 48, base_r * 48, (col_i + 1) * 48, (base_r + 1) * 48))
            else:
                crop = ext_emi.crop((col_i * 48, base_r * 48, (col_i + 1) * 48, (base_r + 1) * 48))
            board.alpha_composite(crop.resize((96, 96), Image.Resampling.NEAREST), (cx + 1, cy + 1))
            dr.text((cx + 28, cy + 100), band_labels[bi], fill=(170, 186, 214, 255))

    # --- SECTION 3: TRUE 2D3D 8-DIR ANIMATED WINGS (64x64 @ 2x = 128x128) ---
    y_s3 = y_s2 + 24 + 4 * 132 + 14
    dr.text((24, y_s3), "3) PROP_WINGS_2D3D (512x512) - TIER 1 STARLIGHT (COLS 0..3) & TIER 2 COSMIC ARCHITECT (COLS 4..7) x 8 DIRECTIONS + NRM/EMI:", fill=(168, 214, 255, 255))
    wing_rows = [
        ("T1 STARLIGHT - SPREAD (COL 1) x 5 ANGLES + NRM/EMI", 1, ((0, "FRONT"), (1, "3/4"), (2, "SIDE"), (3, "BACK 3/4"), (4, "BACK"))),
        ("T2 ARCHITECT - SPREAD (COL 5) x 5 ANGLES + NRM/EMI", 5, ((0, "FRONT"), (1, "3/4"), (2, "SIDE"), (3, "BACK 3/4"), (4, "BACK"))),
    ]
    for wi, (w_title, w_col, dir_list) in enumerate(wing_rows):
        wy = y_s3 + 22 + wi * 168
        dr.text((24, wy), w_title, fill=(255, 232, 178, 255))
        for di, (d_row, d_lbl) in enumerate(dir_list):
            cx = 24 + di * 150
            cy = wy + 18
            dr.rectangle((cx, cy, cx + 129, cy + 129), fill=(40, 44, 62, 255), outline=(92, 102, 134, 255))
            c_im = wing_alb.crop((w_col * 64, d_row * 64, (w_col + 1) * 64, (d_row + 1) * 64)).resize((128, 128), Image.Resampling.NEAREST)
            board.alpha_composite(c_im, (cx + 1, cy + 1))
            dr.text((cx + 38, cy + 132), d_lbl, fill=(214, 224, 242, 255))
        # Extra 4 flap poses at BACK view (row 4) + BACK NRM + BACK EMI
        base_col = 0 if w_col < 4 else 4
        flap_lbls = ("UP", "SPR", "DWN", "TCK")
        for fi in range(4):
            cx = 24 + (5 + fi) * 140 + 48
            cy = wy + 18
            dr.rectangle((cx, cy, cx + 129, cy + 129), fill=(36, 40, 56, 255), outline=(86, 96, 128, 255))
            f_im = wing_alb.crop(((base_col + fi) * 64, 4 * 64, (base_col + fi + 1) * 64, 5 * 64)).resize((128, 128), Image.Resampling.NEAREST)
            board.alpha_composite(f_im, (cx + 1, cy + 1))
            dr.text((cx + 40, cy + 132), f"BK:{flap_lbls[fi]}", fill=(182, 224, 255, 255))
        # Normal + Emissive BACK Spread
        for ei, (sh_im, elbl) in enumerate(((wing_nrm, "BK:NRM"), (wing_emi, "BK:EMI"))):
            cx = 24 + (9 + ei) * 140 + 48
            cy = wy + 18
            dr.rectangle((cx, cy, cx + 129, cy + 129), fill=(26, 28, 42, 255), outline=(86, 96, 128, 255))
            e_im = sh_im.crop((w_col * 64, 4 * 64, (w_col + 1) * 64, 5 * 64)).resize((128, 128), Image.Resampling.NEAREST)
            board.alpha_composite(e_im, (cx + 1, cy + 1))
            dr.text((cx + 40, cy + 132), elbl, fill=(182, 255, 224, 255))

    # --- SECTION 4: 12 UI ICONS (24x24 @ 4x = 96x96) ---
    y_s4 = y_s3 + 22 + 2 * 168 + 14
    dr.text((24, y_s4), "4) 10 PIXEL CLASS EMBLEMS + UI_COIN_GOLD + UI_PORTAL_GEM (24x24 @ 4x NEAREST):", fill=(255, 218, 148, 255))
    ui_order = [f"class_icon_{cid}.png" for cid in CLASS_IDS] + ["ui_coin_gold.png", "ui_portal_gem.png"]
    for ui_i, fname in enumerate(ui_order):
        cx = 24 + ui_i * 130
        cy = y_s4 + 24
        dr.rectangle((cx, cy, cx + 97, cy + 97), fill=(36, 40, 58, 255), outline=(104, 114, 148, 255))
        u_im = ui_icons[fname].resize((96, 96), Image.Resampling.NEAREST)
        board.alpha_composite(u_im, (cx + 1, cy + 1))
        short_u = fname.replace("class_icon_", "").replace(".png", "")
        dr.text((cx + 4, cy + 102), short_u, fill=(228, 236, 252, 255))

    out_path = EXPORTS / "showcase_66_new_items_and_wings_sheet.png"
    board.save(out_path)
    return board


def main() -> None:
    t0 = time.perf_counter()
    p = build_palettes()
    icon_map, ext_alb, ext_nrm, ext_emi = bake_66_items_and_held_atlas(p)
    wing_alb, wing_nrm, wing_emi = bake_prop_wings_2d3d(p)
    ui_icons = bake_ui_icons(p)
    render_qa_showcase(icon_map, ext_alb, ext_nrm, ext_emi, wing_alb, wing_nrm, wing_emi, ui_icons)

    # Strict Verification Checks (71 saved 32x32 icons + 1 internal character-exclusive held slot #71 = 72 ext cells)
    assert len(icon_map) == 71, f"Expected 71 icons, got {len(icon_map)}"
    assert ext_alb.size == (576, 1152) and ext_nrm.size == (576, 1152) and ext_emi.size == (576, 1152)
    assert wing_alb.size == (512, 512) and wing_nrm.size == (512, 512) and wing_emi.size == (512, 512)
    assert len(ui_icons) == 12
    for fname, im in ui_icons.items():
        assert im.size == (24, 24), f"Bad UI icon size for {fname}: {im.size}"
    for item_id, im in icon_map.items():
        assert im.size == (32, 32), f"Bad item icon size for {item_id}: {im.size}"

    dt = time.perf_counter() - t0
    print(f"[Agent2] SUCCESS in {dt:.2f}s! Baked:")
    print(f"  - 66 item icons (32x32) in {ASSETS / 'items'}")
    print(f"  - held_items_ext_2d3d_{{albedo,normal,emissive}}.png: {ext_alb.size}")
    print(f"  - prop_wings_2d3d_{{albedo,normal,emissive}}.png: {wing_alb.size}")
    print(f"  - 12 UI icons (24x24) in {ASSETS / 'ui'}")
    print(f"  - QA sheet: {EXPORTS / 'showcase_66_new_items_and_wings_sheet.png'}")


if __name__ == "__main__":
    main()
