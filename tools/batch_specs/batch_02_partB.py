"""Batch 02 Part B — Điện Từ Tesla & Quang Học Lăng Kính:
Armors, Exoskeletons, Wings & Equipment (66 Unique Items · 66 Recipes · 12 Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 crafting recipes using only existing GameData items & Batch 02 Part C shared materials
  - `armor_sets`: 12 registered 3-piece set bonuses for `data/armor_sets_registry.json`
"""
from __future__ import annotations

import math
from typing import Any, Callable

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_HARLEQUIN,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4 = 1, 2, 3, 4


# ==============================================================================
# BESPOKE 3D PIXEL-PBR ACCESSORY SCULPTORS (ZERO MATERIAL / POTION CLONES)
# ==============================================================================

def _sculpt_overclock_gimbal_badge(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored overclock belt-module & twin-ring gimbal capacitor badge with lateral strap loops."""
    # Winged hexagonal armored belt-buckle plate + side strap loops (reads unmistakably as wearable gear)
    sc.add_beveled_box((0.0, 12.8, -1.6), (19.6, 8.6, 3.8), 1.0, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-10.2, 10.2):
        sc.add_ring_torus((sx, 12.8, -1.4), 3.2, 1.0, M2, 2, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Crossed tilted golden-steel overclock gimbal rings cradling the pulsing capacitor core
    sc.add_ring_torus((0.0, 13.0, 1.2), 7.4, 1.45, M1, 3, rot_mat=rot_x(26.0) @ rot_y(24.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 13.0, 1.2), 6.2, 1.15, M2, 4, rot_mat=rot_x(-30.0) @ rot_y(-28.0), n_seg=18, n_sides=6)
    # Central faceted glowing supercapacitor core gem + twin upper arc discharge horns
    sc.add_faceted_gem((0.0, 13.0, 2.2), (4.2, 4.6, 3.2), M3, 5, n_sides=8)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 17.6, 0.2), (sx * 1.45, 22.8, 0.6), 1.35, 0.85, M1, 6, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 1.5, 23.4, 0.6), (1.7, 1.7, 1.7), M3, 7)


def _sculpt_laser_visor_lens(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gold-framed tactical laser survey visor & rangefinder HUD lens with side emitter rail."""
    # Sweeping wrap-around asymmetric tactical brow headband (wearable optics silhouette)
    brow_pts = [(-10.8, 12.2, -3.0), (-6.8, 18.8, 1.2), (0.8, 19.8, 2.4), (8.6, 17.4, 0.4), (10.6, 12.8, -3.4)]
    sc.add_spline_tube(brow_pts, [1.5, 1.9, 2.1, 1.8, 1.4], [1.3, 1.6, 1.8, 1.5, 1.2], M2, 1, n_rings=18, n_sides=8)
    # Main oversized emerald-jade armored HUD monocle housing on -X side
    sc.add_ring_torus((-2.8, 13.0, 2.4), 6.6, 1.75, M1, 2, n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.8, 13.0, 3.6), 5.2, 0.85, M2, 3, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-2.8, 13.0, 3.0), (5.0, 5.0, 2.0), M3, 4)
    # Side dual-aperture laser rangefinder pod + vertical micro-antenna on +X side
    sc.add_beveled_box((6.6, 12.6, 1.2), (6.2, 7.6, 5.2), 0.9, M4, 5)
    sc.sculpt_capsule((6.6, 13.8, 3.4), (6.6, 13.8, 6.2), 2.0, 1.7, M2, 6, flat_caps=True)
    sc.sculpt_ellipsoid((6.6, 13.8, 6.5), (1.7, 1.7, 1.2), M3, 7)
    sc.sculpt_capsule((8.4, 16.4, 0.2), (9.4, 23.4, 0.2), 0.95, 0.65, M2, 8)
    sc.sculpt_ellipsoid((9.5, 24.0, 0.2), (1.6, 1.6, 1.6), M3, 9)


def _sculpt_holo_projector_pad(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored cyber holographic emitter pad projecting a glowing floating blueprint prism above."""
    rm_pad = rot_y(16.0)
    # Low wide stepped metallic emitter base deck with 4 corner stabilizer feet
    sc.add_beveled_box((0.0, 4.6, 0.0), (19.6, 4.4, 13.6), 0.9, M4, 1, rot_mat=rm_pad, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 7.2, 0.0), (14.4, 2.4, 10.2), 0.6, M2, 2, rot_mat=rm_pad)
    # Recessed optical aperture lens ring on top of pad
    sc.add_ring_torus((0.0, 8.6, 0.0), 5.6, 1.15, M1, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 8.6, 0.0), (4.4, 1.4, 4.4), M3, 4)
    # Upward glowing holographic projection cone + floating tilted wireframe holo-tablet & spire
    sc.add_crystal_prism((0.0, 8.6, 0.0), (0.0, 1.0, 0.0), 8.2, 4.0, M1, 5, n_sides=6)
    rm_holo = rot_x(18.0) @ rot_y(-18.0)
    sc.add_ring_torus((0.0, 17.6, 0.0), 7.8, 1.15, M3, 6, rot_mat=rm_holo, n_seg=20, n_sides=6)
    sc.add_beveled_box((0.0, 17.8, 0.0), (10.2, 7.4, 2.2), 0.55, M1, 7, rot_mat=rm_holo)
    sc.add_faceted_gem((0.0, 17.8, 1.8), (3.4, 3.8, 1.8), M3, 8, n_sides=6)


def _sculpt_catalysis_condenser_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Belt-harnessed armored spherical electrolysis condenser with top clasp & twin side electrodes."""
    # Heavy top belt-clasp buckle loop + reinforced mounting yoke
    sc.add_ring_torus((0.0, 22.8, 0.0), 3.4, 1.1, M2, 1, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 19.6, 0.0), (7.6, 3.0, 5.4), 0.6, M1, 2)
    # Central pressurized luminous green catalytic condenser sphere inside crossed armored bands
    sc.sculpt_ellipsoid((0.0, 11.8, 0.0), (6.8, 6.8, 6.8), M3, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 11.8, 0.0), 7.4, 1.4, M1, 4, rot_mat=rot_x(84.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 11.8, 0.0), 7.2, 1.25, M2, 5, rot_mat=rot_y(24.0), n_seg=20, n_sides=6)
    # Twin protruding lateral catalysis electrode valves & spark nozzles (unmistakably NOT a potion!)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.8, 11.8, 0.0), (sx * 11.6, 14.2, 0.0), 2.1, 1.6, M1, 6, flat_caps=True)
        sc.add_ring_torus((sx * 9.8, 13.3, 0.0), 2.3, 0.75, M2, 7, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 12.2, 14.5, 0.0), (1.9, 1.9, 1.9), M3, 8)
    # Lower drainage regulator cap
    sc.sculpt_capsule((0.0, 3.2, 0.0), (0.0, 5.8, 0.0), 3.2, 4.2, M4, 9, flat_caps=True)


