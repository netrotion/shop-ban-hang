"""Deterministic Multi-Core 200-Item Batch Compiler, Validator & Obsidian KG Syncer.

Aggregates modular specialist specs (`tools/batch_specs/batch_XX_part{A,B,C}.py`) for any
batch `XX` (`01..15`) and produces:
  - `assets/items/batches/icons_batch_XX.png` (640x320 = 20x10 grid of crisp 32x32 Pixel-PBR icons)
  - `assets/items/batches/held_batch_XX_{albedo,normal,emissive}.png` (960x1920 = 20x40 of 48x48 4-angle held atlas)
  - `exports/showcase_batch_XX_200_items.png` (Visual QA Contact Sheet of all 200 icons + 10 4-angle/NRM/EMI inspections)
  - `vault/02-Items/Catalogs/catalog_batch_XX.md` & `vault/03-Recipes/Catalogs/recipes_batch_XX.md`
  - `data/held_atlas_registry.json` & `data/armor_sets_registry.json` (merged across all batches)
  - Runs `tools/gameplay_kg_engine.py sync --write-gd` to compile `data/gamedata_compiled.json` & verify 0 drift!

Usage:
  D:\\Programs\\PY312\\python.exe tools/build_batch_pipeline.py --batch 1
  D:\\Programs\\PY312\\python.exe tools/build_batch_pipeline.py --all
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
ASSETS = ROOT / "assets"
EXPORTS = ROOT / "exports"
VAULT = ROOT / "vault"
DATA_DIR = ROOT / "data"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from lib_item_sculptor import build_item_palettes, render_item_assets
from lib_expansion_archetypes import build_from_archetype
from gameplay_kg_engine import GameplayKnowledgeGraph

BATCH_COLS = 20
BATCH_BASE_ROWS = 10
BATCH_ITEMS_EXACT = 200


def _load_batch_bundle(batch_num: int) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, dict[str, Any]], dict[str, Any]]:
    """Load partA, partB, partC modules for batch_XX and merge items, recipes, armor_sets, meta."""
    tag = f"batch_{batch_num:02d}"
    items: list[dict[str, Any]] = []
    recipes: list[dict[str, Any]] = []
    armor_sets: dict[str, dict[str, Any]] = {}
    meta: dict[str, Any] = {"batch": batch_num, "tag": tag, "title": f"Batch {batch_num:02d}", "boss_ids": []}

    for suffix in ("partA", "partB", "partC"):
        mod_name = f"batch_specs.{tag}_{suffix}"
        mod = importlib.import_module(mod_name)
        mod = importlib.reload(mod)
        pack = mod.get_pack()
        items.extend(pack.get("items", []))
        recipes.extend(pack.get("recipes", []))
        for k, v in (pack.get("armor_sets") or {}).items():
            armor_sets[str(k)] = v
        if pack.get("title"):
            meta["title"] = str(pack["title"])
        for bid in pack.get("boss_ids", []):
            if bid not in meta["boss_ids"]:
                meta["boss_ids"].append(str(bid))

    return items, recipes, armor_sets, meta


def _make_render_spec(batch_num: int, slot_idx: int, item_def: dict[str, Any]) -> dict[str, Any]:
    """Convert declarative batch item definition into a `lib_item_sculptor.render_item_assets` spec."""
    sc_cfg = item_def["sculpt"]
    build_fn = sc_cfg.get("build_fn")
    if build_fn is None:
        build_fn = build_from_archetype(sc_cfg["archetype"], sc_cfg.get("params", {}))
    style = str(item_def.get("held_style", sc_cfg.get("style", "carry")))
    return {
        "item_id": item_def["id"],
        "icon_file": f"{item_def['id']}.png",
        "atlas": f"batch_{batch_num:02d}",
        "slot": slot_idx,
        "style": style,
        "build_fn": build_fn,
        "mats": sc_cfg["mats"],
        "emissive": sc_cfg.get("emissive", {}),
        "spec_mats": set(sc_cfg.get("spec_mats", {1, 2})),
        "icon_tilt_deg": float(sc_cfg.get("icon_tilt_deg", -38.0 if style in ("tool", "raised") else 0.0)),
        "icon_yaw_deg": float(sc_cfg.get("icon_yaw_deg", -18.0)),
        "icon_pitch_deg": float(sc_cfg.get("icon_pitch_deg", 12.0)),
        "icon_fill": float(sc_cfg.get("icon_fill", 26.0)),
        "held_scale": float(sc_cfg.get("held_scale", 1.0)),
    }


_W_BATCH_NUM: int = -1
_W_ITEMS: list[dict[str, Any]] = []
_W_PALS: dict[str, list[tuple[int, int, int]]] | None = None


def _worker_render_slot(args_t: tuple[int, int]) -> tuple[int, str, bytes, list[tuple[bytes, bytes, bytes]]]:
    global _W_BATCH_NUM, _W_ITEMS, _W_PALS
    bnum, slot_idx = args_t
    if _W_BATCH_NUM != bnum or _W_PALS is None:
        _W_BATCH_NUM = bnum
        _W_ITEMS, _, _, _ = _load_batch_bundle(bnum)
        _W_PALS = build_item_palettes()
    spec = _make_render_spec(bnum, slot_idx, _W_ITEMS[slot_idx])
    ico, bands = render_item_assets(spec, _W_PALS)
    assert ico is not None and bands is not None, f"Render failed for {spec['item_id']}"
    return (
        slot_idx,
        spec["item_id"],
        ico.tobytes(),
        [(a.tobytes(), n.tobytes(), e.tobytes()) for (a, n, e) in bands],
    )


def _border_clean(img: Image.Image) -> bool:
    a = np.asarray(img)[..., 3] > 0
    return not bool(np.any(a[0, :]) or np.any(a[-1, :]) or np.any(a[:, 0]) or np.any(a[:, -1]))


def _load_ui_font(size: int) -> ImageFont.ImageFont:
    for fp in (
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/tahoma.ttf",
    ):
        if Path(fp).exists():
            try:
                return ImageFont.truetype(fp, size)
            except Exception:
                pass
    return ImageFont.load_default()


def _render_batch_showcase(
    batch_num: int,
    meta: dict[str, Any],
    items: list[dict[str, Any]],
    icon_sheet: Image.Image,
    held_alb: Image.Image,
    held_nrm: Image.Image,
    held_emi: Image.Image,
) -> Path:
    EXPORTS.mkdir(parents=True, exist_ok=True)
    bw, bh = 1720, 1520
    board = Image.new("RGBA", (bw, bh), (20, 22, 34, 255))
    dr = ImageDraw.Draw(board)
    font_hdr = _load_ui_font(15)
    font_sub = _load_ui_font(13)
    font_lbl = _load_ui_font(11)
    dr.rectangle((0, 0, bw, 42), fill=(12, 14, 24, 255))
    dr.text(
        (20, 11),
        f"AETHERFALL 3D2D — LÔ {batch_num:02d} ({len(items)} VẬT PHẨM MỚI): {meta.get('title', '').upper()} | 200 ICON 32x32 (@2x) + 10x CẦM TAY 4 GÓC / NRM / EMI",
        fill=(255, 228, 146, 255),
        font=font_hdr,
    )

    # Top: All 200 icons in 20 cols x 10 rows @ 2x (64x64) inside 84x88 cells -> y = 52..932
    cw, ch = 84, 88
    for idx, it in enumerate(items):
        r, c = divmod(idx, BATCH_COLS)
        x0 = 20 + c * cw
        y0 = 52 + r * ch
        dr.rectangle((x0, y0, x0 + 67, y0 + 67), fill=(36, 40, 58, 255), outline=(76, 86, 118, 255))
        crop = icon_sheet.crop((c * 32, r * 32, (c + 1) * 32, (r + 1) * 32)).resize((64, 64), Image.Resampling.NEAREST)
        board.alpha_composite(crop, (x0 + 2, y0 + 2))
        dr.text((x0, y0 + 69), f"{idx:03d}:{it['id'][:10]}", fill=(214, 224, 244, 255), font=font_lbl)

    # Bottom: 10 Representative Items x 6 Views (B0:FRT, B1:SIDE, B2:TOP, B3:LOW, B0:NRM, B0:EMI)
    y_bot = 950
    dr.text((20, y_bot - 2), "4-ANGLE 48x48 HELD ATLAS + 3D NORMAL + HDR EMISSIVE SAMPLES (2x NEAREST):", fill=(154, 232, 255, 255), font=font_sub)
    sample_slots = [0, 18, 36, 56, 76, 98, 120, 144, 168, 192]
    labels = ("FRT", "SIDE", "TOP", "LOW", "NRM", "EMI")
    for si, slot in enumerate(sample_slots):
        if slot >= len(items):
            continue
        col_i, base_r = slot % BATCH_COLS, slot // BATCH_COLS
        gx = 20 + (si % 2) * 848
        gy = y_bot + 20 + (si // 2) * 108
        dr.text((gx, gy), f"[#{slot:03d}] {items[slot]['id']}", fill=(255, 234, 168, 255))
        for bi in range(6):
            cx = gx + bi * 136
            cy = gy + 14
            dr.rectangle((cx, cy, cx + 75, cy + 75), fill=(32, 36, 52, 255), outline=(88, 98, 130, 255))
            if bi < 4:
                rr = bi * BATCH_BASE_ROWS + base_r
                cr = held_alb.crop((col_i * 48, rr * 48, (col_i + 1) * 48, (rr + 1) * 48))
            elif bi == 4:
                cr = held_nrm.crop((col_i * 48, base_r * 48, (col_i + 1) * 48, (base_r + 1) * 48))
            else:
                cr = held_emi.crop((col_i * 48, base_r * 48, (col_i + 1) * 48, (base_r + 1) * 48))
            board.alpha_composite(cr.resize((72, 72), Image.Resampling.NEAREST), (cx + 2, cy + 2))
            dr.text((cx + 80, cy + 26), labels[bi], fill=(176, 192, 222, 255))

    out_p = EXPORTS / f"showcase_batch_{batch_num:02d}_200_items.png"
    board.save(out_p)
    return out_p


def _write_vault_catalogs(
    batch_num: int,
    meta: dict[str, Any],
    items: list[dict[str, Any]],
    recipes: list[dict[str, Any]],
) -> None:
    tag = f"batch_{batch_num:02d}"
    base_order = 1000 + (batch_num - 1) * 200
    icon_sheet_res = f"res://assets/items/batches/icons_{tag}.png"

    item_entities: list[dict[str, Any]] = []
    table_rows: list[str] = []
    for idx, it in enumerate(items):
        ent = {k: v for k, v in it.items() if k not in ("sculpt", "held_style")}
        ent["entity_type"] = "item"
        ent["order"] = base_order + idx
        ent["icon"] = f"{icon_sheet_res}#idx={idx}"
        ent.setdefault("tags", ["item", f"batch/{tag}"])
        ent.setdefault("code_refs", ["scripts/core/game_data.gd", "scripts/combat/class_combat_system.gd"])
        item_entities.append(ent)
        table_rows.append(f"| `{idx:03d}` | `{ent['id']}` | {ent['name']} | `{ent.get('kind', '')}` | `{ent.get('weapon_class', ent.get('armor_set', '-'))}` |")

    boss_links = " · ".join(f"[[{b}]]" for b in meta.get("boss_ids", [])) or "_Mở rộng chung_"
    cat_item_path = VAULT / "02-Items" / "Catalogs" / f"catalog_{tag}.md"
    cat_item_path.parent.mkdir(parents=True, exist_ok=True)
    item_md = (
        f"---\n"
        f"id: catalog_{tag}\n"
        f"entity_type: item_catalog\n"
        f"name: Danh Mục Vật Phẩm Batch {batch_num:02d} — {meta.get('title', '')}\n"
        f"batch: {batch_num}\n"
        f"item_count: {len(item_entities)}\n"
        f"tags:\n  - hub\n  - item\n  - batch/{tag}\n"
        f"code_refs:\n  - scripts/core/game_data.gd\n  - scripts/core/held_item_atlas_registry.gd\n  - tools/build_batch_pipeline.py\n"
        f"---\n\n"
        f"# Danh Mục Batch {batch_num:02d} ({len(item_entities)} Vật Phẩm) — {meta.get('title', '')}\n\n"
        f"- Liên kết: [[00-MOC-Gameplay-Graph]] · [[sys_classes_leveling_and_accessories]] · [[sys_crafting_and_inventory]] · [[recipes_{tag}]]\n"
        f"- Boss liên quan: {boss_links}\n\n"
        f"| Slot | ID | Tên Vật Phẩm | Loại | Hệ / Bộ |\n"
        f"| --- | --- | --- | --- | --- |\n"
        + "\n".join(table_rows)
        + "\n\n```json kg_entities\n"
        + json.dumps(item_entities, ensure_ascii=False, indent=2)
        + "\n```\n"
    )
    cat_item_path.write_text(item_md, encoding="utf-8")

    rec_entities: list[dict[str, Any]] = []
    rec_rows: list[str] = []
    for r_i, rec in enumerate(recipes):
        rid = f"recipe_{rec['result']}"
        rent = {
            "id": rid,
            "entity_type": "recipe",
            "name": f"Công thức: {rec['result']}",
            "order": base_order + r_i,
            "result": rec["result"],
            "count": int(rec.get("count", 1)),
            "station": str(rec.get("station", "station_workbench")),
            "ing": {str(k): int(v) for k, v in rec["ing"].items()},
            "tags": ["recipe", f"batch/{tag}"],
            "code_refs": ["scripts/core/game_data.gd", "scripts/ui/game_hud.gd"],
        }
        rec_entities.append(rent)
        ing_s = ", ".join(f"`{ik}`×{iv}" for ik, iv in rent["ing"].items())
        rec_rows.append(f"| `{rid}` | `{rent['result']}` ×{rent['count']} | `{rent['station']}` | {ing_s} |")

    cat_rec_path = VAULT / "03-Recipes" / "Catalogs" / f"recipes_{tag}.md"
    cat_rec_path.parent.mkdir(parents=True, exist_ok=True)
    rec_md = (
        f"---\n"
        f"id: recipes_{tag}\n"
        f"entity_type: recipe_catalog\n"
        f"name: Công Thức Chế Tạo Batch {batch_num:02d} ({len(rec_entities)} Công Thức)\n"
        f"batch: {batch_num}\n"
        f"recipe_count: {len(rec_entities)}\n"
        f"tags:\n  - hub\n  - recipe\n  - batch/{tag}\n"
        f"code_refs:\n  - scripts/core/game_data.gd\n  - scripts/ui/game_hud.gd\n"
        f"---\n\n"
        f"# Công Thức Chế Tạo Batch {batch_num:02d} ({len(rec_entities)} Món)\n\n"
        f"- Liên kết: [[00-MOC-Gameplay-Graph]] · [[catalog_{tag}]] · [[sys_crafting_and_inventory]] · [[station_workbench]] · [[station_furnace]] · [[station_altar]]\n\n"
        f"| Recipe ID | Thành Phẩm | Trạm | Nguyên Liệu |\n"
        f"| --- | --- | --- | --- |\n"
        + "\n".join(rec_rows)
        + "\n\n```json kg_entities\n"
        + json.dumps(rec_entities, ensure_ascii=False, indent=2)
        + "\n```\n"
    )
    cat_rec_path.write_text(rec_md, encoding="utf-8")


def _rebuild_global_registries() -> tuple[int, int]:
    """Scan all existing `tools/batch_specs/batch_XX_partA.py` packs and write merged JSON registries."""
    spec_dir = TOOLS_DIR / "batch_specs"
    held_reg: dict[str, dict[str, Any]] = {}
    sets_reg: dict[str, dict[str, Any]] = {}
    for p in sorted(spec_dir.glob("batch_*_partA.py")):
        bnum = int(p.stem.split("_")[1])
        tag = f"batch_{bnum:02d}"
        items, _, armor_sets, _ = _load_batch_bundle(bnum)
        for idx, it in enumerate(items):
            sc_cfg = it["sculpt"]
            held_reg[it["id"]] = {
                "atlas": tag,
                "idx": idx,
                "style": str(it.get("held_style", sc_cfg.get("style", "carry"))),
            }
        for sk, sv in armor_sets.items():
            sets_reg[sk] = sv

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    (DATA_DIR / "held_atlas_registry.json").write_text(json.dumps(held_reg, ensure_ascii=False, indent=2), encoding="utf-8")
    (DATA_DIR / "armor_sets_registry.json").write_text(json.dumps(sets_reg, ensure_ascii=False, indent=2), encoding="utf-8")
    return len(held_reg), len(sets_reg)


def build_batch(batch_num: int, sync_kg: bool = True) -> dict[str, Any]:
    t0 = time.perf_counter()
    tag = f"batch_{batch_num:02d}"
    items, recipes, armor_sets, meta = _load_batch_bundle(batch_num)
    assert len(items) == BATCH_ITEMS_EXACT, f"{tag}: expected EXACT {BATCH_ITEMS_EXACT} items, got {len(items)}"

    # Uniqueness checks inside batch
    seen_ids: set[str] = set()
    seen_names: set[str] = set()
    for it in items:
        iid = str(it["id"])
        nm = str(it["name"]).strip()
        assert iid not in seen_ids, f"{tag}: duplicate item id '{iid}'"
        assert nm not in seen_names, f"{tag}: duplicate item name '{nm}' on '{iid}'"
        seen_ids.add(iid)
        seen_names.add(nm)

    n_workers = max(1, min(os.cpu_count() or 4, 8))
    tasks = [(batch_num, i) for i in range(len(items))]
    with ProcessPoolExecutor(max_workers=n_workers) as pool:
        results = list(pool.map(_worker_render_slot, tasks))

    icon_sheet = Image.new("RGBA", (BATCH_COLS * 32, BATCH_BASE_ROWS * 32), (0, 0, 0, 0))
    held_alb = Image.new("RGBA", (BATCH_COLS * 48, BATCH_BASE_ROWS * 4 * 48), (0, 0, 0, 0))
    held_nrm = Image.new("RGBA", (BATCH_COLS * 48, BATCH_BASE_ROWS * 4 * 48), (128, 128, 255, 0))
    held_emi = Image.new("RGBA", (BATCH_COLS * 48, BATCH_BASE_ROWS * 4 * 48), (0, 0, 0, 0))

    clip_errs: list[str] = []
    sparse_errs: list[str] = []
    icon_hashes: dict[str, str] = {}
    dup_icons: list[str] = []
    min_px = 9999

    for slot_idx, iid, ico_bytes, bands_bytes in results:
        c = slot_idx % BATCH_COLS
        base_r = slot_idx // BATCH_COLS
        ico = Image.frombytes("RGBA", (32, 32), ico_bytes)
        px_cnt = int(np.sum(np.asarray(ico)[..., 3] > 0))
        min_px = min(min_px, px_cnt)
        if px_cnt < 90:
            sparse_errs.append(f"{iid}({px_cnt}px)")
        if not _border_clean(ico):
            clip_errs.append(f"icon:{iid}")
        h = hashlib.md5(ico_bytes).hexdigest()
        if h in icon_hashes:
            dup_icons.append(f"{iid}=={icon_hashes[h]}")
        else:
            icon_hashes[h] = iid
        icon_sheet.paste(ico, (c * 32, base_r * 32))

        for bi, (ab, nb, eb) in enumerate(bands_bytes):
            ima = Image.frombytes("RGBA", (48, 48), ab)
            imn = Image.frombytes("RGBA", (48, 48), nb)
            ime = Image.frombytes("RGBA", (48, 48), eb)
            if not _border_clean(ima):
                clip_errs.append(f"held:{iid}:b{bi}")
            rr = bi * BATCH_BASE_ROWS + base_r
            held_alb.paste(ima, (c * 48, rr * 48))
            held_nrm.paste(imn, (c * 48, rr * 48))
            held_emi.paste(ime, (c * 48, rr * 48))

    assert not clip_errs, f"{tag}: border clipping in {len(clip_errs)} cells: {clip_errs[:10]}"
    assert not sparse_errs, f"{tag}: sparse icons (<90px): {sparse_errs[:10]}"
    assert not dup_icons, f"{tag}: duplicate identical icon renders ({len(dup_icons)}): {dup_icons[:10]}"

    out_dir = ASSETS / "items" / "batches"
    out_dir.mkdir(parents=True, exist_ok=True)
    icon_sheet.save(out_dir / f"icons_{tag}.png")
    held_alb.save(out_dir / f"held_{tag}_albedo.png")
    held_nrm.save(out_dir / f"held_{tag}_normal.png")
    held_emi.save(out_dir / f"held_{tag}_emissive.png")

    showcase_p = _render_batch_showcase(batch_num, meta, items, icon_sheet, held_alb, held_nrm, held_emi)
    _write_vault_catalogs(batch_num, meta, items, recipes)
    tot_held, tot_sets = _rebuild_global_registries()

    sync_res = None
    if sync_kg:
        kg = GameplayKnowledgeGraph()
        sync_res = kg.sync_gamedata(write_gdscript=True)
        st = sync_res["status"]
        assert st["broken_links_count"] == 0, f"KG broken links after {tag}: {st['broken_links'][:10]}"
        assert st["gamedata_sync"]["in_sync"], f"KG drift after {tag}: {st['gamedata_sync']}"

    dt = time.perf_counter() - t0
    summary = {
        "batch": tag,
        "items": len(items),
        "recipes": len(recipes),
        "armor_sets": len(armor_sets),
        "min_icon_px": min_px,
        "total_batch_held_registered": tot_held,
        "total_armor_sets_registered": tot_sets,
        "showcase": str(showcase_p),
        "elapsed_sec": round(dt, 2),
        "kg_total_items": sync_res["status"]["gamedata_sync"]["gd_items"] if sync_res else None,
        "kg_total_recipes": sync_res["status"]["gamedata_sync"]["gd_recipes"] if sync_res else None,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Build 200-item Pixel-PBR Expansion Batches")
    parser.add_argument("--batch", type=int, default=0, help="Batch number 1..15")
    parser.add_argument("--all", action="store_true", help="Build all existing batches in tools/batch_specs/")
    args = parser.parse_args()
    if args.all:
        spec_dir = TOOLS_DIR / "batch_specs"
        bnums = sorted({int(p.stem.split("_")[1]) for p in spec_dir.glob("batch_*_partA.py")})
        for i, bn in enumerate(bnums):
            build_batch(bn, sync_kg=(i == len(bnums) - 1))
    elif args.batch > 0:
        build_batch(args.batch, sync_kg=True)
    else:
        raise SystemExit("Pass --batch N or --all")


if __name__ == "__main__":
    main()
