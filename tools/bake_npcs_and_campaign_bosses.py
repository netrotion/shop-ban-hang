"""
24-View Multi-Pitch (8 Yaw x 3 Pitch) Procedural 3D-to-Pixel Baker for:
  - All 6 Sanctuary NPCs (12x24 of 64x64 -> assets/npcs/npc_*_{albedo,normal,emissive}.png)
  - All 11 New Story Bosses (#S1..#S5, #S7..#S12) & 7 Event Bosses (#E1..#E7)
    (12x24 of 96x96 / 112x112 / 128x128 -> assets/creatures/boss_*_{albedo,normal,emissive}.png)
  - 3 Composite Visual QA Turnaround Boards in exports/

Uses multi-core ProcessPoolExecutor + automated per-cell zero-clipping margin assertions.
"""

from __future__ import annotations

import concurrent.futures
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
if str(SKILL_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SKILL_SCRIPTS))

from lib_pixel_pbr import (
    CHARACTER_PITCH_BANDS,
    TURNAROUND_DIRS,
    OrthoPixelBuffer,
    make_6tone_ramp,
    render_8dir_turnaround_board,
    render_multipitch_turnaround_board,
    rot_x,
    rot_y,
    rot_z,
    shade_ortho_buffer,
)

ASSETS = ROOT / "assets"
EXPORTS = ROOT / "exports"

# Generic material slot constants
M1, M2, M3, M4, M5, M6, M7, M8 = 1, 2, 3, 4, 5, 6, 7, 8

NPC_IDS = [
    "npc_elder_lumina",
    "npc_bobo_merchant",
    "npc_lyra_huntress",
    "npc_torin_blacksmith",
    "npc_mira_alchemist",
    "npc_chronos_gatekeeper",
]

STORY_BOSS_IDS = [
    "boss_s1_prism_slime_emperor",
    "boss_s2_astral_watcher_oculus",
    "boss_s3_warden_graveknight",
    "boss_s4_vespera_matriarch",
    "boss_s5_abyssal_wyrm_ouroboros",
    "boss_s7_magma_bastion_vulcan",
    "boss_s8_chrono_twins_castor_pollux",
    "boss_s9_verdant_behemoth_sylvanus",
    "boss_s10_leviathan_tidemaster",
    "boss_s11_eclipse_archbishop_solaris",
    "boss_s12_aetherion_eternal_architect",
]

EVENT_BOSS_IDS = [
    "boss_e1_sakura_stag_kami",
    "boss_e2_bloodmoon_jester",
    "boss_e3_sky_galleon_tempest",
    "boss_e4_mirage_sand_sphinx",
    "boss_e5_seraphina_prism_empress",
    "boss_e6_pumpkin_dreadlord_samhain",
    "boss_e7_omega_chronos_prime",
]

ALL_BOSS_IDS = STORY_BOSS_IDS + EVENT_BOSS_IDS


def _verify_margins(name: str, alb_sheet: Image.Image, fw: int, fh: int) -> tuple[int, str]:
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
        sample = ", ".join(f"(c={c},r={r}:{s})" for c, r, s in clipped[:6])
        return len(clipped), f"[MarginCheck] WARN {name}: {len(clipped)}/{cols * rows} clipped -> {sample}"
    return 0, f"[MarginCheck] {name} ({cols}x{rows} of {fw}x{fh}): OK (0 clipped cells)"


def _add_ring(
    buf: OrthoPixelBuffer,
    center: tuple[float, float, float],
    major_r: float,
    tube_r: float,
    segs: int,
    mat_id: int,
    part_id: int,
    rot_mat: np.ndarray | None = None,
    phase_rad: float = 0.0,
) -> None:
    """Build a crisp 3D faceted polygonal torus/halo ring around center in local XY plane (transformed by rot_mat)."""
    cx, cy, cz = center
    pts = []
    for i in range(segs):
        a = phase_rad + i * math.tau / segs
        v = np.array([math.cos(a) * major_r, math.sin(a) * major_r, 0.0], dtype=np.float32)
        if rot_mat is not None:
            v = rot_mat @ v
        pts.append((cx + float(v[0]), cy + float(v[1]), cz + float(v[2])))
    for i in range(segs):
        buf.add_faceted_prism(pts[i], pts[(i + 1) % segs], tube_r, tube_r, 5, mat_id, part_id)


def _stamp_eyes(
    albedo: np.ndarray,
    buf: OrthoPixelBuffer,
    anchors: dict[str, np.ndarray],
    eye_rgb: tuple[int, int, int],
    face_mat: int,
    emissive: np.ndarray | None = None,
    glow_rgb: tuple[int, int, int] | None = None,
    sep_px: int = 2,
) -> None:
    """Pitch-normalized RPG eye stamper safe across all 24 views (+8.5 / +28 / -16)."""
    fx = float(anchors["fwd_cam"][0])
    fz = float(anchors["fwd_cam"][2])
    hl = max(1e-4, math.hypot(fx, fz))
    fwd_z = fz / hl
    fwd_x = fx / hl
    if fwd_z <= -0.10:
        return
    h, w = buf.h, buf.w
    pupil = (*eye_rgb, 255)
    sclera = (248, 246, 252, 255)

    def can_put(xx: int, yy: int, z_ref: float) -> bool:
        return 0 <= xx < w and 0 <= yy < h and (buf.mat[yy, xx] == face_mat or (buf.z[yy, xx] - z_ref) < 2.2)

    def put(xx: int, yy: int, col: tuple[int, int, int, int], is_gl: bool = False) -> None:
        if 0 <= xx < w and 0 <= yy < h:
            albedo[yy, xx] = col
            if is_gl and emissive is not None and glow_rgb is not None:
                emissive[yy, xx] = (*glow_rgb, 255)

    if fwd_z > 0.86:
        ex_c = int(round(0.5 * (float(anchors["eye_l"][0]) + float(anchors["eye_r"][0])) + buf.cx_col))
        ey_f = 0.5 * (float(anchors["eye_l"][1]) + float(anchors["eye_r"][1]))
        ez_f = 0.5 * (float(anchors["eye_l"][2]) + float(anchors["eye_r"][2]))
        py_top = int(round(h - 1 - buf.foot_row_from_bottom - ey_f))
        for s_e in (-1, 1):
            xp = ex_c + s_e * sep_px
            xs = ex_c + s_e * (sep_px + 1)
            for dy in (0, 1):
                if can_put(xp, py_top + dy, ez_f):
                    put(xp, py_top + dy, pupil, glow_rgb is not None)
            if glow_rgb is None and can_put(xs, py_top + 1, ez_f):
                put(xs, py_top + 1, sclera, False)
    elif fwd_z > 0.34:
        nk = "eye_l" if anchors["eye_l"][2] >= anchors["eye_r"][2] else "eye_r"
        fk = "eye_r" if nk == "eye_l" else "eye_l"
        ep_n, ep_f = anchors[nk], anchors[fk]
        ls = 1 if fwd_x > 0 else -1
        px_n = int(round(float(ep_n[0]) + buf.cx_col))
        py_n = int(round(h - 1 - buf.foot_row_from_bottom - float(ep_n[1])))
        px_f = px_n + ls * (sep_px + 1)
        for dy in (0, 1):
            if can_put(px_n, py_n + dy, float(ep_n[2])):
                put(px_n, py_n + dy, pupil, glow_rgb is not None)
            if can_put(px_f, py_n + dy, float(ep_f[2])):
                put(px_f, py_n + dy, pupil, glow_rgb is not None)
    else:
        nk = "eye_l" if anchors["eye_l"][2] >= anchors["eye_r"][2] else "eye_r"
        ep = anchors[nk]
        ls = 1 if fwd_x > 0 else -1
        py_top = max(0, min(h - 2, int(round(h - 1 - buf.foot_row_from_bottom - float(ep[1])))))
        xs = [xx for xx in range(w) if buf.mat[py_top + 1, xx] == face_mat]
        if xs:
            fx0 = max(xs) if ls > 0 else min(xs)
            xp = fx0 - ls if len(xs) >= 3 else fx0
            put(xp, py_top, pupil, glow_rgb is not None)
            put(xp, py_top + 1, pupil, glow_rgb is not None)


