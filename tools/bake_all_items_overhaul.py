"""
Unified Master High-Detail 2D3D / HD-2D Item Assets Overhaul Baker.

Aggregates all 5 modular sculpting packs under `tools/item_sculpts/`:
  1. base_arsenal_and_stations.py         (23 specs: Base 0..12, 14..18, 45..47 + item_dirt, item_platform)
  2. base_materials_and_gear.py           (27 specs: Base 13, 19..44)
  3. ext_weapons.py                       (23 specs: Ext 0..19, 68, 70, 71)
  4. ext_armors.py                        (27 specs: Ext 20..46)
  5. ext_accessories_and_consumables.py   (22 specs: Ext 47..67, 69 + 12 UI icons 24x24)

Produces:
  - 121 crisp 32x32 Pixel-PBR inventory/hotbar/workshop icons in `assets/items/*.png`
  - Base 4-angle held atlas `assets/items/held_items_2d3d_{albedo,normal,emissive}.png` (384x1152, 48 slots)
  - Extended 4-angle held atlas `assets/items/held_items_ext_2d3d_{albedo,normal,emissive}.png` (576x1152, 72 slots)
  - 12 crisp 24x24 UI icons in `assets/ui/*.png`
  - Refreshes `assets/vfx/prop_wings_2d3d_{albedo,normal,emissive}.png` (512x512)
  - Contact sheets:
      * `exports/showcase_all_119_items_overhaul_sheet.png`
      * `exports/showcase_66_new_items_and_wings_sheet.png`
"""

from __future__ import annotations

import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
ASSETS = ROOT / "assets"
EXPORTS = ROOT / "exports"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from lib_item_sculptor import build_item_palettes, render_item_assets


def _load_all_specs() -> list[dict[str, Any]]:
    from item_sculpts import (
        base_arsenal_and_stations,
        base_materials_and_gear,
        ext_accessories_and_consumables,
        ext_armors,
        ext_weapons,
    )

    specs: list[dict[str, Any]] = []
    specs.extend(base_arsenal_and_stations.get_specs())
    specs.extend(base_materials_and_gear.get_specs())
    specs.extend(ext_weapons.get_specs())
    specs.extend(ext_armors.get_specs())
    specs.extend(ext_accessories_and_consumables.get_specs())
    return specs


# Per-process cache so Windows `spawn` workers never pickle build_fn closures
_WORKER_SPECS: list[dict[str, Any]] | None = None
_WORKER_PALETTES: dict[str, list[tuple[int, int, int]]] | None = None


def _render_worker_idx(spec_idx: int) -> tuple[
    int,
    str,
    str | None,
    str | None,
    int | None,
    bytes | None,
    list[tuple[bytes, bytes, bytes]] | None,
]:
    global _WORKER_SPECS, _WORKER_PALETTES
    if _WORKER_SPECS is None:
        _WORKER_SPECS = _load_all_specs()
        _WORKER_PALETTES = build_item_palettes()
    spec = _WORKER_SPECS[spec_idx]
    icon_img, held_bands = render_item_assets(spec, _WORKER_PALETTES)
    icon_bytes = icon_img.tobytes() if icon_img is not None else None
    bands_bytes = (
        [(a.tobytes(), n.tobytes(), e.tobytes()) for (a, n, e) in held_bands]
        if held_bands is not None
        else None
    )
    return (
        spec_idx,
        spec["item_id"],
        spec.get("icon_file"),
        spec.get("atlas"),
        spec.get("slot"),
        icon_bytes,
        bands_bytes,
    )


def _check_border_clean(img: Image.Image) -> bool:
    a = np.asarray(img)[..., 3] > 0
    return not bool(np.any(a[0, :]) or np.any(a[-1, :]) or np.any(a[:, 0]) or np.any(a[:, -1]))


