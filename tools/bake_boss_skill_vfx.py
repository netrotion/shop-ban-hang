#!/usr/bin/env python3
"""
Bespoke Boss Skill & Arena Hazard Pixel-PBR Baker (ZERO Shared Textures Across All 19 Bosses!)

Bakes:
  1. 19 Unique 8-Direction x 6-Frame True 2D3D Pixel-PBR Projectile Sprite Sheets
     (assets/vfx/boss_skills/vfx_boss_*_{albedo,normal,emissive}.png)
     with strict zero-clipping margin verification across all 48 cells per sheet.
  2. 19 Unique 64x64 Pixel-Art Ground Hazard Telegraph Sigils
     (assets/vfx/boss_skills/sigil_{s1..s12,e1..e7}.png)
  3. Composite Visual QA Board: exports/qa_boss_bespoke_skill_vfx_overview.png
"""
from __future__ import annotations

import concurrent.futures
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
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
    shade_ortho_buffer,
)

OUT_DIR = ROOT / "assets" / "vfx" / "boss_skills"
EXPORTS = ROOT / "exports"

M1, M2, M3, M4 = 1, 2, 3, 4

# (vfx_id, sigil_key, frame_px, title_short)
BOSS_SKILL_LIST: list[tuple[str, str, int, str]] = [
    ("vfx_boss_s1_royal_gel_prism", "sigil_s1", 48, "S1 GELORA · Royal Gel Prism"),
    ("vfx_boss_s2_astral_eye_ray", "sigil_s2", 48, "S2 ORBIS · Astral Eye Ray"),
    ("vfx_boss_s3_crypt_soul_scythe", "sigil_s3", 64, "S3 OSSIAN · Crypt Soul Scythe"),
    ("vfx_boss_s4_vespera_honey_stinger", "sigil_s4", 48, "S4 VESPERA · Venom Stinger"),
    ("vfx_boss_s5_ouroboros_drill_fang", "sigil_s5", 64, "S5 OUROBOROS · Crystal Drill Fang"),
    ("vfx_boss_s6_malakor_blood_crescent", "sigil_s6", 64, "S6 MALAKOR · Bloodmoon Crescent"),
    ("vfx_boss_s7_vulcan_magma_meteor", "sigil_s7", 48, "S7 VULCANUS · Magma Meteor"),
    ("vfx_boss_s8_chrono_gear_lance", "sigil_s8", 64, "S8 CHRONO TWINS · Clockwork Lance"),
    ("vfx_boss_s9_sylvanus_thorn_lotus", "sigil_s9", 48, "S9 SYLVANUS · Thorn Lotus Saw"),
    ("vfx_boss_s10_leviathan_storm_trident", "sigil_s10", 64, "S10 THALASSOR · Storm Trident"),
    ("vfx_boss_s11_solaris_eclipse_corona", "sigil_s11", 64, "S11 SOLARIS · Eclipse Corona"),
    ("vfx_boss_s12_aetherion_cosmic_comet", "sigil_s12", 64, "S12 AETHERION · Cosmic Comet"),
    ("vfx_boss_e1_hanami_sakura_petal", "sigil_e1", 48, "E1 HANAMI · Sakura Petal Blade"),
    ("vfx_boss_e2_pierrot_crimson_card", "sigil_e2", 48, "E2 PIERROT · Crimson Tarot Card"),
    ("vfx_boss_e3_tempest_sky_cannonball", "sigil_e3", 48, "E3 SKYDRAKE · Sky Cannonball"),
    ("vfx_boss_e4_sphinx_ankh_sandblade", "sigil_e4", 64, "E4 AUREA · Pharaoh Ankh Blade"),
    ("vfx_boss_e5_seraphina_prism_lance", "sigil_e5", 64, "E5 SERAPHINA · Rainbow Star-Lance"),
    ("vfx_boss_e6_samhain_jack_lantern", "sigil_e6", 48, "E6 SAMHAIN · Jack-o'-Lantern Bomb"),
    ("vfx_boss_e7_omega_phase_xblade", "sigil_e7", 64, "E7 OMEGA-ZERO · Phase-X Saber"),
]


def _add_ring3d(
    buf: OrthoPixelBuffer,
    center: tuple[float, float, float],
    rad: float,
    tube: float,
    segs: int,
    mat_id: int,
    part_id: int,
    rot_m: np.ndarray | None = None,
    phase: float = 0.0,
) -> None:
    cx, cy, cz = center
    pts = []
    for i in range(segs):
        a = phase + i * math.tau / segs
        v = np.array([math.cos(a) * rad, math.sin(a) * rad, 0.0], dtype=np.float32)
        if rot_m is not None:
            v = rot_m @ v
        pts.append((cx + float(v[0]), cy + float(v[1]), cz + float(v[2])))
    for i in range(segs):
        buf.add_faceted_prism(pts[i], pts[(i + 1) % segs], tube, tube, 5, mat_id, part_id)


def _verify_margins(name: str, alb: Image.Image, fw: int, fh: int) -> tuple[int, str]:
    arr = np.array(alb, dtype=np.uint8)
    cols = alb.width // fw
    rows = alb.height // fh
    clipped = []
    for r in range(rows):
        y0 = r * fh
        for c in range(cols):
            x0 = c * fw
            a = arr[y0 : y0 + fh, x0 : x0 + fw, 3]
            s = ""
            if np.any(a[0, :] > 0):
                s += "T"
            if np.any(a[fh - 1, :] > 0):
                s += "B"
            if np.any(a[:, 0] > 0):
                s += "L"
            if np.any(a[:, fw - 1] > 0):
                s += "R"
            if s:
                clipped.append((c, r, s))
    if clipped:
        samp = ", ".join(f"(c={c},r={r}:{s})" for c, r, s in clipped[:6])
        return len(clipped), f"[SkillVFX] WARN {name}: {len(clipped)}/{cols * rows} clipped -> {samp}"
    return 0, f"[SkillVFX] {name} ({cols}x{rows} of {fw}x{fh}): OK (0 clipped cells)"


