"""Seed the complete 10-Class System, 66 New Items, 62 New Recipes, and Updated Campaign Knowledge Graph into `vault/`.

Run:
  D:\\Programs\\PY312\\python.exe tools/seed_10classes_and_campaign_kg.py
  D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py sync --write-gd
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from gameplay_kg_engine import (  # noqa: E402
    ITEM_SUBFOLDER_BY_KIND,
    ITEM_TAG_BY_KIND,
    VAULT_DIR,
    GameplayKnowledgeGraph,
    _dump_note,
    _parse_frontmatter,
    _write_file,
)


# ==============================================================================
# 1. EXACT 66 NEW ITEMS (order 49..114)
# ==============================================================================
NEW_ITEMS: list[dict[str, Any]] = [
    # --- 20 NEW WEAPONS (order 49..68) ---
    {
        "id": "sword_zenith_aetherfall",
        "order": 49,
        "tier": 4,
        "name": "Thiên Kiếm Aetherfall",
        "kind": "melee_zenith",
        "weapon_class": "melee",
        "damage": 125,
        "range": 5.5,
        "proj_speed": 28.0,
        "knockback": 12.0,
        "cooldown": 0.24,
        "mana_cost": 0,
        "glow": [0.65, 0.92, 1.00],
        "desc": "125 Sát thương Tối Thượng (Melee Zenith · 0 MP) — Hợp nhất di sản 3 giai đoạn, tung liên hoàn kiếm ảnh cầu vồng xuyên phá mọi Boss!",
        "uses_vfx": ["vfx_slash_arc", "vfx_sword_wave", "vfx_terraprisma_slash"],
        "dropped_by": ["boss_e7_omega_chronos_prime"],
        "class_note": "melee",
    },
    {
        "id": "bow_sakura_wind",
        "order": 50,
        "tier": 1,
        "name": "Cung Hoa Anh Đào",
        "kind": "ranger",
        "weapon_class": "ranger",
        "damage": 28,
        "range": 18.0,
        "proj_speed": 24.0,
        "knockback": 5.0,
        "cooldown": 0.34,
        "glow": [1.00, 0.58, 0.80],
        "desc": "28 Sát thương Xạ Thủ (Ranger) — Bắn mũi tên phong hoa tốc độ cao tầm xa 18m.",
        "uses_vfx": ["vfx_star_bolt"],
        "dropped_by": ["boss_s1_prism_slime_emperor", "boss_e1_sakura_stag_kami"],
        "class_note": "ranger",
    },
    {
        "id": "crossbow_clockwork",
        "order": 51,
        "tier": 3,
        "name": "Nỏ Đại Bác Dây Cót",
        "kind": "ranger",
        "weapon_class": "ranger",
        "damage": 48,
        "range": 20.0,
        "proj_speed": 30.0,
        "knockback": 6.8,
        "cooldown": 0.32,
        "crit_bonus": 0.15,
        "glow": [0.42, 0.95, 0.72],
        "desc": "48 Sát thương Xạ Thủ (+15% Chí mạng) — Bắn tiễn cơ giới xuyên giáp siêu tốc 30 m/s.",
        "uses_vfx": ["vfx_star_bolt"],
        "dropped_by": ["boss_s8_chrono_twins_castor_pollux", "boss_e3_sky_galleon_tempest"],
        "class_note": "ranger",
    },
    {
        "id": "gun_supernova",
        "order": 52,
        "tier": 4,
        "name": "Pháo Siêu Tân Tinh",
        "kind": "ranger",
        "weapon_class": "ranger",
        "damage": 78,
        "range": 22.0,
        "proj_speed": 34.0,
        "knockback": 7.5,
        "cooldown": 0.26,
        "crit_bonus": 0.12,
        "glow": [0.35, 1.00, 0.65],
        "desc": "78 Sát thương Xạ Thủ (+12% Chí mạng) — Nã đạn năng lượng siêu tân tinh tầm 22m cực nhanh!",
        "uses_vfx": ["vfx_star_bolt"],
        "dropped_by": ["boss_s10_leviathan_tidemaster"],
        "class_note": "ranger",
    },
    {
        "id": "tome_verdant_spore",
        "order": 53,
        "tier": 2,
        "name": "Cổ Thư Rừng Già",
        "kind": "mage",
        "weapon_class": "mage",
        "damage": 44,
        "range": 16.0,
        "proj_speed": 17.5,
        "knockback": 5.2,
        "cooldown": 0.34,
        "mana_cost": 10,
        "glow": [0.38, 0.96, 0.68],
        "desc": "44 Sát thương Phép (10 MP · Mage) — Triệu hồi cầu bào tử cổ thụ truy kích mục tiêu.",
        "uses_vfx": ["vfx_star_bolt"],
        "dropped_by": ["boss_s5_abyssal_wyrm_ouroboros"],
        "class_note": "mage",
    },
    {
        "id": "staff_eclipse_prism",
        "order": 54,
        "tier": 4,
        "name": "Quyền Trượng Lăng Kính Vô Cực",
        "kind": "mage",
        "weapon_class": "mage",
        "damage": 82,
        "range": 20.0,
        "proj_speed": 26.0,
        "knockback": 7.0,
        "cooldown": 0.30,
        "mana_cost": 14,
        "glow": [0.38, 0.86, 1.00],
        "desc": "82 Sát thương Phép (14 MP · Mage) — Phóng chùm tia khúc xạ lăng kính cầu vồng xuyên tâm Boss!",
        "uses_vfx": ["vfx_star_bolt", "vfx_terraprisma_slash"],
        "dropped_by": ["boss_s11_eclipse_archbishop_solaris"],
        "class_note": "mage",
    },
    {
        "id": "staff_vespera_bee",
        "order": 55,
        "tier": 2,
        "name": "Gậy Linh Phong Vespera",
        "kind": "summoner_bee",
        "weapon_class": "summoner",
        "damage": 30,
        "range": 16.0,
        "proj_speed": 22.0,
        "knockback": 4.0,
        "cooldown": 0.24,
        "mana_cost": 8,
        "max_summons": 6,
        "glow": [1.00, 0.84, 0.32],
        "desc": "30 Sát thương Triệu Hồi (8 MP · Tối đa 6 Ong Pha Lê) — Triệu hồi bầy Ong Linh Phong tự truy sát Boss!",
        "uses_vfx": ["vfx_slash_arc"],
        "dropped_by": ["boss_s4_vespera_matriarch"],
        "class_note": "summoner",
    },
    {
        "id": "whip_soul_vine",
        "order": 56,
        "tier": 3,
        "name": "Roi Linh Hồn Cổ Thụ",
        "kind": "summoner_whip",
        "weapon_class": "summoner",
        "damage": 46,
        "range": 4.8,
        "knockback": 7.5,
        "cooldown": 0.32,
        "glow": [0.65, 0.52, 1.00],
        "desc": "46 Sát thương Roi Triệu Hồi (4.8m) — Quất dây gai đánh dấu mục tiêu cho toàn bộ linh thú dồn sát thương!",
        "uses_vfx": ["vfx_slash_arc"],
        "dropped_by": ["boss_s9_verdant_behemoth_sylvanus"],
        "class_note": "summoner",
    },
    {
        "id": "dagger_shadow_kunai",
        "order": 57,
        "tier": 1,
        "name": "Phi Đao Ảnh Vũ",
        "kind": "rogue",
        "weapon_class": "rogue",
        "damage": 32,
        "range": 15.0,
        "proj_speed": 26.0,
        "knockback": 4.5,
        "cooldown": 0.24,
        "crit_bonus": 0.12,
        "glow": [0.84, 0.38, 1.00],
        "desc": "32 Sát thương Sát Thủ (+12% Chí mạng · Rogue) — Phi tiêu bóng đêm tốc độ cao, kích hoạt Stealth Strike!",
        "uses_vfx": ["vfx_slash_arc"],
        "dropped_by": ["boss_s2_astral_watcher_oculus"],
        "class_note": "rogue",
    },
    {
        "id": "chakram_blood_jester",
        "order": 58,
        "tier": 3,
        "name": "Luân Đao Huyết Nguyệt",
        "kind": "rogue",
        "weapon_class": "rogue",
        "damage": 62,
        "range": 17.0,
        "proj_speed": 24.0,
        "knockback": 6.5,
        "cooldown": 0.26,
        "crit_bonus": 0.16,
        "glow": [0.95, 0.30, 0.88],
        "desc": "62 Sát thương Sát Thủ (+16% Chí mạng · Rogue) — Phóng luân đao boomerang cắt xuyên kẻ địch rồi bay ngược về!",
        "uses_vfx": ["vfx_sword_wave"],
        "dropped_by": ["boss_e2_bloodmoon_jester"],
        "class_note": "rogue",
    },
    {
        "id": "hammer_sun_paladin",
        "order": 59,
        "tier": 2,
        "name": "Thánh Chùy Bình Minh",
        "kind": "paladin",
        "weapon_class": "paladin",
        "damage": 52,
        "range": 14.0,
        "proj_speed": 20.0,
        "knockback": 10.5,
        "cooldown": 0.38,
        "mana_cost": 8,
        "glow": [1.00, 0.84, 0.34],
        "desc": "52 Sát thương Thánh Kỵ Sĩ (8 MP · Paladin) — Ném búa thần hồi chuyển tích lũy Khiên Quang Minh!",
        "uses_vfx": ["vfx_slash_arc"],
        "dropped_by": ["boss_s7_magma_bastion_vulcan"],
        "class_note": "paladin",
    },
    {
        "id": "lance_aegis_radiant",
        "order": 60,
        "tier": 4,
        "name": "Thánh Thương Quang Khiên",
        "kind": "paladin",
        "weapon_class": "paladin",
        "damage": 76,
        "range": 4.4,
        "proj_speed": 24.0,
        "knockback": 12.0,
        "cooldown": 0.34,
        "mana_cost": 8,
        "glow": [1.00, 0.90, 0.45],
        "desc": "76 Sát thương Thánh Kỵ Sĩ (8 MP · Paladin) — Đâm thương ánh sáng đẩy lùi cực mạnh & dựng Giáp Ảo!",
        "uses_vfx": ["vfx_slash_arc", "vfx_sword_wave"],
        "dropped_by": ["boss_s11_eclipse_archbishop_solaris"],
        "class_note": "paladin",
    },
    {
        "id": "lute_sakura_chime",
        "order": 61,
        "tier": 1,
        "name": "Đàn Tỳ Bà Anh Đào",
        "kind": "bard",
        "weapon_class": "bard",
        "damage": 34,
        "range": 16.0,
        "proj_speed": 19.0,
        "knockback": 5.0,
        "cooldown": 0.32,
        "mana_cost": 6,
        "glow": [1.00, 0.48, 0.78],
        "desc": "34 Sát thương Nhạc Sư (6 MP · Bard) — Gảy sóng âm hoa đào tích Nhịp Cộng Hưởng tăng tốc đánh!",
        "uses_vfx": ["vfx_star_bolt"],
        "dropped_by": ["boss_e1_sakura_stag_kami"],
        "class_note": "bard",
    },
    {
        "id": "harp_celestial_symphony",
        "order": 62,
        "tier": 4,
        "name": "Đàn Hạc Giao Hưởng Tinh Hà",
        "kind": "bard",
        "weapon_class": "bard",
        "damage": 70,
        "range": 19.0,
        "proj_speed": 22.0,
        "knockback": 6.5,
        "cooldown": 0.30,
        "mana_cost": 10,
        "glow": [1.00, 0.56, 0.88],
        "desc": "70 Sát thương Nhạc Sư (10 MP · Bard) — Hợp âm tinh hà đa tia ban hào quang Haste & DMG toàn đội!",
        "uses_vfx": ["vfx_star_bolt", "vfx_terraprisma_slash"],
        "dropped_by": ["boss_e5_seraphina_prism_empress"],
        "class_note": "bard",
    },
    {
        "id": "flask_volatile_acid",
        "order": 63,
        "tier": 2,
        "name": "Bình Giả Kim Axit Bào Tử",
        "kind": "alchemist",
        "weapon_class": "alchemist",
        "damage": 36,
        "range": 14.0,
        "proj_speed": 16.0,
        "knockback": 5.5,
        "cooldown": 0.36,
        "glow": [0.54, 0.96, 0.28],
        "desc": "36 Sát thương Giả Kim (Alchemist) — Ném bình axit vỡ thành vũng hóa chất bào mòn mục tiêu!",
        "uses_vfx": ["vfx_void_orb"],
        "dropped_by": ["boss_s4_vespera_matriarch"],
        "class_note": "alchemist",
    },
    {
        "id": "launcher_hellfire_alembic",
        "order": 64,
        "tier": 4,
        "name": "Lò Phun Giả Kim Dung Nham",
        "kind": "alchemist",
        "weapon_class": "alchemist",
        "damage": 74,
        "range": 16.0,
        "proj_speed": 17.5,
        "knockback": 8.5,
        "cooldown": 0.38,
        "glow": [0.64, 1.00, 0.30],
        "desc": "74 Sát thương Giả Kim (Alchemist) — Phóng cầu dung nham giả kim nổ lan thiêu đốt diện rộng!",
        "uses_vfx": ["vfx_void_orb"],
        "dropped_by": ["boss_e6_pumpkin_dreadlord_samhain"],
        "class_note": "alchemist",
    },
    {
        "id": "scythe_crypt_warden",
        "order": 65,
        "tier": 2,
        "name": "Lưỡi Hái Hộ Mộ Ossian",
        "kind": "reaper",
        "weapon_class": "reaper",
        "damage": 42,
        "range": 3.9,
        "proj_speed": 18.0,
        "knockback": 8.2,
        "cooldown": 0.34,
        "glow": [1.00, 0.24, 0.46],
        "desc": "42 Sát thương Tử Thần (Reaper) — Chém vòng cung tích Soul Stacks & phóng trăng khuyết u minh!",
        "uses_vfx": ["vfx_slash_arc", "vfx_sword_wave"],
        "dropped_by": ["boss_s3_warden_graveknight"],
        "class_note": "reaper",
    },
    {
        "id": "scythe_samhain_harvester",
        "order": 66,
        "tier": 4,
        "name": "Tử Liêm Hắc Hỏa Samhain",
        "kind": "reaper",
        "weapon_class": "reaper",
        "damage": 80,
        "range": 4.5,
        "proj_speed": 22.0,
        "knockback": 9.5,
        "cooldown": 0.32,
        "glow": [1.00, 0.30, 0.52],
        "desc": "80 Sát thương Tử Thần (Reaper) — Đại liêm hắc hỏa gặt Hồn Ấn hút máu & kích nổ Trảm Linh chí mạng!",
        "uses_vfx": ["vfx_slash_arc", "vfx_sword_wave"],
        "dropped_by": ["boss_e6_pumpkin_dreadlord_samhain"],
        "class_note": "reaper",
    },
    {
        "id": "orb_chrono_pendulum",
        "order": 67,
        "tier": 3,
        "name": "Thiên Cầu Con Lắc Thời Gian",
        "kind": "chronomancer",
        "weapon_class": "chronomancer",
        "damage": 45,
        "range": 17.0,
        "proj_speed": 19.0,
        "knockback": 5.5,
        "cooldown": 0.34,
        "mana_cost": 9,
        "glow": [0.40, 0.96, 1.00],
        "desc": "45 Sát thương Thời Không (9 MP · Chronomancer) — Bắn cầu thời gian làm chậm quái & rút hồi chiêu!",
        "uses_vfx": ["vfx_star_bolt"],
        "dropped_by": ["boss_s8_chrono_twins_castor_pollux"],
        "class_note": "chronomancer",
    },
    {
        "id": "scepter_omega_singularity",
        "order": 68,
        "tier": 4,
        "name": "Quyền Trượng Kỳ Điểm Thời Không",
        "kind": "chronomancer",
        "weapon_class": "chronomancer",
        "damage": 84,
        "range": 20.0,
        "proj_speed": 25.0,
        "knockback": 7.5,
        "cooldown": 0.32,
        "mana_cost": 12,
        "glow": [0.42, 0.98, 1.00],
        "desc": "84 Sát thương Thời Không (12 MP · Chronomancer) — Triệu hồi dị điểm thời không giam chân & nghiền nát Boss!",
        "uses_vfx": ["vfx_star_bolt", "vfx_void_orb"],
        "dropped_by": ["boss_e7_omega_chronos_prime"],
        "class_note": "chronomancer",
    },

    # --- 27 NEW ARMOR PIECES (9 Complete 3-Piece Sets, order 69..95) ---
    # 1) solar_vanguard (Tier 4 Melee)
    {
        "id": "helm_solar_vanguard", "order": 69, "tier": 4,
        "name": "Mũ Nhật Quang Chiến Thần", "kind": "armor", "slot": "head", "armor_set": "solar_vanguard",
        "bonus_hp": 50, "defense": 10, "dmg_bonus": 0.08, "crit_bonus": 0.05,
        "glow": [1.00, 0.44, 0.34],
        "desc": "+50 HP, +10 DEF, +8% DMG, +5% Crit · Mũ Nhật Quang (Trọn bộ: +25% Melee DMG & Giáp Lửa Thái Dương).",
    },
    {
        "id": "chest_solar_vanguard", "order": 70, "tier": 4,
        "name": "Chiến Giáp Nhật Quang Thái Dương", "kind": "armor", "slot": "body", "armor_set": "solar_vanguard",
        "bonus_hp": 80, "defense": 14, "dmg_bonus": 0.12,
        "glow": [1.00, 0.44, 0.34],
        "desc": "+80 HP, +14 DEF, +12% DMG · Giáp ngực Nhật Quang (Trọn bộ: +25% Melee DMG & Giáp Lửa Thái Dương).",
    },
    {
        "id": "greaves_solar_vanguard", "order": 71, "tier": 4,
        "name": "Ủng Giáp Nhật Quang Chiến Thần", "kind": "armor", "slot": "legs", "armor_set": "solar_vanguard",
        "bonus_hp": 40, "defense": 9, "move_bonus": 0.14, "dmg_bonus": 0.06,
        "glow": [1.00, 0.44, 0.34],
        "desc": "+40 HP, +9 DEF, +14% SPD, +6% DMG · Ủng Nhật Quang (Trọn bộ: +25% Melee DMG & Giáp Lửa Thái Dương).",
    },
    # 2) ranger (Tier 3 Ranger)
    {
        "id": "helm_ranger", "order": 72, "tier": 3,
        "name": "Mũ Trùm Xạ Thủ Tinh Giới", "kind": "armor", "slot": "head", "armor_set": "ranger",
        "bonus_hp": 20, "defense": 5, "crit_bonus": 0.10, "dmg_bonus": 0.08,
        "glow": [0.32, 0.94, 0.62],
        "desc": "+20 HP, +5 DEF, +10% Crit, +8% DMG · Mũ Xạ Thủ (Trọn bộ: +20% Ranger DMG & +14% Crit).",
    },
    {
        "id": "chest_ranger", "order": 73, "tier": 3,
        "name": "Áo Choàng Da Xạ Thủ Tinh Giới", "kind": "armor", "slot": "body", "armor_set": "ranger",
        "bonus_hp": 35, "defense": 7, "dmg_bonus": 0.10, "crit_bonus": 0.06,
        "glow": [0.32, 0.94, 0.62],
        "desc": "+35 HP, +7 DEF, +10% DMG, +6% Crit · Áo choàng Xạ Thủ (Trọn bộ: +20% Ranger DMG & +14% Crit).",
    },
    {
        "id": "greaves_ranger", "order": 74, "tier": 3,
        "name": "Ủng Săn Xạ Thủ Tinh Giới", "kind": "armor", "slot": "legs", "armor_set": "ranger",
        "bonus_hp": 20, "defense": 5, "move_bonus": 0.16, "crit_bonus": 0.05,
        "glow": [0.32, 0.94, 0.62],
        "desc": "+20 HP, +5 DEF, +16% SPD, +5% Crit · Ủng Xạ Thủ (Trọn bộ: +20% Ranger DMG & +14% Crit).",
    },
    # 3) summoner (Tier 3 Summoner)
    {
        "id": "helm_summoner", "order": 75, "tier": 3,
        "name": "Mũ Triệu Hồi Linh Thú", "kind": "armor", "slot": "head", "armor_set": "summoner",
        "bonus_hp": 15, "bonus_mana": 40, "defense": 4, "summon_slots": 2, "dmg_bonus": 0.08,
        "glow": [0.64, 0.48, 1.00],
        "desc": "+15 HP, +40 MP, +4 DEF, +2 Ô Linh Thú, +8% DMG · Mũ Triệu Hồi (Trọn bộ: +24% Summon DMG & +3 Slots).",
    },
    {
        "id": "chest_summoner", "order": 76, "tier": 3,
        "name": "Áo Choàng Triệu Hồi Linh Thú", "kind": "armor", "slot": "body", "armor_set": "summoner",
        "bonus_hp": 30, "bonus_mana": 60, "defense": 6, "summon_slots": 2, "dmg_bonus": 0.12,
        "glow": [0.64, 0.48, 1.00],
        "desc": "+30 HP, +60 MP, +6 DEF, +2 Ô Linh Thú, +12% DMG · Áo Triệu Hồi (Trọn bộ: +24% Summon DMG & +3 Slots).",
    },
    {
        "id": "greaves_summoner", "order": 77, "tier": 3,
        "name": "Ủng Triệu Hồi Linh Thú", "kind": "armor", "slot": "legs", "armor_set": "summoner",
        "bonus_hp": 15, "bonus_mana": 30, "defense": 4, "summon_slots": 1, "move_bonus": 0.10,
        "glow": [0.64, 0.48, 1.00],
        "desc": "+15 HP, +30 MP, +4 DEF, +1 Ô Linh Thú, +10% SPD · Ủng Triệu Hồi (Trọn bộ: +24% Summon DMG & +3 Slots).",
    },
    # 4) rogue (Tier 3 Rogue)
    {
        "id": "helm_rogue", "order": 78, "tier": 3,
        "name": "Mặt Nạ Ảnh Vũ Sát Thủ", "kind": "armor", "slot": "head", "armor_set": "rogue",
        "bonus_hp": 20, "defense": 5, "crit_bonus": 0.10, "dash_cdr": 0.10,
        "glow": [0.85, 0.36, 1.00],
        "desc": "+20 HP, +5 DEF, +10% Crit, -10% Dash CD · Mặt nạ Sát Thủ (Trọn bộ: Tàng Hình Stealth Strike x1.85).",
    },
    {
        "id": "chest_rogue", "order": 79, "tier": 3,
        "name": "Giáp Dạ Hành Ảnh Vũ", "kind": "armor", "slot": "body", "armor_set": "rogue",
        "bonus_hp": 30, "defense": 7, "dmg_bonus": 0.10, "crit_bonus": 0.08,
        "glow": [0.85, 0.36, 1.00],
        "desc": "+30 HP, +7 DEF, +10% DMG, +8% Crit · Giáp Sát Thủ (Trọn bộ: Tàng Hình Stealth Strike x1.85).",
    },
    {
        "id": "greaves_rogue", "order": 80, "tier": 3,
        "name": "Ủng Bóng Đêm Ảnh Vũ", "kind": "armor", "slot": "legs", "armor_set": "rogue",
        "bonus_hp": 20, "defense": 5, "move_bonus": 0.18, "dash_cdr": 0.15,
        "glow": [0.85, 0.36, 1.00],
        "desc": "+20 HP, +5 DEF, +18% SPD, -15% Dash CD · Ủng Sát Thủ (Trọn bộ: Tàng Hình Stealth Strike x1.85).",
    },
    # 5) paladin (Tier 3 Paladin)
    {
        "id": "helm_paladin", "order": 81, "tier": 3,
        "name": "Mũ Thánh Kỵ Sĩ Quang Khiên", "kind": "armor", "slot": "head", "armor_set": "paladin",
        "bonus_hp": 55, "defense": 11, "hp_regen": 1.5,
        "glow": [1.00, 0.84, 0.34],
        "desc": "+55 HP, +11 DEF, +1.5 HP/s · Mũ Thánh Kỵ Sĩ (Trọn bộ: +10 DEF, Khiên Quang Minh & Phản Sát Thương).",
    },
    {
        "id": "chest_paladin", "order": 82, "tier": 3,
        "name": "Đại Giáp Thánh Kỵ Sĩ Quang Khiên", "kind": "armor", "slot": "body", "armor_set": "paladin",
        "bonus_hp": 90, "defense": 16, "hp_regen": 2.5, "thorns_pct": 0.25,
        "glow": [1.00, 0.84, 0.34],
        "desc": "+90 HP, +16 DEF, +2.5 HP/s, +25% Phản Đòn · Đại giáp Thánh Kỵ Sĩ (Trọn bộ: Giáp Ảo & Phản Thương).",
    },
    {
        "id": "greaves_paladin", "order": 83, "tier": 3,
        "name": "Hộ Thối Thánh Kỵ Sĩ Quang Khiên", "kind": "armor", "slot": "legs", "armor_set": "paladin",
        "bonus_hp": 45, "defense": 10, "move_bonus": 0.06, "thorns_pct": 0.15,
        "glow": [1.00, 0.84, 0.34],
        "desc": "+45 HP, +10 DEF, +6% SPD, +15% Phản Đòn · Giáp chân Thánh Kỵ Sĩ (Trọn bộ: Pháo đài bất hoại).",
    },
    # 6) bard (Tier 3 Bard)
    {
        "id": "helm_bard", "order": 84, "tier": 3,
        "name": "Mũ Nhạc Sư Linh Âm", "kind": "armor", "slot": "head", "armor_set": "bard",
        "bonus_hp": 20, "bonus_mana": 35, "defense": 5, "haste_bonus": 0.08,
        "glow": [1.00, 0.48, 0.78],
        "desc": "+20 HP, +35 MP, +5 DEF, +8% Haste · Mũ Nhạc Sư (Trọn bộ: Hào quang Cộng Hưởng +20% Haste & DMG).",
    },
    {
        "id": "chest_bard", "order": 85, "tier": 3,
        "name": "Lễ Phục Nhạc Sư Linh Âm", "kind": "armor", "slot": "body", "armor_set": "bard",
        "bonus_hp": 35, "bonus_mana": 50, "defense": 7, "dmg_bonus": 0.10, "haste_bonus": 0.10,
        "glow": [1.00, 0.48, 0.78],
        "desc": "+35 HP, +50 MP, +7 DEF, +10% DMG, +10% Haste · Lễ phục Nhạc Sư (Trọn bộ: Giao hưởng tăng lực).",
    },
    {
        "id": "greaves_bard", "order": 86, "tier": 3,
        "name": "Ủng Nhạc Sư Linh Âm", "kind": "armor", "slot": "legs", "armor_set": "bard",
        "bonus_hp": 20, "bonus_mana": 25, "defense": 5, "move_bonus": 0.14, "haste_bonus": 0.06,
        "glow": [1.00, 0.48, 0.78],
        "desc": "+20 HP, +25 MP, +5 DEF, +14% SPD, +6% Haste · Ủng Nhạc Sư (Trọn bộ: Cộng hưởng toàn đội).",
    },
    # 7) alchemist (Tier 3 Alchemist)
    {
        "id": "helm_alchemist", "order": 87, "tier": 3,
        "name": "Kính Bảo Hộ Giả Kim Sư", "kind": "armor", "slot": "head", "armor_set": "alchemist",
        "bonus_hp": 30, "defense": 6, "potion_boost": 0.15, "dmg_bonus": 0.07,
        "glow": [0.54, 0.96, 0.28],
        "desc": "+30 HP, +6 DEF, +15% Hiệu lực Thuốc, +7% DMG · Kính Giả Kim (Trọn bộ: +40% Thuốc & Vũng Axit kéo dài).",
    },
    {
        "id": "chest_alchemist", "order": 88, "tier": 3,
        "name": "Áo Choàng Giả Kim Bào Tử", "kind": "armor", "slot": "body", "armor_set": "alchemist",
        "bonus_hp": 50, "defense": 8, "potion_boost": 0.25, "dmg_bonus": 0.10,
        "glow": [0.54, 0.96, 0.28],
        "desc": "+50 HP, +8 DEF, +25% Hiệu lực Thuốc, +10% DMG · Áo choàng Giả Kim (Trọn bộ: Khuếch đại Độc & Buff).",
    },
    {
        "id": "greaves_alchemist", "order": 89, "tier": 3,
        "name": "Ủng Da Giả Kim Bào Tử", "kind": "armor", "slot": "legs", "armor_set": "alchemist",
        "bonus_hp": 25, "defense": 6, "move_bonus": 0.10, "hp_regen": 1.5,
        "glow": [0.54, 0.96, 0.28],
        "desc": "+25 HP, +6 DEF, +10% SPD, +1.5 HP/s · Ủng Giả Kim (Trọn bộ: Bậc thầy bình thuốc chiến đấu).",
    },
    # 8) reaper (Tier 3 Reaper)
    {
        "id": "helm_reaper", "order": 90, "tier": 3,
        "name": "Mũ Trùm Tử Thần Hắc Liêm", "kind": "armor", "slot": "head", "armor_set": "reaper",
        "bonus_hp": 25, "defense": 6, "crit_bonus": 0.09, "dmg_bonus": 0.08,
        "glow": [1.00, 0.24, 0.44],
        "desc": "+25 HP, +6 DEF, +9% Crit, +8% DMG · Mũ Tử Thần (Trọn bộ: Hút máu +4 HP & Trảm Linh bùng nổ).",
    },
    {
        "id": "chest_reaper", "order": 91, "tier": 3,
        "name": "Áo Choàng Tử Thần Hắc Liêm", "kind": "armor", "slot": "body", "armor_set": "reaper",
        "bonus_hp": 40, "defense": 8, "dmg_bonus": 0.12, "lifesteal": 2,
        "glow": [1.00, 0.24, 0.44],
        "desc": "+40 HP, +8 DEF, +12% DMG, +2 Hút máu · Áo Tử Thần (Trọn bộ: Hút máu +4 HP & Trảm Linh bùng nổ).",
    },
    {
        "id": "greaves_reaper", "order": 92, "tier": 3,
        "name": "Ủng Hắc Hỏa Tử Thần", "kind": "armor", "slot": "legs", "armor_set": "reaper",
        "bonus_hp": 20, "defense": 5, "move_bonus": 0.14, "crit_bonus": 0.06,
        "glow": [1.00, 0.24, 0.44],
        "desc": "+20 HP, +5 DEF, +14% SPD, +6% Crit · Ủng Tử Thần (Trọn bộ: Gặt Hồn Ấn siêu tốc).",
    },
    # 9) chrono (Tier 4 Chronomancer)
    {
        "id": "helm_chrono", "order": 93, "tier": 4,
        "name": "Vương Miện Thời Không Tinh Sư", "kind": "armor", "slot": "head", "armor_set": "chrono",
        "bonus_hp": 30, "bonus_mana": 60, "defense": 7, "mana_discount": 0.10, "haste_bonus": 0.08,
        "glow": [0.40, 0.96, 1.00],
        "desc": "+30 HP, +60 MP, +7 DEF, -10% MP, +8% Haste · Mũ Thời Không (Trọn bộ: Tua Ngược & Giảm CD Lướt).",
    },
    {
        "id": "chest_chrono", "order": 94, "tier": 4,
        "name": "Chiến Bào Thời Không Tinh Sư", "kind": "armor", "slot": "body", "armor_set": "chrono",
        "bonus_hp": 50, "bonus_mana": 90, "defense": 10, "dmg_bonus": 0.14, "mana_discount": 0.12,
        "glow": [0.40, 0.96, 1.00],
        "desc": "+50 HP, +90 MP, +10 DEF, +14% DMG, -12% MP · Chiến bào Thời Không (Trọn bộ: +16 MP/s & Ngưng Đọng).",
    },
    {
        "id": "greaves_chrono", "order": 95, "tier": 4,
        "name": "Ủng Kỳ Điểm Thời Không", "kind": "armor", "slot": "legs", "armor_set": "chrono",
        "bonus_hp": 30, "bonus_mana": 50, "defense": 7, "move_bonus": 0.16, "haste_bonus": 0.10,
        "glow": [0.40, 0.96, 1.00],
        "desc": "+30 HP, +50 MP, +7 DEF, +16% SPD, +10% Haste · Ủng Thời Không (Trọn bộ: Tốc biến kỳ điểm).",
    },

    # --- 11 NEW ACCESSORIES (order 96..106) ---
    {
        "id": "acc_ranger_quiver", "order": 96, "tier": 3,
        "name": "Ống Tên Tinh Giới", "kind": "accessory", "slot": "accessory",
        "dmg_bonus": 0.16, "crit_bonus": 0.10, "move_bonus": 0.12,
        "glow": [0.32, 0.96, 0.62],
        "dropped_by": ["boss_e3_sky_galleon_tempest"],
        "desc": "Phụ kiện Xạ Thủ: +16% Sát thương, +10% Chí mạng & +12% Tốc độ di chuyển 3D!",
    },
    {
        "id": "acc_mage_emblem", "order": 97, "tier": 3,
        "name": "Ấn Pháp Sư Tinh Quang", "kind": "accessory", "slot": "accessory",
        "dmg_bonus": 0.20, "mana_discount": 0.18, "bonus_mana": 50,
        "glow": [0.34, 0.84, 1.00],
        "desc": "Phụ kiện Pháp Sư: +20% Sát thương, -18% Hao Mana & +50 MP tối đa!",
    },
    {
        "id": "acc_summoner_scroll", "order": 98, "tier": 3,
        "name": "Cuộn Thư Triệu Hồi Cổ", "kind": "accessory", "slot": "accessory",
        "dmg_bonus": 0.20, "summon_slots": 2, "mp_regen": 8.0,
        "glow": [0.64, 0.48, 1.00],
        "desc": "Phụ kiện Triệu Hồi: +20% Sát thương, +2 Ô Linh Thú & +8.0 MP/s hồi Mana!",
    },
    {
        "id": "acc_rogue_cloak", "order": 99, "tier": 3,
        "name": "Áo Choàng Bóng Đêm Ảnh Vũ", "kind": "accessory", "slot": "accessory",
        "crit_bonus": 0.15, "dash_cdr": 0.25, "move_bonus": 0.14,
        "glow": [0.85, 0.36, 1.00],
        "dropped_by": ["boss_e2_bloodmoon_jester"],
        "desc": "Phụ kiện Sát Thủ: +15% Chí mạng, -25% Hồi chiêu Lướt [Shift] & +14% Tốc chạy!",
    },
    {
        "id": "acc_paladin_aegis", "order": 100, "tier": 3,
        "name": "Thánh Khiên Hộ Vệ Quang Minh", "kind": "accessory", "slot": "accessory",
        "defense": 6, "bonus_hp": 40, "thorns_pct": 0.35,
        "glow": [1.00, 0.84, 0.34],
        "dropped_by": ["boss_e4_mirage_sand_sphinx"],
        "desc": "Phụ kiện Thánh Kỵ Sĩ: +6 DEF, +40 HP & Phản lại 35% sát thương cận chiến vào Boss!",
    },
    {
        "id": "acc_bard_metronome", "order": 101, "tier": 3,
        "name": "Máy Nhịp Linh Âm Hoàng Kim", "kind": "accessory", "slot": "accessory",
        "dmg_bonus": 0.16, "haste_bonus": 0.15,
        "glow": [1.00, 0.48, 0.78],
        "dropped_by": ["boss_e5_seraphina_prism_empress"],
        "desc": "Phụ kiện Nhạc Sư: +16% Sát thương & +15% Tốc độ ra đòn Haste!",
    },
    {
        "id": "acc_alchemist_stone", "order": 102, "tier": 3,
        "name": "Đá Triết Gia Giả Kim", "kind": "accessory", "slot": "accessory",
        "dmg_bonus": 0.15, "potion_boost": 0.30, "hp_regen": 3.0,
        "glow": [0.54, 0.96, 0.28],
        "dropped_by": ["boss_e4_mirage_sand_sphinx"],
        "desc": "Phụ kiện Giả Kim: +15% Sát thương, +30% Hiệu lực Bình Thuốc & +3.0 HP/s hồi máu tự nhiên!",
    },
    {
        "id": "acc_reaper_lantern", "order": 103, "tier": 3,
        "name": "Đèn Lồng Đoạt Hồn U Minh", "kind": "accessory", "slot": "accessory",
        "dmg_bonus": 0.16, "crit_bonus": 0.08, "lifesteal": 3,
        "glow": [1.00, 0.24, 0.44],
        "dropped_by": ["boss_malakor"],
        "desc": "Phụ kiện Tử Thần: +16% Sát thương, +8% Chí mạng & Hút máu +3 HP mỗi đòn đánh trúng!",
    },
    {
        "id": "acc_chrono_pocketwatch", "order": 104, "tier": 3,
        "name": "Đồng Hồ Quả Quýt Thời Không", "kind": "accessory", "slot": "accessory",
        "dash_cdr": 0.20, "crit_bonus": 0.14, "move_bonus": 0.15,
        "glow": [0.40, 0.96, 1.00],
        "dropped_by": ["boss_e7_omega_chronos_prime"],
        "desc": "Phụ kiện Thời Không: -20% Hồi chiêu Lướt, +14% Chí mạng & +15% Tốc chạy!",
    },
    {
        "id": "acc_wings_starlight", "order": 105, "tier": 3,
        "name": "Cánh Ánh Sao (3D Wings)", "kind": "accessory", "slot": "accessory",
        "wing_tier": 1, "move_bonus": 0.18, "double_jump": 1,
        "glow": [0.52, 0.90, 1.00],
        "dropped_by": ["boss_s8_chrono_twins_castor_pollux", "boss_e5_seraphina_prism_empress"],
        "desc": "Phụ kiện Bay 3D (Tier 1): Bay lượn không trung, Nhảy Đôi & +18% Tốc chạy!",
    },
    {
        "id": "acc_wings_architect", "order": 106, "tier": 4,
        "name": "Cánh Kiến Tạo Vô Cực (Tier 2 Wings)", "kind": "accessory", "slot": "accessory",
        "wing_tier": 2, "move_bonus": 0.28, "dmg_bonus": 0.15, "double_jump": 1,
        "glow": [0.85, 0.48, 1.00],
        "dropped_by": ["boss_s12_aetherion_eternal_architect"],
        "desc": "Phụ kiện Bay 3D Tối Thượng (Tier 2): Bay siêu tốc vô hạn, +28% Tốc chạy & +15% Sát thương!",
    },

    # --- 8 CONSUMABLES & BOSS ESSENCES (order 107..114) ---
    {
        "id": "item_crystal_heart", "order": 107, "tier": 2,
        "name": "Trái Tim Pha Lê", "kind": "consumable",
        "perm_hp": 20,
        "glow": [1.00, 0.34, 0.56],
        "dropped_by": [
            "boss_s1_prism_slime_emperor", "boss_s2_astral_watcher_oculus", "boss_s3_warden_graveknight",
            "boss_s4_vespera_matriarch", "boss_s5_abyssal_wyrm_ouroboros", "boss_malakor",
            "boss_s7_magma_bastion_vulcan", "boss_e1_sakura_stag_kami",
        ],
        "desc": "Vật phẩm Vĩnh Viễn: Nhấp dùng tăng vĩnh viễn +20 Máu Tối Đa (tối đa 15 viên → 400 HP)!",
    },
    {
        "id": "item_worldtree_fruit", "order": 108, "tier": 4,
        "name": "Quả Thần Mộc Thế Giới", "kind": "consumable",
        "perm_fruit_hp": 10,
        "glow": [0.58, 1.00, 0.42],
        "dropped_by": [
            "boss_s9_verdant_behemoth_sylvanus", "boss_s10_leviathan_tidemaster",
            "boss_s11_eclipse_archbishop_solaris", "boss_s12_aetherion_eternal_architect",
            "boss_e6_pumpkin_dreadlord_samhain", "boss_e7_omega_chronos_prime",
        ],
        "desc": "Vật phẩm Hardmode Vĩnh Viễn: Nhấp dùng tăng vĩnh viễn +10 Máu Tối Đa (tối đa 20 quả → 600 HP)!",
    },
    {
        "id": "item_elixir_fury", "order": 109, "tier": 2,
        "name": "Thuốc Cuồng Nộ", "kind": "consumable",
        "buff_id": "fury",
        "glow": [1.00, 0.42, 0.28],
        "dropped_by": ["boss_s10_leviathan_tidemaster", "boss_e4_mirage_sand_sphinx"],
        "desc": "Thuốc Buff Giả Kim: Tăng +15% Sát thương & +10% Chí mạng trong 90 giây!",
    },
    {
        "id": "item_elixir_ironskin", "order": 110, "tier": 2,
        "name": "Thuốc Da Sắt", "kind": "consumable",
        "buff_id": "ironskin",
        "glow": [0.78, 0.86, 1.00],
        "dropped_by": ["boss_s7_magma_bastion_vulcan"],
        "desc": "Thuốc Buff Giả Kim: Tăng +8 Giáp (DEF) trong 120 giây để trụ trước Boss!",
    },
    {
        "id": "item_essence_nature", "order": 111, "tier": 2,
        "name": "Tinh Hoa Thiên Nhiên", "kind": "material",
        "glow": [0.38, 0.96, 0.56],
        "dropped_by": [
            "boss_s1_prism_slime_emperor", "boss_s4_vespera_matriarch",
            "boss_s9_verdant_behemoth_sylvanus", "boss_e1_sakura_stag_kami",
        ],
        "desc": "Tinh hoa Boss rừng sâu — Nguyên liệu chế vũ khí Cung, Nhạc Cụ, Giả Kim & Triệu Hồi.",
    },
    {
        "id": "item_gear_chrono", "order": 112, "tier": 3,
        "name": "Bánh Răng Thời Không", "kind": "material",
        "glow": [0.40, 0.92, 1.00],
        "dropped_by": [
            "boss_s2_astral_watcher_oculus", "boss_s5_abyssal_wyrm_ouroboros",
            "boss_s8_chrono_twins_castor_pollux", "boss_s12_aetherion_eternal_architect",
            "boss_e3_sky_galleon_tempest", "boss_e7_omega_chronos_prime",
        ],
        "desc": "Tinh hoa Boss cơ giới thời gian — Nguyên liệu chế Nỏ Dây Cót, Quyền Trượng Thời Không & Cánh Vô Cực.",
    },
    {
        "id": "item_soul_ectoplasm", "order": 113, "tier": 3,
        "name": "Linh Hồn U Minh", "kind": "material",
        "glow": [0.84, 0.42, 1.00],
        "dropped_by": [
            "boss_s3_warden_graveknight", "boss_malakor", "boss_s10_leviathan_tidemaster",
            "boss_e2_bloodmoon_jester", "boss_e6_pumpkin_dreadlord_samhain",
        ],
        "desc": "Tinh hoa linh hồn hầm mộ — Nguyên liệu chế Lưỡi Hái Tử Thần, Đồ Sát Thủ & Cánh Ánh Sao.",
    },
    {
        "id": "item_shard_solar", "order": 114, "tier": 4,
        "name": "Tinh Mảnh Nhật Quang", "kind": "material",
        "glow": [1.00, 0.78, 0.30],
        "dropped_by": [
            "boss_s7_magma_bastion_vulcan", "boss_s11_eclipse_archbishop_solaris",
            "boss_s12_aetherion_eternal_architect", "boss_e4_mirage_sand_sphinx",
            "boss_e5_seraphina_prism_empress",
        ],
        "desc": "Tinh mảnh mặt trời tối thượng — Nguyên liệu rèn Thiên Kiếm Aetherfall, Giáp Nhật Quang & Thánh Thương!",
    },
]


# ==============================================================================
# 2. 62 NEW CRAFTING RECIPES (order 32..93)
# ==============================================================================
NEW_RECIPES: list[dict[str, Any]] = [
    # 20 Weapon Recipes (order 32..51)
    {"order": 32, "result": "bow_sakura_wind", "count": 1, "station": "station_workbench", "ing": {"item_wood": 6, "item_bar_copper": 3, "item_essence_nature": 2}},
    {"order": 33, "result": "crossbow_clockwork", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 5, "item_gear_chrono": 4, "item_lens": 2}},
    {"order": 34, "result": "gun_supernova", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 6, "item_shard_solar": 4, "item_core_crimson": 1}},
    {"order": 35, "result": "tome_verdant_spore", "count": 1, "station": "station_workbench", "ing": {"item_crystal_aether": 4, "item_essence_nature": 4, "item_gel": 4}},
    {"order": 36, "result": "staff_eclipse_prism", "count": 1, "station": "station_workbench", "ing": {"staff_starlight": 1, "item_shard_solar": 4, "item_bar_aether": 5}},
    {"order": 37, "result": "staff_vespera_bee", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 4, "item_essence_nature": 4, "item_crystal_aether": 2}},
    {"order": 38, "result": "whip_soul_vine", "count": 1, "station": "station_workbench", "ing": {"item_essence_nature": 5, "item_soul_ectoplasm": 4, "item_bar_aether": 3}},
    {"order": 39, "result": "dagger_shadow_kunai", "count": 1, "station": "station_workbench", "ing": {"item_bar_copper": 4, "item_lens": 2, "item_gel": 3}},
    {"order": 40, "result": "chakram_blood_jester", "count": 1, "station": "station_workbench", "ing": {"item_ore_crimson": 4, "item_soul_ectoplasm": 3, "item_bar_aether": 4}},
    {"order": 41, "result": "hammer_sun_paladin", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 6, "item_shard_solar": 2, "item_crystal_aether": 2}},
    {"order": 42, "result": "lance_aegis_radiant", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 6, "item_shard_solar": 4, "item_core_crimson": 1}},
    {"order": 43, "result": "lute_sakura_chime", "count": 1, "station": "station_workbench", "ing": {"item_wood": 6, "item_essence_nature": 3, "item_crystal_aether": 1}},
    {"order": 44, "result": "harp_celestial_symphony", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 5, "item_shard_solar": 4, "item_essence_nature": 4}},
    {"order": 45, "result": "flask_volatile_acid", "count": 1, "station": "station_workbench", "ing": {"item_gel": 6, "item_essence_nature": 3, "item_bar_iron": 2}},
    {"order": 46, "result": "launcher_hellfire_alembic", "count": 1, "station": "station_workbench", "ing": {"item_ore_crimson": 6, "item_shard_solar": 4, "item_bar_aether": 4}},
    {"order": 47, "result": "scythe_crypt_warden", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 5, "item_soul_ectoplasm": 3, "item_lens": 3}},
    {"order": 48, "result": "scythe_samhain_harvester", "count": 1, "station": "station_workbench", "ing": {"scythe_crypt_warden": 1, "item_soul_ectoplasm": 5, "item_core_crimson": 2}},
    {"order": 49, "result": "orb_chrono_pendulum", "count": 1, "station": "station_workbench", "ing": {"item_crystal_aether": 5, "item_gear_chrono": 4, "item_bar_iron": 4}},
    {"order": 50, "result": "scepter_omega_singularity", "count": 1, "station": "station_workbench", "ing": {"orb_chrono_pendulum": 1, "item_gear_chrono": 6, "item_core_crimson": 2}},
    {"order": 51, "result": "sword_zenith_aetherfall", "count": 1, "station": "station_workbench", "ing": {"sword_explorer": 1, "sword_rune": 1, "sword_bloodmoon": 1, "item_shard_solar": 6, "item_core_crimson": 3}},
    # 27 Armor Recipes (order 52..78)
    {"order": 52, "result": "helm_solar_vanguard", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 4, "item_shard_solar": 3, "item_core_crimson": 1}},
    {"order": 53, "result": "chest_solar_vanguard", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 6, "item_shard_solar": 4, "item_core_crimson": 1}},
    {"order": 54, "result": "greaves_solar_vanguard", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 5, "item_shard_solar": 3, "item_core_crimson": 1}},
    {"order": 55, "result": "helm_ranger", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 4, "item_essence_nature": 2, "item_gear_chrono": 1}},
    {"order": 56, "result": "chest_ranger", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 6, "item_essence_nature": 3, "item_gear_chrono": 2}},
    {"order": 57, "result": "greaves_ranger", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 5, "item_essence_nature": 2, "item_gear_chrono": 1}},
    {"order": 58, "result": "helm_summoner", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 3, "item_essence_nature": 3, "item_soul_ectoplasm": 2}},
    {"order": 59, "result": "chest_summoner", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 5, "item_essence_nature": 4, "item_soul_ectoplasm": 3}},
    {"order": 60, "result": "greaves_summoner", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 4, "item_essence_nature": 3, "item_soul_ectoplasm": 2}},
    {"order": 61, "result": "helm_rogue", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 4, "item_soul_ectoplasm": 2, "item_ore_crimson": 2}},
    {"order": 62, "result": "chest_rogue", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 6, "item_soul_ectoplasm": 3, "item_ore_crimson": 3}},
    {"order": 63, "result": "greaves_rogue", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 5, "item_soul_ectoplasm": 2, "item_ore_crimson": 2}},
    {"order": 64, "result": "helm_paladin", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 4, "item_shard_solar": 2, "item_bar_iron": 3}},
    {"order": 65, "result": "chest_paladin", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 6, "item_shard_solar": 3, "item_bar_iron": 4}},
    {"order": 66, "result": "greaves_paladin", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 5, "item_shard_solar": 2, "item_bar_iron": 3}},
    {"order": 67, "result": "helm_bard", "count": 1, "station": "station_workbench", "ing": {"item_bar_copper": 4, "item_essence_nature": 2, "item_crystal_aether": 2}},
    {"order": 68, "result": "chest_bard", "count": 1, "station": "station_workbench", "ing": {"item_bar_copper": 6, "item_essence_nature": 3, "item_crystal_aether": 3}},
    {"order": 69, "result": "greaves_bard", "count": 1, "station": "station_workbench", "ing": {"item_bar_copper": 5, "item_essence_nature": 2, "item_crystal_aether": 2}},
    {"order": 70, "result": "helm_alchemist", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 4, "item_essence_nature": 2, "item_gel": 4}},
    {"order": 71, "result": "chest_alchemist", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 6, "item_essence_nature": 3, "item_gel": 6}},
    {"order": 72, "result": "greaves_alchemist", "count": 1, "station": "station_workbench", "ing": {"item_bar_iron": 5, "item_essence_nature": 2, "item_gel": 4}},
    {"order": 73, "result": "helm_reaper", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 4, "item_soul_ectoplasm": 3, "item_ore_crimson": 2}},
    {"order": 74, "result": "chest_reaper", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 6, "item_soul_ectoplasm": 4, "item_ore_crimson": 3}},
    {"order": 75, "result": "greaves_reaper", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 5, "item_soul_ectoplasm": 3, "item_ore_crimson": 2}},
    {"order": 76, "result": "helm_chrono", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 4, "item_gear_chrono": 3, "item_shard_solar": 2}},
    {"order": 77, "result": "chest_chrono", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 6, "item_gear_chrono": 4, "item_shard_solar": 3}},
    {"order": 78, "result": "greaves_chrono", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 5, "item_gear_chrono": 3, "item_shard_solar": 2}},
    # 11 Accessory Recipes (order 79..89)
    {"order": 79, "result": "acc_ranger_quiver", "count": 1, "station": "station_workbench", "ing": {"item_essence_nature": 3, "item_bar_iron": 4, "item_lens": 2}},
    {"order": 80, "result": "acc_mage_emblem", "count": 1, "station": "station_workbench", "ing": {"item_crystal_aether": 4, "item_bar_aether": 3, "item_potion_mana": 2}},
    {"order": 81, "result": "acc_summoner_scroll", "count": 1, "station": "station_workbench", "ing": {"item_essence_nature": 4, "item_soul_ectoplasm": 3, "item_crystal_aether": 3}},
    {"order": 82, "result": "acc_rogue_cloak", "count": 1, "station": "station_workbench", "ing": {"item_soul_ectoplasm": 4, "item_lens": 3, "item_ore_crimson": 2}},
    {"order": 83, "result": "acc_paladin_aegis", "count": 1, "station": "station_workbench", "ing": {"item_bar_aether": 4, "item_shard_solar": 2, "item_bar_iron": 4}},
    {"order": 84, "result": "acc_bard_metronome", "count": 1, "station": "station_workbench", "ing": {"item_gear_chrono": 3, "item_essence_nature": 3, "item_bar_copper": 4}},
    {"order": 85, "result": "acc_alchemist_stone", "count": 1, "station": "station_workbench", "ing": {"item_essence_nature": 4, "item_potion_heal": 3, "item_crystal_aether": 3}},
    {"order": 86, "result": "acc_reaper_lantern", "count": 1, "station": "station_workbench", "ing": {"item_soul_ectoplasm": 4, "item_core_crimson": 1, "item_torch": 4}},
    {"order": 87, "result": "acc_chrono_pocketwatch", "count": 1, "station": "station_workbench", "ing": {"item_gear_chrono": 5, "item_crystal_aether": 3, "item_bar_aether": 2}},
    {"order": 88, "result": "acc_wings_starlight", "count": 1, "station": "station_workbench", "ing": {"item_crystal_aether": 6, "item_essence_nature": 4, "item_soul_ectoplasm": 3}},
    {"order": 89, "result": "acc_wings_architect", "count": 1, "station": "station_workbench", "ing": {"acc_wings_starlight": 1, "item_shard_solar": 6, "item_gear_chrono": 4, "item_core_crimson": 2}},
    # 4 Consumable Recipes (order 90..93)
    {"order": 90, "result": "item_elixir_fury", "count": 2, "station": "station_workbench", "ing": {"item_potion_heal": 1, "item_ore_crimson": 2, "item_essence_nature": 1}},
    {"order": 91, "result": "item_elixir_ironskin", "count": 2, "station": "station_workbench", "ing": {"item_potion_heal": 1, "item_bar_iron": 2, "item_gel": 3}},
    {"order": 92, "result": "item_crystal_heart", "count": 1, "station": "station_workbench", "ing": {"item_crystal_aether": 4, "item_potion_heal": 3, "item_core_crimson": 1}},
    {"order": 93, "result": "item_worldtree_fruit", "count": 1, "station": "station_workbench", "ing": {"item_essence_nature": 5, "item_shard_solar": 2, "item_crystal_aether": 4}},
]


def _load_existing_item_names() -> dict[str, str]:
    names: dict[str, str] = {}
    for md in (VAULT_DIR / "02-Items").rglob("*.md"):
        fm, _ = _parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
        nid = str(fm.get("id") or md.stem)
        names[nid] = str(fm.get("name") or nid)
    for spec in NEW_ITEMS:
        names[spec["id"]] = str(spec["name"])
    return names


def _build_recipe_reverse_maps() -> tuple[dict[str, str], dict[str, list[str]]]:
    by_result: dict[str, str] = {}
    used_in: dict[str, list[str]] = {}
    # Include existing recipes on disk (orders < 32) plus NEW_RECIPES
    for md in sorted((VAULT_DIR / "03-Recipes").glob("*.md")):
        fm, _ = _parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
        rid = str(fm.get("id") or md.stem)
        res = str(fm.get("result") or "")
        if res:
            by_result[res] = rid
        for ik in (fm.get("ing") or {}).keys():
            used_in.setdefault(str(ik), [])
            if rid not in used_in[str(ik)]:
                used_in[str(ik)].append(rid)
    for rec in NEW_RECIPES:
        rid = f"recipe_{rec['result']}"
        by_result[rec["result"]] = rid
        for ik in rec["ing"].keys():
            used_in.setdefault(ik, [])
            if rid not in used_in[ik]:
                used_in[ik].append(rid)
    return by_result, used_in


def write_new_items(by_result: dict[str, str], used_in: dict[str, list[str]]) -> int:
    armor_sets: dict[str, list[str]] = {}
    for spec in NEW_ITEMS:
        if spec.get("kind") == "armor" and spec.get("armor_set"):
            armor_sets.setdefault(str(spec["armor_set"]), []).append(spec["id"])

    count = 0
    for spec in NEW_ITEMS:
        iid = spec["id"]
        kind = str(spec["kind"])
        sub = ITEM_SUBFOLDER_BY_KIND.get(kind, "02-Items/Materials")
        tag = ITEM_TAG_BY_KIND.get(kind, "item/material")
        tags = ["item", tag]
        if spec.get("weapon_class"):
            tags.append(f"class/{spec['weapon_class']}")

        fm: dict[str, Any] = {
            "id": iid,
            "entity_type": "item",
            "order": int(spec["order"]),
            "tier": int(spec["tier"]),
            "tags": tags,
            "name": spec["name"],
            "kind": kind,
        }
        ordered_stats = [
            "weapon_class", "damage", "range", "proj_speed", "knockback", "cooldown",
            "mana_cost", "max_summons", "slot", "armor_set",
            "bonus_hp", "bonus_mana", "defense", "move_bonus", "dmg_bonus", "crit_bonus",
            "mana_discount", "double_jump", "dash_cdr", "dash_bash", "auto_mana",
            "summon_slots", "mp_regen", "hp_regen", "haste_bonus", "thorns_pct",
            "potion_boost", "lifesteal", "wing_tier", "perm_hp", "perm_fruit_hp", "buff_id",
        ]
        for k in ordered_stats:
            if k in spec:
                fm[k] = spec[k]
        fm["icon"] = f"res://assets/items/{iid}.png"
        if "glow" in spec:
            fm["glow"] = spec["glow"]
        fm["desc"] = spec["desc"]
        if spec.get("uses_vfx"):
            fm["uses_vfx"] = spec["uses_vfx"]
        if spec.get("dropped_by"):
            fm["dropped_by"] = spec["dropped_by"]
        fm["code_refs"] = [
            "scripts/core/game_data.gd",
            "scripts/core/class_registry.gd",
            "scripts/entities/player_2d3d.gd",
            "scripts/main_game.gd",
        ]
        if kind == "consumable" or spec.get("dropped_by"):
            fm["code_refs"].append("scripts/core/campaign_roster.gd")

        crafted_str = f"[[{by_result[iid]}]]" if iid in by_result else "_Không chế tạo (rớt từ Boss / mua tại Bobo)_"
        used_str = ", ".join(f"[[{r}]]" for r in sorted(used_in.get(iid, []))) or "_Trang bị / Tiêu hao trực tiếp_"
        drop_str = ", ".join(f"[[{b}]]" for b in spec.get("dropped_by", [])) or "_Chế tạo tại [[station_workbench]]_"
        vfx_str = ", ".join(f"[[{v}]]" for v in spec.get("uses_vfx", [])) or "_Không kích hoạt VFX đạn_"

        extra_lines: list[str] = []
        if kind == "armor" and spec.get("armor_set"):
            set_links = " · ".join(f"[[{pid}]]" for pid in armor_sets.get(str(spec["armor_set"]), []))
            extra_lines.append(f"- Thuộc trọn bộ giáp (`{spec['armor_set']}`): {set_links}")
        if spec.get("class_note"):
            extra_lines.append(f"- Thuộc Hệ Chiến Đấu: `{spec['class_note']}` ([[sys_classes_leveling_and_accessories]])")
        extra_block = ("\n" + "\n".join(extra_lines)) if extra_lines else ""

        sys_link = "[[sys_armor_and_equipment]]" if kind in ("armor", "accessory") else "[[sys_classes_leveling_and_accessories]]"
        body = (
            f"# {spec['name']} (`{iid}`)\n\n"
            f"> {spec['desc']}\n\n"
            f"## Liên kết đồ thị (Knowledge Graph)\n"
            f"- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · {sys_link} · [[sys_crafting_and_inventory]]\n"
            f"- Công thức tạo ra: {crafted_str}\n"
            f"- Dùng làm nguyên liệu cho: {used_str}\n"
            f"- Nguồn thu thập / Rớt từ: {drop_str}\n"
            f"- Hiệu ứng 2D3D VFX: {vfx_str}"
            f"{extra_block}\n"
        )
        _write_file(VAULT_DIR / sub / f"{iid}.md", _dump_note(fm, body))
        count += 1
    return count


def write_new_recipes(item_names: dict[str, str]) -> int:
    count = 0
    for rec in NEW_RECIPES:
        res_id = rec["result"]
        rid = f"recipe_{res_id}"
        res_name = item_names.get(res_id, res_id)
        fm: dict[str, Any] = {
            "id": rid,
            "entity_type": "recipe",
            "order": int(rec["order"]),
            "result": res_id,
            "count": int(rec["count"]),
            "station": rec["station"],
            "ing": rec["ing"],
            "tags": ["recipe"],
            "code_refs": ["scripts/core/game_data.gd", "scripts/ui/game_hud.gd"],
        }
        ing_bullets = "\n".join(
            f"- [[{ik}]] × {iv} ({item_names.get(ik, ik)})"
            for ik, iv in rec["ing"].items()
        )
        body = (
            f"# Công thức: {res_name} (`{rid}`)\n\n"
            f"- **Thành phẩm**: [[{res_id}]] × {rec['count']}\n"
            f"- **Trạm yêu cầu**: [[{rec['station']}]]\n"
            f"- **Hệ thống**: [[sys_crafting_and_inventory]] · [[sys_classes_leveling_and_accessories]] · [[00-MOC-Gameplay-Graph]]\n\n"
            f"## Nguyên liệu\n{ing_bullets}\n"
        )
        _write_file(VAULT_DIR / "03-Recipes" / f"{rid}.md", _dump_note(fm, body))
        count += 1
    return count


def update_existing_weapons() -> None:
    specs = [
        (
            "sword_explorer.md",
            "melee",
            "[[recipe_sword_zenith_aetherfall]]",
            "_Khởi đầu (Tặng sẵn Ô #1 Hotbar)_",
        ),
        (
            "sword_rune.md",
            "melee",
            "[[recipe_sword_zenith_aetherfall]]",
            "[[boss_s3_warden_graveknight]]",
        ),
        (
            "sword_bloodmoon.md",
            "melee",
            "[[recipe_sword_zenith_aetherfall]]",
            "[[boss_malakor]], [[boss_s12_aetherion_eternal_architect]], [[boss_e5_seraphina_prism_empress]], [[boss_e6_pumpkin_dreadlord_samhain]], [[boss_e7_omega_chronos_prime]]",
        ),
        (
            "staff_starlight.md",
            "mage",
            "[[recipe_staff_eclipse_prism]]",
            "[[boss_s9_verdant_behemoth_sylvanus]], [[boss_s11_eclipse_archbishop_solaris]], [[boss_s12_aetherion_eternal_architect]], [[boss_e5_seraphina_prism_empress]]",
        ),
    ]
    for fname, wclass, used_in_s, drop_s in specs:
        path = VAULT_DIR / "02-Items" / "Weapons" / fname
        fm, _ = _parse_frontmatter(path.read_text(encoding="utf-8"))
        fm["weapon_class"] = wclass
        tags = list(fm.get("tags", ["item", "item/weapon"]))
        if f"class/{wclass}" not in tags:
            tags.append(f"class/{wclass}")
        fm["tags"] = tags
        refs = list(fm.get("code_refs", []))
        if "scripts/core/class_registry.gd" not in refs:
            refs.append("scripts/core/class_registry.gd")
        fm["code_refs"] = refs

        iid = str(fm["id"])
        crafted_str = f"[[recipe_{iid}]]" if (VAULT_DIR / "03-Recipes" / f"recipe_{iid}.md").exists() else "_Không chế tạo (khởi đầu / rớt đồ)_"
        vfx_str = ", ".join(f"[[{v}]]" for v in fm.get("uses_vfx", [])) or "_Không kích hoạt VFX_"
        body = (
            f"# {fm['name']} (`{iid}`)\n\n"
            f"> {fm.get('desc', '')}\n\n"
            f"## Liên kết đồ thị (Knowledge Graph)\n"
            f"- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_classes_leveling_and_accessories]] · [[sys_crafting_and_inventory]]\n"
            f"- Hệ chiến đấu (`weapon_class`): `{wclass}`\n"
            f"- Công thức tạo ra: {crafted_str}\n"
            f"- Dùng làm nguyên liệu cho: {used_in_s}\n"
            f"- Nguồn thu thập / Rớt từ: {drop_s}\n"
            f"- Hiệu ứng 2D3D VFX: {vfx_str}\n"
        )
        _write_file(path, _dump_note(fm, body))


def update_system_notes_and_moc() -> None:
    # 1. sys_classes_leveling_and_accessories.md
    fm1 = {
        "id": "sys_classes_leveling_and_accessories",
        "entity_type": "system",
        "name": "Hệ Thống 10 Class Chiến Đấu, Cấp Tinh Hồn 1–100 & Lộ Trình Trang Bị",
        "status": "implemented",
        "tags": ["system", "campaign", "system/classes"],
        "code_refs": [
            "scripts/core/class_registry.gd",
            "scripts/core/game_data.gd",
            "scripts/entities/player_2d3d.gd",
            "scripts/main_game.gd",
        ],
    }
    body1 = (
        "# Hệ Thống 10 Class Chiến Đấu, Cấp Tinh Hồn 1–100 & Lộ Trình Trang Bị (`sys_classes_leveling_and_accessories`)\n\n"
        "> Tự do chuyển đổi linh hoạt giữa **10 Hệ Chiến Đấu (4 Hệ Chính + 6 Hệ Mở Rộng)** dựa theo vũ khí đang cầm hoặc trọn bộ giáp đang mặc (`ClassRegistry.detect_active_class`), kết hợp Cấp Tinh Hồn **Lv 1 → 100**, nâng trần Máu `100 → 400 → 600 HP` và **Tẩy Phụ Trội Pity 9 lần** tại [[npc_torin_blacksmith]]!\n\n"
        "## 1. Bảng 10 Hệ Chiến Đấu (`ClassRegistry.CLASS_ORDER`)\n"
        "| # | ID | Tên Hệ | Phân Loại | Vũ Khí Tiêu Biểu | Ấn Tộc / Giáp |\n"
        "| --- | --- | --- | --- | --- | --- |\n"
        "| 1 | `melee` | **Chiến Binh Cận Chiến** | Hệ Chính | [[sword_explorer]] → [[sword_rune]] → [[sword_bloodmoon]] → [[sword_zenith_aetherfall]] | [[acc_warrior_emblem]] · `vanguard`, `solar_vanguard` |\n"
        "| 2 | `ranger` | **Xạ Thủ Tinh Giới** | Hệ Chính | [[bow_sakura_wind]] → [[crossbow_clockwork]] → [[gun_supernova]] | [[acc_ranger_quiver]] · `ranger` |\n"
        "| 3 | `mage` | **Pháp Sư Tinh Quang** | Hệ Chính | [[staff_starlight]] → [[tome_verdant_spore]] → [[staff_eclipse_prism]] | [[acc_mage_emblem]] · `aether` |\n"
        "| 4 | `summoner` | **Triệu Hồi Sư Linh Thú** | Hệ Chính | [[staff_vespera_bee]] → [[whip_soul_vine]] → [[summon_terraprisma]] | [[acc_summoner_scroll]] · `summoner` |\n"
        "| 5 | `rogue` | **Sát Thủ Ảnh Vũ** | Hệ Mở Rộng | [[dagger_shadow_kunai]] → [[chakram_blood_jester]] | [[acc_rogue_cloak]] · `rogue` |\n"
        "| 6 | `paladin` | **Thánh Kỵ Sĩ Quang Khiên** | Hệ Mở Rộng | [[hammer_sun_paladin]] → [[lance_aegis_radiant]] | [[acc_paladin_aegis]] · `paladin` |\n"
        "| 7 | `bard` | **Nhạc Sư Linh Âm** | Hệ Mở Rộng | [[lute_sakura_chime]] → [[harp_celestial_symphony]] | [[acc_bard_metronome]] · `bard` |\n"
        "| 8 | `alchemist` | **Giả Kim Thuật Sư** | Hệ Mở Rộng | [[flask_volatile_acid]] → [[launcher_hellfire_alembic]] | [[acc_alchemist_stone]] · `alchemist` |\n"
        "| 9 | `reaper` | **Tử Thần Hắc Liêm** | Hệ Mở Rộng | [[scythe_crypt_warden]] → [[scythe_samhain_harvester]] | [[acc_reaper_lantern]] · `reaper` |\n"
        "| 10 | `chronomancer` | **Thời Không Tinh Sư** | Hệ Mở Rộng | [[orb_chrono_pendulum]] → [[scepter_omega_singularity]] | [[acc_chrono_pocketwatch]] · `chrono` |\n\n"
        "## 2. Cấp Tinh Hồn (Lv 1 → 100) & Tăng Trần Máu Vĩnh Viễn\n"
        "- **Cấp Tinh Hồn (`xp_for_level`)**: Cày XP từ quái & 19 Boss trong 12 Cổng Hầm Ngục (`Lv 1 → 100`).\n"
        "- **Trần Máu Tối Đa (`100 → 400 → 600 HP`)**:\n"
        "  - Khởi đầu: `100 HP`.\n"
        "  - [[item_crystal_heart]]: `+20 HP` vĩnh viễn mỗi viên (tối đa 15 viên → `400 HP`).\n"
        "  - [[item_worldtree_fruit]]: `+10 HP` vĩnh viễn mỗi quả trong Hardmode (tối đa 20 quả → `600 HP`).\n"
        "- **Thuốc Buff Giả Kim**: [[item_elixir_fury]] & [[item_elixir_ironskin]] (cộng hưởng mạnh với set `alchemist` & [[acc_alchemist_stone]]).\n"
        "- **Cánh 3D (3D Wings)**: [[acc_wings_starlight]] (Tier 1) → [[acc_wings_architect]] (Tier 2).\n"
        "- **Tẩy Phụ Trội Pity (`REFORGE_PREFIXES`)**: 10 phẩm chất từ *Thường* tới *Thần Thoại Aetherfall* — lần thứ 9 chắc chắn bảo hiểm tối đa!\n\n"
        "- Liên kết: [[03-Campaign-Master-Scenario]] · [[sys_armor_and_equipment]] · [[sys_combat_and_physics]] · [[npc_torin_blacksmith]] · [[00-MOC-Gameplay-Graph]]\n"
    )
    _write_file(VAULT_DIR / "07-Systems" / "sys_classes_leveling_and_accessories.md", _dump_note(fm1, body1))

    # 2. sys_armor_and_equipment.md
    fm2 = {
        "id": "sys_armor_and_equipment",
        "entity_type": "system",
        "name": "Hệ Thống 12 Bộ Giáp 3 Món, Set Bonus & 16 Phụ Kiện (7-Slot Equipment)",
        "status": "implemented",
        "tags": ["system", "system/equipment"],
        "code_refs": [
            "scripts/core/game_data.gd",
            "scripts/core/class_registry.gd",
            "scripts/entities/player_2d3d.gd",
            "scripts/ui/game_hud.gd",
            "scripts/main_game.gd",
        ],
    }
    body2 = (
        "# Hệ Thống 12 Bộ Giáp 3 Món, Set Bonus & 16 Phụ Kiện (`sys_armor_and_equipment`)\n\n"
        "## 1. Cấu trúc 7 Ô Trang Bị (`Player2D3D.equipment`)\n"
        "- **3 Ô Giáp Chính**: `head`, `body`, `legs` — mặc đủ 3 món cùng `armor_set` kích hoạt **Set Bonus** đặc trưng theo Class.\n"
        "- **3 Ô Phụ Kiện**: `acc_0`, `acc_1`, `acc_2` — chống trùng mã vật phẩm.\n"
        "- **1 Ô Ngoại Hình / Bùa Hóa Thân**: `vanity` — gắn [[skin_unicorn]], [[skin_purin]], [[skin_chiikawa]], [[skin_hachiware]], [[skin_usagi]], [[skin_courage_eggplant]].\n\n"
        "## 2. Toàn Bộ 12 Bộ Giáp Hoàn Chỉnh (36 Món)\n"
        "1. **Bộ Đồng Thám Hiểm (`copper`)**: [[helm_copper]] + [[chest_copper]] + [[greaves_copper]] (+2 DEF & +20% Sức đào Cúp).\n"
        "2. **Bộ Long Huyết Hộ Vệ (`vanguard`)**: [[helm_vanguard]] + [[armor_vanguard]] + [[greaves_vanguard]] (+15% DMG & Hút máu cận chiến +3 HP, hóa [[hero_vanguard]]).\n"
        "3. **Bộ Tinh Thể Aether (`aether`)**: [[helm_aether]] + [[chest_aether]] + [[greaves_aether]] (+22% DMG, +12 MP/s, -20% Hao Mana).\n"
        "4. **Bộ Nhật Quang Chiến Thần (`solar_vanguard` · Melee T4)**: [[helm_solar_vanguard]] + [[chest_solar_vanguard]] + [[greaves_solar_vanguard]].\n"
        "5. **Bộ Xạ Thủ Tinh Giới (`ranger` · Ranger T3)**: [[helm_ranger]] + [[chest_ranger]] + [[greaves_ranger]].\n"
        "6. **Bộ Triệu Hồi Linh Thú (`summoner` · Summoner T3)**: [[helm_summoner]] + [[chest_summoner]] + [[greaves_summoner]].\n"
        "7. **Bộ Ảnh Vũ Sát Thủ (`rogue` · Rogue T3)**: [[helm_rogue]] + [[chest_rogue]] + [[greaves_rogue]].\n"
        "8. **Bộ Thánh Kỵ Sĩ Quang Khiên (`paladin` · Paladin T3)**: [[helm_paladin]] + [[chest_paladin]] + [[greaves_paladin]].\n"
        "9. **Bộ Nhạc Sư Linh Âm (`bard` · Bard T3)**: [[helm_bard]] + [[chest_bard]] + [[greaves_bard]].\n"
        "10. **Bộ Giả Kim Bào Tử (`alchemist` · Alchemist T3)**: [[helm_alchemist]] + [[chest_alchemist]] + [[greaves_alchemist]].\n"
        "11. **Bộ Tử Thần Hắc Liêm (`reaper` · Reaper T3)**: [[helm_reaper]] + [[chest_reaper]] + [[greaves_reaper]].\n"
        "12. **Bộ Thời Không Tinh Sư (`chrono` · Chronomancer T4)**: [[helm_chrono]] + [[chest_chrono]] + [[greaves_chrono]].\n\n"
        "## 3. Toàn Bộ 16 Phụ Kiện Hành Động Độc Bản\n"
        "- **Cơ bản & Cơ động (5)**: [[acc_hermes_boots]] · [[acc_cloud_bottle]] · [[acc_dash_shield]] · [[acc_mana_flower]] · [[acc_warrior_emblem]].\n"
        "- **Ấn 9 Hệ Mới (9)**: [[acc_ranger_quiver]] · [[acc_mage_emblem]] · [[acc_summoner_scroll]] · [[acc_rogue_cloak]] · [[acc_paladin_aegis]] · [[acc_bard_metronome]] · [[acc_alchemist_stone]] · [[acc_reaper_lantern]] · [[acc_chrono_pocketwatch]].\n"
        "- **Cánh Bay 3D (2)**: [[acc_wings_starlight]] (Tier 1) · [[acc_wings_architect]] (Tier 2).\n\n"
        "## Liên kết đồ thị\n"
        "- Bản đồ tổng: [[00-MOC-Gameplay-Graph]] · [[sys_classes_leveling_and_accessories]] · [[sys_crafting_and_inventory]] · [[sys_combat_and_physics]]\n"
    )
    _write_file(VAULT_DIR / "07-Systems" / "sys_armor_and_equipment.md", _dump_note(fm2, body2))

    # 3. sys_dungeon_portals_and_progress.md
    fm3 = {
        "id": "sys_dungeon_portals_and_progress",
        "entity_type": "system",
        "name": "Hệ Thống 12 Cổng Hầm Ngục, Thanh Đồng Điệu (0–100%) & Phong Ấn Boss",
        "status": "implemented",
        "tags": ["system", "campaign"],
        "code_refs": [
            "scripts/core/class_registry.gd",
            "scripts/core/campaign_roster.gd",
            "scripts/main_game.gd",
        ],
    }
    body3 = (
        "# Hệ Thống 12 Cổng Hầm Ngục, Thanh Đồng Điệu & Phong Ấn Boss (`sys_dungeon_portals_and_progress`)\n\n"
        "> Kết nối **Thánh Địa Khởi Nguyên** ([[npc_chronos_gatekeeper]] & 6 NPC) với **12 Cổng Hầm Ngục 3D** chia qua 3 giai đoạn và **Tháp Vô Tận 100 Tầng**!\n\n"
        "## 1. Lộ Trình 12 Cổng & Tinh Hoa Rớt Boss (`ClassRegistry.DUNGEONS`)\n"
        "1. [[dungeon_01_emerald_grove]] → [[boss_s1_prism_slime_emperor]] · Tinh hoa: [[item_essence_nature]]\n"
        "2. [[dungeon_02_rusted_quarry]] (cứu [[npc_torin_blacksmith]] ở 50%) → [[boss_s2_astral_watcher_oculus]] · [[item_crystal_heart]]\n"
        "3. [[dungeon_03_whispering_catacombs]] → [[boss_s3_warden_graveknight]] · Tinh hoa: [[item_soul_ectoplasm]] (Mở Mode 2!)\n"
        "4. [[dungeon_04_spore_hive_caverns]] (cứu [[npc_mira_alchemist]] ở 50%) → [[boss_s4_vespera_matriarch]] · [[item_essence_nature]]\n"
        "5. [[dungeon_05_aether_crystal_grotto]] → [[boss_s5_abyssal_wyrm_ouroboros]] · [[item_gear_chrono]]\n"
        "6. [[dungeon_06_crimson_void_rift]] → [[boss_malakor]] · [[item_core_crimson]] & [[sword_bloodmoon]]\n"
        "7. [[dungeon_07_molten_underforge]] → [[boss_s7_magma_bastion_vulcan]] · [[item_shard_solar]] (Mở Hardmode Mode 3!)\n"
        "8. [[dungeon_08_clockwork_citadel]] → [[boss_s8_chrono_twins_castor_pollux]] · [[item_gear_chrono]] & [[acc_wings_starlight]]\n"
        "9. [[dungeon_09_overgrown_worldtree]] → [[boss_s9_verdant_behemoth_sylvanus]] · [[item_worldtree_fruit]] (`600 HP`)\n"
        "10. [[dungeon_10_sunken_abyss_trench]] → [[boss_s10_leviathan_tidemaster]] · [[item_soul_ectoplasm]]\n"
        "11. [[dungeon_11_solar_lunar_sanctum]] → [[boss_s11_eclipse_archbishop_solaris]] · [[item_shard_solar]]\n"
        "12. [[dungeon_12_throne_of_eternity]] → [[boss_s12_aetherion_eternal_architect]] · [[acc_wings_architect]] (PHÁ ĐẢO!)\n\n"
        "## 2. Cơ Chế Thanh Tiến Độ (`0% → 50% Waypoint → 100% Boss Seal`) & Tháp Vô Tận\n"
        "- Hạ quái, phá trụ & đào quặng tích lũy thanh đồng điệu `0% → 100%`; đạt `50%` mở điểm dịch chuyển vĩnh viễn + thưởng mốc (`waypoint_reward_id`).\n"
        "- Đạt `100%` khai mở đấu trường Boss 3D; sau khi phá đảo [[boss_s12_aetherion_eternal_architect]], mở **Tháp Vô Tận 100 Tầng** tại [[npc_chronos_gatekeeper]] chạm trán [[boss_e7_omega_chronos_prime]].\n\n"
        "- Liên kết: [[03-Campaign-Master-Scenario]] · [[sys_classes_leveling_and_accessories]] · [[sys_world_events_and_endgame]] · [[00-MOC-Gameplay-Graph]]\n"
    )
    _write_file(VAULT_DIR / "07-Systems" / "sys_dungeon_portals_and_progress.md", _dump_note(fm3, body3))

    # 4. sys_world_events_and_endgame.md
    fm4 = {
        "id": "sys_world_events_and_endgame",
        "entity_type": "system",
        "name": "Hệ Thống 7 Boss Sự Kiện, Chuyển Pha Hard Mode & Hậu Phá Đảo",
        "status": "implemented",
        "tags": ["system", "campaign"],
        "code_refs": [
            "scripts/core/class_registry.gd",
            "scripts/core/campaign_roster.gd",
            "scripts/main_game.gd",
        ],
    }
    body4 = (
        "# Hệ Thống 7 Boss Sự Kiện, Chuyển Pha Hard Mode & Hậu Phá Đảo (`sys_world_events_and_endgame`)\n\n"
        "> Quản lý toàn bộ **7 Boss Sự Kiện (`ClassRegistry.EVENT_BOSSES`)**, nghi thức kích hoạt **Hardmode**, công thức rèn [[sword_zenith_aetherfall]] và **Tháp Vô Tận 100 Tầng**.\n\n"
        "## 1. Danh Sách 7 Boss Sự Kiện & Hương Triệu Hồi (`npc_mira_alchemist`)\n"
        "- **Begin Journey (`T = 2`)**:\n"
        "  - *#E1* [[boss_e1_sakura_stag_kami]] (`150G`) — Rớt [[bow_sakura_wind]], [[lute_sakura_chime]], [[item_essence_nature]].\n"
        "  - *#E2* [[boss_e2_bloodmoon_jester]] (`250G`) — Rớt [[chakram_blood_jester]], [[acc_rogue_cloak]], [[item_soul_ectoplasm]].\n"
        "- **Pre-Hard Mode (`T = 2`)**:\n"
        "  - *#E3* [[boss_e3_sky_galleon_tempest]] (`400G`) — Rớt [[crossbow_clockwork]], [[acc_ranger_quiver]], [[item_gear_chrono]].\n"
        "  - *#E4* [[boss_e4_mirage_sand_sphinx]] (`500G`) — Rớt [[acc_alchemist_stone]], [[acc_paladin_aegis]], [[item_shard_solar]].\n"
        "- **Hard Mode & Hậu Phá Đảo (`T = 3`)**:\n"
        "  - *#E5* [[boss_e5_seraphina_prism_empress]] (`850G` · **Thử Thách Ban Ngày 1-Hit KO**) — Rớt [[summon_terraprisma]], [[harp_celestial_symphony]], [[acc_bard_metronome]], [[acc_wings_starlight]].\n"
        "  - *#E6* [[boss_e6_pumpkin_dreadlord_samhain]] (`950G`) — Rớt [[scythe_samhain_harvester]], [[launcher_hellfire_alembic]], [[item_soul_ectoplasm]].\n"
        "  - *#E7* [[boss_e7_omega_chronos_prime]] (`1500G` · **Superboss Tầng 100**) — Rớt [[scepter_omega_singularity]], [[sword_zenith_aetherfall]], [[acc_chrono_pocketwatch]].\n\n"
        "## 2. Chuyển Pha Hard Mode & Hậu Phá Đảo 100%\n"
        "- Hạ [[boss_s7_magma_bastion_vulcan]] mở khóa **Mode 3 Hardmode** cùng Cổng 8–12 & [[item_worldtree_fruit]].\n"
        "- Hạ Final Boss [[boss_s12_aetherion_eternal_architect]] để rèn **[[sword_zenith_aetherfall]]** ([[recipe_sword_zenith_aetherfall]]) từ [[sword_explorer]] + [[sword_rune]] + [[sword_bloodmoon]] + [[item_shard_solar]] + [[item_core_crimson]] và chinh phục **Tháp Vô Tận 100 Tầng**!\n\n"
        "- Liên kết: [[03-Campaign-Master-Scenario]] · [[sys_dungeon_portals_and_progress]] · [[sys_classes_leveling_and_accessories]] · [[00-MOC-Gameplay-Graph]]\n"
    )
    _write_file(VAULT_DIR / "07-Systems" / "sys_world_events_and_endgame.md", _dump_note(fm4, body4))

    # 5. Update 00-Brain/00-MOC-Gameplay-Graph.md
    moc_fm = {
        "id": "00-MOC-Gameplay-Graph",
        "entity_type": "hub",
        "name": "Bản Đồ Tri Thức Gameplay — Aetherfall: Terraria 3D2D",
        "tags": ["hub"],
        "code_refs": [
            "scripts/core/game_data.gd",
            "scripts/core/class_registry.gd",
            "scripts/core/campaign_roster.gd",
            "tools/gameplay_kg_engine.py",
            "tools/obsidian_kg_mcp.py",
        ],
    }
    moc_body = (
        "# Bản Đồ Tri Thức Gameplay — Aetherfall: Terraria 3D2D\n\n"
        "> **Nguồn Chân Lý Duy Nhất (Single Source of Truth)** cho toàn bộ thiết kế gameplay, **10 Hệ Chiến Đấu (10 Classes)**, **114 Items**, **93 Công Thức**, kịch bản phá đảo 3 giai đoạn, 12 cổng hầm ngục, 6 NPC, 19 Boss và kỹ năng 2D3D.\n\n"
        "## 1. Kiến Trúc, Kịch Bản & Đồng Bộ\n"
        "- [[01-Architecture-and-Sync-Spec]] — Quy trình Graph-First, Quy tắc 24-View Đa Góc Nghiêng & lệnh sync\n"
        "- [[03-Campaign-Master-Scenario]] — **Kịch Bản Toàn Tập: Cày Cuốc Từ Cấp 1 Đến Phá Đảo (3 Giai Đoạn)**\n"
        "- [[04-Campaign-Roadmap.canvas]] — Sơ đồ Canvas Lộ Trình 3 Giai Đoạn, 12 Cổng Hầm Ngục, 19 Boss & 6 NPC\n"
        "- [[02-Progression-Tree.canvas]] — Sơ đồ Canvas tiến trình chế tạo hiện tại\n"
        "- [[decisions-log]] — Nhật ký mọi thay đổi gameplay\n\n"
        "## 2. Kịch Bản 3 Giai Đoạn (Campaign Modes)\n"
        "- [[mode_1_begin_journey]] (`Lv 1–20`: 3 Boss Hành Trình + 2 Boss Sự Kiện)\n"
        "- [[mode_2_pre_hardmode]] (`Lv 21–50`: 4 Boss Hành Trình + 2 Boss Sự Kiện)\n"
        "- [[mode_3_hardmode]] (`Lv 51–100+`: 5 Boss Hành Trình + 3 Boss Sự Kiện & Phá Đảo!)\n\n"
        "## 3. Dàn 6 NPC Tương Tác & Nhân Vật 8 Hướng (24-View)\n"
        "- **NPC Thánh Địa**: [[npc_elder_lumina]] · [[npc_bobo_merchant]] · [[npc_torin_blacksmith]] · [[npc_lyra_huntress]] · [[npc_mira_alchemist]] · [[npc_chronos_gatekeeper]]\n"
        "- **Nhân vật chơi được & Đồng hành**: [[hero_unicorn]] · [[hero_purin]] · [[hero_chiikawa]] · [[hero_hachiware]] · [[hero_usagi]] · [[hero_courage_eggplant]] · [[hero_wanderer]] · [[hero_vanguard]] · [[companion_gemini]]\n\n"
        "## 4. 12 Cổng Hầm Ngục Viễn Chinh (0% → 100% Boss Seal)\n"
        "- **Begin Journey**: [[dungeon_01_emerald_grove]] · [[dungeon_02_rusted_quarry]] · [[dungeon_03_whispering_catacombs]]\n"
        "- **Pre-Hard Mode**: [[dungeon_04_spore_hive_caverns]] · [[dungeon_05_aether_crystal_grotto]] · [[dungeon_06_crimson_void_rift]] · [[dungeon_07_molten_underforge]]\n"
        "- **Hard Mode**: [[dungeon_08_clockwork_citadel]] · [[dungeon_09_overgrown_worldtree]] · [[dungeon_10_sunken_abyss_trench]] · [[dungeon_11_solar_lunar_sanctum]] · [[dungeon_12_throne_of_eternity]]\n\n"
        "## 5. Quái Vật & 19 Boss 2D3D (`12 Hành Trình` + `7 Sự Kiện`)\n"
        "- **Quái thường**: [[mob_slime]] · [[mob_raider]] · [[mob_golem]]\n"
        "- **Boss Hành Trình Mode 1**: [[boss_s1_prism_slime_emperor]] · [[boss_s2_astral_watcher_oculus]] · [[boss_s3_warden_graveknight]]\n"
        "- **Boss Hành Trình Mode 2**: [[boss_s4_vespera_matriarch]] · [[boss_s5_abyssal_wyrm_ouroboros]] · [[boss_malakor]] · [[boss_s7_magma_bastion_vulcan]]\n"
        "- **Boss Hành Trình Mode 3**: [[boss_s8_chrono_twins_castor_pollux]] · [[boss_s9_verdant_behemoth_sylvanus]] · [[boss_s10_leviathan_tidemaster]] · [[boss_s11_eclipse_archbishop_solaris]] · [[boss_s12_aetherion_eternal_architect]]\n"
        "- **Boss Sự Kiện (`T = 2 + 2 + 3`)**: [[boss_e1_sakura_stag_kami]] · [[boss_e2_bloodmoon_jester]] · [[boss_e3_sky_galleon_tempest]] · [[boss_e4_mirage_sand_sphinx]] · [[boss_e5_seraphina_prism_empress]] · [[boss_e6_pumpkin_dreadlord_samhain]] · [[boss_e7_omega_chronos_prime]]\n\n"
        "## 6. Vũ Khí Theo 10 Hệ Chiến Đấu (25 Vũ Khí)\n"
        "- **Melee (`melee`)**: [[sword_explorer]] · [[sword_rune]] · [[sword_bloodmoon]] · [[sword_zenith_aetherfall]]\n"
        "- **Ranger (`ranger`)**: [[bow_sakura_wind]] · [[crossbow_clockwork]] · [[gun_supernova]]\n"
        "- **Mage (`mage`)**: [[staff_starlight]] · [[tome_verdant_spore]] · [[staff_eclipse_prism]]\n"
        "- **Summoner (`summoner`)**: [[staff_vespera_bee]] · [[whip_soul_vine]] · [[summon_terraprisma]]\n"
        "- **Rogue (`rogue`)**: [[dagger_shadow_kunai]] · [[chakram_blood_jester]]\n"
        "- **Paladin (`paladin`)**: [[hammer_sun_paladin]] · [[lance_aegis_radiant]]\n"
        "- **Bard (`bard`)**: [[lute_sakura_chime]] · [[harp_celestial_symphony]]\n"
        "- **Alchemist (`alchemist`)**: [[flask_volatile_acid]] · [[launcher_hellfire_alembic]]\n"
        "- **Reaper (`reaper`)**: [[scythe_crypt_warden]] · [[scythe_samhain_harvester]]\n"
        "- **Chronomancer (`chronomancer`)**: [[orb_chrono_pendulum]] · [[scepter_omega_singularity]]\n\n"
        "## 7. 12 Bộ Giáp (36 Món), 16 Phụ Kiện, Nguyên Liệu & Tiêu Hao (114 Items Tổng)\n"
        "- **Công cụ & Xây dựng**: [[pickaxe_copper]] · [[pickaxe_iron]] · [[pickaxe_aether]] · [[item_torch]] · [[item_workbench]] · [[item_furnace]] · [[item_brick]] · [[item_banner_frame]] · [[item_boss_idol]]\n"
        "- **Skin Hóa Thân**: [[skin_purin]] · [[skin_unicorn]] · [[skin_chiikawa]] · [[skin_hachiware]] · [[skin_usagi]] · [[skin_courage_eggplant]]\n"
        "- **Vật liệu & Tinh hoa Boss**: [[item_wood]] · [[item_stone]] · [[item_gel]] · [[item_lens]] · [[item_ore_copper]] · [[item_bar_copper]] · [[item_ore_iron]] · [[item_bar_iron]] · [[item_crystal_aether]] · [[item_ore_crimson]] · [[item_bar_aether]] · [[item_core_crimson]] · [[item_essence_nature]] · [[item_gear_chrono]] · [[item_soul_ectoplasm]] · [[item_shard_solar]]\n"
        "- **Tiêu hao & Nâng Trần HP**: [[item_potion_heal]] · [[item_potion_mana]] · [[item_elixir_fury]] · [[item_elixir_ironskin]] · [[item_crystal_heart]] · [[item_worldtree_fruit]]\n"
        "- **3 Bộ Giáp Cơ Bản**: [[helm_copper]]/[[chest_copper]]/[[greaves_copper]] · [[helm_vanguard]]/[[armor_vanguard]]/[[greaves_vanguard]] · [[helm_aether]]/[[chest_aether]]/[[greaves_aether]]\n"
        "- **9 Bộ Giáp Chuyên Hệ**: [[helm_solar_vanguard]]/[[chest_solar_vanguard]]/[[greaves_solar_vanguard]] · [[helm_ranger]]/[[chest_ranger]]/[[greaves_ranger]] · [[helm_summoner]]/[[chest_summoner]]/[[greaves_summoner]] · [[helm_rogue]]/[[chest_rogue]]/[[greaves_rogue]] · [[helm_paladin]]/[[chest_paladin]]/[[greaves_paladin]] · [[helm_bard]]/[[chest_bard]]/[[greaves_bard]] · [[helm_alchemist]]/[[chest_alchemist]]/[[greaves_alchemist]] · [[helm_reaper]]/[[chest_reaper]]/[[greaves_reaper]] · [[helm_chrono]]/[[chest_chrono]]/[[greaves_chrono]]\n"
        "- **16 Phụ Kiện**: [[acc_hermes_boots]] · [[acc_cloud_bottle]] · [[acc_dash_shield]] · [[acc_mana_flower]] · [[acc_warrior_emblem]] · [[acc_ranger_quiver]] · [[acc_mage_emblem]] · [[acc_summoner_scroll]] · [[acc_rogue_cloak]] · [[acc_paladin_aegis]] · [[acc_bard_metronome]] · [[acc_alchemist_stone]] · [[acc_reaper_lantern]] · [[acc_chrono_pocketwatch]] · [[acc_wings_starlight]] · [[acc_wings_architect]]\n\n"
        "## 8. Trạm Chế Tạo, Tài Nguyên & Kỹ Năng 2D3D\n"
        "- **Trạm**: [[station_anywhere]] · [[station_workbench]] · [[station_furnace]] · [[station_altar]]\n"
        "- **Mỏ & Cây**: [[node_tree_oak]] · [[node_tree_blossom]] · [[node_rock_stone]] · [[node_ore_copper]] · [[node_ore_iron]] · [[node_crystal_aether]] · [[node_ore_crimson]] · [[node_treasure_chest]]\n"
        "- **Kỹ năng & VFX**: [[vfx_slash_arc]] · [[vfx_sword_wave]] · [[vfx_star_bolt]] · [[vfx_void_orb]] · [[vfx_transform_burst]] · [[vfx_boss_defeat_nova]] · [[vfx_terraprisma_blade]] · [[vfx_terraprisma_slash]] · [[skill_dash]] · [[prop_player_gravestone]]\n"
        "- **19 Texture Chiêu Thức Boss Độc Bản**: [[vfx_boss_s1_royal_gel_prism]] · [[vfx_boss_s2_astral_eye_ray]] · [[vfx_boss_s3_crypt_soul_scythe]] · [[vfx_boss_s4_vespera_honey_stinger]] · [[vfx_boss_s5_ouroboros_drill_fang]] · [[vfx_boss_s6_malakor_blood_crescent]] · [[vfx_boss_s7_vulcan_magma_meteor]] · [[vfx_boss_s8_chrono_gear_lance]] · [[vfx_boss_s9_sylvanus_thorn_lotus]] · [[vfx_boss_s10_leviathan_storm_trident]] · [[vfx_boss_s11_solaris_eclipse_corona]] · [[vfx_boss_s12_aetherion_cosmic_comet]] · [[vfx_boss_e1_hanami_sakura_petal]] · [[vfx_boss_e2_pierrot_crimson_card]] · [[vfx_boss_e3_tempest_sky_cannonball]] · [[vfx_boss_e4_sphinx_ankh_sandblade]] · [[vfx_boss_e5_seraphina_prism_lance]] · [[vfx_boss_e6_samhain_jack_lantern]] · [[vfx_boss_e7_omega_phase_xblade]]\n\n"
        "## 9. Hệ Thống Cốt Lõi & Mở Rộng\n"
        "- [[sys_combat_and_physics]] · [[sys_mana_and_arcane_regen]] · [[sys_adaptive_soundtrack_bgm]] · [[sys_camera_3modes]] · [[sys_armor_and_equipment]] · [[sys_crafting_and_inventory]] · [[sys_sandbox_dev]] · [[sys_live_agent_studio]] · [[sys_polygonal_world_blocks]] · [[sys_multiplayer_and_coop_raid]] · [[sys_game_menu_save_and_settings]] · [[sys_dungeon_portals_and_progress]] · [[sys_npc_town_and_quests]] · [[sys_classes_leveling_and_accessories]] · [[sys_world_events_and_endgame]]\n"
    )
    _write_file(VAULT_DIR / "00-Brain" / "00-MOC-Gameplay-Graph.md", _dump_note(moc_fm, moc_body))


def append_changelog() -> None:
    log_path = VAULT_DIR / "08-Changelog-Decisions" / "decisions-log.md"
    marker = "Mở rộng Hệ Thống 10 Class"
    existing = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
    if marker in existing:
        return
    now_s = datetime.now().strftime("%Y-%m-%d %H:%M")
    line = (
        f"- **{now_s}** — {marker} (`ClassRegistry`): thêm 66 vật phẩm mới (20 vũ khí theo 10 hệ, 9 bộ giáp 27 món, 11 phụ kiện gồm 2 Cánh 3D, 8 tiêu hao/tinh hoa Boss), 62 công thức mới (`93` công thức tổng, `114` vật phẩm tổng), làm giàu bảng rớt đồ 19 Boss (`CampaignRoster`) và đồng bộ [[sys_classes_leveling_and_accessories]] · [[00-MOC-Gameplay-Graph]].\n"
    )
    with log_path.open("a", encoding="utf-8") as f:
        f.write(line)


def main() -> None:
    assert len(NEW_ITEMS) == 66, f"Expected 66 new items, got {len(NEW_ITEMS)}"
    assert len(NEW_RECIPES) == 62, f"Expected 62 new recipes, got {len(NEW_RECIPES)}"

    item_names = _load_existing_item_names()
    by_result, used_in = _build_recipe_reverse_maps()

    n_items = write_new_items(by_result, used_in)
    n_recipes = write_new_recipes(item_names)
    update_existing_weapons()
    update_system_notes_and_moc()
    append_changelog()

    kg = GameplayKnowledgeGraph()
    res = kg.sync_gamedata(write_gdscript=True)
    summary = {
        "seeded_new_items": n_items,
        "seeded_new_recipes": n_recipes,
        "sync_result": res,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