def _verify_gamedata_icons(items_dir: Path) -> int:
    gd_path = ROOT / "scripts" / "core" / "game_data.gd"
    gd_txt = gd_path.read_text("utf-8")
    items_block = gd_txt.split("const ITEMS")[1].split("\nconst ")[0]
    pairs = re.findall(
        r'\n\t"([a-z0-9_]+)":\s*\{[^\}]*?"icon":\s*"res://assets/items/([a-z0-9_]+\.png)"',
        items_block,
    )
    missing = []
    for item_id, fname in pairs:
        p = items_dir / fname
        if not p.exists():
            missing.append((item_id, fname))
    assert not missing, f"Missing GameData.ITEMS icons on disk: {missing}"
    return len(pairs)


def render_master_overhaul_sheet(
    base_icon_by_slot: dict[int, tuple[str, Image.Image]],
    ext_icon_by_slot: dict[int, tuple[str, Image.Image]],
    extra_icons: list[tuple[str, Image.Image]],
    base_alb: Image.Image,
    base_nrm: Image.Image,
    base_emi: Image.Image,
    ext_alb: Image.Image,
    ext_nrm: Image.Image,
    ext_emi: Image.Image,
    ui_icons: dict[str, Image.Image],
) -> Path:
    EXPORTS.mkdir(parents=True, exist_ok=True)
    bw = 1620
    # Sec 1: 48 base + 2 legacy = 50 icons -> 12 cols x 5 rows @ 122px = 610px
    # Sec 2: 73 ext slots -> 12 cols x 7 rows @ 122px = 854px
    # Sec 3: 8 sample items (4 base + 4 ext) x 6 views -> 4 rows @ 132px = 528px
    # Sec 4: 12 UI icons -> 1 row @ 140px
    bh = 2290
    board = Image.new("RGBA", (bw, bh), (24, 26, 40, 255))
    dr = ImageDraw.Draw(board)

    dr.rectangle((0, 0, bw, 44), fill=(16, 18, 30, 255))
    dr.text(
        (24, 14),
        "AETHERFALL 3D2D - COMPLETE 120-ITEM HIGH-DETAIL PIXEL-PBR OVERHAUL (122 ICONS 32x32 + 48 BASE & 73 EXT 4-ANGLE 48x48 ATLASES + 12 UI 24x24)",
        fill=(255, 232, 158, 255),
    )

    cols = 12
    cw, ch = 130, 122

    # --- SECTION 1: 48 BASE ITEMS + 2 LEGACY ICONS ---
    y_s1 = 56
    dr.text((24, y_s1), "1) BASE ARSENAL, STATIONS, CHARMS, MATERIALS, INGOTS, ARMOR & ACCESSORIES (48 BASE + 2 BLOCK ICONS @ 3x NEAREST):", fill=(148, 238, 224, 255))
    base_list: list[tuple[str, str, Image.Image]] = []
    for s in range(48):
        iid, im = base_icon_by_slot[s]
        base_list.append((f"B{s:02d}", iid, im))
    for iid, im in extra_icons:
        base_list.append(("EX", iid, im))
    for i, (tag, iid, im) in enumerate(base_list):
        r, c = divmod(i, cols)
        x0 = 24 + c * cw
        y0 = y_s1 + 22 + r * ch
        dr.rectangle((x0, y0, x0 + 98, y0 + 98), fill=(40, 44, 64, 255), outline=(88, 98, 130, 255))
        board.alpha_composite(im.resize((96, 96), Image.Resampling.NEAREST), (x0 + 1, y0 + 1))
        dr.text((x0, y0 + 102), f"{tag}:{iid[:13]}", fill=(224, 232, 248, 255))

    # --- SECTION 2: ALL 73 EXT ITEMS ---
    y_s2 = y_s1 + 22 + 5 * ch + 12
    dr.text((24, y_s2), "2) 10-CLASS WEAPONS, 9 BESPOKE ARMOR SETS, ACCESSORIES, ELIXIRS, ESSENCES, LOLLIPOP & HAMSTER CHARM (#00..#72 @ 3x/2x):", fill=(255, 206, 148, 255))
    for s in range(73):
        r, c = divmod(s, cols)
        x0 = 24 + c * cw
        y0 = y_s2 + 22 + r * ch
        dr.rectangle((x0, y0, x0 + 98, y0 + 98), fill=(40, 44, 64, 255), outline=(88, 98, 130, 255))
        if s in ext_icon_by_slot:
            iid, im = ext_icon_by_slot[s]
            up = im.resize((96, 96), Image.Resampling.NEAREST)
        else:
            iid = "lollipop_sp71"
            col_s, base_rs = s % 12, s // 12
            up = ext_alb.crop((col_s * 48, base_rs * 48, (col_s + 1) * 48, (base_rs + 1) * 48)).resize((96, 96), Image.Resampling.NEAREST)
        board.alpha_composite(up, (x0 + 1, y0 + 1))
        dr.text((x0, y0 + 102), f"{s:02d}:{iid[:14]}", fill=(224, 232, 248, 255))

    # --- SECTION 3: 8 HEROIC 4-ANGLE HELD SAMPLES (BASE + EXT + NRM + EMI) ---
    y_s3 = y_s2 + 22 + 7 * ch + 14
    dr.text((24, y_s3), "3) 4-ANGLE 3D HELD ATLAS VERIFICATION (B0:FRONT | B1:SIDE | B2:TOP +28 | B3:LOW -16 | B0:3D NORMAL | B0:HDR EMISSIVE):", fill=(168, 214, 255, 255))
    samples = [
        ("base", 5, "sword_bloodmoon"),
        ("base", 27, "item_bar_copper"),
        ("base", 15, "item_furnace"),
        ("base", 42, "acc_dash_shield"),
        ("ext", 0, "sword_zenith_aetherfall"),
        ("ext", 3, "gun_supernova"),
        ("ext", 15, "launcher_hellfire_alembic"),
        ("ext", 71, "weapon_rainbow_lollipop_sp71"),
    ]
    band_labels = ("B0:FRT", "B1:SIDE", "B2:TOP", "B3:LOW", "B0:NRM", "B0:EMI")
    for si, (atl, s_idx, s_name) in enumerate(samples):
        a_cols = 8 if atl == "base" else 12
        alb_s, nrm_s, emi_s = (base_alb, base_nrm, base_emi) if atl == "base" else (ext_alb, ext_nrm, ext_emi)
        col_i, base_r = s_idx % a_cols, s_idx // a_cols
        gx = 24 + (si % 2) * 788
        gy = y_s3 + 22 + (si // 2) * 130
        dr.text((gx, gy), f"[{atl.upper()} #{s_idx:02d}] {s_name}", fill=(255, 236, 178, 255))
        for bi in range(6):
            cx = gx + bi * 122
            cy = gy + 16
            dr.rectangle((cx, cy, cx + 97, cy + 97), fill=(34, 38, 56, 255), outline=(86, 94, 124, 255))
            if bi < 4:
                a_base_rows = 6 if atl == "base" else 7
                rr = bi * a_base_rows + base_r
                crop = alb_s.crop((col_i * 48, rr * 48, (col_i + 1) * 48, (rr + 1) * 48))
            elif bi == 4:
                crop = nrm_s.crop((col_i * 48, base_r * 48, (col_i + 1) * 48, (base_r + 1) * 48))
            else:
                crop = emi_s.crop((col_i * 48, base_r * 48, (col_i + 1) * 48, (base_r + 1) * 48))
            board.alpha_composite(crop.resize((96, 96), Image.Resampling.NEAREST), (cx + 1, cy + 1))
            dr.text((cx + 26, cy + 100), band_labels[bi], fill=(170, 186, 214, 255))

    # --- SECTION 4: 12 UPGRADED UI ICONS ---
    y_s4 = y_s3 + 22 + 4 * 130 + 14
    dr.text((24, y_s4), "4) 12 UPGRADED 24x24 PIXEL-PBR CLASS & UI EMBLEMS (4x NEAREST):", fill=(255, 218, 148, 255))
    ui_order = [
        "class_icon_melee.png", "class_icon_ranger.png", "class_icon_mage.png",
        "class_icon_summoner.png", "class_icon_rogue.png", "class_icon_paladin.png",
        "class_icon_bard.png", "class_icon_alchemist.png", "class_icon_reaper.png",
        "class_icon_chronomancer.png", "ui_coin_gold.png", "ui_portal_gem.png",
    ]
    for ui_i, fname in enumerate(ui_order):
        cx = 24 + ui_i * 130
        cy = y_s4 + 22
        dr.rectangle((cx, cy, cx + 97, cy + 97), fill=(34, 38, 56, 255), outline=(104, 114, 148, 255))
        board.alpha_composite(ui_icons[fname].resize((96, 96), Image.Resampling.NEAREST), (cx + 1, cy + 1))
        dr.text((cx + 4, cy + 102), fname.replace("class_icon_", "").replace(".png", ""), fill=(228, 236, 252, 255))

    out_path = EXPORTS / "showcase_all_119_items_overhaul_sheet.png"
    board.save(out_path)
    return out_path


def run_overhaul_bake() -> None:
    t0 = time.perf_counter()
    items_dir = ASSETS / "items"
    ui_dir = ASSETS / "ui"
    items_dir.mkdir(parents=True, exist_ok=True)
    ui_dir.mkdir(parents=True, exist_ok=True)

    specs = _load_all_specs()
    palettes = build_item_palettes()
    print(f"[ItemOverhaul] Loaded {len(specs)} item specs across 5 specialist modules & {len(palettes)} palettes.")

    # Verify exact slot counts before baking
    base_slots = sorted(s["slot"] for s in specs if s.get("atlas") == "base")
    ext_slots = sorted(s["slot"] for s in specs if s.get("atlas") == "ext")
    assert base_slots == list(range(48)), f"Base atlas slots mismatch: got {len(base_slots)} slots -> {base_slots}"
    assert ext_slots == list(range(73)), f"Ext atlas slots mismatch: got {len(ext_slots)} slots -> {ext_slots}"

    # Parallel bake across CPU cores
    n_workers = max(1, min(os.cpu_count() or 4, 8))
    indices = list(range(len(specs)))
    with ProcessPoolExecutor(max_workers=n_workers) as pool:
        results = list(pool.map(_render_worker_idx, indices))

    # Allocate synchronized sheets
    base_alb = Image.new("RGBA", (8 * 48, 24 * 48), (0, 0, 0, 0))
    base_nrm = Image.new("RGBA", (8 * 48, 24 * 48), (128, 128, 255, 0))
    base_emi = Image.new("RGBA", (8 * 48, 24 * 48), (0, 0, 0, 0))

    ext_alb = Image.new("RGBA", (12 * 48, 28 * 48), (0, 0, 0, 0))
    ext_nrm = Image.new("RGBA", (12 * 48, 28 * 48), (128, 128, 255, 0))
    ext_emi = Image.new("RGBA", (12 * 48, 28 * 48), (0, 0, 0, 0))

    base_icon_by_slot: dict[int, tuple[str, Image.Image]] = {}
    ext_icon_by_slot: dict[int, tuple[str, Image.Image]] = {}
    ext_icon_by_id: dict[str, Image.Image] = {}
    extra_icons: list[tuple[str, Image.Image]] = []

    saved_icons = 0
    min_icon_px = 9999
    min_icon_id = ""
    clip_errors: list[str] = []

    for spec_idx, item_id, icon_file, atlas, slot, icon_bytes, bands_bytes in results:
        if icon_bytes is not None and icon_file is not None:
            icon_im = Image.frombytes("RGBA", (32, 32), icon_bytes)
            px_cnt = int(np.sum(np.asarray(icon_im)[..., 3] > 0))
            if px_cnt < min_icon_px:
                min_icon_px = px_cnt
                min_icon_id = item_id
            if not _check_border_clean(icon_im):
                clip_errors.append(f"icon:{item_id}")
            icon_im.save(items_dir / icon_file)
            saved_icons += 1
            if atlas == "base" and slot is not None:
                base_icon_by_slot[slot] = (item_id, icon_im)
            elif atlas == "ext" and slot is not None:
                ext_icon_by_slot[slot] = (item_id, icon_im)
                ext_icon_by_id[item_id] = icon_im
            else:
                extra_icons.append((item_id, icon_im))

        if bands_bytes is not None and atlas in ("base", "ext") and slot is not None:
            a_cols = 8 if atlas == "base" else 12
            col_i = slot % a_cols
            base_r = slot // a_cols
            tgt_a, tgt_n, tgt_e = (base_alb, base_nrm, base_emi) if atlas == "base" else (ext_alb, ext_nrm, ext_emi)
            for bi, (ab, nb, eb) in enumerate(bands_bytes):
                im_a = Image.frombytes("RGBA", (48, 48), ab)
                im_n = Image.frombytes("RGBA", (48, 48), nb)
                im_e = Image.frombytes("RGBA", (48, 48), eb)
                if not _check_border_clean(im_a):
                    clip_errors.append(f"held:{atlas}#{slot}:{item_id}:b{bi}")
                a_base_rows = 6 if atlas == "base" else 7
                rr = bi * a_base_rows + base_r
                tgt_a.paste(im_a, (col_i * 48, rr * 48))
                tgt_n.paste(im_n, (col_i * 48, rr * 48))
                tgt_e.paste(im_e, (col_i * 48, rr * 48))

    assert not clip_errors, f"Border clipping detected in {len(clip_errors)} cells: {clip_errors[:12]}"
    assert saved_icons == 122, f"Expected 122 saved 32x32 icons, got {saved_icons}"

    # Save 384x1152 base & 576x1152 ext 4-angle held atlases
    base_alb.save(items_dir / "held_items_2d3d_albedo.png")
    base_nrm.save(items_dir / "held_items_2d3d_normal.png")
    base_emi.save(items_dir / "held_items_2d3d_emissive.png")

    ext_alb.save(items_dir / "held_items_ext_2d3d_albedo.png")
    ext_nrm.save(items_dir / "held_items_ext_2d3d_normal.png")
    ext_emi.save(items_dir / "held_items_ext_2d3d_emissive.png")

    # Bake upgraded 12 UI icons (24x24)
    from item_sculpts.ext_accessories_and_consumables import bake_upgraded_ui_icons

    ui_icons = bake_upgraded_ui_icons(ui_dir, palettes)
    assert len(ui_icons) == 12, f"Expected 12 UI icons, got {len(ui_icons)}"

    # Keep 512x512 3D wings & refresh legacy showcase_66_new_items_and_wings_sheet.png
    import bake_10classes_items_and_ui as legacy_ext

    wing_alb, wing_nrm, wing_emi = legacy_ext.bake_prop_wings_2d3d(legacy_ext.build_palettes())
    legacy_ext.render_qa_showcase(ext_icon_by_id, ext_alb, ext_nrm, ext_emi, wing_alb, wing_nrm, wing_emi, ui_icons)

    # Render full 119-item overhaul master contact sheet
    sheet_path = render_master_overhaul_sheet(
        base_icon_by_slot, ext_icon_by_slot, extra_icons,
        base_alb, base_nrm, base_emi,
        ext_alb, ext_nrm, ext_emi,
        ui_icons,
    )

    # Strict GameData.ITEMS cross-check
    gd_count = _verify_gamedata_icons(items_dir)
    dt = time.perf_counter() - t0
    print(f"[ItemOverhaul] SUCCESS in {dt:.2f}s (workers={n_workers})!")
    print(f"  - Verified {gd_count}/119 GameData.ITEMS icons + 2 legacy block icons = {saved_icons} (32x32, 0 clips, min fill={min_icon_px}px on '{min_icon_id}')")
    print(f"  - Base held atlas: {base_alb.size} (48 slots x 4 bands = 192 cells, 0 clips)")
    print(f"  - Ext held atlas:  {ext_alb.size} (72 slots x 4 bands = 288 cells, 0 clips)")
    print(f"  - UI icons:        {len(ui_icons)} (24x24) in {ui_dir}")
    print(f"  - Contact sheets:  {sheet_path} & {EXPORTS / 'showcase_66_new_items_and_wings_sheet.png'}")


if __name__ == "__main__":
    run_overhaul_bake()