def _bake_one_projectile(spec: tuple[str, str, int, str]) -> tuple[str, int, str]:
    vfx_id, _sigil, fw, _title = spec
    fh = fw
    alb_s = Image.new("RGBA", (fw * 6, fh * 8), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 6, fh * 8), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 6, fh * 8), (0, 0, 0, 0))

    gold = make_6tone_ramp("#6e4412", "#aa701e", "#e0a236", "#fcd560", "#fff3b2", "#ffffff")
    obsidian = make_6tone_ramp("#120d1f", "#241b3b", "#3d3161", "#5d4e8c", "#8676ba", "#b8abf0")
    steel = make_6tone_ramp("#1e2738", "#354561", "#546b91", "#7f99c2", "#b2c8eb", "#e4efff")

    ramps: dict[int, list[tuple[int, int, int]]] = {}
    emi_mats: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]] = {}
    spec_mats = {M1, M2}
    outline = (16, 12, 26)

    if vfx_id == "vfx_boss_s1_royal_gel_prism":
        ramps = {
            M1: make_6tone_ramp("#0c3d30", "#187054", "#2cb078", "#5ae698", "#a4ffca", "#e6fff0"),
            M2: gold,
            M3: make_6tone_ramp("#28c8ff", "#78ebff", "#c8fbff", "#f2ffff", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#155e44", "#279c6d", "#54db9c", "#98ffca", "#d9ffeb", "#ffffff"),
        }
        emi_mats = {M3: ((226, 254, 255), (68, 234, 255))}
        outline = (10, 26, 22)
    elif vfx_id == "vfx_boss_s2_astral_eye_ray":
        ramps = {
            M1: make_6tone_ramp("#4d3214", "#855622", "#be8236", "#e8b458", "#ffdf94", "#fff7d9"),
            M2: make_6tone_ramp("#1d1240", "#362273", "#5839ad", "#855ee0", "#b696ff", "#e2d4ff"),
            M3: make_6tone_ramp("#b032ff", "#dc7aff", "#f4c2ff", "#fdf2ff", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#38deff", "#88f2ff", "#d4fcff", "#f5ffff", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((248, 224, 255), (188, 76, 255)), M4: ((224, 254, 255), (72, 228, 255))}
    elif vfx_id == "vfx_boss_s3_crypt_soul_scythe":
        ramps = {
            M1: make_6tone_ramp("#232d33", "#3b4c54", "#5b737d", "#84a0ab", "#b4cdd6", "#e0f0f5"),
            M2: make_6tone_ramp("#523a18", "#876126", "#bd8d3d", "#e8bc62", "#ffe4a2", "#fff8de"),
            M3: make_6tone_ramp("#22d8e6", "#6ef4ff", "#c4fcff", "#f2ffff", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#66615a", "#999387", "#ccc6b8", "#ebe6da", "#faf8f2", "#ffffff"),
        }
        emi_mats = {M3: ((222, 255, 255), (56, 232, 255))}
    elif vfx_id == "vfx_boss_s4_vespera_honey_stinger":
        ramps = {
            M1: obsidian,
            M2: make_6tone_ramp("#7d4c0e", "#c27c16", "#f5ae28", "#ffd858", "#fff4ac", "#ffffff"),
            M3: make_6tone_ramp("#42e664", "#8cff88", "#d4ffc2", "#f5ffeb", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#e69c18", "#ffd03e", "#fff092", "#fffce0", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((228, 255, 212), (96, 245, 108)), M4: ((255, 246, 184), (255, 198, 48))}
    elif vfx_id == "vfx_boss_s5_ouroboros_drill_fang":
        ramps = {
            M1: make_6tone_ramp("#171e30", "#2a3859", "#455c8c", "#6c87bf", "#9cb6eb", "#d2e2ff"),
            M2: steel,
            M3: make_6tone_ramp("#26beff", "#72e2ff", "#c4f6ff", "#f0fdff", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#8e3cff", "#c280ff", "#e6c4ff", "#f9f0ff", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((224, 252, 255), (56, 204, 255)), M4: ((242, 224, 255), (168, 86, 255))}
    elif vfx_id == "vfx_boss_s6_malakor_blood_crescent":
        ramps = {
            M1: obsidian,
            M2: make_6tone_ramp("#5c0d1f", "#9e1732", "#d92946", "#ff5266", "#ff969e", "#ffd6d9"),
            M3: make_6tone_ramp("#d41a38", "#ff4252", "#ff8e58", "#ffe088", "#fffbe0", "#ffffff"),
            M4: gold,
        }
        emi_mats = {M3: ((255, 244, 198), (255, 58, 72))}
        outline = (22, 6, 14)
    elif vfx_id == "vfx_boss_s7_vulcan_magma_meteor":
        ramps = {
            M1: make_6tone_ramp("#1a141c", "#302533", "#4c3c4f", "#705b73", "#9b859e", "#cab8cc"),
            M2: make_6tone_ramp("#662312", "#a83c18", "#e36020", "#ff9438", "#ffc96e", "#fff0ba"),
            M3: make_6tone_ramp("#d92a0e", "#ff5e18", "#ffa62b", "#ffe872", "#fffce0", "#ffffff"),
            M4: gold,
        }
        emi_mats = {M3: ((255, 246, 186), (255, 102, 24))}
    elif vfx_id == "vfx_boss_s8_chrono_gear_lance":
        ramps = {
            M1: gold,
            M2: steel,
            M3: make_6tone_ramp("#2ec8ff", "#7ee8ff", "#ccf8ff", "#f2feff", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#e64c14", "#ff8828", "#ffd258", "#fff5b8", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((226, 252, 255), (66, 214, 255)), M4: ((255, 244, 188), (255, 126, 36))}
    elif vfx_id == "vfx_boss_s9_sylvanus_thorn_lotus":
        ramps = {
            M1: make_6tone_ramp("#123d22", "#206938", "#349e52", "#58d474", "#98f5a6", "#d8ffde"),
            M2: make_6tone_ramp("#6e1a4a", "#b02a72", "#e8489c", "#ff84c6", "#ffc4e4", "#ffeaf5"),
            M3: make_6tone_ramp("#ff52aa", "#ff98ce", "#ffd8ee", "#fff5fa", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#4cf278", "#98ffae", "#d8ffe0", "#f5fff7", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((255, 224, 244), (255, 88, 178)), M4: ((226, 255, 232), (82, 245, 128))}
    elif vfx_id == "vfx_boss_s10_leviathan_storm_trident":
        ramps = {
            M1: make_6tone_ramp("#0d2247", "#183e7a", "#2864b8", "#4692eb", "#82c2ff", "#c7e6ff"),
            M2: make_6tone_ramp("#664718", "#9e7026", "#d49c3d", "#f5ca64", "#ffedad", "#ffffff"),
            M3: make_6tone_ramp("#36e4ff", "#88f4ff", "#d4fcff", "#f5ffff", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#e0b822", "#ffe454", "#fff6a2", "#fffde0", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((226, 254, 255), (66, 232, 255)), M4: ((255, 248, 198), (255, 214, 68))}
    elif vfx_id == "vfx_boss_s11_solaris_eclipse_corona":
        ramps = {
            M1: obsidian,
            M2: gold,
            M3: make_6tone_ramp("#e68c14", "#ffc230", "#ffea7c", "#fffcd6", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#48c6ff", "#94e2ff", "#d8f6ff", "#f5fdff", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((255, 248, 194), (255, 184, 42)), M4: ((226, 250, 255), (84, 202, 255))}
    elif vfx_id == "vfx_boss_s12_aetherion_cosmic_comet":
        ramps = {
            M1: make_6tone_ramp("#18133d", "#2c226b", "#4839a3", "#705ed6", "#a292ff", "#d9d1ff"),
            M2: gold,
            M3: make_6tone_ramp("#42dcff", "#92f0ff", "#d8fcff", "#f6ffff", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#c846ff", "#e690ff", "#f8d0ff", "#fef2ff", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((226, 254, 255), (76, 224, 255)), M4: ((248, 224, 255), (198, 82, 255))}
    elif vfx_id == "vfx_boss_e1_hanami_sakura_petal":
        ramps = {
            M1: make_6tone_ramp("#7a2852", "#b8407a", "#eb68a6", "#ff9ecc", "#ffd4ea", "#fff2f8"),
            M2: make_6tone_ramp("#1c5e4c", "#2d9476", "#4ec7a0", "#8af2cd", "#c8ffea", "#effff9"),
            M3: make_6tone_ramp("#ff64b4", "#ffa2d2", "#ffd8ec", "#fff5fa", "#ffffff", "#ffffff"),
            M4: gold,
        }
        emi_mats = {M3: ((255, 232, 246), (255, 118, 192))}
    elif vfx_id == "vfx_boss_e2_pierrot_crimson_card":
        ramps = {
            M1: make_6tone_ramp("#6b6375", "#9c92a6", "#ccc4d6", "#ece8f2", "#faf8fc", "#ffffff"),
            M2: make_6tone_ramp("#5e0e22", "#9e1836", "#d9264c", "#ff5272", "#ff96a8", "#ffd6de"),
            M3: make_6tone_ramp("#e6244c", "#ff587a", "#ffa6b8", "#ffe0e6", "#ffffff", "#ffffff"),
            M4: gold,
        }
        emi_mats = {M3: ((255, 226, 234), (255, 62, 102))}
    elif vfx_id == "vfx_boss_e3_tempest_sky_cannonball":
        ramps = {
            M1: make_6tone_ramp("#161b26", "#283142", "#414f69", "#657899", "#94a8c9", "#cad7eb"),
            M2: gold,
            M3: make_6tone_ramp("#e64814", "#ff8424", "#ffd252", "#fff5b8", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#38d6ff", "#88eeff", "#d4fcff", "#f5ffff", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((255, 244, 186), (255, 118, 34)), M4: ((226, 254, 255), (72, 220, 255))}
    elif vfx_id == "vfx_boss_e4_sphinx_ankh_sandblade":
        ramps = {
            M1: make_6tone_ramp("#6e4814", "#ad7420", "#e3a638", "#ffd466", "#fff0ad", "#fffbe0"),
            M2: make_6tone_ramp("#122c5c", "#1e4894", "#306dcf", "#5498f2", "#8ec4ff", "#cfe6ff"),
            M3: make_6tone_ramp("#3ce6d6", "#88ffef", "#d6fff9", "#f5fffe", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#e69214", "#ffc838", "#ffec84", "#fffcd4", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((224, 255, 250), (72, 238, 220)), M4: ((255, 246, 192), (255, 188, 44))}
    elif vfx_id == "vfx_boss_e5_seraphina_prism_lance":
        ramps = {
            M1: make_6tone_ramp("#6e185a", "#ad288c", "#e348b8", "#ff86dc", "#ffc4f0", "#ffebfa"),
            M2: gold,
            M3: make_6tone_ramp("#26d8ff", "#80f0ff", "#ccfcff", "#f5ffff", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#ff66c8", "#ffad68", "#fff088", "#a8ffda", "#d8f8ff", "#ffffff"),
        }
        emi_mats = {M3: ((224, 254, 255), (68, 228, 255)), M4: ((255, 242, 252), (255, 134, 222))}
    elif vfx_id == "vfx_boss_e6_samhain_jack_lantern":
        ramps = {
            M1: make_6tone_ramp("#6e2a0c", "#b04814", "#e87220", "#ffa442", "#ffd282", "#fff0c4"),
            M2: obsidian,
            M3: make_6tone_ramp("#18cc62", "#52ff90", "#a8ffc6", "#e6ffee", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#e66412", "#ffa226", "#ffe068", "#fffad4", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((220, 255, 230), (62, 248, 128)), M4: ((255, 244, 184), (255, 142, 30))}
    else:  # vfx_boss_e7_omega_phase_xblade
        ramps = {
            M1: make_6tone_ramp("#141826", "#252d45", "#3f4b70", "#6172a3", "#8fa2d4", "#c5d2f5"),
            M2: gold,
            M3: make_6tone_ramp("#24d8ff", "#7eeeff", "#ccfaff", "#f4ffff", "#ffffff", "#ffffff"),
            M4: make_6tone_ramp("#de1c54", "#ff4c7e", "#ff9cb6", "#ffdce5", "#ffffff", "#ffffff"),
        }
        emi_mats = {M3: ((224, 254, 255), (62, 228, 255)), M4: ((255, 224, 234), (255, 56, 112))}

    half = fw * 0.5
    for r_idx, (_dk, _dl, yaw_deg) in enumerate(TURNAROUND_DIRS):
        for c_idx in range(6):
            ph = c_idx / 6.0 * math.tau
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=8.5, foot_row_from_bottom=half - 1.0)
            buf.set_camera_yaw(yaw_deg)
            pulse = 1.0 + 0.06 * math.sin(ph)
            R_spin_z = rot_z(math.degrees(ph))
            R_spin_y = rot_y(math.degrees(ph))

            if vfx_id == "vfx_boss_s1_royal_gel_prism":
                # Faceted Emerald Royal Gel Crystal + Mini Golden Crown Ring + Orbiting Droplets!
                buf.add_faceted_prism((0.0, 0.0, -9.0), (0.0, 0.0, 12.5), 4.8 * pulse, 0.5, 6, M1, 10)
                buf.add_faceted_prism((0.0, 0.0, -4.0), (0.0, 0.0, 14.5), 2.5, 0.35, 6, M3, 11)
                _add_ring3d(buf, (0.0, 0.0, -2.5), 7.2, 1.15, 6, M2, 12, R_spin_z)
                for di in range(3):
                    da = ph + di * math.tau / 3.0
                    buf.add_faceted_icosphere((math.cos(da) * 8.5, math.sin(da) * 8.5, -5.0 - di * 1.8), (1.8, 1.8, 2.2), M4, 14 + di, detail=0)

            elif vfx_id == "vfx_boss_s2_astral_eye_ray":
                # Violet Astral Iris Core + Brass Astrolabe Ring + Blazing Cyan Eye-Laser Spear!
                buf.add_faceted_icosphere((0.0, 0.0, 0.0), (5.2, 5.2, 5.2), M2, 10, detail=1, jitter=0.0)
                buf.add_faceted_prism((0.0, 0.0, -11.5), (0.0, 0.0, 14.5), 2.2, 0.4, 5, M4, 11)
                buf.add_chiseled_blade((0.0, -4.2, 2.0), (0.0, 4.2, 2.0), 2.2, 2.8, M3, 12, side_hint=(1.0, 0.0, 0.0))
                _add_ring3d(buf, (0.0, 0.0, 0.0), 9.2, 1.1, 10, M1, 13, rot_x(25.0) @ R_spin_z)

            elif vfx_id == "vfx_boss_s3_crypt_soul_scythe":
                # Spinning Gothic Bone & Bronze Reaper Scythe Crescent tilted 38 deg so full crescent reads clearly!
                R_sc = rot_x(38.0) @ rot_y(math.degrees(ph))
                def sp_s3(x, y, z):
                    v = R_sc @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))
                buf.add_faceted_prism(sp_s3(-13.0, -2.0, -8.0), sp_s3(13.0, 2.0, 6.0), 1.6, 1.6, 5, M4, 10)
                buf.add_faceted_icosphere(sp_s3(13.0, 2.0, 6.0), (3.4, 3.4, 3.4), M2, 11, detail=0)
                buf.add_chiseled_blade(sp_s3(13.0, 2.0, 6.0), sp_s3(2.0, 3.0, 19.0), 5.0, 1.6, M1, 12, side_hint=(0.0, 1.0, 0.0))
                buf.add_chiseled_blade(sp_s3(2.0, 3.0, 19.0), sp_s3(-15.5, 1.0, 11.5), 4.6, 1.4, M3, 13, side_hint=(0.0, 1.0, 0.0))
                buf.add_chiseled_blade(sp_s3(-13.0, -2.0, -8.0), sp_s3(-1.0, -3.0, -18.5), 3.8, 1.3, M3, 14, side_hint=(0.0, 1.0, 0.0))

            elif vfx_id == "vfx_boss_s4_vespera_honey_stinger":
                # Barbed Obsidian-Gold Crystal Stinger Dart dripping Emerald Venom!
                buf.add_faceted_prism((0.0, 0.0, -11.0), (0.0, 0.0, 14.5), 4.4, 0.35, 6, M2, 10)
                buf.add_faceted_prism((0.0, 0.0, -6.5), (0.0, 0.0, 3.5), 4.9, 3.2, 6, M1, 11)
                for sw in (-1.0, 1.0):
                    buf.add_chiseled_blade((sw * 2.4, 0.0, -2.0), (sw * 8.2, 0.0, -10.5), 2.4, 1.1, M4, 12, side_hint=(0.0, 1.0, 0.0))
                for di in range(3):
                    da = ph + di * 2.1
                    buf.add_faceted_icosphere((math.cos(da) * 4.5, math.sin(da) * 4.5, -5.0 - di * 3.2), (1.7, 1.7, 2.1), M3, 15 + di, detail=0)

            elif vfx_id == "vfx_boss_s5_ouroboros_drill_fang":
                # Spinning Helical Basalt & Cyan Crystal Auger Drill-Fang!
                buf.add_faceted_prism((0.0, 0.0, -14.0), (0.0, 0.0, 19.5), 7.8, 0.5, 6, M1, 10)
                for ti in range(4):
                    z0 = -10.0 + ti * 6.5
                    r_fl = 8.4 - ti * 1.7
                    _add_ring3d(buf, (0.0, 0.0, z0), r_fl, 1.35, 6, M3 if ti % 2 == 0 else M2, 12 + ti, rot_x(18.0) @ rot_z(math.degrees(ph) + ti * 35.0))
                buf.add_faceted_icosphere((0.0, 0.0, -14.5), (4.5 * pulse, 4.5 * pulse, 4.5), M4, 18, detail=0)

            elif vfx_id == "vfx_boss_s6_malakor_blood_crescent":
                # Jagged Obsidian-Framed Crimson Bloodmoon Cleaver Crescent with Golden Fang Teeth!
                R_mc = rot_z(16.0 + math.sin(ph) * 4.0)
                n_seg = 7
                pts_m, pts_f = [], []
                for si in range(n_seg + 1):
                    u = (si / n_seg) * 2.0 - 1.0
                    vy = u * 19.5 * pulse
                    vz = 12.5 * (1.0 - 0.90 * u * u)
                    tw = max(0.18, 1.0 - 0.80 * u * u)
                    vm = R_mc @ np.array([0.0, vy, vz - 3.2 * tw], dtype=np.float32)
                    vf = R_mc @ np.array([0.0, vy, vz + 2.6 * tw], dtype=np.float32)
                    pts_m.append((float(vm[0]), float(vm[1]), float(vm[2])))
                    pts_f.append((float(vf[0]), float(vf[1]), float(vf[2])))
                for si in range(n_seg):
                    um = abs(((si + 0.5) / n_seg) * 2.0 - 1.0)
                    tp = max(0.24, 1.0 - 0.76 * um * um)
                    buf.add_chiseled_blade(pts_m[si], pts_m[si + 1], 5.6 * tp, 2.1 * tp, M1 if si in (0, 6) else M2, 10, side_hint=(0.0, 0.0, 1.0))
                    buf.add_faceted_prism(pts_f[si], pts_f[si + 1], 1.85 * tp, 1.85 * tp, 5, M3, 11)
                for gi in (-1, 0, 1):
                    vg = R_mc @ np.array([0.0, gi * 7.5, 4.0 - abs(gi) * 3.5], dtype=np.float32)
                    vt = R_mc @ np.array([0.0, gi * 9.5, -5.0 - abs(gi) * 2.5], dtype=np.float32)
                    buf.add_chiseled_blade((float(vg[0]), float(vg[1]), float(vg[2])), (float(vt[0]), float(vt[1]), float(vt[2])), 2.1, 1.2, M4, 14 + gi, side_hint=(1.0, 0.0, 0.0))

            elif vfx_id == "vfx_boss_s7_vulcan_magma_meteor":
                # Cracked Basalt Molten Boulder + Blazing Magma Fissure Bands + Ember Trail!
                R_mb = rot_x(math.degrees(ph)) @ rot_y(math.degrees(ph) * 0.7)
                buf.add_faceted_icosphere((0.0, 0.0, 1.5), (7.8 * pulse, 7.6 * pulse, 7.8 * pulse), M1, 10, detail=1, jitter=0.14, seed=77, local_rot=R_mb)
                buf.add_faceted_icosphere((0.0, 0.0, 1.5), (8.6, 3.6, 8.6), M3, 11, detail=0, jitter=0.04, local_rot=R_mb)
                buf.add_faceted_icosphere((0.0, 0.0, 1.5), (3.6, 8.6, 8.6), M2, 12, detail=0, jitter=0.04, local_rot=R_mb)
                for ei in range(4):
                    ea = ph + ei * math.pi * 0.5
                    buf.add_faceted_icosphere((math.cos(ea) * 6.4, math.sin(ea) * 6.4, -7.2 - (ei % 2) * 3.2), (2.4, 2.4, 2.8), M3, 15 + ei, detail=0)

            elif vfx_id == "vfx_boss_s8_chrono_gear_lance":
                # Golden Clockwork Gear Chakram + Twin Cryo-Cyan & Solar-Amber Clock-Hand Spears!
                _add_ring3d(buf, (0.0, 0.0, -2.0), 11.5, 1.85, 12, M1, 10, R_spin_z)
                for gi in range(8):
                    ga = ph + gi * math.tau / 8.0
                    p0 = (math.cos(ga) * 11.0, math.sin(ga) * 11.0, -2.0)
                    p1 = (math.cos(ga) * 15.2, math.sin(ga) * 15.2, -2.0)
                    buf.add_faceted_prism(p0, p1, 1.7, 1.3, 4, M1, 11)
                buf.add_faceted_prism((0.0, 0.0, -14.0), (0.0, 0.0, 19.5), 2.8, 0.4, 4, M3, 12)
                buf.add_chiseled_blade((0.0, -1.5, -6.0), (0.0, 11.5, 6.0), 2.6, 1.2, M4, 13, side_hint=(1.0, 0.0, 0.0))
                buf.add_faceted_icosphere((0.0, 0.0, -2.0), (3.8, 3.8, 3.8), M2, 14, detail=0)

            elif vfx_id == "vfx_boss_s9_sylvanus_thorn_lotus":
                # Spinning 6-Petal Magenta Razor Lotus Sawblade tilted 42 deg + Emerald Briar Vine Ring!
                R_lt = rot_x(42.0) @ rot_y(math.degrees(ph))
                def lt_p(x, y, z):
                    v = R_lt @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))
                buf.add_faceted_icosphere((0.0, 0.0, 0.0), (4.4, 4.4, 4.4), M4, 10, detail=0)
                for pi in range(6):
                    pa = pi * math.tau / 6.0
                    p0 = lt_p(math.cos(pa) * 3.2, 0.0, math.sin(pa) * 3.2)
                    p1 = lt_p(math.cos(pa + 0.22) * 13.4, 0.0, math.sin(pa + 0.22) * 13.4)
                    buf.add_chiseled_blade(p0, p1, 3.8, 1.5, M2 if pi % 2 == 0 else M3, 11 + pi, side_hint=(0.0, 0.0, 1.0))
                _add_ring3d(buf, (0.0, 0.0, 0.0), 8.2, 1.25, 8, M1, 18, rot_x(-48.0))

            elif vfx_id == "vfx_boss_s10_leviathan_storm_trident":
                # 3-Pronged Atlantean Bronze & Tidal Sapphire Trident Bolt rolled 44 deg so all 3 prongs shine!
                R_tr = rot_z(44.0 + math.sin(ph) * 8.0)
                def tr_p(x, y, z):
                    v = R_tr @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))
                buf.add_faceted_prism(tr_p(0.0, 0.0, -17.0), tr_p(0.0, 0.0, 5.0), 1.9, 2.3, 6, M2, 10)
                buf.add_obb(tr_p(0.0, 0.0, 5.5), (12.5, 2.4, 2.4), M2, 11, R_tr)
                buf.add_chiseled_blade(tr_p(0.0, 0.0, 5.5), tr_p(0.0, 0.0, 21.5), 3.6, 1.6, M3, 12, side_hint=(0.0, 1.0, 0.0))
                for sx in (-1.0, 1.0):
                    buf.add_chiseled_blade(tr_p(sx * 9.2, 0.0, 5.5), tr_p(sx * 10.6, 0.0, 18.0), 3.0, 1.4, M1, 13, side_hint=(0.0, 1.0, 0.0))
                    buf.add_faceted_prism(tr_p(sx * 5.2, math.sin(ph + sx) * 2.5, -2.0), tr_p(sx * 12.0, -math.sin(ph) * 2.5, -13.5), 1.5, 0.4, 4, M4, 14)

            elif vfx_id == "vfx_boss_s11_solaris_eclipse_corona":
                # Half-Obsidian Black-Sun Disc encircled by Tilted Spinning 8-Ray Golden Solar & Cyan Lunar Corona!
                R_ec = rot_x(38.0) @ rot_y(math.degrees(ph))
                def ec_p(x, y, z):
                    v = R_ec @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))
                buf.add_faceted_icosphere((0.0, 0.0, 0.0), (7.0, 7.0, 4.8), M1, 10, detail=1, jitter=0.0, local_rot=R_ec)
                _add_ring3d(buf, (0.0, 0.0, 0.0), 11.2, 1.7, 12, M3, 11, rot_x(-52.0))
                for ri in range(8):
                    ra = ri * math.tau / 8.0
                    p0 = ec_p(math.cos(ra) * 10.6, 0.0, math.sin(ra) * 10.6)
                    p1 = ec_p(math.cos(ra) * 18.5, 0.0, math.sin(ra) * 18.5)
                    buf.add_chiseled_blade(p0, p1, 2.7, 1.3, M2 if ri % 2 == 0 else M4, 13 + ri, side_hint=(0.0, 0.0, 1.0))

            elif vfx_id == "vfx_boss_s12_aetherion_cosmic_comet":
                # Grand Celestial Diamond-Cyan Star-Greatsword Comet with Golden Zodiac Ring & Nebula Tail!
                buf.add_chiseled_blade((0.0, 0.0, -10.0), (0.0, 0.0, 21.5), 5.2, 2.0, M3, 10, side_hint=(1.0, 0.0, 0.0), mid_t=0.45, flare_mid=1.25)
                buf.add_obb((0.0, 0.0, -7.0), (11.0, 2.2, 2.6), M2, 11, R_spin_z)
                _add_ring3d(buf, (0.0, 0.0, -3.0), 11.5, 1.25, 10, M2, 12, R_spin_z)
                for si in range(3):
                    sa = ph + si * math.tau / 3.0
                    buf.add_faceted_prism((math.cos(sa) * 4.5, math.sin(sa) * 4.5, -5.0), (math.cos(sa + 0.8) * 6.5, math.sin(sa + 0.8) * 6.5, -18.5), 2.1, 0.4, 5, M4 if si % 2 == 0 else M1, 14 + si)

            elif vfx_id == "vfx_boss_e1_hanami_sakura_petal":
                # Swirling 5-Petal Sakura Blossom Blade tilted 42 deg with Golden Stamen & Jade Wind-Ribbon!
                R_sk = rot_x(42.0) @ rot_y(math.degrees(ph))
                def sk_p(x, y, z):
                    v = R_sk @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))
                buf.add_faceted_icosphere((0.0, 0.0, 0.0), (3.4, 3.4, 3.4), M4, 10, detail=0)
                for pi in range(5):
                    pa = pi * math.tau / 5.0
                    p0 = sk_p(math.cos(pa) * 2.4, 0.0, math.sin(pa) * 2.4)
                    p1 = sk_p(math.cos(pa) * 12.8, 0.0, math.sin(pa) * 12.8)
                    buf.add_chiseled_blade(p0, p1, 4.4, 1.3, M1 if pi % 2 == 0 else M3, 11 + pi, side_hint=(0.0, 0.0, 1.0), mid_t=0.58, flare_mid=1.35)
                for wi in range(2):
                    wa = ph + wi * math.pi
                    buf.add_faceted_prism((math.cos(wa) * 5.0, math.sin(wa) * 4.5, -3.5), (math.cos(wa + 1.0) * 7.8, math.sin(wa + 1.0) * 5.2, -12.5), 1.6, 0.4, 4, M2, 18 + wi)

            elif vfx_id == "vfx_boss_e2_pierrot_crimson_card":
                # Spinning Oversized Porcelain & Crimson-Gold Tarot Playing Card tilted 54 deg so full face & diamond pop!
                R_cd = rot_x(54.0) @ rot_y(math.degrees(ph) * 2.0)
                buf.add_obb((0.0, 0.0, 0.0), (7.2, 1.1, 10.6), M1, 10, R_cd)
                buf.add_obb((0.0, 0.0, 0.0), (7.8, 0.75, 11.2), M4, 11, R_cd)
                buf.add_faceted_icosphere((0.0, 0.0, 0.0), (3.8, 2.2, 5.2), M3, 12, detail=0, local_rot=R_cd)
                for sx in (-1.0, 1.0):
                    v_c = R_cd @ np.array([sx * 4.4, 0.0, sx * 7.2], dtype=np.float32)
                    buf.add_faceted_icosphere((float(v_c[0]), float(v_c[1]), float(v_c[2])), (1.7, 1.7, 1.7), M2, 13, detail=0)

            elif vfx_id == "vfx_boss_e3_tempest_sky_cannonball":
                # Spiked Iron Sky-Pirate Naval Bomb-Shell with Brass Bands, Blazing Fuse & Cyan Wind Wake!
                R_cb = rot_x(math.degrees(ph))
                buf.add_faceted_icosphere((0.0, 0.0, 1.5), (7.6, 7.6, 7.6), M1, 10, detail=1, jitter=0.04, local_rot=R_cb)
                _add_ring3d(buf, (0.0, 0.0, 1.5), 7.9, 1.1, 10, M2, 11, R_cb)
                for si in range(4):
                    sa = si * math.pi * 0.5 + ph
                    p0 = (math.cos(sa) * 6.5, math.sin(sa) * 6.5, 1.5)
                    p1 = (math.cos(sa) * 10.5, math.sin(sa) * 10.5, 1.5)
                    buf.add_faceted_prism(p0, p1, 1.5, 0.35, 4, M2, 12)
                # Burning Fuse Spark on top-back + Cyan Turbine Stream!
                buf.add_faceted_icosphere((0.0, 5.5, -6.5), (3.4 * pulse, 3.4 * pulse, 3.4), M3, 15, detail=0)
                buf.add_faceted_prism((0.0, 0.0, -5.0), (0.0, 0.0, -13.5), 4.2, 0.6, 6, M4, 16)

            elif vfx_id == "vfx_boss_e4_sphinx_ankh_sandblade":
                # Golden Pharaoh Ankh-Crescent Sandblade tilted 44 deg inlaid with Lapis-Lazuli & Turquoise Jewel!
                R_ak = rot_x(44.0) @ rot_z(math.sin(ph) * 10.0)
                def ak_p(x, y, z):
                    v = R_ak @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))
                buf.add_chiseled_blade(ak_p(-16.5, 0.0, -4.0), ak_p(0.0, 0.0, 16.5), 5.2, 1.8, M1, 10, side_hint=(0.0, 0.0, 1.0))
                buf.add_chiseled_blade(ak_p(16.5, 0.0, -4.0), ak_p(0.0, 0.0, 16.5), 5.2, 1.8, M1, 10, side_hint=(0.0, 0.0, 1.0))
                _add_ring3d(buf, ak_p(0.0, 0.0, 5.5), 4.8, 1.4, 8, M4, 11, rot_x(-46.0))
                buf.add_obb(ak_p(0.0, 0.0, -2.0), (11.5, 1.9, 2.2), M2, 12, R_ak)
                buf.add_faceted_prism(ak_p(0.0, 0.0, -2.0), ak_p(0.0, 0.0, -15.5), 2.2, 1.2, 5, M2, 13)
                buf.add_faceted_icosphere(ak_p(0.0, 0.0, 5.5), (3.0, 2.6, 3.0), M3, 14, detail=0)

            elif vfx_id == "vfx_boss_e5_seraphina_prism_lance":
                # Graceful Iridescent Rainbow Butterfly-Hilt Star-Lance with Aurora Ribbon!
                buf.add_chiseled_blade((0.0, 0.0, -8.0), (0.0, 0.0, 22.0), 3.6, 1.5, M3, 10, side_hint=(1.0, 0.0, 0.0))
                # Twin Butterfly Wing Crossguards at Hilt!
                wf = math.sin(ph) * 2.2
                for sw in (-1.0, 1.0):
                    buf.add_chiseled_blade((sw * 2.0, 0.0, -5.0), (sw * 13.5, 5.5 + wf, -12.5), 4.6, 1.2, M1, 11, side_hint=(0.0, 1.0, 0.0))
                    buf.add_chiseled_blade((sw * 2.0, 0.0, -6.5), (sw * 10.0, -4.5 - wf * 0.6, -13.5), 3.4, 1.1, M4, 12, side_hint=(0.0, 1.0, 0.0))
                buf.add_faceted_icosphere((0.0, 0.0, -5.0), (3.2, 3.2, 3.2), M2, 13, detail=0)
                buf.add_faceted_prism((0.0, 0.0, -8.0), (0.0, 0.0, -18.5), 1.8, 0.4, 5, M4, 14)

            elif vfx_id == "vfx_boss_e6_samhain_jack_lantern":
                # Grinning Carved Jack-o'-Lantern Bomb swirling with Emerald Soulfire!
                R_jk = rot_y(math.sin(ph) * 14.0)
                buf.add_faceted_icosphere((0.0, 0.0, 0.0), (7.6 * pulse, 6.8 * pulse, 7.4 * pulse), M1, 10, detail=1, jitter=0.05, local_rot=R_jk)
                buf.add_faceted_prism((0.0, 6.0, 0.0), (1.5, 10.5, -1.5), 1.6, 0.8, 5, M2, 11)
                # Glowing Jack-o'-Lantern Triangular Eyes & Toothy Grin on Front!
                for se in (-1.0, 1.0):
                    buf.add_faceted_icosphere((se * 3.0, 1.8, 6.5), (1.7, 1.6, 1.2), M4, 12, detail=0)
                buf.add_obb((0.0, -2.0, 6.6), (4.8, 1.7, 1.2), M4, 13, R_jk)
                # 3 Spiraling Emerald-Green Soulfire Flames!
                for fi in range(3):
                    fa = ph + fi * math.tau / 3.0
                    p0 = (math.cos(fa) * 6.2, math.sin(fa) * 5.2, -1.0)
                    p1 = (math.cos(fa + 0.6) * 10.8, math.sin(fa + 0.6) * 8.5 + 2.5, -8.5)
                    buf.add_chiseled_blade(p0, p1, 2.6, 1.1, M3, 15 + fi, side_hint=(0.0, 1.0, 0.0))

            else:  # vfx_boss_e7_omega_phase_xblade
                # High-Tech Titanium X-Crossed Chrono-Cyan & Void-Crimson Twin Laser Phase-Blade tilted 44 deg!
                R_om = rot_x(44.0) @ rot_y(math.degrees(ph) * 2.0)
                def om_p(x, y, z):
                    v = R_om @ np.array([x, y, z], dtype=np.float32)
                    return (float(v[0]), float(v[1]), float(v[2]))
                buf.add_faceted_icosphere((0.0, 0.0, 0.0), (4.6, 3.8, 4.6), M1, 10, detail=0, local_rot=R_om)
                _add_ring3d(buf, (0.0, 0.0, 0.0), 6.6, 1.2, 8, M2, 11, rot_x(-46.0))
                buf.add_chiseled_blade(om_p(-16.0, 0.0, -16.0), om_p(16.0, 0.0, 16.0), 3.4, 1.4, M3, 12, side_hint=(0.0, 0.0, 1.0))
                buf.add_chiseled_blade(om_p(-16.0, 0.0, 16.0), om_p(16.0, 0.0, -16.0), 3.4, 1.4, M4, 13, side_hint=(0.0, 0.0, 1.0))

            a, n, e = shade_ortho_buffer(
                buf, ramps,
                emissive_mats=emi_mats,
                spec_mat_ids=spec_mats,
                outline_ink=outline,
            )
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    alb_s.save(OUT_DIR / f"{vfx_id}_albedo.png")
    nrm_s.save(OUT_DIR / f"{vfx_id}_normal.png")
    emi_s.save(OUT_DIR / f"{vfx_id}_emissive.png")
    n_clip, msg = _verify_margins(vfx_id, alb_s, fw, fh)
    return vfx_id, n_clip, msg


def _bake_all_19_sigils() -> None:
    """Bake 19 distinct 64x64 crisp pixel-art arena ground telegraph sigils (zero shared hazard runes!)."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    S = 64
    cx = cy = 31.5

    def _dist_seg(px: float, py: float, ax: float, ay: float, bx: float, by: float) -> float:
        vx, vy = bx - ax, by - ay
        l2 = vx * vx + vy * vy
        if l2 < 1e-6:
            return math.hypot(px - ax, py - ay)
        t = max(0.0, min(1.0, ((px - ax) * vx + (py - ay) * vy) / l2))
        return math.hypot(px - (ax + t * vx), py - (ay + t * vy))

    # Per-boss (sigil_key, primary_hex, secondary_hex, motif_type)
    sigil_specs = [
        ("sigil_s1", "#48e690", "#ffd858", "crown_hex"),
        ("sigil_s2", "#b468ff", "#5ce4ff", "astrolabe_eye"),
        ("sigil_s3", "#52e8ff", "#e8b85a", "bell_cross"),
        ("sigil_s4", "#94ff78", "#ffd44a", "honeycomb"),
        ("sigil_s5", "#48ccff", "#b270ff", "ouroboros_drill"),
        ("sigil_s6", "#ff3850", "#ffd066", "bloodmoon_eclipse"),
        ("sigil_s7", "#ff6a22", "#ffd858", "forge_grate"),
        ("sigil_s8", "#54d8ff", "#ff6a2e", "clock_dial"),
        ("sigil_s9", "#5eff88", "#ff6ec2", "lotus_vine"),
        ("sigil_s10", "#3ae4ff", "#ffe258", "trident_compass"),
        ("sigil_s11", "#ffbe38", "#64d2ff", "black_sun"),
        ("sigil_s12", "#5ce8ff", "#d45cff", "zodiac_12"),
        ("sigil_e1", "#ff88c6", "#88ffda", "sakura_5"),
        ("sigil_e2", "#ff3b66", "#ffd05c", "harlequin_diamond"),
        ("sigil_e3", "#54dbff", "#ff9436", "pirate_crosshair"),
        ("sigil_e4", "#ffc642", "#4ef2e4", "pharaoh_eye"),
        ("sigil_e5", "#ff6ed4", "#54ecff", "prism_8star"),
        ("sigil_e6", "#4cff88", "#ff8828", "jack_pentagram"),
        ("sigil_e7", "#38e4ff", "#ff3b72", "cyber_omega"),
    ]

    def hex_rgb(h: str) -> tuple[int, int, int]:
        h = h.lstrip("#")
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

    for skey, h1, h2, motif in sigil_specs:
        c1 = hex_rgb(h1)
        c2 = hex_rgb(h2)
        c_hi = (255, 252, 244)
        ink = (max(8, c1[0] // 5), max(8, c1[1] // 5), max(12, c1[2] // 5))
        arr = np.zeros((S, S, 4), dtype=np.uint8)
        mask_p = np.zeros((S, S), dtype=np.uint8)  # 0=empty, 1=primary, 2=secondary, 3=bright core

        # Precompute polygon/line segments for this motif
        segs_p1: list[tuple[float, float, float, float]] = []
        segs_p2: list[tuple[float, float, float, float]] = []

        def poly_segs(n_sides: int, rad: float, rot0: float = 0.0) -> list[tuple[float, float, float, float]]:
            pts = [(cx + math.cos(rot0 + i * math.tau / n_sides) * rad, cy + math.sin(rot0 + i * math.tau / n_sides) * rad) for i in range(n_sides)]
            return [(pts[i][0], pts[i][1], pts[(i + 1) % n_sides][0], pts[(i + 1) % n_sides][1]) for i in range(n_sides)]

        def star_segs(n_pts: int, rad: float, step: int, rot0: float = 0.0) -> list[tuple[float, float, float, float]]:
            pts = [(cx + math.cos(rot0 + i * math.tau / n_pts) * rad, cy + math.sin(rot0 + i * math.tau / n_pts) * rad) for i in range(n_pts)]
            return [(pts[i][0], pts[i][1], pts[(i + step) % n_pts][0], pts[(i + step) % n_pts][1]) for i in range(n_pts)]

        if motif == "crown_hex":
            segs_p1 += poly_segs(6, 26.0, 0.0)
            segs_p2 += [(cx - 10, cy + 7, cx + 10, cy + 7), (cx - 10, cy + 7, cx - 12, cy - 6), (cx - 12, cy - 6, cx - 5, cy), (cx - 5, cy, cx, cy - 11), (cx, cy - 11, cx + 5, cy), (cx + 5, cy, cx + 12, cy - 6), (cx + 12, cy - 6, cx + 10, cy + 7)]
        elif motif == "astrolabe_eye":
            segs_p1 += poly_segs(12, 26.0, 0.0)
            segs_p2 += [(cx - 18, cy, cx, cy - 10), (cx, cy - 10, cx + 18, cy), (cx + 18, cy, cx, cy + 10), (cx, cy + 10, cx - 18, cy), (cx, cy - 9, cx, cy + 9)]
        elif motif == "bell_cross":
            segs_p1 += poly_segs(8, 26.0, 0.39)
            segs_p2 += [(cx, cy - 22, cx, cy + 22), (cx - 18, cy - 4, cx + 18, cy - 4), (cx - 11, cy + 12, cx + 11, cy + 12)]
        elif motif == "honeycomb":
            segs_p1 += poly_segs(6, 26.0, 0.52) + poly_segs(6, 13.0, 0.52)
            for i in range(6):
                a = 0.52 + i * math.tau / 6.0
                segs_p2.append((cx + math.cos(a) * 13.0, cy + math.sin(a) * 13.0, cx + math.cos(a) * 26.0, cy + math.sin(a) * 26.0))
        elif motif == "ouroboros_drill":
            segs_p1 += poly_segs(9, 25.0, 0.0)
            for i in range(6):
                a = i * math.tau / 6.0
                segs_p2.append((cx + math.cos(a) * 5.0, cy + math.sin(a) * 5.0, cx + math.cos(a + 0.7) * 21.0, cy + math.sin(a + 0.7) * 21.0))
        elif motif == "bloodmoon_eclipse":
            segs_p1 += star_segs(6, 25.0, 2, -math.pi * 0.5)
            segs_p2 += poly_segs(4, 14.0, 0.78)
        elif motif == "forge_grate":
            segs_p1 += poly_segs(4, 26.0, 0.78) + poly_segs(4, 26.0, 0.0)
            for g in (-10, 0, 10):
                segs_p2 += [(cx + g, cy - 16, cx + g, cy + 16), (cx - 16, cy + g, cx + 16, cy + g)]
        elif motif == "clock_dial":
            segs_p1 += poly_segs(12, 26.0, 0.0)
            for i in range(12):
                a = i * math.tau / 12.0
                r0 = 19.0 if i % 3 == 0 else 22.0
                segs_p2.append((cx + math.cos(a) * r0, cy + math.sin(a) * r0, cx + math.cos(a) * 25.5, cy + math.sin(a) * 25.5))
            segs_p2 += [(cx, cy, cx, cy - 15), (cx, cy, cx + 11, cy + 7)]
        elif motif == "lotus_vine":
            segs_p1 += star_segs(6, 25.0, 2, 0.0)
            segs_p2 += poly_segs(6, 15.0, 0.52)
        elif motif == "trident_compass":
            segs_p1 += poly_segs(8, 26.0, 0.0)
            segs_p2 += [(cx, cy + 20, cx, cy - 20), (cx - 12, cy - 4, cx + 12, cy - 4), (cx - 12, cy - 4, cx - 12, cy - 16), (cx + 12, cy - 4, cx + 12, cy - 16)]
        elif motif == "black_sun":
            segs_p1 += poly_segs(10, 25.0, 0.0)
            for i in range(12):
                a = i * math.tau / 12.0
                segs_p2.append((cx + math.cos(a) * 11.0, cy + math.sin(a) * 11.0, cx + math.cos(a) * 25.0, cy + math.sin(a) * 25.0))
        elif motif == "zodiac_12":
            segs_p1 += star_segs(12, 26.0, 5, 0.0)
            segs_p2 += poly_segs(6, 13.0, 0.0)
        elif motif == "sakura_5":
            segs_p1 += star_segs(5, 25.0, 2, -math.pi * 0.5)
            segs_p2 += poly_segs(5, 13.0, -math.pi * 0.5 + 0.62)
        elif motif == "harlequin_diamond":
            segs_p1 += poly_segs(4, 27.0, 0.0) + poly_segs(4, 15.0, 0.0)
            segs_p2 += [(cx - 18, cy - 18, cx + 18, cy + 18), (cx - 18, cy + 18, cx + 18, cy - 18)]
        elif motif == "pirate_crosshair":
            segs_p1 += poly_segs(8, 26.0, 0.0)
            segs_p2 += [(cx - 26, cy, cx - 9, cy), (cx + 9, cy, cx + 26, cy), (cx, cy - 26, cx, cy - 9), (cx, cy + 9, cx, cy + 26)] + poly_segs(4, 9.0, 0.78)
        elif motif == "pharaoh_eye":
            segs_p1 += poly_segs(3, 26.0, -math.pi * 0.5) + poly_segs(3, 26.0, math.pi * 0.5)
            segs_p2 += [(cx - 12, cy - 2, cx, cy - 9), (cx, cy - 9, cx + 12, cy - 2), (cx + 12, cy - 2, cx, cy + 5), (cx, cy + 5, cx - 12, cy - 2), (cx, cy + 5, cx + 7, cy + 14)]
        elif motif == "prism_8star":
            segs_p1 += star_segs(8, 26.0, 3, 0.0)
            segs_p2 += poly_segs(8, 12.0, 0.39)
        elif motif == "jack_pentagram":
            segs_p1 += star_segs(5, 26.0, 2, -math.pi * 0.5)
            segs_p2 += [(cx - 9, cy - 4, cx - 3, cy - 4), (cx + 3, cy - 4, cx + 9, cy - 4), (cx - 10, cy + 6, cx - 5, cy + 10), (cx - 5, cy + 10, cx, cy + 6), (cx, cy + 6, cx + 5, cy + 10), (cx + 5, cy + 10, cx + 10, cy + 6)]
        else:  # cyber_omega
            segs_p1 += poly_segs(8, 26.0, 0.39) + [(cx - 20, cy - 20, cx + 20, cy + 20), (cx - 20, cy + 20, cx + 20, cy - 20)]
            segs_p2 += poly_segs(4, 16.0, 0.0)

        for y in range(S):
            for x in range(S):
                r = math.hypot(x - cx, y - cy)
                if 25.0 <= r <= 28.2:
                    mask_p[y, x] = 1
                elif 10.5 <= r <= 12.0 and motif in ("astrolabe_eye", "black_sun", "bloodmoon_eclipse", "ouroboros_drill"):
                    mask_p[y, x] = 2
                for ax, ay, bx, by in segs_p1:
                    if _dist_seg(x, y, ax, ay, bx, by) <= 1.25:
                        mask_p[y, x] = max(mask_p[y, x], 1)
                for ax, ay, bx, by in segs_p2:
                    if _dist_seg(x, y, ax, ay, bx, by) <= 1.25:
                        mask_p[y, x] = max(mask_p[y, x], 2)
                if r <= 2.8:
                    mask_p[y, x] = 3

        for y in range(S):
            for x in range(S):
                v = mask_p[y, x]
                if v == 1:
                    arr[y, x] = (*c1, 240)
                elif v == 2:
                    arr[y, x] = (*c2, 245)
                elif v == 3:
                    arr[y, x] = (*c_hi, 255)
                else:
                    # 1px dark outline around sigil lines for razor crisp pixel contrast on any ground!
                    adj = False
                    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < S and 0 <= nx < S and mask_p[ny, nx] > 0:
                            adj = True
                            break
                    if adj:
                        arr[y, x] = (*ink, 210)
                    elif math.hypot(x - cx, y - cy) < 25.0:
                        arr[y, x] = (*c1, 34)

        Image.fromarray(arr, "RGBA").save(OUT_DIR / f"{skey}.png")


def _render_overview_board() -> None:
    """Export composite visual QA board showing all 19 bespoke boss skill sprites + 19 ground sigils."""
    EXPORTS.mkdir(parents=True, exist_ok=True)
    cols = 4
    rows = (len(BOSS_SKILL_LIST) + cols - 1) // cols
    cw, ch = 390, 120
    board = Image.new("RGBA", (cols * cw + 24, rows * ch + 46), (26, 26, 40, 255))
    dr = ImageDraw.Draw(board)
    dr.text(
        (16, 12),
        "AETHERFALL: ALL 19 BESPOKE BOSS SKILL VFX (0 SHARED TEXTURES) — 3 ANIM FRAMES + NORMAL + EMISSIVE + GROUND SIGIL",
        fill=(235, 245, 255, 255),
    )
    for idx, (vfx_id, sigil, fw, title) in enumerate(BOSS_SKILL_LIST):
        r = idx // cols
        c = idx % cols
        x0 = 12 + c * cw
        y0 = 40 + r * ch
        dr.rectangle((x0, y0, x0 + cw - 8, y0 + ch - 8), fill=(36, 36, 54, 255), outline=(74, 80, 114, 255))
        dr.text((x0 + 8, y0 + 5), title, fill=(255, 238, 165, 255))

        alb = Image.open(OUT_DIR / f"{vfx_id}_albedo.png").convert("RGBA")
        emi = Image.open(OUT_DIR / f"{vfx_id}_emissive.png").convert("RGBA")
        sig = Image.open(OUT_DIR / f"{sigil}.png").convert("RGBA")

        # Show 3 angles/frames of projectile + emissive + ground sigil!
        previews = [
            alb.crop((0 * fw, 1 * fw, 1 * fw, 2 * fw)),      # 3/4 frame 0
            alb.crop((2 * fw, 2 * fw, 3 * fw, 3 * fw)),      # SIDE frame 2
            alb.crop((4 * fw, 0 * fw, 5 * fw, 1 * fw)),      # FRONT frame 4
            emi.crop((0 * fw, 1 * fw, 1 * fw, 2 * fw)),      # Emissive mask
            sig,                                              # 64x64 Ground Sigil
        ]
        for pi, pim in enumerate(previews):
            scaled = pim.resize((64, 64), Image.Resampling.NEAREST)
            px = x0 + 8 + pi * 72
            py = y0 + 28
            dr.rectangle((px - 1, py - 1, px + 65, py + 65), fill=(18, 18, 30, 255), outline=(56, 60, 88, 255))
            board.alpha_composite(scaled, (px, py))

    board.save(EXPORTS / "qa_boss_bespoke_skill_vfx_overview.png")


def bake_all_boss_skill_vfx() -> int:
    t0 = time.perf_counter()
    workers = min(len(BOSS_SKILL_LIST), max(2, min(8, os.cpu_count() or 4)))
    total_clipped = 0
    print(f"[SkillVFX] Baking {len(BOSS_SKILL_LIST)} bespoke 8-dir x 6-frame boss projectile sheets across {workers} workers...")
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        for _vid, n_clip, msg in ex.map(_bake_one_projectile, BOSS_SKILL_LIST):
            print(msg)
            total_clipped += n_clip
    _bake_all_19_sigils()
    _render_overview_board()
    dt = time.perf_counter() - t0
    print(f"[SkillVFX] Baked 19 bespoke projectile trios + 19 ground sigils + QA overview in {dt:.2f}s (total clipped = {total_clipped})!")
    return total_clipped


if __name__ == "__main__":
    sys.exit(1 if bake_all_boss_skill_vfx() > 0 else 0)