def _anim_sched_12() -> list[tuple[str, float]]:
    return (
        [("idle", i / 4.0) for i in range(4)]
        + [("move", i / 4.0) for i in range(4)]
        + [("act", i / 4.0) for i in range(4)]
    )


def _iter_24_views():
    for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS):
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS):
            yield p_i * 8 + d_i, p_deg, y_deg


# ==============================================================================
# PART A — ALL 6 SANCTUARY NPCs (12 cols x 24 rows of 64x64)
# ==============================================================================
def _bake_npc(npc_id: str) -> tuple[Image.Image, Image.Image, Image.Image, int, int]:
    fw, fh = 64, 64
    sched = _anim_sched_12()
    alb_s = Image.new("RGBA", (fw * 12, fh * 24), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 12, fh * 24), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 12, fh * 24), (0, 0, 0, 0))

    skin_human = make_6tone_ramp("#8c5646", "#bf7d63", "#e6ab8c", "#ffd0b0", "#ffe4cc", "#ffe4cc")
    gold_ramp = make_6tone_ramp("#6b4414", "#a87020", "#de9f38", "#fad25e", "#fff4b0", "#ffffff")
    wood_ramp = make_6tone_ramp("#2b1910", "#4f2e1c", "#78482c", "#a36843", "#c98f65", "#e8ba92")

    if npc_id == "npc_elder_lumina":
        ramps = {
            M1: skin_human,
            M2: make_6tone_ramp("#121a3b", "#1e2e66", "#2f4999", "#4a6ec7", "#7ea2eb", "#bed5ff"),   # Starlit Sapphire Robe
            M3: gold_ramp,                                                                            # Celestial Gold Stole
            M4: make_6tone_ramp("#767e99", "#a3acc7", "#ced6eb", "#ebf0fc", "#ffffff", "#ffffff"),    # Silver Hair & Beard
            M5: make_6tone_ramp("#232942", "#3a4469", "#596899", "#8394c9", "#b3c3f0", "#ffffff"),    # Astral Mitre / Boots
            M6: make_6tone_ramp("#38d2ff", "#78eeff", "#c7fbff", "#f2ffff", "#ffffff", "#ffffff"),    # Glowing Hourglass Core
            M7: make_6tone_ramp("#c78b18", "#f7bd38", "#ffe47a", "#fff9d4", "#ffffff", "#ffffff"),    # Glowing Starlight Sand
        }
        emi_mats = {M6: ((228, 252, 255), (68, 218, 255)), M7: ((255, 246, 198), (255, 194, 62))}
        eye_col = (34, 96, 168)
        outline = (16, 18, 36)
    elif npc_id == "npc_bobo_merchant":
        ramps = {
            M1: make_6tone_ramp("#6e3d21", "#a35f34", "#d18752", "#eda972", "#ffd0a6", "#ffe7cc"),    # Warm Caramel Kangaroo Fur
            M2: make_6tone_ramp("#9c7858", "#cca680", "#edd0ae", "#fae6cc", "#fff7eb", "#ffffff"),    # Cream Belly & Pouch
            M3: make_6tone_ramp("#2c4a2d", "#447344", "#649e5c", "#8cc779", "#bce8a2", "#e4ffd4"),    # Traveler Vest
            M4: wood_ramp,                                                                            # Oversized Merchant Backpack
            M5: gold_ramp,                                                                            # Gold Coins & Clasp
            M6: make_6tone_ramp("#d96b14", "#ff9e24", "#ffd554", "#fff4b0", "#ffffff", "#ffffff"),    # Warm Amber Lantern
            M7: make_6tone_ramp("#471722", "#7a2538", "#b5384f", "#e65c72", "#ff99a8", "#ffd4dc"),    # Merchant Scarf
        }
        emi_mats = {M6: ((255, 244, 196), (255, 168, 42))}
        eye_col = (28, 22, 20)
        outline = (26, 16, 14)
    elif npc_id == "npc_lyra_huntress":
        ramps = {
            M1: skin_human,
            M2: make_6tone_ramp("#143022", "#204f35", "#32784e", "#4da369", "#78cf8e", "#b8f2c2"),    # Forest Moss Cloak
            M3: wood_ramp,                                                                            # Leather Harness & Boots
            M4: make_6tone_ramp("#5c2a18", "#914424", "#c76838", "#ed9458", "#ffc491", "#ffe6cc"),    # Auburn Ponytail
            M5: gold_ramp,                                                                            # Ranger Trim & Feather Clasp
            M6: make_6tone_ramp("#26d99c", "#5effc7", "#b8ffe6", "#ebfff8", "#ffffff", "#ffffff"),    # Crystal Arrows & Bowstring
            M7: make_6tone_ramp("#1b212e", "#2e384d", "#495773", "#6d7fa3", "#98abcf", "#c7d6f0"),    # Pants / Sleeves
        }
        emi_mats = {M6: ((220, 255, 240), (64, 245, 178))}
        eye_col = (186, 126, 28)
        outline = (16, 24, 20)
    elif npc_id == "npc_torin_blacksmith":
        ramps = {
            M1: skin_human,
            M2: make_6tone_ramp("#301a14", "#542e22", "#824936", "#ad674e", "#d48d72", "#f2b89e"),    # Heavy Leather Forge Apron
            M3: make_6tone_ramp("#1e2330", "#343d52", "#52607d", "#7889ab", "#a8b8d9", "#dbe5fa"),    # Iron Pauldron & Hammer Head
            M4: make_6tone_ramp("#6b2814", "#a6421d", "#d9652b", "#f79248", "#ffc47d", "#ffe8c2"),    # Braided Auburn Dwarf Beard
            M5: gold_ramp,                                                                            # Bronze Beard Rings & Buckle
            M6: make_6tone_ramp("#c42514", "#f5551e", "#ff982e", "#ffdf6b", "#fff9d4", "#ffffff"),    # Glowing Forge Hammer Embers
            M7: make_6tone_ramp("#261c24", "#402f3d", "#61495c", "#876980", "#b092a8", "#d6bdd0"),    # Tunic / Boots
        }
        emi_mats = {M6: ((255, 238, 178), (255, 108, 32))}
        eye_col = (34, 28, 36)
        outline = (24, 15, 16)
    elif npc_id == "npc_mira_alchemist":
        ramps = {
            M1: skin_human,
            M2: make_6tone_ramp("#24153d", "#3d2466", "#5d3a99", "#845ac7", "#b088eb", "#dac2ff"),    # Violet Apothecary Dress
            M3: make_6tone_ramp("#0f4542", "#18736c", "#26a89a", "#47d9c3", "#8cf5e0", "#d4fff5"),    # Teal Mushroom Cap Hat
            M4: make_6tone_ramp("#8f6ab8", "#b994e3", "#dec2ff", "#f2e6ff", "#ffffff", "#ffffff"),    # Lavender Hair
            M5: gold_ramp,                                                                            # Gold Potion Belt
            M6: make_6tone_ramp("#38f2aa", "#82ffce", "#cffff0", "#f2fffa", "#ffffff", "#ffffff"),    # Glowing Cap Spots & Elixir
            M7: make_6tone_ramp("#d93888", "#ff66b2", "#ffb3d9", "#ffe6f2", "#ffffff", "#ffffff"),    # Pink-Magenta Alchemy Flask
        }
        emi_mats = {M6: ((220, 255, 240), (72, 245, 176)), M7: ((255, 224, 242), (255, 84, 168))}
        eye_col = (118, 42, 168)
        outline = (20, 14, 30)
    else:  # npc_chronos_gatekeeper
        ramps = {
            M1: make_6tone_ramp("#181633", "#2b2757", "#443e85", "#6860b5", "#948ce0", "#c6c0ff"),    # Astral Star-Face Mask
            M2: make_6tone_ramp("#121029", "#211c47", "#362e70", "#5246a1", "#786bd1", "#a99ef5"),    # Nebula-Violet Vestments
            M3: make_6tone_ramp("#7c809c", "#aeb3cf", "#dadff5", "#f2f5ff", "#ffffff", "#ffffff"),    # Ivory-White Mantle
            M4: gold_ramp,                                                                            # Astronomical Clockwork Ring
            M5: make_6tone_ramp("#20243d", "#363d63", "#525d94", "#7886c4", "#a8b6ed", "#dbe3ff"),    # Hood / Trim
            M6: make_6tone_ramp("#54b8ff", "#94d9ff", "#d4f2ff", "#f5fcff", "#ffffff", "#ffffff"),    # Spacetime Star Core
            M7: make_6tone_ramp("#d98b1c", "#ffba38", "#ffe47a", "#fff9d4", "#ffffff", "#ffffff"),    # Clock-Hands HDR Glow
        }
        emi_mats = {M6: ((228, 248, 255), (86, 188, 255)), M7: ((255, 244, 194), (255, 192, 62))}
        eye_col = (120, 226, 255)
        outline = (14, 12, 28)

    for r_idx, pitch_deg, yaw in _iter_24_views():
        foot_row = 12.5 if pitch_deg > 20.0 else (10.5 if pitch_deg < 0.0 else 9.5)
        for c_idx, (anim, ph_u) in enumerate(sched):
            buf = OrthoPixelBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            buf.set_camera_yaw(yaw)
            ang = ph_u * math.tau
            s = math.sin(ang)
            bob = s * 0.55 if anim == "idle" else (abs(math.cos(ang)) * 0.95 - 0.2 if anim == "move" else math.sin(ph_u * math.pi) * 0.7)
            stride = s * 3.1 if anim == "move" else 0.0
            lift_l = max(0.0, math.cos(ang)) * 1.9 if anim == "move" else 0.0
            lift_r = max(0.0, -math.cos(ang)) * 1.9 if anim == "move" else 0.0
            act_u = math.sin(ph_u * math.pi) if anim == "act" else 0.0
            torso_yaw = -s * 6.0 if anim == "move" else (act_u * 10.0)
            torso_lean = 4.0 if anim == "move" else (-3.0 * act_u)
            R_t = rot_y(torso_yaw) @ rot_x(torso_lean)

            is_dwarf = npc_id == "npc_torin_blacksmith"
            is_bobo = npc_id == "npc_bobo_merchant"
            base_y = 11.2 if (is_dwarf or is_bobo) else 13.0
            if npc_id == "npc_chronos_gatekeeper":
                bob += 1.6 + math.sin(ang) * 0.7

            def tp(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
                v = R_t @ np.array([lx, ly, lz], dtype=np.float32)
                return (float(v[0]), float(base_y + bob + v[1]), float(v[2]))

            # 1. Legs / Robe Skirt / Kangaroo Feet
            if npc_id in ("npc_elder_lumina", "npc_mira_alchemist", "npc_chronos_gatekeeper"):
                skirt_m = M2
                buf.add_faceted_prism(tp(0.0, -base_y + 1.5, 0.0), tp(0.0, 2.0, 0.0), 6.2, 4.6, 8, skirt_m, 10, scale_xz=(1.08, 0.92))
                for sx, st, lf in ((-2.6, -stride, lift_r), (2.6, stride, lift_l)):
                    buf.add_obb((sx, 1.4 + lf * 0.5, st * 0.8 + 0.6), (1.7, 1.0, 2.2), M5, 11)
            elif is_bobo:
                # Chibi Kangaroo feet + balancing fluffy tail!
                for sx, st, lf in ((-3.4, -stride, lift_r), (3.4, stride, lift_l)):
                    buf.add_faceted_prism((sx, base_y - 1.0, 0.0), (sx, 2.2 + lf * 0.7, st * 0.75), 2.5, 2.2, 6, M1, 10 if sx < 0 else 11)
                    buf.add_obb((sx, 1.2 + lf * 0.5, st * 0.8 + 1.5), (2.0, 1.1, 3.3), M1, 10 if sx < 0 else 11)
                # Thick bouncy kangaroo tail behind!
                buf.add_faceted_prism(tp(0.0, 0.8, -4.5), tp(0.0, -5.5, -10.5), 3.1, 1.3, 6, M1, 12)
            else:
                leg_m = M7 if npc_id in ("npc_lyra_huntress", "npc_torin_blacksmith") else M5
                boot_m = M3 if npc_id == "npc_lyra_huntress" else M7
                lw = 2.45 if is_dwarf else 1.95
                sx_leg = 3.2 if is_dwarf else 2.7
                for sx, st, lf in ((-sx_leg, -stride, lift_r), (sx_leg, stride, lift_l)):
                    buf.add_faceted_prism((sx, base_y, 0.0), (sx, 5.2 + lf * 0.7, st * 0.65), lw, lw * 0.9, 6, leg_m, 10 if sx < 0 else 11)
                    buf.add_faceted_prism((sx, 5.4 + lf * 0.7, st * 0.65), (sx, 1.4 + lf * 0.6, st * 0.9), lw * 0.95, lw * 1.05, 6, boot_m, 12 if sx < 0 else 13)
                    buf.add_obb((sx, 1.1 + lf * 0.5, st * 0.9 + 0.8), (lw * 0.95, 1.0, 2.3), boot_m, 12 if sx < 0 else 13)

            # 2. Torso, Robes, Aprons, Backpacks & Cloaks
            if is_bobo:
                buf.add_faceted_icosphere(tp(0.0, 4.8, 0.0), (6.8, 6.8, 6.2), M1, 20, detail=2, jitter=0.0, local_rot=R_t)
                buf.add_faceted_icosphere(tp(0.0, 3.6, 4.0), (4.8, 4.6, 3.0), M2, 21, detail=1, jitter=0.0, local_rot=R_t)
                # Belly pouch + peeking golden coin!
                buf.add_faceted_prism(tp(0.0, 0.2, 5.5), tp(0.0, 3.8, 5.8), 4.0, 4.4, 6, M3, 22, scale_xz=(1.1, 0.55))
                buf.add_faceted_icosphere(tp(1.4, 4.3, 6.2), (1.6, 1.6, 0.9), M5, 23, detail=0, jitter=0.0)
                buf.add_faceted_prism(tp(0.0, 9.2, 0.0), tp(0.0, 11.2, 0.0), 5.6, 5.0, 8, M7, 24)
                # Oversized Merchant Pack + Hanging Amber Lantern!
                buf.add_obb(tp(0.0, 7.2, -6.4), (5.2, 5.4, 3.2), M4, 25, R_t)
                buf.add_faceted_icosphere(tp(-5.6, 5.4 + act_u * 1.8, -4.6), (2.2, 2.6, 2.2), M6, 26, detail=0, jitter=0.0)
                buf.add_faceted_icosphere(tp(5.2, 4.0, -5.2), (2.2, 2.2, 2.0), M5, 27, detail=1, jitter=0.08)
            else:
                tw_bot = 5.4 if is_dwarf else 4.2
                tw_top = 6.4 if is_dwarf else 4.9
                th = 9.0 if is_dwarf else 9.8
                torso_m = M2
                buf.add_faceted_prism(tp(0.0, 0.0, 0.0), tp(0.0, th, 0.0), tw_bot, tw_top, 6, torso_m, 20, phase_deg=30.0, scale_xz=(1.14, 0.84))

                if npc_id == "npc_elder_lumina":
                    # Golden Celestial Stole & Star Cloak
                    buf.add_obb(tp(0.0, 4.5, 4.0), (2.1, 5.8, 0.8), M3, 21, R_t)
                    c_top = [tp(-4.8 + i * 2.4, 9.6, -2.8) for i in range(5)]
                    c_bot = [(-6.8 + i * 3.4, 2.4, -7.2) for i in range(5)]
                    buf.add_pleated_cape(c_top, c_bot, M2, 22)
                elif npc_id == "npc_lyra_huntress":
                    # Forest Hooded Cloak + Diagonal Harness + Glowing Crystal Quiver on back!
                    buf.add_obb(tp(0.0, 4.8, 3.8), (4.4, 1.3, 0.9), M3, 21, R_t @ rot_z(24.0))
                    c_top = [tp(-5.0 + i * 2.5, 9.4, -2.5) for i in range(5)]
                    c_bot = [(-7.4 + i * 3.7, 3.6, -7.6) for i in range(5)]
                    buf.add_pleated_cape(c_top, c_bot, M2, 22)
                    # Quiver + 3 glowing emerald crystal arrow tips!
                    buf.add_faceted_prism(tp(-3.5, 3.5, -4.2), tp(3.5, 11.8, -4.6), 1.8, 2.1, 6, M3, 23)
                    for q_o in (-1.2, 0.0, 1.2):
                        buf.add_faceted_prism(tp(2.6 + q_o, 11.4, -4.6), tp(4.5 + q_o, 15.0, -4.8), 0.85, 0.25, 5, M6, 24)
                elif npc_id == "npc_torin_blacksmith":
                    # Leather apron front, heavy iron pauldron, bronze belt
                    buf.add_obb(tp(0.0, 1.2, 4.5), (4.2, 4.8, 1.0), M2, 21, R_t)
                    buf.add_obb(tp(0.0, 2.6, 5.0), (2.0, 1.4, 0.9), M5, 22, R_t)
                    buf.add_faceted_icosphere(tp(-6.6, 8.4, 0.0), (3.4, 2.8, 3.2), M3, 23, detail=1, jitter=0.06, local_rot=R_t)
                elif npc_id == "npc_mira_alchemist":
                    # Gold potion sash + glowing pink belt vial
                    buf.add_faceted_prism(tp(0.0, 1.4, 0.0), tp(0.0, 3.0, 0.0), 4.8, 4.6, 8, M5, 21)
                    buf.add_faceted_icosphere(tp(-4.4, 2.4, 2.4), (1.7, 2.1, 1.7), M7, 22, detail=0, jitter=0.0)
                elif npc_id == "npc_chronos_gatekeeper":
                    # White-gold mantle + 8-spoke Rotating Golden Astronomical Clockwork Ring behind back!
                    buf.add_faceted_prism(tp(0.0, 6.8, 0.0), tp(0.0, 10.4, 0.0), 6.2, 4.2, 8, M3, 21)
                    ring_c = tp(0.0, 11.5, -5.8)
                    ring_spin = ang * (2.0 if anim == "act" else 1.0)
                    _add_ring(buf, ring_c, 9.2, 0.95, 12, M4, 22, rot_mat=R_t, phase_rad=ring_spin)
                    _add_ring(buf, ring_c, 6.2, 0.65, 8, M6, 23, rot_mat=R_t, phase_rad=-ring_spin)
                    for si in range(4):
                        sa = ring_spin + si * math.pi * 0.5
                        p_a = tp(math.cos(sa) * 9.0, 11.5 + math.sin(sa) * 9.0, -5.8)
                        buf.add_faceted_prism(ring_c, p_a, 0.55, 0.45, 4, M7, 24)

            # 3. Arms & Signature Interactive Props!
            arm_x = 6.4 if (is_dwarf or is_bobo) else 5.2
            arm_m = M1 if is_bobo else (M7 if is_dwarf else M2)
            for s_a in (-1.0, 1.0):
                sh = tp(s_a * arm_x, 8.0 if not is_bobo else 7.6, 0.2)
                sw = stride * 0.65 * s_a
                if anim == "act" and s_a > 0:
                    hand = tp(s_a * (arm_x + 1.2), 11.5 + act_u * 4.5, 4.8 + act_u * 2.5)
                elif anim == "act" and npc_id == "npc_chronos_gatekeeper":
                    hand = tp(s_a * (arm_x + 2.0), 10.5 + act_u * 3.0, 5.5)
                else:
                    hand = (sh[0] + s_a * 1.4, sh[1] - 4.8, sh[2] + 1.6 + sw)
                buf.add_faceted_prism(sh, hand, 1.75 if is_dwarf else 1.45, 1.55 if is_dwarf else 1.30, 5, arm_m, 30 if s_a < 0 else 31)
                buf.add_faceted_icosphere(hand, (1.45, 1.45, 1.45), M1, 32 if s_a < 0 else 33, detail=0, jitter=0.0)

                # Right-hand (s_a > 0) bespoke signature NPC tool/staff!
                if s_a > 0:
                    if npc_id == "npc_elder_lumina":
                        st_b = (hand[0], hand[1] - 9.0, hand[2] + 1.0)
                        st_t = (hand[0], hand[1] + 9.5 + act_u * 2.5, hand[2] + 1.6)
                        buf.add_faceted_prism(st_b, st_t, 0.75, 0.85, 5, M3, 35)
                        # Floating Hourglass Frame & Glowing Starlight Sand!
                        hg_c = (st_t[0], st_t[1] + 2.6, st_t[2])
                        buf.add_faceted_prism((hg_c[0], hg_c[1] + 2.4, hg_c[2]), hg_c, 2.6, 0.5, 6, M6, 36)
                        buf.add_faceted_prism((hg_c[0], hg_c[1] - 2.4, hg_c[2]), hg_c, 2.6, 0.5, 6, M7, 36)
                        buf.add_obb((hg_c[0], hg_c[1] + 2.6, hg_c[2]), (2.7, 0.5, 2.7), M3, 35, R_t)
                        buf.add_obb((hg_c[0], hg_c[1] - 2.6, hg_c[2]), (2.7, 0.5, 2.7), M3, 35, R_t)
                    elif npc_id == "npc_lyra_huntress":
                        # Crystal Recurve Bow!
                        b_mid = (hand[0] + 0.8, hand[1], hand[2] + 1.6)
                        b_top = (b_mid[0] - 0.5, b_mid[1] + 7.5, b_mid[2] - 2.2)
                        b_bot = (b_mid[0] - 0.5, b_mid[1] - 7.5, b_mid[2] - 2.2)
                        buf.add_faceted_prism(b_mid, b_top, 0.8, 0.55, 5, M3, 35)
                        buf.add_faceted_prism(b_mid, b_bot, 0.8, 0.55, 5, M3, 35)
                        buf.add_faceted_prism(b_top, b_bot, 0.35, 0.35, 4, M6, 36)
                    elif npc_id == "npc_torin_blacksmith":
                        # Blazing Ember-Core Runic Forge Hammer!
                        ht = (hand[0] + 1.4, hand[1] + 8.5 + act_u * 2.5, hand[2] + 2.2)
                        buf.add_faceted_prism((hand[0] - 0.5, hand[1] - 3.0, hand[2]), ht, 0.95, 0.95, 5, M2, 35)
                        buf.add_obb(ht, (2.2, 2.6, 4.4), M3, 36, R_t)
                        buf.add_obb((ht[0], ht[1], ht[2] + 3.4), (1.8, 2.0, 1.4), M6, 37, R_t)
                    elif npc_id == "npc_mira_alchemist":
                        # Glowing Emerald-Teal Alchemy Flask!
                        fl = (hand[0] + 0.6, hand[1] + 1.5, hand[2] + 2.0)
                        buf.add_faceted_icosphere(fl, (2.5, 2.5, 2.5), M6, 35, detail=1, jitter=0.0)
                        buf.add_faceted_prism((fl[0], fl[1] + 2.0, fl[2]), (fl[0], fl[1] + 4.0, fl[2]), 1.0, 1.2, 6, M5, 36)
                    elif npc_id == "npc_chronos_gatekeeper":
                        # Floating Spacetime Diamond Orb in palm!
                        buf.add_faceted_icosphere((hand[0], hand[1] + 2.2, hand[2] + 2.2), (2.2 + act_u * 0.8, 2.6 + act_u * 0.8, 2.2), M6, 35, detail=0, jitter=0.0)

            # 4. Head, Hats, Beards, Ears & Eyes!
            hc = tp(0.0, 13.8 if not (is_dwarf or is_bobo) else 13.2, 0.4)
            if is_bobo:
                buf.add_faceted_icosphere(hc, (5.2, 4.8, 5.0), M1, 40, detail=2, jitter=0.0, local_rot=R_t)
                buf.add_faceted_icosphere((hc[0], hc[1] - 1.0, hc[2] + 3.8), (2.8, 2.0, 2.4), M2, 40, detail=1, jitter=0.0, local_rot=R_t)
                # Cute tall Kangaroo Ears!
                for se in (-1.0, 1.0):
                    buf.add_faceted_prism((hc[0] + se * 2.6, hc[1] + 3.6, hc[2] - 0.5), (hc[0] + se * 4.4, hc[1] + 10.6, hc[2] - 1.5), 1.8, 0.9, 5, M1, 41)
            else:
                buf.add_faceted_icosphere(hc, (4.8, 5.0, 4.6), M1, 40, detail=2, jitter=0.0, local_rot=R_t)

                if npc_id == "npc_elder_lumina":
                    # Long silver wizard beard + tall pointed Astral Mitre!
                    buf.add_faceted_prism((hc[0], hc[1] - 2.0, hc[2] + 3.2), (hc[0], hc[1] - 9.2, hc[2] + 3.8), 3.6, 1.2, 6, M4, 41)
                    buf.add_faceted_prism((hc[0], hc[1] + 2.5, hc[2] - 0.2), (hc[0], hc[1] + 12.2, hc[2] - 1.6), 5.6, 1.0, 7, M5, 42)
                    buf.add_faceted_prism((hc[0], hc[1] + 2.6, hc[2]), (hc[0], hc[1] + 4.4, hc[2]), 5.9, 5.6, 8, M3, 43)
                elif npc_id == "npc_lyra_huntress":
                    # Forest Ranger Hood + Auburn Ponytail + Feather!
                    buf.add_faceted_icosphere((hc[0], hc[1] + 1.4, hc[2] - 0.8), (5.5, 5.2, 5.2), M2, 41, detail=1, jitter=0.06, local_rot=R_t)
                    buf.add_faceted_prism((hc[0], hc[1] + 0.5, hc[2] - 4.2), (hc[0], hc[1] - 6.5, hc[2] - 7.8), 2.5, 1.1, 5, M4, 42)
                    buf.add_chiseled_blade((hc[0] + 3.4, hc[1] + 4.5, hc[2]), (hc[0] + 7.2, hc[1] + 10.5, hc[2] - 2.5), 1.7, 0.7, M5, 43, side_hint=(0.0, 0.0, 1.0))
                elif npc_id == "npc_torin_blacksmith":
                    # Wide braided Dwarf beard + bronze rings + smith headband!
                    buf.add_faceted_prism((hc[0], hc[1] - 1.8, hc[2] + 3.4), (hc[0], hc[1] - 8.5, hc[2] + 4.0), 4.6, 2.8, 6, M4, 41)
                    buf.add_obb((hc[0], hc[1] - 5.2, hc[2] + 4.6), (3.8, 1.1, 1.2), M5, 42, R_t)
                    buf.add_faceted_icosphere((hc[0], hc[1] + 2.8, hc[2] - 0.4), (5.4, 3.6, 5.2), M4, 41, detail=1, jitter=0.06, local_rot=R_t)
                    buf.add_faceted_prism((hc[0], hc[1] + 2.4, hc[2]), (hc[0], hc[1] + 4.0, hc[2]), 5.6, 5.5, 8, M3, 43)
                elif npc_id == "npc_mira_alchemist":
                    # Giant Bioluminescent Teal Mushroom Cap Hat with glowing spots!
                    buf.add_faceted_icosphere((hc[0], hc[1] - 0.2, hc[2] - 1.5), (5.2, 5.0, 4.8), M4, 41, detail=1, jitter=0.04, local_rot=R_t)
                    cap_c = (hc[0], hc[1] + 4.2, hc[2] - 0.3)
                    buf.add_faceted_icosphere(cap_c, (10.6, 5.8, 10.2), M3, 42, detail=1, jitter=0.05, clip_y_min=-1.2, local_rot=R_t)
                    for sp_a in range(5):
                        sa = sp_a * math.tau / 5.0 + 0.3
                        buf.add_faceted_icosphere((cap_c[0] + math.cos(sa) * 6.8, cap_c[1] + 2.6, cap_c[2] + math.sin(sa) * 6.6), (1.7, 1.3, 1.7), M6, 43, detail=0, jitter=0.0)
                elif npc_id == "npc_chronos_gatekeeper":
                    # Tall Star-Hood + Glowing Astral Eyes!
                    buf.add_faceted_icosphere((hc[0], hc[1] + 1.4, hc[2] - 1.0), (5.8, 5.8, 5.6), M5, 41, detail=1, jitter=0.06, local_rot=R_t)
                    buf.add_chiseled_blade((hc[0], hc[1] + 5.2, hc[2] - 1.0), (hc[0], hc[1] + 10.5, hc[2] - 5.5), 2.8, 1.4, M2, 42, side_hint=(1.0, 0.0, 0.0))

            anchors = {
                "eye_l": buf.to_cam((hc[0] + 2.0, hc[1] + 0.2, hc[2] + 4.7)),
                "eye_r": buf.to_cam((hc[0] - 2.0, hc[1] + 0.2, hc[2] + 4.7)),
                "fwd_cam": buf.char_to_cam @ (R_t @ np.array([0.0, 0.0, 1.0], dtype=np.float32)),
            }
            gl_eye = (110, 224, 255) if npc_id == "npc_chronos_gatekeeper" else None
            a, n, e = shade_ortho_buffer(
                buf, ramps,
                emissive_mats=emi_mats,
                spec_mat_ids={M3, M5},
                outline_ink=outline,
                post_paint_fn=lambda al, em, b, anc=anchors, ec=eye_col, ge=gl_eye: _stamp_eyes(al, b, anc, ec, M1, em, ge),
            )
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    return alb_s, nrm_s, emi_s, fw, fh


# ==============================================================================
# PART B — ALL 18 REDESIGNED CAMPAIGN & EVENT BOSSES (12 cols x 24 rows, 8 Yaw x 3 Pitch)
# ==============================================================================
def _stamp_jack_o_face(
    albedo: np.ndarray,
    emissive: np.ndarray,
    buf: OrthoPixelBuffer,
    anchors: dict[str, np.ndarray],
    pump_mat: int,
) -> None:
    """Stamp crisp glowing carved triangular eyes & jagged grin onto Samhain's hoisted Jack-o'-Lantern."""
    fx = float(anchors["fwd_cam"][0])
    fz = float(anchors["fwd_cam"][2])
    hl = max(1e-4, math.hypot(fx, fz))
    if (fz / hl) <= 0.15:
        return
    h, w = buf.h, buf.w
    cx = int(round(float(anchors["pk_ctr"][0]) + buf.cx_col))
    cy = int(round(h - 1 - buf.foot_row_from_bottom - float(anchors["pk_ctr"][1])))
    c_fire = (255, 224, 72, 255)
    c_emi = (255, 168, 36, 255)

    def put_p(xx: int, yy: int) -> None:
        if 0 <= xx < w and 0 <= yy < h and buf.mat[yy, xx] == pump_mat:
            albedo[yy, xx] = c_fire
            emissive[yy, xx] = c_emi

    # Triangular glowing eyes
    for sx in (-3, 3):
        put_p(cx + sx, cy - 3)
        put_p(cx + sx - 1, cy - 2)
        put_p(cx + sx, cy - 2)
        put_p(cx + sx + 1, cy - 2)
    # Jagged toothy jack-o'-lantern grin
    for gx, gy in ((-4, 1), (-3, 2), (-2, 1), (-1, 2), (0, 2), (1, 2), (2, 1), (3, 2), (4, 1)):
        put_p(cx + gx, cy + gy)


def _stamp_jester_mask(
    albedo: np.ndarray,
    emissive: np.ndarray,
    buf: OrthoPixelBuffer,
    anchors: dict[str, np.ndarray],
    face_mat: int,
) -> None:
    """Stamp sinister Venetian jester crimson eyes, painted cheek tears & grinning mouth on Pierrot."""
    _stamp_eyes(albedo, buf, anchors, (255, 48, 86), face_mat, emissive, (255, 44, 82), sep_px=3)
    fx = float(anchors["fwd_cam"][0])
    fz = float(anchors["fwd_cam"][2])
    hl = max(1e-4, math.hypot(fx, fz))
    if (fz / hl) <= 0.45:
        return
    h, w = buf.h, buf.w
    cx = int(round(0.5 * (float(anchors["eye_l"][0]) + float(anchors["eye_r"][0])) + buf.cx_col))
    cy = int(round(h - 1 - buf.foot_row_from_bottom - 0.5 * (float(anchors["eye_l"][1]) + float(anchors["eye_r"][1]))))
    crimson = (196, 22, 56, 255)
    for gx, gy in ((-3, 3), (-2, 4), (-1, 4), (0, 4), (1, 4), (2, 4), (3, 3), (-3, 2), (3, 2)):
        xx, yy = cx + gx, cy + gy
        if 0 <= xx < w and 0 <= yy < h and buf.mat[yy, xx] == face_mat:
            albedo[yy, xx] = crimson


def _bake_boss(boss_id: str) -> tuple[Image.Image, Image.Image, Image.Image, int, int]:
    if str(Path(__file__).resolve().parent) not in sys.path:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
    if boss_id in STORY_BOSS_IDS:
        from boss_sculpts_story import bake_story_boss
        return bake_story_boss(boss_id)
    from boss_sculpts_event import bake_event_boss
    return bake_event_boss(boss_id)


def _bake_entity_worker(entity_id: str) -> tuple[str, int, str, int]:
    """Top-level pickleable multiprocessing worker for Windows spawn."""
    if entity_id.startswith("npc_"):
        alb, nrm, emi, fw, fh = _bake_npc(entity_id)
        out_dir = ASSETS / "npcs"
    else:
        alb, nrm, emi, fw, fh = _bake_boss(entity_id)
        out_dir = ASSETS / "creatures"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb.save(out_dir / f"{entity_id}_albedo.png")
    nrm.save(out_dir / f"{entity_id}_normal.png")
    emi.save(out_dir / f"{entity_id}_emissive.png")
    n_clip, msg = _verify_margins(entity_id, alb, fw, fh)
    return entity_id, n_clip, msg, fw


def _load_trio(out_dir: Path, eid: str) -> tuple[Image.Image, Image.Image, Image.Image]:
    return (
        Image.open(out_dir / f"{eid}_albedo.png").convert("RGBA"),
        Image.open(out_dir / f"{eid}_normal.png").convert("RGBA"),
        Image.open(out_dir / f"{eid}_emissive.png").convert("RGBA"),
    )


def render_campaign_qa_boards() -> None:
    """Export 3 comprehensive Visual QA Boards for all 6 NPCs, 11 Story Bosses, and 7 Event Bosses."""
    EXPORTS.mkdir(parents=True, exist_ok=True)
    npc_dir = ASSETS / "npcs"
    cr_dir = ASSETS / "creatures"

    # 1. All 6 NPCs Multi-Pitch Turnaround Board
    npc_titles = {
        "npc_elder_lumina": "HIEN GIA LUMINA - NGUOI GAC DEN (12x24: TREN / NGANG / DUOI)",
        "npc_bobo_merchant": "THUONG NHAN CHUOT TUI BOBO (12x24: TREN / NGANG / DUOI)",
        "npc_lyra_huntress": "HOI TRUONG THO SAN LYRA (12x24: TREN / NGANG / DUOI)",
        "npc_torin_blacksmith": "THO REN LUN TORIN (12x24: TREN / NGANG / DUOI)",
        "npc_mira_alchemist": "PHU THUY DUOC THAO MIRA (12x24: TREN / NGANG / DUOI)",
        "npc_chronos_gatekeeper": "KIEN TRUC SU KHONG GIAN CHRONOS (12x24: TREN / NGANG / DUOI)",
    }
    npc_panels = []
    for nid in NPC_IDS:
        a, n, e = _load_trio(npc_dir, nid)
        npc_panels.append(render_multipitch_turnaround_board(a, e, n, 64, 64, scale=2, title=npc_titles[nid]))
    nw = max(im.width for im in npc_panels)
    nh = sum(im.height for im in npc_panels)
    nboard = Image.new("RGBA", (nw, nh), (46, 45, 62, 255))
    cy = 0
    for im in npc_panels:
        nboard.alpha_composite(im, ((nw - im.width) // 2, cy))
        cy += im.height
    nboard.save(EXPORTS / "turnaround_npcs_multipitch.png")

    # 2. All 11 New Story Bosses (#S1..#S5, #S7..#S12) Action + Multi-Pitch Board
    def _build_boss_board(ids: list[str], out_name: str) -> None:
        rows = []
        for bid in ids:
            a, n, e = _load_trio(cr_dir, bid)
            fw = a.width // 12
            sc = 2
            rows.append(
                render_8dir_turnaround_board(
                    a, e, n, fw, fw, scale=sc,
                    extra_cols=[("MOVE 1", 5, 1), ("ATK 1", 9, 1), ("ATK 2", 10, 1), ("TOP +28", 9, 9), ("LOW -16", 9, 17), ("FRONT NRM", 0, 0)],
                )
            )
        bw = max(im.width for im in rows)
        bh = sum(im.height for im in rows)
        board = Image.new("RGBA", (bw, bh), (44, 43, 60, 255))
        cy_b = 0
        for im in rows:
            board.alpha_composite(im, ((bw - im.width) // 2, cy_b))
            cy_b += im.height
        board.save(EXPORTS / out_name)

    _build_boss_board(STORY_BOSS_IDS, "turnaround_story_bosses_s1_s12.png")
    _build_boss_board(EVENT_BOSS_IDS, "turnaround_event_bosses_e1_e7.png")

    # 3. High-Resolution Close-Up Sculptural Audit Showcases (6 bosses/sheet @ 2x scale -> zero downscale blur!)
    from PIL import ImageDraw

    def _build_closeup_showcase(ids: list[str], out_name: str, title: str) -> None:
        cell = 256  # 128 * 2x NEAREST
        cols_spec = [
            ("FRONT", 0, 0, False),
            ("3/4 IDLE", 0, 1, False),
            ("MOVE", 5, 1, False),
            ("ATTACK", 9, 1, False),
            ("BACK 3/4", 0, 3, False),
            ("TOP +28", 9, 9, False),
            ("3D NORMAL", 0, 1, True),
        ]
        pad = 12
        hdr = 34
        row_h = cell + 28
        bw = pad + len(cols_spec) * (cell + pad)
        bh = hdr + pad + len(ids) * row_h
        img = Image.new("RGBA", (bw, bh), (38, 37, 52, 255))
        dr = ImageDraw.Draw(img)
        dr.text((16, 10), title, fill=(242, 232, 188, 255))
        for ri, bid in enumerate(ids):
            a, n, e = _load_trio(cr_dir, bid)
            n_cols = 20 if bid == "boss_malakor" else 12
            fw_b = a.width // n_cols
            ry = hdr + pad + ri * row_h
            dr.text((16, ry + 2), bid.upper(), fill=(196, 224, 255, 255))
            for ci, (clbl, col_i, row_i, is_nrm) in enumerate(cols_spec):
                cx = pad + ci * (cell + pad)
                cy = ry + 18
                dr.rectangle((cx - 1, cy - 1, cx + cell, cy + cell), fill=(48, 47, 66, 255), outline=(88, 86, 114, 255))
                src = n if is_nrm else a
                crop = src.crop((col_i * fw_b, row_i * fw_b, (col_i + 1) * fw_b, (row_i + 1) * fw_b))
                up = crop.resize((cell, cell), Image.Resampling.NEAREST)
                img.alpha_composite(up, (cx, cy))
                if not is_nrm:
                    ecrop = e.crop((col_i * fw_b, row_i * fw_b, (col_i + 1) * fw_b, (row_i + 1) * fw_b)).resize((cell, cell), Image.Resampling.NEAREST)
                    img.alpha_composite(ecrop, (cx, cy))
                if ri == 0:
                    dr.text((cx + 6, cy + 4), clbl, fill=(215, 218, 235, 255))
        img.save(EXPORTS / out_name)

    story_with_s6 = STORY_BOSS_IDS[:5] + ["boss_malakor"] + STORY_BOSS_IDS[5:]
    _build_closeup_showcase(story_with_s6[:6], "qa_sculpt_showcase_story_s1_s6.png", "SCULPTED STORY BOSSES #S1..#S6 (2x NEAREST CLOSE-UP AUDIT)")
    _build_closeup_showcase(story_with_s6[6:], "qa_sculpt_showcase_story_s7_s12.png", "SCULPTED STORY BOSSES #S7..#S12 (2x NEAREST CLOSE-UP AUDIT)")
    _build_closeup_showcase(EVENT_BOSS_IDS, "qa_sculpt_showcase_event_e1_e7.png", "SCULPTED EVENT BOSSES #E1..#E7 (2x NEAREST CLOSE-UP AUDIT)")


def bake_all_npcs_and_campaign_bosses(only_ids: list[str] | None = None) -> int:
    t0 = time.perf_counter()
    targets = only_ids if only_ids else (NPC_IDS + ALL_BOSS_IDS)
    workers = min(len(targets), max(2, min(8, os.cpu_count() or 4)))
    total_clipped = 0
    print(f"[CampaignBaker] Baking {len(targets)} 24-view entities ({len(targets) * 288} frames) across {workers} workers...")
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        for _eid, n_clip, msg, _fw in ex.map(_bake_entity_worker, targets):
            print(msg)
            total_clipped += n_clip
    render_campaign_qa_boards()
    dt = time.perf_counter() - t0
    print(f"[CampaignBaker] Finished {len(targets)} entities + 6 QA boards in {dt:.2f}s (total clipped cells = {total_clipped})!")
    return total_clipped


if __name__ == "__main__":
    if "--bosses-only" in sys.argv:
        bake_all_npcs_and_campaign_bosses(ALL_BOSS_IDS)
    else:
        only = [a for a in sys.argv[1:] if not a.startswith("-")]
        bake_all_npcs_and_campaign_bosses(only if only else None)
