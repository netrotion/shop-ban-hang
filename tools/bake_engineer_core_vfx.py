"""Bake Core True 2D3D Pixel-PBR Assets for Class #11: Engineer (Kỹ Sư Cơ Khí Aether).

Produces:
  - assets/ui/class_icon_engineer.png (24x24 brass gear + glowing cyan Tesla wrench emblem)
  - assets/vfx/vfx_engineer_turret_{albedo,normal,emissive}.png (8x3 of 64x64 = 512x192 Multi-Pitch tripod auto-turret)
  - assets/vfx/vfx_engineer_drone_{albedo,normal,emissive}.png (8x3 of 48x48 = 384x144 Multi-Pitch hovering gyro-drone)
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
for _p in (str(TOOLS_DIR), str(SKILL_SCRIPTS)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from lib_pixel_pbr import rot_x, rot_y, rot_z
from lib_boss_sculptor import RELIEF_FLUTED_ARMOR, SculptBuffer, shade_sculpt_buffer
from lib_item_sculptor import ItemSculptBuilder, build_item_palettes, render_icon_32

ASSETS = ROOT / "assets"
PITCH_DEGS = (8.5, 28.0, -16.0)
M_BRASS, M_STEEL, M_COPPER, M_CYAN, M_GOLD, M_AMBER = 1, 2, 3, 4, 5, 6


def _build_engineer_emblem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    # 8-tooth precision brass gear wheel
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.2, 2.0, M_BRASS, part_id=1, n_seg=20, n_sides=8)
    for ti in range(8):
        ang = ti * math.tau / 8.0
        tx, ty = math.cos(ang) * 10.6, 14.0 + math.sin(ang) * 10.6
        sc.sculpt_capsule((tx * 0.85, 14.0 + (ty - 14.0) * 0.85, 0.0), (tx, ty, 0.0), 1.8, 1.5, M_GOLD, part_id=2, flat_caps=True)
    # Dark steel hub + glowing cyan Tesla core
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (4.6, 4.6, 2.6), M_STEEL, part_id=3)
    sc.add_faceted_gem((0.0, 14.0, 2.4), (3.1, 3.1, 2.6), M_CYAN, part_id=4, n_sides=6)
    # Diagonal Engineer Wrench overlaid across gear
    sc.sculpt_capsule((-7.8, 6.2, 3.4), (5.2, 19.2, 3.6), 1.45, 1.45, M_STEEL, part_id=5)
    sc.sculpt_capsule((4.2, 19.8, 3.8), (7.6, 22.8, 3.8), 1.5, 1.2, M_GOLD, part_id=6)
    sc.sculpt_capsule((6.4, 17.6, 3.8), (9.8, 20.6, 3.8), 1.5, 1.2, M_GOLD, part_id=6)
    sc.sculpt_ellipsoid((-8.0, 6.0, 3.6), (2.0, 2.0, 1.8), M_AMBER, part_id=7)


def _bake_class_icon_engineer(pals: dict[str, list[tuple[int, int, int]]]) -> Path:
    spec = {
        "item_id": "class_icon_engineer",
        "icon_file": "class_icon_engineer.png",
        "style": "carry",
        "build_fn": _build_engineer_emblem,
        "mats": {
            M_BRASS: "brass",
            M_STEEL: "silver",
            M_COPPER: "copper",
            M_CYAN: "aether_cyan",
            M_GOLD: "gold",
            M_AMBER: "solar_gold",
        },
        "emissive": {
            M_CYAN: ((175, 252, 255), (56, 208, 255)),
            M_AMBER: ((255, 240, 150), (255, 168, 42)),
        },
        "spec_mats": {M_BRASS, M_STEEL, M_GOLD},
        "icon_tilt_deg": 0.0,
        "icon_yaw_deg": -10.0,
        "icon_pitch_deg": 10.0,
        "icon_fill": 27.0,
    }
    im32 = render_icon_32(spec, pals)
    im24 = im32.resize((24, 24), Image.Resampling.NEAREST)
    out = ASSETS / "ui" / "class_icon_engineer.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    im24.save(out)
    return out


def _bake_turret_sheet(pals: dict[str, list[tuple[int, int, int]]]) -> None:
    fw, fh = 64, 64
    cols, rows = 8, 3
    alb_s = Image.new("RGBA", (cols * fw, rows * fh), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (cols * fw, rows * fh), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (cols * fw, rows * fh), (0, 0, 0, 0))
    mat_pals = {
        M_BRASS: pals["brass"],
        M_STEEL: pals["dark_steel"],
        M_COPPER: pals["copper"],
        M_CYAN: pals["aether_cyan"],
        M_GOLD: pals["gold"],
        M_AMBER: pals["solar_gold"],
    }
    emi_map = {
        M_CYAN: ((175, 252, 255), (48, 206, 255)),
        M_AMBER: ((255, 242, 165), (255, 156, 36)),
    }

    for r, pitch_d in enumerate(PITCH_DEGS):
        for c in range(cols):
            sc = ItemSculptBuilder()
            yaw_head = c * 45.0
            recoil = 1.6 if (c % 2 == 1) else 0.0
            rm_h = rot_y(yaw_head)

            def hr(pt: tuple[float, float, float]) -> tuple[float, float, float]:
                v = rm_h @ np.array(pt, dtype=np.float32)
                return (float(v[0]), float(v[1]), float(v[2]))

            # 3-leg riveted tripod anchored at y=0
            for li in range(3):
                la = li * math.tau / 3.0 + 0.52
                foot = (math.cos(la) * 14.5, 1.2, math.sin(la) * 14.5)
                knee = (math.cos(la) * 8.2, 8.8, math.sin(la) * 8.2)
                hub = (0.0, 12.6, 0.0)
                sc.sculpt_capsule(foot, knee, 2.0, 1.9, M_STEEL, part_id=1)
                sc.sculpt_capsule(knee, hub, 2.2, 2.1, M_BRASS, part_id=2)
                sc.sculpt_ellipsoid(foot, (2.8, 1.4, 2.8), M_COPPER, part_id=3)

            # Central swivel pedestal & glowing cyan power capacitor
            sc.sculpt_capsule((0.0, 9.2, 0.0), (0.0, 18.8, 0.0), 4.6, 4.2, M_STEEL, part_id=4, relief=RELIEF_FLUTED_ARMOR)
            sc.add_ring_torus((0.0, 15.2, 0.0), 5.2, 1.35, M_CYAN, part_id=5, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)

            # Rotating twin-barrel brass turret housing
            sc.sculpt_ellipsoid(hr((0.0, 21.8, -recoil * 0.5)), (7.2, 5.4, 8.4), M_BRASS, part_id=6, local_rot=rm_h, relief=RELIEF_FLUTED_ARMOR)
            sc.sculpt_ellipsoid(hr((0.0, 26.8, -1.0)), (4.4, 2.4, 4.6), M_GOLD, part_id=7, local_rot=rm_h)
            # Twin barrels + muzzle glow on firing cols
            for sx in (-3.2, 3.2):
                sc.sculpt_capsule(hr((sx, 21.4, 3.2 - recoil)), hr((sx, 21.4, 17.0 - recoil)), 1.65, 1.55, M_STEEL, part_id=8)
                sc.sculpt_ellipsoid(hr((sx, 21.4, 17.0 - recoil)), (2.2, 2.2, 1.5), M_GOLD, part_id=9, local_rot=rm_h)
                if c % 2 == 1:
                    sc.sculpt_ellipsoid(hr((sx, 21.4, 19.6 - recoil)), (2.3, 2.3, 2.8), M_AMBER, part_id=10, local_rot=rm_h)
            # Side copper drum + Tesla coil spire
            sc.sculpt_ellipsoid(hr((6.8, 20.6, -0.8)), (3.2, 3.4, 4.2), M_COPPER, part_id=11, local_rot=rm_h)
            sc.sculpt_capsule(hr((-4.8, 23.4, -3.6)), hr((-4.8, 32.8, -3.6)), 1.15, 0.95, M_STEEL, part_id=12)
            sc.add_faceted_gem(hr((-4.8, 34.0, -3.6)), (2.2, 2.4, 2.2), M_CYAN, part_id=13)

            buf = SculptBuffer(fw, fh, pitch_deg=pitch_d, foot_row_from_bottom=11.0)
            buf.set_camera_yaw(-14.0)
            sc.render_transformed(buf, scale=1.0, min_capsule_r=0.0)
            alb, nrm, emi = shade_sculpt_buffer(buf, mat_pals, emissive_mats=emi_map, spec_mat_ids={M_BRASS, M_GOLD, M_STEEL})
            alb_s.paste(alb, (c * fw, r * fh))
            nrm_s.paste(nrm, (c * fw, r * fh))
            emi_s.paste(emi, (c * fw, r * fh))

    out_dir = ASSETS / "vfx"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_s.save(out_dir / "vfx_engineer_turret_albedo.png")
    nrm_s.save(out_dir / "vfx_engineer_turret_normal.png")
    emi_s.save(out_dir / "vfx_engineer_turret_emissive.png")


def _bake_drone_sheet(pals: dict[str, list[tuple[int, int, int]]]) -> None:
    fw, fh = 48, 48
    cols, rows = 8, 3
    alb_s = Image.new("RGBA", (cols * fw, rows * fh), (0, 0, 0, 0))
    nrm_s = Image.new("RGBA", (cols * fw, rows * fh), (128, 128, 255, 0))
    emi_s = Image.new("RGBA", (cols * fw, rows * fh), (0, 0, 0, 0))
    mat_pals = {
        M_BRASS: pals["brass"],
        M_STEEL: pals["dark_steel"],
        M_COPPER: pals["copper"],
        M_CYAN: pals["aether_cyan"],
        M_GOLD: pals["gold"],
        M_AMBER: pals["solar_gold"],
    }
    emi_map = {
        M_CYAN: ((175, 252, 255), (48, 206, 255)),
        M_AMBER: ((255, 242, 165), (255, 156, 36)),
    }

    for r, pitch_d in enumerate(PITCH_DEGS):
        for c in range(cols):
            sc = ItemSculptBuilder()
            spin = c * (math.tau / 8.0)
            bob = math.sin(spin) * 1.4
            cy = 14.0 + bob

            sc.sculpt_ellipsoid((0.0, cy, 0.0), (6.6, 5.2, 6.6), M_BRASS, part_id=1, relief=RELIEF_FLUTED_ARMOR)
            sc.add_faceted_gem((0.0, cy + 0.4, 5.8), (3.0, 2.8, 2.2), M_CYAN, part_id=2)
            sc.add_ring_torus((0.0, cy + 1.2, 0.0), 10.6, 1.15, M_GOLD, part_id=3, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)
            for ki in range(4):
                ka = spin + ki * (math.tau / 4.0)
                kx, kz = math.cos(ka) * 11.4, math.sin(ka) * 11.4
                sc.sculpt_capsule((0.0, cy, 0.0), (kx, cy + 1.2, kz), 1.0, 1.0, M_STEEL, part_id=4)
                sc.sculpt_ellipsoid((kx, cy + 1.8, kz), (2.8, 1.1, 2.8), M_GOLD, part_id=5)
                sc.sculpt_ellipsoid((kx, cy + 0.3, kz), (1.5, 1.2, 1.5), M_AMBER if (ki % 2 == 0) else M_CYAN, part_id=6)
            sc.sculpt_capsule((0.0, cy - 4.8, 0.0), (0.0, cy - 4.8, 8.2), 1.15, 1.05, M_STEEL, part_id=7)
            sc.sculpt_ellipsoid((0.0, cy - 4.8, 8.8), (1.5, 1.5, 1.5), M_AMBER, part_id=8)

            buf = SculptBuffer(fw, fh, pitch_deg=pitch_d, foot_row_from_bottom=10.5)
            buf.set_camera_yaw(-14.0)
            sc.render_transformed(buf, scale=1.0, min_capsule_r=0.0)
            alb, nrm, emi = shade_sculpt_buffer(buf, mat_pals, emissive_mats=emi_map, spec_mat_ids={M_BRASS, M_GOLD, M_STEEL})
            alb_s.paste(alb, (c * fw, r * fh))
            nrm_s.paste(nrm, (c * fw, r * fh))
            emi_s.paste(emi, (c * fw, r * fh))

    out_dir = ASSETS / "vfx"
    out_dir.mkdir(parents=True, exist_ok=True)
    alb_s.save(out_dir / "vfx_engineer_drone_albedo.png")
    nrm_s.save(out_dir / "vfx_engineer_drone_normal.png")
    emi_s.save(out_dir / "vfx_engineer_drone_emissive.png")


def main() -> None:
    pals = build_item_palettes()
    ico = _bake_class_icon_engineer(pals)
    _bake_turret_sheet(pals)
    _bake_drone_sheet(pals)
    print(f"[EngineerCoreVFX] Baked {ico}, vfx_engineer_turret (512x192), vfx_engineer_drone (384x144) OK!")


if __name__ == "__main__":
    main()
