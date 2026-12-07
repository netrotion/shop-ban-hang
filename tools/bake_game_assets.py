"""
Master 8-Direction 2D3D Character, Mob, Boss & 3D World Pixel-PBR Asset Baker
=============================================================================
Produces:
  - assets/characters/hero_wanderer_{albedo,normal,emissive}.png (16x8 of 64x64)
      -> Faithful to reference Hooded Wanderer sheet (parted chestnut bell-bob, expressive RPG eyes,
         purple hooded tunic + rear hood pouch, belt + gold buckle, grey trousers, cuffed boots,
         un-outlined glowing cyan '+' rune cross-dagger!)
  - assets/characters/hero_vanguard_{albedo,normal,emissive}.png (16x8 of 64x64)
  - assets/creatures/mob_slime_{albedo,normal,emissive}.png (16x24 of 64x64 — 8 Yaw x 3 Pitch)
  - assets/creatures/mob_raider_{albedo,normal,emissive}.png (16x24 of 64x64 — 8 Yaw x 3 Pitch)
  - assets/creatures/mob_golem_{albedo,normal,emissive}.png (16x24 of 64x64 — 8 Yaw x 3 Pitch)
  - assets/creatures/boss_malakor_{albedo,normal,emissive}.png (20x24 of 128x128 — 8 Yaw x 3 Pitch)
  - assets/tiles/{flagstone,ashlar,grass_meadow,cliff_rock,obsidian_rift,wood_deck}_{albedo,normal}.png
  - assets/tiles/{foliage_canopy,foliage_blossom,contact_shadow}.png
  - assets/items/*.png (32x32 crisp pixel icons) & assets/audio/*.wav (SFX + BGM)
  - exports/turnaround_hero_wanderer.png & exports/turnaround_mobs_and_boss.png (Visual QA Boards!)
"""

from __future__ import annotations

import math
import os
import random
import sys
import time
from dataclasses import dataclass, field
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
    WavSynth,
    height_to_normal,
    hex_rgb,
    make_6tone_ramp,
    render_8dir_turnaround_board,
    render_multipitch_turnaround_board,
    rot_x,
    rot_y,
    rot_z,
    selective_outline_rgba,
    shade_ortho_buffer,
)

ASSETS = ROOT / "assets"
EXPORTS = ROOT / "exports"

# Material IDs
MAT_SKIN = 1
MAT_HAIR = 2
MAT_TUNIC = 3
MAT_HOOD = 4
MAT_BELT = 5
MAT_BUCKLE = 6
MAT_PANTS = 7
MAT_BOOTS = 8
MAT_BOOT_CUFF = 9
MAT_WEAPON_HILT = 10
MAT_WEAPON_EMI = 11
MAT_TRIM = 12
MAT_ACCENT_EMI = 13


@dataclass
class HeroConfig:
    char_id: str
    archetype: str = "sky_ranger"  # "sky_ranger" (Original Kaelen) | "dragon_valkyrie" (Original Vanguard)
    eye_rgb: tuple[int, int, int] = (232, 168, 42)
    glow_eye_rgb: tuple[int, int, int] | None = None
    outline_ink: tuple[int, int, int] = (18, 15, 26)
    emi_core: tuple[int, int, int] = (242, 254, 255)
    emi_glow: tuple[int, int, int] = (72, 218, 255)
    accent_core: tuple[int, int, int] = (232, 254, 255)
    accent_glow: tuple[int, int, int] = (68, 224, 255)
    ramps: dict[int, list[tuple[int, int, int]]] = field(default_factory=dict)


def preset_hero_wanderer() -> HeroConfig:
    """100% Original Playable Hero: Kaelen — Aether Sky-Ranger (Spiky Silver-Ash Hair, Teal Coat, Ember Scarf, Cyan Aether Blade)."""
    return HeroConfig(
        char_id="hero_wanderer",
        archetype="sky_ranger",
        eye_rgb=(36, 26, 22),
        glow_eye_rgb=None,
        outline_ink=(16, 15, 24),
        emi_core=(242, 255, 255),
        emi_glow=(68, 222, 255),
        accent_core=(230, 255, 255),
        accent_glow=(60, 224, 255),
        ramps={
            MAT_SKIN: make_6tone_ramp("#7d4c3b", "#ad6e52", "#d69672", "#ebb38d", "#f5c8a6", "#f5c8a6"),
            MAT_HAIR: make_6tone_ramp("#313a54", "#515e82", "#7e8eb5", "#b5c5e3", "#e6f0ff", "#ffffff"),        # Spiky silver-ash hair!
            MAT_TUNIC: make_6tone_ramp("#0d1e2b", "#16354a", "#225470", "#357999", "#59a7c7", "#8ad1eb"),       # Astral deep-teal coat
            MAT_HOOD: make_6tone_ramp("#142840", "#1f4266", "#2e6291", "#4788bd", "#75b5e3", "#b0dcfa"),        # Cobalt headband / collar
            MAT_BELT: make_6tone_ramp("#2e1810", "#4f2a1a", "#784128", "#a15c3b", "#c47d56", "#c47d56"),        # Warm leather baldric
            MAT_BUCKLE: make_6tone_ramp("#6e4616", "#a86e22", "#db9d35", "#f7cc5c", "#fff2a8", "#ffffff"),      # Bronze-gold pauldron & buckle
            MAT_PANTS: make_6tone_ramp("#1b1f2e", "#2b3247", "#3f4966", "#596587", "#7986ab", "#7986ab"),       # Slate ranger breeches
            MAT_BOOTS: make_6tone_ramp("#291712", "#47291e", "#6b3f2d", "#8f5840", "#b37557", "#d49a79"),       # Beveled leather boots
            MAT_BOOT_CUFF: make_6tone_ramp("#3b4354", "#5a667d", "#8291ad", "#aebdd9", "#dbe6fa", "#ffffff"),   # Steel boot cuffs
            MAT_WEAPON_HILT: make_6tone_ramp("#664316", "#9e6b24", "#d69b3a", "#f7ce63", "#fff4b8", "#ffffff"),
            MAT_WEAPON_EMI: make_6tone_ramp("#38a8eb", "#66dcff", "#b8f6ff", "#ebffff", "#ffffff", "#ffffff"),
            MAT_TRIM: make_6tone_ramp("#611714", "#9c261c", "#d43d26", "#f56838", "#ff9e5e", "#ffd399"),        # Ember-orange adventurer scarf!
            MAT_ACCENT_EMI: make_6tone_ramp("#38b8eb", "#70e8ff", "#c7fbff", "#f2ffff", "#ffffff", "#ffffff"),  # Forehead crystal gem
        },
    )


def preset_hero_vanguard() -> HeroConfig:
    """100% Original Upgraded Hero: Dragonblood Valkyrie-Knight (Winged Obsidian-Silver Helm, Crimson Dragonscale Plate, Pleated War-Cape, Bloodmoon Greatsword)."""
    return HeroConfig(
        char_id="hero_vanguard",
        archetype="dragon_valkyrie",
        eye_rgb=(255, 214, 128),
        glow_eye_rgb=(255, 118, 68),
        outline_ink=(18, 11, 18),
        emi_core=(255, 246, 214),
        emi_glow=(255, 76, 86),
        accent_core=(255, 242, 190),
        accent_glow=(255, 146, 56),
        ramps={
            MAT_SKIN: make_6tone_ramp("#7d4c3b", "#ad6e52", "#d69672", "#ebb38d", "#f5c8a6", "#f5c8a6"),
            MAT_HAIR: make_6tone_ramp("#59101d", "#941b2f", "#cf2d43", "#f7595e", "#ff9c78", "#ffe6b8"),        # Blazing dragon plume
            MAT_TUNIC: make_6tone_ramp("#3d0d19", "#691628", "#9c2238", "#cc354c", "#ed5c6d", "#ff949e"),       # Dragonscale crimson plate/cape
            MAT_HOOD: make_6tone_ramp("#1f2433", "#343d54", "#505d7d", "#7485ad", "#a4b6db", "#dce8ff"),        # Obsidian-silver knight steel
            MAT_BELT: make_6tone_ramp("#291714", "#472720", "#6b3c2f", "#8f5442", "#b06e58", "#b06e58"),
            MAT_BUCKLE: make_6tone_ramp("#6e4614", "#a66d1f", "#dba032", "#fad15c", "#fff4b0", "#ffffff"),      # Solar gold wings & trim
            MAT_PANTS: make_6tone_ramp("#1c202e", "#2e344a", "#454e6b", "#626e94", "#8593ba", "#b0bee3"),
            MAT_BOOTS: make_6tone_ramp("#222838", "#384159", "#556385", "#7a8bb5", "#abbee6", "#e0ecff"),
            MAT_BOOT_CUFF: make_6tone_ramp("#664214", "#9e691f", "#d49831", "#f5c856", "#fff0a6", "#ffffff"),
            MAT_WEAPON_HILT: make_6tone_ramp("#5c3a14", "#945f20", "#cc8e33", "#f5c356", "#ffefa8", "#ffffff"),
            MAT_WEAPON_EMI: make_6tone_ramp("#c41c38", "#f5384b", "#ff7552", "#ffcf78", "#fff7d6", "#ffffff"),
            MAT_TRIM: make_6tone_ramp("#30374a", "#4b5673", "#6d7ca3", "#98a8cf", "#c7d6f5", "#f0f6ff"),
            MAT_ACCENT_EMI: make_6tone_ramp("#c42538", "#f55242", "#ff9d5c", "#ffe699", "#ffffff", "#ffffff"),
        },
    )


def _stamp_rpg_eyes(
    albedo: np.ndarray,
    buf: OrthoPixelBuffer,
    anchors: dict[str, np.ndarray],
    eye_rgb: tuple[int, int, int],
    skin_mat: int,
    emissive: np.ndarray | None = None,
    glow_eye_rgb: tuple[int, int, int] | None = None,
) -> None:
    fwd_z = float(anchors["fwd_cam"][2])
    fwd_x = float(anchors["fwd_cam"][0])
    h_len = max(1e-4, math.hypot(float(anchors["fwd_cam"][0]), float(anchors["fwd_cam"][2])))
    fwd_z = float(anchors["fwd_cam"][2]) / h_len
    fwd_x = float(anchors["fwd_cam"][0]) / h_len
    if fwd_z <= -0.10:
        return
    h, w = buf.h, buf.w
    cx_i = int(buf.cx_col)
    pupil = (*eye_rgb, 255)
    sclera = (248, 246, 252, 255)

    def can_stamp(xx: int, yy: int, z_ref: float) -> bool:
        return 0 <= xx < w and 0 <= yy < h and (buf.mat[yy, xx] == skin_mat or (buf.z[yy, xx] - z_ref) < 1.8)

    def put_eye(xx: int, yy: int, col: tuple[int, int, int, int], is_glow: bool = False) -> None:
        if 0 <= xx < w and 0 <= yy < h:
            albedo[yy, xx] = col
            if is_glow and emissive is not None and glow_eye_rgb is not None:
                emissive[yy, xx] = (*glow_eye_rgb, 255)

    if fwd_z > 0.88:
        ey_f = 0.5 * (float(anchors["eye_l"][1]) + float(anchors["eye_r"][1]))
        ez_f = 0.5 * (float(anchors["eye_l"][2]) + float(anchors["eye_r"][2]))
        py_top = int(round(h - 1 - buf.foot_row_from_bottom - ey_f))
        for s_eye in (-1, 1):
            x_pup = cx_i + s_eye * 2
            x_scl = cx_i + s_eye * 3
            for dy_e in (0, 1):
                if can_stamp(x_pup, py_top + dy_e, ez_f):
                    put_eye(x_pup, py_top + dy_e, pupil, glow_eye_rgb is not None)
            if glow_eye_rgb is None and can_stamp(x_scl, py_top + 1, ez_f):
                put_eye(x_scl, py_top + 1, sclera, False)
    elif fwd_z > 0.35:
        near_key = "eye_l" if anchors["eye_l"][2] >= anchors["eye_r"][2] else "eye_r"
        far_key = "eye_r" if near_key == "eye_l" else "eye_l"
        ep_near = anchors[near_key]
        ep_far = anchors[far_key]
        look_sign = 1 if fwd_x > 0 else -1
        px_near = int(round(float(ep_near[0]) + buf.cx_col))
        py_near = int(round(h - 1 - buf.foot_row_from_bottom - float(ep_near[1])))
        px_far = px_near + look_sign * 3
        for dy_e in (0, 1):
            if can_stamp(px_near, py_near + dy_e, float(ep_near[2])):
                put_eye(px_near, py_near + dy_e, pupil, glow_eye_rgb is not None)
            if can_stamp(px_far, py_near + dy_e, float(ep_far[2])):
                put_eye(px_far, py_near + dy_e, pupil, glow_eye_rgb is not None)
        x_scl = px_near - look_sign
        if glow_eye_rgb is None and can_stamp(x_scl, py_near + 1, float(ep_near[2])):
            put_eye(x_scl, py_near + 1, sclera, False)
    else:
        near_key = "eye_l" if anchors["eye_l"][2] >= anchors["eye_r"][2] else "eye_r"
        ep = anchors[near_key]
        look_sign = 1 if fwd_x > 0 else -1
        py_top = max(0, min(h - 2, int(round(h - 1 - buf.foot_row_from_bottom - float(ep[1])))))
        skin_xs = [xx for xx in range(w) if buf.mat[py_top + 1, xx] == skin_mat]
        if skin_xs:
            front_x = max(skin_xs) if look_sign > 0 else min(skin_xs)
            px_pup = front_x - look_sign * 1 if len(skin_xs) >= 3 else front_x
            put_eye(px_pup, py_top, pupil, glow_eye_rgb is not None)
            put_eye(px_pup, py_top + 1, pupil, glow_eye_rgb is not None)
            if glow_eye_rgb is None and 0 <= px_pup - look_sign < w and buf.mat[py_top + 1, px_pup - look_sign] == skin_mat:
                put_eye(px_pup - look_sign, py_top + 1, sclera, False)


# ==============================================================================
# 1. ORIGINAL 8-DIR PIXEL LOW-POLY HEROES (CHIBI PROPORTIONS + FACETED 3D MESH!)
# ==============================================================================
def bake_hero_sheet(cfg: HeroConfig) -> dict[str, Image.Image]:
    fw, fh = 64, 64
    anim_schedule = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    alb_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    is_knight = cfg.archetype == "dragon_valkyrie"

    for r_idx, pitch_deg, yaw_deg in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 12.5 if pitch_deg > 20.0 else (10.5 if pitch_deg < 0.0 else 10.0)
        for c_idx, (anim, phase) in enumerate(anim_schedule):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)
            ang = phase * math.tau

            # Keep glowing blade prominently visible on foreground side across all 8 views
            active_wpn_hand = "right" if (20.0 < yaw_deg < 160.0) else "left"

            bob = torso_lean = torso_twist = 0.0
            stride_r = stride_l = lift_r = lift_l = arm_swing_r = arm_swing_l = slash_swing = 0.0
            if anim == "idle":
                bob = math.sin(ang) * 0.42 if phase > 0.0 else 0.0
                arm_swing_l = math.sin(ang) * 0.30 if phase > 0.0 else 0.0
                arm_swing_r = -arm_swing_l
            elif anim == "walk":
                s = math.sin(ang)
                bob = abs(math.cos(ang)) * 0.90 - 0.25
                stride_l, stride_r = s * 3.3, -s * 3.3
                lift_l = max(0.0, math.cos(ang)) * 2.0
                lift_r = max(0.0, -math.cos(ang)) * 2.0
                arm_swing_l, arm_swing_r = -s * 2.5, s * 2.5
                torso_twist = -s * 7.0
                torso_lean = 3.5
            elif anim == "attack":
                wpn_sign = 1.0 if active_wpn_hand == "left" else -1.0
                if phase < 0.25:
                    u = phase / 0.25
                    slash_swing = -0.90 * u
                    torso_twist = wpn_sign * 20.0 * u
                elif phase < 0.58:
                    u = (phase - 0.25) / 0.33
                    slash_swing = -0.90 + 2.40 * (1.0 - (1.0 - u) ** 2)
                    torso_twist = wpn_sign * (20.0 - 46.0 * u)
                    torso_lean = 8.5 * u
                else:
                    u = (phase - 0.58) / 0.42
                    slash_swing = 1.50 * (1.0 - u)
                    torso_twist = -wpn_sign * 26.0 * (1.0 - u)
                    torso_lean = 8.5 * (1.0 - u)

            R_torso = rot_y(torso_twist) @ rot_x(torso_lean)

            def torso_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_torso @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(15.2 + bob + v[1]), float(v[2]))

            # 1. Chunky Faceted 6-Sided Legs & Beveled Ranger/Knight Boots!
            for side_idx, (sx, stride, lift) in enumerate(((-2.85, stride_r, lift_r), (2.85, stride_l, lift_l))):
                pb = 10 + side_idx * 4
                hip = (sx * 0.96, 14.5 + bob * 0.5, 0.0)
                knee = (sx, 8.8 + lift * 0.55, stride * 0.52 + abs(lift) * 0.28)
                cuff = (sx, 5.4 + lift * 0.85, stride * 0.82)
                ankle = (sx, 1.5 + lift, stride * 0.94)
                buf.add_faceted_prism(hip, knee, 2.35, 2.15, 6, MAT_PANTS, pb)
                buf.add_faceted_prism(knee, cuff, 2.25, 2.15, 6, MAT_BOOT_CUFF, pb + 1)
                buf.add_faceted_prism(cuff, ankle, 2.10, 2.25, 6, MAT_BOOTS, pb + 2)
                R_foot = rot_x(lift * 5.0)
                buf.add_obb((sx, 1.25 + lift, stride * 0.94 + 0.72), (2.15, 1.25, 2.75), MAT_BOOTS, pb + 2, R_foot)
                if is_knight:
                    buf.add_faceted_icosphere((sx, 8.5 + lift * 0.55, stride * 0.52 + 1.5), (1.7, 1.6, 1.4), MAT_BUCKLE, pb + 3, detail=0, jitter=0.0)

            # 2. Faceted Layered Coat / Dragonscale Cuirass + Belt + Pleated Swallowtails/Cape!
            buf.add_faceted_prism(torso_pt(0.0, -0.5, 0.0), torso_pt(0.0, 2.6, 0.0), 5.3, 4.7, 6, MAT_TUNIC, 20, phase_deg=30.0, scale_xz=(1.12, 0.82))
            buf.add_faceted_prism(torso_pt(0.0, 2.2, 0.0), torso_pt(0.0, 10.6, 0.0), 4.6, 5.4 if is_knight else 5.0, 6, MAT_TUNIC, 21, phase_deg=30.0, scale_xz=(1.10, 0.82))
            # Chiseled Belt + Golden Buckle
            buf.add_faceted_prism(torso_pt(0.0, 1.4, 0.0), torso_pt(0.0, 3.0, 0.0), 5.25, 5.20, 8, MAT_BELT, 22, phase_deg=22.5, scale_xz=(1.10, 0.84))
            buf.add_obb(torso_pt(0.0, 2.2, 4.15), (1.35, 1.25, 0.65), MAT_BUCKLE, 23, R_torso)

            sway = math.sin(ang) * (1.2 if anim != "idle" else 0.45)
            if not is_knight:
                # Diagonal Ranger Baldric Strap + Gold Chest Brooch
                buf.add_faceted_prism(torso_pt(-3.6, 9.6, 2.9), torso_pt(3.4, 2.8, 3.3), 0.72, 0.72, 4, MAT_BELT, 24)
                buf.add_faceted_icosphere(torso_pt(0.0, 7.6, 3.85), (1.25, 1.45, 0.85), MAT_ACCENT_EMI, 25, detail=0, jitter=0.0)
                # Vibrant Ember-Orange Adventurer Scarf + Two Pleated Trailing Ribbons!
                buf.add_faceted_prism(torso_pt(0.0, 9.2, 0.2), torso_pt(0.0, 11.4, 0.2), 5.05, 4.45, 8, MAT_TRIM, 26, scale_xz=(1.08, 0.92))
                sc_top = [torso_pt(-2.4, 10.2, -3.2), torso_pt(-0.8, 10.0, -3.6), torso_pt(0.9, 10.1, -3.4)]
                sc_bot = [
                    (-4.2 + sway, 14.2 + bob * 0.4, -7.8 - abs(stride_l) * 0.35),
                    (-1.4 + sway * 0.8, 12.6 + bob * 0.4, -8.5 - abs(stride_l) * 0.35),
                    (1.2 + sway * 0.6, 15.0 + bob * 0.4, -7.2 - abs(stride_l) * 0.35),
                ]
                buf.add_pleated_cape(sc_top, sc_bot, MAT_TRIM, 27)
                # Split Swallowtail Ranger Coat-Tails fluttering behind thighs!
                for s_tail in (-1.0, 1.0):
                    t_top = [torso_pt(s_tail * 0.7, 1.5, -3.0), torso_pt(s_tail * 2.5, 1.5, -2.8), torso_pt(s_tail * 4.3, 1.6, -1.6)]
                    t_bot = [
                        (s_tail * 1.1 + sway * 0.5, 7.0 + bob * 0.3, -5.6),
                        (s_tail * 3.4 + sway * 0.7, 6.2 + bob * 0.3, -5.8),
                        (s_tail * 5.2 + sway * 0.5, 8.0 + bob * 0.3, -4.0),
                    ]
                    buf.add_pleated_cape(t_top, t_bot, MAT_TUNIC, 28)
                # Asymmetrical Faceted Bronze-Gold Left Shoulder Pauldron!
                buf.add_faceted_icosphere(torso_pt(-5.2, 9.6, 0.0), (2.75, 2.15, 2.75), MAT_BUCKLE, 29, detail=1, jitter=0.06, seed=7, local_rot=R_torso @ rot_z(18.0))
            else:
                # Dragonblood Valkyrie-Knight: Steel Chest Crest + Twin Horned Pauldrons + Wide 5-Panel Pleated Royal War-Cape!
                buf.add_faceted_prism(torso_pt(0.0, 3.4, 1.6), torso_pt(0.0, 9.8, 1.8), 3.6, 4.4, 4, MAT_HOOD, 24, phase_deg=45.0, scale_xz=(1.2, 0.55))
                buf.add_faceted_icosphere(torso_pt(0.0, 6.8, 4.1), (1.45, 1.85, 0.95), MAT_ACCENT_EMI, 25, detail=0, jitter=0.0)
                for s_p in (-1.0, 1.0):
                    buf.add_faceted_icosphere(torso_pt(s_p * 5.6, 9.8, 0.0), (3.1, 2.35, 3.0), MAT_HOOD, 26 if s_p < 0 else 27, detail=1, jitter=0.06, seed=11, local_rot=R_torso @ rot_z(-s_p * 20.0))
                    buf.add_chiseled_blade(torso_pt(s_p * 5.8, 10.6, 0.0), torso_pt(s_p * 9.2, 13.0, -0.8), 1.25, 0.75, MAT_BUCKLE, 28)
                c_top = [torso_pt(-4.8 + i * 2.4, 10.4, -3.2) for i in range(5)]
                c_bot = [
                    (-7.6 + i * 3.8 + sway * (0.6 + 0.2 * abs(i - 2)), 4.6 + bob * 0.3 + (0.9 if i % 2 == 1 else 0.0), -8.2 - (1.0 if i % 2 == 1 else 0.0))
                    for i in range(5)
                ]
                buf.add_pleated_cape(c_top, c_bot, MAT_TUNIC, 29)

            # 3. Faceted Arms, Gauntlets & Chiseled Diamond Rune Weapons!
            for is_left_arm in (False, True):
                side_s = 1.0 if is_left_arm else -1.0
                arm_id = 34 if is_left_arm else 30
                is_wpn_arm = (active_wpn_hand == "left" and is_left_arm) or (active_wpn_hand == "right" and not is_left_arm)
                swing = arm_swing_l if is_left_arm else arm_swing_r
                if is_wpn_arm and anim == "attack":
                    sh = torso_pt(side_s * 5.1, 9.3, 0.2)
                    el = torso_pt(side_s * (6.1 - slash_swing * 1.4), 6.8 + slash_swing * 1.2, 2.4 + slash_swing * 2.7)
                    hand = torso_pt(side_s * (4.1 - slash_swing * 4.5), 5.6 + slash_swing * 0.8, 5.8 + slash_swing * 3.5)
                else:
                    sh = torso_pt(side_s * 5.0, 9.3, 0.0)
                    el = (sh[0] + side_s * 1.35, sh[1] - 3.8, sh[2] + swing * 0.45 - 0.1)
                    hand = (sh[0] + side_s * (1.75 if is_wpn_arm else 1.55), sh[1] - 7.9, sh[2] + swing * 0.92 + (1.05 if is_wpn_arm else 0.20))

                sleeve_mat = MAT_HOOD if is_knight else MAT_TUNIC
                cuff_mat = MAT_BUCKLE if is_knight else MAT_BOOT_CUFF
                buf.add_faceted_prism(sh, el, 2.05, 1.85, 6, sleeve_mat, arm_id)
                buf.add_faceted_prism(el, hand, 1.90, 1.65, 6, cuff_mat, arm_id + 1)
                buf.add_faceted_icosphere(hand, (1.40, 1.45, 1.40), MAT_HOOD if is_knight else MAT_SKIN, arm_id + 2, detail=0, jitter=0.0)
                # Base hero sheet stays unarmed so HeldItem2D3D renders the live equipped 2D3D tool + gripping hand cleanly!

            # 4. Head + Original Spiky Silver Hair & Explorer Headband OR Winged Dragon Helm!
            neck_base = torso_pt(0.0, 10.3, 0.05)
            head_ctr = (neck_base[0] * 0.45, 33.4 + bob * 0.85, neck_base[2] * 0.45 + 0.45)
            hx, hy, hz = head_ctr
            buf.add_faceted_prism(neck_base, (hx, hy - 3.6, hz - 0.1), 2.0, 2.2, 6, MAT_SKIN, 40)
            # Clean faceted chibi face volume (so RPG eyes read crisply!)
            buf.add_faceted_icosphere((hx, hy + 0.45, hz + 0.35), (4.85, 5.15, 4.95), MAT_SKIN, 41, detail=2, jitter=0.0)
            buf.add_faceted_icosphere((hx, hy - 2.35, hz + 0.90), (3.85, 2.95, 4.10), MAT_SKIN, 41, detail=1, jitter=0.0)

            if not is_knight:
                # ORIGINAL KAELEN: Spiky Layered Silver-Ash Anime Hair + Cobalt Headband + Glowing Forehead Crystal!
                buf.add_faceted_icosphere((hx, hy + 1.85, hz - 0.65), (5.85, 5.55, 5.85), MAT_HAIR, 50, detail=1, jitter=0.06, seed=3)
                # Cobalt adventurer headband around brow + glowing cyan forehead crystal gem!
                buf.add_faceted_prism((hx, hy + 2.15, hz + 0.10), (hx, hy + 3.95, hz + 0.10), 5.45, 5.35, 8, MAT_HOOD, 51, phase_deg=22.5)
                buf.add_faceted_icosphere((hx, hy + 3.05, hz + 5.25), (1.35, 1.65, 1.05), MAT_ACCENT_EMI, 52, detail=0, jitter=0.0)
                # Swept spiky forehead bangs (3 angular silver wedges framing eyes!)
                buf.add_chiseled_blade((hx - 0.6, hy + 3.6, hz + 4.4), (hx - 2.6, hy + 0.1, hz + 5.6), 1.65, 0.95, MAT_HAIR, 53, side_hint=(1.0, 0.0, 0.2), mid_t=0.45, flare_mid=1.05)
                buf.add_chiseled_blade((hx + 0.9, hy + 3.8, hz + 4.5), (hx + 2.8, hy + 0.3, hz + 5.5), 1.60, 0.95, MAT_HAIR, 53, side_hint=(1.0, 0.0, -0.2), mid_t=0.45, flare_mid=1.05)
                buf.add_chiseled_blade((hx - 2.6, hy + 3.4, hz + 3.8), (hx - 4.8, hy - 1.2, hz + 3.2), 1.55, 0.90, MAT_HAIR, 53, side_hint=(0.0, 0.0, 1.0), mid_t=0.45)
                buf.add_chiseled_blade((hx + 2.6, hy + 3.4, hz + 3.8), (hx + 4.8, hy - 1.2, hz + 3.2), 1.55, 0.90, MAT_HAIR, 53, side_hint=(0.0, 0.0, 1.0), mid_t=0.45)
                # Dynamic swept-back JRPG protagonist crown & rear hair spikes (unmistakable 360° silhouette!)
                crown_spikes = [
                    ((hx, hy + 5.6, hz + 0.5), (hx + 0.8, hy + 10.6, hz - 3.6), 2.4, 1.4),
                    ((hx - 2.8, hy + 5.0, hz - 0.5), (hx - 6.8, hy + 8.6, hz - 4.4), 2.1, 1.2),
                    ((hx + 2.8, hy + 5.0, hz - 0.5), (hx + 6.8, hy + 8.4, hz - 4.2), 2.1, 1.2),
                    ((hx - 2.2, hy + 2.2, hz - 4.2), (hx - 6.2, hy + 2.8, hz - 7.6), 2.0, 1.2),
                    ((hx + 2.2, hy + 2.2, hz - 4.2), (hx + 6.2, hy + 2.6, hz - 7.6), 2.0, 1.2),
                    ((hx, hy + 1.5, hz - 4.5), (hx, hy - 2.6, hz - 7.8), 2.6, 1.4),
                ]
                for p0_s, p1_s, hw_s, ht_s in crown_spikes:
                    buf.add_chiseled_blade(p0_s, p1_s, hw_s, ht_s, MAT_HAIR, 54, side_hint=(0.0, 1.0, 0.0), mid_t=0.42, flare_mid=1.08)
            else:
                # ORIGINAL DRAGONBLOOD VALKYRIE-KNIGHT: Faceted Winged Obsidian-Silver Helm + Blazing Dragon Crest Plume!
                buf.add_faceted_icosphere((hx, hy + 1.9, hz - 0.35), (5.95, 5.75, 5.95), MAT_HOOD, 50, detail=1, jitter=0.04, seed=5)
                # Angular golden V-brow visor crest & chin guard (clear of expressive glowing eyes!)
                buf.add_faceted_prism((hx, hy + 2.3, hz + 0.2), (hx, hy + 3.9, hz + 0.4), 5.7, 5.5, 8, MAT_BUCKLE, 51, phase_deg=22.5)
                buf.add_chiseled_blade((hx, hy + 2.8, hz + 5.2), (hx, hy + 7.4, hz + 5.8), 1.45, 0.95, MAT_BUCKLE, 52, side_hint=(1.0, 0.0, 0.0))
                # Swept twin golden Valkyrie helm wings!
                for s_w in (-1.0, 1.0):
                    buf.add_chiseled_blade((hx + s_w * 5.0, hy + 2.4, hz + 0.5), (hx + s_w * 10.6, hy + 7.2, hz - 3.6), 1.85, 0.90, MAT_BUCKLE, 53, side_hint=(0.0, 1.0, 0.0))
                    buf.add_chiseled_blade((hx + s_w * 5.2, hy + 0.8, hz - 0.5), (hx + s_w * 9.2, hy + 3.8, hz - 4.4), 1.45, 0.80, MAT_BUCKLE, 53, side_hint=(0.0, 1.0, 0.0))
                # Arching segmented blazing crimson-gold dragon crest plume!
                plume_sway = math.sin(ang) * 1.1
                buf.add_chiseled_blade((hx, hy + 6.4, hz + 0.6), (hx + plume_sway * 0.4, hy + 10.2, hz - 5.2), 2.3, 1.5, MAT_HAIR, 54, side_hint=(1.0, 0.0, 0.0))
                buf.add_chiseled_blade((hx + plume_sway * 0.4, hy + 9.2, hz - 4.6), (hx + plume_sway, hy + 3.2, hz - 8.8), 2.4, 1.4, MAT_HAIR, 54, side_hint=(1.0, 0.0, 0.0))

            anchors = {
                "eye_l": buf.to_cam((hx + 2.05, hy - 0.65, hz + 4.85)),
                "eye_r": buf.to_cam((hx - 2.05, hy - 0.65, hz + 4.85)),
                "fwd_cam": buf.char_to_cam @ np.array([0.0, 0.0, 1.0], dtype=np.float32),
            }

            f_alb, f_nrm, f_emi = shade_ortho_buffer(
                buf,
                cfg.ramps,
                emissive_mats={
                    MAT_WEAPON_EMI: (cfg.emi_core, cfg.emi_glow),
                    MAT_ACCENT_EMI: (cfg.accent_core, cfg.accent_glow),
                },
                hair_mat_ids={MAT_HAIR},
                spec_mat_ids={MAT_BUCKLE, MAT_WEAPON_HILT, MAT_BOOT_CUFF, MAT_HOOD},
                skin_mat_ids={MAT_SKIN},
                crown_y_min=29.0 if pitch_deg > 20.0 else 34.0,
                outline_ink=cfg.outline_ink,
                post_paint_fn=lambda a, e, b, anc=anchors: _stamp_rpg_eyes(a, b, anc, cfg.eye_rgb, MAT_SKIN, e, cfg.glow_eye_rgb),
            )
            ox, oy = c_idx * fw, r_idx * fh
            alb_sheet.paste(f_alb, (ox, oy))
            nrm_sheet.paste(f_nrm, (ox, oy))
            emi_sheet.paste(f_emi, (ox, oy))

    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_sheet.save(out_dir / f"{cfg.char_id}_albedo.png")
    nrm_sheet.save(out_dir / f"{cfg.char_id}_normal.png")
    emi_sheet.save(out_dir / f"{cfg.char_id}_emissive.png")
    return {"albedo": alb_sheet, "normal": nrm_sheet, "emissive": emi_sheet}


def _stamp_purin_details(albedo: np.ndarray, buf: OrthoPixelBuffer, anchors: dict[str, np.ndarray]) -> None:
    """Stamp Pompompurin's signature dot eyes, nose + :3 clover mouth (front/3-4/side) and * charm (back/back-3/4)."""
    h, w = buf.h, buf.w
    ink = (48, 24, 14, 255)
    h_len = max(1e-4, math.hypot(float(anchors["fwd_cam"][0]), float(anchors["fwd_cam"][2])))
    fwd_z = float(anchors["fwd_cam"][2]) / h_len
    fwd_x = float(anchors["fwd_cam"][0]) / h_len

    def to_px(v: np.ndarray) -> tuple[int, int]:
        return (int(round(float(v[0]) + buf.cx_col)), int(round(h - 1 - buf.foot_row_from_bottom - float(v[1]))))

    def put_ink(x: int, y: int) -> None:
        if 0 <= x < w and 0 <= y < h and buf.mat[y, x] == MAT_SKIN:
            albedo[y, x] = ink

    # 1. Front & 3/4 views: wide-set crisp dot eyes + tiny triangular nose + compact :3 (ω) mouth!
    if fwd_z > 0.30:
        for ek in ("eye_l", "eye_r"):
            ex, ey = to_px(anchors[ek])
            # Crisp 2x2 espresso dot eyes (on 3/4 view keep far eye 1x2 so it never crowds nose)
            put_ink(ex, ey)
            put_ink(ex, ey + 1)
            if fwd_z > 0.75:
                put_ink(ex + 1, ey)
                put_ink(ex + 1, ey + 1)
        nx, ny = to_px(anchors["nose"])
        # Cute little triangular nose (3px top, 1px tip)
        for dx in (-1, 0, 1):
            put_ink(nx + dx, ny)
        put_ink(nx, ny + 1)
        # Compact :3 (ω) clover mouth cleanly below nose with breathing space from eyes!
        put_ink(nx, ny + 2)
        for s_m in (-1, 1):
            put_ink(nx + s_m * 1, ny + 3)
            put_ink(nx + s_m * 2, ny + 2)
    elif fwd_z >= -0.10:
        # Pure SIDE profile: single crisp dot eye + tiny nose tip at front edge!
        look_s = 1 if fwd_x >= 0 else -1
        near_k = "eye_l" if anchors["eye_l"][2] >= anchors["eye_r"][2] else "eye_r"
        ex, ey = to_px(anchors[near_k])
        put_ink(ex, ey)
        put_ink(ex, ey + 1)
        nx, ny = to_px(anchors["nose"])
        put_ink(nx, ny)
        put_ink(nx - look_s, ny + 1)

    # 2. Back & Back 3/4 views: iconic crisp 5-pixel brown asterisk charm (*) cleanly below tail!
    if fwd_z < -0.25:
        sx, sy = to_px(anchors["butt_star"])
        for dx, dy in ((0, 0), (-1, -1), (1, -1), (-1, 1), (1, 1)):
            put_ink(sx + dx, sy + dy)


def bake_hero_purin() -> dict[str, Image.Image]:
    """8-dir Faceted 2D3D Pixel Low-Poly Pompompurin-Inspired Hero ('Purin — Hiệp Sĩ Pudding Hoàng Kim', 16x8 of 64x64)."""
    fw, fh = 64, 64
    anim_schedule = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    ramps = {
        MAT_SKIN: make_6tone_ramp("#9c6d32", "#c79444", "#ebd06b", "#fff29c", "#fffad1", "#ffffff"),      # Creamy custard yellow fur
        MAT_HOOD: make_6tone_ramp("#2e120e", "#4d1d16", "#732c21", "#993d2d", "#bd5642", "#d97762"),      # Chocolate-chestnut beret & stem
        MAT_WEAPON_HILT: make_6tone_ramp("#664114", "#9e6820", "#d69836", "#f7cc5e", "#fff3b0", "#ffffff"),
        MAT_WEAPON_EMI: make_6tone_ramp("#cc7a18", "#f5a628", "#ffd454", "#fff3a8", "#ffffff", "#ffffff"),  # Caramel-star crystal wand/blade
    }
    alb_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw_deg in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 12.5 if pitch_deg > 20.0 else (10.5 if pitch_deg < 0.0 else 10.0)
        for c_idx, (anim, phase) in enumerate(anim_schedule):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)
            ang = phase * math.tau
            active_wpn_hand = "right" if (20.0 < yaw_deg < 160.0) else "left"

            bob = torso_lean = torso_twist = ear_flap = wag = 0.0
            stride_r = stride_l = lift_r = lift_l = arm_swing_r = arm_swing_l = slash_swing = 0.0
            if anim == "idle":
                bob = math.sin(ang) * 0.45 if phase > 0.0 else 0.0
                ear_flap = math.sin(ang) * 0.55 if phase > 0.0 else 0.0
                wag = math.sin(ang) * 0.9 if phase > 0.0 else 0.0
            elif anim == "walk":
                s = math.sin(ang)
                bob = abs(math.cos(ang)) * 1.15 - 0.25
                stride_l, stride_r = s * 2.6, -s * 2.6
                lift_l = max(0.0, math.cos(ang)) * 1.85
                lift_r = max(0.0, -math.cos(ang)) * 1.85
                arm_swing_l, arm_swing_r = -s * 1.8, s * 1.8
                torso_twist = -s * 6.5
                torso_lean = 3.2
                ear_flap = math.cos(ang) * 1.35
                wag = s * 1.8
            elif anim == "attack":
                wpn_sign = 1.0 if active_wpn_hand == "left" else -1.0
                if phase < 0.25:
                    u = phase / 0.25
                    slash_swing = -0.85 * u
                    torso_twist = wpn_sign * 18.0 * u
                elif phase < 0.58:
                    u = (phase - 0.25) / 0.33
                    slash_swing = -0.85 + 2.30 * (1.0 - (1.0 - u) ** 2)
                    torso_twist = wpn_sign * (18.0 - 42.0 * u)
                    torso_lean = 7.5 * u
                    ear_flap = 1.6 * u
                else:
                    u = (phase - 0.58) / 0.42
                    slash_swing = 1.45 * (1.0 - u)
                    torso_twist = -wpn_sign * 24.0 * (1.0 - u)
                    torso_lean = 7.5 * (1.0 - u)
                wag = math.sin(ang) * 1.4

            R_torso = rot_y(torso_twist) @ rot_x(torso_lean)

            def body_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_torso @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(12.2 + bob + v[1]), float(v[2]))

            # 1. Wide-Set Short Stubby Pudding Corner Feet (low chubby tummy sits right over little feet!)
            for side_idx, (sx, stride, lift) in enumerate(((-6.8, stride_r, lift_r), (6.8, stride_l, lift_l))):
                pb = 10 + side_idx * 2
                buf.add_faceted_prism((sx, 4.6 + bob * 0.5, 0.0), (sx, 1.1 + lift, stride * 0.75), 3.0, 2.5, 6, MAT_SKIN, pb)
                buf.add_faceted_icosphere((sx, 1.3 + lift, stride * 0.75 + 0.4), (2.75, 1.55, 2.95), MAT_SKIN, pb, detail=1, jitter=0.0)

            # 2. Chubby, Wide, Round Seamless Pudding Body + Head (SHARED part_id=20, detail=2 -> squishy round!)
            buf.add_faceted_icosphere(body_pt(0.0, -1.2, 0.2), (13.4, 9.8, 12.2), MAT_SKIN, 20, detail=2, jitter=0.0, clip_y_min=-8.9)
            buf.add_faceted_icosphere(body_pt(0.0, 3.4, 0.25), (12.5, 9.0, 11.4), MAT_SKIN, 20, detail=2, jitter=0.0)
            head_ctr = body_pt(0.0, 7.6, 0.30)
            buf.add_faceted_icosphere(head_ctr, (11.1, 8.2, 10.4), MAT_SKIN, 20, detail=2, jitter=0.0)

            # 3. Hugging Stubby Side Paws (distinct part_id=30/34 -> authentic dark inner-arm line!) + Compact Wand
            for is_left_arm in (False, True):
                side_s = 1.0 if is_left_arm else -1.0
                arm_id = 34 if is_left_arm else 30
                is_wpn_arm = (active_wpn_hand == "left" and is_left_arm) or (active_wpn_hand == "right" and not is_left_arm)
                swing = arm_swing_l if is_left_arm else arm_swing_r
                if is_wpn_arm and anim == "attack":
                    sh = body_pt(side_s * 11.0, 2.8, 1.2)
                    paw = body_pt(side_s * (12.4 - slash_swing * 4.2), -0.4 + slash_swing * 1.4, 4.6 + slash_swing * 3.4)
                else:
                    sh = body_pt(side_s * 11.2, 2.8, 1.1)
                    paw = body_pt(side_s * 13.0, -1.8, 1.8 + swing * 0.55)
                buf.add_faceted_prism(sh, paw, 2.15, 1.80, 6, MAT_SKIN, arm_id)
                buf.add_faceted_icosphere(paw, (1.85, 1.80, 1.85), MAT_SKIN, arm_id, detail=1, jitter=0.0)
                # Base Purin paws stay clean so HeldItem2D3D renders the equipped 2D3D tool + custard paw grip cleanly!

            # 4. Smaller, Rounder, Closer-Drooping Floppy Golden Ears (distinct part_id=42/43!)
            for is_l_ear, sx_e in ((False, -1.0), (True, 1.0)):
                ear_pid = 43 if is_l_ear else 42
                ebase = body_pt(sx_e * 9.2, 11.4, 0.0)
                emid = body_pt(sx_e * 12.1, 8.8 + ear_flap * 0.45, 0.15)
                etip = body_pt(sx_e * 13.5, 6.6 + ear_flap * 0.70, 0.25)
                R_ear = R_torso @ rot_z(-sx_e * (48.0 - ear_flap * 4.0))
                buf.add_faceted_icosphere(emid, (3.0, 1.95, 2.15), MAT_SKIN, ear_pid, detail=2, jitter=0.0, local_rot=R_ear)
                buf.add_faceted_icosphere(etip, (2.15, 1.80, 1.95), MAT_SKIN, ear_pid, detail=1, jitter=0.0, local_rot=R_ear)
                buf.add_faceted_prism(ebase, emid, 1.95, 2.05, 6, MAT_SKIN, ear_pid)

            # 5. Signature Chocolate-Brown Beret + Tilted Top Stem!
            beret_ctr = body_pt(0.0, 14.8, 0.20)
            buf.add_faceted_icosphere(beret_ctr, (7.4, 2.30, 7.1), MAT_HOOD, 50, detail=2, jitter=0.0, local_rot=R_torso)
            stem_base = body_pt(0.2, 16.6, 0.20)
            stem_tip = body_pt(-1.0, 18.7, 0.20)
            buf.add_faceted_prism(stem_base, stem_tip, 1.05, 0.50, 5, MAT_HOOD, 51)

            # 6. Cute Teardrop Wagging Tail on Lower Back (matches Image 2!)
            t_base = body_pt(0.0, -0.2, -11.4)
            t_tip = body_pt(-1.3 + wag, 3.8, -13.5)
            buf.add_faceted_prism(t_base, t_tip, 1.25, 2.15, 6, MAT_SKIN, 60)
            buf.add_faceted_icosphere(t_tip, (2.05, 2.35, 1.85), MAT_SKIN, 60, detail=1, jitter=0.0)

            anchors = {
                "eye_l": buf.to_cam(body_pt(5.8, 9.4, 10.1)),
                "eye_r": buf.to_cam(body_pt(-6.0, 9.4, 10.1)),
                "nose": buf.to_cam(body_pt(0.0, 8.2, 10.6)),
                "butt_star": buf.to_cam(body_pt(0.0, -4.8, -12.2)),
                "fwd_cam": buf.char_to_cam @ (R_torso @ np.array([0.0, 0.0, 1.0], dtype=np.float32)),
            }

            f_alb, f_nrm, f_emi = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats={
                    MAT_WEAPON_EMI: ((255, 250, 214), (255, 192, 62)),
                },
                spec_mat_ids={MAT_HOOD, MAT_WEAPON_HILT},
                skin_mat_ids={MAT_SKIN},
                crown_y_min=24.5,
                outline_ink=(48, 24, 14),
                post_paint_fn=lambda a, _e, b, anc=anchors: _stamp_purin_details(a, b, anc),
            )
            ox, oy = c_idx * fw, r_idx * fh
            alb_sheet.paste(f_alb, (ox, oy))
            nrm_sheet.paste(f_nrm, (ox, oy))
            emi_sheet.paste(f_emi, (ox, oy))

    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_sheet.save(out_dir / "hero_purin_albedo.png")
    nrm_sheet.save(out_dir / "hero_purin_normal.png")
    emi_sheet.save(out_dir / "hero_purin_emissive.png")
    return {"albedo": alb_sheet, "normal": nrm_sheet, "emissive": emi_sheet}


def _stamp_courage_eggplant_face(
    albedo: np.ndarray,
    buf: OrthoPixelBuffer,
    anchors: dict[str, np.ndarray],
) -> None:
    """
    Stamp Chubby Teary-Eyed Baby Courage's adorable cartoon puppy face:
      - Wide-set HUGE round white puppy eyes with crisp 1px dark plum-ink outline & GIANT round pitch-black boba pupils
      - Shimmering baby-blue/white welling tear crescent pooling along the bottom eyelid + tiny blue cheek teardrop
      - Delicate worried eyebrow ticks above outer eye corners
      - Cute short-snout :3 mouth cleft + tiny berry lip dot + subtle cheek whisker freckles!
    Strictly normalizes horizontal fwd vector so Top-Tilt (+28) & Low-Tilt (-16) stay 100% crisp!
    """
    h, w = buf.h, buf.w
    ink = (28, 14, 38, 255)
    pupil_col = (14, 9, 22, 255)
    white = (255, 250, 255, 255)
    tear_cyan = (150, 220, 255, 255)
    tear_hi = (236, 250, 255, 255)
    drop_col = (126, 204, 255, 255)
    lip_rose = (168, 56, 102, 255)

    h_len = max(1e-4, math.hypot(float(anchors["fwd_cam"][0]), float(anchors["fwd_cam"][2])))
    fwd_z = float(anchors["fwd_cam"][2]) / h_len
    fwd_x = float(anchors["fwd_cam"][0]) / h_len

    def to_px(v: np.ndarray) -> tuple[int, int]:
        return (int(round(float(v[0]) + buf.cx_col)), int(round(h - 1 - buf.foot_row_from_bottom - float(v[1]))))

    def put_face(x: int, y: int, col: tuple[int, int, int, int]) -> None:
        if 0 <= x < w and 0 <= y < h and int(buf.mat[y, x]) == MAT_SKIN:
            albedo[y, x] = col

    def draw_teary_boba_eye(cx: int, cy: int, rx: int, ry: int, look_dx: int, outer_s: int, show_drop: bool = True) -> None:
        # 1. Rounded white eye sclera + 1px dark plum-ink border
        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                nx_e = float(dx) / (float(rx) + 0.16)
                ny_e = float(dy) / (float(ry) + 0.16)
                d2 = nx_e * nx_e + ny_e * ny_e
                if d2 <= 0.68:
                    put_face(cx + dx, cy + dy, white)
                elif d2 <= 1.12:
                    put_face(cx + dx, cy + dy, ink)

        # 2. Giant round pitch-black boba pupil filling center of eye
        px_c = cx + look_dx
        py_c = cy
        prx = 1 if rx >= 3 else 1
        for dy in (-1, 0, 1):
            for dx in range(-prx, prx + 1):
                if rx < 3 and dx == -look_dx and look_dx != 0:
                    continue
                if abs(dx) == 1 and abs(dy) == 1 and rx < 3:
                    continue
                put_face(px_c + dx, py_c + dy, pupil_col)
        # Tiny bright starlight catchlight on upper-inner pupil edge
        hi_x = px_c - outer_s if rx >= 3 else px_c
        put_face(hi_x, py_c - 1, white)

        # 3. Shimmering welling tear pool along lower inner rim of eye
        if rx >= 3:
            put_face(cx - 1, cy + ry - 1, tear_cyan)
            put_face(cx, cy + ry - 1, tear_hi)
            put_face(cx + 1, cy + ry - 1, tear_cyan)
        else:
            put_face(cx, cy + ry - 1, tear_hi)
            put_face(cx + outer_s, cy + ry - 1, tear_cyan)

        # 4. Cute tiny baby-blue teardrop on chubby outer cheek below eye
        if show_drop:
            put_face(cx + outer_s * (rx + 1), cy + ry, drop_col)
            put_face(cx + outer_s * rx, cy + ry + 1, tear_hi)

        # 5. Delicate worried puppy eyebrow tick above outer upper corner
        put_face(cx + outer_s, cy - ry - 1, ink)
        put_face(cx + outer_s * 2, cy - ry, ink)

    if fwd_z > 0.22:
        ex_l, ey_l = to_px(anchors["eye_l"])
        ex_r, ey_r = to_px(anchors["eye_r"])
        if fwd_z > 0.74:
            # FRONT view: wide-set giant round teary boba puppy eyes with clean pastel-pink bridge!
            draw_teary_boba_eye(ex_r, ey_r, 3, 3, 0, -1, show_drop=True)
            draw_teary_boba_eye(ex_l, ey_l, 3, 3, 0, 1, show_drop=True)
        else:
            # 3/4 view: near eye full 7x7 round, far eye foreshortened 5x7 nudged 1px inward so neither eye clips edge!
            look_s = 1 if fwd_x >= 0 else -1
            near_is_l = anchors["eye_l"][2] >= anchors["eye_r"][2]
            if near_is_l:
                ex_r -= look_s
                if abs(ex_l - ex_r) < 6:
                    ex_r = ex_l + look_s * 6
                draw_teary_boba_eye(ex_l, ey_l, 3, 3, look_s, -look_s, show_drop=True)
                draw_teary_boba_eye(ex_r, ey_r, 2, 3, look_s, look_s, show_drop=False)
            else:
                ex_l -= look_s
                if abs(ex_r - ex_l) < 6:
                    ex_l = ex_r + look_s * 6
                draw_teary_boba_eye(ex_r, ey_r, 3, 3, look_s, -look_s, show_drop=True)
                draw_teary_boba_eye(ex_l, ey_l, 2, 3, look_s, look_s, show_drop=False)

        # Cute :3 mouth cleft + tiny parted berry lip cleanly under solid black oval nose!
        mx, my = to_px(anchors["mouth"])
        put_face(mx, my, ink)
        put_face(mx - 1, my + 1, ink)
        put_face(mx + 1, my + 1, ink)
        put_face(mx, my + 1, lip_rose)
        if fwd_z > 0.72:
            put_face(mx - 2, my, ink)
            put_face(mx + 2, my, ink)

        # Subtle cheek whisker freckles on plump muzzle cheeks
        for wk in ("whisker_l", "whisker_r"):
            wx, wy = to_px(anchors[wk])
            put_face(wx, wy, ink)
            put_face(wx + (1 if wk == "whisker_l" else -1), wy + 1, ink)
    elif fwd_z >= -0.16:
        # Pure SIDE profile: single big round teary boba eye nudged 2px inward from silhouette edge (zero edge clip!)
        look_s = 1 if fwd_x >= 0 else -1
        near_k = "eye_l" if anchors["eye_l"][2] >= anchors["eye_r"][2] else "eye_r"
        ex, ey = to_px(anchors[near_k])
        ex -= look_s * 2
        draw_teary_boba_eye(ex, ey, 2, 3, look_s, -look_s, show_drop=True)
        wk_n = "whisker_l" if anchors["whisker_l"][2] >= anchors["whisker_r"][2] else "whisker_r"
        wx, wy = to_px(anchors[wk_n])
        put_face(wx, wy, ink)
        put_face(wx - look_s, wy + 1, ink)
        mx, my = to_px(anchors["mouth"])
        put_face(mx, my, ink)
        put_face(mx - look_s, my + 1, ink)


def bake_hero_courage_eggplant() -> dict[str, Image.Image]:
    """
    24-View Multi-Pitch True 2D3D Character: 'Chú Chó Nhút Nhát Courage' (hero_courage_eggplant, 16x24 of 64x64).
    Chubby Teary-Eyed Baby/Chibi Courage:
      - Wide plump unified egg/mochi-bean body (zero narrow neck, zero horizontal ridge) shaded Pastel Orchid-Pink -> Cool Lilac-Lavender
      - Shorter, plump :3 puppy muzzle with twin cheek puffs & solid jet-black rounded oval nose (no brown patch)
      - Wide-set HUGE round teary boba eyes with large pitch-black pupils, glistening cyan-white tears & cheek droplet
      - Sweeping curved solid-black J-ribbon ears with teardrop tips (no flat brown paddle tops)
      - Smooth clean pink-lavender back + cute fluffy 3-tuft tail + tiny stubby 3-toe clover arms & feet!
    """
    fw, fh = 64, 64
    anim_schedule = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    ramps = {
        MAT_SKIN: make_6tone_ramp("#6b459c", "#956cd1", "#bf8ee6", "#ec9ad8", "#ffb5e4", "#ffdcf4"),    # Pastel bubblegum-orchid pink -> lilac-lavender shadow!
        MAT_HOOD: make_6tone_ramp("#08060c", "#110d18", "#1e182b", "#302642", "#473961", "#645385"),    # Solid jet-black oval nose & sweeping ribbon ears
    }
    alb_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw_deg in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 12.0 if pitch_deg > 20.0 else (10.0 if pitch_deg < 0.0 else 9.5)
        for c_idx, (anim, phase) in enumerate(anim_schedule):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)
            ang = phase * math.tau
            active_wpn_hand = "right" if (20.0 < yaw_deg < 160.0) else "left"

            bob = torso_lean = torso_twist = tremble_x = ear_bob = 0.0
            stride_r = stride_l = lift_r = lift_l = arm_swing_r = arm_swing_l = slash_swing = 0.0
            if anim == "idle":
                bob = math.sin(ang) * 0.50 if phase > 0.0 else 0.0
                tremble_x = math.sin(ang * 2.0) * 0.30 if phase > 0.0 else 0.0
                ear_bob = math.sin(ang * 2.0) * 0.65 if phase > 0.0 else 0.0
            elif anim == "walk":
                s = math.sin(ang)
                bob = abs(math.cos(ang)) * 1.25 - 0.25
                ear_bob = -abs(math.cos(ang)) * 1.15
                stride_l, stride_r = s * 3.0, -s * 3.0
                lift_l = max(0.0, math.cos(ang)) * 2.1
                lift_r = max(0.0, -math.cos(ang)) * 2.1
                arm_swing_l, arm_swing_r = -s * 2.0, s * 2.0
                torso_twist = -s * 7.0
                torso_lean = 4.0
            elif anim == "attack":
                wpn_sign = 1.0 if active_wpn_hand == "left" else -1.0
                if phase < 0.25:
                    u = phase / 0.25
                    slash_swing = -0.85 * u
                    torso_twist = wpn_sign * 18.0 * u
                    ear_bob = 1.1 * u
                elif phase < 0.58:
                    u = (phase - 0.25) / 0.33
                    slash_swing = -0.85 + 2.35 * (1.0 - (1.0 - u) ** 2)
                    torso_twist = wpn_sign * (18.0 - 42.0 * u)
                    torso_lean = 7.2 * u
                    ear_bob = -1.2 * u
                else:
                    u = (phase - 0.58) / 0.42
                    slash_swing = 1.50 * (1.0 - u)
                    torso_twist = -wpn_sign * 24.0 * (1.0 - u)
                    torso_lean = 7.2 * (1.0 - u)

            R_torso = rot_y(torso_twist) @ rot_x(torso_lean)

            def body_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_torso @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(tremble_x + v[0]), float(11.4 + bob + v[1]), float(v[2]))

            # 1. Tiny Adorable Stubby Legs & 3-Lobed Clover Feet peeking under round tummy!
            for side_idx, (sx, stride, lift) in enumerate(((-4.8, stride_r, lift_r), (4.8, stride_l, lift_l))):
                pb = 10 + side_idx * 2
                foot_x = sx + tremble_x * 0.2
                foot_y = 1.2 + lift
                foot_z = stride * 0.80
                buf.add_faceted_prism((sx + tremble_x * 0.4, 4.4 + bob * 0.5, -0.1), (foot_x, foot_y, foot_z), 1.45, 1.20, 6, MAT_SKIN, pb)
                # 3-toe clover paw
                buf.add_faceted_icosphere((foot_x, foot_y - 0.05, foot_z + 1.0), (1.15, 0.82, 1.25), MAT_SKIN, pb, detail=1, jitter=0.0)
                buf.add_faceted_icosphere((foot_x - 1.10, foot_y - 0.05, foot_z + 0.1), (1.05, 0.78, 0.95), MAT_SKIN, pb, detail=1, jitter=0.0)
                buf.add_faceted_icosphere((foot_x + 1.10, foot_y - 0.05, foot_z + 0.1), (1.05, 0.78, 0.95), MAT_SKIN, pb, detail=1, jitter=0.0)

            # 2. Smooth Baby-Mochi Egg Body (Primary seamless egg core + soft chubby belly/dome, ZERO horizontal ridge!)
            buf.add_faceted_icosphere(body_pt(0.0, 2.8, 0.0), (11.2, 12.6, 10.4), MAT_SKIN, 20, detail=2, jitter=0.0)
            buf.add_faceted_icosphere(body_pt(0.0, -2.0, -0.1), (11.4, 7.6, 10.6), MAT_SKIN, 20, detail=2, jitter=0.0)
            buf.add_faceted_icosphere(body_pt(0.0, 8.0, 0.15), (9.9, 7.4, 9.3), MAT_SKIN, 20, detail=2, jitter=0.0)
            # Goldilocks short plump rounded puppy snout (+2.8px protrusion — clearly reads as a cute puppy in SIDE & 3/4!)
            buf.add_faceted_icosphere(body_pt(0.0, 3.6, 9.5), (4.8, 2.9, 3.2), MAT_SKIN, 20, detail=2, jitter=0.0)
            buf.add_faceted_icosphere(body_pt(-2.5, 3.0, 9.7), (2.8, 2.3, 2.6), MAT_SKIN, 20, detail=1, jitter=0.0)
            buf.add_faceted_icosphere(body_pt(2.5, 3.0, 9.7), (2.8, 2.3, 2.6), MAT_SKIN, 20, detail=1, jitter=0.0)
            # Subtle 3D eye domes (SHARED part_id=20 -> smooth 3D rounded eye normals without double-outline rings!)
            buf.add_faceted_icosphere(body_pt(-4.7, 10.6, 7.9), (3.0, 3.1, 1.5), MAT_SKIN, 20, detail=1, jitter=0.0)
            buf.add_faceted_icosphere(body_pt(4.7, 10.6, 7.9), (3.0, 3.1, 1.5), MAT_SKIN, 20, detail=1, jitter=0.0)

            # 3. Clean Smooth Pink-Lavender Back + Cute Fluffy 3-Tuft Pastel Tail (-Z)!
            tail_b = body_pt(0.0, -2.2, -9.8)
            buf.add_faceted_icosphere(tail_b, (1.60, 1.50, 1.40), MAT_SKIN, 25, detail=1, jitter=0.0)
            for t_off in ((0.0, 1.3, -1.5), (-1.2, 0.2, -1.4), (1.2, 0.2, -1.4)):
                buf.add_faceted_icosphere(
                    body_pt(t_off[0], -2.2 + t_off[1], -9.8 + t_off[2]),
                    (1.25, 1.25, 1.20), MAT_SKIN, 25, detail=1, jitter=0.0,
                )

            # 4. Cute Solid Jet-Black Rounded Horizontal Oval Button Nose (NO tan/brown top!)
            buf.add_faceted_icosphere(
                body_pt(0.0, 4.7, 12.0), (2.25, 1.35, 1.50), MAT_HOOD, 45,
                detail=2, jitter=0.0, local_rot=R_torso,
            )

            # 5. Sweeping Curved Solid-Black J-Ribbon Ears tilted slightly back so SIDE & FRONT both curve gracefully!
            for s_e, pid_e in ((-1.0, 50), (1.0, 54)):
                e0 = body_pt(s_e * 4.6, 14.3, -0.1)
                e1 = body_pt(s_e * 9.3, 15.6 + ear_bob * 0.5, -1.3)
                e2 = body_pt(s_e * 12.9, 19.2 + ear_bob, -2.5)
                buf.add_faceted_prism(e0, e1, 0.85, 0.95, 6, MAT_HOOD, pid_e)
                buf.add_faceted_prism(e1, e2, 0.95, 1.38, 6, MAT_HOOD, pid_e)
                buf.add_faceted_icosphere(
                    e2, (2.30, 1.45, 1.45), MAT_HOOD, pid_e,
                    detail=1, jitter=0.0, local_rot=R_torso @ rot_z(s_e * 48.0),
                )

            # 6. Tiny Cute Stubby Arms + 3-Lobed Clover Paws hugging the plump tummy!
            for is_left_arm in (False, True):
                side_s = 1.0 if is_left_arm else -1.0
                arm_id = 34 if is_left_arm else 30
                is_wpn_arm = (active_wpn_hand == "left" and is_left_arm) or (active_wpn_hand == "right" and not is_left_arm)
                swing = arm_swing_l if is_left_arm else arm_swing_r
                sh = body_pt(side_s * 9.8, 1.8, 1.0)
                if is_wpn_arm and anim == "attack":
                    paw = body_pt(side_s * (11.4 - slash_swing * 4.0), -0.8 + slash_swing * 2.0, 4.6 + slash_swing * 3.4)
                else:
                    paw = body_pt(side_s * 11.0, -2.0, 2.8 + swing * 0.6)
                buf.add_faceted_prism(sh, paw, 1.45, 1.25, 6, MAT_SKIN, arm_id)
                buf.add_faceted_icosphere(paw, (1.45, 1.35, 1.40), MAT_SKIN, arm_id, detail=1, jitter=0.0)

            anchors = {
                "eye_l": buf.to_cam(body_pt(4.7, 10.6, 8.9)),
                "eye_r": buf.to_cam(body_pt(-4.7, 10.6, 8.9)),
                "mouth": buf.to_cam(body_pt(0.0, 2.0, 12.0)),
                "whisker_l": buf.to_cam(body_pt(3.6, 2.8, 11.4)),
                "whisker_r": buf.to_cam(body_pt(-3.6, 2.8, 11.4)),
                "fwd_cam": buf.char_to_cam @ (R_torso @ np.array([0.0, 0.0, 1.0], dtype=np.float32)),
            }

            f_alb, f_nrm, f_emi = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats={},
                spec_mat_ids={MAT_HOOD},
                skin_mat_ids={MAT_SKIN},
                crown_y_min=23.5,
                outline_ink=(42, 22, 56),
                post_paint_fn=lambda a, _e, b, anc=anchors: _stamp_courage_eggplant_face(a, b, anc),
            )
            ox, oy = c_idx * fw, r_idx * fh
            alb_sheet.paste(f_alb, (ox, oy))
            nrm_sheet.paste(f_nrm, (ox, oy))
            emi_sheet.paste(f_emi, (ox, oy))

    _verify_sheet_margins("hero_courage_eggplant", alb_sheet, fw, fh)
    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_sheet.save(out_dir / "hero_courage_eggplant_albedo.png")
    nrm_sheet.save(out_dir / "hero_courage_eggplant_normal.png")
    emi_sheet.save(out_dir / "hero_courage_eggplant_emissive.png")
    return {"albedo": alb_sheet, "normal": nrm_sheet, "emissive": emi_sheet}


def _stamp_tapi_potato_face(
    albedo: np.ndarray,
    buf: OrthoPixelBuffer,
    anchors: dict[str, np.ndarray],
) -> None:
    """
    Stamp Extra-Chubby 'Bé Khoai Tây Tapi Potato' (Sumikko Gurashi Pink Chip-Bag Mascot):
      - Wide-set cute dark-cocoa bead eyes + tiny horizontal dash mouth (• — •) + rosy cheeks on the peeking cream face
      - Crisp arched white 'TAPI' / 'POTATO' pixel lettering on the smooth pillowy pink snack bag front
      - Bright yellow 8-point starburst sticker on the front-left of the snack bag
      - Clean unblemished cream-yellow lower tummy (ZERO belly button!) + subtle warm-cocoa paw-cuff seams
        where the two chubby stubby feet (part 10/12) meet the lower belly and where the stubby U-arms (part 40/44)
        emerge over the snack bag
      - Cute pixel nutrition-facts label + barcode patch on the back of the pink snack bag!
    Strictly normalizes horizontal fwd vector so Top-Tilt (+28°) & Low-Tilt (-16°) stay 100% crisp!
    """
    h, w = buf.h, buf.w
    ink = (70, 48, 32, 255)
    seam_ink = (104, 72, 46, 255)
    blush = (248, 166, 186, 255)
    txt_w = (255, 250, 253, 255)
    txt_shd = (168, 42, 102, 255)
    star_y = (255, 232, 74, 255)
    star_hi = (255, 249, 178, 255)
    star_rim = (214, 54, 124, 255)
    lbl_bg = (255, 242, 248, 255)
    lbl_ink = (158, 52, 102, 255)

    h_len = max(1e-4, math.hypot(float(anchors["fwd_cam"][0]), float(anchors["fwd_cam"][2])))
    fwd_z = float(anchors["fwd_cam"][2]) / h_len
    fwd_x = float(anchors["fwd_cam"][0]) / h_len

    def to_px(v: np.ndarray) -> tuple[int, int]:
        return (int(round(float(v[0]) + buf.cx_col)), int(round(h - 1 - buf.foot_row_from_bottom - float(v[1]))))

    def put_mat(x: int, y: int, col: tuple[int, int, int, int], allowed_mats: tuple[int, ...]) -> None:
        if 0 <= x < w and 0 <= y < h and int(buf.mat[y, x]) in allowed_mats:
            albedo[y, x] = col

    # Compact 3x4 pixel bitmap glyphs for crisp 'TAPI' & 'POTATO' lettering on 64x64 sprite
    GLYPHS_3X4: dict[str, tuple[str, ...]] = {
        "T": ("111", "010", "010", "010"),
        "A": ("010", "101", "111", "101"),
        "P": ("110", "101", "110", "100"),
        "I": ("111", "010", "010", "111"),
        "O": ("010", "101", "101", "010"),
    }

    def draw_bag_word(cx: int, cy: int, word: str, step_x: int = 4, arch: float = 0.0) -> None:
        total_w = (len(word) - 1) * step_x + 3
        x0 = cx - total_w // 2
        mid_i = (len(word) - 1) * 0.5
        for idx_c, ch in enumerate(word):
            g = GLYPHS_3X4.get(ch)
            if g is None:
                continue
            gx = x0 + idx_c * step_x
            gy = cy + int(round(((idx_c - mid_i) ** 2) * arch))
            # Soft berry shadow 1px below for razor-sharp readability
            for ry, row_s in enumerate(g):
                for rx, bit in enumerate(row_s):
                    if bit == "1":
                        put_mat(gx + rx, gy + ry + 1, txt_shd, (MAT_TUNIC, MAT_BOOT_CUFF))
            for ry, row_s in enumerate(g):
                for rx, bit in enumerate(row_s):
                    if bit == "1":
                        put_mat(gx + rx, gy + ry, txt_w, (MAT_TUNIC, MAT_BOOT_CUFF))

    def draw_starburst(cx: int, cy: int, r: int = 3) -> None:
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                d = math.hypot(dx, dy)
                ang_s = math.atan2(dy, dx)
                spoke = r - 0.65 + 0.85 * abs(math.cos(ang_s * 4.0))
                if d <= spoke - 0.85:
                    put_mat(cx + dx, cy + dy, star_hi if d <= 1.2 else star_y, (MAT_TUNIC, MAT_BOOT_CUFF, MAT_BUCKLE))
                elif d <= spoke + 0.15:
                    put_mat(cx + dx, cy + dy, star_rim, (MAT_TUNIC, MAT_BOOT_CUFF, MAT_BUCKLE))

    if fwd_z > 0.22:
        # 1. Cute deadpan-plump Tapioca face (• — •) inside the big oval window
        ex_l, ey_l = to_px(anchors["eye_l"])
        ex_r, ey_r = to_px(anchors["eye_r"])
        mx, my = to_px(anchors["mouth"])
        if fwd_z > 0.72:
            for ex, ey in ((ex_r, ey_r), (ex_l, ey_l)):
                for dy in (0, 1):
                    for dx in (0, 1):
                        put_mat(ex + dx - 1, ey + dy - 1, ink, (MAT_SKIN,))
                out_dx = -2 if ex == ex_r else 1
                put_mat(ex + out_dx, ey + 1, blush, (MAT_SKIN,))
            # Cute clean horizontal dash mouth '—'
            for dx in (-2, -1, 0, 1):
                put_mat(mx + dx, my, ink, (MAT_SKIN,))
        else:
            # 3/4 FRONT view: keep both bead eyes clean inside the cream oval
            look_s = 1 if fwd_x >= 0 else -1
            near_is_l = anchors["eye_l"][2] >= anchors["eye_r"][2]
            if near_is_l:
                ex_r -= look_s
                if abs(ex_l - ex_r) < 5:
                    ex_r = ex_l + look_s * 5
                for dy in (0, 1):
                    for dx in (0, 1):
                        put_mat(ex_l + dx - 1, ey_l + dy - 1, ink, (MAT_SKIN,))
                put_mat(ex_r, ey_r - 1, ink, (MAT_SKIN,))
                put_mat(ex_r, ey_r, ink, (MAT_SKIN,))
            else:
                ex_l -= look_s
                if abs(ex_r - ex_l) < 5:
                    ex_l = ex_r + look_s * 5
                for dy in (0, 1):
                    for dx in (0, 1):
                        put_mat(ex_r + dx - 1, ey_r + dy - 1, ink, (MAT_SKIN,))
                put_mat(ex_l, ey_l - 1, ink, (MAT_SKIN,))
                put_mat(ex_l, ey_l, ink, (MAT_SKIN,))
            put_mat(mx, my, ink, (MAT_SKIN,))
            put_mat(mx + look_s, my, ink, (MAT_SKIN,))

        # 2. Arched white 'TAPI' / 'POTATO' lettering cleanly above the face on upper pink snack bag!
        tx1, ty1 = to_px(anchors["txt_tapi"])
        tx2, ty2 = to_px(anchors["txt_potato"])
        if fwd_z > 0.72:
            draw_bag_word(tx1, ty1, "TAPI", step_x=4, arch=0.12)
            draw_bag_word(tx2, ty2, "POTATO", step_x=4, arch=0.08)
        else:
            look_s = 1 if fwd_x >= 0 else -1
            draw_bag_word(tx1 - look_s * 2, ty1, "TAPI", step_x=4, arch=0.08)
            draw_bag_word(tx2 - look_s * 2, ty2, "POTA", step_x=4, arch=0.06)

        # 3. Bright yellow 8-point starburst badge on front-left of pink bag!
        sx, sy = to_px(anchors["star"])
        if fwd_z > 0.40 or fwd_x <= 0.15:
            draw_starburst(sx, sy, r=3 if fwd_z > 0.72 else 2)
    elif fwd_z >= -0.16:
        # Pure SIDE profile: single visible bead eye peeking out the oval window + side starburst if facing left
        look_s = 1 if fwd_x >= 0 else -1
        near_k = "eye_l" if anchors["eye_l"][2] >= anchors["eye_r"][2] else "eye_r"
        ex, ey = to_px(anchors[near_k])
        ex -= look_s
        put_mat(ex, ey - 1, ink, (MAT_SKIN,))
        put_mat(ex, ey, ink, (MAT_SKIN,))
        mx, my = to_px(anchors["mouth"])
        put_mat(mx - look_s, my, ink, (MAT_SKIN,))
    else:
        # BACK & 3/4 BACK view: cute pastel snack-bag nutrition facts box + tiny barcode on the back of the packet!
        bkx, bky = to_px(anchors["back_label"])
        hw_l = 5 if fwd_z < -0.72 else 3
        for dy in range(-4, 5):
            for dx in range(-hw_l, hw_l + 1):
                is_border = abs(dx) == hw_l or abs(dy) == 4
                put_mat(bkx + dx, bky + dy, lbl_ink if is_border else lbl_bg, (MAT_TUNIC, MAT_BOOT_CUFF))
        # Tiny barcode stripes inside bottom half of nutrition box
        for dx in range(-hw_l + 1, hw_l, 2):
            for dy in (0, 1, 2):
                put_mat(bkx + dx, bky + dy, lbl_ink, (MAT_TUNIC, MAT_BOOT_CUFF))
        for dx in range(-hw_l + 1, hw_l):
            put_mat(bkx + dx, bky - 2, lbl_ink, (MAT_TUNIC, MAT_BOOT_CUFF))

    # 4. Crisp 1px warm-cocoa San-X seam framing the two chubby stubby feet (10/12) against the lower belly (20)
    #    and the two cute stubby U-arms (40/44) where they overlap the snack bag (30)! Zero marks on center tummy!
    part = buf.part
    zbuf = buf.z
    is_foot = (part == 10) | (part == 12)
    is_arm = (part == 40) | (part == 44)
    is_belly = part == 20
    is_bag = part == 30
    foot_seam = np.zeros((h, w), dtype=bool)
    arm_seam = np.zeros((h, w), dtype=bool)
    for dy_s, dx_s in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        p_nb = np.roll(np.roll(part, dy_s, axis=0), dx_s, axis=1)
        z_nb = np.roll(np.roll(zbuf, dy_s, axis=0), dx_s, axis=1)
        foot_seam |= is_belly & ((p_nb == 10) | (p_nb == 12)) & ((z_nb - zbuf) > 0.45)
        arm_seam |= (is_bag | (part == 36)) & ((p_nb == 40) | (p_nb == 44)) & ((z_nb - zbuf) > 0.45)
    # Avoid wrapping borders at edges of buffer
    foot_seam[0, :] = foot_seam[-1, :] = foot_seam[:, 0] = foot_seam[:, -1] = False
    arm_seam[0, :] = arm_seam[-1, :] = arm_seam[:, 0] = arm_seam[:, -1] = False
    albedo[foot_seam] = seam_ink
    albedo[arm_seam] = seam_ink


def _add_smooth_snack_pouch(
    buf: OrthoPixelBuffer,
    bag_origin: tuple[float, float, float],
    R_bag: np.ndarray,
    squash_x: float,
    squash_y: float,
) -> None:
    """
    Single continuous C2 analytic pillowed foil snack-pouch ray-solver for 'hero_tapi_potato'.
    Replaces ~20 overlapping spheres with one silky-smooth rectangular-pillow pouch tapering cleanly
    from a round open bottom (around the chubby potato tummy) to a thin flat crimped top foil seal,
    eliminating horizontal sausage folds and lumpy bottom ruffles across all 24 camera angles!
    """
    c_cam = buf.to_cam(bag_origin)
    R_tot = buf.char_to_cam @ R_bag
    x0, x1, y0, y1 = buf._screen_bbox(
        float(c_cam[0] - 22.0),
        float(c_cam[0] + 22.0),
        float(c_cam[1] - 18.0),
        float(c_cam[1] + 24.0),
    )
    if x0 >= x1 or y0 >= y1:
        return

    dx = buf.gx[y0:y1, x0:x1] - c_cam[0]
    dy = buf.gy[y0:y1, x0:x1] - c_cam[1]
    u0x = R_tot[0, 0] * dx + R_tot[1, 0] * dy
    u0y = R_tot[0, 1] * dx + R_tot[1, 1] * dy
    u0z = R_tot[0, 2] * dx + R_tot[1, 2] * dy
    dz_rx = float(R_tot[2, 0])
    dz_ry = float(R_tot[2, 1])
    dz_rz = float(R_tot[2, 2])
    inv_sx = 1.0 / max(1e-4, squash_x)
    inv_sy = 1.0 / max(1e-4, squash_y)

    def eval_pouch(ox: np.ndarray, oy: np.ndarray, oz: np.ndarray, dz_s: np.ndarray):
        lx = (ox + dz_rx * dz_s) * inv_sx
        ly = (oy + dz_ry * dz_s) * inv_sy
        lz = (oz + dz_rz * dz_s) * inv_sx
        y_bot = -1.15 + 0.55 * np.clip(lz / 11.0, 0.0, 1.0)
        y_top = 19.6 + 0.38 * np.cos(lx * (math.pi / 2.1))
        t = np.clip((ly + 1.15) / 21.15, 0.0, 1.0)
        hx = 14.2 - 0.50 * (t ** 2.4) - 0.80 * ((1.0 - t) ** 4.5)
        hz = 2.05 + 9.15 * ((1.0 - (t ** 2.15)) ** 0.72)
        f_val = (np.abs(lx) / hx) ** 3.2 + (np.abs(lz) / hz) ** 2.2 - 1.0
        inside = (ly >= y_bot) & (ly <= y_top) & (f_val <= 0.0)
        return inside, lx, ly, lz, y_bot, y_top, t, hx, hz

    # Coarse 64-step orthographic scan along +Z_cam to bracket the frontmost hit
    n_steps = 64
    zs = np.linspace(-20.0, 20.0, n_steps, dtype=np.float32)
    inside_3d, *_ = eval_pouch(u0x[None, :, :], u0y[None, :, :], u0z[None, :, :], zs[:, None, None])
    hit = np.any(inside_3d, axis=0)
    if not np.any(hit):
        return

    # Frontmost (largest index k) where inside_3d is True
    idx_grid = np.where(inside_3d, np.arange(n_steps, dtype=np.int32)[:, None, None], -1)
    best_k = np.max(idx_grid, axis=0)

    # 10 vectorized bisection steps strictly on hit pixels for sub-pixel exact surface depth
    u0x_h = u0x[hit]
    u0y_h = u0y[hit]
    u0z_h = u0z[hit]
    bk_h = best_k[hit]
    lo = zs[bk_h].copy()
    hi = np.where(bk_h < n_steps - 1, zs[np.minimum(bk_h + 1, n_steps - 1)], zs[-1] + 0.8)
    for _ in range(10):
        mid = 0.5 * (lo + hi)
        is_in, *_ = eval_pouch(u0x_h, u0y_h, u0z_h, mid)
        lo = np.where(is_in, mid, lo)
        hi = np.where(is_in, hi, mid)

    _, lx, ly, lz, y_bot, y_top, t, hx, hz = eval_pouch(u0x_h, u0y_h, u0z_h, lo)
    z_hit_h = c_cam[2] + lo

    cur_z = buf.z[y0:y1, x0:x1]
    win_h = z_hit_h > cur_z[hit]
    if not np.any(win_h):
        return

    # Smooth analytic pouch gradient normal (gentle vertical gradient -> zero horizontal wrinkle bands!)
    ax = np.maximum(1e-4, np.abs(lx) / hx)
    az = np.maximum(1e-4, np.abs(lz) / hz)
    nx_l = np.sign(lx) * 3.2 * (ax ** 2.2) / hx
    nz_l = np.sign(lz) * 2.2 * (az ** 1.2) / hz
    ny_l = (
        0.16 * (t - 0.32)
        + np.where(ly > y_top - 0.45, 0.65, 0.0)
        - np.where(ly < y_bot + 0.40, 0.45, 0.0)
    )
    nx_c = R_tot[0, 0] * nx_l + R_tot[0, 1] * ny_l + R_tot[0, 2] * nz_l
    ny_c = R_tot[1, 0] * nx_l + R_tot[1, 1] * ny_l + R_tot[1, 2] * nz_l
    nz_c = R_tot[2, 0] * nx_l + R_tot[2, 1] * ny_l + R_tot[2, 2] * nz_l
    nlen = np.maximum(1e-6, np.sqrt(nx_c * nx_c + ny_c * ny_c + nz_c * nz_c))
    nx_c = (nx_c / nlen) * 0.75
    ny_c = (ny_c / nlen) * 0.75 + 0.25 * 0.15
    nz_c = (nz_c / nlen) * 0.75 + 0.25 * 0.98
    nlen2 = np.maximum(1e-6, np.sqrt(nx_c * nx_c + ny_c * ny_c + nz_c * nz_c))
    nx_c /= nlen2
    ny_c /= nlen2
    nz_c /= nlen2

    # Flush pastel bands directly on the smooth pouch (top crimped seal + lower-front chip window!)
    is_pastel = (ly >= 17.8) | ((lz > 3.2) & (ly <= 5.2) & (np.abs(lx) <= 12.6))
    mat_h = np.where(is_pastel, MAT_BOOT_CUFF, MAT_TUNIC).astype(np.int32)

    hit_ys, hit_xs = np.where(hit)
    wy = hit_ys[win_h]
    wx = hit_xs[win_h]
    cur_z[wy, wx] = z_hit_h[win_h]
    buf.mat[y0:y1, x0:x1][wy, wx] = mat_h[win_h]
    buf.part[y0:y1, x0:x1][wy, wx] = 30
    n_sub = buf.nrm[y0:y1, x0:x1]
    n_sub[wy, wx, 0] = nx_c[win_h]
    n_sub[wy, wx, 1] = ny_c[win_h]
    n_sub[wy, wx, 2] = nz_c[win_h]


def bake_hero_tapi_potato() -> dict[str, Image.Image]:
    """
    24-View Multi-Pitch True 2D3D Character: 'Bé Khoai Tây Tapi Potato' (hero_tapi_potato, 16x24 of 64x64).
    Extra-Plump, Extra-Chubby Sumikko Gurashi Tapioca Mascot wearing a smooth pillowy pink 'TAPI POTATO' snack bag:
      - Smooth, clean, fat cream-yellow Tapioca lower belly (ZERO belly button!) standing on TWO unmistakable
        chubby stubby waddling legs/feet with crisp paw-cuff seams
      - Smooth continuous C2 pillowed magenta-pink 'TAPI POTATO' foil snack pouch with flat micro-scallop top seal
      - Smooth golden potato chips & 8-point yellow starburst sticker framing the peeking cream oval face (• — •)
      - Two tiny stubby cream-yellow U-mitten arms poking through the front lower bag + cute nutrition label on the back!
    """
    fw, fh = 64, 64
    anim_schedule = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    ramps = {
        MAT_SKIN: make_6tone_ramp("#8c6d3e", "#b89658", "#dec07a", "#f5df9b", "#fff0bd", "#fffbe0"),        # Warm buttery cream-yellow Tapioca body & face!
        MAT_TUNIC: make_6tone_ramp("#7a2052", "#a8326e", "#d44a8c", "#ee6aa8", "#fa93c4", "#ffc8e2"),       # Vibrant puffed magenta-pink 'TAPI POTATO' bag!
        MAT_BOOT_CUFF: make_6tone_ramp("#a34674", "#cc6898", "#eb94bc", "#fcbdd8", "#ffe0ee", "#fff7fb"),   # Pastel-pink/white crimped top seal & lower chip window!
        MAT_BUCKLE: make_6tone_ramp("#7d5218", "#ad7624", "#d99e36", "#f5c654", "#ffe27d", "#fff7bd"),      # Golden crispy potato chips!
    }
    alb_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw_deg in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 12.0 if pitch_deg > 20.0 else (10.0 if pitch_deg < 0.0 else 9.5)
        for c_idx, (anim, phase) in enumerate(anim_schedule):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)
            ang = phase * math.tau
            active_wpn_hand = "right" if (20.0 < yaw_deg < 160.0) else "left"

            bob = torso_lean = torso_twist = bag_sway = 0.0
            stride_r = stride_l = lift_r = lift_l = arm_swing_r = arm_swing_l = slash_swing = 0.0
            squash_x = squash_y = 1.0
            if anim == "idle":
                s_id = math.sin(ang) if phase > 0.0 else 0.0
                bob = s_id * 0.55
                squash_x = 1.0 - s_id * 0.03
                squash_y = 1.0 + s_id * 0.03
                bag_sway = 2.6 + s_id * 1.1
            elif anim == "walk":
                s = math.sin(ang)
                c_w = abs(math.cos(ang))
                bob = c_w * 1.45 - 0.25
                squash_x = 1.0 + (0.5 - c_w) * 0.07
                squash_y = 1.0 - (0.5 - c_w) * 0.07
                stride_l, stride_r = s * 2.4, -s * 2.4
                lift_l = max(0.0, math.cos(ang)) * 1.8
                lift_r = max(0.0, -math.cos(ang)) * 1.8
                arm_swing_l, arm_swing_r = -s * 1.8, s * 1.8
                torso_twist = -s * 8.5
                torso_lean = 3.5
                bag_sway = 2.6 + s * 3.6
            elif anim == "attack":
                wpn_sign = 1.0 if active_wpn_hand == "left" else -1.0
                bag_sway = 2.6
                if phase < 0.25:
                    u = phase / 0.25
                    slash_swing = -0.85 * u
                    torso_twist = wpn_sign * 18.0 * u
                    bag_sway = 2.6 + wpn_sign * 4.5 * u
                elif phase < 0.58:
                    u = (phase - 0.25) / 0.33
                    slash_swing = -0.85 + 2.35 * (1.0 - (1.0 - u) ** 2)
                    torso_twist = wpn_sign * (18.0 - 42.0 * u)
                    torso_lean = 7.0 * u
                    bag_sway = 2.6 - wpn_sign * 5.8 * u
                else:
                    u = (phase - 0.58) / 0.42
                    slash_swing = 1.50 * (1.0 - u)
                    torso_twist = -wpn_sign * 24.0 * (1.0 - u)
                    torso_lean = 7.0 * (1.0 - u)

            R_torso = rot_y(torso_twist) @ rot_x(torso_lean)
            R_bag = R_torso @ rot_z(bag_sway)
            bag_origin = (0.0, 13.8 + bob, -0.1)

            def body_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_torso @ np.array([lx * squash_x, ly * squash_y, lz * squash_x], dtype=np.float32)
                return (float(v[0]), float(12.6 + bob + v[1]), float(v[2]))

            def bag_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_bag @ np.array([lx * squash_x, ly * squash_y, lz * squash_x], dtype=np.float32)
                return (float(bag_origin[0] + v[0]), float(bag_origin[1] + v[1]), float(bag_origin[2] + v[2]))

            # 1. TWO UNMISTAKABLE CHUBBY STUBBY LEGS/FEET ('2 cái chân ngắn mũm mĩm') clearly protruding below belly!
            for side_idx, (sx, stride, lift) in enumerate(((-5.6, stride_r, lift_r), (5.6, stride_l, lift_l))):
                pb = 10 + side_idx * 2
                leg_top = (sx * 0.90, 4.8 + bob * 0.4 + lift * 0.4, 0.9 + stride * 0.45)
                ankle_p = (sx, 1.95 + lift, 2.1 + stride * 0.85)
                buf.add_tapered_capsule(leg_top, ankle_p, 2.45, 2.25, MAT_SKIN, pb)
                buf.add_ellipsoid(
                    (sx, 1.85 + lift, 2.55 + stride * 0.85),
                    (2.75, 1.85, 3.25),
                    MAT_SKIN,
                    pb,
                    local_rot=rot_y(-14.0 if sx < 0 else 14.0),
                )

            # 2. CLEAN, SMOOTH, EXTRA-CHUBBY CREAM-YELLOW TAPIOCA BELLY (bottom y ≈ 3.3 -> crisp arch above feet!)
            buf.add_ellipsoid(
                body_pt(0.0, -2.0, 0.15),
                (13.3 * squash_x, 7.3 * squash_y, 11.4 * squash_x),
                MAT_SKIN,
                20,
                local_rot=R_torso,
            )

            # 3. SMOOTH CONTINUOUS C2 PILLOWED PINK 'TAPI POTATO' SNACK POUCH (ZERO horizontal sausage wrinkles!)
            _add_smooth_snack_pouch(buf, bag_origin, R_bag, squash_x, squash_y)

            # 4. SMOOTH GOLDEN CRISPY POTATO CHIPS tucked neatly around the lower-front window!
            for chip_x, chip_y, chip_z, ch_rx, ch_ry in (
                (-9.4, 0.5, 8.6, 2.55, 2.0),
                (-7.2, 2.2, 9.7, 2.40, 1.9),
                (-5.8, -0.7, 9.9, 2.55, 1.8),
                (7.2, 2.0, 9.7, 2.40, 1.9),
                (9.4, 0.6, 8.6, 2.55, 2.0),
                (6.0, -0.7, 9.9, 2.55, 1.8),
                (0.0, -0.9, 10.4, 2.95, 1.65),
            ):
                buf.add_ellipsoid(
                    bag_pt(chip_x, chip_y, chip_z), (ch_rx, ch_ry, 1.25), MAT_BUCKLE, 36, local_rot=R_bag,
                )

            # 5. SMOOTH OVAL PINK FACE CUTOUT RIM & BIG PLUMP PEEKING CREAM-YELLOW TAPIOCA FACE!
            buf.add_ellipsoid(bag_pt(0.0, 2.7, 9.6), (8.6, 6.3, 2.0), MAT_TUNIC, 34, local_rot=R_bag)
            buf.add_ellipsoid(bag_pt(0.0, 2.7, 10.2), (7.5, 5.5, 2.8), MAT_SKIN, 22, local_rot=R_bag)

            # 6. TINY ADORABLE STUBBY CREAM-YELLOW U-MITTEN ARMS poking through front/side bag cutouts!
            for is_left_arm in (False, True):
                side_s = 1.0 if is_left_arm else -1.0
                arm_id = 44 if is_left_arm else 40
                is_wpn_arm = (active_wpn_hand == "left" and is_left_arm) or (active_wpn_hand == "right" and not is_left_arm)
                swing = arm_swing_l if is_left_arm else arm_swing_r
                sh = bag_pt(side_s * 6.2, -0.8, 9.0)
                if is_wpn_arm and anim == "attack":
                    paw = bag_pt(side_s * (9.2 - slash_swing * 3.8), -1.2 + slash_swing * 2.2, 11.8 + slash_swing * 3.2)
                else:
                    paw = bag_pt(side_s * 6.8, -2.3, 11.1 + swing * 0.55)
                buf.add_tapered_capsule(sh, paw, 1.75, 1.55, MAT_SKIN, arm_id)
                buf.add_ellipsoid(paw, (1.75, 1.60, 1.65), MAT_SKIN, arm_id, local_rot=R_bag)

            anchors = {
                "eye_l": buf.to_cam(bag_pt(3.4, 3.2, 12.9)),
                "eye_r": buf.to_cam(bag_pt(-3.4, 3.2, 12.9)),
                "mouth": buf.to_cam(bag_pt(0.0, 1.5, 13.1)),
                "txt_tapi": buf.to_cam(bag_pt(0.0, 14.2, 7.6)),
                "txt_potato": buf.to_cam(bag_pt(0.0, 9.9, 9.4)),
                "star": buf.to_cam(bag_pt(-10.0, 2.2, 9.0)),
                "back_label": buf.to_cam(bag_pt(0.0, 8.2, -10.05)),
                "fwd_cam": buf.char_to_cam @ (R_bag @ np.array([0.0, 0.0, 1.0], dtype=np.float32)),
            }

            f_alb, f_nrm, f_emi = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats={},
                spec_mat_ids={MAT_BUCKLE},
                skin_mat_ids={MAT_SKIN, MAT_TUNIC, MAT_BOOT_CUFF},
                crown_y_min=26.0,
                outline_ink=(68, 38, 46),
                post_paint_fn=lambda a, _e, b, anc=anchors: _stamp_tapi_potato_face(a, b, anc),
            )
            ox, oy = c_idx * fw, r_idx * fh
            alb_sheet.paste(f_alb, (ox, oy))
            nrm_sheet.paste(f_nrm, (ox, oy))
            emi_sheet.paste(f_emi, (ox, oy))

    _verify_sheet_margins("hero_tapi_potato", alb_sheet, fw, fh)
    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_sheet.save(out_dir / "hero_tapi_potato_albedo.png")
    nrm_sheet.save(out_dir / "hero_tapi_potato_normal.png")
    emi_sheet.save(out_dir / "hero_tapi_potato_emissive.png")
    return {"albedo": alb_sheet, "normal": nrm_sheet, "emissive": emi_sheet}


# Exact vertical head-bob (in art pixels) per col (0..15) shared with Player2D3D._HAT_PROP_COL_BOB_PX
# so the movement-driven spinning propeller quad locks sub-pixel accurately onto the cap axle pin!
LOLLIPOP_KID_COL_BOB_PX: tuple[float, ...] = (
    0.0, 0.45, 0.0, -0.45,
    1.15, 0.50, -0.25, 1.15, 0.50, -0.25,
    0.20, 0.70, 0.95, 0.55, 0.25, 0.0,
)


def _add_striped_propeller_cap(
    buf: OrthoPixelBuffer,
    cap_center: tuple[float, float, float],
    R_head: np.ndarray,
    rx: float,
    ry: float,
    rz: float,
    mat_red: int,
    mat_yellow: int,
    part_id: int = 30,
) -> None:
    """
    Analytic 3D dome beanie cap with alternating cherry-red and golden-yellow vertical gore stripes
    wrapping cleanly across all 360° yaw & 3 pitch bands (zero vertical seams!).
    """
    c_cam = buf.to_cam(cap_center)
    R_tot = buf.char_to_cam @ R_head
    rad_max = max(rx, ry, rz) + 2.0
    x0, x1, y0, y1 = buf._screen_bbox(
        float(c_cam[0] - rad_max),
        float(c_cam[0] + rad_max),
        float(c_cam[1] - rad_max),
        float(c_cam[1] + rad_max),
    )
    if x0 >= x1 or y0 >= y1:
        return

    dx = buf.gx[y0:y1, x0:x1] - c_cam[0]
    dy = buf.gy[y0:y1, x0:x1] - c_cam[1]
    u0x = R_tot[0, 0] * dx + R_tot[1, 0] * dy
    u0y = R_tot[0, 1] * dx + R_tot[1, 1] * dy
    u0z = R_tot[0, 2] * dx + R_tot[1, 2] * dy
    dz_rx = float(R_tot[2, 0])
    dz_ry = float(R_tot[2, 1])
    dz_rz = float(R_tot[2, 2])
    irx, iry, irz = 1.0 / rx, 1.0 / ry, 1.0 / rz

    # Solve exact quadratic ellipsoid intersection (frontmost hit along +Z_cam)
    ax = dz_rx * irx
    ay = dz_ry * iry
    az = dz_rz * irz
    bx = u0x * irx
    by = u0y * iry
    bz = u0z * irz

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

    # Keep only upper dome hemisphere (ly >= -0.45) so cap perches cleanly on top of head!
    in_dome = ly >= -0.45
    if not np.any(in_dome):
        return

    hy, hx = np.where(hit)
    hy, hx = hy[in_dome], hx[in_dome]
    lx_d, ly_d, lz_d = lx[in_dome], ly[in_dome], lz[in_dome]
    z_world = c_cam[2] + t_front[in_dome]

    # Outward ellipsoid normal rotated into camera space
    nlx = lx_d * (irx * irx)
    nly = ly_d * (iry * iry)
    nlz = lz_d * (irz * irz)
    nlen = np.maximum(1e-6, np.sqrt(nlx * nlx + nly * nly + nlz * nlz))
    nlx /= nlen
    nly /= nlen
    nlz /= nlen
    nx_c = R_tot[0, 0] * nlx + R_tot[0, 1] * nly + R_tot[0, 2] * nlz
    ny_c = R_tot[1, 0] * nlx + R_tot[1, 1] * nly + R_tot[1, 2] * nlz
    nz_c = R_tot[2, 0] * nlx + R_tot[2, 1] * nly + R_tot[2, 2] * nlz

    # 8 alternating cherry-red & golden-yellow vertical beanie panels around cap azimuth!
    ang_az = np.arctan2(lx_d, lz_d)
    stripe_idx = np.floor(((ang_az + math.pi) / math.tau) * 8.0 + 0.5).astype(np.int32)
    mat_arr = np.where((stripe_idx % 2) == 0, mat_red, mat_yellow).astype(np.int32)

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


def _stamp_lollipop_kid_face(
    albedo: np.ndarray,
    buf: OrthoPixelBuffer,
    anchors: dict[str, np.ndarray],
) -> None:
    """
    Stamp iconic goofy Propeller-Cap Lollipop Kid face (faithful to reference meme):
      - Two HUGE side-by-side bulging white goggle-eyes with crisp dark circular rims, big glossy black
        upward/inward-looking derpy pupils & bright white eye-shine dots
      - Two big rosy-pink round blushing cheek spots on the wide puffed cheeks
      - Curved inner cheek-dimple smile creases + wide happy U-smile
      - Two prominent square white buck-teeth sticking down below the center of the smile!
      - Subtle dark cap brim band framing the red-and-yellow striped beanie.
    Strictly normalizes horizontal fwd vector so Top-Tilt (+28°) & Low-Tilt (-16°) stay 100% crisp!
    """
    h, w = buf.h, buf.w
    ink = (20, 18, 28, 255)
    eye_white = (255, 255, 255, 255)
    eye_hi = (255, 255, 255, 255)
    blush_c = (252, 162, 183, 255)
    blush_hi = (255, 192, 208, 255)
    tooth_w = (255, 255, 255, 255)

    h_len = max(1e-4, math.hypot(float(anchors["fwd_cam"][0]), float(anchors["fwd_cam"][2])))
    fwd_z = float(anchors["fwd_cam"][2]) / h_len
    fwd_x = float(anchors["fwd_cam"][0]) / h_len

    def to_px(v: np.ndarray) -> tuple[int, int]:
        return (int(round(float(v[0]) + buf.cx_col)), int(round(h - 1 - buf.foot_row_from_bottom - float(v[1]))))

    def put_face(x: int, y: int, col: tuple[int, int, int, int], allowed_parts: tuple[int, ...] = (20, 24, 25)) -> None:
        if 0 <= x < w and 0 <= y < h and int(buf.part[y, x]) in allowed_parts:
            albedo[y, x] = col

    if fwd_z <= 0.16:
        return

    ex_l, ey_l = to_px(anchors["eye_l"])
    ex_r, ey_r = to_px(anchors["eye_r"])
    ch_l_x, ch_l_y = to_px(anchors["cheek_l"])
    ch_r_x, ch_r_y = to_px(anchors["cheek_r"])
    mx, my = to_px(anchors["mouth"])

    # 1. Rosy-pink round blushing spots on puffed outer cheeks (visible on Front, 3/4, & Side edge!)
    def _paint_blush(cx: int, cy: int, rx_b: float, ry_b: float) -> None:
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                d2 = (dx / max(1.0, rx_b)) ** 2 + (dy / max(1.0, ry_b)) ** 2
                if d2 <= 1.0:
                    put_face(cx + dx, cy + dy, blush_hi if d2 < 0.35 else blush_c, (20,))

    if fwd_z > 0.62:
        _paint_blush(ch_r_x, ch_r_y, 2.7, 2.5)
        _paint_blush(ch_l_x, ch_l_y, 2.7, 2.5)
    elif fwd_x > 0.0:
        _paint_blush(ch_l_x, ch_l_y, 2.2, 2.4)
        if fwd_z > 0.35:
            _paint_blush(ch_r_x, ch_r_y, 1.8, 2.2)
    else:
        _paint_blush(ch_r_x, ch_r_y, 2.2, 2.4)
        if fwd_z > 0.35:
            _paint_blush(ch_l_x, ch_l_y, 1.8, 2.2)

    # 2. Wide happy goofy U-smile, curved cheek-dimple folds & TWO SQUARE WHITE BUCK-TEETH!
    if fwd_z > 0.56:
        # Wide U-smile curve spanning between the puffed cheeks
        span = 5 if fwd_z > 0.80 else 4
        for dx in range(-span, span + 1):
            u = dx / float(max(1, span))
            sy = my - int(round((u * u) * 2.4))
            put_face(mx + dx, sy, ink, (20,))
        # Cute curved inner cheek dimple creases wrapping above each corner of the smile!
        for side_s in (-1, 1):
            dcx = mx + side_s * (span + 1)
            put_face(dcx, my - 3, ink, (20,))
            put_face(dcx + side_s, my - 2, ink, (20,))
            put_face(dcx, my - 1, ink, (20,))
        # TWO ICONIC SQUARE WHITE BUCK-TEETH below the center of the smile!
        # Left tooth at (mx-2..mx-1, my+1..my+2), Right tooth at (mx+1..mx+2, my+1..my+2) with crisp dark outline
        for tx in (mx - 2, mx - 1, mx, mx + 1, mx + 2):
            put_face(tx, my, ink, (20,))
            put_face(tx, my + 3, ink, (20,))
        for ty in (my + 1, my + 2):
            put_face(mx - 3, ty, ink, (20,))
            put_face(mx - 2, ty, tooth_w, (20,))
            put_face(mx - 1, ty, tooth_w, (20,))
            put_face(mx, ty, ink, (20,))
            put_face(mx + 1, ty, tooth_w, (20,))
            put_face(mx + 2, ty, tooth_w, (20,))
            put_face(mx + 3, ty, ink, (20,))
    elif fwd_z > 0.20:
        # 3/4 / near-side smile + visible buck-tooth notch!
        sgn = 1 if fwd_x > 0.0 else -1
        for dx in range(-2, 3):
            sy = my - int(round(((dx / 2.5) ** 2) * 1.4))
            put_face(mx + dx, sy, ink, (20,))
        put_face(mx + sgn, my + 1, tooth_w, (20,))
        put_face(mx + sgn, my + 2, ink, (20,))
        put_face(mx, my + 1, ink, (20,))

    # 3. TWO HUGE BULGING ROUND BUG-EYES with crisp 1px dark rings & big derpy glossy black pupils!
    def _paint_bug_eye(cx: int, cy: int, rx_e: float, ry_e: float, pupil_dx: int) -> None:
        ri_x = int(math.ceil(rx_e)) + 1
        ri_y = int(math.ceil(ry_e)) + 1
        for dy in range(-ri_y, ri_y + 1):
            for dx in range(-ri_x, ri_x + 1):
                d = math.hypot(dx / max(1.0, rx_e), dy / max(1.0, ry_e))
                if d <= 0.84:
                    put_face(cx + dx, cy + dy, eye_white)
                elif d <= 1.12:
                    put_face(cx + dx, cy + dy, ink)
        # Big glossy black upward/inward-tilted goofy pupil + bright white specular sparkle!
        px_c = cx + pupil_dx
        py_c = cy
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                if (dx * dx + dy * dy) <= 3.6:
                    put_face(px_c + dx, py_c + dy, ink)
        # Cute glossy white eye-shine dot in upper-inner pupil!
        put_face(px_c - 1 if pupil_dx >= 0 else px_c + 1, py_c - 1, eye_hi)
        put_face(px_c, py_c - 1, eye_hi)

    if fwd_z > 0.65:
        _paint_bug_eye(ex_r, ey_r, 4.1, 4.2, 0)
        _paint_bug_eye(ex_l, ey_l, 4.1, 4.2, 0)
    elif fwd_x > 0.0:
        _paint_bug_eye(ex_l, ey_l, 3.6, 4.0, 1)
        if fwd_z > 0.30:
            _paint_bug_eye(ex_r, ey_r, 2.8, 3.8, 1)
    else:
        _paint_bug_eye(ex_r, ey_r, 3.6, 4.0, -1)
        if fwd_z > 0.30:
            _paint_bug_eye(ex_l, ey_l, 2.8, 3.8, -1)


def bake_prop_hat_propeller() -> dict[str, Image.Image]:
    """
    Bake dedicated True 2D3D Spinning Hat Propeller overlay (8 spin angles x 3 pitch bands of 64x64):
      assets/characters/prop_hat_propeller_{albedo,normal,emissive}.png (512x192)
    Matches the EXACT OrthoPixelBuffer(64, 64, pitch_deg, foot_row_from_bottom) coordinate space of
    hero_lollipop_kid so the 2 pale-ice-blue blades sit pixel-locked on top of the striped cap stem
    and spin smoothly ONLY when the player moves!
    """
    fw, fh = 64, 64
    M_STEM = 1
    M_BLADE = 2
    ramps = {
        M_STEM: make_6tone_ramp("#11131c", "#1f2333", "#343b52", "#4e5878", "#7280a6", "#9eadcf"),
        M_BLADE: make_6tone_ramp("#5288b5", "#76b0db", "#9dd0f5", "#c4e6ff", "#e5f5ff", "#ffffff"),
    }
    alb_s = Image.new("RGBA", (fw * 8, fh * 3), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 3), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 3), (0, 0, 0, 0))

    hub_pos = (0.0, 38.6, -0.2)
    for p_i, (_pk, _pl, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS):
        foot_row = 11.0 if pitch_deg > 20.0 else (9.0 if pitch_deg < 0.0 else 8.5)
        for col in range(8):
            spin_deg = (col / 8.0) * 180.0
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(0.0)
            R_spin = rot_y(spin_deg)

            # Dark-iron center hub knob sitting right on top of the beanie axle pin
            buf.add_ellipsoid(hub_pos, (1.45, 1.35, 1.45), M_STEM, 10)
            # Two cute plump oval pale-ice-blue propeller blades with slight aerodynamic pitch!
            for s_b in (-1.0, 1.0):
                R_blade = R_spin @ rot_x(s_b * 14.0)
                v_off = R_spin @ np.array([s_b * 4.4, 0.0, 0.0], dtype=np.float32)
                b_c = (float(hub_pos[0] + v_off[0]), float(hub_pos[1] + v_off[1]), float(hub_pos[2] + v_off[2]))
                buf.add_ellipsoid(b_c, (4.0, 1.25, 2.05), M_BLADE, 20 if s_b < 0 else 21, local_rot=R_blade)

            fa, fn, fe = shade_ortho_buffer(
                buf, ramps, emissive_mats={}, spec_mat_ids={M_BLADE, M_STEM},
                skin_mat_ids=set(), crown_y_min=36.0, outline_ink=(20, 18, 28),
            )
            alb_s.paste(fa, (col * fw, p_i * fh))
            nrm_s.paste(fn, (col * fw, p_i * fh))
            emi_s.paste(fe, (col * fw, p_i * fh))

    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_s.save(out_dir / "prop_hat_propeller_albedo.png")
    nrm_s.save(out_dir / "prop_hat_propeller_normal.png")
    emi_s.save(out_dir / "prop_hat_propeller_emissive.png")
    return {"albedo": alb_s, "normal": nrm_s, "emissive": emi_s}


def _composite_lollipop_kid_preview_sheets(
    hero_sheets: dict[str, Image.Image],
    prop_sheets: dict[str, Image.Image],
) -> dict[str, Image.Image]:
    """Composite stationary (idle) & spinning (walk/attack) propeller blades onto hero sheet for turnaround QA previews."""
    fw, fh = 64, 64
    out_alb = hero_sheets["albedo"].copy()
    out_nrm = hero_sheets["normal"].copy()
    out_emi = hero_sheets["emissive"].copy()
    p_alb = prop_sheets["albedo"]
    p_nrm = prop_sheets["normal"]
    p_emi = prop_sheets["emissive"]
    for p_i in range(3):
        for d_i in range(8):
            r_idx = p_i * 8 + d_i
            for c_idx in range(16):
                # Idle cols 0..3 stay stationary; walk/attack cols 4..15 show lively spinning propeller!
                prop_col = 0 if c_idx <= 3 else ((c_idx - 4) * 2) % 8
                dy_px = -int(round(LOLLIPOP_KID_COL_BOB_PX[c_idx]))
                box_p = (prop_col * fw, p_i * fh, (prop_col + 1) * fw, (p_i + 1) * fh)
                cell_a = p_alb.crop(box_p)
                cell_n = p_nrm.crop(box_p)
                cell_e = p_emi.crop(box_p)
                ox, oy = c_idx * fw, r_idx * fh
                tmp_a = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
                tmp_a.alpha_composite(out_alb.crop((ox, oy, ox + fw, oy + fh)))
                tmp_a.alpha_composite(cell_a, (0, dy_px))
                out_alb.paste(tmp_a, (ox, oy))
                # Also overlay normals where propeller has alpha
                pa_arr = np.asarray(cell_a)
                if np.any(pa_arr[..., 3] > 0):
                    dst_n = out_nrm.crop((ox, oy, ox + fw, oy + fh))
                    dst_n.paste(cell_n, (0, dy_px), cell_a)
                    out_nrm.paste(dst_n, (ox, oy))
                    dst_e = out_emi.crop((ox, oy, ox + fw, oy + fh))
                    dst_e.alpha_composite(cell_e, (0, dy_px))
                    out_emi.paste(dst_e, (ox, oy))
    return {"albedo": out_alb, "normal": out_nrm, "emissive": out_emi}


def bake_hero_lollipop_kid() -> tuple[dict[str, Image.Image], dict[str, Image.Image]]:
    """
    24-View Multi-Pitch True 2D3D Character: 'Bé Chong Chóng Kẹo Mút' (hero_lollipop_kid, 16x24 of 64x64)
    + Movement-Driven Spinning Propeller Overlay (prop_hat_propeller, 8x3 of 64x64):
      - Tiny marshmallow-white chibi body, outstretched stubby arms & short stubby legs
      - Oversized puffed-cheek goofy white head, huge touching round bug-eyes, rosy-pink blushing cheeks,
        big happy smile & two prominent square white buck-teeth
      - Red-and-yellow vertical-striped beanie cap + vertical black axle stem (propeller blades driven
        dynamically by 3D movement speed in Player2D3D & PeerPlayer2D3D!).
    """
    fw, fh = 64, 64
    anim_schedule = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    M_CAP_RED = 2
    M_CAP_YEL = 3
    M_STEM = 4
    ramps = {
        MAT_SKIN: make_6tone_ramp("#8d92b0", "#b2b8d4", "#d2d8ee", "#ebeefa", "#f8faff", "#ffffff"),
        M_CAP_RED: make_6tone_ramp("#6e101c", "#a31929", "#d92638", "#f54251", "#ff7582", "#ffb8bf"),
        M_CAP_YEL: make_6tone_ramp("#7a4d0e", "#b37416", "#e09c22", "#f8c53a", "#ffe470", "#fff7bd"),
        M_STEM: make_6tone_ramp("#11131c", "#1f2333", "#343b52", "#4e5878", "#7280a6", "#9eadcf"),
    }
    alb_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw_deg in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 11.0 if pitch_deg > 20.0 else (9.0 if pitch_deg < 0.0 else 8.5)
        for c_idx, (anim, phase) in enumerate(anim_schedule):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)
            ang = phase * math.tau
            active_wpn_hand = "right" if (20.0 < yaw_deg < 160.0) else "left"

            bob = LOLLIPOP_KID_COL_BOB_PX[c_idx]
            torso_twist = head_tilt_z = 0.0
            stride_r = stride_l = lift_r = lift_l = arm_swing_r = arm_swing_l = slash_swing = 0.0
            if anim == "idle":
                s_id = math.sin(ang) if phase > 0.0 else 0.0
                head_tilt_z = s_id * 1.4
            elif anim == "walk":
                s = math.sin(ang)
                stride_l, stride_r = s * 2.6, -s * 2.6
                lift_l = max(0.0, math.cos(ang)) * 2.0
                lift_r = max(0.0, -math.cos(ang)) * 2.0
                arm_swing_l, arm_swing_r = -s * 2.0, s * 2.0
                torso_twist = -s * 9.0
                head_tilt_z = s * 2.8
            elif anim == "attack":
                wpn_sign = 1.0 if active_wpn_hand == "left" else -1.0
                if phase < 0.25:
                    u = phase / 0.25
                    slash_swing = -0.90 * u
                    torso_twist = wpn_sign * 16.0 * u
                    head_tilt_z = wpn_sign * 3.5 * u
                elif phase < 0.58:
                    u = (phase - 0.25) / 0.33
                    slash_swing = -0.90 + 2.45 * (1.0 - (1.0 - u) ** 2)
                    torso_twist = wpn_sign * (16.0 - 38.0 * u)
                    head_tilt_z = -wpn_sign * 4.5 * u
                else:
                    u = (phase - 0.58) / 0.42
                    slash_swing = 1.55 * (1.0 - u)
                    torso_twist = -wpn_sign * 22.0 * (1.0 - u)
                    head_tilt_z = -wpn_sign * 4.5 * (1.0 - u)

            R_torso = rot_y(torso_twist)
            R_head = rot_y(torso_twist * 0.65) @ rot_z(head_tilt_z)

            def body_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_torso @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(7.5 + bob * 0.8 + v[1]), float(v[2]))

            def head_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_head @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(19.8 + bob + v[1]), float(v[2]))

            # 1. TWO TINY STUBBY MARSHMALLOW-WHITE LEGS with clear U-gap between them (meme chibi silhouette!)
            for side_idx, (sx, stride, lift) in enumerate(((-3.1, stride_r, lift_r), (3.1, stride_l, lift_l))):
                p_hip = (sx * 0.92, 5.2 + bob * 0.5 + lift * 0.35, stride * 0.4)
                p_ft = (sx * 1.08, 1.45 + lift, 0.6 + stride * 0.85)
                buf.add_tapered_capsule(p_hip, p_ft, 1.95, 1.55, MAT_SKIN, 10)
                buf.add_ellipsoid((sx * 1.08, 1.35 + lift, 0.9 + stride * 0.85), (1.75, 1.25, 2.05), MAT_SKIN, 10)

            # 2. TINY COMPACT MARSHMALLOW-WHITE CHIBI TORSO (narrower than giant head!)
            buf.add_ellipsoid(body_pt(0.0, 0.2, 0.0), (5.0, 4.3, 4.4), MAT_SKIN, 10, local_rot=R_torso)

            # 3. TWO OUTSTRETCHED STUBBY LITTLE WHITE ARMS + ROUND BALL HANDS (seamless part_id=10!)
            for is_left_arm in (False, True):
                side_s = 1.0 if is_left_arm else -1.0
                is_wpn_arm = (active_wpn_hand == "left" and is_left_arm) or (active_wpn_hand == "right" and not is_left_arm)
                swing = arm_swing_l if is_left_arm else arm_swing_r
                sh = body_pt(side_s * 4.2, 1.6, 0.2)
                if is_wpn_arm and anim == "attack":
                    hand_p = body_pt(side_s * (8.6 - slash_swing * 2.2), 1.4 + slash_swing * 2.4, 2.8 + slash_swing * 3.0)
                else:
                    hand_p = body_pt(side_s * 8.6, 0.2 + abs(swing) * 0.25, 0.8 + swing * 0.75)
                buf.add_tapered_capsule(sh, hand_p, 1.65, 1.35, MAT_SKIN, 10)
                buf.add_ellipsoid(hand_p, (1.65, 1.60, 1.65), MAT_SKIN, 10)

            # 4. OVERSIZED PUFFED-CHEEK GOOFY MARSHMALLOW-WHITE HEAD (all shared part_id=20 -> ZERO internal seams!)
            # Upper round cranium dome
            buf.add_ellipsoid(head_pt(0.0, 2.2, 0.0), (10.6, 8.6, 10.0), MAT_SKIN, 20, local_rot=R_head)
            # Extra-wide chubby hamster-puffed lower cheeks & chin!
            buf.add_ellipsoid(head_pt(0.0, -3.2, 0.7), (13.6, 6.4, 10.6), MAT_SKIN, 20, local_rot=R_head)
            for sx_c in (-1.0, 1.0):
                buf.add_ellipsoid(head_pt(sx_c * 9.2, -3.0, 2.4), (5.5, 4.9, 4.8), MAT_SKIN, 20, local_rot=R_head)
            # Subtle 3D bulging eye domes on upper front face so normal map catches round goggle-eye highlights!
            for sx_e, ep_id in ((-1.0, 24), (1.0, 25)):
                buf.add_ellipsoid(head_pt(sx_e * 4.1, 2.1, 8.2), (4.1, 4.2, 2.8), MAT_SKIN, ep_id, local_rot=R_head)

            # 5. RED-AND-YELLOW VERTICAL-STRIPED BEANIE CAP perched cleanly on top of head!
            _add_striped_propeller_cap(
                buf, head_pt(0.0, 9.6, -0.2), R_head,
                rx=6.9, ry=5.6, rz=6.9, mat_red=M_CAP_RED, mat_yellow=M_CAP_YEL, part_id=30,
            )
            # Vertical dark-iron propeller axle stem rising cleanly from top of striped beanie!
            stem_bot = (0.0, 34.4 + bob, -0.2)
            stem_top = (0.0, 38.4 + bob, -0.2)
            buf.add_tapered_capsule(stem_bot, stem_top, 0.90, 0.85, M_STEM, 32)
            buf.add_ellipsoid((0.0, 34.8 + bob, -0.2), (1.55, 0.85, 1.55), M_STEM, 32)

            anchors = {
                "eye_l": buf.to_cam(head_pt(4.1, 2.1, 11.0)),
                "eye_r": buf.to_cam(head_pt(-4.1, 2.1, 11.0)),
                "cheek_l": buf.to_cam(head_pt(10.0, -2.5, 7.6)),
                "cheek_r": buf.to_cam(head_pt(-10.0, -2.5, 7.6)),
                "mouth": buf.to_cam(head_pt(0.0, -4.6, 11.3)),
                "fwd_cam": buf.char_to_cam @ (R_head @ np.array([0.0, 0.0, 1.0], dtype=np.float32)),
            }

            f_alb, f_nrm, f_emi = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats={},
                spec_mat_ids={M_STEM},
                skin_mat_ids={MAT_SKIN, M_CAP_RED, M_CAP_YEL},
                crown_y_min=30.0,
                outline_ink=(20, 18, 28),
                post_paint_fn=lambda a, _e, b, anc=anchors: _stamp_lollipop_kid_face(a, b, anc),
            )
            ox, oy = c_idx * fw, r_idx * fh
            alb_sheet.paste(f_alb, (ox, oy))
            nrm_sheet.paste(f_nrm, (ox, oy))
            emi_sheet.paste(f_emi, (ox, oy))

    _verify_sheet_margins("hero_lollipop_kid", alb_sheet, fw, fh)
    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_sheet.save(out_dir / "hero_lollipop_kid_albedo.png")
    nrm_sheet.save(out_dir / "hero_lollipop_kid_normal.png")
    emi_sheet.save(out_dir / "hero_lollipop_kid_emissive.png")

    prop_sheets = bake_prop_hat_propeller()
    return {"albedo": alb_sheet, "normal": nrm_sheet, "emissive": emi_sheet}, prop_sheets


def bake_prop_hat_propeller_hamster() -> dict[str, Image.Image]:
    """
    Bake dedicated True 2D3D 3-Blade Butter-Yellow Spinning Hat Propeller overlay
    (8 spin angles x 3 pitch bands of 64x64 -> 512x192) for `hero_propeller_hamster`:
      assets/characters/prop_hat_propeller_hamster_{albedo,normal,emissive}.png
    3 plump butter-yellow petal blades spaced 120 deg apart spin seamlessly across 8 frames
    (120 deg / 8 = 15 deg per frame) and stay pixel-locked on top of the coral-pink baseball cap!
    """
    fw, fh = 64, 64
    M_HUB = 1
    M_BLADE = 2
    ramps = {
        M_HUB: make_6tone_ramp("#8c6522", "#b88932", "#deaf48", "#f7d46c", "#ffea99", "#fff9d4"),
        M_BLADE: make_6tone_ramp("#9c7830", "#c79e46", "#e8c462", "#fae086", "#fff1b3", "#fffce0"),
    }
    alb_s = Image.new("RGBA", (fw * 8, fh * 3), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 3), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 3), (0, 0, 0, 0))

    hub_pos = (0.0, 31.5, -0.2)
    for p_i, (_pk, _pl, pitch_deg) in enumerate(CHARACTER_PITCH_BANDS):
        foot_row = 11.0 if pitch_deg > 20.0 else (9.0 if pitch_deg < 0.0 else 8.5)
        for col in range(8):
            # 3-fold rotational symmetry -> 120 deg full seamless loop across 8 frames
            spin_deg = 22.0 + (col / 8.0) * 120.0
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(0.0)

            # Warm golden-butter central spinner hub button
            buf.add_ellipsoid(hub_pos, (1.45, 1.38, 1.45), M_HUB, 10)
            # Three cute plump butter-yellow petal blades spaced 120 deg apart with gentle upward V-tilt!
            for b_i in range(3):
                ang_b = spin_deg + b_i * 120.0
                R_b = rot_y(ang_b)
                R_blade = R_b @ rot_z(15.0) @ rot_x(22.0)
                v_off = R_b @ np.array([3.65, 0.72, 0.0], dtype=np.float32)
                b_c = (float(hub_pos[0] + v_off[0]), float(hub_pos[1] + v_off[1]), float(hub_pos[2] + v_off[2]))
                buf.add_ellipsoid(b_c, (3.35, 1.32, 2.05), M_BLADE, 20 + b_i, local_rot=R_blade)

            fa, fn, fe = shade_ortho_buffer(
                buf, ramps, emissive_mats={}, spec_mat_ids={M_BLADE, M_HUB},
                skin_mat_ids=set(), crown_y_min=30.0, outline_ink=(26, 20, 26),
            )
            alb_s.paste(fa, (col * fw, p_i * fh))
            nrm_s.paste(fn, (col * fw, p_i * fh))
            emi_s.paste(fe, (col * fw, p_i * fh))

    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_s.save(out_dir / "prop_hat_propeller_hamster_albedo.png")
    nrm_s.save(out_dir / "prop_hat_propeller_hamster_normal.png")
    emi_s.save(out_dir / "prop_hat_propeller_hamster_emissive.png")
    return {"albedo": alb_s, "normal": nrm_s, "emissive": emi_s}


def _stamp_propeller_hamster_face(
    albedo: np.ndarray,
    buf: OrthoPixelBuffer,
    anchors: dict[str, np.ndarray],
) -> None:
    """
    Stamp adorable kawaii hand-drawn mochi hamster facial details matching reference artwork:
      - Glossy black bead eyes with subtle upper catchlight
      - Tiny pastel coral-pink oval nose
      - Twin diagonal coral-pink cheek blush marks (// on viewer-left, \\ on viewer-right)
      - Wavy 'w' mouth resting over the top of the pastel-pink spiral lollipop
      - Crisp spiral candy swirl line drawn inside the pastel-pink lollipop disc
      - Delicate curved dark whisker/ear flicks curling outward just below each round ear!
    """
    h, w = buf.h, buf.w
    ink = (26, 20, 26, 255)
    eye_hi = (255, 252, 248, 255)
    nose_c = (246, 150, 156, 255)
    nose_hi = (255, 184, 188, 255)
    blush_c = (244, 134, 140, 255)
    swirl_ink = (42, 26, 36, 255)

    h_len = max(1e-4, math.hypot(float(anchors["fwd_cam"][0]), float(anchors["fwd_cam"][2])))
    fwd_z = float(anchors["fwd_cam"][2]) / h_len
    fwd_x = float(anchors["fwd_cam"][0]) / h_len

    def to_px(v: np.ndarray) -> tuple[int, int]:
        return (int(round(float(v[0]) + buf.cx_col)), int(round(h - 1 - buf.foot_row_from_bottom - float(v[1]))))

    def put_part(x: int, y: int, col: tuple[int, int, int, int], parts: tuple[int, ...]) -> None:
        if 0 <= x < w and 0 <= y < h and int(buf.part[y, x]) in parts:
            albedo[y, x] = col

    def put_any(x: int, y: int, col: tuple[int, int, int, int]) -> None:
        if 0 <= x < w and 0 <= y < h:
            albedo[y, x] = col

    # 1. Delicate outward-curling whisker/cheek flicks just below each round ear (Front & 3/4 Front)
    if fwd_z > 0.32:
        for wk, sgn_w in (("whisk_r", -1), ("whisk_l", 1)):
            wx, wy = to_px(anchors[wk])
            # Draw 2-3px tiny curled lash/whisker flick curving gently outward & upward
            put_any(wx, wy, ink)
            put_any(wx + sgn_w, wy, ink)
            put_any(wx + sgn_w * 2, wy - 1, ink)

    if fwd_z <= 0.14:
        return

    ex_l, ey_l = to_px(anchors["eye_l"])
    ex_r, ey_r = to_px(anchors["eye_r"])
    nx, ny = to_px(anchors["nose"])
    ch_l_x, ch_l_y = to_px(anchors["cheek_l"])
    ch_r_x, ch_r_y = to_px(anchors["cheek_r"])
    mx, my = to_px(anchors["mouth"])
    lx, ly = to_px(anchors["lolli"])

    # 2. Glossy black bead eyes (clean solid 2x2 kawaii bead dots matching reference!)
    def _paint_bead_eye(cx: int, cy: int, big: bool) -> None:
        if big:
            for dy in (0, 1):
                for dx in (0, 1):
                    put_part(cx + dx, cy + dy, ink, (20,))
        else:
            put_part(cx, cy, ink, (20,))
            put_part(cx, cy + 1, ink, (20,))

    if fwd_z > 0.62:
        _paint_bead_eye(ex_r, ey_r, True)
        _paint_bead_eye(ex_l, ey_l, True)
    elif fwd_x > 0.0:
        _paint_bead_eye(ex_l, ey_l, True)
        if fwd_z > 0.30:
            _paint_bead_eye(ex_r, ey_r, False)
    else:
        _paint_bead_eye(ex_r, ey_r, True)
        if fwd_z > 0.30:
            _paint_bead_eye(ex_l, ey_l, False)

    # 3. Tiny pastel coral-pink oval nose centered right between/below eyes
    put_part(nx, ny, nose_hi, (20,))
    put_part(nx + 1, ny, nose_c, (20,))
    if fwd_z > 0.65:
        put_part(nx - 1, ny, nose_c, (20,))

    # 4. Twin diagonal coral-pink blush marks (// on viewer-left, \\ on viewer-right!)
    def _paint_blush_pair(cx: int, cy: int, slant_right: bool) -> None:
        s = 1 if slant_right else -1
        # First slanted stroke
        put_part(cx - 1, cy - 1, blush_c, (20,))
        put_part(cx - 1 + s, cy, blush_c, (20,))
        put_part(cx - 1 + s, cy + 1, blush_c, (20,))
        # Second parallel slanted stroke
        put_part(cx + 1, cy - 1, blush_c, (20,))
        put_part(cx + 1 + s, cy, blush_c, (20,))
        put_part(cx + 1 + s, cy + 1, blush_c, (20,))

    if fwd_z > 0.62:
        _paint_blush_pair(ch_r_x, ch_r_y, False)
        _paint_blush_pair(ch_l_x, ch_l_y, True)
    elif fwd_x > 0.0:
        _paint_blush_pair(ch_l_x, ch_l_y, True)
    else:
        _paint_blush_pair(ch_r_x, ch_r_y, False)

    # 5. Cute wavy 'w' hamster mouth arching right over the pastel-pink lollipop!
    if fwd_z > 0.56:
        for dx, dy in ((-4, 0), (-3, 0), (-2, -1), (-1, 0), (0, 0), (1, -1), (2, -1), (3, 0), (4, -1)):
            put_part(mx + dx, my + dy, ink, (20,))
    elif fwd_z > 0.24:
        for dx, dy in ((-2, 0), (-1, -1), (0, 0), (1, -1), (2, 0)):
            put_part(mx + dx, my + dy, ink, (20,))

    # 6. Crisp spiral candy swirl line on the pastel-pink lollipop disc (part 26)!
    if fwd_z > 0.30:
        swirl_pts = [
            (0, 0), (1, 0), (1, -1), (0, -2), (-1, -2), (-2, -1),
            (-2, 0), (-2, 1), (-1, 2), (0, 2), (1, 2), (2, 1),
        ]
        for dx, dy in swirl_pts:
            put_part(lx + dx, ly + dy, swirl_ink, (26,))


def bake_hero_propeller_hamster() -> tuple[dict[str, Image.Image], dict[str, Image.Image]]:
    """
    24-View Multi-Pitch True 2D3D Character: 'Bé Hamster Chong Chóng Kẹo Hồng'
    (`hero_propeller_hamster`, 16x24 of 64x64 = 1024x1536)
    + Dedicated 3-Blade Butter-Yellow Spinning Hat Propeller (`prop_hat_propeller_hamster`, 8x3 of 64x64):
      - Squat chubby warm cream-peach mochi hamster (#FFF0D6) with super-wide puffed cheeks,
        round ears, outward whisker flicks, glossy bead eyes, coral-pink nose & diagonal cheek blush
      - Pastel-pink spiral lollipop chomped in the wavy 'w' mouth with white stick angled down-right
      - Coral-pink baseball cap (#FF828B) + pastel-lime curved visor brim (#D4F2A5) + yellow stem pin
      - Pastel-lime & coral-pink mini backpack with shoulder straps hugging the shoulders & peeking on 3/4!
    """
    fw, fh = 64, 64
    anim_schedule = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    M_CAP_CORAL = 2
    M_LIME = 3
    M_STEM_YEL = 4
    M_LOLLI_PINK = 5
    M_LOLLI_STICK = 6
    ramps = {
        MAT_SKIN: make_6tone_ramp("#b8916b", "#d4ae84", "#e8c89e", "#f7deb9", "#ffeed4", "#fffaf0"),
        M_CAP_CORAL: make_6tone_ramp("#822c38", "#b34452", "#db606e", "#f57d87", "#ff9ea6", "#ffd1d6"),
        M_LIME: make_6tone_ramp("#567038", "#7d9c56", "#a6c478", "#c8e39a", "#dff2b8", "#f2fce0"),
        M_STEM_YEL: make_6tone_ramp("#9c7830", "#c79e46", "#e8c462", "#fae086", "#fff1b3", "#fffce0"),
        M_LOLLI_PINK: make_6tone_ramp("#a6587c", "#cc78a0", "#eb9cc2", "#ffc2df", "#ffdef0", "#fff5fa"),
        M_LOLLI_STICK: make_6tone_ramp("#9698b0", "#babcd4", "#d9dcf0", "#eef0fa", "#f8faff", "#ffffff"),
    }
    alb_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw_deg in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 11.0 if pitch_deg > 20.0 else (9.0 if pitch_deg < 0.0 else 8.5)
        for c_idx, (anim, phase) in enumerate(anim_schedule):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)
            ang = phase * math.tau
            active_wpn_hand = "right" if (20.0 < yaw_deg < 160.0) else "left"

            bob = LOLLIPOP_KID_COL_BOB_PX[c_idx]
            torso_twist = head_tilt_z = 0.0
            stride_r = stride_l = lift_r = lift_l = arm_swing_r = arm_swing_l = slash_swing = 0.0
            if anim == "idle":
                s_id = math.sin(ang) if phase > 0.0 else 0.0
                head_tilt_z = s_id * 0.5
            elif anim == "walk":
                s = math.sin(ang)
                stride_l, stride_r = s * 2.2, -s * 2.2
                lift_l = max(0.0, math.cos(ang)) * 1.7
                lift_r = max(0.0, -math.cos(ang)) * 1.7
                arm_swing_l, arm_swing_r = -s * 1.6, s * 1.6
                torso_twist = -s * 7.5
                head_tilt_z = s * 0.8
            elif anim == "attack":
                wpn_sign = 1.0 if active_wpn_hand == "left" else -1.0
                if phase < 0.25:
                    u = phase / 0.25
                    slash_swing = -0.85 * u
                    torso_twist = wpn_sign * 13.0 * u
                    head_tilt_z = wpn_sign * 0.8 * u
                elif phase < 0.58:
                    u = (phase - 0.25) / 0.33
                    slash_swing = -0.85 + 2.30 * (1.0 - (1.0 - u) ** 2)
                    torso_twist = wpn_sign * (13.0 - 30.0 * u)
                    head_tilt_z = -wpn_sign * 0.8 * u
                else:
                    u = (phase - 0.58) / 0.42
                    slash_swing = 1.45 * (1.0 - u)
                    torso_twist = -wpn_sign * 17.0 * (1.0 - u)
                    head_tilt_z = -wpn_sign * 0.8 * (1.0 - u)

            R_torso = rot_y(torso_twist)
            R_head = rot_y(torso_twist * 0.55) @ rot_z(head_tilt_z)

            def body_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_torso @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(6.2 + bob * 0.75 + v[1]), float(v[2]))

            def head_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_head @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(16.4 + bob + v[1]), float(v[2]))

            # 1. TWO TINY CHUBBY STUBBY HAMSTER FEET close together at the very bottom!
            for sx, stride, lift in ((-2.4, stride_r, lift_r), (2.4, stride_l, lift_l)):
                p_hip = (sx * 0.85, 3.8 + bob * 0.5 + lift * 0.3, stride * 0.35)
                p_ft = (sx * 0.96, 1.35 + lift, 0.55 + stride * 0.75)
                buf.add_tapered_capsule(p_hip, p_ft, 1.85, 1.45, MAT_SKIN, 10)
                buf.add_ellipsoid((sx * 0.96, 1.25 + lift, 0.85 + stride * 0.75), (1.65, 1.15, 1.85), MAT_SKIN, 10)

            # 2. SQUAT ROUND CHUBBY MOCHI BELLY (compact underneath massive puffed cheeks!)
            buf.add_ellipsoid(body_pt(0.0, 0.2, 0.3), (6.4, 4.7, 5.4), MAT_SKIN, 10, local_rot=R_torso)

            # 3. TINY STUBBY HAMSTER PAWS + PASTEL-LIME BACKPACK SHOULDER STRAPS!
            for is_left_arm in (False, True):
                side_s = 1.0 if is_left_arm else -1.0
                is_wpn_arm = (active_wpn_hand == "left" and is_left_arm) or (active_wpn_hand == "right" and not is_left_arm)
                swing = arm_swing_l if is_left_arm else arm_swing_r
                sh = body_pt(side_s * 5.2, 1.4, 0.4)
                if is_wpn_arm and anim == "attack":
                    hand_p = body_pt(side_s * (8.4 - slash_swing * 1.8), 1.4 + slash_swing * 2.0, 2.6 + slash_swing * 2.6)
                else:
                    hand_p = body_pt(side_s * 8.1, 0.6 + abs(swing) * 0.2, 1.0 + swing * 0.65)
                buf.add_tapered_capsule(sh, hand_p, 1.65, 1.35, MAT_SKIN, 10)
                buf.add_ellipsoid(hand_p, (1.55, 1.45, 1.55), MAT_SKIN, 10)
                # Pastel-lime backpack shoulder strap wrapping neatly over the shoulder & armpit!
                strap_f = body_pt(side_s * 5.6, 2.0, 1.8)
                strap_b = body_pt(side_s * 5.6, 1.4, -3.2)
                buf.add_tapered_capsule(strap_f, strap_b, 1.10, 1.10, M_LIME, 42 if is_left_arm else 43)

            # 4. PASTEL-LIME & CORAL-PINK MINI BACKPACK ON THE BACK (peeks out adorably on 3/4 & full 3D on side/back!)
            buf.add_ellipsoid(body_pt(0.0, 2.8, -5.9), (7.6, 5.7, 4.5), M_LIME, 40, local_rot=R_torso)
            # Coral-pink top flap crest & rear + side accent pockets!
            buf.add_ellipsoid(body_pt(0.0, 6.8, -5.3), (5.0, 2.1, 3.0), M_CAP_CORAL, 41, local_rot=R_torso)
            buf.add_ellipsoid(body_pt(0.0, 1.8, -9.3), (4.6, 3.4, 1.6), M_CAP_CORAL, 44, local_rot=R_torso)
            for sx_p in (-1.0, 1.0):
                buf.add_ellipsoid(body_pt(sx_p * 6.6, 2.2, -5.7), (1.7, 2.5, 2.4), M_CAP_CORAL, 45 if sx_p > 0 else 46, local_rot=R_torso)

            # 5. MASSIVE PUFFED-CHEEK MOCHI HAMSTER HEAD + TWO ROUND HAMSTER EARS (seamless part_id=20!)
            # Upper rounded hamster cranium
            buf.add_ellipsoid(head_pt(0.0, 1.8, -0.2), (9.4, 7.6, 8.6), MAT_SKIN, 20, local_rot=R_head)
            # Super-wide chubby hamster cheek pouches!
            buf.add_ellipsoid(head_pt(0.0, -2.8, 0.5), (12.4, 6.2, 9.6), MAT_SKIN, 20, local_rot=R_head)
            for sx_c in (-1.0, 1.0):
                buf.add_ellipsoid(head_pt(sx_c * 8.4, -2.6, 1.8), (5.4, 5.0, 4.9), MAT_SKIN, 20, local_rot=R_head)
            # Two cute round hamster ears sitting outside the baseball cap rim
            for sx_e, ear_pid in ((-1.0, 21), (1.0, 22)):
                buf.add_ellipsoid(head_pt(sx_e * 8.0, 6.4, -0.4), (2.55, 2.65, 1.75), MAT_SKIN, ear_pid, local_rot=R_head)

            # 6. PASTEL-PINK SPIRAL LOLLIPOP HELD IN MOUTH + ANGLED WHITE STICK DOWN-RIGHT!
            lolli_c = head_pt(0.5, -5.2, 8.9)
            buf.add_ellipsoid(lolli_c, (3.5, 3.4, 1.15), M_LOLLI_PINK, 26, local_rot=R_head)
            stick_top = head_pt(1.6, -7.8, 8.8)
            stick_bot = head_pt(3.6, -11.4, 8.4)
            buf.add_tapered_capsule(stick_top, stick_bot, 0.90, 0.84, M_LOLLI_STICK, 27)

            # 7. CORAL-PINK BASEBALL CAP CROWN + PASTEL-LIME CURVED VISOR BRIM!
            buf.add_ellipsoid(head_pt(0.0, 8.2, -0.3), (6.8, 4.8, 6.8), M_CAP_CORAL, 30, local_rot=R_head)
            # Sculpted curved pastel-lime visor brim arching smoothly across forehead
            brim_curve = [
                (-5.6, 5.0, 3.8), (-4.0, 5.9, 6.2), (-2.0, 6.3, 7.6),
                (0.0, 6.4, 8.2), (2.0, 6.3, 7.6), (4.0, 5.9, 6.2), (5.6, 5.0, 3.8),
            ]
            for bi in range(len(brim_curve) - 1):
                p0 = head_pt(*brim_curve[bi])
                p1 = head_pt(*brim_curve[bi + 1])
                r_mid = 1.42 if bi in (2, 3) else (1.28 if bi in (1, 4) else 1.08)
                buf.add_tapered_capsule(p0, p1, r_mid, r_mid, M_LIME, 31)
            # Fill visor bridge slightly back into coral cap forehead so zero gap on top-down +28 deg pitch!
            buf.add_ellipsoid(head_pt(0.0, 5.8, 5.8), (5.2, 1.45, 2.8), M_LIME, 31, local_rot=R_head)

            # 8. BUTTER-YELLOW AXLE STEM PIN ON CAP CROWN (matches prop_hat_propeller_hamster hub_pos!)
            stem_bot = (0.0, 29.0 + bob, -0.2)
            stem_top = (0.0, 31.4 + bob, -0.2)
            buf.add_tapered_capsule(stem_bot, stem_top, 0.95, 0.90, M_STEM_YEL, 32)
            buf.add_ellipsoid((0.0, 29.3 + bob, -0.2), (1.55, 0.85, 1.55), M_STEM_YEL, 32)

            anchors = {
                "eye_l": buf.to_cam(head_pt(4.5, 1.8, 8.6)),
                "eye_r": buf.to_cam(head_pt(-4.5, 1.8, 8.6)),
                "nose": buf.to_cam(head_pt(0.0, 0.6, 9.4)),
                "cheek_l": buf.to_cam(head_pt(8.2, -1.6, 7.4)),
                "cheek_r": buf.to_cam(head_pt(-8.2, -1.6, 7.4)),
                "mouth": buf.to_cam(head_pt(-0.2, -2.8, 10.0)),
                "lolli": buf.to_cam(head_pt(0.5, -5.2, 9.9)),
                "whisk_l": buf.to_cam(head_pt(10.6, 4.0, 0.4)),
                "whisk_r": buf.to_cam(head_pt(-10.6, 4.0, 0.4)),
                "fwd_cam": buf.char_to_cam @ (R_head @ np.array([0.0, 0.0, 1.0], dtype=np.float32)),
            }

            f_alb, f_nrm, f_emi = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats={},
                spec_mat_ids={M_STEM_YEL, M_LOLLI_PINK},
                skin_mat_ids={MAT_SKIN, M_CAP_CORAL, M_LIME, M_LOLLI_STICK},
                crown_y_min=26.0,
                outline_ink=(26, 20, 26),
                post_paint_fn=lambda a, _e, b, anc=anchors: _stamp_propeller_hamster_face(a, b, anc),
            )
            ox, oy = c_idx * fw, r_idx * fh
            alb_sheet.paste(f_alb, (ox, oy))
            nrm_sheet.paste(f_nrm, (ox, oy))
            emi_sheet.paste(f_emi, (ox, oy))

    _verify_sheet_margins("hero_propeller_hamster", alb_sheet, fw, fh)
    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_sheet.save(out_dir / "hero_propeller_hamster_albedo.png")
    nrm_sheet.save(out_dir / "hero_propeller_hamster_normal.png")
    emi_sheet.save(out_dir / "hero_propeller_hamster_emissive.png")

    prop_sheets = bake_prop_hat_propeller_hamster()
    return {"albedo": alb_sheet, "normal": nrm_sheet, "emissive": emi_sheet}, prop_sheets


def _stamp_chiikawa_face(
    albedo: np.ndarray,
    buf: OrthoPixelBuffer,
    anchors: dict[str, np.ndarray],
    variant: str,
    bangs_front_mask: np.ndarray | None = None,
) -> None:
    """Stamp authentic Nagano-style pixel expressions (eyes, brows, :3 mouth + tongue, striped pink cheeks) for Chiikawa / Hachiware / Usagi!"""
    h, w = buf.h, buf.w
    ink = (54, 32, 26, 255)
    blush = (248, 174, 198, 255)
    blush_hash = (164, 82, 102, 255)
    tongue = (242, 126, 152, 255)
    white_hi = (255, 255, 255, 255)
    h_len = max(1e-4, math.hypot(float(anchors["fwd_cam"][0]), float(anchors["fwd_cam"][2])))
    fwd_z = float(anchors["fwd_cam"][2]) / h_len
    fwd_x = float(anchors["fwd_cam"][0]) / h_len

    def to_px(v: np.ndarray) -> tuple[int, int]:
        return (int(round(float(v[0]) + buf.cx_col)), int(round(h - 1 - buf.foot_row_from_bottom - float(v[1]))))

    def put_skin(x: int, y: int, col: tuple[int, int, int, int] = ink) -> None:
        if 0 <= x < w and 0 <= y < h and int(buf.mat[y, x]) == MAT_SKIN:
            albedo[y, x] = col

    # Hachiware's sky-blue inverted-V bangs transition directly into white fur with zero dark border!
    _ = bangs_front_mask

    if fwd_z > 0.30:
        # 1. Rosy-pink oval cheek blushes with delicate Nagano diagonal/vertical hash lines!
        cheek_rx = 2 if fwd_z > 0.72 else 1
        for ck in ("cheek_l", "cheek_r"):
            cx, cy = to_px(anchors[ck])
            for dy in (-1, 0, 1):
                for dx in range(-cheek_rx, cheek_rx + 1):
                    if abs(dx) == cheek_rx and abs(dy) == 1 and cheek_rx >= 2:
                        continue
                    put_skin(cx + dx, cy + dy, blush)
            # Crisp 2-3 subtle blush hash ticks inside the pink oval
            if fwd_z > 0.72:
                for hx_off in (-1, 1):
                    put_skin(cx + hx_off, cy, blush_hash)
                    put_skin(cx + hx_off, cy - 1 if hx_off < 0 else cy + 1, blush_hash)
            else:
                put_skin(cx, cy, blush_hash)

        # 2. Cute eyebrows above eyes
        for bk in ("brow_l", "brow_r"):
            bx, by = to_px(anchors[bk])
            put_skin(bx, by, ink)
            if fwd_z > 0.72:
                put_skin(bx + (1 if bk == "brow_l" else -1), by, ink)

        # 3. Character-distinct expressive eyes (faithful to Reference Image 1!)
        for ek in ("eye_l", "eye_r"):
            ex, ey = to_px(anchors[ek])
            if variant == "chiikawa":
                # Gentle happy curved smiling arch eyes (⌒ ⌒) with clean breathing room above :3 mouth!
                put_skin(ex - 1, ey, ink)
                put_skin(ex, ey - 1, ink)
                if fwd_z > 0.65:
                    put_skin(ex + 1, ey - 1, ink)
                    put_skin(ex + 2, ey, ink)
                else:
                    put_skin(ex + 1, ey, ink)
            elif variant == "hachiware":
                # Cheerful crisp dark espresso cat eyes (2x2 clean dots, super readable!)
                put_skin(ex, ey, ink)
                put_skin(ex, ey + 1, ink)
                if fwd_z > 0.72:
                    put_skin(ex + 1, ey, ink)
                    put_skin(ex + 1, ey + 1, ink)
            else:
                # Usagi: Big round bright sparkling eyes ("Yaha!") with crisp white catchlight!
                if fwd_z > 0.72:
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            if abs(dx) == 1 and abs(dy) == 1:
                                continue
                            put_skin(ex + dx, ey + dy, ink)
                    put_skin(ex, ey, white_hi)
                else:
                    for dy in (0, 1):
                        for dx in (0, 1):
                            put_skin(ex + dx, ey + dy, ink)
                    put_skin(ex, ey, white_hi)

        # 4. Iconic :3 (ω) mouth (+ cute rosy-pink tongue dot for Hachiware & Usagi!)
        mx, my = to_px(anchors["mouth"])
        put_skin(mx, my, ink)
        put_skin(mx - 1, my + 1, ink)
        put_skin(mx + 1, my + 1, ink)
        put_skin(mx - 2, my, ink)
        put_skin(mx + 2, my, ink)
        if variant in ("hachiware", "usagi"):
            put_skin(mx, my + 1, tongue)
            put_skin(mx, my + 2, tongue)
            put_skin(mx - 1, my + 2, ink)
            put_skin(mx + 1, my + 2, ink)
        else:
            # Chiikawa's gentle tiny chin-smile under the :3
            put_skin(mx, my + 2, ink)
    elif fwd_z >= -0.10:
        # Pure SIDE profile: crisp single eye, blush dot & snout hint!
        look_s = 1 if fwd_x >= 0 else -1
        near_e = "eye_l" if anchors["eye_l"][2] >= anchors["eye_r"][2] else "eye_r"
        near_c = "cheek_l" if anchors["cheek_l"][2] >= anchors["cheek_r"][2] else "cheek_r"
        ex, ey = to_px(anchors[near_e])
        cx, cy = to_px(anchors[near_c])
        put_skin(cx, cy, blush)
        put_skin(cx - look_s, cy, blush)
        put_skin(cx, cy + 1, blush_hash)
        if variant == "chiikawa":
            put_skin(ex, ey, ink)
            put_skin(ex - look_s, ey + 1, ink)
        elif variant == "usagi":
            put_skin(ex, ey, ink)
            put_skin(ex - look_s, ey, ink)
            put_skin(ex, ey + 1, ink)
            put_skin(ex - look_s, ey + 1, ink)
            put_skin(ex, ey, white_hi)
        else:
            put_skin(ex, ey, ink)
            put_skin(ex, ey + 1, ink)
        mx, my = to_px(anchors["mouth"])
        put_skin(mx, my, ink)
        put_skin(mx - look_s, my + 1, ink)


def bake_chiikawa_member(variant: str) -> dict[str, Image.Image]:
    """8-dir Faceted 2D3D Pixel Plush Hero Baker for the Chiikawa Trio (16x8 of 64x64):
      - 'chiikawa'  : Snow-white bear with small round ears, white pom-pom ball tail & pastel-pink Sasumata
      - 'hachiware' : Snow-white cat with sky-blue inverted-V bangs cap, pointed sky-blue cat ears, upturned sky-blue cat tail & blue Sasumata
      - 'usagi'     : Butter-cream yellow rabbit with tall close-set upright pink-lined rabbit ears, contrasting pure-white bunny tail & golden staff
    """
    fw, fh = 64, 64
    anim_schedule = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )

    MAT_CAP = MAT_HOOD         # Hachiware sky-blue cap/ears/tail
    MAT_INNER_EAR = MAT_TRIM   # Usagi pastel-pink inner ear lining
    MAT_WHITE_TAIL = MAT_PANTS # Usagi contrasting pure-white fluffy bunny tail

    ramp_white = make_6tone_ramp("#8c8fae", "#b5b8d4", "#d9dcf0", "#eef0fa", "#f9faff", "#ffffff")
    ramp_blue = make_6tone_ramp("#1f5a96", "#2c7ec4", "#44a6eb", "#6cc8fa", "#a8e2ff", "#e0f6ff")
    ramp_butter = make_6tone_ramp("#9c7a48", "#c4a064", "#e3c78a", "#f5e3b0", "#fcf2cf", "#fffdf0")
    ramp_pink = make_6tone_ramp("#b55c78", "#d97a98", "#f29eb8", "#ffc2d6", "#ffe0eb", "#fff5f9")
    ramp_gold = make_6tone_ramp("#7d4d16", "#b87624", "#e8a938", "#ffd45c", "#fff09e", "#ffffff")

    if variant == "chiikawa":
        ramps = {
            MAT_SKIN: ramp_white,
            MAT_WEAPON_HILT: ramp_pink,
            MAT_WEAPON_EMI: make_6tone_ramp("#d96a90", "#f78fb3", "#ffbdd6", "#ffe6f0", "#ffffff", "#ffffff"),
        }
        emi_map = {MAT_WEAPON_EMI: ((255, 240, 248), (255, 132, 178))}
    elif variant == "hachiware":
        ramps = {
            MAT_SKIN: ramp_white,
            MAT_CAP: ramp_blue,
            MAT_WEAPON_HILT: ramp_blue,
            MAT_WEAPON_EMI: make_6tone_ramp("#2b82d4", "#54b4ff", "#9ce0ff", "#dff6ff", "#ffffff", "#ffffff"),
        }
        emi_map = {MAT_WEAPON_EMI: ((235, 250, 255), (76, 192, 255))}
    else:  # usagi
        ramps = {
            MAT_SKIN: ramp_butter,
            MAT_INNER_EAR: ramp_pink,
            MAT_WHITE_TAIL: ramp_white,
            MAT_WEAPON_HILT: ramp_gold,
            MAT_WEAPON_EMI: make_6tone_ramp("#cc7a18", "#f5a628", "#ffd454", "#fff3a8", "#ffffff", "#ffffff"),
        }
        emi_map = {MAT_WEAPON_EMI: ((255, 250, 212), (255, 194, 58))}

    alb_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw_deg in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 12.5 if pitch_deg > 20.0 else (10.5 if pitch_deg < 0.0 else 10.0)
        for c_idx, (anim, phase) in enumerate(anim_schedule):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)
            ang = phase * math.tau
            active_wpn_hand = "right" if (20.0 < yaw_deg < 160.0) else "left"

            bob = torso_lean = torso_twist = ear_bob = wag = 0.0
            stride_r = stride_l = lift_r = lift_l = arm_swing_r = arm_swing_l = slash_swing = 0.0
            if anim == "idle":
                bob = math.sin(ang) * 0.45 if phase > 0.0 else 0.0
                ear_bob = math.sin(ang) * 0.45 if phase > 0.0 else 0.0
                wag = math.sin(ang) * 0.65 if phase > 0.0 else 0.0
            elif anim == "walk":
                s = math.sin(ang)
                # Usagi hops extra bouncily!
                hop_amp = 1.45 if variant == "usagi" else 1.05
                bob = abs(math.cos(ang)) * hop_amp - 0.20
                stride_l, stride_r = s * 2.4, -s * 2.4
                lift_l = max(0.0, math.cos(ang)) * 1.95
                lift_r = max(0.0, -math.cos(ang)) * 1.95
                arm_swing_l, arm_swing_r = -s * 1.9, s * 1.9
                torso_twist = -s * 6.5
                torso_lean = 3.6
                ear_bob = math.cos(ang) * (1.5 if variant == "usagi" else 0.8)
                wag = s * 1.3
            elif anim == "attack":
                wpn_sign = 1.0 if active_wpn_hand == "left" else -1.0
                if phase < 0.25:
                    u = phase / 0.25
                    slash_swing = -0.85 * u
                    torso_twist = wpn_sign * 18.0 * u
                elif phase < 0.58:
                    u = (phase - 0.25) / 0.33
                    slash_swing = -0.85 + 2.30 * (1.0 - (1.0 - u) ** 2)
                    torso_twist = wpn_sign * (18.0 - 42.0 * u)
                    torso_lean = 7.5 * u
                    ear_bob = 1.4 * u
                else:
                    u = (phase - 0.58) / 0.42
                    slash_swing = 1.45 * (1.0 - u)
                    torso_twist = -wpn_sign * 24.0 * (1.0 - u)
                    torso_lean = 7.5 * (1.0 - u)
                wag = math.sin(ang) * 1.2

            R_torso = rot_y(torso_twist) @ rot_x(torso_lean)
            y_base = 11.4 + bob

            def body_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_torso @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(y_base + v[1]), float(v[2]))

            # 1. Seamless Stubby Plush Legs rooted deep inside the lower body (SHARED part_id=20 -> zero gap/cut line!)
            for sx, stride, lift in ((-3.65, stride_r, lift_r), (3.65, stride_l, lift_l)):
                hip_p = body_pt(sx * 0.92, -2.4, 0.20)
                thigh_p = body_pt(sx * 0.96, -4.6, 0.22 + stride * 0.28)
                foot_x, _, hip_z = body_pt(sx, -3.4, 0.15)
                foot_z = hip_z + stride * 0.72
                foot_p = (foot_x, 1.20 + lift, foot_z)
                buf.add_faceted_icosphere(thigh_p, (2.85, 2.75, 3.05), MAT_SKIN, 20, detail=1, jitter=0.0, local_rot=R_torso)
                buf.add_faceted_prism(hip_p, foot_p, 2.50, 1.88, 8, MAT_SKIN, 20, scale_xz=(0.96, 1.08))
                buf.add_faceted_icosphere((foot_x, 1.25 + lift, foot_z + 0.28), (2.05, 1.30, 2.25), MAT_SKIN, 20, detail=1, jitter=0.0)

            # 2. Big Squishy Round Plush Head + Natural Unclipped Plump Lower Body (SHARED part_id=20!)
            buf.add_faceted_icosphere(body_pt(0.0, 0.7, 0.12), (10.1, 6.7, 9.5), MAT_SKIN, 20, detail=2, jitter=0.0)
            buf.add_faceted_icosphere(body_pt(0.0, 5.4, 0.15), (10.5, 6.8, 9.7), MAT_SKIN, 20, detail=2, jitter=0.0)
            buf.add_faceted_icosphere(body_pt(0.0, 10.6, 0.25), (12.6, 10.2, 11.6), MAT_SKIN, 20, detail=2, jitter=0.0)

            # 3. Exact 3D-Surface Sky-Blue Hair Cap + Front Inverted-V Bangs for Hachiware (BEFORE ears/arms so depth is exact!)
            bangs_front_mask: np.ndarray | None = None
            if variant == "hachiware":
                head_mask = (buf.mat == MAT_SKIN) & (buf.part == 20)
                if np.any(head_mask):
                    ys_m, xs_m = np.nonzero(head_mask)
                    p_cam = np.stack([buf.gx[ys_m, xs_m], buf.gy[ys_m, xs_m], buf.z[ys_m, xs_m]], axis=0)
                    p_world = buf.char_to_cam.T @ p_cam
                    p_world[1, :] -= y_base
                    q_loc = R_torso.T @ p_world
                    hx = q_loc[0, :]
                    hy = q_loc[1, :] - 10.6
                    hz = q_loc[2, :] - 0.25
                    # Front inverted-V peak (high white center forehead, sloping blue bangs down to temples!)
                    front_cut = 7.0 - 4.1 * np.power(np.clip(np.abs(hx) / 8.8, 0.0, 1.0), 0.85)
                    # Back plushie cap (upper ~40% sky-blue with gentle white center arch matching Reference Image 2!)
                    back_cut = 4.6 - 1.6 * np.power(np.clip(np.abs(hx) / 9.2, 0.0, 1.0), 1.15)
                    t_front = np.clip((hz + 2.5) / 5.0, 0.0, 1.0)
                    y_cut = back_cut * (1.0 - t_front) + front_cut * t_front
                    in_cap = (q_loc[1, :] > 11.5) & (hy > y_cut)
                    cap_ys = ys_m[in_cap]
                    cap_xs = xs_m[in_cap]
                    buf.mat[cap_ys, cap_xs] = MAT_CAP
                    bangs_front_mask = np.zeros((fh, fw), dtype=bool)
                    front_cap = in_cap & (hz > 1.2)
                    bangs_front_mask[ys_m[front_cap], xs_m[front_cap]] = True

            # 4. Character-Signature Ears!
            if variant == "chiikawa":
                # Small wide-set round white bear ears (seamless with head outline, matching Images 1 & 2!)
                for sx_e in (-1.0, 1.0):
                    ec = body_pt(sx_e * 8.4, 18.6 + ear_bob * 0.25, -0.25)
                    buf.add_faceted_icosphere(ec, (3.25, 3.05, 2.75), MAT_SKIN, 20, detail=2, jitter=0.0, local_rot=R_torso)
            elif variant == "hachiware":
                # Pointed triangular sky-blue cat ears merging cleanly into the blue crown!
                for sx_e in (-1.0, 1.0):
                    ebase = body_pt(sx_e * 7.4, 16.4, -0.35)
                    etip = body_pt(sx_e * 9.5, 23.5 + ear_bob * 0.35, -0.45)
                    buf.add_faceted_prism(ebase, etip, 4.65, 1.45, 6, MAT_CAP, 20, scale_xz=(1.05, 0.72))
                    buf.add_faceted_icosphere(etip, (1.50, 1.40, 1.20), MAT_CAP, 20, detail=1, jitter=0.0)
            else:
                # Usagi: Tall close-set upright butter-yellow rabbit ears with pastel-pink +Z inner ear strip!
                for is_l_ear, sx_e in ((False, -1.0), (True, 1.0)):
                    ear_pid = 43 if is_l_ear else 42
                    ebase = body_pt(sx_e * 2.85, 18.0, -0.20)
                    emid = body_pt(sx_e * (3.20 + ear_bob * 0.15), 24.4 + ear_bob * 0.25, -0.25)
                    etip = body_pt(sx_e * (3.55 + ear_bob * 0.30), 30.2 + ear_bob * 0.45, -0.30)
                    R_ear = R_torso @ rot_z(-sx_e * (4.0 + ear_bob * 2.0))
                    buf.add_faceted_prism(ebase, emid, 2.65, 2.55, 6, MAT_SKIN, ear_pid, scale_xz=(0.95, 0.82))
                    buf.add_faceted_prism(emid, etip, 2.55, 2.05, 6, MAT_SKIN, ear_pid, scale_xz=(0.95, 0.82))
                    buf.add_faceted_icosphere(etip, (2.15, 2.25, 1.75), MAT_SKIN, ear_pid, detail=1, jitter=0.0, local_rot=R_ear)
                    # Pastel-pink inner ear oval ONLY on +Z front (back stays 100% butter-yellow like Image 2!)
                    in_ear_ctr = body_pt(sx_e * (3.20 + ear_bob * 0.15), 24.8 + ear_bob * 0.25, 1.05)
                    buf.add_faceted_icosphere(in_ear_ctr, (1.28, 4.45, 0.90), MAT_INNER_EAR, ear_pid, detail=1, jitter=0.0, local_rot=R_ear)

            # 5. Tiny Curled Stubby Side Paws (distinct part_id=30/34 -> authentic dark inner-arm line!) + Signature Weapon
            for is_left_arm in (False, True):
                side_s = 1.0 if is_left_arm else -1.0
                arm_id = 34 if is_left_arm else 30
                is_wpn_arm = (active_wpn_hand == "left" and is_left_arm) or (active_wpn_hand == "right" and not is_left_arm)
                swing = arm_swing_l if is_left_arm else arm_swing_r
                if is_wpn_arm and anim == "attack":
                    sh = body_pt(side_s * 9.4, 2.2, 1.4)
                    paw = body_pt(side_s * (12.2 - slash_swing * 3.4), 0.2 + slash_swing * 1.6, 5.2 + slash_swing * 3.6)
                else:
                    sh = body_pt(side_s * 9.6, 2.2, 1.2)
                    paw = body_pt(side_s * 11.4, -0.6, 2.4 + swing * 0.55)
                buf.add_faceted_prism(sh, paw, 1.95, 1.65, 6, MAT_SKIN, arm_id)
                buf.add_faceted_icosphere(paw, (1.75, 1.65, 1.75), MAT_SKIN, arm_id, detail=1, jitter=0.0)
                # Base Chiikawa/Hachiware/Usagi paws stay clean so HeldItem2D3D renders the equipped 2D3D tool cleanly!

            # 6. Character-Signature Back Tails (100% faithful to Reference Image 2!)
            if variant == "chiikawa":
                # Cute white pom-pom ball tail on lower back!
                tc = body_pt(wag * 0.4, -2.0, -9.4)
                buf.add_faceted_icosphere(tc, (2.65, 2.55, 2.55), MAT_SKIN, 60, detail=1, jitter=0.0)
            elif variant == "hachiware":
                # Iconic upturned bright sky-blue cat tail on lower back!
                t_base = body_pt(0.0, -2.4, -9.2)
                t_tip = body_pt(0.9 + wag, 1.5, -12.6)
                buf.add_faceted_prism(t_base, t_tip, 1.55, 1.75, 6, MAT_CAP, 60)
                buf.add_faceted_icosphere(t_tip, (1.85, 1.95, 1.75), MAT_CAP, 60, detail=1, jitter=0.0)
            else:
                # Usagi's contrasting PURE-WHITE fluffy pom-pom bunny tail on lower back!
                tc = body_pt(wag * 0.4, -2.0, -9.4)
                buf.add_faceted_icosphere(tc, (2.95, 2.85, 2.85), MAT_WHITE_TAIL, 60, detail=1, jitter=0.0)

            anchors = {
                "eye_l": buf.to_cam(body_pt(4.6, 11.4, 11.3)),
                "eye_r": buf.to_cam(body_pt(-4.6, 11.4, 11.3)),
                "brow_l": buf.to_cam(body_pt(4.8, 13.8, 10.8)),
                "brow_r": buf.to_cam(body_pt(-4.8, 13.8, 10.8)),
                "cheek_l": buf.to_cam(body_pt(8.2, 8.7, 10.1)),
                "cheek_r": buf.to_cam(body_pt(-8.2, 8.7, 10.1)),
                "mouth": buf.to_cam(body_pt(0.0, 8.2, 11.8)),
                "fwd_cam": buf.char_to_cam @ (R_torso @ np.array([0.0, 0.0, 1.0], dtype=np.float32)),
            }

            f_alb, f_nrm, f_emi = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats=emi_map,
                spec_mat_ids={MAT_WEAPON_HILT},
                skin_mat_ids={MAT_SKIN, MAT_CAP, MAT_INNER_EAR, MAT_WHITE_TAIL},
                crown_y_min=26.0,
                outline_ink=(54, 32, 26),
                post_paint_fn=lambda a, _e, b, anc=anchors, v=variant, bm=bangs_front_mask: _stamp_chiikawa_face(a, b, anc, v, bm),
            )
            ox, oy = c_idx * fw, r_idx * fh
            alb_sheet.paste(f_alb, (ox, oy))
            nrm_sheet.paste(f_nrm, (ox, oy))
            emi_sheet.paste(f_emi, (ox, oy))

    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_sheet.save(out_dir / f"hero_{variant}_albedo.png")
    nrm_sheet.save(out_dir / f"hero_{variant}_normal.png")
    emi_sheet.save(out_dir / f"hero_{variant}_emissive.png")
    return {"albedo": alb_sheet, "normal": nrm_sheet, "emissive": emi_sheet}


def _stamp_unicorn_hamster_details(albedo: np.ndarray, buf: OrthoPixelBuffer, anchors: dict[str, np.ndarray]) -> None:
    """Stamp Giant Hamster's upturned blissful eyes, buck-tooth divider & Unicorn's eye/nostril/smile!"""
    h, w = buf.h, buf.w
    ink = (26, 20, 32, 255)
    white_hi = (255, 255, 255, 255)
    h_len = max(1e-4, math.hypot(float(anchors["fwd_cam"][0]), float(anchors["fwd_cam"][2])))
    fwd_z = float(anchors["fwd_cam"][2]) / h_len

    def to_px(v: np.ndarray) -> tuple[int, int]:
        return (int(round(float(v[0]) + buf.cx_col)), int(round(h - 1 - buf.foot_row_from_bottom - float(v[1]))))

    def put_on(x: int, y: int, allowed_mats: set[int], col: tuple[int, int, int, int] = ink) -> None:
        if 0 <= x < w and 0 <= y < h and int(buf.mat[y, x]) in allowed_mats:
            albedo[y, x] = col

    # 1. Hamster Upturned Blissful Eyes + Crisp 1px Vertical Divider Between the Two White Buck Teeth!
    if fwd_z > -0.15:
        eye_keys = ("h_eye_l", "h_eye_r") if fwd_z > 0.25 else (("h_eye_l",) if anchors["h_eye_l"][2] >= anchors["h_eye_r"][2] else ("h_eye_r",))
        for ek in eye_keys:
            ex, ey = to_px(anchors[ek])
            for dx, dy in ((-1, 0), (0, -1), (1, -1), (0, 0), (1, 0)):
                put_on(ex + dx, ey + dy, {2}, ink)
            put_on(ex, ey, {2}, white_hi)

        # Crisp 1px dark vertical split right between the two white front buck teeth + cheek creases!
        tx, ty = to_px(anchors["teeth_mid"])
        for dy in range(-2, 4):
            put_on(tx, ty + dy, {11, 10}, ink)

        # Subtle curled tummy paw crease line
        for pk in ("paw_l", "paw_r"):
            px, py = to_px(anchors[pk])
            if float(anchors[pk][2]) > float(anchors["rider_z"][2]):
                for dx in (-1, 0, 1):
                    put_on(px + dx, py + 1, {2}, ink)

    # 2. Unicorn Cute Dot Eye, Nostril & Gentle Smile (visible on FRONT, 3/4, and SIDE!)
    if fwd_z > -0.35:
        u_keys = ("u_eye_l", "u_eye_r") if fwd_z > 0.55 else (("u_eye_l",) if anchors["u_eye_l"][2] >= anchors["u_eye_r"][2] else ("u_eye_r",))
        for uk in u_keys:
            ux, uy = to_px(anchors[uk])
            for dy in (0, 1):
                for dx in (0, 1):
                    put_on(ux + dx, uy + dy, {1}, ink)
        nx, ny = to_px(anchors["u_nostril"])
        put_on(nx, ny, {1}, ink)
        put_on(nx + 1, ny, {1}, ink)
        # Cute little unicorn smile on lower snout
        mx, my = to_px(anchors["u_smile"])
        for dx in (-1, 0, 1):
            put_on(mx + dx, my, {1}, ink)


def bake_hero_unicorn() -> dict[str, Image.Image]:
    """8-dir 96x96 Faceted 2D3D Pixel Low-Poly Giant White Hamster Riding a Galloping Rainbow Unicorn!
    All locomotion animations (6-frame prancing gallop & 6-frame rearing horn-lunge) belong to the Unicorn!
    """
    fw, fh = 96, 96
    anim_schedule = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    M_UNI, M_HAM, M_GOLD, M_HORN = 1, 2, 3, 4
    M_PINK_M, M_GOLD_M, M_MINT_M, M_LILA_M = 5, 6, 7, 8
    M_PINK, M_MOUTH, M_TEETH = 9, 10, 11

    ramps = {
        M_UNI: make_6tone_ramp("#7d8bb0", "#a3b2d6", "#cad6f0", "#e8effc", "#f7faff", "#ffffff"),
        M_HAM: make_6tone_ramp("#8c859e", "#b3acc4", "#d9d4e6", "#f2effa", "#fcfbff", "#ffffff"),
        M_GOLD: make_6tone_ramp("#6e4511", "#ab701c", "#e3a62d", "#ffd859", "#fff5ad", "#ffffff"),
        M_HORN: make_6tone_ramp("#945a12", "#cc831f", "#f7ba36", "#ffe36b", "#fff9c4", "#ffffff"),
        M_PINK_M: make_6tone_ramp("#8f2d56", "#c44578", "#eb6a9d", "#ff96bf", "#ffc9de", "#ffeef5"),
        M_GOLD_M: make_6tone_ramp("#8c6218", "#bf8c26", "#ebba3d", "#ffe46b", "#fff4b8", "#ffffff"),
        M_MINT_M: make_6tone_ramp("#186b68", "#269c94", "#3dcfbe", "#7af2df", "#befcf0", "#ebfffb"),
        M_LILA_M: make_6tone_ramp("#482b85", "#6b44b5", "#9168de", "#b694fa", "#dccaff", "#f5efff"),
        M_PINK: make_6tone_ramp("#8c324a", "#ba4a67", "#e36d8b", "#ff9bb4", "#ffc9d7", "#ffeef2"),
        M_MOUTH: make_6tone_ramp("#0b070e", "#140c18", "#1d1224", "#261930", "#30203d", "#30203d"),
        M_TEETH: make_6tone_ramp("#c2cce0", "#dce4f5", "#f2f6ff", "#ffffff", "#ffffff", "#ffffff"),
    }

    alb_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_sheet = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_sheet = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw_deg in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 15.0 if pitch_deg > 20.0 else (16.0 if pitch_deg < 0.0 else 10.0)
        for c_idx, (anim, phase) in enumerate(anim_schedule):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)
            ang = phase * math.tau

            # Unicorn-driven animation curves!
            u_bob = u_pitch = u_zshift = head_nod = tail_wave = mane_wave = r_bob = 0.0
            # Per-leg [stride_z, lift_y, knee_fwd] for FL, FR, HL, HR
            legs_anim = [(0.0, 0.0, 0.0)] * 4

            if anim == "idle":
                u_bob = math.sin(ang) * 0.55 if phase > 0.0 else 0.0
                r_bob = math.sin(ang - 0.35) * 0.50 if phase > 0.0 else 0.0
                head_nod = math.sin(ang) * 3.5 if phase > 0.0 else 0.0
                tail_wave = math.sin(ang) * 1.4
                mane_wave = math.cos(ang) * 0.8
                # Cute subtle front-right hoof prance on idle frame 2
                fr_l = max(0.0, math.sin(ang)) * 1.6 if phase > 0.0 else 0.0
                legs_anim = [(0.0, 0.0, 0.0), (fr_l * 0.7, fr_l, fr_l * 0.6), (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)]
            elif anim == "walk":
                # Joyful 4-Legged Prancing Unicorn Canter/Gallop (all locomotion driven by the Unicorn!)
                u_bob = abs(math.sin(ang)) * 2.1 - 0.3
                r_bob = abs(math.sin(ang - 0.45)) * 1.8 - 0.2
                u_pitch = math.sin(ang) * 5.8
                head_nod = -math.sin(ang) * 4.5
                tail_wave = math.sin(ang) * 3.6
                mane_wave = math.cos(ang) * 2.2
                # Front-Left, Front-Right, Hind-Left, Hind-Right galloping phases
                l_phases = (ang, ang + 2.35, ang + 3.25, ang + 0.75)
                legs_anim = []
                for li, lp in enumerate(l_phases):
                    s = math.sin(lp)
                    c = math.cos(lp)
                    stride = s * (6.2 if li < 2 else 5.8)
                    lift = max(0.0, c) * (5.2 if li < 2 else 4.2)
                    kf = lift * (0.65 if li < 2 else -0.45)
                    legs_anim.append((stride, lift, kf))
            elif anim == "attack":
                # Dramatic Unicorn Rearing High + Forward Golden Horn Charge Lunge!
                if phase < 0.34:
                    u = phase / 0.34
                    u_pitch = -22.0 * u
                    u_bob = 3.2 * u
                    r_bob = 2.6 * u
                    u_zshift = -2.2 * u
                    head_nod = -14.0 * u
                    legs_anim = [(5.4 * u, 10.4 * u, 4.4 * u), (3.4 * u, 8.2 * u, 3.4 * u), (-1.8 * u, 0.0, 0.0), (-1.8 * u, 0.0, 0.0)]
                elif phase < 0.68:
                    u = (phase - 0.34) / 0.34
                    u_pitch = -22.0 + 36.0 * u
                    u_bob = 3.2 * (1.0 - u)
                    r_bob = 2.6 * (1.0 - u) + 1.0 * math.sin(u * math.pi)
                    u_zshift = -2.2 + 9.4 * u
                    head_nod = -14.0 + 40.0 * u
                    legs_anim = [(7.4 * u, 5.2 * (1.0 - u), 2.8), (6.0 * u, 3.8 * (1.0 - u), 2.0), (-5.0 * u, 3.2 * u, -2.0), (-4.4 * u, 2.6 * u, -1.8)]
                else:
                    u = (phase - 0.68) / 0.32
                    u_pitch = 14.0 * (1.0 - u)
                    u_zshift = 7.2 * (1.0 - u)
                    head_nod = 26.0 * (1.0 - u)
                    legs_anim = [(7.4 * (1.0 - u), 0.0, 0.0), (6.0 * (1.0 - u), 0.0, 0.0), (-5.0 * (1.0 - u), 0.0, 0.0), (-4.4 * (1.0 - u), 0.0, 0.0)]
                tail_wave = math.sin(ang) * 4.8
                mane_wave = math.cos(ang) * 3.2

            R_uni = rot_x(u_pitch)

            def uni_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_uni @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(18.0 + u_bob + v[1]), float(u_zshift + v[2]))

            # 1. Unicorn 4 Articulated Legs + Golden Hooves!
            leg_anchors = ((4.0, 8.2), (-4.0, 8.2), (4.0, -8.6), (-4.0, -8.6))
            for li, ((lx0, lz0), (stride, lift, kf)) in enumerate(zip(leg_anchors, legs_anim)):
                pid_l = 11 + li
                top_j = uni_pt(lx0, -1.2, lz0)
                knee_j = (lx0, 9.2 + lift * 0.55, lz0 + u_zshift + stride * 0.52 + kf)
                fet_j = (lx0, 2.6 + lift, lz0 + u_zshift + stride)
                hoof_j = (lx0, 0.4 + lift, lz0 + u_zshift + stride + 0.35)
                buf.add_faceted_prism(top_j, knee_j, 2.75, 2.05, 6, M_UNI, pid_l)
                buf.add_faceted_prism(knee_j, fet_j, 1.95, 1.65, 6, M_UNI, pid_l)
                buf.add_faceted_prism(fet_j, hoof_j, 1.80, 2.15, 6, M_GOLD, pid_l + 20)

            # 2. Unicorn Sleek White Barrel Body + Proud Arched Neck (SHARED part_id=10 -> smooth equine silhouette!)
            buf.add_faceted_icosphere(uni_pt(0.0, 0.0, 0.0), (6.7, 6.3, 12.2), M_UNI, 10, detail=2, jitter=0.0, local_rot=R_uni)
            buf.add_faceted_icosphere(uni_pt(0.0, 0.6, 8.4), (6.5, 6.5, 6.6), M_UNI, 10, detail=2, jitter=0.0, local_rot=R_uni)
            buf.add_faceted_icosphere(uni_pt(0.0, 0.4, -8.6), (6.5, 6.3, 6.6), M_UNI, 10, detail=2, jitter=0.0, local_rot=R_uni)
            neck_base = uni_pt(0.0, 2.8, 9.0)
            neck_top = uni_pt(0.0, 10.6, 15.2)
            buf.add_faceted_prism(neck_base, neck_top, 5.2, 4.0, 8, M_UNI, 10)

            # 3. Unicorn Cute Smiling Equine Head, Snout, Perked Ears & Forward-Swept Spiraling Golden Horn!
            R_head = R_uni @ rot_x(head_nod)

            def head_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_head @ np.array([lx, ly, lz], dtype=np.float32)
                return (neck_top[0] + float(v[0]), neck_top[1] + 1.0 + float(v[1]), neck_top[2] + 1.4 + float(v[2]))

            buf.add_faceted_icosphere(head_pt(0.0, 0.0, 0.0), (4.6, 4.4, 5.0), M_UNI, 16, detail=2, jitter=0.0, local_rot=R_head)
            buf.add_faceted_icosphere(head_pt(0.0, -2.0, 5.1), (3.85, 3.45, 4.75), M_UNI, 16, detail=2, jitter=0.0, local_rot=R_head)
            # Perked Unicorn Ears (white outer + pink inner tip)
            for s_e, epid in ((-1.0, 17), (1.0, 18)):
                buf.add_faceted_prism(head_pt(s_e * 3.1, 3.3, -1.0), head_pt(s_e * 3.9, 7.6, -1.4), 1.75, 0.42, 5, M_UNI, epid)
                buf.add_faceted_prism(head_pt(s_e * 2.8, 3.7, -0.3), head_pt(s_e * 3.4, 6.4, -0.6), 0.95, 0.25, 4, M_PINK, epid)
            # 4-Segment Tapered Octagonal Spiraling Golden Unicorn Horn (angled boldly forward, clear of Hamster face!)
            h_pts = [
                head_pt(0.0, 2.9, 1.8),
                head_pt(0.0, 5.5, 3.4),
                head_pt(0.0, 8.1, 5.0),
                head_pt(0.0, 10.7, 6.6),
                head_pt(0.0, 13.1, 8.1),
            ]
            h_rads = (2.15, 1.72, 1.32, 0.85, 0.28)
            for hi in range(4):
                buf.add_faceted_prism(h_pts[hi], h_pts[hi + 1], h_rads[hi], h_rads[hi + 1] * 0.94, 6, M_HORN, 19 + hi, phase_deg=hi * 24.0)

            # 4. Flowing 4-Color Pastel Rainbow Mane & Forelock (Pink, Gold, Mint, Lavender!)
            rb_mats = (M_PINK_M, M_GOLD_M, M_MINT_M, M_LILA_M)
            # Forelock swept over brow
            buf.add_chiseled_blade(head_pt(0.0, 3.2, 0.8), head_pt(2.6, 1.2, 4.4), 1.65, 1.0, M_PINK_M, 23, side_hint=(0.0, 1.0, 0.0))
            buf.add_chiseled_blade(head_pt(-0.8, 2.8, 1.2), head_pt(-2.8, 0.8, 4.6), 1.45, 0.95, M_MINT_M, 24, side_hint=(0.0, 1.0, 0.0))
            # Cascading Rainbow Mane along neck sides
            for mi, rmat in enumerate(rb_mats):
                t_u = mi / 3.0
                for s_m in (-1.0, 1.0):
                    mp0 = uni_pt(s_m * 3.1, 10.6 - t_u * 5.8, 13.8 - t_u * 3.8)
                    mp1 = uni_pt(s_m * (5.6 + mane_wave * 0.35), 7.4 - t_u * 5.4, 8.8 - t_u * 4.4 + mane_wave * 0.3)
                    buf.add_chiseled_blade(mp0, mp1, 2.35, 1.25, rmat, 25 + mi, side_hint=(s_m, 0.3, 0.0), mid_t=0.5, flare_mid=1.18)

            # 5. Lush 4-Color Pastel Rainbow Tail streaming behind Unicorn!
            for ti, rmat in enumerate(rb_mats):
                y_off = (1.5 - ti) * 1.85
                tp0 = uni_pt(0.0, 3.2 + y_off * 0.45, -11.6)
                tp1 = uni_pt(tail_wave * 0.45, 1.6 + y_off * 0.75 + tail_wave * 0.2, -18.8)
                tp2 = uni_pt(tail_wave * 0.85, -4.8 + y_off * 0.85 + tail_wave * 0.35, -24.8)
                buf.add_faceted_prism(tp0, tp1, 2.45, 2.85, 6, rmat, 29 + ti)
                buf.add_chiseled_blade(tp1, tp2, 2.95, 1.65, rmat, 29 + ti, side_hint=(1.0, 0.0, 0.0), mid_t=0.45, flare_mid=1.18)

            # 6. GIANT CHUBBY SCREAMING BUCK-TOOTHED WHITE HAMSTER RIDER (Single Seamless Onigiri/Pear Mound!)
            R_ham = rot_x(u_pitch * 0.38)

            def ham_pt(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_ham @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(31.2 + r_bob + v[1]), float(-2.2 + u_zshift + v[2]))

            # Continuous 8-Ring Smooth Lathe Bell/Onigiri Mound (ZERO snowman pinches, SHARED part_id=40!)
            ham_profile = (
                (-7.0, 8.2),
                (-4.0, 12.2),
                (0.5, 13.9),
                (5.5, 13.2),
                (10.5, 11.4),
                (15.2, 9.2),
                (19.4, 7.1),
                (22.6, 5.2),
                (24.8, 3.0),
            )
            for pi in range(len(ham_profile) - 1):
                y0, r0 = ham_profile[pi]
                y1, r1 = ham_profile[pi + 1]
                buf.add_faceted_prism(ham_pt(0.0, y0, 0.0), ham_pt(0.0, y1, 0.0), r0, r1, 14, M_HAM, 40, scale_xz=(1.07, 0.94))
            # Smooth rounded bottom seat & rounded top head dome (same part_id=40 -> 100% unified pear silhouette!)
            buf.add_faceted_icosphere(ham_pt(0.0, -4.4, 0.0), (12.4, 4.8, 11.0), M_HAM, 40, detail=2, jitter=0.0, local_rot=R_ham)
            buf.add_faceted_icosphere(ham_pt(0.0, 22.8, 0.0), (5.5, 3.6, 5.0), M_HAM, 40, detail=2, jitter=0.0, local_rot=R_ham)

            # Cute Stubby Flank Feet hugging Unicorn sides + Tiny Curled Tummy Paws!
            for s_f, fpid, ppid in ((-1.0, 41, 43), (1.0, 42, 44)):
                buf.add_faceted_icosphere(ham_pt(s_f * 9.2, -6.6, 2.8), (2.7, 1.9, 3.2), M_HAM, fpid, detail=1, jitter=0.0, local_rot=R_ham)
                buf.add_faceted_icosphere(ham_pt(s_f * 4.8, 2.2, 12.2), (2.1, 1.6, 1.9), M_HAM, ppid, detail=1, jitter=0.0, local_rot=R_ham)

            # Hilarious 3D Sculpted Screaming Face Flush Against the Onigiri Slope!
            R_face = R_ham @ rot_x(-15.0)
            mouth_open_extra = 1.5 if (anim == "attack" and 0.25 < phase < 0.72) else 0.0
            buf.add_faceted_icosphere(ham_pt(0.0, 18.2, 7.2), (2.05, 1.45, 1.55), M_PINK, 45, detail=1, jitter=0.0, local_rot=R_face)
            buf.add_faceted_icosphere(ham_pt(0.0, 11.6, 9.6), (5.45, 4.95 + mouth_open_extra, 2.2), M_MOUTH, 46, detail=2, jitter=0.0, local_rot=R_face)
            buf.add_faceted_icosphere(ham_pt(0.0, 7.4 - mouth_open_extra * 0.4, 10.9), (3.15, 1.25, 1.65), M_PINK, 47, detail=1, jitter=0.0, local_rot=R_face)
            # Two Prominent White Front Buck Teeth hanging straight from upper lip!
            buf.add_obb(ham_pt(-1.15, 14.8 + mouth_open_extra * 0.25, 10.4), (0.98, 2.0, 0.75), M_TEETH, 48, R_face)
            buf.add_obb(ham_pt(1.15, 14.8 + mouth_open_extra * 0.25, 10.4), (0.98, 2.0, 0.75), M_TEETH, 49, R_face)

            anchors = {
                "h_eye_l": buf.to_cam(ham_pt(3.1, 21.4, 5.8)),
                "h_eye_r": buf.to_cam(ham_pt(-3.1, 21.4, 5.8)),
                "teeth_mid": buf.to_cam(ham_pt(0.0, 14.8 + mouth_open_extra * 0.25, 11.3)),
                "paw_l": buf.to_cam(ham_pt(4.8, 2.2, 13.8)),
                "paw_r": buf.to_cam(ham_pt(-4.8, 2.2, 13.8)),
                "rider_z": buf.to_cam(ham_pt(0.0, 2.2, 2.0)),
                "u_eye_l": buf.to_cam(head_pt(3.8, 1.2, 2.0)),
                "u_eye_r": buf.to_cam(head_pt(-3.8, 1.2, 2.0)),
                "u_nostril": buf.to_cam(head_pt(1.5 if yaw_deg >= 0 else -1.5, -1.6, 9.2)),
                "u_smile": buf.to_cam(head_pt(0.0, -3.6, 8.6)),
                "fwd_cam": buf.char_to_cam @ np.array([0.0, 0.0, 1.0], dtype=np.float32),
            }

            f_alb, f_nrm, f_emi = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats={
                    M_HORN: ((255, 250, 210), (255, 198, 66)),
                },
                spec_mat_ids={M_GOLD, M_HORN, M_TEETH},
                skin_mat_ids={M_HAM},
                crown_y_min=46.0,
                outline_ink=(26, 20, 32),
                post_paint_fn=lambda a, _e, b, anc=anchors: _stamp_unicorn_hamster_details(a, b, anc),
            )
            ox, oy = c_idx * fw, r_idx * fh
            alb_sheet.paste(f_alb, (ox, oy))
            nrm_sheet.paste(f_nrm, (ox, oy))
            emi_sheet.paste(f_emi, (ox, oy))

    out_dir = ASSETS / "characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_sheet.save(out_dir / "hero_unicorn_albedo.png")
    nrm_sheet.save(out_dir / "hero_unicorn_normal.png")
    emi_sheet.save(out_dir / "hero_unicorn_emissive.png")
    return {"albedo": alb_sheet, "normal": nrm_sheet, "emissive": emi_sheet}


# ==============================================================================
# 2. 24-VIEW MULTI-PITCH (8 YAW x 3 PITCH) FACETED PIXEL LOW-POLY MOBS & BOSS!
# ==============================================================================
def _verify_sheet_margins(name: str, alb_sheet: Image.Image, fw: int, fh: int) -> int:
    """Assert zero silhouette pixels touch the 1px outer border of any cell in a sprite sheet."""
    arr = np.array(alb_sheet, dtype=np.uint8)
    cols = alb_sheet.width // fw
    rows = alb_sheet.height // fh
    clipped: list[tuple[int, int, str]] = []
    for r in range(rows):
        y0 = r * fh
        for c in range(cols):
            x0 = c * fw
            a = arr[y0 : y0 + fh, x0 : x0 + fw, 3]
            sides = ""
            if np.any(a[0, :] > 0):
                sides += "T"
            if np.any(a[fh - 1, :] > 0):
                sides += "B"
            if np.any(a[:, 0] > 0):
                sides += "L"
            if np.any(a[:, fw - 1] > 0):
                sides += "R"
            if sides:
                clipped.append((c, r, sides))
    if clipped:
        sample = ", ".join(f"(c={c},r={r}:{s})" for c, r, s in clipped[:8])
        print(f"[MarginCheck] WARN {name}: {len(clipped)}/{cols * rows} clipped cells -> {sample}")
    else:
        print(f"[MarginCheck] {name} ({cols}x{rows} of {fw}x{fh}): OK (0 clipped cells)")
    return len(clipped)


def bake_mob_slime() -> dict[str, Image.Image]:
    """24-View (8 Yaw x 3 Pitch) Faceted Emerald Crystal Geode Slime (16 cols x 24 rows of 64x64).
    Cols 0..3: Idle gel breathe | Cols 4..9: 6-frame physical Hop cycle | Cols 10..15: Crystal Spike Lunge Attack!
    """
    fw, fh = 64, 64
    ramps = {
        MAT_TUNIC: make_6tone_ramp("#0f3329", "#195740", "#298f55", "#4cc76f", "#8ef29b", "#d9ffe0"),       # Emerald crystal gel
        MAT_HOOD: make_6tone_ramp("#172624", "#263d39", "#3c5e56", "#588578", "#80b3a2", "#80b3a2"),        # Mossy geode base
        MAT_WEAPON_EMI: make_6tone_ramp("#4ce8c8", "#88ffea", "#d4fff7", "#f5fffe", "#ffffff", "#ffffff"),  # Mint quartz crown shards
        MAT_ACCENT_EMI: make_6tone_ramp("#d98b1c", "#ffba38", "#ffe47a", "#fff9d4", "#ffffff", "#ffffff"),  # Golden geode core
    }
    anim_sched = (
        [("idle", i / 4.0) for i in range(4)]
        + [("hop", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    alb_s = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 12.5 if pitch_deg > 20.0 else (10.5 if pitch_deg < 0.0 else 10.0)
        for c_idx, (anim, ph_u) in enumerate(anim_sched):
            ang = ph_u * math.tau
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw)

            hop = 0.0
            squash = 1.0
            tilt_x = 0.0
            lunge_z = 0.0
            shard_fwd = 0.0
            core_sc = 1.0

            if anim == "idle":
                squash = 1.0 + 0.065 * math.sin(ang)
                core_sc = 1.0 + 0.08 * math.sin(ang)
            elif anim == "hop":
                hi = c_idx - 4
                hop_tbl = (
                    (0.0, 1.22, 4.0, -0.5),   # 4: crouch coil
                    (3.2, 0.84, 10.0, 0.8),   # 5: upward spring launch
                    (6.2, 0.90, 4.0, 1.0),    # 6: high airborne apex
                    (5.6, 0.96, -4.0, 0.6),   # 7: descent turn
                    (2.4, 0.86, -8.0, 0.2),   # 8: downward stretch
                    (0.0, 1.25, 0.0, 0.0),    # 9: wide landing cushion
                )
                hop, squash, tilt_x, lunge_z = hop_tbl[hi]
            else:
                ai = c_idx - 10
                atk_tbl = (
                    (0.0, 1.18, -8.0, -1.5, 0.20, 1.15),   # 10: coil back
                    (0.0, 1.26, -14.0, -2.3, 0.45, 1.32),  # 11: deep flare coil
                    (2.6, 0.86, 28.0, 3.2, 1.00, 1.40),    # 12: explosive crystal-spear lunge!
                    (1.8, 0.92, 32.0, 4.0, 1.15, 1.36),    # 13: peak spear thrust
                    (0.4, 1.14, 12.0, 1.4, 0.35, 1.10),    # 14: recoil
                    (0.0, 1.05, 2.0, 0.2, 0.00, 1.00),     # 15: guard settle
                )
                hop, squash, tilt_x, lunge_z, shard_fwd, core_sc = atk_tbl[ai]

            rx = 11.2 * squash
            ry = 9.2 / squash
            rz = 10.6 * squash
            cy = ry * 0.68 + hop
            R_s = rot_x(tilt_x)

            def sp(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_s @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(cy + v[1]), float(lunge_z + v[2]))

            # Faceted polygonal emerald crystal-gel polyhedron
            buf.add_faceted_icosphere(
                (0.0, cy, lunge_z), (rx, ry, rz), MAT_TUNIC, 10,
                detail=1, jitter=0.12, seed=21, clip_y_min=-ry * 0.68, local_rot=R_s,
            )
            # Grounding faceted stone-moss rim
            rim_y = max(0.0, hop)
            buf.add_faceted_prism((0.0, rim_y, lunge_z * 0.85), (0.0, rim_y + 2.7, lunge_z * 0.85), rx * 1.00, rx * 0.86, 7, MAT_HOOD, 11)
            # Glowing golden faceted geode core peeking at front chest
            buf.add_faceted_icosphere(
                sp(0.0, -1.1, rz * 0.72), (2.9 * core_sc, 2.7 * core_sc, 2.1 * core_sc),
                MAT_ACCENT_EMI, 12, detail=0, jitter=0.0, local_rot=R_s,
            )
            # 3 Asymmetric 6-sided glowing mint-cyan quartz shards jutting from crown (pitch forward into spears during attack!)
            sf_z = shard_fwd * 6.8
            sf_y = -shard_fwd * 2.4
            buf.add_faceted_prism(sp(0.0, ry * 0.50, -1.6 + sf_z * 0.2), sp(1.0, ry * 1.42 + sf_y, -3.2 + sf_z), 2.7, 0.35, 6, MAT_WEAPON_EMI, 13)
            buf.add_faceted_prism(sp(-4.0, ry * 0.38, -0.9 + sf_z * 0.2), sp(-7.2, ry * 1.06 + sf_y, -2.3 + sf_z * 0.92), 2.0, 0.30, 6, MAT_WEAPON_EMI, 14)
            buf.add_faceted_prism(sp(3.9, ry * 0.35, -2.0 + sf_z * 0.2), sp(6.6, ry * 0.98 + sf_y, -3.8 + sf_z * 0.92), 1.85, 0.30, 6, MAT_WEAPON_EMI, 15)

            anchors = {
                "eye_l": buf.to_cam(sp(3.5, 1.1, rz * 0.92)),
                "eye_r": buf.to_cam(sp(-3.5, 1.1, rz * 0.92)),
                "fwd_cam": buf.char_to_cam @ (R_s @ np.array([0.0, 0.0, 1.0], dtype=np.float32)),
            }
            a, n, e = shade_ortho_buffer(
                buf, ramps,
                emissive_mats={
                    MAT_WEAPON_EMI: ((232, 255, 248), (74, 240, 185)),
                    MAT_ACCENT_EMI: ((255, 244, 194), (255, 178, 56)),
                },
                spec_mat_ids={MAT_TUNIC},
                outline_ink=(12, 22, 22),
                post_paint_fn=lambda al, em, b, anc=anchors: _stamp_rpg_eyes(al, b, anc, (18, 22, 28), MAT_TUNIC),
            )
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    _verify_sheet_margins("mob_slime", alb_s, fw, fh)
    out = ASSETS / "creatures"
    out.mkdir(parents=True, exist_ok=True)
    alb_s.save(out / "mob_slime_albedo.png")
    nrm_s.save(out / "mob_slime_normal.png")
    emi_s.save(out / "mob_slime_emissive.png")
    return {"albedo": alb_s, "normal": nrm_s, "emissive": emi_s}


def bake_mob_raider() -> dict[str, Image.Image]:
    """24-View (8 Yaw x 3 Pitch) Faceted Pixel Low-Poly Void Oni Wraith-Assassin (16 cols x 24 rows of 64x64).
    Cols 0..3: Idle predatory guard | Cols 4..9: 6-frame stalking sprint | Cols 10..15: Twin Void Scythe X-Cleave!
    """
    fw, fh = 64, 64
    ramps = {
        MAT_SKIN: make_6tone_ramp("#6b6273", "#9c93a6", "#cdc6d6", "#ece8f2", "#ffffff", "#ffffff"),        # Bone Oni Mask
        MAT_HOOD: make_6tone_ramp("#0f0e1c", "#1c1933", "#2e2852", "#463e78", "#655ca3", "#8a80cc"),        # Obsidian-violet shadow armor
        MAT_TUNIC: make_6tone_ramp("#171024", "#291b3d", "#422a61", "#613e8a", "#855bb5", "#855bb5"),       # Tattered void cloak
        MAT_BELT: make_6tone_ramp("#471020", "#7d1832", "#b82547", "#eb4264", "#ff7891", "#ff7891"),        # Crimson assassin obi
        MAT_BUCKLE: make_6tone_ramp("#694418", "#a36d24", "#d99e3b", "#fad066", "#fff4b8", "#ffffff"),      # Horn tips & gold clasp
        MAT_PANTS: make_6tone_ramp("#141521", "#232538", "#383b57", "#52567a", "#7277a1", "#7277a1"),
        MAT_WEAPON_HILT: make_6tone_ramp("#2b2233", "#4a3b57", "#6f5982", "#9980b0", "#c7b0db", "#ffffff"),
        MAT_WEAPON_EMI: make_6tone_ramp("#a8184e", "#e62c6d", "#ff6196", "#ffb8d0", "#ffffff", "#ffffff"),  # Blazing magenta Void Scythes
    }
    anim_sched = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    alb_s = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 12.0 if pitch_deg > 20.0 else (10.5 if pitch_deg < 0.0 else 9.5)
        for c_idx, (anim, ph_u) in enumerate(anim_sched):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw)
            ang = ph_u * math.tau

            bob = 0.0
            stride = 0.0
            lift_l = 0.0
            lift_r = 0.0
            torso_lean = 12.0
            torso_yaw = 0.0
            lunge_z = 0.0
            cloak_flare = 0.0
            atk_idx = -1

            if anim == "idle":
                bob = math.sin(ang) * 0.65
            elif anim == "walk":
                s = math.sin(ang)
                bob = abs(math.cos(ang)) * 1.10 - 0.28
                stride = s * 4.2
                lift_l = max(0.0, math.cos(ang)) * 2.4
                lift_r = max(0.0, -math.cos(ang)) * 2.4
                torso_lean = 17.0
                torso_yaw = -s * 11.0
                cloak_flare = 2.0
            else:
                atk_idx = c_idx - 10
                # 0,1: high wide X-windup | 2: explosive cross-slash apex | 3: scissor follow-through | 4,5: snap guard recover
                ra_tbl = (
                    (-3.0, -12.0, -1.0, 0.2, 0.6),
                    (-7.0, -18.0, -1.6, 0.5, 1.2),
                    (20.0, 10.0, 2.5, -0.5, 2.8),
                    (22.0, 18.0, 2.9, -0.8, 3.2),
                    (14.0, 6.0, 1.2, -0.2, 1.4),
                    (11.5, 0.0, 0.2, 0.0, 0.4),
                )
                torso_lean, torso_yaw, lunge_z, bob, cloak_flare = ra_tbl[atk_idx]

            R_t = rot_y(torso_yaw) @ rot_x(torso_lean)

            def tp(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_t @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(14.2 + bob + v[1]), float(lunge_z + v[2]))

            # Agile faceted assassin legs & shin-guards (with true sprint knee lift & attack stance!)
            leg_specs = (
                (-3.0, -stride if anim == "walk" else (-1.8 if atk_idx in (2, 3) else 0.0), lift_r),
                (3.0, stride if anim == "walk" else (2.2 if atk_idx in (2, 3) else 0.0), lift_l),
            )
            for sx, st, lf in leg_specs:
                hip = (sx, 14.0 + bob * 0.4, lunge_z * 0.55)
                knee = (sx, 6.4 + lf * 0.75, lunge_z * 0.4 + st * 0.68 + lf * 0.55)
                ankle = (sx, 1.4 + lf * 0.65, lunge_z * 0.2 + st * 0.92)
                buf.add_faceted_prism(hip, knee, 2.05, 1.72, 5, MAT_PANTS, 10 if sx < 0 else 11)
                buf.add_faceted_prism(knee, ankle, 1.82, 2.00, 5, MAT_HOOD, 12 if sx < 0 else 13)
                buf.add_obb((ankle[0], max(1.0, ankle[1] - 0.3), ankle[2] + 0.7), (1.75, 0.95, 2.3), MAT_HOOD, 12 if sx < 0 else 13)

            # Tapered V-torso + Crimson Obi + Jagged Tattered Pleated Shadow Cloak!
            buf.add_faceted_prism(tp(0.0, 0.0, 0.0), tp(0.0, 9.4, 0.0), 3.5, 5.1, 6, MAT_HOOD, 20, phase_deg=30.0, scale_xz=(1.15, 0.80))
            buf.add_faceted_prism(tp(0.0, 0.8, 0.0), tp(0.0, 2.7, 0.0), 4.3, 4.1, 6, MAT_BELT, 21, phase_deg=30.0, scale_xz=(1.12, 0.82))
            buf.add_obb(tp(0.0, 1.8, 3.5), (1.2, 1.2, 0.6), MAT_BUCKLE, 22, R_t)

            sway = math.sin(ang) * 1.4
            c_top = [tp(-5.0 + i * 2.5, 9.6, -2.7) for i in range(5)]
            c_bot = [
                (
                    -8.2 + i * 4.1 + sway,
                    4.0 + cloak_flare * 0.6 + (2.4 if i % 2 == 1 else 0.0),
                    lunge_z * 0.35 - 8.4 - cloak_flare - (1.1 if i % 2 == 0 else 0.0),
                )
                for i in range(5)
            ]
            buf.add_pleated_cape(c_top, c_bot, MAT_TUNIC, 24)

            # Spiked Obsidian Shoulder Blades + Twin Curved Magenta Void Scythes!
            for s in (-1.0, 1.0):
                buf.add_chiseled_blade(tp(s * 4.3, 9.0, 0.0), tp(s * 9.4, 12.6, -1.9), 2.0, 1.0, MAT_HOOD, 26 if s < 0 else 27, side_hint=(0.0, 1.0, 0.0))
                sh = tp(s * 5.0, 8.4, 0.4)
                if anim == "attack":
                    if atk_idx == 0:
                        hand = tp(s * 8.4, 11.2, 1.6)
                        Rw = R_t @ rot_y(s * 24.0) @ rot_x(-16.0) @ rot_z(s * 34.0)
                        bd = Rw @ np.array([s * 0.72, 0.62, -0.28], dtype=np.float32)
                        b_len = 6.2
                    elif atk_idx == 1:
                        hand = tp(s * 9.6, 13.0, -0.4)
                        Rw = R_t @ rot_y(s * 30.0) @ rot_x(-28.0) @ rot_z(s * 48.0)
                        bd = Rw @ np.array([s * 0.76, 0.56, -0.34], dtype=np.float32)
                        b_len = 6.4
                    elif atk_idx == 2:
                        # Blazing forward X-cross slash apex!
                        hand = tp(s * 1.4, 4.8 + s * 0.7, 7.6)
                        Rw = R_t @ rot_y(-s * 18.0) @ rot_x(66.0) @ rot_z(-s * 66.0)
                        bd = Rw @ np.array([-s * 0.58, -0.46, 0.68], dtype=np.float32)
                        b_len = 6.8
                    elif atk_idx == 3:
                        # Scissor follow-through past center!
                        hand = tp(-s * 2.2, 3.6 + s * 0.8, 7.2)
                        Rw = R_t @ rot_y(-s * 32.0) @ rot_x(58.0) @ rot_z(-s * 76.0)
                        bd = Rw @ np.array([-s * 0.74, -0.38, 0.54], dtype=np.float32)
                        b_len = 6.6
                    elif atk_idx == 4:
                        hand = tp(s * 4.8, 4.0, 4.6)
                        Rw = R_t @ rot_y(s * 16.0) @ rot_x(34.0) @ rot_z(-s * 44.0)
                        bd = Rw @ np.array([s * 0.60, -0.68, 0.42], dtype=np.float32)
                        b_len = 6.5
                    else:
                        hand = tp(s * 6.8, 3.2, 3.0)
                        Rw = R_t @ rot_y(s * 26.0) @ rot_x(22.0) @ rot_z(-s * 38.0)
                        bd = Rw @ np.array([s * 0.64, -0.72, 0.46], dtype=np.float32)
                        b_len = 6.6
                else:
                    arm_sw = (stride * 0.65 * s) if anim == "walk" else 0.0
                    hand = (sh[0] + s * 2.3, sh[1] - 5.4 + abs(arm_sw) * 0.25, sh[2] + 2.3 + arm_sw)
                    Rw = R_t @ rot_y(s * 26.0) @ rot_x(20.0 + arm_sw * 4.5) @ rot_z(-s * 36.0)
                    bd = Rw @ np.array([s * 0.64, -0.74, 0.52], dtype=np.float32)
                    b_len = 6.8

                buf.add_faceted_prism(sh, hand, 1.72, 1.48, 5, MAT_HOOD, 30 if s < 0 else 31)
                bd /= max(1e-5, float(np.linalg.norm(bd)))
                side_v = Rw @ np.array([0.0, 1.0, 0.0], dtype=np.float32)
                mid = (hand[0] + float(bd[0]) * 4.6, hand[1] + float(bd[1]) * 4.6, hand[2] + float(bd[2]) * 4.6)
                hook_s = (-s * 1.8) if (anim == "attack" and atk_idx in (2, 3)) else (s * 1.8)
                tip = (mid[0] + float(bd[0]) * b_len + hook_s, mid[1] + float(bd[1]) * (b_len * 0.78) - (1.4 if atk_idx not in (0, 1) else -0.8), mid[2] + float(bd[2]) * (b_len * 0.90) + 1.4)
                buf.add_faceted_prism(hand, mid, 0.82, 0.92, 5, MAT_WEAPON_HILT, 34 if s < 0 else 35)
                buf.add_chiseled_blade(mid, tip, 2.25, 0.88, MAT_WEAPON_EMI, 36 if s < 0 else 37, side_hint=(float(side_v[0]), float(side_v[1]), float(side_v[2])), mid_t=0.52, flare_mid=1.26)

            # Horned Ivory Oni Mask + Jagged Shadow Cowl + Sculpted 3D Glowing Magenta Eye-Slits!
            hc = tp(0.0, 14.8, 1.5)
            buf.add_faceted_icosphere((hc[0], hc[1] + 0.4, hc[2] + 0.4), (4.6, 4.9, 4.5), MAT_SKIN, 40, detail=1, jitter=0.05, seed=9, local_rot=R_t)
            buf.add_faceted_icosphere((hc[0], hc[1] + 1.5, hc[2] - 1.3), (5.4, 5.2, 5.0), MAT_HOOD, 41, detail=1, jitter=0.08, seed=14, local_rot=R_t)
            buf.add_chiseled_blade(tp(0.0, 19.4, 0.3), tp(0.0, 23.4, -5.0), 2.7, 1.55, MAT_HOOD, 42, side_hint=(1.0, 0.0, 0.0))
            for s_h in (-1.0, 1.0):
                buf.add_faceted_prism(tp(s_h * 2.9, 18.2, 3.3), tp(s_h * 5.9, 22.8, 4.3), 1.40, 0.34, 5, MAT_BUCKLE, 43)
                # 3D sculpted glowing magenta Oni eye slits in rotated mask coordinates (100% locked across 24 views & torso twist!)
                buf.add_chiseled_blade(tp(s_h * 0.9, 14.3, 6.2), tp(s_h * 3.1, 15.2, 5.5), 0.92, 0.72, MAT_WEAPON_EMI, 45, side_hint=(0.0, 1.0, 0.0))

            a, n, e = shade_ortho_buffer(
                buf, ramps,
                emissive_mats={MAT_WEAPON_EMI: ((255, 224, 240), (255, 52, 128))},
                spec_mat_ids={MAT_BUCKLE, MAT_SKIN, MAT_HOOD},
                outline_ink=(14, 9, 22),
            )
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    _verify_sheet_margins("mob_raider", alb_s, fw, fh)
    out = ASSETS / "creatures"
    alb_s.save(out / "mob_raider_albedo.png")
    nrm_s.save(out / "mob_raider_normal.png")
    emi_s.save(out / "mob_raider_emissive.png")
    return {"albedo": alb_s, "normal": nrm_s, "emissive": emi_s}


def bake_mob_golem() -> dict[str, Image.Image]:
    """24-View (8 Yaw x 3 Pitch) Faceted Pixel Low-Poly Ancient Runic Basalt Monolith Colossus (16 cols x 24 rows of 64x64).
    Cols 0..3: Idle reactor heave | Cols 4..9: 6-frame heavy colossus stomp | Cols 10..15: Double-Fist Seismic Slam!
    """
    fw, fh = 64, 64
    ramps = {
        MAT_TUNIC: make_6tone_ramp("#191d2e", "#2b324d", "#454f73", "#64729c", "#8e9dc7", "#bdc9eb"),       # Chiseled Basalt Armor
        MAT_HOOD: make_6tone_ramp("#121521", "#202538", "#343b57", "#4f597d", "#727ea6", "#95a1c7"),        # Deep Slate Core Stone
        MAT_BUCKLE: make_6tone_ramp("#634216", "#9c6b24", "#d49a38", "#f7cc5e", "#fff2a8", "#ffffff"),      # Ancient Dwarven Gold Runes
        MAT_WEAPON_EMI: make_6tone_ramp("#2ea6eb", "#63deff", "#b8f7ff", "#ebffff", "#ffffff", "#ffffff"),  # Cyan Aether Reactor & Spires
    }
    anim_sched = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 6.0) for i in range(6)]
        + [("attack", i / 6.0) for i in range(6)]
    )
    alb_s = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 16, fh * 24), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 16, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 10.5 if pitch_deg > 20.0 else (8.5 if pitch_deg < 0.0 else 7.5)
        for c_idx, (anim, ph_u) in enumerate(anim_sched):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw)
            ang = ph_u * math.tau

            bob = 0.0
            st = 0.0
            lift_l = 0.0
            lift_r = 0.0
            crouch = 0.0
            torso_pitch = 0.0
            torso_yaw = 0.0
            torso_roll = 0.0
            atk_idx = -1

            if anim == "idle":
                bob = math.sin(ang) * 0.72
            elif anim == "walk":
                s = math.sin(ang)
                st = s * 3.6
                lift_l = max(0.0, math.cos(ang)) * 2.2
                lift_r = max(0.0, -math.cos(ang)) * 2.2
                bob = abs(math.cos(ang)) * 1.30 - 0.35
                torso_yaw = -s * 7.5
                torso_roll = s * 5.2
                torso_pitch = 3.5
            else:
                atk_idx = c_idx - 10
                # 0,1: overhead double-fist hoist | 2: violent downward plunge | 3,4: earth-shatter ground impact | 5: heavy rise
                ga_tbl = (
                    (-8.0, 0.0, 0.4),
                    (-13.0, 0.0, 0.8),
                    (16.0, 1.2, -0.3),
                    (23.0, 3.0, -0.6),
                    (21.0, 2.6, -0.4),
                    (8.0, 1.0, 0.0),
                )
                torso_pitch, crouch, bob = ga_tbl[atk_idx]

            R_t = rot_y(torso_yaw) @ rot_z(torso_roll) @ rot_x(torso_pitch)

            def tp(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_t @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(14.8 + bob - crouch + v[1]), float(v[2]))

            # 1. Stout Flared Hexagonal Stone Pillar Legs + Heavy Stomping Feet!
            for sx, sd, lf in ((-5.2, -st, lift_r), (5.2, st, lift_l)):
                pb = 10 if sx < 0 else 14
                knee_y = 6.2 - crouch * 0.55 + lf * 0.8
                foot_y = 0.4 + lf * 0.75
                buf.add_faceted_prism((sx, 13.4 + bob * 0.3 - crouch * 0.7, 0.0), (sx, knee_y, sd * 0.65 + crouch * 0.55), 3.4, 3.7, 6, MAT_HOOD, pb)
                buf.add_faceted_prism((sx, knee_y + 0.2, sd * 0.65 + crouch * 0.55), (sx, foot_y, sd * 0.92), 3.8, 4.4, 6, MAT_TUNIC, pb + 1, scale_xz=(1.05, 1.12))
                buf.add_obb((sx, knee_y + 1.8, sd * 0.55 + crouch * 0.4 + 3.0), (2.1, 1.9, 1.25), MAT_BUCKLE, pb + 2)

            # 2. Chiseled Pelvis Block -> Inverted-Trapezoid Hexagonal Basalt Chest Monolith!
            buf.add_faceted_prism(tp(0.0, -2.4, 0.0), tp(0.0, 2.8, 0.0), 5.9, 6.5, 6, MAT_HOOD, 19, phase_deg=30.0, scale_xz=(1.14, 0.82))
            buf.add_faceted_prism(tp(0.0, 2.3, 0.0), tp(0.0, 18.2, 0.0), 6.5, 11.4, 6, MAT_TUNIC, 20, phase_deg=30.0, scale_xz=(1.12, 0.80))
            buf.add_obb(tp(0.0, 2.6, 4.9), (4.0, 1.5, 1.35), MAT_BUCKLE, 21, R_t)
            for s_b in (-1.0, 1.0):
                buf.add_obb(tp(s_b * 4.2, 11.4, 7.8), (1.25, 4.0, 1.35), MAT_BUCKLE, 22, R_t)
            reactor_sc = 1.12 if atk_idx in (1, 2, 3) else 1.0
            buf.add_faceted_icosphere(tp(0.0, 11.4, 8.0), (3.4 * reactor_sc, 4.1 * reactor_sc, 2.3), MAT_WEAPON_EMI, 23, detail=0, jitter=0.0, local_rot=R_t @ rot_z(45.0))

            # 3. Low-Set Carved Octagonal Stone Monolith Head + Glowing Cyan T-Visor!
            hc = tp(0.0, 21.2, 1.7)
            buf.add_faceted_prism((hc[0], hc[1] - 3.8, hc[2]), (hc[0], hc[1] + 4.1, hc[2]), 5.3, 4.8, 8, MAT_TUNIC, 24, phase_deg=22.5)
            buf.add_obb((hc[0], hc[1] + 2.6, hc[2] + 3.0), (5.0, 1.4, 2.4), MAT_HOOD, 25, R_t)
            buf.add_obb((hc[0], hc[1] + 0.5, hc[2] + 4.8), (3.6, 1.15, 0.88), MAT_WEAPON_EMI, 26, R_t)
            buf.add_obb((hc[0], hc[1] - 1.1, hc[2] + 4.8), (1.05, 2.0, 0.88), MAT_WEAPON_EMI, 26, R_t)

            # 4. Craggy Faceted Boulder Pauldrons + Erupting 6-Sided Cyan Aether Crystal Spires (calibrated headroom for all 24 views!)
            for s_p, seed_p in ((-1.0, 31), (1.0, 47)):
                p_sh = tp(s_p * 12.0, 17.0, -0.4)
                buf.add_faceted_icosphere(p_sh, (5.8, 4.8, 5.4), MAT_TUNIC, 28 if s_p < 0 else 29, detail=1, jitter=0.18, seed=seed_p, local_rot=R_t)
                buf.add_faceted_prism((p_sh[0] + s_p * 0.4, p_sh[1] + 2.0, p_sh[2] - 0.7), (p_sh[0] + s_p * 5.8, p_sh[1] + 10.6, p_sh[2] - 2.6), 2.8, 0.34, 6, MAT_WEAPON_EMI, 30)
                buf.add_faceted_prism((p_sh[0] - s_p * 1.1, p_sh[1] + 1.8, p_sh[2] - 2.4), (p_sh[0] + s_p * 1.8, p_sh[1] + 8.6, p_sh[2] - 5.8), 2.1, 0.30, 6, MAT_WEAPON_EMI, 31)
            buf.add_faceted_prism(tp(0.0, 15.0, -6.6), tp(0.5, 25.4, -10.4), 2.9, 0.36, 6, MAT_WEAPON_EMI, 32)

            # 5. Articulated Runic Upper Arms -> Glowing Cyan Elbow Joint -> Oversized Hexagonal Siege-Gauntlet Fists!
            for s_a, sd in ((-1.0, st), (1.0, -st)):
                arm_p = 36 if s_a < 0 else 42
                sh = tp(s_a * 12.4, 14.6, 0.0)
                if anim == "attack":
                    # (el_x_off, el_y, el_z, f_x_off, f_y, f_z)
                    arm_pose = (
                        (2.4, 21.0, 2.2, 1.8, 27.5, 2.6),   # 10: rising hoist
                        (2.2, 26.5, 1.2, 0.6, 34.0, 2.0),   # 11: peak double-fist overhead hoist!
                        (2.2, 18.0, 5.2, 1.2, 14.5, 8.8),   # 12: violent downward smash!
                        (2.4, 11.8, 6.2, 0.8, 5.2, 10.2),   # 13: EARTH-SHATTER GROUND SLAM!
                        (2.4, 12.2, 6.0, 0.8, 5.6, 9.8),    # 14: ground tremor hold
                        (2.4, 12.8, 2.8, 2.2, 9.8, 4.2),    # 15: heavy rise recovery
                    )[atk_idx]
                    el = (sh[0] + s_a * arm_pose[0], arm_pose[1], arm_pose[2])
                    fist = (sh[0] + s_a * arm_pose[3], arm_pose[4], arm_pose[5])
                else:
                    el = (sh[0] + s_a * 2.2, sh[1] - 5.8 + bob * 0.2, sh[2] + sd * 0.55)
                    fist = (sh[0] + s_a * 2.8, 8.2 + bob + abs(sd) * 0.25, sd * 1.15)
                buf.add_faceted_prism(sh, el, 3.4, 3.0, 6, MAT_HOOD, arm_p)
                buf.add_faceted_icosphere(el, (2.3, 2.3, 2.3), MAT_WEAPON_EMI, arm_p + 1, detail=0, jitter=0.0)
                buf.add_faceted_prism(el, fist, 3.5, 4.9, 6, MAT_TUNIC, arm_p + 2, twist_deg=12.0)
                buf.add_faceted_icosphere((fist[0], fist[1] - 1.8, fist[2] + 0.5), (4.7, 4.0, 4.6), MAT_TUNIC, arm_p + 3, detail=1, jitter=0.14, seed=55 if s_a < 0 else 61)
                buf.add_obb((fist[0] + s_a * 1.2, fist[1] - 1.0, fist[2] + 3.4), (2.2, 1.4, 1.5), MAT_BUCKLE, arm_p + 4)

            a, n, e = shade_ortho_buffer(
                buf, ramps,
                emissive_mats={MAT_WEAPON_EMI: ((232, 255, 255), (62, 220, 255))},
                spec_mat_ids={MAT_TUNIC, MAT_BUCKLE},
                outline_ink=(12, 14, 24),
            )
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    _verify_sheet_margins("mob_golem", alb_s, fw, fh)
    out = ASSETS / "creatures"
    alb_s.save(out / "mob_golem_albedo.png")
    nrm_s.save(out / "mob_golem_normal.png")
    emi_s.save(out / "mob_golem_emissive.png")
    return {"albedo": alb_s, "normal": nrm_s, "emissive": emi_s}


def bake_boss_malakor() -> dict[str, Image.Image]:
    """
    Giant 24-View (8 Yaw x 3 Pitch) Sculpted HD-2D Boss: 'CHÚA TỂ HƯ KHÔNG MALAKOR — Abyssal Eclipse Sovereign' (20x24 of 128x128)
      - Rows 0..7   : Band 0 Level (+8.5°)
      - Rows 8..15  : Band 1 High-Angle Top-Tilt (+28.0°)
      - Rows 16..23 : Band 2 Low-Angle Bottom-Tilt (-16.0°)
      - Cols 0..3 Idle | 4..7 Articulated Sovereign March | 8..11 Bloodmoon Cleave | 12..15 Sky Guillotine Leap-Slam | 16..19 Eclipse Cast/Roar!
    """
    import lib_boss_sculptor as sc

    fw, fh = 128, 128
    ramps = {
        MAT_HOOD: make_6tone_ramp("#0f0c1a", "#1f1a33", "#362d54", "#54487d", "#7b6dad", "#aba0d6"),       # Fluted Abyssal Obsidian Plate
        MAT_TUNIC: make_6tone_ramp("#380a16", "#661224", "#9e1c36", "#d4324e", "#f56078", "#ff9eab"),      # Crimson Demon Wing Membrane & Tattered Cloak
        MAT_BUCKLE: make_6tone_ramp("#664212", "#a36d1e", "#db9e34", "#fad25c", "#fff4b0", "#ffffff"),     # Solar-Gold Filigree, Horns & Claws
        MAT_PANTS: make_6tone_ramp("#171526", "#2a2642", "#433d63", "#645c8f", "#8c84ba", "#b8b1e0"),      # Forged Gunmetal Under-Plate
        MAT_WEAPON_HILT: make_6tone_ramp("#4d3214", "#825622", "#bd8334", "#ebba54", "#ffea9c", "#ffffff"),
        MAT_WEAPON_EMI: make_6tone_ramp("#b81230", "#ee2c4a", "#ff6852", "#ffc972", "#fff5cc", "#ffffff"), # Selective Bloodmoon Rune & Eye Fire
        MAT_ACCENT_EMI: make_6tone_ramp("#82124e", "#c92072", "#ff5294", "#ffb8d4", "#ffffff", "#ffffff"), # Selective Abyssal Violet-Crimson Plasma
    }
    anim_sched = (
        [("idle", i / 4.0) for i in range(4)]
        + [("walk", i / 4.0) for i in range(4)]
        + [("cleave", i / 3.0) for i in range(4)]
        + [("leap_slam", i / 3.0) for i in range(4)]
        + [("cast_roar", i / 4.0) for i in range(4)]
    )
    alb_s = Image.new("RGBA", (fw * 20, fh * 24), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 20, fh * 24), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 20, fh * 24), (0, 0, 0, 0))

    views_24 = [
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ]

    for c_idx, (anim, ph_u) in enumerate(anim_sched):
        buf = sc.SculptScene()
        ang = ph_u * math.tau
        hover = math.sin(ang) * 1.8
        stride = math.sin(ang) * 7.2 if anim == "walk" else 0.0
        lift_l = max(0.0, math.cos(ang)) * 4.2 if anim == "walk" else 0.0
        lift_r = max(0.0, -math.cos(ang)) * 4.2 if anim == "walk" else 0.0
        torso_y = 33.5 + hover
        torso_yaw = -stride * 1.8
        torso_pitch = 7.5 if anim == "walk" else 0.0
        wing_spread = 0.96 + (0.05 * math.sin(ang) if anim == "idle" else 0.0)
        wing_flap = math.sin(ang) * 2.2
        halo_rad = 10.6
        halo_spin = ang * 0.6
        tuck_legs = 0.0
        crouch_legs = 0.0
        slash = 0.0
        cast_orb_r = 0.0

        if anim == "cleave":
            cleave_idx = c_idx - 8
            if cleave_idx == 0:
                slash, torso_yaw, torso_pitch, wing_spread, wing_flap = -1.05, -34.0, -6.0, 1.04, -3.0
            elif cleave_idx == 1:
                slash, torso_yaw, torso_pitch, wing_spread, wing_flap = 0.28, 14.0, 13.0, 1.00, 1.5
            elif cleave_idx == 2:
                slash, torso_yaw, torso_pitch, wing_spread, wing_flap = 1.20, 38.0, 14.0, 0.96, 3.0
            else:
                slash, torso_yaw, torso_pitch, wing_spread, wing_flap = 0.45, 16.0, 6.0, 0.96, 0.5
        elif anim == "leap_slam":
            ls_idx = c_idx - 12
            if ls_idx == 0:
                torso_y, torso_pitch, crouch_legs, wing_spread, wing_flap = 27.5, 15.0, 5.2, 0.84, -3.5
            elif ls_idx == 1:
                torso_y, torso_pitch, tuck_legs, wing_spread, wing_flap = 35.0, -9.0, 8.8, 1.06, 3.5
            elif ls_idx == 2:
                torso_y, torso_pitch, tuck_legs, wing_spread, wing_flap = 34.0, 16.0, 6.5, 1.02, 4.5
            else:
                torso_y, torso_pitch, crouch_legs, wing_spread, wing_flap = 27.0, 20.0, 6.0, 1.05, 1.5
        elif anim == "cast_roar":
            torso_y = 33.0 + math.sin(ang) * 1.2
            torso_pitch = -9.0
            torso_yaw = math.sin(ang) * 7.5
            wing_spread = 1.06
            wing_flap = 3.2
            halo_rad = 12.6
            halo_spin = ang * 2.0
            cast_orb_r = 4.4 + 1.0 * math.sin(ang)

        R_t = rot_y(torso_yaw) @ rot_x(torso_pitch)

        def tp(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
            v = R_t @ np.array([lx, ly, lz], dtype=np.float32)
            return (float(v[0]), float(torso_y + v[1]), float(v[2]))

        # 1. SCULPTED ARTICULATED DEMON-KNIGHT LEGS (Smooth lofted thighs, fluted greaves, winged poleyns & clawed sabatons!)
        for sx, st, lf in ((-7.8, -stride, lift_r), (7.8, stride, lift_l)):
            pb = 10 if sx < 0 else 15
            hip = (sx * 0.92, torso_y - 1.2, 0.0)
            if tuck_legs > 0.1:
                knee = (sx * 1.12, hip[1] - 10.8, 5.4)
                ankle = (sx * 1.02, hip[1] - 19.2 + tuck_legs * 0.42, -4.2)
            else:
                knee = (sx * 1.02, 18.6 - crouch_legs * 0.72 + hover * 0.25 + lf * 0.85, st * 0.56 + 1.5 + crouch_legs * 0.82 + lf * 0.65)
                ankle = (sx * 1.04, 5.0 + lf * 0.72, st * 0.92)
            # Smooth muscular armored thigh -> flared gothic greave
            mid_th = (0.5 * (hip[0] + knee[0]), 0.5 * (hip[1] + knee[1]), 0.5 * (hip[2] + knee[2]) + 1.2)
            buf.add_spline_tube(
                [hip, mid_th, knee], [5.8, 5.4, 4.3], [5.4, 5.2, 4.2],
                mat_id=MAT_PANTS, part_id=pb, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=14,
            )
            mid_sh = (0.5 * (knee[0] + ankle[0]), 0.5 * (knee[1] + ankle[1]), 0.5 * (knee[2] + ankle[2]) - 1.0)
            buf.add_spline_tube(
                [knee, mid_sh, ankle], [4.4, 5.2, 4.6], [4.6, 5.4, 4.8],
                mat_id=MAT_HOOD, part_id=pb + 1, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=14,
            )
            # Sculpted winged golden knee-poleyn guard
            buf.sculpt_ellipsoid((knee[0], knee[1] + 0.4, knee[2] + 3.8), (3.4, 4.2, 2.4), MAT_BUCKLE, pb + 2)
            buf.add_spline_tube(
                [(knee[0], knee[1] - 1.5, knee[2] + 4.8), (knee[0], knee[1] + 2.2, knee[2] + 6.4), (knee[0], knee[1] + 5.8, knee[2] + 5.0)],
                [1.5, 1.4, 0.35], None, mat_id=MAT_BUCKLE, part_id=pb + 2, n_rings=7, n_sides=8,
            )
            # Arched demon-clawed sabaton foot + 3 splayed talons (zero OBB blocks!)
            foot_y = max(3.0, ankle[1] - 1.6)
            buf.sculpt_ellipsoid((ankle[0], foot_y, ankle[2] + 2.2), (4.6, 3.0, 6.2), MAT_HOOD, pb + 3, relief=sc.RELIEF_FLUTED_ARMOR)
            for cx_off in (-2.4, 0.0, 2.4):
                c0 = (ankle[0] + cx_off, foot_y - 0.8, ankle[2] + 6.4)
                c1 = (ankle[0] + cx_off * 1.25, max(1.6, foot_y - 1.8), ankle[2] + 10.4)
                buf.add_spline_tube([c0, (0.5 * (c0[0] + c1[0]), foot_y - 0.5, ankle[2] + 8.6), c1], [1.2, 0.85, 0.25], None, mat_id=MAT_BUCKLE, part_id=pb + 4, n_rings=6, n_sides=8)

        # 2. BILLOWING TATTERED ROYAL CRIMSON WAR-CLOAK WITH GOLD BROCADE HEM
        c_top = [tp(-14.5 + i * 7.25, 25.5, -7.8) for i in range(5)]
        c_bot = [
            (
                -22.5 + i * 11.25 + math.sin(ang + i * 0.7) * 2.4,
                6.8 + tuck_legs * 0.78 + hover * 0.25,
                -16.8 - abs(stride) * 0.22 - tuck_legs * 0.55,
            )
            for i in range(5)
        ]
        buf.add_billowing_cloth(
            c_top, c_bot, MAT_TUNIC, 19, relief=sc.RELIEF_BROCADE,
            belly=4.8, belly_dir=(0.0, 0.12, -1.0), pleat_amp=1.8, pleat_freq=3,
            tatter_amp=0.22, seed=13, n_u=16, n_v=12, trim_mat=MAT_BUCKLE,
        )

        # 3. TWIN GRAND 4-FINGERED WEBBED BAT-DEMON WINGS (Smooth bones + scalloped crimson membranes!)
        for s_w in (-1.0, 1.0):
            wing_bob = math.sin(ang + s_w * 0.7) * 1.8
            buf.add_demon_bat_wing(
                tp(s_w * 9.5, 21.5, -8.5),
                tp(s_w * 19.0, 29.0 + wing_bob, -12.5),
                tp(s_w * 26.5, 37.5 + wing_bob, -14.0),
                side=s_w,
                mat_bone=MAT_HOOD,
                mat_membrane=MAT_TUNIC,
                mat_claw=MAT_BUCKLE,
                part_base=20 if s_w < 0 else 25,
                spread=wing_spread * 1.04,
                flap_z=wing_flap,
                scale=1.02,
            )
            # Selective glowing abyssal energy vein tracing wing arm
            buf.add_spline_tube(
                [tp(s_w * 10.0, 21.5, -8.2), tp(s_w * (18.5 * wing_spread), 28.8 + wing_bob, -11.8), tp(s_w * (24.5 * wing_spread), 36.2 + wing_bob, -13.2)],
                [0.95, 0.75, 0.35], None, mat_id=MAT_ACCENT_EMI, part_id=20 if s_w < 0 else 25, n_rings=8, n_sides=6,
            )

        # 4. ANATOMICAL V-TAPERED GOTHIC OBSIDIAN CUIRASS + WAIST FAULD + LAYERED HIP TASSETS
        def _cuirass_prof(vt: float, th: float) -> tuple[float, float]:
            # Heroic V-tapered waist (vt=0) -> broad sculpted pectorals (vt=0.72) -> armored gorget (vt=1.0)
            w_x = 8.0 + 8.6 * (math.sin(vt * math.pi * 0.72) ** 0.90) - 2.4 * max(0.0, vt - 0.84) * 5.0
            w_z = 6.8 + 4.4 * math.sin(vt * math.pi * 0.76) - 1.8 * max(0.0, vt - 0.84) * 5.0
            front_k = max(0.0, math.sin(th))
            pec = 1.5 * front_k * math.sin(max(0.0, (vt - 0.35) / 0.65) * math.pi)
            flute = 0.55 * math.cos(th * 6.0) * (0.4 + 0.6 * vt)
            return (w_x + flute, w_z + pec + flute * 0.45)

        buf.add_lofted_shell(
            [tp(0.0, -3.5, 0.0), tp(0.0, 11.0, 0.5), tp(0.0, 27.5, 0.0)],
            _cuirass_prof, MAT_HOOD, 30, relief=sc.RELIEF_FLUTED_ARMOR,
            n_rings=16, n_sides=24, rot_mat=R_t,
        )
        # Sculpted ornate golden war-belt & abyssal buckle jewel
        buf.add_lofted_shell(
            [tp(0.0, 0.2, 0.0), tp(0.0, 4.4, 0.0)],
            lambda vt, th: (9.6 + 0.7 * math.sin(vt * math.pi), 8.2 + 0.7 * math.sin(vt * math.pi)),
            MAT_BUCKLE, 31, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=6, n_sides=20, cap_start=False, cap_end=False, rot_mat=R_t,
        )
        buf.sculpt_ellipsoid(tp(0.0, 2.4, 8.8), (2.6, 3.0, 1.9), MAT_WEAPON_EMI, 32, local_rot=R_t)
        # Curved layered Gothic Hip Tassets (smooth curved plates, zero OBB boxes!)
        for s_t in (-1.0, 1.0):
            t_top = [tp(s_t * 3.8, 0.8, 7.0), tp(s_t * 9.4, 0.6, 3.8), tp(s_t * 10.2, 0.4, -2.8)]
            t_bot = [tp(s_t * 4.8, -10.2, 8.6), tp(s_t * 11.8, -10.8, 4.6), tp(s_t * 12.2, -9.8, -3.4)]
            buf.add_billowing_cloth(
                t_top, t_bot, MAT_HOOD, 33 if s_t < 0 else 34, relief=sc.RELIEF_FLUTED_ARMOR,
                belly=1.6, belly_dir=(s_t * 0.7, 0.0, 0.7), pleat_amp=0.35, pleat_freq=2,
                tatter_amp=0.0, n_u=8, n_v=6, trim_mat=MAT_BUCKLE,
            )
        # Blazing Bloodmoon Eclipse Heart Core proud of sternum, framed by curved gold pectoral ribs!
        buf.sculpt_ellipsoid(tp(0.0, 16.8, 11.8), (4.6, 5.6, 3.1), MAT_WEAPON_EMI, 35, local_rot=R_t)
        for s_r in (-1.0, 1.0):
            buf.add_spline_tube(
                [tp(s_r * 13.0, 22.8, 7.2), tp(s_r * 7.6, 17.5, 12.0), tp(s_r * 3.4, 10.2, 11.6)],
                [1.45, 1.30, 1.05], None, mat_id=MAT_BUCKLE, part_id=36, n_rings=8, n_sides=8,
            )
        buf.add_spline_tube(
            [tp(0.0, 11.2, 13.8), tp(0.0, 16.8, 14.5), tp(0.0, 22.4, 13.6)],
            [1.0, 1.3, 0.85], None, mat_id=MAT_HOOD, part_id=36, n_rings=7, n_sides=8,
        )

        # 5. MULTI-TIERED CURVED DEMON-LORD PAULDRONS WITH SWEPT HORNS!
        for s_p in (-1.0, 1.0):
            pid = 37 if s_p < 0 else 38
            buf.sculpt_ellipsoid(tp(s_p * 18.2, 24.0, 0.0), (8.8, 6.8, 8.2), MAT_HOOD, pid, local_rot=R_t @ rot_z(-s_p * 24.0), relief=sc.RELIEF_FLUTED_ARMOR)
            buf.sculpt_ellipsoid(tp(s_p * 20.4, 20.6, 0.2), (7.2, 4.6, 6.8), MAT_BUCKLE, pid, local_rot=R_t @ rot_z(-s_p * 32.0))
            buf.add_spline_tube(
                [tp(s_p * 18.5, 27.5, 0.0), tp(s_p * 25.0, 33.8, -1.8), tp(s_p * 29.2, 39.2, -3.5)],
                [3.0, 1.9, 0.4], None, mat_id=MAT_BUCKLE, part_id=pid, n_rings=8, n_sides=10,
            )
            buf.add_spline_tube(
                [tp(s_p * 21.5, 24.2, 2.2), tp(s_p * 27.0, 27.5, 3.6), tp(s_p * 30.8, 29.8, 4.5)],
                [2.1, 1.2, 0.35], None, mat_id=MAT_BUCKLE, part_id=pid, n_rings=7, n_sides=8,
            )

        # 6. SCULPTED ARTICULATED ARMS, CLAWED GAUNTLETS & ORNATE BLOODMOON GREATSWORD
        for is_l in (False, True):
            s = 1.0 if is_l else -1.0
            aid = 40 if not is_l else 44
            sh = tp(s * 18.2, 20.8, 0.0)
            if anim == "cleave":
                if is_l:
                    el = tp(s * (19.5 - slash * 4.8), 14.5 + slash * 5.2, 8.0 + slash * 5.0)
                    hand = tp(s * (14.0 - slash * 13.8), 10.8 + slash * 5.2, 16.0 + slash * 8.4)
                else:
                    el = tp(-19.5 + slash * 3.0, 14.2 - slash * 2.4, 5.2 - slash * 4.8)
                    hand = tp(-22.0 + slash * 5.8, 10.2 - slash * 3.8, 10.5 - slash * 9.0)
            elif anim == "leap_slam":
                ls_idx = c_idx - 12
                if ls_idx == 1:
                    el, hand = tp(s * 16.8, 27.5, 5.5), tp(s * (8.2 if is_l else 13.0), 32.0, 10.2)
                elif ls_idx == 2:
                    el, hand = tp(s * 15.2, 19.0, 10.4), tp(s * (5.2 if is_l else 10.4), 14.4, 17.4)
                elif ls_idx == 3:
                    el, hand = tp(s * 16.5, 12.0, 10.8), tp(s * (6.5 if is_l else 12.2), 6.0, 16.6)
                else:
                    el, hand = tp(s * 20.5, 12.8, -1.4), tp(s * 22.0, 5.0, 3.0)
            elif anim == "cast_roar":
                if is_l:
                    el, hand = tp(21.5, 22.8, 4.6), tp(24.5, 26.8, 8.8)
                else:
                    el, hand = tp(-15.0, 16.5, 9.8), tp(-6.0, 17.2, 19.0)
            else:
                arm_sw = (-stride * 0.45) if is_l else (stride * 0.88)
                el = (sh[0] + s * 4.2, sh[1] - 9.8, sh[2] + (2.2 if is_l else -1.2) + arm_sw * 0.52)
                hand = (sh[0] + s * 4.8, sh[1] - 20.2 + abs(arm_sw) * 0.25, sh[2] + (7.0 if is_l else 1.5) + arm_sw)

            buf.add_spline_tube(
                [sh, el, hand], [4.4, 3.9, 4.5], [4.2, 3.8, 4.3],
                mat_id=MAT_PANTS, part_id=aid, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=12,
            )
            buf.sculpt_ellipsoid(el, (4.4, 4.2, 4.4), MAT_HOOD, aid + 1)
            buf.sculpt_ellipsoid(hand, (3.9, 3.8, 4.0), MAT_BUCKLE, aid + 2)
            # Clawed gauntlet fingers on off-hand
            if not is_l:
                for fi in (-1, 0, 1):
                    f_tip = (hand[0] + fi * 1.9, hand[1] - 4.2, hand[2] + 3.2)
                    buf.sculpt_capsule(hand, f_tip, 1.0, 0.3, MAT_BUCKLE, aid + 2)

            if (not is_l) and cast_orb_r > 0.1:
                orb_p = tp(-2.0, 18.5, 25.5)
                buf.sculpt_ellipsoid(orb_p, (cast_orb_r, cast_orb_r, cast_orb_r), MAT_ACCENT_EMI, 50)
                buf.sculpt_ellipsoid(orb_p, (cast_orb_r * 0.56, cast_orb_r * 0.56, cast_orb_r * 0.56), MAT_WEAPON_EMI, 51)
                for oi in range(3):
                    oa = ang * 2.0 + oi * (math.tau / 3.0)
                    op = (orb_p[0] + math.cos(oa) * 7.4, orb_p[1] + math.sin(oa) * 5.8, orb_p[2] + math.sin(oa * 1.5) * 2.8)
                    buf.sculpt_ellipsoid(op, (1.5, 2.2, 1.5), MAT_WEAPON_EMI, 52)

            if is_l:
                blade_len = 38.5
                if anim == "cleave":
                    blade_len = 35.5
                    Rw = R_t @ rot_x(80.0) @ rot_z(-slash * 64.0 - 10.0)
                    bd = Rw @ np.array([0.0, -1.0, 0.25], dtype=np.float32)
                    sw_side = Rw @ np.array([1.0, 0.0, 0.0], dtype=np.float32)
                elif anim == "leap_slam":
                    ls_idx = c_idx - 12
                    if ls_idx == 1:
                        Rw = R_t @ rot_z(54.0) @ rot_x(-22.0)
                        bd, sw_side, blade_len = Rw @ np.array([0.62, 0.72, -0.28], dtype=np.float32), Rw @ np.array([0.0, 0.3, 1.0], dtype=np.float32), 32.0
                    elif ls_idx == 2:
                        Rw = R_t @ rot_x(12.0)
                        bd, sw_side = Rw @ np.array([0.0, -0.96, 0.28], dtype=np.float32), Rw @ np.array([1.0, 0.0, 0.0], dtype=np.float32)
                    elif ls_idx == 3:
                        Rw = R_t @ rot_x(24.0)
                        bd, sw_side, blade_len = Rw @ np.array([0.0, -0.42, 0.90], dtype=np.float32), Rw @ np.array([1.0, 0.0, 0.0], dtype=np.float32), 30.0
                    else:
                        Rw = R_t @ rot_x(16.0) @ rot_z(-24.0)
                        bd, sw_side, blade_len = Rw @ np.array([0.28, -0.88, 0.38], dtype=np.float32), Rw @ np.array([1.0, 0.0, 0.0], dtype=np.float32), 31.0
                elif anim == "cast_roar":
                    Rw = R_t @ rot_z(-44.0) @ rot_x(14.0)
                    bd, sw_side, blade_len = Rw @ np.array([0.66, 0.70, 0.26], dtype=np.float32), Rw @ np.array([0.0, 0.2, 1.0], dtype=np.float32), 32.5
                else:
                    sw_tilt = 28.0 + (math.sin(ang) * 4.2 if anim == "idle" else -stride * 1.4)
                    Rw = R_t @ rot_x(sw_tilt) @ rot_z(-10.0)
                    bd, sw_side = Rw @ np.array([0.0, -1.0, 0.25], dtype=np.float32), Rw @ np.array([1.0, 0.0, 0.0], dtype=np.float32)
                bd /= max(1e-5, float(np.linalg.norm(bd)))
                sw_side /= max(1e-5, float(np.linalg.norm(sw_side)))
                grd = (hand[0] + float(bd[0]) * 4.8, hand[1] + float(bd[1]) * 4.8, hand[2] + float(bd[2]) * 4.8)
                tip = (hand[0] + float(bd[0]) * blade_len, hand[1] + float(bd[1]) * blade_len, hand[2] + float(bd[2]) * blade_len)
                buf.add_ornate_blade(
                    grd, tip, width=4.8, thickness=1.75,
                    mat_blade=MAT_HOOD, mat_fuller=MAT_WEAPON_EMI, mat_guard=MAT_WEAPON_HILT,
                    part_id=48, side_hint=(float(sw_side[0]), float(sw_side[1]), float(sw_side[2])), guard_span=2.1,
                )

        # 7. SCULPTED ABYSSAL DEMON-SOVEREIGN GREAT-HELM, SPIRAL BULL-HORNS, FANGS & ECLIPSE HALO!
        hc = tp(0.0, 36.8, 1.8)
        def _helm_prof(vt: float, th: float) -> tuple[float, float]:
            # Jaw taper at chin -> cheekbones -> broad domed cranium -> tapered crown apex
            rx = 7.4 + 2.4 * math.sin(vt * math.pi * 0.85) - 2.2 * (max(0.0, vt - 0.72) ** 1.4) * 5.0
            rz = 8.0 + 2.5 * math.sin(vt * math.pi * 0.85) - 2.2 * (max(0.0, vt - 0.72) ** 1.4) * 5.0
            # Slight Gothic crest ridge along top-front/back center
            crest = 1.2 * (abs(math.sin(th)) ** 4.0) * max(0.0, vt - 0.45)
            return (max(1.5, rx), max(1.5, rz + crest))

        buf.add_lofted_shell(
            [(hc[0], hc[1] - 8.2, hc[2]), (hc[0], hc[1] + 0.5, hc[2]), (hc[0], hc[1] + 10.6, hc[2])],
            _helm_prof, MAT_HOOD, 54, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=22, rot_mat=R_t,
        )
        # Jagged Golden Brow Diadem & Central Nose Fin
        buf.add_lofted_shell(
            [(hc[0], hc[1] + 2.8, hc[2] + 0.2), (hc[0], hc[1] + 5.6, hc[2] + 0.2)],
            lambda vt, th: (9.4 + 0.8 * math.cos(th * 5.0) * vt, 9.8 + 0.9 * math.cos(th * 5.0) * vt),
            MAT_BUCKLE, 55, n_rings=5, n_sides=20, cap_start=False, cap_end=False, rot_mat=R_t,
        )
        buf.add_spline_tube(
            [(hc[0], hc[1] - 4.2, hc[2] + 9.2), (hc[0], hc[1] + 3.2, hc[2] + 10.6), (hc[0], hc[1] + 11.8, hc[2] + 9.2)],
            [1.1, 1.5, 0.4], None, mat_id=MAT_BUCKLE, part_id=55, n_rings=8, n_sides=8,
        )
        # Ribbed Sweeping Curved Bull-Demon Horns + Fierce Cheek-Fang Plates
        for s_h in (-1.0, 1.0):
            buf.add_spline_tube(
                [
                    (hc[0] + s_h * 7.2, hc[1] + 4.8, hc[2] - 0.2),
                    (hc[0] + s_h * 15.8, hc[1] + 9.6, hc[2] - 2.6),
                    (hc[0] + s_h * 19.8, hc[1] + 19.6, hc[2] - 1.0),
                    (hc[0] + s_h * 13.8, hc[1] + 28.4, hc[2] + 3.2),
                ],
                [3.9, 2.8, 1.7, 0.35], None,
                mat_id=MAT_BUCKLE, part_id=56, ridge_amp=0.14, ridge_freq=6, n_rings=16, n_sides=12,
            )
            # Curved lower jaw fangs framing visor
            buf.add_spline_tube(
                [(hc[0] + s_h * 7.6, hc[1] - 1.6, hc[2] + 3.8), (hc[0] + s_h * 5.8, hc[1] - 6.2, hc[2] + 8.6), (hc[0] + s_h * 3.0, hc[1] - 3.6, hc[2] + 10.2)],
                [1.6, 1.2, 0.35], None, mat_id=MAT_PANTS, part_id=55, n_rings=7, n_sides=8,
            )
            # Blazing Slanted Demon Eyes
            buf.add_spline_tube(
                [(hc[0] + s_h * 2.0, hc[1] - 0.6, hc[2] + 10.2), (hc[0] + s_h * 6.8, hc[1] + 1.4, hc[2] + 9.2)],
                [1.45, 0.75], [1.1, 0.6], mat_id=MAT_WEAPON_EMI, part_id=57, n_rings=6, n_sides=8,
            )

        # 5 Orbiting Sculpted Eclipse Rune Shards crowning Malakor
        for ci in range(5):
            ca = ci * math.tau / 5.0 + halo_spin
            rx_h = hc[0] + math.cos(ca) * halo_rad
            ry_h = hc[1] + 18.8 + math.sin(ang + ci) * 1.2
            rz_h = hc[2] + math.sin(ca) * halo_rad
            buf.sculpt_ellipsoid((rx_h, ry_h, rz_h), (1.9, 3.2, 1.9), MAT_ACCENT_EMI, 58)

        def _malakor_post(albedo: np.ndarray, emissive: np.ndarray, b: sc.SculptBuffer) -> None:
            # Crisp blazing eye cores + glowing demon grin fangs when facing camera
            for s_e in (-1.0, 1.0):
                sc.paint_glow_eye(
                    albedo, emissive, b,
                    (hc[0] + s_e * 4.2, hc[1] + 0.3, hc[2] + 10.0),
                    core_rgb=(255, 246, 210), glow_rgb=(255, 58, 72),
                    w_px=2, h_px=1, head_rot=R_t,
                )

        for r_idx, pitch_deg, yaw in views_24:
            foot_row = 17.5 if pitch_deg > 20.0 else (14.5 if pitch_deg < 0.0 else 11.5)
            rbuf = sc.SculptBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            rbuf.set_camera_yaw(yaw)
            buf.render_to(rbuf)
            a, n, e = sc.shade_sculpt_buffer(
                rbuf, ramps,
                emissive_mats={
                    MAT_WEAPON_EMI: ((255, 228, 178), (255, 42, 62)),
                    MAT_ACCENT_EMI: ((255, 206, 232), (235, 36, 118)),
                },
                spec_mat_ids={MAT_HOOD, MAT_BUCKLE, MAT_PANTS},
                outline_ink=(16, 7, 15),
                post_paint_fn=_malakor_post,
            )
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    _verify_sheet_margins("boss_malakor", alb_s, fw, fh)
    out = ASSETS / "creatures"
    alb_s.save(out / "boss_malakor_albedo.png")
    nrm_s.save(out / "boss_malakor_normal.png")
    emi_s.save(out / "boss_malakor_emissive.png")
    return {"albedo": alb_s, "normal": nrm_s, "emissive": emi_s}


# ==============================================================================
# 3. 64x64 SEAMLESS 3D WORLD PIXEL-PBR SURFACE TEXTURES (32 TEXELS/M -> 2m TILE)
# ==============================================================================
def _h(x: int, y: int, s: int) -> float:
    n = (x * 374761393 + y * 668265263 + s * 1442695041) & 0x7FFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0x7FFFFFFF
    return float((n ^ (n >> 16)) & 0xFFFF) / 65535.0


def _save_surface(name: str, alb: np.ndarray, hgt: np.ndarray, nrm_strength: float = 2.6) -> None:
    out = ASSETS / "tiles"
    out.mkdir(parents=True, exist_ok=True)
    Image.fromarray(alb, "RGB").save(out / f"{name}_albedo.png")
    Image.fromarray(height_to_normal(hgt, strength=nrm_strength, wrap=True), "RGB").save(out / f"{name}_normal.png")


def _make_seamless_voronoi_tile(
    S: int,
    seed_v: int,
    n_cells: int,
    palette: list[tuple[int, int, int]],
    mortar: tuple[int, int, int],
    moss: tuple[int, int, int] | None = None,
    edge_w: float = 0.85,
    moss_prob: float = 0.14,
) -> tuple[np.ndarray, np.ndarray]:
    """Generate a seamless SxS periodic Voronoi fitted polygonal stone masonry tile with
    directional sunlit top-left bevels & shaded bottom-right chamfers matching PolygonalGridMesher 1:1!"""
    rng = random.Random(seed_v)
    grid_n = max(3, int(round(math.sqrt(n_cells))))
    step = float(S) / float(grid_n)
    pts: list[tuple[float, float, int]] = []
    for gy in range(grid_n):
        for gx in range(grid_n):
            px = (gx + 0.5 + rng.uniform(-0.34, 0.34)) * step
            py = (gy + 0.5 + rng.uniform(-0.34, 0.34)) * step
            tone = rng.randint(1, min(len(palette) - 2, 3))
            pts.append((px % S, py % S, tone))
    alb = np.zeros((S, S, 3), dtype=np.uint8)
    hgt = np.zeros((S, S), dtype=np.float32)
    for y in range(S):
        for x in range(S):
            d1 = d2 = 1e9
            best_i = 0
            best_t = 2
            best_dx = best_dy = 0.0
            for idx_p, (px, py, tone) in enumerate(pts):
                dx = x - px
                if dx > S * 0.5:
                    dx -= S
                elif dx < -S * 0.5:
                    dx += S
                dy = y - py
                if dy > S * 0.5:
                    dy -= S
                elif dy < -S * 0.5:
                    dy += S
                d = math.hypot(dx, dy)
                if d < d1:
                    d2 = d1
                    d1 = d
                    best_i = idx_p
                    best_t = tone
                    best_dx, best_dy = dx, dy
                elif d < d2:
                    d2 = d
            edge = d2 - d1
            if edge < edge_w:
                use_m = (moss is not None) and (_h(x // 2, y // 2, seed_v + 17) < moss_prob)
                alb[y, x] = moss if use_m else mortar
                hgt[y, x] = 0.14
            else:
                light_dir = -(best_dx * 0.707 + best_dy * 0.707) / max(1.0, d1)
                if edge < edge_w + 1.20 and light_dir > 0.15:
                    t_idx = min(len(palette) - 1, best_t + 1)
                    hv = 0.82
                elif edge < edge_w + 1.20 and light_dir < -0.20:
                    t_idx = max(0, best_t - 1)
                    hv = 0.44
                else:
                    micro = _h(x, y, seed_v + best_i * 7)
                    t_idx = min(len(palette) - 1, best_t + (1 if micro > 0.82 else (-1 if micro < 0.14 else 0)))
                    hv = 0.62 + min(0.16, edge * 0.025) + (micro - 0.5) * 0.05
                alb[y, x] = palette[t_idx]
                hgt[y, x] = hv
    return alb, hgt


def bake_3d_world_textures() -> None:
    S = 64

    # 1. Sanctuary Fitted Polygonal Flagstone Paving (harmonized 1:1 with poly_ground_atlas!)
    p_moss = hex_rgb("#315745")
    p_flag_ramp = make_6tone_ramp("#302d40", "#423e57", "#534f6b", "#645f7d", "#7a7596", "#948fb3")
    alb, hgt = _make_seamless_voronoi_tile(S, 901, 18, p_flag_ramp, hex_rgb("#222030"), p_moss, edge_w=0.86, moss_prob=0.20)
    _save_surface("flagstone", alb, hgt, 2.7)

    # 2. Sanctuary Fitted Polygonal Masonry (for Furnace, Brazier, Plinths & Stone Stations — matches THEME_ASHLAR 1:1, ZERO stray yellow stripes!)
    ash_ramp = make_6tone_ramp("#2b283b", "#3d3a52", "#524e6b", "#696485", "#837da1", "#a39dc4")
    alb, hgt = _make_seamless_voronoi_tile(S, 613, 22, ash_ramp, hex_rgb("#1c1a29"), p_moss, edge_w=0.82, moss_prob=0.10)
    _save_surface("ashlar", alb, hgt, 2.6)

    # 3. Harmonized Sunlit Emerald Painterly Meadow Turf (256x256 = 8.0m x 8.0m @ 32 texels/m — lush, soft, zero seafoam flatness!)
    SG = 256
    alb_g = np.zeros((SG, SG, 3), dtype=np.uint8)
    hgt_g = np.zeros((SG, SG), dtype=np.float32)
    g0 = hex_rgb("#244f3c")  # Deep cool forest-moss shadow (harmonizes with horizon pines & stone moss)
    g1 = hex_rgb("#2d6144")  # Cool emerald meadow hollow
    g2 = hex_rgb("#38734b")  # Primary lush sunlit meadow emerald (~54%)
    g3 = hex_rgb("#478752")  # Warm sun-kissed leaf green (~26%)
    g4 = hex_rgb("#5d9e5b")  # Warm sunlit clover patch highlight (~14%)
    g5 = hex_rgb("#7bb866")  # Delicate golden-green blade-tip sun fleck (~4%)
    ys_g, xs_g = np.mgrid[0:SG, 0:SG].astype(np.float32)
    ax_g = xs_g * (math.tau / SG)
    ay_g = ys_g * (math.tau / SG)
    # Broad sunlit lawn waves + organic micro-dithered transitions (zero harsh camo-blob edges!)
    wave_g = (
        0.30 * np.sin(ax_g * 2.0 + 0.5) * np.cos(ay_g * 2.0 - 0.6)
        + 0.24 * np.cos(3.0 * ax_g - 2.0 * ay_g + 1.2)
        + 0.20 * np.sin(2.0 * ax_g + 3.0 * ay_g + 2.3)
        + 0.14 * np.cos(5.0 * ax_g + 4.0 * ay_g - 0.9)
        + 0.12 * np.sin(7.0 * ax_g - 6.0 * ay_g + 1.6)
    )
    # Crisp 2x2 pixel-art woven grass grain breaking tonal edges softly
    bayer2 = (((xs_g.astype(np.int32) // 2) * 3 + (ys_g.astype(np.int32) // 2) * 5) % 4 - 1.5) * 0.055
    wf = wave_g + bayer2
    alb_g[:, :] = g2
    hgt_g[:, :] = 0.50 + wave_g * 0.032
    alb_g[wf < -0.34] = g1
    alb_g[wf > 0.20] = g3
    alb_g[wf > 0.48] = g4

    # Stamp ~340 Poisson-spaced soft woven pixel clover & short-blade clusters for painterly HD-2D lawn depth!
    rng_g = random.Random(202705)
    tuft_pts: list[tuple[int, int]] = []
    grid_sz = 10
    occ_grid: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for _ in range(5200):
        if len(tuft_pts) >= 340:
            break
        tx = rng_g.randint(0, SG - 1)
        ty = rng_g.randint(0, SG - 1)
        gx_c, gy_c = tx // grid_sz, ty // grid_sz
        ok = True
        for dy_c in (-1, 0, 1):
            for dx_c in (-1, 0, 1):
                key_c = ((gx_c + dx_c) % (SG // grid_sz + 1), (gy_c + dy_c) % (SG // grid_sz + 1))
                for ox_t, oy_t in occ_grid.get(key_c, ()):
                    dx_t = min(abs(tx - ox_t), SG - abs(tx - ox_t))
                    dy_t = min(abs(ty - oy_t), SG - abs(ty - oy_t))
                    if dx_t * dx_t + dy_t * dy_t < 11 * 11:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if ok:
            tuft_pts.append((tx, ty))
            occ_grid.setdefault((gx_c, gy_c), []).append((tx, ty))

    def _put_g(px: int, py: int, col: tuple[int, int, int], hv: float) -> None:
        alb_g[py % SG, px % SG] = col
        hgt_g[py % SG, px % SG] = hv

    micro_cream = hex_rgb("#e8f2d8")
    micro_gold = hex_rgb("#e4d97c")
    for ti, (tx, ty) in enumerate(tuft_pts):
        local_w = float(wave_g[ty, tx])
        c_sh = g0 if local_w < -0.15 else g1
        c_mid = g3 if local_w < 0.25 else g4
        c_hi = g4 if local_w < 0.10 else g5
        kind_t = ti % 5
        if kind_t == 0:
            # Soft broad 3-blade pixel lawn wisp
            _put_g(tx - 1, ty + 1, c_sh, 0.46)
            _put_g(tx, ty + 1, c_sh, 0.46)
            _put_g(tx + 1, ty + 1, c_sh, 0.47)
            _put_g(tx - 1, ty, c_mid, 0.54)
            _put_g(tx, ty, c_mid, 0.55)
            _put_g(tx + 1, ty, c_mid, 0.54)
            _put_g(tx - 2, ty - 1, c_hi, 0.58)
            _put_g(tx, ty - 1, c_hi, 0.59)
            _put_g(tx + 2, ty - 1, c_mid, 0.56)
        elif kind_t == 1:
            # Plump ground-hugging 3-leaf clover rosette
            _put_g(tx, ty + 1, c_sh, 0.46)
            _put_g(tx - 1, ty, c_mid, 0.54)
            _put_g(tx + 1, ty, c_mid, 0.54)
            _put_g(tx, ty - 1, c_hi, 0.57)
            _put_g(tx - 1, ty - 1, c_mid, 0.55)
        elif kind_t == 2:
            # Gentle 2-blade angled shoot
            _put_g(tx, ty + 1, c_sh, 0.47)
            _put_g(tx + 1, ty + 1, c_sh, 0.47)
            _put_g(tx - 1, ty, c_mid, 0.54)
            _put_g(tx, ty, c_mid, 0.55)
            _put_g(tx + 1, ty, c_hi, 0.57)
            _put_g(tx + 2, ty - 1, c_hi, 0.58)
        elif kind_t == 3:
            # Soft twin clover cushions
            _put_g(tx - 1, ty + 1, c_sh, 0.46)
            _put_g(tx + 1, ty + 1, c_sh, 0.46)
            _put_g(tx - 2, ty, c_mid, 0.54)
            _put_g(tx - 1, ty, c_hi, 0.56)
            _put_g(tx + 1, ty, c_mid, 0.54)
            _put_g(tx + 2, ty, c_hi, 0.56)
        else:
            # Tiny sunlit lawn patch (with occasional subtle 2px ground micro-bud in warm clearings!)
            _put_g(tx, ty + 1, c_sh, 0.47)
            _put_g(tx - 1, ty, c_mid, 0.54)
            _put_g(tx, ty, c_hi, 0.56)
            _put_g(tx + 1, ty, c_mid, 0.54)
            if local_w > 0.34 and ti % 15 == 4:
                _put_g(tx, ty - 1, micro_cream if (ti % 30 == 4) else micro_gold, 0.60)

    _save_surface("grass_meadow", alb_g, hgt_g, 0.38)

    # 4. Directional-Beveled Polygonal Quarry & Crystal Cavern Cliff Rock (matches THEME_CLIFF_GRASS 1:1!)
    cliff_ramp = make_6tone_ramp("#1d2030", "#2f334a", "#434866", "#5a6082", "#757ca1", "#969ec4")
    alb, hgt = _make_seamless_voronoi_tile(S, 411, 20, cliff_ramp, hex_rgb("#161826"), p_moss, edge_w=0.90, moss_prob=0.12)
    _save_surface("cliff_rock", alb, hgt, 2.9)

    # 5. Obsidian Crimson Rift Floor
    alb = np.zeros((S, S, 3), dtype=np.uint8)
    hgt = np.zeros((S, S), dtype=np.float32)
    obs = make_6tone_ramp("#140b14", "#261322", "#3d1d31", "#592a42", "#7a3b56")
    for y in range(S):
        for x in range(S):
            n = _h(x, y, 91) * 0.35 + _h(x // 2, y // 2, 97) * 0.65
            crack = abs(math.sin((x + y * 0.7) * 0.24) * math.cos((x * 0.6 - y) * 0.21))
            if crack < 0.06:
                alb[y, x] = hex_rgb("#c43528")
                hgt[y, x] = 0.12
            else:
                idx = min(4, max(0, int(n * 4.5)))
                alb[y, x] = obs[idx]
                hgt[y, x] = 0.55 + idx * 0.09
    _save_surface("obsidian_rift", alb, hgt, 2.8)

    # 6. Warm Honey-Oak Craftsman Joinery Timber (harmonized 1:1 with r_wood of Workbench, Chest & Wood items!)
    alb = np.zeros((S, S, 3), dtype=np.uint8)
    hgt = np.zeros((S, S), dtype=np.float32)
    wd = make_6tone_ramp("#2e1910", "#4f2c1b", "#784529", "#a4633b", "#cc8552", "#eab27e")
    for y in range(S):
        row, yin = y // 8, y % 8
        seam_a = (row * 23 + 9) % S
        seam_b = (seam_a + 32) % S
        for x in range(S):
            is_seam = (x == seam_a or x == seam_b)
            near_peg = (yin in (2, 5)) and (
                (x - seam_a) % S in (2, S - 2) or (x - seam_b) % S in (2, S - 2)
            )
            if yin == 0 or is_seam:
                alb[y, x] = wd[0]
                hgt[y, x] = 0.14
            elif near_peg:
                alb[y, x] = wd[5] if yin == 2 else wd[1]
                hgt[y, x] = 0.88 if yin == 2 else 0.34
            elif yin == 1 or (x - seam_a) % S == 1 or (x - seam_b) % S == 1:
                alb[y, x] = wd[4] if _h(x // 2, row, 117) > 0.28 else wd[5]
                hgt[y, x] = 0.86
            elif yin == 7:
                alb[y, x] = wd[1]
                hgt[y, x] = 0.36
            else:
                wave = math.sin((x * 0.22 + row * 1.7) + math.sin(y * 0.65) * 0.8)
                v = _h(x // 3, y, 111)
                if wave > 0.52 and v > 0.45:
                    idx_w = 4
                elif wave < -0.58 and v < 0.50:
                    idx_w = 2
                else:
                    idx_w = 3 if (v > 0.36 or (row % 2 == 0 and yin in (3, 4))) else 2
                alb[y, x] = wd[idx_w]
                hgt[y, x] = 0.64 + (idx_w - 2) * 0.08 + (v - 0.5) * 0.04
    _save_surface("wood_deck", alb, hgt, 2.3)

    # 7. Organic Pixel-Clustered Leaf & Blossom Tiles for 3D Faceted Low-Poly Tree Crowns!
    for lname, ramp, seed_off in (
        ("foliage_leaf_tile", make_6tone_ramp("#122429", "#1d3d3b", "#2d6349", "#468c54", "#72b862", "#9ed979"), 101),
        ("foliage_blossom_tile", make_6tone_ramp("#2b152d", "#54264e", "#8f3d6c", "#cc628d", "#f094b7", "#ffd1e3"), 202),
    ):
        alb = np.zeros((S, S, 3), dtype=np.uint8)
        hgt = np.zeros((S, S), dtype=np.float32)
        # Base deep foliage tone
        alb[:, :] = ramp[1]
        hgt[:, :] = 0.36
        rng_l = random.Random(seed_off)
        # Stamp 160 overlapping toroidal pixel leaf puffs (dark -> bright) for lush zero-grid pixel foliage!
        for tier, count_t, r_min, r_max in ((2, 60, 4, 6), (3, 55, 3, 5), (4, 42, 2, 4), (5, 22, 1, 3)):
            for _ in range(count_t):
                cx = rng_l.randint(0, S - 1)
                cy = rng_l.randint(0, S - 1)
                rad = rng_l.randint(r_min, r_max)
                for dy in range(-rad, rad + 1):
                    for dx in range(-rad, rad + 1):
                        if dx * dx + dy * dy <= rad * rad + 1:
                            px = (cx + dx) % S
                            py = (cy + dy) % S
                            t_idx = min(5, tier + (1 if (dy < 0 and dx < 0 and tier < 5 and (px + py) % 3 == 0) else 0))
                            alb[py, px] = ramp[t_idx]
                            hgt[py, px] = max(hgt[py, px], 0.34 + t_idx * 0.11)
        _save_surface(lname, alb, hgt, 2.2)


def bake_meadow_flora_atlas() -> dict[str, Image.Image]:
    """Bake 4x2 padded TRUE 32-texels/m Lineless HD-2D Botanical Atlas (160x80 RGBA Albedo + RGB Normal) for Y-billboarded 1.0m x 1.0m MultiMesh meadow grass & wildflowers!
    Each slot is 40x40 with a 4px transparent gutter around inner 32x32 ([4..35, 4..35]), rooted flush at y=35 in exact grass_meadow hues with ZERO harsh dark outlines!
    """
    slot = 40
    cols, rows = 4, 2
    W, H = slot * cols, slot * rows
    atlas_alb = np.zeros((H, W, 4), dtype=np.uint8)
    atlas_nrm = np.zeros((H, W, 3), dtype=np.uint8)
    atlas_nrm[:, :] = (128, 128, 255)

    # Exact grass_meadow-rooted 6-tone hue-shifted foliage ramp (root melts invisibly into the lawn!)
    f_ramp = [
        hex_rgb("#244f3c"),  # 0: Cool deep moss underside
        hex_rgb("#2d6144"),  # 1: Ground-melting emerald root (= grass_meadow g1)
        hex_rgb("#38734b"),  # 2: Primary meadow green (= grass_meadow g2)
        hex_rgb("#4b8e54"),  # 3: Sun-kissed rich leaf mid
        hex_rgb("#6bb05e"),  # 4: Warm sunlit upper foliage
        hex_rgb("#96cf6b"),  # 5: Golden-chartreuse sunlit tip
    ]

    def _paint_slot(col: int, row: int, draw_fn) -> None:
        cell = np.zeros((slot, slot, 4), dtype=np.uint8)

        def put(x: int, y: int, rgb: tuple[int, int, int]) -> None:
            if 5 <= x <= 34 and 5 <= y <= 35:
                cell[y, x] = (*rgb, 255)

        def leaf_lobe(cx: int, cy: int, rx: float, ry: float, base_tone: int = 3) -> None:
            irx, iry = int(math.ceil(rx)), int(math.ceil(ry))
            for dy in range(-iry, iry + 1):
                for dx in range(-irx, irx + 1):
                    d2 = (dx / max(0.5, rx)) ** 2 + (dy / max(0.5, ry)) ** 2
                    if d2 <= 1.02:
                        px, py = cx + dx, cy + dy
                        if py >= 34:
                            t = 1 if (py == 35 or dx > 0) else 2
                        elif dy < -ry * 0.25 and dx <= rx * 0.25:
                            t = min(5, base_tone + 1)
                        elif dy > ry * 0.35 or dx > rx * 0.45:
                            t = max(1, base_tone - 1)
                        else:
                            t = base_tone
                        put(px, py, f_ramp[t])

        def leaf_cushion(cx: int, w_half: int, h_px: int) -> None:
            """Low, plush scalloped leaf base rooted seamlessly into the meadow turf at y=35."""
            # Broad ground-fusing base row (y=33..35)
            for y in range(36 - max(3, h_px), 36):
                prog_y = (35 - y) / max(1.0, float(h_px))
                cur_w = int(round(w_half * (1.0 - prog_y * 0.42)))
                for dx in range(-cur_w, cur_w + 1):
                    px = cx + dx
                    if y >= 34:
                        t = 1 if (abs(dx) > cur_w - 2 or y == 35) else 2
                    elif prog_y > 0.58 and dx <= 1:
                        t = 4
                    elif dx > cur_w - 2:
                        t = 2
                    else:
                        t = 3
                    put(px, y, f_ramp[t])
            # Scalloped overlapping foliage puffs along top rim of cushion
            for off_x, off_y, rx, ry, bt in (
                (-int(w_half * 0.65), -int(h_px * 0.45), 2.5, 2.0, 3),
                (int(w_half * 0.65), -int(h_px * 0.42), 2.4, 2.0, 2),
                (-int(w_half * 0.25), -int(h_px * 0.72), 2.8, 2.2, 4),
                (int(w_half * 0.28), -int(h_px * 0.68), 2.6, 2.1, 3),
            ):
                leaf_lobe(cx + off_x, 35 + off_y, rx, ry, bt)

        def chunky_blade(x0: float, y0: float, x1: float, y1: float, bend: float, w_base: float = 2.0) -> None:
            steps = max(10, int(math.hypot(x1 - x0, y1 - y0) * 2.8))
            for i in range(steps + 1):
                t = i / steps
                xm = 0.5 * (x0 + x1) + bend
                ym = 0.5 * (y0 + y1) - abs(bend) * 0.20
                bx = (1.0 - t) ** 2 * x0 + 2.0 * (1.0 - t) * t * xm + t * t * x1
                by = (1.0 - t) ** 2 * y0 + 2.0 * (1.0 - t) * t * ym + t * t * y1
                ix, iy = int(round(bx)), int(round(by))
                tone = 1 if t < 0.18 else (2 if t < 0.42 else (3 if t < 0.68 else (4 if t < 0.88 else 5)))
                put(ix, iy, f_ramp[tone])
                if t < 0.58 and w_base >= 1.6:
                    side = -1 if x1 >= x0 else 1
                    put(ix + side, iy, f_ramp[max(1, tone - 1)])
                if t < 0.28 and w_base >= 2.2:
                    side2 = 1 if x1 >= x0 else -1
                    put(ix + side2, iy, f_ramp[max(1, tone - 1)])

        def blossom(cx: int, cy: int, p_dark: tuple[int, int, int], p_mid: tuple[int, int, int], p_hi: tuple[int, int, int], ctr: tuple[int, int, int], ctr_hi: tuple[int, int, int] | None = None, style: str = "daisy") -> None:
            """Chunky, charming, self-shaded 5x5..7x7 lineless pixel wildflowers!"""
            if style == "daisy":
                # Lush 5x5 / 6x6 rounded daisy with sunlit upper petals & cool shaded lower petals
                for dx, dy in (
                    (-2, -1), (-1, -2), (0, -2), (1, -2), (2, -1),
                    (-2, 0), (-1, -1), (0, -1), (1, -1), (2, 0),
                    (-2, 1), (-1, 0), (1, 0), (2, 1),
                    (-1, 1), (0, 1), (1, 1), (-1, 2), (0, 2), (1, 2),
                ):
                    col_p = p_hi if (dy <= -1 and dx <= 1) else (p_dark if (dy >= 1 and dx >= 0) or dy == 2 else p_mid)
                    put(cx + dx, cy + dy, col_p)
                put(cx, cy, ctr)
                put(cx - 1, cy, ctr)
                put(cx, cy - 1, ctr_hi if ctr_hi else ctr)
            elif style == "cup":
                # Warm golden buttercup / tulip chalice
                for dx, dy in (
                    (-2, -2), (0, -2), (2, -2),
                    (-2, -1), (-1, -1), (0, -1), (1, -1), (2, -1),
                    (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0),
                    (-1, 1), (0, 1), (1, 1),
                ):
                    col_p = p_hi if dy <= -1 and dx <= 1 else (p_dark if dy >= 1 or (dy == 0 and dx == 2) else p_mid)
                    put(cx + dx, cy + dy, col_p)
                put(cx, cy - 1, ctr_hi if ctr_hi else ctr)
                put(cx, cy, ctr)
            elif style == "clover_bloom":
                # Plump rounded coral-rose clover puff
                for dy in range(-2, 3):
                    for dx in range(-2, 3):
                        if dx * dx + dy * dy <= 5:
                            col_p = p_hi if (dy <= -1 and dx <= 0) else (p_dark if dy >= 1 else p_mid)
                            put(cx + dx, cy + dy, col_p)
                put(cx, cy - 1, ctr)
                put(cx - 1, cy, ctr)
            else:  # 5x5 star forget-me-not
                for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (1, -1), (-1, 1), (1, 1), (-1, 0), (1, 0), (0, -1), (0, 1)):
                    col_p = p_hi if (dy < 0 or (dy == 0 and dx < 0)) else (p_dark if dy > 0 else p_mid)
                    put(cx + dx, cy + dy, col_p)
                put(cx, cy, ctr)

        draw_fn(put, leaf_lobe, leaf_cushion, chunky_blade, blossom)

        # Build smooth rounded 3D normal map for lush soft sunlight response (NO black outlines!)
        nrm_cell = np.zeros((slot, slot, 3), dtype=np.uint8)
        nrm_cell[:, :] = (128, 128, 255)
        for y in range(4, 36):
            for x in range(4, 36):
                if cell[y, x, 3] > 0:
                    nx = max(-0.45, min(0.45, (x - 19.5) / 14.0))
                    ny = max(0.10, min(0.65, (32.0 - y) / 22.0))
                    nz = math.sqrt(max(0.25, 1.0 - nx * nx - ny * ny))
                    nrm_cell[y, x] = (
                        int(round((nx * 0.5 + 0.5) * 255)),
                        int(round((ny * 0.5 + 0.5) * 255)),
                        int(round((nz * 0.5 + 0.5) * 255)),
                    )

        ox, oy = col * slot, row * slot
        atlas_alb[oy : oy + slot, ox : ox + slot] = cell
        atlas_nrm[oy : oy + slot, ox : ox + slot] = nrm_cell

    # (0, 0) Variant 0: Low Cozy Meadow Grass Tuft (Cỏ Non Êm Dịu, ~0.28m tall)
    def _v0(_put, _lobe, cushion, blade, _blossom):
        cushion(20, 8, 4)
        blade(14, 35, 9, 28, -2.0, 2.0)
        blade(17, 35, 14, 26, -1.6, 2.2)
        blade(20, 35, 20, 25, 0.8, 2.2)
        blade(23, 35, 26, 26, 1.8, 2.0)
        blade(26, 35, 30, 29, 2.2, 1.8)

    # (1, 0) Variant 1: Sweeping Lush Grass & Golden Dew Plumes (Cỏ Mềm Cao, ~0.40m tall)
    def _v1(put, _lobe, cushion, blade, _blossom):
        cushion(20, 9, 5)
        blade(13, 35, 8, 26, -2.4, 2.2)
        blade(16, 35, 12, 22, -2.2, 2.2)
        blade(20, 35, 21, 20, 1.6, 2.3)
        blade(23, 35, 28, 23, 2.5, 2.1)
        blade(26, 35, 31, 28, 2.2, 1.8)
        # Soft sunlit golden seed tips (no heavy ink)
        w_mid, w_hi = hex_rgb("#e8c868"), hex_rgb("#fff2b2")
        for sx, sy in ((12, 21), (21, 19)):
            put(sx, sy, w_hi)
            put(sx, sy - 1, w_hi)
            put(sx + 1, sy, w_mid)
            put(sx - 1, sy + 1, w_mid)

    # (2, 0) Variant 2: Ground-Hugging Clover & Moss Cushion (Thảm Cỏ Ba Lá, ~0.24m tall)
    def _v2(_put, lobe, cushion, _blade, _blossom):
        cushion(20, 10, 4)
        for cx, cy, rx, ry, bt in (
            (11, 31, 3.0, 2.3, 3),
            (16, 29, 3.2, 2.5, 4),
            (22, 28, 3.4, 2.6, 4),
            (28, 30, 3.0, 2.3, 3),
            (19, 32, 3.2, 2.2, 3),
            (25, 32, 2.8, 2.1, 2),
        ):
            lobe(cx, cy, rx, ry, bt)

    # (3, 0) Variant 3: Sunlit Meadow Daisies (Hoa Cúc Trắng, ~0.50m tall)
    def _v3(_put, _lobe, cushion, blade, blossom):
        cushion(20, 9, 5)
        blade(15, 35, 12, 25, -1.6, 1.8)
        blade(20, 35, 20, 22, 0.5, 1.9)
        blade(25, 35, 27, 25, 1.6, 1.8)
        blossom(12, 24, hex_rgb("#bccce6"), hex_rgb("#e8f0fc"), hex_rgb("#ffffff"), hex_rgb("#f0b22e"), hex_rgb("#ffe878"), "daisy")
        blossom(20, 21, hex_rgb("#bccce6"), hex_rgb("#e8f0fc"), hex_rgb("#ffffff"), hex_rgb("#f0b22e"), hex_rgb("#ffe878"), "daisy")
        blossom(27, 24, hex_rgb("#bccce6"), hex_rgb("#e8f0fc"), hex_rgb("#ffffff"), hex_rgb("#f0b22e"), hex_rgb("#ffe878"), "daisy")

    # (0, 1) Variant 4: Coral-Pink Clover Blossoms (Hoa Hồng Thảo, ~0.48m tall)
    def _v4(_put, _lobe, cushion, blade, blossom):
        cushion(20, 9, 5)
        blade(15, 35, 12, 25, -1.5, 1.8)
        blade(20, 35, 20, 22, 0.6, 1.8)
        blade(25, 35, 28, 26, 1.6, 1.8)
        blossom(12, 24, hex_rgb("#c95b7e"), hex_rgb("#f78fb0"), hex_rgb("#ffd4e2"), hex_rgb("#fff099"), None, "clover_bloom")
        blossom(20, 21, hex_rgb("#c95b7e"), hex_rgb("#f78fb0"), hex_rgb("#ffd4e2"), hex_rgb("#fff099"), None, "clover_bloom")
        blossom(28, 25, hex_rgb("#c95b7e"), hex_rgb("#f78fb0"), hex_rgb("#ffd4e2"), hex_rgb("#fff099"), None, "clover_bloom")

    # (1, 1) Variant 5: Sky-Blue Forget-Me-Nots (Hoa Lam Tinh, ~0.46m tall)
    def _v5(_put, _lobe, cushion, blade, blossom):
        cushion(20, 10, 5)
        blade(14, 35, 11, 26, -1.5, 1.7)
        blade(19, 35, 18, 23, -0.4, 1.8)
        blade(23, 35, 25, 23, 0.9, 1.8)
        blade(26, 35, 29, 27, 1.5, 1.7)
        for fx, fy in ((11, 25), (18, 22), (25, 23), (29, 27)):
            blossom(fx, fy, hex_rgb("#3d7ec4"), hex_rgb("#6ec0ff"), hex_rgb("#d4f2ff"), hex_rgb("#ffe885"), None, "star")

    # (2, 1) Variant 6: Sunny Golden Buttercups (Hoa Mao Lương Vàng, ~0.50m tall)
    def _v6(_put, _lobe, cushion, blade, blossom):
        cushion(20, 9, 5)
        blade(15, 35, 12, 25, -1.6, 1.8)
        blade(20, 35, 20, 22, 0.5, 1.9)
        blade(25, 35, 28, 25, 1.7, 1.8)
        blossom(12, 24, hex_rgb("#c77b1e"), hex_rgb("#f7be38"), hex_rgb("#fff294"), hex_rgb("#f5a623"), hex_rgb("#fffdf0"), "cup")
        blossom(20, 21, hex_rgb("#c77b1e"), hex_rgb("#f7be38"), hex_rgb("#fff294"), hex_rgb("#f5a623"), hex_rgb("#fffdf0"), "cup")
        blossom(28, 24, hex_rgb("#c77b1e"), hex_rgb("#f7be38"), hex_rgb("#fff294"), hex_rgb("#f5a623"), hex_rgb("#fffdf0"), "cup")

    # (3, 1) Variant 7: Soft Lavender Bell-Sprigs (Hoa Chuông Tím, ~0.54m tall)
    def _v7(put, _lobe, cushion, blade, _blossom):
        cushion(20, 9, 5)
        blade(15, 35, 13, 25, -1.2, 1.8)
        blade(20, 35, 20, 23, 0.2, 1.9)
        blade(25, 35, 27, 25, 1.2, 1.8)
        l_lo, l_mid, l_hi = hex_rgb("#6a4ab0"), hex_rgb("#9d7af0"), hex_rgb("#e2d4ff")
        for sx, top_y in ((13, 20), (20, 17), (27, 21)):
            for sy in range(top_y, top_y + 7):
                put(sx, sy, l_hi if sy <= top_y + 2 else l_mid)
                put(sx - 1, sy + 1, l_mid if sy <= top_y + 3 else l_lo)
                put(sx + 1, sy + 1, l_lo if sy >= top_y + 2 else l_mid)

    for col, row, fn in (
        (0, 0, _v0), (1, 0, _v1), (2, 0, _v2), (3, 0, _v3),
        (0, 1, _v4), (1, 1, _v5), (2, 1, _v6), (3, 1, _v7),
    ):
        _paint_slot(col, row, fn)

    out = ASSETS / "tiles"
    out.mkdir(parents=True, exist_ok=True)
    alb_img = Image.fromarray(atlas_alb, "RGBA")
    nrm_img = Image.fromarray(atlas_nrm, "RGB")
    alb_img.save(out / "meadow_flora_albedo.png")
    nrm_img.save(out / "meadow_flora_normal.png")

    # Export Visual QA Board: 2x2 tiled 256x256 grass_meadow + all 8 lineless 32-texels/m botanical variants!
    grass_img = Image.open(out / "grass_meadow_albedo.png").convert("RGBA")
    gw, gh = grass_img.size
    board_w, board_h = 1040, 440
    board = Image.new("RGBA", (board_w, board_h), (42, 44, 58, 255))
    dr = ImageDraw.Draw(board)
    tile_box = Image.new("RGBA", (384, 384))
    for ty in range(2):
        for tx in range(2):
            tile_box.paste(grass_img, (tx * gw, ty * gh))
    board.alpha_composite(tile_box, (24, 34))
    dr.text((78, 12), "GRASS_MEADOW 256x256 (SEAMLESS 8m x 8m @ 32 TEX/M)", fill=(224, 232, 240, 255))
    labels = [
        "0: SHORT GRASS", "1: LUSH GRASS", "2: CLOVER", "3: DAISIES",
        "4: CORAL CLOVER", "5: FORGET-ME-NOT", "6: BUTTERCUP", "7: LAVENDER",
    ]
    for idx, lbl in enumerate(labels):
        c, r = idx % 4, idx // 4
        cell_crop = alb_img.crop((c * slot + 4, r * slot + 4, c * slot + 36, r * slot + 36))
        cell_big = cell_crop.resize((128, 128), Image.Resampling.NEAREST)
        px_b = 436 + c * 146
        py_b = 42 + r * 188
        dr.rectangle((px_b, py_b, px_b + 128, py_b + 128), fill=(56, 115, 75, 255), outline=(36, 79, 60, 255))
        board.alpha_composite(cell_big, (px_b, py_b))
        dr.text((px_b + 6, py_b + 134), lbl, fill=(224, 232, 240, 255))
    EXPORTS.mkdir(parents=True, exist_ok=True)
    tmp_p = EXPORTS / "turnaround_meadow_and_flora.tmp.png"
    board.save(tmp_p)
    os.replace(tmp_p, EXPORTS / "turnaround_meadow_and_flora.png")
    return {"albedo": alb_img, "normal": nrm_img}


def bake_polygonal_world_atlases() -> dict[str, dict[str, Image.Image]]:
    """
    Bake Zero-Bleed Padded 32-texel/m Polygonal World Atlases (inner 32x32 + 8px edge-replicated gutter = 48x48 per slot):
      1) assets/tiles/poly_ground_atlas_{albedo,normal}.png (4x5 slots = 192x240, RGBA Albedo + RGB Normal)
         - Slots 0..15  : Exact 16-State Dual-Grid Marching-Squares Polygonal Stone-on-Grass transitions (mask = NW*8+NE*4+SE*2+SW*1)
         - Slots 16..19 : 3 seamless Voronoi polygonal interior variants + 1 octagonal Sanctuary rune centerpiece
      2) assets/tiles/poly_block_atlas_{albedo,normal}.png (4x4 slots = 192x192, RGB Albedo + RGB Normal)
         - Slots 0..7   : Theme 0 CLIFF_GRASS (Turf Cap, 45° Grass-Overhang Bevel, Wall Top/Mid/Base, 45° Quoin Chamfer, Ramp, Cheek)
         - Slots 8..15  : Theme 1 STONE_ASHLAR (Polygonal Stone Cap, 45° Coping Bevel, Fitted Polygonal Masonry Top/Mid/Base, 45° Quoin, Stairs, Cheek)
      3) exports/turnaround_polygonal_world_rules.png : Visual QA Board verifying 0px seam error across Dual-Grid & 3D polygonal blocks!
    """
    S = 32
    PAD = 8
    SLOT = S + PAD * 2  # 48px

    def _pad_cell(arr: np.ndarray) -> np.ndarray:
        """Replicate 32x32 border texels across 8px gutter for zero UV bleeding."""
        return np.pad(arr, ((PAD, PAD), (PAD, PAD), (0, 0)), mode="edge")

    def _voronoi_masonry(seed_v: int, n_pts: int, palette: list[tuple[int, int, int]], mortar: tuple[int, int, int], moss: tuple[int, int, int] | None = None, edge_w: float = 0.85, moss_prob: float = 0.22) -> tuple[np.ndarray, np.ndarray]:
        """Generate a 100% seamless periodic 32x32 Voronoi interlocking polygonal stone slab field (RGB + height)."""
        rng_v = random.Random(seed_v)
        # Stratified jittered periodic seeds -> crisp 5-, 6-, and 7-sided fitted polygonal stones (zero thin slivers!)
        pts: list[tuple[float, float, int]] = []
        gx_n = 3 if n_pts <= 9 else 4
        gy_n = 3
        cell_w, cell_h = S / gx_n, S / gy_n
        for gy in range(gy_n):
            for gx in range(gx_n):
                px = (gx + 0.5 + rng_v.uniform(-0.28, 0.28)) * cell_w
                py = (gy + 0.5 + rng_v.uniform(-0.28, 0.28)) * cell_h
                # Cohesive mid-tone range [2, 3] avoids checkerboard luminance oscillation when tiled!
                tone = 3 if rng_v.random() < 0.48 else 2
                pts.append((px % S, py % S, tone))

        alb = np.zeros((S, S, 3), dtype=np.uint8)
        hgt = np.zeros((S, S), dtype=np.float32)
        for y in range(S):
            for x in range(S):
                d1 = d2 = 1e9
                best_i = 0
                best_t = 2
                best_dx = best_dy = 0.0
                for idx_p, (px, py, tone) in enumerate(pts):
                    dx = x - px
                    if dx > S * 0.5:
                        dx -= S
                    elif dx < -S * 0.5:
                        dx += S
                    dy = y - py
                    if dy > S * 0.5:
                        dy -= S
                    elif dy < -S * 0.5:
                        dy += S
                    d = math.hypot(dx, dy)
                    if d < d1:
                        d2 = d1
                        d1 = d
                        best_i = idx_p
                        best_t = tone
                        best_dx, best_dy = dx, dy
                    elif d < d2:
                        d2 = d
                edge = d2 - d1
                if edge < edge_w:
                    use_m = (moss is not None) and (_h(x // 2, y // 2, seed_v + 17) < moss_prob)
                    alb[y, x] = moss if use_m else mortar
                    hgt[y, x] = 0.14
                else:
                    # Directional polygonal bevel: top-left edge inside polygon catches warm sunlight, bottom-right shades!
                    light_dir = -(best_dx * 0.707 + best_dy * 0.707) / max(1.0, d1)
                    if edge < edge_w + 1.15 and light_dir > 0.15:
                        t_idx = min(len(palette) - 1, best_t + 1)
                        hv = 0.80
                    elif edge < edge_w + 1.15 and light_dir < -0.20:
                        t_idx = max(0, best_t - 1)
                        hv = 0.44
                    else:
                        micro = _h(x, y, seed_v + best_i * 7)
                        t_idx = min(len(palette) - 1, best_t + (1 if micro > 0.82 else (-1 if micro < 0.14 else 0)))
                        hv = 0.62 + min(0.14, edge * 0.025) + (micro - 0.5) * 0.05
                    alb[y, x] = palette[t_idx]
                    hgt[y, x] = hv
        return alb, hgt

    # ------------------------------------------------------------------
    # 1. DUAL-GRID 16-STATE POLYGONAL GROUND ATLAS (4x5 padded = 192x240)
    # ------------------------------------------------------------------
    g_cols, g_rows = 4, 5
    g_alb_atlas = np.zeros((g_rows * SLOT, g_cols * SLOT, 4), dtype=np.uint8)
    g_nrm_atlas = np.zeros((g_rows * SLOT, g_cols * SLOT, 3), dtype=np.uint8)
    g_nrm_atlas[:, :] = (128, 128, 255)

    p_mortar = hex_rgb("#222030")
    p_moss = hex_rgb("#315745")
    p_curb_ink = hex_rgb("#1e2e29")
    p_stone_ramp = make_6tone_ramp("#302d40", "#423e57", "#534f6b", "#645f7d", "#7a7596", "#948fb3")
    p_gold_rune = hex_rgb("#d6b25e")
    p_cyan_rune = hex_rgb("#5ce0ff")

    # Shared periodic Voronoi stone interior so slots 1..15 flow with 0px seam discontinuity!
    base_stone_rgb, base_stone_h = _voronoi_masonry(901, 9, p_stone_ramp, p_mortar, p_moss, edge_w=0.82, moss_prob=0.22)

    def _dual_grid_sd_px(x: int, y: int, mask: int) -> float:
        """Exact analytical signed distance in pixels (positive = inside stone) crossing every differing edge at 15.5px!"""
        u = (x + 0.5) / float(S)
        v = (y + 0.5) / float(S)
        s2 = 0.70710678
        if mask == 0:
            return -99.0
        if mask == 15:
            return 99.0
        # 1-corner outer 45° octagonal chamfers
        if mask == 8:   # NW
            return (0.5 - (u + v)) * s2 * S
        if mask == 4:   # NE
            return (0.5 - ((1.0 - u) + v)) * s2 * S
        if mask == 2:   # SE
            return (0.5 - ((1.0 - u) + (1.0 - v))) * s2 * S
        if mask == 1:   # SW
            return (0.5 - (u + (1.0 - v))) * s2 * S
        # 2-adjacent-corner straight edges
        if mask == 12:  # N (NW+NE)
            return (0.5 - v) * S
        if mask == 6:   # E (NE+SE)
            return (u - 0.5) * S
        if mask == 3:   # S (SE+SW)
            return (v - 0.5) * S
        if mask == 9:   # W (SW+NW)
            return (0.5 - u) * S
        # 3-corner inner 45° chamfered corners (exact complements of 1-corner!)
        if mask == 7:   # no NW
            return ((u + v) - 0.5) * s2 * S
        if mask == 11:  # no NE
            return (((1.0 - u) + v) - 0.5) * s2 * S
        if mask == 13:  # no SE
            return (((1.0 - u) + (1.0 - v)) - 0.5) * s2 * S
        if mask == 14:  # no SW
            return ((u + (1.0 - v)) - 0.5) * s2 * S
        # 2-diagonal-corner 45° polygonal bridge walkways (exact midpoint crossings on ALL 4 edges!)
        if mask == 10:  # NW + SE
            return (0.5 - abs(u - v)) * s2 * S
        if mask == 5:   # NE + SW
            return (0.5 - abs((1.0 - u) - v)) * s2 * S
        return -99.0

    def _put_ground_slot(slot_idx: int, rgba32: np.ndarray, hgt32: np.ndarray, wrap_nrm: bool = False) -> None:
        nrm32 = height_to_normal(hgt32, strength=2.6, wrap=wrap_nrm)
        col = slot_idx % g_cols
        row = slot_idx // g_cols
        ox, oy = col * SLOT, row * SLOT
        g_alb_atlas[oy : oy + SLOT, ox : ox + SLOT] = _pad_cell(rgba32)
        g_nrm_atlas[oy : oy + SLOT, ox : ox + SLOT] = _pad_cell(nrm32)

    for mask in range(16):
        rgba = np.zeros((S, S, 4), dtype=np.uint8)
        hgt = np.full((S, S), 0.10, dtype=np.float32)
        if mask == 15:
            rgba[..., :3] = base_stone_rgb
            rgba[..., 3] = 255
            hgt[:, :] = base_stone_h
            _put_ground_slot(15, rgba, hgt, wrap_nrm=True)
            continue
        if mask == 0:
            _put_ground_slot(0, rgba, hgt, wrap_nrm=False)
            continue

        for y in range(S):
            for x in range(S):
                d = _dual_grid_sd_px(x, y, mask)
                if d < 0.0:
                    continue
                rgba[y, x, 3] = 255
                if d < 1.05:
                    # Crisp 1px dark mossy-slate curb outline locking cleanly onto calm grass_meadow!
                    rgba[y, x, :3] = p_moss if ((x + y) % 5 == 0) else p_curb_ink
                    hgt[y, x] = 0.24
                elif d < 3.65:
                    # Raised chiseled polygonal curb stones segmented every ~7px along edge!
                    seg = ((x + y) if mask in (1, 2, 4, 5, 7, 8, 10, 11, 13, 14) else (x if mask in (3, 12) else y)) % 8
                    if seg == 0 and d > 1.35:
                        rgba[y, x, :3] = p_mortar
                        hgt[y, x] = 0.26
                    elif d < 2.25:
                        # Outer sunlit bevel ridge of the polygonal stone curb
                        rgba[y, x, :3] = p_stone_ramp[4] if (y < 16 or x < 16) else p_stone_ramp[3]
                        hgt[y, x] = 0.88
                    else:
                        rgba[y, x, :3] = p_stone_ramp[3] if seg < 5 else p_stone_ramp[2]
                        hgt[y, x] = 0.78
                elif d < 4.55:
                    # Recessed mortar joint separating raised outer polygonal curb from interior Voronoi flagstones!
                    rgba[y, x, :3] = p_moss if _h(x, y, 73) > 0.72 else p_mortar
                    hgt[y, x] = 0.16
                else:
                    rgba[y, x, :3] = base_stone_rgb[y, x]
                    hgt[y, x] = base_stone_h[y, x]
        _put_ground_slot(mask, rgba, hgt, wrap_nrm=False)

    # Extra Row 4 Seamless Polygonal Interior Variants (Slots 16..18) sharing exact border seams with Slot 15!
    # Also compute a subtly warmer & cooler sibling Voronoi with the EXACT SAME polygon geometry (seed 901)!
    alt_warm_ramp = make_6tone_ramp("#343042", "#474259", "#5a5570", "#6c6782", "#827c9c", "#9c96b8")
    alt_cool_ramp = make_6tone_ramp("#2b293b", "#3c3952", "#4b4863", "#5c5875", "#726e8f", "#8c87ab")
    warm_stone_rgb, _ = _voronoi_masonry(901, 9, alt_warm_ramp, p_mortar, p_moss, edge_w=0.82, moss_prob=0.14)
    cool_stone_rgb, _ = _voronoi_masonry(901, 9, alt_cool_ramp, p_mortar, p_moss, edge_w=0.82, moss_prob=0.34)
    for v_i in range(3):
        rgba = np.zeros((S, S, 4), dtype=np.uint8)
        rgba[..., :3] = base_stone_rgb.copy()
        rgba[..., 3] = 255
        hgt = base_stone_h.copy()
        # Gently tint central interior flagstones (strictly inside [5..26] away from borders) for organic non-repeating paving!
        src_alt = warm_stone_rgb if v_i == 0 else (cool_stone_rgb if v_i == 1 else base_stone_rgb)
        for y in range(6, S - 6):
            for x in range(6, S - 6):
                if hgt[y, x] >= 0.24:
                    if v_i in (0, 1):
                        rgba[y, x, :3] = src_alt[y, x]
                elif v_i == 2 and _h(x, y, 1301) < 0.55:
                    rgba[y, x, :3] = p_moss
        rng_i = random.Random(1200 + v_i * 37)
        for _ in range(10 + v_i * 4):
            px = rng_i.randint(6, S - 7)
            py = rng_i.randint(6, S - 7)
            if hgt[py, px] < 0.25:
                rgba[py, px, :3] = p_moss
            elif v_i == 2 and rng_i.random() < 0.45:
                rgba[py, px, :3] = p_stone_ramp[4]
                hgt[py, px] = 0.78
        _put_ground_slot(16 + v_i, rgba, hgt, wrap_nrm=True)

    # Slot 19: Octagonal Sanctuary Rune Centerpiece Slab (seamless border with Slot 15!)
    rgba19 = np.zeros((S, S, 4), dtype=np.uint8)
    rgba19[..., :3] = base_stone_rgb.copy()
    rgba19[..., 3] = 255
    hgt19 = base_stone_h.copy()
    for y in range(4, S - 4):
        for x in range(4, S - 4):
            dx, dy = abs(x - 15.5), abs(y - 15.5)
            oct_d = max(dx, dy, (dx + dy) * 0.7071)
            if 9.2 <= oct_d <= 11.0:
                rgba19[y, x, :3] = p_gold_rune if oct_d < 10.2 else p_mortar
                hgt19[y, x] = 0.86 if oct_d < 10.2 else 0.16
            elif 4.2 <= oct_d <= 5.4:
                rgba19[y, x, :3] = p_cyan_rune
                hgt19[y, x] = 0.84
            elif oct_d < 4.2:
                rgba19[y, x, :3] = p_stone_ramp[3] if (x + y) % 2 == 0 else p_stone_ramp[2]
                hgt19[y, x] = 0.74
    _put_ground_slot(19, rgba19, hgt19, wrap_nrm=True)

    # ------------------------------------------------------------------
    # 2. 3D POLYGONAL BLOCK & RAMP ATLAS (4x4 padded = 192x192)
    # ------------------------------------------------------------------
    b_cols, b_rows = 4, 4
    b_alb_atlas = np.zeros((b_rows * SLOT, b_cols * SLOT, 3), dtype=np.uint8)
    b_nrm_atlas = np.zeros((b_rows * SLOT, b_cols * SLOT, 3), dtype=np.uint8)
    b_nrm_atlas[:, :] = (128, 128, 255)

    def _put_block_slot(slot_idx: int, rgb32: np.ndarray, hgt32: np.ndarray, nrm_str: float = 2.6, wrap_nrm: bool = True) -> None:
        nrm32 = height_to_normal(hgt32, strength=nrm_str, wrap=wrap_nrm)
        col = slot_idx % b_cols
        row = slot_idx // b_cols
        ox, oy = col * SLOT, row * SLOT
        b_alb_atlas[oy : oy + SLOT, ox : ox + SLOT] = _pad_cell(rgb32)
        b_nrm_atlas[oy : oy + SLOT, ox : ox + SLOT] = _pad_cell(nrm32)

    # Palettes harmonized 1:1 with grass_meadow & Sanctuary stone
    g_dark, g_cool, g_mid, g_warm, g_hi = hex_rgb("#2a543f"), hex_rgb("#356649"), hex_rgb("#3c714f"), hex_rgb("#457d57"), hex_rgb("#589668")
    cliff_ramp = make_6tone_ramp("#1d2030", "#2f334a", "#434866", "#5a6082", "#757ca1", "#969ec4")
    cliff_mortar = hex_rgb("#161826")
    ash_ramp = make_6tone_ramp("#221f33", "#36324d", "#4d486b", "#68628a", "#8982ad", "#b5aed9")
    ash_mortar = hex_rgb("#141221")
    gold_hi = hex_rgb("#ffe68a")
    gold_mid = hex_rgb("#de9f35")
    gold_dk = hex_rgb("#825418")
    aether_gem = hex_rgb("#68ecff")

    # Shared periodic Voronoi cliff & fitted polygonal Sanctuary masonry
    cliff_mid_rgb, cliff_mid_h = _voronoi_masonry(411, 9, cliff_ramp, cliff_mortar, p_moss, edge_w=0.88, moss_prob=0.16)
    ash_mid_rgb, ash_mid_h = _voronoi_masonry(613, 12, ash_ramp, ash_mortar, p_moss, edge_w=0.92, moss_prob=0.06)

    # --- Theme 0 (Slots 0..7): CLIFF_GRASS ---
    # Slot 0: Seamless Calm Meadow Turf Top Cap (harmonized 1:1 with grass_meadow — ultra-calm, ZERO blotchy repeat circles!)
    t0_rgb = np.full((S, S, 3), g_mid, dtype=np.uint8)
    t0_h = np.full((S, S), 0.52, dtype=np.float32)
    for y in range(S):
        for x in range(S):
            n_m = _h(x // 2, y // 2, 419)
            if n_m < 0.14:
                t0_rgb[y, x] = g_cool
                t0_h[y, x] = 0.49
            elif n_m > 0.88:
                t0_rgb[y, x] = g_warm
                t0_h[y, x] = 0.55
    # Delicate 2px pixel grass tufts matching calm grass_meadow density
    for gx_t, gy_t in ((5, 6), (21, 9), (12, 18), (26, 22), (3, 27), (17, 29)):
        t0_rgb[gy_t % S, gx_t % S] = g_hi
        t0_rgb[(gy_t + 1) % S, gx_t % S] = g_warm
        t0_rgb[(gy_t + 1) % S, (gx_t + 1) % S] = g_dark
        t0_h[gy_t % S, gx_t % S] = 0.62
    _put_block_slot(0, t0_rgb, t0_h, nrm_str=0.55, wrap_nrm=True)

    # Slot 1: 45° Top Rim Bevel (Lush scalloped pixel grass draping over chiseled cliff rim!)
    t1_rgb = cliff_mid_rgb.copy()
    t1_h = cliff_mid_h.copy()
    for x in range(S):
        fringe = 17 + int(round(math.sin(x * math.tau / S * 3.0) * 2.6 + math.cos(x * math.tau / S * 5.0) * 1.4))
        for y in range(S):
            if y < fringe - 2:
                t1_rgb[y, x] = g_hi if y < 5 else (g_warm if y < 11 else g_mid)
                t1_h[y, x] = 0.76 - y * 0.01
            elif y < fringe:
                t1_rgb[y, x] = g_dark
                t1_h[y, x] = 0.66
            elif y == fringe:
                t1_rgb[y, x] = cliff_mortar
                t1_h[y, x] = 0.18
    _put_block_slot(1, t1_rgb, t1_h, nrm_str=2.2, wrap_nrm=False)

    # Slot 2: Cliff Wall Top/Single (scalloped grass overhang + polygonal rock + mossy foot)
    t2_rgb = cliff_mid_rgb.copy()
    t2_h = cliff_mid_h.copy()
    for x in range(S):
        fringe = 5 + int(round(math.sin(x * math.tau / S * 3.0 + 0.8) * 1.8 + math.cos(x * math.tau / S * 6.0) * 0.9))
        for y in range(S):
            if y < fringe - 1:
                t2_rgb[y, x] = g_warm if y < 2 else g_mid
                t2_h[y, x] = 0.80
            elif y == fringe - 1:
                t2_rgb[y, x] = g_dark
                t2_h[y, x] = 0.64
            elif y == fringe:
                t2_rgb[y, x] = cliff_mortar
                t2_h[y, x] = 0.14
            elif y >= S - 3:
                t2_rgb[y, x] = p_moss if (x + y) % 2 == 0 else cliff_ramp[0]
                t2_h[y, x] = 0.30
    _put_block_slot(2, t2_rgb, t2_h, nrm_str=2.8, wrap_nrm=False)

    # Slot 3: Cliff Wall Mid (pure seamless Voronoi polygonal boulders)
    _put_block_slot(3, cliff_mid_rgb, cliff_mid_h, nrm_str=2.8, wrap_nrm=True)

    # Slot 4: Cliff Wall Base Skirt
    t4_rgb = cliff_mid_rgb.copy()
    t4_h = cliff_mid_h.copy()
    for y in range(S - 6, S):
        for x in range(S):
            if y >= S - 3 or _h(x, y, 505) > 0.45:
                t4_rgb[y, x] = p_moss if y < S - 1 else g_dark
                t4_h[y, x] = 0.34
    _put_block_slot(4, t4_rgb, t4_h, nrm_str=2.6, wrap_nrm=False)

    # Slot 5: 45° Vertical Corner Chamfer (chiseled polygonal rock corner quoins!)
    t5_rgb = np.zeros((S, S, 3), dtype=np.uint8)
    t5_h = np.zeros((S, S), dtype=np.float32)
    for y in range(S):
        band = y // 8
        yin = y % 8
        for x in range(S):
            if yin == 0:
                t5_rgb[y, x] = cliff_mortar
                t5_h[y, x] = 0.16
            elif x <= 3 or x >= S - 4:
                t5_rgb[y, x] = cliff_ramp[4] if x <= 3 else cliff_ramp[1]
                t5_h[y, x] = 0.72 if x <= 3 else 0.42
            else:
                t_i = 4 if (yin == 1 or (band % 2 == 0 and x < 18)) else (3 if band % 2 == 1 else 2)
                t5_rgb[y, x] = cliff_ramp[t_i]
                t5_h[y, x] = 0.66 + (0.14 if yin == 1 else 0.0)
        if y < 5:
            t5_rgb[y, :] = g_warm if y < 2 else g_mid
            t5_h[y, :] = 0.78
    _put_block_slot(5, t5_rgb, t5_h, nrm_str=2.6, wrap_nrm=False)

    # Slot 6: 45° Polygonal Hillside Ramp (natural stone stepping slabs in mossy grass!)
    t6_rgb = t0_rgb.copy()
    t6_h = t0_h.copy()
    for step_i in range(4):
        sy0 = step_i * 8 + 1
        sy1 = sy0 + 5
        sx0 = 4 + (step_i % 2) * 2
        sx1 = S - 4 - ((step_i + 1) % 2) * 2
        for y in range(sy0, min(S, sy1 + 1)):
            for x in range(sx0, sx1):
                if y == sy0 or y == sy1 or x == sx0 or x == sx1 - 1:
                    t6_rgb[y, x] = cliff_mortar
                    t6_h[y, x] = 0.22
                elif y == sy0 + 1:
                    t6_rgb[y, x] = p_stone_ramp[4]
                    t6_h[y, x] = 0.90
                else:
                    t6_rgb[y, x] = p_stone_ramp[3 if (x + step_i) % 5 != 0 else 2]
                    t6_h[y, x] = 0.76
    _put_block_slot(6, t6_rgb, t6_h, nrm_str=2.5, wrap_nrm=False)

    # Slot 7: Ramp Side Cheek (pure polygonal boulders + lush scalloped grass lip along y == x slope edge!)
    t7_rgb = cliff_mid_rgb.copy()
    t7_h = cliff_mid_h.copy()
    for y in range(S):
        for x in range(S):
            d_slope = y - x
            if 0 <= d_slope <= 2:
                t7_rgb[y, x] = g_warm if d_slope == 0 else (g_mid if d_slope == 1 else g_dark)
                t7_h[y, x] = 0.78
            elif d_slope == 3:
                t7_rgb[y, x] = cliff_mortar
                t7_h[y, x] = 0.18
            elif y >= S - 3:
                t7_rgb[y, x] = p_moss if (x + y) % 2 == 0 else cliff_ramp[0]
                t7_h[y, x] = 0.30
    _put_block_slot(7, t7_rgb, t7_h, nrm_str=2.6, wrap_nrm=False)

    # --- Theme 1 (Slots 8..15): STONE_ASHLAR (Royal Sanctuary Fitted Polygonal Masonry!) ---
    # Slot 8: Sculpted Octagonal Sanctuary Keystone Flagstone Top Cap (bronze-gold inlay border + subtle Aether keystone!)
    t8_rgb = base_stone_rgb.copy()
    t8_h = base_stone_h.copy()
    for y in range(S):
        for x in range(S):
            dx_c = abs(x - 15.5)
            dy_c = abs(y - 15.5)
            oct_d = max(dx_c, dy_c, (dx_c + dy_c) * 0.7071)
            if 11.2 <= oct_d <= 12.6:
                t8_rgb[y, x] = gold_hi if (x + y) < 30 else gold_mid
                t8_h[y, x] = 0.90
            elif 12.6 < oct_d <= 13.5 or 10.2 <= oct_d < 11.2:
                t8_rgb[y, x] = ash_mortar
                t8_h[y, x] = 0.20
            elif oct_d <= 2.3:
                t8_rgb[y, x] = aether_gem if oct_d <= 1.35 else gold_mid
                t8_h[y, x] = 0.94
            elif oct_d <= 3.2:
                t8_rgb[y, x] = ash_mortar
                t8_h[y, x] = 0.22
    _put_block_slot(8, t8_rgb, t8_h, nrm_str=2.7, wrap_nrm=False)

    # Slot 9: 45° Sculpted Hammered Bronze-Gold & Chiseled Stone Crown Coping Bevel
    t9_rgb = np.zeros((S, S, 3), dtype=np.uint8)
    t9_h = np.zeros((S, S), dtype=np.float32)
    for y in range(S):
        for x in range(S):
            if y in (0, 12, 18, 31) or (x % 8 == 0 and (y < 12 or y > 18)):
                t9_rgb[y, x] = ash_mortar
                t9_h[y, x] = 0.14
            elif 13 <= y <= 17:
                if x % 8 == 0:
                    t9_rgb[y, x] = gold_dk
                    t9_h[y, x] = 0.62
                else:
                    t9_rgb[y, x] = gold_hi if y in (13, 14) else (gold_mid if y in (15, 16) else gold_dk)
                    t9_h[y, x] = 0.96 if y <= 15 else 0.78
            elif y < 12:
                t9_rgb[y, x] = ash_ramp[5 if y < 4 else (4 if y < 8 else 3)]
                t9_h[y, x] = 0.86
            else:
                t9_rgb[y, x] = ash_ramp[3 if y < 23 else (2 if y < 28 else 1)]
                t9_h[y, x] = 0.58
    _put_block_slot(9, t9_rgb, t9_h, nrm_str=2.8, wrap_nrm=False)

    # Slot 10: Fitted Polygonal Masonry Wall Top/Single (carved golden-trimmed cornice frieze + deep polygonal stones!)
    t10_rgb = ash_mid_rgb.copy()
    t10_h = ash_mid_h.copy()
    for y in range(S):
        for x in range(S):
            if y in (0, 5):
                t10_rgb[y, x] = ash_mortar
                t10_h[y, x] = 0.14
            elif y in (1, 2, 3, 4):
                if y == 2 or y == 3:
                    t10_rgb[y, x] = gold_hi if (y == 2 and x % 8 != 0) else (gold_dk if x % 8 == 0 else gold_mid)
                    t10_h[y, x] = 0.94
                else:
                    t10_rgb[y, x] = ash_ramp[5] if y == 1 else ash_ramp[2]
                    t10_h[y, x] = 0.86 if y == 1 else 0.56
            elif y >= S - 3:
                t10_rgb[y, x] = ash_mortar if y == S - 1 else ash_ramp[1]
                t10_h[y, x] = 0.36
    _put_block_slot(10, t10_rgb, t10_h, nrm_str=3.0, wrap_nrm=False)

    # Slot 11: Fitted Polygonal Masonry Mid
    _put_block_slot(11, ash_mid_rgb, ash_mid_h, nrm_str=3.0, wrap_nrm=True)

    # Slot 12: Fitted Polygonal Masonry Heavy Basalt-Slate Base Plinth
    t12_rgb = ash_mid_rgb.copy()
    t12_h = ash_mid_h.copy()
    for y in range(S - 6, S):
        for x in range(S):
            if y == S - 6 or (x % 8 == 0 and y > S - 6):
                t12_rgb[y, x] = ash_mortar
                t12_h[y, x] = 0.14
            elif y == S - 5:
                t12_rgb[y, x] = ash_ramp[3]
                t12_h[y, x] = 0.78
            elif y >= S - 2 and _h(x, y, 711) > 0.62:
                t12_rgb[y, x] = p_moss
                t12_h[y, x] = 0.34
            else:
                t12_rgb[y, x] = ash_ramp[1 if y < S - 1 else 0]
                t12_h[y, x] = 0.50 if y < S - 1 else 0.32
    _put_block_slot(12, t12_rgb, t12_h, nrm_str=2.9, wrap_nrm=False)

    # Slot 13: 45° Polygonal Stone Corner Quoin (bold alternating sculpted corner stones + golden cornice band!)
    t13_rgb = np.zeros((S, S, 3), dtype=np.uint8)
    t13_h = np.zeros((S, S), dtype=np.float32)
    for y in range(S):
        row_q = y // 8
        yin = y % 8
        for x in range(S):
            if yin == 0 or x in (0, S - 1):
                t13_rgb[y, x] = ash_mortar
                t13_h[y, x] = 0.14
            elif y in (2, 3):
                t13_rgb[y, x] = gold_hi if y == 2 else gold_mid
                t13_h[y, x] = 0.94
            elif yin == 1 or x <= 3:
                t13_rgb[y, x] = ash_ramp[5 if yin == 1 else 4]
                t13_h[y, x] = 0.88
            elif x >= S - 4:
                t13_rgb[y, x] = ash_ramp[1]
                t13_h[y, x] = 0.40
            else:
                t13_rgb[y, x] = ash_ramp[4 if row_q % 2 == 0 else 2]
                t13_h[y, x] = 0.76
    _put_block_slot(13, t13_rgb, t13_h, nrm_str=2.9, wrap_nrm=False)

    # Slot 14: 45° Carved Polygonal Stone Stairway (8 crisp chiseled steps!)
    t14_rgb = np.zeros((S, S, 3), dtype=np.uint8)
    t14_h = np.zeros((S, S), dtype=np.float32)
    for y in range(S):
        yin = y % 4
        for x in range(S):
            if x <= 2 or x >= S - 3:
                # Chiseled polygonal side banister curbs!
                t14_rgb[y, x] = ash_mortar if x in (0, S - 1) else (ash_ramp[4] if x == 1 else ash_ramp[2])
                t14_h[y, x] = 0.88 if x in (1, S - 2) else 0.24
            elif yin == 0:
                t14_rgb[y, x] = ash_mortar
                t14_h[y, x] = 0.16
            elif yin == 1:
                t14_rgb[y, x] = ash_ramp[4]
                t14_h[y, x] = 0.90
            elif yin == 2:
                t14_rgb[y, x] = ash_ramp[3] if (x + y // 4 * 5) % 9 != 0 else ash_ramp[2]
                t14_h[y, x] = 0.72
            else:
                t14_rgb[y, x] = ash_ramp[1]
                t14_h[y, x] = 0.36
    _put_block_slot(14, t14_rgb, t14_h, nrm_str=2.6, wrap_nrm=False)

    # Slot 15: Stairway Side Cheek (fitted polygonal stone masonry + chiseled sloped cap along y == x!)
    t15_rgb = t12_rgb.copy()
    t15_h = t12_h.copy()
    for y in range(S):
        for x in range(S):
            d_slope = y - x
            if 0 <= d_slope <= 1:
                t15_rgb[y, x] = ash_ramp[4] if d_slope == 0 else ash_ramp[3]
                t15_h[y, x] = 0.86
            elif d_slope == 2:
                t15_rgb[y, x] = ash_mortar
                t15_h[y, x] = 0.18
    _put_block_slot(15, t15_rgb, t15_h, nrm_str=2.7, wrap_nrm=False)

    out_dir = ASSETS / "tiles"
    out_dir.mkdir(parents=True, exist_ok=True)
    ga_img = Image.fromarray(g_alb_atlas, "RGBA")
    gn_img = Image.fromarray(g_nrm_atlas, "RGB")
    ba_img = Image.fromarray(b_alb_atlas, "RGB")
    bn_img = Image.fromarray(b_nrm_atlas, "RGB")
    ga_img.save(out_dir / "poly_ground_atlas_albedo.png")
    gn_img.save(out_dir / "poly_ground_atlas_normal.png")
    ba_img.save(out_dir / "poly_block_atlas_albedo.png")
    bn_img.save(out_dir / "poly_block_atlas_normal.png")

    # ------------------------------------------------------------------
    # 3. VISUAL QA BOARD: 16 Dual-Grid Tiles + Simulated Polygonal Courtyard + 16 3D Block Tiles
    # ------------------------------------------------------------------
    board = Image.new("RGBA", (1480, 920), (38, 40, 54, 255))
    dr = ImageDraw.Draw(board)
    dr.text((24, 14), "STRICT POLYGONAL WORLD CONNECTIVITY QA - 16-STATE DUAL-GRID GROUND + FITTED POLYGONAL 3D BLOCKS", fill=(235, 242, 255, 255))

    # Top-Left: All 16 Dual-Grid Ground States (0..15) + 4 interior variants over calm meadow green
    dr.text((24, 42), "16-STATE DUAL-GRID POLYGONAL GROUND TRANSITIONS (MASK = NW*8 + NE*4 + SE*2 + SW*1):", fill=(154, 238, 212, 255))
    for si in range(20):
        sc, sr = si % 4, si // 4
        crop = ga_img.crop((sc * SLOT + PAD, sr * SLOT + PAD, sc * SLOT + PAD + S, sr * SLOT + PAD + S)).resize((96, 96), Image.Resampling.NEAREST)
        x0 = 24 + (si % 5) * 116
        y0 = 68 + (si // 5) * 118
        dr.rectangle((x0, y0, x0 + 96, y0 + 96), fill=(60, 113, 79, 255), outline=(30, 48, 40, 255))
        board.alpha_composite(crop, (x0, y0))
        lbl = f"M{si:02d} ({si:04b})" if si < 16 else f"INT #{si - 14}"
        dr.text((x0 + 4, y0 + 98), lbl, fill=(214, 224, 240, 255))

    # Top-Right: Simulated 10x10 Dual-Grid Polygonal Plaza + Diagonal Bridge + Octagon Island (proving 0px seam error!)
    dr.text((640, 42), "SIMULATED DUAL-GRID LAYOUT (OCTAGONAL PLAZA + DIAGONAL BRIDGE + L-PATH - ZERO 90-DEG BOXES!):", fill=(255, 224, 142, 255))
    sim_grid = np.zeros((11, 11), dtype=np.int32)
    # 5x5 Sanctuary Octagon Plaza at top-left (cells 1..5, 1..5 omitting 4 extreme corners -> grand octagon!)
    for gz in range(1, 6):
        for gx in range(1, 6):
            if (gx in (1, 5)) and (gz in (1, 5)):
                continue
            sim_grid[gz, gx] = 1
    # Diagonal stepping bridge connecting plaza (5,5) to lower-right bastion (8,8)!
    for d in (5, 6, 7):
        sim_grid[d, d] = 1
    # L-shaped courtyard on bottom-right + standalone 1x1 diamond stone at (2, 8)
    for gz in range(7, 10):
        for gx in range(6, 10):
            if gz == 7 and gx >= 8:
                continue
            sim_grid[gz, gx] = 1
    sim_grid[8, 2] = 1

    sim_px = Image.new("RGBA", (10 * S, 10 * S), (60, 113, 79, 255))
    for iz in range(10):
        for ix in range(10):
            m_val = (int(sim_grid[iz, ix]) << 3) | (int(sim_grid[iz, ix + 1]) << 2) | (int(sim_grid[iz + 1, ix + 1]) << 1) | int(sim_grid[iz + 1, ix])
            if m_val == 0:
                continue
            slot_u = (19 if (ix == 2 and iz == 2) else (15 + ((ix * 7 + iz * 13) % 4))) if m_val == 15 else m_val
            sc, sr = slot_u % 4, slot_u // 4
            tile_im = ga_img.crop((sc * SLOT + PAD, sr * SLOT + PAD, sc * SLOT + PAD + S, sr * SLOT + PAD + S))
            sim_px.alpha_composite(tile_im, (ix * S, iz * S))
    sim_big = sim_px.resize((480, 480), Image.Resampling.NEAREST)
    dr.rectangle((640, 68, 1120, 548), outline=(120, 146, 134, 255))
    board.alpha_composite(sim_big, (640, 68))

    # Bottom: All 16 3D Polygonal Block Atlas Slots (CLIFF_GRASS 0..7 + STONE_ASHLAR 8..15)
    dr.text((24, 576), "3D POLYGONAL BLOCK ATLAS (ROW 1: CLIFF_GRASS | ROW 2: FITTED POLYGONAL SANCTUARY MASONRY):", fill=(154, 212, 255, 255))
    blk_labels = [
        "0:TURF CAP", "1:45° RIM", "2:CLIFF TOP", "3:CLIFF MID", "4:CLIFF BASE", "5:45° QUOIN", "6:HILL RAMP", "7:CHEEK",
        "8:POLY CAP", "9:45° COPE", "10:MASON TOP", "11:MASON MID", "12:PLINTH", "13:45° QUOIN", "14:45° STAIR", "15:CHEEK",
    ]
    for bi in range(16):
        sc, sr = bi % 4, bi // 4
        crop = ba_img.crop((sc * SLOT + PAD, sr * SLOT + PAD, sc * SLOT + PAD + S, sr * SLOT + PAD + S)).resize((112, 112), Image.Resampling.NEAREST)
        x0 = 24 + (bi % 8) * 144
        y0 = 604 + (bi // 8) * 150
        dr.rectangle((x0, y0, x0 + 112, y0 + 112), outline=(88, 94, 118, 255))
        board.alpha_composite(crop.convert("RGBA"), (x0, y0))
        dr.text((x0 + 6, y0 + 116), blk_labels[bi], fill=(214, 224, 240, 255))

    # Right side normal previews
    dr.text((1160, 576), "3D NORMAL PREVIEWS:", fill=(192, 182, 255, 255))
    for ni, (nlbl, src_n, s_idx) in enumerate((
        ("DUAL CURB", gn_img, 8), ("DUAL BRIDGE", gn_img, 10),
        ("CLIFF WALL", bn_img, 2), ("POLY MASON", bn_img, 10),
    )):
        sc, sr = s_idx % 4, s_idx // 4
        nc = src_n.crop((sc * SLOT + PAD, sr * SLOT + PAD, sc * SLOT + PAD + S, sr * SLOT + PAD + S)).resize((112, 112), Image.Resampling.NEAREST)
        x0 = 1160 + (ni % 2) * 144
        y0 = 604 + (ni // 2) * 150
        board.alpha_composite(nc.convert("RGBA"), (x0, y0))
        dr.text((x0 + 8, y0 + 116), nlbl, fill=(214, 224, 240, 255))

    EXPORTS.mkdir(parents=True, exist_ok=True)
    board.save(EXPORTS / "turnaround_polygonal_world_rules.png")
    return {
        "ground": {"albedo": ga_img, "normal": gn_img},
        "block": {"albedo": ba_img, "normal": bn_img},
    }


def bake_pixel_cloud_atlas() -> None:
    """Bake a 256x256 (4 x 256x64) True 2D3D Volumetric Pixel-Art Cloud Atlas (Albedo RGBA + 3D Normal RGB)
    plus exports/turnaround_clouds_2d3d.png visual QA board."""
    W, H_ROW, N_ROWS = 256, 64, 4
    atlas_alb = np.zeros((H_ROW * N_ROWS, W, 4), dtype=np.uint8)
    atlas_nrm = np.zeros((H_ROW * N_ROWS, W, 3), dtype=np.uint8)
    atlas_nrm[:, :, 0] = 128
    atlas_nrm[:, :, 1] = 128
    atlas_nrm[:, :, 2] = 255

    # Neutral-luminous 6-tone hue-shifted cloud value ramp (tinted live by sky preset + 3D sun normal!)
    cl_ramp = np.array(
        make_6tone_ramp("#8d9ec7", "#aebfe3", "#cad8f4", "#e4edff", "#f5f9ff", "#ffffff"),
        dtype=np.uint8,
    )

    bayer4 = np.array(
        [
            [0, 8, 2, 10],
            [12, 4, 14, 6],
            [3, 11, 1, 9],
            [15, 7, 13, 5],
        ],
        dtype=np.float32,
    ) / 16.0 - 0.5

    yy, xx = np.mgrid[0:H_ROW, 0:W].astype(np.float32)
    # 2x2 pixel-clustered Bayer matrix so transitions form crisp HD-2D pixel clusters (no TV-static speckle!)
    bayer_grid = bayer4[(yy.astype(np.int32) // 2) % 4, (xx.astype(np.int32) // 2) % 4]

    # Key light from upper-left-front for intrinsic baked cauliflower volume
    kl = np.array([-0.26, 0.82, 0.51], dtype=np.float32)
    kl = kl / float(np.linalg.norm(kl))

    def _add_crown_bumps(
        puffs: list[tuple[float, float, float, float, float, float]],
        anchors: list[tuple[float, float, float, float, float]],
        seed: int,
    ) -> None:
        """Scatter deterministic cauliflower crown micro-puffs around primary cloud domes."""
        rng = random.Random(seed)
        for ax, ay, az, arx, ary in anchors:
            n_bumps = 4 if arx >= 18.0 else 3
            for bi in range(n_bumps):
                t = -0.78 + 1.56 * (bi / max(1, n_bumps - 1)) + rng.uniform(-0.14, 0.14)
                ang = -math.pi * 0.5 + t * 0.92
                bx = ax + math.cos(ang) * arx * rng.uniform(0.68, 0.90)
                by = ay + math.sin(ang) * ary * rng.uniform(0.66, 0.88)
                brx = rng.uniform(6.2, 10.8)
                bry = brx * rng.uniform(0.76, 0.94)
                bz = az + rng.uniform(-2.5, 4.5)
                puffs.append((bx, by, bz, brx, bry, brx * 0.88))

    # 4 Distinct Terraria / Ghibli Pixel-Art Cloud Archetypes (cx, cy, cz, rx, ry, rz)
    # Row 0: Grand Towering Cumulus Crown (y_base = 47.0)
    r0_puffs: list[tuple[float, float, float, float, float, float]] = [
        # Core back & main towering domes
        (118.0, 24.5, 0.0, 26.0, 17.5, 22.0),
        (91.0, 31.0, -1.5, 22.0, 15.0, 19.0),
        (147.0, 29.5, -1.0, 23.0, 15.5, 20.0),
        (68.0, 38.0, -2.5, 19.0, 12.5, 16.0),
        (173.0, 36.5, -2.0, 20.0, 13.0, 16.5),
        (48.0, 43.0, -3.5, 16.5, 9.5, 13.0),
        (196.0, 42.0, -3.0, 17.5, 10.0, 13.5),
        (32.0, 45.5, -4.5, 13.5, 6.8, 10.0),
        (214.0, 45.0, -4.0, 14.5, 7.0, 10.5),
        # Sculpted foreground inner-belly billows (cz > 0 creates crisp inner shadow crescents!)
        (106.0, 35.5, 9.5, 18.0, 12.5, 15.0),
        (134.0, 36.5, 8.5, 19.0, 12.5, 15.5),
        (81.0, 41.0, 6.5, 15.5, 9.8, 12.5),
        (160.0, 40.5, 7.0, 16.5, 10.0, 13.0),
        (119.0, 29.0, 11.5, 14.5, 10.5, 13.0),
    ]
    _add_crown_bumps(
        r0_puffs,
        [(118.0, 24.5, 2.0, 24.0, 16.5), (91.0, 31.0, 1.0, 20.0, 13.5), (147.0, 29.5, 1.0, 21.0, 14.0), (68.0, 38.0, 0.0, 16.0, 11.0), (173.0, 36.5, 0.0, 17.0, 11.5)],
        seed=7101,
    )

    # Row 1: Wide Multi-Turret Horizon Stratocumulus Bank (y_base = 49.0)
    r1_puffs: list[tuple[float, float, float, float, float, float]] = [
        # Twin billowing turrets + connecting saddle
        (84.0, 26.5, 0.0, 24.0, 16.0, 20.0),
        (162.0, 28.0, -0.5, 23.0, 15.5, 19.5),
        (123.0, 34.5, -1.5, 26.0, 13.5, 18.0),
        (56.0, 35.5, -2.0, 21.0, 12.5, 16.0),
        (190.0, 36.5, -2.0, 21.5, 12.5, 16.0),
        (36.0, 43.5, -3.5, 18.0, 8.5, 12.0),
        (214.0, 43.0, -3.5, 18.5, 8.8, 12.5),
        (21.0, 46.5, -4.5, 11.0, 5.5, 8.5),
        (231.0, 46.5, -4.5, 11.5, 5.5, 8.5),
        # Foreground stepped terrace lobes
        (74.0, 38.0, 8.5, 18.0, 11.5, 14.5),
        (104.0, 40.5, 7.5, 18.5, 10.5, 14.0),
        (144.0, 40.0, 8.0, 19.0, 11.0, 14.5),
        (174.0, 39.0, 8.5, 17.5, 11.0, 14.0),
        (88.0, 30.5, 10.0, 13.0, 9.5, 12.0),
        (158.0, 32.0, 9.5, 13.5, 9.5, 12.0),
    ]
    _add_crown_bumps(
        r1_puffs,
        [(84.0, 26.5, 2.0, 22.0, 15.0), (162.0, 28.0, 1.5, 21.5, 14.5), (123.0, 34.5, 1.0, 22.0, 12.0), (56.0, 35.5, 0.0, 18.0, 11.0), (190.0, 36.5, 0.0, 18.0, 11.0)],
        seed=7202,
    )

    # Row 2: Breezy Twin-Puff Drift Cumulus + Detached Floating Cloudlet (y_base = 46.0)
    r2_puffs: list[tuple[float, float, float, float, float, float]] = [
        # Main bouncy drift puff (left-center)
        (96.0, 26.5, 0.0, 24.0, 16.5, 20.5),
        (69.0, 34.0, -1.5, 19.5, 13.0, 16.5),
        (124.0, 32.5, -1.0, 20.0, 13.5, 17.0),
        (46.0, 40.5, -3.0, 16.5, 9.2, 12.5),
        (148.0, 37.5, -2.0, 17.5, 10.5, 13.5),
        (29.0, 43.5, -4.0, 12.0, 6.2, 9.0),
        (166.0, 42.5, -3.5, 12.5, 6.8, 9.5),
        # Foreground billows on main puff
        (86.0, 36.5, 8.5, 17.5, 11.2, 14.0),
        (114.0, 38.0, 8.0, 16.5, 10.5, 13.5),
        (98.0, 29.5, 10.5, 13.0, 9.5, 12.0),
        # Detached floating companion mini-cloudlet on the right!
        (206.0, 37.5, 0.0, 16.5, 9.8, 13.5),
        (192.0, 41.5, -1.5, 12.0, 6.8, 9.5),
        (221.0, 41.0, -1.5, 12.5, 7.0, 10.0),
        (205.0, 40.5, 6.0, 11.0, 6.8, 9.0),
    ]
    _add_crown_bumps(
        r2_puffs,
        [(96.0, 26.5, 2.0, 22.0, 15.0), (69.0, 34.0, 1.0, 17.5, 11.5), (124.0, 32.5, 1.0, 18.0, 12.0), (206.0, 37.5, 1.0, 14.5, 8.5)],
        seed=7303,
    )

    # Row 3: Sweeping High-Altitude Cirrocumulus / Trade-Wind Streamer (y_base = 44.0)
    r3_puffs: list[tuple[float, float, float, float, float, float]] = [
        (72.0, 32.5, 0.0, 21.0, 11.2, 15.0),
        (102.0, 29.5, 1.0, 22.0, 12.2, 16.0),
        (132.0, 33.5, 0.0, 20.0, 9.6, 14.0),
        (160.0, 36.0, -1.0, 18.0, 7.2, 12.0),
        (184.0, 38.0, -2.0, 15.0, 5.2, 9.5),
        (44.0, 37.5, -2.0, 16.5, 6.8, 11.0),
        (24.0, 40.0, -3.0, 11.5, 4.2, 7.5),
        # Swept foreground ridges
        (86.0, 37.0, 7.5, 17.0, 7.6, 11.5),
        (116.0, 37.8, 7.0, 16.5, 7.0, 11.0),
        # Delicate detached trailing wind-wisp on the far right!
        (220.0, 37.5, 0.0, 14.5, 4.6, 8.0),
        (232.0, 39.0, -1.0, 9.5, 3.4, 6.0),
    ]
    _add_crown_bumps(
        r3_puffs,
        [(102.0, 29.5, 2.0, 19.0, 11.0), (72.0, 32.5, 1.0, 17.5, 9.5), (132.0, 33.5, 1.0, 16.5, 8.5)],
        seed=7404,
    )

    row_specs = [
        ("CUMULUS CROWN", r0_puffs, 47.0, 118.0, 34.0, 96.0, 24.0),
        ("HORIZON BANK", r1_puffs, 49.0, 124.0, 36.0, 106.0, 23.0),
        ("DRIFT + PUFF", r2_puffs, 46.0, 110.0, 35.0, 95.0, 22.0),
        ("WIND STREAMER", r3_puffs, 44.0, 118.0, 35.0, 102.0, 18.0),
    ]

    for row_idx, (_label, puffs, y_base, mcx, mcy, mrx, mry) in enumerate(row_specs):
        z_max = np.full((H_ROW, W), -1e6, dtype=np.float32)
        z_sec = np.full((H_ROW, W), -1e6, dtype=np.float32)
        nx_top = np.zeros((H_ROW, W), dtype=np.float32)
        ny_top = np.zeros((H_ROW, W), dtype=np.float32)
        nz_top = np.ones((H_ROW, W), dtype=np.float32)
        thickness = np.zeros((H_ROW, W), dtype=np.float32)

        for cx, cy, cz, rx, ry, rz in puffs:
            dx = (xx - cx) / rx
            dy = (yy - cy) / ry
            r2 = dx * dx + dy * dy
            inside = r2 < 1.0
            if not np.any(inside):
                continue
            s = np.zeros((H_ROW, W), dtype=np.float32)
            s[inside] = np.sqrt(1.0 - r2[inside])
            z_surf = np.full((H_ROW, W), -1e6, dtype=np.float32)
            z_surf[inside] = cz + rz * s[inside]
            thickness[inside] += 2.0 * rz * s[inside]

            # Update frontmost (z_max) and second-frontmost (z_sec) overlapping puff depths
            beat_top = inside & (z_surf > z_max)
            beat_sec = inside & (~beat_top) & (z_surf > z_sec)

            z_sec[beat_top] = np.maximum(z_sec[beat_top], z_max[beat_top])
            z_max[beat_top] = z_surf[beat_top]
            z_sec[beat_sec] = z_surf[beat_sec]

            if np.any(beat_top):
                pnx = dx[beat_top] / rx
                pny = -dy[beat_top] / ry  # +Y normal points UP toward sky zenith!
                pnz = s[beat_top] / rz
                plen = np.sqrt(pnx * pnx + pny * pny + pnz * pnz) + 1e-6
                nx_top[beat_top] = pnx / plen
                ny_top[beat_top] = pny / plen
                nz_top[beat_top] = pnz / plen

        # Soft horizontal atmospheric condensation base + delicate scalloped under-skirt
        scallop = (
            np.sin(xx * 0.14 + row_idx * 1.9) * 1.4
            + np.cos(xx * 0.31 - row_idx * 2.4) * 0.8
        )
        below = np.maximum(0.0, yy - (y_base - 2.0) + scallop * 0.55)
        eff_thick = thickness - np.power(below, 1.65) * 2.35

        # Subtle wind-swept pixel wisp tendrils trailing from lower flanks
        flank_y = np.abs(yy - (y_base - 3.5))
        wisp_env = np.clip(1.0 - flank_y / 4.2, 0.0, 1.0) * np.clip(1.0 - np.abs(xx - mcx) / (mrx + 18.0), 0.0, 1.0)
        wisp_wave = 0.5 + 0.5 * np.sin(xx * 0.22 + row_idx * 3.1) * np.cos(yy * 0.55 + row_idx)
        eff_thick = np.where((thickness > 1.2) & (eff_thick < 5.5), eff_thick + wisp_env * wisp_wave * 3.2, eff_thick)

        # Strict >= 6px transparent margin around all 4 edges of each 256x64 cell!
        margin_mask = (xx >= 8.0) & (xx <= W - 9.0) & (yy >= 6.0) & (yy <= H_ROW - 7.0)
        eff_thick = np.where(margin_mask, eff_thick, 0.0)

        # Quantized pixel-art alpha steps (100% solid cauliflower body, crisp Bayer-stepped wispy base/flanks)
        thick_dith = eff_thick + bayer_grid * 3.8
        alpha = np.zeros((H_ROW, W), dtype=np.uint8)
        alpha[thick_dith > 1.8] = 96
        alpha[thick_dith > 3.4] = 152
        alpha[thick_dith > 5.2] = 212
        alpha[thick_dith > 7.4] = 255
        # Keep crisp solid upper crowns (above condensation line) 100% opaque where puff hits
        upper_solid = margin_mask & (yy < y_base - 4.0) & (eff_thick > 3.0)
        alpha[upper_solid] = 255
        vis = alpha > 0

        # Sculptural 3D inner-billow crease AO (ONLY where foreground puff overlaps a background puff!)
        lobe_rim = 1.0 - np.clip(nz_top, 0.0, 1.0)
        has_behind = z_sec > -1e5
        gap = np.clip(z_max - z_sec, 0.0, 16.0)
        crease_ao = np.where(
            has_behind,
            np.clip((1.0 - gap / 13.5) * np.power(lobe_rim, 0.95) * (0.65 + 0.35 * np.clip(-ny_top * 0.5 + 0.5, 0.0, 1.0)), 0.0, 1.0) * 0.54,
            0.0,
        )

        # Macro cloud-dome normal blended 20% with 80% per-lobe 3D puff normal
        mnx = np.clip((xx - mcx) / mrx, -0.95, 0.95)
        mny = np.clip(-(yy - mcy) / mry, -0.95, 0.95)
        mnz = np.sqrt(np.clip(1.0 - 0.55 * (mnx * mnx + mny * mny), 0.15, 1.0))
        bnx = nx_top * 0.80 + mnx * 0.20
        bny = ny_top * 0.80 + mny * 0.20
        bnz = nz_top * 0.80 + mnz * 0.20
        blen = np.sqrt(bnx * bnx + bny * bny + bnz * bnz) + 1e-6
        bnx /= blen
        bny /= blen
        bnz /= blen

        # Rich 6-tone Ghibli/Terraria pixel cloud sculpting:
        # Pure specular white strictly on upper-sunlit puff crests; soft mid-tone billows & curved underside shadows!
        ndl_raw = np.clip(bnx * kl[0] + bny * kl[1] + bnz * kl[2], -0.6, 1.0)
        ndl = np.power(np.clip(ndl_raw * 0.55 + 0.45, 0.0, 1.0), 1.35)
        h_grad = np.clip((y_base - yy) / 34.0, 0.0, 1.0)
        belly_sh = np.power(np.clip((yy - (y_base - 16.5)) / 18.0, 0.0, 1.0), 1.45) * 0.44
        val = (
            ndl * 0.56
            + h_grad * 0.36
            + 0.08
            - crease_ao
            - belly_sh
        )
        # Keep crisp bright sunlit upper rim along sky-facing outer crowns
        crown_rim = (~has_behind) & (bny > 0.24) & (eff_thick < 14.0)
        val = np.where(crown_rim, np.maximum(val, 0.84), val)
        val = np.clip(val + bayer_grid * 0.062, 0.0, 0.999)

        tone_idx = np.clip((val * 6.0).astype(np.int32), 0, 5)
        row_alb = np.zeros((H_ROW, W, 4), dtype=np.uint8)
        row_alb[vis, :3] = cl_ramp[tone_idx[vis]]
        row_alb[:, :, 3] = alpha

        row_nrm = np.zeros((H_ROW, W, 3), dtype=np.uint8)
        row_nrm[:, :, 0] = 128
        row_nrm[:, :, 1] = 128
        row_nrm[:, :, 2] = 255
        row_nrm[vis, 0] = np.clip((bnx[vis] * 0.5 + 0.5) * 255.0, 0.0, 255.0).astype(np.uint8)
        row_nrm[vis, 1] = np.clip((bny[vis] * 0.5 + 0.5) * 255.0, 0.0, 255.0).astype(np.uint8)
        row_nrm[vis, 2] = np.clip((bnz[vis] * 0.5 + 0.5) * 255.0, 0.0, 255.0).astype(np.uint8)

        y0 = row_idx * H_ROW
        atlas_alb[y0 : y0 + H_ROW, :, :] = row_alb
        atlas_nrm[y0 : y0 + H_ROW, :, :] = row_nrm

    tiles_dir = ASSETS / "tiles"
    tiles_dir.mkdir(parents=True, exist_ok=True)
    Image.fromarray(atlas_alb, "RGBA").save(tiles_dir / "cloud_puff_albedo.png")
    Image.fromarray(atlas_nrm, "RGB").save(tiles_dir / "cloud_puff_normal.png")

    # Export Visual QA Turnaround Board (exports/turnaround_clouds_2d3d.png) at 2x nearest across 4 sky moods!
    EXPORTS.mkdir(parents=True, exist_ok=True)
    scale = 2
    cell_w, cell_h = W * scale, H_ROW * scale
    pad_x, pad_y, hdr_h = 20, 18, 42
    cols = [
        ("MORNING CERULEAN", (48, 126, 212), ("#7da3d6", "#cde0fa", "#f3f8ff", "#ffffff")),
        ("GOLDEN SUNSET", (98, 52, 102), ("#5c3563", "#b86b8e", "#f5a99c", "#fff2d0")),
        ("ASTRAL NIGHT", (16, 28, 62), ("#192748", "#486a9e", "#8fc0f0", "#c8e6ff")),
        ("3D NORMAL MAP", (34, 36, 52), None),
    ]
    bw = pad_x + len(cols) * (cell_w + pad_x)
    bh = hdr_h + N_ROWS * (cell_h + pad_y) + pad_y
    board = Image.new("RGBA", (bw, bh), (24, 26, 40, 255))
    dr = ImageDraw.Draw(board)

    for ci, (cname, bg_rgb, ramp_hex) in enumerate(cols):
        cx0 = pad_x + ci * (cell_w + pad_x)
        dr.text((cx0 + 8, 14), cname, fill=(235, 242, 255, 255))
        for ri in range(N_ROWS):
            cy0 = hdr_h + ri * (cell_h + pad_y)
            y0 = ri * H_ROW
            panel = Image.new("RGBA", (cell_w, cell_h), (*bg_rgb, 255))
            if ramp_hex is None:
                sub_n = atlas_nrm[y0 : y0 + H_ROW, :, :]
                sub_a = atlas_alb[y0 : y0 + H_ROW, :, 3:4]
                rgba_n = np.concatenate([sub_n, sub_a], axis=2)
                spr = Image.fromarray(rgba_n, "RGBA").resize((cell_w, cell_h), Image.Resampling.NEAREST)
            else:
                sub = atlas_alb[y0 : y0 + H_ROW, :, :].astype(np.float32)
                lum = (sub[:, :, 0] * 0.299 + sub[:, :, 1] * 0.587 + sub[:, :, 2] * 0.114) / 255.0
                sv = np.clip((lum - 0.60) / 0.40, 0.0, 0.999)
                q = np.clip((sv * 4.0).astype(np.int32), 0, 3)
                pal = np.array([hex_rgb(hx) for hx in ramp_hex], dtype=np.uint8)
                tinted = np.zeros((H_ROW, W, 4), dtype=np.uint8)
                tinted[:, :, :3] = pal[q]
                tinted[:, :, 3] = atlas_alb[y0 : y0 + H_ROW, :, 3]
                spr = Image.fromarray(tinted, "RGBA").resize((cell_w, cell_h), Image.Resampling.NEAREST)
            panel.alpha_composite(spr, (0, 0))
            board.alpha_composite(panel, (cx0, cy0))
            if ci == 0:
                dr.text((cx0 + 6, cy0 + 4), f"R{ri}: {row_specs[ri][0]}", fill=(255, 255, 255, 235))

    board.save(EXPORTS / "turnaround_clouds_2d3d.png")
    print(f"[Terraria3D] Baked 4-variant 256x256 HD-2D Pixel Cloud Atlas + exports/turnaround_clouds_2d3d.png!")


def bake_object_and_vfx_pixel_textures() -> None:
    """Bake crisp FILTER_NEAREST pixel-PBR surfaces for 3D objects (crystals, metals, forge embers, clouds) & skill VFX."""
    S = 64

    # 1. Neutral-Bright Faceted Pixel Crystal Lattice (tintable to Cyan/Crimson/Amber/Gold without bleaching!)
    alb = np.zeros((S, S, 3), dtype=np.uint8)
    hgt = np.zeros((S, S), dtype=np.float32)
    cr = make_6tone_ramp("#4d5975", "#7686a8", "#9eb0d4", "#c5d6f2", "#e8f2ff", "#ffffff")
    rng = random.Random(307)
    pts = [((gx + 0.5 + rng.uniform(-0.32, 0.32)) * 16.0, (gy + 0.5 + rng.uniform(-0.32, 0.32)) * 16.0, rng.randint(1, 3)) for gy in range(4) for gx in range(4)]
    for y in range(S):
        for x in range(S):
            d1 = d2 = 1e9
            bt = 2
            for px, py, tone in pts:
                dx = min(abs(x - px), S - abs(x - px))
                dy = min(abs(y - py), S - abs(y - py))
                d = math.hypot(dx, dy)
                if d < d1:
                    d2, d1, bt = d1, d, tone
                elif d < d2:
                    d2 = d
            edge = d2 - d1
            if edge < 1.1:
                alb[y, x] = cr[0]
                hgt[y, x] = 0.22
            elif edge < 2.2 and (x + y) % 2 == 0:
                alb[y, x] = cr[5]
                hgt[y, x] = 0.94
            else:
                diag_sh = 1 if ((x // 2 + y // 2) % 7 == 0) else 0
                idx = min(4, bt + diag_sh)
                alb[y, x] = cr[idx]
                hgt[y, x] = 0.56 + idx * 0.08
    _save_surface("crystal_facet", alb, hgt, 2.8)

    # 2. Fine-Scale 8x8 Forged Hammered Metal & Rivet Plates (crisp at 32 texels/m on Anvils, Brackets, Grates & Brazier Rims!)
    alb = np.zeros((S, S, 3), dtype=np.uint8)
    hgt = np.zeros((S, S), dtype=np.float32)
    mr = make_6tone_ramp("#303647", "#505970", "#7985a1", "#a9b6d1", "#d7e2f5", "#ffffff")
    for y in range(S):
        row, yin = y // 8, y % 8
        for x in range(S):
            col_i, xin = x // 8, x % 8
            if yin == 0 or xin == 0:
                alb[y, x] = mr[0]
                hgt[y, x] = 0.18
            elif yin == 1 or xin == 1:
                alb[y, x] = mr[4] if (xin + yin) % 3 != 0 else mr[3]
                hgt[y, x] = 0.86
            elif yin == 7 or xin == 7:
                alb[y, x] = mr[1]
                hgt[y, x] = 0.34
            elif (xin in (2, 5) and yin in (2, 5) and ((row + col_i) % 2 == 0)):
                alb[y, x] = mr[5] if (xin == 2 and yin == 2) else mr[0]
                hgt[y, x] = 0.94 if (xin == 2 and yin == 2) else 0.28
            else:
                v = _h(x, y, 409)
                diag = ((x + y) % 6 == 0)
                alb[y, x] = mr[3 if (v > 0.58 or diag) else 2]
                hgt[y, x] = 0.64 + (v - 0.5) * 0.10
    _save_surface("metal_trim", alb, hgt, 2.4)

    # 3. Selective-Glow Pixel Charcoal & Magma Forge Embers (Albedo + Normal + Selective Emissive -> ZERO white rectangle blowout!)
    alb = np.zeros((S, S, 3), dtype=np.uint8)
    emi = np.zeros((S, S, 3), dtype=np.uint8)
    hgt = np.zeros((S, S), dtype=np.float32)
    coal_r = make_6tone_ramp("#181016", "#2c1820", "#4a2224", "#8f2c1a", "#eb6a1c", "#ffd666")
    rng_c = random.Random(523)
    c_pts = [((gx + 0.5 + rng_c.uniform(-0.32, 0.32)) * 10.66, (gy + 0.5 + rng_c.uniform(-0.32, 0.32)) * 10.66) for gy in range(6) for gx in range(6)]
    for y in range(S):
        for x in range(S):
            d1 = d2 = 1e9
            for px, py in c_pts:
                dx = min(abs(x - px), S - abs(x - px))
                dy = min(abs(y - py), S - abs(y - py))
                d = math.hypot(dx, dy)
                if d < d1:
                    d2, d1 = d1, d
                elif d < d2:
                    d2 = d
            gap = d2 - d1
            n = _h(x, y, 521)
            if gap < 1.15:
                # Molten glowing magma fissure between dark charcoal chunks (selective HDR emissive!)
                alb[y, x] = coal_r[5] if (gap < 0.55 and n > 0.35) else coal_r[4]
                emi[y, x] = (255, 206, 92) if (gap < 0.55 and n > 0.35) else (238, 108, 28)
                hgt[y, x] = 0.16
            elif gap < 2.05:
                # Warm heated ember rim around charcoal edge
                alb[y, x] = coal_r[3]
                emi[y, x] = (128, 34, 12)
                hgt[y, x] = 0.42
            else:
                # Crisp dark volcanic charcoal chunk (ZERO emission so coals stay tactile & readable!)
                alb[y, x] = coal_r[2] if n > 0.72 else (coal_r[1] if n > 0.28 else coal_r[0])
                emi[y, x] = (0, 0, 0)
                hgt[y, x] = 0.78 + min(0.16, gap * 0.03)
    _save_surface("forge_ember", alb, hgt, 2.8)
    Image.fromarray(emi, "RGB").save(ASSETS / "tiles" / "forge_ember_emissive.png")

    # 3b. Dedicated 6-Tone Rising Pixel Flame Texture + Selective Inner Core Emissive (for Torch Brazier & Furnace Flames!)
    alb = np.zeros((S, S, 3), dtype=np.uint8)
    emi = np.zeros((S, S, 3), dtype=np.uint8)
    hgt = np.zeros((S, S), dtype=np.float32)
    fl_r = make_6tone_ramp("#7a1b10", "#b83216", "#e85c1a", "#ff9824", "#ffd24d", "#fff5ad")
    for y in range(S):
        vy = 1.0 - (y / float(S - 1))  # 0 at base, 1 at tip
        for x in range(S):
            lick = 0.5 + 0.5 * math.sin(x * 0.38 + math.sin(y * 0.18) * 2.2) * math.cos(y * 0.16 - x * 0.12)
            heat = (1.0 - vy * 0.68) + (lick - 0.5) * 0.46 + (_h(x // 2, y // 2, 577) - 0.5) * 0.18
            if heat > 0.88:
                alb[y, x] = fl_r[5]
                emi[y, x] = (245, 224, 128)
                hgt[y, x] = 0.92
            elif heat > 0.72:
                alb[y, x] = fl_r[4]
                emi[y, x] = (210, 126, 36)
                hgt[y, x] = 0.78
            elif heat > 0.54:
                alb[y, x] = fl_r[3]
                emi[y, x] = (128, 48, 12)
                hgt[y, x] = 0.64
            elif heat > 0.36:
                alb[y, x] = fl_r[2]
                emi[y, x] = (42, 12, 4)
                hgt[y, x] = 0.50
            elif heat > 0.20:
                alb[y, x] = fl_r[1]
                emi[y, x] = (0, 0, 0)
                hgt[y, x] = 0.36
            else:
                alb[y, x] = fl_r[0]
                emi[y, x] = (0, 0, 0)
                hgt[y, x] = 0.24
    _save_surface("flame_pixel", alb, hgt, 1.8)
    Image.fromarray(emi, "RGB").save(ASSETS / "tiles" / "flame_pixel_emissive.png")

    # 4. 4-Variant Volumetric 256x256 HD-2D Pixel-Art Cloud Atlas (RGBA Albedo + 3D Normal Map!)
    bake_pixel_cloud_atlas()

    # 5. Master Craftsman 64x64 Aether Blueprint & Parchment Scroll (RGBA Albedo + 3D Normal Map for Workbench Tabletop!)
    BP_S = 64
    bp = np.zeros((BP_S, BP_S, 4), dtype=np.uint8)
    bp_h = np.full((BP_S, BP_S), 0.20, dtype=np.float32)
    parch_dk = hex_rgb("#8c6b42")
    parch_mid = hex_rgb("#c9a56e")
    parch_hi = hex_rgb("#ebd39e")
    brass_dk = hex_rgb("#8c5e1a")
    brass_hi = hex_rgb("#f7d05c")
    ink_b = hex_rgb("#132440")
    blue_dk = hex_rgb("#1a3966")
    blue_bg = hex_rgb("#224c85")
    blue_grid = hex_rgb("#2f68ad")
    chalk_dim = hex_rgb("#8dd6f5")
    chalk = hex_rgb("#e6fbff")
    wax_dk = hex_rgb("#8c1b2c")
    wax_hi = hex_rgb("#e84654")
    for y in range(BP_S):
        for x in range(BP_S):
            if y < 2 or y >= BP_S - 2:
                continue
            # Left & right rolled parchment tubes with brass dowel end-caps!
            if x <= 6 or x >= BP_S - 7:
                if y in (2, 3, BP_S - 4, BP_S - 3):
                    bp[y, x] = (*(brass_hi if x in (2, 3, BP_S - 4, BP_S - 3) else brass_dk), 255)
                    bp_h[y, x] = 0.94
                else:
                    lx = x if x <= 6 else (BP_S - 1 - x)
                    c_p = parch_hi if lx in (2, 3) else (parch_mid if lx in (1, 4, 5) else parch_dk)
                    bp[y, x] = (*c_p, 255)
                    bp_h[y, x] = 0.88 - abs(lx - 3.0) * 0.10
            elif x in (7, BP_S - 8) or y in (3, BP_S - 4):
                bp[y, x] = (*ink_b, 255)
                bp_h[y, x] = 0.32
            elif 3 < y < BP_S - 4:
                is_g = ((x - 8) % 6 == 0) or ((y - 4) % 6 == 0)
                is_edge = (x == 8 or x == BP_S - 9 or y == 4 or y == BP_S - 5)
                col_v = blue_dk if is_edge else (blue_grid if is_g else blue_bg)
                bp[y, x] = (*col_v, 255)
                bp_h[y, x] = 0.54 if is_g else 0.50
    # Crisp pixel sword schematic (center-right)
    for i in range(24):
        bp[46 - i, 24 + i] = (*chalk, 255)
        bp[45 - i, 24 + i] = (*chalk, 255)
        bp[47 - i, 25 + i] = (*chalk_dim, 255)
    for k in range(-5, 6):
        bp[38 + k, 31 + k] = (*chalk, 255)
    # Crisp octagonal polygonal masonry block schematic (top-left)
    for y in range(11, 29):
        for x in range(13, 31):
            dx, dy = abs(x - 21.5), abs(y - 19.5)
            od = max(dx, dy, (dx + dy) * 0.7071)
            if 7.0 <= od <= 8.2:
                bp[y, x] = (*chalk, 255)
            elif 3.4 <= od <= 4.3:
                bp[y, x] = (*chalk_dim, 255)
    # Dimension ticks & crimson-gold wax seal in bottom-right corner
    for x in range(13, 29, 2):
        bp[52, x] = (*chalk_dim, 255)
    for y in range(44, 54):
        for x in range(44, 54):
            d_w = math.hypot(x - 48.5, y - 48.5)
            if d_w <= 4.1:
                bp[y, x] = (*(brass_hi if d_w <= 1.6 else (wax_hi if d_w <= 3.0 else wax_dk)), 255)
                bp_h[y, x] = 0.84 if d_w <= 2.5 else 0.68
    Image.fromarray(bp, "RGBA").save(ASSETS / "tiles" / "blueprint_scroll_albedo.png")
    Image.fromarray(height_to_normal(bp_h, strength=2.2, wrap=False), "RGB").save(ASSETS / "tiles" / "blueprint_scroll_normal.png")

    # 6. Stepped Octagonal Pixel Contact Shadow (zero blurry gradient!)
    sh = np.zeros((32, 32, 4), dtype=np.uint8)
    for y in range(32):
        for x in range(32):
            dx = abs(x - 15.5) / 13.5
            dy = abs(y - 15.5) / 10.5
            oct_d = max(dx, dy, (dx + dy) * 0.72)
            if oct_d <= 0.62:
                sh[y, x] = (14, 10, 22, 148)
            elif oct_d <= 0.94:
                if (x + y) % 2 == 0 or oct_d <= 0.80:
                    sh[y, x] = (18, 13, 28, 84)
    Image.fromarray(sh, "RGBA").save(ASSETS / "tiles" / "contact_shadow.png")

    # 7. Dedicated Pixel Low-Poly Skill VFX Textures (assets/vfx/*.png)
    vfx_dir = ASSETS / "vfx"
    vfx_dir.mkdir(parents=True, exist_ok=True)

    # 7a. Boss Hazard Dash Lane (64x64 tileable pixel rails + stepped >>> chevrons!)
    lane = np.zeros((64, 64, 4), dtype=np.uint8)
    c_ink = (36, 6, 14, 235)
    c_rail = (255, 76, 98, 250)
    c_rail_hi = (255, 220, 140, 255)
    c_chev = (255, 92, 104, 245)
    c_chev_hi = (255, 236, 168, 255)
    c_fill = (168, 18, 42, 128)
    for y in range(64):
        for x in range(64):
            if x < 2 or x >= 62:
                continue
            elif x in (2, 61):
                lane[y, x] = c_ink
            elif x in (3, 4, 59, 60):
                lane[y, x] = c_rail_hi if ((y // 4) % 2 == 0) else c_rail
            elif x in (5, 58):
                lane[y, x] = c_ink
            else:
                # Repeating stepped pixel chevrons pointing toward +V (y decreasing or increasing)
                dx = abs(x - 31.5)
                cy = (y + int(dx * 0.95)) % 32
                if 8 <= cy <= 10 and dx <= 21.0:
                    lane[y, x] = c_chev_hi
                elif 11 <= cy <= 15 and dx <= 22.0:
                    lane[y, x] = c_chev
                elif (x % 8 == 0 or y % 8 == 0) and ((x + y) % 2 == 0):
                    lane[y, x] = (210, 34, 64, 155)
                else:
                    lane[y, x] = c_fill
    Image.fromarray(lane, "RGBA").save(vfx_dir / "vfx_dash_lane.png")

    # 7b. Chamfered Octagonal Pixel Build Placement Reticle (32x32 RGBA)
    cur = np.zeros((32, 32, 4), dtype=np.uint8)
    for y in range(32):
        for x in range(32):
            dx = min(x, 31 - x)
            dy = min(y, 31 - y)
            diag = dx + dy
            if diag < 4:
                continue
            in_corner = (dx < 9 and dy < 9)
            if (dx == 0 or dy == 0 or diag == 4) and in_corner:
                cur[y, x] = (12, 20, 34, 240)
            elif (dx <= 2 or dy <= 2 or diag <= 6) and in_corner:
                cur[y, x] = (140, 248, 255, 255)
            elif abs(x - 15.5) + abs(y - 15.5) <= 3.2:
                cur[y, x] = (255, 236, 138, 245) if abs(x - 15.5) + abs(y - 15.5) <= 1.8 else (12, 20, 34, 220)
            elif (dx == 1 or dy == 1) and ((x + y) % 4 < 2):
                cur[y, x] = (86, 214, 255, 195)
    Image.fromarray(cur, "RGBA").save(vfx_dir / "vfx_build_cursor.png")


def _bake_item_3d(
    fname: str,
    build_fn,
    ramps: dict[int, list[tuple[int, int, int]]],
    emissive_mats: dict | None = None,
    spec_mats: set[int] | None = None,
    yaw_deg: float = -32.0,
    pitch_deg: float = 20.0,
    foot_row: float = 5.0,
    ink: tuple[int, int, int] = (16, 13, 24),
    fire_mats: set[int] | None = None,
) -> None:
    buf = OrthoPixelBuffer(32, 32, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
    buf.set_camera_yaw(yaw_deg)
    build_fn(buf)
    a, _, e = shade_ortho_buffer(
        buf,
        ramps,
        emissive_mats=emissive_mats or {},
        spec_mat_ids=spec_mats or set(),
        outline_ink=ink,
    )
    if fire_mats:
        import bake_placeable_stations
        a, _ = bake_placeable_stations.recolor_fire_outline(a, e, buf, fire_mats)
    out = ASSETS / "items"
    out.mkdir(parents=True, exist_ok=True)
    a.save(out / fname)


def bake_all_lowpoly_3d_items() -> None:
    """Bake ALL 25 game item icons as crisp 32x32 3D-Faceted Pixel Low-Poly miniature renders!"""
    r_wood = make_6tone_ramp("#29170f", "#4a2a19", "#734227", "#9c5e38", "#c48050", "#e6ab7a")
    r_stone = make_6tone_ramp("#1d2030", "#333852", "#4f5678", "#747da6", "#a2acd4", "#d6dffa")
    r_obs = make_6tone_ramp("#170d1a", "#2b1630", "#45224a", "#66336b", "#8f4d94", "#c47dc9")
    r_copper = make_6tone_ramp("#4d2010", "#853819", "#c25a27", "#ed8842", "#ffbe73", "#fff0c2")
    r_iron = make_6tone_ramp("#283042", "#475470", "#7284a8", "#a4b8db", "#d9e6fa", "#ffffff")
    r_gold = make_6tone_ramp("#5c380e", "#99621a", "#d6962e", "#fad055", "#fff3a8", "#ffffff")
    r_cyan = make_6tone_ramp("#124778", "#1d7cc2", "#3ec4f5", "#8cf0ff", "#dbfeff", "#ffffff")
    r_emerald = make_6tone_ramp("#0f3d2d", "#1b6e4a", "#30ad6a", "#63e896", "#b8ffd0", "#ffffff")
    r_crimson = make_6tone_ramp("#4d0a1a", "#8f152e", "#d42642", "#ff5465", "#ff9e96", "#ffe8d6")
    r_beret = make_6tone_ramp("#2e120e", "#4d1d16", "#732c21", "#993d2d", "#bd5642", "#d97762")
    r_glass = make_6tone_ramp("#243952", "#43678f", "#73a2cc", "#b3dcfa", "#e6f7ff", "#ffffff")

    def _diag_sword(buf: OrthoPixelBuffer, blade_len: float, hw: float, guard_w: float, jagged: bool = False) -> None:
        buf.add_faceted_prism((-8.5, 4.0, 0.0), (-4.0, 8.5, 0.0), 1.35, 1.45, 5, 1, 1)
        buf.add_faceted_prism((-6.8, 11.2, 0.0), (-1.2, 5.6, 0.0), guard_w, guard_w, 4, 2, 2)
        buf.add_chiseled_blade((-3.8, 8.7, 0.0), (-3.8 + blade_len, 8.7 + blade_len, 0.0), hw, 1.45, 3, 3, side_hint=(-1.0, 1.0, 0.0), mid_t=0.62, flare_mid=1.22 if jagged else 1.08)
        if jagged:
            buf.add_chiseled_blade((1.5, 14.0, 0.0), (5.0, 19.5, 0.0), 1.5, 1.0, 2, 4, side_hint=(-1.0, 1.0, 0.0))

    def _diag_pick(buf: OrthoPixelBuffer) -> None:
        buf.add_faceted_prism((-8.5, 3.8, 0.0), (4.5, 16.8, 0.0), 1.35, 1.45, 5, 1, 1)
        buf.add_faceted_icosphere((4.2, 16.5, 0.0), (2.4, 2.4, 2.2), 2, 2, detail=0)
        buf.add_chiseled_blade((3.8, 16.8, 0.0), (-4.6, 20.8, 0.0), 2.15, 1.35, 3, 3, side_hint=(0.0, 1.0, 0.0), mid_t=0.45, flare_mid=1.15)
        buf.add_chiseled_blade((4.6, 16.0, 0.0), (8.6, 7.6, 0.0), 2.15, 1.35, 3, 4, side_hint=(1.0, 0.0, 0.0), mid_t=0.45, flare_mid=1.15)

    # 1. Swords & Staff
    _bake_item_3d("sword_explorer.png", lambda b: _diag_sword(b, 12.2, 2.2, 1.25), {1: r_wood, 2: r_gold, 3: r_cyan}, {3: ((240, 255, 255), (72, 224, 255))}, {2}, yaw_deg=0.0, pitch_deg=4.0)
    _bake_item_3d("sword_rune.png", lambda b: _diag_sword(b, 13.8, 2.55, 1.45), {1: r_stone, 2: r_gold, 3: r_emerald}, {3: ((230, 255, 240), (64, 240, 170))}, {2}, yaw_deg=0.0, pitch_deg=4.0)
    _bake_item_3d("sword_bloodmoon.png", lambda b: _diag_sword(b, 14.2, 2.95, 1.65, True), {1: r_obs, 2: r_gold, 3: r_crimson}, {3: ((255, 240, 200), (255, 68, 78))}, {2}, yaw_deg=0.0, pitch_deg=4.0)

    def _build_staff(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((-8.8, 3.5, 0.0), (3.8, 16.0, 0.0), 1.25, 1.45, 6, 1, 1)
        b.add_faceted_prism((2.6, 14.8, 0.0), (5.0, 17.2, 0.0), 2.5, 1.6, 6, 2, 2)
        b.add_faceted_icosphere((6.4, 18.6, 0.0), (3.9, 4.4, 3.8), 3, 3, detail=0)
    _bake_item_3d("staff_starlight.png", _build_staff, {1: r_wood, 2: r_gold, 3: r_cyan}, {3: ((242, 255, 255), (70, 225, 255))}, {2}, yaw_deg=0.0, pitch_deg=4.0)

    # 2. Pickaxes
    _bake_item_3d("pickaxe_copper.png", _diag_pick, {1: r_wood, 2: r_copper, 3: r_copper}, spec_mats={2, 3}, yaw_deg=0.0, pitch_deg=4.0)
    _bake_item_3d("pickaxe_iron.png", _diag_pick, {1: r_wood, 2: r_iron, 3: r_iron}, spec_mats={2, 3}, yaw_deg=0.0, pitch_deg=4.0)
    _bake_item_3d("pickaxe_aether.png", _diag_pick, {1: r_gold, 2: r_gold, 3: r_cyan}, {3: ((235, 255, 255), (70, 224, 255))}, {1, 2}, yaw_deg=0.0, pitch_deg=4.0)

    # 3. Armor & Purin Beret Skin Icon
    def _build_armor(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 3.5, 0.0), (0.0, 17.5, 0.0), 6.2, 7.6, 6, 1, 1, phase_deg=30.0, scale_xz=(1.15, 0.72))
        b.add_faceted_prism((0.0, 14.5, 0.0), (0.0, 18.8, 0.0), 5.0, 4.4, 6, 2, 2)
        for sx in (-1.0, 1.0):
            b.add_faceted_icosphere((sx * 7.8, 15.8, 0.0), (4.0, 3.2, 3.6), 3, 3, detail=1, jitter=0.04)
            b.add_chiseled_blade((sx * 7.5, 17.0, 0.0), (sx * 11.4, 20.5, 0.0), 1.6, 1.1, 2, 4, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 11.2, 4.8), (2.4, 3.0, 1.6), 4, 5, detail=0)
    _bake_item_3d("armor_vanguard.png", _build_armor, {1: r_crimson, 2: r_gold, 3: r_iron, 4: r_gold}, {4: ((255, 245, 195), (255, 130, 56))}, {2, 3}, yaw_deg=-16.0, pitch_deg=10.0)

    def _build_beret(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 9.5, 0.0), (10.5, 4.2, 9.8), 1, 1, detail=1, jitter=0.02)
        b.add_faceted_prism((0.4, 13.0, 0.0), (-2.2, 17.5, 0.0), 1.9, 0.85, 5, 1, 2)
        b.add_faceted_icosphere((4.2, 11.2, 6.5), (2.4, 2.4, 2.0), 2, 3, detail=0)
    _bake_item_3d("item_purin_beret.png", _build_beret, {1: r_beret, 2: r_gold}, {2: ((255, 250, 210), (255, 202, 70))}, {1, 2}, yaw_deg=-22.0, pitch_deg=18.0, ink=(44, 20, 12))

    def _build_uhorn(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((-7.5, 4.2, 0.0), (7.8, 19.8, 0.0), 3.6, 0.5, 6, 1, 1, twist_deg=35.0)
        b.add_faceted_icosphere((-5.8, 6.0, 1.5), (3.4, 2.6, 2.8), 2, 2, detail=1)
        b.add_faceted_icosphere((-8.2, 8.6, -1.2), (2.8, 2.4, 2.6), 3, 3, detail=1)
    _bake_item_3d("item_unicorn_horn.png", _build_uhorn, {1: r_gold, 2: r_crimson, 3: r_cyan}, spec_mats={1}, yaw_deg=0.0, pitch_deg=6.0)

    r_chii_white = make_6tone_ramp("#8c8fae", "#b5b8d4", "#d9dcf0", "#eef0fa", "#f9faff", "#ffffff")
    r_chii_pink = make_6tone_ramp("#b55c78", "#d97a98", "#f29eb8", "#ffc2d6", "#ffe0eb", "#fff5f9")
    r_hachi_blue = make_6tone_ramp("#1f5a96", "#2c7ec4", "#44a6eb", "#6cc8fa", "#a8e2ff", "#e0f6ff")
    r_usagi_butter = make_6tone_ramp("#9c7a48", "#c4a064", "#e3c78a", "#f5e3b0", "#fcf2cf", "#fffdf0")

    def _build_chiikawa_charm(b: OrthoPixelBuffer) -> None:
        # Pastel-pink Sasumata fork + adorable marshmallow-white Chiikawa bear charm!
        b.add_faceted_prism((-8.5, 3.2, 0.0), (3.5, 14.8, 0.0), 1.4, 1.4, 6, 2, 1)
        b.add_faceted_prism((3.5, 14.8, 0.0), (8.6, 14.6, 0.0), 1.3, 0.9, 5, 2, 1)
        b.add_faceted_prism((8.6, 14.6, 0.0), (10.5, 18.8, 0.0), 1.1, 0.6, 5, 2, 1)
        b.add_faceted_prism((3.5, 14.8, 0.0), (3.2, 19.6, 0.0), 1.3, 0.9, 5, 2, 1)
        b.add_faceted_prism((3.2, 19.6, 0.0), (7.0, 21.6, 0.0), 1.1, 0.6, 5, 2, 1)
        b.add_faceted_icosphere((-2.2, 11.4, 2.2), (6.0, 5.2, 4.8), 1, 2, detail=2, jitter=0.0)
        b.add_faceted_icosphere((-6.4, 15.6, 2.0), (2.2, 2.2, 1.8), 1, 2, detail=1, jitter=0.0)
        b.add_faceted_icosphere((2.0, 15.6, 2.0), (2.2, 2.2, 1.8), 1, 2, detail=1, jitter=0.0)
    _bake_item_3d("item_chiikawa_charm.png", _build_chiikawa_charm, {1: r_chii_white, 2: r_chii_pink}, spec_mats={2}, yaw_deg=-10.0, pitch_deg=10.0, ink=(54, 32, 26))

    def _build_hachiware_charm(b: OrthoPixelBuffer) -> None:
        # White & sky-blue Hachiware cat-ear charm with inverted-V sky-blue bangs!
        b.add_faceted_icosphere((0.0, 10.6, 0.0), (8.4, 6.8, 6.8), 1, 1, detail=2, jitter=0.0)
        # Sky-blue upper temples + pointed cat ears (flush with head curvature!)
        b.add_faceted_icosphere((-4.0, 13.8, 1.4), (4.1, 3.2, 4.8), 2, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((4.0, 13.8, 1.4), (4.1, 3.2, 4.8), 2, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((0.0, 15.2, -1.6), (7.4, 3.4, 4.8), 2, 1, detail=2, jitter=0.0)
        b.add_faceted_prism((-5.2, 14.8, 0.0), (-7.0, 21.4, 0.0), 3.4, 1.0, 6, 2, 1)
        b.add_faceted_prism((5.2, 14.8, 0.0), (7.0, 21.4, 0.0), 3.4, 1.0, 6, 2, 1)
        b.add_faceted_icosphere((0.0, 4.2, 3.8), (3.8, 1.8, 2.2), 2, 3, detail=1, jitter=0.0)
    _bake_item_3d("item_hachiware_charm.png", _build_hachiware_charm, {1: r_chii_white, 2: r_hachi_blue}, spec_mats={2}, yaw_deg=-10.0, pitch_deg=10.0, ink=(54, 32, 26))

    def _build_usagi_charm(b: OrthoPixelBuffer) -> None:
        # Butter-yellow Usagi rabbit-ear charm with pink inner ears & crisp golden star!
        b.add_faceted_icosphere((0.0, 7.8, 0.0), (7.8, 6.2, 6.2), 1, 1, detail=2, jitter=0.0)
        for sx, pid in ((-1.0, 2), (1.0, 3)):
            b.add_faceted_prism((sx * 2.4, 12.2, 0.0), (sx * 3.1, 21.4, 0.0), 2.3, 1.7, 6, 1, pid)
            b.add_faceted_icosphere((sx * 3.1, 21.4, 0.0), (1.8, 1.8, 1.4), 1, pid, detail=1, jitter=0.0)
            b.add_faceted_icosphere((sx * 2.8, 17.0, 1.2), (1.1, 3.4, 0.8), 2, pid, detail=1, jitter=0.0)
        b.add_faceted_icosphere((6.0, 11.4, 3.8), (2.3, 2.3, 1.9), 3, 4, detail=0)
    _bake_item_3d("item_usagi_charm.png", _build_usagi_charm, {1: r_usagi_butter, 2: r_chii_pink, 3: r_gold}, spec_mats={3}, yaw_deg=-10.0, pitch_deg=10.0, ink=(54, 32, 26))

    # 4. 3D Placeable Structures (Harmonized 1:1 with Fitted Polygonal Sanctuary Masonry, Honey-Oak Timber & Selective Pixel Fire!)
    r_ashlar_poly = make_6tone_ramp("#232033", "#38344d", "#504b69", "#6a6487", "#8881a8", "#b2abd4")
    r_dark_iron = make_6tone_ramp("#1b1d29", "#2e3245", "#484f69", "#697394", "#929ec2", "#c4d0f0")
    r_flame_ic = make_6tone_ramp("#7a1b10", "#b83216", "#e85c1a", "#ff9824", "#ffd24d", "#fff5ad")
    r_flame_core_ic = make_6tone_ramp("#ffad33", "#ffde66", "#fff6b8", "#ffffff", "#ffffff", "#ffffff")

    def _build_wb(b: OrthoPixelBuffer) -> None:
        # Multi-plank beveled honey-oak tabletop + dark-iron corner brackets + stone foot-pads + blueprint scroll + horned iron anvil!
        for pz, pid in ((-3.4, 1), (0.0, 2), (3.4, 3)):
            b.add_obb((0.0, 12.2, pz), (8.8, 1.5, 1.55), 1, pid)
        for lx, pid_c in ((-7.6, 4), (7.6, 5)):
            for lz in (-4.4, 4.4):
                b.add_obb((lx, 12.2, lz), (1.35, 1.75, 1.35), 4, pid_c)
        for lx in (-6.5, 6.5):
            for lz in (-3.6, 3.6):
                b.add_faceted_prism((lx, 1.4, lz), (lx, 3.2, lz), 1.9, 1.7, 6, 5, 6)
                b.add_faceted_prism((lx, 3.0, lz), (lx, 11.0, lz), 1.25, 1.25, 4, 1, 7)
        # Lower timber cross-stretcher shelf
        b.add_obb((0.0, 5.2, 0.0), (6.4, 0.85, 3.4), 1, 8)
        # Rolled Aether Blueprint Scroll with golden parchment roll ends
        b.add_obb((-2.4, 14.0, 0.2), (3.6, 0.55, 2.8), 2, 9)
        for rx in (-6.1, 1.3):
            b.add_faceted_prism((rx, 14.2, -2.7), (rx, 14.2, 3.1), 0.75, 0.75, 6, 6, 10)
        # Two-tone Blacksmith Anvil on right corner
        b.add_faceted_prism((4.6, 13.7, -0.2), (4.6, 15.6, -0.2), 2.2, 1.5, 4, 4, 11, phase_deg=45.0)
        b.add_obb((4.8, 16.6, -0.2), (3.2, 1.15, 1.6), 3, 12)
        b.add_faceted_prism((7.6, 16.6, -0.2), (9.8, 17.0, -0.2), 1.25, 0.35, 5, 3, 12)
        # Front-left dark-iron screw-vise & back-left glowing brass craftsman lantern (matches station_workbench 1:1!)
        b.add_obb((-4.6, 11.4, 5.4), (1.9, 1.0, 0.8), 4, 13)
        b.add_faceted_prism((-6.8, 13.6, -3.0), (-6.8, 17.8, -3.0), 1.5, 1.2, 6, 6, 14)
        b.add_faceted_icosphere((-6.8, 15.8, -3.0), (1.1, 1.4, 1.1), 7, 15, detail=0)
        b.add_faceted_prism((-6.8, 17.4, -3.0), (-6.8, 19.2, -3.0), 1.6, 0.5, 6, 4, 16)
    _bake_item_3d(
        "item_workbench.png",
        _build_wb,
        {1: r_wood, 2: r_cyan, 3: r_iron, 4: r_dark_iron, 5: r_ashlar_poly, 6: r_gold, 7: r_flame_core_ic},
        {7: ((255, 240, 178), (242, 142, 34))},
        spec_mats={3, 4, 6},
        yaw_deg=-34.0,
        pitch_deg=24.0,
    )

    def _build_furnace(b: OrthoPixelBuffer) -> None:
        # Chamfered Octagonal Sanctuary Stone Smelter + Side Crimson-Oak Bellows + Golden Collar + Roaring Pixel Fire!
        b.add_faceted_prism((0.0, 1.2, 0.0), (0.0, 3.4, 0.0), 9.4, 9.0, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 3.2, 0.0), (0.0, 13.6, 0.0), 8.4, 7.8, 8, 1, 2, phase_deg=22.5)
        for qy, qr in ((5.8, 0), (10.4, 1)):
            for qi in range(4):
                qa = math.radians(qi * 90.0 + 45.0)
                b.add_obb((math.cos(qa) * 6.5, qy, math.sin(qa) * 6.5), (2.0, 1.6, 2.0), 1, 10 + qr * 4 + qi)
        b.add_faceted_prism((0.0, 13.2, 0.0), (0.0, 14.8, 0.0), 8.2, 7.8, 8, 5, 3, phase_deg=22.5)
        b.add_faceted_prism((0.0, 14.4, -0.8), (0.0, 20.8, -0.8), 4.2, 3.0, 6, 1, 4)
        b.add_faceted_prism((0.0, 20.2, -0.8), (0.0, 22.2, -0.8), 3.6, 4.0, 6, 2, 5)
        # Left flank oak & crimson-leather blacksmith bellows (matches station_furnace 1:1!)
        b.add_faceted_icosphere((-10.2, 6.4, 0.0), (2.6, 2.0, 2.2), 6, 20, detail=1, jitter=0.04)
        b.add_obb((-10.2, 8.2, 0.0), (2.8, 0.65, 2.2), 7, 21, rot_z(16.0))
        # Dark-iron arched hearth frame & vertical grate bars + multi-layer pixel fire!
        b.add_obb((0.0, 10.4, 7.2), (4.8, 1.1, 1.5), 2, 6)
        b.add_obb((-4.4, 6.6, 7.0), (1.0, 3.4, 1.4), 2, 6)
        b.add_obb((4.4, 6.6, 7.0), (1.0, 3.4, 1.4), 2, 6)
        b.add_faceted_icosphere((0.0, 6.6, 6.6), (3.9, 3.4, 2.2), 3, 7, detail=1, jitter=0.06)
        b.add_faceted_icosphere((0.0, 6.8, 7.8), (2.1, 2.0, 1.2), 4, 8, detail=0)
        for gx in (-1.9, 1.9):
            b.add_faceted_prism((gx, 3.6, 8.1), (gx, 9.6, 8.1), 0.52, 0.52, 4, 2, 9)
    _bake_item_3d(
        "item_furnace.png",
        _build_furnace,
        {1: r_ashlar_poly, 2: r_dark_iron, 3: r_flame_ic, 4: r_flame_core_ic, 5: r_gold, 6: r_crimson, 7: r_wood},
        {4: ((255, 242, 178), (255, 118, 32))},
        {2, 5},
        yaw_deg=-24.0,
        pitch_deg=18.0,
    )

    def _build_torch(b: OrthoPixelBuffer) -> None:
        # Iconic Standing Honey-Oak Torch Post + 4-Prong Wrought-Iron Cresset Cage + Multi-Tongued Crimson-Gold-White Pixel Flame!
        # Matches station_torch & held/dropped item_torch 1:1!
        b.add_faceted_prism((0.0, 0.8, 0.0), (0.0, 3.0, 0.0), 4.0, 2.8, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 2.8, 0.0), (0.0, 11.8, 0.0), 1.65, 2.15, 6, 6, 2)
        b.add_faceted_prism((0.0, 6.2, 0.0), (0.0, 7.4, 0.0), 2.35, 2.35, 8, 5, 3, phase_deg=22.5)
        b.add_faceted_prism((0.0, 10.6, 0.0), (0.0, 12.0, 0.0), 2.7, 2.9, 8, 5, 4, phase_deg=22.5)
        # Flared wrought dark-iron cresset cup + 4 curved basket prongs!
        b.add_faceted_prism((0.0, 11.6, 0.0), (0.0, 14.0, 0.0), 2.5, 4.1, 8, 2, 5, phase_deg=22.5)
        for pi in range(4):
            pa = math.radians(pi * 90.0 + 45.0)
            b.add_faceted_prism(
                (math.cos(pa) * 3.6, 13.0, math.sin(pa) * 3.6),
                (math.cos(pa) * 4.1, 16.4, math.sin(pa) * 4.1),
                0.78, 0.55, 4, 2, 6 + pi,
            )
        # Layered organic pixel fire (outer crimson-orange teardrop + curling side licks + brilliant gold-white core!)
        b.add_faceted_icosphere((0.0, 15.8, 0.0), (3.4, 3.2, 3.2), 3, 12, detail=1, jitter=0.06, seed=3)
        b.add_faceted_prism((0.0, 16.0, 0.0), (0.8, 22.8, 0.0), 3.1, 0.35, 6, 3, 12)
        b.add_faceted_prism((-2.0, 15.6, 0.5), (-3.6, 20.0, 0.5), 1.4, 0.25, 5, 3, 13)
        b.add_faceted_prism((2.0, 15.6, -0.4), (3.5, 19.6, -0.4), 1.3, 0.25, 5, 3, 14)
        b.add_faceted_prism((0.0, 15.8, 1.4), (0.4, 20.4, 1.4), 1.9, 0.30, 5, 4, 15)
        b.add_faceted_icosphere((0.0, 16.2, 1.8), (1.5, 1.6, 1.2), 4, 15, detail=0)
    _bake_item_3d(
        "item_torch.png",
        _build_torch,
        {1: r_ashlar_poly, 2: r_dark_iron, 3: r_flame_ic, 4: r_flame_core_ic, 5: r_gold, 6: r_wood},
        {4: ((255, 246, 195), (255, 142, 38))},
        {2, 5},
        yaw_deg=-22.0,
        pitch_deg=18.0,
        fire_mats={3, 4},
    )

    def _build_brick(b: OrthoPixelBuffer) -> None:
        # 45-deg Chamfered Octagonal Sanctuary Polygonal Masonry Block (matches THEME_ASHLAR placed blocks 1:1!)
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 4.4, 0.0), 10.2, 9.6, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 4.2, 0.0), (0.0, 16.2, 0.0), 9.4, 9.4, 8, 1, 2, phase_deg=22.5)
        # Sculpted interlocking polygonal stone courses & 45-deg corner quoins (real 3D pixel mortar lines!)
        for qy, qoff, pid_b in ((6.8, 22.5, 10), (12.2, 67.5, 18)):
            for qi in range(4):
                qa = math.radians(qi * 90.0 + qoff)
                b.add_obb((math.cos(qa) * 7.6, qy, math.sin(qa) * 7.6), (2.7, 2.1, 2.7), 1, pid_b + qi)
        # Signature 45-deg golden rune coping bevel + polygonal stone top cap!
        b.add_faceted_prism((0.0, 15.8, 0.0), (0.0, 17.8, 0.0), 9.5, 8.6, 8, 2, 3, phase_deg=22.5)
        b.add_faceted_prism((0.0, 17.6, 0.0), (0.0, 19.6, 0.0), 8.4, 7.6, 8, 1, 4, phase_deg=22.5)
        b.add_faceted_prism((0.0, 19.4, 0.0), (0.0, 20.1, 0.0), 3.6, 3.6, 8, 3, 5, phase_deg=22.5)
    _bake_item_3d(
        "item_brick.png",
        _build_brick,
        {1: r_ashlar_poly, 2: r_gold, 3: r_cyan},
        spec_mats={2, 3},
        yaw_deg=-24.0,
        pitch_deg=22.0,
    )

    # 5. Materials, Ores, Crystals, Bars, Potion & Boss Relics
    def _build_wood(b: OrthoPixelBuffer) -> None:
        for cx, cy in ((-4.2, 5.8), (4.2, 5.8), (0.0, 11.8)):
            b.add_faceted_prism((cx - 5.2, cy, -5.0), (cx + 5.2, cy, 5.0), 3.4, 3.4, 6, 1, 1)
            b.add_faceted_prism((cx + 4.4, cy, 4.2), (cx + 5.5, cy, 5.3), 2.8, 2.8, 6, 2, 2)
    _bake_item_3d("item_wood.png", _build_wood, {1: r_wood, 2: r_gold}, yaw_deg=-28.0, pitch_deg=22.0)

    def _build_stone(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 9.6, 0.0), (8.8, 7.2, 8.2), 1, 1, detail=1, jitter=0.22, seed=11)
        b.add_faceted_icosphere((4.6, 6.2, 4.0), (4.8, 4.0, 4.4), 1, 2, detail=0, jitter=0.18, seed=19)
    _bake_item_3d("item_stone.png", _build_stone, {1: r_stone}, yaw_deg=-25.0, pitch_deg=18.0)

    def _build_gel(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 9.8, 0.0), (8.2, 7.6, 7.8), 1, 1, detail=1, jitter=0.12, seed=7)
        b.add_faceted_prism((0.0, 14.5, 0.0), (1.8, 21.0, -1.2), 2.8, 0.4, 6, 2, 2)
    _bake_item_3d("item_gel.png", _build_gel, {1: r_emerald, 2: r_cyan}, {2: ((232, 255, 248), (82, 242, 190))}, {1}, yaw_deg=-22.0, pitch_deg=16.0)

    def _build_lens(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 10.6, 0.0), (7.6, 7.8, 7.2), 1, 1, detail=1, jitter=0.08, seed=9)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 4.5, 15.2, 0.0), (sx * 8.2, 21.5, 0.0), 2.2, 0.5, 5, 1, 2)
        b.add_faceted_icosphere((0.0, 10.5, 6.2), (3.4, 3.8, 2.2), 2, 3, detail=0)
    _bake_item_3d("item_lens.png", _build_lens, {1: r_obs, 2: r_crimson}, {2: ((255, 228, 210), (255, 58, 92))}, {1}, yaw_deg=-18.0, pitch_deg=12.0)

    def _build_ore(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 8.8, 0.0), (8.4, 6.6, 7.8), 1, 1, detail=1, jitter=0.20, seed=17)
        for p0, p1 in (((-4.0, 11.2, 3.2), (-6.8, 17.5, 5.2)), ((3.8, 11.8, 2.2), (7.4, 18.2, 3.6)), ((0.2, 13.0, -1.2), (1.2, 20.4, -2.0))):
            b.add_faceted_prism(p0, p1, 2.6, 0.6, 6, 2, 2)
    _bake_item_3d("item_ore_copper.png", _build_ore, {1: r_stone, 2: r_copper}, spec_mats={2}, yaw_deg=-24.0, pitch_deg=18.0)
    _bake_item_3d("item_ore_iron.png", _build_ore, {1: r_stone, 2: r_iron}, spec_mats={2}, yaw_deg=-24.0, pitch_deg=18.0)
    _bake_item_3d("item_ore_crimson.png", _build_ore, {1: r_obs, 2: r_crimson}, {2: ((255, 232, 205), (255, 56, 78))}, {2}, yaw_deg=-24.0, pitch_deg=18.0)

    def _build_crystal(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.6, 21.5, 0.0), 3.8, 0.5, 6, 1, 1)
        b.add_faceted_prism((-3.5, 2.0, 1.5), (-9.2, 15.8, 3.2), 2.8, 0.4, 6, 1, 2)
        b.add_faceted_prism((3.6, 2.0, -1.2), (8.8, 15.0, -2.5), 2.6, 0.4, 6, 1, 3)
    _bake_item_3d("item_crystal_aether.png", _build_crystal, {1: r_cyan}, {1: ((238, 255, 255), (68, 224, 255))}, {1}, yaw_deg=-20.0, pitch_deg=14.0)

    def _build_bar(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 4.5, 0.0), (0.0, 12.8, 0.0), 9.4, 6.8, 4, 1, 1, phase_deg=45.0, scale_xz=(1.25, 0.72))
    _bake_item_3d("item_bar_copper.png", _build_bar, {1: r_copper}, spec_mats={1}, yaw_deg=-30.0, pitch_deg=26.0)
    _bake_item_3d("item_bar_iron.png", _build_bar, {1: r_iron}, spec_mats={1}, yaw_deg=-30.0, pitch_deg=26.0)
    _bake_item_3d("item_bar_aether.png", _build_bar, {1: r_cyan}, {1: ((236, 255, 255), (72, 226, 255))}, {1}, yaw_deg=-30.0, pitch_deg=26.0)

    def _build_core(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 11.2, 0.0), (6.6, 9.2, 6.6), 1, 1, detail=0)
        b.add_faceted_prism((0.0, 10.2, 0.0), (0.0, 12.2, 0.0), 9.6, 9.6, 8, 2, 2)
    _bake_item_3d("item_core_crimson.png", _build_core, {1: r_crimson, 2: r_gold}, {1: ((255, 236, 200), (255, 52, 68))}, {2}, yaw_deg=-20.0, pitch_deg=18.0)

    def _build_potion(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 8.0, 0.0), (7.0, 6.8, 7.0), 1, 1, detail=1, jitter=0.0)
        b.add_faceted_prism((0.0, 13.5, 0.0), (0.0, 18.2, 0.0), 3.0, 3.6, 6, 2, 2)
        b.add_faceted_prism((0.0, 17.8, 0.0), (0.0, 21.0, 0.0), 2.4, 2.8, 6, 3, 3)
    _bake_item_3d("item_potion_heal.png", _build_potion, {1: r_crimson, 2: r_glass, 3: r_wood}, {1: ((255, 210, 220), (255, 62, 86))}, {1, 2}, yaw_deg=-20.0, pitch_deg=14.0)

    def _build_potion_mana(b: OrthoPixelBuffer) -> None:
        # Faceted hexagonal sapphire star-cut mana flask (non-emissive outer bottle -> crisp dark outline + deep blue facets!)
        b.add_faceted_prism((0.0, 2.4, 0.0), (0.0, 12.6, 0.0), 5.6, 7.2, 6, 1, 1)
        b.add_faceted_prism((0.0, 12.2, 0.0), (0.0, 15.8, 0.0), 7.0, 3.2, 6, 1, 1)
        b.add_faceted_icosphere((-1.8, 10.6, 5.8), (1.6, 2.0, 1.0), 2, 4, detail=0)
        b.add_faceted_icosphere((1.2, 7.8, 6.4), (1.6, 2.0, 1.0), 4, 5, detail=0)
        b.add_faceted_prism((0.0, 15.2, 0.0), (0.0, 19.0, 0.0), 3.0, 3.6, 6, 2, 2)
        b.add_faceted_icosphere((0.0, 20.6, 0.0), (3.0, 2.6, 3.0), 3, 3, detail=0)
    r_mana_sapphire = make_6tone_ramp("#0d1e54", "#184196", "#287be0", "#5cc8ff", "#bef6ff", "#ffffff")
    _bake_item_3d("item_potion_mana.png", _build_potion_mana, {1: r_mana_sapphire, 2: r_glass, 3: r_gold, 4: r_cyan}, {4: ((228, 254, 255), (72, 214, 255))}, {1, 2, 3}, yaw_deg=-20.0, pitch_deg=14.0)

    def _build_idol(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 2.5, 0.0), (0.0, 15.0, 0.0), 6.2, 6.8, 8, 1, 1, phase_deg=22.5)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 4.5, 13.2, 0.0), (sx * 10.0, 21.0, 0.0), 2.2, 0.6, 5, 2, 2)
        b.add_faceted_icosphere((0.0, 9.4, 6.0), (2.8, 3.4, 1.8), 3, 3, detail=0)
    _bake_item_3d("item_boss_idol.png", _build_idol, {1: r_obs, 2: r_gold, 3: r_crimson}, {3: ((255, 236, 185), (255, 48, 66))}, {1, 2}, yaw_deg=-18.0, pitch_deg=12.0)

    # 8. Armor Sets (Copper Explorer, Dragonblood Vanguard, Aether Starlight) & 5 Playable Accessories
    r_aether_plate = make_6tone_ramp("#12244a", "#1f427d", "#2e6ab5", "#4c9ee6", "#8fd4ff", "#dff7ff")
    r_leather = make_6tone_ramp("#26120c", "#472216", "#6e3724", "#965038", "#bd7053", "#de997c")

    def _build_helm_copper(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 13.5, 0.0), (7.8, 6.2, 7.6), 1, 1, detail=1, jitter=0.02)
        b.add_faceted_prism((0.0, 5.4, 0.0), (0.0, 12.6, 0.0), 7.6, 7.8, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 11.6, 0.0), (0.0, 13.8, 0.0), 8.2, 8.2, 8, 2, 2, phase_deg=22.5)
        b.add_chiseled_blade((0.0, 5.2, 7.4), (0.0, 14.5, 7.8), 1.4, 1.0, 2, 3, side_hint=(1.0, 0.0, 0.0))
        b.add_chiseled_blade((0.0, 16.5, -2.0), (0.0, 21.8, 1.0), 1.5, 2.2, 3, 4, side_hint=(1.0, 0.0, 0.0))
    _bake_item_3d("helm_copper.png", _build_helm_copper, {1: r_copper, 2: r_iron, 3: r_leather}, spec_mats={1, 2}, yaw_deg=-18.0, pitch_deg=12.0)

    def _build_chest_copper(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 3.6, 0.0), (0.0, 17.0, 0.0), 6.2, 7.4, 6, 1, 1, phase_deg=30.0, scale_xz=(1.15, 0.72))
        b.add_faceted_prism((0.0, 5.4, 0.0), (0.0, 8.2, 0.0), 6.8, 6.8, 6, 3, 2, phase_deg=30.0, scale_xz=(1.16, 0.74))
        for sx in (-1.0, 1.0):
            b.add_faceted_icosphere((sx * 7.6, 15.2, 0.0), (3.8, 3.0, 3.4), 2, 3, detail=1, jitter=0.03)
        b.add_faceted_icosphere((0.0, 12.6, 4.9), (2.4, 2.4, 1.4), 2, 4, detail=0)
    _bake_item_3d("chest_copper.png", _build_chest_copper, {1: r_copper, 2: r_iron, 3: r_leather}, spec_mats={1, 2}, yaw_deg=-16.0, pitch_deg=10.0)

    def _build_greaves(b: OrthoPixelBuffer, has_gem: bool = False) -> None:
        b.add_faceted_prism((0.0, 14.8, 0.0), (0.0, 18.6, 0.0), 7.6, 8.0, 6, 2, 1, phase_deg=30.0, scale_xz=(1.12, 0.65))
        for sx, pid in ((-1.0, 2), (1.0, 3)):
            b.add_faceted_prism((sx * 4.0, 2.6, 0.0), (sx * 4.4, 15.6, 0.0), 3.1, 3.6, 6, 1, pid)
            b.add_faceted_icosphere((sx * 4.2, 9.6, 2.8), (2.4, 2.2, 1.6), 3 if has_gem else 2, pid + 2, detail=0)
            b.add_faceted_prism((sx * 4.0, 2.2, 0.6), (sx * 4.0, 4.6, 1.6), 3.4, 3.2, 6, 2, pid + 4)
            if has_gem:
                b.add_faceted_icosphere((sx * 4.2, 9.6, 4.0), (1.2, 1.4, 0.8), 4, pid + 6, detail=0)
    _bake_item_3d("greaves_copper.png", lambda b: _build_greaves(b, False), {1: r_copper, 2: r_iron, 3: r_leather}, spec_mats={1, 2}, yaw_deg=-16.0, pitch_deg=10.0)

    def _build_helm_vanguard(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 4.8, 0.0), (0.0, 16.0, 0.0), 6.8, 7.4, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_icosphere((0.0, 15.8, 0.0), (7.2, 4.8, 7.0), 1, 1, detail=1, jitter=0.02)
        b.add_chiseled_blade((0.0, 14.0, 0.0), (0.0, 22.8, -1.2), 1.6, 3.0, 2, 2, side_hint=(1.0, 0.0, 0.0))
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 5.6, 13.6, 0.0), (sx * 10.6, 20.6, 0.8), 2.2, 0.6, 5, 2, 3)
            b.add_chiseled_blade((sx * 1.4, 9.6, 7.0), (sx * 5.2, 11.0, 6.4), 1.2, 0.9, 4, 4, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_prism((0.0, 5.0, 6.6), (0.0, 9.2, 6.8), 1.6, 1.2, 4, 3, 5)
    _bake_item_3d("helm_vanguard.png", _build_helm_vanguard, {1: r_crimson, 2: r_gold, 3: r_iron, 4: r_gold}, {4: ((255, 244, 195), (255, 118, 48))}, {1, 2, 3}, yaw_deg=-16.0, pitch_deg=10.0)

    _bake_item_3d("greaves_vanguard.png", lambda b: _build_greaves(b, True), {1: r_crimson, 2: r_gold, 3: r_iron, 4: r_gold}, {4: ((255, 242, 190), (255, 118, 48))}, {1, 2, 3}, yaw_deg=-16.0, pitch_deg=10.0)

    def _build_helm_aether(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 13.8, 0.0), (7.4, 5.8, 7.2), 1, 1, detail=1, jitter=0.02)
        b.add_faceted_prism((0.0, 5.2, 0.0), (0.0, 12.8, 0.0), 7.2, 7.6, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 12.6, 0.0), (0.0, 14.8, 0.0), 8.2, 8.2, 8, 2, 2, phase_deg=22.5)
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((sx * 6.4, 12.4, 0.0), (sx * 11.4, 21.4, -1.0), 2.1, 1.1, 2, 3, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 14.0, 7.2), (2.2, 3.0, 1.4), 4, 4, detail=0)
    _bake_item_3d("helm_aether.png", _build_helm_aether, {1: r_aether_plate, 2: r_gold, 3: r_cyan, 4: r_cyan}, {4: ((232, 255, 255), (68, 224, 255))}, {1, 2}, yaw_deg=-16.0, pitch_deg=10.0)

    def _build_chest_aether(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 3.6, 0.0), (0.0, 17.4, 0.0), 6.2, 7.6, 6, 1, 1, phase_deg=30.0, scale_xz=(1.16, 0.72))
        b.add_faceted_prism((0.0, 14.8, 0.0), (0.0, 19.2, 0.0), 5.6, 4.6, 6, 2, 2)
        for sx in (-1.0, 1.0):
            b.add_faceted_icosphere((sx * 7.8, 15.8, 0.0), (4.0, 3.1, 3.6), 2, 3, detail=1, jitter=0.02)
            b.add_chiseled_blade((sx * 7.4, 17.0, 0.0), (sx * 11.4, 21.2, 0.0), 1.6, 1.0, 3, 4, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 11.4, 5.2), (2.5, 3.4, 1.6), 4, 5, detail=0)
    _bake_item_3d("chest_aether.png", _build_chest_aether, {1: r_aether_plate, 2: r_gold, 3: r_cyan, 4: r_cyan}, {4: ((232, 255, 255), (68, 224, 255))}, {1, 2}, yaw_deg=-16.0, pitch_deg=10.0)

    _bake_item_3d("greaves_aether.png", lambda b: _build_greaves(b, True), {1: r_aether_plate, 2: r_gold, 3: r_cyan, 4: r_cyan}, {4: ((232, 255, 255), (68, 224, 255))}, {1, 2}, yaw_deg=-16.0, pitch_deg=10.0)

    def _build_hermes_boots(b: OrthoPixelBuffer) -> None:
        # Sleek twin winged emerald-gold speed boots
        for sx, z_off, pid in ((-1.0, -1.6, 1), (1.0, 1.8, 2)):
            b.add_faceted_prism((sx * 3.8, 4.6, z_off), (sx * 3.8, 15.0, z_off), 3.4, 3.8, 6, 1, pid)
            b.add_faceted_prism((sx * 3.8, 3.6, z_off), (sx * 3.8 + 4.0, 3.8, z_off + 2.8), 3.3, 2.5, 6, 1, pid)
            b.add_faceted_prism((sx * 3.8, 13.8, z_off), (sx * 3.8, 16.4, z_off), 4.1, 4.1, 6, 2, pid + 2)
        b.add_chiseled_blade((-6.2, 11.2, -1.2), (-11.6, 18.8, -1.8), 2.8, 1.0, 3, 5, side_hint=(0.0, 1.0, 0.0))
        b.add_chiseled_blade((6.2, 11.2, 2.2), (11.6, 18.8, 2.6), 2.8, 1.0, 3, 6, side_hint=(0.0, 1.0, 0.0))
    _bake_item_3d("acc_hermes_boots.png", _build_hermes_boots, {1: r_emerald, 2: r_gold, 3: r_chii_white}, spec_mats={1, 2}, yaw_deg=-22.0, pitch_deg=14.0)

    def _build_cloud_bottle(b: OrthoPixelBuffer) -> None:
        # Rounded crystal glass vial with fluffy glowing white-cyan cloud puffs visible inside
        b.add_faceted_icosphere((0.0, 9.0, 0.0), (7.6, 7.2, 7.2), 1, 1, detail=1, jitter=0.0)
        b.add_faceted_prism((0.0, 14.8, 0.0), (0.0, 19.0, 0.0), 3.4, 4.0, 6, 1, 2)
        b.add_faceted_prism((0.0, 18.4, 0.0), (0.0, 21.8, 0.0), 2.8, 3.2, 6, 2, 3)
        b.add_faceted_icosphere((-2.4, 8.6, 5.2), (3.0, 2.6, 2.0), 3, 4, detail=1, jitter=0.0)
        b.add_faceted_icosphere((2.0, 10.0, 5.4), (3.2, 2.8, 2.0), 3, 5, detail=1, jitter=0.0)
        b.add_faceted_icosphere((0.0, 7.2, 5.8), (2.4, 2.0, 1.6), 4, 6, detail=0)
    _bake_item_3d("acc_cloud_bottle.png", _build_cloud_bottle, {1: r_glass, 2: r_wood, 3: r_chii_white, 4: r_cyan}, {4: ((242, 255, 255), (128, 238, 255))}, {1}, yaw_deg=-16.0, pitch_deg=12.0)

    def _build_dash_shield(b: OrthoPixelBuffer) -> None:
        # Heavy faceted crimson-steel heater shield with gold rim and glowing charge core
        b.add_faceted_prism((0.0, 2.6, 0.0), (0.0, 19.4, 0.0), 4.6, 8.6, 6, 2, 1, phase_deg=30.0, scale_xz=(1.22, 0.36))
        b.add_faceted_prism((0.0, 4.2, 1.0), (0.0, 17.8, 1.0), 3.6, 7.2, 6, 1, 2, phase_deg=30.0, scale_xz=(1.18, 0.32))
        b.add_faceted_icosphere((0.0, 11.4, 3.6), (3.2, 3.6, 2.2), 3, 3, detail=0)
        b.add_faceted_icosphere((0.0, 11.4, 5.2), (1.8, 2.2, 1.2), 4, 4, detail=0)
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((sx * 6.8, 15.6, 1.0), (sx * 10.2, 18.8, 2.0), 1.6, 1.0, 3, 5, side_hint=(0.0, 1.0, 0.0))
    _bake_item_3d("acc_dash_shield.png", _build_dash_shield, {1: r_crimson, 2: r_gold, 3: r_iron, 4: r_crimson}, {4: ((255, 238, 196), (255, 72, 82))}, {2, 3}, yaw_deg=-20.0, pitch_deg=12.0)

    def _build_mana_flower(b: OrthoPixelBuffer) -> None:
        # Crystalline sapphire 6-petal arcane lotus with emerald leaves & glowing starlight center
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((0.0, 6.4, -1.0), (sx * 10.6, 4.2, -0.4), 2.8, 1.0, 2, 1, side_hint=(0.0, 1.0, 0.0))
        for k in range(6):
            ang = math.radians(k * 60.0 + 30.0)
            px = math.cos(ang) * 7.8
            py = 12.2 + math.sin(ang) * 7.2
            b.add_chiseled_blade((0.0, 12.2, 0.0), (px, py, 1.6), 3.2, 1.2, 1, 2 + k, side_hint=(0.0, 0.0, 1.0))
        b.add_faceted_icosphere((0.0, 12.2, 2.8), (3.6, 3.6, 2.2), 3, 8, detail=0)
        b.add_faceted_icosphere((0.0, 12.2, 4.4), (2.2, 2.2, 1.4), 4, 9, detail=0)
    _bake_item_3d("acc_mana_flower.png", _build_mana_flower, {1: r_mana_sapphire, 2: r_emerald, 3: r_gold, 4: r_cyan}, {4: ((235, 255, 255), (78, 224, 255))}, {1, 3}, yaw_deg=-12.0, pitch_deg=14.0)

    def _build_warrior_emblem(b: OrthoPixelBuffer) -> None:
        # Golden sovereign octagonal medallion with crossed silver blades and ruby core
        b.add_faceted_prism((0.0, 11.4, -1.6), (0.0, 11.4, 1.4), 9.4, 9.4, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 11.4, 0.8), (0.0, 11.4, 2.4), 7.4, 7.4, 8, 2, 2, phase_deg=22.5)
        b.add_chiseled_blade((-6.2, 5.2, 2.8), (6.2, 17.6, 2.8), 1.5, 1.0, 3, 3, side_hint=(-1.0, 1.0, 0.0))
        b.add_chiseled_blade((6.2, 5.2, 3.0), (-6.2, 17.6, 3.0), 1.5, 1.0, 3, 4, side_hint=(1.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 11.4, 4.2), (2.6, 3.0, 1.6), 4, 5, detail=0)
    _bake_item_3d("acc_warrior_emblem.png", _build_warrior_emblem, {1: r_gold, 2: r_crimson, 3: r_iron, 4: r_crimson}, {4: ((255, 236, 185), (255, 62, 74))}, {1, 3}, yaw_deg=-16.0, pitch_deg=12.0)

    def _build_banner_frame(b: OrthoPixelBuffer) -> None:
        # Miniature Ornate True 2D3D Picture Banner Frame: oak posts, stone feet, golden crossbar finials, ivory picture canvas & crimson valance!
        for sx, pid_p in ((-1.0, 1), (1.0, 2)):
            px = sx * 7.6
            b.add_faceted_prism((px, 0.8, 0.0), (px, 2.6, 0.0), 2.1, 1.7, 6, 5, pid_p)
            b.add_obb((px, 10.6, 0.0), (1.05, 8.8, 1.05), 1, pid_p + 2)
        # Royal top oak crossbar + bronze-gold spear finials + top crown
        b.add_obb((0.0, 19.6, 0.2), (9.4, 1.1, 1.1), 1, 5)
        b.add_obb((0.0, 19.6, 1.1), (8.4, 0.65, 0.65), 2, 6)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 9.0, 19.6, 0.2), (sx * 11.4, 19.6, 0.2), 1.2, 0.35, 5, 2, 7)
        b.add_faceted_icosphere((0.0, 21.0, 0.9), (1.35, 1.35, 0.9), 6, 8, detail=0)
        # Crimson velvet lower valance scallops
        b.add_obb((0.0, 4.6, -0.2), (6.8, 1.4, 0.7), 3, 9)
        for tx in (-4.4, 0.0, 4.4):
            b.add_faceted_icosphere((tx, 2.9, 0.2), (0.85, 0.95, 0.7), 2, 10, detail=0)
        # Ornate golden picture frame border + bright ivory inner art canvas with mini portrait & text lines!
        b.add_obb((0.0, 12.2, 0.5), (7.6, 6.4, 0.85), 2, 11)
        b.add_obb((0.0, 12.2, 1.35), (6.0, 4.8, 0.55), 4, 12)
        # Mini dark avatar portrait dot (top-left) + tiny crisp text bars (center/bottom) so it reads unmistakably as a Picture Banner!
        b.add_faceted_icosphere((-3.2, 14.4, 2.1), (1.45, 1.45, 0.65), 7, 13, detail=0)
        b.add_obb((1.6, 14.4, 2.05), (2.4, 0.65, 0.4), 7, 14)
        b.add_obb((0.0, 11.4, 2.05), (4.4, 0.55, 0.4), 7, 15)
        b.add_obb((-0.6, 9.4, 2.05), (3.8, 0.55, 0.4), 7, 16)
    r_ivory_card = make_6tone_ramp("#b8b0a2", "#cfc8ba", "#e3ddd0", "#f0ebe0", "#f8f5ed", "#fffdf7")
    _bake_item_3d(
        "item_banner_frame.png",
        _build_banner_frame,
        {1: r_wood, 2: r_gold, 3: r_crimson, 4: r_ivory_card, 5: r_ashlar_poly, 6: r_cyan, 7: r_dark_iron},
        {6: ((212, 252, 255), (68, 212, 248))},
        {2, 7},
        yaw_deg=-14.0,
        pitch_deg=10.0,
    )

    def _build_courage_eggplant_icon(b: OrthoPixelBuffer) -> None:
        # Chubby Teary-Eyed Baby Courage Plush Icon + Cute Mini Golden Bell Charm!
        b.add_faceted_icosphere((0.0, 10.2, -0.3), (7.6, 6.8, 6.8), 1, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((0.0, 7.6, 5.2), (3.6, 2.2, 2.3), 1, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((-1.8, 7.2, 5.4), (2.1, 1.7, 1.9), 1, 1, detail=1, jitter=0.0)
        b.add_faceted_icosphere((1.8, 7.2, 5.4), (2.1, 1.7, 1.9), 1, 1, detail=1, jitter=0.0)
        # Solid jet-black rounded oval button nose
        b.add_faceted_icosphere((0.0, 8.6, 7.1), (1.85, 1.15, 1.25), 2, 4, detail=2, jitter=0.0)
        # Huge wide-set round white eyes + large dark boba pupils + glistening cyan tear pool
        for sx in (-3.2, 3.2):
            b.add_faceted_icosphere((sx, 11.6, 5.4), (2.5, 2.6, 1.4), 4, 6 if sx < 0 else 7, detail=1, jitter=0.0)
            b.add_faceted_icosphere((sx, 11.6, 6.6), (1.35, 1.45, 0.8), 2, 8 if sx < 0 else 9, detail=1, jitter=0.0)
            b.add_faceted_icosphere((sx, 9.7, 6.4), (1.45, 0.55, 0.7), 5, 16 if sx < 0 else 17, detail=0, jitter=0.0)
        # Sweeping curved solid-black ribbon ears
        for sx, pid_e in ((-1.0, 10), (1.0, 13)):
            b.add_faceted_prism((sx * 3.8, 15.0, -0.2), (sx * 7.2, 16.8, -0.4), 0.78, 0.90, 6, 2, pid_e)
            b.add_faceted_prism((sx * 7.2, 16.8, -0.4), (sx * 10.2, 19.0, -0.5), 0.90, 1.20, 6, 2, pid_e)
            b.add_faceted_icosphere((sx * 10.2, 19.0, -0.5), (1.9, 1.1, 1.2), 2, pid_e, detail=1, jitter=0.0)
        # Cute miniature golden bell on a short black strap under chin!
        b.add_faceted_prism((1.4, 5.4, 5.2), (4.0, 3.8, 6.2), 0.55, 0.50, 6, 2, 18)
        b.add_faceted_icosphere((5.2, 3.1, 6.6), (2.0, 1.8, 1.8), 3, 19, detail=1, jitter=0.0)
    r_courage_pink = make_6tone_ramp("#6b459c", "#956cd1", "#bf8ee6", "#ec9ad8", "#ffb5e4", "#ffdcf4")
    r_courage_black = make_6tone_ramp("#08060c", "#110d18", "#1e182b", "#302642", "#473961", "#645385")
    r_courage_bell = make_6tone_ramp("#6e4412", "#a86c1e", "#de9a2e", "#f7c74f", "#ffeb8f", "#ffffff")
    r_courage_white = make_6tone_ramp("#9aa8c7", "#c4d0eb", "#e4ecfc", "#f5f8ff", "#ffffff", "#ffffff")
    r_courage_tear = make_6tone_ramp("#4692d4", "#6cb6f2", "#96d6ff", "#c4ebff", "#e8f8ff", "#ffffff")
    _bake_item_3d(
        "skin_courage_eggplant.png",
        _build_courage_eggplant_icon,
        {1: r_courage_pink, 2: r_courage_black, 3: r_courage_bell, 4: r_courage_white, 5: r_courage_tear},
        {},
        {2, 3, 5},
        yaw_deg=-18.0,
        pitch_deg=12.0,
    )

    def _build_summon_terraprisma_icon(b: OrthoPixelBuffer) -> None:
        # Wuxia + Terraria 1.4 Celestial Prismatic Jian Summoner Sword (32x32 icon, slender blade + lotus guard + flowing silk pommel tassels!)
        R_d = rot_z(-38.0)
        def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = R_d @ np.array([x, y - 10.5, z], dtype=np.float32)
            return (float(v[0]), float(v[1] + 10.5), float(v[2]))
        # Fluttering twin silk pommel ribbons
        b.add_faceted_prism(tp(0.0, 2.0, -0.2), tp(-3.6, -0.8, -0.2), 0.72, 0.45, 4, 4, 10)
        b.add_faceted_prism(tp(-3.6, -0.8, -0.2), tp(-5.8, -2.2, -0.2), 0.55, 0.30, 4, 3, 11)
        b.add_faceted_prism(tp(0.0, 2.0, -0.2), tp(2.6, -0.6, -0.2), 0.68, 0.40, 4, 3, 12)
        # Pommel pearl + slender golden hilt
        b.add_faceted_icosphere(tp(0.0, 2.2, 0.0), (1.45, 1.65, 1.4), 4, 1, detail=0, jitter=0.0, local_rot=R_d)
        b.add_faceted_prism(tp(0.0, 3.0, 0.0), tp(0.0, 7.2, 0.0), 0.95, 0.88, 6, 1, 2)
        # Ornate Wuxia Lotus-Phoenix Winged Golden Crossguard
        for sx in (-1.0, 1.0):
            b.add_faceted_prism(tp(0.0, 7.3, 0.0), tp(sx * 3.9, 8.6, 0.0), 1.15, 0.72, 5, 1, 3)
            b.add_faceted_prism(tp(sx * 3.7, 8.5, 0.0), tp(sx * 6.0, 11.4, 0.0), 0.85, 0.28, 5, 1, 4)
            b.add_faceted_prism(tp(sx * 2.4, 7.1, 0.0), tp(sx * 4.2, 5.4, 0.0), 0.62, 0.24, 4, 1, 13)
        # Center rainbow prism lotus jewel
        b.add_faceted_icosphere(tp(0.0, 8.0, 0.65), (1.55, 1.95, 1.4), 4, 5, detail=0, jitter=0.0, local_rot=R_d)
        # Slender Aristocratic Wuxia Celestial Jian Blade + Luminous Fuller
        b.add_chiseled_blade(tp(0.0, 8.8, 0.0), tp(0.0, 22.8, 0.0), 2.55, 1.05, 2, 6, side_hint=(1.0, 0.0, 0.0))
        b.add_chiseled_blade(tp(0.0, 9.6, 0.55), tp(0.0, 21.4, 0.45), 1.22, 0.78, 3, 7, side_hint=(1.0, 0.0, 0.0))
        # Twin floating prismatic starlight spirit-motes flanking blade
        b.add_faceted_icosphere(tp(-4.3, 15.2, 0.2), (0.95, 1.65, 0.9), 4, 8, detail=0, jitter=0.0, local_rot=R_d)
        b.add_faceted_icosphere(tp(4.2, 14.5, 0.2), (0.95, 1.65, 0.9), 3, 9, detail=0, jitter=0.0, local_rot=R_d)
    r_tp_gold = make_6tone_ramp("#6e4412", "#a86c1e", "#de9a2e", "#f7c74f", "#ffeb8f", "#ffffff")
    r_tp_prism = make_6tone_ramp("#3b3a94", "#5e62d4", "#70b4ff", "#94f2ff", "#e8fbff", "#ffffff")
    r_tp_core = make_6tone_ramp("#ff7ae0", "#ffa8f0", "#ffd9fb", "#ffffff", "#ffffff", "#ffffff")
    r_tp_gem = make_6tone_ramp("#1878b8", "#38b8ff", "#88f0ff", "#e4ffff", "#ffffff", "#ffffff")
    _bake_item_3d(
        "summon_terraprisma.png",
        _build_summon_terraprisma_icon,
        {1: r_tp_gold, 2: r_tp_prism, 3: r_tp_core, 4: r_tp_gem},
        {3: ((255, 246, 255), (255, 118, 224)), 4: ((228, 255, 255), (84, 228, 255))},
        {1, 2},
        yaw_deg=-10.0,
        pitch_deg=8.0,
    )


# ==============================================================================
# 3B. TRUE 2D3D PIXEL-PBR HELD TOOLS / ITEMS & 7-SKIN 3-LAYER GRIPPING HANDS
# ==============================================================================
# Deterministic 8x6 base item table (all 45 GameData.ITEMS!) baked across 4 3D angle bands (8x24 of 48x48 = 384x1152):
# Hold/Carry Postures: "tool" (diagonal combat/mine), "raised" (torch/staff/wand), "carry" (1-hand palm cradle), "heavy" (2-hand brace)
HELD_ITEM_SLOTS: list[tuple[str, str]] = [
    # Row 0 (0..7): Shafted tools, weapons, staff & handheld torch (grip pivot at px (24, 36))
    ("pickaxe_copper", "tool"),
    ("pickaxe_iron", "tool"),
    ("pickaxe_aether", "tool"),
    ("sword_explorer", "tool"),
    ("sword_rune", "tool"),
    ("sword_bloodmoon", "tool"),
    ("staff_starlight", "raised"),
    ("item_torch", "raised"),
    # Row 1 (8..15): Hero charms/relics, armor & 3D station miniatures
    ("skin_chiikawa", "raised"),
    ("skin_usagi", "raised"),
    ("skin_unicorn", "raised"),
    ("skin_purin", "carry"),
    ("skin_hachiware", "carry"),
    ("armor_vanguard", "heavy"),
    ("item_workbench", "heavy"),
    ("item_furnace", "heavy"),
    # Row 2 (16..23): Structures, consumables, summon & raw materials (grip pivot at px (24, 31))
    ("item_brick", "heavy"),
    ("item_potion_heal", "carry"),
    ("item_boss_idol", "carry"),
    ("item_wood", "heavy"),
    ("item_stone", "heavy"),
    ("item_gel", "carry"),
    ("item_lens", "carry"),
    ("item_ore_copper", "carry"),
    # Row 3 (24..31): Ores, crystals, bars, boss core & mana potion
    ("item_ore_iron", "carry"),
    ("item_ore_crimson", "carry"),
    ("item_crystal_aether", "carry"),
    ("item_bar_copper", "carry"),
    ("item_bar_iron", "carry"),
    ("item_bar_aether", "carry"),
    ("item_core_crimson", "carry"),
    ("item_potion_mana", "carry"),
    # Row 4 (32..39): Full 3-Piece Armor Sets (Copper Explorer, Dragonblood Vanguard, Aether Starlight)
    ("helm_copper", "carry"),
    ("chest_copper", "heavy"),
    ("greaves_copper", "carry"),
    ("helm_vanguard", "carry"),
    ("greaves_vanguard", "carry"),
    ("helm_aether", "carry"),
    ("chest_aether", "heavy"),
    ("greaves_aether", "carry"),
    # Row 5 (40..45): 5 Playable Accessories + Placeable Picture Banner Frame
    ("acc_hermes_boots", "carry"),
    ("acc_cloud_bottle", "carry"),
    ("acc_dash_shield", "heavy"),
    ("acc_mana_flower", "carry"),
    ("acc_warrior_emblem", "carry"),
    ("item_banner_frame", "heavy"),
    ("skin_courage_eggplant", "carry"),
    ("summon_terraprisma", "raised"),
]

# Deterministic 11-skin order shared by fp_hands_2d3d (8x33 of 64x64) & tp_grips_2d3d (8x165 of 48x48):
SKIN_HAND_ORDER: list[str] = [
    "hero_unicorn",
    "hero_chiikawa",
    "hero_hachiware",
    "hero_usagi",
    "hero_purin",
    "hero_wanderer",
    "hero_vanguard",
    "hero_courage_eggplant",
    "hero_tapi_potato",
    "hero_lollipop_kid",
    "hero_propeller_hamster",
]


def bake_2d3d_held_items_and_hands(hands_only: bool = False) -> dict[str, dict[str, Image.Image]]:
    """
    Bake synchronized True 2D3D Pixel-PBR texture trios (Albedo + 3D Normal + Selective Inner Emissive) for:
      1) assets/items/held_items_2d3d_{albedo,normal,emissive}.png (8x24 of 48x48 = 384x1152) — all 45 items x 4 3D angle bands
      2) assets/items/fp_hands_2d3d_{albedo,normal,emissive}.png   (8x21 of 64x64 = 512x1344) — 7 skins x 3 FP pitches x 4 postures (incl. 2-hand heavy!)
      3) assets/items/tp_grips_2d3d_{albedo,normal,emissive}.png   (8x105 of 48x48 = 384x5040) — 7 skins x 3 pitches x 5 yaw angles x 4 postures
    """
    out = ASSETS / "items"
    out.mkdir(parents=True, exist_ok=True)

    r_wood = make_6tone_ramp("#2b170e", "#4d2b1a", "#784528", "#a6643a", "#cf8854", "#f0b684")
    r_ash = make_6tone_ramp("#221b18", "#3d312c", "#5e4d45", "#856e62", "#ad9384", "#d6beb0")
    r_leather = make_6tone_ramp("#26120c", "#472216", "#6e3724", "#965038", "#bd7053", "#de997c")
    r_stone = make_6tone_ramp("#1d2030", "#333852", "#4f5678", "#747da6", "#a2acd4", "#d6dffa")
    r_obs = make_6tone_ramp("#170d1a", "#2b1630", "#45224a", "#66336b", "#8f4d94", "#c47dc9")
    r_copper = make_6tone_ramp("#4d2010", "#853819", "#c25a27", "#ed8842", "#ffbe73", "#fff0c2")
    r_iron = make_6tone_ramp("#283042", "#475470", "#7284a8", "#a4b8db", "#d9e6fa", "#ffffff")
    r_gold = make_6tone_ramp("#5c380e", "#99621a", "#d6962e", "#fad055", "#fff3a8", "#ffffff")
    r_cyan = make_6tone_ramp("#0d3460", "#1760a3", "#2b9ee0", "#66d6fa", "#b8f4ff", "#eefcff")
    r_cyan_core = make_6tone_ramp("#3eaee8", "#7ce6ff", "#ccfaff", "#f0ffff", "#ffffff", "#ffffff")
    r_emerald = make_6tone_ramp("#0c3828", "#166343", "#269c5f", "#52d98a", "#9ef5be", "#e8fff0")
    r_emerald_core = make_6tone_ramp("#38c982", "#7cf2b2", "#c8ffe0", "#f0fff7", "#ffffff", "#ffffff")
    r_crimson = make_6tone_ramp("#470a18", "#80142a", "#bd223d", "#eb475a", "#ff878c", "#ffd6d6")
    r_crimson_core = make_6tone_ramp("#d92b45", "#ff6268", "#ffb39e", "#ffe8d6", "#ffffff", "#ffffff")
    r_flame = make_6tone_ramp("#7a1f0e", "#bf3b15", "#ed681c", "#ffa62b", "#ffdc5e", "#fff7b8")
    r_flame_core = make_6tone_ramp("#ffad33", "#ffde66", "#fff6b8", "#ffffff", "#ffffff", "#ffffff")
    r_beret = make_6tone_ramp("#2e120e", "#4d1d16", "#732c21", "#993d2d", "#bd5642", "#d97762")
    r_glass = make_6tone_ramp("#243952", "#43678f", "#73a2cc", "#b3dcfa", "#e6f7ff", "#ffffff")
    r_chii_white = make_6tone_ramp("#8c8fae", "#b5b8d4", "#d9dcf0", "#eef0fa", "#f9faff", "#ffffff")
    r_chii_pink = make_6tone_ramp("#a64b68", "#cc6888", "#eb8ead", "#ffb5cf", "#ffd9e7", "#fff5f9")
    r_hachi_blue = make_6tone_ramp("#1f5a96", "#2c7ec4", "#44a6eb", "#6cc8fa", "#a8e2ff", "#e0f6ff")
    r_usagi_butter = make_6tone_ramp("#9c7a48", "#c4a064", "#e3c78a", "#f5e3b0", "#fcf2cf", "#fffdf0")

    # ------------------------------------------------------------------
    # PART 1: 45 True 2D3D Held Tools / Weapons / Objects x 4 Angle Bands (8x24 of 48x48 = 384x1152)
    #   Band 0 (Rows 0..5)   : Standard 3/4 Front-Level View (also used by DroppedItem!)
    #   Band 1 (Rows 6..11)  : Side / Turned Profile View (3D rotated Furnace, Workbench, Wood, Weapons)
    #   Band 2 (Rows 12..17) : High-Angle Top-Tilt (+28 deg)
    #   Band 3 (Rows 18..23) : Low-Angle Bottom-Tilt (-16 deg)
    # ------------------------------------------------------------------
    iw, ih = 48, 48
    it_alb = Image.new("RGBA", (iw * 8, ih * 24), (0, 0, 0, 0))
    it_nrm = Image.new("RGBA", (iw * 8, ih * 24), (128, 128, 255, 0))
    it_emi = Image.new("RGBA", (iw * 8, ih * 24), (0, 0, 0, 0))

    def _render_held_cell(
        idx: int,
        build_fn,
        ramps: dict[int, list[tuple[int, int, int]]],
        emissive_mats: dict | None = None,
        spec_mats: set[int] | None = None,
        yaw_deg: float = 0.0,
        pitch_deg: float = 0.0,
        foot_row: float = 5.0,
        ink: tuple[int, int, int] = (18, 14, 26),
        fire_mats: set[int] | None = None,
    ) -> None:
        if hands_only:
            return
        is_upright = foot_row < 8.0
        angle_specs = (
            (yaw_deg, pitch_deg, foot_row),
            (yaw_deg + (26.0 if is_upright else 68.0), pitch_deg + (4.0 if is_upright else 0.0), 5.0 if is_upright else 11.0),
            (yaw_deg - (10.0 if is_upright else 0.0), 22.0 if is_upright else (pitch_deg + 20.0), 7.0 if is_upright else 12.5),
            (yaw_deg + (8.0 if is_upright else 0.0), -16.0 if is_upright else (pitch_deg - 22.0), 5.0 if is_upright else 9.5),
        )
        col = idx % 8
        base_row = idx // 8
        for band_i, (b_yaw, b_pitch, b_foot) in enumerate(angle_specs):
            buf = OrthoPixelBuffer(iw, ih, pitch_deg=b_pitch, foot_row_from_bottom=b_foot)
            buf.set_camera_yaw(b_yaw)
            build_fn(buf)
            a, n, e = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats=emissive_mats or {},
                spec_mat_ids=spec_mats or set(),
                outline_ink=ink,
            )
            if fire_mats:
                import bake_placeable_stations
                a, e = bake_placeable_stations.recolor_fire_outline(a, e, buf, fire_mats)
            row = band_i * 6 + base_row
            it_alb.paste(a, (col * iw, row * ih))
            it_nrm.paste(n, (col * iw, row * ih))
            it_emi.paste(e, (col * iw, row * ih))

    # --- Upright Tools (grip center at y_cam = 6.0 -> px (24, 36)) ---
    def _upright_pickaxe(b: OrthoPixelBuffer, has_core: bool = False) -> None:
        # Pommel cap -> leather-wrapped grip (y=3..10) -> sturdy shaft up to socket (y=30)
        b.add_faceted_icosphere((0.0, 1.4, 0.0), (2.0, 1.8, 2.0), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 10.0, 0.0), 1.65, 1.65, 6, 5, 2)
        b.add_faceted_prism((0.0, 10.0, 0.0), (0.0, 29.2, 0.0), 1.50, 1.68, 6, 1, 3)
        # Reinforced collar + socket block
        b.add_faceted_prism((0.0, 26.8, 0.0), (0.0, 32.2, 0.0), 2.75, 2.55, 6, 2, 4)
        b.add_faceted_icosphere((0.0, 32.4, 0.0), (2.4, 1.8, 2.3), 2, 4, detail=0)
        # Wide, curved double-pointed 2D3D Pickaxe Head (right = forward razor point, left = counter-pick)
        # Right forward curve (+X)
        b.add_chiseled_blade((1.2, 30.2, 0.0), (8.6, 29.0, 0.0), 2.75, 1.65, 3, 5, side_hint=(0.0, 1.0, 0.0), mid_t=0.45, flare_mid=1.10)
        b.add_chiseled_blade((7.4, 29.2, 0.0), (15.4, 22.8, 0.0), 2.35, 1.35, 3, 5, side_hint=(0.45, 0.85, 0.0), mid_t=0.35, flare_mid=1.05)
        # Left counter-curve (-X)
        b.add_chiseled_blade((-1.2, 30.2, 0.0), (-8.0, 29.0, 0.0), 2.60, 1.60, 3, 6, side_hint=(0.0, 1.0, 0.0), mid_t=0.45, flare_mid=1.08)
        b.add_chiseled_blade((-6.8, 29.2, 0.0), (-13.6, 24.0, 0.0), 2.10, 1.30, 3, 6, side_hint=(-0.45, 0.85, 0.0), mid_t=0.35, flare_mid=1.02)
        if has_core:
            # Narrow inner glowing Aether crystal spine (proud in +Z -> crisp selective glow inside rich cyan blade!)
            b.add_chiseled_blade((2.4, 29.8, 1.85), (12.2, 25.2, 1.85), 1.05, 0.85, 4, 7, side_hint=(0.25, 0.9, 0.0))
            b.add_chiseled_blade((-2.2, 29.8, 1.85), (-10.6, 26.0, 1.85), 0.95, 0.85, 4, 8, side_hint=(-0.25, 0.9, 0.0))
            b.add_faceted_icosphere((0.0, 29.8, 2.4), (1.45, 1.65, 1.25), 4, 9, detail=0)

    def _upright_sword(b: OrthoPixelBuffer, blade_top: float, blade_hw: float, guard_w: float, horned: bool = False) -> None:
        # Pommel gem + wrapped grip (y=1.5..11.5, center y=6 -> px (24,36)) so crossguard clears thumb cleanly!
        b.add_faceted_icosphere((0.0, 1.2, 0.0), (2.2, 1.9, 2.1), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 1.8, 0.0), (0.0, 11.8, 0.0), 1.55, 1.65, 6, 1, 2)
        # Sculpted winged/horned crossguard at y=12.6 (gleaming crisply ABOVE the gripping thumb!)
        b.add_faceted_prism((-guard_w, 12.6, 0.0), (guard_w, 12.6, 0.0), 1.55, 1.55, 6, 2, 3)
        for sx in (-1.0, 1.0):
            tip_y = 15.8 if horned else 14.2
            b.add_chiseled_blade((sx * (guard_w - 1.0), 12.6, 0.0), (sx * (guard_w + 2.8), tip_y, 0.0), 1.55, 1.15, 2, 3, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 12.8, 1.9), (1.55, 1.75, 1.15), 4, 4, detail=0)
        # Rich 6-tone non-emissive faceted outer blade (gets crisp 1px dark outline + full metallic/crystal bevels!)
        b.add_chiseled_blade((0.0, 13.4, 0.0), (0.0, blade_top, 0.0), blade_hw, 1.65, 3, 5, side_hint=(1.0, 0.0, 0.0), mid_t=0.66, flare_mid=1.18 if horned else 1.06)
        if horned:
            # Bloodmoon asymmetric serrated dorsal barb!
            b.add_chiseled_blade((blade_hw * 0.65, 22.5, 0.0), (blade_hw * 1.45, 28.5, 0.0), 1.65, 1.10, 3, 5, side_hint=(1.0, 0.0, 0.0))
            b.add_chiseled_blade((-blade_hw * 0.65, 19.5, 0.0), (-blade_hw * 1.32, 24.8, 0.0), 1.45, 1.00, 3, 5, side_hint=(1.0, 0.0, 0.0))
        # Narrow inner glowing rune fuller core (proud at z=+1.85 in front of 1.65 ridge -> crisp inner magic glow, ZERO whitewash!)
        b.add_chiseled_blade((0.0, 15.0, 1.85), (0.0, blade_top - 4.0, 1.85), blade_hw * 0.34, 0.90, 4, 6, side_hint=(1.0, 0.0, 0.0), mid_t=0.58, flare_mid=1.05)

    def _upright_staff(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 1.4, 0.0), (1.9, 1.8, 1.9), 2, 1, detail=0)
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 23.5, 0.0), 1.50, 1.75, 6, 1, 2)
        b.add_faceted_prism((0.0, 11.4, 0.0), (0.0, 13.0, 0.0), 2.15, 2.15, 6, 2, 3)
        b.add_faceted_prism((0.0, 22.0, 0.0), (0.0, 24.8, 0.0), 2.65, 3.30, 6, 2, 4)
        # Golden twin crescent cradle horns
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 1.6, 24.2, 0.0), (sx * 6.8, 28.0, 0.0), 1.55, 1.25, 5, 2, 5)
            b.add_faceted_prism((sx * 6.8, 28.0, 0.0), (sx * 5.0, 34.4, 0.0), 1.25, 0.55, 5, 2, 5)
        # Faceted sapphire-cyan star crystal (non-emissive outer crystal + selective bright star core proud at z=+3.8!)
        b.add_faceted_icosphere((0.0, 30.8, 0.0), (4.2, 5.4, 3.4), 3, 6, detail=0)
        b.add_faceted_icosphere((0.0, 30.8, 3.6), (1.9, 2.6, 1.5), 4, 7, detail=0)

    r_ashlar_poly = make_6tone_ramp("#232033", "#38344d", "#504b69", "#6a6487", "#8881a8", "#b2abd4")
    r_dark_iron = make_6tone_ramp("#1b1d29", "#2e3245", "#484f69", "#697394", "#929ec2", "#c4d0f0")

    def _upright_torch(b: OrthoPixelBuffer) -> None:
        # Iconic Honey-Oak Torch Staff + 4-Prong Wrought-Iron Cresset Cage + Multi-Tongued Crimson-Gold-White Pixel Flame!
        b.add_faceted_prism((0.0, 1.4, 0.0), (0.0, 19.6, 0.0), 1.75, 2.25, 6, 1, 1)
        b.add_faceted_prism((0.0, 10.6, 0.0), (0.0, 12.6, 0.0), 2.55, 2.55, 8, 5, 2, phase_deg=22.5)
        b.add_faceted_prism((0.0, 18.4, 0.0), (0.0, 20.2, 0.0), 3.15, 3.35, 8, 5, 3, phase_deg=22.5)
        # Flared wrought dark-iron cresset cup + 4 curved basket prongs cradling glowing fire!
        b.add_faceted_prism((0.0, 19.8, 0.0), (0.0, 23.4, 0.0), 3.0, 5.1, 8, 2, 4, phase_deg=22.5)
        for pi in range(4):
            pa = math.radians(pi * 90.0 + 45.0)
            b.add_faceted_prism(
                (math.cos(pa) * 4.4, 22.0, math.sin(pa) * 4.4),
                (math.cos(pa) * 5.0, 26.8, math.sin(pa) * 5.0),
                0.92, 0.62, 4, 2, 5 + pi,
            )
        # Layered organic pixel flame (zero black border via warm crimson fire-rim!)
        b.add_faceted_icosphere((0.0, 26.0, 0.0), (4.4, 4.2, 4.0), 3, 12, detail=1, jitter=0.06, seed=3)
        b.add_faceted_prism((0.0, 26.2, 0.0), (0.9, 36.4, 0.0), 4.0, 0.40, 6, 3, 12)
        b.add_faceted_prism((-2.8, 25.6, 0.5), (-5.0, 32.4, 0.5), 1.8, 0.30, 5, 3, 13)
        b.add_faceted_prism((2.8, 25.6, -0.4), (4.8, 31.8, -0.4), 1.7, 0.30, 5, 3, 14)
        b.add_faceted_prism((0.0, 26.0, 1.8), (0.4, 33.0, 1.8), 2.4, 0.35, 5, 4, 15)
        b.add_faceted_icosphere((0.0, 26.4, 2.2), (1.9, 2.1, 1.4), 4, 15, detail=0)

    def _upright_sasumata(b: OrthoPixelBuffer) -> None:
        # Chiikawa pastel-pink Sasumata fork upright!
        b.add_faceted_prism((0.0, 1.6, 0.0), (0.0, 25.2, 0.0), 1.65, 1.75, 6, 1, 1)
        b.add_faceted_icosphere((0.0, 25.2, 0.0), (2.4, 2.2, 2.2), 1, 1, detail=1, jitter=0.0)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((0.0, 25.2, 0.0), (sx * 6.8, 27.6, 0.0), 1.75, 1.50, 6, 1, 2)
            b.add_faceted_prism((sx * 6.8, 27.6, 0.0), (sx * 7.6, 35.8, 0.0), 1.50, 0.95, 6, 1, 2)
            b.add_faceted_icosphere((sx * 7.6, 35.8, 0.0), (1.1, 1.1, 1.0), 1, 2, detail=0)
        b.add_faceted_icosphere((0.0, 15.0, 1.8), (3.4, 3.0, 2.4), 2, 3, detail=2, jitter=0.0)
        b.add_faceted_icosphere((-2.6, 17.6, 1.8), (1.3, 1.3, 1.1), 2, 3, detail=1, jitter=0.0)
        b.add_faceted_icosphere((2.6, 17.6, 1.8), (1.3, 1.3, 1.1), 2, 3, detail=1, jitter=0.0)

    def _upright_usagi_wand(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 1.6, 0.0), (0.0, 24.8, 0.0), 1.55, 1.75, 6, 1, 1)
        b.add_faceted_icosphere((0.0, 25.8, 0.0), (4.6, 4.0, 3.8), 2, 2, detail=2, jitter=0.0)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 1.9, 28.6, 0.0), (sx * 2.5, 36.2, 0.0), 1.85, 1.35, 6, 2, 3)
            b.add_faceted_icosphere((sx * 2.2, 32.5, 0.9), (0.85, 2.4, 0.7), 3, 3, detail=1, jitter=0.0)
        b.add_faceted_icosphere((0.0, 25.8, 2.6), (1.9, 1.9, 1.5), 4, 4, detail=0)

    def _upright_unicorn_horn(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 1.6, 0.0), (0.0, 11.0, 0.0), 2.1, 2.6, 6, 1, 1)
        b.add_faceted_icosphere((-3.2, 10.6, 1.2), (3.0, 2.4, 2.6), 2, 2, detail=1, jitter=0.0)
        b.add_faceted_icosphere((3.2, 11.4, -0.8), (2.8, 2.2, 2.4), 3, 3, detail=1, jitter=0.0)
        b.add_faceted_prism((0.0, 11.0, 0.0), (0.0, 36.4, 0.0), 4.0, 0.55, 6, 1, 4, twist_deg=55.0)
        b.add_faceted_prism((0.0, 14.5, 1.6), (0.0, 32.0, 0.8), 1.35, 0.35, 5, 4, 5)

    # Row 0 (0..7)
    _render_held_cell(0, lambda b: _upright_pickaxe(b, False), {1: r_wood, 2: r_copper, 3: r_copper, 5: r_leather}, spec_mats={2, 3})
    _render_held_cell(1, lambda b: _upright_pickaxe(b, False), {1: r_ash, 2: r_gold, 3: r_iron, 5: r_leather}, spec_mats={2, 3})
    _render_held_cell(2, lambda b: _upright_pickaxe(b, True), {1: r_gold, 2: r_gold, 3: r_cyan, 4: r_cyan_core, 5: r_obs}, {4: ((215, 252, 255), (56, 204, 245))}, {1, 2, 3})
    _render_held_cell(3, lambda b: _upright_sword(b, 37.2, 3.3, 6.4, False), {1: r_leather, 2: r_gold, 3: r_cyan, 4: r_cyan_core}, {4: ((215, 252, 255), (54, 206, 245))}, {2, 3})
    _render_held_cell(4, lambda b: _upright_sword(b, 37.8, 3.7, 7.2, False), {1: r_stone, 2: r_gold, 3: r_emerald, 4: r_emerald_core}, {4: ((215, 255, 232), (52, 224, 152))}, {2, 3})
    _render_held_cell(5, lambda b: _upright_sword(b, 38.4, 4.3, 8.2, True), {1: r_obs, 2: r_gold, 3: r_crimson, 4: r_crimson_core}, {4: ((255, 228, 198), (242, 66, 78))}, {2, 3})
    _render_held_cell(6, _upright_staff, {1: r_wood, 2: r_gold, 3: r_cyan, 4: r_cyan_core}, {4: ((220, 254, 255), (58, 214, 250))}, {2, 3})
    _render_held_cell(7, _upright_torch, {1: r_wood, 2: r_dark_iron, 3: r_flame, 4: r_flame_core, 5: r_gold, 6: r_ashlar_poly}, {4: ((255, 244, 192), (255, 142, 38))}, {2, 5}, ink=(28, 16, 18), fire_mats={3, 4})

    # Row 1 (8..15)
    _render_held_cell(8, _upright_sasumata, {1: r_chii_pink, 2: r_chii_white}, spec_mats={1}, ink=(54, 32, 26))
    _render_held_cell(9, _upright_usagi_wand, {1: r_gold, 2: r_usagi_butter, 3: r_chii_pink, 4: r_flame_core}, {4: ((255, 246, 196), (248, 194, 58))}, {1}, ink=(54, 32, 26))
    _render_held_cell(10, _upright_unicorn_horn, {1: r_gold, 2: r_chii_pink, 3: r_cyan, 4: r_flame_core}, {4: ((255, 248, 206), (246, 198, 68))}, {1})

    # --- Held Objects (48x48, foot_row=11.0, grip cradle at lower base y_cam=5.0 -> px (24, 31)) ---
    def _obj_beret(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 10.5, 0.0), (13.0, 5.2, 12.2), 1, 1, detail=2, jitter=0.0)
        b.add_faceted_prism((0.5, 15.0, 0.0), (-2.6, 20.5, 0.0), 2.3, 1.0, 6, 1, 2)
        b.add_faceted_icosphere((5.2, 12.5, 8.2), (2.8, 2.8, 2.2), 2, 3, detail=0)
    _render_held_cell(11, _obj_beret, {1: r_beret, 2: r_gold}, spec_mats={1, 2}, yaw_deg=-20.0, pitch_deg=16.0, foot_row=11.0, ink=(44, 20, 12))

    def _obj_hachiware(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 11.5, 0.0), (10.8, 8.8, 8.8), 1, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((-5.0, 15.6, 1.8), (5.2, 4.0, 5.8), 2, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((5.0, 15.6, 1.8), (5.2, 4.0, 5.8), 2, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((0.0, 17.5, -2.0), (9.4, 4.2, 5.8), 2, 1, detail=2, jitter=0.0)
        b.add_faceted_prism((-6.4, 17.2, 0.0), (-8.8, 25.4, 0.0), 4.2, 1.2, 6, 2, 1)
        b.add_faceted_prism((6.4, 17.2, 0.0), (8.8, 25.4, 0.0), 4.2, 1.2, 6, 2, 1)
        b.add_faceted_icosphere((0.0, 3.8, 4.8), (4.6, 2.2, 2.6), 2, 3, detail=1, jitter=0.0)
    _render_held_cell(12, _obj_hachiware, {1: r_chii_white, 2: r_hachi_blue}, spec_mats={2}, yaw_deg=-10.0, pitch_deg=10.0, foot_row=11.0, ink=(54, 32, 26))

    def _obj_armor(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 2.5, 0.0), (0.0, 20.5, 0.0), 8.0, 9.8, 6, 1, 1, phase_deg=30.0, scale_xz=(1.15, 0.72))
        b.add_faceted_prism((0.0, 17.0, 0.0), (0.0, 22.4, 0.0), 6.4, 5.6, 6, 2, 2)
        for sx in (-1.0, 1.0):
            b.add_faceted_icosphere((sx * 10.0, 18.6, 0.0), (5.0, 4.0, 4.5), 3, 3, detail=1, jitter=0.04)
            b.add_chiseled_blade((sx * 9.5, 20.0, 0.0), (sx * 14.2, 24.4, 0.0), 2.0, 1.3, 2, 4, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 12.6, 6.2), (2.8, 3.6, 1.8), 4, 5, detail=0)
    _render_held_cell(13, _obj_armor, {1: r_crimson, 2: r_gold, 3: r_iron, 4: r_flame_core}, {4: ((255, 236, 188), (242, 118, 48))}, {2, 3}, yaw_deg=-16.0, pitch_deg=10.0, foot_row=11.0)

    def _obj_wb(b: OrthoPixelBuffer) -> None:
        # Multi-plank honey-oak tabletop + dark-iron corner brackets + stone foot-pads + rolled blueprint + horned iron anvil + golden hammer!
        for pz, pid in ((-4.4, 1), (0.0, 2), (4.4, 3)):
            b.add_obb((0.0, 13.6, pz), (11.2, 1.9, 2.0), 1, pid)
        for lx, pid_c in ((-9.8, 4), (9.8, 5)):
            for lz in (-5.6, 5.6):
                b.add_obb((lx, 13.6, lz), (1.7, 2.2, 1.7), 4, pid_c)
        for lx in (-8.2, 8.2):
            for lz in (-4.6, 4.6):
                b.add_faceted_prism((lx, 1.2, lz), (lx, 3.6, lz), 2.4, 2.1, 6, 5, 6)
                b.add_faceted_prism((lx, 3.4, lz), (lx, 12.2, lz), 1.60, 1.60, 4, 1, 7)
        b.add_obb((0.0, 5.8, 0.0), (8.2, 1.0, 4.2), 1, 8)
        # Rolled Aether blueprint mat + golden parchment ends
        b.add_obb((-3.0, 16.0, 0.2), (4.6, 0.65, 3.5), 2, 9)
        for rx in (-7.7, 1.7):
            b.add_faceted_prism((rx, 16.2, -3.4), (rx, 16.2, 3.8), 0.95, 0.95, 6, 6, 10)
        # Horned Blacksmith Anvil on right corner
        b.add_faceted_prism((5.8, 15.6, -0.2), (5.8, 18.0, -0.2), 2.8, 1.9, 4, 4, 11, phase_deg=45.0)
        b.add_obb((6.0, 19.2, -0.2), (4.0, 1.4, 2.1), 3, 12)
        b.add_faceted_prism((9.4, 19.2, -0.2), (12.2, 19.7, -0.2), 1.5, 0.45, 5, 3, 12)
        # Front-left dark-iron screw-vise & back-left glowing craftsman brass lantern!
        b.add_obb((-5.8, 12.6, 6.8), (2.4, 1.2, 1.0), 4, 13)
        b.add_faceted_prism((-8.4, 15.4, -3.8), (-8.4, 20.6, -3.8), 1.9, 1.5, 6, 6, 14)
        b.add_faceted_icosphere((-8.4, 18.0, -3.8), (1.35, 1.7, 1.35), 7, 15, detail=0)
        b.add_faceted_prism((-8.4, 20.0, -3.8), (-8.4, 22.4, -3.8), 2.0, 0.6, 6, 4, 16)
    _render_held_cell(14, _obj_wb, {1: r_wood, 2: r_cyan, 3: r_iron, 4: r_dark_iron, 5: r_ashlar_poly, 6: r_gold, 7: r_flame_core}, {7: ((255, 240, 178), (242, 142, 34))}, spec_mats={3, 4, 6}, yaw_deg=-30.0, pitch_deg=20.0, foot_row=11.0)

    def _obj_furnace(b: OrthoPixelBuffer) -> None:
        # Chamfered Octagonal Sanctuary Stone Smelter + Side Crimson-Oak Bellows + Golden Shoulder Band + Roaring Forge Fire!
        b.add_faceted_prism((0.0, 1.2, 0.0), (0.0, 3.8, 0.0), 11.6, 11.0, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 3.6, 0.0), (0.0, 16.0, 0.0), 10.4, 9.6, 8, 1, 2, phase_deg=22.5)
        for qy, qr in ((6.8, 0), (12.2, 1)):
            for qi in range(4):
                qa = math.radians(qi * 90.0 + 45.0)
                b.add_obb((math.cos(qa) * 8.1, qy, math.sin(qa) * 8.1), (2.5, 2.0, 2.5), 1, 10 + qr * 4 + qi)
        b.add_faceted_prism((0.0, 15.6, 0.0), (0.0, 17.5, 0.0), 10.0, 9.4, 8, 5, 3, phase_deg=22.5)
        b.add_faceted_prism((0.0, 17.0, -1.0), (0.0, 24.4, -1.0), 5.1, 3.6, 6, 1, 4)
        b.add_faceted_prism((0.0, 23.6, -1.0), (0.0, 26.0, -1.0), 4.4, 4.8, 6, 2, 5)
        # Left flank oak & crimson-leather blacksmith bellows!
        b.add_faceted_icosphere((-12.4, 7.6, 0.0), (3.1, 2.4, 2.6), 6, 20, detail=1, jitter=0.05)
        b.add_obb((-12.4, 9.8, 0.0), (3.4, 0.8, 2.6), 7, 21, rot_z(16.0))
        # Dark-iron arched hearth frame + vertical grate bars + roaring pixel fire
        b.add_obb((0.0, 12.4, 8.9), (5.8, 1.3, 1.8), 2, 6)
        b.add_obb((-5.4, 7.8, 8.6), (1.2, 4.2, 1.6), 2, 6)
        b.add_obb((5.4, 7.8, 8.6), (1.2, 4.2, 1.6), 2, 6)
        b.add_faceted_icosphere((0.0, 7.8, 8.0), (4.6, 4.0, 2.6), 3, 7, detail=1, jitter=0.06)
        b.add_faceted_icosphere((0.0, 8.0, 9.4), (2.4, 2.2, 1.4), 4, 8, detail=0)
        for gx in (-2.2, 2.2):
            b.add_faceted_prism((gx, 4.2, 9.8), (gx, 11.4, 9.8), 0.62, 0.62, 4, 2, 9)
    _render_held_cell(15, _obj_furnace, {1: r_ashlar_poly, 2: r_dark_iron, 3: r_flame, 4: r_flame_core, 5: r_gold, 6: r_crimson, 7: r_wood}, {4: ((255, 240, 180), (248, 118, 34))}, {2, 5}, yaw_deg=-24.0, pitch_deg=16.0, foot_row=11.0)

    # Row 2 (16..23)
    def _obj_brick(b: OrthoPixelBuffer) -> None:
        # 45-deg Chamfered Octagonal Sanctuary Polygonal Masonry Block (matches THEME_ASHLAR placed blocks 1:1!)
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 5.0, 0.0), 12.6, 11.8, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 4.8, 0.0), (0.0, 19.6, 0.0), 11.6, 11.6, 8, 1, 2, phase_deg=22.5)
        for qy, qoff, pid_b in ((8.2, 22.5, 10), (14.8, 67.5, 18)):
            for qi in range(4):
                qa = math.radians(qi * 90.0 + qoff)
                b.add_obb((math.cos(qa) * 9.4, qy, math.sin(qa) * 9.4), (3.3, 2.5, 3.3), 1, pid_b + qi)
        b.add_faceted_prism((0.0, 19.2, 0.0), (0.0, 21.6, 0.0), 11.7, 10.6, 8, 2, 3, phase_deg=22.5)
        b.add_faceted_prism((0.0, 21.4, 0.0), (0.0, 23.8, 0.0), 10.4, 9.4, 8, 1, 4, phase_deg=22.5)
        b.add_faceted_prism((0.0, 23.6, 0.0), (0.0, 24.4, 0.0), 4.4, 4.4, 8, 3, 5, phase_deg=22.5)
    _render_held_cell(16, _obj_brick, {1: r_ashlar_poly, 2: r_gold, 3: r_cyan}, spec_mats={2, 3}, yaw_deg=-24.0, pitch_deg=20.0, foot_row=11.0)

    def _obj_potion(b: OrthoPixelBuffer) -> None:
        # Rich ruby liquid flask (non-emissive outer liquid + small glowing heart bubble -> crisp pixel outline, ZERO whitewash!)
        b.add_faceted_icosphere((0.0, 9.0, 0.0), (9.2, 8.8, 9.0), 1, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((-2.6, 11.4, 7.6), (2.2, 2.8, 1.4), 2, 2, detail=1, jitter=0.0)
        b.add_faceted_icosphere((1.6, 8.2, 8.8), (2.2, 2.4, 1.4), 4, 3, detail=0)
        b.add_faceted_prism((0.0, 16.0, 0.0), (0.0, 21.6, 0.0), 3.6, 4.4, 6, 2, 4)
        b.add_faceted_prism((0.0, 21.0, 0.0), (0.0, 25.2, 0.0), 2.9, 3.4, 6, 3, 5)
    _render_held_cell(17, _obj_potion, {1: r_crimson, 2: r_glass, 3: r_wood, 4: r_crimson_core}, {4: ((255, 200, 215), (235, 68, 92))}, {1, 2}, yaw_deg=-18.0, pitch_deg=12.0, foot_row=11.0)

    def _obj_idol(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 18.0, 0.0), 7.8, 8.6, 8, 1, 1, phase_deg=22.5)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 5.6, 15.8, 0.0), (sx * 12.6, 25.6, 0.0), 2.7, 0.75, 5, 2, 2)
        b.add_faceted_icosphere((0.0, 11.0, 7.6), (3.4, 4.2, 2.2), 3, 3, detail=0)
        b.add_faceted_icosphere((0.0, 11.0, 9.0), (1.6, 2.2, 1.2), 4, 4, detail=0)
    _render_held_cell(18, _obj_idol, {1: r_obs, 2: r_gold, 3: r_crimson, 4: r_crimson_core}, {4: ((255, 224, 188), (240, 56, 72))}, {1, 2}, yaw_deg=-18.0, pitch_deg=12.0, foot_row=11.0)

    def _obj_wood(b: OrthoPixelBuffer) -> None:
        # 3 crisp bundled 2D3D oak logs with golden wood-grain rings + leather twine wrap (replaces old ugly 3D barrel!)
        for cx, cy in ((-5.2, 6.2), (5.2, 6.2), (0.0, 13.8)):
            b.add_faceted_prism((cx - 6.8, cy, -6.2), (cx + 6.8, cy, 6.2), 4.2, 4.2, 7, 1, 1)
            b.add_faceted_prism((cx + 5.8, cy, 5.2), (cx + 7.2, cy, 6.5), 3.4, 3.4, 7, 2, 2)
        # Binding rope band around bundle center
        b.add_faceted_prism((-1.2, 1.8, -1.2), (1.2, 18.8, 1.2), 8.2, 5.4, 6, 3, 3, scale_xz=(1.2, 0.45))
    _render_held_cell(19, _obj_wood, {1: r_wood, 2: r_gold, 3: r_leather}, yaw_deg=-26.0, pitch_deg=18.0, foot_row=11.0)

    def _obj_stone(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 10.6, 0.0), (11.2, 9.0, 10.4), 1, 1, detail=1, jitter=0.22, seed=11)
        b.add_faceted_icosphere((5.8, 6.8, 5.0), (6.0, 5.0, 5.4), 1, 2, detail=0, jitter=0.18, seed=19)
    _render_held_cell(20, _obj_stone, {1: r_stone}, yaw_deg=-25.0, pitch_deg=16.0, foot_row=11.0)

    def _obj_gel(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 10.6, 0.0), (10.4, 9.4, 9.8), 1, 1, detail=1, jitter=0.10, seed=7)
        b.add_faceted_prism((0.0, 16.5, 0.0), (2.2, 24.8, -1.4), 3.4, 0.5, 6, 2, 2)
        b.add_faceted_icosphere((0.0, 11.2, 7.6), (2.2, 2.2, 1.6), 4, 3, detail=0)
    _render_held_cell(21, _obj_gel, {1: r_emerald, 2: r_cyan, 4: r_emerald_core}, {4: ((218, 255, 240), (68, 224, 174))}, {1}, yaw_deg=-22.0, pitch_deg=14.0, foot_row=11.0)

    def _obj_lens(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 11.6, 0.0), (9.6, 9.8, 9.2), 1, 1, detail=1, jitter=0.08, seed=9)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 5.6, 17.5, 0.0), (sx * 10.4, 25.4, 0.0), 2.7, 0.6, 5, 1, 2)
        b.add_faceted_icosphere((0.0, 11.6, 7.8), (4.2, 4.6, 2.4), 2, 3, detail=0)
        b.add_faceted_icosphere((0.0, 11.6, 9.2), (1.8, 2.4, 1.2), 4, 4, detail=0)
    _render_held_cell(22, _obj_lens, {1: r_obs, 2: r_crimson, 4: r_crimson_core}, {4: ((255, 222, 206), (242, 62, 92))}, {1}, yaw_deg=-18.0, pitch_deg=12.0, foot_row=11.0)

    def _obj_ore(b: OrthoPixelBuffer, has_core: bool = False) -> None:
        b.add_faceted_icosphere((0.0, 9.8, 0.0), (10.6, 8.2, 9.8), 1, 1, detail=1, jitter=0.20, seed=17)
        for p0, p1 in (((-4.8, 12.8, 4.0), (-8.4, 21.0, 6.2)), ((4.6, 13.4, 2.8), (9.2, 21.8, 4.5)), ((0.2, 14.8, -1.4), (1.4, 24.4, -2.4))):
            b.add_faceted_prism(p0, p1, 3.2, 0.75, 6, 2, 2)
        if has_core:
            b.add_faceted_icosphere((0.4, 17.2, 2.6), (2.2, 2.8, 1.8), 4, 3, detail=0)

    _render_held_cell(23, lambda b: _obj_ore(b, False), {1: r_stone, 2: r_copper}, spec_mats={2}, yaw_deg=-24.0, pitch_deg=16.0, foot_row=11.0)
    # Row 3 (24..30)
    _render_held_cell(24, lambda b: _obj_ore(b, False), {1: r_stone, 2: r_iron}, spec_mats={2}, yaw_deg=-24.0, pitch_deg=16.0, foot_row=11.0)
    _render_held_cell(25, lambda b: _obj_ore(b, True), {1: r_obs, 2: r_crimson, 4: r_crimson_core}, {4: ((255, 222, 198), (242, 60, 82))}, {2}, yaw_deg=-24.0, pitch_deg=16.0, foot_row=11.0)

    def _obj_crystal(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 1.8, 0.0), (0.8, 26.2, 0.0), 4.8, 0.65, 6, 1, 1)
        b.add_faceted_prism((-4.4, 1.8, 1.8), (-11.6, 19.2, 4.0), 3.4, 0.55, 6, 1, 2)
        b.add_faceted_prism((4.6, 1.8, -1.4), (11.2, 18.2, -3.0), 3.2, 0.55, 6, 1, 3)
        b.add_faceted_prism((0.2, 5.5, 2.8), (0.5, 21.0, 1.4), 1.6, 0.35, 5, 4, 4)
    _render_held_cell(26, _obj_crystal, {1: r_cyan, 4: r_cyan_core}, {4: ((220, 254, 255), (58, 212, 248))}, {1}, yaw_deg=-20.0, pitch_deg=14.0, foot_row=11.0)

    def _obj_bar(b: OrthoPixelBuffer, has_core: bool = False) -> None:
        b.add_faceted_prism((0.0, 4.8, 0.0), (0.0, 15.2, 0.0), 11.8, 8.6, 4, 1, 1, phase_deg=45.0, scale_xz=(1.28, 0.72))
        if has_core:
            b.add_faceted_prism((0.0, 13.8, 0.0), (0.0, 15.8, 0.0), 5.6, 4.2, 4, 4, 2, phase_deg=45.0, scale_xz=(1.22, 0.68))

    _render_held_cell(27, lambda b: _obj_bar(b, False), {1: r_copper}, spec_mats={1}, yaw_deg=-30.0, pitch_deg=24.0, foot_row=11.0)
    _render_held_cell(28, lambda b: _obj_bar(b, False), {1: r_iron}, spec_mats={1}, yaw_deg=-30.0, pitch_deg=24.0, foot_row=11.0)
    _render_held_cell(29, lambda b: _obj_bar(b, True), {1: r_cyan, 4: r_cyan_core}, {4: ((220, 254, 255), (60, 214, 248))}, {1}, yaw_deg=-30.0, pitch_deg=24.0, foot_row=11.0)

    def _obj_core(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 12.6, 0.0), (8.2, 11.2, 8.2), 1, 1, detail=0)
        b.add_faceted_icosphere((0.0, 12.6, 5.4), (3.6, 5.2, 2.4), 4, 3, detail=0)
        b.add_faceted_prism((0.0, 11.4, 0.0), (0.0, 13.8, 0.0), 12.0, 12.0, 8, 2, 2)
    _render_held_cell(30, _obj_core, {1: r_crimson, 2: r_gold, 4: r_crimson_core}, {4: ((255, 228, 196), (242, 56, 72))}, {2}, yaw_deg=-20.0, pitch_deg=16.0, foot_row=11.0)

    def _obj_potion_mana(b: OrthoPixelBuffer) -> None:
        # Faceted sapphire crystal mana flask (non-emissive outer liquid + glowing inner starlight core proud at z=+6.6!)
        b.add_faceted_prism((0.0, 2.0, 0.0), (0.0, 14.4, 0.0), 7.2, 9.2, 6, 1, 1)
        b.add_faceted_prism((0.0, 13.8, 0.0), (0.0, 18.2, 0.0), 8.8, 3.8, 6, 1, 1)
        b.add_faceted_icosphere((0.0, 9.6, 7.2), (2.5, 3.4, 1.5), 4, 2, detail=0)
        b.add_faceted_prism((0.0, 17.6, 0.0), (0.0, 22.4, 0.0), 3.6, 4.4, 6, 2, 3)
        b.add_faceted_icosphere((0.0, 24.4, 0.0), (3.5, 3.0, 3.5), 3, 4, detail=0)
    r_mana_held = make_6tone_ramp("#0d1e54", "#184196", "#287be0", "#5cc8ff", "#bef6ff", "#ffffff")
    _render_held_cell(31, _obj_potion_mana, {1: r_mana_held, 2: r_glass, 3: r_gold, 4: r_cyan_core}, {4: ((218, 252, 255), (56, 196, 255))}, {1, 2, 3}, yaw_deg=-18.0, pitch_deg=12.0, foot_row=11.0)

    # Row 4 (32..39): Armor Pieces (Copper, Vanguard, Aether)
    r_aether_plate = make_6tone_ramp("#12244a", "#1f427d", "#2e6ab5", "#4c9ee6", "#8fd4ff", "#dff7ff")

    def _obj_helm_copper(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 15.6, 0.0), (9.6, 7.6, 9.2), 1, 1, detail=1, jitter=0.02)
        b.add_faceted_prism((0.0, 5.4, 0.0), (0.0, 14.4, 0.0), 9.4, 9.6, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 13.4, 0.0), (0.0, 16.0, 0.0), 10.2, 10.2, 8, 2, 2, phase_deg=22.5)
        b.add_chiseled_blade((0.0, 5.2, 9.2), (0.0, 16.8, 9.6), 1.7, 1.2, 2, 3, side_hint=(1.0, 0.0, 0.0))
        b.add_chiseled_blade((0.0, 19.6, -2.4), (0.0, 26.0, 1.2), 1.8, 2.6, 3, 4, side_hint=(1.0, 0.0, 0.0))
    _render_held_cell(32, _obj_helm_copper, {1: r_copper, 2: r_iron, 3: r_leather}, spec_mats={1, 2}, yaw_deg=-18.0, pitch_deg=12.0, foot_row=11.0)

    def _obj_chest_copper(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 3.2, 0.0), (0.0, 20.4, 0.0), 7.6, 9.2, 6, 1, 1, phase_deg=30.0, scale_xz=(1.15, 0.72))
        b.add_faceted_prism((0.0, 5.8, 0.0), (0.0, 9.2, 0.0), 8.4, 8.4, 6, 3, 2, phase_deg=30.0, scale_xz=(1.16, 0.74))
        for sx in (-1.0, 1.0):
            b.add_faceted_icosphere((sx * 9.4, 18.2, 0.0), (4.6, 3.8, 4.2), 2, 3, detail=1, jitter=0.03)
        b.add_faceted_icosphere((0.0, 15.0, 6.2), (2.8, 2.8, 1.6), 2, 4, detail=0)
    _render_held_cell(33, _obj_chest_copper, {1: r_copper, 2: r_iron, 3: r_leather}, spec_mats={1, 2}, yaw_deg=-16.0, pitch_deg=10.0, foot_row=11.0)

    def _obj_greaves(b: OrthoPixelBuffer, has_gem: bool = False) -> None:
        b.add_faceted_prism((0.0, 17.6, 0.0), (0.0, 22.4, 0.0), 9.4, 9.8, 6, 2, 1, phase_deg=30.0, scale_xz=(1.12, 0.65))
        for sx, pid in ((-1.0, 2), (1.0, 3)):
            b.add_faceted_prism((sx * 5.0, 2.2, 0.0), (sx * 5.4, 18.6, 0.0), 3.8, 4.4, 6, 1, pid)
            b.add_faceted_icosphere((sx * 5.2, 11.4, 3.4), (3.0, 2.6, 2.0), 3 if has_gem else 2, pid + 2, detail=0)
            b.add_faceted_prism((sx * 5.0, 1.8, 0.8), (sx * 5.0, 4.8, 2.0), 4.2, 3.8, 6, 2, pid + 4)
            if has_gem:
                b.add_faceted_icosphere((sx * 5.2, 11.4, 5.0), (1.5, 1.8, 1.0), 4, pid + 6, detail=0)
    _render_held_cell(34, lambda b: _obj_greaves(b, False), {1: r_copper, 2: r_iron, 3: r_leather}, spec_mats={1, 2}, yaw_deg=-16.0, pitch_deg=10.0, foot_row=11.0)

    def _obj_helm_vanguard(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 4.6, 0.0), (0.0, 19.2, 0.0), 8.4, 9.2, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_icosphere((0.0, 19.0, 0.0), (8.8, 5.8, 8.6), 1, 1, detail=1, jitter=0.02)
        b.add_chiseled_blade((0.0, 16.8, 0.0), (0.0, 27.2, -1.4), 2.0, 3.6, 2, 2, side_hint=(1.0, 0.0, 0.0))
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 6.8, 16.4, 0.0), (sx * 13.0, 24.8, 1.0), 2.8, 0.8, 5, 2, 3)
            b.add_chiseled_blade((sx * 1.8, 11.4, 8.6), (sx * 6.4, 13.2, 7.8), 1.5, 1.1, 4, 4, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_prism((0.0, 5.0, 8.0), (0.0, 10.6, 8.2), 2.0, 1.5, 4, 3, 5)
    _render_held_cell(35, _obj_helm_vanguard, {1: r_crimson, 2: r_gold, 3: r_iron, 4: r_flame_core}, {4: ((255, 242, 190), (255, 120, 48))}, {1, 2, 3}, yaw_deg=-16.0, pitch_deg=10.0, foot_row=11.0)

    _render_held_cell(36, lambda b: _obj_greaves(b, True), {1: r_crimson, 2: r_gold, 3: r_iron, 4: r_flame_core}, {4: ((255, 242, 190), (255, 120, 48))}, {1, 2, 3}, yaw_deg=-16.0, pitch_deg=10.0, foot_row=11.0)

    def _obj_helm_aether(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 16.4, 0.0), (9.2, 7.0, 8.8), 1, 1, detail=1, jitter=0.02)
        b.add_faceted_prism((0.0, 5.2, 0.0), (0.0, 15.0, 0.0), 8.8, 9.4, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 15.0, 0.0), (0.0, 17.8, 0.0), 10.2, 10.2, 8, 2, 2, phase_deg=22.5)
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((sx * 7.8, 14.8, 0.0), (sx * 14.0, 25.8, -1.2), 2.6, 1.4, 2, 3, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 16.6, 8.8), (2.8, 3.8, 1.8), 4, 4, detail=0)
    _render_held_cell(37, _obj_helm_aether, {1: r_aether_plate, 2: r_gold, 3: r_cyan, 4: r_cyan_core}, {4: ((226, 255, 255), (66, 224, 255))}, {1, 2}, yaw_deg=-16.0, pitch_deg=10.0, foot_row=11.0)

    def _obj_chest_aether(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 3.2, 0.0), (0.0, 20.8, 0.0), 7.6, 9.4, 6, 1, 1, phase_deg=30.0, scale_xz=(1.16, 0.72))
        b.add_faceted_prism((0.0, 17.6, 0.0), (0.0, 23.0, 0.0), 6.8, 5.6, 6, 2, 2)
        for sx in (-1.0, 1.0):
            b.add_faceted_icosphere((sx * 9.6, 19.0, 0.0), (4.8, 3.8, 4.4), 2, 3, detail=1, jitter=0.02)
            b.add_chiseled_blade((sx * 9.0, 20.6, 0.0), (sx * 14.0, 25.6, 0.0), 2.0, 1.3, 3, 4, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 13.6, 6.4), (3.0, 4.0, 2.0), 4, 5, detail=0)
    _render_held_cell(38, _obj_chest_aether, {1: r_aether_plate, 2: r_gold, 3: r_cyan, 4: r_cyan_core}, {4: ((226, 255, 255), (66, 224, 255))}, {1, 2}, yaw_deg=-16.0, pitch_deg=10.0, foot_row=11.0)

    _render_held_cell(39, lambda b: _obj_greaves(b, True), {1: r_aether_plate, 2: r_gold, 3: r_cyan, 4: r_cyan_core}, {4: ((226, 255, 255), (66, 224, 255))}, {1, 2}, yaw_deg=-16.0, pitch_deg=10.0, foot_row=11.0)

    # Row 5 (40..44): 5 Playable Accessories
    def _obj_hermes_boots(b: OrthoPixelBuffer) -> None:
        for sx, z_off, pid in ((-1.0, -2.0, 1), (1.0, 2.2, 2)):
            b.add_faceted_prism((sx * 4.6, 4.8, z_off), (sx * 4.6, 17.8, z_off), 4.2, 4.6, 6, 1, pid)
            b.add_faceted_prism((sx * 4.6, 3.6, z_off), (sx * 4.6 + 4.8, 3.8, z_off + 3.4), 4.0, 3.0, 6, 1, pid)
            b.add_faceted_prism((sx * 4.6, 16.4, z_off), (sx * 4.6, 19.6, z_off), 5.0, 5.0, 6, 2, pid + 2)
        b.add_chiseled_blade((-7.4, 13.2, -1.6), (-14.2, 22.8, -2.2), 3.4, 1.3, 3, 5, side_hint=(0.0, 1.0, 0.0))
        b.add_chiseled_blade((7.4, 13.2, 2.6), (14.2, 22.8, 3.2), 3.4, 1.3, 3, 6, side_hint=(0.0, 1.0, 0.0))
    _render_held_cell(40, _obj_hermes_boots, {1: r_emerald, 2: r_gold, 3: r_chii_white}, spec_mats={1, 2}, yaw_deg=-22.0, pitch_deg=14.0, foot_row=11.0)

    def _obj_cloud_bottle(b: OrthoPixelBuffer) -> None:
        b.add_faceted_icosphere((0.0, 10.6, 0.0), (9.4, 8.8, 8.8), 1, 1, detail=1, jitter=0.0)
        b.add_faceted_prism((0.0, 17.6, 0.0), (0.0, 22.8, 0.0), 4.2, 4.8, 6, 1, 2)
        b.add_faceted_prism((0.0, 22.0, 0.0), (0.0, 26.2, 0.0), 3.4, 4.0, 6, 2, 3)
        b.add_faceted_icosphere((-2.8, 10.2, 6.6), (3.8, 3.2, 2.4), 3, 4, detail=1, jitter=0.0)
        b.add_faceted_icosphere((2.4, 11.8, 6.8), (4.0, 3.4, 2.4), 3, 5, detail=1, jitter=0.0)
        b.add_faceted_icosphere((0.0, 8.4, 7.2), (3.0, 2.4, 2.0), 4, 6, detail=0)
    _render_held_cell(41, _obj_cloud_bottle, {1: r_glass, 2: r_wood, 3: r_chii_white, 4: r_cyan_core}, {4: ((238, 255, 255), (120, 236, 255))}, {1}, yaw_deg=-16.0, pitch_deg=12.0, foot_row=11.0)

    def _obj_dash_shield(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 2.4, 0.0), (0.0, 23.4, 0.0), 5.6, 10.6, 6, 2, 1, phase_deg=30.0, scale_xz=(1.22, 0.36))
        b.add_faceted_prism((0.0, 4.4, 1.2), (0.0, 21.4, 1.2), 4.4, 8.8, 6, 1, 2, phase_deg=30.0, scale_xz=(1.18, 0.32))
        b.add_faceted_icosphere((0.0, 13.4, 4.4), (4.0, 4.4, 2.8), 3, 3, detail=0)
        b.add_faceted_icosphere((0.0, 13.4, 6.4), (2.2, 2.8, 1.5), 4, 4, detail=0)
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((sx * 8.4, 18.8, 1.2), (sx * 12.6, 22.8, 2.4), 2.0, 1.2, 3, 5, side_hint=(0.0, 1.0, 0.0))
    _render_held_cell(42, _obj_dash_shield, {1: r_crimson, 2: r_gold, 3: r_iron, 4: r_crimson_core}, {4: ((255, 236, 192), (246, 66, 78))}, {2, 3}, yaw_deg=-20.0, pitch_deg=12.0, foot_row=11.0)

    def _obj_mana_flower(b: OrthoPixelBuffer) -> None:
        for sx in (-1.0, 1.0):
            b.add_chiseled_blade((0.0, 7.2, -1.2), (sx * 13.0, 4.6, -0.4), 3.4, 1.2, 2, 1, side_hint=(0.0, 1.0, 0.0))
        for k in range(6):
            ang = math.radians(k * 60.0 + 30.0)
            px = math.cos(ang) * 9.6
            py = 14.4 + math.sin(ang) * 8.8
            b.add_chiseled_blade((0.0, 14.4, 0.0), (px, py, 2.0), 4.0, 1.4, 1, 2 + k, side_hint=(0.0, 0.0, 1.0))
        b.add_faceted_icosphere((0.0, 14.4, 3.4), (4.4, 4.4, 2.8), 3, 8, detail=0)
        b.add_faceted_icosphere((0.0, 14.4, 5.4), (2.6, 2.6, 1.8), 4, 9, detail=0)
    _render_held_cell(43, _obj_mana_flower, {1: r_mana_held, 2: r_emerald, 3: r_gold, 4: r_cyan_core}, {4: ((228, 255, 255), (72, 224, 255))}, {1, 3}, yaw_deg=-12.0, pitch_deg=14.0, foot_row=11.0)

    def _obj_warrior_emblem(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((0.0, 13.4, -2.0), (0.0, 13.4, 1.8), 11.4, 11.4, 8, 1, 1, phase_deg=22.5)
        b.add_faceted_prism((0.0, 13.4, 1.0), (0.0, 13.4, 3.0), 9.0, 9.0, 8, 2, 2, phase_deg=22.5)
        b.add_chiseled_blade((-7.6, 5.8, 3.4), (7.6, 21.0, 3.4), 1.9, 1.2, 3, 3, side_hint=(-1.0, 1.0, 0.0))
        b.add_chiseled_blade((7.6, 5.8, 3.6), (-7.6, 21.0, 3.6), 1.9, 1.2, 3, 4, side_hint=(1.0, 1.0, 0.0))
        b.add_faceted_icosphere((0.0, 13.4, 5.2), (3.2, 3.8, 2.0), 4, 5, detail=0)
    _render_held_cell(44, _obj_warrior_emblem, {1: r_gold, 2: r_crimson, 3: r_iron, 4: r_crimson_core}, {4: ((255, 236, 188), (246, 62, 74))}, {1, 3}, yaw_deg=-16.0, pitch_deg=12.0, foot_row=11.0)

    def _obj_banner_frame(b: OrthoPixelBuffer) -> None:
        # 2-Hand Carried Miniature Ornate Picture Banner Frame (oak posts, gold finials, crimson valance & ivory portrait card!)
        for sx, pid_p in ((-1.0, 1), (1.0, 2)):
            px = sx * 9.6
            b.add_faceted_prism((px, 1.0, 0.0), (px, 3.2, 0.0), 2.5, 2.1, 6, 5, pid_p)
            b.add_obb((px, 13.2, 0.0), (1.35, 11.0, 1.35), 1, pid_p + 2)
        b.add_obb((0.0, 24.4, 0.3), (11.8, 1.35, 1.4), 1, 5)
        b.add_obb((0.0, 24.4, 1.4), (10.5, 0.8, 0.8), 2, 6)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((sx * 11.4, 24.4, 0.3), (sx * 14.2, 24.4, 0.3), 1.5, 0.45, 5, 2, 7)
        b.add_faceted_icosphere((0.0, 26.2, 1.2), (1.7, 1.7, 1.1), 6, 8, detail=0)
        b.add_obb((0.0, 5.8, -0.3), (8.6, 1.8, 0.9), 3, 9)
        for tx in (-5.6, 0.0, 5.6):
            b.add_faceted_icosphere((tx, 3.6, 0.3), (1.1, 1.2, 0.9), 2, 10, detail=0)
        b.add_obb((0.0, 15.2, 0.6), (9.6, 8.0, 1.1), 2, 11)
        b.add_obb((0.0, 15.2, 1.65), (7.6, 6.2, 0.7), 4, 12)
        b.add_faceted_icosphere((-4.0, 18.0, 2.5), (1.85, 1.85, 0.85), 7, 13, detail=0)
        b.add_obb((2.0, 18.0, 2.4), (3.0, 0.8, 0.5), 7, 14)
        b.add_obb((0.0, 14.2, 2.4), (5.6, 0.7, 0.5), 7, 15)
        b.add_obb((-0.8, 11.6, 2.4), (4.8, 0.7, 0.5), 7, 16)
    r_ivory_held = make_6tone_ramp("#b8b0a2", "#cfc8ba", "#e3ddd0", "#f0ebe0", "#f8f5ed", "#fffdf7")
    _render_held_cell(
        45,
        _obj_banner_frame,
        {1: r_wood, 2: r_gold, 3: r_crimson, 4: r_ivory_held, 5: r_ashlar_poly, 6: r_cyan_core, 7: r_dark_iron},
        {6: ((214, 252, 255), (68, 212, 248))},
        {2, 7},
        yaw_deg=-14.0,
        pitch_deg=10.0,
        foot_row=11.0,
    )

    def _obj_courage_eggplant(b: OrthoPixelBuffer) -> None:
        # Chubby Teary-Eyed Baby Courage Plush Charm + Cute Mini Golden Bell (held item idx 46)
        b.add_faceted_icosphere((0.0, 11.8, -0.3), (8.6, 7.6, 7.6), 1, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((0.0, 8.8, 5.8), (4.1, 2.5, 2.6), 1, 1, detail=2, jitter=0.0)
        b.add_faceted_icosphere((-2.0, 8.3, 6.0), (2.4, 1.9, 2.1), 1, 1, detail=1, jitter=0.0)
        b.add_faceted_icosphere((2.0, 8.3, 6.0), (2.4, 1.9, 2.1), 1, 1, detail=1, jitter=0.0)
        b.add_faceted_icosphere((0.0, 10.0, 8.0), (2.1, 1.3, 1.4), 2, 4, detail=2, jitter=0.0)
        for sx in (-3.6, 3.6):
            b.add_faceted_icosphere((sx, 13.4, 6.1), (2.8, 2.9, 1.6), 4, 6 if sx < 0 else 7, detail=1, jitter=0.0)
            b.add_faceted_icosphere((sx, 13.4, 7.5), (1.5, 1.6, 0.9), 2, 8 if sx < 0 else 9, detail=1, jitter=0.0)
            b.add_faceted_icosphere((sx, 11.3, 7.3), (1.6, 0.65, 0.8), 5, 16 if sx < 0 else 17, detail=0, jitter=0.0)
        for sx, pid_e in ((-1.0, 10), (1.0, 13)):
            b.add_faceted_prism((sx * 4.3, 17.2, -0.2), (sx * 8.1, 19.2, -0.4), 0.88, 1.0, 6, 2, pid_e)
            b.add_faceted_prism((sx * 8.1, 19.2, -0.4), (sx * 11.4, 21.6, -0.5), 1.0, 1.35, 6, 2, pid_e)
            b.add_faceted_icosphere((sx * 11.4, 21.6, -0.5), (2.15, 1.25, 1.35), 2, pid_e, detail=1, jitter=0.0)
        b.add_faceted_prism((1.6, 6.2, 5.8), (4.5, 4.4, 6.8), 0.62, 0.56, 6, 2, 18)
        b.add_faceted_icosphere((5.8, 3.6, 7.4), (2.25, 2.0, 2.0), 3, 19, detail=1, jitter=0.0)
    r_crg_pk_h = make_6tone_ramp("#6b459c", "#956cd1", "#bf8ee6", "#ec9ad8", "#ffb5e4", "#ffdcf4")
    r_crg_bk_h = make_6tone_ramp("#08060c", "#110d18", "#1e182b", "#302642", "#473961", "#645385")
    r_crg_gl_h = make_6tone_ramp("#6e4412", "#a86c1e", "#de9a2e", "#f7c74f", "#ffeb8f", "#ffffff")
    r_crg_tr_h = make_6tone_ramp("#4692d4", "#6cb6f2", "#96d6ff", "#c4ebff", "#e8f8ff", "#ffffff")
    _render_held_cell(
        46,
        _obj_courage_eggplant,
        {1: r_crg_pk_h, 2: r_crg_bk_h, 3: r_crg_gl_h, 4: r_chii_white, 5: r_crg_tr_h},
        {},
        {2, 3, 5},
        yaw_deg=-18.0,
        pitch_deg=12.0,
        foot_row=10.5,
    )

    def _obj_summon_terraprisma(b: OrthoPixelBuffer) -> None:
        # Held Summoner Terraprisma Wuxia Celestial Jian (slot 47, raised posture, grip at y=12, flowing silk tassels!)
        b.add_faceted_prism((0.0, 4.0, -0.2), (-3.8, 1.4, -0.2), 0.78, 0.42, 4, 4, 10)
        b.add_faceted_prism((0.0, 4.0, -0.2), (3.4, 1.6, -0.2), 0.74, 0.38, 4, 3, 11)
        b.add_faceted_icosphere((0.0, 4.2, 0.0), (1.6, 1.8, 1.5), 4, 1, detail=0, jitter=0.0)
        b.add_faceted_prism((0.0, 5.2, 0.0), (0.0, 14.5, 0.0), 1.05, 0.98, 6, 1, 2)
        for sx in (-1.0, 1.0):
            b.add_faceted_prism((0.0, 14.8, 0.0), (sx * 4.8, 16.4, 0.0), 1.32, 0.78, 5, 1, 3)
            b.add_faceted_prism((sx * 4.6, 16.3, 0.0), (sx * 7.8, 20.0, 0.0), 0.92, 0.30, 5, 1, 4)
            b.add_faceted_prism((sx * 3.0, 14.4, 0.0), (sx * 5.0, 12.2, 0.0), 0.70, 0.25, 4, 1, 12)
        b.add_faceted_icosphere((0.0, 15.6, 0.8), (1.8, 2.25, 1.5), 4, 5, detail=0, jitter=0.0)
        b.add_chiseled_blade((0.0, 16.6, 0.0), (0.0, 40.5, 0.0), 2.95, 1.15, 2, 6, side_hint=(1.0, 0.0, 0.0))
        b.add_chiseled_blade((0.0, 17.8, 0.6), (0.0, 38.8, 0.5), 1.42, 0.85, 3, 7, side_hint=(1.0, 0.0, 0.0))
    r_tp_prism_h = make_6tone_ramp("#3b3a94", "#5e62d4", "#70b4ff", "#94f2ff", "#e8fbff", "#ffffff")
    r_tp_core_h = make_6tone_ramp("#ff7ae0", "#ffa8f0", "#ffd9fb", "#ffffff", "#ffffff", "#ffffff")
    _render_held_cell(
        47,
        _obj_summon_terraprisma,
        {1: r_gold, 2: r_tp_prism_h, 3: r_tp_core_h, 4: r_cyan_core},
        {3: ((255, 246, 255), (255, 118, 224)), 4: ((228, 255, 255), (84, 228, 255))},
        {1, 2},
    )

    if not hands_only:
        it_alb.save(out / "held_items_2d3d_albedo.png")
        it_nrm.save(out / "held_items_2d3d_normal.png")
        it_emi.save(out / "held_items_2d3d_emissive.png")
    else:
        it_alb = Image.open(out / "held_items_2d3d_albedo.png").convert("RGBA")
        it_nrm = Image.open(out / "held_items_2d3d_normal.png").convert("RGBA")
        it_emi = Image.open(out / "held_items_2d3d_emissive.png").convert("RGBA")

    # ------------------------------------------------------------------
    # PART 2 & 3: MULTI-ANGLE x 4-POSTURE x 7-SKIN 2D3D ARM CARRY & GRIP SHEETS!
    #   Columns (8):
    #     Cols 0, 1 = STYLE_TOOL   (Diagonal Combat / Mining Grip)
    #     Cols 2, 3 = STYLE_RAISED (Bent-Elbow High Lantern / Staff / Wand Hold)
    #     Cols 4, 5 = STYLE_CARRY  (1-Hand Open-Palm / Paw-Pad Cradle)
    #     Cols 6, 7 = STYLE_HEAVY  (2-Hand / Chest-Brace Heavy Block & Station Carry!)
    #   FP Rows (21 = 7 skins x 3 camera pitch bands: Level 0, Down +18, Up -14)
    #   TP Rows (105 = 7 skins x 3 CHARACTER_PITCH_BANDS x 5 Canonical Yaw Angles:
    #            FRONT, 3/4 FRONT, SIDE, 3/4 BACK [dorsal swap], BACK [dorsal swap])
    # ------------------------------------------------------------------
    r_human_skin = make_6tone_ramp("#7d4c3b", "#ad6e52", "#d69672", "#ebb38d", "#f5c8a6", "#f5c8a6")
    r_kaelen_sleeve = make_6tone_ramp("#0d1e2b", "#16354a", "#225470", "#357999", "#59a7c7", "#8ad1eb")
    r_van_crimson = make_6tone_ramp("#3d0d19", "#691628", "#9c2238", "#cc354c", "#ed5c6d", "#ff949e")
    r_van_steel = make_6tone_ramp("#1f2433", "#343d54", "#505d7d", "#7485ad", "#a4b6db", "#dce8ff")
    r_purin_fur = make_6tone_ramp("#9c6d32", "#c79444", "#ebd06b", "#fff29c", "#fffad1", "#ffffff")
    r_ham_fur = make_6tone_ramp("#8c859e", "#b3acc4", "#d9d4e6", "#f2effa", "#fcfbff", "#ffffff")
    r_ham_pink = make_6tone_ramp("#8c324a", "#ba4a67", "#e36d8b", "#ff9bb4", "#ffc9d7", "#ffeef2")
    r_rb_pink = make_6tone_ramp("#8f2d56", "#c44578", "#eb6a9d", "#ff96bf", "#ffc9de", "#ffeef5")
    r_rb_mint = make_6tone_ramp("#186b68", "#269c94", "#3dcfbe", "#7af2df", "#befcf0", "#ebfffb")

    # First-Person: 8 cols x (8 skins x 3) = 24 rows of 64x64 (512 x 1536)
    fpw, fph = 64, 64
    fp_rows_total = len(SKIN_HAND_ORDER) * 3
    fp_alb = Image.new("RGBA", (fpw * 8, fph * fp_rows_total), (0, 0, 0, 0))
    fp_nrm = Image.new("RGBA", (fpw * 8, fph * fp_rows_total), (128, 128, 255, 0))
    fp_emi = Image.new("RGBA", (fpw * 8, fph * fp_rows_total), (0, 0, 0, 0))

    # Third-Person: 8 cols x (8 skins x 15) = 120 rows of 48x48 (384 x 5760)
    tpw, tph = 48, 48
    tp_rows_total = len(SKIN_HAND_ORDER) * 15
    tp_alb = Image.new("RGBA", (tpw * 8, tph * tp_rows_total), (0, 0, 0, 0))
    tp_nrm = Image.new("RGBA", (tpw * 8, tph * tp_rows_total), (128, 128, 255, 0))
    tp_emi = Image.new("RGBA", (tpw * 8, tph * tp_rows_total), (0, 0, 0, 0))

    R_fp_grip = rot_z(15.0)     # Matches +15 deg CCW tool tilt in HeldItem2D3D
    R_fp_raised = rot_z(5.0)    # Upright lantern/staff tilt (+5 deg)
    R_fp_carry = rot_z(-6.0)    # Natural inward 1-hand open-palm cradle (-6 deg)

    def _fp_pt(rx: float, ry: float, rz: float) -> tuple[float, float, float]:
        v = R_fp_grip @ np.array([rx, ry, rz], dtype=np.float32)
        return (float(-8.0 + v[0]), float(v[1]), float(v[2]))

    def _fp_raise_pt(rx: float, ry: float, rz: float) -> tuple[float, float, float]:
        v = R_fp_raised @ np.array([rx, ry, rz], dtype=np.float32)
        return (float(-7.2 + v[0]), float(2.2 + v[1]), float(v[2]))

    def _fp_carry_pt(rx: float, ry: float, rz: float) -> tuple[float, float, float]:
        v = R_fp_carry @ np.array([rx, ry, rz], dtype=np.float32)
        return (float(-6.5 + v[0]), float(-2.2 + v[1]), float(v[2]))

    FP_PITCH_SPECS = ((0.0, 35.0), (18.0, 36.0), (-14.0, 34.0))
    # 5 Canonical Yaw Angles (0: FRONT, 1: 3/4 FRONT, 2: SIDE, 3: 3/4 BACK, 4: BACK)
    TP_YAW_SPECS = (
        (0.56, -4.2, -26.0, False),
        (0.96, -2.2, 0.0, False),
        (1.12, 0.4, 44.0, False),
        (0.92, 2.6, 92.0, True),
        (0.66, 3.8, 122.0, True),
    )

    def _add_fp_heavy_arms_pair(b_back: OrthoPixelBuffer, b_front: OrthoPixelBuffer, skin_key: str) -> None:
        """Build symmetrical Two-Handed First-Person Heavy Carry Arms with true perspective foreshortening!"""
        for side_idx, (s_x, pid_base) in enumerate(((-1.0, 10), (1.0, 40))):
            sh = (-8.0 + s_x * 18.5, -54.0, 4.4)
            mid = (-8.0 + s_x * 11.6, -22.0, 0.6)
            wri = (-8.0 + s_x * 6.8, -7.2, -1.7)
            palm = (-8.0 + s_x * 6.0, -3.6, -1.3)
            if skin_key == "hero_unicorn":
                b_back.add_faceted_prism(sh, mid, 11.0, 8.2, 10, 1, pid_base)
                b_back.add_faceted_prism(mid, wri, 8.2, 6.1, 10, 1, pid_base)
                # Twin pastel rainbow wristband stripes along foreshortened forearm
                b_back.add_faceted_prism((-8.0 + s_x * 10.4, -18.2, 0.0), (-8.0 + s_x * 9.4, -15.3, -0.4), 8.0, 7.6, 10, 4, pid_base + 1)
                b_back.add_faceted_prism((-8.0 + s_x * 9.4, -15.3, -0.4), (-8.0 + s_x * 8.4, -12.6, -0.8), 7.6, 7.2, 10, 5, pid_base + 2)
                b_back.add_faceted_prism((-8.0 + s_x * 8.4, -12.6, -0.8), (-8.0 + s_x * 7.4, -9.8, -1.3), 7.2, 6.7, 10, 6, pid_base + 3)
                b_back.add_faceted_icosphere(palm, (6.2, 4.2, 5.2), 2, pid_base + 4, detail=2, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.2, -2.6, 2.2), (-8.0 + s_x * 3.8, -3.4, 3.0), 2.0, 1.75, 8, 2, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.8, -3.4, 3.0), (1.85, 1.7, 1.8), 2, pid_base + 10, detail=1, jitter=0.0)
            elif skin_key == "hero_chiikawa":
                b_back.add_faceted_prism(sh, mid, 11.2, 8.6, 10, 1, pid_base)
                b_back.add_faceted_prism(mid, palm, 8.6, 6.7, 10, 1, pid_base)
                b_back.add_faceted_icosphere(palm, (6.8, 4.6, 5.6), 1, pid_base, detail=2, jitter=0.0)
                b_back.add_faceted_icosphere((-8.0 + s_x * 5.8, -2.6, 3.2), (3.0, 1.9, 1.5), 2, pid_base, detail=1, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.4, -2.6, 2.2), (-8.0 + s_x * 3.6, -3.6, 3.0), 2.45, 2.20, 8, 1, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.6, -3.6, 3.0), (2.30, 2.10, 2.2), 1, pid_base + 10, detail=1, jitter=0.0)
            elif skin_key == "hero_hachiware":
                # Seamless sky-blue shoulder fur -> snow-white cat forearm (shared pid_base, ZERO black seam!)
                b_back.add_faceted_prism(sh, mid, 10.8, 8.4, 10, 2, pid_base)
                b_back.add_faceted_prism(mid, palm, 8.4, 6.3, 10, 1, pid_base)
                b_back.add_faceted_icosphere(palm, (6.5, 4.4, 5.4), 1, pid_base, detail=2, jitter=0.0)
                b_back.add_faceted_icosphere((-8.0 + s_x * 5.8, -2.7, 3.1), (2.8, 1.8, 1.4), 3, pid_base, detail=1, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.2, -2.6, 2.2), (-8.0 + s_x * 3.8, -3.5, 3.0), 2.15, 1.95, 8, 1, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.8, -3.5, 3.0), (2.05, 1.90, 2.0), 1, pid_base + 10, detail=1, jitter=0.0)
            elif skin_key == "hero_usagi":
                b_back.add_faceted_prism(sh, mid, 10.2, 7.8, 10, 1, pid_base)
                b_back.add_faceted_prism(mid, palm, 7.8, 5.9, 10, 1, pid_base)
                b_back.add_faceted_icosphere(palm, (6.4, 4.2, 5.2), 1, pid_base, detail=2, jitter=0.0)
                b_back.add_faceted_icosphere((-8.0 + s_x * 5.8, -2.6, 3.1), (2.8, 1.8, 1.4), 2, pid_base, detail=1, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.2, -2.5, 2.2), (-8.0 + s_x * 3.8, -3.4, 3.0), 2.10, 1.88, 8, 1, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.8, -3.4, 3.0), (1.98, 1.85, 1.95), 1, pid_base + 10, detail=1, jitter=0.0)
            elif skin_key == "hero_purin":
                b_back.add_faceted_prism(sh, mid, 11.8, 9.2, 10, 1, pid_base)
                b_back.add_faceted_prism(mid, palm, 9.2, 7.0, 10, 1, pid_base)
                if s_x > 0.0:
                    b_back.add_faceted_icosphere((-8.0 + 12.8, -25.0, 8.2), (2.6, 2.6, 2.0), 3, pid_base + 2, detail=0, jitter=0.0)
                b_back.add_faceted_icosphere(palm, (7.0, 4.8, 5.8), 1, pid_base, detail=2, jitter=0.0)
                b_back.add_faceted_icosphere((-8.0 + s_x * 5.8, -2.6, 3.2), (2.9, 1.9, 1.5), 2, pid_base, detail=1, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.4, -2.6, 2.2), (-8.0 + s_x * 3.6, -3.6, 3.0), 2.55, 2.30, 8, 1, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.6, -3.6, 3.0), (2.40, 2.20, 2.3), 1, pid_base + 10, detail=1, jitter=0.0)
            elif skin_key == "hero_wanderer":
                b_back.add_faceted_prism(sh, mid, 10.0, 7.4, 8, 1, pid_base)
                b_back.add_faceted_prism((-8.0 + s_x * 12.2, -23.4, 0.9), (-8.0 + s_x * 10.8, -19.8, 0.3), 8.2, 7.9, 8, 1, pid_base + 1)
                b_back.add_faceted_prism((-8.0 + s_x * 10.8, -19.8, 0.2), wri, 7.2, 5.6, 8, 2, pid_base + 2)
                b_back.add_obb((-8.0 + s_x * 9.0, -14.2, 6.2), (2.6, 1.9, 1.5), 4, pid_base + 3, rot_z(-s_x * 24.0))
                b_back.add_faceted_prism(wri, palm, 5.4, 4.8, 8, 2, pid_base + 4)
                b_back.add_faceted_icosphere(palm, (6.0, 4.0, 5.0), 3, pid_base + 5, detail=1, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.0, -2.5, 2.2), (-8.0 + s_x * 3.6, -3.3, 3.0), 1.95, 1.70, 6, 3, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.6, -3.3, 3.0), (1.85, 1.68, 1.8), 3, pid_base + 10, detail=1, jitter=0.0)
            elif skin_key == "hero_vanguard":
                b_back.add_faceted_prism(sh, mid, 10.4, 7.8, 8, 1, pid_base)
                b_back.add_faceted_prism((-8.0 + s_x * 11.4, -21.0, 0.4), wri, 7.9, 6.1, 8, 2, pid_base + 1)
                b_back.add_chiseled_blade((-8.0 + s_x * 10.0, -16.2, 0.8), (-8.0 + s_x * 15.6, -10.5, 0.2), 2.1, 1.1, 4, pid_base + 2, side_hint=(0.0, 1.0, 0.0))
                b_back.add_faceted_icosphere((-8.0 + s_x * 8.8, -14.2, 6.8), (1.9, 2.1, 1.5), 5, pid_base + 3, detail=0, jitter=0.0)
                b_back.add_faceted_prism(wri, palm, 5.7, 5.0, 8, 3, pid_base + 4)
                b_back.add_faceted_icosphere(palm, (6.2, 4.2, 5.1), 3, pid_base + 4, detail=1, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.2, -2.5, 2.2), (-8.0 + s_x * 3.6, -3.3, 3.0), 2.05, 1.78, 6, 3, pid_base + 10)
                b_front.add_obb((-8.0 + s_x * 5.8, -2.9, 3.5), (1.7, 1.1, 0.8), 4, pid_base + 10)
            elif skin_key == "hero_courage_eggplant":
                # Chubby pastel pink-lavender Baby Courage plush dog arms & 3-toed clover paws!
                b_back.add_faceted_prism(sh, mid, 9.8, 7.4, 8, 1, pid_base)
                b_back.add_faceted_prism(mid, palm, 7.4, 5.8, 8, 1, pid_base)
                b_back.add_faceted_icosphere(palm, (6.2, 4.2, 5.2), 1, pid_base, detail=2, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.0, -2.5, 2.2), (-8.0 + s_x * 3.6, -3.4, 3.0), 2.10, 1.85, 8, 1, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.6, -3.4, 3.0), (2.00, 1.82, 1.95), 1, pid_base + 10, detail=1, jitter=0.0)
            elif skin_key == "hero_tapi_potato":
                # Pink 'TAPI POTATO' snack-bag cuff shoulder -> chubby cream-yellow Tapioca plush stubby arms!
                b_back.add_faceted_prism(sh, mid, 11.4, 8.6, 10, 2, pid_base)
                b_back.add_faceted_prism(mid, palm, 8.2, 6.4, 10, 1, pid_base)
                b_back.add_faceted_icosphere(palm, (6.8, 4.6, 5.6), 1, pid_base, detail=2, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.4, -2.6, 2.2), (-8.0 + s_x * 3.6, -3.5, 3.0), 2.45, 2.20, 8, 1, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.6, -3.5, 3.0), (2.30, 2.12, 2.22), 1, pid_base + 10, detail=1, jitter=0.0)
            elif skin_key == "hero_lollipop_kid":
                # Stubby marshmallow-white chibi arms & round ball-hands (Propeller-Cap Lollipop Kid)!
                b_back.add_faceted_prism(sh, mid, 9.6, 7.2, 10, 1, pid_base)
                b_back.add_faceted_prism(mid, palm, 7.2, 5.6, 10, 1, pid_base)
                b_back.add_faceted_icosphere(palm, (6.0, 4.4, 5.2), 1, pid_base, detail=2, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.0, -2.6, 2.2), (-8.0 + s_x * 3.8, -3.5, 3.0), 2.25, 2.05, 8, 1, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.8, -3.5, 3.0), (2.15, 2.00, 2.10), 1, pid_base + 10, detail=1, jitter=0.0)
            elif skin_key == "hero_propeller_hamster":
                # Pastel-lime backpack strap shoulder -> chubby warm cream-peach mochi hamster arms & paws!
                b_back.add_faceted_prism(sh, mid, 10.6, 8.0, 10, 2, pid_base)
                b_back.add_faceted_prism(mid, palm, 8.0, 6.2, 10, 1, pid_base)
                b_back.add_faceted_icosphere(palm, (6.5, 4.6, 5.4), 1, pid_base, detail=2, jitter=0.0)
                b_back.add_faceted_icosphere((-8.0 + s_x * 5.8, -2.6, 3.1), (2.8, 1.8, 1.4), 3, pid_base, detail=1, jitter=0.0)
                b_front.add_faceted_prism((-8.0 + s_x * 8.2, -2.6, 2.2), (-8.0 + s_x * 3.8, -3.5, 3.0), 2.30, 2.08, 8, 1, pid_base + 10)
                b_front.add_faceted_icosphere((-8.0 + s_x * 3.8, -3.5, 3.0), (2.20, 2.02, 2.10), 1, pid_base + 10, detail=1, jitter=0.0)

    def _build_tp_multi_angle(
        b_back: OrthoPixelBuffer,
        b_front: OrthoPixelBuffer,
        skin_key: str,
        posture: str,
        yaw_slot: int,
    ) -> None:
        """
        True 3D multi-angle Third-Person bespoke arm & hand builder across:
          - 7 skins (all unique details preserved!)
          - 4 hold postures ('tool', 'raised', 'carry', 'heavy')
          - 5 canonical yaw slots (FRONT, 3/4 FRONT, SIDE, 3/4 BACK, BACK)
          - Dorsal Layer Swap on 3/4 BACK & BACK (arm + dorsal paw in Front, far fingertips in Back, zero backwards pads!)
        """
        x_sc, z_sh, hand_yaw, is_back = TP_YAW_SPECS[yaw_slot]
        R_h = rot_y(hand_yaw)
        arm_b = b_front if is_back else b_back
        fng_b = b_back if is_back else b_front
        z_dir = -1.0 if is_back else 1.0

        def hp(lx: float, ly: float, lz: float, off: tuple[float, float, float] = (0.0, 0.0, 0.0)) -> tuple[float, float, float]:
            v = R_h @ np.array([lx, ly, lz], dtype=np.float32)
            return (float(off[0] + v[0]), float(off[1] + v[1]), float(off[2] + v[2]))

        is_human = skin_key in ("hero_wanderer", "hero_vanguard")
        if skin_key == "hero_unicorn":
            s_len, sh_y0, r_arm, r_wri = 6.2, 2.2, 3.2, 2.6
            m_up, m_lo, m_hand, m_pad = 1, 1, 2, 2
            p_up, p_lo, p_hand = 10, 10, 12
            is_plush = True
        elif skin_key == "hero_chiikawa":
            s_len, sh_y0, r_arm, r_wri = 5.8, 2.2, 3.1, 2.9
            m_up, m_lo, m_hand, m_pad = 1, 1, 1, 2
            p_up, p_lo, p_hand = 10, 10, 10
            is_plush = True
        elif skin_key == "hero_hachiware":
            # Shared part_id=10 across sky-blue shoulder fur (2) -> white cat arm (1) = ZERO dark seam!
            s_len, sh_y0, r_arm, r_wri = 6.0, 2.5, 3.0, 2.7
            m_up, m_lo, m_hand, m_pad = 2, 1, 1, 3
            p_up, p_lo, p_hand = 10, 10, 10
            is_plush = True
        elif skin_key == "hero_usagi":
            s_len, sh_y0, r_arm, r_wri = 6.3, 2.4, 2.8, 2.6
            m_up, m_lo, m_hand, m_pad = 1, 1, 1, 2
            p_up, p_lo, p_hand = 10, 10, 10
            is_plush = True
        elif skin_key == "hero_purin":
            s_len, sh_y0, r_arm, r_wri = 6.4, 2.6, 3.4, 3.1
            m_up, m_lo, m_hand, m_pad = 1, 1, 1, 2
            p_up, p_lo, p_hand = 10, 10, 10
            is_plush = True
        elif skin_key == "hero_wanderer":
            s_len, sh_y0, r_arm, r_wri = 5.4, 6.2, 2.5, 2.2
            m_up, m_lo, m_hand, m_pad = 1, 2, 3, 3
            p_up, p_lo, p_hand = 10, 11, 12
            is_plush = False
        elif skin_key == "hero_courage_eggplant":
            # Chubby pastel pink-lavender Baby Courage plush dog arm & clover paw (seamless part_id=10)!
            s_len, sh_y0, r_arm, r_wri = 6.0, 2.3, 2.75, 2.40
            m_up, m_lo, m_hand, m_pad = 1, 1, 1, 1
            p_up, p_lo, p_hand = 10, 10, 10
            is_plush = True
        elif skin_key == "hero_tapi_potato":
            # Pink chip-bag cuff shoulder (2) -> chubby buttery cream-yellow Tapioca stubby arm & mitten (1)!
            s_len, sh_y0, r_arm, r_wri = 6.2, 2.3, 3.25, 2.95
            m_up, m_lo, m_hand, m_pad = 2, 1, 1, 3
            p_up, p_lo, p_hand = 10, 10, 10
            is_plush = True
        elif skin_key == "hero_lollipop_kid":
            # Stubby marshmallow-white chibi stick-arm & round white ball hand (seamless part_id=10)!
            s_len, sh_y0, r_arm, r_wri = 5.6, 2.0, 2.35, 2.15
            m_up, m_lo, m_hand, m_pad = 1, 1, 1, 2
            p_up, p_lo, p_hand = 10, 10, 10
            is_plush = True
        elif skin_key == "hero_propeller_hamster":
            # Pastel-lime backpack strap shoulder (2) -> chubby warm cream-peach hamster paw (1)!
            s_len, sh_y0, r_arm, r_wri = 5.6, 2.0, 2.85, 2.55
            m_up, m_lo, m_hand, m_pad = 2, 1, 1, 3
            p_up, p_lo, p_hand = 10, 10, 10
            is_plush = True
        else:  # hero_vanguard
            s_len, sh_y0, r_arm, r_wri = 5.6, 6.4, 2.7, 2.5
            m_up, m_lo, m_hand, m_pad = 1, 2, 3, 4
            p_up, p_lo, p_hand = 10, 11, 12
            is_plush = False

        seg_sides = 8 if is_plush else 6
        is_carry_mode = posture in ("carry", "heavy")
        is_heavy = posture == "heavy"
        x_mul = x_sc * (0.90 if is_heavy else 1.0)

        if posture == "tool":
            p_sh = (-s_len * x_mul, sh_y0, z_sh)
            p_el = (-0.54 * s_len * x_mul, sh_y0 * 0.28, z_sh * 0.50)
            p_wr = (-0.85 * x_mul, -0.1, -0.55 * z_dir)
            p_plm = (0.15, 0.0, -1.05 * z_dir)
        elif posture == "raised":
            # Bent-elbow high lantern/staff hold (shoulder sits lower relative to elevated hand pivot!)
            p_sh = (-s_len * x_mul, sh_y0 - 3.8, z_sh)
            p_el = (-0.64 * s_len * x_mul, -2.6 if is_human else -3.3, z_sh * 0.55 + 0.5 * z_dir)
            p_wr = (-0.95 * x_mul, -1.1, -0.45 * z_dir)
            p_plm = (0.15, 0.0, -1.05 * z_dir)
        else:
            # One-hand palm cradle ('carry') or 2-hand chest brace ('heavy')
            p_sh = (-s_len * x_mul, sh_y0 + 0.35, z_sh)
            p_el = (-0.60 * s_len * x_mul, 0.4 if is_human else -1.35, z_sh * 0.52)
            p_wr = (-1.65 * x_mul, -1.85, -0.55 * z_dir)
            p_plm = (0.20, -1.85, -0.95 * z_dir)

        # 1. Upper Arm + Elbow + Forearm with per-skin iconic details!
        arm_b.add_faceted_prism(p_sh, p_el, r_arm, (r_arm + r_wri) * 0.5, seg_sides, m_up, p_up)
        arm_b.add_faceted_prism(p_el, p_wr, (r_arm + r_wri) * 0.5, r_wri, seg_sides, m_lo, p_lo)

        if skin_key == "hero_unicorn":
            # Rainbow ribbon wristband at mid-forearm!
            rb0 = (p_el[0] * 0.55 + p_wr[0] * 0.45, p_el[1] * 0.55 + p_wr[1] * 0.45, p_el[2] * 0.55 + p_wr[2] * 0.45)
            rb1 = (p_el[0] * 0.25 + p_wr[0] * 0.75, p_el[1] * 0.25 + p_wr[1] * 0.75, p_el[2] * 0.25 + p_wr[2] * 0.75)
            arm_b.add_faceted_prism(rb0, rb1, r_wri * 1.06, r_wri * 1.02, 8, 4, 11)
        elif skin_key == "hero_vanguard":
            # Glowing crimson dragon-core gem on outer wrist guard (faces viewer cleanly on SIDE/BACK/3/4!)
            gm_x = p_el[0] * 0.45 + p_wr[0] * 0.55
            gm_y = p_el[1] * 0.45 + p_wr[1] * 0.55
            gm_z = p_el[2] * 0.45 + p_wr[2] * 0.55 + (1.7 if (yaw_slot >= 2 or is_back) else 1.2)
            arm_b.add_faceted_icosphere((gm_x, gm_y, gm_z), (1.15, 1.15, 0.95), 5, 13, detail=0, jitter=0.0)
        elif skin_key == "hero_wanderer" and yaw_slot in (1, 2, 3):
            # Gleaming bronze bracer buckle visible on outer forearm!
            bk_x = p_el[0] * 0.45 + p_wr[0] * 0.55
            bk_y = p_el[1] * 0.45 + p_wr[1] * 0.55
            bk_z = p_el[2] * 0.45 + p_wr[2] * 0.55 + 1.5
            arm_b.add_obb((bk_x, bk_y, bk_z), (1.1, 0.9, 0.7), 4, 13)

        # 2. Hand / Paw / Gauntlet + Fingers (rotates authentically across all 5 yaw angles!)
        if not is_carry_mode:
            # Gripping Palm (or Dorsal Paw/Gauntlet when is_back=True)
            pr = (3.3, 3.1, 2.7) if skin_key in ("hero_chiikawa", "hero_purin") else (2.9, 2.8, 2.5)
            arm_b.add_faceted_icosphere(p_plm, pr, m_hand, p_hand, detail=2 if is_plush else 1, jitter=0.0, local_rot=R_h)
            if skin_key == "hero_vanguard" and is_back:
                # Golden dorsal gauntlet knuckle ridge facing camera on BACK / 3/4 BACK!
                arm_b.add_obb((p_plm[0] + 0.3, p_plm[1] + 0.4, p_plm[2] + 1.6), (2.2, 1.2, 0.9), 4, 14)
            # Wrapping Fingers & Thumb (Front on front/side views; Far-side behind item on back views!)
            fz_off = 1.50 * z_dir
            if skin_key in ("hero_chiikawa", "hero_purin", "hero_usagi"):
                rad_f = 1.72 if skin_key != "hero_usagi" else 1.50
                fng_b.add_faceted_prism(hp(-2.0, 1.15, fz_off), hp(2.1, 1.15, fz_off), rad_f, rad_f * 0.94, 8, m_hand, 20)
                fng_b.add_faceted_prism(hp(-2.0, -1.15, fz_off), hp(2.1, -1.15, fz_off), rad_f * 0.96, rad_f * 0.90, 8, m_hand, 21)
                fng_b.add_faceted_icosphere(hp(-1.5, 2.35, fz_off + 0.35 * z_dir), (rad_f, rad_f * 0.90, rad_f * 0.92), m_hand, 22, detail=1, jitter=0.0)
            else:
                rad_f = 1.28 if skin_key in ("hero_hachiware", "hero_vanguard") else 1.15
                for fi, fy in enumerate((1.7, 0.0, -1.7)):
                    fng_b.add_faceted_prism(hp(-2.1, fy, fz_off), hp(2.2, fy, fz_off), rad_f, rad_f * 0.95, seg_sides, m_hand, 20 + fi)
                    if skin_key == "hero_vanguard" and not is_back:
                        fng_b.add_obb(hp(0.5, fy, fz_off + 0.95), (1.15, 0.85, 0.65), 4, 20 + fi, R_h)
                fng_b.add_faceted_icosphere(hp(-1.5, 2.35, fz_off + 0.45 * z_dir), (rad_f * 1.18, rad_f * 1.08, rad_f * 1.1), m_hand, 24, detail=1, jitter=0.0)
        else:
            # Open-Palm / Paw-Pad Cradle Shelf ('carry' & 'heavy')
            pw_x = 4.1 if skin_key in ("hero_chiikawa", "hero_purin") else 3.8
            pw_y = 2.3 if is_plush else 2.05
            arm_b.add_faceted_icosphere(p_plm, (pw_x, pw_y, 2.85), m_hand, p_hand, detail=2 if is_plush else 1, jitter=0.0, local_rot=R_h)
            if (not is_back) and (skin_key in ("hero_chiikawa", "hero_hachiware", "hero_usagi", "hero_purin")):
                # Cute inner paw-pad ONLY visible on Front / 3/4 Front / Side (NEVER flipped backward on Back views!)
                pad_pos = (0.35, -1.15, 1.25) if yaw_slot < 2 else (0.75, -1.05, 0.45)
                arm_b.add_faceted_icosphere(pad_pos, (1.80, 1.05, 0.95), m_pad, p_hand, detail=1, jitter=0.0)
            if skin_key == "hero_vanguard" and is_back:
                arm_b.add_obb((p_plm[0], p_plm[1] - 0.1, p_plm[2] + 1.5), (2.4, 1.0, 0.85), 4, 14)

            # Lower-Rim Stabilizing Thumb/Paw-Edge
            fz_c = 1.75 * z_dir
            rf_c = 1.55 if skin_key in ("hero_chiikawa", "hero_purin") else 1.32
            fng_b.add_faceted_prism(hp(-2.1, -1.9, fz_c), hp(1.5, -2.0, fz_c + 0.25 * z_dir), rf_c, rf_c * 0.92, seg_sides, m_hand, 25)
            fng_b.add_faceted_icosphere(hp(1.9, -1.75, fz_c + 0.15 * z_dir), (rf_c * 0.96, rf_c * 0.88, rf_c * 0.92), m_hand, 26, detail=1, jitter=0.0)
            if skin_key == "hero_vanguard" and not is_back:
                fng_b.add_obb(hp(-0.3, -1.9, fz_c + 0.85), (1.35, 0.85, 0.65), 4, 25, R_h)

            # Secondary Off-Hand Chest-Brace Paw/Gauntlet for HEAVY Two-Handed Carry (Front / 3/4 Front / Side)!
            if is_heavy and not is_back:
                off_sh = (-5.0 * max(0.72, x_sc), -0.6, 1.55)
                off_end = (-2.6, -1.65, 2.35)
                fng_b.add_faceted_prism(off_sh, off_end, r_wri * 0.86, r_wri * 0.78, seg_sides, m_lo if skin_key != "hero_hachiware" else 1, 30)
                fng_b.add_faceted_icosphere(off_end, (rf_c * 1.18, rf_c * 1.05, rf_c * 1.08), m_hand, 31 if not is_plush else 30, detail=1, jitter=0.0)
                if skin_key == "hero_unicorn":
                    fng_b.add_faceted_prism((-4.2 * max(0.72, x_sc), -0.95, 1.8), (-3.3 * max(0.72, x_sc), -1.3, 2.05), 2.2, 2.1, 8, 6, 32)
                elif skin_key == "hero_vanguard":
                    fng_b.add_obb((-2.6, -1.65, 3.15), (1.3, 0.9, 0.7), 4, 31)

    def _clean_fp_border_exit(
        a_im: Image.Image,
        n_im: Image.Image,
        buf: OrthoPixelBuffer,
        is_heavy: bool = False,
    ) -> tuple[Image.Image, Image.Image]:
        """Remove any accidental 1px dark outline cap right where the FP arm sleeve exits the 64x64 frame border."""
        a_arr = np.array(a_im, copy=True)
        n_arr = np.array(n_im, copy=True)
        h_c, w_c = buf.h, buf.w
        # Bottom border exit (all FP postures): prevent dark outline seal along y >= 62 where arm meets bottom edge
        for x in range(1, w_c - 1):
            if buf.mat[h_c - 2, x] > 0 and buf.mat[h_c - 1, x] == 0:
                a_arr[h_c - 1, x] = a_arr[h_c - 2, x]
                n_arr[h_c - 1, x] = n_arr[h_c - 2, x]
            elif buf.mat[h_c - 3, x] > 0 and buf.mat[h_c - 2, x] == 0 and buf.mat[h_c - 3, x - 1] > 0 and buf.mat[h_c - 3, x + 1] > 0:
                a_arr[h_c - 2, x] = a_arr[h_c - 3, x]
                a_arr[h_c - 1, x] = a_arr[h_c - 3, x]
                n_arr[h_c - 2, x] = n_arr[h_c - 3, x]
                n_arr[h_c - 1, x] = n_arr[h_c - 3, x]
        # Right border exit (1-hand FP postures): prevent dark outline seal along x >= 62 where shoulder exits right
        if not is_heavy:
            for y in range(1, h_c - 1):
                if buf.mat[y, w_c - 2] > 0 and buf.mat[y, w_c - 1] == 0:
                    a_arr[y, w_c - 1] = a_arr[y, w_c - 2]
                    n_arr[y, w_c - 1] = n_arr[y, w_c - 2]
                elif buf.mat[y, w_c - 3] > 0 and buf.mat[y, w_c - 2] == 0 and buf.mat[y - 1, w_c - 3] > 0 and buf.mat[y + 1, w_c - 3] > 0:
                    a_arr[y, w_c - 2] = a_arr[y, w_c - 3]
                    a_arr[y, w_c - 1] = a_arr[y, w_c - 3]
                    n_arr[y, w_c - 2] = n_arr[y, w_c - 3]
                    n_arr[y, w_c - 1] = n_arr[y, w_c - 3]
        return Image.fromarray(a_arr, "RGBA"), Image.fromarray(n_arr, "RGBA")

    def _bake_skin_all_angles(
        skin_idx: int,
        skin_key: str,
        ramps: dict[int, list],
        spec_set: set[int],
        skin_set: set[int],
        ink: tuple[int, int, int],
        fp_tb, fp_tf, fp_rb, fp_rf, fp_cb, fp_cf,
        emi_mats: dict | None = None,
    ) -> None:
        # 1. First-Person (8 cols x 3 pitch bands)
        for fp_b_i, (fp_p_deg, fp_foot) in enumerate(FP_PITCH_SPECS):
            fp_row = skin_idx * 3 + fp_b_i
            for col_i, fn_fp in enumerate((fp_tb, fp_tf, fp_rb, fp_rf, fp_cb, fp_cf)):
                b = OrthoPixelBuffer(fpw, fph, pitch_deg=fp_p_deg, foot_row_from_bottom=fp_foot)
                b.set_camera_yaw(0.0)
                fn_fp(b)
                a, n, e = shade_ortho_buffer(b, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_set, skin_mat_ids=skin_set, outline_ink=ink)
                if col_i in (0, 2, 4):
                    a, n = _clean_fp_border_exit(a, n, b, is_heavy=False)
                fp_alb.paste(a, (col_i * fpw, fp_row * fph))
                fp_nrm.paste(n, (col_i * fpw, fp_row * fph))
                fp_emi.paste(e, (col_i * fpw, fp_row * fph))
            # Cols 6, 7: Symmetrical Two-Handed Heavy Carry!
            bh_b = OrthoPixelBuffer(fpw, fph, pitch_deg=fp_p_deg, foot_row_from_bottom=fp_foot)
            bh_f = OrthoPixelBuffer(fpw, fph, pitch_deg=fp_p_deg, foot_row_from_bottom=fp_foot)
            bh_b.set_camera_yaw(0.0)
            bh_f.set_camera_yaw(0.0)
            _add_fp_heavy_arms_pair(bh_b, bh_f, skin_key)
            for col_i, b_h in ((6, bh_b), (7, bh_f)):
                a, n, e = shade_ortho_buffer(b_h, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_set, skin_mat_ids=skin_set, outline_ink=ink)
                if col_i == 6:
                    a, n = _clean_fp_border_exit(a, n, b_h, is_heavy=True)
                fp_alb.paste(a, (col_i * fpw, fp_row * fph))
                fp_nrm.paste(n, (col_i * fpw, fp_row * fph))
                fp_emi.paste(e, (col_i * fpw, fp_row * fph))

        # 2. Third-Person (8 cols x 3 CHARACTER_PITCH_BANDS x 5 Canonical Yaw Angles = 15 rows per skin!)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS):
            for y_slot in range(5):
                tp_row = skin_idx * 15 + p_i * 5 + y_slot
                for p_col, posture in enumerate(("tool", "raised", "carry", "heavy")):
                    b_b = OrthoPixelBuffer(tpw, tph, pitch_deg=p_deg, foot_row_from_bottom=23.0)
                    b_f = OrthoPixelBuffer(tpw, tph, pitch_deg=p_deg, foot_row_from_bottom=23.0)
                    b_b.set_camera_yaw(0.0)
                    b_f.set_camera_yaw(0.0)
                    _build_tp_multi_angle(b_b, b_f, skin_key, posture, y_slot)
                    for sub_i, buf_tp in enumerate((b_b, b_f)):
                        col_i = p_col * 2 + sub_i
                        a, n, e = shade_ortho_buffer(buf_tp, ramps, emissive_mats=emi_mats, spec_mat_ids=spec_set, skin_mat_ids=skin_set, outline_ink=ink)
                        tp_alb.paste(a, (col_i * tpw, tp_row * tph))
                        tp_nrm.paste(n, (col_i * tpw, tp_row * tph))
                        tp_emi.paste(e, (col_i * tpw, tp_row * tph))

    # ------------------------------------------------------------------
    # SKIN 0: HERO_UNICORN (Giant Pearl-Lavender Hamster Rider + Rainbow Ribbon + Rosy-Pink 4-Toed Hamster Hands!)
    # ------------------------------------------------------------------
    def _uni_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (16.5, -22.5, 1.0), 15.0, 11.4, 10, 1, 10)
        b.add_faceted_prism((16.5, -22.5, 1.0), (-1.5, -5.5, -1.6), 11.4, 7.6, 10, 1, 10)
        b.add_faceted_prism((12.5, -18.8, 0.4), (9.0, -15.4, -0.1), 10.9, 10.4, 10, 4, 11)
        b.add_faceted_prism((9.0, -15.4, -0.1), (5.8, -12.3, -0.6), 10.4, 9.8, 10, 5, 12)
        b.add_faceted_prism((5.8, -12.3, -0.6), (2.8, -9.4, -1.1), 9.8, 9.2, 10, 6, 13)
        b.add_faceted_icosphere(_fp_pt(1.2, -1.0, -1.5), (6.8, 6.2, 5.0), 2, 14, detail=2, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_icosphere(_fp_pt(-3.4, 3.2, -1.0), (3.4, 3.0, 2.8), 2, 14, detail=2, jitter=0.0, local_rot=R_fp_grip)

    def _uni_fp_tf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((3.1, 0.9, -1.3, -3.5)):
            b.add_faceted_prism(_fp_pt(-3.8, fy, 1.3), _fp_pt(3.4, fy - 0.2, 1.7), 1.55, 1.45, 8, 2, 20 + fi)
            b.add_faceted_icosphere(_fp_pt(-3.8, fy, 1.3), (1.55, 1.45, 1.5), 2, 20 + fi, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_prism(_fp_pt(-4.8, 4.5, 1.9), _fp_pt(0.6, 3.8, 2.8), 1.85, 1.55, 8, 2, 25)
        b.add_faceted_icosphere(_fp_pt(0.6, 3.8, 2.8), (1.65, 1.55, 1.65), 2, 25, detail=1, jitter=0.0, local_rot=R_fp_grip)

    def _uni_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((44.0, -54.0, 5.0), (13.0, -21.0, 1.1), 14.4, 10.6, 10, 1, 10)
        b.add_faceted_prism((13.0, -21.0, 1.1), _fp_raise_pt(2.6, -2.6, -1.6), 10.6, 7.2, 10, 1, 10)
        b.add_faceted_prism((9.6, -16.8, 0.5), (6.8, -13.2, 0.0), 10.1, 9.6, 10, 4, 11)
        b.add_faceted_prism((6.8, -13.2, 0.0), (4.0, -9.8, -0.5), 9.6, 9.0, 10, 5, 12)
        b.add_faceted_prism((4.0, -9.8, -0.5), (1.2, -6.4, -1.0), 9.0, 8.4, 10, 6, 13)
        b.add_faceted_icosphere(_fp_raise_pt(1.0, -0.8, -1.5), (6.6, 6.0, 4.9), 2, 14, detail=2, jitter=0.0, local_rot=R_fp_raised)

    def _uni_fp_rf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((3.0, 0.8, -1.4, -3.5)):
            b.add_faceted_prism(_fp_raise_pt(-3.6, fy, 1.3), _fp_raise_pt(3.3, fy - 0.1, 1.7), 1.50, 1.40, 8, 2, 20 + fi)
        b.add_faceted_prism(_fp_raise_pt(-4.6, 4.4, 1.9), _fp_raise_pt(0.6, 3.8, 2.8), 1.80, 1.52, 8, 2, 25)

    def _uni_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (17.5, -24.5, 1.1), 15.0, 11.4, 10, 1, 10)
        b.add_faceted_prism((17.5, -24.5, 1.1), _fp_carry_pt(4.5, -3.4, -1.6), 11.4, 7.3, 10, 1, 10)
        b.add_faceted_prism((13.4, -20.6, 0.5), (10.0, -17.3, 0.0), 10.8, 10.3, 10, 4, 11)
        b.add_faceted_prism((10.0, -17.3, 0.0), (6.8, -14.2, -0.5), 10.3, 9.6, 10, 5, 12)
        b.add_faceted_prism((6.8, -14.2, -0.5), (3.8, -11.4, -1.0), 9.6, 9.0, 10, 6, 13)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.2, -1.4), (9.8, 4.6, 6.2), 2, 14, detail=2, jitter=0.0, local_rot=R_fp_carry)
        for sx in (-6.6, -2.2, 2.2, 6.6):
            b.add_faceted_icosphere(_fp_carry_pt(sx, -1.0, -0.6), (2.3, 2.4, 2.2), 2, 14, detail=1, jitter=0.0, local_rot=R_fp_carry)

    def _uni_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-7.8, -1.5, 2.0), _fp_carry_pt(-1.8, -2.4, 3.0), 2.1, 1.8, 8, 2, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-1.8, -2.4, 3.0), (1.9, 1.8, 1.9), 2, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(3.8, -2.8, 2.4), (2.2, 1.8, 2.0), 2, 26, detail=1, jitter=0.0, local_rot=R_fp_carry)

    _bake_skin_all_angles(
        0, "hero_unicorn", {1: r_ham_fur, 2: r_ham_pink, 4: r_rb_pink, 5: r_gold, 6: r_rb_mint},
        {5}, {1, 2}, (26, 20, 32),
        _uni_fp_tb, _uni_fp_tf, _uni_fp_rb, _uni_fp_rf, _uni_fp_cb, _uni_fp_cf,
    )

    # ------------------------------------------------------------------
    # SKIN 1: HERO_CHIIKAWA (Pure Snow-White Plump Marshmallow Bear Arm + Cute Pink Central Bear Paw-Pad)
    # ------------------------------------------------------------------
    def _chii_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (16.0, -22.0, 1.0), 14.8, 11.4, 10, 1, 10)
        b.add_faceted_prism((16.0, -22.0, 1.0), (-3.2, -5.0, -1.6), 11.4, 8.6, 10, 1, 10)
        b.add_faceted_icosphere(_fp_pt(1.2, -1.2, -1.5), (7.8, 7.2, 5.6), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_icosphere(_fp_pt(-3.6, 3.2, -1.0), (4.0, 3.6, 3.4), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)

    def _chii_fp_tf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_pt(-3.5, 1.6, 1.3), _fp_pt(3.8, 1.3, 1.7), 2.55, 2.45, 8, 1, 20)
        b.add_faceted_icosphere(_fp_pt(-3.5, 1.6, 1.3), (2.5, 2.4, 2.3), 1, 20, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_prism(_fp_pt(-3.5, -1.8, 1.3), _fp_pt(3.6, -2.1, 1.7), 2.50, 2.40, 8, 1, 21)
        b.add_faceted_icosphere(_fp_pt(-3.5, -1.8, 1.3), (2.45, 2.35, 2.3), 1, 21, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_prism(_fp_pt(-4.6, 4.4, 1.9), _fp_pt(0.6, 3.8, 2.8), 2.45, 2.20, 8, 1, 22)
        b.add_faceted_icosphere(_fp_pt(0.6, 3.8, 2.8), (2.3, 2.1, 2.2), 1, 22, detail=1, jitter=0.0, local_rot=R_fp_grip)

    def _chii_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((44.0, -54.0, 5.0), (12.5, -20.5, 1.1), 14.2, 10.6, 10, 1, 10)
        b.add_faceted_prism((12.5, -20.5, 1.1), _fp_raise_pt(2.4, -2.4, -1.6), 10.6, 8.0, 10, 1, 10)
        b.add_faceted_icosphere(_fp_raise_pt(1.0, -1.0, -1.5), (7.4, 6.8, 5.4), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_raised)

    def _chii_fp_rf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_raise_pt(-3.4, 1.6, 1.3), _fp_raise_pt(3.6, 1.4, 1.7), 2.45, 2.35, 8, 1, 20)
        b.add_faceted_prism(_fp_raise_pt(-3.4, -1.7, 1.3), _fp_raise_pt(3.5, -1.9, 1.7), 2.40, 2.30, 8, 1, 21)
        b.add_faceted_prism(_fp_raise_pt(-4.5, 4.3, 1.9), _fp_raise_pt(0.6, 3.8, 2.8), 2.35, 2.10, 8, 1, 22)

    def _chii_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (17.0, -24.0, 1.1), 14.8, 11.4, 10, 1, 10)
        b.add_faceted_prism((17.0, -24.0, 1.1), _fp_carry_pt(4.2, -3.2, -1.6), 11.4, 7.8, 10, 1, 10)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.4, -1.5), (10.4, 5.2, 6.6), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(-0.5, -1.8, 3.8), (4.6, 2.4, 1.8), 2, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)
        for sx in (-4.4, 0.0, 4.4):
            b.add_faceted_icosphere(_fp_carry_pt(sx, 0.4, 3.2), (1.8, 1.4, 1.4), 2, 10, detail=1, jitter=0.0, local_rot=R_fp_carry)

    def _chii_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-8.2, -1.6, 2.0), _fp_carry_pt(-1.8, -2.8, 3.0), 2.55, 2.35, 8, 1, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-1.8, -2.8, 3.0), (2.45, 2.25, 2.3), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(4.5, -3.2, 2.5), (2.7, 2.2, 2.3), 1, 26, detail=1, jitter=0.0, local_rot=R_fp_carry)

    _bake_skin_all_angles(
        1, "hero_chiikawa", {1: r_chii_white, 2: r_chii_pink},
        set(), {1, 2}, (54, 32, 26),
        _chii_fp_tb, _chii_fp_tf, _chii_fp_rb, _chii_fp_rf, _chii_fp_cb, _chii_fp_cf,
    )

    # ------------------------------------------------------------------
    # SKIN 2: HERO_HACHIWARE (Snow-White Cat Arm + Seamless Lineless Sky-Blue Shoulder Fur Patch + 3 Cat Toe-Beans!)
    # ------------------------------------------------------------------
    def _hachi_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (22.5, -28.5, 1.8), 14.2, 11.4, 10, 2, 10)
        b.add_faceted_prism((22.5, -28.5, 1.8), (-3.0, -5.0, -1.6), 11.4, 8.2, 10, 1, 10)
        b.add_faceted_icosphere(_fp_pt(1.2, -1.2, -1.5), (7.4, 6.8, 5.4), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_icosphere(_fp_pt(-3.5, 3.2, -1.0), (3.8, 3.4, 3.2), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)

    def _hachi_fp_tf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((2.6, 0.0, -2.6)):
            b.add_faceted_prism(_fp_pt(-3.6, fy, 1.3), _fp_pt(3.7, fy - 0.25, 1.7), 2.05, 1.95, 8, 1, 20 + fi)
            b.add_faceted_icosphere(_fp_pt(-3.6, fy, 1.3), (2.05, 1.95, 1.95), 1, 20 + fi, detail=1, jitter=0.0, local_rot=R_fp_grip)
            b.add_faceted_icosphere(_fp_pt(3.7, fy - 0.25, 1.7), (2.05, 1.95, 1.95), 1, 20 + fi, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_prism(_fp_pt(-4.7, 4.4, 1.9), _fp_pt(0.7, 3.8, 2.8), 2.25, 1.95, 8, 1, 25)
        b.add_faceted_icosphere(_fp_pt(0.7, 3.8, 2.8), (2.05, 1.95, 2.05), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_grip)

    def _hachi_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((44.0, -54.0, 5.0), (18.0, -26.5, 1.7), 13.6, 10.6, 10, 2, 10)
        b.add_faceted_prism((18.0, -26.5, 1.7), _fp_raise_pt(2.4, -2.4, -1.6), 10.6, 7.6, 10, 1, 10)
        b.add_faceted_icosphere(_fp_raise_pt(1.0, -1.0, -1.5), (7.1, 6.5, 5.2), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_raised)

    def _hachi_fp_rf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((2.5, 0.0, -2.5)):
            b.add_faceted_prism(_fp_raise_pt(-3.5, fy, 1.3), _fp_raise_pt(3.5, fy - 0.15, 1.7), 1.95, 1.88, 8, 1, 20 + fi)
        b.add_faceted_prism(_fp_raise_pt(-4.5, 4.2, 1.9), _fp_raise_pt(0.6, 3.7, 2.8), 2.15, 1.90, 8, 1, 25)

    def _hachi_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (23.0, -30.0, 1.9), 14.2, 11.4, 10, 2, 10)
        b.add_faceted_prism((23.0, -30.0, 1.9), _fp_carry_pt(4.2, -3.2, -1.6), 11.4, 7.6, 10, 1, 10)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.4, -1.5), (10.0, 4.8, 6.4), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.0, 3.6), (3.8, 2.2, 1.6), 3, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)
        for sx, sy in ((-4.8, 0.2), (0.0, 0.8), (4.8, 0.2)):
            b.add_faceted_icosphere(_fp_carry_pt(sx, sy, 3.1), (1.8, 1.5, 1.4), 3, 10, detail=1, jitter=0.0, local_rot=R_fp_carry)

    def _hachi_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-8.0, -1.6, 2.0), _fp_carry_pt(-2.0, -2.6, 3.0), 2.25, 2.0, 8, 1, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-2.0, -2.6, 3.0), (2.15, 2.0, 2.1), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(4.2, -3.0, 2.5), (2.4, 2.0, 2.1), 1, 26, detail=1, jitter=0.0, local_rot=R_fp_carry)

    _bake_skin_all_angles(
        2, "hero_hachiware", {1: r_chii_white, 2: r_hachi_blue, 3: r_chii_pink},
        set(), {1, 2, 3}, (54, 32, 26),
        _hachi_fp_tb, _hachi_fp_tf, _hachi_fp_rb, _hachi_fp_rf, _hachi_fp_cb, _hachi_fp_cf,
    )

    # ------------------------------------------------------------------
    # SKIN 3: HERO_USAGI (Sleek Nimble Butter-Cream Bunny Arm + Oval Rabbit Paw + Soft Pink Bunny Pad!)
    # ------------------------------------------------------------------
    def _usagi_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (16.5, -22.5, 1.0), 13.6, 10.4, 10, 1, 10)
        b.add_faceted_prism((16.5, -22.5, 1.0), (-3.2, -4.8, -1.6), 10.4, 7.8, 10, 1, 10)
        b.add_faceted_icosphere(_fp_pt(1.0, -1.0, -1.5), (7.2, 6.8, 5.2), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_icosphere(_fp_pt(-3.6, 3.4, -1.0), (3.6, 3.5, 3.1), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)

    def _usagi_fp_tf(b: OrthoPixelBuffer) -> None:
        for fi, (fy, fl) in enumerate(((2.8, 3.8), (0.0, 4.1), (-2.7, 3.6))):
            b.add_faceted_prism(_fp_pt(-fl, fy, 1.3), _fp_pt(fl * 0.92, fy - 0.3, 1.7), 1.95, 1.85, 8, 1, 20 + fi)
            b.add_faceted_icosphere(_fp_pt(-fl, fy, 1.3), (1.95, 1.85, 1.9), 1, 20 + fi, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_prism(_fp_pt(-5.0, 4.6, 1.9), _fp_pt(0.9, 4.0, 2.8), 2.15, 1.85, 8, 1, 25)
        b.add_faceted_icosphere(_fp_pt(0.9, 4.0, 2.8), (2.0, 1.85, 1.95), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_grip)

    def _usagi_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((44.0, -54.0, 5.0), (13.0, -21.0, 1.1), 13.0, 9.8, 10, 1, 10)
        b.add_faceted_prism((13.0, -21.0, 1.1), _fp_raise_pt(2.4, -2.4, -1.6), 9.8, 7.2, 10, 1, 10)
        b.add_faceted_icosphere(_fp_raise_pt(0.9, -0.9, -1.5), (6.9, 6.5, 5.0), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_raised)

    def _usagi_fp_rf(b: OrthoPixelBuffer) -> None:
        for fi, (fy, fl) in enumerate(((2.7, 3.6), (0.0, 3.9), (-2.6, 3.5))):
            b.add_faceted_prism(_fp_raise_pt(-fl, fy, 1.3), _fp_raise_pt(fl * 0.90, fy - 0.2, 1.7), 1.88, 1.78, 8, 1, 20 + fi)
        b.add_faceted_prism(_fp_raise_pt(-4.8, 4.4, 1.9), _fp_raise_pt(0.8, 3.9, 2.8), 2.05, 1.80, 8, 1, 25)

    def _usagi_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (17.5, -24.5, 1.1), 13.6, 10.4, 10, 1, 10)
        b.add_faceted_prism((17.5, -24.5, 1.1), _fp_carry_pt(4.4, -3.2, -1.6), 10.4, 7.2, 10, 1, 10)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.2, -1.5), (10.4, 4.6, 6.2), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(-0.4, -1.8, 3.5), (4.4, 2.1, 1.6), 2, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)

    def _usagi_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-8.2, -1.4, 2.0), _fp_carry_pt(-1.6, -2.5, 3.0), 2.20, 1.95, 8, 1, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-1.6, -2.5, 3.0), (2.10, 1.95, 2.05), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(4.6, -2.9, 2.5), (2.4, 1.9, 2.0), 1, 26, detail=1, jitter=0.0, local_rot=R_fp_carry)

    _bake_skin_all_angles(
        3, "hero_usagi", {1: r_usagi_butter, 2: r_chii_pink},
        set(), {1, 2}, (54, 32, 26),
        _usagi_fp_tb, _usagi_fp_tf, _usagi_fp_rb, _usagi_fp_rf, _usagi_fp_cb, _usagi_fp_cf,
    )

    # ------------------------------------------------------------------
    # SKIN 4: HERO_PURIN (Extra-Chubby Custard-Yellow Pudding Puppy Arm + Caramel Clover Paw-Pad + Tiny Gold Star!)
    # ------------------------------------------------------------------
    def _purin_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (16.0, -22.0, 1.0), 15.8, 12.2, 10, 1, 10)
        b.add_faceted_prism((16.0, -22.0, 1.0), (-3.0, -5.0, -1.6), 12.2, 9.0, 10, 1, 10)
        b.add_faceted_icosphere((21.5, -27.5, 11.2), (3.0, 3.0, 2.2), 3, 12, detail=0, jitter=0.0)
        b.add_faceted_icosphere(_fp_pt(1.2, -1.2, -1.5), (8.2, 7.6, 5.8), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_icosphere(_fp_pt(-3.6, 3.4, -1.0), (4.2, 3.8, 3.5), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)

    def _purin_fp_tf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_pt(-3.4, 1.8, 1.3), _fp_pt(3.8, 1.5, 1.7), 2.70, 2.55, 8, 1, 20)
        b.add_faceted_icosphere(_fp_pt(-3.4, 1.8, 1.3), (2.65, 2.55, 2.4), 1, 20, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_prism(_fp_pt(-3.4, -1.9, 1.3), _fp_pt(3.7, -2.1, 1.7), 2.65, 2.50, 8, 1, 21)
        b.add_faceted_icosphere(_fp_pt(-3.4, -1.9, 1.3), (2.60, 2.50, 2.4), 1, 21, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_prism(_fp_pt(-4.6, 4.6, 1.9), _fp_pt(0.7, 3.9, 2.8), 2.60, 2.30, 8, 1, 22)
        b.add_faceted_icosphere(_fp_pt(0.7, 3.9, 2.8), (2.40, 2.20, 2.3), 1, 22, detail=1, jitter=0.0, local_rot=R_fp_grip)

    def _purin_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((44.0, -54.0, 5.0), (13.0, -21.0, 1.1), 15.0, 11.4, 10, 1, 10)
        b.add_faceted_prism((13.0, -21.0, 1.1), _fp_raise_pt(2.4, -2.4, -1.6), 11.4, 8.4, 10, 1, 10)
        b.add_faceted_icosphere((18.0, -26.5, 10.6), (2.8, 2.8, 2.1), 3, 12, detail=0, jitter=0.0)
        b.add_faceted_icosphere(_fp_raise_pt(1.0, -1.0, -1.5), (7.8, 7.2, 5.6), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_raised)

    def _purin_fp_rf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_raise_pt(-3.4, 1.7, 1.3), _fp_raise_pt(3.6, 1.5, 1.7), 2.55, 2.45, 8, 1, 20)
        b.add_faceted_prism(_fp_raise_pt(-3.4, -1.8, 1.3), _fp_raise_pt(3.5, -2.0, 1.7), 2.50, 2.40, 8, 1, 21)
        b.add_faceted_prism(_fp_raise_pt(-4.5, 4.4, 1.9), _fp_raise_pt(0.7, 3.8, 2.8), 2.45, 2.20, 8, 1, 22)

    def _purin_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (17.0, -24.0, 1.1), 15.8, 12.2, 10, 1, 10)
        b.add_faceted_prism((17.0, -24.0, 1.1), _fp_carry_pt(4.2, -3.2, -1.6), 12.2, 8.2, 10, 1, 10)
        b.add_faceted_icosphere((22.0, -29.0, 11.4), (3.0, 3.0, 2.2), 3, 12, detail=0, jitter=0.0)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.4, -1.5), (10.8, 5.4, 6.8), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.0, 3.8), (4.0, 2.3, 1.8), 2, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)
        for sx in (-4.4, 0.0, 4.4):
            b.add_faceted_icosphere(_fp_carry_pt(sx, 0.4, 3.4), (1.7, 1.4, 1.4), 2, 10, detail=1, jitter=0.0, local_rot=R_fp_carry)

    def _purin_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-8.2, -1.6, 2.0), _fp_carry_pt(-1.8, -2.8, 3.0), 2.75, 2.45, 8, 1, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-1.8, -2.8, 3.0), (2.6, 2.35, 2.4), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(4.6, -3.2, 2.5), (2.9, 2.3, 2.4), 1, 26, detail=1, jitter=0.0, local_rot=R_fp_carry)

    _bake_skin_all_angles(
        4, "hero_purin", {1: r_purin_fur, 2: r_beret, 3: r_gold},
        {3}, {1}, (48, 24, 14),
        _purin_fp_tb, _purin_fp_tf, _purin_fp_rb, _purin_fp_rf, _purin_fp_cb, _purin_fp_cf,
    )

    # ------------------------------------------------------------------
    # SKIN 5: HERO_WANDERER (Kaelen — Rolled Cobalt Sleeve + Strapped Leather Explorer Bracer + Bronze Buckle + Fingerless Glove!)
    # ------------------------------------------------------------------
    def _kael_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (17.5, -24.0, 1.2), 13.0, 9.4, 8, 1, 10)
        b.add_faceted_prism((18.0, -24.5, 1.4), (14.8, -21.4, 0.9), 10.2, 9.9, 8, 1, 11)
        b.add_faceted_prism((14.8, -21.4, 0.8), (3.4, -10.6, -0.8), 8.9, 7.2, 8, 2, 12)
        b.add_obb((9.8, -16.4, 7.8), (3.2, 2.2, 1.6), 4, 13, rot_z(-44.0))
        b.add_faceted_prism((3.6, -10.6, -0.9), _fp_pt(2.0, -1.5, -1.6), 6.4, 5.7, 8, 2, 14)
        b.add_faceted_icosphere(_fp_pt(0.6, -0.8, -1.5), (6.4, 6.2, 4.8), 3, 15, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_icosphere(_fp_pt(-3.6, 3.4, -1.2), (3.6, 3.4, 3.0), 3, 15, detail=1, jitter=0.0, local_rot=R_fp_grip)

    def _kael_fp_tf(b: OrthoPixelBuffer) -> None:
        for fi, (fy, f_len) in enumerate(((3.2, 4.6), (0.7, 4.9), (-1.8, 4.7), (-4.2, 4.1))):
            b.add_faceted_prism(_fp_pt(-f_len, fy, 1.4), _fp_pt(f_len * 0.88, fy - 0.4, 1.8), 1.65, 1.75, 6, 3, 20 + fi)
            b.add_faceted_icosphere(_fp_pt(-f_len, fy, 1.4), (1.75, 1.55, 1.65), 3, 20 + fi, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_obb(_fp_pt(3.0, -0.5, 2.4), (2.2, 4.8, 1.4), 2, 25, R_fp_grip)
        b.add_faceted_prism(_fp_pt(-5.6, 5.2, 2.0), _fp_pt(1.2, 4.0, 3.2), 2.15, 1.85, 6, 3, 26)
        b.add_faceted_icosphere(_fp_pt(1.2, 4.0, 3.2), (1.95, 1.80, 1.90), 3, 26, detail=1, jitter=0.0, local_rot=R_fp_grip)

    def _kael_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((44.0, -54.0, 5.0), (14.5, -22.5, 1.3), 12.6, 9.0, 8, 1, 10)
        b.add_faceted_prism((15.0, -23.0, 1.5), (12.0, -19.8, 1.0), 9.7, 9.4, 8, 1, 11)
        b.add_faceted_prism((12.0, -19.8, 0.9), (1.4, -8.2, -0.8), 8.5, 6.8, 8, 2, 12)
        b.add_obb((7.2, -14.4, 7.6), (3.0, 2.0, 1.5), 4, 13, rot_z(-36.0))
        b.add_faceted_prism((1.6, -8.4, -0.9), _fp_raise_pt(1.8, -1.4, -1.6), 6.2, 5.5, 8, 2, 14)
        b.add_faceted_icosphere(_fp_raise_pt(0.6, -0.8, -1.5), (6.2, 6.0, 4.7), 3, 15, detail=1, jitter=0.0, local_rot=R_fp_raised)

    def _kael_fp_rf(b: OrthoPixelBuffer) -> None:
        for fi, (fy, f_len) in enumerate(((3.1, 4.4), (0.7, 4.7), (-1.7, 4.5), (-4.0, 4.0))):
            b.add_faceted_prism(_fp_raise_pt(-f_len, fy, 1.4), _fp_raise_pt(f_len * 0.88, fy - 0.25, 1.8), 1.60, 1.70, 6, 3, 20 + fi)
        b.add_obb(_fp_raise_pt(2.8, -0.4, 2.4), (2.1, 4.6, 1.4), 2, 25, R_fp_raised)
        b.add_faceted_prism(_fp_raise_pt(-5.2, 5.0, 2.0), _fp_raise_pt(1.1, 3.9, 3.2), 2.10, 1.80, 6, 3, 26)

    def _kael_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (18.5, -26.0, 1.3), 13.0, 9.4, 8, 1, 10)
        b.add_faceted_prism((19.0, -26.4, 1.5), (15.8, -23.5, 1.0), 10.2, 9.9, 8, 1, 11)
        b.add_faceted_prism((16.0, -23.6, 0.9), (4.8, -13.2, -0.8), 8.9, 7.2, 8, 2, 12)
        b.add_obb((10.8, -18.8, 7.8), (3.2, 2.2, 1.6), 4, 13, rot_z(-42.0))
        b.add_faceted_prism((5.0, -13.2, -0.9), _fp_carry_pt(4.6, -3.2, -1.6), 6.8, 5.6, 8, 2, 14)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.4, -1.4), (9.8, 4.4, 6.2), 3, 15, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_obb(_fp_carry_pt(3.0, -3.4, 2.4), (5.2, 2.4, 1.6), 2, 14, R_fp_carry)

    def _kael_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-7.8, -1.4, 2.0), _fp_carry_pt(-1.6, -2.4, 3.0), 2.05, 1.75, 6, 3, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-1.6, -2.4, 3.0), (1.95, 1.75, 1.9), 3, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_prism(_fp_carry_pt(2.2, -3.0, 2.4), _fp_carry_pt(6.2, -2.4, 2.4), 1.65, 1.55, 6, 3, 26)

    _bake_skin_all_angles(
        5, "hero_wanderer", {1: r_kaelen_sleeve, 2: r_leather, 3: r_human_skin, 4: r_gold},
        {2, 4}, {3}, (16, 15, 24),
        _kael_fp_tb, _kael_fp_tf, _kael_fp_rb, _kael_fp_rf, _kael_fp_cb, _kael_fp_cf,
    )

    # ------------------------------------------------------------------
    # SKIN 6: HERO_VANGUARD (Dragonblood Crimson Vambrace + Golden Dragon-Fin Cuff + Dark-Steel Rune Gauntlet!)
    # ------------------------------------------------------------------
    def _van_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (15.5, -22.5, 1.1), 13.4, 9.6, 8, 1, 10)
        b.add_faceted_prism((16.0, -22.5, 1.1), (4.0, -10.8, -0.8), 9.8, 7.8, 8, 2, 11)
        b.add_chiseled_blade((11.5, -17.0, 1.6), (20.8, -9.2, 0.4), 2.6, 1.3, 4, 12, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_prism((4.4, -10.8, -0.9), _fp_pt(2.0, -1.5, -1.6), 6.6, 5.9, 8, 3, 13)
        b.add_faceted_icosphere(_fp_pt(0.6, -0.8, -1.5), (6.6, 6.4, 5.0), 3, 13, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_icosphere(_fp_pt(-3.6, 3.4, -1.2), (3.7, 3.5, 3.1), 3, 13, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_icosphere((9.0, -14.8, 8.6), (2.2, 2.4, 1.6), 5, 14, detail=0, jitter=0.0)

    def _van_fp_tf(b: OrthoPixelBuffer) -> None:
        for fi, (fy, f_len) in enumerate(((3.2, 4.7), (0.7, 5.0), (-1.8, 4.8), (-4.2, 4.2))):
            b.add_faceted_prism(_fp_pt(-f_len, fy, 1.4), _fp_pt(f_len * 0.90, fy - 0.4, 1.8), 1.70, 1.80, 6, 3, 20 + fi)
            b.add_faceted_icosphere(_fp_pt(-f_len, fy, 1.4), (1.80, 1.60, 1.70), 3, 20 + fi, detail=1, jitter=0.0, local_rot=R_fp_grip)
            b.add_obb(_fp_pt(1.6, fy - 0.2, 2.9), (1.7, 1.05, 0.9), 4, 20 + fi, R_fp_grip)
        b.add_faceted_prism(_fp_pt(-5.6, 5.2, 2.0), _fp_pt(1.2, 4.0, 3.2), 2.20, 1.90, 6, 3, 26)
        b.add_faceted_icosphere(_fp_pt(1.2, 4.0, 3.2), (2.0, 1.85, 1.95), 3, 26, detail=1, jitter=0.0, local_rot=R_fp_grip)

    def _van_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((44.0, -54.0, 5.0), (13.0, -21.0, 1.2), 13.0, 9.2, 8, 1, 10)
        b.add_faceted_prism((13.4, -21.0, 1.2), (2.0, -8.8, -0.8), 9.4, 7.4, 8, 2, 11)
        b.add_chiseled_blade((8.8, -15.6, 1.6), (17.2, -8.2, 0.4), 2.4, 1.2, 4, 12, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((6.8, -13.6, 8.2), (2.1, 2.3, 1.6), 5, 14, detail=0, jitter=0.0)
        b.add_faceted_prism((2.4, -8.8, -0.9), _fp_raise_pt(1.8, -1.4, -1.6), 6.4, 5.7, 8, 3, 13)
        b.add_faceted_icosphere(_fp_raise_pt(0.6, -0.8, -1.5), (6.4, 6.2, 4.9), 3, 13, detail=1, jitter=0.0, local_rot=R_fp_raised)

    def _van_fp_rf(b: OrthoPixelBuffer) -> None:
        for fi, (fy, f_len) in enumerate(((3.1, 4.5), (0.7, 4.8), (-1.7, 4.6), (-4.0, 4.1))):
            b.add_faceted_prism(_fp_raise_pt(-f_len, fy, 1.4), _fp_raise_pt(f_len * 0.90, fy - 0.25, 1.8), 1.65, 1.75, 6, 3, 20 + fi)
            b.add_obb(_fp_raise_pt(1.5, fy - 0.1, 2.9), (1.6, 1.0, 0.85), 4, 20 + fi, R_fp_raised)
        b.add_faceted_prism(_fp_raise_pt(-5.2, 5.0, 2.0), _fp_raise_pt(1.1, 3.9, 3.2), 2.15, 1.85, 6, 3, 26)

    def _van_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((48.0, -54.0, 5.4), (16.5, -24.5, 1.2), 13.4, 9.6, 8, 1, 10)
        b.add_faceted_prism((17.0, -24.5, 1.2), (5.0, -13.2, -0.8), 9.8, 7.8, 8, 2, 11)
        b.add_chiseled_blade((12.2, -19.2, 1.6), (21.0, -11.6, 0.4), 2.5, 1.3, 4, 12, side_hint=(0.0, 1.0, 0.0))
        b.add_faceted_icosphere((10.0, -17.2, 8.6), (2.2, 2.4, 1.6), 5, 14, detail=0, jitter=0.0)
        b.add_faceted_prism((5.4, -13.2, -0.9), _fp_carry_pt(4.6, -3.2, -1.6), 7.0, 5.8, 8, 3, 13)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.4, -1.4), (10.0, 4.6, 6.2), 3, 13, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_obb(_fp_carry_pt(0.0, -4.0, 2.2), (6.5, 1.4, 1.2), 4, 15, R_fp_carry)

    def _van_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-7.8, -1.4, 2.0), _fp_carry_pt(-1.6, -2.4, 3.0), 2.15, 1.85, 6, 3, 25)
        b.add_obb(_fp_carry_pt(-4.2, -1.9, 3.6), (1.8, 1.2, 0.9), 4, 25, R_fp_carry)
        b.add_faceted_prism(_fp_carry_pt(2.4, -3.0, 2.4), _fp_carry_pt(6.4, -2.4, 2.4), 1.75, 1.65, 6, 3, 26)

    _bake_skin_all_angles(
        6, "hero_vanguard", {1: r_van_crimson, 2: r_gold, 3: r_van_steel, 4: r_gold, 5: r_crimson_core},
        {2, 3, 4}, set(), (18, 11, 18),
        _van_fp_tb, _van_fp_tf, _van_fp_rb, _van_fp_rf, _van_fp_cb, _van_fp_cf,
        emi_mats={5: ((255, 240, 196), (255, 62, 74))},
    )

    # ------------------------------------------------------------------
    # SKIN 7: HERO_COURAGE_EGGPLANT (Chubby Pastel Pink-Lavender Baby Courage Plush Arm!)
    # ------------------------------------------------------------------
    def _courage_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -54.0, 5.2), (14.4, -20.8, 0.8), 10.4, 7.8, 8, 1, 10)
        b.add_faceted_prism((14.4, -20.8, 0.8), (-1.5, -5.2, -1.6), 7.6, 6.2, 8, 1, 10)
        b.add_faceted_icosphere(_fp_pt(0.8, -0.9, -1.5), (6.3, 5.8, 4.9), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_icosphere(_fp_pt(-3.4, 3.2, -1.1), (3.5, 3.2, 2.9), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)

    def _courage_fp_tf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((3.0, 0.8, -1.4, -3.5)):
            b.add_faceted_prism(_fp_pt(-3.8, fy, 1.3), _fp_pt(3.5, fy - 0.2, 1.7), 1.62, 1.52, 8, 1, 20 + fi)
            b.add_faceted_icosphere(_fp_pt(-3.8, fy, 1.3), (1.64, 1.52, 1.58), 1, 20 + fi, detail=1, jitter=0.0, local_rot=R_fp_grip)
        b.add_faceted_prism(_fp_pt(-4.8, 4.5, 1.9), _fp_pt(0.7, 3.8, 2.8), 1.90, 1.62, 8, 1, 25)
        b.add_faceted_icosphere(_fp_pt(0.7, 3.8, 2.8), (1.72, 1.62, 1.72), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_grip)

    def _courage_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((42.0, -54.0, 4.8), (11.6, -19.2, 0.9), 10.0, 7.4, 8, 1, 10)
        b.add_faceted_prism((11.6, -19.2, 0.9), _fp_raise_pt(2.4, -2.4, -1.6), 7.4, 6.0, 8, 1, 10)
        b.add_faceted_icosphere(_fp_raise_pt(0.8, -0.8, -1.5), (6.1, 5.6, 4.8), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_raised)

    def _courage_fp_rf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((2.9, 0.7, -1.4, -3.4)):
            b.add_faceted_prism(_fp_raise_pt(-3.6, fy, 1.3), _fp_raise_pt(3.3, fy - 0.1, 1.7), 1.58, 1.48, 8, 1, 20 + fi)
        b.add_faceted_prism(_fp_raise_pt(-4.6, 4.4, 1.9), _fp_raise_pt(0.7, 3.8, 2.8), 1.86, 1.58, 8, 1, 25)

    def _courage_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -54.0, 5.2), (15.4, -22.8, 0.9), 10.4, 7.8, 8, 1, 10)
        b.add_faceted_prism((15.4, -22.8, 0.9), _fp_carry_pt(4.2, -3.2, -1.6), 7.6, 6.2, 8, 1, 10)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.2, -1.4), (9.4, 4.4, 5.9), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)

    def _courage_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-7.6, -1.4, 2.0), _fp_carry_pt(-1.6, -2.4, 3.0), 2.08, 1.82, 8, 1, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-1.6, -2.4, 3.0), (1.96, 1.82, 1.94), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(3.8, -2.8, 2.4), (2.20, 1.86, 1.98), 1, 26, detail=1, jitter=0.0, local_rot=R_fp_carry)

    _bake_skin_all_angles(
        7, "hero_courage_eggplant", {1: r_crg_pk_h, 2: r_crg_bk_h, 3: r_crg_pk_h},
        set(), {1}, (42, 22, 56),
        _courage_fp_tb, _courage_fp_tf, _courage_fp_rb, _courage_fp_rf, _courage_fp_cb, _courage_fp_cf,
    )

    # Skin 8: Bé Khoai Tây Tapi Potato (Pink chip-bag sleeve cuff -> Chubby cream-yellow Tapioca mitten arm!)
    r_tapi_cream_h = make_6tone_ramp("#8c6d3e", "#b89658", "#dec07a", "#f5df9b", "#fff0bd", "#fffbe0")
    r_tapi_pink_h = make_6tone_ramp("#7a2052", "#a8326e", "#d44a8c", "#ee6aa8", "#fa93c4", "#ffc8e2")
    r_tapi_gold_h = make_6tone_ramp("#7d5218", "#ad7624", "#d99e36", "#f5c654", "#ffe27d", "#fff7bd")

    def _tapi_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -54.0, 5.4), (16.4, -22.2, 0.8), 11.4, 8.6, 10, 2, 10)
        b.add_faceted_prism((16.4, -22.2, 0.8), _fp_pt(3.8, -4.4, -1.6), 8.2, 6.4, 10, 1, 10)
        b.add_faceted_icosphere(_fp_pt(0.6, -2.6, -1.4), (6.8, 5.2, 5.4), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)

    def _tapi_fp_tf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((2.6, 0.4, -1.7, -3.7)):
            b.add_faceted_prism(_fp_pt(-3.5, fy, 1.3), _fp_pt(3.5, fy - 0.1, 1.7), 1.85, 1.72, 8, 1, 20 + fi)
        b.add_faceted_prism(_fp_pt(-4.7, 4.3, 1.9), _fp_pt(0.9, 3.6, 2.8), 2.05, 1.75, 8, 1, 25)

    def _tapi_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -56.0, 5.4), (16.2, -23.0, 0.8), 11.2, 8.5, 10, 2, 10)
        b.add_faceted_prism((16.2, -23.0, 0.8), _fp_raise_pt(3.8, -3.8, -1.7), 8.2, 6.4, 10, 1, 10)
        b.add_faceted_icosphere(_fp_raise_pt(0.8, -0.8, -1.5), (6.6, 5.8, 5.2), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_raised)

    def _tapi_fp_rf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((2.9, 0.7, -1.4, -3.4)):
            b.add_faceted_prism(_fp_raise_pt(-3.6, fy, 1.3), _fp_raise_pt(3.4, fy - 0.1, 1.7), 1.80, 1.68, 8, 1, 20 + fi)
        b.add_faceted_prism(_fp_raise_pt(-4.6, 4.4, 1.9), _fp_raise_pt(0.8, 3.8, 2.8), 2.02, 1.72, 8, 1, 25)

    def _tapi_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -54.0, 5.4), (15.8, -22.6, 0.9), 11.4, 8.6, 10, 2, 10)
        b.add_faceted_prism((15.8, -22.6, 0.9), _fp_carry_pt(4.2, -3.2, -1.6), 8.2, 6.6, 10, 1, 10)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.2, -1.4), (9.8, 4.8, 6.2), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)

    def _tapi_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-7.8, -1.4, 2.0), _fp_carry_pt(-1.6, -2.4, 3.0), 2.30, 2.05, 8, 1, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-1.6, -2.4, 3.0), (2.18, 2.02, 2.12), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(3.8, -2.8, 2.4), (2.40, 2.05, 2.16), 1, 26, detail=1, jitter=0.0, local_rot=R_fp_carry)

    _bake_skin_all_angles(
        8, "hero_tapi_potato", {1: r_tapi_cream_h, 2: r_tapi_pink_h, 3: r_tapi_gold_h},
        set(), {1}, (68, 38, 46),
        _tapi_fp_tb, _tapi_fp_tf, _tapi_fp_rb, _tapi_fp_rf, _tapi_fp_cb, _tapi_fp_cf,
    )

    # Skin 9: hero_lollipop_kid (Marshmallow-White Chibi Stick-Arm & Round Ball-Hand!)
    r_lolli_white_h = make_6tone_ramp("#8d92b0", "#b2b8d4", "#d2d8ee", "#ebeefa", "#f8faff", "#ffffff")
    r_lolli_blush_h = make_6tone_ramp("#9e425a", "#c95b76", "#eb7a95", "#fca2b7", "#ffc7d4", "#ffe6ec")

    def _lolli_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -54.0, 5.4), (16.4, -22.2, 0.8), 9.6, 7.2, 10, 1, 10)
        b.add_faceted_prism((16.4, -22.2, 0.8), _fp_pt(3.8, -4.4, -1.6), 7.2, 5.6, 10, 1, 10)
        b.add_faceted_icosphere(_fp_pt(0.6, -2.6, -1.4), (6.0, 4.8, 5.0), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)

    def _lolli_fp_tf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((2.4, 0.3, -1.7, -3.6)):
            b.add_faceted_prism(_fp_pt(-3.3, fy, 1.3), _fp_pt(3.3, fy - 0.1, 1.7), 1.65, 1.55, 8, 1, 20 + fi)
        b.add_faceted_prism(_fp_pt(-4.5, 4.2, 1.9), _fp_pt(0.8, 3.5, 2.8), 1.85, 1.60, 8, 1, 25)

    def _lolli_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -56.0, 5.4), (16.2, -23.0, 0.8), 9.4, 7.2, 10, 1, 10)
        b.add_faceted_prism((16.2, -23.0, 0.8), _fp_raise_pt(3.8, -3.8, -1.7), 7.2, 5.6, 10, 1, 10)
        b.add_faceted_icosphere(_fp_raise_pt(0.8, -0.8, -1.5), (6.0, 5.2, 4.8), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_raised)

    def _lolli_fp_rf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((2.7, 0.6, -1.4, -3.3)):
            b.add_faceted_prism(_fp_raise_pt(-3.4, fy, 1.3), _fp_raise_pt(3.2, fy - 0.1, 1.7), 1.62, 1.52, 8, 1, 20 + fi)
        b.add_faceted_prism(_fp_raise_pt(-4.4, 4.2, 1.9), _fp_raise_pt(0.8, 3.6, 2.8), 1.82, 1.58, 8, 1, 25)

    def _lolli_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -54.0, 5.4), (15.8, -22.6, 0.9), 9.6, 7.2, 10, 1, 10)
        b.add_faceted_prism((15.8, -22.6, 0.9), _fp_carry_pt(4.2, -3.2, -1.6), 7.2, 5.8, 10, 1, 10)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.2, -1.4), (9.0, 4.4, 5.6), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)

    def _lolli_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-7.4, -1.4, 2.0), _fp_carry_pt(-1.6, -2.4, 3.0), 2.10, 1.90, 8, 1, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-1.6, -2.4, 3.0), (2.00, 1.86, 1.96), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(3.6, -2.8, 2.4), (2.15, 1.90, 2.00), 1, 26, detail=1, jitter=0.0, local_rot=R_fp_carry)

    _bake_skin_all_angles(
        9, "hero_lollipop_kid", {1: r_lolli_white_h, 2: r_lolli_blush_h},
        set(), {1}, (20, 18, 28),
        _lolli_fp_tb, _lolli_fp_tf, _lolli_fp_rb, _lolli_fp_rf, _lolli_fp_cb, _lolli_fp_cf,
    )

    # Skin 10: Propeller-Cap Mochi Hamster (warm cream-peach plush arm + pastel-lime backpack strap shoulder!)
    r_pham_cream_h = make_6tone_ramp("#b8916b", "#d4ae84", "#e8c89e", "#f7deb9", "#ffeed4", "#fffaf0")
    r_pham_lime_h = make_6tone_ramp("#567038", "#7d9c56", "#a6c478", "#c8e39a", "#dff2b8", "#f2fce0")
    r_pham_pink_h = make_6tone_ramp("#b85866", "#d97885", "#f29aa4", "#ffbec6", "#ffdce0", "#fff4f6")

    def _pham_fp_tb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -54.0, 5.4), (16.2, -23.0, 0.9), 10.4, 8.0, 10, 2, 10)
        b.add_faceted_prism((16.2, -23.0, 0.9), _fp_pt(3.8, -5.2, -1.6), 8.0, 6.2, 10, 1, 10)
        b.add_faceted_icosphere(_fp_pt(0.6, -1.0, -1.4), (6.5, 5.6, 5.2), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_grip)

    def _pham_fp_tf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((2.8, 0.7, -1.3, -3.2)):
            b.add_faceted_prism(_fp_pt(-3.5, fy, 1.4), _fp_pt(3.3, fy - 0.1, 1.8), 1.72, 1.60, 8, 1, 20 + fi)
        b.add_faceted_prism(_fp_pt(-4.4, 4.2, 2.0), _fp_pt(0.8, 3.6, 2.9), 1.92, 1.66, 8, 1, 25)

    def _pham_fp_rb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -52.0, 5.2), (16.4, -22.2, 0.9), 10.4, 8.0, 10, 2, 10)
        b.add_faceted_prism((16.4, -22.2, 0.9), _fp_raise_pt(3.8, -5.0, -1.7), 8.0, 6.2, 10, 1, 10)
        b.add_faceted_icosphere(_fp_raise_pt(0.8, -0.8, -1.5), (6.4, 5.5, 5.1), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_raised)

    def _pham_fp_rf(b: OrthoPixelBuffer) -> None:
        for fi, fy in enumerate((2.7, 0.6, -1.4, -3.3)):
            b.add_faceted_prism(_fp_raise_pt(-3.4, fy, 1.3), _fp_raise_pt(3.2, fy - 0.1, 1.7), 1.70, 1.58, 8, 1, 20 + fi)
        b.add_faceted_prism(_fp_raise_pt(-4.4, 4.2, 1.9), _fp_raise_pt(0.8, 3.6, 2.8), 1.88, 1.64, 8, 1, 25)

    def _pham_fp_cb(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism((46.0, -54.0, 5.4), (15.8, -22.6, 0.9), 10.4, 8.0, 10, 2, 10)
        b.add_faceted_prism((15.8, -22.6, 0.9), _fp_carry_pt(4.2, -3.2, -1.6), 8.0, 6.2, 10, 1, 10)
        b.add_faceted_icosphere(_fp_carry_pt(0.0, -2.2, -1.4), (9.4, 4.6, 5.8), 1, 10, detail=2, jitter=0.0, local_rot=R_fp_carry)

    def _pham_fp_cf(b: OrthoPixelBuffer) -> None:
        b.add_faceted_prism(_fp_carry_pt(-7.4, -1.4, 2.0), _fp_carry_pt(-1.6, -2.4, 3.0), 2.20, 1.98, 8, 1, 25)
        b.add_faceted_icosphere(_fp_carry_pt(-1.6, -2.4, 3.0), (2.10, 1.94, 2.04), 1, 25, detail=1, jitter=0.0, local_rot=R_fp_carry)
        b.add_faceted_icosphere(_fp_carry_pt(3.6, -2.8, 2.4), (2.25, 1.98, 2.08), 1, 26, detail=1, jitter=0.0, local_rot=R_fp_carry)

    _bake_skin_all_angles(
        10, "hero_propeller_hamster", {1: r_pham_cream_h, 2: r_pham_lime_h, 3: r_pham_pink_h},
        set(), {1, 2}, (26, 20, 26),
        _pham_fp_tb, _pham_fp_tf, _pham_fp_rb, _pham_fp_rf, _pham_fp_cb, _pham_fp_cf,
    )

    fp_alb.save(out / "fp_hands_2d3d_albedo.png")
    fp_nrm.save(out / "fp_hands_2d3d_normal.png")
    fp_emi.save(out / "fp_hands_2d3d_emissive.png")
    tp_alb.save(out / "tp_grips_2d3d_albedo.png")
    tp_nrm.save(out / "tp_grips_2d3d_normal.png")
    tp_emi.save(out / "tp_grips_2d3d_emissive.png")

    return {
        "items": {"albedo": it_alb, "normal": it_nrm, "emissive": it_emi},
        "fp_hands": {"albedo": fp_alb, "normal": fp_nrm, "emissive": fp_emi},
        "tp_grips": {"albedo": tp_alb, "normal": tp_nrm, "emissive": tp_emi},
    }


def render_held_tools_qa_board(held_data: dict[str, dict[str, Image.Image]]) -> Image.Image:
    """Render a crisp Multi-Angle & 4-Posture Visual QA Board for 2D3D Held Items + 7-Skin FP & TP Arm-Carry Rigs!"""
    it_alb = held_data["items"]["albedo"]
    fp_alb = held_data["fp_hands"]["albedo"]
    tp_alb = held_data["tp_grips"]["albedo"]
    slot_lookup = {item_id: (idx, style) for idx, (item_id, style) in enumerate(HELD_ITEM_SLOTS)}
    skin_lookup = {sid: idx for idx, sid in enumerate(SKIN_HAND_ORDER)}
    style_cols = {"tool": (0, 1), "raised": (2, 3), "carry": (4, 5), "heavy": (6, 7)}

    bw, bh = 1680, 1180
    board = Image.new("RGBA", (bw, bh), (40, 42, 56, 255))
    dr = ImageDraw.Draw(board)
    dr.text((28, 14), "TRUE 2D3D MULTI-ANGLE & 4-POSTURE ARM CARRY / HOLD ITEMS QA BOARD (4-ANGLE ITEMS · 3-PITCH FP · 24-VIEW TP)", fill=(235, 242, 255, 255))

    # Row 1: 4-Angle Item Projections (Band 0 Level 3/4 · Band 1 Side/Turned · Band 2 Top +28 · Band 3 Low -16)
    dr.text((28, 40), "1) 4-ANGLE 2D3D ITEM SHEET (LEVEL 3/4 · SIDE TURNED · TOP +28° · LOW -16°):", fill=(168, 224, 255, 255))
    item_angle_samples = [
        ("FURNACE LVL", "item_furnace", 0), ("FURNACE SIDE", "item_furnace", 1), ("FURNACE TOP", "item_furnace", 2), ("FURNACE LOW", "item_furnace", 3),
        ("WOOD LVL", "item_wood", 0), ("WOOD SIDE", "item_wood", 1), ("WOOD TOP", "item_wood", 2),
        ("BLOOD LVL", "sword_bloodmoon", 0), ("BLOOD TOP", "sword_bloodmoon", 2),
        ("BENCH TOP", "item_workbench", 2), ("POTION LOW", "item_potion_heal", 3),
    ]
    for i, (lbl, iid, band) in enumerate(item_angle_samples):
        idx, _st = slot_lookup[iid]
        cx, cy = (idx % 8) * 48, (band * 6 + idx // 8) * 48
        cell = it_alb.crop((cx, cy, cx + 48, cy + 48)).resize((126, 126), Image.Resampling.NEAREST)
        x0 = 28 + i * 148
        dr.rectangle((x0, 62, x0 + 126, 188), fill=(54, 57, 74, 255), outline=(88, 94, 122, 255))
        board.alpha_composite(cell, (x0, 62))
        dr.text((x0 + 8, 194), lbl, fill=(216, 226, 248, 255))

    # Row 2: First-Person 4-Posture & 3-Pitch Composites (incl. Two-Handed Heavy Carry!)
    dr.text((28, 228), "2) FIRST-PERSON 4 HOLD POSTURES (TOOL · RAISED TORCH/STAFF · 1-HAND CARRY · 2-HAND HEAVY) x 3 PITCH BANDS:", fill=(154, 236, 200, 255))
    fp_combos = [
        ("CHIIKAWA 2-HAND WOOD", "hero_chiikawa", "item_wood", 0),
        ("HACHIWARE + PICK", "hero_hachiware", "pickaxe_copper", 0),
        ("USAGI RAISED WAND", "hero_usagi", "skin_usagi", 0),
        ("PURIN TOP CRYSTAL", "hero_purin", "item_crystal_aether", 1),
        ("KAELEN 2-HAND BENCH", "hero_wanderer", "item_workbench", 0),
        ("VANGUARD RAISED TORCH", "hero_vanguard", "item_torch", 2),
    ]
    for i, (lbl, sid, iid, fp_pb) in enumerate(fp_combos):
        s_row = skin_lookup[sid] * 3 + fp_pb
        idx, style = slot_lookup[iid]
        it_band = 2 if fp_pb == 1 else (3 if fp_pb == 2 else 0)
        ix, iy = (idx % 8) * 48, (it_band * 6 + idx // 8) * 48
        c_b, c_f = style_cols[style]
        comp = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
        back_h = fp_alb.crop((c_b * 64, s_row * 64, (c_b + 1) * 64, (s_row + 1) * 64))
        front_h = fp_alb.crop((c_f * 64, s_row * 64, (c_f + 1) * 64, (s_row + 1) * 64))
        tool_c = it_alb.crop((ix, iy, ix + 48, iy + 48))
        tilt_deg = 15.0 if style == "tool" else (5.0 if style == "raised" else (-2.0 if style == "heavy" else -6.0))
        t_pad = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
        t_pad.alpha_composite(tool_c, (48 - 24, 48 - 36))
        t_rot = t_pad.rotate(tilt_deg, resample=Image.Resampling.NEAREST, center=(48, 48))
        comp.alpha_composite(back_h, (16, 28))
        if style == "heavy":
            comp.alpha_composite(t_rot, (40 - 48, 56 - 48))
        elif style == "carry":
            comp.alpha_composite(t_rot, (41 - 48, 59 - 48))
        elif style == "raised":
            comp.alpha_composite(t_rot, (41 - 48, 54 - 48))
        else:
            comp.alpha_composite(t_rot, (40 - 48, 56 - 48))
        comp.alpha_composite(front_h, (16, 28))
        up = comp.resize((246, 246), Image.Resampling.NEAREST)
        x0 = 28 + i * 272
        dr.rectangle((x0, 254, x0 + 246, 500), fill=(48, 72, 62, 255), outline=(102, 136, 120, 255))
        board.alpha_composite(up, (x0, 254))
        dr.text((x0 + 10, 508), lbl, fill=(235, 245, 255, 255))

    # Row 3: Third-Person 5-Yaw Turnaround (FRONT · 3/4 FRONT · SIDE · 3/4 BACK [Dorsal] · BACK [Dorsal]) + 2-Hand Heavy!
    dr.text((28, 546), "3) THIRD-PERSON 5-YAW MULTI-ANGLE HOLD & CARRY (FRONT · 3/4 · SIDE · 3/4 BACK DORSAL · BACK DORSAL):", fill=(255, 228, 146, 255))
    tp_row3 = [
        ("CHII FRONT POTION", "hero_chiikawa", "item_potion_heal", 0, 0),
        ("HACHI 3/4 MANA", "hero_hachiware", "item_potion_mana", 0, 1),
        ("USAGI SIDE 2H WOOD", "hero_usagi", "item_wood", 0, 2),
        ("PURIN 3/4 BACK TORCH", "hero_purin", "item_torch", 0, 3),
        ("VANG BACK BLOOD", "hero_vanguard", "sword_bloodmoon", 0, 4),
        ("KAELEN 3/4 2H BENCH", "hero_wanderer", "item_workbench", 0, 1),
        ("UNICORN SIDE CRYSTAL", "hero_unicorn", "item_crystal_aether", 0, 2),
    ]

    def _draw_tp_row(combos: list[tuple[str, str, str, int, int]], y_top: int) -> None:
        for i, (lbl, sid, iid, p_band, y_slot) in enumerate(combos):
            tp_r = skin_lookup[sid] * 15 + p_band * 5 + y_slot
            idx, style = slot_lookup[iid]
            it_band = 2 if p_band == 1 else (3 if p_band == 2 else (1 if y_slot >= 2 else 0))
            ix, iy = (idx % 8) * 48, (it_band * 6 + idx // 8) * 48
            c_b, c_f = style_cols[style]
            is_c = style in ("carry", "heavy")
            comp = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
            tb = tp_alb.crop((c_b * 48, tp_r * 48, (c_b + 1) * 48, (tp_r + 1) * 48))
            tf = tp_alb.crop((c_f * 48, tp_r * 48, (c_f + 1) * 48, (tp_r + 1) * 48))
            tc = it_alb.crop((ix, iy, ix + 48, iy + 48))
            comp.alpha_composite(tb, (32 - 24, 40 - 24))
            if is_c:
                sz = 36 if style == "heavy" else 34
                tc_sm = tc.resize((sz, sz), Image.Resampling.NEAREST)
                comp.alpha_composite(tc_sm, (32 - sz // 2, 40 - sz + 7))
            else:
                comp.alpha_composite(tc, (32 - 24, 40 - 36))
            comp.alpha_composite(tf, (32 - 24, 40 - 24))
            up = comp.resize((210, 210), Image.Resampling.NEAREST)
            x0 = 28 + i * 234
            dr.rectangle((x0, y_top, x0 + 210, y_top + 210), fill=(52, 56, 72, 255), outline=(92, 98, 124, 255))
            board.alpha_composite(up, (x0, y_top))
            dr.text((x0 + 8, y_top + 216), lbl, fill=(235, 240, 255, 255))

    _draw_tp_row(tp_row3, 572)

    # Row 4: Third-Person Multi-Pitch Showcase (TOP +28° & LOW -16° across Raised, Carry & Heavy!)
    dr.text((28, 836), "4) THIRD-PERSON MULTI-PITCH HOLD & CARRY (TOP-TILT +28° vs LOW-TILT -16° — 24-VIEW PARITY):", fill=(255, 192, 224, 255))
    tp_row4 = [
        ("CHII TOP+28 POTION", "hero_chiikawa", "item_potion_heal", 1, 1),
        ("HACHI TOP+28 STAFF", "hero_hachiware", "staff_starlight", 1, 1),
        ("USAGI TOP+28 2H WOOD", "hero_usagi", "item_wood", 1, 0),
        ("VANG TOP+28 BACK", "hero_vanguard", "item_furnace", 1, 4),
        ("UNICORN LOW-16 CRYS", "hero_unicorn", "item_crystal_aether", 2, 1),
        ("PURIN LOW-16 TORCH", "hero_purin", "item_torch", 2, 2),
        ("KAELEN LOW-16 2H ARM", "hero_wanderer", "armor_vanguard", 2, 1),
    ]
    _draw_tp_row(tp_row4, 862)

    return board


# ==============================================================================
# 4. BESPOKE PIXEL LOW-POLY 9-SLICE UI FRAMES, BARS & FACETED GEM EMBLEMS
# ==============================================================================
def _make_chamfered_9slice(
    w: int,
    h: int,
    chamfer: int,
    border_w: int,
    ink: tuple[int, int, int],
    bevel_hi: tuple[int, int, int],
    bevel_mid: tuple[int, int, int],
    bevel_lo: tuple[int, int, int],
    fill_rgba: tuple[int, int, int, int],
    rivet_rgb: tuple[int, int, int] | None = None,
    inner_facet: bool = True,
) -> Image.Image:
    """Generates a razor-sharp 45-deg chamfered octagonal low-poly pixel UI 9-slice texture."""
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    for y in range(h):
        for x in range(w):
            dx = min(x, w - 1 - x)
            dy = min(y, h - 1 - y)
            diag = dx + dy
            if diag < chamfer:
                continue  # Cut 45-degree low-poly corner!
            is_outer = (dx == 0 or dy == 0 or diag == chamfer)
            if is_outer:
                arr[y, x] = (*ink, 255)
            elif dx < border_w or dy < border_w or diag < chamfer + border_w:
                # Chiseled 3-tone low-poly bevel: top/left catches light, bottom/right in shadow
                top_left = (y < h // 2 and x < w - 1 - y) or (x < w // 2 and y < h - 1 - x)
                is_inner_edge = (dx == border_w - 1 or dy == border_w - 1 or diag == chamfer + border_w - 1)
                if is_inner_edge:
                    c = ink
                elif top_left:
                    c = bevel_hi if (dx == 1 or dy == 1 or diag == chamfer + 1) else bevel_mid
                else:
                    c = bevel_lo
                arr[y, x] = (*c, 255)
            else:
                r, g, b, a = fill_rgba
                if inner_facet:
                    # Subtle stepped low-poly diamond micro-facet texture
                    facet = ((x // 4 + y // 4) % 2) * 5 - 2
                    r = max(0, min(255, r + facet))
                    g = max(0, min(255, g + facet))
                    b = max(0, min(255, b + facet + 2))
                arr[y, x] = (r, g, b, a)

    # Corner chiseled gold/crystal rivets on the 4 octagonal vertices
    if rivet_rgb is not None:
        off = max(2, chamfer // 2 + 1)
        for ry in (off, h - 1 - off):
            for rx in (off, w - 1 - off):
                for oy in (-1, 0):
                    for ox in (-1, 0):
                        px, py = rx + ox, ry + oy
                        if 0 <= px < w and 0 <= py < h and arr[py, px, 3] > 0:
                            boost = 1.15 if (ox == -1 and oy == -1) else 0.85
                            arr[py, px] = (
                                min(255, int(rivet_rgb[0] * boost)),
                                min(255, int(rivet_rgb[1] * boost)),
                                min(255, int(rivet_rgb[2] * boost)),
                                255,
                            )
    return Image.fromarray(arr, "RGBA")


def _make_faceted_bar_fill(w: int, h: int, ramp: list[tuple[int, int, int]]) -> Image.Image:
    """Segmented angled low-poly crystal gauge fill (45-deg crystal chevrons + specular strip)."""
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    for y in range(h):
        for x in range(w):
            seg = ((x + (y // 2)) // 8) % 2
            if y == 0 or y == h - 1:
                c = ramp[0]
            elif y <= 3:
                c = ramp[4 if seg == 0 else 3]
            elif y >= h - 4:
                c = ramp[1 if seg == 0 else 0]
            else:
                c = ramp[3 if seg == 0 else 2]
            arr[y, x] = (*c, 255)
    return Image.fromarray(arr, "RGBA")


def bake_pixel_lowpoly_ui() -> None:
    out = ASSETS / "ui"
    out.mkdir(parents=True, exist_ok=True)
    ink = (14, 12, 22)

    # 1. Main Chiseled Slate-Stone Octagonal Low-Poly Panel (48x48, 12px 9-slice)
    _make_chamfered_9slice(
        48, 48, chamfer=6, border_w=4, ink=ink,
        bevel_hi=hex_rgb("#827fa3"), bevel_mid=hex_rgb("#504d6b"), bevel_lo=hex_rgb("#2a283d"),
        fill_rgba=(20, 19, 34, 236), rivet_rgb=hex_rgb("#f0c862"),
    ).save(out / "ui_panel_slate.png")

    # 2. Cyan Aether Low-Poly AI Chat Console Panel (48x48, 12px 9-slice)
    _make_chamfered_9slice(
        48, 48, chamfer=6, border_w=4, ink=(10, 16, 28),
        bevel_hi=hex_rgb("#7cecff"), bevel_mid=hex_rgb("#358ab0"), bevel_lo=hex_rgb("#1c3f59"),
        fill_rgba=(14, 20, 36, 240), rivet_rgb=hex_rgb("#8ef4ff"),
    ).save(out / "ui_panel_chat.png")

    # 3. Boss Crimson Obsidian Panel (48x48, 12px 9-slice)
    _make_chamfered_9slice(
        48, 48, chamfer=6, border_w=4, ink=(20, 8, 14),
        bevel_hi=hex_rgb("#ff6e7a"), bevel_mid=hex_rgb("#9e263b"), bevel_lo=hex_rgb("#4a1220"),
        fill_rgba=(28, 10, 18, 240), rivet_rgb=hex_rgb("#ffd466"),
    ).save(out / "ui_panel_boss.png")

    # 4. Hotbar & Inventory Octagonal Low-Poly Sockets (48x48, 10px 9-slice)
    _make_chamfered_9slice(
        48, 48, chamfer=5, border_w=4, ink=ink,
        bevel_hi=hex_rgb("#3c3a54"), bevel_mid=hex_rgb("#2b2940"), bevel_lo=hex_rgb("#686587"),
        fill_rgba=(18, 17, 30, 232), rivet_rgb=None,
    ).save(out / "ui_slot_normal.png")

    _make_chamfered_9slice(
        48, 48, chamfer=5, border_w=4, ink=(26, 16, 10),
        bevel_hi=hex_rgb("#fff09c"), bevel_mid=hex_rgb("#e8b042"), bevel_lo=hex_rgb("#8c561d"),
        fill_rgba=(38, 30, 56, 242), rivet_rgb=hex_rgb("#8ef4ff"),
    ).save(out / "ui_slot_selected.png")

    # 5. Faceted Low-Poly Buttons (36x24, 8px 9-slice)
    _make_chamfered_9slice(
        36, 24, chamfer=4, border_w=3, ink=(12, 24, 20),
        bevel_hi=hex_rgb("#7ef5b8"), bevel_mid=hex_rgb("#328c66"), bevel_lo=hex_rgb("#1c4d3c"),
        fill_rgba=(26, 62, 50, 242), rivet_rgb=None,
    ).save(out / "ui_btn_normal.png")

    _make_chamfered_9slice(
        36, 24, chamfer=4, border_w=3, ink=(26, 18, 10),
        bevel_hi=hex_rgb("#fff4a8"), bevel_mid=hex_rgb("#e6ad3e"), bevel_lo=hex_rgb("#87531c"),
        fill_rgba=(68, 52, 26, 248), rivet_rgb=None,
    ).save(out / "ui_btn_hover.png")

    _make_chamfered_9slice(
        36, 24, chamfer=4, border_w=3, ink=(14, 14, 22),
        bevel_hi=hex_rgb("#484661"), bevel_mid=hex_rgb("#313045"), bevel_lo=hex_rgb("#1d1c2b"),
        fill_rgba=(24, 23, 36, 210), rivet_rgb=None,
    ).save(out / "ui_btn_disabled.png")

    _make_chamfered_9slice(
        36, 24, chamfer=4, border_w=3, ink=(10, 18, 30),
        bevel_hi=hex_rgb("#9ef4ff"), bevel_mid=hex_rgb("#369ec7"), bevel_lo=hex_rgb("#1d5375"),
        fill_rgba=(22, 56, 84, 246), rivet_rgb=None,
    ).save(out / "ui_btn_ai.png")

    # 6. Chamfered Input Box (36x24, 8px 9-slice)
    _make_chamfered_9slice(
        36, 24, chamfer=4, border_w=3, ink=(8, 14, 24),
        bevel_hi=hex_rgb("#265678"), bevel_mid=hex_rgb("#1a3852"), bevel_lo=hex_rgb("#5cc8f0"),
        fill_rgba=(10, 14, 26, 248), rivet_rgb=None, inner_facet=False,
    ).save(out / "ui_input_box.png")

    # 7. Bar Housing & Faceted Crystal Fills
    _make_chamfered_9slice(
        48, 22, chamfer=4, border_w=3, ink=ink,
        bevel_hi=hex_rgb("#2c2a42"), bevel_mid=hex_rgb("#1d1b2e"), bevel_lo=hex_rgb("#736e91"),
        fill_rgba=(18, 10, 18, 245), rivet_rgb=hex_rgb("#e0b251"), inner_facet=False,
    ).save(out / "ui_bar_frame.png")

    _make_chamfered_9slice(
        48, 22, chamfer=4, border_w=3, ink=(10, 14, 26),
        bevel_hi=hex_rgb("#283c66"), bevel_mid=hex_rgb("#182442"), bevel_lo=hex_rgb("#5ca8e6"),
        fill_rgba=(10, 14, 28, 245), rivet_rgb=hex_rgb("#7ce8ff"), inner_facet=False,
    ).save(out / "ui_bar_frame_mana.png")

    _make_chamfered_9slice(
        48, 22, chamfer=4, border_w=3, ink=(26, 8, 16),
        bevel_hi=hex_rgb("#ff8ca3"), bevel_mid=hex_rgb("#d9385a"), bevel_lo=hex_rgb("#ffcf70"),
        fill_rgba=(36, 12, 26, 248), rivet_rgb=hex_rgb("#ffe680"), inner_facet=False,
    ).save(out / "ui_bar_frame_mana_warn.png")

    _make_faceted_bar_fill(32, 16, make_6tone_ramp("#5c0f1f", "#9e1c32", "#d92b45", "#ff596c", "#ffadb6")).save(out / "ui_hp_fill.png")
    _make_faceted_bar_fill(32, 16, make_6tone_ramp("#124d38", "#1e8054", "#32ba72", "#68ed9d", "#c7ffdb")).save(out / "ui_hp_fill_green.png")
    _make_faceted_bar_fill(32, 16, make_6tone_ramp("#19386b", "#2969b0", "#42a8eb", "#82dcff", "#d9f7ff")).save(out / "ui_hp_fill_cyan.png")
    _make_faceted_bar_fill(32, 16, make_6tone_ramp("#6e4410", "#b37319", "#ebb12f", "#ffe169", "#fff7c4")).save(out / "ui_hp_fill_gold.png")
    _make_faceted_bar_fill(32, 16, make_6tone_ramp("#381559", "#69289e", "#9d46e0", "#cb82ff", "#f0d4ff")).save(out / "ui_hp_fill_purple.png")
    _make_faceted_bar_fill(32, 16, make_6tone_ramp("#0d1e4f", "#1b4494", "#2c7be0", "#5cc6ff", "#c8f6ff")).save(out / "ui_mana_fill.png")
    _make_faceted_bar_fill(32, 16, make_6tone_ramp("#591026", "#991b38", "#e03443", "#ff7847", "#ffe08a")).save(out / "ui_boss_fill.png")

    # 8. Crisp 32x32 Faceted Low-Poly Pixel Gem Emblems (Ruby Heart, Cyan AI Crystal, Horned Boss Skull!)
    # Ruby Heart Gem (hand-faceted polygon diamond-heart with deep crimson bevels & crisp sparkle)
    h_img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    hpix = np.zeros((32, 32, 4), dtype=np.uint8)
    h_ramp = make_6tone_ramp("#4d0819", "#8c112b", "#cf213e", "#f5425c", "#ff8798", "#ffe6eb")
    h_ink = (22, 6, 12, 255)
    h_mask = np.zeros((32, 32), dtype=bool)
    for y in range(32):
        for x in range(32):
            fx = x - 15.5
            fy = y - 13.0
            # Crisp angular diamond-heart silhouette (two upper bevel lobes + sharp lower V point)
            in_left_lobe = (abs(fx + 5.2) + abs(fy + 3.2)) <= 6.8 and fy <= 2.5
            in_right_lobe = (abs(fx - 5.2) + abs(fy + 3.2)) <= 6.8 and fy <= 2.5
            in_lower = fy >= -1.5 and (abs(fx) + (fy - 0.5) * 0.92) <= 12.2 and fy <= 13.8
            if in_left_lobe or in_right_lobe or in_lower:
                h_mask[y, x] = True
                # Low-poly planar facets (4 distinct crystal faces + inner table!)
                if abs(fx) <= 4.5 and fy >= -1.0 and fy <= 7.5:
                    col = h_ramp[3] if fx < 0.5 else h_ramp[2]
                elif fx < 0.0 and fy < 1.5:
                    col = h_ramp[4]
                elif fx >= 0.0 and fy < 1.5:
                    col = h_ramp[2]
                elif fx < 0.0:
                    col = h_ramp[2]
                else:
                    col = h_ramp[1]
                # Crisp bevel highlight along top-left ridges
                if (x + y) in (15, 16) and fx < -1.0 and fy < 0.0:
                    col = h_ramp[5]
                hpix[y, x] = (*col, 255)
    # 1px dark outline + specular glint
    for y in range(32):
        for x in range(32):
            if not h_mask[y, x]:
                if any(0 <= y + dy < 32 and 0 <= x + dx < 32 and h_mask[y + dy, x + dx] for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))):
                    hpix[y, x] = h_ink
    hpix[10:13, 9:12] = (*h_ramp[5], 255)
    hpix[10, 10] = (255, 255, 255, 255)
    Image.fromarray(hpix, "RGBA").save(out / "ui_heart_gem.png")

    # Sapphire 8-Pointed Astral Star-Crystal Mana Gem Emblem (hand-faceted royal-sapphire -> starlight-cyan!)
    mpix = np.zeros((32, 32, 4), dtype=np.uint8)
    m_ramp = make_6tone_ramp("#0c1d4d", "#184394", "#2980e3", "#5cd4ff", "#bdf7ff", "#ffffff")
    m_ink = (10, 14, 30, 255)
    m_mask = np.zeros((32, 32), dtype=bool)
    for y in range(32):
        for x in range(32):
            fx = x - 15.5
            fy = y - 15.5
            ax, ay = abs(fx), abs(fy)
            # Crisp 8-pointed astral star crystal: long cardinal crystal rays + secondary diagonal star facets
            in_vert = (ax / 4.8 + ay / 13.5) <= 1.0
            in_horiz = (ax / 13.5 + ay / 4.8) <= 1.0
            in_diag = max(ax, ay) <= 7.8 and (ax + ay) <= 11.4
            if in_vert or in_horiz or in_diag:
                m_mask[y, x] = True
                if (ax + ay) <= 4.4:
                    col = m_ramp[5] if (fx <= 0.5 and fy <= 0.5) else m_ramp[4]
                elif fx < 0.0 and fy < 0.0:
                    col = m_ramp[4]
                elif fx >= 0.0 and fy < 0.0:
                    col = m_ramp[3]
                elif fx < 0.0 and fy >= 0.0:
                    col = m_ramp[2]
                else:
                    col = m_ramp[1]
                # Crisp planar facet ridge highlight along top-left vertical & horizontal spines
                if (ax <= 1.2 and fy < 0.0) or (ay <= 1.2 and fx < 0.0):
                    col = m_ramp[4] if (ax + ay) > 4.4 else m_ramp[5]
                mpix[y, x] = (*col, 255)
    for y in range(32):
        for x in range(32):
            if not m_mask[y, x]:
                if any(0 <= y + dy < 32 and 0 <= x + dx < 32 and m_mask[y + dy, x + dx] for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))):
                    mpix[y, x] = m_ink
    mpix[14:16, 14:16] = (255, 255, 255, 255)
    Image.fromarray(mpix, "RGBA").save(out / "ui_mana_gem.png")

    # Cyan Low-Poly AI Companion Octahedron Crystal + Thin Floating Gold Ring
    apix = np.zeros((32, 32, 4), dtype=np.uint8)
    c_ramp = make_6tone_ramp("#0d2c59", "#17548f", "#2799cf", "#5ce3ff", "#b8fbff", "#ffffff")
    g_ramp = make_6tone_ramp("#5c3a0e", "#9c6b1f", "#dba33b", "#ffe073", "#fff8cc", "#ffffff")
    a_mask = np.zeros((32, 32), dtype=bool)
    for y in range(32):
        for x in range(32):
            fx = x - 15.5
            fy = y - 15.5
            # Tall faceted diamond octahedron
            if abs(fx) / 9.2 + abs(fy) / 13.0 <= 1.0:
                a_mask[y, x] = True
                if fx < -1.5 and fy < 0.0:
                    col = c_ramp[4]
                elif fx >= -1.5 and fx <= 2.0 and fy < 0.0:
                    col = c_ramp[3]
                elif fx > 2.0 and fy < 0.0:
                    col = c_ramp[2]
                elif fx < 0.5 and fy >= 0.0:
                    col = c_ramp[2]
                else:
                    col = c_ramp[1]
                # Center vertical facet ridge highlight
                if abs(fx + 1.0) <= 0.8 and abs(fy) <= 9.5:
                    col = c_ramp[5] if fy < 1.0 else c_ramp[3]
                apix[y, x] = (*col, 255)
    # Sleek tilted golden orbital band wrapping front equator
    for y in range(32):
        for x in range(32):
            fx = x - 15.5
            fy = y - 15.5
            ring_y = fx * 0.22
            if abs(fx) <= 12.2 and abs(fy - ring_y) <= 1.35:
                a_mask[y, x] = True
                apix[y, x] = (*(g_ramp[4] if fx < -1.0 else (g_ramp[3] if fx < 4.5 else g_ramp[2])), 255)
    for y in range(32):
        for x in range(32):
            if not a_mask[y, x]:
                if any(0 <= y + dy < 32 and 0 <= x + dx < 32 and a_mask[y + dy, x + dx] for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))):
                    apix[y, x] = (10, 18, 32, 255)
    Image.fromarray(apix, "RGBA").save(out / "ui_ai_gem.png")

    # Faceted Horned Boss Sovereign Great-Helm Emblem
    bb = OrthoPixelBuffer(32, 32, pitch_deg=6.0, foot_row_from_bottom=4.0)
    bb.set_camera_yaw(0.0)
    bb.add_faceted_prism((0.0, 4.5, 0.0), (0.0, 16.5, 0.0), 6.2, 6.8, 8, 1, 1, phase_deg=22.5)
    bb.add_chiseled_blade((0.0, 9.0, 6.6), (0.0, 18.5, 7.0), 1.15, 1.1, 2, 2, side_hint=(1.0, 0.0, 0.0))
    for sx in (-1.0, 1.0):
        bb.add_faceted_prism((sx * 5.0, 13.5, 0.0), (sx * 11.2, 20.5, 0.0), 2.4, 1.2, 5, 1, 3)
        bb.add_faceted_prism((sx * 11.2, 20.5, 0.0), (sx * 9.6, 25.5, 1.2), 1.2, 0.35, 5, 2, 3)
        bb.add_chiseled_blade((sx * 1.4, 9.6, 7.4), (sx * 5.4, 11.6, 6.8), 1.35, 1.25, 3, 4, side_hint=(0.0, 1.0, 0.0))
    ba, _, _ = shade_ortho_buffer(
        bb,
        {
            1: make_6tone_ramp("#181424", "#2c2540", "#453b61", "#66598a", "#8e80b5", "#b8acd9"),
            2: make_6tone_ramp("#664416", "#9c6a22", "#d49b38", "#f7cc60", "#fff2a8", "#ffffff"),
            3: make_6tone_ramp("#b81832", "#eb3248", "#ff6858", "#ffd480", "#ffffff", "#ffffff"),
        },
        emissive_mats={3: ((255, 232, 180), (255, 62, 72))},
        spec_mat_ids={1, 2}, outline_ink=(18, 8, 14),
    )
    ba.save(out / "ui_boss_emblem.png")

    # 5 Crisp 24x24 Equipment Socket Silhouette Watermarks (head, body, legs, acc, skin)
    def _save_slot_watermark(fname: str, rows: list[str]) -> None:
        h, w = 24, 24
        arr = np.zeros((h, w, 4), dtype=np.uint8)
        solid = np.zeros((h, w), dtype=bool)
        for y in range(min(h, len(rows))):
            row_s = rows[y]
            for x in range(min(w, len(row_s))):
                ch = row_s[x]
                if ch == "#":
                    arr[y, x] = (132, 162, 210, 148)
                    solid[y, x] = True
                elif ch == "+":
                    arr[y, x] = (182, 214, 250, 176)
                    solid[y, x] = True
        for y in range(h):
            for x in range(w):
                if not solid[y, x]:
                    if any(0 <= y + dy < h and 0 <= x + dx < w and solid[y + dy, x + dx] for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))):
                        arr[y, x] = (16, 22, 38, 128)
        Image.fromarray(arr, "RGBA").save(out / fname)

    _save_slot_watermark("ui_eq_head.png", [
        "........................",
        ".........++++++.........",
        ".......++######++.......",
        "......+##########+......",
        ".....+############+.....",
        ".....+####++++####+.....",
        "....+##############+....",
        "....+##############+....",
        "....+###........###+....",
        "....+###...++...###+....",
        "....+###...##...###+....",
        "....+###...##...###+....",
        "....+###...##...###+....",
        "....+###...##...###+....",
        ".....+##...##...##+.....",
        ".....+###......###+.....",
        "......+###....###+......",
        ".......+##....##+.......",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
    ])

    _save_slot_watermark("ui_eq_body.png", [
        "........................",
        "........................",
        "....++++........++++....",
        "...+####++....++####+...",
        "..+#######++++#######+..",
        "..+##################+..",
        "..+##################+..",
        "...+###+########+###+...",
        "....++.+########+.++....",
        ".......+###++###+.......",
        ".......+########+.......",
        ".......+########+.......",
        ".......+########+.......",
        ".......+########+.......",
        "......+##########+......",
        "......+##########+......",
        "......+##++++++##+......",
        "......+##########+......",
        ".......+########+.......",
        "........++####++........",
        "..........++++..........",
        "........................",
        "........................",
        "........................",
    ])
    _save_slot_watermark("ui_eq_legs.png", [
        "........................",
        "........................",
        ".....++++++++++++++.....",
        ".....+############+.....",
        ".....+############+.....",
        ".....+####++++####+.....",
        ".....+#####..#####+.....",
        ".....+#####..#####+.....",
        ".....+#####..#####+.....",
        ".....+####+..+####+.....",
        ".....+####+..+####+.....",
        ".....+####+..+####+.....",
        ".....+####+..+####+.....",
        ".....+####+..+####+.....",
        ".....+####+..+####+.....",
        ".....+####+..+####+.....",
        "....+#####+..+#####+....",
        "....+#####+..+#####+....",
        "...+######+..+######+...",
        "...+++++++....+++++++...",
        "........................",
        "........................",
        "........................",
        "........................",
    ])

    _save_slot_watermark("ui_eq_acc.png", [
        "........................",
        "........................",
        "..........++++..........",
        ".........+####+.........",
        "........+##++##+........",
        ".........++##++.........",
        "........+######+........",
        "......++########++......",
        ".....+####++++####+.....",
        "....+###++####++###+....",
        "....+###+######+###+....",
        "....+###+######+###+....",
        "....+###+######+###+....",
        "....+###++####++###+....",
        ".....+####++++####+.....",
        "......++########++......",
        "........+######+........",
        ".........+####+.........",
        "..........++++..........",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
    ])

    _save_slot_watermark("ui_eq_skin.png", [
        "........................",
        "........................",
        "...........++...........",
        "..........+##+..........",
        "....++....+##+....++....",
        "....+#+..+####+..+#+....",
        "....+##++######++##+....",
        ".....+############+.....",
        ".....+############+.....",
        "......+##########+......",
        "......+##++##++##+......",
        "......+##########+......",
        "......+##########+......",
        ".....+############+.....",
        ".....+############+.....",
        ".....+############+.....",
        "......+##########+......",
        ".......+########+.......",
        "........++####++........",
        "..........++++..........",
        "........................",
        "........................",
        "........................",
        "........................",
    ])

    # 6. Sleek Midnight Right-Middle AI Chat Panel, Suggestion Pills, 3 Rail Icons & Astral AI Muse Portrait
    _make_chamfered_9slice(
        32, 32, chamfer=2, border_w=2,
        ink=(7, 9, 18), bevel_hi=(44, 58, 94), bevel_mid=(30, 40, 68), bevel_lo=(16, 22, 38),
        fill_rgba=(10, 13, 24, 242), rivet_rgb=None, inner_facet=False,
    ).save(out / "ui_panel_midnight.png")

    _make_chamfered_9slice(
        24, 24, chamfer=2, border_w=2,
        ink=(11, 15, 28), bevel_hi=(58, 78, 122), bevel_mid=(42, 58, 92), bevel_lo=(24, 34, 56),
        fill_rgba=(27, 37, 62, 244), rivet_rgb=None, inner_facet=False,
    ).save(out / "ui_chip_pill.png")

    _make_chamfered_9slice(
        24, 24, chamfer=2, border_w=2,
        ink=(10, 22, 36), bevel_hi=(116, 232, 255), bevel_mid=(64, 168, 214), bevel_lo=(32, 74, 114),
        fill_rgba=(38, 56, 92, 250), rivet_rgb=None, inner_facet=False,
    ).save(out / "ui_chip_pill_hover.png")

    def _save_rail_icon(fname: str, rows: list[str], hi_col: tuple[int, int, int, int], mid_col: tuple[int, int, int, int]) -> None:
        h_r, w_r = 20, 20
        arr = np.zeros((h_r, w_r, 4), dtype=np.uint8)
        for y in range(min(h_r, len(rows))):
            rs = rows[y]
            for x in range(min(w_r, len(rs))):
                if rs[x] == "+":
                    arr[y, x] = hi_col
                elif rs[x] == "#":
                    arr[y, x] = mid_col
        Image.fromarray(arr, "RGBA").save(out / fname)

    _save_rail_icon("ui_rail_chat.png", [
        "....................",
        "....................",
        "...........+........",
        "..........+#+.......",
        "..........+#+.......",
        ".......+++###+++....",
        "......+#########....",
        ".......+++###+++....",
        "..........+#+.......",
        ".....+....+#+.......",
        "....+#+....+........",
        "..++###++...........",
        "...+###+............",
        "....+#+......+......",
        ".....+......+#+.....",
        "...........+###+....",
        "............+#+.....",
        ".............+......",
        "....................",
        "....................",
    ], (228, 248, 255, 255), (124, 224, 255, 255))

    _save_rail_icon("ui_rail_debug.png", [
        "....................",
        "....................",
        "...++++++++++++++...",
        "...+############+...",
        "...+#..........#+...",
        "...+#.+++.####.#+...",
        "...+#.+##.####.#+...",
        "...+#.+++......#+...",
        "...+#..........#+...",
        "...+#.####.+++.#+...",
        "...+#.####.+##.#+...",
        "...+#......+++.#+...",
        "...+#..........#+...",
        "...+#.+++.####.#+...",
        "...+#.+##.####.#+...",
        "...+#.+++......#+...",
        "...+############+...",
        "...++++++++++++++...",
        "....................",
        "....................",
    ], (222, 236, 255, 255), (144, 174, 222, 255))

    _save_rail_icon("ui_rail_update.png", [
        "....................",
        "....................",
        ".......++++++++.....",
        ".....++########++...",
        "....+##+......+##+..",
        "...+##+........+##+.",
        "..++##+.........+##.",
        ".+#####+........+##.",
        "..+####+........+##.",
        "...+##+.........+##.",
        "................+##.",
        "...+##+.........+##.",
        "...+##+........+##+.",
        "....+##+......+##+..",
        ".....++########++...",
        ".......++++++++.....",
        "....................",
        "....................",
        "....................",
        "....................",
    ], (255, 238, 176, 255), (144, 184, 238, 255))

    # Original 56x64 Pixel-Art Astral AI Muse ("Lumina") Portrait (Idle & Busy states!)
    r_av_skin = make_6tone_ramp("#754236", "#a15e4a", "#cf8267", "#eda98a", "#fad3b8", "#ffeae0")
    r_av_hair = make_6tone_ramp("#52588f", "#7e86c2", "#aeb6eb", "#dce2ff", "#f3f6ff", "#ffffff")
    r_av_tunic = make_6tone_ramp("#22194a", "#382a75", "#5643a6", "#7a66d1", "#a998f2", "#dcd4ff")
    r_av_gold = make_6tone_ramp("#6b4412", "#a86c1c", "#e0a234", "#ffd560", "#fff3a8", "#ffffff")
    r_av_cyan = make_6tone_ramp("#18568c", "#2d92d4", "#5ce0ff", "#b8f6ff", "#ecffff", "#ffffff")

    def _bake_ai_muse_portrait(fname: str, busy: bool) -> None:
        w_p, h_p = 56, 64
        buf = OrthoPixelBuffer(w_p, h_p, pitch_deg=2.0, foot_row_from_bottom=1.0)
        buf.set_camera_yaw(-20.0)

        # Back flowing astral hair silhouette (shared part_id=30 -> smooth painterly silhouette!)
        buf.add_faceted_icosphere((1.5, 29.0, -7.2), (21.5, 23.0, 11.0), 2, 30, detail=2, jitter=0.0)
        buf.add_faceted_icosphere((-4.0, 13.0, -6.0), (14.5, 15.0, 9.0), 2, 30, detail=2, jitter=0.0)
        buf.add_faceted_icosphere((12.0, 14.0, -5.0), (12.5, 15.5, 9.0), 2, 30, detail=2, jitter=0.0)

        # Shoulders, soft violet astral tunic & delicate neck
        buf.add_faceted_icosphere((0.0, 1.5, -1.2), (18.5, 10.0, 10.0), 3, 12, detail=2, jitter=0.0)
        buf.add_faceted_prism((0.0, 7.6, -0.4), (0.0, 10.6, 0.4), 10.6, 8.8, 8, 4, 13)
        buf.add_faceted_prism((0.0, 9.8, 0.4), (0.0, 21.8, 1.0), 4.8, 4.4, 8, 1, 14)

        # Soft feminine 3/4 oval face + smooth rounded chin + delicate ear
        buf.add_faceted_icosphere((0.0, 32.0, 2.2), (12.6, 14.2, 12.6), 1, 20, detail=2, jitter=0.0)
        buf.add_faceted_icosphere((-0.4, 24.4, 3.8), (8.2, 7.2, 9.4), 1, 20, detail=2, jitter=0.0)
        buf.add_faceted_icosphere((11.8, 30.2, -0.8), (3.0, 4.2, 2.8), 1, 21, detail=1, jitter=0.0)

        # Smooth sleek silver-lavender crown & swept side-parted bangs (SHARED part_id=30 -> zero cotton-ball rings!)
        buf.add_faceted_icosphere((0.8, 43.2, -0.4), (16.2, 10.2, 14.6), 2, 30, detail=2, jitter=0.0)
        # Sleek braided halo band tucked smoothly into upper crown
        for bi in range(9):
            t_b = -1.0 + 2.0 * (bi / 8.0)
            bx = t_b * 13.6 + 0.5
            by = 47.0 - (t_b * t_b) * 3.4
            bz = 6.2 - abs(t_b) * 3.6
            buf.add_faceted_icosphere((bx, by, bz), (3.2, 2.5, 2.8), 2, 30, detail=1, jitter=0.0)

        # Diagonal side-swept anime bangs tapering gracefully to the temples
        buf.add_faceted_prism((-1.2, 46.8, 9.6), (-11.6, 37.8, 9.2), 4.2, 2.4, 6, 2, 30)
        buf.add_faceted_prism((0.2, 46.6, 10.0), (11.2, 38.6, 8.6), 4.4, 2.6, 6, 2, 30)
        buf.add_faceted_prism((-2.4, 44.5, 11.4), (-6.8, 39.2, 12.2), 2.6, 0.9, 5, 2, 30)
        buf.add_faceted_prism((1.4, 44.6, 11.4), (5.8, 39.5, 12.0), 2.6, 0.9, 5, 2, 30)

        # Graceful tapered wavy locks framing both cheeks (tapered to pointed tips, zero round balls!)
        buf.add_faceted_prism((-11.0, 38.0, 8.4), (-12.4, 24.5, 8.6), 3.1, 2.2, 6, 2, 30)
        buf.add_faceted_prism((-12.4, 24.5, 8.6), (-10.6, 10.0, 8.8), 2.2, 0.7, 6, 2, 30)
        buf.add_faceted_prism((10.6, 38.5, 8.2), (11.8, 24.0, 8.4), 3.3, 2.4, 6, 2, 30)
        buf.add_faceted_prism((11.8, 24.0, 8.4), (10.0, 9.0, 8.6), 2.4, 0.7, 6, 2, 30)

        # Glowing Aether Starlight Crystal Hairpin on temple
        buf.add_faceted_icosphere((11.4, 42.2, 9.4), (2.2, 2.6, 1.8), 5, 35, detail=0)

        eye_l_c = buf.to_cam((-4.8, 32.2, 13.8))
        eye_r_c = buf.to_cam((4.4, 32.4, 13.8))
        mouth_c = buf.to_cam((-0.6, 24.2, 13.2))
        cheek_l_c = buf.to_cam((-7.8, 28.0, 12.6))
        cheek_r_c = buf.to_cam((6.4, 28.2, 12.6))

        def _stamp_muse_face(albedo: np.ndarray, _emi: np.ndarray, b: OrthoPixelBuffer) -> None:
            def to_px(v: np.ndarray) -> tuple[int, int]:
                return (int(round(float(v[0]) + b.cx_col)), int(round(h_p - 1 - b.foot_row_from_bottom - float(v[1]))))

            def put(x: int, y: int, col: tuple[int, int, int, int]) -> None:
                if 0 <= x < w_p and 0 <= y < h_p and int(b.mat[y, x]) == 1:
                    albedo[y, x] = col

            ink = (34, 18, 46, 255)
            lash = (68, 34, 88, 255)
            iris_deep = (196, 122, 18, 255) if busy else (74, 40, 168, 255)
            iris_mid = (255, 206, 72, 255) if busy else (124, 88, 244, 255)
            iris_hi = (255, 248, 204, 255) if busy else (138, 238, 255, 255)
            sclera = (250, 248, 255, 255)
            blush = (232, 118, 128, 255)
            blush_soft = (224, 142, 136, 255)
            freckle = (255, 246, 240, 255)
            brow = (128, 134, 188, 255)
            lip = (188, 78, 92, 255)

            for ex, ey, half_w in ((*to_px(eye_l_c), 2), (*to_px(eye_r_c), 3)):
                # Delicate arched upper eyelash (curved at corners, 1px slim!)
                for dx in range(-half_w, half_w + 1):
                    y_off = -2 if abs(dx) < half_w else -1
                    put(ex + dx, ey + y_off, ink if abs(dx) <= 1 else lash)
                # Sclera & sparkling multi-tone pixel iris
                for dy in (-1, 0, 1):
                    for dx in range(-half_w + 1, half_w):
                        put(ex + dx, ey + dy, sclera)
                for dy in (-1, 0, 1):
                    for dx in range(-1, 2):
                        put(ex + dx, ey + dy, iris_deep if dy == -1 else (iris_mid if dy == 0 else iris_hi))
                put(ex, ey, ink)
                put(ex - 1, ey - 1, (255, 255, 255, 255))
                put(ex + 1, ey + 1, iris_hi)
                # Delicate curved eyebrow
                for dx in range(-half_w + 1, half_w):
                    put(ex + dx, ey - 4, brow)
                put(ex - half_w, ey - 3, brow)
                put(ex + half_w, ey - 3, brow)

            # Warm coral blush + tiny starlight freckles
            for cx, cy in (to_px(cheek_l_c), to_px(cheek_r_c)):
                for dy in (-1, 0, 1):
                    for dx in (-2, -1, 0, 1, 2):
                        if abs(dx) + abs(dy) <= 2:
                            put(cx + dx, cy + dy, blush if abs(dx) <= 1 and dy == 0 else blush_soft)
                put(cx, cy, freckle)
            mx, my = to_px(mouth_c)
            put(mx - 1, my - 4, freckle)
            put(mx + 2, my - 4, freckle)

            # Warm curved smile
            for dx in (-2, -1, 0, 1, 2):
                put(mx + dx, my + (0 if abs(dx) <= 1 else -1), lip)
            put(mx, my + 1, (224, 132, 136, 255))

        a_fg, _, _ = shade_ortho_buffer(
            buf,
            {1: r_av_skin, 2: r_av_hair, 3: r_av_tunic, 4: r_av_gold, 5: r_av_gold if busy else r_av_cyan},
            emissive_mats={5: ((255, 250, 200), (255, 198, 64)) if busy else ((236, 255, 255), (84, 228, 255))},
            hair_mat_ids={2},
            spec_mat_ids={4},
            skin_mat_ids={1},
            crown_y_min=36.0,
            outline_ink=(26, 20, 44),
            post_paint_fn=_stamp_muse_face,
        )

        # Composite onto starry twilight-indigo pixel portrait card with crisp 1px outer frame!
        bg = np.zeros((h_p, w_p, 4), dtype=np.uint8)
        for y in range(h_p):
            t = y / max(1, h_p - 1)
            r_bg = int(18 + 20 * t)
            g_bg = int(18 + 16 * t)
            b_bg = int(50 + 36 * t)
            bg[y, :, 0] = r_bg
            bg[y, :, 1] = g_bg
            bg[y, :, 2] = b_bg
            bg[y, :, 3] = 255
        # Tiny sparkling cosmic stars in upper portrait corners
        for sx, sy, sc in (
            (5, 6, (164, 238, 255, 255)), (10, 12, (255, 234, 168, 255)),
            (49, 7, (255, 238, 174, 255)), (46, 15, (150, 230, 255, 255)),
            (7, 22, (212, 196, 255, 220)), (50, 24, (190, 242, 255, 220)),
        ):
            bg[sy, sx] = sc
        card = Image.fromarray(bg, "RGBA")
        card.alpha_composite(a_fg)
        cpix = np.array(card)
        frame_col = (255, 212, 92, 255) if busy else (72, 108, 166, 255)
        cpix[0, :, :] = frame_col
        cpix[h_p - 1, :, :] = frame_col
        cpix[:, 0, :] = frame_col
        cpix[:, w_p - 1, :] = frame_col
        # 1px chamfer cut on top-left and top-right corners for pixel polish
        cpix[0, 0, 3] = 0
        cpix[0, w_p - 1, 3] = 0
        Image.fromarray(cpix, "RGBA").save(out / fname)

    _bake_ai_muse_portrait("ui_ai_avatar.png", False)
    _bake_ai_muse_portrait("ui_ai_avatar_busy.png", True)


def _stamp_gemini_eyes(albedo: np.ndarray, emissive: np.ndarray, buf: OrthoPixelBuffer, anchors: dict[str, np.ndarray], busy: bool) -> None:
    """Stamp cute glowing pixel eyes on the 2D3D Gemini companion visor (cyan idle / golden busy)."""
    h, w = buf.h, buf.w
    h_len = max(1e-4, math.hypot(float(anchors["fwd_cam"][0]), float(anchors["fwd_cam"][2])))
    fwd_z = float(anchors["fwd_cam"][2]) / h_len
    if fwd_z < -0.10:
        return
    eye_col = (255, 236, 128, 255) if busy else (120, 248, 255, 255)
    emi_col = (255, 206, 68, 255) if busy else (72, 232, 255, 255)
    glint = (255, 255, 255, 255)

    def to_px(v: np.ndarray) -> tuple[int, int]:
        return (int(round(float(v[0]) + buf.cx_col)), int(round(h - 1 - buf.foot_row_from_bottom - float(v[1]))))

    def put(x: int, y: int, col: tuple[int, int, int, int], is_glint: bool = False) -> None:
        if 0 <= x < w and 0 <= y < h and int(buf.mat[y, x]) == 3:
            albedo[y, x] = col
            emissive[y, x] = (255, 255, 255, 255) if is_glint else emi_col

    keys = ("eye_l", "eye_r") if fwd_z > 0.28 else (("eye_l",) if anchors["eye_l"][2] >= anchors["eye_r"][2] else ("eye_r",))
    for ek in keys:
        ex, ey = to_px(anchors[ek])
        if busy:
            # Happy ^ ^ glowing golden eyes while thinking/coding!
            for dx, dy in ((-1, 0), (0, -1), (1, 0)):
                put(ex + dx, ey + dy, eye_col)
            put(ex, ey - 1, glint, True)
        else:
            for dy in (0, 1):
                for dx in (0, 1):
                    put(ex + dx, ey + dy, eye_col)
            put(ex, ey, glint, True)


def bake_companion_gemini() -> dict[str, Image.Image]:
    """8-dir 48x48 Animated 2D3D Pixel-PBR Chibi Gemini AI Star-Spirit Companion!
    Cols 0..3: Idle Cyan-Indigo Hover | Cols 4..7: Blazing Golden-Solar Carbon-High Thinking/Coding!
    """
    fw, fh = 48, 48
    M_BODY, M_INDIGO, M_VISOR, M_STAR_IDLE, M_STAR_BUSY, M_LILA = 1, 2, 3, 4, 5, 6
    ramps = {
        M_BODY: make_6tone_ramp("#5b6891", "#8593bd", "#b3bfe3", "#dce4fa", "#f5f8ff", "#ffffff"),
        M_INDIGO: make_6tone_ramp("#181e40", "#2a356b", "#42529c", "#6678cc", "#94a6f2", "#ccd6ff"),
        M_VISOR: make_6tone_ramp("#0c1021", "#141a33", "#1e274a", "#2b3866", "#3d4e87", "#5a70b5"),
        M_STAR_IDLE: make_6tone_ramp("#3896e8", "#5cc2ff", "#9ce8ff", "#d9f7ff", "#f2e8ff", "#ffffff"),
        M_STAR_BUSY: make_6tone_ramp("#c47514", "#f5a524", "#ffd54f", "#fff29e", "#ffffff", "#ffffff"),
        M_LILA: make_6tone_ramp("#6b45bd", "#946be8", "#bd9cff", "#e2d1ff", "#f7f0ff", "#ffffff"),
    }
    alb_s = Image.new("RGBA", (fw * 8, fh * 24), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 24), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 24), (0, 0, 0, 0))

    for r_idx, pitch_deg, yaw_deg in (
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ):
        foot_row = 8.0 if pitch_deg > 20.0 else (7.0 if pitch_deg < 0.0 else 6.0)
        for c_idx in range(8):
            busy = c_idx >= 4
            ph = (c_idx % 4) / 4.0 * math.tau
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw_deg)

            bob = math.sin(ph) * (1.8 if busy else 1.2)
            cy = 17.5 + bob
            star_mat = M_STAR_BUSY if busy else M_STAR_IDLE
            wing_flare = 22.0 + math.sin(ph) * 14.0 if busy else 6.0 + math.sin(ph) * 6.0

            # 1. Cute Pearlescent Chibi Astral Pod Body + Tapered Hover Tail (shared part_id=10)
            buf.add_faceted_icosphere((0.0, cy + 1.0, 0.0), (7.2, 7.2, 6.8), M_BODY, 10, detail=2, jitter=0.0)
            buf.add_faceted_icosphere((0.0, cy - 4.2, -0.2), (4.6, 4.8, 4.4), M_BODY, 10, detail=2, jitter=0.0)
            # Indigo collar & lower glowing wisp tail
            buf.add_faceted_prism((0.0, cy - 5.2, 0.0), (0.0, cy - 3.0, 0.0), 5.3, 6.2, 8, M_INDIGO, 11)
            buf.add_faceted_prism((0.0, cy - 7.8, -0.3), (0.0, cy - 12.2 - math.sin(ph) * 0.8, -0.8), 2.4, 0.35, 6, star_mat, 12)

            # 2. Sleek Dark-Navy Front Visor Screen (part_id=14)
            buf.add_faceted_icosphere((0.0, cy + 1.1, 4.8), (5.5, 4.1, 2.5), M_VISOR, 14, detail=2, jitter=0.0)

            # 3. Hovering Cute Wing-Fins on Left & Right Sides!
            for sx, wpid in ((-1.0, 16), (1.0, 17)):
                R_w = rot_z(sx * wing_flare)
                p0 = (sx * 7.2, cy + 0.8, -0.6)
                p1 = (sx * (12.8 if busy else 11.4), cy + (3.2 if busy else 1.6) + math.sin(ph) * 1.1, -2.0)
                buf.add_chiseled_blade(p0, p1, 2.35, 1.05, M_INDIGO, wpid, side_hint=(0.0, 1.0, 0.0), mid_t=0.45, flare_mid=1.2)
                buf.add_faceted_icosphere(p1, (1.55, 1.45, 1.35), M_LILA if not busy else M_STAR_BUSY, wpid + 2, detail=0, local_rot=R_w)

            # 4. Iconic Floating 4-Pointed Gemini Sparkle Star Crest on Crown!
            sc_y = cy + 12.6 + math.cos(ph) * 0.9
            R_st = rot_y(math.degrees(ph) * (1.0 if busy else 0.5))
            for a_dir, span in (((0.0, 1.0, 0.0), 4.8), ((1.0, 0.0, 0.0), 4.4), ((0.0, 0.0, 1.0), 3.2)):
                dv = R_st @ np.array(a_dir, dtype=np.float32) * span
                buf.add_faceted_prism((0.0, sc_y, 0.0), (float(dv[0]), sc_y + float(dv[1]), float(dv[2])), 1.45, 0.22, 4, star_mat, 22)
                buf.add_faceted_prism((0.0, sc_y, 0.0), (-float(dv[0]), sc_y - float(dv[1]), -float(dv[2])), 1.45, 0.22, 4, star_mat, 22)

            # 5. Orbiting Pixel Stardust Motes (2 idle cyan/lavender, 3 rapid golden-cyan runes busy!)
            n_motes = 3 if busy else 2
            for mi in range(n_motes):
                ma = ph + mi * (math.tau / n_motes)
                mr = 12.2 if busy else 11.2
                mx = math.cos(ma) * mr
                mz = math.sin(ma) * mr
                my = cy + 0.5 + math.sin(ma * 2.0) * (3.2 if busy else 1.8)
                m_mat = (M_STAR_BUSY if mi % 2 == 0 else M_STAR_IDLE) if busy else (M_LILA if mi == 0 else M_STAR_IDLE)
                buf.add_faceted_icosphere((mx, my, mz), (1.45, 1.75, 1.45), m_mat, 30 + mi, detail=0)

            anchors = {
                "eye_l": buf.to_cam((2.2, cy + 1.5, 7.1)),
                "eye_r": buf.to_cam((-2.4, cy + 1.5, 7.1)),
                "fwd_cam": buf.char_to_cam @ np.array([0.0, 0.0, 1.0], dtype=np.float32),
            }
            a, n, e = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats={
                    M_STAR_IDLE: ((242, 254, 255), (86, 214, 255)),
                    M_STAR_BUSY: ((255, 252, 218), (255, 198, 56)),
                    M_LILA: ((244, 232, 255), (172, 122, 255)),
                },
                spec_mat_ids={M_BODY, M_INDIGO, M_VISOR},
                outline_ink=(18, 22, 42),
                post_paint_fn=lambda al, em, b, anc=anchors, bsy=busy: _stamp_gemini_eyes(al, em, b, anc, bsy),
            )
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    out = ASSETS / "characters"
    out.mkdir(parents=True, exist_ok=True)
    alb_s.save(out / "companion_gemini_albedo.png")
    nrm_s.save(out / "companion_gemini_normal.png")
    emi_s.save(out / "companion_gemini_emissive.png")
    return {"albedo": alb_s, "normal": nrm_s, "emissive": emi_s}


def bake_2d3d_combat_vfx_sheets() -> dict[str, dict[str, Image.Image]]:
    """Bake 4 True 2D3D Animated Pixel-PBR Combat VFX Sprite Sheets (Albedo + 3D Normal + Selective HDR Emissive):
      1) vfx_slash_arc  (6x1 of 64x64) — 6-frame animated pixel melee crescent slash sweep
      2) vfx_sword_wave (6x8 of 64x64) — 8-dir x 6-frame animated 2D3D pixel flying sword-wave ("chưởng chém ra")
      3) vfx_star_bolt  (6x8 of 48x48) — 8-dir x 6-frame animated 2D3D pixel starlight comet bolt
      4) vfx_void_orb   (6x8 of 48x48) — 8-dir x 6-frame animated 2D3D pixel abyssal flame orb (Boss Malakor)
    """
    vfx_dir = ASSETS / "vfx"
    vfx_dir.mkdir(parents=True, exist_ok=True)
    out_all: dict[str, dict[str, Image.Image]] = {}

    # 1. vfx_slash_arc (6 cols x 1 row of 64x64 — crisp stepped pixel crescent sweep, tintable via shader!)
    sw, sh = 64, 64
    sa_alb = Image.new("RGBA", (sw * 6, sh), (0, 0, 0, 0))
    sa_nrm = Image.new("RGBA", (sw * 6, sh), (128, 128, 255, 0))
    sa_emi = Image.new("RGBA", (sw * 6, sh), (0, 0, 0, 0))
    slash_ramp = make_6tone_ramp("#2a3047", "#5c678a", "#9aa6c9", "#d4def5", "#f2f6ff", "#ffffff")
    # Angle range (deg, 0 = straight ahead up -Y, -90 = left, +90 = right) & crescent thickness per frame
    slash_frames = [
        (-110.0, -35.0, 22.0, 28.5, 0.72),
        (-96.0, 32.0, 17.5, 29.5, 1.00),
        (-74.0, 94.0, 14.5, 30.0, 1.00),
        (-18.0, 112.0, 18.0, 29.2, 0.90),
        (36.0, 116.0, 21.5, 28.5, 0.75),
        (72.0, 120.0, 24.0, 28.0, 0.55),
    ]
    cx, cy = 31.5, 34.5
    for fi, (a0_d, a1_d, r_in_base, r_out_base, intensity) in enumerate(slash_frames):
        alb = np.zeros((sh, sw, 4), dtype=np.uint8)
        nrm = np.zeros((sh, sw, 4), dtype=np.uint8)
        nrm[:, :] = (128, 128, 255, 0)
        emi = np.zeros((sh, sw, 4), dtype=np.uint8)
        mask_body = np.zeros((sh, sw), dtype=bool)
        mask_core = np.zeros((sh, sw), dtype=bool)

        span_d = max(1.0, a1_d - a0_d)
        for y in range(sh):
            for x in range(sw):
                dx = x - cx
                dy = -(y - cy)  # +dy = forward (up in texture)
                r = math.hypot(dx, dy)
                if r < 10.0 or r > 31.0:
                    continue
                ang_d = math.degrees(math.atan2(dx, dy))
                if ang_d < a0_d or ang_d > a1_d:
                    continue
                t_arc = (ang_d - a0_d) / span_d  # 0 = tail, 1 = leading razor tip
                taper = math.sin(min(1.0, t_arc * 1.15) * math.pi) ** 0.65
                r_out = r_out_base - (1.0 - taper) * 1.4
                thick = (r_out_base - r_in_base) * (0.28 + 0.72 * taper)
                r_in = r_out - thick
                # Secondary inner shock-wave ribbon on peak frames 1..3
                in_main = (r_in <= r <= r_out)
                in_sub = (fi in (1, 2, 3)) and (r_in - 5.2 <= r <= r_in - 2.6) and (0.22 <= t_arc <= 0.92)
                if not in_main and not in_sub:
                    continue
                # Dissolve into stepped pixel streaks on frames 4..5
                if fi >= 4 and ((x + y * 2 + fi) % 3 == 0) and t_arc < 0.72:
                    continue
                if fi == 5 and ((x * 3 + y) % 2 == 0):
                    continue

                if in_main:
                    u_rad = clamp01 = max(0.0, min(1.0, (r - r_in) / max(0.5, thick)))
                    tone_f = (u_rad * 0.68 + t_arc * 0.32) * intensity
                    idx = min(5, max(1, int(tone_f * 5.6)))
                    alb[y, x] = (*slash_ramp[idx], 255)
                    mask_body[y, x] = True
                    # 3D beveled normal pointing outward along crescent ridge + +Z
                    nx = (dx / max(1.0, r)) * (u_rad * 2.0 - 1.0) * 0.75
                    ny = (-dy / max(1.0, r)) * (u_rad * 2.0 - 1.0) * 0.75
                    nz = math.sqrt(max(0.15, 1.0 - nx * nx - ny * ny))
                    nrm[y, x] = (int((nx * 0.5 + 0.5) * 255), int((ny * 0.5 + 0.5) * 255), int((nz * 0.5 + 0.5) * 255), 255)
                    if u_rad > 0.66 or (t_arc > 0.78 and u_rad > 0.35):
                        mask_core[y, x] = True
                        emi[y, x] = (255, 255, 255, 255)
                    elif u_rad > 0.42:
                        emi[y, x] = (188, 198, 224, 220)
                else:
                    alb[y, x] = (*slash_ramp[3], 255)
                    nrm[y, x] = (128, 128, 255, 255)
                    emi[y, x] = (196, 208, 232, 200)
                    mask_body[y, x] = True

        # Crisp 1px dark outline ONLY along shaded non-emissive trailing edge (un-outlined glowing leading edge!)
        ink = (*slash_ramp[0], 255)
        for y in range(1, sh - 1):
            for x in range(1, sw - 1):
                if not mask_body[y, x]:
                    adj_body = any(mask_body[y + dy, x + dx] for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)))
                    adj_core = any(mask_core[y + dy, x + dx] for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)))
                    if adj_body and not adj_core:
                        alb[y, x] = ink
                        nrm[y, x] = (128, 128, 255, 255)

        # Flying crisp pixel sparks bursting off the leading edge!
        spark_angles = [a1_d - 6.0, a1_d - 24.0, a0_d + span_d * 0.55, a0_d + 14.0]
        for si, sang in enumerate(spark_angles):
            sr = r_out_base - 1.0 + (si % 2) * 3.0 - (2.0 if si == 3 else 0.0)
            sx = int(round(cx + math.sin(math.radians(sang)) * sr))
            sy = int(round(cy - math.cos(math.radians(sang)) * sr))
            if 2 <= sx < sw - 2 and 2 <= sy < sh - 2:
                alb[sy, sx] = (255, 255, 255, 255)
                emi[sy, sx] = (255, 255, 255, 255)
                nrm[sy, sx] = (128, 128, 255, 255)
                if fi in (1, 2, 3) and si < 2:
                    for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        alb[sy + oy, sx + ox] = (*slash_ramp[4], 255)
                        emi[sy + oy, sx + ox] = (225, 232, 255, 230)
                        nrm[sy + oy, sx + ox] = (128, 128, 255, 255)

        sa_alb.paste(Image.fromarray(alb, "RGBA"), (fi * sw, 0))
        sa_nrm.paste(Image.fromarray(nrm, "RGBA"), (fi * sw, 0))
        sa_emi.paste(Image.fromarray(emi, "RGBA"), (fi * sw, 0))

    sa_alb.save(vfx_dir / "vfx_slash_arc_albedo.png")
    sa_nrm.save(vfx_dir / "vfx_slash_arc_normal.png")
    sa_emi.save(vfx_dir / "vfx_slash_arc_emissive.png")
    out_all["vfx_slash_arc"] = {"albedo": sa_alb, "normal": sa_nrm, "emissive": sa_emi}

    # 2. vfx_sword_wave (6 cols x 8 rows of 64x64 — 8-Dir x 6-Frame Animated 2D3D Pixel Flying Sword-Wave!)
    ww, wh = 64, 64
    M_W_BODY, M_W_EDGE, M_W_WAKE = 1, 2, 3
    wave_ramps = {
        M_W_BODY: make_6tone_ramp("#2e334a", "#636d91", "#a2aed4", "#d7e0f7", "#f2f6ff", "#ffffff"),
        M_W_EDGE: make_6tone_ramp("#b8c4e8", "#dce4ff", "#f2f6ff", "#ffffff", "#ffffff", "#ffffff"),
        M_W_WAKE: make_6tone_ramp("#24283b", "#4e5678", "#8894bd", "#c2cceb", "#e8eeff", "#ffffff"),
    }
    sw_alb = Image.new("RGBA", (ww * 6, wh * 8), (0, 0, 0, 0))
    sw_nrm = Image.new("RGBA", (ww * 6, wh * 8), (128, 128, 255, 0))
    sw_emi = Image.new("RGBA", (ww * 6, wh * 8), (0, 0, 0, 0))

    for r_idx, (_dk, _lbl, yaw_deg) in enumerate(TURNAROUND_DIRS):
        for c_idx in range(6):
            ph = c_idx / 6.0 * math.tau
            buf = OrthoPixelBuffer(ww, wh, pitch_deg=8.5, foot_row_from_bottom=30.0)
            buf.set_camera_yaw(yaw_deg)

            # Sleek Sweeping Curved Crescent Energy Wave (NO chunky comb-teeth!) + subtle cross-arch for FRONT/BACK readability!
            R_main = rot_z(22.0 + math.sin(ph) * 4.0)
            R_cross = rot_z(-42.0 - math.cos(ph) * 3.5)
            pulse = 1.0 + 0.07 * math.sin(ph)

            def _add_crescent_arc(R_arc: np.ndarray, span_h: float, fwd_arch: float, width_z: float, thick_x: float, pid_base: int) -> None:
                n_seg = 8
                pts_front = []
                pts_mid = []
                pts_back = []
                for si in range(n_seg + 1):
                    u = (si / n_seg) * 2.0 - 1.0  # -1..+1 along arc
                    vy = u * span_h * pulse
                    vz_lead = fwd_arch * (1.0 - 0.92 * u * u)
                    taper_w = max(0.14, 1.0 - 0.86 * u * u)
                    v_f = R_arc @ np.array([0.0, vy, vz_lead + width_z * 0.45 * taper_w], dtype=np.float32)
                    v_m = R_arc @ np.array([0.0, vy, vz_lead - width_z * 0.25 * taper_w], dtype=np.float32)
                    v_b = R_arc @ np.array([0.0, vy, vz_lead - width_z * 0.95 * taper_w], dtype=np.float32)
                    pts_front.append((float(v_f[0]), float(v_f[1]), float(v_f[2])))
                    pts_mid.append((float(v_m[0]), float(v_m[1]), float(v_m[2])))
                    pts_back.append((float(v_b[0]), float(v_b[1]), float(v_b[2])))
                for si in range(n_seg):
                    u_m = abs(((si + 0.5) / n_seg) * 2.0 - 1.0)
                    taper = max(0.22, 1.0 - 0.78 * u_m * u_m)
                    # Wide smooth crescent energy body (shared part_id -> continuous flowing arc, zero choppy teeth!)
                    buf.add_chiseled_blade(pts_mid[si], pts_mid[si + 1], width_z * 0.72 * taper, thick_x * taper, M_W_BODY, pid_base, side_hint=(0.0, 0.0, 1.0))
                    buf.add_chiseled_blade(pts_back[si], pts_back[si + 1], width_z * 0.42 * taper, thick_x * 0.75 * taper, M_W_WAKE, pid_base, side_hint=(0.0, 0.0, 1.0))
                    # Blazing un-outlined white-hot leading razor arc!
                    buf.add_faceted_prism(pts_front[si], pts_front[si + 1], 1.75 * taper, 1.75 * taper, 5, M_W_EDGE, pid_base + 1)

            _add_crescent_arc(R_main, 21.5, 13.0, 7.6, 2.3, 10)
            _add_crescent_arc(R_cross, 10.5, 8.2, 3.8, 1.5, 14)

            # 6 Delicate Detached Pixel Energy Sparks trailing cleanly behind the crescent curve!
            for sp_i in range(6):
                sa = ph + sp_i * (math.tau / 6.0)
                u_s = (sp_i / 5.0) * 1.6 - 0.8
                sz = -3.0 - ((c_idx * 2 + sp_i * 3) % 10)
                sp_v = R_main @ np.array([math.cos(sa) * 2.2, u_s * 17.5 + math.sin(sa) * 2.2, sz - 4.0 * u_s * u_s], dtype=np.float32)
                buf.add_faceted_icosphere((float(sp_v[0]), float(sp_v[1]), float(sp_v[2])), (1.25, 1.25, 1.65), M_W_EDGE, 30 + sp_i, detail=0)

            a, n, e = shade_ortho_buffer(
                buf, wave_ramps,
                emissive_mats={M_W_EDGE: ((255, 255, 255), (218, 224, 240))},
                spec_mat_ids={M_W_BODY},
                outline_ink=(26, 20, 36),
            )
            sw_alb.paste(a, (c_idx * ww, r_idx * wh))
            sw_nrm.paste(n, (c_idx * ww, r_idx * wh))
            sw_emi.paste(e, (c_idx * ww, r_idx * wh))

    sw_alb.save(vfx_dir / "vfx_sword_wave_albedo.png")
    sw_nrm.save(vfx_dir / "vfx_sword_wave_normal.png")
    sw_emi.save(vfx_dir / "vfx_sword_wave_emissive.png")
    out_all["vfx_sword_wave"] = {"albedo": sw_alb, "normal": sw_nrm, "emissive": sw_emi}

    # 3. vfx_star_bolt (6 cols x 8 rows of 48x48 — 8-Dir x 6-Frame Animated 2D3D Pixel Starlight Comet!)
    bw, bh = 48, 48
    sb_alb = Image.new("RGBA", (bw * 6, bh * 8), (0, 0, 0, 0))
    sb_nrm = Image.new("RGBA", (bw * 6, bh * 8), (128, 128, 255, 0))
    sb_emi = Image.new("RGBA", (bw * 6, bh * 8), (0, 0, 0, 0))
    for r_idx, (_dk, _lbl, yaw_deg) in enumerate(TURNAROUND_DIRS):
        for c_idx in range(6):
            ph = c_idx / 6.0 * math.tau
            buf = OrthoPixelBuffer(bw, bh, pitch_deg=8.5, foot_row_from_bottom=23.0)
            buf.set_camera_yaw(yaw_deg)
            R_spin = rot_z(math.degrees(ph))
            # 4-Pointed Pixel Star Spearhead + Shaded Body Core
            buf.add_faceted_icosphere((0.0, 0.0, 5.0), (4.2, 4.2, 5.2), M_W_BODY, 10, detail=0, local_rot=R_spin)
            buf.add_faceted_prism((0.0, 0.0, 5.0), (0.0, 0.0, 14.2), 2.8, 0.35, 4, M_W_EDGE, 11)
            for a_d in ((1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0)):
                dv = R_spin @ np.array([a_d[0] * 7.8, a_d[1] * 7.8, 0.0], dtype=np.float32)
                buf.add_faceted_prism((0.0, 0.0, 4.8), (float(dv[0]), float(dv[1]), 2.6), 1.65, 0.25, 4, M_W_EDGE, 12)
            # Animated Helical Twin Comet Tail Ribbons streaming in -Z!
            for ti in range(2):
                a_t = ph + ti * math.pi
                p0 = (math.cos(a_t) * 2.2, math.sin(a_t) * 2.2, 2.5)
                p1 = (math.cos(a_t + 1.2) * 3.8, math.sin(a_t + 1.2) * 3.8, -5.5)
                p2 = (math.cos(a_t + 2.4) * 2.4, math.sin(a_t + 2.4) * 2.4, -14.0)
                buf.add_faceted_prism(p0, p1, 1.65, 1.15, 5, M_W_BODY, 15 + ti)
                buf.add_faceted_prism(p1, p2, 1.15, 0.30, 5, M_W_EDGE, 17 + ti)
            for si in range(3):
                sa = ph + si * 2.1
                buf.add_faceted_icosphere((math.cos(sa) * 5.2, math.sin(sa) * 5.2, -3.0 - si * 4.2), (1.3, 1.3, 1.3), M_W_EDGE, 20 + si, detail=0)

            a, n, e = shade_ortho_buffer(
                buf, wave_ramps,
                emissive_mats={M_W_EDGE: ((255, 255, 255), (210, 232, 255))},
                spec_mat_ids={M_W_BODY},
                outline_ink=(18, 28, 48),
            )
            sb_alb.paste(a, (c_idx * bw, r_idx * bh))
            sb_nrm.paste(n, (c_idx * bw, r_idx * bh))
            sb_emi.paste(e, (c_idx * bw, r_idx * bh))

    sb_alb.save(vfx_dir / "vfx_star_bolt_albedo.png")
    sb_nrm.save(vfx_dir / "vfx_star_bolt_normal.png")
    sb_emi.save(vfx_dir / "vfx_star_bolt_emissive.png")
    out_all["vfx_star_bolt"] = {"albedo": sb_alb, "normal": sb_nrm, "emissive": sb_emi}

    # 4. vfx_void_orb (6 cols x 8 rows of 48x48 — 8-Dir x 6-Frame Animated 2D3D Pixel Boss Abyssal Flame Orb!)
    M_VO_CORE, M_VO_FLAME, M_VO_GOLD = 1, 2, 3
    vo_ramps = {
        M_VO_CORE: make_6tone_ramp("#12081a", "#261030", "#45194a", "#6e2666", "#a83b80", "#e6739f"),
        M_VO_FLAME: make_6tone_ramp("#941226", "#d9233e", "#ff5247", "#ff9e52", "#ffe896", "#ffffff"),
        M_VO_GOLD: make_6tone_ramp("#7d4d14", "#bd791e", "#f2b438", "#ffe066", "#fff7bd", "#ffffff"),
    }
    vo_alb = Image.new("RGBA", (bw * 6, bh * 8), (0, 0, 0, 0))
    vo_nrm = Image.new("RGBA", (bw * 6, bh * 8), (128, 128, 255, 0))
    vo_emi = Image.new("RGBA", (bw * 6, bh * 8), (0, 0, 0, 0))
    for r_idx, (_dk, _lbl, yaw_deg) in enumerate(TURNAROUND_DIRS):
        for c_idx in range(6):
            ph = c_idx / 6.0 * math.tau
            buf = OrthoPixelBuffer(bw, bh, pitch_deg=8.5, foot_row_from_bottom=23.0)
            buf.set_camera_yaw(yaw_deg)
            pulse = 1.0 + 0.08 * math.sin(ph)
            buf.add_faceted_icosphere((0.0, 0.0, 0.0), (6.4 * pulse, 6.4 * pulse, 6.4 * pulse), M_VO_CORE, 10, detail=1, jitter=0.06, seed=7)
            # Glowing fiery inner eye/slit on front + back
            buf.add_faceted_icosphere((0.0, 0.0, 5.2), (2.4, 3.6, 2.0), M_VO_FLAME, 11, detail=0)
            # 4 Animated Swirling Void-Flame Tongues licking backward & upward!
            for fi in range(4):
                fa = ph + fi * (math.tau / 4.0)
                p0 = (math.cos(fa) * 5.2, math.sin(fa) * 5.2, 1.5)
                p1 = (math.cos(fa + 0.55) * 9.8, math.sin(fa + 0.55) * 9.8 + 2.5, -5.8)
                buf.add_chiseled_blade(p0, p1, 2.3, 1.15, M_VO_FLAME, 14 + fi, side_hint=(0.0, 1.0, 0.0))
            # 3 Orbiting Golden-Crimson Pixel Rune Sparks!
            for ri in range(3):
                ra = -ph + ri * (math.tau / 3.0)
                buf.add_faceted_icosphere((math.cos(ra) * 11.2, math.sin(ra) * 7.4, math.sin(ra) * 6.5), (1.7, 1.9, 1.7), M_VO_GOLD, 20 + ri, detail=0)

            a, n, e = shade_ortho_buffer(
                buf, vo_ramps,
                emissive_mats={
                    M_VO_FLAME: ((255, 240, 195), (255, 62, 74)),
                    M_VO_GOLD: ((255, 248, 205), (255, 178, 52)),
                },
                spec_mat_ids={M_VO_CORE},
                outline_ink=(20, 8, 20),
            )
            vo_alb.paste(a, (c_idx * bw, r_idx * bh))
            vo_nrm.paste(n, (c_idx * bw, r_idx * bh))
            vo_emi.paste(e, (c_idx * bw, r_idx * bh))

    vo_alb.save(vfx_dir / "vfx_void_orb_albedo.png")
    vo_nrm.save(vfx_dir / "vfx_void_orb_normal.png")
    vo_emi.save(vfx_dir / "vfx_void_orb_emissive.png")
    out_all["vfx_void_orb"] = {"albedo": vo_alb, "normal": vo_nrm, "emissive": vo_emi}

    # 5. Dedicated True 2D3D Pixel-PBR Transformation VFX & Clean Energy Facet Pack
    tf_pack = bake_2d3d_transform_vfx_assets()
    out_all.update(tf_pack)
    return out_all


def bake_2d3d_transform_vfx_assets() -> dict[str, dict[str, Image.Image]]:
    """Bake True 2D3D Pixel-PBR Skin-Transformation & Magical Burst Textures (32 texels/m, FILTER_NEAREST):
      1) vfx_transform_burst_{albedo,normal,emissive}.png (8x1 of 64x64) — 8-frame scalloped cloud puff + HDR 4-pt stars!
      2) vfx_magic_sigil_{albedo,emissive}.png (64x64) — Pixel-art octagonal ground transformation rune circle!
      3) vfx_star_sparkle_{albedo,emissive}.png (4x1 of 16x16) — 4 crisp pixel sparkle/gem/mini-puff particle sprites!
      4) vfx_energy_facet.png (32x32) — Clean radiant pixel energy facet texture (zero cobblestone cracks) for rings/pillars!
    """
    vfx_dir = ASSETS / "vfx"
    vfx_dir.mkdir(parents=True, exist_ok=True)
    out_tf: dict[str, dict[str, Image.Image]] = {}

    # 1. vfx_transform_burst (8 cols x 1 row of 64x64 = 512x64)
    tw, th = 64, 64
    M_TF_PUFF, M_TF_RIBBON, M_TF_STAR = 1, 2, 3
    tf_ramps = {
        M_TF_PUFF: make_6tone_ramp("#2c2545", "#5a5082", "#9690c4", "#cbc8ed", "#e6e5fa", "#f2f1ff"),
        M_TF_RIBBON: make_6tone_ramp("#3b3561", "#756ea8", "#b5b2de", "#e4e3fa", "#f7f7ff", "#ffffff"),
        M_TF_STAR: make_6tone_ramp("#b8c8f2", "#dce6ff", "#f2f6ff", "#ffffff", "#ffffff", "#ffffff"),
    }
    tf_alb = Image.new("RGBA", (tw * 8, th), (0, 0, 0, 0))
    tf_nrm = Image.new("RGBA", (tw * 8, th), (128, 128, 255, 0))
    tf_emi = Image.new("RGBA", (tw * 8, th), (0, 0, 0, 0))

    def _add_4pt_star(buf: OrthoPixelBuffer, ctr: tuple[float, float, float], span: float, r_mid: float, pid: int, rot_deg: float = 0.0) -> None:
        R_s = rot_z(rot_deg)
        cx0, cy0, cz0 = ctr
        buf.add_faceted_icosphere(ctr, (r_mid * 1.15, r_mid * 1.15, r_mid * 1.05), M_TF_STAR, pid, detail=0)
        for ax, ay in ((1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0)):
            dv = R_s @ np.array([ax * span, ay * span, 0.0], dtype=np.float32)
            tip = (cx0 + float(dv[0]), cy0 + float(dv[1]), cz0)
            buf.add_faceted_prism(ctr, tip, r_mid, 0.28, 4, M_TF_STAR, pid)

    def _add_ribbon_arc(buf: OrthoPixelBuffer, rad: float, tilt_deg: float, start_deg: float, span_deg: float, thick: float, pid: int) -> None:
        R_t = rot_z(tilt_deg) @ rot_x(54.0)
        segs = 10
        pts: list[tuple[float, float, float]] = []
        for si in range(segs + 1):
            a = math.radians(start_deg + (si / segs) * span_deg)
            v = R_t @ np.array([math.cos(a) * rad, math.sin(a) * rad, 0.0], dtype=np.float32)
            pts.append((float(v[0]), float(v[1]), float(v[2]) + 1.5))
        for si in range(segs):
            u_m = (si + 0.5) / segs
            tap = max(0.32, math.sin(u_m * math.pi) ** 0.65)
            mat_seg = M_TF_STAR if (0.30 <= u_m <= 0.70) else M_TF_RIBBON
            buf.add_faceted_prism(pts[si], pts[si + 1], thick * tap, thick * tap, 5, mat_seg, pid)

    def _stamp_pixel_sparkle(albedo: np.ndarray, emissive: np.ndarray, px: int, py: int, arm_len: int, bright_edge: bool = True) -> None:
        h_s, w_s = albedo.shape[:2]
        if not (arm_len + 2 <= px < w_s - arm_len - 2 and arm_len + 2 <= py < h_s - arm_len - 2):
            return
        albedo[py, px] = (255, 255, 255, 255)
        emissive[py, px] = (255, 255, 255, 255)
        for d in range(1, arm_len + 1):
            col = (242, 246, 255, 255) if (d < arm_len or bright_edge) else (196, 210, 244, 255)
            ecol = (232, 242, 255, 240) if d < arm_len else (184, 204, 248, 210)
            for ox, oy in ((d, 0), (-d, 0), (0, d), (0, -d)):
                albedo[py + oy, px + ox] = col
                emissive[py + oy, px + ox] = ecol

    for fi in range(8):
        buf = OrthoPixelBuffer(tw, th, pitch_deg=8.5, foot_row_from_bottom=31.5)
        buf.set_camera_yaw(0.0)
        spark_stamps: list[tuple[int, int, int]] = []

        if fi == 0:
            # Frame 0: Ignition Flash — Tight 6-lobe scalloped inner puff + blazing central 4-point diamond star!
            for li in range(6):
                ang = li * (math.tau / 6.0) + 0.25
                rad_l = 6.2
                sz_l = 5.0 if (li % 2 == 0) else 4.3
                buf.add_faceted_icosphere((math.cos(ang) * rad_l, math.sin(ang) * rad_l, -1.5), (sz_l, sz_l, sz_l * 0.9), M_TF_PUFF, 10, detail=1, jitter=0.0)
            _add_4pt_star(buf, (0.0, 0.0, 4.5), 13.0, 2.8, 30, 0.0)
            _add_4pt_star(buf, (0.0, 0.0, 4.0), 7.8, 1.8, 31, 45.0)
            for si in range(4):
                sa = si * (math.tau / 4.0) + 0.78
                spark_stamps.append((int(round(32 + math.cos(sa) * 14.5)), int(round(32 - math.sin(sa) * 14.5)), 2))
        elif fi == 1:
            # Frame 1: Bursting 8-lobe marshmallow puff + twin tilted 3D aura ribbons + 4 shooting 4-pt stars!
            for li in range(8):
                ang = li * (math.tau / 8.0) + 0.15
                rad_l = 10.8 if (li % 2 == 0) else 9.6
                sz_l = 5.8 if (li % 2 == 0) else 4.8
                buf.add_faceted_icosphere((math.cos(ang) * rad_l, math.sin(ang) * rad_l, -1.8), (sz_l, sz_l, sz_l * 0.88), M_TF_PUFF, 10, detail=1, jitter=0.0)
            _add_ribbon_arc(buf, 14.2, 26.0, -35.0, 210.0, 1.55, 20)
            _add_ribbon_arc(buf, 14.2, -26.0, 145.0, 210.0, 1.45, 21)
            _add_4pt_star(buf, (0.0, 0.0, 5.2), 9.0, 2.0, 30, 12.0)
            for si in range(4):
                sa = si * (math.tau / 4.0) + 0.45
                _add_4pt_star(buf, (math.cos(sa) * 15.8, math.sin(sa) * 15.8, 3.4), 4.6, 1.35, 32 + si, 0.0)
        elif fi == 2:
            # Frame 2: Lush 10-lobe overlapping scalloped cloud-ring opening a center peek + twin ribbon halo + 6 stars!
            for li in range(10):
                ang = li * (math.tau / 10.0) + 0.22
                rad_l = 13.8 if (li % 2 == 0) else 12.6
                sz_l = 6.3 if (li % 2 == 0) else 5.2
                buf.add_faceted_icosphere((math.cos(ang) * rad_l, math.sin(ang) * rad_l, -1.4), (sz_l, sz_l, sz_l * 0.86), M_TF_PUFF, 10, detail=1, jitter=0.0)
            _add_ribbon_arc(buf, 17.8, 22.0, 10.0, 210.0, 1.45, 20)
            _add_ribbon_arc(buf, 17.2, -24.0, 190.0, 200.0, 1.35, 21)
            for si in range(6):
                sa = si * (math.tau / 6.0) + 0.20
                _add_4pt_star(buf, (math.cos(sa) * 19.6, math.sin(sa) * 19.6, 3.6), 4.4 if si % 2 == 0 else 3.2, 1.25, 32 + si, 0.0)
        elif fi == 3:
            # Frame 3 (Hero Reveal Peak!): Billowing 10-lobe scalloped cloud-halo with clear center window + twin ribbons + 6 stars!
            for li in range(10):
                ang = li * (math.tau / 10.0) + 0.38
                rad_l = 17.0 if (li % 2 == 0) else 15.6
                sz_l = 5.9 if (li % 2 == 0) else 4.9
                buf.add_faceted_icosphere((math.cos(ang) * rad_l, math.sin(ang) * rad_l, -1.0), (sz_l, sz_l, sz_l * 0.85), M_TF_PUFF, 10, detail=1, jitter=0.0)
            _add_ribbon_arc(buf, 20.6, 18.0, 35.0, 195.0, 1.30, 20)
            _add_ribbon_arc(buf, 19.8, -20.0, 215.0, 175.0, 1.15, 21)
            for si in range(6):
                sa = si * (math.tau / 6.0) + 0.52
                _add_4pt_star(buf, (math.cos(sa) * 21.8, math.sin(sa) * 21.8, 3.8), 4.3 if si % 2 == 0 else 3.1, 1.2, 32 + si, 0.0)
            for si in range(4):
                sa = si * (math.tau / 4.0) + 0.15
                spark_stamps.append((int(round(32 + math.cos(sa) * 11.2)), int(round(32 - math.sin(sa) * 11.2)), 2))
        elif fi == 4:
            # Frame 4: 4 Fluffy Multi-Lobe Scalloped Cloudlets breaking outward + 6 crisp pixel stars!
            for ci in range(4):
                ca = ci * (math.tau / 4.0) + 0.55
                cx_c, cy_c = math.cos(ca) * 18.6, math.sin(ca) * 18.6
                tx_c, ty_c = -math.sin(ca), math.cos(ca)
                pid_c = 10 + ci
                buf.add_faceted_icosphere((cx_c, cy_c, -0.6), (4.5, 4.3, 3.8), M_TF_PUFF, pid_c, detail=1, jitter=0.0)
                buf.add_faceted_icosphere((cx_c + tx_c * 3.8, cy_c + ty_c * 3.8, -0.7), (3.3, 3.2, 2.9), M_TF_PUFF, pid_c, detail=1, jitter=0.0)
                buf.add_faceted_icosphere((cx_c - tx_c * 3.6, cy_c - ty_c * 3.6, -0.7), (3.1, 3.0, 2.8), M_TF_PUFF, pid_c, detail=1, jitter=0.0)
            for si in range(4):
                sa = si * (math.tau / 4.0) + 1.32
                _add_4pt_star(buf, (math.cos(sa) * 21.5, math.sin(sa) * 21.5, 3.5), 3.8, 1.15, 32 + si, 0.0)
            for si in range(4):
                sa = si * (math.tau / 4.0) + 0.18
                spark_stamps.append((int(round(32 + math.cos(sa) * 14.5)), int(round(32 - math.sin(sa) * 14.5)), 2))
        elif fi == 5:
            # Frame 5: 4 Smaller 2-Lobe Cute Cloudlets + crisp 5x5 & 3x3 pixel '+' cross-sparkles!
            for ci in range(4):
                ca = ci * (math.tau / 4.0) + 0.72
                cx_c, cy_c = math.cos(ca) * 20.4, math.sin(ca) * 20.4
                tx_c, ty_c = -math.sin(ca), math.cos(ca)
                pid_c = 10 + ci
                buf.add_faceted_icosphere((cx_c, cy_c, 0.0), (3.3, 3.2, 2.8), M_TF_PUFF, pid_c, detail=1, jitter=0.0)
                buf.add_faceted_icosphere((cx_c + tx_c * 2.8, cy_c + ty_c * 2.8, -0.2), (2.4, 2.3, 2.1), M_TF_PUFF, pid_c, detail=1, jitter=0.0)
            for si in range(8):
                sa = si * (math.tau / 8.0) + 0.35
                sr = 22.8 if si % 2 == 0 else 16.5
                spark_stamps.append((int(round(32 + math.cos(sa) * sr)), int(round(32 - math.sin(sa) * sr)), 2 if si % 2 == 0 else 1))
        elif fi == 6:
            # Frame 6: 4 Delicate Wisp-Puffs + twinkling pixel stars!
            for ci in range(4):
                ca = ci * (math.tau / 4.0) + 0.88
                cx_c, cy_c = math.cos(ca) * 21.6, math.sin(ca) * 21.6
                tx_c, ty_c = -math.sin(ca), math.cos(ca)
                pid_c = 10 + ci
                buf.add_faceted_icosphere((cx_c, cy_c, 0.0), (2.2, 2.1, 1.9), M_TF_PUFF, pid_c, detail=0, jitter=0.0)
                buf.add_faceted_icosphere((cx_c + tx_c * 1.9, cy_c + ty_c * 1.9, 0.0), (1.6, 1.6, 1.5), M_TF_PUFF, pid_c, detail=0, jitter=0.0)
            for si in range(10):
                sa = si * (math.tau / 10.0) + 0.25
                sr = 23.2 if si % 2 == 0 else 16.8
                spark_stamps.append((int(round(32 + math.cos(sa) * sr)), int(round(32 - math.sin(sa) * sr)), 2 if si % 3 == 0 else 1))
        else:
            # Frame 7: Final gentle starlight glints dissolving cleanly inside [7..56]
            for si in range(10):
                sa = si * (math.tau / 10.0) + 0.55
                sr = 22.5 if si % 2 == 0 else 15.0
                spark_stamps.append((int(round(32 + math.cos(sa) * sr)), int(round(32 - math.sin(sa) * sr)), 1 if si % 2 == 0 else 0))

        def _post_tf_sparks(albedo: np.ndarray, emissive: np.ndarray, _b: OrthoPixelBuffer, stamps=spark_stamps) -> None:
            for sx, sy, slen in stamps:
                _stamp_pixel_sparkle(albedo, emissive, sx, sy, slen)

        a, n, e = shade_ortho_buffer(
            buf, tf_ramps,
            emissive_mats={M_TF_STAR: ((255, 255, 255), (214, 228, 255))},
            spec_mat_ids={M_TF_RIBBON},
            outline_ink=(28, 20, 44),
            post_paint_fn=_post_tf_sparks,
        )
        tf_alb.paste(a, (fi * tw, 0))
        tf_nrm.paste(n, (fi * tw, 0))
        tf_emi.paste(e, (fi * tw, 0))

    tf_alb.save(vfx_dir / "vfx_transform_burst_albedo.png")
    tf_nrm.save(vfx_dir / "vfx_transform_burst_normal.png")
    tf_emi.save(vfx_dir / "vfx_transform_burst_emissive.png")
    out_tf["vfx_transform_burst"] = {"albedo": tf_alb, "normal": tf_nrm, "emissive": tf_emi}

    # 2. vfx_magic_sigil_{albedo,emissive}.png (64x64 RGBA Ground Pixel-Art Octagonal Rune Circle!)
    sg_s = 64
    sg_alb = np.zeros((sg_s, sg_s, 4), dtype=np.uint8)
    sg_emi = np.zeros((sg_s, sg_s, 4), dtype=np.uint8)
    sg_core = np.zeros((sg_s, sg_s), dtype=bool)
    sg_tone = np.zeros((sg_s, sg_s), dtype=np.uint8)
    sg_pal = [
        (146, 162, 212),
        (198, 212, 246),
        (238, 244, 255),
        (255, 255, 255),
    ]
    cx_s = 31.5
    cy_s = 31.5

    def _dist_seg(px: float, py: float, ax: float, ay: float, bx: float, by: float) -> float:
        vx, vy = bx - ax, by - ay
        l2 = vx * vx + vy * vy
        t = max(0.0, min(1.0, ((px - ax) * vx + (py - ay) * vy) / max(1e-6, l2)))
        return math.hypot(px - (ax + vx * t), py - (ay + vy * t))

    # Precompute 2 rotated inscribed squares (8-pointed octagram)
    sq_segs: list[tuple[float, float, float, float]] = []
    for base_deg in (0.0, 45.0):
        r_sq = 25.4
        verts = [
            (cx_s + math.cos(math.radians(base_deg + k * 90.0)) * r_sq, cy_s + math.sin(math.radians(base_deg + k * 90.0)) * r_sq)
            for k in range(4)
        ]
        for k in range(4):
            sq_segs.append((verts[k][0], verts[k][1], verts[(k + 1) % 4][0], verts[(k + 1) % 4][1]))

    gem_pts = [
        (cx_s + math.cos(math.radians(k * 45.0)) * 22.0, cy_s + math.sin(math.radians(k * 45.0)) * 22.0)
        for k in range(8)
    ]

    for y in range(2, sg_s - 2):
        for x in range(2, sg_s - 2):
            dx = x - cx_s
            dy = y - cy_s
            r = math.hypot(dx, dy)
            hit_t = 0
            # Outer stepped ring (2px crisp band)
            if 25.4 <= r <= 27.6:
                hit_t = max(hit_t, 3 if 26.0 <= r <= 27.0 else 2)
            # Inner stepped ring
            if 16.4 <= r <= 18.0:
                hit_t = max(hit_t, 3 if 16.8 <= r <= 17.6 else 1)
            # 8-pointed octagram star lines
            for ax, ay, bx, by in sq_segs:
                ds = _dist_seg(x, y, ax, ay, bx, by)
                if ds <= 0.85:
                    hit_t = max(hit_t, 2 if ds <= 0.48 else 1)
            # 8 diamond rune gems at outer vertices
            for gx, gy in gem_pts:
                md = abs(x - gx) + abs(y - gy)
                if md <= 2.2:
                    hit_t = max(hit_t, 4 if md <= 1.1 else 2)
            # Central delicate 4-point star
            if (abs(dx) <= 0.7 and abs(dy) <= 5.2) or (abs(dy) <= 0.7 and abs(dx) <= 5.2) or (abs(dx) + abs(dy) <= 2.6):
                hit_t = max(hit_t, 4 if (abs(dx) + abs(dy) <= 2.2) else 2)
            if hit_t > 0:
                sg_core[y, x] = True
                sg_tone[y, x] = hit_t

    for y in range(1, sg_s - 1):
        for x in range(1, sg_s - 1):
            if sg_core[y, x]:
                t_i = int(sg_tone[y, x]) - 1
                col = sg_pal[min(3, max(0, t_i))]
                sg_alb[y, x] = (*col, 255)
                # Selective emissive ONLY on bright core pixels (keeps dark outline 100% crisp!)
                if t_i >= 2:
                    sg_emi[y, x] = (255, 255, 255, 255)
                elif t_i == 1:
                    sg_emi[y, x] = (190, 206, 245, 220)
                else:
                    sg_emi[y, x] = (130, 148, 198, 170)
            else:
                if any(sg_core[y + dy, x + dx] for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))):
                    sg_alb[y, x] = (24, 18, 40, 235)
                    sg_emi[y, x] = (0, 0, 0, 0)

    sg_alb_im = Image.fromarray(sg_alb, "RGBA")
    sg_emi_im = Image.fromarray(sg_emi, "RGBA")
    sg_alb_im.save(vfx_dir / "vfx_magic_sigil_albedo.png")
    sg_emi_im.save(vfx_dir / "vfx_magic_sigil_emissive.png")
    out_tf["vfx_magic_sigil"] = {"albedo": sg_alb_im, "emissive": sg_emi_im}

    # 3. vfx_star_sparkle_{albedo,emissive}.png (4 cols x 1 row of 16x16 = 64x16 RGBA)
    sp_alb = Image.new("RGBA", (64, 16), (0, 0, 0, 0))
    sp_emi = Image.new("RGBA", (64, 16), (0, 0, 0, 0))

    def _build_16_cell(rows: list[str], pal: dict[str, tuple[int, int, int, int]], emi_chars: set[str]) -> tuple[Image.Image, Image.Image]:
        a_arr = np.zeros((16, 16, 4), dtype=np.uint8)
        e_arr = np.zeros((16, 16, 4), dtype=np.uint8)
        for y in range(min(16, len(rows))):
            rs = rows[y]
            for x in range(min(16, len(rs))):
                ch = rs[x]
                if ch in pal:
                    a_arr[y, x] = pal[ch]
                    if ch in emi_chars:
                        e_arr[y, x] = pal[ch]
        return Image.fromarray(a_arr, "RGBA"), Image.fromarray(e_arr, "RGBA")

    sp_pal = {
        "o": (28, 22, 46, 240),       # 1px selective dark outline (NEVER emissive!)
        "d": (118, 128, 176, 255),    # shadow facet
        "m": (176, 190, 232, 255),    # mid-tone facet
        "l": (224, 234, 252, 255),    # bright highlight
        "w": (255, 255, 255, 255),    # blazing core
    }
    # Col 0: Crisp 4-point diamond pixel star
    c0_a, c0_e = _build_16_cell([
        "................",
        ".......l........",
        ".......w........",
        "......lwl.......",
        ".....olwlo......",
        "....olwwwlo.....",
        "...olwwwwwlo....",
        ".lwlwwwwwwwlwl..",
        "...olwwwwwlo....",
        "....olwwwlo.....",
        ".....olwlo......",
        "......lwl.......",
        ".......w........",
        ".......l........",
        "................",
        "................",
    ], sp_pal, {"w", "l"})
    # Col 1: Crisp 8-point astral twinkle star
    c1_a, c1_e = _build_16_cell([
        "................",
        ".......l........",
        ".......w........",
        "...m..lwl..m....",
        "....l.lwl.l.....",
        ".....lwwwl......",
        "...llwwwwwll....",
        ".lwwwwwwwwwwwl..",
        "...llwwwwwll....",
        ".....lwwwl......",
        "....l.lwl.l.....",
        "...m..lwl..m....",
        ".......w........",
        ".......l........",
        "................",
        "................",
    ], sp_pal, {"w", "l"})
    # Col 2: Clean 4-tone pixel Aether prism gem shard (replaces cobblestone 3D octahedron!)
    c2_a, c2_e = _build_16_cell([
        "................",
        "......ooo.......",
        ".....olwlo......",
        "....olwwwlo.....",
        "....olwwlmo.....",
        "...olwwllmdo....",
        "...olwllmmmo....",
        "...ollmmmdmo....",
        "...ommmmdddo....",
        "....ommmddo.....",
        "....ommdddo.....",
        ".....odddo......",
        "......ooo.......",
        "................",
        "................",
        "................",
    ], sp_pal, {"w", "l"})
    # Col 3: Cute mini scalloped pixel cloud-puff (non-emissive so tint stays saturated!)
    c3_a, c3_e = _build_16_cell([
        "................",
        "................",
        ".....ooooo......",
        "....olllllo.....",
        "..oolllwllloo...",
        ".olllllwlllllo..",
        ".olllllllllmmo..",
        ".olllllllmmmmo..",
        ".ommmmmmmmmmmo..",
        "..ommmmdddddo...",
        "...oooddddoo....",
        "......oooo......",
        "................",
        "................",
        "................",
        "................",
    ], sp_pal, set())

    for ci, (ca, ce) in enumerate(((c0_a, c0_e), (c1_a, c1_e), (c2_a, c2_e), (c3_a, c3_e))):
        sp_alb.paste(ca, (ci * 16, 0))
        sp_emi.paste(ce, (ci * 16, 0))
    sp_alb.save(vfx_dir / "vfx_star_sparkle_albedo.png")
    sp_emi.save(vfx_dir / "vfx_star_sparkle_emissive.png")
    out_tf["vfx_star_sparkle"] = {"albedo": sp_alb, "emissive": sp_emi}

    # 4. vfx_energy_facet.png (32x32 RGBA — Clean radiant pixel-art energy band for rings/pillars/telegraphs, ZERO cobblestone cracks!)
    ef_s = 32
    ef_arr = np.zeros((ef_s, ef_s, 4), dtype=np.uint8)
    ef_ramp = make_6tone_ramp("#7284b8", "#9cb0e0", "#c4d4f7", "#e2ebff", "#f5f8ff", "#ffffff")
    for y in range(ef_s):
        edge_d = min(y, ef_s - 1 - y)
        for x in range(ef_s):
            # Stepped radiant top/bottom pixel rim + subtle tiled diamond crystal shimmer in center
            diag_a = (x + y) % 8
            diag_b = (x - y) % 8
            if edge_d <= 1:
                col = ef_ramp[5]
                alpha = 255
            elif edge_d <= 3:
                col = ef_ramp[4 if (x % 2 == 0) else 3]
                alpha = 242
            elif diag_a == 0 or diag_b == 0:
                col = ef_ramp[4 if (x + y) % 16 == 0 else 3]
                alpha = 228
            elif (x // 2 + y // 2) % 4 == 0:
                col = ef_ramp[2]
                alpha = 205
            else:
                col = ef_ramp[1 if ((x + y) % 3 == 0) else 2]
                alpha = 192
            ef_arr[y, x] = (*col, alpha)
    ef_im = Image.fromarray(ef_arr, "RGBA")
    ef_im.save(vfx_dir / "vfx_energy_facet.png")
    out_tf["vfx_energy_facet"] = {"albedo": ef_im}
    out_tf["vfx_boss_defeat_nova"] = bake_boss_defeat_nova_vfx()
    out_tf["vfx_terraprisma_blade"] = bake_terraprisma_blade_vfx()
    return out_tf


def bake_boss_defeat_nova_vfx() -> dict[str, Image.Image]:
    """
    Bake 8-frame True 2D3D Pixel-PBR Boss After-Defeated Soul-Crown Supernova VFX (96x96 x 8 = 768x96):
      - Frames 0..1: Imploding runic ring + jagged radial fracture spikes + bright soul core
      - Frames 2..4: Shattering 3D faceted Boss Crown/Spirit Crest + 8-point HDR supernova rays + scalloped shock clouds
      - Frames 5..7: Expanding ring of dissipating soul wisps, flying crown fragments & pixel stars!
    Neutral pearl-silver-lavender 6-tone ramps + white HDR emissive core so vfx_2d3d_sprite.gdshader
    dynamically tints cleanly to ANY of the 19 bosses' primary_color / secondary_color!
    """
    vfx_dir = ASSETS / "vfx"
    vfx_dir.mkdir(parents=True, exist_ok=True)
    nw, nh = 96, 96
    M_CL, M_CR, M_EM = 1, 2, 3
    ramps = {
        M_CL: make_6tone_ramp("#241c3d", "#4c4278", "#8378b8", "#beb8e8", "#e2dffa", "#f4f2ff"),
        M_CR: make_6tone_ramp("#383459", "#6c679c", "#a9a4d6", "#d9d6f5", "#f2f0ff", "#ffffff"),
        M_EM: make_6tone_ramp("#c0d0f7", "#e0eaff", "#f5f8ff", "#ffffff", "#ffffff", "#ffffff"),
    }
    alb_s = Image.new("RGBA", (nw * 8, nh), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (nw * 8, nh), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (nw * 8, nh), (0, 0, 0, 0))

    def _add_nova_ring(buf: OrthoPixelBuffer, rad: float, tube: float, segs: int, mat_i: int, pid: int, rot_d: float = 0.0) -> None:
        pts: list[tuple[float, float, float]] = []
        for si in range(segs):
            a = math.radians(rot_d) + si * math.tau / segs
            pts.append((math.cos(a) * rad, math.sin(a) * rad, 0.0))
        for si in range(segs):
            buf.add_faceted_prism(pts[si], pts[(si + 1) % segs], tube, tube, 5, mat_i, pid)

    def _add_ray_burst(buf: OrthoPixelBuffer, n_rays: int, r0: float, r1: float, thick: float, pid: int, rot_d: float = 0.0) -> None:
        for ri in range(n_rays):
            a = math.radians(rot_d) + ri * math.tau / n_rays
            len_m = 1.0 if (ri % 2 == 0) else 0.72
            p0 = (math.cos(a) * r0, math.sin(a) * r0, 1.5)
            p1 = (math.cos(a) * (r0 + (r1 - r0) * len_m), math.sin(a) * (r0 + (r1 - r0) * len_m), 1.5)
            buf.add_faceted_prism(p0, p1, thick * (1.0 if ri % 2 == 0 else 0.78), 0.35, 4, M_EM, pid + ri)

    def _add_crown_crest(buf: OrthoPixelBuffer, cy: float, spread: float, sc: float, pid: int) -> None:
        # Faceted Sovereign Soul Crown + Twin Spirit Horns shattering outward!
        for k in (-1.0, 0.0, 1.0):
            ox = k * spread * 1.4
            oy = cy + (abs(k) * spread * 0.45)
            bx = k * 7.0 * sc + ox
            buf.add_faceted_prism((bx, oy - 3.0 * sc, 2.0), (bx + k * 4.5 * sc, oy + (9.5 if k == 0.0 else 7.2) * sc, 2.2), 2.5 * sc, 0.45 * sc, 5, M_CR, pid + int(k + 1))
        buf.add_faceted_prism((-8.5 * sc - spread, cy - 3.2 * sc, 2.0), (8.5 * sc + spread, cy - 3.2 * sc, 2.0), 2.4 * sc, 2.4 * sc, 6, M_CR, pid + 4)
        buf.add_faceted_icosphere((0.0, cy + 1.0 * sc, 3.2), (3.2 * sc, 3.8 * sc, 2.4 * sc), M_EM, pid + 5, detail=0)

    def _stamp_star(al: np.ndarray, em: np.ndarray, px: int, py: int, arm: int) -> None:
        hs, ws = al.shape[:2]
        if not (arm + 3 <= px < ws - arm - 3 and arm + 3 <= py < hs - arm - 3):
            return
        al[py, px] = (255, 255, 255, 255)
        em[py, px] = (255, 255, 255, 255)
        for d in range(1, arm + 1):
            c = (246, 250, 255, 255) if d < arm else (206, 220, 252, 255)
            e = (238, 246, 255, 245) if d < arm else (188, 210, 255, 215)
            for dx, dy in ((d, 0), (-d, 0), (0, d), (0, -d)):
                al[py + dy, px + dx] = c
                em[py + dy, px + dx] = e

    for fi in range(8):
        buf = OrthoPixelBuffer(nw, nh, pitch_deg=6.0, foot_row_from_bottom=47.5)
        buf.set_camera_yaw(0.0)
        stars: list[tuple[int, int, int]] = []
        if fi == 0:
            # Imploding runic seal & blinding compression core
            _add_nova_ring(buf, 22.0, 2.2, 12, M_CR, 10, 15.0)
            _add_ray_burst(buf, 8, 3.0, 18.0, 2.0, 20, 22.5)
            buf.add_faceted_icosphere((0.0, 0.0, 2.0), (7.5, 7.5, 6.0), M_EM, 30, detail=1)
            stars = [(48, 48, 7), (30, 32, 3), (66, 62, 3)]
        elif fi == 1:
            # High-pressure fracture ignition + jagged lightning fissures
            _add_nova_ring(buf, 16.0, 2.8, 10, M_EM, 10, 0.0)
            _add_ray_burst(buf, 12, 4.0, 28.0, 2.4, 20, 10.0)
            _add_crown_crest(buf, 2.0, 0.0, 0.95, 40)
            for bi in range(6):
                ba = bi * math.tau / 6.0 + 0.3
                buf.add_faceted_icosphere((math.cos(ba) * 14.0, math.sin(ba) * 14.0, -1.0), (6.5, 6.0, 5.2), M_CL, 50 + bi, detail=1)
            stars = [(48, 48, 9), (26, 28, 4), (70, 26, 4), (24, 68, 4), (72, 66, 4)]
        elif fi == 2:
            # Peak Supernova Flash + Sovereign Crown Shatter Crest + 8-Point Celestial Burst!
            _add_nova_ring(buf, 26.0, 2.5, 14, M_EM, 10, 12.0)
            _add_ray_burst(buf, 8, 5.0, 36.0, 3.4, 20, 0.0)
            _add_crown_crest(buf, 3.0, 1.5, 1.15, 40)
            for bi in range(8):
                ba = bi * math.tau / 8.0
                buf.add_faceted_icosphere((math.cos(ba) * 19.5, math.sin(ba) * 19.5, -2.0), (8.2, 7.5, 6.4), M_CL, 50 + bi, detail=1)
            stars = [(48, 48, 10), (22, 22, 5), (74, 22, 5), (22, 74, 5), (74, 74, 5)]
        elif fi == 3:
            # Expanding scalloped shock-cloud + fracturing crown shards + radiant star halo
            _add_nova_ring(buf, 31.0, 2.1, 14, M_CR, 10, 24.0)
            _add_ray_burst(buf, 8, 10.0, 38.0, 2.5, 20, 22.5)
            _add_crown_crest(buf, 5.0, 5.5, 1.05, 40)
            for bi in range(10):
                ba = bi * math.tau / 10.0 + 0.18
                rad_c = 24.0 + (2.5 if bi % 2 == 0 else -1.5)
                buf.add_faceted_icosphere((math.cos(ba) * rad_c, math.sin(ba) * rad_c, -1.5), (7.6, 7.0, 5.8), M_CL, 50 + bi, detail=1)
            stars = [(48, 44, 6), (18, 36, 4), (78, 36, 4), (36, 18, 4), (60, 76, 4)]
        elif fi == 4:
            # Hollow core clearing + flying crown/crystal fragments & swirling energy wisps
            _add_nova_ring(buf, 34.0, 1.6, 14, M_CR, 10, 36.0)
            _add_crown_crest(buf, 8.0, 10.5, 0.85, 40)
            for bi in range(10):
                ba = bi * math.tau / 10.0 + 0.35
                buf.add_faceted_icosphere((math.cos(ba) * 28.5, math.sin(ba) * 28.5, -1.0), (6.2, 5.8, 4.8), M_CL, 50 + bi, detail=1)
                if bi % 2 == 0:
                    buf.add_faceted_icosphere((math.cos(ba + 0.25) * 21.0, math.sin(ba + 0.25) * 21.0, 1.5), (2.6, 3.2, 2.2), M_EM, 70 + bi, detail=0)
            stars = [(24, 24, 5), (72, 24, 5), (20, 68, 4), (76, 68, 4), (48, 16, 4)]
        elif fi == 5:
            # Dissipating outer cloud puffs + ascending crystal shards
            for bi in range(8):
                ba = bi * math.tau / 8.0 + 0.2
                buf.add_faceted_icosphere((math.cos(ba) * 32.0, math.sin(ba) * 32.0 + 2.0, -1.0), (4.8, 4.5, 3.8), M_CL, 50 + bi, detail=1)
                buf.add_faceted_icosphere((math.cos(ba + 0.4) * 24.0, math.sin(ba + 0.4) * 24.0 + 4.0, 1.5), (2.2, 2.8, 2.0), M_EM, 70 + bi, detail=0)
            stars = [(20, 26, 4), (76, 26, 4), (30, 74, 4), (68, 72, 4), (48, 22, 5)]
        elif fi == 6:
            # Delicate outer ring of fading soul motes & crown dust
            for bi in range(6):
                ba = bi * math.tau / 6.0 + 0.45
                buf.add_faceted_icosphere((math.cos(ba) * 34.0, math.sin(ba) * 34.0 + 3.0, 0.0), (3.4, 3.2, 2.8), M_CL, 50 + bi, detail=1)
                buf.add_faceted_icosphere((math.cos(ba + 0.5) * 27.0, math.sin(ba + 0.5) * 27.0 + 5.0, 1.5), (1.8, 2.2, 1.6), M_EM, 70 + bi, detail=0)
            stars = [(24, 20, 4), (72, 22, 4), (18, 60, 3), (78, 58, 3), (48, 76, 3)]
        else:
            # Final lingering twinkling embers
            for bi in range(5):
                ba = bi * math.tau / 5.0 + 0.6
                buf.add_faceted_icosphere((math.cos(ba) * 33.0, math.sin(ba) * 33.0 + 4.0, 0.5), (2.0, 2.2, 1.8), M_EM, 70 + bi, detail=0)
            stars = [(26, 22, 3), (70, 24, 3), (28, 70, 3), (68, 68, 3), (48, 18, 3)]

        def _post_nova(al: np.ndarray, em: np.ndarray, _b: OrthoPixelBuffer, st=stars) -> None:
            for sx, sy, ar in st:
                _stamp_star(al, em, sx, sy, ar)

        fa, fn, fe = shade_ortho_buffer(
            buf,
            ramps,
            emissive_mats={M_EM: ((255, 255, 255), (218, 232, 255))},
            spec_mat_ids={M_CR},
            outline_ink=(26, 18, 46),
            post_paint_fn=_post_nova,
        )
        alb_s.paste(fa, (fi * nw, 0))
        nrm_s.paste(fn, (fi * nw, 0))
        emi_s.paste(fe, (fi * nw, 0))

    _verify_sheet_margins("vfx_boss_defeat_nova", alb_s, nw, nh)
    alb_s.save(vfx_dir / "vfx_boss_defeat_nova_albedo.png")
    nrm_s.save(vfx_dir / "vfx_boss_defeat_nova_normal.png")
    emi_s.save(vfx_dir / "vfx_boss_defeat_nova_emissive.png")

    # Export dedicated Visual QA strip (3 rows: Albedo 2x, Emissive 2x, Normal 2x)
    EXPORTS.mkdir(parents=True, exist_ok=True)
    qa = Image.new("RGBA", (8 * 192 + 48, 3 * 192 + 120), (24, 22, 38, 255))
    dr = ImageDraw.Draw(qa)
    dr.text((24, 14), "VFX_BOSS_DEFEAT_NOVA (8x1 of 96x96) — TRUE 2D3D BOSS AFTER-DEFEATED SOUL-CROWN SUPERNOVA", fill=(255, 232, 148, 255))
    for r_i, (lbl_r, src_im) in enumerate((("ALBEDO", alb_s), ("EMISSIVE HDR", emi_s), ("3D NORMAL", nrm_s))):
        y0 = 46 + r_i * 212
        dr.text((24, y0), lbl_r, fill=(166, 228, 255, 255))
        for fi in range(8):
            c_im = src_im.crop((fi * nw, 0, (fi + 1) * nw, nh)).resize((192, 192), Image.Resampling.NEAREST)
            qa.alpha_composite(c_im, (24 + fi * 192, y0 + 16))
    qa.save(EXPORTS / "qa_vfx_boss_defeat_nova_strip.png")
    return {"albedo": alb_s, "normal": nrm_s, "emissive": emi_s}


def bake_terraprisma_blade_vfx() -> dict[str, Image.Image]:
    """
    Bake Studio-Masterpiece Wuxia + Terraria 1.4 True 2D3D Pixel-PBR Summoner Terraprisma VFX:
      1) vfx_terraprisma_blade_{albedo,normal,emissive}.png (8x4 of 80x80 = 640x320, 32 animated frames!):
           - Row 0 (cols 0..7): IMMORTAL_HOVER_FLUTTER — Slender Wuxia Celestial Jian + travelling fuller starlight
                                glint + 2 orbiting spirit motes + 8-frame undulating twin silk pommel tassels!
           - Row 1 (cols 0..7): LIUGUANG_PIERCE_THRUST — High-velocity piercing flight with diamond Mach tip cone
                                & twin swept-back undulating Sword-Qi Wing Streamers!
           - Row 2 (cols 0..7): SWORD_LOTUS_PINWHEEL   — Rotating Jian (45 deg/frame) trailing TWO tapered,
                                scalloped Yin-Yang comet-crescent sword-qi tails (zero clunky wagon wheel!).
           - Row 3 (cols 0..7): CRESCENT_MOON_CLEAVE   — 8-frame sweeping wuxia slash unfurling a wide, razor-thin
                                double-layered Moon-Crescent Sword-Qi wave + detached pixel starlight petals!
      2) vfx_terraprisma_slash_{albedo,normal,emissive}.png (8x1 of 80x80 = 640x80, 8 animated frames!):
           - Dedicated 2D3D Wuxia Cross-Moon Impact Slash ("Kiếm Quang Trảm Nguyệt") spawned across targets on hit!
    All 40 frames keep >= 5px clean transparent border (0 clipped cells) and neutral crystal/silk tones so
    terraprisma_blade.gdshader dynamically tints all 13 swords to crisp Empress rainbow hues!
    """
    vfx_dir = ASSETS / "vfx"
    vfx_dir.mkdir(parents=True, exist_ok=True)
    fw, fh = 80, 80
    M_GOLD, M_CRYS, M_CORE, M_SILK = 1, 2, 3, 4
    ramps = {
        M_GOLD: make_6tone_ramp("#644a20", "#9e7a3a", "#d6b05c", "#f5da8c", "#fff5c8", "#ffffff"),
        M_CRYS: make_6tone_ramp("#526084", "#8294c2", "#b6c8f0", "#e0ecff", "#f4f9ff", "#ffffff"),
        M_CORE: make_6tone_ramp("#d4e6ff", "#e8f3ff", "#f7fbff", "#ffffff", "#ffffff", "#ffffff"),
        M_SILK: make_6tone_ramp("#7280b2", "#a2b2df", "#cddbfa", "#eaf2ff", "#f8fbff", "#ffffff"),
    }
    emi_map = {
        M_CORE: ((255, 255, 255), (218, 238, 255)),
        M_SILK: ((215, 232, 255), (145, 185, 240)),
    }

    alb_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 8, fh * 4), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 8, fh * 4), (0, 0, 0, 0))

    def _add_wuxia_jian(
        buf: OrthoPixelBuffer,
        fi: int,
        rot_deg: float = 0.0,
        y_shift: float = 0.0,
        stretch_y: float = 1.0,
        tassel_amp: float = 1.0,
        tassel_len: float = 14.5,
        add_orbit_sparks: bool = False,
        pid_base: int = 10,
    ) -> None:
        phase = fi * math.tau / 8.0
        R = rot_z(rot_deg)

        def sp(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = R @ np.array([x, y * stretch_y + y_shift, z], dtype=np.float32)
            return (float(v[0]), float(v[1]), float(v[2]))

        # 1. Animated Twin Fluttering Silk Pommel Tassels ("Song Tua Lụa Chuôi Kiếm Bay Phấp Phới")
        if tassel_amp > 0.01:
            for ti, sx in enumerate((-1.0, 1.0)):
                pts: list[tuple[float, float, float]] = []
                for s in range(6):
                    u = s / 5.0
                    wy = -17.2 - u * tassel_len
                    wave = math.sin(phase - u * 4.4 + (0.0 if ti == 0 else 1.55)) * (1.2 + u * 3.1) * tassel_amp
                    wx = sx * (1.3 + u * (3.5 if tassel_amp > 0.6 else 1.8)) + wave
                    wz = -0.35 + math.cos(phase - u * 3.2 + ti) * 0.45
                    pts.append(sp(wx, wy, wz))
                for s in range(5):
                    u = s / 5.0
                    r0 = 1.08 - u * 0.42
                    r1 = 1.02 - (u + 0.2) * 0.42
                    buf.add_faceted_prism(pts[s], pts[s + 1], r0, max(0.38, r1), 4, M_SILK, pid_base + 20 + ti)
                # Gleaming golden tassel bead tip
                buf.add_faceted_icosphere(pts[-1], (1.05, 1.15, 0.95), M_GOLD, pid_base + 23 + ti, detail=0, local_rot=R)

        # 2. Pommel Pearl Ring & Slender Wrapped Grip
        buf.add_faceted_icosphere(sp(0.0, -17.2, 0.0), (1.75, 1.95, 1.5), M_CORE, pid_base, detail=0, local_rot=R)
        buf.add_faceted_prism(sp(0.0, -16.2, 0.0), sp(0.0, -8.8, 0.0), 1.08, 0.98, 6, M_GOLD, pid_base + 1)

        # 3. Ornate Wuxia Phoenix-Lotus Winged Golden Crossguard
        for sx in (-1.0, 1.0):
            buf.add_faceted_prism(sp(0.0, -8.5, 0.0), sp(sx * 5.4, -6.9, 0.0), 1.38, 0.85, 5, M_GOLD, pid_base + 2)
            buf.add_faceted_prism(sp(sx * 5.0, -7.0, 0.0), sp(sx * 9.2, -2.8, 0.0), 0.98, 0.34, 5, M_GOLD, pid_base + 3)
            buf.add_faceted_prism(sp(sx * 3.2, -8.8, 0.0), sp(sx * 5.6, -11.8, 0.0), 0.76, 0.26, 4, M_GOLD, pid_base + 4)
        buf.add_faceted_icosphere(sp(0.0, -7.8, 0.95), (2.05, 2.55, 1.65), M_CORE, pid_base + 5, detail=0, local_rot=R)

        # 4. Slender Aristocratic Wuxia Celestial Jian Blade (+Y razor needle tip!)
        buf.add_chiseled_blade(sp(0.0, -6.6, 0.0), sp(0.0, 29.8, 0.0), 3.35, 1.25, M_CRYS, pid_base + 6, side_hint=(1.0, 0.0, 0.0))
        buf.add_chiseled_blade(sp(0.0, -5.2, 0.72), sp(0.0, 27.6, 0.55), 1.48, 0.88, M_CORE, pid_base + 7, side_hint=(1.0, 0.0, 0.0))

        # 5. Travelling Fuller Starlight Glint gliding smoothly up the blade across fi = 0..7!
        glint_y = -3.0 + (fi / 7.0) * 29.5
        buf.add_faceted_icosphere(sp(0.0, glint_y, 1.35), (2.05, 3.15, 1.25), M_CORE, pid_base + 8, detail=0, local_rot=R)
        buf.add_faceted_prism(sp(-3.2, glint_y, 1.4), sp(3.2, glint_y, 1.4), 0.52, 0.52, 4, M_CORE, pid_base + 9)

        # 6. Orbiting Micro Spirit-Petals around the Lotus Guard (Row 0 hover life!)
        if add_orbit_sparks:
            for k in range(2):
                oa = phase + k * math.pi
                ox = math.cos(oa) * 11.2
                oy = -2.0 + math.sin(oa * 2.0) * 6.5 + (4.0 if k == 0 else 10.0)
                oz = 0.8 + math.sin(oa) * 1.2
                buf.add_faceted_icosphere(sp(ox, oy, oz), (1.15, 1.75, 1.0), M_CORE if k == 0 else M_SILK, pid_base + 30 + k, detail=0, local_rot=R)

    # ---- Bake all 4 rows x 8 cols = 32 frames of vfx_terraprisma_blade ----
    for row_i in range(4):
        for fi in range(8):
            phase = fi * math.tau / 8.0
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=0.0, foot_row_from_bottom=39.5)
            buf.set_camera_yaw(0.0)

            if row_i == 0:
                # Row 0: IMMORTAL_HOVER_FLUTTER — Breathing gentle sway + lush fluttering twin silk tassels!
                sway_deg = math.sin(phase) * 2.8
                bob_y = math.sin(phase) * 1.1
                _add_wuxia_jian(buf, fi, rot_deg=sway_deg, y_shift=bob_y, stretch_y=1.0, tassel_amp=1.12, tassel_len=14.8, add_orbit_sparks=True, pid_base=10)

            elif row_i == 1:
                # Row 1: LIUGUANG_PIERCE_THRUST — High-velocity piercing blade + Mach tip + undulating Sword-Qi Wing Streamers!
                _add_wuxia_jian(buf, fi, rot_deg=0.0, y_shift=1.4, stretch_y=1.02, tassel_amp=0.55, tassel_len=13.0, add_orbit_sparks=False, pid_base=10)
                # Blazing diamond Mach tip cone
                tip_pulse = 1.0 + 0.14 * math.sin(phase * 2.0)
                buf.add_faceted_prism((0.0, 33.6, 1.2), (0.0, 17.5, 0.8), 0.42, 2.35 * tip_pulse, 4, M_CORE, 50)
                # Twin swept-back undulating Wuxia Sword-Qi Wing Streamers pulsing smoothly across fi=0..7
                for si, sx in enumerate((-1.0, 1.0)):
                    w_pts: list[tuple[float, float, float]] = []
                    for k in range(7):
                        u = k / 6.0
                        wy = 19.5 - u * 47.0
                        flare = math.sin(u * math.pi * 0.85) * 9.5 + 3.2
                        ripple = math.sin(phase - u * 5.2 + si * 0.8) * (1.1 + u * 2.0)
                        wx = sx * flare + ripple
                        w_pts.append((wx, wy, 0.55 - u * 0.35))
                    for k in range(6):
                        u = k / 6.0
                        rad_w = (1.55 - u * 1.15) * (0.88 + 0.16 * math.sin(phase - u * 3.0))
                        buf.add_faceted_prism(w_pts[k], w_pts[k + 1], max(0.38, rad_w), max(0.30, rad_w * 0.84), 4, M_CORE if k < 2 else M_SILK, 52 + si)

            elif row_i == 2:
                # Row 2: SWORD_LOTUS_PINWHEEL — Slender Jian rotating 45 deg/frame + Twin Tapered Yin-Yang S-Crescent Tails!
                rot_a = -fi * 45.0
                _add_wuxia_jian(buf, fi, rot_deg=rot_a, y_shift=-2.0, stretch_y=0.78, tassel_amp=0.35, tassel_len=9.0, add_orbit_sparks=False, pid_base=10)
                base_rad = math.radians(rot_a + 90.0)
                for arm in range(2):
                    arm_base = base_rad + arm * math.pi
                    n_seg = 11
                    c_pts: list[tuple[float, float, float]] = []
                    for k in range(n_seg + 1):
                        u = k / float(n_seg)
                        ang = arm_base + u * math.radians(148.0)
                        r_arc = 28.5 - u * 8.5 + math.sin(u * math.pi) * 2.8
                        c_pts.append((math.cos(ang) * r_arc, math.sin(ang) * r_arc, 0.7 - u * 0.5))
                    for k in range(n_seg):
                        u = k / float(n_seg)
                        w_tail = max(0.38, (1.0 - u) ** 1.35 * 3.2)
                        mat_t = M_CORE if u < 0.35 else (M_CRYS if u < 0.72 else M_SILK)
                        buf.add_faceted_prism(c_pts[k], c_pts[k + 1], w_tail, max(0.32, w_tail * 0.85), 4, mat_t, 60 + arm)
                    # Detached sparkling lotus mote trailing behind comet tail
                    sp_a = arm_base + math.radians(164.0)
                    buf.add_faceted_icosphere((math.cos(sp_a) * 23.5, math.sin(sp_a) * 23.5, 0.9), (1.3, 1.3, 1.0), M_CORE, 65 + arm, detail=0)

            else:
                # Row 3: CRESCENT_MOON_CLEAVE — True 8-frame sweeping wuxia slash + wide double-edge Moon-Crescent wave!
                u_sw = fi / 7.0
                sword_rot = -48.0 + u_sw * 76.0
                _add_wuxia_jian(buf, fi, rot_deg=sword_rot, y_shift=-3.5, stretch_y=0.84, tassel_amp=0.75, tassel_len=11.0, add_orbit_sparks=False, pid_base=10)
                # Sweeping sculpted double-edge Moon-Crescent Sword-Qi Wave
                sweep_start = math.radians(-118.0 + u_sw * 32.0)
                sweep_span = math.radians(150.0 + math.sin(u_sw * math.pi) * 58.0)
                n_arc = 14
                outer_pts: list[tuple[float, float, float]] = []
                inner_pts: list[tuple[float, float, float]] = []
                for k in range(n_arc + 1):
                    u = k / float(n_arc)
                    ang = sweep_start + u * sweep_span
                    r_out = 25.5 + math.sin(u * math.pi) * 5.8
                    r_in = r_out - (2.4 + math.sin(u * math.pi) * 2.2)
                    outer_pts.append((math.cos(ang) * r_out, math.sin(ang) * r_out, 0.9))
                    inner_pts.append((math.cos(ang) * r_in, math.sin(ang) * r_in, 1.35))
                for k in range(n_arc):
                    u = (k + 0.5) / float(n_arc)
                    env = math.sin(u * math.pi)
                    w_o = max(0.38, env ** 0.85 * 3.6)
                    w_i = max(0.32, env ** 1.15 * 1.95)
                    buf.add_faceted_prism(outer_pts[k], outer_pts[k + 1], w_o, w_o * 0.92, 5, M_CRYS if k % 3 != 0 else M_SILK, 70)
                    buf.add_faceted_prism(inner_pts[k], inner_pts[k + 1], w_i, w_i * 0.90, 4, M_CORE, 72)
                # Detached fluttering starlight petals trailing off the crescent rim
                for pk in range(3):
                    pa = sweep_start + (0.18 + pk * 0.30) * sweep_span
                    pr = 31.0 + (pk % 2) * 2.2
                    buf.add_faceted_icosphere((math.cos(pa) * pr, math.sin(pa) * pr, 1.1), (1.1, 1.6, 0.9), M_CORE if pk == 1 else M_SILK, 75 + pk, detail=0)

            f_alb, f_nrm, f_emi = shade_ortho_buffer(
                buf,
                ramps,
                emissive_mats=emi_map,
                spec_mat_ids={M_GOLD, M_CRYS},
                crown_y_min=18.0,
                outline_ink=(26, 22, 48),
            )
            alb_s.paste(f_alb, (fi * fw, row_i * fh))
            nrm_s.paste(f_nrm, (fi * fw, row_i * fh))
            emi_s.paste(f_emi, (fi * fw, row_i * fh))

    _verify_sheet_margins("vfx_terraprisma_blade", alb_s, fw, fh)
    alb_s.save(vfx_dir / "vfx_terraprisma_blade_albedo.png")
    nrm_s.save(vfx_dir / "vfx_terraprisma_blade_normal.png")
    emi_s.save(vfx_dir / "vfx_terraprisma_blade_emissive.png")

    # ---- Bake dedicated 8x1 Wuxia Cross-Moon Impact Slash (vfx_terraprisma_slash, 640x80) ----
    sl_alb = Image.new("RGBA", (fw * 8, fh), (0, 0, 0, 0))
    sl_nrm = Image.new("RGBA", (fw * 8, fh), (128, 128, 255, 0))
    sl_emi = Image.new("RGBA", (fw * 8, fh), (0, 0, 0, 0))

    for fi in range(8):
        u_f = fi / 7.0
        buf = OrthoPixelBuffer(fw, fh, pitch_deg=0.0, foot_row_from_bottom=39.5)
        buf.set_camera_yaw(0.0)
        if fi == 0:
            # Frame 0: Razor-sharp white-hot sword-cut flash + 4-point star glint!
            buf.add_faceted_prism((-24.0, -24.0, 1.0), (24.0, 24.0, 1.0), 0.45, 2.2, 4, M_CORE, 10)
            buf.add_faceted_prism((-12.0, 12.0, 1.2), (12.0, -12.0, 1.2), 0.35, 1.35, 4, M_CRYS, 11)
            buf.add_faceted_icosphere((0.0, 0.0, 1.6), (4.2, 4.2, 2.2), M_CORE, 12, detail=0)
        elif fi <= 5:
            # Frames 1..5: Expanding scalloped Wuxia Moon-Crescent + Secondary Cross-Slash Gleam!
            t_exp = (fi - 1) / 4.0
            rad_main = 16.5 + t_exp * 14.5
            span_deg = 135.0 + math.sin(t_exp * math.pi * 0.85) * 82.0
            start_a = math.radians(-85.0 - span_deg * 0.42 + t_exp * 24.0)
            n_s = 14
            m_pts: list[tuple[float, float, float]] = []
            c_pts: list[tuple[float, float, float]] = []
            for k in range(n_s + 1):
                u = k / float(n_s)
                ang = start_a + u * math.radians(span_deg)
                r_m = rad_main + math.sin(u * math.pi) * 3.2
                r_c = r_m - (1.8 + math.sin(u * math.pi) * 1.8)
                m_pts.append((math.cos(ang) * r_m, math.sin(ang) * r_m, 0.8))
                c_pts.append((math.cos(ang) * r_c, math.sin(ang) * r_c, 1.4))
            thick_fade = 1.0 - max(0.0, t_exp - 0.45) * 0.85
            for k in range(n_s):
                u = (k + 0.5) / float(n_s)
                env = math.sin(u * math.pi)
                w1 = max(0.35, env ** 0.85 * 3.8 * thick_fade)
                w2 = max(0.28, env ** 1.2 * 2.1 * thick_fade)
                buf.add_faceted_prism(m_pts[k], m_pts[k + 1], w1, w1 * 0.90, 5, M_CRYS if k % 2 == 0 else M_SILK, 20)
                buf.add_faceted_prism(c_pts[k], c_pts[k + 1], w2, w2 * 0.88, 4, M_CORE, 22)
            # Crisp intersecting cross-cut needle (Wuxia "Thập Tự Kiếm Quang") on frames 1..3
            if fi <= 3:
                xlen = 14.0 + fi * 5.0
                buf.add_faceted_prism((-xlen * 0.72, xlen * 0.72, 1.5), (xlen * 0.72, -xlen * 0.72, 1.5), 0.35, 1.55 * (1.15 - fi * 0.22), 4, M_CORE, 25)
            # Sparkling floating lotus petals
            for pk in range(4):
                pa = start_a + (0.12 + pk * 0.26) * math.radians(span_deg)
                pr = min(33.0, rad_main + 3.2 + (pk % 2) * 2.4)
                buf.add_faceted_icosphere((math.cos(pa) * pr, math.sin(pa) * pr, 1.1), (1.05, 1.55, 0.9), M_CORE if pk % 2 == 0 else M_SILK, 30 + pk, detail=0)
        else:
            # Frames 6..7: Dissolving gossamer crescent & drifting prism stardust petals!
            fade_u = (fi - 5) / 2.0
            n_dots = 10 if fi == 6 else 7
            for dk in range(n_dots):
                u = dk / float(max(1, n_dots - 1))
                ang = math.radians(-110.0 + u * 215.0 + fade_u * 14.0)
                r_d = min(33.2, 27.5 + fade_u * 4.2 + math.sin(u * 5.0) * 1.8)
                sz = 1.45 if fi == 6 else 1.05
                buf.add_faceted_icosphere((math.cos(ang) * r_d, math.sin(ang) * r_d, 1.0), (sz, sz * 1.35, 0.9), M_CORE if dk % 2 == 0 else M_SILK, 40 + dk, detail=0)

        sa_im, sn_im, se_im = shade_ortho_buffer(
            buf,
            ramps,
            emissive_mats=emi_map,
            spec_mat_ids={M_GOLD, M_CRYS},
            crown_y_min=18.0,
            outline_ink=(26, 22, 48),
        )
        sl_alb.paste(sa_im, (fi * fw, 0))
        sl_nrm.paste(sn_im, (fi * fw, 0))
        sl_emi.paste(se_im, (fi * fw, 0))

    _verify_sheet_margins("vfx_terraprisma_slash", sl_alb, fw, fh)
    sl_alb.save(vfx_dir / "vfx_terraprisma_slash_albedo.png")
    sl_nrm.save(vfx_dir / "vfx_terraprisma_slash_normal.png")
    sl_emi.save(vfx_dir / "vfx_terraprisma_slash_emissive.png")

    # ---- Render Comprehensive Wuxia Terraprisma QA Sheet ----
    EXPORTS.mkdir(parents=True, exist_ok=True)
    cell_sc = 120
    qa_w = 8 * cell_sc + 48
    qa_h = 6 * (cell_sc + 26) + 72
    qa = Image.new("RGBA", (qa_w, qa_h), (16, 18, 32, 255))
    dr = ImageDraw.Draw(qa)
    dr.text((24, 14), "TERRAPRISMA WUXIA OVERHAUL — 32-FRAME CELESTIAL JIAN (8x4 of 80x80) + 8-FRAME CROSS-MOON SLASH (8x1 of 80x80)", fill=(154, 242, 255, 255))
    row_titles = [
        "ROW 0 ALBEDO: IMMORTAL HOVER & TWIN SILK POMMEL TASSELS FLUTTER (8 FRAMES)",
        "ROW 1 ALBEDO: LIUGUANG PIERCE THRUST & UNDULATING SWORD-QI WING STREAMERS (8 FRAMES)",
        "ROW 2 ALBEDO: LOTUS SWORD PINWHEEL — YIN-YANG COMET-CRESCENT VORTEX (8 FRAMES)",
        "ROW 3 ALBEDO: CRESCENT MOON CLEAVE — SWEEPING DOUBLE-EDGE SWORD-QI WAVE (8 FRAMES)",
    ]
    for r_i in range(4):
        y0 = 44 + r_i * (cell_sc + 26)
        dr.text((24, y0), row_titles[r_i], fill=(255, 226, 150, 255))
        for fi in range(8):
            c_im = alb_s.crop((fi * fw, r_i * fh, (fi + 1) * fw, (r_i + 1) * fh)).resize((cell_sc, cell_sc), Image.Resampling.NEAREST)
            qa.alpha_composite(c_im, (24 + fi * cell_sc, y0 + 18))
    y_sl = 44 + 4 * (cell_sc + 26)
    dr.text((24, y_sl), "VFX_TERRAPRISMA_SLASH ALBEDO: 8-FRAME WUXIA CROSS-MOON IMPACT SLASH BURST", fill=(166, 255, 208, 255))
    for fi in range(8):
        c_im = sl_alb.crop((fi * fw, 0, (fi + 1) * fw, fh)).resize((cell_sc, cell_sc), Image.Resampling.NEAREST)
        qa.alpha_composite(c_im, (24 + fi * cell_sc, y_sl + 18))
    y_ne = 44 + 5 * (cell_sc + 26)
    dr.text((24, y_ne), "3D NORMAL (COLS 0..3: BLADE R0..R3) & SELECTIVE HDR EMISSIVE (COLS 4..7: BLADE R0..R2 + SLASH F3)", fill=(224, 180, 255, 255))
    for k in range(4):
        nm_im = nrm_s.crop((2 * fw, k * fh, 3 * fw, (k + 1) * fh)).resize((cell_sc, cell_sc), Image.Resampling.NEAREST)
        qa.alpha_composite(nm_im, (24 + k * cell_sc, y_ne + 18))
    for k in range(3):
        em_im = emi_s.crop((2 * fw, k * fh, 3 * fw, (k + 1) * fh)).resize((cell_sc, cell_sc), Image.Resampling.NEAREST)
        qa.alpha_composite(em_im, (24 + (4 + k) * cell_sc, y_ne + 18))
    em_sl = sl_emi.crop((3 * fw, 0, 4 * fw, fh)).resize((cell_sc, cell_sc), Image.Resampling.NEAREST)
    qa.alpha_composite(em_sl, (24 + 7 * cell_sc, y_ne + 18))
    qa.save(EXPORTS / "qa_vfx_terraprisma_blade_strip.png")
    return {"albedo": alb_s, "normal": nrm_s, "emissive": emi_s, "slash_albedo": sl_alb}


def render_transform_vfx_qa_board(tf_pack: dict[str, dict[str, Image.Image]]) -> Image.Image:
    """Export Visual QA Board for True 2D3D Skin-Transformation VFX (8 frames Albedo/Normal/Emissive, Skin Tints, Sigil, Sparkles & Energy Facet)."""
    EXPORTS.mkdir(parents=True, exist_ok=True)
    tf_alb = tf_pack["vfx_transform_burst"]["albedo"]
    tf_nrm = tf_pack["vfx_transform_burst"]["normal"]
    tf_emi = tf_pack["vfx_transform_burst"]["emissive"]
    sg_alb = tf_pack["vfx_magic_sigil"]["albedo"]
    sg_emi = tf_pack["vfx_magic_sigil"]["emissive"]
    sp_alb = tf_pack["vfx_star_sparkle"]["albedo"]
    ef_alb = tf_pack["vfx_energy_facet"]["albedo"]

    bw, bh = 1480, 920
    board = Image.new("RGBA", (bw, bh), (34, 36, 52, 255))
    dr = ImageDraw.Draw(board)
    dr.text((24, 14), "TRUE 2D3D SKIN-TRANSFORMATION VFX QA BOARD — 8-FRAME PUFF/STARBURST · MAGIC SIGIL · SPARKLE MOTES · ENERGY FACET", fill=(238, 244, 255, 255))

    # Row 1: All 8 Frames of vfx_transform_burst (Albedo 2.5x = 160x160)
    dr.text((24, 44), "1) VFX_TRANSFORM_BURST ALBEDO (8 FRAMES · SCALLOPED 6-TONE CLOUD PUFFS + UN-OUTLINED HDR 4-POINT STARS):", fill=(154, 238, 212, 255))
    for fi in range(8):
        cell = tf_alb.crop((fi * 64, 0, (fi + 1) * 64, 64)).resize((160, 160), Image.Resampling.NEAREST)
        x0 = 24 + fi * 180
        dr.rectangle((x0 - 2, 68, x0 + 162, 232), fill=(52, 74, 64, 255), outline=(100, 128, 120, 255))
        board.alpha_composite(cell, (x0, 70))
        dr.text((x0 + 48, 236), f"FRAME {fi + 1}", fill=(224, 234, 250, 255))

    # Row 2: Normal + Selective Emissive + 4 Live Skin-Tinted Composites (Hachiware, Chiikawa, Unicorn, Vanguard!)
    dr.text((24, 272), "2) 3D NORMAL & SELECTIVE HDR EMISSIVE + PER-SKIN TINTED PREVIEWS (FRAME 4 HERO-REVEAL HALO):", fill=(255, 224, 142, 255))

    def _tint_preview(alb_c: Image.Image, emi_c: Image.Image, rgb: tuple[int, int, int]) -> Image.Image:
        aa = np.array(alb_c, dtype=np.float32)
        ee = np.array(emi_c, dtype=np.float32)
        t_v = np.array([rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0], dtype=np.float32)
        is_e = ee[..., 3:4] > 40.0
        # Keep non-emissive puffs richly tinted; glowing stars blend toward white-hot accent!
        out_rgb = np.where(is_e, np.clip(aa[..., :3] * (0.45 + 0.55 * t_v) + 40.0, 0, 255), np.clip(aa[..., :3] * (0.32 + 0.68 * t_v), 0, 255))
        res = np.concatenate([out_rgb, aa[..., 3:4]], axis=-1).astype(np.uint8)
        return Image.fromarray(res, "RGBA")

    f3_a = tf_alb.crop((3 * 64, 0, 4 * 64, 64))
    f3_n = tf_nrm.crop((3 * 64, 0, 4 * 64, 64))
    f3_e = tf_emi.crop((3 * 64, 0, 4 * 64, 64))
    row2_items = [
        ("F4 3D NORMAL", f3_n),
        ("F4 HDR EMISSIVE", f3_e),
        ("HACHIWARE SKY", _tint_preview(f3_a, f3_e, (110, 198, 255))),
        ("CHIIKAWA SAKURA", _tint_preview(f3_a, f3_e, (255, 179, 209))),
        ("UNICORN PASTEL", _tint_preview(f3_a, f3_e, (255, 148, 214))),
        ("USAGI GOLD", _tint_preview(f3_a, f3_e, (255, 228, 120))),
        ("VANGUARD CRIMSON", _tint_preview(f3_a, f3_e, (255, 72, 100))),
    ]
    for ri, (lbl, im) in enumerate(row2_items):
        up = im.resize((176, 176), Image.Resampling.NEAREST)
        x0 = 24 + ri * 204
        dr.rectangle((x0 - 2, 298, x0 + 178, 478), fill=(48, 66, 62, 255), outline=(104, 118, 148, 255))
        board.alpha_composite(up, (x0, 300))
        dr.text((x0 + 12, 484), lbl, fill=(230, 238, 255, 255))

    # Row 3: Ground Magic Sigil (Albedo + Emissive + Tinted), 4 Sparkle Motes (16x16 @ 8x), and Energy Facet (32x32 @ 4x)
    dr.text((24, 526), "3) GROUND MAGIC SIGIL (64x64) · 4 PIXEL SPARKLE/GEM/PUFF MOTES (16x16) · CLEAN ENERGY FACET (32x32):", fill=(168, 224, 255, 255))
    row3_items = [
        ("SIGIL ALBEDO", sg_alb.resize((192, 192), Image.Resampling.NEAREST), (58, 96, 66, 255)),
        ("SIGIL EMISSIVE", sg_emi.resize((192, 192), Image.Resampling.NEAREST), (18, 20, 32, 255)),
        ("SIGIL HACHI BLUE", _tint_preview(sg_alb, sg_emi, (110, 198, 255)).resize((192, 192), Image.Resampling.NEAREST), (58, 96, 66, 255)),
        ("MOTE 0: 4-PT STAR", sp_alb.crop((0, 0, 16, 16)).resize((128, 128), Image.Resampling.NEAREST), (48, 66, 62, 255)),
        ("MOTE 1: 8-PT STAR", sp_alb.crop((16, 0, 32, 16)).resize((128, 128), Image.Resampling.NEAREST), (48, 66, 62, 255)),
        ("MOTE 2: AETHER GEM", sp_alb.crop((32, 0, 48, 16)).resize((128, 128), Image.Resampling.NEAREST), (48, 66, 62, 255)),
        ("MOTE 3: MINI PUFF", sp_alb.crop((48, 0, 64, 16)).resize((128, 128), Image.Resampling.NEAREST), (48, 66, 62, 255)),
        ("ENERGY FACET 32", ef_alb.resize((128, 128), Image.Resampling.NEAREST), (30, 34, 50, 255)),
    ]
    cx_r3 = 24
    for lbl, im, bg in row3_items:
        w_i, h_i = im.size
        y_top = 556 + (192 - h_i) // 2
        dr.rectangle((cx_r3 - 2, y_top - 2, cx_r3 + w_i + 2, y_top + h_i + 2), fill=bg, outline=(106, 118, 148, 255))
        board.alpha_composite(im, (cx_r3, y_top))
        dr.text((cx_r3 + 4, 756), lbl, fill=(230, 238, 255, 255))
        cx_r3 += w_i + 22

    board.save(EXPORTS / "turnaround_transform_vfx_2d3d.png")
    return board


def render_placeables_qa_board(held_data: dict[str, dict[str, Image.Image]] | None = None) -> Image.Image:
    """Export Visual QA Board showcasing all upgraded Placeable Station/Block Tiles, Normals, Selective Emissives,
    32x32 Icons, and 48x48 4-Angle Held/Dropped Sprites."""
    EXPORTS.mkdir(parents=True, exist_ok=True)
    tiles_dir = ASSETS / "tiles"
    items_dir = ASSETS / "items"
    held_alb = (
        held_data["items"]["albedo"]
        if (held_data is not None and "items" in held_data)
        else Image.open(items_dir / "held_items_2d3d_albedo.png").convert("RGBA")
    )

    bw, bh = 1480, 960
    board = Image.new("RGBA", (bw, bh), (30, 32, 46, 255))
    dr = ImageDraw.Draw(board)
    dr.text((24, 14), "UNIFIED PLACEABLE BLOCK & STATION TEXTURES QA — TILES + NORMALS + SELECTIVE EMISSIVES + ICONS + 4-ANGLE HELD", fill=(238, 244, 255, 255))

    # Row 1: Upgraded 64x64 Surface Tiles (2x = 128x128) + Normals + Emissives
    dr.text((24, 44), "1) 32 TEXELS/M STATION & BLOCK SURFACE TEXTURES (FITTED POLYGONAL STONE · HONEY OAK · 8x8 FORGED METAL · SELECTIVE FIRE):", fill=(154, 238, 212, 255))
    tile_cards = [
        ("ASHLAR POLY", "ashlar_albedo.png"),
        ("ASHLAR NRM", "ashlar_normal.png"),
        ("FLAGSTONE", "flagstone_albedo.png"),
        ("WOOD OAK", "wood_deck_albedo.png"),
        ("METAL 8x8", "metal_trim_albedo.png"),
        ("BLUEPRINT 64", "blueprint_scroll_albedo.png"),
        ("EMBER ALB", "forge_ember_albedo.png"),
        ("EMBER EMI", "forge_ember_emissive.png"),
        ("FLAME ALB", "flame_pixel_albedo.png"),
        ("FLAME EMI", "flame_pixel_emissive.png"),
    ]
    for ti, (lbl, fname) in enumerate(tile_cards):
        im = Image.open(tiles_dir / fname).convert("RGBA").resize((128, 128), Image.Resampling.NEAREST)
        x0 = 24 + ti * 144
        y0 = 70
        dr.rectangle((x0 - 2, y0 - 2, x0 + 130, y0 + 130), outline=(88, 96, 124, 255))
        board.alpha_composite(im, (x0, y0))
        dr.text((x0 + 4, y0 + 134), lbl, fill=(214, 224, 242, 255))

    # Row 2: All 4 Upgraded 32x32 HUD/Workshop Icons (4x = 128x128) + Side-by-Side Comparison with Polygonal Masonry Block Slot 10
    dr.text((24, 240), "2) 32x32 HUD & WORKSHOP ICONS (4x NEAREST) — UNIFIED WITH POLYGONAL SANCTUARY MASONRY:", fill=(255, 224, 142, 255))
    icon_cards = [
        ("ITEM_WORKBENCH", "item_workbench.png"),
        ("ITEM_FURNACE", "item_furnace.png"),
        ("ITEM_TORCH", "item_torch.png"),
        ("ITEM_BRICK (POLY)", "item_brick.png"),
        ("ITEM_BANNER_FRAME", "item_banner_frame.png"),
    ]
    for ii, (lbl, fname) in enumerate(icon_cards):
        im = Image.open(items_dir / fname).convert("RGBA").resize((128, 128), Image.Resampling.NEAREST)
        x0 = 24 + ii * 172
        y0 = 268
        dr.rectangle((x0 - 2, y0 - 2, x0 + 130, y0 + 130), fill=(44, 48, 66, 255), outline=(112, 122, 156, 255))
        board.alpha_composite(im, (x0, y0))
        dr.text((x0 + 2, y0 + 134), lbl, fill=(235, 240, 255, 255))

    # Reference tile from poly_block_atlas (THEME_ASHLAR Slot 10) right next to icons!
    poly_blk = Image.open(tiles_dir / "poly_block_atlas_albedo.png").convert("RGBA")
    ref_crop = poly_blk.crop((2 * 48 + 8, 2 * 48 + 8, 2 * 48 + 40, 2 * 48 + 40)).resize((128, 128), Image.Resampling.NEAREST)
    rx0 = 24 + 5 * 172 + 24
    dr.rectangle((rx0 - 2, 266, rx0 + 130, 398), outline=(232, 190, 92, 255))
    board.alpha_composite(ref_crop, (rx0, 268))
    dr.text((rx0 + 2, 402), "REF: POLY BLOCK", fill=(255, 224, 142, 255))

    # Row 3: All 4 Upgraded 48x48 4-Angle Held/Dropped Sprites (3x = 144x144)
    dr.text((24, 444), "3) 4-ANGLE 2D3D HELD & DROPPED PLACEABLE SPRITES (LEVEL 3/4 · SIDE · TOP +28° · LOW -16°):", fill=(154, 212, 255, 255))
    held_specs = [
        ("WORKBENCH", 14),
        ("FURNACE", 15),
        ("TORCH", 7),
        ("POLY BRICK", 16),
    ]
    ang_names = ("LVL 3/4", "SIDE", "TOP +28°", "LOW -16°")
    for hi, (h_lbl, slot_idx) in enumerate(held_specs):
        col = slot_idx % 8
        base_row = slot_idx // 8
        bx0 = 24 + (hi % 2) * 728
        by0 = 472 + (hi // 2) * 232
        dr.text((bx0, by0), h_lbl, fill=(255, 232, 168, 255))
        for bi in range(4):
            rr = bi * 6 + base_row
            cell = held_alb.crop((col * 48, rr * 48, (col + 1) * 48, (rr + 1) * 48)).resize((144, 144), Image.Resampling.NEAREST)
            cx0 = bx0 + bi * 168
            cy0 = by0 + 22
            dr.rectangle((cx0 - 2, cy0 - 2, cx0 + 146, cy0 + 146), fill=(42, 46, 64, 255), outline=(88, 96, 126, 255))
            board.alpha_composite(cell, (cx0, cy0))
            dr.text((cx0 + 36, cy0 + 150), ang_names[bi], fill=(208, 218, 238, 255))

    board.save(EXPORTS / "turnaround_placeable_blocks_and_stations.png")
    print("[Terraria3D] Exported exports/turnaround_placeable_blocks_and_stations.png!")
    return board


def render_creatures_qa_boards(
    sl_sheets: dict[str, Image.Image],
    rd_sheets: dict[str, Image.Image],
    gl_sheets: dict[str, Image.Image],
    bs_sheets: dict[str, Image.Image],
) -> None:
    """Export both the 8-dir + Move/Attack Action Strip board AND the 24-View Multi-Pitch board for Mobs & Boss."""
    EXPORTS.mkdir(parents=True, exist_ok=True)
    b_slime = render_8dir_turnaround_board(
        sl_sheets["albedo"], sl_sheets["emissive"], sl_sheets["normal"],
        64, 64, scale=3,
        extra_cols=[("HOP COIL", 4, 1), ("HOP APEX", 6, 1), ("LUNGE 1", 11, 1), ("LUNGE 2", 13, 1), ("TOP 3/4", 6, 9), ("LOW 3/4", 6, 17)],
    )
    b_raider = render_8dir_turnaround_board(
        rd_sheets["albedo"], rd_sheets["emissive"], rd_sheets["normal"],
        64, 64, scale=3,
        extra_cols=[("WALK 1", 4, 1), ("WALK 3", 6, 1), ("WINDUP", 11, 1), ("X-CLEAVE", 12, 1), ("TOP 3/4", 12, 9), ("LOW 3/4", 11, 17)],
    )
    b_golem = render_8dir_turnaround_board(
        gl_sheets["albedo"], gl_sheets["emissive"], gl_sheets["normal"],
        64, 64, scale=3,
        extra_cols=[("WALK 1", 4, 1), ("WALK 3", 6, 1), ("HOIST", 11, 1), ("SLAM", 13, 1), ("TOP 3/4", 13, 9), ("LOW 3/4", 11, 17)],
    )
    b_boss = render_8dir_turnaround_board(
        bs_sheets["albedo"], bs_sheets["emissive"], bs_sheets["normal"],
        128, 128, scale=2,
        extra_cols=[("MARCH", 5, 1), ("CLEAVE", 9, 1), ("SKY APEX", 13, 1), ("SLAM", 15, 1), ("ROAR", 17, 1), ("LOW SKY", 13, 17)],
    )
    mw = max(b_slime.width, b_raider.width, b_golem.width, b_boss.width)
    mh = b_slime.height + b_raider.height + b_golem.height + b_boss.height
    mob_board = Image.new("RGBA", (mw, mh), (48, 47, 63, 255))
    cy = 0
    for img in (b_slime, b_raider, b_golem, b_boss):
        mob_board.alpha_composite(img, ((mw - img.width) // 2, cy))
        cy += img.height
    mob_board.save(EXPORTS / "turnaround_mobs_and_boss.png")

    mp_boards = [
        render_multipitch_turnaround_board(sl_sheets["albedo"], sl_sheets["emissive"], sl_sheets["normal"], 64, 64, scale=2, title="SLIME TINH THE (16x24: NGHIENG TREN / NGANG / NGHIENG DUOI)"),
        render_multipitch_turnaround_board(rd_sheets["albedo"], rd_sheets["emissive"], rd_sheets["normal"], 64, 64, scale=2, title="KY SI HAC AM - VOID ONI RAIDER (16x24: NGHIENG TREN / NGANG / NGHIENG DUOI)"),
        render_multipitch_turnaround_board(gl_sheets["albedo"], gl_sheets["emissive"], gl_sheets["normal"], 64, 64, scale=2, title="NGUOI DA AETHER - BASALT GOLEM (16x24: NGHIENG TREN / NGANG / NGHIENG DUOI)"),
        render_multipitch_turnaround_board(bs_sheets["albedo"], bs_sheets["emissive"], bs_sheets["normal"], 128, 128, scale=1, title="BOSS MALAKOR - ABYSSAL SOVEREIGN (20x24: NGHIENG TREN / NGANG / NGHIENG DUOI)"),
    ]
    mp_w = max(im.width for im in mp_boards)
    mp_h = sum(im.height for im in mp_boards)
    mp_comp = Image.new("RGBA", (mp_w, mp_h), (46, 45, 62, 255))
    cy_mp = 0
    for im_mp in mp_boards:
        mp_comp.alpha_composite(im_mp, ((mp_w - im_mp.width) // 2, cy_mp))
        cy_mp += im_mp.height
    mp_comp.save(EXPORTS / "turnaround_mobs_and_boss_multipitch.png")


def main() -> None:
    t0 = time.perf_counter()
    EXPORTS.mkdir(parents=True, exist_ok=True)

    w_sheets = bake_hero_sheet(preset_hero_wanderer())
    v_sheets = bake_hero_sheet(preset_hero_vanguard())
    p_sheets = bake_hero_purin()
    u_sheets = bake_hero_unicorn()
    chii_sheets = bake_chiikawa_member("chiikawa")
    hachi_sheets = bake_chiikawa_member("hachiware")
    usagi_sheets = bake_chiikawa_member("usagi")
    courage_sheets = bake_hero_courage_eggplant()
    tapi_sheets = bake_hero_tapi_potato()
    lollipop_sheets, lollipop_prop_sheets = bake_hero_lollipop_kid()
    lollipop_preview = _composite_lollipop_kid_preview_sheets(lollipop_sheets, lollipop_prop_sheets)
    gem_sheets = bake_companion_gemini()
    sl_sheets = bake_mob_slime()
    rd_sheets = bake_mob_raider()
    gl_sheets = bake_mob_golem()
    bs_sheets = bake_boss_malakor()
    bake_3d_world_textures()
    bake_meadow_flora_atlas()
    bake_polygonal_world_atlases()
    bake_object_and_vfx_pixel_textures()
    vfx_sheets = bake_2d3d_combat_vfx_sheets()
    bake_all_lowpoly_3d_items()
    held_data = bake_2d3d_held_items_and_hands()
    bake_pixel_lowpoly_ui()
    import compose_terraria_style_bgm
    compose_terraria_style_bgm.bake_all_bgm_tracks()
    import bake_npcs_and_campaign_bosses
    bake_npcs_and_campaign_bosses.bake_all_npcs_and_campaign_bosses()
    import bake_placeable_stations
    bake_placeable_stations.bake_all_placeable_stations()
    render_held_tools_qa_board(held_data).save(EXPORTS / "turnaround_held_tools_2d3d.png")
    render_placeables_qa_board(held_data)

    # Export Visual QA Turnaround Boards!
    for fname, sheets in (
        ("turnaround_hero_wanderer.png", w_sheets),
        ("turnaround_hero_vanguard.png", v_sheets),
        ("turnaround_hero_purin.png", p_sheets),
        ("turnaround_hero_chiikawa.png", chii_sheets),
        ("turnaround_hero_hachiware.png", hachi_sheets),
        ("turnaround_hero_usagi.png", usagi_sheets),
        ("turnaround_hero_courage_eggplant.png", courage_sheets),
        ("turnaround_hero_tapi_potato.png", tapi_sheets),
        ("turnaround_hero_lollipop_kid.png", lollipop_preview),
    ):
        hero_board = render_8dir_turnaround_board(
            sheets["albedo"], sheets["emissive"], sheets["normal"],
            64, 64, scale=5,
            extra_cols=[
                ("WALK 1", 4, 1), ("WALK 2", 5, 1), ("WALK 3", 7, 1), ("WALK 4", 8, 1),
                ("SLASH 1", 11, 1), ("SLASH 2", 12, 1), ("SLASH 3", 13, 1),
                ("FRONT NRM", 0, 0), ("3/4 NRM", 0, 1), ("BACK NRM", 0, 4),
            ],
        )
        hero_board.save(EXPORTS / fname)

    # Composite 3-Row Chiikawa Trio Turnaround QA Board!
    b_chii = render_8dir_turnaround_board(
        chii_sheets["albedo"], chii_sheets["emissive"], chii_sheets["normal"],
        64, 64, scale=3,
        extra_cols=[("WALK 1", 4, 1), ("WALK 3", 7, 1), ("ATK 2", 12, 1), ("BACK NRM", 0, 4)],
    )
    b_hachi = render_8dir_turnaround_board(
        hachi_sheets["albedo"], hachi_sheets["emissive"], hachi_sheets["normal"],
        64, 64, scale=3,
        extra_cols=[("WALK 1", 4, 1), ("WALK 3", 7, 1), ("ATK 2", 12, 1), ("BACK NRM", 0, 4)],
    )
    b_usagi = render_8dir_turnaround_board(
        usagi_sheets["albedo"], usagi_sheets["emissive"], usagi_sheets["normal"],
        64, 64, scale=3,
        extra_cols=[("WALK 1", 4, 1), ("WALK 3", 7, 1), ("ATK 2", 12, 1), ("BACK NRM", 0, 4)],
    )
    tw_c = max(b_chii.width, b_hachi.width, b_usagi.width)
    th_c = b_chii.height + b_hachi.height + b_usagi.height
    trio_board = Image.new("RGBA", (tw_c, th_c), (48, 47, 63, 255))
    cy_c = 0
    for img_c in (b_chii, b_hachi, b_usagi):
        trio_board.alpha_composite(img_c, ((tw_c - img_c.width) // 2, cy_c))
        cy_c += img_c.height
    trio_board.save(EXPORTS / "turnaround_chiikawa_trio.png")

    uni_board = render_8dir_turnaround_board(
        u_sheets["albedo"], u_sheets["emissive"], u_sheets["normal"],
        96, 96, scale=4,
        extra_cols=[
            ("GALLOP 1", 4, 1), ("GALLOP 2", 5, 1), ("GALLOP 3", 7, 1), ("GALLOP 4", 8, 1),
            ("CHARGE 1", 10, 1), ("CHARGE 2", 12, 1), ("CHARGE 3", 13, 1),
            ("FRONT NRM", 0, 0), ("3/4 NRM", 0, 1), ("BACK NRM", 0, 4),
        ],
    )
    uni_board.save(EXPORTS / "turnaround_hero_unicorn.png")

    # Export Mandatory Multi-Pitch (Goc Nghieng Tren +28 / Chuan Ngang +8.5 / Goc Nghieng Duoi -16) QA Board!
    mp_boards = [
        render_multipitch_turnaround_board(hachi_sheets["albedo"], hachi_sheets["emissive"], hachi_sheets["normal"], 64, 64, scale=2, title="HACHIWARE (24-VIEW: NGHIENG TREN / NGANG / NGHIENG DUOI)"),
        render_multipitch_turnaround_board(usagi_sheets["albedo"], usagi_sheets["emissive"], usagi_sheets["normal"], 64, 64, scale=2, title="USAGI (24-VIEW: NGHIENG TREN / NGANG / NGHIENG DUOI)"),
        render_multipitch_turnaround_board(p_sheets["albedo"], p_sheets["emissive"], p_sheets["normal"], 64, 64, scale=2, title="PURIN PUDDING (24-VIEW: NGHIENG TREN / NGANG / NGHIENG DUOI)"),
        render_multipitch_turnaround_board(u_sheets["albedo"], u_sheets["emissive"], u_sheets["normal"], 96, 96, scale=2, title="HAMSTER UNICORN (24-VIEW: NGHIENG TREN / NGANG / NGHIENG DUOI)"),
        render_multipitch_turnaround_board(w_sheets["albedo"], w_sheets["emissive"], w_sheets["normal"], 64, 64, scale=2, title="KAELEN WANDERER (24-VIEW: NGHIENG TREN / NGANG / NGHIENG DUOI)"),
    ]
    mp_w = max(im.width for im in mp_boards)
    mp_h = sum(im.height for im in mp_boards)
    mp_comp = Image.new("RGBA", (mp_w, mp_h), (46, 45, 62, 255))
    cy_mp = 0
    for im_mp in mp_boards:
        mp_comp.alpha_composite(im_mp, ((mp_w - im_mp.width) // 2, cy_mp))
        cy_mp += im_mp.height
    mp_comp.save(EXPORTS / "turnaround_multipitch_angles.png")

    # Composite Mob & Boss 24-View Multi-Pitch + Action QA Boards
    render_creatures_qa_boards(sl_sheets, rd_sheets, gl_sheets, bs_sheets)

    # Export Visual QA Board for 2D3D Gemini Companion & Animated 2D3D Combat VFX!
    b_gem = render_8dir_turnaround_board(
        gem_sheets["albedo"], gem_sheets["emissive"], gem_sheets["normal"],
        48, 48, scale=4,
        extra_cols=[
            ("IDLE 1", 0, 1), ("IDLE 2", 2, 1),
            ("BUSY 1", 4, 1), ("BUSY 2", 5, 1), ("BUSY 3", 6, 1), ("BUSY 4", 7, 1),
            ("FRONT NRM", 0, 0), ("3/4 NRM", 0, 1), ("BACK NRM", 0, 4),
        ],
    )
    b_wave = render_8dir_turnaround_board(
        vfx_sheets["vfx_sword_wave"]["albedo"], vfx_sheets["vfx_sword_wave"]["emissive"], vfx_sheets["vfx_sword_wave"]["normal"],
        64, 64, scale=3,
        extra_cols=[
            ("WAVE F1", 0, 1), ("WAVE F2", 1, 1), ("WAVE F3", 2, 1), ("WAVE F4", 3, 1), ("WAVE F5", 4, 1), ("WAVE F6", 5, 1),
            ("SIDE F3", 2, 2), ("FRONT NRM", 0, 0), ("3/4 NRM", 0, 1),
        ],
    )
    # Strip row: 6-frame Slash Arc + Star Bolt + Void Orb
    strip_w = max(b_gem.width, b_wave.width)
    strip_h = 260
    strip = Image.new("RGBA", (strip_w, strip_h), (48, 47, 63, 255))
    dr = ImageDraw.Draw(strip)
    sx0 = 40
    for fi in range(6):
        cell = vfx_sheets["vfx_slash_arc"]["albedo"].crop((fi * 64, 0, (fi + 1) * 64, 64)).resize((160, 160), Image.Resampling.NEAREST)
        strip.alpha_composite(cell, (sx0 + fi * 168, 26))
        dr.text((sx0 + fi * 168 + 44, 198), f"SLASH F{fi + 1}", fill=(210, 214, 232, 255))
    bx0 = sx0 + 6 * 168 + 32
    for bi, (lbl_b, key_b, col_b, row_b) in enumerate((
        ("BOLT 3/4", "vfx_star_bolt", 1, 1),
        ("BOLT SIDE", "vfx_star_bolt", 3, 2),
        ("ORB F1", "vfx_void_orb", 0, 1),
        ("ORB F4", "vfx_void_orb", 3, 1),
    )):
        sh_b = vfx_sheets[key_b]["albedo"]
        c_b = sh_b.crop((col_b * 48, row_b * 48, (col_b + 1) * 48, (row_b + 1) * 48)).resize((144, 144), Image.Resampling.NEAREST)
        if bx0 + bi * 156 + 144 < strip_w:
            strip.alpha_composite(c_b, (bx0 + bi * 156, 34))
            dr.text((bx0 + bi * 156 + 34, 198), lbl_b, fill=(210, 214, 232, 255))

    vg_board = Image.new("RGBA", (strip_w, b_gem.height + b_wave.height + strip_h), (48, 47, 63, 255))
    vg_board.alpha_composite(b_gem, ((strip_w - b_gem.width) // 2, 0))
    vg_board.alpha_composite(b_wave, ((strip_w - b_wave.width) // 2, b_gem.height))
    vg_board.alpha_composite(strip, (0, b_gem.height + b_wave.height))
    vg_board.save(EXPORTS / "turnaround_vfx_and_gemini.png")
    render_transform_vfx_qa_board(vfx_sheets)

    dt = time.perf_counter() - t0
    print(f"[Terraria3D] Baked 8-dir Hero/Vanguard/Purin/Unicorn/Gemini/VFX/Mobs/Boss in {dt:.2f}s!")


if __name__ == "__main__":
    if "--only-clouds" in sys.argv:
        bake_pixel_cloud_atlas()
    elif "--only-placeables" in sys.argv:
        t_p0 = time.perf_counter()
        bake_3d_world_textures()
        bake_polygonal_world_atlases()
        bake_object_and_vfx_pixel_textures()
        bake_all_lowpoly_3d_items()
        held_p = bake_2d3d_held_items_and_hands()
        import bake_placeable_stations
        bake_placeable_stations.bake_all_placeable_stations()
        render_held_tools_qa_board(held_p).save(EXPORTS / "turnaround_held_tools_2d3d.png")
        render_placeables_qa_board(held_p)
        print(f"[Terraria3D] Baked unified placeable stations (24-view x 8-frame), polygonal masonry, icons & held sheets in {time.perf_counter() - t_p0:.2f}s!")
    elif "--only-fp-hands" in sys.argv:
        t_fp0 = time.perf_counter()
        held_fp = bake_2d3d_held_items_and_hands()
        render_held_tools_qa_board(held_fp).save(EXPORTS / "turnaround_held_tools_2d3d.png")
        print(f"[Terraria3D] Baked foreshortened FP/TP hands & held items in {time.perf_counter() - t_fp0:.2f}s!")
    elif "--only-transform-vfx" in sys.argv:
        t_tf0 = time.perf_counter()
        tf_pack = bake_2d3d_transform_vfx_assets()
        render_transform_vfx_qa_board(tf_pack)
        print(f"[Terraria3D] Baked True 2D3D skin-transformation VFX textures & QA board in {time.perf_counter() - t_tf0:.2f}s!")
    elif "--only-terraprisma" in sys.argv:
        t_tp0 = time.perf_counter()
        bake_terraprisma_blade_vfx()
        bake_all_lowpoly_3d_items()
        held_tp = bake_2d3d_held_items_and_hands()
        render_held_tools_qa_board(held_tp).save(EXPORTS / "turnaround_held_tools_2d3d.png")
        print(f"[Terraria3D] Baked 32-frame Wuxia Terraprisma Jian + 8-frame Slash + Icon & Held Sword in {time.perf_counter() - t_tp0:.2f}s!")
    elif "--only-malakor" in sys.argv:
        t_m0 = time.perf_counter()
        bs_s = bake_boss_malakor()
        b_mal = render_8dir_turnaround_board(
            bs_s["albedo"], bs_s["emissive"], bs_s["normal"],
            128, 128, scale=2,
            extra_cols=[
                ("WALK 1", 4, 1), ("CLEAVE 1", 8, 1), ("CLEAVE 2", 9, 1), ("CLEAVE 3", 10, 1),
                ("LEAP 1", 12, 1), ("LEAP 2", 13, 1), ("SLAM", 15, 1), ("CAST", 17, 1),
            ],
        )
        b_mal.save(EXPORTS / "turnaround_boss_malakor_actions.png")
        print(f"[Terraria3D] Baked redesigned 24-view Boss Malakor (20x24 of 128x128) in {time.perf_counter() - t_m0:.2f}s!")
    elif "--only-creatures" in sys.argv:
        t_cr0 = time.perf_counter()
        sl_s = bake_mob_slime()
        rd_s = bake_mob_raider()
        gl_s = bake_mob_golem()
        bs_s = bake_boss_malakor()
        render_creatures_qa_boards(sl_s, rd_s, gl_s, bs_s)
        print(f"[Terraria3D] Baked 24-view Multi-Pitch Mobs (16x24) & Boss Malakor (20x24) + QA boards in {time.perf_counter() - t_cr0:.2f}s!")
    elif "--only-campaign" in sys.argv:
        import bake_npcs_and_campaign_bosses
        bake_npcs_and_campaign_bosses.bake_all_npcs_and_campaign_bosses()
    elif "--only-fonts" in sys.argv:
        from bake_pixel_font import bake_all_pixel_fonts
        bake_all_pixel_fonts()
    elif "--only-courage" in sys.argv:
        t_c0 = time.perf_counter()
        c_sh = bake_hero_courage_eggplant()
        bake_all_lowpoly_3d_items()
        held_c = bake_2d3d_held_items_and_hands()
        bake_boss_defeat_nova_vfx()
        render_held_tools_qa_board(held_c).save(EXPORTS / "turnaround_held_tools_2d3d.png")
        b_c = render_multipitch_turnaround_board(
            c_sh["albedo"], c_sh["emissive"], c_sh["normal"],
            64, 64, scale=3,
            title="CHUBBY TEARY COURAGE (24-VIEW: TOP +28° / LEVEL +8.5° / LOW -16°)",
        )
        b_c.save(EXPORTS / "turnaround_hero_courage_eggplant.png")
        print(f"[Terraria3D] Baked Chubby Teary Courage (24-view 16x24), skin icon, 8-skin TP/FP hands & vfx_boss_defeat_nova in {time.perf_counter() - t_c0:.2f}s!")
    elif "--only-tapi-potato" in sys.argv:
        t_tp1 = time.perf_counter()
        t_sh = bake_hero_tapi_potato()
        held_t = bake_2d3d_held_items_and_hands()
        render_held_tools_qa_board(held_t).save(EXPORTS / "turnaround_held_tools_2d3d.png")
        b_t = render_multipitch_turnaround_board(
            t_sh["albedo"], t_sh["emissive"], t_sh["normal"],
            64, 64, scale=3,
            title="CHUBBY TAPI POTATO (24-VIEW: TOP +28° / LEVEL +8.5° / LOW -16°)",
        )
        b_t.save(EXPORTS / "turnaround_hero_tapi_potato.png")
        print(f"[Terraria3D] Baked Extra-Chubby Tapi Potato (24-view 16x24) & 9-skin TP/FP hands in {time.perf_counter() - t_tp1:.2f}s!")
    elif "--only-lollipop-kid" in sys.argv:
        t_lk0 = time.perf_counter()
        lk_sh, lk_prop = bake_hero_lollipop_kid()
        held_lk = bake_2d3d_held_items_and_hands(hands_only=True)
        render_held_tools_qa_board(held_lk).save(EXPORTS / "turnaround_held_tools_2d3d.png")
        lk_prev = _composite_lollipop_kid_preview_sheets(lk_sh, lk_prop)
        b_lk = render_multipitch_turnaround_board(
            lk_prev["albedo"], lk_prev["emissive"], lk_prev["normal"],
            64, 64, scale=3,
            title="LOLLIPOP PROPELLER KID (24-VIEW: TOP +28° / LEVEL +8.5° / LOW -16° + SPINNING PROPELLER)",
        )
        b_lk.save(EXPORTS / "turnaround_hero_lollipop_kid.png")
        print(f"[Terraria3D] Baked Lollipop Propeller Kid (24-view 16x24 + 8x3 Spinning Propeller) & 11-skin TP/FP hands in {time.perf_counter() - t_lk0:.2f}s!")
    elif "--only-propeller-hamster" in sys.argv:
        t_ph0 = time.perf_counter()
        ph_sh, ph_prop = bake_hero_propeller_hamster()
        held_ph = bake_2d3d_held_items_and_hands(hands_only=True)
        render_held_tools_qa_board(held_ph).save(EXPORTS / "turnaround_held_tools_2d3d.png")
        ph_prev = _composite_lollipop_kid_preview_sheets(ph_sh, ph_prop)
        b_ph = render_multipitch_turnaround_board(
            ph_prev["albedo"], ph_prev["emissive"], ph_prev["normal"],
            64, 64, scale=3,
            title="PROPELLER-CAP MOCHI HAMSTER (24-VIEW: TOP +28° / LEVEL +8.5° / LOW -16° + 3-BLADE YELLOW PROPELLER)",
        )
        b_ph.save(EXPORTS / "turnaround_hero_propeller_hamster.png")
        print(f"[Terraria3D] Baked Propeller-Cap Mochi Hamster (24-view 16x24 + 8x3 3-Blade Yellow Propeller) & 11-skin TP/FP hands in {time.perf_counter() - t_ph0:.2f}s!")
    elif "--only-terraprisma" in sys.argv:
        t_tp0 = time.perf_counter()
        bake_all_lowpoly_3d_items()
        held_tp = bake_2d3d_held_items_and_hands()
        bake_terraprisma_blade_vfx()
        render_held_tools_qa_board(held_tp).save(EXPORTS / "turnaround_held_tools_2d3d.png")
        print(f"[Terraria3D] Baked Summoner Terraprisma icon, held slot 47 & 4-frame 2D3D VFX blade strip in {time.perf_counter() - t_tp0:.2f}s!")
    else:
        from bake_pixel_font import bake_all_pixel_fonts
        bake_all_pixel_fonts()
        main()
