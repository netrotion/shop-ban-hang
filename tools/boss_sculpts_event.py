"""
Handcrafted True 2D3D / HD-2D Sculptural Builders for All 7 Event Bosses:
  #E1 Hanami (Sakura Kirin-Stag Kami), #E2 Pierrot (Bloodmoon Marionette Jester),
  #E3 Skydrake (Flying Dragon-Galleon), #E4 Aurea (Pharaoh Winged Sphinx),
  #E5 Seraphina (Empress of Light / Prismatic Butterfly), #E6 Samhain (Headless Nightmare Cavalry),
  #E7 Omega-Zero (Chrono-Mecha Seraph).

Every boss is built at full 128x128 resolution (12 cols x 24 rows = 8 Yaw x 3 Pitch)
using SculptScene (1 geometry build per action column -> projected across all 24 views),
zero flat hexagonal prisms/OBB boxes, seamless organic anatomy, and 3D object-space relief.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
for p in (str(SKILL_SCRIPTS), str(Path(__file__).resolve().parent)):
    if p not in sys.path:
        sys.path.insert(0, p)

import lib_boss_sculptor as sc
from lib_pixel_pbr import (
    CHARACTER_PITCH_BANDS,
    TURNAROUND_DIRS,
    make_6tone_ramp,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4, M5, M6, M7, M8 = 1, 2, 3, 4, 5, 6, 7, 8


def _iter_24_views() -> list[tuple[int, float, float]]:
    return [
        (p_i * 8 + d_i, p_deg, y_deg)
        for p_i, (_pk, _pl, p_deg) in enumerate(CHARACTER_PITCH_BANDS)
        for d_i, (_dk, _dl, y_deg) in enumerate(TURNAROUND_DIRS)
    ]


def _anim_sched_12() -> list[tuple[str, float]]:
    return (
        [("idle", i / 4.0) for i in range(4)]
        + [("move", i / 4.0) for i in range(4)]
        + [("act", i / 4.0) for i in range(4)]
    )


def _add_sakura_blossom(
    buf: sc.SculptScene,
    center: tuple[float, float, float],
    scale: float,
    mat_petal: int,
    mat_core: int,
    part_id: int,
    phase: float = 0.0,
) -> None:
    """Sculpted 5-petal cherry blossom cluster with glowing golden-pink stamen center."""
    cx, cy, cz = center
    for pi in range(5):
        pa = phase + pi * math.tau / 5.0
        buf.sculpt_ellipsoid(
            (cx + math.cos(pa) * 2.6 * scale, cy + math.sin(pa) * 2.2 * scale, cz + math.sin(pa * 2.0) * 1.0 * scale),
            (2.2 * scale, 1.9 * scale, 1.8 * scale), mat_petal, part_id,
        )
    buf.sculpt_ellipsoid(center, (1.45 * scale, 1.45 * scale, 1.45 * scale), mat_core, part_id + 1)


def bake_event_boss(boss_id: str) -> tuple[Image.Image, Image.Image, Image.Image, int, int]:
    """Bake any of the 7 Event Bosses at full 128x128 (12 cols x 24 views)."""
    fw = fh = 128
    sched = _anim_sched_12()
    views = _iter_24_views()
    alb_s = Image.new("RGBA", (fw * 12, fh * 24), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (fw * 12, fh * 24), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (fw * 12, fh * 24), (0, 0, 0, 0))

    gold = make_6tone_ramp("#6b4414", "#a66f1f", "#de9e35", "#fad15c", "#fff3ad", "#ffffff")
    obsidian = make_6tone_ramp("#0f0d1a", "#1e1a30", "#332c4f", "#4f4575", "#7367a3", "#9f92cf")
    steel = make_6tone_ramp("#1f2638", "#35415e", "#53648c", "#7b8fb8", "#adc0e6", "#e0ebff")
    pearl = make_6tone_ramp("#505470", "#767c9e", "#a4abcc", "#cdd4f0", "#ebeffc", "#ffffff")
    crimson = make_6tone_ramp("#470b1a", "#7c142d", "#b52142", "#e34262", "#ff8098", "#ffc4d0")

    ramps: dict[int, list[tuple[int, int, int]]] = {}
    emi_mats: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]] = {}
    spec_mats = {M2, M3, M4}
    pattern_swaps: dict[int, int] | None = None
    outline = (14, 10, 22)

    if boss_id == "boss_e1_sakura_stag_kami":
        ramps = {
            M1: make_6tone_ramp("#7d6974", "#ab93a0", "#d4bcc8", "#f0dee7", "#faf2f6", "#ffffff"),  # Pearl-Rose Kirin Coat
            M2: make_6tone_ramp("#5c1d3e", "#942f62", "#cc4c88", "#f57eb6", "#ffbad9", "#ffe6f2"),  # 5-Petal Sakura Blossoms
            M3: gold,                                                                                # Cloven Gold Hooves & Shrine Bell
            M4: crimson,                                                                             # Shinto Saddle Cloth & Tassels
            M5: make_6tone_ramp("#ff64b4", "#ffa4d4", "#ffd9ec", "#fff5fa", "#ffffff", "#ffffff"),  # Glowing Blossom Stamen Buds
            M6: make_6tone_ramp("#4ee8b4", "#98ffd9", "#dcfff2", "#ffffff", "#ffffff", "#ffffff"),  # Sacred Spirit Jade Eyes
            M7: make_6tone_ramp("#422518", "#6e3f28", "#9e5e3e", "#cc8660", "#ebb694", "#ffdec7"),  # Gnarled Cherry-Wood Antlers
        }
        emi_mats = {M5: ((255, 226, 242), (255, 108, 186)), M6: ((218, 255, 240), (88, 240, 184))}
        spec_mats = {M3}
    elif boss_id == "boss_e2_bloodmoon_jester":
        ramps = {
            M1: pearl,                                                                               # Porcelain Venetian Mask & Ruff
            M2: crimson,                                                                             # Crimson Harlequin Diamond Half
            M3: obsidian,                                                                            # Midnight Velvet Diamond Half
            M4: gold,                                                                                # Puppet Yoke & Fool's Gold Bells
            M5: make_6tone_ramp("#d91c42", "#ff476c", "#ff94aa", "#ffd9e0", "#ffffff", "#ffffff"),  # Glowing Bloodmoon Tarot & Eyes
            M6: make_6tone_ramp("#381f16", "#663a28", "#965a3e", "#c47f5c", "#e8aa87", "#ffd8bf"),  # Carved Wooden Puppet Cross
        }
        emi_mats = {M5: ((255, 220, 228), (255, 52, 92))}
        pattern_swaps = {sc.RELIEF_HARLEQUIN: M3}
        spec_mats = {M1, M4}
    elif boss_id == "boss_e3_sky_galleon_tempest":
        ramps = {
            M1: make_6tone_ramp("#2e190e", "#522e1a", "#80492a", "#ab6940", "#d49366", "#f2c39c"),  # Clinker Mahogany Warship Hull
            M2: steel,                                                                               # Ironclad Gunwales, Cannons & Anchor
            M3: gold,                                                                                # Winged Golden Dragon Figurehead
            M4: make_6tone_ramp("#2cd0ff", "#7eeaff", "#d0fbff", "#f5ffff", "#ffffff", "#ffffff"),  # Aether Turbine Glow Core
            M5: make_6tone_ramp("#e64c14", "#ff8426", "#ffd052", "#fff5b8", "#ffffff", "#ffffff"),  # Stern Gallery Windows & Lanterns
            M6: make_6tone_ramp("#143554", "#225582", "#387eb5", "#65aee3", "#a3d3f7", "#dcf0ff"),  # Wind-Bellied Storm Mainsail
            M7: pearl,                                                                               # Cream Topsail & Skull Crest Trim
        }
        emi_mats = {M4: ((220, 250, 255), (62, 210, 255)), M5: ((255, 240, 182), (255, 114, 30))}
        spec_mats = {M2, M3}
    elif boss_id == "boss_e4_mirage_sand_sphinx":
        ramps = {
            M1: make_6tone_ramp("#66441d", "#9e6b30", "#cf984c", "#f0c272", "#ffe4a6", "#fff6d6"),  # Golden Sandstone Lioness Coat
            M2: make_6tone_ramp("#102754", "#1b408a", "#2c64c4", "#4f8fed", "#88bdff", "#cce4ff"),  # Lapis-Lazuli Nemes & Collar
            M3: gold,                                                                                # Nemes Gold Stripes, Uraeus & Claws
            M4: make_6tone_ramp("#e68c14", "#ffc238", "#ffe880", "#fffbd4", "#ffffff", "#ffffff"),  # Solar Ankh & Wing Tips
            M5: make_6tone_ramp("#3ae6d6", "#88ffef", "#d6fff9", "#ffffff", "#ffffff", "#ffffff"),  # Turquoise Pharaoh Eyes & Gem
            M6: make_6tone_ramp("#5c380e", "#945b17", "#c98326", "#f2b249", "#ffdc8c", "#fff5cc"),  # Shaded Falcon Wing Primaries
            M7: make_6tone_ramp("#144d54", "#207d85", "#35b3b8", "#6be3e0", "#b2faf5", "#e8fffe"),  # Shaded Turquoise Wing Coverts
        }
        emi_mats = {M4: ((255, 244, 188), (255, 178, 38)), M5: ((220, 255, 248), (68, 234, 214))}
        pattern_swaps = {sc.RELIEF_NEMES_STRIPES: M3}
        spec_mats = {M2, M3, M6, M7}
    elif boss_id == "boss_e5_seraphina_prism_empress":
        ramps = {
            M1: make_6tone_ramp("#8c5e72", "#bf889e", "#e6b8cc", "#fadbe8", "#fff0f7", "#ffffff"),  # Fair Empress Skin & Flowing Hair
            M2: gold,                                                                                # 7-Spire Sunburst Tiara & Brocade Trim
            M3: make_6tone_ramp("#47174d", "#75267d", "#a83cb0", "#d968de", "#f5a6f7", "#ffe0ff"),  # Aurora-Violet Petal Gown
            M4: make_6tone_ramp("#22d4ff", "#78ebff", "#c7faff", "#f2ffff", "#ffffff", "#ffffff"),  # Prism Rapier & Wing Eyespots
            M5: make_6tone_ramp("#e6b21c", "#ffde4f", "#fff49e", "#fffde0", "#ffffff", "#ffffff"),  # Sunburst Crown Core & Jewels
            M6: make_6tone_ramp("#7a145c", "#bd248e", "#f04ac0", "#ff88de", "#ffc4f0", "#ffebfa"),  # Scalloped Monarch Upper Wings
            M7: make_6tone_ramp("#124c78", "#1e7bb8", "#38b2e8", "#7cddff", "#c2f2ff", "#edfaff"),  # Swallowtail Lower Wings
            M8: make_6tone_ramp("#1a0c2e", "#301752", "#4d2680", "#703eb0", "#9c6cd9", "#cfaeff"),  # Dark Stained-Glass Wing Vein Lattice
        }
        emi_mats = {M4: ((220, 252, 255), (64, 222, 255)), M5: ((255, 248, 194), (255, 208, 62))}
        pattern_swaps = {sc.RELIEF_BROCADE: M2}
        spec_mats = {M2, M6, M7}
        outline = (22, 10, 32)
    elif boss_id == "boss_e6_pumpkin_dreadlord_samhain":
        ramps = {
            M1: obsidian,                                                                            # Nightmare Steed & Gothic Knight Armor
            M2: make_6tone_ramp("#381022", "#691d3d", "#9e2e5a", "#d14b7b", "#f57ea6", "#ffbdd4"),  # Tattered Burgundy War-Cloak
            M3: make_6tone_ramp("#782d0c", "#ba4c14", "#ed7822", "#ffa844", "#ffd586", "#fff2c9"),  # Deeply 10-Ribbed Carved Pumpkin
            M4: make_6tone_ramp("#16c85e", "#4eff8c", "#a8ffc4", "#e6ffed", "#ffffff", "#ffffff"),  # Blazing Emerald Soulfire & Ribs
            M5: make_6tone_ramp("#e66814", "#ffa428", "#ffe06b", "#fffad4", "#ffffff", "#ffffff"),  # Jack-o'-Lantern Carved Inner Fire
            M6: steel,                                                                               # Gothic Skull-Chamfron & Scythe
            M7: make_6tone_ramp("#173b1f", "#276132", "#3d8f4a", "#65bf70", "#9ee6a4", "#d6ffda"),  # Curled Pumpkin Vine Stem
        }
        emi_mats = {M4: ((214, 255, 226), (52, 246, 124)), M5: ((255, 242, 182), (255, 142, 28))}
        spec_mats = {M1, M3, M6}
    else:  # boss_e7_omega_chronos_prime
        ramps = {
            M1: make_6tone_ramp("#121524", "#212740", "#384266", "#566494", "#8190c4", "#b8c6f0"),  # Inner Titanium Mecha Frame
            M2: steel,                                                                               # Sleek Layered Silver-Chrome Armor
            M3: gold,                                                                                # Chronos Gold V-Fin & Gyro Gears
            M4: make_6tone_ramp("#20d2ff", "#78ebff", "#c7faff", "#f2ffff", "#ffffff", "#ffffff"),  # Chrono-Cyan Plasma Blades & Core
            M5: make_6tone_ramp("#d91a50", "#ff4778", "#ff96b0", "#ffd9e3", "#ffffff", "#ffffff"),  # Void-Crimson V-Visor & Plasma Blade
            M6: obsidian,                                                                            # Joint Actuators & Thruster Vents
        }
        emi_mats = {M4: ((220, 252, 255), (56, 222, 255)), M5: ((255, 220, 230), (255, 48, 104))}
        spec_mats = {M2, M3}

    for c_idx, (anim, ph_u) in enumerate(sched):
        buf = sc.SculptScene()
        ang = ph_u * math.tau
        s = math.sin(ang)
        ai = c_idx - 8 if anim == "act" else -1
        act_u = (0.35, 1.0, 0.75, 0.25)[ai] if ai >= 0 else 0.0
        post_fn = None

        # ==================================================================
        # #E1: SAKURA STAG KAMI HANAMI (Anatomical Cervine Kirin + 3-Joint Digitigrade Legs + Blossom Antlers!)
        # ==================================================================
        if boss_id == "boss_e1_sakura_stag_kami":
            rear = act_u * 14.0
            bob = 27.5 + abs(math.cos(ang)) * (3.2 if anim == "move" else 0.8)
            R_b = rot_x(-rear)

            def bp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_b @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(bob + v[1]), float(v[2]))

            # Seamless Muscular Cervine/Kirin Spine Body (haunches -> lean tucked belly -> deep chest, shared part_id=10!)
            spine_pts = [bp(0.0, 1.5, -18.5), bp(0.0, 3.0, -7.0), bp(0.0, 1.0, 4.5), bp(0.0, 5.0, 15.5)]
            buf.add_lofted_shell(
                spine_pts,
                lambda vt, th: (
                    # Rounded muscular haunches (vt=0.15) -> slender waist (vt=0.48) -> deep muscular stag chest (vt=0.82)
                    max(3.5, 9.6 * math.sin(min(1.0, vt * 0.90 + 0.10) * math.pi * 0.88) * (1.08 - 0.18 * math.exp(-((vt - 0.45) * 4.0) ** 2.0))),
                    max(3.5, 11.4 * math.sin(min(1.0, vt * 0.90 + 0.10) * math.pi * 0.88) * (0.95 + 0.18 * vt)),
                ),
                M1, 10, relief=sc.RELIEF_BONE_VEIN, n_rings=18, n_sides=22, axis_mode="frenet",
            )
            # Graceful S-Arched Kirin Neck rising seamlessly out of muscular chest (shared part_id=10!)
            neck_pts = [bp(0.0, 6.5, 13.5), bp(0.0, 18.0, 19.5), bp(0.0, 29.0, 18.0), bp(0.0, 34.5, 20.8)]
            buf.add_spline_tube(neck_pts, [7.6, 5.8, 4.8, 4.4], [8.0, 6.2, 5.2, 4.6], mat_id=M1, part_id=10, n_rings=14, n_sides=16)

            # 4 Articulated 3-Joint Digitigrade Stag Legs with Defined Hocks, Cloud-Spirit Fetlocks & Cloven Gold Hooves!
            for lx, lz, ph, is_f in ((-8.2, 12.5, 0.0, True), (8.2, 12.5, 3.14, True), (-8.5, -14.5, 3.14, False), (8.5, -14.5, 0.0, False)):
                sw = math.sin(ang + ph) * (8.5 if anim == "move" else 1.2)
                lf = max(0.0, math.cos(ang + ph)) * (5.2 if anim == "move" else 0.0) + (act_u * 13.5 if is_f else 0.0)
                hip = bp(lx, 0.5, lz)
                knee = bp(lx * 1.06, -9.5 + lf * 0.5, lz + (2.5 if is_f else -4.2) + sw * 0.45)
                fet = (lx * 1.04, max(6.5, 7.5 + lf * 0.85), lz + (1.2 if is_f else -1.5) + sw * 0.92)
                hoof = (lx * 1.04, max(2.2, 3.0 + lf * 0.90), lz + (3.2 if is_f else -0.2) + sw * 1.05)
                buf.add_spline_tube([hip, knee, fet, hoof], [4.6, 2.7, 1.85, 2.1], [5.2, 3.0, 1.95, 2.2], mat_id=M1, part_id=10, n_rings=12, n_sides=10)
                # Cloven Golden Hooves & Swirling Cloud-Spirit Fur Tufts at Fetlocks!
                buf.sculpt_ellipsoid(hoof, (2.4, 2.2, 2.9), M3, 12)
                buf.add_spline_tube([fet, (fet[0] + math.copysign(2.0, lx), fet[1] + 2.5, fet[2] - 4.2)], [2.1, 0.45], None, mat_id=M1, part_id=11, n_rings=6, n_sides=6)

            # Swirling Cloud-Spirit Kirin Tail Plume & Vermilion-Gold Shinto Saddle Cloth + Shrine Bell!
            t_w = math.sin(ang) * 3.0
            buf.add_spline_tube(
                [bp(0.0, 4.5, -18.5), bp(t_w, 12.5, -26.5), bp(t_w * 1.4, 22.0, -24.5)],
                [3.4, 5.2, 1.4], None, mat_id=M1, part_id=13, n_rings=10, n_sides=10,
            )
            buf.add_billowing_cloth(
                [bp(-10.0, 9.2, -9.5), bp(0.0, 11.2, -1.5), bp(10.0, 9.2, 6.5)],
                [bp(-11.5, -5.5, -10.5), bp(0.0, -4.5, -1.5), bp(11.5, -5.5, 7.5)],
                M4, 14, relief=sc.RELIEF_BROCADE, belly=2.4, belly_dir=(0.0, 1.0, 0.0), tatter_amp=0.06, n_u=10, n_v=8, trim_mat=M3,
            )
            # Braided Shimenawa Rope Collar & Hanging Golden Suzu Shrine Bell on Chest!
            buf.add_spline_tube([bp(-7.2, 14.5, 16.5), bp(0.0, 10.2, 23.0), bp(7.2, 14.5, 16.5)], [1.7, 2.0, 1.7], None, mat_id=M4, part_id=15, n_rings=9, n_sides=8)
            buf.sculpt_ellipsoid(bp(0.0, 7.2, 24.5), (3.4, 3.8, 3.4), M3, 16)

            # Sculpted Noble Deer Head, Tapered Muzzle, Leaf-Shaped Ears & Gnarled Cherry-Tree Antlers!
            hc = neck_pts[-1]
            buf.sculpt_ellipsoid(hc, (5.8, 5.6, 7.2), M1, 10, local_rot=R_b)
            # Tapered Graceful Deer Snout & Dark Nose Tip
            buf.add_spline_tube([hc, (hc[0], hc[1] - 1.5, hc[2] + 6.5), (hc[0], hc[1] - 2.8, hc[2] + 11.2)], [4.2, 3.0, 1.9], [3.6, 2.5, 1.6], mat_id=M1, part_id=10, n_rings=8, n_sides=10)
            buf.sculpt_ellipsoid((hc[0], hc[1] - 2.5, hc[2] + 12.2), (1.7, 1.25, 1.3), M7, 17)
            for se in (-1.0, 1.0):
                # Leaf-Shaped Deer Ears & Serene Spirit-Jade Eyes
                buf.add_spline_tube([(hc[0] + se * 4.5, hc[1] + 2.8, hc[2] - 1.5), (hc[0] + se * 10.5, hc[1] + 5.5, hc[2] - 3.5)], [2.1, 0.55], [1.1, 0.3], mat_id=M1, part_id=18, n_rings=6, n_sides=8)
                buf.sculpt_ellipsoid((hc[0] + se * 4.4, hc[1] + 1.0, hc[2] + 4.8), (1.5, 1.8, 1.4), M6, 19)
                # Gnarled Multi-Branched Sacred Cherry-Tree Antlers (cleanly framed with >=6px top margin!)
                a0 = (hc[0] + se * 3.0, hc[1] + 4.5, hc[2] + 0.5)
                a1 = (hc[0] + se * 10.5, hc[1] + 13.0, hc[2] - 1.5)
                a2 = (hc[0] + se * 19.5, hc[1] + 21.5, hc[2] - 3.5)
                a3 = (hc[0] + se * 25.5, hc[1] + 27.0, hc[2] - 1.5)
                buf.add_spline_tube([a0, a1, a2, a3], [2.0, 1.65, 1.25, 0.55], None, mat_id=M7, part_id=20, relief=sc.RELIEF_BARK, n_rings=12, n_sides=8)
                # Secondary antler tines branching forward & inward
                tine1 = (hc[0] + se * 13.0, hc[1] + 19.5, hc[2] + 6.5)
                tine2 = (hc[0] + se * 11.5, hc[1] + 27.5, hc[2] - 3.5)
                buf.add_spline_tube([a1, (0.5 * (a1[0] + tine1[0]), a1[1] + 5.5, a1[2] + 3.5), tine1], [1.3, 0.9, 0.4], None, mat_id=M7, part_id=20, relief=sc.RELIEF_BARK, n_rings=7, n_sides=6)
                buf.add_spline_tube([a2, (a2[0] - se * 3.5, a2[1] + 5.5, a2[2]), tine2], [1.1, 0.8, 0.35], None, mat_id=M7, part_id=20, relief=sc.RELIEF_BARK, n_rings=7, n_sides=6)
                # Blooming 5-Petal Sakura Blossom Clusters crowning EVERY Antler Branch!
                _add_sakura_blossom(buf, a3, 1.25 + act_u * 0.20, M2, M5, 22, phase=se * 0.4)
                _add_sakura_blossom(buf, tine1, 1.05 + act_u * 0.15, M2, M5, 24, phase=1.1)
                _add_sakura_blossom(buf, tine2, 1.15 + act_u * 0.18, M2, M5, 26, phase=2.2)

        # ==================================================================
        # #E2: BLOODMOON JESTER PIERROT (Heroic 104px Theatrical Marionette + Diamond Suit + 3-Tail Bell Cap!)
        # ==================================================================
        elif boss_id == "boss_e2_bloodmoon_jester":
            sway = math.sin(ang) * 14.0
            hover = 28.0 + s * 3.2
            R_t = rot_z(sway * 0.65) @ rot_y(math.sin(ang) * 16.0 + act_u * 26.0) @ rot_x(8.0)

            def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_t @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(hover + v[1]), float(v[2]))

            # Wooden Marionette Puppeteer Control Cross floating overhead!
            yoke_y = 92.0 + s * 1.4
            buf.sculpt_capsule((-22.0, yoke_y, 0.0), (22.0, yoke_y, 0.0), 1.9, 1.9, M6, 10)
            buf.sculpt_capsule((0.0, yoke_y, -13.0), (0.0, yoke_y, 13.0), 1.8, 1.8, M6, 10)
            buf.sculpt_ellipsoid((0.0, yoke_y + 1.5, 0.0), (3.4, 2.8, 3.4), M4, 11)

            # Lithe Contorted Acrobat Legs + Curled Jester Poulaine Bell-Boots!
            for sx, ph in ((-6.8, 0.0), (6.8, 2.6)):
                kick = math.sin(ang + ph) * 8.5
                hip = tp(sx * 0.85, -1.5, 0.0)
                knee = (sx * 1.45, hover - 12.5 + max(0.0, kick) * 0.5, 6.5 + kick * 0.65)
                ankle = (sx * 0.95, max(5.5, hover - 23.0 + max(0.0, kick) * 0.8), -2.5 + kick * 0.5)
                buf.add_spline_tube([hip, knee, ankle], [4.0, 3.0, 2.4], None, mat_id=M2 if sx < 0 else M3, part_id=12 if sx < 0 else 13, relief=sc.RELIEF_HARLEQUIN, n_rings=12, n_sides=10)
                # Curled Pointed Jester Shoe & Golden Tip Bell!
                shoe_tip = (ankle[0] + math.copysign(2.0, sx), ankle[1] + 2.2, ankle[2] + 9.5)
                buf.add_spline_tube([ankle, (ankle[0], ankle[1] - 1.5, ankle[2] + 5.8), shoe_tip], [2.6, 2.2, 0.55], None, mat_id=M3 if sx < 0 else M2, part_id=14, n_rings=8, n_sides=8)
                buf.sculpt_ellipsoid(shoe_tip, (1.6, 1.6, 1.6), M4, 15)

            # Sculpted Harlequin Diamond-Checked Doublet & Scalloped Coattails with Gold Bells!
            buf.add_lofted_shell(
                [tp(0.0, -3.5, 0.0), tp(0.0, 12.0, 1.0), tp(0.0, 25.5, 0.0)],
                lambda vt, th: (6.2 + 5.2 * (math.sin(vt * math.pi * 0.82) ** 0.85), 5.6 + 4.0 * math.sin(vt * math.pi * 0.82)),
                M2, 16, relief=sc.RELIEF_HARLEQUIN, n_rings=16, n_sides=22, rot_mat=R_t,
            )
            # Scalloped Flared Harlequin Coattail Skirt + Front Pompoms
            buf.add_billowing_cloth(
                [tp(-9.0, 1.0, -5.5), tp(0.0, 1.5, -6.5), tp(9.0, 1.0, -5.5)],
                [tp(-15.5, -16.5, -12.5), tp(0.0, -19.5, -14.5), tp(15.5, -16.5, -12.5)],
                M2, 17, relief=sc.RELIEF_HARLEQUIN, belly=3.5, pleat_amp=1.5, pleat_freq=4, tatter_amp=0.22, seed=23, trim_mat=M4,
            )
            for py_b in (7.0, 13.5, 20.0):
                buf.sculpt_ellipsoid(tp(0.0, py_b, 9.6), (2.2, 2.2, 1.8), M4, 18)

            # Dramatic Pleated Elizabethan White Neck-Ruff Collar!
            buf.add_lofted_shell(
                [tp(0.0, 23.0, 0.5), tp(0.0, 26.5, 0.5), tp(0.0, 29.5, 0.5)],
                lambda vt, th: (
                    (11.8 * math.sin(vt * math.pi * 0.85 + 0.15)) * (1.0 + 0.16 * math.cos(th * 12.0)),
                    (10.8 * math.sin(vt * math.pi * 0.85 + 0.15)) * (1.0 + 0.16 * math.cos(th * 12.0)),
                ),
                M1, 19, n_rings=8, n_sides=28, rot_mat=R_t,
            )

            # Puffed Slashed Sleeves, Dramatic Marionette Arms, Taut Puppet Strings & Oversized Razor Tarot Cards!
            for s_a in (-1.0, 1.0):
                sh = tp(s_a * 11.5, 22.0, 0.0)
                el = tp(s_a * (19.5 + act_u * 4.0), 15.5 + math.sin(ang + s_a) * 5.0, 5.5 + act_u * 4.0)
                hd = tp(s_a * (23.0 - act_u * 8.0), 21.5 + act_u * 9.0, 14.5 + act_u * 10.0)
                buf.sculpt_ellipsoid(sh, (5.4, 4.8, 5.0), M2 if s_a < 0 else M3, 20, local_rot=R_t)
                buf.add_spline_tube([sh, el, hd], [3.2, 2.4, 2.2], None, mat_id=M3 if s_a < 0 else M2, part_id=21 if s_a < 0 else 22, relief=sc.RELIEF_HARLEQUIN, n_rings=10, n_sides=10)
                buf.sculpt_ellipsoid(hd, (2.8, 2.8, 2.8), M1, 21 if s_a < 0 else 22)
                # Taut Crimson Puppeteer Strings connecting Control Cross -> Wrists & Shoulders!
                buf.sculpt_capsule((s_a * 20.5, yoke_y, 0.0), hd, 0.52, 0.52, M5, 23)
                buf.sculpt_capsule((s_a * 10.0, yoke_y, 0.0), sh, 0.45, 0.45, M5, 23)
                # Fanned Razor Bloodmoon Tarot Cards in Hands!
                for ci in (-1, 0, 1):
                    c_ang = ci * 0.42
                    c0 = (hd[0] + s_a * 2.0, hd[1], hd[2] + 2.0)
                    c1 = (c0[0] + s_a * (5.5 + ci * 2.2), c0[1] + 9.0 * math.cos(c_ang), c0[2] + 6.5 + ci * 2.0)
                    buf.add_ornate_blade(c0, c1, width=3.4, thickness=0.85, mat_blade=M1, mat_fuller=M5, mat_guard=M4, part_id=24 + ci, side_hint=(0.0, 0.0, 1.0), guard_span=0.0)

            # Sculpted Grinning Porcelain Venetian Mask + 3 Long Flopping Jester Hat Tails with Golden Bells!
            hc = tp(0.0, 36.2, 1.5)
            buf.sculpt_ellipsoid(hc, (7.8, 9.2, 7.6), M1, 28, local_rot=R_t)
            # Hooked theatrical Venetian mask nose
            buf.add_spline_tube([(hc[0], hc[1] + 1.0, hc[2] + 6.8), (hc[0], hc[1] - 0.5, hc[2] + 10.6), (hc[0], hc[1] - 2.0, hc[2] + 9.4)], [1.6, 1.1, 0.5], None, mat_id=M1, part_id=28, n_rings=6, n_sides=8)
            # 3-Tailed Drooping Jester Fool's Cap curving gracefully around head!
            tail_defs = [
                (-1.0, M2, [(hc[0] - 4.5, hc[1] + 6.5, hc[2]), (hc[0] - 18.5, hc[1] + 14.5 + s * 2.5, hc[2] - 2.0), (hc[0] - 25.5, hc[1] + 4.5 - s * 2.0, hc[2] + 3.0)]),
                (1.0, M3, [(hc[0] + 4.5, hc[1] + 6.5, hc[2]), (hc[0] + 18.5, hc[1] + 14.5 - s * 2.5, hc[2] - 2.0), (hc[0] + 25.5, hc[1] + 4.5 + s * 2.0, hc[2] + 3.0)]),
                (0.0, M2, [(hc[0], hc[1] + 7.5, hc[2] - 1.5), (hc[0] + s * 3.0, hc[1] + 18.5, hc[2] - 11.0), (hc[0] - s * 4.0, hc[1] + 11.5, hc[2] - 20.5)]),
            ]
            for ti, (_, tm, tpts) in enumerate(tail_defs):
                buf.add_spline_tube(tpts, [4.6, 3.2, 1.2], None, mat_id=tm, part_id=29 + ti, n_rings=12, n_sides=10)
                buf.sculpt_ellipsoid(tpts[-1], (2.5, 2.5, 2.5), M4, 32)

            def _e2_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _hc=hc, _Rt=R_t) -> None:
                for se in (-1.0, 1.0):
                    sc.paint_glow_eye(albedo, emissive, rb, (_hc[0] + se * 3.2, _hc[1] + 1.5, _hc[2] + 7.4), (255, 232, 236), (255, 36, 78), w_px=2, h_px=2, head_rot=_Rt)
                # Sinister crimson Venetian smile arc on porcelain mask!
                fwd = rb.to_cam(_Rt @ np.array([0.0, 0.0, 1.0], dtype=np.float32))
                if float(fwd[2]) > 0.14:
                    mx, my, _ = sc.project_to_px(rb, (_hc[0], _hc[1] - 3.6, _hc[2] + 7.4))
                    for dx_m, dy_m in ((-4, -1), (-3, 0), (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 1), (3, 0), (4, -1)):
                        xx, yy = mx + dx_m, my + dy_m
                        if 0 <= xx < rb.w and 0 <= yy < rb.h and rb.mat[yy, xx] == M1:
                            albedo[yy, xx] = (204, 18, 52, 255)
            post_fn = _e2_post

        # ==================================================================
        # #E3: SKY GALLEON TEMPEST SKYDRAKE (Curved Clinker Hull + Dragon Figurehead + Wind-Bellied Tattered Sails!)
        # ==================================================================
        elif boss_id == "boss_e3_sky_galleon_tempest":
            bob = 27.0 + s * 2.8
            R_s = rot_z(math.sin(ang) * 5.0) @ rot_x(-4.0 + act_u * 8.0)

            def sp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_s @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(bob + v[1]), float(v[2]))

            # AUTHENTIC CURVED CLINKER-PLANKED MAHOGANY WARSHIP HULL (sharp prow keel, tumblehome sides, raised stern!)
            hull_spine = [sp(0.0, 4.0, -25.0), sp(0.0, -1.0, -10.0), sp(0.0, -2.0, 6.0), sp(0.0, 2.5, 22.0), sp(0.0, 8.0, 31.0)]
            def _hull_prof(vt: float, th: float) -> tuple[float, float]:
                # Narrow stern (vt=0) -> broad midship beam (vt=0.45) -> razor-sharp curved prow bow (vt=1.0)!
                beam = 16.5 * (math.sin(min(1.0, vt * 0.92 + 0.08) * math.pi) ** 0.62)
                depth = 13.5 * (math.sin(min(1.0, vt * 0.92 + 0.08) * math.pi) ** 0.55)
                # Flat open deck on top (sin(th) > 0.35), sharp V-keel at bottom (sin(th) < -0.35)!
                if math.sin(th) < 0.0:
                    beam *= (1.0 - 0.32 * abs(math.sin(th)))
                return (max(1.5, beam), max(1.5, depth))

            buf.add_lofted_shell(hull_spine, _hull_prof, M1, 10, relief=sc.RELIEF_WOOD_PLANKS, n_rings=22, n_sides=24, axis_mode="frenet")
            # Raised Ornate Quarterdeck Stern-Castle with Glowing Captain's Gallery Windows & Hanging Brass Lanterns!
            buf.add_lofted_shell(
                [sp(0.0, 8.5, -18.5), sp(0.0, 15.5, -19.5), sp(0.0, 20.5, -20.5)],
                lambda vt, th: (13.8 - 2.2 * vt, 8.5 - 1.2 * vt),
                M1, 11, relief=sc.RELIEF_WOOD_PLANKS, n_rings=10, n_sides=18, rot_mat=R_s,
            )
            # Glowing Leaded-Glass Stern Gallery Windows & 3 Brass Lanterns
            for wi in (-5.5, 0.0, 5.5):
                buf.sculpt_ellipsoid(sp(wi, 14.5, -27.2), (2.2, 2.8, 1.4), M5, 12)
                buf.sculpt_ellipsoid(sp(wi * 1.1, 22.8, -24.5), (1.8, 2.4, 1.8), M5, 13)
            # Curved Ironclad Gunwale Railings & Heavy Hanging Iron Anchor!
            for sg in (-1.0, 1.0):
                buf.add_spline_tube(
                    [sp(sg * 11.5, 12.0, -21.0), sp(sg * 16.5, 8.5, 0.0), sp(sg * 10.0, 11.5, 22.0), sp(0.0, 15.5, 32.5)],
                    [1.7, 1.9, 1.7, 1.3], None, mat_id=M2, part_id=14, n_rings=12, n_sides=8,
                )
                # 3 Runed Broadside Cannons protruding from each hull flank!
                for cz_c in (-11.0, 0.0, 11.0):
                    buf.sculpt_capsule(sp(sg * 13.5, 3.0, cz_c), sp(sg * 20.5, 3.0, cz_c), 2.3, 1.85, M2, 15)
                    buf.sculpt_ellipsoid(sp(sg * 21.0, 3.0, cz_c), (1.3, 1.5, 1.5), M5, 16)
                # Twin Multi-Bladed Brass Aether Sky-Turbines mounted on midship sponsons!
                tc = sp(sg * 22.5, 4.0, -1.0)
                buf.add_toothed_gear_ring(tc, 6.2, 8.8, 1.6, 10, 4, M3, 18 if sg < 0 else 19, rot_mat=R_s @ rot_y(90.0), phase_rad=ang * 3.0)
                buf.sculpt_ellipsoid(tc, (4.2, 4.8, 4.8), M4, 20)

            # FIERCE ROARING WINGED GOLDEN DRAGON FIGUREHEAD BURSTING FROM THE BOW!
            dg_pts = [sp(0.0, 6.0, 26.0), sp(0.0, 12.5, 34.5), sp(0.0, 18.5, 39.5)]
            buf.add_spline_tube(dg_pts, [4.6, 3.6, 3.2], None, mat_id=M3, part_id=22, relief=sc.RELIEF_SCALES, n_rings=10, n_sides=10)
            dh = dg_pts[-1]
            buf.sculpt_ellipsoid(dh, (4.6, 4.2, 5.6), M3, 22)
            buf.sculpt_capsule(dh, (dh[0], dh[1] - 2.2, dh[2] + 6.8), 2.6, 1.0, M3, 22)
            for s_d in (-1.0, 1.0):
                buf.add_spline_tube([(dh[0] + s_d * 2.5, dh[1] + 2.5, dh[2]), (dh[0] + s_d * 7.0, dh[1] + 8.0, dh[2] - 4.5)], [1.4, 0.35], None, mat_id=M3, part_id=22, n_rings=6, n_sides=6)
                buf.sculpt_ellipsoid((dh[0] + s_d * 2.8, dh[1] + 1.2, dh[2] + 3.4), (1.1, 1.1, 1.1), M4, 23)
            # Long Slanted Bowsprit Spar extending above dragon figurehead
            buf.sculpt_capsule(sp(0.0, 11.0, 22.0), sp(0.0, 22.5, 42.0), 1.6, 0.75, M1, 24)

            # TOWERING MAINMAST, YARDARMS, CROW'S NEST & 2 CURVED WIND-BELLIED TATTERED SKY-PIRATE SAILS (ZERO OBB BOXES!)
            m_base = sp(0.0, 10.0, 0.0)
            m_mid = sp(0.0, 39.0, -0.5)
            m_top = sp(0.0, 61.0, -1.0)
            buf.add_spline_tube([m_base, m_mid, m_top], [2.4, 2.0, 1.2], None, mat_id=M1, part_id=25, relief=sc.RELIEF_BARK, n_rings=10, n_sides=8)
            # Wooden Crow's Nest Basket & Horizontal Yardarms!
            buf.add_lofted_shell([sp(0.0, 39.0, -0.5), sp(0.0, 44.5, -0.5)], lambda vt, th: (4.8 + 1.4 * vt, 4.8 + 1.4 * vt), M1, 26, n_rings=5, n_sides=14, rot_mat=R_s)
            buf.sculpt_capsule(sp(-24.0, 37.5, 0.5), sp(24.0, 37.5, 0.5), 1.2, 1.2, M1, 27)
            buf.sculpt_capsule(sp(-17.0, 56.0, 0.0), sp(17.0, 56.0, 0.0), 0.95, 0.95, M1, 27)
            # Wind-Bellied Curved Storm-Blue Mainsail (parabolic wind camber + tattered bottom hem + gold trim!)
            billow = 8.5 + math.sin(ang) * 2.0 + act_u * 2.8
            buf.add_billowing_cloth(
                [sp(-22.5, 37.2, 1.0), sp(0.0, 37.6, 1.5), sp(22.5, 37.2, 1.0)],
                [sp(-24.5, 16.5, 4.5), sp(0.0, 15.5, 5.5), sp(24.5, 16.5, 4.5)],
                M6, 28, relief=sc.RELIEF_BROCADE, belly=billow, belly_dir=(0.0, 0.0, 1.0),
                pleat_amp=1.2, pleat_freq=3, tatter_amp=0.18, seed=17, n_u=16, n_v=12, trim_mat=M7,
            )
            # Wind-Bellied Curved Cream Topsail above Crow's Nest!
            buf.add_billowing_cloth(
                [sp(-16.0, 55.6, 0.5), sp(0.0, 56.0, 1.0), sp(16.0, 55.6, 0.5)],
                [sp(-19.5, 42.5, 3.0), sp(0.0, 41.8, 4.0), sp(19.5, 42.5, 3.0)],
                M7, 29, belly=billow * 0.72, belly_dir=(0.0, 0.0, 1.0),
                pleat_amp=0.9, pleat_freq=2, tatter_amp=0.12, seed=31, n_u=14, n_v=10, trim_mat=M3,
            )
            # Streaming Crimson/Gold Pennant Flag whipping from Masthead!
            buf.add_spline_tube(
                [m_top, sp(math.sin(ang) * 3.0, 62.5, -10.0), sp(-math.sin(ang) * 4.0, 60.0, -21.0)],
                [2.2, 1.4, 0.3], [0.5, 0.4, 0.15], mat_id=M3, part_id=30, n_rings=8, n_sides=6,
            )

        # ==================================================================
        # #E4: MIRAGE SAND SPHINX AUREA (Anatomical Lioness Body + Striped Pharaoh Nemes + Multi-Feathered Falcon Wings!)
        # ==================================================================
        elif boss_id == "boss_e4_mirage_sand_sphinx":
            st = math.sin(ang) * 7.0 if anim == "move" else 0.0
            bob = 23.0 + abs(math.cos(ang)) * (2.6 if anim == "move" else 0.6)

            # Seamless Muscular Feline Lioness Spine Body (haunches -> lean waist -> broad chest, shared part_id=10!)
            lion_spine = [(0.0, bob + 3.0, -18.5), (0.0, bob + 3.8, -6.0), (0.0, bob + 2.2, 5.5), (0.0, bob + 6.5, 16.5)]
            buf.add_lofted_shell(
                lion_spine,
                lambda vt, th: (
                    max(4.0, 11.4 * math.sin(min(1.0, vt * 0.90 + 0.10) * math.pi * 0.88) * (1.10 - 0.22 * math.exp(-((vt - 0.48) * 4.2) ** 2.0))),
                    max(4.0, 10.6 * math.sin(min(1.0, vt * 0.90 + 0.10) * math.pi * 0.88)),
                ),
                M1, 10, relief=sc.RELIEF_BONE_VEIN, n_rings=18, n_sides=22, axis_mode="frenet",
            )
            # Articulated Muscular Lioness Legs, Jointed Paws & Razor Golden Claws (shared part_id=10!)
            for lx, lz, ph, is_f in ((-9.5, 13.5, 0.0, True), (9.5, 13.5, 3.14, True), (-9.8, -14.5, 3.14, False), (9.8, -14.5, 0.0, False)):
                sw = math.sin(ang + ph) * (7.5 if anim == "move" else 1.0)
                lf = max(0.0, math.cos(ang + ph)) * (4.5 if anim == "move" else 0.0) + (act_u * 8.5 if is_f else 0.0)
                hip = (lx, bob + 1.5, lz)
                knee = (lx * 1.08, bob - 8.5 + lf * 0.5, lz + (2.5 if is_f else -4.0) + sw * 0.45)
                paw = (lx * 1.05, max(3.0, 3.4 + lf * 0.85), lz + (4.5 if is_f else -0.5) + sw * 0.95)
                buf.add_spline_tube([hip, knee, paw], [5.4, 3.8, 3.4], [5.8, 4.0, 3.8], mat_id=M1, part_id=10, n_rings=12, n_sides=12)
                buf.sculpt_ellipsoid((paw[0], paw[1], paw[2] + 2.2), (4.0, 2.6, 5.0), M1, 10)
                # 3 Golden Lioness Claws on each paw
                for cx_c in (-1.9, 0.0, 1.9):
                    buf.sculpt_capsule((paw[0] + cx_c, paw[1] - 0.6, paw[2] + 5.8), (paw[0] + cx_c * 1.15, max(1.6, paw[1] - 1.4), paw[2] + 9.2), 0.95, 0.22, M3, 11)

            # Long S-Curved Lioness Tail with Golden Collar Ring & Tufted Tip!
            tw = math.sin(ang) * 5.0
            t_pts = [(0.0, bob + 5.5, -18.5), (tw, bob + 14.0, -27.5), (tw * 1.4, bob + 24.5, -24.0)]
            buf.add_spline_tube(t_pts, [2.2, 1.45, 1.1], None, mat_id=M1, part_id=12, n_rings=12, n_sides=8)
            buf.sculpt_ellipsoid(t_pts[-1], (3.4, 4.4, 3.4), M3, 13)

            # Wide Layered Jeweled Egyptian Usekh Collar & Golden Chest Scarab!
            buf.add_lofted_shell(
                [(0.0, bob + 5.0, 15.0), (0.0, bob + 14.0, 16.2), (0.0, bob + 20.5, 16.5)],
                lambda vt, th: (13.6 - 4.4 * vt, 11.2 - 3.6 * vt),
                M2, 14, relief=sc.RELIEF_NEMES_STRIPES, n_rings=10, n_sides=22,
            )
            buf.sculpt_ellipsoid((0.0, bob + 11.5, 25.4), (4.2, 4.8, 2.4), M4, 15)

            # Sculpted Regal Pharaoh Goddess Visage + Striped Blue-and-Gold Nemes Headdress + Rearing Uraeus Cobra!
            hc = (0.0, bob + 28.5, 17.5)
            buf.sculpt_ellipsoid(hc, (7.4, 8.6, 7.8), M1, 16)
            # Flaring Striped Lapis-and-Gold Pharaoh Nemes Headcloth & Draped Side Lappets!
            def _nemes_prof(vt: float, th: float) -> tuple[float, float]:
                # Wide flaring side-wings of Egyptian Nemes headdress!
                side_flare = 1.0 + 0.55 * (abs(math.cos(th)) ** 1.4) * (1.0 - abs(vt - 0.52) * 1.4)
                return (max(3.5, 10.6 * side_flare * (1.0 - 0.25 * vt)), max(3.5, 9.2 * (1.0 - 0.20 * vt)))

            buf.add_lofted_shell(
                [(hc[0], hc[1] - 11.5, hc[2] - 1.5), (hc[0], hc[1] + 0.5, hc[2] - 0.8), (hc[0], hc[1] + 10.2, hc[2] - 0.5)],
                _nemes_prof, M2, 17, relief=sc.RELIEF_NEMES_STRIPES, n_rings=14, n_sides=24,
                cutout_fn=lambda vt, th: (abs(math.atan2(math.sin(th - math.pi * 0.5), math.cos(th - math.pi * 0.5))) < 0.88) and (vt < 0.72),
                double_sided=True,
            )
            # Royal Golden Pharaoh Chin-Beard Ornament & Rearing Uraeus Golden Cobra on Brow!
            buf.sculpt_capsule((hc[0], hc[1] - 7.0, hc[2] + 6.4), (hc[0], hc[1] - 13.8, hc[2] + 7.2), 1.65, 1.15, M3, 18)
            buf.add_spline_tube(
                [(hc[0], hc[1] + 7.2, hc[2] + 6.2), (hc[0], hc[1] + 13.5, hc[2] + 8.8), (hc[0], hc[1] + 18.2, hc[2] + 6.5)],
                [1.8, 2.6, 1.4], [1.4, 1.6, 1.2], mat_id=M3, part_id=19, n_rings=9, n_sides=8,
            )
            buf.sculpt_ellipsoid((hc[0], hc[1] + 16.5, hc[2] + 8.2), (2.2, 2.6, 1.8), M5, 20)

            # GRAND MULTI-FEATHERED GOLDEN-TURQUOISE FALCON WINGS (Lush Overlapping Plumage Sweeping Laterally!)
            for sw in (-1.0, 1.0):
                fl = math.sin(ang + sw * 0.4) * 2.4 + act_u * 2.6
                buf.add_feathered_wing(
                    (sw * 9.5, bob + 14.0, 2.0),
                    (sw * 25.0, bob + 26.5 + fl * 0.6, -1.5),
                    (sw * 39.5, bob + 35.0 + fl * 0.8, -5.0),
                    side=sw, mat_covert=M7, mat_primary=M6, mat_tip=M4,
                    part_base=22 if sw < 0 else 30, spread=0.98 + act_u * 0.06, flap_z=fl,
                    n_feathers=9, feather_len=17.0, feather_width=3.2,
                    down_vec=(0.0, -0.88, -0.46),
                )

            def _e4_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _hc=hc) -> None:
                for se in (-1.0, 1.0):
                    sc.paint_glow_eye(albedo, emissive, rb, (_hc[0] + se * 3.0, _hc[1] + 0.8, _hc[2] + 7.6), (224, 255, 248), (52, 232, 214), w_px=2, h_px=1)
            post_fn = _e4_post

        # ==================================================================
        # #E5: SERAPHINA PRISM EMPRESS (Empress of Light — Scalloped 4-Lobe Monarch Butterfly Wings + Petal Gown!)
        # ==================================================================
        elif boss_id == "boss_e5_seraphina_prism_empress":
            hover = 28.0 + s * 3.2 + act_u * 3.0
            R_t = rot_y(math.sin(ang) * 8.0 + act_u * 14.0) @ rot_x(-4.0 + act_u * 7.0)

            def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_t @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(hover + v[1]), float(v[2]))

            # HUGE SCALLOPED 4-LOBED MONARCH / SWALLOWTAIL STAINED-GLASS BUTTERFLY WINGS (ZERO flat purple diamonds!)
            flap = math.sin(ang * 2.0) * 5.2 + act_u * 5.0
            for sw in (-1.0, 1.0):
                buf.add_monarch_stained_wing(
                    tp(sw * 5.0, 22.0, -6.0), side=sw, spread=1.0 + act_u * 0.08, flap_z=flap,
                    mat_vein=M8, mat_upper=M6, mat_lower=M7, mat_glow=M4 if sw < 0 else M5,
                    part_base=10 if sw < 0 else 20, scale=1.04,
                )

            # Graceful Feminine Hourglass Empress Gown (Multi-Tiered Scalloped Flower-Petal Skirt + Gold Brocade!)
            def _gown_prof(vt: float, th: float) -> tuple[float, float]:
                # Sweeping scalloped ruffled bell skirt (vt=0) -> slender cinched waist (vt=0.62) -> sculpted bodice (vt=1.0)
                if vt < 0.62:
                    u = vt / 0.62
                    r_b = 17.5 * ((1.0 - u) ** 1.15) + 5.2
                    scallop = 1.65 * (1.0 - u) * math.cos(th * 8.0 + ang * 0.5)
                    return (r_b + scallop, r_b * 0.88 + scallop)
                else:
                    u = (vt - 0.62) / 0.38
                    r_x = 5.2 + 3.6 * math.sin(u * math.pi * 0.85)
                    r_z = 4.6 + 2.8 * math.sin(u * math.pi * 0.85)
                    return (r_x, r_z)

            buf.add_lofted_shell(
                [tp(0.0, -14.0, 0.0), tp(0.0, 12.0, 0.5), tp(0.0, 29.0, 0.0)],
                _gown_prof, M3, 30, relief=sc.RELIEF_BROCADE, n_rings=22, n_sides=28, rot_mat=R_t,
            )
            # Overlapping Sculpted Outer Rose-Petal Peplum Flounces around Empress Waist!
            for pi in range(6):
                pa = pi * math.tau / 6.0 + 0.3
                ca, sa = math.cos(pa), math.sin(pa)
                buf.add_billowing_cloth(
                    [tp(ca * 5.0 - sa * 3.0, 12.0, sa * 5.0 + ca * 3.0), tp(ca * 5.5, 12.5, sa * 5.5), tp(ca * 5.0 + sa * 3.0, 12.0, sa * 5.0 - ca * 3.0)],
                    [tp(ca * 13.0 - sa * 4.5, -4.5, sa * 13.0 + ca * 4.5), tp(ca * 15.0, -8.5, sa * 15.0), tp(ca * 13.0 + sa * 4.5, -4.5, sa * 13.0 - ca * 4.5)],
                    M6 if pi % 2 == 0 else M7, 31 + (pi % 2), belly=1.8, belly_dir=(ca, 0.1, sa),
                    tatter_amp=0.14, seed=pi * 7 + 3, n_u=6, n_v=6, trim_mat=M2,
                )
            # Twin Long Flowing Ethereal Silk Ribbon Streamers trailing gracefully!
            for sr in (-1.0, 1.0):
                rw = math.sin(ang + sr) * 4.0
                buf.add_spline_tube(
                    [tp(sr * 7.5, 22.0, -2.0), tp(sr * 18.0 + rw, 14.0, -8.0), tp(sr * 24.0 - rw, -2.0, -14.0), tp(sr * 18.0 + rw, -17.0, -16.0)],
                    [2.4, 2.0, 1.4, 0.45], [0.6, 0.5, 0.35, 0.15], mat_id=M2, part_id=34, n_rings=14, n_sides=6,
                )

            # Graceful Slender Arms + Floating Prismatic Sun-Lance Rapier!
            for sa in (-1.0, 1.0):
                sh = tp(sa * 9.0, 26.0, 0.0)
                el = tp(sa * 14.5, 19.5 + act_u * 4.0, 4.5)
                hd = tp(sa * (18.0 - act_u * 5.0), 21.0 + act_u * 9.0, 12.5 + act_u * 8.0)
                buf.add_spline_tube([sh, el, hd], [2.4, 2.0, 1.8], None, mat_id=M1, part_id=36 if sa < 0 else 37, n_rings=9, n_sides=8)
                if sa > 0:
                    tip_r = tp(26.0 - act_u * 28.0, 34.0 + act_u * 8.0, 26.0 + act_u * 12.0)
                    buf.add_ornate_blade(hd, tip_r, width=3.2, thickness=1.25, mat_blade=M4, mat_fuller=M5, mat_guard=M2, part_id=38, side_hint=(0.0, 1.0, 0.0), guard_span=2.0)

            # Serene Sculpted Feminine Empress Head, Cascading Flowing Golden-Pearl Hair & 7-Spire Sunburst Crown!
            hc = tp(0.0, 37.5, 1.2)
            buf.sculpt_ellipsoid(hc, (6.4, 7.4, 6.6), M1, 40, local_rot=R_t)
            # Lush Flowing Back-Hair Silk Drape + Layered Sculpted Hair Locks cascading behind shoulders!
            buf.add_billowing_cloth(
                [tp(-5.5, 41.0, -2.2), tp(0.0, 42.5, -3.2), tp(5.5, 41.0, -2.2)],
                [tp(-9.5, 19.5, -9.5), tp(0.0, 18.0, -11.0), tp(9.5, 19.5, -9.5)],
                M1, 41, belly=2.4, pleat_amp=1.1, pleat_freq=3, tatter_amp=0.16, seed=19, n_u=10, n_v=8,
            )
            for hi in (-2, -1, 0, 1, 2):
                hx = hi * 3.0
                hw = math.sin(ang + hi * 0.7) * 2.5
                buf.add_spline_tube(
                    [(hc[0] + hx * 0.8, hc[1] + 5.5, hc[2] - 2.0), (hc[0] + hx * 1.6 + hw, hc[1] - 4.0, hc[2] - 6.5), (hc[0] + hx * 2.2 - hw, hc[1] - 18.0, hc[2] - 10.5)],
                    [2.8, 2.6, 0.9], [1.8, 1.6, 0.6], mat_id=M1, part_id=41, n_rings=10, n_sides=8,
                )
            # 7-Spire Golden Sunburst Tiara & Radiant Solar Halo behind Crown!
            buf.add_crown_filigree((hc[0], hc[1] + 4.8, hc[2]), 6.8, 11.5, 7, M2, M3, M5, 42, rot_mat=R_t)
            buf.add_toothed_gear_ring((hc[0], hc[1] + 3.5, hc[2] - 6.2), 10.2, 12.6, 1.1, 14, 0, M5, 47, rot_mat=R_t, phase_rad=ang)

            def _e5_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _hc=hc, _Rt=R_t) -> None:
                for se in (-1.0, 1.0):
                    sc.paint_glow_eye(albedo, emissive, rb, (_hc[0] + se * 2.6, _hc[1] + 0.6, _hc[2] + 6.4), (226, 255, 255), (62, 224, 255), w_px=2, h_px=1, head_rot=_Rt)
            post_fn = _e5_post

        # ==================================================================
        # #E6: PUMPKIN DREADLORD SAMHAIN (Heroic Nightmare Cavalry + Ribbed Jack-o'-Lantern + Bat Soul-Scythe!)
        # ==================================================================
        elif boss_id == "boss_e6_pumpkin_dreadlord_samhain":
            rear = act_u * 13.0
            bob = 25.0 + abs(math.cos(ang)) * (3.0 if anim == "move" else 0.7)
            R_h = rot_x(-rear)

            def hp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_h @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(bob + v[1]), float(v[2]))

            # 1. ANATOMICAL SKELETAL-BARDED DREAD WARHORSE (seamless equine barrel + arched stallion neck, shared part_id=10!)
            h_spine = [hp(0.0, 1.5, -18.5), hp(0.0, 2.5, -5.5), hp(0.0, 1.5, 7.5), hp(0.0, 5.5, 17.5)]
            buf.add_lofted_shell(
                h_spine,
                lambda vt, th: (
                    max(4.0, 10.6 * math.sin(min(1.0, vt * 0.90 + 0.10) * math.pi * 0.88)),
                    max(4.0, 11.4 * math.sin(min(1.0, vt * 0.90 + 0.10) * math.pi * 0.88)),
                ),
                M1, 10, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=20, axis_mode="frenet",
            )
            # Glowing Emerald Skeletal Ribs visible through horse flank barding!
            for r_z in (-7.5, -2.0, 3.5, 9.0):
                for sr in (-1.0, 1.0):
                    buf.add_spline_tube(
                        [hp(sr * 8.0, 6.5, r_z), hp(sr * 10.8, 1.5, r_z), hp(sr * 7.2, -3.5, r_z)],
                        [1.15, 1.25, 0.9], None, mat_id=M4, part_id=11, n_rings=7, n_sides=6,
                    )
            # Muscular Arched Stallion Neck -> Horned Gothic Skull-Chamfron Horse Head!
            h_neck = [hp(0.0, 6.5, 15.0), hp(0.0, 17.5, 22.5), hp(0.0, 25.0, 24.5)]
            buf.add_spline_tube(h_neck, [7.6, 5.6, 4.6], [8.2, 6.4, 5.2], mat_id=M1, part_id=10, n_rings=12, n_sides=14)
            hh = h_neck[-1]
            buf.sculpt_ellipsoid(hh, (5.4, 5.8, 7.2), M6, 12, local_rot=R_h)
            buf.add_spline_tube([hh, (hh[0], hh[1] - 4.2, hh[2] + 7.2), (hh[0], hh[1] - 8.2, hh[2] + 12.2)], [4.4, 3.2, 2.2], [4.0, 2.8, 2.0], mat_id=M6, part_id=12, n_rings=8, n_sides=10)
            for se in (-1.0, 1.0):
                buf.sculpt_ellipsoid((hh[0] + se * 3.8, hh[1] + 0.5, hh[2] + 5.2), (1.7, 1.5, 1.6), M4, 13)
                buf.add_spline_tube([(hh[0] + se * 3.0, hh[1] + 4.5, hh[2] - 0.5), (hh[0] + se * 7.2, hh[1] + 10.5, hh[2] - 3.5)], [1.5, 0.35], None, mat_id=M6, part_id=12, n_rings=6, n_sides=6)
            # Billowing Emerald Soulfire Horse Mane & Tail!
            for mi in range(4):
                u = mi / 3.0
                pm = hp(0.0, 11.5 + u * 13.0, 14.5 + u * 8.0)
                buf.add_spline_tube([pm, (pm[0] + math.sin(ang + mi) * 2.5, pm[1] + 5.5, pm[2] - 8.5)], [2.8, 0.5], None, mat_id=M4, part_id=14, n_rings=6, n_sides=6)
            buf.add_spline_tube([hp(0.0, 4.5, -18.5), hp(math.sin(ang) * 4.0, 10.0, -28.0), hp(-math.sin(ang) * 5.0, 2.0, -34.5)], [3.6, 4.8, 0.9], None, mat_id=M4, part_id=15, n_rings=10, n_sides=8)

            # 4 Articulated Galloping Nightmare Horse Legs + Blazing Emerald Soulfire Fetlocks!
            for lx, lz, ph, is_f in ((-8.6, 13.0, 0.0, True), (8.6, 13.0, 3.14, True), (-9.0, -14.5, 3.14, False), (9.0, -14.5, 0.0, False)):
                sw = math.sin(ang + ph) * (8.5 if anim == "move" else 1.2)
                lf = max(0.0, math.cos(ang + ph)) * (5.2 if anim == "move" else 0.0) + (act_u * 13.5 if is_f else 0.0)
                hip = hp(lx, -0.5, lz)
                knee = hp(lx * 1.06, -9.5 + lf * 0.5, lz + (2.5 if is_f else -4.0) + sw * 0.45)
                hoof = (lx * 1.04, max(2.4, 3.0 + lf * 0.90), lz + (3.2 if is_f else -0.5) + sw * 1.05)
                buf.add_spline_tube([hip, knee, hoof], [4.8, 3.1, 2.6], [5.2, 3.3, 2.8], mat_id=M1, part_id=10, n_rings=12, n_sides=10)
                buf.sculpt_ellipsoid((hoof[0], hoof[1] + 2.5, hoof[2] - 1.5), (3.0, 3.4, 3.2), M4, 16)

            # 2. IMPOSING SPIKE-ARMORED HEADLESS CAVALIER RIDER + TATTERED CRIMSON WAR-CLOAK!
            ry_base = bob + 14.0
            buf.add_lofted_shell(
                [(0.0, ry_base, -2.5), (0.0, ry_base + 11.5, -2.0), (0.0, ry_base + 23.0, -2.5)],
                lambda vt, th: (8.4 + 4.4 * math.sin(vt * math.pi * 0.78), 7.2 + 3.2 * math.sin(vt * math.pi * 0.80)),
                M1, 20, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=20,
            )
            # Blazing Emerald Soulfire Erupting from Headless Collar Stump!
            buf.sculpt_ellipsoid((0.0, ry_base + 25.5, -2.2), (5.2, 7.2 + s * 1.5, 5.0), M4, 21)
            # Tattered Burgundy-Crimson Cavalry War-Cloak billowing behind rider!
            buf.add_billowing_cloth(
                [(-13.5, ry_base + 21.5, -8.0), (0.0, ry_base + 22.5, -9.0), (13.5, ry_base + 21.5, -8.0)],
                [(-20.0, ry_base - 6.0, -24.5), (0.0, ry_base - 8.5, -28.0), (20.0, ry_base - 6.0, -24.5)],
                M2, 22, belly=5.5, pleat_amp=1.8, pleat_freq=3, tatter_amp=0.25, seed=41, trim_mat=M6,
            )
            for s_p in (-1.0, 1.0):
                buf.sculpt_ellipsoid((s_p * 14.2, ry_base + 20.5, -2.0), (6.6, 5.2, 6.2), M1, 23, relief=sc.RELIEF_FLUTED_ARMOR)
                buf.add_spline_tube([(s_p * 14.5, ry_base + 23.0, -2.0), (s_p * 20.5, ry_base + 29.5, -4.0)], [2.0, 0.35], None, mat_id=M6, part_id=23, n_rings=6, n_sides=6)

            # Left Gauntlet Hoisting a DEEPLY 10-RIBBED CARVED GRINNING JACK-O'-LANTERN!
            hd_l = (-19.5, ry_base + 26.5 + act_u * 7.0, 6.5 + act_u * 6.0)
            buf.add_spline_tube([(-14.0, ry_base + 18.0, -2.0), (-20.0, ry_base + 18.5, 2.5), hd_l], [3.6, 3.2, 3.0], None, mat_id=M1, part_id=25, n_rings=9, n_sides=10)
            pk_c = (hd_l[0] - 1.0, hd_l[1] + 9.5, hd_l[2] + 1.5)
            # Authentic 10-Ribbed Fluted Pumpkin Shell!
            buf.add_lofted_shell(
                [(pk_c[0], pk_c[1] - 8.2, pk_c[2]), (pk_c[0], pk_c[1], pk_c[2]), (pk_c[0], pk_c[1] + 8.2, pk_c[2])],
                lambda vt, th: (
                    max(1.5, 9.8 * (math.sin(min(1.0, vt * 0.92 + 0.08) * math.pi) ** 0.65) * (1.0 + 0.11 * math.cos(th * 10.0))),
                    max(1.5, 9.5 * (math.sin(min(1.0, vt * 0.92 + 0.08) * math.pi) ** 0.65) * (1.0 + 0.11 * math.cos(th * 10.0))),
                ),
                M3, 26, n_rings=14, n_sides=28,
            )
            # Curled Green Pumpkin Vine Stem atop Jack-o'-Lantern!
            buf.add_spline_tube([(pk_c[0], pk_c[1] + 7.5, pk_c[2]), (pk_c[0] + 1.8, pk_c[1] + 12.2, pk_c[2] - 1.0), (pk_c[0] + 4.8, pk_c[1] + 13.8, pk_c[2] + 1.5)], [1.7, 1.2, 0.5], None, mat_id=M7, part_id=27, n_rings=8, n_sides=8)

            # Right Gauntlet Wielding Colossal Curved Bat-Winged Emerald Soul-Reaper Scythe!
            hd_r = (17.5 - act_u * 8.0, ry_base + 15.0 + act_u * 10.0, 5.5 + act_u * 9.0)
            buf.add_spline_tube([(14.0, ry_base + 18.0, -2.0), (19.5, ry_base + 14.5, 2.0), hd_r], [3.6, 3.2, 3.0], None, mat_id=M1, part_id=28, n_rings=9, n_sides=10)
            sh_b = (hd_r[0] + 5.5, ry_base - 8.0, hd_r[2] - 4.0)
            sh_t = (hd_r[0] - act_u * 10.0, ry_base + 42.0 + act_u * 4.0, hd_r[2] + 6.5 + act_u * 8.0)
            buf.add_spline_tube([sh_b, hd_r, sh_t], [1.6, 1.8, 2.1], None, mat_id=M6, part_id=29, n_rings=10, n_sides=8)
            # Sweeping Curved Crescent Emerald Soul-Reaper Scythe Blade
            b1 = (sh_t[0] - 9.0, sh_t[1] + 5.5, sh_t[2] + 4.0)
            b2 = (sh_t[0] - 20.5, sh_t[1] + 1.5, sh_t[2] + 8.5)
            b_tip = (sh_t[0] - 26.5, sh_t[1] - 10.5, sh_t[2] + 11.0)
            buf.add_spline_tube([sh_t, b1, b2, b_tip], [2.4, 2.2, 1.5, 0.3], [1.3, 1.2, 0.85, 0.2], mat_id=M6, part_id=30, n_rings=12, n_sides=8)
            buf.add_spline_tube(
                [(sh_t[0] - 1.5, sh_t[1] - 3.2, sh_t[2] + 1.0), (b1[0], b1[1] - 3.8, b1[2] + 0.8), (b2[0] + 1.2, b2[1] - 3.0, b2[2] + 0.5), b_tip],
                [1.8, 1.9, 1.3, 0.22], [0.8, 0.8, 0.5, 0.15], mat_id=M4, part_id=30, n_rings=12, n_sides=6,
            )

            def _e6_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _pk=pk_c) -> None:
                # Paint blazing carved Jack-o'-Lantern triangular eyes & jagged grin right onto pumpkin ribs!
                for se in (-1.0, 1.0):
                    sc.paint_glow_eye(albedo, emissive, rb, (_pk[0] + se * 3.4, _pk[1] + 2.0, _pk[2] + 9.2), (255, 250, 200), (255, 160, 28), w_px=2, h_px=2)
                fwd = rb.to_cam((0.0, 0.0, 1.0))
                if float(fwd[2]) > 0.10:
                    gx, gy, _ = sc.project_to_px(rb, (_pk[0], _pk[1] - 2.6, _pk[2] + 9.4))
                    for dx_g in range(-4, 5):
                        dy_g = 1 if (dx_g % 2 == 0) else 0
                        for oy in (0, 1):
                            xx, yy = gx + dx_g, gy + dy_g + oy
                            if 0 <= xx < rb.w and 0 <= yy < rb.h and rb.mat[yy, xx] == M3:
                                albedo[yy, xx] = (255, 232, 128, 255)
                                emissive[yy, xx] = (255, 168, 36, 255)
            post_fn = _e6_post

        # ==================================================================
        # #E7: OMEGA CHRONOS PRIME (Sleek Gundam/Valkyrie Mecha Seraph + 6 Funnel-Wing Binders + Dual Phase Blades!)
        # ==================================================================
        else:
            hover = 31.0 + s * 2.6 + act_u * 2.5
            R_t = rot_y(math.sin(ang) * 9.0 + act_u * 18.0) @ rot_x(5.0 + act_u * 8.0)

            def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_t @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(hover + v[1]), float(v[2]))

            # Interlocking Counter-Spinning Toothed Golden Spacetime Gyro Gears behind Back!
            buf.add_toothed_gear_ring(tp(0.0, 19.0, -7.5), 18.0, 21.8, 1.6, 16, 4, M3, 10, rot_mat=R_t @ rot_x(24.0), phase_rad=ang * 2.0)
            buf.add_toothed_gear_ring(tp(0.0, 19.0, -7.5), 14.5, 17.5, 1.3, 12, 0, M4, 11, rot_mat=R_t @ rot_y(42.0) @ rot_x(-28.0), phase_rad=-ang * 2.0)

            # 6 ARTICULATED WING-FUNNEL FIN-BINDERS WITH DEPLOYED PLASMA FEATHER BLADES!
            for sw in (-1.0, 1.0):
                for bi, (by, bx, bm) in enumerate(((30.5, 34.0, M4), (19.0, 38.0, M5), (7.5, 30.0, M4))):
                    p0 = tp(sw * 13.5, by - 3.5, -7.5)
                    p_mid = tp(sw * (bx * 0.65), by + 6.0 - bi * 2.0, -11.5)
                    p1 = tp(sw * (bx + act_u * 3.5), by + 12.5 - bi * 3.5, -13.5 + act_u * 10.0)
                    # Sleek Armored Titanium Funnel Pod Housing
                    buf.add_spline_tube([p0, p_mid, p1], [3.6, 4.2, 1.4], [1.6, 1.8, 0.8], mat_id=M2, part_id=12 + bi, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=10)
                    # Deployed Selective Plasma Energy Feather Blade extending from binder tip!
                    p_pl = (p1[0] + sw * 9.5, p1[1] + 3.5 - bi * 2.5, p1[2] - 2.0)
                    buf.add_spline_tube([p_mid, p1, p_pl], [1.4, 1.8, 0.25], [0.7, 0.85, 0.15], mat_id=bm, part_id=16 + bi, n_rings=8, n_sides=6)

            # Sleek Articulated Gundam-Style Mecha Legs (tapered armored thighs, swept knee-fins & thruster sabatons!)
            for sx, ph in ((-8.2, 0.0), (8.2, 2.2)):
                pb = 20 if sx < 0 else 23
                hip = tp(sx * 0.90, -2.0, 0.0)
                knee = tp(sx * 1.12, -13.5, 4.2 + math.sin(ang + ph) * 2.0)
                foot = tp(sx * 1.02, -26.5, -2.5 + math.sin(ang + ph) * 2.0)
                buf.add_spline_tube([hip, knee], [4.8, 3.8], [5.2, 4.2], mat_id=M2, part_id=pb, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=12)
                buf.add_spline_tube([knee, foot], [4.2, 3.6], [4.8, 4.4], mat_id=M1, part_id=pb + 1, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=12)
                # Swept Angular Mecha Knee-Blade Fin & High-Heel Thruster Foot!
                buf.add_spline_tube([(knee[0], knee[1] - 3.0, knee[2] + 4.5), (knee[0], knee[1] + 4.5, knee[2] + 6.5)], [2.2, 0.55], [1.4, 0.35], mat_id=M3, part_id=pb + 1, n_rings=6, n_sides=8)
                buf.sculpt_ellipsoid((foot[0], foot[1] - 1.0, foot[2] + 3.2), (3.4, 2.6, 6.0), M2, pb + 2)

            # Sculpted Layered Titanium Mecha Torso over Inner Mechanical Frame + Glowing Chrono-Reactor Core!
            buf.add_lofted_shell(
                [tp(0.0, -4.0, 0.0), tp(0.0, 12.0, 0.5), tp(0.0, 26.5, 0.0)],
                lambda vt, th: (8.4 + 7.2 * (math.sin(vt * math.pi * 0.76) ** 0.85), 7.0 + 4.2 * math.sin(vt * math.pi * 0.78)),
                M2, 26, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=22, rot_mat=R_t,
            )
            # Exposed Dark Inner Actuator Waist & Flared Vernier Skirt Thrusters
            buf.add_lofted_shell([tp(0.0, -3.5, 0.0), tp(0.0, 4.5, 0.0)], lambda vt, th: (7.8, 6.8), M6, 27, n_rings=6, n_sides=16, rot_mat=R_t)
            buf.sculpt_ellipsoid(tp(0.0, 16.5, 10.6), (4.6 + act_u * 1.2, 5.2 + act_u * 1.2, 2.8), M4, 28, local_rot=R_t)
            # Layered Swept Gundam Shoulder Armor Binders with Golden Intake Vents!
            for sp_o in (-1.0, 1.0):
                pid = 29 if sp_o < 0 else 30
                buf.add_spline_tube(
                    [tp(sp_o * 11.0, 23.5, 0.0), tp(sp_o * 19.5, 26.5, -1.0), tp(sp_o * 25.5, 29.5, -2.5)],
                    [6.6, 5.8, 2.2], [6.2, 5.4, 2.0], mat_id=M2, part_id=pid, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=12,
                )
                buf.add_spline_tube([tp(sp_o * 12.5, 22.0, 8.2), tp(sp_o * 4.5, 11.5, 10.6)], [1.6, 1.2], None, mat_id=M3, part_id=pid, n_rings=7, n_sides=8)

            # Cyber-Valkyrie Mecha Head with Sculpted Faceplate, Crimson V-Visor & Swept Golden V-Fin Antennae!
            hc = tp(0.0, 34.5, 1.5)
            buf.sculpt_ellipsoid(hc, (7.0, 7.6, 7.4), M2, 32, local_rot=R_t, relief=sc.RELIEF_FLUTED_ARMOR)
            buf.sculpt_ellipsoid((hc[0], hc[1] + 0.4, hc[2] + 6.4), (5.2, 1.7, 2.0), M5, 33, local_rot=R_t)
            buf.sculpt_ellipsoid((hc[0], hc[1] + 3.2, hc[2] + 6.8), (1.8, 2.2, 1.4), M3, 34, local_rot=R_t)
            for sh_o in (-1.0, 1.0):
                buf.add_spline_tube(
                    [(hc[0] + sh_o * 1.8, hc[1] + 3.6, hc[2] + 6.5), (hc[0] + sh_o * 11.0, hc[1] + 11.5, hc[2] + 2.5), (hc[0] + sh_o * 17.5, hc[1] + 19.5, hc[2] - 2.5)],
                    [2.0, 1.5, 0.35], [1.1, 0.9, 0.25], mat_id=M3, part_id=34, n_rings=9, n_sides=8,
                )

            # Articulated Mecha Arms & Dual Fullered High-Frequency Phase Greatswords (Left: Void-Crimson, Right: Chrono-Cyan)!
            for is_r in (False, True):
                sa = 1.0 if is_r else -1.0
                bm = M4 if is_r else M5
                sh = tp(sa * 17.5, 21.0, 0.0)
                el = tp(sa * 20.0, 14.5, 5.0)
                hd = tp(sa * (18.5 - act_u * 13.0), 10.5 + act_u * 6.0, 11.5 + act_u * 11.5)
                buf.add_spline_tube([sh, el, hd], [3.8, 3.2, 3.6], None, mat_id=M1, part_id=36 if is_r else 37, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=10)
                tip = tp(sa * (24.5 - act_u * 30.0), 5.0 + act_u * 14.0, 29.0 + act_u * 13.0)
                buf.add_ornate_blade(hd, tip, width=4.2, thickness=1.55, mat_blade=M2, mat_fuller=bm, mat_guard=M3, part_id=38 if is_r else 39, side_hint=(0.0, 1.0, 0.0), guard_span=1.7)

        # Project this action column's SculptScene across all 24 camera angles (8 Yaw x 3 Pitch)!
        for r_idx, pitch_deg, yaw in views:
            foot_row = 21.0 if pitch_deg > 20.0 else (17.5 if pitch_deg < 0.0 else 14.5)
            if boss_id == "boss_e1_sakura_stag_kami":
                foot_row = 16.5 if pitch_deg > 20.0 else (17.5 if pitch_deg < 0.0 else 14.0)
            elif boss_id in ("boss_e4_mirage_sand_sphinx", "boss_e6_pumpkin_dreadlord_samhain"):
                foot_row = 22.0 if pitch_deg > 20.0 else (18.0 if pitch_deg < 0.0 else 14.0)
            rbuf = sc.SculptBuffer(fw, fh, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row)
            rbuf.set_camera_yaw(yaw)
            buf.render_to(rbuf)
            a, n, e = sc.shade_sculpt_buffer(
                rbuf, ramps,
                emissive_mats=emi_mats,
                spec_mat_ids=spec_mats,
                outline_ink=outline,
                pattern_swaps=pattern_swaps,
                post_paint_fn=post_fn,
            )
            alb_s.paste(a, (c_idx * fw, r_idx * fh))
            nrm_s.paste(n, (c_idx * fw, r_idx * fh))
            emi_s.paste(e, (c_idx * fw, r_idx * fh))

    return alb_s, nrm_s, emi_s, fw, fh
