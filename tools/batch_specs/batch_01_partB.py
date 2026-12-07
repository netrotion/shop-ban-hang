"""Batch 01 Part B — Foundational Engineer & Brass Steam-Tech:
Armors, Exoskeletons, Wings & Equipment (66 Unique Items · 66 Recipes · 12 Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 crafting recipes using only base GameData items & Batch 01 Part C materials
  - `armor_sets`: 12 registered 3-piece set bonuses for `data/armor_sets_registry.json`
"""
from __future__ import annotations

from typing import Any

from lib_item_sculptor import (
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_HARLEQUIN,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
)


def _armor_item(
    item_id: str,
    name: str,
    desc: str,
    slot: str,
    armor_set: str,
    stats: dict[str, Any],
    glow: list[float],
    archetype: str,
    params: dict[str, Any],
    mats: dict[int, str],
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    *,
    held_style: str = "carry",
    icon_yaw_deg: float = -18.0,
    icon_pitch_deg: float = 12.0,
    icon_tilt_deg: float = 0.0,
    icon_fill: float = 25.5,
    spec_mats: set[int] | None = None,
) -> dict[str, Any]:
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "armor",
        "slot": slot,
        "armor_set": armor_set,
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": {
            "archetype": archetype,
            "params": params,
            "mats": mats,
            "emissive": emissive,
            "spec_mats": spec_mats if spec_mats is not None else {1, 2},
            "icon_yaw_deg": icon_yaw_deg,
            "icon_pitch_deg": icon_pitch_deg,
            "icon_tilt_deg": icon_tilt_deg,
            "icon_fill": icon_fill,
        },
    }
    it.update(stats)
    return it


def _acc_item(
    item_id: str,
    name: str,
    desc: str,
    stats: dict[str, Any],
    glow: list[float],
    archetype: str,
    params: dict[str, Any],
    mats: dict[int, str],
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    *,
    held_style: str = "carry",
    icon_yaw_deg: float = -18.0,
    icon_pitch_deg: float = 12.0,
    icon_tilt_deg: float = 0.0,
    icon_fill: float = 25.5,
    spec_mats: set[int] | None = None,
) -> dict[str, Any]:
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "accessory",
        "slot": "accessory",
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": {
            "archetype": archetype,
            "params": params,
            "mats": mats,
            "emissive": emissive,
            "spec_mats": spec_mats if spec_mats is not None else {1, 2},
            "icon_yaw_deg": icon_yaw_deg,
            "icon_pitch_deg": icon_pitch_deg,
            "icon_tilt_deg": icon_tilt_deg,
            "icon_fill": icon_fill,
        },
    }
    it.update(stats)
    return it


def _recipe(result: str, station: str, ing: dict[str, int], count: int = 1) -> dict[str, Any]:
    return {
        "result": result,
        "count": count,
        "station": station,
        "ing": ing,
    }