def _sculpt_twin_coil_mana_siphon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin-chamber golden-armored optical mana siphon harness with arched bridge & sapphire coils."""
    # Arched upper golden intake manifold bridge + central belt hook ring
    arch = [(-6.2, 18.6, 0.0), (-3.8, 22.8, 0.0), (0.0, 23.6, 0.0), (3.8, 22.8, 0.0), (6.2, 18.6, 0.0)]
    sc.add_spline_tube(arch, [1.7, 1.8, 2.0, 1.8, 1.7], [1.6, 1.6, 1.8, 1.6, 1.6], M2, 1, n_rings=16, n_sides=8)
    sc.add_ring_torus((0.0, 25.0, 0.0), 2.4, 0.85, M1, 2, n_seg=14, n_sides=6)
    # Twin parallel glowing sapphire-quartz siphon cylinders wrapped in golden coil rings
    for idx, sx in enumerate((-5.8, 5.8)):
        sc.sculpt_capsule((sx, 7.0, 0.0), (sx, 18.6, 0.0), 3.4, 3.4, M3, 3 + idx, flat_caps=True, relief=RELIEF_GEL_CAUSTIC)
        for ry in (8.8, 12.8, 16.8):
            sc.add_ring_torus((sx, ry, 0.0), 3.9, 0.9, M2, 5, rot_mat=rot_x(82.0) @ rot_z(12.0 if sx < 0 else -12.0), n_seg=16, n_sides=6)
        sc.sculpt_capsule((sx, 5.0, 0.0), (sx, 7.2, 0.0), 3.8, 3.8, M1, 6, flat_caps=True)
    # Lower horizontal armored collector bar + central faceted sapphire focus prism
    sc.add_beveled_box((0.0, 5.2, 0.0), (15.6, 3.8, 6.4), 0.8, M1, 7, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 5.0, 0.0), (0.0, -1.0, 0.0), 4.2, 2.4, M3, 8, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 1.8), (2.8, 3.8, 2.2), M3, 9, n_sides=6)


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
    build_fn: Callable[[ItemSculptBuilder, dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    sculpt: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": emissive,
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": icon_yaw_deg,
        "icon_pitch_deg": icon_pitch_deg,
        "icon_tilt_deg": icon_tilt_deg,
        "icon_fill": icon_fill,
    }
    if build_fn is not None:
        sculpt["build_fn"] = build_fn
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "accessory",
        "slot": "accessory",
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": sculpt,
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
    """Return Batch 02 Part B: 66 items, 66 recipes, 12 armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Tier 2..3 DEF strictly 19..31)
    # DEF Totals (sum of 3 pieces + set bonus):
    #   Tier 2 Mid (19..23): synth_wave_bard (19), engineer_tesla (20),
    #     prism_sniper (21), neon_mantis_rogue (22), engineer_prism (23)
    #   Tier 2-3 High (25..27): voltaic_striker (25), cyber_swarm (25),
    #     arc_conductor (26), engineer_voltaic (26), tachyon_reaper (27)
    #   Tier 3 Flagship / Tank Cap (29..31): engineer_cyber (29),
    #     mag_aegis_paladin (31 DEF, total dmg_reduction 0.11 <= 0.12)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_tesla": {
            "title": "TRỌN BỘ KỸ SƯ HỒ QUANG TESLA",
            "desc": "+16% Sát thương · +1 Ô Tháp Pháo · +12% Tốc đánh · +4.0 MP/s & +4 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.16,
            "turret_slots": 1,
            "haste_bonus": 0.12,
            "mp_regen": 4.0,
            "defense": 4,
        },
        "engineer_prism": {
            "title": "TRỌN BỘ KỸ SƯ QUANG HỌC LĂNG KÍNH",
            "desc": "+18% Sát thương · +1 Ô Tháp Pháo · +10% Chí mạng · +10% Tốc đánh & +5 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.18,
            "turret_slots": 1,
            "crit_bonus": 0.10,
            "haste_bonus": 0.10,
            "defense": 5,
        },
        "engineer_voltaic": {
            "title": "TRỌN BỘ KỸ SƯ SIÊU TỤ VOLTAIC",
            "desc": "+21% Sát thương · +2 Ô Tháp Pháo · +14% Tốc đánh · +6.0 MP/s & +5 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.21,
            "turret_slots": 2,
            "haste_bonus": 0.14,
            "mp_regen": 6.0,
            "defense": 5,
        },
        "engineer_cyber": {
            "title": "TRỌN BỘ KỸ SƯ ĐIỆN TỪ NEON-CYBER",
            "desc": "+24% Sát thương · +2 Ô Tháp Pháo · +15% Tốc đánh · +10% Chí mạng · +6 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.24,
            "turret_slots": 2,
            "haste_bonus": 0.15,
            "crit_bonus": 0.10,
            "defense": 6,
            "dmg_reduction": 0.07,
        },
        "voltaic_striker": {
            "title": "TRỌN BỘ TIÊN PHONG XUNG ĐIỆN VOLTAIC",
            "desc": "+16% Sát thương Cận Chiến · +3 HP Hút máu · +10% Tốc đánh & +5 Giáp!",
            "class_id": "melee",
            "dmg_bonus": 0.16,
            "lifesteal": 3,
            "haste_bonus": 0.10,
            "defense": 5,
        },
        "prism_sniper": {
            "title": "TRỌN BỘ XẠ THỦ LĂNG KÍNH QUANG HỌC",
            "desc": "+18% Sát thương Tầm Xa · +14% Chí mạng · +13% Tốc chạy · +9% Tốc đánh & +4 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.18,
            "crit_bonus": 0.14,
            "move_bonus": 0.13,
            "haste_bonus": 0.09,
            "defense": 4,
        },
        "arc_conductor": {
            "title": "TRỌN BỘ PHÁP SƯ DẪN ĐIỆN HỒ QUANG",
            "desc": "+22% Sát thương Phép · +11.0 MP/s Hồi Mana · -17% Hao Mana · +10% Tốc đánh & +5 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.22,
            "mp_regen": 11.0,
            "mana_discount": 0.17,
            "haste_bonus": 0.10,
            "defense": 5,
        },
        "cyber_swarm": {
            "title": "TRỌN BỘ TRIỆU HỒI BẦY ONG MẠNG CYBER",
            "desc": "+22% Sát thương Triệu Hồi · +2 Ô Linh Thú · +1 Ô Tháp Pháo · +9.0 MP/s & +5 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.22,
            "summon_slots": 2,
            "turret_slots": 1,
            "mp_regen": 9.0,
            "defense": 5,
        },
        "neon_mantis_rogue": {
            "title": "TRỌN BỘ SÁT THỦ BỌ NGỰA NEON",
            "desc": "+19% Sát thương Ám Sát · +14% Chí mạng · +15% Tốc chạy · +12% Tốc đánh & +5 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.19,
            "crit_bonus": 0.14,
            "move_bonus": 0.15,
            "haste_bonus": 0.12,
            "defense": 5,
        },
        "mag_aegis_paladin": {
            "title": "TRỌN BỘ THÁNH KỴ TỪ TRƯỜNG AEGIS",
            "desc": "+6 Giáp · Giảm 7% Sát thương nhận · +3.0 HP/s · Phản đòn 40% & +12% Sát thương!",
            "class_id": "paladin",
            "defense": 6,
            "dmg_reduction": 0.07,
            "hp_regen": 3.0,
            "thorns_pct": 0.40,
            "dmg_bonus": 0.12,
        },
        "synth_wave_bard": {
            "title": "TRỌN BỘ NHẠC SƯ SÓNG ĐIỆN TỬ",
            "desc": "+16% Sát thương · +14% Tốc đánh · +14% Tốc chạy · +3.5 HP/s · +6.0 MP/s & +4 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.16,
            "haste_bonus": 0.14,
            "move_bonus": 0.14,
            "hp_regen": 3.5,
            "mp_regen": 6.0,
            "defense": 4,
        },
        "tachyon_reaper": {
            "title": "TRỌN BỘ TỬ THẦN HẠT SIÊU QUANG TACHYON",
            "desc": "+22% Sát thương · +12% Chí mạng · +3 HP Hút máu · +11% Tốc đánh & +6 Giáp!",
            "class_id": "reaper",
            "dmg_bonus": 0.22,
            "crit_bonus": 0.12,
            "lifesteal": 3,
            "haste_bonus": 0.11,
            "defense": 6,
        },
    }

    # Selective HDR emissive presets (applied ONLY on focal energy core M3)
    EMI_CYAN = {3: ((168, 248, 255), (48, 194, 244))}
    EMI_MAGENTA = {3: ((255, 146, 242), (206, 54, 188))}
    EMI_GOLD = {3: ((255, 240, 142), (236, 168, 38))}
    EMI_LIME = {3: ((192, 255, 122), (88, 222, 46))}
    EMI_SAPPHIRE = {3: ((146, 218, 255), (42, 136, 248))}
    EMI_CRIMSON = {3: ((255, 124, 132), (224, 40, 68))}
    EMI_VOID = {3: ((222, 154, 255), (148, 66, 236))}
    EMI_FLAME = {3: ((255, 198, 90), (238, 102, 26))}
    EMI_AMBER = {3: ((255, 224, 96), (232, 146, 26))}
    EMI_TEAL = {3: ((138, 246, 250), (42, 184, 218))}

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_tesla (Tier 2 Electro-Arc Engineer — 20 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_tesla",
            "Mũ Kính Hồ Quang Tesla",
            "+22 HP, +15 MP, +5 Giáp, +5% Tốc đánh · Mũ kính lọc tia hồ quang cao áp (Trọn bộ: +16% Sát thương, +1 Ô Tháp Pháo & +12% Tốc đánh).",
            "head", "engineer_tesla",
            {"bonus_hp": 22, "bonus_mana": 15, "defense": 5, "haste_bonus": 0.05},
            [0.34, 0.94, 1.0],
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "copper", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_engineer_tesla",
            "Khung Giáp Cuộn Hồ Quang Tesla",
            "+34 HP, +25 MP, +7 Giáp, +7% Sát thương · Khung giáp tích hợp cuộn cảm phát điện Tesla (Trọn bộ: +16% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_tesla",
            {"bonus_hp": 34, "bonus_mana": 25, "defense": 7, "dmg_bonus": 0.07},
            [0.34, 0.94, 1.0],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "copper", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_tesla",
            "Giáp Chân Khớp Hồ Quang Tesla",
            "+18 HP, +4 Giáp, +10% Tốc chạy, +4% Tốc đánh · Giáp chân cách điện gắn trục truyền động từ tính (Trọn bộ: +16% Sát thương & +4.0 MP/s).",
            "legs", "engineer_tesla",
            {"bonus_hp": 18, "defense": 4, "move_bonus": 0.10, "haste_bonus": 0.04},
            [0.34, 0.94, 1.0],
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "copper", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 02: engineer_prism (Tier 2 High Prism Optics — 23 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_prism",
            "Vương Miện Quang Học Lăng Kính",
            "+24 HP, +20 MP, +5 Giáp, +6% Chí mạng · Vương miện tinh thể hội tụ chùm tia quang học (Trọn bộ: +18% Sát thương, +1 Ô Tháp Pháo & +10% Chí mạng).",
            "head", "engineer_prism",
            {"bonus_hp": 24, "bonus_mana": 20, "defense": 5, "crit_bonus": 0.06},
            [1.0, 0.48, 0.96],
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "glass_ice", 2: "gold", 3: "magenta_core", 4: "starlight_blue"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_engineer_prism",
            "Áo Giáp Khúc Xạ Lăng Kính",
            "+36 HP, +30 MP, +8 Giáp, +8% Sát thương, +5% Chí mạng · Giáp choàng phủ lớp kính phản xạ đa sắc (Trọn bộ: +18% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_prism",
            {"bonus_hp": 36, "bonus_mana": 30, "defense": 8, "dmg_bonus": 0.08, "crit_bonus": 0.05},
            [1.0, 0.48, 0.96],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "glass_ice", 2: "gold", 3: "magenta_core", 4: "aether_violet"},
            EMI_MAGENTA, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_engineer_prism",
            "Ủng Giáp Khúc Xạ Lăng Kính",
            "+20 HP, +5 Giáp, +12% Tốc chạy, +4% Chí mạng · Ủng cánh quang học lướt nhẹ như tia sáng (Trọn bộ: +18% Sát thương & +10% Tốc đánh).",
            "legs", "engineer_prism",
            {"bonus_hp": 20, "defense": 5, "move_bonus": 0.12, "crit_bonus": 0.04},
            [1.0, 0.48, 0.96],
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "glass_ice", 2: "gold", 3: "magenta_core", 4: "starlight_blue"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 03: engineer_voltaic (Tier 3 Voltaic Supercapacitor — 26 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_voltaic",
            "Mũ Kính Siêu Tụ Voltaic",
            "+28 HP, +25 MP, +6 Giáp, +6% Tốc đánh, -6% Hao Mana · Mũ kính mạ vàng gắn bộ tích điện cao thế (Trọn bộ: +21% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_voltaic",
            {"bonus_hp": 28, "bonus_mana": 25, "defense": 6, "haste_bonus": 0.06, "mana_discount": 0.06},
            [0.36, 0.96, 1.0],
            "helm", {"helm_style": "goggles", "relief": RELIEF_CHITIN},
            {1: "solar_gold", 2: "iron", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "chest_engineer_voltaic",
            "Lò Giáp Siêu Tụ Voltaic",
            "+42 HP, +35 MP, +9 Giáp, +9% Sát thương, +5% Tốc đánh · Thân giáp đôi ống xả siêu tụ điện áp (Trọn bộ: +21% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_voltaic",
            {"bonus_hp": 42, "bonus_mana": 35, "defense": 9, "dmg_bonus": 0.09, "haste_bonus": 0.05},
            [0.36, 0.96, 1.0],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_CHITIN},
            {1: "solar_gold", 2: "iron", 3: "cyan_core", 4: "dark_steel"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_voltaic",
            "Chân Khung Pít-Tông Voltaic",
            "+24 HP, +6 Giáp, +12% Tốc chạy, +5% Tốc đánh · Giáp chân Pít-Tông phóng điện tăng tốc độ (Trọn bộ: +21% Sát thương & +6.0 MP/s).",
            "legs", "engineer_voltaic",
            {"bonus_hp": 24, "defense": 6, "move_bonus": 0.12, "haste_bonus": 0.05},
            [0.36, 0.96, 1.0],
            "greaves", {"greave_style": "servo", "relief": RELIEF_CHITIN},
            {1: "solar_gold", 2: "chrono_teal", 3: "cyan_core", 4: "dark_steel"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 04: engineer_cyber (Tier 3 Altar Neon-Cyber Flagship — 29 DEF total)
        # ======================================================================
        _armor_item(
            "helm_engineer_cyber",
            "Mũ Hộ Đầu Điện Từ Neon-Cyber",
            "+34 HP, +30 MP, +7 Giáp, +7% Chí mạng, +5% Tốc đánh · Mũ chiến thuật tích hợp Ra-Đa điện từ (Trọn bộ: +24% Sát thương, +2 Ô Tháp Pháo & Giảm 7% Sát thương nhận).",
            "head", "engineer_cyber",
            {"bonus_hp": 34, "bonus_mana": 30, "defense": 7, "crit_bonus": 0.07, "haste_bonus": 0.05},
            [1.0, 0.40, 0.94],
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "abyssal_slate"},
            EMI_MAGENTA, held_style="heavy", icon_yaw_deg=-26.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "chest_engineer_cyber",
            "Ngoại Khung Lõi Điện Từ Cyber",
            "+50 HP, +40 MP, +10 Giáp, +10% Sát thương, +5% Chí mạng · Ngoại khung hợp kim bạc khảm lõi Neon (Trọn bộ: +24% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_cyber",
            {"bonus_hp": 50, "bonus_mana": 40, "defense": 10, "dmg_bonus": 0.10, "crit_bonus": 0.05},
            [1.0, 0.40, 0.94],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "aether_violet", 3: "magenta_core", 4: "dark_steel"},
            EMI_MAGENTA, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_cyber",
            "Giáp Chân Ngoại Khung Cyber",
            "+28 HP, +6 Giáp, +14% Tốc chạy, +6% Tốc đánh · Giáp chân bọc thép tấm gắn bộ đẩy từ trường (Trọn bộ: +24% Sát thương & +15% Tốc đánh).",
            "legs", "engineer_cyber",
            {"bonus_hp": 28, "defense": 6, "move_bonus": 0.14, "haste_bonus": 0.06},
            [1.0, 0.40, 0.94],
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "aether_cyan", 3: "magenta_core", 4: "abyssal_slate"},
            EMI_MAGENTA, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 05: voltaic_striker (Tier 2-3 Melee — 25 DEF total)
        # ======================================================================
        _armor_item(
            "helm_voltaic_striker",
            "Mũ Sừng Xung Điện Voltaic",
            "+30 HP, +6 Giáp, +5% Sát thương, +4% Tốc đánh · Mũ sừng tích sét cho Chiến Binh xung kích (Trọn bộ: +16% Sát thương Cận Chiến & +3 HP Hút máu).",
            "head", "voltaic_striker",
            {"bonus_hp": 30, "defense": 6, "dmg_bonus": 0.05, "haste_bonus": 0.04},
            [1.0, 0.88, 0.36],
            "helm", {"helm_style": "horned", "relief": RELIEF_SCALES},
            {1: "hachiware_blue", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=-14.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "chest_voltaic_striker",
            "Chiến Giáp Lôi Kích Voltaic",
            "+46 HP, +8 Giáp, +8% Sát thương, +1 HP Hút máu · Chiến giáp tấm dày dẫn điện cực mạnh (Trọn bộ: +16% Sát thương & +3 HP Hút máu).",
            "body", "voltaic_striker",
            {"bonus_hp": 46, "defense": 8, "dmg_bonus": 0.08, "lifesteal": 1},
            [1.0, 0.88, 0.36],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_SCALES},
            {1: "hachiware_blue", 2: "solar_gold", 3: "gold_core", 4: "iron"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=-12.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_voltaic_striker",
            "Ủng Giáp Xung Kích Voltaic",
            "+24 HP, +6 Giáp, +11% Tốc chạy, +4% Sát thương · Ủng giáp truyền lực lôi điện khi áp sát (Trọn bộ: +16% Sát thương & +10% Tốc đánh).",
            "legs", "voltaic_striker",
            {"bonus_hp": 24, "defense": 6, "move_bonus": 0.11, "dmg_bonus": 0.04},
            [1.0, 0.88, 0.36],
            "greaves", {"greave_style": "plate", "relief": RELIEF_SCALES},
            {1: "hachiware_blue", 2: "gold", 3: "gold_core", 4: "dark_steel"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 06: prism_sniper (Tier 2 Ranger — 21 DEF total)
        # ======================================================================
        _armor_item(
            "helm_prism_sniper",
            "Mũ Trùm Ống Ngắm Lăng Kính",
            "+22 HP, +5 Giáp, +8% Chí mạng, +5% Sát thương · Mũ trùm quang học khóa mục tiêu siêu chuẩn (Trọn bộ: +18% Sát thương Tầm Xa & +14% Chí mạng).",
            "head", "prism_sniper",
            {"bonus_hp": 22, "defense": 5, "crit_bonus": 0.08, "dmg_bonus": 0.05},
            [0.52, 1.0, 0.44],
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "soul_teal", 2: "silver", 3: "lime_core", 4: "chrono_navy"},
            EMI_LIME, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "chest_prism_sniper",
            "Áo Choàng Quang Ảnh Xạ Thủ",
            "+34 HP, +7 Giáp, +8% Sát thương, +6% Chí mạng · Áo choàng tán sắc ánh sáng hỗ trợ bắn tỉa (Trọn bộ: +18% Sát thương & +13% Tốc chạy).",
            "body", "prism_sniper",
            {"bonus_hp": 34, "defense": 7, "dmg_bonus": 0.08, "crit_bonus": 0.06},
            [0.52, 1.0, 0.44],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "soul_teal", 2: "silver", 3: "lime_core", 4: "starlight_blue"},
            EMI_LIME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_prism_sniper",
            "Ủng Khúc Xạ Tầm Xa",
            "+20 HP, +5 Giáp, +15% Tốc chạy, +5% Chí mạng · Ủng cánh gió quang học giữ thăng bằng cực tốt (Trọn bộ: +18% Sát thương & +14% Chí mạng).",
            "legs", "prism_sniper",
            {"bonus_hp": 20, "defense": 5, "move_bonus": 0.15, "crit_bonus": 0.05},
            [0.52, 1.0, 0.44],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "soul_teal", 2: "glass_ice", 3: "lime_core", 4: "chrono_navy"},
            EMI_LIME, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=10.0,
        ),

        # ======================================================================
        # SET 07: arc_conductor (Tier 3 Altar Mage — 26 DEF total)
        # ======================================================================
        _armor_item(
            "helm_arc_conductor",
            "Vương Miện Dẫn Điện Hồ Quang",
            "+24 HP, +50 MP, +6 Giáp, -8% Hao Mana · Vương miện tụ điện khuếch tán ma lực xanh lam (Trọn bộ: +22% Sát thương Phép & +11.0 MP/s).",
            "head", "arc_conductor",
            {"bonus_hp": 24, "bonus_mana": 50, "defense": 6, "mana_discount": 0.08},
            [0.34, 0.78, 1.0],
            "helm", {"helm_style": "crown", "relief": RELIEF_BROCADE},
            {1: "potion_sapphire", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SAPPHIRE, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "chest_arc_conductor",
            "Pháp Bào Tụ Điện Hồ Quang",
            "+38 HP, +70 MP, +9 Giáp, +10% Sát thương, +5.0 MP/s · Pháp bào đan mạch bạc dẫn dòng ma pháp (Trọn bộ: +22% Sát thương & -17% Hao Mana).",
            "body", "arc_conductor",
            {"bonus_hp": 38, "bonus_mana": 70, "defense": 9, "dmg_bonus": 0.10, "mp_regen": 5.0},
            [0.34, 0.78, 1.0],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "potion_sapphire", 2: "silver", 3: "cyan_core", 4: "starlight_blue"},
            EMI_SAPPHIRE, held_style="heavy", icon_yaw_deg=-28.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_arc_conductor",
            "Giáp Chân Truyền Dẫn Hồ Quang",
            "+22 HP, +40 MP, +6 Giáp, +12% Tốc chạy, -6% Hao Mana · Giáp chân hồi lưu ma lực liên tục (Trọn bộ: +22% Sát thương & +11.0 MP/s).",
            "legs", "arc_conductor",
            {"bonus_hp": 22, "bonus_mana": 40, "defense": 6, "move_bonus": 0.12, "mana_discount": 0.06},
            [0.34, 0.78, 1.0],
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "potion_sapphire", 2: "glass_ice", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SAPPHIRE, held_style="carry", icon_yaw_deg=-10.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 08: cyber_swarm (Tier 3 Altar Summoner — 25 DEF total)
        # ======================================================================
        _armor_item(
            "helm_cyber_swarm",
            "Mũ Ăng-Ten Bầy Ong Cyber",
            "+24 HP, +40 MP, +6 Giáp, +1 Ô Linh Thú, +7% Sát thương · Mũ sừng Ăng-Ten điều phối bầy linh thú mạng (Trọn bộ: +22% Sát thương, +2 Ô Linh Thú & +1 Ô Tháp Pháo).",
            "head", "cyber_swarm",
            {"bonus_hp": 24, "bonus_mana": 40, "defense": 6, "summon_slots": 1, "dmg_bonus": 0.07},
            [0.48, 0.98, 0.44],
            "helm", {"helm_style": "horned", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "gold", 3: "lime_core", 4: "dark_steel"},
            EMI_LIME, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "chest_cyber_swarm",
            "Giáp Tổ Ong Mạng Điện Từ",
            "+36 HP, +55 MP, +8 Giáp, +2 Ô Linh Thú, +10% Sát thương · Giáp lõi tụ sóng chỉ huy bầy cơ thú (Trọn bộ: +2 Ô Linh Thú & +9.0 MP/s).",
            "body", "cyber_swarm",
            {"bonus_hp": 36, "bonus_mana": 55, "defense": 8, "summon_slots": 2, "dmg_bonus": 0.10},
            [0.48, 0.98, 0.44],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "gold", 3: "lime_core", 4: "emerald"},
            EMI_LIME, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_cyber_swarm",
            "Ủng Chỉ Huy Bầy Ong Cyber",
            "+20 HP, +35 MP, +6 Giáp, +1 Ô Linh Thú, +11% Tốc chạy · Ủng trợ lực phát xung dẫn đường bầy đàn (Trọn bộ: +22% Sát thương & +2 Ô Linh Thú).",
            "legs", "cyber_swarm",
            {"bonus_hp": 20, "bonus_mana": 35, "defense": 6, "summon_slots": 1, "move_bonus": 0.11},
            [0.48, 0.98, 0.44],
            "greaves", {"greave_style": "servo", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "silver", 3: "lime_core", 4: "dark_steel"},
            EMI_LIME, held_style="carry", icon_yaw_deg=12.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 09: neon_mantis_rogue (Tier 2-3 Rogue — 22 DEF total)
        # ======================================================================
        _armor_item(
            "helm_neon_mantis_rogue",
            "Mũ Trùm Bọ Ngựa Quang Neon",
            "+22 HP, +5 Giáp, +8% Chí mạng, -10% Hồi lướt · Mũ trùm quang phổ Neon cắt xé bóng đêm (Trọn bộ: +19% Sát thương Ám Sát & +14% Chí mạng).",
            "head", "neon_mantis_rogue",
            {"bonus_hp": 22, "defense": 5, "crit_bonus": 0.08, "dash_cdr": 0.10},
            [0.54, 1.0, 0.36],
            "helm", {"helm_style": "hood", "relief": RELIEF_CHITIN},
            {1: "toxic_lime", 2: "bard_magenta", 3: "cyan_core", 4: "emerald"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_neon_mantis_rogue",
            "Giáp Lưỡi Hái Bọ Ngựa Neon",
            "+34 HP, +7 Giáp, +8% Sát thương, +7% Chí mạng · Chiến giáp siêu nhẹ viền sắc tím Neon (Trọn bộ: +19% Sát thương, +15% Tốc chạy & +12% Tốc đánh).",
            "body", "neon_mantis_rogue",
            {"bonus_hp": 34, "defense": 7, "dmg_bonus": 0.08, "crit_bonus": 0.07},
            [1.0, 0.42, 0.92],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_CHITIN},
            {1: "emerald", 2: "bard_magenta", 3: "magenta_core", 4: "dark_steel"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_neon_mantis_rogue",
            "Ủng Lướt Bóng Bọ Ngựa Neon",
            "+20 HP, +5 Giáp, +16% Tốc chạy, -13% Hồi lướt · Ủng phản lực quang ảnh nhảy vọt tức thì (Trọn bộ: +19% Sát thương & +14% Chí mạng).",
            "legs", "neon_mantis_rogue",
            {"bonus_hp": 20, "defense": 5, "move_bonus": 0.16, "dash_cdr": 0.13},
            [1.0, 0.42, 0.92],
            "greaves", {"greave_style": "stride", "relief": RELIEF_CHITIN},
            {1: "toxic_lime", 2: "aether_cyan", 3: "magenta_core", 4: "emerald"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 10: mag_aegis_paladin (Tier 3 Tank Cap — 31 DEF, 0.11 DR <= 0.12)
        # ======================================================================
        _armor_item(
            "helm_mag_aegis_paladin",
            "Mũ Chiến Giáp Từ Trường Aegis",
            "+34 HP, +8 Giáp, +1.5 HP/s · Mũ thép bạch kim phát trường lực bảo hộ Thánh Kỵ (Trọn bộ: +6 Giáp, Giảm 7% Sát thương nhận & Phản đòn 40%).",
            "head", "mag_aegis_paladin",
            {"bonus_hp": 34, "defense": 8, "hp_regen": 1.5},
            [1.0, 0.90, 0.44],
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "aether_cyan", 3: "gold_core", 4: "starlight_blue"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "chest_mag_aegis_paladin",
            "Đại Giáp Trường Từ Thánh Kỵ",
            "+52 HP, +10 Giáp, Phản đòn 18%, Giảm 4% Sát thương nhận · Đại giáp tấm bọc từ trường bất khả xâm phạm (Trọn bộ: +6 Giáp & +3.0 HP/s).",
            "body", "mag_aegis_paladin",
            {"bonus_hp": 52, "defense": 10, "thorns_pct": 0.18, "dmg_reduction": 0.04},
            [1.0, 0.90, 0.44],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "aether_cyan", 3: "gold_core", 4: "silver"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=-14.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_mag_aegis_paladin",
            "Ủng Giáp Pháo Đài Từ Trường",
            "+32 HP, +7 Giáp, +8% Tốc chạy, Phản đòn 12% · Ủng giáp bám chặt mặt đất chống đánh bật (Trọn bộ: +6 Giáp & Phản đòn 40%).",
            "legs", "mag_aegis_paladin",
            {"bonus_hp": 32, "defense": 7, "move_bonus": 0.08, "thorns_pct": 0.12},
            [1.0, 0.90, 0.44],
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "starlight_blue", 3: "gold_core", 4: "iron"},
            EMI_GOLD, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 11: synth_wave_bard (Tier 2 Synth-Wave Bard — 19 DEF total)
        # ======================================================================
        _armor_item(
            "helm_synth_wave_bard",
            "Vương Miện Tần Số Sóng Điện Tử",
            "+20 HP, +30 MP, +4 Giáp, +6% Tốc đánh · Vương miện phát sóng âm điện tử đa tầng (Trọn bộ: +16% Sát thương, +14% Tốc đánh & +14% Tốc chạy).",
            "head", "synth_wave_bard",
            {"bonus_hp": 20, "bonus_mana": 30, "defense": 4, "haste_bonus": 0.06},
            [1.0, 0.46, 0.88],
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "snack_pink", 2: "aether_cyan", 3: "magenta_core", 4: "aether_violet"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=16.0,
        ),
        _armor_item(
            "chest_synth_wave_bard",
            "Lễ Phục Khuếch Âm Sóng Điện Tử",
            "+30 HP, +45 MP, +6 Giáp, +7% Sát thương, +7% Tốc đánh · Lễ phục phát sáng nhịp sóng giao hưởng điện tử (Trọn bộ: +3.5 HP/s & +6.0 MP/s).",
            "body", "synth_wave_bard",
            {"bonus_hp": 30, "bonus_mana": 45, "defense": 6, "dmg_bonus": 0.07, "haste_bonus": 0.07},
            [0.36, 0.94, 1.0],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "snack_pink", 2: "aether_cyan", 3: "cyan_core", 4: "royal_velvet"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_synth_wave_bard",
            "Ủng Nhịp Điệu Sóng Điện Tử",
            "+18 HP, +25 MP, +5 Giáp, +13% Tốc chạy, +5% Tốc đánh · Ủng phát quang theo nhịp bước di chuyển (Trọn bộ: +16% Sát thương & +14% Tốc đánh).",
            "legs", "synth_wave_bard",
            {"bonus_hp": 18, "bonus_mana": 25, "defense": 5, "move_bonus": 0.13, "haste_bonus": 0.05},
            [1.0, 0.46, 0.88],
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "aether_cyan", 3: "magenta_core", 4: "aether_violet"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # SET 12: tachyon_reaper (Tier 3 Altar Reaper — 27 DEF total)
        # ======================================================================
        _armor_item(
            "helm_tachyon_reaper",
            "Mũ Trùm Siêu Quang Tachyon",
            "+28 HP, +6 Giáp, +7% Chí mạng, +6% Sát thương · Mũ trùm hồng ngọc cắt xuyên hạt siêu quang (Trọn bộ: +22% Sát thương, +12% Chí mạng & +3 HP Hút máu).",
            "head", "tachyon_reaper",
            {"bonus_hp": 28, "defense": 6, "crit_bonus": 0.07, "dmg_bonus": 0.06},
            [1.0, 0.30, 0.44],
            "helm", {"helm_style": "hood", "relief": RELIEF_BONE_VEIN},
            {1: "blood_ruby", 2: "silver", 3: "crimson_core", 4: "void_purple"},
            EMI_CRIMSON, held_style="carry", icon_yaw_deg=-12.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "chest_tachyon_reaper",
            "Áo Choàng Đoạt Hồn Tachyon",
            "+42 HP, +9 Giáp, +9% Sát thương, +2 HP Hút máu · Áo choàng viền bạc hấp thụ sinh lực siêu tốc (Trọn bộ: +22% Sát thương & +3 HP Hút máu).",
            "body", "tachyon_reaper",
            {"bonus_hp": 42, "defense": 9, "dmg_bonus": 0.09, "lifesteal": 2},
            [1.0, 0.30, 0.44],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BONE_VEIN},
            {1: "blood_ruby", 2: "silver", 3: "crimson_core", 4: "aether_violet"},
            EMI_CRIMSON, held_style="heavy", icon_yaw_deg=26.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_tachyon_reaper",
            "Giáp Chân Siêu Quang Tachyon",
            "+24 HP, +6 Giáp, +14% Tốc chạy, +6% Chí mạng · Giáp chân dịch chuyển chớp nhoáng đoạt hồn (Trọn bộ: +22% Sát thương & +11% Tốc đánh).",
            "legs", "tachyon_reaper",
            {"bonus_hp": 24, "defense": 6, "move_bonus": 0.14, "crit_bonus": 0.06},
            [1.0, 0.30, 0.44],
            "greaves", {"greave_style": "default", "relief": RELIEF_BONE_VEIN},
            {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "void_purple"},
            EMI_CRIMSON, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # 15 ENGINEER / ELECTRO-OPTIC ACCESSORIES & JETPACKS (#37 .. #51)
        # Strict turret_slots budget: AT MOST 3 accessories (+1 each):
        #   acc_tesla_arc_emblem (+1), acc_cyber_relay_chip (+1),
        #   acc_voltaic_overclock_core (+1).
        # Jetpacks (2): acc_tesla_arc_jetpack (T1), acc_prism_ion_jetpack (T2 Altar).
        # ======================================================================
        _acc_item(
            "acc_tesla_arc_emblem",
            "Ấn Hồ Quang Tesla",
            "Phụ kiện Kỹ Sư (Biểu tượng): +1 Ô Tháp Pháo, +15% Sát thương & +8% Tốc đánh bằng xung điện Tesla!",
            {"turret_slots": 1, "dmg_bonus": 0.15, "haste_bonus": 0.08},
            [0.34, 0.94, 1.0],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_FLUTED_ARMOR},
            {1: "copper", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_cyber_relay_chip",
            "Vi Mạch Tiếp Sóng Điện Từ",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +11% Sát thương & +9% Chí mạng đồng bộ hóa mạng hỏa lực!",
            {"turret_slots": 1, "dmg_bonus": 0.11, "crit_bonus": 0.09},
            [1.0, 0.44, 0.94],
            "gear_component", {"comp": "circuit"},
            {1: "aether_violet", 2: "silver", 3: "magenta_core", 4: "abyssal_slate"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_voltaic_overclock_core",
            "Lõi Ép Xung Siêu Tụ",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +14% Tốc đánh & +10% Sát thương khi nạp dòng siêu tụ cực đại!",
            {"turret_slots": 1, "haste_bonus": 0.14, "dmg_bonus": 0.10},
            [0.36, 0.96, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "solar_gold", 2: "iron", 3: "cyan_core", 4: "dark_steel"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_overclock_gimbal_badge,
        ),
        _acc_item(
            "acc_tesla_arc_jetpack",
            "Ba Lô Phản Lực Hồ Quang Tesla",
            "Phụ kiện Bay Kỹ Sư (Bậc 1): Động cơ Tua-Bin điện từ bay lượn linh hoạt, Nhảy Đôi, +19% Tốc chạy, +8% Tốc đánh & +3 Giáp!",
            {"wing_tier": 1, "double_jump": 1, "move_bonus": 0.19, "haste_bonus": 0.08, "defense": 3},
            [0.34, 0.94, 1.0],
            "wings", {"jetpack": True},
            {1: "copper", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_prism_ion_jetpack",
            "Động Cơ Phản Lực Ion Lăng Kính",
            "Phụ kiện Bay Kỹ Sư (Bậc 2 Tế Đàn Cổ): Tua-Bin Ion quang học bay tốc độ cao, Nhảy Đôi, +26% Tốc chạy, +10% Tốc đánh & +10% Sát thương!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.26, "haste_bonus": 0.10, "dmg_bonus": 0.10},
            [1.0, 0.46, 0.96],
            "wings", {"jetpack": True},
            {1: "glass_ice", 2: "gold", 3: "magenta_core", 4: "aether_violet"},
            EMI_MAGENTA, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_prism_rangefinder_monocle",
            "Kính Đơn Quang Học Lăng Kính",
            "Phụ kiện Kỹ Sư: +15% Chí mạng, +10% Sát thương & +6% Tốc đánh nhờ lăng kính đo khoảng cách!",
            {"crit_bonus": 0.15, "dmg_bonus": 0.10, "haste_bonus": 0.06},
            [0.34, 0.94, 1.0],
            "emblem_ring", {"form": "monocle"},
            {1: "silver", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_maglev_stride_boots",
            "Ủng Đệm Từ Trường Siêu Tốc",
            "Phụ kiện Kỹ Sư: +22% Tốc chạy, Mở khóa Nhảy Đôi bằng đệm từ tính, -16% Hồi lướt & +3 Giáp!",
            {"move_bonus": 0.22, "double_jump": 1, "dash_cdr": 0.16, "defense": 3},
            [0.36, 0.94, 1.0],
            "emblem_ring", {"form": "boot"},
            {1: "hachiware_blue", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_neon_repulsor_buckler",
            "Khiên Đẩy Từ Trường Neon",
            "Phụ kiện Kỹ Sư: +5 Giáp, -20% Hồi lướt, Giảm 4% Sát thương nhận & húc văng kẻ địch gây 36 Sát thương!",
            {"defense": 5, "dash_bash": 36, "dash_cdr": 0.20, "dmg_reduction": 0.04},
            [1.0, 0.42, 0.94],
            "shield_acc", {"shape": "buckler", "relief": RELIEF_HARLEQUIN},
            {1: "silver", 2: "bard_magenta", 3: "magenta_core", 4: "abyssal_slate"},
            EMI_MAGENTA, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_mag_barrier_aegis",
            "Đại Khiên Trường Từ Bảo Hộ",
            "Phụ kiện Phòng Thủ Kỹ Sư: +7 Giáp, +45 HP, Giảm 7% Sát thương nhận & hồi +2.5 HP/s bền bỉ!",
            {"defense": 7, "bonus_hp": 45, "dmg_reduction": 0.07, "hp_regen": 2.5},
            [0.34, 0.88, 1.0],
            "shield_acc", {"shape": "aegis", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "starlight_blue", 3: "cyan_core", 4: "iron"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_voltaic_capacitance_ring",
            "Nhẫn Siêu Tụ Điện Áp",
            "Phụ kiện Kỹ Sư: +55 MP tối đa, +7.5 MP/s hồi Mana, -16% Hao Mana & +6% Tốc đánh!",
            {"bonus_mana": 55, "mp_regen": 7.5, "mana_discount": 0.16, "haste_bonus": 0.06},
            [1.0, 0.88, 0.36],
            "emblem_ring", {"form": "ring"},
            {1: "solar_gold", 2: "silver", 3: "gold_core", 4: "chrono_navy"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=15.0, icon_tilt_deg=-16.0,
        ),
        _acc_item(
            "acc_laser_survey_circuit",
            "Bo Mạch Quét Khoáng Tia Laser",
            "Phụ kiện Kỹ Sư: +34% Sức đào khoáng sản, +11% Tốc đánh, +10% Tốc chạy & +6% Chí mạng!",
            {"mine_bonus": 0.34, "haste_bonus": 0.11, "move_bonus": 0.10, "crit_bonus": 0.06},
            [0.52, 1.0, 0.42],
            "emblem_ring", {"form": "monocle"},
            {1: "jade", 2: "gold", 3: "lime_core", 4: "dark_steel"},
            EMI_LIME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_laser_visor_lens,
        ),
        _acc_item(
            "acc_arc_coil_oscillator",
            "Cuộn Dao Động Hồ Quang",
            "Phụ kiện Kỹ Sư: +17% Tốc đánh, +9% Chí mạng & -10% Hao Mana bằng cộng hưởng điện từ!",
            {"haste_bonus": 0.17, "crit_bonus": 0.09, "mana_discount": 0.10},
            [0.34, 0.90, 1.0],
            "gear_component", {"comp": "spring"},
            {1: "copper", 2: "gold", 3: "cyan_core", 4: "dark_steel"},
            EMI_CYAN, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_optic_servo_stabilizer",
            "Bộ Ổn Định Quang-Cơ Chính Xác",
            "Phụ kiện Kỹ Sư: +13% Chí mạng, +12% Tốc chạy, +4 Giáp & -14% Hồi lướt chống giật mọi vũ khí!",
            {"crit_bonus": 0.13, "move_bonus": 0.12, "defense": 4, "dash_cdr": 0.14},
            [1.0, 0.50, 0.94],
            "gear_component", {"comp": "servo"},
            {1: "glass_ice", 2: "aether_violet", 3: "magenta_core", 4: "iron"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_tesla_grounding_plate",
            "Tấm Tiếp Địa Chống Xung Điện",
            "Phụ kiện Kỹ Sư: +6 Giáp, +50 HP, hồi +2.8 HP/s & Giảm 5% Sát thương nhận trước mọi đợt sốc điện!",
            {"defense": 6, "bonus_hp": 50, "hp_regen": 2.8, "dmg_reduction": 0.05},
            [1.0, 0.84, 0.36],
            "gear_component", {"comp": "plate", "relief": RELIEF_VORONOI_BASALT},
            {1: "bronze", 2: "solar_gold", 3: "cyan_core", 4: "iron"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_cyber_holo_blueprint",
            "Cuộn Bản Đồ Quang Ảnh Cyber",
            "Phụ kiện Kỹ Sư: +26% Sức đào khoáng sản, +11% Sát thương, +10% Tốc đánh & +4.5 MP/s hồi Mana!",
            {"mine_bonus": 0.26, "dmg_bonus": 0.11, "haste_bonus": 0.10, "mp_regen": 4.5},
            [0.38, 0.86, 1.0],
            "gear_component", {"comp": "blueprint"},
            {1: "aether_cyan", 2: "silver", 3: "magenta_core", 4: "chrono_navy"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_holo_projector_pad,
        ),

        # ======================================================================
        # 15 MULTI-CLASS TESLA / PRISM / NEON ACCESSORIES & WINGS (#52 .. #66)
        # Covers all 10 non-Engineer classes + 2x upward-swept Pinion Wings
        # ======================================================================
        _acc_item(
            "acc_voltaic_striker_emblem",
            "Huy Hiệu Xung Điện Tiên Phong",
            "Phụ kiện Chiến Binh: +15% Sát thương, +2 HP Hút máu cận chiến, +8% Tốc đánh & +3 Giáp!",
            {"dmg_bonus": 0.15, "lifesteal": 2, "haste_bonus": 0.08, "defense": 3},
            [1.0, 0.86, 0.36],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_SCALES},
            {1: "hachiware_blue", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_prism_sniper_monocle",
            "Ống Ngắm Lăng Kính Xạ Thủ",
            "Phụ kiện Xạ Thủ: +16% Chí mạng, +12% Sát thương tầm xa & +8% Tốc chạy khóa mục tiêu!",
            {"crit_bonus": 0.16, "dmg_bonus": 0.12, "move_bonus": 0.08},
            [0.52, 1.0, 0.44],
            "emblem_ring", {"form": "monocle"},
            {1: "soul_teal", 2: "silver", 3: "lime_core", 4: "chrono_navy"},
            EMI_LIME, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _acc_item(
            "acc_arc_conductor_ring",
            "Nhẫn Dẫn Điện Hồ Quang",
            "Phụ kiện Pháp Sư: +55 MP tối đa, -17% Hao Mana, +7.5 MP/s hồi Mana & +10% Sát thương phép!",
            {"bonus_mana": 55, "mana_discount": 0.17, "mp_regen": 7.5, "dmg_bonus": 0.10},
            [0.34, 0.78, 1.0],
            "emblem_ring", {"form": "ring"},
            {1: "potion_sapphire", 2: "silver", 3: "cyan_core", 4: "starlight_blue"},
            EMI_SAPPHIRE, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=11.0, icon_tilt_deg=18.0,
        ),
        _acc_item(
            "acc_cyber_hive_relay",
            "Ấn Mạng Lưới Bầy Ong Cyber",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +14% Sát thương triệu hồi & +5.5 MP/s hồi Mana!",
            {"summon_slots": 2, "dmg_bonus": 0.14, "mp_regen": 5.5},
            [0.48, 0.98, 0.44],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "gold", 3: "lime_core", 4: "emerald"},
            EMI_LIME, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_neon_mantis_watch",
            "Đồng Hồ Phản Xạ Bọ Ngựa Neon",
            "Phụ kiện Sát Thủ: +14% Chí mạng, -24% Hồi lướt [Shift] & +14% Tốc chạy chớp nhoáng!",
            {"crit_bonus": 0.14, "dash_cdr": 0.24, "move_bonus": 0.14},
            [1.0, 0.42, 0.92],
            "emblem_ring", {"form": "watch"},
            {1: "emerald", 2: "bard_magenta", 3: "lime_core", 4: "dark_steel"},
            EMI_LIME, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=13.0,
        ),
        _acc_item(
            "acc_mag_aegis_buckler",
            "Khiên Từ Trường Thánh Kỵ",
            "Phụ kiện Thánh Kỵ Sĩ: +7 Giáp, +45 HP, Phản đòn 30% & Giảm 7% Sát thương nhận!",
            {"defense": 7, "bonus_hp": 45, "thorns_pct": 0.30, "dmg_reduction": 0.07},
            [1.0, 0.78, 0.28],
            "shield_acc", {"shape": "buckler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "gold", 2: "paladin_ivory", 3: "acid_amber", 4: "solar_gold"},
            EMI_AMBER, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_synth_wave_medallion",
            "Mặt Dây Sóng Âm Điện Tử",
            "Phụ kiện Nhạc Sư: +15% Tốc đánh, +12% Sát thương, +11% Tốc chạy & hồi +2.0 HP/s!",
            {"haste_bonus": 0.15, "dmg_bonus": 0.12, "move_bonus": 0.11, "hp_regen": 2.0},
            [1.0, 0.46, 0.88],
            "emblem_ring", {"form": "medallion", "relief": RELIEF_HARLEQUIN},
            {1: "snack_pink", 2: "aether_cyan", 3: "magenta_core", 4: "aether_violet"},
            EMI_MAGENTA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=15.0,
        ),
        _acc_item(
            "acc_electro_catalysis_flask",
            "Bình Điện Phân Xúc Tác Đeo Hông",
            "Phụ kiện Giả Kim Sư: +32% Hiệu lực Bình Thuốc, +3.2 HP/s, +11% Sát thương & +6% Tốc đánh!",
            {"potion_boost": 0.32, "hp_regen": 3.2, "dmg_bonus": 0.11, "haste_bonus": 0.06},
            [0.44, 0.98, 0.62],
            "gear_component", {"comp": "reactor"},
            {1: "brass", 2: "silver", 3: "lime_core", 4: "dark_steel"},
            EMI_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_catalysis_condenser_orb,
        ),
        _acc_item(
            "acc_tachyon_reaper_ring",
            "Nhẫn Hạt Siêu Quang Tử Thần",
            "Phụ kiện Tử Thần: +15% Sát thương, +11% Chí mạng, +2 HP Hút máu & +7% Tốc đánh!",
            {"dmg_bonus": 0.15, "crit_bonus": 0.11, "lifesteal": 2, "haste_bonus": 0.07},
            [1.0, 0.30, 0.44],
            "emblem_ring", {"form": "ring"},
            {1: "blood_ruby", 2: "silver", 3: "crimson_core", 4: "void_purple"},
            EMI_CRIMSON, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=18.0, icon_tilt_deg=-24.0,
        ),
        _acc_item(
            "acc_tachyon_chrono_watch",
            "Thời Khắc Kế Siêu Quang",
            "Phụ kiện Thời Không: +14% Tốc đánh, -14% Hao Mana, -20% Hồi lướt & +40 MP tối đa!",
            {"haste_bonus": 0.14, "mana_discount": 0.14, "dash_cdr": 0.20, "bonus_mana": 40},
            [0.38, 0.94, 1.0],
            "emblem_ring", {"form": "watch"},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_TEAL, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_voltaic_flash_boots",
            "Ủng Tia Chớp Xung Điện",
            "Phụ kiện Cơ Động: +20% Tốc chạy, -22% Hồi lướt, +3 Giáp & húc văng kẻ địch gây 30 Sát thương!",
            {"move_bonus": 0.20, "dash_cdr": 0.22, "dash_bash": 30, "defense": 3},
            [1.0, 0.86, 0.36],
            "emblem_ring", {"form": "boot"},
            {1: "solar_gold", 2: "hachiware_blue", 3: "gold_core", 4: "dark_steel"},
            EMI_GOLD, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
        ),
        _acc_item(
            "acc_prism_refraction_ward",
            "Tấm Chắn Khúc Xạ Lăng Kính",
            "Phụ kiện Hộ Vệ: +6 Giáp, +35 HP, Phản đòn 28% & hồi +2.5 HP/s nhờ lá chắn ánh sáng!",
            {"defense": 6, "bonus_hp": 35, "thorns_pct": 0.28, "hp_regen": 2.5},
            [0.74, 0.56, 1.0],
            "shield_acc", {"shape": "heater", "relief": RELIEF_HARLEQUIN},
            {1: "glass_ice", 2: "aether_violet", 3: "void_core", 4: "silver"},
            EMI_VOID, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=10.0,
        ),
        _acc_item(
            "acc_optic_mana_condenser",
            "Bình Ngưng Quang Năng Tự Động",
            "Phụ kiện Pháp Lực: +55 MP, -16% Hao Mana, +6.0 MP/s & Tự động uống Bình Mana khi cạn MP!",
            {"bonus_mana": 55, "auto_mana": 1, "mana_discount": 0.16, "mp_regen": 6.0},
            [0.36, 0.82, 1.0],
            "gear_component", {"comp": "reactor"},
            {1: "aether_cyan", 2: "gold", 3: "potion_sapphire", 4: "chrono_navy"},
            EMI_SAPPHIRE, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_twin_coil_mana_siphon,
        ),
        _acc_item(
            "acc_prism_refraction_wings",
            "Đôi Cánh Khúc Xạ Lăng Kính",
            "Phụ kiện Bay Đa Hệ (Bậc 1): Đôi cánh tinh thể khúc xạ quang phổ, Nhảy Đôi, +20% Tốc chạy, +10% Chí mạng & -12% Hồi lướt!",
            {"wing_tier": 1, "double_jump": 1, "move_bonus": 0.20, "crit_bonus": 0.10, "dash_cdr": 0.12},
            [0.42, 0.92, 1.0],
            "wings", {"jetpack": False},
            {1: "glass_ice", 2: "aether_cyan", 3: "cyan_core", 4: "starlight_blue"},
            EMI_CYAN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
        ),
        _acc_item(
            "acc_neon_mantis_wings",
            "Đôi Cánh Bọ Ngựa Quang Neon",
            "Phụ kiện Bay Đa Hệ (Bậc 2 Tế Đàn Cổ): Đôi cánh quang Neon sắc bén, Nhảy Đôi, +26% Tốc chạy, +11% Sát thương, +10% Chí mạng & -16% Hồi lướt!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.26, "dmg_bonus": 0.11, "crit_bonus": 0.10, "dash_cdr": 0.16},
            [0.54, 1.0, 0.42],
            "wings", {"jetpack": False},
            {1: "toxic_lime", 2: "bard_magenta", 3: "magenta_core", 4: "emerald"},
            EMI_MAGENTA, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),
    ]

    # ==========================================================================
    # 66 CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS)
    # Allowed ingredients ONLY: existing GameData items + 8 Batch 02 Part C materials
    #   (mat_tesla_ingot, mat_prism_lens, mat_arc_coil, mat_voltaic_cell,
    #    mat_neon_filament, mat_mag_core, mat_optic_crystal, mat_cyber_circuit)
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_tesla
        _recipe("helm_engineer_tesla", "station_workbench", {"mat_tesla_ingot": 4, "mat_arc_coil": 2, "item_lens": 2}),
        _recipe("chest_engineer_tesla", "station_furnace", {"mat_tesla_ingot": 6, "mat_arc_coil": 3, "mat_voltaic_cell": 2}),
        _recipe("greaves_engineer_tesla", "station_workbench", {"mat_tesla_ingot": 5, "mat_arc_coil": 2, "mat_voltaic_cell": 1}),

        # Set 02: engineer_prism
        _recipe("helm_engineer_prism", "station_workbench", {"mat_prism_lens": 3, "mat_tesla_ingot": 3, "mat_neon_filament": 2}),
        _recipe("chest_engineer_prism", "station_workbench", {"mat_prism_lens": 5, "mat_tesla_ingot": 5, "mat_optic_crystal": 2}),
        _recipe("greaves_engineer_prism", "station_workbench", {"mat_prism_lens": 4, "mat_tesla_ingot": 4, "mat_neon_filament": 2}),

        # Set 03: engineer_voltaic
        _recipe("helm_engineer_voltaic", "station_furnace", {"mat_tesla_ingot": 5, "mat_voltaic_cell": 3, "mat_arc_coil": 2}),
        _recipe("chest_engineer_voltaic", "station_furnace", {"mat_tesla_ingot": 7, "mat_voltaic_cell": 4, "mat_mag_core": 2}),
        _recipe("greaves_engineer_voltaic", "station_furnace", {"mat_tesla_ingot": 6, "mat_voltaic_cell": 3, "mat_servo_motor": 2}),

        # Set 04: engineer_cyber
        _recipe("helm_engineer_cyber", "station_altar", {"mat_cyber_circuit": 3, "mat_mag_core": 2, "mat_neon_filament": 3}),
        _recipe("chest_engineer_cyber", "station_altar", {"mat_cyber_circuit": 5, "mat_mag_core": 3, "mat_optic_crystal": 3}),
        _recipe("greaves_engineer_cyber", "station_altar", {"mat_cyber_circuit": 4, "mat_mag_core": 2, "mat_tesla_ingot": 5}),

        # Set 05: voltaic_striker
        _recipe("helm_voltaic_striker", "station_furnace", {"mat_tesla_ingot": 5, "mat_voltaic_cell": 2, "item_bar_iron": 4}),
        _recipe("chest_voltaic_striker", "station_furnace", {"mat_tesla_ingot": 7, "mat_voltaic_cell": 4, "mat_mag_core": 1}),
        _recipe("greaves_voltaic_striker", "station_furnace", {"mat_tesla_ingot": 6, "mat_voltaic_cell": 2, "mat_arc_coil": 2}),

        # Set 06: prism_sniper
        _recipe("helm_prism_sniper", "station_workbench", {"mat_prism_lens": 4, "mat_neon_filament": 2, "item_bar_iron": 3}),
        _recipe("chest_prism_sniper", "station_workbench", {"mat_prism_lens": 6, "mat_neon_filament": 3, "mat_optic_crystal": 1}),
        _recipe("greaves_prism_sniper", "station_workbench", {"mat_prism_lens": 5, "mat_neon_filament": 2, "mat_tesla_ingot": 3}),

        # Set 07: arc_conductor
        _recipe("helm_arc_conductor", "station_altar", {"mat_arc_coil": 4, "item_bar_aether": 3, "mat_optic_crystal": 2}),
        _recipe("chest_arc_conductor", "station_altar", {"mat_arc_coil": 5, "item_bar_aether": 5, "mat_mag_core": 2}),
        _recipe("greaves_arc_conductor", "station_altar", {"mat_arc_coil": 4, "item_bar_aether": 4, "mat_voltaic_cell": 2}),

        # Set 08: cyber_swarm
        _recipe("helm_cyber_swarm", "station_altar", {"mat_cyber_circuit": 3, "mat_neon_filament": 3, "item_crystal_aether": 3}),
        _recipe("chest_cyber_swarm", "station_altar", {"mat_cyber_circuit": 4, "mat_mag_core": 2, "mat_voltaic_cell": 3}),
        _recipe("greaves_cyber_swarm", "station_altar", {"mat_cyber_circuit": 3, "mat_neon_filament": 3, "mat_tesla_ingot": 4}),

        # Set 09: neon_mantis_rogue
        _recipe("helm_neon_mantis_rogue", "station_workbench", {"mat_neon_filament": 4, "mat_prism_lens": 2, "mat_cyber_circuit": 1}),
        _recipe("chest_neon_mantis_rogue", "station_altar", {"mat_neon_filament": 6, "mat_prism_lens": 3, "mat_cyber_circuit": 2}),
        _recipe("greaves_neon_mantis_rogue", "station_workbench", {"mat_neon_filament": 5, "mat_tesla_ingot": 4, "mat_voltaic_cell": 2}),

        # Set 10: mag_aegis_paladin
        _recipe("helm_mag_aegis_paladin", "station_altar", {"mat_tesla_ingot": 6, "mat_mag_core": 2, "item_bar_aether": 4}),
        _recipe("chest_mag_aegis_paladin", "station_altar", {"mat_tesla_ingot": 8, "mat_mag_core": 4, "mat_boiler_plate": 4}),
        _recipe("greaves_mag_aegis_paladin", "station_altar", {"mat_tesla_ingot": 6, "mat_mag_core": 3, "item_bar_iron": 6}),

        # Set 11: synth_wave_bard
        _recipe("helm_synth_wave_bard", "station_workbench", {"mat_neon_filament": 3, "mat_arc_coil": 2, "mat_prism_lens": 2}),
        _recipe("chest_synth_wave_bard", "station_workbench", {"mat_neon_filament": 5, "mat_arc_coil": 3, "mat_voltaic_cell": 2}),
        _recipe("greaves_synth_wave_bard", "station_workbench", {"mat_neon_filament": 4, "mat_arc_coil": 2, "mat_tesla_ingot": 3}),

        # Set 12: tachyon_reaper
        _recipe("helm_tachyon_reaper", "station_altar", {"mat_optic_crystal": 3, "mat_cyber_circuit": 2, "item_soul_ectoplasm": 3}),
        _recipe("chest_tachyon_reaper", "station_altar", {"mat_optic_crystal": 4, "mat_mag_core": 3, "item_soul_ectoplasm": 5}),
        _recipe("greaves_tachyon_reaper", "station_altar", {"mat_optic_crystal": 3, "mat_neon_filament": 4, "item_soul_ectoplasm": 3}),

        # 15 Engineer / Electro-Optic Accessories & Jetpacks
        _recipe("acc_tesla_arc_emblem", "station_workbench", {"mat_tesla_ingot": 4, "mat_arc_coil": 4, "mat_voltaic_cell": 2}),
        _recipe("acc_cyber_relay_chip", "station_altar", {"mat_cyber_circuit": 4, "mat_mag_core": 2, "mat_neon_filament": 3}),
        _recipe("acc_voltaic_overclock_core", "station_altar", {"mat_voltaic_cell": 4, "mat_mag_core": 2, "mat_arc_coil": 3}),
        _recipe("acc_tesla_arc_jetpack", "station_furnace", {"mat_tesla_ingot": 5, "mat_arc_coil": 4, "mat_voltaic_cell": 3}),
        _recipe("acc_prism_ion_jetpack", "station_altar", {"mat_mag_core": 4, "mat_optic_crystal": 4, "mat_cyber_circuit": 3, "item_bar_aether": 5}),
        _recipe("acc_prism_rangefinder_monocle", "station_workbench", {"mat_prism_lens": 4, "mat_optic_crystal": 2, "mat_tesla_ingot": 3}),
        _recipe("acc_maglev_stride_boots", "station_furnace", {"mat_tesla_ingot": 5, "mat_mag_core": 2, "mat_voltaic_cell": 2}),
        _recipe("acc_neon_repulsor_buckler", "station_workbench", {"mat_tesla_ingot": 5, "mat_neon_filament": 4, "mat_arc_coil": 2}),
        _recipe("acc_mag_barrier_aegis", "station_altar", {"mat_tesla_ingot": 6, "mat_mag_core": 3, "mat_boiler_plate": 3}),
        _recipe("acc_voltaic_capacitance_ring", "station_workbench", {"mat_voltaic_cell": 3, "mat_arc_coil": 3, "item_crystal_aether": 3}),
        _recipe("acc_laser_survey_circuit", "station_workbench", {"mat_cyber_circuit": 2, "mat_prism_lens": 3, "mat_neon_filament": 3}),
        _recipe("acc_arc_coil_oscillator", "station_workbench", {"mat_arc_coil": 4, "mat_tesla_ingot": 3, "mat_clockwork_spring": 2}),
        _recipe("acc_optic_servo_stabilizer", "station_workbench", {"mat_prism_lens": 3, "mat_servo_motor": 2, "mat_cyber_circuit": 2}),
        _recipe("acc_tesla_grounding_plate", "station_furnace", {"mat_tesla_ingot": 6, "mat_arc_coil": 3, "item_bar_copper": 4}),
        _recipe("acc_cyber_holo_blueprint", "station_altar", {"mat_cyber_circuit": 3, "mat_optic_crystal": 2, "mat_neon_filament": 3}),

        # 15 Multi-Class Tesla / Prism / Neon Accessories & Wings
        _recipe("acc_voltaic_striker_emblem", "station_furnace", {"mat_tesla_ingot": 5, "mat_voltaic_cell": 3, "item_bar_iron": 4}),
        _recipe("acc_prism_sniper_monocle", "station_workbench", {"mat_prism_lens": 4, "mat_neon_filament": 3, "mat_optic_crystal": 1}),
        _recipe("acc_arc_conductor_ring", "station_altar", {"mat_arc_coil": 4, "item_bar_aether": 3, "mat_voltaic_cell": 2}),
        _recipe("acc_cyber_hive_relay", "station_altar", {"mat_cyber_circuit": 3, "mat_neon_filament": 4, "item_bar_aether": 3}),
        _recipe("acc_neon_mantis_watch", "station_workbench", {"mat_neon_filament": 4, "mat_cyber_circuit": 2, "item_gear_chrono": 1}),
        _recipe("acc_mag_aegis_buckler", "station_altar", {"mat_tesla_ingot": 6, "mat_mag_core": 3, "item_bar_iron": 5}),
        _recipe("acc_synth_wave_medallion", "station_workbench", {"mat_neon_filament": 4, "mat_prism_lens": 3, "mat_arc_coil": 2}),
        _recipe("acc_electro_catalysis_flask", "station_workbench", {"mat_voltaic_cell": 3, "mat_prism_lens": 2, "item_gel": 6}),
        _recipe("acc_tachyon_reaper_ring", "station_altar", {"mat_optic_crystal": 3, "mat_cyber_circuit": 2, "item_soul_ectoplasm": 4}),
        _recipe("acc_tachyon_chrono_watch", "station_altar", {"mat_optic_crystal": 3, "mat_cyber_circuit": 2, "item_gear_chrono": 2}),
        _recipe("acc_voltaic_flash_boots", "station_furnace", {"mat_tesla_ingot": 5, "mat_voltaic_cell": 3, "mat_arc_coil": 2}),
        _recipe("acc_prism_refraction_ward", "station_furnace", {"mat_prism_lens": 4, "mat_optic_crystal": 2, "mat_tesla_ingot": 4}),
        _recipe("acc_optic_mana_condenser", "station_altar", {"mat_optic_crystal": 3, "mat_voltaic_cell": 3, "item_crystal_aether": 4}),
        _recipe("acc_prism_refraction_wings", "station_workbench", {"mat_prism_lens": 5, "mat_neon_filament": 4, "item_bar_aether": 3}),
        _recipe("acc_neon_mantis_wings", "station_altar", {"mat_mag_core": 4, "mat_optic_crystal": 4, "mat_cyber_circuit": 3, "mat_neon_filament": 5}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
