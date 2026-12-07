"""
Handcrafted True 2D3D / HD-2D Sculptural Builders for All 11 Campaign Story Bosses:
  #S1 Gelora, #S2 Orbis, #S3 Ossian, #S4 Vespera, #S5 Ouroboros,
  #S7 Vulcanus, #S8 Castor & Pollux, #S9 Sylvanus, #S10 Thalassor,
  #S11 Solaris, #S12 Aetherion.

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


def _sculpt_lotus_petal(
    buf: sc.SculptScene,
    base: tuple[float, float, float],
    angle_rad: float,
    tilt_rad: float,
    length: float,
    width: float,
    mat_id: int,
    part_id: int,
) -> None:
    """Curved cupped 3D lotus petal mesh with smooth Phong normals (zero flat triangles!)."""
    ca, sa = math.cos(angle_rad), math.sin(angle_rad)
    rad_dir = np.array([ca, 0.0, sa], dtype=np.float32)
    tan_dir = np.array([-sa, 0.0, ca], dtype=np.float32)
    up_dir = np.array([0.0, 1.0, 0.0], dtype=np.float32)
    b = np.asarray(base, dtype=np.float32)

    n_v, n_u = 6, 5
    verts = np.zeros((n_v * n_u, 3), dtype=np.float32)
    v_uvw = np.zeros_like(verts)
    for iv in range(n_v):
        v = iv / float(n_v - 1)
        # Graceful cupped upward curl
        r_dist = math.sin(v * math.pi * 0.65) * length * math.sin(tilt_rad) + v * length * 0.35 * math.sin(tilt_rad)
        y_dist = v * length * math.cos(tilt_rad) + math.sin(v * math.pi) * (length * 0.22)
        w_v = width * (math.sin(v * math.pi) ** 0.72)
        for iu in range(n_u):
            u = (iu / float(n_u - 1)) * 2.0 - 1.0  # -1..1
            cup = (1.0 - u * u) * (width * 0.30) * math.sin(v * math.pi)
            p = b + rad_dir * (r_dist + cup) + up_dir * y_dist + tan_dir * (u * w_v)
            verts[iv * n_u + iu] = p
            v_uvw[iv * n_u + iu] = (v * 14.0, u * 6.0, angle_rad * 3.0)

    tris = []
    for iv in range(n_v - 1):
        for iu in range(n_u - 1):
            a = iv * n_u + iu
            tris.append((a, a + 1, a + n_u + 1))
            tris.append((a, a + n_u + 1, a + n_u))
    t_arr = np.asarray(tris, dtype=np.int32)
    vn = sc._compute_smooth_vertex_normals(verts, t_arr)
    buf.add_smooth_mesh(verts, t_arr, vn, mat_id, part_id, relief=sc.RELIEF_BROCADE, v_uvw=v_uvw, double_sided=True)


def bake_story_boss(boss_id: str) -> tuple[Image.Image, Image.Image, Image.Image, int, int]:
    """Bake any of the 11 Campaign Story Bosses at full 128x128 (12 cols x 24 views)."""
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

    if boss_id == "boss_s1_prism_slime_emperor":
        ramps = {
            M1: make_6tone_ramp("#093d30", "#126e52", "#22ad75", "#4ee394", "#9effc6", "#e6fff0"),  # Translucent Jewel Emerald Gel
            M2: make_6tone_ramp("#0d2c2e", "#195252", "#2b827d", "#4eb5ac", "#8ae6dc", "#cffcf6"),  # Royal Aqua Drip Base
            M3: gold,                                                                                # Imperial Filigree Gold Crown
            M4: make_6tone_ramp("#24c8ff", "#76ecff", "#c8fbff", "#f2ffff", "#ffffff", "#ffffff"),  # Selective Prism Crown Gems
            M5: make_6tone_ramp("#e08a1b", "#ffbc38", "#ffe47a", "#fffad4", "#ffffff", "#ffffff"),  # Inner Suspended Relic Heart
            M6: crimson,                                                                             # Velvet Crown Cushion & Royal Ruff
            M7: make_6tone_ramp("#115946", "#1d8768", "#36b88e", "#6ae6b8", "#aefad8", "#e2fff0"),  # Refracted Inner Sword Silhouette
        }
        emi_mats = {M4: ((216, 250, 255), (58, 220, 255)), M5: ((255, 244, 192), (255, 192, 52))}
        spec_mats = {M1, M3, M4, M5}
        outline = (10, 24, 22)
    elif boss_id == "boss_s2_astral_watcher_oculus":
        ramps = {
            M1: make_6tone_ramp("#4a2e12", "#7e501e", "#b87c32", "#e6ae54", "#ffdb8c", "#fff5d4"),  # Engraved Antique Brass Astrolabe Shell
            M2: make_6tone_ramp("#38284f", "#5e4680", "#8c70b0", "#b8a0d9", "#dfd0f5", "#f7f0ff"),  # Veined Cosmic Sclera Flesh
            M3: gold,                                                                                # Toothed Gold Gyroscope Gears
            M4: make_6tone_ramp("#9e22ff", "#d26eff", "#f0b8ff", "#fcf0ff", "#ffffff", "#ffffff"),  # Pupil Flare Core
            M5: make_6tone_ramp("#36d8ff", "#84efff", "#d4fbff", "#ffffff", "#ffffff", "#ffffff"),  # Starlight Slit & Eyestalk Tips
            M6: make_6tone_ramp("#1f0d45", "#3b1b78", "#612eb8", "#9158eb", "#c49cff", "#ebd9ff"),  # Deep Nebula Iris Ring
            M7: make_6tone_ramp("#2b1130", "#4f2057", "#7d3587", "#ad57b8", "#d98be3", "#f7c7fc"),  # Writhing Beholder Optic Tentacles
        }
        emi_mats = {M4: ((246, 220, 255), (180, 58, 255)), M5: ((220, 252, 255), (62, 214, 255))}
        spec_mats = {M1, M2, M3, M6}
    elif boss_id == "boss_s3_warden_graveknight":
        ramps = {
            M1: make_6tone_ramp("#1c252b", "#303f47", "#4c626b", "#708a94", "#9db8c2", "#cfe2e8"),  # Fluted Crypt-Stone Plate
            M2: make_6tone_ramp("#143326", "#22573e", "#368058", "#55b079", "#85d9a4", "#bcf5ce"),  # Graveyard Moss Drapes
            M3: make_6tone_ramp("#523a18", "#876026", "#bd8b3c", "#e8b95f", "#ffe39e", "#fff7d9"),  # Cathedral Bronze Trim & Cross
            M4: obsidian,                                                                            # Tattered Burial Shroud & Iron
            M5: make_6tone_ramp("#22d4e6", "#6cf2ff", "#c4fcff", "#f2ffff", "#ffffff", "#ffffff"),  # Soul-Lantern Core & Scythe Edge
            M6: make_6tone_ramp("#5c554d", "#8c8376", "#bdb3a2", "#e3dac8", "#f7f2e6", "#ffffff"),  # Anatomical Skull & Ribcage Bone
        }
        emi_mats = {M5: ((214, 254, 255), (52, 222, 255))}
        spec_mats = {M1, M3, M6}
    elif boss_id == "boss_s4_vespera_matriarch":
        ramps = {
            M1: obsidian,                                                                            # Gleaming Chitin Obsidian
            M2: make_6tone_ramp("#7d4d0e", "#bf7a15", "#f0aa26", "#ffd452", "#fff2a6", "#ffffff"),  # Honey-Gold Chitin Bands
            M3: gold,                                                                                # Royal Fuzz Ruff & Crown
            M4: make_6tone_ramp("#3ee662", "#8cff88", "#d4ffc2", "#f5ffeb", "#ffffff", "#ffffff"),  # Selective Venom & Wing Veins
            M5: make_6tone_ramp("#e69c18", "#ffd03e", "#fff092", "#fffce0", "#ffffff", "#ffffff"),  # Faceted Compound Eyes & Stinger
            M6: make_6tone_ramp("#124f28", "#1f803e", "#38b55d", "#6ce386", "#aefcc0", "#e4ffea"),  # Stained-Glass Upper Wings
            M7: make_6tone_ramp("#6b400b", "#a66714", "#db9122", "#ffc24c", "#ffe69c", "#fff8db"),  # Stained-Glass Lower Wings
        }
        emi_mats = {M4: ((226, 255, 204), (96, 240, 88)), M5: ((255, 244, 182), (255, 192, 42))}
        pattern_swaps = {sc.RELIEF_CHITIN: M2}
        spec_mats = {M1, M2, M3, M6, M7}
    elif boss_id == "boss_s5_abyssal_wyrm_ouroboros":
        ramps = {
            M1: obsidian,                                                                            # Abyssal Obsidian Head Armor
            M2: make_6tone_ramp("#14203d", "#243a69", "#3c5e9e", "#6089d1", "#92b9f7", "#cee3ff"),  # Imbricated Sapphire Dragon Scales
            M3: steel,                                                                               # Articulated Belly Plates & Fangs
            M4: make_6tone_ramp("#22b8ff", "#6ae0ff", "#c0f5ff", "#edfcff", "#ffffff", "#ffffff"),  # Glowing Cyan Dorsal Rays & Eyes
            M5: make_6tone_ramp("#8438ff", "#b878ff", "#e2c4ff", "#f8f0ff", "#ffffff", "#ffffff"),  # Amethyst Crusher Vortex Maw
            M6: gold,                                                                                # Swept Wyrm Horns & Jaw Claws
            M7: make_6tone_ramp("#0d3d5c", "#186491", "#2c92c7", "#59c0ed", "#9be2ff", "#d9f6ff"),  # Scalloped Sea-Wyrm Fin Webbing
        }
        emi_mats = {M4: ((220, 250, 255), (50, 198, 255)), M5: ((240, 220, 255), (154, 82, 255))}
        spec_mats = {M1, M2, M3, M6}
    elif boss_id == "boss_s7_magma_bastion_vulcan":
        ramps = {
            M1: make_6tone_ramp("#15111a", "#282030", "#42364a", "#63536e", "#8e7b99", "#bfaeca"),  # Cracked Tectonic Basalt Rock
            M2: make_6tone_ramp("#2e1e20", "#523538", "#7d5257", "#a8747a", "#d19da3", "#f0d2d5"),  # Forged Iron Grates & Chains
            M3: gold,                                                                                # Bronze Hammer Runes & Horns
            M4: make_6tone_ramp("#bf220e", "#f54c18", "#ff8c24", "#ffd554", "#fff7bd", "#ffffff"),  # Molten Magma Cracks & Furnace Core
            M5: make_6tone_ramp("#ff6b14", "#ffa838", "#ffe27a", "#fffad4", "#ffffff", "#ffffff"),  # Volcano Overflow & Blazing Eyes
        }
        emi_mats = {M4: ((255, 236, 172), (255, 86, 22)), M5: ((255, 242, 188), (255, 142, 32))}
        pattern_swaps = {sc.RELIEF_VORONOI_BASALT: M4}
        spec_mats = {M2, M3}
    elif boss_id == "boss_s8_chrono_twins_castor_pollux":
        ramps = {
            M1: steel,                                                                               # Castor Silver-Cobalt Plate
            M2: crimson,                                                                             # Pollux Crimson-Brass Plate
            M3: gold,                                                                                # Clockwork Gears & Halos
            M4: make_6tone_ramp("#2ec8ff", "#7ce6ff", "#caf8ff", "#f2feff", "#ffffff", "#ffffff"),  # Castor Cryo Visor & Glaive Core
            M5: make_6tone_ramp("#e64814", "#ff8424", "#ffc84f", "#fff2a8", "#ffffff", "#ffffff"),  # Pollux Solar Visor & Glaive Core
            M6: obsidian,                                                                            # Dark Under-Frame
            M7: make_6tone_ramp("#1a385c", "#2b5c94", "#4486cc", "#72b4f2", "#b0dcff", "#e6f5ff"),  # Feathered Cryo Wings
            M8: make_6tone_ramp("#6e2414", "#ad3c1c", "#e36026", "#ff9642", "#ffc97a", "#fff0c4"),  # Feathered Solar Wings
        }
        emi_mats = {M4: ((220, 250, 255), (62, 208, 255)), M5: ((255, 240, 180), (255, 112, 30))}
        spec_mats = {M1, M2, M3}
    elif boss_id == "boss_s9_verdant_behemoth_sylvanus":
        ramps = {
            M1: make_6tone_ramp("#241812", "#422c20", "#664532", "#8f654b", "#ba8d70", "#e0bc9f"),  # Gnarled Ancient Ironwood Bark
            M2: make_6tone_ramp("#103b20", "#1c6335", "#2f964e", "#52cc6e", "#8ef29b", "#d4ffd9"),  # Lush Forest Moss & Vine Beard
            M3: make_6tone_ramp("#6b1948", "#ab286e", "#e04494", "#ff7ec0", "#ffc2e2", "#ffe8f5"),  # Blooming Crystal Lotus Petals
            M4: make_6tone_ramp("#ff4ca6", "#ff92ca", "#ffd4ec", "#fff5fa", "#ffffff", "#ffffff"),  # Selective Heartwood Maw Glow
            M5: make_6tone_ramp("#46f074", "#92ffaa", "#d6ffde", "#f5fff7", "#ffffff", "#ffffff"),  # Glowing Emerald God-Eyes & Spores
            M6: make_6tone_ramp("#4d0d33", "#851856", "#bf2c7d", "#f059aa", "#ff9cd1", "#ffd9ed"),  # Deep Outer Lotus Petals
        }
        emi_mats = {M4: ((255, 220, 240), (255, 86, 174)), M5: ((222, 255, 230), (76, 242, 124))}
        spec_mats = {M3, M6}
    elif boss_id == "boss_s10_leviathan_tidemaster":
        ramps = {
            M1: make_6tone_ramp("#0b1c3d", "#143369", "#2254a1", "#3b7ed6", "#70aff5", "#b8dcff"),  # Imbricated Abyssal Sea-Scales
            M2: make_6tone_ramp("#0e3540", "#195c6b", "#2a8d9e", "#48bed1", "#85e8f2", "#ccfaff"),  # Scalloped Sea-Foam Fin Webbing & Belly
            M3: make_6tone_ramp("#664718", "#9e7026", "#d49c3d", "#f5ca64", "#ffedad", "#ffffff"),  # Engraved Atlantean Bronze Armor
            M4: make_6tone_ramp("#2ee0ff", "#82f2ff", "#d4fcff", "#f5ffff", "#ffffff", "#ffffff"),  # Trident Core & Dragon Eyes
            M5: make_6tone_ramp("#d9b220", "#ffe052", "#fff49e", "#fffce0", "#ffffff", "#ffffff"),  # Storm Lightning & Coral Spines
            M6: pearl,                                                                               # Ivory Dragon Fangs & Whiskers
        }
        emi_mats = {M4: ((220, 252, 255), (60, 224, 255)), M5: ((255, 246, 192), (255, 208, 64))}
        spec_mats = {M1, M2, M3}
    elif boss_id == "boss_s11_eclipse_archbishop_solaris":
        ramps = {
            M1: pearl,                                                                               # Ecclesiastical Mantle & Sleeves
            M2: obsidian,                                                                            # Eclipse Indigo Liturgical Robes
            M3: gold,                                                                                # Sun-Mask, Mitre & Gold Brocade
            M4: make_6tone_ramp("#e68a14", "#ffbe30", "#ffe878", "#fffbd4", "#ffffff", "#ffffff"),  # Selective Flaming Solar Corona
            M5: make_6tone_ramp("#48c2ff", "#94e0ff", "#d9f6ff", "#f5fdff", "#ffffff", "#ffffff"),  # Lunar Crescent Orb
            M6: crimson,                                                                             # Billowing Pontiff Crimson Chasuble
        }
        emi_mats = {M4: ((255, 244, 186), (255, 174, 38)), M5: ((220, 248, 255), (78, 194, 255))}
        pattern_swaps = {sc.RELIEF_BROCADE: M3}
        spec_mats = {M3}
    else:  # boss_s12_aetherion_eternal_architect
        ramps = {
            M1: make_6tone_ramp("#2a3d66", "#44629e", "#698ed1", "#9abbf2", "#cfe0ff", "#f2f7ff"),  # Celestial Sapphire-Silver Plate
            M2: make_6tone_ramp("#140d33", "#261a5c", "#3f2e91", "#624ec9", "#917df5", "#c8bdff"),  # Deep Nebula-Amethyst Under-Plate
            M3: gold,                                                                                # Architect Filigree, Crown & Coverts
            M4: make_6tone_ramp("#3cd6ff", "#8eecff", "#d6fbff", "#f5ffff", "#ffffff", "#ffffff"),  # Comet Blade Fuller & Star Eyes
            M5: make_6tone_ramp("#bf3eff", "#e288ff", "#f7ccff", "#fdf2ff", "#ffffff", "#ffffff"),  # Singularity Chest Core
            M6: make_6tone_ramp("#e6a81c", "#ffd64f", "#fff09c", "#fffce0", "#ffffff", "#ffffff"),  # Third-Eye & Zodiac Stars
            M7: make_6tone_ramp("#6b4b12", "#a6771c", "#dba332", "#ffd262", "#ffefab", "#ffffff"),  # Golden Seraph Wing Feathers
            M8: make_6tone_ramp("#14426e", "#226ba8", "#3d9ee0", "#7accff", "#bfeaff", "#edf9ff"),  # Astral Sapphire Wing Feathers
        }
        emi_mats = {
            M4: ((222, 252, 255), (72, 214, 255)),
            M5: ((246, 220, 255), (192, 74, 255)),
            M6: ((255, 246, 194), (255, 202, 64)),
        }
        spec_mats = {M1, M3, M7, M8}

    for c_idx, (anim, ph_u) in enumerate(sched):
        buf = sc.SculptScene()
        ang = ph_u * math.tau
        s = math.sin(ang)
        ai = c_idx - 8 if anim == "act" else -1
        act_u = (0.35, 1.0, 0.75, 0.25)[ai] if ai >= 0 else 0.0
        post_fn = None

        # ==================================================================
        # #S1: PRISM SLIME EMPEROR GELORA (Undulating Royal Gel + Refracted Relic Sword + 8-Arch Filigree Crown!)
        # ==================================================================
        if boss_id == "boss_s1_prism_slime_emperor":
            hop = 0.0
            squash = 1.0 + 0.05 * s
            if anim == "move":
                hop, squash = ((0.0, 1.15), (9.0, 0.87), (12.5, 0.92), (0.0, 1.18))[c_idx - 4]
            elif anim == "act":
                hop, squash = ((0.0, 1.20), (6.5, 0.88), (2.0, 1.14), (0.0, 1.04))[ai]

            rx_b = 27.0 * squash
            ry_b = 25.0 / squash
            rz_b = 25.5 * squash
            base_y = 2.0 + hop

            # Seamless 8-lobed undulating royal slime dome (shared part_id=10!)
            def _slime_prof(vt: float, th: float) -> tuple[float, float]:
                # Wide rippling skirt base -> plump dome belly -> smooth crown dome
                dome = math.sin(min(1.0, vt * 0.92 + 0.08) * math.pi * 0.56)
                taper = (1.0 - max(0.0, vt - 0.12) ** 1.68) ** 0.54
                lobe = 1.0 + (0.09 * (1.0 - vt)) * math.cos(th * 8.0 + ang * 0.5)
                skirt = 1.12 if vt < 0.16 else 1.0
                r_x = max(1.8, rx_b * taper * lobe * skirt * (0.88 + 0.14 * dome))
                r_z = max(1.8, rz_b * taper * lobe * skirt * (0.88 + 0.14 * dome))
                return (r_x, r_z)

            buf.add_lofted_shell(
                [(0.0, base_y, 0.0), (0.0, base_y + ry_b * 0.65, 0.0), (0.0, base_y + ry_b * 1.48, 0.0)],
                _slime_prof, M1, 10, relief=sc.RELIEF_GEL_CAUSTIC, n_rings=18, n_sides=28,
            )
            # Organic dripping slime pseudopod droplets pooling smoothly around royal base!
            for di in range(10):
                da = di * math.tau / 10.0 + 0.2
                dr = rx_b * (0.94 + 0.10 * math.sin(da * 3.0 + ang))
                px_d, pz_d = math.cos(da) * dr, math.sin(da) * dr * 0.94
                r_d = 4.6 + 1.5 * math.sin(di * 2.1 + ang)
                buf.sculpt_ellipsoid((px_d, base_y + r_d * 0.48, pz_d), (r_d * 1.25, r_d * 0.72, r_d * 1.18), M2, 10, relief=sc.RELIEF_GEL_CAUSTIC)
                # Rising viscous gel tendrils during attack surge
                if act_u > 0.2 and di % 2 == 0:
                    t_top = (px_d * 1.18, base_y + 11.0 + act_u * 13.0, pz_d * 1.18)
                    buf.add_spline_tube(
                        [(px_d * 0.85, base_y + 4.0, pz_d * 0.85), (px_d * 1.08, base_y + 8.0 + act_u * 6.0, pz_d * 1.08), t_top],
                        [3.2, 2.0, 0.55], None, mat_id=M4, part_id=12, n_rings=8, n_sides=8,
                    )

            # Royal Crimson-Gold Velvet Mantle Collar encircling upper shoulder of the slime!
            col_y = base_y + ry_b * 1.16
            buf.add_lofted_shell(
                [(0.0, col_y - 3.2, 0.0), (0.0, col_y + 1.8, 0.0)],
                lambda vt, th: (
                    (rx_b * 0.62 + 2.8 * (1.0 - vt)) * (1.0 + 0.07 * math.sin(th * 10.0)),
                    (rz_b * 0.62 + 2.8 * (1.0 - vt)) * (1.0 + 0.07 * math.sin(th * 10.0)),
                ),
                M6, 14, relief=sc.RELIEF_BROCADE, n_rings=7, n_sides=24, cap_start=False, cap_end=False,
            )
            # Massive 8-Arch Imperial Filigree Gold Crown with Velvet Cushion & Cut Gems!
            cr_y = base_y + ry_b * 1.38 + act_u * 3.8
            buf.add_crown_filigree(
                (0.0, cr_y, 0.0), radius=12.8, height=16.5, n_arches=8,
                mat_gold=M3, mat_velvet=M6, mat_gem=M4, part_base=16, rot_mat=rot_y(ang * 14.0),
            )
            # Floating golden royal crest jewels orbiting upper gel shoulder
            for ji in range(6):
                ja = ji * math.tau / 6.0 + ang
                buf.sculpt_ellipsoid(
                    (math.cos(ja) * (rx_b * 0.88), base_y + ry_b * 0.72 + math.sin(ang * 2.0 + ji) * 2.0, math.sin(ja) * (rz_b * 0.88)),
                    (2.2, 3.0, 2.2), M4 if ji % 2 == 0 else M5, 22,
                )

            eye_y = base_y + ry_b * 0.78
            eye_z = rz_b * 0.84
            relic_c = (0.0, base_y + ry_b * 0.62, 0.0)

            def _s1_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _ey=eye_y, _ez=eye_z, _rc=relic_c) -> None:
                # Paint translucent refracted inner Royal Greatsword & glowing golden heart inside gel body!
                cx_r, cy_r, _ = sc.project_to_px(rb, _rc)
                h_im, w_im = rb.h, rb.w
                for t_i in range(-14, 15):
                    sx_p = cx_r + int(round(t_i * 0.65))
                    sy_p = cy_r - int(round(t_i * 0.85))
                    bw = 3 if abs(t_i + 6) < 2 else (2 if t_i > -6 else 1)
                    for ox in range(-bw, bw + 1):
                        xx, yy = sx_p + ox, sy_p
                        if 0 <= xx < w_im and 0 <= yy < h_im and rb.mat[yy, xx] == M1:
                            # Refracted emerald-gold tint blended cleanly inside gel!
                            albedo[yy, xx, 0] = min(255, int(albedo[yy, xx, 0] * 0.52 + 128))
                            albedo[yy, xx, 1] = min(255, int(albedo[yy, xx, 1] * 0.65 + 95))
                            albedo[yy, xx, 2] = min(255, int(albedo[yy, xx, 2] * 0.55 + 42))
                            if abs(t_i) <= 3 and abs(ox) <= 1:
                                albedo[yy, xx, :3] = (255, 238, 150)
                                emissive[yy, xx] = (255, 212, 72, 255)
                # Fierce Sovereign Slime Eyes with dark brow furrow
                for s_e in (-1.0, 1.0):
                    sc.paint_glow_eye(
                        albedo, emissive, rb, (s_e * 8.2, _ey, _ez),
                        core_rgb=(255, 250, 210), glow_rgb=(255, 196, 48), w_px=3, h_px=2, slit_rgb=(16, 42, 34),
                    )
            post_fn = _s1_post

        # ==================================================================
        # #S2: ASTRAL WATCHER OCULUS ORBIS (Veined Eldritch Beholder + Open-Jawed Brass Shell + 8 Tentacles!)
        # ==================================================================
        elif boss_id == "boss_s2_astral_watcher_oculus":
            bob = 37.0 + s * 2.8
            R_b = rot_x(math.sin(ang) * 7.0) @ rot_y(math.sin(ang) * 8.0)

            def p_o(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_b @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(bob + v[1]), float(v[2]))

            # Veined organic cosmic sclera eyeball core (smooth ellipsoid + vein relief!)
            buf.sculpt_ellipsoid(p_o(0.0, 0.0, 0.0), (19.5, 19.5, 19.8), M2, 10, local_rot=R_b, relief=sc.RELIEF_BONE_VEIN)
            # Multi-ring sculpted cosmic nebula iris + dilated glowing violet-cyan cat-slit pupil!
            buf.sculpt_ellipsoid(p_o(0.0, 0.0, 15.2), (11.8, 12.2, 6.2), M6, 11, local_rot=R_b, relief=sc.RELIEF_FEATHER_BARBS)
            buf.sculpt_ellipsoid(p_o(0.0, 0.0, 18.2), (7.6 + act_u * 1.4, 8.6 + act_u * 1.2, 4.2), M4, 12, local_rot=R_b)
            # Vertical razor cat-slit starlight pupil
            buf.add_spline_tube(
                [p_o(0.0, -7.2, 20.6), p_o(0.0, 0.0, 22.8), p_o(0.0, 7.2, 20.6)],
                [0.45, 1.85 + act_u * 0.7, 0.45], [0.8, 1.6, 0.8],
                mat_id=M5, part_id=13, n_rings=9, n_sides=8,
            )

            # Open-Jawed Ornate Engraved Brass Astrolabe Carapace cradling the eyeball (with ocular front cutout!)
            def _oculus_shell(vt: float, th: float) -> tuple[float, float]:
                sph = math.sin(vt * math.pi)
                # Serrated brass crown ridges on top & bottom
                ridge = 1.0 + 0.08 * math.cos(th * 8.0)
                return (max(2.0, 22.2 * sph * ridge), max(2.0, 22.0 * sph * ridge))

            def _oculus_open(vt: float, th: float) -> bool:
                # Carve wide almond-shaped frontal eye socket opening (theta near pi/2 = +Z front!)
                d_th = abs(math.atan2(math.sin(th - math.pi * 0.5), math.cos(th - math.pi * 0.5)))
                return (d_th < 0.92) and (0.20 < vt < 0.80)

            buf.add_lofted_shell(
                [p_o(0.0, -21.5, 0.0), p_o(0.0, 0.0, 0.0), p_o(0.0, 21.5, 0.0)],
                _oculus_shell, M1, 14, relief=sc.RELIEF_FLUTED_ARMOR,
                n_rings=18, n_sides=26, cutout_fn=_oculus_open, double_sided=True, rot_mat=R_b,
            )
            # Ornate golden brow-horn spikes & eyelid filigree clasps framing the eye opening
            for s_x in (-1.0, 1.0):
                for s_y in (-1.0, 1.0):
                    buf.add_spline_tube(
                        [p_o(s_x * 13.0, s_y * 12.5, 12.0), p_o(s_x * 19.5, s_y * 18.0, 7.5), p_o(s_x * 23.0, s_y * 23.5, 1.0)],
                        [2.4, 1.6, 0.35], None, mat_id=M3, part_id=15, n_rings=8, n_sides=8,
                    )

            # 8 Writhing S-Curved Eldritch Beholder Tentacle-Eyestalks trailing behind & flanking!
            for ti in range(8):
                ta = ti * math.tau / 8.0 + 0.35
                w_ph = ang + ti * 0.9
                tx, ty = math.cos(ta), math.sin(ta)
                p0 = p_o(tx * 15.0, ty * 15.0, -10.5)
                p1 = p_o(tx * 24.5 + math.sin(w_ph) * 3.0, ty * 22.5 + math.cos(w_ph) * 2.5, -17.5)
                p2 = p_o(tx * (31.5 + act_u * 4.0) - math.sin(w_ph) * 3.5, ty * (28.5 + act_u * 3.5) + math.sin(w_ph * 1.2) * 3.0, -10.0 + act_u * 12.0)
                buf.add_spline_tube(
                    [p0, p1, p2], [3.2, 2.1, 1.05], None,
                    mat_id=M7, part_id=16 + (ti % 3), relief=sc.RELIEF_BONE_VEIN, n_rings=12, n_sides=10,
                )
                # Glowing mini astral eye at tip of each tentacle!
                buf.sculpt_ellipsoid(p2, (2.3, 2.3, 2.3), M1, 19)
                buf.sculpt_ellipsoid((p2[0], p2[1], p2[2] + 1.2), (1.45, 1.45, 1.45), M5 if ti % 2 == 0 else M4, 20)

            # 2 Interlocking Spoked Toothed Brass Astrolabe Gyroscope Rings!
            R_g1 = rot_z(ang * 36.0) @ rot_x(26.0) @ rot_y(18.0)
            R_g2 = rot_z(-ang * 42.0) @ rot_x(-30.0) @ rot_y(-28.0)
            buf.add_toothed_gear_ring(p_o(0.0, 0.0, 0.0), 25.5, 29.5, 1.8, 16, 0, M3, 22, rot_mat=R_g1, phase_rad=ang)
            buf.add_toothed_gear_ring(p_o(0.0, 0.0, 0.0), 30.5, 33.8, 1.4, 18, 0, M1, 23, rot_mat=R_g2, phase_rad=-ang)

        # ==================================================================
        # #S3: FORGOTTEN WARDEN GRAVEKNIGHT OSSIAN (Skull Helm + Ribcage Lantern + Curved Pavise + Reaper Scythe!)
        # ==================================================================
        elif boss_id == "boss_s3_warden_graveknight":
            st = math.sin(ang) * 7.2 if anim == "move" else 0.0
            bob = 32.5 + abs(math.cos(ang)) * (2.6 if anim == "move" else 0.9)
            R_t = rot_y((-st * 1.8) + act_u * 26.0) @ rot_x(7.0 + act_u * 8.0)

            def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_t @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(bob + v[1]), float(v[2]))

            # Articulated Stone-Plate Legs & Skeletal Knee Spikes (heroic 104px scale!)
            for sx, sd in ((-7.8, -st), (7.8, st)):
                pb = 10 if sx < 0 else 13
                hip = (sx * 0.95, bob - 1.5, 0.0)
                knee = (sx, 17.5 + max(0.0, sd) * 0.35, sd * 0.55 + 1.8)
                ankle = (sx * 1.05, 4.2 + max(0.0, sd) * 0.30, sd * 0.92)
                buf.add_spline_tube([hip, knee, ankle], [5.4, 4.4, 4.8], [5.0, 4.6, 5.0], mat_id=M1, part_id=pb, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=12)
                buf.sculpt_ellipsoid((knee[0], knee[1] + 0.5, knee[2] + 3.6), (3.2, 3.8, 2.2), M3, pb + 1)
                buf.sculpt_ellipsoid((ankle[0], max(2.8, ankle[1] - 1.2), ankle[2] + 2.4), (4.4, 2.8, 6.2), M1, pb + 2)

            # Tattered Mossy Crypt Burial Cloak (curved tattered cloth!)
            buf.add_billowing_cloth(
                [tp(-15.5, 25.0, -7.8), tp(0.0, 26.2, -8.5), tp(15.5, 25.0, -7.8)],
                [(-21.5, 6.5, -15.5 - abs(st) * 0.25), (0.0, 5.0, -17.5), (21.5, 6.5, -15.5 - abs(st) * 0.25)],
                M4, 16, relief=sc.RELIEF_BARK, belly=4.2, pleat_amp=1.6, pleat_freq=3, tatter_amp=0.26, seed=19, trim_mat=M2,
            )

            # Exposed Skeletal Ribcage Torso enclosing a Swinging Cyan Soul-Lantern Heart!
            buf.add_lofted_shell(
                [tp(0.0, -3.0, 0.0), tp(0.0, 12.0, -1.0), tp(0.0, 26.5, 0.0)],
                lambda vt, th: (8.8 + 6.4 * math.sin(vt * math.pi * 0.75), 6.8 + 3.8 * math.sin(vt * math.pi * 0.78)),
                M4, 18, relief=sc.RELIEF_BONE_VEIN, n_rings=14, n_sides=20, rot_mat=R_t,
            )
            # Glowing Soul-Cage Lantern suspended inside chest ribcage!
            buf.sculpt_ellipsoid(tp(0.0, 15.2, 7.6), (5.0, 6.2, 4.4), M5, 19, local_rot=R_t)
            # 4 pairs of curved Ivory Rib Bones + Spine Column wrapping around the Soul-Lantern!
            for ri, ry in enumerate((9.2, 13.0, 16.8, 20.6)):
                for s_r in (-1.0, 1.0):
                    buf.add_spline_tube(
                        [tp(s_r * 11.8, ry + 1.5, 0.5), tp(s_r * 10.6, ry, 8.2), tp(s_r * 2.2, ry - 1.2, 11.4)],
                        [1.45, 1.30, 0.95], None, mat_id=M6, part_id=20, n_rings=8, n_sides=8,
                    )
            # Ornate Bronze Waist Belt & Hanging Mossy Loin Tabard
            buf.add_lofted_shell(
                [tp(0.0, -0.4, 0.0), tp(0.0, 3.8, 0.0)],
                lambda vt, th: (10.4, 8.6), M3, 21, n_rings=5, n_sides=18, cap_start=False, cap_end=False, rot_mat=R_t,
            )
            buf.add_billowing_cloth(
                [tp(-5.2, 0.5, 8.2), tp(0.0, 0.8, 8.8), tp(5.2, 0.5, 8.2)],
                [tp(-6.4, -15.5, 9.4), tp(0.0, -17.5, 10.2), tp(6.4, -15.5, 9.4)],
                M2, 22, belly=1.5, belly_dir=(0.0, 0.0, 1.0), tatter_amp=0.22, seed=5, n_u=8, n_v=8, trim_mat=M3,
            )

            # Massive Moss-Draped Cathedral Pauldrons with Curved Iron Horns
            for s_p in (-1.0, 1.0):
                pid = 23 if s_p < 0 else 24
                buf.sculpt_ellipsoid(tp(s_p * 17.6, 23.2, 0.0), (8.6, 6.8, 8.2), M1, pid, local_rot=R_t @ rot_z(-s_p * 24.0), relief=sc.RELIEF_FLUTED_ARMOR)
                buf.sculpt_ellipsoid(tp(s_p * 18.6, 26.8, -1.0), (6.2, 3.6, 5.8), M2, pid, local_rot=R_t)
                buf.add_spline_tube(
                    [tp(s_p * 19.2, 26.8, 0.0), tp(s_p * 24.8, 32.5, -1.5), tp(s_p * 27.6, 37.8, -2.5)],
                    [2.5, 1.6, 0.35], None, mat_id=M3, part_id=pid, n_rings=8, n_sides=8,
                )

            # Left Arm holding Curved Gothic-Arch Cathedral Pavise Greatshield (ZERO flat cone/box!)
            sh_l = tp(-17.8, 19.5, 0.0)
            hd_l = tp(-17.5, 8.5, 12.2 + act_u * 4.0)
            buf.add_spline_tube([sh_l, tp(-20.2, 13.5, 5.5), hd_l], [4.2, 3.8, 4.0], None, mat_id=M1, part_id=26, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=10)
            # Curved arched Gothic Pavise Greatshield with Bronze Cathedral Cross Relief!
            sh_c = (hd_l[0] - 4.0, hd_l[1] + 2.0, hd_l[2] + 3.8)
            sh_top = [(sh_c[0] - 9.0, sh_c[1] + 15.5, sh_c[2] - 2.5), (sh_c[0], sh_c[1] + 18.5, sh_c[2] + 3.2), (sh_c[0] + 9.0, sh_c[1] + 15.5, sh_c[2] - 2.5)]
            sh_bot = [(sh_c[0] - 6.5, sh_c[1] - 13.5, sh_c[2] - 1.5), (sh_c[0], sh_c[1] - 17.5, sh_c[2] + 3.0), (sh_c[0] + 6.5, sh_c[1] - 13.5, sh_c[2] - 1.5)]
            buf.add_billowing_cloth(sh_top, sh_bot, M1, 27, relief=sc.RELIEF_FLUTED_ARMOR, belly=3.6, belly_dir=(-0.25, 0.0, 0.96), pleat_amp=0.25, pleat_freq=1, tatter_amp=0.0, n_u=10, n_v=10, trim_mat=M3)
            # Bronze Cathedral Cross & Glowing Soul-Gem Boss on Greatshield face!
            buf.sculpt_capsule((sh_c[0], sh_c[1] - 12.0, sh_c[2] + 4.4), (sh_c[0], sh_c[1] + 13.5, sh_c[2] + 4.4), 1.6, 1.6, M3, 28)
            buf.sculpt_capsule((sh_c[0] - 6.8, sh_c[1] + 3.5, sh_c[2] + 3.6), (sh_c[0] + 6.8, sh_c[1] + 3.5, sh_c[2] + 3.6), 1.5, 1.5, M3, 28)
            buf.sculpt_ellipsoid((sh_c[0], sh_c[1] + 3.5, sh_c[2] + 5.2), (2.4, 2.8, 1.8), M5, 29)

            # Right Arm wielding Massive Curved Bone & Runesteel Grim-Reaper War-Scythe!
            sh_r = tp(17.8, 19.5, 0.0)
            hd_r = tp(16.8 - act_u * 12.0, 10.0 + act_u * 8.5, 11.2 + act_u * 11.5)
            buf.add_spline_tube([sh_r, tp(20.0, 14.0, 5.5), hd_r], [4.2, 3.8, 4.0], None, mat_id=M1, part_id=30, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=9, n_sides=10)
            haft_b = tp(19.5 - act_u * 7.0, -10.0 + act_u * 5.0, 7.0 + act_u * 5.0)
            haft_t = tp(14.0 - act_u * 16.0, 38.0 + act_u * 5.0, 16.5 + act_u * 12.0)
            buf.add_spline_tube([haft_b, hd_r, haft_t], [1.7, 1.9, 2.2], None, mat_id=M4, part_id=31, n_rings=10, n_sides=8)
            # Sweeping Curved Crescent Grim-Reaper Scythe Blade (spine + razor glowing edge!)
            sc_m1 = (haft_t[0] - 9.5, haft_t[1] + 5.0, haft_t[2] + 5.0)
            sc_m2 = (haft_t[0] - 20.0, haft_t[1] + 1.5, haft_t[2] + 9.5)
            sc_tip = (haft_t[0] - 26.5, haft_t[1] - 9.5, haft_t[2] + 11.5)
            buf.add_spline_tube([haft_t, sc_m1, sc_m2, sc_tip], [2.4, 2.2, 1.5, 0.3], [1.4, 1.3, 0.9, 0.2], mat_id=M6, part_id=32, n_rings=12, n_sides=8)
            buf.add_spline_tube(
                [(haft_t[0] - 2.0, haft_t[1] - 3.2, haft_t[2] + 1.2), (sc_m1[0], sc_m1[1] - 3.8, sc_m1[2] + 1.0), (sc_m2[0] + 1.2, sc_m2[1] - 3.0, sc_m2[2] + 0.5), sc_tip],
                [1.8, 1.9, 1.3, 0.2], [0.8, 0.8, 0.5, 0.15], mat_id=M5, part_id=32, n_rings=12, n_sides=6,
            )

            # Anatomical Skeletal Skull Face inside Winged Gothic Crown-Helm!
            hc = tp(0.0, 35.8, 1.8)
            buf.sculpt_ellipsoid((hc[0], hc[1] + 0.5, hc[2] + 0.8), (7.6, 8.6, 8.2), M6, 34, local_rot=R_t, relief=sc.RELIEF_BONE_VEIN)
            # Sculpted jaw & cheekbones
            buf.sculpt_ellipsoid((hc[0], hc[1] - 5.5, hc[2] + 3.2), (5.2, 3.8, 5.4), M6, 34, local_rot=R_t)
            # Gothic open-face cathedral hood-helm framing the skull
            buf.add_lofted_shell(
                [(hc[0], hc[1] - 4.5, hc[2] - 0.5), (hc[0], hc[1] + 2.5, hc[2] - 0.5), (hc[0], hc[1] + 11.8, hc[2] - 0.5)],
                lambda vt, th: (9.2 * (1.0 - 0.35 * max(0.0, vt - 0.65)), 9.6 * (1.0 - 0.35 * max(0.0, vt - 0.65))),
                M1, 35, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=20,
                cutout_fn=lambda vt, th: (abs(math.atan2(math.sin(th - math.pi * 0.5), math.cos(th - math.pi * 0.5))) < 0.85) and (vt < 0.68),
                double_sided=True, rot_mat=R_t,
            )
            # Swept Bronze Crown-Wings on Helm
            for s_h in (-1.0, 1.0):
                buf.add_spline_tube(
                    [(hc[0] + s_h * 7.8, hc[1] + 4.0, hc[2]), (hc[0] + s_h * 15.5, hc[1] + 10.0, hc[2] - 2.2), (hc[0] + s_h * 18.0, hc[1] + 17.5, hc[2] - 4.5)],
                    [2.4, 1.7, 0.35], None, mat_id=M3, part_id=36, n_rings=8, n_sides=8,
                )

            def _s3_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _hc=hc, _Rt=R_t) -> None:
                for s_e in (-1.0, 1.0):
                    sc.paint_glow_eye(albedo, emissive, rb, (_hc[0] + s_e * 3.0, _hc[1] + 0.5, _hc[2] + 8.6), (220, 255, 255), (42, 224, 255), w_px=2, h_px=2, head_rot=_Rt)
                # Dark hollow skull nose & vertical skeletal teeth notches
                fwd = rb.to_cam(_Rt @ np.array([0.0, 0.0, 1.0], dtype=np.float32))
                if float(fwd[2]) > 0.12:
                    nx_p, ny_p, _ = sc.project_to_px(rb, (_hc[0], _hc[1] - 2.2, _hc[2] + 8.8))
                    for dx_t in (-3, -1, 1, 3):
                        xx, yy = nx_p + dx_t, ny_p + 3
                        if 0 <= xx < rb.w and 0 <= yy < rb.h and rb.mat[yy, xx] == M6:
                            albedo[yy, xx] = (24, 22, 28, 255)
                            if yy + 1 < rb.h:
                                albedo[yy + 1, xx] = (24, 22, 28, 255)
                    if 0 <= nx_p < rb.w and 0 <= ny_p < rb.h and rb.mat[ny_p, nx_p] == M6:
                        albedo[ny_p, nx_p] = (20, 18, 26, 255)
            post_fn = _s3_post

        # ==================================================================
        # #S4: VESPERA HIVE MATRIARCH (Banded Chitin Abdomen + Mandibles + 6 Jointed Legs + 4 Veined Crystal Wings!)
        # ==================================================================
        elif boss_id == "boss_s4_vespera_matriarch":
            hover = 38.0 + s * 3.2
            flap = math.sin(ang * (2.0 if anim != "idle" else 1.0)) * 9.5
            pitch_b = 14.0 if anim == "move" else (24.0 * act_u)
            R_b = rot_x(pitch_b)

            def bp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_b @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(hover + v[1]), float(v[2]))

            # Sleek Curved 7-Segment Striped Chitin Wasp Abdomen (continuous lofted shell with 3D golden bands!)
            abd_spine = [bp(0.0, 3.0, -3.5), bp(0.0, -1.5, -13.5), bp(0.0, -10.5, -21.5), bp(0.0, -21.5, -20.0)]
            buf.add_lofted_shell(
                abd_spine,
                lambda vt, th: (
                    max(0.8, 12.6 * (math.sin(min(1.0, vt * 0.94 + 0.06) * math.pi) ** 0.72) * (1.0 + 0.05 * math.sin(vt * 22.0))),
                    max(0.8, 11.4 * (math.sin(min(1.0, vt * 0.94 + 0.06) * math.pi) ** 0.72) * (1.0 + 0.05 * math.sin(vt * 22.0))),
                ),
                M1, 10, relief=sc.RELIEF_CHITIN, n_rings=22, n_sides=20, axis_mode="frenet",
            )
            # Lethal Needle Venom Stinger + Glowing Emerald Venom Droplet at Abdomen Tip!
            st_tip = bp(0.0, -29.5 - act_u * 4.5, -14.5 + act_u * 8.0)
            buf.add_spline_tube([abd_spine[-1], bp(0.0, -25.5, -17.5), st_tip], [2.4, 1.3, 0.25], None, mat_id=M5, part_id=11, n_rings=8, n_sides=8)
            buf.sculpt_ellipsoid(st_tip, (2.2 + act_u * 0.9, 2.8 + act_u * 0.9, 2.2), M4, 12)

            # Muscular Armored Thorax + Plush Royal Golden Fuzz Collar Ruff!
            buf.sculpt_ellipsoid(bp(0.0, 7.5, 4.5), (12.2, 11.2, 12.8), M1, 14, local_rot=R_b, relief=sc.RELIEF_FLUTED_ARMOR)
            for rfi in range(10):
                ra = rfi * math.tau / 10.0
                buf.sculpt_ellipsoid(bp(math.cos(ra) * 9.8, 11.2 + math.sin(ra) * 3.5, 9.2 + math.cos(ra) * 1.5), (4.2, 4.4, 3.8), M3, 15, local_rot=R_b)

            # 6 Articulated 3-Segment Insect Legs with Tarsal Claws!
            for li, lz in enumerate((-2.0, 4.5, 10.5)):
                for sl in (-1.0, 1.0):
                    wiggle = math.sin(ang + li * 1.3) * 2.2
                    p0 = bp(sl * 9.5, 2.0, lz)
                    p1 = bp(sl * 17.5, -3.5 + wiggle, lz + 3.0)
                    p2 = bp(sl * 14.5, -13.5 + wiggle * 0.5, lz + 7.5)
                    p3 = bp(sl * 11.0, -19.5, lz + 10.5)
                    buf.add_spline_tube([p0, p1, p2, p3], [1.9, 1.45, 1.05, 0.40], None, mat_id=M1 if li != 1 else M2, part_id=16 + li, n_rings=10, n_sides=8)

            # Sculpted Queen Wasp Head + Curved Serrated Mandibles + Compound Amber Eyes + Royal Crown!
            hc = bp(0.0, 13.8, 17.2)
            buf.sculpt_ellipsoid(hc, (9.4, 8.6, 8.2), M1, 20, local_rot=R_b)
            # Royal Honey-Gold Queen Tiara atop head
            buf.add_crown_filigree((hc[0], hc[1] + 5.8, hc[2] - 0.5), 6.4, 9.2, 5, M3, M2, M4, 21, rot_mat=R_b)
            for se in (-1.0, 1.0):
                # Large wrap-around Faceted Compound Eyes
                buf.sculpt_ellipsoid((hc[0] + se * 6.4, hc[1] + 0.6, hc[2] + 4.4), (3.8, 5.2, 3.4), M5, 25, local_rot=R_b @ rot_y(se * 26.0))
                # Curved Serrated Pincer Mandibles
                buf.add_spline_tube(
                    [(hc[0] + se * 5.2, hc[1] - 4.5, hc[2] + 5.2), (hc[0] + se * 6.5, hc[1] - 9.5, hc[2] + 10.2), (hc[0] + se * (2.2 - act_u * 1.4), hc[1] - 11.5, hc[2] + 13.5)],
                    [1.9, 1.35, 0.35], None, mat_id=M2, part_id=26, n_rings=8, n_sides=8,
                )
                # Segmented Swept Royal Antennae
                buf.add_spline_tube(
                    [(hc[0] + se * 3.5, hc[1] + 6.0, hc[2] + 5.8), (hc[0] + se * 10.5, hc[1] + 14.0, hc[2] + 11.5), (hc[0] + se * 16.5, hc[1] + 11.0, hc[2] + 15.5)],
                    [1.1, 0.85, 0.45], None, mat_id=M3, part_id=27, n_rings=8, n_sides=6,
                )

            # 4 Curved Veined Stained-Glass Wasp Wings (Emerald Upper + Amber Lower — ZERO flat diamond kites!)
            for sw in (-1.0, 1.0):
                buf.add_veined_insect_wing(
                    bp(sw * 8.0, 14.5, 3.0), bp(sw * 42.0, 29.0 + flap, -9.5),
                    width=11.5, side=sw, mat_membrane=M6, mat_vein=M4, part_base=30 if sw < 0 else 32, arch_z=3.2,
                )
                buf.add_veined_insect_wing(
                    bp(sw * 7.5, 11.0, -2.5), bp(sw * 33.0, 14.0 - flap * 0.75, -16.0),
                    width=8.5, side=sw, mat_membrane=M7, mat_vein=M3, part_base=34 if sw < 0 else 36, arch_z=2.0,
                )

        # ==================================================================
        # #S5: ABYSSAL WYRM OUROBOROS (Seamless Scaled S-Coiled Serpent + Webbed Dorsal Fin + 4-Jaw Crusher Maw!)
        # ==================================================================
        elif boss_id == "boss_s5_abyssal_wyrm_ouroboros":
            slith = math.sin(ang) * 7.5
            # ONE Continuous 28-Ring S-Coiled Serpentine Spline Body (shared part_id=10 -> ZERO joint seams!)
            wyrm_pts = [
                (slith * 0.45, 5.0, -18.0),
                (-16.5 + slith * 0.6, 13.0, -12.5),
                (-19.5 - slith * 0.4, 24.5, -3.5),
                (-6.5 + slith * 0.5, 35.0, 4.5),
                (15.5 - slith * 0.5, 43.0, 2.5),
                (14.5 + slith * 0.35, 55.5, -2.0),
                (0.0 + slith * 0.2, 65.0 + act_u * 4.5, 8.5 + act_u * 5.0),
            ]
            buf.add_spline_tube(
                wyrm_pts,
                lambda t: 3.4 + 9.2 * (math.sin(min(1.0, t * 0.92 + 0.08) * math.pi * 0.72) ** 0.72),
                lambda t: 3.0 + 8.6 * (math.sin(min(1.0, t * 0.92 + 0.08) * math.pi * 0.72) ** 0.72),
                mat_id=M2, part_id=10, relief=sc.RELIEF_SCALES, n_rings=28, n_sides=18,
            )
            # Ventral Steel Belly Scute Ridge running along the underside of the wyrm coils
            P_w, T_w, N_w, B_w, _ = sc.eval_catmull_rom(wyrm_pts, 14)
            for wi in range(1, 13):
                r_sc = 3.2 + 7.2 * math.sin((wi / 13.0) * math.pi * 0.78)
                p_b = P_w[wi] + np.array([0.0, -r_sc * 0.52, r_sc * 0.55], dtype=np.float32)
                buf.sculpt_ellipsoid((float(p_b[0]), float(p_b[1]), float(p_b[2])), (r_sc * 0.75, 2.6, r_sc * 0.55), M3, 11)

            # Full-Spine Spiny Webbed Abyssal Dorsal Fin Crest!
            dorsal_roots = []
            dorsal_tips = []
            for wi in range(1, 12):
                p_r = P_w[wi] + np.array([0.0, 4.0, -4.5], dtype=np.float32)
                f_h = 8.0 + 6.5 * math.sin((wi / 12.0) * math.pi)
                p_t = p_r + np.array([-T_w[wi, 1] * 3.0, f_h * 0.75, -f_h * 0.65], dtype=np.float32)
                dorsal_roots.append((float(p_r[0]), float(p_r[1]), float(p_r[2])))
                dorsal_tips.append((float(p_t[0]), float(p_t[1]), float(p_t[2])))
            buf.add_webbed_fin(dorsal_roots, dorsal_tips, M4, M7, 14, scallop=0.28, ray_r0=1.25, ray_r1=0.35)

            # Sculpted Armored Abyssal Wyrm Head + 4 Hinged Fanged Crusher Jaws + Vortex Gullet!
            hc = wyrm_pts[-1]
            buf.sculpt_ellipsoid(hc, (13.2, 11.4, 13.5), M1, 18, relief=sc.RELIEF_SCALES)
            # Swept Golden Wyrm Crown Horns & Gill Frills
            for s_h in (-1.0, 1.0):
                buf.add_spline_tube(
                    [(hc[0] + s_h * 7.5, hc[1] + 5.5, hc[2] - 2.0), (hc[0] + s_h * 16.5, hc[1] + 13.5, hc[2] - 8.5), (hc[0] + s_h * 21.5, hc[1] + 20.0, hc[2] - 13.5)],
                    [3.0, 1.9, 0.35], None, mat_id=M6, part_id=19, n_rings=10, n_sides=8,
                )
                # Glowing Cyan Abyssal Predator Eyes
                buf.sculpt_ellipsoid((hc[0] + s_h * 8.2, hc[1] + 3.4, hc[2] + 8.5), (2.6, 2.2, 2.2), M4, 20)
            # Swirling Glowing Amethyst Crusher Vortex Throat
            buf.sculpt_ellipsoid((hc[0], hc[1] - 1.5, hc[2] + 11.2), (6.5 + act_u * 2.0, 6.2 + act_u * 2.0, 4.8), M5, 21)
            # 4 Articulated Fanged Crusher Mandibles (Top-Left, Top-Right, Bottom-Left, Bottom-Right!)
            jaw_sp = 1.0 + act_u * 0.55
            for ji, ja in enumerate((0.65, 2.49, 3.79, 5.63)):
                jx, jy = math.cos(ja), math.sin(ja)
                j0 = (hc[0] + jx * 6.5, hc[1] - 1.5 + jy * 6.0, hc[2] + 8.5)
                j1 = (hc[0] + jx * (11.5 * jaw_sp), hc[1] - 1.5 + jy * (10.5 * jaw_sp), hc[2] + 17.5)
                j2 = (hc[0] + jx * (7.2 * jaw_sp), hc[1] - 1.5 + jy * (6.8 * jaw_sp), hc[2] + 23.5)
                buf.add_spline_tube([j0, j1, j2], [3.2, 2.2, 0.45], None, mat_id=M1, part_id=22 + ji, n_rings=9, n_sides=8)
                # Inner Ivory Crushing Fangs along each jaw
                buf.sculpt_capsule(j1, (j1[0] - jx * 3.8, j1[1] - jy * 3.8, j1[2] + 2.2), 1.35, 0.28, M3, 22 + ji)
                buf.sculpt_capsule(j2, (j2[0] - jx * 2.5, j2[1] - jy * 2.5, j2[2] + 1.5), 1.0, 0.22, M6, 22 + ji)

        # ==================================================================
        # #S7: MAGMA BASTION VULCANUS (Voronoi Magma-Cracked Basalt Titan + Furnace Belly + Volcano Shoulders!)
        # ==================================================================
        elif boss_id == "boss_s7_magma_bastion_vulcan":
            st = math.sin(ang) * 6.2 if anim == "move" else 0.0
            bob = 30.0 + abs(math.cos(ang)) * (2.2 if anim == "move" else 0.7)
            R_t = rot_x(8.0 + act_u * 12.0) @ rot_y(-st * 1.4)

            def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_t @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(bob + v[1]), float(v[2]))

            # Massive Craggy Basalt Pillar-Legs (Voronoi cracked magma rock — ZERO rectangular boxes!)
            for sx, sd in ((-11.2, -st), (11.2, st)):
                pb = 10 if sx < 0 else 12
                buf.add_spline_tube(
                    [(sx, bob - 1.0, 0.0), (sx * 1.08, 15.5, sd * 0.55 + 1.5), (sx * 1.12, 3.2, sd * 0.90)],
                    [8.2, 7.2, 8.6], [7.6, 7.0, 8.8],
                    mat_id=M1, part_id=pb, relief=sc.RELIEF_VORONOI_BASALT, n_rings=12, n_sides=14,
                )
                # Iron knee shackles & bronze rivets
                buf.sculpt_ellipsoid((sx * 1.08, 15.8, sd * 0.55 + 6.2), (4.6, 3.6, 2.4), M2, pb + 1)

            # Colossal Hunched Muscular Volcanic Colossus Torso (broad craggy back, narrow armored waist!)
            def _vulcan_body(vt: float, th: float) -> tuple[float, float]:
                w_x = 13.5 + 10.5 * (math.sin(vt * math.pi * 0.72) ** 0.85) + 1.4 * math.sin(th * 5.0 + vt * 4.0)
                w_z = 11.5 + 7.2 * math.sin(vt * math.pi * 0.78) + 1.1 * math.cos(th * 6.0)
                return (w_x, w_z)

            buf.add_lofted_shell(
                [tp(0.0, -3.5, 0.0), tp(0.0, 14.0, 1.5), tp(0.0, 31.5, -1.5)],
                _vulcan_body, M1, 14, relief=sc.RELIEF_VORONOI_BASALT, n_rings=18, n_sides=24, rot_mat=R_t,
            )
            # Roaring Molten Smelting Furnace Mouth across Belly barred with Forged Iron Portcullis Teeth!
            buf.sculpt_ellipsoid(tp(0.0, 12.0, 14.5), (10.5, 8.6, 4.8), M4, 15, local_rot=R_t)
            buf.sculpt_ellipsoid(tp(0.0, 12.0, 16.5), (7.0, 5.2, 3.2), M5, 16, local_rot=R_t)
            for gi in range(-3, 4):
                buf.sculpt_capsule(tp(gi * 3.1, 4.2, 17.8), tp(gi * 3.1, 19.8, 17.8), 1.05, 1.05, M2, 17)
            buf.add_spline_tube([tp(-11.5, 19.8, 15.8), tp(0.0, 21.8, 18.8), tp(11.5, 19.8, 15.8)], [2.0, 2.2, 2.0], None, mat_id=M2, part_id=17, n_rings=9, n_sides=8)
            buf.add_spline_tube([tp(-11.2, 4.4, 15.5), tp(0.0, 3.2, 18.4), tp(11.2, 4.4, 15.5)], [1.9, 2.1, 1.9], None, mat_id=M2, part_id=17, n_rings=9, n_sides=8)

            # Twin Smoking Volcanic Crater Pauldrons Overflowing with Lava!
            for s_s in (-1.0, 1.0):
                pid = 18 if s_s < 0 else 20
                buf.add_lofted_shell(
                    [tp(s_s * 18.5, 22.0, -2.0), tp(s_s * 20.5, 31.0, -2.5), tp(s_s * 21.0, 39.5, -3.0)],
                    lambda vt, th: (9.2 - 2.6 * vt + 0.9 * math.sin(th * 5.0), 8.6 - 2.4 * vt),
                    M1, pid, relief=sc.RELIEF_VORONOI_BASALT, n_rings=10, n_sides=16, rot_mat=R_t,
                )
                # Blazing Lava Caldera Pool & Erupting Flame Plume inside each Crater!
                buf.sculpt_ellipsoid(tp(s_s * 21.0, 40.5, -3.0), (5.5, 4.8 + act_u * 4.0, 5.2), M5, pid + 1)
                buf.sculpt_ellipsoid(tp(s_s * 21.0, 43.2 + act_u * 3.5, -3.0), (3.4, 5.2 + act_u * 3.5, 3.4), M4, pid + 1)

            # Horned Obsidian Gargoyle Head nestled between Volcanic Shoulders
            hc = tp(0.0, 32.8, 7.2)
            buf.sculpt_ellipsoid(hc, (8.8, 7.6, 8.6), M1, 22, local_rot=R_t, relief=sc.RELIEF_VORONOI_BASALT)
            for s_h in (-1.0, 1.0):
                buf.add_spline_tube(
                    [(hc[0] + s_h * 6.5, hc[1] + 4.5, hc[2]), (hc[0] + s_h * 11.5, hc[1] + 10.5, hc[2] + 3.0), (hc[0] + s_h * 9.5, hc[1] + 16.5, hc[2] + 6.5)],
                    [2.4, 1.5, 0.35], None, mat_id=M3, part_id=23, n_rings=8, n_sides=8,
                )
                buf.sculpt_ellipsoid((hc[0] + s_h * 3.8, hc[1] + 1.2, hc[2] + 7.8), (2.2, 1.4, 1.6), M5, 24)

            # Colossal Chain-Wrapped Stone Arms & Dual Runed Molten Siege Mauls!
            for s_a in (-1.0, 1.0):
                aid = 26 if s_a < 0 else 29
                sh = tp(s_a * 23.5, 23.5, 0.0)
                el = tp(s_a * 28.0, 11.5 + act_u * 12.0, 3.5 + act_u * 4.0)
                hd = tp(s_a * (24.5 - act_u * 5.0), -1.0 + act_u * 16.0, 12.5 + act_u * 10.0)
                buf.add_spline_tube([sh, el, hd], [6.4, 5.8, 6.8], [6.0, 5.6, 6.6], mat_id=M1, part_id=aid, relief=sc.RELIEF_VORONOI_BASALT, n_rings=12, n_sides=12)
                # Iron Shackles & Chain Rings around giant forearm
                buf.sculpt_ellipsoid(el, (6.5, 3.2, 6.4), M2, aid + 1)
                # Colossal Sculpted Runed Anvil-Crusher Siege Maul (curved beveled boulder hammerhead + glowing magma runes!)
                mh_c = (hd[0] + s_a * 3.0, hd[1] - 4.0, hd[2] + 9.5)
                buf.sculpt_capsule((hd[0], hd[1] + 5.0, hd[2] - 4.0), mh_c, 2.2, 2.5, M2, aid + 2)
                buf.add_lofted_shell(
                    [(mh_c[0], mh_c[1] - 8.5, mh_c[2]), (mh_c[0], mh_c[1], mh_c[2]), (mh_c[0], mh_c[1] + 8.5, mh_c[2])],
                    lambda vt, th: (6.8 + 1.4 * math.sin(vt * math.pi), 6.8 + 1.4 * math.sin(vt * math.pi)),
                    M2, aid + 2, relief=sc.RELIEF_VORONOI_BASALT, n_rings=8, n_sides=14,
                )
                buf.sculpt_ellipsoid((mh_c[0], mh_c[1], mh_c[2] + 5.8), (4.6, 4.6, 2.4), M4, aid + 2)

        # ==================================================================
        # #S8: CHRONO TWINS CASTOR & POLLUX (Heroic Scaled Valkyrie Archons + Multi-Feather Wings + Clockwork Gears!)
        # ==================================================================
        elif boss_id == "boss_s8_chrono_twins_castor_pollux":
            for is_p in (False, True):
                sw = 1.0 if is_p else -1.0
                pb = 40 if is_p else 10
                m_arm = M2 if is_p else M1
                m_emi = M5 if is_p else M4
                m_wng = M8 if is_p else M7
                orbit = math.sin(ang + (math.pi if is_p else 0.0)) * 3.2
                cx = sw * (22.0 - act_u * 4.5)
                cy = 34.0 + orbit
                cz = sw * (4.0 if anim != "move" else -5.0)
                R_v = rot_y(-sw * (14.0 + act_u * 18.0)) @ rot_x(8.0 + act_u * 10.0)

                def vp(x: float, y: float, z: float, _cx=cx, _cy=cy, _cz=cz, _R=R_v) -> tuple[float, float, float]:
                    v = _R @ np.array([x, y, z], dtype=np.float32)
                    return (float(_cx + v[0]), float(_cy + v[1]), float(_cz + v[2]))

                # Spoked Toothed Brass Clockwork Gear Halo behind each Valkyrie!
                buf.add_toothed_gear_ring(
                    vp(0.0, 14.0, -9.0), 10.5, 13.8, 1.5, 12, 4, M3, pb,
                    rot_mat=R_v @ rot_y(sw * 10.0), phase_rad=sw * ang * 2.0,
                )
                # True Multi-Feathered Metallic Valkyrie Wing (outer dramatic sweep + inner pinion!)
                buf.add_feathered_wing(
                    vp(sw * 4.5, 16.5, -5.0), vp(sw * 15.5, 25.0, -9.0), vp(sw * 24.5, 32.0, -11.5),
                    side=sw, mat_covert=M3, mat_primary=m_wng, mat_tip=m_emi,
                    part_base=pb + 2, spread=0.98 + act_u * 0.12, flap_z=math.sin(ang) * 2.5,
                    n_feathers=8, feather_len=14.8, feather_width=3.1,
                )
                # Slender Articulated Armored Valkyrie Legs & Winged Greaves
                for sl in (-1.0, 1.0):
                    buf.add_spline_tube(
                        [vp(sl * 4.2, -1.0, 0.0), vp(sl * 4.6, -12.0, 2.5), vp(sl * 4.0, -23.0, -1.5)],
                        [3.4, 2.8, 2.6], None, mat_id=m_arm, part_id=pb + 10, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=10,
                    )
                # Pleated Valkyrie Battle-Skirt with Gold Trim
                buf.add_lofted_shell(
                    [vp(0.0, -11.5, 0.0), vp(0.0, -5.0, 0.0), vp(0.0, 1.0, 0.0)],
                    lambda vt, th: ((9.8 - 3.6 * vt) * (1.0 + 0.08 * math.cos(th * 8.0)), (8.2 - 3.0 * vt) * (1.0 + 0.08 * math.cos(th * 8.0))),
                    m_arm, pb + 11, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=8, n_sides=18, cap_start=False, rot_mat=R_v,
                )
                # Hourglass Fluted Valkyrie Cuirass + Gold Gorget & Pauldrons
                buf.add_lofted_shell(
                    [vp(0.0, 0.5, 0.0), vp(0.0, 9.5, 0.5), vp(0.0, 19.5, 0.0)],
                    lambda vt, th: (6.0 + 3.4 * math.sin(vt * math.pi * 0.85), 5.2 + 2.6 * math.sin(vt * math.pi * 0.85)),
                    m_arm, pb + 12, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=18, rot_mat=R_v,
                )
                buf.sculpt_ellipsoid(vp(0.0, 12.5, 6.8), (2.8, 3.4, 1.8), m_emi, pb + 13, local_rot=R_v)
                for sp_x in (-1.0, 1.0):
                    buf.sculpt_ellipsoid(vp(sp_x * 10.5, 17.5, 0.0), (4.6, 3.8, 4.4), M3, pb + 14, local_rot=R_v)
                # Crested Valkyrie Helm with Winged Cheek-Fins & Blazing T-Visor
                hc = vp(0.0, 26.8, 1.0)
                buf.sculpt_ellipsoid(hc, (6.0, 6.8, 6.4), m_arm, pb + 15, local_rot=R_v)
                buf.add_spline_tube([(hc[0], hc[1] + 3.0, hc[2] + 5.5), (hc[0], hc[1] + 9.5, hc[2] + 1.0), (hc[0], hc[1] + 6.0, hc[2] - 7.5)], [1.2, 2.2, 0.8], None, mat_id=M3, part_id=pb + 16, n_rings=8, n_sides=8)
                buf.sculpt_ellipsoid((hc[0], hc[1] + 0.2, hc[2] + 5.6), (4.2, 1.5, 1.8), m_emi, pb + 17, local_rot=R_v)
                # Ornate Twin Chrono-Glaives & Sun-Crested Kite Shield!
                hd_w = vp(sw * (12.5 - act_u * 6.0), 7.5 + act_u * 5.0, 10.0 + act_u * 9.0)
                buf.add_spline_tube([vp(sw * 10.5, 16.0, 0.0), vp(sw * 13.0, 11.0, 5.0), hd_w], [2.8, 2.4, 2.6], None, mat_id=m_arm, part_id=pb + 18, n_rings=8, n_sides=8)
                tip_w = vp(sw * (14.5 - act_u * 15.0), 22.0 + act_u * 6.0, 22.0 + act_u * 12.0)
                buf.add_ornate_blade(hd_w, tip_w, width=3.4, thickness=1.35, mat_blade=m_arm, mat_fuller=m_emi, mat_guard=M3, part_id=pb + 19, side_hint=(0.0, 1.0, 0.0), guard_span=1.6)
                if not is_p:
                    # Castor carries an ornate curved Sun-Crested Kite Shield on inner arm!
                    hd_s = vp(10.5, 8.5, 9.5)
                    buf.add_billowing_cloth(
                        [(hd_s[0] - 5.5, hd_s[1] + 8.5, hd_s[2] + 1.5), (hd_s[0], hd_s[1] + 10.5, hd_s[2] + 4.0), (hd_s[0] + 5.5, hd_s[1] + 8.5, hd_s[2] + 1.5)],
                        [(hd_s[0] - 3.5, hd_s[1] - 7.5, hd_s[2] + 1.0), (hd_s[0], hd_s[1] - 11.0, hd_s[2] + 3.5), (hd_s[0] + 3.5, hd_s[1] - 7.5, hd_s[2] + 1.0)],
                        M3, pb + 20, belly=2.4, belly_dir=(0.0, 0.0, 1.0), tatter_amp=0.0, n_u=8, n_v=8, trim_mat=M1,
                    )

        # ==================================================================
        # #S9: VERDANT BEHEMOTH SYLVANUS (Gnarled Bark Treant-Dragon + Roaring Spirit Face + 18-Petal Crystal Lotus!)
        # ==================================================================
        elif boss_id == "boss_s9_verdant_behemoth_sylvanus":
            st = math.sin(ang) * 6.0 if anim == "move" else 0.0
            bob = 25.0 + abs(math.cos(ang)) * (2.0 if anim == "move" else 0.6)

            # 4 Muscular Multi-Jointed Gnarled Root-Legs ending in Triple Wooden Talons (shared part_id=10!)
            for ri, (rx, rz, ph) in enumerate(((-18.0, 12.0, 0.0), (18.0, 12.0, 3.14), (-19.0, -13.0, 3.14), (19.0, -13.0, 0.0))):
                lg_sw = math.sin(ang + ph) * (5.5 if anim == "move" else 0.7)
                lg_lf = max(0.0, math.cos(ang + ph)) * (4.0 if anim == "move" else 0.0)
                hip = (rx * 0.56, bob + 3.0, rz * 0.56)
                knee = (rx * 1.15, bob - 3.0 + lg_lf, rz * 1.12 + lg_sw * 0.5)
                foot = (rx * 1.38, 3.0 + lg_lf * 0.65, rz * 1.32 + lg_sw)
                buf.add_spline_tube([hip, knee, foot], [5.8, 4.4, 3.6], None, mat_id=M1, part_id=10, relief=sc.RELIEF_BARK, n_rings=12, n_sides=12)
                # Triple gnarled wooden root talons anchoring into earth
                for tc in (-0.45, 0.0, 0.45):
                    ca = math.atan2(rz, rx) + tc
                    buf.sculpt_capsule(foot, (foot[0] + math.cos(ca) * 6.2, 2.0, foot[2] + math.sin(ca) * 6.2), 2.0, 0.55, M1, 10, relief=sc.RELIEF_BARK)

            # Asymmetric Gnarled Twisted Ancient Worldtree Trunk (shared part_id=10!)
            def _trunk_prof(vt: float, th: float) -> tuple[float, float]:
                # Buttressed root-flare base -> gnarled waist -> wide knotted canopy crown
                flare = 1.0 + 0.24 * ((1.0 - vt) ** 2.0) + 0.28 * (vt ** 1.6)
                flute = 1.0 + 0.14 * math.sin(th * 6.0 + vt * 2.5) + 0.07 * math.cos(th * 11.0)
                return (14.8 * flare * flute, 13.8 * flare * flute)

            buf.add_lofted_shell(
                [(0.0, bob - 3.5, 0.0), (1.2, bob + 12.0, 0.8), (-0.8, bob + 28.5, 0.0)],
                _trunk_prof, M1, 10, relief=sc.RELIEF_BARK, n_rings=18, n_sides=26,
            )
            # Carved Roaring Hollow Tree-Spirit Face (Glowing Heartwood Maw + Wooden Brow Ridges + Bark Fangs + Moss Beard!)
            buf.sculpt_ellipsoid((0.0, bob + 12.5, 13.8), (8.2, 7.6 + act_u * 2.4, 4.8), M4, 12)
            # Gnarled Wooden Brow Arch & Cheek Roots framing glowing Emerald God-Eyes
            for se in (-1.0, 1.0):
                buf.add_spline_tube(
                    [(se * 2.0, bob + 22.8, 15.8), (se * 8.5, bob + 24.5, 15.0), (se * 14.5, bob + 21.0, 11.2)],
                    [2.4, 2.2, 1.2], None, mat_id=M1, part_id=13, relief=sc.RELIEF_BARK, n_rings=8, n_sides=8,
                )
                buf.sculpt_ellipsoid((se * 6.8, bob + 20.5, 15.4), (3.0, 2.2, 2.2), M5, 14)
            # Jagged Bark Fangs lining the roaring heartwood mouth
            for fi in (-3, -1, 1, 3):
                buf.sculpt_capsule((fi * 2.1, bob + 18.2, 16.2), (fi * 1.9, bob + 14.5, 17.2), 1.2, 0.3, M1, 15)
                buf.sculpt_capsule((fi * 1.9, bob + 7.2, 16.0), (fi * 1.7, bob + 10.6, 17.0), 1.15, 0.3, M1, 15)
            # Cascading Lush Forest Moss Beard & Shoulder Foliage Drapes!
            buf.add_billowing_cloth(
                [(-12.0, bob + 8.0, 13.0), (0.0, bob + 6.5, 15.8), (12.0, bob + 8.0, 13.0)],
                [(-10.0, bob - 8.5, 14.5), (0.0, bob - 11.5, 16.8), (10.0, bob - 8.5, 14.5)],
                M2, 16, relief=sc.RELIEF_BARK, belly=2.0, belly_dir=(0.0, 0.0, 1.0), tatter_amp=0.32, seed=11, n_u=12, n_v=8,
            )

            # Lashing Thorned Vine-Whip Tentacles with Glowing Spore Buds!
            for s_v in (-1.0, 1.0):
                whip = math.sin(ang + s_v) * 6.0
                v_pts = [
                    (s_v * 16.0, bob + 20.0, 2.0),
                    (s_v * 29.0, bob + 24.5 + whip * 0.6, 9.0 + act_u * 6.0),
                    (s_v * (35.5 + act_u * 5.0), bob + 33.5 + whip + act_u * 5.0, 15.0 + act_u * 8.0),
                ]
                buf.add_spline_tube(v_pts, [3.2, 2.0, 0.75], None, mat_id=M2, part_id=18 if s_v < 0 else 19, n_rings=12, n_sides=8)
                buf.sculpt_ellipsoid(v_pts[-1], (2.8 + act_u * 0.9, 2.8 + act_u * 0.9, 2.8), M5, 20)

            # 3-Tier 18-Petal Sculpted Blooming Crystal Lotus Crowning the Canopy!
            bloom = 0.62 + act_u * 0.36
            lotus_y = bob + 28.0
            # Moss collar beneath lotus
            for mi in range(10):
                ma = mi * math.tau / 10.0
                buf.sculpt_ellipsoid((math.cos(ma) * 18.5, lotus_y - 1.5, math.sin(ma) * 17.5), (6.5, 4.4, 6.2), M2, 21)
            # Outer 8 large deep-magenta cupped petals
            for pi in range(8):
                pa = pi * math.tau / 8.0 + ang * 0.15
                _sculpt_lotus_petal(buf, (0.0, lotus_y, 0.0), pa, tilt_rad=0.88 + act_u * 0.25, length=23.5, width=7.5, mat_id=M6, part_id=22 + (pi % 2))
            # Middle 6 radiant pink-crystal cupped petals
            for pi in range(6):
                pa = pi * math.tau / 6.0 + 0.35 - ang * 0.15
                _sculpt_lotus_petal(buf, (0.0, lotus_y + 2.5, 0.0), pa, tilt_rad=0.58 + act_u * 0.20, length=19.0, width=6.2, mat_id=M3, part_id=24 + (pi % 2))
            # Inner glowing heartwood crystal stamen core
            buf.sculpt_ellipsoid((0.0, lotus_y + 8.5, 0.0), (7.5 + act_u * 2.0, 8.8 + act_u * 2.5, 7.5 + act_u * 2.0), M4, 26)
            buf.sculpt_ellipsoid((0.0, lotus_y + 13.5, 0.0), (4.0, 5.2, 4.0), M5, 27)

        # ==================================================================
        # #S10: LEVIATHAN TIDEMASTER THALASSOR (Seamless Scaled Sea-Dragon + Webbed Fins + Poseidon Trident!)
        # ==================================================================
        elif boss_id == "boss_s10_leviathan_tidemaster":
            sway = math.sin(ang) * 7.0
            R_t = rot_y(sway * 1.4 + act_u * 22.0) @ rot_x(5.0 + act_u * 10.0)

            def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_t @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(34.0 + v[1]), float(v[2]))

            # Continuous Sinuous Scaled Sea-Dragon Tail Coils -> Muscular Upper Chest (shared part_id=10!)
            tail_pts = [
                (20.0 + sway * 0.6, 5.5, -18.5),
                (5.0 + sway * 0.4, 7.5, -21.5),
                (-17.0 - sway * 0.5, 11.0, -10.5),
                (-11.5 - sway * 0.3, 21.5, -1.5),
                (0.0, 32.5, 0.5),
                tp(0.0, 15.0, 1.0),
                tp(0.0, 24.0, 1.5),
            ]
            buf.add_spline_tube(
                tail_pts,
                lambda t: 3.2 + 10.8 * (math.sin(min(1.0, t * 0.90 + 0.10) * math.pi * 0.78) ** 0.72),
                lambda t: 2.8 + 8.8 * (math.sin(min(1.0, t * 0.90 + 0.10) * math.pi * 0.78) ** 0.72),
                mat_id=M1, part_id=10, relief=sc.RELIEF_SCALES, n_rings=26, n_sides=18,
            )
            # Sea-Foam Ventral Belly Plates & Scalloped Tail Fluke Fin!
            buf.sculpt_ellipsoid(tp(0.0, 12.5, 7.8), (8.2, 11.5, 4.2), M2, 11, local_rot=R_t, relief=sc.RELIEF_CHITIN)
            # Sweeping Webbed Caudal Tail Fin at tail tip
            t0 = tail_pts[0]
            buf.add_webbed_fin(
                [t0, (t0[0] - 2.0, t0[1] + 1.0, t0[2] - 1.0), (t0[0] - 4.0, t0[1] + 2.0, t0[2] - 2.0)],
                [(t0[0] + 14.0, t0[1] + 9.5, t0[2] - 4.0), (t0[0] + 15.5, t0[1] + 0.5, t0[2] - 6.0), (t0[0] + 11.0, t0[1] - 4.0, t0[2] - 5.0)],
                M3, M2, 12, scallop=0.30,
            )
            # Grand Scalloped Webbed Dorsal & Wing-Pectoral Sea-Dragon Fins!
            for s_f in (-1.0, 1.0):
                flap_f = math.sin(ang + s_f) * 3.5
                f_roots = [tp(s_f * 9.5, 22.0, -7.5), tp(s_f * 10.5, 14.5, -8.0), tp(s_f * 9.5, 7.0, -7.5), tp(s_f * 7.5, 0.5, -6.8)]
                f_tips = [
                    tp(s_f * 34.5, 34.0 + flap_f, -15.5),
                    tp(s_f * 38.0, 20.0 + flap_f * 0.7, -17.0),
                    tp(s_f * 32.0, 7.0 - flap_f * 0.4, -15.0),
                    tp(s_f * 22.0, -4.0, -12.0),
                ]
                buf.add_webbed_fin(f_roots, f_tips, M4, M2, 14 if s_f < 0 else 16, scallop=0.28, ray_r0=1.25, ray_r1=0.32)

            # Engraved Atlantean Bronze Pauldrons & Chest Gorget
            for s_p in (-1.0, 1.0):
                buf.sculpt_ellipsoid(tp(s_p * 15.5, 21.5, 0.5), (7.6, 5.8, 7.2), M3, 18 if s_p < 0 else 19, local_rot=R_t @ rot_z(-s_p * 22.0), relief=sc.RELIEF_FLUTED_ARMOR)
            buf.add_spline_tube([tp(-12.0, 22.5, 7.5), tp(0.0, 17.5, 11.2), tp(12.0, 22.5, 7.5)], [2.2, 2.6, 2.2], None, mat_id=M3, part_id=20, n_rings=10, n_sides=8)

            # Fierce Snarling Fanged Sea-Dragon Head, Coral Horns & Long Flowing Dragon Whiskers!
            hc = tp(0.0, 32.8, 2.8)
            buf.sculpt_ellipsoid(hc, (9.4, 8.2, 10.2), M1, 22, local_rot=R_t, relief=sc.RELIEF_SCALES)
            # Elongated Upper & Lower Dragon Snout Jaws (opening wider during attack roar!)
            buf.add_spline_tube([hc, (hc[0], hc[1] + 1.0, hc[2] + 9.5), (hc[0], hc[1] - 0.5, hc[2] + 16.5)], [6.4, 5.0, 2.8], [4.6, 3.8, 2.2], mat_id=M1, part_id=22, relief=sc.RELIEF_SCALES, n_rings=10, n_sides=12)
            jaw_drop = 2.8 + act_u * 3.8
            buf.add_spline_tube([(hc[0], hc[1] - 3.2, hc[2] + 3.5), (hc[0], hc[1] - 4.2 - jaw_drop * 0.5, hc[2] + 10.0), (hc[0], hc[1] - 3.5 - jaw_drop, hc[2] + 15.2)], [4.8, 3.8, 2.0], [2.6, 2.2, 1.4], mat_id=M2, part_id=23, n_rings=8, n_sides=10)
            # Glowing Dragon Eyes, Ivory Fangs, Swept Coral Horns & Long Sinuous Whiskers!
            for s_h in (-1.0, 1.0):
                buf.sculpt_ellipsoid((hc[0] + s_h * 5.8, hc[1] + 2.8, hc[2] + 7.2), (2.2, 1.8, 2.0), M4, 24)
                buf.sculpt_capsule((hc[0] + s_h * 2.8, hc[1] - 1.5, hc[2] + 13.8), (hc[0] + s_h * 2.4, hc[1] - 5.2, hc[2] + 14.4), 1.05, 0.22, M6, 24)
                # Swept Coral-Gold Dragon Horns
                buf.add_spline_tube(
                    [(hc[0] + s_h * 5.8, hc[1] + 6.2, hc[2] - 0.5), (hc[0] + s_h * 13.5, hc[1] + 14.5, hc[2] - 6.0), (hc[0] + s_h * 17.5, hc[1] + 22.0, hc[2] - 10.5)],
                    [2.4, 1.6, 0.35], None, mat_id=M3, part_id=25, ridge_amp=0.14, ridge_freq=5, n_rings=10, n_sides=8,
                )
                # Flowing Sinuous Dragon Whiskers waving in the tide!
                wh_w = math.sin(ang + s_h) * 3.5
                buf.add_spline_tube(
                    [(hc[0] + s_h * 4.0, hc[1] - 1.2, hc[2] + 13.2), (hc[0] + s_h * 13.5, hc[1] - 4.5 + wh_w, hc[2] + 15.5), (hc[0] + s_h * 21.0, hc[1] - 11.5 - wh_w, hc[2] + 11.0)],
                    [1.1, 0.72, 0.25], None, mat_id=M6, part_id=26, n_rings=10, n_sides=6,
                )

            # Muscular Scaled Arms & Ornate 3-Pronged Poseidon Abyssal Trident!
            sh_r = tp(15.5, 18.0, 0.5)
            hd_r = tp(15.0 - act_u * 8.0, 7.5 + act_u * 9.0, 12.5 + act_u * 10.0)
            buf.add_spline_tube([sh_r, tp(18.5, 11.5, 6.0), hd_r], [4.0, 3.4, 3.6], None, mat_id=M1, part_id=28, relief=sc.RELIEF_SCALES, n_rings=9, n_sides=10)
            sh_l = tp(-15.5, 18.0, 0.5)
            hd_l = tp(-16.5, 9.0, 11.0)
            buf.add_spline_tube([sh_l, tp(-19.0, 12.5, 5.5), hd_l], [4.0, 3.4, 3.6], None, mat_id=M1, part_id=29, relief=sc.RELIEF_SCALES, n_rings=9, n_sides=10)
            # Spiral-Fluted Bronze Trident Haft + Curved 3-Pronged Glowing Abyssal Fork!
            tr_b = tp(16.5 - act_u * 4.0, -14.0, 9.5)
            tr_h = tp(13.5 - act_u * 13.0, 32.0 + act_u * 8.0, 16.5 + act_u * 11.0)
            buf.add_spline_tube([tr_b, hd_r, tr_h], [1.65, 1.85, 2.0], None, mat_id=M3, part_id=30, ridge_amp=0.14, ridge_freq=4, twist=4.0, n_rings=14, n_sides=8)
            # Ornate curved bronze trident crossbar + 3 barbed glowing prongs!
            buf.add_spline_tube(
                [(tr_h[0] - 9.0, tr_h[1] + 3.0, tr_h[2]), tr_h, (tr_h[0] + 9.0, tr_h[1] + 3.0, tr_h[2])],
                [1.4, 2.2, 1.4], None, mat_id=M3, part_id=31, n_rings=9, n_sides=8,
            )
            buf.add_ornate_blade(tr_h, (tr_h[0], tr_h[1] + 17.5, tr_h[2] + 2.0), 3.0, 1.35, M3, M4, M5, 31, side_hint=(0.0, 0.0, 1.0), guard_span=0.0)
            for sp_t in (-1.0, 1.0):
                p_pr0 = (tr_h[0] + sp_t * 8.2, tr_h[1] + 2.5, tr_h[2])
                p_pr1 = (tr_h[0] + sp_t * 9.8, tr_h[1] + 9.5, tr_h[2] + 1.0)
                p_pr2 = (tr_h[0] + sp_t * 6.5, tr_h[1] + 15.0, tr_h[2] + 1.8)
                buf.add_spline_tube([p_pr0, p_pr1, p_pr2], [1.7, 1.3, 0.28], None, mat_id=M4, part_id=31, n_rings=8, n_sides=8)

        # ==================================================================
        # #S11: ECLIPSE ARCHBISHOP SOLARIS (Heroic 104px Pontiff + Brocade Robes + Sun-Mask + 16-Ray Black-Sun Halo!)
        # ==================================================================
        elif boss_id == "boss_s11_eclipse_archbishop_solaris":
            hover = 15.0 + s * 2.8 + act_u * 3.5
            R_t = rot_y(math.sin(ang) * 7.0) @ rot_x(-4.0 + act_u * 10.0)

            def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_t @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(hover + v[1]), float(v[2]))

            # Immense 16-Ray Flaming Black-Sun Eclipse Halo behind High Pontiff!
            halo_c = tp(0.0, 44.0, -10.5)
            buf.add_toothed_gear_ring(halo_c, 16.5, 20.5, 1.9, 16, 0, M3, 10, rot_mat=R_t, phase_rad=ang * 0.8)
            for ri in range(16):
                ra = ri * math.tau / 16.0 + ang * 0.8
                r0 = (halo_c[0] + math.cos(ra) * 19.5, halo_c[1] + math.sin(ra) * 19.5, halo_c[2])
                r_len = 9.5 if ri % 2 == 0 else 5.8
                r1 = (halo_c[0] + math.cos(ra) * (19.5 + r_len + act_u * 3.0), halo_c[1] + math.sin(ra) * (19.5 + r_len + act_u * 3.0), halo_c[2])
                buf.add_spline_tube([r0, (0.5 * (r0[0] + r1[0]), 0.5 * (r0[1] + r1[1]), r0[2] - 0.8), r1], [1.7, 1.1, 0.25], None, mat_id=M4 if ri % 2 == 0 else M3, part_id=11, n_rings=6, n_sides=6)

            # Layered Flowing Liturgical Robes with Gold Brocade Hem (curved multi-pleat skirt, ZERO stiff cylinder!)
            def _robe_prof(vt: float, th: float) -> tuple[float, float]:
                # Sweeping flared cathedral gown at bottom -> cinched gold sash waist -> draped shoulder cape
                base_r = 18.5 * ((1.0 - vt) ** 0.72) + 8.5
                waist = -3.8 * math.exp(-((vt - 0.58) * 4.5) ** 2.0)
                pleat = (1.4 * (1.0 - vt)) * math.cos(th * 8.0 + ang * 0.6)
                return (max(4.0, base_r + waist + pleat), max(3.6, (base_r + waist) * 0.84 + pleat))

            buf.add_lofted_shell(
                [tp(0.0, -3.0, 0.0), tp(0.0, 22.0, 0.0), tp(0.0, 44.0, 0.0)],
                _robe_prof, M2, 12, relief=sc.RELIEF_BROCADE, n_rings=20, n_sides=26, rot_mat=R_t,
            )
            # Billowing Royal Crimson Pontiff Chasuble & Back Mantle with Gold Trim!
            buf.add_billowing_cloth(
                [tp(-15.5, 42.5, -5.5), tp(0.0, 44.5, -7.2), tp(15.5, 42.5, -5.5)],
                [tp(-21.5, 4.0, -14.5), tp(0.0, 1.5, -17.0), tp(21.5, 4.0, -14.5)],
                M6, 13, relief=sc.RELIEF_BROCADE, belly=5.0, pleat_amp=1.9, pleat_freq=4, tatter_amp=0.14, seed=29, trim_mat=M3,
            )
            # Draped Pearl-White Liturgical Shoulder Mantle (Mozzetta) + Crimson Front Stole
            buf.add_lofted_shell(
                [tp(0.0, 31.5, 0.0), tp(0.0, 39.5, 0.0), tp(0.0, 45.2, 0.0)],
                lambda vt, th: ((16.5 - 5.2 * vt) * (1.0 + 0.06 * math.cos(th * 8.0)), (13.5 - 4.2 * vt)),
                M1, 14, relief=sc.RELIEF_BROCADE, n_rings=10, n_sides=22, cap_start=False, rot_mat=R_t,
            )
            buf.add_billowing_cloth(
                [tp(-4.8, 36.5, 11.2), tp(0.0, 37.0, 12.2), tp(4.8, 36.5, 11.2)],
                [tp(-6.0, 4.0, 16.0), tp(0.0, 2.0, 17.5), tp(6.0, 4.0, 16.0)],
                M6, 15, belly=1.6, belly_dir=(0.0, 0.0, 1.0), tatter_amp=0.06, n_u=8, n_v=10, trim_mat=M3,
            )

            # Draped Bell-Sleeved Arms holding Sun-Monstrance Crosier Staff & Floating Lunar Crescent Orb!
            hd_l = tp(-19.0, 34.0 + act_u * 8.0, 12.5 + act_u * 6.0)
            hd_r = tp(19.0, 32.0 + act_u * 7.5, 12.0 + act_u * 6.0)
            buf.add_spline_tube([tp(-13.5, 40.5, 0.0), tp(-18.5, 34.0, 5.5), hd_l], [4.5, 5.8, 3.6], None, mat_id=M1, part_id=16, n_rings=10, n_sides=10)
            buf.add_spline_tube([tp(13.5, 40.5, 0.0), tp(18.5, 34.0, 5.5), hd_r], [4.5, 5.8, 3.6], None, mat_id=M1, part_id=17, n_rings=10, n_sides=10)
            # Levitating Lunar Crescent Orb over Left Palm
            orb_l = (hd_l[0] - 2.0, hd_l[1] + 9.5, hd_l[2] + 3.5)
            buf.sculpt_ellipsoid(orb_l, (4.8 + act_u * 1.4, 4.8 + act_u * 1.4, 4.8), M5, 18)
            buf.add_toothed_gear_ring(orb_l, 6.2, 7.6, 0.9, 8, 0, M3, 19, rot_mat=rot_y(ang * 45.0) @ rot_x(30.0))
            # Ornate Golden Sun-Monstrance Crosier Staff in Right Hand
            st_b = tp(20.5, -2.0, 9.0)
            st_t = (hd_r[0] + 2.0, hd_r[1] + 24.0, hd_r[2] + 2.5)
            buf.add_spline_tube([st_b, hd_r, st_t], [1.45, 1.65, 1.85], None, mat_id=M3, part_id=20, n_rings=12, n_sides=8)
            buf.add_toothed_gear_ring((st_t[0], st_t[1] + 5.5, st_t[2]), 5.0, 7.2, 1.2, 10, 4, M3, 21, rot_mat=R_t, phase_rad=ang)
            buf.sculpt_ellipsoid((st_t[0], st_t[1] + 5.5, st_t[2]), (3.4, 3.4, 2.4), M4, 22)

            # Tall Sculpted Papal Mitre & Weeping Golden Sun-Mask!
            hc = tp(0.0, 53.5, 2.0)
            buf.sculpt_ellipsoid(hc, (7.6, 8.8, 7.8), M3, 24, local_rot=R_t, relief=sc.RELIEF_FLUTED_ARMOR)
            # Tall Pointed Gothic Papal Mitre Crown rising cleanly above mask
            buf.add_lofted_shell(
                [(hc[0], hc[1] + 4.0, hc[2]), (hc[0], hc[1] + 13.5, hc[2]), (hc[0], hc[1] + 22.5, hc[2])],
                lambda vt, th: (8.2 * (1.0 - 0.78 * (vt ** 1.3)), 7.8 * (1.0 - 0.72 * (vt ** 1.3))),
                M1, 25, relief=sc.RELIEF_BROCADE, n_rings=12, n_sides=18, rot_mat=R_t,
            )
            # Sunburst Mask Rays radiating around golden face
            for sr in range(8):
                sa = sr * math.tau / 8.0
                buf.sculpt_capsule(
                    (hc[0] + math.cos(sa) * 6.5, hc[1] + math.sin(sa) * 7.2, hc[2] + 3.0),
                    (hc[0] + math.cos(sa) * 11.2, hc[1] + math.sin(sa) * 11.5, hc[2] + 2.0),
                    1.15, 0.25, M3, 26,
                )

            def _s11_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _hc=hc, _Rt=R_t) -> None:
                for se in (-1.0, 1.0):
                    sc.paint_glow_eye(albedo, emissive, rb, (_hc[0] + se * 3.0, _hc[1] + 0.8, _hc[2] + 7.6), (255, 250, 210), (255, 178, 36), w_px=2, h_px=1, head_rot=_Rt)
            post_fn = _s11_post

        # ==================================================================
        # #S12: AETHERION ETERNAL ARCHITECT (6 Grand Multi-Feathered Seraph Wings + Galaxy Core + Divine Armor!)
        # ==================================================================
        else:
            hover = 30.0 + s * 2.8 + act_u * 3.0
            R_t = rot_y(math.sin(ang) * 9.0 + act_u * 14.0) @ rot_x(-4.0 + act_u * 8.0)

            def tp(x: float, y: float, z: float) -> tuple[float, float, float]:
                v = R_t @ np.array([x, y, z], dtype=np.float32)
                return (float(v[0]), float(hover + v[1]), float(v[2]))

            # 6 MAGNIFICENT MULTI-FEATHERED SERAPHIC WINGS (Upper Gold, Middle Astral-Sapphire, Lower Stardust-Gold!)
            for sw in (-1.0, 1.0):
                fl = math.sin(ang + sw * 0.6) * 2.8
                # Upper Seraph Pair (Golden Primaries)
                buf.add_feathered_wing(
                    tp(sw * 8.5, 24.5, -7.0), tp(sw * 24.5, 36.5 + fl, -12.0), tp(sw * 39.5, 44.5 + fl, -15.0),
                    side=sw, mat_covert=M3, mat_primary=M7, mat_tip=M6, part_base=10 if sw < 0 else 16,
                    spread=0.95 + act_u * 0.08, flap_z=fl, n_feathers=8, feather_len=15.4, feather_width=3.1,
                )
                # Middle Astral Pair (Sapphire-Cyan Primaries)
                buf.add_feathered_wing(
                    tp(sw * 8.0, 15.5, -8.0), tp(sw * 24.0, 20.5 - fl * 0.5, -13.0), tp(sw * 38.5, 23.0 - fl * 0.7, -16.0),
                    side=sw, mat_covert=M1, mat_primary=M8, mat_tip=M4, part_base=22 if sw < 0 else 28,
                    spread=0.96 + act_u * 0.08, flap_z=-fl * 0.6, n_feathers=8, feather_len=14.4, feather_width=3.0,
                )
                # Lower Celestial Pair (Golden-Amethyst Trailing Pinions)
                buf.add_feathered_wing(
                    tp(sw * 7.5, 7.0, -7.5), tp(sw * 18.5, 5.5 - fl * 0.8, -12.0), tp(sw * 29.0, 1.5 - fl, -14.5),
                    side=sw, mat_covert=M2, mat_primary=M7, mat_tip=M5, part_base=34 if sw < 0 else 40,
                    spread=0.92, flap_z=-fl * 0.8, n_feathers=6, feather_len=13.0, feather_width=2.8,
                )

            # Articulated Levitating Divine Armored Legs + Billowing Astral Silk Ribbons (NO bottom cone stub!)
            for sl in (-1.0, 1.0):
                bend = 2.0 if sl > 0 else -1.5
                buf.add_spline_tube(
                    [tp(sl * 5.8, -2.0, 0.0), tp(sl * 6.5, -13.5, 3.8 + bend), tp(sl * 5.2, -25.5, -1.8 + bend)],
                    [4.4, 3.5, 2.8], None, mat_id=M2, part_id=46 if sl < 0 else 47, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=12,
                )
                buf.sculpt_ellipsoid(tp(sl * 6.5, -13.0, 6.2 + bend), (2.6, 3.4, 1.8), M3, 46 if sl < 0 else 47)
            # Twin Flowing Astral Silk Sashes trailing gracefully from waist!
            buf.add_billowing_cloth(
                [tp(-10.5, 1.5, -6.5), tp(0.0, 2.0, -7.8), tp(10.5, 1.5, -6.5)],
                [tp(-15.5, -24.0, -14.5), tp(0.0, -26.5, -16.5), tp(15.5, -24.0, -14.5)],
                M2, 48, relief=sc.RELIEF_BROCADE, belly=3.8, pleat_amp=1.5, pleat_freq=3, tatter_amp=0.16, seed=37, trim_mat=M3,
            )

            # Sculpted Celestial God-Plate Cuirass + Recessed Swirling Singularity Galaxy Chest Core!
            buf.add_lofted_shell(
                [tp(0.0, -3.5, 0.0), tp(0.0, 12.0, 0.5), tp(0.0, 27.5, 0.0)],
                lambda vt, th: (8.6 + 6.4 * math.sin(vt * math.pi * 0.78), 7.2 + 3.8 * math.sin(vt * math.pi * 0.80)),
                M1, 50, relief=sc.RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=22, rot_mat=R_t,
            )
            buf.sculpt_ellipsoid(tp(0.0, 15.5, 10.6), (5.0 + act_u * 1.4, 5.8 + act_u * 1.4, 3.2), M5, 51, local_rot=R_t)
            buf.sculpt_ellipsoid(tp(0.0, 15.5, 12.6), (2.6, 3.2, 2.0), M4, 52, local_rot=R_t)
            # Sweeping Crescent Golden Seraph Pauldrons
            for s_p in (-1.0, 1.0):
                buf.sculpt_ellipsoid(tp(s_p * 16.0, 23.5, 0.0), (7.4, 5.4, 6.8), M3, 53 if s_p < 0 else 54, local_rot=R_t @ rot_z(-s_p * 25.0))
                buf.add_spline_tube(
                    [tp(s_p * 15.0, 26.5, 0.5), tp(s_p * 22.0, 31.5, 0.0), tp(s_p * 24.5, 36.5, -2.0)],
                    [2.1, 1.4, 0.35], None, mat_id=M1, part_id=53 if s_p < 0 else 54, n_rings=8, n_sides=8,
                )

            # Divine Crown-Mask with Third Eye & Rotating Zodiac Astrolabe Halo!
            hc = tp(0.0, 35.8, 1.5)
            buf.sculpt_ellipsoid(hc, (7.6, 8.8, 8.0), M1, 56, local_rot=R_t)
            buf.add_crown_filigree((hc[0], hc[1] + 5.0, hc[2]), 7.4, 11.5, 6, M3, M2, M6, 57, rot_mat=R_t)
            buf.add_toothed_gear_ring((hc[0], hc[1] + 4.0, hc[2] - 7.5), 11.5, 14.2, 1.3, 12, 0, M3, 62, rot_mat=R_t, phase_rad=ang)
            buf.sculpt_ellipsoid((hc[0], hc[1] + 3.4, hc[2] + 7.6), (1.7, 2.4, 1.4), M6, 63, local_rot=R_t)

            # Left Hand Levitating Ringed Saturn-Nebula Planetoid + Right Hand Wielding Comet Astral Greatsword!
            hd_l = tp(-18.5, 15.0 + act_u * 8.0, 13.5 + act_u * 6.0)
            hd_r = tp(18.0 - act_u * 10.0, 13.5 + act_u * 6.0, 12.5 + act_u * 10.0)
            buf.add_spline_tube([tp(-15.5, 21.0, 0.0), tp(-19.5, 15.5, 6.0), hd_l], [3.6, 3.0, 3.0], None, mat_id=M1, part_id=64, n_rings=9, n_sides=10)
            buf.add_spline_tube([tp(15.5, 21.0, 0.0), tp(19.5, 15.5, 6.0), hd_r], [3.6, 3.0, 3.0], None, mat_id=M1, part_id=65, n_rings=9, n_sides=10)
            pl_c = (hd_l[0] - 2.0, hd_l[1] + 9.5, hd_l[2] + 3.5)
            buf.sculpt_ellipsoid(pl_c, (5.2 + act_u * 1.4, 5.2 + act_u * 1.4, 5.2), M5, 66)
            buf.add_toothed_gear_ring(pl_c, 7.6, 9.2, 0.9, 8, 0, M3, 67, rot_mat=rot_x(62.0) @ rot_y(ang * 40.0))
            tip_s = tp(23.5 - act_u * 26.0, 34.0 + act_u * 8.0, 25.0 + act_u * 11.0)
            buf.add_ornate_blade(hd_r, tip_s, width=4.6, thickness=1.75, mat_blade=M1, mat_fuller=M4, mat_guard=M3, part_id=68, side_hint=(0.0, 1.0, 0.0), guard_span=2.0)

            def _s12_post(albedo: np.ndarray, emissive: np.ndarray, rb: sc.SculptBuffer, _hc=hc, _Rt=R_t) -> None:
                for se in (-1.0, 1.0):
                    sc.paint_glow_eye(albedo, emissive, rb, (_hc[0] + se * 3.0, _hc[1] + 0.0, _hc[2] + 7.8), (222, 255, 255), (62, 218, 255), w_px=2, h_px=1, head_rot=_Rt)
            post_fn = _s12_post

        # Project this action column's SculptScene across all 24 camera angles (8 Yaw x 3 Pitch)!
        for r_idx, pitch_deg, yaw in views:
            foot_row = 21.0 if pitch_deg > 20.0 else (17.5 if pitch_deg < 0.0 else 14.5)
            if boss_id in ("boss_s1_prism_slime_emperor", "boss_s2_astral_watcher_oculus", "boss_s4_vespera_matriarch"):
                foot_row = 22.0 if pitch_deg > 20.0 else (18.5 if pitch_deg < 0.0 else 15.5)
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