def get_pack() -> dict[str, Any]:
    """Return Batch 01 Part B: 66 items, 66 recipes, 12 armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY
    # Progression DEF Totals (3 pieces + set bonus):
    #   Tier 1 Copper/Brass (11..16): engineer_brass (13), brasshorn_bard (14), alembic_alchemist (15)
    #   Tier 2 Iron/Boiler/Clockwork (18..23): clockwork_ranger (18), gearshadow_rogue (19),
    #     engineer_steam (21), engineer_clockwork (21), steam_vanguard (22)
    #   Tier 2 Tank Cap (<=27): ironclad_paladin (26)
    #   Tier 3 Altar (24..28): automaton_summoner (24), aether_coil_mage (25), engineer_pneumatic (27)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_brass": {
            "title": "TRỌN BỘ KỸ SƯ ĐỒNG THAU KHỞI NGUYÊN",
            "desc": "+14% Sát thương · +1 Ô Tháp Pháo · +10% Tốc đánh & +3 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.14,
            "turret_slots": 1,
            "haste_bonus": 0.10,
            "defense": 3,
        },
        "engineer_steam": {
            "title": "TRỌN BỘ KỸ SƯ NỒI HƠI ÁP SUẤT",
            "desc": "+18% Sát thương · +1 Ô Tháp Pháo · +12% Tốc đánh · +4 Giáp & +2.0 HP/s!",
            "class_id": "engineer",
            "dmg_bonus": 0.18,
            "turret_slots": 1,
            "haste_bonus": 0.12,
            "defense": 4,
            "hp_regen": 2.0,
        },
        "engineer_clockwork": {
            "title": "TRỌN BỘ KỸ SƯ DÂY CÓT TỰ ĐỘNG",
            "desc": "+18% Sát thương · +2 Ô Tháp Pháo · +14% Tốc đánh · +10% Tốc chạy & +4 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.18,
            "turret_slots": 2,
            "haste_bonus": 0.14,
            "move_bonus": 0.10,
            "defense": 4,
        },
        "engineer_pneumatic": {
            "title": "TRỌN BỘ KHUNG KHÍ NÉN THIẾT ĐỒNG",
            "desc": "+22% Sát thương · +2 Ô Tháp Pháo · +14% Tốc đánh · +6 Giáp & Giảm 8% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.22,
            "turret_slots": 2,
            "haste_bonus": 0.14,
            "defense": 6,
            "dmg_reduction": 0.08,
        },
        "steam_vanguard": {
            "title": "TRỌN BỘ TIÊN PHONG HƠI NƯỚC",
            "desc": "+11% Sát thương Cận Chiến · +2 HP Hút máu · +5 Giáp & +8% Tốc đánh!",
            "class_id": "melee",
            "dmg_bonus": 0.11,
            "lifesteal": 2,
            "defense": 5,
            "haste_bonus": 0.08,
        },
        "clockwork_ranger": {
            "title": "TRỌN BỘ XẠ THỦ DÂY CÓT",
            "desc": "+16% Sát thương Tầm Xa · +12% Chí mạng · +12% Tốc chạy · +8% Tốc đánh & +4 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.16,
            "crit_bonus": 0.12,
            "move_bonus": 0.12,
            "haste_bonus": 0.08,
            "defense": 4,
        },
        "aether_coil_mage": {
            "title": "TRỌN BỘ PHÁP SƯ CUỘN CẢM AETHER",
            "desc": "+20% Sát thương Phép · +10 MP/s Hồi Mana · -15% Hao Mana · +9% Tốc đánh & +5 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.20,
            "mp_regen": 10.0,
            "mana_discount": 0.15,
            "haste_bonus": 0.09,
            "defense": 5,
        },
        "automaton_summoner": {
            "title": "TRỌN BỘ TRIỆU HỒI CƠ GIỚI KHÔI LỖI",
            "desc": "+20% Sát thương Triệu Hồi · +2 Ô Linh Thú · +1 Ô Tháp Pháo · +8 MP/s & +5 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.20,
            "summon_slots": 2,
            "turret_slots": 1,
            "mp_regen": 8.0,
            "defense": 5,
        },
        "gearshadow_rogue": {
            "title": "TRỌN BỘ SÁT THỦ ẢNH RĂNG CƯA",
            "desc": "+16% Sát thương Ám Sát · +12% Chí mạng · +14% Tốc chạy · +10% Tốc đánh & +4 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.16,
            "crit_bonus": 0.12,
            "move_bonus": 0.14,
            "haste_bonus": 0.10,
            "defense": 4,
        },
        "ironclad_paladin": {
            "title": "TRỌN BỘ THÁNH KỴ SĨ THIẾT GIÁP",
            "desc": "+5 Giáp · Giảm 6% Sát thương nhận · +2.0 HP/s · Phản Đòn 35% & +10% Sát thương!",
            "class_id": "paladin",
            "defense": 5,
            "dmg_reduction": 0.06,
            "hp_regen": 2.0,
            "thorns_pct": 0.35,
            "dmg_bonus": 0.10,
        },
        "brasshorn_bard": {
            "title": "TRỌN BỘ NHẠC SƯ KÈN ĐỒNG",
            "desc": "+14% Sát thương · +12% Tốc đánh · +12% Tốc chạy · +3.0 HP/s · +5 MP/s & +3 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.14,
            "haste_bonus": 0.12,
            "move_bonus": 0.12,
            "hp_regen": 3.0,
            "mp_regen": 5.0,
            "defense": 3,
        },
        "alembic_alchemist": {
            "title": "TRỌN BỘ GIẢ KIM BÌNH CHƯNG CẤT",
            "desc": "+15% Sát thương Giả Kim · +2.5 HP/s · +8% Tốc đánh & +3 Giáp!",
            "class_id": "alchemist",
            "dmg_bonus": 0.15,
            "hp_regen": 2.5,
            "haste_bonus": 0.08,
            "defense": 3,
        },
    }

    # Emissive glow presets (selective focal core glow on M3 only)
    EMI_CYAN = {3: ((165, 248, 255), (56, 188, 238))}
    EMI_FLAME = {3: ((255, 196, 86), (236, 98, 28))}
    EMI_GOLD = {3: ((255, 238, 138), (230, 162, 40))}
    EMI_LIME = {3: ((188, 255, 118), (92, 214, 48))}
    EMI_VOID = {3: ((220, 152, 255), (146, 68, 230))}
    EMI_MAGENTA = {3: ((255, 138, 234), (198, 56, 178))}
    EMI_CRIMSON = {3: ((255, 118, 124), (218, 42, 62))}
    EMI_AMBER = {3: ((255, 224, 96), (226, 148, 28))}
    EMI_SAPPHIRE = {3: ((142, 214, 255), (46, 132, 242))}
    EMI_TEAL = {3: ((134, 242, 248), (44, 178, 212))}

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_brass (Tier 1 Brass Goggles Exoskeleton — 13 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_brass",
            "Mũ Kính Hàn Đồng Thau",
            "+15 HP, +3 Giáp, +5% Tốc đánh · Mũ kính hàn khởi nguyên (Trọn bộ: +14% Sát thương, +1 Ô Tháp Pháo, +10% Tốc đánh & +3 Giáp).",
            "head", "engineer_brass",
            {"bonus_hp": 15, "defense": 3, "haste_bonus": 0.05},
            [0.38, 0.92, 1.0],
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "leather_dark"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "chest_engineer_brass",
            "Khung Giáp Lõi Đồng Thau",
            "+20 HP, +20 MP, +4 Giáp, +5% Sát thương · Khung ngoại xương lõi Aether đồng thau (Trọn bộ: +14% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_brass",
            {"bonus_hp": 20, "bonus_mana": 20, "defense": 4, "dmg_bonus": 0.05},
            [0.38, 0.92, 1.0],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "leather_warm"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_engineer_brass",
            "Ủng Khớp Đồng Thau",
            "+10 HP, +3 Giáp, +8% Tốc chạy · Ủng khớp cơ khí đồng thau chống giật (Trọn bộ: +14% Sát thương & +1 Ô Tháp Pháo).",
            "legs", "engineer_brass",
            {"bonus_hp": 10, "defense": 3, "move_bonus": 0.08},
            [0.38, 0.92, 1.0],
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "leather_dark"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 02: engineer_steam (Tier 2 Steam Boiler Rig — 21 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_steam",
            "Mũ Van Hơi Áp Suất",
            "+22 HP, +5 Giáp, +1.0 HP/s, +4% Tốc đánh · Mũ đồng gắn van xả hơi nóng (Trọn bộ: +18% Sát thương, +1 Ô Tháp Pháo & +12% Tốc đánh).",
            "head", "engineer_steam",
            {"bonus_hp": 22, "defense": 5, "hp_regen": 1.0, "haste_bonus": 0.04},
            [1.0, 0.62, 0.24],
            "helm", {"helm_style": "goggles", "relief": RELIEF_VORONOI_BASALT},
            {1: "copper", 2: "brass", 3: "flame_core", 4: "iron"},
            EMI_FLAME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "chest_engineer_steam",
            "Lò Giáp Hơi Nước Nén",
            "+35 HP, +20 MP, +7 Giáp, +7% Sát thương · Áo giáp tích hợp nồi hơi ống xả đôi (Trọn bộ: +18% Sát thương, +1 Ô Tháp Pháo & +2.0 HP/s).",
            "body", "engineer_steam",
            {"bonus_hp": 35, "bonus_mana": 20, "defense": 7, "dmg_bonus": 0.07},
            [1.0, 0.62, 0.24],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_VORONOI_BASALT},
            {1: "copper", 2: "iron", 3: "flame_core", 4: "dark_steel"},
            EMI_FLAME, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_steam",
            "Giáp Chân Pít-Tông Hơi",
            "+18 HP, +5 Giáp, +10% Tốc chạy, +5% Tốc đánh · Giáp chân gắn Pít-Tông trợ lực hơi nước (Trọn bộ: +18% Sát thương & +1 Ô Tháp Pháo).",
            "legs", "engineer_steam",
            {"bonus_hp": 18, "defense": 5, "move_bonus": 0.10, "haste_bonus": 0.05},
            [1.0, 0.62, 0.24],
            "greaves", {"greave_style": "servo", "relief": RELIEF_VORONOI_BASALT},
            {1: "copper", 2: "brass", 3: "flame_orange", 4: "dark_steel"},
            EMI_FLAME, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=10.0,
        ),

        # ======================================================================
        # SET 03: engineer_clockwork (Tier 2 Clockwork Automaton — 21 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_clockwork",
            "Mũ Vương Miện Dây Cót",
            "+20 HP, +20 MP, +5 Giáp, +6% Tốc đánh · Mũ khôi lỗi lên cót tự đồng bộ (Trọn bộ: +18% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_clockwork",
            {"bonus_hp": 20, "bonus_mana": 20, "defense": 5, "haste_bonus": 0.06},
            [1.0, 0.84, 0.36],
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "bronze", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_engineer_clockwork",
            "Thân Giáp Bánh Răng Lên Cót",
            "+32 HP, +28 MP, +7 Giáp, +8% Sát thương, +5% Tốc đánh · Giáp ngực hộp số dây cót (Trọn bộ: +2 Ô Tháp Pháo & +14% Tốc đánh).",
            "body", "engineer_clockwork",
            {"bonus_hp": 32, "bonus_mana": 28, "defense": 7, "dmg_bonus": 0.08, "haste_bonus": 0.05},
            [0.42, 0.92, 0.98],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_HARLEQUIN},
            {1: "bronze", 2: "gold", 3: "chrono_teal", 4: "obsidian"},
            EMI_TEAL, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_engineer_clockwork",
            "Ủng Lò Xo Tự Động",
            "+18 HP, +5 Giáp, +12% Tốc chạy, +5% Tốc đánh · Ủng dây cót tăng tốc chuyển vị chiến trường (Trọn bộ: +2 Ô Tháp Pháo & +10% Tốc chạy).",
            "legs", "engineer_clockwork",
            {"bonus_hp": 18, "defense": 5, "move_bonus": 0.12, "haste_bonus": 0.05},
            [1.0, 0.84, 0.36],
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "bronze", 2: "gold", 3: "gold_core", 4: "leather_dark"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=-14.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 04: engineer_pneumatic (Tier 3 Altar Pneumatic Frame — 27 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_pneumatic",
            "Mũ Hộ Đầu Khí Nén Thiết Đồng",
            "+30 HP, +20 MP, +6 Giáp, +6% Chí mạng, +4% Tốc đánh · Mũ thiết giáp khí nén kín áp (Trọn bộ: +22% Sát thương, +2 Ô Tháp Pháo & Giảm 8% Sát thương nhận).",
            "head", "engineer_pneumatic",
            {"bonus_hp": 30, "bonus_mana": 20, "defense": 6, "crit_bonus": 0.06, "haste_bonus": 0.04},
            [0.34, 0.88, 1.0],
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "dark_steel", 2: "brass", 3: "aether_cyan", 4: "iron"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "chest_engineer_pneumatic",
            "Khung Ngực Khí Nén Cao Áp",
            "+45 HP, +30 MP, +9 Giáp, +9% Sát thương · Ngoại khung thiết đồng giáp tấm dày (Trọn bộ: +22% Sát thương, +2 Ô Tháp Pháo & +14% Tốc đánh).",
            "body", "engineer_pneumatic",
            {"bonus_hp": 45, "bonus_mana": 30, "defense": 9, "dmg_bonus": 0.09},
            [0.34, 0.88, 1.0],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_CHITIN},
            {1: "dark_steel", 2: "brass", 3: "aether_cyan", 4: "granite_slate"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_engineer_pneumatic",
            "Chân Khung Giảm Xóc Khí Nén",
            "+25 HP, +6 Giáp, +13% Tốc chạy, +6% Tốc đánh · Chân máy thủy lực-khí nén bọc thép (Trọn bộ: +22% Sát thương & +2 Ô Tháp Pháo).",
            "legs", "engineer_pneumatic",
            {"bonus_hp": 25, "defense": 6, "move_bonus": 0.13, "haste_bonus": 0.06},
            [0.34, 0.88, 1.0],
            "greaves", {"greave_style": "plate", "relief": RELIEF_CHITIN},
            {1: "dark_steel", 2: "brass", 3: "aether_cyan", 4: "abyssal_slate"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 05: steam_vanguard (Tier 2 Melee — 22 DEF, 0.24 DMG, 3 Lifesteal total)
        # ======================================================================
        _armor_item(
            "helm_steam_vanguard",
            "Mũ Sừng Tiên Phong Hơi Nước",
            "+25 HP, +5 Giáp, +4% Sát thương · Mũ sừng rèn áp suất cho Chiến Binh (Trọn bộ: +11% Sát thương Cận Chiến, +2 HP Hút máu & +5 Giáp).",
            "head", "steam_vanguard",
            {"bonus_hp": 25, "defense": 5, "dmg_bonus": 0.04},
            [1.0, 0.44, 0.30],
            "helm", {"helm_style": "horned", "relief": RELIEF_SCALES},
            {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            EMI_FLAME, held_style="carry", icon_yaw_deg=-14.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "chest_steam_vanguard",
            "Giáp Ngực Lò Rèn Tiên Phong",
            "+40 HP, +7 Giáp, +6% Sát thương, +1 HP Hút máu · Chiến giáp lò áp lực đỏ rực (Trọn bộ: +11% Sát thương & +2 HP Hút máu).",
            "body", "steam_vanguard",
            {"bonus_hp": 40, "defense": 7, "dmg_bonus": 0.06, "lifesteal": 1},
            [1.0, 0.36, 0.42],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_SCALES},
            {1: "crimson_metal", 2: "brass", 3: "crimson_core", 4: "iron"},
            EMI_CRIMSON, held_style="heavy", icon_yaw_deg=-10.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_steam_vanguard",
            "Giáp Chân Đẩy Hơi Tiên Phong",
            "+20 HP, +5 Giáp, +10% Tốc chạy, +3% Sát thương · Giáp chân tăng lực xung kích cận chiến (Trọn bộ: +11% Sát thương & +8% Tốc đánh).",
            "legs", "steam_vanguard",
            {"bonus_hp": 20, "defense": 5, "move_bonus": 0.10, "dmg_bonus": 0.03},
            [1.0, 0.44, 0.30],
            "greaves", {"greave_style": "plate", "relief": RELIEF_SCALES},
            {1: "crimson_metal", 2: "brass", 3: "flame_orange", 4: "dark_steel"},
            EMI_FLAME, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 06: clockwork_ranger (Tier 2 Ranger — 18 DEF total)
        # ======================================================================
        _armor_item(
            "helm_clockwork_ranger",
            "Kính Ngắm Trắc Địa Dây Cót",
            "+18 HP, +4 Giáp, +7% Chí mạng, +5% Sát thương · Mũ ống kính đo gió Xạ Thủ (Trọn bộ: +16% Sát thương Tầm Xa & +12% Chí mạng).",
            "head", "clockwork_ranger",
            {"bonus_hp": 18, "defense": 4, "crit_bonus": 0.07, "dmg_bonus": 0.05},
            [0.46, 0.96, 0.48],
            "helm", {"helm_style": "goggles", "relief": RELIEF_BROCADE},
            {1: "verdigris", 2: "brass", 3: "lime_core", 4: "leather_warm"},
            EMI_LIME, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_clockwork_ranger",
            "Áo Choàng Săn Dây Cót",
            "+30 HP, +6 Giáp, +7% Sát thương, +5% Chí mạng · Áo choàng cổ cao trợ lực kéo cung nỏ (Trọn bộ: +16% Sát thương & +12% Tốc chạy).",
            "body", "clockwork_ranger",
            {"bonus_hp": 30, "defense": 6, "dmg_bonus": 0.07, "crit_bonus": 0.05},
            [0.46, 0.96, 0.48],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "emerald", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_LIME, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_clockwork_ranger",
            "Ủng Cơ Giới Xạ Thủ",
            "+18 HP, +4 Giáp, +14% Tốc chạy, +4% Chí mạng · Ủng cánh gió giảm giật khi bắn liên thanh (Trọn bộ: +16% Sát thương & +12% Chí mạng).",
            "legs", "clockwork_ranger",
            {"bonus_hp": 18, "defense": 4, "move_bonus": 0.14, "crit_bonus": 0.04},
            [0.46, 0.96, 0.48],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "verdigris", 2: "bronze", 3: "lime_core", 4: "leather_warm"},
            EMI_LIME, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 07: aether_coil_mage (Tier 3 Altar Mage — 25 DEF total)
        # ======================================================================
        _armor_item(
            "helm_aether_coil_mage",
            "Vương Miện Cuộn Cảm Aether",
            "+20 HP, +45 MP, +6 Giáp, -7% Hao Mana · Vương miện cuộn đồng khuếch đại pháp lực (Trọn bộ: +20% Sát thương & +10 MP/s).",
            "head", "aether_coil_mage",
            {"bonus_hp": 20, "bonus_mana": 45, "defense": 6, "mana_discount": 0.07},
            [0.36, 0.88, 1.0],
            "helm", {"helm_style": "crown", "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "copper", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "chest_aether_coil_mage",
            "Pháp Bào Cuộn Đồng Aether",
            "+35 HP, +60 MP, +8 Giáp, +9% Sát thương, +4.0 MP/s · Pháp bào cổ cao đan mạch cảm ứng Aether (Trọn bộ: +20% Sát thương & -15% Hao Mana).",
            "body", "aether_coil_mage",
            {"bonus_hp": 35, "bonus_mana": 60, "defense": 8, "dmg_bonus": 0.09, "mp_regen": 4.0},
            [0.36, 0.88, 1.0],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "royal_velvet"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=-28.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_aether_coil_mage",
            "Giáp Chân Dẫn Lưu Aether",
            "+20 HP, +35 MP, +6 Giáp, +11% Tốc chạy, -6% Hao Mana · Ủng tụ điện hồi lưu ma lực (Trọn bộ: +20% Sát thương & +10 MP/s).",
            "legs", "aether_coil_mage",
            {"bonus_hp": 20, "bonus_mana": 35, "defense": 6, "move_bonus": 0.11, "mana_discount": 0.06},
            [0.36, 0.88, 1.0],
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "starlight_blue", 2: "copper", 3: "aether_cyan", 4: "chrono_navy"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-12.0, icon_pitch_deg=10.0,
        ),

        # ======================================================================
        # SET 08: automaton_summoner (Tier 3 Altar Summoner — 24 DEF total)
        # ======================================================================
        _armor_item(
            "helm_automaton_summoner",
            "Mũ Sừng Khôi Lỗi Cơ Giới",
            "+20 HP, +35 MP, +6 Giáp, +1 Ô Linh Thú, +6% Sát thương · Mũ ăng-ten dẫn lệnh khôi lỗi (Trọn bộ: +20% Sát thương, +2 Ô Linh Thú & +1 Ô Tháp Pháo).",
            "head", "automaton_summoner",
            {"bonus_hp": 20, "bonus_mana": 35, "defense": 6, "summon_slots": 1, "dmg_bonus": 0.06},
            [0.74, 0.48, 1.0],
            "helm", {"helm_style": "horned", "relief": RELIEF_CHITIN},
            {1: "aether_violet", 2: "brass", 3: "void_core", 4: "obsidian"},
            EMI_VOID, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "chest_automaton_summoner",
            "Áo Choàng Khôi Lỗi Dây Cót",
            "+30 HP, +50 MP, +8 Giáp, +2 Ô Linh Thú, +9% Sát thương · Áo choàng khảm lõi điều khiển cơ thú (Trọn bộ: +2 Ô Linh Thú & +8 MP/s).",
            "body", "automaton_summoner",
            {"bonus_hp": 30, "bonus_mana": 50, "defense": 8, "summon_slots": 2, "dmg_bonus": 0.09},
            [0.74, 0.48, 1.0],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_CHITIN},
            {1: "void_purple", 2: "brass", 3: "void_core", 4: "royal_velvet"},
            EMI_VOID, held_style="carry", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_automaton_summoner",
            "Ủng Chỉ Huy Khôi Lỗi",
            "+15 HP, +30 MP, +5 Giáp, +1 Ô Linh Thú, +10% Tốc chạy · Ủng phát sóng điều phối đội hình (Trọn bộ: +20% Sát thương & +2 Ô Linh Thú).",
            "legs", "automaton_summoner",
            {"bonus_hp": 15, "bonus_mana": 30, "defense": 5, "summon_slots": 1, "move_bonus": 0.10},
            [0.74, 0.48, 1.0],
            "greaves", {"greave_style": "servo", "relief": RELIEF_CHITIN},
            {1: "aether_violet", 2: "gold", 3: "void_core", 4: "obsidian"},
            EMI_VOID, held_style="carry", icon_yaw_deg=12.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 09: gearshadow_rogue (Tier 2 Rogue — 19 DEF total, bright pop + hood)
        # ======================================================================
        _armor_item(
            "helm_gearshadow_rogue",
            "Mũ Trùm Ảnh Răng Cưa",
            "+18 HP, +4 Giáp, +7% Chí mạng, -9% Hồi lướt · Mũ trùm ẩn ảnh có mắt phát quang (Trọn bộ: +16% Sát thương Ám Sát & +12% Chí mạng).",
            "head", "gearshadow_rogue",
            {"bonus_hp": 18, "defense": 4, "crit_bonus": 0.07, "dash_cdr": 0.09},
            [0.92, 0.42, 0.96],
            "helm", {"helm_style": "hood", "relief": RELIEF_HARLEQUIN},
            {1: "aether_violet", 2: "silver", 3: "magenta_core", 4: "iron"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "chest_gearshadow_rogue",
            "Giáp Dạ Hành Răng Cưa",
            "+28 HP, +6 Giáp, +7% Sát thương, +6% Chí mạng · Áo choàng thép bạc giảm tiếng động (Trọn bộ: +16% Sát thương, +14% Tốc chạy & +10% Tốc đánh).",
            "body", "gearshadow_rogue",
            {"bonus_hp": 28, "defense": 6, "dmg_bonus": 0.07, "crit_bonus": 0.06},
            [0.92, 0.42, 0.96],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "iron", 2: "silver", 3: "magenta_core", 4: "aether_violet"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_gearshadow_rogue",
            "Ủng Vô Thanh Ảnh Răng Cưa",
            "+18 HP, +5 Giáp, +15% Tốc chạy, -12% Hồi lướt · Ủng giảm thanh lướt bóng siêu nhanh (Trọn bộ: +16% Sát thương & +12% Chí mạng).",
            "legs", "gearshadow_rogue",
            {"bonus_hp": 18, "defense": 5, "move_bonus": 0.15, "dash_cdr": 0.12},
            [0.92, 0.42, 0.96],
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "iron"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 10: ironclad_paladin (Tier 2 Tank — 26 DEF, 90 HP, 0.10 DR, 0.60 Thorns, 3.0 Regen)
        # ======================================================================
        _armor_item(
            "helm_ironclad_paladin",
            "Mũ Chiến Hạm Thiết Giáp",
            "+25 HP, +6 Giáp, +1.0 HP/s · Mũ thép mạ vàng vững chắc của Thánh Kỵ Sĩ (Trọn bộ: +5 Giáp, Giảm 6% Sát thương nhận & Phản Đòn 35%).",
            "head", "ironclad_paladin",
            {"bonus_hp": 25, "defense": 6, "hp_regen": 1.0},
            [1.0, 0.88, 0.44],
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "iron"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_ironclad_paladin",
            "Đại Giáp Lò Nung Thánh Kỵ",
            "+40 HP, +9 Giáp, +15% Phản Đòn, Giảm 4% Sát thương nhận · Đại giáp tấm dày rực thánh quang (Trọn bộ: +5 Giáp & +2.0 HP/s).",
            "body", "ironclad_paladin",
            {"bonus_hp": 40, "defense": 9, "thorns_pct": 0.15, "dmg_reduction": 0.04},
            [1.0, 0.88, 0.44],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "iron", 2: "solar_gold", 3: "gold_core", 4: "paladin_ivory"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=-14.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_ironclad_paladin",
            "Ủng Giáp Pháo Đài Thiết Giáp",
            "+25 HP, +6 Giáp, +6% Tốc chạy, +10% Phản Đòn · Ủng giáp vững như tường thành (Trọn bộ: +5 Giáp & Phản Đòn 35%).",
            "legs", "ironclad_paladin",
            {"bonus_hp": 25, "defense": 6, "move_bonus": 0.06, "thorns_pct": 0.10},
            [1.0, 0.88, 0.44],
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "dark_steel"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 11: brasshorn_bard (Tier 1 Copper/Brass Bard — 14 DEF total)
        # ======================================================================
        _armor_item(
            "helm_brasshorn_bard",
            "Vương Miện Kèn Đồng Giao Hưởng",
            "+15 HP, +25 MP, +3 Giáp, +5% Tốc đánh · Vương miện âm thoa khuếch đại sóng nhạc (Trọn bộ: +14% Sát thương, +12% Tốc đánh & +12% Tốc chạy).",
            "head", "brasshorn_bard",
            {"bonus_hp": 15, "bonus_mana": 25, "defense": 3, "haste_bonus": 0.05},
            [1.0, 0.62, 0.78],
            "helm", {"helm_style": "crown", "relief": RELIEF_BROCADE},
            {1: "bard_magenta", 2: "brass", 3: "gold_core", 4: "rose_gold"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=16.0,
        ),
        _armor_item(
            "chest_brasshorn_bard",
            "Lễ Phục Cộng Hưởng Kèn Đồng",
            "+25 HP, +35 MP, +5 Giáp, +6% Sát thương, +6% Tốc đánh · Lễ phục nhạc trưởng khảm kèn đồng (Trọn bộ: +14% Sát thương, +3.0 HP/s & +5 MP/s).",
            "body", "brasshorn_bard",
            {"bonus_hp": 25, "bonus_mana": 35, "defense": 5, "dmg_bonus": 0.06, "haste_bonus": 0.06},
            [1.0, 0.56, 0.82],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "rose_gold", 2: "brass", 3: "magenta_core", 4: "bard_magenta"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_brasshorn_bard",
            "Ủng Nhịp Phách Kèn Đồng",
            "+15 HP, +20 MP, +3 Giáp, +12% Tốc chạy, +4% Tốc đánh · Ủng gõ nhịp cộng hưởng bước chạy (Trọn bộ: +14% Sát thương & +12% Tốc đánh).",
            "legs", "brasshorn_bard",
            {"bonus_hp": 15, "bonus_mana": 20, "defense": 3, "move_bonus": 0.12, "haste_bonus": 0.04},
            [1.0, 0.62, 0.78],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "bard_magenta", 2: "rose_gold", 3: "gold_core", 4: "leather_dark"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # SET 12: alembic_alchemist (Tier 1 Copper/Brass Alchemist — 15 DEF total)
        # ======================================================================
        _armor_item(
            "helm_alembic_alchemist",
            "Kính Chưng Cất Giả Kim Sư",
            "+20 HP, +3 Giáp, +14% Hiệu lực Thuốc, +5% Sát thương · Mặt nạ lọc khí độc giả kim (Trọn bộ: +15% Sát thương, +2.5 HP/s & +3 Giáp).",
            "head", "alembic_alchemist",
            {"bonus_hp": 20, "defense": 3, "potion_boost": 0.14, "dmg_bonus": 0.05},
            [0.56, 0.98, 0.30],
            "helm", {"helm_style": "goggles", "relief": RELIEF_GEL_CAUSTIC},
            {1: "alchemist_olive", 2: "copper", 3: "toxic_lime", 4: "leather_dark"},
            EMI_LIME, held_style="carry", icon_yaw_deg=-10.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_alembic_alchemist",
            "Áo Choàng Ống Dẫn Chưng Cất",
            "+30 HP, +5 Giáp, +18% Hiệu lực Thuốc, +7% Sát thương · Áo choàng đeo bình chưng cất áp suất (Trọn bộ: +15% Sát thương & +8% Tốc đánh).",
            "body", "alembic_alchemist",
            {"bonus_hp": 30, "defense": 5, "potion_boost": 0.18, "dmg_bonus": 0.07},
            [0.98, 0.78, 0.26],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_GEL_CAUSTIC},
            {1: "alchemist_olive", 2: "brass", 3: "acid_amber", 4: "leather_warm"},
            EMI_AMBER, held_style="heavy", icon_yaw_deg=26.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_alembic_alchemist",
            "Ủng Kháng Axit Bình Chưng",
            "+20 HP, +4 Giáp, +9% Tốc chạy, +8% Hiệu lực Thuốc, +1.0 HP/s · Ủng bọc đồng chống ăn mòn (Trọn bộ: +15% Sát thương & +2.5 HP/s).",
            "legs", "alembic_alchemist",
            {"bonus_hp": 20, "defense": 4, "move_bonus": 0.09, "potion_boost": 0.08, "hp_regen": 1.0},
            [0.56, 0.98, 0.30],
            "greaves", {"greave_style": "default", "relief": RELIEF_GEL_CAUSTIC},
            {1: "alchemist_olive", 2: "copper", 3: "lime_core", 4: "leather_dark"},
            EMI_LIME, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # 16 ENGINEER ACCESSORIES & WINGS (#37 .. #52)
        # Dedicated turret_slots ONLY on: acc_engineer_cog_emblem (+1),
        # acc_turret_stabilizer_mk1 (+1), acc_dual_turret_relay (+2).
        # All Batch 01 wings capped at wing_tier: 1 (preserving Boss S12 Tier 2).
        # ======================================================================
        _acc_item(
            "acc_engineer_cog_emblem",
            "Ấn Bánh Răng Kỹ Sư",
            "Phụ kiện Kỹ Sư (Biểu tượng): +1 Ô Tháp Pháo, +14% Sát thương & +10% Tốc đánh!",
            {"turret_slots": 1, "dmg_bonus": 0.14, "haste_bonus": 0.10},
            [1.0, 0.76, 0.32],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "dark_steel"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_steam_jetpack_mk1",
            "Ba Lô Phản Lực Hơi Nước Mk.I",
            "Phụ kiện Bay Kỹ Sư (Bậc 1): Bay lượn bằng hơi nước áp suất, Nhảy Đôi, +14% Tốc chạy & +2 Giáp!",
            {"wing_tier": 1, "double_jump": 1, "move_bonus": 0.14, "defense": 2},
            [1.0, 0.60, 0.26],
            "wings", {"jetpack": True},
            {1: "copper", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            EMI_FLAME, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_brass_aether_jetpack",
            "Cánh Phản Lực Đồng Thau Aether",
            "Phụ kiện Bay Kỹ Sư (Bậc 1 Cao Cấp): Động cơ Tua-Bin Aether bay cơ động, Nhảy Đôi, +20% Tốc chạy, +9% Tốc đánh & +7% Sát thương!",
            {"wing_tier": 1, "double_jump": 1, "move_bonus": 0.20, "haste_bonus": 0.09, "dmg_bonus": 0.07},
            [0.36, 0.90, 1.0],
            "wings", {"jetpack": True},
            {1: "brass", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_clockwork_glider_wings",
            "Đôi Cánh Lượn Dây Cót",
            "Phụ kiện Bay Cơ Khí (Bậc 1): Đôi cánh khớp cơ khí cót lò xo, Nhảy Đôi, +16% Tốc chạy & -14% Hồi lướt!",
            {"wing_tier": 1, "double_jump": 1, "move_bonus": 0.16, "dash_cdr": 0.14},
            [1.0, 0.84, 0.36],
            "wings", {"jetpack": False},
            {1: "bronze", 2: "brass", 3: "gold_core", 4: "leather_warm"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=10.0,
        ),
        _acc_item(
            "acc_pneumatic_servo_boots",
            "Ủng Servo Khí Nén",
            "Phụ kiện Kỹ Sư: +18% Tốc chạy, Mở khóa Nhảy Đôi bằng luồng khí nén & +2 Giáp!",
            {"move_bonus": 0.18, "double_jump": 1, "defense": 2},
            [0.38, 0.90, 1.0],
            "emblem_ring", {"form": "boot"},
            {1: "brass", 2: "iron", 3: "cyan_core", 4: "leather_dark"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_brass_sprint_boots",
            "Giày Lò Xo Đồng Thau",
            "Phụ kiện Kỹ Sư: +20% Tốc chạy, -18% Hồi lướt [Shift] & +6% Tốc đánh!",
            {"move_bonus": 0.20, "dash_cdr": 0.18, "haste_bonus": 0.06},
            [1.0, 0.64, 0.28],
            "emblem_ring", {"form": "boot"},
            {1: "copper", 2: "gold", 3: "flame_orange", 4: "leather_warm"},
            EMI_FLAME, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_turret_stabilizer_mk1",
            "Bộ Ổn Định Tháp Pháo Mk.I",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +10% Sát thương & +6% Chí mạng cho mọi hỏa lực cơ giới!",
            {"turret_slots": 1, "dmg_bonus": 0.10, "crit_bonus": 0.06},
            [1.0, 0.84, 0.36],
            "gear_component", {"comp": "servo"},
            {1: "brass", 2: "copper", 3: "gold_core", 4: "dark_steel"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_dual_turret_relay",
            "Bo Mạch Tiếp Sóng Tháp Pháo Kép",
            "Phụ kiện Kỹ Sư Cao Cấp: +2 Ô Tháp Pháo tối đa, +10% Sát thương & +7% Tốc đánh!",
            {"turret_slots": 2, "dmg_bonus": 0.10, "haste_bonus": 0.07},
            [0.36, 0.94, 0.88],
            "gear_component", {"comp": "circuit"},
            {1: "verdigris", 2: "brass", 3: "cyan_core", 4: "obsidian"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=15.0,
        ),
        _acc_item(
            "acc_copper_ram_buckler",
            "Khiên Tròn Đồng Xung Kích",
            "Phụ kiện Kỹ Sư: +4 Giáp, -18% Hồi lướt & húc văng kẻ địch bằng khiên đồng gây 26 Sát thương!",
            {"defense": 4, "dash_bash": 26, "dash_cdr": 0.18},
            [1.0, 0.58, 0.28],
            "shield_acc", {"shape": "buckler", "relief": RELIEF_VORONOI_BASALT},
            {1: "copper", 2: "brass", 3: "flame_core", 4: "iron"},
            EMI_FLAME, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_boiler_bulwark_shield",
            "Khiên Nồi Hơi Áp Suất",
            "Phụ kiện Phòng Thủ Kỹ Sư: +6 Giáp, +35 HP, húc Lướt gây 34 Sát thương & Giảm 6% Sát thương nhận!",
            {"defense": 6, "bonus_hp": 35, "dash_bash": 34, "dmg_reduction": 0.06},
            [1.0, 0.52, 0.24],
            "shield_acc", {"shape": "aegis", "relief": RELIEF_FLUTED_ARMOR},
            {1: "dark_steel", 2: "copper", 3: "flame_orange", 4: "iron"},
            EMI_FLAME, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_rangefinder_monocle",
            "Kính Đo Cự Ly Đồng Thau",
            "Phụ kiện Kỹ Sư: +13% Tỉ lệ Chí mạng, +9% Sát thương & +5% Tốc đánh bằng ống kính quang học!",
            {"crit_bonus": 0.13, "dmg_bonus": 0.09, "haste_bonus": 0.05},
            [0.54, 0.98, 0.42],
            "emblem_ring", {"form": "monocle"},
            {1: "copper", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
        ),
        _acc_item(
            "acc_overdrive_regulator",
            "Van Điều Áp Ép Xung",
            "Phụ kiện Kỹ Sư: +16% Tốc đánh, +11% Sát thương & +6% Chí mạng khi đẩy áp suất Tua-Bin cực đại!",
            {"haste_bonus": 0.16, "dmg_bonus": 0.11, "crit_bonus": 0.06},
            [1.0, 0.62, 0.24],
            "gear_component", {"comp": "reactor"},
            {1: "brass", 2: "copper", 3: "flame_core", 4: "dark_steel"},
            EMI_FLAME, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_gyro_stabilizer_core",
            "Lõi Con Quay Hồi Chuyển",
            "Phụ kiện Kỹ Sư: +12% Tốc chạy, +4 Giáp, +9% Chí mạng & -12% Hồi lướt cân bằng mọi góc bắn!",
            {"move_bonus": 0.12, "defense": 4, "crit_bonus": 0.09, "dash_cdr": 0.12},
            [0.36, 0.90, 1.0],
            "gear_component", {"comp": "gear", "teeth": 10},
            {1: "iron", 2: "gold", 3: "cyan_core", 4: "abyssal_slate"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_boiler_pressure_harness",
            "Giáp Chắn Nồi Hơi Bọc Thép",
            "Phụ kiện Kỹ Sư: +45 HP, +6 Giáp, +2.2 HP/s hồi máu & Giảm 5% Sát thương nhận!",
            {"bonus_hp": 45, "defense": 6, "hp_regen": 2.2, "dmg_reduction": 0.05},
            [1.0, 0.80, 0.34],
            "shield_acc", {"shape": "heater", "relief": RELIEF_CHITIN},
            {1: "bronze", 2: "iron", 3: "gold_core", 4: "dark_steel"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_aether_capacitor_band",
            "Nhẫn Tụ Điện Aether",
            "Phụ kiện Kỹ Sư: +45 MP, +6.0 MP/s hồi Mana, -14% Hao Mana & +6% Tốc đánh!",
            {"bonus_mana": 45, "mp_regen": 6.0, "mana_discount": 0.14, "haste_bonus": 0.06},
            [0.34, 0.88, 1.0],
            "emblem_ring", {"form": "ring"},
            {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=16.0, icon_tilt_deg=-14.0,
        ),
        _acc_item(
            "acc_steam_blueprint_case",
            "Ống Cuộn Bản Vẽ Cơ Khí",
            "Phụ kiện Kỹ Sư: +28% Sức đào khoáng sản, +10% Tốc đánh, +8% Sát thương & +8% Tốc chạy!",
            {"mine_bonus": 0.28, "haste_bonus": 0.10, "dmg_bonus": 0.08, "move_bonus": 0.08},
            [0.42, 0.78, 1.0],
            "gear_component", {"comp": "blueprint"},
            {1: "starlight_blue", 2: "brass", 3: "gold_core", 4: "leather_warm"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # 14 MULTI-CLASS STEAM / CLOCKWORK ACCESSORIES (#53 .. #66)
        # ======================================================================
        _acc_item(
            "acc_steam_vanguard_emblem",
            "Huy Hiệu Tiên Phong Hơi Nước",
            "Phụ kiện Chiến Binh: +14% Sát thương, +2 HP Hút máu cận chiến & +3 Giáp!",
            {"dmg_bonus": 0.14, "lifesteal": 2, "defense": 3},
            [1.0, 0.42, 0.30],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_SCALES},
            {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            EMI_FLAME, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=10.0,
        ),
        _acc_item(
            "acc_clockwork_marksman_ring",
            "Nhẫn Ấn Xạ Thủ Dây Cót",
            "Phụ kiện Xạ Thủ: +14% Chí mạng, +11% Sát thương tầm xa & +6% Tốc chạy!",
            {"crit_bonus": 0.14, "dmg_bonus": 0.11, "move_bonus": 0.06},
            [0.46, 0.96, 0.48],
            "emblem_ring", {"form": "ring"},
            {1: "jade", 2: "solar_gold", 3: "lime_core", 4: "emerald"},
            EMI_LIME, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=10.0, icon_tilt_deg=18.0,
        ),
        _acc_item(
            "acc_aether_coil_condenser",
            "Bộ Ngưng Tụ Cuộn Aether",
            "Phụ kiện Pháp Sư: +45 MP tối đa, -15% Hao Mana, +6.5 MP/s & +8% Sát thương!",
            {"bonus_mana": 45, "mana_discount": 0.15, "mp_regen": 6.5, "dmg_bonus": 0.08},
            [0.36, 0.88, 1.0],
            "gear_component", {"comp": "reactor"},
            {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_automaton_command_seal",
            "Ấn Điều Khiển Cơ Giới Thú",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +12% Sát thương & +4.5 MP/s hồi Mana!",
            {"summon_slots": 2, "dmg_bonus": 0.12, "mp_regen": 4.5},
            [0.74, 0.48, 1.0],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_CHITIN},
            {1: "aether_violet", 2: "gold", 3: "void_core", 4: "obsidian"},
            EMI_VOID, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_gearshadow_chronometer",
            "Đồng Hồ Ám Ảnh Dây Cót",
            "Phụ kiện Sát Thủ: +12% Chí mạng, -22% Hồi lướt [Shift] & +12% Tốc chạy!",
            {"crit_bonus": 0.12, "dash_cdr": 0.22, "move_bonus": 0.12},
            [0.92, 0.42, 0.96],
            "emblem_ring", {"form": "watch"},
            {1: "aether_violet", 2: "silver", 3: "magenta_core", 4: "iron"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_ironclad_kite_ward",
            "Khiên Diều Thép Hơi Nước",
            "Phụ kiện Thánh Kỵ Sĩ: +6 Giáp, +35 HP, Phản đòn 25% & Giảm 6% Sát thương nhận!",
            {"defense": 6, "bonus_hp": 35, "thorns_pct": 0.25, "dmg_reduction": 0.06},
            [1.0, 0.88, 0.44],
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "iron"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_brasshorn_tuning_ring",
            "Nhẫn Âm Thoa Kèn Đồng",
            "Phụ kiện Nhạc Sư: +13% Tốc đánh, +11% Sát thương & +9% Tốc chạy!",
            {"haste_bonus": 0.13, "dmg_bonus": 0.11, "move_bonus": 0.09},
            [1.0, 0.56, 0.82],
            "emblem_ring", {"form": "ring"},
            {1: "sakura_pink", 2: "rose_gold", 3: "magenta_core", 4: "bard_magenta"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=-28.0, icon_pitch_deg=20.0, icon_tilt_deg=-24.0,
        ),
        _acc_item(
            "acc_alembic_distiller_charm",
            "Bình Chưng Cất Giả Kim Đeo Hông",
            "Phụ kiện Giả Kim Sư: +28% Hiệu lực Bình Thuốc, +2.8 HP/s & +9% Sát thương!",
            {"potion_boost": 0.28, "hp_regen": 2.8, "dmg_bonus": 0.09},
            [0.56, 0.98, 0.30],
            "potion", {"shape": "erlenmeyer"},
            {1: "copper", 2: "brass", 3: "toxic_lime", 4: "glass_ice"},
            EMI_LIME, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_pneumatic_dash_boots",
            "Ủng Đẩy Khí Nén Tiên Phong",
            "Phụ kiện Cơ Động: +17% Tốc chạy, -20% Hồi lướt, +2 Giáp & húc văng quái gây 22 Sát thương!",
            {"move_bonus": 0.17, "dash_cdr": 0.20, "dash_bash": 22, "defense": 2},
            [1.0, 0.38, 0.44],
            "emblem_ring", {"form": "boot"},
            {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            EMI_CRIMSON, held_style="carry", icon_yaw_deg=-12.0, icon_pitch_deg=15.0,
        ),
        _acc_item(
            "acc_brass_reaper_signet",
            "Ấn Nhẫn Tử Thần Đồng Cũ",
            "Phụ kiện Tử Thần: +13% Sát thương, +9% Chí mạng & Hút máu +2 HP mỗi đòn đánh!",
            {"dmg_bonus": 0.13, "crit_bonus": 0.09, "lifesteal": 2},
            [1.0, 0.28, 0.46],
            "emblem_ring", {"form": "ring"},
            {1: "ivory_bone", 2: "iron", 3: "crimson_core", 4: "reaper_cloak"},
            EMI_CRIMSON, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=18.0, icon_tilt_deg=26.0,
        ),
        _acc_item(
            "acc_pendulum_brass_watch",
            "Đồng Hồ Quả Lắc Đồng Thau",
            "Phụ kiện Thời Không: +12% Tốc đánh, -12% Hao Mana, -16% Hồi lướt & +25 MP!",
            {"haste_bonus": 0.12, "mana_discount": 0.12, "dash_cdr": 0.16, "bonus_mana": 25},
            [0.40, 0.94, 0.98],
            "emblem_ring", {"form": "watch"},
            {1: "chrono_teal", 2: "gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=-12.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_copper_aegis_plate",
            "Tấm Khiên Phản Lực Đồng Đỏ",
            "Phụ kiện Hộ Vệ: +5 Giáp, +25 HP, Phản đòn 22% & hồi +2.0 HP/s bền bỉ!",
            {"defense": 5, "bonus_hp": 25, "thorns_pct": 0.22, "hp_regen": 2.0},
            [0.98, 0.72, 0.30],
            "shield_acc", {"shape": "heater", "relief": RELIEF_VORONOI_BASALT},
            {1: "copper", 2: "gold", 3: "acid_amber", 4: "terracotta_brick"},
            EMI_AMBER, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=10.0,
        ),
        _acc_item(
            "acc_steam_feather_wings",
            "Cánh Hơi Nước Lông Vũ Thép",
            "Phụ kiện Bay Đa Hệ (Bậc 1 Cao Cấp): Đôi cánh thép thanh thoát, Nhảy Đôi, +19% Tốc chạy, +9% Chí mạng & -10% Hồi lướt!",
            {"wing_tier": 1, "double_jump": 1, "move_bonus": 0.19, "crit_bonus": 0.09, "dash_cdr": 0.10},
            [0.48, 0.92, 1.0],
            "wings", {"jetpack": False},
            {1: "silver", 2: "brass", 3: "aether_cyan", 4: "dark_steel"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_aether_auto_siphon",
            "Bình Siphon Mana Tự Động",
            "Phụ kiện Pháp Lực: +45 MP, -14% Hao Mana, +4.5 MP/s & Tự động uống Bình Mana khi cạn MP!",
            {"bonus_mana": 45, "auto_mana": 1, "mana_discount": 0.14, "mp_regen": 4.5},
            [0.34, 0.78, 1.0],
            "potion", {"shape": "gourd"},
            {1: "brass", 2: "silver", 3: "potion_sapphire", 4: "glass_ice"},
            EMI_SAPPHIRE, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=11.0,
        ),
    ]

    # ==========================================================================
    # 66 CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS)
    # Allowed ingredients: base GameData items + Batch 01 Part C materials only
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_brass
        _recipe("helm_engineer_brass", "station_workbench", {"mat_brass_ingot": 4, "item_lens": 1, "mat_brass_gear": 2}),
        _recipe("chest_engineer_brass", "station_workbench", {"mat_brass_ingot": 6, "mat_brass_gear": 3, "mat_copper_coil": 2}),
        _recipe("greaves_engineer_brass", "station_workbench", {"mat_brass_ingot": 5, "mat_brass_gear": 2, "item_bar_copper": 2}),

        # Set 02: engineer_steam
        _recipe("helm_engineer_steam", "station_workbench", {"mat_boiler_plate": 3, "mat_steam_piston": 2, "item_bar_copper": 3}),
        _recipe("chest_engineer_steam", "station_furnace", {"mat_boiler_plate": 5, "mat_steam_piston": 3, "mat_brass_ingot": 4}),
        _recipe("greaves_engineer_steam", "station_workbench", {"mat_boiler_plate": 4, "mat_steam_piston": 2, "item_bar_iron": 3}),

        # Set 03: engineer_clockwork
        _recipe("helm_engineer_clockwork", "station_workbench", {"mat_brass_ingot": 4, "mat_clockwork_spring": 3, "mat_brass_gear": 3}),
        _recipe("chest_engineer_clockwork", "station_workbench", {"mat_brass_ingot": 6, "mat_clockwork_spring": 4, "mat_servo_motor": 2}),
        _recipe("greaves_engineer_clockwork", "station_workbench", {"mat_brass_ingot": 5, "mat_clockwork_spring": 3, "mat_brass_gear": 2}),

        # Set 04: engineer_pneumatic
        _recipe("helm_engineer_pneumatic", "station_altar", {"mat_boiler_plate": 4, "mat_servo_motor": 2, "mat_aether_capacitor": 2}),
        _recipe("chest_engineer_pneumatic", "station_altar", {"mat_boiler_plate": 6, "mat_servo_motor": 3, "mat_aether_capacitor": 3}),
        _recipe("greaves_engineer_pneumatic", "station_altar", {"mat_boiler_plate": 5, "mat_servo_motor": 2, "mat_steam_piston": 3}),

        # Set 05: steam_vanguard
        _recipe("helm_steam_vanguard", "station_workbench", {"item_bar_iron": 5, "mat_boiler_plate": 2, "mat_steam_piston": 1}),
        _recipe("chest_steam_vanguard", "station_furnace", {"item_bar_iron": 7, "mat_boiler_plate": 4, "mat_steam_piston": 2}),
        _recipe("greaves_steam_vanguard", "station_workbench", {"item_bar_iron": 6, "mat_boiler_plate": 3, "mat_brass_gear": 2}),

        # Set 06: clockwork_ranger
        _recipe("helm_clockwork_ranger", "station_workbench", {"mat_brass_ingot": 4, "item_lens": 2, "mat_clockwork_spring": 2}),
        _recipe("chest_clockwork_ranger", "station_workbench", {"mat_brass_ingot": 6, "mat_clockwork_spring": 3, "item_bar_copper": 3}),
        _recipe("greaves_clockwork_ranger", "station_workbench", {"mat_brass_ingot": 5, "mat_clockwork_spring": 2, "item_wood": 4}),

        # Set 07: aether_coil_mage
        _recipe("helm_aether_coil_mage", "station_altar", {"item_bar_aether": 3, "mat_copper_coil": 3, "item_crystal_aether": 2}),
        _recipe("chest_aether_coil_mage", "station_altar", {"item_bar_aether": 5, "mat_copper_coil": 4, "mat_aether_capacitor": 2}),
        _recipe("greaves_aether_coil_mage", "station_altar", {"item_bar_aether": 4, "mat_copper_coil": 3, "item_crystal_aether": 2}),

        # Set 08: automaton_summoner
        _recipe("helm_automaton_summoner", "station_altar", {"mat_brass_ingot": 4, "mat_servo_motor": 2, "item_crystal_aether": 2}),
        _recipe("chest_automaton_summoner", "station_altar", {"mat_brass_ingot": 6, "mat_servo_motor": 3, "mat_aether_capacitor": 2}),
        _recipe("greaves_automaton_summoner", "station_altar", {"mat_brass_ingot": 5, "mat_servo_motor": 2, "mat_brass_gear": 3}),

        # Set 09: gearshadow_rogue
        _recipe("helm_gearshadow_rogue", "station_workbench", {"item_bar_iron": 4, "mat_brass_gear": 3, "item_lens": 2}),
        _recipe("chest_gearshadow_rogue", "station_workbench", {"item_bar_iron": 6, "mat_clockwork_spring": 3, "mat_brass_gear": 3}),
        _recipe("greaves_gearshadow_rogue", "station_workbench", {"item_bar_iron": 5, "mat_clockwork_spring": 2, "item_gel": 4}),

        # Set 10: ironclad_paladin
        _recipe("helm_ironclad_paladin", "station_furnace", {"item_bar_iron": 6, "mat_boiler_plate": 3, "mat_brass_ingot": 3}),
        _recipe("chest_ironclad_paladin", "station_furnace", {"item_bar_iron": 8, "mat_boiler_plate": 5, "mat_brass_ingot": 4}),
        _recipe("greaves_ironclad_paladin", "station_furnace", {"item_bar_iron": 6, "mat_boiler_plate": 4, "mat_brass_ingot": 3}),

        # Set 11: brasshorn_bard
        _recipe("helm_brasshorn_bard", "station_workbench", {"mat_brass_ingot": 4, "item_bar_copper": 3, "mat_copper_coil": 2}),
        _recipe("chest_brasshorn_bard", "station_workbench", {"mat_brass_ingot": 6, "item_bar_copper": 4, "mat_clockwork_spring": 2}),
        _recipe("greaves_brasshorn_bard", "station_workbench", {"mat_brass_ingot": 5, "item_bar_copper": 3, "mat_brass_gear": 2}),

        # Set 12: alembic_alchemist
        _recipe("helm_alembic_alchemist", "station_workbench", {"item_bar_copper": 4, "item_gel": 4, "item_lens": 2}),
        _recipe("chest_alembic_alchemist", "station_workbench", {"item_bar_copper": 6, "mat_boiler_plate": 3, "item_gel": 6}),
        _recipe("greaves_alembic_alchemist", "station_workbench", {"item_bar_copper": 5, "mat_brass_ingot": 3, "item_gel": 4}),

        # 16 Engineer Accessories
        _recipe("acc_engineer_cog_emblem", "station_workbench", {"mat_brass_ingot": 4, "mat_brass_gear": 4, "mat_copper_coil": 2}),
        _recipe("acc_steam_jetpack_mk1", "station_workbench", {"mat_boiler_plate": 4, "mat_steam_piston": 3, "item_bar_copper": 4}),
        _recipe("acc_brass_aether_jetpack", "station_altar", {"mat_brass_ingot": 6, "mat_aether_capacitor": 3, "mat_servo_motor": 2}),
        _recipe("acc_clockwork_glider_wings", "station_workbench", {"mat_brass_ingot": 5, "mat_clockwork_spring": 4, "item_wood": 6}),
        _recipe("acc_pneumatic_servo_boots", "station_workbench", {"mat_brass_ingot": 4, "mat_steam_piston": 2, "mat_servo_motor": 1}),
        _recipe("acc_brass_sprint_boots", "station_workbench", {"mat_brass_ingot": 4, "mat_clockwork_spring": 3, "item_bar_copper": 3}),
        _recipe("acc_turret_stabilizer_mk1", "station_workbench", {"mat_servo_motor": 2, "mat_brass_gear": 3, "mat_copper_coil": 2}),
        _recipe("acc_dual_turret_relay", "station_altar", {"mat_servo_motor": 3, "mat_aether_capacitor": 3, "mat_copper_coil": 3}),
        _recipe("acc_copper_ram_buckler", "station_workbench", {"item_bar_copper": 6, "mat_brass_ingot": 3, "mat_steam_piston": 1}),
        _recipe("acc_boiler_bulwark_shield", "station_furnace", {"mat_boiler_plate": 5, "item_bar_iron": 5, "mat_steam_piston": 2}),
        _recipe("acc_rangefinder_monocle", "station_workbench", {"mat_brass_ingot": 3, "item_lens": 3, "mat_brass_gear": 2}),
        _recipe("acc_overdrive_regulator", "station_workbench", {"mat_steam_piston": 3, "mat_copper_coil": 3, "mat_brass_ingot": 4}),
        _recipe("acc_gyro_stabilizer_core", "station_workbench", {"item_bar_iron": 4, "mat_brass_gear": 4, "mat_servo_motor": 2}),
        _recipe("acc_boiler_pressure_harness", "station_furnace", {"mat_boiler_plate": 4, "mat_brass_ingot": 4, "item_stone": 6}),
        _recipe("acc_aether_capacitor_band", "station_altar", {"mat_brass_ingot": 3, "mat_aether_capacitor": 2, "item_crystal_aether": 3}),
        _recipe("acc_steam_blueprint_case", "station_workbench", {"mat_brass_ingot": 4, "item_wood": 6, "mat_brass_gear": 3}),

        # 14 Multi-Class Steam/Clockwork Accessories
        _recipe("acc_steam_vanguard_emblem", "station_workbench", {"item_bar_iron": 5, "mat_steam_piston": 2, "mat_brass_ingot": 3}),
        _recipe("acc_clockwork_marksman_ring", "station_workbench", {"mat_brass_ingot": 4, "mat_clockwork_spring": 3, "item_lens": 2}),
        _recipe("acc_aether_coil_condenser", "station_altar", {"item_bar_aether": 4, "mat_copper_coil": 4, "mat_aether_capacitor": 2}),
        _recipe("acc_automaton_command_seal", "station_altar", {"mat_brass_ingot": 4, "mat_servo_motor": 2, "item_bar_aether": 3}),
        _recipe("acc_gearshadow_chronometer", "station_workbench", {"item_bar_iron": 4, "mat_clockwork_spring": 3, "item_gear_chrono": 1}),
        _recipe("acc_ironclad_kite_ward", "station_furnace", {"item_bar_iron": 7, "mat_boiler_plate": 4, "mat_brass_ingot": 3}),
        _recipe("acc_brasshorn_tuning_ring", "station_workbench", {"mat_brass_ingot": 4, "item_bar_copper": 4, "mat_copper_coil": 2}),
        _recipe("acc_alembic_distiller_charm", "station_workbench", {"item_bar_copper": 4, "item_gel": 6, "mat_copper_coil": 2}),
        _recipe("acc_pneumatic_dash_boots", "station_workbench", {"item_bar_iron": 5, "mat_steam_piston": 3, "mat_clockwork_spring": 2}),
        _recipe("acc_brass_reaper_signet", "station_altar", {"mat_brass_ingot": 4, "item_lens": 3, "item_bar_iron": 4}),
        _recipe("acc_pendulum_brass_watch", "station_altar", {"mat_brass_ingot": 4, "item_gear_chrono": 2, "mat_clockwork_spring": 3}),
        _recipe("acc_copper_aegis_plate", "station_furnace", {"item_bar_copper": 6, "mat_boiler_plate": 3, "item_stone": 6}),
        _recipe("acc_steam_feather_wings", "station_altar", {"item_bar_aether": 4, "mat_brass_ingot": 5, "mat_servo_motor": 2}),
        _recipe("acc_aether_auto_siphon", "station_altar", {"item_bar_aether": 3, "item_crystal_aether": 4, "mat_aether_capacitor": 2}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
